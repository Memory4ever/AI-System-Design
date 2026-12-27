# 第47章 PagedAttention

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-PAGED-ATTENTION`
**Legacy Chapter:** Ch43
**Status:** 本版定稿

**Roadmap Intent:** 像操作系统管理内存一样管理 KV Cache。

## 本章要回答的问题

沿着[第46章的五轮调度](./46-continuous-batching.md#一个-iteration-小例子)，回到第 1 轮。A 已经缓存 5 个 prompt 位置，再写一个位置就完成；B 已经缓存 8 个 prompt 位置，还要继续增长。调度器选中了它们各一个 Decode token，但这并不回答两份新 K/V 写到哪里、A 结束后 C 又能接手哪些空间。

**PagedAttention 让请求的逻辑历史连续，但不要求它在设备内存里连续。**可独占写的尾页未满就原位追加，跨页时才从物理池取一块并更新 block table；历史 K/V 不必搬走，模型仍按原位置和可见范围执行 Attention。接下来用这一轮同时核对读地址、写地址和页归还。

## KV Cache 为什么会碎片化

若请求的长度上限接近且可控，给每条请求预留一段连续空间很合理：计算地址只需起点与位置，增长也不用搬动已有 K/V。在线上混有长短请求时，按上限留给 A 的未用空间却不能分给 B。改成按当前长度动态申请连续区间，又会遇到另一类问题：即使分落各处的空闲字节总量足够，若 B 右边紧挨着在用空间，它还是不能原地追加；换到更大连续区间就可能要复制整个已有 KV。

这很像操作系统管理进程内存的问题。程序逻辑上希望自己看到连续地址，但物理内存可以是不连续的。操作系统用页表把逻辑页映射到物理页，从而降低连续分配压力。

PagedAttention 复用的是逻辑地址与物理放置分开的原理，不是把 GPU 的 KV 读写交给操作系统缺页处理。推理 runtime 管分配和显式 block table，attention kernel 按表找到 K/V。数学语义取决于读到哪些逻辑位置，不取决于这些位置在地址空间里是否挨着。

分页并不会消灭所有浪费。最后一个 block 可能没有被 token 填满，形成 bounded internal fragmentation；它解决的是大块预留和连续分配造成的浪费，将最坏浪费限制到 block 粒度附近。

## 逻辑连续，物理离散

把每条请求的 KV 从位置 0 开始，每 `S_b` 个位置切成一个逻辑 block，页内按位置找 offset。在固定大小的物理池里，分配器可以选任意一个空闲 block；kernel 先用逻辑 block 的序号查表，再用页内 offset 读写。不要求两页挨着，也不要求物理块编号按序递增。

先在另一个页池里看一张独立的寻址图。图中的 A 有四个逻辑块，不是五轮调度中那条短请求。要读第三块，先查表项 A2 找到物理块 `#13`，不能从第二块的地址 `#2` 加一得到：

```text
Logical KV blocks for request A:
  A0 → A1 → A2 → A3

Physical GPU blocks:
  #7 contains A0
  #2 contains A1
  #13 contains A2
  #4 contains A3

Block table:
  logical A0 -> physical #7
  logical A1 -> physical #2
  logical A2 -> physical #13
  logical A3 -> physical #4
```

回到 B：假设 `S_b=4`，B 的两个逻辑 block 原来落在物理块 `#4`、`#5`，而 `#6` 正被 A 使用。第 1 轮输入 `b1` 时要写逻辑位置 8，前两页已填满。分配器不必等物理块 `#6` 释放，也不必搬动 B 的旧页，而是从空闲池取 `#1`，使 B 的 block table 从 `[4, 5]` 变成 `[4, 5, 1]`。读取 B 的位置 7 仍去 `#5` 的 offset 3；写入位置 8 走新表项，去 `#1` 的 offset 0。反过来，A 的位置 5 写入它已有的私有尾页 `#6` 的 offset 1，不需要新页。这就是第46章中同为一个 Decode token、却有不同页预算的原因。

## 它到底优化了什么

B 只在跨页时再拿一个 block，A 完成后归还的私有页可以交给 C，即使 C 的历史还要写到其他地方。相比按请求预留最大长度，这使同一个池里的物理空间能承载更多有效 KV；如果请求还携带可复用的历史，页级引用也允许多条逻辑历史只占一份物理前缀。两者都可能让此前受 KV capacity 限制的 scheduler 容纳更多并发工作，这就是分页扩大有效 batch、再间接影响服务吞吐的路径。它既不减少模型权重对应的 FLOPs，也不消除同一请求内的自回归依赖；原本不受 KV 容量限制时，扩大可分配空间不必然提速。

## Block 数量与内部碎片

设一个 block 可容纳 `S_b` 个 token，请求 `r` 当前有 `T_r` 个有效连续位置；在完整保留并按需增长的基线下，其页表需要：

```text
N_blocks,r = ceil(T_r / S_b)
```

最后一个 block 的未使用 slots 为：

```text
waste_r = N_blocks,r * S_b - T_r
0 <= waste_r < S_b
```

相比按最大长度 `T_max` 预留，paging 将单请求末尾浪费限制在一个 block 内；实际 memory 仍包含 block metadata、alignment 和 allocator reserve。

例如 `S_b=4`、`T_r=10` 时需要 3 个 blocks，最后 block 浪费 2 个 token slots。若 block size 改成 16，只需 1 个 block-table entry，却浪费 6 个 slots。Block size 因此是 metadata/kernel efficiency 与内部碎片之间的权衡。

