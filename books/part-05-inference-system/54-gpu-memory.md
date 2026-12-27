# 第54章 GPU Memory

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-GPU-MEMORY`
**Legacy Chapter:** Ch50
**Status:** 本版定稿

**Roadmap Intent:** 权重、激活、KV Cache、临时 buffer 如何争夺显存。

## 本章要回答的问题

为什么大模型系统经常不是算不动，而是装不下、搬不动、调不顺？GPU Memory 为什么会成为训练和推理共同的核心约束？

本章的核心判断是：**GPU inference capacity 不是“权重能否装入”的二元问题，而是 weights、resident KV、workspace、communication、fragmentation 和 safety reserve 对同一 HBM budget 的动态竞争。**任何调度和加速机制最终都必须满足这个物理约束。

[第53章](53-kserve-llm.md)已经说明 controller 可以声明拓扑、实例和 readiness，却不能凭声明创造显存。本章先从最容易验证的基线出发：权重固定驻留、KV 按请求增长，为最大执行峰值保留空间。模型与请求都能放下、负载较稳定时，这种方案的地址、数值身份和失败恢复最清楚，并不需要为了“动态”而动态。只有容量、流量或访问分布改变，才依次考虑压缩、共享页和分层；每一步都要回答释放了哪份物理空间、谁还能读取它、下一次消费之前怎样恢复。

先用[一个容量小例](#一个可用容量小例子)算同时存得下什么，再看[执行时又要搬多少](#装得下之后还要检查搬得动)，收束到[取舍](#trade-off)与[小结](#小结)。已经知道瓶颈时，可直接进入下文表示、分配或层级的对应分支。

## 从 memory hierarchy 开始

把 memory hierarchy 画成从计算单元到 storage 的一条线，可以粗略理解容量与局部性的取舍。估算带宽时，要先指出字节跨过哪段数据路径、由谁共享。以带 HBM 的 CUDA GPU 为例，每个 SM 的 register file 给本地执行单元提供操作数，同一 SM 上的 L1 缓存和由程序管理的 shared memory 服务片上数据访问，L2 则由多个 SM 共享。L2 未命中的显存读取还要经过内存控制器访问 HBM。状态若下沉到 host DRAM 或 storage，下一次使用还取决于设备间的路径。PCIe 是常见的主机与设备间互联，链路两端可以各有自己的内存。[NVIDIA CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html#on-chip-memory-in-gpus)

对于并行的内存接口，理论带宽来自 `接口总位宽 × 每个数据引脚每秒传输次数 ÷ 8`，结果以 B/s 计。HBM 通过封装内的短连接布置大量并行数据引脚，即使每个引脚的速率有限，也能用足够宽的接口提供高总带宽。片上路径则要看相应的端口、bank 并行度和共享范围。估算 PCIe 时，应按传输方向使用协商得到的 lane 数和每 lane 的数据速率，并在估算应用吞吐时计入编码和协议开销。[NVIDIA CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html#bandwidth) · [Samsung HBM 设计说明](https://semiconductor.samsung.com/news-events/tech-blog/part-1-the-evolution-of-ai-and-ai-chips-and-the-hbm-that-powers-them/) · [PCI-SIG 链路带宽说明](https://pcisig.com/how-does-pcie-30-8gts-double-pcie-20-5gts-bit-rate)

带宽衡量一段时间能完成多少数据搬运，访问延迟衡量一次访问多久才能返回结果。大量可并发且访问合并良好的请求才有机会接近接口峰值。零散访问可能搬回程序用不到的字节，依赖前一次结果的读取还要逐次等待。因此，判断优化收益时，应先数指定边界上实际搬运的字节，再结合该路径在对应负载下能持续提供的带宽。把 tile 和中间状态留在片上可以减少跨 HBM 边界的流量，执行侧的例子见第 49 章。[NVIDIA CUDA Best Practices Guide：有效带宽与实际流量](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html#throughput-reported-by-visual-profiler) · [第 49 章 FlashAttention 在这里的位置](49-tensorrt-llm.md#flashattention-在这里的位置)

## 显存里到底有什么

训练时，显存至少包括：

- parameters
- gradients
- optimizer states
- activations
- temporary buffers
- communication buffers

推理时，显存至少包括：

- model weights
- KV Cache
- activation / workspace
- sampling / logits buffer
- runtime metadata
- communication buffers

这也是为什么训练和推理的优化路径不同。训练要处理 optimizer state 和 backward activation；推理要处理长生命周期 KV Cache 和动态请求。

### 先分清逻辑表示与真正驻留的对象

容量不仅由对象数量决定，也由消费者要求的表示决定。保存一个可重建的紧凑状态，和让完整矩阵常驻，是两种不同合同；后者若仍被后续算子要求，节省只能发生在特定阶段，而不能从账上永久删掉。

训练中，保存权重和执行这一层的权重也可以有不同表示。[NeuZip 的无损训练分支](https://arxiv.org/html/2410.20650v1#S2.SS2)只对 BF16 权重的指数编码，保留符号和尾数；到该层前向、反向计算或参数更新时，先解码为原有权重表示，更新后的权重再编码写回。算子仍消费恢复后的数值，优化器状态、梯度和激活另有各自的生命周期。核算峰值时，要把整网压缩表示、当前解码权重、编码与更新临时空间的重叠算进去，并把每层反复解码和写回的时间计入训练步。从指数无损不能推出整步结果逐位相同，也不能用推理分支额外截断尾数后的容量替训练算账；若暂存区峰值、步时或数值回归超出边界，退回已验的常驻权重路径。推理权重的访问边界参见[第 49 章](49-tensorrt-llm.md)。
<!-- source-family:SF-2024-ARXIV-2410-20650 -->

迭代算法的state也不必与它代表的完整矩阵同样大。若每一行都可由同一cost算子、少量dual potentials和行归一重建，就可以保存这份log空间参数，在归约时生成需要的矩阵块，而不让每轮完整primal及其显式平均常驻HBM。这要求迭代始终留在可重建的表示族；对多份primal作算术平均，通常不等于先平均dual再重建，不能为了省state静默换掉原算法或消费者对象。

[受限OT extragradient实现](https://arxiv.org/html/2511.11359v1#S4.SS2)展示了四组线性规模dual状态加scalar的表示分支，不把它称为全部问题的线性内存或收敛保证。任意给定dense cost仍占二次空间；可按需求cost时，则以更多计算/归约换驻留，最终要求完整transport plan的消费者也仍需物化或流式接收二次规模输出。原v1部分归一/dual-gap印式不一致，这里不发布完整solver或停止证书；有限GPU对照还随cost和正则改变快慢，barycenter可更差。应共同保存cost访问方式、迭代表示/更新身份、precision、workspace、误差/可行性目标及输出布局，计入全部重建、归约、检查与回归。表示不闭合、精度或净预算不合时，保原显式小规模求解、已验solver或分块执行，不由iterate字节数批准总显存、净速度和SLO。
<!-- source-family:SF-2025-ARXIV-2511-11359 -->

### 从逻辑字节到准入边界

做容量规划时，先建立权重载荷估算与分请求的逻辑 KV 账：

```text
weight bytes ≈ parameter_count x bytes_per_weight

KV_bytes_per_token = 2 x L x H_kv x d_h x bytes_per_element

M_KV_logical
= sum_(r=1)^R (T_p,r + T_o,r)
  x KV_bytes_per_token
```

其中 `R` 是 active request 数，`T_p,r`、`T_o,r` 是请求 `r` 已缓存的
prompt/output token 数，`L` 是 layer 数，`H_kv` 是 KV head 数，`d_h` 是每个
head dimension。这个写法沿用第 19、22、45 章的符号，并直接表达真实 batch
中的变长请求。它只在固定表示、同设备口径、没有共享、压缩或挪出 HBM 时，可作为对应物理载荷的下界；页对齐和复制仍可能再加字节。以第47章 A/B 为例：各请求逻辑合计 `1664 KiB`，但去重后的有效载荷为 `1152 KiB`，分配三页只要 `1536 KiB`。逻辑账超过某个字节数，不足以单独拒绝物理上仍可满足的计划。

权重的`bytes_per_weight`也必须来自可解码的完整表示，而不是只数二元符号。若每个weight除正负号外还要在多个正scale中选一个，就需要保存group index；按权重值分出的非连续组也不能靠原矩阵地址自动恢复身份。[动态分组量化的原稿及已知纠错](https://arxiv.org/html/2509.03054v3#S4.SS1)说明了这份区别：十六个有符号level虽可用4bit表示，但若每64个weight另存八个BF16 scale，scale本身再占2bit/weight，未算其它元数据已是6bit，而非近1bit。这个算例限定上述布局；双量化、共享codebook或其它编码须另计真实格式，不能套同一常数。若实验先decode再以BF16保存/计算，它只验证量化后的数值质量，不证明低比特HBM驻留、传输或kernel加速。分组搜索、codebook/index、packing/解码和任务回归全部计费，较低weight MSE也不保证下游质量；格式、kernel或净收益未通过时，保留完整精度、规则分组与已验证pack路径，不用标称bit数替scheduler提交容量承诺。
<!-- source-family:SF-2025-ARXIV-2509-03054 -->

真正要核的是指定设备和时刻上同时被占用、或本计划必须兑现的那份工作集，而不是一张设备工具的驻留快照。若在给定格式、布局、放置与计划下，已经没有足够物理空间，仅重排队列不能给这份工作集凭空增加容量；必须改变共时性、准入对象、表示或放置，再重新验算。

更完整的 admission 约束可以写成：

```text
M_HBM
>= M_weights
 + M_KV_resident
 + M_workspace
 + M_communication
 + M_fragmentation_other
 + M_reserve
```

`M_KV_resident` 是这台设备上实际分配给当前工作集的唯一 KV 空间：若已按整页计量，就已经含尾页空位，不再加一次 KV 碎片；每页共享了也只数一次。`M_fragmentation_other` 只计为该计划不可用、且没有落在其他项里的空间。预先申请整块 KV 池时，空闲可分配页仍在池预算里，不能把进程的预分配驻留读数和请求已占页摊两次。各项应按同一运行场景与共时边界核算。

定义：

```text
M_KV_usable
= M_HBM
 - M_weights
 - M_workspace
 - M_communication
 - M_fragmentation_other
 - M_reserve
