# 第45章 为什么 KV Cache 能提速

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-KV-CACHE`
**Legacy Chapter:** Ch41
**Status:** 本版定稿

**Roadmap Intent:** 避免重复计算历史上下文，是 LLM 推理系统的核心状态。

## 本章要回答的问题

[第44章](./44-decode.md)把 Decode 写成逐轮推进的循环。现在设想服务里有两个请求：A 的 prompt 有 5 个 token，只输出 2 个；B 的 prompt 有 8 个 token，输出 6 个。它们已经完成 Prefill，各拿到了第一个输出；此时一个带 12 个 prompt token 的请求 C 到达，最终会输出 2 个。这些输出长度是为了回放轨迹而给出的，服务一般不能提前知道实际生成长度。眼下 A 和 B 都要再出一个 token：为什么不把各自完整的 token 序列再送进模型？如果不再重跑，GPU 又必须替每条请求保留什么？

KV Cache 的做法是保留历史位置的 K/V，下一轮只为新进入模型的位置运行各层。请求仍需要读取历史，省下的是重复构造历史的算力；留下的是会不断增长、直到请求结束也不能随意覆盖的显存状态。这个交换正好解释了后续两章的分工：第46章决定哪些请求本轮可以推进，第47章决定它们还能把新状态写在哪里。

### 与第19章的职责边界

第19章负责 causal Attention 为什么允许复用、模型 shape 和 Prefill/Decode 写入语义。本章负责 cache 作为 request-owned runtime state 的容量、lifecycle、reuse、eviction 与 correctness。

先用完整、未压缩的 causal KV 建立工作量与状态基线，再算请求每推进一步会留下多少字节。读到[生命周期](#kv-cache-的生命周期)，就有了去读第46章所需的状态概念；后面的组别用于按需深入。

## 如果完全不缓存

不缓存是一个有用的起点：只保留已经确定的 token 序列和生成所需的其他状态，每次 forward 重建模型内部历史。短请求只需少数几次 forward 时，这条路简单，也能当作缓存路径的对照。设 prompt 长度为 `T_p`，已经生成 `i` 个 token，朴素 Decode 将全部 `T_p+i` 个 token 再送入模型，只取最后位置的 logits。下面的 step 1 是 prompt 的首次 forward：

```text
step 1: recompute T_p tokens
step 2: recompute T_p + 1 tokens
step 3: recompute T_p + 2 tokens
...
```

以 A 为例，Prefill 已经跑过 5 个位置，并从最后一行的 logits 采样出 `a1`。为了得到 `a2`，完整重算会把这 5 个位置和 `a1` 一起送入模型，共处理 6 行；其中前 5 行的 projections、Attention、MLP 和 layer outputs 都是重复工作。按照[第19章](../part-02-model/19-kv-cache.md)的条件，只要权重/adapter、前缀 token 与位置、读取规则等保持一致，历史位置不会受追加 token 的未来状态污染，因而重算历史 K/V 不会给下一步提供新的语义信息。这才是可缓存的不变量；一个三角 mask 本身不能替代其余条件。

## 为什么缓存 K/V 而不是 Query

令 `t` 表示当前送进模型的位置，`Q_t` 是该位置的 Query，`K_<=t` 和 `V_<=t` 是截至该位置可读的 K、V。下式只示意对可见行打分并加权聚合，省略常见缩放项；完整机制见[第19章](../part-02-model/19-kv-cache.md)：

```text
score_t  = Q_t * K_<=t^T
output_t = softmax(score_t) * V_<=t
```

未来 step 会产生新的 `Q_t+1`，旧 Query 不再作为被检索内容；历史 K/V 却被每一个未来 Query 使用。因此 runtime 保存 K/V，而不是完整历史 Q。

有缓存时，A 本轮只输入 `a1`：各层计算这一行的 Q/K/V，用旧的 5 行 K/V 加上当前行得到输出，写下 `a1` 的 K/V，再从 logits 采样出 `a2`。此时缓存覆盖的是 prompt 和 `a1`，而不是 prompt 和 `a1, a2`。如果 `a2` 使请求结束，普通单 token Decode 根本不需要把 `a2` 再送进模型。**已生成的输出 token 数与已写入缓存的 token 数是两本账**；调度下一轮时，要知道哪一行还待处理，不能只数已交付的输出。

可以把这份收益写成运行时的工作账。设共同的 Prefill 已完成，随后还要把 `N` 个新增位置送入模型；`N` 数的是 Prefill 后的 forward 次数，而非包含首个输出在内的总输出长度，因为首 token 的 logits 已由 Prefill 给出。只数每层 projection/MLP 处理的 token rows，两条路径分别为：

```text
full-prefix recompute: sum_(i=1..N) (T_p + i)
                    = N*T_p + N*(N+1)/2
cached state advance: N
```

这不是整次推理的 FLOPs 比例：Attention 的工作随可见历史增长，kernel、权重读取和调度也没有消失。缓存路径在第 `i` 次推进时仍要读取约 `T_p+i` 个历史/当前位置的 K/V；如果这些读取不能由片上缓存或其他复用摊薄，长 Context 就会把省下的重算压力转成 KV 带宽压力。因此下一步不仅要算“少算多少”，还要算“留下多少状态、每步需要读多少”。

## 逻辑 Shape 与容量公式

令 `L` 为层数，`H_kv` 为每层的 K/V head 数，`d_h` 为每个 head 的维度，`b` 为每个元素的字节数，`T_r` 是请求 `r` 已经写入缓存的位置数。设各层使用相同的 K/V shape 和 dtype，每层每个请求分别持有：

```text
K_l: [H_kv, T_r, d_h]
V_l: [H_kv, T_r, d_h]
```

每 token、跨所有 layers 的逻辑容量：

```text
KV_bytes_per_token
= 2 * L * H_kv * d_h * b
```

多个变长请求：

```text
M_KV_logical
= sum_r(T_r) * 2 * L * H_kv * d_h * b
```

这里按各请求分别计同一份历史，不扣共享，也不计 block internal fragmentation、allocator metadata、alignment、temporary workspace 和 reserve。它是有效状态的逻辑账，既不是实际 HBM 峰值，也不是一次迭代实测的 HBM 流量。

## 一个容量小例子

```text
L    = 32
H_kv = 8
d_h  = 128
b    = 2 bytes
```

则：

```text
KV bytes/token
= 2 * 32 * 8 * 128 * 2
= 131072 bytes
= 128 KiB
```

一个缓存 8192 tokens 的请求，逻辑 KV 容量约为 1 GiB；八个同长度请求约需 8 GiB，仅计算 KV。这个例子不是具体模型 benchmark，只说明 `L`、`H_kv`、`d_h`、dtype、length 和 concurrency 如何相乘。

GQA/MQA 通过降低 `H_kv` 减少 cache，并不要求 query head count 同比例下降。

现在用同一规格给 A、B、C 记账。假设不开启共享与压缩，只数已经写入的有效 KV。A、B 进入第一个 Decode 步时，缓存的是两个 prompt，共 `5 + 8 = 13` 个位置，即 `13 × 128 KiB = 1664 KiB`。C 还在等，虽然已经有 12 个输入 token，却没有任何位置被写进 GPU KV。随后 A、B 各前进一步，短暂达到 `6 + 9 = 15` 个位置、`1920 KiB`；A 采样出 `a2` 后结束并退出，只剩 B 的 `9 × 128 KiB = 1152 KiB` 有效 KV。这个差额说明哪份历史不再活跃，[不等于底层刚好收回 768 KiB](./47-pagedattention.md#block-数量与内部碎片)：私有页有未写满的尾部，若允许共享，也有仍被 B 引用的页。

再从 Prefill 结束时回放 B。它还要把 `b1…b5` 送入模型，最后采出的 `b6` 不再回送。若每轮完整重算，Prefill 之后每层还要处理 `9+10+11+12+13=55` 行投影和 MLP；有缓存只处理 5 行。可是这 5 个新 Query 仍依次看见 9 到 13 行 K/V。只数旧行，五轮合计读 `8+9+10+11+12=50` 行，新增 5 行，按上面的规格分别对应 6400 KiB 和 640 KiB。前者是每个旧位置每轮只取一次的逻辑载荷，后者是追加量；既不能把两者相加当最后驻留，也不能把 55 比 5 当成实测加速比。

## 从连续 Tensor 到 Block 管理

若请求上限小、长度相近，可以先为每个请求预留一段最大尺寸的连续 KV buffer：历史从固定起点读取，新位置写入下一个 slot，无须每步移动已保存的数据。代价在变长服务里才明显：A 实际只有少数有效行，未写入的余量却不能给 B；请求陆续退出后，可用字节也未必能拼成下一条请求需要的连续区间。

即使采用最简单的静态预留，也要先确定哪个计算模块读该缓存，再按它的执行设备放置。在多模态模型中，视觉塔第 0 层与语言 Decoder 第 0 层共享数字编号，并不共享 cache consumer；权重 offload 到 CPU 或磁盘也不表示这个 Decoder 在那里算。[Transformers v4.51.0 的有限修正](https://github.com/huggingface/transformers/blob/v4.51.0/src/transformers/generation/utils.py#L1746)先用 Decoder 对象找模型内的路径，再匹配各层设备或继承整个模块的映射；未提供 `get_decoder()` 的模型仍走旧匹配路径，不能据此保证任意自定义拓扑或缓存类型。运行时应把模型路径、层映射和实际执行设备一起验收，分清分配、offload 跳转和重建费用；层身份或 placement 不能确认时，先显式指定并验证映射，或回退已验的单设备配置，不因缓冲已分配就开始生成。<!-- source-family:SF-2025-TRANSFORMERS-V4510 -->

按需扩展连续 buffer 能少留余量，但相邻空间已被占用时又可能需要重新分配并复制。于是 runtime 将逻辑序列拆成固定大小 blocks，通过 block table 建立映射。第47章会回到 A 提前结束、B 继续增长的同一个时刻，说明为什么逻辑顺序不要求物理邻接。

## KV Cache 的生命周期

容量公式只描述某个时刻的逻辑大小。真实请求会经历增长、分支、等待和结束，runtime 必须把这些动作变成状态转换，而不是把一根越来越长的 tensor 当作全部实现。

```text
reserve / allocate
-> Prefill writes prompt blocks
-> Decode appends new positions
-> optionally share prefix blocks
-> evict or offload under pressure
-> free after finish / cancel / failure
```

关键不是“有一块 tensor”，而是每个 logical position 映射到哪个 physical block、由谁拥有、是否仍被其他请求引用。

对这条执行轨迹，调度器至少要拿到已写到的位置、下一步待处理的输入，以及相应 KV 的归属。A 完成后应退出下一轮，但只能释放它自己的引用；共享前缀仍有其他读者时不能回收。类似地，取消或迁移不等于所有异步 consumer 已停止，物理页要在最后读者与在途操作完成后才可复用。到这里可以先去[第46章](./46-continuous-batching.md#一个-iteration-小例子)，看 A 退出后调度器怎样在保留 B 的同时接纳 C。

### 按状态问题深入

完整、原精度、请求私有的历史能同时交代计算与容量。不能继续按这条基线运行时，先问是哪条约束变了，再进入相应的分组。这些是并行设计取舍，不是依次淘汰旧方案：

- 想避免重复构造：先查[状态身份与 Prefix 复用](#先固定状态身份再扩大复用范围)；chunk 不在原前缀时，还要查[位置与依赖能否修复](#非-prefix-复用先修位置再核上下文依赖)。
- 想减少访问或驻留：分别查[选择读哪些、保留哪些](#读取保留与淘汰先问决策时知道什么)、[降低每条记录的成本](#压缩表示从少存条目到降低每条记录的成本)以及[把状态移出 HBM 后如何恢复](#可恢复分层用搬运与重建替代永久删除)。少读、少存和可恢复地移走并不是同一种收益。
- 要决定扩容还是优化：先[分清预留、真实释放与权重/状态边界](#分清容量账才好选择优化)，再判断分页、TP 或压缩是解决了当前瓶颈，还是只改善了另一份账。
- 状态或语义不再是完整 causal KV：查[模型状态形态变化](#模型改变状态形态时生命周期也要改写)与[可验证的误差与恢复合同](#把近似收益收束为可验证的状态合同)，再判断旧的等价假设在哪一段失效。

## 分清容量账才好选择优化

### 扩容余量不能进入可见历史

逻辑容量还没有决定应该怎样扩容。每个Decode步都重新分配并复制完整KV，浪费历史搬运；一次预留最大连续容量虽少复制，若kernel仍按物理行数计算，又会为未写入的padding付费。一个条件分支每隔r个生成步扩容一次，预留下一段的余量，其间原位追加，在较少copy与额外attention行之间选取粒度。[BMC的受限分析](https://arxiv.org/html/2511.12031v1#S5)把带宽、计算效率与分配次数共同建模；连续近似、近乎可忽略的分配固定费和取整条件下的启发式，不是跨硬件/模型的统一最优r。稳定shape还可能减少JIT开销，因此收益不能全部归给搬运，更不能把attention局部模型当整次生成或在线SLO。

物理余量不能自动成为逻辑上下文：全零K/V仍会给softmax分母增加质量，score mask必须随每条序列的有效prefix推进，并维持原position/可见性；复用mask存储不等于固定mask数值可重复使用。余行也可作为speculative候选的临时空间，但候选写入不等接受提交，树内可见性与拒绝后的状态恢复仍由[Ch48的验证合同](./48-speculative-decoding.md)负责，不能从一维padding规则推得整个SD实现无损。应把实际分配字节、copy、padding/JIT、draft/verify与完整生成一起计时，保原序列和质量对照；多实例、不同precision或未知设备配置不合并成同条件倍数。长度变化、并发隔离、有效位置或净收益不稳时，保已验分页、较保守的固定余量或普通增长路径，而不是用更大预留批准可见未写入状态。<!-- source-family:SF-2025-ARXIV-2511-12031 -->

### 先判断哪一种状态超出容量，再选择 TP 或 KV Compression

当 serving 因长上下文或大 batch 触及显存上限时，“增加 GPU”和“压缩 KV”表面上都能释放每卡容量，实际修改的状态并不相同。在本节审阅论文采用的 MHA / head-partition 配置中，Tensor Parallelism 同时切分权重与 KV；一般系统里 KV 是否切分、按什么粒度切分，则取决于 MHA/GQA/MQA 的 head layout、runtime placement 与并行实现。TP 无论如何都会引入逐层 collective、拓扑和多卡成本；KV quantization / eviction 只缩小 cache，用质量风险、选择误差与额外 kernel 换容量，无法让本就放不下的权重变小。

因此决策顺序不应从某篇论文的 speedup 开始，而应先建立 workload feasibility：

```text
model weights + runtime workspace + target KV budget
→ can weights fit on one device?
→ if no: parallel placement is an entry condition
→ if yes: compare FullKV / compression / extra devices
→ evaluate cost, latency, capacity and quality under one SLO contract
```

这条顺序保留了两类旧方案的成立条件。权重已越过单卡边界时，KV compression 不能替代 TP；权重可单卡放置、互联昂贵且容量是主矛盾时，compression 可能更经济；TP 还可能改善单请求 latency，而 compression 可能因 dequantization、selection 与 batch contention 让 TPOT 变差。二者也可以叠加，但此时 cache layout、quality floor、collective cost 与每卡 batch 必须共同计量，不能把各自论文中的收益相加。

2026 年一项 cost-normalized 对比把 TP degree 与 KV bit-width/keep-ratio 放到同一模拟轴上，提供了这种决策顺序的受限证据；作者明确没有自有 GPU 实测、质量评估或 held-out simulator validation。因此本章吸收的是“先分辨 weight-bound 与 KV-bound，再统一比较资源合同”的机制，不保留其具体成本倍数或参数阈值作为生产常数。

### Token Budget 不是实际释放的 Memory Budget

淘汰固定数量的 token 并不能保证释放相同字节：不同层、page、精度和共享结构会让 nominal budget 与物理驻留脱节。selector 若能看到未来信息或额外标签，也会把 benchmark 变成不可部署的 oracle。KV eviction 应以真实 bytes、allocator 行为、selector 可见状态和质量损失共同验收，并报告预算没有兑现时的回退策略。
<!-- source-family: arxiv:2608.25230v1; semantic-body-binding: kv-token-budget-vs-released-bytes -->

假设 B 在最初 8 个位置写满了两张私有页，每页 4 行。现在只保留原位置 `0,2,4,6`。有效载荷从 1024 KiB 降到 512 KiB，但两页各有两项活着，一页也还不出去。若按整页读回再遮掉无效项，旧数据仍搬两页；若内核能按行取值，逻辑读量才减半，实际传输还受访存粒度限制。下一项仍在原位置 8，照常要写 128 KiB；按连续逻辑页号查表的实现不能自行把位置 8 填进位置 1 的洞。

若把后页两行搬进前页空槽，至少要为这两行另付 256 KiB 的读和 256 KiB 的写。读者切到能还原原位置的新映射、旧页最后一次引用和在途访问都结束后，才可能归还一页。若原来只剩一次读取，这次搬家可能连搬运量都省不下；若不归还这一页就无法接纳 C，回收本身又有价值。这里假定已经接受丢四行的质量风险；只想少读一次时，不必把未读行永久删掉。

同一容量目标还可联合搜索权重位宽、K/V 位宽和 Prefill chunk 大小或是否分块，而不是把各项单独节省比例直接相乘；分块只改变填充的计算与临时峰值，不等于淘汰 token 或缩短逻辑历史。每个候选都要绑定同一模型、上下文与任务，先区分三种对象：QDQ 测到的近似数值质量、按形状与位宽估算的容量，以及实际 reader/allocator 真正持有和读取的字节。只有后者包含 scale/zero、packing、残组、工作区和峰值共存；QDQ 把误差注入浮点 tensor，不自动产生低位驻留。有限候选集中的质量—容量前沿，也不包含未测的 latency、所有任务或任意上下文。<!-- source-family:SF-2025-ARXIV-2512-01953 -->

[受限联合配置研究](https://arxiv.org/html/2512.01953v1#S4)支持这条比较接口，而不把其估算 memory 降幅当实测 peak。长任务 F1 接近原模型仍可伴随短任务明显下降；128k 的容量分析不证明 128k 质量，选参任务也不替独立回归。全部校准/统计、候选搜索、重复 cache 写入、量化 metadata 与真实 attention/驻留测量均计费；共同平移 key 的实数恒等式也不能认证 chunk 增量及量化状态全等。任务、实际 reader 或峰值预算不合时，保较宽 K/V、已验 chunk 配置、原模型或 offload，不由较低模拟误差或条件 Pareto 标签批准无损、真实压缩率和并发 SLO。

淘汰粒度还可以随生成阶段改变，而不让token选择和物理分页一直各行其是：prefill先按token proxy选留并压紧，再建立pages；decode中等新block填满，再按page聚合proxy整页回收。[受限分页分支](https://arxiv.org/html/2509.04377v1)将两次提交对齐到不同生命周期，但V/K范数比及其页均值只是未来重要性的代理，不能从相关观察推出普遍反比或不可丢证明；整页回收也可能连重要row一起删掉。不改attention kernel不等allocator、blocktable或同步免费，prefill已看过完整prompt也没有免除其前向。原score记号/聚合、零分母guard和logical position维护未闭，不补成完整vLLM淘汰recipe；LongBench质量与合成时序是不同人口，含输入token的吞吐不能替代TPOT/并发SLO。全部算分/扫描、压紧、尾页/共享页身份、重映射及独立质量回归都计费；质量、位置或净回收不足时，保FullKV、offload或已验窗口，不由名义token预算和局部吞吐批准通用加速。
<!-- source-family:SF-2025-ARXIV-2509-04377 -->

## 先固定状态身份，再扩大复用范围

复用资格回答“这份旧状态是不是当前计算需要的那一份”，驻留资格回答“它现在是否已经准备好、值得继续占容量”。二者必须分开：文本相同但 adapter 不同可能根本不该命中；身份完全相同但尚在传输中，也不能立即交给 Attention。下面先从单请求的构造路径出发，再把同一要求扩展到多请求、跨 adapter 与跨节点共享。

### 用完整重算验收真实生成路径

完整重算只能对照语义相同的前缀构造与读取；这个前提必须在真实生成路径上回归，而不只是分别检查 cached 与 recompute 输出的 shape。保持同一模型、输入和 processor，让两侧都走同一 `generate` 接口，逐步对照 logits，再检查处理后的 scores 是否已出现 near-tie；一旦选择近乎相同分数的不同 token，后续 prefix 已不同，不能继续把输出分歧全归因于 cache。模型状态本身就是 cache 的 stateful 路径则不具备这份无 cache 对照，须另定义 reference。[Transformers 的具名回归](https://github.com/huggingface/transformers/pull/48289)实际发现 position slicing、boolean sparse mask 和生成 token 继承 prefix role 等错误：两侧各自 shape 正确，仍可能读取错误位置或未来 token。<!-- source-family:SF-2026-TRANSFORMERS-518 -->

这种配对检查增加生成测试成本，也依赖数值容差、processor 与模型状态定义；它是实现验收方法，不是新的 KV 算法或所有 backend 的等价证明。高风险 cache 路径尚未通过时，应保留完整重算或已验证 backend；输出近 tie、近似压缩或 stateful 语义不适用时，应收窄比较人口、另外记录质量和误差预算，而不是只放宽阈值让测试通过。缓存身份、位置信息与实际 causal mask 要共同保持，后续复用与回收机制才能在这个前提上讨论。

### Token Replay Identity 必须包含 KV Construction Path

相同 token prefix 不足以确认同一 replay state；要对齐 stage、precision、kernel 与 cache construction 的计算语义，或证明差异在目标判据下等价。Fixed-prefix precision control 可以隔离 token 不变时的数值差异；双向 all-layer cache transplant 若让 outcome 随 cache 交换，只证明该边界上的 KV 是充分 carrier，不证明 K/V、特定 layer 或 kernel 是唯一根因。跨阶段复用必须因此保存 construction provenance，并在不兼容时重新 Prefill。

要测某个生成位置换一个 token 会怎样，先做一次**不换 token**的对照。保留同一采样与评分协议，一路从当时的 Decode 状态继续，另一路清掉可命中的副本、把相同前缀重新 Prefill；再用同一路径的重复试验估计评分本身的波动。[一次反事实回放实验](https://arxiv.org/html/2606.15621v1#S5)在 vLLM 0.22.1、BF16、单 A100 的受测配置里，冷重填会额外改变部分决策位置的判别，启用批不变计算的对照消除了所测差距。同进程暗中命中旧块则可能根本没走重填路径。不能把这份差距全归给被替换的 token，也不能推断跨许多轨迹的均值一定失效。

稀疏 Decode 可以少读部分历史块，但当它也用于构造新 token 的 KV，近似误差还会进入后续 token 的历史。[ReSA v1](https://arxiv.org/html/2506.04108v1#S2.SS2)先稠密编码 prompt，随后在稀疏步之间把最近一段已经生成的 token 当作一个批次，从上次校正的前缀用稠密 Attention 重建这段 KV，再更新对应的块索引。已经发出的 token 继续保留，恢复的是这些既定 token 的缓存，无法改写之前的采样结果。稀疏块选择、索引和定期重算都要计入延迟，访问字节减少时完整 KV 仍可能驻留。作者的 Qwen2.5 长推理对照和单卡测试限定了可采用的质量与吞吐证据。需要迁移或共享时核验重建边界和缓存版本，校正开销或长生成质量达不到要求时，保留完整稠密路径。

允许请求直接drop活跃KV并重定位保留keys时，construction path还须保存操作发生的顺序。先算ABC再dropA，与算AB、dropA后才算C，最终都保留BC，却只有前者的C曾直接读取A；后来把B、C旋转到相同位置，也不会抹去已经进入hidden state的差别。因此cache key必须区分append/drop/repos的触发前缀和参数，而不只比较最终token与position。Drop只取消后续attention可见性，保留row仍可能携带被删历史，不提供隐私删除；repos的K旋转也不是从删减文本重新prefill的等价声明。

[受限AKV实现](https://arxiv.org/html/2610.28577v1#S4)用操作节点区分radix分支，位置版本采用copy-on-write；只有其他请求和恢复过程均不再需要时，物理KV才可回收。被evict后恢复原执行语义，还需按drop/repos边界分query segments，逐段使用当时的可见历史及位置版本，不能把最终保留文本做一次普通causal prefill。完整历史、操作metadata、位置复制和分段attention均有成本；其位置变换正确性限定固定model/position配置与实数算术，不保证浮点bitwise相同，作者own-policy轨迹重放及峰值并发比较也不是同负载服务SLO。操作历史缺失、模型不支持或维护成本不合适时，应恢复兼容状态或显式回退重新验收的文本上下文路径，不把text-only重启冒充exact resume。<!-- source-family:SF-2026-ARXIV-2610-28577 -->

还可以把已生成的一段 token 的内部历史换成一个学习代理。外部已提交的原文本不必改变；[UMIM 的受限分支](https://arxiv.org/html/2609.27233v1#S3.SS4)回退该段已构造的 KV，再从原前缀与代理 embedding 重造活动状态。这样得到的是不同的内部位置和续写分布，不是删除文本或精确重放。应与保持原 tokens 的继续生成配对核验：代理前向、回退与重算都要付费，内部序列缩短不等于墙钟改善。质量或迁移不合时保留原 tokens 和完整执行身份，从兼容前缀重做 Prefill，不能因文本还在就假设现有缓存可精确恢复。<!-- source-family:SF-2026-ARXIV-2609-27233 -->

### Prefix reuse

若多个请求拥有完全一致且 identity-compatible 的 prefix，runtime 可以复用已计算 KV blocks，减少 Prefill。匹配条件不仅是文本相同，还包括 token ids、model revision、adapter、position 与 execution identity。

本地 key 正确仍不证明共享 connector 保留了同一个等价类：tokens 相同，而 adapter、已解析的 dtype、权重版本或授权域不同，KV 数值或读取权限可能不同。跨 worker 复用须把请求身份与 worker 已解析的执行身份共同编码到稳定 descriptor：前者沿请求携带 adapter 与 sharing domain，后者绑定加载后的权重、精度与 KV 表示。路径或进程内 handle 不能直接当作跨节点身份；lookup 与 store 必须应用同一份身份规则，否则既可能错误复用，也可能让合法共享静默失效。

这份合同只覆盖声明的 provenance registry，并依赖身份可区分且跨 worker 稳定、规范编码、native key 保留 descriptor 区分及 hash 碰撞假设。逐维差分可检查“KV 改了但 key 没改”的反例，授权维度则要另核 sharing policy，不能以张量相同授予读取权。[共享 KV provenance 的受限研究](https://arxiv.org/html/2609.38706v1)还显示身份分离增加存储与固定容量下的 eviction 压力；所测版本和单 host cache-server 配置不证明所有新 release 或 fleet 安全。身份、connector 转换或兼容性无法验证时，保留私有 cache 与重算分支，而不是为命中率丢弃必要的区分。<!-- source-family:SF-2026-ARXIV-2609-38706 -->

兼容性还可以按状态的实际 producer 划分，而不要求整份 adapter 完全相同。如果 encoder 和产生全局 KV 的层冻结、只有后续局部层受 adapter 影响，不同 adapter 可以共享前者，但切换后的局部状态仍须由目标 adapter 重建。[MoL2 的受限 serving 实验](https://www.mindlab.im/updates/serving-causal-encoder-decoder-models-with-mol2)采用有界历史重放：目标输出对源 adapter 不变，不等于有界重放与完整历史重算逐位等价，重放窗口之前缺失的局部祖先状态仍可能影响结果。路由也须在正常 Prefill 捕获，并随本请求的 KV 元数据送到 Decode 真正采用；显式请求 adapter 的优先级、实际 producer 版本与授权域不能被短 hash 或一次路由预测替代。重放、权重加载与跨端元数据传递都有费用；producer 更新、长历史质量或路由一致性未验证时，保留私有状态和完整 Prefill，而不由共享命中率批准无损切换。<!-- source-family:SF-2026-MOL2-SERVING -->

重复采样同一中间状态，还可以缓存模型的下一 token logits，而不只缓存内部 K/V 或最终答案。若 model、权重、完整已提交 context、位置与采样处理都相同，runtime 可以在旧 logits 上重新抽样，并沿相同 token prefix 继续回放，直到第一次分歧再恢复真实生成；这复用的是条件分布的求值，不是直接重复旧答案。Logits cache 命中也没有自动产生下一段所需的 KV：回放前缀之后仍须补做 Prefill 或读取兼容状态，再继续 Decode。<!-- source-family:SF-2026-ARXIV-2604-17353 -->

只重采少数“热点”而让其他位置沿旧 token 走，则是另一个改变探索与采样分布的分支，不能继承逐位置重采的条件等价性。[受限 replay 与缓存调度对照](https://arxiv.org/html/2604.17353v1)也没有认证完整任务成功或所有 Agent workflow 的总加速；启发式角色重要性不等于因果贡献。Host logits 存储、CPU sampling、传输、预取与补 KV 的前向都须计费，cache key 还必须维护 adapter 与共享域的兼容性，而不只比较语义文本。状态身份、质量或完整成本不合格时，保留成熟 KV prefix reuse、逐位置真实采样和完整重算，不由较高命中率批准分布保持或工具副作用安全。<!-- source-family:SF-2026-ARXIV-2604-17353 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24914:start -->
Answer cache 把 reuse 从“内部状态完全相同”推进到“语义上可能等价”，但也把错误命中的后果从重复计算变成错误答案复用。一个受限分支先把 prompt 切成可学习的语义片段，为每段生成向量，再用 MaxSim 判断细粒度意图是否与缓存项匹配；训练目标直接优化 correctness gate 通过时的命中率，而不是只追求 embedding 相似度。这里的 segmenter 和检索器只能提出 hit，cache owner 仍须绑定模型、知识版本、授权域和失效策略后才能提交结果。

这种多向量路径可能提高措辞变化下的命中，却新增分段训练、索引、MaxSim 和失效传播成本；prompt 分布漂移还会把表面相似请求错误合并。置信不足、版本不兼容或高风险请求应回退 exact key/prefix match，或完整执行模型并重新验证缓存项。现有证据只覆盖作者的 semantic-cache workload 与 encoder，不证明跨模型和生产 SLO 的普遍收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24914:end -->

相似请求还可以只借旧答案作为生成条件，而不直接提交缓存值：检索命中后让小模型同时读旧query、旧response与当前query，产生新回答，未命中才调用较强模型并更新库。[TweakLLM的受限分支](https://arxiv.org/html/2507.23674v1#S3)复用的是条件材料，不是KV或结果恒等；cosine为1也不豁免当前时间、身份和知识版本。应分别验检索资格、小模型改写与完整流量质量，hit-only人评/同源judge不能授所有请求等价，某些相似区间仍明显偏好大模型。建库/embedding、索引驻留、较长改写prompt、强模型回退与独立回归都计费；所报61%/35%是特定价格假设下原API费的剩余比例，不是实测全系统节省。适用或质量不足时，保exact key/真实强模型调用与较窄缓存，不让命中率提交过期或错配答案。<!-- source-family:SF-2025-ARXIV-2507-23674 -->

若业务明确容忍声明请求人口中的少量错误复用，预算还须分清逐query门与全流分账：每个entry单独满足同一上限可能过于保守，另一分支按共享风险排名分配累计错误质量，再用未命中与随机抽查更新阈值。[受限语义缓存对照](https://arxiv.org/html/2611.02498v1#S3)把错误命中除以全部请求，而非只在命中内计错；抽查需额外调用且不算hit，独立抽样只使其错误估计在声明标签下无偏，不构成每个时间前缀或任意漂移的硬保证。Backend回答、等价类与同源judge都不能自动当业务gold，持续审计也不替代授权/时效身份。应同时验总体与高风险切片、反馈延迟和完整审计/拟合/调用费用；标签或人口失配时收紧/停用近似回答复用，保exact-key与真实调用，不由未花满预算或更高hit批准全域正确与净SLO。
<!-- source-family:SF-2026-ARXIV-2611-02498 -->

相似答案复用会改变能观测到什么：[在作者的成本模型中](https://arxiv.org/html/2508.07675v1#S5)，所有请求仍可计入到达分布，但只有真的调用生成器，才知道该请求这次重算的费用；缓存命中不是观察到一个零成本重算样本。缓存策略更新时，为新加入的请求生成回应还要另外付费，因此先积累重算证据、分批改缓存，可用较少重填换取更慢的策略调整。合成对照只在有限查询与近似损失下说明此取舍，向量距离不是业务错误，阶段更新也不认证遇到流量变化仍然有效。应分账代答质量、真实生成、为观测而额外生成和新项重填，且不因探索绕过版本或授权边界；数据支持或收益不足时保留已有缓存、窄门代答和真实重算。<!-- source-family:SF-2025-ARXIV-2508-07675 -->

共享 block 若随后需要被某个分支修改，应使用不可变 prefix 或 Copy-on-Write 语义，避免请求间污染。

相同 token context 也不授权跨模型直接复用 KV：内部 state space、layer mapping 与 tokenizer/position semantics
可能都不同。一个受限的替代分支是把已经存在的 source KV 通过 learned translator 映射到 frozen target state，
再由 target model 继续 Prefill/Decode；translator artifact 必须绑定 source/target checkpoint、tokenizer、layer/layout、
context length、precision 与质量门槛。只有 `translation + transfer + assembly < target native prefill` 且质量 gate
通过时才进入该转换路径，失败立即回退 target 原生 Prefill。

这条路径获得的是已有 context state 的 mobility，不是任意模型间兼容。现有证据不计 source prefill，只有 116 个
within-family 样本和两组 cross-family pair，部分 runtime overhead 未分离，长 Context 质量还会下降；因此不能把
局部 handoff latency 外推为端到端收益或通用转换保证。

<!-- source-family:SF-2026-ARXIV-2608-30963 -->

hybrid 交接还包含 REC 与有序 Conv history：[HST 的受限分支](https://arxiv.org/html/2611.08133v1#S3)中，Conv 扰动可写入 REC 并超过卷积窗口，因此较低 state 重建误差不保证续写更好。映射应以冻结 target 对真实 suffix 的 continuation 校准，FA/REC/Conv 的 source-target、层/位置与版本共同保存，转换不等原生状态。所报 body 时间排除 source Prefill，head/output 与传输也须另算；质量/速度在不同输入测量不能拼成同输入净收益。映射训练、完整状态与回归付费，兼容性或净质量/费用不合时回 target 原生 Prefill，不由局部倍率批准通用 hybrid mobility。
<!-- source-family:SF-2026-ARXIV-2611-08133 -->

共享prefix还可以在同一批次的一次前向内物化，而不先独立执行一轮prefix Prefill：先让公共token产生各层KV，再让每个suffix分别读取这份公共KV与自身causal部分，以log-sum-exp合并两份归一化读出。两个集合必须不重叠且mask/位置与原序列一致，不能直接相加已归一化的attention输出。[生产SLM评分路径的受限案例](https://arxiv.org/html/2510.22101v1)把这种in-batch复用用于最后token的相关性logit，不等任意聊天生成或不同context可共享。公共/私有layout、batch组装、identity与合并kernel应共同验数值；tokenization、gather/CPU同步、全部suffix计算和质量回归均计费。作者参数/上下文压缩及流控联合收益不单归prefix kernel；共享少、布局不合或质量/SLO回归时保普通单序列Prefill与成熟prefix cache。
<!-- source-family:SF-2025-ARXIV-2510-22101 -->

前缀已共享存储时，Decode 仍有单独的执行选择：各请求分别读取同一份 KV 已可能提高 L2 命中，却不保证只搬一次。[Hydragen v1](https://arxiv.org/html/2402.05099v1)把读取同一兼容前缀的多个 Decode query 组为一个 GEMM，在本次 GEMM 内复用片上读取的前缀块；各请求的私有后缀仍独立计算，并沿用上文的按请求 LSE 合并，不跨请求共享归一化。共享身份、位置和 mask 已核才可组批；算术等价也不承诺逐位一致。作者的 A100/CodeLlama 对照表明，长共享前缀和较大批次更能摊薄开销，小批次或长私有后缀会减小收益。组批、私有读取和合并仍要计费；共享不足或净时延不合时，保留普通逐请求 Decode。该吞吐口径不含首 token，不代 TTFT 或尾延迟。 <!-- source-family:SF-2024-ARXIV-2402-05099 -->

共享材料还可以同时产生两类状态：供原主干继续执行的 prefix state，以及供专门读出器使用的中间层 feature banks。每个问题仍独立追加自己的问题和候选、完成全部主干续算，再由经训练的 adapter、decoder 与候选条件 reader 评分；它不是只运行小读出器来替换大模型。[Q64 的受限分支](https://arxiv.org/pdf/2611.04218v1)同时缓存 hybrid 前缀的 attention KV、卷积/递归状态与两层文档特征，并联合适配读出接口。冻结主干特征可供训练复用，可训练的特征混合与投影则须在训练前向重算，不能为缓存命中切断梯度；推理缓存还要绑定材料、主干、tokenization、位置及读出器版本，并隔离会被分支改写的递归状态。收益来自多问题摊销材料准备与分支组批，不证明候选顺序不敏感、证据被正确使用或概率已校准。原实验的冷短单题反而较慢，任务质量也未达到原生大模型；质量题与合成计时人口不同。完整主干驻留、特征缓存、读出训练、尾部重放、全部续算及结果返回均计费，warm 数字不能省掉首次材料准备；兼容性、任务质量或真实请求分布未过验收时，保原生候选评分、普通 prefix cache 与完整重算，不由较小增量 checkpoint 批准主干压缩或普遍加速。<!-- source-family:SF-2026-ARXIV-2611-04218 -->

如果共享材料不需要沿原主干续算，还可以把它作为独立的上下文状态交给解码器。[XC-Cache 首版 §3、§5.2](https://arxiv.org/html/2404.15420v1)先单独编码材料，只持久保存每个材料 token 的末层表示；解码器按需用新增、经训练的 cross-attention 投影并读取这份表示，问题和答案仍沿原来的自回归路径推进并维护自己的 self-attention KV。上下文编码可以复用冻结主干，也可以交给更小的独立编码器；即使编码时用的是同一主干，交付的也不是原生前缀的逐层 KV。这把材料存储从逐层拉回到一份表示，却改变了模型接入材料的方式，需要训练新读口、按上下文身份与编码器版本做复用，并计入投影、读取和首次编码。作者问答实验与静态缓存估算不证明输出等价或通用端到端提速。必须原样续算、读口尚未适配，或复用不足以摊销这些代价时，仍应保留普通 prefix cache 或原生 Prefill。 <!-- source-family:SF-2024-ARXIV-2404-15420 -->

### 跨 Adapter 复用要分开语义近似与物理共享

相同 base model 和文本 prefix 并不自动授权跨 adapter KV reuse。Reuse key 至少绑定 base revision、prefix boundary、position rule、adapter identity 与允许的 approximation policy；命中只表示可以在该策略下跳过部分 Prefill，不证明数值等价，也不等于底层 storage 已共享。<!-- source-family:SF-2026-ARXIV-2609-17109 -->

作者 Qwen3-1.7B、HotpotQA/GSM8K 结果显示质量损失小但不一致，且 storage copy 使 memory 降幅有限。高风险 slice、adapter drift 或近似未校准时，应回退 per-adapter Prefill；真实多租户内存收益必须另行测量。

还有一种近似介于全前缀重算与整份 KV 直接移交之间。只移交某层的 K/V，并不会产生下一层重算所需的输入激活；因此一旦跳过前缀计算，接收方未必能在任意层继续。[DroidSpeak v1 §5.4–5.5](https://arxiv.org/html/2411.02820v1#S5.SS4)在「跳过」切回「重算」的边界多交付发送方的层输入激活，接收方用自己的权重重算这段，其余获准复用的层直接读取发送方 KV。这不需要先训练翻译器，也不等于对任意架构的状态转换；甚至全量继承同底座的 KV，在作者的对照中也会丢掉微调带来的优势。

应按模型对、位置/布局和任务校准允许复用的层，分别验证输出质量、边界激活驻留与跨卡传输、重算和首 token 等待。作者只比较了选定的底座—微调配对和任务，未证明不同任务共用相同层边界或整条 Agent 工作流更快；版本、权限或近似质量不满足时仍独立 Prefill。<!-- source-family:SF-2024-ARXIV-2411-02820 -->

挑重算层时，不能只数「重算了几层」。假设第 4、8 层敏感，分别只重算这两层意味着在第 4、8 层前都要载入发送方的整段前缀激活；连续重算第 4～8 层则只载入一次，之后沿接收方自己的计算图推进。多一个「复用 → 重算」边界既要多驻留和搬运一份激活，又可能把发送方已经偏离的状态再次带入后续层。[DroidSpeak v2 §4.1–4.2、图 9–11](https://arxiv.org/html/2411.02820v2#S4.SS1)在所测配对中观察到相同重算层数下，连续方案优于散选敏感层；它将这种方向的切换限制为至多一次，并不限制「重算 → 复用」为一次，也不保证连续块总是更优。实际选择还要同时校准块长、状态搬运和任务质量。此前的切换讨论的是**哪些状态可以近似消费**；下面再讨论如何改变底层存储，让多 adapter 共用一份状态。

当多个低秩 adapter 共享很长的文本，而每个 adapter 的完整 KV 已经挤占并发容量时，还可以把**允许近似的共享计算**落实为不同生命周期的物理状态：一份较大的 base projection cache，加每个 adapter 私有的低秩 residual cache。Base tree 按兼容的公共 prefix 管理共享块，residual tree 另绑定 adapter/分支身份；两份状态分别驱逐，仍存活的 residual 不必随 base miss 一起丢弃。这扩大物理共享范围，却不能撤销上面的近似门槛：从第二层开始，adapter 已使输入 hidden state 分叉，同文本上的共享 base 不再与每个 adapter 独立前向严格等价，残差连接和高 cosine similarity 都不是误差不累积的证明。

这种拆分还要求读路径配合。若每个请求先在 HBM 中物化完整 K/V，存储收益会被重构临时量抵消；一个执行分支是在 attention tile 进入 SRAM 后才做低秩 K 的上投影与位置旋转，再对同一个 softmax 权重分别累积 base V 和 residual V，最后才做 residual 的上投影。后者的矩阵结合律只保证**给定拆分状态**的读法等价，不把共享状态本身的跨 adapter 近似变成 exact。Cache owner 负责两份状态的引用、失效和 partial hit，kernel 负责重构与共同归一化，batch scheduler 只消费真实容量与质量准入结果。

代价是双索引、分支元数据、残差重构和专用 kernel；adapter rank 增大时，私有状态与运算开销也会增长。低并发、显存宽裕或独立 adapter KV 能全部驻留时，普通 prefix caching 省去这些额外工作，更可能有利；高风险任务、adapter 漂移或近似质量未通过时则必须独立重算。ForkKV 的 exact-v1 在三个 7B～14B BF16 模型、L40/一至两张 RTX 5000、合成长公共上下文的 ReAct/MapReduce 和 rank 16 条件下验证了这条分支，也明确出现四个低负载 workflow 下较慢的结果。HotpotQA/APIGen 的各 200 条、词重叠 F1 只约束所测质量，不证明 tool execution 正确、开放 adapter 池或生产 tail-SLO。<!-- source-family:SF-2026-ARXIV-2604-06370 -->

跨版本也有一条严格的选择，但要把可变参数的位置当作架构约束。[LiveLoRA 的受限构造](https://arxiv.org/html/2611.31105v1#S3)冻结最终块之前的计算及最后一块 K/V 的低秩下投影。对同一 token、mask 和位置，最后一块读到的 hidden 不变，所以可保存历史 token 的基础投影与低秩坐标，用**目标版本**的上投影重建历史 K/V，而不是在旧量化状态上不断叠补丁。重算最新 token 后，协调器同时发布新 adapter、KV 和下一 token 的 logits；如果捕获期间会话前缀已改变，就拒绝这次准备结果。

在确定性、仅 KV 传递跨 token 隐状态、固定位置变换及精确算术下，这与新 adapter 全历史 Prefill 得到的条件分布相同；作者 BF16 实测存在非零数值差异，不能承诺逐位相同。多层可变 adapter、卷积或递归状态也不能套用：早期变化会改变后面用于重建的 hidden。基础投影、坐标、候选工作区与重建仍占内存和时间，低发布频率时常态缓存税也可能不划算。保留独立按版本缓存或 Prefill，不能用本地协调器的提交代替分布式发布与恢复验证。<!-- source-family:SF-2026-ARXIV-2611-31105 -->

### 可复用前缀的 Admission 与命中口径

Many-shot ICL 又把问题从“缓存什么”推进到“哪些示例值得进入可复用前缀”。示例选择、prefix identity、cache reuse 和质量增益必须作为一个 admission 决策：增加示例可能提升覆盖，也可能挤占 KV、降低复用率并拉长 TTFT。固定 shot count 在示例稳定、请求少时仍最简单；动态路径只有在语义选择收益能够覆盖检索和缓存碎片成本时才成立。[受限证据：arXiv:2605.03644v1]

<!-- source-family:SF-2026-ARXIV-2605-03644 -->

#### 高命中率首先是统计口径，不是端到端加速比例

看到 `98% cache hit` 时，朴素理解是“98% 的请求都没有计算”，但例如 DeepSeek API 报告的是输入
token 命中率，而不是请求命中率：

```text
token_hit_rate
= cache_hit_input_tokens
  / (cache_hit_input_tokens + cache_miss_input_tokens)
```

多轮对话通常会重新提交稳定的 system prompt、tool schemas、历史 messages 与 artifacts；如果旧前缀有
10,000 tokens，本轮只追加 200 tokens，那么即使系统仍要求从第 0 个 token 开始精确匹配，token 命中率也可达：

```text
10,000 / (10,000 + 200) ~= 98.04%
```

因此高命中率可以由“长稳定前缀 + 小增量 suffix”自然产生，不需要 semantic matching。它只证明大量输入
token 找到了可复用的 prefix state，不证明 98% 的请求、latency 或端到端计算已经消失。Runtime 仍需处理
cache lookup/transfer、新增 suffix 的 Prefill、全部输出 Decode、sampling 与外部 tool work；Decode 的每个新
Query 也仍会读取历史 K/V。

工程监控应至少分开：

- request hit rate：多少请求命中过任意 prefix；
- input-token hit rate：输入 token 中多少来自 cache；
- reused prefix length 与 miss suffix length；
- cache lookup/transfer latency 与实际 TTFT reduction；
- Decode tokens、TPOT 和端到端 latency。

否则一个很高的 token hit rate 可能同时对应昂贵的长输出 Decode、较高 KV residency，或频繁重复传输本可由
状态引用替代的历史。缓存能高效处理重复前缀，不等于上层 Context 设计已经高效。

长固定prefix被反复读取时，还可以缓存“某个query读完它之后的attention状态”，而不只保存原K/V。对同一query与给定KV分块，每块的加权输出a与softmax总质量Z足以按Z加权精确合并；离线先收集校准trace各层的query及prefix对应(a,Z)，再以query聚类、平均Z并按Z加权a，形成近邻查询字典。线上新query选一个centroid，把它的prefix状态与当前非prefix的attention状态合并，省去重新读取全部prefix。精确的是固定query/固定KV的合并恒等式，不是不同query的聚类替代；GQA共享KV也不令不同head query的输出相同，独立编码prefix块还会改变高层hidden context。<!-- source-family:SF-2026-ARXIV-2605-18226 -->

[ASM的有限ICL与规则问答对照](https://arxiv.org/html/2605.18226v1#S4)中，codebook大小和lookup表示经validation选择，推理任务及若干模型/容量反退，更多centroid并非更好；hierarchical top-m也是近似检索，不能从复杂度口号授任意扩库或无损生成。无梯度不等无成本，校准trace、prefix编码、聚类、索引和查询都付费，attention-block计时不是整请求，主文/附录生成长度也不一致。字典应绑定prefix、模型、层/头、位置处理与校准分布，语义相近不保证同一attention结果；prefix或query漂移、质量与总费不合格时，失效重建并回退原KV或完整Prefill，不让压缩状态取得exact prefix cache的复用资格。

另一种近似省的是重算注意力权重，而不是读取固定 prefix 的 `(a,Z)`，也不是精确复用 K/V。AttMemo 用当前层的隐藏状态检索相近序列，取出该序列预计算的 softmax 概率矩阵，再乘本次请求的 V。近邻只是候选：即使矩阵形状相同，词序、可见位置、mask 或层身份不合也不能直接套用。[AttMemo v2 的稀疏模型对照](https://arxiv.org/html/2301.09262v2#S6.SS8)中，Table 8 的基线准确率为 90.31%，保守档 89.69%，激进档 82.97%；LLaMA 的相似性诊断不是启用该机制的端到端结果。长度为 L 的完整概率矩阵每个头有 `L²` 个元素，除矩阵驻留还要计预计算、索引、当前请求的嵌入、检索和搬运。按层和请求分布验质量及总成本；匹配边界、质量或成本不合时，回到精确注意力或已验证的精确前缀缓存。<!-- source-family:SF-2023-ARXIV-2301-09262 -->

### 流式输入把 Cache 变成可续租的 Session State

传统文本请求在 admission 时已经拥有完整 prompt；实时语音、视频或传感器输入则持续追加 observation，request
可能断线后恢复。重新 Prefill 全部历史最容易保证语义，却把长 session 的计算与网络抖动重复支付。一个增量分支是：

```text
session identity + model / tokenizer / frontend version
→ commit input chunks with monotonic offset
→ extend encoder / decoder state and KV
→ emit only outputs derived from committed prefix
→ resume from an expiring, tenant-bound continuation token
→ close / cancel / timeout releases all state
```

这类 continuation 不是普通 cache key。Owner 必须明确 input offset、chunk digest、feature extractor state、KV blocks、
已对用户可见的 output frontier 与 lease；重复 chunk 要幂等，缺口、乱序、model revision、过期 token 和跨租户 resume
必须拒绝或完整重建。收益是降低重复计算并支持长连接迁移，代价是 pinned memory、orphan cleanup、replay protection、
backpressure 和 exactly-once output illusion。短音频、低重连率或 state migration 昂贵时，无状态重放仍更简单。

多轮 Tool loop 把同一问题扩展到离散 request 之间：每轮重算完整 transcript 最容易保证状态一致；当会话变长、多个 Agent 交错推进时，重复 prefix 又会反复支付 Prefill。一个受限的 stateful 分支让 sequence owner 跨轮持有 persistent KV，只摄取本轮新增的 \(\Delta_t\) token，并让 radix prefix cache 在 identity-compatible 的会话之间共享不可变前缀。Sequence pool 与 scheduler 负责 admission、lease、eviction 和 invalidation；prompt-lookup speculative decoding 只是可选的下游加速器，streaming validator 也只验证结构化输出，二者都不拥有 cache identity 的真值。

这条路径把重复计算从全历史近似压到增量部分，但以常驻显存、跨轮 identity、失效传播和调度复杂度为代价。Tool result、model revision、tokenizer、prompt policy 或确定性假设改变时，runtime 必须使缓存失效并回退完整 Prefill。现有 exact-v1 证据只支持论文披露的实现、硬件、多轮与 burst workload；它不证明所有 Agent workload 都达到 \(O(\Delta_t)\)，也不证明模型质量在未披露条件下保持不变。<!-- source-family:SF-2026-ARXIV-2605-26289 -->

### 从进程私有缓存到可寻址的分布式状态对象

单 Engine 内的 KV 只需要 request-local pointer；跨实例复用、PD 分离、移动边缘或故障接管要求它同时拥有可寻址身份、授权和迁移状态：

```text
request-local tensor
→ model / tokenizer / adapter / prefix / position identity
→ location and ownership record
→ staged transfer with visibility frontier
→ target-side validation and commit
```

主动迁移只有在 handover 或路由预测足够可靠、传输能与剩余计算重叠时才有意义；预测错误会制造无用流量并挤压真实请求。网络、存储和调度因而可以理解 KV，但不能绕过生成语义拥有它。短会话、稳定 placement 或链路拥塞时，保持本地并在切换后重算仍可能更便宜。

若同一活跃请求的历史 KV 已分散驻留，先搬齐再算能保持本地执行简单，却可能每步都重传长历史。另一条路是把本轮 query 送到持有 KV 且有可用算力的实例：各段以本段最大分数为基准，计算指数和与未归一化的 value 加权和，再把最大分数和两种和返回。汇合时将两种和重标定到共同的全局最大分数，分别加总后归一化。[Infinite-LLM 的受限对照](https://arxiv.org/html/2401.02669v1#S6.SS5)比较了这两条路径。合并要求同一 query、层头、位置规则、因果掩码与 KV 版本，各段不重不漏；数学上等价于完整 softmax，不保证浮点逐位一致。这是同一请求本轮的计算协作，不是跨请求前缀命中，也不代替权重就绪检查和新增 KV 提交。远端计算、单 token 的 Q/K/V 交换、结果拼装与等慢段仍要付费；远端繁忙或迟段超出预算时，可改用同一快照的本地计算，缺段无法恢复时须重建或停止本轮，不用部分结果继续生成。<!-- source-family:SF-2024-ARXIV-2401-02669 -->

### 分布式 Prefix KV 是带复制与新鲜度的 materialized state

prefix KV 从单机 cache 扩为共享服务后，命中率不再是唯一目标。每个 replica 必须绑定 model/adapter/token/position/execution identity、materialization revision 与 freshness；placement controller 才能依据热点和负载复制，失效时撤销或重建，而不是把任意同前缀对象直接复用。

复制改善热点吞吐，却增加一致性、网络、容量和故障域成本。短前缀或低复用 workload 仍适合本地重算；跨租户复用还必须先满足隔离与授权。

<!-- source-family:SF-2026-ARXIV-2607-22648 -->

还可只借别的模型所在 GPU 的**空间**。本机上一组请求的历史很长，另一组模型暂时空闲，前者可以跨 NVLink 把自己的块存在后者显存中，按层流回，热门的完整块仍可留在本地。对方负载上来就要收回容量，所以交接前须核对块归属、传输完成和撤回次序。这与把两种模型的 K/V 混读完全不同。[SwiftCache 的四张 H20 单机对照](https://arxiv.org/html/2606.16135v1#S5)不能外推到跨机网络；若两边同时繁忙，应先保证出借方的容量，再比较本地重算和常规卸载。

共享不一定要复制物理页。在同一个同步推进的 DP-Attention 实例内，[CoKV](https://arxiv.org/html/2612.23532v1)按前缀的页把 KV 数据分给不同 owner，复制的是查找目录；哪个 rank 获得本轮执行任务，不必决定它以后由谁保存这些页。这样可以减少多份重复前缀，又比整条会话只归一个 rank 更容易分散读取；代价是每层收发、等慢 rank 和目录同步。选型时在同一精度和前缀负载上对照本地缓存、按会话归属和按页归属，分别比较可容纳的不同前缀、跨 rank 流量与低负载尾延迟。论文的单节点高速互联结果不认证跨节点存储或生产 SLO；短前缀、局部性强或集体通信代价占主导时，本地优先仍合理。<!-- source-family:SF-2026-ARXIV-2612-23532 -->

### Object-store KV Reuse 需要 Layerwise Object Identity

本地 prefix cache 命中时延最低；跨节点复用进入 object storage 后，若按完整请求一次性下载，会让 TTFT 被最慢对象和共享带宽主导。更细路径按 layer 消费顺序组织 KV object 与传输，在 GPU 计算当前层时预取后续层，并由共享 scheduler 分配带宽。

它用更高命中范围换 object metadata、网络争用、一致性和 partial-transfer recovery。对象身份必须绑定模型/adapter/tokenizer/position/mask/precision 与 layer，任何不匹配都应 miss 而不是近似复用；网络慢、prefix 短或并发低时，本地重算仍可能更便宜。

<!-- source-family:SF-2026-ARXIV-2605-22850 -->

### Future Reuse Intent 需要变成可验证的 Resident Claim

把“这个 prefix 以后可能复用”作为 cache hint，在容量宽松、单机且 cache manager 实现固定时足够简单；运行时可以尽量保留，压力来临再按自己的策略驱逐。跨 engine、跨 tier 或 active KV 压力持续变化后，hint 却无法回答状态是否已经 materialize、当前仍是 active 还是仅 resident、该驻留是否可行，以及复用失败由谁解释。上层若把 hint 当保证，就会把 silent eviction 或尚未完成的迁移误当成可消费状态。

因此 cache owner 可以发布一条 typed resident claim，把 future-reuse intent 与 materialization predicate、lifecycle state、active/resident feasibility outcome 和 claim-level telemetry 绑定；scheduler 只依据已确认的 claim 安排复用，attention runtime 仍以实际可见的 KV blocks 为真值。收益是把不同实现里的“尽量保留”收敛为可测试的 conformance contract，代价是 claim registry、状态转换、遥测和 admission 开销；陈旧 claim、错误 feasibility 判断或 telemetry 丢失会制造新的假命中与容量超卖。

无法满足 claim 时必须显式降级为 recompute、cold-tier recall 或普通非驻留 cache，而不是继续承诺 future reuse。单进程、短生命周期或复用价值很低的 workload 仍可使用简单 hint。`arXiv:2605.24259v1` 的 §3 与 §5 支持这组 claim 字段及作者 active-pressure 合同，§6 不证明所有 cache manager、分布式故障或生产 tail-SLO 都满足该 conformance。

<!-- source-family:SF-2026-ARXIV-2605-24259 -->

把这份合同落到已有runtime，还须区分“观察到了什么”和“谁能兑现义务”。预登记claim、稳定cache身份与有序events可让外部adapter重建materialization，却不能凭遥测创造victim exclusion、冲突动作或恢复失败结果；这些要由实际scheduler、allocator或storage路径分别提供。[受限lowering机制](https://arxiv.org/html/2606.01387v1#Sx8)要求同一claim在reuse前恢复成功，失败时先于terminal handling给出claim-scoped结果，不能把wrong-claim错误或fallback重算算成restore。作者local patched vLLM在invalid-KV-load边界展示了这条顺序，不是upstream支持或pre-admission拒绝，手工descriptor checker也不证明未审路径完整。Registry、joins、hooks和失败回退都付费；身份、顺序或执行深度不足时保留approximate/unknown与显式重算/recall，不由priority、TTL、tier movement或routing名称签发未来reuse保证。<!-- source-family:SF-2026-ARXIV-2606-01387 -->

在同一批新请求中，逐个兑现一个合法 claim 也可能让后来的请求失去可复用状态。例如两条请求都指向同一叶页，先到的只匹配页的前一部分，后到的完整匹配；若第一条立即按自己的前缀重键，第二条就失去原本可用的完整页。[TensorRT-LLM v1.3.0rc13 的批量注册路径](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0rc13/cpp/tensorrt_llm/batch_manager/kvCacheManager.cpp#L1820-L1873)在同一窗口的锁内先收集全批匹配，再逐请求搬入或分配；[对应测试](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0rc13/cpp/tests/unit_tests/batch_manager/kvCacheManagerTest.cpp#L7892-L7936)断言这个先部分、后完整的例子中，完整命中保留原页，部分命中改用副本。用临时 claim、额外复制和更长的临界区换来同批冲突的可见性，不等于整个 batch 可以原子回滚。没有这种冲突或无法承担占锁成本时，逐请求分配、写前复制和重算仍是可用退路。

<!-- source-family:SF-2026-TENSORRT-LLM-RC13-BATCH-KV-CLAIM -->

### 压缩、索引与共享必须提交同一个 KV Identity

Self-indexing 压缩若让 index 与压缩 representation 共用状态，可以减少旁路元数据，却也把 transform/sign index、magnitude codec、RoPE、selector 与 kernel path 绑定成一个不可拆的格式版本。Prefix sharing 进一步要求 composition order 不只是文本集合：只有被语义偏序证明可交换的 prompt blocks 才能 canonicalize；system、tool 与有顺序副作用的块仍必须固定顺序。<!-- source-family:SF-2026-ARXIV-2609-13205 --><!-- source-family:SF-2026-ARXIV-2609-13692 -->

跨 replica shared KV 还要验证 producer stream completion、page/layout/model revision、consumer visibility 与 placement，命中索引本身不等于可读。任一格式、顺序或可见性证明失败时，runtime 必须回退 local KV、固定 prompt order 或 FullKV 重算；作者 density、BEIR traces 与双 H100 配置只限定这些分支的可行性。<!-- source-family:SF-2026-ARXIV-2609-15021 -->

跨模型 KV reuse 更严格。模型家族名称不等于 cache compatibility；source/target layer map、head shape、RoPE convention、precision 与 calibration revision 都必须成为 cache identity。映射只是一种近似 warm start，需通过 paired acceptance test；失败时必须让 receiver 重新 prefill，不能把近似状态冒充 exact cache。
<!-- source-family: arxiv:2608.03893v1; daily: 2026-08-05; semantic-body-binding: cross-model-kv-compatibility-identity -->

### 稀疏注意力的可用前缀由最短的状态组决定

当稀疏注意力把历史分成主 K/V 和逐位置的选择器状态时，即使主 K/V 都可读，也未必能从同一个位置继续执行。先让每个必需状态组按同一前缀身份报告无需重算即可连续供给的位置数，再取最短的一段，按引擎的块边界向下对齐。例如主 K/V 能供给 96 个位置，选择器只能连续供给到第 80 个，那么共同复用资格至多到第 80 个；后面仍有选择器页也填不上中间的洞。反过来，逐出 GPU 副本并不等于丢失历史：同身份的后备副本可取回时，要记搬运成本，但不能把它记成逻辑丢失。

[FolioKV v1 §2、§5.8](https://arxiv.org/html/2612.34721v1#S2) 把这一条件落到分离式 Prefill/Decode 的状态账：选择器与主 K/V 分别确认可用范围，位置归属、实体副本与工作内存分别核算。代价是多一套元数据、状态维护和搬运协调；在作者 GLM-5.3 的冷短输入及一组能全量接纳的并发请求中，这套系统反而更慢，不能把长输入压力下的收益外推为通用 SLO。只有一种状态、复用很少或取回不划算时，直接本地缓存、按可用边界补算或普通 Prefill 仍成立。<!-- source-family:SF-2026-ARXIV-2612-34721 -->

## 非 Prefix 复用：先修位置，再核上下文依赖

Exact prefix 的命中条件严格，却最容易保持原计算。若希望同一文档出现在不同位置、不同检索组合或不同请求里，旧状态可能不再满足这些条件。此时有两种独立失配：显式位置坐标不同，以及旧 hidden state 从未见过新的前置材料。修正前者不能自动修正后者。

对固定配置下的标准正交 RoPE，若旧 key 是 `R_p k`，把它移到位置 `q` 可写成 `R_q R_p^T (R_p k)=R_q k`。这个恒等式只搬动**同一个未旋转 key**的坐标；如果新上下文本来会产生另一个 `k` 或 `V`，旋转不能补回缺失的 causal conditioning。因此下面的 packet、seam repair、consumer adaptation 与跨模型翻译都须分别声明近似与回退范围，不能继承 exact prefix 的保证。

另一种复用粒度不是 request prefix，而是把每个稳定 document 的 derived KV 包装成 immutable packet，再在请求
时组合。它可以避免相同文档反复 prefill，却必须处理 position-dependent representation：

```text
document + model / adapter / tokenizer identity
→ context-independent KV packet
→ request-time position repair and composition
→ target-owned attention / logit verification
```

Packet identity 至少绑定 source digest、model/adapter、RoPE/position policy、dtype/layout 与生成实现；原文更新、
模型切换或 repair policy 改变都必须 invalidation。KV Packet 的作者实验只支持其 position-repair 机制在披露
模型和任务下可行，不证明任意 attention architecture 都能无损组合，也未提供多租户并发与 production SLO。
普通 prefix cache 在文档顺序稳定、reuse 集中或 correctness 需要最小变换时仍更可靠；recompute 在 packet
transfer/repair 比 prefill 更贵时继续成立。

### 任意 Chunk 复用必须先修复 Position 与 Conditioning Seam

Exact reference cache 还要验证依赖图，而不只是 chunk 文本：引用对象、system instruction、attention mask、position transform、layer/model revision 任一变化，都可能使原 KV 不再等价。命中过程应先证明这些 identity 相同，再复用；无法证明则重算。严格 key 会降低命中率并增加 metadata，但把“字节相同”与“计算上下文等价”分开。<!-- semantic-body-binding:SF-2026-ARXIV-2608-21229 -->

Exact prefix reuse 的前提是 token、position、model 和构造路径都相同；若只按内容相似复用任意位置的 chunk，RoPE phase 与相邻 chunk conditioning 已经改变，cache hit 只能是 proposal。受限路径可先区分 exact prefix identity 与 position-independent content identity，再以 deviation probe 定点重算 seam，修复通过后才提交复用结果。它用 probe、选择性 recompute 和更复杂 cache key 换取跨位置 reuse；无法证明偏差已被约束、模型/position scheme 不兼容或高风险任务时，应回退完整 Prefill。`arXiv:2608.21362v1` 的作者结果仅覆盖 Qwen2.5-3B、1,000 个 bug-localization 样本与单 RTX 4060，不证明任意 RoPE 模型生产就绪或无质量损失。

<!-- source-family:SF-2026-ARXIV-2608-21362 -->

非相同视觉输入的复用还应把“哪里较像”与“当前问题需要哪里”分开：先按兼容token grid检索alias，再由两图低信息patch提出复用候选，warmup attention优先指定重算位置；剩余patch可以被mask，而不是一概保留旧KV。[受限VisMemo分支](https://arxiv.org/html/2610.25136v1#S3)由此把选择结果交给patch级I/O，部分访问不自动把整个alias提升到上层cache。低pixel entropy与attention都是代理，不认证内容、conditioning或答案等价，精确image hit也不能代替完整cache身份检查。Lookup、warmup、mask/restore、索引与固定DRAM/SSD容量均收费，短输入会反慢，扩大reuse也可伤质量；若分布、position或质量资格不足，回到已验exact prefix/局部repair或完整Prefill，不把更高hit rate当无损和tail-SLO证明。<!-- source-family:SF-2026-ARXIV-2610-25136 -->

模型参数持续更新时，还要把 cache 的生产状态细化到层，而不只记录一个全局版本号。每层保存实际生成该 KV 时的参数 anchor，只有该层重算才更新 anchor；相对 anchor 的真实参数位移可能随连续更新抵消，版本间隔不能代替它。敏感度乘位移可提出刷新位置，再从未受影响且仍保留的 hidden state 启动连续后缀恢复。K/V、Q/O 与 MLP 更新影响 cache 的起点不同；没有合法 restart state，就不能只凭某层风险低而宣称可执行局部刷新。Mixed-version cache 是受控近似分支，不是假装全部由当前参数生成。[CacheReforge 的 anchor 与恢复路径](https://arxiv.org/html/2609.30884v1)

离线逐个构造 counterfactual hybrid、累加 logit 变化可给出依赖真实 tail influence 和 fresh margin 的充分条件，但运行时 sensitivity–drift 分数只是校准 proxy，不是该证书。扩大刷新 horizon 也不保证局部 KL 单调下降；作者校准 top-1 目标不等于 held-out 轨迹达到同一比例，有限 QA 仍低于 fresh reference。Anchor、retained hidden、离线 profile 和维护都要计成本，局部维护时长不能直接当完整服务 SLO。参数更新路径或 workload 漂移、触发遗漏、重启状态缺失或质量验收失败时，重算受影响后缀乃至完整 Prefill；静态模型下原有 exact prefix reuse 则仍更简单。<!-- source-family:SF-2026-ARXIV-2609-30884 -->

输入发生局部编辑时，选择性修复还应把三种决定分开。因果依赖与 position 漂移先确定必须重算的区域，历史 attention 只为其他可能受影响位置提供 importance 排序，precision policy 再决定允许复用的剩余状态怎样储存和搬运；高 importance 不证明有效，低 importance 也不能豁免必要修复。可以用独立配对 prefill 校准 dirty window，与非局部候选合并并按 block 对齐，先冻结 repair 集合与 reuse 集合，再对后者执行带精度标签的 restore；发生位置平移时 K 与 V 的变换职责不同。

精确重算 repair 集合并不让 reuse 集合自动成为 exact-equivalent cache。[PatchKV 的受限机制与评价](https://arxiv.org/html/2609.26219v1)还需要 context/edit 分布、校准、block size、page mapping 与冻结 precision tags，增加离线构建与在线 metadata 成本；其 resume TTFT 排除 plan construction，dirty-window 单项收益区间含零，更高 attention/precision 也不单调改善任务质量。不能用新摘要丢掉证据后的参考分数认证旧 KV 等价；编辑模式漂移、修复验证失败或任务要求严格语义一致时，完整 revised prefill 仍是正确 fallback。
<!-- source-family:SF-2026-ARXIV-2609-26219 -->

修复策略还需要与评价目标分开。若要测量相对于完整 prefill 的 accuracy preservation，可先限定完整参考能够回答、question-only 不能回答且答案并非低信息猜测的样本；这些筛选依赖 model、参考运行与阈值，必须随评价身份保存。它们排除参考本就失败或不需要上下文的混杂，却改变了分母，所以不能代替未筛选 workload 的总效用。近似 cache 偶然纠正参考错误，对用户仍可能有益，只是不能据此证明上下文复用没有损失。[KV reuse 的必要对照与 Boxoffice 构造](https://arxiv.org/html/2609.31415v1)进一步要求把冷请求、已复用请求与目标条件子集分别报告。

Cache construction 的角色分布也应纳入对照：相同内容在 warmup 中是目标，到了当前查询却可能是干扰项；只测角色 aligned 的命中，会漏掉 flipped 时的失败。Version overlap 或语义接近不能替代当前角色兼容，存多个版本、附加 query 与 selective repair 还会增加构建、选择和重算成本。作者的合成 stress test 显示明显角色翻转损失及模型间差异，但它不是整个 RAG 分布的代表性证明，也不是各原系统的生产复现。需要完整 prefill 的配对参照、包含所有复用尝试的运行分母和真实 warmup／query 组合；质量目标不达标时回退 full prefill，而不以总 accuracy 或 cache hit rate 认证近似状态等价。
<!-- source-family:SF-2026-ARXIV-2609-31415 -->

联合评判者还需要另验**选中了哪个候选**，而不只验最终答案正确率。固定候选文本和展示顺序，以完整 dense prefill 为配对行为参照，分别记录答案质量、selected candidate identity 与归因；即使答案质量近似不变，选择身份及其下游归因仍可能改变。把执行 Agent 的 KV 仅重定位后拼接，或用 anchor offset 修正，不能据此认定已恢复它在 judge 的跨候选上下文中原本应有的 conditioning。[受限联合评判对照](https://arxiv.org/html/2601.08343v1)及 dense 下的跨候选 attention masking 显示这种分离，但 dense 只是行为参照，不是事实真值；Judge Consistency Rate 也不等于正确率或公平性。顺序扰动、配对调用与候选身份审计增加成本，复用比例不代表全链速度。无法验明当前选择/归因合同，或修复后仍不达标时，回到完整 prefill；这不否定身份相同的 exact prefix reuse，也不证明异构模型或生产 SLO 已获验证。<!-- source-family:SF-2026-ARXIV-2601-08343 -->

单请求的 position-independent reuse 即使修复了 chunk 位置，仍可能在同步 Multi-Agent 轮次里重复做同一件事：每个 Agent 有不同私有历史，却都要消费上一轮的共享输出。若服务端只收到展平的 prompt，就无法把“同一轮共享 block”识别成跨请求对象。应用可以显式传递轮次与 block 边界；Runtime 再对同轮、长度与 cache span 兼容的请求，合并执行位置旋转和重要位置选择，只保留每个请求各自需要修复的 K/V。这样优化单位从单请求提升为轮次，但不同上下文中的 KV 并不因此变成 exact-equivalent；修复仍是有质量边界的近似路径，不兼容请求应分组或退回单请求计算。

轮次复用之后还会留下另一种冗余：多个恢复后的 KV 只有少数 block 不同，却各自保存完整副本。以一份 Master 加每请求 block-sparse diff 表示，并在读取时融合恢复，可以把共享计算延伸到共享存储；收益取决于共享部分是否足够大，代价是 block 身份、Master 生命周期、diff 元数据、恢复带宽及失效回退都成为状态合同。普通 prefix cache 在请求不形成同步共享轮次、私有上下文占主导或必须保持 exact reuse 时仍更简单。`arXiv:2604.03143v1` 只在 GenerativeAgents/AgentSociety、Qwen2.5-7B/14B、A100 80GB 与披露的 1500ms 轮次 SLO 下验证该分支；不能把作者的容量或压缩结果外推为任意 Agent 工作流的收益。<!-- source-family:SF-2026-ARXIV-2604-03143 -->

离线构造的 document KV 还可以从整块 chunk 细化为可组合 semantic nuggets，只在请求时装入较小的语义 working set。它减少重复 prefill，却把正确性压力转移到 nugget boundary、position/context alignment、离线构建 revision 与选择 miss；cache identity 必须覆盖这些状态，物理 KV owner 不能把语义相关性当作位置等价。静态语料和紧 prefill budget 下可采用该分支，语料频繁更新、顺序敏感或 alignment 无法验证时应回退完整 chunk prefill；RAG 章节只拥有 nugget selection，不拥有 KV 真值。

<!-- source-family: arxiv:2608.07458v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: semantic-nugget-kv-position-context-alignment -->

只读取既有 KV 的前提是这些 row 已包含当前组合上下文需要的因果信息。独立文档分别 Prefill 后再拼接 cache 时，这个前提可能失效：每个 chunk 内部状态从未看到其他 chunk。全量重新 Prefill 最可靠，却放弃了复用收益；选择性重算则把 access plan 从“读哪些 row”扩展为“哪些局部状态必须在完整上下文中修复”。一个可行的 proposal 可以联合 token semantic relevance 与 positional influence 选择重算目标，让复用路径和 causal repair 共用同一份 versioned selection contract。

这种方法节省的不是任意 Prefill，而是被判定为无需修复的部分；代价包括 selection error、额外估计开销和 optimized kernel 难以高效执行的 irregular causal mask。未选 token 仍可能影响答案，作者实验也不能证明选择器跨模型、任务和长度分布保持充分。因此高风险请求、依赖稠密、短 Context 或选择置信不足时，应回退 full-context Prefill；只有模型、chunking、position、selection rule 与 KV layout identity 全部兼容时，局部重算结果才可复用。

如果拼接处通常最先受前一段影响，可以给每个接缝固定的重算预算。[AttnLink 初版](https://arxiv.org/html/2410.15332v1#S4.SS2)取前段末尾和后段开头各 `k/2` 个 token，加上新输入，在拼接后的真实顺序下计算这些 query。每个 query 按因果掩码读取重算与缓存的 K/V，其余位置仍沿用独立编码时的 KV。这省去了按当前请求挑选高影响位置的步骤，也把取得的收益绑定到切分方式与跨段依赖。接缝数增加时，即使每处固定 `k`，重算总量仍会增加。较短的块或较分散的依赖会削弱这条路径的收益，增加 `k` 也未必改善质量。应按相同切分和任务对比完整 Prefill，计入缓存取回、位置对齐和重算。在依赖或质量范围无法验证时，保留完整计算。<!-- source-family:SF-2024-ARXIV-2410-15332 -->

若希望完全不重算原文档 token，就要另建一条跨段信息路径，而不是让位置对齐代替因果上下文。[KVLink v1 §2.2–2.4](https://arxiv.org/html/2502.16002v1#S2.SS3)独立编码各段，存未施加 RoPE 的 key，在组合时按目标位置旋转；每段逻辑末尾另有少量可训练的连接 token，读取当前段和先前段，将这些段的联合信息写到自己的 KV，供后续 query 读取。原文档 token 仍只有段内的因果计算历史，连接状态并不修复它们的逐层 KV；与选择若干原位置重算是两条不同分支。

这个接口要求模型与连接 token 一起训练，使后续读出能消费这种状态。复用因此还需绑定连接 token、mask 与权重版本，不能把它装进未经适配的旧 checkpoint。连接计算、位置处理、缓存传输和训练都要计费；作者的有限任务对照既不证明完整 Prefill 等价，也不证明所有文档长度都有净收益。跨段依赖稠密、读出不准或净成本不合时，保留可核的局部重算或完整 Prefill；身份完全相同的精确前缀仍走原复用路径。<!-- source-family:SF-2025-ARXIV-2502-16002 -->

重算支集还受逐层hidden的存活约束，而不只是按每层重要性独立选token：对反复出现的同一图像，可分别缓存视觉encoder输出和LLM的pre-RoPE K/V，命中后只让新query与一段early视觉tokens继续计算，其余视觉位置复用旧K/V并跳过本层attention/MLP。[VLCache的受限分支](https://arxiv.org/html/2512.12977v1#S4)令重算比例随深度非增，使深层所需token是浅层已保留者的子集；若后层扩大支集，就须恢复或补算被跳过的上游状态，不能仍沿用原费。离线可在全部层复用mismatchedKV、只修单层early段，对固定原解码文本测logitMSE，再据此配各层预算；单层敏感性可加和/独立只是选择代理，不保证多层联合误差或greedy全局最优，误差概念分解也不证明真实非线性传播单调。应共同保存encoder/KV各自producer、pixel预处理与图order/crop、prefix/position、proxy人口和每层支集，pre-RoPE只分离显式旋转，不清除原context依赖；相同图hash不足以认证近似KV逐token等价。有限暖命中/短文字配置中，encoder复用本身可贡献大部分倍率，动态mask也有额外开销，平均质量接近仍伴Hallusion/ChartQA等反退，2%动态与零重算的最高速度不能混报。全部冷填充/两cache驻留传输、proxy各层多比例求值/搜索、gather与mask/新RoPE、完整keys读取及生成和独立质量回归都付费；少重算tokens不等少读全部KV或低服务尾延迟。prefix、位置或净质量失配时，保exactprefix、仅encodercache或full-context Prefill，不由图命中、低MSE和局部TTFT批准任意媒体复用、无损与生产SLO。<!-- source-family:SF-2025-ARXIV-2512-12977 -->

跨chunk修复还可沿feature维度而非token子集进行：先在当前antecedent后完整运行一次目标chunk，减去独立缓存经位置校正后的KV，再保存这个conditioning deficit的低rank因子。[受限多模态分支](https://arxiv.org/html/2606.23581v1#S3)把RoPE phase修正与K/V内容补丁分开；固定读集的softmax合并恒等式不保证原KV已包含跨chunk依赖。低rank可覆盖分散在许多token上的差异，但只对形成补丁时的上下文有效；新antecedent仍需conditioned forward，旧patch在窗口周转或加入distractors后可有害，不能靠相似度免验。Canonical KV、全层factor与forming/SVD成本须同rotate/GEMM、pool写入及完整生成计费，只有重复复用才可能摊销；少量任务的next-logit KL和答案agreement不授全生成精确或服务SLO。条件、位置或净预算不合时，保exact prefix、已验局部重算或full-context Prefill，不让“position-free”绕过conditioning身份。<!-- source-family:SF-2026-ARXIV-2606-23581 -->

同一模型、相同文本slot在不同prefix之后产生的KV，也不能仅凭文本或位置校正直接互用。固定placeholder模板下的一条近似分支先以anchor context保存该slot状态，在线按当前embedding与anchor的距离估计prefix造成的offset，先反旋转Key，再对齐目标位置，并处理相邻prefix的影响；不兼容时完整Prefill并更新anchor池。[KVCOMM的受限对照](https://arxiv.org/html/2510.12872v1)因此增加了上下文修正接口，区别于exact prefix命中或只移动RoPE，却不证明修正恢复完整hidden/Value依赖或target分布。兼容身份须包括checkpoint、RoPE、slot模板/内容、anchor池与距离阈值/更新顺序；同架构异权重、任意动态无结构请求不能自动继承。阈值放宽使复用增加却伴质量损失，池检索/维护、offset计算、搬运与独立质量回归均计费。单H100、有限2–5 agents的TTFT改善不等Decode、全任务或tail-SLO收益；prefix依赖强、模板/模型变化、质量或净成本失配时，保留原exact prefix reuse、选择性重算及full-context Prefill，不由高reuse率批准无损跨agent共享。

<!-- source-family:SF-2025-ARXIV-2510-12872 -->

即便已允许复用文档内部的状态，位置重对齐仍不必先在HBM造一份新cache。可以保留一份共享文档KV，把每个请求的文档起点偏移留作metadata，直到attention tile被读取时才临时施加相对位置变换。[一个受限kernel分支](https://arxiv.org/html/2606.04302v1)在Prefill的长Query/短Key tile中旋转Key，在Decode的单Query路径中仅遇到文档偏移改变才旋转Query，并打包block/offset/mask元数据；这避免修改别的请求正在读取的共享块，也避免为每个目标位置物化副本。它保留位置关系而不是取消RoPE，改变的是给定兼容cache的读法；独立文档缺失的跨文档hidden/Value依赖不会因此补回，普通causal模型的任意拼接仍须重算或另验近似。

这种物理共享与上面的因果修复是两份责任：前者可减少位置副本和搬运，后者决定旧状态是否适合当前组合。需要绑定model、tokens、文档局部位置、目标offset、mask、共享域与kernel配置，不能只按文本相同命中。原文Table 1的命中率全为特定Zipf轨迹模拟，另有受限16文档实测；block-attention微调模型的QA质量仍有反退。MEPIC-like对照也只是作者重实现，不授全部backend或普通模型无损。Tile内变换仍增加计算、metadata、调优、预计算和完整质量验收费用，zero-copy不等零开销；热点/位置复用不足、位置或上下文身份失配、净收益不合时，保留普通prefix cache、已验物化重编码或full-context Prefill，不让较高命中率取代质量与端到端成本。<!-- source-family:SF-2026-ARXIV-2606-04302 -->

若后端仍选择把位置变换物化到cache中，并发请求就不能各自原地重旋同一共享块：同一源被要求放到多个目标位置时，应先保留可供所有读者消费的原状态，再把源到目标的搬移/变换关系作为共同执行计划。[Span Query的受限CIDRA分支](https://arxiv.org/html/2511.02749v1#S5.SS5.SSS1)先为多目标需求复制源，再按依赖图的强连通分量识别循环，组合独立子图执行，过长循环保留CPU路径；这是节省scratch的条件分支，不替代唯一目标、原值存活、共享读者与完成发布的实际验证。位置变换也不恢复原先缺失的跨span内容依赖，用户允许重排不等模型已对顺序不敏感；改变attention可见域、复用special token或裁掉末块余量，均需另验完整任务质量。复制、graph制备、循环临时状态、重旋/搬运、CPU回退与质量回归都计费，局部重定位吞吐和微基准TTFT不是完整请求SLO。别名/位置身份、并发计划或净预算不合时，保留不修改共享源的读时位置变换、独立副本或完整Prefill，不由cache命中批准任意span无损拼接与原地写入安全。

视觉回访还可以不重新 forward 所选视觉 token，而在 prefill 时另保每层当前 RoPE 之前的 K/V 与原空间坐标，回访时只提取所选项、重绑 key 位置后追加到活跃 cache。[PRCR 的受限分支](https://arxiv.org/html/2606.26631v1)将所选子集的两轴坐标分别归一并放进当前文本附近的左扩展区间，保持下一文本位置计数不变；这不是上面给兼容文档整体加同一 offset。逐轴归一不保原距离、角度或 aspect ratio，退化轴/singleton 的分母也未给完整 fallback，不能把“位置兼容”名称补成任意输入的执行保证。

这里 raw 只指本层显式旋转之前，hidden 与 V 仍包含旧 prefill 的多层位置/context 影响；重绑 key 不恢复重新回放会得到的全部状态，追加重复项又会改变 softmax mass。局部 Direct/LPA/UIR/PCR 对照支持比较插入方式，不识别所有 collapse 的唯一原因，也不授 exact replay；部分任务/子类仍逊 token replay，动态 zoom/rescale 没有对应旧 KV 时须重编码。应绑定模型/层、视觉 token 与原坐标、所选集合、映射/文本计数、mask 和活跃项生命周期，保留完整回放/原始证据回退。ADS、raw KV 驻留、gather/旋转/concat、增加的 attention 读取及完整生成均付费；revisit FLOPs 降幅与少量额外 raw MB 不替全程峰值、端到端时延或 SLO，重复回访的 cache 增长也不能省略。<!-- source-family:SF-2026-ARXIV-2606-26631 -->

持续视频还可把 contextualization 的预算从 idle time 部分移到 query time：先以短窗口写 KV，问题到达后用各层检索的共同 token 候选，一次按时间顺序重预填这些视觉 tokens，只替换原读取集合中的对应 rows。[FrameBlend 的受限对照](https://arxiv.org/html/2610.29229v1)不是恢复完整历史的 exact KV，而是用查询相关重算换较少日常预填；原视觉 tokens 仍保在 CPU，跨层位置与替换身份也须一致。总处理费下降可伴 TTFT 明显增加，部分问答切片反退；存储、传输、选择、重算与窗口调优全计费。新query依赖、质量或响应deadline不合时，扩大原窗口、保留完整重算/读取与独立答案验收，不由少FLOPs或训练免费签发无损与交互SLO。<!-- source-family:SF-2026-ARXIV-2610-29229 -->

跨模型复用还多一层表示失配。即使同 family、同 tokenizer，源模型 KV 也不是目标模型的直接缓存；可先去除 position rotation，以校准的 ridge map 转到目标表示，再补回目标位置。Full/reduced-rank 映射的差额能提出 calibration 支持薄弱的方向与 token，选择部分 target 重算；这些 queries 仍读取全部 mapped/recomputed keys，因此重算比例不等总读取比例。<!-- source-family:SF-2026-ARXIV-2610-11358 -->

[受限 v1 对照](https://arxiv.org/html/2610.11358v1)以源模型已完成 Prefill 为计时前提，30% repair 仍支付 target Full Prefill 的一部分成本，低负载延迟反而比 native 更慢；逆向跨尺寸复用也有质量损失，多重算不一定充分修复。校准、源计算、映射、position 与 selector 均属于 artifact identity 和成本，不能授任意跨 family 或无损缓存。任务/表示不兼容、质量回归或前处理难摊销时，target Full Prefill 仍是基线。

还有一种设计不把源 K/V 翻译成目标缓存，而让较小的模型给目标指定层提供近似的注意力权重。[IAM 的受限对照](https://arxiv.org/html/2507.11953v1#S3)以共同上下文建立层映射，再用替代权重聚合目标层自己的 V，省的是该层部分 Q/K 工作与 K 驻留。读出的注意力权重不是可独立复用的 KV，也不能继承原模型输出等价。小模型本身仍付权重、KV、额外前向和注意力传递；可比较的是同请求、同质量约束下的两模型合计成本，而不是删掉多少目标 K。层对应或任务质量不稳定时，保留原生目标计算；原文长窗的 batch 和内存比例口径有冲突，不以表中数字批准上线。<!-- source-family:SF-2025-ARXIV-2507-11953 -->

跨模型交接也可以先由当前 query 决定转移哪些 source KV，再按目标模型的 physical KV head 分配容量，最后编译为 target 可读取的稀疏状态，而不是先翻译完整 cache 再逐点 repair。这里预算的单位是各层/head 的 slot 总和，不是去重 token 并集；同一个 token 可在多处占用。选择、容量分配和跨表示 compiler 是三份耦合资产，须共同绑定 source/target checkpoint、query、位置、预算和训练人口。<!-- source-family:SF-2026-ARXIV-2610-42116 -->

[ACCT 的有限同族模型对照](https://arxiv.org/html/2610.42116v1#S3)允许编译表示聚合后续 context，因此只交给完整 context 之后的 query/生成消费，不能复用为任意前缀的因果 cache。转换模块很快仍可能被 source prefill、query 处理、packing 和位置装配抵消；反向交接与短窗口有不省费反侧，任务质量也非全胜。校准/训练、source 计算、转换及 target query/decode 均计费；表示、位置或质量门不满足时，保留原生 target prefill、已验全量翻译或有限 repair，不从少 slot 签无损与全请求加速。

如果任务允许把跨段信息汇合推迟到用户 query，可在文档 KV 产生前就改变可见范围。[Block-Attention 的受限对照](https://arxiv.org/html/2409.15355v1#S2)在微调和推理使用同一 mask，令各文档段只做段内因果计算，末段 query 再读取全部已选文档。文档以固定起始位置独立产生 KV，请求侧对齐其 RoPE 坐标并计算末段。这样只要段内容、checkpoint、mask 与位置协议兼容，替换单段时就能重用其他段在这一协议下生成的状态。原训练模型直接切换 mask 时，Llama3 的四组 RAG 任务聚合准确率从 67.9% 降到 48.0%。按新 mask 微调后差距收窄，仍应逐任务核查质量。32K 总输入、50 token query 的计时预先缓存了所有检索段，应另计冷段编码、驻留、搬运和位置装配。需要保留文档之间的逐层条件依赖、模型版本失配或质量不达标时，回到兼容的完整上下文模型和 Prefill。<!-- source-family:SF-2024-ARXIV-2409-15355 -->

另一条分支不在在线请求中修复文档 KV，而在冻结 base 后，用共享 Header/Trailer soft tokens 包装各独立文档，离线蒸馏完整上下文下的续写分布。线上只对齐位置、拼接这些 packet，让 query 与后续生成读取组合 cache。它把文档重算成本换成 wrapper 训练与预缓存成本；文档内部仍没有看到其他文档，输出近似不意味着恢复了完整因果 KV。缓存身份因而须同时绑定 base、wrapper、chunk 与位置协议。<!-- source-family:SF-2026-ARXIV-2604-13226 -->

[有限模型与任务对照](https://arxiv.org/html/2604.13226v1)保留了 Qwen 在 MusiQue 相对 Full Recompute 的质量差距；单域 Hotpot 与跨域训练结果不可混为同一条件。线上指标包含 CPU→GPU cache 传输，却排除了离线训练/预缓存，额外 wrapper row 也占存储与读取预算。它更适合文档反复复用、近似质量可验收的负载；模型或 wrapper 升级须失效重建，跨域质量不足或因果依赖较强时，选择性 repair 或完整 Prefill 继续成立，不能采用“免重算”作为全部成本为零的承诺。

若允许每份文档的KV本身成为可学习前缀，组合能力还应在状态生产时训练，而不只在读出端适配。冻结base、仅优化各文档KV时，可让训练样本有时只见相关前缀，有时经attention mask同时看见相关与干扰前缀，按带原文上下文的teacher分布蒸馏；这不是重建原文逐token的exact KV。[一项多前缀训练分支](https://arxiv.org/html/2606.04557v1)把这种可见性分布与GPU驻留池联动：只从驻留文档采样，轮换CPU/磁盘状态，按每份前缀实际收到的更新数warmup，而不是用全局step假定全部状态同龄；query位置offset也随当步active前缀的KV总长度重算。缓存artifact因此须绑定base、文档与合成目标、组合mask/规模、训练及每对象优化状态、位置协议，不能把独立训练完毕等同组合已验收。

组合训练的覆盖范围仍是边界：受限20文档对照中，独训前缀在全量混合时准确率明显下降，扩大训练可见组合后改善，却不证明任意集合可拼、顺序不变或知识隔离。检索漏召回、蒸馏遗漏/错误以及数值与实体绑定继续限制回答；较少prompt tokens不免检索、合成/训练、optimizer状态、轮换传输和query/decode读取费用。现有证据仅单一8B模型与英文任务、prefix式单轮读取，中途插入新前缀会使历史位置失效并需重算。应同时验oracle与真实检索、训练内外组合和完整质量/成本；文档或模型改版、组合外推或质量不合时，重训/重建并保留原文RAG或完整Prefill，不以“可插拔”签发无损更新、可靠删除或访问隔离。<!-- source-family:SF-2026-ARXIV-2606-04557 -->

还可在离线编码前声明有限的关系闭包，而不是先完全独立编码、线上再猜哪些 row 需要修复。对于有显式 primary/foreign-key 关系的表集合，可在已核为 acyclic 的依赖图上按拓扑顺序联合编码相关表，再把 table packet 对齐位置交给线上组合；FK 不天然形成 DAG，也不涵盖任意 query 的语义依赖，去除再补 position 更不恢复各层缺失的 full-context hidden state。[有限 Text-to-SQL 对照](https://arxiv.org/html/2601.08743v1)仍有 BIRD 质量损失，training-free 配置损失更大，全 test 累计 TTFT 不能当单请求 P99。缓存身份须绑定关系/schema、model、mask-training 与位置协议，离线 precompute、调优、重排、传输和重建一并计费；依赖缺边、出现循环、改版或质量不达标时扩大联合编码边界，必要时完整 Prefill，不能让 schema relation 自证完整因果闭包。<!-- source-family:SF-2026-ARXIV-2601-08743 -->

第三种接口不拼接或修复文档 KV，而保持各 contextual expert 与 empty-prior 共 N+1 条 stream 独立，在 Decode 的 logit 读出面融合；选出的同一 token 再追加到全部 stream，下一步共享生成 history，却仍没有文档间完整 attention。Retrieval prior 与 context-minus-prior contrast 只是读出选择信号，不是事实 confidence，也不认证跨 expert 的 raw-logit offset 可比；缺少候选证据或低 rank 真证据受压时不能靠融合恢复。[受限 RAG 对照](https://arxiv.org/html/2601.08670v1)中完整 context 仍有更强任务，synthetic one-secret workload 的 latency 不能与另一套 QA 质量拼成无损 SLO。该接口要求 logit/internal access，每步全部 stream 的 forward、history KV、离线建库与更新均付费；跨文档合成不足、信号失准或多路算存不合算时，回退完整 context Prefill 或已校准的 causal repair，而不是把读出汇合称作恢复原 KV。<!-- source-family:SF-2026-ARXIV-2601-08670 -->

文档内容发生原位编辑时，问题比独立 chunk 拼接更具体：编辑点之后的 KV 已由旧 token 参与计算，即使“重要性”分数很低，也可能沿连续因果链污染后续状态。受限实验显示，按重要性零散挑位置不如从 edit point 连续重算到结构边界；它用 13–21 倍于完整 Prefill 的作者侧前向成本优势，换取对依赖链长度的强假设。该规则只覆盖单一、连续、等长且答案相关的编辑和约 8B dense 模型；多编辑、长度变化、跨 block 依赖或高风险请求仍必须扩大 repair frontier 或回退完整 Prefill。

若协议允许保留旧文、另附更正，问题又变了。[字段修订与技能拼接对照](https://arxiv.org/html/2606.17107v1#S4)中，只改字段的 K/V 后，后文仍可能传递旧结论；显著的追加更正可以让读者改判，但旧状态并未消失。另一实验把独立编码的技能段重旋 Key 后拼入，测试下一词和任务决策；即使决策不变，logits 相似也不是相等。前者改变输入，后者依赖接缝处遗漏的条件能否在读取时补足。要求原位修订后的精确状态时，两者都不能取代从改动点开始的完整回放。

当受到影响的是几段相隔很远的状态，选中同一批位置也不等于获得同一修复结果。若先重算下游窗口，它会再次读到尚未修好的上游 K/V；稍后只把上游换成新值，并不会让刚写入的下游状态自动更新。[EPCR v1 §3.2–3.3、§4.3](https://arxiv.org/html/2612.38268v1#S4.SS3) 先修编辑入口，再让所选窗口按前缀次序向后重放，以同位置、同预算对比独立或反序重放。所测编辑任务支持把**修复集合与执行顺序分别验收**，不证明未选中的依赖已全部恢复；需要精确续算、依赖范围不可核或采用未验证的递归状态模型时，仍应扩大重算范围或完整 Prefill。<!-- source-family:SF-2026-ARXIV-2612-38268 -->

### 从 Chunk 命中到有上下文的选择性重算

设提示顺序为 `[文档甲，文档乙，问题]`。单独缓存乙时，它没读过甲，因而深层 K/V 可能与完整计算不同。乙本来就不该读后面的问句；“离线没见过问题”限制的是能否提前选好**本次问题最需要修复的行**。反过来，只把问题独自送入选择器，它也可能不知道甲、乙中同名对象究竟指谁。

完整重算最直接；若只想修一小部分，[一种选择器](https://arxiv.org/html/2604.08585v1)先让 Query 读取 CPU 保留的少量高 Key-norm anchors，再从 SSD 读取关键中间层的 Key，用带文档上下文的 Query 选择待重算 token；随后将第i层的选择性重算与第i+1层 KV 预取重叠。Radix chunk identity 决定缓存对象，绝对位置与 causal mask 决定合法访问；二者都不能证明未重算 KV 与完整 Prefill 语义等价。

收益来自缩小重算集合并隐藏存储传输，代价是 anchors 的代表性、关键层选择、selector miss、跨层流水线与 SSD contention。论文单 A100、多跳 QA 的平均 ROUGE/TTFT 证据支持这个近似分支在受测重算比例下成立，不证明任意任务质量不变；部分比较器由作者模拟，不能当独立实现复现。低复用、顺序敏感、selector 偏差明显或严格 correctness 优先时应退回更大重算集合或完整 Prefill；Ch46 的动态组批还必须单独验收这条流水线在混合请求中的资源竞争。<!-- source-family:SF-2026-ARXIV-2604-08585 -->

Anchor与关键层也可以是离线校准的配置，而非永久固定的高Key-norm与单中层规则。一条[同家族扩展](https://arxiv.org/html/2606.05875v1#S3.S2.SS3)用带答案位置标签的独立材料，在固定token选择预算下比较证据覆盖，再选择anchor评分/比例与少数关键层；这个覆盖率只诊断选择器，不能证明多跳支持链完整或最终答案无损，也不等线上重算比例。配置须绑定模型、校准人口、anchor规则与层集合，保留原位置；query仍要运行至所选最深层、读取这些层的完整context Key，完整PIC的驻留和后续加载也未消失。原文Top-3默认与Top-1端到端消融并未闭合为统一最优配置，因此不照录固定recipe；准备/profile、selector、传输与独立质量回归都计费，分布漂移或净费用不合时，保留原已验规则、扩大观察/重算或完整Prefill。<!-- source-family:SF-2026-ARXIV-2606-05875 -->

选择待重算token还隐含一个粒度假设：同一位置的所有head一起恢复。如果不同head需要修复的位置不一致，共同token集合会合并各自需求；另一条[受限head-aware复用分支](https://arxiv.org/html/2606.06256v1#S4)因此把同一chunk在新前缀下的有效性拆到layer/head：对前缀敏感的部分作更多恢复，对经校准的局部head保留较多旧状态并作有限修复。RoPE位置对齐与上下文恢复仍是两件事，离线global/local角色也只是受测分布的配置，不是未来query的有效性证明；chunk命中不能作为所有head共同的可直接读取许可。

执行层还须携带head角色、原/新位置、有效范围与修复状态，让分页和kernel按已声明的异构长度读取，而不是仅给dense tensor附一个mask就记下物理节省。该分支也可对部分token跳过FFN更新，但这改变的是近似恢复路径，不能继承相同稀疏pattern的数值接近作为原dense模型无损保证。离线预填/profile、位置变换、修复、packing和传输都计费；原文物理布局microbench、未集成该布局的服务切片及容量推算须分开验收。角色漂移、上下文依赖、质量或全费不合时，扩大恢复集合、保留普通prefix复用或完整Prefill，不由少FLOPs/bytes放行端到端收益或服务SLO。<!-- source-family:SF-2026-ARXIV-2606-06256 -->

### 非 Prefix 复用必须绑定 Position-aligned Segment 与 Correction State

exact prefix sharing 仍须满足前述完整 identity、授权与读取就绪合同，而不只是模型、tokenizer、position 与前缀字节一致；交错对话或共享片段位于不同位置时，
直接复用会混入错误 positional/context condition。受控分支把 cache key 扩展为 segment identity、source/target position、
surrounding-context revision 与 correction policy：只共享可对齐片段，对受上下文影响的边界执行选择性修正，并记录哪些
pages 仍是 approximate state。

片段级共享扩大命中范围，却增加匹配、校正计算、碎片和错误复用风险；修正器不可用、位置/conditioning seam 不可证明，
或高风险请求要求 exact state 时，应回退 exact prefix reuse、dense recompute 或 full attention。作者结果仅证明所测
runtime 与 interleaved workload 下的受限收益，不构成任意 segment 的语义等价性。

选择性修正还须说明由哪些query提出重算：交错输入中，新token本来就要执行完整attention，可用这些Sparse-Q的attention信号选择旧segment中需要重算的token，并让早层保留full、后层再切sparse。位置旋转只能校正K的坐标，不能证明旧context下的hidden/V已等同新上下文；因此这是质量受限的近似路径。Virtual block索引可不复制KV，但真正命中后为新请求分配physical pages并copy/align仍消耗HBM与带宽。作者cache-building后再evaluation的有限任务对照也有质量反退；阈值、命中、并发或预算不稳定时应回退完整recompute，不能由非prefix命中率批准无损或在线SLO。 [具体实现与评价](https://arxiv.org/html/2606.01751v1#S3) <!-- source-family:SF-2026-ARXIV-2606-01751 -->

<!-- source-family:SF-SPARSEX-SEGMENT-KV -->

多模态重复请求还会出现另一种 staleness：视觉内容相同，但前置文本、问题或 image ordering 改变，导致 exact-prefix
cache 不能直接命中。全量重算最稳健；预算受限时，可以把旧 visual KV 当候选状态，只对当前 query 下预计残差变化大的
token 做选择性 refresh。重要性至少同时考虑 cached-key 对新 query 的相关性、value contribution proxy 与 image-level
relevance，避免 raw attention 把预算浪费在高权重但低贡献 token，或忽略真正相关的另一张图。

这不是跨 prompt 的无条件 KV 复用：refresh mask、old/new prefix identity、image boundary 与 query revision 必须进入
cache contract，未刷新的 token 仍是有偏近似。`arXiv:2609.05821v1` 在静态图像/文档、三个 VLM backbone、batch=1
的 compact runtime 中报告 10% refresh budget 保留 full-prefill 五数据集平均质量的 97.0%～99.5%，并在一个
MMLongBench-Doc latency subset 上得到 2.99× TTFT；论文未测试 video、streaming、长程 Agent 或 continuous batching，
也保留完整 cached visual KV 的存储成本。动态输入、selector 漂移或质量证据不足时应回退 full prefill。

<!-- source-family:SF-2026-ARXIV-2609-05821 -->

### 固定缓存 Producer，适配读取它的 Consumer

缓存能被正确搬运，也不等于模型会按完整 Prefill 的方式读取它。把多个 document、skill 或 memory 分别独立 Prefill，便于提前准备与跨请求复用，却省去了它们共同出现时的跨 artifact conditioning；只对齐位置不能保证补回这种差异。在允许离线适配模型的情况下，可以固定 artifact 的 K/V producer，仅在未缓存 prompt 和新生成 token 上学习 query projection 的低秩修正，沿原 normalization/RoPE 读取旧缓存，再把修正合并到查询权重。这样改变的是 cache consumer，不是重写已保存的 artifact；online hidden state 和新产生的 KV 仍按适配后的模型演进。

这一分支需用完整上下文 teacher 的响应分布训练，增加适配、数据与模型身份管理；它没有免费恢复原模型的精确计算。Query-side 修复能否弥补损失，取决于任务、模型和缓存条件，不能由“values看起来相似”直接推出；独立缓存、full Prefill 和部分重算仍是不同取舍。[ATTUNER 的受限对照](https://arxiv.org/pdf/2609.36722v1)支持 full-attention Qwen 的这种接口，在某些跨域任务仍退步，也未覆盖三类 artifact 混合。其 warm-cache TTFT 包含加载/装配与在线计算，但排除离线缓存构造，不等于全生命周期成本或并发 SLO；模型/适配身份变化、质量回归或分布迁移时，应使不兼容缓存失效并回退完整 Prefill。
<!-- source-family:SF-2026-ARXIV-2609-36722 -->

### KV 从生成私有状态演进为受约束的下游读出接口

KV Cache 最初只是生成器自己的加速状态：同一个模型继续 Decode 时，复用已经算过的历史表示。若另一组件需要评价一条 trajectory，最稳健的旧方案仍是把文本交给独立 verifier 重新 Prefill。这个接口与 generator 的内部布局解耦，允许异构模型与不同信任域，也保留一定错误独立性；代价是每次评分都会重新编码已经由 generator 处理过的长度 (L) 历史。

当长 trajectory 在 test-time search 中被反复评分，而且 generator KV 仍然存活时，可以增加一条更紧耦合的 Alternative Branch：compatible verifier 切换到同一 base architecture 上训练的 readout adapter，追加一个 verify query，直接从现有 K/V 读取 reward proxy。此时被消除的是重复 Prefill，不是评分本身；单次 readout 仍需遍历历史状态，也不能把作者报告的 scoring FLOPs 或单次 latency 比例外推成端到端 Agent 加速。

这项优化改变了 KV identity contract。过去只需证明 cache 与当前 request 的 model、token、position 和 layout 相容；跨组件读取还必须绑定：

```text
generator checkpoint
+ verifier adapter / readout head
+ tokenizer and position / RoPE semantics
+ dtype, cache layout and kernel contract
+ search branch lineage
+ allocation generation and lifetime
= reusable verifier input identity
```

Verifier 只拥有 score readout，不拥有 trajectory truth；Search 决策层决定分数怎样影响 pruning，Evaluation 层仍需校准该 sensor 并与 executable result 或 outcome evidence 分离。若 checkpoint、布局或 branch identity 不匹配，错误可能表现为看似合理的分数而不是显式崩溃。因此 cache 在读出完成前不能被回收或迁移到不兼容表示，读操作也不能污染其他分支。

对 KV 反向传播并直接修改 latent state 是另一条 Experimental 分支，不能与只读评分混在一起。它引入 reward hacking、不可解释 mutation、跨分支污染和 rollback 责任；必须使用 Copy-on-Write、版本化 branch state 与独立 outcome verifier。跨模型、跨信任域、cache 已释放、布局不兼容或需要更强独立复核时，重新 Prefill 的 text verifier 仍是正确方案。

### 稀疏 KV 保留的是派生状态，不只是被抽样的 Token

Full-context KV 把每个源 token 对应的派生表示都保留下来，最容易解释和回退；简单 token sampling 则默认“删除源
token 就删除了它的语义贡献”。Contextualized KV 打破了这个直觉：下游位置已经通过 attention 汇聚上游 observation，
因此一个被保留的 downstream row 可能仍携带某个已省略 event 的信息。稀疏 materialization 的对象于是从 token
subset 演进为 **derived-state interface**：

```text
source event + role / provenance
→ model-contextualized positions
→ selected downstream K/V rows
→ bounded readout under fixed model / position contract
→ full-context fallback when evidence is insufficient
```

这不表示源 token 已被无损压缩。Donor-row swap 一类 causal intervention 只能证明所测 model、payload 和 question
中存在信息通道，不能证明任意数字、verbatim span、模型或位置变换都可恢复。Cache identity 除 checkpoint、tokenizer、
RoPE、dtype 和 layout 外，还必须保存 event role、source lineage、materialization rule 与 selected model positions；否则
相同 row index 可能对应不同派生语义。Selection、position policy 或模型变化时应 invalidation，readout 不确定时回到
完整 Context，而不是让 sparse state 自证充分。

收益是减少 retained rows，代价是 lineage metadata、选择错误、位置脆弱性、不可解释的遗漏和新的 fallback cost。
事件稀疏、问题只依赖可聚合语义且模型合同冻结时，该分支可能成立；verbatim/numeric correctness、跨模型复用、
高风险证据或兼容性不足时，FullKV / 重新 Prefill 仍是正确基线。

压缩时已知什么，决定这份 KV 能复用给谁。按具体 query 选择保留项，需要等请求到达；如果语料快照稳定，任务已知而具体 query 尚未到达，就可以在同一模型和压缩配置下，先用固定的任务描述与可选的少量示例逐块压缩。每轮同时读取先前保留的 KV 和新语料块，再选择下一轮要保留的状态；同一任务的新 query 可以复用这份结果。[Beyond RAG 的受限实现](https://arxiv.org/html/2503.04973v1#S4.SS2)中，ZS 与 FS 不看实际请求；FS+Q 则把当前 query 带进选择过程，压缩仍在请求路径上，不能当作同一份离线缓存跨请求摊销。

验收时分别比较单点查找和分散证据组合。[该对照的 Fig. 12](https://arxiv.org/html/2503.04973v1#S8)量的是到首 token 的时间（TTFT），预建 FS 的结果不含离线构建，也不等于生产 SLO；构建能否摊销、状态驻留和更新的成本需要另算。LongBench v2 的 Full Context 在输入超窗时只保首尾，不是读完原文的上界。语料、任务或压缩配置变化时重新核验覆盖；单点检索已达标、需要精确回引原文、压缩状态不足以作答，或复用次数摊不薄构建费时，仍保留检索或原文回读，不把任务条件化压缩当作通用替代。

#### 摘要文本不一定是派生 KV 的充分恢复材料

一种压缩路径让模型在读取原 block 时生成 summary，再删除原 block，只保留这样构造的 summary KV。它省去被淘汰的 rows，却留下受原历史条件化的派生状态；同一段 summary 文本在没有原 block 的情况下重新 Prefill，并不保证产生相同 KV。因此恢复合同要区分保存兼容 KV 与其构造身份、保留足够历史重建，以及只从 summary 文本重启这三条路径；最后一条可以是有用的有损 fallback，但不能假称 exact resume。

这增加 checkpoint/缓存版本、构造历史和位置兼容性的维护成本，也暴露摘要遗漏、模型更新和 text-only restart 的质量风险。[受限对照](https://arxiv.org/html/2604.09852v1)中，normal 与 restart 分别使用64与8次重复，差值只能支持恢复接口需要单独测量，不是严格匹配预算的因果幅度或无损证明；训练后部分任务也退步。若只需可读语义、允许重新验收答案，text-only restart 较简单；verbatim、数字、严格续算或来源不足时，应保存兼容状态或回退原历史重新 Prefill。<!-- source-family:SF-2026-ARXIV-2604-09852 -->

#### Sparse Event-KV 是可重建的派生状态，而不是被抽样的原始 token

事件化 KV 通过变换、聚合或选择把 dense history materialize 为稀疏状态。它应保存 derivation identity、source span、生成 revision 与重建路径，读取者只能在对应 query/模型合同下消费。把它当普通 token 子集会丢失变换语义，也无法在误差超界时定位回退。

稀疏状态降低 resident memory，却增加构造、metadata 和 query mismatch 风险。证据不足或 derivation 过期时回退 dense KV/full recompute。

<!-- source-family:SF-2026-ARXIV-2607-23693 -->

## 读取、保留与淘汰：先问决策时知道什么

完整 KV 放不下或读得太贵之后，不能直接从某个 importance 分数跳到“删除历史”。先分清三种动作，才能知道失败时还剩什么恢复材料：

| 动作 | 改变什么 | 没有自动获得的收益或保证 |
| --- | --- | --- |
| Sparse read | 本步读取的 row/page 集合 | 原历史仍可能全部驻留，少读不等少存 |
| Eviction/compaction | 后续可直接读取的保留集合与物理布局 | 错删证据不一定能恢复，少 token 不等页已释放 |
| Offload/recall | 同一状态的物理位置与就绪时间 | 原件可恢复不等本步选择 exact，也不等搬运更快 |

三者可以组合，但不能用一种动作的结果给另一种授予正确性。尤其要区分“当前 query 已知的单次读取”与“未来 query 未知时对共享历史作不可逆保留决定”；前者的选择结果不能冒充后者的未来效用真值。

甚至不改变读哪些行，也能改变这些行被读几次。CPU 上一个前缀命中后，后缀注意力还要消费历史 KV；若同一组的多个 query 分块先后从共享缓存取同一段，命中没有消除这段重复传输。[TileKV 的 AMX 实现](https://arxiv.org/html/2612.12029v1)把共享历史的 query 组织在一起，每段 KV 在内核中复用；窄块可以直接消费 INT8，较宽块仍有转换，但不必每用一次都重转。它再用预测的 KV 读取时间约束这一轮批量，把注意力读取和 token 数的预算分开。收益要分缓存容不下时避免重算、全命中时片上数据重用、以及 TPOT 下仍能服务的负载三笔；首轮等待可能变长，不能用过载时的 goodput 倍数宣称每个 token 加速。<!-- source-family:SF-2026-ARXIV-2612-12029 -->

当前 query 已知时，可以先少读每条 K，再决定哪些历史条目值得完整读取。[SparQ 的受限实现](https://arxiv.org/html/2312.04985v1#S3)按当前 query 的幅度选一组坐标，用少数 K 列给全历史粗排，再读取高分条目及保底近邻的完整 K/V；没读的部分用 V 的均值近似，不能当成精确结果。历史仍保留，若 K 为列扫描与行读取各存一份，反而增加驻留和写入。应同时验粗排覆盖、尾部任务质量、真正传输量与端到端时延；字节比不替布局开销或质量回归。<!-- source-family:SF-2023-ARXIV-2312-04985 -->

稀疏读未选中的 KV 页仍可保留；可以给最近若干步存下近似 attention 输出，不要求当步补回所有未读页。若后续步骤已为自己取回此前未覆盖的页，可对窗内旧位置做补算并重投影，更新供后续续写使用的后层 KV。[RetroAttention 的受限实现](https://arxiv.org/html/2508.09001v1#S3.SS3)需绑定页去重与位置、层以及写回窗口；同一历史位置的 Query 会随跨层重投影更新，合并不同更新时刻的部分结果只是近似，不等恢复精确的原因果计算。不会更改已交付文本，也不能把改写过的缓存当跨请求可共享的原始状态。短窗输出缓存、掩码、补算、写回和读取冲突均计入真实费用；质量或净收益不稳时，保常规稀疏读、更多原 KV 或原密集路径，不以有效暴露推低显存和生产延迟保证。

<!-- source-family:SF-2025-ARXIV-2508-09001 -->

还有一种缺口不是页没取回，而是历史 token 提前退出，深层 K/V 从未产生。若后续 token 需要进入深层，[FREE](https://arxiv.org/html/2310.05424v1#S5.SS2)可将积压位置的浅层表示与当前位置合批，按原因果顺序真正执行剩余层，再发布相应深层状态。浅层 K/V 的维度就算相同，也不能直接当作深层状态。相同浅深结构和 0.5 退出阈值下，SAMSum 的 ROUGE-L 在复制与补算两案分别为 43.92 和 48.65；这不是逐 token 等价证明，也不撤回先前已经发出的文本。应独立核算浅层表示驻留、连续浅出后突发补算的峰值及输出回归，收益不稳时回退固定全深。退出资格和质量门见 [Ch49](49-tensorrt-llm.md#提前退出与动态深度必须保留未执行状态的边界)。<!-- source-family:SF-2023-ARXIV-2310-05424 -->

在这三种动作之前，还可以控制新状态是否进入长期池。完整写入为未知的未来 query 保留最大余地；当长历史的写入和驻留成为负担，可在产生 KV 时按 head 预测后续用途，近期 ring 仍完整保留，条目离开窗口时只把越过门限的 KV 晋升到全局页。这是长期写入准入，不是让低分 token 从未写入，也不同于每次 query 从已持久化的历史选读，或再淘汰全局历史。训练出的分数可能漏掉延迟很久才有用的证据；模型、阈值、窗口和各 head 的页身份要能追踪，晋升拷贝与不齐长的读取也要计费。[Write-Gated KV 的受限对照](https://arxiv.org/html/2512.17452v1#S4.SS3)分别验证了指定 32k 任务的质量与单请求模拟稀疏的系统开销，不能合成更长上下文的无损或生产 SLO 结论。任务分布漂移或重要历史不可丢时，保完整 KV、只稀疏读取，或保可恢复副本。

离线压缩常能看到未来 query，在线 Agent 在当前轮却不知道下一步需要哪些历史状态。若用离线 oracle 的 proxy 立即压缩，系统会把未来才显现的重要 token 不可逆删除。更稳健的分支是延迟压缩，或先把低把握区间降到 quantized/recoverable tier，等真实 future query 到来再决定恢复或删除。代价是额外驻留、dequantization 与 bandwidth；内存极紧或短会话下，直接 eviction 仍可能更合适。
<!-- source-family: arxiv:2608.00902v1; daily: 2026-08-04; semantic-body-binding: online-compaction-information-timing -->
<!-- source-family: arxiv:2608.05326v1; daily: 2026-08-07; semantic-body-binding: recoverable-kv-eviction-state -->

### Eviction 还要选择何时提交，而不只是选择删谁

立即按当前 score eviction 反应快，但未来 query 尚未显现；无限延迟则失去内存收益。fixed-lag 或估计式策略把 eviction 写成时间轴上的 commit：先观察一段后续证据，再决定是否永久丢弃，并显式计算等待期间的 resident cost。

负面结果同样重要：当相关性弱、lag 成本高或 workload 快速变化时，估计并不优于简单 recency。系统必须按 query distribution 和 SLO 校准 lag，超界时回退 LRU/保守保留，而不能把复杂 estimator 当普遍改进。

<!-- source-family:SF-2026-ARXIV-2607-24667 -->

### 全局容量上限之前先保护结构边界

按 attention score 淘汰 KV，能在固定容量下优先保留“看起来重要”的 token；但 prompt 开头、指令边界、modality delimiter 等结构位置一旦被驱逐，后续 score 已无法恢复丢失的语义锚点。更稳健的控制顺序是先声明不可驱逐/最低保留区域，再让 selector 在剩余全局预算中竞争，而不是期待更复杂打分补救结构破坏。

结构保护提高退化下限，却减少可供动态选择的容量，并依赖正确识别边界；保护过多同样会挤压近期上下文。边界未知或 workload 不匹配时，回退无损 KV、扩大预算或关闭 eviction。exact-v1 只支持其 globally capped harness、所测模型和 eviction policies，不证明跨架构、长程任务或生产 SLO 中“保护总占优”。

<!-- source-family:SF-2026-ARXIV-2605-18053 -->

保护少数结构token仍不能确保多条指令按同一速度退化。另一条控制分支先把prompt分成明确的指令spans，在同一总KV预算内按span长度分配保留数，再在各自区域内评分淘汰；需要白名单时，也先从原预算扣除必保项，而不是免费增容。[多指令压缩的受限对照](https://arxiv.org/html/2510.00231v1#S3)显示，所测两模型、五种淘汰策略的退化同时依赖指令顺序、内容选择和保留偏置，普通任务均分可掩盖防泄漏指令先失效。等保留率只约束token份额，不保证等语义效力；极端删除后的较低泄漏分数也可能只是目标文本已丢失，而非防护恢复。Span识别、分区评分、sink和取整、gather及全部生成费用仍需验收；边界不明、必须遵守的约束不能丢失或质量不合格时，扩大预算或回FullKV，不把局部ROUGE-L/指令指标当权限隔离或生产安全证明。<!-- source-family:SF-2025-ARXIV-2510-00231 -->

没有可靠的结构位置可供划分时，保护域也可以随已观察的注意力变化。先将历史注意力波动最大的若干 token 移出本轮可淘汰域，再在域内淘汰按观察次数归一后均值最低的项；低均值和是否允许淘汰是两个判断，波动也不能证明未来必读。[RoCo 的受限对照](https://arxiv.org/html/2402.06262v1#S4.SS3)在 Llama2-7B-Chat 的 CNN/Daily Mail 摘要、0.5 压缩率、仅 prefill 淘汰的设置下，以相同均值评分比较近期窗口与波动保护，不能拿来证明 decode 时延或生产吞吐。保护项仍占总预算，每个 head 的注意力累加、平方和、观察次数及其更新和选择都要计费；波动证据不足、保护挤占容量或质量回归时，保留已验证的近期窗口、扩大预算或回 FullKV。<!-- source-family:SF-2024-ARXIV-2402-06262 -->

### Eviction 不能只看 Attention Mass

小 attention weight 并不等于对应状态无关紧要：它仍可能与大幅 value 相乘，形成不可忽略的输出贡献。KV 淘汰因此要估计删除后的实际贡献或误差上界，而不是把归一化权重直接当作重要性。阈值必须随模型、层、上下文和质量目标校准；没有跨负载验证时，所谓“低权重安全删除”只是启发式假设。

表示中还能解码出像素或文本，也不等于该状态被当前任务因果使用。Decodability 只能证明信息仍存在，只有 matched intervention 才更接近 causal utility；即使如此，冗余表示也会隐藏单点消融的影响。Eviction owner 因而应把 attention、decodability 和 intervention 都当作 sensors，以任务质量和实际释放 bytes 验收，不能让任何一个 proxy 独自拥有删除权限。

<!-- source-family:SF-2026-ARXIV-2609-13012 -->
<!-- source-family: arxiv:2608.21541v1; semantic-body-binding: attention-mass-is-not-eviction-safety -->

重要性传感器本身也有执行成本：需要显式 attention weights 的评分路径可能迫使原 fused attention 退回 eager，因而“减少 KV”与“更快执行”并非同一结论。另一条分支从正常 forward 暴露的相邻 token residual-state 差值构造评分，以因果滑窗的均值和尺度校正位置趋势，再组合选定层的局部偏移；每个 token 生成时确定并冻结分数，淘汰时只读取这份派生 metadata，不索取完整 attention matrix。这样改变的是重要性信号的取得路径，不让表示突变自动成为语义正确或真实关键步骤的证书。

[EpiKV 首版的受限对照](https://arxiv.org/html/2606.26472v1)只支持一个 32 层 reasoning model 的这条实现分支：较简单任务的层位规律会改变，固定正负层带不能跨模型照搬；未校正分数还混入位置趋势。各基线保留的 prefill/sink/recency 不同，小题集的一题差额不隔离评分优势，较紧预算仍有反退。隐藏态读出、滑窗统计、排序与 gather、保留原 logical positions 和全部生成都计费；attention 不物化也不等生产 vLLM 吞吐已验。层位、结构保留或独立质量失配时，提高预算或回 FullKV，允许成熟 attention-based 策略在其可承受执行路径上共存。<!-- source-family:SF-2026-ARXIV-2606-26472 -->

### 从统一额度到随 Workload 变化的保留预算

FullKV 把每个历史位置都视为可能影响未来 token，在短序列、correctness-first 或 HBM 足够时，它仍是
最清晰的基线。传统 eviction 通常根据 recency、frequency、固定窗口或局部 attention 近似未来效用；
当每个输出 token 都是交付结果时，这个假设相对自然。

“删哪些位置”和“这一段最多能删多少”是两个决定。若压缩时尚不知道后续问题，可先为一个保留策略离线测量不同上下文、不同保留率下的答案负对数似然（NLL）变化，再用原上下文自身的 NLL 估计本次应保留多少；在线不需要事先取得答案，也没有观测到这个具体问题的真实损失。[Compactor 的受限对照](https://arxiv.org/html/2507.08143v1#S3.SS5)以 RULER 样本拟合，UUID 检索这类精确标识序列比常规文档更难压缩。作者的阈值是代理预算，不是逐问题质量保证；原文的优化式与反演叙述不一致，此处不照录求解规则。LongBench 的均值近似与局部打分时间也不等生产延迟或总显存收益。原 Prefill、打分、压紧、校准和回退都计费；高风险精确检索或输入漂移时，保 FullKV 或采用独立验证过的保守预算。<!-- source-family:SF-2025-ARXIV-2507-08143 -->

更细一点，可以让每层分别回答“用谁的分数挑行”和“给我多少行”。若答案跨三个位置，一个头把注意力分散给三者，逐位置只看最高峰可能给它零次命中。[一种校准办法](https://arxiv.org/html/2606.24467v1#S3)在答对的生成步上累计整个答案跨度的注意力，找出负责提名的头；线上由这些头在观察窗内汇总、池化并平均分数，选出层内共用的一组位置。层间分额度则另看压缩后相对完整注意力输出的偏差，先守住上下限，再把余量倾向误差大的层。答案标签只在校准时可见；检索头换了职责，旧分数就不能直接沿用。

怎样知道收益来自换了挑法，还是多给了几行？固定总量，分别反转层间的策略排序和额度排序。[PolyKV 表 3](https://arxiv.org/html/2606.15157v1#S4.SS4)在两种 8B 模型、平均每层 512 的 LongBench 对照中，反选 Prefill 策略会丢分，但固定 SnapKV 后按熵或困惑度敏感性多给额度，在 LLaMA 上略有利，在 Qwen 上反而不利。若只有挑行信号稳定，就保留等额分配；两者都不稳时再扩大预算或恢复完整历史。

长 Chain-of-Thought 改变了 workload objective：大量隐藏推理 token 只是通向最终 answer 的中间状态，
局部 attention 强度未必等于对最终答案的因果贡献。由此可以形成一条更细的设计路线：为 KV entry
维护 attention hit 的 recency/frequency proxy，在 cache 压力下优先保留分数较高的项，并根据各
layer/head 的聚合信号重新分配 budget。它从“所有层头使用相同额度”推进到 adaptive allocation，
但没有获得读取最终答案贡献的 oracle。

```text
FullKV
-> uniform/window/attention-proxy eviction
-> reasoning-workload-aware recency/frequency proxy
-> adaptive layer/head budget
```

这条路线的关键边界是：attention score 只是在线可取得的 proxy，不是 causal importance。错误淘汰是
不可逆的，可能删除稍后才生效的证据；per-entry score、per-head budget 和动态长度还会增加 metadata、
fragmentation 与 kernel layout 成本。PagedAttention 以 block 为物理管理单位时，token-level utility
也必须映射为可执行的 block decision，不能假设论文中的逻辑淘汰会自动转化为端到端吞吐收益。

因此 workload-aware eviction 应带有明确的 model/workload revision、budget policy、fallback 和
quality regression test。没有可靠 proxy、推理链较短或错误代价很高时，FullKV 或规则更简单的静态策略
仍然成立；有压力时也应先比较 recomputation、offload 与 admission，而不是默认删除历史。

Attention-pattern classification 还可以从经验 taxonomy 推进到 temporal mechanism：若相邻 query 表示稳定，
结合 key continuity 与 relative position，attention 往往呈可预测的局部移动；query similarity 较低的层则可能
需要更多 retrieval budget。这个 signal 可用于 per-layer KV allocation，却仍只是 retention proxy，不能证明某个
token 不重要。模型、RoPE、domain 和 abrupt tool/code transition 都会改变 continuity；动态 statistic、窗口和
budget policy 必须进入 cache identity。静态均匀 budget 在 workload 稳定或校准不足时继续成立。

对连续GUI截图，时间信号也可以来自最新帧能否近似覆盖历史key方向，而不是只看相邻query是否稳定。一个受限分支从当前截图的key构造低秩QR子空间，以旧截图key投影后的正交残差提出非冗余候选，再结合attention和residual-stream norm对视觉KV排序；文字token仍沿自己的attention路径。[GUI-KV的精确v1](https://arxiv.org/html/2510.00536v1#S3)在其GUI负载中用统一层预算作基线，但norm与子空间残差都只是读取代理，不能证明历史事件已被新截图覆盖，或各层预算相同总是最优。<!-- source-family:SF-2025-ARXIV-2510-00536 -->

这条路径省的是被选择的视觉KV，不是原观察的证据责任。QR秩、百分位门、截图窗口和位置/索引身份应随配置保存，打分、分解、gather与质量回归全部计费；极低预算、较多截图或不同模型仍可退步，norm也不是所有预算下最强的saliency。作者MFLOPs/token比较不等实机时延、显存峰值或并发收益，正文top分文字与集合不等号的方向差额也未由代码核实，因此不照录为完整kernel recipe。旧帧关键细节、投影资格或净质量失配时，扩大保留集合、回读原截图或重建FullKV，不由更小残差签发安全淘汰。

当长输出要求每步检查容量，保存一串历史 query 或累计 attention 也会成为 critical-path 状态。另一条 training-free 分支只取当前 query，将每个 token 的 attention weight 乘 value 向量的 L1 norm 作为保留 proxy；以相邻 query 近似未来读取，再把 score reduction 与 attention 输出一起计算。它估计的是便宜的当前贡献，不是精确删除损失：固定当前 Q/K/V，设 `alpha_i` 为原 attention weight、`v_i` 为该 value、`o` 为原输出，删去一项并重新归一化后，输出差为 `alpha_i/(1-alpha_i) * (v_i-o)`。小 value 而高 attention 的项可能 proxy 很低，却强烈改变分母；低 proxy 不能据此证明低 attention 或可安全删除，L1 排序也不自动继承 squared-L2 目标的最优性。

在固定容量、query 长度1的 Decode 里，可让下一步新 KV 覆盖本轮选出的 slot，并在一个 operator 内复用未归一化 value 贡献，减少独立扫描与历史统计。融合仍支付 L1/min reduction、mask 和临时 score/slot 状态；论文伪代码也保留 score vector。若为融合省去 safe-softmax 的 max rescale，FP32 扩大范围却不保证任意 logit 不溢出，需保留有界输入、异常检测或稳定 kernel 回退。固定 slot 不拥有共享 prefix 的原地覆盖权限；相邻 query 漂移、质量回归或数值/布局不兼容时，FullKV、低频刷新和稳定 attention 路径继续成立。单卡各自增 batch 至 OOM 的吞吐对照只支持对应容量工作点，不能当同并发加速或在线 SLO 认证。<!-- source-family:SF-2026-ARXIV-2603-11504 -->

即使总预算不变，也应将“怎样排序”与“多久重新观察一次”分开。若聚合后的保留集合很稳定，换用排序近似相同的复杂 scorer 未必改变淘汰；降低 score refresh 频率可以节省观察开销，但不应停止容量检查。低频步骤仍须给新 token 一个明确的初始分数并按预算淘汰，它甚至可能在下次评分前就被删掉。EMA 的状态更新位置也属于机制：逐层更新同一状态再跨步保留，会同时改变层权重和时间记忆，不能把它当成纯时间平滑的消融。冻结初始排序是更激进的经验分支，不是“评分无用”的证明；相关性突变、多证据检索或任务质量退化时，应恢复更频繁的观察、扩大预算或回退 FullKV。评价要同时看质量损失与省下的评分成本，不能由逻辑 token 减少推导物理页回收或并发收益。

在长答复中，最先要定的还可能是**哪些历史彼此竞争**。若所有位置共用一个淘汰池，随着输出累积，最近的生成 token 可能把题目、要求或早期证据挤掉。[SCOPE v1 §3.2、§4.3–5.3](https://arxiv.org/html/2412.13649v1#S3.SS2)把 Prefill 结束时已经筛选过的输入 KV 固定下来，仅让新生成的 token 在另一池内争夺近期槽与高分历史槽。增加生成池容量与减少它的重评分频率是两个旋钮，均不能找回已删的输入。作者在 Llama 3.1 8B 与 Mistral 7B 的拼接长答复题上，按相同名义 KV 预算比较压缩方案；有效性取决于输入筛选是否留住任务证据，且整池更新、搬运和打分仍有开销。固定留给输入的空间不一定值得，短答复、生成历史更重要或输入筛选不可靠时，保留已验的统一池、扩大输入预算或回退 FullKV。这里没有推出真实服务可回收页数或尾延迟保证。<!-- source-family:SF-2024-ARXIV-2412-13649 -->

另一个控制层次是请求的总容量，而不只是固定容量内保留谁。页满时，可以用短、长时间尺度 query 的 working-set proxy 差异提出扩一页或压缩并保持容量；这只是需求估计，不拥有全局分配权，也不保证未来答案正确。保持容量的分支可以通过压缩腾出页内 slot，却仍持有原来的物理页；扩容只保护后续状态，不能复原已经淘汰的历史。全局 allocator 还要处理共享 prefix 的不可原地覆盖、压缩临时副本与其他请求竞争，拒绝扩容时回退压缩，压力仍大则 preempt。它用更细的质量—容量选择换取额外 query state、排序、搬运和调度压力；稳定负载或估计不可靠时，固定容量仍更易约束。物理页和共享引用由[第47章](47-pagedattention.md)承接，全局公平性与尾延迟由[第56章](56-inference-scheduling.md)检验，不能把单请求建议当成成功分配。

<!-- source-family:SF-2026-ARXIV-2609-03515; SF-2026-ARXIV-2609-03494 -->

### 从统一保留到 workload-aware eviction

在未知后续query前压缩context，按历史attention均值排序会偏向常被读取的位置，遗漏只在少数未来问题里关键的证据。一个受限分支先对历史query取每个head/token的最大访问，再用head内均值给较低分数设floor，结合层预算保留KV；它改变的是对罕见需求的代理偏好，不是已经观测到未来最坏情况。[DefensiveKV的有限对照](https://arxiv.org/html/2510.13334v1)支持比较这类聚合与均值策略，但历史max不是未来max的upper bound，均值floor也救不回从未在历史中被访问的新需求，层间分数还须核可比性。Context选择先于query的协议、保护区、head聚合和层数量应共同保存，不能把query已知结果混作同一验收。完整选择/Prefill、统计、压紧与独立任务回归均付费；20%缓存仍有QA/计数反退，128K单请求decode改善和更大batch容纳/OOM属于不同收益。稀有证据、分布或质量预算失配时，保留FullKV、较宽容量、offload/重算与明确任务保护，不由更保守的名字或历史峰值授未来风险证书、等质加速和fleet SLO。

<!-- source-family:SF-2025-ARXIV-2510-13334 -->

保留策略还可以由生成过程中的退化事件触发，而不是只由显存压力或单步 attention mass 决定。正常重复可能是格式、引用或任务要求，因此先组合重复压缩率、词汇多样性与下一 token 概率等信号，并要求持续越界，再进入有 cooldown 的干预状态；触发后保留 anchor 与稀疏历史、清理部分近期尾部，必要时逐级增加干预强度。各层必须使用一致的 keep-index 更新 KV，同时保存原 logical position。这里改的是后续 Attention 能读的历史集合，是有损状态改写，不是 exact reset，更不是已证明答案正确的 commit。<!-- source-family:SF-2026-ARXIV-2604-10044 -->

这种分支用误删证据、合法重复误判、monitor/gather 开销和策略状态换取摆脱某些退化循环的机会。[LoopGuard](https://arxiv.org/html/2604.10044v1) 的诱发循环集、greedy 解码与长度阈值支持受限干预对照，三次相同解码不是三个独立随机 seed，输出变短也不自动等于语义恢复；有限 QA 结果不能证明开放任务保真或自然循环发生率。没有可靠退化信号、历史证据不可丢或质量验收失败时，应保留 FullKV，采用明确的中止/重试策略；它与下面按 workload 选择 residency 的分支解决不同压力，不能互相替代。

保持原 logical position 的删除与压紧，仍以旧位置关系为读取合同；若任务允许把逐轮重构的推理视为新的 consumer，还可以主动改变这些关系。一条受限分支始终保留 prompt 与首段 thought，只把严格更短的新重构 cycle 替换进追加保留位；同长度则保留更早者。长度只是避免某些长失败路径的 retention proposal，不授正确性或证据可丢资格。Runtime 保存未加位置编码的 `(K_no_pos,V)`，在每个 cycle 开始复制并连续编码新的 K；生成中更新 K、K_no_pos 与 V，cycle 结束丢弃位置化 K，再由保留集形成下一次读取。这里改变了模型的相对位置距离，不是只改 slot metadata，也不恢复完整历史 Attention；surviving KV 仍含旧 conditioning，不能把间接携带的信息视为无损总结。<!-- source-family:SF-2026-ARXIV-2601-09855 -->

只有 prompt/首 thought、每个 cycle 和最终答案各有长度上界，保留 cycle 数又受限时，active KV 才有固定上界；这不授权任意单 cycle 长度或无限 horizon 质量。[Min-Seek 的必要对照](https://arxiv.org/html/2601.09855v1)限于两个 R1-distilled Qwen、五任务、单 generation/同 seed、soft 32768 token limit，7B 的 AMC 仍是反侧，少数长 cycle 配置的稳定平均不等普遍消除最优思考长度。双份 K、复制重编码、选择与额外生成都需计费；局部隔离 timing 不能替 tail-SLO，简单任务还可能只增加成本。无可靠可丢支持域、位置变换不适配或质量回归时，标准 generation、固定预算、FullKV 与明确的中止/重试仍应保留。

若生成协议能标出已完成子任务，运行时还可以按结构规则剪去历史内部的子任务细节，保留同层可用的结论，也可暂留少量最近完成的子任务供后续读取。[TIMRUN 的受限分支](https://arxiv.org/html/2507.16784v1#S3.SS1)分开处理物理回收与逻辑位置：单 token 页释放后，保留后缀的 KV 仍由旧位置和旧历史计算得来。它复用未受影响的首段 KV，将保留下来的后缀按紧缩后的历史和位置重新编码，再继续生成。后续计算由改写后的 token 流定义，保留结论只给局部任务的近似支持。细页索引、剪枝缓冲、后缀重算和对同批请求的影响均需计费。作者小模型由合成数据训练来输出这套结构，同模型的运行时对照也有题集退化。层级边界不可信、后续可能还要引用内部证据或重算预算不足时，保留完整历史，必要时采用显式预算与中止。<!-- source-family:SF-2025-ARXIV-2507-16784 -->

工具交互中，保留目标还可以从“当前 token 看了什么”转向“动作阶段反复读取哪些历史”。按冻结的消息模板定位 action query，将它们对历史 token 的命中与跨 round 的 recency/frequency 衰减结合，再在 round 末压缩，同时保留系统与用户指令。预算反馈可只允许增长：监测作者定义的 top-k 负平均 log-probability 趋势，必要时扩大历史预算，但这不是普遍 certainty 或 missing-context 因果检验；该量对更尖锐的分布并不必然单调。峰值仍包含预算之外尚未压缩的当前 observation/reasoning/action，压缩也可能延长 reasoning，不能把保留预算称为严格总显存上界。[ActKV 的 action-aware 分支](https://arxiv.org/html/2609.31395v1)

实现上可用局部 QK 点积与已有 paged log-sum-exp 恢复所需 attention 分数，避免为全部历史显式物化完整 attention；压缩则保留尾区原有 survivors，只把外部 survivors 拷入尾区空 slot，证明 source/destination 不相交后才原位搬运并释放页。没有额外 KV buffer 不等于没有算分、metadata、未压缩尾部或页整理成本。模板失配、动作访问偏差、经验 proxy 漂移与有损质量都需另验；作者离线一次性提交任务的吞吐不是线上 arrival/SLO，使用完整轨迹长度的静态比较器也不是可部署 oracle。质量不达标、历史不可丢或扩容诱发更长轨迹时，FullKV、offload 或明确的中止/重试仍然成立。<!-- source-family:SF-2026-ARXIV-2609-31395 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25475:start -->
Learned importance 可以把固定窗口或手写分数改为逐 token 保留提议，但 eviction 仍然是不可逆状态删除。一个更保守的分层方案让 indexer 只决定 KV residency，同时把被逐出 token 压入在线更新的 latent memory，后续以 residual readout 提供有损召回。这样把“有限显存中的精确 KV”与“较小的派生远程记忆”分开，不能把 latent state 冒充原 KV。

代价是 indexer 训练、latent update、额外 readout 和更复杂的 cache identity；importance miss 或 latent collision 仍会造成不可逆退化。高风险或低置信请求应回退 FullKV、静态窗口、offload 或逐出后重算。作者模型与压缩预算只证明这一分层在所测范围内可行，不证明任意长上下文都能无损压缩。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25475:end -->

同一KV预算还可在token与连续块之间选择粒度：先按标点等低成本边界分段，用段统计修正token分数，再以全局Top-B给每段隐式预算；段内从大块向小块搜索，只要其保留分数达到token基线的阈值便接受，最后超额块仍可裁成token。[SABlock的有限对照](https://arxiv.org/html/2510.22556v1)因此用选择代理换连贯访问，但分数比例不是语义保真，标点也非所有语言/代码的真实边界。近期保护区、段/块、实际保留数与logical positions须共同保存；Prefill后压缩、分段/搜索、gather及全部生成均计费。单A100、无batch的TBT改善不认证完整请求或并发，罕见细节和质量回归时保更细粒度/较宽预算、FullKV或offload，不由块更大批准无损。
<!-- source-family:SF-2025-ARXIV-2510-22556 -->

### 跨 Turn Eviction 必须保留 Surviving-row Identity

多轮对话若只按当前 turn attention eviction，可能删除后续 intent 仍需要的历史 token；反过来保留全部历史又让
KV 线性增长。一个受限分支维护跨 turn `QueryMemory` 作为 retention proposal，并用 sentinel/slot map 把 surviving
K/V rows 重定向到紧凑布局，同时保持 logical position、RoPE phase 与 prefix-cache identity：

```text
current query + versioned cross-turn intent state
-> keep/evict proposal
-> sentinel slot remap
-> compact physical rows with unchanged logical identity
```

QueryMemory 不拥有事实或授权，只影响派生 cache retention；误判时必须能回退重算。新增 state 带来 intent drift、
slot-map correctness、metadata 和 eviction overhead。作者 Qwen3-8B/Qwen2.5-14B、BCP 与 8k budget 只支持所测
quality/memory slice，`8k` 不是 latency SLO，也不证明任意 prefix sharing 安全。

#### Pre-RoPE Calibration 与 Workload-semantic Selection 是两条正交路线

纯 post-RoPE recent-attention 统计容易把位置旋转与内容重要性混在一起。对特定模型，可在 pre-RoPE Q/K 上
离线校准 distance-sensitive score 与 norm complement，再周期性驱动 eviction；它增加 calibration/model
revision identity、update cadence 与 paged-block mapping，不能直接移植到任意 RoPE scaling 或 architecture。

代码等结构化 workload 还可能需要先按 chunk 检索，再用 call/control/return/assignment graph 给 structural prior，
并为 signature、definition 或跨 chunk span 保留保护预算：

```text
query / phase
→ semantic chunk shortlist
+ workload structural prior
→ per-chunk budget + protected spans
→ physical KV block decision
```

两条路线分别利用模型内部统计和 workload semantics，可以组合，也可能各自失效。Pre-RoPE policy 在模型变更、
prefix sharing 和 mixed tenants 下需要重新校准；semantic policy 依赖 parser/CPG coverage，并会把静态分析错误
写入 eviction。通用对话、短 Context 或 workload parser 不可靠时，recency/attention policy 仍然成立。
TriAttention 与 CodeComp 分别提供受限证据；作者 throughput 不等于多租户 tail-SLO。

结构先验也暴露了 attention-mass proxy 的另一类反例：在 schema-dense workload 中，KEY、HEADER、DELIM 和
whitespace 可能充当 attention sink，累计较高 mass，却不直接携带答案；真正承载答案的 VALUE 或 prose 反而可能
被低估。若把历史 mass 直接当作未来效用，策略会过度保留 scaffold，先删除 semantic leaf。更稳健的分支把
parser/role label 作为 correction，而不是替代 attention：

```text
attention / recency utility
+ scaffold-versus-value role
→ downweight structural noise + floor-protect semantic VALUE
→ role-conditioned retention score
→ physical block decision
```

这不是“结构 token 一律删除”。合并 token 可能同时覆盖 KEY 与 VALUE，因此仍需 soft KEY floor；parser 缺少
block context 时也可能错标 role，过低的结构密度还会破坏可解释边界。逻辑 mask 只证明保留策略对质量的影响，
没有证明真实 tensor compaction、latency 或显存收益；这些必须在物理 block 实现中另行验收。普通 prose、短
Context 或角色不可识别时，attention-based policy 仍然合理，不能从一个 schema-dense workload 反推所有
attention proxy 都失效。代码签名、控制边界等需要保护的另一条结构化分支仍由前述 CodeComp/TriAttention
证据承载，不能与这里“向下修正结构噪声”的机制混为一谈。

#### Agent 语义区域是 Policy Hint，不是未来效用真值

Agent orchestrator 往往已经知道一段 Context 是 system instruction、plan、tool output 还是 scratch state。把这类
typed region metadata 交给 cache runtime，可以从统一的 recency/attention proxy 演进到显式 pinning、按区域校准
的 decay、observed-attention refresh 与 page-level eviction：

```text
recency / attention proxy
→ typed semantic region + policy-owned pin
→ calibrated region decay + attention refresh
→ logical utility 映射到 physical page eviction
```

这里改变的是控制权边界：orchestrator 只提供 region identity 与不能删除的 policy，runtime 仍拥有容量观测、page
mapping 和执行；两者都不能宣称已经知道未来 token 会需要什么。错误标签会被放大为不可逆删除，page mean 还可能
稀释跨边界的重要 span。受限实验甚至显示，在未 pinned 的事实上，累计 attention 在部分规模下优于 semantic decay，
因此 semantic region 不是 attention 的线性替代。标签缺失、风险高或 calibration 漂移时，FullKV、attention-only、
offload 或 recomputation 仍是合理分支；policy/model/workload revision 必须进入 cache identity。

一个事实曾经被读过，为什么到了该用它时，整页还是被淘汰了？这里有两只不同的钟。一次访问超过阈值，可以把结构先验里的年龄清零；记录实际使用量的指数滑动平均（EWMA）却仍在逐步遗忘。假设每步留下旧值的 90%，一次访问给均值增加了 0.1。其后 20 步若再无访问，这次贡献只剩 0.1 × 0.9²⁰ ≈ 0.012；若一页有 16 个位置，按页取平均，这个位置给整页增加的只有约 0.00076。此时单改两项的混合系数，未必能改变页的排名。

[MemDecay 的消融](https://arxiv.org/html/2607.10582v1#S4)中，旧事实的注意力项经时间衰减和页平均稀释后，比结构 prior 小一至两数量级，所测 α=.2/.5/.8 都未救回被排低的旧 user facts；需要按上下文长度检查两项的量级，再试归一化或衰减更慢的使用量记录，而不是把失败归为所有 attention 保留无效，或宣称任意更大 α 也无用。改变归一化/时钟已是新的 policy，须重测全部与 non-pinned 事实、驻留 pin 页的预算可行性及较晚 query；attention half-life 不等未来效用，保留也不等指令遵从。读取 attention 的实际费用还可能远大于 score/heap，有限 eager 小 context 结果不授生产融合或净速；量级、旧事实或预算未过时，保原 attention-only、较宽 FullKV/offload 与可恢复证据，不由低选页时间签无损压缩。

<!-- source-family:SF-2026-ARXIV-2607-10582 -->

静态 region 身份仍不足以解释 Agent 反复替换、删除和 fork 历史的物理缓存。Harness 可按程序顺序记录 message 变异，到 inference 边界用实际 prompt 格式和 tokenizer 映射 KV；中间 message 改变时，即使后续文字未变，其 prefix-dependent 版本也须失效。Fork 共享物理 prefix，却保留各 context 独立的生命周期；page 按所有 live 引用中最高 priority 保留，只有引用均失效且在途消费结束才回收。一次性 context 可绕过持久 admission，明确 expired 版本先 reclaim，不能把不再被某个 parent 使用当成全局已死。

剩余待复用 context 仍需要便宜的次序预测。刚挂起者常在等 tool 或 subagent，较旧者可能先恢复，因此可只在这一状态内尝试 MRU，而非全局推翻 LRU；pin 也只是容量竞争中的相对优先级。[KVTether 的受控 trace replay](https://arxiv.org/html/2609.39819v1)支持该分支，无 lifetime 时 MRU 反而会退步。随机 prompt 与记录等待的评价不证明真实任务质量，价格估算也不是账单；事件映射、通知、跨 context 引用与长 prefix 定位都付费。版本或顺序无法可靠映射时，应保留普通 cache/recompute 和保守回收，不让 reuse 启发式越过实际引用与在途消费的 fence。<!-- source-family:SF-2026-ARXIV-2609-39819 -->

当 workflow 在工具调用前已经生成一段各次返回都会依赖的 KV，host 看到的最后访问时间无法区分“还会返回”和“永远结束”。[Interlace 的受限分支](https://arxiv.org/html/2612.20381v1#S4)为每个 workflow generation 发布不可变的整页初始来源；返回时只恢复设备缺失且可由这份来源覆盖的范围，不承诺备份后来长出的全部 KV。调用方的结束事件只允许缓存开始判断退役：其他 owner 和在途复制都退出后，才可回收。这不替代普通的准入、驱逐或 miss 后重算。若结束事件丢失，保守持有会占用 host 容量；若恢复链路赶不上返回需求，留住历史也不一定满足时限。作者的拆分对照表明，受测配置中的收益依赖设备确实 miss、host 容得下活跃集合、恢复足够快，并且引擎还有时间处理冷请求。设备本就能留住历史或结束身份不可核验时，普通前缀缓存与重算仍是合理基线。<!-- source-family:SF-2026-ARXIV-2612-20381 -->

#### 离线未来标签可以训练 Ranking，但不能成为在线效用真值

历史 attention 与语义 region 都是在线可得的代理；当保留决策反复作用于相近模型和 workload 时，另一条分支可以离线观察未来 attention，训练每个 head 的轻量选择器。训练时用后续 query 构造监督标签，部署时只读取当前 token 的 K、V 和 position，不再执行未来 query；以离散预算集合的 reward 学习排名，使一个 selector 可在多个 cache budget 下截取前缀。这把昂贵的未来观察移入准备阶段，而不是让线上 eviction 获得未来信息，也不证明所有预算的最优集合必然嵌套。

未来标签依赖训练人口、模型 revision 和采样轨迹；准备数据、训练 selector、保护 sink/recent span 与在线决策都要计成本。分布漂移或新任务仍可能使学到的排名失效，此时 FullKV、历史 attention、offload 或重算继续保留。受限 [KVP exact-v1 §3–4/Appendix C–D](https://arxiv.org/pdf/2602.10238v1) 用 attention mask 模拟删除，支持的是所测质量与选择成本，不是已验证的物理 page reclaim、生产 tail-SLO 或端到端倍率；真正释放空间仍须经过 cache runtime 的映射、引用和在途消费检查。<!-- source-family:SF-2026-ARXIV-2602-10238 -->

#### Model-driven GC 只能提出 Eviction，不拥有删除权限

固定 recency/attention heuristic 在 token utility 随时间近似平稳时便宜且可复算；长程 Agent 会让早期 tool output 在多个 turn 后重新变得关键，模型的任务语义可以作为新的 utility sensor。一个隔离的 auxiliary branch 可以读取同一 context snapshot，输出待删除 cursor/segment proposal，而主 reasoning branch 不消费其管理 token；runtime 保存 proposal、source snapshot、policy revision 和实际 page mapping，只有在结构保护、预算与 fallback 检查通过后才提交 eviction。

模型理解提高了动态语义选择能力，也带来 self-confirmation、管理 token 成本、并行分支竞争和错误删除；模型声称“已经无用”仍不是未来效用真值。高风险任务、branch identity 不一致、proposal 无法映射到完整 message/page 或连续压缩失败时，应拒绝删除并回退 FullKV、静态窗口、offload 或重算。模型只拥有 proposal，cache runtime 始终拥有 physical mutation 与恢复责任。

<!-- SF-2026-ARXIV-2602-22603 -->

### 条件 Anchor 与时序预算不是同一种淘汰对象

视频生成的历史并非同质 token：文本与条件图像规定生成条件，先前生成帧提供时序线索，训练时不可见的 masked 位置则可能仍占物理缓存。直接滑动窗口简单，却可能连条件或较远时序证据一起淘汰。一条受限分支把条件 anchor 的固定 quota 与历史帧的时间衰减预算分开，物理删除不可见位置，再把有限预算分配给多帧；这样改变的是可读历史与 resident bytes，而不是证明被删内容语义冗余。

压紧存储还要维护多轴位置：空间坐标不能随删除后的连续 slot 被重编号，时间 rebase 也必须与实际 cached Key 的位置变换一致，不能只改 metadata 就宣称恢复原 Attention。PackCache 的统一 AR 视频对照支持这一分责思路，但完整长视频 FullKV 有 OOM，拟合成本不能当实测 speedup；部分质量指标退步，固定 quota 与 FIFO 触发的实现口径也不能由论文文字唯一确定。packing、gather、位置处理与质量回退都应计费。没有稳定时序衰减、条件不可压缩，或无法验收重定位时，完整缓存、普通窗口和重算仍是合理替代，而非被多帧压紧普遍取代。<!-- source-family:SF-2026-ARXIV-2601-04359 -->

同样的常驻条目预算也可让较早的文本历史变得更稀。保留起始 sink 和全速的近期缓存，再串接接收频率逐级降低的子缓存。每级在接收步无条件接纳上一级逐出的记录，非接收步只让到达记录与本级边缘记录按历史注意的指数滑动平均竞争。各头采用同一保留决定，让剩余 token 按原顺序占用连续的位置编码，因此位置距离已不同于原序列。缓存索引跨得更久只扩大了所覆盖的跨度，远距证据可能正好落在淘汰位置；应同时验证位置重排、保留选择和维护费用。要求精确回读时保留全量历史或可重算路径。

<!-- source-family:SF-2024-ARXIV-2406-17808 -->

生成对象的局部性还可以把保留域分成完整条件与滚动历史，而不必把条件也压进固定 quota。对自回归语音，目标文本、参考音频和任务标签规定内容与声线，生成声学 token 主要支撑近邻连续性；一条受限分支永久保留该请求的 conditioning KV，只对 generated acoustics 保留 W 个近期位置。完整文本等条件有 P 个 token 时，活动读集与 cache 仍为 O(P+W)；只有 P 固定、codec rate 与窗口合同不变，才相对生成步数有常数上界。注意力质量集中只提供候选局部性，不能认证远处语义可以无损删除。<!-- source-family:SF-2026-ARXIV-2604-08558 -->

从 full-attention 训练的模型直接删历史可能损坏内容，因此还要让 consumer 适配部署读域：由 ground-truth acoustic CE 和 full-attention teacher 分布约束学生，再渐缩 window 并将 soft mask 变成部署限制。这增加 teacher、适配数据、训练与新模型身份，distillation 不恢复 exact FullKV。[WAND 的必要对照](https://arxiv.org/html/2604.08558v1)中，三种 AR-TTS、固定语音 rate、100 小时英语/一轮适配及 Seed-TTS EN/ZH 只支持该受测分支；SparkTTS 中文 CER 和部分感知指标仍退步，不能说全部语言无损或任意长文本/声学输出都已保真。新条件增长、远程韵律/证据依赖、质量或真实费用失配时，扩大窗口并重新适配，或保留完整历史与成熟 FullKV；服务并发与 SLO 继续独立验收。

### Head-aware Cache 让保留策略服从时间责任

统一 KV 长度易实现，但视频生成中的不同 head 可能分别承担近邻纹理、跨帧运动或长程身份。离线识别 head type 后，可为不同责任分配异构保留长度，并用 ragged-cache attention 执行；cache identity 因而要包含 head policy、时间层级和 layout，而不只是 token range。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13111 -->

分类错误或场景漂移会删除关键历史，ragged layout 也增加 kernel 与调度复杂度。现有视频模型结果不能外推文本或所有生成器；画质、动作一致性或内核效率回归时，应回退统一 cache、提高保留预算或重新校准 head policy。

文本模型也能在同一层划分不同的历史责任。[DuoAttention v1](https://arxiv.org/html/2410.10819v1#S2.SS2)先冻结原模型，用合成长距检索样本末尾的 hidden state 与完整 Attention 对照，学习每个 KV head 在完整读域和 sink 加近期窗口两路之间的门；GQA 的多个 Query head 随共享 K/V 采用同一门。部署按门值分位选定两组，将 Q/K/V 通道分成连续块，保持输出投影与对应 head 顺序匹配。完整历史组继续随序列增长，窗口组只保存开头和最近的条目。训练门值、预算比例、窗口和实际缓存布局须一并交付，合成检索对照只能支持受测读域选择。校准、重排、两种缓存与算子共同付费；长程质量、布局或净成本失配时，扩大完整历史组或回退 FullKV。<!-- source-family:SF-2024-ARXIV-2410-10819 -->

同一层的头也可以按输入长度使用不同的保留规则。[MoA v1](https://arxiv.org/html/2406.14909v1#S3.SS2)保持起始前缀可见，为各头从离散候选中选择局部窗口的基础跨度和随长度增长的斜率。离线在多个长度上用稠密模型的梯度估计遮罩及重归一对损失的一阶影响，再给各长度施加总体保留密度约束；实现搜索默认限制每层至多两种规则，以约束布局和算子成本。部署需共同绑定这份规则、校准人口、长度范围及对应的稀疏执行布局。极低密度或超出校准长度时仍可能失去长距证据，需要重新测完整任务和端到端开销，失配时提高预算或回退 FullKV。<!-- source-family:SF-2024-ARXIV-2406-14909 -->

<a id="fastgen-request-local-head-policy"></a>
不必离线固定头组或按长度套规则，也可在[FastGen v1 §§3.2–3.4、§5.2 表 1](https://arxiv.org/pdf/2310.01801v1#page=4)中，用当前请求稠密 Prefill 下各头因果可见的 prompt 注意力，从有限的 token 保留规则里选符合历史注意力恢复阈值的省空间组合，随后该请求的 Decode 沿用所选规则管理新旧位置。这是选淘汰规则，不是跨请求固定头组或 K 通道；规则内累计统计可以更新，但并非每步重选策略或滚动验证未来查询质量。其微调 LLaMA-65B 在 95% 阈值下削减 44.9% KV、对 FullKV 的 AlpacaEval 胜率为 44.2%，所以恢复阈值不是业务质量门槛，也不提供等质或端到端提速证据。须合计 Prefill 画像和候选评分、Decode 统计与实际布局/算子开销；历史支持、质量或总费用不合时，应在驱逐前保留 FullKV，已删除的 KV 不能仅切回策略就恢复。<!-- source-family:SF-2023-ARXIV-2310-01801 -->

### Multimodal KV 选择必须区分 Prefill key 统计与 Decode query 需求

只按 prefill attention 或视觉 token salience 选择要保留的 KV，隐含假设历史 key 的重要性能够代表未来 decode query；多模态生成中，两阶段统计可能系统性偏移。更可靠的 eviction/prefetch policy 应用 decode-side probe 或 matched query distribution 校准，并把 prefill score 仅作为 proposal。

额外 probe 会增加计算和延迟，未来 query 也不可完全预知。校准失效或模态/任务漂移时，应扩大保留集或回退 full KV；有限模型实验不能提供通用稀疏比例。

如果后续层还没生成视觉 KV，可以更早减少写入。[Trimmed Llama](https://arxiv.org/html/2504.00557v1#S3)完整执行首次视觉 cross-attention，沿当前语言序列汇总每个 head 对视觉条目的分数，再把各 head 的 top-k 取并集。这个集合裁的是后续跨模态层投影前的视觉特征，不是在所有层的 KV 已物化后再裁。各 head 选中的条目可能重叠，也可能不同，单头上限不是实际保留比例。首层全量读取、打分和索引仍要付费；应实测视觉特征保留量、后续驻留和任务质量，不能从 backbone 首 token 的局部计时推服务尾延迟或任意视频帧的适用性。关键细节丢失时回退完整视觉特征与 FullKV。

流式音视频还有一层预算偏差：视觉 token 数量占优，不代表音频对后续问题较不重要。统一排名容易让数量多的模态挤掉另一侧；一种受限分支先分别维护 audio/visual KV，再用当前 chunk 的 Attention importance 与 hidden-state redundancy 提议淘汰，并在小规模视频校准集上冻结逐层、逐模态预算。Selector 拥有保留索引，预算策略拥有两侧容量；当前 chunk 的低扰动不证明未知未来 Query 无需被删信息。<!-- source-family:SF-2026-ARXIV-2606-07577 -->

这种分权支付额外 hidden-state 驻留、相似度计算与校准成本；给音频更多容量也会挤压视觉，不能只有“多模态更均衡”的单向收益。[OmniMem v1 §3–5/7](https://arxiv.org/html/2606.07577v1)的比例消融呈现任务间取舍，Qwen2.5-Omni 的一个 Contextual 分项也低于 HERMES。预算微调另用训练数据与梯度截断，不能把联合收益全归于 training-free 淘汰；不存在稳定校准或任务需要精确回看时，统一保守预算、扩大 cache 与 FullKV 仍应保留。

<!-- source-family:SF-2026-ARXIV-2607-22586 -->

先删输入 token 与后删 KV 面对不同的机会窗口。帧内及跨帧的相似信息可以在输入时缩短视觉序列；上下文化之后，另可比较当前层的视觉表示与原始视觉表示，只淘汰对应的 KV。后一条路不需要读取完整 Attention 分数，但仍要保存可比较的行身份及位置，并为表示读取、选择和重索引付费。[SharpV 的有限对照](https://arxiv.org/html/2511.08003v1)中，减少视觉输入与再裁 KV 并未使所有问答切片都变好；两级比例不能直接乘成端到端收益。应分别测输入视觉 token 裁剪后的细节召回、KV 裁剪后的未来问题质量和真实延迟，失配时扩大保留集或回退完整 KV。
<!-- source-family:SF-2025-ARXIV-2511-08003 -->

### Dense-to-Sparse 转换要保留 Head-level Exact Owner

全层 dense KV 最容易保持原 checkpoint；直接把所有 head 改成 sparse 又可能破坏 retrieval-critical paths。一个中间分支识别 retrieval heads 继续保留 full KV，其余 heads 使用轻量 token indexer 产生候选，并通过短期 post-training 对齐。Indexer 只负责 routing，exact attention 仍拥有 score 与输出。

它减少部分 KV/attention 成本，却引入 head classification、转换训练和 selector drift。模型/任务变化、retrieval head 不稳定或稀疏 kernel 不经济时，应回退 full attention；短期转换结果不能证明 native sparse training 已被普遍取代。

<!-- source-family:SF-2026-ARXIV-2605-16928 -->

不改变 resident cache 容量也可以减少某一步的读取。另一条分支在 Prefill 保存初始 token 的 key anchor，Decode 在加载历史 KV 前，以 query/anchor 的 cosine proxy 与按模型/长度校准的阈值联合路由 GQA group；跳过时用零 attention 更新替代，而不永久驱逐历史条目。这区分了“本步不读取”与“以后无法恢复”：前者保留后续重新读取的可能，也仍支付缓存驻留字节，所谓有效预算是 read/compute 预算，不能与 eviction 的释放容量等量比较。<!-- source-family:SF-2026-ARXIV-2604-16883 -->

给定 attention mass/value 范数的单次更新上界，不证明 cosine proxy 可靠、累积生成误差或一般稳定性；阈值与实际 group/kernel branching 还可能形成额外开销。原文 RTX PRO6000/bf16 条件下，部分模型/任务及激进长上下文 skip 有质量下降，短上下文收益弱，repeat_kv 实现改变也不是 sink 路由自身的全部收益。与永久 eviction 相比，该分支用容量换取可恢复读取；读取稠密、proxy 失准或生产质量未验收时应回退完整 attention，容量本身不足时则仍需前述 eviction、量化或 tiering。<!-- source-family:SF-2026-ARXIV-2604-16883 -->

#### Structured knowledge 只有进入 physical access plan 才改变 KV 成本

把 ranked evidence 全部序列化进 prompt、随后 dense 读取完整 KV，保留了最简单的逻辑语义。若 retrieval 或 graph prior 已经足够稳定，可以把它编译成 versioned access-plan IR：逻辑 prompt 仍保持不变，executor 只在 proposal path gather 计划区域，verification 或不确定时回退 full context。这样获得的不是“相关 token 天然正确”，而是受约束的 physical-read optimization。

Access plan 必须绑定 model、prompt / tokenization、KV layout、knowledge revision 与 compiler version。收益来自减少 HBM traffic，代价是 plan staleness、irregular gather、漏掉因果依赖和 fallback 成本；短 Context、访问稠密或 gather kernel 不成熟时，dense FullKV 仍更合理。第 76 章拥有 relevance 与 provenance，本章拥有 plan 到 physical KV read 的执行接口，第 49 章拥有 kernel realization。

索引也可以组织“哪些历史Key曾被相似query读取”，而不只压缩Key本身。先取prefix末端若干query作为centroid，按各自top-Key建立倒排集合；新query先找centroid、合并去重其候选，再用当前query精排到实际读取预算，随后以新映射按FIFO更新索引。[受限query-centroid分支](https://arxiv.org/html/2512.15550v1#S3)将大部分KV留在CPU，GPU保sink/recent窗口，分别计算两部分attention再合并；因此这是近似选区与分层执行，不是删除未选历史或恢复exact FullKV。相邻query相似不普遍保证top-k相同，候选漏召回也不能靠精排救回；centroid版本、head/位置映射、去重集合、两侧归一合并和更新完成要共同绑定。构建与FIFO更新、CPU精排/驻留、传输及merge均计费，更多候选会换取更多延迟；长输出漂移、漏读或净质量/费用不合时，扩大读取或回FullKV，不从更大可容纳batch批准同比吞吐和服务SLO。
<!-- source-family:SF-2025-ARXIV-2512-15550 -->

当选择器自身扫描完整 head 的成本已经很高，可在校准集上衡量 RoPE 耦合维度对与完整 query–key 排名的一致性，保留低维频率子空间先提出 token 索引，再 gather 选中 row，以完整维度计算最终 attention。子空间分数只拥有 ranking proposal，不能替代 attention weights，也不能拆散 RoPE 维度对；跨层/head 可共用索引字典，但不意味着各项使用相同索引。纯计算变体仍驻留完整 KV，分层内存变体则在 GPU 保留 dominant Key 部分、在 CPU 保存其余 Key 与 Value，选择后才补给所需 row，两者不可用同一容量口径比较。Cache manager 还须验证 row/head、pair、校准配置与布局身份；校准、selector、gather/传输和误选都会付费。[受限频率选择对照](https://arxiv.org/html/2602.03152v1)不证明 exact attention 或完整质量等价，短序列、相关性漂移、误选或搬运成本过高时，应回退 dense FullKV。<!-- source-family:SF-2026-ARXIV-2602-03152 -->

选择器也可以先读压缩的Key载荷，而不保留完整Key再挑几个频率维度：离线校准preRoPE的多head Key协方差，形成联合低秩basis；运行时将query投到相同坐标，以较小latent子空间提出token索引，只对选中Key重建并施加各自位置旋转。[受限latent稀疏分支](https://arxiv.org/html/2510.24273v1#S4)因此分开低维提案、子集重建和最终attention；Value另作分组低bit量化，并非也降成同rank。basis、head映射、token位置、量化scale/例外层与sink/recent窗口须同缓存保存，不把latent相近当已验相关或语义支持。

在相同总rank下，最优联合basis捕获的校准能量不少于逐head最优值，不证明每任务更好；RoPE保逐row范数和未中心总trace，也不普遍增加总variance。最终对子集近似K与量化V重新归一，不是dense exact；attention mass覆盖不是top-k重合率或答案正确。包含V也按kr计的流量公式不等真实bytes，128k与4k配置冲突、短序列反慢及长检索/数学反退须保留，不把attention局部倍率当全请求净速。校准/EVD、索引/topk、scale/window驻留、重建/RoPE和独立质量回归均计费；basis漂移、head/位置失配或净收益不足时提高rank/读取密度，回原dense/已验量化，不由低秩容量批准无损缓存与服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-24273 -->

压缩目标还可直接定义在消费者使用的乘积，而不只让K本身重构误差最小：在固定校准矩阵上近似KQᵀ，选其左奇异子空间，以伪逆形成cache/query两因子；Value侧也可按VWᴼ定义对象。[KQ-SVD](https://arxiv.org/html/2512.05916v1#S4)保有限rank Frobenius目标的非劣选择，但softmax、未见query和最终任务不继承这一最优性，重复奇异值时无条件唯一性亦不成立。GQA的共享K/full-column-rank Q、因子尺寸与额外basis驻留都须共同声明，90%谱平方能量不等范数误差10%。原评价是C4校准/持出cache上的离线attention模拟，不是生成PPL、RoPE运行时整合或kernel速度；V100局部矩阵误差不能签服务SLO。完整forward校准、SVD/伪逆、各头投影与独立decode回归均费，位置、query支持或净质量失配时保较高rank、原KV/已验压缩与完整attention，不由联合目标或较少latent批准无损和实际净加速。
<!-- source-family:SF-2025-ARXIV-2512-05916 -->

压缩的Value还可以同时成为通信载荷与后续Key选择的基底，而不为传输、缓存和索引各拟一份表示：将输出映射分解为低维encoder与decoder，先在低维状态上做collective再重建，只有这样才能缩小线上payload；AllGather仍须保留各source与各自decoder，先AllReduce则要求共享decoder，两种布局不能混用。[受限统一表示分支](https://arxiv.org/html/2611.02583v1#S3)再把Value encoder折入其生成投影，由Value latent预测preRoPE Key，并以正交基把预测子空间收进前部坐标；另存Key residual，按局部PageFisher分数提出page，选中后以原postRoPE Key重算QK、读取压缩V。共同latent不意味着Base足够保存Key，PageFisher只是局部二阶surrogate，选中QK精确也不等dense全历史精确；联合拟合的各子问题可解不等整体全局最优。TP8测量限8×L40S PCIe无NVLink、4K入/128出且随batch有交叉点，128K稀疏decode另为单卡B1，测量排除prefill，实际原Key/V仍在GPU，不能拼成CPUoffload或完整请求倍率；量化仅QDQ质量模拟。单任务质量有反退，page4也非普遍最优；covariance/ALS、rank与长context校准、原Key和residual驻留、collective/投影及独立质量与prefill回归均付费。模型、布局、校准或净预算不合时，保显式KV、独立压缩与已验selector，不由共用表示签发无损、全系统容量或Serving SLO。<!-- source-family:SF-2026-ARXIV-2611-02583 -->

同 head 的 Key 还可以反向拟合 Value，而不总由 Value latent 预测 Key：[LowRAM 的受限分支](https://arxiv.org/html/2611.07025v1#S3)以当前 context 拟合预测器，仅为最难重建的 token 保存 exact 残差，并与跨层低秩 Key 组合；历史 Value 按需重建，新生成 KV 暂存 exact。固定映射与 context 拟合是额外准备成本，只有长或被复用的 prefix 才可能摊销，不能把压缩比当 TTFT 收益：受测 150/300 次拟合更新分别造成 26.3/55.5 倍 TTFT，meta 初始化降到两次更新后仍为 1.3 倍，小 batch Decode 也可比基线更慢。应绑定预测器、context、残差集合与新旧 KV 身份，分别验质量、拟合/重建费用与完整请求时延；短 context、低复用或质量失配时，保完整 KV 或独立量化，不把离线容量释放签成无条件服务加速。
<!-- source-family:SF-2026-ARXIV-2611-07025 -->

选择还可以跨层分工，而不是每个 head 都重扫完整序列。一条条件分支让部分 head 做 dense attention，用其 attention map 选出 token 索引并交给下一层同一 head index；稀疏 head 只读取继承集合，继续向后传递而不刷新，首层则全部 dense 以初始化集合。这里减少的是完整 KV 中的读取与计算，不是删除未选 KV 的容量；继承索引也不证明下一层 query 仍有同样相关性。训练用 HardKuma 随机变量混合 dense/sparse 两张 map 并蒸馏 teacher logits，部署再按期望阈值固定角色，期望 L0 约束不等于每次精确满足 head 预算。Head/layer、索引 revision、预算与 KV row 身份须一起校验；dense selector、离线角色训练、gather 与误选均付费。[受限长上下文对照](https://arxiv.org/html/2602.04541v1)中更稀疏仍可能损害质量，部分 head 配置未快于 dense kernel；不能从单段 decode 推 TTFT 或生产 SLO。跨层相关性不足、继承集合陈旧或收益不可摊销时，应增加刷新或回退 dense FullKV。<!-- source-family:SF-2026-ARXIV-2602-04541 -->

选择索引还可以由少数anchor head服务多个target head，而不只传给下一层相同head index：先完整计算anchor的attention，以其post-softmax分数选位置，再让映射到它的heads读取各自KV。[受限级联选择分支](https://arxiv.org/html/2512.16391v1)把anchor集合、head对应和每层读取预算放到校准搜索，相关性较高只支持共享提案，不证明不同query需求相同或恢复dense law。Anchor的全扫描、softmax统计/后续top-k与target gather仍须执行，完整KV也未因少读而消失；映射、层角色、索引revision、位置与最低保留量须同checkpoint绑定。局部H100 FP16 attention微测与预设prefill/decode权重的加速，不等完整长推理请求更快，AIME质量可下降且输出变长，部分短prefill还慢于FA3。校准/组合搜索、全部anchor passes、索引重排和完整生成回归均计费，原式口径未齐不补唯一选择recipe。跨head相关性漂移、关键证据漏读或净质量/延迟失配时，增anchor/读取密度、恢复独立selector或dense FullKV，不由平均LongBench分和局部倍率批准无损与生产SLO。<!-- source-family:SF-2025-ARXIV-2512-16391 -->

如果稀疏 attention 仍在每层运行独立 indexer，长 Prefill 的完整候选评分本身就可能成为瓶颈。另一条跨层分支因此把层分为刷新选择的 Full 层与继承最近前方选择的 Shared 层：共享的是 token 索引，各层仍读取自己的 KV，首层必须初始化选择。刷新位置可在固定校准批次上逐次按 language-model loss 决定，而不只最大化层间相似度；后者即使更高，也可能漏掉对下游输出重要的 token。Index plan 须绑定 checkpoint、层角色、最近刷新来源、选择预算及 KV row 身份；减少 indexer 调用不等于删除 KV 或让全部 Prefill 变为线性。<!-- source-family:SF-2026-ARXIV-2603-12201 -->

固定权重下搜索角色，保留了原模型却增加校准与组合搜索成本；重新训练共享 indexer 则可让它拟合多个被服务层的 attention target 平均分布，交换成训练成本与跨层目标耦合。这个平均目标不保证每层都选到充分证据，[有限模型、稀疏比例与长任务对照](https://arxiv.org/html/2603.12201v1)仍有质量回退；相似度代理、局部吞吐和平均任务分数都不能替代同一 workload 的联合验收。校准分布漂移、跨层需求不一致或搜索/训练收益不足时，应增加 Full 刷新层或回退每层独立选择，随后再由原有 cache manager 执行物理 gather、驻留与回退，而不是让共享索引绕过状态有效性检查。

一种更具体的实现让 `Grid / Chunk / Page` 共享同一份 physical KV，以逻辑视图保存各级平均 Key 表示，再用近期窗口的平均 Key 作为选择 anchor。实际执行不是先筛 Grid 就省掉其余子节点的评分，而是把全部层级节点合成一次 GEMM 求分，再用父子 Boolean mask 限定选中区域，最后 gather 对齐的驻留 page；sink 与近期页另行保留。这里减少的是重复 tensor 搬运与部分 attention read，不是删除所有未选 KV 的容量，也不能承诺 selection metadata 或评分开销自然更低；selector 只拥有 page proposal，cache manager 仍验证 page generation、offset、residency 和 fallback。层级平均会丢信息，父节点误选会使细粒度证据无法入选，page 对齐也可能带入无关 token。[该受限实现](https://arxiv.org/html/2602.20732v1)用离线校准的 entropy / varentropy 99th-percentile 触发选择上下文刷新，它们是置信与不稳定性代理，不认证答案真值或完整因果状态恢复；校准、全节点评分、视图维护与回退均付费。LongBenchV2 质量读数和 synthetic workload 吞吐是两种评价，不能将稀疏预算或吞吐峰值写成同一请求的无损 SLO 保证。短 Context、选择稠密、代理失准或 gather 收益不足时，增加刷新或回退 dense FullKV 仍更合理。

<!-- SF-2026-ARXIV-2602-20732 -->

当 query 会改变页的相关性，逐维极值可以给读取候选一个可检验的上界。对本层同一 KV head、同一缓存版本和坐标中的有效 Key，维护每页最小值 mᵢ 与最大值 Mᵢ，则 Σᵢ max(qᵢmᵢ, qᵢMᵢ) 为该页任一 Key 的未归一化点积分数上界。各维极值可能来自不同 token，使上界偏松，按它排序只提出预算内的页面。运行时读取入选页的原始 K/V，并在所读子集内做 attention，完整 KV 仍驻留可供下一步重新选择。[Quest 的受限对照](https://arxiv.org/html/2406.10774v1#S3.SS4)还保留低稀疏层的稠密路径。每步的全页元数据读取、Top-K 和页 gather 以及缓存更新与映射校验都要计费；页面过粗、证据漏读、统计身份失配或短序列摊销不足时，可以提高读取预算或回退完整 attention。<!-- source-family:SF-2024-ARXIV-2406-10774 -->

页平均也可能掩盖少数尖峰 Key。另一条条件分支为每页保存 Key 均值与逐维标准差的范数，用 `q·mean + λ||q||₂||std||₂` 提出读取分数；GQA 中再对共享同一 KV head 的 query heads 取最大值，避免某个 head 的局部需求被平均掉。Dispersion 只补偿均值估计，不是该页包含决定性证据的证明，也不使稀疏读取等价于 dense attention。完整 KV 仍驻留，每步仍需全页评分、top-k 与 gather；页统计、query/head 身份、位置和实际读取预算必须一起维护。<!-- source-family:SF-2026-ARXIV-2605-27740 -->

如果允许训练，还可以以当前第 k 与 k+1 分数中点作 stop-gradient 阈值，在附近加 sigmoid soft mask，让边界页得到梯度，末期再对齐 hard top-k。训练适配与免训练的页选择是两条分支，不能共享一份免费收益声明。[受限文本与语音对照](https://arxiv.org/html/2605.27740v1)分别支持均值补偿和 soft-mask 的局部作用，却没有覆盖所有模态；正文还混用 page/token 预算措辞，因此不采用其峰值速度与质量的精确联合保证。统计维护、选择 kernel、稀疏适配及完整请求回归均付费；短上下文、选择稠密、页估计失准或净费用不合算时，保留原稀疏索引或 dense FullKV，不由较低读取预算批准生产 SLO。

刷新选择还可以由一次尚未提交的试算触发，而不只周期性检查选区。先在当前读取预算下生成候选，再把 logit margin、semantic hidden 与历史读出状态交给已训练的难度 detector；当它建议证据不足时，恢复试算前的 cache，扩大检索块预算，重新生成当前 token，然后才交给后续 prefix。这里扩大的是 attention 读取集合，不是模型支持长度，也不证明全部 KV 已被删减；detector 的 unknown/hallucination 标签只是提议，不是答案真值。[受限长上下文对照](https://arxiv.org/html/2603.18446v1)用合成人物材料训练和择优，其少读 token 不保证全任务质量保持或同比降低延迟。Runtime 必须把待定 token 与已提交 prefix 分开，并核清 cache、位置与 detector 等有状态读出的恢复责任；原文只说明 cache snapshot，不能当全部事务状态已经闭合。训练、标签、特征读取、快照、检索与第二次前向都付费，扩读重生也不自动成为已验证答案。恢复协议、代理或质量/全费无法验收时，保留固定预算、已验证的 full-context 读取与独立输出检查，不让一次 trigger 绕过提交和硬资源边界。<!-- source-family:SF-2026-ARXIV-2603-18446 -->

不同head也可以各留不同历史位置，却仍组成规则张量：先在每个KV-head内部按任务条件下的attention代理排序，把各head的第k条K/V成对放进同一物理slot，再让同层所有head保留相同条数，以层间预算决定各层长度。这个“组合token”只是不同head记录的打包，不是一个共同的原token或新语义向量。[KVCompose的受限对照](https://arxiv.org/html/2509.05165v1)不允许把slot序号当原时序；已消费的位置变换、原logical length、新query位置与GQA/mask资格仍须一致，规则shape本身不证明任意engine透明兼容。任务可见的评分人口也不等未来任意query，平均质量容差不保障每个任务；收集attention、排序、索引/搬运、位置metadata与新旧任务回归均计费，不能由少存条目直接推端到端加速。布局或位置不能验收、关键证据丢失或成本难摊销时，保留共同原位置集合、已验headwise格式或FullKV，而不让打包后的状态自证充分。
<!-- source-family:SF-2025-ARXIV-2509-05165 -->

层间保留数量也可以先由小量有标签任务数据离线搜索，再冻结成线上cache配置，而不只能均分或按固定金字塔。[EvolKV的受限分支](https://arxiv.org/html/2509.08315v1)逐组尝试预算、以实际下游fitness反馈，再让既有token选择器按所得数量保留；搜索器拥有数量proposal，不拥有被删证据的充分性或层重要性的因果解释。校准人口、scorer、模型/tokenizer、选择器和预算映射应共同绑定；扩展旧配置到更大总预算仍需重新验硬容量，逐层向上取整不能自动满足总cap。部分任务与换校准人口会反退，离线平均好也不授未知query无损。全部搜索前向/标签、配置验证、压紧与独立质量回归均计费，局部推理不含搜索成本；任务支持或预算失配时，保留均匀/已验固定分配与FullKV，不由少量校准样本批准普遍质量或端到端省费。

<!-- source-family:SF-2025-ARXIV-2509-08315 -->

不显式读取attention map时，还可先沿历史token轴平滑K/V，再用偏离平滑基底的程度提出保留集合：对每层K和V作DCT低通与逆变换，以原row到平滑row的误差合分，留下偏离较大的原始KV，而不是把平滑基底直接存成新cache。再按各层高频能量占比分配总配额，可以把token选择与层预算共同交给不依赖当前query的代理。这里的频率是token序列轴，不是RoPE坐标对；能量守恒也不证明语义重要性或attention输出误差有界。

[FlashCache首版的有限对照](https://arxiv.org/html/2511.16786v1#S3)支持这一替代选择器，但压缩后部分检索质量仍低于FullKV，cutoff与层配额会改变结果。DCT/IDCT、排序、整数化后总cap、原位置映射和压紧复制都要付费；短输入与长输出的摊销不同，单段decode倍率不能冒完整请求收益。零能量、配额或位置资格未闭时不能照补唯一recipe；证据被丢掉、分布漂移或净收益不足时，提高保留量、恢复已验selector或FullKV，不由attention-score-free批准任意模态无损、恒定延迟或服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-16786 -->

层预算还可以从局部压缩误差怎样传到输出提出，而不只把各层相似度或近期性当作可直接比较的重要性。一次小扰动下的 Taylor 近似，可将层内 attention 误差与下游敏感度相乘；[Video-MemComp的受限分支](https://arxiv.org/html/2610.32784v1)据此混合离线梯度先验、在线 attention/Value 代理与均匀份额，提出逐层缓存数量。它并未得到所有未来 query 的最优分配：代理和校准会漂移，激进压缩时小扰动近似也会失效，最终仍须核非负数量、取整后的总 cap 与实际质量。层内在 RoPE 前聚合相近内容，并以融合数量的 log-bias 补偿被合并项，只在相关 Key 和 Value 响应都接近、位置影响可控时近似保留 attention mass；内容相似或投影满秩本身不授任意 query、任意位置的无损性。局部层预算与合并几何因此是相关但不同的误差来源，不能用一个平均分数认证充分性。离线校准、在线统计、聚合和重排均付费，受测模型中部分中等长度质量回退，token 吞吐也未统一优于保留更多 KV 的对照。敏感度代理、位置或质量支持失配时，保留已验固定分配、更细原位置记录或 FullKV，不由更小 cache 批准长流信息无损、总内存恒定或端到端 SLO。
<!-- source-family:SF-2026-ARXIV-2610-32784 -->

稀疏选择还必须兑现固定形状 consumer 的生命周期合同，而不只是报告保留多少 token。一条[静态KV分支](https://arxiv.org/html/2511.03092v1#S3)将cache分成sink、recent ring与仅Prefill选择的Top-K区域：在 Prefill 固定 sink/Top-K 后，Decode 只更新 recent 区域；短 prompt 的 recent 尚未填满时先填充，满后才轮换。Top-K容量并不等于已有有效token数，消费者必须另带有效范围，避免把尚未填充或已经覆盖的slot当作历史证据。Sink/recent/Top-K预算、原位置、写指针、有效数和模型/layout共同定义读取资格，静态shape本身不认证索引正确或任意continuous batching兼容。该文精确PDF的公式与参考listing索引不一致，不能作为已验实现；各自最大batch和假定MTP acceptance缩放的吞吐也不等同同并发实测或SLO goodput，质量表有退步。选择、packing、metadata、全部Prefill/Decode与回退仍计费；生命周期、位置或质量无法验收时，保留原动态管理/完整KV与重算，而不由固定预算批准无损生成。
<!-- source-family:SF-2025-ARXIV-2511-03092 -->

### 从固定 Top-k 到按 Attention Mass 自适应的 Top-p

Offload 或 sparse attention 仍要回答“本轮究竟取回哪些历史 KV”。静态窗口和固定 Top-k 的优势是预算可预测、
kernel 容易规划；当任务、layer 与 head 的 attention 分布稳定时，这种简单性本身就是工程价值。问题在于固定
token 数没有表达它们承载了多少 attention mass：分布尖锐时可能多取，分布平坦时又可能漏取。

如果 selector 的 proxy 只能近似排序，runtime 最多安全地说“取前 k 个”；要推进到 Top-p，它还必须估计分数
大小，使累计 proxy mass 具有可解释含义。一条实验性路线是先对 Key 做随机正交旋转和中心化，把每个 Key
编码为 1-bit 索引并保存校正因子；Decode 时中心化并旋转 Query，将其量化为 INT4，用低精度内积估计
attention score，然后按累计质量选择 token，再只对所选 KV 与 local window 执行完整精度 attention：

```text
full KV scan
→ fixed-window / fixed Top-k retrieval
→ low-cost score estimator with an explicit error boundary
→ adaptive Top-p token budget
→ exact attention on selected KV + local fallback window
```

这里近似的是 selector，不是被选中 KV 的主表示；它也不同于 hard eviction，因为未选 KV 可以继续留在较慢
tier，供后续 query 重新选择。Runtime 新增的状态包括 binary Key index、校正因子、centroid、rotation identity、
Top-p policy 与 lazy-update frontier。Prefill 可以把索引构建放到低优先级 stream，与 dense attention 重叠；
Decode 则需要以 lazy update 控制旋转、量化和选取开销。算法上的较小扫描常数只有在 kernel、memory layout 与
phase-aware scheduling 共同成立时，才可能变成 wall-clock 收益。

这条路线的理论保证也有明确边界。无偏 proxy 和误差界只约束 attention-score estimation；它们不等于最终
生成质量保证。随机旋转后的分布假设可能被聚集的 Q/K、模型或 workload drift 破坏，Top-p 仍需要阈值校准，
线性索引扫描，以及在 KV FP16、校正因子 FP16、head dimension `D=128` 的论文 case study 中约 3.5% 的
估算索引空间和不规则 gather，也可能在短 Context、小 batch 或严格 tail SLO 下
抵消收益。RaBitQCache 的作者实验覆盖 LongChat-7B 与 LLaMA-3.1 8B/70B、LongBench、RULER 8K–64K、GSM8K
以及 NVIDIA Hopper 架构，但没有披露准确 GPU SKU、线上 arrival/concurrency、完整精度配置或独立复现；因此
本章吸收的是“estimator quality 使预算从 token count 进化为 probability mass”的机制，不把最高 latency
speedup 当作生产常数。以完整注意力为正确性要求，或上下文很短、不值得支付选择成本时，保留 FullKV。允许近似、分布稳定且误差已验证时，静态 Top-k 或规则窗口可省下动态选择的额外开销。

另一条容量分支不只近似当前排序，而是离线把未来若干Decode步骤的历史命中合成伪标签，固定预抽的Key与hidden state，只训练query-side检索器；运行时周期预测要从CPU取回的粗集合，再由原indexer在其中细选。[受限lookahead方案](https://arxiv.org/html/2606.09079v1#S2)仍保全局压缩状态和局部窗口，省去训练loop中的大backbone，不免前期backbone trace、伪标签制备、搜索与搬运费用。外层漏召回会改变可读历史，不能继承exact预取的补漏保证，也不能以减少KV推出更高服务吞吐。作者同模型长context对照存在RULER退步，MRCR更明显反退；无context任务的绝对保留量仍随候选历史增长，pointwise gate并不自带O(1)容量。阈值/周期、密集历史依赖与长度迁移须随质量和完整费用共同校准；未验证人口或索引漂移时，扩大取回集合、恢复完整读取或保守offload，不把局部平均质量接近当无损、安全或固定长度外推保证。<!-- source-family:SF-2026-ARXIV-2606-09079 -->

反复支付 selector 的费用还可在相邻 Decode steps 之间摊销，而不是压缩 KV 数值或让不同层共用同一缓存。一条 query-conditioned 分支先为 anchor query 完整评分并选 indices，后续仅在 query cosine gate 满足条件的 heads 上继承这份选择；不满足条件的 heads 仍重新完整评分，继承集合再用邻近位置扩张以保护局部证据。因此复用的是“本轮读哪些位置”的提议，当前 Attention 权重和 KV 内容仍各自计算，query 相似也不是重要 Key 集合必然不变的证明。[PrHS 的有限对照](https://arxiv.org/html/2602.08329v1#S3)须区分原预算与 dilation 后的实际预算、matched-budget 变体及刷新费用；某些质量/运行点仍不如 dense 或 H2O，最高 operator speedup 不是端到端生成收益，其 MI/near-oracle 普遍保证也存在支持集合与映射证明缺口，不据此认证无损。跨步继承、完整刷新与 gather 均计费；query drift、检索敏感任务或质量回归时，恢复完整 selector、扩大真实读取预算或回到 FullKV。层间变化的窗口和 Prefill 的 prefix 冻结是不同干预，不能把它们的节省都归给这条跨步复用路径。<!-- source-family:SF-2026-ARXIV-2602-08329 -->

稀疏读取也可能每步换一批位置，使较小attention读集仍产生大量host搬运；要减少这种churn，可以在训练时把选择拆为query-aware与query-agnostic两路：前者保留按当前问题重新召回的能力，后者对旧位置沿固定分数筛选且不复活已淘汰项，为驻留复用提供更稳定的子集。[NOSA的受限模型与offload实验](https://arxiv.org/html/2510.13602v1)因此同时改变消费者的attention语义和物理传输计划，不是给任意FullKV模型打开一个无损开关。先选后exp的实数排序关系也不替有限精度实现签等价，CPU表管理、UVA小块传输与selection开销仍在；驻留更稳定只在相关访问人口下减少部分换入，不保证所有未来query证据充分。训练、选择/页metadata、搬运和完整质量/容量回归共同计费；PG19每样本仅decode四步与各memory约束最大batch的比较，不能分离成普遍locality倍数，部分RULER/其他任务仍退。重新训练、质量或传输预算不合时，保留原dense/已验sparse、完整驻留或普通offload，不由读token更少批准更少总I/O、严格无损或线上SLO。

<!-- source-family:SF-2025-ARXIV-2510-13602 -->

当前 Query 也可以直接给历史的连续区间排序，不预建随请求变化的语义索引。[HiP 的受限 v1](https://arxiv.org/html/2406.09827v1#S3.SS1)每轮只评二分所得区间的首个 Key，保留预算内的分支，块路径对代表 Query–Key tile 取最大分，并让同一 Query 块复用候选。代表得分可能漏掉区间内的高分项，不能像逐维极值那样给出整个页的点积上界。入选位置依然用原始 K/V 按因果规则计算，未入选历史仍须可供后续查询。作者保留前部稠密层，并在解码中按步数刷新 mask；增加刷新间隔能摊薄选择，却可能降低摘要质量。应同时计分支筛选、稀疏读和原始历史驻留，并以同模型、同因果规则的稠密路径核对任务质量。短上下文或代表分数漏召回时，扩大预算、刷新或回到已验证稠密读。<!-- source-family:SF-2024-ARXIV-2406-09827 -->

### 将 Query 检索成本提前支付到 Prefill

前面的低精度 Key 索引仍要在每个 Decode step 扫描历史；它保留灵活性，却会随 Context 增长反复支付 selector 成本。若 Prefill 中的 Query 分布能够代表后续访问，可以反过来按 Query 的子空间聚类，将每个 centroid 对历史 Key 的 Top-L 短表提前构造。Decode 时只查新 Query 最接近的 centroid，合并各子空间短表，加入近期窗口，再对选出的 KV 做 Attention。新增 Key 需要更新这些短表；完整 KV 依然按历史长度增长，固定的是辅助检索表容量，而非总状态容量。

这条路径把逐步扫描变成一次构建、多次读取，适合长 Context、较长输出和索引成本能够摊销的请求，但增加聚类、短表维护、去重与不规则 gather。Query 离开 Prefill 分布时，最近 centroid 可能错过重要 Key；扩大 centroid probes、近期窗口或读取预算是质量回退，而不是无损保证。CPU 保存 KV 和索引、只向 GPU 搬运短列表，还把 CPU 查询和传输加入 critical path：作者预建索引的 CPU–GPU 路径在8K与16K Context 相对 H2O 反而较慢，某些 schedule 的质量也明显下降。短请求、分布漂移、构建成本无法回收或 tail latency 优先时，FullKV、简单窗口和直接扫描仍有价值。<!-- source-family:SF-2026-ARXIV-2604-08584 -->

如果 Prefill Query 能暴露 Decode 要访问的 Key 邻域，还可以把这份经验留在 Key 图上。先用已有 Prefill Q 对历史 Key 求精确近邻，再连接共同被一个 Q 选中的 Key，并去掉 Query 节点。这样 Decode 直接在 Key 邻接中近似查找，运行时少保一份 Q 表。图记录的是跨 Q/K 分布的访问关系，新的 Query 仍可能漏掉重要 Key。CPU 计算按当前 Query 取回的部分，GPU 计算常驻初始和近期 KV 的部分。两集合不重叠，按共同最大值校正各自 softmax 分母，再合成所选并集的读出。Prefill 精确建图、图和历史 KV 驻留、在线搜索及结果合并均需计费。原论文主解码对照不计预建索引。建图成本难摊销或查询分布偏移时，保留完整读取或扩大候选集合。[RetrievalAttention v1](https://arxiv.org/html/2409.10516v1#S3)

<!-- source-family:SF-2024-ARXIV-2409-10516 -->

另一条分支聚类的是每层、每个 KV head 的 prompt Key，而不是 Prefill Query：把位置不连续但方向相似的 Key 排入连续存储的块，每个 query 按 centroid 分数选择自己的整块，再读取原始 K/V。Centroid 只负责提出访问集合，不替代块内 Value，也不证明语义证据充分。为避免相邻 query 各选不同块后仍计算它们的并集，可反过来把选择了同一个 KV 块的 queries 聚到一起执行，再按各部分的 softmax normalizer 合并输出；这让逻辑上的 per-query 选择与物理上的块复用并存，causal 可见计数、位置和不重叠区域仍须单独正确。

[Coarse Semantic Blocks 的受限对照](https://arxiv.org/html/2611.04313v1#S3)显示，大块同时减少 centroid、gather 与 merge 开销，因而较大的 token 预算也可能比更细块的小预算更快、更准；块大小和读取预算必须连同 kernel 选，不应只最大化稀疏率。代价是整块选择会超出名义预算，当前 chunk 和近期生成区还另行密读，全部 prompt KV 也仍保留。用整份 prompt 拟合索引会让路由依赖较晚的 prompt Key，虽未让 attention 读取未来位置，却要求逐层处理整份 prompt，而非普通逐 chunk 过全层；仅以前缀拟合可以恢复普通 chunked prefill，但要重验质量和时间。原实验仍有长上下文检索退步，主配置复杂度也仍随长度二次增长；单卡单请求结果不授 continuous batching 收益。拟合、重排、全 KV 与临时缓冲驻留、每步选择、部分结果合并和独立任务回归均付费；分布、调度、容量或质量预算不合时，保完整读取、原查询短表或较保守的稀疏配置，不由块更大或读 token 更多/更少批准普遍速度和无损。<!-- source-family:SF-2026-ARXIV-2611-04313 -->

[RetroInfer 的另一条分支](https://arxiv.org/html/2505.02922v1#S4.SS2)不把未选区当零。对长期 KV 按 Key 聚类后，常驻区和当前选中的检索簇仍读取原 K/V、精算当前 Attention；对另一些不取回原 K/V 的估计簇，若 $c$ 是该簇的 Key 均值、$m$ 是其 token 数，则用 $m\exp(q\cdot c/\sqrt d)$ 近似未归一化 softmax 质量，用 $\exp(q\cdot c/\sqrt d)\sum_i V_i$ 近似加权分子。分别合并精确区和估计区的质量与分子，再用总质量归一化。这不是把代表向量当成一个普通历史 token，也不是精算若干检索簇后把其余簇置零。

Jensen 不等式只给出固定簇成员、同一 query、无额外不均匀 logit 偏置时，该簇未归一化质量的下界；它不为带符号的 $V$ 加权分子、最终 Attention 输出或生成质量兜底。这个分支仍要支付 Prefill 分段聚类、索引与簇统计量驻留和更新、GPU–CPU 取回、合并归一化和任务质量回归。如果查询转向少数关键 token、簇内 logits 分散，或索引和搬运花费超过省下的读取，保留较大的精确读取预算或 dense 基线；分别比较相同批量和各自可行批量下的表现。<!-- source-family:SF-2025-ARXIV-2505-02922 -->

长视频持续到达时，另一条聚类分支改变的是历史 KV 的管理单位，而不是先把 Prefill Query 聚成短表。它先按 visual embedding 分组，再在各视觉组内对每层 Key 分别聚类；完整历史 KV 留在 CPU，GPU 保存 cluster centroids 及近期窗口，查询先粗后细选 cluster，再以较大单位搬回。全局代表向量只是历史近似视图，centroid 相似不证明选中了所有任务证据；cluster membership、层/位置和实际 causal mask 仍须与返回的 KV 一致。<!-- source-family:SF-2026-ARXIV-2604-10060 -->

[受限 streaming VLM 执行](https://arxiv.org/html/2604.10060v1)还将维护与自然读取合并：invalid cluster 不在 GPU 时，新增 KV 可先以可检索 singleton 保留，等原 cluster 被取回再 split/更新；这减少 maintenance-only transfer，但需要核成员归属、去重、索引更新与就绪顺序，不授零遗漏。邻层 Query 预取只能提议搬运，实际 Query 仍须补漏；在线 variance/阈值不照录为唯一 recipe，compactness 也不是语义一致性。Clustering、代表向量/全历史驻留、maintenance、prefetch/gather 与回退均付费，有限模型有质量和延迟反退，TTFT 不等全部响应时间。流分布、检索质量或真实费用不合适时，保留 token-level offload、完整读取或更保守窗口，而非从较大传输块批准无损长视频或全服务收益。<!-- source-family:SF-2026-ARXIV-2604-10060 -->

### Attention Normalization 与 Eviction Policy 是联合设计

softmax 的相对归一化使某个 token 的分数依赖同组其他 token；硬删除又会改变剩余项的归一化关系，因此训练时的软重要性与运行时淘汰可能并不一致。采用独立门控能够减弱这种耦合，却要求重新训练并校准新的注意力分布。系统应把 normalization、importance predictor、删除动作和 checkpoint identity 作为同一个兼容性合同，而不能把 learned eviction 当作可任意挂接的插件。
<!-- source-family: arxiv:2608.23296v1; semantic-body-binding: attention-normalization-eviction-joint-identity -->

训练不出可用排序时，应先诊断目标而非只扩大 scorer：[Gate 的受限分析](https://arxiv.org/html/2611.07605v1#S3)指出 softmax 内逐 query 的共同 additive shift 会消去，dense 路径可达时 LM loss 下降也未必约束压缩排序。冻结模型自己的误差与压缩误差须分开；固定必保项、让其余项竞争有限 mass 并蒸馏 dense 输出是受测替代，不是通用最优。跨 head 绝对 score 不可比时，另按 retained mass 分预算，让 centroid 经同一 normalizer 读取。低容量 scorer 确会明显退步，不能写容量永不重要；self-evicted prefix、训练/校准、额外打分和完整质量费用仍需验。目标、容量或净收益不合时保较强 scorer、可信固定预算或完整 KV，不由 loss 下降批准可用 eviction。
<!-- source-family:SF-2026-ARXIV-2611-07605 -->

### 未来 Query 近似怎样改变保留预算

若希望保留原始KV条目，也可以先近似未来的读取者，而不直接优化一块合成缓存：由当前query的Top-p集合估计每份候选读取的条数，再从prefill hidden的逐channel统计采样、投影出多份近似query，分别选取原Key索引并取并集，让该集合提出request/head的驻留预算。[GVote的受限分支](https://arxiv.org/html/2509.03136v1)改变的是预算producer，不使diagonalGaussian成为真实未来分布，平均位置旋转也不等任意真实RoPE位置；样本并集不能保证未见query的attention mass或答案质量，当前query集合亦不能默补为必保项。阈值、样本数、统计人口和位置协议须与模型、原KV及索引身份一起保存，runtime仍单独执行硬容量与合法位置检查。拟合、合成query评分、Top-k/去重、gather和不规则layout均付费，样本增多还可能扩大临时矩阵并OOM；usage下降不是总GPU或服务时延同比下降。未来读取分布、质量或完整预算失配时，保留FullKV、固定窗口/已验Top-k或可恢复的完整读取，不由一次近似投票签发无损淘汰。
<!-- source-family:SF-2025-ARXIV-2509-03136 -->

未来query的近似也可以不经多次采样投票，而直接产生一份确定的排名。若把query拟合为均值`mu`、协方差矩阵`Sigma`的Gaussian，对固定key有`E[exp(q^T k/sqrt(d))] = exp(mu^T k/sqrt(d) + k^T Sigma k/(2d))`；把这些未归一化期望再归一，可提出原KV条目的重要度。[Expected Attention的受限分支](https://arxiv.org/html/2510.00636v1#S2)在理论评分中再加小常数并乘输出投影后的value范数，而实际基准为节省内存只用原value范数，两者不能默认为同一配置。它避开显式未来query和完整attention矩阵，但归一化期望并不等于真实softmax的期望，平均未来RoPE矩阵也不等于真实位置混合；逐项贡献大小更不是联合删除后最优的输出误差。

这份selector需要将拟合人口、位置区间、value评分、压缩率与原缓存身份一起保存；统计估计、协方差二次型、排序/gather和kernel不规则性仍付费。论文的单H100/BF16峰值显存和有限任务质量支持这条选择分支，不证明其未优化PyTorch路径已有净吞吐或并发SLO收益，手动比例与重尾/分布漂移仍限制未知未来读取。近似失配或关键历史不能永久丢弃时，保留更多原条目、原淘汰策略或FullKV，而不由Gaussian闭式分数签发无损压缩。<!-- source-family:SF-2025-ARXIV-2510-00636 -->

缓存条目还能按不同证据权限读出，而不是只分保留与删除。辅助模型可以只提名位置，运行时再按原模型与位置身份取回原 K/V；也可以保留原 V，却用辅助模型的权重做近似聚合。第二种不等于精确读回，第一种的选集也不保证与 FullKV 相同。[SmallKV 的原 v1](https://arxiv.org/html/2508.02751v1#S4)支持这种分工，但两路权重如何共同归一仍不宜照录为通用执行式；其受测 TTFT、TPOT 也并非各档都领先。辅助前向、额外缓存、回取和近似误差要分验；预算、归一或质量不合时，保可回取原件与已验的严格读取。<!-- source-family:SF-2025-ARXIV-2508-02751 -->

### 从昂贵 Oracle 到 Learned Eviction Policy

另一条演进并不改变“按效用淘汰”的目标，而是降低产生 utility score 的成本。Heuristic policy
无需训练，却可能在任务变化时失准；用额外 forward/context reconstruction 生成 oracle-like score
可以获得更丰富信号，但无法放进长 Decode 的在线 critical path。于是可以离线用昂贵 scorer 产生
监督数据，再训练 per-layer surrogate 从 hidden state 预测每个 KV head 的 token score：

```text
training-free heuristic
-> expensive post-hoc oracle score
-> model-specific learned surrogate
-> threshold + recent-window safeguard
-> variable per-head cache
```

Threshold 使压缩率随输入信息密度变化，recent window 则保护位置和局部依赖。但这不是从 logical
compression 自动得到 physical savings：surrogate parameters、score buffer 和不等长 head cache 都是
新状态；现有 PagedAttention/FlashAttention 的规则 block/kernel 可能无法直接执行。FLOP estimate 也不
等于 wall-clock、HBM saving 或端到端 throughput，必须在真实 engine、arrival、batch 与 tail SLO 下验证。

Learned policy 还把 base model、adapter、tokenizer、RoPE、training corpus、threshold 与 policy revision
加入 cache identity。Distribution drift 或 score error 会造成不可逆 eviction，因此需要 shadow/full-KV
对照、回退阈值和质量 regression。无法维护这套 lifecycle 时，training-free heuristic 更简单；没有
variable-layout kernel 或错误代价极高时，FullKV 仍是正确性基线。

也可以不为每行制作一个固定的重要性标签。若今天删了甲，明天乙也许就是仅剩的证据。[DistillCache 的训练分支](https://arxiv.org/html/2608.08878v1#S3)沿同一序列保留全量和裁剪两份缓存，用两路下一词分布的 KL 差异评价策略；训练时给基于注意力、值范数、位置等特征的排序加随机扰动，部署时去掉教师，确定性保留前若干项。本轮 logits 已经算出，删行改变的是**下一步**可用的历史。训练要承担双份缓存，服务仍要取特征和打分；原文在四分之一预算下的吞吐还略低于启发式方法，不能用相对全量的收益证明学出的排序总值得部署。

Future utility 的来源还可以进一步分叉。Prompt-local attention 最便宜，却只观察已经发生的读取；显式生成一段
draft 可以近似未来 query，却把额外 Decode 放到 TTFT critical path。一条中间路线离线用真实 response 产生
future-importance target，再训练只对 soft lookahead tokens 生效的 selector artifact，让 Prefill 同一次 forward
估计将来可能读取的位置：

```text
prompt-local heuristic
-> explicit future draft
-> learned implicit lookahead query
-> per-layer kept-index set under cache budget
```

它以额外 embedding/adapter、训练数据和 selector drift 换取更低的在线估计开销。Base model、selector revision、
prompt template、sampling policy、domain、cache budget 与 kept indices 必须进入同一 cache identity；lookahead tokens
不应混入普通 Decode history。错误选择仍是 silent eviction，且 per-layer top-k 可能放大 paged-block fragmentation；
LookaheadKV 的单请求作者实验不覆盖 continuous batching、prefix sharing、quantized KV 或 Decode-stage drift。
因此 FullKV、prompt heuristic 与 draft verification 均继续成立；隐式 lookahead 只在 selector 可回归测试、
workload 相对稳定且节省的 TTFT 足以覆盖 artifact lifecycle 时使用。

不愿生成真实 future draft 或维护 trained selector 时，还可在 Prefill 临时追加少量 synthetic tokens，给它们即将开始 Decode 的 position IDs。其 queries 累积读取原 prompt keys 的 attention，选出保留集合后，probe 自身的 KV 与未选历史一起移除，真实 Decode 仍从原 prompt 终点开始；不能把 probe 计入交付文本或把压缩后 slot 序号当成新的 RoPE 位置。这条 training-free 路线利用位置对 query 几何的影响，但不是获得真实未来信息：attention-TopK 重合只测一个保留 proxy，不能保证答案的因果证据未被删。<!-- source-family:SF-2026-ARXIV-2603-11564 -->

Probe 内容、长度和位置仍须与 model/workload 共同校准。Prefix/suffix 内容可能比随机 tokens 更好；过长 probe 增加前向、排序与临时状态，也可能因远期 position 和互读而稀释信号。放在 prompt 内部会受 causal mask 限制，移动到更远未来又可能失配，因此“位置重要”不等于内容可忽略。[受限长输入、短输出的作者对照](https://arxiv.org/html/2603.11564v1)里，质量仍低于 FullKV，batch1 吞吐和 TTFT 也有代价；Prefill 一次选择不解决长输出动态增长，更不证明 page reclaim 或在线 SLO。质量/成本回归不通过时，prompt-local、trained lookahead、真实 future probe 与 FullKV 继续作为不同成本路径共存。

显式未来也可来自冻结 target 自己采样的短 response-side trajectories，不另训练 selector。按这些未来 queries 估计删除某条 KV 对 attention 输出的投影影响，再聚合成保留分数；探测轨迹用后丢弃，不成为正式 decode history。均匀聚合估计原采样人口，按可靠性重权则改变估计目标，不是答案真值，也不保证同时删除多 token 的全局最优。

[LORE-KV v1](https://arxiv.org/html/2610.07643v1)的 H100 80GB 受限对照中，单 future 已获得大部分收益，更多 future 边际递减；受测每样本 wall-clock 反而比 AnDPro 更慢，较大预算亦有质量回退。Lookahead、投影、排序与布局代价必须计入端到端预算，采样规则和 target revision 随保留集合绑定。未来人口失配或质量/成本不成立时，prompt-local、learned lookahead 与 FullKV 仍可共存。<!-- source-family:SF-2026-ARXIV-2610-07643 -->

不另生成再丢弃future draft时，也可先保较完整的历史，让首段正式输出积累真实query，再按这份观察窗口选择较早KV并保护recent window；它改变的是何时不可逆逐出，而非获得未知未来。[受限延后分支](https://arxiv.org/html/2606.09508v1#S4.SS3)的[具名执行路径](https://github.com/SHA-4096/EntropyInfer/blob/9c6fe2e3e8517bc83fcfde56489638f3efa69b47/entropy_infer/hijack_pangu.py#L311)在触发step更新持久cache，本次attention仍用旧局部状态，后续才消费压缩结果；已生成queries与prefill末查询的比例、gap、pooling和protected window共同定义selector人口，不能混称丢弃式lookahead。正式输出省去额外draft，却要先支付全量驻留、query累积和排序，晚期需求漂移仍可丢关键证据；局部摘要质量反退与短输出runtime不认证质量无损或长输出SLO。原印刷prefill归一/夹序与代码variant不一致，此处不采用其精确recipe。观察不足、位置/布局不兼容或净质量—费用不合时，延后逐出、扩大预算或保FullKV，不由真实query身份自签未来充分性。<!-- source-family:SF-2026-ARXIV-2606-09508 -->

正式输出还可不只为第一次逐出提供观察，而在长Decode中反复刷新选择器：每经过一段已生成query，就移动观察窗口、重新聚合其对当前可见KV的attention，再保近期窗口并逐出低分旧位置。[SnapKV-D的受限对照](https://arxiv.org/html/2512.12008v1#S4.SS1)将原Prefill末窗选择改成周期性消费真实生成历史，解决的是选择信号随推理漂移，不是预知未来或恢复已删证据。窗口长度/刷新时钟、累计分数人口、survivor原position与KV必须共同更新；分数重算、排序与压紧都付费，名义cache预算也不代表含当前窗口/临时状态的严格总HBM。选择改变了后续推理，低预算可能生成更长甚至不终止的轨迹；所以要同时结算质量、完整输出长度和端到端时间，不能只看每步读更少KV。有限greedy/2048上限的单卡对照里，压缩方法吞吐仍可低于FullKV，正文与附录seed计数不齐亦不授统一显著支配。全部选择/搬移与额外生成均计费；观察不足、证据不可丢或净预算反退时，保更宽容量、FullKV、offload/重算与明确中止，不由滚动attention或较少驻留签发无损reasoning和Serving净速。<!-- source-family:SF-2025-ARXIV-2512-12008 -->

若完整 KV 仍保留，刷新时用全历史计算分数来重选 KV，与同一步用全历史的 V 汇聚注意力输出，是两个选择。[RefreshKV v2 §5.2 表 4](https://arxiv.org/html/2411.05787v2#S5.SS2)在 Llama-3.1-8B 的 HTML→TSV、0.5K 输出长度组、固定每 10 步刷新对照中，两种刷新输出方式得分相同；仍定期读全量但关闭重选会退步，两种刷新方式也都落后于始终用完整 attention。只汇聚稀疏集仍须支付全历史评分，不能外推到其他任务、长度或整机显存。完整历史驻留、评分重选和端到端时延分别计费；完整历史存不下时保已验证的有界读集，质量不达标且容量允许时可回到完整 attention，但已逐出的历史不能靠刷新恢复。<!-- source-family:SF-2024-ARXIV-2411-05787 -->

未来问题未知又需要一个可复用的压缩 cache 时，全上下文条件下逐块重建能提供保留分数，却要为每个块再做一次前向。一个替代分支先用普通 Prefill 已产生的 Q/K 虚拟重建，只对首块真正重建；各层各 KV head 分别从首块的虚拟分数与真实分数拟合分位映射，将后块分数放到同一比较尺度，首块仍用原真实分数。这里校准的是跨 head 的预算分配，不是恢复遗漏的 query 条件或证明逐 token 重要性不变。[受限对照](https://arxiv.org/html/2610.00412v1#S2.SS3)中，全局共用一张映射不足，重剪时也有代码补全等分项反退；重建开销下降与整个 Prefill 时延不同，额外 scoring、排序、压紧和 Decode 继续增长的 KV 都不能省略。后块统计漂移、关键任务回归或净收益不足时，仍保完整 KV 或已验的真重建路径。<!-- source-family:SF-2026-ARXIV-2610-00412 -->

未来问题未知时，rehearsal 预算还可按内容密度分配，而不是均匀追加 token。先以 context 内 salient anchors 所在句的信息量估计各 chunk 的 rehearsal 预算，再另加模型自生成且引用原文的 QA read-outs，以两路 rehearsal 所得保留分数共同选择 KV。内容密度与自生成 QA 仍是未来读取代理，不是真实未来 query 或答案真值；预先知道实际问题的 oracle 只用于诊断，不能混入部署方案。<!-- source-family:SF-2026-ARXIV-2610-12133 -->

[受限当前 v1](https://arxiv.org/html/2610.12133v1)的主要优势在很紧的 3%–5% 预算，20%–30% 并未保持优势，长依赖任务还存在低于对照的结果。QA 生成、rehearsal 与排序均增加成本，少量文档计时亦不证明在线 SLO。信息密度或 anchors 失准时，均匀 rehearsal、原 query-independent selector 与 FullKV 仍应保留；随后才考虑需要重训表示的 gist 分支。

稀疏读取也不必先永久删除原始 KV。另一条分支在 continued pretraining 中插入可学习的 gist token，让其压缩 chunk 并承担 query 路由：当前 query 与 gist key 计算相关性，选中的 chunk 同时展开 gist 与原始 KV，未选中的暂不读取；GQA 的各 query head 选择后取 union。它把“生成压缩表示”与“选择细粒度读取”连在训练目标中，而不是把摘要当作事实 oracle。[这一分支](https://arxiv.org/html/2604.20920v1)首层不做选择，因为 gist 初始表示相同；所需 CPT、可选稀疏 mask 微调、位置规则和模型版本共同定义可执行 artifact。硬 Top-K 本身不能仅凭 end-to-end 表述就被视为可微。<!-- source-family:SF-2026-ARXIV-2604-20920 -->

这里减少的是活跃 attention 读取，不等于减少保留原始 KV 的总驻留量；GQA union 也可能放大实际读取预算。训练 gist、保存原始 KV、计算路由及展开都要计入成本，论文未证明某种 tier placement 或 serving kernel 已实现。Qwen2-7B/Llama3.2-1B 的受限质量对照中 Full-FT 平均仍更高，8H100 训练配置不是推理时延或并发 SLO 的证据。路由失准时可扩大读取或回退 FullKV；短历史、所有位置都可能重要或不愿承担重训成本时，原有完整读取与 training-free selector 仍更简单。原始 KV 若需跨层级存放，下一节再接手其可恢复性，而不是由 gist 自动获得容量节省。

<a id="把高精度-importance-scoring-移出-target-critical-path"></a>

### Decode 检索可由辅助模型提前，但目标仍读自己的 KV

在连续 Decode 中，可用辅助模型作为每轮提前运行的检索头：保留蒸馏模型的 embedding、Q/K 投影与其自己的完整 Key 历史，先按 head 选出本轮要读取的目标 KV，再依 GQA/MQA 的共享关系合并索引。目标各层沿原位置读取自己的 KV，不能拿辅助模型的 Key 代替目标缓存。检索先于目标层执行，为异步搬运留下时间；相邻轮已驻留且仍被选中的位置可以复用，只搬入新增读集。这里预测器实际决定近似 Attention 的读集，与只给 exact selector 提供预取提示、漏项仍须补读的路径不同。<!-- source-family:SF-2025-ARXIV-2512-00722 -->

输出分布蒸馏得接近，并不证明两个模型关注同一位置，信息量不等式也不能认证逐 head 检索充分。[SpeContext 的有限对照](https://arxiv.org/html/2512.00722v1#S4)因而只支持这条近似分支：小预算、长输入或代理失配仍可能损失质量或反而变慢。辅助头、完整 K 历史、索引与跨层映射、取回 buffer 和实际搬运都要计入容量与延迟，不能由固定 KV 读取预算推出总存储恒定；按序列长度逐层 offload 的阈值还依赖 runtime reserve 和精度假设。所测较大并发吞吐混合了 backend、容量与稀疏计算收益，不代表同 batch 或在线 SLO。代理、位置/head identity、质量或净费用失配时，扩大读取预算、使用目标侧选择或 FullKV，而不是让近似读集继承 exact 全历史语义。

### 固定预算内的冗余修正与集合选择

Recoverable tiering 需要额外存储层，另一条较窄的分支是在既有 eviction 结果内寻找“保留项与误删项之间的
可替代冗余”。若某个被删 token（orphan）的注意力重要性高于一个仍被保留、但与其他保留项高度冗余的 token
（donor），运行时可以在不增加 cache budget 的前提下，把 orphan 换回、把 donor 换出：

```text
eviction result
→ estimate donor / orphan pairwise redundancy
→ swap important orphan in and redundant donor out
→ keep the same KV budget
→ verify quality under the same model, layer and workload contract
```

这不是用 donor 重建 orphan 的 K/V，也不是通用纠错码；orphan 的原始 K/V 必须仍可从候选状态取得，修复动作
只是固定预算内的成员交换。Pairing policy 拥有重要性、冗余度、交换预算与 pair identity；cache manager 负责原子
更新 kept set。它用 pair search、候选状态与交换 metadata 换取对少量误删的纠正，错误 donor 选择会把一次选择误差
变成另一处信息丢失。冗余结构随模型、层、位置和 workload 漂移，因此必须与 calibration revision 绑定，并保留
FullKV、cold-tier recall 或不做交换的退化路径。作者结果只说明该分支在其模型与任务合同中能改善部分 pruning
结果，不证明任意 token pair 可互换，也不证明端到端 serving latency 必然下降。

成员交换是在已有 eviction 结果中修复误删，另一条分支则在构建 kept set 时就让排序依赖已选集合。Mean attention 与窗口内 dispersion 先构成归一化基础分，每次 admission 再加入候选 key 与已选 key 的最大 cosine 项；通常负的相关系数用于抑制冗余，但它不是独立 token TopK 后的同义修复。Post-RoPE 的 key 相似性只提供该表示坐标下的相关 proxy，不等于内容可互换或语义真值。先截取有限候选再逐步选满 budget，能够显式权衡覆盖与重复，也引入顺序依赖及约 `O(B²d)` 的选择成本。[受限机制与评价：diversity-aware eviction §3–4](https://arxiv.org/html/2609.30738v1)

更细的 depth profile 不自动更好：作者多数任务的层间系数缺乏稳定结构，部分 passage retrieval 的中深层反而偏好正相关项，不能把负冗余权写成普遍最优。开发集搜索阈值小于估计噪声，不是显著性判据，搜索与测试的答案评分协议也不同；有限 FP16、SDPA、固定 budget 的结果尚不能认证生产收益。离线 profile 和标签搜索要计入准备成本，在线 greedy selection 也可能增加端到端延迟。只有层／任务对照支持精细化时才采用 profile；分布或预算改变后重校准，否则简单 mean-TopK、不做交换或 FullKV 都是合理退化路径。
<!-- source-family:SF-2026-ARXIV-2609-30738 -->

### KV Eviction 应显式承认自己是有偏估计

heuristic importance score 不是 token 真实未来价值，而是基于有限观测的有偏估计器。把淘汰写成 probabilistic decision，可以显式表示不确定性、decode correction state 与采样成本；但概率计算本身可能昂贵，且逻辑删除只有在物理 page 真正回收后才兑现内存。系统要共同报告质量、估计开销、纠错频率和实际 bytes，不因形式更“概率化”就假定更准确。

例如只剩一个名额，甲、乙两块的权重暂为 2、1。每次按分数截断，乙这次就出局，再重要也等不到下一轮。若两块各抽一个独立均匀数 `u`，取 `u^(1/权重)` 较大的块，乙在自己的抽值为 `v` 时有 `v²` 的机会胜出，对 `v` 从 0 到 1 积分即为 `1/3`。这也意味着本来必留的甲有机会被挤掉。若每轮都要活下来，须连乘给定此前还在时的留存概率，不能把一次机会当作长期保证。

[Nexus Sampling 首版 §2](https://arxiv.org/html/2606.23961v1#S2)把打分和抽选分开：在近期查询对各块的注意力均值之外，再逐行累计，和已有累计向量内积大的行获得更大权重，归一后补入原分数。先扣掉必留的起始块与近窗，再按随机优先级竞争余额。上例只抽一次；作者默认对每块取五次优先级的均值再排名，不能套用例中的入选概率。随机种子、已保留块和评分窗口都影响回放。

[表 3 与表 4](https://arxiv.org/html/2606.23961v1#S5)回答不同问题。在 50 道编码任务中，每轮重读原文会让被淘汰项重新参选；跨轮真删除、Prefill 和 Decode 都淘汰、只留 20% 时，该方法解出 8 道，MorphKV 解出 9 道，都少于全量的 12 道。另一个速度对照是单 H200、Llama-3.1-8B-Instruct、BF16、8K 输入、batch 1，不能用它证明上述编码请求等质加速。若某段不能冒险丢失，就显式保护、另留可恢复副本，或继续用完整历史。

即使淘汰器在平均任务分数上几乎不掉分，少数请求仍可能失去关键证据；因此容量预算不能单独决定上线强度。先固定完整 KV 为同请求对照，声明可容忍的效用下降幅度、允许发生的请求比例和目标任务分布，再用独立校准请求选择可接受的 retention policy；若没有策略通过检验，就保持完整 KV。这是在原有“挑哪些状态”之上增加部署决策层，不改变淘汰器本身。它以配对评测、校准样本和更保守的显存占用，换取对声明分布下请求级退化频率的有限样本控制；不能把该保证说成每条请求都安全，也不能忽略原本完整 KV 答案的绝对质量。任务构成、模型、解码方式或请求分布变动后须重新校准；校准不足时，固定预算或完整 KV 仍是明确的共存选择。<!-- source-family:SF-2026-ARXIV-2609-27981 -->

混合线性/Full Attention 视频模型还有一条跨状态信号：固定大小的门控线性 Attention recurrent state 可以记录新视频 chunk 对长期表示的净变化，而 Full Attention KV 仍随流长度增长。未知未来问题时，可在 ingest 阶段用该状态的归一化变化为 chunk 标记保留优先级，再与 sink、recent window 和时间分桶组成预算内的 KV 集；问答产生的状态应回滚，避免当前问题污染后续视频保留决策。这比只看 KV 自身权重多用了一种模型内信号，却不是“变化小就必定无关”：状态漂移可能遗漏后续问题所需细节，时间分桶、chunk 大小与额外计算也改变代价。作者六个长视频基准及所测 hybrid backbone 支持受限的 query-agnostic 淘汰分支，不证明任意文本模型、未来查询或实际线上 tail SLO 都受益；无相应 recurrent state 时沿用原有 KV 策略。<!-- source-family:SF-2026-ARXIV-2609-27470 -->
<!-- source-family: arxiv:2608.28293v1; semantic-body-binding: probabilistic-kv-eviction-estimator -->

### Value-aware Termination 只能提前结束读取，不能接管正确性

完整 attention traversal 在任何 value 分布下都容易解释，是高风险请求和未知 workload 的正确基线；KV 变长后，
即使 residency 已经解决，逐 block 读取仍会消耗带宽。运行时可以跟踪 accumulated output 的幅值与方向稳定性，只有
当剩余 blocks 的可能贡献落入经过校准的误差预算时才提前停止。selector 仍决定哪些 KV 可见，kernel termination
只决定本次读取何时结束，不能把“目前看起来稳定”冒充完整 attention 的证明。

它以额外 accumulator、上界估计与分支发散换取较少 memory traffic；head、position、precision 或 batch 变化都会使
threshold 漂移。无法证明剩余贡献边界、线上 probe 超界或结构关键 token 未被覆盖时，必须回退 full traversal。
exact-v1 只支持作者模型、context、cache policy 与 kernel 路径，不能外推 production tail SLO。

<!-- source-family:SF-2026-ARXIV-2606-00024 -->

## 压缩表示：从少存条目到降低每条记录的成本

选择原始条目保留了清晰的位置身份，却只有“留或删”这一个离散控制量。若仍希望许多位置可被读取，可以沿 feature、depth 或 precision 改变它们的表示；也可以把 omitted entries 的响应拟合成小型 residual/synthetic state。它们保留的信息不同，不能只按名义 compression ratio 排序。

关键还在消费者：低秩或低比特状态若每步都先完整展开写回 HBM，再执行原 Attention，容量可能下降，读写与重建反而增加。下面因此把 producer、编码对象、append frontier 和真正的 Attention reader 放在一起讨论，质量与实现费用也跟随各自机制，而不是统一留到章末。

相似性压缩之前，先检查模型是否已声明可精确利用的代数冗余。若某层的K是V乘固定尺度、再只对部分维度做位置旋转，不旋转部分的尺度可折到query；缓存只需保存完整V和旋转过的K子集，再让K/V以重叠的strided views读取同一行。这样可保留原attention kernel，却不是任意模型都能K=V，更不是只存V后免费重建全部位置；重叠区写入值、scale和输出置换必须一致，实数等价仍不保证原stock浮点轨迹相同。

[Gemma4的有限paged原型](https://arxiv.org/html/2611.23035v1#S3)显示逻辑640/1024值节省还会被page padding、hybrid层组和prefill reservation稀释。更多请求真正跨过固定pool容量门槛时才可能提高吞吐，固定batch的运行时变换反而变慢；原16-bit单路径的短题/needle与同变换emulation检查，不认证目标长context质量、默认FP8 KV叠加或graph路径。布局转换、allocator、connector传输和质量都要验收；收益或兼容性不合时保留完整分离K/V，不因不改kernel就承诺零成本。<!-- source-family:SF-2026-ARXIV-2611-23035 -->

没有这种精确别名时，可以用模型适配换取近似的缓存表示。[EliteKV v1 §3](https://arxiv.org/html/2503.01586v1#S3)在离线校准时按每个注意力头与原 QK 分数的偏差选择要保留的 RoPE 频率对，缓存对应的旋转 K 分量；其余不旋转的 K 与 V 的投影矩阵拼接后联合低秩分解，让二者共享缓存中的 latent，但各自有上投影。选频不是在线重选，也不是训练新的频率；这种近似改造需要模型适配，不能当成原生投影或精确别名。选择频率、适配训练、两类状态驻留和读出 kernel 都要计费，逻辑 KV 变小不等整机 HBM 或端到端收益。旋转语义、质量或执行布局验收不合时，保留原分离 K/V。<!-- source-family:SF-2025-ARXIV-2503-01586 -->

### 从统一跨层共享到 Token × Depth 自适应残差

KV redundancy 不只存在于 token 轴，也可能存在于相邻层的 representation 轴。最简单的 depth sharing 让多层
共用同一缓存，能显著减少字节数，但它把“相邻层通常相似”误写成“所有 head、token 与时刻都可统一共享”。
少数 retrieval-sensitive head 或指令/entity token 的层间差异一旦被抹掉，后续 Decode 无法恢复原始证据。

对既有 checkpoint，还应先问“相似”是否在同一坐标系中度量。每个 attention head 的 Value 与输出投影存在成对的线性自由度：把 `V` 换成 `VT`，同时把 `W_O` 换成 `T⁻¹W_O`，可逆变换本身不改变该 head 的输出。先在校准数据上匹配跨层 head、寻找对齐变换，再离线折叠到相应权重，便能比较和平均对齐后的 Value，而不必在每个新 token 上增加投影。这是固定模型的重参数化分支，不是下面需要重新训练的共享架构；head 的排列须在相关投影中一致，不能任意混合不同 head。Key 还有 RoPE 的位置变换约束，不能直接照搬 Value 的自由度。<!-- source-family:SF-2026-ARXIV-2610-12338 -->

这里必须分开两种保证：成对折叠是等价变换，跨层取平均却是有损压缩。可先让当前步消费完整 Value，再把离开保护窗口的状态并入共享缓存；仍须支付校准、窗口维护与合并成本，并检验重参数化身份、prefix 复用及多请求布局。[受限跨层 Value 对照](https://arxiv.org/html/2610.12338v1)支持对齐比直接平均更好，不证明所有任务无损：其 Llama-3.1-8B、A100-80G、8K输入/256输出、batch 1的三次均值中，KV容量下降而 TPOT 从21.0增至27.8毫秒。因此先按质量—容量—延迟联合选择工作点，不能把“没有额外 attention 投影”写成整体零开销；校准迁移、质量或延迟不达标时仍保留逐层 FullKV。

如果共享拓扑在训练前确定，可以让每组相邻层的首层生产并缓存 K/V，组内后续层保留各自的 Q 投影，读取同一份 K/V 并分别计算 Attention。[Cross-Layer Attention](https://arxiv.org/html/2405.12981v1#S2.SS2) 用这样的前置生产路径减少缓存的层数。首层已经生成当前 token 的 K/V，组内后续层仍能保留因果对角上的读取，无需像后述顶层生产方案那样屏蔽它。驻留记录只有一份，各层仍有自己的读取和计算；若共享组跨越流水线阶段，还须转输生产层的激活。采用这一训练拓扑前应同时验收质量、KV 驻留、跨阶段传输和全工作负载延迟，已有的逐层训练 checkpoint 不能直接套用。<!-- source-family:SF-2024-ARXIV-2405-12981 -->

固定共享拓扑的 KV 容量还取决于每个生产层保留的 head 数。按同批量、长度、head 宽度与精度计算，[MLKV 的受限对照](https://arxiv.org/html/2406.09297v1#S3)中缓存大小随生产层数和每层 KV head 数的乘积变化。将同一预算分散到更多层，会让更多层各自产生状态。将预算集中到少数生产层，则让组内不同 Query 共用相同的 K/V。在作者的 Pythia-160M 继续训练对照中，相同总 head 数时，跨层共享在多数受测任务上弱于对应的 GQA 或 MQA。当全栈 KV head 总数低于层数时，至少有一层必须读取别的生产层所写的 K/V。原实现 batch 8 的吞吐未见显著提升。每个消费层仍需读共享状态并计算 Attention，应将质量、缓存驻留与实际搬运费用一并核验。<!-- source-family:SF-2024-ARXIV-2406-09297 -->

跨层共享也可以在训练时成为架构的一部分，而不只是运行时压缩既有 checkpoint。一个条件分支在模型下半部将本层 K/V 与底层 K/V 加权混合，**先形成并缓存 combined KV**，再让上半部复用中间层的混合缓存。这不同于每层在 Decode 中反复读取多份历史 KV，也不同于对已物化的 FullKV 事后拟合低秩 basis；共享路径及混合权重已经改变模型训练与缓存的生成顺序，不能无训练替换普通 checkpoint。<!-- source-family:SF-2026-ARXIV-2604-13556 -->

混合让共享状态保留更多层特有信息，却增加底层表示依赖、初始化与梯度尺度校准；作者 1.1B 从零训练的 scale/key-residual 消融显示这些选择会影响质量，并不证明某个 scale 是通用最优。缓存容量减少也不保证 Prefill 更快：混合本身增加计算与访存，作者 H20 的最大吞吐又使用不同 batch，不能当成同并发、同 SLO 的服务等价。可改训练架构且实测质量/成本合适时采用 trained sharing；既有 checkpoint 不可改时，运行时 basis/residual 重构仍是另一条路线，质量或集成风险不可接受则保留 layer-local FullKV。

生产层也可以在读取层之上，但必须先破除同一 token 的读写环。[Layer-Condensed KV Cache](https://arxiv.org/html/2405.10637v1#S2) 让共享层只读前序 token 的顶层 K/V，屏蔽共享注意力的对角，首 token 用零占位，并在栈首尾保留若干普通注意力层。单步 Decode 可直接复用已完成的旧状态。整段 Prompt 和训练仍有跨 token 的因果依赖，精确的并行改写每轮只读上一轮的 K/V，仍有 n 轮依赖。实际用较少前向轮近似整段状态，训练只从末尾几轮传播梯度，截到只剩最终一轮便到不了共享 K/V 的生产路径。要分开验收 Prompt 开销、训练成本和生成驻留及质量。超出已测拓扑或质量不合时，选择兼容的逐层 checkpoint。共享缓存无法重建未产生的逐层 K/V。 <!-- source-family:SF-2024-ARXIV-2405-10637 -->

在固定的共享拓扑中，还要分清全局 KV 的生产层与读取层。共享到更深的 Query，并不会把浅层产生的 KV 更新成深层表示。[MixAttention 的受限对照](https://arxiv.org/html/2409.15012v1#S5)在 24 层 MoE 的 32K 训练与 RULER 设置下，仅复用首层的全局 KV 时表现较弱，推迟单一全局 KV 的生产层或保留第二个更深的生产层均有改善；进一步合并滑窗层的 KV 又会降低长文表现。应同时验收全局缓存生产位置、滑窗共享范围与可分配的缓存页。短题表现需单验，单 H100 上 31K 输入／1K 输出的吞吐只代表所测工作负载，当时的 SGLang 也尚未优化滑窗内存。质量或费用不合时，可用验证过的本地拓扑和兼容 checkpoint；训练期没有产生的逐层 KV 不能由共享缓存恢复。 <!-- source-family:SF-2024-ARXIV-2409-15012 -->

共享历史也不必同时合并 Key 和 Value。[PoD 的受限设计](https://arxiv.org/html/2412.02252v1#S2)在同一组相邻层中让远端 token 复用组底层的 QK 分数，只保存一份远端 Key，各层仍用自己的远端 Value；序列开头和近端窗口则保持各层独立的 Q/K/V。两路各自算出输出，再按各自分数的指数和占总和的比例合并，效果相当于对这组混合分数统一做 softmax，但不是为每层恢复原本的远端分数。组内后续层若合并权重很偏向近端，还可以选择不读取远端 Value；这是额外的近似，和减少 Key 驻留须分开验收。该设计需要校准分组和继续训练，长文定位、各层 Value 的读取费用以及近／远路径的归一仍要实测；远端证据敏感或训练预算不合时，保留逐层 FullKV 或兼容的已验共享架构。<!-- source-family:SF-2024-ARXIV-2412-02252 -->

固定的跨层混合拓扑仍把模型质量绑定在某一组留存层上；若同一模型须适配不同显存预算，可以在训练中让每层 Query 有时读取本层 K/V，有时读取随机一个更早层的 K/V，使它提前见到多种深度共享关系。推理时随机性结束，由 runtime 按预算选定确定的留存层集合；未留存层读取最近的前序留存层 K/V。训练只提高模型对不同集合的耐受性，不能把任意部署集合的质量、当前请求的最优层集合或未经训练 checkpoint 的兼容性变成保证。<!-- source-family:SF-2026-ARXIV-2604-22782 -->

这一分支用额外训练与模型版本绑定，换取可在部署端选择深度容量点；它不同于上段先混合再缓存的固定架构，也不替代下面对既有 KV 做 basis/residual 重构。作者的 1.7B 预训练对照在本层采样概率 `p=0.75` 时 loss 从 2.424 升至 2.461；受测 QA 中全量留存也有小幅退步，低留存时某些 F1 仍低。单卡、batch 1 的 8K 测量可说明一个内存与 Decode 工作点，不证明多租户 Prefill、并发或尾延迟收益；MoE、与时间轴淘汰及量化的组合尚未验证。训练资源不足、固定拓扑已达标或质量回归不通过时，固定共享及 layer-local FullKV 继续成立。

对不改变原语言模型参数的缓存，也可保留一部分实际状态，再学习如何补出其余部分。一个受限分支把若干层分组，首层完整 KV 作为共同输入，后续层保留连续的局部特征；按 token 拼接这两份信息，用本层线性预测器重建缺失 K/V，再交给原 attention 消费。它不同于直接共用前层 KV 或保存低秩 basis：预测器属于 checkpoint、分组和保留坐标绑定的额外 artifact，Key 的 RoPE 阶段与保护窗口也须一致。训练先拟合缺失 KV，再匹配使用原 KV 与重建 KV 的 attention 输出；当前 query 的输出接近仍不认证后续生成无误，K 与 V 的可预测性也应分别验收。<!-- source-family:SF-2026-ARXIV-2603-22910 -->

不必把可预测的部分设为固定的特征坐标。另一条路线让首层不依赖前层，之后用上一层**重建后的** Key 预测本层 Key，先解出本层 Key，再与上一层重建后的 Value 一起预测本层 Value；缓存保存的是各自预测误差的量化值，而不是直接复用前层 KV。[AQUA-KV 首版 §3.2、附录 A](https://arxiv.org/html/2501.19392v1#S3.SS2) 的逐层校准同样使用解码时能得到的重建输入：若用未压缩的前层 KV 拟合，训练时可见、读取时却缺失的状态会改变误差分布。这让校准覆盖跨层重建带来的扰动，但论文收集校准目标时仍不让量化误差进入模型的 attention forward，不能由此保证跨 token 的生成误差受控。压缩表示还引入逐层的解码依赖；预测器与量化配置需随缓存绑定，节省的字节要对照重建计算、临时空间和同负载延迟验收。独立逐层量化在需要无跨层重建依赖、或串联代价超过容量收益时仍成立。<!-- source-family:SF-2025-ARXIV-2501-19392 -->

原参数不变可以保留标准 attention 路径，却不能让已经丢掉的历史自动恢复精确值。压力解除后切回标准算子，仍须分清新状态与旧近似历史；需要 exact 回退时，应保留原 KV 或按原 token 和模型重算，不能用预测残差自签恢复。实际留存的起始状态、近期保护区、预测器驻留与临时重建都占预算，数据生产、校准或两阶段训练也计费。局部长任务仍有退步，固定 batch 的可运行长度和短文本吞吐不替代同并发尾延迟验收；预测分布、布局或质量—总成本不可信时，增加实际保留部分、重校准，或回退 FullKV、低秩与可恢复分层路径。

减少当前 token 的深层高精度计算，也不能留下以后 attention 要读取的空 KV 槽。一个替代分支在 hidden-state 相似门触发后，转入同架构复制并量化的剩余 blocks，仍逐层执行 attention/FFN，并把所得 KV 写到兼容的共享地址；它不是已经结束全部层计算，再免费借用浅层 KV。[River-LLM 的有限对照](https://arxiv.org/html/2604.18396v1)由此补齐状态布局，但后半段计算已经近似，缓存完整与缓存数值等价是两个条件；同 batch 的最小相似度门还会耦合多个请求。较高 KV cosine 或单步 token 一致率不能证明整段生成的分布与质量无损，实测吞吐改善伴随数学/代码切片退步。量化副本、KV 写入、门计算及卸载层被再次需要时的回载/同步都计费，不能把决策逻辑的微秒时间当作全部补槽费用；质量、cache identity 或搬运尾延迟不合格时，回到完整高精度深层计算、已验量化路径与原 FullKV。<!-- source-family:SF-2026-ARXIV-2604-18396 -->

因此，对既有缓存的跨层压缩还可以沿两条可共存的分支演进：

```text
uniform cross-layer sharing
→ shared low-frequency / low-rank depth basis
→ layer-specific residual
→ prompt-local head mode or token-conditional residual rank
→ online reconstruction/error guard
→ exact fallback + compression-aware kernel
```

第一条分支按 head 在 shared、residual 与 exact mode 之间做离散路由，适合表达“这个 head 是否需要保真”；
第二条分支按 token 分配 residual rank，适合表达“同一 head 内哪些位置需要更多层间细节”。二者复用相邻层
相关性原则，却不是同一种 selector。attention-logit 或 attention-output reconstruction error 只是当前 prompt 的
保真 proxy，不是未来 causal utility；probe、router、basis、residual precision 与 policy revision 都必须进入
cache identity。

收益来自更细的 quality-memory operating point，代价是 Prefill probe、混合 layout、residual metadata、在线
误差跟踪和专用 fused kernel。若 kernel 不支持这种不规则状态，理论节省会被 gather、dequantization 与
projection 开销返还；prefix reuse、continuous batching、PD 分离和多租户池还需要单独证明兼容性。FullKV
在 correctness-first、短 Context 或缺少稳定 kernel 时继续成立；统一 sharing 在 workload 稳定且校准充分时也
仍是更简单的基线。事件时论文只提供其离线/单 runtime 合同，未披露的 hardware、precision、batch、concurrency
和 tail SLO 不能从 headline compression 或 tok/s 反推。

固定张量布局下难以低秩化时，还可先重排数值条目，再分解，重建时用逆排列回到原KV坐标；这不同于只交换轴或按token重新排队。[受限tensor分支](https://arxiv.org/html/2606.08565v1#S2.SS5)将一部分复杂性移入排列metadata：全排序的理想编码位数甚至可超过原FP16，共享slice排列可省索引，却不保证相同重建质量；非负分解还须存sign。低rank不等整个artifact更小，均匀iid排序的entrywise结论也不覆盖任意KV或最终attention误差。原短prefill/短decode对照中，各分解都降低吞吐，PPL较好的结构可特别慢；排列搜索、分解、索引驻留、逆变换与临时重构均须结算。原布局、位置与质量/费用无法共同验收时，保普通SVD/固定layout或FullKV，不由排序后的漂亮谱图签发长context能力、净省显存或服务加速。<!-- source-family:SF-2026-ARXIV-2606-08565 -->

低秩化还可以从KV的producer投影开始，而不只编码已经物化的缓存。一个[受限VLM分支](https://arxiv.org/html/2604.02570v1#S3)把K/V投影按head分解并缓存各head的小latent；相比每个head反复读取整份共享latent，这改变了重建granularity与访存，但更细分解也放大近似误差，必须另付加权局部校准。读取时在attention tile内完成重建、让V的上投影晚于加权聚合，可以避免把完整K/V再写回HBM；它们是同一压缩artifact与消费者的联合设计，不是仅少存字节。原layer-wise测量、不同batch/长度的Palu对比与短context反侧不授完整请求加速或质量等价；投影/codec/RoPE、rank、校准与kernel应共同绑定。producer变化、质量或重建成本不可接受时，保留原投影/FullKV与成熟低秩缓存路径，而非把压缩后的KV当作原模型精确状态。<!-- source-family:SF-2026-ARXIV-2604-02570 -->

共享的上游状态还可以先被训练成固定整数格上的wide latent，再由同一份code恢复所有head的K/V，而不只保存较窄的浮点低秩向量。线性encoder把归一后的residual映到多坐标，经有界变换与逐坐标rounding写成固定低bit整数；在同一字节预算下，更多低精度坐标与更少高精度坐标成为另一条质量取舍。格点是隐式Cartesian product，不需要物化或搜索指数大的learned codebook，也不需要每token的scale；encoder/decoder、固定levels和packing规则仍属于同一模型产物，训练穿过rounding的surrogate也不让量化变成无损。<!-- source-family:SF-2026-ARXIV-2611-09598 -->

消费顺序决定这种表示能否真正省流量：V的线性decoder可放在code加权聚合之后，但K若要先经过原key normalization和逐位置RoPE，就不能把所有位置的decoder都吸进同一个query，仍须在Attention tile内逐位置重建。[受限离散latent实现](https://arxiv.org/html/2611.09598v1#S4)避免把完整重建K/V写回HBM，却增加训练、整数解包与key侧算术；极限容量的质量可大幅下降，多数受测配置也未快过已有KIVI kernel。有限8K检索和三个长文任务不认证推理/代码保真，跨序列容量投影更不是百万token准确率；短context、质量或净费用不合时，保原浮点latent、较高精度/宽度或FullKV，并把Prefill、Decode和完整请求分别验收。

Producer投影的rank也可从固定比例改为校准得到：给K的每个head与V的每个block分别学习spectral threshold，以soft surrogate配合distillation/压缩压力训练，再离线hard截断成确定布局。[STAR-KV的受限分支](https://arxiv.org/html/2606.08382v1#S4)同时更新model weights，并非只调几个无损codec参数；K按head、V联合分解与V晚聚合是特定质量/重构成本取舍，不能由局部谱误差宣称全局最优。不同rank又改变latent outlier与量化布局，应把checkpoint、阈值、保护层、rotation/bit/scale和kernel一起发布。校准与额外恢复、重构/量化和布局均付费，长context检索仍可回退；OOM baseline外推和各自peak-batch吞吐不能签同batch服务加速。人口、质量或净费用失配时，保原固定rank/普通分解、较高精度与FullKV，不把名义rank×bit压缩率当完整resident容量。<!-- source-family:SF-2026-ARXIV-2606-08382 -->

跨层冗余还允许另一种更激进、但责任边界更清楚的取舍：不保存某些层的 K/V，而是在需要时从该位置的
residual stream 重新执行对应 projections。它把容量问题从“怎样近似已经 materialize 的 KV”改写为
“哪些 KV 值得持久化，哪些可以由更小的上游状态重建”：

```text
all layers materialize exact KV
→ identify architecture- and layer-specific reconstructable regions
→ retain residual state + reconstruction contract
→ recompute selected K/V on demand
→ fall back to exact KV where reconstruction error or latency is unacceptable
```

这一分支获得的是 memory-compute exchange，而不是免费删除缓存。Cache identity 必须同时绑定 residual
representation、可重建 layer set、projection weights、position semantics 与 reconstruction policy；executor
拥有重算和完成顺序，不能在 K/V 尚未重建时让 attention 消费半成品。它在 memory-bound、算力尚有余量且
架构冗余稳定时可能有价值，却会增加 token-path compute、kernel 编排和 tail-latency 波动。尤其 sliding-window
或 retrieval-sensitive layers 可能并不满足同样的冗余假设，因此按模型与层回归验证是启用条件。算力稀缺、
TPOT 严格或可重建性未经验证时，FullKV 仍是正确基线。事件时证据只支持所测模型中的 layer-specific 结果，
不能外推为 Transformer KV 普遍冗余。<!-- source-family:SF-2026-ARXIV-2603-19664 -->

### 压缩预算从单轴推进到 Token × Feature 二维

只沿 token 轴压缩时，系统决定保留哪些历史位置；只沿 feature 轴量化或低秩化时，每个位置仍存在，但表达精度
下降。二者单独使用都容易把预算锁死在错误维度：不同 layer、head 和 request 可能同时具有“少数位置很重要”与
“保留位置内部仍有低秩冗余”。更一般的策略是在统一质量预算下联合选择 token 数与 feature rank：

```text
logical KV blocks
→ estimate token importance and feature redundancy
→ choose per-region token count × feature rank
→ encode into a packed physical layout
→ fused attention consumes mixed shapes
→ update strategy as context grows
```

这扩大了质量—容量搜索空间，却把逻辑算法变成真正的 runtime contract：cache manager 必须拥有 strategy revision、
packed offsets 与 encoding frontier，kernel 必须直接消费不规则布局，background encoder 与 Decode 要有双缓冲和
完成语义。否则“压缩后字节更少”可能被重排、拷贝、padding、fragmentation 或通用 CUDA path 的额外开销抵消。
MosaicKV 的实验只支持其模型、Decode workload 和实现路径中的可行性；其压缩 Prefill 与更成熟 kernel path 仍未
闭合。规则窗口、单轴量化或 FullKV 在 shape 稳定、kernel 生态成熟和低风险场景中继续成立。

压缩也可以把误差来源与物理编码分开：先量化KV，再对量化后的整数作lossless codec/bit packing；此时唯一有损环节是量化，后续codec无损只意味着恢复同一量化值，不意味着恢复原始KV或所有任务无损。新token先进入buffer，完成block编码后再推进frontier，读取时必须同时消费压缩块与尚未编码的tail。若K/V配对重排，还要保持对应位置及mask语义；不能将已消费位置条件下的物理排列，推广成任意causal token重排。<!-- source-family:SF-2026-ARXIV-2512-24449 -->

K与V的消费方向不同，也限制layout与解码复用：K用于query与每个位置的点积，V按位置权重聚合feature；融合解码时可让K在warp局部收缩，而V采用partial累加与atomic汇合，但不同累加顺序和格式仍有数值边界。metadata、padding、编码buffer、解码及量化校准都占成本。回放collected KV的MatVec微基准未包括完整Prefill、softmax与Serving请求，多个独立实例也不证明TP或跨节点扩展；codec压缩负收益、更新无法摊销或质量不通过时，保留原量化layout与FullKV，不从单kernel倍数授并发SLO。

压缩也可以直接保留原BF16值，而不先作有损量化：[GAAC的受限分支](https://arxiv.org/html/2610.38210v1#S3)原样保存sign/mantissa，以group base与3/4-bit exponent差值编码，无法适配时保raw8-bit exponent；校准失配首先损失压缩效率，不应改变恢复值。Filled block完成后只finalize一次，预留slot溢出回raw，未满tail仍与compressed blocks共同参加softmax；block状态、base、格式/slot映射与真实读取kernel须共同绑定。Codec逐值精确不证明任意fused kernel的logits或生成逐bit相同，不同浮点累加路径仍要另验。短context或少量FA层时收益小，Prefill需暂时展开；同batch的decode比较与同memory预算扩大并发是两份合同，不能混成无条件吞吐优势。校准、codec/metadata、固定slot、raw tail、prefill temporary及完整生成回归均付费，DGX Spark/M4有限实测不授所有batch、能耗或真实SLO；格式、预算或消费者不合时保raw BF16/原kernel，而非由lossless名称批准全部执行无损。<!-- source-family:SF-2026-ARXIV-2610-38210 -->

非线性encoder还可把每个历史K/V的feature压入较小latent常驻HBM，但保持原Attention接口的代价是：**每个Decode步先把全部历史解码回原维度**，再执行原读出。[KV-CAR的受限分支](https://arxiv.org/html/2512.06727v1#S4)属于压驻留、重建后消费，不是让Attention直接读latent，也不同于只在生成前恢复一次；encoder/decoder、离线选层与跨层映射及微调checkpoint共同定义缓存身份。GPT-2/TinyLlama和A40上的容量/OOM结果不证明完整Decode更快，质量与最合适层仍随任务变化，也不会扩大原位置窗口。AE与任务微调、每步全历史重建、临时展开峰值及完整KV回归均计费；恢复成本、层映射或质量不合时，保较温和量化、已验直接压缩消费者与FullKV，不由少量latent字节批准低延迟或Serving SLO。
<!-- source-family:SF-2025-ARXIV-2512-06727 -->

另一条分支只压存储态prompt，而在生成前一次恢复完整KV：可将所有attention层同位置的pre-RoPE K与V联合变换、量化，再以冻结LM在原cache和恢复cache上的输出KL加预计码长训练codec；recurrent snapshot另保原样。已知prompt token与先解邻居可预测熵模型，以even/odd checkerboard两pass避免逐token串行。这个decoder恢复到原高精度消费者，不要求attention直接读压缩布局，但也没有减少生成期间完整KV的HBM驻留或每outputtoken计算。<!-- source-family:SF-2026-ARXIV-2610-36950 -->

[DCKV的受限接口](https://arxiv.org/html/2610.36950v1#S3)还要求编码与解码预测选中同一熵表，跨设备数值不一致可能破坏码流；原测仅同process，不授迁移互通。Payload口径不含原样首4/末128位置、recurrent state、token IDs与共享codec weights，恢复又需峰值空间，不能用单compressed-token倍率承诺整请求同倍收益。KVTC对照为作者改公开POC，等score rate为有限点插值，任务退步与单次shared-node TTFT不稳均须保留。校准、codec训练、双continuation、编码恢复和全部驻留/请求回归都计费；码流一致性、质量或净费失配时，保普通存储格式/量化、原高精度KV与明确codec版本，不从少字节批准在线容量或SLO。

另一条分支改变压缩 key 的消费者，而非把每个 key 解码回高精度：将 head feature 划成子空间，用校准得到的码本把每个 key 保存为 centroid 索引；每次 query 先计算各子空间与全部 centroid 的内积表，再按历史 key 的索引查表求和，随后仍做 softmax 和高精度 V 聚合。它避免逐 key 显式重建向量，却只精确消费量化后的 key，不等于恢复原 key。索引、码本、校准版本与 query-table 布局都应绑定缓存身份；权重分布还依赖 score 间距，保住排序并不保证保住 softmax 或最终输出。<!-- source-family:SF-2026-ARXIV-2601-10155 -->

直接查表用 table 构造、码本驻留、key 编码与专用读取路径换取压缩状态，FP16 V 仍占预算，key 压缩倍数不是总 KV 压缩倍数。[LOOKAT 的局部原文](https://arxiv.org/html/2601.10155v1)只测 GPT-2 第一层和三种文本样本的近似输出/attention proxy，长序列退化，同存储预算下 scalar quantization 的输出方向保真度还更高；没有真实 edge kernel、完整生成或并发 SLO。其 rank bound 与“整数反量化必无加速”均未建立，不能由理论操作计数授发布收益。校准漂移、查表成本难摊销或质量回归不过时，保留原量化读取与 FullKV，并由完整生成验证实际取舍。

K的直接查表还可与V的局部反量化组成不同读取路径：离线校准通道scale，在线对K平滑并旋转，再将互补变换交给query；历史保存K/V的码本索引，每步先建query–K码本内积表，按K索引累加score，V则在tile内解码并同online softmax融合。[VecInfer的受限分支](https://arxiv.org/html/2510.06175v1#S3)不要求先把全K写回高精度，却只在非零scale、正交变换及相同位置/层头顺序下保量化前内积，量化后不保原attention或任务无损。Hadamard也不凭符号假设保证任意KV高斯化，校准、维度/RoPE与尾块资格未闭时不补完整kernel。码本/索引、近期高精度区、scale、LUT/workspace及全部编码/变换/融合与回归都占费，名义bits不是完整驻留；局部decode倍率不含prefill或服务SLO，复杂推理亦有大幅反退。质量、校准或净预算不合时，保更高bit/原布局、FullKV与可信kernel，不由浮点等价或更少字节批准无损、普遍净速或生产集成完成。

<!-- source-family:SF-2025-ARXIV-2510-06175 -->

如果希望历史 key 在 RoPE 之前就量化，查表还要解决一个区别：同一个码字出现在不同历史位置，解码后的 key 参与的是不同旋转，不能直接复用不带位置的分数。[CommVQ 的受限构造](https://arxiv.org/html/2506.18879v1#S4.SS2)沿 RoPE 的二维坐标对学习与相应旋转可交换的码本矩阵。于是同一个 query 对码本的乘积可以在扫描历史前算一次；每个位置仍按自己的码和旋转贡献打分。等价的是**同一量化 key**两种计算顺序，不是用码字补回原始 key，也不等于向量量化的任意码本都适用。

这条路径用码本限制和额外编码换取不逐个物化历史 key。代价仍包括码本训练、编码、逐位置读码和旋转、缓存布局与专用 kernel；更小的码流不直接给出峰值显存和请求时延。只有在相同模型、位置版本与负载下验证质量、编码及完整读出代价后才有资格替换现有路径；若校准漂移或净成本不合，原来的 post-RoPE 量化、常规反量化或 FullKV 仍成立。<!-- source-family:SF-2025-ARXIV-2506-18879 -->

不重建全向量也可以不依赖码本，而在校准的旋转空间直接消费稀疏值：按 layer/KV-head-group 对 joint Q/K 与 V/output 权重分别拟合正交基，最近一段保持 dense，退出窗口的每个 K/V 向量只保存幅值最大的坐标和值，再由稀疏 Attention 与 dense tail 共同读出。[受限旋转—剪枝分支](https://arxiv.org/html/2511.18936v1#S4)中，V/output 补偿可折入权重，但 Q/K 的基来自 post-RoPE 激活，位置旋转后仍须在线投影；不能把离线校准说成所有变换无运行时成本。完整正交变换的代数保持不等剪枝后的 Attention 精确，可选 FP8 又有额外量化误差。<!-- source-family:SF-2025-ARXIV-2511-18936 -->

这种格式须共同绑定基矩阵、GQA head 分组、坐标索引、窗口边界与稀疏 consumer，保存的非零比例不等整请求显存比例。理想乘加计数的长序列交叉点没有包含 top-k、构造、metadata、kernel 与完整请求费用，不能充当实测加速阈值；受测模型在一半坐标保留时仍有明显数学任务退步，取消近期 dense buffer 还会严重损害质量。校准/旋转、选坐标、buffer/稀疏驻留与完整生成回归都计费；分布漂移、稀疏消费不成熟或净质量/费用不合时，应增大保留量/近期窗口，回到较温和压缩与 FullKV，而不是从不解压名称批准无损或 Serving SLO。<!-- source-family:SF-2025-ARXIV-2511-18936 -->

KV压缩也可以只缩小历史K的通道，而不删同一token或同比缩小V：离线先估layer/head通道重要性，再学习满足硬件粒度的静态mask；decode的query在相同坐标取子集，与较窄K形成历史logits，V仍沿原token轴聚合。Sink/近期区可保持完整K，退出窗口后再批量转入窄格式；mask、RoPE/head坐标、边界与真实kernel因而要共同发布。[LeanK的有限对照](https://arxiv.org/html/2508.02215v1)支持这条存储/点积维度选择，不使70%K稀疏等于70%总KV或模型净省。K通道全零也不自动删除那些token的softmax分母质量或V贡献，相关近似须另验；原零K快捷分支不采用为精确等价。两stage训练、保护区/对齐、批量搬运、完整V/归一与生成回归都计费，质量/稀有检索/布局或净费用失配时，保更多K通道、更宽dense区与FullKV，不由静态mask或较少乘加批准无损、任意head可删和Serving SLO。

<!-- source-family:SF-2025-ARXIV-2508-02215 -->

<a id="think-request-local-key-mask"></a>

一份离线静态 mask 便于统一布局，但它不知道当前 prompt 的 Query 会在哪些通道取信息。另一个选择是用本请求 Prefill 末段已知的 Q 和相应 K，在每个 head 内选一份共享 mask，只缩窄旧 K，保留近期和新生成的 K 以及全部 V。[ThinK v1 §3.2–3.3](https://arxiv.org/html/2407.21018v1#S3.SS2)以单通道对 QK 点积项的贡献大小排序，是未来相关性的代理，不读取未来 Query。旧区可以先零填回原宽再交给原算子，也可以让 Q 按同一 mask 取子集做窄点积；后者要在原缩放口径下与全宽新区合并 logits，再统一 softmax 和聚合 V。两条路径在相同缩放与掩码下只对**已裁剪的 K** 代数等价，都没有恢复原状态。Mask 计算、布局、保留区和临时展开都计费，论文的 LongBench 与 Needle 对照在部分模型、小历史预算或更高剪率下会退步；少存 K 不是实测 Decode 或 SLO 净收益。Query 漂移或消费不划算时，静态 mask、扩大保留区与 FullKV 仍是对照。

<!-- source-family:SF-2024-ARXIV-2407-21018 -->

<a id="spark-key-channel-reconstruction"></a>

保留同一批历史 token 而裁 K 通道后，还可以不裁当前 Q，而在读取前用侧统计近似填回缺项。[SparK 的受限分支](https://arxiv.org/html/2508.15212v1#S4.SS3) 用 prefill 末段的 query 代理为每个历史条目选择能直接保存的坐标，再以被删分数的统计和位置 mask 构造近似 K。补回的是代理分数对应的输入，不是原 K；观测窗漂移或代理 query 坐标近零时，补值对后续实际 query 未必适用。相同 token 预算与通道裁剪比例的对照只说明近似填充在该条件下可避免更大的质量退化，未裁通道的基线仍可更准。Mask、侧统计、附加重建和临时展开都计费，且 TTFT 可能上升；短请求仍应与直接窄点积或 FullKV 比较，不能由少存通道推出显存节省比例或全请求提速。<!-- source-family:SF-2025-ARXIV-2508-15212 -->

码本也可同时表示 K 与 V，而不只让 query 直接查 key 的内积表。一条[受限残差量化分支](https://arxiv.org/html/2603.16435v1)用多个码本逐次编码向量的剩余误差，历史保存索引，Attention 在当前 tile 内查表求和重建 K/V；初始与近期区域保留高精度，Prefill 仍读原完整 KV，Decode 则让退出近期窗口的一段批量编码，以摊薄最近码点搜索和串行 residual stages。冻结 LM 不等无训练，码本拟合、驻留、索引 packing、高精度 tail 与临时重建都占预算；理想索引位数不代表整 GPU 节省，容量可容纳的生成长度也不认证远程引用质量。它与前述直接 query 查表是不同消费者，K/V 误差和码本版本须连同模型、RoPE、编码 frontier 与真实 kernel 验收；受测长 context 和任务仍有反退，省字节未证明完整 Decode 更快。校准漂移、编码难摊销或质量不通过时，保留较温和量化、原窗口和 FullKV，不把重建保真代理当成无损服务保证。<!-- source-family:SF-2026-ARXIV-2603-16435 -->

码本也可以在线更新，但旧索引仍活着时，改写atom就会悄悄改变历史KV的含义。[FAD-KV的受限分支](https://arxiv.org/html/2610.37921v1#S3)先一次筛选候选，再以近似匹配或ridge细化系数；匹配不足时仍回完整OMP，而非宣称一次screen总能替代搜索。纳入当前向量后，只能替换没有任何live code引用的atom，并重新编码当前向量；若没有inactive atom，就跳过替换，不能把“最少使用”当成零引用。Dictionary版本、atom身份、引用计数与sparse indices/coefficients必须保持一致；固定dictionary大小也不让历史code随序列增长的总cache变成常数。重建误差与单步attention代理不认证完整生成，部分任务输static/append分支、单序列FullKV也可更快；更大batch下的aggregate吞吐不是同concurrency/SLO的公平优势。筛选、OMP回退、重编码、引用维护及全部dictionary/code驻留均付费；质量或净预算失配时保留静态码本、append分支与FullKV，不由可回收atom授质量无损或并发收益。<!-- source-family:SF-2026-ARXIV-2610-37921 -->

二维压缩还可以落成 mixed dense/structured-sparse 的 block 状态，而不只改变 rank：敏感 sink/local 区域留在 dense pool，其余块存入 nonzero 与 metadata pools，以 signed block map 找到相应格式。执行侧让 K 与转置后的 V 作为稀疏乘法的第一 operand，同时保留 online-softmax 聚合；Prefill 后又可按 Decode 的带宽压力进一步压缩，因而阶段转换、格式与 metadata 必须作为一次缓存状态更新共同完成，不能只独立宣布减少了非零元素。具体稀疏 operand 的 kernel 实现归第49章，缓存布局与阶段身份由本章持有。<!-- source-family:SF-2026-ARXIV-2604-16864 -->

重压缩增加 encoding、重排与 metadata 成本，K/V 和不同 backbone 的敏感性也不相同，激进 Decode 配置可能以质量换速度。原文 L40S 与有限 LongBench/微基准支持这条布局路径；对另一 sparse attention 的算子倍数不是完整生成加速，更未闭合并发 SLO。阶段转换难以摊销、稀疏消费不成熟或高风险证据需要完整状态时，dense pool、较温和压缩和 FullKV 仍须可用，不能因为 Prefill 配置已通过就继承 Decode 质量。<!-- source-family:SF-2026-ARXIV-2604-16864 -->

### Variable-rate Compression 把 Rank Allocation 变成 Request State

统一低秩压缩为所有 layer/token 使用同一 rank，layout 简单、kernel 容易稳定，在 response spectrum 接近时仍是合理基线；不同 request 与 layer 的 residual energy 差异较大时，同一 rank 会把预算浪费在容易压缩的区域，并让难压缩区域先失真。

一个 training-free 分支先离线建立 model-side PCA basis，再在每个 request prefill 中估计各层 reconstruction curve，用 water-filling 在总 KV budget 下分配 variable rank。它不删除 token，而是改变每个 region 保留的 feature subspace；basis revision、request statistic、rank map、packed offsets、codec precision 与 reuse scope 都必须进入 cache identity。Prefix reuse 只有在 basis、model、RoPE 与 rank policy 兼容时才能共享，Decode kernel 若不能直接消费 variable layout，projection/gather 成本会返还 memory 节省。

该路线获得更细的 quality-memory operating point，却增加 prefill estimation、metadata、codec latency 与不规则 kernel。FullKV 在 correctness-first 场景成立，uniform rank 在 spectrum 稳定时更简单，token eviction 在稀疏 retrieval workload 中仍可能更合适。作者的 LongBench、单 A100、greedy、单请求合同没有验证 continuous batching、多租户或 tail SLO，因此保持 Experimental。

共享校准坐标也可以配合每次读取的不同维度集合，而不预先永久删掉一段缓存：[受限的query幅值分支](https://arxiv.org/html/2509.11155v1#S4)先为每层或GQA组校准同一正交基，将新Query和Key变换后，按当前Query的绝对幅值选择维度，只在这些维度上近似历史Key的点积。全维共同旋转保点积，截断则是另一项有损操作；保住Query范数不保证保住与任意Key的分数、softmax权重或最终答案。标准分支仍保存完整变换后Key并读取原Value，因而少算维度不等于减少KV容量；若让近似分数继续驱动token淘汰，误选还会影响后续可读历史。Basis、校准人口、位置变换顺序、GQA共享关系、维度索引与归一规则须绑定同一缓存身份。离线SVD、逐步投影、选择/gather及全Value聚合都计费，操作量交叉点不是实机时延保证；质量、校准支持或净预算失配时，保留完整维度、原淘汰与FullKV，不将有限任务均值近似解释为无损或通用提速。
<!-- source-family:SF-2025-ARXIV-2509-11155 -->

#### 从可变 Rank 到直接拟合合成缓存

另一条更激进的分支不再要求压缩结果由原始 token 的 K/V 条目组成，而把“小缓存”直接当作可优化的连续状态：用保留区 query 与合成 future queries 约束 Attention 输出，将长缓存蒸馏成少量 synthetic K/V。这样把组合式 token selection 改成连续优化，能够表达原缓存条目的混合；代价是 token provenance 和可解释 eviction 不再成立，cache identity 必须额外绑定 distillation objective、query distribution、optimizer、synthetic-query generator 与 source-cache revision。

蒸馏缓存只在训练 query 覆盖真实后续读取时近似有效。分布漂移、长 horizon、RoPE/adapter 变化或离线优化未收敛都可能产生不可恢复的 Attention 偏差，且每 request/layer 的优化成本可能超过节省的 Decode 工作。因此它应作为离线或 amortized 的 lossy artifact 接受 full-KV regression 与 fallback，而不是替代所有选择、量化和低秩路径；动态、未知 workload 或 correctness-first 场景仍应保留原始 KV。`arXiv:2603.27819v1` 的证据只覆盖 §3.2、§5.1 与 §6 的蒸馏目标、作者实验和限制，不证明任意未来 query、engine 或 SLO 下的等价性。<!-- source-family:SF-2026-ARXIV-2603-27819 -->

若逐request优化合成KV难以摊销，还可为每个base checkpoint专训逐层forward compactor，把原缓存映射到较少的合成条目。输入Key先撤销RoPE，合成后再按compact positions旋转，而后续token仍沿原prefix offset续接；这不是把压缩后的物理长度当原位置，也不是同一compactor跨checkpoint免费通用。[Still的受限分支](https://arxiv.org/html/2606.07878v1#S2)在报告结果中不用额外bias，single-pass仍先完整Prefill；迭代chunk加lookahead只维持固定压缩比，缓存仍随历史增长，并非O(1)状态。训练horizon不足时，重复压缩甚至可低于no-context基线，生成任务也需相应训练分布。专训参数/数据与GPU、逐层转换、buffer和原Prefill都计费；horizon、任务或质量失配时，保更大缓存、原选择/离线拟合与FullKV，不把一次可用的合成状态当无损或无限递归记忆。<!-- source-family:SF-2026-ARXIV-2606-07878 -->

拟合一块压缩缓存时，还应分开块内输出与它在后续拼接中的权重：多个块的 Attention 输出按各块未归一化 mass 混合，只有块内输出接近，仍可能把压缩块对新 token 的贡献压低。一条分支固定选出的 keys，用每条目的 scalar bias 拟合 reference queries 下的 mass，再以最小二乘拟合 values；bias 的非负权重问题仍需 NNLS，key 选择也可能有 OMP 搜索，不是整套闭式、免费或所有设置秒级。物理条目减少后仍保留原 logical length，让新 token 使用原位置/RoPE；按层生成 queries 可减轻前层压缩引起的读取漂移，却不保证任意未来 query 精确等价。[受限比较](https://arxiv.org/html/2602.16284v1)在极端压缩下仍有其它拟合路线更优，reference query 生成、拟合、不规则 head 布局与生命周期都需计价。支持失配、质量回归或无法摊销时，恢复 FullKV、原 token 选择或 exact 主路径加 residual，而不是只凭局部 output loss 接受可拼接 artifact。<!-- source-family:SF-2026-ARXIV-2602-16284 -->

拟合了静态 logit bias 的缓存，还面临消费者接口：标准 Attention kernel 和 paged KV block 通常只接收 K/V，没有每条目的 bias 输入。若每个保留 key 的偏置为 `beta_j`，可沿每个 head 的一个共享方向移动为 `k'_j=k_j+sqrt(d) beta_j u`，使原偏置变成 `beta_j(q·u)`。用上下文 query 的均值与协方差拟合 `u`、令平均投影为1，就能保持 head dimension 与 query 路径不变；这是一条有条件的近似编译，不是对任意未来 query 的精确仿射等价。固定 values 且偏置在[-3,3]时，输出差异受 `1.5 D_V |q·u-1|` 限定，`D_V` 是可读 values 的最大间距；之后重拟合 values 不能直接继承这条固定-value界。<!-- source-family:SF-2026-ARXIV-2610-36520 -->

[静态偏置折叠的受限对照](https://arxiv.org/html/2610.36520v1#S3)支持等 head 预算下以普通 K/V 接口注入未改源码的 vLLM，但 published per-head 预算仍有 ragged-head 内存管理问题，论文未实际服务这份布局；在该预算下，折叠也没有建立相对直接删除 bias 的 KL 优势。远 query 的投影漂移、激进压缩和 value refit 都可能放大误差，Llama 的 LongHealth 5%设置还出现明确退步。协方差估计、线性求解、重拟合与原 Prefill 都计费，随机权重的容量/速度试验不支持答案质量，最大可装 batch 的吞吐变化也不是等并发 SLO 收益。接口、query支持或质量失配时，保留 bias-aware kernel、较大缓存或 FullKV，不把可运行的普通缓存当无损压缩。

另一条分支仍固定原Keys并拟合mass/values，但把‘其他条目能否补偿’前移到保留集合选择：删除一项会重归一全部attention，逐项独立打分未考虑剩余载体如何重拟合。[受限补偿分支](https://arxiv.org/html/2610.25933v1#S3)把输出分子与partitionmass拆成同一设计矩阵上的ridge二次surrogate，每轮按重拟合后最小增量删项并更新剩余系数；这只是当前surrogate/候选支撑内的条件选择，按单项分数成块删除也不是最优联合删除。中间放松系数可不对应正的attention权重，正式路径先重拟合有界正multiplier再拟合values，而不直接发布未约束临时解；温和压缩还可回普通LOO。校准query上的mass与输出接近不认证未来读取或答案，原fullcontext仍可明显更准；五次seed也只反映固定题目下的生成噪声。query生成、Gram/inverse、全部删除与refit、偏置layout和原Prefill/Decode均计费，论文pipeline时间未含完整请求；人口漂移、净摊销或质量失配时，保留原选择/重拟合、较大支撑与FullKV，不把局部闭式补偿当无损或全局最优缓存。<!-- source-family:SF-2026-ARXIV-2610-25933 -->

固定 Keys 的输出拟合仍须先决定哪些状态可作载体；Token 删除后，若连续保留 spans 只匹配邻近边界，少数 retained tokens 可能承担大量合并。一个[受限重构分支](https://arxiv.org/html/2605.31105v1)改用保留集合共同拟合 prompt 尾部 query window 的 attention 输出，并以 ridge 约束偏离原 K/V 的幅度；固定 K 时 V 子问题可解析求解，K 则只作 softmax 的局部线性更新，不能称联合全局最优。Sink、窗口与高 attention 项仍保护，增加更新轮数或 query window 可反退；窗口均值相似也不证明未来 query 相同。它保留原 cache 格式，却新增重构求解与 Prefill 费用，局部代理下降不签发完整生成质量；应冻结保留策略、query 可见性、模型/位置和保护集合，分别验收质量与全费，漂移或重构不合算时回原淘汰、exact/residual 或 FullKV，而不是把更均匀载体当无损恢复。<!-- source-family:SF-2026-ARXIV-2605-31105 -->

### 从“保留或删除”到 Exact Main 与 Approximate Residual

合成拟合让部分状态成为非原始条目，另一种取舍是保护 exact 主路径，只近似补偿离开它的历史。固定大小 fast-weight summary、带 count 的聚类代表和正特征分子/分母摘要是不同 residual 格式；共同问题是怎样避免重复计量，并让精确部分与近似部分在同一归一化语义里读取。

#### Sliding Window 也可以留下 Fast-weight L2

Sliding window 直接丢弃旧 KV，layout 规则、kernel 成熟，在局部依赖主导时仍合理；若远距信息仍有弱但累积的作用，可把 recent exact KV 保留为 L1，并按写入顺序把已驱逐 K/V 的 outer product 汇总成固定大小 fast-weight L2。Cache identity 必须包含 window frontier、写入顺序、decay/gate、数值 scan 与 summary revision；attention path 只在数值 guard 通过时消费 L2。

它把不可逆 eviction 变成固定容量近似，却引入顺序敏感、累积误差、归一化漂移和额外 kernel；scan 失稳或任务需要精确引用时，应关闭 L2、扩大 exact window 或回退 FullKV/recoverable tier。`arXiv:2605.22884v1` 的 KV/system Method 与 §4 只支持作者模型和实验；§5–§6 不证明该 summary 等价于完整 attention、兼容所有 batching/runtime 或满足生产 tail SLO。

<!-- source-family:SF-2026-ARXIV-2605-22884 -->

#### 用 Exact Entries 与残余 Mass 共同归一化

Hard eviction 的判断是二元的：被选中的 token 保留 exact K/V，其余 token 连同 attention numerator 与
denominator 中的质量一起消失。直接 merge 能保存一部分总体质量，却会把近似值写回本应精确的主缓存。
在固定 slot budget 下，另一条分支是把两类状态分开：main cache 保存 exact entries，residual cache 只为
omitted entries 保存少量聚类代表、聚合 Value 与 population count。

```text
fixed budget b = m + r
→ m exact main entries
+ r approximate residual entries with population count
→ joint softmax with log-count correction
→ query-dependent gate suppresses residual when main attention is sharp
```

为什么要把数量写进分数？暂不启用门控，假设一个主条目的 logit 为 0、值为 0，另三个被合并的条目 logit 也都为 0、值都是 1。原输出是 `3/4`；把后三个换成一个均值代表，直接算只有 `1/2`。给代表加上 `log 3`，它在分母和分子里的权重同时从 1 回到 3。只有簇内分数相同等特殊条件才这样精确；分数一旦分散，按数量补偿不能还原每一项与其值的配对。

这不是用 approximate cache 替代 FullKV，而是在 hard eviction 与不可控 merge 之间增加一个可退化的分支。
Cache manager 必须拥有 main/residual layout、cluster/gate revision 与 refresh policy；attention kernel 必须在
同一归一化语义中消费两条路径。若 residual 在 Prefill 后固定，长 Decode 中的 query distribution drift 会使
它逐渐陈旧；聚类、metadata、joint-softmax 和不规则 layout 也可能吞掉节省的 memory benefit。Sharp retrieval、
短输出、batching/kernel 不支持双路径或 tail SLO 极严时，hard eviction、FullKV 或 recoverable tiering 仍更合理。

ResKV 在其披露的两种 7B/8B backbone、4K/32K 任务与单 A100 40GB 条件下支持这一机制的可行性；它没有证明
continuous batching、多租户或 production SLO 下存在净收益。因此正文保留 state split、ownership 与 failure
boundary，不外推作者 quality/throughput 数字。

Residual不一定只能保存聚类代表。另一条分支保持原始KV格式，在prefill为非anchor中段构建固定大小正特征summary，分别累计近似attention的分子和分母；decode精读Top-K后，先从summary减去这些已读取位置的贡献，再将exact anchors/Top-K与**未精读残余**合并、只归一化一次。减除避免重复计量，联合归一化避免把两个各自归一的输出任意相加。层/head、特征映射revision、训练长度、anchor分区和数值稳定状态都成为summary身份；一次构建和读取成本必须由后续decode摊销。

这种固定残余可减少每步完整KV读取，却新增特征训练、summary元数据、误差与query漂移。[Top-K Completion](https://arxiv.org/html/2604.05438v1)冻结backbone、按4K/8K/16K长度训练映射；其穷举Top-K用于隔离聚合误差，不是已经验收的低开销ANN selector，Qwen切片还有退化。因此应分别测selector、summary读取和质量净收益；短输出、精确引用、数值失稳或无法摊销时继续用FullKV、hard eviction或可恢复tier。<!-- source-family:SF-2026-ARXIV-2604-05438 -->

若不想让残余停留在 Prefill 时刻，可以让模型在训练时就学习与 Decode 共用的状态写入规则。[Native Compressed Attention](https://arxiv.org/html/2612.00550v1#S3.SS2)在一个历史 chunk 即将滑出近窗时按头固定 anchor：用该层输入打分，不等未来 query；再把连续小块的非 anchor、非 sink 位置池化成近似 K/V。摘要与 sink、已滑出的 anchor、仍原样可读的近窗共用 softmax；摘要 logit 加上所代表位置数的对数及偏置，但单个池化键不等于各原键的指数和。为避免重复读取同一位置，摘要要到其小块完全滑出近窗才可读；跨界小块已滑出的非 anchor 会短暂不可读，而不是在两个分支同时计数。

这把缓存策略从运行时临时选取，改成 checkpoint 与运行时共同承诺的状态协议：头级预算、chunk/小块边界、位置编码及摘要可见时点都需一致。收益是历史逐块写入，不必每步重扫旧缓存；代价包括适配训练、压缩时钟、不可恢复的细节和读算子的支持。论文分开测了任务质量与单层 attention，并从静态批处理估算请求吞吐；不能因此批准任意长度、连续批处理或请求尾延迟。精确引用、质量回归、短输出无法摊销，或部署不能遵守相同状态协议时，保留原生 FullKV 或将历史保存在可恢复层。<!-- source-family:SF-2026-ARXIV-2612-00550 -->

保留 exact 主路径并补偿未读 tail 后，selector 的目标也可能改变：高 attention mass 不一定表示该块最值得精读，还要看下游 summary 能否近似它。对 mean tail 的特定分布，在最大块大小固定、各块内 logit 方差趋零时，二阶 KL 残余由块质量与方差共同决定；因此可优先读取补偿误差大的块，而不是只按质量排序。compact key mean/分组 variance 可以估计这一残余，但忽略跨坐标 covariance，不是任意 summary、大方差或输出误差下的全局最优规则。selector、tail 表示和统计版本必须共同冻结；tail 换了，旧排序依据也须重新校准。

[CompKV 的受限实现](https://arxiv.org/html/2609.26300v1)仍在 CPU 保存 full BF16 KV，sink/recent 也占用同一 exact budget；精读与补偿两条 stream 最后须等待 event 汇合并共同归一，不能把 overlap 当无依赖免费计算。统计、metadata、选择和 CPU/GPU 搬运均有成本，部分任务质量仍低于 full cache。其计时从 QKV 已就绪开始，包含单层 attention 的状态更新、选择、传输和合并，却排除 prefill、projection 与 MLP，不能改称全模型延迟或请求 tail SLO。方差估计失配、远距精确引用、transfer 无法摊销或质量不通过时，提高 exact 读取预算、恢复 FullKV；低变异或未采用配套 tail 时，原 attention-mass selector 仍是更简单的分支。<!-- source-family:SF-2026-ARXIV-2609-26300 -->

固定容量还可用有损的历史合成替代逐token保留：近窗维持原生KV，淘汰项写入远场prototype及量化残差统计，读取时再合成带mass权重的少量pseudo-KV。[ProtoKV的受限分支](https://arxiv.org/html/2606.26762v1)改变了consumer所见历史，不像exact anchor加residual仍可寻址每个原token；相似重复事件、次序和计数可能消失。独立K/V残差边缘合成会丢association，EMA中心移动后的旧histogram如何重定基未证；打印anchor时钟与算法absorption时钟不合，每个伪token加入整份log mass也非精确来源数恢复，不能照录完整recipe。应分开原生历史、摘要状态/代码本与合成读取版本，按真实驻留bytes和维护/查询全费验收；回溯不变答案交集和timestamp shift只测该人口，不认证任意延迟证据。写入、聚类/更新、histogram和beam合成及查询回归均付费，token预算不替物理容量/异步竞争SLO；证据、顺序或质量不合时保较大exact窗、完整offload/原历史与重新观察，不由固定token数批准无限记忆或安全。<!-- source-family:SF-2026-ARXIV-2606-26762 -->

### Anchor 与 Residual 形成另一条全历史精度分层路径

在“永久删除部分 token”和“所有 token 统一低精度”之间，可以保留少量 exact anchor，把其他 token 表示为 anchor 加量化 residual，再按 attention-output 敏感度给关键 residual 分配更多字节。这样所有历史仍可寻址，重要差异保留更高精度；代价是 anchor 选择、查找/解码、误差传播和按 workload 校准。相似结构弱、分布漂移或 latency budget 无法容纳解码时，应提高 residual 精度或回退 FullKV。`arXiv:2608.02901v1` 的 20× 与 99% 只属于作者模型、任务和实现，不能外推为任意长上下文等价性。<!-- source-family:SF-2026-ARXIV-2608-02901 -->

共享权重的循环层仍产生各轮不同 KV，近似表示还可以沿 loop 轴分解：保存每组最后一轮的量化重建 anchor，以按 token/head 的缩放与旋转 residual 重建其他轮，避免链式读取全部前轮。这里的关键不是相似度本身，而是 anchor 何时可用；当前 token 尚未完成最后一轮时，各轮 KV 继续以原精度计算并暂存，结束后才量化、形成 residual 并入库，past/current 的 attention 另按 softmax 统计合并。[ResidualQuant 的受限对照](https://arxiv.org/html/2610.10381v1)支持这一缓存分工，不把跨轮相似当 KV 相同，也不将小重构误差认证为全部任务无损。Anchor 精度、loop分组、缩放、rotation与packed metadata共同绑定；质量仍有局部反退，理论存储倍率和排除 Prefill 的 decode throughput不代全请求收益。校准、原精度暂存、packing、重构与全部实际驻留均计费；anchor、数值或质量条件失配时保留各轮 FullKV、独立量化或更高精度，不提前读取未产生状态，也不从权重共享推缓存共享正确。<!-- source-family:SF-2026-ARXIV-2610-10381 -->

给loop轴分配精度时，还须分开“单位误差有多敏感”与“当前codec实际产生多少、什么方向的误差”。局部Fisher或二阶近似描述前者，实际输出偏移还要结合K/V误差幅度、方向和跨位置耦合；V对单位扰动更敏感，不阻止INT4实际K误差主导总KL。[Looped KV的受限诊断](https://arxiv.org/html/2610.41825v1#S3)因此要求联合检查敏感度、真实误差与下游reader，不能按一份敏感度表直接决定全模型bit预算；aggregate与median还可能因少数outlier反转。<!-- source-family:SF-2026-ARXIV-2610-41825 -->

校准分配须跨checkpoint与完整读取路径重验：新Ouro上原Fisher分配反而差于统一INT4，局部packed kernel通过也未使full-model误差、生成质量和吞吐同时合格。校准forward、探针、packing/索引、临时当前token状态及实际读取带宽均付费，减少驻留bytes不等减少read bytes。模型、codec或reader失配时，保统一精度、各loop独立KV或FullKV，不由理论敏感度和局部bitwise一致批准端到端无损、容量或净速。

全历史低精度还可以把码值选择与 attention-logit 补偿分开。过去 query 的 second moment 给 K-error 一个有条件的加权尺度，可用其对角近似比较量化 centroid/残差候选；另一项责任是把已产生的 K 误差投影到 query 主子空间，保留低秩系数，在读取时补回对应 logit。选择更合适的码与保存误差 witness 不是同一种精度保护，不能因额外补偿而宣布未来 query 或全部残差都已精确恢复。

[QuantWM 的受限视频实验](https://arxiv.org/html/2609.26425v2)保存 BF16 子空间基与 INT8 系数，增加统计、特征分解、候选搜索及低秩运算；未来 query 漂移、对角/残差近似和低 rank 都限制纠正范围。不同 group/recent-high-precision baseline 未完全等内存，BF16生成结果的 PSNR 不等真实视频/控制正确，VBench总分也会漏局部闪烁；个别模型质量与 latency反退，不能由 KV容量倍率推普适吞吐或SLO。漂移或质量回归时重新校准、提高精度或 FullKV，保留原 anchor/residual 分层路径，数值近似与物理执行分别验收。<!-- source-family:SF-2026-ARXIV-2609-26425 -->

不做在线 Query 选档时，可先把 K/V 的量化轴与写入时机分开。[KIVI 的静态异轴方案](https://arxiv.org/html/2402.02750v1#S3.SS3)对 K 的每个通道跨 token 分组，Decode 中要等缓冲攒够完整组才能量化；V 按 token 在 feature 轴内分组，不必等其他 token。可独立量化不等于立即量化：该实现仍在全精度下保留近期 K 和 V，K 成批封组，V 离开近期窗口后再逐 token 量化。驻留要计入尺度、零点等 metadata 与两条全精度尾段；读取要核 Attention 搬运两类状态及对压缩历史做解量化的实际成本。先在同 batch 下验质量、访存与单请求延迟，再在同 SLO 下验可承载负载；用压缩省下的容量扩大 batch 后提高吞吐，不说明单请求更快。 <!-- source-family:SF-2024-ARXIV-2402-02750 -->

若只想在写入时选档而不在读取时额外补偿，可以先保留尚未封组的全精度 KV，在缓冲满时用已观测的 Query 通道幅值和 Key 量化尺度共同决定这组 Key 的位宽，Value 另按 token 量化。[MixKVQ 的受限分支](https://arxiv.org/html/2512.19206v1#S4)把消费者统计用于编码决策，区别于先让压缩误差发生、再在读取时补回 logit。组内精度、尺度和索引必须随压缩组保存，未封组的全精度尾部另计；已观测的 Query 不代表未知未来，不能由新统计推断旧组已无损恢复或可以免费重编码。

单 A800 的推理题消融只支持作者工作点上的近似收益，部分质量仍低于 BF16；另一个吞吐实验是在近似等峰值显存、不同饱和 batch 下比较，不是同并发延迟或生产 SLO，MLA 和现成 vLLM 集成未验证。缓冲、更新统计、变换与 Prefill 压缩都要计费；漂移或完整请求回归不合格时，保留高位宽、已验证的静态量化或 FullKV。 <!-- source-family:SF-2025-ARXIV-2512-19206 -->

### Quantization Objective 应对齐 Attention Distortion

逐元素重建 K/V tensor 最直接，也便于统一低精度 layout；但相同 reconstruction error 对最终 attention output
的影响并不相同。更贴近 consumer 的校准可以最小化 downstream attention distortion，并按 layer/page 选择
precision：

```text
raw K/V reconstruction objective
→ attention-output distortion calibration
→ mixed-precision page policy
→ fused dequantize / attention execution
→ quality and cache-capacity regression
```

用两条历史记录试一下这两把尺子。设注意力权重为 `(0.9, 0.1)`，只看一个输出坐标。保持 K 不变，把第一个 V 加 1，读出就多 0.9；把同样的误差挪到第二个 V，读出只多 0.1。两次重建误差相同，读出偏差却相差九倍。换一个更关心第二条记录的查询，优先保护的位置也可能反过来。

K 的误差走的是另一条路。给两条 K 加上同一个向量，在固定查询、普通点积评分和同一可见集合下，两个分数会一起平移，softmax 权重不变。若只移动一个键，权重可能在两条记录之间重新分配。设第一个位置多得权重 `δ`，第二个就少 `δ`，读出变化是 `δ(V₁−V₂)`。所以即使评分变化很大，两个值相同也不会改变这次读出。校准精度时要同时看查询和被混合的内容。

直接控制重建误差也有一种更细的做法：当误差主要由少量极端值及有共同结构的残差产生，不必把整段历史一起升位，也不必改模型投影或删除位置。[GEAR 首版](https://arxiv.org/html/2403.05527v1#S3)先分出离群值，再量化剩余量，最后用低秩因子拟合前两者没有表示的误差。同一段历史于是由低位宽主载荷、带坐标的稀疏修正和低秩修正共同表示。生成的新 KV 暂留较高精度；缓冲满后再与已有历史一起压缩，用额外驻留换取更少的重压次数。v1 的同任务比较表明修正可挽回部分低位宽质量，但降低了单纯量化的压缩比。容量要加计稀疏坐标、因子、暂存与重构峰值，延迟还要量读出和重压；若残差不易压缩、读出代价吞掉收益或质量不达标，保留较宽量化或原精度，不把作者缓存比当作整机收益。<!-- source-family:SF-2024-ARXIV-2403-05527 -->

选择 mixed precision 之前，还要区分两个常被混在一起的问题：哪一种 uniform precision 已经越过当前负载的质量边界，以及在两个码点之间如何分配预算。若 uniform 量化只支持离散码点，token-wise 混合本身就能实现新的平均码率；相同预算下多个 importance 指标表现接近时，收益不能自动归因于“语义重要性识别更准确”。应先冻结 model、base quantizer、context composition 与 consumer 评价协议，扫出相邻码点的质量变化，再决定是否值得付出排序和 metadata 开销。

这个质量断崖是实验工作点，不是模型永久不变的物理阈值。更换 quantizer、长度分布或从 prefill-only 转到 full-cache 多轮生成，都可能移动边界或留下断崖上方的小幅损失；未检出显著差异也不等于无损。保守路径是在已验收的较高精度侧插值，再对混合结果单独验收；更激进的跨界混合并非绝对不可能，但必须提供该工作点的新证据。指标在一个模型可互换，也不授权另一个模型使用随机选择。

因此 precision policy 要同时绑定校准协议与实现路径：fake quantization 上的质量、packed codes 的容量、真实 dequantize/attention kernel 的时延是三个不同证据对象。离线校准用额外 sweep 成本换取可解释的位宽选择；部署分布变化会使旧工作点过期，低比特带来的 metadata、临时高精度 tail 与不规则 layout 也可能吞掉收益。短 context、无法承担重校准或 kernel 不成熟时，uniform 较高精度与 FullKV 仍更简单可靠。这一量化对照也不决定所有 eviction 方案的优劣，删除位置与降低位置精度仍是不同设计分支。

表示变换与位宽分配也必须作为一个联合 artifact。可逆线性变换可以降低 KV 通道相关性，再按校准集上的通道敏感度分配非均匀 bit budget；收益来自两者共同作用，不能归因于“低比特”本身。`transform identity / bit allocation / calibration revision / packed kernel` 任一变化都要求重新验收，分布失配时回退均匀量化或 FullKV。

<!-- source-family: arxiv:2608.07915v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: kv-transform-bit-allocation-calibration-identity -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-38121:start -->
Consumer-aware transform 还必须区分 K 与 V：K 的误差经 query–key product 被读取，V 的误差则经 output projection 进入输出。可用各自 cache Gram 与对应 consumer 的局部 surrogate Hessian 分别校准可逆变换；K 的变换要由 query 侧逆转置补偿，V 的变换与逆补偿可以离线折入 value/output 权重。两侧因此没有相同的在线成本：一般 dense K transform 位于 head normalization / RoPE 之后，不能直接穿过这些运算折入 projection，仍须逐新 key/query 执行。Cache artifact 必须包含这一 placement 与补偿身份，不能只保存一个“rotation enabled”开关。

但局部二阶目标仍不证明完整 Decode 质量。WUSH-KV 的 near-optimal 结论限于 QuEST 的 noise / clipping 假设，实际 SGLang 下游使用 OSCAR-style affine quantizer；其 QuEST 局部 L2 更小，却不对应更好的 autoregressive 任务结果。主要对照校准数据不同，即使 matched-size 重校准没有改善基线，也不能抹去协议身份；32B 和长 MRCR 仍保留退步，且没有吞吐/SLO 保证。应联合验收 transform、quantizer、窗口、校准集与在线 kernel；条件失配时提高精度或回退 FullKV。[exact-v1 §4.2–4.5、§5、AppD.2–D.3](https://arxiv.org/html/2609.38121v1)
<!-- semantic-body-binding:SF-2026-ARXIV-2609-38121:end -->

量化还可能破坏原算子本来不在意的变化。若所有可见 key 在完成 RoPE 后都加上同一向量 `c`，每个 logit 都多出同一项 `qᵀc`，softmax 权重不变。但让这些通道和别的通道共用低比特范围，会把码点浪费在通道间的均值差上；不同 token 的邻近通道还会改变范围，使近似固定的偏移变成逐位置舍入误差。若偏移来自投影 bias 后再做 RoPE，它通常随位置旋转，不能按上面的公共项直接丢弃，必须按原位置复原。

[局部仿射量化的受限对照](https://arxiv.org/html/2612.03029v1#S3)先拟合完整的原始与去偏移量化网格，再交换已重构的目标坐标或同组其余坐标，区分收益来自谁；直接删除某坐标再拟合会同时改变整组范围。某些测试模型在四位精度主要从目标坐标恢复收益，降到两位时同组误差也可能左右结果。应共同核查分组方向、偏移和位置身份、下游任务质量及真实解码费用，不用局部张量误差替代它们。若逐位置复原的成本或假设不合，改按 token 分组、提高精度或保留 FullKV 仍成立。<!-- source-family:SF-2026-ARXIV-2612-03029 -->

Layer-aware budget 还可由受控 KV 扰动产生 sensitivity profile，再把容量优先分给输出分布更敏感的层。该 profile 只是绑定模型、prompt 分布和扰动强度的 calibration state，不是层级永久真值；模型或 workload 漂移后必须重测，并与逐设置 FullKV 对照联动。它用额外校准换取更细预算，样本不足或 profile 不稳定时，统一精度仍更可验证。

<!-- source-family: arxiv:2608.08684v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: perturbation-derived-layer-sensitivity-profile -->

<!-- source-family:SF-2026-ARXIV-2608-28911 -->

进一步的 query-dependent 分支可保留完整低精度 cache，同时为少量重要 blocks 保存或召回高精度副本，在同一
online-softmax 中合并两条路径。它改善错误恢复，却引入 selector、paired-cache identity、额外 footprint、
eviction 一致性和双路径 kernel；高精度副本可能反而压缩并发。OSCAR 与 ThriftAttention 分别提供
attention-aware calibration 和 selective precision promotion 的受限证据，但作者单硬件/指定模型结果不证明
production goodput，也不使 FP16/full-KV 或统一低精度失效。

RAG 的 offline cache 还要求把 consumer gate 从 attention distortion 扩展到 evidence behavior。即使最终答案仍被
判为正确，低精度 round-trip 也可能改变引用证据的忠实性、拒答或退化行为；校准应固定 retrieval、prompt 与 decode，
用 position-consistent 的完整 cache round-trip 同时测 answer accuracy 和 evidence faithfulness/refusal/degeneration。
任一门失败都应提高精度或回退原生 Prefill，而不能用答案准确率单独批准 cache precision。

这项证据只覆盖一个模型、两个 QA benchmark 和三个 retrieval depth；更多 distractors/chunks 下的变化只能作为
directional stress signal，不能给出跨模型位宽阈值，也不能排除 judge 与 refusal confound。

<!-- source-family:SF-2026-ARXIV-2608-30996 -->

总拒答率也会掩盖方向相反的错误。假设一条本来应拒的请求变成了放行，另一条正常请求却被误拒，总拒答数就没动。应在同一批输入、同一评估器上分开数正常请求的误拒率，以及原精度确实拒绝的风险请求中有多少发生翻转。[量化对照的表 15–16](https://arxiv.org/pdf/2606.09864v1#page=26)分别报告这些方向，不能用 KV 的均方误差替代。更换压缩方式或评估器，也要重新跑成对检查。

若改的是选留而非位宽，还可以先用成对样本在指定层的 Key 空间估计一个方向，在线对超过校准阈值的投影施加软惩罚，降低对应位置进入保留集的分数，豁免起始和部分高重要性位置。[AnchorKV 首版](https://arxiv.org/html/2606.17872v1#S3)改变的是 FastKV 的一处选择规则，不是把安全标签写进缓存。Llama-3.1-8B-Instruct 的受测结果在惩罚过强时反而退步，同分布的校准也不证明新输入安全；误拒或漏拒回归时，停用该策略并复验原精度全量路径和独立审核。

静态校准还会遗漏 Decode 的反馈闭环：新 token 的 K/V 是读取已量化历史后生成的，再被量化并参与下一步。
因此 quantizer evaluation 应从一次 tensor reconstruction 推进为 repeated state feedback：

```text
quantized historical KV
→ attention and next hidden state
→ produce new K/V
→ requantize and append
→ repeat under the target generation length
```

Dual-axis normalization、Hadamard rotation 或额外 scale 可以降低某类长尾误差，却增加 metadata、kernel coupling、
mixed-layout migration 与 effective-bit accounting。KVarN 的 2-bit pseudo-decode 实验支持 static error 不能代表
autoregressive accumulation，但没有完整并发、paged sharing、MLA/GQA 与 production SLO；FP16、4-bit 或 mixed
precision 在短输出、kernel 生态不成熟和高精度任务中继续成立。

双轴缩放还要说明改变了哪个误差源：在一个 KV tile 内，通道方向旋转能摊平部分 outlier，却不保证每个 token 的幅值被正确重构；只把 token 方差拉齐，又可能加重通道分布的长尾。一个可检验的分支是先作通道 Hadamard，再在完整 token 块上交替平衡 token 与 channel 方差，量化时保存两轴缩放，读取时一并还原。[KVarN 的受限对照](https://arxiv.org/html/2606.03458v1)支持这种幅值误差调节，不是把权重量化的校准解释直接移植到动态 KV；有限迭代的平衡指标和局部 attention 重构也不能为整段自由生成签发无损证书。

这种表示还改变写入 frontier：新 KV 先留在高精度 tail，块满后才归一、量化和编码，读取同时消费已编码块、两轴 scale/zero-point 与仍未编码的近期状态；sink 或 recent 高精度区域不能从实际驻留账中消失。额外缩放的局部归一/解码开销很小，也不等完整 2-bit serving 已验收；部分推理、代码和指令任务仍低于 FP16，且 baseline 的精度与保留窗口并不完全相同。须联合验收块大小、变换位置、metadata dtype、实际字节和目标生成协议，连同重编码、在线变换与回归计费；边界或质量不合格时，保留较高位宽、较宽高精度窗口或 FullKV，不从名义 bit 数承诺净吞吐或任意长输出质量。

混合精度也可拆成同一page的两份位平面，而不为所有channel统一加bit：Key低2bit密集保存，只为本page选出的高幅值channel保存紧凑高2bit及index，读取时片上重组后再attention消费。[Kitty的受限分支](https://arxiv.org/html/2511.18643v1#S3)让page-local精度选择和物理读取相接，幅值仍只是敏感度启发式，不是真实未来query误差。Boost map、位顺序、scale/zero与page revision须一起保存，不能重选channel却继续旧高位；新KV、sink与近期Value缓冲仍高精，effective bits必须包含它们和全部metadata。满buffer才pack的单decode摊销不授任意prefill/突发写入成本，质量simulation与系统prototype也不自动成为同实现的全链验证。全部选择/pack/重组、softmax/attention及高精驻留和答案回归均计费，更多boost仍有任务反退，OOM边界batch倍率不等同并发SLO。Map、质量或kernel支持不合时，保较高位宽、原page路径与FullKV，不由两份2bit、较大可容batch或局部吞吐批准纯2bit全cache、无损与通用生产加速。<!-- source-family:SF-2025-ARXIV-2511-18643 -->

量化布局也可能为了执行而放弃最优codebook。旋转后用任意标量码本可降低局部重建误差，却要逐tile读取索引、查表并重建；固定FP4网格加硬件原生group scale，则能把部分解码交给矩阵指令。这里优化的是码率、误差与真实消费者的联合成本，而不只是MSE最低；format、Q侧变换、group scale和目标kernel必须作为同一artifact验收。[UltraQuant的有限AMD路径](https://arxiv.org/html/2606.20474v1#S5)每32元素另带一个scale，实际是4.25 bits/element，不能按无metadata的4-bit计算全部HBM容量。

其质量实验固定首末各两attention层保BF16，并非按request动态回退；AIME与部分长context质量仍退步，因而高精度保护不能当无损证书。多轮cache受压时，较低位宽可因少重Prefill改善TTFT，但低压力时FP8接近，单轮吞吐提高也不保证逐token延迟改善。校准、旋转/scale、保护层、真实读写kernel和完整多轮回归均付费；任务质量、硬件支持或净费用不合时，保较高精度、既有codebook与FullKV，不由名义压缩率直接提高并发准入。

#### Inner-dimension Grouping 把量化误差与物理读取布局绑在一起

按 outer/token 维分组便于沿现有 cache row 管理 scale，却可能让一次 dot product 读取更多独立量化组和 scale；沿 inner/reduction 维分组可以让计算单元复用 scale、减少 memory access，但同时改变 K/V 的 layout、dequantization 顺序和 kernel interface。更完整的 artifact 还需要区分 K/V 的 hybrid symmetric/asymmetric mode、保留 recent 与 sink token 的高精度窗口，并在 Prefill 时确定 K 的 per-channel normalization。补偿还必须绑定 RoPE 执行顺序：post-RoPE 的 K 缩放需由同坐标 Q 反向缩放补偿；直接折入 pre-RoPE projection 只有缩放与相对旋转 commute（例如每旋转 pair 同 scale）时才保 score，一般 per-channel scale 不具该条件。原稿 §4.3/Alg2 的任意 fold 等价声明不作为数学保证，未核 artifact 也不能据此断言实际实现错误。

RoPE 的另一种放置方式是把按通道量化的低位 Key 以 pre-RoPE 坐标常驻缓存，在计算 QK 时读出并反量化，按每个历史 token 的原位置旋转后再与已旋转的 Query 点积；Value 仍按 token 量化。这不是对 post-RoPE 缩放做 Q 侧补偿，也不需要在生成前物化完整高精度 Key。位置旋转会混合成对通道的幅度，因此量化轴、位宽和分组必须与旋转顺序一起验收：[KVQuant v1 表 8](https://arxiv.org/html/2401.18079v1#A5.T8) 的 LLaMA-7B Wikitext-2 按通道 `int3` 从 post-RoPE 的 PPL 6.99 降到 pre-RoPE 的 6.34；[表 18](https://arxiv.org/html/2401.18079v1#A12.T18) 中按 token `int3` 是 pre 14.68、post 10.87，但 `int4-gs128` 是 pre 5.76、post 5.77。[表 5](https://arxiv.org/html/2401.18079v1#S4.T5) 的 A6000、batch 1、4-bit 局部内核结果与[表 6](https://arxiv.org/html/2401.18079v1#S4.T6)的容量估算，不能替代完整请求延迟和目标长度质量。实际验收须计入码本、异常项、打包和读出旋转；质量或内核支持不合时，保留已验布局、较高位宽或 FullKV。<!-- source-family:SF-2024-ARXIV-2401-18079 -->

这条路线交换的是带宽、scale metadata 与误差分布，不是免费的 bit reduction。inner-dimension grouping 可能只适合一侧 cache 或特定 GEMV/attention kernel；高精度窗口减少 outlier leakage，也占用预算并依赖窗口策略。kernel 不支持、cache sharing/layout conversion 成本过高或任务对低比特误差敏感时，应保留 outer grouping、较高位宽或 FP16。evaluation 必须同时绑定最终质量、effective bits、page/layout、硬件与完整 attention latency。

<!-- SF-2026-ARXIV-2602-23200 -->

同一名义位宽也不固定 Value 应按哪个轴分组。按 token 分组可以稳住单行的动态范围，但视觉 token 沿时间和空间堆叠后，某些模型的 Value 沿同一通道反而更平稳。[VidKV 的 2-bit 对照](https://arxiv.org/html/2503.16257v1#S5.T3)在两个 7B 视频模型中均固定 Key 按通道 2-bit，将 Value 从按 token 改成按通道 2-bit 后，VATEX CIDEr 上升，但不是每个指标都超过 FP16。更低位宽下则可反转：[Table 1](https://arxiv.org/html/2503.16257v1#S3.T1)在 LLaVA-OV-7B 的 group-32 模拟量化中，同样固定 K 的分组轴和名义 K1.5/V1.58，改 Value 为按通道分组使 MovieChat 从 47.08 降到 13.76。另一个 VATEX 对照中，K1.5/V1.58 的 CIDEr 在两模型上都退，保护部分视觉 token 只追回一部分。因此应联合比较分组轴与位宽，即使是视频也不默认按通道；在相同名义位宽和相同实际字节两种口径下逐任务验收，再测真实消费内核。FFT/逆变换、尺度、选择索引、打包和高精度残余都计费；质量表不能证明峰值显存或端到端收益。代价或任务质量不合时，保留已验的 per-token、较高位宽或原 KV。<!-- source-family:SF-2025-ARXIV-2503-16257 -->

量化误差即使在 key 上近似零均值，也不保证经过 softmax 后没有方向性偏移。当历史 key 已量化、当前 chunk 仍为高精度时，score 噪声 δ 经指数会提高未归一项的期望；在给定独立、近似均匀误差模型下，可以只从历史 score 扣除 log E[exp(δ)]，小噪声时用 score-noise variance 的一半近似。它修正的是逐项指数及历史 partition sum 的期望，不等于归一 attention weight 的期望无偏，更不保证每次生成或 value 误差被恢复。噪声有偏、注意力集中在少数 token 或低 bit 下 Taylor 过修时，须重新估计模型并以完整质量验收；普通单 token decode 的 current/history 比例也不同于多 token chunk。Query 范数、量化尺度与补偿运算仍付费，effective bits 还包含 scale/zero-point；减少缓存字节不等减少全部 HBM 或加速请求。模型、kernel 或质量不合适时，保留较高位宽、原高精度窗口与 FullKV，不把有限视频和 teacher-forced NLL 诊断升级为通用无损推理。<!-- source-family:SF-2026-ARXIV-2605-26266 -->

量化后还可以另外学习历史误差的递归读出，而不只修正score的期望偏移：先对K按通道量化，对V作兼容的通道旋转再按token量化，再让训练得到的key-error features随历史维护分子/分母补偿状态，供当前query消费。[KVLinC的受限分支](https://arxiv.org/html/2510.05373v1#S3)因此把codec、误差feature与decode kernel绑定；补偿是近似，不是重建原fullprecision KV，非负feature也不自动表达任意有正负的指数差。Attention局部损失低不签整段生成，递推/缩放印式未闭不补完整kernel recipe。校准训练、feature参数、递归状态、scale/zero与高精度近期窗口均占预算，effective bits和完整Prefill/Decode必须分别结算；局部batch峰值不能替同并发SLO。迁移、质量或全部费用不合时，保留较高bit、已验量化与FullKV；需要精确恢复仍须原状态或重算，不由校正项自签无损。

<!-- source-family:SF-2025-ARXIV-2510-05373 -->

#### Cache Geometry 也可能是训练出的 Artifact

Post-hoc quantization 默认 checkpoint 已经固定，runtime 只能在 scale axis、group size、zero-point、rotation 与 residual window 中寻找误差较小的表示。若 K/V 分布本身高度各向异性，另一条分支是在训练期直接约束 K/V geometry，再把这份分布身份随 checkpoint 交给 serving。关键边界是，约束 hidden state 并不保证改变 K/V；训练目标必须作用在真正由 cache lifecycle 消费的状态上。

这不是把量化问题搬回训练就自动解决。直接 K/V regularization 在小模型实验中只对粗粒度、group-free per-channel 方案显示明显收益；当 quantizer 已使用 token-local grouping、mixed K/V scaling 与 zero-point 时，优势接近消失。因而训练出的 geometry、quantizer recipe、metadata/effective bits 与 runtime kernel 必须形成联合 artifact identity。无法控制 checkpoint、需要兼容既有模型，或 grouped quantizer 已充分局部化 outlier 时，post-hoc 路线仍更合理；训练干预则用 objective coupling 与可能的能力回归，换取特定粗粒度 quantizer 下更规整的 cache distribution。

<!-- semantic-body-binding:SF-2026-ARXIV-2608-04074:start -->
这里的 vector quantization 以多个特征坐标共同选择码本条目，再保存索引而非逐坐标原值；消费者通过相应码本或内积查表读取。配合前面讨论的成对表示变换，目标是先让误差落在较低敏感方向，再在给定字节预算内选择向量码。变换的代数保持与码本近似是两份责任，前者不能为后者签发无损保证。

KV 压缩可由 attention-preserving transform 与 vector quantization 共同决定位宽，使误差目标从逐元素距离转向query 实际读取方式。2-bit 结果只覆盖作者给定的 Llama/Qwen/GPT-OSS、A100/H100 与 kernel；joint K/V、生产并发和未覆盖模型仍需独立验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2608-04074:end -->

### 位宽分配必须说明误差在哪个坐标中衡量

更进一步，固定 bit-width 只规定总预算，没有回答预算应落在哪个 token、channel、layer 或 K/V 路径。Transform-coding 分支先选择降低相关性的 basis，再按 attention-aware distortion 分配 bits；它把目标从“重构 cache tensor”推进到“限制实际 query 读取后的误差”。codec basis、校准 query 分布、bit map、RoPE 处理与 packed kernel layout 必须共同进入 cache identity，否则同样的平均 MSE 可能对应完全不同的下游风险。收益是把稀缺 bits 留给高敏感方向，代价是校准漂移、不规则位宽、metadata 与专用 kernel；分布未知或 runtime 不支持时，均匀量化或原精度 KV 仍是正确回退。`arXiv:2608.14191v1` 的推导依赖 white-noise quantization 假设，作者实验只覆盖 Llama-3.1-8B、Qwen2.5-7B 与披露任务，不能把约 5.8× operating point 外推为通用压缩率或生产吞吐。

<!-- source-family:SF-2026-ARXIV-2608-14191 -->

如果固定用标准 RoPE，不妨直接考察一起旋转的两个坐标。忽略共同缩放，某一对上 Query 为 `q`，Key 的重构误差为 `δ`，则这对坐标引起的打分偏差至多为 `‖q‖·‖δ‖`：旋转能改变方向，却不改变长度。所以同样大小的 Key 误差落在 Query 几乎不用的方向，和落在经常被强读的方向，风险不同。

[Block-GTQ 首版 §2–4](https://arxiv.org/html/2606.24033v1#S3)在校准前缀上按层和 KV 头，取这对坐标的 Q、K 平方范数均值的半和作权重 `s`，共享一份 K 的查询头一起统计。若位宽为 `b`，代理损失是 `s·4^(−b)`，再加一位就少 `3s·4^(−b)/4`。从最低位宽起，每次给仍有余地、当前降幅最大的坐标对加一位；同一对的下一次降幅只剩四分之一。最优性限于这份可分的整数预算目标，不是对未知查询或完整生成质量的保证。

实际缓存保存旋转后的 Key，K 混合位宽、V 统一分配。解包后直接在核内消费当前块，才不必在 HBM 再放一份完整 FP16。即便如此，[§6.4 的单 H800、Qwen2.5-3B-Instruct、K3V3 对照](https://arxiv.org/html/2606.24033v1#S6.SS4)中，至 64K 的测试点仍慢于 FP16 FlashAttention-2，128K 才测到约 1.34 倍的单步速度；同一打包路径的均匀量化在 128K 更快且占用更少，困惑度却大幅恶化。若换了读者分布、解包无法摊销或质量不达标，重新校准或保留较高精度。

根据历史读取量分配位宽时，应区分累计权重与可获得权重的次数。因果掩码使早期 Key 出现在更多 query 行，早期行也只有更少的竞争位置。[ZipCache](https://arxiv.org/html/2405.14256v1#S4.SS2) 用各 Key 列的非零项数归一累计权重，再以一组 probe query 显式近似，其余 query 保持分块 attention。有限精度的零值和探针行的取样会让这个分母偏离全量的可见机会数。保留位置、探针选法及位宽映射，计额外的显式 attention 及混合格式开销，并独立复查量化后的任务质量。历史均值可能错估后续需求，负载改变时使用已验证的保守位宽。<!-- source-family:SF-2024-ARXIV-2405-14256 -->

物理留存与此次读取的精度还能分开。把 FP16 按可独立连续装载的位段排布并保留完整表示，当前 QK 或 SV 计算按结果所需精度读取若干位段，再恢复近似操作数。[AlignedKV 的受限实现](https://arxiv.org/html/2409.16546v1#S6)用 Key 列的最大幅度与当前 Q 估计数量级，Value 侧用近似 top-k 注意力分数及对应的 V 估计加权结果范围。它能少读历史状态的部分字节，完整位段仍占显存。预估、动态访存和恢复计算均需计费。遇到抵消、预估不可靠或内核收益不足时，保留完整精度读出。V100 上 Llama‑2‑7B 的注意力单路径和少数任务给定了局部边界，生产端总时延与长文质量仍需单独验证。<!-- source-family:SF-2024-ARXIV-2409-16546 -->

### Agentic KV Precision 必须绑定 Role、Modality 与生命周期

统一 INT2/INT4 假设所有 token 对后续生成同等敏感；Agent Context 中 system/user、tool call、observation、reasoning、图像 token 和不同时间段具有不同失败代价。可为 token 绑定 role、modality、recency tag，在固定内存预算下依据校准 sensitivity 分配精度。

混合精度降低容量，却增加 tagging、calibration、kernel fragmentation 和错误预算；tag 不是重要性真值，旧但关键证据也可能被低估。校准分布漂移或高风险 action 依赖精确历史时，回退更高统一精度或保留关键段落。

<!-- source-family:SF-2026-ARXIV-2605-17170 -->

### Live Page 可以保留地址身份，同时改变物理精度

Eviction 用删除状态换容量，uniform quantization 让所有 live pages 同时承担同一种误差；混合格式路径可以保留每个 logical page 的可寻址性，只让 recent/anchor 使用较高精度、stale pages 使用更低精度，再由 format-specific kernels 在一次 global online-softmax 中合并。这样把 fidelity 与 retention 分开，却新增 page-format identity、scale metadata、双路径 kernel 与跨格式数值验证；硬件或 kernel 不支持、风险预算不足时，应回退统一精度或完整 KV。`arXiv:2608.23834v1` 的 FP8/TQ3 结果只覆盖作者单张 96GB Blackwell、模型和 profile，部分 byte/dtype 条件未完全绑定，不能外推生产吞吐。

<!-- source-family:SF-2026-ARXIV-2608-23834 -->

当 KV 与索引都落在 host tier、百万 token 扫描本身成为 PCIe traffic bottleneck 时，稀疏检索的控制量还可以从“读哪些 row”细化为“每个 query 为各 channel 读多少 bitplane”。Channel-major 4-bit bitplanes 允许前缀读取天然形成较低精度量化，再按 query-score variance 分配 bit budget；收益只在 index 也不驻留 HBM 的慢层级成立，且当前证据没有测完整 Agent task success。若 index 常驻 GPU、Context 较短或 kernel 不支持不规则读取，固定精度 scan 仍更简单。

完整 K/V 的读取也可采用两个先后预算：稳定的 progressive code 保留较高精度，query 先决定各 key channel 读取多少前缀 bits，所得 attention 再决定各 value token 的读取预算。这里 storage retention 与每步 read bandwidth 分离；给定预算拆分、非负递减边际收益时的 greedy 最优只针对校准代理目标，不是实际输出误差全局最优或在线 confidence。<!-- source-family:SF-2026-ARXIV-2610-11245 -->

[受限理论与单层实现](https://arxiv.org/html/2610.11245v1)不能拼成完整模型加速：A10G、8K、batch1、既有 cache 的 reader 虽优于一个低 bit 对照，仍慢于 dense attention，且较宽保留精度占更多存储。少读 bits 不自动等字节按比例减少，构建、allocation 和其余模型成本仍在；严格 read/storage 分离的构造 query 族也不支配任意部署输入。短 context、native kernel 更快或不支持 progressive reader 时，固定精度与成熟读取路径仍合理。

若目标从经验上少读KV改为控制本次attention近似误差，就要让选择器输出可检查的误差界，而不只一个预算。[受限扰动采样分支](https://arxiv.org/html/2610.24991v1#S4)给key分配独立扰动，随threshold下降形成nested样本，以HT分子/分母估计和覆盖各停止层级的置信事件决定继续或回dense。分子分母各自无偏不使其比值无偏，value-scale误差也不同于相对output误差；call级失败预算须按head/step组合，新扰动独立性不满足时不能沿用证明。低bit候选scan仍触全部key，另付索引、refinement、重采样和证书计算；同keys与同bytes的收益可能相反。CPU有限质量与尾误差不授GPU/SLO或整段输出无损，未达证书、预算不合算或独立性失配时保留exact attention及成熟KV路径，不用未观测违例签零风险。<!-- source-family:SF-2026-ARXIV-2610-24991 -->

压缩也可以直接近似attention的共同分子/分母算子，而不各自重建K与V后假定输出误差随之变小。一个受限分支将kernel质量与value累积写成augmented目标，按残余选择基；query-aware版本先估计可揭示的数值range，再在该range内做QR pivot与当前残余重拟，同时保留raw sink/recent路径。[Q-DAIM的必要机制](https://arxiv.org/html/2610.40943v1#S3)强调，超过revealed rank继续加pivot可能只放大噪声；限制rank、重启与保留未用预算是不同选择，不能把更多基或更低拟合残余直接当更好任务质量。<!-- source-family:SF-2026-ARXIV-2610-40943 -->

共同目标仍不是任意query的误差证书，center/总质量校正也不保证压缩interpolant继承exact attention的全部不变性。完整basis factorization可带来平方级存储，精确kernel构造与CPU高精度选择/重拟也有成本；所测低残余任务仍可退步，不能把局部LongBench样本与别法全量分数或GPU速度合并。范围估计、质量或净预算不合时，保原KV、raw近期窗口与成熟压缩/完整attention，不由低秩名称或省存储参数授予无损和Serving净速。

只增加存储、保持query-independent读取，也未必能改善最坏情形的内积估计。设读者先读第 1 位，读到 0 就去第 2 位，读到 1 就去第 8 位。地址看似是临时决定的，但写入者知道全部内容，写完时就能把两次读取的结果直接寄给读者。只要分支不看查询，后面再多轮也一样。若第二次去哪里取决于查询，不同查询就可能读到不同的值。此时，预先写好一条记录供所有查询复用的论证就不再保证成立。

在 source/query均限单位球、固定静态编码且只给storage/probe计费的bit-probe模型中，即使后续地址随已读bit分支，只要不依赖query，encoder也可预先模拟整条r-bit transcript；decoder重放即可，所以这类最优估计等价于完整读取一份r-bit消息，多存但未读的部分不自动带来收益。[有限collapse与两阶段构造](https://arxiv.org/html/2610.24890v1#S4.SS1)说明利用write surplus需要改变query-conditioned地址选择，而不只是decoder算式。该结论允许无限计算/精度，渐近分离还依赖维度与预算极限的顺序，不等任意实际codec更准、attention无损或GPU更快。Projection、索引、分支/gather与metadata必须在工程预算补回；存储/读取相等、访问不规则或计算成本压过收益时，固定码本与规则fullread仍合理。<!-- source-family:SF-2026-ARXIV-2610-24890 -->

### 压缩格式必须同时满足 Entropy 与 Kernel Regularity

Variable-length entropy coding 能减少平均 KV bit 数，却让每个 token 的地址、读取长度和并行 batch 不再规则；fixed-width layout 易执行，但会浪费可压缩性。Drift-bounded coding 允许码长在局部变化，同时把每个 token/block 约束回固定可寻址 envelope，使压缩器拥有码率 proposal，page/kernel owner 仍拥有并行 layout 与越界 fallback。<!-- source-family:SF-2026-ARXIV-2609-19880 -->

更高压缩率换来编码开销、metadata、drift state 和 worst-case padding；分布漂移或 outlier 会吃掉收益。作者结果只覆盖披露模型、KV 统计和 kernels，不证明任意硬件/并发/SLO；decoder 无法保持 regular access 时，应回退定长量化或更高 bit width。

压缩格式还必须与最终消费者相接：若先把无损压缩的KV还原成完整HBM缓冲，再让Attention读取，节省的传输可能被解压写回和重复读取抵消。一条[受限BF16实现](https://arxiv.org/html/2610.33719v1#S3)只对指数范围合适的块共享base、保留sign/fraction，并按TensorCore线程的K/V操作数布局打包；压缩态经过shared memory，到寄存器才重建原值，不合条件的块走原格式。这不授权所有KV都可按相同比例压缩，也不等于整个模型数值路径逐bit相同。可追加页先保持未压状态，满页且旧读结束后才压；稳定page ID另经位置表寻址，回收chunk也必须等读结束，并按未压新页为继续生成留空间。编码、metadata、整数重建与allocator维护都计费；原实验排Prefill、初次压缩且新KV未压，decode收益不能充当服务SLO。布局或净收益不合时保留原BF16与已有解压路径，而非仅按压缩率提高准入。<!-- source-family:SF-2026-ARXIV-2610-33719 -->

### 压缩状态的 Page Format 必须服务 Append 与 Decode

如果 low-rank factors 只在离线压缩阶段存在，运行时 append、寻址和 reconstruction 仍可能破坏分页生命周期。更稳妥的设计是在 logical page 内保存 rank、factor 与版本 metadata，让压缩、增量写入和 decode kernel 共享同一 page identity。收益取决于模型和目标 rank；压缩误差、重构带宽与 page fragmentation 仍要共同验收。
<!-- source-family: arxiv:2608.23843v1; semantic-body-binding: low-rank-kv-page-format -->

### Prefill 与 Decode 可以共享 Model Artifact，但不共享同一 State Path

同一模型同时引入 compressed embedding、稀疏/压缩 attention 与 FP4 后，不能只写“低精度模型”便认为行为身份完整。Prefill 的长序列聚合、Decode 的单步 state advance 和全局 KV ownership 读取不同激活路径；artifact 应分别绑定各阶段的 attention/precision、KV layout、fallback 与质量 gate。<!-- source-family:SF-2026-ARXIV-2609-19969 -->

联合优化减少内存和算力，却引入 phase-specific 数值误差、kernel coupling 与难以归因的回归。现有作者 benchmark 只支持披露模型、硬件、精度、长度与并发；任一阶段的质量或 tail latency 不闭合时，应单独提高精度、恢复 dense path 或回退原 KV 格式，而不是整体接受或拒绝模型。

### Disaggregated KV Compression 必须以 Service Contract 选择

<!-- semantic-body-binding:SF-KVSERVE-SERVICE-AWARE-KV-CACHE-COMPRESSION-FOR-COMMUNICATION-EFFICIENT-D:start -->
PD 分离中固定 codec 在某些 model、layer、length 或网络状态下有效，在另一些场景会让 encode/decode 超过节省的传输。Service-aware planner 可把 quantization、sparsity、chunking 与 recomposition 视为策略空间，用离线 profiling 在 quality、latency、bandwidth 和 GPU budget 下选 plan，并把 chosen policy 绑定 cache/transfer identity。它用更好适配换 profile 成本、search drift 和更复杂 fallback；未命中已验证 workload 时应回退原始 KV 或保守 codec。作者 benchmark 不构成跨硬件通用压缩收益。
<!-- semantic-body-binding:SF-KVSERVE-SERVICE-AWARE-KV-CACHE-COMPRESSION-FOR-COMMUNICATION-EFFICIENT-D:end -->

对会反复访问的context，压缩选择还可以与tier驻留一起离线profile，而不只在容量满后按recency整份驱逐：对各context、压缩方法/比例和目标tier分别测质量proxy与TTFT，按预计访问频率加权，再在容量冲突时选择效用损失较小的进一步压缩或下放。[EvicPress的受限分支](https://arxiv.org/html/2512.14946v1)使用这种递归greedy管理，不是最优knapsack证明，也不把原算法变量未闭补成可执行一致性协议。其质量是与未压缩答案的embedding相似度，不是真实答案正确；离线reference、query人口、带宽和频率改变后，旧效用表就可能失效，不能移成免费的在线质量guard。应绑定context/model、profile人口、质量proxy、压缩与tier配置、访问预测和重新标定时点，另验真实任务与完整服务费用；GPT造题/各配置解码、压缩/重排/跨tier搬运、重profile的latency spike与独立回归均计费。容量宽裕、tier带宽接近或漂移无法控制时，保raw/no-move、LRU和保守codec，不由某个同proxy质量点的TTFT/QPS提升批准生产SLO、真实语义无损或普遍净省。<!-- source-family:SF-2025-ARXIV-2512-14946 -->

已经离线准备好、会反复读取的 remote prefix 还可以选择不同的硬件解码路径：先量化 KV，将整数状态组织为 media frames/chunks，再离线做 H.265 无损编码，读取时用 NVDEC 解码，按 frame 恢复到 paged KV。这里无损仅针对量化后的值，不恢复原始浮点精度；frame restoration 仍使用 CUDA。把等待 KV 的请求放入独立队列、完成后再进入运行集合，可以让其他请求继续，但不占 SM 解码不等于不干扰服务：预分配目标 KV 仍消耗 HBM，可能阻挡 non-reuse admission。Profile 可按实测带宽选择已编码的 frame resolution 来控制 pipeline bubble，不应把它误写成在线改变量化精度。<!-- source-family:SF-2026-ARXIV-2602-09725 -->

[KVFetcher 的必要硬件与限制](https://arxiv.org/html/2602.09725v1)表明，这条 offline-prefix 分支取决于 NVDEC 数量、KV head layout、网络和预编码成本；纯解码并非在受测各卡都快于 SM codec。NVENC 在线编码在作者测量中不足以支撑其迁移路径，不能由读取加速签发 PD 在线传输或故障恢复保证；恢复 buffer 也不能代替全量 KV 驻留预算。短前缀、较小 GQA cache、频繁变化的在线状态或 HBM 紧张时，保留 raw transfer、SM codec 或重新 prefill，按质量与完整服务成本选分支，而不把 idle media engine 当免费容量。<!-- source-family:SF-2026-ARXIV-2602-09725 -->

## 可恢复分层：用搬运与重建替代永久删除

前面的压缩路径直接改变本次可读历史或数值表示；如果 CPU、SSD 或远端还有容量，另一条路线可以保留恢复材料，只缩小 HBM working set。它把容量风险转成 transfer/recompute latency、索引驻留与完成顺序问题，而不是让内存压力消失。比较时至少把 lookup/selection、读取或重建、H2D、合并和等待全部计入；能否 overlap 要看依赖与实际资源，不能从存在两条 stream 就推断费用为零。

### Eviction 与 Offload

当 HBM 不足时，系统可以拒绝请求、evict 并 recompute、offload 到 CPU/远端层级，或 preempt 请求让其他工作先运行。

Offload 只在 transfer cost 小于 recomputation 或 SLO 损失时有价值。更大的远端容量不会自动变成更高性能。

把 B 最初的两页移出显存后，若下一次仍要读全量，取回的逻辑数据是 1 MiB，不能只计入查表的时间。举个假设的串行例子：写出需 2 ms，读回并校验需 3 ms，重算需 4 ms。只看恢复会选读回；若尚未写出、无重叠且只用一次，来回 5 ms 就不如重算。若写出完全藏在等待工具的空档里，关键路径又只多出 3 ms，但传输仍占带宽。两种方案都要在继续 Decode 前拿到恢复空间。

回迁完成也不代表历史 KV 在 HBM 里排成一段。[Pensieve 的早期跨轮设计](https://arxiv.org/html/2312.05516v1#S4.SS4)保留原位置与槽位的映射，让一轮新增的多个 query 位置直接读取分散的历史 K/V，免去先拷一份连续前缀。这里的「多个 query」指同一请求内多个新增位置，不是 MQA 的共享头。每层仍须等待所需数据就绪，已丢的历史仍要重算，并保持新增位置的因果可见关系。低负荷、有足够 HBM 时，纯 GPU 保留在作者对照中也能接近；只有按实际跨轮间隔把回迁、索引读取、缺失重算和等待同算，才能判断是否值得扩到冷层。<!-- source-family:SF-2023-ARXIV-2312-05516 -->

CPU与GPU共享统一主存时，搬到CPU并不扩展物理容量，冷层可以改用磁盘，但读取单位也必须服从存储的块I/O：保存完整KV于disk，仅把离线校准的跨head低秩K索引留在内存，用前层hidden近似后层query，按跨head分数选连续token组，再预取这些组的完整KV。[一条受限disk分支](https://arxiv.org/html/2511.11907v1#S3)因此区分“选谁”的压缩索引与attention实际消费的KV，不能把索引低rank当完整历史已经无损参与计算。尚未凑满组的新tail需另留rolling buffer，已取回的热点组则由reuse buffer和映射表重用；两者生命周期不同，尾部未见与重复磁盘读取是不同失败。组变大可改善I/O却损质量，低秩/近似query也会选错，完整副本存在不等当前稀疏attention与dense等价；模型/校准projection、组与位置、buffer/layout和取回完成状态须共同绑定。Orin上NVMe/eMMC的有限decode对照不授所有存储、TTFT或服务SLO，较大batch/理想内存baseline也不能替相同质量与总预算比较。离线SVD/选参、索引预测、双buffer、磁盘写读和质量回归均计费；选择支持、I/O摊销或质量不合时，保更多驻留/较小组、完整读取或原重算路径，不由低KV驻留和平均吞吐批准无损与净加速。
<!-- source-family:SF-2025-ARXIV-2511-11907 -->

也可以不常驻一份低秩索引，而在读前先花一点 I/O 探测。[IMPRESS](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=8)先读本层少数注意力头的 Key，用当前 query 比较它们选出的重要位置；一致性较高才共用一组位置，否则逐头确定读集。后者仍是选择性读取，不会恢复成完整 attention。探测选错要付质量成本，探测不成要付先读与后续逐头选择的费用。作者在 PIQA 固定保留比例的对照中，降低共享阈值少读了 Key，准确率却从 79.1% 降到 77.5%。即使 SSD 上还存有完整副本，也应另验本轮真的读到哪些位置，并把块读取、重排与实际等待同完整读取或重算的基线比较。<!-- source-family:SF-2025-USENIX-IMPRESS -->

如果冷端不仅能存储，还能原地聚合，就可以只把加权结果送回 GPU，不必取回选中的 Value 行。[HCAttention v1 §3.2](https://arxiv.org/html/2507.19823v1#S3.SS2)在 GPU 用压缩 K 为全部候选打分并做近似 softmax，再按累计概率质量选出本步读集；CPU 收到位置和权重后，从实际驻留的完整 V 中按同一层、头和位置读取并加权求和，不对选中项重做 softmax。本步少读不等于永久删除或物理回收，也不保证精确注意力；新 V 写入可读后才能发布对应位置，旧行须等在途读取结束才可回收。总账仍含全候选评分与排序、双向传输及等待、冷端容量与随机读取；短上下文、读集过大或漏选重要位置时，保留本地 dense 或已验的分层读取，不以可容纳的长度证明质量或净加速。 <!-- source-family:SF-2025-ARXIV-2507-19823 -->

如果完整历史已经留在 SSD，仍要决定让数据过总线，还是让计算靠近数据。如果改由 CPU 聚合，磁盘上的冷 KV 仍需先到主机；[INF² 的受限实现](https://arxiv.org/html/2502.09921v1#S4)把冷数据对应的注意力交给与 SSD 直连的 FPGA，主机侧主要发 Query、收聚合结果，不逐步拉回整段历史。新生成的 KV 先留在主机缓冲区，当轮就参与后续注意力；凑够一批再写回 SSD。这样可把写等待移出部分关键路径，但尚未落盘的尾段还须跨链路供设备读取，不能漏算或重复。需要验位置与可见性、尾缓冲容量、批写和读取争用；作者的长前缀批推理对照不保证短请求或全 GPU 路径也更快。设备不可得、尾段过大或请求优先低延迟时，原有主机聚合或全 GPU 仍是合理对照。<!-- source-family:SF-2025-ARXIV-2502-09921 -->

视频历史还可以把时间顺序先压进检索索引，而不只对 Key 做低秩投影。上游比较相邻帧对应 patch 后保留变化项，将幸存 token 连成固定块；每层以冻结 GRU 顺序读取块的 Key，留下终态与指向外存完整幸存 K/V 的指针。[CacheFlow 的受限分支](https://arxiv.org/html/2511.13644v1#S3)再用问句第一次前向的浅层/末层 query 分别选块，优先共同选中者，再填充其它高分块，取回后与近窗一起第二遍回答。这里压缩的是“选谁”的索引，不是从 GRU 状态恢复全部 K/V；早先丢掉的 patch 和按原规则舍弃的末残块不能重水合，完整副本仅指已处理块。

顺序敏感不等检索坐标已对齐：原 query 与 GRU 终态的维度、投影和相似度意义仍需绑定，浅深共识也不是独立证据。取回的非连续旧块、local 与新问题必须共同核原位置或重相位规则，不能仅按取回总长给文字加 offset 就授原 attention 等价；原文未闭的接线不补成通用 drop-in 配方。有限视频对照仍有召回/答案退步，较少 token 和回答活跃 KV 不消除全部帧编码、持续增长的 GPU 索引/CPU 载荷、GRU、扫索引、两遍问句及传输费用。所有制备、位置/取回完成状态与独立证据召回、答案质量和墙钟都应验收；细节、位置或预算失配时，保更完整视觉输入、较宽检索/近窗、完整读取或原重算，不由固定 RNN、层间同选和局部低驻留批准无损、常量总内存或实时服务。
<!-- source-family:SF-2025-ARXIV-2511-13644 -->

Agent等待工具时，立即offload或释放KV能给其他请求让出HBM；但工具很快返回后，即使旧KV可读回，该program也可能重新排队等待容量。另一条分支以program身份关联完成与下次到达，按观测的inter-request gap给KV有界驻留时间，并让返回的已pin请求取得相应调度优先级。[Continuum首版§4–6](https://arxiv.org/html/2511.02230v1#S4)还揭示TTL之外的进展条件：已返回但仍在waiting的program可免过期驱逐，因此全部pin占满容量时仍需另按策略选择victim、释放并重新排队，不能把pin当不可撤销容量承诺。均值估计的置信界也不保证每次tool尾延迟，观测gap混合了工具、client与网络；应保留实际completion与容量重验，不以预测替代它们。统计、pin扫描/优先级、额外驻留、offload或重算全计费；作者有限SWE/BFCL trace回放与token缩放的多turn对照不认证自由生成质量、任意工具故障或所有租户SLO，固定threshold pin亦取得部分收益。时长漂移、内存压力或净收益不合时，保留普通释放/offload、较短pin与保守admission，而非为连续执行无限占住HBM。

驻留优先级还可以由工作流片段的生命周期给出，而不只根据最近访问或下一次工具返回间隔排序。固定角色模板、当前任务持续追加的notebook、任务完成后仍可能复用的notebook，以及频繁变化的问题或缺项后缀，具有不同的预期重用范围；[一项受限Graph-CoT系统](https://arxiv.org/html/2511.01633v1#S5.SS2)为它们设置分级队列，完成时把notebook降级，容量紧张先淘汰易变后缀，再淘汰已完成和活动notebook，同级内仍按LRU。这让任务状态参与保留决策，不把某块刚被访问就等同于未来仍值得留；模板长期优先也须受总容量和admission约束，不能成为不可撤销的常驻承诺。

保留资格仍与复用资格分开。将已知事实稳定地放在问题前，逐轮只追加新事实，可以让不同问题共享真正相同的前缀；但相同vertex ID、相似事实或任务完成，都不能许可跨不同history直接拼接KV。模型、完整token前缀/位置、图版本与序列化结果变化时应失效重算，后移的问题后缀也须重新处理；流式检索若改写已经解码的历史，另需明确重建边界，不由这份驻留策略认证。粗粒度邻居块可能漏线索或增加输入，优先级也可能放大热模板占用；索引、KV构造/驻留、队列维护、检索和全部失效回归都付费。工作流、共享权限或净收益不合时，保留普通LRU、较短pin、offload和完整Prefill，不从命中率或多模块联合加速批准全链净省与服务SLO。<!-- source-family:SF-2025-ARXIV-2511-01633 -->

工作流若能显式提供后续调用依赖，保留优先级还可以从“哪类片段更稳定”细化到“距下次可能使用还有几步”。对必须等待全部前驱的节点，用前驱步距的最大值加一；任一分支可触发的节点则用最小值加一。将固定prompt末节点的步距向radix树上传播，共享前缀取各使用者的最小步距，动态后缀先淘汰，再优先淘汰距离下次使用较远的固定前缀。这是对未来使用的工作流提示，不是知道真实到达时间，也不改变完整前缀、模型、位置与权限的复用资格。

CPU备份可让下一步需要的前缀提前加载，但预测不是完成事件。[KVFlow首版§3–4](https://arxiv.org/html/2507.07400v1#S3)给cache节点区分GPU驻留、CPU备份、loading与offloading；调度器跳过仍在loading的请求，先执行已ready的工作，offloading节点也不参与回收。分支预取、共享节点metadata、host容量与PCIe搬运都付费，不能从双向PCIe推断没有HBM/调度争用。其SGLang0.4.4、A10G/H100的有限对照中，长固定prompt与短输出收益较大，PEER短prompt收益明显较小；活跃请求占满缓存时本优化失去空间。工作流未知、分支过宽、预测或净搬运收益不稳时，保留LRU、按需加载或完整重算，先验收依赖可读再让Decode消费，不将局部平均加速授任意并发与尾SLO。
<!-- source-family:SF-2025-ARXIV-2507-07400 -->

不把历史从模型语义中删除，也可以只让部分精确 KV 常驻：保留可跨请求复用的前部与重算较贵的后部，缺失位置到下次使用时再补算。缓存 key 仍绑定该位置之前的完整 token 历史、模型和位置身份，不能把另一上下文中独立算出的 suffix 当成合法命中。重算的多个 query 段若各自调用 Attention，会增加 launch 与同步；可在同一次 kernel 中按 request/segment 分配 CTA，沿各自原逻辑位置和 causal 可见范围读取兼容 KV，非 Attention 的逐 token 运算再按打包序列执行。这条[多段驻留分支](https://arxiv.org/html/2606.02964v1#S4)改变的是驻留与执行布局，不授权任意跳过依赖、压紧位置或逐 bit 等价。

淘汰目标也应从“少丢命中”变成“少增加未来重算时间”：只在引用计数已归零的块中，以衰减复用分数乘预计重算代价选较低者；位置较晚可能更贵，但历史热度与 profile 都只是预测。为了不每次扫描全池，可将位置相关代价近似为固定 key、把两段指数衰减分别维护在两棵平衡树中：固定代价与同一时间基准下，每一分支共同缩放而保序，比较时仍须将两个最小值校正到当前时间；新 access、分支切换或参数变化不能由一棵永久静态排序代替。这是维护合同，不是原伪码已经完整给出时间校正与自适应实现的认证，对数树操作也不等全部 lookup 免费。kernel、分段 metadata、代价 profile、树维护与 chunk 调度须同 TTFT/TPOT 结算，而不是只比 hit rate。作者在 H20、Llama 3.1 8B/70B、合成到达与固定输出 token 回放上的有限对照支持这条取舍，不验证自由生成质量或生产 SLO；实际依赖/mask、代价预测或完整费用不合格时，保留连续 prefix/LRU、完整重算与合适的 offload，不由同等命中率批准无损或净加速。<!-- source-family:SF-2026-ARXIV-2606-02964 -->

若目标是控制慢请求，最小化平均重算时间又未必等于最小化阈值以上的损失。可定义尾部超额 `TEL=sum max(TTFT-xi,0)`，在单层缓存、TTFT近似随未缓存块线性增长的模型内，只保留足以让下一轮落到阈值内的会话前缀，再将其余容量按LRU竞争。[受限T-LRU分支](https://arxiv.org/html/2510.15152v1#S4)以历史长度、下一prompt长度估计与阈值确定预算，不删除逻辑历史，也不改变KV复用身份；下一prompt未知、共享前缀与真实batch干扰都会使模型失配。其中hindsight版本依赖未来到达信息，广义ET-LRU的最优性另依会话birth/death、Poisson到达与已知长度分布，不能给普通在线T-LRU扩成任意trace或percentile最优；阈值过高已有平均时延或较低SLO违规反退。预测、选参、bookkeeping、重算及并发回归均计费；目标与到达规律未校准时，保留普通LRU、成本加权与offload，不由较低TEL批准所有尾分位或生产SLO改善。

<!-- source-family:SF-2025-ARXIV-2510-15152 -->

### 完整可寻址历史与 HBM Residency 可以分离

Sparse attention 只读取少量历史位置，但未来 selector 仍可能需要任意旧 token。把未驻留位置直接删除会把 placement 决策误当语义 eviction；更稳健的分层在 host 保留完整 addressable history，GPU 只维护有限 working set，并把 lookup、fetch 与 replacement 放入 decode graph。输出是否 exact 取决于 selector 语义，而不是“全历史在 HBM”。

固定小 working set 在高负载下保护 admission，却会在低负载时反复从 host 取回本可驻留的历史。可把容量再分为不可借走的 hot cache、mutable tail 与 verification reservation，以及只占空闲页的 optional immutable history。分配不等于 ready：副本完成后才发布位置；回收前必须完成 host backup 并等待旧读者，确保任意历史 row 始终可在 GPU 读取或从 host 恢复。多 query 的 speculative verification 可以合并缺失 row 的搬运，但不能合并各 query 的 selection 或 causal mask；overflow staging 也只能在消费者和必要 copy-back 完成后复用。负载上升时备份、回收和重新填充会增加等待，短 context 能全驻留时反而无需这些工作。[作者 B300、特定模型/前缀/并发实验](https://arxiv.org/html/2610.13708v1)只支持这一受限 placement 分支，不证明一般服务尾延迟或不同 selector 的等价性。<!-- source-family:SF-2026-ARXIV-2610-13708 -->

<!-- source-family: arxiv:2608.07009v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: addressable-history-vs-hbm-residency -->

对同一个生成请求，哪种恢复方式划算也会随长度改变。[ALISA 的三段调度](https://arxiv.org/html/2403.17312v1#S5.SS1)先在空间足够时把 KV 留在 GPU；超过容量后保一段热的状态在 GPU，把一部分旧 KV 放到主机并按需取回；再长时，如果取回部分旧 KV 的代价超过重算，就删去对应的主机副本，在被选择时重算。这里切换的是请求内的放置和恢复路径，不是由运行时临时决定语义上哪些旧词不重要；论文的 token 选择与 INT8 数值表示仍可能改变质量。容量、访问支集、主机链路、重算时间和暂存同时决定转折点，不应照搬受测序列阈值或把每 token 分配当成任意分页实现的保证。短请求、主机读成本低，或质量要求不接受该选择器时，仍可保全驻留、完整回搬或已验的稳健恢复路径。<!-- source-family:SF-2024-ARXIV-2403-17312 -->

### 恢复代价取决于重建的起点

比较成本时还要说明重建的起点。若另有对应层的 hidden-state checkpoint，可只做 K/V projection，按当前 query 的 block 摘要选择历史、合并相邻 span，再比较稀疏投影加碎片开销与整段搬回成本，昂贵时退回 full recovery；这不是从原 token 重跑完整 prefix。Hidden checkpoint、摘要和位置处理仍须存储与维护，恢复选中块的 K/V 也不等于保留完整 attention 的生成语义。[SparPR 的受限对照](https://arxiv.org/html/2610.18140v1#S3)在 OPT6.7B、单8GB消费GPU的静态offload路径中已有检索质量损失，checkpoint存放/更新与若干完整运行条件也未充分披露，不能从 projection 成本式推出总内存或端到端必然节省。短context、选择失准、无法核实hidden来源或质量/SLO不合适时，完整KV搬回、普通重算与更保守保留仍是必要分支。

保存hidden checkpoint之前，还要先比较它与KV的真实宽度：同精度下，每token每层residual需d个元素，K/V共需2H_kv d_h个；GQA缩小了KV，逐层保存residual反而可能更贵。一条[受限的层稀疏重建分支](https://arxiv.org/html/2611.00117v1)每隔s层保留完整prefix的block-input residual，只有ceil(L/s)·d<2L·H_kv·d_h才有严格逻辑容量收益，等号只是持平。当前仅支持连续evicted prefix；恢复时在相邻anchors间共享一次层级回放，完整需求下执行L−|A|个完整blocks，另付K/V投影，不能把这一次数界当全prefix attention或墙钟免费；非均匀层需求才让placement进一步改变回放量。bit-exact只在权重、位置/mask、精度、kernel与batch/chunk路径匹配时成立，重新分块就可能改变浮点结果；native sliding-window模型还须保留窗口KV和位置状态，只能对真正被替换的global-history KV计节省。更深anchor以更长reactivation换冷态容量，恢复后的完整KV、临时activation和active-slot余量仍需预留。无法满足数值对应或重激活时限时，保留完整KV、搬回或原token重算，不由冷态存得下批准可服务容量、paged engine兼容或SLO。<!-- source-family:SF-2026-ARXIV-2611-00117 -->

[HCache 首版 §4](https://arxiv.org/html/2410.05004v1#S4)把完整历史按层分给不同恢复路径。多数层搬回已有 hidden state 后投影为 KV。如果计算较快，先从原 token 重算早期层并预取后续层的 hidden state；如果 I/O 较快，可让部分层直接搬回原 KV，用传输填补其余层重投影的间隙。生成时先将当前 batch 的激活汇总复制到主机，再由主机按请求和层整理成连续块写入 SSD，使按 token 生成和按层恢复可以采用不同顺序。选择取决于实际 hidden/KV 宽度、计算与存储带宽以及写入的暂存开销；在 GQA 或存储拥塞下，应复测整段恢复时间，再与完整 KV 搬回和原 token 重算比较。<!-- source-family:SF-2024-ARXIV-2410-05004 -->

没有目标层hidden checkpoint时，还可保同一历史位置在两侧层的exact KV，以[校准的cross-layer映射](https://arxiv.org/html/2610.29544v1)预测被省层的attention输入，再通过原KV projection恢复。去除/补回RoPE必须沿原位置，折叠两次affine map只改变实现与参数费用，不把预测变成原exact KV。选择省哪些层，应测实际替换后的paired输出loss，不能用tensor相似或等幅随机噪声替代；joint误差也不等singleton相加。校准样本上的mean-loss置信上界不是每条请求的质量保证，较严门会增加exact fallback。小模型512token、resident predictor的局部恢复收益不代表长context、free generation或网络实测；predictor bank、exact anchors、拟合/搜索、搬回与assembly都计费，恢复后完整KV也仍占GPU。质量支持或摊销不合适时，保完整cache搬回、hidden-checkpoint projection或token replay，不以少传原始KV批准无损续算。<!-- source-family:SF-2026-ARXIV-2610-29544 -->

### 替换策略要按真实层级压力校准

一次性的新请求涌入时，只看最近访问会挤掉频繁重用的前缀。把只访问过一次的块和多次访问的块分开排队，可以保护热点；但两队各要多大？[一种自适应分区](https://arxiv.org/html/2606.21238v1#S3)给两队各留一份近期逐出过的块名。下次只找到名字，说明原队若更大就可能命中，于是调高它的目标容量。**名字命中，数据仍是 miss**，这次还得恢复或重算。分区变更要同步块归属，迁移和元数据也有费用；作者离线实验每请求只生成一枚，文档问答里缓存越大改善越小。热点不明显或容量宽裕时，简单 LRU 仍够用。

语义 query cache 的 eviction 还可以把近期 topic prevalence 与条目的 frequency/observed-child 结构质量相乘，以保护可能支撑后续查询的 resident anchor。结构信号来自有界回看窗口内的最近语义匹配，每个新查询最多连接一个驻留 parent；它不是因果依赖图，更不使语义相近的回答或 KV 取得合法复用权。先完成原有 provenance/校验/兼容性判断，再将该 proxy 用于容量竞争，才能把 replacement 与 correctness 分开。衰减、相似阈值和结构权重均会改变误留/误淘汰风险，强结构权重的部分对照会退步；编码、索引、parent 扫描与 eviction 费用应并入 hit/miss 成本，不可直接移植论文比率为 KV 的 SLO。结构不稳定或精确 prefix 为主时，LRU/LFU、原回退与重算继续合理。<!-- source-family:SF-2026-ARXIV-2602-21547 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-33762:start -->
一次 host 恢复比重算便宜，不等于把每轮 KV 写到 host 就能节省整个 Agent 池的工作。其它 Agent 在 tool wait 期间不断引用新 prefix，有限 LRU 池可能在本 Agent 回来前已淘汰它；连续 prefix 缺一 chunk 也会缩短有效复用。除单次 transfer/recompute 比，还应估算池大小、cache-stable context 长度和每 rank KV 字节形成的 reuse working set，并检查 host 是否已满且持续 evict。只有在这类压力下，才优先写入 host 已有 prefix 的小 extension，拒绝大 refill；不是永久过滤新 context，也不是把 request 的语义历史删除。

拒写以少付 host traffic 换取部分未来 miss 风险，working-set 估计不是未来 reuse-distance 的 oracle 证书。压力解除后应恢复普通写入，否则本来能留下的大 prefix 会被人为拒绝。[EfficientAgent v1 §3–5](https://arxiv.org/html/2609.33762v1)的固定 token Agent 回放显示该 filter 收益会随 host 容量反转；GPU 重算更快或 link 较弱时，offload 本身也可能更慢。估计、telemetry、dedup 与 write/restore 延迟应同 makespan 结算，回放性能不能认证自由生成质量。低并发、pool 小或压力信号不稳时，普通 offload/LRU、no-move 或 recompute 仍应共存。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-33762:end -->

### 从主动 Offload 到按需分页的 Context Residency

固定窗口、整段常驻或由 scheduler 主动 offload，都假设 runtime 能预先决定下一阶段需要哪些 context。这个假设在访问密集、context 较短或 HBM 充足时最可预测；当逻辑 Context 很长、访问具有局部性而 HBM 无法全量容纳时，静态截断会把物理容量问题误写成语义删除，预先搬运又可能移动从未被访问的状态。

Demand paging 把逻辑可寻址性与物理驻留分开：context page 保留稳定 identity，page table 记录其 HBM/host/storage 位置；访问未驻留 page 时产生 fault，由 memory manager 完成换入、淘汰和可见性提交后，Attention 才能消费它：

```text
logical context page identity
→ residency lookup
→ hit: consume resident state
→ miss: fault, fetch, validate and publish
→ update replacement state
```

Memory manager 拥有 residency、eviction、transfer completion 与 fault recovery，Attention runtime 只拥有本轮可见 page 的读取权。它用更大可服务 Context 换取 page-fault tail、抖动、replacement metadata 和跨层恢复复杂度；访问接近全量或 Context 较短时，完整常驻仍是更稳定的基线。这里描述的是 KV tensor 的物理 residency；消息和工具结果的 prompt working set 属于 Ch75 Agent Context，不能因同样使用 “paging” 类比而混为同一机制。

例如原生稀疏模型每层只读少量历史，先经 RDMA 把整段前缀取到主机，再选页送到 GPU，可能让整段传输与换入争用 PCIe。[SAC 首版](https://arxiv.org/html/2606.19746v1#S4)让 Prefill 仍写全量，Decode 从 CXL 池按层取选中的 K/V，并写回新项。作者在 8 张 H20、2 TB 池和 DeepSeek-V3.2 AWQ 4-bit 上分两轮测：建库时与 RDMA 表现接近，预先写好、跳过 Prefill 的命中轮才显出差别。两轮并发分别是 8 和 64，不能相除当作同一请求的加速。密集读取、拓扑拥塞或本地 DRAM 足够时，应重新比较整段搬运与细粒度访问。

Sparse decoding的容量账还要分清[storage pool与attention buffer](https://arxiv.org/html/2610.29820v1)：若GPU和CPU保存不同的历史slots，二者可共同扩大unique retained history；若完整历史已在CPU、GPU只存选中副本，buffer bytes不能再算一次历史容量。跨rank分片与每个computing rank的本地副本也遵守同一口径，weights、index、metadata和workspace先扣除。稳定logical address使选择器不必跟随物理迁移改引用，但跨层共用access plan仍须各层取自己的KV，未完成exchange和mapping发布不能供attention读取。共享pool提高可接纳并发，不保证低并发更快；有限GLM/SGLang测试的各自peak-batch吞吐不等同batch或online SLO收益。索引通信、lookup、replacement与搬运都计费，访问局部性不足或预算不合适时保全GPU、固定buffer/配额和原paging路径，不用更大逻辑空间签发更高真实服务吞吐。<!-- source-family:SF-2026-ARXIV-2610-29820 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-36938:start -->
模型原生 sparse Attention 又把 fault 时机推迟了：append Prefill 要读取哪些历史 KV，可能直到目标层 indexer 运行后才知道；即使只取必要 row，SSD 读仍会落在关键路径。一条保留原选择语义的分支，用早层 hidden state 提前运行目标层自己的 indexer，只将预测集合用于物理预取。目标层随后产生 exact selection，runtime 对预测漏掉的集合补读并等待完整可见后才执行 Attention。预测器拥有 I/O proposal，不拥有 Attention 选择权；损失的是误取带宽和未隐藏的 miss latency，而不是以漏读换模型近似。

分片的 local top-k 可以让各 GPU 独立开始预取，但并不等于 exact global top-k；corrective-read barrier 仍不可省略。碎片读整理、CPU-assisted 写整理及后台写限速还需共同计入预算，过严限速会积压写，过松则干扰读。[Janus v1 §4–5](https://arxiv.org/html/2609.36938v1)支持 native sparse 模型的 append-Prefill 分支；其单机 H200、受限可用 DRAM/SSD-only 对照和单一在线到达率不支持宽负载下的 decode 或 SLO 保证。短 Context、索引预测不适配、SSD contention 较重或缓存可全驻留时，完整加载及按需补读仍是可验证基线。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-36938:end -->

另一种做法不是把本层选择器先猜一遍，而是在模型设计时就让选集可以提前确定。[MiniMax M4 技术报告](https://github.com/MiniMax-AI/MiniMax-M4/blob/8ec83a291b93a335f62850d78fb46895af75c4b7/docs/MiniMax_M4_Technical_Report.pdf)的 MSA2 把第 n 层的选择直接绑定到第 n−2 层的残差状态（最前两层仍用本层），目标层仍用自己的表示作注意力计算。这样，早出的是模型定义的真实读集合，不是尚待本层补漏的预取猜测；但改变普通本层选择器来得到这一合同，是模型语义的改变，不能当作旧模型的等价优化。MFlashKV 可据此给未命中 HBM 的块安排 SSD 读取；只有读完才允许消费。若链路争用、预取提前量不足或读集合变大，等待仍会回到关键路径。小上下文或能全量驻留时，原来直接加载的方案仍少了这套传输与状态管理成本。<!-- source-family:SF-2026-MINIMAX-M4 -->

原生稀疏模型的offload还须给选择器本身记容量账：attention只取少量KV，不代表完整indexer key历史可免费常驻。可在GPU保紧凑历史codes，先筛比最终Top-k更大的候选集，再取原始indexer keys重排；候选cache与最终attentionKV cache分别复用，因为被重排淘汰的候选仍可能在下一步有用。粗选与miss过滤已经丢掉的位置无法靠后续refine找回，因此这是受质量验收约束的近似选择，而非exact预取的完整补漏。

Prefill又可[按层消费历史](https://arxiv.org/html/2611.04671v1)的顺序复用两个GPU加载buffer，让下一层prefix搬运与当前block计算重叠；buffer只在原consumer与host writeback都完成后回收，新生KV另保staging与跨chunk压缩状态。它用额外未必被选中的整层搬运换临时HBM，overlap取决于prefix长度、chunk计算与实际host带宽，不由总batch自动保证。受限服务回放里更早admission能降低TTFT和session时间，同时TPOT变差；固定recordedprompt/工具等待的回放也不是liveagent闭环质量。代码/码本、双cache、ring/metadata、全部host搬运与真实任务回归均计费；候选漏召回、pageplan容量或链路预算不合时扩大候选、保完整indexer/加载与普通offload，不由较高recall、更多resident请求或n.s.任务差异批准无损和SLO保证。<!-- source-family:SF-2026-ARXIV-2611-04671 -->

保留 attention mass 也未必保住下游路由：在 MoE 模型里，删除 prefix KV 会改变 hidden state，进而改变哪些 experts 被选中。可在内容显著性之外，用 instruction-token router 分布的局部 Fisher 敏感度分配少量保留 anchor，其余预算交给原选择器；这增加的是路由稳定性目标，不是任意删除的质量保证。[MoEZip 的有限对照](https://arxiv.org/html/2610.30206v1)中，固定 retained set 后恢复 routing 只补回部分质量，query-conditioned 选择又牺牲跨请求复用，不能将全部收益归于一个 proxy。局部小扰动假设、router/attention 可见性、评分和存储都计费；未来 query 或专家行为失配时，应扩大保留预算、使用可复用的保守选择或 FullKV，而不让高 routing 一致率替最终任务验收。<!-- source-family:SF-2026-ARXIV-2610-30206 -->

Offload/recall 的另一条分支，是让少量 query-dependent selector 读取完整或低频表示，再从 CPU/远端层取回选中 KV。它保存了恢复能力，却把 selector calibration、PCIe/network transfer、prefetch miss 与 pinned-memory capacity 带入 decode critical path。Selector proxy 不是 attention truth；短上下文、高并发或链路受限时，dense residency / fixed window 仍可能更好。

下一层的真实 query 尚未就绪时，预取不一定需要重训模型或额外训练选择器。[InfiniGen 的受限做法](https://arxiv.org/html/2406.19707v1#S4.SS3)先用样本 query 校准一组正交坐标，对同层完整 Q、K 作相同变换，代数上保持点积；再让一小部分 Key 通道留在 GPU，未截取通道的 K/V row 则由 host pool 持有。Decode 用当前层 Attention 的输入近似下一层输入，借下一层部分 Q 投影和驻留的部分 K 预演分数，再按距最高分的阈值选取要搬的完整 K/V row。这里有两处近似：输入跨层替代和坐标截断。正交变换本身不提供稀疏选择的正确性保证；最终 Attention 只读被选载荷，没有用真实 query 对遗漏项补读，不是保留 exact selection 的 I/O 提前量。

这个分支用部分 Q 权重与 K 的额外 GPU 驻留、校准和质量回归换较少的 host 搬运；若 host pool 也缩容，真正驱逐的历史另有不可恢复的代价。单张 RTX A6000 上的 OPT/Llama-2 作者对照支持这一受限取舍，不保证迁移到不同模型、互联或在线 SLO；当预演失准、链路没有足够重叠，或 selector 占用抵消容量收益时，应扩大读取集、改用真实 query 的按需读取，或保 FullKV。<!-- source-family:SF-2024-ARXIV-2406-19707 -->

<a id="一致性不变量"></a>

下一层预取的块即使都已到齐，也要先问两件事：它们是不是本次请求、本步可读的那一版，预测漏掉的块还会不会补读？前者要查[读取前的状态不变量](#每次读取前必须满足的状态不变量)，后者决定预取失误只是多等一会儿，还是改变了答案所依赖的历史。

选择器本身也可以训练成跨层接口：上一层hidden额外生成Forecast，预测下一层要读的KV blocks，让预取与本层计算重叠；GQA还可让每组共享一个选择head，减少selector开销。这改变的不仅是搬运时机，而是实际选块分布，不能继承“原selector最终补漏”的exactness。有限稀疏预训练模型上的SparDA以蒸馏selector、压缩Key驻留和persistent搬运kernel换取这一重叠；layer0仍需驻GPU，CTA又会争用SM，小batch可因预取开销退步。训练、误选质量、host容量与全部搬运必须计账；近似或净收益不合格时，保留原选择器、反应式读取或FullKV，不由大batch峰值吞吐批准等batch加速与SLO。<!-- source-family:SF-2026-ARXIV-2606-04511 -->

CPU端逐条LRU、gather与同步成为瓶颈时，也可把复用单位改成head的查询标签与已选KV集合，而不继续追求最高命中率。[CLO首版的受限分支](https://arxiv.org/html/2511.14510v1#S3)以query相似度和重要度条件提出整head复用，miss才重新检索并更新该buffer；易预测的miss在前一层发预取，难复用的head则按预算保完整KV，首层另驻留。offloaded head使用前层hidden估出的下一层query，persistent head在本层projection后使用actualquery；它们不是同一选择精度，命中旧集合也不是当前真实query的精确Top-k保证。

head级管理还要与数据最终落位一起设计：GDRCopy/BAR让CPU线程以LD/ST、AVX将选中向量写入GPU最终cachebuffer，省host中间gather与额外合并，但仍消耗host内存、CPU和PCIe。GPU提交indices/共享标志，host搬完再通知，attention才读取cachebuffer与persistentbuffer；query标签可以先更新，不能因此让尚未完成的KV提前可见。request/step、标签-KV与对应completion身份、payload发布顺序及取消/失败行为必须由采用者验证，原共享标志描述不等完整内存序/无race协议；这里不冒作者已实现这些条件。

近似域与容量计算也须先通过检查：query余弦趋1仍可在近tie时翻转Top-k，原GQA加权调和式的零/负sim或全零importance无有效域保证，预取头数式Tcomp/(BPCIe×memhead)按声明单位也不是头数。它们不能照搬为精确策略或由本章暗改公式；只保留可复核的head管理/搬运分工，并对实际配置另验质量、驻留容量与完成语义。有限两FP16模型的CLO+HATA有相对HATA的质量反退，短序列FullAttn更快；不同检索算法、缓存预算与逐加组件的对照不隔离所有因果，cache bytes也不是总HBM。全部画像/预跑选参、weights-KV/host驻留、检索/元数据、threadpool/传输与GPU轮询等待、失败和独立完整生成回归都付费。近似支持、公式域/完成身份或净质量费不合时，保直接检索、较保守阈值与已验offload/FullKV、保守CPU同步或明确失败重试，不由较低CPU管理费批准无损、净E2E或服务SLO。<!-- source-family:SF-2025-ARXIV-2511-14510 -->

Host tier 还可以承担一部分算分，而不总把完整 Key 搬回 GPU：CPU 对本地 Key 计算 query–key logits，只传分数及对应 Value，GPU 将它们与本地条目汇合后统一 softmax。对同一真实 query、完整条目集和一致数值路径，这只是计算放置变化；但为隐藏跨层依赖而用上一层 hidden 近似下一层 query，再按 Top-K 或位置代理删条目，就另外改变了 attention。[HybridGen 的有限对照](https://arxiv.org/html/2604.18529v1)组合了两者，恢复 token 顺序不使整套近似变成 exact。反馈器依据 CPU、GPU 与传输耗时调读取量，离线质量下限仍非每个请求的保证；CPU 扫描、NUMA/CXL、Value 搬运、预热和回退均计费。近似失配或搬运无法隐藏时，保留真实 query 下的反应式读取、更大读取集或 FullKV，不由分区代数签发全模型等价或服务 SLO。<!-- source-family:SF-2026-ARXIV-2604-18529 -->

### 从不可逆 Eviction 到可恢复的分层 Recall

Eviction 的主要风险不是 score 不够精细，而是错误一旦发生便无法恢复。HBM 之外有 CPU 或远端容量时，
可以把“删掉低分 KV”改成“降低其驻留层级”：GPU 保留每个 head 的 active subset，被降级的 KV 仍由
host tier 持有；运行时以轻量 summary 或 drift signal 判断当前 query 是否偏离已驻留内容，必要时按
layer/head/token granularity recall。

```text
FullKV in HBM
→ irreversible heuristic / learned eviction
→ head-aware hot set in HBM + recoverable cold set in host tier
→ drift-triggered selective recall
→ promote, observe and eventually demote again
```

这个分支用 PCIe/CXL/network transfer、host capacity 和 recall latency 换取错误可恢复性。Tier manager 拥有
resident/cold location 与 transfer completion；attention runtime 只有在 recall 对当前 iteration 可见后才能
消费；policy 拥有 head role、threshold 与 calibration revision。错误分类不再必然丢信息，却可能造成 recall
storm、head-role drift、host contention 和 TP ranks 间可见性不一致。短 context、HBM 充足或 TPOT 极严时
FullKV 仍最好；互联慢且 recall 不可隐藏时，精心校准的不可逆 compression 也可能更合适。作者分类和收益
只在其模型、数据、budget 与 PCIe contract 下成立，不能把 head taxonomy 写成模型通则。

可恢复分层还可以按head的访问时间稳定性选择两份不同预算，而不让所有head使用同一驻留与刷新政策：离线观察top-K页集的重合，把易变head的完整KV留在GPU并逐步重排，把较稳定head的完整历史保在host、GPU只留活动页并周期更新；读取本身仍可对两类都稀疏。[受限FlexiCache分支](https://arxiv.org/html/2511.00868v1#S3)还将全页min/max Key摘要常驻GPU，使未驻留页仍有被当前query重新提出的机会。摘要分数、历史重合和head分类都是选择代理，周期内旧集合会陈旧；保留完整host副本不等每一步dense等价或未来任务不漏。模型/profile、page budget、刷新间隔、摘要与当前tail身份应一起保存，跨任务局部重合也不能免除新负载质量回归。

各head/layer独立升降级后，共用一张logical-to-physical表便不再足够；可按head/layer保存映射、只同步dirty片段，并在重排时复用被降级页的physicalslot。复用地址不是读取许可：host备份完成后才回收GPU块，promoted页拷回并发布新映射前暂停该请求的读取，其他请求可继续；null入口必须被读集排除，不能作为有效KV解引用。原受限实现以pinnedhost/UVA内核和低优先级分块搬移减少gather及争用，却仍支付链路、SM、表维护、暂停和副本费用；作者平均质量保持也有单任务反退，局部decode倍率不是完整服务SLO。稳定性、容量或传输完成资格不合时，保更多驻留/更频繁刷新或FullKV，不由新top-K索引、空地址占位或较低GPU字节数批准半成品页可读、无损输出和净加速。
<!-- source-family:SF-2025-ARXIV-2511-00868 -->

选择历史的索引器与被选择的载荷还可使用不同驻留政策：对本来已训练稀疏读取的模型，将全访问的小Indexer cache留GPU，完整latent历史留host，GPU只保活动子集；索引给出本步缺失项后，先算已驻留部分，等回补可见再算缺失部分并合并。[ESS的受限设计](https://arxiv.org/html/2512.10576v1#S3)用prefill末段top-ID预热LRU，并按层miss与context长度选择是否拆batch来重叠Indexer计算。小块UVA/pinned-memory搬运、预热、索引、传输与合并全需计费；低miss下额外拆分反而不合算，局部性失配会暴露PCIe等待。其端到端收益来自实机元数据加插值的模拟，实际框架整合仍待完成，不能授生产吞吐或质量无损；回补、同一步归一合并或带宽预算未验时，保更多驻留、串行回补或FullKV，不让稀疏索引自签未来需求。

<!-- source-family:SF-2025-ARXIV-2512-10576 -->

分层也可以在decode开始前规划，而不等hotset发生缺页。prefill已形成的hidden与本地历史可提出未来输出长度，再以设备预算和离线质量/成本profile共同选择exact位置、低秩resident区与full-rank flash区。预测只拥有容量proposal；runtime仍记录位置/格式、projectionrevision与transfer完成，压缩区按block重构key、在latent中累计value后统一归一，不能把三tier各自结果无条件相加。

长度估错时把超额位置放入full-rank coldtier，可避免为新增位置继续压缩，却不修复resident区失真或消除I/O。质量regression与平衡线候选也不是任意请求的最优/fidelity证书；hidden提取、history维护、校准、重构与flash/H2D成本必须计入。作者mobileB1中decode及部分质量仍退步，prefix复用尚未验证；短输出、history冷启动、精确引用或tail预算紧时保留静态FullKV/既有tier，硬预算由实际runtime验收而不是预测均误差背书。 [必要机制与反证](https://arxiv.org/html/2609.21172v1)。<!-- source-family:SF-2026-ARXIV-2609-21172 -->

单个慢速存储设备上，共读块就近放置可以少发随机读；但聚类随 Decode 漂移，若每次追加或拆分都重新整理连续区，就会把省下来的读转成维护开销。[受限的端侧 KV 路径](https://arxiv.org/html/2511.07427v1#S5)让一对常共读的簇从同一预留池两端向中间增长，用额外空间换取追加时少重排；拆分尽量等到本来就会读取该簇时再做，但缓冲满了仍须主动读取，按该布局，拆分后一个子簇沿用原端，另一个迁往新池。布局能减少特定设备上的请求次数，不控制哪些 token 被近似选中。应分别核预留空间、维护搬运、完成时点、检索质量与真实墙钟，不能从重排字节下降推出总 I/O 同比下降、更长寿命或服务 SLO。设备能并行读多个分片时，共读块也未必还应放在一起。

<!-- source-family:SF-2025-ARXIV-2511-07427 -->

当 cold tier 从单一 host memory 扩展到多块 SSD，容量不再是主要矛盾，访问并行度和数据布局才是。简单
hash 或 round-robin striping 假设每个 KV block 独立且请求分布均匀；实际检索若经常共同激活一组历史 blocks，
它们落到同一设备就会形成热点。可选分支可以离线学习 co-activation graph，把相关 block 分散到不同设备，
在线再协同 fetch、更新 hot cache：

```text
single cold tier
→ capacity striping across SSDs
→ co-activation-aware placement
→ parallel recall + hot-cache promotion
→ profile drift detection and relayout / fallback
```

Placement owner 必须保存 profile revision、block lineage、device mapping 与迁移 frontier；request scheduler 只有在
所需 blocks 全部可见后才能提交本轮 attention。收益来自把相关读请求映射到并行设备，代价是 profiling、
relayout、write amplification 和更复杂的故障恢复。Workload drift 会使旧图失效，单盘故障也可能扩大为一次
请求的多块缺失；因此需要保守 fallback 与重新布局触发器。KV 较小、DRAM 足够或访问近似均匀时，普通 striping
仍更简单；作者在特定 GPU、DDR5、NVMe 与负载上的结果不能外推为任意存储拓扑的收益常数。
<!-- source-family:SF-2026-ARXIV-2603-17803 -->

若下一轮存储带宽比block相关性更不稳定，还可放弃把每块只放在一个冷层的静态分配：在多个独立tier保存同一合法prefix chunk，把当前iteration所有请求的读取汇成一份池，由每个tier完成一批后领取下一批。双向cursor可从两端逼近，少量meeting-point重复读不增加语义覆盖；scheduler仍须等待所需chunk完成H2D并可见才能forward，不能把storage completion直接当GPU可读。复制增加的是读源选择权，不是跨节点一致性或崩溃耐久性保证；各tier淘汰后也可能需要别处补取或重算。

这条[受限多路取回分支](https://arxiv.org/html/2610.31827v1)把新KV写入暂存在host，尽量在随后forward窗口排空，让读取优先；写量并未消失，若双份写不能隐藏，干扰与buffer背压会重新进入关键路径。聚合带宽模型依赖独立路径、实际H2D限制和足够细的可分工作，测得接近基于当步带宽的界也不是任意有限chunk、系统或负载的全局最优证书。高到达率下TTFT收益可来自队列积累而非同倍读带宽，工作集已进host或reuse低时反而更慢；其online静态placement消融也没有与offline复制后固定split保持同一设置，不能将差额全归routing。副本、host staging、claim/completion状态、重复读取、全部写入与恢复/回归都计费；写压力、互联或缓存人口不合时，保留单tier、普通placement/striping或重算，不由多一份副本批准性能、故障恢复或服务SLO。<!-- source-family:SF-2026-ARXIV-2610-31827 -->

### 冷层可以保存 Symbol Archive，但无损只相对量化 Codes

Host tier 通常保存原始或低精度 KV pages，随机读取容易，却仍按 token 线性占用空间。另一条实验分支先把 KV
量化为 symbol codes，再用可追加、带 anchor 的 contractive map 保存 code stream，并支持从指定位置恢复或搜索
结构相似 suffix：

```text
FP/BF16 KV
→ lossy quantizer + codebook identity
→ lossless archive of the quantized symbol stream
→ anchored random access / suffix candidate lookup
→ decode codes and rebuild serving KV
```

“Lossless”只描述 archive 对已产生 codes 的重建，不描述 codes 相对原始 KV 的 fidelity；feed quantizer 的误差必须
单独报告。Archive identity 至少绑定 model/layer/head、quantizer、codebook、anchor interval 与 position rule；suffix
相似度只能提出结构候选，不能拥有语义相关性权威。它用编码/解码、索引和 CPU latency换容量，且现有证据局限于
小模型与短 context。生产默认仍应是 paged raw/quantized KV 或普通 cold tier，直到端到端质量、并发与 tail SLO 被证明。

### 直接保留原始位模式，容量仍取决于分配器

如果目标不是封存量化结果，而是保留原始 BF16 位模式，编码器就不能像上面那样先丢失信息。[LoomKV v1 的受限设计](https://arxiv.org/html/2611.32954v1#S4)原样保留低字节，对高字节按对应 layer/head 的静态码本编码；码本覆盖不到的字节经逃逸流原样写入。这样可恢复的是原 KV 位模式，不是任意融合 attention 都产生逐位相同的输出；读出若改变了浮点求和顺序，仍须单独检查数值合同。

得到较短的码流还不等于获得可分配容量。若压力在 DRAM/SSD 的前缀容量，冷层可按记录实际字节计费，命中后直接解回服务已有的 GPU pages；它扩大冷层可存集合，却不减少这些前缀恢复后的 GPU 页成本。若压力在解码并发，设备分配器要在较小的固定物理页内按变长记录核算闭合块，让读取核直接消费压缩表示，同时仍为未封块和不能划算压缩的记录保留原始路径。若分配器仍为每个压缩对象预留原始块大小，熵优势不会变成更多 slot。[同文 §§IV–VI](https://arxiv.org/html/2611.32954v1#S4)对照了这两条适配路径；采用时分别审计码本身份、索引与原样回退、碎片以及每轮读取和解码开销。设备预算宽松或压缩后不能覆盖新增开销时，原分页路径仍更简单。<!-- source-family:SF-2026-ARXIV-2611-32954 -->

### 从反应式 Recall 到预测式 Prefetch

Host-tier sparse KV 的直接做法是在当前 query 已知后选择并搬运所需 entries。它容易校验，但 CPU→GPU transfer 位于 Decode critical path；为了隐藏延迟，系统又常把 reconstruction index、retrieval guide 或其他 auxiliary state 常驻 GPU，结果可能由“KV 放不下”演进成“管理 KV 的状态放不下”。

如果相邻 decode step 的重要 KV 集合具有足够相关性，可以用前一步 provisional token 形成下一步 query 的近似，提前选出并搬运下一步可能需要的 KV：

```text
previous committed state
→ provisional next-token query
→ predict next-step sparse KV set
→ layer-aware host-to-device prefetch
→ overlap transfer with current model computation
→ current-step verification and normal commit
```

这个机制改变的是 transfer timing，不是 correctness owner。真正 token 仍由当前模型路径提交；预测失败必须能够回退或补取，不能把 speculative selector 当作 attention truth。Layer-scoped buffer 可以缩短 KV 的 GPU residency，但会增加双 token pipeline、预测状态、prefetch miss、PCIe contention 和调度耦合。长上下文、host tier 可用且 transfer 能被计算覆盖时它可能成立；短上下文、链路拥塞、相邻 query 漂移或 continuous batching 使 overlap 不稳定时，反应式 retrieval、固定 hot set 或 FullKV 仍可能更好。

跨请求 Prefix Reuse 把同一问题从“下一步需要哪些 token”提升为“等待队列中的哪个请求会消费哪个完整前缀”。只在请求被调度后才从 SSD/CPU 取回命中前缀，命中本身可能正确，搬运却仍落在 TTFT critical path；因此 cache manager 可以先在 prefix tree 中解析等待请求的复用关系，用 look-ahead replacement policy 预留下一个高价值前缀，再按 layer 把 SSD→CPU、CPU→GPU 传输与当前层计算重叠：

```text
waiting-request prefix identity
→ prefix-tree lookup + future-use estimate
→ tier-aware prefetch reservation
→ layer-wise transfer / compute overlap
→ admission-time identity validation
→ consume prefetched KV or fall back to ordinary load
```

这里预测器只拥有 residency hint，模型、adapter、tokenizer、position policy、KV layout 与前缀 digest 仍决定复用是否合法。收益来自隐藏已知的层级传输，而不是凭空减少必须搬运的数据；预测错误会污染 CPU/GPU 容量，突发到达会使等待队列过期，分层 pipeline 还引入 I/O contention、取消和 starvation。复用弱、SSD 路径不稳定或请求排序高度动态时，反应式加载与普通 LRU 仍更稳。`arXiv:2603.23049v1` 的证据只覆盖 §4.1、§6.1 与 §8 所披露的 RAG workload、存储层级和实现，不证明任意 engine、并发或 tail-SLO 都获益。<!-- source-family:SF-2026-ARXIV-2603-23049 -->

跨请求复用还可在前缀形成之前介入：检索固定同一组文档后，按近期已服务的文档顺序树提出排列，尽量接上可复用前缀，其余仍按原retrieval rank放置。[受限文档排列分支](https://arxiv.org/html/2606.19667v1#S3)主动生产ordered input，不同于预测既定请求何时搬入；历史树只存metadata，真正token-prefix匹配、live KV及model/tokenizer/adapter/位置/权限资格仍由engine核验，树命中不授显存驻留或复用许可。相同evidence set也不保证换序后答案/grounding不变，按doc数的贪心并非按字节或全局最长前缀最优。合成局部性中的p50收益仍可伴p95退步，公共无相邻复用的trace也可不获益，不能把Fast-TTFT阈值当真实block hit或能耗。检索/重排、树维护/反馈、真实缓存与独立答案回归都计费；复用弱、顺序敏感或净SLO失配时，保原检索顺序和普通APC，不由少prefill或历史热度批准通用RAG加速与质量无损。<!-- source-family:SF-2026-ARXIV-2606-19667 -->

<!-- source-family-binding:start SF-2026-ARXIV-2609-35065 -->
等待请求的复用前缀已经确定时，越早搬完不一定越好：如果 fast tier 有限，提前 pin 会长期排斥其它 staging 和普通缓存，而 queue rank 只表示顺序，不表示还有多少时间。可以先登记只有对象 manifest 的 claim，不发 I/O、不保留容量，再比较 runtime 估计的 time-to-use 与 provider 估计的 time-to-ready；前者到 GPU retrieval 开始，后者到完整对象集 resident 且受保护，不把后续 GPU transfer 当成同一段。只有预计准备已经不能再推迟时才尝试 commitment，容量和对象有效性仍由 provider 重新确认，时机 eligible 本身不授资源。

两个估计都应随执行、backlog、共享 staging 和带宽变化修订，runtime 预测不能把自身未准备造成的延迟又当可等待时间。Commit 后保持保护到相关 I/O 与 GPU 读取安全结束，共享对象按引用结算；未获容量的需求可选择与延迟 commit 互斥的普通 load 路径，代价是 SSD latency 仍暴露。[TempoKV v1 §3–5](https://arxiv.org/html/2609.35065v1) 的受限 CXL/单 GPU 对照支持减少 protected byte-time，但这不是物理 occupancy 或普遍 SLO：较早策略在部分工作点仍更快，预测、校准、tick 和 provider 也有成本。空间宽松或预测漂移明显时，immediate staging 与 demand retrieval 继续成立，不以时间阈值改变原 request scheduling 或质量合同。
<!-- source-family-binding:end SF-2026-ARXIV-2609-35065 -->

Agent workflow 的 transition 也可作为下一次访问的 residency hint：tool outcome 或 state-machine edge 预测可能消费的 prefix/KV，但 token、position、model/adapter、policy 与 construction path 仍由 reuse gate 验证。预测错误只应造成多余搬运或普通 miss，不能改变 attention state；工作流漂移或 identity 不匹配时回退 demand fetch。`arXiv:2608.14624v1` 只在作者 vLLM 与所测 workflows 上支持 CacheScout 的 hit/latency 结果，不证明开放 Agent transition 可稳定预测。

<!-- source-family:SF-2026-ARXIV-2608-14624 -->

### 把稀疏读集变成可摊销的物理 I/O

层级选择还没有决定物理页应按什么排列。逻辑 token 顺序最容易维护因果身份，稀疏选择却可能在许多页上各取少量 row，造成大量零散 host→device 传输。另一条条件分支按每个 head 的 key locality 组织物理页，用近似索引提出候选；GQA 的多个 query head 共用 KV head 时先合并所需页，再由 host gather 到连续 staging buffer，经 bulk PCIe 传输后在 device scatter。改变的是物理布局与访问计划，不是原 token 的因果位置；cache manager 仍拥有 row/page identity、动态插入、索引版本及驻留有效性的验证。<!-- source-family:SF-2026-ARXIV-2604-10539 -->

它以索引维护、额外 buffers、近似召回与跨层复用误差换掉部分扫描和小传输。[有限 PCIe A100/H100 对照](https://arxiv.org/html/2604.10539v1)的36k上下文读数是 TT2T 而非 TTFT，query/selection 成本仍不可忽略，稀疏预算也可能损害质量；不能把 bulk transfer 或构建重叠写成零开销、exact attention 或生产尾延迟保证。应连同索引更新和 fallback 测端到端收益；短上下文、访问稠密、召回不足或物理页维护成本较高时，逻辑页上的 dense read 仍是合理方案。

如果原始 KV 仍驻留 GPU，主要代价变成如何先找出值得读取的行。[Spotlight Attention 的受限分支](https://arxiv.org/html/2508.19740v1#S3.SS3)给 Key 和 Query 学紧凑的二值索引：训练只要求同一查询的目标 top-k 内项排在外项之前，不必重建整个 attention 分数，也不用排准集合内的相对顺序。推理先在小索引上选候选，再 gather 原始 K/V 算稀疏 Attention。近似发生在选行，保留下来的行仍用原数据算分；这不代表与完整 Attention 等价，也没有释放历史 KV。应在同候选预算下分别验召回、输出质量和索引、选行、gather 的总成本。单 GPU 的索引微基准和多 GPU 的短 Decode 测量不能代最终服务验证；收益不抵维护费或关键行漏召时，扩大读集或回到完整读取。

<!-- source-family:SF-2025-ARXIV-2508-19740 -->

### Agent Idle Window 要按 Program Horizon 决定 Tier，而不是二元搬空

单轮请求结束即释放 KV 在无会话 workload 中合理；Agent 的 tool wait 只是程序暂时空闲，之后可能很快复用同一状态。
因此 cache manager 应以 session revision、predicted/observed idle gap、KV bytes、tier capacity 与 transfer epoch 形成
program-level residency contract：先按相对空闲度划分 GPU/CPU tier，再在每层独立 admission，并以 transfer fence
防止尚未完成的搬运被 Decode 消费。scheduler 只读取 residency 与代价，不拥有 page 真值。

相对空闲度还必须避免由控制器自己制造：可用近期tool等待占实际tool等待与推理时间的比例作phase代理，但将scheduler的gating/排队时间排除，不能把被延迟的程序反过来判成天然不活跃。[MORI受限回放](https://arxiv.org/html/2606.00866v1#S4)把program placement的busy/idle/inactive标签传到KV树节点，在GPU优先保busy、在CPU优先保idle，同类再用LRU；两层若沿同一优先序独立淘汰，就可能驱逐上层刚交下来的状态。进行中推理先到安全step边界再迁移，CPU-resident状态也参与replica affinity。这个反向保留次序不取消实际容量/transferfence，也不证明短期phase代理准确；其闭环trace吞吐与平均TTFT不是自由生成质量或tail保证，phase反转、控制延迟或容量不合适时仍回到原no-move/LRU与重新验收的admission。<!-- source-family:SF-2026-ARXIV-2606-00866 -->

这种分层减少长期等待占用 HBM，却新增 tool-time 预测误差、PCIe contention、过早迁移与多租户公平问题。预测不可用、
会话很短或 transfer 会进入 critical path 时，no-move、LRU 或固定阈值仍是合理回退；远端 tier 与故障恢复还需另行验收。

<!-- source-family:SF-2026-ARXIV-2606-00866 -->

### Agent KV 的回收与恢复要绑定 Program Phase

普通 LRU 只看最近访问，但 Agent 的 think、act、tool wait 会改变未来 query mixture；phase classifier 与 buffered query 可以作为 eviction hint，却不能取得 exact state owner。恢复 hybrid cache 时还要联合校验 scheduler token credit、strict-prefix hit、transfer/save completion 和 numerical path，避免逻辑命中却恢复到错误 physical state。<!-- source-family:SF-2026-ARXIV-2609-14872 --><!-- source-family:SF-2026-ARXIV-2609-15030 -->

阶段预测错误会提前驱逐仍需读取的 KV，异步 transfer 失败则会留下半完成状态。低置信或并发边界未经验证时，应回退 conservative residency/LRU；恢复身份不完整时必须完整 Prefix recompute，而不是信任部分缓存。

程序已知时，未来复用还可以部分来自编译出的变量语义，而不只由调用间隔或 phase classifier 预测。对 typed LLM call 的有标签、self-contained bindings，沿控制流分析 reaching definitions：常量、未改写传递、前次响应和只追加更新具有不同复用关系；冲突路径或分析域外输入保守归为 volatile，再由实际经过的边细化。记录哪些 procedure 或 loop body 会 overwrite 一个 binding，便可在该边真正发生时，将旧可复用 head 截到仍有效的 prefix，把其余尾部降级，而不让上次的高复用概率覆盖实际失效。<!-- source-family:SF-2026-ARXIV-2611-08638 -->

[这条受限 compiler–serving 接口](https://arxiv.org/html/2611.08638v1#S3)只重排可独立标识的参数组件，system 仍置首位，schema 交由 constrained decoding engine；不授权任意自然语言 prompt 换序。Scope 语义决定哪些字节仍可复用；在线概率与到达时间只决定是否值得保留/预取，不能代替身份与 producer completion。分析、重排、metadata、驻留和预取均有费用，有限 Agent 对照中主要收益来自重排与 retention，prefetch 增量很小且重压下总体优势收敛；任务分数也非逐项无损。无法保守解析、语义或净费用失配时，保持原 prompt 顺序、unknown 的默认 cache 策略与完整 prefix 重算，不将编译提示或更高命中率当成普遍正确性证明。

Tool lifecycle 还能提供更有信息的 retirement boundary。若只在 tool call 提交后测量，旧阶段刚被压过的证据可能暂时不被关注，后续却还要读取。[CommitKV v3](https://arxiv.org/html/2608.07855v3#S4.SS2)因此分别在提交前后测删除影响：只把两窗都覆盖且影响都低的旧页记入待淘汰集合，到下一次压缩再移除对应 token；提交前高影响只在共享预算内优先保护，后续提交可续期，保护到期不等于自动驱逐。这里的单头、固定 query 下删除估计并不能证明未来轨迹不依赖该状态：在匹配 post-commit 影响的 FullKV 回放中，两窗低影响的页面仍可能在后续窗口有影响。因而把 commit 当成更好的观测时机，而不是删除许可；服从现有全局预算，并保持 key、value 和位置元数据与索引同步。

<!-- source-family: arxiv:2608.07855v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: tool-commit-aware-kv-retirement -->

### 恢复旧 Prefix 要同时安排依赖前沿与批次带宽

HBM 缺位时，完整重算、完整装载或只沿 token 轴混合是容易验证的旧路径；长 prefix 的后部重算较贵，短 prefix 则更受固定启动成本影响。一次恢复可以进一步表示为 token、layer、pipeline-stage 三轴的依赖图：前部 token 重算与尾部 KV 装载汇合，或低层重算与高层反向装载汇合。各 GPU stage 只有保留与模型、位置及缓存版本一致的 boundary activations，才能分别恢复本地 shard；cache/executor 仍须确认每个 chunk/layer 身份和完成状态，下游才可消费。Boundary state 是额外资产，不是可凭空并行的中间结果。

单请求最短恢复不等于整批最低延迟：多个请求争用同一 I/O 与 compute 时，调度器还须随完成前沿为能避免更多后续重算的 chunks 分配带宽。它用 offline crossover profile、boundary storage、chunk metadata、协调与公平性维护换较短关键路径；长度和剩余工作量只是启发式代理。[CacheFlow 的受限实现](https://arxiv.org/html/2604.25080v1#S3)有 TTFT 与消融证据，但均匀成本/完美重叠下的 `T_comp·T_io/(T_comp+T_io)` 是调和平均的一半，理想 `1/S` 亦非全局最优或生产 SLO 保证。短 prefix、stage 不平衡、快速本地缓存或共享链路拥塞时，应保留纯重算、纯装载或既有单路径；身份无法验证则直接 miss/recompute。<!-- source-family:SF-2026-ARXIV-2604-25080 -->

### Lossy KV 可以作 Draft，Full KV 仍拥有 Commit

直接量化并丢弃 full KV 能最大化节省，却会让近似误差不可逆进入输出。一个 lossless 分支让低精度 KV 先产生 draft 或候选 score，同时把 full KV 保留在较慢 tier；关键层或验证阶段取回 full state，只有验证结果可以提交。

它以 full-state tier、swap/prefetch、双份 metadata 与验证失败回退换输出等价；带宽不足、命中率低或 full KV 存储不可承受时，端到端收益会消失。严格 exactness 不需要时，普通量化仍更简单；需要 lossless contract 时不得让 draft cache 获得最终 token authority。

<!-- source-family:SF-2026-ARXIV-2605-17613 -->

## 模型改变状态形态时，生命周期也要改写

以上主干从普通 causal Transformer 的逐 token KV 出发。若模型以 segment/memory token 读取历史、以 recurrent matrix 汇总前缀，或允许双向去噪修改旧表示，缓存对象与“何时稳定”的判断就变了。下面是受模型契约约束的替代分支，不是给任意 checkpoint 打开同一 cache 开关；每条分支仍要回答保存什么、如何恢复、何时发布，以及何时回到原模型的完整计算。

### Segmented Execution 必须在训练与推理共享同一语义

<!-- semantic-body-binding:SF-TRAINING-INFERENCE-CONSISTENT-SEGMENTED-EXECUTION-FOR-LONG-CONTEXT-LLMS:start -->
完整序列训练让每个位置可通过 autograd 连接全部历史，最容易定义目标；长 Context 推理却常按 segment 增量执行并
复用旧 KV。若训练只把 segmentation 当内存技巧、推理才改变 forward boundary，模型学到的依赖与 runtime 实际
可写状态会错位。一个受限替代是让两阶段共享 segment-level forward semantics：当前 segment 可以读取更早 KV，
但 gradient 只穿过声明的近邻 segment，较老状态作为只读 cache 消费。

这把 segment size、mask、position、KV revision 和 gradient boundary 一起升级为 artifact identity。收益是训练图与
部署生命周期一致并限制反向状态量；代价是截断远程 credit assignment，segment policy 选择错误会损伤质量，且
forward 可读不等于历史状态可被修改。短序列或远程梯度至关重要时，完整 backprop 仍是正确基线；证据只支持作者
模型与长度合同，不能推出任意长上下文都可无损截断。
<!-- semantic-body-binding:SF-TRAINING-INFERENCE-CONSISTENT-SEGMENTED-EXECUTION-FOR-LONG-CONTEXT-LLMS:end -->

### 先形成可读压缩状态，再回收原步骤 KV

共享 segmented execution 保证训练与推理如何读取历史一致，但未回答能否丢弃历史原 token。若模型已经联合训练一个步骤级压缩接口，可以先在步骤内部保留完整因果状态，结束时用 memory tokens 读出该步骤，再让下一步骤只读取 prompt、历次 memory 与 boundary。与之并行的 foresight tokens 通过未来位移 position IDs 提出候选，其 hidden states 对未来主路径不可见，主 token 与 memory 也绕过它们；runtime 先验证候选并完成当前步骤，再生成 memory/boundary，最后逐出原步骤 KV。预测、压缩与回收因此共享 mask、position 和 boundary identity，而不能各自作为独立开关。

这不是普通 checkpoint 的免训练插件，也不等价于原 full-context 模型的无损状态：exact verification 只针对这个经训练的压缩模型。累积历史仍保留每个步骤的 memory/boundary，增长变慢而非恒定内存。`arXiv:2604.14889v1` 的 MemoSight 在 Qwen2.5-7B/Llama-3.1-8B 上给出这条受限路径；16× 压缩会损伤质量，传统 MTP 在部分任务更优，表中 Peak 是 context token 数而非全进程显存。联合训练、额外 memory 读出与信息损失是代价；不同训练长度/配置、greedy output cap 下的结果不证明并发 SLO。压缩边界不可靠、历史细节不可丢弃或未具备对应训练 artifact 时，完整 KV 或更温和压缩仍成立；候选接受算法交给第48章，不由 cache 回收策略接管。

<!-- source-family:SF-2026-ARXIV-2604-14889 -->

压缩读出还可以随未压缩 teacher 的 RL 学习共同训练，而不先额外采一批专门轨迹：每隔固定生成步插入可学习 beacon，以它的 KV 承载这段历史，再逐出被压缩的原 KV；训练时用 attention mask 模拟同一读取边界，student 以 teacher 当步冻结的 token 分布蒸馏，复用其已有 rollout。[Breadcrumbs 的受限推理实验](https://arxiv.org/html/2510.13797v1)支持这条数据复用接口，却不是零训练成本或恒定内存，beacon 仍随序列增长，完整原 KV 的条件分布也未无损保留。同 cache cap 下能生成更多步的收益，不能与同生成步数下的质量保持混算；原实验中后者仍低于 teacher，依赖前序中间量的线性方程任务尤其退步。Teacher logits、student 前反向、额外 beacon 和全部生成步均须计费，mask、压缩间隔、位置与checkpoint共同版本化；中间推导不可丢或质量预算失配时，保留完整 KV、更温和压缩与独立回归，不让较低 cache 占用批准等质加速或并发 SLO。

<!-- source-family:SF-2025-ARXIV-2510-13797 -->

保留原 KV 的稀疏分支也可以先改变后训练看到的历史，而不新增一个压缩读出器：逐步累计仍存 token 的 attention 重要性并衰减旧分数，按预算删除后，就用实际可读的稀疏历史继续 rollout；更新时重放这些 eviction masks，使任务反馈作用于真正部署的 compressed policy。这里跨步统计只覆盖尚未删除的记录，不能复活已驱逐信息，后训练也不把它变回原 full-context policy。<!-- source-family:SF-2025-ARXIV-2512-00504 -->

[G-KV 的受限推理对照](https://arxiv.org/html/2512.00504v1#S6)支持这种训练—读取支持对齐，而不证明任意预算无损。RL 与蒸馏的训练步数不同，原质量差额不能全部归于优化类型；只在正确回答中计算的保留比例，也不是全部请求的容量收益。应共同保存模型/预算、实际 masks、logical positions、旧概率与截断轨迹处理，分验原任务、长依赖和完整生成；全部 attention 统计/选择、gather、rollout/后训练与独立回归都付费。小预算、历史证据或净费用不合时，保更宽读取、FullKV/offload与原模型，不由更高最大 batch 吞吐签发相同并发 SLO 或丢失信息已恢复。

稀疏读取也可以先把训练算子本身改成exact top-k，而不只在已训练dense模型上近似找邻居。[受限native top-k对照](https://arxiv.org/html/2512.03494v1#S2)在同一SFT语料下比较稀疏与dense训练，再单独改变部署selector对exact集合的重合率；它区分训练适配、检索fidelity和最终任务质量。每head的exact top-k只是该query下的attention排序，不是真实关键语义标签；同大小集合overlap较高也不保证回答正确，attention熵更低不等任务不确定性消失。预计算完整scores/masks、训练、CPU搬运与实际index/gather均付费，1%保留率不能直接签净加速；短长度训练对照和长长度decode、不同规模模型与修正RoPE的indexer不能拼成规模唯一因果。Mask/位置、selector与checkpoint应共同绑定，分布或质量失配时扩大读取、恢复FullKV/原attention，不由native名称批准无损稀疏或Serving SLO。<!-- source-family:SF-2025-ARXIV-2512-03494 -->

### Linear Attention 的状态不是 Transformer KV 的同义词

Transformer KV 随序列增长并按 token/page 管理；linear attention 往往维护 recurrent summary state，瓶颈会转成状态更新、host/device placement 与 IO pipeline。IO-aware buffer 应把 state version、读写依赖、prefetch/evict 与 compute overlap 绑定，不能机械复用 token-KV 的 paging 假设。

收益是减少 recurrent-state 搬运阻塞；代价是 buffer 一致性、额外内存、错误预取和模型专用实现。状态较小、单设备可驻留或标准 Transformer serving 时，原有路径仍成立。exact-v1 只覆盖其披露 linear-attention 模型、硬件、state size 与 serving workload，不证明对标准 KV cache 或其他 recurrent architecture 的普适加速。

<!-- source-family:SF-2026-ARXIV-2605-19049 -->

Hybrid 模型还包含 position-indexed KV 与固定 recurrent state 两种缓存。多个 recurrent state 即使代数可组合，也可能破坏模型质量；复用合同必须分别定义 initializer、merge 与 reset，不能把 attention KV 的 concatenation 语义套给 recurrent state。

### Cache Object 从 Token KV 扩展到可组合 Transition

Tool 或 skill 的 prompt block 只有在组合不改变其语义边界时才能独立缓存。cache object 应绑定 block 内容、tool schema、position transform、前后依赖与 composition order；运行时先验证这些不变量，再复用对应 KV。简单按文本片段命中会把相同描述在不同工具目录或权限上下文中的状态误认等价。更细对象提高复用，却增加 key、验证和碎片化；组合频繁变化时回退完整 prefix 计算更安全。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19662 -->

前面讨论的 document packet 仍默认主要状态是可按位置重排的 K/V。Hybrid Attention 改变了这个前提：full-attention layer 保存
逐 token KV，而 linear/recurrent layer 通常把整个 prefix 折叠为固定大小 state。后者不能通过拼接 token cache
组合；若后段状态转移依赖进入该段的初始 state，只保存“从零开始运行后的结果”也不足以恢复正确顺序。

若一段对传入状态的作用是仿射的，且转移系数不随传入状态改变，可以把它保存为零状态输出与累计 transition operator：

```text
segment C → (zero-state result S_C|0, cumulative transition T_C)

compose C1 then C2:
S_C1C2|0 = T_C2 · S_C1|0 + S_C2|0
```

假设前段从零出发得到 3，后段从零出发得到 1。后段若执行 `s ↦ 2s + 1`，合起来得到 7；若执行 `s ↦ s + 1`，则得到 4。只查两个零状态输出分不清这两条路径。要继续接第三段，还得保存按执行顺序合成的 `T_C2 · T_C1`。如果换前段会改变后段内部的转移系数，就不能照搬原来的算子，要重算受影响的部分。

这把 cache object 从 token array 推进为带代数语义的 state transition。Hybrid stack 中稀疏存在的 full-attention
layer 仍可能需要在 segment boundary 重新计算有限 seam，以修复被 linear layer 隐藏的逐 token 中间状态；cold
miss 则可先并行计算相对独立的 segment，再按确定顺序提交 composition。

收益是让位置无关 prefix reuse 扩展到 recurrent state，代价是 transition operator 的存储与数值误差、composition
顺序、seam policy、architecture/layout identity 和 fallback 都成为正确性状态。简单 linear recurrence 或稳定 prefix
可使用这种组合；operator 不可分解、seam 误差不可控或 correctness 优先时仍应顺序 recompute。HYPIC 的单节点
作者实验只证明所测 hybrid model 与 segment contract 的可行性，不证明任意 linear-attention family 都可安全组合。

并非所有 recurrent transition 都能被压缩成稳定、可组合的 operator。此时最保守的旧方案是从 prefix 起点顺序
重算，正确性清楚，却会让 prefix cache 在 hybrid model 中失去主要价值。若 full-attention 层仍保留逐 token KV，
可以把它在 replay suffix 上产生的 output hidden states 一并缓存；命中 prefix 时，linear/recurrent group 不读取一个
并不存在的中间 checkpoint，而是从零状态消费这段 hidden-state suffix，重建 prefix 边界的 recurrent state。只有
重建完成后，Runtime 才用该 state 与 full-attention KV 继续未命中的 suffix 和 Decode。

这条 `Alternative Branch` 用额外 replay compute 与 hidden-state residency 换取“不保存每个 recurrent checkpoint”下的
任意 prefix 命中。较短 replay 降低 TTFT，却可能没有充分恢复历史信息；较长 replay 提高恢复质量，但逐渐退化为顺序
重算。Cache identity 因而至少绑定 model/revision、full-attention KV 与 output-hidden layout、replay ratio/window、
precision、position semantics 和质量门槛；验证失败时回退完整 prefill，而不是提交未经证明的 recurrent state。
Tail-Replay 的作者实验只覆盖三种披露的 hybrid models、LongBench/RULER、NVIDIA H100 与 8K/16K/32K 输入，不能把
其 5%～10% replay 比例或 TTFT 改善外推成通用配置。

<!-- source-family:SF-2026-ARXIV-2608-30310 -->

跨模型 handoff 又增加一种不同于同模型 prefix reuse 的问题：hybrid state manifest 必须同时包含 full-attention KV、recurrent matrix、有限 conv history 与初始化语义。两模型具有相同 persistent geometry，只让某些 state 可以提出直接 copy；KV 仍可能需要 learned translation，metadata 还要重新建立。应按 component 区分 copy、translate 与重建，再在目标模型上验证 continuation，而不能只迁 KV 或把形状相同当作功能相同。

这条路径增加配对状态、translator/correction 训练与双模型 artifact 耦合。[LatentPort 的必要对照](https://arxiv.org/html/2609.25053v1)将 matrix、conv 和初始化作为一个 package，不能把全部收益归因于 matrix；reconstruction proxy 也不等继续生成的质量。其 4K prefix、64 observed targets 和 teacher-forced KL 支持受限 handoff 改善，但 near-native 门槛未全部达到、16K 未运行，自由生成与任务成功尚未证明。state/layout、配对验证或误差预算不满足时，在目标模型重新 prefill 仍可靠，不能把小 correction 参数量说成整个交接成本。
<!-- source-family:SF-2026-ARXIV-2609-25053 -->

#### Sparse Recurrent Checkpoint 让 Partial Prefix Hit 变成可恢复状态

Hybrid / recurrent LLM 最容易实现的是 exact-match prefix cache，但它有一个结构性缺口：recurrent layer
把整个 prefix 折叠成固定大小状态，并不像 attention layer 那样保留逐 token KV；只缓存最终状态时，较短的
partial prefix hit 无法从中间恢复。每次从 prefix 起点重算虽然正确，却让 KV-centric cache 在 hybrid model
上失去大部分复用价值。

一个中间分支不是保存每个位置，而是在 prefix 轴上稀疏保存可精确恢复的 recurrent state。请求命中 overlap
depth `t` 时，Runtime 选择最近的 `c <= t` checkpoint，恢复 `c` 的 state，再只回放 `(c, t]` suffix；
full-attention layer 的 token KV 仍按各自 identity 管理。checkpoint placement 不应只用固定间隔猜测，而应把
观测到的 overlap-depth distribution 作为输入，在显式 memory budget 下选择一组位置，使期望 replay cost
与 checkpoint residency 达成可审计的 trade-off：

```text
model / tokenizer / recurrent-state layout identity
-> observed prefix-overlap-depth distribution
-> sparse exact-checkpoint placement under a memory budget
-> restore nearest checkpoint at hit time
-> replay only the missing suffix
-> continue Prefill / Decode or fall back to full recomputation
```

这条 `Alternative Branch` 不替代 dense per-token cache，而是用 recurrent-state residency、load cost 与 suffix
replay compute 交换部分前缀复用。exact output 的前提是 state extraction / restore 本身精确，并且 checkpoint
绑定 model、tokenizer、state layout 与 policy revision；请求分布漂移会让旧 placement 失效，checkpoint budget
过小会退化为长回放，过大又接近 dense residency。状态不可精确恢复、overlap 很弱或 hybrid layer identity
不一致时，必须回退 full recomputation / exact-match cache。

`arXiv:2605.05219v1` 给出 checkpoint placement 的 exact dynamic program，并在 QuALITY 与 System Prompts 的
overlap distribution 上报告 prototype Pareto frontier；这些结果不证明该 policy 能跨 workload、model、
continuous batching 或 production serving SLO 保持同样收益。<!-- source-family:SF-2026-ARXIV-2605-05219 -->

决定了从哪个状态恢复，还要决定哪些位置值得写入缓存、内存不足时先丢哪份。[Marconi 的在线分支](https://arxiv.org/html/2411.19379v1#S4)区分两种复用：只共享输入前缀时，处理第二条共享此前缀的请求才在分叉处保存状态，供后续请求复用；预计对话会追加上轮输出，则在当轮生成结束时保存状态。没有被保存的分叉不能凭更长的递推状态回滚得到；要恢复某个位置，仍需该位置的递推状态与匹配的 Attention KV。

淘汰时，可以把 KV 与递推状态的占用合算，再问每字节能省多少计算：如果父前缀仍驻留，子节点只记父节点之外减少的计算，不为同段重复记账。这个估计与最近使用时间一起决定淘汰，不是把估算的 FLOP 换成延迟保证。作者在受测混合模型和请求轨迹上观察到部分尾部改善，也有短请求反退；重用稀薄、缓存过紧或模型/到达分布改变时，简单的最近使用淘汰、少量精确保存点或原重算仍有价值。<!-- source-family:SF-2024-ARXIV-2411-19379 -->

改变 checkpoint 的间隔，是用重放计算换保存数量；改变静置 checkpoint 的表示，则是用恢复成本和精度换每份状态的字节数。[SGLang v0.5.14 的 Mamba checkpoint pool](https://github.com/sgl-project/sglang/blob/v0.5.14/python/sglang/srt/mem_cache/mamba_checkpoint_pool.py#L199-L259)在缓存时只把 temporal state 转为 INT8，卷积状态按原工作精度复制；命中时再解码到各请求的活跃工作池，递推内核继续使用原工作精度。这不等于逐 token 低精递推，也不等于命中后完全恢复原值；同一分支反复存取仍须验证误差。活跃并发决定工作池容量，热前缀数量决定保存池容量；索引、scale、解码和复制也都要计费。要求逐值一致或质量回归不过时，保原精度 checkpoint 或重新计算，不以更高命中率替代状态等价。

<!-- source-family:SF-2026-SGLANG-0-5-14-SSM-CHECKPOINT-POOL -->

精确命中 prefix 也未必备齐下一个 consumer 的输入：target 的 Attention KV 与 recurrent state 可以继续 Decode，但依赖 target 末位置 hidden state 的 drafter 仍可能缺少这一读出。若 recurrent page 按 bytes 与 Attention page 对齐，较大的 recurrent state 会形成粗 checkpoint 网格；为了重建末 hidden，Runtime 反而要从更早 checkpoint 回放一段已命中的 prefix。[Nemotron 3.5 报告的受限实现分支](https://arxiv.org/html/2610.38095v1#S5.SS3)在 speculative replay 边界附近额外保存一页 Mamba state，由 scheduler 与 cache manager 共同选择并发布有效 checkpoint，以额外 residency 换较短的 target 重算。约4K与16 tokens只是其模型/page及细粒度匹配单元的示例，不是通用 replay 配置；checkpoint 必须与实际 prefix、模型和 state layout 对齐，未备齐 consumer 所需状态时应重算或停用该复用路径，不能把 KV 命中率当作 drafter 零计算或端到端加速保证。
<!-- source-family:SF-2026-ARXIV-2610-38095 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-35263:start -->
一个 stage 找到 checkpoint，不能直接授整条 pipeline 复用：其它 stage 可能已淘汰相应 recurrent state，attention 与 recurrent 层的可恢复边界也未必相同。此时应先求所有 stage 与 cache 类型共同可用的 prefix endpoint；hint 只缩小查找，实际 tree walk 和 lease 才保护已确认状态。降低 endpoint 时先取得较早 state 再释放较晚 state，同时为变长的未缓存 suffix 更新容量预留。每个 stage 都成功提交同一 endpoint 的 backing 后才发布统一 chunk schedule，实际 blocks 在本stage执行前materialize；租约一直保持到sequence取得引用，避免 admission 与执行间的淘汰空隙。

保护 prefix 还不够：若请求把全池 pin 住却没有 suffix 空间，复用会制造容量互锁。因此 backing 要包含可回收 victim 和必要 host destination；victim被另一请求认领时先找替代容量，再发布修订，失败按 escrow→lease 顺序清理。该路径增加 mutex、分布式确认、引用/替换与等待headroom，容量commit不等于持久事务或故障恢复认证。[WavePP v1 §4–6](https://arxiv.org/html/2609.35263v1) 支持把准备与GPU执行重叠，但其有限PP/长输入配置仍有低并发和p95退步，吞吐含cached input也不是实际计算消失。低复用、容量紧或stage偏斜无法修复时，保留同步准备、较小admission与完整重算；wave预算/公平性仍由[调度](./56-inference-scheduling.md)验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-35263:end -->

另一条 `Alternative Branch` 不沿 prefix 轴选择 checkpoint，而是从 recurrent/hybrid model 的权重估计每个
head/channel 的 retention horizon，只持久化长记忆 state units。省略单元可以在命中时 zero-fill，或用 bounded
suffix replay 刷新；质量门槛失败则恢复完整 state。逻辑保留率不能直接当物理容量收益：ragged units 分布到 TP
ranks 后，最大可服务 batch 受最重 rank 限制，layout 与 placement 必须按 rank balance 后的实际 bytes 验收。

这条分支以离线 profiling、ragged layout 和近似恢复换取 state residency，不能替代 exact checkpoint。现有结果只
覆盖披露的 hybrid architectures 与 TP8；no-replay 和 replay 都依赖模型结构，也没有证明 weight-derived horizon
能跨 checkpoint、并行度和 workload 复用。

<!-- source-family:SF-2026-ARXIV-2608-30386 -->

#### Group 输入锚点与旧 State Checkpoint 是不同对象

前面的稀疏 exact checkpoint 必须从真实旧 state 回放缺失区间；另一条近似分支不保存那个 state，而在每组连续 linear layers 的入口保留近期 hidden-input anchors。若该模型的 recurrent 更新能逐渐遗忘远处历史，Runtime 可以从短输入尾部重建近似边界状态，各 linear group 独立 replay，full-attention 层继续使用已有 KV。它与按 retention horizon 省略 state units 的方法也不同：主要缓存对象变成 group input，replay budget 必须绑定模型与质量条件，不适用于缺少有效衰减的任意 recurrent 架构。

Anchor sidecar 可跟随 prefix tree 的 admission／eviction，却应区分物理放置与发布时点：只有页写完且传输完成的 anchors 才可被命中，消费者还须等待相应 replay stream；缺页、未发布或 hook 不支持时回完整 prefill，现成 live state 则不必再近似重建。[SuffixReplay v1 §4–7](https://arxiv.org/html/2609.33477v1)的配对任务分数不证明 token 或 state 等价，某些质量项与同步 exact-hit 性能仍退步，CUDA graphs、pool 及额外 headroom 也占成本。需要精确 continuation、质量预算失败或 replay 不划算时，保留 exact checkpoint／完整重算，不把近似恢复授为撤销历史的能力。

<!-- source-family:SF-2026-ARXIV-2609-33477 -->

窗口左端过期时，还可以保存每块的状态变换，而不只保旧checkpoint或近期输入。若层内更新的系数仅由本层输入决定，连续更新可合成为有序affine map；从固定prefix anchor只组合保留块，就移除过期块在该层recorded updates中的直接贡献。Segment tree缓存区间composition以少量变换重建，但append也要更新祖先，矩阵乘、树内存与数值误差仍付费。

[Spool的有限hybrid-VLM对照](https://arxiv.org/html/2611.23228v1#S3)强调层内重放精确不等全网重新编码：保留块的系数可能已含前层旧history，删去transition没有删除这些间接影响。Flat的所测KL不授任意时间误差界；树额外占GiB，online少丢问题的质量收益也不同于offline表示保真。窗口/块身份、固定anchor与系数版本须共同绑定，KV尾填充另保token位置/mask，RoPE平移则须所有旧key与新query共同变换。完整prefill、维护/复制和生成质量仍计费；遗忘义务更强、误差或净预算不合时保完整窗口重算/已验checkpoint，不由affine组合批准全模型exact遗忘和无限在线稳定。<!-- source-family:SF-2026-ARXIV-2611-23228 -->

#### Video Ingestion State 与 Decode KV 是两个不同 Cache Object

逐帧保留全部 visual KV，在视频较短、质量优先或内存足够时最容易保证每个 frame token 可被生成阶段访问；长视频让
prefill 随 frame 数增长后，单一 cache 要么线性膨胀，要么在统一压缩时同时损伤跨帧建图与回答细节。条件分支在 ingestion
阶段维护固定容量、importance-based recurrent construction state，并为最终 generation 保留另一份 detailed decode cache：
前者拥有跨帧状态更新，后者拥有 token-level 解码访问；两者共同绑定 model、frame transform、virtual sequence length、
RoPE/position policy、compression revision 与 generation boundary，不能被一个模糊的“video cache”标识覆盖。

双状态把长视频 prefill 的增长压到更可控范围，并允许较大 backbone，却新增 state selector、丢帧/错选、position drift、
两份 cache 的一致性与固定成本；在短视频上构造 recurrent state 可能比直接 FullKV 更贵。Runtime 应先测 break-even，校验
cache building 与 generation 使用同一位置语义，并在 selector 不稳定、任务需要逐帧精确 lookup 或质量 gate 失败时回退
FullKV/滑窗。`arXiv:2605.31598v1` 的 §3 与 §4 只支持 StateKV 在披露 long-video VLM、长度和 benchmark 下的双状态
construction、RoPE consistency 与 scaling 结果；§5 不证明线性 prefill 等于无损理解，也不支持跨模型、并发或生产 SLO 外推。

<!-- source-family:SF-2026-ARXIV-2605-31598 -->

同一视频的 follow-up 与新视频的 first pass 还必须分开计量。前者可以复用已经完成的 vision tower state 与兼容的
persistent KV，省掉的阶段较长；后者尚无历史状态，只能在 vision tower 内做 frame pruning 或 skip，端到端收益
受该阶段原始占比限制。把两者合并成一个“anti-recomputation speedup”会同时混淆 cache hit 与新输入剪枝：

```text
same-video follow-up → validate video/model/position identity → reuse persistent state
fresh-video first pass → prune frames before vision compute → rebuild generation state
```

两条路径都要分别报告 vision、prefill、decode 与端到端延迟，并以 paired quality/drift gate 验收。收益不能跨阶段
相乘，aggregate accuracy 也可能漏掉稀有时序事件。若视频 identity、frame transform、position policy 或 model
revision 不匹配，follow-up 必须重新摄取；若 pruning selector 不稳定，则回退完整 vision processing。现有证据只
支持受测 Qwen/Gemma、VideoMME/MVBench/TOMATO 与披露预处理条件，不构成生产并发或 tail-SLO 保证。

<!-- source-family:SF-2026-ARXIV-2605-03351 -->

### Recurrent State 也需要写回与回滚协议

固定大小的 recurrent state 不等于零维护成本：若每个 token 都全量写回大状态，memory traffic 仍会主导。可以把状态表示成 dense base 加 bounded update log，周期性 merge 才物化完整版本；这减少常态写回，却引入 merge debt、数值漂移和 crash recovery。merge interval 越长，吞吐潜力越大，恢复与稳定风险也越高。

Base version、log prefix、merge generation 与读快照必须共同标识 authoritative state；序列短、state 小或 crash recovery 优先时，逐步物化仍更简单。`arXiv:2608.15533v1` 只在作者模型和实现上支持 DeltaLog 的 operating point，不证明任意 recurrent architecture 都能隐藏 merge burst。

<!-- source-family:SF-2026-ARXIV-2608-15533 -->

当递推能展开为旧 checkpoint 加近期输入贡献时，buffer 还可以保存这些输入而非每个 draft 的完整 state：常态仅计算 output，周期 flush 才物化 checkpoint。验证先追加 tentative inputs，acceptance 后推进 committed cursor；被拒绝的尾部覆盖即可，而 flush 只能折叠已经提交的输入。这样把 speculative rollback 从全 state snapshot 改为 buffer 边界操作，但窗口越长，输入 replay 计算与缓存读取也越多。该分支依赖具体递推可展开，不是任意 recurrent model 的免费回滚。<!-- source-family:SF-2026-ARXIV-2610-13778 -->

output 与未来递推不必消费同一精度的 checkpoint：低精副本只供常态读取，高精版本负责 flush，避免低精舍入再次流入后续更新；当前 output 的读误差和高精路径误差仍存在。对 Delta-rule 更新，若近期 correction 曾从低精状态计算，flush 还须用保留的原始输入在高精状态上重算，不能只换 checkpoint dtype。[ReplaySSM 的单 GPU hybrid 模型实验](https://arxiv.org/html/2610.13778v1)支持此机制，不建立 TP 或所有架构保证；state 小、batch 低或 replay 代价高时，逐步物化仍成立。

应用层 abort 也不能只删除 transcript。若 serving 层仍保留由已撤销 token 构造的 KV 或 recurrent update，下一次生成会读取“逻辑上不存在”的状态。rollback 必须原子恢复 committed transcript version、cache construction identity 与状态 HEAD；无法保证时应丢弃缓存并重新 prefill。无 retained cache 的短会话仍可使用简单文本回滚。

同一 token prefix 配上不同 cache state 的受控实验说明 transcript equality 不是 state equality；commit cursor 还应绑定 prefix hash 与 branch identity。`arXiv:2608.15939v1` 只证明作者 runtime 中的 rollback-consistency failure，不证明所有 engine 都以相同路径泄漏 stale state。

<!-- source-family:SF-2026-ARXIV-2608-15939 -->

对量化 KV，删除逻辑尾巴和恢复分支前的历史使用的是不同参照。若试草稿期间触发 flush，旧的 packed 历史也可能随 residual 与新 token 被重新编码。随后只裁切可见长度，会得到**当前编码的较短视图**，不一定得到原有编码。即使两条操作路径的重编码次数一样，复制或选取行也可能改变同一量化组内的成员，进而改变比例和舍入。[量化 KV 维护实验](https://arxiv.org/html/2611.30720v1#S4)在给定 HQQ/Quanto 配置中分别验证当前前缀和真实历史恢复，前者修好仍可在后者看到下一 token logits 的差异；未 flush 的裁切和带全部字段的 checkpoint 在所测条件下能恢复，不能由此估计常见失败率或声称所有 token 都改变。

没有重写历史的实现仍可只退游标。允许在拒绝前改写历史时，应保留分支前的码、scale 等量化元数据、残留缓冲、行映射及逻辑 view，或者重新 Prefill；别拿「当前可见 K/V 恰是这个 state 的前缀」替代「恢复到进入分支之前」。这增加快照、写放大和恢复成本，是否值得要在该 codec、实际消费者和有无 flush 的对照中验收。<!-- source-family:SF-2026-ARXIV-2611-30720 -->

### 改变执行深度也必须补齐未来可读状态

Token-level early exit 也会触碰 KV 完整性。某个历史 token 跳过中间层后，未来 tokens 在这些层就缺少它的 K/V；
只比较减少的 FLOPs 会遗漏这个 state dependency。可选分支包括 mask、退出后 recompute、state propagation，
以及让 token 沿 lightweight exit path 继续生成每层 KV：

```text
token chooses reduced compute path
→ every future-consumed layer still receives typed K/V state
→ controller records phase / threshold / actual exit depth
→ scheduler and cache preserve layer-token identity
```

River-LLM 的 Exit River 是最后一类的实验性实例，并在作者的 1B/8B、A40、batch-1 contract 下报告收益；它
没有 production engine、continuous batching、TP 或 tail-SLO 证据。旁路层增加参数、memory、threshold 与 batch
coupling，早退还可能累积语义误差。Fixed depth 在 kernel simplicity、稳定 latency 或 KV correctness 优先时继续
成立；任何 early-exit runtime 都必须先证明 cache state 完整，再谈算力节省。

还可以缩短 token 的交付路径，却不省掉较深层的 forward。[EE-LLM 的流水分支](https://arxiv.org/html/2312.04916v1#S5.SS2)从浅层出口选出下一个 token 并发回前段；当前 token 继续运行完整后段，为未来的查询补齐逐层 KV。这样能重叠的是当前 token 的深层工作与下一个 token 的浅层工作；下一 token 到达需要前序 KV 的层时，仍必须等正确版本就绪。浅层选出的 token 也没有被深层重新采样。若瓶颈移到传递、尾层排队或质量回归，固定深度或有验证的重算仍应保留；不由早交付宣称算力减少或深浅输出同分布。<!-- source-family:SF-2023-ARXIV-2312-04916 -->

### 双向更新会撤销“共享 Prefix 永远不可变”的前提

<!-- source-family:SF-2026-ARXIV-2606-07571 -->

普通自回归解码里，已经完成 Prefill 的共享 prefix 不再被后续 token 改写，因此跨请求复用一份 KV 是合理的；除核对模型、适配器、前缀 token、位置与布局外，还要确认构造时的可见历史和计算语义一致，且当前请求有权读取这份已就绪的状态。若某类生成过程允许当前 block 反向影响先前 block，旧 prefix 的隐藏状态便不再是 immutable state：复用整段旧 KV 会把已经失效的表示继续交给后续层。

每步全量重算可以恢复正确性，但会重复处理没有变化的部分。若能确定依赖边界，就可按生成深度划定刷新范围（refresh frontier）：已经不再受双向依赖影响的层仍可复用，依赖范围内的层重算并生成新 KV，cache metadata 同时记录 block version 与有效 layer interval。它用额外重算、版本状态和 batch 分歧换回部分复用；frontier 判错会产生 silent stale state，而全量重算在短序列、刷新范围接近全层或 correctness 优先时仍更合适。现有证据只支持披露的双向/扩散式语言模型路径，不证明普通 causal decoder 需要这一机制。

也可以在定义 Attention mask 时就不引入跨轮的反向依赖。[ISM v1 §3.1、§3.4](https://arxiv.org/pdf/2408.00539v1)只在同一轮的用户问题内部开放双向读取，答案仍逐 token 因果生成。问题完整到达后，运行时在旧历史 KV 上计算整段新问题，追加它的 KV，再开始生成答案；后续轮次没有能改写已结束轮次 KV 的边。相反，在整段历史上开放双向读取的 prefix LM 加入新问题后，旧位置也可能看到它，不能直接拼接缓存。这是以轮次为提交边界，不是普通 Prefix Cache 的开关：同一问题还在流式追加或被编辑时，其块内 KV 还未稳定；模型、mask、位置和历史身份仍须一致。需要整段历史双向交互时，应保留重算；需要输入边到边算时，普通 causal mask 更自然。原文的微调与对话对照只支持该设置下的行为，不保证任意模型质量或服务时延。<!-- source-family:SF-2024-ARXIV-2408-00539 -->

缓存何时刷新之外，还要决定有限prompt预算由谁分配。双向去噪中可让初步mask位置的query给prompt attention投票，再按离线层重要度与head的prompt偏好分配保留量，而不是照搬AR末尾prompt-query分数。[MaskKV的受限对照](https://arxiv.org/html/2510.09309v1)支持这条选择分支，却不让初步attention权重成为因果token重要性或全去噪过程的最优淘汰证明。先完整forward再在线分预算，不能回收已发生的峰值；离线校准允许逐层及时淘汰，但profile迁移与后续refresh仍是近似条件。层/head、mask-query人口、预算单位、refresh时钟和实际cache布局须绑定；单位置投影、prompt输出排除与淘汰的联合加速也须分别计账。校准、首轮attention、排序/gather及稀疏执行都付费，摘要等任务仍有质量退步；分布、质量或真实峰值不合时，保留更大cache、较频繁刷新或完整重算，不从平均保留质量和联合倍率批准无损或服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-09309 -->

另一类 block-wise 扩散生成保持历史 prefix KV 不变，只更新当前 block。这里也不能把“KV 未变”推成“attention 输出未变”：输出仍依赖当前 query。若相邻去噪步骤只有少量 query 显著变化，可对低漂移 query 缓存其 prefix-attention 输出和 log-sum-exp，对 active query 重新选取稀疏 prefix，再与当前 block 的 dense attention 用共同归一化合并。缓存因此成为 query 条件下的派生状态，必须记录 prefix、层/head、query 版本与刷新规则；online-softmax 的分块合并原理仍由第14章解释，当前章节负责其缓存有效性，而不是再推导一次 attention。<!-- source-family:SF-2026-ARXIV-2604-12056 -->

这条近似分支改变了实际读取集合：每个 active query 选 k 条，并不意味着 kernel 只读取 k 条；应测 active-query 索引的 union、gather 和排序成本，而不是把逻辑稀疏率当显存带宽收益。低漂移也不是语义不变证明，首次 dense 计算、每 head 的输出/normalizer 状态及选择开销都要入账。[作者的 Trado/SDAR 对照](https://arxiv.org/html/2604.12056v1)限定 block16/32、batch1 和 A6000/RTX5090 的 attention 微基准，部分任务替代方案更好，短 prefix 的复用又可能不抵首轮开销；其完整 block union 的普遍上界缺少成立条件，不作为保证采用。质量不能保持、query 突变或实际读取 union 接近全量时，应刷新或回退 dense；这不是跨 query 的 exact KV 命中，也不证明端到端生成或生产 SLO 加速。

历史固定时，还可只复用“读哪些地址”，而不复用旧attention输出。每个block用seed query共同选择一份有保护区和预算的page plan，后续去噪用当前query与当前block KV重新算attention，并在同一softmax下合并。低优先历史仍保留exact KV、之后的block可重新寻址，使storage lifetime与read-plan lifetime分开；plan cap只管合格旧页，保护区、近期与恢复页仍要另计，不能把一个局部cap称为总带宽上限。

[受限RISA对照](https://arxiv.org/html/2611.22191v1#S4)以额外GPU驻留、metadata和selection换少读，而非减少KV容量；seed和full-prefix finalization仍随历史增长。复用计划省去重复选页开销，恢复旧页则改善所测读预算下的近似误差，两项收益应分别核验；exact storage也不使稀疏轨迹dense等价。固定dense轨迹计时不等自然任务端到端，超模型配置window的测速不授质量，摘要与正文的32K attention倍率冲突亦不采用。Query变化大、预算/质量或净费用不合时，重选plan、增大读集或回dense；query-output缓存仍是另一条有漂移门槛的分支。<!-- source-family:SF-2026-ARXIV-2611-22191 -->

窗口式双向去噪还要区分“token 已揭示”和“其 KV 已稳定”。可以把当前区域拆成仍需更新的 active window、保留较近上下文的 buffer，以及被裁掉的远场；跨 phase 滑动窗口时刷新状态，phase 内再复用满足稳定性条件的 KV。刚揭示的 token 仍可能被后续去噪更新影响，因此不能立即冻结它的 KV；不再需要它的输出 logits，也不等于可以停止它的表示更新。这补充的是缓存的生命周期，而非 causal prefix 的不可变保证。

刷新过早会把新揭示 token 的暂态冻结，过晚则吞掉复用收益；buffer 太短或远场裁剪过多还会失去任务需要的上下文。[Window-Diffusion v1 §3–5](https://arxiv.org/html/2601.20332v1)在 Dream/LLaDA、FP32 A6000 上给出这条条件分支，短窗口裁剪在代码任务有明显质量退步，因此刷新间隔、窗口/缓冲长度必须与质量验收一起选择，失败时回退更大窗口或全量重算。其 adaptive EOS 的巨大比值还混有固定最大长度与实际提前结束的工作量差异，不是固定生成长度的通用加速保证。

<!-- source-family:SF-2026-ARXIV-2601-20332 -->

Diffusion LM 的周期性全序列重算与局部 token 更新又改变了 KV 生命周期。Group-level spatial locality、跨层一致性与 predictive prefetch 可以把 offload 管理由 token 索引提升为层级 group plan，但必须同时记录 refresh generation 与 staleness correction；作者结果限 LLaDA/UltraLLaDA、A100/RTX 4090 和指定 KV budget，不能把 LongBench/RULER 分数或吞吐外推到普通 causal decoder。普通 AR 模型或短上下文仍应保留成熟的 page-level KV 路径。

<!-- source-family:arxiv:2609.17983v1 -->
<!-- source-family:arxiv:2609.17652v1 -->
<!-- source-family:arxiv:2609.17573v1 -->

<!-- source-family:SF-2026-ARXIV-2603-05353 -->

## 把近似收益收束为可验证的状态合同

前面的分支分别改变了保留集合、表示精度、物理位置或状态更新规则。最后要把它们重新收束到同一条验收链：身份匹配与引用安全是读取的前提，近似误差门决定是否允许走近似路径，任务及证据评价决定这条路径对声明 workload 是否有用。前两者不能替代第三者；平均任务分数也不能反过来证明某个 cache revision 合法。

实现这一合同不能只换 attention kernel。以按 head 淘汰 KV 为例，写入时要登记可追踪的位置，读取前要选出可消费的条目，计算后才能用观察量更新策略；打上淘汰标志也不代表 allocator 已经可以复用原物理块。[KVCC 的受限编译路径](https://arxiv.org/html/2612.16243v1#S3)把策略描述里的读写依赖映射到 prefill 前、KV 写入、attention 消费和 forward 之后的钩子，并让运行时与缓存布局、回收路径协调。这样可以减少为每种策略维护独立引擎分支的工作，但并未消除版本耦合：部分路径运行时替换引擎方法，换引擎版本仍须测调用时序、在途读者和释放条件。钩子不全或时序不能核实时，保留已验证的原生路径；同一策略的论文精度或节省不能证明移植后的缓存安全。<!-- source-family:SF-2026-ARXIV-2612-16243 -->

### 压缩率不是常数：Response Spectrum 决定风险下界

经验曲线常把某个模型在某个 benchmark 上的 `compression ratio` 写成方法属性，但相同预算面对不同 Context 与
未来 Query 时风险并不相同。把每个 K/V 对视为对 attention numerator 与 denominator 的 response profile 后，
压缩可以理解为：用至多 `K` 个带权代表近似完整 Context measure，同时控制这些 response 的整体偏移。

这给出一个比“平均重建误差”更有解释力的边界：response covariance 的谱若快速衰减，少量代表可能覆盖主要响应
方向；若谱尾部平坦，或 workload 接近 lookup——任意历史位置都可能被未来 Query 精确点名——那么任何稀疏摘要
都可能需要接近完整 support。Query-aware compressor 可以利用已知 query family 获得更紧边界，query-agnostic
路径更通用却更保守；两者都不能把最终 token 语义等同于局部 attention error。

这里还要区分 deployment visibility：one-shot request-owned cache 可以在压缩前看见当前 query；shared prefix 或
可复用 cache 必须在未来 query 未知时 commit。两类协议回答不同问题，不能把同一 ranking 直接迁移。第 66 章负责
冻结 visibility、backend、tokenizer 与 implementation revision 的评估合同，本章只负责相应 cache lifecycle。

看不见未来 query 时，仍可在驱逐分数中保留一部分模型的查询统计。用历史 attention weights 排序有直接的消费信号，但若 fused attention 不暴露整张权重图，评分会反过来约束计算接口。另一条分支离线校准各层各头常见的 query 方向，运行时只对 key 作投影，再据此提议保留集合。[Q-Filters 的受限 v1](https://arxiv.org/html/2503.02812v1#S3)近似的是有假设的平均未归一化 logit，不是某个未来 query 的 softmax 排名；平均检索分数改善也可以与问答子项退步并存。模型或请求分布变化时要重新验证评分，把校准、选集、搬移及实际 page 释放都计入预算；不需要 attention map 不等于兼容任意缓存布局，更不等于净提速。若当前 query 已知且重要，可用 query-aware 选择；若风险或收益无法验证，保留近期窗口与必要锚点、提高预算，或回到 FullKV。<!-- source-family:SF-2025-ARXIV-2503-02812 -->

因此压缩控制器应把谱形、query scope、预算和允许风险绑定为同一 policy identity，并在低可压缩性时 abstain、
提升预算或回到 FullKV。理论下界解释了为什么没有 workload-independent 的安全固定压缩率；它不替代真实模型、
生成长度、并发和 SLO 下的回归。短 Context、adversarial lookup、高风险生成或无法可靠估计 response geometry 时，
FullKV 不是落后方案，而是满足风险下界的必要基线。

### Online KV Compression 也受查询侧信息的率失真下界约束

逐步压缩 KV 时，decoder 并非只看到压缩码，还会看到下一步 query 与已经生成的 filtration；因此问题更接近 sequential Wyner–Ziv coding，而不是静态 tensor quantization。这个视角把可达压缩率、允许的 attention distortion 与 query side information 绑定，说明某些 suffix-only 或 heavy-hitter policy 只能在特定敏感度条件下成立。收益是为 heuristic 提供边界，代价是理论假设难覆盖真实多层 attention 与在线调度；部署仍需实测 risk gate。现有结论受架构、收敛率和 heavy-hitter 假设限制，不能给出所有模型的统一压缩比。

<!-- source-family:SF-2026-ARXIV-2605-25085 -->

### 压缩、漂移与驱逐都需要可检验的误差预算

统一比例压缩实现最简单，却忽略不同层、位置与迭代阶段对误差的敏感度。低秩 KV 可把预算联合分给主子空间与 rotated residual；looped/diffusion runtime 还要在多次迭代间校准 cache drift，只在误差界内提交旧状态。收益是更高压缩或更多复用，代价是在线估计、额外 metadata、特殊 kernel 与校准漂移；预算或 estimator 失效时必须回退 FullCache/重算。

双向去噪的量化校准还须先分开两份误差：对照完整重算得到reuse drift，再量同一state的QDQ差；代数可加不表示两者统计独立，也不使最小QDQ自动得到最好生成。[受限dLLM-KV分支](https://arxiv.org/html/2610.39853v1#S3)离线沿合法reveal轨迹用TRACE对当前state作min-cost-flow可行分配迭代，再按model/mode/layer/bit编译离散policy，在线只用block-init可见信息选择，不能偷偷继承全轨迹oracle或全局最优。Top-p K保高精度并从低位min/max估计中排除，V走普通QDQ，不删token；4.77/4.60有效K位数非精确4bit、全部resident内存或fusedkernel吞吐。八trace校准/局部高win率不授统计迁移，完整per-layer配置仍有披露缺额，LLaDA dual在HumanEval等任务有反侧，不拼不同精度预算。轨迹重算/筛policy、索引/metadata、QDQ与kernel集成和真实质量回归全费，论文bit/质量结果不证实机SLO；轨迹、mode或误差预算失配时保高精度FullCache/重算，重做目标runtime校准，不把AR不可变prefix证书直接搬到双向暂态。<!-- source-family:SF-2026-ARXIV-2610-39853 -->

Eviction policy 同样不能只返回一个启发式重要度。随机化设计可为保留集合生成误差 certificate，使 admission owner 在质量预算内决定驱逐；certificate 只覆盖假设下的估计误差，不证明下游任务正确。query visibility、结构角色、模型 revision、precision 与 cache layout 都属于 identity，跨任一边界时证书和 calibration 一并失效。

这些方法不是线性替代：短 Context、低并发或 correctness 优先时完整 KV 最可靠；长 Context 且带宽/容量成为瓶颈时，joint rank-residual、cross-loop reuse 与 certified eviction 才值得付出控制成本。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20868:start -->
量化 KV 还可以采用 tiered certified path：GPU 常驻 INT8 key / INT4 value 负责 fast path，system RAM 保留 FP16
原件；运行时根据误差证书决定接受近似 attention，或确定性回读高精度状态。这把“压缩后永远使用”改成可逐次
回退的 proposal / commit，但付出双份存储、PCIe 传输、证书计算和更复杂的 tail latency。作者系统结果不覆盖
所有模型、长度与并发；证书假设、RAM residency 或 SLO 不成立时，应直接使用更高精度 GPU KV 或重算。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20868:end -->

<!-- source-family:SF-2026-ARXIV-2607-12550 -->
<!-- source-family:SF-2026-ARXIV-2607-14107 -->
<!-- source-family:SF-2026-ARXIV-2607-15456 -->
<!-- source-family:SF-2026-ARXIV-2607-21475 -->

### 从离线平均质量到运行时风险门

离线 benchmark 可以给出某个 quantization recipe 的平均质量，却不能回答“当前 request、当前 layer/head/step 是否正在越过风险边界”。固定低精度策略因此是 open loop：即使局部误差在 autoregressive feedback 中累积，serving runtime 也没有信号可以暂停压缩、恢复高精度或调整 policy。

运行时闭环需要一个比原 attention 更便宜、又有明确 soundness boundary 的 risk meter：

```text
exact/compressed state difference witness
→ per layer / head / step attention-distortion bound
→ compare with request-level risk budget
→ keep compressed, promote precision, recall or fall back
→ record certificate saturation and actual quality evidence
```

Deterministic worst-case bound 可以覆盖更广的 black-box quantizer 和 adaptive query，却可能过于保守而始终拒绝压缩；在明确随机化假设和 request-level failure budget 下，probabilistic certificate 可以更紧，但不能外推到自适应 query 或未满足假设的 quantizer。Meter 饱和也不是“风险已经发生”，而是当前证据无法授权压缩。

这一分支用额外统计、proof/kernel contract、threshold calibration 和 fallback bandwidth 换取 request-local observability。它没有证明局部 attention bound 能完整预测最终语义质量，也不能把作者在特定模型、context 和 benchmark 上的恢复结果外推成生产常数。对质量容忍稳定、短 context 或证书开销高于节省的 workload，离线校准的固定精度仍然合理；高风险、长输出或动态分布场景则更需要 runtime gate。

### 每次读取前必须满足的状态不变量

读取 cache 前至少保证：

- 核对请求的下一逻辑位置与各层保留行的原始位置。只有从 0 开始连续保留全部历史时，才可直接拿历史行数当下一位置。前面 8 行只保留 0、2、4、6，下一位置仍是 8，不是 4。
- 请求获准读取这些块，块的前缀、层号、版本与可见范围匹配，不把裁剪过的缓存当作完整历史。
- Block table 不引用已释放或重分配 block。
- K/V dtype、layout 与 Attention kernel 兼容。
- Model、adapter、RoPE/position configuration 一致。
- PD transfer 完成后数据对 Decode 可见。
- Cancellation 与 failure 不产生 use-after-free。

很多 KV bug 不会表现为 crash，而会产生流畅但错误的 token。系统验证不能只看 memory safety，还要用 deterministic prompts 对比分页、迁移或复用前后的 logits/token sequence。

### 压缩后的答案正确不等于证据仍被保留

Lossy KV 策略若只测最终答案，可能把猜对、数据集先验或其他 token 补偿误判为“被删状态不重要”。因此 admission 至少要拆成三层：任务答案是否正确、推理链是否仍被保留状态支持，以及对被删除位置做扰动时输出是否表现出预期敏感性。后一层回答的是因果依赖，不等同于语义真值；它以额外 replay、干预成本和更复杂的失败解释换取可审计性。低风险、可重算请求可接受只测任务质量，高风险或需要 provenance 的请求应保留 full-KV baseline，并在证据失败时回退。`arXiv:2608.01631v1` 只在作者模型、任务与 fixed-trace 干预上支持该区分，不证明任何单个 faithfulness 指标足以判定正确性。<!-- source-family:SF-2026-ARXIV-2608-01631 -->

### 从只读复用到受控状态干预

当目标不是继续读取旧状态，而是主动擦除、替换或移植其中的影响时，操作已经越过普通 cache hit：它在创建新的 behavior-bearing revision。因而既要核验来源、位置与构造条件，也要保留旧版本和拒绝提交的能力；来源与审阅记录保存在章末，实质适用边界仍随下面的机制说明。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-17034:start -->
#### KV Steering 是可回滚的派生状态变换

删除局部 Context 若只改 prompt 文本，会迫使系统重算后续 KV；直接对缓存做任意覆盖又可能把删除请求扩散到无关 token。一个条件化分支是在明确的 token span、layer/head 范围和 base-cache revision 上学习受控 KV steering，把“待擦除影响”当作派生状态变换，并同时检查目标行为是否消失、旁观 token 的表示漂移以及下游任务是否保持。Cache manager 只提交通过这些检查的新 revision，失败时回退原缓存重算或重新 Prefill，而不是原地修改唯一副本。

这获得低重算成本，却新增定位误差、不可逆污染和验证成本；局部行为消失也不证明参数记忆或外部存储已删除。作者结果只覆盖其模型、定位方法与任务，因此合规删除、跨租户隔离或高风险记忆修改仍应采用原始数据/参数/派生缓存分层审计，无法证明影响边界时保留 full recompute 基线。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-17034:end -->

### KV intervention 必须冻结 Layer Scope、Position 与 Conditioning

<!-- semantic-body-binding:SF-2026-ARXIV-2609-11020:start -->
普通 KV cache 复用依赖的是精确身份约束：同一模型版本、相同前缀 token、相同 position 与兼容的 attention 语义。可是一旦系统开始移植、插值、打乱或延迟某一段 K/V，cache 就不再只是性能副产物，而成为能够改变后续生成轨迹的 behavior-bearing state。此时只记录“换了 KV”无法区分是表示内容、层级位置还是已改变的 token history 在起作用。

一个可复现的 intervention contract 至少要固定 source/target 模型与 prompt、共享到哪一步的 token history、layer/head/position 范围、K 与 V 是否同时修改、修改发生在读前还是写后、位置校正方式，以及干预持续多久。same-token target-forward 可以控制部分 token-history 差异，但共享序列本身已经受早期干预影响，属于 post-treatment conditioning，不能被当作完全独立的因果对照。

分层移植可能比全层替换更能保留目标行为与语言多样性；反过来，全层表示更接近也可能伴随重复或退化。这说明 representation alignment 不是 behavior preservation 的充分条件。相关证据目前只来自一个模型、一个高分离 persona pair、一个 prompt 和很小的采样集，且没有公开代码，所以它支持的是“控制合同必须完整”，而不是某个中层范围具有普适因果所有权。生产 fallback 仍应是 exact-prefix cache reuse 或从可信边界重新 dense recompute；在缺少 layer/position/conditioning 审计时，不允许把任意 KV transplant 当作安全的缓存共享或状态迁移。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-11020:end -->

干预合同完整后，还须区分“任务内容不再由这部分 KV 承担”和“这部分状态可以直接置空”。保持相同长度与位置、只替换上层 prompt-span 的 K/V，并保留低层与 generated-span 时，模板加 neutral filler 的 donor 可比全零 donor 更早恢复任务表现；这提示部分上层缓存仍提供形式和位置支架，而不必保留原任务内容；但 role marker、长度、位置等结构元素各自的作用尚未分离。[四个 chat 模型的受限 splice 对照](https://arxiv.org/html/2605.30574v1)同时显示低层与较大 donor 噪声需要更多恢复步骤，因此不能推出所有层、所有任务的内容均冗余，更不能将 task pass 等同 cache 数值等价。生成历史可能已承载任务信息，donor 制备、位置对齐和额外存储也有成本；没有逐模型质量与实际内存、时延验收时，保留 FullKV 或既有已核压缩，不把替换可行直接当成可释放的容量。<!-- source-family:SF-2026-ARXIV-2605-30574 -->

### 从统一可靠性到状态敏感的保护预算

当 KV 不再只驻留在可靠 HBM，而进入低比特、模拟存内计算、跨节点或无线边缘链路时，“所有 cache line 使用同一可靠性”虽然最容易验证，却可能让保护成本吞掉容量收益。下一步不是简单降低全部精度，而是先识别哪些 layer、head、token 或 page 对 attention output 更敏感，再把可靠存储、校验码、高精度副本或重算预算定向分配给这些状态：

```text
uniformly reliable KV
→ calibrated sensitivity / consumer distortion
→ protected hot state + cheaper residual state
→ online drift and corruption evidence
→ promote, recover, recompute or fail closed
```

这里的 calibration profile、noise model、query distribution 与 protection revision 都属于 cache identity。选择性保护节省可靠容量，却引入漏保、分布漂移和双路径 kernel；完整保护在高风险、小 cache 或校准不可信时仍然更合理。类似地，learned eviction 可以用相对 full-cache logits 的逐步偏差训练 policy，但 predictor 本身不是 correctness proof，模型迁移、并发开销和训练成本必须单独验证。

## 本章在知识树中的位置

```text
causal model invariant
-> per-layer KV state
-> request memory ownership
-> dynamic allocation and sharing
-> Continuous Batching
-> PagedAttention
-> distributed KV transfer
```

KV Cache 将第44章 Decode loop 连接到后续 memory manager 和 scheduler。下一章先解决 active requests 为什么必须在每个 iteration 动态重组。

## 从机制演进到系统设计

KV Cache 最初保存全部历史以换取 exact reuse；容量压力出现后，设计沿四条轴分化：共享要求完整 identity，相对位置或跨模态复用需要 correction；eviction 选择保留状态；quantization 改变表示精度；tiering 把已驱逐状态变成可恢复而非永久删除。

这些机制把 cache manager 从 allocator 提升为有版本的状态 owner，但不能静默改写声明的模型与质量合同。Exact reuse 要保持相同计算身份；稀疏选择、压缩和状态干预若改变了有效计算，就必须单独声明允许的偏差。更小 HBM 占用换来 selector/quantizer drift、position mismatch、transfer latency 和质量回归；每条路径都要保留 dense/full-precision fallback，并以 model、tokenizer、position/mask、adapter、precision 和 revision 检查兼容性。完整 KV 在短 Context、高风险或复用率低时仍是正确基线。

## 自检问题

1. 为什么未来 token 不会改变历史 K/V？
2. 为什么保存 K/V 而不是历史 Query？
3. KV Cache 消除了哪些重算，又保留哪些随历史长度增长的工作？
4. 容量公式中的系数 2 来自哪里？
5. GQA/MQA 通过哪个变量降低 cache？
6. Prefix reuse 为什么需要 model 与 position identity？
7. Eviction、offload 和 recomputation 分别交换什么？
8. 为什么 KV corruption 可能不触发 crash？
9. 为什么很高的 input-token cache hit rate 不等于同等比例的请求或端到端计算被省略？
10. RoPE 坐标已经对齐，为什么仍可能需要修复 chunk 的 causal conditioning？
11. 少读 KV、少存 KV 与移到冷层分别改变哪份预算，失败后各自还剩什么恢复材料？

## 小结

KV Cache 是 LLM Serving 的核心状态契约：它以显存换取历史 computation reuse，让 Decode 只推进新位置。容量不足时先保护 prompt/modality 等结构边界，再在剩余预算中选择；换成 linear attention 后，状态形态与 IO pipeline 也必须重新定义，不能继续沿用 token-KV 的身份假设。

每个 active request 都拥有随进度演化的 state，runtime 必须管理 allocation、sharing、transfer、protection 和 release。下一章讨论 Continuous Batching：请求长度和结束时间不同，scheduler 怎样在每一轮重新组合这些携带状态的请求。

## Review notes

- W14 Trimmed Llama：[v1 §3、§5 / 表 1–2](https://arxiv.org/html/2504.00557v1#S3)。只采用首层分头提名取并集及后层投影前裁特征；不等于淘汰全层 KV，不授固定保留率或 p95。未复现。

- `SF-2025-USENIX-IMPRESS`：[W09](../../papers/2025/weekly/2025-W09/README.md#impress)；[FAST’25 §4.3、Fig. 11](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=8)支持探测头的读成本及逐头回退。仅采用固定保留比例的 PIQA 反侧，不外推数据集、实现与生产 SLO；未复现。

- `SF-2025-ARXIV-2508-15212` — Daily 2025-08-23（窗 08-22 BJT），[正文](#spark-key-channel-reconstruction)；[SparK v1 §§4.2–4.3](https://arxiv.org/html/2508.15212v1#S4.SS2)、[表 2](https://arxiv.org/html/2508.15212v1#S4.T2)、[附录 E](https://arxiv.org/html/2508.15212v1#A5)。只采同一 token 位置上的直接窄点积与统计补值之别，保同 token 预算非等字节及 TTFT/短输入反侧。未核实现或复现。[独立 PRE](../../papers/2025/08/_sources/daily-20250823/INDEPENDENT_BOOKS_PRE_20261123.md)及[非作者实际 POST](../../papers/2025/08/_sources/daily-20250823/INDEPENDENT_EVIDENCE_POST_20261123.md)通过，非日级验收。

- `SF-2025-ARXIV-2511-07427` — Daily 2025-11-13，v1 §4–5、§8.1–8.4；只采单设备共读放置、预留空间和有界拆分的取舍。缓冲可触发主动读取，拆分后的另一子簇仍迁到新池，不采无损、耐久或普适加速；未复现。独立复核见日报 §6。

- `SF-2025-ARXIV-2511-08003` — Daily 2025-11-13 补查，R21 必要证据已独立复核；分开前置视觉 token 选择与后置 KV 裁剪；不采精确层调度、普遍兼容或完整加速。 预审与写后结果另见本日报 §6。

- `SF-2026-ARXIV-2610-00412` — [Daily 2026-10-03](../../papers/2026/10/03/README.md) 补 10-02；[精确 v1](https://arxiv.org/html/2610.00412v1) §2.2–2.4、§3/Table 1、§5，2+2+2=6。只采 Prefill 虚拟分数与首块实体重建的分头校准；保全局映射反例、分项退步及计时分母和未及 Decode 的边界，未运行实现或复现。

- `SF-2026-ARXIV-2609-27233` — [2026-09-25 Daily](../../papers/2026/09/25/README.md) 补窗。[exact v1](https://arxiv.org/html/2609.27233v1) §3.3–3.4/Fig. 2、§4 Tables 2–4 与局限；2+2+2=6，因运行时状态差额定点深入。只采用词元输出身份与内部活动 KV 的分责，不宣称复现、墙钟收益或精确重放。独立写前及写后复核通过。

- `SF-2026-ARXIV-2611-23228` — Daily2026-11-19；exact-v1 §3.1–3.4/5.1–5.5标准必要，2+2+2=6，仅window-left expiry的cached-affine重组具体gap深入。保层内recorded exact非全网遗忘、O(logW)append/额外GiB、online漏question-v-frame与offline非equivalence；未核代码/复现。root R33证据/R34 PRE通过，actualPOST以后到独核为准。

- `SF-2026-ARXIV-2611-23035` — Daily2026-11-19；exact-v1 §2～6/8，2+2+2=6标准及具体gap采用域有限加深。仅Gemma4代数冗余/overlap-view容量分支；保stock非bit等价、page/admission稀释、PD lease/graph失败与长context/FP8未证，未核artifact或复现。
- `SF-2026-ARXIV-2611-22191` — Daily2026-11-19；RISA exact-v1 §3～5，2+2+2=6标准及具体gap采用域有限加深。仅block read-plan地址复用与exact GPU历史访问分责；保额外驻留、非dense等价、fixed-trajectory与自然任务分开、超配置window与摘要倍率冲突不授，未复现。

- `SF-2025-ARXIV-2512-14946`；Daily2025-12-19补Dec18；2+2+2=6，exact-v1§4–6/8/Alg1必要标准层§27；仅offline profile×frequency×lossy-tier capacity接口gap深入，保H10080G/CPU80/SSD800/remote假无限、vLLM.11.2/LMCache.3.9post2/Torch2.9、555context×100GPT5QA/50profile50test、MiniLM-L6v2参照非真值与musique/宽裕DRAM反侧，全费/并发precisionCI/尾SLO ND；online reference/Alg S-ST未闭不采用recipe，未核实现运行，PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2512-15550` — Daily2025-12-19补Dec18；exact-v1§2–4.3/Alg1–2/T1–4，2+2+2=6，仅query-centroid倒排→当前query rerank/FIFO与CPU/GPU attention消费gap深入；保topk非普律/长context反退、模拟24GB/不同batch与完整费用，未核实现复现。PRE/SAVE/POST以后到实际记录为准。

- SF-2025-ARXIV-2511-16786 — Daily2025-11-25补Nov24；2+2+2=6，exact-v1 §3–4/C/G必要及R10已读域复用，仅token轴DCT残差选择/层能量配额差额深入。保三MLLM/H200141GB/FlashAttention/CuPy、FullKV反退、20%-100token decode与10%-512token end-to-end分人口、整数/零能量/位置未闭及全费；未核实现/复现，不授Parseval语义充分性或普适SLO。完整PRE/POST仅本日实际层。

- `SF-2026-MOL2-SERVING`：2026-11-05 官方 serving 说明；只补 producer 不变量、有界 replay 与实际 route apply 的交接，不重复第30章的训练/adapter placement。源 adapter 不变不等于 full-recompute 等价；局部测量不作任意历史、并发 SLO 或 hash 无碰撞保证。

- `SF-2026-ARXIV-2611-07605` — Daily2026-11-07/Nov06，exact-v1；消费 SYSTEM 必要与独立 reviewer nov07_arxiv_training 实际通过的 owner/最小 PRE，仅本差额深入。正文保关键反侧/假设/全账及回退；未核代码或复现、不授普遍保证。作者真实 SAVE/全段双肩及本人注自读后交非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-08133` — Daily2026-11-07/Nov06，exact-v1；消费 SYSTEM 必要与独立 reviewer nov07_arxiv_training 实际通过的 owner/最小 PRE，仅本差额深入。正文保关键反侧/假设/全账及回退；未核代码或复现、不授普遍保证。作者真实 SAVE/全段双肩及本人注自读后交非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-07025` — Daily2026-11-07/Nov06，exact-v1，2+1+2=5；消费 SYSTEM 原必要与独立 reviewer nov07_arxiv_training 的具体 owner/PRE。仅 context-fit Key→Value 及 worst-token 残差/新 KV exact 分支，保拟合 TTFT 税、meta 两次仍 1.3×、小 batch 反慢和复用摊销条件；不授无条件压缩净速，未核代码或复现。作者实际 SAVE/完整两肩自读后交该非 Source 作者实际 POST。

- SF-2026-ARXIV-2606-26762 — Daily2026-06-27补Jun26；[exact-v1](https://arxiv.org/html/2606.26762v1)readerA batch2 §3–4/必要A/B1/C/D，原2+2+3=7。仅lossy near/far summary与pseudo-KV消费接口；保K/V关联丢失、EMA/hist未证重定基、anchor时钟/printed-v-alg冲突、mass非精确恢复、延迟query人口和真实bytes/全费，不采exact chronology或恒费安全。未核代码/复现；actualowner/完整段独核通过，实际POST以后到层为准。

- `SF-2025-ARXIV-2511-14510` — Cicero，Daily2025-11-20补Nov19BJT；CLO exact-v1/旧TOPIC3 AB窄P/R6联合日界，currentv2Mar27'26 LiteCache改名只字段不回填。writer§330正式必要前2+2+2=6→§331 S2.4/S3.1–3/S4.2–4核心→§333另S2.2.1/S5/S6.1–5/S8/T3–5，sole R515有限独核。仅head标签/近似KV复用→prefetch或整head驻留→BAR直写missbuffer→对应完成后attention全链gap深入。q近tie翻Top1反例、Eq10零/负sim/全0weight（1,−.5等权得−2/±1零分母）、Eq12 T/(B×mem)非head数保，不私修式/完整recipe；标签先更-KV后到与memoryorder/stepgeneration/取消失败未绑，不签原无race或exactTop-k。EPYC9654/未名48GBGPU149.7TFLOPS FP16/PCIe4x16、两Llama3-8B1048K-Qwen2.5-14B1M FP16/GQA、10%sparsity/HATA256/η.8 p3 ε.1-.05手调；LlamaCLO Long41.15<HATA41.58/16K85.65<86.56及其余RULER均弱HATA，QwenLong53.15<53.34/53.19、32K94.22<Full94.48，不沿全部无损。cache0.53–14.09/.37–8.03GB非总HBM、hit低仍性能可好，B1/128K层分解-v完整decode和prefill/尾SLO、T/G/P逐加非全因子；4CPUthread接近21.21GB/s仅作者传输段。GPU名/完整output采样-HW条件/seedCI/全profilewall-$ ND；全画像/预跑/驻留-HATA-metadata/hostPCIe-poll/失败和独立生成回归费与原检索/已验offload/FullKV-保守同步退路保。未所有图像素/A全head训练/源码/benchmark或复现，不授精确容量/安全或生产SLO；PRE/SAVE/fullselfread/sole实际POST仅真实后到。

- `SF-2025-ARXIV-2511-02749` — Curie，Daily2025-11-06补Nov05；exact-v1 §1–6/§8与CIDRA §5.5.1必要，2+2+2=6，仅多目标位置物化的源复制/cycle执行计划差额深入。保语义commute非普通causal不变、ReRoPE不补hidden依赖、specialtoken/末块cropping质量、microTTFT/CPUfallback与全部费用；不采完整重写/并发recipe或普遍净速。硬件/dtype/精确revision及全outputquality ND，未核代码/图像素/复现；完整PRE/SAVE/完整自读/solePOST依本日canonical后到真实层。

- `SF-2026-ARXIV-2610-42116` — Daily2026-11-03，2+2+3=7；仅 query selection→physical-head sumslots→compiled sparse target KV；保 query-after-context 资格、反向/短窗反退和 source/装配/训练全费。 Source已独核、R53 actualowner通过，root原双锚lease后SAVE；作者完整新增/直接双侧/本人note自读，待sole reader唯一actualPOST，不预DAY；未核代码或复现。

- SF-2026-ARXIV-2610-41825 — Nov03 author，Daily2026-11-03/BJTNov2；exact-v1必要Source R22–24有效，R45 actualowner核具体gap、root七原双锚lease后仅两段与本人note真实SAVE；保canonical采用限定/直接反侧与全费，不采无损/全局最优/生产SLO。作者SAVE后完整自读新增与双侧，待sole-reader唯一actualPOST，不预完成或重复PRE。

- SF-2026-ARXIV-2610-40943 — Nov03 author，Daily2026-11-03/BJTNov2；精确v1必要核心/评价/直接反侧已由sole-reader R18–20 Source通过，R41 actualowner确认具体gap，root六窄lease授权后仅本批正文与本注SAVE；保本日canonical限定与负面证据，不采全量安全/无损/净速。SAVE后完整自读新增与两侧，待sole-reader唯一actualPOST，不预签完成/不重PRE。

- `SF-2025-ARXIV-2511-02230` — Daily2025-11-06补Nov05；exact-v1 §4/Alg1/TTL公式、§5.2–5.3及§6.1–6.3/T1、§7.5必要域，2+2+2=6。只tool gap的驻留/返回容量分责及pressure撤销；均值界不授逐call覆盖，pin不授不可撤销lease，parallel/async尚future，GPT5 trace与Llama回放不授自由生成质量或生产SLO。未核代码、图像素或复现；PRE/实际SAVE/selfread/solePOST据本日canonical真实后到层，不预签。

- `SF-2026-ARXIV-2610-39853` — Daily2026-10-31/Oct30，2+2+2=6；root R45实际读exact-v1采用核心/评价/直接反侧，当窗v1/currentnotice/公开组核；作者原首次必要与root独核均真实，仅actualowner具体差额深入。人口/信息权限、全费与旧分支近正文，不授质量/安全/SLO或领域操作；未核源码/复现。root窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38210` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §3–4.6/4.7.3/limitations及uniquev1/notice/Fri30组，作者复用其必要域，不冒称同附件亲读。仅原BF16 exponent-block/rawfallback/finalize与tail消费差额，不将codec-exact当kernel逐bit等价；全部成本/短ctx反侧与两个batch合同近正文，未核实现/复现。按root双锚窄授真实保存并完整新增/直接双侧/本人注自读，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37921` — Daily2026-10-31/Oct30，原2+2+2=6；root实际独立读exact-v1 §3/5/C3–4及本日唯一v1/notice/官方日组，本作者复用该必要层，不冒称重复亲读附件。仅动态dictionary零live引用回收与code一致性差额，反侧/全费近正文；未采用H100作者96GB规格或性能数字，未核实现/复现。作者依root双锚窄授真实保存并自读完整直接双侧与本人注，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38095` — `oct31_daily_author`，Daily2026-10-31窗Oct30；精确v1§5.3/B.1–2受影响域经root必要独核，只整合drafter末hidden consumer缺口与额外边界Mamba checkpoint的residency/replay取舍。4K/16仅示例，joint有效发布不授故障/性能通用保证；未核vLLM PR/代码或复现。量化termination/commit已有Ch49具体承载，不增第二摘要，不采用全模型报告或唯一FP4因果。真实SAVE与完整直接两侧自读后送root一次实际POST，未预日级完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-24273`，Daily2025-10-30补Oct29，2+2+2=6；exact-v1 §3–5/7必要R129；限preRoPE联合latent选择→子集重建/RoPE与V量化分责，保能量非质量、正交非variance必增、2kr流量式/GQA映射与128k口径未闭、1k反慢/4kbs8实际3.71及全部费用，不采统一完整recipe/denseexact/净7.46倍。单Ampere具体卡/precision/并发SLO未披，未核全图像素/源码/复现；完整PRE/实际SAVE/自读/唯一POST按本日实际后到层。

- `SF-2026-ARXIV-2610-36950` — Daily2026-10-29，2+2+2=6，R40首次必要复用，作者仅§3采用域与codec/LOOKAT实际owner及完整邻接自读。主LG Oct28new1453+唯一v1/21pages Comments无notice；storage RDcodec先全恢复不省在线HBM，保crossdevice熵表未验/132原样与recurrent/tokenIDs/weights另费、POC对照/TTFT单次不稳。root授两段+本注，已SAVE/全自读待actualPOST；未核实现/复现。 root R55实际完整新增/双侧/本人注POST通过，原待核仅历史过程；窄位已释放。

- `SF-2026-ARXIV-2610-36520` — Daily2026-10-29；[exact-v1](https://arxiv.org/html/2610.36520v1) §3/5–6/9/A.3及作者定点A.11；2+2+2=6。采用静态bias折key的受限消费者接口与漂移/ragged-layout边界；保fixed-value界与refit分责、原预算KL无优势及LongHealth反退，不授随机权重质量、等并发SLO或生产保证。root独立必要层、实际owner/PRE及R5实际两段/完整双侧/本人注POST通过；未核实现或复现。

- `SF-2026-ARXIV-2606-26472` — Jun27补Jun26同ID gap恢复；旧Daily2026-06-26原2+1+2=5，保原日期/评分，不重计新family。[EpiKV exact-v1](https://arxiv.org/html/2606.26472v1) §3–4/Appendix D/F/G/H必要。采用因果rolling校正/生成时冻结的attention-free score取得路径；保层位迁移、结构保留混杂、小样本/紧预算反退与全费，不采用v4解释、普遍质量优势或生产吞吐，未核artifact或复现。

- `SF-2026-ARXIV-2606-20474` — Jun20补Jun19；exact-v1 §3/5–7/9–10与A.2/B.3，原2+2+2=6，旧fallback归因受影响深入。固定boundaryBF16≠perrequest动态，4.25effectivebits、AIME/LCB反退、throughput/TPOT分账及GMU.60/.65人口近文；A.2的V硬件转换可产生BF16，不采用“所有KV永不materializeBF16”的泛称。未核代码/复现，PRE/SAVE/POST以后到为准。

- `SF-2025-ARXIV-2510-22101` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22101v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增同forward内prefix/私有suffix的LSE交接，与前段跨请求兼容性及后段下游KVconsumer分清；不借10x宣称单因子。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2025-ARXIV-2510-22556` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22556v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增预算隐式分配与块粒度搜索，不重复普通eviction；与后段surviving-row身份自然交接，严格区分score与语义。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2026-ARXIV-2606-19667`，Jun20补Jun19；消费sole§66唯一exact-v1必要，2+2+2=6，作者actualCh45 prefix预测/驻留完整前肩及TempoKV/workflowhint后肩、Ch76顺序consumer交接已读，仅同组docs主动生产可复用prefix差额深入。旧Jun18仅trace不授body；保metadata非allocator、set非ordered等价、A/B p95与public无locality反侧、NQ无grounded质量/全费ND，不授净SLO；未核实现/复现，PRE/SAVE/selfread/actualPOST仅本日实际层。 sole§79完整PRE通过，SAVE/实际POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-12872` — Daily2025-10-17补Oct16；exact-v1 S3.1–3.4/S4/6.1由R10唯一必要，2+2+2=6，仅同checkpoint/模板slot的anchor近似offset与fallback差额。保pool20/gamma.3/顺序、98.2%reuse伴3.3%质量损、H100/两7–8B/2–5agents/gen512和HF重实现CacheBlend20%非原vLLM全栈；未采两附录完整误差proof、任意异权重兼容或SLO，未核代码/复现，PRE/SAVE/完整自读/solePOST按实际canonical。

- `SF-2025-ARXIV-2510-13602` — Daily2025-10-17补Oct16；R3唯一首必要S2–5/表3–6，2+2+2=6，仅训练选择与驻留/传输联合预算差额。保query-aware再召回/query-agnostic不复活旧项、ED-DMA有限精度与CPU/UVA管理费、1B/A80080G+Xeon8470/PCIe4、PG19四步/20样本与maxbatch变化、任务反退，不授无损/2.3纯locality倍数或服务SLO；未核实现/附录全proof/复现，完整PRE/真实SAVE/自读/solePOST据本日canonical。

- `SF-2025-ARXIV-2510-13334` — Daily2025-10-17补Oct16；exact-v1§3–5/Alg1/4.1协议与主表反侧，2+2+2=6，R28采用域独核。仅历史querymax/headmeanfloor/层预算的风险代理，非未来upperbound；保20%cache质量退、先压再query/A10080G/batch1decode与batch2容量分责及全选择费，不授无损/未来风险或fleetSLO。未核实现/复现，完整PRE/真实SAVE/自读/solePOST据本日canonical。

- `SF-2025-ARXIV-2510-13797` — Daily2025-10-17补Oct16；exact-v1 §3/式1、§4、§5/表1–2必要，2+2+2=6。仅RL轨迹复用的压缩消费者与cache/生成双预算分责；保LinSys/同生成步反退、mask/逐出一致、全部teacher/student/生成费，不采无损/恒定内存/净速或SLO；硬件/精度/并发未披露，未核代码/复现。整体PRE、真实SAVE/完整自读与sole actualPOST仅按本日canonical实际后到层记录。

- `SF-2026-ARXIV-2610-33719` — Daily2026-10-28，精确v1 III/IV及II-B/V，2+2+2=6，lossless format与fusedconsumer/page生命周期差额深入；保不合条件原块、KV重建非整模型逐bit、readsfinished/未压generation reserve、fixed/maxbatch与排Prefill/初压/新KV未压。未核artifact/复现，不采全服务SLO，必要独核见本日REVIEW。

- `SF-2026-ARXIV-2610-32784` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32784v1)§3.1–3.3/Alg1–2、4.1–4.3与B.3.1/C.1.2–3必要，R127评分2+1+2=5。仅Taylor小扰动localerror×downstreamsensitivity预算proposal及preRoPE聚合/mass适用条件；保K和V近似/局部位置与范数假设，未采用满秩投影⇒普遍双射/任意query最优/严格mass或精确预算算法。Medium反退、吞吐较ReKV低/未全费与校准漂移保留；未核代码kernel或运行复现、不全D–F。原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-31827`，Daily2026-10-27；exact-v1 §4–5.3/§6.1/6.2/6.4–6.6核心/关键受控评价与直接反侧首次必要，2+2+2=6，仅per-step pooled replicated读/完工claim与deferredwrites的适用域深入。保H2D可见性非读completion/非durability、有限chunk residual/achieved-bandwidth界、online与offline M3异配置、hostfit.98×/4%reuse.81×与queue非带宽倍率；SGLang同步写非同pipeline。未核全部图像素/附录/代码或复现，完整请求输出质量及seed/CI未披露；PRE/SAVE/完整自读/sole POST仅据后到真实记录。

- `SF-2025-ARXIV-2510-05373` — Cicero，Daily2025-10-09补Oct08BJT；[KVLinC exact-v1](https://arxiv.org/html/2510.05373v1)R239唯一首次必要§2–4/Eq1–6/Alg1/主T1–4/§6及reproducibility一次采用，2+2+2=6，仅K/V异构量化与受训error-feature递归补偿深入。保signed误差/缩放与递推印式未闭、effectivebit/FPtail/校准驻留、BBH及LongBench反退与全费，不采无损、完整kernel或普遍净速。未核全附任务/图像素/代码或复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。
- `SF-2025-ARXIV-2510-06175` — Cicero，Daily2025-10-09补Oct08BJT；[VecInfer exact-v1](https://arxiv.org/html/2510.06175v1)R178唯一首次必要§2–4/Alg1(AppA1)/T2–5/§6限制/AppB–E相关表与H完整proof一次采用，2+2+2=6，仅互补QK变换/Klookup-Vdeq融合消费者深入。保非零scale/维度与RoPE资格、CLT首项支配反例、名义bit非全驻留/复杂推理与配置反侧、decode非全请求/生产集成未成及全费，不采量化无损/普遍高斯或净速。未核全图像素/CUDA实现/profile或GPU复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-00536`：Daily2025-10-03补Oct02；[GUI-KV exact-v1](https://arxiv.org/html/2510.00536v1#S3)，2+2+2=6/具体gap深入。只采当前帧key-QR子空间/历史残差门与norm-attention联合视觉KV选择；保统一层预算只是局部、proxy非语义覆盖、不同模型/预算/多帧反退、Eq1/10方向差额及MFLOPs非实机SLO。原观察回读/FullKV退路与QR/打分/搬运/回归全费近文，未核代码/像素或复现。R8日期复用；root R28必要/actualowner/整体PRE及具体窄授通过，真实SAVE/fullselfread，root R29唯一实际POST通过，窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-00636`：Daily2025-10-03补Oct02；[Expected Attention exact-v1](https://arxiv.org/html/2510.00636v1#S2)，2+2+3=7。只采Gaussian指数矩确定评分/原KV选择；保normalized expectation非Esoftmax、平均RoPE近似、Eq9投影V与实际原V/epsilon配置区别、逐项非联合删除保证、重尾/手动比例及全费。单H100/BF16为memory实验，不授无损、净吞吐或并发SLO，未核代码/复现。Kuhn R2日期/R5必要、实际owner与明确修正稿整体PRE通过，真实SAVE/fullselfread，Kuhn R10唯一actualPOST通过，窄位释放，不预DAY。

- `SF-2025-ARXIV-2510-00231`：Daily2025-10-03补Oct02；[Pitfalls exact-v1](https://arxiv.org/html/2510.00231v1#S3)，2+2+3=7。只采固定总预算下instruction-span比例保留及model/order/content退化边界；保must-keep扣预算、分区评分/sink/取整、equal-token非equal-semantics与极端删除低泄漏非防护恢复。不授权限隔离/普遍安全或SLO；未核图像素、代码或复现。Kuhn R2日期/R4必要、actualowner及整体PRE通过，Locke真实SAVE/fullselfread，Kuhn R7唯一actualPOST通过，窄位释放，不预DAY。

- 2026-06-10增量补查：`SF-2026-ARXIV-2606-09508` / EntropyInfer exact-v1，2+2+2=6。作者§3–6/A1–2与Jun05 commit9c6fe2e精确ops/consumer调用必要、Ch43/45实际owner已读，jun10_review §57一次必要/代码/唯一稿通过，root窄授LORE后保存一段。只正式输出query累积→persistentcache延后更新/当前step仍旧局部KV；保窗口人口、GQA路径限制、prefill纸面归一/clip与实现variant不一致隔离、反退/短输出计时与全费。不授全engine/位置/窗口mask正确，未复现；待唯一实际POST。

- 2026-06-10增量补查：`SF-2026-ARXIV-2606-08565` / EinSort exact-v1，2+1+2=5。作者实读§2–4/D1/PQ/R1，jun10_review §53必要/actualowner/唯一稿通过，root窄授shared/mixedlayout后/02570前保存一段。仅数值置换→分解→逆映射及metadata取舍；保uniform iid entrywise非任意KV、理想索引bit非实际编码/peak、全分解吞吐退与短输入/输出边界及全费。未核全部附件/代码或复现；待唯一非作者实际POST。

- `SF-2026-ARXIV-2606-09079` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.09079v1)§2–4/Fig1硬件caption必要，2+2+2=6；future64step伪标签/固定key-query离线训练与outergate→nativeinnerTopk差额深入。保全HCA/8Klocal、漏召回近似非exact corrective预取、backbone trace/训练搜索/搬运全费、RULER/MRCR反退与no-context非O1；不借后版1M/吞吐，未核实现/复现。jun10_review必要/actualowner/唯一literal§34通过，root仅授RaBitQ完整段后/PrHS前本单段与本人H2注，作者已真实保存并完整自读直接两侧，待唯一实际POST，不授DAY。

- `SF-2026-ARXIV-2606-08382` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.08382v1)§3–5/A3必要，2+2+2=6，learned threshold/materialized artifact差额深入。只K-head/V-block spectral threshold与allmodelweights校准/hardcut身份，保保护层/额外1000KDsteps/6GPUh每epoch、短context反退/GQA质量退、Eq12 split不等式冲突不采及全费；不授globaloptimal、20x真实resident、OOM外推实测或peakbatch同batch SLO。jun10_review必要/actualowner/一次原稿采用核通过，root授02570后/跨层重建前本单段+注；已保存待唯一非作者实际POST，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2606-07878` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.07878v1)必要§2–5，2+2+2=6，具体forward/checkpoint/recurrence差额深入。只采per-layer专训转换、inverse/re-RoPE与原continuation位置、固定ratio和horizon失败；保β=0、single-pass fullprefill、MCQ/生成另训人口与全部训练/转换/buffer费用，不授无损/跨checkpoint零样本/O(1)/任意开放生成。jun10_review必要源/actual owner与一次原稿采用核通过，root授2603.27819后/AttentionMatching前指定一段+本注；已按稿保存待唯一非作者实际POST，不授DAY，未核代码/复现。

- `SF-2026-ARXIV-2606-00866` — Daily2026-06-03补Jun02；supp_jun03_close。6分；剔除gating自造等待的phase比例与GPU/CPU反向保留标签，不把容量压力变成必然淘汰。保闭环回放/平均TTFT/未来tier边界及控制/搬运/容量/回归全费。必要原证见本日SUP_CLOSE_BATCH5_20261025.md；R183必要/actualowner及明确收窄经root授权后真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R187通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-05875`，与2604.08585同QCFuse家族重要扩展事件，不新family/不重复评分；jun06_continue，Daily2026-06-06补Jun05。exactv1 §3.2–3.5/4.1/4.4–4.6受影响必要，只离线span证据覆盖校准/预算及artifact责任；保Top3 default与Top1消融未闭不照录recipe，原Knorm/单层分支保留。两H20/BF16/四model/六任务200样本仅作者v1，非当前repo扩充；offline费/最深层probe/完整PIC/质量与退路保留。未核图像素/代码/复现，不授无损或SLO；R15事件/必要/原单段PRE/root本轮fresh新窄授后已真实SAVE/完整自读，R16唯一actualPOST通过，同family本扩展生效/窄位释放，仅行政同步，不授DAY或双算family。

- `SF-2026-ARXIV-2606-06256` — jun06_continue，Daily2026-06-06补Jun05；exactv1 §2.1/3–6及Alg1–2必要，保原3+3+3=9/唯一Ch45。只headwise PIC有效性与repair合同，页执行交Ch47；保shallow-global/segment聚合未闭、不照录recipe，FFN为token选择而非neuron稀疏，位置对齐非上下文恢复。5.4micro/5.5dense-mask服务/容量投射分开，offline准备与全费、质量及退路保留；未核图像素/代码/复现，不授无损/跨机/生产SLO。R13必要/原两段PRE通过，root本轮fresh新窄授后已真实SAVE/完整自读，R14唯一actualPOST通过，实际I6生效/本窄位释放；仅行政同步，不授DAY。

- `SF-2026-ARXIV-2606-04302` — supp_20260605_author，Daily2026-06-05补Jun04；[LazyAttention exact-v1](https://arxiv.org/html/2606.04302v1) §2–4/Eq1–7/Fact3.2/T1–2/A/B/C4–6/C8–9必要，正式2+2+2=6。仅文档统一offset下phase-specific tile旋转与一物理KV多逻辑位置；给定兼容cache读法不等独立doc hidden/V获新context。保Table1全trace模拟/另T11受限16doc实测、QA反退、T7 absdiff与文字差额/MEPIC-like非官方、全部metadata/旋转/预计算/调优/质量验收费及prefix/物化/fullPrefill退路，不授任意causal拼接无损/固定开销或SLO，未核代码/复现。reader R92首次必要/6分/actualowner及仅Table1句收窄后的两段PRE已通过，root新窄授后已按批准稿真实SAVE/完整自读，reader R94唯一非writer actualPOST已通过，真实整合生效/本指定窄位释放；新增I19＋旧Kimi1合20，仅行政同步，不授DAY。

- KVarN / `2606.03458v1` — Daily2026-06-04补Jun03；[exact-v1](https://arxiv.org/html/2606.03458v1) §2–3、4.1/T1–3/4.2、A/B/C文字、D/E/H/I/J必要，2+1+2=5，实际同family缺口深入。仅双轴方差调节与block frontier/metadata分支；保pseudo-decode代理、FP16质量反退、baseline精度/窗口不同、8bit/FP16zero-point文字不齐不采完整recipe、局部计时非全serving及全费用，不授唯一因果/无损/净吞吐。未核图像像素、全淘汰矩阵、代码或复现；R55准入/Jun03日证有效，R58首次必要Source/正式5分/actualowner/原两段PRE已通过，root本轮精确新授后原稿真实SAVE，完整新增/直接两侧/本人注已自读，R59唯一actualPOST通过生效/窄位释放，本尾仅行政同步，不第三审或授DAY。

- `SF-2026-ARXIV-2606-02964`：Daily2026-06-04补Jun03；exact-v1 §2.2–6.5/Alg1/Eq2–9及A.1仅必要保序命题，2+2+2=6具体驻留/多段kernel/控制面代价差额深入。保完整prefix身份、causal/position、历史reuse和cost近似/双树时间基准分责、回放非自由生成质量与H20有限条件/全费；Eq2非完整实现配方、§5.1 lambda全局乘法措辞与Alg1分支缩放/时间校正未完整披露，不采完整调参recipe或指数唯一性作普遍定理，不授逐bit无损/生产SLO。未核代码/kernel/曲线像素或复现；R48首次必要Source/正式6分/actualowner/原两段PRE通过，root本轮精确新窄授后已真实保存；R49唯一实际POST通过生效，指定窄位释放；仅行政同步既成，不第三审/授DAY。

- `SF-2026-ARXIV-2606-01387` — Daily2026-06-03补Jun02；exact-v1 §3–10/12必要域，2+2+2=6，jun03_model_admit_next首备、jun03_next_reader R66独立必要/actualowner/原单段PRE通过。只采用telemetry与enforcement深度、同claim restore-before-reuse/失败先terminal的lowering差额；保local patch非upstream/pre-admission、手工descriptor非完整证明、配置未披露与全费回退。不复写原24259字段，不授实现核验、生产能力或复现。root按原单段实际保存并自读，独立R68完整新增/直接两侧/本人注唯一实际POST通过生效；本注仅同步既成事实，不预DAY。

- `SF-2026-ARXIV-2606-04511` — Daily2026-06-05补Jun04，[SparDA exact-v1](https://arxiv.org/html/2606.04511v1) §3–6/C/D必要域，2+2+2=6。只采用训练Forecast改变选块分布与跨层预取/CTA争用的受限接口，保32H100训练成本、layer0驻留、小batch反退及大batch峰值边界。reader R6必要Source/actual owner/PRE通过，root明确授本窄位，作者已实际保存/自读，reader R11唯一非writer actualPOST已通过，本项整合生效且窄位释放；未核实现/复现，不签DAY。

- `SF-2026-ARXIV-2610-30206`（Experimental）：[精确v1](https://arxiv.org/html/2610.30206v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/AUTHOR.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2025-ARXIV-2509-11155` — Sep16补窗/Bernoulli；exact-v1必要§3–9/A4–8，2+1+2=5，仅公共校准坐标下当前Query选择Key读取维度，标准分支非KV容量裁剪。保范数非点积/softmax真值、Big-O非wall-clock、GQA校准/质量反侧与全费；未核kernel/实机/复现。L85/86必要采用/逐字PRE通过、root fresh仅授原三项；现已真实保存并完整自读新增/全部直接两侧/本人注，L90唯一nonwriter实际完整POST通过，I18生效释放；仅同步既成事实，不第三书段。

- `SF-2026-ARXIV-2610-29229` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL.md V5必要exact-v1机制/评价/反侧及actual owner/逐字PRE经独立reader通过，沿原6分。root只按准许窄位保存，保全部费用/适用边界和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29544` — Daily2026-10-23；[exact-v1](https://arxiv.org/html/2610.29544v1) III–VI/Eq1–12/Alg1/T1–3必要，2+2+2=6。有损anchor预测恢复非exact，校准mean-loss置信上界非逐请求保证，predictor常驻与fullcache再驻费保留；未核实现或复现。独立reader必要Source/actualowner/精确PRE通过；root已保存单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-29820` — Daily2026-10-23；[exact-v1](https://arxiv.org/html/2610.29820v1) §3–7必要，2+2+2=6。uniquehistory与buffer副本容量分责，完整transfer/mappingready，peak各batch非sameBS/onlineSLO，BS1反退；未核实现或复现。独立reader必要Source/actualowner/精确PRE通过；root已保存单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-24991` — Daily2026-10-21窗Oct20；exact-v1 §3–7/Theorem4必要域、6分，采用尺度/停止证书/call与generation分账及eqbytes反侧见本日AUTHOR R-A41。reader R196必要Source/actualowner/完整PRE通过，root已存原单段与唯一marker/本注并自读直接两侧，reader R200已一次非writer actualPOST通过并生效释放；未核实现/复现或日级。

- `SF-2026-ARXIV-2610-25933` — Daily2026-10-21窗Oct20；exact-v1 §3–4.4/C1/H1必要，2+2+2=6。保surrogate/block非jointoptimum/最终正权refit/温和LOO、Full反侧及pipeline排项/全费，未核代码/复现。core B-R9必要Source/actualowner/完整PRE原样通过，root既授AM完整段后/fixedKeys重构前原单段/本人注；作者已真实保存并完整自读新增/完整直接两侧及本人注，core B-R15唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-24890` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.24890v1) §2/4.1/4.2必要与5.1–5.3/7范围，2+1+3=6。有限bitprobe collapse/单位球/独立seed与query-conditioned必要性；保无限计算、渐近顺序、非固定codec逐例或硬件速度。root R-A14/非writer R109必要Source、实际owner、加单位球条件的完整PRE通过，现真实保存并自读完整直接两侧/本人注，非writer实际写后复核R114已通过并生效释放，仅行政同步。未核全证明/代码/复现，不预日级。

- `SF-2026-ARXIV-2610-25136` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.25136v1) §2.3–4.5必要，2+2+2=6。仅pairedpixel/attention/mask与partialIO，保无FullRecompute质量对照、短输入反慢/全费；未核代码或复现。root R-A13与非writer R107必要Source/actualowner/完整PRE通过，现真实保存并自读完整直接两侧/本人注，非writer实际写后复核R112已通过并生效释放，仅行政同步，不预日级。

- `SF-2026-ARXIV-2610-28577` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.28577v1)§3–4/5/A1–3必要域，7分，操作历史identity与分段restore差额深入。保drop非隐私、fixed配置/实数非浮点bitexact、COW/仍引用不回收、own-policy/censor/不同C峰值不可同负载外推；不授完整生产/SLO或实现验证。作者E3/B1.3与reader R32 Source/owner/PRE通过，实际写后另见当日REVIEW；未复现。

- `SF-2026-ARXIV-2605-31105` — Daily2026-06-02补Jun01；exact-v1§3/4.1/4.3/Limit/A1必要域，原5分、具体gap深入。只采固定keys拟合之后的span载体集中→全保留集合ridge重构，V闭式/K局部线性及窗口/保护集合/全费用边界；不授全局最优/未来query/免费压缩。root R14日证准入、R40必要Source/实际owner/原PRE通过；写位从跨层重构纠正到16284完整拟合段后，首句按许可承接窄修，原其它内容保留。作者真实保存后root R41实际完整新增/直接完整两侧/本人注与限定两层检查POST通过，窄位释放；本次仅行政同步，未核代码/复现。

- `SF-2026-ARXIV-2605-30574` — Daily2026-06-02补Jun01；[exact-v1](https://arxiv.org/html/2605.30574v1) §2–4及donor/伪码。仅采用保留低层/generated-span、等长位置对齐的blank-v-zero分离；四chat模型与有限任务、结构子因子尚未分离、task pass非数值等价与未测HBM/latency边界保留。6分，具体长期gap深入；root实际Source/PRE及R9非writer完整新增/直接两侧/本人note写后通过，窄位释放；未核代码/未复现。

- `SF-2026-ARXIV-2605-27740` — Daily2026-05-29补May28；[exact-v1](https://arxiv.org/html/2605.27740v1) §3.1–3.3/§4/Limitations及A/B必要核验，2+2+3=7。只采mean+query-scaled dispersion proposal与可微top-k边界适配，保GQA/all-page评分与驻留、page/token冲突、训练与runtime全费、模态边界和dense fallback；不采用峰值速度/质量联保，未核实现或复现。root必要Source/实际owner与指定两段窄位通过，作者保存正文及本注，root已实际完整新增、完整直接两侧与本人注POST通过，指定窄位释放，不预授DAY。

- `SF-2026-ARXIV-2605-26266` — Daily2026-05-28补May27；作者与独立reader实际[v1](https://arxiv.org/html/2605.26266v1)§4–6/A/B必要理论/主对照与反侧，2+2+2=6。仅key-exp/partition期望补偿，保independent uniform/noise估计、小噪Taylor/低bit过修、非E-softmax无偏或value恢复、chunk/current比例/effectivebits与约5%补偿额外E2E及全费；有限视频与teacher-forcedNLL不授通用质量/推理SLO。未核kernel/代码/复现；root授innergrouping尾/CacheGeometry前本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2026-ARXIV-2605-18226` — Daily2026-05-20补May19；[exact-v1](https://arxiv.org/html/2605.18226v1) §§2.2–5/A/C及B直接反侧，2+2+3=7。query-indexed(a,Z)字典与same-q/same-KV精确merge/实际聚类近似分开；保GQA/独立编码上下文、validation/非单调/直接反退、前处理全费和attention-only计时，不采无损、通用logK或E2E速度。Source R36与actualowner/逐字PRE R38通过；root实际保存，reader R41真实nonwriter完整新增/完整直接两侧/本人注POST通过，指定窄位生效释放，非DAY。

- `SF-2026-ARXIV-2610-13708` — [Adaptive DHiSparse exact-v1](https://arxiv.org/html/2610.13708v1) §2–3.5/Eq3–11、§4.1/4.3.1；Daily2026-10-13，2+2+2=6，具体长期缺口深入。required/optional、ready、backup-before-reclaim和query-union copy不改causal选择；8×B300作者配置，load-step填slot53s vs3s及refill等待反側保留。非writer必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核代码或复现实验。
- `SF-2026-ARXIV-2610-13778` — [ReplaySSM exact-v1](https://arxiv.org/html/2610.13778v1) §3–6/Eq4–6/Alg1–3、§7.1–7.4/T1–2；Daily2026-10-13，2+2+3=7。accepted-input buffer、output-only和read/recurrence两精度分责；GDN flush须重算u，当前read仍有误差，单H100/B300/无TP/L16/特定batch，B1近零收益與质量另測保留。非writer必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核代码或复现实验。

- `SF-2026-ARXIV-2603-12201` — 2026-03-14补查；[IndexCache exact-v1](https://arxiv.org/html/2603.12201v1) §2–4、Tables1–4、直接反侧C/D；2+2+2=6，Ch45具体差额深入。只采用独立indexer层级Full/Shared、LM-loss校准与跨层平均target分支，不授全Prefill线性、KV容量删除、全参数梯度等价或每层支持充分；cosine代理失败、任务退步、缩短训练与不同serving population近正文。root必要原源/actual owner/PRE，mar14_supplement实际独读精确必要原证、Ch45完整局部/邻接及逐字PRE通过，root只写上述两段与本注；mar14_supplement实际顺读196/198、175–215完整邻接与本注并回对原证，nonwriter POST通过，窄锁释放。未核实现/复现，不采用生产SLO，不授日级完成。

- `SF-2026-ARXIV-2603-11564` — 2026-03-14 补查；[DapQ exact-v1](https://arxiv.org/html/2603.11564v1) §3–6/Eq4–5/Tables1–4及必要A.1/B.6/C条件。只采用位置对齐synthetic probe→TopK→discard/reset路径，不把response-attention proxy作因果oracle或位置当唯一因素。Summary质量、窗口非单调、single H20/nativeHF的batch1吞吐与TTFT反退近正文，不授在线SLO/page回收或长输出动态eviction。mar14_supplement 必要Source/Ch45差额及两段提案、root必要原证与实际future utility完整局部/PRE通过后窄写，6分；mar14_supplement 实际顺读新增与完整局部、本人末注并回对原证，非writer POST通过。未核代码或复现，不授日级完成。

- `SF-2026-ARXIV-2603-11504` — 2026-03-14 补查；[LongFlow exact-v1](https://arxiv.org/html/2603.11504v1) §3/Eq2–10、Appendix A.1、Algorithm1与Table1/Fig3。只采用当前贡献 proxy 与固定 slot 融合分支；删除后的归一化反例、L1/L2目标差异、临时score、FP32指数范围及质量回退近正文。单 A10040GB/Qwen3-1.7B、512输入/16K输出、3200预算的最大可容纳batch对照，不授同并发11.8倍或生产SLO。mar14_supplement 必要 Source/具体 owner 提案、root实际原证与Ch45完整局部/Ch44/46交接PRE通过后窄写；mar14_supplement 实际顺读新增两段、完整局部与本人末注并回对原证，非writer POST通过，不授日级完成。未核代码或复现。

- `SF-2026-ARXIV-2601-04359`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04359v1) §3.1–3.4/Eq4–9、§4.1–4.4/Table1–3。采用condition固定quota/temporal预算、masked物理删除与3D位置分责，不采用Eq9 metadata即可修cached K、quota3/W与Wbmin>1的唯一FIFO实现或无损保证。Lumos1-3B/672×384、160VBenchI2V+Qwen32B改写、A40/H200、24/48帧；24帧部分I2V/美学退步，48帧FullKV OOM及拟合下界不作实测速率，precision/batch/concurrency/SLO未充分披露。root窄写；jan10_books_audit实际必要源、正文/完整局部邻接与末注独立POST通过，未复现。

- `SF-2026-ARXIV-2602-21547`：[v1 §4 / Definition 2 与 DetectParent](https://arxiv.org/html/2602.21547v1)。采用 topic×item-structure eviction sensor，限定为语义 query cache 的 replacement 类比而非 KV 正确性；bounded resident-parent proxy、权重反侧与全链费用保留。非原 packet 作者必要原证/owner PRE 完成；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2602-10238` — Daily `2026-02-13`；[KVP exact-v1](https://arxiv.org/pdf/2602.10238v1) §3–4、必要 PDF p1/7/15/16。2+1+2=5，离线未来标签→K/V/position-only 排名差额深入；不采用预算嵌套的普遍最优性、Eq3.4末位 index 或570×端到端收益，mask质量与物理释放分账。未核代码或复现；root必要源/实际owner写前通过，root实际正文/前后邻接及末注非作者POST通过，窄锁释放，不授日级Gate。

- [ATTUNER v1](https://arxiv.org/pdf/2609.36722v1) §3–5、Appendix D.2/E；Daily 2026-09-30。Query-only adaptation 保留 artifact KV，不保证完整计算等价；warm-cache TTFT 与离线成本分账。未复现，其他 Attention 架构与混合 artifact 未验证。

- `SF-2026-ARXIV-2604-22782`（Status: Experimental）：[Stochastic KV Routing exact-v1](https://arxiv.org/html/2604.22782v1) §3.1.3–3.2、§4.1–4.3、Limitations；Daily 2026-04-28。采用训练期随机跨层 K/V 来源→部署期确定留存集合的职责分离，不称推理时随机自适应或无信息损失。Qwen3-1.7B loss、QA 部分退步与单 GPU/batch1/8K 成本只属受测范围；MoE/时间淘汰/量化组合及服务 SLO 未证。root 已独立完成 source→owner，并实际顺读新增正文、邻接与本 note，写后通过；未复现实验，不代表当日日级 Gate。

- `SF-2026-ARXIV-2604-20920` — [Gist Sparse Attention v1](https://arxiv.org/html/2604.20920v1)，§3.1–3.4/Eq5–9、§4.1–4.2/Table3及选择变体：gist routing→selected gist+raw KV；活跃预算≠原 KV 驻留，GQA union/首层 bypass/训练 mask 绑定。source→owner 非作者 apr02 通过；实际正文写后待 root 核验；未复现实验，不采用无损或普遍 serving 加速。

- `SF-2026-ARXIV-2604-10044`（Experimental）：[LoopGuard v1](https://arxiv.org/html/2604.10044v1) §4.2–4.3/5.2–5.4/6.1/6.3–6.5。采用多信号持续触发→一致KV索引干预→cooldown分支，不称exact reset；诱发LoopBench、greedy三次同输出、长度标签与单QA边界保留。正常重复/遗漏证据/监测成本与FullKV或中止回退具体。apr01必要源→实际owner采用通过；真实正文及相邻衔接已由apr01非作者实际写后通过，未复现实验。

- `SF-2026-ARXIV-2604-10539`（Experimental）：[v1 §4.1–4.5、§5.1/5.3.2](https://arxiv.org/html/2604.10539v1)。采用 key-locality 物理页、GQA union、host gather/bulk PCIe/device scatter 分责，不改变 causal row identity；动态索引、staging/近似质量、TT2T≠TTFT与query成本保留。作者 PCIe A100/H100、64 CPU threads/有限模型任务不推生产SLO。apr01 必要源→实际 owner 写前通过，apr01 已顺读实际正文和相邻衔接，写后独立通过；未复现实验。

- `SF-2026-ARXIV-2604-16864`：[exact-v1](https://arxiv.org/html/2604.16864v1)，Daily 2026-04-21；III.A–C/Algorithm1、V.A–B，PDF v1 配置。采用 mixed dense/nonzero/metadata pool、signed map 与 phase 再压缩；sink/local dense、K/V/model 敏感性和压缩税保留，不将 attention 对照倍数外推总生成或 SLO。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。
- `SF-2026-ARXIV-2604-16883`：[exact-v1](https://arxiv.org/html/2604.16883v1)，Daily 2026-04-21；§3 Eq3–5、§4.1–4.3、§5/PDF v1。采用逐步跳读但不 eviction 的容量/流量分账，单次界非全生成保证；RTX PRO6000/bf16、长短上下文与质量反例保留。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-13226`（Experimental）：[exact-v1](https://arxiv.org/html/2604.13226v1) §3.1–3.2/§4.1–4.5。冻结base/全局Header+Trailer离线续写蒸馏，不恢复文档完整因果KV；单A10080GB、模型BF16/wrapperFP32、Qwen MusiQue质量差距与单域/跨域表分开。成本含离线训练/新文档缓存、额外row与传输，未披露生产SLO；摘要模型身份差异不外推。root必要来源/实际owner采用通过，实际正文待写后非作者复核，未复现实验。
- `SF-2026-ARXIV-2604-09852`，Experimental：[exact-v1](https://arxiv.org/html/2604.09852v1) §4–5、§6.1–6.2/Table1、3；只采用 summary text 与 context-conditioned summary KV 的恢复非等价。AIME24、Qwen3-8B/32K、不同重复次数不能证明严格因果幅度；作者240并发/单B200配置不外推通用SLO，precision等未披露条件不补造。apr01 必要源/owner提案及实际正文与相邻交接的写后独立核验通过。

- `SF-2026-ARXIV-2604-14889` — [MemoSight v1](https://arxiv.org/html/2604.14889v1)，Daily `2026-04-17`。采用 §3.1–3.3 的 foresight 隔离→memory/boundary 读出→raw step KV 回收；必要 Table 1/§5.1–5.3 保留压缩质量和 MTP 反例，明确历史 memory 仍增长、Peak 非全进程 VRAM。前置必要原文/owner 非作者 PASS 复用 `V3_ORDINARY_TEN_TWO_INDEPENDENT_AUDIT.md` §5；root已重开必要v1/实际正文及两侧交接写后独立PASS，真实整合；Ch45锁释放。

- `SF-2026-ARXIV-2604-13556`（Status: Experimental）：官方 exact-v1 §3–4/Tables1–2；采用先混合再缓存、训练架构共享与 runtime residual 重构的差异。1.1B/100B-token/32H800 的受限训练与 H20 max-throughput 不同 batch 分账，不采用通用 Prefill、SLO 或最优 scale 保证。正文在跨层共享主线，待非作者写后核。https://arxiv.org/html/2604.13556v1

- `SF-2026-ARXIV-2604-12056`（Experimental）：[exact-v1](https://arxiv.org/html/2604.12056v1) §2.1–2.2、§3–5/§7。固定prefix、query条件output+LSE派生缓存、active-query union与online-softmax合并；不采§4.4完整block union≤active-count×k的缺桥普遍界。Trado4B/8B、SDAR8B、block16/32、batch1；A6000/RTX5090仅attention微基准，短prefix/首轮dense/QUEST局部更优边界；非端到端SLO。6分实际缺口深入；必要源/owner非作者复核通过（apr02），实际正文及相邻交接写后非作者复核通过（root）；未复现实验。

- `SF-2026-ARXIV-2604-08584`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.08584v1) §3–4。Query-centroid→Top-L table，不是KV总状态固定容量；三7B/8B模型、双EPYC7513/1TiB RAM、1或4A100。Table3 step2 schedule 50.81 vs Full52.41 与“所有差距≤0.6”表述不一致；CPU–GPU 8K/16K相对H2O0.88×/0.97×，质量和收益非全面。生产并发、SLO和完整精度条件未建立，不采用泛化加速数字；未复现实验，root已实际重开必要原文、正文与相邻链路，写后非作者采用通过。
- `SF-2026-ARXIV-2604-08585`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.08585v1) §3–5。Anchors→context-aware query→critical-layer token selection→layerwise selective recompute/prefetch。A10080GB、Llama3.1-8B/Qwen3-8B/Mistralv0.3-7B、Musique/2WikiMQA/HotpotQA，平均ROUGE/TTFT；QCAll/QCLast为emulated variants，40%recompute不是普遍质量保证。Causal mask合法访问不等于语义exact，完整线上长度/并发/precision/SLO未披露；未复现实验，root已实际重开必要原文、正文与相邻链路，写后非作者采用通过。

- `SF-2026-ARXIV-2604-06370`，Status: Experimental：[exact-v1](https://arxiv.org/html/2604.06370v1) §3.2 明确共享 base 从第二层起 mathematically lossy；§5.1–5.3/Algorithm1 是 base/residual 两类状态、独立驱逐、SRAM 重构与共同 softmax；§7.1–7.4 给出硬件/合成公共 prefix/adapter rank、轻载反收益与有限 F1 质量切片。采用的是状态分解和执行取舍，不采用残差连接保证无累计误差、无损共享或通用加速；root 已实际重开必要原文、正文和邻接完成写后独立核验。

- [2604.05438v1](https://arxiv.org/html/2604.05438v1)，Experimental；§4–8。原标题为Top-K Retrieval with Fixed-Size Linear-Attention Completion，不继承后版Residual-Mass题名/模型。采用exact/residual减除及joint normalization；Llama3.2-1B、Qwen3-1.7B、长度专用phi、固定读预算与匹配总读预算须区分，穷举selector不证明ANN端到端加速，生产并发/SLO未披露。

- `SF-2026-ARXIV-2609-27981`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2609.27981v1) §3.1–3.2 定义配对完整 KV 的请求级效用差、预先固定的策略序列、task-uniform 校准与 full-KV fallback；§4–5 在 Llama-3.1-8B/Mistral-7B、LongBench/RULER-32K 与若干淘汰器上验证选择差异；§7 限定独立同分布校准、声明的任务混合和无 serving 端到端时延/吞吐实验。有限样本结论不是逐请求、任意线上分布或绝对任务质量保证。

- [Temporal Aggregation and Ranking Preservation — 2609.03515v1](https://arxiv.org/html/2609.03515v1)（Status: Experimental）：§3、§5及Appendix E/F。采用rank、refresh、逐层/跨步状态更新的区别；不采理想固定token/iid排名界作为实际插入淘汰保证。主实验Llama-3.1-8B/Qwen2.5-7B、H100/H200、90% decode压缩；保留Score-Free的MultiNews退化及跨架构多证据失败。无运行复现，不推通用吞吐或生产并发。
- [GrowPage — 2609.03494v1](https://arxiv.org/html/2609.03494v1)（Status: Experimental）：§3–4、Appendix E/H，采用request容量提议与allocator、hold-slot与physical-page分责。单次attention有界误差不保证后续生成；双8B/A100实验中质量并非无损，fallback/preemption增多。未披露实现代码及完整在线SLO，不采生产能力或最佳容量保证。

- `SF-2026-ARXIV-2602-20732` — Daily `2026-02-26`；[CHESS exact-v1](https://arxiv.org/html/2602.20732v1) §3.1–3.3/4.1–4.3/5.1–5.3与AppC，2+2+3=7深入。实际全部层级节点单GEMM再父子mask，纠正原段“粗筛省细节点评分/减少selectionmetadata”的过度解释；sharedview非零metadata费，entropy/varentropy离线99th触发非truth，选择刷新不授exact causal恢复，quality/syntheticperf及费用回退近正文。root实际必要源/owner PRE通过并仅授自身段+note窄修正锁；作者已顺读正文及完整邻接、限定diffcheck；root actual196正文、完整190–205及自身1726末注POST通过，窄锁释放。实际纠错整合，不计Existing。未核代码/复现，非日级Gate。
- `SF-2026-ARXIV-2602-22603`（Status: Experimental）：exact-v1 的 §3.1～3.4 定义并行 auxiliary branch、model-driven cursor eviction、训练数据与开销，§4.1～4.7 给出作者 agent workload 的结果和 serving 分析，§5 明确限制；它不证明模型能知道未来 utility，也不授权模型直接删除 physical KV。https://arxiv.org/html/2602.22603v1
- `SF-2026-ARXIV-2602-23200`（Status: Experimental）：exact-v1 的 §4、§4.1～4.4 定义 hybrid mode、高精度窗口、K normalization 与 inner-dimension layout，§5.1～5.3/§6 给出质量、cache size、latency 和消融，§7 不证明跨硬件、kernel、模型或 workload 的普遍最优。https://arxiv.org/html/2602.23200v1

- IntentKV（arXiv:2606.09916v1；Status: Experimental）：用于把 QueryMemory 与 sentinel slot-map eviction 纳入跨 turn KV identity；证据限于作者模型/BCP/8k budget，不证明生产 latency、通用 intent 或安全语义保持。https://arxiv.org/html/2606.09916v1

- TwinKV（固定预算内 donor/orphan membership swap；Status: Experimental）：https://arxiv.org/abs/2608.27128v1
  - 证据边界：作者模型与任务支持在既有 pruning 后按 pairwise redundancy 换回部分重要 orphan、换出冗余 donor；不证明该
    redundancy 是因果 token importance，也不保证 repair scan 在所有 context、batch、hardware 与 SLO 下偿还成本。

- Stage-Replay（arXiv:2607.28495v1；Status: Experimental）：https://arxiv.org/html/2607.28495v1
  - 证据边界：exact-v1 的 fixed-prefix precision control 与双向 all-layer cache transplant 支持 KV construction path 是所测 stage divergence 的充分 carrier；不证明 K/V、特定 layer 或 kernel 是唯一根因，也不支持跨模型、跨实现直接外推。

- KAP（structured retrieval / graph prior 到 versioned physical KV access plan；Status: Experimental）：https://arxiv.org/html/2607.24260v1

- Compute Globally, Materialize Locally（arXiv:2607.23693v1；Status: Experimental；event-time commit `d1bdc97b36bed8321d9a94a6d04f168f6cd64750`）：https://arxiv.org/html/2607.23693v1
  - 证据边界：支持所测 model/payload 的 donor-swap causal channel 与 sparse event-KV contract；不证明无损恢复、任意 source 可省略、跨模型 composability 或生产 SLO。

- Adaptive Filtering for KV Cache（structural-role correction to attention utility；Status: Experimental）:
  https://arxiv.org/abs/2607.13205v1

- KV-PRM（compatible verifier 对 generation KV 做只读 score readout；Status: Experimental）：
  https://arxiv.org/abs/2607.09153v1

- Fractal KV-Cache Archives（量化后 symbol stream 的无损 archive；Status: Experimental）:
  https://arxiv.org/abs/2607.07144v1

- Selective KV Cache Protection（状态敏感可靠性预算；Status: Experimental）: https://arxiv.org/abs/2607.29076
- An Internet for the KV Cache（分布式 KV 身份与控制面；Position Paper）: https://arxiv.org/abs/2608.01526
- RaBitQCache（低精度无偏 estimator、adaptive Top-p 与 phase-aware indexing；Status: Experimental）:
  https://arxiv.org/html/2606.31519v1
- Spend Bits Where Queries Look（query-conditioned attention-preserving quantization；Status: Experimental）: https://arxiv.org/abs/2608.04074
- DistillCache（KL-guided learned eviction；Status: Experimental）: https://arxiv.org/abs/2608.08878
- Pallas（预测式跨节点 KV migration；Status: Experimental）: https://arxiv.org/abs/2608.16477

- KVarN（autoregressive KV quantization feedback；Status: Experimental）: https://arxiv.org/abs/2606.03458

- TriAttention（pre-RoPE calibrated KV eviction；Status: Experimental）: https://arxiv.org/abs/2604.04921
- CodeComp（semantic/structural code KV compression；Status: Experimental）: https://arxiv.org/abs/2604.10235
- Query-Visibility KV Compression Audit（query-aware 与 reusable query-agnostic protocol boundary；Status: Experimental）：
  https://arxiv.org/abs/2607.11942v1
- MemDecay（Agent typed semantic region、pinning 与 calibrated decay；Status: Experimental；含未 pinned 负结果）：
  https://arxiv.org/abs/2607.10582v1

Primary-source entry points：

- FreqDepthKV（frequency-guided adjacent-layer sharing；Status: Experimental）:
  https://arxiv.org/abs/2607.06519v1
- DepthWeave-KV（token-adaptive cross-layer residual factorization；Status: Experimental）:
  https://arxiv.org/abs/2607.06523v1
- Multi-Query Attention: https://arxiv.org/abs/1911.02150
- GQA: https://arxiv.org/abs/2305.13245
- PagedAttention / vLLM: https://arxiv.org/abs/2309.06180
- DeepSeek API Context Caching（官方 token hit/miss 口径与 exact-prefix persistence）:
  https://api-docs.deepseek.com/guides/kv_cache/
- "Crystal-KV: Efficient KV Cache Management for Chain-of-Thought LLMs via Answer-First Principle"
  （Status: Experimental；作者 artifact 未公开，且无线上 arrival、tail SLO 或跨实现复现）:
  https://arxiv.org/abs/2601.16986
- "KVzap: Fast, Adaptive, and Faithful KV Cache Pruning"（Status: Experimental；尚无 engine
  wall-clock evidence）: https://arxiv.org/abs/2601.07891
- HeteroCache（head-aware tiering 与 drift-triggered recall；作者实验边界）:
  https://arxiv.org/abs/2601.13684
- Fast KVzip（learned eviction 的独立复现分支；未形成超出本章既有机制的新结论）:
  https://arxiv.org/abs/2601.17668
- TAPPA（temporal predictability 到 layer-sensitive KV budget；Status: Experimental）:
  https://arxiv.org/abs/2601.21709
- FASA（frequency-aware selector + CPU-staged KV；Status: Experimental）: https://arxiv.org/abs/2602.03152
- OSCAR（attention-distortion-aware KV quantization；Status: Experimental）:
  https://arxiv.org/abs/2605.17757
- ThriftAttention（selective mixed-precision attention；Status: Experimental）:
  https://arxiv.org/abs/2605.23081
- Voxtral Realtime（native streaming 与 resumable serving；Status: Experimental）:
  https://arxiv.org/abs/2602.11298
- ResKV（exact main + approximate residual；Status: Experimental；单机受限证据）:
  https://arxiv.org/abs/2607.29591
- DualDecoder（由相邻 provisional token 预测 sparse KV 并执行 layer-aware prefetch；Status: Experimental）:
  https://arxiv.org/abs/2607.26475v1
- WitCert（KV quantization 的运行时 attention-risk meter 与 gating；Status: Experimental）:
  https://arxiv.org/abs/2607.28699v1
- VarRate（request-specific water-filled KV rank allocation；Status: Experimental）:
  https://arxiv.org/abs/2607.15498
- Regularize or Localize（training-time K/V geometry × quantizer joint contract；Status: Experimental；小模型/模拟量化，不证明部署收益）:
  https://arxiv.org/abs/2607.17019v1

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-23581` — Daily2026-06-24补Jun23；2+2+2=6，Kamera exact-v1 §2–6/8/A/B/C1/C6/D必要；仅全层conditioning deficit feature补丁与RoPE分责，保formingforward/SVD、新context重形成、stale有害/非全生成exact及全费。未核代码/复现；root R11必要Source/PRE通过，实际SAVE/POST只据本日canonical后到层，不授日级完成。
- `SF-2026-ARXIV-2606-23961` — primary `arXiv:2606.23961v1`; Method=`arXiv:2606.23961v1 — §2 Nexus Sampling; §2.2 Nexus Scoring; §2.3 Weighted Reservoir Block Selection`; Evaluation=`arXiv:2606.23961v1 — §5 Experiments; §5.1 Setup; §5.2–§5.6 Results and Ablations`; non-proof=`arXiv:2606.23961v1 — §7 Conclusion; §A.5 Eviction Quality Under Approximate Future Utility`; fallback=该 family 的 failure pressure 是：To address this challenge, we propose Nexus Sampling, a training-free eviction method that pairs Nexus scoring, an iterative walk over direct attention that surfaces bridge tokens, with weighted reservoir sampling, which retains tokens with inclusion probability in place of deterministic top-$K$. 披露的 evaluation signal 是：Theoretically, we show that Nexus Sampling dominates deterministic top-$K$ in long-run survival of subtly important tokens. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；cache identity 或误差预算失配时清空该路径并回到未压缩/重算 KV。旧路径在其原约束成立时继续共存。
- `SF-2026-ARXIV-2606-24033` — primary `arXiv:2606.24033v1`; Method=`arXiv:2606.24033v1 — §RoPE-Aware Bit Allocation for KV-Cache Quantization; §1 Introduction [RoPE-Aware Bit Allocation for KV-Cache Quantization exact-v1 method boundary]`; Evaluation=`arXiv:2606.24033v1 — §6.3 Downstream Evaluation`; non-proof=`arXiv:2606.24033v1 — §7 Conclusion`; fallback=该 family 的 failure pressure 是：Under RoPE, however, a key's contribution to a future attention logit decomposes into a position-dependent sum over two-dimensional frequency blocks. 披露的 evaluation signal 是：On a single H800 GPU with Qwen2.5-3B-Instruct, packed K3V3 achieves 3.24x KV-cache compression with fp16-comparable quality, runs 1.34x faster than fp16 FlashAttention2 at 128K context, reduces peak memory from 56.31 GB to 19.85 GB, and remains feasible at 256K and 512K where fp16 OOMs. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；cache identity 或误差预算失配时清空该路径并回到未压缩/重算 KV。旧路径在其原约束成立时继续共存。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24467: `arXiv:2606.24467v1`; exact-v1 URL=`https://arxiv.org/html/2606.24467v1`; Method=`https://arxiv.org/html/2606.24467v1 — §3 CompressKV; Retrieval Head Identification; Layer-Adaptive Allocation`; Evaluation=`https://arxiv.org/html/2606.24467v1 — §4 Experiments; LongBench/NIAH; Memory and Latency`; Non-proof=`LongBench/NIAH 与选定模型不证明所有 head 都稳定承载语义检索；head drift、低命中或质量回退时恢复更大 cache/全 KV，与 quantization/prefill acceleration 仅证明可组合。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26472**：Primary `arXiv:2606.26472v1`；Method `https://arxiv.org/html/2606.26472v1 — §Epiphany score from forward-pass representation change; attention-matrix-free eviction`；Evaluation `https://arxiv.org/html/2606.26472v1 — §Long-reasoning cache/quality evaluation and 16x feasible-context claim`；未证明边界 `https://arxiv.org/html/2606.26472v1 — §Model/task transfer and representation-score drift are unproved; quality regression requires full-KV fallback`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-KV-QUANT-ALIGNMENT-COLLAPSE:start -->
- `SF-KV-QUANT-ALIGNMENT-COLLAPSE` — Daily `2026-06-02`；primary `arXiv:2606.09864v1`；Books review `books-review:SF-KV-QUANT-ALIGNMENT-COLLAPSE`。

  **已吸收的语义增量：** 把 alignment behavior 与 refusal evaluator 加入 KV precision artifact 的 release contract。
<!-- daily-books-trace:SF-KV-QUANT-ALIGNMENT-COLLAPSE:end -->

<!-- daily-books-trace:SF-SPARSEX-SEGMENT-KV:start -->
- `SF-SPARSEX-SEGMENT-KV` — Daily `2026-06-02`；primary `arXiv:2606.01751v1`；Books review `books-review:SF-SPARSEX-SEGMENT-KV`。

  **已吸收的语义增量：** 增加 position-aligned segment reuse、selective correction 与 dense fallback。
<!-- daily-books-trace:SF-SPARSEX-SEGMENT-KV:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-06256:start -->
- `SF-2026-ARXIV-2606-06256` — Daily `2026-06-05`；primary `arXiv:2606.06256v1`；Books review `books-review:SF-2026-ARXIV-2606-06256`。

  **已吸收的语义增量：** Head-aware reuse plus segmented paging changes long-context KV identity, page layout and execution rather than only model quality.
<!-- daily-books-trace:SF-2026-ARXIV-2606-06256:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-07878:start -->
- `SF-2026-ARXIV-2606-07878` — Daily `2026-06-06`；primary `arXiv:2606.07878v1`；Books review `books-review:SF-2026-ARXIV-2606-07878`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-07878:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15157:start -->
- `SF-2026-ARXIV-2606-15157` — Daily `2026-06-14`；primary `arXiv:2606.15157v1`；Books review `books-review:SF-2026-ARXIV-2606-15157`。

  **已吸收的语义增量：** KV compression 应把 eviction method 与 budget allocation 都提升为 layer-wise heterogeneous decision，而不是全层单策略同预算。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15157:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15621:start -->
- `SF-2026-ARXIV-2606-15621` — Daily `2026-06-15`；primary `arXiv:2606.15621v1`；Books review `books-review:SF-2026-ARXIV-2606-15621`。

  **已吸收的语义增量：** counterfactual token-credit replay必须区分verified decode-time KV resume、replica noise floor与prefix re-feed；re-feed不是state replay
<!-- daily-books-trace:SF-2026-ARXIV-2606-15621:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17107:start -->
- `SF-2026-ARXIV-2606-17107` — Daily `2026-06-15`；primary `arXiv:2606.17107v1`；Books review `books-review:SF-2026-ARXIV-2606-17107`。

  **已吸收的语义增量：** KV cache应被视为prefill写入的memoized downstream conclusions；edit需append erratum，compose需RoPE reposition与identity-compatible splice
<!-- daily-books-trace:SF-2026-ARXIV-2606-17107:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16135:start -->
- `SF-2026-ARXIV-2606-16135` — Daily `2026-06-16`；primary `arXiv:2606.16135v1`；Books review `books-review:SF-2026-ARXIV-2606-16135`。

  **已吸收的语义增量：** 多轮 serving 可在同机异构模型间借用 idle HBM/NVLink 保存 hot prefix，但 cache identity、donor pressure 与回收优先级必须由控制面持有
<!-- daily-books-trace:SF-2026-ARXIV-2606-16135:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16824:start -->
- `SF-2026-ARXIV-2606-16824` — Daily `2026-06-16`；primary `arXiv:2606.16824v1`；Books review `books-review:SF-2026-ARXIV-2606-16824`。

  **已吸收的语义增量：** coding-Agent KV workload 的 prefix reuse、branching 与长 idle gap 不同于聊天；cache manager 应按 repository/session lineage 与 reuse horizon 调度
<!-- daily-books-trace:SF-2026-ARXIV-2606-16824:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17034:start -->
- `SF-2026-ARXIV-2606-17034` — Daily `2026-06-16`；primary `arXiv:2606.17034v1`；Books review `books-review:SF-2026-ARXIV-2606-17034`。

  **已吸收的语义增量：** localized context erasing 应在 KV state 上学习受控 steering，并以旁观 token drift 与下游行为验证删除范围
<!-- daily-books-trace:SF-2026-ARXIV-2606-17034:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17872:start -->
- `SF-2026-ARXIV-2606-17872` — Daily `2026-06-17`；primary `arXiv:2606.17872v1`；Books review `books-review:SF-2026-ARXIV-2606-17872`。

  **已吸收的语义增量：** KV compression policy 要把 safety-critical refusal state 作为 offline anchor，并以 soft retention penalty约束 eviction；平均 attention/quality proxy 不能拥有安全状态。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17872:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19667:start -->
- `SF-2026-ARXIV-2606-19667` — Daily `2026-06-18`；primary `arXiv:2606.19667v1`；Books review `books-review:SF-2026-ARXIV-2606-19667`。

  **已吸收的语义增量：** RAG evidence set 不变时，可用近期 evidence-sequence prefix tree 重排证据，让集合重叠转成 token-prefix 重用；retriever 仍拥有 relevance，scheduler 只拥有顺序。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19667:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19746:start -->
- `SF-2026-ARXIV-2606-19746` — Daily `2026-06-19`；primary `arXiv:2606.19746v1`；Books review `books-review:SF-2026-ARXIV-2606-19746`。

  **已吸收的语义增量：** `SAC: Disaggregated KV Cache System for Sparse Attention LLMs with CXL` 路由到 `INFER-KV-CACHE`：dense-attention 时代的 RDMA 全 prefix 搬运被改为 CXL cache-line top-k 按需读取：prefill 把 KV 写入共享池，scheduler 按设备分配请求，decode GPU 只取 sparse attention 选中的条目；KV owner 从单 GPU/整块传输变成 CXL pool 与调度器协同。失败时仍需本地 DRAM/RDMA 路径，代价是 CXL 拓扑、细粒度访问和设备争用。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19746:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20474:start -->
- `SF-2026-ARXIV-2606-20474` — Daily `2026-06-19`；primary `arXiv:2606.20474v1`；Books review `books-review:SF-2026-ARXIV-2606-20474`。

  **已吸收的语义增量：** `UltraQuant: 4-bit KV Caching for Context-Heavy Agents`：旋转codebook与CDNA4原生FP4+UE8M0是质量/执行取舍分支，group32 metadata计入4.25bit；论文固定首末两层BF16，未证明按request动态回退。联合验质量、真实kernel与cache驻留；cache受压下TTFT收益不等所有请求加速，保高精度/FullKV回退。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20474:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21238:start -->
- `SF-2026-ARXIV-2606-21238` — Daily `2026-06-20`；primary `arXiv:2606.21238v1`；Books review `books-review:SF-2026-ARXIV-2606-21238`。

  **已吸收的语义增量：** KV cache 可按对话、batch 与访问热度自适应分区；partition version、迁移成本与 miss fallback 必须进入 cache control state
<!-- daily-books-trace:SF-2026-ARXIV-2606-21238:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21633:start -->
- `SF-2026-ARXIV-2606-21633` — Daily `2026-06-20`；primary `arXiv:2606.21633v1`；Books review `books-review:SF-2026-ARXIV-2606-21633`。

  **已吸收的语义增量：** 长上下文 retrieval 可把 cold state 分层到 CPU 并用 GPU kernel 协同读取，但 index/cache identity 与传输重叠决定真实收益
<!-- daily-books-trace:SF-2026-ARXIV-2606-21633:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-00760:start -->
- `SF-2026-ARXIV-2607-00760` — Daily `2026-07-02`；primary `arXiv:2607.00760v1`；Books review `books-review:SF-2026-ARXIV-2607-00760`。

  **已吸收的语义增量：** 新增证据边界：KV compression can jointly vary retained token count and per-token feature rank instead of treating eviction and quantization as isolated policies. This enlarges the quality-capacity search space but requires a packed physical layout, fused consumer kernel, background encoding, strategy versioning and fragmentation control; a logical compression ratio without these paths is not a serving gain. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L413`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-00760:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-01299:start -->
- `SF-2026-ARXIV-2607-01299` — Daily `2026-07-03`；primary `arXiv:2607.01299v1`；Books review `books-review:SF-2026-ARXIV-2607-01299`。

  **已吸收的语义增量：** 新增证据边界：For hybrid attention, reusable state is not always a list of per-token KV. A linear-attention segment may need both zero-state result and cumulative transition operator so segments compose in order; sparse full-attention layers then need bounded seam repair. This enables position-independent reuse but adds operator identity, numerical drift, seam policy, composition order and fallback semantics. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L584`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-01299:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-01520:start -->
- `SF-2026-ARXIV-2607-01520` — Daily `2026-07-03`；primary `arXiv:2607.01520v1`；Books review `books-review:SF-2026-ARXIV-2607-01520`。

  **已吸收的语义增量：** 新增证据边界：KV compressibility is context- and query-family-dependent rather than a fixed ratio. Response covariance gives a graded spectral risk boundary: fast decay permits sparse summaries, while lookup-like or flat-tail contexts impose a near-full-cache lower bound. The theorem does not predict final semantics or remove runtime validation, but it explains when compression should abstain and why FullKV remains necessary. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L650`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-01520:end -->

<!-- daily-books-trace:SF-2026-TP-VS-KV:start -->
- `SF-2026-TP-VS-KV` — Daily `2026-08-26`；primary `arXiv:2608.23962v1`；Books review `books-review:SF-2026-TP-VS-KV`。

  **已吸收的语义增量：** 新增统一 feasibility 顺序、共存边界及 simulator evidence 限制，不保留作者成本倍数。
<!-- daily-books-trace:SF-2026-TP-VS-KV:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-09916:start -->
- `SF-2026-ARXIV-2606-09916` — Daily `2026-06-07`；primary `arXiv:2606.09916v1`；Books review `books-review:SF-2026-ARXIV-2606-09916`。

  **已吸收的语义增量：** Cross-turn QueryMemory controls live-token retention while slot-map redirection preserves surviving rows, RoPE phase, and prefix-cache identity during eviction. 只补这一条机制、non-proof 与旧路径共存边界。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09916:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-31519:start -->
- `SF-2026-ARXIV-2606-31519` — Daily `2026-07-01`；primary `arXiv:2606.31519v1`；Books review `books-review:SF-2026-ARXIV-2606-31519`。

  **已吸收的语义增量：** 新增证据边界：固定 Top-k 只约束 token 数，无法随不同 layer、head 与任务的 attention mass 改变预算。RaBitQCache 用随机旋转后的 1-bit Key 索引、校正因子和 INT4 Query scan 构造带误差界的无偏 proxy，据此按累计 attention mass 执行 Top-p，再只读取选中 KV 与局部窗口；Prefill 异步建索引、Decode lazy update 把 estimator 开销放进 phase-aware runtime。新增代价是在 KV FP16、校正因子 FP16、D=128 的论文 case study 中约 3.5% 的索引空间、线性索引扫描、p/分布假设与不规则选择执行，且 estimator guarantee 不等于最终语义质量保证。 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L228`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2606-31519:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06519:start -->
- `SF-2026-ARXIV-2607-06519` — Daily `2026-07-08`；primary `arXiv:2607.06519v1`；Books review `books-review:SF-2026-ARXIV-2607-06519`。

  **已吸收的语义增量：** 新增证据边界：Exploit adjacent-layer correlation without assuming uniform redundancy: share low-frequency depth components, retain sparse layer-specific residuals, and route each head among shared, residual and exact cache modes using prompt-local attention-logit reconstruction evidence. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L358`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06519:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-06523:start -->
- `SF-2026-ARXIV-2607-06523` — Daily `2026-07-08`；primary `arXiv:2607.06523v1`；Books review `books-review:SF-2026-ARXIV-2607-06523`。

  **已吸收的语义增量：** 新增证据边界：Represent neighboring-layer K/V with shared low-rank bases, then allocate token-specific residual rank from online attention-output error rather than a uniform cache budget; fuse basis lookup, residual dequantization and projection to avoid returning all savings as decode overhead. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L358`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-06523:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-07144:start -->
- `SF-2026-ARXIV-2607-07144` — Daily `2026-07-09`；primary `arXiv:2607.07144v1`；Books review `books-review:SF-2026-ARXIV-2607-07144`。

  **已吸收的语义增量：** 新增证据边界：A lossy feed quantizer first maps KV into symbol codes; a contractive symbolic map then serializes that quantized code stream into an archive with periodic anchors. The archive is lossless only relative to the codes, supports append and position access without decoding the whole prefix, and can serve as a structural suffix-similarity index. It does not reconstruct the original FP16 KV without quantization error. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L508`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-07144:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-09153:start -->
- `SF-2026-ARXIV-2607-09153` — Daily `2026-07-13`；primary `arXiv:2607.09153v1`；Books review `books-review:SF-2026-ARXIV-2607-09153`。

  **已吸收的语义增量：** 新增证据边界：Keep the generator's exact KV cache alive at the scoring boundary, switch to a compatible LoRA verifier adapter, append one verify token, attend that query over the existing K/V, and map the next-token logits for '+' and '-' to a process score. The readout advances only a query token rather than re-running a length-L prefill. The paper also explores differentiating through KV for steering, but that branch is preliminary and must not be merged with the verified read-only scoring mechanism. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L116`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-09153:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-10582:start -->
- `SF-2026-ARXIV-2607-10582` — Daily `2026-07-14`；primary `arXiv:2607.10582v1`；Books review `books-review:SF-2026-ARXIV-2607-10582`。

  **已吸收的语义增量：** 新增证据边界：An Agent orchestrator supplies typed semantic region labels and explicit pinning policy; the inference runtime combines those priors with calibrated decay and observed attention to make page-level KV eviction decisions. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L307`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-10582:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-13205:start -->
- `SF-2026-ARXIV-2607-13205` — Daily `2026-07-16`；primary `arXiv:2607.13205v1`；Books review `books-review:SF-2026-ARXIV-2607-13205`。

  **已吸收的语义增量：** 新增证据边界：The method labels structural roles, diagnoses attention allocation by role and applies adaptive role-aware correction before selection, retaining semantic leaves rather than structural scaffolding under tight budgets. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-13205:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-15498:start -->
- `SF-2026-ARXIV-2607-15498` — Daily `2026-07-17`；primary `arXiv:2607.15498v1`；Books review `books-review:SF-2026-ARXIV-2607-15498`。

  **已吸收的语义增量：** 新增证据边界：Alternative Branch: delete low-salience tokens/uniform rank -> salience-weighted variable rank with nonzero token floor 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-15498:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-17019:start -->
- `SF-2026-ARXIV-2607-17019` — Daily `2026-07-20`；primary `arXiv:2607.17019v1`；Books review `books-review:SF-2026-ARXIV-2607-17019`。

  **已吸收的语义增量：** 新增证据边界：training-time K/V geometry -> quantizer-specific serving payoff 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-17019:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-23693:start -->
- `SF-2026-ARXIV-2607-23693` — Daily `2026-07-28`；primary `arXiv:2607.23693v1`；Books review `books-review:SF-2026-ARXIV-2607-23693`。

  **已吸收的语义增量：** 新增证据边界：A retained downstream contextualized KV row can carry semantics of an omitted upstream observation, so sparse event-KV materializes derived state rather than merely sampling tokens. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L144`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-23693:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-24260:start -->
- `SF-2026-ARXIV-2607-24260` — Daily `2026-07-28`；primary `arXiv:2607.24260v1`；Books review `books-review:SF-2026-ARXIV-2607-24260`。

  **已吸收的语义增量：** 新增证据边界：Layering / Dependency: flat prompt + dense KV -> structured knowledge selection -> versioned runtime access plan -> sparse physical KV consumption with exact semantic fallback. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L138`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-24260:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.26475:start -->
- `SF-2026-ARXIV-2607.26475` — Daily `2026-07-30`；primary `arXiv:2607.26475v1`；Books review `books-review:SF-2026-ARXIV-2607.26475`。

  **已吸收的语义增量：** 新增证据边界：DualDecoder predicts which long-context state should be prefetched before decode consumes it, overlapping remote-memory movement with computation. Its gains depend on predictor accuracy, transfer overlap and workload locality; false predictions waste bandwidth and do not change KV correctness ownership. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.26475:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-28495:start -->
- `SF-2026-ARXIV-2607-28495` — Daily `2026-07-31`；primary `arXiv:2607.28495v1`；Books review `books-review:SF-2026-ARXIV-2607-28495`。

  **已吸收的语义增量：** 新增证据边界：Fixed-prefix controls isolate precision; bidirectional all-layer KV transplantation swaps outcomes between otherwise identical replays. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28495:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-28699:start -->
- `SF-2026-ARXIV-2607-28699` — Daily `2026-08-03`；primary `arXiv:2607.28699v1`；Books review `books-review:SF-2026-ARXIV-2607-28699`。

  **已吸收的语义增量：** 新增证据边界：Tier A deterministic RoPE-band residual witness applies to reconstructable per-token quantizers; Tier B gives a dithered INT8 sub-Gaussian certificate under non-adaptive queries and request delta budget. 该 delta 已进入 `books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28699:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-29076:start -->
- `SF-2026-ARXIV-2607-29076` — Daily `2026-08-01`；primary `arXiv:2607.29076v1`；Books review `books-review:SF-2026-ARXIV-2607-29076`。

  **已吸收的语义增量：** 论文把模拟内存上的噪声风险从统一容错改成选择性保护：先识别对输出更敏感的 KV，再把有限的可靠存储预算用于这些状态。正文以芯片测量校准模拟，并在多类 dense/MoE checkpoint 上评估；它证明的是给定噪声模型下的保护排序，不是完整生产系统。
<!-- daily-books-trace:SF-2026-ARXIV-2607-29076:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-01526:start -->
- `SF-2026-ARXIV-2608-01526` — Daily `2026-08-03`；primary `arXiv:2608.01526v1`；Books review `books-review:SF-2026-ARXIV-2608-01526`。

  **已吸收的语义增量：** 该立场论文把 KV 从单进程私有缓存提升为可寻址、可迁移、可授权的分布式状态对象，要求网络、存储与调度共同理解 model/prefix/version identity。它提出的是基础设施边界与控制面问题，没有提供可泛化性能实验。
<!-- daily-books-trace:SF-2026-ARXIV-2608-01526:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-04074:start -->
- `SF-2026-ARXIV-2608-04074` — Daily `2026-08-06`；primary `arXiv:2608.04074v1`；Books review `books-review:SF-2026-ARXIV-2608-04074`。

  **已吸收的语义增量：** 论文通过 attention-preserving transform 与 vector quantization，把 KV 位宽分配从逐元素误差改为 query 使用方式驱动。作者在 Llama/Qwen/GPT-OSS 和 A100/H100 范围内比较，2-bit 结果仍属于给定模型与 kernel 实现；joint K/V 和生产并发是开放边界。
<!-- daily-books-trace:SF-2026-ARXIV-2608-04074:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-08878:start -->
- `SF-2026-ARXIV-2608-08878` — Daily `2026-08-10`；primary `arXiv:2608.08878v1`；Books review `books-review:SF-2026-ARXIV-2608-08878`。

  **已吸收的语义增量：** DistillCache 把 KV eviction 建模为序贯决策，用 attention、value norm、entropy 和 position 训练轻量 policy，并以相对 full-cache logits 的逐步 KL 作为 reward。证据来自单个 Mistral-7B checkpoint 与作者重实现的 baselines；policy transfer、训练成本和实际并发 kernel 开销未被统一证明。
<!-- daily-books-trace:SF-2026-ARXIV-2608-08878:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-16477:start -->
- `SF-2026-ARXIV-2608-16477` — Daily `2026-08-18`；primary `arXiv:2608.16477v1`；Books review `books-review:SF-2026-ARXIV-2608-16477`。

  **已吸收的语义增量：** Pallas 在无线 handover 前预测迁移并主动搬运 KV，vLLM 0.8.5、A6000 与 1Gbps 跨主机实验验证受限路径。预测错误、重规划与网络竞争会把提前迁移变成额外负载，因此它是条件化优化而非默认策略。
<!-- daily-books-trace:SF-2026-ARXIV-2608-16477:end -->

<!-- daily-books-trace:SF-2026-TWINKV:start -->
- `SF-2026-TWINKV` — Daily `2026-08-28`；primary `arXiv:2608.27128v1`；Books review `books-review:SF-2026-TWINKV`。

  **已吸收的语义增量：** 补足固定 cache budget 内换回重要 orphan、换出冗余 donor 的 kept-set membership swap；不把它误写为 K/V 重建。
<!-- daily-books-trace:SF-2026-TWINKV:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2605-05219:start -->
- `SF-2026-ARXIV-2605-05219` — Daily `2026-05-08`；primary `arXiv:2605.05219v1`；Books review `books-review:SF-2026-ARXIV-2605-05219`。

  **已吸收的语义增量：**Hybrid / recurrent prefix cache 不再只有 exact-match“全中/全重算”：沿 prefix 轴稀疏保存
  exact recurrent state，partial-prefix hit 恢复最近 checkpoint 后回放缺失 suffix；checkpoint placement 由 overlap-depth
  distribution 与 memory budget 共同决定，并保留 distribution drift、state identity 与 full-recompute fallback。
<!-- daily-books-trace:SF-2026-ARXIV-2605-05219:end -->

- `SF-2026-ARXIV-2608-28911` — [SemKV v1](https://arxiv.org/html/2608.28911v1)，Daily `2026-09-01`。§3–§5 的 Llama-3.1-8B-Instruct / Mistral-7B-Instruct-v0.3、LongBench 与 MT-Eval 作者实验支持区分指标排序、位宽插值与模型/quantizer 相关质量边界。主实验 7,500-token context、3 seeds；quality 为 fake quantization 后 FP16 计算，packed storage 单独测量，未验证生产并发或 SLO。TurboQuant 的部分 cliff 内混合可恢复到未检出显著差异，故不采用固定 bit 阈值、跨界不可能、通用 indicator 无关性或无损结论；作者非完整 engineered eviction baseline，也不支持由此否定所有 eviction。

- `SF-2026-ARXIV-2602-03152` — Daily `2026-02-05`；[FASA exact-v1](https://arxiv.org/html/2602.03152v1) §4.1–4.2、B.4、D.1–D.2与校准算法。5分具体gap深入仅采用CA/RoPE频率pair校准→低维ranking→selected full-dimensional attention及M/C驻留分账；共有dictionary不授同head indices，FC proxy不是attention weights，质量/召回/生产SLO未保证。AIME用16samples而文中pass@1口径不作单采样比较；未运行代码或复现实验。root非作者已核必要原源/owner及188行正文/183–195邻接与末注，写后复核通过；日级Gate待验。

- `SF-2026-ARXIV-2512-24449` — Daily `2026-01-02`；[PackKV exact-v1](https://arxiv.org/html/2512.24449v1) III-C、IV-E/IV-F及III-B–D。6分quant后lossless codec与K/V contraction gap深入，量化唯一lossy、paired reorder位置/mask条件、buffer/frontier及warp/atomic数值与metadata分账；replay collectedKV微基准/多个独立实例不授全链Serving SLO。未运行代码；root必要原源/owner通过，实际正文/邻接写后经root非作者实际复核通过。

- `SF-2026-ARXIV-2602-04541` — Daily `2026-02-06`；[LycheeDecode exact-v1](https://arxiv.org/html/2602.04541v1) §3–4及相关实现/成本反侧，2+2+2=6，针对跨层 selector→consumer 继承的具体缺口深入。完整 KV/稀疏 read 与角色训练/推理阈值分账；expected-L0不授硬预算、完整attention等价或全链速度，A800 partial-head/质量反侧保留。jan01_v3 实际必要 source→owner 非作者写前核通过，root 授窄锁；jan01_v3 实际新增正文/前后邻接/末注 POST 通过，日级 Gate 待验，未运行代码或复现实验。

- `SF-2026-ARXIV-2601-10155` — Daily `2026-01-17`；[LOOKAT exact-v1](https://arxiv.org/html/2601.10155v1) §3.4–3.5/Alg1、§4/5必要反侧。6分PQ-key directLUT consumer具体gap深入；高精度V及码本/校准/建表成本分账，保序非softmax质量，不采用未证rankbound、zero scalar speedup或totalKV64x。未核实现或复现；root必要原源/owner写前通过，root实际两段/前后邻接及末注非作者POST通过，窄锁释放；日级Gate未授。

- `SF-2026-ARXIV-2602-09725` — Daily `2026-02-12`；[KVFetcher exact-v1](https://arxiv.org/html/2602.09725v1) §3.1–3.3、§4、§5.1–5.3、§6；v1题名 Efficient Remote Prefix Fetching with GPU-native Media ASICs。2+2+3=7，仅采用离线量化后无损 media-codec/NVDEC 前缀读取与独立等待队列；frame restoration 仍 CUDA，无 SM 解码竞争不消 HBM admission，受测纯解码并非各卡更快，不授 PD 在线或故障恢复。root 必要 source→owner 写前核通过授窄锁；root 已实际核正文、前后邻接及本末注，非作者 POST 通过，窄锁释放。未运行代码/复现，非日级 Gate。

- `SF-2026-ARXIV-2601-20332` — Daily `2026-01-30`；[Window-Diffusion exact-v1](https://arxiv.org/html/2601.20332v1) §3–5/Tables1–3。2+2+2=6，phase-refresh/newly-decoded KV 生命周期具体差额深入；FP32 A6000/Dream/LLaDA 局部质量及短buffer退步保留，不采 adaptive EOS 99× 为固定工作量保证。必要原源/owner已 root 非作者 PRE 通过；root 实际正文/邻接/末注 POST 通过，未运行代码或复现，非日级 Gate。

- `SF-2026-ARXIV-2602-16284` — Daily `2026-02-20`；[Attention Matching exact-v1](https://arxiv.org/html/2602.16284v1) §2–4/6。2+2+2=6，整块 output+mass 与 future 拼接具体差额深入；有限 queries近似、β NNLS非闭式、logical T、reference/OMP预算与100×负侧保留，不采headline秒级或生产保证。root必要原源/actual owner PRE通过；作者及root实际正文/完整邻接/自身末注顺读，非作者POST通过，窄锁释放；未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-23200` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23200v1) §4–6/Alg2。2+2+2=6，具体Existing：inner grouping/hybrid/window/layout和费用已覆盖；fresh非旧作者独核原证/实际邻接，只纠偏normalization与RoPE的执行顺序/commutation条件，不计新整合。root授Ch45该范围ownership；作者实际正文/完整邻接顺读，root非作者实际正文、完整邻接及自身末注POST通过，窄锁释放；未核代码/复现，不授headline GEMV为生产SLO，非日级Gate。

- `SF-2026-ARXIV-2601-08343` — Daily `2026-01-15`补充窗；[exact-v1](https://arxiv.org/html/2601.08343v1) §3–6/Table1–2、§7与Limitations。3+2+2=7；固定N4候选/顺序、execution侧dense，仅改变judge状态构造，采用selection/attribution与answer质量分账。JCR不是gold，mask和attention诊断不证明唯一原因；Llama3.2-3B主实验及3–14B消融，不授heterogeneous、全链速度/生产SLO，hardware/precision未披露。root必要源与actual owner PRE通过；作者已顺读正文/前后交接，root实际正文979、完整967–991与自身末注POST通过，窄锁释放；不授日级完成。未运行实现或复现实验。

- `SF-2026-ARXIV-2601-08743` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08743v1) §4.1–4.2/§5 Tables1–5/§6/8。2+1+2=5，explicit-relation offline joint-encoding boundary差额深入；FK非天然DAG/完整query因果，position非hidden修复、BIRD反侧与累计TTFT/全生命周期费用近文。review_jan15_delta实际必要原源/owner PRE通过，root授本段/自身末注锁；作者实际正文及完整邻接顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-08670` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08670v1) Eq1–3/§4–5/Tables1–3及Limitations、AppA–C。2+1+2=5，独立KV/N+1 stream shared-history decoder readout差额深入；不恢复cross-document attention，不把contrast/prior当confidence，QA与synthetic latency分开，全部stream费用与完整context回退保。review_jan15_delta实际必要原源/owner PRE通过，root授本段/自身末注锁；作者实际正文及完整邻接顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。未核实现/复现，非DAY。

- `SF-2026-ARXIV-2601-09855` — Daily `2026-01-17`补充；[exact-v1](https://arxiv.org/html/2601.09855v1) §3.1–3.2/§4.1–4.3/Limitations，2+1+2=5，thought保留与主动连续新modelpositions差额必要深入。双K lifecycle与bounded单cycle条件、AMC反侧/单seed/softlimit、完整复制/额外cycle费及标准generation回退近文。root实际必要原源/Ch45:395–480与Ch44/46交接PRE通过，授LoopGuard后窄两段及本note锁；作者已顺读实际邻接，root已实际独读正文418/420、410–435完整邻接及本末注，actual POST通过、窄锁释放，不授DAY。未运行实现/复现。

- `SF-2026-ARXIV-2602-08329` — Daily `2026-02-11`补查；[exact-v1](https://arxiv.org/html/2602.08329v1) §III–V/VII、TablesII–VII。2+2+2=6，具体query-conditioned跨decode-step indices继承/刷新差额深入；CIS/PSAW/ETF分支、实际dilation预算、matched CIS*与局部H2O更快边界保留，不授MI/nearoracle普遍保证/全点最快/生产SLO。root实际必要Source与owner/Ch22/Ch44/46 PRE通过并授一段+本末注窄锁；作者已顺读实际正文完整邻接及Ch44/46交接，root实际正文/385–406完整局部/自身末注POST通过，窄锁释放，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2610-10381` — Daily `2026-10-09`；[ResidualQuant exact-v1](https://arxiv.org/html/2610.10381v1) §2–5.3/Tables1–5、A.1–2/A.3元数据及G.1量化reference；2+2+2=6，跨loop表示与anchor可用时间缺口深入。当前BF16暂存→末loop入库、past/current合并、任务反退、额外metadata/驻留与excludePrefill吞吐界限近文，不授全部无损或Serving SLO。review_mar11_continue非作者实际必要Source/Ch45完整owner与逐字PRE通过，root授本单段和本人末注窄锁；作者已写，root非writer实际完整1550–1577 anchor→new1564→logit补偿→eviction及本人2140注回对有效Source/PRE，actualPOST通过并释放锁。未核全附录/代码/复现，不授DAY。

- `SF-2026-ARXIV-2603-16435` — [VQKV exact-v1](https://arxiv.org/html/2603.16435v1)必要§3/Eq1–13/4/Tables1–3/6；采用K/V residualcodebook索引与tile重建、highprecision窗口/批量tail编码分责，training-free仅LM冻结。理想index比率、设备容量叙述、LongBench/RULER反侧与未给decode延迟保留，不授无损/全context能力或生产加速；未核packing/kernel/代码或复現。

- `SF-2026-ARXIV-2603-18446` — [UT-ACA exact-v1](https://arxiv.org/html/2603.18446v1) §2–4/7、Alg1/Tables1–6及必要B–D；只采用时序difficulty读出→pending试算→cache恢复/扩读重生成的条件接口。分类不授真值、cache-only快照不认证全部状态恢复、合成/择优/排除人口、任务质量与latency反退和完整费用保留；不授无损、总容量减少或线上界，未核代码/复现。

- `SF-2026-ARXIV-2603-22910` — [EchoKV exact-v1](https://arxiv.org/html/2603.22910v1)必要§3–5/Eq1–7/T1–4、B/T5与C/T6；只采用group-global/local-feature conditional重建及KV-MSE→attention-output MSE接口。保partialfeature单位、ratio反退/T4人口冲突、K/V分责和完整训练/驻留/重建费用；标准参数可切不授已丢历史exact恢复，后者保原/重算为项目合同推断。未核kernel/artifact/复现，不采allsettings/无损或生产SLO保证。

- `SF-2026-ARXIV-2604-02570` — 04-07补04-06自然日；WSVD exact-v1 S3/Eq2–11、4.4/T5–8、A7/T13–14/A8。2+2+2=6，仅producer按head低秩化与重建granularity/消费者联合身份；保近似/局部校准、layer-wise非整请求与不同Palu配置/短context反侧，不采通用quality等价/倍率/服务SLO。root必要Source/实际owner/逐字PRE通过后授一body与本注窄锁；作者已写并读回，root实际新正文/完整邻接、本人note及限定diff-check非writer POST通过；作者同步本注并实读回，窄锁释放。未核kernel/artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-08558` — Daily 2026-04-14 supplement Apr13，supp_apr14_author；[WAND exact-v1](https://arxiv.org/html/2604.08558v1)必要§2–4/Tables1–5，2+1+2=5，具体 gap 深入。仅采用完整 conditioning/仅 acoustic rolling 读域及 teacher/curriculum 适配，不授 fixed-P 外 O(1)、各语言普适无损或生产 SLO；SparkTTS 中文 CER 2.14→2.35 与感知质量反侧保留。必要 Source/两段及本注 PRE 已由 supp_apr14_reader 实际核验；root 授窄锁后正文已写，完整局部邻接及本注实际非作者 POST 通过，作者状态同步后实读回。未复现实验；日期仅官方 April 身份＋原始 v1 簇/相邻 batch/正常 Sunday 公告的有限 Apr13 date-only 合证，不拿 March Submitted 作首发。

- `SF-2026-ARXIV-2604-10060` — Apr15补Apr14；[Mosaic exact-v1](https://arxiv.org/html/2604.10060v1) V–VIII/Alg1/TIII–IV，2+2+2=6，nested视觉→layerKey cluster/CPUfullKV+GPUindex与deferred维护/读取单位实际gap深入。保位置/causal、singleton成员与去重/actualquery补漏、variance/阈值不照recipe、cohesion非semantics、TTFT非全延迟/质量与StreamMem反退及全部费，不授零漏/跨GPUstate同步。root必要Source/date/actual owner/逐字PRE通过授两段+本注窄锁；作者已写并顺读完整邻接，root实际非writer完整邻接/本注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-17353` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17353v1) §3–8/Alg1/Eq1–8/T1，2+2+2=6，logits replay与KV恢复的具体gap深入。只同state stepwise条件分布复用，hotspot改law；24Game短prompt/去全hit请求、role heuristic非Shapley真因果及host/补prefill全费保留。fresh actualSource有效，root逐字PRE通过并授本局部与本人note窄lease，作者已保存并顺读完整邻接；root实际非writer正文/完整两侧/本人注POST通过，lease释放，作者仅行政同步并实读回；不授实现/复现或DAY。

- `SF-2026-ARXIV-2604-18529` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18529v1)fresh必要Source与root互斥actual owner/PRE有效，原分6，具体接口差额必要深入。只采用上述限定机制，保近文反侧/全费与原回退，不授普遍质量、分布等价、安全或SLO。root逐字PRE通过授本窄lease；作者实际保存并顺读完整邻接，root实际非writer新单段/完整前后/本人注POST通过，窄lease释放；作者仅行政同步并实际读回，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-18396` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18396v1)必要Source与本日SUP有效，原分6，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-04377` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04377v1)Newton82实际§3/4.1–4.3/Alg1–3、5.1–5.5/6/A.1–A.2与相关图注直接复用，2+1+2=5；作者未第三Source。仅prefill逐token压紧→decode整页回收两提交接口；保proxy/guard/位置未闭、FullCache反侧、vLLM0.9/A10040G合成人口与质量不同、input+output吞吐/TPOT及全费，不授通用最优score/完整实现或SLO。未读全部像素、核kernel/代码/运行或复现；作者当前完整两侧已读，Newton86逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton91一次实际非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。

- `SF-2025-ARXIV-2509-03136` — Boyle，Daily2025-09-05补Sep4；root分担exact-v1 S2–S5/Eq1–5/Alg1及全部必要实验/图注已实际非请求者核，2+1+2=5。只近似futurequery取原KV索引并集→预算producer；保Gaussian/RoPE代理、C0非显式并入、capacity/未见query及全费/OOM，不签精确实现/普遍2x。未看曲线像素/核kernel/code/复现；root66原PRE及本精确位通过，原一段/独立marker/本人注已实际保存并自读完整两侧，root69一次真实非writer完整新增/完整两侧/本人注POST通过，精确位即时生效释放；本注仅同步既成事实，不预DAY。

- `SF-2025-ARXIV-2509-05165` — Carson继任Noether，Daily2025-09-09补Sep8；exact-v1 §3–5/Eq6–24/T2–3及Ohm19实际A/T4必要域，Source/六分/具体owner/逐字PRE复用Ohm24，2+2+2=6。仅head-local rank打包/层内规则shape与跨层预算；保K/V原身份、RoPE/原query位置、task人口、Qwen反侧/平均容差、mask模拟非真实费用，不授语义merge/engine透明/净加速。未核代码/复现；root本次授本单段/独立marker/本人注，已真实保存，Zeno33一次实际完整新增/完整两侧/本人注非writer POST通过，本指定位生效释放；仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-08315` — Carson，Daily2025-09-12补Sep11，exact-v1§3/4必要/C3–5/C7，2+1+2=5。Zeno34首Source与Carson非请求者必要核已实际完成，仅task-fitness层数量离线搜索→原selector配置，保soft/hard/group与ceil预算反侧、任务反退/全费，不采全局最优/quality-bound/低秩或净加速。具体Ch45 gap深入，Zeno46正式评分/采用差额/原逐字PRE已过；root新授完整05165独立marker后/物理页10539首段前仅本原段/独立marker/本人注，已按原稿保存，Zeno47真实nonwriter完整新增/完整两侧/本人注/限定差额POST已过、生效释放，不需root第三读或新收据，未DAY。未核实现/复现。

- `SF-2026-ARXIV-2606-01751` — Daily2026-06-03补Jun02；精确v1必要方法/主要评价及直接反侧见MODEL首批，原6，具体差额深入。jun03_org_supp独立R3核必要原证/实际owner及原单段PRE通过，root完整目标/邻接实读后原样保存；采用正文所限近似/费用/反退，不授普遍无损、免费收益、实现核验或复现。独立reader R7已实际完整新增/直接两侧/本人注POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-04557` — supp_20260605_author，Daily2026-06-05补Jun04；[Cartridges at Scale exact-v1](https://arxiv.org/html/2606.04557v1) §2–5/Eq1–2/T2–4/Limitations、A–C/F–G/J必要，正式2+2+2=6。仅每文档可学习KV的组合可见性训练与resident/local-update-clock接口；保非exact KV、query offset为active总KV长度、T3有限20doc/H100不代offload性能、单8B/英文、oracle非真实retrieval、蒸馏与实体绑定错误、全训练/交换/读取费及单轮中途插入重算/原文RAG与fullPrefill退路，不授任意组合无损/隔离删除或SLO。未核图像素/完整附件/代码或复现。reader R101首次必要/6分/actual Ch45小gap与原两段PRE逐字通过；root本轮fresh完整双锚新窄授后作者按原稿真实SAVE于shared-wrapper完整成本段后/关系闭包完整段前，A103真实保存/selfread已完成，reader R103唯一非writer actualPOST已通过，真实整合生效/指定窄位释放；新增I21＋旧Kimi1合22，仅行政同步，不授DAY。

- `SF-2025-ARXIV-2510-09309` — Daily2025-10-14补Oct13；Planck R22首次必要exact-v1§3–5/7/A1–3/T1–2/5–8，2+2+2=6，mask-query producer/peak时点具体gap深入。保A3非因果重要性证明、Tp/Tr近似、式15非严格byte守恒、online峰值38.12/offline23.42与联合31x分责、任务反退及全费；未核实现/图全部像素或复现。整体PRE/真实SAVE/fullselfread/POST仅本日canonical真实层。

- `SF-2025-ARXIV-2510-15152` — Daily2025-10-21补Oct20；exact-v1§3–6必要主体，2+2+2=6。只采用TEL阈值预算/trim再LRU、预测与目标错配边界，不采用全部proof、任意trace最优或宣传倍率；单A100/Vicuna7B/TP1/no mixed batching与xi过高反侧限制外推。HTML300964/532385 bytes partial，必要主文已到，不冒完整附录。未核实现/复现。

- `SF-2026-ARXIV-2611-02583` — Daily2026-11-04，exact-v1，2+2+2=6；root R106首次必要由作者消费，作者未重复附件/核代码/复现，仅同Value latent在E/D间collective与Keybase/residual/page消费接口。保AG/AR decoder约束、ALS非全局最优、PageFisher/selectedQK非denseexact、TP8与单卡sparse排prefill分账、GPU全K/V和QDQ仅模拟、反退及全费。root R118 actualowner/完整拟段通过并授本单段+note，作者已实际SAVE；actualPOST以后到本日REVIEW真实层为准，不预签。

- `SF-2025-ARXIV-2511-03092` — Daily2025-11-07补Nov06；exact-v1 §3–5/必要伪码及PDF Eq4/Listing5已读，原2+2+2=6，static consumer slot/validity具体gap加深。仅sink/recent/Prefill Top-K生命周期；保Eq4加Lsr与listing加sink/后续scatter消费旧位置的争议、质量反退、最大batch及2.4倍MTP缩放分责。不采用参考代码正确性/等并发速度/SLO；未核实现或复现，实际PRE/SAVE/完整两侧自读/sole POST只按canonical后到事实，不预DAY。

- `SF-2026-ARXIV-2611-00117` — Daily2026-11-04，exact-v1，2+2+2=6；消费具名source_slice首次必要与actualowner、root R164完整稿/窄授，不重复Methods/代码或复现。仅layer-axis residualanchor宽度break-even/cascade回放；保ceil严格条件、连续evictedprefix、同batch/chunk/backend数值对应、window liveKV/位置及active-slot全费，不由冷态容量签SLO。作者实际SAVE，root actualPOST以后到本日REVIEW为准，不预签。

- `SF-2026-ARXIV-2611-02498` — Daily2026-11-04（Nov03BJT）；[Surplus exact-v1](https://arxiv.org/html/2611.02498v1)，3+2+2=7，aggregate误差与漂移受影响内容深入。`nov04_source_slice`唯一首次必要§2.2–3/Prop0完整证明/Alg1、§4.1–4.3必要对照、§4.5反馈/人审、§4.6末/4.7与A/B配置为实际域；root actualowner及本短稿PRE后仅授本段/本人注。仅逐query与全流错误命中分母、风险分配及随机audit估计边界；保独立coin/正确反馈标签条件、martingale零均值非timeuniform或任意drift硬界、ledger单项消融仍守budget、同源judge非gold与人审有限抽样。服务testbed沿maintrace回放hits/entries、livegate只计时且feedback为benchmark，非在线新答案闭环或真实流量安全认证；全部warmcache/embedding/index/拟合、20%audit、调用及独立审计费仍计，不授全域正确/净SLO。未核全附表、代码或复现。本人实际SAVE及完整新增/直接两肩/本注自读后交root唯一POST，本注不预I/DAY。

- `SF-2025-ARXIV-2511-01633` — Sagan，Daily2025-11-05补Nov04BJT；[Graph-CoT exact-v1](https://arxiv.org/html/2511.01633v1)§4–8/Alg1/T1–5必要，PDF实际看第4/7/8页Fig3/4/7/8/9，2+2+2=6，仅workflow片段四tier驻留与完成降级差额深入。保notebook在question前的合法整prefix、非任意vertexKV拼接，source模板I永久不是容量承诺、topk邻居/全部费用、人口/硬件/pp/失败composition与多模块混杂；不采改写历史后直接续KV、safeexec/恢复保证、全域准确或SLO。其余性能图未看像素，未核源码/runtime或复现；PRE/实际SAVE/fullselfread/sole磁盘POST只依canonical后到层，不预签。

- `SF-2025-ARXIV-2511-00868` — Sagan，Daily2025-11-05补Nov04BJT；[v1核心](https://arxiv.org/html/2511.00868v1)/[current-v2受影响层](https://arxiv.org/html/2511.00868v2)§2–5/7/T1–6、currentartifactA2/A3.2–3/A6必要，2+2+2=6。§3全文diff仅复用旧topK句明确化/图措辞，旧附录矩阵/大模型表移位不冒新增；只temporalhead cadence/placement与head-layer映射/发布资格差额。保RCOproxy/周期陈旧、所有head sparse、单项质量反退/非单调T6、host/metadata/暂停全费与版本软件分责，不采无损/稳定性永恒或净SLO；图仅caption/文字，未核代码/安装/归档或复现。完整PRE/root精确位/实际SAVE/fullselfread/sole磁盘POST只本日canonical真实层，不预签。

- `SF-2026-ARXIV-2606-26631` — Daily2026-06-27补Jun26；[PRCR exact-v1](https://arxiv.org/html/2606.26631v1)writer首必要§2–3/E1–14/Alg1/4.1–4.4/T1–3/§7，sole R84独核，2+2+3=7。只layer-local rawvisualcache与selected-axis/文本计数插入资格；保旧hidden/V context、退化轴/metric失配/非exactreplay、局部反侧、duplicate mass/activegrowth与FLOPs非E2E全费，不授zero-collapse/zoom支持；未核像素/代码/复现，actualowner/PRE/SAVE/POST以后到真实层为准。

- `SF-2026-ARXIV-2611-04671` — Daily2026-11-05窗Nov04，2+2+2=6；本人首次必要exactv1 §2–6/7/8，nov05_independent_slice S29独立必要/actualowner/完整两段PRE。只独立indexerkey/KV cache与prefill双buffer consumer+writeback资格；保coarse/missfilter不追回、TPOT66.4→81.7ms反退、recordedreplay非liveagent、≤256K质量不授950K、baseline重实现/同batch短ctx反退、完整硬件/版本/repeatsND及全费。未核实现复现；solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04218` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_independent_slice S52/S57唯一必要/actualowner/完整PRE，exact-v1。本章writer实际读完整双肩接受；仅material续算状态与featurebank双缓存、训练投影梯度/推理身份/摊销；全27B续算/质量不等价/短冷反慢/异评价人口及全费。未核实现或复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04313` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_independent_slice S61/S62唯一必要/actualowner/完整两段PRE，[exact-v1](https://arxiv.org/html/2611.04313v1)。作者实际读完整双肩接受；仅prompt Key语义块/perquery selection与KVouter粒度及全prompt index调度；全KV/二次复杂度/名义外dense读/长context退步/B1非CB和全费。未核实现或复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-11907` — Popper，Daily2025-11-19补Nov18BJT；[KVSwap exact-v1](https://arxiv.org/html/2511.11907v1) §3–7标准必要，原准入§10/R15，2+2+2=6；仅统一主存→disk组选取索引与full KV消费、rolling/reuse两buffer物理读集gap深入。保joint低rank/前层query代理非dense、组大quality退、低预算eMMC/无reuse及tail反侧、baseline适配/异预算vLLM与B1相近，precision未披；五run/1000输出decode非TTFT/SLO，全部校准/索引/buffer/磁盘/回归费。v2窗外不回填，无代码/复现，不授无损/净速。完整PRE、实际SAVE/fullselfread与sole真实POST仅本日canonical后到事实。

- `SF-2025-ARXIV-2511-12031` — Popper，Daily2025-11-19补Nov18BJT；exact-v1 S5–7/S8.1–7与E1–9，事前2+2+2=6、Mill R299路由/R304标准与有效提交反侧。只周期物理余量的copy-compute/shape权衡差额深入，非SD完整recipe；保half常量错误/动态mask、treecommit未核、sqrt近似/固定效率与全费，不授lossless/通用最优r/净速。AMD精确原件MI21064GB与GenoaDDR5反侧保canonical，不把作者128GB/DDR4当实机已确认；未全性能图/8.8/源码/运行。完整PRE、真实SAVE/fullselfread与same sole实际POST以后到真实层为准，不预签。

- `SF-2025-ARXIV-2511-13644` — Daily2025-11-19补Nov18BJT；[CacheFlow exact-v1](https://arxiv.org/html/2511.13644v1)S3–4/E1–12/S5核心T1–5/S6，2+2+2=6，幸存KV/有损索引与query/位置消费者gap深入。保原GRU明确免训而θ/维度与q映射未披、DTD/弃尾不可恢复、集合优先与RoPE接线未闭、索引/CPU增长和全部视觉/检索/两pass/I/O费用、个别任务反退；不采架构无关/无损或生产净速。未核图像素/代码或运行，完整PRE/SAVE/实际POST按本日canonical后到事实，不预签。

- `SF-2025-ARXIV-2511-18936` — Daily2025-11-26补Nov25；exact-v1§4–6/Alg1/AppA2–3必要，2+1+2=5，仅joint旋转/动态逐vector稀疏直接consumer与dense-tail gap深入。保QK postRoPE在线投影、V/O离线折权、旋转≠剪枝/FP8精确、理想FLOPs非latency、GSM8K .804→.642/无buffer反侧及全费用；GPU/driver/concurrency与timing-CI Not Disclosed，不授无损/通用净速/生产SLO，未核代码/复现。same sole完整PRE及actualPOST按本日实际后到记录。
- `SF-2025-ARXIV-2511-18643` — Daily2025-11-26补Nov25；消费R140 exact-v1§2–6/Eq1–2/Alg1/T1–4必要、2+2+2=6，仅page-local高低位平面/index/高精frontier gap深入。保32sink/QBuffer/ValueLocal、K按pagechannel/Vpertoken、simulation-vprototype/三调用非全融合、A100单卡Qwen8B内存边界吞吐及质量反退/全费；不采纯2bit/全部HBM8倍、任意decode-packing recipe或生产SLO，未核全部像素/实现/复现。PRE/SAVE/POST依实际后到。

- `SF-2025-ARXIV-2512-00722` — Daily2025-12-03补Dec02；exact-v1§3–7，2+2+2=6，独核R6支持原证/owner差额，只有Decode辅助检索头的独立完整K历史、head/位置consumer与差分加载gap深入。保DPI非索引充分、A100/A800冲突、2048budget/低budget质量退、edge cap4GB、backend与不同batch倍率/LongWriter judge限制、完整proxy/cache/buffer/训练与搬运费；不采用无损、通用容量阈值或SLO，不核代码/复现。PRE/实际SAVE/POST只以后到本日canonical/sole记录为准。

- `SF-2025-ARXIV-2512-00504` — Daily2025-12-03补Dec02；exact-v1§4–7/Eq3–5/6/Table1，2+2+2=6，既有必要Source复用，仅实际evictionmask→compressedpolicy后训练gap深入。保历史仅survivor、RL400/distill250非等预算、correct-only retention、A100/B32/16–32k与train4k分责/noKL/截断adv0、全部费；不采全历史恢复/无损/同SLO吞吐，未核实现复现。PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-01953` — Daily2025-12-03补Dec02；exact-v1§4–6/限制/C/E/F/I，2+2+2=6/sole R79，联合预算-vQDQ/估算/实际reader具体gap深入。保PC256/AWQ4/RTN K/V角色、Llama名称不齐、GSM反退/128k仅memory、式Tq/常range未闭、重复CI未披及全费；不采实测68–78%或全局最优，未核实现/复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-03494` — Daily2025-12-05补Dec04；exact-v1 §1–4，2+2+2=6，sole R55。仅exact稀疏训练-v-approx检索-v-task质量差额深入；保同SFT/1%/8k对照、128k/fullprefill/2048perhead、十例indexeroverlap/模型规模混杂和全score/offload费用。不采key语义真值/净加速/规模因果，未核实现复现；PRE/SAVE/POST以后到本日记录。

- `SF-2026-ARXIV-2607-10582` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 III–V标准必要，仅regionprior/lastuse-v-EWMA量纲与page聚合反侧差额深入。初筛saccade/unpin误词已撤采用且保历史；保pin>B不可行/驻留非遵从、baseevict不可逆/futuretier未实现、olduser与non-sys退步、8clusters/位置混杂/48-v8step及eagerattention主费用；不授全预算/无损/恢复或生产SLO，未核harness复现。PRE/SAVE/fullselfread/solePOST只后到本日真实层。

- `SF-2025-ARXIV-2512-06727` — Daily2025-12-10补Dec09；R36 exact-v1 §IV-A/B/C、Algorithms1–2/量化Eq4、§V-A/B/TablesII–V/OOM图caption与§VI必要标准层复用，2+2+2=6；仅latent驻留-v-每步完整重建消费差额深入。保MLP/BN/LeakyReLU与离线层配对、774M/1.1B/A40/任务反退与全费，原窗口/容量非时延；未核完整实现/复现，PRE/真实SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-05916` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR77 exact-v1 §3–6及B/C必要标准/目标条件层；仅KQᵀ/VO消费者联合压缩差额深入。保有限校准/谱gap/GQA条件、90%平方能量与离线模拟/全费，不采任务无损/RoPE或kernel已验；未全代码/复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-12008` — Daily2025-12-17补Dec16，事前2+1+2=5；exact-v1§3.1.1/4.1–4.7/T1–6/captions/§5/A.9/T13/A.11及soleR21的A.13计数边界，仅滚动decodequery窗/重算淘汰consumer gap深入。保RTXA600048GB/kvpress/greedy2048/预算四档与T5 50样本E2E、低budget长输出、budget单位/2-v3seed张力和全费；不混ShadowKVoffload、不采显著支配/精确总HBM或净速，未核全附录/代码复现。完整PRE/真实SAVE/selfread/soleactualPOST以后到为准。

- `SF-2025-ARXIV-2512-16391` — Daily2025-12-20补Dec19；2+2+2=6，R42 exact-v1§3/4完整标准充分，仅anchor-many-to-one head索引/全pass费用gap深入。保层0dense/min128或10%、MuSiQue校准、AIME30×8反退/更长decode、H100FP16/32Q8KV128d和b64-512k/预设5:32混合非E2E、8k/30%prefill反慢。不同a/b不等式未闭不授精确配方，未核CUDA/复现。PRE/SAVE/selfread/solePOST按实际。
- SF-2025-ARXIV-2512-12977（Experimental）：[exact-v1](https://arxiv.org/html/2512.12977v1) §2.1–4.2/E1–9/5.1–5.3/T1–5/6/A.1–A.2/T6–9，§249/R396标准层复用，仅encoder/preRoPEKV双cache与深度非增earlytoken支集/单层proxy配预算gap深入。保非线性误差分解/层独立/总sum-vrbar口径未齐、hash非contextidentity、H20-3e/20text warmhit、Qwen2.5VL7B动态.05 15.82x而ViTcache10.04x/32B16.88x为r0、ChartQA等反退与全费；不采globaloptimal/逐任务99%保持/任意mRoPE或已核SGLangrelease，未核全A.3/像素/代码或运行。

- `SF-2025-ARXIV-2507-23674` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3/4必要/5/6与soleR33必要，2+2+2=6；仅semantic hit→conditioned small regeneration gap深入。保hit-only/175学生/自动judge分责、原API剩余61/35与时间身份/全费，不采通用质量等价/实测净速，未核实现复现。PRE/SAVE/自读/POST依实际。

- SF-2025-ARXIV-2508-02215 — Maxwell，Daily2025-08-06补Aug05；exact-v1§2–4必要，2+2+2=6，仅K-channel-vtoken/V消费gap深入。保2000+200stage、aligned16/32、32token搬运、sink128/recent1024、70%K非全KV/zeroK仍有softmax质量、A10080/FA2-vHF和全fee；未核代码复现，不授无损，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2507-07400` — Daily2025-07-12；exact-v1 §3–4，2+2+2=6，真实步距/共享radix/完成状态gap局部深入。保合成预热/10次平均、A10G-Gen1与H100-Gen5、短PEER小收益、活跃缓存耗尽边界；未核源码/复现，不授无干扰或生产SLO。PRE/SAVE/自读/实际POST仅以本日真实后到记录为准。