按第45章的每位置 `128 KiB`，这个示例里 4 个 slot 的一页提供 `512 KiB` 的 KV 载荷空间，不含分配器的额外开销。第 1 轮之前，A 和 B 的页表各有两个条目；若各自独立存放，合计占四页、`2048 KiB`，多于两条请求的 `1664 KiB` 有效载荷。接下来让 A、B 共享一个身份已核验的完整前缀页，就能同时看到尾部填不满的开销和共享不重复计的节省。

## Prefix Sharing 与 Copy-on-Write

这里的“相同 prefix”不是任意两段文本相同：从序列起点到共享块的完整输入及逻辑位置必须一致，还要满足第42章的模型/adapter、attention mode 与 KV 格式等执行身份，并允许在同一隔离域内复用。否则相同 token IDs 也不认证相同 KV。以 [vLLM 的 cache key](https://docs.vllm.ai/en/stable/design/prefix_caching/)为例，块身份包含先前 prefix 的 hash、本块 tokens，以及 LoRA、多模态输入和隔离 salt 等额外身份；多模态 placeholder 相同也不能略去实际图像的区别。以下例子均假设这些共享前提成立。

先独立看两条共享 8 个前缀 token 的请求，暂不沿用五轮调度的长度和页号。每个 block 放 4 个位置，前两个逻辑块就能指向同一组物理块，第三块则各自持有：

```text
request A table: [#7, #2, #11]
request B table: [#7, #2, #19]
```

共享 prefix blocks 应保持不可变。请求进入不同生成分支时，为各自的新 logical block 分配独立 physical block；若共享的最后 block 尚未填满且需要追加，则必须 Copy-on-Write，不能直接修改其他请求仍引用的数据。

贯穿案例里，假设 A、B 的前 4 个 prompt token 满足上述条件，C 不与它们共享。于是第 1 轮开始时 A 的表是 `[4, 6]`，B 的表是 `[4, 5]`：`#4` 是已写满、不可变的共享页，`#6` 是 A 未写满的私有尾页，`#5` 是 B 独占的第二个 prompt 页。此时分请求相加是 13 个有效位置；同一物理前缀只算一次是 9 个位置，即 `1152 KiB`；整页分配则占三页，即 `1536 KiB`。这三项分别回答「各请求分别保留了多少有效历史」「到底存了多少有效 K/V」「池里多少空间不能再分」。若 GPU 预先分配了整个页池，最后一项也不能直接当作进程的 HBM 总驻留。

另设两条请求，都已有 6 个相同的前缀 token，每 block 仍为 4 个 slot。此时共享的第二页只有 2 个有效位置。若其中一条追加第 7 个 token、另一条仍引用这张尾页，写入方应先取得私有页，复制已有有效 KV，再写新位置并更新自己的 table；另一条的 table 和字节保持不变。CoW 支付复制与短时双份驻留，换来“共享只读历史、分支只写私有状态”，而不是通过引用计数允许多个分支写同一尾页。若另一条请求已经结束，最后一次读取也已完成，且缓存没有保留这页，那么追加方已是唯一持有者。在允许写这张尾页的布局中，同样是第 7 个位置，这次可以直接用偏移 2，不必复制。决定是否要另借一页的是写入时的所有权，不是前缀曾经被几条请求共享。

Memory manager 因此需要引用计数或等价 ownership 机制。在上面那个独立的 8-token 前缀示例中，释放请求 A 时，`#7` 和 `#2` 只有在 B 等其他引用也结束后才能回收。

### 沿五轮调度追踪分配与归还

沿用第46章的每轮工作，假设物理池有 7 个等大的 block（`#0` 到 `#6`），不额外预留，也不在最后一条引用消失后延长缓存驻留。A、B 刚做完 Prefill 时只占 3 页，`#4` 的引用计数为 2。每轮派发前，先确保取得所需页，并发布本轮的读写映射；归还则发生在当轮操作完成、相应引用不再存活之后：

| 轮次 | 新取得的物理页及原因 | 结束后归还 | 提交完成后的页表 |
| --- | --- | --- | --- |
| 1 | B 给位置 8 取得 `#1`；A 写已有的 `#6` | A 只归还 `#6`；`#4` 的引用从 2 减为 1 | B `[4, 5, 1]` |
| 2 | C 处理 7 个 prompt token，取得 `#6`、`#0`；B 写入已有尾页 | — | B `[4, 5, 1]`；C `[6, 0]` |
| 3 | 派发前为 C 取得 `#2`；5 个位置分别写入 `#0` 的最后一个 slot 和 `#2` 的 4 个 slot | — | B `[4, 5, 1]`；C `[6, 0, 2]` |
| 4 | 派发前为 C 的位置 12 取得 `#3`；B 写满自己的 `#1` | C 完成，归还 `#6`、`#0`、`#2`、`#3` | B `[4, 5, 1]` |
| 5 | B 为位置 12 取得已归还的 `#0` | B 完成，归还全部四页，包括 `#4` | 空 |

第 1 轮中 A 的 6 个有效位置退出活跃状态，但只有 `#6` 对应的一个 `512 KiB` 物理页回到可分配池；不能因为 A 原来有两条表项就回收两页。到第 4 轮，提交完成前七页恰好用尽，即使本轮只计算两个 token，C 也必须先取得第七页才能跑完，不能先消费「本轮完成后将释放的 C 页」。最后，物理页 `#0` 先属于 C、再属于 B；旧表项不再有效、在途读取结束后才能复用，新的逻辑长度与写入状态也不能继承 C 的旧内容。

反过来，若 A 的私有页直到第 4 轮仍被未完成的持有者占用，同一批工作就需要 8 页；即使第 2、3 轮改用其他页撑过去，也不能在 7 页池里原样派发第 4 轮。失效的是物理可写容量，不是 token 预算。

页的归属已经对上，接着要核对[算子怎样在非连续放置下维持原来的位置和可见性](#kernel-怎样保持语义)。若先读主线，下面的共享页预算补例可以稍后回看。

同一份引用计数也决定压缩策略是否算对了容量账。设已有 `n` 条会话共享一份物理前缀，占 `P` 个页，且每条会话最多占 `b` 个私有页，则这一组的页预算是 `P + n·b`，不是 `n·(P+b)`。当其余会话仍在读这份前缀时，把 A 的逻辑读取集合去掉一个共享页，不会回收对应物理页；若压缩策略反而把 A 选中的共享页计入私有预算，还会挤占可保留的私有历史。应先按共享/私有所有权算物理驻留，再决定单请求读哪些状态；释放一条逻辑引用与全池驱逐是两件事。

[固定 Agent 轨迹上的受限对照](https://arxiv.org/html/2612.00909v1#S3)比较了保留共享工具说明和一般 token 驱逐，能支持共享页边际成本与工具说明可见性的区分；它只测回放中的事实回忆及下一次调用，不证明新轨迹完成率、真实并发吞吐或尾延迟。共同前缀不再驻留、隔离身份不同、私有 CoW 或多个前缀争池时，边际开销应重算；不能保护所有前缀而不预留可回收容量。<!-- source-family:SF-2026-ARXIV-2612-00909 -->

## Kernel 怎样保持语义

Attention kernel 对每个 logical token position 计算其 block index 与 block offset：

```text
logical_block = floor(position / S_b)
offset        = position mod S_b
physical      = block_table[logical_block]
```

随后从对应 physical block 读取 K/V。间接寻址改变 memory access path，却不能改变 position 顺序、causal visibility 或 numerical contract。

例如采用从0开始的编号，`S_b=4`、逻辑position=9，对应logical block=2、offset=1；若table把第2块指向物理块13，就去块13内offset为1的位置读取。模型位置仍是9，不是物理编号13或某个存储地址；RoPE、mask与实际有效长度都按逻辑坐标解释。Block table负责“到哪里读”，不重新定义“读的是哪个token”。

回到第 4 轮，C 的逻辑位置 12 映到 `#3` 的偏移 0，而 B 的逻辑位置 11 映到 `#1` 的偏移 3。若误把 C 的最后一项也改指 `#1`，两次新写入的偏移甚至没有相撞，地址也都合法；但 C 会覆盖 B 的位置 8。只检查本轮两个写地址是否相等，发现不了旧历史已被改写。

正确性测试应在相同模型与 deterministic decoding 下比较 contiguous/paged、shared/unshared 和 allocate/free/reuse 路径。Block table 错一项可能产生合法数值但错误的输出。

## 和普通 attention 的关系

PagedAttention 容易被误解成一种新的模型结构。更准确地说，它是在保持 attention 语义的前提下，改变 KV Cache 的存储和访问方式。

标准 attention 关心的是：

```text
当前 Query 如何与历史 Key 计算权重，
再用这些权重聚合历史 Value。
```

PagedAttention 关心的是：

```text
历史 Key / Value 不连续存放时，
attention kernel 如何通过 block table 找到它们。
```

所以它属于模型机制和系统实现之间的交界：数学语义仍是 causal attention，但运行时 memory layout 被重新组织。

## Trade-off

分页把增长和回收的单位缩到一页，却增加了 block table 查找和非连续访问；页太大，尾部余量难以复用，页太小，表项、调度与 kernel 访问开销又变重。在长度相近、并发低、尾部浪费可接受的场景，连续 buffer 的简单性仍有价值。下面的分支分别改变分配视角、保留规则和 kernel 接口，不能都按「页越小越好」判断。

### 按页的约束深入

到这里，可以先去[第48章](./48-speculative-decoding.md)看单请求的串行步数如何减少；本章建立的是页放置与归还边界。若当前问题仍出在页上，可以从具体故障继续：

- 页能共享，但仍要核验内容或来源：看[共享页的状态身份与完整性](#共享页的状态身份与完整性)。
- 逻辑已经少存，实际却没有多出空闲页：看[分配形状和回收](#分配形状改变后重新检查浪费与回收)；共享前缀与私有尾部的占用差异大时，再看[不同页粒度](#同一请求内部也可能需要不同分配粒度)。
- 页式布局要交给多个读者，或间接访问本身成为瓶颈：看[与算子的交接](#分页状态如何交给其它算子)和[连续访问的替代路径](#保留连续访问的替代路径)。

## 共享页的状态身份与完整性

如果共享对象改成能够在不同请求中出现的独立文档块，普通精确 prefix 命中不再成立；可以保同一分页池，却另定义这种近似缓存的页身份。[MEPIC 的受限分支](https://arxiv.org/html/2512.16822v1#S3)在块的 canonical 表示与请求表示中分别前置、后置 padding，让可共享部分映射到共同的物理页；首块保为请求私有并按当前上文重算，后续页才复用原块状态。块哈希与请求引用分别表达内容身份和占用资格；page table 可引用共享页不等整条请求拥有相同前缀，读时处理位置也不恢复漏掉的跨块上下文。应绑定 padding/可见长度、块边界、执行与隔离身份、私有重算范围和同步的引用关系，只在无读者时回收共享块；调度不足可拒绝，不从保护 live block 推出不会饿死其他请求。所测四个 QA 集合仍有 F1 或 ROUGE、个别延迟反退；KV 池占用和从提交到末 token 的延迟也不是全显存或 TTFT。全部 padding、物化、驻留与传输、首块重算、attention 及独立质量/隔离回归都计费。上下文依赖、引用同步或净预算不合时，保精确 prefix 共享、私有页或重算，不因页对齐和较高命中批准无损重用与服务 SLO。<!-- source-family:SF-2025-ARXIV-2512-16822 -->

若复用对象从已标识的文档块变为不同解码历史中的相似状态，词项相似度只负责筛候选。[MemShare v1](https://arxiv.org/html/2507.21433v1#Sx4)再比较成对 K/V 块的欧氏距离，按块大小与 KV 头数归一化并跨层汇总，选中后才在作者原型的 block table 中改引用。改表按设计不需复制共享页，但仍要查找候选、比较 K/V 并读取被引用的页，不等于无带宽开销或官方 vLLM 已支持。固定 query 下的局部 attention 扰动界不保证连续生成等价；离线批吞吐提高也可伴任务准确率回退。上线前仍须验逻辑位置、可见与隔离域、页引用及回收生命周期，并核任务质量与实际驻留；条件不合时保留私有页、重算或精确 prefix 共享。<!-- source-family:SF-2025-ARXIV-2507-21433 -->

软件上的不可变还不等于物理字节完整。共享prefix的同一份KV若在驻留期间受到内存故障，后续命中的key、block table和refcount都可能仍合法，却反复读取损坏状态；影响范围是实际引用该块的请求，不必扩散到其它prefix。可以在整块计算完成后封存tensor内容摘要，并在复用前按同一布局验核，失配时使块失效、从可信模型重算。这增加的是materialization-ready、sealed与reuse-check状态，不能把登记进hash map的时刻当GPU写入已完成，也不让内容仍流畅替代字节完整性。<!-- source-family:SF-2026-ARXIV-2604-17249 -->

[共享KV的有限故障注入](https://arxiv.org/html/2604.17249v1#S6)只支持理想目标、单bit/BF16与所测驻留窗口，不证明真实租户已能实施定向硬件攻击。CPU调度时验核仍有检查到GPU读取之间的窗口，新块延迟封存也须处理，因此“一批内的损害界”依赖具体同步和失效语义，不是零错误保证；单batch、统一内存的微小吞吐差又不能外推独立GPU与并发命中。摘要保存、搬运、验核和失配后的prefill均计费，硬件ECC、salt隔离与TTL重算仍各有用途；完整性或费用前提不齐时，保留私有缓存、缩短复用期或重新计算，不由高命中率批准长期共享。<!-- source-family:SF-2026-ARXIV-2604-17249 -->

## 分配形状改变后，重新检查浪费与回收

一个token位置在不同head中不再保留同样长度时，页的内部碎片还会沿head维度返回：只要所有head共用同一长度的分配，短head删掉KV也可能仍被最长head锁住物理容量。一条[受限非均匀缓存分支](https://arxiv.org/html/2606.06302v1#S4)先从离线profile固定每层各head的保留预算，再按相近预算分组，为每组维护独立页表，并复用按该shape准备的kernel分割计划。这里固定的是容量形状，不是每次选中的token；减小group能少留空洞，却增加页表、host维护和kernel接线费用，仍需保持原head身份与位置映射。

静态预算也不能直接当作请求峰值显存证书：KV双份、组内最大值、页对齐和metadata之外，还须另计压缩前的Prefill瞬时空间、后续增长与reserve。少量pilot上的预算稳定不保证新domain同样成立，固定split也不批准完美balance、零在线成本或质量无损；本地vLLM/A100对照不替完整服务SLO。Profile、token选择、页表/分割产物和实际kernel应绑定同一模型/布局版本并计全部费用；预算、质量或真实峰值失配时，回退较保守保留、普通统一页与动态规划，而不由逻辑压缩率放行更多请求。<!-- source-family:SF-2026-ARXIV-2606-06302 -->

模型共置时，固定token数的block不一定占相同字节；各engine独立预留KV pool虽简单，却不能把空闲容量直接借给另一种布局。一个物理分配分支先预分配共享tensor，以参与模型KV block字节数的公倍数作统一slab，一slab只容一种block-size class，manager记录FREE/PARTIAL/FULL与块占用，返回slab及局部block ID；各engine再按本类每slab块数形成自己的block编号与tensor view。[这种共享slab接口](https://arxiv.org/html/2509.06261v1)借的是物理空间，不是跨模型复用KV内容，也不由相同字节数认证model/TP/KVdtype/量化scale与layout兼容。仅全空slab才能回pool并重格式化给另一类，尚有live block时不能直接转借；视图/映射更新、GPU读取与回收同步仍须真实实现验收，不能把分配登记当完成。公倍数膨胀、未满slab、class偏斜、reserve/alignment/metadata及manager都付费，不采零碎片或零开销。原对照中的Prism重实现已使用slab，不能把主吞吐差全归allocator；另有排序、placement和局部队列共同变化，单模型FP16消融也不证混精度争用已解。低bit cohort没有对齐质量回归，平均profile与decode tokens/s不替峰值容量、全部到达/丢弃请求的TTFT/TPOT或端到端SLO。量化/装载/profile、共享表与views/同步、调度预测及全部质量和失败回归均计费；真实布局、同步、容量或质量未验时，保独立已测pool、普通分页/静态partition与保守余量和队列，不能以共享容量批准状态混用。

<!-- source-family:SF-2025-ARXIV-2509-06261 -->

### 当 Token 已被淘汰，Block 仍可能无法回收

PagedAttention 将连续大块预留改成固定 block allocation，但它的回收接口仍以 block 为单位。只要请求保留
完整历史，除最后一个 block 外通常没有空洞，这个粒度既简单又高效；问题出现在 H2O、Scissorhands 等
token-level KV eviction policy 开始删除 block 中间的 tokens 时。逻辑上已经死亡的 slots 若散落在多个
blocks，allocator 仍不能释放任何一个含 live token 的 block，内部碎片便以新的形式返回。

更细粒度的演进不是让 eviction policy 直接操作 allocator，而是在两者之间增加 token liveness 与物理
placement 的解耦层：

```text
eviction policy owns logical live / dead decisions
→ token table maps logical token identity to block + offset
→ reclamation planner packs live tokens when net blocks can decrease
→ asynchronous copies update physical placement
→ mutable slot map becomes visible before the next attention read
```

这里必须分开两个 commit。Eviction 决定哪些语义状态可以丢弃；reclamation 只把同一组 retained K/V 搬到
更少 blocks。后台搬运要保持 token conservation、unique mapping 与 pre-attention visibility，并在复制期间预留
bounded headroom；否则“回收显存”可能先耗尽显存，或让 kernel 读取尚未完成的 destination。CUDA Graph 也不应
因每次 relocation 重捕获，稳定 tensor 与 graph input 可以保留，只在 replay 前更新 slot mapping 并通过 event
建立依赖。

假设两个4-slot blocks各只剩2个live tokens，总共4个保留KV可以装进一个block，但原来的两页都还不能直接释放。若借一张临时页完成搬运，峰值会先从两页升到三页；复制完成、映射切换且旧读者不再使用后，才降到一页。整理器移动的是同一组live KV，不负责恢复已被eviction丢掉的信息；临时空间不足时，逻辑节省甚至不能立即兑现成物理回收。

同一请求、同一层和同一 KV head 的页表中，已有的空洞也可以成为搬运目的地。[KV-Compress 的固定实现](https://github.com/IsaacRe/vllm-kvcompress/blob/17da8eb5c6cfd99a2bb1f51c4e79e039a895dda1/csrc/kvcompress_eviction_kernels.cu#L223-L294)从计划释放的尾部读取仍存活的 K/V，把它们逐个移入保留范围内已经确定淘汰的不同槽位，再按整页释放尾部。目的地须始终落在源位置之前，读者必须等搬运和映射更新完成。满足这些条件可以省掉示例中的中转页，仍需存排序结果、迁移计划和位置元数据。前部空洞不足、页权属不清或读前同步无法兑现时，可保留独立缓冲或延后整理。选中淘汰项的质量也须单独验。<!-- source-family:SF-2024-ARXIV-2410-00161 -->

这条分支获得可回收的 token-level holes，却新增 planner work、copy/decode contention、mapping version、共享
prefix 的 Copy-on-Write 边界和 distributed shard coordination。Native full-retention path 在显存压力不高、质量
要求禁止 token eviction 或 relocation 收益不足时仍是优先基线；token virtualization 只在 eviction 已经成立且
预计释放的 blocks 足以覆盖迁移成本时启用。它扩展 paging 的回收粒度，不取代 block allocator。

## 同一请求内部也可能需要不同分配粒度

统一 page size 简化 allocator 和 attention kernel，但长共享 prefix 与短 private suffix 的复用、碎片和访问模式不同。高复用 prefix 可以放入 contiguous hot pool，suffix 保持 token-granular cold pages，再由 dispatcher 在两个 backend 间组合读取。这避免为了 suffix 灵活性切碎 prefix，也避免为了 prefix 连续性浪费 suffix 容量。

双 allocator 会增加 metadata、迁移和 kernel dispatch 复杂度；共享 prefix 短、复用低或请求同质时，统一分页依旧更可靠。是否启用必须同时核算存储节省、cascade attention、调度开销和 fallback，而不是只看 cache hit。

### Shared Prefix 与 Private Suffix 可以使用不同页粒度

上述划分的一种受限实现把高复用prefix组织为连续大粒度HOT region，private suffix放入token/small-page COLD region，并在生命周期变化时受控迁移。小页的表项/refcount/kernel metadata与大页的尾部浪费由两类布局分别承担，但边界碎片、迁移和CoW仍然存在。`arXiv:2608.15584v1`的GraniKV结果只覆盖作者runtime/workload，不证明所有prefix分布或kernels都适合该切分；长度与复用均匀时，统一粒度仍更稳。

<!-- source-family:SF-2026-ARXIV-2608-15584 -->

### 统一页字节数不等于统一位置数

即使不分冷热区，同一个 token 在不同层也可能占用不同空间。全注意力层要保存不断增长的历史，滑动窗口层只读最近一段。若只把前者的 KV 压到更低精度，怎样让两组层仍能向同一个池子申请等大的页？先看每组的 kernel 至少能处理多少个位置，再算一页要给多少字节。

以一个[布局测试](https://github.com/vllm-project/vllm/blob/v0.36.0/tests/v1/attention/test_backend_per_kind.py)为例：每层有 4 个 KV 头，头维度 128，模拟后端只接受 16、32 或 64 个位置的块。先试 16。全注意力层的 NVFP4 块连同缩放信息占 9,216 字节；滑窗层用 FP8，仅 K 和 V 就需要 `16 × 2 × 4 × 128 = 16,384` 字节。按较小的页分配，滑窗层连最小块也放不下。

把全注意力块扩大到 32 个位置，一页便有 18,432 字节。滑窗层仍用 16 个位置，补齐 2,048 字节。余量虽相当于两个位置的数据量，后端却不接受 18 个位置的块。**池子按字节统一，寻址仍按各组的块长。** 从位置 0 连续写到位置 16 时，全注意力层还在第一页，滑窗层已经要第二页。调度器不能拿前者的空槽承诺后者还能写，也不能把补齐的字节当成可独立回收的页。

这里用更大的全注意力块和滑窗页内的填充换取统一分配；短请求的尾页浪费可能抵消一部分收益。若历史不长，或后端不支持这组格式，统一精度和块长仍更简单。[vLLM v0.36.0 的混合配置](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/quantization/quantized_kvcache.md)是可选路径，要求 SM100 和 FlashInfer 的 TRT-LLM 注意力实现。例子只解释布局约束，不证明量化质量或服务加速。<!-- source-family:SF-2026-VLLM-036-HYBRID-PAGES -->

## 分页状态如何交给其它算子

分页对象还可以进入多个可组合算子，而不只由一个attention kernel读取。一个[受限分页tensor分支](https://arxiv.org/html/2606.06453v1#S4)让每个对象携带sequence边界与page-index映射，逐请求应用算子后，再传播输出shape和新分配或复用的页；长短不同的中间结果可保持ragged布局，不必先拼成矩形再拆回。这个接口仍要求请求之间独立、非序列维相容，算子不能通过变换batch维偷偷跨请求混合；真实token位置与causal可见性也不能由逻辑连续view重写。

Query-independent的块摘要与query-dependent的累计统计又有不同身份：共用KV的allocator或page机制，不使统计自动取得跨prefix/分支共享资格。Namedcache的声明、更新/重置时点与请求映射须另验；layout传播合法也不证明稀疏选择等同full attention，随机早停的近似TopK还需独立质量预算和exact回退。Metadata、auxiliary驻留、选择与转换都计费；布局、统计身份、支持的backend或质量不合时，回到原已验paged kernel、重建请求局部统计或full attention，而不因算子可组合批准无损与服务SLO。<!-- source-family:SF-2026-ARXIV-2606-06453 -->

分段执行还留下一个数值问题：一个 query 的 prefix 与 suffix 分别算完后，怎样得到同一次 attention 的输出？固定一个 query/head，将其全部合法 KV 位置划成互不重叠的非空集合 `S_g`，令 `s_j` 是位置 `j` 的 attention score，`v_j` 是对应 Value。每段保存归一化输出 `o_g` 和 log-sum-exp `ell_g`，则全局输出是：

\[
\begin{aligned}
\ell_g&=\log\sum_{j\in S_g}e^{s_j}, &
o_g&=\sum_{j\in S_g}e^{s_j-\ell_g}v_j,\\
\ell&=\operatorname{logsumexp}_g(\ell_g), &
o&=\sum_g e^{\ell_g-\ell}o_g.
\end{aligned}
\]

每段的权重是它占全局 softmax 分母的比例，不是 `1/段数`；因此不能直接平均各段已经归一化的输出。实际 kernel 可以保存最大值及缩放后的累计量，再用 online softmax 稳定合并；无合法位置的段跳过，不把未使用 slots 算进分母。[PAT §7 的 per-query/head merge](https://arxiv.org/html/2511.22333v1#S7)采用这一类分段统计。不同 query 即便共享同一份 K/V，也有各自的 scores 和分母，下面的共享加载不能共享这些输出统计。

跳过一段空 KV，与一个有效 query 的所有段都空，是两种情况。后者没有可供上述公式归一化的项，仍须按照接口完成输出，而不能被调度器漏掉。[FlashInfer 0.2.2 的 MLA 路径](https://github.com/flashinfer-ai/flashinfer/pull/868.patch)为零长 KV 安排一次零跨度工作，不把占位当有效 token；测试仍比较输出向量，却明确跳过空行的 LSE 对比。调度、向量写回和辅助统计量应分别验收：消费者若要继续合并这份统计，必须另有空行约定和验证，不能从输出向量通过推断 LSE 也正确。<!-- source-family:SF-2025-FLASHINFER-868 -->

即使两条请求已经共用一份前缀页，若分别调度，两次查询仍可能各从显存搬一遍。能否把这页只搬进片上一次，同时喂给两个查询？可以，但两人问的问题不同。若共享页上两个值是 0 和 1，甲给它们的局部权重是 9∶1，乙是 1∶9，这一页就分别读出 0.1 和 0.9。把甲的读出缓存给乙，哪怕没有私有后缀也已经错了。

据共同的起始物理块把请求组织成一组树，让同一计算块的一组查询共读 K/V；每条查询仍各存最大分数、对数归一化因子（LSE）和局部读出，最后按前述在线归并方法接入自己的后缀。[PAT的受限分支](https://arxiv.org/html/2511.22333v1)共享的是加载与排程，不是query-dependent输出，不能平均已归一结果。数值等价仍要求每query的完整合法KV恰好覆盖、mask/position正确且sharing identity成立；相同block ID不批准跨model升级或allocator复用后的语义共享。Lazy update只在blocktable未变时复用schedule，读写完成、回收和新assignment仍需runtime同步；离线tile profile与启发式split/merge也不授全局最优。Tree build/update、编译/profile、CPU维护、多stream争用、FP32 partial/merge与全部prefill/decode均费，平均schedule可被重叠不保证每次免费或尾SLO。低prefix、小batch、不支持架构或净预算失配时，保原paged kernel、私有suffix/已验shared读取和完整正确性回归，不由较高cachehit、kernel倍率或短trace均值批准全流量无损净速。
<!-- source-family:SF-2025-ARXIV-2511-22333 -->

低秩 KV page 的 canonical 机制由 [Ch45](./45-why-kv-cache-speeds-up.md) 负责；本章只补充执行交接：allocator 必须把 rank、factor layout 与重构 kernel 版本视为 page metadata，迁移或复用时不能只复制逻辑 page ID。

## 保留连续访问的替代路径

如果瓶颈是页表查找或非连续访问，而不是空闲槽不够，仍可保留 kernel 看见的连续布局；下面两条路径分别把灵活性放到设备地址映射和连续池的大小分档。它们都不改变请求的逻辑历史，但也都没有免费消除预留、同步或搬运。

一种做法把分页放在设备的虚拟内存映射层。为每层 K、V 按最大批量和上下文预留连续虚拟地址，再按请求槽和当前有效长度，在派发之前补齐物理页。映射完成后，attention kernel 仍可将该请求的合法位置当连续张量读取。Prefill 可能一次跨多页，单 token decode 则可提前知道下一步是否越页。延迟回收可复用已有映射，但映射仍占显存，槽交给新请求时需重新提交有效长度并确认数据就绪。[vAttention 初版](https://arxiv.org/html/2405.04437v1#S5) 使用的普通 CUDA 路径最小页为 2 MB，细页实验依赖修改后的驱动。要与应用内分页核比较，应按设备分别测页尾碎片、映射同步、prefill 峰值和 decode 尾时延。<!-- source-family:SF-2024-ARXIV-2405-04437 -->

当目标设备的小粒度随机访问明显慢于连续访问时，减少预留碎片与保持访问局部性可能发生冲突，不能只凭剩余KV容量选择最细页。一个替代分支是在请求接纳时预测生成长度，从连续内存池中选择能容纳该请求的桶，再用已完成请求的长度分布周期性更新桶边界；预测不确定的请求先进入较大的保留桶，解码中溢出则分配较大区域、复制原KV、更新映射后归还旧块。这里改变的是物理分配和搬运，不是逻辑token历史；长度预测也不是允许覆盖或丢弃已提交KV的凭据。<!-- source-family:SF-2025-ARXIV-2512-09427 -->

[这条受限的连续分配方案](https://arxiv.org/html/2512.09427v1#S4)在LPDDR类MLU上报告了相对静态预留的利用率与吞吐改善，但没有同栈分页对照，不能据此认定所有LPDDR都不适合PagedAttention。预测器、在线直方图、保留桶、溢出时双份驻留和复制都要计费；冷启动、长度漂移或保留池耗尽仍会使容量判断失准。应在实际kernel、请求长度与并发、精度及SLO下比较完整成本，HBM上的已验分页、低压力下的保守连续预留仍各有适用范围；未闭合搬运可见性与容量回退前，不把更高平均利用率当作安全接纳更多请求的证书。<!-- source-family:SF-2025-ARXIV-2512-09427 -->

## 和 vLLM 的关系

vLLM 把 PagedAttention 作为核心设计之一，用它支撑高吞吐 LLM Serving。更完整地看，vLLM 不只是 PagedAttention，还包括请求调度、continuous batching、KV block 管理、并发请求生命周期等系统能力。

因此在知识树里，本章只讲 PagedAttention 的内存管理思想；第 50 章的 LLM Serving Engine 案例会进一步讨论 vLLM 如何把这个机制和 scheduler、API、distributed inference 组合起来。

## 本章在知识树中的位置

```text
KV Cache
→ KV memory fragmentation
→ PagedAttention
→ conditional token-level reclamation
→ vLLM
→ GPU Memory
→ 推理调度
```

PagedAttention 是从 KV Cache 进入 LLM runtime 内存管理的关键节点。

## 从机制演进到系统设计

PagedAttention 从解决连续 KV 分配碎片，演进到 prefix sharing、copy-on-write 与可编程 sparse index 后，page table 成为请求可见性的状态边界。Agent workload 可以通过索引选择减少读取，但 kernel 只能执行已声明的 sparse pattern，不能证明被跳过的信息不重要。

更灵活的分页和稀疏读取降低 HBM 浪费，却增加 metadata、index drift、共享隔离和数值验证成本。pattern 未校准、请求高风险或 page identity 不一致时，应回到 dense attention 或私有 KV；分页优化继续保持模型语义不变这一基本合同。

## 自检问题

1. 为什么为每个请求预留最大 KV Cache 会浪费显存？
2. PagedAttention 中 logical block 和 physical block 分别是什么？
3. 为什么操作系统 paging 的思想能迁移到 KV Cache？
4. PagedAttention 提高吞吐的间接路径是什么？
5. `ceil(T_r/S_b)` 为什么能限制末尾内部碎片？
6. Prefix sharing 为什么需要 Copy-on-Write 或不可变 block？
7. PagedAttention 的 trade-off 是什么？
8. Token eviction 后为什么会重新出现内部碎片？Liveness decision 与 physical reclamation 为什么应由不同 owner 负责？
9. 第一轮 A 结束后为何只归还一个页？第四轮只推进两个 token，C 为什么反而可能需要等待一页？

## 小结

A、B、C 不必排在连续的物理地址上；各自只按逻辑位置读写。A 的私有尾页能直接给 C，仍被 B 引用的同一前缀页却不能回收。只要把有效 token、物理占用和可归还的页分开算，调度器就能在变长请求不断进出的情况下维持有效并发；若上层引入 token eviction，还须为更细粒度的物理整理另算迁移和同步。

分页为更多请求留出了状态空间，却没有缩短 B 自己的五轮依赖。下一章转向这条仍在的串行压力：能否借助一段便宜草稿，用一次 target forward 验证多个位置？

## Review notes

- `SF-2025-FLASHINFER-868`：[W09](../../papers/2025/weekly/2025-W09/README.md#flashinfer-022--022post1)；[#868 固定补丁](https://github.com/flashinfer-ai/flashinfer/pull/868.patch)。仅采零跨度的调度与向量回归，不认定各后端的空 LSE 相同或已通过；未运行回归。

- `SF-2025-ARXIV-2512-09427` — Daily2025-12-12补Dec11；exact-v1 §4.2–4.5/5–7标准审阅，2+2+2=6。唯一Ch47预测长度/动态桶/large-reserve连续分配替代分支，保原HBM paging、漂移/拷贝/双驻留与全部费用；无same-stack paging对照、精度/长度/并发/SLO/不确定性披露不全，不采宣传倍数或所有LPDDR结论，未核代码/运行/复现。PRE/SAVE/实际POST以本日REPAIR/REVIEW为准。

- `SF-2026-ARXIV-2606-06453` — jun06_continue接替supp_20260606_author，Daily2026-06-06补Jun05；exact-v1 §3–5/6.3–6.4/Limitations/8–9/11.2–11.3/13必要，保原3+3+2=8/唯一Ch47。只paged对象sequence/page metadata跨算子与auxstat身份，compiler优化归Ch49不重复。保batch/shape支持、approxTopK有损/阈值反侧、质量预算、channel表文矛盾与全fee，不授prefixstat自动共享/无损或SLO。旧有效摘要复用/错genericNC不沿，旧归属不搬。未核图像素/代码/复现；R11首次必要/PRE通过，root本轮fresh窄授后已实际SAVE/完整自读，R12唯一actualPOST通过，实际I5生效、窄位释放；仅行政同步既成结果，不授DAY。

- `SF-2026-ARXIV-2606-06302` — supp_20260606_author，Daily2026-06-06补Jun05；exact-v1 §2.2/3–5/7与Alg1必要，保原2+2+2=6/唯一实际Ch47。仅headgroup物理回收/shape与peak分责，保profile漂移、组表fee、原容量式/CTA分配不闭和受限runtime；不采zerooverhead、精确recipe/峰值/质量或SLO保证。旧Jun05日期/候选不搬，旧机制摘要复用而错NC不沿；未看图像素/代码/实验复现。R7首次必要/原两段PRE/root本轮fresh新窄授后已逐字真SAVE并完整新增/直接两侧/本人注自读，R8唯一actual完整新增/直接两完整侧/本人注POST通过，实际I3生效与窄位释放；只行政同步，不第三研究或授DAY。

Primary-source 校验入口：

- Efficient Memory Management for Large Language Model Serving with PagedAttention: https://arxiv.org/abs/2309.06180
- vToken（token-level liveness 与 block-level reclamation；Status: Experimental；single H100 / single-GPU
  decoding scope）: https://arxiv.org/abs/2608.13263

本轮 Review 补充了 internal/external fragmentation 的边界，并明确 PagedAttention 通过 KV capacity 间接影响吞吐。论文中的设计与当前 vLLM 实现不能视为完全同一版本；本章保留机制不变量，具体 block manager 与 kernel 行为应以目标版本文档和代码为准。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-06453:start -->
- `SF-2026-ARXIV-2606-06453` — Daily `2026-06-05`；primary `arXiv:2606.06453v1`；Books review `books-review:SF-2026-ARXIV-2606-06453`。

  **已吸收的语义增量：** Programmable sparse-attention indexes and kernels change request-level serving state and execution for Agent workloads.
<!-- daily-books-trace:SF-2026-ARXIV-2606-06453:end -->

- `SF-2026-ARXIV-2604-17249` — Daily2026-04-22补Apr21，supp_apr22_author_fresh；[exact-v1](https://arxiv.org/html/2604.17249v1) §3/4、§5.2–5.4/T5、§6/7，2+2+2=6，安全受影响内容深入。只采共享物理块ready/seal/reuse-check生命周期与条件性失效重算；理想SFI非真实租户攻击、TCR非harm、同步窗口和统一内存/单batch成本限制近文。root必要Source/实际owner/A18逐字PRE通过，作者限定保存两段与本人注，root非writer实际完整COW/refcount→新两段→Kernel及本人注POST通过，窄lease释放；作者仅同步已发生行政状态。日期资格另核，不授零错误、实现/复现或日级。

- `SF-2025-ARXIV-2509-06261` — Darwin继任Godel，Daily2025-09-10补Sep9；作者96/Bacon134实际[FineServe exact-v1](https://arxiv.org/html/2509.06261v1)§3–7/式1–3/Alg1–2/T1–4必要域，原2+2+2=6/日期/P复用，唯一Ch47跨model/precision物理slab/class/localID/view与全空回收差额通过；Ch45量化身份/Ch56调度仅既有交接。保物理共享非内容复用、公倍数与partial/reserve成本/真实同步资格、Prism*已slab/局部单FP16及多协议/drop分母、µ/平均F/贪心/算法分支未闭和量化质量/全费。未核像素/code/runtime/实机或质量复现，不补scheduler最优/零碎片或完整实现保证，不回填v2；逐字PRE/root新位/实际POST仅后到事实，不预DAY。

- SF-2025-ARXIV-2511-22333 — Daily2025-12-02补Dec1；2+2+2=6，R68 exactv1必要标准/R191实际gap，§143仅跨query leading-block forest共享加载/partial合并与schedule身份深入。保完整合法KV覆盖/CoW同步、FP32/多stream/CPU全费、前30mintrace/均值非尾SLO，不采全局最优/普遍倍率或已验实现；未核像素代码数值复现。PRE/SAVE/POST据实际。
- `SF-2025-ARXIV-2512-16822` — Daily2025-12-20补Dec19；2+2+2=6，§43/R87–88 exact-v1§3/Alg1/§4/T1–2/§5；仅 canonical 块与请求页对齐、首块私有/余页共享、同池占用与无引用回收资格深入。Ascend 910B 64GB/Mistral 7B Instruct v0.3，四 QA 各300，同栈 CacheBlend 15%/EPIC 16 tokens；保 SQuAD 延迟、News F1/Narrative ROUGE-L 反侧，跨块因果有损、精度/批次/并发和置信区间未齐及全费用。未核代码或复现，不授无损、隔离实现、调度无饥饿或 SLO。PRE/SAVE/actualPOST 只按实。