```

若为了说明机制，假设 active requests 没有共享且具有相同可相加的 planned KV footprint
`M_KV_per_request`，并用 `R_admit` 表示可 admission 的请求数，容量上界才可以
近似写成：

```text
R_admit
<= floor(M_KV_usable / M_KV_per_request)
```

真实 workload 要把 `sum_r(T_p,r + T_o,r)` 给出的逻辑工作集映射成待兑现的物理页，再为未生成的 output tokens 和瞬时峰值留余量。共享程度、精度或放置改变后应重算可加性；这个极简式不是固定并发承诺。

## 固定、动态与瞬时占用

容量分析应按生命周期区分：

| 类别 | 典型对象 | 特征 |
| --- | --- | --- |
| Fixed | weights、部分 graph/runtime state | 模型加载后长期驻留 |
| Request-dynamic | KV Cache、adapter state | 随并发与长度增长 |
| Step-peak | activations、logits、workspace、collective buffers | 随 batch shape 与 kernel 瞬时变化 |

只测 idle model memory 会漏掉高峰 workspace；只按最大 KV 填满剩余 HBM，又会让下一次大 Prefill 或 collective 没有工作空间。

预测峰值时，tensor存活量还应与allocator保留的segment分开。一条[受限训练分析分支](https://arxiv.org/html/2510.21048v1#S3)先在CPU短跑收集参数、gradient与optimizer生命周期，将gradient释放对齐实际zero_grad，再用两级round/split/coalesce/cache模拟物理段峰值；它不是把所有tensor字节相加，也不是已经在目标GPU量过。CPU与GPU算子、workspace和backend差异仍可破坏映射，baseline容器依赖差异也限制归因。当前证据限singleGPU和有限模型，distributed/FP8不能当现成功能；CPU/RAM、庞大trace、顺序分析及目标硬件校准都有成本。应绑定训练配置、清梯度/optimizer规则、allocator与backend版本，再用真实峰值验收；映射失配或分析不合算时，保实机profile、保守margin和原容量计划，不由零目标GPU分析宣布零代价、准确多卡调度或已兑现内存节约。

<!-- source-family:SF-2025-ARXIV-2510-21048 -->

串行多阶段生成还须分别核容量：若去噪与VAE解码不重叠，请求HBM上界由各阶段实际驻留和workspace峰值的最大值约束，降低去噪峰值并不消除后面的解码峰值；跨阶段缓存、预取或并行重叠则要重新计入同时活跃的对象。[LightCache的受限视频对照](https://arxiv.org/html/2510.05367v1#S2)据此把weights/feature cache的CPU迁移、去噪空间chunk与解码frame slicing分开，而非把“缓存加速”当作显存必降。搬运同一缓存内容不改变它本身，不表示近似feature cache相对原模型无损；空间切片与逐帧解码也须各自验证边界和temporal consumer，不能通用于所有VAE。部分配置省HBM却比原缓存方法慢，更稀疏重算还会损质量；标题中的异步不证明传输已完全隐藏。Host驻留、全部传输/同步、chunk计算与解码都付费，低HBM不等低总系统内存或满足SLO；质量、阶段容量或净费用不合时，保留原模型/原缓存、更保守切片和独立峰值测量，而不靠单阶段数字批准完整请求。
<!-- source-family:SF-2025-ARXIV-2510-05367 -->

瞬时峰也可能随同一请求的迭代状态切换。对每步重新计算双向状态的 masked diffusion LM，若 sampler 只消费 masked positions 的 logits，就可以用 gather-GEMM 直接读取这些位置，避免另建 gather buffer；但 FFN 仍覆盖完整序列，因而 masked-token 比例降低时，主峰可能从 logits 转到 FFN。只有看见完整执行图及其 tensor lifetime，才有资格跨算子复用空间：显式参数化 graph 的 alias 必须匹配实际读写，chunk-loop barrier 还须把输入寿命延长至全部 chunks 消费完。局部 graph break 下的 allocator 观察不能替完整生命周期背书。以当前 mask 数和总 token 数实例化候选计划，再只细分当前 logits 或 FFN 主峰，直到可容纳或遇到不可分块的容量下限；这是可行性启发式，不是所有形状的全局最优。<!-- source-family:SF-2026-ARXIV-2601-06562 -->

计划中的连续 workspace 地址也不等于已经占用相应物理显存。VMM 可以先保留虚拟范围，确定峰值与 tensor offsets 后再绑定物理页；实际 in-place kernels 必须遵循同一 alias、寿命与 barrier 合同。分块增加 kernel launch，图注册、搜索、规划和映射也支付成本；生命周期遗漏或算子写入方式不符会令复用失效，应回退原 allocator/dense execution，而不可分块峰超过容量时须拒绝或缩小请求。当前证据以 dummy input 测最大可容纳长度，不能由此宣布模型语义长上下文能力；单 diffusion-step latency 也不能替完整生成、并发和请求 SLO 验收。原有保守峰值保留在图不可完整验证或净收益不足时仍合理。

拆分和合并已能复用许多空闲块，但多个离散空闲块的总容量够用时，仍可能找不到单块来交付一个连续张量。[GMLake 的训练分配器](https://arxiv.org/html/2401.08156v1#S3)可以为这些块另建一段连续虚拟地址，不搬数据也不增加物理容量；张量释放后，闲置的拼接映射可以留在分配池里，供后续 step 中匹配的请求复用。留住映射不表示物理块可同时分给两个对象：若两个活跃分配的 backing 有重叠，同一物理块只能交给其中一个。映射粒度受物理块大小限制，首次建立映射仍有成本；小请求不适合拼接、shape 漂移或后续分配无法复用时，保留普通缓存池和常规分配路径。这是重复训练负载下的取舍，不据此外推 Serving。

物理 backing 还可在训练 step 内撤回，而不是等整个 request 或 step 完成：先保留activation slots的虚拟地址，显存收缩时为当前 backing 选择保存或可重算路径，并从 completion 前一层至 dispatch frontier 保护在途 slots，handover snapshot 暂停 CPU 派发并延迟 callback，GPU 继续已派发工作；Tensor Parallel 还需取各 rank 在途保护窗的 union。Re-back 只在 step 边界进行，pinned 或不可重算对象不随意撤回。[MOLT 的受限对照](https://arxiv.org/html/2610.05748v1)因此扩展的是物理生命周期协议，不是任意 checkpointing 自动具备安全回收；completion、snapshot 与多rank状态必须共同成立。保存、重算、映射和调度均付费，以 inference-alone 均值三倍为阈值的 SLO、单run cap 容忍带不是尾部或置信保证，部分 TPOT p95 仍差于比较方案，70B TP4相对 step-level handover 未增加 tuning 吞吐。最终adapter数值质量未证，不能由训练继续运行代签质量；在途状态、重算或实际SLO不可靠时保留固定backing、保守峰值和原checkpoint计划。<!-- source-family:SF-2026-ARXIV-2610-05748 -->

### 生命周期还会改变片上 Memory 的保护成本

上述分类不只决定容量何时释放，也可能决定存储保护需要持续多久。普通 SRAM/HBM 路径不要求 runtime 为每类 activation 单独选择刷新策略，因而易于验证；若边缘加速器以高密度 eDRAM 承载 workspace，统一刷新却会对短暂 Q/O 与长期 KV 支付同样的维持成本。一条条件分支同时按 lifetime 和 BF16 bit sensitivity 分银行：sign/exponent 保持标准刷新，短暂 Q/O mantissa 在已校准驻留时间内不刷新，长期 KV mantissa 则采用较宽但有限的刷新间隔。控制器拥有数据映射与刷新策略，模型执行仍须保持数值误差预算；“短命”并不允许同时放松敏感的 sign/exponent。<!-- source-family:SF-2026-ARXIV-2604-07396 -->

它用分银行、bit 重组与硬件耦合换取刷新能耗的减少，并新增驻留时间低估、相关错误及精度格式变化的失效风险。现有证据来自 H100 上的 lifetime 测量、3T cell/DESTINY 模型和 BF16 随机故障注入，而非已制造 NPU 的端到端验证；部分任务准确率仍有微小退步。因而不能把 workspace 刷新收益写成整机能耗、安全或生产质量保证。实际驻留超出校准范围、错误分布不符或硬件不支持分段保护时，统一刷新和原有存储路径仍是更可靠的选择。

即使是同一层的 KV，刷新成本也可以按使用价值分配。把高位和低位分别放在不同 bank，再在每个 bank 内按注意力分数区分高、低优先级 token，就能给四组数据设不同的刷新间隔。容量吃紧时，可为部分被选中的 token 保留更小的层输入激活，需要它的 K、V 时再重算。注意力分数来自此前的消费，任务变化会让原优先级过时，重算过多也会把瓶颈推回矩阵计算。Kelle 的相同平均位错误率对照显示，错误落在哪类 token 和位段会改变任务质量。结果来自 RTL、功耗模型与位错误注入。部署时还要计入分银行读写、动态优先级和重算成本。若实测保留时间或质量预算不匹配，仍可采用均匀刷新并保留 K、V。[Kelle v1 §§4.1–4.2、5.1、8.3](https://arxiv.org/html/2510.16040v1#S4) <!-- source-family:SF-2025-ARXIV-2510-16040 -->

保持电荷的动作也可能由模型的正常读取完成，而不总要另发显式 refresh。一条[受限片上 KV 分支](https://arxiv.org/html/2509.08542v1)利用 eDRAM 读取后的 restore：在 dense causal decode 每步读取全部保留 KV 的条件下，把复用次数更多的早期 token 放在片上，并仅在每个地址两次真实 restore 的最坏间隔小于硬件 retention 界时省去该地址的显式刷新。这不是按语义剪掉 KV，也不由平均 token 间隔自动覆盖 prefill、队列暂停、多 batch 或调度空洞；访问变稀疏后，原刷新资格也须重验。有限长度下的外存读量减少不等容量压缩或整机能耗同比，布局后仿真与借用的 eDRAM 模型也不是制造硬件的端到端验证。控制器须把地址布局、实际读取与恢复间隔和 retention 条件共同保存，片上驻留、搬移、所有读写与剩余刷新均计费；间隔超界、访问协议或硬件条件失配时，恢复显式刷新和保守原存储路径，不由固定主权重或局部能效签发无损及生产时限保证。

<!-- source-family:SF-2025-ARXIV-2509-08542 -->

若片上 SRAM 允许分 bank 休眠，同一 lifetime trace 还可用于选择装多少容量、何时关掉空闲 bank：先按固定执行 schedule 的 needed/obsolete tensors 求 live occupancy，再在无 writeback 的容量约束下扫描 bank 数，以足够的 active banks 容纳当前 live set；只有空闲时间超过 leakage 节省与唤醒能耗/延迟的 break-even 才值得 gating。这一分支与 eDRAM 的 bit-sensitive refresh 不同，减少 active banks 要求真实地址能按假定连续打包；逻辑占用降低本身不证明物理 bank 已可关闭。<!-- source-family:SF-2026-ARXIV-2604-06955 -->

[TRAPTI 的必要模型与有限仿真](https://arxiv.org/html/2604.06955v1)依赖固定 schedule、headroom 和 CACTI/TransInferSim 参数；两个 Transformer 的层数、维度与 FFN 同时不同，不能把能耗比唯一归因 MHA/GQA。Trace、mapping/搬移、bank 控制与唤醒全部计费，碎片、动态 shape、schedule 改写或时限失配会使离线 bank 数与 gating 失效。模型没有证明制造硬件或生产 deadline；这些条件不可核或净节省不足时，保留保守 SRAM 容量、固定 active banks 与原 allocator/执行 schedule，而不是由理想 live set 批准物理掉电。

不同层级的存储容量和带宽也可能来自不同的物理设计点。建模堆叠 DRAM 时，可分开 bank 间路由、bank、子阵列与阵列块，再按互连、页激活和实际读出路径核算面积、时序和功耗；只有在面积、热和接口同时可行的配置里才比较容量、带宽和能量。[DreamRAM 的受限仿真](https://arxiv.org/html/2512.12106v1)针对各个目标找到的最大改进并非同一器件，不能把最佳带宽、容量和节能比例拼成一个可采购配置。已公布的产品容量/带宽与模型的内部时序或能量也不是同一种证据；物理设计、制程验证、真实访问及整机质量和延迟仍需另验。硬件路径不可改或模型与实测失配时，仍按已知 HBM SKU、保守带宽与真实 workload 选调度和驻留，不由模拟 Pareto 点批准服务容量。<!-- source-family:SF-2025-ARXIV-2512-12106 -->

## 一个可用容量小例子

假设一张 GPU 对当前进程可用 80 GiB：

```text
weights + fixed runtime = 45 GiB
peak workspace          = 8 GiB
communication           = 3 GiB
reserve                 = 4 GiB
```

则可规划给 resident KV 与其 fragmentation 的上限约为 20 GiB，而不是 35 GiB。若沿用第 45 章每位置 128 KiB 的配置，每条请求保留 8192 个位置，恰占 1 GiB logical KV，也不能直接 admission 20 个：block waste、长度增长和峰值并发仍需 margin。

这笔预算假设工作区和通信缓冲可能同时活跃、各有独立存储，4 GiB 是不派给正常工作的安全余量。用同一批占 20 GiB 的 KV 做对照。旧路径的实际活跃峰值为 `45+20+8+3=76 GiB`。新格式省了 6 GiB 权重，却要额外展开一块 9 GiB 的临时视图。若它和原工作区、通信缓冲同时存在，峰值反而升到 `39+20+8+3+9=79 GiB`，吃掉了 3 GiB 安全余量。若这块视图用完释放后才同时申请原来的 8 和 3 GiB，峰值就只有 `39+20+max(9,11)=70 GiB`，但要查错峰是否增加等待。

这时再看分配器。若临时视图从已有保留池中取得，不能把它的 9 GiB 再加到整个池的驻留量上。若分配失败，先在同一时间点查仍被使用的对象、异步工作何时放手，再看池内可用块能否拼出所需形状。只有总空闲足够而可用布局不满足时，才有理由把矛头指向碎片。

这个数字只是算术示例，不对应特定 GPU、模型或 runtime。

### 一个有时效边界的硬件算例

2026 年 7 月，Hugging Face 在 AMD MI455X early-access hardware 上发布了一次
preliminary Transformers capacity study。AMD 官方规格给出的单卡容量为
`432 GB HBM4`；对照设备容量为 `192 GB`。测试加载了约 `64 GB` 的
Qwen3-32B BF16 weights，并报告新设备在 OOM 前支持超过三倍的并发请求。

这个结果不能当作通用 Serving benchmark，但可以用来校验固定成本为什么会
放大“剩余容量”差异。暂时忽略 workspace、communication、fragmentation 和
reserve，仅扣除相同 weights：

```text
new KV remainder / old KV remainder
= (432 GB - 64 GB) / (192 GB - 64 GB)
= 368 / 128
= 2.875
```

这里比较的是理想化 KV remainder，不是 throughput，也不是可以直接 admission
的 request 数。文章没有完整公开请求长度、KV dtype、allocator margin 和 OOM
判定，实际“超过三倍”不能由上式独立复现。

这个例子还应区分三种证据：

| 证据 | 能说明什么 | 不能说明什么 |
| --- | --- | --- |
| 官方 HBM 规格 | 物理容量和 peak bandwidth 上限 | 真实 workload 性能 |
| Framework compatibility tests | 一组模型能否通过当前测试 | kernel 已最优或数值全等 |
| Capacity study | 给定配置下的 OOM 边界 | TTFT、TPOT、throughput、goodput |

所以硬件容量升级首先改变 feasible region；能否转化为线上价值，仍由 model
footprint、request distribution、runtime maturity 和 SLO 共同决定。

## KV Cache 为什么改变推理显存

模型权重是相对固定的，加载后不会随请求持续增长。KV Cache 不同。它随 batch size、sequence length、layer 数、KV head 数、精度一起增长。

因此推理显存上限常常不是“模型能不能加载”，而是“还能容纳多少并发请求和上下文长度”。

这也解释了 PagedAttention、RadixAttention、ShadowKV、KV offload 的意义。它们都不是孤立技巧，而是在应对 KV Cache 变成主要 runtime state 后的 memory pressure。

多轮请求还要区分“有多少工作本来可以复用”与“这些状态能否留到下一次访问”。若单个 Prefill worker 不接收
Decode 产生的 response KV 回写，下一轮的历史回答与新增用户输入仍须在此处计算；即使容量足够保留所有已算
prefix，也不能让这部分新工作变成命中。因此应看可复用 block/token 工作量占总 Prefill 请求工作量的份额，
不能直接用“后续轮数占比”或 request hit rate 代替它。

在 whole-content LRU、Poisson 新会话及特定独立轮次增量/等待时间假设下，一个 mean-field 条件模型进一步把
命中工作量比例分成“固有可复用份额 × 下一轮在淘汰前到来的概率”。容量通过可容忍的 reuse interval 改变后一项，
不改变固定 workload 的前一项。这是容量规划的受限近似，不是实际 partial-block、ref-count 或 timestamp-based
缓存的通用定理；共享 prefix、路由和负载相关的 think time 都可能改变模型，不能把拟合出的留存时间当平台常数。

这种分解可以判断继续增加 HBM 是否还有复用空间，却不能替代原有 bytes/OOM 硬约束，也不直接证明 TTFT 或
goodput。复用身份仍由[第45章](45-why-kv-cache-speeds-up.md)定义，是否迁移 response KV 是
[第55章](55-pd-disaggregation.md)的传输与 ownership 选择，排队和尾延迟由
[第56章](56-inference-scheduling.md)联测。请求很少复用、状态身份不相容或等待分布明显漂移时，保守容量预算与
实际 trace replay 比依赖该近似更稳妥。

固定总容量也不等于各类会话应该保留同样久。统一 LRU 不需要预先知道 workload 类型，所有前缀竞争同一个池；在上述近似扩展到彼此独立、不共享前缀的不同类后，统一列表给各类相同的极限留存时间，容量占比却由各类到达速度、累积前缀大小及回访行为共同决定。[分工作流配额的受限分析](https://arxiv.org/html/2609.02027v2#S5)允许显式划出子池、各自以 LRU 淘汰，同样的总块数因而能换来不同的留存时间。按统一池的隐式占比切分，可以复现同一模型的**极限**命中率；按模型优化配额后，保证不劣于基线的也只是极限总命中块率。随意划配额则可能更差，不保证每类都受益，也不保证有限缓存或尾延迟。配额要依赖可区分的 workload 及回访估计；分类失准、负载漂移或跨类共享普遍时，子池可能空闲却无法替别类承压，统一池仍是合理基线。实际采用时应同时核每类重算、利用率和排队，而不以总命中率替代 SLO。

容量选定后仍要决定**淘汰谁、以什么粒度淘汰**。常见直觉是“计算成本高的长 prefix 应永远压过 LRU”；但同一会话的连续轮次若短期内反复访问，whole-content LRU 可以以极低元数据成本保住活跃前缀。大量一次性前缀会污染它，此时快速降级 one-hit 项有意义；更深的共享树节点重算昂贵，才值得按重算成本选择连续的部分节点。逐块贪心清理虽然看似释放得精确，却可能留下不可复用的碎片。替代策略因此要与 session cadence、prefix-sharing、block layout 一起回放，而不能只比较平均 hit rate；它增加追踪、淘汰与碎片整理开销。两类生产 trace 和一组 H200/vLLM 实验显示优化策略改善作者设置的平均与尾部 TTFT，却同时使中位 TTFT 变差，不能写成普遍优于 LRU。[原始实验与限制](https://arxiv.org/html/2609.28870v1)只支持这些披露条件。
<!-- source-family:SF-2026-ARXIV-2609-28870 -->

<!-- source-family:SF-2026-ARXIV-2609-02027 -->

当请求前缀以页为单位复用、目标是选择达到指定命中率的 KV 容量时，可以用另一条更直接的测量路线：在实际访问流中计算每页的 LRU stack distance，一次 replay 生成多种容量对应的命中曲线，再寻找目标覆盖率的最小 working set。它比对每种候选容量分别部署或模拟更省成本，却只预测所选 LRU 语义和观测 trace 的容量—命中关系；它不替代 prefix identity 校验、请求级 TTFT/SLO 验证，也不能推断未来负载不漂移。KVSET 的作者在内部 coding-agent 请求 trace 上用 SGLang/Mooncake、H20、GLM-5.2 W4A8、FP8 KV 对照实际 cache 部署；这些条件支持该工作集估计器的局部准确性，不是任意 replacement policy 或生产 fleet 的容量保证。<!-- source-family:SF-2026-ARXIV-2609-27746 -->

跨调用保留还要把三种量分开：session 从首到末次调用的逻辑存活、当前 context 实际需要的 KV，以及下一次调用能否在同一 placement 找到它。将每个存活 session 的 lifetime peak 一直相加，是悲观容量上界，不是实测 HBM。另一条容量分支保留同一 victim 的低精度可恢复副本而非立即销毁；这改变可存对象大小，不是凭更准的未来预测击败完整对象淘汰的理论。其 metadata、promotion buffer、质量与传输费用要与重算同时比较；也不能用“反量化回fp16”恢复已丢掉的精度。<!-- source-family:SF-2026-ARXIV-2610-22863 -->

[M365 KV residency 的生产观测与回放](https://arxiv.org/pdf/2610.22863v1)把所有模型统一投影到 Llama2-70B KV 几何，因此501.8TB等是条件估算，不是生产实占；全窗 lifetime-peak/idle-cap 与忙时 current-context 的47TB也不共用分母。10%忙时 pooled budget 下，LRU→int4保留降低重构，但2%时反而差于 future-use heuristic，量化metadata又削弱容量收益；回放未计promotion/dequant/transfer且视低精度命中等同fp16，不证明质量或SLO。Session-only改为session+deployment身份后，即使无限容量首触仍从5.4%升20.2%，提示placement复制/迁移是独立代价，并非观测到reuse下降就证明某种router造成它。实际各replica碎片、idle判定与完整链路均需联测；费用或质量不合算时保留精确offload、重算与保守recency，不以逻辑池结果批准fleet HBM预算。<!-- source-family:SF-2026-ARXIV-2610-22863 -->

## Fragmentation 与 Reserve 为什么真实存在

Logical free bytes 不一定能被目标 kernel 使用。Allocator 粒度、KV block 内部空位、CUDA graph capture pool、tensor alignment 和暂未释放的 asynchronous buffers 都会造成差异。

Reserve 不是“浪费掉的显存”，而是为 shape variation、collective、temporary allocation 和 failure recovery 保留的操作空间。Reserve 太大降低并发，太小会让系统在高负载时频繁 OOM 或 preempt。

## 装得下之后，还要检查搬得动

容量约束回答同时存什么，带宽约束回答一次执行必须读写什么，两者不能相互替代。若一个 step 做 `F` 次算术操作，产生 `D` bytes 的目标层级流量，其时间至少受到 `F/P` 与 `D/B` 的约束，其中 `P`、`B` 是相同设备和执行条件下可用的计算速率与传输速率；即使允许理想重叠，也只能取两者较大值作为下界，真实依赖、启动和争用还会增加时间。驻留 bytes 不是这里的 `D`：权重可一直占 HBM 却每步重读，KV 压缩也可能在读取后产生额外解包流量。

把问题倒过来：一秒至多能完成多少计算？用同一段工作量 `F` 除以时间下界，就得到 [Roofline 的两条上界](https://escholarship.org/content/qt78h8v7mr/qt78h8v7mr.pdf#page=3)。设耗时为 `t`，目标层级每搬一个字节能做的计算是 `I = F/D`：

```text
t ≥ max(F/P, D/B)    ⇒    F/t ≤ min(P, B·I)
两条上界相交时，I = r = P/B  （FLOP/byte）
```

在交点左侧，减少这一层的流量能抬高较低的那条上界；到了右侧，再省字节也不会抬高计算上界。以 HBM 为界，若一块权重第二次读取命中 L2，这次读取就不再计入 HBM 流量，但 L2 仍要交付这些字节。换层级要同时换 `D` 和 `B`。给 `P`、`B` 标清精度、峰值或持续测量条件，算出的交点是模型的分界，不是实测速度的拐点。比如[第44章的窄投影](44-decode.md#为什么单请求难以喂满-gpu)若连足够多的并行块都排不出来，算力与带宽可能同时闲着。

回到 `20 GiB` 的算例：如果新增运行形状让 workspace 峰值多占 `4 GiB`，且这个峰值会与 KV 同时驻留，那么 KV 连同其碎片的预算降到 `16 GiB`；如果峰值不共时，则应按执行时间线核算，而不是机械减两笔最高值。即使驻留预算只有 `16 GiB`，一次 Decode 在关键路径读多少仍由访问集合、复用层次和 kernel 决定，不能把 `16 GiB` 直接除以带宽当作每步时间。主线可转到[取舍](#trade-off)和[小结](#小结)，具体问题再分头查表示、分配或层级。

同一次 attention 扫描内，当前的 K 块已进寄存器时，可以用计算与访存的重叠窗口，把下一 K 块从 HBM 预取到共享 L2；判据不是预取是否发出，而是实际加载下一块时它是否仍在 L2。它可能先逐出别的有效块，也可能被同批其他块在消费前逐出，导致按需加载仍得读 HBM；若带宽已饱和，提前读还会争用当前流量。[受限内核对照](https://arxiv.org/html/2504.06319v1#Sx3)支持按工作点验这条路径，不意味着减少驻留 KV 或保证请求提速。计入预取指令、共享 L2 占位与逐出造成的重复读；没有可用重叠或留存窗口时，保留按需加载的原内核。<!-- source-family:SF-2025-ARXIV-2504-06319 -->

即使算子需要同一组输入，也要分开看索引按什么顺序查，以及每个线程怎样读。[Minuet 的稀疏卷积建表](https://arxiv.org/html/2401.06145v1#S5.SS1)把坐标查询分段排序，先定位再搜索局部区间，用制备成本换查找局部性；不改变哪些坐标需要匹配。另一条独立路径是让一个线程处理多通道，复用采样偏移与聚合权重。[DCNv4 表 10](https://arxiv.org/html/2401.06197v1#S4.SS5)在 A100 80GB SXM、FP32、batch 64、56×56×128、四组的同一输入配置下，只改这步线程映射，kernel 反由 1.45 ms 增至 1.53 ms；连续通道的向量化读写随后减少的是访存指令，不能和模块去 softmax 的对照混算。应按布局、dtype、密度和线程并行度分测排序/建表、kernel 与全链时间；局部性不够就保留直接查表，过度合并通道或对齐不合就退回原线程映射。 <!-- source-family:SF-2024-ARXIV-2401-06145 --> <!-- source-family:SF-2024-ARXIV-2401-06197 -->

因此先用容量账确认可行，再沿具体阶段核流量与关键路径。减少 bytes、改善分配和扩展层级是不同控制变量：前者可能改变数值，分配改变物理空位能否被利用，层级改变数据何时到达。下面按这个顺序讨论，最后再检查硬件与测量是否支持承诺。

<a id="三类缓解路径"></a>
## 减少 Bytes：表示、流量与数值资格

### 减少 Bytes

Weight/KV quantization、GQA/MQA、压缩或稀疏 retention 直接减少 resident bytes，但需要质量与 kernel 验证。

中等非结构稀疏还可用少量零padding换取更短的位置编码，而不强制模型变为2:4：一条[受限GPU格式分支](https://arxiv.org/html/2511.13061v1#S4)按行把递增column-index改成有限bit delta，长零段补入零payload以限制最大gap；row pointers、对齐后的values/deltas和位宽共同定义可消费对象。Warp合并加载两数组，用register内局部和与跨lane前缀和重建列号，再gather输入、归约输出，少读索引因此交换额外padding、地址重建与不规则输入访问。预期容量公式假设独立同概率非零，真实剪枝pattern不能自动继承；高稀疏时padding和gather可反而主导，较低稀疏时也可能比dense更大、更慢。格式保持的是同一已剪矩阵，不保证相对原未剪模型的任务质量或浮点逐bit一致；空prompt/短生成的局部速度也不认证prefill、大batch或服务SLO。应把完整payload/metadata、padding、pruning/转换、prefix-sum/gather及模型质量/完整生成回归共同计费；位宽、pattern、数值或净收益不合时，保留dense存储/成熟稀疏库、更保守剪枝与原模型，不让参数零比例直接成为可分配HBM或端到端加速承诺。
<!-- source-family:SF-2025-ARXIV-2511-13061 -->

减少传输 bytes 也不必改变算术精度。对 BF16 tensor，可以原样保留 sign 与 mantissa，只对指数做 prefix-free 编码：固定权重可离线准备，运行中的 activation、KV 或 SSM state 则需按 layer 收集指数统计，随压缩流携带 codebook，并在计算前还原同一 BF16 数值。Bit-exact 描述解码后的数值身份，不表示 tensor 在每个内存层都采用相同物理格式，更不自动证明在线 codec 没有额外延迟。

在线编码把瓶颈移向启动、变长 packetization 和多 lane 解码。有限 codebook 对未见指数必须提供可恢复的 escape/raw 路径；稀有值变多时传输可能膨胀，短 payload 也难以摊薄 header 与统计成本。[指数编码原型](https://arxiv.org/html/2603.15589v1)的芯片面积来自 synthesis，端到端收益来自通信占主导的 chiplet 仿真，不是通用 GPU serving 测量。因此应绑定 dtype、codebook、escape、shape 和链路验收完整 encode/transfer/decode 成本；解码身份不符、entropy 变化或净收益不足时，回退未压缩 tensor，而不是把无损数值当作免费带宽。<!-- source-family:SF-2026-ARXIV-2603-15589 -->

若瓶颈在跨设备传输中间activation，还可以保留少量变换系数后再重建，而不只对原数值作无损编码：先声明在哪一层、沿序列和hidden的哪些轴作变换，再选择保留频带与压缩率，接收侧重建后才继续模型。[受限频谱压缩分支](https://arxiv.org/html/2510.16418v1#S3)用低频矩形换较少传输，却不是原tensor无损；低频能量高不保证保留了当前QA所需的细节，任务分数接近也不认证数值、隐私或所有输入语义。复数系数、共轭对称与实数重建约定若没有闭合，就不能把论文示意补成可执行codec。FFT、索引/复数payload、padding与重建、每层压缩率搜索及链路都付费，专用加速器或多GPU带宽模拟不等同普通GPU的完整服务测量；计算占主导时还可能没有净收益。分布、重建或质量预算不合时，保留原activation、更保守压缩或无损格式，不由较高压缩比签发免费通信和正确答案。
<!-- source-family:SF-2025-ARXIV-2510-16418 -->

KV retention 还存在两个不同粒度。Token eviction 先决定保留哪些历史位置，简单且适配现有 accelerator；但每个
被保留 token 的完整 K/V vector 仍需从 memory hierarchy 取回。当 vector traffic 成为新的带宽下限，系统可以继续
选择 token 内的 elements：

```text
full KV
→ token-level importance / eviction
→ element-level selection inside retained vectors
→ layout-aware fetch + bounded approximate attention
```

第二层选择与第一层不是免费相乘。它需要保存两级 importance state、校准允许的 accuracy loss，并把非连续访问、
metadata、sorting 和 kernel/accelerator 支持纳入成本；否则省下的 bytes 会被 fragmented access 与 ranking overhead
吃掉。可重配置 sorter 能复用两级排序 datapath，但会引入 silicon specialization，离线 per-task calibration 也不能
自动转移到 production workload。把 Full KV 作为正确性基线：若两个可见位置得分相同，值为 0 和 2，完整输出是 1；按重要性仅留一个，重新归一化后只能得到 0 或 2。要求保持原注意力结果，就要保留完整可见信息或等价重算。允许近似且已验证误差时，如果缺少专用 kernel，或向量访问尚未主导，才有理由停在较简单的 token-only retention。

#### 少读 Weight 与少读 KV 的交点

Activation sparsity 和 KV sparsity 都可能减少 decode 读取，但省掉的对象并不随 context 同样增长：batch=1 时 projection 权重读取近似固定，KV 读取随已缓存 token 数增长。因此短 context 更可能受益于少读权重，长 context 更可能受益于少读 KV；batch 增大又会让不同请求的 activation 选择取并集，削弱 weight-read 节省。这个 byte-budget 交点只是起点，还要加入各自 kernel 的固定成本、实际 dtype、layout 和选择开销。完整权重／KV 仍驻留的实现，不能把少读的 bytes 宣称为可分配 HBM 容量。

决定运行分支时，应在同一高效 dense kernel 上测两条 sparse 路径，以相同任务质量预算约束保留率，再计入 scoring、gather 和生成长度带来的摊销；更换低效 dense baseline 会人为放大同一 policy 的收益。[Sparsity Crossover v1 §3–7](https://arxiv.org/html/2609.33889v1)显示固定 window 的小 PPL 差异仍可伴随远距检索失败，选择型策略也有一次构造成本。批量、质量 gate 或输出长度改变时应重测边界，而不是只按 context 长度切换；短输出、稀疏 kernel 开销过大或质量不稳时，保留 dense 读取与简单固定 composition。

<!-- source-family:SF-2026-ARXIV-2609-33889 -->

MoE精度还要分开resident账与decode读率账：容量向所有expert收费，batch-one每步只向选中的expert收费。prefix-readable权重可保持一个较深的驻留artifact，prefill读完整深度、decode按workload校准的tier表读前缀；tier改变不必重新编码。当同一正routing frequency同时乘该expert的畸变与读成本时，它从每expert的Lagrangian选择中取消，但仍决定总预算，跨domain混合或resident预算不继承此取消。大batch的expert并集、短输出的prefill会收窄收益，并增加profile、校准漂移和prefix kernel成本。[DuoRate v1](https://arxiv.org/html/2610.13328v1)只在一模型验证质量，流量为布局推算且prefix-read kernel未作端到端测量，质量实验也没有实际分离两相位；不能由低read bpw签发更低驻留容量或吞吐。条件不成立时保持静态精度/原预算，并按质量与实测完整路径重验。<!-- source-family:SF-2026-ARXIV-2610-13328 -->

#### 低比特收益还取决于同一 SM 内的 Compute Balance

低精度先减少 weight/activation footprint 与 memory traffic，但 W4A4 kernel 若让 Tensor Core 与 CUDA Core 工作失衡，理论 bit reduction 不会自动变成 throughput。Kernel owner 需要同时记录 quantization artifact、dequant/packing path、SM work mapping 与目标 batch regime；memory planner 只能消费经过质量 Gate 且有可执行 kernel 的 committed precision。

纯 W4A4 用更复杂的 intra-SM mapping 换高 batch 吞吐；低 batch、不同 GPU 或 kernel 未覆盖时，FP16、W4A16、W4A8 或 mixed fallback 仍合理。作者观察到 A100 在 batch≥64 才恢复优势，说明 benchmark batch 不能被误写为并发 SLO。Ch54 拥有 precision-residency identity，[Ch49](49-tensorrt-llm.md) 拥有 runtime integration，[Ch46](46-continuous-batching.md) 拥有 continuous batching，[Ch56](56-inference-scheduling.md) 拥有跨时间尺度的请求调度。

即使固定 batch 和 kernel，同一块权重能否留在 L2 仍会改变低比特收益。单个矩阵反复执行，适合隔离 tile 或累加器搬运成本；真实 Decode 则在重用它之前先经过多层不同权重。若中间读入的字节把权重逐出，两种精度便要按各自在该工作集下的流量重新比较。可先测单算子热跑，再按实际层序重放权重工作集，最后回到引擎分开测算子时间与请求延迟。[Blackwell 的受限对照](https://arxiv.org/html/2612.19167v1#S6)发现，以独立清缓存的开销抵扣计时不能重现这条路径；固定 SM 频率也不等于只固定算力，受测 B200 的 L2 带宽随之变化。重放和 profiling 增加验证成本，仍不能替代目标负载的质量和 SLO 验收；权重本来常驻缓存时，热跑仍有价值，不用它单独预测全模型加速。<!-- source-family:SF-2026-ARXIV-2612-19167 -->

#### Recurrent State 的量化误差会递归反馈

权重通常量化一次后重复读取，KV state 也多为写入后只读；recurrent state 却会经历 quantize、read、update、write 的循环，当前误差会成为下一步输入。它的 precision identity 因此要同时约束单步 error energy 与误差随时间的 decay / amplification，而不能沿用静态张量的平均量化误差。低比特状态仍可节省带宽，但必须在目标序列长度上验证稳定性，并保留高精度重置或 checkpoint。
<!-- source-family: arxiv:2608.27513v1; semantic-body-binding: recurrent-state-quantization-feedback -->

若在**相同输入与 gates**下，浮点状态按 `S_t=A_t S_(t-1)+B_t` 更新，量化存储引入本步误差 `epsilon_t`，则误差可写为 `E_t=A_t E_(t-1)+epsilon_t`。这使两份平均重构误差相同的状态也可能有不同长期影响：保留时间更长的方向会累积更多误差，被当前 query 强烈读取的方向则更直接影响输出。Temporal calibration 可按近似 lifetime 分配 bit budget，spatial calibration 再按 readout sensitivity 拟合 scale；两者是不同敏感度，不是已经证明普遍最优的统一乘积目标。

时序也改变误差解释。一条实现路径先从上一压缩状态恢复并完成本步浮点更新，再产生当前 readout，最后量化写回下一步状态；当前新增的写回误差于是首先影响下一次更新。Packed codes、scales 和高精度 pivots 必须共同就绪才能被下步读取，后台 writeback 不能只完成其中一部分就宣告 ready，容量还要计双缓冲和元数据。它用校准、解包和同步成本换带宽；gate-only lifetime 是近似，且 token 改变会使未来输入/gates 分叉，上述条件误差关系不是整条生成轨迹的稳定保证。极低位宽、长输出或校准漂移时仍应提高精度或回退未压缩状态；GDN/KDA 的受限实验不证明任意 recurrent 架构都有同样收益。
<!-- source-family:SF-2026-ARXIV-2609-38169 -->

### Lossless Weight Compression 需要与 GEMM Tiling 联合调度

Bit-exact entropy coding 可以降低权重存储，却会在执行时引入 decode bandwidth 和状态。只有 tile-level ANS decode 与 GEMM tiling、prefetch 和 weight residency 使用同一 plan，解压才可能隐藏在计算流水中；高熵 tensor 收益很小，decode 甚至会成为新瓶颈。

在 GPU 上让多个线程并行读取变长码时，等量的输入字节既不保证落在码字边界，也不保证各线程能解出等量权重。[一个 BF16 无损解码分支](https://arxiv.org/html/2504.11651v1#S3.SS3)为每块存基础输出位置，为每线程存从其分配读入字节到首个有效码字的相对位偏移；第一遍数得本线程的输出量，块内前缀和才能决定各线程在原序列中的输出偏移，第二遍重译并写回 BF16。这里不是每线程已有绝对输出指针，也不是固定宽度解包。两遍解码、块内同步、元数据、暂驻缓冲与重叠失败都要计入内存及执行预算；低批且原权重已驻留时，省存储可能换来更慢的前向，不满足延迟约束则保原格式或其它已验 codec。<!-- source-family:SF-2025-ARXIV-2504-11651 -->

硬件缺少便宜的分支、变长 scatter 或段内 scan 时，无损编码还可以用规则的 block 工作换取解码可执行性。一条[受限 NPU 路径](https://arxiv.org/html/2604.03298v1#S5)原样保存 sign/mantissa，只对 exponent 做可逆整数映射；组内统一选低/高位宽并带 mask，按层次 folding 对齐字节，再通过 transpose 把段内 prefix-sum 依赖转成跨行计算与 exclusive offset。这里的“位宽选择”不改变浮点数值，codec 的映射、组长、布局与 decoder 仍必须共同绑定。规则化会放弃部分压缩率，也支付临时 buffer、参数统计与解码带宽；作者 bit-identical 核验不替我们验证实现。Device-kernel 吞吐不包含 PCIe，所测端到端收益主要对单 NPU 放不下权重的 CPU-offload baseline，不能外推所有 resident 模型。熵、工作集、硬件指令或总延迟不合算时，保留原 tensor、成熟 lossless codec 或经质量验收的数值量化，不能把可逆重构叫免费传输。<!-- source-family:SF-2026-ARXIV-2604-03298 -->

这条分支不改变模型质量，但增加格式、kernel 与恢复复杂度。Batch、shape、模型和 GPU 改变后必须重新测量，普通未压缩或低比特量化权重仍是更简单的可共存选择。


<a id="新证据如何改变本章的设计边界"></a>
### 数值可复现性也会占用 Memory Budget

无损压缩可以恢复同一浮点值，数值量化则不能；但即使输入值一致，不同 kernel 的归约次序与中间 downcast 仍可能产生不同输出。Greedy decode 只是在给定 logits 中取最大值，不会消除这些误差：当最大两项的 margin 小于计算扰动时，选择可以翻转，随后生成路径又会分叉。因而“bit-exact 解码”“同任务质量”和“同一生成轨迹”需要分别验收；为提高复现性而保留更宽的中间量，也必须重新计 workspace 和带宽。

<!-- body-source:SF-2026-ARXIV-2606-21023 -->
一条受限的误差补偿路径针对的正是这份差别：异构 GPU 上 greedy decode 仍会因 kernel-boundary downcast 累积而翻转；HEAL 用 INT16 Q/K/V 与双 16-bit GEMM 误差补偿换取接近 FP32 的功能复现性。这条路径只在 exact-v1 披露的任务与系统边界内成立；`arXiv:2606.21023v1 §6 Conclusion; Appendix B error, flip-rate and truncation studies` 记录了未证明范围。硬件、精度或 kernel identity 不匹配时回退到已验证精度路径并重新测量 memory/latency；原有简单路径在其假设成立时继续共存。

<a id="提高利用率"></a>
## 提高利用率：把空闲字节变成可提交的页

Paging、prefix sharing 和更精确 admission 减少预留与碎片，却不改变每个有效 KV element 的逻辑需求。

静态池的优点是每个消费者都知道自己的边界；动态共享要补上同样强的边界，而不能只更新一个 free-bytes 计数。最小正确顺序是：扩容时先准备 payload、映射和完成事件，再发布可消费版本；缩容时先停止新引用、等待最后消费者结束，再释放 backing。精度页、KV 页和 reserve 页可以复用这条提交原则，但各自的数值身份、读写和恢复条件不能合并。

### Weights 与 KV 的联合 HBM 预算：可提交的运行时精度页

静态量化在 workload、expert hotness 与 KV demand 稳定时最容易复现：model artifact 只有一个精度身份。MoE 与长上下文同时出现后，冷 expert weights 与活跃请求 KV 会竞争同一 HBM；把 weight footprint 永久固定在最坏情况，会拒绝本可服务的请求。

一种受控演进是把每个 expert linear block 的 bit-plane 当作 page，并区分 desired precision 与 committed precision。planner 可以依据离线 sensitivity、在线 routing 和 KV pressure 提议目标精度，但 memory manager 只有在状态转换完成后才能提交：降精度先降低 committed bitwidth 再释放多余页；升精度先加载页，再提高 committed bitwidth。kernel 始终只读取 committed state，避免把未完成搬运当作可执行 artifact。

权重因此从静态 artifact 扩展为受策略控制的 runtime state，也新增 calibration drift、prompt-conditioned policy、CPU-GPU traffic、mixed kernel 和失败恢复问题。quality policy、tenant 与 request identity 必须进入 trace；严格可复现、精度预算固定或 transfer cost 高时，静态 weights 仍更安全。当前证据限于三种 MoE、作者 workload 与无生产 arrival/tail-SLO 的实验。

<!-- source-family:SF-2026-ARXIV-2605-28095 -->

提交顺序正确，仍不保证不同精度共享同一份数据：若每个 bit-width 都独立量化并作为 cache object，低精度命中不能直接扩展成高精度，邻近 token 会重复读取同一 expert。比如 1,024 个权重，每一位平面有 128 字节。若三位索引恰好是五位索引的前三位，而且这三个位平面仍驻留，升到五位只需再取 256 字节的索引；若两种索引单独训练、编号不相容，就要另取完整的 640 字节。这里没算码本、对齐和设备最小读块，真正的 I/O 差额还得实测。

一个受限替代把单份最大深度索引组织为 prefix-compatible tree codebook，再将各索引位存成可独立读取的 bitplanes；先由 routing 与离线误差代理选深度，再只从 SSD 补齐缺失 suffix，所有所需 plane 就绪才可执行，CPU 在寄存器重建并立即消费，不另物化整份 BF16 expert。[这条跨精度状态链](https://arxiv.org/html/2611.03173v1#S5)把 SSD、DRAM 与 compute 的身份连在一起，却不让平均 bit budget 等于实际 miss bytes；省略跨 expert 误差项、经 PAVA 修正后的 greedy 最优也只针对修正 surrogate，不是当前 token 质量或缓存最优。单份 8-bit 索引仍是 fixed-4 payload 的两倍，codebook 的小比例又以 8-bit payload 为分母，所有离线构造、校准与 host/GPU 状态都须计费。mmap 同样可以保 prefix 共享，显式管理相对它的差额同时含 residency、replacement、I/O 与 scheduling，不能归于物理不连续或一个开关；同请求/精度的隔离对照与整 runtime 对照也须分开。证据限本地 batch-one、prefill 可预热后的有限 decode，GLM 数学与 Qwen 部分质量有退，不授所有任务无损、冷启动或尾延迟 SLO。Prefix 资格、质量或净搬运不合时，保静态精度、独立已验格式与原 offload 路径，不把 bitplane 命中率自行升级为可服务能力。<!-- source-family:SF-2026-ARXIV-2611-03173 -->

### 双模式 Weight 与 KV 的非对称共享

固定精度和固定 weight/KV 分区，在质量优先、流量稳定时最容易解释，也避免运行中重载权重。突发请求让 KV 挤满 HBM 后，可以把可独立读取的低精度权重长期保留，只让高精度 residual 与 KV 共享物理容量：降到 fast 模式释放 residual 的使用权，回 full 模式则从 host 分块恢复 residual，全部恢复完成后才在 forward 边界切换。这个提交边界不同于单个请求边界；同一请求前后可能使用不同模式，恢复高精度不会撤销已经生成的低精度历史。

逻辑 free 也不等于可立即撤销所有虚拟映射：若 worker 仍有 in-flight KV 读取，共享页 manager 必须协调用途变化，而不能让 scheduler 回收直接破坏读地址。[DPS v1 IV–V](https://arxiv.org/html/2609.34380v1)采用长期 KV 映射、residual backing 与双模式 CUDA graph，因而增加 host residency、PCIe 传输、状态管理和 graph 成本。其 effective pass@1 同时含 SLO 与质量，不能证明精度等价；静态 FP8 有时已满足压力目标，低压力也可能不获益。质量门不允许模式混用、恢复带宽不足或共享页状态不可靠时，继续使用静态精度及明确的 KV 容量／admission 限制。

<!-- source-family:SF-2026-ARXIV-2609-34380 -->

另一种共享不是把weight送往远端GPU，而是在同一GPU内让多个实例的不同虚拟地址映射同一份只读physical page。Hash只提名重复页，必须精确比较后才合并；权重加载还可先比较host source，避免重复H2D。随后第一次写入不能直接改变共享页：kernel只报告fault，由用户态handler协调copy、remap、权限与引用；连原physical-handle owner写入，也须先把共享所有权交给仍在读取的实例。[受限gKSM路径](https://arxiv.org/html/2610.25219v1#S3.SS4)补出这份跨权限责任，不证明任意并发/allocator组合正确。扫描、host验证buffer、copy/remap、锁与fault等待均收费，聚合RPS因能驻留更多实例而变好也不等同请求延迟或质量保证；粗粒度页仍可能泄露共享信号。可变页频繁写、驱动不支持或信任域不相容时，保实例私有页、显式只读共享与原容量限制，不从内存相等推租户可互信。

<!-- source-family:SF-2026-ARXIV-2610-25219 -->

### 离线批量推理的跨 GPU 权重共享

离线大批推理若沿用 data parallel，每张 GPU 复制完整 weights，控制最简单，却会把本可供 KV 与 batch 使用的 HBM 固定占满。节点内互联空闲且 workload 以 throughput 为目标时，可以把 layer weight 只放在 owner GPU：大批次让 owner 将 weights 流送给 peers（weight-as-stream），小尾批次则把 activations 送到 owner 计算（compute-as-service），运行时按传输量选择分支。

它用 fabric bandwidth、同步和 layer-owner 故障域换 HBM 容量，且只在传输可被大批计算摊薄、尾部 activation 明显小于 weights 时成立；在线 tail-SLO、跨节点慢链路或 owner hotspot 会使收益消失。常规 DP 在模型可装下、请求小或隔离优先时仍更可预测。作者离线推理实验不证明该设计适用于持续到达、跨机通信或任意模型形状。

### HBM Partition 是可版本化的 Runtime State

当 expert weights、KV 与 workspace 竞争 HBM 时，静态配额简单且可预测，但会在请求形态变化后同时制造 expert miss 与 KV spill。动态 controller 可以用 re-prefill cost、expert load、TTFT/TPOT SLO 和 topology 估计重映射 pages；它只提交 partition proposal，expert/KV owner、迁移完成和 rollback 仍由 runtime 负责。预测不稳或互连不足时，静态分区仍是更安全的共存方案。<!-- source-family:SF-2026-ARXIV-2609-13537 -->

异构 coherent memory 又引入另一条分支：HBM 与 host 可以并发取数，因此 residency 不只是冷热搬运，还要估计 overlap、contention、NUMA 和 coherence cost。没有一致寻址平台或 overlap 无法验收时，显式迁移与固定驻留仍更清晰。<!-- source-family:SF-2026-ARXIV-2609-13592 -->

### 混合序列模型需要 Typed Memory Pages

统一 page size、统一 eviction 在状态同构、访问路径相近时能降低 allocator 与 scheduler 复杂度；混合 Mamba–Transformer runtime 同时拥有 recurrent state、attention KV、weights 与临时 workspace，它们的更新频率、可重建性和 fault cost 不同。因而 page identity 应携带 state type、model/request revision、placement owner 与 recoverability，allocator 只能提供容量，执行计划才决定何种状态可迁移或驱逐。

Beam search 的 recurrent state 还可拆为共享 immutable root、分支 transition log 与按需 materialized state。这样不必为每条 beam 复制完整状态，却把 ancestry、replay 和版本一致性变成 memory contract；分支长、状态不可重建或普通 sampling 宽度很小时，直接复制仍更简单。该分支适用于可重放的线性/recurrent transition，不应外推到任意 hidden state。

<!-- source-family:SF-2026-ARXIV-2609-12399 -->

Typed pages 能减少错误 eviction 并改善分层放置，但会增加页表、碎片、迁移路径和 kernel dispatch 复杂度；工作负载单一或状态规模很小时，统一页仍更合适。arXiv:2605.22416v1 的系统与实验只支持其混合架构和披露环境，不证明同一分页策略在所有 Mamba、Transformer、硬件与 SLO 下都占优。

<!-- source-family:SF-2026-ARXIV-2605-22416 -->

### Reserve Reclaim 先与更简单的 Chunk Policy 比较

Prefill 为峰值 workspace 预留 HBM、Decode 又长期闲置这部分时，可用 CUDA VMM 暂时把 reserve 页借给 KV pool，并在下一次 Prefill 前撤销映射。它证明 reserve 能成为可回收状态，却不意味着应先引入动态映射：降低 chunked-prefill 的 `max_num_batched_tokens` 可能以更小复杂度释放更多 KV，且对 TTFT 影响很小。正确顺序是先测简单 chunk baseline，再只为剩余容量窗口启用 VMM；后者带来映射抖动、回收 deadline 与 TP 下 reserve 稀释。`arXiv:2608.23658v1` 的负结果和机制只覆盖作者 runtime/hardware，不能外推统一阈值。

<!-- source-family:SF-2026-ARXIV-2608-23658 -->

预留页借给 KV 解决的是同一 GPU 内两类 tensor 的物理容量分配；它不等于把仍有效的 KV 搬出 GPU。[eLLM 的受限实现](https://arxiv.org/html/2506.15155v1#S4.SS3)使 activation 与 KV 仍有各自逻辑连续的 tensor 地址和生命周期，从已不活动的 slot 回收 backing，再把同类物理块映射给另一池。若某次 prefill 不能靠这种重分配同时满足 activation 和 KV 容量，另一层折中才是把暂不解码的 KV 写到 CPU 缓冲，再在真正需要前取回。前者要付映射、同步和回收成本；后者还要单计双向数据传输与 decode 等待，不给在用页无条件换主，也不把更短的 TTFT 当作更好的 TPOT。作者的在线消融显示 CPU 缓冲能缓解高负载 prefill 排队，但拷贝不能总被计算掩盖，叠加两层弹性也未必有最高吞吐。先保固定或 chunked-prefill 的已测基线，再分别用目标到达率、两类延迟目标和拷贝完成状态决定是否开启借页与缓冲。<!-- source-family:SF-2025-ARXIV-2506-15155 -->

### Storage-backed Inference 需要可证伪的资源证书

把模型或状态放到 storage-backed memory 时，逻辑 representation、语义 demand、scheduler request 与物理 traffic 不能混成一个“内存使用量”。Resource owner 应分别声明 RSS、page cache、board-wide memory 与 I/O authority；异步复用还要记录可保证 output exactness 的 horizon、fault cell 与失效回退。这样能区分“数据存在”“被请求”“真正传输”和“在限定 horizon 内等价”，代价是跨层 accounting 与更复杂发布证书；状态小或完全常驻时，普通 HBM accounting 仍足够。`arXiv:2608.23805v1` 只在作者单一主实验模型、设备与 64-token/logit/route horizon 上支持该机制，不证明 recurrent/upstream state 全局等价。

<!-- source-family:SF-2026-ARXIV-2608-23805 -->

### 多类 Cache 共享 HBM 时，Allocator 与 Router 必须共用一个 Contract

把 embedding hot cache 与 KV cache 固定切成两个显存池，在访问分布稳定、迁移代价高时最容易预测，也便于分别调优。但生成式推荐同时具有大规模 embedding lookup 和自回归 KV state；当 steady、trend 与 burst workload 改变两类 cache 的边际收益时，固定比例会让一侧空闲、另一侧 miss，并把 H2D refill 推入 P99 关键路径。此时 memory allocator 不能只按局部 hit rate 改分区，request router 也不能只按 node load 分发：二者必须读同一个 committed residency map、迁移进度、KV/embedding locality 与 tail-SLO budget。

在线策略可以提出新的分区比例和路由目标，但只有页面迁移完成后，memory manager 才能提交新容量视图；burst recovery 还应限制动作幅度或回退最后稳定分区，避免控制器追逐短时流量而产生 cache thrash。联合控制换来对 workload drift 的适应性，却增加 policy drift、跨节点路由、迁移流量和失败恢复。单一 cache、分布稳定、链路拥塞或严格确定性优先时，静态分区仍更可靠。`arXiv:2605.04450v1` 只在作者的生成式推荐系统、32-node A100、8K–15K sequences 与三类 workload regime 下验证该设计，不证明普通 LLM serving 拥有相同最优比例或延迟收益。

<!-- source-family:SF-WHEN-KV-MEETS-EMBEDDINGS-DYNAMIC-GPU-MEMORY-ALLOCATION-FOR-ACCELERATING- -->

共享pool仍不等不同tensor可直接交换容量：expert weights、KV、SSM与conv state的allocation粒度和执行布局可能不同。[Rimuru的受限分支](https://arxiv.org/html/2610.40305v1#S5)让各类型用自己的page size/table解释同一pool，以LCM huge-page对齐与多级split/merge组织回收；只有子页全free才能合并parent，conv row仍需连续分配，不能从共享宣称无碎片。Page-aware FusedMoE可直接读非连续expert页，却另付indirection与双buffer驻留。扩容先等copy event完成再publish新table，缩容则等当前forward消费完成才invalidate/reclaim，两者不是同一个“搬完就释放”条件。Offline hotset、prefix policy、hysteresis和EOL仍是局部策略，burst后过度offload会使恢复变慢；有限Qwen/两consumer GPU平台的baseline都禁CUDA Graph，single-token kernel也可反慢，piecewise graph描述不等完整生产已验。Profile/prefetch、metadata、全部buffer/页迁移和质量/端到端回归均计费；容量map、消费者或净收益失配时保full-resident、static/原allocation与较保守offload，不由共享字节池批准任意layout兼容、所有rate净速或SLO。<!-- source-family:SF-2026-ARXIV-2610-40305 -->

大页能否归还还取决于小页的回收时机。若 A、B 两个请求的小页交错占了每个大页，A 完成后即便出现很多空小页，只要每个大页仍有 B 的活引用，就没有同等容量能转给另一类状态。[Jenga v1](https://arxiv.org/html/2503.18292v1#S4.SS3) 尽量在一个大页内分配同请求的小页，让它们更可能在相近时间可回收；可逐出但仍有效的前缀，与完全空闲、仍在读的状态也不能混计。这不是无碎片保证：生命周期不再一致、页内剩余空间难填或者更大的 batch 拉长每 token 延迟时，净收益可能变小。应分别量可转交页数、复用和 TTFT/TPOT，再与分池或较保守的分配比较，而不是根据已释放的小页数调整全局容量。<!-- source-family:SF-2025-ARXIV-2503-18292 -->

多模型切换还可在 tensor 身份上复用驻留：建立精确权重 tensor 到地址的映射，只为下一模型加载缺失对象，再让暂不活跃模型的空间供请求 KV 使用。相同 tensor 可以共享，不同权重不能因同 shape 或相近功能就合并；调度器应读取当前驻留/搬移状态提出 GPU affinity，而不是按模型名假定全部权重已经可用。Tensor 连续分配、迁移与引用更新又是对象级责任，不由一个总容量和证明无碎片。<!-- source-family:SF-2025-ARXIV-2512-01357 -->

同一模型内也可以让 KV 暂借权重占用的设备页，而不改变权重的数值身份。[MIRAGE 的受限机制](https://arxiv.org/html/2507.11507v1#S3.SS3)保留权威的只读 host 权重，所以在最后一个设备消费者完成后可撤销该设备副本而不写回；恢复时须等对应权重重新可读，才能执行下一层。活 KV 则按是否已有等价副本、能否重算和请求剩余预算判断，不能套用只读权重的回收规则。GH200 的特定带宽使部分权重搬运可与计算重叠，轻载中激进借页也会拉长 token 间隔。预算应同时计主机副本、恢复时间、争用及等待，回收失稳时保留最低常驻权重或原 KV 配额。<!-- source-family:SF-2025-ARXIV-2507-11507 -->

[Tangram 的受限设计](https://arxiv.org/html/2512.01357v1#S3)把这个分配与请求放置接口连接起来，不采用其未闭的 bin-packing 伪码为完整最优配方，也不声称所有分页都会破坏 coalescing。原测量假定缺失 tensor 已命中 host cache，低 locality 或排队主导时收益缩小，Decode 还可略退；全部地址表/失效、host 驻留、搬移与 RPC、分配/合并和独立数值/请求回归均付费。身份、连续空间或总费用不合时，保私有权重、原 KV 配额、显式冷加载与成熟 allocator，不由 TTFT 局部改善批准任意不同模型共享、零 Decode 代价和全局 SLO 最优。

容量评估还必须跨越单个组件：在冻结生成主干的多模态 pipeline 中，text encoder 只运行一次，缩短其耗时未必缩短整次生成；但 encoder 长期驻留的字节会挤压反复执行的 denoiser 工作集。若两者加 activation / scratch 超过可用设备容量，原本不在时延关键路径的 encoder 也能通过分页影响每个生成 step。一条条件化分支是用较小 encoder 加校准 translator 对齐原接口，释放工作集容量，再选择 denoiser 常驻或 weight streaming；资源 planner 拥有 residency，质量验收仍须核替换后的条件表示和最终生成，不能由 feature 相似度直接通过。

`arXiv:2609.21849v1` §4 / Figure 3 的 RTX 4070 Ti 12GB、1024² / 4-step 配置超过约 11.2GB 可用预算时，作者测得 denoising latency 退化约 40 倍；这不是一般分页倍率。0.6B encoder 加 187M translator 在 25% denoiser residency 下约 6.7GB，只付约 3% step-time 代价。另一台 96GB RTX PRO 6000 全部可驻留时，低 residency 反因 PCIe 补给赶不上计算而更慢；Table 3 同 BF16 整次时延仍为 0.47s，省 encoder 时间不等于 pipeline 加速。两平台不合并收益，24-prompt 匹配质量检查只属受限证据，扩大 matched 切片是后续验收建议；作者的 `2W_max + A_max` 仅属双缓冲配置，不是通用容量下界。质量回归或工作集本就能常驻时保留原 encoder / 全驻留；UMA 共享池也不能把 host offload 当成释放总内存。<!-- source-family:SF-2026-ARXIV-2609-21849 -->

即使更慢的 memory tier 能容纳全部 experts，“容量足够”也不等于“路由后的计算单元被充分占满”。请求只激活少量且分布偏斜的 experts 时，resident weights 解决的是供给带宽，未解决 core occupancy 与 hot-expert contention。更完整的执行路径需要把 co-activation placement、local multicast、load-aware fetch 与 router 输出共同规划：memory pool 只交付不可变 expert weights，router 仍拥有语义选择，executor 决定如何把已选工作映射到可用计算单元。

这条分支用专用 near-memory 组织、放置校准和更复杂的调度换取较高 bandwidth density；路由分布漂移、专家集中度低或硬件不可得时，通用 GPU/HBM 的常驻或按需加载仍更稳妥。`arXiv:2608.13962v1` 的结果来自作者 measured-plus-modeled ReRAM/H20 系统、Qwen3.5 与 GLM-5.2 workload，没有公开可部署芯片 artifact，不能把延迟、能效或 occupancy 结果写成现货硬件保证。

<!-- source-family:SF-2026-ARXIV-2608-13962 -->

<a id="扩展层级"></a>
## 扩展层级：容量、读取窗口与恢复

CPU/SSD/off-node cache 扩大总容量，却加入 transfer latency、bandwidth contention 和 consistency。它们把“装不下”改成“何时值得搬”。

最简单的基线是在需要时完整加载，等待完成再执行；它多付一次显式等待，却容易维持对象身份。预取只有在未来消费者可预测、目标 buffer 仍可保留、链路有余量时才能隐藏等待。若某页需要搬运 `M` bytes，慢层有效带宽为 `B_slow`，可重叠窗口为 `W`，则忽略固定延迟时至少会暴露 `max(0, M/B_slow - W)` 的等待；队列、随机访问、错误预测和额外副本只会进一步改变这份局部估计。扩容不等于扩大读取窗口，更不等于传输已经完成。

在按层执行的 Decode 中，下一位消费者不一定还在同一个 token：当前 token 的最后几层与下一 token 的首层共享同一条搬运时间线。[Pie 的受限方案](https://arxiv.org/html/2411.09317v1#S3.SS3)让 CPU 上的 KV 层按即将使用的顺序排队换入，并可在步末提早取下一步的首层。取早了会挤走还可暂驻的数据，取晚了则让 GPU 等待。因此扩张容量不是一次性配置：一旦计算暴露换入等待，就缩小下沉范围；若新增容量并不能承接更多请求，也没有必要继续扩张。作者在 GH200 和指定请求分布上观察到高到达率才更易兑现容量收益，不能把这当成任意 CPU 链路或低负载的零开销保证。状态未就绪仍必须等待，显存够用或链路余量不稳时保留 GPU 驻留或较小扩张。<!-- source-family:SF-2024-ARXIV-2411-09317 -->

对 flash 上只按当前激活取权重的模型，还可用当前层预测一整个后继层组，以较大块提前搬回可复用的通道；实际 Top-K 就绪后，预测没有覆盖的必需权重仍按需补读，不能把预测集合当最终掩码。[ActiveFlow v1 的端侧分支](https://arxiv.org/html/2504.08378v1#S3)因此把小块补读留在暴露时延里，只将大块预取与计算取较慢一侧来估计重叠。组深要同时受当组与预取组 buffer、权重缓存和 KV 的快层预算限制；稀疏蒸馏另付训练费且不使原模型无损。作者 Q4_0 手机 CPU 解码在不同 flash/计算工作点可反退，不能由更小 DRAM 驻留批准整请求净速；预测、质量或预算不合时，缩小组、保按需读或更大快层驻留。 <!-- source-family:SF-2025-ARXIV-2504-08378 -->

权重下沉到 flash 后，“少读多少 bytes”还不能代表“少等多久”：相同 neuron 保留率，分散小读可能比多读一些相邻通道更慢。单按 activation 大小选 top-k 在权重驻 GPU、带宽容易饱和时仍合理；逐帧 VLM 的激活更平滑、慢层访问又主导时，可以先按设备 profile 得到不同 chunk 大小的读取代价，再以 neuron 重要性与预计读取时延共同选择连续窗口，去掉重叠并受 channel budget 约束。离线按激活频率重排权重、运行时同步重排 activation 可增加连续性，但这条分支允许有损选择，不是对原模型无损的普通 offload。<!-- source-family:SF-2025-ARXIV-2511-18692 -->

这也引入新的近似与费用：chunk 时延加和省掉控制器与队列的部分交互，贪心会遗漏相邻低分窗口合并后的收益；线性预测偏差在受测设备上近似保序，不是任意 SSD 的保证。[受限逐帧 VLM 对照](https://arxiv.org/html/2511.18692v1#S4)的最大倍率属于 I/O、相近质量由插值比较，端到端收益更小，选择本身约400ms/模型且同质量可能多算一些通道。校准、重排、全部读取与选择、encoder/KV 驻留和任务质量都须计费；换 I/O path、更多权重可常驻或净延迟/质量不合时，应回到简单 top-k、完整读取或更大驻留预算，不把存储局部倍率当作实时 Serving SLO。<!-- source-family:SF-2025-ARXIV-2511-18692 -->

分层也可按精度可用性而非完整权重的有无执行：[StrataFlux 的受限分支](https://arxiv.org/html/2611.08363v1#S3)在快层保完整 low-bit base，只为重要 channel/token 从慢层取 refinement，以提前选择、延后补偿和跨步 cache 扩大重叠窗口；miss 时本步保 base，后台加载给后步。因此质量随 refinement availability 改变，不是 exact full-weight offload；base/refinement 版本索引、cache budget 与 skip/wait 须共同管理。dedicated GPU 的 host RAM 与 unified memory 的 SSD 是不同路径，95.4%也可指相对量化基线慢4.6%，不能当增速。慢层总存储、拟合/额外计算及回归仍计费，质量或净预算不合时等待 refinement 或回完整路径，不由不阻塞批准无损推理。
<!-- source-family:SF-2026-ARXIV-2611-08363 -->

值得缓存的经济点，还必须属于可运行的配置集。经典复用间隔规则在固定价格与访问模型下比较DRAM容量rent和反复storage访问的费用；当host处理I/O、DRAM带宽及尾延迟开始约束可用速率，标称SSD IOPS就不能直接进入同一成本式。[一条受限重估分支](https://arxiv.org/html/2511.03944v1#S4)先为host与数据搬运计价，再用容量、带宽和latency目标筛出可行cached set，最后检查经济点是否在其中；已有可行配置也可能并非经济最优，反之成本式的最优点也可能装不下或达不到吞吐。其秒级结论依赖理想频率缓存、单块粒度、read-dominant/local路径及器件/排队模型，不是现货SSD、通用KV或生产p99的实测阈值；离散访问的plateau与ties也不继承严格唯一threshold。Trace/价格、host I/O、全部传输/模拟校准和介质写入费用须共同重验，endurance、GC与突发未闭时不签部署TCO；负载或净费用失配时，保DRAM常驻、较保守层级和直接测量，不由更高标称IOPS批准自动下沉。

<!-- source-family:SF-2025-ARXIV-2511-03944 -->

何时值得搬之前，还要确认谁在提交和完成搬运：payload 直接在 NVMe 与 GPU 间 DMA，不代表 GPU 自己拥有存储队列或 host 调度已经消失。一个受限分支把命令队列、buffer 映射与在途引用留给用户态 host，只让内核负责设备设置与通知；DMA 完成前不能释放 buffer，跨 NVMe/RDMA 的先后关系仍由应用 barrier 保证。[uGDS 的必要机制](https://arxiv.org/html/2610.30868v1)因此不是透明共享文件系统，而依赖独占 raw device、CPU polling 和显式生命周期。绕过部分通用路径能省调度，却增加隔离、地址注册与失败恢复责任；首次 batch 设置与稳态也须分开测。所测 SSD-hit workload 的局部改善不授多 SSD、网络存储或 SLO 保证；设备不能独占、同步边界不清或完整费用不合时，普通 GDS/文件接口和成熟队列仍应保留。<!-- source-family:SF-2026-ARXIV-2610-30868 -->

若稳态命令队列也交给 GPU，长往返下还须避免把每次等待都变成持续占用 issue 的轮询。可将已写好的连续命令合并通知设备，完成时一次收割多个响应；每个复用槽保留递增的完成计数，申请者记住本代目标，而不是把一个共享完成标志反复清零。[GNoF 的受限远程 I/O 路径](https://arxiv.org/html/2611.21288v1#S4.SS3)还要求响应结束前不得重用槽，先发布状态再更新计数，并满足 NIC 写入对 GPU 的可见性；代际计数本身不替代这些次序。异步 page fill 的原持有者未推进时，别的等待者可以接手同一在途 handle 的完成收割，而不是重发一份请求；发布页面前仍要确认它属于原 fill，无可替换槽时先退回调用者排空已有引用。这里的 helping 与批处理仍会占用 warp、内存带宽和元数据，DRAM 饱和也会饿住完成队列。全部注册池、队列/页驻留、通知/收割、重试与独立消费回归均计费；生命周期、可见性或净收益不合时，保原 host 队列、显式完成与 staging，不由较低 SM issue、无需清标志或一次 takeover 批准任意并发的活性与端到端净速。<!-- source-family:SF-2026-ARXIV-2611-21288 -->

即使提交者和buffer寿命已经明确，直接DMA也不自动比host staging更适合当前阶段。比较路径时，读应到同一GPU buffer已可消费、写应满足同一可选持久性要求，并固定文件范围、逻辑bytes与顺序；仅比较存储调用返回，可能漏掉host路径的复制，也可能误判直接路径的排队尾部。在这些共同端点上，backend、实际发出的请求shape与允许的placement可以按读写phase联合选择；共享设备上的各流单独最优，也未必组成满足前后台目标的组合。[受限GDS对照](https://arxiv.org/html/2611.17824v1#S5)支持这条条件分支，而不是GDS普遍较慢或在线控制器已保证所有SLO：应用实验含预验证固定phase-map，压力切换由外部state label触发，rank-local step尾部也不等每步最慢rank的尾部。探测/校准、buffer注册、host与GPU复制、切换排空及失败回退均须计费；拓扑、负载或完整端点不匹配时，保留固定已验路径或host staging，不用少一次copy签发端到端训练/服务收益。<!-- source-family:SF-2026-ARXIV-2611-17824 -->

统一内存机器则有不同的直接路径：把 expert 存成与执行后端量化布局一致的连续 record，miss 时直接读入预分配、GPU 随后原地消费的 buffer，可省一份额外用户态 staging，却不等同物理 GDS。[DeepInfer-Mac 的受限机制](https://arxiv.org/html/2610.36564v1)将异形 record 计入同一逻辑容量预算，并据 slot 数约束 Prefill expert batch；dense 权重、KV、临时数组和 OS 仍在预算之外。容量准入又必须认识 lazy GPU 生命周期：同一临界区同时保护 request group 的 hits 与 misses，lease 释放后仍可能转交给 GPU pin；保护最多两个旧组，并仅在给下一 demand group 留足 free/evictable slot 时接纳 optional reads。其容量证明依赖单 compute thread、每组大小与旧 pin 数等条件，只说明下一 demand 不会因已准入 optional read 无槽可用、live buffer 不被过早覆盖，不证明 SSD 时延、任意并发或全进程内存上界。

驻留 expert 的计算可与 miss 读取重叠，既有 next-layer 预测与 demand-first、低优先级插入则继续用于抢先读；它们不是这里新发明的缓存原理，错误预测仍消耗读带宽、污染未锁旧项，已发 I/O 也不会瞬时取消。更重要的是，原文修正后的 allocator 只给出 record 容量 audit，其余历史 timing 使用旧 allocator，不能把新版容量约束与旧速度拼成严格预算下的净收益。单序列 M4/24GB/内部 SSD、混合低比特有损 checkpoint 的可执行性，不保证原模型质量；冷请求与 warmed decode、采样 footprint 与真实峰值也须分开。转换、冷启动、全部必要/推测读写及磨损、额外驻留和质量回归均计费；模型或布局变化、预算不足与预测失配时，保留拒绝过小预算、减少 optional reads 和按需加载的分支，不由“能装下”签发交互延迟保证。<!-- source-family:SF-2026-ARXIV-2610-36564 -->

可淘汰不等于值得淘汰。若专家按层循环被访问，而快层放不下完整一轮的工作集，仅按最近使用反而可能先淘汰下一轮最早再用的专家。[修订后的受限对照](https://arxiv.org/html/2610.36564v2#S6)先沿用 lease/pin 筛出允许覆盖的槽，再按当前层到下次访问的距离和衰减访问频率估计哪个候选最晚再用。这只改变可淘汰集合内的排序，不让预测器越过对活跃 buffer 的保护。作者的第二台设备实验只覆盖同一转换 checkpoint、单序列、相同提示、LRU 预热四个 token 和同长的 teacher-forced Decode 段；路由分布漂移或实际收益被预取和排队吃掉时，保留简单 LRU/按需读取并独立验收完整请求。<!-- source-family:SF-2026-ARXIV-2610-36564 -->

远端命中还须与当前设备的重算速度比较。若 `n` 个 token 的 KV 读取近似为 `T0+ns/B`，重算为 `n/R`，其中 `s` 是每 token 字节、`B` 是有效带宽、`R` 是实际 prefill token rate，则先须 `B>sR`，有限带宽下还须 `n>RT0/(1−sR/B)`；`n>RT0` 只是必要下限。这是需按后端、并发与长度校准的局部模型，不是恒定参数保证。[受限远端 KV 研究](https://arxiv.org/html/2610.21500v1)中最快远取的 median 仍慢于重算，容量收益、均值与尾部因此要分别验收；异步路径又改变了实际命中人口，不能将组合改善全归异步。Host/网络、队列、额外服务副本和失败回重算均付费，短前缀、拥塞或收益不足时直接重算仍合理。<!-- source-family:SF-2026-ARXIV-2610-21500 -->

并行 ranks 读取分片缓存时，命中也必须形成共同可消费的连续前缀：各 chunk owner 报告自己的首个缺失位置，再取全局最短边界，不能把某 rank 没负责命中块误写成全局零命中。已参与且仍可 progress 的 ranks 先按同序交换身份、metadata 和失败结果，再按同序广播前缀；局部加载失败不能自行跳过 collective。该协议不解决 crashed rank 或永久停顿，也不由 fingerprint 认证全部模型/KV 身份。额外交换、timeout 与异步隔离换取一致恢复边界；状态、布局或前缀无法共同确认时，回退较短前缀或重算，不以高 hit rate 批准无挂起或服务 SLO。<!-- source-family:SF-2026-ARXIV-2610-21500 -->

若容量层换成 flash，增加容量还会引入有限的 write endurance：短活 activation 和 staging 留在 HBM，长期可复用 KV 才考虑下沉。Cache-aware 排序只改变先服务谁，不约束总 live KV；admission 可以按新请求即将锁住的 footprint 留出 headroom，其中包括已经命中的 prefix，不能把 cache hit 当作容量免费。Decode 仍会继续增长，完成的 session 也会释放锁，因此 admission buffer 是准入压力控制，不是每一时刻都保持不变的物理分区。

此时容量、placement 与 admission 要共同选择：较小 active batch 可能换来较少 cache churn、reload 与 flash 写入，但 HBF hit 不等于 HBM 带宽，吞吐改善也可能伴随更高 mean TPOT。[HBF 的受限 trace 模拟](https://arxiv.org/html/2609.39131v1)使用 B200 计算模型、16-bit 存储与 FP8 index timing proxy；复制 session 不产生独立新轨迹，寿命外推依赖均匀 wear、单位写放大和假定 P/E 次数，未包含完整 controller、静态 package power 或 latency SLO，轻负载能耗还可能变差。真实 endurance 不明、复用低或延迟优先时，HBM/host 仍是合理分支；先核写入流量、迁移与延迟，不用模拟寿命直接作设备或运行保证。<!-- source-family:SF-2026-ARXIV-2609-39131 -->

若进一步假设高带宽 flash 可被 GPU 直接访问，容量之外还要匹配介质的并行访问单位。Flash 的 page 首读延迟和每 plane 串行服务，使一次读取的完成时间受最大 plane load 而非总 bytes 单独决定；静态权重可按实际执行顺序跨 plane 排列，动态 KV 则须随 active requests 重新检查负载。[一种受限架构模拟](https://arxiv.org/html/2607.10186v1#S5)将多 plane 的页组成 hyper page，聚合写入、把过载 plane 的少量 KV 移到 HBM，再按页读取并按请求归约 Attention；SRAM 预取另用于隐藏首读等待，未完成预取仍回原 flash 地址，不等读取免费或数据已在 SRAM。较大 KV block 可摊平负载，却增加 HBM 未满块驻留与内部碎片；回写聚合、映射更新、额外 HBM/SRAM 和全请求调度都付费。该设计的 SLC 带宽、封装、读写时延与耐久是模型前提，不是已交付芯片：较严 decode SLO 或较少 GPU 时，权重读取本身即可耗尽预算，CLI 也有不如原 HBM 的配置。应分别验实际介质、持续写入/擦除与 metadata 正确性、所有迁移和 end-to-end deadline；平均吞吐、假定 P/E 的年数或归一化能效不能替这些验收。介质、局部页利用率或真实时限失配时，保 HBM/host、只读权重分层或更保守 offload，不由高容量与峰值带宽批准 HBM 等价、硬件寿命和生产服务保证。

<!-- source-family:SF-2026-ARXIV-2607-10186 -->

多bit flash的同一物理block还可能暴露快慢不同的logical pages，容量不能只按统一read latency规划。可先以session组均衡active count与context，把较均匀的数据分散到slow pages，让fast pages吸收剩余的不平衡；每request继续独占block以保写入利用率，后续写入再随active/dormant转换调整。Page选择必须服从多步program顺序，HBM仍缓冲细碎与短活状态，不能为了读并行把所有请求跨全部planes铺满。

[LaFlash的有限QLC-HBF模拟](https://arxiv.org/html/2611.22746v1#S5)支持这条物理映射分支，不使大容量天然回本；active concurrency与retained states仍竞争，长decode/低放大负载收益较小。QLC时延、同peakbandwidth、三天retention换endurance和CBA面积均为投影/模型条件，非实片寿命或生产SLO。Grouping/FTL、program约束、buffer/writeback及全部读写/refresh均付费；介质、复用或净预算不合时，保HBM/host、较简单SLC/原mapping与重算，不由模拟年数或对低带宽SSD的倍率批准普遍硬件优越。<!-- source-family:SF-2026-ARXIV-2611-22746 -->

另一种分层不把可变KV继续下沉，而先利用权重部署后只读的性质：将大而粗粒度读取的权重放入高容量flash层，把KV、activation和临时状态留在可写的低延迟内存。[一条受限异构内存设计](https://arxiv.org/html/2611.04144v1#S4)用独立接口减少两类读取的直接通道争用，并为KV释放容量；dense权重可按既定顺序预取，路由expert仍需动态提示。统一虚拟地址不保证物理驻留，allocator、驱动和framework必须共同表达tier、页粒度与迁移/预取规则。

这用更严格的放置、预取和封装责任换容量，不是flash天然等价于HBM：粗page利用不足、误预取、更大batch触及更多expert，以及读延迟都可能吃掉收益，初始编程与读扰动维护也不能因只读就忽略。现有架构模拟尚未实现全部设备管理，TDP归一化不等实测能耗，长prefill也有性能反退。介质/软件、功热或完整质量费用不合时，保原LPDDR/HBM驻留、成熟offload或多设备分片；不由容量足够与统一地址批准真实硬件可用、寿命或服务SLO。<!-- source-family:SF-2026-ARXIV-2611-04144 -->

SSD 准入还须认识模型状态的更新语义，而不只累计访问次数。Full-attention 的旧 prefix 可以在多轮继续复用，hybrid 模型的 linear state 却可能在下一轮后被新状态取代；一个对象已经在 DRAM 命中过，未必还值得为它支付一次 flash 写入。可把 attention 类型、跨层复用机会与写耐久价格共同用于 admission，在保留 DRAM 热数据的同时过滤低预期复用状态。这是以重算和额外 miss 风险换寿命的条件分支，不是无损丢弃；[受限 trace 研究](https://arxiv.org/html/2610.30791v1)中部分价格设置确实降低命中，寿命仍是带单位写放大等假设的估计。状态语义、负载或介质不匹配时，保守 write-back、较低写入价格与显式重算仍应保留，不从访问计数或模拟年数签发实际寿命保证。<!-- source-family:SF-2026-ARXIV-2610-30791 -->

SSD 中保留一份 DRAM 已覆盖的副本，也可能只增加写入而没有实际读收益。另一条分支跨多次 DRAM 驻留累计 eviction/reuse 历史，等出现“必须活过本次 DRAM 驻留”的证据才持久化；SSD 命中后只把部分状态从 GPU 晋升回 DRAM，避免一次全量复制挤走别的热数据。重新加载同时来自 DRAM 和 SSD 时，还须按两条有效路径的速率限制 DRAM burst，让慢 SSD 能持续前进，而不是把所有读一齐发出。[受限 agent-prefix replay](https://arxiv.org/html/2610.31169v1)支持这种联合控制，但双 SSD 配置中协调反而慢于串行，且测量只到首 token；额外历史、元数据、晋升流量与调速均计费，带宽估计或复用失配时应减小 promotion、重校准配额或回到串行加载，不把写量与 TTFT 的不同基线收益拼成同一保证。<!-- source-family:SF-2026-ARXIV-2610-31169 -->

Flash placement 还要区分最近读写与语义存活时间：lead-agent 等待 worker 时可能少读，但状态仍须保留；短 reasoning/reviewer 段则可在 harness 定义的 turn/return 边界闭合。Harness 提交 segment、spawn 信号与闭合边界，placement 按类别把短段留 HBM、长段放 HBF，再按 worker 预测寿命的相对排名分配预留 reviewer 后的空间。Engine 执行分配/已闭合 block 回收，不从预测自行取得语义删除权；stripped context 还须按真实输入重新形成状态。

[Lachesis v1](https://arxiv.org/html/2610.08378v1)只用两大型 MoE/Agent traces 作模拟。同读带宽、固定 P/E/write-amplification、tool/user-delay 模型下的设备年数不是实测寿命或 production SLO；更多 HBM 挤掉 flash stack 后，写量节省饱和而寿命预算下降，并非越多越好。接口、segment 表、预测与 tier allocator 增加耦合；边界不可靠或真实介质失配时，HBM/host、保守分层与显式重算仍成立，不提前释放 live 状态。<!-- source-family:SF-2026-ARXIV-2610-08378 -->

Host DRAM 的读取也不必一律先落到 GPU HBM：支持相应远端访问和 TMA 的设备，可让某个 operation 从 host 直接搬入 SMEM，绕过 HBM staging。此时应分别选择该 operation 的 offload 比率和最大 inflight 数；省掉中间副本不等于 host 链路无限快，并发太多仍会使远端请求拥塞。完整保留 HBM staging 的路径则在复用高、远端带宽不足或不支持直达时继续合理。<!-- source-family:SF-2026-ARXIV-2604-26074 -->

这个分支增加访问计划、SMEM 生命周期与 host-link 并发控制，受限 piecewise execution-bound 模型不证明一般 greedy 最优。作者 GH200/C2C 与 Blackwell/PCIe 的路径及离线32-token decode 测试不能混成线上尾延迟保证；shape、链路或重用条件失配时，应降低 inflight/offload、恢复 HBM staging，并按完整 operation 时间验收。

稀疏attention还会同时产生两类远端读：token选择之后才知道的KV demand，以及执行顺序可预测的K-index pages。可让resident KV tiles先计算，remote tiles直接进入双缓冲shared memory并随消费回填；K-index则以另一组可复用HBM staging跨层预取。扩容后不能只放大预取：两路与模型collectives共用fabric，必须让demand/collective优先、在DMA检查点暂停预取，并在消费前确认对应页ready。

[XM-Sparse技术更新](https://arxiv.org/html/2611.22280v1#S4)在此前已有的X-Mem/HiSparse集成上新增这组访问机制；GPU生成命令仍要CPU批publish，暂停也等待inflight segment结束，不能称无CPU或即时抢占。4decode+4memory-bank B300的更大容量重复映射、固定miss/轮转routing吞吐模拟不证明真实大容量内容与服务SLO；更高peak还含增batch收益。staging、索引、回填、调度与全路径质量都付费，传输预算估计或硬件路径不合时保resident index、较保守batch与原HBM staging，不由保存原字节或稀疏语义声明批准独立lossless验证。<!-- source-family:SF-2026-ARXIV-2611-22280 -->

Host侧的内存带宽还可能受设计时的引脚分工限制：一部分口服务DRAM，另一部分服务I/O，后者空闲不会自动提高前者的可用速率。可让同一CXL-capable口经仲裁分别连接原I/O设备与额外Type3 memory，按当前需求借用空闲I/O传输能力；[SURGE的受限架构分支](https://arxiv.org/html/2511.12349v1#S3)既讨论单host，也讨论多host共享的salvage memory。它新增的是物理带宽复用与页放置接口，不只是扩大地址容量；仍需额外DRAM、port/mux及协议支持，I/O优先又会让内存请求承担竞争，不能把标称空闲带宽全部登记成无条件资源。

使用这种路径须先有主/辅memory与链路的负载—时延profile，以及各任务的需求和现有承诺，再选页放置比例；first-touch按概率分页只在相应访问人口下接近期望流量，hotpage和读写方向可能使两者分离。原精确分流式的带宽归一口径未闭，不能照录为通用最优配方；低需求时额外未负载时延可能不值，错误split在有限模拟中也能大幅变慢。证据来自校准后的缩比CPU仿真，未验证GPU DMA、LLM质量或服务尾延迟；运行中监测/迁页恢复仍是后续机制，不由静态profile自发具备。全部memory/端口驻留、profiling、页分配/迁移和I/O排队都计费；需求、竞争或硬件资格失配时，保主memory/已有独立路径、重新放置与保守带宽预留，不用平均AMAT下降批准无损I/O、生产SLO或模型端到端提速。<!-- source-family:SF-2025-ARXIV-2511-12349 -->

物理带宽还可能由接口master放在哪里决定，而不是只看通道总数。多die FPGA中，若远die直接挂HBM master会降低整组端口时钟，可把master集中在靠近HBM的die，再用proxy转发远die地址与数据；计算lane因此借到其它die逻辑，同时付跨die wires和relay。每lane独享通道避免互抢，但更多lane也增加接口与拥塞，容量和算术资源足够仍可能无法布线。

[Chimera的有限U280设计](https://arxiv.org/html/2611.21677v1#S3)用历史place-and-route校准每die资源/SLL预算筛候选，再实际路由与板测；最高估计31lane失败、30lane成功说明预算不是充分时序保证。Buildtime模式集合与runtime切operator不同，expert预测miss仍要等正确内容就绪。Proxy/relay、布局搜索、慢tier搬运与完整质量均计费，card-rail能效不含全部host资源；拓扑、路由或净收益不合时，保更少lane/较近放置、原成熟设备与真实通路profile，不由标称HBM带宽或资源利用率批准任意board净速。<!-- source-family:SF-2026-ARXIV-2611-21677 -->

当长前缀的 KV 下沉到 NAND，普通块设备先通过 host 内存和文件/块 I/O 取回，即使介质本身变快，接口与 staging 仍可能占据 TTFT。内存语义的设备也不自动消除这段等待：serving engine 知道将消费哪些 KV chunk/层，设备却只看地址与缺页，双方若不交换计划，通用预取可能搬错数据。可选的协同接口让 engine 提交已验证身份的 chunk 与层访问计划，设备负责 NAND→本地 DRAM 的 staging 和完成进度，GPU 仅在对应数据 ready 后消费，并将下一层传输与当前层计算重叠。这样用 device DRAM、计划池和更紧的软硬件耦合换 TTFT；计划过期、布局转换、缺页或设备故障仍必须回退普通加载，不能把 memory-mapped 地址视为已就绪 KV。LM-CXD 的结果来自 CXL-SSD 仿真设备、vLLM/LMCache、L40S 和作者五组模型/前缀长度，并非现货 CXL-SSD、其他 NAND 或 production tail-SLO 的实测保证。<!-- source-family:SF-2026-ARXIV-2609-26828 -->

若 staging 远在共享存储端，还要给**正在准备和正在发送的字节**单独留预算，而不能拿 SSD 的可用容量判断能接多少并发读取。[CENT$ 的实现](https://arxiv.org/abs/2612.07902v1)在装填设备 DRAM 前预留空间，数据就绪后继续固定这些页，直到引用该区间的所有本地 RDMA 发送操作成功完成，才交回预留并允许逐出。释放的是临时 staging，不是 NAND 冷副本；本地发送完成也不是应用已消费的回执。预算满时让新的读取排队，避免逐出在途数据，代价是排队和更晚的首 token。这个方案依赖该原型的设备、fabric 和实际负载；不能由冷容量推生产带宽或尾延迟。<!-- source-family:SF-2026-ARXIV-2612-07902 -->

层访问计划还要表达“何时必须读到”，而不只表达“读哪些数据”。若lookup索引只依赖输入token，就可在同一个decode step开头提前发起多个层的读取，并让短窗口层先提交；较深层有较长计算窗口，早层却可能只容纳一次很短的往返。即使命中率相近，也应分别选择层的tier与cache预算，并优先服务短窗口读取。[受限lookup-table实验](https://arxiv.org/html/2611.13413v1#S4)还表明，早层stall会给晚层更多完成时间，不能把各层超过窗口的延迟独立相加；共享盘争用也会改写读取时间。窗口应通过目标负载下的延迟注入等方式测量，不能由一个未触及晚层瓶颈的拟合唯一反推所有参数。

这条分支依赖索引预知与稀疏读取，不适用于每步几乎读遍的dense或expert权重。缓存、目录、CPU/I/O线程、graph event、预取和迁移都要计费；取回原行与把未见行置零是exact和lossy两种合同，不能混用后者的速度与前者的质量。作者两模型的单节点端到端结果只支持相应硬件与会话人口，小并发仍暴露往返，释放host内存在KV预算宽裕时也没有额外吞吐收益。窗口、介质或净收益失配时，早层常驻DRAM/HBM、保守按需读取和原加载路径仍合理，不从step-time近似不变承诺生产SLO。

<!-- source-family:SF-2026-ARXIV-2611-13413 -->

容量层的取回单位还取决于稀疏选择发生在搬运之前还是之后：若先拉回整份prefix再在GPU选少量token，attention少读并没有同步省掉跨fabric流量。另一分支让已支持稀疏attention的模型先给出每层topK索引，只为hotbuffer未命中的KV向memory-semantic CXL层发细粒度读取；layer-first布局、地址注册与热缓存共同决定是否值得随机取回，而不是把CXL容量视为HBM带宽。[SAC的受限实现](https://arxiv.org/html/2606.19746v1#S3)在单机H20/DeepSeekV3.2上比较该路径与full-fetch，第二轮预置命中/跳prefill的高并发结果不能和首轮填充合并，也不证明优于所有动态RDMA实现；低并发HBM-only更快，以及CXL相对本地DRAM更大的mean–p99差距仍是直接反侧。Selector拥有保留集合，不拥有变更KV身份或释放live状态的权力；地址、layout、注册、metadata、hotbuffer/LRU和失败回退均计费，shared metadata不自证一致性或隔离。模型不支持相同稀疏语义、miss随机访问/尾延迟或质量回归不合格时，保HBM常驻、较大连续块取回或重算，按实际完整请求人口重新验收。<!-- source-family:SF-2026-ARXIV-2606-19746 -->

这里的 CPU 容量层以离散 GPU 与独立 host memory 为前提。在统一内存的移动 SoC 上，CPU 与 GPU 共享同一块物理 RAM，改变访问处理器不会凭空增加容量；压缩 KV 能减少实际占用，但压缩副本仍留在这块 RAM 中，压力继续上升时仍可能需要移到 flash。因而层级设计首先要核实物理容量边界，不能把逻辑上的 CPU/GPU 地址或访问路径重复记为两份空间。

即使 CPU 与 GPU 真的共享物理池，分配成功也不等页表已就绪。按需分配把一部分费用留给第一次读写，预先分配则把准备搬到较早阶段；在所测 [MI300A](https://arxiv.org/html/2508.12743v1#S5) 上，CPU 先触页可把部分 GPU 首次 major fault 改为 minor fault，但若 CPU 工作无法与其他计算重叠，直接由 GPU 触页反而可能缩短总时间。省掉 CPU/GPU 的重复 buffer 改善的是实际占用；若端到端由 I/O 主导，计算段省掉拷贝也未必改变总时长。比较时须固定 allocator、触页端与顺序、访问稠密度，独立量峰值、首次触页以及完整任务时间。预触页或改布局不能回收足够成本时，保留按需分配或原显式路径；不从同一物理池或缺页微基准推出服务尾延迟。<!-- source-family:SF-2025-ARXIV-2508-12743 -->

离散 CPU/GPU 的混合推理也不必把 host 只当容量层：CPU 执行一部分算子，可避免把对应权重反复搬到 GPU，但又引入算力差与 activation 跨设备切换。[受限 tensor-granularity 实现](https://arxiv.org/html/2607.10183v1#S4)先按目标硬件实测各 tensor 的两端时间、bytes 和切换成本选择常驻，再按当前负载与可隐藏的传输窗口，临时提升部分 CPU-resident tensors 到可复用 GPU buffer；常驻决定与每轮 promotion 因而是两份状态。Activation copy 与 weight DMA 即使使用不同执行引擎，仍争用 PCIe，MoE 权重也只能在 routing 确定后搬运；buffer 重新使用前必须等原消费者完成，不能从“两条 stream”直接推无等待或无 race。在线重排还付 graph/计划重建费，需在负载偏移足够且经过最小间隔时才重算，不能每 token 免费求最优。有限 consumer-device、batch-one 结果不授高并发 tail-SLO、全部模型支持或量化质量等价；profiling、pinned RAM、临时驻留、所有搬运/同步与独立生成回归均计费。温限、画像或净收益失配时，保原静态 placement、较少 promotion 与已验常驻/host 路径，不由较高 SM/PCIe 利用率批准完整请求的可靠加速。

<!-- source-family:SF-2026-ARXIV-2607-10183 -->

单次 host–GPU 拷贝也可以借同机其它 GPU 的接口，分块走直接 PCIe 或先通过同机高速互联中转，而不把原调用拆成若干对上游可见的请求。[MMA 的受限实现](https://arxiv.org/html/2512.16056v1#S3)在原执行队列保一个依赖位置，按实际空闲路径推进各块，只有全部相关传输真正完成才释放后继。设备中转需要暂存和传输依赖，优先使用直接路径也不保证任意 NUMA 或训练流量下仍有余量；队列等待和替身回调非免费。记录本地拓扑、源目标和缓冲区生命周期，分别验小拷贝的安排开销、大拷贝吞吐及真实请求的尾部，而不把带宽倍率挪作 TTFT 或模型恢复倍率。路由、缓冲、回调与竞争回归都计费；块太小、路径被占或无法保持真正完成语义时保原单路、已验返回顺序和正常重算，不由少量大块实测批准全负载线性扩展和无争用。<!-- source-family:SF-2025-ARXIV-2512-16056 -->

如果 KV 页全固定在一颗 CPU 的 DRAM，再多可借的 GPU 链路也可能被单 socket DRAM 或跨 socket fabric 卡住。[Sluice](https://arxiv.org/html/2612.36934v1#S4.SS3)在页固定时按各 socket 能服务的本地传输容量拆放字节，让每组先从本地 DRAM 进入就近 GPU，再利用 GPU 间高速互联送到实际消费页。写回和取回同时发生时，后台写回在块边界给前台取回让路，并限制累计等待；直到写回真正完成，源 GPU 页仍不能当可分配空间。由此分别核 DRAM、跨 socket、PCIe 和 GPU 间流量，再在真实请求上看首 token 与 decode 的两份代价；短传输、不可控的 NUMA 放置或被占用的中转路径仍适合直连。论文的单机拓扑与重放没有证明通用公平、生产 SLO 或所有方向都能按链路数扩展。<!-- source-family:SF-2026-ARXIV-2612-36934 -->

当其他应用可以随时要求回收内存，问题也从固定 offload 比例变成“释放任意一部分后，怎样尽早恢复下一次请求”。细粒度 weight/KV buffer 可以独立释放与恢复，保留较早执行的层，并让 CPU 按后续依赖准备数据；GPU 只消费已就绪的共享 buffer，分配、解压和读取才有机会与计算重叠。收益取决于真实恢复关键路径，代价包括同步、压缩质量、带宽竞争和 profile 随温度或负载漂移；共享地址并不保证无需等待，也不能防止极端压力下进程被终止。内存充足、恢复开销很小或隔离要求更强时，常驻或简单串行恢复仍更可靠。<!-- source-family:SF-2026-ARXIV-2609-01338 -->

### Peer GPU Spare Memory 是可撤销的中间 Cache Tier

单个模型独占固定 GPU、各卡 HBM 都接近饱和时，memory hierarchy 只需要在本卡 HBM 与 CPU/SSD 之间选择；多 GPU 节点同时承载异构请求后，有些 peer GPU 可能暂时拥有空闲 HBM，且 NVLink 路径比 host offload 更近。cache manager 可以把这些空闲页作为 opportunistic tier，按 model/expert/KV generation 注册 peer residency，并在计算 owner 需要容量或 topology/tenant policy 改变时撤销；canonical weight 或 KV 身份仍由原 owner 持有，peer 只保存可重建副本。

这条层级减少 host transfer，却会与 TP/PP collective、其他租户和 peer compute 争用互联，并新增 remote pointer、revocation、stale generation 与 tail-latency failure。拓扑不明、隔离要求高、peer 压力上升或副本无法及时回收时，应回退本地 HBM/CPU tier。`arXiv:2602.00328v1` 的 exact-v1 只在单机双 GPU NVLink 和作者所列模型/强制 offload 设置中验证 Harvest，不证明 NVSwitch、多租户、并行通信竞争或生产 SLO 下仍有同等收益。

仅把 peer 空闲 HBM 列为 cache tier，还不能保证借出时不损害出借方。若要跨租户弹性共享，资源合同必须同时约束借用者的远端访问成本和出借者的回收权：预先划分有直接链路的 memory slice，依据可预测的层访问提前搬回借入数据，并在出借方负载回升时于安全的请求边界撤销租借。控制器拥有借还、预取与抢占权；应用的 model/KV 身份和已提交状态不因迁移而改变。这个机制可利用分区碎片，但需要暴露部分访问模式、牺牲一部分可用带宽，并可能因两边突发、预取失准或回收引发尾延迟；硬隔离或工作集稳定时，静态分区仍更简单。EMA 的作者证据来自单机 4×A100-40GB/8×A100-80GB、LLaMA/OPT、ShareGPT/Alpaca、vLLM 原型，不能把“性能透明”外推成任意 topology、混合 TP/PP 或生产多租户的保证。<!-- source-family:SF-2026-ARXIV-2609-27040 -->

<!-- source-family:SF-2026-ARXIV-2602-00328 -->

最简单的 offload 在当前 layer 请求某页后才开始搬运，容易保持正确顺序，却会把 CPU selection、PCIe transfer
和 GPU attention 串在 token critical path 上。当相邻 layer 的访问具有可预测结构时，可以让 CPU 提前一层计算
下一层候选集，并把 selection/transfer 与当前 GPU layer 重叠：

```text
reactive offload fetch
→ layer-ahead CPU candidate computation
→ asynchronous transfer with generation-tagged completion
→ GPU consumes only ready state at the target layer
→ miss / lag falls back to ordinary attention or a larger resident set
```

这不是让 CPU 取得 attention truth；它只拥有 pre-computation/prefetch proposal，目标 layer 的 GPU execution 与
cache owner 仍决定最终可见状态。收益取决于 CPU 核数、host memory bandwidth、PCIe 和 layer compute 是否足以
隐藏准备时间；CPU 落后、候选错误或同步过多时，预计算会变成浪费并拉高 tail latency。KV 能驻 HBM、Context 较短
或 host 很弱时，普通 GPU attention/offload 仍更稳定。事件时证据只覆盖 exact-v1 §3.2–§3.4 的 layer-ahead
CPU attention estimation、异步预取与 pipeline integration，以及 §4.3 的作者模型、batch 与硬件配置；不能把重叠
比例外推为跨平台常数。<!-- source-family:SF-2026-ARXIV-2603-27138 -->

Peer GPU 上的机会性副本仍假设某张卡拥有主要 KV，而其他卡只是临时借用。长上下文 Prefill 使用 Context Parallel、且每个 rank 复制全部层 KV 时，容量压力来自更固定的跨 rank 冗余。另一条条件分支按层指定 KV 持有 rank：计算 rank 在该层 Attention 前取得持有者广播的 KV，只有传输完成、层与请求身份一致，才能消费它。这样把“在哪张卡存这一层”与“哪张卡执行这一层”分开，而不是把所有 rank 的完整 KV 当作并行的必要条件；Indexer 计算可以与下一次广播重叠，但 Indexer Cache 本身也须遵守 load-before-use。<!-- source-family:SF-2026-ZAI-SCALING-PAIN-LAYERSPLIT -->

这一分层用每层通信、同步与持有 rank 的故障/拥塞风险换单卡 KV 容量。智谱在 GLM-5.1、约 90% Prefix Cache 命中和 40k–120k 长度的 Coding Agent Prefill 中报告吞吐提高 10%–132%；其 Indexer 广播约为 KV 的八分之一是该设计与配置的量级，不能当任意 CP 模型的常数，更不能据吞吐推生产 TTFT 尾部保证。上下文较短、命中低、互联弱、rank 故障域难以隔离或广播无法被计算掩盖时，各 rank 保留完整 KV 或使用现有容量层级仍更容易验证。

### Capacity Planning 与 Placement/Prefetch 是两层问题

HBM/CPU/SSD tiering 先要按 session lifetime 与工作集判断各 tier 容量是否足够，再依据 recency、reuse frequency、link bandwidth 与 TTFT objective 决定块放在哪里、何时预取。只有存在可用带宽且预测命中时，prefetch 才是收益；capacity 不满足时，二阶 placement 优化不能掩盖根本缺口。<!-- source-family:SF-2026-ARXIV-2609-16215 -->

容量预算还取决于一次必须驻留的执行单位。整 block offload 只移走不活跃层，当前 block 仍可能超预算；可把已选 operator 的权重再切成可复用页，中间 state 另记 host journal，以 producer、copy 与 last-consumer 完成依赖决定页何时可覆盖。[PSI 的受限构造](https://arxiv.org/html/2611.08023v1#S2)中，managed arena 上界只计所保 live state、workspace 与页，不能替代整个 process、host 或完整生成 pipeline 峰值；换一种 attention backend 也可能改变 block 容量下界。实数分块恒等不等 BF16 结果逐 bit 一致，应把固定算术的 transport 对照、数值误差与完整任务质量分验。更细切片增加搬运、同步与状态保存成本，所测 FLASH 完整路径在同一 3 GiB 预算也成功且更快；容量足够、数值或净费用不合时，保留整 block/常驻与已验 backend，不由小 arena 批准同质量净加速。<!-- source-family:SF-2026-ARXIV-2611-08023 -->

更细 placement 增加 metadata、预测错误和迁移流量。capacity 主导、workload 不稳定或 link model 不可信时，简单 recency/静态 tier 更可靠；作者 synthetic、batch=1、single-GPU simulator 不证明生产排序。

当访问对象有明确的table/row身份、历史访问流可取得时，“已经读过的对象应否继续留存”与“尚未驻留的对象要不要提前取回”可以由两个不同预测器承担。前者为已观察对象给出高低留存优先级，后者在其余miss候选中提出未来一段时间可能访问的集合；离线最优缓存分析可生成训练标签，却不让线上控制器知道未来。预取传输有延迟，输出集合也未必与紧接着的同长度访问序列逐项对齐，因此训练和验收必须同时固定预测长度、有效命中窗口与cache容量；扩大窗口会提高被算作命中的机会，不等于关键路径等待已减少。数值index的距离或连续surrogate loss也不代替合法对象身份、实际命中及缓存污染检查。

[RecMG的受限DLRM对照](https://arxiv.org/html/2511.08568v1#S5)把两类小LSTM留在CPU，与GPU的下一批执行重叠；CPU未及时完成时，GPU继续原有cache路径而非等待预测。该分工用trace/oracle标签制备、重训、CPU核、优先级metadata和推测传输换取较少按需取回，不能把近未来coverage、emulator命中率或很大的局部倍率当生产SLO。证据限作者Meta访问trace、Xeon5318Y/A10040GB与有限buffer/batch；小cache、流量或表身份漂移、错误预取和CPU迟到都可能改变净收益，双向Chamfer并不证明全局最优或无重复，合法离散输出的实现细节也未完整核验。条件失配或预测费用不能被隐藏时，保留LRU等已验缓存、按需加载或全驻留；无论是否预测，GPU消费仍以正确对象已就绪为准。
<!-- source-family:SF-2025-ARXIV-2511-08568 -->

多进程超额申请显存时，allocator 的预留量也不等于下一次执行的真实 working set。若 scheduler 已知 task 的切换时间线，kernel 的访存模式又可由离线 profile 表达为 fixed、linear 或 strided launch-argument 模板，memory manager 可以按后续访问顺序决定保留与驱逐页，而非等 page fault 才发现新 task 缺页。把这份 working-set 信息随执行上下文移交，才可能区分整块预留、实际会触及的页，以及应提前搬入的页。

预取还要与执行依赖共同排程：双 copy engine 可以重叠迁出与迁入，compute 则只在自身依赖页 ready 后开始，不必等整个 context 完成换入。[MSched v1 §5–7](https://arxiv.org/html/2512.24637v1)的收益来自受控时间线、可预测访问与 oversubscription 条件下的 driver 管理；它不是未知未来负载上的全局 OPT。模板未覆盖的 pointer-chasing、误预测和驱动控制成本仍需由 demand paging 兜底。RTX5080 上 int8 Llama3-8B/llama.cpp 的多进程对照不能替代 serving 的 TTFT/TPOT 验收，更不能把相对 thrashing 的倍率解释成常驻显存路径加速；workload 不可预测、容量足够或控制成本超过迁移收益时，常驻分配或原 demand-paging 路径仍合理。<!-- source-family:SF-2026-ARXIV-2512-24637 -->

未知hot set还可以反转UVM默认路径：数据先mapped在host，允许GPU直接读，只有remote-access counter显示复用足够才迁到GPU；保留headroom并分批回收，避免每个新fault都触发临界eviction。counter仅看host而不看resident冷热，因此需以升温前需求衰减和误驱逐后的回迁保护推断，错误会增加往返，不能把hint当驻留真值。driver-adaptive管理原managed allocation却需module权限与版本重接；stock-CUDA的static分支需应用placement calls且固定split，两者不共用“零修改”承诺。[Ember v1](https://arxiv.org/html/2610.13408v1)的受限LLM token-generation对照仍低于3tok/s，非完整请求SLO；稳定高复用hot set可由static更快，单次读取可让host-mapped更合算。library/GPU-only buffer不受控、hint可override，容量足够或迁移不摊销时保常驻、原UVM或显式placement，不由相对thrashing倍率批准默认替换。<!-- source-family:SF-2026-ARXIV-2610-13408 -->

在启用未知hot-set迁移前，还可先诊断“压力集中在哪里”和“有没有足够长的搬运窗口”，而不只累计访问次数。将同一region的采样memory-operation latency求和后排序，可以区分少数区域承担大部分观测延迟与压力分散两种负载；但并行访存的latency之和不是程序stall time。再保留最长连续sample-free gap，而非把所有零散空闲相加：许多短gap即使总占比高，也未必容得下一次迁移。两项只产生需要验证的候选，gap随采样率变化，未记录访问绝不认证区域真的无人使用，也不授予撤回物理页或绕过原一致性协议的权利。

[ARM SPE的受限诊断](https://arxiv.org/html/2610.32711v1)用带地址、data-source与latency的L1D-load-miss样本构造这些观察；其验证runtime仍按LLC-miss样本数选top regions、每秒限量迁移，并非已经实现latency与gap联合决策。两NUMA节点注入traffic/限制可用容量只模拟了两档内存，不能当真实CXL或GPU HBM层级验证：受测Llama CPU推理未获迁移收益，Memcached尾延迟还明显变差。采样、buffer与迁移流量都计费，100GB验证负载的采集开销高于小工作集；热页precision高也伴随均匀STREAM极低recall，不是任意hot-set全检。历史gap会随phase漂移，只有目标设备实测迁移费用、质量与请求时延允许时才启用对应策略；采样不足、压力不集中或窗口不够时，保留原静态放置/驻留与demand路径。<!-- source-family:SF-2026-ARXIV-2610-32711 -->

### 层级的管理权不应默认属于 Framework

最初的 offload 实现往往由 model runtime 显式管理：它按 expert 或 layer 统计热度、固定 pinning，并决定何时从慢层加载。这在 workload 稳定、需要可预测尾延迟时最容易校验，但它也另建了一套与操作系统内存回收并行的 residency policy。

当 expert pool 超过 DRAM，而权重本来就以文件页形式存在时，可以让 kernel page cache 拥有 eviction / reclaim，runtime 只提供 model-aware admission 和预测建议。这把“专用 expert cache”重写为一个分层契约：

```text
kernel owns page residency and reclaim
runtime owns expert identity, admission and lookahead advice
scheduler owns capacity / latency SLO
```

收益是复用成熟的 recency 与回收机制，并在 domain shift 下避免静态热度表过期；代价是 page-cache hit/reclaim path 的额外开销，以及 cgroup、MGLRU、`mlock`、balloon 和 kernel revision 都会进入结果身份。因此 kernel-managed 不是一个通用更快结论；当回收路径不可控、SLO 极严或 expert working set 完全可常驻时，专用 arena 与静态 placement 仍然更稳定。

另一层容易被忽略的开销发生在“文件页已经可被 accelerator 读取”之后。普通 framework loader 仍会把它复制到自己的 allocation，产生额外的 ingestion copy。在 integrated 或 coherent-memory topology 上，producer 可以用 `MAP_SHARED` 映射 tensor，封装成 no-copy GPU buffer，再通过 DLPack 把同一存储导入 framework。但 zero-copy import 本身不够：activation residency 和 GPU ordering 也必须一起成立，否则只是把一次拷贝换成更慢的执行路径。

这个分支用 topology-specific implementation、页生命周期和 ordering 约束换取减少副本、缩短首次加载并让页继续可共享、可回收。跨 PCIe 或设备不能高效直读 file pages 时，resident copy 或 overlapped streaming 仍是正确路径。所以文件页 adoption 必须由 memory topology 决定，不能被封装成无条件的 loader 优化。

<!-- source-family:SF-2026-ARXIV-2608-12103 -->
<!-- source-family:SF-2026-ARXIV-2608-12114 -->

同页import却不适合冒充普通copy：H2D复制后CPU source与GPU destination应能独立变化，若两者继续共享物理页，一侧写会改另一侧。一个[受限UMA driver分支](https://arxiv.org/html/2611.04253v1)先保留framework的逻辑buffer/GVA、暂缓physical backing，到H2D时只对可由file重建的page-cache范围取得exclusive ownership并交给GPU；CPU VMA保留，后来fault在另页重建source，anonymous/私有CoW、多process映射或ownership不合则保普通copy。它消除的是合格范围的多余副本，不把权重不可变当成copy语义的替代。

首次GPU消费前，未覆盖slots仍须绑定已完成清零与可见性同步的private页；CPU提交、GPU清零和cleanup可流水，但不能把脏页直接暴露。来源/destination页内offset、THP/hugepage与weightfile布局会共同影响加载和后续decode；dirtywriteback、CPU重读、padding增量和driver维护都付费。该实现的NVIDIA路径还需loadingphase标记，非任意framework/API全透明；有限warm-runtime/cold-model均值不签尾延迟、全RAM口径或所有inference无回归。地址、copy独立性、清零或并发故障未验时，保普通allocation+copy/已验sharedimmutable路径和独立数值/隔离检查，不由UMA、少副本或单次更快批准任意内存重用。<!-- source-family:SF-2026-ARXIV-2611-04253 -->

移动 integrated GPU 的首次执行还可能需要另一种生命周期：权重从磁盘进入 unified memory 后，仍要转换成 GPU texture 布局，释放原布局却不一定能立即回收尚在使用的 texture。若 model graph、执行顺序与容量模型可由 profile 固定，规划器可联合安排 disk load、texture transform、compute 与释放；某些 fusion 虽减少算子开销，却移除了层间的预取插入点，因此要比较保留融合和拆开后恢复 load/compute 重叠，而非始终追求最大 fusion。FlashMem 的局部实现支持这种冷启动联排，但离线 150 秒搜索中的 feasible 解不全是 optimal，常驻权重和临时 texture 要共同计入峰值；报告的平均内存也不是峰值容量保证。warm-start 对照重复 3–12 次时可能反而更快，额外 I/O 与功耗、不可重叠的 transform 仍是代价。有限手机、batch=1 的模型初始化加执行，尤其 SD 的 UNet 切片，不代表完整生成 pipeline 或 serving TTFT/TPOT；静态图变化、profile 失配或工作集可常驻时，原 resident/no-copy 路线仍更简单。<!-- source-family:SF-2026-ARXIV-2602-15379 -->

## 模型持续大于显存时，预取对象可以从 Tensor 缩到 Row Delta

传统 offload 在每层搬运完整 tensor；动态稀疏模型只激活少量 neuron，且相邻 token 的 active set 常有重叠。若 GPU 保留当前 resident rows，预测器只需从 storage 预取下一 token 新增的差集，从 whole-tensor streaming 演进为 sparse-row delta movement。

预测器只拥有 prefetch hint，真实 activation 决定 correctness；miss 会重新暴露随机 I/O stall，低 locality 还会让细粒度读取比顺序搬运更差。dense model、短序列或 host bandwidth 充足时，传统 offload 仍更简单。收益必须绑定稀疏度、storage path、缓存命中与预测开销。

缓存还可以只改变淘汰对象，而不限制router下一步可选的expert。切换次数不是搬运量：在能容纳A、B的cache里，A、B交替访问不断切换却只需首次装载；A、A、B、B、C、C切换更少仍会持续miss。保留完整路由、只换replacement规则，才可把较少copy与模型质量改变分开。一个受限OLMoE对照在batch-one、teacher forcing和阻塞H2D条件下，以离线未来请求淘汰最晚再用者，展示了保路由仍可减少copy的空间；未来16token的oracle不等在线可得信号，过去计数与router分数只追回部分差距。改变路由的dwell策略又可能以NLL损失换速度，因而应分别验收真实copy bytes、端到端等待和质量，而不是将低switch rate当免费offload收益。异步overlap、batching或预测漂移改变后仍要重测；预测不足时保LRU/on-demand，不把oracle的估计吞吐当部署结果。[受限原始证据](https://arxiv.org/html/2611.15842v1#S3)<!-- source-family:SF-2026-ARXIV-2611-15842 -->

### Speculative Verification Window 可以成为 Expert Staging 的有界 Lookahead

Storage-backed MoE 通常只能等 router 决定后按需加载 expert；speculative decode 的 verification window 提供了短期候选路径，可以让 runtime 按 acceptance probability、routing likelihood 与 movement cost 提前 staging，并利用 co-load 重排 flash layout、批处理 ready experts。该窗口只提供搬运 proposal，最终 router 与 verifier authority 不变。<!-- source-family:SF-2026-ARXIV-2609-14643 -->

收益依赖 acceptance 和 locality，代价是错预测 I/O、布局重组与 metadata。四个 MoE、五个 benchmark 和两类 mobile platform 不构成通用速度保证；命中不足或搬运成本超界时，应回退 on-demand load 或更小 resident model。

### 模型大于内存时，Storage 成为显式权重层级

量化和 offload 通常仍假定压缩后存在一个可容纳模型的预算；当模型始终大于可驻留内存时，存储读取进入每 token 关键路径。利用相邻 token 的稀疏激活局部性，只预取新出现的权重行，可以把 OS demand paging 改为模型感知的 delta movement。收益依赖预测准确率、NVMe 延迟和 buffer 命中率；预测器成本、误取放大和缺页回退必须与权重精度一起计入执行计划。
<!-- source-family: arxiv:2608.22643v1; semantic-body-binding: storage-backed-delta-weight-prefetch -->

即使选出同一批权重，「读多少字节」也不等于「读得多快」。[LLM in a Flash 的受限对照](https://arxiv.org/html/2312.11514v1#S3.SS2)把同一 FFN 神经元在上、下投影中的两段权重相邻存放，凑成较大的连续读取；在作者使用 OPT 6.7B、16-bit 权重和 M1 Max 的 I/O 对照中，两种布局按表中精度报告的搬运量相近，I/O 耗时却不同。若再把经常共同激活的不同神经元绑成包，同一个热门邻居可能被多个包重复加载，反而扩大实际读取量。选哪些权重和怎样布局应分别消融，计入读取粒度、重复字节、DRAM 整理和预测错误；收益只够覆盖少数访问模式时，不必抛弃简单顺序布局或普通 offload。<!-- source-family:SF-2023-ARXIV-2312-11514 -->

### Expert 是另一种按需物化单位

前面的 row delta 利用同一算子内部的局部性；MoE 则先由 router 决定当前需要哪个函数。两者都可能预取，但能否省略读取，最终要回到真实选择，而不是预测器的信心。下面先保留原路由语义，再区分只改变放置与直接改变模型行为的分支。

权重 offload 也应从“整层搬运”进一步区分到 conditional-compute state。MoE 的 active expert 由 router
决定，静态把全部 experts 常驻 HBM 最简单且延迟稳定；固定 offload 一部分 experts 能扩容，却忽略请求
分布变化。Router-conditioned expert cache 可按实际激活维护 hot set，进一步用前序层或历史路由预测下一
步 expert 并异步 prefetch：

```text
full expert residency
→ static host offload
→ router-conditioned expert cache
→ predicted asynchronous prefetch
```

若cache状态还反过来修改router分数，异步预取就不再只是性能优化：同一token运行到路由时，哪些传输已发出或完成会改变受偏好的expert集合，使输出依赖链路和调度时序。可以另维护一份logical cache，由token历史、固定warmset、插入/淘汰与tie规则推进；router只读这份集合，物理cache再负责将选中权重准备好。这样分开“允许选谁”与“字节何时到达”，不是让逻辑命中直接跳过实际传输或同步。

[受限prefetch-steered路由](https://arxiv.org/html/2610.34721v1#S4)限制预取带来的新logical插入，选中但logical cache中尚未驻留的expert仍需demand装入，并在执行前等待所需slot最新copy事件，使copy排队只影响等待时间；但resident bonus已改变原TopK，即使集合上用原softmax权重，也不是原MoE无损。确定性还以固定数值计算为前提，不保证跨kernel/batch或设备逐bit相同；离线harness须重放同一logical演进，质量仍应回实际engine验。Warmset制备/装载、expert/KV驻留、预测/策略统计、取消与全部传输计算都计费，排prompt的decode速度不替全请求收益。质量、逻辑/物理对应或摊销预算失配时保原路由按需加载、固定复制顺序或全驻留，不由cache hit或可重放策略签发原分布保持与生产SLO。<!-- source-family:SF-2026-ARXIV-2610-34721 -->

当 CPU 也能直接执行未驻留 expert 时，HBM miss 不必一律转成 GPU 权重补给。运行时可以按当前已选 expert 的 token 负载，以及实测 CPU 计算、GPU 搬运与计算的成本，联合选择在哪一侧执行，以两侧完成时间的较大值为规划目标；搬运与计算能否重叠仍由真实执行路径决定。预测下层所有 activated experts 也不够，预取对象应是计划交给 GPU 的高工作量部分，否则可能替 CPU 搬入它本可直接计算的权重。这增加 CPU/GPU 并行、代价校准以及 gate、cache 更新开销，高 hit rate 不能代替端到端时延。工作负载漂移、预测成本超过可隐藏时间或全 expert 本可驻留时，静态 placement 仍合理；局部规划模型也不自动证明容量约束已在实现中正确执行。<!-- source-family:SF-2026-ARXIV-2602-03495 -->

若冷expert所在的容量层也能执行算子，另一种分工可在每条sequence完成prefill后，用已观察的路由频率/权重提出热expert集合，让热者留GPU、冷者在近存侧计算，只交换对应activation。[受限CXL-MoE分支](https://arxiv.org/html/2512.04476v1#S3)随后固定该sequence的decode放置与精度，不是每token重新迁移，也不由平均prefill/decode相似度保证当前请求的专家热度不变。原router仍决定真实执行者；请求并发时不同放置计划怎样共享权重、KV与设备预算，仍须运行时另验。<!-- source-family:SF-2025-ARXIV-2512-04476 -->

冷expert的低比特亦来自预先校准并保存的多份artifact，按importance次序搜索受限的精度前缀分配，不是在线量化或任意分配的全局最优；平均执行bit数不能替全部副本的驻留账。质量表与速度模拟还采用不同模型/人口，不拼同一无损运行点；性能依据是Ramulator参数化近存系统，不是实测现货CXL部署。全部离线GPTQ/误差表、各精度副本、prefill/放置、activation传输与独立质量回归均付费；热度、精度或链路费用失配时，保高精度/全GPU、普通host执行与原按需加载，不由模拟decode倍率批准完整请求净速、任意并发或服务SLO。

这里还要区分按真实 router 选择搬运或执行 expert，与用预测器直接省略神经元计算。对于已呈现 ReLU 激活稀疏性的模型，整层留在 CPU 或 GPU 的分工仍可细化：先按代表性输入的激活频率，把较热的神经元权重留在 GPU、较冷的留在 CPU，再由两侧执行各自子集并合并本层结果。这是容量受限时的条件化执行分支，不是把原 expert 路由改写为缓存命中；离线热度也不保证神经元在当前 token 激活。若在线预测器直接跳过它判为不活跃的神经元，误判已改变实际计算，而不再只是可能多搬或少搬的 prefetch hint。合并前的真实分支依赖仍须完成，不能由预测的空分支或较高命中率直接签发原模型等价。

[一项受限流量分析对照](https://www.mdpi.com/2227-7390/13/23/3754)在 OPT-30B 上展示了这份取舍：预测器开启后，两套任务的准确率分别下降3.0和3.9个百分点；将模型量化到能全驻 GPU 后，相对混合执行收益又缩小。因此应共同选择放置粒度、预测器复杂度和可接受质量，而不是用较快的后续 token 速率替代同质量完整请求收益。离线激活统计、预测器训练/执行、两侧驻留与合并同步均计费；原对照的作者扩展 baseline、长度/并发和完整 SLO 未闭，不移植为普遍性能倍数。激活不稀疏、分布漂移、误判或同步费用抵消收益时，保留原完整计算、全驻留或较保守的层级 offload，不把近似省计算当作无损缓存优化。

<!-- source-family:SF-2025-DOI-MATH13233754 -->

需要从手机闪存加载神经元权重时，还能把一个读请求分成先检查、再补齐。[PowerInfer-2](https://arxiv.org/html/2406.06282v1#S4.SS3)将 Gate、Up、Down 中同一神经元的权重共同布局。对于受测的 4-bit 分块，预测器先选择候选并读取含 Gate 的第一段，计算得 Gate 输出非零才发出第二段读取。未量化权重大读是另一配置，布局和介质决定哪种请求颗粒更划算。CPU 解码以已驻留的簇计算重叠外存请求，预测漏掉的活动仍会改变计算。比较需要分别计段读次数、缓存命中、预测错误和可用的重叠窗口，同时保留已验证的整段读取或内存驻留路径。 <!-- source-family:SF-2024-ARXIV-2406-06282 -->

若整专家的常驻份额仍太粗，还可以只缓存热 expert 的部分权重，把其余片段留在 host；预测下一层时，对已部分驻留者预取缺片，对全 miss 者加载整个 expert，真实 router 仍决定哪些 expert 必须执行。在算子切分与重组确实保持原计算的前提下，运行时可先计算已到片段，用这段窗口隐藏后续加载，并按层联合选择常驻预算和片段比例；这不是用预测替代路由，也不意味着任意 FFN 都能按前后两段直接流水。[MoEpic 的受限研究](https://arxiv.org/html/2509.08342v1)以经验命中/预测统计和邻域预算调整估算暴露加载，连续近似与局部停止不证明整数容量可行或全局最优；其定期且仅空闲时重配还增加统计、缓存重建与漂移滞后的代价。必须分别核算权重、buffer、KV 和实际传输/计算重叠，绑定模型精度、请求长度、batch 与端到端时延/质量；局部省显存不自动减少卡数或全部费用。切分等价性、预测或带宽条件不成立时，保留整 expert 按需加载、原静态 placement 或全驻留，不以较高 hit rate 批准无损与 SLO。

<!-- source-family:SF-2025-ARXIV-2509-08342 -->

部分权重也可以是同一量化产物的高、低位片，而不是合起来才执行原矩阵运算的两个片段。若允许按本次专家重要性改变精度，运行时可让高位单独使用，对需要高精度的专家再读取低位；两种位片分别驻留、命中和搬运。这里的低位缺失可能改变实际算术，不再只是迟到的预取。[SliceMoE的受限分支](https://arxiv.org/html/2512.12990v1#S4)优先保留高位、先淘汰低贡献的低位；Prefill 统计访问频率和门控分数，并在 Decode 之前重排高位的 LRU 次序。因而应分别记录按位片的驻留字节、请求需要而未驻留的精度、路由与两相交接状态；门控分数不是精度敏感性的真值，请求两片也不证明每类 miss 的兜底行为都已披露。切换只在位片和量化元数据相容时成立：同时粗化量化值和零点能避免只截权重值引入部分偏差，但不是任意原产物都可截断等价，原文未披露完整低位解码合同。有限模型和约500输入、超过100输出的 GSM8K 对照中，更严的 miss 预算会改变路由与精度选择；前十个 Decode step 也不受该 miss 约束，不能把后续局部读数外推为全程同质、更低能耗或实机 SLO。打包和量化元数据、Prefill 统计与交接、冷位片搬运和重组、KV 与激活以及完整质量回归都计费。相容性、路由或净质量失配时，保独立验过的精度产物和整专家按需加载，以全请求成本选择，不以高位命中率代替任务验收。<!-- source-family:SF-2025-ARXIV-2512-12990 -->

还可先改变通常执行的模型路径，而不只搬运原router选中的权重：由较少expert的little模型先生成，低confidence时再调用big路径，并借little路由提出后续预取。[受限小先大后分支](https://arxiv.org/html/2510.12357v1#S3)允许大多数步骤少加载，却不是用完整模型逐token验证的speculative拒绝采样，不能继承相同输出分布保证。Confidence是可错控制信号，小路径选错仍可能直接提交；阈值、裁剪/模型身份、缓存/prefetch和fallback时序须共同保存并验完整质量与延迟。受测消费卡/PCIe和有限长度下仍有质量下降，架构expert数口径不齐也不能补成通用配方。全部大小模型准备、little执行、失败重做、权重/KV驻留与传输都计费；质量、状态兼容或净时延不合时保原big按需加载、已验cache和全驻留，不由较少fallback或更高tokens/s批准无损、安全与服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-12357 -->

当 router 的预测价值不足、但各 MoE 层的执行顺序已知时，另一条分支不预测**哪些 expert 会被选中**，而是把 expert 权重从长期 HBM 驻留改为按层临时物化：保留稳定的逻辑 tensor 地址，让当前层的全部 expert 可供原 router 和 kernel 使用，同时预取下一层，并在计算完成后才回收上一层的物理页。这样不转移 router 的语义选择权，却把问题从“能否猜中路由”变成“host/GPU 压缩层能否在前一层计算期间搬完下一层”。两层滑动窗口、映射提交与 GPU stream 的读写顺序是正确性条件，不能只看平均 cache hit。

临时权重释放出的 HBM 还须与增长中的 KV 和 activation 共同规划；可根据 KV 压力降低额外常驻的 expert 数量，并按各存储后端的有效带宽分配加载量。但这不等于释放的字节立即扩大现有 serving engine 的 batch：若 KV 池在初始化时固定，动态扩容仍需要独立的 allocator/调度支持。整层全 expert 搬运也可能比路由选中 expert 的按需加载更贵；带宽不足、低并发或全权重本来可常驻时，原有静态/路由条件化方案继续成立。<!-- source-family:SF-2026-ARXIV-2604-02715 -->

这里与 GEMM tiling、FlashAttention 的共同点只是 IO-aware 的原理复用（`Principle Reuse`）：都把超过近端容量的状态
分块，并尝试用 pipeline 隐藏搬运。数学条件并不相同。GEMM 的 operand 与 reduction 顺序预先已知；online
softmax 还能用 running maximum 与 normalization sum 合并各 tile，避免 materialize 完整 attention matrix。
MoE router 则在看到当前 hidden state 后才选择一组不同的非线性函数 `Expert_e`，不存在一个小型 running
statistic 可以精确恢复任意尚未驻留的 expert weights。

因此 expert page miss 仍有不可消除的数据移动下界：`T_miss >= M_miss / B_slow`。Tiling、double buffering
和 prefetch 只能重叠这段时间；Prefill 或大 expert batch 可以用更多 token 摊薄一次加载，低并发 Decode 若为少量
token 搬入整个 expert，则往往无法用计算覆盖传输。模型级 expert/page 与 kernel 级 matrix tile 可以形成两级
执行，但前者管理 weight residency，后者才分解单个已选 operator，不能把相似类比写成同一种算法。

它与 KV tiering 只复用 locality 原则：expert identity 是 weight artifact，KV identity 是 request/prefix state，
正确性与失效条件不同。预测错误会产生 PCIe stall、cache thrash 与 tail latency；open PR/RFC 只能作为
Experimental evidence，不能当作稳定框架行为。模型较小、expert 分布均匀、带宽紧张或 SLO 严格时，
全驻留与静态 placement 仍更可预测。

### MoE Expert Staging 可以消费时序与跨层激活相关性

Expert 完全常驻 HBM 最稳健但容量昂贵；按 router 结果再加载不会误取，却可能让权重 I/O 落在 critical path。一个中间分支利用相邻 token 和相邻层的 expert activation correlation，在 router 最终决定前预取高概率 expert，同时不改变 router 本身的选择权。Memory manager 只管理 residency proposal，模型路由仍决定实际执行。

单步预测进一步演进为 sequence prediction、deadline-aware prefetch 与 future-aware replacement：预测器提出未来 expert path，cache owner 依据到期时间和 miss cost 决定 residency，并保持 graph-compatible placement。它能利用长程相关性，却新增 predictor drift、miss burst 和 topology 依赖；命中率必须与端到端 wait、额外 metadata 和不同 PCIe/fabric 条件联合报告，预测失准时回退 router-confirmed load。

<!-- source-family:SF-2026-ARXIV-2609-12978 -->

跨层 routing history 还可以作为 predictor input：若前一层 expert 之外，更早层的稀疏选择仍提供条件信息，cache owner 不应把 expert path 固定成一阶 Markov 假设。历史特征只拥有 residency hint，不拥有路由或执行权；probe 的增量可预测性也不等于端到端 prefetch 收益。history state、额外推理开销或 drift 抵消等待时间时，应缩短窗口或回退相邻层/实际 router 信号。<!-- source-family:SF-2026-ARXIV-2609-17940 -->

提前多远也可以成为运行期状态，而不只离线固定预测层数：先以待搬专家字节、有效带宽与可重叠层计算时间估计lookahead，再记录真正暴露的等待与提前装入却未有效利用的份额，按反馈调整预取距离，并与cache占用及淘汰共同决定下一轮计划。这样把预测器回答的“可能用谁”与控制器回答的“何时准备”分开；原router仍决定实际expert，resident优先只能重排已需任务，不能借调度悄悄改模型选择。

[自适应专家预取的受限研究](https://arxiv.org/html/2510.26730v1#S3)展示了这份闭环接口，但原文的步长含义、更新方向及边界未完全统一，不能照抄成稳定或最优controller；命中bit比例也不是完整expert-set recall或输出质量。更远预取可能扩大错误加载、挤出和重搬，已经提前到达也不必然代表浪费，反馈须回到真实等待、有效消费与容量身份。日志/预测器准备、CPU查询、counter与cache metadata、全部传输/重做及独立质量和端到端尾延迟回归均付费，受限等待时间下降不替全请求收益；带宽、漂移或净预算失配时，保固定较短lookahead、原router-confirmed按需加载或更高常驻，不由自调距离批准无损与服务SLO。<!-- source-family:SF-2025-ARXIV-2510-26730 -->

Prefetch 以额外带宽、staging capacity 和错误加载换取潜在 stall reduction；相关性随模型、层和 workload 漂移，错误预测还会挤出真正需要的 expert。带宽紧张、命中率不稳定或模型较小时，on-demand loading 或更高常驻比例仍更可预测。

还有一条不能归入 prefetch 的分支：当 expert weights 常驻 SSD、读取时延无法靠缓存完全隐藏时，模型可以训练一个
per-layer prerouter，在当前层提前预测下一层的 expert，并让这次预测**直接成为下一层路由**。这样下一层权重读取可在
当前层计算期间启动，decode path 不再等待原 router 后再触发 I/O；但系统也失去了“预测错了再 fallback load”的语义，
近似误差已经进入模型行为。因而质量恢复必须在训练侧完成：冻结低比特 base weights，让 Recovery LoRA 沿实际 student
routing path 学习补偿，并在 serving 时保持未合并，避免 merge 后重新量化抹掉补偿。

这条路线把控制权从 `router-confirmed residency proposal` 移到 `trained routing decision`，以训练成本、额外 LoRA state 和
质量偏差换取 SSD latency overlap。它只适合可以重新训练路由并接受近似行为的模型；要求原始 router 语义、无法承担恢复
训练、或分布漂移使预测质量失效时，仍应回退常驻、on-demand loading 或只做不改变路由的 prefetch。Edge0 的证据绑定其
披露的 Qwen/Ling 模型、Mac 硬件、OpenCompass 评价与高方差同 session A/B 性能协议，不证明任意 MoE、SSD 或生产 SLO。

<!-- source-family:SF-2026-ARXIV-2609-18063 -->

也可以不训练下一层 prerouter，而在原 router 已选中却未驻留的 expert 上显式接受近似：先用代表性路由轨迹构造共激活的替代候选，miss 时只在当前 GPU resident 且未重复使用的候选中选择，并限制每个 token 的替代数量。[一个受限 resident-buddy 对照](https://arxiv.org/html/2511.10054v1)展示了等待原权重与直接换函数之间的质量—传输取舍，不能把它叫缓存命中或无损 prefetch。共激活不证明功能等价，原门阈值的方向表述与伪码覆盖仍有不一致，不能照印式拼成完整保质量控制器；受测配置也出现质量绝对下降4个百分点而吞吐只小幅增加。候选profile、驻留/去重检查、剩余原expert搬运与独立质量回归全部计费，较少PCIe流量不保证完整请求SLO。替代预算、分布或质量不合时，保留等待并加载原expert、更高常驻或不改变路由的预取，不让可用resident项自行取得原expert的语义身份。

<!-- source-family:SF-2025-ARXIV-2511-10054 -->

### Expert Cache 的结论依赖 Replay Methodology

缓存策略比较只有在 fused event 保持原子、workload 未被模板污染、capacity regime 按层归一化时才可复现。错误的 replay 顺序或回收手段会改变 hit path，甚至反转 LRU 与其他策略排名；offline oracle 也不等于可实现上界。评测因此要冻结 event semantics、reclaim mechanism、warm state 和容量，而不是只报告命中率。

<!-- source-family: arxiv:2608.07911v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: expert-cache-replay-methodology-contract -->

## KV 容量层：从取回路径到跨主机共享

Expert cache 保存的是可重载的权重 artifact，KV cache 保存的是请求和 prefix 派生状态；两者共用设备，却不能共用身份判断。以下把前面的分层原则落到 KV：先明确哪份状态可重算或复用，再确定地址、数据就绪和共享故障边界。

### Long-context State 可以形成多级 Byte-addressable Tier

HBM 不足时，KV 与其他可预测状态不只在 GPU/host 间二选一，还可跨 host DRAM、CXL-hybrid memory 与 NVMe 形成 byte-addressable tier，并利用 model-weight 或 prefix access 的可预测性做 multi-tier DMA prefetch。另一条 I/O 分支把多 DRAM/SSD 汇成 bandwidth-weighted pool，以 user-space SPDK 避免单 host/filesystem 串行瓶颈。

扩容降低 HBM pressure 和 blocked I/O，却新增 prefetch miss、fabric contention、allocator metadata、failure recovery、SPDK 运维与硬件成本。访问不可预测、Context 短或状态可常驻 HBM 时，普通 paging 仍是更稳健的基线。

即使能从 host 读回完整 KV，也未必应该让每块冷历史都以同一形式搬运。权重也逐层从 host 搬入时，预取下一层权重与读取当前层历史会竞争 PCIe；此时 GPU 即使还有算力，也只能等数据。对其中一部分历史，可按[第45章](45-why-kv-cache-speeds-up.md#恢复代价取决于重建的起点)保留每层输入激活，搬到 GPU 后只补 K/V 投影，不从原 token 逐层重放。其余块仍以完整 KV 直接取回，重建后的 K/V 和双缓冲仍要占用运行时显存。

[HybridServe 的受限实现](https://arxiv.org/html/2501.01792v1#S4)把 host 两种块的份额与 GPU 缓冲联合考虑，再按传输量和重算量组 mini-batch，使激活到达后的重建尽量和下一次搬运重叠。KV 太多时 GPU 等链路，激活太多时链路反过来等重建，所以应测两条路径的关键时间，而不是一味减少 bytes。作者在单张 RTX 4090、PCIe 4.0 ×16、FP16 OPT 和吞吐型批处理上做了验证；这一分支不保证 GQA 下激活更小、也不保证线上尾延迟改善。权重和 KV 能常驻、链路仍有余量或重算会使时限失守时，完整 KV 驻留或按需搬回更直接。<!-- source-family:SF-2025-ARXIV-2501-01792 -->

上面解决的是以什么表示搬、由谁重建；若冷层还由多块 SSD 组成，接下来要问某次读取能否实际用到多盘带宽。稀疏 Attention 的候选 KV 经常共同访问时，一条 workload-aware 分支先按观察到的共访关系组织 clusters，让同簇 entries 跨 SSD 条带放置，并为重叠簇保留有限副本；DRAM 保留代表 entry、位置索引和热簇。取回时先合并已选簇、去除重复及已驻 DRAM 的 entries，再把单副本固定到所属盘、多副本交给当前待取回 entry 数较少的盘，最后并行读入 pinned host buffer 并传到 GPU。这样用离线布局、索引与副本容量换同时读多盘的机会，不是仅增加 SSD，也不让存储取回路径决定 Attention 的正确答案。<!-- source-family:SF-2026-ARXIV-2603-17803 -->

共访图、medoid 候选与下一层预取都可能失配；cluster 变大、重叠副本和小随机读还会放大 bytes、metadata、host 排序及写入成本。[Swarm exact-v1 §5–8](https://arxiv.org/html/2603.17803v1)支持这种布局—去重—副本取回接口，但其 pair-frequency 归一化、距离方向描述与 local-window 计数条件未闭合，本文不将其精确聚类阈值作为可复现配方，也不授最优或无损质量保证。作者 BF16/GQA、H20、两种 SSD 与指定数据的默认10%稀疏评价改变了候选选择方式，oracle 质量更高；吞吐及取回数字因此不是 full KV 等价、全费用或生产 SLO 证据。单盘、短前缀、访问分散、严格 exactness 或画像漂移时，原有连续条带、普通按需加载及更大的驻留集合仍是合理分支。<!-- source-family:SF-2026-ARXIV-2603-17803 -->

同一 NVMe-backed KV 资产还可以按 layer 的 K/V unit，在初始化时选择 page-cache 路径或直接 LBA 路径：前者复用操作系统缓存，后者显式管理 aligned extent 与 pinned DRAM staging。两条路径需要不相交的资产分配及明确的 extent 生命周期，lazy materialization 也必须保留 layer/K/V 身份；它不是请求运行中无条件热迁移，更不是 NVMe 直接进入 GPU。<!-- source-family:SF-2026-ARXIV-2604-26557 -->

直接路径减少通用缓存开销，却增加对齐、extent 回收、pinned 内存和调度成本。作者 DRAM 富余配置中全部采用 direct 路径反而最慢，说明缓存命中与 staging 必须按 workload 联合选择；内存足够或缓存稳定时保留 page-cache，分配/对齐不可验证时回退普通 I/O，不以单一路径的局部吞吐承诺 Serving SLO。

Sparse KV offload 还要把算法与 runtime 的接口分开：Index/Select/Attention 定义候选与读取语义，Offload/Retrieve 负责实际 page residency 和完成状态。按 head 维护活跃物理 page metadata，可避免把 worst-case 逻辑容量一律常驻 GPU；但 CPU tables 仍可 pinned 并由 GPU 直接读取，不能把“冷”误写成 GPU 完全不可访问。<!-- source-family:SF-2026-ARXIV-2604-26837 -->

这种分责节省部分驻留 metadata，却支付索引、selection、PCIe 读取和搬运成本，逻辑稀疏率不等净 TPOT 收益。作者线上较大 batch 的高 TPOT 反例与 dense 质量对照须保留；head 分布漂移、metadata 读取或 retrieve 成为瓶颈时，扩大 resident set、采用简单 offload 或回退 dense，不把静态容量收益当并发 SLO。

### 跨主机共享 KV 需要同时拥有寻址、顺序与故障语义

把远端KV从网络请求改为共享地址的load/store，能减少host bounce buffer和大量小请求，但不能消除可见性协议。非跨主机硬件一致的CXL池中，CPU cache、DMA与GPU访问是不同路径；写方须让payload真正到池中，读方须排除旧cache，再按约定发布可读状态。[Beluga的受限原型](https://arxiv.org/html/2511.20172v1#S5.SS1)分别采用绕cache写、读前flush及uncacheable/device路径，让一写多读共享KV；这不是任意并发写的透明一致内存。把碎片KV的gather/scatter合进GPU kernel可减少控制调用，却仍受root complex、adapter和memory-device带宽限制，映射与interleaving也须共同设计。

当实测池访问已接近本地取回，调度器才可能弱化cache locality、优先平衡compute；它仍须重验实际命中、争用与故障域，而非因地址对称就忽略拓扑。原型的双服务器H20、长输入、预置全命中第二轮收益，不等冷请求、任意RDMA实现或服务SLO；共享内存RPC也明确依赖上层可靠性，不能把较低时延视为RDMA语义等价。设备/地址注册、软件可见性、copy/index与全部pool费用均计入，硬件不可得、同步或净收益不合时，保留RDMA分层、locality-aware routing、本地缓存与重算分支。<!-- source-family:SF-2025-ARXIV-2511-20172 -->

CXL memory pool 从交换层级演进到光学 full-crossbar，可以减少中间交换和 eviction cliff，但“所有 host 都能看到大地址空间”还不等于可用的 KV tier。shared allocator、offset identity、registration、producer-consumer rendezvous、coherence/failure domain 与 revoke 必须一起定义，scheduler 才能安全地把 KV 放入池中。

硬件 emulation 加 serving simulation 只能证明参数化模型下的潜力，不能冒充真实 appliance、connector 与多主机推理已完成。光学器件和共享故障域也是新增成本。物理端到端验证缺失时，这类 tier 只能作为 Experimental 选择，并保留本地重算或既有 CXL/HBM 路径。

<!-- source-family:SF-2026-ARXIV-2607-27187 -->

## 从“可见的 CXL 容量”到可调度的跨节点共享 KV

把 CXL memory 接到主机只解决了物理可见性；Kubernetes 若不知道 region 的生命周期、参与节点和撤销条件，
调度器仍不能安全地把它当作共享 KV tier。可组合内存需要由资源控制面先分配 region，再在各参与 host 上物化为 DAX device，
通过 DRA/CDI 把同一物理 region 注入对应 Pods；serving connector 才能在共享介质内维护 slot directory 和 KV payload。

这条路径把 cache ownership 从单 worker 扩展为 `resource claim + shared region + slot key`。它能让请求跨节点调度后复用 prefix，
却新增 model/revision/layout discriminator、region revoke、eviction、copy 前后 key revalidation 和多租户容量记账。
公开可行性实验只有两节点、单 GPU、单 session、Qwen2.5-7B-Instruct 与 512 GiB appliance；作者明确没有验证 pooled-RDMA、
并发 tail latency 或 P/D handoff。因此本地 VRAM 命中仍是低延迟基线，身份不全或共享控制面失效时必须回到本地重算。

<!-- source-family:SF-2026-ARXIV-2609-10790 -->

## Physical Layout 与 Accessor View 可以分离

分层解决“放在哪”，还没有解决“消费者怎样读”。相同逻辑 tensor 可以有不同物理分区、转置视图与缓存属性；这些布局转换若没有随执行计划提交，地址可达也不意味着 kernel 能正确消费。下面从单份对象的访问视图，推进到 chiplet 本地性，最后再讨论需要新介质或近存算子的分支。

同一 tensor 在 prefill、decode 或 MoE routing 阶段可能由不同设备访问。重复维护多份布局会增加同步和容量，单一布局又可能不适合所有 accessor。一个折中是保存一份 physical object，通过 address translation 为 NPU、PIM 或不同 kernel 提供 logical view；translation 只改变访问视图，不拥有 tensor truth。

这类原型增加映射表和一致性成本，且可能被转换开销抵消。是否采用必须绑定实际设备、phase 与 workload，普通 GPU-only 路径仍可使用直接布局。

<!-- source-family: arxiv:2608.06989v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: physical-layout-logical-accessor-separation -->

低位数值格式还会改变物理对象和读取视图之间的接口：一条[受限硬件分支](https://arxiv.org/html/2509.09505v1#S3)在HBM把MX载荷块与对应scale分区存放，加载时按精度、块长和请求长度共同取回并重组，再让专门banked SRAM以地址映射提供正向或转置读取，供tile级attention消费，而不另存完整转置K。这个视图依赖bank布局、格式转换和指令支持，不是任意GPU tensor的免费转置；矩阵域与向量域的不同精度、cast及选择性旋转也须随artifact绑定，恢复浮点容器不等恢复量化前原值。完整图质量、所选非线性精度和真实性能必须在同一工作点另验，不能把一种精度的微小额外误差与另一种精度的模拟吞吐拼接；最大可装batch扩大后，吞吐较高仍可伴更差首token时延。scale、SRAM、重组/归约、编译搜索、搬运与独立质量/请求回归均付费；格式、容量或净效用失配时，保直接布局、FP16或已验静态量化及普通GPU/固定batch，不由可读view或模拟利用率签发无损与SLO保证。

<!-- source-family:SF-2025-ARXIV-2509-09505 -->

但 accessor view 还不足以决定访问的执行语义：在由 DRAM 请求触发计算的近存系统里，一次权重读取若命中 host cache，预期的计算命令就没有到达 memory controller；Prefill GEMM 又需要缓存复用。仅转换地址或布局不能同时满足这两个条件。容量允许时，分别保留 cacheable 的 host 布局与 non-cacheable 的 PIM 布局，是简单的合理基线；容量逼近单模型大小时，一个软件替代分支保留单份非缓存 PIM 权重，只将当前所需矩阵 swizzle/copy 到小 cacheable buffer，供原有 GEMM 使用。[必要机制](https://arxiv.org/html/2603.09216v1#S4)以双缓冲重叠下一矩阵搬运，或用单缓冲串行转换换取简单顺序；buffer 的布局、访问属性、复制完成和消费者交接须共同明确，这是由接口推得的责任，不能把地址可见直接当成可执行。<!-- source-family:SF-2026-ARXIV-2603-09216 -->

省去全模型副本仍支付 buffer、swizzle、copy threads 与同步，并依赖计算时间足以覆盖搬运。短输入、较高 FLOP/B、non-cacheable 访问较慢或线程争用，会让转换重新进入关键路径；单缓冲始终保留串行 copy，双缓冲也不保证完全隐藏。[有限评价](https://arxiv.org/html/2603.09216v1#S5)把手机 dummy 权重时间、cacheable 真权重功能检查与 PIM 仿真分开，因为设备连续非缓存区装不下完整模型；它不是完整 LPDDR-PIM 实机部署验收。所报容量节省只相对双权重基线，不认证任务质量、并发或 SLO。硬件属性、质量或净收益不成立时，保留双副本、直接 host 执行或原地址转换路径，不用较少常驻 bytes 签发统一加速保证；bank 分工仍可在其各自条件下共存。<!-- source-family:SF-2026-ARXIV-2603-09216 -->

访问布局之外，近存计算还可以改变同一内存器件内部的阶段分工。受限的 [CD-PIM 设计](https://arxiv.org/html/2601.12298v1)将四个 pseudo-banks 中两个用于 PIM 的 Decode GEMV、两个留给 processor 的 Prefill GEMM，以减少两类访问的相互阻塞；它减半的是 PIM 计算并行资源，不是必然减半可用模型容量。同一请求仍须先完成 Prefill 才能 Decode，阶段重叠只能利用已就绪的不同请求或算子，不能从器件模式推出请求依赖已经消失。K 按列支持 outer-product 访问、V 按行支持 inner-product 访问，因而布局与执行模式要一并选择，而不是只增加近存算力。

这种分工用较少 Decode PIM 并行资源换取 Prefill 共存空间，是否值得取决于 batch、输入/输出长度与阶段占比；偏 Decode 的工作负载仍可能更适合全部 pseudo-banks 执行 PIM。证据来自 modified Ramulator2 与逻辑综合，不是已制造器件或生产调度验收；INT8 工作点也未提供相应质量对照，排队、同步及完整 SLO 未披露。模式选择须继续接受实际质量、带宽和端到端测量，收益或硬件条件不成立时保留普通 GPU 执行与直接布局，不由模拟加速签发部署保证。<!-- source-family:SF-2026-ARXIV-2601-12298 -->

器件内部还可以沿容量与计算分域，而不只按 Prefill/Decode 分 bank：高密度层保存更多冷状态，带 PIM 逻辑的层牺牲部分容量换就地计算，base-die controller 按可计算资格与复用共同迁页。热度高不代表任何数据布局都能在 PIM 执行；K 按 token、V 按维度分 bank 可减少各自 reduction，却仍支付广播、垂直链路及跨设备通信。[TokenStack 的模拟分支](https://arxiv.org/html/2605.05639v1)还在冷 KV 下沉时压缩，晋升时反量化并转置；恢复 FP16 容器不等恢复量化前原值。它没有实芯端到端验收，原阈值与驱逐公式又有口径矛盾，故不移植为通用策略；排队膝点的大倍率也不是算子或生产 P99 加速。应共同验收容量损失、搬运、controller、质量与真实负载，硬件不可得、复用不足或净收益不成立时，保留普通 HBM、host offload 与已有 bank 分工。 <!-- source-family:SF-2026-ARXIV-2605-05639 -->

启动路径还需要区分“字节已读取”与“权重已可执行”。Load-ready state 应原子绑定 artifact layout、连续可导出的 tensor address space、remote mapping lifetime、communicator readiness 与 clone completion；任一分量未提交，都不能让 scheduler 把 replica 标为 ready。预先布局和远端映射可减少碎片、串行 clone 与重复加载，却增加 fabric 依赖、地址生命周期和恢复复杂度；不支持相应互连或映射语义时，普通 loader/NCCL 初始化仍是可靠 fallback。

<!-- source-family: arxiv:2608.08482v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: load-ready-weight-state-atomic-commit -->

近存计算还可按状态类型分层：将FFN权重留在NAND附近执行，将attention与动态KV保留在LPDDR。介质错误不能只靠“数据已读”就允许输出提交；raw-read快检将错误segment暂时跳过后，scoreboard应等待慢纠正并补齐对应MAC结果，再使计算结果ready。NAND page与PE的数据宽度配合、权重放置、错误恢复authority和remaining attention/KV瓶颈要共同预算，不与前述KV压缩混为一条机制。

这以器件、错误检测/纠正和scoreboard状态换取更少搬运，KV增长、纠错拥塞与故障可能重新进入尾延迟。受限NVLLM来自模拟器和综合而非实机，INT8/RBER工作点不能外推任意模型，out-of-core GPU对照也不等同容量HBM GPU，movement energy不是总能耗。介质、错误率或质量不匹配时，保留DRAM/数字执行、完整ECC与保守offload。 [原文必要机制与限制](https://arxiv.org/html/2604.25699v1)。
<!-- source-family:SF-2026-ARXIV-2604-25699 -->

### Physical Region Map 应在写入时固定

如果 CPU/GPU 共享同一 KV backing，写入时固定 physical region map，可以让 logical KV identity 与访问位置分离；但 four-region format、allocator revision 与 accessor view 必须同一次提交，调度器只能选择已验证的访问路径，不能临时猜测 layout。kernel/framework 不兼容时应回退迁移式 tiering。<!-- source-family:SF-2026-ARXIV-2609-14507 -->

固定 map 的意义是让不同 accessor 对同一对象使用同一版地址解释，而不是禁止以后搬迁。若物理 backing 要改变，应先准备新位置及对应视图，等待旧读者退出后再提交新 map；否则 CPU 可能仍按旧 region 找数据，GPU 却已按新布局消费。共享物理容量因此必须同时提交布局身份和可见性，不能只共享一个指针。

Storage-backed MoE 还需要分别测 internal flash/storage bandwidth 与 host-link bandwidth 两个 knee，再决定 flash、DRAM、HBM 的 staging。只证明容量可放下 experts 不等于 provisioning 可服务 token SLO；任一 bandwidth knee 不满足时，应回退 host offload 或更小的 resident model；若选择减少 active experts，则已改变路由执行，须把它作为新的模型配置重新验收质量，不能当作原模型的无损回退。<!-- source-family:SF-2026-ARXIV-2609-15636 -->

### Chiplet Locality 需要 Layout 与 Placement 共同拥有

在 chiplet GPU 上，global address space 连续不代表访问落在本地 HBM。GEMM tile 若跨 chiplet interleave，CTA affinity 也无法阻止 remote traffic；因此 compiler/runtime 需要让 chiplet-local tile 在地址上连续，并让 page-granularity placement 与 CTA mapping 使用同一 locality contract。

即使page placement固定，CTA遍历顺序也可能通过每片私有L2的复用改变跨片流量；只对齐tile与HBM归属，仍不足决定最佳locality。可固定GEMM shape、operand layout、tile与placement，分别比较row/column traversal和二维swizzle，把L2命中、local/remote bytes与最终执行时间分开读出。

[有限functional对照](https://arxiv.org/html/2606.11716v1)显示该旋钮依GEMM而变，部分shape无收益，坏布局还可更差；波内lockstep与cache假设下的流量模型不是实机时延、能耗或全服务加速证明。布局制备、遍历搜索、模拟与真实kernel回归均计费；工作负载、cache或测时不支持时，保留普通统一布局与已验遍历，不用更低remote-byte代理替发布验收。
<!-- source-family:SF-2026-ARXIV-2606-11716 -->

布局变换减少 remote HBM traffic，却要求额外重排、静态 shape 信息与硬件 interleave knowledge；非 GEMM、动态 shape 或不同 interleave policy 下不保证收益。普通统一布局在可移植性和小工作负载上仍更简单。

## 硬件升级不是最终答案

### 从单设备 HBM 到异构近数据与池化状态

当瓶颈来自稀疏 attention 的 KV/index 访问或大量 LoRA adapter，而不是主模型 dense GEMM，把所有状态继续塞进 GPU HBM 会让容量和带宽一起竞争。异构分支可以把可分离的检索/索引工作下沉到 processing-near-memory，或把低复用 adapter 放入 CXL pooled memory 并在 near-data side 完成部分计算：

```text
GPU-owned dense state
→ classify latency-critical vs capacity-dominant state
→ place sparse/index/adapter state near pooled memory
→ microbatch, rebalance and overlap transfer
→ account end-to-end latency, energy and failure
```

它用新设备、NUMA/互联、模拟器校准和一致性协议换取 HBM 容量；收益只在目标访问稀疏、传输可隐藏且池端算子足够稳定时成立。普通 GPU、host offload 或 replication 在规模较小、链路拥塞、故障恢复要求高或硬件生态不成熟时仍更可靠。平台必须把 pooled-state owner、版本、location 与可见性写入同一 artifact/runtime contract。

设备远置后，同一互联的两个数据方向可能不对称。GPU 发起的 non-posted 读必须等待数据从 host 返回；在读请求需要占用一个 tag、请求大小受上限约束时，理想读带宽也不超过「可并发 tag 数 × 每个读请求的最大字节数 ÷ 往返时间」，还要受物理链路约束。反向 posted 写不是同一等待模型。[DxPU 的单跳 V100 原型](https://arxiv.org/html/2310.04648v1#S4.SS2)中，host→GPU 的带宽从本地 11.2 降到 2.7 GB/s，反向从 12.5 降到 11.6 GB/s。应分别按发起方、读写类型、实际并发及拓扑验收，再判断远置容量是否值得；双向平均、标称线速和单跳原型不能代多卡尾延迟测量，关键读在费用不合时留在本地。<!-- source-family:SF-2023-ARXIV-2310-04648 -->

近存阵列内部也未必是等延迟空间：当单体三维DRAM的垂直互连RC使不同层读写时间不同，应按数据的实际消费者区分tier，而不只比较总容量或平均带宽。一个[以器件与系统模型评估的受限设计](https://arxiv.org/html/2510.05245v1#S3)用历史topic–expert访问先验把常用expert放快层，KV与必须经外部互连读取的状态另选层位，并在换batch时通过bank内交换调整布局；模型router仍决定实际expert，topic预测只影响访问成本。它增加topic分类、同类请求等待、profile维护、换位和供电/热设计费用，误分或漂移会让快层装错工作集；较高decode吞吐也可能被prefill或排队抵消。器件/电路与系统模拟不能替真实芯片、端到端TTFT和完整SLO验收，内部带宽也不等GPU可见带宽。若介质/路径不支持这种tier、流量先验不可靠或换位净收益不合，保留均匀布局、普通HBM与按实际访问的缓存，不让更大三维容量自行证明可部署性。
<!-- source-family:SF-2025-ARXIV-2510-05245 -->

当稀疏 attention 已减少 full KV 读取，逐步扫描所有 block signatures 仍可能形成带宽成本；GPU 扫描在签名规模小、变更频繁或无需专用设备时依然合理。一条尚未实机验证的分支把完成块的压缩 signature 编程到近数据的并行权重阵列，只广播每步变化的 query sketch，由阵列近似评分并返回 top-k block indices，GPU 再对所选 KV 与局部窗口做精确 attention。这个 rank-only 接口改变的是选择状态的驻留和执行位置，不是 KV 容量、选择算法或 attention 语义；signature 更新、低精度评分和 host 交接都仍须付费。光子 broadcast-and-weight 是其一种器件级提案，不排除电子并行阵列；块选择误差仍须在实际任务上重验，而非由距离近似自动推出排序不变。<!-- source-family:SF-2026-ARXIV-2603-21576 -->

一次光学传播的近常数延迟不代表固定资源下整个 decode 都是常数成本：N 个候选、d 维 signature 仍需要随 N×d 增长的器件与输出路径，固定 bank 装不下时还须分页、重编程或复制，多层、多 head 与 batch 会继续竞争这些资源。结算应包含 ADC/top-k、host 接口、selected-KV fetch、阵列维护及按真实 query rate 摊销的固定冷却功耗。PRISM 的必要原证是器件仿真与两种 Qwen 模型的受限软件质量评价，没有已制造芯片或端到端服务测量；128K 下稀疏选择还有额外质量下降，局部 needle recall 不授普遍等价。小规模、低 query rate、频繁状态更新或硬件不可得时，普通 HBM/GPU 扫描、host offload 与已验证近存路径仍是回退，不以动态光学能耗或 raw transit time 单独决定系统选型。[机制与限制](https://arxiv.org/html/2603.21576v1)见 III、VI.4 与 VII。

近存侧不只返回候选页索引时，还可以把选定KV上的attention一起下推，让GPU保留dense projection/FFN。这样每个decode步主要交换当前Q/K/V及attention结果，而不是把整批候选历史页反复拉回；固定batch与hidden维度下，这部分消息可不随历史长度增长，但fullKV驻留、近存扫描和prefill写入仍然增长。分布方式也需随消费者改变：GPU按head做tensor parallel，不代表近存选择器也应按head切分；若同一请求的页分数需要跨head合并，可先重分布为每个近存设备独立处理完整请求，减少host-mediated reduction与重复排序。这用请求重分布和近存算子换取较少历史KV搬运，不是CXL自动提供无通信的全局attention。

把近存 attention 放到 NAND 时，两轮读取的索引方向并不相同。[InstInfer 的有限实现](https://arxiv.org/html/2409.04992v1#S4.SS3)为 K 保留两份布局。近似评分先按 query 选出的特征维读 K，再按所选 token 加载对齐 flash page 的完整 K/V 向量。介质按整页读取，控制器过滤页内未选元素，随后用完整向量复算入选位置的分数。结果仍受稀疏选择约束。两份 K 增加容量和写流量，追加 KV 先留在设备 DRAM，凑满再写以摊薄写放大。作者用 FPGA OpenSSD 验证原型，以实机测量校准扩展 NVMeVirt 配置。A6000 上 OPT-13B FP16、输入与输出各 1024 token 的离线对照中，小 batch 的 host DRAM 路线仍有优势。页利用率、准确率、缓冲或写入预算失配时，保留 GPU attention 和较简单的 HBM/host 分层。<!-- source-family:SF-2024-ARXIV-2409-04992 -->

GPU在近存attention期间空闲时，可以保留一份较小的驻留子集，独立计算其partial attention，再与近存侧的其余选定集合按共同softmax尺度和分母合并。[受限CXL-PNM分支](https://arxiv.org/html/2511.00321v1#S3)优先保留仍属当前预算的GPU页，只为释放出的槽位补新页，因而驻留稳定性、完整选择预算与GPU容量是三种条件；两侧集合须明确防漏、防重，并在搬入完成后发布可读状态，不能把各自归一化结果直接相加。该方案的性能来自综合模型参数化的周期仿真，扩大batch和近存设备也同时改变预算；更高吞吐仍可比PNM-only消耗更多能量。全部摘要/排序、重分布、驻留/recall、partial归一与独立质量和完整请求回归均计费；稀疏语义、同步、带宽或净质量不合时，保GPU attention、普通offload或较大完整驻留，不由完整冷副本、少recall或单步仿真收益批准dense等价和服务SLO。
<!-- source-family:SF-2025-ARXIV-2511-00321 -->

近存计算阵列中的动态 KV 还多一项空间约束：历史 full blocks 决定 attention 的计算与存储负载，仍在追加的 last block 则决定每步新 K/V 从 reduction endpoint 写到哪里。只平均分配容量可能平衡读取，却放大写入的 mesh traffic。一条条件性分支先按 token load 平衡各 PE；负载相同时，把 full blocks 放得远离中央 reduction/gather endpoints，为 last blocks 保留中心位置，再用未满块数与传输路径负载打破 last-block 的平局。CPU block manager 维护 request/free block identity，固定 PE-local backing 只提供物理地址；prompt KV transfer 完成后请求才进入 decode batch。这里改变的是 placement 与写入路径的共同选择，不改变 KV 的模型语义。<!-- source-family:arxiv:2603.04797v1 -->

这增加 CPU allocator、block metadata、mesh collectives 与硬件布局耦合；token count 也只是特定 tiled attention 的负载代理。块过大增加 fragmentation，过小放大管理与通信，不能仅按峰值带宽选型。Helios 的必要证据来自 FP16、八设备配置、Mooncake arrival/length workload 下的模拟器与综合，GPU baseline 则由实机 profile 支持；均匀 MoE routing 刻意排除了真实 expert imbalance，end-to-end 收益还受到 GPU prefill 限制。它不证明已有可部署芯片、通用 SLO 或任意 topology 的优选 placement；不支持该硬件、布局或 workload 假设时，保留普通 HBM paging、GPU execution 与更简单的 load-balanced allocation。[机制与受限评价](https://arxiv.org/html/2603.04797v1)见 §IV-A/IV-B、§V-A 与 §VI。

将 attention 下推到存储，还需覆盖 precomputed-document KV 的选择性重算，而不只加速 decode。Host 保留 projection/FFN，将需重算的位置与新 query 合成 query rows；存储侧同一遍 NAND page 读取中合并原始 KV 和 out-of-place 重算 KV，以绝对位置的 jagged causal mask 执行 attention，再在 SRAM 合并各channel的未归一 softmax统计/partial output。原始文档cache仍不可变，单独保存 query-specific更新，才可被其他query复用；每channel计算若仍把所有partial outputs送controller DRAM，瓶颈会从PCIe移到内部reduction。<!-- source-family:SF-2026-ARXIV-2610-22579 -->

[MemLLM 的方法与受限评价](https://arxiv.org/html/2610.22579v1)支持少搬完整KV和单pass融合，不支持总PCIe为context-independent常数：首层cache读取、固定比例 $\rho$ 的重算query/KV与输出仍随context增长，不能把单decode输出的大小套给完整RAG。这是由其host/storage分工得到的边界，不否定局部搬运节省。FPGA仅提供计算cycle/power，端到端由Jetson Orin profile与SimpleSSD模型组合，8GB可用内存是16GB机器上的预算假设；少量TriviaQA近似也非泛任务质量保证。自定义命令、DMA映射/驱动、buffer、重算/写入与同步全付费；表列Linux5.15与宣称5.19 passthrough要求还未闭合，不授零修改部署就绪。长答案、KV已常驻或专用硬件/质量不支持时，保留GPU attention、普通offload或全prefill，不由DRAM-less attention推导无FTL DRAM或零I/O。<!-- source-family:SF-2026-ARXIV-2610-22579 -->

#### 端侧 NPU 只有全链迁移才构成新的 Memory/Energy 分支

把单个 embedding 或 generation operator 放到 NPU，不能证明端侧 RAG 的系统收益，因为 reranking、跨设备搬运、模型加载和 host orchestration 仍可能占据主要内存、延迟与能耗。更完整的 contract 要把 embedding、reranking 与 generation 作为同一条 NPU-resident path 测量，并把加载顺序、static-graph 约束、context bound 与整机 energy/latency 一起纳入 owner。是否使用 NPU 因而是全链驻留与生命周期决策，不是算子级布尔值。

GPU、CPU 和 hybrid execution 仍与之共存；dynamic shape、超长上下文、模型不受支持或内存峰值超限时，hybrid path 可能更稳健。现有证据仅来自 Snapdragon X Elite 单机和 120-query corpus，不能外推其他 NPU 或线上多租户容量；迁移不完整时，新增 device transfer 还可能抵消节能收益。

#### Persistent Near-memory：容量层不再只是 Offload 终点

传统 host/NVMe offload 把容量层视为等待搬回 HBM 的冷存储，这在硬件通用、写入频繁或低并发时很合理；但当
模型权重和长生命周期 KV 的容量开始限制可接纳 batch，单纯扩大 offload 容量并不能消除传输边界。一个更激进、
仍处于实验阶段的分支，是让高带宽 persistent medium 靠近 accelerator，并用局部 SRAM、plane-level layout 与
prefetch 把它变成执行数据源，而不只是离线仓库：

```text
HBM-only residency
→ conventional host / storage offload
→ persistent near-memory pages + local execution cache
→ layout-aware parallel reads and prefetch
→ SLO-bounded capacity expansion
```

这里必须分开两种 owner：persistent tier 拥有 versioned weight/KV page 与 logical-to-physical mapping，HBM/SRAM
只是 execution cache。Mapping 或 placement 更新在 commit 前必须保留可读的旧地址；kernel 只消费当前 mapping，
不能反向拥有持久化语义。平台还要把 page layout、prefetch revision、endurance、write amplification、fault recovery、
request isolation 与 fallback bandwidth 写进同一合同。

收益是更大的可执行容量，代价则是新封装/控制器、异构恢复与技术假设。模拟器可以证明设计在假设参数下有可能，
不能证明尚未制造硬件的 yield、耐久性、可靠性或 production tail。Hot mutable state、严格 latency、写密集 workload
或缺少专用硬件时，HBM 与传统 offload 仍是更稳健的分支。

容量层的管理还应区分只读weights、running KV与retained prefixes：循环扫描的 step working set 超过 HBM 时，通用 LRU/FIFO 可能每步反复refill，优先把持续追加的running KV留在HBM、只在必须驱逐时写入Flash可以同时减少搬运和磨损。但若hot-expert集合留有真实容量余量，跨层缓存又可能优于按地址顺序固定放置，不能把“KV first”写成无条件规则。FTL index较小也不自动更快：将整个block的页锁在一个plane会串行读取，extent mapping若保留跨plane条带可用较少索引保住并行。<!-- source-family:SF-2026-ARXIV-2610-23503 -->

[HBFSim 的受限匹配实验](https://arxiv.org/html/2610.23503v1)把调度、operator时长与memory事件闭环，而不把容量层等同理想带宽；同时间线中FTL表/GC副本也占HBM。测试里后台提前drain比驱逐时写回多写1.2–1.6倍，平均请求时间却在1.5%内，说明未被耗时揭示的写寿命代价。该结果来自一个假设的H200 compute+HBM4/HBF package，短prefill/七步decode窗口不含GC干扰；HBM4/HBF未被实机校准，超过batch16的compute成本外推。寿命又依赖借用负载、P/E与理想wear leveling，不能承诺真实月数。profile、FTL/GC、index、write buffer与全部迁移均付费；真实路由、写负载、质量或介质参数失配时保留HBM/传统offload和更保守映射，不由校准平均误差批准未制造硬件的tail或耐久性。<!-- source-family:SF-2026-ARXIV-2610-23503 -->

当 sparse KV 的选择集合每步随 Query 改变时，容量层还要共同决定“选什么”和“到哪里读”。Flash 的一页必须整体 sense，同一 plane 的读取会串行，运行时重排旧页又消耗 program/erase；因此只减少 token 数，不保证读取更快。一条条件性分支是在 HBM 驻留期间观察 co-selection，写入时固定 page composition，再由 base-die 对 page centroid 打分并生成本步的 physical page list。GQA 中多个 Query heads 共享一个 KV head 的物理预算，不能把每个 head 的 top-k 简单相加。Mean centroid score 是页内平均 logit，不是完整 Attention 的等价替代；按 plane 限额选择还会丢弃部分 global top-k，以质量换最忙 plane 的有界读取轮数。<!-- source-family:SF-2026-ARXIV-2609-23816 -->

这个选择路径也需要 commit 边界：单 writer 的 request-private append-only region 只有在 program 完成后才推进 HBM/HBF horizon，每个 decode step 在开始时固定该 horizon，HBM 在完成前继续保留待迁页；否则 Query 可能命中尚未可读的历史。Request 结束后整区回收可以免去任意 live-page relocation，但不能据此推导多 writer、通用 GC 或掉电恢复保证。更大 HBM window 可遮住 centroid scan、合并写入并降低磨损，却挤占可接纳并发；更严格的 plane cap 也可能改变注意力证据。

SPLASH 的 exact-v1 只以尚未商用的 HBF 模型、OpenHBF 模拟与 measured Blackwell kernels 支持该协同设计。五模型的 serving 模拟与单一 Llama3.1-8B 的质量实验不是同一保证；48-needle/64K/10% retrieval budget 下，该选择得分 0.50，低于 dense 的 0.86。其写放大 1.15、均匀磨损与约三十分钟保留期是寿命假设，不是硬件五年承诺。无法满足选择质量、窗口遮蔽或写寿命条件时，保留 dense HBM、传统 offload 或更保守的检索预算，不能只按容量与峰值带宽选型。

新的 GPU generation、低精度格式、高速互联和 memory hierarchy 会显著改变可行边界：更高算力、更大 HBM、更快互联、更低精度 tensor core，都会推动系统设计变化。具体型号与规格变化很快，不应成为本章的稳定主线。

但硬件升级不会消除系统问题。参数规模、上下文长度和并发需求也会继续增长。新的 FP4/FP8 能力需要软件栈、kernel、量化策略和质量评估配合。

所以正确的结论不是“等硬件变强”，而是“软硬件协同”。硬件给出新的约束和机会，runtime 必须重新组织计算、内存和调度。

### Compute-in-Flash 会改写 KV 表示合同

Flash 内执行受整数算子、写寿命和带宽约束，不能照搬 HBM 中的完整 KV layout。一个受限分支将 KV 表示为静态 dictionary 加 sparse coefficient，把设备内计算、传输和误差预算共同设计；dictionary、coefficient、模型层与设备 revision 因而成为 cache identity。<!-- source-family:SF-2026-ARXIV-2609-16161 -->

压缩与近存计算换取更低搬运，却引入 dictionary error、双副本、写放大和 prefill 支持缺口。两个 7–8B 模型、LongBench 与 analytical device model 不证明真实器件寿命或生产并发；越界时回退 HBM/host offload 或完整 KV。

### 从容量配置进一步走向存内算术

上述分支把已有对象移到更近的数据路径。更进一步的设计会同时改变每单位容量的带宽、存储工艺和算术位置：这不是普通 offload 的软件开关，必须重新检查物理配置、执行映射和数值范围。下面的例子按这些约束推进，而不是把所有 near-memory 设计视为同一种硬件升级。

在 weights、KV 与峰值空间已经满足上述容量约束之后，硬件还可能以容量换单位容量带宽。传统 HBM 配置常在增加带宽时一起购买更多容量，这对低 batch、反复读取 dense weights 的 decode 可能并不经济；一种受限加速器分支保持外部 interface 的带宽，调整内部 ranks、banks 与 subarrays 的容量配置，使更小的存储容量拥有更高的 BW/Cap。容量是可配置设计变量，不是可以忽略的 admission 条件：减小容量会缩窄可容纳的 batch 和 sequence length，不能由更高 BW/Cap 推出长上下文与高并发也同时最优。<!-- source-family:SF-2026-ARXIV-2602-18568 -->

这条分支用定制 memory、封装与协同设计成本换取特定负载的读取效率；每 GB 成本可能更高，扩展 compute units 后 activation broadcast 又可能成为瓶颈。现有证据主要是 H100 上的负载动机测量、部分 RTL 校验及校准后的 SystemC/HLS 与工艺投影，不是已制造芯片的全模型数值正确性或 serving SLO 验收；不同实验的 FP8 与 W4/A16 协议不能拼成同一端到端对照，整机收益也不能全归于 memory 容量定制。容量、模型精度或成本假设不成立时，保留 commodity HBM、缩小请求或采用既有分层方案，而不是靠带宽承诺放行超容量请求。

计算与存储的工艺约束还可以通过chiplet分离，而不必都在DRAM工艺中制造：让DRAM保容量，以更适合逻辑的die承载bank侧小型乘加阵列和SIMD，经interposer连接，再把模块作为独立CXL设备暴露给host。[Sangam的模拟架构分支](https://arxiv.org/html/2511.12286v1#S3)把权重与增长中的KV分rank，并按batch、head及矩阵归约维度安排驻留和分层聚合；关键不是“有了近存算力”，而是哪类tensor在哪个生命周期由哪个算子消费、哪些中间量仍须跨chip或模块通信。独立地址空间仍需driver、DMA/P2P和装载协调，CXL可见不等普通GPU可直接无代价执行；建议GPU承担prefill，也不等已实现完整handoff或线上调度。

这用封装、逻辑面积和层级通信换取另一种容量/计算配比，不能从内部bank带宽推全模块净性能。原文模块的rank/chip叙述与配置表、功耗乘数不一致，H100对照的容量、带宽、功率与稀疏算力也未闭成单一卡型，故这里只保架构分责，不迁移精确容量、净排名、瓦数或成本结论。shape/kernel序列核对、工艺缩放及能耗估算不是完整数值质量或实硅测量；长prefill、较大batch和扩模块通信仍有反退。全部权重装载、KV/中间结果驻留、归约/DMA、host/switch、封装热与质量回归均计费；配置或净效益不合时保普通GPU/HBM、已有offload与独立阶段规划，不用decode局部模拟收益批准真实TTFT、请求尾延迟或生产部署。<!-- source-family:SF-2025-ARXIV-2511-12286 -->

把乘加移进DRAM bank，也不等于消除了memory-side等待。面向主机并行访问的地址交错可能让连续all-bank乘加反复跨row，每次重新支付activate/precharge；这时先放宽乘加的功率间隔，未必改善被row周期遮蔽的瓶颈。一条[受限PIM模拟分支](https://arxiv.org/html/2606.05511v1#S3)通过离线权重重排与同行连续访问摊薄row费用，在其局部模型下，功率间隔才重新成为可见限制。因而应先绑定物理映射、命令作用域、row命中与真实执行时序，再判断哪条memory约束值得优化，不能只比较标称带宽或单个timing参数。

这条分支增加权重布局产物、模拟校准与命令调度的验收成本，不自动适用于普通GPU或所有batch；原文多channel轮换时序与局部聚合公式尚未闭合，不移植为完整执行recipe。Attention与长输出的KV成本也不会随bank内乘加一起消失。周期/能耗模拟不证明制造芯片、数值质量或服务SLO，重排改变累加次序亦不能由代数交换性批准逐bit等价。映射、算术或完整费用不合时，保留原权重布局、已验证GPU/普通HBM路径与独立容量和质量检查，不用局部row-hit倍率放行生产请求。<!-- source-family:SF-2026-ARXIV-2606-05511 -->

即使row访问已优化，单个投影也可能太窄，依赖顺序让存内列或独立bank继续闲置。若下一投影读取残差`x+u`，可先在空闲资源计算它对当前`x`的线性部分，将partial sums留在DRAM；当前子层产出`u`后，再累加对应delta、统一读出，并使用真正更新后state的归一尺度。[受限PUD设计](https://arxiv.org/html/2611.02401v1#S3)据此让不同权重矩阵的工作重叠；拆成两次乘法本身并不省算术，只有可隐藏lookahead、且允许用更少bit-serial项近似较小delta时，才可能缩短关键路径。小的state误差也不保证投影或最终生成质量，需要独立验收；SIMD共用输入/指令和MIMD独立bank的布局条件不能互换。原收益来自限定DRAM/host模型与模拟，并排除了prefill、最终head和sampling，不是GPU服务或已制芯片的完整SLO。Partial驻留、额外运算/映射、term搜索与完整质量回归均计费；剩余CPU/KV、资源竞争或近似误差使重叠失效时，保原顺序投影、较高精度及已验CPU/GPU路径，不由阵列利用率提高批准通用无损或净加速。<!-- source-family:SF-2026-ARXIV-2611-02401 -->

Bit-serial执行还可能在同一次乘法内部重复搬运：若每处理一个乘数bit都重新激活DRAM读取被乘数，少掉外部权重传输后仍会反复支付行访问。可把重复使用的operand位与中间结果放到靠近处理单元的locality buffer，再按bit-plane做popcount、移位与累加，并用broadcast复用跨bank的输入。此时矩阵维度映射到channel、rank、bank与subarray的方式，会共同决定哪些tile须复制、在哪里归约、超容量后怎样继续分块；算术单元与映射不能分开按峰值带宽估收益。<!-- source-family:SF-2025-ARXIV-2512-09304 -->

[RACAM的受限分析模型](https://arxiv.org/html/2512.09304v1#S4)用上述复用与映射换取较少数据搬运，但外围RTL综合、DRAM时序校准与架构模拟不是制造芯片或完整模型质量验收。原GPU/PIM对照的容量、rank数、offload假设与面积缩放不同，不能把摘要倍率全归存内乘法；int8、batch1的配置也不认证任意精度或并发。应计入buffer/外围面积、布局转置、映射搜索、广播、跨层归约与host/KV全程费用，并验证实际数值合同；shape、容量、工艺或质量条件不合时，保留已验数字MAC、原PIM映射或GPU/HBM路径，不由消融里的局部复用收益批准通用净速、能效或服务SLO。<!-- source-family:SF-2025-ARXIV-2512-09304 -->

存内乘加的数值资格还取决于故障落在哪一级，而不只取决于存储 bit 的可靠性：浮点输入先按组选择指数、移动 mantissa，再做整数乘加和归一化时，同一位置 bit-flip 的最终数值权重会随对齐位置和累加树改变。可把对齐放到乘法之后，并将大阵列拆成较短的局部 adder tree，再作分组与全局对齐；它用更多局部归约、normalization 和映射状态，换取部分故障较少的放大机会。<!-- source-family:SF-2025-ARXIV-2512-00059 -->

[SafeCiM 的受限数字模拟](https://arxiv.org/html/2512.00059v1#S6)支持这份设计取舍，不证明较短树对所有模型、bit 或故障分布都更好。sign/exponent、最终对齐与 normalization 仍可敏感；按各 stage 输出数和 bitwidth 换算的相同 BER 也不代表同样多硬件单元出错。单个 adder 条件下的准确率跌幅倍率不是实芯片故障率，固定 MAC 数更没有抵销增加的外围面积、能量与延迟。故障位置/持续时间、数值格式、映射/归约、模型输入与全部质量回归应共同保存；物理错误或完整预算未校准时，保已验数字 MAC、较强保护与独立错误检测/回退，不用局部韧性曲线批准无错推理或服务 SLO。

近存datapath也可以在确定性运算和随机搜索之间分时复用，而不为检索另造一条纯solver通路：先用同一MAC构造相似度项，再迭代读取所存系数计算局部能量。若以低电压伪读取错误提供扰动，符号位与幅值位不能获得同一错误许可；一条受限SRAM实现保护sign plane，只在部分magnitude planes启用噪声，并逐步减少启用的planes作为数字“降温”。恢复名义系数还须保持当前搜索state，不能把刷新coefficients当成重启solution。<!-- source-family:SF-2026-ARXIV-2610-37033 -->

[实测小macro与模型化扩展](https://arxiv.org/pdf/2610.37033v1)支持上述分工，但0→1与1→0错误不对称，plane数量不是理想物理温度，局部找到小QUBO最优也不认证任意候选集。28nm macro实测、测量参数驱动的大问题行为模型与proposed HBM/HBF封装必须分开；macro-normalized能耗不等整包，pipeline估算还同时改变retrieval费用，不能把全部降耗只归solver。候选/embedding与系数制备、host控制、refresh、全部搬运和LLM消费都计费。误差、搜索质量或完整预算失配时，保留确定性数字MAC、成熟CPU/GPU求解和原memory路径，不从局部物理随机性批准全RAG能效或生产SLO。

沿用[第49章的子集和查表执行](./49-tensorrt-llm.md)，改变承载介质时还需重新验证物理表示。若把预制的和存进二值ReRAM，原权重矩阵就不等于实际驻留的memory对象：阵列须存下各表项及每个输出的完整有符号读出，用更多cells换多位ADC和外围计算的另一种资源分配。读出的范围与精度必须在阵列到数字归约的边界保持；只扩大后级adder，不能修复此前已溢出或截断的表项。这是memory-side实现资格，不是已有SRAM查表算法自动可移植，也不能从相同常量矩阵代数推出相同面积、可靠性或能耗。

[受限的ReRAM查表设计](https://arxiv.org/html/2510.02099v1#S3)展示了用更多memory cells换较少多位ADC与外围乘法的分支，但binary sense仍需阈值、参考与数字外围，不等于没有模拟感测。原九项分组的11位读出不足以覆盖一般INT8子集和，所以这里不照录其完整映射或精确能效倍率；局部外围晶体管变少也不证明全die面积更小。权重制备/量化、全部表项与写入、地址和binary读取、组间归约、buffer/布线及完整数值回归都计费，预写摊销须与单VMM或整inference使用同一分母。器件模拟不授实芯、完整模型质量或服务SLO；数值范围、可靠性或总预算未闭时，保留原数字MAC、可验证的小组查表或已验bit-slicing，不由ADC-less和乘法器消失批准通用净优。

<!-- source-family:SF-2025-ARXIV-2510-02099 -->

### Memory hierarchy 设计必须寻找 phase-specific working-set knee

简单增加片上 SRAM/cache 只在 working set 尚能提高命中率时持续节省能量；prefill 与 decode、context 长度、operator fusion 和 mapping 会把拐点推到不同位置。容量规划因此不能只比较 memory technology 的峰值 PPA，而要把 operator trace、层级流量、映射、cycle 与技术模型放进同一 evaluator，分别寻找各 phase 的 capacity knee。

设计期模拟能缩小搜索空间，却不能证明新 memory technology 已满足制造、频率、热和真实 workload 约束。模型假设不稳时，应保留现有 HBM/DRAM hierarchy 和实机 profile 作为基线，而不是把模拟节能数字写成部署保证。

<!-- source-family:SF-2026-ARXIV-2607-26491 -->

片上容量还可能首先承担排队与控制，而不只是缓存复用：稀疏行的非零数不同，固定同步 reduction 会被慢行拖住。一个受限 ASIC 分支为 partial sums 保存带 row identity 的 FIFO window，由行 orchestrator 的 FSM 根据输入非零项、上游消息和当前 window 选择 MAC、累积、flush 或向下游 bypass；小队列让本地计算与异步 reduction 分开推进。物理 scratchpad 容量固定，软件改变有效 window 和管理逻辑，因而同一片 SRAM 的可用性还取决于数据依赖的 control mapping，而非容量数字本身。[Canon v1 §4.1.1/6.3–6.5](https://arxiv.org/html/2602.17119v1)中较大 buffer 可吸收部分不平衡，却仍受最慢行、管理开销与算术强度限制；更多 buffer 不保证更快，高稀疏度维持同 compute throughput 还可能要求更多 off-chip 带宽。它增加 FSM/metadata、routing 与 scratchpad 的面积和功耗；22nm 综合与 cycle simulation、INT8 稀疏 kernel/attention mapping 只提供所述 ASIC 设计点，不是 GPU 程序、已制造硬件或完整 LLM 质量/SLO。相对 ZeD 的面积图/文字冲突和不同预处理假设不转成精确端到端倍数。规则 dense workload 仍可用更高效的 systolic/static mapping；动态控制净收益不足或硬件不可得时，保留实机 profile 与已验证 HBM/GPU 路线。<!-- source-family:SF-2026-ARXIV-2602-17119 -->

容量之外，channel 数量与 interleaving granularity 也不能独立最大化。更细的分散访问可以提高通道并行度，却减少 row-buffer locality；更粗的粒度保留连续行访问，又可能使一次 tile/block 只触达少量通道。3D-DRAM 设计还把 memory controller 面积和 DRAM 热功率放进同一个 logic-die 预算：增加带宽可能挤掉 compute area、降低允许频率，不能以峰值带宽推出更低 decode latency。设计期 evaluator 应联合选择 channel/row/layout、算子 tiling、compute 和热约束，再比较实际模型、batch 与 cloud/edge 工作点。<!-- source-family:SF-2026-ARXIV-2604-08044 -->

联合选择需要更复杂的时序、面积和热模型，也会扩大校准与假设误差；一种 workload 的优选配置不能直接成为通用最优。作者报告了性能模型与 3D test-chip 的分层对照、并测量材料参数供热模型使用，但这不等于所有探索架构都完成热实测或可部署验收；低 batch MoE 下另一设计仍可能更优。通用 HBM/DRAM 路线在硬件不可得、模型校准不足或功率边界漂移时继续成立，设计空间搜索只缩小需要验证的候选，而不替代实机与受限负载验收。<!-- source-family:SF-2026-ARXIV-2604-08044 -->

### 循环权重流是另一种存储接口

若同一不可变权重流会被多个同步消费者反复读取，存储也可以换成“在途但循环返回”的数据，而不是随机寻址内存：一条光纤delay-line提案按带宽×传播延迟容纳weight bits，让光流经过读出点广播给data-parallel消费者后继续循环。[受限Fiber设计](https://arxiv.org/html/2607.08407v1#S2)以长传播路径和同步换存储密度，不能按请求随意取任意地址；消费者失步可能等整环，slack/复制又吃掉容量，activation/KV仍需另存。它与光crossbar连接普通memory是不同分支：后者改变互连，前者改变权重驻留方式。权重更新、读回/再生、FEC/误码、热稳定和控制时钟都须计费；公开70B/INT8功耗数字是参数化设计估算，不是完整部署或服务净速。同步、精度或总体成本未验证时，保HBM/可寻址分层与原缓存，不由光传播功耗低批准无限容量、即时随机访问或SLO。<!-- source-family:SF-2026-ARXIV-2607-08407 -->

### 接口、保护与测量决定可兑现带宽

HBM的可用带宽还会被保护与恢复粒度消耗，而不只有模型tensor读写：一条[拟议hybrid ECC分支](https://arxiv.org/html/2507.02654v1#S3)在小chunk上先检CRC，将少数失败升级为跨channel的大RS码字恢复，写入则在检查后用线性码的差额更新parity。大码字可摊薄冗余，却在随机小访问出错时放大整码字读取/RMW；CRC通过也不认证永无未检错误。另按bitplane只保护较敏感field，会把完整字节完整性换为任务相关的数值韧性，有限BF16故障注入不授权忽略所有sign/mantissa错误。布局、codeword/chunk、fault分布和保护集合须共同绑定，分别验数据完整性、模型质量与真实恢复拥塞；trace/BER推演不是新HBM实芯片的良率或吞吐保证。Packing、CRC/RS、parity与重试/质量回归均付费；错误模型、任务或净预算失配时，保完整ECC、较保守码字与已验控制器，不由局部accuracy接近批准无错推理或尾SLO。<!-- source-family:SF-2025-ARXIV-2507-02654 -->

对足够连续的大块请求，还可把外部memory接口改成row粒度，让logic-die generator在内部展开ACT/列读写/PRE，并用跨bankgroup/pseudochannel的固定交错满足时序。[RoMe的受限设计](https://arxiv.org/html/2512.01541v1#S3)转移的是细粒排程职责，不是DRAM无需column/timing；省下command/address pin后增加channel，又需新die/TSV/封装支持，非现有HBM的纯软件开关。请求粒度、address mapping、refresh/方向切换和真实stream须共同绑定，小tensor/稀疏或分页流量可能overfetch，oldest-first也不自授尾公平。全部拆聚/内部generator、更多通道面积/封装、写/refresh与独立细粒访问/端到端回归均计费；周期模拟的BF16模型TPOT与局部scheduler综合不等实芯、整机能耗或SLO。Workload、时序或净预算不合时，保标准细粒接口、较通用controller与原布局，不由少pin、小queue或理论带宽批准全负载零浪费和真实LLM净速。<!-- source-family:SF-2025-ARXIV-2512-01541 -->

同一多 die GPU 的本地性也须拆成 memory placement、compute binding 与单纯减少 SM 数三个轴，而不把任何一项收益都归给较近内存。[CUDA-LD 的受限证据](https://arxiv.org/html/2611.07535v1#S3)用本地/错域和只减 SM 数的对照分开这些因素：驻留读可能获益，单域 streaming 却可能失去原来的聚合带宽，Decode attention 的表面优势也可在独立 tile 调优后消失。allocation/TLB 生命周期、跨域访问与复用时长同样属于成本；它不是 MIG 式隔离，也不由局部峰值批准全模型优选。放置、带宽或完整 workload 不合时保全 GPU 与原布局，不从较少 SM 的 microbenchmark 签发 Serving SLO。
<!-- source-family:SF-2026-ARXIV-2611-07535 -->

因此单一的 “SM utilization” 也不能证明模型已经把 GPU 用满。Decode 的小行 GEMM 可能触发了 Hopper 的矩阵指令，却只填充固定 64-row fragment 的少量有效行；同一个高利用率数字还会混合 fragment fill、occupancy、stall、wave quantization 与 kernel selection。诊断必须从原始 counter 和明确公式分别重建这些机制，并按 Prefill/Decode、batch、sequence、kernel role 与精度分片，否则容量不足、带宽受限和形状浪费会被误写成同一种“算力饱和”。

更细的计数器提高归因能力，却增加 profiler replay、采样扰动与硬件代际耦合；业务 SLO 仍须由端到端 trace 验收。H100 NVL、FlashAttention-3、cuBLASLt 和受测四类模型只支持该测量分解，不提供跨 GPU 或跨 runtime 的通用阈值。<!-- source-family:SF-2026-ARXIV-2609-12923 -->

峰值利用率的分母还应绑定时钟口径：在相同算术单位与每周期理想工作量假设下，以boost clock计算的理论峰值，与按该次kernel运行频率重算的理想值不同；前者的低比例不能全部归给软件。一个[受限GEMM测量](https://arxiv.org/pdf/2510.27583v1)在指定MI300X形状中同时记录较低的运行频率，按这一频率重算后，所报软件效率明显高于相对boost峰值的比例。这只是分母分账，不证明频率下降由某个单一功耗/温控机制造成，也不保证余下差额全是kernel缺陷。应共同保存形状/layout、datatype、library与测量频率，额外profiling、调参和独立端到端回归都计费；跨GPU又换runtime、kernel或batch时，保留各自原始测量与已验执行路径，不由一个利用率或microbenchmark排名批准硬件替换、净吞吐或服务SLO。
<!-- source-family:SF-2025-ARXIV-2510-27583 -->

片上容量的收益还取决于哪些工作真正取得加速资格：padding剥离与紧凑搬运可让更多kernel装入本地memory，vector整段交加速器、非对齐tail仍由host处理；装不下的完整kernel又是另一份fallback。[受限ASR硬件对照](https://arxiv.org/html/2606.19913v1#S3)显示，按数量覆盖更多kernel不必同比减少时间，少数昂贵host回退仍可主导；容量更大降低时延，也可能因静态功耗损失能耗工作点，burst增大同样交换调用开销、PE功耗和tail比例。应同时保存operand布局、fit规则/容量、vector长度分布、host/accelerator分工及时间加权覆盖，而不由一个coverage百分比签系统加速。全部pack/DMA、同步/tail、未加速算子与质量回归均付费；FPGA实测、ASIC合成projection和GPU-TDP能量估算必须分账，不能相乘变成实测整机节能。模型规模、形状或净费用失配时，保host路径、较小burst/原布局与已验通用后端，不由tiny工作点批准大模型、实时ASR或生产SLO。
<!-- source-family:SF-2026-ARXIV-2606-19913 -->

另一条专用执行分支把完整权重与本轮KV分片常驻各卡片上memory，再将层间中间表示沿pipeline传递，而不是让每卡反复读取外部权重。[NorthPole的受限LLM原型](https://arxiv.org/html/2511.15950v1#S3)据此把层内切分、层间PP和低比特格式一起选择；片上KV同时容纳context与并发，扩大长度就可能减少可同时服务的序列。片上总容量还含计算区与独立framebuffer，不能全部算作权重空间；局部高带宽也没有消除跨卡/主机通信和pipeline bubbles。

同host内的card-to-card DMA还须获得目的framebuffer credit：source发出tensor占用位置后减credit，目的消费并推进后再返还，credit为零时保留source输出，避免把尚未消费的tensor覆盖；预置descriptor减少host参与，却不把跨host sockets也变成无host路径。离线QAT、模型/地址布局、卡与host驻留、网络/冷却、排队和完整回归均计费。原2k/4k与不同batch、prefill起算TTFT/平均ITL只支持该有限负载；六节点实例功率实测外推到三实例，不等整rack直接测量或匹配GPU节能。容量、credit/布局或净质量不合时，保较小并发/较保守格式、已验通用后端和完整重测，不由all-onchip、平均分或峰值ops批准无损、全机低能耗与生产SLO。<!-- source-family:SF-2025-ARXIV-2511-15950 -->

解析访存下界 `(weight bytes + active KV bytes) / peak bandwidth` 只说明给定流量假设下的时间底线，不是实测 DRAM 流量，也不把观测时间与下界的差额自动归给某一种瓶颈。固定模型、精度、batch 和上下文后，eager 与 CUDA Graph replay 的配对干预可以检验 host/runtime 路径的作用，但 Graphs 同时改变 launch、dispatch、stream events 和 allocator 模式，不能把减时全部拆成单个 kernel 的启动成本。受限 [batch-1 跨 GPU 研究](https://arxiv.org/html/2605.30571v1)中，这项干预只消除部分差额，较大 batch 和更长上下文又改变其收益；量化格式与 runtime 一起变化的结果也不构成同质量硬件排名。Capture、静态 buffer 和回退须进入峰值预算，A/B 两臂共驻造成的 OOM 不等于单臂模型容量上限。无法匹配执行条件、质量或完整 SLO 时，保留原 eager/backend 与独立容量测量，不以峰值带宽或一个加速比批准部署。<!-- source-family:SF-2026-ARXIV-2605-30571 -->

## HBM 可靠性：把长跨度纠错移出常见路径

直接用长 codeword 保护每个 32 B HBM request，可以增强纠错，却会让所有读取承担 span 聚合、syndrome 与搜索成本，
难以匹配 LLM Decode 的 TB/s 流量。分层 ECC 的演进是：短 inner code 处理常见错误并显式 reject；只有无法局部解决的 chunk
才携带 address-derived erasure 进入长 outer code。写入侧用 span lock、data-before-parity commit、differential parity 和 poison state
保持同一代数据与 parity 配对。

收益来自把昂贵恢复变成 exception path，而不是“更强 ECC 没有代价”。新增状态包括 repair buffer、erasure mask、dirty/commit/poison
epoch 与 span ordering；错误率、稀疏写比例或队列压力超出设计域时，异常路径会反过来成为瓶颈。REACH 的证据来自公开模型流量、
Ramulator2 与 ASAP7 synthesized kernels，不是真实 HBM silicon；面积、功耗和带宽数字只能作为所述设计点的 feasibility evidence。

<!-- source-family:SF-2026-ARXIV-2609-10861 -->

更大的硬件系统也会把优化边界从单 accelerator 推到 rack/POD：HBM、互联、CPU、storage、power 与
cooling 必须按 training、prefill、decode 和 Agent workflow 的不同状态流共同设计。但厂商 platform
announcement 只能证明版本化产品事实和设计方向，不能把未披露的 workload benchmark 写成通用结论。

### 逆向硬件证据必须声明 claim provenance

判断硬件能否兑现上述容量与带宽，还要知道结论是怎样得到的。对 ANE 的 datapath、roofline、compiler/on-disk format、weight compression、driver/firmware command protocol，measured 表示在给定路径上取得观测，decompile-derived 表示从工具链或二进制推断实现，predicted 表示依赖模型外推；三者不能互相代签。还须区分 direct private route 与 Core ML supported path：一条路径的测量不自动成为另一条路径的接口承诺。

private runtime/driver 路径 undocumented、unsupported、version-fragile，只适合研究测量；预测项不能冒充芯片公开规格或 shipping contract。更深入的观察换来版本耦合与维护、兼容性和恢复责任；artifact 或 private runtime 未通过自身 contract 时，保留原有确定性执行与 supported path，涉及超出已验证权限的操作仍须审批，而不能因一次测量可行就默认部署。

## Trade-off

显存优化本质是 trade-off：

- 分片减少单卡显存，但增加通信。
- 重计算减少 activation 保存，但增加算力。
- 分页减少碎片，但增加 indirection 和 kernel 复杂度。
- offload 扩展容量，但引入 PCIe / network latency。
- 量化降低带宽和容量压力，但可能影响质量。
- 稀疏化减少访问量，但需要选择策略和精度验证。

没有一种策略永远最好。系统设计必须根据 workload、模型结构、硬件拓扑和服务目标选择组合。

显存优化首先要建立 workload-aware memory breakdown：从总容量扣除 weights、runtime reserve、workspace 与
communication buffers，得到真正可供动态 state 使用的 usable HBM，再比较 KV、batch 和 offload policy。标称容量
或单个优化名称不能直接推出可接纳并发；具体硬件只用于校验这条推导，不能成为长期假设。

## 本章在知识树中的位置

```text
模型规模 / 长上下文
→ GPU Memory
→ FlashAttention / ZeRO / PagedAttention / ShadowKV
→ PD 分离
→ GPU Scheduler / Cost
```

GPU Memory 是连接模型、训练、推理和平台成本的核心节点。

上图表达问题之间的依赖，不表示所有技术依次替代。FlashAttention 减少特定中间量的 IO，ZeRO 分片训练状态，PagedAttention 管理推理 KV 的物理页；本章不重新拥有它们的算法，而是把各自留下的常驻对象和通信/临时空间计入同一账本。

沿 Memory 横线，第 19、45 章定义 KV bytes 的来源与生命周期，第 47 章改变逻辑到物理 block 的映射，本章统一 weights、KV、workspace、communication 与 reserve 的 HBM budget；第 55 章再判断是否值得把 state 移到另一个 pool。沿 Compute 横线，本章只是 execution plan 的物理可行性约束，不是新的计算阶段。

## 从机制演进到系统设计

GPU memory 优化从单一 HBM 容量规划演进到 locality、tiering、compression 与异构 device 的联合执行。Weights、KV、workspace 和 communication buffer具有不同可预测性与生命周期：chiplet placement 要与 layout 协同，长状态可以下沉 DRAM/CXL/NVMe，MoE weights 可按激活相关性 staging，压缩格式则必须与 GEMM tiling共同调度。

每减少一类常驻 bytes，通常都会增加 prefetch miss、decode bandwidth、remote access、metadata 或质量回退。低比特甚至可能通过更多 reasoning tokens 抬高总成本，因此验收单位应是完成请求/任务所需的峰值 memory、latency、energy 和 output quality，而不是单个 tensor 的压缩比。状态不可预测或迁移成本主导时，常驻 HBM 与未压缩布局仍更可靠。

## 自检问题

1. 为什么显存墙不等于单纯“显存容量不够”？
2. 训练和推理中显存主要分别被什么占用？
3. KV Cache 为什么让推理显存成为动态问题？
4. FlashAttention 为什么可以看作 memory hierarchy 优化？
5. Fixed、request-dynamic 与 step-peak memory 为什么要分开？
6. Reserve 为什么不是简单浪费？
7. offload、分页、量化分别交换了什么成本？
8. 为什么总 HBM 的倍率不等于 KV capacity 或 request concurrency 的倍率？
9. Hardware specification、compatibility test 与 Serving benchmark 分别能支持什么结论？
10. 为什么 expert paging 只能复用 tiling 的 IO-aware 原则，不能像 online softmax 一样消除所选 Expert 的权重读取？

## 小结

Inference memory budget 是 Part V 所有机制的共同约束。Weights 决定固定底座，KV 决定随请求增长的容量，workspace 与 communication 决定瞬时峰值，fragmentation 和 reserve 决定逻辑公式与实际可分配空间的差距。

[下一章](55-pd-disaggregation.md)讨论 PD 分离：本章已经能判断单个 pool 的状态能否放下、迁移后何时可读，但还未判断两个阶段是否应该拆开。把 Prefill 与 Decode 放入不同 GPU pools 后，显存和计算压力可以独立规划，同时必须支付双端驻留、KV state 跨池移动与排队成本；只有完整请求的 break-even 成立，容量上的可行解才成为部署上的合理解。

## Review notes

- `SF-2026-ARXIV-2611-22746` — Daily2026-11-19；exact-v1 §4–8标准必要，2+2+2=6，仅QLC page-type/parallelism与专属block映射gap深入。保两trace模拟/AIConfigurator、投影QLC时延/同peakBW/retention-endurance/面积与长decode低SA反侧，metadata口径冲突不采用；未核代码/实片复现。root R38证据/R41 PRE通过，actualPOST以后到独核为准。

- `SF-2026-ARXIV-2611-21677` — Daily2026-11-19；exact-v1 §III–V必要，2+2+2=6，仅HBM master放置/端口clock-v跨die wires及route预算gap深入。保U280/4K/B1、31lane失败-v30成功、历史P&R非充分保证、prior异条件与card-only energy，未核实现/实板复现。root R37证据/R39 PRE通过，actualPOST以后到独核为准。

- `SF-2026-ARXIV-2611-22280` — Daily2026-11-19；exact-v1 §4.1–4.4/5.1–5.3，2+2+2=6，仅两访问模式竞争fabric的具体gap深入。Oct19官方早稿集成已核，不冒全family本窗首次；保CPU批publish/checkpoint暂停、4+4B300容量复映射及peak模拟/不同batch，无独立质量或SLO证明。root R19证据/R21 PRE通过，未核实现/复现，actualPOST以后到独核为准。

- `SF-2025-ARXIV-2507-02654` — Lovelace，Daily2025-07-05；exact-v1 III/IV/V必要，2+2+2=6，仅CRC小检/RS大恢复/差分parity与bitplane保护粒度；保trace+假设BER/1TBs非实芯片、随机访问放大/BF16有限字段与质量/完整性分责，全费，不授零未检错/所有任务可弃保护或SLO，未核RTL/实现复现。same sole必要源与完整稿PRE通过后实际保存，写后核验以本日REVIEW实际记录为准。

- `SF-2025-ARXIV-2512-09304` — Daily2025-12-12补Dec11；exact-v1 §3.1–3.5/4.1–4.4/5/T3–4/6.1–6.2标准必要，2+2+2=6，R5准入/R13独立Evidence。唯一Ch54逐位operand复用/PR/BU与层级映射差额；保三套模拟、不同容量/rank/offload/工艺缩放、int8/batch1/实际输入输出长度与标签冲突、全映射/外围/搬运费用。不采headline倍率/实硅/净能效/数值质量或SLO，未核源码/复现。PRE/SAVE/实际POST仅本日真实后到。

- `SF-2026-ARXIV-2607-10186` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 S3–7标准必要/plane访问单位gap深化。只静态执行序layout、动态KV max-load/HBM重平衡与SRAM预取分责；保LLMCompass+NAND模拟、SLC/P-E/封装假设、50/100ms decode SLO与严格反退、write/碎片与全映射迁移费，不采实现/芯片/净能耗或寿命保证。未核代码/复现；真实PRE/SAVE/selfread/sole POST依后到本日canonical记录。

- `SF-2026-ARXIV-2611-08363` — Daily2026-11-07/Nov06，exact-v1；消费 SYSTEM 必要与独立 reviewer nov07_arxiv_training 实际通过的 owner/最小 PRE，仅本差额深入。正文保关键反侧/假设/全账及回退；未核代码或复现、不授普遍保证。作者真实 SAVE/全段双肩及本人注自读后交非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-07535` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 对应必要证据及 nov07_arxiv_training 独立核准的具体 owner/最小 PRE，仅此差额深入。正文保有限配置、关键反侧、完整费用与回退；未核代码/复现或普遍保证。作者真实 SAVE/全段双肩/本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-08023` — Daily2026-11-07；exact-v1 II–IV/TablesII–VIII，2+2+2=6，标准必要后仅执行单位/预算域与数值分验gap深入。80MiB arena、360MiB transformer process与1916MiB完整pipeline不混；同3GiB FLASH也成功且更快，局部数值改善不消除mean endpoint反退。未复现、未核完整CUDA或实机，root必要/owner/完整PRE通过，实际SAVE/selfread及非writer POST按本日后到记录，不预签日级。

- `SF-2025-ARXIV-2511-15950` — Avicenna，Daily2025-11-22补Nov21BJT；事前2+2+2=6，exact-v1 §II–VII/T1–2，标准后仅all-onchip weights/KV分片→层间pipeline→framebuffer credit/DMA的具体gap深入。保卡/host边界、context×并发、QAT与runtime全费、不同功率/吞吐口径和30kW外推；不采所有GPU劣势、无损/70或120B实测、整rack直接能量或SLO。未核图像素/驱动/硬件复现，完整PRE/真实SAVE/fullselfread/sole实际POST以后到层，不预签。

- `SF-2025-ARXIV-2511-11359` — Maxwell，Daily2025-11-18补Nov17；[DXG exact-v1](https://arxiv.org/html/2511.11359v1)§3.2/3.3/4.2/5–7必要，2+2+2=6，仅可重建dual/log迭代表示-v-GPU cost/workspace/输出驻留差额深入。保式32行归一与Cor1 dual号直接反例/不发布精确recipe或gap证书、实践参数不继承正则定理、cost次序反转/IBP barycenter反侧与所有重建归约/检查/输出费用；O(n)仅iterate非总内存，不采colortransfer应用机制。未核完整AppA/barycenterproof、图像素/源码或GPU复现；全文PRE、窄SAVE/fullselfread与same sole实际POST以本日后到实际层为准，不预I/DAY。

- `SF-2025-ARXIV-2511-10054` — Daily2025-11-15补Nov14；exact-v1 Eq1–6/Algorithm1/§3/T2–4必要由same sole R10首次实际准备，writer直接消费，2+2+2=6，仅miss后的resident近似替代缺口深入。保TAE方向/CFT同符号/Alg1省gate与权重分配未闭、0.75cache下质量降4pp、单A100PCIe/DeepSeekV2Lite/llama.cpp及未披precision/长度/batch/SLO/CI、全部profile/fetch/回归费；不授完整三gate执行、无损或通用10%保证。未运行代码/复现；实际PRE/SAVE/POST见本日canonical及sole review。

- `SF-2025-ARXIV-2511-08568` — Daily2025-11-13补Nov12；exact-v1 §III–VII/式1–5/Alg1–2/TI–IV及端到端采用域实际首次必要，2+1+2=5，双retain/prefetch标签与窗口/迟到回退gap深入。仅CPU提案/保原cache执行，保Belady离线oracle非线上未来、numeric-index surrogate非身份、离散化未闭、CPU/传输/污染/重训全费、emulator-v-真实DLRM及小cache反侧；31%时间减少/49.9%geomean不同分母，不授普遍最优、生产tail-SLO或完整recipe。未核代码、像素或复现；same sole必要/PRE、root精确双anchor协调与真实SAVE/fullselfread/actualPOST只据本日canonical后到实际层，不预签。

- `SF-2026-ARXIV-2611-03173` — Daily2026-11-04窗Nov03；[exact-v1](https://arxiv.org/html/2611.03173v1) §2–3.3/4–8必要，2+2+2=6。仅prefix-compatible单expert状态跨SSD/DRAM/CPU直接消费；保surrogate/PAVA、bitbudget非missbytes、8bit与metadata分母、mmap共享/多变量、两模型质量反侧/预热500decode与全费，不授完整SLO或普遍无损。未核代码/复现；root R37必要/actualowner窄授后真实SAVE，实际POST以本日REVIEW为准，不预DAY。

- `SF-2026-ARXIV-2610-40305` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §5–6/8.1/8.3–8.5/currentabs/notice/Fri30组，作者复用必要域，不冒称同附件亲读。仅跨tensor页view/回收与copy-publish/forward-reclaim分责差额，碎片/双buffer/graphs-off及反侧全费近正文，不授全局最优/完整Graph或SLO；未核实现/复现。依root窄授真实保存、完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-26730` — Daily2025-11-01补Oct31；ExpertFlow exact-v1 §2–4/T2–5/必要caption/§6，2+1+2=5，wait/overfetch反馈调lookahead与选权分责gap深入。保S层/step/方向及round/clamp未闭、随机embedding/RF非hidden语义、bitaccuracy非setrecall、H20反退/phase与质量费用缺额、20GBcap/Q4与910B不可跑项；不采完整controller/通用净速或SLO。未核像素/代码/复现，PRE/SAVE/POST只本日实际层。

- `SF-2026-ARXIV-2610-36564` — Daily2026-10-29/Oct28窗；exact-v1 §3/C采用域直核，root R73首次必要§2–5/A/C复用，2+2+2=6。PF Oct28 new38/uniquev1与Comments已核；仅执行布局record直读/统一异形容量/lease与两旧pin/下一demand预留。保logicalbuffer非RSS、旧timing不绑定新版allocator、旧prefetch原理复用及有损质量/全费；未核实现/复现。root授uGDS完整段后两段及本人注，已SAVE并完整自读；实际POST待独立reader，不预DAY。 后到行政同步：root R81 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2610-37033` — Daily2026-10-29，2+1+2=5采用接口深入，[exact-v1 PDF](https://arxiv.org/pdf/2610.37033v1)必要pp1–11/实看p10F8/9；只共享construct/solve与bitplane噪声/refresh-state差额，保模型/封装/normalized能耗反侧；root R15有限必要/完整actualowner/PRE已过，R19实际完整新增/双侧/本人注POST通过，无代码/复现/全封装实测。

- `SF-2026-ARXIV-2606-19913`，Jun20补Jun19；writer首次exact-v1§3–6必要，2+2+2=6，actualCh54 hierarchy/counter完整前链与解析下界/Graphs后肩、Ch49核执行交接已读，仅LMM/layout适配资格-v-tail/host与count/time/power覆盖差额深入。保FPGA/ASICprojection/TDP分责、burst32快但费/规模反转、21utterance非等价与全部host费，不授实测节能/实时/computebound；未核实现/硬件复现，PRE/SAVE/selfread/actualPOST仅本日实际层。

- `SF-2026-ARXIV-2606-19746` — Jun20补Jun19；复用sole唯一exact-v1§3–6/AppA/C/D1–3必要，作者actualCh54扩展层级/LM-CXD/SoC两肩及Ch55交接已读，2+2+2=6实际gap深入。只稀疏选择改变fabric取回单位，保Round1c8/Round2预置hitc64、100Gloopback非多host/动态RDMA、低并发HBM快/CXL相对DRAM更大mean–p99差距、全部选择/注册/缓存费用与模型质量条件；2TB/2×256GB容量冲突不采用。未核代码/复现，不授通用倍率/一致性/生产SLO；PRE按sole§19实际层，SAVE后selfread/actualPOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-12357` — Herschel，Daily2025-10-16补Oct15；消费Cicero R11 exact-v1 III–V首次必要，2+2+2=6，仅little-first/confidence big fallback与little-router预取差额。保非SD精确分布、RTX4080/16GB/i5-12400/64GB/PCIe4、256/512cap/gamma.7、GSM反退与Qwen60/64对4/2口径冲突、全部双路径/重做/迁移费，不授普遍倍率/quality或KV完全一致。未第二Methods/代码/复现；PRE/SAVE/selfread/solePOST只canonical实际层。

- `SF-2026-ARXIV-2610-32711`，Daily2026-10-27；exact-v1 §2.1–2.2/§3/§4.3.1–4.3.3首次必要，2+2+2=6，仅region latency排序与longest observed sample-free gap的tier可行性诊断深入；runtime实际仍topN LLC-miss hotness每秒move_pages，不冒已实现联合策略。保sumlatency非stall/sample gap非无访问、top50 precision与STREAM recall.02、100GB开销3.6–4.5%、ARM CPU/两NUMA带宽容量proxy、Llama无益/Memcached反退。未核图像素/代码/真实CXL或GPU复现，不授安全迁移/生产SLO；PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2025-ARXIV-2510-05367` — Cicero，Daily2025-10-09补Oct08BJT；[LightCache exact-v1](https://arxiv.org/html/2510.05367v1)R62唯一首必要§2/3/T1–3/5/7+caption一次复用，2+2+2=6，stage峰值/驻留与consumer差额深入。保近似cache、slice/temporal条件、N与scheduler质量反退、低HBM非低总memory及全费，不采未披asynchronous实现/免费传输、无质量损失或E2ESLO。未核图像素/代码/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05245` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05245v1)必要§3–6由Galileo R9首备、作者一次实际采用，2+2+2=6。仅同bank异延迟tier/consumer路径与topic先验布局；保排队/误分/swap/热/全部费用和器件/系统模拟人口，带宽/dimensions/accuracy口径未闭不采完整recipe/倍率/TTFTSLO。未核像素/代码或复现；实际PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2026-ARXIV-2606-11716` — Daily2026-06-12补Jun11；2+1+2=5，exact-v1 II–IV；仅固定placement下traversal经privateL2改变跨片流量，保shape-neutral/坏layout反退及lockstep/cache假设，不将CPU模拟时间/remote-byte倍数授实机时延能耗或SLO。root唯一§18实际必要/actualowner/原两段逐字PRE通过并窄授；作者仅按获准肩部真实SAVE两段与本人trueH2注，并完整自读直接两侧；root唯一§20实际POST通过，实际I生效、指定窄位释放。未核实现/复现，不预签DAY。

- `SF-2026-ARXIV-2606-05511` — supp_20260606_author，Daily2026-06-06补Jun05；exact-v1 §II–VI必要，正式2+1+2=5/唯一Ch54。仅PIM row映射遮蔽power间隔与布局/命令验收；保模拟/attention反侧、累加非逐bit等价、多channel轮换时序与局部聚合未闭及完整费用，不采完整执行recipe、芯片性能或服务SLO。未核图像素/代码/硬件或复现；R5必要/收窄原两段PRE通过，root本轮fresh新窄授后已按R5原两段真实保存并完整局部自读，R6唯一actual完整新增/直接两完整侧/本人注POST通过，实际I2生效与窄位释放；只行政同步既成，不第三研究或授DAY。

- `SF-2026-ARXIV-2610-30868`（Experimental）：[精确v1](https://arxiv.org/html/2610.30868v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/AUTHOR.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。
- `SF-2026-ARXIV-2610-30791`（Experimental）：[精确v1](https://arxiv.org/html/2610.30791v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/ARXIV.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。
- `SF-2026-ARXIV-2610-31169`（Experimental）：[精确v1](https://arxiv.org/html/2610.31169v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/ARXIV.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2026-ARXIV-2610-25219` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.25219v1) §2.3–5必要方法/对照，2+2+2=6。只同GPU exact-verify/COW与原handle-owner交接；保权重host验证/动态GPU hash区别、并发和KV侧信道边界及全费。不合并max-resident吞吐与fixed-instance时延；未核代码/复现。root R-A10与独立R103 Source/实际owner/完整PRE通过，现已真实保存、自读完整直接两侧/本人注，非writer实际写后复核R106已通过并生效释放，仅行政同步，不预日级。

- `SF-2026-ARXIV-2605-30571` — Daily2026-06-02补Jun01；[exact-v1](https://arxiv.org/html/2605.30571v1) §3–9。采用解析floor/observed与组合host/runtime干预的分责；analytic bytes非实测traffic，N10 H100与N3 L4不混，Graph减时非纯launch或全部gap，双臂StaticCache OOM非单臂上限，backend形状/版本与EXL2质量/完整费用边界保留。7分；root实际Source/PRE及R9非writer完整新增/直接两侧/本人note写后通过，窄位释放；未核代码/未复现。

- `SF-2026-ARXIV-2610-22863` — Daily2026-10-20窗Oct19，3+2+2=7；exact-v1 PDF §2.3/4.1–2/5.1–5.7必要域独立实际读（正确extracted.txt，不用错误visible）。只采逻辑liveness/current-context/placement分账与同victim recoverable precision capacity分支；保stand-in几何、pooled非replica、2%反侧、量化metadata、无quality/promotion/transfer与相关非因果。当前Ch54 197–228与350容量/placement具体比较，新增两段补实际差额。未核私有trace/代码或复现；oct20_author_resume独立Source reader兼writer，root授新位，两段/本注保存，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY。

- `SF-2026-ARXIV-2610-22579` — Daily2026-10-20窗Oct19，2+2+2=6；exact-v1 IV-A–C/V-A/D/E/VI-A–C/VII必要域实际独核。只采precomputed RAG fused selective/query attention、jagged causal mask/out-of-place与SRAM reduction；按实际host分工拒绝完整PCIe O(1)，保FPGA与端到端sim、8GB预算、少量quality与5.15/5.19部署未闭，全部重算/IO费用。当前Ch54近存/Helios/端侧NPU具体两侧比较；未核代码/零copy真实运行或复现。oct20_author_resume独立Source reader兼writer，root授新位，两段/本注保存，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY。

- `SF-2026-ARXIV-2610-23503` — Daily2026-10-20窗Oct19，2+2+2=6；exact-v1 §3.1–3.3/3.5/4.1/4.3–4.4/5必要域实际独核。只采HBM running-KV/Flash mutability预算、容量余量与hot-expert反侧、extent条带vs单plane block；保短窗口无GC、compute extrapolation、未校准HBF/HBM4、借用load/完美wear与全费。当前persistent tier/SPLASH实际覆盖endurance/plane/commit，新增只补placement/writeback反侧及mapping因果；未核实现/复现。oct20_author_resume独立Source reader兼writer，root授新位，两段/本注保存，已实际完整顺读新增/直接两侧/本人注，root已实际非writer完整读取新增、直接两侧及本人注，POST通过、窄位释放，不授DAY。

- `SF-2026-ARXIV-2610-21500` — Daily2026-10-17窗10-16；[Remote KV v1](https://arxiv.org/html/2610.21500v1) §4/5.1–3/6.1–3，2+2+3=7。root必要Source经ORG_B S44独核；只采load/recompute有限带宽门与健康可progress ranks连续前缀协议，不采未核bug/kernel/吞吐模块；保H2b命中人口变化、TTFT局部及全费。实际非作者写后复核通过（ORG_B S47），未复现。

- 2026-04-08补充 / `SF-2026-ARXIV-2604-03298` / [exact-v1](https://arxiv.org/html/2604.03298v1)：6分，具体codec/执行差额深入采用；可逆指数block表示与SIMD scan/布局，kernel不含PCIe，端到端限CPU-offload baseline，未复现bit-identical实验。 Source/日门/逐字PRE/实际正文及完整局部邻接已由非writer `supp_apr08_reader` 读核；本条仅同步采用边界，不宣布整日报完成或实验复现。

- `SF-2026-ARXIV-2603-15589` — Daily `2026-03-18` 补 `03-17`；[LEXI exact-v1](https://arxiv.org/html/2603.15589v1) §3–5.4，2+2+2=6，runtime tensor wire format与算术精度分离具体差额深入。BF16sign/mantissa原样、perlayer指数book/32entry和24+8 escape、78cycle startup/多lane变长decode；极端entropy/短payload可膨胀或不合算，rawfallback近文。GF22synthesis/16nm估算面积与Simba/HeteroGarnet trace模拟不授物理芯片/通用GPU测量；RTX3090仅entropy profiling，bitexact不是完整质量/SLO证书。review_mar17_18必要Source/actual Ch54减少Bytes/703–709和53/55邻接、逐字两段PRE通过；root授两段与本注窄锁，作者写后正文/完整邻接顺读，review_mar17_18 非 writer 实际顺读224–252完整邻接、新233/235及774–788本人注并回对原证，POST局部通过，不授DAY。未核artifact/实现或复现。

- Daily 2026-03-07：[Helios exact-v1](https://arxiv.org/html/2603.04797v1) §IV–V/Alg2、§VI。只采用full/last-block的token-load与mesh路径分配；固定backing地址和transfer-complete admission保留。FP16/八device/均匀MoE、A100测量与Helios硬件模拟分开，不授生产SLO或普遍block大小。root实际必要原文/正文及邻接非作者POST通过；未复现。

- Daily 2026-04-30：`2604.26074v1` §4.2–4.3/§6、`2604.26557v1` §IV–V、`2604.26837v1` §4.1/§5 的 operation remote→SMEM、双 NVMe 路径与活跃 metadata 窄命题，已由 apr29_close 独立 source→actual owner 核；作者实写，root已实际读取正文及前后衔接，非作者写后通过。均为受限作者实验，未复现、非生产 SLO。[DAK](https://arxiv.org/html/2604.26074v1)、[DualBlade](https://arxiv.org/html/2604.26557v1)、[SPIN](https://arxiv.org/html/2604.26837v1)。

- [STEPQuant v1](https://arxiv.org/html/2609.38169v1) §2–5、Appendix F/H；Daily 2026-09-30。相同inputs/gates条件下的误差传播、当前readout与后续packed writeback分离；time/space敏感度不是已证明统一最优，未复现。

- `SF-2026-ZAI-SCALING-PAIN-LAYERSPLIT`（Status: Experimental）：[智谱官方《Scaling Pain》](https://www.zhipuai.cn/zh/research/159)，2026-04-29 16:00 北京时间，§优化：KV Cache 分层存储 LayerSplit。采用 CP rank 按层持有 KV、Attention 前广播与 Indexer 计算重叠这一 Prefill 容量—通信分支；不同于闲置 peer HBM 副本或 layer weights 流送。约 90% prefix hit、GLM-5.1、40k–120k 的 10%–132% 吞吐增益仅为作者受限设置；Indexer 广播约为 KV 八分之一不可外推为通用常数，未证明生产 TTFT 尾部、低命中或弱互联收益。BugFix#2 的 Indexer read-before-ready 只作已有 tier readiness 的具体反例。作者 apr01 已读原文/正文/邻段，root 非作者实际写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-08044`：[ATLAS exact-v1 PDF](https://arxiv.org/pdf/2604.08044v1) §3.1–3.4/§4.2–4.3/§5。采用channel/interleaving/row locality与MC面积、compute/thermal共同选择的条件分支；cloud/edge/batch异质，低batch MoE保留Stratum优势。性能testchip分层验证、TDTR材料参数与探索架构热模型分开，不给通用16channel最优/生产交付保证。2+2+2=6、知识缺口深入，root必要原文与实际写后核验通过。

- SHIELD（Status: Experimental，SF-2026-ARXIV-2604-07396）：[exact-v1 PDF](https://arxiv.org/pdf/2604.07396v1) §II–IV/Alg1/TableII。采用 lifetime×BF16 bit sensitivity 的刷新策略分支，不采用“普遍保持准确率”或 NPU 整机节能结论。Q/O lifetime 测量绑定 H100、sequence2048；3T retention 与 DESTINY2MB 为模型，随机 mantissa fault injection 不等于真实相关器件错误。五模型/WikiText-2、PIQA、ARC-Easy 受限结果仍含切片退步；batch、生产并发/SLO未披露。作者侧必要源与正文已对读，待 root 非作者写后复核；未运行实现或复现实验。

- Edge0（Status: Experimental）：[arXiv:2609.18063v1](https://arxiv.org/html/2609.18063v1) §3.2 明确 prerouter prediction 直接成为下一层 routing，§3.3/§4 说明 Recovery LoRA 沿 student path 训练且 serving 时保持 unmerged；§5.1～5.4 的证据绑定披露的 Qwen/Ling、Mac、OpenCompass 与同-session A/B，§6 不支持外推任意 MoE、SSD 或生产 SLO。它不是 router-confirmed prefetch，也没有 misprediction fallback load 语义。

- mzCache（Status: Experimental）：[arXiv:2609.01338v1](https://arxiv.org/html/2609.01338v1) 的 Android/Adreno 实验支持 UMA 共享 RAM 下的容量核算与可部分恢复分支；压缩仍占 RAM，恢复依赖 buffer readiness。实验不保证任意外部压力下进程存活或零等待，固定 profile 还受热降频影响；不将混合 kernel/allocation/overlap 收益全部归因驱逐策略。

- Multi-Turn LLM Conversations under the Least-Recently-Used Policy（Status: Experimental）：[arXiv:2609.02027v1](https://arxiv.org/html/2609.02027v1)。whole-content LRU 的 mean-field 分解与实践近似区分可复用工作量上限和容量留存；不把 block-work ratio 写成 request hit rate。实测绑定 Qwen3-8B BF16、1P/4D Ascend 配置及作者 trace；partial-tail 修正、负载相关等待、截断观察和后验分布拟合限制外推。没有生产 SLO 或任意缓存实现的保证。

- `SF-2026-ARXIV-2602-00328`（Status: Experimental）：exact-v1 支持将 peer GPU spare HBM 作为可撤销 cache tier 以及作者双 GPU NVLink 实验；证据不覆盖 NVSwitch、并发 model-parallel traffic、多租户隔离、生产 tail latency 或所有模型均自然产生可用余量。https://arxiv.org/html/2602.00328v1

- `SF-2026-ARXIV-2606-21023` — primary `arXiv:2606.21023v1`；Method=`arXiv:2606.21023v1 §2.3 The Microscopic Origin: Boundary Truncation; §3 HEAL; Appendix C HEAL Implementation`；Evaluation=`arXiv:2606.21023v1 §4 Evaluation; Appendix A Detailed Experimental Setup; Appendix D Additional Performance Results; Appendix E MCR-Bench`；Non-proof=`arXiv:2606.21023v1 §6 Conclusion; Appendix B error, flip-rate and truncation studies`；Artifact=`Not Disclosed — no later artifact used`。

- Tile-scheduled lossless weight compression（arXiv:2606.15789v1；Status: Experimental）：支持 ANS decode 与 GEMM tiling/residency 联合；结果绑定 Qwen/Mixtral、SGLang、batch 和作者 GPU。https://arxiv.org/html/2606.15789v1

- Spatiotemporal MoE expert staging（arXiv:2606.15453v1；Status: Experimental）：支持利用跨层与相邻 token 激活相关性预取 expert，且不改变 router；证据绑定作者模型、硬件和 workload，不证明生产命中率或 SLO。https://arxiv.org/html/2606.15453v1

- Chiplet-contiguous GEMM layout（arXiv:2606.11718v1；Status: Experimental）：收益绑定论文 chiplet/interleave、GEMM shape 与 runtime；论文无独立 limitations section，不外推到非 GEMM 或动态 shape。https://arxiv.org/html/2606.11718v1
- CXL-Hybrid long-context memory（arXiv:2606.12556v1；Status: Experimental）：多级 byte-addressable tier 与 ITME prefetch 只在测试拓扑和可预测访问下成立，不证明所有 KV access 都可隐藏。https://arxiv.org/html/2606.12556v1
- Pooled DRAM/SSD KV offload（arXiv:2606.14779v1；Status: Experimental）：bandwidth-weighted pool 与 SPDK passthrough 降低串行 I/O；不消除 allocator、failure recovery 和运维成本。https://arxiv.org/html/2606.14779v1


- APEX4（arXiv:2606.08761v1；Status: Experimental）：证据绑定 A100-40G、RTX 3090、A40、L40S，LLaMA-2/3、Qwen2.5，WikiText-2/zero-shot/kernel/vLLM tests，batch sweep 至 256；不披露 external request concurrency 或 production SLO，也不证明所有 GPU 代际都应采用纯 W4A4。https://arxiv.org/html/2606.08761v1

- HiKV（arXiv:2607.22389v1；Status: Experimental）：https://arxiv.org/html/2607.22389v1
  - 证据边界：支持四个披露模型/任务、`<=1%` paper calibration 与 modeled TSMC 16nm accelerator 下的 token×element hierarchical selection；不证明 commercial GPU、生产并发/SLO 或 exact-attention 下的等效收益。

- KARAT（retrieval-sparse attention 的 PNM placement；Status: Experimental）: https://arxiv.org/abs/2608.03555
- PLoRA（CXL pooled memory + near-data multi-LoRA serving；Status: Experimental）: https://arxiv.org/abs/2608.05483

- Evidence boundary：MI455X capacity case 只验证“先扣固定成本，再比较动态容量”的推导；它不是本章的
  长期硬件假设，也不承担通用性能结论。

Primary-source 校验入口：

- FlashAttention: https://arxiv.org/abs/2205.14135
- FlashAttention-3: https://arxiv.org/abs/2407.08608
- ShadowKV: https://arxiv.org/abs/2410.21465
- PagedAttention / vLLM: https://arxiv.org/abs/2309.06180
- Hugging Face, "Hugging Face on AMD Instinct MI455X: First Transformers Results": https://huggingface.co/blog/badaoui/transformers-on-amd-mi455
- AMD Instinct MI455X official specifications: https://www.amd.com/en/products/accelerators/instinct/mi400/mi455x.html
- NVIDIA Vera Rubin platform announcement（版本化 POD co-design evidence）:
  https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer
- vLLM incremental MoE expert offloading PR #37190（Status: Experimental / open PR）:
  https://github.com/vllm-project/vllm/pull/37190

后续定稿时，任何具体 GPU 性能倍数、显存容量、模型规模和成本数字都必须重新查官方规格或论文来源。

- FlashAccel（persistent near-memory HBF co-design；Status: Experimental；端到端结果来自模拟器而非 fabricated hardware）：
  https://arxiv.org/abs/2607.10186v1
- PagedWeight（bit-plane weight pages、desired/committed precision 与 KV pressure；Status: Experimental）:
  https://arxiv.org/abs/2607.16184v1

### Daily integration evidence trace

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24506: `arXiv:2606.24506v1`; exact-v1 URL=`https://arxiv.org/html/2606.24506v1`; Method=`https://arxiv.org/html/2606.24506v1 — §3 CrossPool Design; KV Planner; Layer-wise Scheduler; Control Lowering`; Evaluation=`https://arxiv.org/html/2606.24506v1 — §5 Experiments; Context Scalability; Overall Performance`; Non-proof=`证据聚焦冷模型、低并发与给定 context/model mix；热点突发、跨租户 isolation、模型装载故障和高并发下 shared-pool contention 未证明，应能回退 dedicated allocation。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25519**：Primary `arXiv:2606.25519v1`；Method `https://arxiv.org/html/2606.25519v1 — §3 Experimental Setup; 5 Quantization Inflates Reasoning Tokens; 6 Anatomy`；Evaluation `https://arxiv.org/html/2606.25519v1 — §D Additional evaluation details; D.1 Benchmarks and evaluation protocol`；未证明边界 `https://arxiv.org/html/2606.25519v1 — §7 Can We Reduce Reasoning-Token Inflation; D.2 Model details`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-26488**：Primary `arXiv:2606.26488v1`；Method `https://arxiv.org/html/2606.26488v1 — §Compression of recursive reasoners across precision, pruning, distillation and attention variants`；Evaluation `https://arxiv.org/html/2606.26488v1 — §Three tasks and two recursive architectures; local vs puzzle-exact accuracy`；未证明边界 `https://arxiv.org/html/2606.26488v1 — §Edge recursive models only; token-level preservation does not imply global-reasoning preservation`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-23001:start -->
- `SF-2026-ARXIV-2606-23001` — Daily `2026-06-23`；primary `arXiv:2606.23001v1`；Books review `books-review:SF-2026-ARXIV-2606-23001`。

  **已吸收的语义增量：** EnerInfer: Energy-Aware On-Device LLM Inference 的 exact-v1 机制为：To address these challenges, we propose EnerInfer, the first on-device LLM inference framework that jointly manages energy efficiency, throughput, and thermal comfort for LLM workloads. 因此 把设备频率、功耗/温度估计、QoE 和模型/backend identity 联合验收。
<!-- daily-books-trace:SF-2026-ARXIV-2606-23001:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-08761:start -->
- `SF-2026-ARXIV-2606-08761` — Daily `2026-06-08`；primary `arXiv:2606.08761v1`；Books review `books-review:SF-2026-ARXIV-2606-08761`。

  **已吸收的语义增量：** APEX4 把 W4A4 的瓶颈定位到同一 SM 内 Tensor Core 与 CUDA Core 的 compute imbalance，并用 kernel mapping 避免 mixed-precision fallback。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08761:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-11718:start -->
- `SF-2026-ARXIV-2606-11718` — Daily `2026-06-11`；primary `arXiv:2606.11718v1`；Books review `books-review:SF-2026-ARXIV-2606-11718`。

  **已吸收的语义增量：** Chiplet GPU 的 GEMM locality 需要让 chiplet-local tiles 在 global address space 连续，使 page-granularity placement 与 CTA affinity 一致。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11718:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-12556:start -->
- `SF-2026-ARXIV-2606-12556` — Daily `2026-06-12`；primary `arXiv:2606.12556v1`；Books review `books-review:SF-2026-ARXIV-2606-12556`。

  **已吸收的语义增量：** 长 context state 可跨 GPU/host/CXL-hybrid/NVMe 构成 byte-addressable tier，并利用 model-weight/prefix access 可预测性做 multi-tier DMA prefetch。
<!-- daily-books-trace:SF-2026-ARXIV-2606-12556:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14779:start -->
- `SF-2026-ARXIV-2606-14779` — Daily `2026-06-11`；primary `arXiv:2606.14779v1`；Books review `books-review:SF-2026-ARXIV-2606-14779`。

  **已吸收的语义增量：** KV offload 不应串行穿过单 host/SSD；应把多 DRAM/SSD 汇成 bandwidth-weighted pool，并以 user-space SPDK bypass filesystem。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14779:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15453:start -->
- `SF-2026-ARXIV-2606-15453` — Daily `2026-06-14`；primary `arXiv:2606.15453v1`；Books review `books-review:SF-2026-ARXIV-2606-15453`。

  **已吸收的语义增量：** MoE expert staging 可利用跨层与相邻 token 的 activation correlation 预取，并保持原 router 决策不变。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15453:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15789:start -->
- `SF-2026-ARXIV-2606-15789` — Daily `2026-06-15`；primary `arXiv:2606.15789v1`；Books review `books-review:SF-2026-ARXIV-2606-15789`。

  **已吸收的语义增量：** lossless weight compression要让tile-level ANS decode与GEMM tiling/weight residency联合调度，bit-exact减存储但新增decode bandwidth与kernel state
<!-- daily-books-trace:SF-2026-ARXIV-2606-15789:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-22283:start -->
- `SF-2026-ARXIV-2606-22283` — Daily `2026-06-21`；primary `arXiv:2606.22283v1`；Books review `books-review:SF-2026-ARXIV-2606-22283`。

  **已吸收的语义增量：** 对 ANE 的 datapath、roofline、compiler/on-disk format、weight compression、driver/firmware command protocol建立 measured/decompile-derived/predicted 三类 claim，并区分 direct private route 与 Core ML supported path。
<!-- daily-books-trace:SF-2026-ARXIV-2606-22283:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-10186:start -->
- `SF-2026-ARXIV-2607-10186` — Daily `2026-07-12`；primary `arXiv:2607.10186v1`；Books review `books-review:SF-2026-ARXIV-2607-10186`。

  **已吸收的语义增量：** 新增证据边界：Co-design an HBF stack and GPU attachment, distribute small SRAM buffers close to flash planes, map weights and KV into layouts that expose plane-level parallelism, prefetch future pages without stalling dependent kernels, and use an HBF-aware storage/programming layer to coordinate persistent and HBM/SRAM state. Capacity permits larger SLO-bounded batches; bandwidth and page latency remain the limiting constraints. 该 delta 已进入 `books/part-05-inference-system/54-gpu-memory.md#L262`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-10186:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16184:start -->
- `SF-2026-ARXIV-2607-16184` — Daily `2026-07-20`；primary `arXiv:2607.16184v1`；Books review `books-review:SF-2026-ARXIV-2607-16184`。

  **已吸收的语义增量：** 新增证据边界：Weights and KV compete for the same HBM budget, so MoE weight precision can become mutable runtime state. A safe page table must commit lower precision before freeing pages and restore pages before committing higher precision; planner identity and per-request quality policy become part of serving correctness. 该 delta 已进入 `books/part-05-inference-system/54-gpu-memory.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16184:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-22389:start -->
- `SF-2026-ARXIV-2607-22389` — Daily `2026-07-27`；primary `arXiv:2607.22389v1`；Books review `books-review:SF-2026-ARXIV-2607-22389`。

  **已吸收的语义增量：** 新增证据边界：Hierarchical token and element selection exposes intra-token vector fetch as a second KV bandwidth floor and co-designs ranking state with a reconfigurable sorter. 该 delta 已进入 `books/part-05-inference-system/54-gpu-memory.md#L188`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-22389:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-03555:start -->
- `SF-2026-ARXIV-2608-03555` — Daily `2026-08-05`；primary `arXiv:2608.03555v1`；Books review `books-review:SF-2026-ARXIV-2608-03555`。

  **已吸收的语义增量：** KARAT 将 retrieval sparse attention 的 KV/index 工作放到 PNM，并用 microbatch、重平衡和 configuration search 协调 GPU 与近存计算。作者在三种模型与 agent traces 上报告吞吐/TDP，但收益依赖 PNM 设备和模拟/原型合同，不能外推到普通 GPU fleet。
<!-- daily-books-trace:SF-2026-ARXIV-2608-03555:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-05483:start -->
- `SF-2026-ARXIV-2608-05483` — Daily `2026-08-07`；primary `arXiv:2608.05483v1`；Books review `books-review:SF-2026-ARXIV-2608-05483`。

  **已吸收的语义增量：** PLoRA 用 CXL pooled memory 与 near-data processing 承担多 LoRA 状态，把单 GPU 显存约束转成池化容量与传输/计算协同。系统管理器和模拟器由真实硬件校准，但主要结论仍受 H100 与四设备配置约束。
<!-- daily-books-trace:SF-2026-ARXIV-2608-05483:end -->

- `SF-2026-ARXIV-2512-24637`：[exact v1](https://arxiv.org/html/2512.24637v1) §5 access templates、§6 scheduler timeline/driver eviction/双 CE、§7 evaluation。采用 scheduler 到 memory manager 的真实 working-set 与 page-ready 依赖；RTX5080 16GB 消费级显存不沿用原文 HBM 称呼，33.6–57.9×是相对 UM thrashing 的受限对照，不是生产 serving 或任意 CXL 性能保证。必要证据与实际 Capacity/Placement→新增段落→层级管理权及末注已 root 非作者审阅，写后通过；未运行代码或复现实验。

- `SF-2026-ARXIV-2602-03495`：[DALI exact v1](https://arxiv.org/html/2602.03495v1) §3–6/A1–3；采用 CPU 直接执行与 GPU 搬运/执行联合规划、仅对计划 GPU 高工作量专家预取的边界。作者 EPYC7532/RTX3090/PCIe4、三 MoE 模型与有限 batch 证据不提供跨设备或生产 SLO 保证；Eq9 容量约束在 Alg1 未显式体现，Alg2 evict TopK 与 prose 低 score 描述冲突，不授伪码正确性。必要原源与具体差异已 root 非作者核，root 实际写后复核通过，日级 Gate 待验；未核代码或复现实验。

- `SF-2026-ARXIV-2601-06562` — Daily `2026-01-14`；[Mosaic exact-v1](https://arxiv.org/html/2601.06562v1) §3、§4.2–4.5、§5.1–5.3。原7分；仅采用mask/tokens参数化的全loop alias/lifetime/barrier资格→动态峰chunk→VMM逻辑/物理分账。RTX3090-24GB/A10040GB、LLaDA8B/Dream7B/LLaDA-MoE，dummy-input容量及单step延迟不授语义长context或requestSLO；累积消融同时更换inplace算子，不授单因果/所有shape最优，precision/并发/完整质量预算Not Disclosed。未核代码/复现；root必要原源→owner独立通过，实际两段/邻接及末注已 root 非作者写后通过；日级Gate未授。

- `SF-2026-ARXIV-2602-15379` — Daily `2026-02-19`；[FlashMem exact-v1](https://arxiv.org/html/2602.15379v1) §3.1–3.2/4.1/5.2及必要Table7。2+1+2=5，weight load/texture lifetime/fusion插入点冷启动联排具体差额受影响深入；static profile/order、150s feasible非全面optimal、常驻与peak总量/平均非peak、warmstart反側/功耗/UNet非完整pipeline边界近正文。root必要原源/actual owner PRE通过；root实际正文/完整邻接及末注非作者POST通过，窄锁释放。未核代码或复现，不授servingSLO。

- `SF-2026-ARXIV-2602-17119` — Daily `2026-02-21`；[Canon exact-v1](https://arxiv.org/html/2602.17119v1) §2–2.2/4.1.1/5/6.1–6.5；2+2+2=6，row-window FSM 与有效 scratch 容量差额深入。仅受限 ASIC 分支，综合/模拟不是 GPU 或实机部署；最慢行、buffer/control/带宽成本、dense 反侧及面积/预处理边界近正文。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接及末注已顺读，非作者POST通过，窄锁释放；未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-18568` — Daily `2026-02-25`；[exact-v1](https://arxiv.org/html/2602.18568v1) §III/VI/VII/IX。采用固定 interface 下容量参数化与 batch/length 可行域的窄硬件分支；每 GB 成本、activation broadcast、异精度协议、模拟而非实机及 commodity HBM 回退近正文。不采用整机宣传倍数或全模型数值质量保证。root 必要原源与实际 owner PRE 通过并授自身窄锁；作者实际顺读正文、完整邻接及自身末注；root 非作者 actual POST 通过，窄锁释放。未核实现或复现实验，非日级验收。

- `SF-2026-ARXIV-2601-12298` — Daily `2026-01-22`增量；[CD-PIM exact-v1](https://arxiv.org/html/2601.12298v1) §III–IV。2+2+3=7；只采用四 pseudo-banks 的两PIM/两processor模式与K/V访问布局，保留阶段依赖、PIM并行资源折半、phase/batch/length与模拟/综合边界；不采用实机、INT8质量或生产调度保证。root实际必要原源及owner PRE通过并授窄锁；作者实际正文/完整邻接/末注顺读，root非作者actual POST通过，窄锁释放。未核实现或复现实验，不授日级验收。

- `SF-2026-ARXIV-2603-09216` — Daily `2026-03-12`补查；[PIM-SHERPA exact-v1](https://arxiv.org/html/2603.09216v1) §2.4、§3–7；2+2+2=6，cache属性与命令触发不同于layout、软件staging的具体差额深入。CMA约1GB装不下完整BF16模型，时间dummy、功能cacheable真权重、decode仿真分账；容量节省只相对双权重，FACIL-O非实际属性保证，短输入、高FLOP/B和线程争用反侧及copy费用近正文。root实际必要Source、原日期字段与逐字PRE通过并写入两段；非writer supplement_20260312 实际顺读570–619完整邻接、新正文及本人末注并回对必要原证，POST通过，锁释放。未核artifact、复现、真实LPDDR-PIM功能/质量或完整SLO，不授日级验收。

- `SF-2026-ARXIV-2603-17803` — [Swarm exact-v1](https://arxiv.org/html/2603.17803v1) §5–8/Eq8/T2–5，采用 coactivation 布局→激活 cluster union 减驻 DRAM→低副本度先分配/最小 bucket 选副本→pinned host 与 GPU 取回接口。Eq2/3/9 配方与质量等价/最优/完整费用不采用；默认10%/不同 selector、oracle 反侧与1SSD退路保留。未核代码或复现。

- `SF-2026-ARXIV-2603-21576` — [PRISM exact-v1](https://arxiv.org/html/2603.21576v1) III–VII；2+2+2=6，rank-only静态signature/online-query阵列接口差额深入。只采器件提案与Nd物理资源/固定bank分页分账；signed offset、JL排名保证、headline能耗/速度与普遍质量等价不采用。FDTD/文献参数、Qwen两模型有限软件评价、热控与host费用/128K反侧近正文；未核代码、复现或真实芯片/SLO。

- `SF-2026-ARXIV-2610-13328` — Daily2026-10-13；[DuoRate exact-v1](https://arxiv.org/html/2610.13328v1)§3/Props1–2、§4–5，2+1+2=5，为resident/read双账长期缺口进一步深入。保同正频率取消条件/pooled例外、大batch/短output；流量仅布局推算、prefixkernel未E2E，质量实验未实际分两相，不借format优势归全部allocation。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2610-13408` — Daily2026-10-13；[Ember exact-v1](https://arxiv.org/html/2610.13408v1)§3–6/7.1/7.4/7.6–7.8/8，2+2+2=6，mapped-default与counter不可见resident冷度具体gap深入。adaptive需UVMmodule、static需appcalls；保误驱逐/重迁、managed-only、stablehot/static与单scan/mapped反侧、LLMnone>3tok/s和非完整请求口径。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- Daily2026-05-09补May08：2605.05639v1§4–8，6分必要Source R10通过；只采vertical capacity/compute分域、非对称K/V布局与全迁移费用，保K8V4不可逆、层顺序/阈值/negative-reuse驱逐矛盾及模拟非实芯/排队膝点非P99。未核实现或复现；唯一INFER-GPU-MEMORY。

- [TRAPTI exact-v1](https://arxiv.org/html/2604.06955v1) III-A/B Eq1–5、IV-A/B/TableI；5分标准审阅后为片上bank执行缺口进一步深入，仅采用固定schedule/live-set到SRAM bank packing/gating与物理映射边界，不采两模型仿真能耗比的普适因果或真实硬件/SLO；必要证据、逐字正文与实际写后独立复核通过，未核代码或复现。<!-- source-family:SF-2026-ARXIV-2604-06955 -->

- `SF-2025-ARXIV-2509-03054` — root，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.03054v1)必要目标/三算法陈述/存储与限制，及[v3已知bit-length纠错](https://arxiv.org/html/2509.03054v3#S4.SS1)§3.1–3.2/4.1/4.2.1/5，2+1+2=5，实际受影响域深入。仅sign/index/scale完整格式与BF16模拟的容量输入，64weights算例为条件布局，不抄原row/block口径或DQ配方；保CPU/GPU预算混杂、MSE非任务质量/反退与全费，不采1.007bit、完整DP最优、低bit实装或端到端加速。未核全证明/AppG/像素/代码/复现。Boyle本日22已实际必要纠错Source/唯一INFER-GPU-MEMORY具体gap与原单段PRE通过；root按当前完整两侧协调并保存一自然段/独立marker/本人注，非writer实际POST待Boyle，不预日级。

- `SF-2026-ARXIV-2610-05748` — [exact-v1](https://arxiv.org/html/2610.05748v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2–5/T1–2/4.3–4.4/5.4–5.6必要层，step内backing/snapshot/TP union与边界reback，保均值SLO、TPOT反侧、70BTP4对step-level无tuning吞吐增益及质量未证。reader2 R2-12 Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2025-ARXIV-2509-08342` — primary `arXiv:2509.08342v1`；Method=`§3.1–3.4 / Eq3–11 / Algorithm1`；Evaluation=`§4.1–4.4 / Table1–3`；Non-proof=`完整expert切分/重组等价性未披露，经验概率/连续近似与局部预算不保证整数可行或全局最优；5000token且idle重配不等零全费；Qwen16bit与Mixtral4/2bit不混，长度/batch/concurrency/SLO及质量对照未闭，消融对照共变，TPOT/TTFT文字冲突保留`；Carson作者与Zeno必要Source/正式6分、逐字PRE71已通过，root当前完整两侧精确授权已实际保存原一段/独立marker/本人注；Zeno74实际非writer完整新增/完整两侧/本人注/限定差额POST通过、生效释放，未核实现或复现，不授DAY。

- `SF-2025-ARXIV-2509-08542` — Carson，Daily2025-09-12补Sep11；[exact-v1](https://arxiv.org/html/2509.08542v1)II–VI/TI–III必要。2+2+2=6，仅读访问restore/每地址最坏间隔与retention共同决定显式刷新资格；保dense causal读取支持、暂停/prefill/多batch、局部traffic非整机、post-layout模拟非制造实测、原单位冲突/质量反侧与全部读写/搬移/刷新费。未核全部电路像素/版图实现或复现；Zeno111必要Source/正式分/具体gap已通过，113逐字PRE通过，root新授本指定原一段/独立marker/本人注已真实保存，Zeno120一次实际完整新增/完整直接两侧/本人注/限定diff nonwriter POST通过，第14整合生效释放，不预DAY。

- `SF-2025-ARXIV-2509-09505` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.09505v1)§3–6/Alg1–2/T3–7/A5/A10–11/T10及14–17必要域，Zeno167首Source/Carson R111一次必要采用，正式2+2+2=6，唯一Ch54。仅MX payload/scale分存、加载repack及专门SRAM正/转置view接口；保cast/rotation/完整图质量、E6M5与E4M3不同人口、batch/TPS/TTFT反侧和全费，不授任意GPU免费转置、全局Pareto、无损或生产SLO。未核RTL/代码/芯片或复现；Zeno174原三项PRE/root本次fresh新授已过，作者按R111原稿真实保存，Zeno180唯一actual完整非writer POST通过，I35生效/窄位释放，未DAY。

- `SF-2025-ARXIV-2510-02099` — Hilbert，Daily2025-10-04补Oct03BJT；[ReRAM DA exact-v1](https://arxiv.org/html/2510.02099v1)R347唯一首次必要II–V/E1/TI及F7/8/F9位宽区域一次采用，作者仅III-C/读出caption/TI与九项范围反侧直核，2+2+2=6。Ch49保通用LUT执行/摊销owner，本处仅二值ReRAM物理表示/cells-感测-读出与全die成本差额；保第三组11位不足一般INT8、末端加宽非修复、56倍cells非总面积下降、预写分母未齐、binary sense非无模拟及全部费，不采完整mapping/精确倍率、实芯或LLM服务保证。未核其它图像素/netlist/PDK/旧器件全文或复现；整体PRE/真实SAVE/selfread/唯一POST只本日canonical实际层，本注不预签。

- SF-2025-ARXIV-2510-16418 — Socrates，Daily2025-10-22补Oct21；exact-v1 III/IV含TablesII–IV必要，2+1+2=5，频率选择有损activation→传输/重建gap深入。保第一层/序列×hidden具体选择、complex共轭实重建未闭、任务非数值无损、逐数据选ratio/专用FFT与链路模拟混杂及全费，不采32×普遍/E2E/隐私，未核code/复现。整体PRE/SAVE/完整自读/solePOST只本日canonical实际层。

- `SF-2025-ARXIV-2510-21048`：Daily2025-10-28补Oct27；exact-v1§3/4.1/6必要、2+2+2=6，R14受限Evidence通过。仅CPU生命周期→allocator segment峰值与真实GPU映射资格，保singleGPU/容器/workspace差额与全部分析费；MCP不是已部署节约，未核实现/复现。完整PRE/SAVE/全自读/solePOST仅本日实际层。


- `SF-2026-ARXIV-2610-34721` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.34721v1) §3–5/6.1/6.3–4/9+A与6.9直接边界，首次独立必要/准入6/date通过，author仅§3–4/actualowner核拟采。只logical-v-physicalcache使copytiming不写routingsemantic，保原TopK已变/fixednumerics、n仅限prefetch新增/Part2demand不受同cap、slotcopywait/cancel/sequencewarmreset。Engine/harness expertset75–92%且exact本也数值差，CI半宽3.2–4.8，未显著不授等价；OLMoE驻留压力模拟、bf16单4090/12TFwindows三轮排prompt，77greedy输出自有长度，50%HumanEval/Qwen3.6freegen反转、operatingpoint见benchmark后选/自重实现，不授无损/SLO。暖集/驻留/预测/全部传输费用保，不采§7blockspec，未核代码/复现。root授prefetch流程后两段/note，真实SAVE/POST以后到记录为准。

- `SF-2025-ARXIV-2510-27583` — Laplace，Daily2025-11-04补Nov03；[exact-v1 PDF](https://arxiv.org/pdf/2510.27583v1) pp1–10/§2.3 Table2及§3–5反侧，2+1+2=5，具体gap深入。仅boost-v-sustained clock分母与观测/理想算力分账，保shape/library/频率与memorykernel/互连/runtime非配对、全费，不采品牌排序、单一软件/功耗归因或生产净速。未核图像素/源代码/复现；必要/actualgap与全文PRE、实际SAVE/完整自读/sole actualPOST只据本日canonical真实后到，不预签。

- `SF-2026-ARXIV-2611-02401` — Daily2026-11-04（Nov03BJT）；[exact-v1](https://arxiv.org/html/2611.02401v1)，2+2+2=6。root R220首次必要/合法日期/actualowner与完整窄稿复用，作者不重Methods。仅PUD lookahead线性拆分+低精度delta与资源布局条件，保真实后态RMS尺度/两次GEMV不自动省算术、模型误差与终端质量分验及全费；模拟block-only“end-to-end”排prefill/head/sampling，不授实机、CUDA或服务SLO。未核电路全附件/代码/复现，作者按授权真实SAVE并完整新增/两肩/本人注自读，actualPOST以后到root记录为准。

- `SF-2025-ARXIV-2511-03944` — Turing，Daily2025-11-08补Nov07；exact-v1题名From Minutes to Seconds，§3.1/4–6/8必要，2+2+2=6；不倒灌current-v2。只采经济点与capacity/bandwidth/latency可行集分责，保M/D/1/tail近似、理想频率缓存/单租户、离散ties/图流量口径限制与全费；不采唯一最优recipe、秒级实测/硬件采购TCO，未核全部器件/ECC、图像素/代码或复现。必要/PRE/SAVE/自读/solePOST据本日canonical真实层。

- `SF-2025-ARXIV-2511-00321` — Sagan，Daily2025-11-05补Nov04BJT；exact-v1 §2.1–2.2/T1、§3/Alg1全12行、§4/T2–3必要，2+2+2=6，仅selector+attention近存/requestDP重分布/GPUsteady partialmerge差额深入。保稀疏非dense、固定decodepayload非全链常量、映射/同步recipe未闭、cycle-sim非实硅、batch/功耗/估价与反退及全费；不采1M真实质量、最优比例/无通信或普遍TCO/SLO。图只caption/text，未核RTL/设备/代码或复现；完整PRE/真实SAVE/fullselfread/同sole实际POST仅本日后到层，不预签。

- `SF-2026-ARXIV-2611-04253` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04253v1)，2+2+2=6；sole S78必要/S79完整PRE；仅PBO逻辑物理分责/eligible filecache exclusive ownership与CPU另页重建，保消费前zero/fence、布局/THP/TBT反侧、dirty/重读费、NVIDIA loading tag、init排除/扣pagecache/mean非SLO；未跟currentv2。作者已亲读实际完整双肩接受，窄SAVE后完整自读；sole actualPOST以本日后到真实记录为准，未核代码/运行或复现，不预I/DAY。

- `SF-2026-ARXIV-2611-04144` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04144v1)，2+2+2=6；root R60 exactv1 IV/V必要与完整PRE；只readonly-weight HBF/mutable LPDDR分工，保AIConfigurator架构模拟/TDP非实测、粗粒度/误预取/longprefill反退、功热/endurance/controller未建模与全费；作者实际亲读完整双肩后接受、窄SAVE并fullselfread，sole实际POST按本日后到记录，不预I/DAY；未核代码或复现。

- `SF-2025-ARXIV-2511-13061` — Popper，Daily2025-11-19补Nov18BJT；MACKO exact-v1 §3–7实际标准，事前2+1+2=5。仅有限row-delta＋零padding/warp前缀和消费的物理表示gap深入；保独立非零假设、20%更大更慢/95%Sputnik反超、同pruned矩阵不代原模型质量、FP16/RTX4090空prompt100token人口与全费，未核代码/复现，不授逐bit/生产净速。完整PRE、真实SAVE/fullselfread与same sole实际POST仅本日canonical真实后到层，不预签。

- `SF-2025-ARXIV-2511-12286` — Popper，Daily2025-11-19补Nov18；exact-v1 S3–5/S7/TII/III、受限decode层与官方NVIDIA H100规格对应，事前2+2+2=6/R366，Mill R369完整架构标准/具名配置反侧。只logic/DRAM异工艺chiplet与tensor-lifetime映射/消费差额深入；保module64-v-16chips、功耗乘数与GPU容量/带宽/功率/稀疏口径冲突，不选一配置补实装；shape序列校验/合成缩放非数值质量/实硅，GPU-prefill仅建议非handoff，长输入/大batch/通信反退与全费保。未全图/RTL/模拟器代码或运行，不授精确能耗/净排名/报价或线上SLO；完整PRE/真实SAVE/fullselfread/同sole实际POST以后到事实，不预签。

- `SF-2025-ARXIV-2511-12349` — Popper，Daily2025-11-19补Nov18；exact-v1 S3/S4/S5/S6.1–4/S8/原式，最小接口两次即停后当前2+1+2=5/R392，Mill R393完整标准。只同host memory/IO口的salvage路径与页放置消费差额深入，保IO优先/额外memory与port、Eq3量纲归一未明/firsttouch页比例非流量保证、运行中迁移future；12core仿真/15普通负载不授LLM/GPU DMA，bc错split慢67%/低需求无益与全费近文。未全图像素/模拟器或模型运行，不授精确optimal/无损IO/实卡dropin或生产SLO；完整PRE/真实SAVE/fullselfread/同sole实际POST以后到事实，不预签。

- `SF-2026-ARXIV-2611-13413`：Daily2026-11-12，2+2+2=6；R40标准及root实际§4–7，只有per-layer预取deadline/争用差额深入。保先验索引条件、sequential stalls/参数可识别性、same-path与unmodified基线分开、exact/lossy分支与全费、单节点/硬件与会话边界，不采普遍权重offload或SLO；未核代码/复现。

- `SF-2025-DOI-MATH13233754` — Daily2025-11-24补Nov23；出版方初始VOR角色的19页PDF，§5.1～5.2/§6.1～6.2、T1/3/F4/5必要；2+1+2=5，预测直接省neuron计算与只作prefetch提示的具体gap深入。仅ReLU稀疏模型的CPU/GPU分工/近似质量边界，保两任务AC -3.0/-3.9pp、INT8全GPU反侧、作者扩展baseline与首token后分母及全部费用；不授无损、4.07x通用加速、代码实装或完整SLO。未核artifact/复现；same sole完整PRE、writer实际SAVE/自读和实际POST仅按本日canonical后到事实，不预签日级。

- `SF-2025-ARXIV-2511-18692` — Daily2025-11-26补Nov25；exact-v1§3–5及直接质量反侧，2+2+2=6，仅neuron选择/flash连续读取具体gap深入。保Nano8GB/GoldP31、AGX32GB/990Pro、五逐帧VLM、共TEAL层稀疏/独立25视频校准、30次与不混CI/std；质量另机测，I/O倍率/插值非端到端无损、selection约400ms/模型、未overlap与更多cache反退及全费。不授任意LLM/SSD或生产SLO，未核代码/复现；same sole完整PRE/实际POST仅按本日后到事实。

- `SF-2025-ARXIV-2511-20172` — Daily2025-11-27补Nov26，exact-v1 §3–7/8，2+2+2=6，仅非coherent一写多读、path-specific可见性与fragmented transfer差额深入；保RC瓶颈、cache-populate与预置hit区分、低可靠RPC和所有映射/池费，不采7.35×普适/拓扑免验/透明一致性。未核代码/实机复现；PRE与实际POST见本日记录。

- `SF-2025-ARXIV-2512-00059` — Daily2025-12-03补Dec02；exact-v1III–VI/表I–III，2+1+2=5，R38设计反侧深入，仅FP-CiM alignment/adder拓扑-v同bit故障放大gap。保固定位置singlebit/非真实辐照、stageBER分母/NaN排除、A100模拟/120MMLU/Qwen身份混称、单adder49×非通用、外围成本未匹配；不采无错/实硅/生产SLO，未核图像素/代码复现。PRE/SAVE/POST以后到实际记录。

- `SF-2026-ARXIV-2607-08407` — 2026-07-11 omission supplement / 2607.08407v1：R52标准必要；delay-line BDP/同步不可变weights非光互连或随机HBM，72.1%正文/约70%abstract各保口径，不混后版75%；功耗估算非部署，保再生/FEC/KV全费。

- `SF-2025-ARXIV-2512-01357` — Daily2025-12-03补Dec02；exact-v1§3–5/Alg1–2/表与评价，2+2+2=6/sole R18，tensor身份-vpool与GPUaffinity具体gap深入。保TryPacking反例/缺几何约束、L40/4090异人口、CPUcachehit假设、Decode/低locality反退/RPC16.3ms及全费；不采全局最优/通用分页断言，未核实现复现，PRE/SAVE/POST以后到实际记录。

- `SF-2026-ARXIV-2607-10183` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §4–5标准必要及static-residency-v-transient-promotion/CPUcompute差额深入。保tensor/backend切换、activation/weight共享PCIe、route后expert/temporary lifetime与15%/5TPOT局部重排费；consumer3060/4090/INT4等batch1/2048+128、baseline支持差/温限和全部profile转换费，不授全DP最优、并发SLO或质量等价。未核代码/复现；真实PRE/SAVE/selfread/sole POST以后到本日canonical计。

- `SF-2025-ARXIV-2512-01541` — Daily2025-12-03补Dec02；exact-v1 III–VII/IX，2+2+2=6/sole R211；仅row请求-v内部时序/CApin-v通道封装差额深入。保4KB/32→36新channel、模拟三BF16模型/局部7nm综合、finegrain反侧/面积分母未闭与全费；未核RTL/硬件复现，不授HBM兼容/真实净速，实际POST以后到记录。

- `SF-2025-ARXIV-2512-04476` — Daily2025-12-06补Dec05；R25 exact-v1§3–5/Alg1/T1–3有效标准必要层完整消费复用，2+2+2=6；仅prefill-once placement/冷expert离线bitartifact→固定decode消费者gap深入。保1/2/3/4bit多副本、restrictedprefix非全局最优、Ramulator模拟非实硅、8x7质量/8x22速度人口不拼、2bit反退与全费；不补图像素/完整并发实现或复现。完整PRE/实际SAVE/selfread/sole POST以后到层。


<!-- daily-20260621:infer-gpu-memory:start -->
#### ANE claim provenance 的来源边界

- `SF-2026-ARXIV-2606-22283` — primary `arXiv:2606.22283v1`；exact-v1 URL=`https://arxiv.org/html/2606.22283v1`；Method=`https://arxiv.org/html/2606.22283v1 — §Part II Reaching the ANE — Software stack; Dispatching without Core ML; §Part VI The Silicon — Datapath and MAC geometry; §Part VII The Toolchain and Encoding; §Part VIII System Internals`；Evaluation=`https://arxiv.org/html/2606.22283v1 — §Part III Performance and Fit — Roofline; Power and efficiency; Across the chip family; Appendix A Operation-by-device matrix; Appendix E Provenance`；Non-proof=`https://arxiv.org/html/2606.22283v1 — §Part V Practice — Pitfalls and limits; §Methodology; §Open questions; §Introduction — direct route is undocumented, unsupported and version-fragile`。
<!-- daily-20260621:infer-gpu-memory:end -->

- `SF-2026-ARXIV-2611-17824` — Daily2026-11-17窗Nov16，exactv1§3–6/A2/B1–2/C1–3必要，2+2+2=6；仅共同GPU-buffer端点/phase联合path-shape-placement差额深入。保achievedload人口/外部pressurestate与固定phase-map、rank-local-v-slowest-rank、DeepSpeed额外payload与小random模型身份、标量chargeback非新run及全费；不授全自动tail-safe生产SLO、完整训练状态迁移或普遍GDS反退。未核源码/复现；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。

- `SF-2026-ARXIV-2611-21288`，Daily2026-11-18窗Nov17；exact-v1§2.4/3–5/6.1–6.8必要，2+2+2=6，仅GPU长RTT同slot完成代际/同fill接管差额深入。保systemfence/L1bypass及inflightguard、batchpoll仍需锁/warpresidency、SYS拓扑/三重复/matchinflight、不同SM指标、C1-vbatchRTT与BFS/vectoradd反退、DRAM饥饿、无LLM质量/应用BaM或多client保证；不授zeroCPU全流程/全局liveness，未核代码/复现。主S4.SS3已实际HTML ID确认，PRE/SAVE/POST依本日事实。
- SF-2025-ARXIV-2512-12990（Experimental）：[exact-v1](https://arxiv.org/html/2512.12990v1) §2.1–4.3/T1、§5–7、Fig5/8/9，§260/R405必要标准复用；仅区分权重位片驻留、按需精度及Prefill→Decode热状态。保低位scale和critical miss兜底未齐、DeepSeek MAT42 PPL10.18不敌独立2bit的9.46、Fig8非单调、Fig9部分质量下降、前十步例外与全费。系统参数和局部归一Decode倍率非确认实机整请求能耗；未核代码、芯片或复现。
- `SF-2025-ARXIV-2512-16056` — Daily2025-12-20补Dec19；2+2+2=6，R106 exact-v1 §3.1/3.3–4/5–6。仅单次调用的多路径拆块与 completion 集合、直接优先/回退；保8 H20/PCIe5/NVSwitch、小<约10MB反侧、1GB 245/53只是拷贝、NUMA与TTFT/sleep各人口及全费，不采所有runtime可替或净SLO。
- SF-2025-ARXIV-2512-12106（Experimental）：[exact-v1](https://arxiv.org/html/2512.12106v1)，§III/IV TI–II与F4–6、§V–VI；原P6见§66/R100，R459。只模型约束下的候选点与仿真/产品分责，F6极值分开；HBM2E和HBM3各口径、厂商未披能源/时延，未核硅或LLM运行。
