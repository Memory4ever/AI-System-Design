# 第49章 高性能 GPU 推理执行：以 TensorRT-LLM 为例

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-TENSORRT-LLM`
**Legacy Chapter:** Ch45
**Status:** 本版定稿

**Roadmap Intent:** 把模型语义转换为面向目标硬件的 execution plan、kernel、quantization 与 runtime。

## 本章要回答的问题

为什么有了 PyTorch/Hugging Face 还需要 TensorRT-LLM 这类推理优化栈？它优化的是模型语义，还是 GPU 上的执行计划？图优化、kernel fusion、量化、FlashAttention 这些技术在系统里分别处在什么层次？

本章的核心判断是：**TensorRT-LLM 这类系统要把模型资产变成目标 GPU 真能执行的计划。它可以改换计算次序、内核和数据布局；若为节省工作而改变了函数，还须单独验证模型质量。** 在 NVIDIA GPU 上，专用 kernels、quantization、KV management 与 runtime scheduling 共同决定交付成本。

第48章已经把 proposal、verification 与 token commit 分开：减少 target 调用只有在新增工作更便宜时才有意义。本章继续追问其中的执行费用——同一个已确定的模型计算，为什么换一种图、布局、kernel 或数值表示，成本就会不同？通用 PyTorch/Hugging Face 路径先保留模型表达和算子组合的灵活性，在模型频繁变化、算子较大或调用开销很小时仍是合理基线；专用计划值得引入，是因为目标硬件与高频 workload 足够稳定，可以用构建、校准和验证成本换取重复执行时的节省。

来看一次线性投影。假设同一请求在普通 Decode 中只投影一行，验证草稿时要一次投影四行，四行共用同一份权重。该算哪些位置、哪几个能提交，由第48章的规则决定；这里固定这四行，比较执行计划。若计划把四行合到一次矩阵乘中，可能复用权重；若它悄悄少算了第四行，就已经换了问题。即使四行都算了，量化若改变了目标 logits，原接受规则保住的也未必还是原高精度分布。

这里要分清两种许可。等价图变换、合法调度和数据搬运优化，目标是保持声明的模型与数值合同；量化、剪枝、近似缓存或跳算则可能改变函数，需要另外取得质量许可，不能仅因它们都进入 execution plan 就合称语义不变。下面先从图与状态解释哪些工作可移动或省去，再落到 GEMM、Attention 与量化的真实消费路径，最后把 build artifact 接回 runtime。非 GPU 的受限分支用于检验相同执行原则的边界，不表示 TensorRT-LLM 已实现那些硬件能力。

这里的 `stack` 很重要。当前官方文档覆盖的不只是离线构建计算图，也包括 runtime、in-flight batching、paged KV caching、quantization 以及多 GPU/多节点执行。把 TensorRT-LLM 固定理解成“先编译一个静态 engine”会低估它已经扩展出的 Serving 能力；但本章仍以 GPU execution optimization 为主线，避免写成版本功能目录。

## 从计算图开始

理解 TensorRT-LLM 可以先从计算图开始：模型不是一个黑盒函数，而是一张计算图。图里有算子、依赖、常量、临时 tensor 和 kernel launch。

朴素执行方式会产生很多额外开销：

- 多个小算子分别 launch kernel。
- 中间结果频繁写回 HBM 再读出。
- 常量表达式运行时重复计算。
- 独立算子没有被合理并行调度。

图优化的第一性原理是：数学结果不变的前提下，减少运行时不必要的计算、访存和调度开销。

拿第44章的一次 Decode 步做参照。假设两段相邻算子把中间张量写到 HBM，再由后一段读回；融合若能在片上保留这段结果，省的是一次中间写读和部分 launch，而不是免去整步的权重、历史 KV、结果写入或同步。若同一步换低精度，可能省掉部分权重字节，却会增加 scale 的读取、解码，甚至改变数值输出。短小或动态的形状、资源不足时，原来的分开执行仍可能更快、更容易确认正确。

首次顺读可沿[三种基本节省](#三类基础优化)与 [Linear 怎样成为 GEMM](#从-linear-语义到-gemm-执行)。比较[保留 Attention 配对](#flashattention-在这里的位置)和[改变数值表示](#量化为什么不自动带来加速)的入口两段后，沿[整图选择](#从局部选择到整图执行计划)、[执行计划的验收](#验证执行计划数值接口与状态分别负责)到[执行选择例子](#一个执行选择例子)与[小结](#小结)。某个算子究竟被带宽、数值表示还是布局限制时，再深入相应分支，不靠论文或 kernel 名推断实际节省。

不过，“结果不变”不能只按一张静态 tensor 图判断。在线执行还带有跨调用状态、有效位置、延迟和 buffer 复用次序；先把这些约束说清，后面的 fusion 或并行才有合法的对象。以下先扩展图的表达，再讨论等价候选与硬件选择，不能把表达能力本身当成执行收益。

### 计算图要保留状态、速率与资源生命周期

从整段训练图切到流式执行前，还要先定义层的状态与时间合同：把跨chunk的state显式传入传出，声明合法block倍数、输入输出rate、receptive field与lookahead latency，再比较整段和逐步求值。[SequenceLayers的受限接口](https://arxiv.org/html/2507.23292v1#S2)会先输出带invalid mask的等待位置，并在结尾输入invalid timesteps完成flush；这些位置不是可直接提交给下游的真实输出。等价测试还依赖padding、training/RNG与浮点tolerance，不能从shape相同推出任意chunk逐bit相同。显式state、buffer、mask和延迟传播增加组合与编译成本，动态clock或任意阻塞图不在该抽象支持内；不能把框架测试声称为本系统已运行验证。接口或时序不合时，保完整窗口、固定chunk与更显式的stream节点，不由一次forward合法批准在线状态兼容或吞吐收益。<!-- source-family:SF-2025-ARXIV-2507-23292 -->

单个算子已经融合，临时激活的峰值仍可能由多个中间张量的存活期重叠决定。[AutoChunk v1](https://arxiv.org/html/2401.10652v1#S3)从图上的峰值出发，沿依赖传播可合法切分的维度，选择能逐块执行并在出口重组的子图，再以动态规划和 beam search 在内存预算内比较方案。要把额外小算子的并行损失、出口拼接和仍需同时驻留的张量算进去；若没有合法维度或净收益不足，保留成熟融合算子与原执行计划。A100 上 PyTorch 的 GPT Prefill 与视觉、生成等非文本负载只支持所测临时激活取舍，不等于持久 KV 下降、在线 Decode 流水获益或 TensorRT 已实现该搜索。<!-- source-family:SF-2024-ARXIV-2401-10652 -->

固定tensor图便于选kernel，但动态路由与不等长序列还需要表达每条边实际流过多少数据，而不只保存一个最大shape。一个受限streaming分支把routing、显式memory访问、stream停止和symbolic shape带进tensor程序，使不同动态rate下的tiling、并行与time-multiplex成为可比较的schedule。[STeP的受限抽象](https://arxiv.org/html/2511.07776v1#S3)因此把动态语义暴露给规划，而非先padding成静态最大工作量后，再把较高利用率当作更少真实工作；这仍需合法的stream/memory协议，不能由一种IR可表达就宣布编译器已自动找到方案。

Schedule选择还要联合片上驻留与带宽：复用较少region可以减少memory，却可能降低HBM利用并变慢，动态tiling的速度与memory下降亦不是同一个比率。原trace驱动的cycle/roofline模拟和有限HDL校准不等真实全服务测量，有spill时某些traffic式也只给下界；自动优化pass与最优accelerator设计并未由此实现。Tracing、符号与依赖分析、候选schedule/容量搜索、编译及真实数值和端到端回归都计费；rate、形状、spill或硬件对应不合时，保留静态padding/固定schedule、成熟kernel和显式动态runtime，不由更少模拟周期批准任意模型、硬件或SLO提速。

<!-- source-family:SF-2025-ARXIV-2511-07776 -->

片上容量不足时，还可把本来要在多die复制的tensor分片流过计算者：联合切分input与weight，选择较小载荷移动，再按物理相邻路径安排计算与relay。[TEMP的受限wafer分支](https://arxiv.org/html/2512.14256v1#S5)用双向冗余一hop转发减轻长链尾部，增加的是通信、buffer与同步，不是高D2D带宽就能完全overlap；逻辑ring若映到非相邻die仍会多hop。流分片、混合并行与热点绕行应共同绑定实际topology、tensor布局/生命周期和可用link，再把DP/GA及surrogate给出的候选交真实数值/费用验收，不由搜索低估值认证全局最优。原ASTRA-sim/Ramulator与4×8die、FP16/FP32训练设定不是实芯收敛或GPU同功耗比较，1.69×对一组mapping不等对更强基线的1.20×。全部cost-model训练/profile、搜索、冗余流量/驻留、同步及独立数值/质量/热预算回归均计费；拓扑、尾链或净预算不合时，保传统tensor/data parallel、较简单physical mapping与已验kernel，不由少复制、模拟高利用率或局部故障曲线批准实硅净速和Serving SLO。<!-- source-family:SF-2025-ARXIV-2512-14256 -->

物理路由的资源也不能只按链路条数描述：在带消息color的scratchpad阵列上，同一PE同一color的本地产生、消费和过路转发可能占用同一个门；把过路wire当作免费绕行，会把逻辑连接正确的图误判为可布线。[一条wafer映射分支](https://arxiv.org/html/2611.18527v1#S4)因此在place-and-route中显式表示这份共享capacity，再把可自由摆放的计算unit交给实际路由验收。释放矩形限制不取消局部SRAM、floorplan、buffer复用或消息同步，静态route通过也不是死锁与运行正确的全证明。吞吐估计还须把receive-compute-send与下一次buffer使用的recurrence绑定，而不能只挑最慢kernel；资源模型、逻辑尺寸、物理坐标/路由和执行协议应属于同一编译身份。Profile、布局/路由搜索与编译、全部消息及数值和任务回归均付费，system aggregateTPS不代单请求延迟；抽象、拥塞或净预算不合时，保较规则映射、已验消息路径/同步与原部署，不由更多可分配PE或模型化II批准全硬件最优、任意模型正确和Serving SLO。<!-- source-family:SF-2026-ARXIV-2611-18527 -->

面向许多带本地scratchpad的PE，通信也可以成为高层schedule的一等输入，而不在选好compute tile后再手写每条消息：共同声明tiling/mapping、各HBM channel的数据布局及broadcast/reduction模式，再lower为每PE的HBM↔L1、send/recv和矩阵计算。[Design in Tiles的受限分支](https://arxiv.org/pdf/2512.13638v1)将logical grid重映回physical坐标mask，让同一映射描述消费硬件支持的collective；换一个逻辑形状不消除物理NoC拥塞，BSP barrier、splitK归约和双buffer也不会免费。应绑定真实tilegroup/mask、HBM布局、buffer生命周期与同步，分别验数值结果和包括搬运/等待的完整kernel，不只看PE忙碌比例。SoftHier的RTL校准event模型与实际GH200库比较只支持所设FP8/带宽/阵列和形状，规格近似不等面积、能耗或mixedprecision质量等价，更不证明整LLM在新硬件更快。所有IR/codegen、编译搜索/校准、layout预装/转换、HBM/NoC和同步及独立数值回归计费；拓扑、容量或净收益不合时，保固定成熟dataflow、较简单grid/较少stage与已核GPU库，不由逻辑可移植、模拟高利用率或最优候选选择批准任意硬件兼容和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-13638 -->

连续重叠窗口还可以把原图重写成带有限状态的增量程序，而不每来一小段输入都重算整个窗口：局部因果算子保ring buffer，只更新新进入的features；遇到必须读全局窗口的边界，则缓存前级结果，等足够新features后再跑后级，global pooling另作分级聚合。这里的state是已有算子的执行状态，不是新学得的SSM模型或所有Attention都能常量内存。[Tiny DéjàVu的受限MCU实现](https://arxiv.org/html/2512.09786v1#S4)提供这种图变换分支，不证明TensorRT-LLM/GPU已实现它；preheat、padding/stride与边界必须按同输出合同验收。原大模型裁层/通道后才容纳的结果、BF16带来的RMSE和额外时间，不签完整原模型无损更快。图分析/代码生成、所有层状态/预热、全局后级和独立质量回归均计费；非局部算子主导、精度或内存预算失配时，保原窗口重算、FP32和已验kernel，不从重叠比例或冗余算术减少批准端到端净速、能耗与服务SLO。<!-- source-family:SF-2025-ARXIV-2512-09786 -->

要在运行前比较这些 schedule，单纯 tensor 数据流仍会高估可重叠性：生产者与消费者可能访问不同 tile，却复用同一有限 buffer，必须等原消费者退出后才能覆盖。可在 pipeline 与 warp-role 变换后的 IR 中，为每个 tile 事件保留实际执行 warp/group、layout 与资源需求，分别编码数据供给和额外次序，再由依赖满足与资源可用共同决定何时 issue。[受限 tile-graph 仿真分支](https://arxiv.org/html/2607.11262v1#S4)用较粗事件替代逐指令恢复，但不能抹去 collective 参与者、完成时点或 buffer 生命周期；不同边在 issue 还是完成时释放必须有明确语义，图可运行本身不是无 race 证明。动态 MoE 还要先取得实际 routing counts 才能实例化工作量，不能把该前置输入称为预测出的路由。吞吐、缓存与 NoC 的简化画像只提供已校准范围内的费用估计，未恢复的同步、格式与输入依赖都可能使排序失准；借公开曲线的架构案例也不等本地实设备验证。IR 恢复、microbenchmark 校准、建图/仿真与独立数值和完整执行回归均计费；结构、硬件或误差失配时，保原成熟 kernel、真实 profile、较保守顺序与必要的指令级分析，不从更少模拟周期批准新计划正确、全服务净速或最优。

<!-- source-family:SF-2026-ARXIV-2607-11262 -->

依赖已经满足，也不代表解除等待的那条路径最终有执行机会。共享warp程序计数器、按栈顺序执行分歧路径能省控制状态；但若正在自旋的subgroup挡住已持资源的兄弟路径，数据与内存次序正确仍可停住。一条[受限compiler–hardware分支](https://arxiv.org/html/2611.17827v1#S4)在等待循环暴露yield，并以有限的mask/resume-PC池保留可恢复subgroup，不必给每lane独立PC；yield只提供调度机会，不替代同步协议的内存排序。该进展条件还包括等待点确有yield、池容量足够、公平选择、解除依赖的工作已驻留及应用无循环依赖；当前编译识别和特定分支方向并不覆盖任意循环，池不足在受测用例中会停滞，任意嵌套重汇合亦未获保证。新增控制状态、编译覆盖检查、切换及真实kernel正确性和完整费用都须验收；单一争用点下切换可能纯增费，条件不成立时保软件串行、已验同步模式或硬件明确支持的调度，而不是从更细粒度或少量控制状态批准任意GPU kernel的进展与净速。<!-- source-family:SF-2026-ARXIV-2611-17827 -->

执行中还会更新权重时，读者生命周期必须越过一次forward的结束：同一chunk的backward还要读取对应forward使用的版本。一条[受限ITL加速器分支](https://arxiv.org/html/2611.18523v1#S4)在取得某层权重时，同时为当前forward与未来backward预留reader；更新器只向非current且无reader的bank写入，整份新量化权重完成后才发布，旧版则等两类reader退出再复用。每层可按visibility期限读取合资格的新版本，不等整模型取得同一快照，也不使把旧梯度应用到最新master等价于同步训练；允许多少滞后仍须以实际Learning收益另验。可暂停的归约又要把部分和、位置与权重version共同保存，在已支持的归约块边界让出计算，不能把yield或新版本发布当成旧读者已完成。版本bank与高精master、activation stash、额外概率/更新流量、控制硬件及完整质量回归都付费；局部空闲MAC不保证向量、带宽或容量还有余量。模拟的单序列chunkedprefill可隐藏Learning时间，仍有能耗和面积增量，需求超容量时吞吐也下降；证据或资源不合时保串行更新、更严格新鲜度和已验固定权重执行，不由局部满速或有限NLL改善签发免费学习、任意batch/decode兼容与生产SLO。<!-- source-family:SF-2026-ARXIV-2611-18523 -->

选择执行计划之后，性能归因还需把实际并行活动映回源控制，而不只打印一个cycle总数：给重复callsite与control独立身份，在优化/降低时保留映射，再以group活跃和调用关系探针重建逐cyclecalltree。[Petal的受限Calyx分支](https://arxiv.org/html/2511.19764v1#S5)由此分开真正运算、控制更新与可并行分支，原FSM或go/done读数单独不足恢复被改写的结构；重叠路径不能按普通软件callstack相加作wall。探针与metadata必须随编译器/pass/源版本绑定，组合线在RTL中不增cycle不等post-route零影响，instrumentation自身与资源共享也要回归。所见group min=max只是当前trace证据，确认完整合法输入fixedlatency后才能改static；减少控制cycle与减少共享资源之间仍可能互相牺牲。全部profile编译、信号trace/重建、人工修改、综合与实设备验收都付费，FFNN局部周期下降不批准LLM全服务或物理频率同比改善。身份映射、时序或净费用不合时，保原dynamic控制、成熟schedule与真实profile，不由漂亮timeline、单trace或更少cycle签发自动最优和生产SLO。<!-- source-family:SF-2025-ARXIV-2511-19764 -->

软件中等价的存储选择，降低成硬件时还可能实例化不同的控制与并行资源：若每次bank访问都展开if，各分支/FSM仍占硬件；将bank身份提升为布局维，使unroll后的索引成为编译常量，才可暴露独立访问。[受限PyTorch→Allo→Calyx链](https://arxiv.org/html/2512.06177v1)还区分seq外par内的controller共享与par外seq内的复制，依赖未满足时不能任意交换loop。显式布局/控制分责不是完整PyTorch语义或任何FPGA自动最优；小FFNN/CNN/MHA中，增加banks可减时延，却明显增加LUT/DSP，基线Calyx也可慢于Vitis。应共同保存IR/pass、bank/并行形态、数值语义与综合约束，再验cycle和post-route频率；更少BRAM不等总资源低。编译、综合/place-route、资源/时序搜索及独立正确性回归均费，工具链仍需商业后端；依赖、资源或时序支持不足时，保较少bank、成熟HLS/已验schedule，不由开放IR或局部周期改善批准LLM serving净速与完整硬件正确。
<!-- source-family:SF-2025-ARXIV-2512-06177 -->

固定量化权重的matvec还可以先被编译成共享的加减/移位网络，而不为每个乘积实例化通用乘法器：记录行列二次幂scale，以CSD列和/差成本作近似MST分解，再在子矩阵中按有效重叠bits加权选择可共享子式，并跟踪区间所需累加宽度。[da4ml的受限分支](https://arxiv.org/html/2507.04535v1#S3)把常数、位宽与逻辑深度共同交给HLS/HDL后端，greedy共享不保证最少LUT或最快关键路径，实数等式也不签有限宽度无overflow/rounding。应绑定量化/scale、分解/CSE图、累加位宽和综合约束，再分别核整数输出、post-route与完整模型质量。所报随机小矩阵OOC布局布线不是实板服务，16²某设置LUT与latency反而更高，跨CPU编译时间亦非同费倍率。全部常数制备、CSE搜索、编译/综合/布线和独立数值回归都付费；共享、时序或数值不合时，保普通定点乘法、较少共享/成熟HLS与已验kernel，不由少DSP批准任意浮点等值和全模型净速。
<!-- source-family:SF-2025-ARXIV-2507-04535 -->

编译期的整数范围分析也可保留手写路径，再将多个独立验证sound的abstract transformer取meet，以共同收紧结果，而不让搜索器直接替换全部语义。[NiceToMeetYou的受限构造](https://arxiv.org/html/2512.06442v1#S4)先在小bitwidth/采样输入上找候选，再由SMT核所编码的1–64bit语义，timeout拒收；concrete semantics、abstract domain、input约束、除零/overflow/poison和lowering共同定义证明权限。搜索所得更精确与验证sound是两种资格，固定正温MCMC的最终state不保证全局最优，不能由ergodic或抽象norm改进签任意最佳精度。Verified meet可作为anytime分支，不必借未闭最优性保证成立，但验证过的编码不等完整LLVM/所有toolchain已正确。DSL/语义建模、搜索/JIT/SMT、全部transformer/meet执行与编译回归均付费；SPEC有限测试还可编译更慢、known bits更少，没有完整程序净提速保证。域、语义或净收益不合时，保原手写分析、较窄受支持操作与Unknown，不由合成标签批准任意AI kernel或机器码正确。<!-- source-family:SF-2025-ARXIV-2512-06442 -->

目标runtime的primitive集合也是编译前置条件，而不只是lowering细节。固定affine与逐项unary可以在实数模型中展开动态乘积，却可能把attention的Score/Mix物化成大量中间坐标；分开实现这两项时的受限下界，不等任意融合全模型或硬件时延下界。若后端允许逐项activation乘积或动态矩阵乘法，便改变了可避免的工作，但广播、reduction与traffic仍可能存在，sourcegraph工作相同也不保证kernel同速。应先冻结允许的primitive、融合边界和数值等价关系，再比较展开、扩展backend或保留原attention；实数构造不签浮点无损，tail近似也不自动签分布保真。图物化、编译、目标测量与完整质量校准均计费；primitive不足、误差或净收益不合时，保留原已验算子与backend，不凭可表达性批准可部署或加速。 [受限研究的机制与证据](https://arxiv.org/html/2610.28958v1)。<!-- source-family:SF-2026-ARXIV-2610-28958 -->

近似概率模型还会改变计算图的载荷，而不只是给原张量换dtype：若以高斯近似传播不确定性，每层可消费均值与方差的有序二元组，用专用算子共同产生下一层统计量。实现也可改存均值与二阶原始矩，减少相邻层的重复转换；但方差与二阶矩不是可互换的同名buffer，输入、权重、bias及非线性近似的参数化须沿lowering保存，局部共享子式才能在声明的统计语义下复用。

[PFP专用TVM算子的受限ARM对照](https://arxiv.org/html/2510.24951v1#S8)支持这种表示—执行接口，不使独立高斯/moment matching成为真实joint分布的无损传播，也不是TensorRT-LLM已实现的路径。一次前向给出logit moments，后续SME/MI仍可能采样；准确率相近亦不保证OOD与epistemic量保真。专用maxpool/shape及逐batch重编译调优可有反退，Pyro三十sample与另一编译路径的速度差不授纯算法单因果。原SVI训练、导出/校准、全部编译/profile、统计量驻留、logit采样和独立质量回归均计费；统计近似、参数化或净预算不合时，保原采样SVI/确定性模型、成熟算子与独立不确定性检查，不由single-pass或局部极值加速批准可靠概率、完整无采样与服务SLO。<!-- source-family:SF-2025-ARXIV-2510-24951 -->

当手里只剩可观测执行的编译资产时，还可以反向提出高层图：由反编译代码及tensor形状缩小算子候选，让语言模型解释算术，再以运行时输入输出、布局和数据依赖核属性与连接。[受限DNN恢复分支](https://arxiv.org/html/2509.06402v1)将语义proposal与动态证据组合，不使模型猜测拥有原图真值；单个输入输出吻合也不唯一识别算子或参数，融合、分拆、地址复用和数值精度都可能留下歧义。量化资产里恢复出的整数、scale与布局又须分开：已知权重上再拟合未明乘数，只能得到给定查询人口下的功能近似，不认证找回原浮点checkpoint；top-k标签一致也不等置信、梯度或全部输入等价。应绑定binary/编译器/目标架构、观测范围、恢复候选和人工修正，独立验图结构、属性与完整数值行为；原实验限受支持CV算子，不扩成任意融合、控制流或LLM恢复。反编译/插桩、内存采集、语言调用、属性搜索、拟合与独立回归全部计费，省去部分分析步骤不等全恢复免费。证据不可辨识、量化误差或支持越界时，保留未知节点、原已验binary或取得可信源图重新构建，不以有限样本一致宣布恢复了模型身份或给予执行授权。

<!-- source-family:SF-2025-ARXIV-2509-06402 -->

### 先证明候选等价，再选择执行方式

一张图有多个实现，并不意味着所有重写都合法。要先保住索引、类型、数值和副作用条件，再保留不同的表达式、布局或 schedule 候选；搜索器只比较这个合法集合。这样也解释了为什么下列等价空间、稀疏格式和硬件映射可以组合，却不共享一份自动的最优性保证。

最小的反例是把 `Σᵢ aᵢ bᵢ` 改成 `(Σᵢ aᵢ)(Σⱼ bⱼ)`。两边都输出一个标量，但取 `a=(1,0)`、`b=(0,1)`，前者为 0，后者为 1：提前分别归约，平白多出了 `a₁b₂` 这样的交叉项。保住对应位置再讨论谁先算，是下列图变换共用的起点。

保留等价候选以前，先要知道tensor表达式中的同名索引何时代表同一约束。把多项收缩拆成嵌套两项时，凡内外计算仍共同使用的label都必须保在中间输出；已在内层求和消失的轴，不能在外层凭同一个名字重新取得原来的逐项对应。[einsum的受限形式语义](https://arxiv.org/html/2509.20020v1)用显式输出、统一轴长和commutative semiring上的有限sum-of-products刻画这一条件，跨作用域的非共享同名label先重命名，重复边界label再按真实相等关系匹配。重复输出可表示对角约束，但不是所有后端支持的语法；原文一般括号重写所印条件不足，不能替代保跨界label的受限规则，ones新引的自由轴也可能多出维度因子。先验索引合法，再选contraction path、layout和fusion，二者不能由一个更低cost互相代签；精确代数等价也不保证浮点舍入、overflow/NaN、梯度或逐bit一致。解析/shape与作用域核验、path搜索、中间量/搬运、AD和目标数值回归均计费；语义、backend支持或误差预算不合时，保留原表达式、已验证的收缩顺序与成熟算子，不由重排定理批准最优workspace或端到端加速。

<!-- source-family:SF-2025-ARXIV-2509-20020 -->

图优化不应在“代数等价”和“硬件 schedule”之间过早提交。Typed equality space 可以先保留多种等价 tensor expression，再让 tile、layout、fusion 与 cost model 选择 implementation；这比固定图后的局部 autotune 搜索更广，却带来 e-graph 膨胀、编译时延和 cost-model 偏差。长期 contract 是让 algebra、shape、dtype、layout 与 target hardware 共享同一 typed state，而不是把某个搜索器的速度数字当成通用结论。

<!-- source-family:SF-2026-ARXIV-2609-12330 -->

硬件implementation本身也可以进入这份等价空间，而不先给每个软件operation选定一种固定资源。一个受限综合分支按dtype/bitwidth条件，把软件运算pattern与具体primitive配置联到同一e-class；DSP内部哪些寄存器启用、IP选哪档latency分别形成候选，提取时再共同选择实现、依赖与执行cycle。配置的总cycle数还不够：各输入port到首寄存器、末寄存器到输出、内部寄存器间路径与连接net都有不同时间，应随选中implementation进入时序判断。[SkyEgg首版的具体接口](https://arxiv.org/html/2511.15323v1#S4)因此把抽象表达式与可实例化硬件分开，合法结果只消费有匹配资格的实现节点，而不让较少表达式节点自签真实硬件可执行。

路径约束又依赖最终选择：候选图的最长组合链若含未选节点，其约束便可能失活，不能用它代替实际选中链的最长延迟。只留有限top-k路径仍不是任意选择组合的完备timing证明，ASAP逐项最早完成也不保证后续chain或全局最优；rewrite还要另守浮点/位宽语义。原神经算子/basic-block对照的latency取自调度报告，primitive timing来自综合profile，不是post-route或完整LLM运行；部分LUT增加和MILP超时也保留。配置profiling、等价空间增长、求解/启发式、RTL生成与数值/物理时序回归均计费；规则、路径覆盖或目标测量不合时，保成熟HLS、固定implementation与更保守pipeline，不由一个MILP接受、较低cycle或综合slack批准全程序正确与服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-15323 -->

多模型生成图的兼容性还需要超出nominal tensor类型：同shape/dtype可来自不同model family或architecture，量化与modality接口也未必可接。[ComfyTy的受限refinement分支](https://arxiv.org/html/2610.37673v1#S3)为每node独立实例化schema、沿edge累积相等/shape/family约束，再联合求解；family lineage与architecture分开，不能因同arch便认证LoRA行为质量。静态accept只说明存在赋值，rational解未必有共同integer witness，frontier必要条件亦非充分；runtime安全仍依赖faithful schemas与实际frontier共同整数实例，原系统不作runtime cast。Unknown node的保守缺省不能猜出兼容转换，missing schema的静态monotonic也不保所有运行无fault。ComfyUI0.27.0/有限模型库的132可运行base、500confirmed faults与107未确认项分人口，LLM census agreement/菜单式human study不是全部真实修复证书。Schema制备更新、solver/diagnostics、编译/实际runtime和质量回归全付费；schema、整数实例或模型资产不可信时保原显式adapter/已验图与实际执行检查，不由well-typed标签批准任意workflow不出错。<!-- source-family:SF-2026-ARXIV-2610-37673 -->

已有数据依赖也不一定只能靠保守拒绝融合来处理，但不能直接删掉依赖：若前驱归约更新后，能构造一个修复函数，把消费者按旧前驱值计算的累积结果变换成按新值计算的结果，才可在所证明的算子族中提前消费并继续累积。修复须既能替换前驱参数，又与消费者的归约操作交换；可逆性只是构造它的一条充分路径，不代表任意归约都满足。滚动融合要保存前后前驱状态，分块并行还须全局合并修复，在少写中间张量、额外算术与寄存器/共享内存、同步之间取舍。[Neptune的受限v1](https://arxiv.org/html/2510.08726v1)依赖实数代数与手写调度模板，浮点误差仍需目标回归；Window模式失败、手写库A100平均更快的反侧说明自动融合不支配成熟kernel。每配置128次测量及1.5–10分钟编译/搜索须与完整调用成本一起摊销；修复条件、数值或总收益不满足时返回原程序或已验库，而不是从代数构造批准任意GPU/整模型加速。

<!-- source-family:SF-2025-ARXIV-2510-08726 -->

处理跨iteration依赖还有另一条分支：不修复已消费的归约结果，而先按各iteration的状态副本推测并行，再把本轮前驱结果移交下一轮重复执行。对固定输入、受支持的有限循环与确定原子操作，可以逐轮消除对旧前驱的猜测；状态到达固定点时提前停止，最坏仍按原有限依赖传播。这里的固定点是执行状态不再变化，不是目标概率够高、loss够小或近似数值收敛，不能因此并行任意有重采样、外部副作用或一般while的程序。

[密度计算的受限编译分支](https://arxiv.org/pdf/2511.11070v1)还把重放工作与提交贡献分开：试算轮的score丢弃，只保确认轮中各原iteration的score，再按原程序归约；最终状态则由最后一个原iteration交付。若把每轮score都累加，即使最终状态正确也会重复计分。索引/分支population、状态搬移、score生命周期和退出scope须共同进入执行语义；实数模型中的保持不替浮点、自动微分或整段训练回归。它用全iteration状态张量、mask、检查与重复算术换取低阶依赖的并行，依赖接近循环长度时会变慢，专用算子和手写向量化也可能更快、更省。编译/运行时改造、所有试算轮、分支和score归约、AD及独立输出/梯度回归都计费；支持域、数值或总收益不合时，保原串行、已验独立循环向量化或专用算法，不从较少外层round批准任意模型服务加速。
<!-- source-family:SF-2025-ARXIV-2511-11070 -->

训练参数化也可以与部署算子数分开：多条线性卷积支路若共享同一输入、stride/padding 与可对应的 kernel 位置，可先合成一个有效 kernel 作 forward，backward 仍分别更新各支路参数。[受限图像 codec 分支](https://arxiv.org/html/2512.00744v1#S2)使部署不再保存多次线性卷积，却不允许后续 attention 或非线性 gate 一并合并；训练参数/optimizer 与有效 kernel 的映射仍须保存并核数值。<!-- source-family:SF-2025-ARXIV-2512-00744 -->

局部支数减少不等整个 codec 复杂度不增，analysis/synthesis、hyperprior、空间通道熵模型与实际 bitstream 才构成完整读写链。原受限 rate-distortion 对照的参数和 mult-add 有高于其它方法的点，固定尺寸算术量不是实测吞吐或能量。分支训练/合并、全部编解码和 side information、码流与独立质量/墙钟回归都计费；合并资格、位流或净预算不合时，保未融合已验路径/成熟 codec 与目标数值检查，不由少一次卷积、BD-rate 或参数名批准无损、所有图像最优和生产加速。

归约语义允许重写之后，融合仍需让producer与consumer的迭代域真正相接，而不只比较tensor的shape：可在统一的并行/归约表示中，把producer的某个并行轴降为consumer消费它的归约轴；当某维在整个tile空间只有一个tile时，再消去那层tile循环，以减少必须物化的中间结果。[Flashlight的受限编译分支](https://arxiv.org/html/2511.02043v1#S3)还将logical多维tile与physical一维launch grid解耦，让调度表达不受原grid划分过早限制；这不允许直接越过final-max等数据依赖，仍须先有合法的online rescale或其他语义修复。索引/归约域、tile覆盖、片上容量、浮点与反向数值须分别验，少物化也可能换来并行度下降、额外计算、寄存器压力与编译费用。其mask构建和kernel执行是不同成本，可缓存的构建须按实际复用摊销；部分vanilla/ALiBi配置和已有库路径仍更快，复杂变体的局部kernel收益不等完整LLM服务净速。融合、数值或总预算不合时，保留显式中间tensor、已验库kernel与较保守tile，不由结构可拼接批准任意attention、逐bit等价或所有shape上的加速。

即使确定可以融合，也得选把前处理插在哪一层循环。看 [oneDNN Graph Compiler 的矩阵乘模板图 3](https://arxiv.org/pdf/2301.01333v1#page=5)。计算 `C = AB` 时，先固定输出行块和本次累加的归约块，假设一个核依次处理四个输出列块。内层循环外是插入点 4，循环内是插入点 5。假设前处理只做布局转换，输入不变，临时结果可安全复用。把前处理从 5 移到 4，对两个输入的影响正好不同。

- 四次乘法读同一片 A。内层每轮转换一次，用完那一片就能释放；外层只转换一次，省三次，但第一轮用完后还要把同一份结果留到第四轮读完。单片大小没变，变的是这段时间内别人能否借用它的空间。
- 四次乘法读四片不同的 B。内层每次只转换当前一片，外层一次要处理四片。调用从四次变一次，转换的元素总数没少；按整片物化，转换后的 B 峰值从一片变四片。因而可以把 A 提到外层，把 B 留在内层。

若一次 A 转换耗时为 `t`，在无重叠且其他工作不变的简化账里，外提最多省 `3t`。若延长存活挤掉了本可复用的其他数据，重读与等待多花超过 `3t`，选择就反转。应在同一形状下比较不同插入点和不融合的整个子图。作者在 Xeon 上连单次矩阵乘都有形状跑输原库实现，不能把这四轮推导当作实测加速，或把 CPU 缓存开销直接套到 GPU。<!-- source-family:SF-2023-ARXIV-2301-01333 -->

不过，保留等价表达式还不等于能让它们跨越多个编译阶段。一个替代分支把 e-class/e-graph 作为原生 IR 状态：constructive rewrite 增加候选而不销毁旧表达式，rebuilding 恢复 congruence；阶段性的 extraction 将选择与替换分开，只提交已确定的部分，让未抽取的候选继续交给后续 analysis 或 cost model。这要求参与的 pass 保持声明的等价关系与数值前置条件，而不是任意 lowering 后候选仍自动有效。[Persistent E-Graph v1](https://arxiv.org/pdf/2602.16707v1) 的实现仅覆盖 pure straight-line，尚未解决 control flow、scope 或 side effects；实数恒等式也不授权浮点 bitwise 等价。其 31 个 FPBench 单轮样例全部触及 4000-node 上限，高精度求值与匹配成本使整体比所用 Herbie 对照约慢 401 倍，局部 matcher 改善并非端到端编译或 LLM kernel 加速。持续携带状态适合仍需跨阶段比较候选的场景，但要计入增长、重建、匹配和验证费用；pass 不兼容或预算不足时，显式抽取并回到既有固定图 pipeline 仍是合理回退。<!-- source-family:SF-2026-ARXIV-2602-16707 -->

低精度格式还可能把[某一条浮点rewrite](https://arxiv.org/html/2610.29445v1)变成可精确检查的有限问题。MXFP4点积的lane系数取自有限集合、block scale为2的幂，因而可以在明确binary32舍入、gradual-underflow和固定reduction tree的模型中，用整数状态重放溢出、次正规舍入与NaN，再问“逐lane dequant后求和”能否改为“先求raw和再乘共同scale”。实数分配律在这里不足：中间overflow后再cancel，或先下溢再求和，均可与hoisted结果不同；安全scale区也依tree而变。该许可受系数预算、格式/scale范围和等价关系限制，不自动覆盖FTZ、FMA contraction、宽accumulator或跨block重排。有限solver与reference-IR原型没有证明最终机器码忠实，守卫、求解、编译及目标数值回归仍付费；前提无法核实、guard失败或执行配置改变时，保原dequant顺序与已验kernel，不凭更少乘法签发无损或服务加速。<!-- source-family:SF-2026-ARXIV-2610-29445 -->

反复优化同一类表达式时，还可以把搜索策略本身做成离线 artifact：先让模型提出带 phase、repeat 与简化步骤的受限策略，再编译为固定 rewrite runtime 能执行的计划，在线对各 case 复用，而不在每次优化时重新展开自由文本 Agent。原 rewrite axioms、类型与 cost model 仍拥有合法性；从成功 proof 的局部片段归纳 motif，只是选择规则和阶段的线索，不会把提示变成新等式，也没有证明未来 case 的最优性。<!-- source-family:SF-2026-ARXIV-2604-17364 -->

这条分支用离线生成与调试换取在线搜索的可复用控制，但 phase 限制、extract/rebuild 或按 cost 剪掉 e-class 都可能放弃更好的机会。[必要策略与消融](https://arxiv.org/html/2604.17364v1)中，取消分区可更快却得到更差的 cost，说明运行时间与提取质量应分开验收；有界迭代、时间与内存上限才是资源外界，风险启发式不是可终止性证明。模型调用、策略验证、搜索和 cost-model 误差都计费，预测 kernel cost 的改善也不是实测 tensor execution 加速；无法摊销、规则或目标硬件失配时，保留成熟 equality saturation、固定 phase 与原 backend，不从成功 motif 批准任意策略 soundness 或全局最优。<!-- source-family:SF-2026-ARXIV-2604-17364 -->

扩大搜索空间以后，还要判断哪些局部计划能安全地裁剪。若两个 partial mapping 对未来组合暴露的 tensor tile、dataflow、执行顺序或 backing memory 不同，仅比较当前 latency 与占用就可能删掉后来更好的计划。一个条件分支先按这些接口划分 compatible groups，再在组内保留 Pareto 前沿；中间 tensor 的 reservation 保留整个 lifetime，包括未来尚未确定的消费关系，只有条件充分时才 collapse。资源计数也不能统一相加：同一 branch 内可并存的 reservation 求和，不同互斥 branch 取最大值，未知未来分支不能提前折叠。这是资源 lifetime 的合成条件，不是执行 latency 的串行或并行公式。这让局部裁剪与后续组合共用明确条件，但所谓最优仍仅针对声明的 mapspace 和 cost model，而不是所有可执行 kernel。<!-- source-family:SF-2026-ARXIV-2602-15166 -->

这类搜索还须与目标硬件测量分账。[Fast Fusiest v1](https://arxiv.org/html/2602.15166v1)主要在 TPUv4i-like 解析模型下比较，复用缓存的 baseline 查询时间及给予其他方法更大搜索预算都影响所报速度与质量；它没有证明端到端 GPU serving 加速。接口不兼容、reservation 分支过多或 cost model 偏差较大时，应扩大保留集合或回到已有 backend 的局部 autotune 与实机 profiling，不能凭一个局部 Pareto 标签跳过正确性和质量验收。

另一个独立问题是 dataflow 不能独占数据放置的语义。显式 storage node 指定 tensor 在哪一级 memory 保存以及跨哪些循环存活，循环顺序表达消费方式；二者分开才能区分“重复计算以免存储”与“保留数据以减少搬运”。在相应表示中，同一组 storage nodes 之间的 loop 顺序可按声明条件作等价裁剪；但 convolution 的 partially relevant rank 直接位于 storage node 之下时会改变 line-buffer 行为，必须保留相应顺序分支，这不授权跨 storage node 重排。先对符号化维度求出可复用的条件函数，再代入具体 shape 的 currying，可以减少每种 shape 从头重复搜索，却仍依赖维度相关性、整除条件和硬件模型。<!-- source-family:SF-2026-ARXIV-2602-15172 -->

[TCM v1](https://arxiv.org/html/2602.15172v1)在 TPU-like 与 NVDLA-like 解析评价里展示这种分离；其中大型 QK 负载的 37 秒是单 CPU 线程的映射搜索时间，不是 GPU kernel latency，给予对照的 1000 倍搜索预算也不等于匹配预算的真实吞吐实验。部分配置依靠 heuristic 限制 PE 空间，不能把该配置的最优性推广到被排除的计划。符号条件失效、shape 或 memory 层级变化时，须重新求值或搜索；这与前面的等价表达式探索、兼容性裁剪和局部 autotune 是可共存的分工，而非同一条最优性证明。

稀疏张量还让存储格式本身进入mapspace，而不只是先给定压缩率再排循环：用多级坐标、bitmap或run-length等primitive及维度拆分描述payload与metadata，先估计gating/skipping后的有效计算，再让格式分维、loop顺序与memory层级分配共同生成候选。[受限格式联合搜索](https://arxiv.org/html/2509.17072v1)因此能减少密集映射后反复修正的建模工作，但层数惩罚只是复杂度启发，统计期望与costmodel也不证明全局最优或新codec已经可执行。多workload权重改变所选格式的目标人口，应与shape、稀疏分布、metadata/解码支持及硬件配置共同冻结；搜索耗时下降、所选方案的模型估计收益与真实prefill/decode效果是三份证据。格式/loop搜索、codec与硬件适配、搬运及独立质量和实际trace验证均计费，简单层数不替实际面积/时钟验收；支持、分布或净预算不合时保固定已实现格式、原映射或dense kernel，不由更快找到候选批准部署。

<!-- source-family:SF-2025-ARXIV-2509-17072 -->

若一个已给定的稀疏 Attention mask 在每一行都有规律，编译器不必逐个保存非零项的列坐标。以列号 `0, 2, 4, 6` 为例，映射 `c/2` 把它们排成压紧后的 `0, 1, 2, 3`；换成 `0, 2, 4, 5` 就不能用同一条仿射关系。[SPLAT 的 ACSR 格式](https://arxiv.org/html/2407.16847v1#S5)先逐行验这项条件，通过才以缩放、平移与非零数复原地址，将列索引元数据从 `O(nnz)` 降为 `O(rows)`，不把实际非零值、Q/K/V 或 KV Cache 一并压小。随后才为同一 mask 选择采样点积的 tiling、稀疏乘法的遍历范围与数据布局；布局转换、mask 分析、JIT 和浮点回归都要计入成本。作者的 [A100 对照](https://arxiv.org/html/2407.16847v1#S10)只覆盖选定的模式和形状，较高密度下，缩短遍历范围所需的整数寻址本身也可能拖慢。行不规则时，保能表达原 mask 的 CSR、已验块稀疏或带同一 mask 的 dense 路径；即使格式合法，仍须按真实负载决定是否值得换核。<!-- source-family:SF-2024-ARXIV-2407-16847 -->

索引怎样编码之外，还要分清哪些连接允许参与计算，以及参与后的分数怎样改写。[PyTorch v2.5.0 的 FlexAttention 原型](https://github.com/pytorch/pytorch/blob/v2.5.0/torch/nn/attention/flex_attention.py#L785-L813)让 `create_block_mask(mask_mod)` 从布尔连接规则生成块掩码，而 [attention 调用](https://github.com/pytorch/pytorch/blob/v2.5.0/torch/nn/attention/flex_attention.py#L1014-L1048)分别传入 `score_mod` 和块掩码。全遮蔽的块才有跳过的资格；只在分数函数里返回负无穷，不表示执行器已经免读该块，部分遮蔽的块仍须保留逐位置规则。把块构造与动态重建的代价单独记账，再核读集、分数语义和实际访存；若编译路径不能保持这些条件，就用保留同样掩码与分数变换的已验路径。<!-- source-family:SF-2024-PYTORCH-2-5-FLEXATTENTION -->

稀疏算子的计算语义也可以先写成带间接索引的稠密收缩，而不为每种稀疏操作重新手写kernel：稀疏metadata给出从逻辑坐标到payload位置的映射，gather取得参与的值，einsum表达归约，scatter把贡献交还输出。[一条受限编译分支](https://arxiv.org/html/2510.17505v1#S3)据此复用已有dense优化与自动微分，同时以索引、符号化broadcast和lazy物化避免把所有逻辑零值展开；它并没有把任意格式变成相同地址合同，示范GroupCOO及支持的算子仍限定可表达域。重复索引的累积、scatter冲突、输出归约和梯度消费必须按真实语义验收，较少手写代码不证明任意稀疏算子正确。格式转换、metadata、编译、数据搬运与实际kernel都计费，首次编译远长于单次执行时还要检查能否摊销；局部RTX3090算子结果不等完整模型或服务SLO。格式、数值、AD或净费用失配时，保留成熟稀疏库、专用kernel与原dense路径，不由统一表达签发所有shape的速度或无额外成本。

<!-- source-family:SF-2025-ARXIV-2510-17505 -->

当同一算子结构的候选只因并行映射和 tile 大小不同而被反复生成、验证时，可以先让一张分层图表示整个候选族：用布尔变量描述 tensor 维度如何映射到 grid/loop，用整数变量保留并行粒度，先搜索结构，再提交映射，最后在目标 GPU 上调参。一个便宜的必要条件是在所有并行维度都取1时检查表达式是否仍有可能成为输出子式；通过只表示尚未被排除，不代替后续映射约束与等价检查。这样把“验证哪一类计算”和“测量哪一个执行配置”分开，而不是让 profile 替代正确性证明。

[Prism v1](https://arxiv.org/html/2604.15272v1)用这条分支减少重复搜索，但其约70条公理依靠人工审阅和随机等价测试，没有完整 soundness 或 completeness 证明，矩阵代数改写也不自动给出浮点 bitwise 等价。A100半精度、五种局部LLM负载的结果还需分别计入构图、映射验证、编译和实机 profiling；部分配置的总优化时间反而从13秒升至约152秒，不能把候选族复用写成所有配置更快或完整服务SLO收益。预算难以摊销、目标shape超出规则或数值回归时，保留既有固定图、已验证kernel与局部 autotune。<!-- source-family:SF-2026-ARXIV-2604-15272 -->

固定算子图并选定 tile 后，软件流水与 warp 分工仍不能总是分开调：先将操作重叠，再移动到另一 warp，可能改变寄存器存活、跨 warp 传递与等待开销，使原流水不再可行。[Twill 的受限调度](https://arxiv.org/html/2512.18134v1#S4)按从小到大检查候选启动间隔，对每个间隔联立约束操作时刻、warp 归属、依赖、功能单元、寄存器和跨 warp 传递。目标是让建模后的固定循环更快发起下一迭代，不是把编译器 profile 或实际 kernel latency 当作已被数学最小化。

H100/B200 的融合 attention 前反向对照中，作者把求得的调度手工 lower 到 CUDA，Triton 的分配、布局或同步未自动闭合；Hopper 反向因寄存器不足不作跨轮重叠，Blackwell 反向一份在模型预算内的解仍被 ptxas 溢出拖慢，收紧预算重求才避免该溢出。固定 tile、单层循环与近似 latency 模型决定“最优”的范围，求解花秒至分钟，streaming 搬运深度仍要外部调参。离线预算不足、模型条件或数值/实机回归失配时，保留已测手写计划与局部 autotune，不由求解器状态批准全局最快 kernel。 <!-- source-family:SF-2025-ARXIV-2512-18134 -->

预优化kernel的复用还受“源程序是否已经露出相同算子形状”限制。一个编译分支在affine循环的依赖约束内重排和分割，使被其他语句夹住的矩阵乘子区显式化，再匹配可参数化的output-stationary计划；被识别的只是子区，未匹配代码仍由普通dataflow编译。替换边界必须保留跨区仍存活的值，在context拼接时spill/restore；识别到GEMM不授权丢掉余部，也不允许跨真实依赖做fusion。<!-- source-family:SF-2026-ARXIV-2604-22297 -->

这条分支用依赖分析、ILP搜索、子区匹配与状态交接换取规则计算计划的复用。[Hidden-mmul的受限CGRA对照](https://arxiv.org/html/2604.22297v1)主要给小阵列和有限PolyBench/PCA/Kalman负载的cycle数，不是LLM完整推理、能耗或GPU吞吐证据；相对其他架构的比较也没有统一全部执行边界。重排的实数代数条件不能替代浮点误差验收，非矩阵余部和spill较重时还会吞掉收益。模式、数值或目标硬件不受支持时，保留原循环、成熟backend和局部autotune，分别检查编译成本、存活值正确性与完整执行时间，不把局部kernel更优写成整个程序必然更快。

在跨阶段的typed state之外，还可以显式保留一次操作的有序输入端口和重复operand，再让分解、放置与资源检查引用同一个操作身份。多个buffer能两两容纳，不等于它们同时存活时总量仍满足容量；共同tile等式却可以用两两等式正确表达，不能把两种谓词混成“binary表示必然失效”。多元关系是一种保留联合约束对象的拟议IR分支，普通图加操作/约束节点也能承载相同信息；关键是每次lowering仍绑定同一配置、lifetime和待证明条件，而不是图的名称。<!-- source-family:SF-2026-ARXIV-2603-17627 -->

结构化几何计算还须区分grade类型与实际basis-support：grade约束只给可能的输出层级，support再排除必零乘积，值抵消和目标kernel布局需要另证。保留原操作身份可以让这些信息在分解后继续供lowering消费，但稀疏系数tensor不等整个blade-pair表稀疏，也不等端到端更快。[原提案与重要修订](https://arxiv.org/html/2603.17627v5)仍把几何集成留作待演示工作；support空间、solver/partition、basis widening及编译/执行回归都有成本。约束、数值或目标资源检查未闭合时，应保留原表示和已验证backend，不由grade推导或同一张图签发精确recipe、物理正确性或服务SLO。

整模型与单算子的两层计时仍不足以定位代码生成分歧：可以先固定同一算法的数据流，把它拆成相同接口的乘加、归约、置换等原语，再逐层组成完整kernel，比较差异最先出现在哪一层。原语资源和频率接近而组合后分离，提示应检查连接、buffer、流水与控制，不能把完整设计的差距全部归于语言或某条算术指令。比较须绑定数值格式、lane宽度、吞吐/握手接口、目标器件和综合约束；按时序slack反复搜索得到的achievable frequency不是同一时钟下的吞吐，更不代表全模型延迟。[受限FPGA分层对照](https://arxiv.org/html/2509.09774v1)只支持这种诊断路径，手写算法、pragma和专家调优仍可能混杂工具差异；应计入搜索、综合与布局布线、组合buffer和完整执行/数值回归费用。接口、精度或实际收益不相合时，保留已验手写设计/成熟backend并继续完整kernel测量，而不由原语优势批准工具链的普遍加速。

<!-- source-family:SF-2025-ARXIV-2509-09774 -->

性能测量的复用单位也不必等于完整model名称：可以追踪实际operation及其model依赖，把影响kernel选择的符号和module属性纳入签名，再对仍会改变执行费用的动态维度独立sweep。[受限trace/profile系统](https://arxiv.org/html/2605.07985v1)借此减少相似配置重复测量，但hash一致只说明声明签名相同，不证明任意输入、backend或设备有相同latency；未解析维度、值相关分支与自定义dispatcher须保留未决或fallback。Profile仍绑定hardware、software、precision与topology，随机MoE路由均值和no-op collective不能替真实负载不均与通信。Taint/profiling支持某backend也不自动支持其端到端simulator；trace、去重、参数sweep、回归与真实通信都付费。跨架构、branch或实测误差失配时重采原始profile、回成熟backend和真实请求验收，不从少量相似模型的复用率批准生产SLO。<!-- source-family:SF-2026-ARXIV-2605-07985 -->

实机profile还可成为下一轮代码修改的输入，而不只在既定候选间排名：先编译并对reference验数值，合资格才采counter，再让修改器同时读取当前代码/错误、profile及其工具语义，以及历史best代码和对应测量，提出下一版。[一条受限生成回路](https://arxiv.org/html/2511.06345v1)采用这份分责；profiler是采集接口，不是另一位能认证正确性的LLM，离线整理counter文档也不替原硬件/采样定义签字。新增metrics、编译flags和autotune均会改变候选或采集费用，应绑定版本与全部trial；编译通过和有限reference样本不证明任意输入等价、race-free或fastmath无影响。诊断profile与未受instrumentation干扰的最终计时须分开，高IPC/occupancy不自证瓶颈因果，历史best亦非跨driver/shape的单调保证。有限CPU/GPU对照混输出语言、预算与配置，局部kernel倍率不等全训练/serving净速。文档整理、全部LLM修改/失败、编译验证、profile/replay、autotune和独立数值/端到端回归均付费；语义、计时或净收益不合时，保原kernel、成熟库与小范围实机autotune，不由更高counter或保best机制批准全面可靠、免费跨平台与生产SLO。<!-- source-family:SF-2025-ARXIV-2511-06345 -->

MoE offload还可把两种选择分开：哪些expert在到层时resident，以及当前miss去CPU执行、搬到GPU后再算，还是与resident计算重叠。同样hit/miss计数不意味着同样执行成本；[受限策略仿真分支](https://arxiv.org/html/2610.33404v1#S4.SS1)把驻留规则与执行schedule交叉为候选，但分类了某种cross-layer策略不等已经实现它，也不把改变router、表示或跳expert的近似方案混入同一保计算口径。

费用复用的单位应包括按实际顺序/并发测过的短combined-operator schedule，而不只把isolated CPU、GPU和HtoD时间相加或取最大；再用offline实际routedIDs和预测nextlayerIDs回放每层cache，分别收费命中、miss执行与prefetch。Replay假设预取在消费前已完成，不验证真实异步完成、排队和输出数值；trace可保预测错误，却不自动随新workload/router更新。Profile、trace采集、host/GPU驻留、全部传输/校准与真实候选接入/任务回归都付费，预测TPOT胜者只获实测资格，不授生产最佳或SLO。Trace、资源/precision或候选能力失配时重采原件/重新校准，保已验offloader和较小候选集，不从可组合矩阵批准所有策略可执行、免费换平台或完整模型质量不变。<!-- source-family:SF-2026-ARXIV-2610-33404 -->

同一shape族的执行费用也可能因kernel切换和workgroup边界出现台阶，不能总用一条平滑latency曲线决定CPU/GPU分工。一条[受限mobile OpenCL co-execution分支](https://arxiv.org/html/2510.21081v1)为各kernel分别建predictor，并把实际dispatch特征加入同层partition选择；fine-grained SVM共享可见性再与双端polling配合减少通知往返。这不是TensorRT或所有统一内存设备已有的能力：hardware coherence/fine-grained支持必须实际成立，busywait在两端不平衡时也会占核耗电。作者四Android机的performance mode、affinity、外接风扇和cooldown限定了结果，局部7微秒对162微秒不授通用GPU延迟或日常热稳态能效；离线profile/搜索、predictor决策与完整网络还会削弱分层收益。应计全部配置采样、调参、编译、CPU核/功率和同步费用，未披露precision也不能外推LLM decode或并发SLO；kernel签名、可见性或净收益失配时，重采真实profile，保显式同步、单端执行或成熟backend，不由共享地址空间批准同步免费与端到端加速。

<!-- source-family:SF-2025-ARXIV-2510-21081 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20706:start -->
同一 execution contract 也适用于浏览器等受限 backend。WebGPU 路径可以为 llama.cpp 风格模型提供跨 weight
format 的加载、内存管理与 kernel 映射，使本地推理不依赖服务器 GPU；但 browser sandbox、operator coverage、
shader/compiler 差异和设备内存会显著缩小可执行图。作者模型、浏览器和设备上的性能不证明跨平台 portability。
构图、dtype、layout 或精度验收失败时，应回退 CPU/WASM、原生 GPU backend 或远端 serving，而不能仅因权重
成功加载就宣称模型可正确高效执行。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20706:end -->

有显式时间状态的模型还须把时间分辨率编入可执行资产，而不只核shape和dtype：可训练的synaptic delay在源模型中允许较大范围，目标神经形态backend的导出却可能只支持有限步数；同一物理延迟换成更细时间步，会占用更多delay slots与状态buffer。[一项GPU/Loihi的受限部署比较](https://arxiv.org/html/2510.13757v1)因此在训练—导出—执行链共同约束步长和delay范围，不是TensorRT已支持该模型。NetX的62-step限制使1ms设置只能覆盖约62ms，受限模型相对无约束版本仍损失质量；GPU上更大的delay buffer又可越出cache、改变最优batch。FP32多seed训练与Loihi int8单seed、片上重复单输入的I/O-unconstrained测量是不同人口，不能拼成完整请求能耗倍率。应冻结物理/离散时间单位、最大delay、导出器/精度、buffer布局及输入输出边界，分别验质量、容量与真实端到端成本；训练/约束搜索、转换、全部时间步状态更新和I/O均计费。可表示范围、数值或质量失配时，保可导出delay、较粗时间步或原已验GPU路径，不由低片上能耗签发全链净省、任意时序模型兼容或服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-13757 -->

事件驱动的状态更新也要说明门控发生在哪个阶段，而不只记录有多少参数最终改变。若执行器先读取全部可学习synapse，再由post-synaptic或第三因素把非winner的更新置零，winner-only只限制哪些权重改变，不一定省去扫描；相反，在进入learning phase前跳过整次阶段，才能移除那份读取和更新工作。[CLP-SNN的Loihi 2受限测量](https://arxiv.org/html/2511.01553v3)区分了输入事件、学习阶段频率和阶段内部更新门：所测spatial gate不省时，减少learning phase才显著缩短局部step。它补充的是特定backend的执行粒度，不表示任意稀疏训练或TensorRT都能复用同一计划。

执行资产还必须绑定实际状态转移：完整自适应prototype规则可在simulation更新旧权重，所示片上实现却只在分配时imprint，之后冻结、误分类再分配；二者的容量增长、精度和最终质量不能由相同公式名称合并。Host的label比较与同周期tie-break、冻结feature extractor和I/O也仍付费，固定小网络的片上step不等整请求或扩大prototype池后的质量—成本点；基线若换正则日程或计时分母，倍率也须重核。门控、容量或输入支持失配时，保留原CPU/GPU更新、显式归一与完整pipeline profiling，不由零更新、低片上能耗或少量事件批准全链净省和服务deadline。<!-- source-family:SF-2025-ARXIV-2511-01553 -->

### 冷启动的执行计划要包含加载和解包

常驻 GPU 上优化 kernel 通常从已加载的权重开始；端侧模型被回收、每次从 flash 重启时，编译图、加载、解包与 prefill 共同决定首 token 关键路径。先物化图并按层重叠加载是合理基线；若 flash 读取仍主导，存储 bit 数可以低于 NPU 原生计算 bit 数，但必须把转换成本一起编入计划。一个条件分支按 NPU 允许的 output-channel 分配存储精度，将可变 bit 权重拆为 1/2/4-bit 片段并交错存储，CPU 用 SIMD 解包成 INT8 再交给 NPU，而不是要求 NPU 直接执行任意低 bit 格式。

更小文件不必然更快：padding 产生 read amplification，过紧编码又可能让解包成为新瓶颈；分配 bit 所优化的局部误差代理也不是端到端质量保证。执行侧把整数 matmul 留给 NPU、其他算子留给 CPU，并在依赖已满足的队列内优先推进较早 prompt chunk，空闲 CPU 只在 NPU 队列足够长时 steal 任务，避免反过来饿死 NPU。收益因此取决于 flash 带宽、prompt 长度、operator placement 和质量门槛，而非压缩比。受限 [EdgeFlow 实现](https://arxiv.org/html/2604.09083v1)还逆向使用 QNN 图格式，新增兼容性风险；平台不匹配、短常驻负载或质量不满足时，原生格式和静态图仍更简单。<!-- source-family:SF-2026-ARXIV-2604-09083 -->

执行计划还要区分“维度值动态”和“算子结构动态”。Rank 与计算结构固定时，可以把维度作为 AOT kernel 的参数，host 保留剩余 shape 约束与 guard：满足连续布局、对齐和向量化条件就走快路径，否则回退 scalar 或 native backend。未知 rank 仍可能需要 JIT，因而这种分解不是让任意动态图一次编译永久适用，而是提前固定可证明的接口，把剩余条件留在运行时。<!-- source-family:SF-2026-ARXIV-2610-10547 -->

[当前编译器对照](https://arxiv.org/html/2610.10547v1)显示编译成本下降，但其 dynamic workload 的执行速度仍低于 eager；静态与动态结果不能互相替代，也没有据此给出完整 LLM 服务优势。需要逐 shape 验证数值容差，并计 guard、fallback 与编译摊销；结构频繁改变、算子不支持或运行收益不足时，原 eager/JIT 路径仍合理。下一条 adapter 分支同样利用固定接口，不过把动态部分限定为参数值。

对静态形状、资源固定的微控制器，还可以把AOT交付边界扩为整套model-specific C产物：在融合后IR保quantization、layout和lifetime，规划I/O与activation的arena及scratch，再生成kernels、Flash常量、manifest和firmware接入壳，而不是只导出调用预写库的图。[受限编译分支](https://arxiv.org/html/2611.03710v1)把初始化/读写接口一起生成，减少解释器与库驻留，却仍依赖目标compiler/linker、driver和实际存储布局；静态lifetimes与type合法也不代替数值及in-place alias验收。

Transformer产物还须另保跨调用KV与position/reset合同：activation可重用，不表示历史可删或context无限，低bit KV、权重格式与vocabulary裁剪更是模型行为变更。所测TinyStories-v2在单核Cortex-M7上经Q4、int4KV与词表缩减后适配Flash/SRAM、约秒级一token，只证明该短context配置可运行；静态ELF占用与少量host数值样本不认证全部runtime峰值、目标DSP等价、通用文本质量或净速度。Converter/编译/烧录、state管理与量化/词表/长context回归均计费；覆盖、资源或输出质量不合时，保原runtime/已验kernel库、较高精度与原词表，按明确窗口管理KV，不由自含C或较少SRAM批准零依赖、任意MCU和无损生成。<!-- source-family:SF-2026-ARXIV-2611-03710 -->

含fallback的端侧图还可先缩小委派region，把控制流保为顺序单位，再按依赖分层，将可并行分支交给各自arena；每个arena内按liveness复用空间，跨分支仅在不并发的层级交接。[受限分支运行时](https://arxiv.org/html/2512.11532v1#S3)用估计峰值和当前可用内存贪心选择并发，其余继续顺序；branch-local resize缩小动态shape的影响域，却不证明未知最大shape、外部alias和其他进程占用都被完整控制。依赖、委派/backend、shape范围、buffer lifetime与并发集合须进入同一计划。<!-- source-family:SF-2025-ARXIV-2512-11532 -->

分支arena和并发增加同时驻留，也可能让短文本更慢或能耗更高；空闲内存余量不是OOM证书，保原图/权重也不自动保证跨backend数值相同。Offload必须共同结算launch、加速计算和双向transfer，不能从正文/附录不一致的简化阈值补通用recipe。原三Android设备/五模型和有限计时只支持受测依赖/容量取舍，不把min/max当P95，也不把不同arena/runtime口径合成普遍memory下降。分析/partition、全部arena/线程、搬运同步和数值/能耗回归均付费；容量、依赖或净质量费用失配时，保较大静态region、顺序fallback与成熟planner，不由更多并行批准无race、低能耗及服务SLO。

编译产物能否装载，还取决于它依赖的二进制接口。[PyTorch 2.6 的 AOTInductor ABI-compatible mode（Beta）](https://pytorch.org/blog/pytorch2-6/#beta-aotinductor-abi-compatible-mode-code-generation)让生成的 `model.so` 经小型 C shim 调用 LibTorch，而不直接依赖其 C++ 对象布局。该 [C 接口](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/csrc/inductor/aoti_torch/c/shim.h)使用不透明句柄和调用方显式检查的错误码，不向调用方抛异常；签名有变化时新增版本化入口并保留旧符号的签名。这缩小了需要维持兼容的运行库接口，不保证换 GPU 架构、CUDA 版本或自定义算子后同一产物仍可用。交付时仍须绑定目标环境并回归装载与输出；不兼容时保留匹配的运行库，或为新目标重编译。

### 静态图可以固定接口，而不必固定每个 Adapter 值

静态 NPU 把算子与 shape 提前编译，按任务分别构图并共享 base 权重是最直接的基线；将所有 adapter 常驻再用选择 mask 切换，则用容量换更少重编译。还有一个窄分支把同尺寸 LoRA 矩阵变成 runtime 输入：固定图保留低秩更新的算子与 placeholder shape，请求只提供对应的 adapter 值。编译计划因而拥有接口、精度与 layout，adapter artifact 拥有具体参数；换值不等于换 shape，也不能把 adapter 训练方式与执行 ABI 混为一谈。<!-- source-family:SF-2026-ARXIV-2604-18655 -->

接口相同仍不保证量化资格相同：独立训练的 adapters 即使 rank 和 dtype 相同，参数/activation 分布也未必适配同一冻结的 quantization profile。一条有限适配分支先用完整与量化模型的输出差异选择较敏感 adapter 作为校准锚，再把其他 adapter 放入这份固定 profile 的 QuantSim，以各自完整精度 teacher 输出和原任务 loss 继续适配；只有质量回归通过的 adapter 才绑定到该 graph。因此部署产物应联合保存 base、graph、各模块编码/profile 与 adapter revision，不是任意新 adapter 可以免训练热换。[QUAD 的受限手机生成模型对照](https://arxiv.org/html/2603.29535v1)支持这条接口选择，但其 base INT8、LoRA/activation INT16 不是所有对象同一 scale 的可执行配方，原 affine 记号不一致也不据此补实现；全 W8A8 有明显质量崩落。校准、teacher/训练、加载与逐 adapter 输出回归都计费，shared ROM 节约不等 peak RAM 或任意硬件端到端收益；profile 或质量不兼容时仍拆图、重校准，或保留原 precision/adapter 路径。<!-- source-family:SF-2026-ARXIV-2603-29535 -->

输入化仍有搬运、显存与后端 operator coverage 的成本。多输出路径共同 prefill 后隔离 suffix 的 KV，是另一项状态条件，不授权任意 adapter 共用 prefix cache；第45章仍负责 base/adapter/KV 身份，第30章负责低秩训练。[受限手机 NPU 实现](https://arxiv.org/html/2604.18655v1)只支持披露的1B/3B模型、固定接口与设备分支，其不同精度配置、相对评分与吞吐算式不能拼成统一加速证明。尺寸、精度或状态不兼容时应重编译、拆成独立图，或回到已验证的通用执行路径；运行时输入并不消除质量和端到端验收。

端侧视频生成的预算还须联合选择codec、去噪步数与设备映射：先用强时空压缩缩短序列，再把少数softmax夹在linear attention之间，以teacher回归/对抗/分布匹配恢复少步生成，最后按ANE支持安排4D layout与逐head计算。[受限MobileI2V分支](https://arxiv.org/html/2511.21475v1#S4)把三层代价串联，不让attention优化补回codec已丢细节，也不让蒸馏目标名称成为保分布证明；该head映射不外推GPU串行更好。Codec/shape、step与teacher版本、CoreML精度/compute配置应同产物保存，分验真实视频、完整encode/denoise/decode及热稳尾限。筛选偏向好重建的脸/航拍人口、24卡训练与全部teacher、转换搬运/回归均付费；少步仍可损FVD，attention迭代倍率不等完整I2V倍率，模块计时未闭不补齐唯一分解。复杂运动、设备或净质量费用失配时保较完整表示、更多步骤与已验后端，不由270M、720p和约两秒的局部配置批准通用实时或无损。<!-- source-family:SF-2025-ARXIV-2511-21475 -->

当输入条件改变的是可用modality，部署分支还可先选择结构，再为选定结构形成产物，而不把availability当同shape参数热换。先让backbone在缺模态curriculum下训练，另以activation–gradient saliency监督只读availability mask的observer；task路径本身不经过该gate。离线固定platform mask后，observer提出head/channel重要性，再按目标比例筛结构，成对裁剪投影与FFN并核后端可表示性。这用训练支持与额外observer换有条件的subnetwork，不是对任意checkpoint免训练或逐请求的真实能耗controller。<!-- source-family:SF-2026-ARXIV-2604-08971 -->

[SentryFuse的受限多模态时序对照](https://arxiv.org/html/2604.08971v1)支持该materialization分支；head到KV-group映射、保留单位、固定mask与模型revision应随产物保存，proxy排序不认证每个未见mask或完整dense质量。Sparse attention又是另一变化，未被显式算的query使用context替代，不能与结构剪枝合成exact保证。Checkpoint大小不是peak RAM，GPU时延几乎不变却在Pixel更明显，不能由GFLOPs比例推出各硬件同幅收益。Curriculum、saliency backward、observer训练/求值、结构重建、编译与质量回归全付费；缺模态support、合法shape或总质量—成本失配时，保留dense/静态已核分支、重训或重新profile，而不让mask与gate自签免验部署。

结构预算也可从初训成为模型读取的条件，而不只在训练后按saliency裁剪：每步采目标λ，以可训练的阈值函数和row/head范数形成随机门，联合学习任务loss与期望保留量，之后按选定λ物理切出可执行的矩阵。[受限条件门分支](https://arxiv.org/pdf/2606.28251v1)让同一父权重提供多个size候选，但单调的B-spline阈值不保证学习后的完整门概率或全部随机mask嵌套，λ也不是每个样本的精确字节预算。可先保存norm/门参数再选切片，若这些统计未预存，选择仍可能读取完整父权重；compact artifact、峰值驻留和runtime是三道独立验收。全部联合训练、多λ搜索/采样、切片、编译与质量回归均付费，低参数比例的较快点仍可伴明显PPL损失；双副本并行的speculative演示亦不授任意显存或精确采样。预算、质量或后端shape不合时，保全宽、固定裁剪/独立恢复与已验kernel，不由Bayesian或门阈值名字批准无损、免装载或Serving SLO。<!-- source-family:SF-2026-ARXIV-2606-28251 -->

若预算单位是完整Transformer层，也可先搜索保留集合，再把剩余结构恢复成独立产物：以逐层删除的输出变化初始化候选，用hard Top-K维持指定层数、soft近似传回梯度，随后用任务与teacher目标恢复。[E3Pruner的有限层裁剪分支](https://arxiv.org/html/2511.17205v1#S3)改变了模型函数，不是原图的等价lowering；单层敏感度也不保证多层删除无交互或搜索全局最优。Teacher只保存top-logits时，entropy与蒸馏只覆盖该支持，不能冒完整词表或真实关键推理标签；未唯一闭合的冻结/渐进mask日程不补为通用recipe。原/裁后层映射、搜索预算、teacher支持与恢复checkpoint须共同保存，准确率式“consistency”不等逐输出一致。预计算、搜索/恢复训练、编译及真实质量/时延回归均付费，低层数不授固定吞吐倍率；原能力、稀有推理或净费用不合时，保更多原层、较保守裁剪与原checkpoint，不由较少参数和局部TTFT批准无损或服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-17205 -->

生成模型删block还可先按输出分布代理提出排序，再分stage恢复并用kernel/梯度proxy与参数预算选候选，而不直接把低saliency当无用层。[受限entropy-guided分支](https://arxiv.org/html/2511.21122v1#S3)用Gaussian entropy差刻画变化，两个同方差不同mean的分布也可读为零，因此它不是真正分布distance或保mode证书；有限网络的NTK/ZiCo同样不代真实收敛和生成质量。原/裁后层映射、估计人口/axis、候选与恢复训练、sampler和产物版本须共同保存，分验质量反退、峰memory及完整时延。逐block前向/候选梯度、全部恢复/编译与生成回归都付费，batch256摊到每图的时间不是单请求/并发SLO。代理、质量或后端支持失配时保原层、较小剪率和独立恢复，不由更低entropy差、参数少或局部倍率批准无坍塌、无损与所有模型净速。<!-- source-family:SF-2025-ARXIV-2511-21122 -->

恢复训练的拓扑也可与删层集合共同选择，而不只先删再全量微调：一条[受限VLM分支](https://arxiv.org/html/2511.19676v1#S3)按三层窗口的前后表示相似度提出非重叠组，在组内删一层、训练一层、冻结末层，其余层保持冻结。冻结只限制参数更新，不使该层收到的输入或完整函数固定；相似度与有无冻结邻层也不是收敛证明。必须核实际删选数/新旧层映射、可训练集合、校准/恢复数据与推理长度，按相同恢复预算比较拓扑。有限Qwen3VL对照中，近邻训练的替代分支已接近该方案，较大删率仍损质量，轻删还可因视觉等瓶颈不加速；校准、全部恢复/结构搜索、编译与生成回归均计费。拓扑、能力或净费用不合时，保原层、较保守删选与经核恢复，不由冻结“锚”、少参数或平均TTFT批准普遍稳定和Serving无损。<!-- source-family:SF-2025-ARXIV-2511-19676 -->

### 当执行介质改变时，重新核对它消费的表示

前面的 adapter 输入化保留固定接口，结构剪枝则先改变模型，再形成新的可执行资产。下面再放宽一个条件：连消费权重或激活的物理介质也允许改变。它们与普通 GPU 编译不是先后替代关系，而是不同硬件约束下的分支；因此要保留每条路径的输入表示、转换成本和验证范围，不能将器件、模拟与完整服务的结果混作一种加速证据。

在模型 base 长期固定、单流低延迟且允许为该权重制专用逻辑时，可以进一步把不可变参数从存储 artifact 固化成 ROM 地址到权重 bit 的组合函数：ternary 零 bit 接地、共享布尔子表达式，非零值再进入本地 matrix-vector 计算。与可换值的静态图不同，存储布局直接依赖该 base 的 bit pattern；分布式 weight bank 配合本地计算和全局 reduction，用面积与版本灵活性换片上带宽，参数稀疏不必经通用 index 解码。但稀疏率、bank 尺寸和 routing 共同决定密度，不能从零参数比例推出同比面积节省或任意模型收益。<!-- source-family:SF-2026-ARXIV-2602-20662 -->

保留可写 SRAM adapter 能在 fixed base 外叠加低秩更新，并复用同一计算阵列后求和，却不能把 adapter 训练或纠错能力当作 base 已可重写：改变固化的 base 需要新的逻辑或芯片 revision。Adapter 与 KV 共享容量，更多低秩投影和更长 context 会增加 SRAM、面积与功耗。[TOM 的有限 BitNet-2B/FP8 证据](https://arxiv.org/html/2602.20662v1)来自 cycle 模拟、EDA 与 ROM 模块 P&R，只支持该存储执行分支，不是 fabricated whole chip、任意量化质量或零 wake 开销证书；跨 node 归一化也不等同硬件实测。Base 频繁变更、质量未经验证、SRAM 预算或芯片生产成本不合算时，可写 SRAM、外存权重及通用 backend 仍合理，冷启动和完整 request 成本另验。

可写存储也可让读线本身承担有限计数：把一个 operand 的 bits 逐行写入同列，以另一个 operand 选择读行，独立 read bitline 的放电电压再经比较器译成 ΣAiBi 的 popcount。[受限 8T SRAM 分支](https://arxiv.org/html/2512.00441v1#S2)分离读写干扰与数字 consumer，却不是两个多 bit 整数的完整加权乘积；位权、符号与后续累加仍需显式实现。更长 evaluate 会使各级全部放电，阵列扩大又压缩电压级间距，因此 reference/窗口/噪声和解码误差属于算子资格，不由电压 ordering 或单一满计数的能量 Monte Carlo 自动保证。原90nm模拟的约63ns加载/预充不能被.7ns窗口遮掉，MAC path能量也不含全部外围。写入/复用、预充/比较器、reference校准、数值/任务与真实全费回归均计费；margin、规模或精度不合时，保较小阵列、数字 popcount/成熟 MAC 与原 memory 路径，不由 read 隔离、fJ/bit 或局部窗口批准任意精度、实芯能效和 LLM 净速。<!-- source-family:SF-2025-ARXIV-2512-00441 -->

专用逻辑也可以在训练时就是模型的候选算子，而不先训练矩阵再编译成门：为少量binary输入的一张LUT保留可学习truth-table值，用多线性插值定义连续输入下的输出，使梯度可回传；输入回到binary角点时，执行退化为直接查表。[FPGN的受限分支](https://arxiv.org/html/2607.08427v1#S3)再以annealing和binary finetune接回硬LUT，并共同选择局部连接、line buffer与register布局。可微relaxation不保证优化到全局最优，训练输出接近硬表也不取代硬化后质量回归；外层heuristic与固定候选inner MILP只有各自限定的选择范围。LUT数量、扇入/布线、训练与硬化、综合/P&R及完整IO共同付费，post-P&R时序和估功不是实板或大模型服务测量。质量、布局或总费用不合时，保原矩阵/量化模型、成熟FPGA数据流与通用backend，不由减少乘加或极低逻辑延迟批准任意模型替换。<!-- source-family:SF-2026-ARXIV-2607-08427 -->

专用逻辑的输入编码也必须进入执行图，而不能只比较网络内部LUT：对每个非均匀阈值分别比较、产生thermometer bits，再消费于LUT、popcount与argmax，会增加原PEN之外的逻辑；阈值量化后的短微调又会改变质量与资源点。[受限DWN对照](https://arxiv.org/html/2512.15251v1)因此重排的是带输入编码的Pareto，而非证明全部资源都变差。20到64个LUT是3.2倍总量、增加220%，不能照搬“增加320%”；另一规模仅1.41倍，部分PEN微调的latency还优于TEN。应共同冻结阈值/位宽、网络、恢复训练与器件，分验准确率、LUT/FF与完整IO；Vivado OOC的目标频率和综合时序不是实板吞吐或功耗。全部编码、量化/微调、综合和板级接口验收费；质量、布局或总费不合时保原编码、成熟矩阵/FPGA数据流，不由省乘加或局部综合数批准LLM净速。
<!-- source-family:SF-2025-ARXIV-2512-15251 -->

固定连接还能把“剪多少”与“怎样折叠计算”联合选择，而不只把既定稀疏权重交给通用跳零engine。在静态dataflow分支中，先用逐层计算/资源估价定位当前吞吐瓶颈，再在PE、SIMD与展开配置内比较稀疏或较密集候选，对适合的层重剪枝和微调、不合适的层保dense，使固定连接由生成的硬件消费。[受限FPGA对照](https://arxiv.org/html/2511.03079v1#S2)支持这种模型改动与执行计划的共同搜索，但启发式停止不是全局最优，稀疏率也不直接等面积、latency或throughput；LeNet5局部表同时有精度损失。模型/量化、连接pattern、各层folding和目标器件须共同冻结；估价、搜索、微调、综合/布局布线、搬运与独立质量回归全部计费，不能由ONNX成本估计代签真实实现或大模型服务SLO。支持、质量或完整预算失配时，保原dense层、已有folding与通用稀疏backend，不让较小LUT或吞吐比批准无损、动态pattern免索引或跨平台普遍收益。

<!-- source-family:SF-2025-ARXIV-2511-03079 -->

即使搜索已包含硬件资源，候选被正式综合后也可能有不同的资源或时间顺序。[SNAC-Pack 的受限 HLS 反侧](https://arxiv.org/html/2512.15998v1)中，较低平均资源代理最后得到更多 LUT 和 FF，却减少 BRAM；周期数更少的候选，综合报告估计的纳秒延迟和启动间隔反而更大。较短周期数不替换该实现的时钟，平均代价也不能替各受约束资源签字，而且搜索后继续剪枝、微调和量化改变了被比较的产物。应分别记录目标器件、代理及其输入、搜索/最终模型身份、综合估计与板上验证，只有同一最终图能联合比较精度、资源、时间和吞吐。搜索的少量训练、配套 QAT、全综合/布线和实际 IO/任务回归均费；目标资源或时序失配时保真实综合对照、原合法计划及实板验证，不把较好的代理、较少乘法或较低 cycles 批准完整净速。<!-- source-family:SF-2025-ARXIV-2512-15998 -->

若不希望每次改变pipeline与batch分组都重新配置FPGA，还可固定异质计算阵列，把部署选择放进各PU的load、compute、store指令程序。编译器按受支持算子和测得时间把拓扑序切为连续子图，再分别安排权重预取、tensor的循环buffer与HBM channel；生成的程序同时拥有节点映射和同步次序。[一条受限指令协调分支](https://arxiv.org/html/2511.15505v1#S3)让producer通过REQ声明某个BID的数据可读，consumer以ACK归还该slot的复用资格，WAIT满足后清除对应状态；快stage等待下游ACK时，反压还会沿store、compute、load传播。因而可替换的不只是节点分组，buffer数量、BID循环、初始化资格和完整读写依赖也须随同一计划发布，不能由一个更高利用率的映射代签无冲突执行。

这里不改硬件指令逻辑，不等于任意在途请求可免费热切换：原路径先离线生成并由host装载程序，再启动执行，未给跨计划的排空与原子切换保证；局部FIFO也不证明任意竞争下永不阻塞。原INT8 ResNet-50/Alveo U50对照只说明固定阵列上不同pipeline与batch组合的取舍，连续分区和逐层执行仍可能损失机会，更多batch亦会增加等待；跨器件归一化与沿用旧基线的功耗假设不认证同配置能效或LLM服务SLO。模型量化/质量、profiling、编译与设计空间搜索、权重和buffer驻留、程序加载/host搬运、同步及完整回归都应计费。算子、容量、依赖或净收益不合时，保留已验固定mapping、原硬件配置或成熟通用backend，不因可编程协调就更换所有执行路径。

<!-- source-family:SF-2025-ARXIV-2511-15505 -->

三值linear与多bit attention也可共享执行原语，而不各造一套专用阵列：把非零三值weight解释为加减向量，把query或概率的非零bit解释为带shift的向量更新，复用条件累加fabric；prefill按token复用weights，decode再按当前query组织读取。[受限共享数据通路](https://arxiv.org/html/2610.34824v1#S3.SS2)改变的是表示如何映射同一consumer，不让跳零比例自动成为吞吐比例，也不是将attention数值都改为三值。

Native paged-INT4路径还可先从每page的min/max元数据挑K页，读取候选K并缓存QK score，取得global max后再回读一次生成bin/mass histogram，按bin界筛候选V，避免另存一份低精度K并反复重扫；sink/recent也须计入page预算。候选内mass与量化bin不保证保全原context的概率质量，省K/V访问仍须付metadata、scoring缓存、选择、稀疏冲突FIFO、重排/累加与所有未量化算子。模型/quantization、稀疏质量、存储或总预算失配时，保原dense或固定较宽预算、独立linear/attention路径与通用backend，不由共享PE、少bytes或硬件估价批准原模型无损、实芯性能或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-34824 -->

共享数据通路之外，格式也可按operand的角色共同选择，而不要求weight、activation、KV与softmax概率都用同一种低比特数。一个[P3-LLM受限分支](https://arxiv.org/html/2511.06838v1#S3)为它们分别配置可表示值与缩放，把预填充得到的K通道尺度保留给decode的Q消费，并按KV是在RoPE前还是后缓存，决定QK留在通用核还是进入近存计算单元。这把数值产物、阶段状态和算子放置绑在一起，不是只换存储dtype；prefill范围不保证后来的key永不越界，长context也不使所有RoPE角都小。概率原本非负且不大于一，可支持无sign格式，但与V的scale融合后仍可能越过一，后续归一与结果回乘、zero-point和高精度softmax/RoPE不能静默省掉。应共同保存各operand格式/rounding、尺度来源与有效时钟、KV位置接口、NPU/PIM分工及真实模型质量；更少bit或乘法不保原softmax、行和与完整输出等价。全部量化搜索、prefill统计/元数据、搬运、归一/dequant与独立质量/硬件回归均付费；综合/周期与缩放面积能耗只是模型化证据，不由局部倍率认证实芯或SLO。数值、格式接口或净质量费用失配时，保较宽precision、原NPU/通用backend与已验分阶段路径，不以hybrid-format或iso-compute名称批准无损、严格等面积和普遍加速。

<!-- source-family:SF-2025-ARXIV-2511-06838 -->

将计算换到光学介质时，仍要把存储的线性关联与归一化读出分开。一个受限构造用两层hologram把二维输入映到一维code，再重建二维输出；在code正交和录制关联正确的理想条件下，中间先恢复各key相关系数，再经global softmax组合value，才对应attention的一次检索。中间非线性并不是光传播自动免费提供，code模式、Bragg选择性、有限孔径与串扰还会限制可用关联数量；不能把数学吸引子容量当作有限器件的免费存储。

[该器件方案的证据](https://arxiv.org/html/2606.18492v1#S4)只在宏观差分cell展示接收、共模抵消和可独立调节的存储衰减，尚未把状态调制光学性质、两层读出和softmax集成为完整检索器。自供电cell的预算也不含probe与读出放大，写入/校准、code与光路、非线性、完整读回及数字接口都须计费。器件模式、数值精度、可写性或全费未闭时，保已验数字attention/GEMM和通用backend，不由单cell、理想代数或估算能耗批准完整模型加速与部署。

<!-- source-family:SF-2026-ARXIV-2606-18492 -->

光学执行也可以只承担 actor 的一个线性层，让数字训练和电子神经元继续留在别处；先映射并校准，再回到数字侧适配，是另一份混合执行合同。[受限 SNN–TD3 原型](https://arxiv.org/pdf/2512.00427v1)只把一个 16×16 中间层接到光学矩阵，离线输入输出匹配不等整条 policy 或机器人闭环已经在物理片上运行，映射后的再训练也不能被省成单纯执行介质收益。<!-- source-family:SF-2025-ARXIV-2512-00427 -->

光学层的 picosecond 延迟或 TOPS/W 不覆盖 FPGA、激光/转换、温控、host 和全部非线性/反馈；应分别验光学误差、全动作数值与真实任务时限。训练/映射/校准、全部光电转换和控制回归都计费，原有限任务/比较配置也不授普遍收敛因果。数值、整机预算或控制支持未闭时，保数字 actor、较窄已验混合层与独立 controller，不由一层物理计算批准完整推理净速、节能和实体安全。

专用执行介质还可以直接承载随机更新，而不只加速确定乘加。把一次复杂分布生成拆成多个去噪条件，再让每个条件由含binary可见与latent变量的局部能量模型表示，便可按二部图两种颜色交替更新；物理随机原语根据局部加权场产生下一bit。[受限概率计算分支](https://arxiv.org/html/2510.23972v1)将denoise条件、Gibbs迭代与晶体管RNG分成三层：测到原语的随机响应，不等完整阵列已采到目标分布；权值、偏置、noise相关、settling与读写日程共同决定实际transition。条件数、latent容量和每条件更新次数必须绑定到生成质量，更多latent配固定预算仍会退步，不能由局部并行宣称消除了混合压力。

低维feature的自相关短，只说明该观测看不出慢变化，最慢mode若与它正交便会被漏掉，不能当全分布mixing上界、独立样本或无偏梯度证书。原语实测、器件/阵列物理模型与GPU上的生成模拟须分账；小型二值图像的四数量级能效是系统分析预测，不是完整芯片电表结果，GPU FLOP估价亦非所有对照等质量实测。全部训练/采样诊断、阵列校准、权值编程刷新、存储/clock/通信、host与可能的codec和独立质量/分布验收都计费，不让chip-edge下界吞掉外部支出。混合、数值或系统预算不合时，保GPU已验采样、较小条件模型或明确hybrid，不由单RNG、短自相关、FID或器件估算批准完整模型替代和生产能效。

<!-- source-family:SF-2025-ARXIV-2510-23972 -->

### 静态图还要容纳不规则 KV 重算

固定 shape 的静态图并不要求选择性 KV 重算只能回到全量 prefill：动态输入可以切成固定容量 chunk，padding 后用 valid mask 排除无效位置，并强制选择真正末 token 以形成生成 logits；选中位置经过 gather、计算与 scatter 更新原 cache。比较 KV deviation 所需的数值范围又与普通 activation 不同，必要时让差值和 Top-K 使用较高精度，而非沿用一套整数校准。此处的 non-prefix 选择性复用仍是近似分支，静态形状适配本身不授予状态等价保证。

各类 token 分别调用图最简单，却可能产生大量半空调用；新 token 总须重算，因而可以在容量与重算比例约束内并入相邻选择性重算图，再按实测 per-call latency 用动态规划选择 chunk 组合。目标是在 padding 与调用的取舍中最小化所测 graph latency，而不只是最大化复用率。[Dynamic Flow, Static Graph v1 §4/7](https://arxiv.org/html/2609.34727v1)的有限 Qualcomm/小模型结果仍有 QA 质量下降，完全复用虽快却更差；线上须计 KV 搬运和 pipeline，离线 graph compilation、profiling 与跨平台重校准则另作摊销。形状或比较精度不支持、质量门失败、收益不足时，保留 exact prefix reuse、full prefill 或已验证的动态 backend。<!-- source-family:SF-2026-ARXIV-2609-34727 -->

固定 shape 也不要求把每一步缓存决策重新编进完整 denoiser。可以让 host 保留采样循环和预测输出历史，另把输入投影与首 block 的归一化/modulation 编成浅层 probe：在 device 比较新旧 feature，经 input–output aliasing 原位更新旧 feature，只返回一个 scalar，由 host 决定本步全算或近似复用。编译产物仍绑定 shape、dtype、并行与 compiler，缓存阈值不必改图；有效 text 长度可另作为 runtime 边界，须在 softmax 统计前排除 padding。分布式 joint attention 还须只计一份 replicated text，不能相加各自归一化的分片输出。<!-- source-family:SF-2026-ARXIV-2610-23047 -->

[受限 AOT diffusion 实例](https://arxiv.org/html/2610.23047v1)中，device probe 便宜不代表信号可靠：Wan 的拟合 R² 仅0.13，adaptive 也非各模型最优；Ring 的 text-padding 路径尚未实现。计划还须同时通过编译 host 内存、程序/缓冲 device 容量和所有常驻组件共存条件：一个并行配置会因额外43MiB装不下，另一些先耗尽编译 host 内存，常驻 Wan 又因 VAE 被挤到 host 而整体更慢。单 Trainium2、固定 shapes 与少量重复下的 kernel、加载和缓存收益分账，PSNR/LPIPS 对同模型全算输出不等独立质量或服务 SLO。编译/校准、probe/状态、collectives、加载与 codec 全付费；信号、padding 或容量不支持时保留全算、已支持并行、分阶段加载与重新编译，不由少 forward 或进程常驻自动批准净加速。<!-- source-family:SF-2026-ARXIV-2610-23047 -->

## 三类基础优化

第一是 operator fusion。把连续的小算子合并成更大的 kernel，减少中间 tensor 的 HBM 往返，也减少 kernel launch overhead。

第二是 constant folding。在编译或构图阶段把只依赖常量的表达式提前算掉，避免每次请求重复执行。

第三是 scheduling optimization。根据依赖关系安排算子执行顺序，让可并行的工作更充分地利用 GPU。

这些不是 TensorRT-LLM 独有思想，而是高性能推理系统的通用原则。TensorRT-LLM 的意义在于把这些原则和 LLM 特有结构结合起来：attention、KV Cache、GEMM、collective communication、quantization、batching。

三者分别减少跨 kernel 的物化、重复求值和依赖以外的等待，但都要消费上一节明确的语义与资源条件。融合不能覆盖 producer 尚未完成的结果，常量必须在 artifact 生命周期内确实不变，调度也不能把 buffer 尚未释放的时间当作可用空隙。接下来先看这些条件怎样进入低层计划，再看 launch 开销主导时为何需要另一种执行组织。

再看那四行投影。若投影后逐元素加偏置，且中间结果没有其他读者，内核可在写出前加偏置；若先把权重转成所需布局，只有权重和目标布局都不变，才可将转换移到构建期。若运行时要换权重版本，不妨让当前投影和下一版的转换并行，但两者不能同时改用同一份缓冲。前两项分别少做一次中间写读、少做重复转换；第三项并没少做计算，只试图隐藏等待。

### 融合范围与调度粒度都受真实资源约束

常规 RMSNorm 可以按行并行：有许多行时，每个工作组处理一行，归约和逐元素缩放留在组内。只有一行时，按行分工会让很多计算单元闲置。若这一行正由 Add 分块产生，不必把两个算子完全合并：让每个 Add 工作组写回结果的同时保存本块的平方和，后续 RMSNorm 汇总各块的部分和，再让多个工作组缩放同一行的不同区段。

[llama.cpp 的 Vulkan 实现](https://github.com/ggml-org/llama.cpp/commit/611f419cff11e4952228162a1c44cb35dff2274a)改变的是并行粒度，不是取消整行归约，也不是把整个中间结果放进片上内存。部分和缓冲区要分配、初始化并同步，后续各组也要读取和归约；已有充足的行间并行、没有匹配的生产者或后端不支持所需归约时，普通按行方案仍合理。作者的 Decode 对照还包含循环展开，不能把整体变化归给这一步；更换归约顺序也应与参考实现做数值回归。<!-- source-family:SF-2025-LLAMA-CPP-15281 -->

如果仍保留两个 kernel、还想让消费者在整个生产者结束前开始运行，就要分开两个条件：生产者能取得执行机会，以及消费者所需的数据块已经就绪。[cuSync 的 CUDA 示例](https://arxiv.org/pdf/2305.13450v1#page=5)让消费 stream 上一个小的等待 kernel 先确认生产者已启动，再由各消费块检查对应 tile 或一组 tile 的就绪信号。第一个信号只管启动，不表示数据已写完；只有第二个信号而不保证前进，消费者可能先占满可用 SM，自旋等待一个跑不起来的生产者。较细的信号能提早处理就绪块，也多付标记更新、同步和驻留成本；省掉启动等待只在已核实的同一 wave 资源条件下成立，不能凭提交顺序推断。重叠摊不回这些代价或无法保证前进时，保留显式顺序或使用已验证的融合。<!-- source-family:SF-2023-ARXIV-2305-13450 -->

跨算子的中间值超过单CTA shared memory时，融合边界还可以扩大到block cluster，而不立即落回HBM：把DSM同register/SMEM一起纳入cluster与block tiling、循环及容量计划；producer若沿K分片，须先以all-exchange完成加和再进入所需activation，gated并行支路则在各支完整结果及相应SiLU之后交换相乘，consumer阶段再shuffle共享中间块，store阶段按输出关系reduce-scatter及必要的跨cluster TMA atomic合并。[受限FlashFuser分支](https://arxiv.org/html/2512.12949v1)由此把共享介质与相位collective共同编进fusion plan，不能把可见性、参与组或完整积累交给较低cost自动豁免；具体cluster共享的生命周期见后文。容量与带宽近似只筛候选，离线编译/实测少量候选后，runtime按M区间查已编译计划，不是任意动态shape全局最优。更大cluster的DSM带宽可能更低，compute-bound形状也少获益；单H100形状集的跨baseline倍率混合搜索与介质变化，primitive又排除global搬运，不能替完整模型净收益。候选搜索/编译/profile、spill、DSM/TMA/barrier/atomic及数值和整模型质量回归均付费；容量、相位、精度或摊销不合时，保单CTA局部融合、显式HBM中间量与成熟库核，不以少offchip流量批准通用无损、跨拓扑或服务SLO。<!-- source-family:SF-2025-ARXIV-2512-12949 -->

稀疏表达式跨边界融合时，减少中间tensor还不够，必须保住各operand的坐标遍历顺序：同一tensor的不同用途可成为不同view，把storage mode与用户dataflow顺序共同存入partial-order graph；有冲突时保留转置副本或缩小融合区，而不是让更低估价覆盖合法性。[受限dataflow编译分支](https://arxiv.org/html/2511.04768v1#S5)再用iteration行、tensor-view列及可延后解析的stream引用组织lowering，使factored迭代与计算交错，避免先物化全局坐标空间。它用更多IR/约束和搜索状态换少搬运，full fusion仍可能因重算变慢，更多并行还会复制硬件；cycle模拟与BRAM内小kernel的RTL趋势不认证整模型实机或GPU服务加速。调度/编译、view转换、buffer、额外计算及数值回归均计费，顺序、资源或净收益不合时保留局部融合、显式中间量和已验backend，不从较高operational intensity批准任意整图融合或全局最优。<!-- source-family:SF-2025-ARXIV-2511-04768 -->

规则 hot loop 的调度还可下沉到硬件，而不只在软件里展开循环：进入循环前配置 start/end PC、计数与 tail mask，让 fetch 侧按嵌套状态恢复活动线程；对线性 stride 的 operand，另以每 warp 的指针和 FIFO 提前取数，在 issue 时直接供应而不绕经普通寄存器。只有所需线程的 operand 都 ready 才能发射，缺数据便换 warp 或等待。循环控制与数据流各有状态和就绪前沿，减少地址/分支指令不允许跳过它们。<!-- source-family:SF-2025-ARXIV-2512-00032 -->

[受限 RISC-V GPGPU 设计](https://arxiv.org/html/2512.00032v1#S4)要求 loop 内分歧在规定的 join/end 边界闭合，间接图访问也不能直接使用线性 streamer。收益还共同来自更多 cache ports/banks，不能全部归控制器；FIFO、CSR 配置、仲裁、供数、RTL/编译与完整质量验证都付费，cycle model 和综合面积不是实芯或 LLM 服务测量。多 port 可能大增面积而只少量提速，bank conflict 与小循环也会抵销收益。访问、mask/上下文生命周期或预算不合时，保普通指令/软件循环、原 LSU 与成熟 kernel，不由指令数减少或局部平均加速批准任意程序、同资源最优和服务 SLO。

融合计划也可以在host程序编译时形成，而不等请求到达后再构造kernel source。一条C++分支把表达式结构编码成template类型，递归生成skeleton kernel的参数、边界与element-access宏，将需要的融合source嵌入产物；它消除的是运行时表达式source构造，不是GPUdriver首次编译，更不是所有算子或任意整图都能融合。[Bandicoot的受限FP32对照](https://arxiv.org/html/2604.22242v1)仅测RTX4090/CUDA两次warmup后的有限表达式，原文矩阵容量单位还与行列/设备条件冲突，不据此签发首次请求、完整模型或跨vendor性能。表达式实例化、编译、driver与后端覆盖均计费；结构高度动态、编译难摊销或数值/资源回归时，保留runtimeJIT、成熟库kernel与局部autotune，不把较少runtime scaffolding当零冷启动成本。<!-- source-family:SF-2026-ARXIV-2604-22242 -->

当图需要跨设备切分时，融合还会改变放置的选择空间。先按目标后端认可的规则，将可共同执行的算子组变成一个节点，再比较设备显存、运行代价和节点间搬运，[Moirai 的原型](https://arxiv.org/html/2312.04025v1#S3)展示了这种做法。粗图能让离线搜索少处理一些节点，也保住了组内融合机会，但组内原本可跨设备的切法可能因此消失。换后端或设备后，应重新核融合条件与实测代价；分别计离线搜索和线上执行，组太大或收益不稳时保留细粒度图与已验分片。这里是图到后端的设计选择，不是 TensorRT-LLM 调度功能。<!-- source-family:SF-2023-ARXIV-2312-04025 -->

### Lowering 与低精度执行都需要可回归的 Commit Boundary

手写 GPU kernel 把语义、schedule 与目标硬件揉在同一份代码里，局部极致却难复用。受约束的 source-to-source
lowering 让高层程序保留语义，变换规则逐步提交 layout、memory 与 CUDA 实现；编译通过只是第一关，数值等价和真实
workload 性能回归才拥有 artifact commit。收益是复用与可移植性，代价是目标相关假设、变换交互和验证矩阵扩大；
规则无法证明或 regression 失败时，应回退已知 kernel。exact-v1 只支持作者 §5–7 的变换与评测，不构成通用编译收益。

<!-- source-family:SF-2026-ARXIV-2605-13864 -->

跨机器交付还可以把不可逆特化推迟到实际部署，而不只让单次编译保留更多候选：在分发产物中保存source、构建配置/依赖与目标选择接口，到目标环境再确定flags和后端；若编译器允许可靠保留未降到底层的表示，可另存可复用IR，复用此前编译工作后再lower/link。[一条受限Source/IR容器分支](https://arxiv.org/html/2509.17914v1#S3)由此区分分发身份和目标特化后的执行身份；普通runtime hook不能恢复已经被早期编译丢弃的选择。但C/C++的types、headers、intrinsics仍可能使IR按architecture分份，专有IR/自定义target/驱动与ABI也限制重用，不能把LLVMIR或OCI外壳称为任意vendor通用binary。语言模型从构建脚本提出的flags只是一份待验配置，语法归一、较少translation units和近native局部时间都不认证完整build、网络/分布式行为或净冷启动收益；自动依赖组合与IR metadata标准化若仍是提议，也不能当已交付能力。应共同绑定source/toolchain、原配置到目标配置的差额、IR/依赖、目标hardware/runtime和最终image digest，计入解析/人修、配置枚举、preprocess/编译/链接、缓存失效与下载安装及真实workload回归。目标、依赖或预算不合时，保留完整source重建、已验specialized image或native工具链，不以一次可构建或单机相近速度代替最终执行许可。

<!-- source-family:SF-2025-ARXIV-2509-17914 -->

Lowering 前也可能需要先恢复高层计算意图：对受支持的 OpenMP 循环，可从输出逆向建立值依赖，将独立 iteration 中的运算提升为 tensor/TOSA 的 value semantics，再逐步分解为 AIE 的 kernel、memory、stream/FIFO、placement 与 DMA，而非先物化成低层指令后再猜测整体计算。这是一条受语义和硬件约束的分支，不是任意循环都可 tensor 化：atomic 不支持时退 CPU，每个 compute tile 至多2入2出及片上容量限制执行图，所述工具链还需 vector-C++/后端编译交接。[有限 XDNA-v1 对照](https://arxiv.org/html/2605.03566v1#S3)包含 host/device 传输，但自动 gemm 仍慢于手写路径，softmax/l2norm 也可慢于 CPU；较少代码不保证速度，CPU naive gemm 与跨表精度说明亦不足以认证成熟库优势。IR变换、placement、编译/配置、搬运和数值/并发回归都付费，不可由 kernel 均值外推 LLM serving/SLO；依赖、端口、数值或总费用不支持时，保留 CPU、手写/库 kernel 与原 lowering，不以可编译替代最终 artifact 验收。<!-- source-family:SF-2026-ARXIV-2605-03566 -->

给可放得下的权重选择常驻策略时，编译器还要决定谁负责跨算子搬活跃数据，而不是让每个 kernel 都重复搬同一份权重。[AIE4ML 的受限执行图](https://arxiv.org/html/2512.15946v1)在量化与 packing 后，分别规划计算 tile 的权重装载、累加/广播路径，以及 memory tile 的重排、读写缓冲和层间流；布局合法后才生成目标工程。权重能常驻取决于形状、容量、精度与复用，batch 1 的加载、对齐和 padding 仍可支配有效利用。应绑定量化参考、物理图、buffer 和装载阶段，分别检查 bit-exact、目标设备算子及端到端。模拟的周期/吞吐只是选图依据，跨型号功能检验不验证同一个实机性能，满批的输出间隔也不是单请求完成延迟。量化、packing、搜索/编译、权重装载与全部主机和实际硬件复验都计费。片上容量、图支持或输出质量不合时，保非驻留/已验布局、原参考与实测前的保守能力声明，不由器件占用或模拟 TOPS 签发生产 SLO。<!-- source-family:SF-2025-ARXIV-2512-15946 -->

Layout合法性还应区分索引空间：logical或thread-value映射需要覆盖其完整扁平域，physical映射则需要无alias，除非明确标出供多线程读取的复制；读取broadcast不能取得多线程写同地址的许可。先组合完整tile view、再取thread/warp restriction，可避免把稀疏slice当作仍可组合的完整空间。合法组合不一定仍能写为shape/stride layout，识别失败时可退普通索引算术，而不是强制生成affine式。这个typed分支增加表示和生成成本，不消除数值/并发回归；[Layout Algebra v1](https://arxiv.org/html/2610.13679v1)的证明只覆盖其定义与decision procedure，CuTe对应/部分restriction仅经有限测试，没有编译后GPU速度或任意overlap/race保证。广播写、partial-overlap或模型外转换仍保原库/显式索引及独立kernel验证。<!-- source-family:SF-2026-ARXIV-2610-13679 -->

索引映射还可以跨过独立的数据搬运算子，而不只描述一个 tile 的布局。一个编译分支把中间 tensor 表示成映射函数与 physical tensor pointers：逻辑读写经映射到实际来源或目标，组合多个 view 后，在已有 compute kernel 的 global-memory I/O 边界生成访问，而计算主体继续保留。Producer 输出或 consumer 输入可选择虚拟化，但外部输入/输出仍物理保存；同一个索引不能沿互斥策略落到不同地址，别名、读写依赖和底层存活也不能由“virtual”省略。<!-- source-family:SF-2026-ARXIV-2604-09558 -->

[虚拟 tensor 的受限编译对照](https://arxiv.org/html/2604.09558v1)将可选映射放入 opportunity graph，按合法组合与测量成本作 greedy 选择，不证明全局最优或所有搬运消除都更快。映射要接入 kernel 的读写路径；contiguity、最小传输粒度、index arithmetic 和更慢 compute kernel 都可能抵消少物化，H100 的强制优化对照也有反退。Decoder/block 的有限结果不是完整 serving/SLO，profiling 与编译费用仍须摊销；不合法、目标 kernel 无法消费或净费用退步时，跳过该变换，保留显式 materialization、既有 fusion/layout 与已核访问路径，不从更少中间 bytes 推出零搬运或无修改接入。<!-- source-family:SF-2026-ARXIV-2604-09558 -->

高层IR到目标指令的路径也可以只补缺失的一段，而不替换整个应用工具链。对packed GEMM，一条受限分支先声明microtile、数据类型和目标向量长度，在IR中显式保存内存指针/offset、跨循环accumulator与vector-length bound；再把memref地址、SSA loop-carried state和目标vector操作分别降为C指针、可变循环变量及opaque intrinsic调用，交给已有C编译器生成RVV执行代码。外层packing和宏kernel继续复用原实现。这样可移植的是生成与接入路径，不是任意layout自动等价、所有向量宽度共用最佳tile或一个binary适配全部平台。<!-- source-family:SF-2026-ARXIV-2603-17800 -->

[MLIR–xDSL的有限实机对照](https://arxiv.org/html/2603.17800v1)只在两种RVV1.0宽度的单核FP32上比较microkernel、完整GEMM及BERT派生矩阵shape；自动lowering与tile选择共同变化，不能把GEMM收益授为完整BERT服务加速。独立microkernel的最佳配置与含packing/cache的宏kernel不同，须按最终workload重新验收数值和性能，并绑定compiler、flags、目标宽度与内存布局。生成、搜索/native编译、部署和packing都付费，混合精度、其他算子与自动packing仍不在已证范围；类型/地址或最终回归失败时，保留原BLAS、手写intrinsic和已测target-specific kernel，不凭可编译C签发跨平台质量或SLO。

指令接口也可以把请求tile与硬件实际授予的tile分开，而不把某个阵列形状写死进程序：以向量寄存器文件同时承载matrix与vector状态，软件请求M/N/K形状，指令按寄存器容量、元素与累加宽度返回可执行的shape，外层循环必须用实际返回值推进。[MTE的受限提案](https://arxiv.org/html/2507.03522v1#S3)再以row vectorlength与column mask处理尾块，使矩阵结果可直接进入同文件的向量逐元素消费；共享存储减少一类跨文件转移，不等零搬运或现有ISA无需改硬件。Lane间operand广播、decode/CSR与systolic或vector执行路径仍需实现，mixedprecision的B布局和最大geometry也随输入/输出宽度变化。请求、granted值、packing、mask、寄存器生命周期与JIT/unroll必须共同绑定；容量或shape错用可能漏算、越界或覆盖未完累加。Trace模拟、与既有机器局部校准及面积/能耗模型只支持设计取舍，不能当新芯已制造，按算子占比推模型速度也不是完整服务测量。全部硬件与工具链接入、JIT/packing、寄存器/控制和数值/完整workload回归都计费；目标扩展不可得、布局或净费用不合时，保原RVV/BLAS、已验固定tile和高精度路径，不由可移植shape或共享文件批准跨平台同速、质量无损和生产SLO。
<!-- source-family:SF-2025-ARXIV-2507-03522 -->

同一向量target下，窄storage dtype还须核到实际lowering，而不能只看“vectorized”成功：缺少相应ISA feature时，bf16可能由scalar装载/位移再拼vector，fp16可能逐元素调用软件widening；加上真实硬件支持的窄类型扩展后，才可能换成scalable vector路径。[受限RVV对照](https://arxiv.org/html/2611.03917v1)还发现，同一remark通道会混报可由target feature解决的限制和仍存在的mixed-precision转换成本，不能把两者都当固有慢或用flag虚构硬件能力。应绑定dtype/accumulator、ISA/ABI、compiler与assembly路径，分别验数值、运行库、真实硬件和完整workload；QEMU guest指令数下降不等实机加速，host计时也主要反映emulator实现。编译/分析、load-time转换及内存增量和回归均计费；feature、数值或净收益不合时，保原fp32/已支持整数、已验库或手写路径，不由更少输入bytes或可编译批准普遍窄精度收益。<!-- source-family:SF-2026-ARXIV-2611-03917 -->

把GEMM tile交给端侧NPU以前，layout还须分别落到各级DMA实际能表达的索引：同一五参数重排，可能须先用memory tile的四维寻址搬到中间布局，再用compute tile的三维寻址完成下一段，32bit粒度以下还要core内shuffle。[Ryzen GEMM的受限分支](https://arxiv.org/html/2512.13282v1#S4)因此把数据变换、L1占用与kernel选择共同规划，而非由单core最高TOPS决定全阵列方案。有限buffer descriptor还会限制能排队的搬运：按已完成output回收对应输入/输出BD、改计数后续排队，可减少全设计重配置；其合法性仍依赖完成事件覆盖全部相关读写，不能从一份output完成推出任意在途DMA都可覆盖。应绑定target代际、DMA维数/位宽、buffer/BD依赖、layout和数值类型，分开单core trace、含dispatch的系统wall与新设计装载。INT8不同输出宽度、BF16经BFP16路径以及padding/shuffle都有质量与费用责任；所有编译搜索/profile、hostbuffer、重排/搬运、BD更新与完整数值/模型回归均付费。支持shape以外、依赖或净费用失配时，保固定已验layout/较少在途块、完整排空重配置和成熟GPU/CPU库，不由局部BD overlap或GEMM利用率批准全NPU、全精度和LLM服务净速。<!-- source-family:SF-2025-ARXIV-2512-13282 -->

数值结果相同也不意味着同一个内存访问 protocol：重复、倒序或跨步读写，在已有 HLS 后端可能无法触发 burst。一个受限转换分支把 producer/consumer 的索引序列、buffer 保存的值和 stream 先后关系写入 pre/postcondition，先插入复用 buffer 消除重复 off-chip 读，再仅在对应访问可验证时把 array 替换为 stream，并同步修改 host 数据交付。这把“能否替换”从表面 loop 语法变成协议关系；[Relational Hoare HLS 的受限接口](https://arxiv.org/html/2601.09217v1)不由形式化名称授权任意 C++、浮点或并发 GPU 程序，验证条件不能成立时仍保原 array。<!-- source-family:SF-2026-ARXIV-2601-09217 -->

当前自动化只覆盖受限 linear 访问和 loop invariants，column-major 等模式仍不支持；buffer 增加片上容量，stream 与 DMA 也可能为恢复 burst 多传 unused words。真实 FPGA 的小 kernel 对照有改善，也有原顺序路径或 GEMM 其他瓶颈无收益，故 bytes 下降、形式化许可和最终 artifact 性能分别验收，solver、host/DMA、综合、BRAM 与完整执行费用都需保留。访问/alias 条件、有限 FIFO 或目标 backend 未验证时，保留原 array、手工 HLS 与已测 kernel；只把可证的 protocol 变换交给后端，不以作者的抽象 state 模拟取代实际硬件与 LLM workload 回归。

静态全流水的 FPGA 分支还可以把固定点算术本身作为低层 IR，而不是先套模型层模板：保留运算依赖、异质位宽及显式量化/溢出语义，以 affine arithmetic（不适用时退 interval）追踪增长并收紧中间位宽，再让同一算术结构供白盒 LUT/组合延迟估价与 RTL/HLS lowering 消费。位宽优化先要保持原模型的 bit-exact 数值行为，估价则仍须由实际 post-routing 验收；前者正确不保证后者精确。用户未显式限制的中间位宽可能不可综合，拟合微基准的结构成本也会漏掉拥塞、clock target与跨SLR影响。受测神经网对照只支持该静态kernel分支，未routed baseline不能比较实测latency，重新拟合的树模型也不是同一bit-exact模型；动态shape、PE reuse及LLM服务不在已证范围。Tracing、位宽分析、估价校准、完整综合与布局布线均付费，数值或物理回归失败时保留原位宽、成熟层模板或手写HLS，不由更小IR成本签发端到端服务收益。<!-- source-family:SF-2026-ARXIV-2610-04808 -->

模型编译器与设备执行壳也可以分层复用：先由已有工具把受支持网络转换为计算IP，再将该IP作为可重配置应用接入shell，由后者承担host接口、搬运与实际执行，而不是让shell重新拥有模型lowering。一条受限FPGA路径让host直接stream进入模型，绕过先复制到HBM的中间物化；这改变了数据交付与consumer接口，不自动证明模型计算本身更快。原神经网对照仅为U55C、250MHz上的入侵检测网络，baseline未充分优化且Python控制同时换成C++，不能把差额单归stream或推广LLM。Credits/MMU接口也不是恶意租户隔离与所有故障恢复的全证；模型综合、bitstream/重配置、搬运和质量回归都应计费。模型IP、协议或净费用不匹配时，保留原host/HBM路径与已核后端，分别验模型输出、传输完成和完整执行，不以可编译、少副本或shell通用性签发普遍速度/安全。<!-- source-family:SF-2025-ARXIV-2504-21538 -->

回归身份还必须包含实际 compiler 与 CUDA library component，而不止高层模型、dtype 和 source。源程序合法、scale 已写入 descriptor，并不保证生成的二进制忠实执行它：[CUDA 13.2 Update 2 的具名纠错](https://docs.nvidia.com/cuda/archive/13.2.2/cuda-toolkit-release-notes/index.html#resolved-issues)包括两层以上嵌套 divergence 中被省略的 reconvergence 导致旧 register 值残留，以及 cuBLASLt 的特定 NVFP4 输出算法忽略 tensor-wide scale。后者仅涉及算法 ID 66、compute capability 10.x/11.x 与该 scale pointer 设置，不能改写成所有 FP4 运算都错误。运行 artifact 因而要把 compiler、cuBLAS、目标架构与算法选择一起绑定，再在相关分支和非单位 scale 下对照 reference；框架发布采用新组件只是修复交付事件，不等于已有二进制已重新构建或服务实例已替换。<!-- source-family:SF-2026-PYTORCH-2141 -->

这扩大了构建与数值回归矩阵，也增加 canary 和重新编译成本；不受影响的成熟路径仍合理。更新一个 toolkit 更不能取得全体 kernel 的安全证明：同版仍列有特定 WGMMA wait/copy-propagation 的已知竞态。受影响路径尚未验收时应禁用、重建或回退已验证 kernel，保留具体未知范围；官方修复说明与本书的执行合同推论，不是本项目已复现该错误或测得生产性能。

这个 commit boundary 也适用于 RTL 的 source 改写：较强的后端优化可能把原表达式与改写版本归一到相近实现，较弱的优化配置下保留的 source 收益便会消失。因此比较对象必须绑定 compiler、优化模式、目标 library、clock constraint 与成功通过转换的人口，不能沿用 source 排名预测另一后端的 PPA。功能等价检查、有限时序模拟与综合后的面积/时延估计是不同验收，不共同构成所有硬件上的证明或实芯表现。新增搜索、编译、验证成本与失败转换都应计入；后端切换或回归后，应重新评测最终 artifact，收益消失时保留原 RTL 和已验收的编译配置。<!-- source-family:SF-2026-ARXIV-2601-01765 -->

功能等价还没有覆盖执行介质的生命周期。同一 commutative 逻辑块的输入引脚置换可以保持初始 sum/carry，却改变内部晶体管的负偏置占空与长期时序裕量；因此电路的数值回归通过，不等于不同 wiring 在同一 workload 下拥有相同 aging 行为。对来自不完全可信 foundry/IP 的计算单元，验收要把逻辑功能、物理连接、目标 library、活动分布、时钟/guard band 和老化模型分开绑定，而不是只固定算式与 bit width。

`arXiv:2603.27439v1` IV/V的 GF22nm 电路与模型故障投影支持这个数字—物理分界，不是四年实芯寿命实验或任意 GPU 的失效率；全输入延迟超界比例也不能直接代替真实输入分布。Layout/时序与可靠性分析、输入 profiling、guard-band成本及模型完整回归均需计入；物理来源或 aging 模型不可核时保留受限结论，回退可信 IP、原时钟裕量和独立硬件诊断，不让功能等价或面积未新增签发长期可靠性。<!-- source-family:SF-2026-ARXIV-2603-27439 -->

在语义验收之后，按算子名称选择执行介质，在算子与 kernel 一一对应时足够简单；融合、分解和逐步 lowering 后，一个 softmax 或 attention 却可能变成性质不同的多个循环。放置候选应绑定实际 parallel loop nest，而不是沿用原 operator 标签：bufferization 保留 allocation、alias 与读写集合，进入低层 IR 前记录并行量和嵌套 trip count，再以 host profile 区分读带宽瓶颈与 store-bound 路径。只看 off-core read 会漏掉绕过 cache 的写流。足够工作量与理想执行下界只能排除明显不值得搬的候选，不能自行证明真实加速。

逐 nest 决策增加 profiling 与 metadata；继续细化到 basic block，还可能增加 host/PIM 切换与边界物化成本。搬运、切换和同步须另计，不能因多个 region 共用 buffer 就把每次完整移动的保守模型称为实测流量。[Torch-PIM v1 §4–5](https://arxiv.org/html/2609.34657v1)组合真实 CPU 时间与模拟 PIM，阈值由有限 loop 集校准；部分配置更慢，更多 core 或更大输入也不单调有利。证据支持候选粒度与测量权限的分工，不证明实芯服务吞吐或质量。Profile、alias、shape 或目标硬件不匹配时，原 host、粗粒度放置与已验证 kernel 仍是可用分支。<!-- source-family:SF-2026-ARXIV-2609-34657 -->

即使已经选定近存执行的循环，先挑最快compute template、再补host与bank间重排，也可能错过总时间更低的布局。一个[data-first编译分支](https://arxiv.org/html/2511.15503v1#S4)先把共享循环变量的tensor访问关联起来，在group/core层选择数据分区，再由代表访问落入该分区的逆像求循环范围，收集这些循环真正需要的全部数据。非连续访问可以扩成连续包围区间，也可保留稀疏索引集合；更多复制与更复杂gather因此成为同一计划的两种费用。Host跨channel连续读取与PIM单bank局部计算的布局冲突，还可用片上buffer分阶段重排；group广播要求相同offset而引入的padding，也须与bank级命令数量共同比较。

选择器应消费数据重排与compute的联合成本，并把离线profiling/LUT和新shape在线生成、预测分账；近似pruning、学习预测的命中率或所枚举空间内最优，都不证明所有计划最优。这里的跨backend抽象仍以目标bank、命令与算子支持为前提，模拟GPU-PIM的局部收益不是实芯测量，小shape也可能仍慢于原GPU。搜索/校准、全部搬运与buffer、padding/命令/同步和模型质量回归均计费，改变QKV等算子的放置还应与单纯调布局分开归因。映射、数值或净预算失配时，保留原host/GPU、固定成熟tile与显式copy，不由data-first或预测更快批准任意PIM兼容、无损和服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-15503 -->

有共享多bank L1的many-core，逻辑连续也不代表物理局部：固定word-interleaving能分散共享访问，却可能让一个PE的私有连续数据反复穿过分层互连。可在预留heap中按region配置地址位的bank/row重排，把独占Q、output和局部score放到近邻bank，同时让所有PE共同读取的K/V继续交错分布。这里改变的是地址到存储的映射，allocator与PE、DMA两条访问路径必须使用同一region配置，不是只把compute tile排得更近。

[DAS的受限shared-L1设计](https://arxiv.org/html/2508.01180v1)将remap配置、连续region分配与释放绑定；buffer尚被消费时不能仅改配置就假定旧值已迁到新位置。配置/allocator、碎片、DMA和同步仍有费用，共享与私有访问也不应套同一最优映射。其1024PE/12nm的PnR与周期仿真、不同ViT encoder配置不是实硅或完整GPU服务比较，per-PE吞吐也不等整机更快。缺少匹配mapper、生命周期或净收益时，保固定交错、显式copy和成熟kernel，不从较少L1 stall批准任意Transformer加速或生产SLO。

决定哪些循环放到近存计算之后，还要决定相邻层怎样共享bank中的工作集。按输出channel把一层分给不同bank，下一层要消费全部channel时便可能重新汇集；另一条分支按空间tile分工，在一个本地计算单元内完成该tile的全部channel，让activation跨层复用，并从全局buffer广播weights。它把复用对象从跨bank的activation转向共享weights，不是任意融合都消除通信：halo复制、pool/residual支持和融合边界的重排仍会发生，空间缩小时也可能回到逐层channel分工。

[PIMfused的受限模型化对照](https://arxiv.org/html/2511.07985v1)要求将tile、融合深度、本地/全局buffer和计算单元布局共同选择；全局buffer一次只服务一个bank时，更大容量也不会自动增加并发，较少core的局部收益还可能来自更大tile和更少halo。新增buffer/算子支持、布局与命令生成、重复计算和完整数值/任务回归全付费，memory cycles或缩放能耗不代实芯、同输出和整机收益。深层支持、容量、数值或净费用不合时，保留逐层mapping、较浅融合与已验host/设备路径，不由更少跨bank收集或一组归一化余量批准全层融合、无损及服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-07985 -->

间接稀疏访问还可把“先读索引，再按它读取一段数据”放到内存controller附近，而不只在host端调布局：一个请求携带目标地址、索引数/基址和range边界，本地取得索引后执行相应gather，再批量返回；读取相邻两个rowptr值的range可继续供稀疏乘法的分配与累积消费。[HBM-AIA提出的受限接口](https://arxiv.org/html/2512.12036v1#S4)把外部请求往返合并，不把内部多次访问、数据量或稀疏结构生成消除，也不自带跨stack、并发一致性和任意地址的合法性。应共同绑定CSR/row分组、range语义、设备调用与完成事件、实际controller或仿真对象；hash前处理、allocation、globalfallback和排序仍须单列。原评价将新增engine嵌入HBMcontroller，却未交代与所称H200实际运行对象怎样对应，因此只能在此采用所提接口及待验边界，不将商品GPU型号当原生支持或实测硬件归因证明。完整索引/分组与hash、内部gather/跨栈传输、新engine、同步/排序和数值/模型质量回归均付费；数值、执行介质或净成本未验时，保普通GPU两级读取、成熟稀疏库与明确Unknown，不由单bulk或整套kernel倍率批准可部署HBM指令、同质量净加速和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-12036 -->

低精度执行中，逐次 dequantization 也可能成为固定前置开销。按 activation 数值范围分解并让不同尺度走不同执行路径，
可以减少共同 dequant bottleneck；controller 必须版本化分解规则、scale、融合 kernel 与未命中路径。它用更复杂的 kernel
和额外数值误差换吞吐，硬件适配、outlier 或融合失败时应回退标准 dequant/高精度路径。论文只证明作者 Method 与数值
实验范围，未证明任意模型、GPU 或并发 SLO 都获益。

<!-- source-family:SF-2026-ARXIV-2605-13915 -->

### 顺序程序拥有语义，Parallel Annotation 拥有 Schedule

共享语义还可以前移到模型定义：同一份 shape-indexed operator DAG 同时驱动 eager execution、反向 AD 与导出的 bound checker，避免训练、执行和验证各自重写网络后悄悄换了对象。但“共享图”不等于三个数值域已经相同：实数上的梯度定理、明确的 IEEE binary32 executable model、以及具体 compiler/kernel/hardware 的结果需要分别建立关系。NaN/subnormal、FTZ、FMA contraction、reassociation、reduction order 与 transcendental policy 都是目标执行合同；有限 interval/CROWN enclosure 也不是完整可判定的 verifier。[TorchLean v1](https://arxiv.org/html/2602.22631v1) 提供这种 shared artifact 分支，却将真实硬件 refinement 留作后续工作，部分外部数值库仍是显式信任边界。构建图、导出和检查增加费用，原文控制器切片的慢 checker 不能藏在轻量证书回放之后；GPU 一致性未建立或检查成本无法摊销时，保留成熟 runtime 与独立数值回归，不把 prover 接受解释成已经证明线上执行安全。<!-- source-family:SF-2026-ARXIV-2602-22631 -->

对真实矩阵指令的数值模型，还可从黑盒测试反向建立，而不假定FP32输出就等于一种固定的FP32累加：用大数抵消后留下的小量探归约次序，以逐次缩小的增量探有效精度，再用正负half-ulp与边界值区分舍入、subnormal、overflow和NaN处理。候选软件模型须与同一架构、指令shape和dtype的硬件结果逐项比较；输入、乘积与中间归约可能有不同规则，不能只用最终tensor格式或实数公式描述全部语义。

[受限MMA参考模型](https://arxiv.org/html/2511.10909v1#S3)以特制输入和大量随机bit-pattern对照支持所测指令，却不是全输入穷举、完整厂商规范或所有编译kernel的证明，部分NaN payload也未匹配。模型须保留具体GPU/指令、accumulator、归约/舍入与特殊值规则，随机吻合不消除未测路径；单指令参考更不能直接批准完整模型质量或训练稳定。构造测试、硬件查询、模型修正和数值/任务回归全部计费；新架构、编译映射或误差预算失配时，保留已验kernel、较高精度路径与Unknown，不由reference的bit-accurate名称批准任意平台无损或执行安全。<!-- source-family:SF-2025-ARXIV-2511-10909 -->

生成kernel还可把证明搜索的中间表示交给agent，却不让它定义最终要证什么：先由固定operator语义组成逐指令flat model，agent提出循环与phase分段，检查器先证flat与分段模型作为partial function等价，再证分段结果满足task固定的reference、输入/输出布局与launch，另验前提可满足及逐phase的race freedom。[LARK的受限路径](https://arxiv.org/html/2611.02028v1#S4)让错分段或错证明只留下未通过义务，不由诊断文本批准代码；但race-free到真实并发fold的化简仍是可信元理论，operator/spec忠实性、readback formatter与toolchain也未被这些逐kernel证明消除。Exact arithmetic与无界内存尤其不授浮点误差界或host allocation越界安全；适配代码的证书也不能自动覆盖上游原kernel。固定语义审查、翻译回读、两层等价证明、全部模型重试与数值/实机回归都付费，简单kernel直接证可能更省；不支持的指令、未闭义务或编译/硬件对应失配时保测试中的Unknown、原reference和已验kernel，不让proof接受跨越其声明的模型边界。<!-- source-family:SF-2026-ARXIV-2611-02028 -->

异步 copy、tensor-core schedule 与 synchronization 若散落为 imperative side effects，很难证明优化前后同义。更可审计的 compiler contract 以 sequential specification 作为语义与 fallback，把 parallel annotation、unsafe rewrite 与 equivalence check 共同版本化；compiler 只有在证明条件成立时才能提交并行计划。<!-- source-family:SF-2026-ARXIV-2609-16389 -->

这种分权牺牲一部分手工自由并增加证明成本。当前证据限 H100 concrete-size GEMM，且存在 TMA unsafe rewrite、无完整 CUDA semantics；Blackwell、非 CUDA 或动态 shape 必须重新验证，失败时回退顺序/已知 kernel。

模块化kernel还可把collective需要的参与人口放进callee签名，而不靠每位调用者记住“所有warp线程必须一起到达”。[Typed perspective的一条受限分支](https://arxiv.org/html/2511.11939v1#S3)在code与data上记录level、静态数量和对齐，group复制较窄组、split分片后重汇合；同层较窄关系要求整除，数量足够但对齐不满足仍不能调用。参数的uniformity以较宽值可读、较窄变量可写约束，调用点同时检查参与bound、shared-memory预算及参数perspective，mutable pointer须精确匹配而broader const只读；因此库函数可在签名内表达collective组合条件。Partition/claim暂时隐藏原指针并限制消费者，编译器另按数据依赖插入/移动wait-arrive，恢复同步并不表示非injective写入没有race或越界已受保护。核心calculus的良类型环境/无越界假设与局部语法安全，不授线程最终到达、无deadlock或真实CUDA lowering正确；unsafe intrinsic签名也仍是信任边界。Prism擦除这些类型后交nvcc，无生产runtime检查，静态命名pipeline slot/深度又牺牲表达自由；有限GPU核可接近库性能但有编译优化失配，不是所有shape/模型的零开销保证。注解与unsafe审核、编译/同步、数值与实机回归均付费；参与形状、声明或工具链不能核实时，保显式同步、已验CUDA/库kernel和保守schedule，不以typecheck批准race-free、活性或全服务正确。
<!-- source-family:SF-2025-ARXIV-2511-11939 -->

不规则稀疏算子的共享累加器还会把并行正确性从“每次写入是否原子”推进到“同一个key的一次逻辑操作是否唯一”。若多个线程在同一kernel中查找、插入并累加输出，仅用逐槽CAS保护空位，不能自动防止并发删除使同key被放进不同候选槽；稳定key、禁止删除时可用的融合累加路径，也不能无验收推广为任意混合更新。一条[受限GPU表实现](https://arxiv.org/html/2509.16407v1#S4)在主bucket边界协调更新，并把槽位预留、完整key/value发布和读者可见性分开处理；这是其声明并发合同下的选择，不证明所有数据结构都必须加同一把锁或任意callback都线性化。短tag只减少访存候选，命中后仍核完整key，不能拿单tag碰撞率当整操作正确性；metadata和锁还增加容量、写入与竞争，低负载可能更慢。应绑定允许的操作组合、key生命周期、目标内存序与发布宽度，再验全部稀疏输出及浮点累加顺序；probe更少或局部Mops更高不替代端到端模型收益。容量、并发或数值前提不合时，保留分相BSP、私有累加后合并或已验静态表，不从原子指令可用批准整个共享算子。

<!-- source-family:SF-2025-ARXIV-2509-16407 -->

减少共享累加器的位宽，也可能先引入新的访存冲突，而不是自动减少同等比例的执行时间。原先每个线程更新一个FP32值最直接；若只把输出换成FP16，相邻线程的两个逻辑地址可能落在同一个32-bit原子更新单元上，反而串行竞争。一个[受限稀疏投影实现](https://arxiv.org/html/2606.20195v1#S4.SS2)将相邻feature成对交给同一线程，再用匹配的half2累加路径处理；这里改变了线程到地址的映射，不是靠低精度标签取得更快atomic。硬件支持、对齐与行宽、输入乘积和输出累加的精度都须随kernel共同保存，逐分量atomic也不应被解释成整组值的事务提交。

舍入策略还要与投影分布分开验证：在该H100的随机草图测试中，RN、随机舍入与dither的几何误差和后续残差接近，额外随机数与转换工作未换来可见精度收益；但高coherence输入仍会暴露单桶投影的信息碰撞，不能靠换舍入修复。多位置更新、packing/转换、清零、全部草图与后续求解都付费，局部低位累加可行不等任意reduction、模型训练或服务端到端更快。动态范围、硬件路径或输出质量失配时，保留FP32累加、原已验投影及独立数值回归，不以更小buffer批准无损或SLO。
<!-- source-family:SF-2026-ARXIV-2606-20195 -->

### 融合决策与数据搬运可以分层表达

在规则算子中，直接用一套 loop、tile 和 memory-access schedule 表达融合，最便于接成熟 backend；复杂 reduction 链却会让早选 layout 妨碍后续表达式重写。一个分支先在 scalar IR 决定 loop 与 fusion，再用值级的 virtual-register tile IR 保留计算表达式，最后 lower 为显式 memory-access tile IR，交给 backend 决定搬运与执行布局。前一层拥有表达式变换，后一层拥有数据移动；延后 layout 不等于省略 tensor lifetime 或数值验收。

如果计算组件只有可链接的预编译 LTO device object，不必为了融合重新取得每个组件的源码：可以让组件同时公开可调用入口和 manifest，声明资源、生命周期、同步协议以及产出 tensor 的类型与布局。链接器先检查 producer/consumer 的事实是否相容，再共同安排 shared memory、barrier、warps 与 tensor memory，并生成必要的数据搬运；LTO负责消除连接 stub。这样将“实现组件”和“连接组件”分开，但资源求解只在组件既定schedule内放置，不会替它重排内部计算。<!-- source-family:SF-2026-ARXIV-2610-37200 -->

[受限合同链接对照](https://arxiv.org/html/2610.37200v1#S4)的transfer限同CTA支持的类型与布局，不自动合成跨GPU collective；声明之间一致，也不证明opaque代码遵守声明，资源后验检查失败仍应拒绝产物。相同source与连接代码的monolithic control支持较小组合开销，却不认证任意fusion免费；所测attention替换在短context仍可更慢，upstream缺陷也须在双方同修。Manifest/typed facts维护、联合placement、transfer与LTO、post-register验证及完整数值回归都计费，架构和CUDA major改变还需重建。合同、资源或净收益失配时，保留独立已验kernel、原monolithic实现和显式搬运，不由可链接批准任意组件安全或服务SLO。

如果厂商计算核只暴露不透明的库调用，不是可协同链接的组件，外部 IR 即使能表达搬运和数据依赖，也不能因此把搬运并入核内。[PowerFusion v1 的 SAR-DRN 对照](https://arxiv.org/html/2307.04995v1#S8.SS4)中，TVM 能把访存核并入计算核，而 PowerFusion 复用的厂商核不开放这一变换；应比较保留库调用后的实际搬运与完整执行时间，不能由外部 IR 更细就认定整图融合更深。<!-- source-family:SF-2023-ARXIV-2307-04995 -->

跨 reduction 的融合还可能先改写依赖，再通过额外的 repair 运算恢复计算关系；因此不能只计减少的 launch 和 HBM bytes。Scheduler 需要 look-ahead 找到可一起捕获的 reduction/elementwise 链，并结算 repair、scan/split-buffer 与 local-memory live range。搜索、编译和 backend 覆盖也进入成本：受限 [Nautilus v1](https://arxiv.org/html/2604.14825v1) 的 GH200/RTX5090、FP16/FP8、batch 1/8、序列1K～32K kernel 比较中，RTX5090 对 TileLang 的几何平均仅1.01，部分模型1.00，不构成整套服务或并发SLO收益。Repair 或搜索成本不能摊销、backend 不支持或数值回归时，普通 fusion、静态成熟 kernel 与手写 tile 仍共存。<!-- source-family:SF-2026-ARXIV-2604-14825 -->

独立reduction还可在不依赖上游matmul时改变折叠原语：把两项LSE写成max加局部log-exp修正，再在寄存器与warp/block内逐级合并，避免先全tensor求max、写回差值和指数。[受限独立LSE分支](https://arxiv.org/html/2610.33647v1#S3.SS1)用更多局部log换更少launch与HBM往返，不是提出新的LSE数学，也不使有限精度的重排成为bitwise等价；已有matmul-LSE融合能免物化logits时仍应作另一条完整路径比较。

在同一fold结构里，把base-2差值转为定点整数、用shift/add和小LUT近似pair修正，则又改变数值合同：其范围、尺度、特殊值与backward都须由consumer明确支持。GPU原浮点特殊函数可能已被搬运隐藏，整数化因此未必额外加速；CPU的收益也随输入分布和向量化路径改变，不能将近似算术的局部误差直接带进RL logprob/ratio并称原policy不变。格式转换、全部归约/LUT、fallback、数值与真实任务回归共同计费；范围、梯度或净费用失配时保原浮点fold、成熟库或上游融合，不由singlepass、少exp/log或微基准倍率批准完整训练/服务净速与质量无损。<!-- source-family:SF-2026-ARXIV-2610-33647 -->

整数attention还可把softmax本身量化：对QK行max差按scale裁剪并索引小LUT，以较宽整数求row sum，再将归一权重舍入到UINT8后交给PV。[受限IndexSoftmax分支](https://arxiv.org/html/2511.21513v1#S3)改变了概率支持，末格零与舍入均非原分布等价，行总和也未必精确255；全mask、极小scale、溢出与分母须由真实kernel处理。量化group跨dot归约轴时，partial sums需先转共同量纲，不能把per-tensor结果扩成任意per-channel配方。应共同保存QKV/scale、裁剪/LUT、accumulator和输出转换，分验数值、完整模型质量与整请求费用。离线校准、转换/归约、LUT/PV与独立回归均付费；Arm八线程单attention的速度/能耗不签完整生成和并发SLO，Qwen质量退步也不称无损。范围、支持或净预算失配时保原浮点softmax、较高精度与成熟融合库，不由全整数名称批准普适即插即用或全链硬件收益。<!-- source-family:SF-2025-ARXIV-2511-21513 -->

稀疏格式还会决定异步流水是否有可搬运的连续 operand。固定 BCSR tile 可以让 TMA 连续搬入两侧数据，再用独立 producer 与 consumer warp groups、有限 slot 的 full/empty/phase 状态组织重叠；只有异步 MMA 完成后才能复用对应 buffer。若改为按 row window 合并非零列来减少 padding，另一侧 operand 却可能变成按索引 gather，就不能照搬同一 producer–consumer 计划；更大的 window 还需 split 与结果汇合。[AsyncSparse v1 的有限 Hopper 对照](https://arxiv.org/html/2604.17834v1)保留了 persistent/multicast 可因调度或 barrier 费用反退、低密度 padding 和失败 launch 的人口；随机剪枝的长 Prefill 加速也主动放松了精度，不授同质量服务收益。Layout转换、descriptor、gather、清零、同步及完整模型回归都计费，格式或数值/资源不相容时保留较简单稀疏路径、非persistent调度与dense kernel，不由异步指令可用批准全部矩阵加速。<!-- source-family:SF-2026-ARXIV-2604-17834 -->

量化的分组轴也必须与跳过的对象一致，而不只让稀疏索引更紧凑。GEMV中置零一个输入activation对应跳过权重的一整列，原本沿input轴把同一output row分成group时，这一列仍散落在许多量化块内；[SpQt的受限分支](https://arxiv.org/html/2511.04477v1#S4)改为每个input列跨多个output分组，再按output块顺序存放，使一个有效列对应可整块读取或跳过的operand。改变成员集合意味着重新量化、scale与loader/kernel配对，不是无损转置旧codes；小activation也不独证该列贡献可忽略。分组后output方向的并行度减少，可再把同一输出块的有效列拆给多个工作组、汇合partial sums；先scan/atomic预留并收集active列，再按这份compact索引分工，减少静态列区间造成的straggler，却不保证每列等费、全局索引有序或任意跨组同步均合法。应共同绑定分组/scale、阈值与校准人口、shape、索引容量和实际归约/同步实现；原Metal单token decode与dense prefill是不同dispatch，不能外推CUDA、大batch或所有量化格式。重分组量化、校准、mask/索引/atomic、全部局部和汇合及完整模型质量回归均付费，有限PPL和速度表亦有反退/单位未闭；质量、稀疏率或摊销失配时，保原量化layout、较保守阈值与dense kernel，不由更高零值比例批准无损或端到端SLO。

<!-- source-family:SF-2025-ARXIV-2511-04477 -->

细粒度选择与矩阵单元需要的连续tile也可分开处理，而不把逻辑稀疏形状直接当成物理搬运形状。当一组query只保留零散的key/value位置时，可先保存按组选择的索引，再由GPU线程分组收集这些位置、写入连续片上tile，让后续矩阵计算继续消费dense操作数；[受限细粒度attention分支](https://arxiv.org/html/2509.16518v1#S4)以此减少粗块中无用token的计算，但没有使索引gather获得固定BCSR的连续TMA条件。更细的mask会增加索引容量、地址计算和访存不规则性，异步搬运只有在当前计算窗口足够长、同步和buffer生命周期正确时才能被隐藏，单query decode不能直接继承compute-bound生成负载的收益。选择本身仍是近似：用平均query估计重要性或跨去噪步复用mask，均可能漏掉当前需要的key；应把组划分、选择与刷新规则、Q/K/V版本和实际执行tile共同绑定，分别验完整输出质量与搬运/计算成本。索引构造、gather、重排、刷新及完整模型前后处理都付费，attention局部变快不等所有视频质量或端到端均改善。质量、供给或摊销不合时，保留较粗已验tile、及时刷新或dense attention，不由更高稀疏率签发无损和服务SLO。

<!-- source-family:SF-2025-ARXIV-2509-16518 -->

跳算资格也可以在当前tile的QK之后才形成，而不先预测要读哪些keys：算出真实QK的局部rowmax，与online-softmax的runningmax比较，只有所有相关行都满足阈值时，才省去该tile相应的后续工作。[BLASST的受限分支](https://arxiv.org/pdf/2512.12087v1)因而保留K读取与全部QK，不能按attention稀疏率推算这些工作也被跳过；Prefill省指数/归约与PV却为维持流水仍预取V，Decode则让post-QK决定V搬运/PV，较compute-bound的MLA另有softmax跳算，不能把所有专用kernel当相同省算路径。它用vote/归约和条件依赖换取阶段不同的省算，资格、Q/K/V、tile布局与运行softmax状态必须同次绑定，不能复用为下一请求的永久mask。小指数项不是完整生成误差界，许多被删项、Value尺度与后续非线性仍影响质量；按长度拟合的阈值也只是校准人口中的经验曲线，不是固定稀疏率或安全预算。有限任务仍有反退，单kernel/受测shape的加速不等完整模型收益，零稀疏亦可付少量开销。全部QK、skip协调/校准、实际V/PV与可选继续训练及长短窗回归均计费；分布、shape或净质量费用不合时，保原dense FlashAttention、较保守阈值与显式质量验收，不由无预扫描、少PV或局部吞吐批准无损、总KV缩减和ServingSLO。<!-- source-family:SF-2025-ARXIV-2512-12087 -->

稀疏资格还可以作为跨去噪步的metadata，而不缓存旧feature输出：本步对真实算过的QK tile读取局部相对rowmax，将低贡献候选记成skip bit，后一步的producer再据它省去K/V搬运与整次QK/PV。[受限的temporal-skip分支](https://arxiv.org/html/2511.11062v1#S5)在各warp内先记录结果，把跨warp合并延后到epilogue，再让下个step消费，以免本步同步破坏流水。bitmap或连续非skip区间的skip-list都须和model、请求、layer/head/tile网格及去噪阶段共同绑定；概念算法当前可跳PV，不代表目标硬件当前就免费得到完整资格。

这种单调传播不再检查已跳tile，依赖其后续仍低贡献的经验，不能从相同prompt、输出慢变或局部指数权重小推出dense等价与最终质量界。阈值应在明确的参考人口/各阶段校准，并另验漏掉的新重要tile、完整生成质量和净预算；少量prompt均值仍可伴画质分项反退。dense参考/阈值搜索、mask与epilogue归约、skip-list/驻留、首步及未跳计算、全部生成和codec都计费，attention局部提速不等全请求或线上SLO。阶段、条件或质量失配时清除旧mask、重新profile或回dense/较保守稀疏路径，不由一份旧skip资格批准永久省算、跨请求复用与无损视频。
<!-- source-family:SF-2025-ARXIV-2511-11062 -->

稀疏选择也可提前冻结为可复用计划，而不在每次生成重新寻找支持：先在冻结模型的多prompt Attention上汇成block threshold map，再离线按layer/去噪时钟的fidelity profile选择各自预算。[受限video-DiT分支](https://arxiv.org/html/2606.23019v1#S4)用bitmask遍历已保留tiles，部署读取的是离线计划，不是当前prompt的动态oracle；样本union趋稳也不证明weights唯一决定所有输入支持。分布距离只能指导选参，真实视频质量、分辨率/布局迁移与完整执行仍须独验。较粗tile限制极稀疏质量，union又保留冗余；采样、巨大attention中间量、mask构建/搜索及在线metadata全部计费，密集情况下也有kernel开销。校准人口、生成时钟、layout或净质量费用失配时，重校准/刷新、保守稀疏或回dense，不由“once per model”批准任意prompt无损和服务SLO。<!-- source-family:SF-2026-ARXIV-2606-23019 -->

按循环轴选择 tile，在矩阵乘法等复用已沿轴对齐的算子中最简单；数字 CIM 的阵列形状固定后，卷积等算子的同一 operand 复用却可能落在斜向 hyperplane 上，原坐标会掩盖可共享访问。编译器可以从 access matrix 的零变化方向识别复用，先用 pre-tiling 限制坐标变换的边界膨胀，再以合法 affine 变换把这些方向重新对齐；随后才合并虚拟复用空间、按有限 macro 数 post-tile，并确定实际 operand layout、搬运与缓冲。复用被表达出来与阵列能高效执行是两步，不应只按 operator 名或逻辑 tile 大小判断映射。

这条分支增加变换搜索、索引/layout 转换、缓冲与边界处理；提高 macro utilization 或降低一个 traffic 代理，不等于完整执行时间最短。[PolyCIM v1 §3–4](https://arxiv.org/html/2609.34351v1) 的有限数字 CIM 模拟与 CNN/单算子对照支持这种复用暴露，group/3D 算子收益较小，离线准备也不能从账本消失。合法迭代域与依赖保持还不自动保证浮点 accumulation 逐 bit 相同，完整任务质量和服务 SLO 需另验。原复用已对齐、搜索难摊销或目标阵列/数值检查不支持时，保留常规 tiling、im2col 或已验证 kernel，而不是为追求阵列填充继续重排。<!-- source-family:SF-2026-ARXIV-2609-34351 -->

复用方向对齐后，归约轴也未必应铺成空间并行：在超宽bit-vector存内执行器上，逐元素跨寄存器运算可以并行，寄存器内部的shift/归约和离散结果逐元素PIO写回却可能更贵。一条[受限compute-in-SRAM映射分支](https://arxiv.org/html/2509.05451v1#S4)将归约维改为逐次scalar–vector累计、让非归约轴铺满vector，使输出连续后以DMA写回；它把原归约与输出瓶颈换成operand复制/载入，因而还要把多行DMA合并到reuse寄存器，再用片上subgroup copy展开，并重新安排broadcast窗口与stride，缩短必须连续读取的lookup-table跨度。三者共同决定实际搬运，不能把各项局部收益相乘或认为更多复制总能提高利用率；连续DMA/整vector转移、可用寄存器、shape边界、packing与合法依赖须共同满足。Bitpacked整数或FP16的累加/溢出、归约序和top-k数值仍另验，数学重排不授逐bit相同，原成本式的字节/方向口径也不补成通用kernel recipe。实测primitive和局部binary-matmul支持这一接口，不能由峰值带宽或拟合误差推广任意CIM；其RAG结果把真实APU片上部分与模拟HBM2e片外部分结合，原corpus大小不等驻留embedding大小，生成仍在独立GPU，十query平均TTFT和top-5检索能效均非全回答质量、整机或尾SLO证书。Profile、layout/packing、reuse/copy、host及真实或假设memory、embedding制备/冷装载与更新、完整检索/生成和数值质量回归都付费；硬件、容量、数值或净费用不合时，保留较简单映射、成熟CPU/GPU库与实际现有memory系统，模拟HBM候选和现货DDR分开验收，不为片上并行批准部署净加速。
<!-- source-family:SF-2025-ARXIV-2509-05451 -->

暴露复用之后，还要问权重能否常驻阵列。容量不足时，weight-stationary 与 output-stationary、broadcast 与 systolic 的选择，会同时改变重写权重、传送 activation、保存 partial sum 和阵列填充的时间；只在 macro 内数乘加周期会漏掉这些状态迁移。一个受限数字 CIM 分支将串行写入与计算时间分别建模，再比较无重叠的相加与可重叠阶段的较大者；只有计算窗口足以容纳期间必需的全部写入，写入才可能被完整隐藏，而不是打开 overlap 就自动免费。<!-- source-family:SF-2026-ARXIV-2604-17692 -->

[AccelCIM v1 的映射与 PPA 对照](https://arxiv.org/html/2604.17692v1)从 SPICE 产物到物理设计和周期模拟，表明相同逻辑 dataflow 的排名还会被频率、布线和缓冲约束改变；overlap 在其配置中也有能效下降的反侧。结果限固定 8-bit GEMM、既定 buffer 假设及 post-layout/simulator，不是实芯片或完整 LLM 服务。其 LLM 目标中的 latency 是 prefill TTFT，不能延伸成 decode/KV 或尾延迟保证；表内 per-core 功耗也不代全系统能耗。写入占用、fill/drain、片外/片上搬运、缓冲和物理实现费用仍需单独核算，条件不符时保留无重叠或原 dataflow，不由 macro 利用率批准换执行介质。<!-- source-family:SF-2026-ARXIV-2604-17692 -->

缓冲方式也可以是dataflow搜索的决策，而不预先假定所有memory层都能双缓冲：按operand与层级选择single/double buffer，把后者的双份tile容量与loop顺序、空间展开、storage/bypass一起约束。CIM写权重与计算共享外围时仍不能并行，较慢operand或下游buffer未释放也会阻塞；成本模型因而要随真实依赖计transfer、compute和fill/drain，不能只取各级access time的最大值。一份局部重叠成立，不代表其他operand、层级和完整loop都被隐藏。

[MIREDO的受限映射研究](https://arxiv.org/html/2510.26463v1#S4)把这些选择联立求解，但预先合并loop factors会缩小mapspace，每层有界求解也不自行证明原空间全局最优。其INT8卷积/CIM模拟和EDP结果不是实芯片、完整LLM或等倍率latency证据；编程、buffer容量、求解、搬运/同步与目标数值质量均须计费验收。模型、容量或stall假设不合时，保较简单WS/固定buffer、扩大合法搜索或回到已验kernel，不由更高macro利用率和可行MIP解批准生产净速。<!-- source-family:SF-2025-ARXIV-2510-26463 -->

不规则稀疏要兑现收益，格式生成就必须跟上 producer 的粒度：若 gate GEMM 的各 CTA 只产生局部输出 tile，整行 ELL packing 需要另一次全行扫描或跨 CTA 协调。一个执行分支改为在 epilogue 内按 tile 保存非零值、原列索引与计数，再以 gate 的模式只求相应 up 元素并累加 down 输出，避免先物化完整中间张量；训练则为反传驻留改用行级 ELL 加 dense backup，分别处理 forward、transpose 和 backward。稀疏由 ReLU/L1 训练形成、格式由编译执行消费，这是两道资格，不让已有 dense/SiLU checkpoint 自动继承该计划。<!-- source-family:SF-2026-ARXIV-2603-23198 -->

[受限 H100 对照](https://arxiv.org/html/2603.23198v1#S3)仍有小模型训练更慢、质量反退及大模型 micro-batch 改变后显存更高的切片；平均很稀疏不能保证每 tile/row 或转置后的最大容量足够。原文说明超量会先丢弃 excess 并在下一同步点报告，允许系统扩容量并重跑最近优化步；但实际恢复闭环未披露，实现必须另验污染结果不能被静默提交、状态恢复与重复步是否正确。索引/计数、packing、dense backup、transpose、同步重试及训练回归都有费用，forward input-token throughput 也不认证 decode 或 serving SLO。模式、容量或净质量—成本未通过时，保留 dense GEMM、保守容量和原训练路径，而不以 activation 稀疏率签发无损、免费或任意模型可移植保证。

### 从逐 Kernel Launch 到 Persistent Executor

压缩 artifact 只有进入真实 load/decode 数据流才形成系统收益。Weight codebook、KV precision、contextual sparsity 与 prefill/decode schedule 必须共同编译；否则更少 bits 可能被解码、随机访存或不规则稀疏抵消。联合设计提高专用 operating point 的效率，却降低 portability，并可能只在模拟架构上成立；通用 GPU kernel 与较高精度仍是覆盖面更广的 fallback。

<!-- source-family:SF-2026-ARXIV-2609-12208 -->

Diffusion LM 的 token utility 不均匀时，也可跳过部分 query attention 与 FFN，但仍逐层重算这些 token 的 K/V 供其他 queries 使用；少算 query 不等于删 token 或允许任意 stale KV。若局部 refinement 引入 anchor→neighbor 串行依赖，算术减少还要与矩阵工作合并、阵列重构和 vocabulary streaming 协调，否则不规则与串行开销会吞掉收益。生成范式由 Ch24 解释，本章接手这条执行计划，而不是重新定义 diffusion。<!-- source-family:SF-2026-ARXIV-2610-11284 -->

[受限 dLLM co-design](https://arxiv.org/html/2610.11284v1)以近似 token utility/dependency 换取跳算，仍有质量下降和串行 refinement 成本；Top32-KL 等局部代理不认证完整分布等价。LLaDA8B/Dream7B、W8A8/W8A4、28nm/1GHz 的结果来自综合与周期模拟，不是实测芯片，改变算法的 GPU/Orin 对照也不能纯归因硬件。依赖或质量估计失准、目标硬件不支持、准备成本过高时，普通 dense/parallel denoising 与通用 GPU kernel 继续成立。

独立 kernel launch 对大算子、稳定 control flow 和容易 capture 的 shape 最透明，CPU submission 开销相对计算也很小；CUDA Graph 进一步把重复 DAG 的准备成本移出 hot path。动态 inference、attention 辅助操作和 micro-batch 中出现大量短小算子后，单次 CPU→GPU launch 可能比算子本身更贵，而 graph 又要求可重复的结构，此时静态 fusion 与 graph capture 之间出现一个运行时分支。

重放图的节点结构固定时，子图是否再执行仍可由设备状态决定。[RNN-T 的受限实现](https://arxiv.org/html/2406.03791v1#S3.SS2)用 CUDA 12.4 的条件节点显式接入 while 子图：设备端在进入之前以及每轮结束时计算继续条件，同一编码帧仍可发出多个非空标签，在原 greedy 规则遇到 blank 或达到每帧标签上限时才结束内层循环，并按原有效帧长停止取帧。固定缓冲和设备内谓词避免每步同步回主机，stream capture 本身不会记录由主机执行的分支，条件节点需要单独构造。谓词与状态维护仍有成本，批内最慢样本也会延长循环。应以同输入、同停止规则的原实现回归输出，在运行时缺少必要节点、同步或静态缓冲支持时沿原主机循环执行。<!-- source-family:SF-2024-ARXIV-2406-03791 -->

已知且高频的 shape 可以启动时预捕获 graph；未覆盖的长度却不必永远回退逐 kernel launch。一个条件分支让本次 cache miss 先沿 JIT 路径执行可静态化的计算段，同时在另一 stream 为该 shape 异步 capture；只有完成事件确认 graph 可用后，才插入带容量与淘汰策略的 rolling cache，供后续同 shape 请求 replay。动态预处理和采样仍由 JIT 路径承担，graph 只拥有已捕获的静态子图，而不接管任意动态控制流。<!-- source-family:SF-2026-ARXIV-2604-23467 -->

这把重复 shape 的 host submission 成本换成首次 miss 的 JIT/capture 延迟、额外 workspace 与 graph 驻留、事件同步和缓存失效处理；异步 capture 还可能被 cuBLAS 调用串行化，不能按两条 stream 推断完全重叠。shape 稳定时预捕获仍简单，低重复率或显存紧张时独立 launch、JIT 与受控 padding 仍有位置。受测证据仅为单 H100、FP16、LLaMA-2 7B、batch 1、预热后的长度 10～500；论文文字称全部长度有最低 P99，但 [表 II](https://arxiv.org/html/2604.23467v1#S5.T2) 的逐 token P99 在 350/500 token 分别为 18.90/23.68 ms，高于 TensorRT-LLM 的 16.53/16.65 ms。不能据此承诺并发服务或整请求 tail SLO。

计划准备成功也不保证 replay 时其元数据仍活着。重复 attention 调用若复用 prepared graph，query-length storage、descriptor 的 layout/device key 与当前 scale/sink binding 必须由 wrapper 在整个 capture/replay 生命周期持有；重新 plan 不能释放旧 capture 仍引用的对象，也不能以兼容 shape 沿用不同 strides 或语义。回归因此应加入 `capture → replan → allocator poison → replay`，并与 output/LSE reference 比较，而非仅断言能 launch。[FlashInfer 的 cuDNN adapter 纠错](https://github.com/flashinfer-ai/flashinfer/pull/5350)支持这条窄寿命与绑定边界，且明确拒绝仍不支持的 masking/scaling 与单 token GQA prefill LSE 路径；局部 B200 回归不证明所有 backend 或服务 SLO。保留 prepared state 用内存驻留、完整 cache key 和更多测试换更少准备成本；兼容性无法证明时，重新 plan 或不捕获的已验证路径仍是正确分支。<!-- source-family:SF-2026-FLASHINFER-071RC -->

固定graph还可按输入更新频率拆成stage，分别声明只准备一次的static值、host替换的swap窗口及跨stage/decision的mutable state，再在合法边界把必要region复制为continuation capsule。[FlashRT-PAI的受限合同](https://arxiv.org/html/2610.24349v1#A1.SS1)核shape/plan兼容，却仍依赖host报告变化：新image会使image-conditioned K/V失效，恢复旧capsule不免fresh context；固定device地址又将恢复限于兼容同进程。只保存部分state或漏报更新仍能正常replay出陈旧动作，bit-exact continuation也不等物理正确。Integration、calibration/capture、常驻buffer、snapshot/restore与完整应用回归计费，fusion/precision/overlap收益不相加；兼容、freshness或净费用不合时保原wholecall、独占workspace或重建context，不由局部低延迟批准sensor-to-actuator deadline。
<!-- source-family:SF-2026-ARXIV-2610-24349 -->

重放的资源绑定还可以随执行worker变化，而不是一份准备好的graph可直接交给任意空闲stream。一个任务并行分支让各worker持有自己的stream与buffer，host预备job后优先取本地队列，空队列才窃取其他worker的工作；被窃取graph原来绑定的input、中间buffer和output须先重定向到实际执行worker，stream末完成callback才归还该worker供后续复用。[SET的受限runtime对照](https://arxiv.org/html/2606.05495v1)支持这种准备、绑定、执行与回收分工，不证明所有queued graph的参数更新已与in-flight replay正确隔离；遍历peer queue也不因共享同步较少就成为全调度常数复杂度。两host线程、队列锁、graph准备与副本、重绑定、callback和搬运都付费，六个局部workload的吞吐不能替完整LLM尾SLO。绑定或寿命无法证明、并发不抵调度开销时，保独占buffer的静态graph、原batch同步或已验runtime，不由可launch批准并发安全。
<!-- source-family:SF-2026-ARXIV-2606-05495 -->

CUDA Graph 固定的是重放结构，不是每轮使用的工作描述。若每层共享相同的序列长度布局，可在重放前由 CPU 一次规划：拆分长 KV 段，在多个 CTA 间均衡工作，并把分块到输出行的映射写进约定地址的 workspace。[FlashInfer 的受限实现](https://arxiv.org/html/2501.01005v1#S3.SS3.SSS1)用固定网格的 kernel 消费描述，再按局部统计归并各分块的 Attention 输出；相同长度计划可以跨层复用，并不等于不同形状、模式或布局可随意重用同一图。CPU 准备、复制与同步要靠重用和均衡节省摊销；不满足时换图、重新规划或回退普通 launch。旧版本发布已披露变长 Graph；这里采用论文明确的计划、工作区和归并分责，不从局部吞吐外推线上 SLO。
<!-- source-family:SF-2025-ARXIV-2501-01005 -->

若 page list 必须随层或 head 的稀疏选择变化，另一条路径把工作描述也留在图内：稀疏 decode 可先在 GPU 产生每个 request／layer／KV-head 的 page list，再让固定数量的 thread blocks 读取本行长度、自算 chunk，空 chunk 立即退出，最后以 log-sum-exp 合并。这样把数据依赖的 work partition 留在 replay 内，避免 padding 和每层回 host 重排；[Moira 的受限实现](https://arxiv.org/html/2610.04313v1)以 page key 均值／方差近似 attention mass、每个 query head 先归一出 page mass，再在 GQA 组内平均后用二分阈值选 estimated coverage，预算本身也因此是近似而非真实 mass 保证。相同 lists 的 kernel 控制与同读取量的预算控制须分开：128k 的主要收益来自少读 pages，少量行时成熟 kernel 本身可相近；长 reasoning 下固定比例更易截断，但适当 per-head profile 也可接近。Full KV 仍驻留，summary 另占空间，并非容量压缩；所测单 H200、4B／8B、BF16、vLLM 0.30 不覆盖 TP／量化KV，短请求低并发反而慢，closed-loop median TPOT 也不授开放流量尾SLO。Summary 构建、选择、merge、校准和完整 serving 均计费；质量或负载失配时保留 dense attention、静态预算与普通 graph 路径，不由近似覆盖率代签无损。<!-- source-family:SF-2026-ARXIV-2610-04313 -->

Graph 路径把重复的 shape 固化为可重放计划；若短 task 的依赖和 shape 持续变化，则需要另一种减少 host launch 的执行契约：让受限任务在设备端队列中被领取。这个分支不继承 graph 的静态重放保证，生成执行器时尤其要验证中间状态。

Persistent executor 在进程启动时常驻少量 GPU resources，由 host 把 typed operator descriptor 写入 ring buffer；常驻 warps 原子领取任务、分派受支持的 operator，再回到队列。Runtime 拥有 descriptor schema、operator registry、queue ordering、resource admission 和错误传播，常驻 kernel 只消费已验证任务，不能自行改变 execution plan。这样避免每个小算子都经过完整 launch path，同时保留比固定 graph 更动态的注入能力。

代价是常驻 thread blocks 会与大 kernel 竞争资源，spin polling 消耗功率，backoff 又可能抬高 tail latency；ring buffer saturation、unsupported operator、顺序依赖和 persistent-kernel failure 也需要显式恢复。规则 shape 继续优先 graph capture，粗粒度算子继续独立 launch；只有 profile 证明 launch-bound 且 coexistence 不破坏目标 SLO 时，persistent executor 才值得进入 plan。

#### 设备端任务领取不会自动提供数值与并发证明

Agent 生成 persistent megakernel 时，最终 token 正确仍可能掩盖中间 state corruption。更安全的演进是先把候选限制在 progressive typed milestones，再用独立 mid-state oracle 检查各阶段，并在目标 shape/precision 上做性能 admission。它缩小了搜索自由度并增加验证成本，却把 silent error 转成可定位失败；oracle 只能证明所测状态，不等于形式验证或跨架构正确。

<!-- source-family:SF-2026-ARXIV-2609-12379 -->

中间状态测试还可先用冲突trace选择delay位置，再扰动有限调度以寻找非确定行为，缩减问题kernel后提取顺序程序并对共同规格作证明；这些阶段不能合并成一个“已形式验证”标签。[RESOLVE 的受限验证链](https://arxiv.org/html/2610.05683v1)中NVBit trace不是happens-before或静态race证据，八CTA及可扰动范围不覆盖warp内与全部驻留关系，byte determinism通过也非race-free。原GPU与提取程序的桥仅经有限输入bitwise测试；共同real代数规格证明不授浮点误差界或原并发程序全输入正确。所测100个kernel仅14个走完整链、11个通过，部分mutant race仍漏检。插桩、扰动、缩减、提取和证明全部付费；桥、scope或数值资格不齐时保留独立oracle、保守kernel与Unknown，不由“修后稳定”批准完整megakernel正确性。<!-- source-family:SF-2026-ARXIV-2610-05683 -->

若要把数值语义也纳入证明，可将高层参考与受支持CUDA片段确定性翻译到同一Float32规格，再把并发安全作为另一项带权限的义务检查，而不是先在实数上证明、最后才问浮点误差。[受限Lean/VerCors管线](https://arxiv.org/html/2610.24548v1#S3)能暴露负零、NaN或不同fast-math调用的区别，但确定性翻译仍属于可信面；顺序化证明依赖并发安全，注解也未被保证是最弱前提。超越函数保留为opaque符号时，结论只对共同解释成立，转回部署还须核reference与target逐点实现一致；原文SMT结果亦列为可信，不能缩写成只信一个kernel。支持片段筛选、翻译/规格、证明搜索和独立实机回归都付费，未完成证明可能只是自动化不足。语义桥、注解或实现资格不齐时保Unknown、成熟kernel与独立数值/并发测试，不由条件证明或CPU验证批准实际GPU二进制、安全或性能。
<!-- source-family:SF-2026-ARXIV-2610-24548 -->

若并发语义本身必须进入证明，而不先把kernel抽成顺序程序，可让每个线程在给定读取oracle后执行确定的小步控制流，再把各线程发出的内存/同步事件共同交给PTX一致性约束筛选。读取值既决定后续branch，也必须与合法reads-from来源及顺序相容，不能独立任选一条顺序trace。[LeanPTX的受限模型](https://arxiv.org/html/2611.04447v1#S3)据此处理数据依赖控制流、acquire/release、async copy及tensor-core完成条件；普通程序先后或同地址访问不自动跨proxy建立可见性，未满足相应fence/wait协议时，证明不能把读取或矩阵结果当已就绪。最终输出也由kernel完成后同步observer可读到的全局bytes定义，才能在同一GPU、同stream的顺序launch间传递状态，而不是取文本中最后一次store；tensormap仍有单列边界。

该合同只保证满足launch前提的全部一致、已完成执行给出规格输出；另构造完整执行可排除“根本无执行”的空真，却不证明所有执行终止。模型用精确实数解释浮点，省去部分内存公理以放宽候选执行，且指令/qualifier覆盖有限；ISA级UB-free、解析/规格与ptxas/硬件忠实仍是外部前提，不能由Lean接受反推这些前提成立。手写kernel的局部证明和硬件测试不覆盖任意编译后产物、host并改、并发kernel、多GPU或数值稳定性。规格/逐条语义、证明维护、独立数值/实机回归及hang检测恢复都付费；覆盖、同步、终止或执行桥未闭时保成熟kernel与明确Unknown，不由partial correctness批准死锁安全、完整模型正确或生产性能。<!-- source-family:SF-2026-ARXIV-2611-04447 -->

驻留还不是有用重叠的判据：即使producer与successor的完整CTA不能同驻一个SM，前者逐SM退休仍可让后者先初始化和加载独立operand，再等待真实结果；反过来，producer尚未使用的buffer也不等于另一个CTA已取得准入。[保原operator的重构对照](https://arxiv.org/html/2611.00495v1#S5)指出，准备阶段只需loader，现有准入却检查完整compute阶段的寄存器与shared-memory footprint，因此应把资源资格、准备窗口和依赖可见性分别验收，而不由occupancy推加速。比较persistent与独立kernel时，两边都须保必需的completion ordering：更多prefetch可拖慢release，缩小CTA以抢早进入也可能使算子或后继更慢；按完整序列的净时间和质量选原graph、PDL或persistent，计全部调优与同步费。分阶段释放、partial admission与后续增长在该研究中仍是未测接口提议，不是已有GPU能力；资源或可见性无法确认时保原footprint和保守依赖，不用最终数值碰巧正确批准删fence或跨阶段复用。
<!-- source-family:SF-2026-ARXIV-2611-00495 -->

常驻队列解决了谁领取任务，却不自动解决动态任务依赖怎样生成。一个编译分支把 wait-count、notify 和 trigger 表达为可随 symbolic shape 变化的 event tensor，再 lower 为整数 counter、等待与通知操作；例如 MoE 的 top-k 结果改变 expert 的就绪计数，实际分配边界决定可启动的 GroupGEMM tiles。编译器拥有依赖表达与 lowering，执行器只推进已满足依赖的工作；这是 shape/data-dependent 图与 megakernel 的接口，不是 host descriptor 换一个名字，也没有给任意操作补出内存可见性证明。

静态 per-SM queue 减少全局争用，但要用代表 shape 生成计划，并可能选择下一个更大容量；数据依赖无法静态分解时，保守共同 event 会损失细粒度并行。动态 centralized queue 更灵活，却增加 global-memory push/pop 与争用，作者部分 dense/单 token 配置反而慢于基线。离线编译、warmup、常驻资源和端到端框架开销应一起计费，不能只从更快的单段推普遍 SLO 收益。Shape 规则时保留 graph/static 路径，粗算子或数据依赖调度收益不足时保留独立 kernel；只在实际 profile 与数值验收支持时切换。<!-- source-family:SF-2026-ARXIV-2604-13327 -->

同一依赖接口也可以跨GPU承载，而不把整个工作流重编译成一个megakernel：保留每个kernel的计算主体，在入口领取已就绪tile，在出口发布后继资格。Producer本地保存后继列表和每个consumer tile尚欠的依赖计数，consumer本地保存ready queue；这样高频poll读本地显存，producer只在完成时跨设备写通知。关键顺序是先把输出写进consumer输入区、执行system-wide fence，再递减counter并在归零时发布ready ID；共享地址空间并不自动提供这个顺序，收到一个计数也不能替代数据可见性。Warp-specialized执行可把通知安排到原本等待的warp，经典kernel却仍可能逐wave支付可见开销。<!-- source-family:SF-2026-ARXIV-2607-07862 -->

[CTA-pipelining的受限对照](https://arxiv.org/html/2607.07862v1#S4)支持这条空间流水分支，但主scaling评价是B200/NVLink、BF16输入输出与FP32累加、去掉非线性的多层GEMM，不是完整LLM请求。与TP组合还改变collective组大小，收益不能纯归因通知协议；单wave几乎无重叠窗口，共享NVLink路由又可能争带宽。依赖构造、队列/counter、fence、全部fill/drain和数值回归都计费；sentinel轮询的Lamport方案并非默认安全替代。Shape、拓扑或净延迟不合时，保原kernel边界、较粗pipeline或TP，不由局部MLP更快批准端到端服务SLO。

常驻任务领取还留下一个资源问题：MoE routing 改变本层实际跨 GPU token 量，固定通信 SM 与计算 SM 比例可能让一边闲置。可在 routing 完成后按每 GPU 实际工作量，在设备内联合选择通信 SM 数和 GEMM/combine 的 chunk 数；dispatch 保持完整，通信 worker 完成 dispatch 后先领取一段 GEMM，再回到分块 combine，最后 combine 让所有 SM 参与。这里运行时改变的是本层资源角色与工作粒度，不是重新决定 expert 路由或全局 placement；重复远端 token 可在 dispatch 复用一次传输，combine 仍须处理 expert 贡献。

分块缩短尾部却降低小 GEMM 效率，抢占计算也须遵守依赖与内存可见性。受限 4×H100 SXM、EP4、BF16、batch 1 prefill 实验中，模型挑选配置距实测最优仍有平均 8.2% 差距；MoE 层收益不能直接等同完整请求收益。它依赖目标硬件吞吐校准，不证明 decode、故障恢复或生产尾延迟；workload 稳定或收益不足时保留固定 partition 与普通 kernel。 [必要机制与反证](https://arxiv.org/html/2609.21483v1)。<!-- source-family:SF-2026-ARXIV-2609-21483 -->

固定通信与计算比例也不一定总吃亏：decode的小M GEMM主要受权重流式读取与issue限制时，可让少量SM专做通信、其余专做计算，避免每个SM都为dispatch warps预留寄存器与shared memory。[GC-MoE的受限decode实现](https://arxiv.org/html/2611.04222v1)在Blackwell路径以两个Green Context承载独立资源预算，driver对齐后的SM分区与独立balanced workqueue共同支持并发，而非普通stream自动隔离。Child graph的dispatch与compute是无依赖边的两个根，finalize等两者结束；两根间仍由token-ring block的generation/full-empty交接，W2还须等对应W1输出tile完成，不是依赖边画少了就允许提前读数据。

省去replay末尾的跨rank barrier，也须给出工作区复用的替代顺序：receive counters按parity双缓冲，前置count同步仍保留，finalize在本rank计算完成后system-release发布ready，接收方acquire后才读partial；零token rank同样参与发布。旧generation消费者释放后才覆写ring，reset/翻代与下一次publish要相容，共享同一single-instance workspace的调用仍须序列化。这用持久计数、额外buffer与固定partition换较短尾部，不是无同步或任意并发安全。作者低精decode层对照未隔离partition大小/overlap因素，且混合了weight预打包与架构专用路径；较大M会损失计算资源，shared融合也有局部反退。计入初始化、量化/布局制备、完整dispatch/GEMM/combine与数值/任务回归；硬件、shape、状态顺序或净收益不合时，保原单kernel、普通分阶段路径与较粗同步，不从层median或解析带宽批准端到端SLO。<!-- source-family:SF-2026-ARXIV-2611-04222 -->

在需要每个 SM 都参与矩阵计算、又想把同一层的空闲资源让给通信时，还能把动态调度下沉到 warp。一个目的卡可只搬一次被多个本地 expert 共用的 token 输入，但每个 expert 仍要算自己的矩阵块；因此不能用同一个 token 数估算两种费用。[Weave 的受限方案](https://arxiv.org/html/2611.27765v1)在每卡 launch 时按已得到的 routing 统计，选择 SM 内通信/计算比例以及 scatter 是由计算尾部直接写出，还是交给空闲通信 warp。开头先借用全部 warp 拉取输入，到预定数量后计算侧再切回 GEMM；尾段在该 token 的贡献到齐后再让可用 warp 协作归约。这不取消数据可见性，也不重新决定 expert placement。分工更细以校准、切换和缓冲争用为代价；复制热 expert 虽可降低跨卡不均，也可能把每个块的行数变小、增加补齐和权重读取。所测层级增益不等完整请求收益；工作量稳定、切换费占优或硬件资源不支持时，固定 warp/SM 分工仍是可验证的基线。<!-- source-family:SF-2026-ARXIV-2611-27765 -->

Per-SM queue 的局部性还取决于哪些 SM 实际共享缓存。单 die 的统一 L2 下，平坦任务领取可以继续保持简单；多个 chiplet 各有私有 L2 后，任意领取会把同一 weight tile 的并发访问分散到不同 cache partition。此时 execution plan 可以显式增加 chiplet 级 task：按输出列分配 weight slice，再让 chiplet 内的 workers 先遍历共享同一 weight tile 的 batch tiles，使短暂工作集在同一个 L2 内复用。完成责任也随硬件作用域分层：局部 workers 累积本 chiplet 的完成计数，由最后一个 worker 负责必要的 L2 writeback 和 GPU-scope global event，只有跨 chiplet 的完成条件满足才放行下游 task。局部计数不能被误写成任意 memory model 下都免 fence；不可变 task descriptor、cache partition、可见性操作与事件阈值必须共同成为 plan 的条件。

这条分支以常驻 scheduler 资源、cache 策略和 task 粒度维护换取局部复用，不是把所有 persistent-kernel 加速归因于 chiplet。受限 [Fleet v1](https://arxiv.org/html/2604.15379v1) 的单 MI350X、Qwen3-8B BF16、64 输入/1024 输出、batch 1～64 decode-only 测量中，8 个 scheduler 占 256 CU 的 3.1%；低 batch 没有额外 weight tile 共享，SiLU fusion 在 CU-task 中也有效。batch 32/64 的 cooperative traversal 对 chiplet-unaware megakernel 为 1.27/1.30 倍、HBM read 为基线的 0.82/0.63，但另一种 M-split 在 batch 64 的 read 反增至 1.20。batch 64 的 M-tile 18.61ms 又慢于成熟 vLLM 的约 11～12ms，作者说明尚未加入 K-split 和 attention 优化；对 Mirage 的改善不等于相对成熟 serving engine 或端到端普遍获益。prefill、tensor parallel、多模型及其他 GPU 并未得到同样证明，短 task、寄存器压力或 tile 窗口不能摊销时，应保留原有 static graph、独立 kernel 或较简单的 persistent plan，并重新测完整请求成本与数值正确性。<!-- source-family:SF-2026-ARXIV-2604-15379 -->

共享cache的替换与绕过也须跟随软件dataflow，而不只增大容量：执行前注册tensor/tile与预期访问，运行中由计数提出dead候选，先按生命周期、再按固定tag优先级保留部分working set，并用同一优先级协调bypass。[DCO本版的受限GQA反侧](https://arxiv.org/html/2512.07312v1#S4)是，spatial group让多core共享KV时，首访问直接绕过LLC会迫使后core重复打DRAM，连动态bypass也可比LRU差；只在高争用时绕较慢core、保较快core填充，是共享reuse与污染的有限折中，不是所有GQA通用最优。注册/clear、shape/调度、有限metadata/FIFO、eviction窗口与cache作用域须共同验收，dead提示不授权释放原内存或丢writeback。此处不把2024 LCM已公开的sharedcache/TMU泛机制重算首创，采用的是本版明确dataflow支持及反侧。局部FlashAttention2 trace模拟、longcontext解析外推与TMU综合分别有权限，最佳static gear也不是任意动态策略的一般上界；工作集可全驻留时LRU仍可最好。全部软件/trace、metadata读取、cache/DRAM/面积时序与完整请求/数值回归都付费，模块面积和kernel倍率不授整机实硅/SLO。共享模式、hint或净预算失配时，保LRU/关闭bypass、已验SPM/普通GPU路径，不由更低miss或局部近优批准完整模型普遍加速。
<!-- source-family:SF-2025-ARXIV-2512-07312 -->

在决定使用 graph capture、persistent executor 或继续逐 kernel launch 之前，必须先知道 host overhead 落在哪一层。只看总 “framework tax” 会把执行栈压成一个残差；TaxBreak 按所设 baseline 将 host orchestration 作三层估计： framework translation、CUDA-library front-end translation 与 kernel-launch floor，再用 HDBI 对照 host orchestration 和 device-active time；该工作比不是墙钟或精确因果分解。它是 execution-stack diagnosis，不是 scheduler protocol：profile 可以说明应优化哪一层，却不拥有 request admission、placement 或 plan revision。更细归因会引入 instrumentation cost，且各分量比例随模型、硬件和软件版本改变；大算子已经 device-bound 时，粗粒度 profile 仍可能足够。`arXiv:2603.12465v1` 的证据只覆盖 §III 的三段分解与 HDBI，以及 §IV–§VI 所披露的测试条件，不支持把 request/stage identity 或其他 profiler taxonomy 归因给该论文。<!-- source-family:SF-2026-ARXIV-2603-12465 -->

分层profile若仍把CUDA runtime视为黑盒，可以再向实际提交边界下探，而不把API调用返回当设备已执行。一个受限观测分支在CPU写GPU doorbell时暂停提交线程，从对应channel的USERD读取最新GP_PUT，再沿GPFIFO恢复被提交的pushbuffer；RAMFC旧副本不总能代表这次提交。这样保留的是命令流与提交位置身份，不是请求完成或全部GPU状态的原子快照。[直接命令观测的必要证据](https://arxiv.org/html/2604.26889v1)依赖root权限、修改kernel及watchpoint/shadow-doorbell机制，记录与性能测量分开，扰动和工具维护也计费。其A40/PCIe4对照只说明特定软件栈下的命令及设备计时差异，CUDA11.8与13的整套driver差异不能唯一归因command footprint；raw DMA单次设备时间更不等服务端到端加速。需要不可扰动生产观测、权限不可得或异步写入身份不能解释时，保留vendor profiler与较粗分层trace，分别验收执行正确性和完整请求成本。<!-- source-family:SF-2026-ARXIV-2604-26889 -->

浏览器后端把这条归因链进一步暴露出来：每个小算子既经过 framework 编排，也经过受安全验证约束的 WebGPU dispatch，再执行 shader。Fusion 前后的端到端差值除以减少的操作数，得到的是**每操作的总开销估计**，不是底层 API dispatch 的直接测量；而异步 queue submission 的 CPU 时间也不能简单相加为 GPU wall time。因而应分别保留顺序 dispatch 对照、host 分层 trace 与相同 kernel 的 fusion 对照，明确哪些量直接测得、哪些只是有重叠的推导残差，再决定优化 API、框架还是 shader。

更细的实验增加 profiling 成本，受限 backend 还可能无法取得逐 kernel 的设备时间；跨精度、跨设备对照不能用来唯一归因。[WebGPU Dispatch 的受限研究](https://arxiv.org/html/2604.02344v1)的端到端开销分账主要绑定 RTX5090/Dawn/Vulkan、Qwen2.5-0.5B、float32、batch=1、5输入/50输出 token；多厂商直接 dispatch 与端到端测试扩大了观察范围，却没有证明完整分解跨平台不变。算子已足够大、device-bound 或诊断成本无法摊销时，较粗的端到端 profile 仍合理。<!-- source-family:SF-2026-ARXIV-2604-02344 -->

当分层测量已确认瓶颈在设备 kernel，stall 样本标出的仍只是等待发生处，不一定是可以修改的起因。可从该机器指令沿寄存器、谓词及目标 GPU 的 wait/barrier 依赖反向追踪，提出源代码层面的候选原因，再在相同 shape、精度与硬件配置下改变 tile、访存或流水安排，以数值回归和实际 kernel 时间检验。这样的切片把“该优化执行栈哪一层”推进到“哪条依赖可能阻塞执行”，却不把启发式 blame 权重当作已证明的因果关系；没有可行动瓶颈或采样会显著改变并发行为时，原有 vendor profiler 与较粗测量仍更合适。<!-- source-family:SF-2026-ARXIV-2604-20032 -->

更细的归因需要 PC 采样、指令映射与事后分析，也会受 vendor 同步语义、样本稀疏和分支近似限制。受限的 GPU stall 案例中，专家根据诊断修改过 llama.cpp 的量化矩阵 kernel 和 HipKittens 的 RMSNorm；一个配置上的局部 kernel 改善并不证明工具能自动优化，更不证明 Prefill/Decode、batch 与服务尾延迟同时改善。只有在请求关键路径确实包含该 kernel，且部署配置下的正确性与端到端收益均通过时，才把修订后的 kernel 提交到 execution plan。<!-- source-family:SF-2026-ARXIV-2604-20032 -->

<!-- source-family:SF-2026-ARXIV-2604-17861 -->

### 固定部署可以把 MegaKernel 调度上提到编译期

普通 runtime 根据动态 DAG 在执行时分支调度，适合 shape 和配置变化；固定 deployment configuration 下，反复支付分支与 launch 开销并不必要。编译期 search 可以在 shared-memory、K-splitting 和目标 GPU 约束下选择 MegaKernel execution path，runtime 只执行已验收计划。它减少在线控制，却增加离线搜索、架构耦合和配置漂移风险；shape、精度或资源约束变化即使旧计划失效。无法冻结 workload 或搜索证据不足时，应回退普通 kernel graph 与 runtime scheduling。exact-v1 的作者 benchmark 只绑定披露的 Ada GPU 和配置，不构成跨硬件生产承诺。

<!-- semantic-body-binding:SF-ADA-MK-ADAPTIVE-MEGAKERNEL-OPTIMIZATION-VIA-AUTOMATED-DAG-BASED-SEARCH-F -->

### Execution Plan 可以修订，但只能在安全边界 Commit

静态 build artifact 在 workload 与硬件稳定时最可预测；长会话和 Prefill/Decode shape 分化后，同一 request 可能
需要不同 device placement 或 kernel plan。此时 plan 可以由 runtime 提议修订，但不能在任意 token 中途生效：

```text
model artifact + hardware profile + phase/shape
→ prefill plan / decode plan
→ preload resources and validate compatibility
→ commit at token or phase boundary
→ execute under one plan revision
→ fallback without changing committed outputs
```

Plan identity 必须绑定 model、precision、KV layout、parallel topology、kernel set 与 revision；scheduler 只能在旧 plan
完成的状态边界切换，并保持 committed-token frontier 不回退。动态 plan 用 adaptation 换 preload、迁移、预测错误和
recovery 复杂度；shape 稳定、graph capture 或 tail 可预测性优先时，单一静态 plan 仍更好。Fleet admission 与跨
worker routing 由第 56 章负责，本章只拥有单个 execution runtime 内的安全 commit。

原位更新模型时，checkpoint representation 与 kernel representation 也不能被当作同一个完成状态。低精度权重可能经过 repack/swizzle，甚至改变参数 shape；直接把 checkpoint 值写进已打包 tensor，或 load 后不再执行 postprocess，会让新权重仍被旧布局 kernel 解释。一次更新 session 应先恢复可加载表示，再装入各 bucket，最后完成 post-load 转换；target 与 speculative draft 的 runner 集合和选择条件也必须由同一更新入口显式枚举，不能靠不同路径各自猜测。[SGLang 的具名 refit 纠错](https://github.com/sgl-project/sglang/pull/40777)支持这条表示与 finalize 边界：从 engine 装入和外部 P2P/RDMA 写入的 finalize 路径需要区分，不把 begin/end API 自身称作跨全 fleet 的原子发布。<!-- source-family:SF-2026-SGLANG-0521 -->

额外 session 状态、restore/finalize、暂停与 draft 协调增加更新延迟和恢复复杂度；普通高精度、无打包路径仍可更简单。session 结束只能证明所覆盖 runner 的转换与提交条件，不能自行证明外部写全部退役、所有服务已切换、模型质量或 KV 兼容。相关表示、runner 或 completion 条件无法核实，应保持暂停、重新载入完整已验证 artifact 或回退旧 revision；不能因 checksum 匹配就跳过布局验收。

#### Near-free Parallelism 只能消费不进入 Critical Path 的 Slack

串行 decoding 或每次只执行一个候选分支，在 kernel 已饱和、额外工作必然拉长 step 时最可预测；memory-bound module
与离散 kernel granularity 会留下 compute/resource slack，使少量并行候选的增量工作在特定 shape 下不进入 critical path。
Execution runtime 可以按 module profile、batch/sequence shape、resident weights、SM/HBM 与 kernel variant 估计安全宽度，
只在预计额外工作可被当前 slack 覆盖时 admission，并以实际 step latency 修订 plan。这里 runtime 拥有 overlap 和 resource
admission；第 48 章仍拥有 draft/verify、acceptance 与 committed-token correctness，二者不能因都叫 parallel decoding 而合并。

利用 slack 可降低部分候选生成的边际延迟，却增加 profile drift、resource contention、tail regression 和为探测 slack
支付的无效 compute；“near-free”也不等于 zero-cost。Kernel fusion、并发、MoE routing 或硬件变化都会改变安全宽度，
超出 latency guard 时必须退回串行/更窄并行。`arXiv:2605.30851v1` 的 §3 与 Appendix C 只支持作者对 Dense FFN、
MoE FFN、Attention 和披露硬件的 module-level NFP 分析；Limitations 与 Appendix J 不证明任意 engine、workload 或
production tail SLO 都存在相同免费并行区间。

<!-- source-family:SF-2026-ARXIV-2605-30851 -->

跨节点 fused/megakernel plan 还必须区分 **data movement completion** 与 **全局执行栅栏**。为每次传输等待统一 fence 最容易证明顺序，却会把 NIC、GPU kernel 和 expert compute 串行化；完全删除 fence 又可能让消费者读取尚未可见的数据。更细粒度的执行合同是让 producer 发布带 sequence/epoch 的 completion signal，consumer 只等待其真实依赖，并由 communicator owner 维护跨 rank ordering 与 coordinated abort：

```text
dependency graph + transfer epoch
→ enqueue communication and local compute
→ publish fine-grained completion signal
→ dependent consumer advances
→ group commit or coordinated fallback
```

这种 overlap 用 signal state、wraparound/late-message 处理和更难的 hang diagnosis 换吞吐；它没有把网络语义交给 kernel 自由猜测。通信库、内存可见性或故障恢复不支持精确 signal 时，粗粒度同步仍是正确且可审计的旧分支。

<!-- source-family:SF-PERSEUS-MEGAKERNEL-SIGNAL-ORDERING -->

MoE 的 collective layout 还与 attention 的 TP/DP、expert 的 TP/EP 和 pipeline 切分共同决定可用 overlap。固定并行组与库 All-to-All 在拓扑稳定时最容易验证；跨节点带宽弱于节点内互连时，可以按隐维度重排 dispatch 为节点间分片移动后节点内 AllGather，将 combine 拆成异步节点间 All-to-All 与节点内 ReduceScatter、top-k 加权组合。这样暴露可独立等待的搬运/归约依赖，再由 joint planner 比较模型 shape、并行度、拓扑和 layer placement，而不是先分别选好 attention 与 expert 计划。[MixServe exact-v1 §III](https://arxiv.org/html/2601.08800v1) 提供这条分解；通信轮数阶数降低不是总工作或端到端延迟保证。

额外 temporary buffers、重排、节点内 gather/reduce 和真实 completion 依赖必须进入计划成本。相同 DP/EP 的“平衡”也不是硬件无关最优点：作者 §IV-C 的 Ascend910B 对照偏好 DP=EP，而 H20 对照偏好 DP<EP；sync/async 消融只支持其局部 overlap。不同 backend 的候选空间和执行路径不能拼成统一因果倍率，有限两/四节点负载也不授生产 SLO。Profile 陈旧、workspace 不足或没有可隐藏的通信时，回退固定库 collective/更保守并行映射；模型 expert routing 的语义仍由第21章拥有，本章仅解释其可执行布局与依赖。
<!-- source-family:SF-2026-ARXIV-2601-08800 -->

在缺少可用 GPU P2P、必须经 host 的 PCIe 节点内，重复 token 还可以由共享 host buffer 承载：源 GPU 只写一份 payload 与目标索引，各目标 GPU 分别拉取；减少的是 source egress，接收流量与共享 PCIe/DRAM 压力仍在。Combine 可由接收端 NUMA-local stash、ready flags 和每 token 贡献计数驱动，只有该 token 所需贡献齐全才放行 accumulation，不等待无关 token，也不能把可见地址当完成。[CoMoE 的受限对照](https://arxiv.org/html/2610.09424v1)以 GPU 读写 mapped host memory 实现这条分支，CPU 不在路由 data path，却仍支付 pinned buffers、NUMA、metadata、信号和通信 SM；人工 barrier 消融与单节点 BF16 结果不授所有拓扑、数值或故障恢复。共享链路饱和、可见性/完成无法验收或质量回归时，保留普通库 collective/固定通信计划；GPU 价格估算不替完整服务成本与 SLO。<!-- source-family:SF-2026-ARXIV-2610-09424 -->

#### 从手写 Host Collective 到可验证的 Device-initiated Kernel

host 驱动的 NCCL collective 把同步边界留在 kernel launch 之间，在拓扑固定、overlap 需求有限时最容易审计；把通信下沉进 kernel 后，backend、communication placement、同步范围、issuer granularity 与 chunk size 会共同决定程序是否合法和是否真正隐藏了通信。此时分别调 compute 与 communication 已不再拥有封闭的可实现域，靠通用模型从训练记忆直接生成代码也容易混淆新 API 的内存与同步语义。

一个更强但更昂贵的 execution-plan pipeline 先把这些维度写成显式 directive，并注入 backend API、硬件拓扑和 correctness rules；correctness-first fast path 从静态依赖图生成可编译、可对照 host baseline 的保守 seed，performance slow path 再在带历史测量的有界空间中演化 fusion、stream overlap 与 split put/wait。Compiler/runner 拥有代码生成、编译、正确性判定和测量，Agent 只提出候选，不能因为代码通过编译就提交语义真值。

这种路径减少手工 co-design，却增加搜索预算、judge/测试盲区、测量噪声、工具链版本耦合和错误 kernel 的隔离责任。API 成熟、shape/拓扑稳定或可靠规则已经覆盖时，手工模板与库 collective 仍更可预测。exact-v1 的四组 multi-GPU workload 同时包含训练与推理算子，只支持作者公开环境中的候选生成与延迟结果；不证明 Agent 搜索对任意集群优于专家规则，也不替代训练收敛、故障恢复或 production SLO 验证。第 36 章提供训练 collective 的语义输入，本章拥有从该输入到 executable fused-kernel plan 的验证与 admission。

<!-- source-family:SF-2026-ARXIV-2603-02376 -->

平台知识稀缺时，kernel 搜索还需把“任务要求算什么”与“目标机允许怎样实现”分开：冻结 reference/shape/dtype 作为 semantic contract，installed toolkit/compiler 约束可用 API，其他版本和 vendor 实现只提供带身份的机制线索，不能覆盖 reference 算术。每次试验把 parent、可证伪 hypothesis、取用证据和实测结果绑在一起；对当前 operator 成立的反证留在 task-local 经验，不把一次失败改写成全局平台事实。组合候选也先提出 tiling/dtype/target 相容的机制移植，再独立重验，而不是拼接成功源码。[ASCENDEVOLVE 的受限分支](https://arxiv.org/html/2610.27588v1)增加 KB 制备、检索、版本冲突处理与全部试验费用，论文描述的检查不等形式完备或已核 runtime 强制；有限 testcase 通过和混合 score 改善也不授完整语义正确或同预算净加速。证据身份、相容性或独立验收不足时，保留已验证 library/template 和保守 seed。<!-- source-family:SF-2026-ARXIV-2610-27588 -->

跨GPU执行接口也不能只抽象成可访问指针：tile/subgroup、matrix-engine布局和cooperative prefetch各有参与范围，同context的peer写入还须由release/acquire发布先前数据，普通地址不自动取得跨进程一致性。[SyclKittens 的受限接口](https://arxiv.org/html/2610.04277v1)把这些条件显式交给kernel作者，不能由可移植语法推跨设备数值或同步保证。Intel Max/BF16 Llama8B对照中vendor GQA有重复KV fallback，部分算子退步，较大消息oneCCL更优；进程模型和卡数差异也限制collective唯一归因。布局、同步、prefetch、转换和全部通信计费；拓扑或范围不匹配时保留host库collective与保守tile计划，不将局部算子改进升级为服务SLO。<!-- source-family:SF-2026-ARXIV-2610-04277 -->

通信代码生成还可以把依赖与复用事实交给专门IR，而不只搜索不同的put/wait排布：用token表明同一endpoint上的先后关系，将源buffer可覆写的sender completion与远端payload可见的publication分开，再把复用距离和目标transport能力带入提交计划。[一条受限通信编译分支](https://arxiv.org/html/2611.18145v1#S5)据此合并相互无序的链、在有序队列上把payload放到多个发布信号之前，并只在源复用和队列容量允许的间隔等待完成；无序transport则可能必须先完成payload再发信号，不能照搬同一重排。单issuer也要由实际grid到endpoint的单射及运行时边界支持，框架声明的consumer读取范围与reuse不是编译器自动发现的真值。编译产物应绑定这些事实、transport和shape版本，声明或平台语义未闭时保留原提交/等待与成熟库。JIT、队列、host辅助、所有数据布局与数值/端到端回归均付费；小decode消息的局部优势伴随大消息收敛、融合kernel反慢和首token尾延迟退步，不能用更少doorbell或寄存器批准全服务净速与同步正确。<!-- source-family:SF-2026-ARXIV-2611-18145 -->

多GPU融合还要联合选择“用谁搬运”和“通信工作放在哪些SM”，而不把device发起当作唯一最优路径。大连续块可交host copy engine以少占计算核心；细粒度tile可用TMA在同SM的计算流水内搬运，寄存器指令则支付更多发起/占用成本以使用某些TMA未覆盖的归约能力。另留通信SM可以独立推进归约、先把远端数据搬进本地HBM再复用，却减少可用于计算的SM；同SM编排保计算资源而更受tile/通信形状约束，peer地址可读也不自动得到本地L2重用。[ParallelKittens 的受限单节点对照](https://arxiv.org/html/2511.13940v1#S3)支持这些选择，不把理想max成本模型当已完全重叠。其对等全局布局需要同形区域与有效peer映射；预分配目标减少staging/握手，不取消完成性。采用其NVSwitch multicast路径还须满足专门VMM分配、粒度、注册/绑定及映射条件，不能把普通IPC tensor或multicast地址当可任意普通读取的共享HBM。store后发signal的程序次序也不独证全部payload可见、epoch复用或任意并发正确，仍须对目标内存模型验收。8H100局部fused-kernel/首半MoE与部分更慢shape不授跨节点、整模型净速或SLO；映射/预分配、额外HBM搬运、barrier、占用与编译调优全付费。拓扑、同步或净收益不合时，保留成熟host collective、较粗流水与已验tile计划，而不是靠更多通信SM或更少代码行批准执行。<!-- source-family:SF-2025-ARXIV-2511-13940 -->

#### 异步工作不必永久绑定固定 Physical Core

传统 GPU execution 把 block/warp 放到 physical SM 后，由硬件在固定资源上推进，适合规则 kernel 与生命周期较短的
同步工作。异步、细粒度且等待关系复杂的执行图会改变这个前提：一个 work unit 在等待依赖或 memory 时仍可能占住
它最初绑定的资源，局部 oversubscription 又难以表达跨 kernel 的资源重配。

Resource-decoupled execution 增加一层 virtual execution-resource identity：program 表达尚未绑定特定 core 的工作与
continuation，runtime 根据 readiness、locality 和可用 physical cores 动态绑定；completion、memory visibility 与
committed output 仍由原 execution plan 管理。

```text
asynchronous work + dependency state
→ virtual execution resource
→ readiness-aware physical-core binding
→ dependency-driven issue and dynamic flow-to-unit mapping
→ completion signal and plan commit
```

这用更灵活的 occupancy 和 latency hiding 换 runtime scheduler、context/state storage、fairness、deadlock diagnosis 与
架构耦合；虚拟资源数量过大也可能制造 metadata 和 contention。规则 GEMM、graph capture 已稳定或 runtime 无法证明
suspend/resume state 时，固定硬件调度仍更容易验证。VDCores 的 exact-v1 结果绑定其四类 LLM inference workload 与
GH200/H100/RTX 6000 Pro 环境；本章只吸收 resource binding 变成 runtime decision 的机制，不外推 headline 吞吐。

<!-- source-family:SF-VDCORES-ASYNC-GPU-RESOURCE-DECOUPLING -->

#### 从粗粒度 Offload 到负载观测的 Tensor Placement

按 layer 或 expert 固定切分设备，在 dedicated host、tensor 行为相近且 workload 稳定时仍是最简单、最可预测的
方案。消费级设备和混合 CPU–GPU runtime 改变了这个前提：同一层内不同 tensor 的 GPU 加速收益与传输字节并不
相同，Prefill 与 Decode 的最佳 placement 也可能不同；后台 CPU/GPU 负载、PCIe 竞争和 thermal throttling 还会让
离线最优计划在请求过程中失效。

因此 execution plan 可以把 placement 从粗粒度规则推进为受约束的反馈过程：先按 model、dtype、layout、kernel、
hardware profile 测量每个 tensor 的 CPU/GPU 执行与传输成本，在容量约束下生成 phase-specific placement；再用
pinned host state、异步 copy 与计算重叠执行。Runtime 只观测实际 transfer/compute deviation 并提出新计划；只有
偏差超过 hysteresis、满足 rate limit，且新资源已 preload/校验后，才能在 phase 或 token 边界 commit：

```text
coarse static layer/expert offload
→ profiled per-tensor placement
→ asynchronous transfer / compute overlap
→ observed runtime deviation
→ hysteresis + rate-limited proposal
→ boundary commit or safe fallback
```

这个分支用更高的 profiling、pinned-memory、temporary-buffer、graph rebuild 与 plan-version 成本换取对瞬时负载的
适应。错误 profile、过快重排会把收益还给迁移与控制开销，过慢重排又会长期执行 stale plan；in-flight execution
不得看到半切换地址。第 54 章拥有物理 memory budget，第 56 章拥有 fleet admission/routing；本章只拥有单 runtime
内 tensor placement 的计划身份与安全切换。对于稳定主机、小模型、严格可预测性或遥测不足的 workload，静态
layer placement 仍然更合理。

视觉 MoE 的 offload 还暴露了“输入压缩改变 expert working set”这一特殊分支。固定驻留或只看历史 token 热度在文本
MoE 中容易复算；视觉 token 经压缩后，后续路由访问集合可能更集中，runtime 可以从已压缩表示生成短期 expert-access
lookahead，用它驱动 expert cache 和异步 CPU→GPU prefetch。预测器只拥有 placement hint，真实 router 仍拥有 expert
选择，cache miss 必须回退 host 执行或同步装载，不能改变模型输出语义。

这条分支用较低传输等待换取预测器误差、额外 cache metadata、host 带宽和错误预取污染；收益只在视觉 MoE、给定压缩
策略和 PCIe/内存条件下成立，也没有自动给出 tail-latency SLO。预测命中率或 overlap 不足时，固定热 expert 驻留和
同步 fault-in 仍是可审计 fallback。<!-- source-family:SF-2026-ARXIV-2605-05899 -->

不经过独立设备传输的 CPU 内矩阵扩展，也不能直接视为普通向量核心的替代品：当两类执行资源共用内存通路时，提高合计矩阵吞吐仍不抬高 memory roof。给相同算术强度分别画 CPU、矩阵扩展及协同执行的 compute ceiling，才能区分窄 decode 留给 CPU、中间强度选择矩阵单元、足够大的 prefill 矩阵再分配两路输出 tiles 的条件。[受限 SME 执行计划](https://arxiv.org/html/2606.16332v1#S4)只切互不重叠的输出维，保每个 attention tile 的 QK—softmax—PV 依赖、让不同 tile 在矩阵与向量阶段间流水；weights 在加载时打包，K/V 在产生时写入各自的消费布局，避免每次 attention 重排历史。共享带宽、issuer/cache 竞争和布局转换并未消失，tile 太小或 expert token 过散也可能抵销收益；其 planner 是按 profile 与 shape 的启发式，不是全局最优或跨平台 SLO 保证。Profile、线程/同步、packed 状态及转换、质量回归都要付费，小 batch 或布局收益不足时保留普通 CPU 路径；与 GPU/NPU 的进一步协同属于另一份计划，不能由 CPU 内局部收益批准自动异构部署。<!-- source-family:SF-2026-ARXIV-2606-16332 -->

对同一稀疏乘法，向量与矩阵单元还可以各用适合自己的稀疏格式，再按输出行分责：一部分行保CSR，由向量路径处理不规则非零项；另一部分组成适合矩阵指令的BCSR行块，以较规则的tile换取更多吞吐。不相交输出行能避免两路对同一元素作并发归约，却没有消除共享带宽、线程与缓存竞争。格式、行划分、tile宽度、线程数和数值精度应一起成为执行计划，不能只按非零数或标称峰值平均分工。

[LOOPS的受限CPU对照](https://arxiv.org/html/2511.08158v1)用profile选择这份协作比例；局部拟合不是全shape全局最优，FP16乘法并扩宽到FP32累加也须另验误差，而非继承原高精度结果。矩阵大小、非零分布和输出宽度改变后，padding、转换或资源争用可能吃掉协作收益，局部kernel计时更不能省略格式制备、拟合/搜索、编译与完整模型回归；不同设备功率工具的读数亦不构成同边界整机能效。格式、数值或净质量费用不合时，保留单一路径、原稀疏kernel或dense分支，不由两路都在工作批准通用净速与服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-08158 -->

兼容的执行路径还可使用不同算术与时间组织，而共用中间tensor表示：一条路径直接作整数MAC，另一条在PE内把匹配的非零输入转换为事件、累计后再写回整数结果，再按输出column分给两类core。[受限ANN/SNN计划](https://arxiv.org/html/2511.05215v1#S3)为QCFS网络探索这类共执行；它要求先核量化、阈值、时间窗与溢出范围，不能从同为INT8推得任意浮点模型或两条实际路径已严格等价。离线用validation稀疏统计估能耗/时延并搜索bitmask，线上只派发，改变的是计划成本，不是实时最优或任意输入确定延迟。转换、事件步数、两核/cache与profile搜索和完整质量回归都付费，代理E+λD亦不保证全局最小EDP；关键时间窗未齐处不补成recipe，RTL/周期模拟不当真实训练Serving。语义、稀疏支持或净费用失配时，保原ANN计划、单一已验backend与显式数值回归，不由更高利用率批准无损、全模型省能或生产SLO。<!-- source-family:SF-2025-ARXIV-2511-05215 -->

异构 SoC 上，placement 还可以从独立算子成本推进到 **dependency-preserving microbatch critical path**。单独把
每个 operator 放到局部最快 backend，可能因 CPU/GPU/NPU 间同步与统一内存争用拉长整条路径；更完整的 plan
需要先保留 graph dependency，把可并行 microbatches 和 transfer edge 一起调度，再用 trace 修订关键路径：

```text
operator profile + dependency graph
→ bounded microbatch partition
→ heterogeneous placement and transfer plan
→ trace-observed critical path
→ boundary-safe replan or coarse fallback
```

它获得 overlap 机会，却新增 microbatch search、同步、trace 归因和运行时调参成本；局部 profile 也可能在统一
内存压力或 host load 变化后失效。模型小、拓扑稳定或 tuning 成本高于收益时，coarse layer placement 仍更容易
验证。该分支只说明 execution-plan owner 必须看到依赖和真实 trace，不证明某个异构调度器对所有设备最优。

长上下文推理还需要先辨认被优化的“memory”究竟是语义信息，还是设备 RAM/KV。稀疏 Attention、RAG 和压缩上下文虽然保留信息的位置不同，都可能经历准备索引、计算相关性、选取信息、送入生成四段；它们不是四个必须连续执行的统一 API，而是定位瓶颈的分解。只加速最后的模型算子，可能忽略前面的不规则检索与数据搬运。执行计划应逐段测算计算密度、访问模式、执行频率和跨设备 transfer，再决定哪些阶段保留 GPU、哪些才值得放到 FPGA 等异构设备；跨设备复制若吃掉节省，仍应回退同设备路径。作者的 MI210+U55C 与所测稀疏 Attention/RAG/压缩记忆实验只支持这组条件下的端到端收益，A100 异构对照未在同机直接实测，不能外推为所有长上下文服务的最佳放置。

<!-- source-family:SF-2026-ARXIV-2603-29002 -->

#### Backend Choice 必须携带 Previous-backend State

按 shape 为每个 operator 选择局部最快 backend，比整图静态 placement 更灵活；但连续两个局部最优若跨 device 或 framework，会支付 synchronization、tensor conversion 与 context-switch cost。最小的 transition-aware plan 因而把 previous backend 加入决策状态：只有当前算子的局部收益超过有向切换成本，才提交新 backend；否则延续旧 backend。

例如当前在 GPU，某算子留在原地耗时 5，换设备算只需 2，去程花 2。只看这一步，换设备花 4，能省 1。若下一步只能在 GPU 上做，且必须再花 2 传回，串行总账就变成 6，反而多 1。若后面还有三个同样可移走的算子，四步合计只付一次往返，便是 `2 + 4×2 + 2 = 12` 对 `4×5 = 20`。这个假设只改了后继可执行的位置，说明为何局部切换规则还不等于整图最优。

这条规则介于静态整图与全局序列优化之间。它是 causal greedy policy，成本表必须绑定 phase、exact shape、dtype、device/runtime revision 与测量条件，unsupported operators 继续走静态 fallback。它减少无收益切换，却新增 profile coverage、cost drift 与 classifier regret；新模型 shape 分布变化时还可能比静态策略更慢。稳定单 backend、fused graph 或 framework switch 无法安全实现时，静态 execution plan 仍更合理；只有 integrated runtime 证明转换、dispatcher 与端到端 SLO 后，measurement-backed replay 才能升级为部署结论。

在 FHE 与 MPC 混合执行中，切换成本还由加密表示决定。相邻 FHE kernels 若约定相容 packing，可以避免独立 repack；进入或离开 MPC 时使用紧凑 ciphertext packing，则可减少转换 payload。但最少 ciphertext 或转换次数不是最小端到端时间：expanded packing 若减少后续计算，仍可能值得额外通信。计划必须同时声明输入/输出 layout、CKKS scale 与 modulus level、转换的 fixed-point mapping，并把转换、两侧计算及网络成本共同结算，不能从普通 tensor shape 推出密文边界可自由重排。

Compiler 拥有这份表示和成本计划，Security 继续拥有密钥、明文暴露与参与方威胁模型。数值 round-trip 实测不等于任意输入误差保证，近似非线性也不保持原 Transformer 的精确行为；作者 A100、GPT2/BERT 与 LAN/WAN overlay 的受限结果不能冒充真实跨网生产服务，排除 conversion 的通信表也不能与包含它的 latency 直接混用。packing、数值映射或信任前提不成立时，保留静态加密计划、纯 MPC 或经授权的受信计算路径，而不是让较小 payload 替代安全与质量验收。

<!-- source-family:SF-2026-ARXIV-2604-09975 -->

私有执行的近似还可先在公开可测的中间图选择，再降低到协议，而不将每个非线性近似写死在MPC runtime：先生成可在GPU评价的近似浮点图，再引入fixed-point scale和数据owner，最后翻译成目标协议的通信与算术操作。[CrypTorch的受限分支](https://arxiv.org/html/2511.19711v1#S4)将近似、数值与协议后端分开，按task质量阈值搜索，不让float仿真通过成为最终整数/truncation等价或协议安全证明。公共校准数据与public model是声明的权限，不是可自动公开用户输入；半诚实/不串通前提、秘密share与public常量的归属不能从普通张量shape恢复。应绑定各层近似knobs、量程/scale、owner、截断方式与backend，并以最终产物独立验质量和隐私，跨任务复用亦可能明显退步。搜索低代价knob不保证单调误差或全局最优，原版与后稿的eco阈值和搜索预算须分版报告。全部候选/校准、GPU试测、整数与通信kernel、预处理/TTP和真实协议回归均计费；单次推理倍率不免数小时制备，模拟WAN亦非实网保证。数值、公开范围或威胁前提不合时，保已验固定近似/协议、较高精度或受权可信路径，不由training-free、较小误差或可切backend批准无条件保密和零质量损失。<!-- source-family:SF-2025-ARXIV-2511-19711 -->

私有推理的执行图还可继续降低到RNS limb，而不把每个高层多项式操作直接变成独立kernel。同opcode、相容RNS base与元数据、合并后无环，是横向融合的条件；纵向复用中间值还要排除不安全的跨thread-block依赖。由此才能在少launch/少访存与register压力、spill及编译搜索之间选择粒度。[Cerium的受限编译分支](https://arxiv.org/html/2512.11269v1#S4)把这份合法性、kernel代码和memory schedule共同交给runtime，不能仅凭算术等价或更多fusion批准更快执行。<!-- source-family:SF-2025-ARXIV-2512-11269 -->

编码结构与生命周期也必须进入同一计划：公开明文向量以二次幂stride重复时，可按编码后等价类只存唯一值，再由生成的索引还原读取；这不压缩任意秘密输入，也不增加模型权重的保密承诺。常量、层权重、session evalkeys与中间密文分池，先按liveness/调用依赖确定可复用空间，再让graph只在相容形状、指针与key身份下重放；大权重由host分层预取，不能把host容量、keys和转移从成本中删掉。跨GPU再按keyswitch依赖减少通信并重叠计算，普通多卡版本仍可能比单卡更慢。

原证据的Llama路径只覆盖固定短prompt的decoder blocks到首token，BERT任务质量与CKKS参数也各有特定合同，不证明完整聊天、多token无损、密码实现安全或Serving SLO。编译/graph建立、编码、所有驻留/预取/通信与最终数值/任务回归均付费；表示、lifetime或互联失配时，保较小融合、单卡/静态密文计划与经授权的受信路径。Compiler拥有执行与表示计划，密钥、公开常量权限和参与方威胁模型仍归安全边界，不能由局部GPU倍率代签。

同态linear计划还须区分明文权重乘密文activation与两个密文operand：前者可比较row packing加rot-sum和带double hoisting的BSGS，在rotation、乘法level与key驻留间取舍；后者还要为slot对齐、mask与rescale另付费。[受限CKKS执行研究](https://arxiv.org/html/2512.11135v1#S3)中的小power-of-two方阵接口，不自动覆盖任意矩形或完整Transformer。Shape/packing、明密文权限、scale/level、rotation keys及输入驻留应共同进入计划，少rotation不等全部数据移动更少，更不是密码安全增强。<!-- source-family:SF-2025-ARXIV-2512-11135 -->

若先删GeLU再合并相邻linear，减少的是一份已经改变函数的模型，而非原FFN的无损编译；两个改后版本PPL接近也不能代原模型质量。原每层FFN秒数与特定OpenFHE/禁vectorization/PIN/冷盘输入的roofline不能合成完整服务倍率或所有CPU/GPU均memory-bound。原训练/重训、packing/key与bootstrap、全部密文流量和独立数值/任务/端到端回归都付费，teacher蒸馏建议不当已测恢复。精度、非线性质量或总费用不合时，保原非线性/已验近似、静态密文计划和授权可信路径，不由更浅level或单kernel较快批准无损LLM、普遍瓶颈与实时SLO。

加密稀疏乘法还要先声明“零在哪里”是否允许公开。若两个 operand 的数值都在 CKKS 密文中，server 不能查看值再动态跳零；一条双稀疏执行分支让左侧 CSR、右侧 CSC 的 indices/row pointers 保持明文，按公共内维坐标寻找相交非零项，再对齐其 packed slots。仅需移动的一侧做 ciphertext rotation，乘积由明文 mask 隔离，经过 relinearize/rescale 后再送入结果 slot；这是稀疏 metadata 与密文布局共同生成的计算计划，不是普通稀疏 kernel 原样移植。<!-- source-family:SF-2026-ARXIV-2604-11659 -->

[受限双密文 matmul](https://arxiv.org/html/2604.11659v1)只证明小矩阵算子的可行路径，不认证完整 Transformer、任意精度或全服务隐私。公开 indices 会暴露结构，one-hot 位置甚至可能暴露输入；不允许这份泄漏时只能利用已授权的公共模型稀疏性，或保留不依赖秘密输入支集的密文计算。Rotation/key switching、mask、modulus/scale、packing、密钥与驻留成本均进入计划；所报时间排除了前置格式转换、编码与加密，完全零输入的 GPU 路径仍有反退。结构权限、数值误差或完整费用未验收时，保留静态 dense/单侧稀疏密文计划与原信任边界，不由少 ciphertext 乘法批准普遍加速或更强隐私。<!-- source-family:SF-2026-ARXIV-2604-11659 -->

### Accelerator Readiness 是 Phase × Shape × Offload × Host-control Contract

把整张模型图放到标称 TOPS 更高的 accelerator 上，在 graph 规则、offload coverage 完整、host control 便宜且
Prefill/Decode shape 相近时最简单。LLM 改变了这个前提：Prefill 的大矩阵与 Decode 的小 batch、逐 token
控制可能偏好不同 backend；unsupported operators、tensor/KV conversion、wake/sleep、polling 和 host-device
synchronization 又可能吞掉计算收益。

```text
model graph + phase + shape range
→ supported/offloaded operator coverage
→ backend-specific kernel and memory plan
→ host control + synchronization cost
→ tensor/KV placement and conversion boundary
→ phase-aware backend choice
→ end-to-end correctness, latency, energy and SLO validation
```

因此 NPU/GPU/CPU 的选择不能由单个峰值指标拥有。Prefill 与 Decode 可以选择不同 backend，但切换只有在
tensor/KV identity、layout conversion、handoff completion 和 control latency 都进入 execution plan 后才成立。
单 backend 在切换代价高、offload coverage 不足、模型较小或可预测性优先时继续合理；hybrid plan 用更复杂的
placement、conversion、power-state 和 failure recovery 换取 phase-specific efficiency。

当前公开移动端研究只支持若干 Qualcomm 系统上的 cross-layer 诊断：它没有证明 NPU 普遍优于或劣于其他
backend，也没有提供可复现的完整 PowerBench artifact，部分最佳组合仍是估算而非同一产品合同下的实测。
本章因而只沉淀 phase-aware accelerator contract，不吸收跨设备 headline 百分比。

缩短 host 控制路径还可以不改变 kernel，而把模型控制从 host 代码改成可解释的符号命令序列。离线工具将已编译 graph 的寄存器写入、DMA 触发和完成等待编码为带依赖的 control blocks；runtime binding 再把 tensor/buffer ID 与逻辑 offset 解析到当前物理地址，并维持 receive、compute、send 之间的 buffer lifetime。通用 executor 只推进已解析的命令，目标硬件 adapter 承担寄存器、DMA、poll/interrupt 与 cache flush/invalidate；统一格式不等于任意 accelerator 已具有相同执行语义。<!-- source-family:SF-2026-ARXIV-2604-09565 -->

[裸机 control-as-data 的受限实例](https://arxiv.org/html/2604.09565v1)用常驻内存与轻量平台服务减少 OS 介入，却仍需显式地址权限、cache coherence、在途 DMA 和错误恢复；网络 CRC 仅检查传输错误，不认证模型包或发送方。ResNet/AIE 的特定 tile 人口与小传输对照不证明完整 LLM、同资源总加速或硬件无关 jitter 保证。离线转换、buffer 驻留、驱动适配、网络和平台服务均付费；隔离、依赖/完成语义或完整费用不满足时，保留 OS/driver 管理的成熟路径与原已验 kernel，不由“无 RTOS”自动取得可靠性或服务权限。<!-- source-family:SF-2026-ARXIV-2604-09565 -->

Prefill与Decode还可在同一FPGA区域轮流使用不同attention逻辑，而不是同时常驻两套硬件或将两阶段分给两台设备。把linear、RMSNorm等保在static region，attention所在partial region在阶段边界换bitstream；旧prefill attention完成后，利用其余projection/FFN依赖尾部重叠重配置，decode则等待新逻辑就绪。[受限时分分支](https://arxiv.org/html/2512.11550v1#S3)改变可复用资源和切换时点，不使同一区域同时拥有两个请求的attention身份。RP接口、bitstream/phase、KV/model状态、搬运与切换完成必须共同绑定。<!-- source-family:SF-2025-ARXIV-2512-11550 -->

隐藏一部分切换不等零开销，下一请求从decode切回prefill也要计费；较长可重叠尾部和context分布才可能抵偿bitstream储存/传输及控制。原KV260/BitNet0.73B混合ternary、INT8与FP16路径只支持同板受测配置，跨设备/位宽/PPL不能合成统一能效排名，权重驻留与资源表张力亦不补成完整layout。全部模型/KV加载、两向重配、接口隔离、真实place-route与质量回归都付费；重配时限、状态或多请求仲裁不合时，保静态已验逻辑、较少切换或通用后端，不由时分max资源或局部吞吐批准全聊天质量、无损热换和生产SLO。

### 异构 Kernel Placement 先证明依赖，再决定放置

按 Prefill/Decode 选择设备仍是较粗的计划；同一阶段内部也可能包含偏好不同设备的 kernels。进一步拆分时，不能只把每个 kernel 送到局部最快的 GPU：compiler 必须先从可解析的 PTX 访存区间与已知库语义建立保持原顺序的 read-after-write 依赖，再把跨设备边转成 send/receive、event 与等待。跨迭代复用的 KV 副本还需要明确 delta 的传播与消费顺序；它们是执行计划维护的派生副本，不是改变 token 因果语义的授权。高负载吞吐可以尝试重叠计算与传输，低负载关键路径却常需按相加成本判断，不能用一份离线局部最优表覆盖所有队列状态。

这条分支增加图提取、复制、同步与计划切换成本，并受可证明的访问范围限制。间接地址无法解析时留在同 GPU，collective 留在原同构并行组；权重完整复制与显存余量也必须单独验收，不能因为 placement 求解器未建模容量就假定能装下。[Tessera v1](https://arxiv.org/html/2604.10180v1) 的有限异构 GPU、网络与模型配置支持这一依赖驱动设计，不证明所有 CUDA 图、任意地址或服务 SLO 都适用。依赖不透明、复制过贵或容量不足时，固定同构执行继续合理；跨服务阶段的 PD 状态交接仍由[第55章](55-pd-disaggregation.md)负责。

<!-- source-family:SF-2026-ARXIV-2604-10180 -->

同一张图的最低延迟计划未必是显存压力下要运行的计划。算子的最早开始时间取设备可用与各前驱完成且数据到达两者中较晚的一项；在此基础上，[Chrion v1](https://arxiv.org/pdf/2307.11339v1#page=6)改变延迟和显存的加权代价来搜索候选，再从实测满足单图延迟上限的候选中选较省显存的工作点，不是求得全局约束最优。受测 RNN 中，加大 CPU 放置可以降低显存占用，但更大的 batch 或 I/O 也可能使混合路径比纯 GPU 慢，不能把两个计划的最好值合成一个结果。算子画像、CPU 占用、PCIe 搬运和峰值缓冲均需计费；未找到实测达标的混合计划时，保留已验的单设备路径或降低负载，不从单图结果承诺多请求尾延迟。<!-- source-family:SF-2023-ARXIV-2307-11339 -->

不规则形状还可能迫使执行计划拆开**同一个**算子，而不只是移动整个 kernel。以 Prefill 的线性投影为例：若 NPU 只为固定行数预编译，整块 padding 简单，恰好命中形状时也不需要第二个设备。但 600 行输入可把 512 和 32 行依次交给已有的 NPU 图，剩下 56 行交给支持该形状的 GPU 并行计算。[HeteroLLM 的端侧实验](https://www.preprints.org/manuscript/202501.0901/v1)在可以按输入行独立求值的投影上这样拆分，两路结果仍须按原行位置交给下游，并等待所需结果都已可见；共享内存能省一份显式搬运，不能省这个同步点，也不能把跨 token 的 Attention 原样拆成互不依赖的片段。选择取决于补齐开销和较慢一侧加上接合的实际耗时；尾块太小、设备争用或布局代价抵消收益时，仍用 padding、只串行拼预编译的 NPU 图或单 GPU。受测移动 SoC 的结果不等于任意设备或在线服务的加速。<!-- source-family:SF-2025-DOI-10.20944-PREPRINTS202501.0901.V1 -->

预留图还能回答默认模式是否真的可执行。[llama.cpp b6325 的实现](https://github.com/ggml-org/llama.cpp/commit/e81b8e4b7f5ab870836fad26d154a7507b341b36)在 `auto` 下比较排定的 FlashAttention 节点设备与目标层设备。若不一致，可以关掉它并重新预留；但请求的是当时只能由该路径消费的量化 V cache 时，则明确拒绝，不把不兼容的状态交给回退 kernel。该版源码注明 `--no-kv-offload` 下的设备检查并不可靠，不能把一次预留当全面支持证明。执行计划要同时记录请求模式、实际设备、状态格式和回退结果；若回退合法，也仍需单独核缓冲预算、数值与性能。
<!-- source-family:SF-2025-LLAMACPP-FA-AUTO-KV -->

## 从 Linear 语义到 GEMM 执行

第16章已经把 MLP projection 写成矩阵乘。`M` 是本次投影的行数，`K` 是每行的输入宽度，`N` 是输出宽度。`op` 表示按约定取原矩阵或转置；`alpha` 缩放乘积，`beta` 缩放输出缓冲 C 里已有的值。一般矩阵乘（GEMM）写作：

```text
C = alpha * op(A) op(B) + beta * C

op(A) [M,K]
op(B) [K,N]
C     [M,N]
```

Attention 的 Q/K/V/O projections、MLP 的 up/gate/down projections，最终都会产生不同 `M/N/K`、dtype、layout 和 epilogue 的矩阵乘。数学式相同，不代表执行成本相同：大 `M` 的 Training/Prefill、很小 `M` 的 Decode、多个不同 `M_e` 的 MoE experts，会形成不同 kernel search spaces。

最朴素的 GEMM 可以让每个输出独立遍历 `K`。相邻输出反复请求同一行 A 或同一列 B，缓存未命中就要再读 HBM。若把输出切成 `B_M × B_N` 的小块（tile），沿 `K` 每次只取 `B_K` 项，能否让这些读者共享一次搬入？先看 `alpha=1`、`beta=0` 且整除的情形；尾块不足时须屏蔽越界位置，或按计算语义补齐。

```text
for each output tile C_tile[B_M,B_N]:
    accumulator = 0
    for k_tile in K / B_K:
        stage A_tile[B_M,B_K]
        stage B_tile[B_K,B_N]
        accumulator += A_tile @ B_tile
    store accumulator through epilogue
```

回到四行验证。设 `M=4, K=8, N=4`，一块覆盖全部输出，`B_K=4`。第一段只搬 `4×4` 个 A 和 `4×4` 个 B 元素，就能做 `4×4×4=64` 次乘加：一个 A 供四个输出列用，一个 B 供四行用。第二段再搬 32 个元素，更新同一批 16 个累加值；归约结束再写出。只做一行 Decode 时，每个 B 只供一行用。若把四行拆成四次独立调用，内核总共请求 `4×8×4=128` 个 B 元素；合成一块只需 32 个。这里数的是送进计算块的逻辑元素，缓存可能已经服务了重复请求，不能直接说 HBM 流量或耗时降到四分之一。

一次搬入片上的 A/B tile 会被多次 multiply-accumulate 复用。Tile 太小会降低复用并增加调度开销；tile 太大则消耗更多 shared memory、registers 和 accumulator state，可能降低 occupancy。因而“峰值 Tensor Core FLOPS 很高”只是上限，真实效率还取决于：

```text
useful tensor-core work
vs
HBM/shared-memory traffic
+ address/scale/epilogue instructions
+ synchronization and pipeline bubbles
+ launch and tail-tile waste
```

这条从复用到容量、再到并行度的因果链，是后面比较 kernel 的共同基线。不同分支可能减少子乘法、改变状态表示、重组阵列或选择稀疏支持，但每次都要回答：少掉的工作是否超过新增的变换、供数和同步？以下先沿这些分支检查成立条件，再回到库 kernel 的选择。

### 算法与阵列组织也可以进入执行选择

形状选择也可以向上推进到乘法算法，而不只在同一 GEMM 中调 tile。对足够大的 dense 矩阵，算法库提供的低乘法次数分解可先用稀疏加减组合构造输入、执行较少子 GEMM，再组合输出；省去的乘法却新增中间态与带宽需求。一个受限执行分支按相同局部坐标组成 group，复用一次输入读取形成多路组合，并在子 GEMM 后就地完成输出组合，减少中间结果的片外往返；输入组合仍可能物化，group 加粗也会增加寄存器压力与尾波。选择器因而要共同估计 GEMM、加减和实际 bytes/带宽，所有量保持相容单位，再按 shape、dtype 与设备比较普通 GEMM。[FalconGEMM 的有限对照](https://arxiv.org/html/2605.06057v1)只支持这条执行取舍；按传统 FLOPs 归一后“超过峰值”不等硬件峰值被突破，GPU prefill 的离线权重组合也不能免费，较低中间舍入误差不授逐 bit、完整模型质量或训练收敛等价。带宽占主导、准备不能摊薄、数值或依赖未验时，保留成熟 GEMM；group 内复用更不授权跨 SM 无同步写入。 <!-- source-family:SF-2026-ARXIV-2605-06057 -->

乘法阵列还可以按数值格式组合较小单元，而不只按矩阵shape拆算子：四个4bit子块组合较宽乘法，先求共同最大指数、在CSM内部对齐significand，再由整数adder归约，二维subword共享位移并按mode门控。[JackMAC的受限分支](https://arxiv.org/html/2507.04772v1)省去部分中间normalization/rounding，末端仍须归一舍入并交付16bit输出，不等逐步IEEE FMA或任意长累加等值；原FP8描述未齐也不补唯一格式recipe。格式/scale、subword组合、buffer与末端舍入应共同验收，单层0.2%误差不能替全模型质量。65nm综合/布局布线与周期模型支持面积/密度取舍，却因buffer让整推理慢6.65%，换精度能耗倍率不当同精度净收益。量化、buffer/搬运、解码/舍入、全部硬件制备与独立质量回归均付费；格式、buffer或净质量时限失配时，保成熟单格式MAC/原精度与已验后端，不由少中间舍入批准通用无损和服务提速。
<!-- source-family:SF-2025-ARXIV-2507-04772 -->

点积的实现也可以改变结果何时可见，而不只减少乘法数量。Most-significant-digit-first（MSDF）算术用冗余的−1/0/+1高位数字逐步交付结果；串行复用一个MAC节省面积，却让fan-in越大等待越长。一条固定INT8分支并行读取各lane的activation/weight bit-plane，以AND和popcount归约部分乘积，分别处理两侧补码符号，再用共享carry-save datapath累计row与residual。选择器只读取前导位决定下一冗余digit，并将对应定标量的修正并入residual，避免每一步全宽进位；精确性来自有限输入范围、残差不变量与最后的drain，而不是早期输出prefix已经等于完整点积。Digit-valid未置位的cycle也不能推进输出位置。

[受限算术实现](https://arxiv.org/html/2610.32410v1)在784个物理lane内得到固定INT8的26个精确signed digits；这用更多lane/归约树和供数换取较少串行周期，不是任意fan-in都常数时间。更大输入需切tile，跨tile累加、层过渡及真实storage/transfer不能从预加载operand的core-only结果中消失。匹配MSDF基线是独立架构重实现，同精度/工艺/时钟并不匹配面积；新core更大且功率更高，能量来自映射活动估计而非实硅测量。多engine resident-weight综合、吞吐投影、另一RTL并行度与整数软件准确率须分开解释；共享datapath、控制/valid、buffer、供数与完整模型验收均计费。面积、时序或数据供给不合时，保留串行MSDF、普通整数MAC及成熟GEMM，不由局部精确或大core倍数批准LLM端到端加速、整芯能效或服务SLO。<!-- source-family:SF-2026-ARXIV-2610-32410 -->

Shape 不匹配也可以改变固定计算阵列的分工，而不只是在现有 GPU 上另选一个 kernel。方形 systolic array 对接近满阵列的大 GEMM 简单、数据复用规则；很小或偏斜的 `M` 却会使许多处理单元闲置。一个需要硬件支持的替代分支沿高度把同一 PE 池分成全宽的矩形 slabs，各自保留 activation/weight buffer，并用 output-stationary dataflow 在本地累加同一输出。当 `M` 很小时沿 `N` 分配独立 tiles、片上复用输入；`M` 增大时通过 weight-buffer bypass 沿高度融合 slabs，再以更少的独立组处理 tiles；沿 `K` 切分的部分结果仍按序累加，大矩阵则回到完整阵列，尾块再按形状重组。它重组的是同一 dataflow 下的并行单元，不是更改矩阵语义，也不同于下文按阶段切换 dataflow 的分支。

独立 buffers、mux、slab-level power gating 和供数带宽都有代价，更多并行组也会减少单组的数据复用；不能把它解释为软件让现成 Tensor Core 免费改变组织。[SISA 的受限原证](https://arxiv.org/html/2603.29913v1)以同 PE 数、128×128/BF16 阵列做 RTL、CACTI 与 SCALE-Sim 评价，不是实芯部署；接近满阵列的 `112<M≤128` 反而增加 EDP，另一种重配置阵列在 `M=33–50` 可更好，INT8 与 BF16 的实现不能按相同 PE 数直接视为同硬件。工艺/library 命名也不够一致，不据此采用绝对功耗。所测线性 GEMM 的加权收益不包含完整模型的其他算子、跨设备传输、请求调度与服务 SLO；带宽不足、控制/缓存成本抵消收益或大矩阵占主导时，完整阵列、固定 datapath 与已验证的 library kernel 仍是合理基线。<!-- source-family:SF-2026-ARXIV-2603-29913 -->

### Execution Plan 先拥有 State，再选择 Kernel

序列形式的算子在 Training/Prefill 阶段便于并行，Decode 若每个 token 都从片外重新装载完整历史或递归状态，瓶颈首先是 state traffic，而不是算术单元。状态可放入片上容量时，一个专用分支把 recurrent state 变成长寿命对象，并围绕单 token update dependency 组织 dataflow；每步只搬运新输入和必要输出：

```text
versioned recurrent state layout
→ keep authoritative state on chip
→ ingest one-token inputs
→ execute dependent update stages
→ atomically publish next state and output
```

Executor 拥有 state layout、lifetime 与 commit frontier，kernel 只推进一次合法更新。它减少片外带宽，却受片上容量、固定布局与 operator coverage 限制；短序列、状态过大或模型经常变化时，通用外存路径仍更灵活。`arXiv:2603.05931v1` 只在 §IV-E System Overview、§VI-E Ablation Analysis 与 §VIII Conclusion 所披露的 FPGA、算子和精度上支持这条边界，不证明 GPU 或其他线性 Attention 有相同比例收益。<!-- source-family:SF-2026-ARXIV-2603-05931 -->

状态留在片上之后，还要确定依赖链怎样经过计算单元。仿射 scan 可以在各块先计算局部前缀；一个专用阵列让块内相邻处理单元直传仿射部分结果，块间则由状态单元按顺序接续 carry。这样少往返中间存储，却没有让最终块状态相互独立，也不是增加块数就能消掉跨块时钟。[Mamba-X 的受限评估](https://arxiv.org/html/2508.02977v1#S4.SS2)同时改变了阵列数据流与精度；周期模拟、RTL 综合和 Vision Mamba 质量对照不等实硅、LLM Decode 或 TensorRT-LLM 已实现。应把供数、跨块等待、状态布局、低精度的数值回归分别计费；容量、算子形式或精度不合时，通用 scan 仍是合理基线。<!-- source-family:SF-2025-ARXIV-2508-02977 -->

手写 recurrent kernel 能利用上述状态生命周期，但每个模型特例都要重新证明序列形式与递归形式等价。若算子满足可推导的 state-space duality，编译器可以从 sequence semantics 生成固定大小的 autoregressive state、初始化和 update program；Build-time verifier 保存变换、数值假设与 fallback，Runtime 只实例化通过验证的 plan：

```text
sequence operator semantics
→ derive equivalent recurrent form
→ lower state / init / update into backend IR
→ differential and numeric validation
→ portable autoregressive execution
```

这不是 Speculative Decoding：没有 proposal/acceptance 分支。正确性责任也不是一个由论文提供的形式化 transformation verifier，而是 build/test contract：记录 sequence→recurrent 改写成立的假设，再把 JAX/XLA lowering 与 reference 做 token-for-token greedy decoding 和数值容差下的 differential validation。收益是减少手写特化并复用后端，代价是 IR 语义、数值漂移、unsupported operator 与 compiler-version lifecycle；duality 不成立或验证 Gate 失败时必须回退原始序列执行。Exact-v1 证据只支持 `arXiv:2603.09555v1` §3 的 compiler-suitability 条件、§4.2–§4.3 的 recurrent state/cache 实现与 §5.2–§5.7 的数值和性能评测；§5.8 之外不证明未覆盖精度、算子族或编译目标。<!-- source-family:SF-2026-ARXIV-2603-09555 -->

非recurrent的因果卷积也可以把状态生命周期显式化，而不每组重新求完整特征图：固定像素分组与mask，逐层缓存已处理组的activation，预先提取active kernel位置和权重；当前组只gather因果所需输入，再做相应收缩，1×1路径仍直接消费当前特征。[相对早期Cache-then-Crop的受限扩展](https://arxiv.org/html/2511.10991v1#S4.SS1.SSS3)将工作缩到所需位置而不是整个裁片；跨patch共享同组位置也须先证明这些特征只来自已知历史，不能让并行化偷读尚未解码的像素。

这份复用资格属于模型权重、scan/group、mask、层与数值接口共同定义的状态，不是任意新图像或更新后adapter可沿用的旧activation。逐图适配时，还须先交付并恢复对应量化增量，编码与解码再使用同一概率消费者；拟合loss或少量参数不替代真实码流/数值一致性验收。缓存写读、active索引与gather、权重预处理、全部适配/side bits和完整编码解码均计费，新select相对已有crop的有限收益不能把旧cache的全部倍率重新归给新机制。依赖、数值或净预算不合时，保原masked卷积、已验crop缓存或较保守分组，并分别核码长与完整墙钟，不由少算、可merge或training参数少批准无损codec和免费适配。
<!-- source-family:SF-2025-ARXIV-2511-10991 -->

### Recurrent Kernel 的全融合与 Context Parallel 可能互相牵制

融合减少 launch 和中间 HBM 往返，在单个 recurrent-state 工作集能够充分占用设备时合理；batch 与 head 数很少、长序列却增加串行依赖时，更大 fused kernel 也可能只让少量 CTA 工作。此时把序列切成 context chunks 可扩大并行度，却须传播边界状态与跨 chunk 校正；这些依赖可能要求在两个 fused kernel 中间保留 preprocessing，而非继续追求“一次全融合”。Execution plan 应共同选择 head/batch occupancy、chunk layout、边界状态、校正与 backward 路径，不能把少 launch 单独当作收益。

若 gate decay 确实让旧状态收缩，一条近似分支可在有限 warm-up 后省掉部分校正；恒一或不收缩的 head 仍须走原校正，数值容差和逐 head 验收不可省略。FlashQLA 的[首发实现快照](https://github.com/QwenLM/FlashQLA/blob/59849a34dc0baeae5f56012f25f3f5726fc3fabc/README.md)与[H200 测例](https://github.com/QwenLM/FlashQLA/blob/59849a34dc0baeae5f56012f25f3f5726fc3fabc/benchmark/benchmark_results_H200.txt)只支持相应 GDN/head/shape 的局部选择；噪声阈下近似不是所有 head 的严格等价，短批也有成熟 kernel 更快的反例。CP/校正不能摊销、gate 条件不符或质量回归时，保留非 CP、完整校正和已验 fusion 路径，而不推端到端服务加速。<!-- source-family:SF-QWEN-FLASHQLA-20260428 -->


固定片上 layout 在矩阵 shape 稳定时最容易达到高复用；但仅让算子换到另一组计算单元，不一定消除尾块 padding。一个 FPGA/AIE 上的替代分支同时开放计算 tile 和存储视图：将固定大小的矩阵乘原子操作包在边界可由指令配置的循环内；片上 memory unit 保存一维双缓冲，再按 tile 索引解释成不同矩阵视图，并按指令承担 operand 或 result 的角色。计算侧 buffer 的 block partition 与宽口 I/O 侧的 cyclic partition 分层，避免同一布局被两个访问模式拉扯。这改变的是预编译硬件允许 runtime 配置的范围，不是每次重新加载 bitstream，也不是把物理布线变成任意可变连接。<!-- source-family:SF-2026-ARXIV-2604-07523 -->

收益来自减少无效 padding 和重复片外搬运，代价是指令解码、地址生成、预布线 stream、双缓冲及联合调度。计算与存储单元的数量、容量和内部连接仍在编译前固定；有效 tile、总 operand/result 容量和依赖顺序必须同时满足。作者在 VCK190、FP32 矩阵及不同长度 BERT 中的比较支持这一条件分支，部分基线使用自建解析模型、单 AIE 用 SystemC 计时，不能外推 GPU、LLM Decode 或生产 SLO。shape 大且稳定、控制开销支配或现有库已消除 padding 时，固定 tile/布局仍合理；搜索器的最优性宣传也不能替代合法 schedule 与实测验证。

投机解码还让同一个模型在少量 draft rows 与一组 verification rows 间交替；固定 tile 形状之外，计算 dataflow 本身也可能成为约束。另一条 FPGA 分支在同一个 8×8 PE、64 MAC 阵列中，令单行矩阵乘使用八条 dot-product lanes，多行矩阵乘使用 output-stationary systolic mode；变化由预编译的控制与 memory indexing 完成，而不是每轮换 bitstream。离线、经原型 profiling 的 mapping flow 再共同选择 tile 数、M/N/K sharding、multicast/reduction 和 producer-consumer pipeline，runtime 只执行合法 recipe；target acceptance 与已提交 token 的语义仍由第48章定义。<!-- source-family:SF-2026-ARXIV-2609-24847 -->

切换模式避免一类 kernel 的闲置，却新增 routing/control、banking 与配置成本；增加 tile 也可能因复制和 reduction 降低有效算术强度。SPECTRA 的证据限于 100 MHz XCVU19P、20 tiles 中14个 accelerator、三组70M～774M draft/target配对与短 prompt 的作者实验；相对固定 systolic 原型，LUT/FF 分别增加约82%/79%，不是“同资源免费适配”。正文仅在 roofline 推导假设32-bit weights，实验计算精度未披露，Jetson 对照来自文献 latency，不能推出同硬件优势或生产 SLO。固定 phase、已有高效库、控制开销不能摊薄时，专用 datapath 与静态映射仍合理；搜索 recipe 也不能绕过数值正确性和完整端到端成本验收。

小容量FPGA还可以按decode算子的访问语义分别安排数据通路，而不追求所有算子都变成同一阵列乘法：把GEMV拆给分段DSP链，以AXPY形式累加attention的V避免先做V转置，同时将权重列按AXI宽度对齐并选择burst；embedding则留在外部存储，每token只读所需向量。[Hummingbird的受限分支](https://arxiv.org/html/2507.03308v1#SII)把定点GEMV与FP16特殊算子分层，GQA布局和softmax仍须各自维护，省掉转置副本不等消除所有搬运或数值转换。位宽、量化资产、列padding/burst、KV布局和外存索引必须共同验收；只读一条embedding也要付SD访问与后续传输。作者的4GB/有限带宽端侧原型及单batch、prefill:decode为32:32的短context支持可行执行分支，不代表长会话、并发或任意模型最佳；其量化任务质量未披，Vivado功率估计也不是板上能耗。布局与量化制备、全部SD/DDR搬运、特殊算子/KV驻留和独立质量回归都计费，局部embedding访问下降不直接成为全请求倍率。精度、容量或净质量不合时，保普通连续布局/显式转置、成熟CPU/GPU后端或较小已验模型，不由带宽利用率归一与资源估计批准净速和服务SLO。
<!-- source-family:SF-2025-ARXIV-2507-03308 -->

存储视图还有另一种职责划分：不把计算搬进 memory engine，而让 CPU 保留原有计算，只把张量视图的地址解释移到访存路径。消费者访问一个 alias 地址空间，硬件按配置的 shape、stride 和索引规则拆分请求，从原始存储分散读取，再聚合为消费者需要的 cache line；这样可以避免先物化一份转置或展开后的中间张量。配置 owner 必须共同冻结 alias、物理来源与消费者的布局约定，这不是零成本的软件 transpose，也不是 PIM 计算。<!-- source-family:SF-2026-ARXIV-2604-13319 -->

减少中间副本并不等于减少 DDR 流量：一条 cache line 的 useful bytes 很少时，分散请求仍可能触发完整 burst，地址解码、配置和一致性管理也有成本。卷积中的重复取数、访问方式破坏 SIMD，以及矩阵乘计算掩盖布局转换耗时，都可能让更小的 working set 没有延迟收益。该机制的证据限于 Kria KR260、Cortex-A53、300 MHz FPGA 与 DDR4 上的作者张量算子比较，不能推到 GPU、LLM Serving 或生产 SLO；当碎片化访存更贵、消费者要求连续布局或配置成本无法摊薄时，先物化布局、CPU 变换与成熟连续访问库仍是合理分支。

不规则点集的访存也可以先改变计算支持，再与片上bank共同布局，而不只给原全局算子换地址：按坐标范围递归分区，将叶子内的采样与父分区内的邻域查找组织成局部工作集，再把深度优先布局交给bank和计算单元消费。兄弟叶子复用父范围缓存能减少重复取数，已采样点也可用mask跳过；但叶子内FPS和父范围近邻已不是原全局选择，gather未改feature不能补回先前遗漏的邻居。这是允许有限质量代价时的算法—布局共同选择，而不是语义保持的普通编译变换。

[一项受限点云执行研究](https://arxiv.org/html/2511.07665v1)同时暴露阈值、局部支持与硬件复用的取舍：分区过细会伤任务，过粗又减少加速；按minmax中点轮换坐标轴也不保证均衡或每步缩小，全重合/零跨度输入须另有可验证的progress或回退。分区与layout制备、parent缓存、重训和真实任务回归均付费，cycle/布局布线模型不能替流片或完整设备能耗。坐标退化、跨区关系重要或质量预算不合时，保留全局FPS/邻域、较大范围或原已验后端，不由较少搜索、较规则bank访问和模型化倍率批准几何无损、任意输入终止或通用服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-07665 -->

### Architecture Search 需要 Typed System IR，而不是自由改写配置

手工维护 compute graph、parallel plan 与 hardware placement，在模型和拓扑稳定时最透明；当设计空间同时包含算子分解、并行方式、expert placement 与硬件层级时，分别修改配置会让一次收益无法归因，也无法确认两个候选是否保持相同模型语义。更强的 execution-plan builder 先把 compute graph、hardware graph、placement 与 transformation contract 放进同一个 typed IR，再让搜索器只提交满足前置条件的变换：

```text
typed compute graph + tensor semantics
+ hardware graph + capacity / topology
+ explicit placement
→ semantics-preserving transformation proposal
→ analytical / discrete-event simulation
→ compile, capacity and numerical verification
→ measured replay
→ admit | reject | fallback
```

搜索 Agent 只拥有 candidate proposal；IR/type checker 与 compiler 拥有语义和可实现性判定，simulator 只提供性能估计，真实 runtime measurement 才能支持部署选择。这个分层扩大了 architecture search 的可审计范围，却新增 graph 建模、变换证明、cost-model calibration 与大规模模拟成本；遗漏 KV append、speculation、multimodal path 或真实负载不均衡时，模拟 Pareto frontier 可能合法但错误。稳定小规模部署、模型无法完整表达或 simulation 未校准时，应回退人工计划与真实硬件基线。

RoofLang 的 exact-v1 §2 支持 typed compute/hardware/placement graph、受约束 transformation 与 simulation 的实现，§3 的百分比只来自作者模拟的代表性模型和硬件；§5 明确披露理想 MoE load balance、遗漏运行路径及大模型模拟的时间/内存压力。因此这里吸收 architecture artifact 和 authority boundary，不把模拟收益写成 runtime speedup。<!-- source-family:SF-2026-ARXIV-2609-12551 -->

跨算子pipelining还须证明tile可以直接交接，而不只把各算子各自最好的schedule拼起来。一条受限空间加速器生成分支，把producer–consumer对应维的tile等量、reshape维的乘积关系以及concat/slice要求的full-bound维写成relation network，只枚举不能由这些关系推导的base dimensions。在其支持的无重排转发模式中，还要求tile复用距离为1，且消费者访问次序与生产次序一致；相同tile尺寸或相同外循环排列单独都不够，是否有维度已经full-tile也会改变合法次序。按这一有限模式缓存候选order，减少的是搜索重复，不是证明任意tensor变换都无需buffer。

候选cluster落到硬件时，可以用storage、arithmetic与routing primitives组成可配置图，把不同cluster复用到同一物理资源池；SRAM与PE阵列形状不一致时显式插入decompose/compose与路由，多输入来源则由MUX及配置状态选择。[该生成接口](https://arxiv.org/pdf/2610.32279v1)把tiling、unroll、loop-order与MUX控制编入binary，host dispatch只在已准备的shape range内填写loop bounds和地址。这保留了高层cluster到实际buffer/连线的交接，也限制runtime自由度：生成后compute/storage/interconnect资源已固定，新模型结构或未覆盖的布局可能需要重新生成，不能把可配置称为任意硬件或多chip通信都已支持。

这条接口不依赖接受全部搜索最优性宣传。原文DP状态/初始化/回溯与EDP合并，以及标为LP的并行度式子，尚未给出足以采用完整精确solver的闭合说明；本章只将其作为有条件候选生成，不自行补recipe或批准全局最优。较大cluster也会争用PE/SRAM，收益可饱和。作者加速器侧latency/energy来自性能模型与能耗估计，商用GPU/NPU侧则是设备测量，工艺缩放与理想MoE均衡不能当实硅同条件胜出。搜索、配置/再生成、额外buffer/routing、数值验证和目标runtime测量均计费；兼容关系、资源或估计失配时，保留独立算子、显式物化与已验证硬件计划，不由生成RTL或模拟Pareto签发正确性、净加速或服务SLO。<!-- source-family:SF-2026-ARXIV-2610-32279 -->

即使数学与状态形式已确定，稀疏 Attention 的工作量仍可能随 head 改变。按 head 数静态切分在 token budget 均匀时控制成本最低；S-HPLB 先用 calibration 为不同 head 冻结差异化 token budget，这一步已经选择了 approximation/accuracy trade-off，再以这些预算的估计工作量做 greedy head-to-device assignment，后一步只负责 load balance，不能在运行时悄悄改写预算。收益来自减少 straggler，但代价是 calibration artifact、预算漂移和跨设备通信；负载均匀时静态并行更简单，而分布漂移、互联退化时需要重新校准或回退——这是系统设计推论，不是论文单独证明的 failure guarantee。`arXiv:2603.10353v1` 只在 §3.2–§3.3 和 §5.1–§5.4 所披露的模型、稀疏配置与实验环境中支持预算和放置机制。<!-- source-family:SF-2026-ARXIV-2603-10353 -->

同一条原则也适用于跨 NUMA GPU 的不规则算子，但此时“工作量相等”仍不等于“数据代价相等”。若多个 task 对 operand 的共享范围不同，把它们只按 FLOPs 均分会让全局共享、局部共享和私有数据在互联上反复迁移；execution plan 应先根据共享域与拓扑估算 data movement，再把 task 放到能复用 operand 的 GPU，并把调度决策与 operand generation、layout 和拓扑版本共同冻结。这样用更复杂的全局放置换取较少的远端读和更高 locality，却会增加 profiling、调度开销与拓扑漂移风险；矩阵规则、共享模式均匀或单设备已足够时，静态切分仍更稳妥。`arXiv:2607.28824v1` 只用作者构造的内存访问 trace 与 cycle-level simulation 支持该 NUMA placement 机制，未在真实多 GPU 系统上证明端到端收益、容错行为或生产调度成本。

<!-- source-family:SF-2026-ARXIV-2607-28824 -->

CPU 的多 NUMA 节点暴露了同一种局部性约束，却不能只靠把线程均匀绑到各节点解决：连续 GEMM 的权重分片、上一算子的 activation 放置与线程执行位置可能不一致，增加核数反而增加远端读。一条执行分支为各 NUMA 节点建立本地 tensor pool，按[第37章的 TP 代数](../part-04-training-system/37-tensor-parallel.md)拆成可以独立推进的局部子图，再让 Scatter 重组线程组与输入 view、Gather 求和结果并恢复单图。这样把算子切分、数据位置与线程组织作为同一个 execution plan；并非更换 GEMM 数学或发明新的 kernel。<!-- source-family:SF-2026-ARXIV-2603-07770 -->

子图内部没有跨组依赖时，每组只需在本组算子之间同步，把全局 barrier 留在入口与汇合处，避免每一个局部算子都等待其他组；真正的 Gather、数据移动与全局同步仍存在。[受限 ARM CPU 对照](https://arxiv.org/html/2603.07770v1#S3)使用四个 Kunpeng-920 NUMA 节点、Qwen3-4B/Q4_0 与固定短 prompt/256-token Decode，支持此联合 memory/thread/TP 路径，不单独证明某一个改动的全部收益。更偏计算密集的 Prefill 收益较弱，Scatter/Gather 仍是初步实现，x86、精确基线 revision、并发及重复统计未闭合。节点池、局部子图和同步切换增加管理成本；单节点足够、局部数据共享不匹配或切换费用超过远端访问收益时，保留单图/固定线程池，仍以完整数值与实际请求费用验收，而不是宣称所有跨 NUMA 访问已经消失。<!-- source-family:SF-2026-ARXIV-2603-07770 -->

### Irregular Compute 要先归一为 GEMM + Epilogue Contract

为每个 fused operator 手写 kernel，在 shape 稳定、目标硬件单一时可获得最直接的控制；算子组合增多后，kernel surface 也会扩大。一个中间抽象把可表达的计算归一为 `GEMM + epilogue`：固定经过优化的 GEMM mainloop，只开放 tile-local maps、辅助读写、partial reductions 与有限 running state。RMSNorm 等跨 tile 统计仍需小的辅助 reduction，行缩放在实数代数允许时可延后到相邻 GEMM 的 epilogue，不能把跨 tile 同步伪装成纯局部运算。编译与 runtime 继续绑定 shape、dtype、layout 和数值验收，这是本章接入执行计划的工程责任，而非任意 operator 都已由这个抽象覆盖。

统一表示减少中间张量往返，却增加保存中间态、寄存器压力、额外 reduction 与框架集成成本；缩放位置重排的实数等价不承诺 BF16 逐 bit 相同。固定热点、抽象未覆盖的同步或净收益不足时，专用 kernel 与原 operator 路径仍合理。[CODA exact-v1 §3–5及C.2](https://arxiv.org/html/2605.19269v1)只支持单 H100 上 common Transformer 的非 Attention、非 embedding 前后向与所列 kernel/block 对照，不是完整模型训练或 serving 端到端加速；kernel 层未计的辅助 reduction 在 block 层才计入。其 LLM author 使用示例、实现日志和人工监督，不等无人干预；distributed execution、其他架构和任意 dynamic shape 仍未覆盖。

<!-- source-family:SF-2026-ARXIV-2605-19269 -->

Epilogue融合还可以采用跨kernel的生产者交接，而不把修正CTA塞进同一个grid。对`xW+(xA)B`，一条[受限decode路径](https://arxiv.org/html/2611.03899v1)先在x真正ready后启动独立shrink得到h=xA，再以programmatic dependent launch（PDL）启动低精base GEMM；mainloop可先流式读取W，仅在epilogue首次消费h时等待，并按tenant对应的行段加上hB、一次写output。它改变launch与等待的位置，不删除数据依赖，也不是上一层未完成便读取x。这条Hopper/Blackwell的小batch分支仍受SM竞争、多wave及tensor-parallel缩短mainloop限制，隐藏窗口可能不足；硬件不支持相应依赖launch、batch较大或形状不合时，独立adapter kernels与vendor GEMM仍合理，不能把小batch融合普遍化。

若适配器由每个 token 选择，把请求固定的一组低秩因子作为 epilogue 输入就不再描述整个模型。[LoRA-Switch 首版 §3.2–3.4](https://arxiv.org/html/2405.17741v1#S3.SS2)在首个扩展线性层选 top-2，供同一 token 的各适配层共用。解码沿用已经融合的有效权重，按式 8 减去上一 token 的完整适配增量，再加当前增量，用分组 GEMM 合并跨层权重更新。有效权重随 token 改变，运行时必须明确可写副本和版本、读写顺序及不同请求的隔离，并验证有限精度下多次撤回与合入的误差。原文 Table 7 只支持作者条件下各组件的时延影响。不能承担写回、隔离或误差代价时，保留冻结基座及动态 adapter 的独立计算路径。 <!-- source-family:SF-2024-ARXIV-2405-17741 -->

让训练和rollout共享同一低精base也只消去weight表示差；训练保高精activation而engine另行round时，二者仍非同一数值计算。匹配activation路径可再减少一项失配，却仍有kernel差异与成本，不能由one-copy批准精确采样相等或省去所有importance correction。有限短程RL对照有支持，也有one-copy质量反退；部分硬件上匹配engine反而比校正后的低精rollout更贵，默认eager/online路径同样可能退步。全部shrink、同步、epilogue、选路warmup、adapter传送及新旧任务/服务SLO回归均付费；数值、并发或净费用不合时保独立双copy、已验证的校正与原vendor路径，不让更少base副本或单kernel收益替全训练和多tenant服务签字。<!-- source-family:SF-2026-ARXIV-2611-03899 -->

剪枝后的稀疏率还要翻译成相邻GEMM之间的维度传播：token维M的mask可持续到后续算子，output维N的删除会成为下一算子的reduction维K，而单独删K通常不能等同于删除output。因此相同名义稀疏率可能需要不同的rewiring、额外projection或两次低秩launch；动态mask转indices及gather/scatter又可能引入allocation、破坏static graph，须用预重排或tile内跳算换取规则执行。[受限统一比较](https://arxiv.org/html/2606.09080v1#S3)支持这种dataflow合同，不授通用深度优于宽度：其dynamic-depth恢复步数更多、static-K不能采用相同LoRA merge，quality frontier并非同总训练预算。结构重写、索引、恢复和实际kernel全计费；低batch或布局开销抵消收益时，保原dense或较简单静态分支，按真实Prefill/Decode与质量共同选型。<!-- source-family:SF-2026-ARXIV-2606-09080 -->

全零权重也不必产生可直接丢弃的零激活：bias和非线性可能把它变成常量，删去该unit前须把其对线性consumer的贡献折入bias；跨LayerNorm删除常量channel还会改变其余channel的均值与方差。[受限结构重写分支](https://arxiv.org/html/2606.14346v1#S3.SS3)保存被删常量的数量、和及平方和，从保留channel重建原full-width统计，而不是对变窄输入直接套普通LN。这个等价只属于已剪网络、合法consumer图和声明的数值容差；原pruning仍有损，随后重新开放剩余零位并训练又是另一条函数轨迹。应分别报告mask-alive数量、真正导出的dense shape和目标runtime质量/时延，不能从低稀疏计数或一次rewrite回归推出全训练无损。所有常量/统计状态、特殊norm支持、迭代剪枝与恢复都计费，长循环还可能远贵于一次后处理；图依赖、数值或部署收益不合时保留原mask、简单可核重写与已验dense路径，不由较小artifact批准任意Transformer的相同函数或服务加速。
<!-- source-family:SF-2026-ARXIV-2606-14346 -->

Execution plan也可能消费一个先经质量恢复的更小稠密模型，而不只是把原图编译得更快。只删整层或只删head/neuron，各自保持一种结构粒度，容易控制；混合两种删除时，应先按当前待删层的参数数匹配width分支的删除量，再比较或选择下一结构，不能把不同预算的候选当作同一选择题。若用短恢复后的质量proxy评分，该更新可以只服务于候选比较，选中后保留未短更新的剪枝模型，最后再做完整恢复；结构搜索与恢复预算因此是两个独立成本，而非无损图优化。<!-- source-family:SF-2026-ARXIV-2602-06127 -->

混合搜索空间有效，也不证明复杂选择器必要。[MoP的受限对照](https://arxiv.org/html/2602.06127v1)中，等参数深宽混合优于同pipeline的单轴路径，而随机路径与PPL等proxy相近，后续实验实际使用随机选择。新增证据支持先检验结构互补，再决定是否支付选择器成本；三条随机路径不是稳健性定理，跨论文baseline预算也不完全一致。删除后仍有质量损失，恢复数据、shape与目标硬件的墙钟必须另验；单卡短prompt、batch1的局部延迟不能外推服务SLO。恢复不足、搜索或布局成本抵消收益时，固定单轴剪枝和未压缩模型仍应保留，不能用参数减少替代质量与执行验收。

离线结构选择还可以先学习一个按输入features、层身份与预算条件化的分布，再从supernet取离散mask，继承其权重并微调成最终artifact。[DANCE的受限分支](https://arxiv.org/html/2507.04671v1#S3)将可微gate/Gumbel与导出后的硬结构分开，不把训练时soft/随机选择当部署已经省掉相同计算；独立Bernoulli也不自动保证恰好满足预算C，未闭hardening不补精确采样器。应共同保存supernet、gate/预算、离散结构、继承与恢复checkpoint，分别验结构合法、最终任务质量及真实后端。其部分CIFAR配置弱于其它搜索或原模型，参数/FLOPs预算不等latency，100+100epoch前置训练和最后FT都不能抹去。全部supernet/gate搜索、候选导出、恢复及目标硬件回归均付费；预算、继承或净质量失配时，保固定结构、简单随机/单轴搜索与原模型，不由更灵活分布批准全局NAS最优和服务净速。
<!-- source-family:SF-2025-ARXIV-2507-04671 -->

从逐weight的unstructured评分改为整neuron剪枝时，聚合本身也定义了候选：先取绝对值再平均，会把同向与反向的signed scores都加成较大幅度；先作带符号平均再取绝对值，则允许组内抵消。对不同来源的score，还可先以幂变换调整SNIP分布再标准化，并用percentile处理outlier。[受限structured-AFR分支](https://arxiv.org/html/2607.08027v1#S4)提供这组排序heuristic，不把抵消叫作该neuron因果无用；均值/标准差的幂也不等变换后统计，SNR印式不能授普遍抑噪保证，percentile与标准化次序须随产物明确。校准、评分分布、指数/阈值、结构删除及恢复训练共同计费，Llama/Vicuna/LLaVA的有限质量与局部speedup不签服务SLO。排序、恢复或真实执行失配时，保已验saliency/简单聚合、更保守结构或dense模型，不由更整齐的分数/少参数批准无损剪枝和普遍净速。<!-- source-family:SF-2026-ARXIV-2607-08027 -->

混合深宽压缩还可以先训练可替换的局部模块，而不为每个完整结构重新做一遍顺序恢复。一条[受限DiT分支](https://arxiv.org/html/2511.16156v1#S3)用linear probe及层间CKA变化提出连续区间，再让一个以首层初始化的student直接消费teacher区间入口、拟合teacher区间出口的归一方向；各区间训练时不继承前一个压缩区间产生的输入误差。Width分支另保QKV、用同维linear替部分textstream/FFN并拟合teacher特征。这里teacher提供局部训练输入/目标，不是在部署时交替替student运行；方向拟合不保幅度，全局串起模块后仍须恢复和独立质量验收。

这套构造允许在已测配置中换回原teacher层，得到不同保留量而不额外重训，但换回改变完整函数，也要保留原层资产；不能推成任意ratio、最终finetuned函数恒等或零驻留费。CKA回升端点是工程heuristic，LongTextBench中文校准与同名评价的独立性未齐，逆矩阵/无回升与交叠区间等边界未统一，不在此补一套全模型最优搜索。有限Qwen-Image/Chroma对照仍有指标退步，半参数、三metric加权与所有任务小于3%不是同一口径；部分baseline为作者重实现，完整预算和计时配置未配平。Teacher/caption、全层probe与LS/CKA、局部depth/width蒸馏、最终full-fine、原层资产/配置重组及全部生成和质量回归均付费，参数减少不等同比例显存或服务净速。区间、目标尺度或质量费用不合时，保原层、较浅/单轴剪枝与经核恢复，不由局部linear替代批准全局无误差或普遍量化不兼容。
<!-- source-family:SF-2025-ARXIV-2511-16156 -->

若保留原权重而只优化mask，可以先以校准输入的Gram矩阵定义局部输出重构误差，将binary保留约束松弛为连续可行域，用Frank–Wolfe更新后再阈值化/舍入；这与直接按saliency一次选定或连同权重重训是不同分支。[SparseFW的受限证据](https://arxiv.org/html/2510.13713v1)还可锁住保留预算k中较高saliency的0.9k位置，只优化剩余部分，不是让全部权重的90%保持稠密。连续子问题的下降不授binary mask全局最优，舍入、层间误差和任务消费者仍在：完整FW局部误差更低却可有更差PPL，部分模型的2:4结果也反退。应共同保存校准人口/Gram、warmstart、k与锁定集合、迭代/舍入规则和最终mask，分别验局部误差、全模型质量与真实backend；2048条C4校准/100验证及2000次迭代不等零成本one-shot。全部校准、Gram驻留/FW、产物转换和质量回归均计费，无kernel或墙钟测量时不能由2:4授端到端提速；代理、质量或执行支持失配时，保较保守mask、成熟剪枝或dense路径，不把更好重构误差签成语义保持和服务收益。

<!-- source-family:SF-2025-ARXIV-2510-13713 -->

若mask已经选定，则可反过来固定所有被删位置为零，只重构剩余权重。对同一线性映射的校准输入X，各输出权重向量共享半正定Gram H=XᵀX；被删位置的增量固定为原权重的负值，其余增量作为自由变量，局部输出平方误差便成为可分批求解的凸QP。[OPTIMA的受限重构分支](https://arxiv.org/html/2512.13886v1#S3)用bounds表达固定位置、以共用H做batched迭代，避免为每个向量另存大约束矩阵；这不重选mask，也不把不同输入的子层自动变成同一H。达到该代理的最优不等任务或全模型最优，半正定也不保证解唯一，有限容差/未收敛跳过的实际产物更不能称每层已精确最优。校准/Gram、mask、solver容差/迭代及接受或回退状态须共同保存，分别验局部重构、完整质量和目标backend。单H100的离线剪枝仍需小时级工作，全部校准、Gram驻留/求解、激活重算、packing与回归均付费；相同稀疏格式不保证相同墙时或净速。代理、收敛或部署收益不合时，保原权重/较保守mask、成熟恢复与dense路径，不由QP全局性质或one-shot名称批准无损和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-13886 -->

压缩的校准目标还取决于部署时哪些输出选择已由执行器接管。固定前缀下，若 grammar 在当前位置只允许一个 token，该位置的 constrained cross-entropy 对当前 logits 的直接梯度为零；但它的 hidden state 仍会影响后续 decision，不能据此任意删掉全部格式相关计算。[SKIM 的受限分支](https://arxiv.org/html/2611.07558v1#S3)因此按 context、decision 与 format 位置重新加权重构，并在实际有效词表内蒸馏，让较小模型把容量更多留给自己仍须作出的选择。这个优势绑定同一 grammar 和受约束部署；free-generation 的明显退化不是免费保住通用能力，换 schema、开放无约束请求或进入多步轨迹后都须重验。名义 sparsity 只相对可剪单元，导出后的 dense shape、恢复训练与完整 Prefill/Decode 质量—时延另计；标签、grammar 或总收益不合时，保较低压缩、混入原蒸馏目标或未压缩模型，不以格式由外部保证批准动作语义正确或全服务净速。
<!-- source-family:SF-2026-ARXIV-2611-07558 -->

如果mask仍只按当前学生的任务梯度形成，之后才加蒸馏，就没有让teacher影响“保留哪些权重”本身。另一条[受限one-shot分支](https://arxiv.org/html/2511.16653v1#S3.SS3)先在已适配学生上，用真实标签CE与冻结teacher的normalized-logit蒸馏损失共同求梯度，对每项取|W·grad|，经EMA和bias correction形成global saliency，再选一次mask；恢复阶段另选普通CE或KD。Teacher监督进入score是新增的选择接口，KL/归一化本身不是新的真值；score是当前人口和目标的一阶敏感proxy，不是知识所在或不可删参数证书，Alg1的score循环也不能仅凭train-mode补成同时更新student参数。

一次选mask不等一次forward或无需恢复：还要支付原ImageNet/目标任务适配、KD及三epoch score反传。原k-th-smallest/TopK阈值和严格大于条件不统一，ties也会改变保留量，精确p%配方继续隔离，不自行改成>=；独立teacher-score接口不因此变通用剪枝原则NC。恢复要同时约束gradient和已有SGD momentum，不能由rawgrad mask单独签全部optimizer写保护。有限ResNet/CIFAR/TinyImageNet中teacher并非处处更强、KD和极稀疏配置也会退，预训练资产/恢复/搜索预算不等；表中分钟latency是压缩训练流程，不是稀疏推理。全部teacher/student制备、score/EMA、globalselection、masked恢复与状态、搜索及真实kernel/质量回归均计费。代理、保留量或执行收益不合时，保普通saliency、较保守mask与dense路径，不由更多zero批准硬件省量、无损或大模型迁移。
<!-- source-family:SF-2025-ARXIV-2511-16653 -->

精度也可选择时，结构搜索还可把保留哪些通道与哪些通道留高bit放进同一静态候选，而不先冻结稀疏率再量化。[受限联合分支](https://arxiv.org/html/2606.07819v1#S3.SS2)用hypernetwork的离散mask近似，在同一language-model loss与理论总字节惩罚下权衡width和precision；它产出离线artifact候选，不是按当前token动态分预算，也不由STE或soft budget penalty保证全局最优、严格码率或完整export正确。理论参数bit不含全部scale/KV/临时状态，质量与硬件支持仍须分验；同数据比较也未配平全部搜索/恢复费用，局部任务可退。作者prefill结果还包含custom mixed-precision kernel、融合与KV降精度，decode峰值内存不等TPOT，不能把全部收益归给联合搜索。校准、全模型搜索、layout/量化与回归难以摊销时，保固定结构后PTQ、成熟2:4或原稠密高精度分支，不由更好的离线Pareto点签发同质量服务加速。<!-- source-family:SF-2026-ARXIV-2606-07819 -->

当参数或 FLOPs 无法稳定排序目标设备的延迟，而每个候选的质量恢复又很昂贵时，搜索预算也应分层：从同一 checkpoint 剪枝并继承权重，先密集测量较便宜的目标 runtime 延迟并拟合代价模型，再把短训练的质量评估投向可能改善 Pareto 前沿的候选；短恢复只近似预测最终质量，选中后仍须支付完整恢复与任务验收。这样可以联合选择深宽与 attention pattern，却不能把较少算术量当成较少时间：[受限移动 CPU 证据](https://arxiv.org/pdf/2603.15954v1)中，chunk 与 ring-buffer 的实现限制使 sliding-window attention 在所测配置下反而更慢，连续跳过过多 attention 也损害检索质量。窗口、chunk、精度、backend 和质量 proxy 共同属于搜索合同，换设备或部署路径就应重新校准；该单手机实验也有更小模型或特定长度反退，不授普遍加速。搜索、短训练、最终恢复与兼容成本不能摊销，或没有可靠的目标测量时，固定深宽剪枝、成熟 attention 与未压缩模型仍是合理回退。<!-- source-family:SF-2026-ARXIV-2603-15954 -->

缩小宽度也不必只删除坐标：将相似参数行聚成簇、替换为簇均值，再合并重复输出并适配下一层，可以得到另一种更小稠密 artifact。参数空间中，这是投影到“同簇行相等”的子空间，而不是把被删行置零的坐标投影；聚类、下一层适配、normalization reset 与恢复预算都需绑定最终 artifact。[受限投影分析](https://arxiv.org/html/2602.18116v1#S2.SS3)以比剪枝多一个 rank 的构造给更小参数偏差，并在参数-Lipschitz假设下得到更紧的损失偏差上界，不证明相同 rank 的实际任务损失总更小，更不保证改写非线性网络后严格保留原函数。匹配保留规模的局部实验仍有学习率/训练状态依赖和小 LLaMA 反例，投影误差也不是 runtime 收益。聚类搜索、重置、恢复训练、真实布局和 kernel 验收继续计费；簇结构不清、质量失败或适配成本不能摊销时，坐标剪枝、原深宽删除搜索与未压缩稠密模型仍是合理分支。<!-- source-family:SF-2026-ARXIV-2602-18116 -->

合并坐标还可依据校准activation而不只比较参数行：用激活间L1距离定义代价，以OT/Sinkhorn软分配把原神经元合到较窄支持，再通过QR及必要的伪逆适配相邻consumer。[DotResize的受限分支](https://arxiv.org/html/2507.04517v1)把选择何者合并与下一层如何读取分成两步；满rank换基的恒等不能移给降维，原文明确的近似仍需完整网络回归。校准人口/范数、传输映射、PCA前置、RMSNorm/QKV和残差shape须与导出artifact共同保存，不把较少neurons当免费可执行。局部压缩仍损PPL，70B的20%配置可弱于直接切片，单独OT也不保证优于PCA；最少驻留GPU数乘128token延迟的计时不等同机服务SLO。校准、OT/QR、恢复与导出、布局和全任务/实际kernel费用都计入；映射、形状或净质量不足时保较宽支持、较简单PCA/剪枝与原稠密路径，不由低投影误差批准无损函数和普遍加速。

<!-- source-family:SF-2025-ARXIV-2507-04517 -->

压缩也可以把约束放到训练之前：先让一个卷积 kernel 的对称位置共享同一参数，再按每个 symmetry orbit 保存一个代表值，接收端按声明的形状与对称关系展开。这改变了可学习的函数类别，而不是把任意已训练模型无损折叠；约束训练、量化格式、orbit 映射和包丢失处理共同定义 artifact。同一代表值展开到多个位置，还会复制它的量化或传输误差，不能把这些副本当作独立 noisy measurements 再平均。<!-- source-family:SF-2026-ARXIV-2604-17371 -->

因而投影回对称子空间，只能消除重建后额外引入的非对称分量；若错误本来就在共享代表值上，展开后仍在该子空间，第二次投影不会纠正它。[受限 codec 与反侧](https://arxiv.org/html/2604.17371v1)的更小 payload 可以改善特定独立丢包模型下的完整接收概率，却没有建立任意信道去噪或相同总 bit 预算下普遍优于剪枝。训练函数限制、CRC/零填充、索引与包头、重建和实际执行均须计费，分类质量反退或信道假设不合时，保留原稠密/结构化模型、成熟编码和可靠传输，不以参数数或模拟链路时延替代质量与部署验收。<!-- source-family:SF-2026-ARXIV-2604-17371 -->

把线性层写成两个低秩因子，只缩小了权重；若执行仍先把低秩表示展开成完整宽度的Q/K/V或FFN activation，再交给普通算子，峰值工作集仍可能很大。另一条执行分支保留低秩中间量，将重构、非线性和后续收缩按tile流过片上存储，避免把完整宽activation写回HBM。它改变的是压缩产物的消费计划，不是再提高压缩比例，也不把上游SVD的质量损伤消除。

[受限encoder对照](https://arxiv.org/html/2508.01506v1#S5)中，更强融合虽继续少存中间量，却可能因额外重构和较差并行而更慢；rank降低后残余buffer也会形成内存floor。应联合保存因子/rank、head划分、tile/工作集与压缩基线，分别验质量、峰值与完整调用延迟。所测BERT/RoBERTa、L40S与固定batch/序列不认证任意decoder、边缘设备或服务SLO；分解、恢复训练、布局和全部kernel费用均计入，净质量/容量/延迟不合时，保更高rank、较少融合或原dense路径。

压缩权重还可以改成原生执行的张量结构，而不只保存因子、运行时先还原dense矩阵。先按声明的bond维度将输入reshape（必要时padding），让多个local tensor分支分别作用于部分坐标，再平均合成原输出接口，是一种受限dense-linear替代；分支数、tensor化维度和被替换block共同决定可表达函数与执行成本。[MixT精确v1的Methods/Results](https://arxiv.org/html/2605.25344v1)保持这种operator直接前向，并在固定3000步恢复后沿不同block深度/顺序测MMLU退化边界；它不是原函数恒等改写、通用容量阈值或v2的理论叙述，直接压缩的退步与Qwen/Llama不同转折均须保留。权重匹配、恢复训练、padding/收缩布局及专用kernel均计费，FLOPs减少不等吞吐增加，H200实测峰值低于24GB也不等24GB设备已运行；质量、布局或恢复预算不合时，保较浅替换、普通低秩/稠密权重与成熟kernel，分别验完整任务和实际执行，不以一个稳定MMLU区间批准全部能力无损。<!-- source-family:SF-2026-ARXIV-2605-25344 -->

压缩还可以保留每个向量的维度，却减少逐类独占的向量：用每层少量共享因子逐项绑定，形成M条路径，再由C×M的类别权重组合，而不是给C类各存一份D维原型。[受限组合分支](https://arxiv.org/html/2511.03911v1#S3)将class bank换成因子bank与head；持久量须同时计DΣL_i和CM，逐路径消费可免存全部中间向量，却仍支付组合、归约、head更新与encoder费用。保留D也不保证保持评分语义：若输入h先参与每条逐项绑定，组合结果又与h点积，按打印式得到的是对h²的加权和，因此h与−h不可区分，不是原固定prototype对h的线性评分。这是表示直接推断，不是作者已验全部任务的失败；依赖h的类别bundle也不能跨请求当固定原型缓存，若另物化静态系数再对h²评分，就要重新计C×D驻留与数值归约。因子、head、输入变换、物化或流式规则和精度应共同绑定，并分别验质量、真实峰值与完整执行；有限HDC结果不授LLM无损替换，未闭硬件配置也不授全系统能效，较深分解还可能更慢且明显损质。固定投影/全部训练和搜索、bank与工作区、逐路径计算及独立设备回归均付费；评分身份、质量或内存—算力预算不合时，保固定原型表、较浅分解或已验证的原dense路径，不以高维不变或少trainable参数批准等价与净速。

<!-- source-family:SF-2025-ARXIV-2511-03911 -->

剪枝校准也可同时问通用域与目标域，而不把一种activation统计当所有负载的重要性：比较两域channel范数，按差额提出exclusive/shared分区，再对共享部分混合两份保留分数。[受限task-aware pruning对照](https://arxiv.org/html/2510.22489v1)使校准人口进入mask选择，却不证明这些channel就是可分离的语义知识；未归一的范数差会受样本量/尺度影响，两份分数相加也不天然精确加倍。Domain、样本量/归一、阈值、pruning范围与最终pattern须共同保存，质量/通用保留与实际kernel分别验收；校准、搜索和恢复全计费，无实测执行不能由稀疏率推速度。域统计、保留质量或后端不合时保通用/混合校准、更保守mask或原dense，不由task标签批准无遗忘。
<!-- source-family:SF-2025-ARXIV-2510-22489 -->

### 两种稀疏性必须共享地址合同，却不必共享 Kernel

只做 static weight pruning，layout 稳定、容易提前编译，但不会利用 input-dependent activation sparsity；只做 dynamic
activation pruning，能随请求选择，却仍要读取 dense weights，且索引与分支开销可能吞掉收益。当 small-batch Decode
进入 memory-bound 区域，两者可以组合为同一 column-addressable sparse format：静态 mask 决定哪些 weight blocks
存在，动态 mask 决定本轮哪些 activation columns 参与，再由共同地址合同定位有效数据。

```text
static weight sparsity
→ input-dependent activation sparsity
→ shared addressable sparse representation
→ Decode: sparse matrix-vector path
→ Prefill: Tensor-Core sparse matrix-matrix path
```

这先确定了两种稀疏性的分工，而不是声称二者自动相加就更快。下面从静态 pattern 的形成与布局开始，再转向动态 support、校准人口和索引执行：质量选择决定哪些数据还在，地址与 kernel 决定少掉的数据是否真的少搬、少算。

按权重大小做非结构化剪枝，可以在全层自由分配零，却未必符合内核的取数方式。设一行权重沿归约轴分成两组，非零数为 `[4,0]`。全行一半是零，第一组却装不进只留两个值的槽位。若改成 `[2,2]`，还须告诉内核这两个值各乘哪个输入。例如 `(0,3,0,5)` 对应输入 `(a,b,c,d)`，压紧后要用位置还原 `3b+5d`，不能按连续地址算成 `3a+5b`。位置元数据同样要存、要读。

为直接得到规则结构，一条训练路线联合优化权重与 soft mask，用局部二阶敏感度定义保留目标，再通过 progressive annealing 把连续 mask 收敛到明确的 `2:4` pattern。
训练侧拥有 mask 演化和最终权重，compiler 只接收冻结的结构化 artifact；runtime 还必须证明目标设备确实选择了对应
sparse kernel，否则参数稀疏只是文件属性而不是执行收益。

逐步硬化减少一次性剪枝的质量冲击，却增加 Hessian 近似误差、annealing schedule、重训练成本和 pattern lock-in。
作者实验支持其模型与稀疏设置下的质量恢复，不证明所有 layer 都应共享敏感度或任意硬件都能提速。若目标 backend
没有成熟 `2:4` 路径、恢复失败或 shape 太小，稠密权重与稠密 kernel 仍是正确 fallback；训练过程的 mask/optimizer
状态归第 28 章，本章只拥有可执行 artifact 与 kernel admission。<!-- source-family:SF-2026-ARXIV-2605-06402 -->

结构化pattern也不只剩固定2:4：另一条分支让训练侧直接产生成块的非零支持，再把权重保存为blocked compressed sparse column（BCSC）。执行 `Y=XW` 时，kernel沿block-column指针和row索引，只加载对应的 `X` tiles并累加非零 `W` blocks，而不是先还原dense权重或把任意CSR填充成block。较大稀疏block更容易复用数据与匹配Tensor Core，却限制了训练侧选择哪些权重保留的自由度；布局、block形状、索引与最终mask因而必须一并交付。训练中的prune/regrow属于产物形成，不能仅由最终低非零数推断全过程显存下降。

[BLaST的受限实现](https://arxiv.org/html/2507.03117v1#S3.SS3)以这一布局及MLP融合支持实际稀疏执行，同时仍支付索引间接寻址、mask/布局生成和质量恢复费用。其训练保留dense权重/梯度与额外稀疏副本，局部BF16高稀疏kernel倍率不等完整生成或前训练倍率；所测模型的PPL与任务分项仍有退步，不能将95%稀疏写成普遍无损。较小shape、稀疏不足或质量不合时，保留dense kernel、较细mask或成熟2:4路径，分别验最终artifact质量与目标硬件端到端时间，不由少乘法批准服务SLO或数据中心成本同比下降。

固定2:4 core之外，也可在其输入、输出两侧保留较小的block-diagonal变换，以三个算子共同近似原 dense 线性层。为什么外面再乘小矩阵会有用？假设一组四个输入都需要相加，直接在这行只留两个非零权重，无论怎样选都会漏掉两个输入。若先在两个小块内分别算出 `x₁+x₂` 和 `x₃+x₄`，核心层只需从每块读出那一个和。算术没有消失，部分工作被挪到了输入变换。实际变换还得让其他输出行共用，不能假定它恰好适合每一行。

[受限压缩分支](https://arxiv.org/html/2510.05528v1#S3)用校准activation加权的逐层重构目标，交替优化连续wrapper和组内稀疏mask；one-shot只是不做全网重训，不是无校准、无迭代或一个forward。它用额外表达能力缓解硬pattern的损失，也增加参数、乘法、存储与kernel交接；只让core走稀疏tensorcore，不能把整层按半参数或峰值稀疏吞吐结算。局部proxy的收敛不授全模型质量或实际joint Adam同保证，受测任务/PPL仍可差于dense，wrapper又可比普通2:4更慢、更占内存。校准、搜索、三个算子/metadata与完整生成回归都付费，matvec与大batch generation的收益不合成通用SLO；block/shape不兼容、质量或净成本不合时，保留普通2:4、较保守剪枝或原dense，不由更好的重构分数批准无损和生产加速。
<!-- source-family:SF-2025-ARXIV-2510-05528 -->

固定稀疏主体后，还可以另保一份被删除权重的低秩近似，而不继续改mask或训练wrapper：以原dense与pruned权重之差做截断SVD，把两个因子的输出加到稀疏层输出。[GLUESTICK的受限分支](https://arxiv.org/pdf/2510.08464v1)保留的是主体2:4格式，完整有效算子通常已不稀疏，不能将两路总执行按一份半参数GEMM结算。权重差的最佳Frobenius近似也不等输入加权误差、任务成功或闭环安全最优；动作token重新有效仍可零成功，局部恢复也未消除相对dense的损失。应绑定dense参照/剪枝范围、mask、rank与两因子、真实稀疏kernel和完整action配置，分别验质量、操作化违规与执行费用；动作消费者的真实安全边界仍由[第26章](../part-03-multimodal-world-models/26-multimodal-embodied-vla.md)承担。全部校准/剪枝、分解、旁路驻留和matvec、失败动作与回归均计费，无新增训练不等免费恢复，容量减少更不证明实测速度/能耗。原参照不可得、rank/质量或backend失配时，保更保守剪枝、原dense与可信controller，不由谱形状或较低模拟违规率批准无损和物理安全。

<!-- source-family:SF-2025-ARXIV-2510-08464 -->

若固定稀疏主体再补一次低秩残差仍不够，也可以让两路互相改变下一轮的重构目标：先在当前稀疏残差之外拟合低秩项，再对扣除低秩项后的剩余重新剪枝，以校准activation加权误差分配同一参数预算。预留的高salience权重也必须计入总量，rank与稀疏率不是各自免费取得。需要恢复训练时，可以冻结稀疏项、直接更新产物已有的两个低秩因子，而不再新增一份LoRA；这是压缩算子的持续适配，不是始终保留原dense基座的零增量初始化。

[SSLC的受限联合压缩](https://arxiv.org/html/2510.26446v1)支持这一交替producer与因子复用分支，不授精确执行配方或全局最优：输入salience的对角近似、近似低秩求解与剪枝，不能继承“每步同一目标精确最优”条件下的下降结论，局部形状/奇异与零值guard也未闭。恢复前后仍有任务损失，模拟双engine周期与有限nm-vLLM生成计时分开，不合成全部模型实测至少某倍率。校准、全部交替/预算搜索、稀疏metadata、两因子GEMM与相加/布局、可选恢复训练和独立原能力/完整生成回归均计费；重构、恢复或kernel净质量费用不合时，保固定稀疏主体加单次补偿、更高rank/密度与原dense，不由少参数或可训练因子批准无损、完整knowledge保留或生产加速。<!-- source-family:SF-2025-ARXIV-2510-26446 -->

域适配与剪枝也可以共同形成一份最终稀疏产物，而不永久保留低秩补偿旁路：先按已适配权重、输入与下游通道的局部代理选择待删位置，再固定低秩输入因子，对输出因子做逐行正则修正，最后合并权重并施mask。[EfficientXpert的受限分支](https://arxiv.org/html/2511.19935v1#Sx3)把域更新、删选与补偿次序耦合起来；修正一个B行会同时改变该行未删坐标，ridge只约束更新大小，不保证所有留存输出保持，低rank/高稀疏还可能无法补足目标。域数据/LoRA起点、实际合成权重、score/mask、固定因子与行约束、合并后稀疏格式须共同保存，不将两层线性proxy或打印未闭的EMA/percentile补成完整Transformer最优配方。局部质量可改善也可被PBS拉低，更多rank并非单调恢复；域制备/LoRA、校准/每轮mask、行求解/merge、packing与真实backend回归都付费，没有服务测量就不能由并行求解或高稀疏率推净加速。补偿、原域质量或kernel支持不合时，保ForeSight-only/较保守mask、已有低秩旁路与原dense，不由局部重构或相对aggregate批准全功能超过未剪模型。<!-- source-family:SF-2025-ARXIV-2511-19935 -->

固定所有小块都采用同一种2:4格式，最容易让编译与执行共享规则；若不同块对剪枝的敏感性差异很大，可以固定权重，只学习哪些tile保持稠密、哪些使用2:4，再把选择硬化成可执行产物。但混合存储会增加一种跨阶段耦合：当压缩索引和数据排列依赖tile形状时，Prefill与Decode不能各自挑任意分块后仍假定消费同一份压缩buffer。[一条受限混合方案](https://arxiv.org/html/2509.23410v1#A1)先为Decode选定共享的块形状，再固定这些维度调Prefill的其它执行参数，最终保存一份压缩权重与两份匹配配置；这是该布局下的选择次序，不是Decode永远优先的定律。学得的密度、mask质量、压缩格式与两个阶段的实际kernel仍须分别验收，连续训练目标也不保证任意稀疏率精确可达。更多稠密tile可以缓解质量损失，却减少存储和计算节省，mask训练、搜索、metadata、packing、调优与完整生成都付费；形状变化、后端不支持或质量—成本退步时，保留成熟的全2:4或稠密路径，必要时另存两份产物并把额外驻留与转换费用一并比较，不以文件更小批准端到端服务加速。

<!-- source-family:SF-2025-ARXIV-2509-23410 -->

混合稀疏也可沿MLP共享intermediate坐标切成连续dense区与2:4区，让up/gate分别计算输出片段，down对输入片段的结果累加，从而复用现成dense/sparse GEMM而不扩大activation。一个[受限Spense分支](https://arxiv.org/html/2606.10445v1#S3)先选择要保护的索引，再共同置换up/gate行与down列；剪枝前把dense索引放在SparseGPT尚可补偿的后部，和仅在部署时重排是不同决定，相同索引放前仍可严重损质量。未剪枝的置换恒等不替有损分组/重构签字，独立敏感度评分也非组合最优，需保存实际dense数量、2:4组、置换及校准/重构顺序。双GEMM/accumulate、索引与packing、校准剪枝和任务回归均计费；小M可比dense慢，B200/FP8大batch的decode收益不授低并发或全SLO。库/shape、校准支持或质量—费用失配时，保原dense、已验纯2:4或较高dense比例，不由更自由格式或单核稀疏峰值批准无损与通用加速。<!-- source-family:SF-2026-ARXIV-2606-10445 -->

稀疏和量化可以组合，但下一步先删值还是先降精度，要在相同资源合同下比较。2:4除保留值还存位置index，不能把sparseINT8当denseINT4的等存储对照；同nominal tensor-core tier也不等实际kernel速度，dynamic operand更要支付在线剪枝/packing。[作者有限GPU与两8B模型中](https://arxiv.org/html/2610.28947v1)，存在更低dense精度时量化更合算；到硬件最低可用精度后，重训过的稀疏模型仍可获得额外收益。因此floor是设备与backend条件，不是“稀疏无效”的结论。mask、scale与kernel必须共同绑定，特别paired4:8不能消费普通2:4重训产物；PPL恢复也不证明reasoning恢复。重训、校准、metadata、preprocess和完整服务回归均计费，质量未恢复或kernel不支持时保dense低精度/高精度路径，不用单GEMM峰值或PPL签发同质量端到端SLO。<!-- source-family:SF-2026-ARXIV-2610-28947 -->

稀疏也可以表示精度分配，而不是把低重要坐标置零：将每个bank的一定数量坐标保高精度，其余仍以低精度参与乘法。[SQ的受限格式](https://arxiv.org/html/2512.05409v1#S3)使权重与激活承担不同布局义务：权重可保留原shape的低位占位和紧凑高位数组，激活则按mask选择两种精度，不能用同一个平均bits公式忽略占位、scale和索引。静态校准mask/重排与在线TopK又是不同producer，消费者须匹配gather、两路计算和累加。此分支换取更细的误差分配，却不证明所有低位无损；模拟权重量化质量、静态激活GPU预填和动态mask专用硬件综合不是同一个工作点，不能拼成端到端Pareto或实芯节能。校准、bank/比例搜索、mask/packing、双路执行与完整生成回归均付费，格式、质量或实际kernel不合时，保dense低位、更高精度或成熟零稀疏路径，不由名义稀疏率批准现有GPU普遍加速。
<!-- source-family:SF-2025-ARXIV-2512-05409 -->

固定权重pattern之外，稀疏选择也可以发生在每个token的激活坐标中。一条[受限旋转分支](https://arxiv.org/html/2507.01299v1)先校准各层正交基底，再对旋转后的激活按绝对值保留有限TopK，让选列GEMV只读取相应权重；层间基底不同时还要执行residual adapter，不能把旋转全部视为免费。未剪枝时的坐标变换只有在相邻投影、Norm参数与残差交接都相容时才可能保持原计算，插入TopK后又成为有损近似；保留数固定也不证明保留了最重要语义或取得固定服务时延。有限batch1对照仍有PPL和推理任务质量下降，零稀疏时也可更慢，应联合绑定校准人口、基底/权重版本、各位置保留预算及实际读取kernel，另验完整模型质量与端到端费用。校准、基底与比例搜索、adapter、TopK/索引和全部生成都计费；坐标或数值约定未闭、域迁移或质量—成本退步时，保留原dense、已核稀疏pattern或更保守预算，不由一个局部旋转或理论误差式批准无损部署。
<!-- source-family:SF-2025-ARXIV-2507-01299 -->

沿旋转后的动态support继续优化SiLU门控FFN时，还可先在平移后的坐标选择，再用另一条dense项纠正未裁剪的代数。[RoShift的受限分支](https://arxiv.org/html/2611.20549v1#S3)将gate减去离线median，把补偿延后到FFN末端；Up输出只算被保留通道，Down消费同一support，校正项本身不稀疏。逐层rotation又引入basis交接，两份矩阵可以共同预烘，但RMS仍依当前token，只能按calibration代表值近似融合，超容差回到实际值的分开计算。故shift恒等不能替稀疏/近似误差签字，选择、离线矩阵与实际RMS/fallback须一同绑定。多代表矩阵以额外VRAM换少fallback，双stream也仍等输出汇合；有限FP16/batch1对照用teacherforced同token并排prefill，不能把decode倍率叫全服务收益。校准/rotation搜索、全部dense补偿/索引和逐任务质量回归均费；驻留、误差或净费用不合时，保原dense FFN、较保守稀疏与显式校正，不由高MAC稀疏率批准无损或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-20549 -->

不改变基底时，activation删选也可同时看当前值与它将乘到的weight列，而不只保绝对值大的输入。每个token在固定N:M组内按activation幅度乘后继weight列范数排序，保留若干坐标；范数或经离线裁掉极端值、标准化后只用来产生评分系数，不代表运行时把实际weight一并标准化。对被校准为敏感的层，可少剪或跳过，并与SmoothQuant/W8A8分别绑定；这是删选、数值变换和量化的组合接口，不是三者自动交换的恒等。

[Amber的有限质量对照](https://arxiv.org/html/2508.02128v1)中，近正交近似帮助解释局部分数，却不是任意相关weight下的最优输出保持；零范数/近零方差也要显式保护，不能从印式补齐可执行保证。较宽N:M局部平均损失小仍不等逐任务无损，更紧格式与部分任务有退步；所报linear计算覆盖不是已经测到的完整kernel或服务加速。离线评分/敏感度搜索、在线TopK/mask与稀疏packing、未剪层和完整质量回归均付费；量化尺度、组布局或净质量成本不合时，保更高N、更少被剪层与原dense/W8A8，不由语义保持命名或硬件理论稀疏能力批准普遍无损提速。

动态 activation 的稀疏性也可以来自函数定义，而不由重要性代理裁掉小值：对具有局部 support 的 B-spline，同一输入只激活相邻的少数 basis。均匀 knot 下，可先将输入对齐到共同 cardinal basis，用对称 ROM 读出这些非零值，再把区间 index 与 values 一起流入阵列；PE 按 index 选择对应系数，计算固定短向量的累积，而不逐个执行所有零项。这里的 N:M 是随输入移动的 basis 支持，不是预先剪出的 weight pattern；边界激活更少、量化后的地址与系数必须仍相容。<!-- source-family:SF-2025-ARXIV-2512-00055 -->

[KAN-SAs 的受限综合/工作负载对照](https://arxiv.org/html/2512.00055v1#S4)把这条表示接口与 systolic layout 相接，但 vector PE 的 mux、乘法和归约使单 PE 更大、更耗且路径更长，同面积少 cycle 不是全系统已省同等能量。原硬件只测小阶 basis 和整数配置，tiling 不整除仍降低利用率；外部 FP 训练架构的面积换算不等同精度实测对照。ROM/区间查找、index 与系数搬运、tiling/驻留及完整数值/任务回归都计费，缺失的 memory hierarchy 不当免费。Grid、输入范围、地址或完整预算不合时，保普通 basis 计算、dense/scalar 阵列或较高精度，不由局部 support 或少零乘法批准任意 KAN/模型无损和服务加速。

有限离散输入域还允许另一种函数执行分解：不在线展开B-spline的少量basis再乘系数，而将每条活跃边已学的base+spline一元函数离线枚举成逻辑查找表，运行时按输入码取值，再由节点的addertree累加。[KANELE的受限工具链](https://arxiv.org/html/2512.12850v1#S4)把函数参数化、剪枝与RTL consumer相接，不是训练任意多输入truth table，也不代表每张逻辑表只占一个FPGA物理LUT。表规模对输入位宽指数增长、对活跃边数增长，更多fanin仍需更长归约/寄存器与跨层pipeline；grid/order改变训练函数，却不改变同一离散域的枚举状态数。发布身份须绑定边函数/完整base项、剪枝mask、输入domain/scale、表内精度与节点累加/末端饱和：逐边先舍入通常不等节点求和后舍入，原QAT与导出文字未闭这份顺序时，确定性表文件也不能自签bitexact；所印剪枝阈值方向与上升描述冲突亦不可自行修好。有限小网络有量化/剪枝质量损失，core OOC综合/P&R的高Fmax和低cycle不等实板全IO或完整请求能耗，跨实现倍率更须保同质量/资源合同。全部训练/QAT/剪枝搜索、枚举/RTL/EDA、表驻留/adderpipeline与独立数值和任务回归均费；输入域、精度或fanin费用不合时，保较窄已验表、在线basis/较高精度及成熟算术路径，不由少乘法或可自动生成批准任意KAN无损导出、普遍资源最优与LLM服务加速。<!-- source-family:SF-2025-ARXIV-2512-12850 -->

激活稀疏的余量还可相对实际低位重构定义，而不是只保存 mask 外的值：先选合法 paired 稀疏块并量化，令稀疏支重构为 `Xs=DQ(Q(M⊙X))`，再以 `R=X−Xs` 构造另一条低位 dense 支。这样余量也包含保留坐标的量化误差；若两路确实消费同一有效权重算子 `Wbar`，对 `X[T,K]` 与 `Wbar[K,D]`，理想加和才有 `X·Wbar=Xs·Wbar+R·Wbar`。余量再量化、权重量化及浮点累加仍会产生误差，不因这条恒等成为原模型无损路径。

[SharQ 的受限实现与对照](https://arxiv.org/html/2606.26587v1)允许复用 packed weight，但稀疏/稠密支不同 scale 分组与视图须重新证明同一有效 `Wbar`；同一 bit payload 不等同一数值算子，任意 Top-k mask 也不能冒充硬件合法 pair。准备/重排融合不消除两次 GEMM，稀疏支半算术不等全工作减半，prefill 和部分质量反侧仍须保留。Mask、量化网格、两路 scale/metadata、残差锚及累加顺序应随产物绑定；全部准备、双路计算/驻留、选参和完整生成回归付费，所测设备、batch/长度及联变优化不能授其他格式原生支持或服务 SLO。质量、scale 身份或净费用不合时，保 dense 低位、较高精度或已验稀疏路径，不由局部恢复或共享 payload 签发无损与通用加速。<!-- source-family:SF-2026-ARXIV-2606-26587 -->

参数以稀疏格式保存，也不要求乘法阵列跳过零值：一种架构分支在SRAM中保留CSC压缩，在进入dense systolic PEs前才解压，可以减少存储与搬运，同时保留规则计算和输出顺序。它放弃零乘法跳过，用少掉的index matching、scatter与互联面积配置更多dense PEs；因此要比较相同面积下的吞吐和能耗，不能只比较MAC数量。[Sparse-on-Dense的受限对照](https://arxiv.org/html/2604.26587v1)是28nm综合与cycle/energy估计，不是TensorRT原生行为、实芯或GPU服务测量；density≥.7时原dense基线能耗更好，极稀疏时ESE的吞吐/面积又占优，BERT剪枝本身还有质量损失。压缩索引、解压带宽、buffer、面积和质量恢复都须计费；不能把存储节省写成少执行同样比例的计算。密度、形状或存储瓶颈不合时，保留dense存储/计算，或已验证的真正sparse kernel，由同质量与完整费用选择。<!-- source-family:SF-2026-ARXIV-2604-26587 -->

稀疏存储也可以在进入MMA前只展开非零值，形成规则的小dense tile，而不是先恢复全部零坐标再计算。[一条受限N:M GPU分支](https://arxiv.org/html/2607.12505v1#S4)将value与窗口内位置一起packing，把不规则性移到加载/解码阶段；规则Tensor Core计算仍要支付decode与Split-K归约，小shape不保证受益。此时逐层稀疏配置不应只按理论乘加数排序：先测目标shape/ratio的operator LUT，再以完整模型测量校准组合延迟，用预测budget约束继承质量的候选；先提高部分层的密度、再修回可行域、最后局部细化，可以探索被延迟边界分开的候选区域，却不是全局最优或每次满足真实SLO。该论文在INT8 DeiT及固定GPU栈的search×kernel交叉比较只支持所测耦合取舍，启发式Split-K仍会偏离oracle，LUT变更也须重标。Packing、全模型校准、搜索、metadata/归约与完整质量回归全部计费；形状、代理或净费用失配时，保成熟2:4、固定已验mask或原dense路径，不由更高稀疏率、预测可行或单kernel峰值签发通用服务提速。<!-- source-family:SF-2026-ARXIV-2607-12505 -->

稀疏输入的物理读取顺序还会改变卷积的执行分块。若 ternary activation 分成位置 bitmap 与只含非零符号的 value FIFO，位置可以随机查询，values 却须按消费计数前进；不能把它当普通 dense 3×3 窗口同时读取。一个分支改为逐行的 1×3 输入窗口，同时形成不同 kernel rows 的 partial sums，保存后再随下一行合并，并把 bitmap/index 与 value-stream 顺序共同推进。按非零数重排工作组可以缓解 PE 长尾，但不能破坏该对应或假定任意分布都均衡。<!-- source-family:SF-2025-ARXIV-2512-00138 -->

[受限 spatial-DVS/ternary CNN 设计](https://arxiv.org/html/2512.00138v1#S3)展示了这个 consumer 接口；它不把同帧空间差分变成时间事件，也不删除 partial sum、BN 与阈值的多 bit 算术。零跳过后 memory fetch 仍是主要成本，更多 XOR/PE 不保证同比变快。28nm layout/TT-corner SPICE 模拟与比较者实硅不是同权限，FoM 同时含时间和能量亦不认证独立质量提升；sensor/analog 前端、MAP/VAL/排序与 partial 存取、全部模型/阈值制备和真实硬件回归均计费。流位置、任务质量或总预算不合时，保规则 dense/已验稀疏布局与原 sensor 路径，不由较少 MAC 或局部模拟功耗批准完整系统能效和生产 SLO。

选择可执行稀疏 pattern 之前，局部剪枝目标本身也需要明确：保持 layer output 的重构损失与基于校准样本梯度的 empirical-Fisher 损失，不一定给出相同的重要性排序。一种离线分支先分别按全零权重下的损失归一化，再加权混合两者；在行或 block 近似中，重构项提供共享的输入二阶矩基底，样本梯度项提供低秩修正，因而可用 Woodbury 更新复用共享逆矩阵。这里精确的是所选近似矩阵的求逆关系，不是全模型 Hessian 或全局最优剪枝；empirical Fisher 的近似还依赖参考点梯度等条件，混合权重改变或共享基底不可逆时，不能照搬同一求逆路径。<!-- source-family:SF-2026-ARXIV-2604-13287 -->

这个分支把 calibration loss、归一化基准、混合权重和 block 划分纳入稀疏 artifact 的身份，用额外梯度采集、矩阵状态与超参数选择换取更丰富的敏感度信号。作者在 LLM attention 与其他受测层上的目标选择并不相同，部分 2:4 结果也退步，因此不能把混合目标写成普遍优于单目标，更不能由离线质量推出 runtime 加速。校准证据不足、低秩近似不稳或质量 Gate 失败时，应回退单一重构目标、更保守的剪枝或稠密权重；冻结 artifact 后的布局与 kernel admission 仍独立验收。

#### 删掉一个权重后，哪些列还能补回输出

退回到只重构层输出的情形。看一个线性层的输出行：`y = w₁x₁ + w₂x₂`。直接删第一项，输出就少了 `w₁x₁`。若两个输入的尺度相当、只删一项且不改其余权重，按权重绝对值从小到大删，是个便宜的起点。但设权重为 `(0.4, 0.6)`，输入为 `(2, 1)`，删较小的权重反而损失 0.8，删较大的只损失 0.6。

如果允许改第二个权重，删第一项的代价又变了。假设在一批校准样本上 `x₁ ≈ 2x₂`，把第二个权重改为 `w₂ + 2w₁`，原输出减去新输出就只剩 `w₁(x₁ − 2x₂)`。上例中第二个权重变成 1.4，恰好补齐；但部署时若遇到 `(0, 1)`，直接删第一项本来没有误差，补偿后残差却是 −0.8。这个例子说明要从校准样本中估计哪些输入能互相替代，也说明为什么要在目标分布上复验；算法并不假设两列总成比例。

把同一批输入按列排成 `X`，每列一个样本，`X` 的第 `j` 行对应权重矩阵 `W` 的第 `j` 列。要在允许的稀疏格式内找到新权重 `W′`，使所有样本、所有输出的误差平方和 `‖WX − W′X‖²_F` 尽量小。这个和可以逐输出行拆开。把一行相对原权重的改变量写成列向量 `Δ`，该行误差平方和就是 `‖XᵀΔ‖² = ΔᵀXXᵀΔ`。对角项累加各输入的平方，交叉项累加两个输入在同一样本上的乘积，决定两处改动能否互相抵消。这里的二阶矩阵是该重构目标的 Hessian `2XXᵀ`，不是全模型任务损失的 Hessian；输入近乎线性相关时，可给目标加上 `λ‖Δ‖² / 2`，用带正阻尼的 `H = 2XXᵀ + λI` 稳定求解，代价是也会惩罚大幅补偿。

**为什么不能算一次逆矩阵，按行取用？** 固定掩码后，每行只有保留的列集合 `S` 能调整，求解要用 `H[S,S]`。完整求逆时其他列也能参与补偿，所以 `(H[S,S])⁻¹` 不一定等于 `(H⁻¹)[S,S]`。例如 `H = [[2,1],[1,2]]`，只留第二列，前者为 1/2，后者却是 2/3。若各行掩码相同，可以共用一次分解，但这会强制整列同去同留。若允许每行各选各的，设有 `r` 个输出、`d` 个输入，每行保留固定比例的列，逐行独立做稠密分解就要花 `O(r d³)`。

[SparseGPT v1 的折中](https://arxiv.org/pdf/2301.00774v1#page=4)是共享**冻结顺序**，不共享最终掩码。所有行一起处理第 1 列：甲行可以把它置零，借第 2 列及以后的权重补偿；乙行可以保留当前值，不产生新误差。两行都不再改第 1 列，下一步可调集合就同为 `{2,…,d}`。若每行各挑下一列，集合就可能分叉，失去复用机会。反过来看两列例子：若先保留并冻结第二列，再删第一列，即使已知两者成比例，也无法把 0.6 改成 1.4。尚未冻结的权重即使承担过补偿，后面仍可能被剪掉。

具体怎样分摊？记当前可调集合为 `U`，`G = (H[U,U])⁻¹`。在此前冻结条件下，若当前权重已使局部目标最小，可调坐标上的一阶导数就为零。现在删掉第 `j` 列的当前权重 `uⱼ`，这一步的改变量 `δ` 必须满足 `δⱼ = −uⱼ`。要使新增代价 `δᵀH[U,U]δ / 2` 最小，其余自由坐标上的导数都应为零，所以 `H[U,U]δ` 只能在第 `j` 项非零。乘回 `G`，再用删除条件定出倍数，便得到 `δ = −uⱼ G[:,j] / G[j,j]`，代价为 `uⱼ² / (2 G[j,j])`。这一步在剩余自由度内最优，不保证最终掩码或整行重构最优。

于是删同一列的各行只需给同一个补偿方向乘不同的系数。还剩 `k` 列时，每行最多改 `k` 个数；冻结一列后，用一次消元修正余下的逆矩阵，最多改 `k²` 个数，所有行共做一次。让 `k` 从 `d` 降到 1，建好 `H` 后的开销就是共享分解与消元 `O(d³)`，加上各行更新 `O(r d²)`。

既然每次只冻结一列，为什么不在每列都删掉一半？若某一列特别敏感，这就强迫它和容易补偿的列付出相同份额。[论文在非结构化剪枝时每次为 128 列选掩码](https://arxiv.org/pdf/2301.00774v1#page=6)，在这个跨输出行的块内分配预算，允许各列剪掉的比例不同。打分用进入该块时的权重和各列轮到冻结时对应的逆矩阵对角项，能计入前面各块的补偿，却还不知道块内接下来的更新会把权重推到哪里。处理完这块，再按新权重选下一块。

若内核要求 2:4，竞争范围就缩成每行连续四个位置，必须在组内选两个置零，不能把这组的名额让给另一组。同样减半，分组会改变可保留的权重，也可能改变质量。

在 OPT-175B 上，作者的[表 1](https://arxiv.org/pdf/2301.00774v1#page=8)和[表 2](https://arxiv.org/pdf/2301.00774v1#page=9)中，稠密、非结构化 50%、2:4 的 raw WikiText2 困惑度分别为 8.34、8.21、8.73，五项零样本任务平均准确率却分别为 70.29%、69.27%、68.18%。层重构误差不能替代任务评估，连困惑度略降也不保证任务均值上升。校准、分解和补偿是离线成本；若部署时仍把零填回稠密矩阵交给普通 GEMM，乘加就没省。还要在目标形状上核对实际使用的稀疏格式、元数据读取和内核耗时，再测端到端收益。<!-- source-family:SF-2023-ARXIV-2301-00774 -->

怎样确认零真的省了计算？以 [TensorRT 的结构化稀疏路径](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/data-formats-tensors.html#sparsity)为例，先检查目标 GPU 和算子是否支持。在文档所述的 Ampere 及以后架构上，对常量输入的 MatrixMultiply，沿归约轴 `K` 每四个值**至少**两个为零才符合模式；这是后端接受条件，与上面算法每组选两个位置剪掉不是同一件事。按文档启用相应构建选项与 FP16 或 INT8 路径后，详细日志仍分开列出符合条件的层和实际采用稀疏实现的层。若前者有、后者没有，可能是该形状下稠密实现更快。先用同一份剪后权重比较两种实现，再拿原稠密模型对照任务质量与完整请求，才能分清格式收益和剪枝损失。这个检查针对 TensorRT 构建路径，不代表每个 TensorRT-LLM 后端都会选它。

若重构预算有限，可以只问“直接删一项会丢多少”，不再求“其余项能补回多少”。前者在校准集上的残差 L2 范数恰是权重绝对值乘对应输入特征跨 token 的 L2 范数。[Wanda v1](https://arxiv.org/html/2306.11695v1#S3) 在同一输出行内按这个分数排序，按配额将低分权重置零，不重构保留值；后层使用已剪前层产生的激活，N:M 则在该行的连续小组内竞争。LLaMA-7B 的 50% 非结构化对照中，同输出行纯幅度仍较差，但 2:4 的 Wanda 在 WikiText 验证集困惑度上未胜过 SparseGPT，因此校准统计、竞争池和是否重构要分别判断。分别验收校准前向与制备成本、冻结 mask 后的任务质量，以及目标格式和 kernel 的真实执行收益；不合时保留更低稀疏率、重构方案或 dense 路径，不能由剪枝耗时推导部署加速。<!-- source-family:SF-2023-ARXIV-2306-11695 -->

选好importance公式以后，还要声明哪些权重互相竞争，而不让相同稀疏率隐藏不同的比较pool。一个[受限DiT剪枝分支](https://arxiv.org/html/2607.00927v1#S3)以权重平方乘输入channel的activation范数评分，再按output-channel平均分的归一方差区分layer内与channel内排名：较均匀的MLP/attention可共享layer预算，异质adaLN则保channel分责。平方和该异质度都是有限校准上的启发式，不因energy类比恢复精确Hessian或全局最优；输入token数带来的共同norm尺度也不能单独解释同层排序。校准还须覆盖diffusion time，只有内容多样而遗漏早晚时段仍可能选错；高稀疏率的画质/语义退步与弱粒度基线均须保留。Mask非零数、存储压缩与目标kernel真实跳零是不同资格，原TFLOPs及外部约1.6倍稀疏runtime引用不能当本法端到端实测。统计/排名、mask与index、全部校准/采样和独立质量—kernel回归都付费；粒度、time支持或净执行收益失配时，保较保守预算、原importance/比较pool或dense路径，不以少参数批准无损与服务SLO。<!-- source-family:SF-2026-ARXIV-2607-00927 -->

对gated MoE，压缩粒度还可落在expert内部的一条中间channel：gate/up对应行与down对应列共同产生一个输出向量，各channel相加成为expert，因此固定加和处的下游梯度可以共享。[受限原子剪枝分支](https://arxiv.org/html/2509.22299v1)据此为同expert只累计一份输出梯度二阶统计，再用各channel不同的输出向量形成删除分数，降低逐原子保存参数空间大矩阵的准备负担。这里共享的是统计consumer，不是精确loss Hessian：各原子输出对不同原子参数的混合二阶导为零，不代表后续非线性loss没有交互；随输入变化的Jacobian、有限校准和多项同时删除也不自动保留理想二阶增量。按已路由token条件平均的分数还不能忽略各expert触发频率，就自称跨层全局loss口径一致。应把校准人口、路由/模型版本、三条权重的共同删维和物理布局绑定，另验held-out任务及真实kernel；原有限平均质量保持仍伴任务反退，参数或FLOPs下降不是墙钟收益。梯度采集、各expert矩阵、逐原子前向评分、排序导出及不等宽dispatch/packing与回归均计费；代理、路由支持或执行预算不合时，保留重构/幅值分数、较保守删减与原dense专家，不由局部二次分数批准无损或全局最优。

<!-- source-family:SF-2025-ARXIV-2509-22299 -->

#### 低秩预算要同时说明误差坐标和真实执行路径

低秩预算也可先通过可训练 student 的质量曲线估计，而不把权重谱尾直接叫模型内在维数：固定 teacher，将各线性层替成 rank-r 两因子，用层输出和 logits 蒸馏，再在离散 rank 网格上测质量。[受限 ViT 分支](https://arxiv.org/html/2512.00792v1#S3)的相对 teacher 阈值区间和插值 knee 都依赖任务、蒸馏目标、坐标/端点与训练预算，不是识别唯一连续真实 rank。约95%相对准确率仍可损数个百分点，单 seed 的曲线亦不提供稳定性或全模型无损；linear blocks 压参不能直接改名全部参数/峰值驻留。Teacher/所有 rank 搜索、hooks/激活、student 训练与真实因子 kernel 和独立质量回归均计费；曲线、校准或净执行收益不合时，保更高 rank、原重构/敏感度选择与 dense，不由谱、knee 或压参倍率批准固有能力维数与生产加速。<!-- source-family:SF-2025-ARXIV-2512-00792 -->

若要从一次共享训练中得到多个可裁剪的秩，可以先让层内因子学出可截断的顺序，而不是为每个秩重新拟合学生模型。[MAESTRO v1 的 Algorithm 1 与 §3.4](https://arxiv.org/pdf/2308.14929v1#page=5)在每步采样一个层和一个秩，仅将该层截成对应前缀，其他层使用各自当前保留的完整因子，再对全网反传；层级组惩罚和逐步裁剪让不重要的后缀可以一起移除。部署可重用同一组因子，为各层选不同的秩；这是压缩原权重，不是给冻结权重叠加 LoRA。单层采样不保证多层任意组合仍保质，论文的 MACs 曲线也不是墙钟收益。训练与选秩有成本，实际交付要对整组秩同时验任务质量、因子 kernel 和端到端延迟；若组合掉质或两次矩阵乘不划算，保留较高秩或稠密路径。<!-- source-family:SF-2023-ARXIV-2308-14929 -->

按奇异值或重新学得的系数大小保留 basis，是数据与准备预算较少时的简单低秩选择；若目标任务损失对不同方向的敏感度不随系数单调变化，可把删去一个 basis 视为将其系数置零，用一阶敏感度和二阶曲率近似这次删除的损失增量。对称随机扰动下的梯度差可估计所需 Hessian 对角，却引入额外 profiling、数值扰动、样本方差及候选池偏置；多个 basis 共同删除还有交互与 Taylor 余项，局部排序不是全局最优证明。有限数学任务的前后微调 pipeline 支持质量/模型大小取舍，不证明无恢复压缩或 runtime 加速；预算不足、任务迁移或估计不稳定时，保留简单幅值/重构选择和更高 rank。[BSI 受限证据](https://arxiv.org/html/2605.01627v1) <!-- source-family:SF-2026-ARXIV-2605-01627 -->

删掉哪些basis与留下的系数是否原样保留，是两个选择。固定分解方向后，可把校准gradient投到系数坐标，形成较小的二阶代理；[受限SVD-Surgeon分支](https://arxiv.org/html/2606.23568v1#S3)在给定删除集下联立调整保留系数，补偿被移除项，而不是只按奇异值截断。EmpiricalFisher、layerblock、stationary与quadratic近似不保证真实loss最优，damping/缩放和截断又需独立验；单项saliency排序也非联合全局解。PPL改善不替完整任务/执行质量，compression计时若读取预存曲率，不得漏计其构造所需的前反向。校准、矩阵存储/求解、factor布局与全部生成回归均费；曲率、方向或净预算不合时，保原截断、更高rank、输入重构/ALS或dense，不由闭式系数更新签无损和runtime加速。<!-- source-family:SF-2026-ARXIV-2606-23568 -->

各层低秩预算也可以先按同一个相对weight-SVD误差门选rank，再用校准activation重新拟合固定rank的两因子，而不是每层保相同比例。[PGSVD的受限分支](https://arxiv.org/html/2510.05544v1#S3)把谱决定的结构预算与activation加权的ALS分开；视觉和文本塔可各用不同门，不把一个全局ε当普适配置。统一误差会给出异构rank，却不因而保证真实全网loss或实际各谱的Pareto最优：一阶敏感度忽略余项，共同包络的对称/minimax目标也不是每份离散谱的原问题。原有限LLM/CLIP对照支持这条选择分支，仍有任务退步和相对dense损失，不能由zero-shot或少参数批准无损/端到端加速。谱扫描/SVD、校准covariance、全部ALS和门限搜索、因子布局及真实kernel/质量回归都计费；校准、rank支持或净质量费用不合时，保留较高rank、原input-aware因子化与dense路径，分别验收压缩产物和完整执行。

<!-- source-family:SF-2025-ARXIV-2510-05544 -->

固定rank后，低秩误差还可在activation白化坐标中按逐元素backward influence重新加权，而不只按输入二阶矩或双侧可分度量拟合。[受限单扫ALS分支](https://arxiv.org/html/2606.19993v1#S3)从activation-SVD起点依次更新因子，下降结论只针对正权、有效分母下的校准重构proxy，不是全模型PPL、全rank全局最优或函数精确保持；增加sweep继续降proxy却可恶化PPL，强影响权重也可能反退。压缩产物的部署收益还要与独立执行优化拆开：低秩value缓存可把扩展延后到加权和后，key仍全维，预分配即使在不压参数时也会明显提速；不能把主图全部收益归给误差加权。校准/反向信号、Cholesky/ALS、可选恢复/量化、cache布局与全部质量回归均付费，受测较小batch仍可慢于原模型。Influence支持、退化factor、完整质量或kernel净成本不合时，保input-aware分解、较高rank/dense权重与原cache，分别验压缩和真实执行，不由“function preserving”或少参数批准无损加速。
<!-- source-family:SF-2026-ARXIV-2606-19993 -->

共同的谱误差门并不自动给不同层同一任务代价。另一条rank分配分支先以每层谱尾给出候选rank的误差曲线，再把单独压缩该层时的模型输出KL作为一个reference point校准尺度，并用随depth变化的经验bias调节早层误差的传播压力；随后在参数预算下，每层只选择一个合法rank候选。这样把“层内哪档更好”与“跨层怎样比较”分开，却没有把非线性全网loss变成真实可加量。[受限误差模型搜索](https://arxiv.org/html/2610.32878v1)的ILP最多对给定候选及代理成本求解，depth bias仍经校准搜索，而非传播误差定理或全网质量最优证明。

拟合谱之前，统计单位也会改变局部度量。可分别累计token输入与输出梯度的二阶矩来构造Kronecker近似，而不是只从少数sequence的完整权重梯度拟合；这增加可观察方向，却舍弃cross-token项，也不使同一sequence的tokens成为独立样本。原经验Fisher的rank受sequence数限制，不意味着经过重排拟合的两个Kronecker因子必然服从同一rank上界；本文只采用受测谱退化与held-out误差的经验对照，不把该关联写成必要因果定理。固定且正则化的双侧度量下，截断SVD仍只优化该局部代理，不能直接认证真实Hessian或压缩后全网loss。

校准点和误差指标也属于压缩artifact：较好perplexity可能伴较差zero-shot准确率，depth bias的收益在受测不同模型上差异很大。作者用相同分解与候选rank比较搜索，部分基线为重实现/修改版；tokenwise统计还需要backward与矩阵状态，逐层KL和bias搜索也付费，已缓存分数只可在同模型/校准/度量条件下复用。有限H200模型对照不证明推理加速，线性层参数保留率还不含head或实际驻留/metadata费用。层误差交互、分布、rank支持或净质量成本不合时，保留统一/同误差门、较保守rank与原activation-aware分解，重新验收完整产物，而不是让更精确的代理分数代替任务与runtime回归。<!-- source-family:SF-2026-ARXIV-2610-32878 -->

保留哪些方向之前，还可以先改变低秩误差的坐标：由原模型预测分布的局部 KL 曲率给输出侧加权、由输入二阶矩给输入侧加权，damping 后在双侧白化空间作 SVD，再把因子映回原接口。[受限压缩分支](https://arxiv.org/html/2605.15626v1)只对 moment-decoupled 局部 surrogate 与固定 rank 给出截断解，不认证全网络最优；top-K 重归一还会忽略词表尾部。全局预算可以比较各层当前谱尾的一阶损失代理，删除后才开放下一尾项，混合量化则另按候选 factor row 的预计舍入损失选择，二者都是局部贪心而非全局质量证明。固定校准分布、cotangent、谱顺序、dense/factor 存储交点与实际 byte 预算，反向统计、分解、量化元数据和回归均计费；保留比例相同也须核压缩了哪些组件。低秩权重带来的有限 decode 改善不能挪用额外 latent KV cache 的倍率，重投影仍有成本；尾部、任务质量或运行预算失配时，保留 input-aware 因子化、更高 rank/精度与原 cache，分别验收 artifact 和完整执行。<!-- source-family:SF-2026-ARXIV-2605-15626 -->

低秩因子化也要区分重构参照和实际输入。上游已压缩后，当前层收到的 X'不同于原模型的 X；保持 W'X接近WX、保持W'X'接近WX'，以及用W'X'追原WX，是三个不同的局部目标，不能只以“SVD误差”合并。可在有限校准集上按顺序拟合，再以完整 block输出共同修复 factors与局部Norm参数；这是付费的局部适配，不是任意输入上的函数等价。<!-- source-family:SF-2026-ARXIV-2604-02119 -->

[AA-SVD的受限消融](https://arxiv.org/html/2604.02119v1)中 block refinement改善多种初始化，但 original-input目标再refine也可优于anchored-shift目标；原稿最终配方口径不完全一致，故不把headline收益独归anchor。Covariance采集、求解/SVD与refinement都计费，压缩ratio还须绑定rank和byte/remapping规则。Standard thin factors保持原输出shape，不会仅因中间rank变小就自动把KV cache变成rank维；cache表示和Attention/RoPE执行另行验收。校准迁移、奇异统计、held-out质量或真实kernel预算失配时，保留原权重、input-aware单目标或更保守因子化，不以参数/FLOPs下降批准cache节省与服务加速。

要把低秩产物交给多卡推理，rank 维、head 分片与 collective 位置必须共同规划。输入 projection 可先计算较小的 down factor，在 rank 空间 AllGather，再由各 head shard 消费 up factor，避免重复计算完整 attention；输出 projection 则可先归约局部 down 结果，再应用复制的 up factor。若选择驻留低秩 KV，还要另付重构费用，不能把参数中间维度变小解释为原 attention 已能直接读取这种 cache。<!-- source-family:SF-2026-ARXIV-2604-17709 -->

[DeInfer v1 的必要机制与反侧](https://arxiv.org/html/2604.17709v1)用预分配 buffer、remapping list 和准备阶段的 contiguous-copy 计划，把重构组织为可 replay 的较大 GEMM 与 in-place RoPE；这仍增加规划、空间、搬运和同步，不等于动态请求零开销。已有压缩产物的质量资格与执行重排的数值验收分开，论文的 dense non-MoE 对照也不授真实 MoE 部署。尤其其 MHA 无 NVLink 配置启用低秩 KV 后 ITL 可明显反退，有 NVLink 也非恒益，因此低秩权重、压缩 KV 与 Graph 是可分别选择的分支；应按模型 head/rank、拓扑和负载结算 TTFT/ITL 与完整费用，收益不足时保留普通 KV、原 TP 或非 Graph 路径。<!-- source-family:SF-2026-ARXIV-2604-17709 -->

校准目标还可以不依赖单个正确 token 标签：对全 vocabulary 的预测 entropy H 求 hidden-neuron 梯度，按校准样本平均 |∂H/∂h_i·h_i| 排序，再提出低分 MLP neuron 的结构删除。[HFPrune 的有限对照](https://arxiv.org/html/2603.08083v1)提供这种 entropy-Taylor importance，但“用到了全部 token 概率”仍不等于保存了整个分布；例如 (.8,.2) 与 (.2,.8) entropy 相同，输出 identity 已不同。单变量的一阶局部敏感度不能签共同删除、高阶变化或校准外输入的 global fidelity，须另用配对 output-distribution 与任务回归验收。按相同 neuron identity 同步删除 up/gate/down 的对应维度并重编译 shape；原文矩阵坐标与删行列说明相反，不据此补已核可执行轴。Label-free 只属于 importance calibration，后续 instruction/LoRA 恢复仍有数据、teacher lineage 与训练预算；任务反退、MLP/attention 对照的测量人口不同及有限 JS/Jaccard 改善，不授所有能力无损或唯一因果。完整 entropy/gradient 校准、搜索与结构改写、恢复训练、compiler/backend 和独立质量评价均计费，局部 pruning-stage 用时及单卡 prefill/decode不代完整生命周期或服务 SLO。分布或任务漂移、坐标/布局不兼容时回 dense、较低剪枝或原 CE/teacher reconstruction 路径，由质量与实际 runtime 两道验收决定发布，不由 entropy 名称或平均吞吐批准保真。<!-- source-family:SF-2026-ARXIV-2603-08083 -->

任务条件的剪枝还可用目标与distractor输入上的activation差异提出候选，但相对selectivity低不等于目标绝对贡献低，共同服务两个任务的neuron也可能被删。比较定向、随机及反向删除时，除答案分数还应记录EOS、重复与截断：模型先答对再进入循环，任务accuracy可以通过而完整生成合同仍失败。[受限Qwen数学/代码剪枝对照](https://arxiv.org/html/2604.27115v1#S4.SS7)观察到这种分离，不把某个剪枝比例升级为通用临界点，也不由反向删除失败认定知识只存于被删坐标。128对齐的物理shape、校准人口、LoRA恢复预算和真实backend共同计费；batch1的token吞吐上升不等于每个正确完成任务更便宜。终止或非目标能力回归时，保留更保守剪枝、原decoder停止合同与稠密checkpoint，不能用stop补丁掩盖语义丢失。<!-- source-family:SF-2026-ARXIV-2604-27115 -->

原分类 head 不可取得时，校准也可先定义一项 batch-geometry proxy，而不是补造类别概率：用一批图像的最终 CLS cosine 矩阵（含 self 项）做逐行 temperature-softmax，再平均行 entropy；token 对同一 neuron 的有符号一阶贡献先求和后取绝对值，不能改成各 token 绝对值之和。[AMP 的有限视觉分支](https://arxiv.org/html/2603.08100v1)据此排序候选，并从末 block 向前逐层搜索 MLP width，以当前已剪模型的 entropy 为局部基准。Batch构成、温度、贡献聚合、block次序和 ΔE 必须绑定；局部 entropy 增量不是全模型误差预算，更不保存 class identity 或真实 grounding。有限 binary search 只有在待测 predicate 单调时才能缩小有效边界，少数层的示例不授任意 backbone 最优；负 entropy 差亦可能通过，不能把通过解释为知识无损。保持输出维度便于另用原 teacher 的最终 CLS/patch MSE 恢复，但相同维度与平均质量恢复不授所有任务等价，搜索 criterion 与恢复收益也应分测。全部importance backward、多次候选评价、teacher/student恢复、物理删维与backend重编译均计费；原zero-shot任务反退和未绑定完整runtime身份的throughput不代服务SLO。Batch/单调性或质量失配时保留固定width、较保守剪枝、原CE/重构目标和dense视觉encoder，分别验表示/readout、下游任务与实际执行，不让几何entropy批准事实或发布。<!-- source-family:SF-2026-ARXIV-2603-08100 -->

校准输入的生成时钟也会改变离线 importance：AR 中长期稳定的 prefix sink 经验，不能直接迁移到各去噪步输入不同的 diffusion model。一条[noise/time-conditioned 剪枝分支](https://arxiv.org/html/2602.17664v1)在多组加噪校准时刻汇总各层/各 head 的 attention mass，得到跨步平均 soft-sink score，再以其补数重权 activation rows，用于原 importance norm 或重构二阶矩；冻结后仍交付权重剪枝 artifact，不是在请求期间删除 token。平均 soft-sinkness 不是按 temporal variance 选择位置，attention mass 也不是 semantic importance 真值；它改变的是校准统计，不能由此宣称所有 sink 无用。相同 WikiText-2 的128条、长度2048校准及既有 Wanda/SparseGPT 协议提供有限对照，但 LLaDA1.5 的75% SparseGPT平均质量仍反退，低稀疏度也有退步。多时刻前向与 attention map 采集增加离线成本，硬件、precision、完整 runtime 和 timestep 采样细数未披露；稀疏率不替目标 kernel 或服务 SLO 验收。noise schedule、输入域或统计支持改变时重新校准，质量失败则回退原校准/更保守剪枝或稠密权重，不能把生成范式差异写成普遍压缩保证。<!-- source-family:SF-2026-ARXIV-2602-17664 -->

对长自回归推理，校准人口也可从静态prompt扩到原dense模型自己生成的中间tokens，再用同一离线重构目标选择稀疏权重，而不追加SFT或蒸馏。[受限CoT重构对照](https://arxiv.org/html/2509.12464v1#S4)支持这种采样选择，但这里的on-policy只相对收集轨迹的dense模型；固定dense prefix上的重构误差变小，不证明剪枝模型自由生成会走相同状态，更不证明CoT忠实或所有压缩格式都受益。应在相同校准token预算下分开prompt/生成状态的作用，再联合验收压缩后完整生成的质量、长度、终止和实际稀疏执行费用；局部结果可仍比dense更慢且质量较低。轨迹生成、activation收集、重构与独立回归都付费，2:4、非结构稀疏和再叠低精度亦各需验收；人口或净费用失配时，保留原语料、较保守稀疏率或dense路径，不由少了训练阶段批准无损或服务加速。
<!-- source-family:SF-2025-ARXIV-2509-12464 -->

自产reasoning校准还可联合选择题目和轨迹，而不把所有长CoT都作为同一人口：先用有限多次采样估计成功率，保仍有困难的题，再从正确、合格式且非重复的回答中取较中等长度，交给原SparseGPT/Wanda重构或importance消费者。[SSGR的受限分支](https://arxiv.org/html/2511.18864v1#S3)改变的是离线校准来源/难度/长度，并非追加SFT，也不认证终答正确的过程忠实。成功率随policy与采样预算改变，过难题可无正确成员，空集合、median索引或超长fallback未闭时不能补成通用recipe；校准token预算须与传统短语料分账。更难、更长和更大teacher并不单调更好，自源局部优势也不是普遍必要条件；原dense质量与自由生成终止仍须独立验。全部多路生成/判分筛选、长activation与剪枝搜索、原能力回归和真实稀疏kernel均计费，名义零权重不保证物理提速，输出更长还可抵消节省。支持、质量或净费用不合时，保原语料/较保守校准和dense checkpoint，不由无需恢复训练或一个平均分批准无损压缩、faithful过程和服务SLO。<!-- source-family:SF-2025-ARXIV-2511-18864 -->

固定dense模型自产的轨迹仍可能随压缩阶段失效：结构删减改变了下一token分布，原校准状态不再代表当前较小产物会访问的状态。一条[受限结构剪枝分支](https://arxiv.org/html/2512.02185v1#S4)在固定任务prompt上采集自产decode tokens，只对这些位置累计负对数似然梯度，再以逐weight绝对Taylor分数聚合head或MLP channel的重要性；mask掉prompt的直接loss，不等于切断prompt对后续hidden state的影响。到预定稀疏milestone时，可用当前pruned模型重新生成并替换校准trace，再决定下一轮删除；这改变的是校准时钟与importance消费者，不是继续SFT，也不保证自产过程正确或所有局部重构方法同样受益。<!-- source-family:SF-2025-ARXIV-2512-02185 -->

每轮prompt集与token上限相同，不代表全生命周期生成/反传预算相同；应共同保存原checkpoint、当前剪枝结构、trace来源及采样、decode-loss mask和再生成milestones。必要Qwen3-8B数学对照中，高稀疏再生成改善局部质量，低稀疏也会反退，相同起点的一步对照还可持平；因此再生成是可选择的付费更新，不是每阶段必需或普遍无损。错误自产trace、抽取器误差与未见任务仍须独立回归，全部长轨迹生成、驻留、importance反传和结构重编译都计费；没有真实硬件与完整请求测量，不能由稀疏率或终答准确率签服务净速。分布支持、质量、终止或净费用不合时，保留固定已验校准、更保守结构和原dense checkpoint。

共享同一组理解/生成权重，也不要求两种任务交付同一个稀疏路径。一条受限分支按各自 activation 人口制作 FFN mask，仍保留完整权重：理解消费自己的静态路径，生成按已校准的时间阶段在完整与裁剪路径间切换。逐神经元干预的任务敏感度诊断，与实际 weight×activation 剪枝评分应分开；首张生成图和少量理解样本不证明神经元对所有任务永久专用。Mask、任务模式、校准人口、生成时钟及 full-path fallback 共同构成 artifact identity，不让共享 weights 隐去两套质量责任。[有限 unified-model 对照](https://arxiv.org/html/2603.15271v1)仍有理解/生成质量退步，部分组合还同时输掉质量与速度，不采“正交无干扰”或 training-free 等于零校准。双路径驻留、校准、切换与实际 backend 都付费，平均 latency 不授服务 SLO；模式或人口失配时回完整路径/保守裁剪，生成阶段接口继续由第24章验收。<!-- source-family:SF-2026-ARXIV-2603-15271 -->

局部结构惩罚还要先决定参数尺度代表什么。对正齐次激活，放大一个神经元的输入行、相应缩小输出列，可以保持模型函数不变，却改变只罚输出列的代价；不能把更小的列范数直接解释为更不重要。一个受限分支先把输入行连同bias归一，再对输出列施加组惩罚，以消除这项尺度自由度，并在相邻两层、其余网络冻结的子问题中筛选神经元。其全局最优与特定joint惩罚的等价，只说明目标的最优函数关系，不等于两种有限优化过程会走同一轨迹；实验中的incoming-row Group Lasso也不是该等价定理的同目标对照。

实践中只在每块开始归一一次、再进行梯度与proximal更新，和每步重新投影的约束算法不同；受限对照中频繁归一反而失稳，删除后的恢复还依赖额外fine-tuning。归一规则、惩罚窗口、物理删行列与恢复预算因此都属于剪枝artifact的身份，参数/FLOPs减少仍不证明kernel或请求提速。现有ReLU/OPT1.3B证据在激进预算也有质量反退，不能搬到不满足正齐次性的GELU或gated FFN；条件或质量门未通过时，保守剪枝、独立目标对照和稠密权重仍应保留。 [必要机制与边界](https://arxiv.org/html/2609.21126v1) <!-- source-family:SF-2026-ARXIV-2609-21126 -->

剪枝 artifact 还需把 importance score 与 protected set 分开记录：前者决定可剪位置的排序，后者规定哪些位置不参与剪除。使用 activation 来保护一组权重，并不等于把 activation-L2 当作全部权重的剪枝评分；两者交换会改变实际算法。作者对照中，LP-held score 加 activation protected set 的 perplexity 仍为 10.71，而 activation-L2 score 为 26.84，支持的是这个角色区分，不是任意 activation 保护都可靠。<!-- source-family:SF-2026-ARXIV-2604-23475 -->

保护集引入额外校准统计、保留预算和分布依赖，应与 score、mask、校准数据及模型版本共同冻结；域漂移后既有保护集可能不再代表关键位置。该证据属于作者离线剪枝配方，不能由 perplexity 推出稀疏 kernel 加速；保护收益不稳或保留预算过大时，回退原 score、更保守 mask 或稠密执行，再分别验收质量与 runtime。

剪枝评分所覆盖的token人口，还可能因拟交付词表本身而改变。独立缩词表与FFN宽度便于分别控制预算；若两者共同缩减，可先冻结拟删词集合，在原token序列上排除这些位置，再累计gated-FFN中间激活平方，按同一通道身份提出结构删除，并共同交付词表行与FFN中间维缩小的artifact。[一条受限联合压缩分支](https://arxiv.org/html/2509.06836v1)支持这种词表支持条件化的校准，但原位置置零不等于改变merge后重新分词的人口，高token ID也不普遍等于稀有；分词/ID/checkpoint身份继续由第11章验收。近似等删参预算下的混合配置不证明任意配比更好，激进删词与部分任务仍退步，原文矩阵轴口径也未由实现核验，不能把本段当可直接运行的删维配方。校准、配置搜索、词表转换与可选恢复训练全部付费；单A100、16-bit、固定长度和batch的局部结果不授全backend兼容或服务SLO。词表支持、长尾质量或布局失配时，保留原词表、较保守单轴剪枝和dense checkpoint，分别验重新分词后的质量与真实runtime，不以参数减少批准无损或发布。

<!-- source-family:SF-2025-ARXIV-2509-06836 -->

#### 动态支持还要经过本轮评分、选取与索引生成

动态 activation mask 的评分也不必只看输入幅值：可用当前 token 的 activation 与相应 weight-column norm 的幂共同决定保留位置，再在离线校准中选择逐层指数与 score quantile 阈值。阈值冻结并不等于 support 冻结；每个 token 的输入仍改变实际参与的 columns，因而校准 artifact 拥有评分与阈值，runtime 拥有本轮 support、索引生成及稀疏执行。这个 weight/activation 联合选择用额外 block-MSE 搜索、校准样本和动态 metadata 换取更有针对性的跳算，不能把纯 weight 重要性或 activation 幅值直接当成同一算法。作者 H20、短输入/200-token 输出的局部结果从 153.5 到 179.9 tokens/s，远小于所报约 46% FLOPs 降幅；batch/precision/SLO 未充分披露，也不覆盖大 batch 的索引摊销。质量漂移、support 太密或动态开销抵消收益时，仍应回退静态 mask、structured-sparse 或 dense 路径，分别验收质量与净请求成本。<!-- source-family:SF-2026-ARXIV-2602-14452 -->

评分函数、保留规则与实际读取预算还应分开：固定score阈值只固定准入分数，不固定每token通过多少channels；若要固定本轮读取份额，可以在相同score上取top-k，再在相同实际reads下验质量，而不先假定离线校准必需或有益。MoE还应先按原router确定experts，再将channel估计activation、router weight与down-column norm共同换成output尺度，在已路由集合中全局分预算；这不同于重新路由experts，也不意味着相同reads就保相同答案。<!-- source-family:SF-2026-ARXIV-2610-37386 -->

估计全部channels也会先读一份权重。一条weight-only分支用旋转后的ternary gate/up sketch筛选，只对保留项读取完整weights；对未选项不直接置零，而复用已算sketch activation，经全层down columns的低rank子空间与各column投影系数恢复近似输出。更少精确读取换来sketch与recovery常驻，weight-only部署仍有开发数据选block/screen/rank的成本；不同精度screen的质量与辅助内存也各有优劣，ternary不是普遍最佳。

[受限读量与执行对照](https://arxiv.org/html/2610.37386v1#S4)支持这个分工，但matched-realized-read并非所有阈值都差或top-k无损；恢复仍有近似误差。原dense/shared模块和full-model Prefill不随routed-expert份额缩小，Gemma baseline补同样dense-MLP重叠后收益也变小；排Prefill的Decode计时与batch曲线插值不是完整请求SLO。Sketch/recovery制备与驻留、top-k/索引、实际读入、完整模型质量和执行回归都计费；长context、大batch、质量或净预算不合时，保较多精确channels、成熟量化/已验selector或dense路径，不由少量expert reads批准通用容量或生产吞吐。

共享 representation 不意味着共享实现。Decode 的小 `M` 更关心权重字节和 metadata decoding；Prefill 的大 `M`
更需要 tile reuse 与 Tensor Core utilization。为了同时服务两阶段，runtime 往往要维护不同 kernel、packing rule 与
fallback。获得更高有效稀疏率的代价是 bespoke layout、索引解码、质量校准、phase dispatch 和 portability；batch 增大、
稀疏度不足、量化/硬件组合未验证时，dense 或 structured-sparse GEMM 仍可能更快、更容易证明正确。本节拥有的是
execution-plan 分支，不把特定作者在 A10G/L4/L40S、LLaMA-2-7B 与 matched-perplexity workload 上的结果外推为通用加速。

列可寻址也不等于逐元素零值都可跳过：当consumer把同一列的M个token合并决策时，一个超过阈值的元素就会使整列hot；diffusion跨步复用布局还须另验hot集合的变化，不能只看稀疏比例。[受限column级刻画](https://arxiv.org/html/2606.00567v1#S4)中，所测workload即使都有较高element sparsity，也对应不同可跳列与temporal churn；跨架构观察不唯一识别M或expansion ratio的因果；较高可跳率不自动允许永久复用首步冷集合。绝对activation阈值与按层目标hotratio是两种校准合同，强迫达到目标比例可制造更多有损跳列，不能在同一数字下比较为等质量。该研究的周期来自静态GDDR模拟，cold列复用旧输出与质量臂置零的语义也未对齐，故不采用其质量—加速联合点或固定安全阈值。Profile、逐步mask、重排/索引与真实生成回归均计费；身份不稳定、质量或完整成本不合时，刷新mask、保原布局/dense或较保守跳算，不把hotset重合率、taxonomy或模拟stall占比批准成端到端SLO。<!-- source-family:SF-2026-ARXIV-2606-00567 -->

若 weights 与 activations 同时稀疏，单独优化压缩率或跳零率仍可能让 SIMD lanes 消耗在格式解码、索引交汇和冲突累加上。双稀疏 SpMspV 的 execution identity 因而还要包含双方格式、SIMT decoder、operand-sharing domain 与 shared accumulation protocol；格式不是离线存储细节，而是决定 kernel control flow 的一部分。联合设计可以减少无效读取和重复累加，却用更复杂的 metadata、分支与 shape-specific tuning换取收益；稀疏度不足、索引分布不规则或 batch 已适合 dense GEMM 时，应回退 dense/structured-sparse kernel。`arXiv:2608.01536v1` 只以作者 kernel、模拟或微基准支持该机制，不证明生产端到端延迟、跨硬件 portability 或模型质量保持。

<!-- source-family:SF-2026-ARXIV-2608-01536 -->

稀疏索引控制流也改变了工作分区的成本模型。dense tensor 常按坐标范围或元素数平分，coiteration 却可能为寻找交集、跳过子树与匹配有效坐标支付不同访问量；相同坐标宽度不等于相同工作。一个条件分支用满足单调与层次一致性条件的累计访问成本选择分区边界，outer intersection 先发现有效坐标，再把过滤后的序列 remap/prefix 成可分区对象。partition identity 因而包含实际 coiteration 算法、格式与访问成本函数，不可把 union 的坐标划分直接充作 intersection 的等负载计划。<!-- source-family:SF-2026-ARXIV-2604-17198 -->

成本界约束的是所选函数，不是 wall-clock：发现/重映射、partition、输出 assembly、scatter 排序与 reduction 都可能返还收益。原文部分 SpGEMM 比 cuSPARSE 更慢，也未给 LLM 端到端证据；低 skew、稳定格式或分区难摊销时，静态分区、vendor kernel 与 dense 路径仍合理。稀疏计划须在正确坐标归属之外验证总执行时间及 metadata 成本，不能从数学边界直接签发后端选型或服务 SLO。<!-- source-family:SF-2026-ARXIV-2604-17198 -->

## cuBLAS 不是一个固定 GEMM Kernel

cuBLAS 提供 BLAS 语义和 NVIDIA GPU 上的实现集合；`cublasGemmEx` 等接口把 dtype、transpose、leading dimensions 和 compute type 交给 library。cuBLASLt 进一步把 GEMM 表达成可规划的 operation：

```text
matmul descriptor
+ A/B/C/D layout descriptors
+ compute / scale type
+ epilogue
+ workspace preference
-> heuristic algorithm candidates
-> selected algorithm reused for matching operations
```

这意味着“调用 cuBLAS”不是选择了唯一算法。Library 会根据 GPU、shape、layout、precision、workspace 和 epilogue 从内部 kernel 空间寻找可用实现。cuBLASLt 可以把 bias、ReLU/GELU 等 post-processing 放入 epilogue，减少额外 launch 和中间 HBM traffic；更大 workspace 也可能开放不同的 split-K 或 reduction 路径。

它的优势是覆盖面、兼容性、数值行为与厂商持续优化。边界则是通用 heuristic 不一定表达某个模型独有的 scale layout、ragged experts、通信融合或固定 shape workload；支持的组合也受版本和 compute capability 约束。稳定 workload 可以缓存 heuristic 选择并做离线 benchmark，但结果仍必须绑定完整 operation descriptor，不能只按 `M/N/K` 命名。

### 从候选 Kernel 到带条件的成本模型

Operation descriptor 固定后，候选之间仍会因 tail、packing 与资源占用而改变排序。先测清这些费用，再用成本模型减少搜索，才知道缓存的是哪一份可复用决定；模型只负责提议，不获得 correctness 或发布权限。

一份GEMM也不一定只能用同一tile覆盖整个输出区域：当大块规则主体刚好填满若干执行wave、余部却让最后一波大量闲置时，可将互不重叠的输出区域分开规划，主体保高复用的大tile，余部用较小tile并只在那里增加split-K并行。输出分片与归约分片是两件事：各区域须完整、不重叠地覆盖结果，尾部沿K产生的partial sums仍要正确合并；不同区域放在同一kernel也不能省略数值与资源合法性检查。

[受限VLA执行优化](https://arxiv.org/html/2510.26742v1#S4.SS3)给出这种主体/尾部混合计划，但局部收益很小，不由整模型优化总收益授同倍率。Tile、wave、寄存器/共享内存、归约和分支费用需在目标设备共同测量；权重traffic与理想算术峰值形成的roofline也不自动成为完整图严格下界。编译/调参、graph与buffer准备、真实输入处理和无探针完整请求均计费，单RTX4090/BF16的固定VLA形状不代表生成服务SLO。Shape、数值或净费用不合时，保统一tile、成熟library和普通graph路径，不从block数量等于SM数量推定任意全局spinbarrier安全或接近最优。<!-- source-family:SF-2025-ARXIV-2510-26742 -->

库路径落后也不必先归因于更慢的 inner loop：先用驻留操作数分别检查纯计算、带 load 的单线程、跨线程与真实 shape，再分开测每次 packing 和一次预打包的调用成本。[M1 AMX 的受限归因](https://arxiv.org/html/2606.25426v1#S0.SSx4)中，已测 loop 重排未消除带 load 的吞吐限制，细列 panel 则同时改变跨线程供给与 cache footprint；预打包又允许更深 blocking，几项不是可直接相加的独立收益。只有权重、格式和目标配置稳定且复用足够，才能用额外常驻布局摊销加载/转换，不能把冷启动费用写成零。其 FP32、128-token 热 prefill 获益并未延续到 512 token，且输出 stride 抽样相等不证明所有元素与输入逐 bit 等价；CPU 活跃度也只是执行单元参与的代理。先区分 microbenchmark、GEMM 序列和完整 forward，计入调优、packing、activation transpose、线程争用与实际质量回归；shape、复用或数值条件不合时，保留原库、重新 profile 和既有格式，不由单个热路径批准跨芯片、量化 decode 或生产 SLO。
<!-- source-family:SF-2026-ARXIV-2606-25426 -->

更细的 kernel 选择还会遇到离散 wave 边界：增大 tile 减少 block 数量，却可能改变资源占用与最后一波的空闲；同一 macro tile 下的 micro loop 又影响寄存器与指令流水。一条近似路线按 wave 分桶拟合宏观成本，同时用少量 loop anchor 校准微观残差，再在共同的资源可行域内选择组合。两层表便于减少搜索，但不是两个相互独立的最优问题；分桶、anchor、设备、精度、实现版本与 shape 范围都属于成本模型身份，切换 GPU 或 kernel 后需要重新校准。

代价从逐 shape 搜索移到离线 profiling 和近似误差管理，只有复用足够多次才能摊销。[WaveTune v1](https://arxiv.org/html/2604.10187v1) 在五种 GPU 分别校准，并借用 MHA/单组代理估计部分变体；这些映射与区间外外推都不是普遍保证，Step 在 MI355X 的退步也不能被平均收益抹掉。其 SGLang、Qwen3-30B-A3B、单 GPU、batch 4 的 Prefill 结果不覆盖 Decode、高并发或生产 SLO。近似不准、shape 很少或 profiling 难以摊销时，实际测量、库 heuristic 与固定实现仍是有效选择，而不是被新成本模型淘汰。

<!-- source-family:SF-2026-ARXIV-2604-10187 -->

### 硬件行为代理可以选 Kernel，但不认证执行

Vendor heuristic 和实测 autotuning 在候选不多、平台固定时合理；问题是候选变大或每个新 shape 都测量过贵。一个不用执行候选的分支，是从 problem、kernel 配置与硬件常量推导它将诱发的 wave/tail、cache working-set、occupancy 和 pipeline 开销，再学习候选排序，而不是让模型从 raw tile knobs 猜物理后果。这里输出只是在经过静态合法性筛选的有限 catalog 中提出选择，实际可执行性仍须验收，不是绝对运行时间或开放候选空间的最优性；部署免测也不等于训练／profiling 免费。

[Hardware-Aware CUTLASS v1 §3–5](https://arxiv.org/html/2609.35587v1)还要求把同 base shape 的 layouts 共同留出，区分训练 shortlist-best 与近全量 oracle，并将选择 regret、实际 execution coverage 一起验收。特征 schema、硬件常量、dtype／fusion 和 catalog 改变时，需要绑定 revision 与目标域测量；success-only speedup 不能掩盖所选 kernel 未成功编译/执行的请求，迁移与 fusion 也并非总胜出。离线测量、合法性过滤和模型维护仍有成本，缺覆盖、漂移或预测退步时回 vendor heuristic／有 provenance 的实测 autotune，不授 learned selector 跨精度无条件选择权。

<!-- source-family:SF-2026-ARXIV-2609-35587 -->

开放代码候选还可以先由语言模型给相对性能区间的概率分布，再按期望分数优先安排有限 GPU 实测；这里需要分别验收排名效用、置信校准和数值误差，三者并不自动同向。[受限 kernel forecasting 对照](https://arxiv.org/html/2605.31464v1)中，只奖励区间命中可使置信度更难支持 defer，加入分布校准奖励也可能增大点估计误差。训练与主要评价只含成功运行的候选，不能让高置信预测接管 compile/correctness admission；同任务独立候选亦不证明跨任务或硬件校准。扩大生成池后只实测高排名部分，匹配的是 GPU 测量次数，不是全部搜索、模型推理和训练费，发现突破仍须实测确认。应把测量预算与总费分账，校准漂移、合法性未知或净收益不足时保留直接 profiling、较小候选池和成熟 heuristic，而不以置信值签发最快 kernel。<!-- source-family:SF-2026-ARXIV-2605-31464 -->

随机转移的 kernel 还必须先满足分布资格，再比较速度：reservoir 分支扫描候选并按权重抽样，rejection 分支用上界提议和接受；上界有效、候选支持与权重版本一致，才谈两种实现是否服务同一转移。当前节点和 walk 历史改变权重，不等图本身已动态更新；上界失效时应退回合法抽样，而不能让较快但截掉高 degree 支持的路径充当同分布基线。<!-- source-family:SF-2025-ARXIV-2512-00705 -->

[FlexiWalker 的受限 GPU 实验](https://arxiv.org/html/2512.00705v1#S3)按负载选择这些执行分支，但 selector 仍会偏离逐例最快 kernel，轻量任务也可退步；profiling 占比不能从长加权 walk 外推到短任务。多 GPU 完整图复制加查询划分不是容量分片，全部图准备、RNG、上界维护、profiling、复制与数据传输都计费。分布支持、上界或摊销不合时，保合法 reservoir、固定已验 kernel 和原图支持，不由平均加速批准任意动态图、LLM 词表采样或线上 SLO。

## Tensor Core 指令名必须分层

从 library call 到硬件执行，中间至少经过：

```text
model operator / GEMM contract
-> library, compiler or kernel template
-> CUDA C++ / PTX
-> ptxas scheduling and register allocation
-> architecture-specific SASS
-> Tensor Core, scalar/vector and memory pipelines
```

常见名称属于不同层，不能互换：

| 名称 | 所在层次 | 含义边界 |
| --- | --- | --- |
| `mma.sync` | PTX | warp-level matrix multiply-accumulate family |
| `wgmma.mma_async` | Hopper PTX | warpgroup-level asynchronous matrix multiply-accumulate |
| `tcgen05.mma` | Blackwell PTX | fifth-generation Tensor Core MMA family |
| `HMMA` / `GMMA` 等 | profiler / SASS 语境 | architecture 和 toolchain 相关的机器指令命名，不应当作跨代 API |
| `FFMA` | scalar floating-point pipeline | fused `a*b+c`，不是 Tensor Core matrix MMA |

因此不应把 `FMMA` 当成这里稳定的官方指令族。DeepGEMM 官方材料所说的是 **FFMA instruction interleaving**：把与 Tensor Core 主计算相对独立的 scalar floating-point instructions 安排到可利用的流水间隙，减少 exposed latency。它优化的是 instruction schedule，不改变 GEMM 的矩阵语义，也不意味着用 FFMA 替代 WGMMA。

这种交错必须尊重 data dependency、scoreboard、register pressure 和目标架构的 issue rules。手工重排 SASS 即使在一个 compiler/GPU 组合上有效，也可能在下一版 ptxas 或下一代架构失效。DeepGEMM 的演进正说明了这一点：早期版本包含 post-compilation SASS optimization；当前官方 README 记录，2025 年 SM90/SM100 重构后移除了该路径，并依赖 NVCC 12.9 自动完成 FFMA interleaving。长期知识是“用独立指令填补流水空洞”，不是永久依赖某个二进制改写脚本。

## TMA 解决搬运，不负责矩阵计算

Tensor Memory Accelerator（TMA）在 Hopper（compute capability 9.0）引入，用于把 1D 到多维 tensor tiles 在 global memory 与 shared memory 之间做 bulk asynchronous transfer。Tensor map 描述 base address、shape、stride、element type、interleave/swizzle 等信息；少量 threads 可以发起大块搬运，不必让每个元素先经过普通 registers 和逐元素地址计算。

TMA 本身不执行 GEMM。四行算例里，计算第一段时可以搬入第二段，但两段更新的是同一块 C。只有全部归约项就绪，才能对它做最终激活并写回。要把搬运、计算和写出三段一起重叠，还需有独立的输出工作。下图的 `s−1` 指已经完成归约的上一份输出，不是把前一个 `K` 分段当成最终结果：

```text
stage s+1: TMA loads next A/B tiles into shared memory
stage s:   WGMMA consumes ready tiles and updates accumulators
stage s-1: previous result enters epilogue / store path
```

双缓冲或多级缓冲让 producer 在 consumer 计算当前 tile 时准备下一 tile。`mbarrier` / pipeline phase 负责发布“tile 已到达”与“buffer 可复用”的顺序；跨 generic proxy 与 async proxy 时还需要正确的 fence。少一个 wait 可能读到未完成数据，多一个全 block barrier 又会消灭 overlap。

原子 flag 的 acquire/release 也要说明覆盖哪些线程：若 payload 由整个 CTA 协作读写，而只有少数 lanes 执行原子操作，lane 的 ordering 不能自行签发全 block 的发布或可复用资格。Compiler 可以在 release 前、acquire 后插入 CTA barrier：release 前的 barrier 汇聚此前 payload 访问，acquire 后的 barrier 约束其后的协作访问，原子的 memory scope 另行声明；relaxed 分支不取得同样保证。[Triton 的受影响 lowering 修正](https://github.com/triton-lang/triton/pull/10816)支持这一执行边界，不能由指令名字推导零同步成本或任意跨 CTA 的全局 barrier。额外 rendezvous 会占用资源，合法作用域或 control flow 无法证明时，保显式同步与已验库路径。<!-- source-family:SF-2026-TRITON-39-W44 -->

即使每次 arrive/wait 都存在，循环复用的 barrier phase 仍可能错代。只有 parity bit 的等待只能区分受支持的相邻 phase；producer 领先两次会让旧 parity 与新 phase alias，等待者可能错过预期完成。可在重用前等待 consumer 的 acknowledgement，限制领先距离，或为最终发布使用独立 barrier。[一个受限 FP8 decode 修正](https://github.com/flashinfer-ai/flashinfer/pull/6443)分别采用这两种办法；有限长期压力测试无 hang 与输出 bitwise 相同，不是所有调度或架构的活性证明。额外 barrier/state 与 stress 回归都计费，phase 生命周期未闭时保留较粗同步，而不由输出数值正确批准 pipeline 可无限复用。<!-- source-family:SF-2026-FLASHINFER-073RC1-W44 -->

### Overlap 的上限仍是资源和生命周期

更深的 stages 不是免费加速：

- 增加 stage 可以覆盖更长 HBM latency。
- 每个 stage 都占用 shared memory，可能降低 resident blocks 和 occupancy。
- TMA alignment、tensor-map lifetime、swizzle 与 shared-memory bank layout 都进入正确性和性能边界。
- 小 tile、非规则访问或很短的 `K` 可能不足以摊薄 descriptor、barrier 和 pipeline 管理成本。

所以 TMA 的正确心智模型不是“异步 memcpy 更快”，而是**把 tile movement 变成可与 Tensor Core work 并行推进、且必须显式同步的独立硬件流水**。

当 producer、计算与 epilogue 需要不同 warp 同时推进时，编译接口也不能过早把它们压回一条所有 warp 共走的程序。一个增量分支保留 tile 数学表达，把角色分组、wait/arrive、局部 buffer 的 alias、layout 与复用时刻显式带入 IR，再由后端解析约束；冲突不能满足时拒绝编译，而不是隐式选择可能覆盖活跃状态的布局。[TLX 的受限实现与算子对照](https://arxiv.org/html/2605.10905v1)支持这条接口分工，不意味着显式编排自动正确、所有后端无需适配或代码行更少就证明开发效率；部分小形状 causal attention 仍落后。它减少隐藏编排假设，却增加同步、layout、资源生命周期和后端维护责任。规则 tile、成熟自动编排仍可保留；约束、硬件原语或端到端收益不成立时，回到已验证的普通编译路径或专用 kernel，并独立检查数值正确性与完整 serving 成本。<!-- source-family:SF-2026-ARXIV-2605-10905 -->

异步流水还受计算侧存储生命周期限制，不能只计算 shared-memory stages。以某个 Blackwell D128 Attention
布局为例，两组各128列的 score/P 复用区与两组各128列的 FP32 output 已占满512列 TMEM。Score 转成
probability 后，该区域仍由后续 PV 消费；最后一个消费者结束前，下一轮 QK 没有合法的新写入区。
加 barrier 可以保证顺序，却不能凭空增加容量。Execution plan 必须共同安排 score、P、output 的空间与
最后使用时刻，再判断双缓冲是否真的允许 overlap，而非把 SMEM 节省直接折算成并行度。

这个布局例子也提醒我们：同一论文中的 forward kernel 与训练路径未必使用同一精度。
[Direct-P 的精确版本](https://arxiv.org/html/2609.04105v1) 给出了低精度概率表示的前向方案，但其受测
MXFP4 P/V 长训练路径发散，保留的训练路线使用 FP8 P/V，且仍有 validation-loss 差距。因此，前向内核
变快不能自动支持低精度训练收敛；回退精度、数据布局转换及端到端质量都必须分别验收。上述 TMEM 数量
只描述该 D128 布局，不外推到其他 head dimension 或全部 Blackwell GPU。

### 跨 Block 共享先改变协作范围，再判断是否值得

TMA 解决怎样搬运，另一条正交问题是搬入后的数据能由谁保存和复用。单个 CTA（thread block）把一行数据保留在自己的 shared memory 中，局部同步和生命周期最简单；但某些算子需要先求整行统计量，再多次遍历原数据。行宽超过一个 CTA 的保留能力时，全局内存重读仍是正确而通用的基线，只是开始重复支付数据移动成本。

支持 thread block cluster 的硬件提供了一个中间协作范围：多个 CTA 各自保存不相交的 bulk slice，用 distributed shared memory（DSMEM）交换少量 reduction partials，得到整行统计量后，各 CTA 继续本地读取自己的 slice。这里扩展的是协作容量，而不是得到一块无成本、物理统一的缓存；不应把每次 bulk read 都改成 remote read。

这条路径把原来的“重读整行”换成“局部保留 + 紧凑统计量复制 + cluster 同步”。在向每个 peer 推送 partials 的具体实现中，远端复制量随 CTA 数 P 按 P(P−1) 增长；同一轮的 scratch 只有在 peer 已消费完毕后才能复用，owner 也不能提前退出。更大的 cluster 虽能缩小每个 CTA 的 slice，却可能增加同步、资源占用和调度波次。Kernel plan 因而要共同决定 slice ownership、统计量布局、可见性、生命周期与资源可行性，而不只是打开硬件功能。

收益判断应先比较同 shape 的非 cluster 路径：可消除的重复读取时间，是否大于新增的控制、局部 replay、未被隐藏的 staging 与远端统计量写入成本。已有基线可能命中 cache，也可能已经采用 CTA-local staging，不能一律按峰值 HBM 带宽估算收益。匹配资源布局的 control microbenchmark 可以帮助估计代价，但成本模型仍只是筛选器，不能替代 correctness、实际 cluster 配置搜索和上层 runtime 测量。

因此它与单 CTA tiling、fusion、TMA 是有条件组合，不是线性替代。小行宽、无需重读、统计量不紧凑或资源竞争强时，旧路径仍可能更快；DRAM bytes 下降也不保证同比例延迟收益。现有受限算子实验只能支持这种选择边界，不能直接升级为训练收敛、完整推理吞吐或生产 SLO 的保证。

<!-- source-family:SF-2026-ARXIV-2609-01864 -->

## DeepGEMM 是专用分支，不是 cuBLAS 的线性替代

截至 2026-08，DeepGEMM 官方主线是面向 SM90/SM100 的开源 JIT Tensor Core kernel library，覆盖 FP8、FP4、BF16 GEMM，以及 grouped/MoE 和其他模型专用 primitives。它借鉴 CUTLASS/CuTe 的思想，但通过较小的 kernel/config surface，把目标 shape、dtype、scale layout、tile、pipeline stages、TMA threads 与 math threads 编入运行时生成的代码。

可以把两条路线理解为：

| 路线 | 优先目标 | 主要收益 | 新成本 |
| --- | --- | --- | --- |
| cuBLAS / cuBLASLt | 广泛 GEMM 组合与稳定 library contract | 厂商维护、覆盖广、heuristic 与 epilogue | 模型专用 layout/fusion 的表达空间有限 |
| DeepGEMM specialized path | 固定模型族、低精度 scale 与不规则 grouped workload | 可联合设计 tile、TMA、MMA、scale、scheduler 与 fusion | JIT cold start、支持矩阵、编译器耦合、验证与维护成本 |

二者是 coexistence，不是“新库淘汰旧库”。当前 DeepGEMM source tree 本身仍包含 cuBLASLt invocation path：构造 layouts 和 operation descriptor，查询 heuristic，再带 workspace 调用 `cublasLtMatmul`。这说明高性能系统可以对适合通用 library 的 shapes 复用 cuBLASLt，对明确受益的路径使用专用 kernels。

DeepGEMM 对 Dense 与 MoE 的意义也不同：

```text
Dense GEMM:
  one regular [M,K] x [K,N]

MoE grouped GEMM:
  expert e owns [M_e,K] x [K,N]
  M_e varies with routing
```

Grouped execution 可以减少逐 expert launches 和 padding，却没有消除 router imbalance、空 experts、tail tiles 与 All-to-All。若进一步把 dispatch、GEMM、activation、combine 或通信重叠成更大的 kernel，收益来自减少中间 state movement；代价是 correctness、debugging、artifact compatibility 与 failure isolation 全部扩大。

融合expert计算与返回时，还可以让每个结果直接写到原token的route-slot地址，而不先落接收暂存区再scatter；前提是每个有效assignment恰有一个最终writer。这样专家执行顺序、借算或放置改变时，目的地址仍由token/slot决定，但实际writer的变化必须同步更新本地/远端分类与预期接收数。一个[受限TPU分支](https://arxiv.org/html/2611.17857v1#S3.SS4)因此分别等待目的端就绪、源send-buffer可复用和最终接收完成，空闲rank也不能跳过协议；少一次receive-scatter不等没有最终expert-slot缓冲，专家级归一化和router加权仍由后处理按原语义完成。路线被丢弃时须初始化未写slot，形状正确不证明写入覆盖；低比特block结果的早期BF16舍入也不会因后段FP32求和消失。完整input复制/交换、routing metadata、全部权重与输出搬运、同步/后处理和数值回归都付费；覆盖、计数、精度或净费用不合时，保成熟dispatch/combine与已验grouped kernel，不从直接定址、融合标签或伴随其它stack修改的吞吐数字批准全层无损和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-17857 -->

### MoE Dispatch 应平衡时间，而不是固定代理量

Router 已经确定各 expert 的 token 后，同一个 compiled grouped-GEMM binary 仍可能需要不同执行配置。Batch histogram 不改变 expert placement 或路由，只用于选择 CTA grid、tile 与 wave 配置，使小 expert batch 的 occupancy 和 tail tiles 不必沿用大 batch 的计划；配置选择与模型选择是两个 owner。<!-- source-family:SF-2026-ARXIV-2604-26039 -->

Histogram、profile 和配置调度增加开销，batch 分布变化会使旧计划失效。作者 H200、vLLM0.9 eager、串行请求/full restart 对照不证明并发 SLO；profile 不可靠、小 shape 选择成本超收益或新硬件未验时，应保留固定配置/通用 kernel，并把 dispatch、GEMM 和端到端质量一起核。

对 grouped expert execution，`tokens per GPU` 是便宜的负载代理，但不是稳定的时间模型。小 expert batch 的
Decode 可能由“在本 GPU 激活一个新 expert 并读取其 weights”的固定成本主导；tokens 增长后，GEMM tile 与
compute 开始主导；跨节点时 All-to-All 又可能先成为瓶颈。同一批次的 makespan 因而更接近：

```text
T_gpu ≈ max(
  expert activation / weight-read floor,
  token and tile compute,
  dispatch / combine communication
)
T_layer ≈ max_gpu(T_gpu)
```

这里的 `max` 是充分重叠时的估计。若同一组 token 须先收齐、再计算、最后发回，就按这条依赖链计时。即使两张卡各拿到四行，一张卡只需读一位专家的权重，另一张卡的四行分属四位专家。假定权重等大、均未缓存且每份只读一次，后者的权重读量是前者的四倍；算力、通信或其他等待主导时，耗时却未必差四倍。

这解释了为何每个固定代理都有自己的成立区间。按 token 均分在 compute-bound 区间合理，却可能把冷 experts
切到更多 GPUs，重复支付 weight-load 与 tile-padding 成本；按 activated-expert count 均分适合 memory-bound
小 batch，却可能把大量 token 留在单一 bottleneck；忽略 topology 的平衡表在多节点上还可能用跨节点 traffic
换取表面上的 GPU 均衡。

更稳健的执行链是先按 `(kernel, dtype, hardware, expert shape)` 校准 cost surface，再用当前 routing window
求近似 makespan，最后在相近方案之间保留稳定旧表，避免模型误差触发频繁切换。在线 control 不应进入 captured
critical path：graph 内只消费 versioned dispatch table 并收集计数，solver 在异步 plane 产生下一版；发布时还要
处理 stale counts、torn table 与 fallback。

这不是让 dispatch 取代 placement。轻度 drift 且 hot experts 已有 replicas 时，移动 tokens 可以修补短期 tail；
drift 大到目标 replica 根本不存在时，必须移动或复制 weights。新方案同时引入 calibration drift、solver/model
error、table freshness、remap tax 与 topology-specific maintenance。Static dispatch 在 placement 新鲜、小 experts、
通信已支配 step 或收益小于控制成本时仍然正确；time-aware dispatch 是有明确 win region 的条件分支。

若多模态prefill的热点变化太快、权重复制又难摊销，还可以不移动token或expert，而改变热点rank的执行精度：用当前routing计数和模态比例提议rank级precision plan，在dispatch期间重叠metadata同步与权重量化，收到token后再融合activation量化。保留原高精度权重避免多份常驻副本，却仍有scale、转换和临时缓冲；视觉占比只是敏感度代理，整rank低精度会同时影响其混合的text，不能解释为只压缩视觉token。

[ReaLB v1的受限对照](https://arxiv.org/html/2604.19503v1#S4)只在披露的FP4硬件、大batch与三种MoE-VL模型支持这条取舍；小batch需所有rank共同关闭以免同步失配，较高模态阈值也不保证每个任务更准。Layer计时排除dispatch/combine，文中端到端结果另借H20/NVLink的通信profile，不能合成单一5090集群的服务SLO；部分视觉问答仍有约3point回退。质量、precision ABI、可重叠窗口或总费用不合格时，保留BF16/既有dispatch与放置策略，不把动态精度当作无损负载均衡或免费生产加速。<!-- source-family:SF-2026-ARXIV-2604-19503 -->

#### Placement 从事后响应推进到预算内预测

Offline placement 用历史 routing profile 固定 expert-device mapping，适合 task mixture 稳定、weight movement
昂贵或控制面应尽量简单的场景。在线但 reactive 的迁移等到当前 router 产生准确 token assignments 后才决定
移动 weights，语义可靠，却把传输放到同一层 expert execution 的关键路径。若 workload 在 task 间快速切换，
这两种方案分别会遇到 stale map 与 exposed migration tail。

预测式 pre-routing 提供一条中间分支：在目标层 Attention 前，用上一层 residual hidden state 对目标层的 frozen
router 做一次 early invocation，只汇总 predicted expert counts；normal router 仍在原位置产生 authoritative
token-to-expert assignments。早期结果只改变 physical placement，不改变模型输出：

```text
previous-layer residual state
→ predicted aggregate expert demand
→ deterministic, budgeted pair-swap plan
→ overlap expert-weight movement with target attention
→ authoritative router dispatches exact tokens to the new placement
```

迁移预算必须由可覆盖窗口而不是“均衡程度”决定：每条 link / rank 可移动的 bytes 应小于 Attention window
扣除 safety margin 后能隐藏的传输量。Deterministic plan 让 ranks 从相同 compact counts 重建一致 swap order，
减少 plan broadcast；但 prediction error、attention-window variance、跨 batch thrashing、weight version、partial
transfer 与 rollback 都成为新状态。错误预测不能改变 routing 语义，却可能让 placement 更差或暴露额外延迟。

因此演进关系是：

```text
stable workload: offline placement
→ changing workload: reactive migration after exact routing
→ predictable short-horizon drift: pre-routing migration under overlap budget
```

FreeBalance 的作者实验只覆盖两类 MoE、8×A800 NVLink、EP=8、batch 16、8K prefill 和三次测量平均；没有
覆盖 Decode、跨节点 fabric、continuous batching、迁移故障或 tail SLO。它支持“预测只拥有 placement 建议、
normal router 继续拥有语义”的机制边界，不支持把预测式迁移写成通用默认方案。


#### Expert Placement 必须跟随热度演化

把 expert 静态放在 GPU 或 PIM 上，在 token-to-expert 分布稳定时可提前编译并减少迁移；MoE 服务的 expert 热度随任务和层变化后，会形成热点与冷门路径，静态 placement 可能让执行位置与真实负载错配。动态分支把 recent routing histogram、迁移成本和位置容量作为 placement state，由调度器决定 expert 在何处执行，router 仍只决定 token 路由。

动态放置用监控和迁移换更低的热点等待，却新增分布滞后、thrashing、PIM/GPU 数值差异和恢复复杂度。负载稳定、迁移昂贵或观测窗口不足时，静态 placement 仍是正确回退。`arXiv:2605.11277v1` 的 §3–§7 只证明受测 PIM、MoE 与 trace 下的设计，不允许把作者加速数字外推到其他硬件、精度或并发。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11277 -->

### 如何比较 cuBLAS 与 DeepGEMM

不能只摘取一个峰值 TFLOPS。至少固定：

```text
GPU / compute capability / clocks
CUDA, driver, library and compiler versions
M/N/K or per-expert M_e distribution
dtype, accumulation and scale semantics
layout, alignment, transpose and epilogue
workspace and number of SMs
warm/cold JIT and graph-capture state
numerical tolerance
```

然后分别观察 kernel time、端到端 layer time、HBM/shared-memory traffic、Tensor Core activity、stall reasons、register/shared-memory footprint 与 tail behavior。只有在模型真实 shape 和上层 runtime 中仍获益，专用 kernel 才转化为 inference goodput。

### 调优结果也是带执行条件的可复用资产

比较过候选 kernel，并不意味着得到的 winner 可以脱离测量路径复用。只计 device time，在各方案 host 开销近似相同、或摊销后的差异不足以改变排序时是合理基线；eager 执行若包含不同的 dispatch、参数准备与 launch 成本，device 更快的方案却可能整体更慢。CUDA Graph 又可能改变这种排序：测量对象应是 captured replay，而不是用重复 eager 调用代替。因此，缓存的不只是“这个 shape 选哪个 kernel”，还包括测量策略与执行环境：GPU、软件/编译版本、cache schema 和显式策略共同限定环境身份，operation key 则区分 runner、shape bucket 以及 layout、量化等影响语义或执行的额外参数。默认兼容策略也不能被悄悄解释成新策略。

持久化 tactic 可以让后续进程少做重复测量，但完整文件不等于结果仍然可用。临时文件到原子 rename 可防止半写入被读取，却不能防止重复调优或最后写入者覆盖；恢复时仍需检查当前 runner 的可用性。若 runner 提供 validation hook，可以拒绝失效候选；没有 hook 时仍依赖原有信任条件，不能声称每个缓存命中都经过数值验证。分布式执行还新增一致性问题：各 rank 独立测量产生不同 winner，可能令依赖共同 collective plan 的路径失配。在同构 rank、共享存储和框架 barrier 的条件下，等待发布后清除本地选择并重载同一结果可恢复一致性；这不证明该结果对所有 rank、尾延迟或其他 workload 最优。

因此调优资产的复用需要同时满足执行身份、有效性与参与者一致性，而不是简单增加 profiling 次数。它用启动测量、存储、失效管理和同步换取重复运行收益；shape 多变、复用少、环境不匹配或无法协调 rank 时，保守固定 tactic 与重新测量仍是适当回退。这一分支承接上面的真实 workload 比较，下一节再讨论 collective 本身如何减少同步成本；两者分别拥有 tactic 选择与执行协议，不应混为同一种加速。

<!-- source-family:SF-2026-FLASHINFER-AUTOTUNER-V2 -->

即使缓存找到了正确的二进制，加载后的入口也可能指向另一个专化版本：若几个 `.so` 向同一进程的注册表暴露同名入口，后加载者可能改写先前的绑定。[MagiAttention v1.1.1 的 FA4 缓存](https://github.com/SandAI-org/MagiAttention/blob/v1.1.1/magi_attention/functional/fa4_utils.py#L137-L165)把缓存族与编译 key 的哈希同时用于磁盘身份和导出名，加载时读取随二进制保存的入口名，而不是为每个文件都解析同一个常量。单一制品时固定名字简单；同进程要共存多个专化版本时，缓存命中、加载成功和调用到正确实现要分开验。旧文件缺入口记录时的兼容回退并未消除同名风险；不能确认绑定时，重建缓存、隔离旧制品或回退已验证内核。

<!-- source-family:SF-2026-MAGIATTENTION-1-1-1-KERNEL-SYMBOL-IDENTITY -->

调优结果可以复用之后，搜索器自身的超参数也可成为离线资产：若一组 kernel、输入与设备的合法配置已有完整性能测量，外层可调整搜索算法的参数，让内层在缓存空间中运行，以相对随机基线和已知最优值归一的 best-so-far 时间曲线比较搜索质量，再跨指定空间聚合。回放既存编译、执行等记录并按模拟时间扣预算，省去的是反复重测同一空间，不是原始采集或搜索本身；[受限调优器研究](https://arxiv.org/html/2509.26300v1)的缓存仿真加速排除了约962小时预制，score提高也不是 kernel 同倍提速。固定缓存抑制新增测量噪声，却不能认证冷 cache、新驱动或并发环境的真实墙钟；只在相同 kernel 的其他 GPU 空间留出，也不证明新 kernel 或新输入可零采样迁移。应保留数据、搜索器与超参版本，计入穷举、外层试验和最终 live 正确性/性能回归；空间未测、复用不足或环境漂移时，回退固定搜索策略与目标设备重测，而不让便宜仿真接管执行计划的发布验收。

<!-- source-family:SF-2025-ARXIV-2509-26300 -->

离线选择还可以在相同平均预算下比较逐层资源分配，而不只为固定算子挑 kernel：先用确定成本过滤不可行配置，再冻结质量代理做粗排，最后以独立真实执行和 held-out 质量复验，三层各有不同权限。[InferOpt 的受限对照](https://arxiv.org/html/2610.04473v1)说明均值相同的 KV/MoE 分配可有不同取舍，不证明代理排序准确或搜索算法本身新颖；其 MoE 设置没有总 expert 硬约束，压缩 KV 仍均低于 FullKV，所报相对 reference 比率不能改写成绝对分数提升。GPU、batch 与 concurrency 未披露，生成局部 TPOT 也不是端到端请求时间。搜索、代理构造、全部 profile 和复验都付费；代理漂移、质量或真实预算不合时保留原均匀分配、FullKV与固定 tactic，不让候选排序代签可发布资产。<!-- source-family:SF-2026-ARXIV-2610-04473 -->

### 低 Batch Decode：当 All-Reduce Barrier 成为执行瓶颈

在较大 batch 中，Tensor Parallel collective 的固定同步成本可能被 GEMM 覆盖；常规 oneshot/twoshot All-Reduce 和 communication-compute overlap 因此是合理基线。低 batch、低 TPOT Decode 把单步计算压得很短，payload 也变小，此时 barrier 而不是 bytes 本身可能成为主成本，继续增加 overlap 已没有足够计算可藏。

一种实验性分支把 collective 从“所有 rank 到齐后统一推进”改成带 generation 的 speculate/verify/commit protocol：dual buffers 消除上一轮与下一轮的写读冲突，switch-assisted redundant pull 减少传输，而 speculative fetch 先读取预期 buffer，再通过归约后的 validation flag 判断是否可提交；预测错误必须在 collective result 对上层可见前重试。

```text
buffer generation + expected producer progress
→ speculative fetch
→ reduced validation flag
→ valid: commit collective result
→ invalid: retry from authoritative generation
```

同步没有消失，而是从全量 readiness barrier 迁移到 buffer generation、memory ordering、validation 和 retry。负载不均会提高误判与重试；额外 buffers 增加 HBM 占用；switch reduction 与 Megakernel integration 也限制了 portability。作者 headline 绑定单节点 8×H200、NVSwitch、TP=8、FP8、ISL=1000、OSL=1000 的端到端配置，16K 只属于输入长度 sensitivity；不能把延迟和吞吐数字外推到跨节点 fabric、较大 batch 或其他 runtime。不支持该 commit protocol 时，传统 collective 仍是更稳健的分支；TP algebra 与 collective 语义回指第 36、37 章，本章只拥有 inference execution commit。

Switch offload 还可以从“GPU 发起、交换芯片协助归约”推进为“交换芯片拥有 collective schedule”。前者复用 accelerator load/store 语义，部署边界较小，但归约结果可能先返回发起 GPU 再广播，并且难以承载不可分解为既有 memory semantic 的算子。Switch-centric controller 若能直接访问共享地址空间，可以由网络侧发起 load/reduce/writeback，消除冗余回程，并把 quantize–reduce–dequantize 之类的数据面变换纳入 collective plan。

控制权下沉并没有免费消除同步：participant set、buffer generation、completion、数值格式与 fallback 必须共同版本化，交换芯片也成为新的容量、可编程性和故障域。小消息 Decode 可能受益于更低 launch/同步开销，大消息 Prefill 更依赖带宽；传统 NCCL/NVLS 在通用部署、故障隔离或算子不适合网络内执行时仍成立。`arXiv:2603.28239v1` 的证据只覆盖 §3、§4.5 与 §6 的五 FPGA prototype 及其校准 simulator、8 加速器 LLaMA-2 模拟配置及所披露量化，INQ 未在 prototype 实现，不证明生产交换芯片、多租户、跨节点或其他精度的收益。<!-- source-family:SF-2026-ARXIV-2603-28239 -->

## FlashAttention 在这里的位置

FlashAttention 不只是“更快的 attention”。它的核心思想是 IO-aware：通过 tiling 把 Q/K/V 的块搬到更快的 SRAM 中计算，减少 HBM 读写。

这正好对应 GPU 的存储层次。相比片上的 SRAM，HBM 容量大、带宽高却仍然较慢。把整张分数矩阵写回 HBM 再读，会让每次计算分摊的片外流量增加；矩阵很大时，这笔往返可能成为瓶颈。判断是否值得消掉它，还得像[第54章](54-gpu-memory.md#装得下之后还要检查搬得动)那样比较计算和搬运时间，不能只看矩阵大小。

FlashAttention-2 进一步优化并行划分和 work partitioning；FlashAttention-3 则面向 Hopper 等新硬件利用异步数据搬运、WGMMA/TMA 和低精度能力。它们说明：kernel 优化不是只改数学公式，而是在适配硬件的 memory hierarchy 和执行单元。

### 先看一个 Tile 如何接回完整 Softmax

对一个 query，把有效 key 的分数记为 z_i、对应 value 记为 v_i。若先写出完整 score matrix，再做 softmax 和乘 V，语义最直接，却要反复搬运大中间量。分块执行不必保留所有分数，只需保留最大值 m、指数和 S 与加权和 W，最终输出 W/S；这三项必须来自同一个有效 key 集合。

为什么一份中间状态就能接住下一块？先把 V 放在一边。[在线 Softmax 的算法 3](https://arxiv.org/pdf/1805.02867#page=3) 在扫描分数时只维护最大值和相对于它的指数和。比如第一块只有一个分数 0，第二块只有一个分数 `ln 2`。各自以本块最大值为基准，指数和都是 1；第二块到来后基准升高，第一块的 1 要改写成 1/2。若还要输出每个位置的概率，光有总和仍不够。Attention 要的却是加权结果，所以能把 V 的贡献一起带走。

假设两块对应的标量 value 分别为 6 和 0。第一块的权重减半，它对分子的贡献也必须从 6 减到 3，结果是 `3/(1/2+1) = 2`，不是把两个块的输出平均成 3。[FlashAttention 算法 1](https://arxiv.org/pdf/2205.14135#page=5) 把这样的重标与片上分块结合起来。若仍把整张分数矩阵写回 HBM 再读，即使算对了 2，也没有省掉这次往返。

两个片段 A、B 都有有效分数时，令 m=max(m_A,m_B)，再计算 S=exp(m_A−m)S_A+exp(m_B−m)S_B，W=exp(m_A−m)W_A+exp(m_B−m)W_B。公共重标使两块回到同一单位；直接平均两个已归一的输出忽略了各块的概率质量，一般不能还原正确结果。这里是实数算术下的推导，实际精度、mask 与累加顺序仍须按原数值合同验收。

若掩码让某块没有有效位置，跳过它即可：与空块合并应保留原状态，两块都空则仍为空。这就是下文归并的单位元。实现时要避免让两个空块的最大值相减，算出 `−∞ − (−∞)`。若整行都空，分母为零，`W/S` 没有定义，须按算子对全遮蔽行的约定处理，不能从非空行的推导猜出返回值。

四行验证也不能把这份状态在四行间合并。四个 query 即使读同一批 K/V，分数也可能不同；在线性草稿的因果掩码下，首行还不能看见后三行。可复用的是搬入片上的 K/V，归约的单位仍是**同一 query 及其合法可见位置**。若原图里还要输出整张概率表，单有 `m、S、W` 无法逐项还原，就要保留相应结果或再算。

全序列或窗口内 attention 可以把片段状态写为 `(m, S, W)`：最大值、相对该最大值的指数和、以及加权 value 和。各 block 独立归约后，通过解除归一、合并 sum/max、再重归一（un-sum-renorm）组合状态；实数运算下这一合并构成 monoid，可让所有 query 的 block 状态通过 parallel scan 组织。Monoid 不提供移除旧项的减法逆元；它改变的是执行依赖与中间状态复用，不把完整 attention 的总计算量变成线性，也不保证浮点重排后的 bitwise equality。<!-- source-family:SF-2026-ARXIV-2604-23798 -->

Scan 需要额外 workspace、状态读写与数值稳定处理，短窗口或小 shape 下这些代价可能超过并行收益；窗口、精度与状态布局应作为 kernel admission 的条件。作者受限窗口实验不能推出任意序列、设备或精度都更快；收益不成立或数值检查失败时，保留普通滑动窗口/FlashAttention 路径。

把依赖改写为scan的思路也能成为编译接口，而不为每一种递推手写kernel：对已知input生成的仿射transition，先规范成可组合的状态对，再选择树形schedule，降低为共享内存、barrier与显式GPU launch。[受限编译分支](https://arxiv.org/html/2606.00601v1#S4)只实现Blelloch与局部forward子集；实数结合不保证逐步浮点轨迹相同，指数参数放大的误差也须与lowering错误分开。完整Mamba的projection/gating融合并非相同算子，不能由顺序reference的倍率宣布替代生产kernel。规范化、编译/加载、workspace、同步及数值回归全计费，稳态launch不抵全生命周期成本；非仿射/reset语义、精度或短shape不合时，保留顺序reference、已验融合kernel与原执行路径，模型状态语义仍由[Ch22](../part-02-model/22-long-context.md)拥有。<!-- source-family:SF-2026-ARXIV-2606-00601 -->

### 保留读取语义，再改变布局与工作划分

有了可合并状态，planner 才能在片上容量内选择 query/key tiles、线程拥有的轴和中间状态寿命。下面几条分支分别改变位置项的计算、向量连续轴或同步组织，不意味着彼此有直接继承关系。

前向的输出行可以由单一工作组负责，但反向的查询梯度未必沿用同样的写入分工。[FlashAttention-2 v1 §3.2、算法 2](https://arxiv.org/pdf/2307.08691v1#page=8)将不同 K/V 列块分给不同 thread block；同一 Q 行的 `dQ` 由各列块的 `dS_ij K_j` 贡献相加，该版本用跨 block 原子加完成归并。这里要单独核对 `dQ` 的更新竞争和浮点累加顺序，不能把前向省下的跨 warp 归并算到反向，也不能从论文的整段训练加速中归因出这一步的收益。这是 v1 对 `dQ` 的分工，不是对所有梯度或其他实现的要求。<!-- source-family:SF-2023-ARXIV-2307-08691 -->

相对位置项也不必为适配fused attention而先改成另一种位置语义：若score只读取token与offset关系表的投影，可先限制每组query/key真正可达的关系行，在tile内加入原分数；整块落在同一饱和offset区时，再广播共享投影。[受限结构化kernel分支](https://arxiv.org/html/2611.01182v1#S4)还将反向按query/key分配唯一写者，先按offset累积，再把复制的bucket列及table梯度固定序归并，避免逐pair争用。这个资格依赖offset映射及连续范围，非相容映射仍回atomic；identity表即使省去dense bias，投影仍可随序列平方增长。代数重组不授逐bit或全输入数值精确，低精度投影的clamp会改变极端值，须独立验输出、所有梯度及任务；投影驻留/重算、复制、两遍归并和编译调优均计费，短shape或净预算不合时保原position实现与成熟kernel，不以删除中间bias批准改模型、线性空间或整服务净加速。
<!-- source-family:SF-2026-ARXIV-2611-01182 -->

长向量机器还会让 contiguous axis 成为计划选择：若 head dimension 远短于物理 vector，沿它执行 PV 会留下空 lane；可把 score 与 running output 的 query 轴改为连续，让足够长的 query block 决定各阶段 vector length，并用每个 lane 保存一个 query 的 max/sum，沿 keys 作逐元素累积。归一域仍是每 query 的 keys，消失的是水平归约，不是 key 计算；packing、输出布局还原与浮点数值验收仍付费。长 query block 的受限实硅对照支持这条 prefill 分支，较短 block 反而可慢，单 query decode 仍宜原轴或别的分组。寄存器压力还可能使多一条 scalar-coefficient 指令比 fused vector coefficient 更快，但需单测 spill 与真实 cycles；宽度、shape 或净收益不合时保原布局、已验 polynomial 与成熟 kernel，不将单头倍率外推完整服务。 [受限机制与证据](https://arxiv.org/html/2610.29489v1)。<!-- source-family:SF-2026-ARXIV-2610-29489 -->

### 减少统计工作之前，先声明数值合同

Tile 已减少中间矩阵读写后，row-max、指数与重标本身可能暴露出来。把这些工作前置或暂缓，依赖额外的数值范围、快照和恢复条件；它们不是删除归一化责任。

减少HBM往返之后，重复的稳定化也可能成为片上执行瓶颈：TPU上的一条[受限分支](https://arxiv.org/html/2611.00444v1)先对完整有效key集合中心化，再以query与key范数界确定逐行固定shift，将shift的确定前置，从完整KV块循环中移除重复的row-max归约和累加器重标；只有该head每行都能保留非零分母、指数及value加权累加不越数值范围时才选这条路径，否则回退online softmax，尾部不满块仍作在线更新。实数softmax的平移不变性不等浮点安全：证书还依赖computed logits的保守上界和中心化row maximum的舍入下界，论文采用的margin并未证明覆盖所有输入与kernel。完整key集合均值为零，也不保证causal可见前缀的最大值非负，因此dense证书不能直接批准masked训练。前置统计、跨shard归约、失败回退及尾块都有成本，静态issue bundle减少也不等实测active cycles；受测Wan/LTX的TPU结果只支持这些配置下的数值与质量回归，不授逐bit相同或完整视频服务SLO。界、mask或目标数值执行无法核实、预处理不能摊销时，保留已验证的online路径，而不是仅因删掉重复归约就提交fastpath。<!-- source-family:SF-2026-ARXIV-2611-00444 -->

固定shift还可以不先扫描完整key集合，而让快路先执行、再检查累计归一量。[FlyWheel的受限TPU分支](https://arxiv.org/html/2611.01426v1#S3.SS1)以首个有效tile设anchor，保留每个块入口的累加状态，非负sum越过范围或变非有限时，从该快照重放失败块并重标全部旧贡献，不能沿污染状态续算或重复提交pending Value乘积。首tile可见性、Value幅度、cast与舍入余量仍是前提，实数平移恒等不签浮点无损；快路以额外快照和罕见重算换去逐fragment归约。矩阵单元的利用率又取决于layout与显式暴露的独立工作：共享右操作数可合并装载，chunk-local inverse可先算，但依赖旧state的更新仍须保序；BF16分层逆也只是数值近似。VMEM、布局/投影、guard重放、编译及完整任务回归均付费，短shape或数值/净收益失配时保原online softmax与已验GDN，不把kernel峰值批准完整Serving SLO。
<!-- source-family:SF-2026-ARXIV-2611-01426 -->

#### 非线性近似需要重新验分母与输出

向量ISA没有原生exp时，还可以只近似softmax实际消费的非正差值，而不实现完整实数域指数：先减row max，再将差值裁剪/定点化，用浮点exponent与mantissa的受限近似形成exp提案，和在线max/sum/output状态一起执行。[受限RISC-V分支](https://arxiv.org/html/2510.06834v1#S3)将极小项抬到正floor，并非删除为零；单项很小不保证很多项累计后的分母、输出与任务质量不变，位表示重解释和masked更新也不能仅凭打印伪码签正确。Head dimension超过vector length还须付分块中间状态读写，多query复用可减少K/V重复读取，却可能增加寄存器和cache压力，不能单调放大block或向量宽度。其速度来自gem5模拟，质量另测Flan-T5且有F1反退，不是同一模型/硬件上的完整质量—速度前沿。转置/packing、近似选择、全部归约/tiling及真实数值和任务回归都计费；误差、形状或净费用不合时，保精确exp、已验polynomial和成熟Attention kernel，不由标准ISA、局部cycles或近似softmax名称批准exact分布与服务加速。<!-- source-family:SF-2025-ARXIV-2510-06834 -->

对多种归一化算子，专用单元还可改为共享整数multiply-add、vector sum和局部标量状态，以指令次序分别组合LN、RMSNorm与softmax，再用分段线性近似及局部更正承担非线性。[受限MIVE分支](https://arxiv.org/html/2606.17781v1#S3)先完成整向量统计，再第二遍读取工作集归一；它复用原语，不让所有算子同时免费执行。最大值或均值变化时，已累积统计仍要重标，buffer往返、标量寄存器寿命、epsilon与中间整数范围都属于执行合同。原LN伪码覆写平方量处未闭，不能据共享数据路认证逐指令正确；28nm综合/功耗估计不是实硅服务，联合SmoothQuant与PWL的模型结果也不隔离近似单因，独立算子表不授同工艺/精度净优势。PWL制备、完整两遍读写/重标、调度与模型质量回归均付费；工作集、溢出或质量不合时保成熟专用算子、较高精度与已验kernel，不从单位面积代理或资源复用批准精确倍率、并发吞吐及端到端SLO。<!-- source-family:SF-2026-ARXIV-2606-17781 -->

非线性归一化还可从中间数值表示入手，而不只共享乘加原语：把指数相关量改成低比特log2表示，让softmax与LayerNorm的近似除法、移位和统计数据流共同适配buffer。[SOLE的受限分支](https://arxiv.org/html/2510.17189v1)减少部分非线性计算及存储，却不是任意实数上的精确恒等变换；小量/残差分布假设下的校正不保证真实逐输入无偏。表示范围、饱和/舍入、动态压缩和算子顺序应随模型与执行产物绑定，再独立验完整归一化和任务质量。RTL综合与功耗估算不等实硅，BERT/ViT局部结果也不批准大语言模型的完整服务；buffer往返、近似转换、统计/调度和全部质量回归均付费。数值范围、精度或净费用不合时，保较高精度、成熟专用算子或已验PWL分支，不由少比特与单算子倍率签发无损、通用GPU加速或生产SLO。
<!-- source-family:SF-2025-ARXIV-2510-17189 -->

### 逻辑 Mask 固定后，才规划物理执行与构建环境

Exact retile 只能改变工作分块，不能新增或删除可见 token pairs；mask 构建也必须让并发调用消费各自的 shape/device。把这两道边界先固定，后面的跳块与缓存近似才有清楚的参照。

优化attention的mask构建时，还须隔离每次调用的构建环境：临时替换共享模块的builder或offset helper，即使在finally恢复，交错退出也可能把另一调用的device/长度闭包留下，影响同时运行的原生消费者。[一个公开修订](https://github.com/ByteDance-Seed/VeOmni/commit/c84d10db668169f076c71b922b007b47e1a2f91c)改为本地组合padding/offset predicate，并显式传递shape、device与block size；编译缓存复用不再借共享函数替换，但仍须验原padding与可见token语义。其交错测试隔离了compiler启动，不能认证任意并发编译或全部硬件；局部构建、编译及回归均付费，特定CPU lowering失效还需eager回退。串行独占构建在简单环境仍可成立，无法证明隔离或语义一致时，保原已验实现、显式序列化/进程隔离，不由一份编译成功日志批准共享运行环境。<!-- source-family:SF-2026-VEOMNI-1328-C84 -->

同一 logical mask 也可能有多种物理执行计划。动态 block-sparse attention 可以在不改变允许的 token pairs 与归一域的前提下，将 blocks 直接执行、合粗后保留内部 membership mask，或拆细再组织任务；选择哪种 retile 与如何分配 work 是两层决定。若在线穷举每个 eligible kernel，得到的最短 kernel 时间可能反而增加 cold request 的准备时间，因此可以离线建立带 feature schema、硬件/profile 和数值格式版本的候选 portfolio，在线先核 layout、workspace 与 metadata 条件，再只准备一份计划。

这个分支增加离线 profiling、目录维护与输入分布覆盖成本，计划排名也不拥有语义正确性。[Tessera 的受限证据](https://arxiv.org/html/2609.25869v1)保持 logical interaction 与 softmax 域，但浮点重排只经 reference 数值检查，不保证 bitwise equality；冷请求对照不含免费的离线搜索，也不能推广为任意 mask、硬件或生产 SLO 的最优计划。条件不匹配时应选已验证的 eligible base plan，无可用计划则返回 no-plan 并交给普通路径，而不是勉强执行排名第一的 kernel；shape 少、重复负载稳定时，静态 native plan 仍更简单。
<!-- source-family:SF-2026-ARXIV-2609-25869 -->

可见规则也可以先编译结构、再在线填metadata，而不每次对全部token pairs重跑predicate。互斥且覆盖有效query的区域若各自能化为数量不随序列增长的interval，编译器可生成只计算端点的preprocess；attention kernel消费端点和full/empty/partial tile状态，复用到heads、layers与重计算。这个descriptor只执行已声明mask，不决定哪些历史该可见；forward与backward的行/列规则仍需分别核对。结构不满足编译条件、interval数增长或metadata不兼容时，原callable predicate或已验证native mask仍是回退。静态分析、descriptor构造和workspace都付费；[CompileMask的受限Blackwell对照](https://arxiv.org/html/2610.13474v1)中causal仍慢于nativeFA4，完整训练收益也小于单operator峰值，不能由表达更广推出通用更快或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-13474 -->

#### IO-aware 原理可以复用，输出合同仍须逐算子定义

减少中间矩阵也可以由输出契约推导，而不必改变数学问题。在线聚类若只需要每个 point 的最近 centroid，就不必保存全部距离：按块扫描候选，在片上维护最小距离与对应 index，最后只写 assignment。这复用 IO-aware 原理，不是近似搜索，也不是 FlashAttention 的直接后代；所有候选距离仍要计算，浮点格式、tie 与累加顺序还须单独验收。下一阶段的瓶颈可能从距离物化转到更新：将轻量 assignment 按 cluster 排序、保留 inverse index，再 gather 原始 features、片上按连续 segment 求 sum/count，能把逐 point scatter 改为较少的 segment merge，但没有取消全局 atomic 或所有争用。

[受限聚类执行对照](https://arxiv.org/html/2603.09229v1)支持这种读写路径重组，不证明任意 shape、设备或 LLM 工作负载都受益。排序、索引/workspace、gather、跨块归约、空簇与数值处理都要计费；input 超显存时还需分开核 H2D overlap，动态 shape 则另付配置与编译成本。每 iteration 更快不等收敛质量或完整服务更快，低 HBM 流量也不等 input/centroid 在所有 blocks 中只读一次。小规模、排序费用吞掉收益或数值/布局不兼容时，保留直接距离矩阵、原 scatter 或已验证库实现，分别验收 assignment、最终聚类质量与实际全链成本。<!-- source-family:SF-2026-ARXIV-2603-09229 -->

### 引入稀疏选择与缓存后，质量预算另行结算

为 attention 选稀疏块时，Query 与 Key 也未必适合同一种聚类几何：对每个固定 Query 的正缩放不改候选内积排名，可用方向相似构造 query group，Key 侧则保留幅度来控制同簇分数跨度；多阶段重聚 outlier、超容量回 dense，再以首步逐层配置和后续 center warm-start 摊销选择成本。[AdaCluster 的有限生成对照](https://arxiv.org/html/2604.18348v1)支持这种异质分组与层预算取舍，不使漏掉的概率质量重新出现，也不由排名不变推出 softmax/输出不变。分数上界与正负分解须逐项验算，不能借实现命名签发无条件 Quest 等价；cluster compactness 不是全输出误差界。聚类、中心/索引、gather 与实际稀疏 attention 全计费，部分模型的图像/主体质量明显下降，局部 kernel 倍数也不是完整视频倍率；质量、边界或摊销不成立时，增大读取集、重聚/刷新或保留 full attention，不把更少 clusters 自签无损。<!-- source-family:SF-2026-ARXIV-2604-18348 -->

稀疏预算还可与每块的数值精度联合选择，而不让所有保留tile共用一档：对便宜但尚可的块用mean virtualtile，对需要真实细节的块用低位计算，再只为proxy误差较大的块追加量化残差乘积。[受限三档分支](https://arxiv.org/html/2610.35706v1#S5.SS2)按预计误差下降是否值得新增compute决定升级；这个price约束的是近似模型中的取舍，不保证真实输出误差、固定wallclock或全局最佳。

Skip在这里不是把块完全删掉：mean key/value连同count修正进入同一online归一，已算真实块的对应virtual贡献须屏蔽以免重复；refine则补hi/lo交叉乘积但仍丢lo×lo，不因追加计算变成原BF16精确结果。聚类/刷新、统计与mass估计、量化/全部残差、索引和不均衡tile执行都计费，单fusedkernel也不取消规划成本；近dense视频的像素分与平均生成质量须分别验，不能把fidelity当语义真值。质量、proxy支持、目标GPU或净预算失配时，保较宽读取/原精度、较少或关闭近似及成熟dense Attention，不由三档、近似零误差或少tile批准所有视频无损与生产SLO。<!-- source-family:SF-2026-ARXIV-2610-35706 -->

#### 分段表示的结果必须按归一质量合并

同一attention的不同历史区间也可以使用不同物理表示，而不必让整份KV统一压缩或展开：共享前缀被多条query反复读取时，保留其展开K/V可摊销大载荷并减少每query的乘加，私有后缀则继续保低秩latent以少读HBM。[受限混合MLA路径](https://arxiv.org/html/2509.21081v1#S3)分别运行naive与absorb分支，再把兼容输出空间中的partial结果按各自softmax分母/LSE汇合；不能简单平均两个已归一输出，更不能把合法投影重结合当任意矩阵交换。前缀身份、模型/adapter、位置/mask、scale、投影与精度须相容，展开状态只有在相应prefill路径已产生时才可复用，其制备、驻留和搬运并不免费。共享不足或小batch时原absorb可能更合算，阈值应由目标hardware/shape画像决定；局部attention吞吐与多设备容量估算不能合成全请求同质量或固定百分比显存保证。两kernel、投影/LSE、分页/dispatch、通信和数值/任务/SLO回归全计费；容量、身份、数值或净费用失配时，保留已验单一absorb/naive路径，不让共享命中率自行批准更换模型语义。

<!-- source-family:SF-2025-ARXIV-2509-21081 -->

#### 缓存刷新和跳块拥有不同的省算资格

缓存刷新与验证也会改变 IO 计划。Masked diffusion 模型复用近似 KV 时，省下重复前向并不意味着省下状态写回；执行器可以将本次 Q/K/V 投影、位置变换与 cache write 在 SRAM 中融合，只把最终 KV 写回 HBM，再让 tracked 与仍 masked 的 query 读取完整 cache。若同一步还用两种 mask 视图检查候选，刷新 query 集合、视图可见性与 block 工作划分就要共同冻结，不能只优化一个静态 attention kernel。两视图必须隔离各自的可见 token，但它们仍来自同一模型，不是统计独立的验证者。

逐位置 agreement 可以决定这次保留到哪里，却不能证明答案真值、原联合采样分布或未刷新 KV 的精确性；窗口、confidence 门槛和 cache 近似共同承担质量预算。[Flash-dLLM 的必要机制与反证](https://arxiv.org/html/2609.26796v1)支持受测 masked 模型中的这一执行分支，也观察到 confidence-only 的峰值准确率略高；局部 kernel 与端到端设备配置不同，不能换算为任意设备或生产 SLO。新增验证流量、metadata 或门槛漂移使收益不成立时，全量刷新和普通 attention 继续有效，cache freshness 与采样语义仍分别由相应 owner 管理。
<!-- source-family:SF-2026-ARXIV-2609-26796 -->

执行描述还可以同时携带两种不同的省算资格：某个query块直接复用先前输出，或仍计算该query但跳过部分key块；它们不能合成同一种“不可见token”语义。一条[受限统一执行分支](https://arxiv.org/html/2509.25401v1#S3)在完整刷新步更新选择符号与缓存，后续kernel按符号选择复用、重算或跳块；若某query不需要新attention输出，其query投影可跳过，但供其他query读取的K/V不能因此一并省掉。输出投影还可把已选cached heads的线性贡献预累成bias，与新算部分归并；这要求复用操作与求和/投影确实可交换，任意逐元素非线性并不满足。符号只是执行策略，不认证被跳过的信息不重要或近似cache仍等于当前结果；刷新、压缩图/排序、符号解码、导数或bias驻留及额外kernel均计费，随机符号微基准也不包含真实选择成本。模式、投影条件或质量预算失配时，回退完整刷新、已验单一稀疏/缓存路径或dense执行，不能把局部GEMM倍率当作整条生成无损加速。

<!-- source-family:SF-2025-ARXIV-2509-25401 -->

跳块资格还可在attention扫描过程中生成，而不先为整张图算mask：用当前tile的最大score减去此前已接纳部分的log-sum-exp，得到逐项质量上界的判门信号，再以阈值决定是否继续后续softmax与Value累加。[受限的累计质量分支](https://arxiv.org/html/2606.16317v1#S3)复用在线状态，却已经支付该块的score探测，不能称整块计算或判门成本消失。逐项的小质量界也不自动限制所有跳块的总误差，实际阈值、块大小、扫描次序和Value尺度仍须绑定；它不是原dense算子的exact IO重排，更不保证最优稀疏或完整视频质量不变。布局重排、全部QK探测、判断及保留块计算、校准和完整生成回归均付费，局部稀疏率与算子倍率不代全链时延；数值、质量或净预算不合时，放宽阈值、减少跳块或回dense FlashAttention，不由累计能量名称签发无损或SLO。

<!-- source-family:SF-2026-ARXIV-2606-16317 -->

### Heterogeneous Batch Packing 必须同时守住 Attention 语义与 I/O Locality

按最长序列 padding 成矩形 batch，在长度相近、batch 稳定时拥有简单 shape 与成熟 kernel；在线 serving 的 prefill/decode 长度持续变化后，padding 会让大量线程处理无效 token，而仅把请求压平又可能破坏 causal boundary、prefix reuse 和 KV locality。一个 execution-plan 分支先由 scheduler 冻结 request membership、token range、mask 与 KV generation，再把不同长度请求组合为负载更均衡的 execution units，并让 kernel 以 padding-free layout 执行 exact attention；grouping 可以利用 prefix/I/O locality，但不能跨 request 改写可见 token。

packing 减少无效计算并改善 thread-block balance，却增加 metadata、重排、KV layout、group-search 与动态 shape 成本；长度均匀、batch 小或重排开销支配时，普通 padded/continuous batch 仍更稳妥。`arXiv:2602.06072v1` 的 exact-v1 只支持 §3 的 PackInfer grouping、lossless attention、I/O locality 与 prefill/decode integration，以及 §4.3 等作者实验，不证明任意模型、kernel、prefix 分布或 SLO 下都应使用同一 packing policy。

<!-- source-family:SF-2026-ARXIV-2602-06072 -->

## 输出选择：完整扫描、候选提议与最终验证

模型执行中的选择有不同位置：输出 head 从词表选 token，稀疏 Attention 的 indexer 从历史位置选读取集合。二者都可能受完整扫描、排序和状态读写限制，可以改变驻留与物化，也可以主动近似候选；但完整词表分布、exact Top-K 与近似读取各有合同，不能因共用检索/阈值接口就视为相同语义。

### Output Projection 也有精确与近似两条执行路径

标准输出层计算全部 vocabulary logits，再执行 Top-K/Top-P；它在 batch 足够大、GPU GEMM 高效或任务要求完整分布时最简单，也保留精确采样语义。小模型保留十万级多语言词表、且交互式 decode 的 batch 很小时，输出矩阵却可能从“普通尾层”变成 memory-bandwidth critical path。此时可以把 `hidden state × token embedding` 的最大内积选择改写成近似 MIPS：静态索引只召回少量候选 token，再由既有 logit processor 消费稀疏结果。

该分支用近似检索误差、非连续访存和额外索引内存换掉全词表扫描；索引参数与模型 revision 必须共同版本化，并以真实 token states 检查 Top-K recall 与生成质量。batch 变大后，连续 GEMM 的复用会重新胜过图遍历；量化、GPU 索引和完整 softmax 需求也会移动交叉点。`arXiv:2608.27460v1` 只在 CPU FP32、batch 1 为主的 Gemma/Llama/Qwen 小模型上证明这一受限 operating point，且使用 LLM judge 检查生成质量；它不证明近似 head 保持原分布、适合高吞吐 GPU serving，或 82% 的端到端提升可迁移。

<!-- source-family:SF-2026-ARXIV-2608-27460 -->

不减少词表也可改变复用的时间尺度：串行draft head在每步推进小state，却反复读取同一大projection，可将固定vocabulary row-shard交给常驻CTA跨完整walk持有，再依次完成局部打分、全词表选token与state commit。[受限GPU分支](https://arxiv.org/html/2611.00506v1#S3)把weight lifetime与串行依赖共同编排；whole-walk fusion本身仍可能每步重读，全部或部分驻留又与batch workspace、量化误差及跨CTA gather争资源，所有等待者同时可运行及发布/获取顺序须另证，不能把观测到的联合relaxed load当可移植内存保证。每轮验证必须消费实际采用的proposal分布，近零acceptance差不证明proposal逐token相同或完整采样已认证；加载/转换、同步、全部draft与target验证和质量回归都计费，驻留、ordering或净收益失配时保原graph/逐步head与成熟kernel，不由局部head倍率批准完整请求SLO。

<!-- source-family:SF-2026-ARXIV-2611-00506 -->

完整词表扫描也不等于跨精度决定相同：greedy 只排除采样随机性，前两名 logit 的差距很小时，数值扰动仍可能交换 argmax。一个受限执行分支先按原 precision plan 计算 top-two margin，再只对低 margin 的 step 以 FP32 重算输出 head；触发条件与修复范围必须分别版本化。它不改变第 20 章的 argmax/tie 语义，也不保证高 margin 就正确；将低精度存储的权重 cast 成 FP32 只能改变后续算术，不能恢复已经截断的值。

局部保护用额外 head 计算和临时缓冲换逐例一致性，但扩大到 RMSNorm 或更多 body 运算并不单调改善结果，margin gate 仍是经验启发而非安全证书。[受限实验证据](https://arxiv.org/pdf/2609.26621v1)以 A10G、TinyLlama、greedy 短生成为主，较大 batch 与全流程 FP8 的修复有限，实测 peak memory 也有增加；它不证明 hidden 相同与输出决定相同互为必要充分条件，更不证明任意模型或硬件的重放等价。触发成本过高、任务回归失败或误差已来自 body 时，应保留完整既定 precision plan，或从原始权重构建更高精度 artifact 后重新验收，而非继续扩大未经验证的保护范围。<!-- source-family:SF-2026-ARXIV-2609-26621 -->

输出 head 还有不改变标准 softmax 分布的表示自由度：把每行权重都减去同一向量，只会从全部 logits 减去相同标量。实数算术下分布相同，有限精度下要复验舍入，量化后却可能因为网格不与这个变换交换而有不同误差；因此可在冻结校准集上沿 row-mean 方向搜索公共平移，以输出分布偏差而非仅 weight MSE 选择 artifact。候选包含零平移，只保证该 validation 目标不会因网格搜索而变差，不保证未见输入或其他量化器的最优性。

这一恒等式要求公共量真正进入 softmax：tanh softcap 等前置非线性会破坏它，必须在非线性前用额外 dot/broadcast 还原相应公共量，再独立验收量化误差与成本。Tied embedding 若为保持输入表而另存量化输出 head，整模型驻留内存反而可能增加；作者 Phi/A10G 的 packed-head 局部计时也不能替其他模型的修正路径宣称免费。分布漂移、格式切换或任务回归失败时，保留原 head／更高精度并重新校准；不能以公共平移等价证明量化分布等价。[原文 §2–5／Appendix B](https://arxiv.org/html/2609.31291v1) <!-- source-family:SF-2026-ARXIV-2609-31291 -->

### Exact Top-K 可以复用时间相关性，但必须保留验证权

每个 decode step 从头扫描并排序全部候选，是最稳妥的 exact Top-K；context 很长且稀疏 attention 的 indexer 已经足够快时，这个选择阶段本身会进入 critical path。相邻 decode step 的重要位置常有相关性，因此上一轮 Top-K 可以成为 proposal，但不能直接成为下一轮答案。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-22312:start -->
举个例子，要求前两名，暂存区最多装三个候选。沿用上一轮的猜测，在本轮全体分数上数出有四项达标，暂存区会装不下；提高阈值后只有一项达标，又会漏掉第二名。只有达标数介于二和三之间，才能把全部达标项收进来再精排。若第二名附近大量同分，单靠分数阈值可能直接从四项跳到一项，此时还要遵循原本的同分规则，不能截取最先到达的三个。

这条受限路径保存上一轮 Top-K 与预索引统计，用少量全局计数逐步缩小阈值范围。找到容纳真实 Top-K、且候选数不超过容量上限的阈值后，先收集并验证候选，再在 shared memory 内 refine 到恰好 K 个。阈值搜索不能满足容量条件时走显式回退，而非把一次验证失败当作正常 refine 路径。Temporal state 只拥有猜测，exact selection 仍拥有提交权；收益来自跳过不必要的全量排序，代价是 previous Top-K 与 scratch 的 HBM 状态、约 60 KB/CTA 的 shared-memory footprint，以及 single-CTA 设计对并行度的约束。Short context、large batch、低时间相关输入和跨 GPU 路径尚未得到同等验证，可能使额外统计与 pass 反而占主导。

相关性不足、索引失效、SMEM/occupancy 不合适或硬件/shape 不匹配时应回退常规 exact Top-K。作者结果绑定 NVIDIA Blackwell、披露的 sparse-attention decode workload 和 1–2 pass 实现，不证明其他 accelerator、prefill、cross-GPU 或生产 SLO 获得同样收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-22312:end -->

前一块的热门位置还可以只用来选样本。[LiteTopK 的分箱方法](https://arxiv.org/html/2607.11976v1)在当前查询下重新给样本打分。假设要选最大的两项，样本分数为 8、5、1，全集的第二名至少有 5 分。因此可用 5 所在箱的下边界过滤，不能用上边界，更不能直接拿上一块的分数当门槛。扫描中按累计计数提高门槛，结束后保留更高箱的全部候选，再在边界箱内选足。省掉的是部分候选的写回，不是全体评分。分箱不细或分数集中在同一箱时节省会缩小；当前样本必须属于有效候选，未覆盖的分数、并列、计数和缓冲容量都要验证，否则回到完整选择。这里的精确性只相对于给定的索引分数。<!-- source-family:SF-2026-ARXIV-2607-11976 -->

候选来自可度量坐标时，Top-K还可先用少数轴的空间分箱定位，再在逐步扩大的单元中计算全维距离，而不物化全点对距离表。每个graph的row boundary须保留，只有未访问区域在原度量下的下界已经大于当前第K近距离，才可宣告该次邻居集合完备；有限候选数、方向mask、并列与数值边界也属于选择合同。[受限低维图构建分支](https://arxiv.org/html/2511.10442v1#S3)展示了这条索引—精算分工，不使少数坐标自动保持所有邻域，也不让原伪码取得任意输入的exact保证。被选距离可向坐标反传，不等离散邻居index处处可微或换图后仍可复用原backward状态。分箱、排序、搜索、索引/距离驻留和完整模型回归均付费，维数/密度/批边界与K改变后需重测；低维局部kernel快不证明learned-latent训练或Serving端到端更快。下界、图边界或净质量预算不合时，保全维bruteforce、已验近邻backend与显式精度/recall要求，不由距离梯度或局部倍率批准无损动态图和通用SLO。

<!-- source-family:SF-2025-ARXIV-2511-10442 -->

训练中的context parallelism不一定能借用邻近query已选出的keys：这些query可能正在别的GPU同时执行。可改用当前query自身context的strided sample提出乐观阈值，在完整评分scan中只写越阈值的候选；不足k或buffer溢出的query单独在GPU上全量重做，失败过多才整组回退。这样省去的是完整score table的HBM物化，不是首次前向的全context评分。候选atomic写入的顺序也不能决定训练结果：并列边界先按位置选足，再对留下的k项固定score/位置次序，才让后续浮点归约具有确定输入顺序。阈值可乐观，最终exact top-k的资格依赖完整scan、失败检测、恢复及明确tie规则，而不是经验上少失败。

已完成forward的选择又能成为反向重算状态，但权限不同于下一步query的proposal。若hard top-k不求导、indexer的target与输入detach，且辅助loss只在已选项上求导，可保存forward indices，只在重算时gather这些位置、重新求k个scores，不必再次为全部L个keys评分。[受限实现与训练对照](https://arxiv.org/html/2610.32057v1)支持这条index-replay分支；它不涵盖对未选项求loss、可微选择或更换输入/参数后的复用，也不自动认证另一种“只存scalar scores就零重算”的梯度状态完整。保留/搬回indices、候选buffer、空launch/失败fallback、CP通信和质量回归均计费，CP overlap还须等真实consumer前数据就绪。受测完整step加速来自选择、重算和实现组合，不是所有任务质量、完整训练time-to-quality或服务SLO保证；状态/目标不满足或恢复成本失配时，保留原exact selector与完整activation recomputation。<!-- source-family:SF-2026-ARXIV-2610-32057 -->

另一种复用沿模型层而非token时间发生：对同一个decode token，让当前full层的Attention消费前一full层已生成的selection，同时在第二stream计算当前indexer，供后续消费者使用。一条[受限DSA执行分支](https://arxiv.org/html/2611.03768v1#S3)把scan/top-k与Attention、投影和FFN重叠；首次full层仍须串行，输入与selection buffer也须保活到真实consumer join。这与跳过若干indexer后沿层复制的retention是独立两轴，可组合但不等省掉全部索引。给定输入上indexer仍用原kernel，不表示改用另一层support后整模型函数保持。

这条路径改变了选择语义，须独立验质量，并保prefill的已验自身indexer路径；不能将decode复用直接扩到context编码。作者的蒸馏消费者描述尚有不一致，不据此补精确训练配方；轻retention下蒸馏可退步，统计区间跨零也不认证等价。B1长context的overlap收益不等满batch收益，HBM饱和时余量消失，融合在另一模型或较大batch还会更慢。全部indexer状态/stream依赖、候选训练、完整prefill/decode与独立长程回归都计费；support、实现或净质量预算不合时，保同层串行indexer、较保守retention与原精确选择，不由跨层相似、原top-k内核或一次吞吐提升批准无损复用和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-03768 -->

#### 放弃精确排名或更换 Normalizer 时，重新申请质量许可

当稀疏attention的精确排名不是最终合同、而选择器本身已成为瓶颈时，可以用低比特Q/K近似打分，再由score histogram寻找覆盖目标预算的阈值，最后在原始K/V上计算被选集合内的attention。它与前面的exact Top-K是不同分支：threshold bucket中的并列项可能使实际集合超过K；选中项计算精确也不证明漏掉的项无影响，选择、gather及数据供给必须共同预算。

低比特格式、heavy-channel处理和阈值预算应绑定模型/shape，并用完整输出质量验收；质量或供给成本不合算时回退exact selector或dense attention。受限RTL、综合与FPGA功耗证据不等于流片或Serving端到端测量，设计点的稀疏率也不能与另一质量协议混算；作者局部任务存在质量反退，不能称近似选择普遍无损。 [原文必要机制与限制](https://arxiv.org/html/2604.24820v1)。
<!-- source-family:SF-2026-ARXIV-2604-24820 -->

稀疏性也可以来自替换 Attention 的归一化算子，而非在 softmax 前近似选 Top-k。采用 entmax 的模型需要求一个使输出权重和为一的阈值；一个执行分支先流式求行最大值，再将有效 scores 的左端点分箱计数保存在 SRAM，用小直方图提出初始阈值，随后回到原 scores 做带区间回退的 refinement。最后产生非零 block mask，用于跳过输出乘法中的零块，并复用到反向梯度遍历。这里改变了模型算子及求根路径，不是原 softmax 的精确 drop-in，也不是只要选择集合内计算精确就保持原模型质量。<!-- source-family:SF-2026-ARXIV-2604-15180 -->

[AdaSplash-2 的有限机制与对照](https://arxiv.org/html/2604.15180v1)仍支付多遍 key 读取、分箱、refinement 与 mask；64-bit、8-bin 的默认计数容量只有16,320个 keys，更长输入需要 flush。左端点近似的严格误差小于 bin width、两根都在单位区间的强称有单活跃项反例，不能据此发布完整数值安全保证；更弱非严格界也不免除实际归一化与质量验收。单 A6000、BF16 的高稀疏 forward/backward 优势不等于低稀疏 forward、更换位置编码后的模型质量或完整 serving 都更好；所测1B模型的 RoPE 配置仍有反退，推理又使用 materialized logits 路径。只有算子质量、计数容量、稀疏率与总费用都合格时才采用该分支，否则保留原 normalizer、常规求根与 dense kernel，不从训练算子加速批准服务 SLO。

## 当执行介质改变，重新结算通信与转换成本

上面以 GPU 的 tile、片上缓冲和数值路径解释执行计划；换成多 tile 或模拟存内计算后，问题仍是同一条数据依赖如何落地，但昂贵操作会从 HBM 往返转向片上 collective、写入或数模转换。以下是条件不同的替代分支，不是 TensorRT-LLM 的硬件支持清单，也不能用模拟峰值替代真实请求验收。

### 片上协作扩大可复用容量，也扩大通信责任

这个 IO-aware 原则在 tile-based accelerator 上会出现另一条分支。每个 tile 独立做 FlashAttention，最容易保持 head 隔离、无需 tile 间同步，但可复用的块仍受单 tile scratchpad 限制；若多个 tiles 协作保存更大的 attention block，HBM 往返可减少，代价是 Q/K/V multicast、Softmax row-max/sum reduction 和 tile 间同步进入关键路径。只有 NoC fabric 真能以低成本提供这些 collective，且每 tile 的矩阵切片仍足够大时，“以片上通信换片外 IO”才可能获益；软件多跳复制可能比原独立 tile 路径更慢。<!-- source-family:SF-2026-ARXIV-2604-02110 -->

Execution planner 因而应先按 MHA/GQA/MLA 的 score shape、序列长度、tile SRAM、matrix occupancy 与 fabric 能力选择 block/group，再决定异步 overlap；不能单调增大 group 来追求最少 HBM bytes。短序列过度分组会使每 tile 工作切片过小、矩阵单元闲置，跨 die Expert Parallel 还可能让通信重新成为端到端瓶颈。当前证据来自作者用 RTL 校准的模拟 tile/wafer-scale 系统和指定模型、精度、batch、拓扑的对照，不是商品芯片或生产尾延迟实测；没有 fabric collective、shape 太短或片上争用不可控时，独立 tile / GPU FlashAttention 仍是正确分支。<!-- source-family:SF-2026-ARXIV-2604-02110 -->

多core固定dataflow加速器还须把并行分区与存储粒度一起选，而不是移植GPU默认TP：M/N与K切分分别改变gather/reduce流量，core placement、NoC握手和matrix tile大小又影响可重叠带宽。KV在SRAM细block与HBM按request最大长度预留是不同容量合同，spill也仍付搬运/空闲费用。[NpuSim的受限设计空间](https://arxiv.org/html/2510.05632v1#S4)用shape-aware计算模型与分层memory/调度模型比较这些选择，但局部实机校准不认证全模式逐cycle精确或生产SLO。P/D共享配置与分离可各有收益，decode吞吐改善仍可伴更差TBT，更多SRAM或更宽HBM也不保证继续提速。仿真校准/搜索、全部buffer/迁移/同步和同质量真实硬件回归都计费；误差、资源竞争或净收益不可靠时，保实测已验布局、原独立/分阶段计划与明确Unknown，不由模拟倍率、面积估算或最少通信bytes批准芯片实现和LLM服务保证。

<!-- source-family:SF-2025-ARXIV-2510-05632 -->

降低片外 IO 后，继续融合不一定继续提速。对分层 tile accelerator，应分别计算 shim/片外、共享片上 memory 和 compute-tile local memory 的流量与 operational intensity，再对照指令组合实际可达的 compute ceiling，而不只用硬件峰值画一条 roofline。Attention score 从 DDR 经 shared memory 移到 tile-local，会改变 staged 与 fused 方案的状态所有权；Q/K 共用 DMA 路径、V 的独立路径、broadcast 与 cascade summary 都须能按真实布局工作，不能仅以 score bytes 最少决定 fusion。

两代 XDNA 的受限案例说明停止条件也由该层级决定：staged 已 compute-bound 时，更深 fusion 收益很小；ridge 更高的设备则可能仍需把 score 留在 tile-local。编译、buffering 与同步共同变化，不能将跨代差异全部归于 fusion；attention 总时间包含 dispatch 和 softmax，GEMM FLOPs 分子也不是全部计算量。BF16 输入与内部 cast、随机输入方差下的数值误差都要独立核对，相关性不证明任务质量无损；warm-up 后取 minimum 不是 tail latency 或生产 SLO。通信可行性、数值预算或收益不成立时，保留已验收 staged kernel、独立 tiles 或 GPU FlashAttention，而不继续为最少 IO 付出更高控制成本。 [必要机制与反证](https://arxiv.org/html/2609.21264v1)。<!-- source-family:SF-2026-ARXIV-2609-21264 -->

片上计算的驻留选择还取决于写入代价，而不只是HBM bytes。CIM写权重或转置昂贵时，KV-stationary和Q/O-stationary会以不同方式支付多query重载、KV stream、partial sum与转置；应按真实memory-write与通信代价选择，而非认为固定KV永远是最优驻留。已有row-max/Softmax数据流原则仍保留，不因换硬件重复推导。

模拟CIM中的INT8矩阵计算仍可能由FP16特殊函数单元完成归一，不能称整条attention全整数。受限28nm模拟/综合不是硅片，macro指标与整系统指标不能直接公平比较，缺少任务质量消融也不允许保证无损；写/流成本或质量优势未立时，KV-stationary、数字执行及GPU FlashAttention继续成立。 [原文必要机制与限制](https://arxiv.org/html/2604.25317v1)。
<!-- source-family:SF-2026-ARXIV-2604-25317 -->

### 静态权重与动态运算必须保留不同寿命

固定模型、短非自回归序列还提供另一种驻留边界：投影与 FFN 的静态权重长期留在模拟阵列，QK、Softmax/SV 与归一等动态运算交给数字路径，使一次输入沿各层物理 pipeline 流动，而不把全部 attention 都写进模拟存储。[MXFormer 的受限设计](https://arxiv.org/html/2602.12480v1)在投影到 attention 的交接保留 full-sequence double buffer，其余多按 token 流动；吞吐因而受线性静态路径与二次 attention 路径的较慢者限制，序列改变会移动平衡点。有限共享 exponent/mirror 范围又需离线校准和 underflow 的第二 pass，扩大可表示范围以模拟吞吐与效率减半为代价；原 MXFP4 reference 已经 QAT，不因无需 hardware-specific retrain 就称无需量化适配。这里的 RTL/器件及 macro 建模、解析稳态和受限 ViT/BERT 质量不是整芯片实硅或长变长 LLM decode 的验收，外部 activation I/O、model reload、队列与尾延迟仍应计费。模型不固定、sequence buffer/校准支持失配或质量成本回归时，保留原数字驻留、普通低比特/GPU 执行，不由片上静态权重推断全系统无 I/O。<!-- source-family:SF-2026-ARXIV-2602-12480 -->

### 转换器共享改变了真正可并行的单位

阵列内的复用还可以共享数模转换的外围，而不只让权重常驻：同一输入值广播到一行、同一权重值驱动一列，在各单元沿时间依次乘积并积累电荷，再交ADC读回。[受限OEN提案](https://arxiv.org/pdf/2511.04136v1)把转换器的一次驱动摊给多个同时消费同operand的单元；高阻负载、驱动/settling及足够行列利用是条件，归约时间、双极子周期和读回并没有消失。Current-steering DAC在所模拟负载下的摊销，也不能外推为任意转换器或小token批同样省电；低占用和负载扩张可能吃掉共享收益。其大矩阵吞吐是电路/系统估算，省略部分动态attention/非MAC与HBM芯片边界，T4比较规格又不一致，不作完整LLM实芯或decode净速证据；ViT的量化/独立噪声适配也不认证语言模型及FP outlier补路已被纯INT8覆盖。实际operand复用、驱动负载、时间累积/读回和全部memory/数字补路须共同测量，连同器件校准、适配与独立数值质量计费；共享、噪声或总预算不合时，保较小经核阵列、数字驻留与通用GPU路径，不由更多并行单元或峰TOPS/W批准部署能效。

<!-- source-family:SF-2025-ARXIV-2511-04136 -->

共享外围还会改变“并行”的物理单位：多列共用一个ADC并经MUX轮流读回时，逻辑上同时完成模拟乘加，不等于这些列能同时输出。[Hemlet的受限GLP分支](https://arxiv.org/html/2511.15397v1#S4)把相同shape、执行上不同时活跃的多个线性层列交错放进同一ADC group，使当前层的列分散到更多可独立读回的group。这里复用的是互斥层对转换器的时间，而不是让有依赖的层同时计算；FFN分块、输入/输出重组、group容量与实际schedule仍须满足同一映射条件，填不满或无法合法组合的部分保留普通逐层映射。它因此不同于只广播同operand，也不能从阵列列数推理想吞吐。

更多group活跃还可能让一个层跨越更多chiplets，减少单子阵列输入复用并增加NoP源/目的、缓冲和供数费用。原ViT模拟的GLP独立对照在小chiplet、低带宽时反而更慢，并增加能量；局部ADC执行更快不自动给出整系统加速。原证据来自固定INT8短序列、权重全驻留与器件/互连建模，精度校准只覆盖受测条件，不是实芯或变长LLM服务；完整Hemlet的数据流收益也不能全归GLP。映射/容量配置、量化校准、权重装载、所有转换/输入复制与跨片通信及质量回归均计费；互斥性、数值或全系统预算不合时，保逐层映射、较少跨片分散或已验数字/GPU路径，不用局部利用率签发通用TOPS/W、无损或尾SLO。
<!-- source-family:SF-2025-ARXIV-2511-15397 -->

读回还可直接形成非线性，而不先把所有模拟结果转成线性数字值再交特殊函数单元：用activation的逆曲线配置ADC参考/ramp，或用PWM与multi-cell组合量化，使同一读口承接不同位宽的非线性输出。[一项受限NLIM-ACIM设计](https://arxiv.org/html/2512.06362v1)还以signed输入、ternary cell和供电/读字线条件消费多bit权重；它改变转换函数和cell/cycle预算，不让bitcell面积或峰TOPS/W代完整网络。位宽、动态范围、offset/温漂校准与训练噪声模型须共同绑定，PWM较少cells可换更多周期，实测macro、MC/SPICE与综合补齐的系统必须分账。其五chip LSTM实验仍依赖片外MFCC等路径，非线性INL也并非全部小于1LSB；不同权重/ADC精度的accuracy和能效不是同一工作点，更不能外推长序列LLM。参考/标定、PWM/读回、数字补路、IO和全部QAT/硬件误差适配及独立质量回归都付费。传递函数、温漂、支持或总预算失配时，保较高精度、已验线性ADC加数字activation与普通GPU路径，不由局部macro实测或归一1bit估算批准全片能效、全非线性精确和服务SLO。
<!-- source-family:SF-2025-ARXIV-2512-06362 -->

若数字路径不是专用特殊函数单元，而是通用 Boolean 存内运算阵列，模拟/数字交接还必须约束一条矩阵运算的中间状态：partial products 可边传输边 shift，但相加要等待传输完成，ADC 产率须匹配数字阵列的 row-write 速率；arbiter 不让较新的数字指令穿插正在进行的 MVM reduction，pipeline-reserve 防止临时 buffer 覆盖仍存活的寄存器。这样才可能用可编程数字路径承接动态 attention，而不是反复把动态矩阵写回模拟阵列；转置、shift/add、调度与中间驻留仍需付费。[受限模拟架构](https://arxiv.org/html/2602.16075v1)的 encoder 实验中，non-MVM 仍占执行时间的 71%，不能把灵活性等同专用 SFU 效率，更不能外推 GPU 自回归 decode；器件噪声只部分建模，完整可靠性尚待芯片测量。输入长度、数值质量或交接速率不匹配时，专用 SFU、普通数字驻留与 GPU 路径仍应保留。<!-- source-family:SF-2026-ARXIV-2602-16075 -->

### 保活、器件映射与写入权限也是执行状态

静态权重和动态状态的分工还应进入电源计划，而不只决定在哪里做乘法：当每层权重已留在非易失阵列、请求按层顺序执行时，可只激活当前层的计算cluster，让其他层的运算单元休眠；但下一步仍要读取的历史KV留在易失scratchpad中，不能随权重一起断电。[受限分层保活分支](https://arxiv.org/html/2511.04036v1#S2.SS5)正是关闭非当前cluster的其他macro而保持全部scratchpad活跃，并非只给一个层的全部状态供电。执行计划因而须分别绑定权重驻留、活跃算子、各层KV的有效性与保活条件，另计转层供数、唤醒和完整请求费用；若每个新增休眠cluster仍有固定正保活功率，减少活跃计算比例也不能推出总功耗次线性。该设计的RTL/存储与数学混合建模不替实芯测量，单请求串行层/batch1的局部节省也不覆盖多请求pipeline同时活跃多层；同一权重仍在不证明KV未失或唤醒及时。驻留容量、保活/唤醒或数值条件不能满足时，保较少休眠、普通数字驻留与已验证的GPU执行，不由模拟token/J或更多sleep比例批准完整模型能效和服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-04036 -->

模拟阵列中的数值身份还要包含权重到conductance的映射，而不只保存最终差值：两cell以差分编码同一权重时，可以共同提高两边conductance而保持差值不变；若cell方差随conductance下降且两边独立，这会降低pair噪声，却不证明能耗更低。[受限器件模型与适配](https://arxiv.org/html/2606.17471v1#S3.SS3)据此选择一边到Gmax的映射，并让weight-range到噪声的校准进入训练目标，不能把它当通用L2或数字量化的同一个误差。原文主附录的signed/absolute记号未完全一致，零附近丢常数的近似也非全域精确，完整配方仍须实现核验；一般激活还需各输入二阶矩和相关性，而不是只加总weightvariance。器件/retention校准、非线性前向、适配与完整质量/能耗回归均付费；所测模型/时间的模拟噪声结果不替实芯片或ServingSLO。器件、输入或范围失配时，重校准并保原数字执行/较高精度路径，不让同权重差值或较高nominalaccuracy自签真实鲁棒性。<!-- source-family:SF-2026-ARXIV-2606-17471 -->

同一差分表示还必须保存哪些cell允许被写，而不只保存读回差值。若两cell都在同一电导范围内，以相反SET/RESET脉冲更新能扩大差值支持；将一侧固定在范围中点、只写另一侧，可减少写事件，却仍需两cell驻留和差分读出。[受限模拟分支](https://arxiv.org/pdf/2511.03858v1)展示这种写策略；由其表示直接可得，固定中点会使可达差值跨度减半，在线性且未饱和的同单cell步长下，单侧与双侧反向写的weight步长也不同，不能称删除冗余而保持同一训练动态。电导范围、固定点、P/D曲线与脉冲映射、缩放和允许写入的mask应共同版本化，再验完整任务质量/饱和与总成本。原证据只在小型MNIST网络模拟，已有小幅质量下降，能耗只估读写Joule项且下一层read另有近似，不采其NLI阈值、完整更新recipe或全系统节能；少一半写脉冲更不等少一半训练电量。器件校准、梯度/符号产生、数模转换与放大/控制、全部读写和质量回归都计费；范围、有效步长或净收益失配时，保双侧更新、重校准后的更宽映射或原数字训练路径，不由同差值/少写批准原模型无损或部署能效。

<!-- source-family:SF-2025-ARXIV-2511-03858 -->

## 量化为什么不自动带来加速

FP8、FP4、INT8、INT4 这类低精度路径的系统目标，是降低权重、activation 或 cache 的存储和带宽压力，并提高硬件 tensor core 的有效吞吐。

还是那份 `8×4` 的投影权重。若用 BF16，32 个值共 64 B；若用 INT4，每 8 个值共用一个 2 B 的尺度，紧密打包且没有别的字段，就是 `16+4×2=24 B`。只看权重少了 40 B。若单独解包成完整 BF16 临时矩阵再交给原内核，还要写出 64 B、再读 64 B；这是接口上的新增读写，落到哪一级缓存要测。若只在乘法前按块解包，则用转换指令和片上空间换掉这份临时矩阵。两种计划可解出同样的值，却有不同的流量；接下来先看这些值和原值差在哪里。

### 先定义低比特表示，再讨论 Kernel

最简单的起点是均匀整数网格。令 `x` 为原始实数，`s > 0` 为 scale，整数 `z` 为实数零对应的 zero-point，`q_min/q_max` 为编码范围；量化 Q 和反量化 DQ 可以写成：

```text
q = clip(round(x / s) + z, q_min, q_max)
x_hat = s * (q - z)
```

`round` 的规则也是格式契约，例如 nearest-even；DQ 得到的是网格上的近似值 `x_hat`，不是恢复原始 `x`。未发生 clipping 时，理想实数算术下的最近舍入误差不超过 `s/2`；超出范围后还会叠加饱和误差，不能继续用这一界保证质量。对称方案通常取 `z=0`，非对称方案允许偏移网格，以覆盖偏向一侧的分布；偏移也会增加 metadata 或算术处理。这里是通用 affine integer quantization，[ONNX QuantizeLinear](https://onnx.ai/onnx/operators/onnx__QuantizeLinear.html)给出对应接口；不能据此推断每个 backend 都支持任意 zero-point。TensorRT 的[量化方案](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/quantized-types-schemes.html)采用对称路径，FP8/FP4 则舍入到各自非均匀浮点可表示值，不能直接套用整数网格的固定步长误差界。

编码中缓存的派生字段还应以实际存下来的值为参照，而不是混用舍入前的中间量。例如block同时存量化整数、FP16 scale与供affine点积使用的sum时，先用未舍入scale求sum、再将scale舍入存储，可能使两份解码值相同的block携带不同sum。[一条可组合codec分支](https://arxiv.org/html/2611.17526v1#S6.SS3)将scale先落到存储格式，再从stored scale与整数派生sum，并把“解码再编码保持编码”作为可选一致性检查；这项law与误差界独立，恒零codec也能满足，失败也不自动表示推理质量变坏或原格式违反其承诺。派生公式、各次舍入、字段消费位置与允许输入域须共同绑定，换layout/排程不能无条件沿用数值或bit级等价；符号匹配、范围分析与测试各有信任前提，用户声明的bound仍要核验。编码制备、元数据读写与目标kernel回归均付费，契约或兼容性不明时，保原格式与独立解码/点积对照，不由一次round-trip通过批准准确率、任意重排或服务加速。<!-- source-family:SF-2026-ARXIV-2611-17526 -->

一个手算例子是用 INT4 编码 `[-1, -0.2, 0.2, 1]`，取 `s=1/7`、`z=0` 和编码范围 `[-8, 7]`：整数码为 `[-7, -1, 1, 7]`，重构为 `[-1, -1/7, 1/7, 1]`。若同组再出现 `100`，仅按最大绝对值扩大 scale，会让原来这些小值都舍入为零；主动裁剪大值又会增加它自身的误差。这正是 calibration 要在范围、分辨率与实际输出质量之间选择，而不是只寻找最小文件的原因。

如果换成零附近刻度更密的非均匀码本，不能直接照搬整数网格的整体平移：零附近那片密集刻度也会跟着移动。正负范围相近时，共用一个尺度简单且容易被现有内核消费；同组两侧范围差别大时，[AFPQ](https://arxiv.org/html/2311.01792v1#S3)在同一码本的两侧各用一个尺度，重构时按符号选择，零仍映射为零。它比单尺度 FP 多一个字段；只有字段大小和存储布局相当，才可与带 scale 和 zero-point 的整数格式按同一元数据成本比较。论文对照中，同组设置的 LLaMA2-70B 在 perplexity 略降时 MMLU 仍可退步，另一个单卡短负载中分侧 NF4 也慢于共用尺度的 NF4。部署要分别验任务质量、实际字节、解包和完整请求成本；后端不支持或净收益不够时，保留已验的共用尺度、整数格式或较高精度，不能把码本更贴合直接当作原生低位算术或提速。<!-- source-family:SF-2023-ARXIV-2311-01792 -->

### 粒度与校准决定谁共享同一份误差预算

Per-tensor 用一个 scale 覆盖整块张量，接口最简单；per-channel 沿指定轴使用不同 scale，避免幅度大的通道拖累所有通道；group/block-wise 再把轴上的元素分成更小的共享组。粒度越细，通常越容易贴近局部分布，却需要更多 scale、可能的 zero-point、解包和 kernel 索引。轴、group size 与物理 layout 必须一同约定，不能把同为“4-bit”的 artifact 直接互换。若每组 `g` 个 `b`-bit 值另存 `m` bits metadata，忽略 padding 时每值实际成本为 `b + m/g` bits；例如每 128 个 4-bit 值保存一个 FP16 scale，是 `4.125` bits/value，而非恰好 4 bits。这只是容量算式，不是吞吐结论。

相邻通道不一定具有相近范围，直接按连续下标分组可能让单个大范围通道用掉整组的大部分刻度。[RPTQ](https://arxiv.org/html/2304.01089v1#S4)先按校准的激活通道范围聚类，再让 LayerNorm 按这个次序写出，后继线性按同一置换读取对应的权重轴。Q/K 的对应坐标必须一致才能保持未量化点积；残差两支要在同一坐标系相加，不能一路先换序就直接并回。只有生产者和消费者都支持该布局，才可能省去独立重排；校准人口、分组、尺度和零点、物理布局及额外 workspace 都要一同验收。OPT 的低位 KV 与全激活量化是不同路径，不能把一个工作点移作通用低位执行或服务净加速；布局、误差或净费用不合时，保普通连续分组或较高精度。<!-- source-family:SF-2023-ARXIV-2304-01089 -->

若只有少数权重拉宽了普通组的范围，可以给这些例外用另一套量化参数，两组仍可保持相同的值位宽；代价是把例外的位置一并保存。位置按行排序后，可以编码相邻下标的差值而不是每个绝对下标，差值超出单码范围才付续码成本。有效位宽要把值码、量化参数或码本、位置码和布局对齐一起算；长间隔、层间分布不同或后端解码成本高，都可能吃掉这笔节省。[ICQuant v1 §3～4](https://arxiv.org/html/2505.00850v1#S3)检验的是压缩与模型质量，不能据此断言 kernel 加速。例外不稀疏或需要规则步幅的执行路径时，普通分组仍是合理选择。<!-- source-family:SF-2025-ARXIV-2505-00850 -->

位置之外，还要选例外的**保护单位**。对 `y = Wx`，若误差集中于零散权重，保留逐元素高精度校正能少存值，却需要在运行时解读不规则索引；若误差集中于少数输入通道，则可整列保护。[SpQR](https://arxiv.org/html/2306.03078v1#S4.SS2) 展示了第一条路径；[OWQ](https://arxiv.org/html/2306.02272v1#S5.SS4) 保留完整低位矩阵，将敏感输入列置零，再用对应的 `x_j` 走单独的 FP16 分支，也一并保护该列中原本不敏感的权重。两者的 A100 试验分别测完整生成步和局部 kernel，不能直接排名；SpQR 同格式换成通用稀疏 kernel 时还可慢于 FP16。实际选型要把低位主体、例外值、索引、尺度、两路乘法与合并全部计入，在目标 shape 和负载上分别验质量与延迟。例外不够稀疏、两路执行不合算或后端不支持时，保留纯低位稠密方案或更高精度，而非仅以平均位宽选型。<!-- source-family:SF-2023-ARXIV-2306-03078 -->
<!-- source-family:SF-2023-ARXIV-2306-02272 -->

静态 calibration 提前用代表性数据确定 activation 范围或重构目标，运行时路径较轻，但分布漂移会使旧 scale 失配；动态量化根据当前输入计算 scale，降低对固定范围的依赖，却把 reduction、转换和 metadata 带入热路径。若尺度变化主要来自预先知道的阶段，还可以介于两者之间：例如 [TDQ](https://arxiv.org/html/2306.02316v1#S3.SS3) 学出随去噪时间步变化的激活量化间隔，固定时间表后可离线算好，执行时取对应项，不用逐请求重扫激活。它改变的是同位宽的尺度，不是分配不同位宽或在运行时修正去噪结果；换采样日程须重新验时间步映射、生成质量和尺度读取成本。原文同位宽质量对照不是实测低位服务净加速。Weight-only 的最简单方案也可以直接从权重统计定标；是否需要校准样本取决于量化目标，不能把所有 PTQ 都写成同一种准备流程。<!-- source-family:SF-2023-ARXIV-2306-02316 -->

### PTQ 与 QAT 是产物形成方式，不是两类推理 Kernel

Post-training quantization（PTQ）从已有 checkpoint 出发，在训练之后选择网格、校准或做局部重构，避免重新执行完整训练；quantization-aware training（QAT）则在训练/微调中让 forward 感受到目标 Q/DQ 误差，并通过相应梯度近似调整参数。前者准备成本较低但可能无法恢复敏感层，后者支付训练数据与优化成本，也不能保证任意低位宽都满足质量要求。两条路线最终都要导出具体格式、scale、图与 kernel 可消费的 artifact；训练中的 fake quantization 不等于部署时已经在运行低比特指令。[TensorRT 工作流文档](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/quantized-types-workflows.html)区分了这两条准备路径与显式 Q/DQ 图。

拿不到原预训练语料不必直接把 QAT 降级为 PTQ，但要分清谁生成训练前缀、谁提供监督。[LLM-QAT 的受限方案](https://arxiv.org/pdf/2305.17888v1#page=8)让高精度原模型生成续写以形成前缀，再以交叉熵蒸馏同一前缀上的教师 logits 分布，而不是把随机生成的词当硬真值。同 LLaMA-7B 的 W4/A6 数据比较中，短确定起始后采样的八项零样本均分高于纯 top-1（63.1 对 60.6），但用 WikiText-2 语料训练可得更低的域内 PPL，零样本均分反而更低。应另留目标任务与真实请求的持出集，登记教师、采样策略、软目标与 W/A/KV 格式；生成、教师前向、学生训练、导出与低位执行复测分别计费。原文没有低位硬件实现；教师不可用、质量不合或后端格式不匹配时，保留有代表数据的 PTQ、已验混合位宽或高精度执行，不由自产语料或 fake quant 批准实际吞吐。<!-- source-family:SF-2023-ARXIV-2305-17888 -->

约束足够强时，也可以从头训练就让层按目标格式工作，而非把训练完成的高精度 checkpoint 强转过去。[BitNet b1.58 的三元 BitLinear](https://arxiv.org/html/2402.17764v1#S2)在前向中只让权重选取 `-1、0、1` 三个值。`log2(3)` 解释了格式名称，不是部署时含 scale、对齐、打包和全精度 embedding 的每参数实际开销。同样训练 100B 个 RedPajama tokens，700M 和 1.3B 的七项零样本任务平均分低于其 FP16 对照，3B 平均略升但仍有分项退步，不能据此设通用尺寸门槛。作者把 Ladder 的 2-bit kernel 接进 FasterTransformer 单独测生成，这既不说明 TensorRT 支持，也不替目标服务验证完整请求时延。选型时分开验训练预算、质量和低位产物的实际消费；目标任务或后端不满足时，保留已验的 PTQ/QAT 或高精度执行路径。<!-- source-family:SF-2024-ARXIV-2402-17764 -->

低位产物还要约定统计跨不跨分片。如果全局统计的轴被切到多设备，分片就需要合并统计量；[早期二值 BitNet v1 §2.1](https://arxiv.org/html/2310.11453v1#S2.SS1)改在各分片内计算权重中心与尺度、激活量化范围和 SubLN 均值、方差。这改变了计算函数：去掉的是这些统计的额外归约，不是主干张量并行的通信，也不等价于全局定标与归一化。导出时须绑定训练所用的统计轴和分组边界，并在目标部署分片上分别验数值、任务质量和实际成本；对不齐时保留已验的全局统计或高精度路径。<!-- source-family:SF-2023-ARXIV-2310-11453 -->

如果后端还要缩窄整数累加器，QAT 就有了独立于权重码宽的约束：最终点积能表示，不代表中途部分和也能表示。例如在 4-bit 有符号累加器中，精确乘积 `5, 5, -5` 相加的结果是 `5`，但按此顺序的中间值 `10` 超出 `[-8, 7]`。[A2Q v1 §3–4](https://arxiv.org/html/2308.13504v1#S3)用权重的 L1 范数为部分和分配预算：对一个输出通道，从零累加整数乘积 `x_i w_i`，已知每个激活整数 `|x_i| ≤ X`，且乘积本身可精确表示时，任何累加子集 `S` 都有 `|Σ_{i∈S} x_i w_i| ≤ X Σ_i |w_i|`。令右端不大于 `2^(P-1)-1`，就是避免 `P` 位有符号累加溢出的充分条件。它按最坏情况计费，会拒绝一些实际上安全的权重和输入；QAT 因而需要在权重自由度与目标累加宽度间取舍。<!-- source-family:SF-2023-ARXIV-2308-13504 -->

[A2Q+ v1](https://arxiv.org/html/2401.10432v1#S3)的命题 3.1 用零和整数权重说明为何能放宽最坏界；实际采用的命题 3.2 则约束零和浮点权重的 L1 预算，并绑定 scale、对称量化和向零舍入，使量化值不反号、幅值不增。这是指定激活范围下的充分条件，不要求逐项离散量化后整数码仍为零和。实际执行若加入 bias、非零初始部分和、非零 zero-point 或混用不同精度的部分和，须按真实算术重新验范围。CIFAR/ImageNet 的量化仿真只比较精度与位宽预算，不是 kernel 提速证据；约束或后端不合时，保留原累加精度或已有训练路径。<!-- source-family:SF-2024-ARXIV-2401-10432 -->

`W4A16`、`W8A8` 分别描述 weight/activation 的目标位宽，不完整规定 accumulator、输出 dtype、KV 精度和未量化算子。Q/DQ 表达数值边界，执行器可以在合法条件下融合转换；是否真的少搬 bytes、用到低精度计算单元并提高端到端速度，仍需检查实际 kernel。下面因此先算执行成本，再讨论码本、误差恢复与分布相关的条件分支。

### 从表示压缩到可执行路径

最朴素的方案是只压缩 weights，在执行前再反量化到高精度。它可以减少 artifact 和 resident weight bytes，却不保证 latency 下降：dequantize、额外 kernel launch 和中间 tensor traffic 可能抵消读取节省。Weight-and-activation quantization 更有机会使用低精度 tensor core，但对 outliers、calibration 和 kernel support 的要求更高。

即使乘法仍用较高精度，也可以减少每个权重在热路径上的转换工作。[ZeroQuant(4+2) v1](https://arxiv.org/pdf/2312.08583v1)把 FP6 的符号和三位指数打包成一组，两位尾数另存。对正规数，若直接沿用指数字段，按 FP16 的偏置 15 解码，得到的中间值只有按 FP6 偏置 3 解码的 `1 / 2^12`。因此可在制备权重时把 `2^12` 折入 scale，而不是逐权重调整指数。次正规数仍要按其编码规则处理。这是 FP6 存储、FP16 执行，不是原生 FP6 算术，也不是 TensorRT-LLM 支持声明。早期 A100 上的 FFN 核延迟只检验局部转换和计算；该论文的数据集质量对照是另一个实验，还需独立验证目标模型和实际请求。<!-- source-family:SF-2023-ARXIV-2312-08583 -->

若转换已经卡住计算，还能把它从 GPU 移到存储一侧，但要问清**哪段链路还在搬低位值**。[StreamDQ 的定制 HBM 设计](https://arxiv.org/html/2607.08993v1)给已登记权重区的读取请求附上转换标记，由同一伪通道内的硬件配齐尺度、零点和权重，返回解出的值。这样能移走计算端的部分反量化工作，却仍需读取或复制元数据，转换后的通路也要接住变宽的数据。其硬件模拟不能作为现有 GPU 的部署结果；没有对应硬件，或新增流量主导时，继续比较普通解包与内核内融合。<!-- source-family:SF-2026-ARXIV-2607-08993 -->

更完整的单步成本应理解为：

```text
T_step
≈ T_low_precision_compute
 + T_quant_dequant
 + T_kernel_launch
 + T_unfused_memory
 + T_non_quantized
```

这里 `T_step` 是一次目标执行路径的端到端时间，其余各项分别表示低精度计算、
量化/反量化、kernel launch、未融合访存和未量化算子的时间贡献。它不是要求各项
严格互斥的 profiler 恒等式，而是避免只看低精度 GEMM 的成本清单。

所以“checkpoint 缩小”“HBM 占用下降”和“端到端推理加速”是三个需要分别验证的结论。

多卡推理还要问低比特究竟节省了哪条路径。张量并行的稠密输出投影和 FFN 下投影各自生成部分和，传统高精度 AllReduce 简单，且不引入额外编解码误差；链路搬运成为瓶颈时，可以只压缩 rank 之间交换的激活，不改 GEMM 格式。[Flash Communication 的受限推理实现](https://arxiv.org/html/2412.04964v1#S3.SS2)把每张卡的结果按接收 rank 分片、逐组量化并交换；拥有该分片的 rank 反量化各份局部结果再求和，最后把新量化的和收集到各 rank 并反量化。与沿环反复近似部分和不同，这样把误差边界固定在交换前与收集前两次，后一次仍会叠加第一段误差，不能视为无损。

量化粒度、scale 与 zero-point、pack/unpack、分片缓冲、链路和 kernel 重叠都影响净成本；输出投影与下投影的敏感度也不同。应分别核 TTFT、生成吞吐、模型质量及并行布局，而不是用传输位宽直接换算加速。原文只支持披露 GPU 与模型的受限对照；高速链路或小激活不足以摊薄转换、质量退化、后端没有相应融合路径时，保留常规高精度 collective，或只在核过的阶段压缩。<!-- source-family:SF-2024-ARXIV-2412-04964 -->

这条基础链先固定了四件事：码代表什么值、谁共享 scale、产物怎样形成、实际执行付什么费。后面的条件分支分别修改这些决策；先指出被改变的一项，再比较新增状态和净收益，才不会把所有低位方案当作同一种 kernel。

### 重构水平与算术结构是另外的选择维度

量化的对称性还必须由实际算术实现，而不只写在 scale 公式里。二补码多出的负端点，在低精度除法和舍入后仍可能被命中；若它进入反向量化，重复的小偏置会沿训练累积。把整数范围显式裁成正负同幅，是一条需连同 scale 计算 dtype、舍入和训练配置共同验收的分支，不是所有推理格式都必须丢弃一个码值。[受限 INT/FP 对照](https://arxiv.org/html/2510.25602v1#S3)的细粒度训练支持这项边界，但 per-channel 消融也有退步；其模型使用的近似误差分析与组合逻辑成本不认证真实 kernel、全任务无损或硬件净收益。转换、裁剪、scale metadata、训练与质量/执行回归均付费，格式或数值资格不合时，保留已验整数/浮点路径或更高精度，不由理想 AbsMax 等式替实际量化输出签字。<!-- source-family:SF-2025-ARXIV-2510-25602 -->

当允许为每个向量准备自适应码本时，误差目标还可区分输入方向。固定码本并采用每坐标独立、无偏的相邻水平随机舍入，单位范数输入下最坏内积方差等于最大坐标舍入方差；已知输入分布下的平均内积方差则成为按输入二阶矩加权的方差和。[受限ASQ分析与算法](https://arxiv.org/html/2606.00289v1#S1.SS1)据此分别选择码本，而不是把最小普通MSE称为所有输入最优；最坏方向目标也可能在分布的最坏1%事件上弱于平均目标。独立性、无偏规则与单位球是条件，一般相关舍入、clipping或整网非线性不能沿用这些式子。自适应求解可用近似cost差缩小搜索窗，但失配须回完整搜索；桌面向量预处理更快不等低bit kernel或服务更快，每向量码本、随机状态、制备与完整质量/执行回归仍计费。分布、格式支持或摊销不合时，原固定网格、成熟PTQ与较高精度继续成立。<!-- source-family:SF-2026-ARXIV-2606-00289 -->

码也可共同描述一条trellis路径，而不让每个短码独立映到一个值：解码器以滑动bit窗口作state，用两个固定整数乘积的高位之和索引小表。非均匀索引分布让少见端点容纳较远尾部，在不保存巨大随机置换表的条件下分配更多重构水平；对称表可镜像存半，但对称性与索引histogram是额外条件，不使任意权重无损。编码则需为整块搜索路径，tail-biting还要第二遍，读得便宜是以写入搜索、状态/表配置和布局责任换来的。

[CPTC的有限权重量化](https://arxiv.org/pdf/2611.22019v1)在同YAQA/no-finetuning下改善Llama3.1的KL，但任务准确率差异多在噪声内，Gaussian effective bits不直接认证完整模型质量。Native weight-load单元与普通GPU软件解码是不同消费者；H100的两乘法路径可比INT4更慢，Trainium4 encoder又只是pre-silicon周期模拟。表生成、两遍Viterbi、packing、加载/解码和任务回归均付费，频繁重写或接口/质量不合时保普通scalar、更浅trellis或原精度，不由小表、timingclosed声明或局部吞吐批准在线KV、现货实测和普遍净速。<!-- source-family:SF-2026-ARXIV-2611-22019 -->

若数值近似发生在乘法器本身，误差统计还必须绑定实际operands，而不把每次乘法误差当重新抽取的同分布噪声。对`n×m`乘`m×p`，仅在每项乘法误差有相同均值μ、方差σ²且同一内积内两两不相关时，局部输出扰动满足`E||E||F²=np(mσ²+m²μ²)`；因此bias是否主导取决于`|μ|`与`σ/sqrt(m)`，不只看矩阵大。[这一受限误差预算](https://arxiv.org/html/2512.06537v1#S3)不把均匀MonteCarlo的operand人口自动转成真实activation/共享weights，相关误差须补covariance。更不能把各层局部平方误差相加作任意DNN最终上界：后一层weight可放大前误差，ReLU的1-Lipschitz不消去该放大与交叉项。有限Gaussian injection/硬件proxy的相关性只支持筛选，不是已校准任务accuracy函数；合成评估更快也不是部署推理更快。全部operand表征、误差矩/相关测量、映射/RTL与独立完整模型质量回归均计费；分布、跨层传播或净费用不合时，保原准确乘法/较高精度、逐层敏感性与实际任务验收，不由小localMSE或较快proxy批准全模型保真和通用硬件净速。<!-- source-family:SF-2025-ARXIV-2512-06537 -->

低位码也可以表示带符号的单个或多个二次幂项，使乘法改由移位与加减实现；此时权重码宽不等于中间乘积宽。输入整数位宽、最大移位量、零值与符号处理共同决定真实 PE，累加还须另留范围。导出也不只是把原浮点值换成指数：若先经过普通 int8 转换，再恢复目标幂次码，必须按原 quantizer 还原码值、修正 weight scale，并同步重定标 bias，最后才 packing 给匹配的 consumer。[PoTAcc 的受限端到端实例](https://arxiv.org/html/2605.06082v1)还把全部权重预置于 DMA buffer，准备时间与持久容量都不能省去；只支持部分算子的 accelerator 会在跨层 CPU 回退与搬运中损失收益，较少乘法不保证更低延迟。CNN 的转换精度也不能给采用合成权重测时的 Transformer 补上质量证书，扣除 idle 的能耗不等全板总能耗。格式、scale/bias 或实际路径未验时，保留普通整数/浮点 kernel，分别验完整任务质量、准备成本和请求执行。 <!-- source-family:SF-2026-ARXIV-2605-06082 -->

二次幂限制也可以放在 activation 每次发出的事件，而不是权重码上：从当前值依次提取带符号的二次幂、保留余量，在一个 projection 内累计各事件对应的权重缩放，再进入原非线性；每次调用后重置余量。一条[受限 VLA 分支](https://arxiv.org/html/2610.33658v1#S4)将这个局部事件预算与模型 token、KV 和动作接口分开，不需要为每个事件复制整条网络。无泄漏且指数不饱和时的标量余量收缩，也不保证投影后误差或闭环成功；阈值、有限精度和权重会继续改变误差。增加事件数可能改善重建却增加累加与搬运，受测更多 ticks 也未提高任务成功。主模型的幂次算术能耗来自示意成本模型，不能当作真实硬件节能，权重格式亦不能由事件指数码宽替代。编码、局部状态、指数缩放、累加与完整模型执行都付费；格式、质量或实际 datapath 不合时，保留原浮点/整数 projection 与较小事件预算，不让少乘法或局部余量界批准全链加速、控制 deadline 和物理安全。<!-- source-family:SF-2026-ARXIV-2610-33658 -->

固定了位宽、旋转和校准流程，重构水平本身仍是独立的设计选择，而不是二进制码天然等于有符号整数。对近零中心、旋转后更接近高斯形状的权重，一条[受限 W2 分支](https://arxiv.org/html/2606.02823v1#S3)把四个码映到对称的非零水平 `{±0.5, ±1.5}`，仍按输出通道选择 scale；也可将它写成 `{±1, ±3}·s/2`，或选择 `{±1, ±4}` 的符号与移位解码。前者改变四个重构位置，后者进一步约束算术结构；两者都不要求学出逐组 codebook，却仍需量化、校准与匹配的解码 consumer，不能把码宽直接当作解码值或累加器位宽。

去掉零水平并非普遍更优：自由 scale 会吸收整组水平的共同倍数，真正不同的是内外水平之比；在所测源上，比例过大仍会比原整数网格差，最靠近零的权重也可由保留零的网格重构得更好。全局重构误差或 GPTQ 残差下降，不严格排序最终任务质量，混合 W2/W4 的名义平均三位也不等同实际三位格式的存储与执行。应共同保存旋转、码到水平映射、scale/clip、补偿算法和 W/A/KV 身份，独立验任务质量与真实 kernel；旋转、校准、补偿、packing/解码及回归全计费。分布、质量或后端支持失配时，保留原整数网格、较高精度与成熟执行路径，不以固定水平或 shift-friendly 名称批准近无损和服务加速。<!-- source-family:SF-2026-ARXIV-2606-02823 -->

### 共享尺度怎样落到布局与状态生命周期

细粒度 scale 能减少某些局部误差，但每一组都要被编码、定位和消费。下面先看跨 loop 编码、格式字段与分组算术，再看跨精度视图和变换；它们的共同检查点是共享轴与真实 consumer 是否一致，而不是名义 bits 是否更低。

例如沿归约轴分两组，先不考虑零点，激活保持原精度。两段激活和整数权重的点积分别为 `p₁、p₂`，正确结果是 `s₁p₁+s₂p₂`。若 `p₁=1、p₂=−1`，先合并就只剩零，无论最后乘什么都恢复不了 `s₁−s₂`。尺度不同，内核就得在合并前分别缩放，或保留足以换算的中间状态；尺度相同才可在实数算术下外提。分得越细，越要查清这些部分和在哪里相遇。

分组轴还可以跨越共享参数的不同循环，而不只切分同一层的channels。循环深度模型虽重用weights，每轮KV仍不同；若相邻loop的表示高度相关，可将连续几轮的同组channels合成一个向量，用同一码本index存储，各轮读取对应slice。[LoopVQ的受限设计](https://arxiv.org/html/2611.05304v1)还冻结原模型、以输出分布差重新拟合codebooks，使联合重构面对各轮敏感性与误差耦合，而非仅优化逐坐标平均误差；这不是跨loop KV相等或无损复用。

联合编码必须等这组loop的KV全部就绪，因而Prefill需暂存该block，Decode则保较高精度的sink/recent窗口、按page转换旧值。两条attention路径合并log-normalizer只保持对已重构KV的计算，不恢复原BF16输出。码本、索引、position/旋转身份、窗口与workspace均进入artifact和容量账，校准、编码及解码也付费；更低payload位宽仍可能损质量、增加Prefill时间，较大可容纳batch下的peak吞吐不是同并发或SLO收益。循环相关性、质量或暂存预算不合时，保单loop量化、较高KV精度或原cache，不从权重共享推免费跨loop压缩。<!-- source-family:SF-2026-ARXIV-2611-05304 -->

不采用跨loop联合码时，还可分别profile每个loop×layer的量化或共享损伤，在预测质量、驻留与读取字节预算下分配bits；共享最后loop的KV省存储却未必省读取，不能只优化总cache大小。[另一条受限分支](https://arxiv.org/html/2611.04137v1)把V拆成高低位面，照常读完整K后由当前loop的attention决定是否再取低位，因而多个loop能共享同份编码而用不同读取精度，不必先删掉低attention token。单cell损伤的可加性只是带交互误差的规划proxy，循环中对齐的误差可能放大；校准应绑定具体模型/cell，而非照搬“后loop更鲁棒”。完整suite均值未降也会掩盖variable-tracking大幅退步，压缩后的位面少读在另一GPU上亦可能不加速。所有profile、page转换、metadata、保护窗与真实kernel/SLO回归均付费；共享、预测质量或硬件收益不合时保无共享计划、完整V读取、更高精度与原cache，不把exact knapsack解或更多resident请求当无损和普遍服务保证。<!-- source-family:SF-2026-ARXIV-2611-04137 -->

#### 格式字段与分组缩放必须有共同消费者

同一位宽和组大小下，也应先确定哪些权重共享一个 scale。写作 `y = Wx` 时，较大的输入激活 `x_j` 会放大 `W` 第 `j` 列的权重误差。常见分组在同一输出行内跨输入列；若改为固定输入列、跨输出行分组，这些敏感权重不再和其他输入列共用 scale。[AdaDim](https://arxiv.org/html/2309.15531v1#S3) 用同批校准输入，在同位宽、同组大小下分别做两种近邻取整（RTN），比较层输出重建误差来离线选轴；需要时再在选定的轴上做 GPTQ。作者在 LLaMA-2-7B、W4/G128 RTN 的 5-shot MMLU 对照中，常见输出行分组得 44.54，全层改用输入列分组反而为 44.38，只改 QKV 和 down 投影为 45.21。换轴须重新量化，且制品与执行 kernel 须约定相同的分组、缩放和 packing；论文不提供专用低位 kernel 或 Serving 提速证据。任务质量或后端不支持时，保留已验证的原轴或更高精度。<!-- source-family:SF-2023-ARXIV-2309-15531 -->

现成block量化格式还可能在同一superblock内保存多级scale、min或高位片；同样标为低位整数，并不意味着可以把payload直接交给同一种点积。一个受限FPGA分支按所选GGUF格式先用bit-slicer恢复码值，让共享点积单元消费整数部分，再由格式专用的scalar路径应用缩放或偏移，并以output-stationary分块安排复用。[F-BFQ的有限实机对照](https://arxiv.org/html/2510.13401v1)因此新增的是格式字段到算术消费者的合同，不是任意GGUF、任意位宽或GPU原生支持。Q2K/Q3K权重与Q8K输入的布局、字段、符号、分组边界和输出累加必须共同校验，不能用checkpoint位宽代替真实中间数值与存储。格式分支、packing、driver、片上buffer及DRAM搬运均有费用，所测KV260小模型和短输入输出也不签完整服务SLO；原表overall与tokenrate口径不能拼成通用倍数，片上容量和回DRAM仍可主导。格式未覆盖、数值或净执行不合时，保留已支持格式的专用kernel、较高精度或原CPU路径，不让共享整数点积自动取得所有block格式的解释权。

<!-- source-family:SF-2025-ARXIV-2510-13401 -->

Group精细化的热路径成本还取决于scale应用在哪里。W4A4 GEMM若每个K-group先用INT4 Tensor Core生成partial sum，再由FP32 CUDA Core乘weight/activation scales后累加，就增加K/G次与MMA有依赖的串行工作；较高INT4峰值反而可能让相对稀少的CUDA Core先成为瓶颈。按层把不敏感位置改成per-channel，可减少scale频率，却付出更粗量化误差与校准/蒸馏费用。[四GPU受限对照](https://arxiv.org/html/2606.08761v1#S2)支持联合检查group size、TC/CC相对吞吐和shape，不给ρ一个普适阈值：同ρ设备仍异，A100上的Qwen混合粒度仍可慢于FP16，小batch的W4A16也可更优。Packing、activation量化、恢复训练与完整模型质量/吞吐均计费；质量或净执行失败时，保较高activation精度、原粒度与成熟kernel，不用局部INT4速度批准生产SLO。<!-- source-family:SF-2026-ARXIV-2606-08761 -->

保留细粒度分组时，也可以把每组的转换移到乘法之前。W4A8 的 [DGQ](https://arxiv.org/html/2310.04836v1#S3.SS2)把 INT4 权重按各组的整数 scale 与 zero point 展开到同一输出通道的 INT8 网格，再做 INT8 GEMM，最后统一应用该通道的浮点尺度。这样不必在每个 K-group 的 partial sum 上做浮点缩放；省下的工作换成整数网格的近似误差和乘法前的解码。这不是原生 INT4 点积，也不等于原浮点权重无损。在作者单张 A100 80GB 的 OPT/LLaMA-30B 测试中，短序列上额外转换足以让 W4A8 慢于 W8A8 或 FP16；选择时应把组级编解码、矩阵实际 shape、任务质量和端到端开销一起测，保留已验的高精度路径。若消费者更适合在乘法后对齐部分和，下一种分支则把尺度编码成移位，而不是先重构 operand。<!-- source-family:SF-2023-ARXIV-2310-04836 -->

降低细组缩放费用还可保留两层数值身份，而不一律放粗group：每个base group保存较精确scale，子组只保存相对它的exponent shift，让更多partial sums先在整数域移位/累加，再应用共同缩放。[SeVeDo的受限分支](https://arxiv.org/html/2512.12930v1#S2)以G128内四G32子组减少部分FP操作，不等所有缩放消失，也不是任意现成FP4格式可直接互换。其权重另拆低秩与全维residual，由不同core消费；低秩支路再按声明敏感channel离线重排，线上以较高W/A精度和较低精度分时运行同一bit-slice PE。高位需多次slice组合，低rank少算术仍可占较多面积/功耗，因此两路、metadata/scale、指数对齐与存储供数必须共同排预算。应绑定base/subgroup边界、scale/shift、signed码/累加舍入、SVD rank/通道重排和各精度时序；主奇异方向不保证所有activationoutlier已隔离，未齐的数值recipe不能补为bitexact kernel。有限Llama/ViT结果中，层级scale对细组FPscale仍有质量代价，低秩混精度的较小退步也不能代表整模型FP16差；子设计energy/area百分比不可相加，物理实现层及全IO未核不批准实片/服务倍率。全部SVD/校准、packing/重排、两路计算/合并、buffer/NoC/外存与EDA及完整任务/请求回归均费；分布、数值或consumer不合时，保较细FPscale、高精度低秩修正和原成熟kernel，不由75%局部FP替换、较低位宽或TOPS/W批准无损格式与端到端净省。<!-- source-family:SF-2025-ARXIV-2512-12930 -->

Activation 不为零，也可能只有低位需要稠密执行：把一个整数码拆成稠密低半位、逐值 bitmap 与稀疏高半位，可让同一窄 datapath 先后计算两份部分和，再按原位权移位累加；这不同于丢弃整个 activation。保留全部码位且符号/累加语义正确时，拆分本身可保持原整数计算，但 bitmap 也占空间：8bit 拆4+4时，若可省高位比例为 s，忽略其余开销也需 `9−4s` bits/value，s 超过25%才省 payload。[SPARQLe 的受限协同设计](https://arxiv.org/html/2606.00365v1#S3)还裁剪低重要性列来提高高位稀疏度，这一步即使冻结 weights 仍改变函数，须与无裁剪格式分开验质量。Bitmap 编解码、符号/scale 处理、两轮执行、buffer与校准都有费用，普通低bit kernel不自动支持该格式；其综合/成本模型排除DRAM，任务分数也有反退，不能当完整服务加速或无损A8保证。稀疏度、质量或consumer不合时，保原A8码与dense执行，不由平均高位稀疏率批准发布。<!-- source-family:SF-2026-ARXIV-2606-00365 -->

#### 多精度视图共享存储，不共享自动验收资格

多个目标精度也可共享同一份分组metadata：以2bit affine base加逐层dyadic bitplanes形成可截取前缀，加载时再repack为一个kernel消费的精度；这与分别存每个精度的独立artifact不同，也不等于在线免费切换。[StagQ 的受限格式](https://arxiv.org/html/2610.05977v1)还保存pre-grid原值与post-grid残差的稀疏side records，所有精度都要读取，不能只用prefix bits计算实际成本。Guard并非逐项改善，部分5/6bit廉价对照更好；physical padding也高于logical bpv，3bit unfused路径可更慢。选参、校准、side records、packing和加载转换全部计费；质量、真实存储或目标kernel不合时保留独立精度artifact、成熟格式与更高精度，不由A100 batch1合成权重微核推全模型/服务收益。<!-- source-family:SF-2026-ARXIV-2610-05977 -->

在线变精度还可以不为每个档位另装artifact：保留高位整数父表示，按校准range找出各channel可省的高位，将不同低位比例的channel集合做成嵌套顺序并离线重排；kernel读取一个边界索引，在硬件group内切换低/高位计算，再把提取位置不同的部分和按位权对齐累加。[受限动态channel分支](https://arxiv.org/html/2510.02822v1)改变的是布局与执行合同，不是截取更多位就保持原函数；静态范围可饱和，动态提取仍须绑定signed码、scale、位宽/累加、group与残差重排，所有档位也须独立验质量。嵌套集合让边界更新较便宜，却限制各档位独立选最优channel；常驻父权重、可选低位cache和runtime重排/shift也不等纯低位内存。校准、跨层搜索、可选多精度finetuning/teacher、packing/残差搬运、profile与全部端到端回归均付费，Tensor/CUDA Core平衡及shape会让某些低位档反而更慢；小型视觉模型/小LLM的反侧不授通用服务加速。布局、数值或质量—预算失配时，保留固定高位、独立已验artifact与成熟kernel，不让负载升高或廉价改索引绕过逐请求一致性和交付质量验收。<!-- source-family:SF-2025-ARXIV-2510-02822 -->

多档压缩还可先训练共同的嵌套剪枝接口，再按预定义档位导出低比特产物：排序MLP或SSM通道、保QK的RoPE成对与VO对应，用随机档位mask训练低秩补偿，部署再解包、剪枝和重打包。[UniQL的受限分支](https://arxiv.org/html/2512.03383v1#S3)共享的是已训练排序/掩码支持，不代表任意未来rate都有效，也不自动允许在线切换已有recurrent state。权重坐标、成对置换、保留通道、量化格式与实际state consumer须绑定；旧state若在另一坐标/维数，需独立转换或重新prefill，不能从静态导出性能借迁移保证。预训/排序校准、带mask适配、量化和端上转换、全模型与逐档回归均付费，未FT制备分钟数不代数小时训练；A6000与Nano的不同长度/负载也不能混比。档位、状态或净质量不合时保固定已验artifact、高精度敏感路径和原状态，不由on-device名称批准live无损迁移。<!-- source-family:SF-2025-ARXIV-2512-03383 -->

若Decode由weight读取主导，还可让当前token的activation幅度决定对应input-channel要取多少weight位，而非只切换一份全局档位。[受限input-graded分支](https://arxiv.org/html/2606.23419v1#S3)把同一高位父码拆成可独立读取的2bit planes，以离线percentile阈值在线分档；布局、符号/scale与截断midpoint校正共同决定重构，不能把任意codebook直接截位。目标档位比例不是部署实际读量，低effective bits也不降低bmax父权重驻留；prefill可仍解包最高位做dense，Decode才选择性读取。Batch1实测存在prefill变慢及部分档位无净Decode收益，reference全phase动态质量不能替真实kernel路径。校准/搜索、packing、阈值、mask/shift、全部解包与生成回归均计费；outlier/分布、nested格式或净质量费用不合时，保固定高精度与成熟定宽kernel，不由activation大或平均bits低批准无损和服务加速。<!-- source-family:SF-2026-ARXIV-2606-23419 -->

不按通道分档时，还可以根据层输入，为这一层本次 decode 调用选择整层权重的高低档。[DP-LLM 的受限分支](https://arxiv.org/html/2508.06041v1#S4)先在内存约束下定各层可用的最高精度和目标平均位宽，再用校准集上高低档局部输出差范数的分布取分位数定阈值。运行时按层用输入范数回归或低维投影估计这个差范数，决定沿用低档还是追加读取升档所需的权重增量；最高档父权重仍须驻留。可以交叠的分支用较早的残差输出做估计，不等于已测到当前输入的误差，也不保证无需等待。离线校准与打包、估计器计算与矩阵驻留、额外位片读取或 gather、同步和未隐藏的等待都要计入总成本；平均位宽既不是实际读量，也不是质量或尾延迟保证。同有效位宽、相对无选择器路径的对照只量选择器增量，不与相对 FP16 的 TPOT 拼成在线选档的净加速。估计失配、布局不能增量读取或净收益不足时，保留已验的固定层精度与成熟算子。<!-- source-family:SF-2025-ARXIV-2508-06041 -->

#### 变换与 Scale 范围不能独立于共享轴选择

共享 exponent 的 MX block 还使量化轴成为算子语义，而不只是存储 layout：普通 activation transpose 若改变共享组，不能仅换 stride 后沿用旧 exponent，通常还需高精度转换、重分组与重新量化。一个受限执行分支把整数投影权重的转置放到编译期，利用 `V=X W_INT S_W` 的维度关系，把 per-channel scale 留到 attention 输出端，以两次消费转置输入的 matmul 避免显式转置 V；这是该线性投影与 scale 位置下的代数重排，不是任意矩阵可交换，更不能把 scale 穿过 softmax。[TriGen 的必要原式与执行对照](https://arxiv.org/html/2602.12962v1)中，此 transpose 优化只在已有方案上增益约 1.77%，全组合的 2.73×还包含格式、LUT 和其他优化；cycle simulator/RTL 综合不等于生产服务测量。Backend 必须另验实际共享轴、量化顺序、数值误差与端到端成本，条件不相容或重排净成本不利时，保留 materialize 后的高精度转换/重分组、普通 layout 或更高精度路径。<!-- source-family:SF-2026-ARXIV-2602-12962 -->

变换与共享组也必须共同校准。全局正交旋转保留整体L2能量，因而在减弱少数outlier时有合理用途；但它不保每个量化块的能量或最大值。对32值共享二次幂scale的MXFP4，能量移入原小值块可能抬高这些块的scale，使多个普通块的累计误差超过outlier减少的收益。一条[受限块旋转分支](https://arxiv.org/html/2511.04214v1#S4)将旋转限制在同一共享组内，减少跨块能量搬移；这不是所有旋转都失效，GPTQ补偿在原对照中仍能缓解，最优选择依模型、量化器及W/A分组而变。校准artifact应共同保存旋转基、共享轴/块宽、scale与补偿顺序，再独立验完整任务质量及匹配kernel；A800上的格式模拟不是原生MX硬件或服务吞吐实测，原正文与表格不一致的PPL数字不采用。变换、packing和全部校准均计费；块布局、质量或净费用失配时，保原全局/无旋转、更高精度与已验量化路径，不以正交性批准低位无损。<!-- source-family:SF-2025-ARXIV-2511-04214 -->

旋转的数学表示与真正执行它的kernel还要分开：固定大小group内的RHT可改写成规则小矩阵乘，再把旋转、量化、低比特GEMM和反量化组织进同一层接口。[ConvRot的受限DiT路径](https://arxiv.org/html/2512.03673v1#S4)由此改善某些shape的实际执行，不把FWHT原有的K log K代价误称普遍K²，也不让固定group下线性随K增长变成任意group免费。One-layer不等已经证明single-kernel全融合；quant分组、reshape/布局、scale与实际算子边界须共同验收。纯4bit、部分8bit与其他方法仍有质量/速度取舍，4090超显存offload的时间不与A100变换微测相除。全部旋转/packing、kernel、offload、去噪/解码和质量回归都计费；shape、精度或净预算失配时保普通FWHT、更高精度/已验混合路径与原生成器，不由等价矩阵式或少显存批准无损净速。<!-- source-family:SF-2025-ARXIV-2512-03673 -->

共享轴还取决于算子中的张量角色。选择性状态空间模型里，输入通道和状态组不是同一个量化坐标。[Quamba2 的受限 Mamba2 路径](https://arxiv.org/html/2503.22879v1#S4)先按校准幅度聚类 `x` 的 heads，再在每个 head 簇内归并通道并定标；`B` 和 `C` 各按原状态组定标，不沿用 `x` 的尺度。输入投影、因果卷积、归一化和输出投影须配对重排，并与递推状态的通道坐标一致；这才是未量化路径的重标记，不能签发量化等价或跨分布校准有效。Mamba2-8B 的 batch 1 对照中，`W4A8` 比 `W4A16` 的 TPOT 在 A5000 上更短，在 Orin Nano 8GB 上却略长；两处的 TTFT 都是 `W4A8` 更短。batch 8 的 SSD 单算子微测、整请求 TTFT/TPOT、离线校准和布局转换须分别结算，并另验实际 kernel 与任务质量。尺度、布局或质量不合时，保较高精度和原执行路径。<!-- source-family:SF-2025-ARXIV-2503-22879 -->

即使按共享组限制变换，局部重构误差也未必对应真正的读取误差：query集中在少数方向时，较低MSE仍可能把误差搬入最敏感的方向。一条[受限KV分支](https://arxiv.org/html/2611.03992v1)把identity、小块与整head旋转作为编码候选，按校准query加权误差选basis，并让reader在相应basis中计算partial dot。决策单位随量化轴改变：per-channel Key要等时间组齐备再共同选，per-token通道组则可逐token决策；未满组、高精度保护窗、flags及scale都属于真实驻留，而非名义位宽之外的免费状态。均值平移保持softmax的等价也只在无logit soft-capping的相应合同中成立。

离线固定basis能免去写时多候选量化，却没有免去reader变换与选择成本。有限对照中固定模式保留多数KL收益，但模型/任务仍会反退，query加权选择也不是任意basis组合的全局最优；不能由较低KL签发无损。容量扩大后更高batch的token吞吐与同batch TPOT应分账，完整闭环还可能因reader变慢和质量下降而减少成功任务数。全部校准、选择、packing、metadata、读写与闭环回归均付费；分布、quantization axis或实际SLO不合时保无旋转/固定变换、较高KV精度与原kernel，不让更低位宽或容量峰值代替真实任务费用验收。<!-- source-family:SF-2026-ARXIV-2611-03992 -->

粒度更细也不保证单块误差更小，因为 scale 本身同样是有限精度的数。以 block 最大值定标时，缩小组会改变 scale 舍入误差在整组误差中的权重；若局部分布较窄，scale 的最小非零值还可能使小 scale 下溢。真实 LLM 权重中的有限对照发现，UE4M3 scale 配合 FP4 时，一些模型的小 block 反而有更大误差，另一些模型如 Llama2 没有这种反退。因而 group size、scale 的 dynamic range 与有效位宽要共同选型，不能由“局部范围更贴近数据”直接推出质量单调改善。

格式选择还要按张量角色与层段验收，不能把 weight 上较高的 SQNR 顺序原样授给 activation、Key 或 Value。[HiFloat 的受限同位宽对照](https://arxiv.org/html/2602.12635v1)中，HiF4 的 weight 重构较好，activation 却由 NVFP4 更好，Key 的格式顺序随早晚层改变；共享 scale 的层级、实际 metadata 成本和不同角色的分布因而须共同进入 artifact，而非全模型只标一个“4-bit”。这些有限 PTQ 结果没有证明哪个格式普遍最优，局部 SQNR 更不能替下游质量或原生 NPU kernel 验收；表中 INT8 的 GSM 退步也不支持笼统的近乎无损宣传。新增分角色 profiling、格式组合与转换都需计费，并联验 W/A/K/V 的任务质量与真实执行预算；校准人口、backend 或质量失配时，保留成熟整数/浮点格式、weight-only、较高 KV 精度或高精度路径。<!-- source-family:SF-2026-ARXIV-2602-12635 -->

一条格式分支把 unsigned scale 原先未使用的 sign 位转作 exponent 位，UE5M3 因此扩展可表示的低端范围；另一条分支保留 UE4M3，先做动态全局 prescale。这两种方案各有局部质量与实现代价，并不互相普遍替代，也没有恢复 BF16 的无损保证。扩大 scale 范围需要重新设计 quantizer 与 scale-processing 硬件，逻辑综合中的低面积开销不等于现成 GPU 已支持或 serving 已加速；输入分布、模型或硬件不匹配时，更保守的 block、scale 格式与高精度路径仍是必要基线。[有限格式与模型对照](https://arxiv.org/html/2601.19026v1)支持这一非单调边界，不采用原文变量变换不一致的精确下溢阈值与概率公式。<!-- source-family:SF-2026-ARXIV-2601-19026 -->

Scale 还不是可与 operand 精度分开定价的免费 metadata。W/A 位宽或 exponent 范围不同，会改变乘积和的中间表示宽度；fractional scale 需要的乘法器随之变宽，而纯二次幂 scale 可用移位。[受限的联合设计对照](https://arxiv.org/html/2610.26083v1#S3)因此把 W、A、scale 和 accumulation 一起选型，并在同 shape/相同 MAC 吞吐的专用设计点比较硅成本。所测 A6W6 中更细 scale 几乎不改善 PPL，却增加面积/功率；FP4 或混合 W/A 精度下取舍不同，提高 activation 位宽也可能因 scale exponent 不足和 outlier 而反退。这里的非对称指 W/A 格式不同，不是整数 zero-point；1–3B 模型 PPL 与 28nm 综合的代表 tile 不等完整任务质量、实硅或全服务延迟，NVFP4-like 基线也未包含完整 per-tensor scale 配方。量化/scale 数值语义、转换、累加和真实 consumer 都需共同验收；净质量/能耗不合时，保纯幂 scale、更高 W/A 精度、成熟量化或浮点路径，不由 scale 重构更细推出普遍免费。<!-- source-family:SF-2026-ARXIV-2610-26083 -->

粒度细化还可能破坏原本相关的输出：视频 diffusion 中，相近空间 token 或同一区域跨帧的 activation 可因局部统计略变而选到不同数值格式；逐块重构误差较小，不保证整体时空一致。一条受限分支以 attention 作为相关性代理，让 anchor 与相关 token 共享覆盖不同动态范围的 **sub-formatbook**，但仍各自选择 dialect，而非强迫它们使用同一网格。它用跨块选择约束换取格式一致性，同时增加 attention profiling、关联窗口、覆盖冲突和随 denoising step 更新的状态；窗口过大或更新过密也可能退步。[SemanticDialect exact-v1](https://arxiv.org/html/2603.02883v1)只在两种 Open-Sora 架构中验证该分支，多个质量指标不单调改善，attention 也不等于语义真值。相关性不可靠时保留独立块选择或提高精度；v1 的 CUDA kernel 与 RTL 成本评估仍属未来工作，不能由四比特表示推部署吞吐。<!-- source-family:SF-2026-ARXIV-2603-02883 -->

#### 重复写回把局部舍入变成跨步反馈

对会被每token写回的递归状态，低精度误差还取决于写回频率。可将最近少量更新暂存于decode buffer，隔若干token才合并并舍入持久state，再按更新结构选择scale共享轴与高精度head；这样用buffer容量、更新kernel与校准费用换较少的重复rounding。比较必须按state+scale/zero+buffer的residentbytes，而非仅state payload bit。有限gated-delta实验支持周期化与key-axis grouping的联合选择，但不保证长周期单调改善任务质量，不能修复prefill既有损伤，也不能把BF16 buffering带来的主要吞吐收益都算给INT4；失配时保留较高位宽或原更新路径。 [受限原文](https://arxiv.org/html/2610.29545v1)。<!-- source-family:SF-2026-ARXIV-2610-29545 -->

减少写回次数并没有消除另一项选择：同一位宽采用怎样的舍入。Recurrent state 会被下一 token 的决策再次消费，所以单步误差或 teacher-forced KL 较小，不保证自由生成的长度、停止与正确率不变。[受限 hybrid reasoning 对照](https://arxiv.org/html/2611.12127v1)在固定权重和 activation 下比较 state 的 FP32、bf16 round-to-nearest 与同宽 stochastic rounding，发现部分模型的长输出、cap 命中与重复循环可随舍入策略改变；因此不能把问题只归于“位宽不够”，也不能只在已完成样本上报告质量。

部署身份应保存 state dtype、舍入/RNG 实现及 Prefill、Decode 各自的路径，并同时回归固定预算下的正确率、输出长度、cap 与循环。随机舍入只给局部更新另一种误差结构，不保证非线性闭环普遍无偏或全部模型恢复；普通 RNG 也会增加热路径成本，所测 hash 同速结果只限具名 Qwen 配置。更长预算是重新生成而非原轨迹续算，剩余不完成也不证明无限循环。数值、质量或净成本失配时，保留 FP32 state、原已验舍入或较保守预算，不由同宽或局部 KL 签发无损长生成。<!-- source-family:SF-2026-ARXIV-2611-12127 -->

### 校准人口与重构目标不能互相代替

即使格式与消费路径已定，校准仍要分别回答两件事：让量化器看哪些输入，以及对这些输入保留哪一种输出。合成样本、覆盖选样改变前者，层输出、残差或闭环状态目标改变后者；代理改善必须再回到未参与选择的人口与最终 artifact。

以下校准例常将每个样本排成一行，做 `XW`；前面剪枝例将每个样本排成一列，做 `WX`。两者整体转置后是同一个投影，输入通道也随之从权重的列换到行。固定输入时，权重误差 `E` 传到输出成为 `XE`；若输入也从 `X` 变成 `X̃`，相对原输出还要加上游偏差，合计为 `X̃E + (X̃−X)W`。只把第一项压低，不能保证两项之和最小。

即便两层的浮点重构偏差相同，后续网络也可能放大一层的误差、抑制另一层的误差。除了在层内比较误差，可以沿剩余网络估计每层偏差对最终任务输出的影响，再用该敏感度给各层重构项加权。[EPTQ v1 §3](https://arxiv.org/html/2309.11531v1#S3)给出一种无标签近似：若损失对最终输出的二阶导与标签无关（如对 logits 的 softmax 交叉熵），且链式二阶导中依赖输出梯度与模型二阶导的项在所用数据上可忽略，才可用下游 Jacobian 和输出曲率估计各层的敏感度。论文实际加权还进一步省去输出曲率，用下游 Jacobian 的平方范数作为迹代理，经对数归一化后给各层重构项加权。这是经验近似，不是定理保证的等式。不读标签仍需要代表性输入、原模型、反向量和离线优化；它估的是校准人口上的曲率代理，不是完整 Hessian 或模型运行时的精度分配器。图像分类小规模消融只佐证加权这条分支，不批准通用 LLM 压缩或低位 kernel 提速。权重不稳定、成本过高或未见任务回归时，保留直接重构、保守位宽或原浮点路径。<!-- source-family:SF-2023-ARXIV-2309-11531 -->

同一分组里，权重幅值相近的两个输入通道也可能引起不同的层输出误差。激活幅值较大的通道会把同样的权重偏差放大。若规则的低位布局更容易被内核消费，可以把这种灵敏度纳入量化前的尺度选择。在线性层 `XW` 中，输入通道的对角尺度 `S` 可成对作用于 `X S⁻¹` 和 `S W`，原浮点线性运算在代数上保持不变。只量化 `S W` 后，重要通道可以在同一低位网格占用更多刻度，过大的尺度也会挤压同组其余通道的有效分辨率。[AWQ v1 §2.2–2.3](https://arxiv.org/html/2306.00978v1#S2.SS2)用校准激活幅值与组内归一的权重幅值生成候选尺度，以原浮点层输出的偏差选参，并校准裁剪范围。部署需要一起核对前序逆缩放、权重分组和在线反量化。同位宽质量有任务间反转，间接读址的局部开销也不能替代请求计时。校准或目标内核失配时，保留原分组量化或更高精度。<!-- source-family:SF-2023-ARXIV-2306-00978 -->

拿不到原始校准记录时，还可将样本生产本身作为离线优化：用基座保存的BN统计约束合成输入，再以量化重构梯度的邻域一致性和跨样本多样性提出校准集，最后另做量化与独立质量验收。[SADAG的受限分支](https://arxiv.org/html/2510.07018v1#S3)不读取原记录，却仍消费原模型统计；局部梯度正交不证明覆盖真实任务，最后FC与各向同性Hessian近似也不等全模型sharpness最优。其同点扰动/归一印式未闭时不能补成可执行recipe，更不能把合成邻域当隐藏真实validation的真值。BN依赖的CNN小型对照不授无BN的LLM直接迁移，部分外层仍8bit，名义2bit不是全模型统一格式。Warmup、生成器与双模型前后向、邻域/多样性、选参、量化及真实holdout回归均付费，作者生成还比原基线更慢；统计、代理或净质量费用不合时，保可信代表性/随机校准、较高位宽或原量化路径，不由data-free与较低重构loss批准真实泛化和免费压缩。<!-- source-family:SF-2025-ARXIV-2510-07018 -->

若基座本来以图文对齐训练，合成校准集还可以直接消费两塔之间的关系，而不只匹配单塔BN统计。[D4C的受限分支](https://arxiv.org/html/2511.15411v1#S3)从噪声图像与人工类别prompt出发，对随机框裁出的区域建立foreground-text正对，并将其它text和被噪声覆盖前景后的background作为负对；在前景上加入扰动，并在合成目标中加入图像平滑项，沿冻结浮点模型的反馈优化像素。随后合成图像供图像塔逐block/layer重建，原prompt复用于文本塔校准。这里foreground是合成时指定的区域，不是已识别真实物体；同一模型的对齐分数和随机背景也不认证语义真值、真实分布覆盖或隐私。

这条分支改变的是校准人口的制备与双塔消费，不能让data-free掩盖预训练模型、人工概念词表和全部合成预算。原名义W/A设置仍保首卷积不量化、文本MLP维持8bit等例外；合成样本对真实样本仍有质量差额，组件和扰动对照也不提供所有任务的因果或稳定性保证。作者CNN合成耗时高于BN基线，ViT局部较快亦不包含全部后续重建；以存储和FLOPs估出的倍率不是native低bit推理实测。Prompt制备、所有图文前后向/crop/background/扰动与像素优化、两塔重建/格式恢复和独立质量回归均付费；概念支持、位宽例外或净预算不合时，保授权代表性数据、较简单合成、更高精度或原浮点路径，不由漂亮伪图和更低重构误差批准无损、免费或服务加速。
<!-- source-family:SF-2025-ARXIV-2511-15411 -->

量化人口还可能在同一次去噪中分成masked与unmasked两类。一个受限分支让两类activation使用同一正交基的shared及各自子空间，将另一状态坐标gate为零，再消费同一份已折叠变换的静态量化weight，最后scatter回原token顺序。共用weight避免两套驻留，却不保证原计算等价：原文给出的充分条件是该状态在被关掉的子空间没有分量，此时gate后的浮点linear结果可与原计算一致；一般仍有allocation与量化误差，须由逐层重构校准和完整任务验收约束，不能把正交或单权重当无损证明。

STaR-Quant还在attention的softmax-value结果进入输出projection前，按块用paired参考与量化表示的均值/协方差拟合affine补偿，经damping、奇异值平滑及identity shrink后冻结；这不是每个去噪步在线纠错，reference保留已学变换，统计对齐也不认证原模型分布。有限W4A4对照仍损FP质量，较大块和个别任务会反退；未写清长度、步数与并发的作者速度/显存倍率不授服务SLO。状态划分、校准时间人口、基/weight、补偿与kernel须共同绑定，校准优化、分组变换/量化、scatter、补偿及回归全计费；schedule或输入支持漂移、质量或净成本不合时，重校准或保留统一变换、较高精度与原FP路径，不由固定统计签发长程稳定。<!-- source-family:SF-2026-ARXIV-2606-04945 -->

同一模态内部的 token 也不必共享相同校准权重。一个受限分支沿参考 activation 到当前 activation 的路径，对浮点与量化 block 的输出差进行积分梯度估计，再把 token 级代理用于原 channel-wise equalization 的 scale search；weight-only 与 weight–activation 的参考路径不同，这不是运行时动态分配 token 位宽。校准 artifact 因而还要绑定 reference、标量误差目标、跨 token 聚合、剪裁与权重归一规则，而不能只登记“用了梯度”。<!-- source-family:SF-2026-ARXIV-2603-17809 -->

[有限方法与对照](https://arxiv.org/html/2603.17809v1)也说明更细粒度本身不保证更好：普通任务梯度的 token 权重可比模态权重更差，误差代理则仍有任务反退。路径归因的 completeness 包含 reference 处的误差，剪裁后不再是原恒等；signed attribution 也不能直接当非负 importance 或正定曲率，原方法式、实现目标与消融口径须先对齐。这里只采用校准接口，不照搬未闭合的精确归一配方或授敏感性真值。额外前后向、积分与 scale search 属于制备成本，有限 GPU 校准时间不证明部署 latency；proxy、数值 guard、真实任务或预算不匹配时，保留较粗模态校准、成熟 activation-aware 方法与局部高精度，另验最终 artifact 和真实执行路径。

代表性校准的第一笔费用发生在选样本时，不必总先为所有候选跑模型前向。一条[受限低成本分支](https://arxiv.org/html/2603.16105v1)先规范词项，再逐次选择对已覆盖词汇集合新增最多的样本；多域时先各自产生候选池，再用轻量表示的距离选择最终集合。这把昂贵的模型相关评分换成词汇覆盖代理，却没有证明覆盖了真实 activation、稀有 outlier 或所有下游能力，也不保证贪心全局最优或固定域配额。校准 owner 须保存 tokenizer 与规范规则、原数据切片、随机起点、域组合及样本预算，压缩 artifact 仍另验真实统计、未参与校准的任务和目标 kernel；混域与逐任务均可能反退，选择阶段省时不是量化执行或完整服务提速。代理失配、任务回归或预算不利时，保留随机/目标域样本、模型相关校准及较高精度路径，不以词汇多样性批准发布。<!-- source-family:SF-2026-ARXIV-2603-16105 -->

下游算子保留浮点，不代表它仍消费原来的输入分布。量化language backbone后，送往action DiT的feature偏差可改变Q/K logits的离散程度与output projection后的residual能量；因此层选择不能仅按各层孤立重构误差决定。一个受限layout保留DiT attention projections为浮点，只量化上游LLM和DiT MLP，再将接口的logits统计、输出RMS与实际action结果分别校准；calibration buffer、teacher与模块边界必须同artifact绑定。<!-- source-family:SF-2026-ARXIV-2602-20309 -->

[有限VLA仿真对照](https://arxiv.org/html/2602.20309v1#S4)支持上述layout与统计诊断，不把统计匹配等同动作正确：部分long-task和更低位宽仍退步。原文scalar比例与施加式、clip规格未完全一致，未核实现时不能直接复制exact修正配方或宣称零运行时成本；所报LLM+DiT内存下降也不是完整服务memory、延迟或物理安全保证。代表性轨迹、离线统计与逐任务回归有成本，接口漂移、artifact或行为验收失败时，保留更高精度模块、重新校准或原浮点policy，而不由平均成功率放行所有control阶段。


局部量化误差也可按下游 function 而不只按 projection MSE 定价：在声明参照下分别测 Q/K 对 logits、V 对 attention output、MLP 对非线性输出的影响，再用 action error/bytes 提议相邻 precision 的下降；index 固定后，codebook 与 scale 另作校准。[SACQ 的受限分支](https://arxiv.org/html/2610.41408v1)因此分开误差量尺、预算分配和产物恢复。Vector-block/output-diagonal 与敏感性—covariance 独立近似不等全模型 Hessian，也不保证贪心 allocator 全局最优。<!-- source-family:SF-2026-ARXIV-2610-41408 -->

名义 bpw 可能排 codebooks/scales 与未量化模块，须另核实际 loaded memory；额外 activation INT8、packed kernel 与 CUDA graph 的收益也不能全归 weight codebook。校准集上的相对 action error 不是真实任务 reward，仿真与某些低位切片仍会反退。敏感扫描、全部 fitting/compensation、精度选择与任务/执行回归均计费；模型、轨迹、预算或质量不合时，保较高位模块、固定混精与原浮点 policy，不让 operator proxy 或小 bpw 批准动作安全与净加速。

量化后的 latent dynamics 若由 planner 反复展开，precision layout 的排序还要绑定搜索预算；同一组 paired 起点与目标下，encoder/dynamics 的位宽组合应与 rollout/优化迭代数共同验收，而不能先按固定总 bit 选出一个永久最佳 layout。[DINO-WM/Wall 的 weight-only 小实验](https://arxiv.org/html/2602.11882v1)中，mixed INT4 相对 uniform 的方向在严格 planner 预算下翻转，初轮差异的区间亦包含零；这只支持模块精度与 planner 预算的条件耦合，不认证 encoder 永远应更高精度。模型权重压缩、实际 low-bit kernel 与全 planning latency 是不同证据，额外搜索、dequant 与校准仍付费；任务、预算或轨迹分布改变时重新回归，并保留 uniform、局部高精度或原浮点模型，不从一个位宽或 bootstrap 读数授全 world-model 部署保证。<!-- source-family:SF-2026-ARXIV-2602-11882 -->

同一位宽与格式下，也可先保存不同量化器产生的候选，再逐模块在当前拼装模型上比较最终 next-token 分布，而不只比较局部重构或 hidden similarity。无标签模式只接受校准 KL 下降，静态导出被选 codes、scale/zero-point 及必要输入变换；格式或跨层变换不兼容时不能任意交换。校准单调与一遍贪心不保证未见行为、全局最优或所有任务更好，加入有标签答案目标又改变了选择合同。候选制备、驻留、全词表 reference cache、多次完整 forward、packing 和独立回归都付费；目录压缩也不等实际 kernel/SLO 收益。Bank、目标或净预算失配时，保留单一成熟量化器、较粗决策与更高精度，不由更低平均 KL 批准无损或安全。 [受限机制与证据](https://arxiv.org/html/2610.29302v1)。<!-- source-family:SF-2026-ARXIV-2610-29302 -->

部分上游已经量化时，当前层实际输入 `X̃` 与原高精度输入 `X` 还定义了两种不同的重构参照：只追 `XW` 可以补偿上游偏差，追 `X̃W` 则保留当前输入下原权重的响应。一条 weight-only 校准分支将目标设为 `Y*(μ)=(1−μ)XW+μX̃W`，再用 weight-drift 正则约束偏离原权重的代价，显式选择补偿与响应保持的折中；这不是把 activation 一起量化，也不证明一种目标在所有层更好。逐列近似舍入还可保留包含 greedy 路径的多个候选，各自维护 residual buffer，再按同一目标评分，不能因称为联合目标就授全局最优。[有限 W3/W4、A16 对照](https://arxiv.org/html/2602.08376v1#S3)仍有任务退步，Qwen3-8B W3平均68.08低于AWQ的68.65；候选 buffer、scoring、校准样本和超参数搜索都增加制备费用，质量改善也不是实际 serving 加速。目标身份、候选轨迹或校准人口不可靠时，保留成熟PTQ、较简单单路径和敏感层高精度回退，再独立验收完整artifact与执行预算。<!-- source-family:SF-2026-ARXIV-2602-08376 -->

逐层校准还可以把重构对象从单个线性输出推进到 residual 相加后、下一 RMSNorm 真正消费的子层状态。只追 `XW` 或当前量化输入下的线性响应，在上游误差很小或准备预算紧时仍简单有效；误差已沿 residual 累积时，一条[受限校准分支](https://arxiv.org/html/2509.06297v1)在输出 projection 的目标中加入原始与当前 residual 的差，再以归一后的子层输出约束近似。冻结 RMSNorm scaling 后，可将这份 surrogate 改写为修正权重目标交既有 activation-aware 量化器；冻结时用原权重替代待求量化权重，是近似而非原非线性目标的精确闭式解，可逆/正则化条件也不能省去。补偿过强可退步，局部误差较低不保证最终 PPL、各任务或所有位宽都更好；主文与 pipeline 的 residual scaling 记号不合，不据此补可执行配方。原始/当前 activation 与 residual、Norm 位置、校准人口、修正强度及量化器须共同绑定，前向统计、矩阵求解、超参数迁移/追加搜索、packing 和完整质量/执行回归全计费。样本、数值条件、目标或净成本失配时，回退原线性重构、成熟 PTQ、较低补偿或敏感层高精度，不由更接近局部 consumer 批准全模型最优或 serving 加速。
<!-- source-family:SF-2025-ARXIV-2509-06297 -->

校准目标还可以显式加入行为条件，而不只重构无条件 activation：先在已对齐模型各层冻结 benign/harmful 的 sparse-logistic probe，再调整量化 scale/clipping，使 benign 样本保持局部重构、另一类样本向该 probe 的指定 margin 分离。[Q-realign 的受限分支](https://arxiv.org/html/2601.08089v1)以几何 probe 作为训练代理，不需要把安全回复当逐 token target；proxy、两类校准人口、loss 与来源 checkpoint 因而都属于 artifact 身份。分类可分不证明拒绝或最终输出安全，更不能从类间距离恢复“真实安全机制”。<!-- source-family:SF-2026-ARXIV-2601-08089 -->

同格式 reconstruction-only 对照支持局部行为目标的作用，但只用另一类目标、不保 benign 重构时，低 harmful score 可伴随 incoherent 输出；激进 W4A4 也出现质量坍塌。证据限 LoRA 更新后的有限模型、三次运行与 A6000 校准，accuracy 仍有代价，不能授普遍恢复或端到端安全。Probe 构造、类条件校准与回归有额外预算，实际 kernel 吞吐另验；模型/人口漂移或质量失败时，保留原已对齐 checkpoint、更保守位宽、常规校准和独立行为测试，不把更低分数当可用产物。

<!-- semantic-body-binding:SF-2026-ARXIV-2609-33923:start -->
无校准数据时，随机probe可以给线性量化误差Δ的平方Frobenius范数作无偏trace估计；误差谱分散时其方差较小，却仍只测isolated tensor。把输入secondmoment与后续固定线性映射加入，估计目标才变为加权误差能量；实际网络的非线性、残差和cosine归一又改变所测对象。因而“isolated估计准”“层重构目标准”与“按该分数分位宽得到完整模型质量好”须分别验证，不能用同一个calibration标签授三种结论。

[ProbeQuant v1 §3–4.6](https://arxiv.org/html/2609.33923v1)中，输入传播与独立重采probe给不同排序，切换后可能损坏目标估计；即使realactivation局部目标更准确，同预算分配仍可输给包含block下游权重的信号。结果仅属有限模型/格式对照，不证明block代理普遍最佳。Probe、逐候选层执行、manifest与guardrail都有离线成本，保留embedding/head/metadata的比例预算也可能低估实际大小；近似greedy不授全局最优或HBM保证。目标/统计不稳或质量失败时扩大代表性校准、提高局部精度或回uniform/成熟PTQ，并按实际文件、完整成本和held-out质量验收。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-33923:end -->

代表性 calibration pool 已固定时，小预算样本选择仍有两个不同目标：单个样本的 variance/PPL 高，不保证多个样本共同暴露量化最敏感的通道。一个分支先 profile 候选池的 outlier-channel 激活，再按参考幅度与 weight-column norm 加权，贪心选择能够增加互补 channel coverage 的样本。通道 scale 决定怎样编码已见范围，样本选择决定校准过程看见哪些范围；两者应分别版本化 pool、threshold、coverage weights、sample membership 与目标量化 artifact。<!-- source-family:SF-2026-ARXIV-2604-24008 -->

覆盖更多已知通道不能创造池中缺失的部署切片，也不能保证 downstream accuracy。[exact-v1 §3–7/Appendix I–J](https://arxiv.org/html/2604.24008v1)的 `1−1/e` 只约束带基数限制的 weighted-cover 目标，stylized channel surrogate 不是实际 loss/Frobenius 上界；mean+6σ 阈值也是启发式。作者 10k pool 的 profile 约 15 分钟 A100，随后 CPU 选择虽短仍不是免费；INT4 AWQ/GPTQ、有限 7B/8B 模型和预算结果不支持任意位宽/数据。Pool 或通道权重漂移、敏感切片不达标时，扩大/分层校准、重新 profile 或局部高精度回退；简单稳定分布仍可沿用随机代表性样本。

逐列舍入不必只理解为“把当前误差补给剩余权重”。固定线性层的校准矩阵X、整数网格与列顺序后，目标是让Xv接近Xw；X满列秩时，X的列生成数据空间中的格，量化便成为在格里寻找接近Xw的点。写成QL分解，L的逆给出参数空间的补偿方向；在数据空间逐次选择最近平面，再减去已选格向量，得到相同的整数坐标。投到剩余列空间时丢掉的正交分量不参与后续选择，这解释了两种过程为何一致，而不是把逐坐标round误称为独立最近舍入。

[GPTQ与Babai的受限等价证明](https://arxiv.org/pdf/2508.01077v1)针对固定网格、顺序和实数算术；列相关时可增广为[X; sqrt(lambda) I]，但这同时加入权重偏离代价，不能视为不改变问题。最近平面是近似CVP，不保证全局最优整数解，有限bit clipping、动态scale、浮点分解与整模型任务质量也不由该等价自动保持。它提供检查补偿、列顺序和正则身份的解释，不证明格基约化必然更便宜或适合现有kernel；校准、分解、基变换及独立质量/执行回归仍计费，条件不合时保成熟GPTQ、较高精度与已验格式。

改变列序又是另一个问题。[OPTQ 的固定校准矩阵分析 §3.2](https://arxiv.org/html/2508.04853v1#S3.SS2)当列处于一般位置、剩余子矩阵仍满行秩时（至少剩下 `m` 列，`m` 是校准矩阵的行数），用剩余子空间的条件解释为何可优先处理较大范数的列。这支持启发式，不证明逐例最优顺序。正阻尼稳定分解，但当阻尼远大于校准矩阵的曲率尺度时，非对角耦合相对消失，补偿趋近各坐标独立舍入。这个反例只限定固定校准矩阵和无 clipping 网格上的重构；选序、定标与分解都要计费，有限格式的饱和、任务质量和 kernel 结果仍需另验。<!-- source-family:SF-2025-ARXIV-2508-04853 -->

校准目标还留下一个统计问题：量化误差向量本身由校准样本决定，不能把小 empirical reconstruction loss 直接当成未见输入的 population 保证。OPTQ 的受限分析把校准矩阵增广为 `[X; sqrt(λ) I]`，为样本没有覆盖的方向加入正则预算，并使逐列补偿的 tail least-squares 满秩。其同分布结论要求独立同分布的校准与测试输入、几乎处处有界范数以及足够大的 `λ`；另一结论针对固定 `X` 的随机舍入，只要求测试分布有限二阶矩，概率来自舍入而非校准抽样。这两种证据权限不能合并为 deterministic OPTQ 在任意分布漂移下的保证。[必要假设：Theorem 3.1／Corollary 3.4／§4.1](https://arxiv.org/html/2609.31560v1)

正则保护未见方向，也会加入新的误差项；过大并非免费，经验 `β` 与用样本二阶矩替代 population moment 仍依赖选择和浓缩条件，不能直接得出通用 optimal `λ`。该理论使用无 clipping 的舍入网格，有限维 Hadamard／ReLU 实验中的误差代理也不是完整 LLM 任务质量或硬件吞吐。实际 artifact 仍要独立检查 clipping、分布、格式与敏感任务；条件失配时扩大／分层校准、重新定标或提高局部精度，而不是用理论界代替真实质量验收。它细化校准的可外推条件，不取代前面的 coverage 选择，也不承诺新的低比特 kernel 收益。
<!-- source-family:SF-2026-ARXIV-2609-31560 -->

#### 校准深度必须覆盖共享权重实际被调用的次数

同一组权重在 recurrent depth 中反复使用时，校准还要覆盖“第几次进入运行图”，而不只是输入来自哪个数据集。残差 core 的 identity path 与没有这条保护的 loop entry 对舍入反馈不同：entry 的 state/embedding 误差可以在后续循环重新进入，局部 Jacobian 只诊断附近传播，不能证明整个非线性循环收敛；状态有界甚至到达固定点，也可能稳定在错误答案。只用 step 0 的 Hessian 看不到后步激活方向，固定高精度参考轨迹上的跨步 `Σ H_t` 可以扩大重构目标的覆盖，却仍不是实际量化闭环的可靠性保证。[LoopPTQ §2–6 的运行图与受控反例](https://arxiv.org/html/2609.30820v1)

增加 step-0 样本或 damping 不会自动创造后步 covariance，后步 rank 更高也不等于任务质量更好：阈值、样本数和参考状态共同决定这个诊断。跨步采样须计额外前向与统计成本，并区分固定 bf16 trajectory、量化 trajectory 和真正部署 artifact；不同 PTQ 目标及 loop 架构不能套用同一病因。作者多架构模拟与 Huginn/A100 的有限 Marlin 短 forward 支持局部质量/成本取舍，不支持生产 serving SLO 或全闭环修复。Entry 保持高精度、重新采样实际可达状态、简单 RTN 或 bf16 回退都应保留，rotation 与局部精度策略也要重新验收，而不是按 rank 单指标自动放行。<!-- source-family:SF-2026-ARXIV-2609-30820 -->

在 masked diffusion 中，同一去噪步也可能遇到不同的已揭示比例，所以覆盖了时步，还不等于覆盖了该步会读到的状态。[受限 DLLMQuant 对照](https://arxiv.org/html/2508.14090v1#S3)先按去噪时段和已揭示比例分层抽取校准状态，再在静态权重重构时按同一状态内各位置的 mask 身份和模型置信代理加权。前者决定哪些状态进入校准，后者决定如何计入已采状态里各位置的重构误差；重权不能找回漏采的状态，置信也不是正确性。局部重构改善不保证误差不会沿量化后的去噪轨迹累积。轨迹采集、统计和权重重构都须计费，并用高精度对照核完整生成质量，另测实际低位执行；代表性、质量或净费用不合时，保留较简单的跨步校准或回退高精度，不从局部消融推断准确率保证或运行时加速。<!-- source-family:SF-2025-ARXIV-2508-14090 -->

递归state的低位存储还不同于一次写入后反复读取的KV：每个新token都会反量化旧state、执行更新再量化，早先舍入误差因而与新误差共同进入下一次读出。[LoReS的受限分析与控制](https://arxiv.org/html/2611.01864v1#S4)据此把value侧分组、较慢遗忘分量的精度保护与随机舍入放在同一合同中；条件无偏可在固定更新operands下消去跨步误差项的期望，却不认证自由生成的整网络无偏或逐次误差界。动态scale也由已有误差污染的state估计，可能形成网格变粗的反馈，所以降低一次量化误差的rotation不保证长decode更好；完整精度state提供的oracle scale只是诊断。校准要分别固定写入频率、轴/scale、decay与rounding版本，再验真实输出长度及完整生成，不用短teacher-forced loss或长输入短回答批准任意长续写。Scale/元数据、RNG、Q/DQ、调优和全部质量回归均付费，少state字节也不消hybrid显式KV；慢遗忘、统计或净质量费用失配时保高精度state、较短生成和已验量化路径，不由局部衰减界、8bit或算子倍数批准无损历史与服务SLO。
<!-- source-family:SF-2026-ARXIV-2611-01864 -->

跨步统计覆盖之后，还要区分“减少校准样本”与“减少被评价的执行深度”。共享量化权重和变换在循环中反复使用时，候选的浅层排序可能与目标深度的最终预测 loss 排序相反；即使每步局部误差较小，也不能批准该候选。可固定目标 recurrent depth，让每个候选完整执行，再逐轮向幸存者分配更多嵌套校准窗口，并复用已经计算的 loss；权重与变换仍跨步共享，动态 activation scale 则可随输入改变。<!-- source-family:SF-2026-ARXIV-2610-05265 -->

[受限全深度选择证据](https://arxiv.org/html/2610.05265v1#S3)支持这条校准接口，不保证逐轮淘汰一定保留最优候选：其 regret 界依赖固定候选集与未被日程自动认证的估计误差，浅层反转也不是所有模型都会发生。较少窗口降低的是准备预算，不是部署时少执行循环；候选构造、筛选与最终 artifact 都计费。有限模型有 W4A4 质量反退，packed kernel 对照还存在数值不一致与实现配置差异，不能把模拟量化质量拼接成等预算 serving 加速。深度、人口或数值路径不相容时，扩大校准、保留更多候选、局部高精度或原浮点回退，并在真正目标执行路径重验质量。

固定全精度参考一次得到的curvature，不一定继续代表逐块量化后的模型。一条局部重构分支以当前partial-quantized输入为起点，在每个Transformerblock重新采集gradient与近似Hessian；多数block对齐输出MSE，末block对齐分布KL，再把逐列舍入补偿与first-order更新合用。通过Cholesky递推维护gradient–inverseHessian积，可避免每列重新反演，lazybatch则摊薄后续列写回；这增加backward、gradient统计与辅助矩阵成本，不是部署runtime的免费精度恢复。

直接first-order补偿可能离开局部Taylor近似可用区域，因此可按估计loss预算缩小该分量，再在当前block校准阈值；估计预算、近似Hessian和row-wise共享scale都不能认证真实非线性loss有界。更多刷新阶段也可能质量反退，作者校准显存和时间高于GPTQ，局部质量改善不证明Serving收益。刷新、分组、tuning数据及预算须随artifact绑定；代理失配、校准成本过高或任务回归失败时，保留较简单GPTQ/RTN或局部高精度，而不借trust-region名称签发全模型稳定保证。[方法与反例](https://arxiv.org/html/2609.31009v1) <!-- source-family:SF-2026-ARXIV-2609-31009 -->

对扩散/Flow 的跨时步执行，activation 精度选择与静态 weight 校准还应分责。一条受限分支以 gradient-squared Fisher 为 signal，在 layer/timestep 上选择不同 activation bit；有限 beam 先筛候选的 bit-average 与重构误差，再用小 batch 生成质量选方案。权重不按时步保存多套，而用 Fisher 的时间权重聚合 `Σ α_t X_t X_tᵀ`，或等价的 `√α_t X_t` 特征，形成静态校准矩阵。这个接口让“哪些时步采用什么 activation 精度”与“同一 weight 如何覆盖时步人口”成为不同 artifact 字段，不等于只把每步 Hessian 无权求和。 [必要机制与对照](https://arxiv.org/html/2602.09883v1)。<!-- source-family:SF-2026-ARXIV-2602-09883 -->

Fisher 和 beam 都是代理：平均 bit 未按参数/FLOPs 或物理 bytes 加权，有限非支配筛选不保证全空间最优，最终质量选优调用仍计成本。部分质量维度和组件对照反退，理论 model-size/FLOPs 也不能认证 runtime kernel 吞吐；原文 bit 比例的字面平均3.6与声称3.1不一致，不采用精确节省换算。校准、选型、metadata 与部署执行须联合验收；时步统计漂移、低位 kernel 不支持或净质量/费用退步时，保留较简单跨时步校准、统一精度或局部高精度，而不把搜索成功当作实际 serving 保证。<!-- source-family:SF-2026-ARXIV-2602-09883 -->

即使用统一位宽，扩散去噪也有两套尺度。[DiTAS v1 §3.2–3.4](https://arxiv.org/html/2409.07756v1#S3.SS2)从校准轨迹的时步、样本和位置取每个输入通道的激活峰值，结合相应权重轴的峰值，为该层定一份跨时步的平滑尺度。输入乘逆尺度，权重沿对应输入轴乘正尺度，未量化的线性乘积因此保持。部署时仍按当前激活张量动态求整数 scale，当前张量的取值范围与离线平滑参数是两回事。逆尺度只在兼容的生产者上折叠，原稿的 FC2 仍在线平滑。单时步校准在受测 DiT 的 W4A8 生成中明显退步，跨时步平滑改善 FID，完整方法仍未恢复浮点结果。绑定校准人口、采样时步、折叠位置与动态量化接口，重验完整生成质量和真实执行开销；场景或后端不合时，保较高精度或已验校准。<!-- source-family:SF-2024-ARXIV-2409-07756 -->

固定 PTQ 产物之后，还可以在采样时补偿反复进入去噪器的轨迹误差，而不为每步再选择 bit 或准备一套权重。[一个受限的扩散补偿分支](https://arxiv.org/html/2508.12094v1#S3)用高、低精度预测离线拟合随时间步和通道变化的系数；在线保留上一次求值的噪声输出，与本步输出一起估计并抵消累积偏移。推导先局部线性化、近似忽略输入 Jacobian，再截取相邻项；这不是证明较早误差不会传播，也不保证换 solver 或步数仍有效。视频对照中画面指标能改善而主体一致性仍未回到浮点，故应绑定 sampler 日程、量化配置及校准人口，连同离线拟合、上一份输出驻留、在线变换和整条生成轨迹验收。准确度或总费用不合时，保留原 PTQ、较高精度或浮点，而不是把局部补偿换算为无损及服务净加速。<!-- source-family:SF-2025-ARXIV-2508-12094 -->

### 训练、恢复与导出必须保留同一数值身份

PTQ/QAT 的基础区别已经确定，但低位训练还可能改变结构、辅助支路、随机舍入或多精度约束。需要逐项说明哪些容量只服务训练、哪些算子必须导出；训练时看见的函数若与部署 consumer 不同，保存一个低位 checkpoint 并不能闭合这条链。

即使部署使用同一种非对称均匀量化格，训练的参数也未必该直接选导出时的 scale 和偏移。改变步长会一起改变跨度和端点的有效位置，改变偏移则移动网格；改用上下截断端点作为可学习量，可以分别控制两侧，但映回含舍入的整数零点后仍有离散边界。[非对称 QAT 的首版比较 §3／附录 A](https://arxiv.org/html/2404.16898v1)在同一前向格上比较直接学习尺度和偏移、学习两个端点、以及按参考端点的幅度乘可学习系数。直通梯度下，三种坐标给同一批样本不同更新方向和尺度，不能因前向能相互换算就沿用相同学习率或优化器状态。冻结权重的 GPT-2、OPT 对照显示独立端点或相对尺度在部分设定更稳定，也有独立端点退化或走得慢的条件；对称范围较简单，不自动继承这些排序。恢复训练需保留所用坐标、初始范围与优化器状态；导出只交冻结步长、整数零点及舍入等执行约定，并以实际 consumer 重验。不需要学习范围或数据稳定时，固定校准或对称设计仍是低成本基线。 <!-- source-family:SF-2024-ARXIV-2404-16898 -->

极低位宽还可能要求改变被量化的计算结构，而不只在原点积上重选scale。归一Attention可先写成自身Value加上与其它Value的加权差；二值边丢掉细权重后，一条[受限视觉分支](https://arxiv.org/html/2507.02222v1#S3.SS2)保浮点scaled shortcut、加局部负group-convolution差分，并在Q/K产生前分别投影Haar低高频，以补偿粗读取丢失的信息。原归一式的代数等价不延伸为二值网络精确等价，局部频带也不保证语义完整；这是一份需训练的新模型/执行图，不能对旧checkpoint免费热换。小型视觉分类对照仍明显低于部分浮点结果，训练阶段和architecture不同不作同预算因果，BOPs除以64再加FLOPs也不是硬件时延。频带分解、额外投影/差分、浮点旁路、训练与真实kernel回归全部付费；任务、精度或净预算不合时，保较高bit/敏感层浮点与成熟PTQ/QAT，不由一bit标签或分类提升批准整网原生二值和LLM服务加速。<!-- source-family:SF-2025-ARXIV-2507-02222 -->

固定名义位宽之后，离线选择仍可以是“每层用哪一种PTQ算法”，而不只给不同层分配bits：候选量化层消费前一层已经量化后的输出，分别与完整浮点路径的本层target计算CKA，再贪心保留最高相似者并推进两条输入流。[CALM的受限对照](https://arxiv.org/html/2512.16282v1#S3.SS2)因此增加了逐层算法/候选池/校准人口的artifact身份，CKA只作表示代理，不认证任务质量或全局最优。有限W4A8对照仍有相对浮点和其它算法的分项反退，原文Qwen型号与预测3-bit表的口径不用于扩大实测结论。多候选校准、混合kernel/layout、packing与完整任务/执行回归均计费；同bits/group不能保证融合、内存访问或延迟不变。代理、后端支持或净质量费用不合时，保单算法PTQ、敏感层高精度与原已验artifact，不由较高CKA批准免费异构部署。<!-- source-family:SF-2025-ARXIV-2512-16282 -->

QAT也可冻结预训练weight，只更新activation量化的scale等少量因子：从PTQ统计初始化，让round/clamp的近似梯度穿过完整模型，以语言目标选择截断与分辨率。[SASQ的受限路径](https://arxiv.org/html/2512.14481v1#S4)没有更新W，却仍通过输入相关的量化、饱和与反量化改变网络函数，不能据冻结权重认证原能力保持，也不把联合训练叫全局最优。它的长生成配置还在Prefill用静态per-channel、Decode用动态per-token/per-tensor，故不能将静态因子收益推广成全阶段无在线统计或纯整数部署。应共同冻结W及其编码、activation轴/scale/clamp、训练人口和阶段切换，分别验PPL、长生成任务和真实consumer；较好语料PPL仍可伴随数学准确率明显下降。完整基座、所有因子训练/校准、动态生成量化、导出及独立任务/kernel回归均计费，少量可训练参数和两A800约15小时的13B训练不是零成本或已测端到端吞吐。分布、生成长度、格式支持或质量—预算失配时，保动态校准、敏感部分高精度与成熟PTQ/QAT，不由固定W、局部PPL或静态名称批准普遍无损和无浮点NPU支持。<!-- source-family:SF-2025-ARXIV-2512-14481 -->

Forward接近低位网格的强度也可成为训练时钟，而不是从第一步便完全fake-quant：保FP32 master与直通梯度，让原值和量化反量化值按共同系数混合，warmup后逐渐增加低位扰动；另按运行分位数周期性裁剪权重尾部，再估scale。[Quant-Trim首版的受限训练分支](https://arxiv.org/html/2511.15300v1#S3)用这两种控制准备产物，裁尾不是删除权重或永久冻结，range估计、裁剪与混合也不是同一个状态。应共同保存量化点/粒度、EMA统计、裁剪时钟、混合日程与最终导出规则；部分Transformer配置仍保高精度attention scores或未到全混合，不由INT8训练名称批准全部算子整数化。

同一ONNX checkpoint只减少重复训练，不使vendor compiler对scale、activation和fallback取得共同解释。受测W8/ABF16与W8A8、on-chip功耗与含CPU decoder的请求时间必须分开；主文和伪码的裁剪频次不齐，也不补成完整执行配方。有限视觉模型的logit误差/局部准确率与原参考分数不能证明全backend无损、所有任务收益或全板净省，训练浮点近似仍须逐device验质量和真实kernel。原预训/蒸馏、分位数采样、全部QAT/日程搜索、编译校准和host搬运回退均付费；范围、coverage或净质量费用不合时，保设备专属校准/产物、更高精度与成熟PTQ/QAT，不让硬件中立的文件替代部署验收。

<!-- source-family:SF-2025-ARXIV-2511-15300 -->

让forward模拟量化再用直通梯度只是一个合理近似；另一条分支直接改变被优化的目标，把量化权重下的loss换成随机舍入分布上的期望。无偏性、分布连续且局部有界、可表示固定点上舍入退化为原点等条件，使期望目标连续并保留原量化问题的最优值；它不保证所有连续参数极小点相同、优化能到全局最优或网格边界处处可导。二次loss下，期望精确增加半个Hessian与舍入协方差的迹；非线性网络改用二阶截断和Gauss–Newton，进一步用停梯度的empirical Fisher并调正则权重时，已是另一层近似，不能继承精确期望的全部保证。[LOTION的受限v1](https://arxiv.org/html/2510.08757v1)在150M/300M语言模型上用FP32计算模拟权重量化，不证明原生低位训练速度、activation量化或完整Serving收益。曲率估计、正则训练、学习率/权重搜索和独立导出质量回归都付费；格式、曲率代理或总质量成本失配时，普通STE-QAT、PTQ与较高精度仍是合理退路。

<!-- source-family:SF-2025-ARXIV-2510-08757 -->

量化友好的浮点产物也可通过预先训练一片有舍入余量的区域形成：为每个weight保留两个端点，用逐坐标独立的随机插值系数训练任务loss，再按midpoint的每层absmax scale惩罚端点间距不足的位置，最后才对midpoint量化。[QLS的受限分支](https://arxiv.org/html/2606.25087v1#S3)中的‘subspace’因此是逐坐标区间组合，不是一条全模型共用系数的直线。理想无clipping的最近舍入下，间距至少一个scale只保证量化midpoint落在该区域；平均采样loss与soft penalty不保证整个区域都低loss，单层共同系数扫描也不验证任意坐标组合无损。权重训练不经round/STE仍是bit目标参与的from-scratch训练，不是普通checkpoint免费PTQ；有限CNN对照的低bit ImageNet同epoch可弱于LSQ，延长训练或再作LSQ需另付预算，activation路径也仍可用STE。双端点及optimizer状态、采样/scale/正则、全原训练、逐bit搜索与导出/任务回归全部计费，未验大Transformer或低bit kernel不授LLM净速；量化质量、准备费或执行支持失配时，保成熟PTQ/STE-QAT、较高精度与原checkpoint，不由落在浮点训练区域批准全任务无损与Serving SLO。
<!-- source-family:SF-2026-ARXIV-2606-25087 -->

PTQ 的起点还可由一组晚期 pretraining checkpoints 平均而成：平均权重降低噪声，却让参数滞后于最新轨迹；两者对不同 bit width 的量化损失可能不同，较好的浮点 checkpoint 不自动是较好的低位起点。[受限权重平均分析](https://arxiv.org/html/2610.05329v1)在固定窗口内平衡 mean age 与噪声权重平方和，量化理论还依赖 isotropic/不相关噪声、固定校准矩阵及无 clipping 等简化 GPTQ 条件，不能当真实 groupwise GPTQ/AWQ 的普遍定理。所测 OPT 配置中 W2/W4 排名可反转，某些偏重新近权重的设置也退步；EMA 在更大窗口只有近似关系。全部 checkpoint 保存/读取/平均、重校准与逐 bit 的独立任务验收均计费；轨迹假设、低位质量或总费用不合时保留原 checkpoint、普通 LR decay 或较高精度，不由较低浮点 loss 或平均 PPL 批准所有量化产物。<!-- source-family:SF-2026-ARXIV-2610-05329 -->

低位权重也可把预算分给 SVD components，而不只给原 channel 或 layer：在固定 block 总预算下学习因子及可微 bit proposal，取整后分配剩余位，0bit 同时删除对应分量。离散 rounding/STE 因而属于校准路径，不是推理时免费寻找最佳 rank。[DBW 的受限对照](https://arxiv.org/html/2610.06026v1)在相同协议下优于所比启发式，但极低 bit 仍远弱完整精度；按 bit 分组执行多个 GEMM 和部分和累加，会让短序列 launch 成本与长序列收益相反。SVD、因子学习、预算校准、packing 与全部 GEMM 都计费，不能由名义 1.61bpw 或局部矩阵速度批准无损模型和全请求加速。分量支持、量化质量或目标长度净费用不合时保留较高位宽、普通 PTQ/低秩分解及原 checkpoint。<!-- source-family:SF-2026-ARXIV-2610-06026 -->

QAT的训练输入也可先按固定teacher的类条件行为选择，而不只挑增强后teacher分类更准的方案：比较同一类内单样本预测相对类均值的多样性，再同时惩罚该均值偏离真实标签，把二者的代理分数用于排序候选augmentation，随后才训练低bit student。[一项受限QAT/KD对照](https://arxiv.org/html/2509.03850v1)采用这条输入选择接口，不把teacher预测多样性认证成保标签、student最优或量化无损；多标签混合权重/归一化的原式与文字未闭，不照录完整recipe。所选候选并非每个网络/数据集最佳，teacher质量、额外label loss与初始化也会改变收益，单例可视化不能独占迁移因果。候选/标签人口、teacher及量化器/位宽、student目标与全部训练预算须共同保存，两次dataset扫描、候选搜索、蒸馏/QAT、导出和实际执行回归都计费；代理、旧任务质量或净费用失配时，保留简单增强、原QAT/PTQ与较高精度，不由局部准确率或少一次teacher训练签发Serving收益。
<!-- source-family:SF-2025-ARXIV-2509-03850 -->

继承高精度checkpoint做ternary继续训练时，还要把scale更新规则作为训练状态，而不从scratch三值训练的可行性直接借兼容保证。一个[受限Mamba2对照](https://arxiv.org/html/2606.18114v1#S3)只量化in/out projections、保SSM/conv等高精度，以latent权重和STE做QAT；learned scale出现高zero比例时，每forward重算group absmean是受测更稳的分支，不是固定常数，也不证明zero增大必然使absmean下降的通用反馈定律。量化误差进入递推后，少数scalar输出hook无效只排该测试，不能证明任何pointwise修正皆无用；TV比接近独立基准亦不认证真实state独立。应分别保存latent、scale rule/组、三值codes与未量化部分，验PPL、下游任务、真实驻留和部署算子；同一层选择可改善PPL却损任务，极少CPT仍有明显质量缺口。浮点基座/teacher、QAT与latent状态、packing/kernel及独立回归全付费，名义压缩不等当前模拟训练省显存或已有专用kernel净速。Collapse、导出或质量不合时，保recomputed/已验固定scale、敏感部分高精度与原FP模型，不由三值名义位数批准无损SSM或所有模型加速。<!-- source-family:SF-2026-ARXIV-2606-18114 -->

三值PTQ还可把“怎样分配符号”与“符号怎样重构”分开校准：每group学习center/scale/threshold，以变换后的权重提出ternary assignment，实际反量化却只保存scale乘三值码、不把center加回；先软化再hard，并在多层window中对齐输出。[CAT-Q的有限对照](https://arxiv.org/html/2606.26650v1)支持这份校准分支，不使代理中心成为新执行bias或软阶段自动保证hard质量。五项commonsense均值仍有损失，附录hard math/coding可灾难退化；不同calibration的CAT-Q+不认证默认已修复，未标模型的表也不补名。512×2048唯一tokens还被60epoch/window反复消费，高精底座/选参不能漏费；nominal1.58bit亦不含scale、保高精router/activation与packing。CPU TQ1_0和GPU TQ2_0局部部署case是不同格式，不拼同质量端到端速度。全校准、转换、真实payload/kernel和独立能力回归均付费；推理/编码或质量门不合时保更高bit、敏感部分高精度和原FP模型，不由少unique tokens或低weightmemory批准所有任务无损与服务SLO。<!-- source-family:SF-2026-ARXIV-2606-26650 -->

普通 ternary QAT 用高精度 latent 更新三值权重，零区在 forward 中仍输出零；保留这条简单量化路径，在质量足够时可以避免辅助状态。当零区更新成为瓶颈时，一条替代训练分支让这些 latent 同时形成输入无关的残差：设线性层权重 `W` 为 `m×n`、输入 `x` 为 `n` 维，量化器按所选 scale/阈值确定第 `j` 个输出通道的零区索引集 `D_j`，以辅助系数 `lambda_ji` 定义 `C_j(W)=sum_{i in D_j} lambda_ji*w_ji`，得到 `y_j=sum_i Q(W)_ji*x_i+C_j(W)`，输出仍为 `m` 维。固定零区成员时，辅助项提供直接梯度路径，但原 ternary 路径仍用 STE 近似；阈值切换及 scale 选择不因此得到真导数或普适收敛保证。输入近似对称也不使这一分支与含 `sign(x)` 的补偿逐输入等价，它改变了待训练模型，而非无损折叠原算子。[必要机制与边界](https://arxiv.org/html/2509.23809v1#S3) <!-- source-family:SF-2025-ARXIV-2509-23809 -->

这个辅助容量也必须进入部署 artifact。训练中 `W`、零区与系数可能改变，只有冻结最终配置后才能预计算逐输出通道的 `C`；导出需共同保存三值 codes、scale、该 channel bias 及 packing/layout，并让匹配的 consumer 真正加上 `C`，不能只导三值码而丢掉训练分支。低位权重的理论信息量不含这些元数据、activation LUT 构造和 bias 加法，论文的 CPU LUT 路径也不证明 TensorRT 或其他 kernel 已支持它。辅助强度/阈值选择与训练有成本，过强的 bias 可能支配输出，局部质量改善不能保证每个任务或端到端净收益；应分别验任务切片与实际存储/执行费用，失配时保留普通 ternary QAT、敏感层较高位或原高精度方案。下面的 codes 导出一致性检查仍适用，但不能替代这份完整算子身份的验收。[导出职责与有限对照](https://arxiv.org/html/2509.23809v1#A3) <!-- source-family:SF-2025-ARXIV-2509-23809 -->

同一批权重需要同时压低位宽和非零率时，还可以让量化格本身分配零区，而不固定按幅值裁出一张外部 mask。以对称量化为例，前向先从绝对值中扣去可训练的零区余量并截断到非负，再按非零均匀级距取整、截幅和还原符号；扩大零区会改变同一有限码本中零与非零值的划分，而级距另决定非零近似误差。这与在固定零区另加输出 bias 不同，也不保证达到某个稀疏率：最终的非零位置依真实权重和导出舍入而定。训练仍保实数 latent，以 STE 近似跨过舍入等门；零位还可能恢复，不能拿这个梯度当离散算子的真导数。[CoDeQ 的受限对照](https://arxiv.org/html/2512.12981v1#S4)中，作者名义位操作量下降也能伴随准确率退步；比例不含索引布局、kernel 与真实访存。应冻结零区、级距和 codes 的生成口径并核最终 artifact，分计稀疏格式/元数据和实际执行；阈值、质量或净成本失配时，保固定格 QAT、普通剪枝与较高位宽，而非把训练稀疏率当部署收益。<!-- source-family:SF-2025-ARXIV-2512-12981 -->

QAT 的在线 forward 还不能替代导出验收。高精度 latent 刚跨过 ternary 阈值，保存时的 bf16 cast 可把它送回原舍入格；scale 重算与 ties-to-even 也会改变代码。因此应保存训练后端实际产生的 codes，逐坐标比较部署 codes，再分别验输出格式和任务结果。换后端重算量化器未必复得相同代码。

[Ternary 导出审计 v1](https://arxiv.org/html/2610.07853v1)支持直接保存 codes，或在固定 exporter 下有界调整输入并检查全码一致；后一分支增加精确算术、scale 补偿与失败回退，没有通用收敛保证。code 相同仍不等逐题答案相同，strict 与 last-number 评价可反向；有限 dev/trajectory 的非劣不是零损失或 integer kernel 验收。原训练量化路径、高精度 latent 和独立导出回归须保留，不由较高精度名称自动推导更好部署。<!-- source-family:SF-2026-ARXIV-2610-07853 -->

联合向量量化还可以把训练投影域与部署编码域分开：使用可用舍入、parity 修正和少量候选比较求最近点的结构化 lattice，免去每次 forward 搜索显式码本；STE 仍只是训练近似。[E8-QAT 的导出分支](https://arxiv.org/html/2610.27699v1)以固定有限 core 的短 index 承载常见点，对训练最终落在 core 外的点另存稀疏 escape，避免导出时强行截回 core 而改变已选量化权重。Core 含部分外壳时必须按精确 membership 判 escape；absolute 坐标记录应覆盖 fallback，只有已验证 root-residual 格式才作加法，范围检查、codebook 顺序、scale/transform 和 metadata 一同进入 artifact。精确保留格点不等原模型或浮点输出无损，名义2bit还要加 escapes、scales、shared table 及未量化张量。训练更久或分布漂移可能增加 escape 和解码成本；格式、质量或净执行收益不合时，保留较高位宽/固定码本与原 PTQ/QAT，不由 largest-feasible batch 的吞吐批准 same-batch 普遍加速。<!-- source-family:SF-2026-ARXIV-2610-27699 -->

还可在 PTQ/QAT 之前单独改变 checkpoint 的谱 conditioning：训练中按少数主奇异值占平方谱质量的比例选择层与分量，以更高次谱惩罚抑制大奇异值，再把形成的完整精度 checkpoint 交给原量化流程；这不是已在 forward 模拟低位误差的 fake-QAT。`‖Wx‖≤σmax(W)‖x‖` 只给放大上界，不能唯一归因全部 outlier，也不证明大 activation 没有功能。[受限 S²D 对照](https://arxiv.org/html/2602.14432v1)采用 top≤3、阈值.95与每100步刷新缓存的谱分量，陈旧分量随权重更新会失配。SVD、训练和刷新均有成本：作者8×A100报告约18秒SVD与6秒gradient pass，提前3次迭代重叠不等实测端到端零费。部分PTQ切片反退，量化产物仍须独立质量/执行验收；谱代理、缓存或净费用不合算时，保留普通校准、QAT或敏感层较高精度，而非把训练conditioning当低位部署保证。<!-- source-family:SF-2026-ARXIV-2602-14432 -->

固定 weight-memory 预算时，QAT 还允许把位宽换成更多参数，但这不是固定 compute 或固定速率的比较：格式包含 scale/centroid metadata，embedding、输出层及 backward 仍可用高精度，KV/activation 也不包含在 weight bytes 内。[1-Bit Wonder 的有限 generative 对照](https://arxiv.org/html/2602.15563v1#S4)在相近 weight-memory 下比较不同容量与位宽，显示任务质量的局部取舍，1-bit 并未支配全部任务；更大低位模型的 batch-1 decode 又可慢于小高位模型，大 batch/prefill 也不保证加速。低比特 kernel 的有限测量不能替代完整 SLO/quality-matched 服务验收，QAT 训练与高精度反传也有成本。因此 artifact owner 要共同冻结容量、实际编码格式与未量化部分，分别比较质量、总驻留内存和执行路径；质量或净成本不合算时，4-bit、混合精度及小 dense 仍是合理分支，不能把“同内存更大”解释成全面更省。<!-- source-family:SF-2026-ARXIV-2602-15563 -->

混合精度还可把敏感容量做成独立训练分支，而不是只在同一矩阵中提高若干元素的位宽：低位 FFN 与窄高精度 FFN 消费同一输入，输出以可学习 feature scale 合成，额外的高精度分支再由训练所得 router 做 top-1 选择。这样减少单步激活的高精度工作，却仍需常驻全部候选分支；active parameters、读取流量和 physical memory 不能共用一个“模型大小”。[pQuant v1 §3–4](https://arxiv.org/html/2602.22592v1) 的 QAT-from-scratch 分支在有限、匹配训练预算的局部对照中优于朴素混精，但八分支配置的常驻内存高于相近 BitNet 对照，未建立任意大模型或服务 SLO 的收益。训练的高精度 master/梯度、router、scale、导出和部署 kernel 均有费用，Apple M2 单算子测量也不是整套服务加速；敏感分支、容量或净成本不合算时，普通 QAT/PTQ、固定混精与较高位宽仍应保留。<!-- source-family:SF-2026-ARXIV-2602-22592 -->

PTQ/QAT 还可以改变被优化的压缩结构：量化网格相同，不表示权重串中的重复 pattern 相同。一种受限训练分支将多个矩阵的 row-wise codes 序列化，在不跨 row 的规则下，以 code-space distortion 预算将近似重复片段改写为共享片段，再做 lossless grammar 合并；展开回权重执行 forward，直通梯度仍更新原参数。它优化重复结构而非单值位宽，增加序列化、近邻 rewrite 与周期性重建成本，也不同于运行时直接消费 centroid 的 lookup kernel。

更少 grammar symbols 不自动等于更少编码 bytes、HBM 或更快计算；规则、symbol宽度、解包和执行路径还未计入。作者两种 ViT 的 MLP 微调与匹配 int8QAT支持有限 grammar–质量取舍，但保留精度退步与额外训练开销，shared-cluster wallclock也不隔离算子成本。缺乏匹配 grammar consumer 或任务回归失败时，保留普通量化/码本与高精度方案；只有真实 artifact 同时通过质量、存储和执行验收，才把可重复结构当部署收益。[方法与限制](https://arxiv.org/html/2609.31564v1) <!-- source-family:SF-2026-ARXIV-2609-31564 -->

### 低位码必须交给匹配的算术消费者

规则整数网格可以走常规反量化或低精度矩阵核；码本、三值和共享 pattern 则可能把工作改成查表、计数或条件加减。下面按复用单位区分这些分支：省下哪次乘法，就同时追踪为它新增的表、索引、累加与输入失效条件。

例如同一个点积里，激活码与权重码解出的数值对只有 `(2,3)` 和 `(−1,4)`，分别出现三次和一次。可以逐项相乘再累加，也可以先统计这两对码的次数，最后算 `3×6+1×(−4)=14`。若同一码对在不同组还要乘不同尺度，就不能丢掉组号直接合并计数。若几乎每对都只出现一次，计数反而多做了工作。

非均匀码本也不一定要先逐元素反量化：当权重与activation都用离散index表示时，可把一对index拼成乘积码，统计同一输出内各乘积码出现的次数，再用两码本centroid的Cartesian product加权归约。它把大量重复乘法换成index组合、计数和较小的浮点归约；异常activation仍可保留FP16支路，与稠密码本路径求和。[KLLM的受限硬软协同设计](https://arxiv.org/html/2507.23035v1#S3)用在线top-k检测适应异常值阈值，而非假定离线阈值永远有效；这仍支付校准、在线编码、计数、表与补偿路径费用。其质量检查与cycle/综合得到的专用硬件收益是两层证据，不证明现有GPU原生支持或所有batch都更快；格式、异常比例或实际执行不合时，保留更高精度、常规反量化和成熟整数/浮点kernel，不由较小码宽批准服务净收益。<!-- source-family:SF-2025-ARXIV-2507-23035 -->

同一低精度数值域也可以选择不同物理打包，最小信息位数未必是最快执行格式。[一条受限三值分支](https://arxiv.org/html/2506.23025v1)在CPU上比较每byte五个trit的紧凑表示与较宽的2-bit code，前者更省码空间却因解码更贵而更慢；GPU路径则用2-bit code存储，在寄存器恢复FP16并交给tensorcore、以FP32累加，不是GPU原生1.6-bit乘法。pack布局、分组scale、解码和实际算子消费者应共同属于execution plan；恢复三值code也不证明相对原浮点模型无损。应把完整常驻字节、转换/workspace、未量化算子与质量回归分别计费，层shape可运行不代表完整巨型模型可常驻，改变GPU数量的比较也不能单独归因于kernel。布局或净时延不合适时，保留较宽code、成熟均匀量化或高精度路径，不让信息更紧的checkpoint格式直接批准全模型加速或生产SLO。
<!-- source-family:SF-2025-ARXIV-2506-23025 -->

送给 MMA 的也不必是恢复后的较宽值。把权重和激活拆为位平面后，可以用 b1 BMMA 计算部分积，再按位权归约并应用分组尺度；低位格式因此改变的是实际算术路径，不是启用原生 INT6 或 FP6。[FlexQ 的受限 GPU 路径](https://arxiv.org/html/2508.04405v1#S4)在 GLU 模型中还为敏感的下投影保留较高激活精度，不能把该例外照搬到非 GLU 结构。实现必须单独核对符号位、位权、累加与舍入契约，论文不完整的位权表达不能作为逐位等价依据。部分积搬运与归约也会耗费带宽和寄存器；只有目标 shape、实际 decode 和质量验收均通过，才在常规反量化或高精度路径之外引入这条分支。<!-- source-family:SF-2025-ARXIV-2508-04405 -->

#### 先解码再乘与直接查表是不同算术路径

非均匀weight-only码本也可仍由普通浮点矩阵核消费，而不先量化activation或修改乘法器：每个输出行保留16个学得的值，组内另有scale，离线按矩阵核tile重排短codes，在线用warp寄存器间交换查出centroid，乘scale后直接形成MMA的高精度operand。[any4的受限GPU路径](https://arxiv.org/html/2507.04610v1#S3)把任意码本的查表位置移进消费流水；它不是activation乘积表、原生四位乘法或无需解码。行码本、group scale、code顺序、tile/operand方向和累加精度必须一同绑定，较小M下换operand方向也须消费者明确支持；更自由的数值支持增加码本驻留、查表指令与寄存器压力。以activation加权K-means拟合centroid只是局部代理，不保证原层输出L1最小或所有任务保持，原文两种activation统计口径也不能私合成唯一校准配方。作者A100/BF16的小batch单GEMM计时与有限PPL/任务结果支持测试这条路径，不是完整服务SLO，代码/scale、未量化embedding与head、校准、预排、查表/反量化、workspace及全模型质量回归都须计费。码本或shape支持不足、质量反退或净费用不合时，保普通均匀量化、较宽码及成熟高精度GEMM，不由四位名称批准无损或任意模型净速。
<!-- source-family:SF-2025-ARXIV-2507-04610 -->

即使仍用普通的反量化和浮点 MMA，权重排布也能省掉一次片上搬运。若按旧布局读低位码，放大成 FP16 后再写回 shared memory 对齐矩阵核，写回和下一次读取都要付费；同一 warp 访问同一 bank 的不同地址还会串行。[QUICK v1](https://arxiv.org/html/2402.10076v1)在离线打包时交错 4-bit 权重，使运行时载入的低位片段在寄存器内反量化后即可按 MMA 要求消费，省的是反量化后的写回与重读，不是整个 shared-memory 路径或反量化本身。单 GEMM 的加速比、4090 上 Mistral-7B 的 Decode 吞吐峰值，以及另一组 A6000/vLLM 对照须分开；很大 batch 还可能不及 FP16，也不能由此推定任何 TensorRT 版本采用该路径。须绑定打包、分组尺度与实际消费者；布局不匹配或总开销不合时，保留原 kernel 或已验 FP16。
<!-- source-family:SF-2024-ARXIV-2402-10076 -->

自定义低位kernel还可能被框架边界迫使改变消费精度：2bit权重可先按目标WMMA tile打包，在shared memory解码为设备所支持的int8 operand，再执行Tensor Core乘加；这不是原生2bit Tensor Core。若外围动态INT8路径在plugin边界发生upcast，kernel内部支持W2A8也不等整图沿同一整数路径运行，必须核实际交接dtype，必要时另交FP16/BF16消费variant。[BiTMedViT的受限端侧接口](https://arxiv.org/html/2510.13760v1)展示这条表示—kernel—plugin的错位，不能仅靠模型文件或GOP/s证明已经兑现加速。Layout/scale、解码、累加与plugin输入输出共同定义产物，各variant都须独立验完整任务质量和端到端费用；更小架构、teacher、训练与量化同时改变的倍数不能单归kernel，局部linear traffic也不是全模型流量。Packing、转换、workspace及未量化算子均计费，边界、数值或净延迟不合时保留较宽消费variant、已验整数路径或原高精度模型，不以设备上跑通或短重复推理批准真实请求SLO与领域安全。

<!-- source-family:SF-2025-ARXIV-2510-13760 -->

增加低位表示的容量还可以采用加法分解，而不只改变一份三值码的packing：把每个输出行的每个组近似为两份独立ternary codes与各自scale的加权和，使组内每个位置从至多九个组合水平重构；消费者必须保留两份码、两scale、分组边界及组内贡献的汇总语义。[一条受限双平面PTQ分支](https://arxiv.org/html/2509.16989v1#S3)交替拟合scale与逐元素九组合选择，无需activation校准或完整finetune，但局部ridge最小化的是带惩罚目标，不能据此声称原重构误差每轮必降或任务无损。单ternary的log2(3)不是两平面的物理位宽：各平面2-bit编码、每组两FP16 scale时，每权重为4+32/G bit，G128即4.25bit且还未含未量化张量；相对更窄基线的质量改善不是同容量优势。两平面解码/累加和scale操作也不会因codes只取正负零而消失，有限GPU层计时甚至在长序列反慢，不能由少乘法或局部PPL授完整服务加速。分组/scale求解、离线迭代、两份pack与workspace、未量化路径及独立质量和端到端回归都计费；存储、kernel或质量不合时，保留单平面、成熟四比特/更高精度与原PTQ，不让信息熵、错误packing算术或未经证明的收敛替消费者验收。

<!-- source-family:SF-2025-ARXIV-2509-16989 -->

更规则的短码也可由训练时限制可表示模式换来，而不只优化已有三值串的打包：若每四个权重必须恰有一个零，其余仅取正负，则零位置四选一、三位sign共有八种，整组只有32种状态，能用固定5bit表示。这个1.25bit只对受约束的权重组成立；任意四个三值权重有81种状态，不能沿同一码表无损保存。[一份官方量化说明](https://hunyuan.tencent.com/research/100041?langVersion=zh)提供这种结构化支持与规则打包的分支，不等于全部张量、scale和kernel都只花1.25bit。它需要相应QAT/蒸馏和质量回归，也增加解码、scale、未量化算子与布局兼容责任；官方跨模型/精度的有限端侧速度比较不识别单一打包收益，某些指令约束在低位下仍退步。结构支持、质量或净执行费用不合时，保留普通三值/较宽code、成熟低位或高精度路径，不以较小码空间批准完整模型常驻或SLO。<!-- source-family:SF-2026-HUNYUAN-HYMT2 -->

#### 查表的复用单位必须绑定当前输入与共享数值

低位宽表示也未必对应整数乘法。非均匀 weight centroids 与 assignment codes 保留更灵活的重构自由度，却要求执行器理解码本；若 activation 也编码，可以预计算 activation code×weight centroid 的乘积表，再以 lookup 和累加替代部分乘法。Rotation 或 permutation 只有能合法折入相邻算子时才免去显式转换；MoE 的聚合输出与 router-KL 校准也不能证明专家选择完全不变。因此 checkpoint 的码本、assignment layout、变换和 product-LUT kernel 必须共同进入 execution plan，而不是把它当普通 INT4 文件交给任意 tensor core。<!-- source-family:SF-2026-ARXIV-2604-10496 -->

该分支增加离线校准、解码、表布局、存储/银行冲突和未覆盖算子的成本。[受限实现证据](https://arxiv.org/html/2604.10496v1)区分 CPU 执行与修改 tensor-core/shared-memory 的 Accel-Sim GPU 路径，后者不是新 kernel 已在 A100 实机验证；若干质量切片仍低于 BF16，不采用无损或生产 SLO 保证。稳定码本且硬件确有 lookup 支持时可测试这条路径；没有对应实现、activation 编码成本过高或路由/质量失配时，常规反量化、均匀低精度 GEMM 或高精度计算继续成立。

同一组权重同时服务多个token时，LUT的一项还可以是跨token的向量，而不每个token独立查标量：离线将ternary权重分组打包成pattern index，运行时把activation排成token-contiguous，为每个pattern生成一行向量，随后由共享index作lookup-add。[Vec-LUT的受限CPU分支](https://arxiv.org/html/2512.06443v1#S3)再分tile流式建表/消费，使表预算随`3^g × N`和L1容量变化；块内窄累加须按group/输入上界防overflow，不能只搬一个block size。对已有ternary值的lossless packing不等完整模型逐bit无损，INT8 activation、非ternary层和scale仍需质量回归。有限x86/ARM结果有baseline胜出的切片，多线程带宽竞争亦削弱收益；continuous batch的总token/s须分prefill/decode，不是单请求速度或尾SLO。全部checkpoint/packing与置换、转置/建表、查加/scale、cache驻留及Attention/其余算子和完整质量回归均计费；token并行度、cache或净质量费用不合时，保scalar LUT、成熟GEMM与较高精度，不由更少乘法、较低bpw或局部profile比例批准所有CPU/模型普遍最优。<!-- source-family:SF-2025-ARXIV-2512-06443 -->

非均匀scalar码本也可把更多level放在接近零的高密度区：每个weight矩阵按低幅值累计能量截去靠零的一段权重，再由保留幅值范围选择实数log base与shift，用正负对称code重构；推理通过预存LUT反量化，而非对每个weight在线求幂。[受限log码本分支](https://arxiv.org/html/2607.01127v1#S3)以较粗tensor级统计换低bit下的表示分配，但energy小不等输出不重要，自由base也不支持直接套普通INT加乘。原量化统计与kernel实际group/packing必须共同绑定，GPTQ、未量化embedding/head和KV仍另占空间。4bit相对同样粗粒度linear的改善不证明胜过所有PTQ或保住BF16质量；8bit未见优势，大batch反量化/查表吞吐还可明显反退，小batch较快不授完整服务SLO。阈值搜索、校准、LUT/反量化、cache与完整质量/执行回归全部计费；分布、kernel支持或净质量费用不合时保较细group/普通uniform、成熟非均匀consumer或高精度，不由更小codebook批准任意显存容量与无损加速。<!-- source-family:SF-2026-ARXIV-2607-01127 -->

避免任意向量码本lookup，还可将每个低位word限制为共享仿射整数格：重构是小矩阵A作用于integer codes再加B，于是每block乘法可先对activation做A变换，再消费integer权重，另加共享偏移。[UniSVQ的受限接口](https://arxiv.org/html/2606.10520v1#S3)用较小仿射参数换取这种可交换消费，但限制了表示自由度；变换后的activation仍为浮点，不能把weight-only兼容说成纯INT GEMM、activation/KV同位宽或原生tensor core已验。实际custom fused路径与optimized GEMM集成尚有边界，有限格初始化也不由渐近Gaussian论证获得无损保证。RHT/LDL校准、整数codes、A/B、packing与activation变换/偏移共同定义asset，全部制备与执行回归计费；有限batch1计时慢于另一scalar路径、部分质量弱于VQ也须保留。格式、质量或净费用失配时，保任意VQ配匹配consumer、成熟scalar量化或高精度，不由更小码本metadata批准全模型同质量加速。<!-- source-family:SF-2026-ARXIV-2606-10520 -->

重复的低位权重还允许另一种在线复用，而不必先把activation也编码成固定码本：固定当前输入标量，遇到一个权重值先计算一次乘积并填表，该行随后相同数值的权重便查表；换输入时失效，输出累加仍照常执行。[受限专用数据流](https://arxiv.org/pdf/2509.22512v1)把首次计算与命中复用分成两条流水，再以分片、队列和背压处理冲突。命中资格属于当前输入、实际权重数值和量化/符号合同，不能只凭code相同跨scale或跨输入借乘积；正负同址还须有可验证的符号与端点处理，未闭的128槽signed8bit配方不直接采用。W与LoRA的A同吃x时可共享，B消费xA已是另一份输入。更多重复值只减少部分乘法，不减少所有权重读取、累加和表维护，首次结果未ready或bank冲突也会停顿。原cycle模拟与RTL综合支持局部取舍，不是实硅、完整LLM无损或服务SLO；量化、填表/失效、驻留/搬运、控制面积和独立数值/任务回归都计费，局部平均功率更低也不自动等总能耗更少。命中、格式或净费用不合时，保留普通乘法、成熟低位kernel与更小表，不让省乘法计数代签部署收益。

<!-- source-family:SF-2025-ARXIV-2509-22512 -->

若权重按bit-plane打包，还可以先为当前activation小组计算各bit pattern的子集和，以权重位串索引并按位权归约；这与缓存单个输入乘积或按weight bin累计是不同的复用单位。Prefill的大矩阵更适合反量化后交矩阵核，Decode则可能由vector核查表更划算；为两条路径各存一份重排权重会增加常驻量，因此可优先固定Decode布局，在Prefill用小查表完成repack和反量化，并以DMA、vector准备、matrix消费三段流水摊销。共享权重格式不使两种消费者的tile、临时表示和转换免费。

[T-MAN的受限NPU实现](https://arxiv.org/html/2511.11248v1#S4)还把quantization group内归约与跨LUT外tile分开，并把超出寄存器的部分和显式暂存到片上TCM，避免交给较慢cache；扩大tile须同时结算LUT、scales、所有流水stage、反量化与spill空间。共享输入的多个投影可复用表producer，输入变化即失效。收益依查表指令、可编程DMA/vector/matrix及真实片上容量，原手机batch1短context结果不批准任意NPU或长上下文服务；不同量化粒度的PPL也不是同质量因果对照。离线packing/校准、建表、转换、归约、片上往返和完整质量/能耗/执行回归均付费；接口、容量或净收益不合时保留各phase独立成熟kernel、较高精度或原CPU/NPU分工，不由一份权重或低bit名称批准零峰值、全任务无损和SLO。<!-- source-family:SF-2025-ARXIV-2511-11248 -->

同一模型的weight-only低位线性层与FP8 attention仍可能要求两套算术路径；一个需要新硬件的分支，把两者都拆为当前activation建表、weight编码查表和mode相关重构，再共用FP32累加。INT4侧预排bitplanes并共享子集和的移位，FP8侧在建表时枚举weight mantissa并先做乘积归一/舍入，查询再补sign与exponent；[受限混精度LUT对照](https://arxiv.org/html/2607.01607v1#S3)将不同数值准备与共同消费路径分开，不是所有乘法或转换都消失。FTZ与紧凑乘积改变原数值合同，FP32累计也不能恢复已丢精度；当前输入改变须重建表。阵列再按partialsum或weight驻留压力切OS/WS，广播、buffer和DRAM仍可能支配长context。证据来自综合/周期与功耗模型，局部PPL微退不认证所有任务或现售GPU已支持；建表/packing、特殊值、模式/路由与全部存储和质量回归均付费。格式、目标硬件或净质量—费用不合时，保独立成熟低位/FP8路径、更高精度与原phase映射，不由共用query、少乘法器或模拟峰值批准无损与生产SLO。
<!-- source-family:SF-2026-ARXIV-2607-01607 -->

CPU也可把当前activation的查表producer进一步搬进SIMD寄存器，但需要新的指令/数据通路，而非原CPU只换软件。一条[受限协同分支](https://arxiv.org/html/2511.13676v1#S3)把ternary weight拆为两binary planes：非零sign保留，零位置在第一支补+1、第二支补1，相减恢复零贡献，使一个3^c表换成两个2^c表；编译期保存两份码，运行期由建表与查表累加指令消费同一组当前输入。表的寄存器宽度、register-pair/μop、输入量化/输出反量化与AP保输入或OP保输出的逐层选择必须共同绑定，不能由一种代数分解认证任意ISA/数值实现。它消除的是该TLUT的外部读取，不消除weight、KV或全部内存压力；两plane还比更紧凑ternary码多占静态容量，更多线程也可更早碰到带宽/缓存瓶颈。已有证据的吞吐来自扩展gem5，面积/功耗只是单SIMD slice综合，套其增量估CPU package能耗再比GPU module不是实机同边界节能。权重/scale与packing、建表、指令支持、寄存器驻留、转换、硬件集成及完整任务/延迟能耗回归均付费；硬件不可得、格式/质量或净预算不合时保原CPU LUT/成熟低位kernel和既有CPU/GPU分工，不让更少TLUT请求批准现售CPU已实现、所有模型无损或生产SLO。
<!-- source-family:SF-2025-ARXIV-2511-13676 -->

重复权重也可把复用顺序反过来：不为固定输入缓存乘积，而是在同一量化group内，把weight code当作bin地址，先累计对应的activation，再对每个bin求和乘一次decode值。若 `q_v=Σ_{i:a_i=v} b_i`，则该group点积为 `Σ_v c_v q_v`；这是既有分配律与accumulate-then-multiply思路，不是新的数值恒等式。它允许非线性码本晚解码，却要求group内同code确实共享同一c_v，group scale改变就不能跨组聚合；优势条件也是 `2^k≪group长度`，不是只看整行长度。地址选择、bin读改写和累加仍在，相邻同code还可能需要forwarding或交错bin来消除RAW hazard。

省下乘法次数不等省下一颗乘法器。[一份受限RTL对照](https://arxiv.org/html/2610.31913v1)的未共享PE仍带reduction multiplier，bin bank反而使其比matched MAC更大；只有把低占空比reduce引擎跨PE摊薄的投影才出现资源收益。每PE流式L个activation、每轮 `2^k` 次reduce时，共享量受 `L/2^k` 限制，隐藏reduce还需双缓冲bin；其共享数字来自独立组件综合，未构成完整双缓冲共享阵列。相对“先decode后存”的本地存储可下降，但相对“存codes逐项decode”还新增bin；整数精确也依赖无溢出，浮点重排不保bitwise相同。Bin/LUT、guard bits、控制、load/reduce/drain、额外buffer与模型数值回归都计费，FPGA资源与合成随机输入不授LLM质量、ASIC能耗或服务速度；格式、面积或完整吞吐不合时，保留普通MAC、在线product cache或成熟低位kernel。<!-- source-family:SF-2026-ARXIV-2610-31913 -->

#### 函数表与系数收缩不能混称低位点积

表的共享单位也决定了替代哪些计算。若每条边是B-spline基底与可训练系数的组合，可先查共同基底表、再保留系数GEMM；同次数和均匀网格允许平移/对称复用，非均匀网格则需要另表或重新拟合。也可把每条边的完整函数预先制成表，运行时只查表求和，但表存储随输入/输出连接数和地址精度增长。前者仍付中间展开与乘法费用，后者将成熟GEMM换成更多散读，不是低位宽天然更快。<!-- source-family:SF-2026-ARXIV-2603-17230 -->

[有限样条执行对照](https://arxiv.org/html/2603.17230v1)中，完整函数表在部分较宽卷积模型反而变慢，低精度也仍有质量退步。GPU支持位宽、FPGA数组/预载/传输与ASIC综合不能合并为一种收益；全测试集批量时间不认证在线SLO。表制备、重拟合、存储和完整模型回归均付费；网格、硬件或净费用失配时，保留递推基底、共享basis表加GEMM或原高精度路径，不让乘法计数替代真实执行验收。

共享basis表之后，还可避免先完整展开再交GEMM：把归一输入在固定degree/grid的表中插值，直接与对应系数作tile内收缩。[PolyKAN首版的受限forward路径](https://arxiv.org/html/2511.14852v1#S4)暴露两个reader的竞争：同一输入跨output复用有利于LUT读取，连续input索引却有利于系数coalescing；线程映射与`[degree, output, input]`布局因此要共同选择。各tile先写私有partial，再用独立combine汇总，减少forward全局atomic，却增加workspace、额外读写和launch，不能把更少atomic当作零同步或所有backward也无竞争。

插值还改变数值路径：函数值相近不等梯度相近，归一映射的链式导数、端点与LUT精度须另验；原伪码没闭合全部backward/边界，本段不当作任意输入的完整训练配方。局部FP32神经层和少量任务的质量/速度不认证所有高阶basis、原多项式逐点等价或LLM净收益，部分中间优化版本也会慢于展开加cuBLAS。CPU制表/上传、表驻留、系数转换、partial读写、剩余原子更新与全部误差/任务回归均付费；表精度、shape或净费用失配时，保递推basis、原GEMM与较保守tile，不由查表融合批准无损或全模型加速。

<!-- source-family:SF-2025-ARXIV-2511-14852 -->

样条执行也可把固定knot/grid的基底变换先做完，在线只消费所处区间的多项式系数与输入，再作张量合成；这与枚举完整边函数为LUT是不同的预处理单位。训练还可把连接矩阵限制在固定densebuffer的线性span内，只更新组合scalar，但可训练参数少不等buffers驻留/读取少，也改变可表示函数族。[LTBs-KAN的受限提案](https://arxiv.org/html/2604.22034v1)复用已有Bernstein-Bezier递推；其主式遗漏基底项、索引与伪码边界未闭合，不能据此发布完整等价样条recipe。Knot/grid、次数、系数变换和spanbuffer共同定义artifact，gridupdate会使预计算失效，copy系数也不保证旧函数保持。变换、densebuffer合成、重建和完整模型回归均付费，固定其他维度的线性工作量或PRAM span不等GPU墙钟/内存下降；有限图像模型仍有更慢与质量反退。网格、数值、表达能力或净费用不合格时，保留原递推、共享basis表加GEMM与原训练参数面，不用scalar数量签全模型加速。<!-- source-family:SF-2026-ARXIV-2604-22034 -->

每条连接的函数表还可以反过来约束训练结构：只让单个logicalinput进入一份小函数，input/output连接按规则张量批量训练，量化到0bit的连接再剪掉；这里一个input可含多bit，不是一个bit的truth table。输入采用WRAP、输出在离线枚举时执行SAT，可以把一部分clamp逻辑移入表，但inputbits增大会指数扩大枚举与存储，低信息binary输入又可能损失表达效率。[HGQ-LUT的受限FPGA对照](https://arxiv.org/html/2604.22293v1)因此仍需普通matmul前层与lookuphead的hybrid，训练更快的对照模型大小也未完全一致，不能外推到Transformer或LLM部署。训练、枚举、合成、表布局和完整质量回归均付费；表面积、输入信息或真实执行收益不合格时，保留普通dense/GEMM、共享basis表与成熟量化路径，不由综合报告或少乘法签发上板端到端SLO。<!-- source-family:SF-2026-ARXIV-2604-22293 -->

#### 码本值、索引与修正支路需要共同导出

码本还应分别验收 assignment 与 centroid 值：固定索引后只替换代表值，可以测试顺序、幅度与 offset 的作用，却不能由“保序”自动批准压缩产物。受限的[权重聚类扰动实验](https://arxiv.org/html/2603.17917v1)中，部分中层保序替换较温和，早层、非线性重标定及多层联合替换仍可明显退化；按实际 cluster 频率修正均值与方差只延迟了跨层崩溃，不证明 rank 是充分统计量或通用 affine gauge。应冻结原 assignment、变换、实际 normalization 图与层段，用完整模型的 held-out 质量检查联合误差；局部统计、PPL 和磁盘 bytes 不能替代全部能力或执行验收，离线选择与恢复预算仍计费。状态或质量不匹配时，保留原 centroid、成熟校准或高精度，而不是把保序当成免费替换权。<!-- source-family:SF-2026-ARXIV-2603-17917 -->

固定低维码本而允许一组位置共用scale时，逐个改index可能困在需要共同移动的组合上；只优化scale又受旧assignment限制。可在多个probe scales下收集有限候选并保留原codeword，用完整residual和block-diagonal曲率构造tangent separable上界；正scale上各candidate的比较化为line lower-envelope，按区间选indices后仍求原quadratic的合法scale最小值，而非只挑最低line。即使某位置index不变，它仍参加共享scale的完整误差。<!-- source-family:SF-2026-ARXIV-2610-37336 -->

[CoS-VQ的受限搜索](https://arxiv.org/html/2610.37336v1#S4)只在所构候选池内优化surrogate，不等全codebook或真实全局最优，也不保证逃出所有stall；转成真实storage格式后还要用真layer-output error门禁拒绝舍入/近似反退。后续scale finetune是另一步，不能把组合质量全归joint search。校准、曲率/多probe、interval构造、完整residual验收和scale训练都计费，indices/scales/codebooks/aux一起算bytes；未闭的2bit加scale与2.04bpw口径不拼成严格等存储。局部质量及执行均有反侧，净预算或真error不合时保原index/scale、较温和VQ与高精度，不由有限pool最优批准全模型无损或服务加速。

MoE在同一token上给多个experts同一输入，还允许把格式的共享工作与路由后私有工作分开。一个scratchpad分支让gate/up由共享码本和低秩basis加expert-private索引/系数组成：先把input投影成码本读出表及低秩特征，再按路由取private部分。共享格式传输可与router并行，private加载可与共享投影并行，lookup与dense correction又可分配给不同engine；down输入已expert-specific，不能直接继承同样复用。

这不仅减少bytes，也重排哪些工作暴露在criticalpath，却支付scratchpad驻留、gather、格式校准/蒸馏和跨engine同步。相同bits下更细VQ可少搬bytes却增加selection而比BF16更慢；单步PSUM累加变快也可能占用共享bank、使整decode变慢。受限Trainium结果不证明GPU/任意batch同样成立，PPL恢复不等所有任务无损；profile/质量不通过时保留原dense或常规量化路径，分别验收格式、kernel与完整请求成本。 [必要机制与反证](https://arxiv.org/html/2609.21137v1)。<!-- source-family:SF-2026-ARXIV-2609-21137 -->

量化后的高精度误差补偿也可复用同一输入的投影：对Q/K/V或gate/up分别拟合一个共享右factor B，各模块保留自己的leftfactor A_i，当前activation只算一次R=BX，再由各A_i消费。Anchor产R、其余同输入消费者读完后释放；o/down等输入已不同的模块仍须单算，同shape不授权共用R。这是本次forward派生的暂存，不是跨token的KV历史。共享把多次高精度投影与部分参数换成R驻留、consumer顺序和因素/输入身份检查，普通逐模块补偿在输入不共用或调度难配时仍合理。<!-- source-family:SF-2026-ARXIV-2603-25385 -->

共享右factor还改变近似容量：每模块独立rank-r误差空间的联合秩可大于r，不能从stackedSVD推出同rank共享保留所有独立纠错能力。可按calibration的输入二阶统计拟合共同子空间，再按validation选择部分活跃group，但这些只优化指定近似/proxy，不认证完整模型最优或质量无损。[GlowQ的有限对照](https://arxiv.org/html/2603.25385v1)存在PPL/任务质量与selective恢复反退，单4090、三prompt/一次重复的warmstart首输出计时不是服务tailSLO。Calibration/QR/RSVD、rank与score选择、高精度factors、R驻留和全部kernel均付费；输入分布、因素版本、缓存资格或质量—资源回归失配时，保留独立补偿、更大rank/位宽或原PTQ，不由较少matmul或共同rank最优批准替换。

二值factor的容量也不能只看内层rank。若去除固定sign mask后的factor magnitude只能写成两向量外积，它的envelope仍为秩一；增加两个二值factor乘积的inner rank，只增加另一种自由度，不自动解除每个factor的幅度约束。多个envelope可以扩展这条表示分支，但固定mask下的截断SVD只优化对应factor的Frobenius近似，不是全模型任务最优；当mask也由ADMM自适应选择时，更不能继承同一投影或全局收敛保证。<!-- source-family:SF-2026-ARXIV-2512-24545 -->

共享二值primitive并不把执行化成两次固定成本matmul：令inner rank为l，执行式还含l²项，以及envelope系数、sign mask、scale与未量化层的读取。目标BPW不是整模型resident bits，更大l在若干PPL切片反而退步，局部重构误差改善也不保证任务质量。该路径需要额外量化求解、校准和对应kernel，原始矩阵或更温和量化在质量/成本验收失败时继续成立；没有实际端到端计时，不凭二值表示或操作数计数宣称真实加速。

sign 与 magnitude 的另一种分解，把“符号不用逐项存储”的条件直接加入训练：由 seed/生成器构造固定 sign template，使用 template-aware initialization 与非零 gap，并在更新后硬投影回其支持域；非负幅度再由低秩 factors 重构。[受限 sign-template codec](https://arxiv.org/html/2602.17063v1)并不是训练完后任意删除已有权重的 sign；`sign(GHᵀ)` 也不继承内层乘积的低秩。朴素 SVD 的幅度重构可出现负值，需要实际非负约束或 clamp，目标 bpw 只覆盖指定 tensors 的 factor 预算，seed、shape、generator、scale、未压缩参数及物化成本仍存在。训练中符号稳定的理论依赖累计更新有界与罕见 re-entry 等假设，不证明通用 AdamW 或所有参数自然锁定符号；单步 flips、累计 flips 与终态差异也不能混为同一量。受限实验把 gap/正则挑选、硬投影与压缩共同改变，基线恢复预算未全匹配，不授普遍质量或零存储/零解码成本。符号支持不可保留、非负幅度恢复不足或实际质量—执行费用不合格时，保留显式 sign、常规低位格式或原矩阵，不从训练规律直接跳到部署收益。<!-- source-family:SF-2026-ARXIV-2602-17063 -->

已有权重若不能保固定 sign template，压缩还可以显式保存符号，并把难重构部分分到稀疏 residual。一条[受限校准分支](https://arxiv.org/html/2604.04493v1)写成 W_sparse+(uvᵀ)⊙W_binary：逐元素 sign 持有复杂符号结构，rank-one factors 只重构 magnitude；迭代估计符号/幅度后，再按 activation 加权的残差选 sparse entries。Hadamard 结果不保持 rank one，不能据 factor 小直接改成两次小 GEMM；sign 的0/±1文字口径也不补成完整 kernel recipe。压缩率若漏 sparse indices，不能当实际 resident bytes；有限 LM 对照仍弱于 dense，kernel、metadata、校准与物化费更不能由 nonzero 计数抹去。Sign/scale、稀疏布局与质量或净执行费用失配时，保留原矩阵、常规低位格式或前述受控 template 分支，不从三种表示相加批准无损与低延迟。<!-- source-family:SF-2026-ARXIV-2604-04493 -->

### 条件加减与事件执行是不同的消费分支

码本 lookup 之外，极低位宽也可以选择不建 LUT 的条件加减路径：ternary 权重的正、负 bit mask 控制 SIMD accumulator 对 activation 加减，末端再应用 scale。在一组共享输入的子 GEMV 中，复用同一次 packed-weight 解码、activation 和寄存器累加，可以减少重复解析与访存。这是 execution plan 的另一条分支，不是“只要权重 ternary 就没有乘法”；scale、非 ternary 算子和模型质量仍须共同验收。<!-- source-family:SF-2026-ARXIV-2604-20913 -->

这条路径依赖目标 ISA、shape、packing 与寄存器压力，也可能把带宽瓶颈转成指令和控制开销。[受限实现](https://arxiv.org/html/2604.20913v1)用 AVX-512/BMI2 处理 widely-linear 的八个子 GEMV，证据限定于 Xeon 8558P、FP32 累加和对应低位模型；单线程 dense 与48线程 ternary 的比较不能当作同资源因果加速，自写 CUDA 的退步也不证明所有 GPU 低位实现不可行。规则 GEMM、反量化或 LUT 在其他 batch、ISA 与质量预算下继续成立；本章选择执行路径，第50章仍负责请求与 worker 协调，不能把局部融合结果外推为在线吞吐或 SLO。

按稀疏正负索引执行ternary GEMM时，还可先限制每轮访问的输入范围，再把正负索引交错成固定组，让展开的多个accumulator有较稳定的局部工作集；未配对项仍走cleanup。它用重复更新输出与额外segment metadata换输入cache locality，和前述固定bitmask共享GEMV不是同一布局。[Apple M1的受限对照](https://arxiv.org/html/2510.06957v1#S3)中，NEON没有随机gather，最好标量路径仍可胜其向量化版本，先复制成连续buffer的费用也会抵消SIMD收益；少乘法或更宽指令不能独自决定计划。应把非零密度而非含糊的sparsity、block/unroll、寄存器与cleanup、PReLU融合范围和编译设置共同冻结，不把不同算子范围当纯vector收益。格式制备、索引/填充、全部加载/加减和完整模型质量—执行回归都计费，按输入字节估的OI不等实测cache流量；仅M1局部kernel不授其它Apple芯片或LLM服务SLO。形状、密度或净收益失配时，保原TCSC/较小展开、规则dense或已验SIMD路径，由同资源完整测量选择，不由文件小和峰值fadds批准通用加速。<!-- source-family:SF-2025-ARXIV-2510-06957 -->

将乘法换成加减，也可以先改变固定权重矩阵的分解，而不只改变每个权重的码值。一条受限分支把矩阵近似为多级稀疏、带符号的power-of-two factors，用索引选择输入，再经移位、对角缩放与累加实现；分解级数超过硬件块数时还要跨周期复用。此时近似产物不再只是一个低位矩阵：factor顺序、稀疏索引、符号与指数、scale、各层级数和时间复用映射共同定义execution plan。可按模型误差预算联合选择逐层近似自由度与硬件参数，而不是由少乘法直接推较低能耗。<!-- source-family:SF-2026-ARXIV-2604-16113 -->

[受限TinyML分解对照](https://arxiv.org/html/2604.16113v1)使用部分标签数据搜索，未重训不等无数据或无校准费用；Artix7的RTL仿真、综合与togglepower也不是实板端到端测量。有些网络选点的energy或power高于既有低位基线，稀疏展开、BRAM和外部供数仍可成为新瓶颈。分解/搜索、索引存储、多个factor执行、EDA与完整输入输出费用必须结算，单层吞吐不替完整服务SLO。误差、片上容量、带宽或总成本不合算时，保留原矩阵、常规低位GEMM、LUT或直接条件加减路径，不用无乘法名称批准普遍节能与质量保持。<!-- source-family:SF-2026-ARXIV-2604-16113 -->

若backbone与输入shape能长期固定，还可把低位执行的稳定性推进到制造边界，而不只离线预处理权重：将Po2常量乘法落实为固定rewiring并空间展开累加，剪去权重便消去相应逻辑；保留小型可编程分类head和本地buffer，才允许不改硬线featureextractor地换任务。[HaShiFlex的受限分支](https://arxiv.org/html/2512.12847v1#S3)据此用固定大部件换少搬权重/中间量，但不是所有IO消失或任意层可finetune；activation位宽仍改变adder面积，APOT多项又会增加累加，BN/量化与输入缩放须随同一数值artifact验。应绑定硬线权重/稀疏mask、BN常量/舍入、shape、featurebuffer和headschema，并分别核固定骨干质量与可换head的新旧任务；原BN offset符号未闭，不由wire等于固定shift认证全网bitexact。MobileNetV2的Q3.5已有精度代价，低清输入放大后的head迁移仍可退。Gate综合/SCALE-Sim不是实片；原四单元880mm²又超过其850reticle，带宽按面积缩放和pipeline maxstage也不能批准制造可行或端到端latency，异模型GPU对照不授净倍率。全部预训/QAT/BN/剪枝重训、定制EDA/制造验证、IO/buffer/head与全链质量/PPA回归均费；新域需要改变features、数值/容量或物理执行不过时，保可编程backbone/常规量化kernel与更窄已验模型，不由少乘法、只换head或估算吞吐批准通用加速、任意适配和净省费。<!-- source-family:SF-2025-ARXIV-2512-12847 -->

去掉 BatchNorm 时，除了代数折叠同一层，也可以先冻结仍含归一化的教师，再逐层拟合去掉它的量化学生表示。[受限 tandem 训练](https://arxiv.org/html/2512.16476v1#S3)将教师的中间输出交给局部拟合，局部质量并不证明多个更新后的层串联仍保持行为；只缩放也不会一般使通道居中。无归一化算子的训练产物与真实后端全整数执行是两项验收：要另核具体权重、激活、舍入、饱和、累加、缩放和从输入到输出的执行。逐层制备、教师、全部回归与实际设备计费，另一个小视觉任务上的改善不能掩盖多处误差增大。数值、后端或净收益未过时，保可信折叠/现有量化或精度退路，不由删掉一类算子批准全整数、无损或端侧节能。<!-- source-family:SF-2025-ARXIV-2512-16476 -->

低位权重还可以用固定矩阵中的重复模式换在线运算：在若干输出行组成的 block 内，相同 column pattern 对这些行有相同的贡献方向，可先聚合对应 activation，再按 pattern 分发部分和。算法的算术减量仍可能被随机 gather 和元数据带宽吞掉；把这条路径落成 kernel，需要在离线预处理时固定 permutation、group boundary 与正负 scatter masks，在线融合 gather/aggregate，避免为每一阶段物化数组。CUDA 的 group metadata 打包、组内索引局部性与 per-warp partial buffers，和 CPU 的共享输入线性层合并，都服务于同一问题：少算以后，不能让数据组织成为更贵的新工作。

这要求权重足够稳定以复用预处理 artifact，block height 也须按 pattern 数、shape 与设备调节；离散桶随高度增长，压缩后的元数据和 gather 成本仍须计入。它与 LUT、直接条件加减及规则 GEMM 是不同执行分支，不是低bit表示自动带来的收益。`arXiv:2603.27462v1` §2.2 支持上述布局与调用接口，§2.5 的 token-generation 对照缺少硬件、batch、长度和重复统计的完整披露，不能据此承诺通用速度、线上 SLO 或浮点逐bit等价；不同权重、batch 与设备仍应选择实际端到端成本较低的路径。<!-- source-family:SF-2026-ARXIV-2603-27462 -->

#### 时间编码要结算多个执行步与持久状态

Activation 码也可以沿时间展开，而不只是在一次算子调用中解码成 dense 乘法。在码本、符号和 scale 已约定时，一个替代分支把指定整数码展开成带时间权重的 binary activation spikes，以多个时步累积实现对应线性算子的输入；输入事件二进制不代表矩阵权重全部 binary，也不把任意浮点模型变成精确等价的 spiking 模型。压缩可先移除特定对称 scale 下不可达的负端码，再共同选择模态与层的时步预算；非线性和跨层 scale 仍需各自验证，时间一致性 proxy 不拥有最终质量判定权。<!-- source-family:SF-2026-ARXIV-2604-18610 -->

这用重复累积、时间状态和专用执行器换取局部低成本计算，预算越少越可能损伤表示。MAC/AC 计数与工艺综合、cycle 模拟应和实板端到端延迟分开：[受限多模态对照](https://arxiv.org/html/2604.18610v1)尚不能证明同硬件、所有序列及线上 SLO 的部署收益。已有 dense GPU、低位 LUT 和较大时间预算仍应共存；质量或 scale 接口不满足时回到原整数或 dense 执行，不以 headline 模拟倍率决定替代。第23章继续拥有模态表示及其质量目标，Serving 层再验收请求完成成本，不能从时间编码本身推出端到端收益。

硬舍入的梯度困难还可以用训练专属的平滑旁路缓解，而不把所有辅助容量都导出：在整数激活路径之外，另用不同权重`W′`和`D*tanh`形成可微分支，以hidden softmax之间的距离和teacher KL共同约束，部署时移除这条旁路，只保实际整数/事件路径及其余真实算子。[这一受限spiking训练分支](https://arxiv.org/html/2510.04595v1#S3)不同于前面ternary导出必须保留的通道补偿；移除SGC是原设计的阶段边界，不是可以任意丢弃训练分支。范围近似和softmax一致都不保证hidden数值或函数相等，额外权重提供平滑梯度也不使硬舍入获得真导数。应分别验训练辅助目标、去旁路后的质量与目标后端执行，膜状态/符号、token与microstep及仍用实数的SSM/conv/norm不能从artifact账本消失。打印的round/sign/shape未闭处不补成精确转换配方，局部质量仍弱原模型；每运算工艺能耗模型也不是GPU实测。全部teacher/双路径蒸馏、偏好后训、状态与索引、重复累加和完整质量—能耗回归均计费；导出质量、算子语义或真实预算不合时，保原模型、已验量化和匹配kernel，不由部署少一支批准无损或净节能。

<!-- source-family:SF-2025-ARXIV-2510-04595 -->

时间编码之外，事件执行还要区分“操作数已经就绪”与“存在有效神经事件”。一种专用 spiking 分支先从输入 spike 坐标生成受影响的卷积窗口与事件索引，再用 spike/weight 两路 FIFO 向计算阵列供给；阵列按数据就绪推进，而每个 PE 只消费自身有效事件索引，取得对应权重并更新 LIF 状态。稀疏发现、操作数配对与神经元更新由此成为不同消费者，索引有效也不独证完整状态更新可以跳过；窗口扩散、FIFO/backpressure、权重搬运与状态语义都须进入执行计划。[NEURAL 的有限架构与评价](https://arxiv.org/html/2509.15036v1#S4)还将 pooling 窗口的 spike 数编码为时间，再用单位权重的重复累加替代比例乘法，因而一个模型 timestep 仍包含多个编码、累加与硬件周期，不能当一次发射。其 QK 写回门控是 channel OR 产生的二值 mask，不是 softmax Attention 的等价实现，也不把已有 LLM 权重直接变成 spiking 模型。少 spike 在直接对照中仍可伴随更高延迟与能耗；KD/QAT 的模型质量、资源归一指标与同配置实际运行须分别验收，不能拼接不同模型行的优势。Teacher/训练、量化、检测索引、FIFO/搬运、重复累加和完整回归全部计费；输入/计数、状态或净质量费用不合时，保留原模型、已验 pooling/FC、较简单事件路径或 dense 执行，不由单 timestep、少事件或局部 FPGA 指标批准通用能效和服务 SLO。

<!-- source-family:SF-2025-ARXIV-2509-15036 -->

事件稀疏还可以在存内阵列的不同层级消费，而不只由PE检查事件索引：先按子阵列是否有有效spike作粗门，再以行级mask仅驱动非零输入，把模拟累积、ADC和LIF膜状态接回数字控制；一条[受限spiking Transformer分支](https://arxiv.org/html/2511.06770v1#S4)按权重、spike与时间状态各自寿命选择复用。少激活行可以省驱动动态费，却不使并行阵列周期数随1bit数量等比例减少，转换、mask/driver、缓冲互连和跨timestep膜状态仍付费。软件另有两个不等价的支持选择：按validation firing统计预先固定跳过部分attention blocks，以及按运行中累计logits的置信代理提前结束timestep；前者改变模型图，后者改变本次积分时长，低发放率不证明层无任务贡献，短期高置信也不是已校准正确性。阈值、原模型/量化与SDSA算术、数据流/阵列精度和真实退出人口须共同冻结，联合搜索的有限非支配候选不等完整Pareto最优。质量会随少层/少时间退步，NeuroSim/CACTI与周期分析给的是模型估计，不是实芯片全链能耗或任意LLM softmax的等价执行。原训练、全validation/阈值搜索、所有状态/ADC/搬运与独立质量和实设备延迟能耗均计费；稀疏统计、退出资格或硬件失配时，保完整层/固定timestep、已验数字或常规PIM路径，不由少MAC和模拟倍率批准无损、真实硅片收益和严格实时SLO。<!-- source-family:SF-2025-ARXIV-2511-06770 -->

### 浮点收敛与低位宽 Probe 必须分开验收

浮点 loss 趋稳是当前训练目标的有效信号，但不是所有量化网格的发布证书。沿训练轨迹比较量化行为时，应把 checkpoint revision、probe 的 group、scale/zero-point、是否校准及评估样本一起固定，分别检查浮点质量与低位宽变化；未校准的 weight-only probe 可以观察直接 grid compatibility，不能代替后续恢复算法或真实 kernel 的验收。

受限 [Pythia-160M v1研究](https://arxiv.org/html/2604.15167v1)在154个 checkpoint、同一组32批 `4×512` Pile validation tokens 上发现浮点趋稳与 INT4 probe 明显退化并存。其 INT4 是 group128 非对称、INT8 是 per-output-channel 对称，不能把差异全部归于位宽；训练 fork 的低位宽改善也可伴随浮点 PPL 退步，不支持通用 cooldown 配方或“flatness/kurtosis 是唯一原因”。独立 probe 增加评估成本，失配时可重新校准、保留更高精度或转向 GPTQ/AWQ/QAT；这些修复分支不被该探针否定，最终仍须通过实际格式的质量与执行 Gate。<!-- source-family:SF-2026-ARXIV-2604-15167 -->

静态校准或固定语料的 QAD 在短序列质量与准备成本优先时仍合理；长自回归生成却会让量化误差改变后续 student prefix，原语料不一定覆盖部署策略自己走到的状态。恢复训练可先取得能够采样的低位 policy，再让目标量化 forward 产生 rollout，冻结高精度 teacher 在同一 student prefix 上提供指导，配合任务 verifier 训练。这里 BF16 master weights 的梯度更新不等于 BF16 rollout，teacher 也不是真值；本节拥有目标格式产生的状态分布，第29章仍拥有通用 on-policy distillation 目标。

[低位 on-policy distillation 的受限实验](https://arxiv.org/html/2609.26708v1)匹配起点、语料、steps 与 samples，不等于匹配训练 FLOPs、墙钟或最终质量；报告中的追加 OPD GPU 时间也不能吞掉 QAD 初始化费用。teacher/verifier 与状态分布共同变化，未隔离各自唯一因果；部分 baseline 的 embedding/head 精度及实现不同，个别代码与 QA 任务仍退步。新 rollout、teacher 评估和独立长生成回归都有成本，训练中的量化 forward 更不证明部署低比特 kernel 已验收。终止、重复或任务质量恶化时，继续比较普通 QAD/PTQ、更高精度与已验证生成路径，并对实际 artifact 单独执行质量和执行 Gate。<!-- source-family:SF-2026-ARXIV-2609-26708 -->

### Post-quantization Recovery 必须同时通过质量与执行 Gate

恢复也不能默认独立于校准选择：校准数据先决定低位可表示模型的起点，有限预算的恢复数据再沿这个起点更新，即使 bitwidth、assignments 和恢复 token 预算固定，哪一类恢复数据更合适也可能反转。应联合比较 calibration×recovery 组合，并保留不恢复的起点；[短预算 YAQA 在 web/math 上的受控对照](https://arxiv.org/html/2610.28537v1)支持这个接口，不推出“缺哪个域就补哪个域”、所有量化器同规律或长预算仍相同。验收还要分开 QA、代码/数学生成、instruction-following 与实际 prompt/精度，较高平均 QA 或更低重构误差不签全部能力保留。联合搜索、teacher/codebook 更新和每个候选的独立评价均增加费用，dequantized 质量与估算 packed bytes 也不等低 bit kernel 实测收益；恢复无稳定净增益时保留原 PTQ、不恢复或更高位宽，而不为走完配方继续训练。<!-- source-family:SF-2026-ARXIV-2610-28537 -->

恢复低位权重还可以固定可执行的 scalar grid，而把每个权重落在哪个点变成优化变量：用辅助 logits 提议离散 assignment，与 group scale 一起按校准重构目标训练，再退火并硬化为普通标量码。[GSQ 的有限对照](https://arxiv.org/html/2604.18556v1)在更高位宽只搜索初始码附近的少量位移，不是全网格全局最优；它以额外训练状态换部署格式兼容，而非必须引入向量码本 lookup。辅助 logits 会显著增加校准期内存，分块驻留、数据、退火、scale 微调与搜索全部计费；未量化的 embedding、共享层和 scale 也要进入完整 bytes。量化张量的名义 bits、跨 GPU 数归一的吞吐或兼容某个 kernel，均不认证整模型同精度、同卡延迟或质量无损。敏感切片、长上下文或完整预算不合适时，保留原 PTQ/QAT、更高位宽和独立质量—执行 Gate。<!-- source-family:SF-2026-ARXIV-2604-18556 -->

极低位宽的 additive codebook 量化还要区分两种自由度：在固定 centroids 上搜索更好的 assignment，以及改变 centroids 本身。逐码本拟合残差便于初始化；容量很有限时，早期 centroids 已限制后续表示，增加 assignment 搜索宽度未必能修复它。一个条件分支仍沿残差顺序处理码本，但按 activation 二阶统计定义加权重建误差，在 E-step 重分配索引、M-step 更新 centroids；这是离线表示选择，不是 runtime 自动纠错。<!-- source-family:SF-2026-ARXIV-2604-08118 -->

该分支增加二阶统计、交替优化与校准时间，block-diagonal/damping 近似也限定了目标；不能把容量 proxy 当作进入良好盆地的充分条件。作者少量 2/3-bit 模型、单 seed 与有限 C4 校准只支持受限质量取舍，其中 perplexity 改善并不处处伴随下游分数提高，校准后选择又使用了 WikiText 指标。它没有证明 lookup runtime 加速；普通 residual 初始化、固定码本搜索、更高位宽和其他 PTQ 路线仍应依据独立质量与实际执行成本共存。<!-- source-family:SF-2026-ARXIV-2604-08118 -->

同一加法码本产物若要服务多种精度，不能把“完整重构有效”当作任意删后续码本仍有效。逐精度独立量化容易各自验收，却要维护多份资产；另一分支在拟合时同时重建前 k 个有序码本，对各前缀的 activation 加权误差求加权和，主动让较早码本承载粗信息、后续码本补残差。码本次序、前缀集合、训练权重与校准输入共同定义产物，部署 k 是独立质量配置，不是从最高精度自动继承资格。

[受限多精度码本对照](https://arxiv.org/html/2606.12876v1#S5)在多数受测切片改善了直接丢普通码本的退化，却仍有前缀劣于同精度专门量化或原 drop 的切片；作者至少保留三个码本的规则也不是无损保证。Gaussian/fixed-data 重构理论不认证真实模型和有限码本最优，较少索引 bits 仍须加上码本、scale 和未量化张量，单产物亦不证明在线切换或 kernel 提速。所有前缀训练/搜索、重构和独立任务回归都计费；质量、容量或执行预算不合时，保留更多码本、独立精度产物与成熟量化路径，不让省资产份数替代运行验收。
<!-- source-family:SF-2026-ARXIV-2606-12876 -->

码本拟合也可先用带均衡约束和熵正则的 soft assignment 更新 barycenters，再丢弃这份软矩阵，以最近 centroid 的 hard assignment 编码实际权重；均衡的是离线拟合人口，不保证推理 artifact 各码被均匀使用。[BARQ 的条件分析](https://arxiv.org/html/2610.04490v1)中，固定几何与正温度下精确软子问题的下降，不自动成为 hard distortion 下降；从软分配硬化所付的惩罚须被拟合收益覆盖，有限 Sinkhorn 迭代与 mass floor 也不能直接继承精确论证。有限校准、模型和任务中仍有 perplexity 或任务反退，与其他方法相同 index bits 不代表完整 bits-per-value 相同。Sinkhorn、centroid 更新、校准及全部码本/metadata 计费，原文未验证端到端加速；软硬目标失配或质量费用不合格时保留普通 nearest-centroid、原 residual codebook、更高位宽及独立执行验收，不把均衡训练当作无损编码。<!-- source-family:SF-2026-ARXIV-2610-04490 -->

码本量化若另保一小组高精度权重，还必须规定两条通路怎样合成。一个稀疏分支先按 channel scale 得到归一权重 `Wn`，用权重幅度与 Hessian diagonal 的近似敏感度选择集合 `Ω`，把这些位置置零后量化剩余 body 为 `Q(B)`；随后保存的高精度残差应是 `(Wn−Q(B))[Ω]`，而不是直接保存 `Wn[Ω]`。原因是原先置零的位置仍可能被码本映射到非零 centroid，直接加回原值会重复计算该贡献。最后合成 body 与稀疏残差、再恢复 scale；这是离线 artifact 的坐标与合成关系，不是 runtime 自动修复，也不证明敏感度代理等于任务风险。<!-- source-family:SF-2026-ARXIV-2601-06959 -->

稀疏精度用 residual、索引、scale 和 codebook 费用换取局部权重恢复，不能只报 body bits。[HAS-VQ 的受限证据](https://arxiv.org/html/2601.06959v1#S2)只有 SmolLM2-1.7B-Instruct 的 WikiText2 perplexity 与包含这些产物的 storage BPP；它没有验证 GPU 解码 kernel、prefill/decode 延迟、并发 SLO 或完整能力无损。`Ω` 的浮点恢复也不使其余量化权重无损。敏感度校准失配、稀疏访问开销或质量/执行不合算时，固定码本、更高位宽及原 PTQ/QAT 仍可保留，不能把存储下降当作运行提速。

离线逐列量化也要先冻结“要恢复的输出”。未量化列随补偿步骤不断改变时，用当前已补偿权重产生参照，虽然便于局部更新，却会让参照跟着误差走；若目标是保留原始模型行为，应保存原始浮点权重与浮点输入的输出，将残差分成上游输入量化误差和本层补偿权重偏离原权重的误差。后者不是又一份上游误差，而是迭代过程自身改变了校准坐标。可以预计算相应矩阵并在逐列更新时带入这项残差，不必把恢复变成在线 controller。<!-- source-family:SF-2026-ARXIV-2604-07955 -->

固定原始目标增加校准计算、矩阵状态与峰值内存，并不改变低比特 kernel 的发布条件。作者在 GPTQ/GPTAQ 与所测 Llama 配置中得到质量改善，但旋转、位宽与模型的组合仍可能严重退化；单卡 H20 的校准时间也增加，不能把离线补偿直接称为推理加速。输入分布、原始坐标或目标格式不相容时，重新校准、更高精度和普通 PTQ/QAT 仍是合理回退。<!-- source-family:SF-2026-ARXIV-2604-07955 -->

固定原始浮点输出后，还要问输入量化误差中哪些部分能由本层权重补偿。冻结校准输入及变换，记量化后的输入矩阵为 Z̃，它的列空间投影为 Π；相对于最小二乘补偿权重，输出误差可精确拆成落在该列空间中的权重拟合误差，以及与其正交的输入残余。后者对这个固定输入矩阵不能靠继续改变权重消除；前者的无约束最优也未必落在低比特可表示集合内。因此补偿搜索与改变输入表示是两种自由度，不应把所有残余都交给更宽的权重搜索，也不把一次最小二乘解当作低比特无损保证。

选择输入变换时，persistent outlier 与普通通道统计可分别进入残余上界；据此选择符号旋转和缩放，是界引导的校准分支，不是精确误差再多出两个独立项。L2 与最大幅度缩放来自不同放宽，实际以完整输入近似普通通道统计也须另验；无 clipping 的理论条件不能静默继承给带 clipping 的实验。更低 perplexity 并未使所有任务准确率更好，候选旋转、teacher/scoring 与补偿筛选均付校准成本，低位模拟结果不证明目标 kernel 更快。统计失配、下游质量回退或执行成本不合适时，保留原始目标补偿、较简单变换与更高精度。 [必要机制与反证](https://arxiv.org/html/2609.21450v1)。<!-- source-family:SF-2026-ARXIV-2609-21450 -->

静态 correction 在量化误差近似由 layer 决定时简单；若误差随 token 和输入变化，同一补偿对所有请求都会浪费容量或过度修正。一个条件分支先用诊断器定位高敏感层，再由 per-token gate 提出 error compensation，runtime 通过 fused kernel 执行；gate 只拥有补偿 proposal，量化回归与 serving SLO 共同决定该 artifact 是否可发布。

这种恢复能缩小低比特质量差距，却增加补偿参数、动态分支、kernel shape 和 TP 同步状态。未覆盖 shape、并行布局或延迟抖动超界时，应回退原 W4 或更高精度路径。作者结果只覆盖披露的 per-channel 量化、模型与 serving 设置，不能把质量恢复率或低于 1% 的内存开销外推为任意 engine 的生产收益。
<!-- source-family:SF-2026-ARXIV-2606-11244 -->

恢复也有纯离线的替代分支：如果两个任务共享同一 pretrained 初始化与参数坐标，可以在 donor 上比较普通微调与 QAT 的权重差，再把缩放后的差分加到 receiver，最后按目标格式量化。这里转移的是在该坐标系中学得的补偿方向，不是动态 token controller；同架构、同初始化和相容的量化配置因此是适用前提，不能把任意两个 checkpoint 的相减解释为可移植知识。<!-- source-family:SF-2026-ARXIV-2604-03420 -->

这种做法减少 receiver 专门训练的需求，却把风险转为任务负迁移和差分幅度选择。幅度为一也可能比不转移更差；在 receiver test set 上扫描幅度只给出经验上界，不能称部署时已经零样本选好了参数。现有 ViT、3-bit weight-only 模拟量化证据没有证明 LLM 或真实低比特 kernel 更快。缺少独立 calibration、坐标兼容或逐目标质量验收时，应保留普通 PTQ/QAT，而不是把 donor 的成功当成 receiver 的发布证书。

同一linear的位宽也可按输入通道划分，而不让全部通道共享最低精度或另加一条修正矩阵。先用校准人口估计各层MX4/6/8份额，再按activation通道幅度统计确定索引；权重沿同一reduction坐标离线重排并量化，在线activation才执行匹配的reorder-and-quantize，各格式GEMM共同累加结果。共享block scale、通道索引和weight列必须一致，平均5.x bit的产物不是全W4，更不因低位Tensor Core峰值就自动省去重排与多路执行。

[MicroMix的有限Blackwell对照](https://arxiv.org/html/2508.02343v1)支持这一算法/布局/kernel联合分支，不证明以INT8标量误差为参照的阈值可保整网质量或任意新输入的outlier。离线份额的跨语料局部稳定只是校准假设，质量仍会退；不同group size与改过的baseline也不能提供纯格式因果。Kernel、block与端到端倍率应分开，局部8–46%不等完整模型同倍率，权重准备及在线reorder仍占真实费用。校准/阈值与比例搜索、权重重排/packing、activation在线变换、多格式累加和独立任务/请求回归均计费；分布、格式支持或净质量费用失配时，保统一FP8/更高精度或已验较保守份额，不以低平均位宽批准通用无损提速。

### 一个 Anchor Artifact 支撑多格式，不等于一次验收覆盖所有格式

目标位宽和硬件固定时，为每种格式分别训练或校准 artifact，边界最清楚；代价是 checkpoint、训练与发布组合随格式数增长。弹性推理希望根据设备、负载或质量预算在多种 MXINT/MXFP 格式间切换后，可以用 multi-format QAT 产生一个较高精度 anchor，再通过确定的 slice-and-scale 规则派生低精度 artifact。

这减少重复训练，却把责任转移到 artifact identity：registry 必须同时记录 anchor revision、转换规则、目标格式、backend/kernel compatibility 和逐格式 acceptance evidence。转换器只产生 proposal；每个目标格式仍要分别验证质量、实际 kernel 路径、内存和端到端 latency，scheduler 不能因为共享 anchor 就假设不同格式等价。

QAT 增加训练约束，运行时转换增加 kernel 与缓存组合，未见模型、格式和硬件仍可能出现精度或性能回归。任一 acceptance gate 失败时应回退 anchor 或已验证的高精度 artifact，而不是在请求路径继续试探未知格式。

<!-- source-family:SF-2026-ARXIV-2604-00529 -->

单一 anchor 的多位训练还须决定“这一步在哪个精度上更新”，而不只定义如何派生 artifact。共享指数的 SEFP 可在一组权重中取最大 exponent，对齐各自 mantissa 后截尾为嵌套位宽；这是已知表示机制，不是新精度自带的质量保证。[OTARo 的受限分支](https://arxiv.org/html/2511.13147v1#Sx3)以浮点 master 和 STE 接收不同位宽的监督 loss，用损失与被选次数组成探索分数选择下一精度，对超低位采样则累积若干 batch 的梯度总和后更新，其余位正常更新。它把格式、路径选择和更新时钟耦合，区别于每精度独立训练或只对多个整数切片做离线补偿；这里的 asynchronous 指延迟累积，不是多 worker 异步，也不消除 master 与 optimizer 状态。

路径分数需要初始次数、各位 loss 的刷新/缓存权限，延迟总和还要绑定学习率、穿插高位更新和尾残余；不除累计次数会改变有效步幅，不能把它只解释为降噪。拟合后的残差均值接近零不证明独立噪声或普遍收敛，有限 batch 上限也不构成探索项归零的定理。作者有限模型/六位宽的任务平均值改善仍伴个别任务反退，跨位宽标准差不是 seed 不确定性；单产物可截尾更不认证任意 kernel 原生执行或同质量服务净速。原预训练/适配、全部位宽 loss 与路径探索、累积和调参回归、metadata/packing、解码与逐精度任务及后端验收均付费；读口、更新尺度、低位质量或执行预算失配时，保独立精度训练、固定较高位 artifact 与成熟量化路径，不因一次共训或较小 payload 绕过每个目标格式的验收。
<!-- source-family:SF-2025-ARXIV-2511-13147 -->

共享 anchor 也有无需 QAT 的离线 PTQ 分支：固定 parent 整数网格、scale 和 zero-point，对同一候选同时计算多个目标位宽切片的校准误差，再把各位宽残差的平均值传给尚未量化的权重；候选投影中的位宽权重与误差传播的平均规则是不同操作。格式支持低位切片，不等于把独立高位 PTQ 直接截断后仍保持低位质量；目标位宽、整数切片的舍入和 clamp 规则以及跨 bit 误差更新，都需成为 artifact 身份，不能沿用为任意浮点格式的截位规则。额外校准与非均匀 per-layer 预算搜索换来单 parent 的部署选择，但未直接优化的位宽仍需单独验收；可切片也不授权逐 token 动态路由，受限反侧中静态配置已占优。实际 kernel、batch 区间或质量验收失败时，独立 PTQ/QAT 与已验证高位格式继续成立，单 token 测量更不提供生产吞吐保证。<!-- source-family:SF-2026-ARXIV-2602-03537 -->

离线多位宽校准还可以共享补偿容量，而不只共享整数 parent：较高位宽先使用小 rank 的 adapter，较低位宽再追加嵌套 rank slice，并分别优化 clipping；校准后继 block 时，还按不同位宽输出的 token 相似性选择高位 feature 或混合 feature。这改变的是补偿容量与校准输入的跨位宽耦合，因此 rank 切片、clipping、混合规则和校准人口都须绑定 artifact，不能解释成逐 token 免费切换。[QuEPT 的必要机制与对照](https://arxiv.org/html/2602.12609v1)在固定总 rank 的局部比较中改善低位质量，却有高位略逊独立 adapter 的反侧；额外 adapter、feature 生成与逐格式回归均有成本，单设备校准时间也不证明 LLM kernel 更快。跨位宽干扰、质量或实际 kernel/SLO 失配时，独立 PTQ/QAT 与已验收的高位格式仍是合理回退。<!-- source-family:SF-2026-ARXIV-2602-12609 -->

#### 硬件链路限制下，只校正活跃通道的误差

固定低位权重容易驻留和执行，但 decode 的大幅激活会放大对应输入通道的量化误差，敏感通道也可能逐 token 变化。[QDEC 的受限旁路](https://arxiv.org/html/2412.20185v1#S4)不整体替换 GPU 权重：GPU 仍执行低位主 GEMV，把浮点权重与主量化权重的差值另做低位编码并存在 host；当前激活提出需校正的输入通道，只走 PCIe 取这些残差和所需尺度，在 GPU 做校正 GEMV 并加回输出。与静态分配更高位宽不同，这里在线选择的是近似误差项；也不是把整个算子放回 CPU。

低位主路径、残差编码与输入通道索引必须配对。只取部分残差不能恢复完整浮点输出；筛选、PCIe 与两路竞争无法被主 GEMV 隐藏时，旁路反会增延迟。论文给出 RTX 4090 上特定小算子几乎没有重叠余量的反例，端到端对照亦有显存不足而排除的配置，不授所有模型/batch 的加速保证。准确性要求较低或链路预算不够时保留已验的无校正低位路径；若精度不过关，则考虑更高固定精度，而不是让选择器无界扩大搬运。下一节的同一量化权重按位切分，是另一种消费合同，不依赖这个浮点误差旁路。
<!-- source-family:SF-2024-ARXIV-2412-20185 -->

#### 同一量化网格也可按 Bit 与 Memory Tier 分工

独立 draft/target 副本便于分别治理格式；容量受限且数据通路支持共同整数网格时，也可让两者共用一份 bit-nested 表示。高位驻留快存，低位留在外存；draft 只读取驻留高位与 hot-expert 子集，target 则恢复完整 router 和量化权重。表示合同须包含共同 scale、bit 解释和高位舍入规则，不能把任意格式截断都叫相容。执行侧可在每个 projection 上分别计算两 tier 的 partial sum，在依赖的非线性/下一 projection 前合并和重排；输出验证与提交仍由完整量化 target 拥有，而非 draft。

这节省独立副本，却增加低位搬运、partial-sum 同步、expert-pool 更新与 KV 争用，不能从存储节省推出加速。[ELMoE-3D v1](https://arxiv.org/html/2604.14626v1)的 INT8/G32、MSB4/LSB4 分支只相对该量化 target 建立验证合同，非原始浮点模型无损；GPT-OSS 的 MXFP4 experts 不使用相同 bit 轴。证据来自 ASAP7 synthesis 与 Duplex/Ramulator cycle simulation，非硅或生产SLO测量，量化 SD 也有低于1×的配置。格式不相容、快存不足或合并成本超出收益时，独立 artifact 与 target-only 路径仍合理；第48章继续拥有 proposal/acceptance 原理，本节只拥有存储表示与执行数据通路。<!-- source-family:SF-2026-ARXIV-2604-14626 -->

同一份整数权重的位片内部还可能有可复用的计算，而不只在不同memory tier间分工：把少量weight行组成bit-group，将相同bit列对应的activation先归入共享partial sums，再按列模式和位权重重建输出；对足够稀疏的位片列另做零/非零编码，并让group、解码与实际布局对齐。[受限bit-slice执行分支](https://arxiv.org/html/2509.10372v1#S3)的精确性只相对给定整数表示和正确累加语义，不恢复原FP模型，也不能传给另一路按部分位阈值筛KV的近似选择。group较大会指数增加重建开销，较小则少了归并机会；非零标记、CAM匹配/索引、地址、编解码和shift均计费，少ADD或更高bit稀疏不自动变成净延迟与能耗收益。量化网格/符号位、group、编码/解码、累加和后续requantization应共同验收；综合与周期模型不等流片或服务SLO，格式、质量或净费用失配时保原packed整数、普通GEMM/未压缩位片和完整attention，不用精确重建的名字批准近似KV无损。

<!-- source-family:SF-2025-ARXIV-2509-10372 -->

### NPU Static Quantization 需要把 Integer-only Boundary 编进 Artifact

高保真 PTQ 若依赖 runtime calibration、动态 scale 或浮点 fallback，在通用 GPU/CPU 上容易部署，却可能不符合只接受静态 integer graph 的 NPU。对应分支要在 build-time 固化 scale、zero-point、operator coverage、requantization 与 layout，使 runtime 不再猜测量化状态；converter 拥有整数图与 unsupported-op report，device runtime 只执行已签署 artifact。

这用更窄的动态范围、校准偏差和 backend-specific graph 换可预测的 NPU 执行；任一算子回退浮点、scale overflow 或图重写不一致，都可能让“全静态”声明失真。GPU 浮点或 mixed-precision path 在模型变化快、NPU coverage 不足时仍更稳。`arXiv:2605.20295v1` 的 §4、§5 与 Appendix H 只支持其 fully static integer quantization 和受测 on-device NPU，不证明其他 NPU、模型或 workload 获得相同质量、内存或 latency。

<!-- source-family:SF-2026-ARXIV-2605-20295 -->

采用前文的 [QAT 累加预算](#ptq-与-qat-是产物形成方式不是两类推理-kernel)时，导出器应在可执行产物中标出每个累加器实际收到的操作数、零点校正位置与范围证明覆盖的子图。[同机制的早期稿](https://arxiv.org/html/2301.13376v1#S6.SS1)只提供图像任务和 FINN 的原型证据，不能据此说前述 NPU 路线采用了这种设计。<!-- source-family:SF-2023-ARXIV-2301-13376 -->

异常通道也可以用额外整数分支重构，而不必永久保高精度旁路。一条[受限 outlier 表示](https://arxiv.org/html/2604.04701v1#S3)将选中列拆为缩小后的body与aux，按Y_body+(2^exp−1)Y_aux重组；统一整数精度没有取消第二次乘法、列选择、scale和结果重组。Exp=1与exp=2支付的组合工作不同，outlier规则与calibration人口仍须绑定artifact。原文只有fakequant质量实验，没有实际packedINT/NPU kernel或latency；低位切片可弱于高精度outlierbypass，不把整数兼容性认证为已加速。拆分、校准与真实backend全费不合算或质量失配时，保留更高精度/混合旁路、原矩阵与已验整数图，不由数值重组公式签发全NPU部署。<!-- source-family:SF-2026-ARXIV-2604-04701 -->

### MoE 的 Calibration Identity 必须覆盖 Expert Activation Distribution

Dense 模型用 token-average calibration 估计一组层级 scale，在 activation 分布均匀时最简单。MoE 改变了采样单位：router 让不同 expert 以不同频率接收 token，平均校准集会被高频 expert 支配，低频 expert 的 outlier 与误差可能在离线均值中消失，却在特定领域请求中集中暴露。

<!-- semantic-body-binding:SF-2025-ARXIV-250503804-MOEQUANT:start -->
因此 quantization artifact 除了 bit-width、scale 与 calibration corpus，还应绑定 router/expert identity、per-expert activation count 和覆盖阈值。Expert-balanced sampling 可以提高低频路径覆盖，affinity grouping 可以共享相近 expert 的 scale/kernel，但二者分别增加校准成本、grouping drift 与 layout complexity；统一 bit-width 在 expert 行为接近或证据不足时仍是更容易验收的 baseline。MoEQuant 的实验只证明作者模型族、数据集、bit-width 与硬件合同中的质量—内存结果，不证明所有 expert 都应使用同一策略，也不证明端到端 serving 必然加速。
<!-- semantic-body-binding:SF-2025-ARXIV-250503804-MOEQUANT:end -->

代表性 expert activation 难以取得时，位宽分配还可尝试不依赖样本的权重结构代理，而不取消后续量化校准。一个受限分支对各 projection matrix 的权重谱做固定尺度子采样，以尾指数估计重要性，再把它与权重方差、随位宽衰减的噪声代理组合，在参数加权的总 bit 约束下为每个矩阵选择一个位宽。它避开按校准路由频次直接排序，却把重要性判断交给谱尾假设；整数规划最优也只针对所列候选与可加代理，不证明真实任务损失全局最小。Artifact 应分别保存谱估计/映射、目标矩阵与 bit-map、预算及后续 quantizer/calibration 身份，不能只登记“免校准”。

[AlphaQ 的有限 MoE 对照](https://arxiv.org/html/2606.04980v1)中，仅噪声代理可差于统一分配，重要性映射的强度也因模型而敏感；高分辨率均匀误差近似在极低位宽下仍需任务回归。分配不读样本，不代表实验中的 GPTQ 不读样本，更不保证 router 或未见领域不受量化影响。谱估计、求解、GPTQ 校准、packing 与质量验证均付费；layer 平均 bits、全模型权重与含 metadata 的驻留 bytes 不能混用，decode fusion 与 metadata caching 的收益也不能归给分配器。代理失配、敏感任务或实际布局不合时，保留代表性/分层校准、统一或较高精度；最终质量与完整执行预算另验，不由分配目标签发无损或服务加速。<!-- source-family:SF-2026-ARXIV-2606-04980 -->


数字MoE的量化也会改变路由，而不只改变已选expert的数值输出：先前MHSA的误差进入router，可能让原本接近边界的expert互换。一个分层校准分支先量化MHSA，再用完整精度路径提议的TopK router logits校准仍保原精度的router，随后才量化该层experts；校准目标聚焦哪些候选仍应被选中，不是把所有低概率expert等权重重构。比较交换完整/量化路由分数的对照，只支持路由偏移是部分损伤来源，不使原route成为语义真值，也不证明消除所有累积误差。

[EAC-MoE的有限方案](https://arxiv.org/html/2508.01625v1)还按当前输入sequence的expert选择频率，跳过低于均匀期望份额乘阈值的expert。这是prefill中已有多个token时的条件删选，不适用于单token decode，也不等永久删除某个低频expert。更强阈值可明显损坏质量，router校准亦不消除量化本身的误差；MHSA/expert位宽、router、校准语料和频率阈值应共同发布。校准、完整精度参照/统计、动态删选与packing均付费，权重容量和固定batch/长度的局部延迟不替代含KV的完整服务预算；分布或质量失配时，保更高位宽、完整expert路径与普通逐expert校准，不以低频率授语义无损和全解码加速。

#### Analog CIM 的 MoE 校准要同时修 Expert 与 Router

在数字执行上沿用 clean-trained router，只校准权重或 activation scale，默认噪声不会改变 expert 相对选择；analog CIM noise 会同时扰动 expert 输出和 router logits，进而放大 load imbalance。部署 artifact 因而需要把噪声模型、expert replacement、router calibration、placement 和 routing histogram 绑定在一起，校准器只能提出补偿，release gate 仍根据质量与负载证据决定启用。

联合补偿提高受测噪声下的稳定性，却增加备用 expert、校准数据和硬件特定状态，也可能随芯片老化或 workload 漂移失效。噪声低、数字 fallback 充足或 router 稳定时，普通 per-expert calibration 仍更简单。`arXiv:2605.11800v1` 的 §2–§4 与结论只支持其 real-chip-calibrated noise、模型和实验，不代表所有 CIM 或生产流量。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-11800 -->

这类噪声适配不只发生在 MoE router，也可能作用于 dense attention 的内容路由：最终预测或 logits 贴近，并不约束中间注意力统计。一个训练期分支用同 checkpoint 的冻结 clean 路径监督噪声路径，在 task/logit 目标外对齐选定 head 的汇总注意力分布；漂移与 clean 集中度可提议有限对齐预算，却不证明 teacher 路线是唯一正确语义。[有限 W8A8/NeuroSim 对照](https://arxiv.org/html/2610.22065v1)包含组件消融和给定噪声强度失配测试，但不是实芯片、任意老化或生产流量保证；attention 单独对齐在高噪声下也不能替代任务与输出监督。额外 teacher 前向、统计存储和选择校准增加训练成本，较少 head/block 的版本仍需单独验质量；移除训练目标后推理图不增加该分支，不等于已经测得同能耗或 SLO。硬件噪声与任务不匹配、质量或预算退步时，保留原 noise-aware training、较高精度或数字 fallback，不由更低 attention drift 批准部署。<!-- source-family:SF-2026-ARXIV-2610-22065 -->

模拟存内计算还须区分误差进入的位置：input weight/activation量化与partial sum后的ADC舍入，不共享同一敏感度。一个受限分支在声明的近似零均值、弱相关噪声及局部二阶条件下，将GEMM输出的loss曲率代理与输入分块数、数值scale共同定价，再按实际ADC转换增量费分配分辨率；同一macro共用resolution时，可复用离线通道排列把相近敏感度放到一组，并沿后续权重、head和RoPE配对同步传播逆排列。[SMART-AIMC的必要控制](https://arxiv.org/html/2611.01707v1)支持这种ADC输出噪声—物理分组的接口，不使empirical Fisher成为完整Hessian、greedy成为全局最优，或让单block低相关证明所有芯片噪声独立。静态排列融合不新增该次运行的重排算子，却仍支付校准、图变换和完整质量回归；更低KL也可能伴任务准确率退步，低ADC预算甚至使某些模型失效。作者能耗是固定映射下七类projection及其相关开销的模型估计，排除其余attention/vector算子，不能称真实全模型能耗或吞吐收益。ADC噪声、共享组、校准人口或质量预算失配时，保统一较高resolution、已验数字路径与原排列，不以平均敏感度或局部projection效率批准无损和部署净省费。
<!-- source-family:SF-2026-ARXIV-2611-01707 -->

### Fractional Precision 只有落到 Physical Layout 才是部署预算

整层统一 bit-width 在模型、shape 与设备稳定时仍是最容易验证和部署的方案；问题出现在内存预算落在 W3 与 W4 之间，而少量 activation-salient channel 又确实需要更高精度时。只给每个 channel 分配 2/3/4/8/16 bit，得到的只是逻辑预算：若 Runtime 需要逐元素分支、反复 requantize 或搬运不规则 layout，理论节省会被控制流和内存流量返还。

假设每四个等长通道中，两条用 3 位，两条用 4 位，平均正好 3.5 位。若执行器每组按最高位宽读，交替摆放就可能每组都付 4 位。把同位宽通道聚到一起才有机会省下空间，但同时也改变了通道坐标。例如交换两项输入却没交换对应权重，原来的 2×1 + 3×4 = 14 就变成 2×4 + 3×1 = 11。如果同一输入还供别的投影使用，要么让它们一起适配新顺序，要么另做转换。

因此 fine-grained quantization 必须继续经过一个物理实现链：`saliency + average-bit budget → CPU-aligned precision palette → bit-homogeneous block clustering → compatible permutation propagation → generated SIMD/LUT kernel → measured bytes, latency and energy`。Compiler 拥有 permutation、block layout 与 kernel selection，量化 artifact 必须同时版本化 calibration、bit map、layout 与 target ISA；只有实际 backend 能直接消费该 layout 时，fractional bit budget 才成为可执行的部署预算。

这条路线用更精确的 capacity fitting 换取 compiler complexity、专用 kernel surface 与跨 operator permutation 约束。规则 shape、预算充足或缺少异构低 bit kernel 时，uniform per-layer precision 仍更稳健。作者在三类 CPU、batch=1 与给定模型/任务上的结果只支持该 contract 下的可行性；nominal average bits 不能外推为任意硬件上的物理 footprint、latency 或 energy 收益。

当压缩格式与算子融合会互相改变成本时，只先给每层分 bit、再让编译器融合，可能错过满足同一预算的更好组合。一个[受限的联合选择分支](https://arxiv.org/html/2509.20214v1)把候选从“层、量化器”扩成“可融合的同输入层组、量化器”，要求每层恰被一个选中组覆盖，再用敏感度加权误差代理和目标设备的分组 profile 同时选表示与执行路径；q/k/v 或 up/gate 能共享输入，不等任意相邻层都可拼接。二维码本、滑窗位流或行分区给出的 fractional bitwidth 是平均存储码率，仍须连同 scale、LUT、rotation、解码和矩阵乘 kernel 冻结，不是硬件天然支持每标量半个 bit。Gaussian 率失真与连续位分配只限定理想 surrogate，有限候选求解、加总的 latency profile 和公共 overhead 分摊也不批准真实全局最优；较低 PPL 仍可能伴下游 accuracy 反退。“data-free”同样会自生成样本并逐层扰动、前向拟合敏感度，全部制备、量化、profiling、搜索与完整请求回归都计费，权重 bit 预算更不包含全部 KV/workspace。模型、batch、输入形状或设备改变后应重新验质量与成本；代理、kernel 支持或摊销不合时，保留统一格式、小候选集、普通 PTQ 或原高精度路径，不从更细位数和局部 decode 吞吐签服务 SLO。

<!-- source-family:SF-2025-ARXIV-2509-20214 -->

Recurrent state 的精度预算还取决于误差写入之后会存活多久、怎样被未来 query 读出。同样的单次舍入误差，较弱 decay 或更频繁 writeback 可能使累积压力不同；在 stationary、外生输入和独立零均值噪声等条件下，可用 observability Gramian 描述未来 readout 的 expected error，再与归一化数值 range 共同提出逐行 bit allocation。它细化误差预算的来源，不改变前面的物理 layout 契约；连续高率解经过取整、截断与范围估计后，仍只是低位整数分配的代理。

平均 erase 率不能代表每个误差方向：与反复写入 key 正交的误差可能长期不被擦除，deterministic rounding 的相关性也违反独立噪声前提。EMA、scale 与 bit-map metadata 必须计入存储和执行；作者 fake-quantized state 在部分 model–budget 切片不如 range-only 或其他格式，检索仍低于 FP32，而且没有真实 packed kernel 计时。因此不以 Gramian 分数认证任务质量或 serving 加速；工作负载、writeback cadence 或敏感方向失配时，保留 uniform precision 或高精度状态，并以实际质量与物理成本共同验收。[原文 §2–6](https://arxiv.org/html/2609.30950v1) <!-- source-family:SF-2026-ARXIV-2609-30950 -->

### 量化验收不能只看平均分：逐例一致性与分布漂移

当上线判断只关心平均 perplexity 或 task accuracy 时，aggregate metric 是便宜且合理的 baseline。但相同平均值可能来自不同样本的正确与错误互相抵消；对于需要可重放、路由或安全审计的系统，“总体分数没变”并不能证明量化前后的逐例行为等价。

量化 acceptance contract 因此应从单一 aggregate score 演进为三层证据：

```text
aggregate quality / perplexity
→ per-example correctness agreement
→ internal distribution drift + workload-slice release gate
```

逐例 agreement 说明决策是否发生交换，attention/logit 等 distribution diagnostics 帮助定位漂移发生在哪里；二者都不是普适安全证明。Release evidence 必须绑定 checkpoint、quantizer 与 scale semantics、runtime/hardware、输入输出 slice 和 evaluator。不同 checkpoint、校准集或 kernel 更换后，旧阈值需要重新验证。

搜索大量量化配方时，可以先让候选在目标推理 kernel 上读取同一批隔离的全精度参考前缀，用下一 token 分布偏差便宜排序；搜索方只见分数，不能用参考轨迹调配方。[受限实证](https://arxiv.org/html/2611.23388v1#S4)中，固定前缀偏差下降的候选在自己继续长生成时反而更常循环或截断，因此仍须在真实自回归路径上另验结束与任务结果。把比较指标、长生成以及格式与 kernel 回归分别计费；长输出失效就保已验产物或较高精度，不让排序代理取得发布权。

<!-- source-family:SF-2026-ARXIV-2611-23388 -->

逐例质量还可把“能按要求输出某个词”与“能独立解释这个词的意义”配对检查。受限稀有英文词实验观察到词面仍可生成、定义却更易错误，说明输出包含目标字符串不等于该项语义读出保持；这也不证明所有正确用法已经丢失。[Saying, Not Knowing 的对照](https://arxiv.org/html/2610.04403v1)覆盖所测 429 词及模型/量化 recipes，部分 reference 本身是 Q6/Q8，并非统一 FP16；词干/同义词评分和 judge 也可能产生量化相关误差，有限人审不把它变成词义真值。不能由一个 PPL 阈值预测全部语义退化，也不能忽略家族、recipe 和非单调例外。应绑定词项、原定义、词面与词义判据、reference 精度及 evaluator，另付配对调用和人审核验；敏感词义回归时提高精度或保留原模型，不以字符串复现或平均分放行。<!-- source-family:SF-2026-ARXIV-2610-04403 -->

更多诊断带来额外推理、存储和 evaluator 成本，也可能在未覆盖 slice 上漏检。作者对四个模型、llama.cpp 量化配置和离线数据集的结果不能推出通用“安全 bit-width”；低比特方案仍可在自己的 workload contract 内通过独立校准后成立。量化机制与 execution artifact 由本章拥有，跨 slice calibration、证据保留与 release governance 交给第 66 章。

逐例退化被发现后，还要分清是信号仍可被读出、只是沿层传播衰减，还是接收较精确信号的组件也不能正常处理。层内线性 probe 只能给出“在该位置可解码”的线索，不能证明模型实际使用了它；需要在同一失败样本集合上配合参考 activation 局部替换、消融与敏感层精度保护，检验输出是否随干预恢复。前一种情形可尝试局部提高精度或校准，后一种情形不能靠无条件叠加补偿放行，应回退更高精度，或另行训练、重建执行 artifact 后重新验收。这比只看总分或统一加 bit 更能定位修复责任，但增加逐层实验成本，也可能把 probe 的相关性误判为因果。<!-- source-family:SF-2026-ARXIV-2604-19884 -->

受限研究中的“4-bit 错误样本基线为零”来自事先选取 FP16 正确而 4-bit 错误的条件分母，不是总体准确率；部分修复还提高了平均 bit 数并调整放大系数。所测 2-bit 干预失败不能推成所有 2-bit 格式不可修复。发布时仍应把模型、量化法、校准集、条件样本与实际存储/执行预算一起记录；未在同预算、同 workload 上复验的补偿只是一条实验分支。<!-- source-family:SF-2026-ARXIV-2604-19884 -->

精度也可分配给同一 shared block 的不同 recurrent steps，而非只给不同层。若该运行区间的递推对扰动局部收缩，早期低精误差还会经历后续收缩，末端误差则直接保留；可在固定低/高精步数预算下先低精、再以高精完成 refinement。这个依据只是带收缩与统一误差上界的 bound 排序，不是所有 looped 模型的最优定律。[RAMP 的 Huginn/H100 对照](https://arxiv.org/html/2610.13041v1)只量首次 prefill 至 logits，短输入会更慢，也未计 tokenization、传输和后续 decode。双精度权重、转换与 kernel 调度有成本；收缩不成立、预算或质量回归时，原统一精度与逐层校准仍合理。<!-- source-family:SF-2026-ARXIV-2610-13041 -->

输出分布也可以反过来指导离线精度分配，而不只充当发布后的漂移诊断：在固定参考模型与校准输入上，逐次只量化一层，比较参考与候选的 softmax 分布，再按该扰动排序给敏感层更高位宽。原始 logit 的 SQNR 与概率分布距离不是同一对象；KL 的方向、参考分布及比较的 layer 配置必须冻结。交叉熵等于参考熵加正向 KL 的身份，只在采用同一个参考分布的期望下成立，不能直接把真实测试标签分布替换成 teacher 分布，也不能据此证明反向 KL 的经验排序必然最优。<!-- source-family:SF-2026-ARXIV-2604-13440 -->

逐层扰动扫描增加离线前向、输出统计和缓冲成本，却可能在混合架构中提供比统一位宽更细的质量预算。它仍只是 allocation proposal：校准集之外的逐例行为与实际 kernel 必须各自验收，Q/DQ 图也不证明设备执行了对应的原生低位宽指令。作者的混合 SSM/Transformer 与 Lunar Lake/OpenVINO 配置比较存在模型和执行配置差异，不能把其结果解释成纯位宽因果或普遍 Serving 收益；输入输出长度、并发和 SLO 未披露时不补造在线合同。扫描预算不足或排序不稳定时，统一精度、较粗敏感度分组及更高精度回退仍合理。

独立逐层敏感度还可能漏掉串联误差：降低一层精度会改变下一层量化器实际收到的分布。一个可检验的分支先固定高精度参考，分别测单层降位的 NLL 增量，再测相邻两层共同降位、减去两项单层增量，以剩余量提出交互成本。把这些有限测量冻结成 unary 与近邻 pairwise 表后，可在链式预算上用动态规划选位；精确求解的是这张代理表，不是直接求全模型真实 loss、HBM 或延迟的全局最优。

[受限混合精度对照](https://arxiv.org/html/2606.13054v1#S3.SS4)中，近邻交互比仅单层分数更有效，更高阶却显著增费并可反退；它没有证明实网所有远程耦合都能忽略。层位宽之和也只是该代理的平均预算，混合 A2/A4/A6/A8、张量 shape、scale、旋转与 kernel 支持仍须另计物理成本。全部校准前向、交互表、搜索和独立任务回归都付费；校准人口、代理误差或净质量费用失配时，保留统一高精度、独立敏感度与更保守的混合配置，不由 DP 的最优值批准任意三值模型无损或线上加速。
<!-- source-family:SF-2026-ARXIV-2606-13054 -->

位宽分配也可以同时读取表示代理与可执行成本，而不把layer bit之和或bMAC直接当能耗：用有限bit-entropy代理提出各precision档位，再由实际integer packing、reduction、port宽度和固定累加精度估算该档的映射，同时把仍以FP32执行的attention、激活及normalization纳入总分母。[受限分析分支](https://arxiv.org/html/2606.27884v1#S3)由此让‘可加速部分的预算’与‘含浮点余部的全模型费用’保持不同身份，conversion与共享activation精度单元也不能从接口中省掉。该硬件/存储模型不是实片能耗，entropy不是内在精度敏感度定理，选中若干架构点微调也不证明全局最优；BERT紧预算与ResNet仍有明显质量损失。Checkpoint/KD和逐档恢复、成本库/搜索、layout转换及独立质量和目标设备回归全部计费，改变RF/GB配置后不可沿旧分母拼EDP倍率。代理、算子覆盖或净质量费用不合时，保统一较高精度、已验逐层敏感度与真实profile，不由少bMAC批准整机省能、免费选择或服务加速。<!-- source-family:SF-2026-ARXIV-2606-27884 -->

若位宽与kernel布局已经固定，校准还可以只改变最后Transformer block的优化目标：前面blocks保留hidden-output重构，把最后block的参考与候选输出经过同一LM head，再用参考softmax对候选softmax的交叉熵优化量化参数。这改变的是校准的测量对象，不等于更新或量化head，也不由有限网格上的优化保证token、采样或完整轨迹等价。[LFQ的受限对照](https://arxiv.org/html/2605.29756v1#S3)支持这一分支，但部分模型/bit切片仍反退，更多末端blocks也不单调更好；PPL或理解任务可仍由另一补偿法领先。参考模型、校准人口、目标方向、可更新参数与bit/group布局须一起冻结，额外前向、反向与学习率搜索计入准备费用；格式未变不证明目标后端已经加速。校准或生成质量失配时，保留原重构目标、既有补偿或更高精度重新验收，不由平均分接近参考批准部署。<!-- source-family:SF-2026-ARXIV-2605-29756 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22237:start -->
加密推理又会改变验收目标：FHE-only runtime 只能高效执行加法与乘法，因而常在 activation interval 上局部拟合 ReLU；但当主要成本来自 polynomial depth、发布真正关心的是冻结 classifier 的最终 logit order 时，可以在声明的 calibration set 上直接拟合 decision inequalities。Calibration owner 版本化样本、margin 以及 exact、reduced-hull 或 soft regime，compiler/FHE runtime 拥有 coefficient quantization、CKKS precision 与 circuit cost，release owner 仍需检查 unseen slices 和 ground-truth quality。

只有 positive-margin regime 能对 calibration decisions 给出 exact certificate；reduced-hull 与 soft-margin 是近似替代，calibration agreement 也不是未见输入正确性或端到端 confidentiality。二次多项式可以减少 encrypted multiplication 与 modulus levels，却增加 calibration dependence、margin/outlier sensitivity、系数量化和 CKKS 数值状态。可行性、未见切片、量化或数值 Gate 失败时，应回退高阶近似、hybrid MPC/comparison、重训，或拒绝发布，不能把浅层 frozen head 的证明外推到任意深网。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22237:end -->

密文执行的顺序非线性深度，还可能与普通GPU的总工作量给出不同选择：先顺序计算一段prefix，再用有限轮并行block求值近似suffix的hidden trace，以identity Jacobian surrogate作加法修正，可以减少非线性依赖链，却重复计算多份layer状态。[受限layer-parallel分析](https://arxiv.org/html/2607.04819v1#S3.SS2)依赖相应训练和有限轮近似，轮数增加可能改善质量而使GPU更慢，不是原Transformer的普遍精确换序。现有证据只有浮点多项式模拟与symbolic CKKS成本：softmax的max比较/reciprocal费用未完整计入、RMSNorm用噪声近似、ReLU²仍exact，不据此给真实密文服务或精确bootstrap倍率保证。全部附加训练、多轮求值、packing/转换、密钥与数值质量回归均须结算；近似、后端或净费用未验时，保顺序高阶近似、hybrid comparison和成熟执行计划，不能让更短symbolic dependency chain替代实际加密实现与端到端测量。
<!-- source-family:SF-2026-ARXIV-2607-04819 -->

逐例交换还需要一个能解释风险变化、但不冒充正确性证明的局部量。量化前的 decision margin 在同一模型、同一位宽与同一 decision family 内，可用于估计扰动把原决定推过边界的概率；不同 family 还可能存在方向性偏移，因此 tool call、拒答与普通选择不能共享一个阈值。Margin 只是经本模型本配置校准的 risk sensor，不是跨模型 certificate；极低位宽下表示本身失真时应回退逐例回归和端到端 effect 测试。

<!-- source-family: arxiv:2608.06564v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: quantization-margin-as-calibrated-decision-risk -->

### 规则码流与自适应重建可以分离

非均匀量化不必要求物理码流也完全不规则。部署 artifact 可以保存规则 packed magnitude codes，再用少量 shape/scale metadata 将它们映射到单调、可自适应的重建 levels；这样在保留直接 kernel 消费能力的同时，适配权重分布。代价是重建参数、group size、activation path 与 kernel shape 一起进入版本身份，而且规则码并不自动保证 downstream quality。硬件缺少对应 kernel、shape crossover 不成立或质量回归失败时，uniform quantization 仍是更简单的分支。

<!-- source-family: arxiv:2608.06763v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: regular-packed-codes-adaptive-reconstruction -->

另一条容量优先分支允许量化索引再经变长熵编码，但符号起始bit依赖前面全部码长，不能把更少bits直接交给原定宽Tensor Core路径。一个[受限Rice-code实现](https://arxiv.org/html/2606.23406v1#S5.SS3)把符号分成substreams，另存起始offset与编码参数，分别解码后再恢复为MMA输入；更长substream降低metadata比例，却保留流内串行并减少并行threads。Weights可离线编码，KV则新增在线编码及每步历史解码，质量pseudoquant与真实压缩驻留/吞吐也要分验。H100对照取得容量节省却明显慢于BF16，局部fusion改善不等端到端获益；packing、offset、解码scratch、格式cast与所有重读都付费。解码或执行预算不合时，保留规则packed格式、独立解压或原BF16路径，不从晶格逼近或理论压缩率批准无损质量和serving加速。<!-- source-family:SF-2026-ARXIV-2606-23406 -->

#### 可逆权重压缩与低精度近似要分别验收

权重存储也可以在不改原 BF16 编码值的条件下压缩，而不先把值投影到低比特网格。常规熵编码加独立解压在可复用标准 dense kernel、容量优先时清楚可靠；若 Decode 被权重带宽限制，先在 global memory 完整展开再读入 GEMM，便可能付出额外中间读写。规则 tile/固定长度编码与 fused 解压可以将权重恢复到 Tensor Core registers 后立即消费，但这种融合不应覆盖所有阶段：大矩阵、compute-bound 的 Prefill 仍可先解压至 global memory 再执行高效 GEMM，低 token 数、memory-bound 的 Decode 才走 fused 路径。两路共用同一压缩格式，可以避免阶段转换时再改写 artifact。<!-- source-family:SF-2026-ARXIV-2603-17435 -->

这一分支用整数解码、layout、寄存器/片上缓冲及离线 packing 换取少读 weights；lossless 存储不等于所有 GEMM schedule 的逐 bit 输出等价，也不等于 Prefill 无解压峰值或运行零费用。[ZipServ exact-v1 §4.1/4.4/6–7](https://arxiv.org/html/2603.17435v1)公开了该阶段共存边界，早先 artifact 已有其编码与 fused kernel，本文不将这些重复称为首次贡献。作者小 shape 和高 HBM 带宽 GPU 的反退说明 ALU 与内存收益必须在实际 shape/hardware 上重测；固定 batch 的输出吞吐不授生产 TTFT/TPOT 或完整成本保证。解码不能隐藏、支持不足或阶段峰值不可行时，应保留独立解压、原 BF16 kernel 或经质量验收的量化路径；第54章继续结算 weights、临时缓冲与 KV 的共同容量，不由压缩比批准请求准入。<!-- source-family:SF-2026-ARXIV-2603-17435 -->

减少权重字节也可以不先改变数值网格：若原浮点指数在每个通道内高度集中，可保存完整符号与尾数，只对常见指数用较短的局部偏移编码，窗外值、零与非正规数另作精确escape，执行时在寄存器恢复原BF16值。[W12的受限实现](https://arxiv.org/html/2611.02501v1#S4.SS1)据此区分可逆存储压缩与有损量化；这不同于把已经量化的索引再熵编码，也不需要用任务分数接近替代逐权重解码核验。分布、窗口及escape metadata、tile布局和解码kernel共同决定真实字节与时延，异常值多或解码成为瓶颈时未必节省；不压缩的层和全部制备、packing、解码与回归仍须计费。权重逐bit恢复也不使重排GEMM、recurrent验证或完整生成逐bit相同，仍须按下文数值合同验收；嵌套低位视图若用作投机预检，提交权仍归完整target。原格式、数值资格或净收益不合时，保原BF16/成熟kernel或已验量化路径，不由更小存储批准任意采样无损、更多并发吞吐或生产SLO。
<!-- source-family:SF-2026-ARXIV-2611-02501 -->

### 容差、逐位确定性与依赖隔离是三份合同

平均质量通过之后，仍可能因 kernel 互换、batching 或跨 row 混合产生不同的执行行为。下面从单 kernel 容差逐层收紧到 engine 状态与 causal prefix；要求更强时通常要牺牲部分调优自由，不能反过来以可重复代替数值正确。

数值验收还要区分“允许的误差”与“能检测出的错误”。两个 kernel 即使各自可复现，也可能因 epilogue 的
scale 运算与舍入顺序产生不同输出；若合法差异与错误舍入都落在一个 BF16 相邻值间距内，容差检查会同时
放过二者。通过只说明已测输入上的差异受限，不证明 bitwise equality 或 kernel interchangeability。
因此应向 verifier 注入已知故障，分别记录适用条件、检测能力与未覆盖情形，而不只用正确实现测试它。

若业务确实要求逐位一致，可以收紧数值实现合同，而非把容差机械改为零。例如，在整数累加无溢出、进入
浮点时可精确表示、缩放不进入异常数值范围等前提下，power-of-two scales 可消除特定 epilogue 的运算自由。
但修改 scale 必须从原始权重重新量化，不能留下按旧 scale 编码的整数权重；除法 dtype、scale 生成规则和
kernel identity 也要共同冻结。该分支在受测 Qwen3 与 CUTLASS/Triton 配置中支持确定性，不保证其他实现或
所有输入；质量代价与吞吐仍须另测。[对应纠错研究](https://arxiv.org/html/2609.00363v1) 已撤回其前作
“容差检查决定可互换性”的强表述，不能继续把错误的 weight–scale 配对当作约束本身的质量成本。

要求逐位一致也不一定要锁死一份 tile。对能重建数据流的归约，先把输入元素的结合顺序、累加精度、乘加融合与舍入位置绑到已验参考；固定归约树的 lowering 可以更换线程和存储布局，而不必改动这棵树。再从编译产物提取保守签名，只实测能证明与参考同类的候选，而不是让速度决定两个独立可重放、却不一定位等的 kernel 能否互换。[受限的静态归约检查](https://arxiv.org/html/2609.11356v1#S6)对无法重建、含未支持循环或超出数值语义域的候选不认证等价；这可能错过实际可互换的快实现，还要计入编译、检查、布局转换和实测成本。证书不适用时保留已验固定路径；作者所测 kernel 配置上的字节对比不是全输入、跨架构或整引擎批不变的保证，也不能替参考实现证明数值正确。<!-- source-family:SF-2026-ARXIV-2609-11356 -->

有时也能让归约顺序继续变化，而先证明所有partial都精确落在同一数值格上。将量化后MXFP4乘积写成共同2幂单位乘整数，若指数guard与所有绝对乘积和的保守界落在FP32连续整数范围内，且精确可表示的乘积由native FP32从零累加、所有partial保持精确可表示且不经中间BF16舍入，则任意reduction树都可精确累加；[CertiSum的受限构造](https://arxiv.org/html/2611.21584v1#S3)先以row/block统计签发充分证书，失败项改走chunk、更宽或整数修复。失败不是实际错误证明，通过也只针对量化后操作数，不恢复未量化真值。跨分片仍要固定全tensor量化块坐标，使partial精确保持到最终merge；Attention归一、高精度余部及其他算子/随机/optimizer状态须另行绑定，不能只换GEMM就宣称整训练不变。作者有限200步的跨设备/拓扑hash一致不是长期time-to-quality证明，同格式非exact twin的额外开销和小TP慢于BF16也须保留。证书统计、repair、尺度与全路径验证均费；范围、格式或预算不合时，保固定顺序、较宽累加与原容差路径，不以可复现批准数值正确或免费跨硬件训练。<!-- source-family:SF-2026-ARXIV-2611-21584 -->

单个 kernel 的逐位一致仍不足以保证整个服务引擎不受调度影响。更强的执行合同是：固定权重、dtype、部署环境与每请求 sampler 初态，同一 prompt 在不同 batching、chunking 或 cache-hit 路径下，输出的每请求 logits/token trace 应前缀可比较；它不要求不同终止时刻完成同样多的工作。为此，kernel 特化与 tile 选择只依冻结环境，engine 同时维护等价于 cold-prefix 计算的 retained KV、逻辑位置到物理 slot 的映射以及共享 prefix 不可变、私有 suffix 写隔离。hash 只提出 cache 候选，真实 token、depth 与 parent lineage 还须验核；lookup 要在本轮新页发布之前，避免当前调度改变可见缓存集合。

只有 relational kernel 合同与 engine 状态归纳合同相接，才能把调度自由与数值自由分开。[Vosti 的有限验证](https://arxiv.org/html/2609.38981v1)依赖 translator、合同对应、编译/GPU 执行等可信边界，其 input-dependent finite 假设没有运行时检查；determinism 也不是完整数值正确性、liveness 或跨硬件、dtype、compiler 的通用保证。冻结特化、禁用未验证 autotune/fallback 可以限制优化空间，适合 Decode 的小 tile 还可能损失 Prefill 性能。若需新 dispatch，应先验证合同而不是从局部无 mismatch 推全输入保证；要求不成立时保留原实现及明确的容差/重复性验收，不把它们混称已认证的逐位确定引擎。<!-- source-family:SF-2026-ARXIV-2609-38981 -->

这里的“冻结”也可以只针对选择程序中来自 batch 的依赖，而不固定所有合法的 kernel 特化。先以可执行的选择程序表达 kernel 及参数选择，标出同批请求数、cache split 等可变输入，再在包含数据与控制依赖的图上寻找切断这些输入到选择结果的最小节点集合，把这些节点的值固定进部署 tuple；不经过这些路径的逐请求信息仍可参与选择。[受限 Detent 实现](https://arxiv.org/html/2611.10611v1#S5)由分析过的同一程序执行选择，避免分析与实际 dispatcher 各有一份规则。它仍以候选 kernel 已满足逐请求数值不变、请求在数学上互不依赖以及原有 cache/状态合同成立为前提，不从选择器的 cut 证明 kernel 本身正确。

切断依赖与配置合法性也是两份义务：大输入域上的取值检查可能只采样，运行时遇到新输入仍须检查声明的前提，失败就停止，不能偷偷换回未经承诺的快速 kernel。Tuple 绑定模型、engine build、设备与数值配置；重新调优应在不会混用新旧 tuple 的 batch 边界切换，跨 TP 或硬件逐位一致还需另有 kernel 合同。批级动态 FP8 scale 也不能仅靠固定选择器解决。图分析、profiling 与调优有成本，流量改变后旧 tuple 可能更慢；不要求严格逐位复现的负载仍可保留普通调度与显式容差验收，要求成立但优化收益不足时则保守使用已验证的固定执行路径，不以少量无 mismatch 签所有输入或生产 SLO。

<!-- source-family:SF-2026-ARXIV-2611-10611 -->

调度确定性还没有限定一个 output 允许依赖哪些输入。即使执行 plan、shape 与重复结果固定，较早位置仍不应因替换未来 text 或另一请求的 text 而改变；这是 causal prefix invariance，不只是相同输入的重复性。跨 token row 的 fast matrix multiplication 在实数算术中可以混合再消项，但中间低精度舍入可能留下其他 row 的残差，Attention 的 causal mask 无法约束此前 linear path。因此 accuracy 或 perplexity 恢复、固定输入逐位复现都不能认证这项隔离，也不能从某种受测 FP8 schedule 的反例推所有低精度 kernel 都失效。

可先定义 row-local 的量化 reference：每 row/column 的 scale group、code bounds、输出 rescale 与累加顺序都是 operator 身份。一个条件分支用 exact integer mix/cancel 保持该 reference，但 code/block sums、所有 partial sums 均须落在 accumulator 的精确范围，每次 call 不能跨不同 scale group，最终转换和顺序也不能改变。[受限有界整数证书](https://arxiv.org/html/2609.39816v1)支持的是同量化 operator 逐位相同，不是与原 BF16 模型等价；缩小 code range 可能损伤质量，扩范围的 overflow correction 又增计算。作者受测 H20 kernel 还比经典 int8 更慢，乘法数量减少不是墙钟收益；row/prefix 依赖、overflow 或 scale-group 条件不满足时，保留经典 row-local kernel 并独立验质量、隔离与运行成本。<!-- source-family:SF-2026-ARXIV-2609-39816 -->

### 近似容错不能替代精确重算

硬件故障与量化误差也不是同一种风险：前者还要声明故障位置、检测覆盖和恢复语义。以下分支可能选择旧 activation、置零或局部保护，它们只在声明的故障与质量预算内成立，不继承前面逐位确定性的结论。

数值误差可容忍的生成任务还产生另一种恢复分支，但不能与精确重算混为一谈。在假定 memory 读取无错误、计算 bit-flip 符合给定模型的 diffusion accelerator 中，可以保护敏感 timestep/layer，只在其余位置采用较激进的电压/频率；ABFT checksum 检测大误差后，用较早 timestep 的 activation 覆盖被标位置，而不是重算当前正确值。稀疏恢复再配合周期性 offload 与按 tile 连续 repack，减少 checkpoint 写入和零散读取。

这是一种依靠生成过程容错的近似恢复：checksum 可能漏掉相消错误，旧 activation 不是当前真值，较大检测阈值和较长保存间隔可能损害质量。其 [DRIFT 证据](https://arxiv.org/html/2604.09073v1)来自 error injection、14nm 综合与 cycle simulation，不是生产 GPU 上已验证的 DVFS 收益；存储故障、严格数值正确或容错模型不满足时，名义运行点与精确重算仍更可靠。只有把保护区、错误模型、恢复语义、质量与真实端到端成本共同验收，执行计划才可选择这一近似分支。<!-- source-family:SF-2026-ARXIV-2604-09073 -->

检测冗余也可占用原数值word的一位，而不另存完整副本：修改FP32参数的LSB，使整word满足偶校验；读取检查发现奇数bit翻转后将该参数置零，而非恢复原值。[受限ViT故障注入分支](https://arxiv.org/pdf/2507.03816v1)以少一位原始表示精度换校验载荷，偶数翻转仍可漏，近零权重直觉也不保证任意置零无损。编码、扫描频率、bit/site和恢复语义须绑定实际产物，不能把不扩word叫无开销或ECC等价。其随机注入主动排除了exponent bit30以避NaN/Inf，因此不覆盖全32bit、真实硬件故障或适应性对手；有限分类曲线和假定XOR成本不授端到端倍率。重编码、检查/置零与独立无故障/故障下质量都付费；故障域、表示损失或扫描预算不合时，保原精度、成熟ECC/独立冗余与精确重算，不由低memory开销批准无错推理。
<!-- source-family:SF-2025-ARXIV-2507-03816 -->

自回归执行的保护预算还可按阶段和算子分配，而不把所有张量同等冗余：[受限的LLM故障注入](https://arxiv.org/html/2606.02430v1#S5)在固定故障模型下看到首token、部分后层与投影更敏感，据此选择精度转换、局部checksum或重复首token。它支持先profile再选择保护位置，不证明扩维必然自纠、某dtype普遍可靠或重复一致即正确；共享KV已损坏时，两次首token仍可一致。更稳的故障下分数也可能牺牲无故障质量，保护GEMM的FLOPs比例不等实际延迟。阶段定义、fault人口、dtype/site、prefix/KV身份与真实质量必须共同验收，并计转换、校验、重算和重试费用；故障域、质量或检测资格不合时，保名义精度、完整ECC/独立冗余与精确重算，不由局部coverage批准全服务无错。<!-- source-family:SF-2026-ARXIV-2606-02430 -->

故障代价也可进入算子到device的映射选择，而不只在既定映射内加冗余：离线为每个候选分区同时估latency、energy与指定注入模型下的任务accuracy，再保留多目标Pareto选择。[AFarePart的有限分支](https://arxiv.org/html/2512.07449v1#S5)让哪些层暴露于哪个故障域成为plan身份；它没有证明某次物理故障可在线观测，更不能直接把仿真器已知标签的accuracydrop当部署sensor。原实验仅覆盖所设早期conv、定点低位随机翻转与有限CNN，真实永久缺陷、MSB、存储和适应性攻击须另验；部分映射以更大latency/energy换accuracy。Profile/模型、注入单位/概率、真实label人口、layer映射与通信假设应共同冻结，未计link费用不补成完整端到端。全部候选评估、随机注入与搜索、权重/状态迁移及独立新故障/原能力回归都付费，成熟NSGAII本身不认证可靠性。故障域、质量sensor或总费未核时，保离线固定映射、名义执行与成熟冗余/重算，不由有限accuracy改善批准在线自愈、不中断SLO和物理安全。
<!-- source-family:SF-2025-ARXIV-2512-07449 -->

保护位置还可细到同一数值流水中的寄存器，而不是只按一层或一种 dtype 分配冗余：较宽 partial sum 或长时间驻留的 accumulator，可能让一次 bit-flip 既具有较高位权，又有更多被后续消费的机会；后面的移位、饱和、非线性或 pooling 则可能遮掉部分数值差。应先固定寄存器、位/cycle 与无故障 reference，再分别统计输出数值改变和分类改变，不能把前者全部叫任务失败，也不能把未翻转分类叫原观测或概率完全正确。<!-- source-family:SF-2025-ARXIV-2512-00028 -->

[有限 INT8/INT32 systolic-pipeline 注入](https://arxiv.org/html/2512.00028v1#S3)支持这种位置与分母分责，不把同图的无故障分类自动当真实标签，也不将随机 cycle/FF 的命中率当物理故障率。不同模型、数据和准确率同时变化，不能唯一归因训练质量或冗余，更不证明扩大阵列必然安全。全部注入/golden、保护与重算、数值/任务回归都计费；尚未匹配的真实加固面积功率不由局部曲线补造。故障模型、算术顺序或任务支持不足时，保名义运行、成熟错误检测与精确重算，不用分类保持或较低注入错率签发无错推理和服务 SLO。

### Attention 的缩放须与归一状态共同编排

回到无故障的数值计划，真正关键的不是张量上写了什么 dtype，而是每个 partial result 用什么单位进入下一次归约。下面沿 score、softmax 状态、KV 重构与输出检查 scale 的应用位置。

数值计划还可能改变 Attention 内部的瓶颈分工。tile matmul 已高效时，每块重复 rowmax 与 rescale 会形成 vector 工作；一个分支先预计算 key-block 的 signed-absmax 摘要，为各 query row 初始化 shift，再优先处理 sink/local 块更新真实最大值，其余块冻结 shift，仍累计所有块的 softmax 分母与 PV。它减少的是统计重算，不是删除 Attention 证据；若另加 block skipping，就必须作为另一份有损合同验收。

实数算术中共同 shift 可以抵消，不意味着有限精度下指数范围和累加误差安全：signed 摘要并非 score 最大值的保证上界，预计算、重排及摘要维护也有成本。作者受限模型任务存在 HumanEval 退步，未披露设备型号与生产 SLO，不能由算子吞吐推普遍等质量或端到端收益。数值范围或任务回归不通过时，逐块更新 rowmax 的原 online softmax 仍是可靠基线；只有把 dtype、输入范围、输出质量和真实运行成本共同冻结，才允许选择这种 vector-statistics 分支。<!-- source-family:SF-2026-ARXIV-2604-12798 -->

共享 latent 同时用于 K 与 V 时，scale 的归约位置还会改变数值计划。MLA 可让 content latent 采用 per-token FP8，而 RoPE 分量保留 BF16；QK 路径先把两个分量放入同一 score 单位，再反量化后进入 softmax。但 V 的 per-token scale 位于 PV 的 sequence reduction 轴上，不能在 GEMM 后用一个公共 scale 还原。一个分支把该 scale 乘入对应 probability，再重新量化供 PV 消费，同时保留真实 softmax 分母；scaled probability 不是新的归一概率分布。

跨 tile 的 online maximum、分母和输出 accumulator 因而必须各自维持一致单位，rescale 也要覆盖新引入的量化因子；双 buffer 可以隐藏转换，却须保证下一块 probability、scale 与 PV 消费的 readiness 对齐。更多转换和状态增加 rounding、同步与实现成本。受限 [SnapMLA exact-v1 §3–4/Appendix C](https://arxiv.org/html/2602.10718v1) 仍有任务质量退步，BF16 RoPE 不意味着整个 MLA 无损，较大允许 batch 的吞吐也不是同 concurrency/SLO 提升。质量、单位一致性或转换净收益不通过时，保留原 BF16/mixed MLA；粒度、scale 轴、softmax 状态与 buffer 调度应共同进入 artifact，而不能只更换 KV dtype。<!-- source-family:SF-2026-ARXIV-2602-10718 -->

共享latent也可为两个归约方向共同安排scale，而不每次把token尺度折进probability再量化。QK沿channel归约，PV沿token归约；[NVFP4-MLA的受限分支](https://arxiv.org/html/2611.18972v1#S3)让NoPE latent的16×16块共享scale，使两个BMM消费同一缓存布局，RoPE仅用于QK则可另用1×16粒度与残差表示。Q/P仍在线量化、累加与softmax归一仍保高精度，不是整个Attention都变FP4。未满块tail用BF16 ring，推测写入前保snapshot、拒绝后restore，完成页才immutable；较少bit不自动保证拒绝token不污染后续状态。有限模型有逐任务反退，kernel峰值与prefix容量临界点的TTFT改善不能合成固定负载E2E倍率；混合模型中未量化recurrent state更不能计入同一cache压缩率。布局、scale、在线量化、tail/回滚及独立质量与完整服务回归均计费；格式、状态或净预算不合时，保原FP8/BF16 MLA与已验cache，不由平均分接近或单核加速批准无损与通用SLO。<!-- source-family:SF-2026-ARXIV-2611-18972 -->

#### 概率与 KV 低比特消费必须保持同一套单位

前面的 per-token scale 已说明：缩放位于归约轴内还是轴外，会改变合法的应用时机。继续降低精度时，同样要沿 QK、softmax 分子/分母与 PV 追踪数值，不能仅检查 packed KV 能否被读出。

原生 FP4 Attention 还要求把误差放回整个 `QK → softmax → PV` 链，而不只验证缓存里的 K/V。为了使用硬件的 block scale，Key 可能必须按每个 token 的 channel 分组，原来跨 token 隔离异常 channel 的量化布局便不能直接照搬。一条受限 Decode 分支把 Query 写成各带 scale 的两份 FP4：先量化原值，再量化剩余残差；将它们填进同一窄 MMA 的有效行与原空行，所得两项在 FP32 logits 中相加，之后才执行 mask、行最大值和 softmax。不能对两项分别归一化再相加，否则已换了 Attention 算子。Key 的静态平滑、旋转和 scale 搜索另行控制误差，双 Query 本身不替它们保证质量。<!-- source-family:SF-2026-ARXIV-2611-09825 -->

概率的低比特表示又有格式特有的失败：NVFP4 的 E4M3 block scale 在长 Context 的微小概率上可能下溢，把整块贡献归零；[该分支的必要方法与消融](https://arxiv.org/html/2611.09825v1#S3)把公共倍数折进指数，并为小概率块选择可表示的 scale，再由最终归一化抵消公共倍数。MXFP4 的 E8M0 scale 不继承同一失败解释。转置 softmax 与融合概率量化用于支付这些修正的执行费用，而非由“4-bit”自动取得收益；首步校准、额外 Query/scale 状态、混合精度与完整质量回归仍计费。有限模型的平均分接近 BF16 不等每任务无损，容量允许更多并发的峰值吞吐也不等固定负载的 kernel 倍率；格式、校准或总费用不合时，保留 FP8/BF16 与原 Attention 路径。

概率量化还有一个不依赖特定scale格式的状态一致性问题：若PV累加使用量化后的未归一指数`ê=Q(exp(score−m))`，而softmax分母仍累加量化前的指数，最后除法便以两套不同权重结算。一条修复路径是让同一个量化指数tile同时更新行和`ell`与加权输出`O`；online softmax的running max变化时，两份旧状态也必须乘同一重标因子。这样在有效key集合非空、分母为正的精确算术下，得到的是归一化的**量化权重**，不是恢复原FP16 Attention；普通浮点舍入、mask、scale溢出及质量变化仍须独立验收。[MXAttention的受限分析](https://arxiv.org/html/2607.24377v1#S4.SS2)把这项分子/分母交接与scale选择分开，不能由某个surrogate最优边界推所有tensor经验MSE最优，也不能把不增加一次遍历当作真实端到端加速。格式或normalizer资格不合时，保更高精度softmax/PV或原已验Attention路径。<!-- source-family:SF-2026-ARXIV-2607-24377 -->

低bit KV的另一瓶颈是逐值反量化占用的issue slots，而不只剩余HBM字节。若一组值共享仿射重构`x=sq+z`，可让Tensor Core先消费从packed code直接构造的operand，再把共享scale移到另一输入或组内partial result，把offset作为额外输出校正。选择哪一种由共享轴和reduction轴共同决定：QK沿channel归约，token-wise K的scale作用在partial logits，channel-wise K则可缩放Q；PV沿历史位置归约，两种模式正好交换。不能因为K/V存储shape相同，就复用同一校正次序。<!-- source-family:SF-2026-ARXIV-2611-09722 -->

即使硬件没有原生 FP4，也可以改变谁来支付解包费用。[Hopper 的受限 4-bit KV 实现](https://arxiv.org/html/2611.30027v1#S4)在写入时把码和 scale 排成读端布局。读端的搬运 warp 将下一块码和 scale 放进共享内存，计算 warpgroup 在寄存器解码当前块数据，解包所得 K/V 直接进入乘法而不回写共享内存；转置乘法的操作数还可减少小 query group 的填充。它用写端布局和更复杂的 kernel 换去部分读端停顿，并没有消除解包指令。

判断这是否值得，参照必须用足该硬件的原生低精度路径，也要区分算子、短时突发和稳态容量。较强 FP8 参照下，软件解包仍可在部分大批 Decode 算子上有收益；批一不能据此承诺收益，Prefill 差额也不能仅归因于位宽。[v2 稳态对照](https://arxiv.org/html/2611.30027v2#S8)指出，旧版把空缓存起步、队列和驻留量仍在增长的十分钟压测误当成持续容量；按预先指定到达率预热并同时检查首字与逐 token 延迟后，三个初测配置均未证实持续收益。

[v3 §7 和表 8 的后续对照](https://arxiv.org/html/2611.30027v3#S7)提供了一个正例：从初测事后选中 Qwen3-32B，再用独立种子与预先声明的规则，在单张 H200 SXM 的较长输出配置下验证了持续达标收益。这不改变其他两个配置的证据，也不让更高到达档自动成立。v3 同时更正早期外部 BitDecoding 实现只处理部分 K 维度的问题，故不能拿那次计数当正确基线实测。真实长历史里，强 sink 旁的小概率在随机输入中不易复现，长输入质量也有退步切片；应一起验收相同 workload 的稳态排队、量化保护与各长度的质量。软件解码未胜原生低精度路径时保留 FP8/BF16，不从位宽、算子带宽或短时突发签发服务 SLO。<!-- source-family:SF-2026-ARXIV-2611-30027 -->

对partial result缩放时，未校正的累加不能跨量化组；每组先应用自己的scale/offset，再进入共同accumulator。K校正必须在softmax之前，V校正必须在最终softmax分母归一之前。[受限affine-folding实现](https://arxiv.org/html/2611.09722v1#S4)还把整数bit pattern构造成`αq+β`，预先用`s/α`与`z−βs/α`补偿，避免每值做完整变换；这是实数下对已量化值的恒等式，不恢复原KV，也不保证浮点重排逐bit相同。Packing、scale/offset、group边界与kernel绑定，额外归约和低精度Q/P仍有费用与误差；Hopper同内核的纯fold增量远小于跨baseline总体倍率，短prompt质量与高prefix-hit吞吐也不签任意长请求无损。组、数值或净费用失配时，保留逐值重构、更高精度与原Attention路径。

MLA压缩还应从实际缓存对象而非标准per-head K/V出发：共享content latent同时参与key与value，位置key又走独立score路径。可以分别以attention曝光加权的value误差与query方向加权的logit扰动来拟合量化basis，而不让两份张量共用逐元素重构目标。前者固定原attention并舍弃跨token误差项，后者只约束softmax之前的score；这些都是校准人口下的局部代理，不能把“latent主要供value、位置key主要供score”升级为任意MLA的精确分工或任务质量保证。

[受限role-aware量化分支](https://arxiv.org/html/2610.33625v1#S4)在latent的RMSNorm后、positional key的RoPE后改变写入坐标，再把inverse配到latent的两个up-projection和RoPE后的query；不量化时的代数恒等，不意味着低bit仍无损，也不允许把变换任意穿过非线性。当前token的在线matrixproducts、scale/metadata与高精度尾部仍付费，理论cache容量不是总HBM或同SLO吞吐；原件的长context检索仍明显低于BF16，不能由平均推理分数接近批准无损。应绑定模型/校准人口、basis/quantizer、读写位置与真实kernel，分别验原质量、长context和完整时延；校准、basis拟合与全部变换/量化消费都计费，代理、细节或净成本失配时保更高bit/原MLA与较简单量化，不由无模型梯度或较少cache bytes签发near-lossless与生产加速。<!-- source-family:SF-2026-ARXIV-2610-33625 -->

### 量化前先诊断分布：保持代数等价不等于保持量化结果

对已经校准为近固定bias的sink，去掉spike还必须恢复其读取功能，而不是把大值一律当噪声：收集各层sink的K/V模板，在spike出现处clamp，再于attention读取前插回模板，末端还要恢复被破坏的residual消除路径。[受限clamp-and-insert对照](https://arxiv.org/html/2606.02288v1#S4)支持把动态范围与结构功能分开，却不证明所有sink无语义、模板跨域恒定或低比特无损；部分模型在原精度和量化后都退步，K对RoPE的稳定也只是近似。检测位置、prototype、K/V/末端模板与checkpoint须共同保存，校准、匹配、插入和真实kernel费用均计入；功能或质量失配时，保原sink、较保守clipping/旋转与较高精度，不以消除峰值批准能力保持。<!-- source-family:SF-2026-ARXIV-2606-02288 -->

视觉encoder还可在量化敏感层才引入跨输入的中间prefix，而不从输入端照搬固定BOS：先按参考任务定位敏感层，从参考图像筛选中间token，在未量化encoder预制各层K/V，再为量化路径搜索候选与重复数；随后才对当前图像在指定block入口删除少量高范数patch。[这一受限分支](https://arxiv.org/html/2510.04547v1#S4)改变的是视觉token消费，不是AR历史cache，也不是前段的clamp/末端恢复等价式。候选相似度高不证明所有输入通用，patch范数也不授语义无用；删除单用会严重反退，prefix与删除数须联合校准，并分别验全局分类、检索及实际dense消费者。免梯度训练仍消费参考标签、层扫描/候选搜索与PTQ预算，模型/层位、缓存dtype和位置/patch接口必须共同保存；部分量化组合与检索指标仍退步。额外K/V、拼接/排序删除、校准和完整任务回归都付费，伪量化GFLOPs不认证INT kernel或端到端净速；输入域、数值/质量或总费不合时，保原patch路径、较保守量化或高精度，不由峰值下降批准无损感知。<!-- source-family:SF-2025-ARXIV-2510-04547 -->

诊断首先应分开绝对动态范围与相对稀疏性：在冻结文本人口、tokenizer 和 hook 位置下，连续记录 max-absolute activation，再另计同 token 中少数坐标相对其余坐标的 ratio；二元“massive”标记不能替整张量的实际 range。[跨 family/stage 的受限审计](https://arxiv.org/html/2605.15572v1)中，代表层 Top-1 与所有 hooks 的 global maximum 不同，参数更多或 base→instruct 也不总使峰值按同一方向变化；只测文本的视觉语言模型不认证图像负载。有限重采样稳定不等全输入上界，更不识别训练或 MoE 路由的因果。低 peak 仍可有低 INT8 SQNR，clipping 也会变差，因此量化资格须共同验分布、粒度、重构与实际任务，而非按峰值给 mitigation 或质量排序。权重加载、hooks、tokenizer、抽样、分位统计、校准与任务回归都计费；换 checkpoint/输入域后重新量测，稀有尾部或任务不合格时保留更高精度、代表性校准与原路径，不从一个 flag 签发通用低比特能力或服务加速。<!-- source-family:SF-2026-ARXIV-2605-15572 -->

变换的资格还须从一个矩阵乘法扩大到实际 data flow：同一 activation 若被多个 projection 消费，改变它的坐标就要为每个消费者配上相容的逆变换，不能只修其中一层权重。正交 Walsh–Hadamard 旋转与列尺度可以在量化前重参数化线性运算，但 q/k normalization、RoPE 和 gated branch 的非线性未必与它交换，须逐结构核对吸收位置；不能由局部恒等式批准整网等价。[受限WHT量化研究的§2、§3.4–3.5](https://arxiv.org/html/2605.25203v1)同时保留这种正确性边界与低比特质量验收：合成结构测试不认证完整大模型量化质量，W2的收益也不移给W4，spectral energy更不自动继承Boolean influence理论。离线尺度/旋转、校准、padding、在线activation变换与回归均计费，forward hook不增加显式图节点不等于没有运算；consumer未闭合、目标位宽反退或实际成本不合时，保原坐标/较简单量化与更高精度，再验完整模型，不从单层重参数化签发Serving加速。<!-- source-family:SF-2026-ARXIV-2605-25203 -->

离群通道的分布可能偏向一侧；缩放能改变宽度，却不单独校正中心。对列向量先做通道平移 `x'=x-δ`，后继仿射投影改用偏置 `b+Wδ`，才有 `Wx+b = Wx'+(b+Wδ)`。平移不缩短单个通道自身的区间，但让共用量化网格的通道少为不同中心占用刻度；这不是只改整数 zero-point，也不同于后续缩放。[Outlier Suppression+ v1 的消融](https://arxiv.org/html/2304.09145v1#S4.T4)中，BERT INT4 的 MNLI 从仅缩放的 77.7 到平移加缩放的 80.2；OPT-66B INT6 的 PIQA 从只缩放的 76.5 到加平移的 77.5，两组不能混作同精度代价。共享激活的每个仿射消费者都要补偿；含残差直连、非线性或后端不支持偏置时，先核实际可吸收点和额外成本，否则保原坐标、仅缩放或更高精度。浮点代数等价不保证舍入后质量或实际加速；校准、偏置处理、分组与真实 kernel 都须独立验收。<!-- source-family:SF-2023-ARXIV-2304-09145 -->

浮点计算中代数等价的旋转，到了低位路径仍要按实际量化器选择。[SpinQuant](https://arxiv.org/html/2405.16406v1#S3.SS2) 固定模型参数，在校准集上用量化后的任务损失学习两组正交旋转，分别作用于残差通道和每头的 Value 到输出投影之间，再折入相邻权重。RoPE 后的 Q/K 和 FFN 下投影前仍有固定的在线 Hadamard 变换。LLaMA 的有限对照中，若权重随后由 GPTQ 量化，学习旋转时只开启激活和所选 KV 的量化，比同时开启简单权重量化得到更好的困惑度和任务读数。旋转要同校准人口、权重量化步骤、在线布置和内核一起验收。目标域或执行成本不满足时，保留已经验证的固定旋转或高精度路径。<!-- source-family:SF-2024-ARXIV-2405-16406 -->

低比特后端若只支持 per-tensor scale，还可以不旋转整组坐标，而把少数大幅 activation 通道拆为多个受限幅值的加数，再沿 GEMM 的收缩维复制配对权重：`x_j · w_j = Σ_i (x_{j,i} · w_j)`。等价只在这些项确实重构原 activation 且尚未量化时成立。[FlattenQuant 的受限对照](https://arxiv.org/html/2402.17985v1#S4)用校准峰值决定扩展通道，再比较不同层选择下的 W4A4 和 W8A8；扩展收缩维会抬高权重驻留及乘加量，校准外峰值、packing、在线拆分、padding 与真实 kernel 都要结算。论文的局部实验不代表推理服务普遍更快；若展开过多，或小 batch 仍由带宽主导，保留未扩展通道、较保守定标或混合精度，并重新验全路径。<!-- source-family:SF-2024-ARXIV-2402-17985 -->

若后端不能接受收缩维展开，可以保留拆出的离群项，再合并另一对通道，把 GEMM 恢复到原宽。[QLLM 的通道重组](https://arxiv.org/html/2310.08041v1#S4)对两个激活值取平均、对应权重行求和；原输出减去合并后的输出为 `(x_i - x_j)(w_i - w_j) / 2`。这项偏差在量化前就可能存在：恢复宽度，不等于恢复原函数。LLaMA-1-13B 的 W4A4 固定拆分比例对照中，合并的困惑度高于仅拆、低于拆后剪枝；换位宽不保证仍得益。先测未量化的合并偏差，再按目标位宽验任务质量和实际内核，计入校准及不能折叠进前级的在线转换。论文的 8 位计时不能证明 W4A4 吞吐；质量或净成本不合格时，保留已验的仅拆路径、较保守定标或更高精度。<!-- source-family:SF-2023-ARXIV-2310-08041 -->

代数上能旋转，也不表示旋转后每个通道一样适合低位定标。若两个零均值通道完全相关、方差都为 1，两维 Hadamard 把它们变成归一化的和与差，方差反而变成 2 和 0。对行向量表示的 activation，旋转矩阵 `H` 将协方差 `Σ` 改为 `HᵀΣH`；通道相关项会改变输出方差。可以先用校准协方差的特征向量将其对角化，再用归一化 Hadamard 以相同平方权重混合这些方向。这样等化的是该校准分布的通道方差，不保证最大值、低位误差或域外样本也等化。

[MambaQuant 的受限对照](https://arxiv.org/html/2501.13484v1#S4)还指出，SSM 的 gate、投影和并行 scan 的中间激活需要分别测分布：只在接口处看输入和输出，可能漏掉 scan 内放大的异常值。核验时要把通道变换、哪些因子可被相邻算子吸收以及实际量化点一起检查，并结算校准、在线旋转和低位 kernel 的费用。作者的视觉和语言对照并非每个精度档都优于简单旋转，不能外推到其他 SSM 或在线服务；校准漂移或收益抵不过开销时，保留简单量化，或让敏感路径保持较高精度。
<!-- source-family:SF-2025-ARXIV-2501-13484 -->

不希望旋转后的weight扩大outlier时，还可只把activation先作Hadamard变换、量化再逆变换，最后与另行量化的原weight计算，而不把HᵀW直接作为量化对象。[HQ-DM的受限扩散分支](https://arxiv.org/html/2512.05746v1#S4)把两端误差来源分开，并以同noisy input的teacher蒸馏LoRA/step scales；正交只使未量化变换可逆，中间量化误差不会被逆变换消除。卷积沿width轴的shape/stride支持、阶数整除及实际scale/kernel须另闭，Hadamard通常dense带符号，不能由印刷整数算式授真实硬件加速。LDM4/8的256²/DDIM局部质量仍有W8A4、sFID或recall反退，k5亦非全metric最佳，未测完整墙钟不签净速。Teacher/适配、双变换、quant/dequant与完整denoise回归均费；数值接口、质量或净预算失配时保原坐标、更高局部精度或较简单PTQ，不由低bit和正交名称批准精确恢复与生产SLO。
<!-- source-family:SF-2025-ARXIV-2512-05746 -->

扩散量化的蒸馏状态还可按去噪时步保存，而不只对当前同noisy input逐点拟合：以n−1bit base加binary residual表示权重，在组内选择模式；各时步保FP参考队列，用样本间relation-KL监督量化特征，再以残差SVD初始化QA-LoRA。[MPQ-DMv2的受限分支](https://arxiv.org/html/2507.04290v1)把编码、参考人口与低秩补偿分责，队列身份/更新/驻留和教师生成都属于训练状态，不因最终模型较小而免费。固定残差的低rank最优不推出两个可训因子联合凸：标量目标(1−xy)²在(1,1)、(−1,−1)为零而中点为一；硬量化的identity导数及一般线性收敛不由此成立。采用仅限局部构造及质量取舍，保每时步参考与实际量化/scale/kernel版本；2bit质量仍大幅落后FP，某项FID更优不抵其他IS/precision反退。所有FP队列、relation计算、模式搜索与QAT/LoRA、真实低bit执行和完整denoise回归均费；支持或净收益失配时，保更高局部精度、简单PTQ或原FP，不由binary权重授多bitactivation的XNOR净速。

<!-- source-family:SF-2025-ARXIV-2507-04290 -->

权重还可以先分成 Haar 低/高频系数，再按频带和行或列分组，以中心化符号、共享均值及显著部分残差组成低比特产物。[受限频带量化分支](https://arxiv.org/html/2512.00862v1#S3)改变了存储与解码接口，不使变换后的符号误差自动消失；正反变换的归一、均值恢复、列 mask、填充值与残差须共同定义，不能只交付一份 sign tensor 就称完整模型已可执行。<!-- source-family:SF-2025-ARXIV-2512-00862 -->

有效 weight bits 不等包含 embedding/head、scale/mean、索引/packing、KV 和 workspace 的总驻留；原 row 分支有比另一低比特方法更大内存的点，较省的 column 分支又损质量。层 GEMV 测量加估算也不代完整 decoder，原文明确缺少完整支持该反量化的推理框架。校准/Hessian、分组排序、全部量化与填充、metadata/逆变换、真实 kernel 和任务/墙钟回归都计费；数值接口、质量或净收益不合时，保较高精度、较简单已验量化与原 backend，不由更多候选编码或接近一比特批准无损和生产加速。

若相关性主要存在于相邻位置，量化前还可沿序列轴而非feature轴改变坐标：先对activation左乘正交变换，把能量集中到少量变换row，给这些row较高bit，其余较低bit；线性投影后立即逆变换并恢复正确bias。这里高精度row是序列basis系数，不是获得更大事实权的原始token，weights也没有因左变换自动旋转。各consumer、序列分组/长度、归一化与padding、bit群及scale必须共同绑定；它不能穿过任意Norm、gate或Attention，也不能靠可逆性消除中间量化误差。

[STaMP的受限对照](https://arxiv.org/html/2510.26771v1#S3)支持序列相关性与混精度共同设计，不授全部理论印式、最优bit分配或因果解码资格。正交范数界只约束局部重构，KLT能量/预算公式的原记号冲突不作为执行配方；局部PPL或生成指标改善仍有反退。整段混合后量化再还原，可让早row误差依赖未来位置，后续causal mask不能替prefix-invariance核验；非因果视觉块的证据不能直接移给在线单token或任意chunk。全部变换/逆变换、布局/padding、混bit分群、scale/packing/GEMM及独立质量/依赖测试均计费，单denoisingstep变换overhead不代完整净速。相关性、因果支持或净费用不合时，保原row-local量化、feature变换与敏感部分高精度，不由少数高位row或较低PPL批准无损与生产加速。<!-- source-family:SF-2025-ARXIV-2510-26771 -->

对 Attention 的 Q、K 使用同一套对称量化路径，前提是二者的 channel distribution 与 outlier structure 足够
接近。这个基线实现简单，在 outlier 不稳定、calibration 样本不足或目标硬件没有专用低精度路径时仍然合理。
约束变化发生在某些 QK-RMSNorm 模型中：K 出现跨 head 较稳定的 channel outliers，而 Q 没有同样结构。
此时直接降低 QK 精度，会让少数 K channels 主导 scale，同时压缩大量正常值的有效分辨率。

更稳妥的演进顺序是先诊断，再决定是否进入专用路径：

```text
calibrate Q/K channel statistics
→ gate on the observed asymmetric K-outlier regime
→ apply a diagonal transform to Q and the inverse transform to K after RoPE
→ preserve the unquantized QK score algebraically
→ quantize Q/K with the target low-precision path
→ make softmax numerator and denominator consume the same quantized P
→ fuse normalization into the PV path where the backend supports it
```

若对同一 channel 使用 `Q' = QD`、`K' = KD^-1`，则未量化时 `Q'K'^T = QK^T`。这个恒等式只说明
paired transform 不改变原始 score，**不说明量化后的 Q、K 或最终 attention output 与高精度完全相同**。
同理，让 softmax numerator 与 denominator 复用同一 quantized probability tensor，可以消除一种 coherent
radial error，却不能证明 Q/K/V 的剩余误差彼此独立或对模型质量无害。

这条分支新增 calibration dataset、gate threshold、paired-transform revision、P data-flow semantics 和 backend
fusion 作为 artifact identity；条件不成立时必须回退到普通量化或更高精度。现有公开案例只覆盖五个模型，
目标为 Ascend HIF4，尚无公开 on-hardware kernel timing、实现 artifact、batch/concurrency 或生产 SLO，因此
应保持 `Experimental`：它提供的是“分布诊断 → 代数等价变换 → 校准门控 → 量化数据流一致性”的长期机制，
不是已经证实的通用 serving 加速结论。

分布诊断还有另一条轴：**channel 统计与 sequence tile 的误差敏感性不是同一件事**。在所测 causal attention 中，近对角 tile 可以保留较高精度的 QK，远处 tile 采用更低精度，V 仍保留高精度；但距离只是一种局部敏感性代理，不能保证远距离检索不受损。量化、双格式 packing、scale 转换和 attention kernel 需要联合安排，否则为了省下 QK 计算而增加的预处理会吃掉收益；继续使用 online softmax 也不使量化后的结果精确等价。<!-- source-family:SF-2026-ARXIV-2604-03950 -->

因此 Numeric Plan 要分别声明位置分区、精度和转换成本，并以长距检索等敏感 slice 验收，而不只看平均分。作者 B200/Triton、两款 Llama 和 2.5K～30K LongBench 输入中的部分检索任务明显退步；这些 kernel 与质量结果没有建立生产 batch、concurrency 或 SLO 保证。位置代理不适用、转换未融合或关键质量受损时，同精度 attention 仍是更稳健的分支。

整数attention的执行计划不能只把QK与PV换成低精度dtype：跨tile的row maximum必须处于可比较单位，指数近似、累加器范围和scale释放/重标定也要共同定义。否则每个局部tile看似合理，online softmax的全局归一却可能使用不一致的数值状态；scale生成、转换和查表成本必须进入kernel预算。

更少位数以校准和近似误差换吞吐，整数指数或累加不能借实数monoid得到无误差保证。受限QFlash只验证单设备视觉attention若干shape，其余层仍是浮点，质量存在退步，不能外推LLM服务SLO或把对整数基线的倍率当对FlashAttention的倍率。数值检查、目标任务质量或转换成本不合适时，保留FP16/mixed attention。 [原文必要机制与限制](https://arxiv.org/html/2604.25306v1)。
<!-- source-family:SF-2026-ARXIV-2604-25306 -->

旋转前还要检查逐 token 的均值方向：DiT 的 adaLN 条件化可让这个随输入变化的分量无法静态折入 bias，Hadamard 的行和结构又可能把它集中到少数坐标，使均值继续主导量化 range。一条 calibration-free 替代分支先在原 channel 上去均值，只旋转/量化 residual，再以原未量化权重得到的 `W1` 和 compute precision 补回 `mean(x)·W1`；精确的是线性均值分量的代数分解，不是量化后整层无误差。[CentriQ 的必要对照](https://arxiv.org/html/2610.06260v1#S4)还显示，仅 centering 不救 W4A2，percentile clipping 与均值分离共同影响结果；2-bit 只是模拟量化，不能继承 W4A4 实际 kernel 的时间。Mean/scale、rank-1 分支、rotation/padding、weight拟合与kernel均计费，校准自由不等验证自由；分布、clip或真实执行质量失配时，保留代表性校准、原旋转和局部高精度，不用有限DiT结果认证任意视频、位宽或Serving SLO。<!-- source-family:SF-2026-ARXIV-2610-06260 -->

若极端activation主要沿少数稳定方向，旋转也可先集中而非直接摊平它们：用每序列最极端token校准主轴，将主方向分别放到各量化组，再以首行常数的正交变换把该幅度变成组内共享offset，由非对称网格的zero-point承接。它不删除实数计算中的outlier功能，相关consumer仍须配逆变换；门控乘法和RoPE也限制可融合位置，仍有在线变换。更细组能承接更多方向，却增加scale/zero-point metadata，4-bit codes并非4-bit总存储；固定格式不支持非对称offset时不能直接套用。有限W/A/KV质量对照未给实际部署时延，主轴校准、统计、变换与回归都付费；方向漂移、功能或kernel不合时保原旋转、代表性校准和高精度，而不把代数offset与较低PPL当作现成加速保证。<!-- source-family:SF-2026-ARXIV-2606-07116 -->

#### Rotation Scope 与 Quantization Group 必须共同进入 Numeric Plan

选择旋转之前，应先区分优化依据来自 weight 还是 activation。一个可融合的权重变换分支，用旋转后权重的第四次矩作为极值的平滑代理，离线优化部分正交变换，而不为这个旋转学习步骤收集输入或执行模型 forward。它减少的是该步骤的数据依赖，不表示接下来的 GPTQ 重构、activation 定标或整套 PTQ 都无需 calibration；低阶统计与局部误差界也不能自动授予全网络质量。

代理目标是否有效，还取决于目标位宽：减小 weight outlier 的旋转在所测 W4A8 中可改善质量，但 W4A4 的 activation 误差可改变甚至反转选择，简单 RTN 的对照也不必沿用同一排序。[OptRot 的必要机制与反例](https://arxiv.org/html/2512.24124v1)因此支持把旋转目标、weight/activation 位宽、quantizer 与实际 calibration 一起绑定，而非先选“最小 outlier”再任意换格式。优化步数、可选学习率搜索及后续校准仍有准备成本，作者质量结果不证明硬件吞吐。代理或关键任务不匹配时，保留原旋转、代表性校准与局部高精度，不用 data-free 名称跳过 artifact 验收。<!-- source-family:SF-2026-ARXIV-2512-24124 -->

在选择 rotation scope 之前，还要确认所有 token 是否适合同一个 activation 变换。图像与文本、masked 与已揭示 token 可以共享静态 weight，却具有不同的 activation 子空间。常规可逆变换要求 activation 侧与 weight 侧互为逆矩阵；一个更窄的替代分支保留共同基底，为两类 activation 分配不同的专用基底、屏蔽另一类的部分，weight 只保存合并后的统一变换。未量化等价要求相互专用子空间确实位于另一类 activation 的零空间；这不是仅靠 token 标签就成立的恒等式。

实际量化将严格投影条件转成需要校准的近似，专用维度、token 分类和 clipping 共同影响误差。删除过多维度会损害质量，对所有层强制同一隔离比例也可能劣于统一变换；未量化的代数等价更不授予量化后的无损保证。[FreeAct v1 §3–4](https://arxiv.org/html/2603.01776v1)仅支持所测扩散语言与多模态模型中的这一条件分支，clipping 消融还显示收益不能全部归于变换，硬件 kernel 共设计仍属后续工作。分布难以分离、类型路由失准或专用执行成本过高时，统一 rotation、较高精度与原 calibration path 应继续保留。<!-- source-family:SF-2026-ARXIV-2603-01776 -->

变换选择还应先分开两个误差来源：数值是否集中在少数极端坐标，以及 activation 与 weight 的二阶变化方向是否匹配。对 uniform integer quantization 且 clipping 可忽略的近似分析，二者共同影响线性层 SQNR；正交旋转可以改善前者，却不改变该分析中的 alignment。因此压低 outlier 不代表已修复所有误差。一条条件分支先依据两侧协方差构造非正交的方向对齐变换，再用 Hadamard 改善浓度，同时对 weight 使用逆变换以保持量化前的线性运算。

协方差最优的全秩变换增加昂贵的在线矩阵乘法，实际可用 block-diagonal 近似，但这牺牲了全局对齐，block size、校准分布和变换开销必须进入 Numeric Plan。[CAT v1 §2–4、§6–7](https://arxiv.org/html/2603.04359v1) 在统一校准与低比特配置下支持有限模型质量对照，明确未证明最优的 speed–accuracy 取舍；SQNR 也不是下游质量或端到端 serving 时间。方向收益不足、协方差漂移或变换难以融合时，较简单 rotation、固定量化或较高精度仍是合理分支。<!-- source-family:SF-2026-ARXIV-2603-04359 -->

非正交变换的选择还取决于 quantizer 如何产生误差，而不只取决于校准协方差。可以在与量化组同边界的块内，联合使用输入与权重二阶矩白化、SVD 均衡和互逆变换，保持未量化线性乘积；但 uniform INT 的绝对舍入步长与浮点格式的相对误差不是同一目标。在独立、无偏、忽略高阶项的平滑 FP 噪声模型中，正交变换可能保持该代理误差，而改变两侧尺度和方向才改善它；对受限尾分布的 INT 模型，再加 Hadamard 才有相应的峰值控制。这个区分解释了为何不能先按一种格式选变换，再把“近最优”标签移给另一种格式。<!-- source-family:SF-2025-ARXIV-2512-00956 -->

[WUSH 的理论与有限低比特对照](https://arxiv.org/html/2512.00956v1#S2)不把这种代理最优升级为真实 RTN、共享 scale、subnormal 或完整网络的全局最优：确定性舍入不自动满足无偏独立假设，跨块相关与矩阵正则也会改变目标。部分 NVFP4 模型/任务反退，带或不带 Hadamard 的排序还会变化，须共同冻结格式、group、clipping、moment 与精确变换。校准/SVD、每块矩阵与 scale 存储、在线变换及完整质量/实际 kernel 回归均计费；每块变换不同仍可能妨碍融合，质量表没有证明端到端提速。假设、稀有尾部、数值稳定性或净费用不合时，保原 CAT/简单旋转、较高精度与已验执行路径，不以局部最优或平均分接近批准无损和生产 SLO。

全局 rotation 在 coarse group 下简单且稳定；group 变细后，跨组扩散的 outlier 可能反而破坏局部分布。执行计划应把 rotation scope、group size、outlier permutation、scale/zero-point dtype、accumulator 与 output dtype 一起版本化。局部 rotation 或 scope/group 解耦只在校准收益覆盖 permutation、metadata 和专用 kernel 成本时成立；缺少目标硬件实现时，RTL/model 结果不能外推为 GPU 或生产 tail latency。

块与块的峰值差异仍大时，单次组内旋转的效果受原通道分组约束。[DuQuant 的受限对照](https://arxiv.org/html/2406.01721v1#S3.SS2)先在原块内旋转以分散局部尖峰，再按校准幅度跨块重排通道，最后在新的分组内再旋转。浮点线性层须用配对的逆变换更新权重坐标；之后激活与权重分别舍入，原代数等价不能迁移到低位执行。应保相同分组预算下两轮旋转、重排和位宽的独立对照，并把额外变换、内存布局和实际 kernel 成本计入。校准样本或分组变化后先验数值和运行边界，无法稳定复用时沿原分组或较高精度路径执行。<!-- source-family:SF-2024-ARXIV-2406-01721 -->

当 quantizer 为固定 block 共享 scale 时，变换还可以从正交旋转转为与 block 同边界的可学习可逆矩阵：只在组内重塑分布，并给 weight 应用逆变换，使量化前线性运算不变；局部 clipping 与量化后的 layer-output reconstruction 再共同校准数值误差。这不会自动消除舍入损失或令各组统计独立。为减少每组保存完整矩阵的费用，可以把变换分成共享基底与各组私有的 Kronecker 因子，运行时先后做两个小乘法而不物化大矩阵，但 activation 侧的变换、clipping 与数值稳定性仍付费。[受限 MXFP4 证据](https://arxiv.org/html/2603.16590v1)支持所测 group32、模型与校准人口的质量取舍，包含任务和配置反退，评估使用格式模拟，不证明原生 kernel 或端到端加速。Block、factor、scale 与 calibration 须共同版本化；逆变换不稳、分布失配或在线费用抵消收益时，原 block rotation、固定量化与较高精度仍是合理分支。<!-- source-family:SF-2026-ARXIV-2603-16590 -->

Rotation 次数也不能脱离 quantizer 的统计假设单独选择。对 scalar quantization，连续两次带随机符号的 Hadamard transform
可在给定理论条件下让固定坐标更接近高斯；对固定有界 block 的 vector quantization，两次变换仍可能保留块内条件相关，
需要第三次变换才得到更强的 covariance 衰减保证。执行计划因此应把 quantizer family、block boundary、transform count、
随机种子和适用维度共同冻结，并可用 `l3` 与 `linfinity` moment check 决定是否升级变换次数。

额外 transform 会增加搬运、随机状态和 kernel 成本，theorem 也只约束声明的 fixed block/codebook 与渐近误差项；它不证明
任意 adaptive codebook 或真实 backend 更快。统计检查不通过、维度不兼容或执行成本无法摊薄时，应回退更高精度或较简单
rotation，而不是为了满足高斯假设继续堆叠算子。这里沉淀的是“数值假设必须进入 Numeric Plan”，不是未经实现验证的
Serving 加速结论。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06014 -->

变换次数也可以通过改变 scalar quantizer 的假设来交换，而不只是继续叠加 rotation：一次随机符号 Hadamard 后，在高斯密度三次方根所定义的分位坐标中移动量化网格，再用满足“桶内平均还原原值”的重构函数，能同时控制离散变换下的期望误差与偏差。普通 midpoint 重构的 dither 版本仍略有偏差，不能把随机 offset 本身当无偏证明。[受限理论](https://arxiv.org/html/2605.13810v1#S2)的无偏版本还改变网格端点与重构规则；其 MSE 常数匹配 dense 随机旋转，是单位向量、位宽趋大且对维度统一的渐近结论，不认证常用低 bit 的模型质量。范数保存、维度 padding、随机状态、码本构建与变换都付费，内积误差界还需额外 residual 量化与 bits；这些成本和定理条件应一并进入 Numeric Plan。低位宽、目标 attention 质量或实际执行收益未验时，保留原 quantizer、多次变换或较高精度，不由单次变换的理论复杂度签发 Serving 加速。<!-- source-family:SF-2026-ARXIV-2605-13810 -->

量化前还可以把向量幅度与方向分开，而不为每份输入重新拟合重构水平：对weight离线、activation在线应用相容正交变换，另存范数，只将归一化方向映到预先固定的非均匀码本，再按范数恢复供线性consumer读取。[受限norm–direction分支](https://arxiv.org/html/2607.02461v1#S4)把码本制备与请求时统计分开，未量化时的共同旋转相消不代表舍入后无误差；结构随机旋转也不能仅凭方差界冒充Haar或精确分布，因此固定码本仍有输入支持与质量回归责任。应共同保存变换、norm/零向量资格、码到值映射、W/A共享轴和未量化模块，不由calibration-free标签批准任意新人口。全部线上变换、范数、索引/解码与metadata均计费，BF16解码matmul的fakequant只验证该数值路径和额外开销，不是现成低bit GEMM或完整峰内存下降。低位宽、video gather或真实kernel净收益失配时，保较高精度/原已验量化与匹配consumer，不以固定码本或有限生成分数批准全模型低bit、无分布风险和Serving加速。
<!-- source-family:SF-2026-ARXIV-2607-02461 -->

共享 scale 还使误差不只属于 outlier 本身：它抬高一组的量化步长后，同组普通值也会失去分辨率。因而在格式与
group size 固定时，可以用校准统计为 outlier 选择低幅度 companions，对 activation 与 weight 做配对 channel
permutation，再在新顺序下修复 weight 误差。高精度线性运算仍等价，低精度舍入却已改变；RMS 只是低成本选择
代理，偏好 activation 的顺序可能损害 weight 量化。只有重排能与 normalization/quantization 融合、额外 gather
没有吃掉访存节省时，这条分支才值得采用；分布不稳定或缺少相应 kernel 时，固定分组仍更简单。现有 NVFP4
实验只支持受测 Llama/Qwen、原生 16 值分组及 RTX 5090 实现，不证明其他 group 的模拟结果有同样硬件收益。

旋转还应服务于具体 quantizer，而不只是压低最大值。对 uniform scalar bins，重构值位于 bin 中点；非均匀输入在 bin 内的条件均值未必等于中点，因此没有明显 outlier 也可能存在重构偏差。可先用 block-wise 正交变换调整分布，再选择是否用 block-output reconstruction loss 学习额外全局反射；前者是统计整形，后者支付校准训练成本，二者不能混称无需优化的一次变换。<!-- source-family:SF-2026-ARXIV-2604-04013 -->

该分支把目标从“压小极值”推进到“匹配重构假设与输出损失”，同时引入校准失配、额外变换和硬件融合成本。作者 Llama、W4A4/W6A6 的质量结果和 RTX3090 的 layer-wise prefill 计时不证明完整 Serving 加速；无需训练的版本与 fine-tune 版本也不能共享同一准备成本。校准收益小、部署变换昂贵或输入分布漂移时，较简单 rotation、固定量化或较高精度仍合理。

量化的重构对象还可以从单linear layer扩到QK score或V/O、Up/Down组成的submodule：固定其它量，先连续松弛一个block，再投回既定量化grid，交替更新。[LPCD的受限分支](https://arxiv.org/html/2512.01546v1#S4)改变局部重构consumer，不让conditional least-squares等同全网络task loss最优；投影可增加原目标，有限可行集也不证明无循环/全局收敛。Q/K归一、RoPE/causal mask与转置/vec方向是推导资格，Key印式未闭不照作精确recipe；原梯度近似经验与闭式正确性须分开。Calibration/初始化、目标与松弛/投影、实际求解/量化格式须共同绑定，全部activation/score驻留、grid搜索/多epoch优化、导出kernel与独立任务/完整费回归均计费；PPL改善不保每task或实际净速。目标、数值/校准支持或质量失配时，保成熟layerwise PTQ、直接有限候选和较宽格式，不由更大重构块或统一框架批准任意非线性闭式、完全等价和无损加速。<!-- source-family:SF-2025-ARXIV-2512-01546 -->

### 二阶敏感度把 Output Gradient 带进量化 Artifact

前面用 `XE` 衡量层重构误差，默认输出方向同等重要。若下游只读第一列，偏差 `(1,0)` 与 `(0,1)` 虽有相同的平方和，后者却根本不传到任务输出。对单个列向量输入 `x` 和映射 `Wx`，记损失对层输出的梯度为 `g`，权重扰动 `E` 引起的一阶损失变化为 `gᵀEx`。将这个量平方再对样本平均，便同时看到了输入如何激发误差、下游如何读出误差。把两侧统计分开估是省开销的近似；它会漏掉某类输入恰好伴随某种梯度的相关性，也不是完整任务损失的精确二阶导数。

只根据 activation range 或 weight magnitude 分配 bit，假设输入统计足以代表输出损失敏感度；当不同输出方向的
误差代价差异很大时，这个近似会把相同幅度的扰动视为等价。一个更昂贵的分支用 Kronecker-factorized curvature
分别近似 activation covariance 与 output-gradient covariance，再对 weight 做两侧预处理并按 trace/sensitivity
分配 mixed-bit budget：

```text
calibration activations + output gradients
→ input/output covariance factors
→ two-sided weight preprocessing
→ block-wise sensitivity and bit allocation
→ quantized artifact
→ executable-kernel and end-to-end validation
```

它把 calibration dataset、loss/objective、gradient capture、factorization 与 bit map 都纳入 artifact identity，成本和
数值风险显著高于 activation-only 方法。Artifact perplexity 改善不等于目标 backend 已有更快 kernel；若 gradient
采集或矩阵分解成本无法摊薄，简单 channel-wise/activation-aware quantization 仍更合适。

即使校准样本不变，也可在一条图文输入内部调整各 token 对统计矩阵的权重。[VLMQ 的有限分支](https://arxiv.org/html/2508.03351v1#S5)以半量化与全精度 Attention block 输出之间的局部误差梯度重权校准统计，不是最终任务 loss 的精确 Hessian，也不删除线上 token。只重权 Q/K/V 在受测模型上可退步，加入 O 后才恢复；离线梯度、量化和独立整模质量验证都计费。对输入域和压缩配置不能获得稳定收益时，保留均匀赋权和已验产物。<!-- source-family:SF-2025-ARXIV-2508-03351 -->

无校准数据时，还可用weight主方向的重构幅度提出少量原权重的高精度保留mask，再量化其它位置；这里保的是被选原元素，不是直接执行一份低秩分解。[受限SVD保护分支](https://arxiv.org/html/2512.01343v1#S3)只以结构proxy替代数据功能敏感度，rank与top-k并不证明真实task loss最优，近似Hessian排序的重叠也非两方法等价。模拟symmetric Q4不能改称NF4或已packed kernel，FP32保护量、index/scale和混合读出须算进同一有效bit预算。已有任务fine-tune、SVD/clip/rank搜索、完整驻留/执行及独立同质量同bit回归均计费；局部GLUE反退、简化AWQ/SpQR对照或一题差额不足授LLM通胜/正则因果。原权重、mask/quantizer或净收益不合时，保成熟input-aware量化、较宽格式与dense参照，不由免activation校准批准无数据全链、零开销和部署净速。<!-- source-family:SF-2025-ARXIV-2512-01343 -->

曲率也可用于先筛选格式，而不只优化重构：以权重扰动的二阶项预测相对参考模型的 KL，能省去逐个配置的完整生成评测，但“相对排序可用”与“绝对误差可信”是两项资格。[受限二阶量化测量](https://arxiv.org/html/2611.12634v1)发现 tensor 内的扰动对齐、heavy-tail 与反向统计的低精度算术会分别污染预测；只提高部分反向路径精度可以排除一类数值误差，不会恢复被对角近似丢掉的相关性，也不证明 MoE 响应总是二次的。

因此 screen 要绑定参考分布、梯度与累加精度、tensor/block 粒度、候选格式及实际 engine 的融合单位，再用未参与选择的测量检查误差与任务质量。由既有配置构造的 trimmed prediction band 不是统计置信区间，新模型落入 band 也不是普遍保证；吞吐拟合更不能替代真实 kernel 与服务验收。统计采集、筛选、格式分配和独立生成都计入准备成本；代理或算术条件不合时，保留直接候选评测、成熟统一格式或较高精度，而不让廉价 screen 直接批准部署。<!-- source-family:SF-2026-ARXIV-2611-12634 -->

不愿支付output-gradient统计时，也可先逐层临时施加候选低位扰动、每次仅改一层、测毕恢复原精度，用通用PPL和目标任务的teacher-forced loss分别构成敏感度曲线，再在合法bit候选与总预算下分配精度。[受限任务敏感度分支](https://arxiv.org/html/2607.00908v1#S4)用加权相对退化和动态规划提出layer bit map，下游再用组级OBS细分；它绕开反向统计，不让单层代价可加的代理成为完整量化模型最优，也不能把平均layer bits等同实际bytes或kernel时延。校准人口是另一旋钮：通用与目标样本的混合可改善局部质量，但各层activation能量trace的cosine看不到层内谱退化，单目标对齐甚至会选中质量较差的纯任务端点；不能由proxy相似或更低PPL批准所有reasoning保留。原有限模拟低位实验没有nativekernel吞吐证明，约47/42分钟搜索profile之外，默认backend还另花4.9/6.1小时，换bit预算也仍需重新量化。数据/逐候选前向、bit map与metadata、backend和独立目标回归都付费；任务支持、校准或实际执行不合时，保原固定分配、代表性通用校准或较高精度，不让便宜profile、3.5bit标签或离线精度反转取得Serving放行权。<!-- source-family:SF-2026-ARXIV-2607-00908 -->

多任务共享主干时，校准权重还应先处理各输出头的尺度，而不只把所有梯度直接相加。一条[受限固定低比特分支](https://arxiv.org/html/2605.15828v1)分别累积任务输出对 block activation 的平方梯度，先按各任务均值归一，再合成通道权重、按 block 归一并保留非零 floor，用它加权量化输出的重构误差；它改变校准目标，不是在每个 head 分配不同 bit。实际 scalar 若是输出和而非匹配的 normalized likelihood，其梯度只能作为局部 Jacobian 敏感度代理，不能继承 Hessian–Fisher 恒等式或保证任务重要性。估计分布、输出单位、归一/floor、更新参数与未量化组件须共同保存；部分任务与高精度基线仍有损伤，额外 affine 也会比更简单整数路径慢。取样、反向统计、校准、变换与完整任务/运行时回归全计费；代理失配或总质量—费用不合算时，保留统一重构、activation-aware 校准或更高精度，不由少数通道权重批准全模型四比特及端到端加速。<!-- source-family:SF-2026-ARXIV-2605-15828 -->

当同一生成器的两路输出还要由下游线性组合时，只保存两路差值也不够。设条件与无条件输出为c、u，部署CFG读取g=u+w(c−u)；若量化令两路都增加同一误差δ，差分c−u完全不变，实际guided输出却仍增加δ。因此gap-only校准存在共同误差的零空间，不能由差分保持批准生成结果保真。[受限guidance-aware量化对照](https://arxiv.org/html/2607.08241v1#S3)据此加入实际guided输出的重构目标；该目标仍绑定选定w、输入人口与生成轨迹，不认证所有w、所有branch误差或多步误差线性累积。校准、混合精度搜索、两路求值和实际后端回归都付费；BOPs或离线FID内插不是完整kernel/服务收益。目标、质量或执行费用失配时，保两路原输出检查、较高精度与成熟backend，不由gap相近、精度分配启发式或更低模拟位数批准全模型加速。<!-- source-family:SF-2026-ARXIV-2607-08241 -->

校准也可以主动改变参考模型的一项对照行为，而不只尽量重构原输出：把成对刻板与反刻板文本的参考 activation 差作为偏差罚项，先在离线阶段修正权重，再交给逐列舍入与剩余权重补偿。这里优化的是声明的成对代理，不是把原模型原样保真，也不是在线识别敏感群体；校准产物必须共同保存配对文本与顺序、参考模型和 activation、罚项强度、受修层、量化格式及实际更新路径。[Fair-GPTQ 的有限对照](https://arxiv.org/html/2509.15206v1)支持这一目标分支，但成对差异缩小不证明真实社会公平或所有群体质量改善，短英文配置中仍有偏差指标反退。正文的组合曲率与伪码补偿使用的重构曲率口径未闭合，不能直接照录为完整更新配方；原矩阵形状相同也不等于校准免费，实际制备时间更高。配对数据、统计、选参、权重修正和量化都计费，最终还须独立验原任务、未用于校准的群体切片与目标 kernel；代理、质量或总费用失配时，保留原 GPTQ、较高精度或重新校准，不用较低代理损失批准部署。
<!-- source-family:SF-2025-ARXIV-2509-15206 -->

Weight 与 activation 都量化时，保护对象还可以是共同的高精度输入子空间，而非只给敏感 weight block 更多 bit。联合输出误差 surrogate 将 activation covariance 与 weight 方向一起用于选定固定 rank 的共享子空间；W/A 残差由低精度路径消费，受保护分量单独保留高精度。这与曲率 bitmap 的精度分配是不同条件分支，不能把联合误差当成两侧误差互不影响。<!-- source-family:SF-2026-ARXIV-2604-26378 -->

该推导依赖 AQNM、零均值/各向同性和小误差一阶近似，丢掉的高阶 W/A 交互不能靠 surrogate 消失。子空间拟合、rank、额外高精度状态和运算均计入预算；作者质量实验没有专门 kernel 就不称实际 Serving 加速。校准漂移或 rank 不足时，应扩大保护、提高精度或回退较简单的 W-only/activation-aware 方案。

选定的保真方向若还要承载适配，就不再只是一次校准的结果。[一个受限分支](https://arxiv.org/html/2503.19353v1#S4.SS3)把用校准激活划出的高精度残量作为训练接口，更新 U-type 子矩阵和 U/D 两类量化权重的 scale，不再额外叠一组通用 LoRA。保存的应是同一坐标分解、更新后的残量和 scale，以及能够分别消费两路再合流的算术实现；原先有效的校准分布也须在目标任务上回归，而不是由低维近似假设代签。分解、适配、packing、合流与质量复验均收费，校准漂移或缺少匹配 consumer 时，保已验量化路径或更高精度，不因可训练就假定可部署或更快。<!-- source-family:SF-2025-ARXIV-2503-19353 -->

保留更多二阶相关性还会引入有限校准样本下的估计方差：更完整的矩阵可能减少结构偏差，却不一定让不同 calibration batches 给出稳定选择。一个更简单的收缩分支只保留各输入通道的平方和作为对角权重，在固定整数码的条件下，用加权 ridge 回归拟合重建 scale 与 offset，再交替执行舍入、裁剪和回归。闭式解只针对固定码的连续子问题，不证明离散码与参数联合优化的全局最优，也不提供任意初始化下的普遍收敛保证。<!-- source-family:SF-2026-ARXIV-2604-13806 -->

因此校准验收要把估计稳定性与最终质量分开：跨批次敏感度排序更稳定是有用诊断，不等于输出质量必然更好；对角化省掉的通道相关性也可能正是重要误差来源。作者的局部相关性观察和受测模型结果只支持这一受限取舍，离线量化时间与质量不等于 Serving 吞吐。额外统计与交替更新应进入校准预算；样本不足或波动大时可采用对角收缩，相关性确实重要且预算允许时仍可扩大校准集、保留更完整曲率或提高精度，不能把低成本近似变成唯一正确路径。

校准曲率既定后，求解量化权重也不必逐列永久提交。另一条离线分支把全部连续权重与量化副本拆开：前者降低Hessian加权重构误差，后者投影到离散网格，以dual更新协调二者，再作有限离散局部搜索；这允许重新考虑早期的联合舍入，却增加矩阵分解、迭代状态和准备时间。[ADMM-Q的受限实现说明](https://arxiv.org/html/2605.11222v1#S3)还区分continuous target移动与grid更新：其refresh只接受当前投影目标不变差的网格，并同步调整dual，至多接纳一次，不能解读成任意改scale仍有同样收敛保证。局部可行性或重构更好不等全模型最优，部分任务与消融仍反退；同量化格式的线上执行速度也基本不因离线solver改变。校准代表性、数值条件或准备预算不足时，保留顺序GPTQ、简单舍入或较高精度，并让最终artifact单独通过质量与kernel验收。<!-- source-family:SF-2026-ARXIV-2605-11222 -->

保留早期选择的另一种方式，是在离线求解期间暂不把每个weight block压成一个codeword。给定校准输入、固定codebook和原权重锚定prior，可在有限温度下保留各block的软均值与协方差；离散denoiser与使用输入二阶结构的Gaussian linear module交换extrinsic消息，避免只向尚未舍入的列单向传误差。这些是对耦合后验的近似，不是每个block独立就能得到全局真实posterior，也不保证有限迭代稳定或每轮重构误差下降。[受限消息传递分支](https://arxiv.org/html/2610.32127v1)使用damping、正precision裁剪及自适应温度，这些数值规则也必须随solver配置保存。

软阶段结束后仍须提交实际可执行的离散权重。逐block取marginal mode并非joint MAP，因为Hessian的非对角项仍耦合各block；随后在当前完整residual下精确试该block的有限codewords，并更新residual，只保证固定校准目标/网格下的局部修复，不保证全局最优或任务质量单调。受测3bit scalar中，软初始化已较好，额外CD可能只增费；2bit lattice中，软投影甚至可很差，CD才把它修到可用工作点，不能由“保留不确定性”批准跳过hard-commit后的验收。

此处的理论指引依赖理想right-orthogonally-invariant矩阵、无锚prior极限和已达到的稳定fixed point；实际finite-anchor/RHT条件不自动满足，preprocessing也不是对所有层都改善线性proxy。作者匹配codebook/预处理与CD次数的有限对照仍有模型/任务反侧，3bit小幅收益需与calibration重采样波动一同读。rank-space分解、soft-codeword状态、消息迭代与CD都付离线时间/峰值内存；较激进2bit路径可比greedy明显更贵，而timing还排除了Hessian构造、export和evaluation。导出保持相同grouping/packing时沿用原推理kernel，换离线solver本身不构成Serving加速。预算、数值或质量不合时，保留GPTQ/LDLQ、较少修复、原网格或更高位宽，不把后验温度当上线置信度。<!-- source-family:SF-2026-ARXIV-2610-32127 -->

离线补偿的列顺序与上线权重的分组布局也应分开。按校准曲率排序后再定义每组scale，会让优化时的重排进入量化产物，推理端可能还要重排activation；另一条受限路径先按原列分组固定grid和scale，再临时改变逐列量化与误差补偿的顺序，最后还原原列位置，使优化器使用的顺序不必成为运行时的数据搬运。[格式特定量化对照](https://arxiv.org/html/2509.23202v1#S4.SS1)支持这一分责，但固定group边界、scale随原坐标对应和导出layout必须同时成立，不能把任意排序都称为零运行开销。旋转也须按目标格式单独验收：小组absmax原本能保护最大值，旋转后保护可能被换成组内误差分摊，所以更均匀的数值不保证更好的量化质量。全部校准、grid搜索、临时重排、补偿、线上变换与scale布局维护仍付费；格式、坐标或质量回归不合时，保留原顺序GPTQ、未旋转分支或较高精度，不由实数等价或局部kernel峰值签发整模型无损与净加速。

<!-- source-family:SF-2025-ARXIV-2509-23202 -->

二阶近似也不必与更新策略一起冻结。固定曲率下的解析补偿计算便宜，误差较小且局部近似可靠时仍合理；顺序量化
不断改变当前 residual 后，可以保留粗粒度解析补偿，再用当前 surrogate loss 的梯度调整尚未量化的列，已经量化的
列则保持固定。滑动相邻 block 的损失能纳入有限下游效应，却增加反向计算、optimizer 状态和校准成本。这里动态
更新的是 residual 梯度，不是每步重建 Fisher；SGD 的下降方向分析也不自动保证 Adam 收敛。受测 W4A16 案例支持
改善相对参考模型的分布保真，但 KL 更小不等于任务质量最优，更不等于推理更快；离线预算不足时，原来的静态补偿
仍是有效选择。

### 未来补偿能力决定当前舍入的代价

顺序量化还要区分“尚未量化的列保持不变”与“它们仍可补偿当前误差”。固定已处理的前缀，从剩余坐标的连续最优点出发，令 `G` 为当前列组、`F` 为未来列，`δ_G、δ_F` 分别是两组改变量，`H` 是这个局部二次目标的正定曲率。固定 `δ_G` 后，要让新增代价 `δᵀHδ / 2` 尽量小，只须让未来列上的导数为零，即 `H_FG δ_G + H_FF δ_F = 0`。解出 `δ_F = −H_FF⁻¹ H_FG δ_G` 代回，得到 `δ_Gᵀ S δ_G / 2`，其中 `S=H_GG−H_GF H_FF⁻¹ H_FG`。这就是 Schur 补。

拿上面剪枝例的 `H=[[2,1],[1,2]]` 复算。第一列误差为 1，第二列不动要付 1；第二列若能调到 −1/2，代价就降到 3/4。若它的改变量只能取整数，最近的 0 和 −1 都要付 1。直接用 `H_GG` 会把可连续抵消的部分也收费，但连续最小值又不是最终离散值的保证。若须正则化才可求逆，比较的就是加了正则的目标。

因此 scale search 可进一步变成私有轨迹回放：每个候选从同一个 group-entry residual 状态出发，执行实际 GPTQ 顺序舍入与补偿，评估自己的结果，最后只提交 winner 的 scale 和 residual。并行的是候选和独立 rows，不是随意交换具有依赖的列；败选候选不得污染共享状态。它用额外校准回放换取与真实离散轨迹更相符的选择，仍受代理损失、校准漂移与搜索预算限制；搜索更宽也不必质量更好。[SchurReplay 的指定 W4A4 对照](https://arxiv.org/html/2609.36654v1)不证明全网络最优或运行时加速。预算不足、曲率不稳定时，静态 scale 与原解析补偿仍合理。
<!-- source-family:SF-2026-ARXIV-2609-36654 -->

连续可补偿，不代表有限整数网格仍允许同样的更新。QuIP 把校准输入二阶矩上的层输出误差交给逐列反馈舍入，并用正交变换降低权重及敏感方向与坐标轴对齐的程度。[v1 §3–5](https://arxiv.org/pdf/2307.13304v1) 的无界整数最优性只覆盖由该二阶矩决定线性反馈的一类方法；把结果夹紧到有限网格后，Fig. 2 的反例中这类反馈反而能比独立最近舍入更差。Thm. 7 的高概率无溢出与代理误差界属于另解约束问题、采用随机舍入的分支，不转给 §6 普通实现。选型时要把校准、变换、可表示范围和夹紧一起验；反例不表示实际 OPT 必然反退，受测低位质量也不证明打包格式、匹配 kernel 或服务净加速。若范围或质量不合，保留已有舍入或较高精度。<!-- source-family:SF-2023-ARXIV-2307-13304 -->

### 压缩预算也必须面对真实 Kernel 成本

前面的位宽与误差代理只解释候选质量；执行器还会反向限制哪些压缩形状值得保留。下面把形状对齐、联合预算和共享编码放在一起：它们共同决定候选空间，不能把参数更少直接当作执行更快。

这个边界还会向上游传播到模型压缩：按重要性直接分配每层保留维度，容易得到参数更少、但落在低效 tile 或 kernel 路径上的不规则矩阵。统一向上取整最简单，却会消耗额外参数预算，也未必选中目标设备上更快的形状。另一条分支是先为各层生成满足硬件对齐条件的候选压缩维度，实测它们的执行成本，再在全局参数预算下联合选择每层形状。这样，压缩器拥有质量与预算约束，执行计划提供设备和 workload 相关的成本；两者不能各自局部最优后再假定收益可直接相加。

联合选择增加 profiling、离散搜索和跨设备重新校准的成本，也可能为了速度分配较不利的压缩比例。离散化后的预算搜索不等于连续空间的全局最优，更不保证质量不变；验收必须同时报告压缩质量与实际执行时间。现有 GAC v1 的受限实验支持 FP16、batch 1、长度 1,024 的 Prefill 形状选择，不证明 Decode、高并发服务或优化引擎下仍有相同收益。形状差异影响小、预算宽松或 profiling 无法摊销时，固定对齐和原有压缩方案仍更合理。<!-- source-family:SF-2026-ARXIV-2604-09595 -->

离线压缩也可以把“跨块分多少预算”与“块内各 kernel 采用哪种表示”分成两层策略，而不让一个全局动作同时编码全部细节。[受限层级搜索分支](https://arxiv.org/html/2606.26002v1#S3)由上层结合 Fisher 敏感度及上一周期真实的准确率/保留量反馈，提出各块预算与搜索边界；下层在这些边界内联合选 bit、通道保留量、数值类型和量化粒度，再将完整配置施于原 baseline、恢复训练并重评，反馈到下一周期。上层预算不是硬可行证明，reward 与有限离散搜索也不保证全局最优；下层先用缓存 logit 差、再用已收集配置拟合的预测器塑形，均不能替最终模型签发准确率。CNN 的代理误差仍大，有限实验中预算符合度也只有约六成；移除上层或改变 ensemble 时实际压缩率同时改变，不能解释成等预算的独立机制收益。应共同保存分块/动作菜单、两层预算和反馈、原 baseline、校准人口及恢复后实际产物；通道 mask 和按 bit×保留量计的理想 packed 大小，不等物理删维、低位执行或全驻留节省。Fisher/缓存、随机 warm-up、全部策略与候选、各周期恢复训练、真实评测和导出/kernel 回归均付费；代理、预算或净质量费用失配时，保固定/均匀预算、较小搜索菜单与原模型，不由分类上的小文件批准 LLM 迁移、无损或 Serving 加速。
<!-- source-family:SF-2026-ARXIV-2606-26002 -->

若每层可选精度对总bit预算的成本可线性相加，而质量损失却由全模型输出共同决定，逐层敏感度代理和penalty搜索承担不同近似。另一条离线分支以softmax logits表示各组选择概率；预算可行且位于候选连续成本区间内部时，把期望成本等于预算的level set作为可行流形：先去除梯度的预算法向分量，Adam更新后沿cost方向二分回到预算面，再将一阶moment投影到新切空间。每次实际forward另用受预算约束的离散DP选择配置；连续分布可行与离散模型可行是两道条件，不能用前者替代最终artifact验收。<!-- source-family:SF-2026-ARXIV-2605-00649 -->

这让联合校准loss参与精度分配，却增加多次模型forward、预量化产物、DP离散化和biased STE的费用。期望预算的可行不证明完整Adam/STE收敛或质量最优，等式预算还可能迫使本可更便宜的解浪费资源；允许少用预算时需显式slack。RCO的受限GPTQ量化对照只支持线性bit-cost分支，不能把同一retraction用于非线性端到端延迟，也不能由少bits推出少peak memory或服务更快。校准漂移、DP成本过高或最终kernel/质量未通过时，保留固定精度、可解释代理搜索和已验证执行计划。

若多个矩阵还共用一个codebook或参数子树，预算就不能先把每份矩阵菜单当作独立选择：共享部分只能存一次，却也会同时限制多份权重。一个受限表示把weight写成沿树路径的离散状态乘积，公共shift/gate置于上层、私有状态留在叶端；共享状态节省bits，不自动减少执行加法，row/column scales、索引与实际编码也须计入。把可共享groups限制为nested或disjoint的forest后，每个父节点只比较两类完整方案：其children各自菜单的组合，或一次覆盖该父节点全部矩阵的共享方案，再保留size/cost的Pareto集。这补上了共享资格和预算的交接，不意味着任意DAG引用或相互重叠groups都可用同一递归。

[该条件优化接口](https://arxiv.org/html/2610.31931v1)只在给定有限菜单、可加质量成本及共享组不重叠的配置中精确；size一次向上取整到预算grid能保可行，可能牺牲至每份菜单一个grid单位的容量，不是连续预算无损。层误差与真实任务loss不严格可加，搭建并重测所选组合、刷新成本再搜索是付费校准，不自带收敛或全模型最优保证；实测latency/energy也不能只换单位便当作可加成本。原文五份权重矩阵以匹配layer error比较signed-digit加法数，既不计hardwired权重存储，也不含adder位宽、固定点截断、面积和能量；其混合菜单还留有后续披露，不能照抄完整部署配方。菜单构建、共享metadata、编码/解码、数值回归与目标kernel都付费；组交叠、成本交互或执行费用不合时，保留独立菜单、既有位宽/rank选择和已验证原格式，不由bit或adder代理批准无损与Serving加速。<!-- source-family:SF-2026-ARXIV-2610-31931 -->

决定是否接受可加质量代理，还可先明确它在哪一组配置上近似，而不只测各层单独降精度。固定corpus、量化器和每层独立降精度概率后，将完整配置损伤作正交展开，最佳常数加逐层项的均方残差，恰好等于二阶及以上交互能量；[一个受限量化研究](https://arxiv.org/html/2607.12266v1)据此把可加性的平均误差与配置分布绑定。这不是每个候选的误差界、排名保证，也不能直接移给受内存约束且各层选择相关的allocator。损伤饱和时，还可假设每层消耗剩余headroom的固定比例，在log-headroom上拟合可加成本；原始孤立损伤之和并不因此可加。小层格上的直接交互测量、由抽样拟合breakrate后外推的残差预测和最终低位产物，是三份不同资格，后者依赖coverage假设而非正交恒等式；实际格仍有超出预测曲线、coarse activation scale强耦合及weight-only不同机制的反侧。语料、量化粒度、rounding与measure改变时须重校准，低平均残差不授权特定难配置，更不证明输出无损。全部配置/rounding测量、拟合/搜索与格式导出、实际内存/时延及独立任务回归都付费；饱和模型失配、预算边界或交互过强时，保更高精度、interaction-aware代理和真实组合重测，不由小certificate或更低effective bits批准通用最优和服务SLO。
<!-- source-family:SF-2026-ARXIV-2607-12266 -->

### Quantization Bit Budget 应按矩阵方向敏感度分配

对所有方向使用同一量化步长最容易部署，却可能把码率花错地方。假设两个方向的误差互不耦合，代价分别是 `4e₁²` 和 `e₂²`。同样半格误差落到第一项，要付四倍代价；让第一项步长只有第二项的一半，才会使两项的半格误差代价相同。这个例子只解释预算为什么应向敏感方向倾斜，不说明有限码宽下怎样避免溢出。

[WaterSIC 的高码率分析](https://arxiv.org/html/2605.13768v1)在给定顺序下，用输入协方差的 Cholesky 分解估计各坐标无法由前序坐标线性解释的能量。能量越高，分配的步长越小。这种反向注水式分配改变的是量化间距和编码成本，不等于给硬件下发一张逐坐标 INT 位宽表。其图 4 用 Llama-3-8B 的激活统计与随机高斯权重比较率失真，不能据此断言实际模型的低位任务质量。输出通道足够多才容易摊薄每个输入坐标的尺度存储成本。估计敏感度、适配非均匀布局和专用内核也会增加编译与执行开销。部署时将矩阵、分解、顺序、编码布局与目标内核一起核对；若统计漂移、解码代价过高或任务退步，保留统一量化、提高位宽或保护关键矩阵。<!-- semantic-body-binding:SF-2026-ARXIV-2605-13768 -->

精度分配也可以先固定一张可复用的局部扰动表，而不反复求整个组合的联合损失：在全精度参考输入上，对每个 block 和候选 bit 计算权重量化扰动，按校准均值与离散程度形成 score；从高精度配置出发，以增分相对节省 weight bits 的代价逐步降精度，memory 预算变化时复用同一表。这里隔离了本层扰动，并没有重放前层量化后的真实输入或完整误差传播；dispersion 权重不是所选配置的置信度，贪心也不签联合最优。[Layerwise Error Attribution 的受限对照](https://arxiv.org/pdf/2610.09877v1)支持比较这一离线接口，但低预算 clean quality 仍退步，指定 calibration mask 的稳定性不证明任意分布漂移下的鲁棒。参考人口、block、quantizer、候选位宽、权重计数与预算须一起保存，实际 artifact 还要加入 metadata/layout 并单独验 held-out 质量与目标 kernel。全部候选扰动、统计与分配、重构、物理格式和独立 runtime 都计费，局部 selection 时间不能代全链成本；误差传播、质量或 backend 失配时，保留代表性校准、联合/下游敏感度、uniform 或局部高精度路径，不由 solver-free 名称批准发布。<!-- source-family:SF-2026-ARXIV-2610-09877 -->

局部误差表还须与误差穿过后续层的方式分开：在一层沿固定方向注入不同幅度的扰动，再跟踪后层的相对范数与方向，可以检验微扰下的敏感度是否仍代表实际剪枝量级。一个[受限传播对照](https://arxiv.org/html/2606.15161v1#S3)显示，受测幅度与层深的响应并不单调，因此不能只按极小扰动的排名分配较大的压缩预算；这也不同于同层未来列的解析补偿。观测到 drift 下降不证明语义已修复，相对范数的分母、方向度量与网络非线性解释都需保留。把吸收诊断变成层预算修正时，还须在给定 base profile 上重分能量、重新约束预算，并单独计校准和搜索；层比例相同也不必意味着不等宽层的参数预算相同。有限模型中仍有 PPL 或任务质量反退，不能从传播曲线批准所有层更稀疏、更低 bit 或更快执行。诊断人口、扰动量级或质量失配时，保留原局部表、代表性校准和联合/下游验证，由真实 artifact 与目标 kernel 另验净收益。

<!-- source-family:SF-2026-ARXIV-2606-15161 -->

固定剪去哪些输入列后，补偿还可以主动限制形变自由度，而不任意重拟合剩余权重：以保留列产生的校准输出为Z、原输出为Y，只求使二者Frobenius距离最小的正交Q，再把Q折入保留权重。[RCPU的受限分支](https://arxiv.org/html/2510.07782v1#S3)因此不在每次请求另跑旋转；允许reflection的正交约束保留的是剪后Z内部的范数与内积，不恢复Z与原Y的全部几何，也不让固定下游readout、非线性和residual自动等价。纯旋转不能补回范数缺口，可选整体缩放又改变范数；零输出、秩亏与后续投影同步需另定义。应共同保存保留index、关联投影、校准人口、处理次序及折叠权重，并由完整任务复核局部拟合；方差启发式不能授予零方差但非零通道的安全删除权，逐层局部最优也不是整网最优。校准、排序、SVD/折叠和新旧任务回归均计费，有限剪比仍有质量反退，容量或离线每层时间不代真实kernel与服务净收益；几何、质量或backend失配时，保较少剪枝、已核补偿或dense路径，不由正交名称批准语义无损。

<!-- source-family:SF-2025-ARXIV-2510-07782 -->

### Distribution-conditioned Quantization：共享权重不等于共享 Scale

常规 channel-wise smoothing 隐含一个条件：同一 layer 的 activation ranges 可以由一组稳定 statistics
代表。它把 diagonal scale `S` 在 activation 与 weight 之间搬移：

```text
XW = (X S^-1) (S W)
```

在单模态或各 token families 的 channel distribution 相近时，一组 scale 让 artifact、kernel 与 calibration
都最简单，依然是优先基线。多模态 decoder 则可能让 text、vision、audio tokens 共享同一 projection
weights，却具有明显不同的 activation ranges。若混合 calibration 中的 dominant family 决定统一 scale，
minority family 的有效信号可能被过度压缩；约束已经从“一个 layer、一种分布”变为“一个 shared weight、
多种条件分布”。

最直接的修复是为每个 condition 保存独立 scales 与完整 quantized weights，但这会复制最大的 model state，
抵消量化的 memory 目标。另一条分支是把执行路径拆为：

```text
shared low-precision base weight
+ per-condition scales
+ compact conditional residual / correction
+ token-family mask and routing
-> base GEMM for every token
-> correction only for selected token families
```

Conditional residual 可以在 calibration metric 下做 whitening，再用 low-rank approximation 压缩；这只能
证明“给定 calibration activations 与 rank constraint 时，某个受限 reconstruction objective 有最优近似”，
不能推出跨模态差异天然低秩。Rank、whitening stability、base family 与 calibration construction 都属于
artifact identity。选择经常出现在 autoregressive output 中的 family 作为 base，可以把 correction 成本
主要移到 Prefill；但若系统生成其他 modality、交错输出或改变 base，这个阶段性成本结论也会改变。

Runtime 现在拥有一个新的 correctness-critical control path。Token-family mask 错误、未知/融合 token、
code-switching 或 distribution drift 都可能让 token 走错 scale/correction，表现为静默质量退化而不是加载失败。
可部署 artifact 至少要绑定：

```text
model / module revision
+ calibration dataset and token-family labels
+ per-family scale and whitening revision
+ base-family choice
+ correction rank / weights
+ mask semantics and graph rewrite
+ kernel/backend support and fallback
+ modality-sliced quality + TTFT/TPOT/tail contract
```

技术路线因此不是用 conditional quantization 覆盖统一 scale。统一 smoothing 在分布接近、实现简单或专用
kernel 不成熟时仍成立；更高 bit width/mixed precision 用更多 bytes 换取更少 control state；完整 per-family
weights 在模型较小或隔离优先时可能更可靠；shared base + conditional correction 则用 mask、metadata、额外
compute 和更复杂验证，换取只保存一份大权重。最终必须测完整 execution path，不能把权重压缩率、单个
kernel 或固定 Prefill benchmark 当成 production goodput。

多模态量化也可在制备时分开模块恢复，而不一定上线按token family换权重：先对视觉block作可训练舍入，再冻结视觉侧恢复projector，最后联合量化语言侧与projector；固定高精度teacher按confidence权衡正反向KL，并保留任务监督。[受限分阶段分支](https://arxiv.org/html/2511.08914v1#S4)因此把早期表示误差与接口适配分开，不是无训练PTQ，也没有量化全部activation和KV。Teacher confidence只控制蒸馏目标，不认证事实或全模态等价；极低位相对近崩基线的大倍率仍可远低于浮点，较高位亦有强基线更好。全部teacher、训练样本、舍入/projector适配和联合QAT及最终artifact/kernel回归都计费，手机footprint图不代完整请求时延；质量、模块边界或backend不合时，保较高位、较简单weight-only或原浮点模块，不由压缩率批准语义保真、隐私和服务SLO。
<!-- source-family:SF-2025-ARXIV-2511-08914 -->

#### Embodied phase 可以选择精度，但不能接管物理安全

量化 policy 还可以消费 embodied workload 的阶段信号，但该信号只能决定 execution plan。一个受限分支用上一时刻 action magnitude 区分大幅转场与近目标精细操作，并在预构建的高、低精度 codebook 间切换；只有 indexed GEMM 与 centroid-reuse kernel 直接消费相同 layout 时，名义 bit 数才可能转化为真实带宽收益。

它新增 phase calibration、双 codebook artifact、切换边界和专用 accelerator 依赖。Action magnitude 不是环境真值，也不是物理风险证明；安全关键阶段、相关性不足或缺少匹配 kernel 时仍应回退固定精度。第 26 章继续拥有 environment transition 与 physical safety，本章只拥有精度、layout、kernel 与 backend contract。

阶段信号还可以只改变 activation 精度，而让大权重一直驻留 INT4：以有限历史中的平移幅度与旋转变化提议当前精度，经离线 local-error 校准的 lookup 与迟滞状态 dispatch 到预编译 kernel；升精度立即响应，降精度等待稳定窗口，避免每步换权重和频繁抖动。该信号是 execution proposal，不是 terminal sensitivity 真值；[DyQ-VLA 的有限对照](https://arxiv.org/html/2603.07904v1)只用单次扰动后恢复全精度来测后果，不能从 proxy 相关或期望单步误差授连续低位轨迹的累积安全界。Activation 回 BF16 也不恢复已经 INT4 的权重，2-bit storage 可仍解包到4-bit算术，格式标签不等原生计算路径。Action-derived 与 proprioceptive signal 的时间接口、zero-copy flag 的锁存/同步仍需独立绑定 observation/action revision 和 kernel commit，不替未披露实现补协议。校准扰动、全部 kernel/metadata、迟滞历史、dispatch、模型微调与传感器—controller路径均计费，部分任务仍退步；proxy、路径或真实 outcome 失配时回原浮点 policy/固定精度与可信 controller，不把更快动作输出批准为物理安全。<!-- source-family:SF-2026-ARXIV-2603-07904 -->

阶段差异也可以只参与离线校准，部署始终使用一份静态bit map，而不要求每步切kernel。先冻结全精度policy的动作目标与参考统计，在视觉、projector、语言和动作边界量候选量化造成的目标相关漂移，再同时考虑全轨迹平均与进度分箱中较差阶段，为各层选择位宽；[受限联合校准分支](https://arxiv.org/html/2606.19565v1#S3)改变的是artifact制备，不是在线phase识别。Gradient与归一化证据只是该参考/校准人口的proxy，局部候选分数相加不保证完整组合误差可加，最坏bin目标也不是闭环最坏风险上界。应保存参考policy、目标token、四边界统计、轨迹/分箱、候选位宽与两个预算口径，再验真实artifact与kernel；WbAb的b² BitOps模型不能套到weight-only或不支持的路径。局部联合设置仍可低于浮点，过强阶段权重也会退步；所有候选前后向、统计/求解、layout与闭环回归均计费。校准、阶段覆盖或可执行路径不足时，保代表性global校准、固定较高精度与可信controller，不由更细证据名词、平均低bit或局部倍率批准安全和服务SLO。<!-- source-family:SF-2026-ARXIV-2606-19565 -->

精度配置还可以直接由闭环task probes选择，而不是先把局部误差相加。一个[受限逐组搜索分支](https://arxiv.org/html/2610.38661v1#S3)在当前完整配置下尝试降低一个组件的weight/activation精度；其他组改变后，旧reject重新eligible，故不能把一次单组敏感性排序当作最终组合证书。每candidate最多三批短episode的Wilson读数只指导本次选择，最终另用独立初态与full horizon验收；反复查看和多candidate选择不自动获得全局错误率控制或全局最优。参数加权activation位数不是实际resident memory，RTN/fakequant也不等integer kernel已提速；有限SIMPLER条件可输uniform，FR3上π0.5的6/6到0/6反侧尤其不允许把sim可行直接转成real发布。600–970个sim episodes、搜索/重评、全部full-horizon与实机验收都付费，无可用sim时本方法不成立。Task支持、模型/环境或kernel改变时，保原浮点/固定较高精度与可信controller，由真实artifact、执行路径和目标policy重新验收，不让名义bit或局部confidence下界接管物理安全。<!-- source-family:SF-2026-ARXIV-2610-38661 -->

### 条件分布之外，变换与格式也必须共同决定

上面的条件化修正保留共享权重、增加分布身份；另一组选择不在请求之间切换分支，而在制备时改变数值坐标。两者都要回答同一个问题：实数域可逆的变换，经过有限网格舍入后还保留什么？先区分重构目标，再把变换、格式及实际消费者一起导出。

### Quantization Transform 与 Number Format 必须共同选型

旋转、缩放或其他 transform 的排序并不独立于量化格式：variable-bit allocation、group shared scale 和数值编码会改变 transform 要优化的误差形状，甚至反转原先更优的选择。编译器因此不能先固定 transform 再替换 format；它要把校准数据、grouping、bit allocation、kernel 支持和质量目标编成同一个 plan，并为超出校准分布的层保留回退。
<!-- source-family: arxiv:2608.25188v1; semantic-body-binding: quantization-transform-format-joint-plan -->

### 离线权重重建是量化的一条条件分支

直接舍入把每个权重独立映射到低比特网格，简单且容易复现；当层间误差累积成为主要约束时，可用生成式或迭代式重建在离线阶段联合选择 rounding。它不改变运行时格式，却把成本移动到校准、层选择与离线搜索，并可能过拟合重建分布。采用前必须在同一 runtime format 下同时验收离线成本、目标任务质量和未重建层的回退路径。
<!-- source-family: arxiv:2608.11045v1; semantic-body-binding: offline-generative-weight-reconstruction-quantization-branch -->

在固定group网格中，整数symbol与scale也不必各自只定一次：若用校准输入的完整行Hessian衡量输出误差，不同group的scale会经off-diagonal项耦合，单组换symbol就可能改变其它组的最佳scale。[JointQ的受限分支](https://arxiv.org/html/2611.20384v1#S3)因此交替做局部整数查询与联合scale重求；active group的线性解还依赖正定条件，局部查询只优化受影响group的best-response代理，不保证完整消元目标的全局最优。Damping/正则与原目标下降检查分别决定何时收候选，正则改变重建目标也不能替真实任务签字。格式兼容没有消除校准、FP64搜索和重试费；warm-start、调参与搜索共同变化又限制收益归因。全部Hessian采集、局部/联合求解、调参和独立质量/执行回归均计费；矩阵退化、搜索费用或净质量失配时，保原GPTQ/独立舍入、较高精度与已验产物，不从更低局部重建误差批准准确率、通用最优或服务加速。<!-- source-family:SF-2026-ARXIV-2611-20384 -->

缺少校准输入时，也可只从weights学习量化前的可逆变换，以重构误差作代理；单矩阵保留结构化逆变换在运行时支付，而计算图中允许相消的成对变换可并入两份weights。[CafeQ的受限分支](https://arxiv.org/html/2511.19705v1#S3)还交替舍入两矩阵，以对方已量化结果补偿乘积误差，因而单矩阵误差、矩阵乘积误差与真实任务损失是三种目标。可逆代数不使低位舍入无损，输入分布及非线性仍会放大代理失配；RoPE通常不与任意变换交换，不能把VO上的成对消去直接搬到QK。Gemma2有限W3/W4评价也不证明任意模型或原生kernel收益。变换训练、矩阵求逆/补偿、metadata和在线逆变换及完整质量/执行回归均付费；代理、图结构或净预算失配时，保代表性activation校准、独立舍入、较高精度与已验kernel，不以免读校准集批准免验证。<!-- source-family:SF-2025-ARXIV-2511-19705 -->

重建参数还可被执行侧复用：同时优化 row 和 column 尺度以减少 weight MSE，再将 column 尺度的逆应用到 activation、row 尺度并入输出/格式 scale，就得到一条不读校准 activation 的 W+A 分支。这里的 weight 目标只是代理，不自动最小化 joint 量化误差；尺度需投影到目标格式支持集，求解器的坐标 stationarity 也不是全局最优。[DualQuant 的有限 Llama/Qwen 对照与单 4090 packed INT4 路径](https://arxiv.org/html/2610.13767v1)支持该分工，不把 MX/NV fake-quant 分数变成 native 速度证明。重建、scale 保存及 activation quant 有费；weight/activation 相关失配、格式或任务回归时，代表性校准与高精度回退继续成立。<!-- source-family:SF-2026-ARXIV-2610-13767 -->

双轴scale还须说明优化的究竟是误差还是幅度均衡：反复缩放行列标准差、降低其失衡比，可以改变低位网格的分辨率分配，却不等于直接最小化weight MSE，更不由此最小化未知输入协方差加权的输出误差。[一个受限归一分支](https://arxiv.org/html/2509.22944v1#S2)还提示组合次序的约束：若要叠加activation-aware的重要性缩放，应先完成幅度归一，再加入这份重要性；反过来继续归一，可能抵消刚加入的权重。目标、累计scale、归一轴和消费者中的乘法顺序因此应一同保存，不能把两种变换都称为“平滑”后任意交换。标准差退化或累计规则未闭时，不照抄为通用可执行配方；完整迭代、auxscale精度、可选校准与质量/执行回归仍付费。代理、次序或总预算不合时，保留原RTN、代表性校准或更高精度，不由更均匀权重批准答案无损、收敛或净加速。

<!-- source-family:SF-2025-ARXIV-2509-22944 -->

### Microscaling Format 也有阶段身份

固定一种低比特格式便于 kernel 与 artifact 管理，但训练和 direct-cast inference 对 exponent range 与 mantissa precision 的压力并不相同。可切换模式的 microscaling block 让同一量化家族在训练阶段保留更细尾数、在推理阶段扩大动态范围；因此执行计划必须把 block size、shared scale、mode、目标硬件和转换阶段共同写入 format identity。收益是减少重复校准路径，代价是 kernel 分支、验证矩阵与跨设备可移植性变复杂；模式判断错误会把局部溢出或舍入误差扩散到整块。硬件不支持该布局或 workload 分布稳定时，单一格式仍是更可审计的选择。当前证据只覆盖作者披露的格式与任务，不能外推为任意模型上的通用精度收益。

<!-- source-family:SF-2026-ARXIV-2605-24391 -->

固定输入格式也不等乘积和累加格式已经固定。在 weight-stationary 阵列中，一行接收前级 partial sum、加入本行乘积，再把结果送给下一行；可保持共同乘积格式，却沿这条有序路径逐步增加累加尾数。shared operand scale 又会同时改变乘积幅度与输入量化误差，不能只按低位 operand 的名称推导内部字长。[MIAO 的受限设计](https://arxiv.org/html/2611.19722v1#S3)把这些选择联合交给候选数值评价与硬件成本估计，tile 间仍保 BF16，并非整网都以同一低精度累加。较宽阶段增加面积与供数费用，较低 scale 又可能增加下溢；在单调精度序及有限分组中排除更便宜候选的证书，只对该搜索空间与实际质量门槛成立，不是所有数值组合的全局最优。搜索、校准、格式转换和完整模型回归均须计费；原工作中的综合/成本模型不作实芯净速，质量、数值或总预算不合时保原累加格式、较高精度和已验 kernel。<!-- source-family:SF-2026-ARXIV-2611-19722 -->

### Block Scale 也是可搜索的执行状态

BFP/NVFP4 常用 block max 直接确定 scale，成本低且确定，但 outlier 会让多数值浪费量化区间。ScaleSearch 把 scale 从
固定 heuristic 变成受误差与执行约束限制的候选搜索；搜索器只提出 scale，真实 kernel 的数值回归、模型质量和 latency
测试才拥有 artifact commit。收益是更好利用低精度范围，代价是校准搜索、硬件/格式耦合和额外发布矩阵。未命中受测
分布、kernel 不支持或回归失败时，应回退 max scale、更高精度或已有量化路径；论文只覆盖特定模型、PTQ 与 NVFP4 设置。

<!-- source-family:SF-2026-ARXIV-2605-12464 -->

候选搜索也可以限制为同一格式中的两种 scale，而不增加一种数据类型：对一个 NVFP4 block，分别以最大绝对值除以六、除以四生成候选，经过实际 scale 舍入、cast 和 dequant 后比较重构 MSE，保留误差较小者。选择结果仍写成既有 codes 与 scale，不必另存选择 bit；两者改变原幅值上的可表示网格，除以四可更好表示部分接近最大值的数，却可能增加其它幅值的误差，不能称为小值普遍更细。只有包含原候选、同输入且同实际转换时，局部 MSE 才有不差该候选的保证；它不是后续网络 loss、训练收敛或任务质量的保证。<!-- source-family:SF-2025-ARXIV-2512-02010 -->

[FourOverSix 的受限对照](https://arxiv.org/html/2512.02010v1#S3)还显示，量化器必须与产物形成过程一起选择：在优化中使用新层，与事后仅替换 GPTQ 已量化层，不是同一实验，后者仍可明显反退。NVFP4 的 scale 间隔也不让这个一又二分之一倍选择直接迁移到 E8M0 格式；两次 cast/重构与误差选择、在线 activation、校准/PTQ 或训练、metadata 和真实模型回归均计费。小模型混合精度训练与 quantizer kernel 的局部开销，不能认证完整大模型净速或全矩阵四位。格式、优化 consumer、质量或总预算不合时，保原 max-scale、重新执行匹配 PTQ 或较高精度，不由较低 block MSE 批准已量化产物可无损热换。

处理block outlier还可以保持shared scale，只改变最大幅值元素的编码角色：记录它在block中的索引，将其原本可由shared scale推知的私有exponent位用于更多mantissa，其余元素仍按原格式解释。[MX+的受限设计](https://arxiv.org/html/2510.14557v1#S4)因此需要额外索引与小值边界约定，不能把所有元素同宽称为总metadata不变；原生MX指令也不会自动理解这个扩展。软件可以先转换到较高精度，或用额外修正乘加补最大元素，硬件专用支持则是另一实现分支。转换、寄存器交换与额外计算在prefill和decode的代价不同，aggregate GEMM计时不等完整服务时延；格式/索引、质量或执行预算不合时，保留标准MX、较高精度或原kernel，不由更低量化误差批准无损或免费部署。

<!-- source-family:SF-2025-ARXIV-2510-14557 -->

### Block Scale 的格式选择也是执行 Artifact

microscaled FP4 为每组固定一张 grid，接口简单但可能浪费局部分布适配空间。允许多 grid 时，quantizer 为每组提出格式，artifact 必须保存 grid/scale identity，runtime 与 kernel 负责忠实解码，质量和端到端性能 gate 才能批准发布。更低量化误差换来 metadata、搜索与 backend coupling；选择错误或 kernel 不支持时，理论收益不会变成速度。系统应能回退单一 NVFP4/MXFP4、较高精度或静态 max-scale，并分别验收模型质量与 latency。exact-v1 只覆盖作者模型、group size 和硬件实现，不证明多 grid 总优于单 grid。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12327 -->

格式 identity 还必须包含分组轴与增长阶段。K 沿每个 token 的 channel 分组，V 沿每个 channel 的 sequence 分组时，后者的新 token 可能尚未凑满尾组，不能把临时共享 exponent 当作已经提交的 cache。一条 BFP 执行分支暂存这个残组，每轮加入新值后作临时转换供 attention 使用，组满后才作最终转换并提交到 V cache；converter 因而要匹配输出次序与 group 完成状态。由此得到的工程合同是区分临时与已提交组，不能让动态 scale 静默改变已提交组的数值身份，而不是宣称作者已验证所有 cache 生命周期。这用残组缓冲、重复转换与格式/PE 协同换低精度执行，不等于把所有 KV 简单 cast 成固定 bit；长上下文质量退步或目标 kernel 不支持时，保留更高精度 cache。作者硬件收益来自综合、时序/功耗与 cycle 模拟，不提供实芯片 Decode 或生产 SLO 证据。[必要格式、转换与评价边界](https://arxiv.org/html/2602.04595v1)。<!-- source-family:SF-2026-ARXIV-2602-04595 -->

### 量化算法必须区分“选择误差度量”与“忠实执行更新轨迹”

二阶量化常把重点放在 Hessian 或左右 basis 怎样近似误差，却容易把随后 rounding sweep 当成无关实现细节。若矩阵更新彼此依赖，遍历顺序本身就是算法语义；并行化只有在能证明与既定 fixed-order trajectory 等价时，才是安全的 execution-plan 变换。

看一个能精确说明「谁等谁」的例子。[GPTQ-2D 的图 1 与算法 3](https://arxiv.org/html/2607.27042v1)讨论固定左右两组非奇异基底的双侧量化，展平后相当于一份 Kronecker 结构的二次度量。舍入一个元素会把误差反馈到尚未处理的元素。由于两侧反馈的三角结构，位置 (i,j) 只可能收到行号不大于 i、列号不大于 j 的其他位置传来的误差。

在 2×2 矩阵里，先处理 (1,1)。接着 (1,2) 和 (2,1) 都可能等它，却谁也不等谁：前者的列号更大，后者的行号更大。两份反馈都到齐，才轮到 (2,2)。推广到任意矩阵，行列号之和相同的不同位置互不依赖，故可沿反对角线一批批推进。在精确算术、舍入同分规则固定时，改变的是合法执行顺序，不改变原贪心舍入的结果，也没把它变成求全局最优的算法。

**并行轮数和总工作量是两笔账。** n×n 矩阵有 2n−1 批，但若每舍入一项仍更新整片后继区域，工作量仍可达四次方。算法 3 把反馈沿行、列分开传递并复用中间结果，每个位置只需 O(n) 工作，n² 个位置合计 O(n³)。这个结论不负责估计左右基底，也没有给出模型质量、GPU 内核或端到端延迟的证据；临时状态、数值顺序和硬件映射仍可能吞掉理论收益。因此要将误差度量、舍入顺序、实际算术和内核测试分别记入执行计划，缺少端到端验证时回退到参考量化路径。

<!-- source-family:SF-2026-ARXIV-2607-27042 -->

不过，即使舍入顺序相同，也要先问**输入 Hessian 的校准前向是否相同**。对 GPTQ，校准激活参与构造层内误差度量；运行时为不同形状选择的 kernel 若给出略有不同的激活，随后离散的量化选择可以把差别固化进 packed weights。此时改变的不是请求上线后的临时舍入误差，而是所有请求共用的权重制品。[校准执行的受限对照](https://arxiv.org/html/2612.26652v1#S4)中，同一 Llama 3.1 8B W4A16 配方在 H20 的默认 SDPA 路径可重复构建出不同权重；在作者的固定样本中，即使各构建可复验，长度选择相对默认与仅 Flash 路径的优劣也不稳定，不能据此规定一个通用校准长度。

比较候选时，构建方除了保存模型、样本、顺序、算法与舍入条件，还应绑定校准后端和 dispatch 设置，并重复构建核对逐张量 hash。Hash 只识别制品是否一致，不代表长上下文任务质量；仍用冻结的任务样本做配对回归，不事后挑 checkpoint。确定性路径和重复构建也要付费；若无法稳定重建且下游差异接近发布门槛，应保留上次已验收制品或参考构建路径，不让一个短/低成本代理单独签字。<!-- source-family:SF-2026-ARXIV-2612-26652 -->

### MoE Quantization 必须把 Router 放进全局误差预算

逐层独立选择 bit width，在 dense network 中可用局部 reconstruction error 近似质量损失；MoE 中 quantization 还会扰动 router logits，使 expert selection 和通信路径发生离散变化。Execution-plan builder 因而要联合记录 expert bit allocation、global error budget、router calibration set 与 placement revision，局部 kernel 只能报告误差和成本，不能独自提交最终量化计划。

全局优化获得更低显存或带宽占用，代价是求解、校准和部署矩阵更复杂，且路由漂移可能放大少数 expert 的误差；模型较小或 router 对扰动不敏感时，统一量化仍更简单。arXiv:2605.23078v1 的方法与实验只支持其 MoE、量化配置与评估条件，不证明同一 bit allocation 在其他模型、硬件或 SLO 下最优。

<!-- source-family:SF-2026-ARXIV-2605-23078 -->

固定目标位宽后，校准还可以显式约束路由，而不只匹配block输出。[一条受限PTQ分支](https://arxiv.org/html/2606.05688v1#S3)以原精度router排序作参照：既匹配原选top-k的logits及敏感score，又分别约束选中者的相邻次序和第k名与邻近未选者的差。这些项改变离线量化参数的优化目标，不是部署时强制沿用原routes；只保护有限边界也不保证所有expert选择不变。Reference checkpoint、score形式、k/边界范围、loss权重与校准人口应随artifact保存，不能把“量化后数值接近”当作计算路径未变。

这些目标之间仍可能竞争：受测消融中，再加结构项也会让某一配置的perplexity反退，route集合更近不证明路由权重、输出、安全或净延迟等价。量化计算误差和route介导误差仍需分别诊断，任务读出与完整执行另验；不能把两个模型的4bit对照外推尚未测的更低位宽。参考前向、router统计/排序、优化选点、packing和质量回归均付费；移除离线loss不增加运行图节点，也不等已经测得同能耗或服务SLO。目标冲突、校准分布漂移或质量不合时，保普通reconstruction PTQ、较高精度与原router，不由更高route agreement签发部署资格。<!-- source-family:SF-2026-ARXIV-2606-05688 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-09281:start -->
逐 expert、逐矩阵做低秩量化最容易归因；当 expert 数量扩大后，相同子空间、量化 metadata 和大量小 kernel 会重复出现。二维 tiling 分支先按 activation 统计把 experts 聚成可共享的 input/output subspace，再由 fused sparse kernel 一次完成投影、routing-weighted accumulation 与 reconstruction。Calibration 只提出 cluster、tile 和 rank，execution-plan owner 绑定 router、layout、precision 与 kernel revision 后才提交。

共享子空间减少 metadata 和 launch，却会引入 cluster 错配、tile/rank 选择错误、expert 间误差耦合与硬件专用 fusion。现有结果只支持作者披露的 MoE、GPU、模型和 evaluator，不能外推到其他 shape、SLO 或生产负载。Experts 差异大、路由漂移或目标硬件缺少 fused path 时，应回退逐 expert 量化或未量化 expert。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-09281:end -->

Router 不仅是量化误差的受检对象，也可以在已经选好 expert 后，决定哪些 expert 值得搬额外精度。常驻权重或路由接近均匀时，统一精度容易验收；在按需搬运的低位 MoE 中，可以为每个 expert 预先存一份量化残差的低秩因子，运行时只对当前路由权重较高的一部分加载并加回残差，其余仍执行低位底座。这里改变的是已选 expert 的表示与加载，不是改派 token，也不是还原原精度权重。[受限残差对照](https://arxiv.org/html/2512.17073v1#S4.SS4)中，所测路由较平坦的模型多补几位时恢复更明显，不能由单一阈值或 rank 跨模型外推；额外传输、解包、重构和质量回归都要算。批内 token 的补偿集合不一致、链路或质量收益不足时，保原固定精度、保守的静态补偿或完整专家路径。

### MoE 量化损伤要拆成 Compute Error 与 Routing Mediator

两个专家的门控分数接近，意味着小扰动可能让它们换位。若二者在该输入上的输出相同且混合权重不变，换位本身就没有损失；若输出相距很远，连变化是好是坏也要看目标。只统计翻转率，无法决定精度预算该给门控、专家还是上游缓存。

[一组四路对照](https://arxiv.org/html/2608.11212v1#S3)在固定前缀和下一词标签下测负对数似然 `L`。参考运行记为 A；量化 KV 但强制沿用 A 的专家集合及原混合权重记为 B；量化 KV 并让门控自行选择记为 C；最后让参考计算改走 C 的路由，记为 D。于是总损伤 `L(C)−L(A)` 可拆成固定参考路由的 `L(B)−L(A)` 和量化环境中放开路由的 `L(C)−L(B)`。比较后者与 `L(D)−L(A)`，就能检查同一次换路由在两种计算环境里是否代价相同。钉住参考路由要另跑参考计算，这是诊断用的干预，不是免费的线上修复。

该文主对照的门控保留 BF16，扰动来自上游 KV 的模拟量化；真实 INT4 实验中路由贡献比例的置信区间仍跨过零。因而不能凭模拟结果断定生产损伤有固定份额来自路由。应对目标内核和负载重跑这几路，只有恢复原路由确实挽回损失，才值得进一步比较路由保护与提高上游精度的代价。
<!-- source-family: arxiv:2608.11212v1; semantic-body-binding: moe-quantization-routing-mediated-error -->

### Reasoning Quantization 要验收 Commitment，而不只是 Token Cost

weight-only 低比特量化可以降低 memory traffic，在短输出、非推理任务中仍是成熟基线；reasoning workload 会把小的
数值误差累积为 loop、迟迟不提交答案或在中间正确后最终改错。量化 release identity 因而需要联合 precision、
generation budget、termination parser、first-answer/commit gap、hit-limit 与 loop rate，并把 per-token throughput 与
end-to-end completion 分开。低比特路径只拥有快速 proposal，release gate 根据任务 regime 选择继续、阶段性切回高精度，
或完全使用 reference plan。

这种 phase-selective fallback 用双执行路径、切换状态与更大的测试矩阵换取对关键 commitment 的保护；loop detector 和
parseable-answer heuristic 本身会漂移。作者实验绑定特定 Qwen reasoning models、GPTQ-style W4/W2 路径与固定预算，
不证明任意模型的安全 bit-width，也不覆盖 production batching/tail。无法校准时保留较高精度或 full-precision plan。

<!-- source-family:SF-2026-ARXIV-2606-02011 -->

低比特推理还可以先改变采样 proposal，而不立即重训或切换高精度：同一种 symbolic token 的绝对熵会随所在推理段变化，可用双换行等显式边界提出段落，再用已生成 token 的统计估计当前段的典型熵。段初用近期窗口、积累足够样本后改用本段均值；高不确定段改用段内相对阈值，较确定段沿用已校准的全局阈值；各分支都只对阈值下的 token 降温，其余位置保留较高温度。边界只是格式代理，阈值与温度须绑定模型和校准人口；更低熵不等于更正确，改采样也不恢复原 BF16 分布。

采样质量与低位执行还需各自验收。小批 Decode 可以读取真实 NVFP4 编码，在寄存器解包、反量化后用 CUDA-core 的半精度 FMA，并通过同一 CTA 内复用权重服务多个 token；大批或 Prefill 再回 Tensor Core。两路可以共用存储格式，却不是同一种算术指令，也不由“四位”名称保证任意 shape 加速；权重/activation 的 scale、解包、kernel dispatch 与 KV 精度都须随执行 identity 保存。

[受限 ReSET 对照](https://arxiv.org/html/2606.13233v1#S6)只支持所测 reasoning 模型、NVFP4 W4A4/BF16 KV 与单 B200 小批路径，部分任务仍低于原量化基线；约两倍 Decode 收益不签生产 SLO。其校准披露也不足以批准零调参迁移。全词表熵、边界统计、解包/反量化、采样和完整回答均付费；格式、任务分布或批量改变后应重新核质量与实际延迟，必要时保原采样、更高精度或成熟 Tensor-Core 路径，不让低 PPL 或局部 kernel 倍率替发布门签字。
<!-- source-family:SF-2026-ARXIV-2606-13233 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-15682:start -->
#### W/A/KV 联合量化必须保护关键 Reasoning Commitment

统一 W4A4KV4 可以显著缩小权重、activation 与 KV 的执行 footprint，但 reasoning failure 往往集中在少数低熵 symbolic commitment，平均困惑度或最终准确率会掩盖这些不可恢复转折。Quantization plan 因而需要把 trace-aligned QAT、对关键 commitment 的 selective entropy objective 与 RoPE-consistent KV calibration 放入同一 artifact，并在校准分布、kernel layout 和 Decode 路径上联合验收；QAT 负责提出低比特参数，release gate 才决定是否替换高精度路径。

这种联合计划用训练与校准成本换取更完整的 W/A/KV 压缩，却依赖可识别的 reasoning trace 和任务分布；错误的关键步骤标签会把优化预算投向无关位置。作者结果不证明 4-bit 组合对任意模型、语言或长上下文都保持 full-precision 语义，证据不足时应保留 weight-only、较高 KV 精度或完整高精度 fallback。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-15682:end -->

### Quantization Correctness 不能只看 Accuracy

模型量化保持 aggregate accuracy 时，通常被视为语义等价；对会给出 counterfactual recourse 的系统，同一个建议在 full-precision 模型上有效，却可能在 quantized decision boundary 上失效。执行计划验收因此应加入 Validity Drop 与 minimal Recourse Cost Gap 等 task-specific invariants，而不是只测输出一致率。

这些指标揭示决策边界漂移，却依赖可计算的 recourse oracle，作者在表格分类任务上的结果不能外推到 LLM serving。若产品不提供 recourse，可继续使用常规质量切片；一旦输出会驱动可行动建议，就必须在目标 dtype/kernel 上重验，失败时提高精度或回退原 engine。

<!-- source-family:SF-2026-ARXIV-2605-17160 -->

### 量化发布必须按语言与任务切片

总体平均质量相近，仍可能掩盖某些语言、文字体系或 tool/safety decision family 的非对称退化。量化 artifact 的身份应同时绑定模型、位宽、校准集和执行格式，并以语言、typology 与任务切片设置 release gate；切片样本不足时标记未知，而不是用总均值放行。更细评测增加成本，但能把格式收益与不可接受的局部行为翻转分开。
<!-- source-family: arxiv:2608.09941v1; semantic-body-binding: quantization-release-by-language-and-task-slice -->

### 通用 Module Replacement 与专用 Structural Fusion

量化 runtime 有两种典型接入路径。

第一种尽量保留原模型 graph，只把目标 linear modules 替换为 quantized implementations。它容易接入新架构，也更容易与 scheduler、LoRA、offload 或 graph compiler 组合。

第二种针对模型结构改写 graph，例如合并 Q/K/V projections，把 normalization、RoPE 和 projection 交给一个 fused operator。它减少 launch 和 HBM round trips，却要求 artifact 明确参数 concat/split、operator semantics 和 kernel capability；新架构不能只靠扫描 module names 自动获得这些变换。

两者的基本权衡是：

```text
generic module replacement
  lower integration cost + stronger composability
  but more launches / unfused traffic

architecture-specific fusion
  lower execution overhead
  but higher build, validation and support-matrix cost
```

SVDQuant / Nunchaku 是这条边界的一个外部案例，而不是 TensorRT-LLM feature comparison。SVDQuant 把难量化的 outliers 放入高精度 low-rank branch，让 4-bit branch 处理 residual；Nunchaku 再把修正分支与低精度 path 融合，避免额外 activation movement。Nunchaku Lite 选择通用 module replacement 以进入 Diffusers，而原始 Nunchaku 的模型专用 fused paths 能获得更深优化。

这个案例说明 TensorRT-LLM 章节中的长期问题：执行计划必须共同决定 precision、graph rewrite、kernel 和 hardware mapping。硬件提供 FP4/FP8 能力，不等于业务模型自动可用；软件栈必须把模型转换、执行和质量验证串起来。

#### 低秩分支先结算中间量，再分配 Rank

若原映射为 `Y=XW`，近似权重写成 `UV`，其中 `X` 为 `M×K`、`U` 为 `K×r`、`V` 为 `r×N`，则执行变为 `Z=XU`、`Y≈ZV`。参数由 `KN` 变为 `Kr+rN` 只说明存储机会；`Z` 的 `M×r` 寿命、两次乘法的形状及读写，才决定能否兑现。量化主体再加低秩修正时，还要把两路的格式、尺度和合并点一起计入。下面先解释中间量复用，再讨论在同一 bytes 预算下选择和编码修正。

仍取前面的 `M=4, K=8, N=4`，令 `r=2`，且所有值同宽。纯低秩替换只存 `8×2+2×4=24` 个参数，比原来少 8 个；但若把 `Z` 写回再读，共多传 `2×4×2=16` 个元素。假设两种方案各把权重从片外读一次，`Z` 也确实往返片外，其他读写相同，则这部分流量反而多 8 个元素。换成一行 Decode，`Z` 往返只有 4 个元素，账面又能省 4 个。若是另加修正支路而非替换原权重，主干也要读，不能再从这 24 个参数里扣除整份原矩阵。

串联低秩计算`XUV`还有不同的融合约束：顺序执行会把`XU`写回再读，按每个输出列块独立融合又会重复计算同一中间量。一条software-managed SRAM分支先缓存完整的`B_M×r`中间row-strip，再跨输出列块复用；利用`(XU)^T=U^T X^T`安排stationary/moving操作数，使中间结果直接满足下一matmul的消费布局。rank对齐硬件tile，输出是否转置则由下一consumer决定，因而rank、strip大小、布局与kernel必须共同进入artifact，而不能只按参数省量选rank。

[NeuronMM的受限Trainium对照](https://arxiv.org/html/2510.25977v1#S4)中，更大的strip会因SBUF容量spill而反退，边界DMA transpose仍有带宽代价；两个MLP stages之间也仍写HBM，不能把局部`XUV`融合称整层无中间访存。单NeuronCore与特定shape结果不认证多核Serving，SVD与LoRA后的任务质量亦非无损；分解/校准、恢复训练、factor驻留、所有转置和完整请求费用均须计入。容量、质量或consumer布局不合时，保留较小strip、顺序低秩或原dense kernel，不由更少FLOPs、单核利用率和含输入token的吞吐口径批准净decode加速。<!-- source-family:SF-2025-ARXIV-2510-25977 -->

压缩因子的执行预算也可先由共同输入来组织，而不把每个projection独立分解：将Q/K/V或FFN gate/up沿输出stack后SVD，共用输入因子A、各自保重构B；再对A选择可逆列块A1，把BAx重写为(BA1)(x1+A1⁻¹A2x2)，让该块的乘法成为identity读取/相加。[SkipCat的受限分支](https://arxiv.org/html/2512.13494v1#S3)因此可在同一core-weight预算保更高rank，不是删掉真实输入或对原W无损；等价只相对已经近似的BA，FFN非线性后不同输入的矩阵不能强行共享。应共同保存stack/split、whitening校准、列permutation与输入gather、可逆块/solve和因子版本，分验重构、原任务与真正执行。病态块会放大中间值，BF16不overflow仍可灾难退化，重排改善条件亦不认证所有精度；再量化还须另验Hadamard/scaling。权重传输报价的压缩率不等全模型HBM/实际PCIe流量，参数/FLOPs少也不省排列、中间与launch。原无再训练质量仍低dense，可选LoRA另付费，极端压缩的快点不与轻压缩质量拼同SLO。全部校准/SVD/选列/solve、排列/双GEMM与可选量化或恢复训练、offload和独立任务/请求回归均费；数值、共同输入或净收益不足时，保独立低秩、较低压缩/更高精度与原dense kernel，不由更高rank、实数恒等式或局部TTFT批准无损模型与免费卸载加速。<!-- source-family:SF-2025-ARXIV-2512-13494 -->

#### 修正预算要同时绑定 Rank、位宽与校准顺序

低比特 residual 加高精度 low-rank 修正时，每层固定相同 rank 是容易构建和复现的基线；若各矩阵的量化误差谱不同，也可在离线校准中逐次做 rank-1 Gaussian sketch/deflation，以激活缩放后的量化残差最大幅度作为代理，并按下降斜率或共同 bytes 预算停止。预算同时计低比特主体与高精度修正，不能只数 rank；amax 也不是任务误差或全局最优分配证明。另一个交替步骤先由当前量化残差重估低秩分支，再对扣除修正后的权重重新校准 clipping/量化，保存校准 activation L2 较好的组合。两者共同改变产物，不能把收益全归于灵活 rank。<!-- source-family:SF-2026-ARXIV-2601-05684 -->

当备选的不只是 residual 修正的 rank，而是整层权重表示的 rank 与两个因子的位宽，可以先为每层保留存储与重构误差互不支配的组合，再在共同权重预算内为每层各选一种。[MLoRQ §4 与附录 I](https://arxiv.org/html/2507.09616v1#S4)使用单层扰动得到的信号噪声比作跨层选择代理，部分候选用插值；在 DeiT-B 近似同一权重预算下将联合搜索与分步压缩比较，较小模型的部分对照也可收益很小。代理分数之和不是多层同时压缩后的任务误差。构建时应保留层候选、预算单位、选入的表示和校准集，再按实际打包、累加和 kernel 支持验收；权重账不能代替峰值显存、workspace 或运行时延迟。搜索或执行不合时，仍可用固定格式、较保守配置与单独校准。<!-- source-family:SF-2025-ARXIV-2507-09616 -->

[有限 OPT/Llama 的离线对照](https://arxiv.org/html/2601.05684v1)中，灵活分配可在相近 perplexity 下减少平均修正 rank/总 bytes，但交替校准也有 perplexity 反退；它不是输入相关的在线 rank router。校准样本、sketch/停止阈值与每矩阵 rank 元数据新增构建成本；未融合修正分支还要付额外 kernel/activation 代价，所测融合 AutoGPTQ 路径仍有约4–6%推理延迟增量，不能把离线量化耗时降低当作免费 serving 加速。质量、预算或匹配 kernel 不满足时，固定 rank、原量化产物与较高精度路径仍合理，部署前继续验收完整执行计划。

量化后再拟合补偿并非唯一构建顺序：固定输入子空间L后，可把校准特征增为[X,XL]，在同一次GPTQ式顺序舍入中只量化原权重坐标，保留后面的全精度R吸收误差，最终执行Q+LR。[联合构造的受限结果](https://arxiv.org/html/2606.01412v1#S4.SS2)不等先量化再追加同rank修正；增广特征线性相关还会使Hessian奇异，正则与数值分解必须同产物记录。后续若要让交替目标不增，须固定同一量化grid、逐坐标精确更新并与最优低秩子问题共用同一surrogate；重选grid、近似分解、有限精度或再量化factors不自动继承该保证。它只约束校准层重构，infinite-grid谱界也不直接批准低bit、下游质量或全局最优；部分任务仍反退。统计/分解、每轮搜索及两路权重与执行费用都计入，数值、质量或consumer不合时保留独立PTQ后补偿、固定已校产物与较高精度路径。<!-- source-family:SF-2026-ARXIV-2606-01412 -->

低秩修正自身也可以量化，而不固定为高精度补丁。先优化一个低秩位移，使量化器在移动后的权重上留下更可补偿的残差，再将量化主体与反向低秩支路共同部署；[LoRaQ 的有限扩散模型对照](https://arxiv.org/html/2604.18117v1)进一步用较低 factor bits 换更大 rank。这里优化的是量化残差，不只是对原权重做最佳低秩近似；网格内残差支路可给梯度，也不使离散量化边界成为光滑全局目标。主体、两个 factors、其各自 scale/packing、中间 activation 与真正 GEMM 必须同账，名义 rank×bits 相等不保证实际 bytes 相等，主对照的低秩 activation 仍用 FP16，不能称全链 sub-16。一次 SVD、残差与旋转优化、activation 平滑校准和两路计算仍付费；部分相似度指标退步或没有匹配 kernel 时，保留高精度低秩修正、固定 rank 与原量化路径，不从硬件峰值倍数推导端到端提速。<!-- source-family:SF-2026-ARXIV-2604-18117 -->

#### 修正的存储编码与计算重叠分别验收

修正分支还可以用显式bit-packed符号向量和每项系数表示多个rank-one项，把扣除修正后的权重再量化为NVFP4。相对BF16 factors，同样的factor-bit预算能保留更多项，但BF16系数、FP8 block scales和未量化算子仍须计费，不能称整支路或整模型缩小16倍。符号内积与输出展开可用加减，系数缩放仍有乘法；贪心signed peeling与固定signs后的系数拟合只控制局部Frobenius代理，有限迭代、正则化与BF16部署不继承精确全局最优，更不认证PPL或下游质量。

[受限二值修正执行](https://arxiv.org/html/2610.32243v1)利用小batch FP4 GEMM未占满的SM：部分CTA运行Tensor Core主乘，其余CTA以CUDA cores计算修正中间量，GEMM的epilogue warps等待对应launch的epoch-tag结果，再展开并加入FP32累加器，最终写BF16。它以共享buffer、launch身份与等待换取少一次输出往返和额外launch，但依赖所有互等CTA可同时驻留、足够空闲资源与正确的发布/消费顺序；epoch标签本身不认证CUDA memory ordering、并发launch的buffer租约或任意grid无死锁。宽投影的tile数超过SM数时不能沿用该路径，batch×rank较大时修正也会先串行完成再做GEMM，单kernel不等计算仍被重叠隐藏。

作者B300的equal-rank控制中，同kernel的binary与BF16 rank32修正均约6.20μs，而未融合BF16路径约17.64μs；因此这里的关键是融合交接及同存储预算的rank容量，不能把bit格式本身称为算术更快。小batch受支持projection的修正仍比最快FP4-only多约6–11%，较大batch/rank、窄k/v或不支持的gate/up又会放大费用。模型PPL/任务对照有有限收益，也保留Llama准确率和部分KL反退；固定shape CUDA-graph kernel计时不等相同质量的全模型Decode或Serving SLO。校准平滑、sign搜索/系数重拟合、residual量化、buffer/epilogue同步和完整回归都付费；驻留、时序、质量或净费用不合时，保留高精度修正、成熟Tensor Core分支与原量化产物。<!-- source-family:SF-2026-ARXIV-2610-32243 -->

当低秩分支的中间激活也要降到低bit时，分解误差、分量量化误差和可执行数据流须一起选择，而不能只最小化实数SVD的残差能量。一条[双分量分支](https://arxiv.org/html/2606.01556v1#S4)保持全局坐标变换的正交资格，在低秩内部另学可逆坐标，以校准后的共同输出误差选择两分量；它们量化前代数等价，不保证量化后无损或任意非线性consumer都可吸收。第一段低bit GEMM产生的INT32中间值仍须在片上重估scale、重数量化并pack，才可被第二段消费，再与residual共同epilogue；省掉中间global traffic不等没有舍入或额外计算。校准优化、两分量/scales、packing和kernel适配全计费，部分任务仍弱于较简单PTQ，质量对照和速度对照也不能混用不同rank。没有匹配consumer、质量或完整请求净收益时，保留高精度低秩激活、固定分解与原量化执行，不由两路都叫4bit批准免费融合、无损或生产SLO。<!-- source-family:SF-2026-ARXIV-2606-01556 -->

#### 同格式补偿要说清扩展的是哪一个矩阵维度

同一误差也可拆成主值与残差后交给低位算术，但扩展 reduction 维、扩展 token 行和复制 Value 是三种不同数据流。它们分别增加权重、工作行或 attention 项，不能共用一个不带 shape 的补偿成本。

补偿分支也不一定要使用更高精度或低秩矩阵。在同格式矩阵乘可高效执行、少数激活通道主导量化误差时，另一分支先量化主激活，再把选中通道的激活残差量化成同一格式，并复制这些通道对应的权重列。这样把 reduction 维从 `K` 扩为 `K+S`，用一次同格式 GEMM 累加主路径与补偿路径；它补的是激活误差，不会自动消除权重量化误差。逻辑拼接仍须匹配真实 packing：主通道与补偿通道的交错布局、scale 和权重排列必须一致，不能直接交给任意支持 FP4 的 kernel。<!-- source-family:SF-2026-ARXIV-2601-07475 -->

这条分支把高精度修正的成本换成额外权重列、校准选择、在线 reorder 与残差量化；相对未补偿的同格式基线，内存与延迟也可能增加。有限 prefill 矩阵和模型质量对照不能授予 decode、并发或完整 Serving SLO；激活标量误差界也不是整网任务等价保证。分布、通道布局或硬件改变时应重新校准并验证质量；补偿不值得、packing 不兼容或质量回归时，未扩展的量化路径、已有高精度修正分支和 dense matmul 都仍是合理回退。

同格式残差还可以沿不同维度组织，不能把所有补偿都归为扩大的 reduction。Decode 的 token 行数很窄时，让原激活与其量化残差组成成对的输出行，共用同一份量化权重；交换矩阵朝向、匹配 packing 与 accumulator load 后，可让两行结果进入同一线程，在片上以 FP32 相加再写回。这里扩的是 `M`，而不是复制权重列并扩大 `K`；额外行只有落在未用 tile 位置或尚闲置的执行资源内，才可能低成本，行数增大后仍会增加 tiles 和执行 waves。<!-- source-family:SF-2026-ARXIV-2611-08713 -->

[该受限执行对照](https://arxiv.org/html/2611.08713v1#S5)在 Prefill 的较大 `M` 下改用固定组内通道数的 selective K 扩展，以额外权重行、残差量化和真实 MAC 换精度；两阶段可以共享 base weight，但选中列、独立 scale 与导出布局仍属于产物。片上 Fold 与独立写回再相加的同值对照支持的是数据流费用差，不是残差消除所有权重误差或任务质量无损。完整请求相对 plain FP4 仍可更慢，部分模型任务也会反退；应分别验 Prefill、Decode、任务质量与完整负载，未用容量或补偿净收益消失时，保留原 FP4、更高激活精度或未融合路径。

同格式补偿也可以作用于 attention 的 Value，而不一定另编码一份激活残差。多尺度视觉自回归中，粗尺度由较少 token 承担较大 attention 权重，Value 的舍入误差便可能被较大权重放大；一条[受限量化分支](https://arxiv.org/html/2606.16131v1#S3.SS2)为这些 Value 生成对称移位的副本，将相应 attention 权重等分，再用同一量化格式的乘积求和，以额外低位工作换更细的有效重构。副本阶数由平均 attention 与额外计算预算选择，不是提高所有 token 的位宽；有限码域的 clipping、attention 自身误差和完整生成质量仍须另验，不能把未饱和标量网格界当整网保证。校准阶段还可修正小样本 codebook 频率与模型预测边际的偏离，但边际匹配不认证条件轨迹，亦不改变上线采样规则。打分、复制/移位、额外累加及校准均计费；低位质量并非逐配置优于所有对照，8bit CPU 运行也不替4bit kernel验收。粗尺度误差不占主导、预算不足或净质量—执行失配时，保留未扩展的同格式路径、较高精度与成熟校准，而不从名义BOP增量批准加速。

<!-- source-family:SF-2026-ARXIV-2606-16131 -->

#### 静态子空间先验收，再引入输入与位置相关 Rank

在考虑输入相关的动态 rank 之前，静态低秩压缩也应先问“哪些通道不应该被一同近似”。非零激活函数使低幅度通道并非恒为零；直接硬剪与低秩重构不是同一个误差假设。一个条件分支保留少量高贡献 FFN 通道的原权重，剩余块再按校准 activation statistics 做 whitening 与 SVD；在共同内存预算下，给不同矩阵分配 rank，而不是每层机械使用同一比例。<!-- source-family:SF-2026-ARXIV-2604-03258 -->

分层预算需要记录原块/近似块的切分、校准分布和可执行 rank 粒度；按奇异值能量贪心分配只是声明代理目标的次优策略，不能保证任务质量全局最优。受测配置也有自适应 rank 比均匀 rank 的 perplexity 更差的反例。保留原块会新增双路径和融合压力，校准、分解及矩阵微基准不证明完整服务更快；各通道敏感性相近、预算分配不稳定或 backend 无法有效执行时，统一 rank 或原始 dense matmul 仍更简单。

输入 activation 的 whitening 优化的是指定输入分布上的重构，未必保留任务 loss 对不同输出方向的敏感度。另一条条件分支同时收集输入二阶统计与输出 loss-gradient 二阶统计，在局部二次目标中以两个正定因子对权重做双向 whitening，再对变换后的矩阵截断 SVD、映回原坐标。输入侧回答误差在什么输入上出现，输出侧回答哪类误差在该校准目标下更敏感；两者不能互换，也不能把每个输出方向等权的重构目标直接称为任务最优。

这里的闭式低秩解只对所选 surrogate 成立：忽略一阶项、以 empirical Fisher 和 K-FAC 独立近似替代完整曲率，再用 damping 保持可分解矩阵；一般 empirical Fisher 不等于 Hessian，更不保证全模型任务 loss 最优。[有限压缩对照](https://arxiv.org/html/2604.00821v1)中，双侧优于所列单侧不代表输出侧独自更好，输出-only 表行反而明显差于输入-only。校准/backward、damping、分解与质量验收都有成本，artifact 应绑定两统计、目标、rank 与数值条件；统计漂移、近似不稳或没有有效低秩执行路径时，保留输入重构、较高 rank 和原 dense 权重，不由离线 loss-aware 标签批准运行时替换。<!-- source-family:SF-2026-ARXIV-2604-00821 -->

单一 SVD 子空间便于固定 rank 和执行布局；若希望同一字典承载不同矩阵的稀疏组合，另一离线分支是在 activation-whitened 空间约束字典正交。固定字典时，系数投影后 hard threshold 给出稀疏重构子问题的解；固定系数时，字典由薄 SVD 的 Procrustes 更新得到。这两个条件子问题各自可解析求解，不表示联合目标凸、全局最优或整个压缩一次完成：[受限正交字典实验](https://arxiv.org/html/2602.15200v1)主配置仍交替20轮。原坐标归一化权重的全局奇异值池用于分配预算，whitening 中的谱用于重构误差，两者不能当作同一个重要性指标。

字典路线新增校准 Gram、正交约束、稀疏系数与 mask 的状态，预算要同时计字典、非零值和表示开销，而非只数保留参数。Gram 不稳定或校准分布失配会使局部重构目标失去代表性；不同压缩论文的 remapping、复现与评价协议也不能合为普遍获胜。离线质量改善并未证明有适配 kernel 的端到端加速，字典驻留、稀疏访存与组合执行仍须单独验收。没有匹配 backend、质量 Gate 失败或优化收益不足时，原有 SVD、保守压缩与 dense matmul 继续成立，不由两个闭式更新消除执行成本。<!-- source-family:SF-2026-ARXIV-2602-15200 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08568:start -->
静态 SVD rank 在 workload 稳定时简单、可复现；若不同 prompt 实际需要的子空间秩差异很大，固定 rank 会在质量与内存带宽之间长期浪费。一个条件分支让 router 只在 prefill 根据输入提出 rank pattern，decode 复用带模型、prompt family 和版本的已提交 pattern；execution-plan owner 验证 pattern 后才能选择对应聚合与 fused kernel，router 本身不拥有质量 verdict。

动态 rank 用更细的计算分配换来路由误判、pattern-cache 失效、额外 metadata 和聚合开销；这些成本可能完全抵消矩阵压缩收益。现有证据只覆盖作者披露的模型、实现、数据和 evaluator，不证明跨硬件、并发或生产尾延迟的普遍收益。输入漂移、cache identity 不完整或 kernel 没有稳定 pattern 支持时，应回退静态 rank 或原始 dense matmul。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-08568:end -->

同一请求内的rank也可以按生成位置变化，而不在prefill选完后一直固定：先按校准敏感度给不同projection分rank，再在验证任务上选择非递增的decode rank schedule，让早晚token消费不同容量。[FLRC的受限分支](https://arxiv.org/html/2510.09332v1)采用预选schedule，不是每个token在线求最优rank，也不证明所有早token更重要；各步活动参数的平均省量不等模型常驻权重按同一比例缩小。应把校准/验证人口、projection-rank映射、生成位置时钟、因子排序与实际kernel一起版本化，另验截断后的完整输出。其摘要与常识质量仍低于原模型，缺少progressive-only对照，较大收益又依赖特定offload配置，不能由参数预算推普遍低batch加速。校准、SVD、schedule搜索、切rank及全部驻留/搬运和质量回归均付费；任务、shape支持或净费用不合时，保留固定rank、原prompt路由或dense路径，不把离线选择签成在线自适应与无损保证。

<!-- source-family:SF-2025-ARXIV-2510-09332 -->

## 稀疏与条件计算：省掉工作前，先保留执行身份

量化减少每份数据的表示成本；稀疏与条件计算进一步决定哪些数据、通道或子路径不执行。原始 dense/padded 路径把可达工作和存储直接对应，仍是最容易核对的基线。省去物化或跳过计算后，indices、mask、归约映射和质量预算必须承担原来由完整张量提供的身份与依赖。

静态结构化剪枝在部署前就改变模型形状，不是让推理 kernel 每步跳过一些权重。[LLM-Pruner 的对照](https://arxiv.org/pdf/2305.11627v1#page=9)先识别相互依赖的通道或投影，把应同步删除的部分作为一组，再用 LoRA 恢复部分质量；对各矩阵独立删减的分支，即使再做恢复训练，结果仍明显更差。交付时要核对改后的计算图、checkpoint 形状与后端能执行的 kernel，并计入依赖检查、重要性估计、恢复训练和质量回归。参数减少不自动换来服务加速，这也不是 TensorRT-LLM 的内置路径。与这类静态模型变更不同，运行时压紧工作集不应改变持久状态的身份。<!-- source-family:SF-2023-ARXIV-2305-11627 -->

同一个 kernel 可以同时消费两套索引。Beam search 把本轮活跃请求压成连续工作行，临时结果按行写，但跨步的 beam 状态仍属于持久请求槽。在 TensorRT-LLM 的 [#2787 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff) 中，`bid` 仍定位本轮的临时候选分数；若第 0 行对应持久槽 1，就必须用 `slot = batchSlots[bid]` 到槽 1 读取该请求的 finished 标记、end ID 和 cumulative logprob。稠密排列下两种索引恰好相同，会掩盖错误；测试应让它们错开，并检查槽复用前后的状态归属。这处修复只说明该 beam-search kernel 的索引选择，不保证其他 logprob 路径正确。<!-- source-family:SF-2025-GITHUB-TENSORRT-LLM-2851 -->

### 从 Routed Activation Materialization 到 Indexed Execution

MoE 的逻辑语义是 token 选择 expert，但最直接的执行会把 routed activations 按 expert 排列成新的
buffer，再执行 expert GEMM，最后根据 inverse mapping 合并。Padding 或固定 capacity 让 shape 稳定，
实现简单；dropless path 保留全部 assignment，却常把 compact、sort、materialize 和中间激活流量带入
critical path。模型越稀疏，并不意味着这些数据搬运也会自动变少。

设四行各去一个专家，依次去 `甲、乙、甲、乙`。物化路径把行复制到 `[0,2,1,3]` 的顺序，两个专家各读连续两行；索引路径可以只写这四个行号，让内核按号取原激活。后者少写、少读整行副本，却要为间接访问付费。若每行去两个专家，四行就对应八次指派，返回时还要按原行号和路由权重合并；去掉副本没有去掉这八份贡献。

即使没有执行图，精确分配也可能把设备侧的路由结果变成 host 的同步依赖。在 [TensorRT-LLM 的一处 MNNVL 实现](https://github.com/NVIDIA/TensorRT-LLM/pull/4396)里，eager 路径原先把 GPU 上的接收计数读回 CPU，才能按实际行数分配；改用「本批各 rank 中最大的 token 数 × expert-parallel rank 数」作为接收缓冲区容量后，这一次计数读回不再位于分配路径上。路由的实际计数和索引仍用于描述有效数据，不能把分配容量当作有效 token 数。这个取舍可能增加中间缓冲区驻留，不代表没有其他同步，也没有作者实测证明净加速。若负载高度稀疏、显存紧张或扩大的缓冲会降低可接纳批量，按实际尺寸分配仍是合理对照。

<!-- source-family:SF-2025-GITHUB-TENSORRT-LLM-4396 -->

固定 capacity 还有一种不由负载预测单独决定的成立条件：后端只接受静态 shape 的执行图。此时 host 可以先把本轮 token–expert assignment 映射到经校准的容量等级，将同等级专家组成固定切片的 dense graph，执行后再按原 routing weight scatter 合并；图的驻留则另按冷热选择 NPU 或预置的 CPU 路径。容量等级、组粒度和图驻留必须联合选择：细组减少 padding，却增加 launch；大组摊销 launch，却可能使图超出后端容量并回退。这里的 CPU fallback 是图的预定 placement，不意味着超出容量的 token 可以临时 spill 到另一处理器。<!-- source-family:SF-2026-ARXIV-2604-18788 -->

静态图容纳不下全部 assignment 时，按 activation saliency 丢弃 overflow 是改变有效计算的有损分支，而不是 dropless 优化；校准分布漂移也会改变 padding 与丢弃率。受测 Apple Silicon / CoreML 的 FP16 MoE 配置中，最佳平均 latency 与最佳 energy 属于不同组合，短 decode 和质量指标的可接受退步不构成并发尾延迟或无损保证。因此采用前应把容量、图大小、校准成本和质量验收共同交给 execution-plan owner；不容忍丢弃或无法维持校准时，保守 padding、较小的静态组或支持动态 shape 的通用后端仍是合理回退。第21章继续拥有 routing 语义，第50章接手 request state 与在线调度，不能由静态图局部收益推断整个 serving 系统更优。

若 NPU 允许把路由描述和权重地址留到调用时，同 shape/layout 的专家可以共享固定拓扑与缓冲区基址；每次按实际路由行数执行，超出描述符容量就拆分调用，不必填充或舍弃路由。专家权重从 UFS 成组装入可供 NPU 访问的有界槽区，完整读入才发布 expert 到物理槽的映射，直到 NPU 完成后才可复用槽位。这个分支以闪存读量、槽同步和数值回归换更小的权重驻留；I/O 隐藏不了时，仍可保留常驻图或按容量分组的静态路径。[EStream 的受限实现](https://arxiv.org/html/2609.06551v1#S3)是 OnePlus 上 Snapdragon/Hexagon 的仅权重量化 Q4、浮点 activation Prefill，不保证数值逐位一致、其他 NPU 支持、Decode 或并发尾延迟。<!-- source-family:SF-2026-ARXIV-2609-06551 -->

静态 capacity 的另一条分支来自 resident experts 与 CPU–集成 GPU 的共享内存执行。Host 保留 expert IDs 和 routing weights，把同形专家打包为可复用的 compiled model/InferenceRequest，空行以零 routing weight padding；打包边界需对齐低比特权重的 quantization group。FP16 中间态容易溢出时，可在 layer 级以 $A=2^n$ 衰减 up projection，并按行取 $F=2^{\lceil\log_2\max(1,\sum_i|w_i|)\rceil}$ 缩放 routing weights，使其绝对和不超过1，host 再以 FP32 恢复 $AF$。静态 factor、每行 factor、graph/request 身份及恢复次序共同属于 execution plan。Dense FFN 也可沿量化组切片并以单位权重执行全部切片；这不是丢弃专家或训练一个新 router。<!-- source-family:SF-2026-ARXIV-2610-07219 -->

实数代数中的缩放还原不等于 FP16 cast、subnormal 与归约次序逐 bit 不变，仍须核对数值回归。[受限 AI-PC 证据](https://arxiv.org/html/2610.07219v1)用共享内存、模型驻留与静态图复用换得可运行容量，但 CPU attention、内存带宽、padding、编译/请求状态和跨节点通信继续付费；局部双行 kernel 的收益不能替代完整服务延迟。两遍端到端测试均开 speculation，且 history capture 不同，不是严格 on/off 消融；捕获 residual 的离线 token agreement 也不证明 live speculation 的质量或加速。长 context 可分配不等于可及时响应，不能用容量上限签 TTFT 或并发 SLO。数值、图容量或总成本不合格时，原矩阵、高精度与动态 shape 后端仍合理。

一种 execution-plan 演进是只物化 compact routing metadata：保存 expert-token index、offset、inverse
mapping 与 position map，让 expert kernel 从原始 tensor on-the-fly gather，并在第二个 MLP 后直接
reduce；backward 复用 reverse mapping，对可重算的 SwiGLU intermediate 使用 fused recomputation。

```text
fixed-capacity / padded expert buffers
-> dropless compact-and-materialize
-> materialization-free indexed gather + direct reduce
-> fused backward with selective recomputation
```

这里的 `materialization-free` 不是“无状态”或“零搬运”。大 activation buffer 被 compact indices
取代，而 index construction、dense token-expert map、prefix sum、tile scan 与随机 gather 成为新成本。
在 token 数、Top-K 或 expert 数增加时，metadata 也会扩张；多节点时还必须与 All-to-All、load balance、
failure recovery 和 topology 联合设计。单卡单 MoE layer 的 kernel/activation 结果不能证明完整训练更快，
更不能证明收敛等价。

所以固定 capacity/padding 在负载可预测、模型较小或 portability 优先时仍合理；indexed execution 只在
省下的 activation traffic 大于 metadata、gather 与 recomputation 成本时成立。第21章拥有 router 语义，
第36章拥有训练并行与通信，本章只拥有从 routing result 到 executable data movement/kernel plan 的映射。

同一原则不限于 MoE：当算法语义只需要最终 reduction 或 winner，执行计划应先问能否避免构造完整 pairwise 中间量。
例如距离比较可以逐 tile 在线维护当前最优值与 index，后续 scatter/reduction 也可以通过 inverse index、排序和 segmented
reduction 改写为更规则的 gather/reduce：

```text
materialize full pairwise tensor
-> tiled online reduction with compact winner state
-> inverse-index gather / segmented reduce
```

这类改写获得较低 HBM traffic，却把代价转成 index build、排序、数值 tie-breaking、irregular gather 和 shape-specific tuning。
Flash-KMeans 的受限 kernel 实验说明该 transformation 在其 GPU、dtype、shape 与 clustering contract 下有效，不证明任意
reduction 或端到端训练都更快。完整中间 tensor 在规模小、需要复用全部 pairwise values、调试/portability 优先时仍合理；
online reduction 只有在被消除的读写大于 metadata 与不规则访问成本，并通过端到端数值和收敛验证时才应进入 engine plan。

#### Token-level Width Routing 也必须编译成 Metadata-aware Kernel

Router 产生的 token×group mask 不应先物化 compact activation。可按 routing column 排序 mask/index，让 kernel 从原始 layout indexed read，并在 block admission、load/MMA skipping 与 scatter epilogue 中消费同一 metadata。Router、indices、kernel config 与 model revision 共同构成 execution identity；unsupported shape、metadata cost 或稀疏度不足时回退 dense kernel。

### Query-specific Approximation Risk 决定稀疏路径是否可提交

固定稀疏率在 query 分布稳定、误差预算宽松时容易编译和复现；同一 context 上，不同 query 的 attention sharpness 与被省略 K/V 的影响却可能差异很大。一个条件执行分支可以先对 context K/V 做 saliency 预选，再由 query-specific sharpness 或 error proxy 提议走 full attention，或走 blockwise zeroth-order Taylor sparse attention。proxy 只拥有路径 proposal；runtime 必须同时检查 shape/kernel support、质量预算与 artifact revision，并由 full attention 保留 correctness fallback。<!-- semantic-body-binding:SF-2026-ARXIV-2605-04569 -->

动态路由把计算留给高风险 query，但新增 proxy calibration、双路径维护、切换开销与漂移后的隐性质量损失。作者报告的 attention-module latency 占比与端到端加速只属于 LIVEditor-14B、其视频编辑 workload、硬件和阈值；“near-lossless”不是跨模型保证。proxy 漂移、unsupported shape、误差预算越界或分支成本超过节省时，应立即回退 full attention。模型章节负责 attention 语义，本章只负责 lowering、kernel path 与最终执行提交。

视频 DiT 的 block 稀疏路径还可以把预算画像与分区形成分开：先在有限校准输入上为各 layer/head 估计保留 attention mass 所需的密度，在线再按当前 Q/K 形成 block。若分别在原向量空间聚类，欧氏近邻未必具有相似的相互关注模式；一条替代分支交替按 key 对 query anchors 的亲和性归组，再按 query 对更新后 key anchors 的亲和性归组，用这份耦合 metadata 提议需计算的 block pairs。预算画像不代替当前分区，centroid 重要性也不等真实 attention mass 或最终视频质量；它们与 model、shape、head、校准人口和去噪步区间共同构成可检验的 execution plan。<!-- source-family:SF-2026-ARXIV-2603-18636 -->

分区跨步重用可摊薄 clustering，但增加陈旧 metadata、重排和重新校准成本，并不保持 dense 等价。[受限 SVOO 对照](https://arxiv.org/html/2603.18636v1)只测 single H200 的 Wan/Hunyuan 视频生成，部分质量指标低于 dense 或其他稀疏分支；少量校准与 logit 方差分析不保证任意输入的剪枝容忍度，原选择比例也不能直接当成严格质量配额。离线画像、在线聚类/布局、dense warmup 与重建均计入完整费用，不由 training-free 推出免费；独立分组在形状稳定、简单性优先时仍合理，画像失配、跨步变化或净收益不成立时回退重新分组、保守稀疏率或 dense attention。Serving 并发与尾延迟还须另验，不从视频离线均值授生产 SLO。

#### 选择器、Gather 与归一化要共同计费

选择稀疏粒度时，还须把selector自身和不连续KV访问放进同一执行计划：先以pooled queries给key vectors打分，用最大值差阈值免排序，tile中只写选中indices，再gather对应K/V并重新softmax。这减少的是指定attention计算和访问，不是物理KV eviction或cache容量自动下降。[VecAttention的受限对照](https://arxiv.org/html/2603.29494v1)还表明query pool与key tile大小共同影响质量/占用；逐tile running-max追加indices且不回删，不等最终整row阈值的exact实现。局部attention 2.65倍、selector相对朴素路径9.12倍与TTFT 1.17倍是三种分母，不能互换，若干视频质量切片仍低于dense。校准、选择、indices/gather、归一化及完整请求均计费；稀疏支持、质量或净费用失配时，保留dense或更保守稀疏计划，另验precision、batch/concurrency和SLO，不由kernel加速签发无损与生产收益。<!-- source-family:SF-2026-ARXIV-2603-29494 -->

### Token-level 预算不能由三个独立近似器分别消费

activation sparsity、structured pruning 与 low precision 分别优化时最容易实现，但三者都在消耗同一 token 的质量
余量：attention 少看哪些位置、MLP 跳过哪些结构、剩余计算采用何种精度会相互改变误差。三个局部 controller 即使
各自满足阈值，也可能叠加成不可接受的输出漂移。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-10875:start -->
联合路径把 token/context state、目标 SLO 与可校准 quality budget 交给一个 proposal policy，同时选择 attention
sparsity、structured width/pruning 与 precision；compiler/runtime 只接受硬件支持、metadata 成本可控且通过
reference check 的 plan。policy 拥有候选，不拥有正确性；verifier 和 dense/full-precision fallback 仍拥有 admission。

联合控制能把算力投入更敏感 token，却新增组合 action space、online decision overhead、calibration drift 与难以隔离
的误差来源。训练分布外输入、预算传感器失准、硬件不支持动态 plan 或 tail latency 受 controller 本身支配时，应
回退独立的静态 sparsity/quantization artifact，必要时执行 dense full precision。论文结果只支持其模型、accelerator
与 policy action space，不能把作者质量—算力曲线外推为生产常数。[受限证据：arXiv:2605.10875v1]
<!-- semantic-body-binding:SF-2026-ARXIV-2605-10875:end -->

### Execution Plan 必须联合逻辑稀疏、Tensor Lifetime 与硬件数据流

模型层声明量化、稀疏或局部依赖，并不自动产生更快执行。权重解量化若仍在通用 compute path materialize 大张量，会把节省重新付给 HBM 流量；sparse attention 若把 indexer 与 TopK 分成多个 kernel，也会被中间写回与 launch 吞噬。更完整的 lowering 把解量化贴近 HBM 读取，把 index generation、selection 与 gather 融合，同时保留 reference kernel 和形状/稀疏度阈值作为 fallback。

扩散推理中有两种看似相同的“只在需要时做”。若同一请求模板下各张量的寿命可预测，[Xema](https://arxiv.org/html/2607.11136v1)先找出峰值会越过容量上限的时段，只在这些时段安排足以压回预算的卸载等措施。其他时段便不必为同样的搬运付费。计划还要一起选布局、并行度与批量，按实际并发和 SLO 验证；若输入改变了形状和存活次序，得重新估峰值或回到动态分配。<!-- source-family:SF-2026-ARXIV-2607-11136 -->

若省的是区域更新，改变的就不只是内存占用。[FlashDiff](https://arxiv.org/html/2607.12121v1)按各区域相对重要性变化选择更新，跳过时沿用该区域最近一次的噪声预测。跳过的区域连变化估计也可能停在上一轮；稳定的去噪日程有助规划，却不保证旧值仍准。除了分区、门控和跨区通信开销，还要核对误差假设与最终生成质量；超出适用条件时恢复完整重算。<!-- source-family:SF-2026-ARXIV-2607-12121 -->

稀疏坐标的准备还可独立于feature计算：在整数voxel、范围与stride已知时，把坐标按可验证的bit布局打包并排序，以offset分组的一次搜索加局部轴搜索替逐邻居全查，再分别选择高复用或更稀疏的数据流。[受限稀疏卷积分支](https://arxiv.org/html/2511.20834v1#S4)还从原始坐标直接生成各stride的map，使后层map准备与当前feature kernel并行；这依赖几何关系不读取中间feature，不适用于任意动态邻接。打包不是无条件整数加法同态，符号、范围、overflow与排序合同须先验；map驻留、sort/pack、streams同步和离线调优均付费，mapping倍速也不等整网倍速。坐标越界、动态形状或额外状态抵消收益时，保参考邻居查找与原dataflow，不把所测FP16网络/设备的端到端改善外推为LLM或所有稀疏算子的保证。<!-- source-family:SF-2025-ARXIV-2511-20834 -->

## 从局部选择到整图执行计划

每个 kernel 单独选择合适的布局并不保证整图最便宜：producer 的输出要被 consumer 解释，保留 tile 会占容量，跨设备副本还带来通信。下一层计划因此以数据依赖为起点，同时描述布局、寿命、执行顺序和拓扑；成本模型只能在这些合法约束之内比较候选。

给那四行投影加一个消费者。假设生产者按行写出花 4 个时间单位，按块写出花 5；消费者只收块布局，计算花 3，独立重排花 2。在串行且数值相同的条件下，先选最快生产者要花 `4+2+3=9`，直接按块写反而只花 `5+3=8`。若另一个消费者必须读行布局，按块输出还得转回；这时要把两条边和两份副本同时存活的峰值重新算进去。

### Layout Plan 必须跨算子优化，并单独验证 Cost Model

逐算子选择局部最快 layout，在单 operator 或转换很少时简单有效；dataflow graph 中相邻算子偏好的 layout 不同时，局部最优会累积 conversion cost。Build owner 应把 operator execution、tensor layout 与 conversion edge 组成全局 plan，并把 solver optimality 与 cost-model accuracy 分开验收：求解器已优化声明目标却在线上落后，说明估价或 workload identity 错了，不能继续调搜索器掩盖。全局求解用编译时间、profile revision 与动态 shape 适配换取更少转换；图很小或 workload 漂移快时，局部 heuristic 仍合理。`arXiv:2608.21555v1` 只支持其困难性结果、bounded-treewidth exact algorithm、MaxSAT 近似与作者生产编译器 workload，不证明任意后端都获益。
<!-- source-family:SF-2026-ARXIV-2608-21555 -->

布局计划先要保住写入的身份，才有资格比较转换成本。为满足 stride 约束而复制只读输入，通常只改变成本；如果算子会改写输入，调用方却仍持有原引用，把写入留在临时副本上就会改变结果。[PyTorch v2.4.1 的 Inductor 修正](https://github.com/pytorch/pytorch/pull/133452)只在特定自定义算子固定 stride 的降低路径中，按 schema 跳过该约束对可写参数的重排。这不证明任意别名都能保住，也不允许忽略后端的布局要求。验收要看原引用及其别名实际观察到什么；若做不到，保留已验布局计划，或显式交还更新后的状态，而不要静默写到副本。<!-- source-family:SF-2024-PYTORCH-133452 -->

同一权重在两个使用阶段也不必采用同一布局。[Elk 的受限芯片模型](https://arxiv.org/html/2507.11506v1#S4.SS3)先以少副本的布局将待用数据预取到分布式 SRAM，执行前再经核间互连分发到本地计算布局，避免提前长期占用全部副本空间。计划要核预取和当前算子的存活区间、消费前的分发完成及共享链路争用；延迟预取虽节省驻留，却可能让算子等待。默认预取时直接布成计算布局仍是可比基线。IPU-POD4 没有 HBM，片外 HBM 时序由台架模拟；该结果支持拆分布局与计算预算的做法，不给其他芯片签发实机加速。<!-- source-family:SF-2025-ARXIV-2507-11506 -->



跨算子计划还必须联合决定 **buffer 保留与计算顺序**。仅说“融合后复用 tensor”并不充分：保留下游暂时不能消费的 tile 仍会挤占 buffer，而改变 loop order 又可能使先前计划的复用消失。可以把 tile、顺序、buffer 层级和选择性重算写入同一 loop representation，再在声明空间内搜索；例如 softmax 前尚未完成的 partial sum 不能任意跨算子传播，需作为合法性限制，而不是由成本模型猜测。<!-- source-family:SF-2026-ARXIV-2604-03446 -->

这种共同搜索以编译预算和模型复杂度换取减少 DRAM 重读的可能性；“最优”只相对于枚举空间与分析模型，模型内最优不证明真实 accelerator 最优。所测 BERT/GPT/PaLM training 或 prefill 模拟中，重算收益随模型和 buffer 容量变化；intra-operator cost-model 对照也不能充当 fusion 实机验证。buffer 足够装下关键矩阵、图较简单或估价不可靠时，局部 layout 与保守 fusion 仍合理，端到端测量不能省略。

计算侧的 layout 之外，物理 DRAM 放置也可成为受限的编译选择，而不改变 controller 的地址映射。若 tile 的有序访问在多次实例中复现，可把 shape、stage/warp、operand/stride/dtype 与访问顺序组成 signature，先离线选择合法的 tile→row-buffer domain/row/column 线性布局，再绑定 tile、source interval 与目标 region，最后将 source 地址降为 shift/mask/XOR 等普通地址运算。布局须保持 live bytes 的 injectivity、对齐、容量与映射一致性；source-order 的 row-reuse 目标不等 FR-FCFS 实际服务顺序，仍要经 controller replay 检验。<!-- source-family:SF-2026-ARXIV-2610-23767 -->

[TileDRAM 的匹配 trace 对照](https://arxiv.org/html/2610.23767v1)固定 logical events、目标组织、初始 row 状态与刷新策略，仅改变 placement，支持单 CU–3D DRAM stack 的 MoE FFN 模拟差额；RTX3090 只测地址生成额外费用，不是实硬件获得同样的 DRAM 或整模型加速。有限 catalog/greedy、复现的请求形成与线性坐标条件约束了可复用范围，跨 CU、attention/convolution 与物理3D验证仍待做。离线选择、descriptor/地址变换与 profile/replay 都付费，约349秒的中位合成时间需由同 signature 复用摊销。访问、mapping 或净费用失配时保留常规 placement、局部 compute layout 与重新 profile，不由合法地址或低 source-order 冲突率签发端到端收益。<!-- source-family:SF-2026-ARXIV-2610-23767 -->

CPU 端布局还可把“保持标准权重”与“临时转换小操作数”分开：不重排整份 expert weight，而将较小输入/中间矩阵转成 AMX 所需 tiles，并融合 gather/store；共享 KV 的 decode 也可将 Query heads 作为小矩阵消费。NUMA 下再按矩阵 shape 与操作系统交错页周期划分本地 segments，各 node 的输出仍须聚合。[HiNa-MoE 的受限对照](https://arxiv.org/html/2610.05123v1)因此不是新的通用 offload 策略，也不让任意页放置自动本地化；tile、alignment、BF16 输入/FP32 累加及 OS 页策略共同限定兼容性。临时转换、跨node聚合与完整调度都付费，无GPU调度的长 prefill 有反退，CPU-only 与 CPU-GPU 不同配置也不能拼接优势。Shape、页策略或真实请求收益不合时保留标准 GEMM、既有布局和已验 CPU-GPU 调度，不从局部 FFN 计时推生产 SLO。<!-- source-family:SF-2026-ARXIV-2610-05123 -->

### Intended Placement 必须由硬件计数器复核

Compiler graph 标注某 accelerator，不等于该算子和权重真的在那里执行；等价 graph expression、encoding 或 runtime fallback 都可能改变 residency 与 byte stream。Execution-plan validation 因而要同时保存 intended graph、编译产物和 measured placement evidence，例如 memory-controller/driver counter，并按真实 decode bytes 与 latency 判断是否命中目标路径。测量增加平台专用探针和反向工程不确定性；官方支持路径稳定且可由 runtime receipt 直接证明时，不必每次做同等深度 sweep。`arXiv:2608.22110v1` 的证据只覆盖作者 CoreML/Apple Neural Engine 与小模型，不能外推 CUDA、其他 accelerator 或大模型性能。

<!-- source-family:SF-2026-ARXIV-2608-22110 -->

### Distributed Tiling 把 Execution Plan 扩展到层次化拓扑

单设备 kernel tiling 解决寄存器、shared memory 与 tensor core 的局部匹配；模型跨设备后，同一个逻辑算子还要决定 tile 在节点、GPU、通信域与本地 kernel 之间如何分层展开。compiler 应拥有静态依赖、候选 tile 与合法性，runtime 则拥有当前 topology、health、带宽和安全 commit。把两者混在离线计划里，会在设备故障或拓扑变化时留下无法修订的执行假设。

层次化 tiling 可以减少不必要通信并提高 locality，但会增加搜索空间、计划缓存身份和跨层 cost model 误差。运行时证据不足、健康状态变化或验证失败时，应回退到稳定库路径或较粗粒度并行，而不是继续执行未经验证的新计划。传统库仍是常见 shape 与高可靠场景的基线。

<!-- source-family:SF-DITRON-DISTRIBUTED-TILING -->

通信本身也可成为 iteration-space 的显式递推，而不只藏在某个库算子内：value 的坐标偏移先表达数据依赖，space/time mapping 再决定它是跨处理单元移动，还是本地跨时刻保留。映射改变后，纯时间依赖要读旧 register，live 依赖的求值顺序和配对 send/receive/guard 也须重新生成，不能只换设备编号。[受限 recurrence compiler](https://arxiv.org/html/2610.20981v1)展示了这种接口，但有限 grammar、live-DAG、read-before-clobber、buffer 寿命和数值语义仍须验证；行为模拟不等执行正确。递推设计、编译/模拟、同步与真实通信均付费，部分 schedule 和硬件配置仍落后成熟库，GPU 对照也包含 transport 差异；合法性或净收益不可靠时，保留原库、已验 P2P 与显式同步，而不由共享 IR 宣布通用安全或 LLM 端到端加速。<!-- source-family:SF-2026-ARXIV-2610-20981 -->

层次化计划还需要把逻辑张量的 ownership 变成可计算的物理坐标。只给张量 shape 或一组线性 stride，在单份存储时足够；同一个元素在多个设备或线程上复制后，物理位置不再是单值函数。一条布局分支把 device、thread、bank 等资源表达为 named resource axes：D 把逻辑索引映射为所有相关轴上的 base coordinate tuple，可同时包含 lane、warp、register 或 device 坐标；R 枚举与逻辑索引无关的复制 offset 组合；O 则是加到所有结果上的固定轴向 offset。每个逻辑索引 x 的物理位置集合是 `L(x) = {D(x) + r + O | r ∈ R}`，这个集合显式保留同一逻辑元素的多个物理副本。load 或 collective 再从合法副本中选择实际来源，而不是把复制误写成额外的逻辑元素。

这样的 layout 让 compiler 可以在明确的 scope 内推导索引、tile 分布与数据移动，统一单设备 kernel 和跨设备 collective 的坐标语义；它没有接管 runtime 对当前 topology 与 health 的判断，也不自动找到最优 schedule。FP16 GEMM 的 warp 角色、流水线和同步仍需程序员指定，scope lowering 的合法性与执行效率是两个 gate。已有 stride/布局工具在规则 shape 上仍合理，新表示是复制和多资源映射的扩展分支，而非所有 backend 的替代。

统一表示也不保证每种格式都胜过成熟库。作者在 DGX B200 的指定 FP16 GEMM 上接近 cuBLAS，但 block-scaled FP8 仍低于 DeepGEMM；GEMM 与 ReduceScatter 融合的优势又同时包含 fused/non-fused 和 backend 差异，不能全归因于布局语言。采用时应分别验证索引及副本选择的正确性、人工调度成本和匹配 workload 的性能；格式、shape 或通信边界变化后，成熟库路径仍是必要的比较与回退基线。<!-- source-family:SF-2026-ARXIV-2601-19092 -->

### Communication Lowering 应先利用 Reduction Algebra

collective 的物理 routing 之前仍有一层逻辑优化空间：根据 reduction 的结合性、交换性和 carrier 结构，编译器可以重写依赖图、缩小中间状态，再映射到 mesh。收益来自少搬数据而不只是寻找更短路径；代价是必须证明重写保持数值与同步语义，并把 precision、chunking 和失败恢复纳入 plan identity。
<!-- source-family: arxiv:2608.26220v1; semantic-body-binding: reduction-algebra-before-routing -->

### 从逻辑可行域进入编译后的物理计划

逻辑布局给出可以怎样切分，编译后的算子与通信才决定真实代价。因此可行性筛选和物理成本复排是两个相接的阶段，不能由同一个未经校准的分数同时代替。

编译前还可以区分「切分搜索没做好」和「代价模型没估准」。固定推理 DAG、stage 数、算子工作量、参数与张量大小，以及跨阶段 I/O 和抽象容量的计费模型，用可行切分的瓶颈成本 `U` 给模型内最优值作上界，用混合整数规划求解器已证明的有效下界 `L` 作下界；求解超时时，当前可行解不替代下界。`L > 0` 时，`U/L` 是候选相对模型内最优成本之比的上界。[受限推理流水线对照](https://arxiv.org/pdf/2311.03703v1#page=9)的 Table 3 固定同一 BRKGA 候选 `U`，逐图取已算各下界的最大值，16 stages 时比值上界的几何均值从 2.175 收紧到 1.058，64 stages 仍为 1.270；实验为可比忽略容量溢出费用，精确模型求界允许每次最多 60 分钟。这不是逐图保证或吞吐提升，也不是在线调度或 SLO 证据。下界虽紧，真实互联和容量费用仍要用编译后 profile 验证；若实测与模型失配，应先校准模型，不凭证书放行新计划。 <!-- source-family:SF-2023-ARXIV-2311-03703 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-17566:start -->
#### 分布式 DiT Plan 必须经过编译后拓扑复排

只在 logical mesh 上搜索 DiT sharding 容易把编译器改写、collective lowering 和真实互连成本留到最后，得到语义可行却物理低效的计划。更稳健的 planner 先在 pre-compilation IR 上做高召回可行域剪枝，再用 compiled HLO、设备内存和物理互连拓扑复排候选；compiler 拥有 lowering 后的 execution identity，planner 只在通过 correctness 与容量检查的候选中选择 placement。

两阶段搜索减少完整编译次数，却引入 cost-model 偏差、编译缓存和拓扑版本状态；IR 估计过强会提前删掉优解，物理 profile 过旧又会错误排序。作者实验只覆盖其 DiT 图、编译栈和硬件，动态 shape、故障或未建模通信出现时，应回退已验证的静态计划或扩大搜索，而不能把 logical mesh 名称当作性能证明。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-17566:end -->

## 先界定收益上限，再搜索 Kernel

假设请求按串行段计时，目标算子占原请求时间的比例为 `f`，其局部加速为 `s`，其余工作完全不变且没有新增开销，则总时间比例是 `(1-f)+f/s`，总加速是 `1/((1-f)+f/s)`。在 `0≤f<1` 时，即使该算子无限快，上界也只有 `1/(1-f)`。真实集成还会支付转换、调度和同步，因此先测 `f`、再决定搜索空间，比先生成大量候选更接近系统目标；若融合改变了其他部分，必须重测整条路径，不能沿用这一分解。

若两条并行分支同时开始，分别跑 8 和 6，到齐才继续，不能把 6 除以 8 当成可缩短的份额。把短分支加速到 3，等候时间仍由 8 决定；把长分支从 8 缩到 4，也只省 2，因为此时要等另一边的 6。这个例子假设两支互不争用资源。若改动释放了带宽，另一支也可能变快，此时要再看实际时间线。

### Kernel 能加速多少，先取决于它拥有多少端到端时间

在独立 microbenchmark 上寻找更快 kernel，适合已知热点且该 operator 占比稳定的 workload；把每个能加速的 benchmark task 当成同等产品价值，则会忽略大模型的大部分时间可能已在 vendor GEMM 或 FlashAttention 内。进入搜索前应先 profile 真实 model graph，把候选 operator 在目标 shape/batch 下的 wall-clock share 定义为 addressable fraction，再将 verified kernel speedup 投影为端到端上界；上界不足以改变 SLO 时，应停止搜索并把预算转向真正的 critical path。

同时，“通过 benchmark correctness”必须与“在 model–kernel interface 上正确”分开。只用绝对 tolerance 的随机对照会在输出尺度较小时接受接近全零的结果，甚至让局部未写 output buffer 的程序获得虚高 speedup。Admission 至少需要 scale-invariant relative error、按 tensor magnitude 归一化的 max error、sentinel/complete-write 检查与真实 shape/stride replay；对 nondeterministic reduction 还要单独声明数值容差。更强 verifier 会增加运行和调试成本，但没有它时不得把 compile/run success 当作语义正确。

`arXiv:2609.21058v1` 的证据只绑定 A100-80GB、披露的 PyTorch/CUDA/Triton 版本、BF16、KernelBench level 1 与七个作者 workload；它支持“先算可影响份额，再优化”与 evaluator flaw 的存在，不支持其百分比外推到其他 GPU、shape 或生产并发。

<!-- source-family:SF-2026-ARXIV-2609-21058 -->

这些数值测试也需要一个可跨硬件裁决的目标，而不只是“某个 kernel 名称在一组输入上通过 smoke test”。同一算子在 dtype、shape、layout、归约顺序和异常输入变化后，允许的数值偏差、确定性要求与输出完整性可能不同。发布候选前，应把适用范围与前置条件、输出后置条件、reference 及其独立来源、tolerance 的依据、measurement 方法和违约特征固定为同一版本化合同；再分别准备明显失败、常规 smoke 会放行但仍违约、以及符合 reference 的控制样本，确认 verifier 真能区分三种状态。<!-- source-family:SF-2026-ARXIV-2604-22032 -->

违约特征可以指导在 chip、compiler stack 和 shape 上选择更有针对性的测试切片，但这只是在有限预算内提高反例检出，不是通过少数切片就证明全部配置正确。合同编写、独立 oracle、容差校准和异构环境重测都有成本；成熟固定 kernel 可以继续采用较小的 reference/differential regression，硬件或实现身份改变时才重开相应切片。[受限的 kernel-contract 研究](https://arxiv.org/html/2604.22032v1)把多类历史故障组织成测试示例，部分容差仍是占位值，也没有验证完整训练组合或分布式算子；这些示意语法不能充当形式证明，更不是当前厂商故障率。

#### MoE 的可偿还份额取决于真实路由后形状

MoE 还会让这条边界更尖锐：单个 expert kernel 的算术加速若低于 forward pass 的 launch、dispatch、route 与
communication floor，isolated speedup 可以很大而端到端几乎不变。正确的优化顺序应先用 end-to-end profile 建立
可偿还上限，再决定是否改 kernel、融合 graph、调整 routing/placement 或减少同步边界：

```text
request-level latency / throughput trace
→ route + launch + memory + communication attribution
→ counterfactual ceiling for the target operator
→ local optimization
→ end-to-end replay with route and quality checks
```

Route drift 本身也不是 quality loss 的充分解释；量化可以改变 expert selection，却可能主要由 weight error 而非 routing
变化造成质量退化。因而 route overlap、output quality 与系统性能必须分别测量，不能用任一代理替代另外两项。
这条诊断用更多 trace、replay 与 intervention 成本换取不把局部数字误写成系统收益；当算子已被 profile 证明占据关键路径、
shape 稳定且 route 不变时，旧的 kernel-first 优化仍然合理。

硬件 profile 还应记录路由后的逐 expert batch，而不只记录请求总 batch：同轮 tokens 分散到许多 experts 后，单个 GEMM 仍可能很窄，低 SM 利用率与较高 DRAM 活动可以并存。缓存局部性也不是 MoE 的固定属性；改变同轮 token 数会改变各 expert 的重用和驻留压力，L2 命中相对 dense 的优劣可以反向。因此优化前应联合冻结 phase、全局/逐 expert 形状、weights/KV 驻留和实际 backend，再决定融合、聚合或放置，而不是只依据 active parameter 数估计带宽与吞吐。<!-- source-family:SF-2025-ARXIV-2512-01644 -->

[有限 GPU characterization](https://arxiv.org/html/2512.01644v1#S7.SS1)在指定 A100/BF16/eager/offline 路径展示了这种反侧，不将不同 Qwen 家族的速度差授给 routing 单因果，也不把逐 kernel median 当整个阶段的加权带宽。全权重驻留、路由/通信、warmup 与 profiling、真实任务质量和到达/等待回归均计费；随机合成输入与固定 batch 时延不认证线上 queue 或服务 SLO。Population、拓扑或 profile 失配时，保原执行计划并重采当前形状，不由一次 cache 命中率、较少 active weights 或 phase 标签批准普遍最优。

### Microsecond Inference 先暴露非 Matmul Overhead

模型较大时 GEMM 主导，逐层框架调度和 synchronization 常可忽略；极小模型或 microsecond 目标下，launch、inter-layer handoff、sync 与非 matmul operator 会成为主要延迟。Execution plan 需要联合决定直接层间连接、fusion、buffer lifetime 与同步边界。

更激进的 plan 降低 overhead，却增加静态 shape、backend 专用性、调试和数值等价风险。工作负载动态、batch/shape 经常变化或 latency 不到该量级时，通用 runtime 仍更经济；所有结果必须绑定 model、hardware、precision、shape 与端到端计时。

<!-- source-family:SF-2026-ARXIV-2605-17683 -->

#### 搜索 Candidate 之前，先选择 Implementation Space

即使 compiler 与 verifier 分责，默认“所有任务都直接搜索 custom CUDA”仍把最重要的先验藏起来：单算子、
fused operator 与完整 model graph 适合的 abstraction level 不同。纯 CUDA 提供最大的 layout、fusion 与 memory
control，却让组合 workload 先花大量 budget 重建 operator dependency；只用 PyTorch operator 或 vendor library
更容易获得正确候选，却可能错过 shape specialization。更稳健的控制流先冻结 semantic contract，再显式选择
implementation space：

```text
reference semantics + callable/interface contract
→ choose PyTorch operator | optimized CUDA library | custom CUDA
→ choose bottleneck-specific optimization direction
→ generate candidate under that space
→ compile + numerical verification
→ pinned profiling and measured selection
→ artifact admission or reference fallback
```

这里 implementation-space selector 只拥有搜索策略，不拥有 correctness 或 deployment authority。它应读取 workload
granularity、shape/dtype、target hardware、当前 candidate、profiling evidence 与剩余 search budget，并把每轮选择、
source、compile result、correctness result 和 timing 写入可重放 lineage。Profiler 只能指导所选空间内部的 refinement；
若空间本身不合适，继续增加 candidate 数只会更稳定地搜索错误边界。

HIERA 在 A100、KernelBench FP32、固定最多 18 个 candidates 的合同，以及一个 FP64 stencil case 中支持这种
coarse-to-fine planning；其生成仍是 stochastic，未覆盖其他 GPU、precision、multi-GPU 或真实 Serving graph。
因此正文吸收的是“abstraction level 也是 execution-plan decision”，不是作者 speedup。稳定单算子、成熟 vendor
kernel 或低搜索预算下，固定 library/template 仍更可预测；只有 reference graph、end-to-end memory plan 与 SLO
复验通过后，搜索到的 isolated kernel 才能进入 engine。

## Kernel Agent 应生成 Typed Schedule，而不是自由文本 Patch

自由文本 kernel 代码很难表达 tile、memory hierarchy、synchronization 和 target hardware 的约束，错误也只能在最终编译或 benchmark 暴露。typed schedule IR 把这些选择变成可验证对象，由 verifier 检查语义、成本模型估计候选，再用局部诊断驱动修正。

该闭环把 Agent proposal 与 compiler/runtime commit 分开，却依赖 IR 对算子和架构的表达能力；无法表示的新 pattern 仍需人工或回退成熟 kernel。收益必须在完整 model execution plan 中验证，不能用 standalone kernel speedup 替代端到端结果。

当一个kernel既要选择优化策略又要实现复杂低层代码时，也可先缩小提案的语义粒度：上层每步只给出优化类型与代码区域，下层在已有代码上实现一次局部修改。[QiMeng-Kernel的受限分解](https://arxiv.org/html/2511.20100v1#S4)用离线轨迹训练上层策略，让策略探索与代码实现分别承担一部分搜索；它依赖预设动作空间、参考实现和目标语言能力，并不让自然语言动作自动获得正确性。执行侧仍应独立要求编译、数值对照和实际计时验收，不能由训练奖励推定推理时已具备逐步live-check。一次性交付全部动作的对照支持逐步实现的局部作用，却不证明对任意kernel或硬件都更优；复杂整网任务仍会失败或慢于原实现。轨迹制备、策略训练、所有候选/重试、编译和独立数值及完整执行回归均计费，生成后kernel的运行时间不是获得该kernel的总成本；语义、质量或净收益不合时保留成熟库、原kernel与人工受限优化。<!-- source-family:SF-2025-ARXIV-2511-20100 -->

### Generated Kernel 必须先进入 Typed Schedule IR

模型生成的 kernel 或 schedule 不应直接进入性能竞争。先把 shape、dtype、layout、memory effect 和并行决策编成 typed IR，再由 verifier 检查正确性，并用局部 cost feedback 指向需要修改的节点，才能形成可恢复的 compiler loop。验证与 IR 限制会降低搜索自由度，却把“能编译”和“在目标 contract 下正确且更快”分开。
<!-- source-family: arxiv:2608.12629v1; semantic-body-binding: generated-kernel-typed-schedule-ir -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05023:start -->
从空白生成完整 CUDA kernel 给模型最大自由度，却让正确性、低层语义和性能搜索同时失控。对已有高质量 kernel 的新 attention 变体，更窄的分支是先把 source kernel 提升为可执行 IR，显式保存 tile、memory movement、同步与 orchestration；模型只迁移语义差异，再由 lowering 和数值 verifier 生成目标实现。这样 source artifact 与 IR owner 保留执行事实，模型只拥有 transformation proposal，benchmark runner 才拥有 acceptance。

该路径把搜索空间缩小为可验证变换，代价是依赖可信 expert kernel、IR 表达力与 target backend lowering；source 不存在、语义超出 IR 或新硬件缺少映射时，仍需通用 compiler、模板或人工实现。`arXiv:2605.05023v1` 的 §3–§4 与 A100/H100 attention 评测支持 CuIR 的 lift–transfer–lower 案例；§Limitations 明确未验证非 attention HPC workload，且非主流硬件缺少源 kernel 时能力受限，因此不能把作者 TFLOPS 外推任意 shape、GPU、并发或生产 SLO。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-05023:end -->

可复用的source若来自另一种硬件，保留全部优化结构也未必最有利。对已经CPU向量化、展开或预打包的C++，一条LLM移植分支先在原接口和数值验收下简化源代码，再翻译并为GPU重优化；它试图恢复算法结构，不是让模型任意改语义，也不同于上段保留高质量GPU kernel的IR迁移。[Deopt-Reopt的受限十二kernel对照](https://arxiv.org/html/2606.06063v1)有卷积获益，也有丢掉源结构后退步，更多Direct搜索还会缩小差距，因此源简化是可选候选而非跨硬件必经步骤。额外reoptimization的三call控制没有匹配translation失败重试预算，成功trial的runtime中位数也不代表包含失败和搜索的端到端收益；原shape上的数值通过不保证未见layout或边界。全部模型调用、候选编译/repair、失败校验和最终搬运执行均付费，结构、数值或净预算不支持时，保直接移植、原专家kernel/库与可信编译器，不由更少LOC或局部快例批准部署。
<!-- source-family:SF-2026-ARXIV-2606-06063 -->

### Binary Lifting 的核心是恢复 Typed State

GPU binary 到可分析 IR 的迁移不是指令文本替换：统一 register file 必须恢复 typed state，分支要重建显式 control flow，多指令 pattern 还要恢复组合语义。类型或控制流冲突时，生成貌似可执行的 IR 会把未知语义静默固化，因此 lifter 必须 fail closed 并保留 unsupported instruction surface。Typed LLVM IR 可成为审计和迁移的中间证据，但受支持架构、MUFU/texture 与完整 SIMT 语义限制；原生二进制验证仍不可删除。

<!-- source-family:SF-2026-ARXIV-2604-27486 -->

### Learned Kernel 只是 Candidate Producer，Compiler 与 Verifier 仍拥有 Admission

手写 kernel 与 compiler template 在稳定 operator family 中可维护、可诊断；learned generator 能扩大
candidate coverage，却不能直接拥有 deployment authority。一条更可靠的演进链是先用约束生成可控
operator DAG，以 compile/correctness verifier 筛选 teacher pairs，再用 verifier-backed SFT/RL 产生候选；
对长 graph 则拆成 bounded fragments，逐个生成、验证和 benchmark，最后只把通过的 fragment 替换回
reference program：

```text
reference graph semantics
→ constrained synthetic curriculum
→ learned kernel proposal
→ compile + numerical checks
→ workload-bound benchmark
→ fragment-level hybrid artifact
→ registry admission and rollback
```

Generator、constraint solver、compiler、numerical verifier、benchmark harness 与 selector 必须分责。少量
随机 I/O、`torch.export` 成功或单机 speed reward 都不能覆盖 alias/mutation、极端 shape、数值 tolerance、
measurement noise 与 compiler drift。Fragment search 还会带来大量 compile work、artifact explosion 和
hardware coupling。旧 compiler/template 在 coverage、determinism、cold start 与维护成本优先时继续成立。

#### 反馈改变候选，不改变验收责任

生成反馈还可以按问题类型分流：先把未生成代码、编译失败、运行失败、shape/数值不匹配与给定测试通过分开，再让原生 profiler 的文本指标或界面截图进入独立分析步骤，收敛为下一轮的一条优化建议；建议与上一候选共同交回生成器，而不是把整份 profile 当作正确性证明。[KForge 的受限接口](https://arxiv.org/html/2606.02963v1)展示了这条分支，但其数值门仍只覆盖指定 dtype、输入和 tolerance。性能建议只改变待验证候选，不能因为上一版通过或某个 profiler 显示高利用率，就跳过新代码的功能回归；按轮保存 prompt、代码、测试与 profile 身份，才能区分错误修复和性能改写。

跨后端还须区分“有语义参考”和“有成熟高性能参考”：缺少后者的设备可以用已有源码算子指导生成，却不能据此声称已经解决闭源 binary 的规格恢复。成熟 vendor runtime 中选取少数可见热点、与新后端的融合/混合精度算子搜索，是不同的比较条件；取有限轮中的最佳 kernel，也不证明反馈角色的独立收益、等精度或全模型更快。源码/辅助示例、模型调用、编译与失败隔离、profile 解释及集成回归都付费，autotuner 与时钟策略须随测量冻结；参考缺失、数值门或端到端预算不合格时，保留原 kernel、专家调优或成熟 compiler 路径，不让生成器自行批准部署。

优化经验的可迁对象还可以是“性能状态—变换—结果—约束”条目，而不只是最终代码或prompt：将profile归成瓶颈状态，用硬件/operator scope检索已有动作，同时保存支持与反对证据、失败原因和适用数值条件，再按新结果修订或淘汰claim。[一条受限持久记忆分支](https://arxiv.org/html/2611.04104v1#S3)用这份KB和动作统计改变后续生成策略，并未更新LLM权重；预测score也不能冒充实测。可共享schema与经验不等共享执行资格，CUDA、OpenCL与RVV仍各自承担lowering、编译、正确性与profile，原生信号不同亦不能机械套用同一瓶颈标签。

内层kernel的成功还需重新交给外层graph：共享经验提出fusion或layout候选，在同一模型/输入与search预算下比较完整组合，保留accuracy及端到端净收益都通过的变更，而非把局部speedup直接相乘。该研究的旧flow消融、valid-only性能分母、未调优的部分baseline及RVV模拟cycle都限制跨表归因；soft verifier仍会漏判/误判，不能充当跨backend行为等价证明。全部失败生成、修复、编译/profile、KB维护与graph回归均计费；scope陈旧、目标机信号或整模型收益不合时，保原compiler/template、局部已验kernel与重新实测，不由持久经验、可改lowering或历史claim批准新设备免验部署。<!-- source-family:SF-2026-ARXIV-2611-04104 -->

#### 从单候选到 Population：搜索档案也必须是可审计状态

单次生成—编译—benchmark 容易在局部最优、重复候选或偶然计时噪声上收敛。Population-based search 可把
高性能候选与结构多样候选同时保存在 archive，再通过 mutation/crossover/LLM edit 继续探索；但 archive
不是“最优 kernel 列表”，而是带 lineage 的实验数据库：

```text
semantic spec + reference implementation
→ candidate + parent lineage
→ compile and numerical verification
→ warmup / repeated benchmark under pinned contract
→ archive update by performance and diversity
→ selected artifact + fallback
```

Search controller 拥有 population、budget、feature descriptor 与 selection policy；compiler、correctness verifier
和 benchmark harness 分别拥有 admission，不应由生成模型自报成功。它新增 evaluator overfitting、benchmark
noise、compile cache contamination、driver/hardware drift 与巨额 search cost。规则库、vendor kernel 和小规模
human tuning 在稳定 shape、低搜索预算或高 assurance 场景仍更合理。

Kernel-Smith 的受限证据补充了 population/archive 与多阶段 evaluator，但 isolated-kernel speedup 不能外推为
serving throughput；只有 artifact 进入真实 graph、memory plan、batching 与 SLO contract 后，才构成系统收益。

搜索控制器还可让真实硬件反馈决定下一次采用哪种生成策略：用profile特征提出logistic bias，把相似运行特征的候选聚类共享历史reward，再用带探索项的策略选择器提出LLM编辑；只有编译/数值检查通过的产物才能入池。[KernelBand的受限分支](https://arxiv.org/html/2511.18868v1#S3)改变的是搜索预算分配，不让相似cluster、UCB名称或profile预测获得正确性和最优性权。候选/cluster变化后统计归属、normalizer、冷启动与profile版本应共同保存，未闭更新规则不补完整recipe；累计相对改善也不等最终最小latency，不同父候选的reward更不能拼成一个单调服务目标。宽容差和有限shape检查只支持受测输入，best-so-far与当前候选、加权shape倍率与真实整图收益必须分账。全部warmup、profile/聚类、模型/编译/失败、计时与持出正确性回归均计费；统计漂移、容差或净收益不足时，保原已验kernel、静态策略/小搜索与独立verifier，不由局部倍率或有线性误差项的界批准全局最优和端到端SLO。<!-- source-family:SF-2025-ARXIV-2511-18868 -->

搜索的并发度还会改变下一轮能选到的 parent，而不只是缩短等待：若优化器只从已经完成评价的候选里选 elite，慢编译或大幅改写尚未返回时，后续 worker 会更多沿较早、较快但未必较好的候选继续搜索。应把 parent 可见时点、archive、island、repair 上限与 query/token/墙钟预算共同保存；这些配置联动时，不能把总收益归给某个 explore/exploit 比例。[PIKE 首版的有限对照](https://arxiv.org/html/2511.16964v1#S3)支持这种搜索人口差异，而非证明少并发或纯 exploitation 在所有任务最好。

该评价也保留代码与计时的独立验收：随机输入与有限容差不等全输入等价，允许降到 FP16 时须另记精度；CUDA stream/graph 的异步工作若逃出计时区，快速结果可能无效。原附录已剔除 rotary no-op 或无效计时样本，不能将其旧速度继续当正证据。LLM生成/repair、全部失败编译、独占GPU测试与整模型回归都计费；候选尚未成熟或正确性/计时资格失配时，保原 compiler、受控同步搜索和已验 kernel，不由300次查询或archive最佳数批准生产替换。

<!-- source-family:SF-2025-ARXIV-2511-16964 -->

候选搜索还可以主动保留不同代码策略，而不只沿当前最快样本反复变异。一个质量—多样性分支按代码的memory/algo/synchronization静态描述符分格保留elite，用已测parent→child变化作为选父与自然语言变异的经验proxy，再把参数化template的实测调参与算法proposal分开。它扩大探索，却不由静态标签认证真实瓶颈，也不将所谓gradient启发式变成反向传播；prompt与kernel共演化同样只是proposal侧的选择，不能接管compiler或独立verifier的admission。<!-- source-family:SF-2026-ARXIV-2603-12440 -->

[KernelFoundry的必要原证](https://arxiv.org/html/2603.12440v1)仅支持披露任务、硬件与有限数值检查中的搜索分支；archive规格表述不一致、组件缺独立消融、任务过滤与baseline预算差异限制了归因，不能把整体speedup分配给每项模块。搜索fitness即使给incorrect候选非零值，也不是允许部署错误kernel，代表输入的相似度/误差门不等于全部shape与输入正确。生成、编译、template benchmarking、archive维护和held-out回归均计费，孤立kernel对autograd的计时差也不代表完整模型改善；稳定shape或探索预算有限时，保留手写/原template分支，只有独立correctness与workload-bound benchmark通过才接纳产物。<!-- source-family:SF-2026-ARXIV-2603-12440 -->

#### 回放摊薄搜索费用，但不能扩大原调用的证明范围

完整应用重跑能保留调用环境，却使每次 kernel 改写都重新支付构建和初始化。一条受限调优分支将代表性调用录成 replay unit：kernel 及依赖闭包的 LLVM IR、launch/arguments、执行前 device snapshot 和执行后参考 state 一同保存；外层提出源码变体，内层在该变体下搜索 compiler pass 与 launch 配置，再恢复原 snapshot 做独立回放。测量 winner 因而是源码、编译/launch 配置与所录调用状态的组合，不是脱离输入的“最快代码”。<!-- source-family:SF-2026-ARXIV-2604-11109 -->

[录制回放调优的必要证据](https://arxiv.org/html/2604.11109v1)默认比较完整记录的 bitwise state，放宽数值误差需显式标注；搜索的单个 recorded instance 与最终可得的额外 instances 也分开，不能认证未知输入或全应用语义等价。常驻 replay server 用 snapshot/设备内存驻留与恢复责任摊薄初始化，IR 重编译、内层搜索、API 调用和最终应用回归仍付费；重排 prompt inspirations 保集合不等于保持模型或搜索行为，compute-only 计时不签端到端收益。录制不代表目标 workload、上下文污染或完整费用不合算时，保留原 kernel、独立 context 测试和完整应用基线，不让便宜回放接管 deployment admission。<!-- source-family:SF-2026-ARXIV-2604-11109 -->

## 验证执行计划：数值、接口与状态分别负责

搜索产生的是待接纳的程序，不是已经批准的优化。数值比较回答输出是否满足给定参考；接口检查回答真实 shape、stride、别名和 buffer 能否安全进入 kernel；状态与并发检查回答后续调用及硬件交错是否仍遵守同一合同。它们可以互补，不能互相替代。

例如先用四行相同输入比较新旧投影的输出，再把四行改成容易区分的值，交换中间两行并同步交换它们的请求映射。若投影按行独立，结果也应交换；若输出暂存在复用槽内，还应让下一轮只剩一行，检查旧三行不会再被消费。第一轮相同输入能掩盖索引错误，第二轮能检出一部分错位，第三轮才触及跨轮存活问题。对带因果依赖的 Attention 不可只换行而不换位置和掩码。

用户自定义 kernel 被捕获进图，不等于编译器已经知道它会改写哪些输入。[PyTorch v2.3.0 的 Triton 包装器](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L719-L767)先分析写入的张量参数；分析失败时，把所有 Tensor 输入都视为可能被改写。对应 functional 路径在调用原 kernel 前对这些参数做保 stride 克隆，再返回改写后的值。这把未知写入的代价留在复制和临时内存里；只有确认后端确实消去这些复制，才能从预算中扣除。验收仍要对照原调用的输入写入和别名行为，尤其是互为视图的实参；捕获成功既不证明别名正确，也不证明零拷贝。<!-- source-family:SF-2024-PYTORCH-2-3-TRITON-MUTATION -->

### 先声明数值参考、合法输出与可重放要求

这里的 correctness 还要按输出语义分开。确定性 tensor 可以对固定 reference、dtype 与输入合同检查逐元素数值偏差，并拒绝 NaN/Inf；允许局部不匹配的低精度路径则须明确匹配比例等策略，不能只放宽一个全局 tolerance。随机 sampling kernel 的一次 token 输出没有逐元素相等的含义，应另用相同输入下的多次输出估计经验分布、检查 TVD，并拒收本应被 mask 排除的 token。样本数、阈值和合法输出集合必须随验收版本固定；有限频率测试仍不是分布相等证明，失败或合同未覆盖时保留 reference fallback。<!-- source-family:SF-2026-ARXIV-2601-00227 -->

若要求同一请求换卡或换并行布局后仍逐位重放，先把**算术安排**与**物理放置**分开。例如归约的逻辑分片和相加次序随设备改变，就算权重都是 BF16、输入随机种子也相同，末位差异仍可能改变后续 token。[SamePath 的分层实现](https://arxiv.org/html/2612.11575v1)先固定可比较的归约与采样身份；跨更宽的硬件集合时再替换矩阵乘、归约和依赖厂商近似的算子，使不同设备执行同一个明确的数值合同。按请求与位置使用随机流，不能让其他请求先占用同一随机序列。这个安排为指定参考提供可检验的重放，不证明与默认快路径或其他确定性层级相同；预展开权重占更多存储，运行时拆分则要付吞吐代价。不要求跨设备逐位相同时，仍可保留本地容差验收和更快的算子选择。<!-- source-family:SF-2026-ARXIV-2612-11575 -->

另一种确定性合同只钉住数值合同规定的每一处正确舍入结果，不要求不同硬件按同一并行顺序累加。若快矩阵乘的可信误差区间完全落在同一个 BF16 舍入格内，就能采用该格的值；区间跨边界时须回更精确的计算，不能靠多数输出看起来一样。[Certunda 的受限实现](https://arxiv.org/html/2612.12468v1)还为注意力概率设明确舍入边界，并用有保证的路径回填不确定项。前者固定算序，后者付验证和回算费用换快路径自由；证明也取决于硬件误差模型及所有装配边界是否兑现。作者的快路径只覆盖部分子算子，不能把模块成本当整模型速度；若无法认证误差界，可保留固定算术计划、参考实现或符合用户需求的容差合同。<!-- source-family:SF-2026-ARXIV-2612-12468 -->

低精度的数值oracle还可以先声明reference与precision plan，再传播每个元素的允许误差，而不手调同一atol/rtol。[numoracle的受限构造](https://arxiv.org/html/2610.38983v1#S4)跟踪共享rounding、provenance有序乘积、blockscale及已校准math-library误差，并对store另验rounding interval；整个kernel-call的元素数共同消费错误预算，不能把共享误差当独立样本。其δ-soundness属于显式随机舍入模型，固定硬件/输入不产生反复重抽的频率保证；fixed-input分支去掉zero-mean假设，却可能给更松的界。Hardware profile/域、无overflow/FTZ等仍是条件，缺finite-range certificate应为inconclusive而非fault或pass。13ops/两GPU的零观察误报不证明δ，bound内fault仍会漏，accuracy资格也不同于parity；final guard仅offline对照，不能把历史旧impl数值都写成最终版本已GPU测。精度注解、reference/校准、输入选择与检查均付费，受测检查可比kernel贵29–127倍；域、plan或实现假设不合时保原reference、明确容差与独立验证，不由条件soundness签任意设备/源码正确或生产零误报。<!-- source-family:SF-2026-ARXIV-2610-38983 -->

测试的进程与 GPU context 生命周期也是合同的一部分。独立 subprocess 并销毁 context 能缩小状态污染和故障延续范围，却增加 setup/teardown 成本；常驻同一 context 复用更便宜，但必须记录共享状态及恢复边界，而非默认获得同样隔离性。Benchmark 因而应声明 warmup、重复、dispatch/backend state，以及哪些成本被排除；microkernel、harness 开销和真实 model 端到端时间分别验收。通过有限输入测试或观测到很小的 dispatch 开销，都不能推出未知输入正确、任意 kernel 更快或生产 SLO 保证。

浮点执行语义还包含 reduction order 与 activation approximation，而不只是“BF16/FP16”标签。并行度、batch shape 或 kernel plan 改变后，结合律失效会让同一输入走到不同舍入路径；若 activation 用近似实现，其 bounded-ULP contract 也必须进入 engine artifact。要声明可重放，需共同绑定 precision、reduction topology、kernel/activation implementation、compiler/runtime 与硬件目标，并在这些条件变化时重新验证。

绑定编译配置还不等于固定一次调用的有效归约路径：动态 MoE 的实际 route alignment 可让同一 route 落入不同的八行 block，而不同 block 又可能被同一 kernel grid 分配为 full-K 或 split-K 加全局归约。[一个 packed-AWQ 的受限干预](https://arxiv.org/html/2607.26316v1#S5)固定权重、输入和路由 ID/weight，保持同 block 成员的内部换序不变，跨所选边界交换两条 route 则转移了精确舍入轨迹。因此要诊断重放失配，应共同记录实际 expert/block 成员与其消费的 schedule class，不只保存 router 输出和 launch 参数；canonical alignment 是另选一条轨迹，不是恢复历史输出。证据仅来自单一 checkpoint/layer、RTX3090 与固定 build：70 个冷进程是重复，不是70个独立问题；改变 grid 的控制只预言第一层 GEMM 相等，最终差一个 FP16 元素也未证明 token 或任务影响。不能把复合预分配处理归因为某个 allocator 原语。对齐、记录、参考回放及完整质量/数值回归都计费，所报两个局部时点不授零开销；公开包缺原 prompt/tensor，记录核验也不等独立复出这些 bit pattern。实际 alignment/schedule 未确认或要求不合时，保原已验 kernel/容差合同与显式确定性回归，不从同一配置名批准逐 bit 可重放。<!-- source-family:SF-2026-ARXIV-2607-26316 -->

有限浮点域上能表示某个函数，不等于实现会产生确定 token，更不证明部署质量。固定顺序和更精确 activation 可换复现性，却可能损失吞吐；允许数值容差的线上服务仍可采用更快 kernel，审计/回归路径才启用确定性 plan。exact-v1 的构造性结果只支持其数学与实现条件，不能外推为所有 GPU engine 的 bitwise guarantee。

### Kernel Verification 需要从孤立输入扩展到 Model–Kernel Interface

只给 CUDA kernel 生成随机 tensor 能发现局部越界，却不知道真实模型会传入哪些 shape、stride、launch config 和动态 buffer extent；只跑端到端模型又难以穷举线程交错和边界条件。更完整的 admission path 先在无 GPU 模型执行中恢复 call graph，把配置决定的固定参数与请求决定的变量分开，再把这些 interface constraints 交给面向 CUDA memory/thread semantics 的 symbolic executor：

```text
model revision + operator call graph
→ model-side shape / buffer / launch constraints
→ kernel symbolic paths and thread-memory checks
→ concrete counterexample replay
→ versioned kernel admission or reference fallback
```

Model probe 拥有可达调用与输入合同，symbolic executor 拥有路径探索，compiler/runtime 最终拥有 admission；任何一层都不能把“未找到 bug”宣称成完备证明。该组合扩大了真实边界覆盖，却受 path explosion、unsupported tensor method、动态控制流和模型配置采样限制；接口简单或 reference kernel 已充分验证时，常规 unit/fuzz test 仍更便宜。`arXiv:2603.24595v1` 的证据只覆盖 §4.1、§4.2、§5 与 §6 所披露的 HFProbe/cuKLEE 实现及缺陷实验，不证明所有 CUDA kernel 或模型调用路径均安全。<!-- source-family:SF-2026-ARXIV-2603-24595 -->

接口合同还不能只写各参数独立的取值区间。例如 host 保证 `rows == cols`，或 grid dimension 与 kernel width 来自同一变量，这些关系会改变一对线程访问是否真的可达。静态检查可把 host 的断言、launch 参数、分配尺寸和循环边界转成联合约束，并让同一程序变量在 solver 中保持同一身份；再与地址相等、线程身份不同的条件一起求解，避免把不可能的参数组合报为 race。存在 acquire/release 指令也不够，还须检查控制流包围关系与同步地址是否匹配。这是现有 model–kernel interface 检查的关系约束分支，不是另一个独立的 correctness owner。它增加 host 分析与求解成本，保证仍受可建模的程序语义限制；提取不到的关系不能臆造为前提，应保守保留可能冲突并结合运行时检测。`arXiv:2604.02106v1` §6–7 的 22 个 CUDA 程序支持这一受限实现的缺陷检出与误报对照，不证明任意模型、驱动或所有执行路径安全。<!-- source-family:SF-2026-ARXIV-2604-02106 -->

Shape、dtype与访问合法，还不能证明layout重排后乘加的两个元素承担正确角色。一个编译反馈分支为元素附加关系标签，让它们随tile、transpose与layout代数传播，再用solver在实际访问位置检查角色配对，返回违反关系的具体元素作为修复线索。标签检查拥有可表达的数据关系，不替代运行时功能测试、数学等价或profiling；编译通过、测试正确和真正更快仍是三个验收对象。

这增加标签规则、布局知识库、求解与修复循环的成本。保守合流为未知、未覆盖global-write/heap、循环与形状限制，都可能使检查失去精度；受测反馈消融还共同改变编译信息，不能把全部改进归给solver。作者的MI300X kernel比较仍有慢于参考和PyTorch回退的任务，不构成任意kernel安全或Serving收益保证。表达能力不足、求解成本过高或目标库已经成熟时，应保留保守检查、独立测试及原backend，而不是凭关系标签越过功能Gate。<!-- source-family:SF-2026-ARXIV-2604-18616 -->

随机数值对照还可能漏掉 DMA、vector、matrix 与 scalar pipeline 之间的可见性 race。执行计划需要声明 program order、sync order、barrier scope 和硬件 happens-before；verifier 检查 barrier 是否足以让 producer 写入对 consumer 可见，compiler/runtime 只接纳通过该内存模型的计划。<!-- semantic-body-binding:SF-2026-ARXIV-2605-07881 -->

形式化检查扩大并发错误覆盖，却只相对参数化硬件模型 sound/complete，并承受模型缺项与状态空间成本。硬件或驱动语义不完整时，应回退保守 barrier、sanitizer、stress test 与 reference kernel。exact-v1 的 CANN/generated kernels 与 mutation 实验不能证明覆盖所有驱动、指令和真实 pipeline。

### Compiler Frontend 是独立的语义故障层

低层 operator tests 通过，只证明已形成的 IR 或 kernel 在其输入合同下工作；Python control flow、dynamic shape、alias、side effect 与 graph break 在 frontend capture 时就可能被误翻译，随后每一层都只是稳定地执行错误图。Compiler 验收应把 `eager/reference program → captured graph → lowered IR → kernel/runtime` 分阶段做 differential test，并用 root-cause taxonomy 生成 targeted regression；frontend 无法证明等价时回退 eager 或已验证 graph path。

分层测试提高定位性，却增加多表示维护、输入生成和 reference execution 成本；已冻结静态图可把重点留在 lowering/kernel，新模型、dynamic control 或 compiler upgrade 则必须重开 frontend gate。对 TorchDynamo 123 个历史 bug 的分类及由此生成的新 tests 只证明所测 frontend 中该层具有独立 failure surface，不能保证 taxonomy 覆盖未知类别，LLM 也只是归类与生成 proposal，不是 correctness oracle。

<!-- source-family:SF-2026-ARXIV-2607-25651 -->

同一次调用的eager/compiled对照仍可能漏掉cache或context状态引起的错误：第一次结果相同，不代表同一compiled artifact在下一次不同输入、不同execution context下仍保持语义。测试因此需要覆盖调用序列和状态变化，再把alias/view上的in-place写入、layout变换、非计算Python操作与边界数值组合纳入oracle。增加operator种类不是充分替代，因为相同算子只有在特定view关系、优化序列或复用条件下才触发错误。

这种targeted testing增加状态重建与reference成本，也可能被历史taxonomy引导而漏掉未知模式。作者77个可回放correctness case中五套测试合计只检出26例、所有15个graph相关例均漏掉，说明单回调用oracle的覆盖缺口；它不是全部PyTorch部署的错误率。LLM mutation可以提出测试，最终assertions、去重与开发者确认才形成bug证据；静态冻结图可以保持较小回归集，动态capture、context变更或compiler升级时则重开调用序列验收。<!-- source-family:SF-2026-ARXIV-2604-08720 -->

### Hardware Fault Recovery 可以从 Bit-exact 降为 Bounded-value

传统 ECC 试图恢复原始 bit，在控制状态、索引或高敏感参数上仍是最清楚的正确性合同；但它的冗余与解码成本会随保护强度增加。神经网络张量的部分数据允许小幅数值偏差，却不能容忍任意 bit flip 把指数位或高位改成极端值。一条受限分支先由数据计算 Range Identifier（RID），再按 RID 生成并保存 ECC 冗余；显式 RID 随后丢弃。读出时从受损数据重新生成 RID、结合冗余解码，在无法 bit-exact 恢复时把结果替换为该范围的代表值，从而把合同改成 bounded approximate recovery。

该机制证明的是指定 fault model 与张量范围下的有界恢复，不是 kernel 数值误差的在线检测，也不包含“超界后局部重算或自动提高精度”的通用执行路径。它用更少保护开销换取非 bit-exact 结果，并新增 RID 重建错误、范围失配、敏感张量误分类与多错误累积风险。范围无法稳定校准、数据不具容错性或请求风险较高时，应回退完整 ECC、冗余校验或重新执行；部署验收仍要把硬件 fault injection 与模型质量共同测量。

<!-- source-family:SF-RANGEGUARD-EFFICIENT-BOUNDED-APPROXIMATE-ERROR-CORRECTION-FOR-RELIABLE-D -->

## Build-time 与 Runtime-time

更稳定的理解是把系统拆成两个阶段：

```text
model/checkpoint + config
-> conversion / build / optimization
-> engine or runtime-loadable artifact
-> executor
-> in-flight requests and KV state
```

Build-time 选择模型结构、precision、plugins、parallel mapping 和硬件适配；runtime-time 管理 requests、batch、KV Cache、sampling、streaming 与 collectives。具体版本可能把更多工作移到运行时，但“静态资产 identity”与“动态 request state”的区别不会消失。

这里的 parallel mapping 是 inference build/runtime 的选择，不是训练 layout 的
原样继承。一个以 ZeRO、training TP/PP/EP 保存的 checkpoint，可以在
consolidation/resharding 后构建成另一种 Serving topology。转换器必须从
global tensor identity 出发，而不是依赖源 rank 文件名；目标 artifact 还要
重新验证 logits、量化质量和多 rank collective correctness。

可部署 artifact 至少应绑定 model revision、tokenizer、quantization semantics、module mapping、structural rewrites、build/runtime version、kernel requirements、GPU compute capability、parallel degree 与支持的 shape/context limits。否则一次升级后即使 engine 能加载，也无法说明数值、graph semantics 和性能仍与原验证相同。

比如四行图可以固定输入缓冲的地址，不能固定哪四个位置仍有效。若本轮只提交了部分候选，下一轮只需一行，运行时就要切换到支持该形状的计划，或在约定允许时补齐并更新有效位、位置与写入映射。无效行即使不返回 logits，也不能覆盖已提交 KV。静态计划说明哪些写入有实现，真正允许哪些写入还取决于本轮请求状态。

同一个进程能看见的 GPU，不一定都参与某个算子。执行计划至少要分清三组设备：进程可见、配置为正宽分片、切块后实际承担行区间。用所有可见卡中的最低计算能力选内核最保守，却可能被不参与的旧卡挡住；若按实际参与集合选共同指令门槛，任何承担工作但不满足门槛的设备仍须走兼容路径。[早期 llama.cpp 的 CUDA 分派修订](https://github.com/ggml-org/llama.cpp/commit/4329d1acb01c353803a54733b8eef9d93d0b84b2)只用配置正宽缩小判断范围，并未验证每次算子的实际参与者。

两者为什么不能互换？切块时把分片边界向下对齐，配置正宽可能变成空区间；反过来，配置零宽的末卡也可能拿到未对齐的尾行，因为它的上界取实际总行数。内核分派要核对按 shape 生成的实际行区间，还要单独验证 stream/event 等待保护的依赖。精细分派有额外的布局检查与回归成本；无法验证时，保留该路径已验证的兼容实现。这里是 llama.cpp 的历史例子，不是 TensorRT-LLM 的实现声明。<!-- source-family:SF-2023-GITHUB-GGML-ORG-LLAMA-CPP-4329D1A -->

### 编进图中的 Collective 需要全组生命周期

当 collective 被编进 execution plan 后，它不再只是外部 launcher 的背景条件。每个 rank 仍拥有 local engine、
execution context、stream 与 buffers，但 collective progress 由整个 communicator group 共同拥有：所有参与 rank
必须以相同 order 进入对应 enqueue，communicator lifetime 必须覆盖 context lifetime，少一个 rank 就可能让其余
rank 无限等待。

```text
network graph + rank/group/root collective spec
→ per-rank engine build and compatible artifact set
→ communicator creation and lifetime binding
→ all-rank ordered enqueue / progress
→ group result or coordinated abort/rebuild
```

Graph-native collective 让 build-time optimizer 看见 communication，并支持 context-parallel Attention 等映射；
代价是 rank-synchronous failure、support matrix、NCCL/runtime version、cold initialization、engine duplication 与
hang diagnosis。TensorRT 11 的 official multi-device support 为这一 contract 提供版本化证据，不证明自动
partition、elastic membership 或 partial-rank recovery。单卡 engine 与外部 orchestration 在模型放得下、异构
设备、故障隔离或 unsupported precision/build 优先时仍合理。

让collective进入图之后，还可继续选择何时交付一块已完成的结果，而不总等整个attention层计算完。若各head使用同一份完整序列QKV并可独立计算，可在一个head结果就绪后提交对应交换，与后续head计算流水；最终再把按head到达的物理顺序还原为下游需要的global-head顺序。[PipeDiT的受限执行分支](https://arxiv.org/html/2511.12056v1#S3)保留的是原attention依赖，不复用上一步stale输出。Head/序列身份、mask和rank交换顺序必须共同固定，下游混head投影仍须等待完整结果；本地event不能替所有rank的完成证明。抽象排列正确也不说明permute后的view可直接零复制执行，stride、物理重排和数值回归仍由实际backend验收。

同一execution plan还可把不同prompt的阶段分到两组设备，让前一prompt的VAE解码与后一prompt的DiT去噪重叠；decoder空闲时再借它计算无需DiT权重的attention子核，忙于解码则回原分组。这用跨组latent、QKV/结果搬运、队列及有限借用状态换利用率，改善十prompt总完工时间不等每个单请求都更快。阶段平衡只在对应服务时间、并行效率和互连假设下成立，省掉通信的估价不能直接成为最优分组；小工作量、head不整除、队列积压或弱互连都可能使单组件反慢，分开权重后显存峰值也未必低于offloading。应将warmup/drain、布局转换、所有通信和实际并发/质量一起计时；净收益或状态支持不稳时，保完整层结果后交换、静态分组或已验同驻/offload路径，不由局部重叠批准bitwise一致与通用SLO。<!-- source-family:SF-2025-ARXIV-2511-12056 -->

### 动态约束可以预编译表示，不能丢失请求版本

Constrained decoding 还提供一个从动态 pointer structure 到 accelerator-friendly state machine 的例子。逐请求
trie traversal 控制清楚、增量更新自然，却包含分支与 pointer chasing；把 trie/vector constraint 编译成 dense
transition tables，可以让同批 requests 用向量化 gather/update 推进：

```text
constraint artifact / trie
→ compile immutable transition representation
→ pin representation version to request
→ vectorized state update per Decode step
→ rollback or finish under the same generation
```

这种执行映射用内存和 compile/rebuild 成本换 regular access；动态约束、高 sparsity 或频繁 schema 更新时，原始
trie/FSM 仍更合适。STATIC 的实验支持受限 constrained-decoding workload 中的 vectorization，不证明其表示适合
任意 grammar，也未自动解决增量 publication、request pinning 和 failure rollback。

### Startup overlap 必须守住 Graph-visible Storage Identity

最直接的启动流程是先把真实 weights 完整加载、转换和放置，再初始化 runtime 并 capture CUDA graphs。它把
artifact commit 放在 graph construction 之前，状态边界清楚；代价是 checkpoint I/O、page-cache staging 与
graph capture 串行支付。模型和 capture 成本同时增长后，可以把 storage staging 与 graph capture 重叠，但不能
简单地“先用假权重 capture、稍后换 tensor”：captured graph 可能已经绑定 tensor object、data pointer、shape、
stride、dtype、device 与 storage offset。

更安全的演进是：

```text
load real weights, then capture graphs
→ prefetch checkpoint pages, then load and capture serially
→ allocate final storage and capture with compatible sentinel values
→ stage checkpoint pages concurrently
→ commit real weights in place
→ verify graph-visible storage identity
→ synchronize, join staging lifecycle and enter serving barrier
```

这里至少有三个不同 owner：checkpoint loader 拥有 shard resolution 与 page staging，model runner 拥有最终 tensor
storage，graph runtime 拥有 captured pointer contract。Overlap manager 只能改变这些阶段的排序，不能转移最终
weight identity 或跳过 post-load processing。若目标 loader、mmap path、model family、precision、TP degree 或
checkpoint source 不在已验证矩阵中，显式回退到 serial path 比静默 overlap 更安全。

SGLang v0.5.18 的 opt-in 路径为该 contract 提供了版本化案例：它把 safetensors pages 搬入 OS page cache 的工作
与 CUDA graph capture 重叠，真实 weights 仍在 capture 后原位 commit，并在服务前检查 storage identity。其
Qwen3-32B BF16、H100、TP1/TP2、local-NVMe、三次采样结果只能说明该受限路径的启动时间；不证明 NFS、其他
loaders、量化模型、不同 GPU 或更大 TP 会获得同样收益。该路径还把 cancellation、join、barrier ordering 与
startup-terminal failure 变成新的 lifecycle contract；当 overlap window 小、storage 已热或验证矩阵不足时，
serial startup 仍是更稳健的分支。

同一进程重放时，一种替代方案是固定图里引用的设备端指针槽，而不是把每批外部输入都复制到固定的 payload 地址。[PyGraph 的受限分支](https://arxiv.org/html/2503.19779v1#S5.SS3)每次重放时，在 kernel 消费前把新地址写到固定槽，能消费间接地址的 kernel 再从槽取实际输入。调用方仍要保证更新先于消费、指向的对象活到最后一个使用者；同一外部输入被 Triton 与非 Triton 库 kernel 共用时，该实现保守地禁用对该输入的间接寻址，而不是只在已观察到 mutation 时才禁用。对大对象，少一次设备内数据复制可能划算；对象很小或链路高延迟时，主机上传指针反而会更慢。把未捕获执行、普通固定缓冲图、间接图放在同一工作负载下计时，连同捕获、槽更新和回放摊销一起比较；不支持间接、无法证明生命周期或净收益为负时，仍用原路径。<!-- source-family:SF-2025-ARXIV-2503-19779 -->

### 跨进程恢复 Graph 要恢复 Execution Context，而不只保存拓扑

上面的启动重叠仍在同一进程里维持最终 storage identity。若要把离线 capture 结果交给新进程，保存节点和边还不够：kernel 参数可能嵌入设备地址或库的 opaque pointer struct，节点还引用该进程加载的 kernel function。重新分配 weights/KV 后照搬拓扑，会得到形状正确却地址失效的图；逐 kernel 手写参数修补在执行栈稳定时可行，但私有布局、新 kernel 和不同层结构会使它脆弱。

一个条件性恢复分支把 execution context 与拓扑一起归档：离线记录单调的虚拟地址分配、capture 期间临时 allocation、实际 kernel binary 及其 hash/function-name 身份；新进程保留同一虚拟地址范围并重放必要 allocation，加载对应 binary 后再解析 kernel handle。这不是从地址猜 tensor，也不是冻结整个 worker 的活跃请求；weights、KV 内容及通信组仍要按各自 owner 正确建立。固定 KV pool 与相容的分配序列是该方法成立的前提，地址占用、库/driver/模型变更或分配路径偏离时，应重建 archive 或回退正常 warmup/capture。这里的兼容验收是由机制推导的工程要求，不是所有变化都已被作者验证自动恢复。

多个 batch shape 可以只共享**拓扑相同**的 executable template，再按目标 shape 更新节点参数；节点类型、依赖和影响执行的 attributes 都属于这个等价条件，不能只比节点数。跨 rank 共享更窄：只有 SPMD ranks 的执行结构相同，才可在离线用通信 stub 记录模板，部署时绑定实际 rank、communicator 和相应设备状态。不同 pipeline stage 并不自动属于同一模板，stub capture 也不是多 rank collective correctness 的验证。Graph runtime 拥有 archive/context 重建，model/communication owner 提交真实状态；第50章的服务入口只有在二者都 ready 后才能接受请求。

这用一次离线 capture、archive 容量、确定性 allocator 和库拦截换取冷启动少做重复工作，同时引入 archive 失配、地址冲突、binary/driver 耦合与 lazy initialization 遗漏等失效路径。短启动、小模型、动态分配或频繁更换 backend 时，普通 capture 更透明；共享模板也不能替代端到端输出对照。Foundry 的 exact-v1 只在其 vLLM 0.11.2/PyTorch2.9/CUDA13.1、DGX H200/B200、所测 dense DP 与 MoE EP、固定 KV 大小和 batch 1～512 archive 下验证该分支；decode-only PD 的启动/TPOT及所测 token 一致不证明所有 serving 阶段、任意硬件或 PP 恢复。<!-- source-family:SF-2026-ARXIV-2604-06664 -->

### Quantized Artifact 的 Portability 必须包含 Scale Semantics 与 Kernel Path

同一 ONNX/权重文件、compile success 或 top-1 保持，都不足以证明跨 kernel、ISA、vendor compiler 的 INT8 行为一致。Execution plan 应联合绑定 artifact、scale semantics、integer kernel/ISA、compiler path、target hardware 与 behavioral/latency validation；runtime 静默忽略或重解释 scale 时必须 fail closed。<!-- source-family:SF-2026-ARXIV-2609-16085 -->

即使 scale 语义一致，整包的精度标签也不能替每个算子的类型检查。以视觉投影的卷积为例，lowering 先用 `im2col` 将输入图像的窗口展开成矩阵，再乘卷积权重。[llama.cpp 的一次转换修正](https://github.com/ggml-org/llama.cpp/commit/4d196981d4db79e0105b939eaa7ecd40385b721c)显示：该版 lowering 用卷积权重的类型确定展开矩阵的输出类型，尽管展开阶段并不读取权重的数值；如果权重随整包转成 BF16，它便可能要求 CUDA 路径写出该版不支持的 BF16 中间态。转换器对受影响张量保留 F16/F32，而不是假定 kernel 新增了 BF16 支持。因而发布验收要沿实际计算图检查关键张量的**存储类型、推导出的中间类型、最终 kernel 的支持范围**。局部保高精度会增加相对低比特制品的空间，兼容修正也不替代数值和实际设备回归。<!-- source-family:SF-2025-LLAMA-CPP-15367 -->

无论是 scale 语义还是中间类型，逐后端验证都会扩大 build matrix。前述 INT8 对照虽覆盖七类硬件，也只验证了有限设备与测量配置；没有行为等价证据时，应保留设备专属 artifact 或高精度 fallback。

### Semantic Portability 不等于 Kernel Portability

Serving runtime 可以跨硬件复用 request lifecycle、token budget、prefix index 和 batching policy，
但不能假设 CUDA/NCCL/Triton kernel、graph capture 与 memory path 原样迁移到 JAX/TPU。更稳定的
分层是：

```text
shared serving semantics
→ backend compiler / executable and shape policy
→ hardware-specific kernels / collectives / memory path
```

SGLang-JAX 是这个边界的版本化案例：上层复用 scheduler/RadixCache contract，下层改用
JAX/XLA、`shard_map` 与 Pallas，并为离散 batch shapes 预编译 executable。它获得跨硬件的产品
语义复用，却新增 graph-cache miss、shape explosion、backend parity drift 和双栈 profiling 成本。
CUDA-only、kernel maturity 或 feature parity 优先时，专用 GPU path 仍更合理；portability 来自
明确隔离变化层，而不是消除硬件差异。厂商 Blog 中的 TPU 数字不能与 GPU 路径做无条件比较。

后端预编译需要固定 tensor capacity，却不代表有效请求长度也固定。对有 tiled memory 和静态 vector-register compute blocks 的 TPU，可以把 ragged 维移出被硬件平铺的末维，增加 packing 维并合并 K/V，让有效页数据由动态 DMA 取得，再把 KV 更新与 Attention 流水线重叠。Compiler 的 layout assignment 仍可能重排投影后的中间张量，因而离线 weight reshape 不当然消除在线 preprocessing；plan 必须验证 custom-kernel 边界的真实 layout，并保留转换成本，而不只保存逻辑 shape。

启动时将最大 token/sequence 数作为 capacity envelope，padding 到静态 shape 可避免 JIT 重编译进入请求关键路径，但动态 DMA 不会消除静态 compute tile 的浪费。同一 capacity 下，不同有效长度分布仍需不同 decode、fixed-chunk prefill 或 mixed block 配置，调优与预编译应共同绑定该分布。受限 [RPA v1](https://arxiv.org/html/2604.15464v1) 的 TPU7x/Llama3-8B/BF16 测量只在足够长 context 或 prefill 饱和时取得高利用率；prefill preprocessing 仍占约2%～8%，其 d=128 MFU 分母还按50%最大MXU使用率调整，不能当成全芯片或全请求收益。高度 ragged、未覆盖shape或layout改变时，成熟 padded/general kernel 与重新编译验证仍是回退，不从历史后端吞吐演进推通用生产SLO。<!-- source-family:SF-2026-ARXIV-2604-15464 -->

算法结构也会决定 compiler 能否真正接管热路径。若 state update 具有固定大小、静态 control flow，并能
表达成 batched contraction、scan 或 einsum，runtime 可以把 recurrent state 注册为设备端 tree，并让 `jit`/
loop primitive 在 device 上连续携带；host 不必逐 token 发起 round trip。此时 `O(1)` state 来自算法类别，
compiler 的贡献是把这个边界落实为 fused executable：

```text
chunkable recurrence + static state shape
-> standard tensor/loop primitives
-> backend legality, tiling and fusion
-> device-resident recurrent state
```

这条 compiler-first 分支换取 backend portability 与较低的 handwritten-kernel maintenance，却依赖 compiler
maturity、static shape 和 primitive expression power。Data-dependent gather/scatter、warp-level synchronization、
early exit 或极端专用 layout 仍可能需要 custom kernel；固定 chunk、batch=1 或单 accelerator 的结果也不能
外推 continuous batching。因而正确关系是 `Layering / Dependency`：算法先暴露合法的编译面，compiler 与
custom kernel 再按 workload 分工，而不是前者普遍取代后者。

#### Backend 能力必须贯穿 Build、Dispatch 与 Metadata

硬件 portability 也不能只增加一个 fallback kernel。Architecture-exclusive symbol 可能在 build/link 阶段
失败，package installed 不等于 device capability，indexer、attention backend、paged-KV metadata 与 graph
capture 还可能分别不兼容。因而 portable backend 的最小 contract 是：

```text
build guard
→ runtime capability dispatch
→ indexer/logits kernel
→ attention and numerical merge
→ metadata / graph compatibility
→ long-sequence correctness tests
```

专用 backend 在支持硬件上可能更快、更成熟；portable Triton path 以更大 test matrix、JIT、数值 merge 与
address-width failure surface 换旧硬件可执行性。未合并 PR 只能作为 Experimental mechanism evidence，不能
写成当前框架保证；无法承担验证成本时，明确拒绝加载优于静默 fallback。

### 条件化机制分支与共存边界

接下来改变同一个条件：运行时还能决定多少工作不执行？预测专家位置只影响预取，猜错了可以按真实路由重取；复用旧输出或提前退出可能改变计算结果；执行介质若不支持在线判断，有些选择就必须在构建时确定。分别看每条路径能否回到原结果、要保留什么状态。

### Diffusion Decode Granularity 也是运行时调度状态

固定 denoising chunk 便于编译与容量规划，但负载变化时会在并行度和响应时间之间失衡。Serving engine 可以把当前队列、饱和度与剩余步骤作为控制状态，动态选择本轮更新粒度；executor 拥有可执行 chunk，scheduler 只提交满足 memory 与 latency contract 的计划。收益是适应运行负载，代价是调度开销、cache/state 一致性与尾延迟振荡；稳定离线 workload 仍适合固定粒度。现有证据绑定披露 diffusion LLM、A100 与负载，不能外推为通用 SLO 改善。

<!-- source-family:SF-2026-ARXIV-2605-24832 -->

运行时改变 chunk 之外，还有适合固定 diffusion 部署的**离线预算分配**。先学习不同 layer、denoising step 和候选稀疏率对应的重构代价，再在共同稀疏率/跳算预算约束下选择各位置的稀疏率，使预测重构代价尽量小；训练可从保留 full step 的 warm start 进入联合 layer/step 分配，最终输出静态 sparse schedule。Token ranking 是可替换的执行组件，求解器并不拥有质量真值；动态规划最优仅针对预测代价和离散候选空间。<!-- source-family:SF-2026-ARXIV-2604-03674 -->

这条分支把控制开销前移到校准训练与 build-time，不是推理中每步重新求解。它增加 teacher/student 训练、配置管理和模型迁移成本，预测更细也可能使实际质量更差；所测图像/视频模型有 FID 退步，Wan 方法设置与结果表的 step 数也不能合并为同一条件。只有目标模型、step 数、精度和质量 slice 验收后，静态 schedule 才能进入 engine；缺少稳定校准或 workload 经常变化时，固定较保守稀疏率/full attention，以及前述运行时 chunk 调度，仍是不同责任的共存分支。

静态预算也可以分配 activation 位宽，而不只分配跳算率；同一 diffusion 模型在不同任务和 denoising 阶段，对量化扰动的敏感性可能不同。可用代表性无标签 prompt 保存全精度参考轨迹，在相同状态重放各候选位宽，按局部分布偏移及后续影响构造校准代价，再在平均 bit 预算下选择每个时间窗口的精度。[受限任务/时间量化研究](https://arxiv.org/html/2610.31198v1)的动态规划只对有限候选与可加 surrogate 最优，不对真实非加性任务指标最优；平均 bits 相同也不等硬件 latency 相同。校准数据、全精度参考、所有候选重放、物理格式与 kernel 切换都计费，生成粒度或任务分布改变须重验；部署收益未验证或质量退步时，保留统一位宽和更保守高精度，不把量化预算直接换成能耗/速度保证。<!-- source-family:SF-2026-ARXIV-2610-31198 -->

### 同一 Timestep 的跨迭代缓存是一条近似执行分支

固定 diffusion schedule 还可以暴露另一种复用机会：并行时间积分在迭代求解时，可能反复请求同一个 timestep 的 denoiser。缓存该 timestep 的 latent 与预测输出，仅在新 latent 与缓存 latent 的距离超过阈值时重新计算，可以减少重复 UNet 调用；但缓存阈值与 solver 收敛阈值负责不同判断，不能共用一个“已收敛”标签。即使 solver 保持原更新公式，复用近邻 latent 的预测也已引入近似，不保持原轨迹精确等价。模型、conditioning 或 timestep 语义改变时使缓存失效，是部署正确性的要求。

收益必须跨过 hit 检查、协调和通信的开销；较保守的阈值可能减少网络计算次数却让墙钟时间更长，较宽阈值则可能损害质量。[ParaAnya 在固定 SD1.5 图像生成上的对照](https://arxiv.org/html/2609.36522v1)将同资源缓存/未缓存比较与多 GPU 对单 GPU 比较分开；后者不能当作免费算法收益。有限 CLIP/LPIPS 结果不证明所有感知质量或并发 SLO。负载变化快、命中少、通信昂贵或质量敏感时，未缓存求解和更小并行窗口仍是共存基线。
<!-- source-family:SF-2026-ARXIV-2609-36522 -->

### Diffusion Block 内的 Expert Stability 可以变成受限 I/O Hint

普通 MoE offload 按每一步独立 router 结果搬运 experts，语义清楚，也能适应快速变化；在 block-diffusion 推理中，若同一 block 内相邻 denoising step 的 expert activation 足够稳定，runtime 可以把这个 temporal locality 编译成 prefetch/retain hint，减少反复 host-device I/O。Router 仍拥有真实 activation，cache manager 只能基于版本化预测保留或预取，不能把历史 expert set 当作正确路由。

该分支以 expert cache、预测错误与额外调度状态换 I/O 降低；block 边界、prompt shift 或 routing entropy 上升时会误预取并挤占热 expert。无法观测稳定性或模型不是所测 diffusion-MoE 时，应回退逐步 routing/offload。`arXiv:2605.20179v1` 的 §3、§4 与 §5 只支持其 LLaDA2.0、block 内 activation stability 与有限硬件实验，不证明 causal decoder、其他 MoE 或生产并发中的通用收益。

<!-- source-family:SF-2026-ARXIV-2605-20179 -->

### 提前退出与动态深度必须保留未执行状态的边界

固定完整深度让每层历史状态都有明确来源；提前退出或跳层把它改成近似的条件路径。退出 sensor、训练目标和缓存有效性必须对应，不能把少执行若干层直接换算成等比例时延或同质量结果。

例如位置 `t` 只算到第 6 层，位置 `t+1` 却进入第 7 层。若第 7 层要求读完整因果历史，此时并没有第 7 层在 `t` 的 K/V。给它留了页也没有值。若要按原模型继续，须能从保留的中间状态补齐所需计算，或重算相关前缀；即便补齐缓存，也不能撤销先前已交给用户的近似输出。若计划允许缺项或用替代值，则连后续步的质量也要一起验。

Early-exit 把两阶段边界向训练目标再推进一步。事后在若干 layer 上蒸馏 classifier，适合固定 exit head 和近似任务；当 runtime 的退出条件是 hidden state 已收敛、增量收益不足或 SLO budget 用尽时，训练目标若没有塑造与该 sensor 一致的中间表示，exit policy 会在未完成推理时过早提交。更完整的 contract 是：pretraining/fine-tuning 明确优化可用的中间状态，build artifact 绑定 exit head/sensor，runtime controller 只提出退出，最终校验按任务风险决定是否接受或回退 full depth。

这条路径用额外训练 loss、多个中间输出和 calibration/drift 监控换平均计算节省；它不证明浅层输出与完整深度等价。高风险生成、分布漂移、校准不足或 backend 不支持稳定中间状态时，完整 depth 仍是默认；early exit 只能作为受 SLO 与 evidence 约束的执行分支。

<!-- source-family:SF-LEAP-EARLY-EXIT-PRETRAINING-CONTRACT -->

退出条件也可以来自模型外部，而不必等当前 hidden state 或 prefix scorer 给出信号：先按任务离线测各层经同一分类 head 读出的准确率，保存达到完整深度经验均值的最早出口，再让导航或地图预测的场景选择这份固定配置。这样把“该任务在哪层停止”与“当前应消费哪个任务配置”分开，适合有可提前获得场景先验的受限分类负载；它不要求重训主模型，也不是逐帧置信退出或逐 token 跳层。校准数据、任务定义、出口/readout 与场景到配置的映射必须一起标识，不能让一份外部先验直接获得输出正确性权限。

[受限导航条件退出研究](https://arxiv.org/html/2510.01795v1#S3)只支持这条接口及局部质量/时延取舍：校准平均准确率不低于完整模型，仍可能交换失败样本，且实车计时表没有同表质量与道路安全结果；固定比例删层对照也未隔离导航预测自身的收益。地图陈旧、突发对象或多任务冲突会改变配置适用人口，不能把场景预测当当前视觉事实；完整逐层校准、地图/相机与配置切换、视觉编码和剩余解码仍付费。先验、校准身份或独立质量验收不合时，应保留已验证的固定路径或完整深度，并由物理行动系统独立约束执行；这是部署要求，不是原文已实现未知场景回退或安全保证。

<!-- source-family:SF-2025-ARXIV-2510-01795 -->

提前退出只决定何时停止向更深层推进；另一条条件计算分支允许不同 token 穿过不同的中间层。固定首尾层后，可以用首层 KV 汇总当前 prefix，由 scorer 与离线 prior 提议在给定层数预算内执行哪些中间层；预算未指定时，另一个训练过的 predictor 再提出执行深度。模型权重没有因此消失，层数比例也不是 wall-clock SLO。Planner 拥有路径选择，runtime 仍须明确每层每个历史 token 的 KV 是否真实产生：路径改变后，先前跳过的层没有可直接复用的完整历史，不能把“现在重新选中”当作 cache 已经有效。

这比固定浅层或固定跳层更灵活，却增加 router、gather/scatter、异路径 batching 和缺失状态管理成本。[受限动态深度实验](https://arxiv.org/html/2606.09514v1)使用零向量标记未执行状态、保持全部权重驻留，并不恢复与完整深度相同的 KV 或减少权重显存；轻剪枝可能被路由成本抵消，固定路径在 Decode 中仍可能更快，较难推理任务也会显著退化。缓存补全、路径分组或受限重算必须另有正确性与质量证据，不能从这一实验推定已经实现。若跨请求路径不兼容、质量下降或节省不足，应回退经验证的固定路径或完整深度；具体 KV 有效性与留存状态由[第45章](./45-why-kv-cache-speeds-up.md)接手，不让动态 scorer 获得正确性授权。<!-- source-family:SF-2026-ARXIV-2606-09514 -->

动态深度与低比特量化叠加时，执行率不是可以独立相乘的节省项。原训练若只约束平均执行比例，router 可能固定跳过少数层，丢失替代路径的训练经验；一个分支用 entropy 维持训练 path diversity，再在 PTQ 后调整全局 execute threshold，用更多层执行补回部分量化质量。它改变的是探索覆盖与低比特误差的联合控制，不意味着每个 token 的少执行都同样耐受量化。<!-- source-family:SF-2026-ARXIV-2602-10431 -->

[必要量化/执行率对照](https://arxiv.org/html/2602.10431v1)中，PPL 恢复常伴执行率上升，单 A6000 的 W4 配置也可比原动态层模型更慢；不能把名义少层或4-bit推为同质量/同FLOPs免费恢复。部署 threshold、router、路径与量化 artifact 应一起验收，原文 threshold 分支展示有歧义，不照录为可执行公式。缺少路径覆盖、回归退化或总成本无净收益时，完整深度、更高精度与已验证固定路径继续成立，KV 缺失状态仍按第45章处理。

### 密文执行将在线控制权前移到离线计划

加密执行会进一步改变 layout 的合法性与通信轴。普通 tensor parallel 可以按数学维度切分；同态 ciphertext 还受 slot packing、RNS modulus 分片与加密算子语义约束。一个受限 Transformer 执行分支先满足 modulus-chain dependency 的一致放置，再在这个前提下保持 token coherence，按这组严格层级联合安排 slice reduction、operator reorder 与跨 GPU 通信；它不是两种布局可任意互换，也不是把明文 graph 的切分原样搬入密文。Compiler 拥有这组物理计划，Security 仍拥有 key、明文边界与威胁模型；二者不能用一个“加密”标志替代。<!-- source-family:SF-2026-ARXIV-2604-03425 -->

这种共同编译用布局转换、密文容量、额外同步与复杂 toolchain 换取通信隐藏，不能推导加密推理已经接近明文服务。作者 CKKS/BERT-Base、2×A6000或4×A100的实验限长序列同态执行，2048输入的端到端成本仍很高；将 ASIC 方法移植到 GPU 的对照也未保留原 ISA/interconnect。密文布局、安全参数或硬件不匹配时，应保留单设备/静态加密计划，或在明确的信任模型下选择TEE、客户端执行等替代；本章不授予任何额外隐私保证，具体责任交给Ch72。

运行时检测与回退并非在所有执行合同中都可用。若加密推理要求计算电路不根据密文内容改变工作量，直接把明文侧的动态 early exit 搬过去就会破坏这一前提；近似预算可以改在离线分配：训练时为不同算子位置学习迭代深度的松弛分布，同时调整模型权重，随后为每个位置选择固定迭代次数，并在这一离散电路下继续适应权重。部署时所有输入执行同一位置预算，而不是在服务器上读取密文状态后决定是否退出。这里变化的是近似计算的控制权从在线请求迁移到训练与编译产物；低深度先验只是成本代理，不能直接充当实际 bootstrap 次数或端到端时延。

这种分支用训练、校准和权重—电路耦合换取较少的固定计算，但没有消除误差验收。训练中的范围限制不等于部署输入始终落在收敛域，部分非线性还可能在训练与部署使用不同实现；packing、密码参数和输入分布改变后，都需要重新验证。参数复用、训练预算不足或校准域不稳定时，较保守的固定近似仍更易审计；明文执行允许可靠检测时，在线 correction 仍是另一条成立的路径。单一小模型的 teacher-forced 加密链只能支持这种有限机制，不能证明自由生成质量、通用低延迟服务或密码安全认证。
<!-- source-family:SF-2026-ARXIV-2609-01730 -->

## 专用加速器首先是一份 Workload Contract

把 kernel、compiler 或 accelerator 设计成“更专用”，本质上是在押注未来 workload：
哪些算子占主导、权重和 activation 使用什么精度、状态驻留在哪里、scale-up domain
多大，以及软件栈能否稳定生成对应 execution plan。若模型结构变化快于硬件交付周期，
理论峰值可能无法转化为 production goodput。

下面是不同约束下的替代分支：先看算子依赖怎样暴露并行，再看指令、内存与数值单元能否消费它，最后回到 workload—软件—硬件的共同迭代。它们共享执行计划的验证原则，不构成一个专用器件依次替代另一个的技术谱系。

### 有序归约可以分段，但不能任意换序

先看两层半透明颜色，前层红、后层蓝，各挡住一半的光，背景为黑。红色贡献 1/2，蓝色只能透过前层剩下的 1/2，贡献 1/4。交换两层，红蓝贡献就会对调。要并行又不能换序，可以让每段返回一对数值：已经按不透明度加权的颜色 C、剩余透射率 T。前段 A 与后段 B 合并成 `(C_A + T_A·C_B, T_A·T_B)`。再接一段 D，无论先合并哪两段，D 的系数都是 `T_A·T_B`。这叫能重新加括号，不叫能交换顺序。

对前到后alpha blending，先在连续深度段计算局部颜色与剩余透射率，再用此前各段的透射率乘积组合颜色，可以把同一有序合成拆为局部工作，而不任意交换Gaussian顺序。[Vorion的受限3DGS协同设计](https://arxiv.org/html/2511.16831v1#S3)另以较大空间tile、Gaussian/pixel切换和梯度单元匹配不同阶段；深度分段用于渲染，不能直接套到逆序backward，实数恒等也不授浮点bitidentity或近似倒数无损。场景/排序、tile、截断与数值路径须共同绑定，外部FPGA、cache/DRAM和控制不能从芯片功耗消失。小原型实测、扩展布局仿真与更大系统推算须分列，不能拿同SIMT软件基线的倍率替GPU整机或生产SLO。全部预处理/排序、搬运、专用状态及图像/训练回归都付费；顺序、容量、质量或净预算失配时，保通用GPU、原有序归约或较保守tile，不由高局部能效批准任意场景与扩展规模。

<!-- source-family:SF-2025-ARXIV-2511-16831 -->

### 可编程专用阵列仍受容量与指令表达约束

专用化不必把每个非线性函数都焊成固定单元：另一条分支以整数多精度 PE 执行算术，以带地址生成与 load/store 的 memory cores 搬运数据，让编译器把 LLVM-IR 映射成各核静态 microcode，再通过显式 MOVE 与同步边界协作。它用局部寄存器、指令和路由状态换取线性/非线性 kernel 复用；可编程不表示任意动态图都能无代价映射，详细 compiler 算法和原语支持仍须另验。

[NX-CGRA 首版](https://arxiv.org/pdf/2511.17235v1)的证据是22nm/200MHz条件下的小 kernel gate-level simulation与综合，不是完整Transformer实芯或serving结果。softmax映射放不下时须分段、写回中间值并重载；片上cell area亦不能吞并外部banked L1，跨工艺/精度/内存的能效表不签普遍领先。配置装载、编译映射、同步、写回与最终模型数值回归都计费；形状、支持域或容量不合时，保固定函数单元、通用GPU/CPU或较保守的静态计划，不由局部PE利用率批准完整token延迟和能耗保证。

<!-- source-family:SF-2025-ARXIV-2511-17235 -->

#### 稀疏地址表达与预取要同时控制额外流量

稀疏矩阵的地址不规则，也可能先卡在ISA而非乘法阵列：若一次tile load要求各row同stride，多份可共同密化的稀疏计算仍须拆开执行。把每row的base地址单独放进向量，再由gather/scatter消费，能放宽这条表达限制，却增加地址制备和读取。[DARE首版的受限MPU分支](https://arxiv.org/html/2511.15367v1#S3)还为runahead的间接地址链保留较小私有寄存器，producer唤醒consumer、读完释放；这不是完整architectural checkpoint，也不由预取路径取得正常指令的提交权，alias、ordering与fault恢复仍须按真实实现另验。

预取也不能只追求看得更远：先发每条memoryinstruction的首个tentative uop，只有其latency被判为miss或地址producer需要临时结果时，才放开剩余row预取，可减少cache本来命中的冗余请求。该latency分类器不是cache真值，首row亦不代表所有row；更多队列或强制地址预取反而可能拖慢执行。原gem5/综合与cache模型只支持局部SpMM/SDDMM，所报较优配置还通过离线profile在GSA/full之间选择，不能当固定全开方案的普遍实机收益。地址/布局转换、profile、队列/临时寄存器/过滤器、冗余访存与全部质量执行回归均付费；块形状、地址链或净收益失配时，保普通strided路径、关闭GSA或更保守预取与成熟dense/sparsekernel，不由高PE利用或模型能耗倍率批准所有DNN和服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-15367 -->

#### 扩大 Cluster 之前，先处理 Bank 冲突与控制流阻塞

多cluster的专用化还会把控制流与bulk tensor流量带到同一shared memory。只增加端口标称带宽，不能消除多个cluster撞同bank；两bank交错先减少这种冲突，窄控制通路再以优先仲裁降低同步消息被长DMA burst阻塞的代价，而持续高优先流量必须受预算限制以免饿死bulk。[CHIMERA的受限实芯与仿真](https://arxiv.org/html/2606.02358v1#S2)分别支持窄读延迟与多cluster扩展，不能合称全系统已测：仲裁额度未完整披露，有限读延迟不授任意流量的WCET，局部TOPS/W也不替完整模型质量和端到端能耗。Bank映射、burst、仲裁与double-buffer费用须共同进入执行计划；容量/控制流不受约束或模型支持越界时，保留较少cluster、受控静态调度与通用路径，而不由峰带宽批准实时SLO。<!-- source-family:SF-2026-ARXIV-2606-02358 -->

### 专用非线性单元必须与模型的数值合同共同适配

专用单元也可以只接管attention的非线性，而不替代矩阵乘或完整模型执行。一个hybrid分支用Mach–Zehnder调制器的上升响应近似exponential，先以一段光强序列积分形成分母，再让第二段通过下降响应近似reciprocal；elementwise sigmoid分支则只需一段饱和响应。DAC/ADC格式、clipping范围、bias、积分与noise共同定义这份近似算子，非负性和norm相近不等exact Softmax或unit-sum，consumer需按对应transfer重新训练/校准。<!-- source-family:SF-2026-ARXIV-2604-09512 -->

[Electro-Optic单元的必要评价](https://arxiv.org/html/2604.09512v1)将器件波形测量与模型仿真分开：10GBaud/5bit序列不是实芯完整Transformer，受训GPT-2的lowbit结果也不能与不同步数noise配置合并为同预算。尤其受测高baud噪声高于模型可容忍区间，不能由快速波形推出可用高速度模型；noise公式口径未闭，只保校准/支持域，不发布唯一recipe。两段或一段编码、laser/RF/thermal/TIA/converters、模型重训与跨设备搬运全计费，410/205ns链估算不是完整GPU路径或服务SLO。格式、动态范围、noise或质量失配时，保留数字Softmax/sigmoid、已核fused kernel或重新校准/降低速度，不从单非线性估算签发全模型降本。

### Workload 变化必须反馈到硬件与软件共同迭代

MTIA 的连续代际是一个版本化案例：Meta 描述了 workload 从
ranking / recommendation 扩展到 Generative AI 后，HBM bandwidth、低精度格式、
attention / FFN acceleration、chiplet 复用、scale-up communication 与
PyTorch / vLLM / Triton 软件支持如何共同变化。长期有效的结论不是某一代芯片规格，
而是以下闭环：

```text
production workload profile
-> operator / memory / communication contract
-> modular hardware and kernel design
-> framework lowering and runtime integration
-> observability under real traffic
-> next workload revision
```

这是 `Layering / Dependency`，不是专用 ASIC 对通用 GPU 的必然替代。通用 GPU 在
模型快速变化、算子多样和生态成熟度优先时仍有优势；专用加速器用更高的设计与部署锁定
成本，换取目标 workload 上的效率机会。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06052:start -->
### Mixed Precision 可以共享乘法数据通路，但不能共享数值语义

为每种 INT/FP 格式保留独立 MAC，在格式少且资源充足时最容易证明正确；LLM execution plan 需要频繁切换精度时，固定数据路会浪费面积或周期。一条硬件分支把 INT 与 FP mantissa 统一到 shared integer-product datapath，再由 datatype-specific sign、exponent、accumulation 和 dynamic packing 恢复各格式语义。Compiler 选择 dtype/packing，datapath 执行乘积，数值 gate 仍要按算子和模型 slice 验收误差，不能把资源共享当作语义等价。

共享数据路提高 DSP 利用率并支持 cycle-level switching，却增加控制复杂度、累加边界和格式组合验证。现有证据只绑定 AMD Xilinx U55c、披露 formats/kernels 与仿真；component density 不等于 serving goodput，也不能外推 GPU/NPU。shape、dtype 或误差合同越界时，应回退固定精度 MAC 或成熟 backend plan。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06052:end -->

### CPU Decode 可以把模型依赖图改写为 Stage-major Dataflow

传统 layer-major Transformer 在 GPU compute-bound 路径上最成熟；CPU 或 storage-tier Decode 若被 weight bandwidth 支配，逐层读取完整权重会让 cache reuse 很差。一条受限 co-design 分支修改 inter-layer dependency，使 runtime 以 vertical stage-major 顺序复用 L2-sized weight tiles，并只流过已选 experts。它用模型重训、非标准依赖和复杂验证换取 weight locality；模型不可重训、GPU compute-bound 或 batch 足够大时，传统 layer-major 仍更合理。`arXiv:2608.23841v1` 的 TinyStories 与 30.9B CPU/disk-tier 结果只支持可行性，不证明主流 GPU、通用模型质量或任意 MoE 收益。

<!-- source-family:SF-2026-ARXIV-2608-23841 -->

若不希望改动模型的层间依赖，还可以保留顺序层语义，把同一层权重的复用移到多请求batch与近缓存执行：一条[受限SRAM设计](https://arxiv.org/html/2509.25853v1#S3)在线为少量weight建立子集和LUT，再按activation的bit-plane查表、shift/add，并让LLC双缓冲交叠下一块权重搬运与当前块计算。表含指数数量的子集，较大的组合不一定更快；在线建表需由batch摊销，离线预建则增加驻留体积，低流量仍可直接用原CPU/GPU算术。相同activation pattern的结果复用还须绑定weight/LUT、位宽与失效条件，不能由hash命中跨表重用；转置、重/解量化、数值转换与动态KV也须各自验收，不从局部LUT设计推出完整signed浮点转换正确。这条路径需要C-SRAM、数据供给/地址映射及新指令，不是现货CPU的软件加速；现有证据是校准CPU基线上的gem5与指定工艺估算，非新硬件实硅或通用采购优势。完整DRAM/NoC搬运、建表/缓存、类型转换、硬件面积与质量回归都计费，batch、格式或净收益不合时回原顺序层、常规量化kernel和已验存储路径，不以局部decode吞吐批准全请求SLO。

<!-- source-family:SF-2025-ARXIV-2509-25853 -->

### 层间依赖也可以成为受限的并行分支

常规 decoder 严格按层推进，因为后一层消费前一层完整 hidden state；这种顺序执行正确、稳定，也最容易与 kernel fusion 和 KV 生命周期对齐。另一条实验分支把整条 hidden-state trace 写成 nonlinear residual equation，再用 structured Newton-style correction 并行更新多个层。它改变的不是 tensor parallel 的切分维度，而是把“层序列”从既定控制流变为待收敛状态。

潜在收益是暴露 layer parallelism；代价是 correction 迭代、Jacobian/近似结构、额外激活状态与收敛失败。残差不降、数值条件恶化或 correction 成本超过顺序执行时，必须回退标准 layer order。现有 exact-v1 只支持其披露模型、近似、任务和硬件上的实验结果，不证明任意 decoder 都能保持质量、降低端到端尾延迟或适合生产 serving。

<!-- source-family:SF-2026-ARXIV-2605-17842 -->

### Software-defined Dataflow 仍需明确 Placement Authority

Thread-centric accelerator 把大部分调度隐含在硬件；software-defined locally accessed dataflow 则让编译器显式安排数据移动与局部执行，引入可编程 data-movement engine。它可能让 layout、placement 与通信更贴近模型图，却把正确性和性能责任转给 compiler schedule、memory dependency 与 fallback；通用 kernel/线程模型在动态 workload 和 portability 优先时仍成立。`arXiv:2608.24664v1` 可支持 Maia 200 的架构与 placement 思路，但 10,145 TFLOP/s FP4、7 TB/s HBM、750W 等是厂商披露，不能作为跨系统优势证明。

<!-- source-family:SF-2026-ARXIV-2608-24664 -->

### 矩阵重结合先核归一化语义，再比较 Data Movement

令此处 `N` 为序列长度、`d` 为同宽 Q/K/V 的 head dimension。在 PIM 上直接 materialize `N x N` attention intermediate，会引入较大的跨 bank traffic；RED-PIM 的分支先分别对 Q 与 K 的转置按行 softmax，得到 `Q_bar`、`K_bar`，再计算 `Q_bar * (K_bar * V)`，以 `d x d` 聚合替代 `N x N` 中间量。它在固定 head 宽度与给定 bank 划分模型下减少通信，但不等于标准的 `softmax(QK^T/sqrt(d))V`。结合律只保证改后算子内部 `(Q_bar*K_bar)*V = Q_bar*(K_bar*V)`；不能越过原 softmax，把模型替换写成纯数据搬运优化。

把维度缩到 1 就能看出差别。设一条查询为 0，两个键为 0 和 ln 3，值分别是 0、1。原算子的两个点积都是 0，读出 1/2。改后查询只有一个通道，归一化后必为 1；键在两个位置间分得 1/4、3/4，读出 3/4。即使所有乘法都精确，两个结果也不同。

专用组织和模拟结果不能外推 GPU 或现有 PIM 产品；运算重排还会改变舍入、layout、bank capacity 与同步。Execution plan 必须分别验证对声明算子的数值一致性、替换后的模型质量、bank/interconnect 约束和端到端 workload；要求保留原 softmax Attention、质量或执行条件不满足时，仍保留原算子与已验证的 dense GPU/PIM path。

<!-- source-family:SF-2026-ARXIV-2607-21731 -->

设备的配置等待也属于算子依赖，而不只由乘加次数决定：若一个矩阵须先写入可调阵列，直接计算可能等动态中间量产生后才开始配置；在softmax之前按实数代数重新结合乘法，可让部分待配operand改为开始时已有的输入或权重，再交给分块流水线。[受限混合光电分支](https://arxiv.org/html/2507.07044v1#S3)由此把operand就绪、阵列setup与中间物化分开，不是把softmax移过乘法，也不保证新结合顺序减少总FLOPs、buffer或调谐。新的中间宽度、chunk累加、ADC/DAC格式、电子非线性与量化/噪声必须进入plan并验真实输出；先删patch还会改变模型可见支持，selector的box监督和迁移质量不能由跳过比例认证。器件测量、混合电路/架构估算与完整模型质量是不同证据，全部配置、转换、存储、selector训练和回归均计费；数值、支持域或净预算不合时，保原结合/显式中间量、数字kernel与不裁patch路径，不用更短等待或局部器件效率批准无损与端到端硬件收益。

<!-- source-family:SF-2025-ARXIV-2507-07044 -->

内存侧执行还受原生指令集约束，不能把矩阵语义直接当作硬件已支持的操作。若 SIMD lane 之间没有 reduction，一条受限分支将内积式乘法改成逐列外积累加，让不同lane保存不同输出行；tile与accumulator不一定是独立物理寄存器，也可分别映射到内存区域，由逻辑寄存器到地址的表驱动微操作。这使部分FP16矩阵指令能够留在HBM-PIM内部完成，却没有补出缺失的max/min、比较或widening支持。地址重映射与真正的数据布局变换必须分开验证，不能把所有transpose或packing都宣称为免费指针更新。<!-- source-family:SF-2026-ARXIV-2604-27808 -->

省去外部reduction会转移瓶颈，而不是消除搬运：标量广播、寄存器装载与MAC之间仍可接近一比一，固定lane宽度会使小tile闲置，短循环又难摊销setup。[AME映射与原型测量](https://arxiv.org/html/2604.27808v1#S3)限单pseudo-channel的Aquabolt-XL、FPGA总线侧计数和host端指令模拟，并非已集成RISC-V处理器或完整LLM服务；多通道扩展、数据预处理、缺失算子与端到端质量/时延都需另验。ISA、布局或净成本失配时，保留host/reduction单元、普通数字矩阵kernel与原执行计划。

### 数学表示决定 state materialization 与异构硬件划分

矩阵化 state-space duality 便于训练和 dense accelerator，却可能 materialize 大中间量；代数等价的 streaming recurrence 可以让 dense projection 留在 in-memory units，而把有序 state update 交给专用 stream engine。优化对象因而是“同一模型计算采用哪种状态表示”，而不只是把算子搬到新硬件。

模拟/专用 accelerator 假设没有证明可制造性或通用端到端 latency，递归顺序、数值误差、fabric 和 state lifetime 都是新增约束。只有 reference equivalence 与真实 workload 通过时才采用；成熟 GPU 路径仍是兼容、调试和故障回退。

<!-- source-family:SF-2026-ARXIV-2607-22022 -->

固定低位线性计算还可把算术换成离线表，但表容量、索引和搬运会成为新的主成本。一条[受限DRAM-PIM路径](https://arxiv.org/html/2604.04523v1#S4)将多operation合并到LUT，host生成排序activation及permutation，PIM用reordering LUT保持weight与输入配对，再按当前activation选择canonical/reordering列slice，搬到小SRAM跨weight rows复用。Packdegree会使表容量指数增加，不能只按lookup次数选；host转换、输入load、residualindex和buffer占用都须计入executionplan，LUT-only模型也会漏真正瓶颈。所测UPMEM与低位模型合同不授所有硬件或高bitwidth优势，适配baseline不是与原设备公平直比。Reuse、容量、格式或净收益失配时，保留较小buffer-resident表、普通算术/量化kernel与原placement，不由省乘法批准端到端低延迟。<!-- source-family:SF-2026-ARXIV-2604-04523 -->

### 异构执行计划要按算子的数据移动特征分配位置

Attention、状态空间层与 MoE 的瓶颈并不相同：有的受复用和带宽约束，有的受稀疏权重搬运与路由约束。统一把它们放到同一计算层会让局部 kernel 优化被跨层数据移动抵消。执行计划应以算子状态、可复用性、互联成本和回退路径决定 placement；near-memory 或专用单元的模拟结果只能说明一个候选 operating point，不能替代真实硬件上的端到端验证。
<!-- source-family: arxiv:2608.22613v1; semantic-body-binding: heterogeneous-operator-global-placement -->

### KV 可以成为 Packetized Fabric State，而不再属于单个 Accelerator

单卡 runtime 把 KV 视为本地 SRAM/HBM 地址，路径最短且一致性简单；当 decode state 超过单 accelerator 容量或多个 compute tile 需要共享时，可以把 KV request/response packetize，经片上网络访问独立 memory tiles。此时 execution plan 必须同时拥有 KV block identity、destination、credit/flow control、ordering 与 backpressure，compute kernel 不能假设 load 一定本地命中。<!-- source-family:SF-2026-ARXIV-2609-19207 -->

共享 fabric 提高容量与复用，却增加 packet latency、NoC contention、head-of-line blocking 和故障域；作者 architecture/simulation 不证明商品 GPU、任意模型或生产 tail latency。工作集可常驻或流控无法闭合时，应回退本地 KV、显式 sharding 或 host tier，而不是把远程状态当透明内存。

### Static Denoising Schedule 才允许更激进的 Engine Co-design

Diffusion workload 的 shape、step count 和 memory access 若在部署前固定，VLIW/专用 engine 可以把控制流编译进 schedule；但 synthesis 或局部 place-and-route 只证明组件可实现，不能替代真实 denoising trajectory、full-chip timing、memory stall 与数值质量验收。<!-- source-family:SF-2026-ARXIV-2609-16244 -->

专用化换来吞吐和能效潜力，也牺牲动态 shape、模型迭代与故障回退。schedule 或 model revision 改变、full-chip P&R 未闭合时，应回退可编程 GPU/compiler path；作者 accelerator 设计不能被写成 production silicon 证明。

### 把 SLO Slack 下沉为 NPU 组件级 DVFS 控制

chip-wide DVFS 用单一频率域换 timing closure、控制简单和可预测性，在各组件利用率同步时仍合理。LLM operator 的约束变化是 phase 与组件瓶颈分离：某段更依赖 systolic array，另一段更依赖 vector unit、SRAM 或 communication；全芯片一起降频会拖慢真正的 critical component，也浪费非关键组件的 slack。

更细粒度的 execution plan 可以为组件建立独立 voltage/frequency domain 与异步边界，由 compiler/runtime 在 operator schedule、request phase 和剩余 SLO budget 下共同选择频率。这里 slack 是 deadline accounting 的一部分，不能由硬件局部 controller 猜测；transition latency、cross-domain synchronization 和 power model version 都必须进入 plan identity。

收益是只回收非关键组件的能耗，代价是 area、level shifter/FIFO、搜索空间和预测误差。slack 很小、operator bottleneck 均匀或 power model 未校准时，global DVFS 仍更稳。现有证据是 TPUv5p-spec simulator 与 Coral NPU RTL/ASAP7 prototype；其 energy/SLO 数字不是 TPU production silicon 测量。

组件级 DVFS 保持数值格式时只分配频率；跨设备预算还可联合选择量化位宽与 clock，用模型误差或 rate–distortion proxy 比较候选，但这多了一层数值与执行可行性责任。[一个受限 bit–clock 分支](https://arxiv.org/html/2602.13052v1)的误差推导依赖 FC、输入范数与 Lipschitz 条件，去掉层系数和 Taylor 近似后不自动成为真实 Transformer 输出或任务质量硬界；抽象 channel 的 RD gap 也不证明某个有限整数 codebook 可达。连续优化结果 round 到可用位宽后，必须重验实际 backend 的质量、延迟和能耗约束，不能继承未取整解的可行性。Orin/3090 的三个实测档位不是任意细粒度频率可实施的证据，模拟 clock 与真实 profile 分开；校准、量化、传输与频率切换均计费，proxy 失配或 deadline 不成立时，回退已验收静态格式、可执行粗档和原 global/component DVFS，而不由代理最优签发生产 SLO。 <!-- source-family:SF-2026-ARXIV-2602-13052 -->

### MoE Offload 要同时决定 Expert 聚合与执行位置

逐 expert 把小 token group 往返 CPU/GPU，能够突破显存容量，却容易被 launch、搬运和碎片化执行吞噬。coalesced execution 先把可共同执行的 expert 工作合并，再由 runtime 决定 AMX CPU 与 GPU 的 placement，使 micro-batch、intermediate buffer 和 transfer plan 由同一 owner 管理。

它用额外调度、packing、CPU 资源和一致性状态换取更高吞吐；路由偏斜、token group 太小、互连拥塞或 CPU 抢占都可能反向放大尾延迟。模型可完全驻留 GPU 或单设备执行已足够时，旧路径仍更简单。exact-v1 证据仅覆盖所披露 MoE、AMX/GPU 平台、batch 与吞吐设置，不证明跨硬件或 latency-sensitive workload 的普遍收益。

<!-- source-family:SF-2026-ARXIV-2605-17889 -->

低 batch MoE 在高带宽 chiplet 上还有另一条分支：少量 token 激活很多冷 expert，每次仍要从 DDR 取完整权重，片上缓冲与负载偏斜同时成为瓶颈。标准 Expert Parallel 固定 expert、搬运 token，在权重可常驻或 D2D 不够快时仍合理；当 D2D 相对 DDR 足够充裕，可以让 token 留在原 chiplet，把 expert 权重切成 micro-slices 流经持有所需 token 的 chiplet。这里的 expert trajectory 是当前 token locality 与空闲资源决定的片间路径，不是跨层 router 预测；每次调度内同一 expert 的 slices 遵循同一路径，以尽快计算、转发、释放缓冲，再按空位加载 DDR 的规则隐藏微粒度物理布局。

Runtime 再按当前 token 数将计算密集的热 expert 与搬运密集的冷 expert 配对，让 DDR load、D2D 流和计算互补；极冷 expert 的 request 可以在完成 gating 后整体暂停，保持 activation 与 gating 结果并消耗有限 QoS slack。预测预取可以组合，但不是这条数据流成立的前提。代价是 trajectory 与 completion 状态、细粒度控制和片间带宽占用；过细 slices、过多延后、少 token 或较小 FFN 占比都可能压低收益，吞吐改善不等于逐请求 latency 改善。`arXiv:2603.27624v1` §IV–V 支持上述机制，§VI 的四 MoE、WikiText2/C4 与 16～1024 tokens-per-iteration 证据来自 testchip/RTL 校准的 cycle-accurate simulation；不把它写成通用 serving SLO 或更大阵列的实测保证。<!-- source-family:SF-2026-ARXIV-2603-27624 -->

一条模拟支持的近存 expert placement 分支还利用另一种互补：两个 expert 在相同 decode steps 上的负载反相，可能让一组的总工作更平稳；它不同于同一 token 共激活的 affinity，也不同于热计算与冷搬运的资源互补。组间均衡仍留下组内 hotspot，helper 若各自远取权重，调度节省会被重复 DRAM 读取和 packet 路由抵消。[3D-MoE 的受限执行设计](https://arxiv.org/html/2610.26991v1)保持 host 权重驻留，只读一次 tile，在 expert 计算阶段把局部链路临时切成受控广播流给 helper，dispatch/gather 阶段仍用普通 NoC。这样需要额外互连控制、helper buffer、排他链路与 drain/restore 纪律，并支付离线画像、求解、在线调度和权重迁移；反相关随流量漂移、expert 太少或无法提供专用链路时，保留原 EP、普通 NoC 与固定 placement。RTL 综合加 cycle 模拟及 GPU 子项 profile 不是实测整芯片或生产 SLO 证据。<!-- source-family:SF-2026-ARXIV-2610-26991 -->

### Chiplet Pool 与 Execution Plan 必须联合演化

同构加速器池在 workload 稳定、采购规模足以摊薄设计成本时，故障域和编译目标都最简单；为每个模型设计专用芯片又会把
非经常性工程成本和库存碎片放大。模型族同时包含 dense/MoE、Prefill/Decode 与不同 memory/compute ratio 后，固定 chiplet
pool 仍可能把某个 stage 的瓶颈固化。更完整的 co-design 让平台拥有长期 pool/inventory identity，而 compiler 为每个
workload 生成可变 execution plan：先联合选择 compute/memory/interconnect chiplet，随后决定 fusion、tensor lifetime 与
数据搬运，再把 stage 映射到满足等延迟的 pipeline，最后才进行物理布局和布线。Pipeline bottleneck 是两层共享状态，
不能由芯片 catalog 或单个 kernel 独自决定。

这种联合搜索用更高 compiler、profiling、P&R、热设计和供应链复杂度换取跨 workload 复用；未来模型漂移、cost model 失真
或布局不可实现会让纸面 Pareto 失效。稳定工作负载或同构器件已满足 SLO 时，成熟单芯片/固定 pool 仍是更可验证的基线；
新 family 不在支持域时，应增加可替换 chiplet 或回退通用执行路径。`arXiv:2609.10970v1` 的收益来自 Timeloop、Accelergy、
CENT 与 CACTI 驱动的模拟和所列 Llama/Qwen workloads；相关性与消融支持 co-design 机制，但不等于已制造 silicon 的绝对
latency、能耗或可靠性证明，Qwen Decode 的有限收益也说明该分支并非处处优胜。

<!-- source-family:SF-2026-ARXIV-2609-10970 -->

## In-flight Batching 的位置

TensorRT-LLM 当前官方栈同时包含 in-flight batching 和 paged KV caching。这并不意味着第46、47章被框架章节取代：

- Continuous Batching 定义 iteration-level work 如何变化。
- PagedAttention 定义 KV logical/physical mapping。
- TensorRT-LLM runtime 负责在 NVIDIA execution stack 中实现并组合这些机制。

同一个优化栈既可能改善 kernel time，也可能改变 batch construction。Benchmark 必须分开观察 TTFT、TPOT、tokens/s、KV capacity 和 engine build constraints。

## 一个执行选择例子

假设同一 checkpoint 有 BF16 与低精度两条路径。不能只比较“能否启动”，而要同时验证：

| 维度 | 问题 |
| --- | --- |
| Correctness | 固定 prompts 的 logits/token 是否在可接受边界内 |
| Capacity | weights、KV、workspace 各占多少 HBM |
| Latency | 不同 `T_p/T_o` 下 TTFT、TPOT 如何 |
| Throughput | 固定 SLO 下 goodput 是否提高 |
| Compatibility | 目标 GPU、driver、runtime 是否在支持矩阵内 |
| Integration | 通用 module replacement 还是模型专用 graph rewrite |

低精度减少 bytes 只是机制起点；若量化路径引入更多 launches，容量改善可能没有转化为 latency 改善。能否换成可交付能力取决于完整验证。

例如同样的批次下，假设原始步骤花 `10` 个时间单位，其中 `4` 用于可减少的权重搬运。把这 `4` 减半，先省 `2`；若解码和补充 launch 合计再花 `3`，串行账会变成 `11`，而不是 `8`。若两部分能重叠，须按实际时间线重算，不用这个假设作为 GPU 计时。即使低精度结果通过质量门，单步时延也可能要求回退；若业务瓶颈是容量，仍可为低精度另设等质量、同 SLO 的比较。

最后还原为第48章的选择。假设两种计划都按同一目标分布验证四行草稿，计入起草、验证和回退后，每轮各花 10 和 11 个时间单位，长期平均每轮都提交两个新词元。按总耗时除以总提交数，分别是每个 5 和 5.5；分母不是算过的四行。若逐个串行生成每个花 5.2，只有前者值得为这份负载启用。若量化改变了目标分布，先按新质量要求复验，再重测实际提交数；若释放容量后能接入更多请求，再用同一到达流量比较满足 SLO 的有效吞吐。这些是假设账，不是框架跑分。

## Trade-off

### 执行计划的下一阶段：可移植语义、局部精度与闭环验证

CUDA 专用栈用成熟 kernel、graph capture 和 profiling depth 换取更高性能；Vulkan/Metal 一类可移植栈则需要把计算图、自动微分、图重写、kernel 选择和静态内存规划显式化，才能在不同设备保持同一 operator contract。可移植不等于性能等价：不完整算子覆盖、驱动差异和第三方 kernel 生态都会限制它，成熟单一硬件部署仍应优先采用经验证的专用路径。

算子资格也不是整张卡的单个布尔值。以按 expert 收集 token 行再做矩阵计算为例：收集可用 subgroup 投票与前缀计数并行生成行号，矩阵阶段则另看 cooperative matrix 或普通算术路径是否可用。[llama.cpp 的发布实现](https://github.com/ggml-org/llama.cpp/commit/330c3d2d21b55bca5517db7d2eea2ea8f131df4a)先在特定矩阵路径中使用并行索引；[后续初始提案](https://github.com/ggml-org/llama.cpp/commit/170a0ae4ac8c6e83f6cb5434a20fb002a40e2540.patch)展示了不用 cooperative matrix 的执行路径也可选 subgroup 索引，并非当时已经发布的全设备能力。部署时应独立核两段的能力、形状、workgroup 与驱动限制，并计入索引阶段的共享空间和同步；若某段不合格，保留经验证的替代路径。矩阵能力缺失不意味着只能退回串行索引，有 ballot 也不保证任意 tile 可用或端到端更快。这不改变模型的 router。
<!-- source-family:SF-2025-LLAMACPP-VULKAN-MOE-INDEX -->

混合精度也从“整层一个 dtype”推进到 tile-group 级 precision assignment，使量化敏感性与实际 kernel 执行粒度对齐。它能减少不必要的高精度计算，却新增校准 artifact、irregular tile layout 和硬件专用 lowering；迁移模型、Context 或 GPU 后必须重新验证。

最后，standalone kernel benchmark 不能证明模型端到端收益。闭环优化应从目标推理脚本抽取 phase-aware task，候选 kernel 只有在重新集成模型、固定 correctness/SLO 合同并复测后才发布。这个过程用昂贵的 in-model validation 换更少的 benchmark illusion；静态、成熟 workload 仍可由人工 kernel library 与离线 autotuning 更经济地维护。

Mixed-precision policy 也需要进入同一闭环。Analytical proxy 可以先用 cache bound、表示几何与算子约束排除
明显无效组合，但只有 compiler IR 看得到 lowering、vector width、tensor-core path 与 layout 对真实成本的影响；
因此强候选仍需在目标硬件测量，并用结果校准 cost model。它减少 exhaustive hardware-in-the-loop search，
却引入搜索预算、校准过拟合和 compiler/hardware version drift。固定硬件且代价模型成熟时，离线静态 policy
仍更简单；跨设备复用一份 mixed-precision policy 不能默认保持 Pareto 关系。

配置搜索还应分成 feasibility 与 ranking 两阶段。第一阶段由显存、shape、kernel support、并行整除与通信拓扑等硬约束排除不可构建计划；第二阶段才用 cost model 或实测在可实现域内排序。若把二者混成单一预测分数，模型可能把“预测很快但无法部署”的配置排到最前，也难以解释失败来自约束还是估计误差。分阶段会增加 constraint model 维护，但能让 fallback 回到已验证 plan。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19296 -->

<!-- source-family:SF-2026-ARXIV-2605-28704 -->

TensorRT-LLM 这类优化栈的收益通常来自更深的硬件适配，代价是部署复杂度和调试复杂度上升。

它适合需要高吞吐、低延迟、NVIDIA GPU 深度优化的场景；如果团队只需要快速原型，直接使用通用 runtime 可能更简单。工程上要判断的是：当前瓶颈是否已经到了需要 engine build、kernel fusion、quantization 和分布式 runtime 的程度。

更深的硬件适配还意味着支持矩阵并非抽象问题。模型架构、GPU generation、precision、kernel 与 TensorRT-LLM 版本需要形成经过验证的组合。升级其中一项可能改变 engine build、数值质量和性能，平台必须把这些信息作为模型部署制品的一部分记录。

### 架构收益必须贯穿完整 Serving Pipeline

混合全局与滑窗 Attention 最容易看出问题。设全局层保留了 8 个位置，窗口层只需末 4 个。若两者都按 8 个位置分配，窗口层少算配对也未必省出可供其他请求使用的槽。反过来，前缀树仍匹配 8 个 token，但窗口层的末 4 个槽已有一个被回收，也不能照旧命中 8 个位置。此时要缩到所有必需状态仍有效的边界，或重算缺失状态。

[MiMo-V2.5 的部署案例](https://arxiv.org/html/2607.13095v1)用两个物理池分别管理全局层和滑窗层，向上提供同一条逻辑序列，命中时另查窗口尾部。逐层预取、跨存储层级的一致性与兼顾亲和性和负载的路由，才决定这套部署少了多少等待；双池不是所有实现的必要条件。<!-- source-family:SF-2026-ARXIV-2607-13095 -->

MoE placement、length bucketing、NUMA 与 multimodal preprocessing 也会重新定义 Prefill/Decode 的 critical path。单独优化 kernel 或 cache 命中率会把瓶颈推给下一阶段，因此 execution plan 的身份必须覆盖模型结构、KV semantics、router、distributed cache、host topology 和 modality pipeline。

硬件选择也不能只比较峰值 FLOPs。设峰值算力为 `F`，内存带宽为 `B`，容量为 `S`。[一项 Decode 硬件分析](https://arxiv.org/html/2607.13068v1)分开看 `F/B` 和 `F/S`：前者给出计算与带宽上限的交点，后者说明为容纳同样多的数据要连带购入多少算力。容量不够，即使一次读取很快，也可能被迫跨卡。规划时还得把权重与 KV、互联带宽和实际到达负载放回完整请求验证，不能把规格推算当实测；稳定模型和单一平台仍适合保守计划。<!-- source-family:SF-2026-ARXIV-2607-13068 -->

这些 source-specific 结果均绑定作者模型、GPU、精度、长度、batch/concurrency 与披露 SLO；未披露项不能被补成通用性能结论。

## 本章在知识树中的位置

```text
Model Linear / Attention semantics
→ GEMM / Attention operator contracts
→ cuBLASLt or specialized kernels such as DeepGEMM
→ TMA / MMA / fusion / quantization
→ TensorRT-LLM execution plan
→ Decode / Prefill runtime
→ GPU Memory
→ 推理调度
```

TensorRT-LLM 章节承担的是“从模型计算到 GPU 执行优化”的桥接。

沿 Compute 横线看，第 37 章处理训练中单层算子的分布式等价性，本章处理推理 graph、kernel 与目标硬件的执行映射；二者复用 operator partition、locality 与 topology 原则，但不是同一 runtime。第 54 章随后验证 execution plan 的 HBM budget，第 63 章验证所需设备与互联能否被实际 placement。

### 从局部结果到可执行的系统边界

<!-- body-source:SF-2026-ARXIV-2606-23743 -->
为什么不能让找到最快内核的搜索器直接发布整套计划？看 [Sol Video Inference Engine 的 LTX-2.3 对照](https://arxiv.org/html/2606.23743v1#S5)。在作者的单张 B200 上，SGLang 基线生成一次花 97.8 秒；调整跨步复用后是 70.3 秒，高分辨率阶段再用稀疏 Attention 和 token 剪减后是 58.5 秒，连同算子融合与 NVFP4 等优化才到 41.0 秒。最后一段少掉的 17.5 秒不能全记给融合，也不能把每项放回原基线独立相加。完整方案的 VBench 均分还从 0.7646 变为 0.7605，画面各维度有升有降。

因此搜索者可以提出局部变换，组合后仍要由独立验收者对同一模型、硬件、请求配置和状态复用规则重验，视觉质量还要人工判断。交付时把图变换、内核、内存调度与服务配置一起保存，才有办法重建这次比较。更换采样轨迹、视频长度或硬件后，原来的跳步资格与热点都可能变；证据不足时保留原计划，不能把单个部署的收益外推为通用引擎能力。

## 从机制演进到系统设计

Execution engine 从调用通用 kernel library 演进到 JIT、superoptimization 和 profile-guided search 后，搜索器只能提出 plan，correctness validator 与 target hardware measurement 才能提交 plan。模型 graph、dtype/layout、kernel、memory schedule 与 serving config 必须形成同一可重建 artifact。

专用 plan 能压低局部 kernel 成本，却增加搜索时间、shape specialization、数值偏差和 artifact explosion。硬件、batch、precision 或模型 revision 变化后必须失效并重新验证；通用 library 路径始终作为 coverage 和 correctness fallback。单次 benchmark 的最快 kernel 不能外推为完整 Serving engine 的最优计划。

## 自检问题

1. 图优化为什么能在数学结果不变时提高推理效率？
2. operator fusion 主要减少什么开销？
3. FlashAttention 为什么是 memory IO 优化，而不只是 attention 算法名？
4. FP4/FP8 为什么要求软硬件协同？
5. Build-time artifact 与 runtime request state 为什么要分开理解？
6. In-flight batching 在机制层和框架层分别意味着什么？
7. Weight-only quantization 为什么可能降低显存却不降低 latency？
8. 通用 module replacement 与模型专用 structural fusion 各交换了什么成本？
9. 什么时候值得引入 TensorRT-LLM 这类优化栈？
10. 为什么 cuBLAS/cuBLASLt 不能被理解成一个固定 GEMM kernel？
11. GEMM tiling 如何用 shared-memory capacity 换取 A/B tile reuse？
12. `FFMA` 与 `wgmma.mma_async` 分别属于什么执行单元和语义层次？
13. TMA、multi-stage buffer 与 `mbarrier` 怎样形成 producer-consumer pipeline？
14. 为什么 DeepGEMM 与 cuBLAS 是可共存的执行分支，而不是简单替代关系？
15. 比较两个 GEMM kernel 时，为什么必须同时固定 scale semantics、layout、workspace 与 JIT 状态？
16. 多种 token families 共享同一 projection weight 时，为什么一组 quantization scale 可能不再成立？
17. Base family 的选择如何在 Prefill、Decode 与非文本输出之间迁移 correction 成本？
18. 为什么 MoE 的 token balance、activated-expert balance 与 topology-aware balance 各自只有条件成立区间？

19. 低秩分解省下的权重 bytes，为什么不能直接当作两次 GEMM 的净节省？
20. 算子只占请求时间的 `f` 时，局部加速的端到端上界怎样推导？哪些集成变化会使原来的分解失效？
21. 为什么 shape/数值通过、跨调用状态正确、真实 placement 与完整请求收益是不同验收对象？
22. 提前退出、动态深度和密文固定电路，分别把近似预算的控制权交给了谁？

## 小结

TensorRT-LLM 把模型、NVIDIA GPU 和 Serving runtime 联结成经过优化的 execution contract。GEMM 执行从 `M/N/K` 和 dtype/layout contract 出发：cuBLASLt 用广覆盖的 heuristic kernel space 交付通用路径，DeepGEMM 一类专用库用 JIT、TMA、MMA 和模型特定 layout 换取更深优化。二者可以在同一 runtime 中共存。MoE 还要求 execution plan 把 activated-expert weight floor、token/tile compute、expert placement 与 communication 放入同一条件成本模型，不能把 token count 当成跨 regime 的固定时间代理。

Quantization 只有与明确的 graph mapping、可用 kernels 和目标硬件对齐，必要时再进行 structural rewrite，才可能把更少 bytes 转化为更低单步成本；层并行 correction 与 CPU-GPU expert co-execution 都只是带收敛、硬件和 workload 条件的执行分支。in-flight batching 和 paged KV 则管理持续到来的 request state。

回到四行投影：执行器能说明怎样计算四行、付出几次搬运、哪些结果已经写好，却不能单凭输出形状决定哪几行属于哪个请求、哪些状态还可复用。下一章转向 [vLLM](./50-vllm.md)，从 KV 分配和调度出发，看 Serving engine 怎样把请求状态交给执行器，再把结果交还给正确的请求。

## Review notes

- [Daily 2023-06-07](../../papers/2023/06/07/README.md#4-证据与知识整合)：SpQR v1 §4.2、§5 Table 10 与 OWQ v1 §4、§5.4 区分保护单元和实际执行代价；TDQ v1 §3.3、§5.1 Tables 1–2 区分可预计算尺度和在线 activation 统计。不将三者写成相同基准、TensorRT-LLM 已验证的内置路径或部署结论。未读实现或复现实验。

- `SF-2024-PYTORCH-2-5-FLEXATTENTION` — [W42 确版证据](../../papers/2024/weekly/2024-W42/_sources/EVIDENCE.md#窗内对象及限定)、[块掩码构造](https://github.com/pytorch/pytorch/blob/v2.5.0/torch/nn/attention/flex_attention.py#L785-L813)及[两类 HOP 入参](https://github.com/pytorch/pytorch/blob/v2.5.0/torch/nn/attention/flex_attention.py#L1014-L1048)。只采用 2.5.0 原型的块跳过资格与逐分数改写分责，不推任意后端支持、实际省下的访存量或性能，未执行测试。

- `SF-2024-PYTORCH-133452` — [W36 确版证据](../../papers/2024/weekly/2024-W36/_sources/EVIDENCE.md#核心候选反侧)、[#133452 补丁与 CPU 回归](https://github.com/pytorch/pytorch/pull/133452.diff)。限特定 Inductor fixed-stride 自定义算子 lowering 对 schema 可写参数跳过该布局约束；不推广为通用 alias 保证或后端可放弃布局合同，未运行历史测试。

- [2025-W05](../../papers/2025/weekly/2025-W05/_sources/HANDOFF.md)：只采用 PyTorch 2.6 Beta 及同版 `shim.h` 支持的 AOT C ABI 边界，不作 TensorRT-LLM 实现或跨目标兼容声明。主执行者已核写前与实际正文；未运行装载测试。

- `SF-2024-PYTORCH-2-3-TRITON-MUTATION` — [v2.3.0 官方发行](https://github.com/pytorch/pytorch/releases/tag/v2.3.0)、[TTIR 写入分析失败退路](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L579-L638)、[functionalization 与 CompositeExplicitAutograd](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L719-L767)。只采可能写入的参数集合及隔离成本；不采所有别名／后端正确、零复制、无 graph break 或加速保证。未运行历史测试。

- `SF-2025-ARXIV-2501-13484` — [Daily 2025-01-25](../../papers/2025/01/25/README.md)，[精确 v1](https://arxiv.org/html/2501.13484v1#S4) §4.1、附录 A.3 与 §5 表 1–2。采用校准协方差对角化与 scan 内误差诊断的分工；不把视觉/语言分数外推为低位无损或生产加速，未复现。

- `SF-2025-ARXIV-2508-06041` — [Daily 2025-08-12](../../papers/2025/08/12/README.md)，窗 08-11；[DP-LLM 精确 v1](https://arxiv.org/html/2508.06041v1#S4) §§4–5、§6.2 Tables 5–6。仅采用单层本次 decode 选档、离线阈值与在线差范数估计分责；保父权重驻留、读取／估计／同步总成本，以及 selector 增量与 FP16 对照分开。非 TensorRT-LLM 实现或设备／服务验证。[Hume 独立 POST 通过](../../papers/2025/08/_sources/daily-20250812/REVIEW_HUME.md#dp-llm-ch49-独立-post通过)。

- `SF-2025-LLAMACPP-FA-AUTO-KV` — [Daily 2025-08-31](../../papers/2025/08/31/README.md)，[b6325](https://github.com/ggml-org/llama.cpp/releases/tag/b6325)与 [#15434 精确合入](https://github.com/ggml-org/llama.cpp/commit/e81b8e4b7f5ab870836fad26d154a7507b341b36)。仅用默认、实际放置与缓存表示兼容分责，保 no-KV-offload 限制。未运行、未采性能结论。

- `SF-2025-LLAMACPP-VULKAN-MOE-INDEX` — [Daily 2025-08-24](../../papers/2025/08/24/README.md)，[b6251](https://github.com/ggml-org/llama.cpp/releases/tag/b6251)、[#15427 合入](https://github.com/ggml-org/llama.cpp/commit/330c3d2d21b55bca5517db7d2eea2ea8f131df4a)、[#15524 初始变更](https://github.com/ggml-org/llama.cpp/commit/170a0ae4ac8c6e83f6cb5434a20fb002a40e2540.patch)。采用索引与矩阵的资格拆分，不把提案当发布或厂商支持表；未运行设备或性能复现。

- `SF-2025-LLAMA-CPP-15367` — [Daily 2025-08-18](../../papers/2025/08/18/README.md)，窗口 08-17。只取[合入版本](https://github.com/ggml-org/llama.cpp/commit/4d196981d4db79e0105b939eaa7ecd40385b721c)及同版 `ggml_conv_2d`、CUDA `ggml_cuda_op_im2col` 支持的类型传播边界。`MOSTLY_F16` 下该视觉张量用 F16，其余强制 F32；是转换侧修正，不是 TensorRT-LLM 实现或全部 GGUF 后端的共同规则。未执行 GPU、数值或延迟 benchmark。

- `SF-2026-ARXIV-2609-11356` — [Daily 2026-09-12](../../papers/2026/09/12/README.md)，补 09-11；[exact-v1](https://arxiv.org/html/2609.11356v1#S5) §5–7/T3，2+2+2=6。仅补固定结合树与物理布局解耦、以参考签名保守收窄 autotune；有限 PTX/AMDGCN 各自样本对照、过度拆类及较慢分支保留。未核代码或复现，不采用跨设备相等、任意数据流全域覆盖或生产性能主张。

- `SF-2026-ARXIV-2609-06551` — [Daily 2026-09-10](../../papers/2026/09/10/README.md) 补 09-09；[exact-v1](https://arxiv.org/html/2609.06551v1) §3.2–3.4、§4、§5.1–5.2/5.4/5.6、§7，2+2+2=6。仅对无 padding 的动态绑定、权重生命周期及静态容量替代边界深入；保 UFS 瓶颈、定制 HTP 兼容性与数值反退，不采跨设备、Decode 或服务性能主张；未复现。

- `SF-2025-ARXIV-2512-15251`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1III–V/TI–III，R45；仅非均匀输入阈值编码-v整图资源gap深入。保PTQ+10epAdam.001/20→64而无FT106/4972→7011、PENlatency反侧/TreeLUT替代；xcvu9p/VivadoOOC700MHz目标非实板，trainHWprecisionbatchCIwallpowerND/全费，未核生成器上板；PRE/SAVE/自读/POST按实际。

- `SF-2026-ARXIV-2611-20384`，Daily11-18窗Nov17；exact-v1 §3.1–3.3/3.6–3.9、§4 setup/4.2与Limits必要，2+1+2=5，仅integer/scale条件依赖具名差额深入。保fixed zero-point/signedscale、PD/damping/局部代理非全局、test调lambda与未隔离消融、offline FP64排calibration费用；不采task无损、已核kernel或E2E收益，未核代码/运行复现。PRE/SAVE/POST以后到实际记录为准。

- `SF-2026-ARXIV-2611-20549` — Daily2026-11-18补Nov17；[exact-v1](https://arxiv.org/html/2611.20549v1) §3/4/A7.1/7.2/8.2/14，2+1+2=5；R30必要，仅gate平移dense补偿与tokenRMS近似fusion/fallback采用域深入。保rotation surrogate、残差/校正驻留与29%VRAM、teacherforce排prefill/LMhead额外作用与质量反退。R32精确PRE与顺序锚核后窄写；未核代码/运行复现，selfread/sole POST以后到事实为准。

- `SF-2026-ARXIV-2611-21584` — Daily2026-11-18补Nov17；[CertiSum exact-v1](https://arxiv.org/html/2611.21584v1#S3) §3–6，2+2+2=6。仅整数格证书下native FP32零起精确乘积/partial无中间BF16舍入才放开reduction顺序，保量化后参考、guard/repair/全tensor块及全算子约束，200步非长期与非exact twin开销/小TP慢侧。R17 PRE及Ch49释放后窄写；未核代码/复现，selfread/sole POST以实际后到记录为准。

- `SF-2026-ARXIV-2611-18972` — Daily2026-11-18补Nov17；[NVFP4-MLA exact-v1](https://arxiv.org/html/2611.18972v1#S3) §3–5，2+2+2=6。仅共享latent双归约轴16×16scale与RoPE分支、BF16 tail snapshot/restore，保FP32余部/在线Q-P量化、逐任务反退及kernel/容量TTFT/服务Pareto分母。R17 PRE及Ch49释放后窄写；未核artifact/运行复现，selfread/sole POST以实际后到记录为准。

- `SF-2026-ARXIV-2611-23388` — Daily 2026-11-20（11-19 窗）；[exact-v1](https://arxiv.org/html/2611.23388v1) §4–6/C–D，3+2+2=7。仅采用隔离参考的目标 kernel 上固定前缀排序与候选长生成负例、真实发布资格分责；尾桶只给 KL 下界，校准数据、搜索全费用和版本不得省。未复现、未核产物部署或所有模型/位宽迁移。

- `SF-2026-ARXIV-2611-22019` — Daily2026-11-19；exact-v1 PDF p4–6/9–14标准必要，2+2+2=6，仅trellis computed-index与读写摊销gap深入。保同YAQA有限KL/zero-shot噪声、H100反侧、native decode作者声明与encoder周期模拟，KV/QAT仍future；未复现。root R32证据/R34 PRE通过，actualPOST以后到独核为准。

- `SF-2025-ARXIV-2507-04517` — Tesla，Daily2025-07-09窗July8；R56 exact-v1§3～5/T1～2/A/B复用，2+1+2=5，仅activation-OT软merge→QR/伪逆consumer宽度改写深入。保262k校准/模型身份不齐、8B20%PPL10.24-v6.24/70B67.43低71.48、GPU×128token口径/全费；不采无损或净速保证，未核实现复现。PRE/SAVE/全自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04290` — Tesla，Daily2025-07-09窗July8；R42 exact-v1IV～V/TI～V/F复用，2+2+2=6，仅混合residual模式/每时步FP relation队列→SVD QA-LoRA深入。保20k队列与模型训练预算、Eq23硬Q导数/因子凸反例、W2A4 FID32.55差FP11.28及ISprecision反退/全费；不采一般收敛或端侧净速，未核实现复现。PRE/SAVE/完整自读/同solePOST后到。

- `SF-2025-ARXIV-2507-04535` — Tesla，Daily2025-07-09窗July8；本人§44/soleR85 exact-v1§2/3.2～3.5/5.1/T2～4必要复用，2+1+2=5，仅固定量化matvec CSD/MST/CSE/区间位宽execution gap深入。保Vitis/Vivado2023.2/xcvu13p OOC、16²DC0 LUT5281高4319/2.30ns高1.88与全费；不采CERN应用/跨CPU10万倍/全局最优或实板LLM，未核代码复现。PRE/SAVE/全自读/同solePOST后到。
- `SF-2025-ARXIV-2507-04772` — Tesla，Daily2025-07-09窗July8；本人§47/soleR116 exact-v1III-A～C/IV-A～B/TI～II/footnote复用，2+2+2=6，仅CSM内部预对齐/precision-composable乘法consumer深入。保65nm1.1V25°C/EDA非实芯、32²-v128²模拟、单ConvNeXt层误差/FP8位宽未齐、buffer+69%/整推理+6.65%和全费；不采IEEE等值/全模型quality，未核RTL复现。PRE/SAVE/完整自读/同solePOST后到。
- `SF-2025-ARXIV-2507-04671` — Tesla，Daily2025-07-09窗July8；本人§45/soleR112 exact-v1必要与R117 owner协调复用，2+1+2=5，仅offline条件结构分布→离散artifact→继承FT consumer深入。保Bernoulli非恰C、100+100epoch/末FT、ResNet87.19低89.12/93.31与VGG反退/全费；不采runtime sparse执行/普遍最优/零恢复，未核实现复现。PRE/SAVE/全自读/同solePOST后到。

- `SF-2025-ARXIV-2507-03816` — Tesla，Daily2025-07-09窗July8；R32 exact-v1PDFII-B/III/IV-A～E/T1～2复用，2+1+2=5故障影响域，R105 gap仅word内LSB偶校验→检出奇翻转后置零深入。保bit30排除/偶数漏检/改LSB损失、动态CI样本数ND/估XOR非实测及全费；不采ECC等价/真实硬件或对抗可靠性，未核代码复现。PRE/SAVE/完整差额自读/同solePOST后到。

- `SF-2025-ARXIV-2507-03308` — Tesla，Daily2025-07-09窗July8；same sole R25 exact-v1II～V/T V复用，2+2+2=6，R103实际owner后仅分段DSP GEMV/AXPY/AXI列布局与token embedding读取差额深入。保INT24/FP16、Llama3-8B GPTQW4/KV8、KV260/ZCU104、4K上限/32:32短context、量化qualityND/Vivado估计非板测/全费，不授同模型普胜或自动编译；未核代码/复现。PRE/SAVE/完整自读/同sole实际POST只后到实际层。

- `SF-2025-ARXIV-2507-03522` — Tesla，Daily2025-07-09窗July8，2+2+2=6；writer exact-v1 III～VI/TII～IX/VIII必要，仅requested/granted tile与vectorRF共享的execution gap。保32bitFP/conv与18TransformerGEMM、2GHz/512FLOPcycle/不同RF资源、trace校准median5%非新芯实测、1.20/1.22模型占比估算及McPAT/PCACTI能耗估算/全部fee；不采硬件无改动或kernelGM等服务SLO，未核源码/实芯复现。PRE/SAVE/完整自读/同sole实际POST以后到事实。

- `SF-2025-ARXIV-2507-04610` — Tesla，Daily2025-07-09窗July8，2+2+2=6；same sole R64标准与Eq23/AppA1直接反证复用，writer实际Ch49执行邻段比较。仅采row码本/group scale、离线tile pack、warp lookup→MMA及shape约束；不采L1全局最优、统计不齐的唯一recipe或kernel倍数等服务SLO。保A100/BF16/B1～16、未量化张量、HumanEval/2bit反退和全部制备/执行费用，未核源码/复现。PRE/真实SAVE/完整自读/同sole实际POST依后到事实。

- SF-2025-ARXIV-2508-01077 — Maxwell，Daily2025-08-06补Aug05；exact-v1 PDF§1–2.4/必要矩阵关系，2+1+3=6，仅参数补偿-v数据格/固定顺序差额深入。保满列秩/增广改变目标、近似CVP与clipping/scale/数值边界；不采全局最优或LLL净收益，未核代码/复现。PRE/SAVE/POST按本日实际记录。

- `SF-2025-ARXIV-2507-03117` — Daily2025-07-09窗July8；exact-v1 §3.2～3.3/4/5.1～5.4/T1～5，2+2+2=6；仅native BCSC支持→动态X tile读取/MLP消费gap局部深入，训练mask owner仍Ch28。保GH200/BF16局部倍率、dense训练副本与mask开销、PPL/GLUE反退/完整费用，不采95%无损/通用成本节约或SLO；未核实现/复现，PRE/SAVE/自读/POST以后到本日事实为准。

- `SF-2025-ARXIV-2508-01180` — Maxwell，Daily2025-08-06补Aug05；exact-v1 II–V/TableI–II，2+1+2=5，仅allocation/remap/PE-DMA共同consumer gap深入。保两组ViT配置、PnR/QuestaSim非硅、FP32/PE归一非A100整机胜负、allocator/碎片/搬运全费；不采完整模型176images/s或任意服务SLO，未核代码/复现。PRE/SAVE/POST依本日实际记录。

- `SF-2025-ARXIV-2508-01506` — Maxwell，Daily2025-08-06补Aug05；exact-v1§3–5/Tables1–3、直接rank/融合反侧，2+2+2=6，仅低秩activation物化gap深入。保encoder/L40S/batch64与32/128–512输入边界、上游压缩损伤/V2重构变慢/残余buffer floor；不采任意LLM、零activation、普遍无额外latency或相对dense无损。未核代码/复现，PRE/SAVE/POST以本日实际记录为准。

- `SF-2025-ARXIV-2507-02222` — Daily2025-07-05；exact-v1 §3.2–3.3/3.4开头/4.1/4.3必要，2+1+2=5，仅极低bit差分/双频投影/浮点shortcut图变更差额；保分类/阶段预算/浮点反侧与BOP折算非wall，全费，不授exactattention/语义充分或LLM净速，未核实现/复现。独立PRE通过，实际SAVE/自读及same sole POST见本日过程/复核记录。

- `SF-2025-ARXIV-2507-23035` — Fermat，Daily2025-08-02窗Aug1；[KLLM exact-v1](https://arxiv.org/html/2507.23035v1) III–V必要层，2+2+2=6；仅双侧码本index→乘积频数归约consumer实际差额局部深入。保FP16 outlier/在线top-k成本、A100质量与cycle/28nm综合硬件分层、batch与全费，不回投current OASIS数字，未核代码/实片或复现。PRE/SAVE/完整自读/sole actualPOST以本日实际记录为准。

- `SF-2026-ARXIV-2607-24377` — Daily2026-07-29补Jul28；[exact-v1](https://arxiv.org/html/2607.24377v1) §4.1/4.2/5.1～5.3/5.5～5.6必要，2+2+2=6标准；只对实际分子/分母共同量化tile/max-rescale状态gap深入。UOS q7.25只对Eq23 surrogate/ceil/E8M0可表示/绝对连续logM；PNQ只对非空row/正分母/精确算术的量化权重归一，不授原FP16或bitexact。保Wan主比较block0/末两step高精度、Hunyuan全4bit仅attention、有限VBench分项/相似度及NVFP4+Sage反侧；无真实E2E硬件倍率，不冒MindIE实现已核或GPU复现。PRE/SAVE/完整双肩自读与root actualPOST各以本日后到真实记录为准。


- `SF-2025-ARXIV-2512-09786` — Daily2025-12-12补Dec11；exact-v1 §3–6/T1–3/Alg1标准必要，2+1+2=5，R12准入/R40 Evidence。唯一Ch49重叠window→局部ringstate/GTA边界/全局聚合执行差额；保STM32F767ZI512k/216MHz与Fig5/T3另一板名冲突、开篇128k非实测、裁WaveNet/原OOM、BF16 RMSE1–3%与全费，不反投v2、不授TRT实现/全模型/能耗，未核代码复现。完整PRE/SAVE/自读/sole actualPOST依本日真实层。
- `SF-2025-ARXIV-2512-02185` — Aristotle，Daily2025-12-04补Dec03；exact-v1§3–5/Eq4–5/T1–3，2+2+2=6，当前产物再生成/decode-only校准gap深入。保Qwen3-8B/500prompt/采样与保护结构、低稀疏反退/T2持平、抽取器与T1/T3路径差异、HW/precision/SLO/总费ND；未核代码/复现。Ptolemy完整PRE R11/R12通过，已窄SAVE及完整局部自读，sole实际POST依本日canonical后到事实，不预签。

- `SF-2026-ARXIV-2607-08027` — Daily2026-07-11补Jul10，5分；exact-v1 §3–5/R27必要、R46实际owner/完整PRE通过后保存分布/符号/outlier聚合单段。保SNR非统计恒等、percentile/标准化次序、排序非因果重要性与局部收益/全费；未核代码/完整附表或复现，actualPOST以后到本日REVIEW为准。

- `SF-2026-ARXIV-2607-07862` — Daily2026-07-11补Jul10；exact-v1 III–V，2+2+2=6标准必要及跨GPU依赖/queue-placement实际gap；root R3必要/R6完整PRE通过。5-run平均、H200经典开销与B200主scaling分开；保fence-before-ready、single-wave/带宽争用/非默认Lamport与全费，不授完整LLM/SLO；未核代码或复现。实际POST以本日后到独核为准。

- `SF-2025-ARXIV-2511-20834` — Daily2025-11-28补Nov27，5分；exact-v1 §4–6必要由作者/R14独核，actual Ch49/48/50交接亲读，只bounded packing/one-shot maps与dataflow分责差额深入。保K³→K²+local搜索条件、32/64bit范围、约40MB额外map、sort计入但tune另计、FP16三设备三网络与E2E非mapping倍数；未核代码/复现或LLM应用。

- SF-2025-ARXIV-2511-17205 — Daily2025-11-25补Nov24；2+2+2=6，R24 exact-v1§3/4/B2/D必要复用，仅wholeblock保留预算/搜索恢复差额深入。保hardTopK/STE、top10非full/前10%调度未闭、.5Btoken与64NPU型号ND、vLLM64卡W8A8/2K1K/B1–128局部1.12–1.15×及accuracy非行为一致/全费；未核代码/复现，不授完整recipe或无损。完整PRE/POST仅本日实际层。

- SF-2025-ARXIV-2511-16831 — Daily2025-11-25补Nov24；2+2+2=6，exact-v1 III–V必要，仅连续深度段合成/渲染-v-训练责任差额深入。保16nm8SIMT2raster原型/外FPGA-12.8GBs、64/16postlayout与1024raster推算分层、近似倒数/质量边界和全费；未核RTL/图像/复现，不授对GPU完整倍率或带宽无关。完整PRE/POST仅本日实际层。

- SF-2025-ARXIV-2511-17235 — Daily2025-11-25补Nov24；exact-v1 PDF §III–IV/结论必要，2+1+2=5，仅PE/MOB静态microcode与映射/容量交接差额深入。保gate-level/22nm/200MHz/0.8V/TT25C、4×4PE+4×2MOB/256KiB L1、softmax分段及跨表不可比；非实芯全模型，compiler细节与end-to-end/token-level留未来。未核代码/像素或复现，不采普遍能效；完整PRE/POST以本日实际层为准。

- SF-2025-ARXIV-2511-16964 — Daily2025-11-25补Nov24；exact-v1 §2–5/A/B.1/B.3.6/B.4必要由作者与sole分层复用，2+2+2=6，仅异步parent可见性/搜索人口与真实计时差额深入。保H10080GB PCIe、300 queries含EFA/IBA/至多5repair、基线多run最佳、配置联动、.01容差/部分FP16、rotary no-op与invalid timing排除、<1裁成1的报告口径及全费；v1已有torch.compile，不继承v2。未核实现复现；完整PRE/POST仅本日实际层。

- `SF-2025-ARXIV-2511-15411` — Socrates，Daily2025-11-21补Nov20；§238事前2+2+2=6，exact-v1 S3–6/式1–6/Alg1/T1–4及相关captions标准必要，§243。仅prompt指导foreground-text正/foreground-background负的像素合成→image/text分别重建的原consumer gap深入；保随机框非语义真值/teacher权限、firstconv与textMLP位宽例外、真实数据差额/有限消融、CNN合成较慢/T4非全PTQ时间及全双塔制备费用。不采first/全uniformbit、隐私/无损/原FLOPs估计速度；未核全部像素/外部源码或复现，完整PRE/真实SAVE/fullselfread/same sole actualPOST仅后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-15397` — Socrates，Daily2025-11-21补Nov20；§234事前2+2+2=6，exact-v1 S3–7/式1–3/T1–2与必要captions实际标准，PDFp9/10全页像素，§237。仅相同shape/非并发层列交错→ADC-group输出并行与NoP反侧这一原独立GLP接口gap深入；保packing/schedule资格、等层ADC峰值排通信、INT8/QAT/器件建模与实芯权限、低带宽退步/能源增加、全mapping校准驻留供数费用。不采S5局部softmax缺统计桥的完整数值recipe/全system统一节能或LLM净速；未核全部图/电路源码或仿真复现，完整PRE/真实SAVE/fullselfread/same sole实际POST仅后到真实层，不预I/DAY。

- `SF-2026-ARXIV-2611-07558` — Daily2026-11-07/Nov06，exact-v1 §3 constrained distribution/Remark与校准角色/蒸馏必要，2+1+2=5；仅部署grammar改变压缩校准目标的差额深入。固定前缀当前singleton直接梯度零不等hidden对未来无用，保free-generation反退、formatter/schema依赖、稀疏率非总参数/真实速度和完整恢复/执行费用；未核代码、全附录或复现。root已授完整PRE窄位，作者实际SAVE并全段/双肩自读，待独立实际POST。

- `SF-2025-ARXIV-2511-16653` — Daily2025-11-22补Nov21；exact-v1，2+1+2=5；sole R94实际§III–IX/Eq1–17/Alg1/TI–V首必要完整采用，writer另核III-C/D/E。仅teacher→score/EMA→mask与恢复状态gap深入，保threshold/严格比较与ties的精确预算未齐、SGD momentum权限、非所有KD优于无KD/资产预算反侧和全费。Latency(min)非推理，未核全曲线/外链/代码/运行，不授硬件加速或LLM保证。

- `SF-2025-ARXIV-2511-16156` — Daily2025-11-22补Nov21；exact-v1，2+2+2=6；sole R96实际§3–6/Eq1–18/Alg1–2/T1–2/§10首必要完整采用，writer另核§3.3 teacher入口局部消费。仅区间probe/局部teacher-input distill/具体ratio重组gap深入，保归一方向非全张量等价、CKA/端点/区间张力、最终恢复/teacher资产和质量预算反侧全费；未核全编辑/图像素/代码，不授任意ratio/净速或INT4普遍冲突。

- `SF-2026-ARXIV-2607-02461` — Daily2026-07-04补Jul03，2+2+2=6；复用root R64唯一必要/日期，仅W离线/A在线norm-direction分解与固定码本生命周期差额深入。保RPBH非Haar/不采精确分布最优桥、AdaLN/BF16不同位宽、fakequant非lowbit kernel/视频峰内存反退与全费；未遍proof/code/视频或复现，不授任意input最优/生产加速。root R80完整PRE授指定单段/注；作者实际SAVE/fullselfread后待root actualPOST，不预I/DAY。

- `SF-2025-ARXIV-2511-15367` — Socrates，Daily2025-11-21补Nov20；完整题摘/事前2+2+2=6，再exact-v1 II–VI/TableI–II及captions必要，仅rowbasevector ISA/私有地址producer消费释放＋tentativeuop过滤hint接口gap深入。保正常提交/完整aliasfault未签、firstrow/latency非cachetruth、VMR强grant/大RIQ反退、offline选较优/关GSA、gem5+DC28nm+CACTI非实芯/全模型及AB3.91-v正文3.19、全地址profile硬件费；不采通用memorysafe recipe/所有DNN净效或SLO。未核全图像素/RTL/代码或复现，current唯一v1无显式纠错；完整PRE/SAVE/fullselfread/同sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-14852` — Socrates，Daily2025-11-21补Nov20；完整题摘/事前2+1+2=5，再exact-v1 §2–6/Alg1–2/Table1–6必要，仅basis-LUT/coeff双reader的warp-layout与forward privatepartialcombine接口gap深入，非Science应用。保8×4warp非全32out、插值/链式导数/端点伪码未闭、不采完整backward/收敛因果或所有basis无损；FP32A100/局部形状、cfg3中间版慢/吞吐-v单层倍率、数据输出/precision软件口径及全制表驻留buffer训练费保。未看曲线像素/实现或复现，不授LLM/SLO；完整PRE/SAVE/fullselfread/同sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2607-01607` — Daily2026-07-04补Jul03；2+2+2=6，作者首次III/IV/V必要，仅FP8INT4/FP8FP8数值准备→统一LUTquery/累加消费接口gap深入。保FTZ/compactproduct非逐bit等价、mode资源/DRAM反侧、综合/模拟-v实硅与batch64局部PPL/全部费用，不授GPU现货支持/无损/ServingSLO，未核RTL或复现。root必要Source/实际owner/完整PRE通过并授本精确窄位，真实保存；自读/sole actualPOST以后到本日事实，不预I。

- `SF-2025-ARXIV-2511-15300` — Socrates，Daily2025-11-21补Nov20；完整题摘后事前2+2+2=6，再exact-v1 §2/3/5/6/AppA–C/Table1–9必要，仅forward混合时钟/训练clip与range分责gap深入。保FP32master/STE、DINO部分FP与blendcap、clip非删零/冻结、EMA不保证严格缩grid、zero-point/伪码频次不补完整recipe；W8/ABF16-vA8、原FP参考/匿名backend与Table1+.3非caption2.3、onchip-vhostdecoder/全费均保。未核AppD全结果/图像素/实现或复现，不授全格式无损/全硬件兼容或净速；currentv2无显式纠错只信号，完整PRE/SAVE/fullselfread/同sole actualPOST以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-15323` — Socrates，Daily2025-11-21补Nov20；exact-v1旧题名Joint Implementation Selection and Scheduling，事前2+2+2=6，§2–8/式1–11/Table1–3及captions必要，仅configured implementation e-node/port timing与selected-path消费gap深入。保dtype/bitwidth/rewrite前提、候选最长路径非选中路径、top-k/ASAP非完备/最优、Eq8–9打印式不作完整合法化、profile/schedule非post-route/全程序与LUT/超时/全费。v2新题名/双HLS/倍率不回填，不采浮点无损、完整MILP/任意多root或LLM SLO；未核图像素/RTL/代码、综合或板卡复现。完整PRE/真实SAVE/fullselfread/同sole actualPOST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-15505` — Socrates，Daily2025-11-21补Nov20；exact-v1 II–VI/TableI–III及captions必要，事前2+2+2=6，仅固定PU上指令化mapping/REQ-ACK-BID与buffer消费gap深入。保离线生成/host装载非在途安全热切换、WAIT清状态/反压、连续分区与weight调度分开、名义token延迟非全竞争界、ResNet50/U50/INT8范围和baseline功耗假设/全部费用；不采普遍2.7x、实测净能效、任意DAG无冲突或LLM SLO。未核图像素/RTL/代码或板卡复现；完整PRE/真实SAVE/fullselfread/同sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-15503` — Daily2025-11-21补Nov20，exact-v1 II-B/III/IV-A–E/TI/V/TII/VII，2+2+2=6，data分区→代表访问逆像→loop/全部访问与host-bank重排联合consumer gap深入。保speculative alignment/最坏长度剪枝非最优证书、predictor条件均值、backend命令/算子限制、小RED反退与placement共变/全费；全部模拟非实芯/任务质量或生产SLO，不采abs/主文不一倍率。未看曲线像素/核源码或复现；完整PRE/真实SAVE/fullselfread/sole actualPOST只后到真实层，不预DAY。

- SF-2026-ARXIV-2606-26650 — Daily2026-06-27补Jun26 arXiv事件；readerB B16标准必要/原2+2+2=6，仅assignment proxy-v-reconstruction消费差额，保E hard math/coding大退/CAT-Q+不同校准、软硬阶段/60epoch全费及nominal-v-runtime格式分责。B13精确ICML更早body未证/global-first限制保，不补造早公开；未核代码/kernel或复现。actualowner/完整段独核通过，实际POST以后到层为准。

- `SF-2025-ARXIV-2511-11062` — Maxwell，Daily2025-11-18补Nov17；[LiteAttention exact-v1](https://arxiv.org/html/2511.11062v1)§3.1/4–7/Alg1–2/T1–3必要，2+2+2=6，仅当前warp资格→后step producer/skipmetadata gap深入。保单调未重验/阶段身份、局部weight非全误差/伪逆nullspace反侧、H100实现-vH200eval/十二prompt与质量分项反退、kernel-vrun/校准和全部费用；不采严格等价/完整error界、所有无降、预计70%或线上SLO。未核全像素/kernel源码/复现，完整PRE/原稿SAVE/fullselfread/sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-10991` — Maxwell，Daily2025-11-18补Nov17；[HPAC exact-v1](https://arxiv.org/html/2511.10991v1)为CALLIC2412.17464/AAAI DOI32494的重要扩展，原2+2+2=6不重复评分。只跨patch/CSI-vCCI的分组因果activation与active-kernel消费者差额深入，III/IV-A1–3/B1–3/Alg1、自然图像相关V-A2–3/B2/TIII/C6–7/TVII必要。保早稿MDL/PETL非新、group边界/数值codec未闭、传量化adapter/全sidebits、CSI约10%相对CCI非旧十一倍、编码-v适配时费不同及r16反退；不采HBD/医学或Science应用/普遍redundancy或净SLO。未核像素/源码/bitstream复现；完整PRE/真实SAVE/fullselfread/同soleactualPOST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-13940` — Cicero，Daily2025-11-20补Nov19BJT；消费Hubble R41 exact-v1 §3.1–3.2/T1–3、§4.1–4.3、C原语/D storer-communicator与E/F必要，2+2+2=6，仅CE/TMA/register与通信SM位置/peer映射消费差额深入，不二Methods。保同形region/VMM-multicast粒度、预分配非免完成、内存序/epoch未全面验收、单8H100/BF16+FP32acc/首半EP/部分shape反退及全部映射buffer通信同步/编译调优费；不采跨节点、完整内存模型证明、整模型净速或SLO，未核像素/代码或复现。完整PRE/实际SAVE/fullselfread/solePOST只本日后到真实层。

- `SF-2025-ARXIV-2511-11070` — Maxwell，Daily2025-11-18补Nov17；[exact-v1 PDF](https://arxiv.org/pdf/2511.11070v1)p4/6/9–13/18–25必要，2+2+2=6，HTML404不作证。仅固定random-database/受支持有限循环的推测状态重放-v确认轮score提交gap深入；保无while/任意副作用、实数定理不授浮点/AD全过程、最小合法score6-v错误累加8、2080Ti/首step100seed与whole-step-v-score/依赖阶/专用及手写反退/显存放大和全部重放/编译回归费。未核AppA完整证明/图像素/实现或复现，不授一般GPU/LLM净速；全文PRE/窄SAVE/fullselfread/same sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-11248` — Daily2025-11-18补Nov17；T-MAN exact-v1 §2.2/3–7全部必要/式1–4/T1–4，2+2+2=6，bit-serial双phase consumer与LUT tile/TCM spill gap深入。保借用子集查表、格式/粒度对照差异、完整临时容量、两手机batch1/1024→128及长context/可编程限制；不采所有NPU通用、全任务无损或SLO，未核图像素/代码/复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-10909` — Daily2025-11-18补Nov17；MMA-Sim exact-v1 §III/V/VI必要沿旧核心补本采用，2+1+2=5，黑盒MMI→受限数值reference的具体gap深入。只特制/随机差分与instruction语义绑定，保NaN payload例外/非穷举、FP32out非固定accum与硬件/软件/全模型分责；不采完整ISA/全bit保证、通用修复或训练稳定/SLO。未核§IV全算法/全附表、代码/实机或复现；全文PRE/现场位核/SAVE/fullselfread/同sole磁盘POST以后到canonical为准。

- `SF-2025-ARXIV-2511-10442` — Daily2025-11-15补Nov14；exact-v1 §3–4/Alg1–2必要，2+2+2=6，低轴bin→全维距离候选/离散index-v-continuousbackward具体gap深入。保row/eligible/width数值guard未闭不抄exactrecipe、A100/CUDA12.1/2.5/均匀点/有限run、d10反退及全费，不采全GNN/SLO；currentv2 PCA/contractive理论/atomic及非trainedlatent界已定点核但不倒填本窗。未核代码/复现；实际PRE/SAVE/POST见本日canonical及sole review。

- `SF-2025-ARXIV-2511-07985` — Daily2025-11-13补Nov12；writer §43 exact-v1 III–V/命令TI/三buffer设置及sole R84 III–VI对应有效复用，2+1+2=5，spatial/allchannel跨层复用与bank/buffer职责gap深入。保GBUF串行/融合边界/halo、GBcore/算子/并行与容量联变、LBUF反退及剩余cycle/energy/area口径，Ramulator/Accelergy/能耗缩放非实芯或等输出证明；不授通用PIM/LLM已实现/全服务净速。所有mapping/命令/额外硬件与独立数值任务费用保，未核图像素/代码或复现；完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST只本日后到层，不预I/DAY。

- `SF-2025-ARXIV-2511-07665` — Daily2025-11-13补Nov12；writer §43 exact-v1 III–VI/Alg1–2/TI–II首次必要与sole R83对应有效复用，2+1+2=5，局部算法支持/空间分区/parent cache与bank layout gap深入。只有限算法—执行协同，保global FPS/kNN非等价、midpoint零span不保证progress、threshold反退、重训及28nm EDA/cycle非流片和全费；不采任意输入终止/几何无损、通用硬件/LLM或净速。未核图像素/代码/layout实物或复现；完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST只本日后到层，不预I/DAY。

- `SF-2025-ARXIV-2511-08158` — Daily2025-11-13补Nov12；writer §43与sole R82 exact-v1 §2–4.5/式1–3/Alg1–3/表3–4必要有效复用，2+1+2=5，CSR向量/BCSR矩阵输出行分责gap深入。只格式/plan/profile/数值与共享memory分责；保FP16widenFP32、未闭rowptr/端点不补recipe、N32/4822-v20/三GNN人口、精度倍率次序差额与转换/H2D排除、异功率边界及全费。不采全shape最优/通用energy/SLO、已核代码或TensorRT已实现；未核图像素或复现。完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST只据本日后到层，不预I/DAY。

- `SF-2025-ARXIV-2511-08914` — Daily2025-11-14补Nov13；exact-v1§4–5.7/T1–6，2+2+2=6，R14首次必要消费，ViT→projector→LLM三阶段/teacher双向KL差额深入。保weight-only、680kQAT/BF16teacher、2bit相对倍数非绝对/8B4bitMBQ反侧、S25图非E2E与全部费用；不采免训/PTQ或全链加速，未核kernel/图像素/复现。完整PRE/精确位/SAVE/fullselfread/solePOST只后到事实。

- `SF-2025-ARXIV-2511-07776` — Daily2025-11-13补Nov12；exact-v1 §3–6，2+1+2=5，sole R11首次必要，stream rate/symbolic memory-IR gap深入。只dynamic routing/stop/显式memory与schedule取舍；保Qwen3-30B-A3B/Mixtral/GQA traces、cycleapprox非实机、1.45x速度对2.18xmemory下降、multiplex带宽反退/spill下界/自动pass未实现及全费，不授完整编译实现/最优SDA/生产吞吐。未核代码/复现；完整PRE/精确位/SAVE/fullselfread/同sole实际POST仅后到真实层。

- `SF-2025-ARXIV-2511-05215` — Daily2025-11-11补Nov10；[NeuroFlex exact-v1](https://arxiv.org/html/2511.05215v1)§3–9必要，2+2+2=6，仅column异构整数执行/离线计划分责。保QCFS/range/23vsT=L未齐、同PE非同面积/模拟非实机、BERT cost非全胜/全费，不授后版element或通用exact。未核代码/图像素/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical，不预日级。

- `SF-2025-ARXIV-2511-04768` — Daily2025-11-11补Nov10；[FuseFlow exact-v1](https://arxiv.org/html/2511.04768v1)§3–8必要，2+2+2=6，仅稀疏跨expression view/POG与延迟stream构图差额。保用户fusionregions/非autoscheduler、copy/重算反侧、cycle模拟与小RTL/额外并行硬件及全部费用；未核A5/6完整程序、源码或复现。完整PRE及真实SAVE/fullselfread/same solePOST只本日canonical后到，不预日级。

- `SF-2026-ARXIV-2611-05304` — Daily2026-11-05窗Nov04，[exact-v1](https://arxiv.org/html/2611.05304v1) §3–6.2/Alg1/§5配置必要，2+1+2=5，采用量化/依赖处深入。仅跨loop联合码与codebook拟合、就绪后编码及重构attention合同；保GPQA calibration/各模型独立拟合、质量/效率不同sink-recent窗口、低位质量反退/Prefill变慢、maxfit不同batch peak非SLO及准备/元数据全费。root R16唯一必要/actualowner/完整PRE通过后窄SAVE；本人自读与sole actualPOST按后到真实记录，不预I/DAY，未核代码或复现。

- `SF-2026-ARXIV-2606-25087` — jun26-a，Daily2026-06-26补Jun25；exact-v1 §3–7/Alg1–4、§8.2/9/T6/12/T10/13必要，原2+1+2=5。只独立坐标box/bit距离正则/midpoint产物与QDQ分责；保soft期望非全域lowloss、W4同epoch反退/延长训练、Tiny100-v-300epoch未闭、first/last FP、后LSQ/activation STE及双端点全费。未核code/复现/全附榜，不授Transformer已验、精确统一recipe或低bit执行；root R81实际owner/原稿PRE并授本窄位，实际SAVE与完整新增/两肩/本注自读后交指定唯一非writer actualPOST，不预I。

- `SF-2026-ARXIV-2611-00506` — Daily2026-11-04窗Nov03，2+2+2=6；root35唯一首次必要实读[Weights That Stay exact-v1](https://arxiv.org/html/2611.00506v1#S3)§2.3/§3–4全部核心及§5.1–5.7主要控制/反侧与结尾（inspectparts278–699，遗漏486另补），本人仅消费其Source/实际owner及完整窄PRE，不第二Methods。仅固定vocabulary weight跨serial draft walk驻留与whole-walk融合/跨CTA提交分责；保proposal分布、portable ordering与全部/部分驻留的workspace/量化取舍、近零acceptance差非逐token一致，以及加载/同步/双路验证和质量回归全费。不授完整随机采样认证、可移植relaxed保证或Serving SLO；未核代码、图像素或复现。本人按root唯一授权单段+marker/本人注真实SAVE，完整新增/直接两肩/本人注已自读，实际POST待root，不预I或DAY。

- `SF-2025-ARXIV-2511-04136` — Turing，Daily2025-11-08补Nov07；exact-v1 PDF p1–17/§1–6/T1与caption、NVIDIA官方T4规格反侧，2+2+2=6，仅共享DAC空间摊销/时间归约及负载/利用条件差额深入。保40nm仿真/2GHz-r2估算、HBM芯片边界/动态QK-SV与ADC忽略、T4 406.25W对官方70W冲突、ViT独立noise/PTQ-QAT与FPoutlier补路及全费，不授完整GPT3实芯/纯INT8/大模型鲁棒或两数量级净省。未核图像素、SPICE/代码/芯片或复现；完整PRE/root精确位/实际SAVE/fullselfread/same solePOST只本日后到真实层。

- `SF-2026-ARXIV-2611-01426` — Daily2026-11-04窗Nov03，2+2+2=6，数值/重放采用域深入；[FlyWheel exact-v1](https://arxiv.org/html/2611.01426v1#S3.SS1)由root R298唯一首次必要实读§2.3/3.1–3.2/Alg1–4、§4/5.1–5.2及E必要域，本人仅消费该完整Source与PRE，不第二Methods。仅受检固定anchor快路、块入口快照重放与layout/独立工作暴露；保首tile可见性/Value幅度/casts/舍入、pending PV结清、BF16分层逆近似、repeated-key误差、v7x RULER反侧及全部布局/VMEM/编译/回归费用。不授浮点无损、独立增益或完整Serving SLO；root未全附表/源码或复现，本人不冒已读。root实际owner/完整稿PRE后，nov04_admission_calibration按唯一授权单段+marker/本人注真实SAVE；完整新增、直接两肩与本人注已自读，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-02501` — Daily2026-11-04窗Nov03；nov04_admission_calibration唯一首次必要实读[SpecPilot exact-v1](https://arxiv.org/html/2611.02501v1)§2–4/5设置、6.1–6.3与C–F相关布局/预算/直接反侧，保2+2+2=6。仅采用不改变原BF16网格的可逆指数编码与精确escape分支，区别于既有量化后索引熵编码/格点escape；不另写Ch48树调度。保逐权重bit恢复不等GEMM/引擎bit相同、greedy限定与有限tokenforcing非全输入证明、异常分布/解码成本、TLV及batch反退、全部制备/搜索/双draft/验证与回归费；未核图像素、代码或复现，不授随机采样无损/生产SLO。root实际owner/完整原稿PRE通过后，本人仅按授权窄位实际SAVE；已完整自读新增、直接两肩与本人注，限定diffcheck通过，实际POST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-01707` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+2+2=6。本人首次必要exact-v1 §3–4/§5关键结果与反侧、B2–3单block噪声、D1–3、E3–4、F1排列资格、G2–3与I compute，slice20-01707原件；仅ADC输出partialsum传播/曲率proxy与macro分组resolution预算，非成熟permutation本身新。保Fisher非完整Hessian、噪声/局部Taylor条件、greedy非最优、Qwen/ViTLarge反退、静态排列与RoPE/head接口、七projection modeled Eproj/iso-traffic数字反事实非全模型实测，以及全校准/graph/探索失败费用。未核全逐任务表/图资产/代码或芯片复现，不授无损、真实吞吐或部署净省费。root具体PRE采纳后按授权单段及本人注实际SAVE；完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-03079` — Daily2025-11-07补Nov06；exact-v1 §I–III/TableI全部有限必要、旧SUP/Dalton有效层分责复用，2+1+2=5，pruning与folding/瓶颈层资源共同搜索gap加深。保静态连接/heuristic/不合层dense与精度1.09pp反退、throughput非latency及完整费用，不采headline压缩/LUT分母或大模型/SLO。官方FPT2025 Dec03同题program仅处理具名会议信号、不授会期first。未核图像素/RTL/实板或复现，位宽/clock/完整host预算未披；完整PRE/SAVE/fullselfread/sole POST只以本日canonical实际后到层为准，不预DAY。


- `SF-2026-ARXIV-2610-41408` — Daily2026-11-03，2+2+3=7；exact-v1必要Source与R85 actualowner独核；仅operatorfunctionmetric/precision分配/固定index后codebook校准分责，不授fullHessian全局最优；保直接反侧与全部费用。root原双锚/段数+本人note SAVE，完整自读/唯一actualPOST以后到事实；未核代码/复现。

- `SF-2025-ARXIV-2511-02043` — Curie，Daily2025-11-06补Nov05；exact-v1 §2.1–2.3/§3.1–3.7/§4.1–4.4与§5–6首次必要由sole R31实际完成，2+2+2=6，作者消费后只拟structural fusion轴/单tile消维/logicalgrid差额。Neptune语义修复不重写；保finalmax/浮点/反向资格、mask构建摊销与Flex/library反胜、A100/H100局部配置和全部编译/执行费，不授任意attention或当前PyTorch支持。未核源码/像素/复现；完整PRE/实际SAVE/selfread/solePOST只本日canonical后到真实层。

- `SF-2026-ARXIV-2610-37673` — Daily2026-10-31/Oct30，2+2+2=6；root R50实际读exact-v1采用核心/评价/关键反侧与当窗公开/notice，作者复用有效必要，当前完整actualowner/双侧已亲读，只所报缺口深入。正文保人口/未证项、全部成本与旧分支，不授通用安全/质量/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38661` — Daily2026-10-31/Oct30，2+2+2=6；root R43实际读exact-v1 §3/4.1/4.3–4.5/limitations与直接反侧，uniquev1/currentnotice/Fri30核，作者复用必要。仅闭环group-interaction搜索差额深入，短Wilson非全局保证/nominal精度非kernel/6到0实机反侧及全费近正文；未核实现/复现。依root窄授SAVE，完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38983` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §3/4.1/4.8/5.1必要证明梗概/7.1–7.3/7.6/7.8/8与uniquev1/notice/Fri30组，作者复用必要域，不冒称同附件亲读。仅precision-plan条件oracle/inconclusive差额，δ模型非固定input重复频率/finalguard未GPU与检查全费近正文，不授普遍sound/零误报；未核实现/复现。依root双锚窄授真实保存、完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2025-ARXIV-2510-26771` — Daily2025-11-01补Oct31；exact-v1 §2–3/5/Thm1/Eq1–23/A–C/T1–5必要，2+2+2=6，仅序列轴能量集中/混bit row producer深入。保minmaxstep/KLT λ-v-λ²/主文−C与A2+C冲突、连续近似非硬件最优；局部范数界不代causal prefix，LVM混精度异预算/任务反退、A100单步overhead非净速与全费。不采完整recipe/无损/通用AR或Serving，未核像素/CUDA源码/运行复现；PRE/SAVE/selfread/actualPOST仅实际后到层。

- `SF-2025-ARXIV-2510-23972`，Daily2025-10-30补Oct29，2+2+2=6理论/系统反侧及具体gap深入；exact-v1 I–V/必要C–E/H–K R219。仅binary denoiseconditional→局部两色Gibbs→物理RNG执行接口，保irreducible/aperiodic不蕴实非负可对角谱、f漏slowmode反例/ACP非全mixing证书、latent/K退步。原语测量非全阵列，主6×6um与App6×6mm错单位不采、10000x仅预测且GPUFP32估计/Zeus仅VAE3点；权值刷新/offchip/host/codec全部费保。未核PDK/源码/实芯阵列/复现，不授无偏/成品能效/LLM替代，完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-26446` — Daily2025-11-01补Oct31；消费Halley R112 exact-v1 §3–6/Eq1–9/Alg1/T1–5/A–C/E/T6–9/F首次必要，2+1+2=5，仅两路残差交替producer/已有U-V恢复差额深入。保diagonal/BRP非exact子步、形状/逆/zero与稀疏rank未闭、目标收敛不授参数或全网、dense质量反退、局部5seed非全实验CI；ViTCoD模拟和有限nm-vLLM实测分开，全metadata/双分支/校准迭代/恢复费。不采无损/全局最优/通用1.63x，未二读Methods/全D表/像素/源码或复现；PRE/SAVE/selfread/actualPOST只真实层。

- `SF-2025-ARXIV-2510-26742` — Daily2025-11-01补Oct31；exact-v1 §1–7/T1–3，2+1+2=5，独立输出区域混合tile/仅尾部split-K具体gap深入。保局部<.1ms、barrier实测反慢/驻留不自证、L2/roofline假设、RTX4090/BF16/空prompt/chunk63/resize排除与全费；480Hz/fullstreaming只是未闭sketch，不由10次接笔授完整feedback或物理安全。未核图像素/代码/真机复现，必要/PRE/SAVE/POST只本日唯一reader实际层。

- `SF-2026-ARXIV-2610-37336` — Daily2026-10-29，2+1+2=5；复用R49首次必要，作者核§4有限pool/区间search/writeback真error及centroid/MoEcodebook actualowner。主LG Oct28new1424+唯一v1/20pages Comments无notice；保surrogate与全局/真objective分责、scale finetune另步、bpw未闭与全费。root授centroid后两段+本注，SAVE/全自读待actualPOST；未核实现/复现。 后到行政同步：root R59 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2025-ARXIV-2510-26463` — Daily2025-11-01补Oct31；MIREDO exact-v1 §III–V/Alg1/TII–IV与评价文字，2+1+2=5，operand/level缓冲容量选择与stall-aware mapping具体gap深入。只采联立计划接口，不采全空间最优/完整方程recipe、模拟EDP为实机净latency；保factor coarsening/每层5min、INT8卷积/custom simulator/PCACTI及全费。未核代码/RTL/仿真运行/图像素，必要/PRE/SAVE/POST只据本日唯一reader真实记录。

- `SF-2025-ARXIV-2510-25977` — Daily2025-11-01补Oct31；exact-v1 NeuronMM §3–5/T1–7，2+2+2=6，XUV strip/consumer布局/rank-tile具体gap深入；current NeuronMLP不倒填。只采防重算的片上strip与消费布局协同，不采有歧义whitening recipe、整MLP无HBM或headline净速；保单core16GB/BF16局部shape/spill、恢复后质量退化、输入输出吞吐分母与全部制备/运行费。未核代码/图像素/复现，必要/PRE/SAVE/POST只依本日唯一reader真实记录。

- `SF-2026-ARXIV-2610-37386` — Daily2026-10-29，3+2+2=7设计反证深入；首必要root R21 [exact-v1](https://arxiv.org/html/2610.37386v1) §2–7/B/C/G直接消融/J实际独核复用，作者只核拟采§5与actualowner；保equalreads/开发费/recovery与speed反侧。root R25 actualowner/完整PRE通过，R27实际完整新增/双侧/本人注POST通过；未核代码/复现。

- `SF-2026-ARXIV-2610-37200` — Daily2026-10-29，2+2+3=7，[exact-v1](https://arxiv.org/html/2610.37200v1) §3/4.1–4.5/5.1–5.2/5.5/7；只组件声明/联合放置/单CTA transfer与代码可信边界，保same-source与短context反侧及全费；root R15必要/完整actualowner/PRE已过，R19实际完整新增/双侧/本人注POST通过，未核实现/复现。

- `SF-2026-ARXIV-2606-25426` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25426v1)§2–4.7/T1–6/Limitations，2+1+2=5，kernel归因实际gap深入；只采loaded-v-pure/MTpanel与packing交互归因，保单T8103/precision差/抽样bit检查/CPUproxy/热prefill反退与全费，不采唯一issueport/全tensor逐bit/跨芯片普胜或SLO。未核代码/复现；root R31必要Source/actualowner/逐字PRE通过并授指定单段+本人note，作者已保存，自读和实际POST以后到记录为准。

- `SF-2026-ARXIV-2606-23568` — Daily2026-06-24补Jun23；exact-v1 §3.2–3.6/4–5必要；只固定方向重调保留σ，保Fisher/二阶近似、damping/选择非联合global、预存曲率计时缺费与全成本。2+1+2=5，小gap必要采用深入。未核代码/复现；root R25独立必要Source/实际owner/PRE通过，actualPOST只据本日canonical后到层，不授DAY。

- `SF-2026-ARXIV-2606-23019` — Daily2026-06-24补Jun23；ScalingAttention exact-v1 §3–6/C必要，2+2+2=6；仅校准union支持/离线fidelity预算与bitmask消费分责，保非weights唯一因果/非全prompt、粗tile反退、巨大offline费用与全费。未核代码/复现；root R13必要Source/PRE通过，actualPOST以后到canonical为准，不授日级完成。

- `SF-2026-ARXIV-2606-23419` — Daily2026-06-24补Jun23；2+2+2=6，GRINQH exact-v1 §3–6/C1–2/E2必要；仅input逐channel分档/bit-plane消费，保bmax驻留、reference-v-kernel/Prefill-v-Decode、batch1反侧与全费。未核代码/复现；root R11必要Source/PRE通过，实际SAVE/POST只据本日canonical后到层，不授日级完成。

- `SF-2026-ARXIV-2606-23406` — Jun24补Jun23；exact-v1 §4/5.1–5.4/6.6/T10/8必要，1+2+2=5。仅变长有损code的substream offset/流内串行与GPU消费取舍；保pseudoquant质量/真实resident分门、H100 memory win非速度、dither可选及全费，未核kernel/代码或复现。root R6具体owner/PRE通过，已按窄位保存，实际POST另记，不预DAY。

- `SF-2026-ARXIV-2606-20128` — Jun20补Jun19；v1 §3–6/T2/4.1与5分类必要见A112，原3+2+2=7。actualkernel-contract正文已有输入/数值reference/controls；仅纠Ch36本人trace量尺与owner，不新增同义正文。保15control/9handcraftedbugs、absoluteonly阈值/contiguous支持、BF16代理与五GPU非全域；未核代码/复现，实际PRE/SAVE/POST以后到。

- `SF-2026-ARXIV-2606-19993` — Jun20补Jun19；v1 §3/Eq1–6/Prop3.1/§4/T2–9与A.2/A.4.3–4必要见独核§144，原2+1+2=5，逐元素influence-ALS具体gap深入。保proxy多扫反退、正权/分母条件、V低秩而K全维/O3归因和小batch171%反慢；未核实现/复现，PRE/SAVE/POST以后到为准。

- `SF-2025-ARXIV-2510-22489` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22489v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增通用/目标校准分区是重要性提案非语义真值；不采用原文重叠不等式和期望拆分作严格证明。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

- `SF-2026-ARXIV-2606-19565`，Jun20补Jun19；消费sole§48唯一exact-v1必要，2+2+2=6，作者actualCh49梯度/局部bit表/conditionalartifact与embodiedphase/DyQ完整两肩已读，仅global×worstprogressbin四边界静态量化artifact差额深入。保teacher-forced proxy非causal/闭环risk、组合低FP/过强temporal反侧、校准/trial/seed/完整latencyND与WbAb b²边界及全费；未核实现/复现，sole§57整体PRE通过，SAVE/selfread/actualPOST仅本日实际层。

- `SF-2025-ARXIV-2510-13757` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §II–IV/TI–II与Hegel R23唯一必要复用，2+2+2=6，仅时间离散/62step导出/延迟buffer与训练部署差额深入。保1ms/62ms受限约差5%、GPU FP32五seed/Loihi int8一seed、单输入片上重复与Jetson batch/L2状态不同；NxKernel成员请求未核，不采250x全请求能耗、实现复现或TensorRT原生SNN，完整PRE/SAVE/selfread/solePOST按canonical。

- `SF-2026-ARXIV-2606-17471` — Daily06-18补Jun17，2+1+2=5，root首次必要§31完整消费。仅diffpair commonmode/variance和weight-range→device-informed目标接口；保AppendIX/X绝对值对主文signed的限定、Eq4丢+1/一般xj²与correlation、20h拟合及16次模型噪声非实硅、BERT仍退与L2只MobileNet及全费。未核代码/复现，不采完整recipe/任意设备/能耗或SLO。作者actualowner/完整稿，root独核/PRE通过后作者窄SAVE，实际写后见本日canonical后到层、不由本注预签。

- `SF-2025-ARXIV-2510-13713` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §2–5/A.2–3与Hegel R35必要/反侧复用，2+2+2=6，仅mask连续松弛/FW/round与预算内saliency锁定差额深入。保k为保留数、0.9k非90%全部权重、局部error下降而PPL可更差、Qwen14B2:4反退、C4校准/迭代全费；未认证E全proof/binary全局最优、未核实现/复现或kernel/墙钟，不授稀疏即净速，完整PRE/SAVE/自读/solePOST按本日canonical。

- `SF-2025-ARXIV-2510-13401` — Daily2025-10-17补Oct16；exact-v1§III–V/表I–IV必要，2+2+2=6，只采GGUF字段/bit-slicer、共享dot与格式scalar消费者分责。保Q2K/Q3K-W和Q8K-input、KV260/同板NEON、10runs/66in10out/部分MatMul、BRAM/回DRAM及overall-tokenrate口径边界；Q4–8与连续层片上仍future，不授任意GGUF、GPU或全服务净速。未核实现/复现；完整PRE/真实SAVE/自读/sole实际POST按本日canonical后到层。

- `SF-2025-ARXIV-2510-13760` — Daily2025-10-17补Oct16；exact-v1III-C/III-A-B/IV-B表II最低门与必要，2+2+2=6，R28独核N→P。只采2bitpack→int8WMMA与TensorRT动态INT8/plugin upcast、FP16/BF16 variant边界；保OrinNano8GB、117M/8.65M容量训练精度联变、MedMamba更低latency、39x仅lineartraffic/50infer-idle非全请求。未核artifact/复现，不采原生2bitTC、独占quantkernel倍数、临床安全或服务SLO；完整PRE/真实SAVE/自读/sole实际POST据本日canonical后到层。

本人注：`SF-2025-ARXIV-2510-14557` — Schrodinger，Daily2025-10-18补Oct17；exact-v1 §4–5/Alg1、7.1–7.4，2+2+2=6，最大元素角色/metadata具体gap深入；arXiv与ACM online同Oct17一family。保32元素多1byte/4.5bit、prefill/decode额外费及RTL/AccelSim非实芯片，不授原生MX零修改/完整服务净速。未核代码/运行复现；实际PRE/SAVE/自读/solePOST见本日canonical。

- `SF-2026-ARXIV-2606-16317` — Daily2026-06-17补Jun16；exact-v1 §2–3/Eq1–7/4.1–4.4/T1–2/A1/T3必要，原2+1+2=5，仅tilemax–runningLSE在线skip与探测/后续计算分责差额深入。保累积/block资格、Value重归一反例、IQ与阈值文字反侧、异源baseline和全费，不授严格无损/optimal或端到端1.61倍；未核图像素/代码/复现。root§96有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§100唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-06834` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06834v1)，2+1+2=5，作者A65唯一必要S3–5/Alg4–6/T1–3/S7，Jason R82限定采用/直接反侧通过。仅ISA exp近似/tiling plan；保e^-15正floor及累积误差/bitcast-mask-oldstate印式不闭、gem5非实硅、Qwen/Gemma速度与FlanT5质量不同人口、MNLI/QNLI F1及Br/VL反退和全费。不采完整kernelrecipe、exactsoftmax/普遍净速或SLO，未核代码/图像素/复现；实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-06957` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06957v1)，2+1+2=5，作者A65唯一必要S2–5、Jason R82限定采用/直接反侧通过。仅blocked/interleaved TCSC、ILP工作集与NEON无gather消费者；保s为nonzero密度、scalar可更快/PReLU不同范围、packing/invertedindex反退弃用、M1only/Clang16、OI估算非实测及5.98x/5.59x异配置全费。Precision/threading/SLO未披，不采任意shape完整recipe/LLM质量或通用净速，未核代码/图像素/复现；实际落实仅本日canonical后到层。

- `SF-2025-ARXIV-2510-07018` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.07018v1)，2+1+2=5，作者A66唯一必要S3–5/Eq3–21/Alg1/T1–6、Jason R83限定采用/纠错通过。仅BN/梯度邻域校准资产producer与真实validator分责；保H=cI/最后FC/局部线性而非精确SAM、Eq17/Alg1同g,g梯度0归一未闭、BN非真实覆盖、Genie Mobile原53.38vs复51.47对本51.89、1.5x更慢/8bit外层及全费。不采全证明/完整recipe、LLM迁移或质量保证，硬件precisionCI/SLO ND，未核代码/图像素/复现；实际落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-33658` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33658v1) §3–7/Eq5–24/AppA/E/F/G及作者I必要，2+1+2=5，仅signed-activation event/residual与projection-local Heartbeat时钟。保λ1/no clipping标量条件、W放大/finiteprecision、T与模型/flow/环境时钟分开、one trainingseed/pairedepisodes非独立训练/NS非equivalence、T4增费不增success、mainBF16与45nmFP32/FP8示意估计非硬件；不采Eq14累计器Σ字面recipe、全policy误差、全链省电、生产deadline或实现复现。root仅授此候选Ch49窄位；sole从完整primary HTML独核核心/actualowner/原完整稿PRE通过（未全I或无关response-fit），实际SAVE/POST见本日ARXIV_MULTI/REVIEW。

- `SF-2026-ARXIV-2610-31931`，Daily2026-10-27；exact-v1 §2.1–2.6/§5.3–5.4/§6.1/6.4–6.5，A3仅A13/A14全部声明/证明及A4 commonsetup/wholemodeloptimizer首次必要。R131当前接口5=2+1+2（原6保）；只sharedtree状态/双cost与laminarforest菜单递归深入。保finite/additive/fixedmenus/disjoint选组/gridround条件、真实loss交互/重测无全局保证、五矩阵adders非area/energy/完整accuracy及menu后续披露；未采用losslesscodec所有IEEEcase/全networkcircuit/Boltzmann或quantum/unified训练强主张，不扩全部附录/图像素/代码。无复现/E2ESLO，PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32127`，Daily2026-10-27；exact-v1 §3/4.1–4.2/5.1–5.2/6所需设置/关键对照/直接反侧、A.1/A.5/A.7、B1 extrinsic/init/β及C限制首次必要，R131最低5=2+1+2。仅soft codeword moments/extrinsic→marginalcommit→fixed-objective exact-localCD深入；保ROI/无锚/稳定点理论不套finiteτ/RHT、clip/damping近似、2bitVAMP-only崩坏/CD必要、3bitCD可损PPL、Mistral反退/三calibdraw非全codebook统计。RTX5090 solver费不含Hessian/export/eval，2bit峰值22.86GB及无E2E；未核全B/E代码证明或kernel复现，不授globalMAP/通用收敛/SLO；PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32243`，Daily2026-10-27；exact-v1 §3.1–3.4/§4.1–4.2/§6kernel scope、A.2offline/A.6implementation与equal-rank决定域首次必要，R131最低6=2+2+2。仅binaryfactor+NVFP4 residual与residentCTA/side/epilogue交接深入；保α乘法/coeff与scales计费、局部sign/refit不授ridge/BF16精确最优、epoch非已核CUDAordering/并发租约、gate/up不支持与batchrank串行反退。等rankbinary/BF16同6.20us，收益不可归bit算术；PPL六signinit非全统计，Llama任务/72B meanKL反退，无模型E2E/SLO。未核全附录图像素/外部代码或kernel执行，不授generic死锁free；PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32878`，Daily2026-10-27；exact-v1 §3/4.1–4.2/5.1–5.2/5.3.2–5.3.4/§6及AppA必要方法/匹配对照/直接反侧，R131最低5=2+1+2。仅谱shape×单点KLscale×经验depthbias与有限ILP代理/统计单位交接深入；保token相关/cross-token省略、empirical-F rank不强制重排拟合factor rank、damped局部度量非真实Hessian、PPL-v-accuracy/Mistral反侧/bias模型差异/梯度与校准费。只用已读T3与主文必要对照，不冒T1/2全格、全部B/C/D或代码复现；无推理E2E/SLO保证，PRE/SAVE/selfread/solePOST仅后到真实层。

- `SF-2026-ARXIV-2610-32279`，Daily2026-10-27；exact-v1 PDF实际p5–10/12/14文字及这些整页视觉首次必要，2+2+2=6，仅tile/order兼容关系、SAP物理资源图与shape-range配置接口深入。保Alg1∞初值/回溯与EDP Merge未闭、fi/pi≤t所谓LP未线性化/离散映射说明，不采用精确最优solver/完整recipe；45nm1GHz模型/缩能耗vs设备实测、balancedMoE、cluster争用与固定硬件/单chip限制。未核全部附录/可选artifact/RTL执行或复现，不授生成correctness/实硅胜出或SLO；PRE/SAVE/fullselfread/sole POST仅后到真实层。

- `SF-2026-ARXIV-2610-32410`，Daily2026-10-27；exact-v1 §2.1–2.6/§3.1–3.2必要算术/关键匹配对照/直接反侧，2+1+2=5，仅固定INT8平行bit-plane归约/共享carry-save residual与valid/drain协议深入。保fanin≤physicalL/跨tile与供数排除、独立重实现baseline/面积功率增加、45nm mapped非芯片、16engine投影与256engine RTL/软件精度分责、条件ReLU早停仅cycle模型。未核图像素/RTL代码执行或复现，不授LLM质量/端到端或全系统能量；PRE/SAVE/fullselfread/sole POST只据后到真实层。

- `SF-2026-ARXIV-2610-32057`，Daily2026-10-27；exact-v1 §2.1/3.1–3.3/A所需梯度，3.4.1/3.4.3、4.1/4.2/4.4–4.6关键评价首次必要，2+2+2=6，仅exact optimistic筛选/逐query恢复与selected-only index replay深入。保tie/排序/64query上限与整组回退、首次仍全scan、detach/loss支持条件；不采用score-replay零重算的未闭VJP状态。512H20 step/单层CP/一step captured selections不同测量域，组合优化非单因果，无质量/SE/CI全训保证；未核代码/图像素或复现。PRE/SAVE/完整自读/sole POST仅后到真实层。

- `SF-2026-ARXIV-2610-31913`，Daily2026-10-27；exact-v1 §2–4/7.1/7.3–7.4/8–11首次必要，2+1+2=5，仅code-address bin累加与unshared/shared reduction的具体成立条件深入。分配律/经典accumulate-then-multiply非新增；保group-scale、samecode RAW、未共享实际更大、σ≤L/2^k/双bin成本、shared仅组件投影/存code基线更大、整数overflow与浮点重排、synthetic/RTL非实硅/模型。未核全部示例/外部实现/RTL执行或复现；PRE/SAVE/完整自读/sole POST只据后到真实记录。

- `SF-2025-ARXIV-2510-04595` — Arendt，Daily2025-10-08补Oct07；原2+2+3=7，直接采用root R483唯一exact-v1 S3/S4/T2/S5.2–3/T5–6/C/D1–2/T8–12/E/T13必要及本轮root独占consumer真差额，不第二Methods/owner。仅SGC不同W′/smooth D*tanh训练辅助、hidden-softmax/teacher KL与部署移除分责；保非ternary部署C、softmax平移不保hidden、round/sign维度未闭与实数SSM/conv/norm。45nm/32bit每op估算非A100BF16实测，microsteps/膜状态/稀疏metadata与全部7B蒸馏/SGC/离线DPO或KTO/回归费保，质量/PPL反退不抹。不采精确转换、全SNN/净能效或SLO；未核全部A/B/F/图像素/代码/kernel或复现，PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-05632` — Cicero，Daily2025-10-09补Oct08BJT；[NpuSim exact-v1](https://arxiv.org/html/2510.05632v1)R275唯一首次必要§3–5决定域/T2–3一次采用，2+2+2=6，仅TP分区/core布局与SRAM/HBM/NoC联合选择深入。保memory模型38.56%误差/有限Ascend校准、仿真与实机/面积分责、PDfusion吞吐与TBT反向及全费，不采全cycle正确/最优通信recipe或真实服务6x/SLO。未核曲线像素/模拟器/芯片或服务复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05544` — Cicero，Daily2025-10-09补Oct08BJT；[PGSVD exact-v1](https://arxiv.org/html/2510.05544v1)A50作者首必要§3/4/Alg1/5设置与决定表切片/6/7/AppA–F、R87独核，2+2+2=6，rank误差门/activationfit差额深入。保有限loss界反例、包络/实际谱分责、CLIP双门与质量反退/全费，撤原B奇异解疑点，不采全网Pareto/无损或SLO。未核全表/曲线像素/代码/复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05528` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05528v1)§2–6/Alg1/T1–4/AppG必要由Galileo R31首备、作者一次采用，2+2+2=6。仅双blockdiag wrapper/2:4core产物与逐层proxy；保理论/实优化分责、denorm/硬件口径未闭、dense质量及naive2:4费用反侧，不补完整recipe/精确倍率/无损或SLO。v1代码未开放，未核实现/全证明/复现；PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04547` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，作者A81/root R82 exact-v1 S3–6/T1–6/B–E/G必要足，只视觉PTQ敏感层/跨图中间K/V prefix与当前patch删除、校准及consumer差额。保delete-only38.51、DINO/PTQ与检索反退、同图norm/跨图cos非语义与universal保证、标签/50k候选及搜索全费；dynamic W8A8/W6A6与AWQ分清，伪quant GFLOPs不授INT净速/全模型SLO。未核像素/代码/kernel或复现，不授所有encoder必须加prefix/任意高norm可删；root R87实际owner/原稿整体PRE直接窄授，作者真实SAVE/fullselfread后root R88唯一actualPOST通过，指定窄位即时释放；仅同步既成末态，不预DAY。

- `SF-2025-ARXIV-2510-02822` — Meitner，Daily2025-10-07补Oct06；[FlexiQ exact-v1](https://arxiv.org/html/2510.02822v1)§2.3–7/Alg1/§8.1–3/T1–4/8.5–9/T7必要，2+2+2=6，父整数表示/嵌套channel边界与组累加执行差额深入。保signed/布局和多档质量、8bit驻留/额外cache、非同INT4 baseline、A100/L40S/小LLM反侧与全费，不采全局最优、无损/HBM纯4bit或SLO。未核图像素/RTL/CUDA代码/复现；PRE/SAVE/POST仅本日canonical实际层。

- `SF-2026-ARXIV-2606-14346` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14346v1)§3–7/E1/T1–2必要，3+2+2=7。仅常量bias/LN统计与masked函数重写边界，保prune/release非无损、consumer合法性/数值容差、shape计数与训练>30×成本反侧，不授任意Transformer exporter或真实runtime加速；未核像素/code/编译复现。作者唯一首备，reader§122必要/actualowner/整体PRE通过并直接窄授，已真实SAVE且reader§124唯一实际POST通过，指定窄位释放，不预DAY。

- `SF-2025-ARXIV-2509-22944` — Singer，Daily2025-10-01补Sep30；[SINQ exact-v1](https://arxiv.org/html/2509.22944v1)§2–3/Alg1/T1–5/A2T7必要，R121/123日门/原2+1+2=5、R131必要通过。只双轴weight幅度代理/auxscale消费与AWQ次序；保零std/累计scale与轴实现未闭、输入协方差依赖、flip非真值/表数反退、14B/32B准备慢RTN、metadata/online scale与全迭代/回归费。未核kernel/代码/复现，不采weightonly即W4A4、全收敛/无损/2×全模型/SLO，后版生态不回填。R138具体owner重叠已按当前DualQuant修为目标/组合次序差额，R141修后整体PRE通过并独立fresh窄授，现按原稿真实SAVE/full新增/完整直接两侧/本人注自读，Sartre R143本项唯一actualPOST通过，I22生效、指定窄位释放；本尾仅行政同步，不重原证/正文/POST或授DAY。

- `SF-2025-ARXIV-2509-23202` — Singer，Daily2025-10-01补Sep30；[MR-GPTQ exact-v1](https://arxiv.org/html/2509.23202v1)§3–5/C/D/E/F必要，R117原2+2+2=6/R129必要通过。仅fixedgrid→离线actorder→还原group/layout与格式特定rotation取舍；保Gaussian/iid/噪声独立与survival恒等桥限制、topoutlier条件/scale无偏未授、NVFP4小组旋转和多任务反退/五seed配置差、B20070BvLLM与RTX5090Qwen8BTransformers不可拼、全部校准/Hessian/grid/变换/scale重排/QAT与回归费。未核图像素/kernel/代码或复现，不授全lossless、全局最优或净费/SLO。R133整体PRE通过并独立fresh窄授；现按原稿真实保存、完整新增/直接两侧/本人注自读，Sartre R135本项唯一actualPOST已通过，I20生效、指定窄位释放；本尾只行政同步，不重Source/正文/POST或预DAY。

- `SF-2026-ARXIV-2606-13054` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.13054v1) §3–4/B2/B7–8/C3必要已实际读；仅finite unary/adjacent-NLL交互与链代理预算分责，保高阶成本反退/shape非物理bits/理论Jacobian假设、ternary/rotation配方边界与全费；不授真实NLL全局最优/无损/SLO，未核实现/复现。root§25必要/actualowner/原两段PRE通过，按窄授真实保存；root§28唯一实际POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-12876` — Daily2026-06-13补Jun12；2+2+2=6；[exact-v1](https://arxiv.org/html/2606.12876v1) §4–7/Alg1/I1必要已实际读；只supervised有序prefix/weighted WMSE与产物identity，保Qwen0.5/Llama8B反侧、index payload非总bits、理论假设与runtime future边界/全部费用，不采无损/任意prefix或实测SLO，未核实现/复现。root§22必要源/actualowner/原两段PRE通过，按唯一收窄措辞真实保存；root§23唯一实际POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-13233` — Daily2026-06-13补Jun12；[exact-v1](https://arxiv.org/html/2606.13233v1) §3–6/B1/B4–6/D必要，2+2+2=6，已深入；只step-relative causal estimator/选择性调温与smallM真实FP4编码→registerFP16-FMA数值路径分责，保双换行proxy、T1/T3反退、校准披露冲突、单B200预算/采样费与高精度退路；未核实现/复现。root必要Source/actualowner/逐字PRE通过，按所授窄位真实保存，root§12完整新增/直接两侧/本人注与§13唯一局部修正POST均实际通过，整合生效、窄位释放；本尾仅同步既成，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-22299` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1](https://arxiv.org/html/2509.22299v1)§3.1–3.3/E3–16/Alg1、4/T1–2/5/A E17–23必要作者82→Einstein78实际采用，原2+2+2=6。只SwiGLU结构原子/加和处共享输出梯度统计与经验二次proxy；保输出cross0而logisticNLL crossH=.25、J期望提取/经验Fisher条件、条件T_i平均遗漏触发频率反序、空路由/Alg1未闭及T1/T2人口/质量反退、G矩阵/完整校准/导出kernel全费。不采精确OBS/全局一致/无损或实测净速，未核全图像素/代码/复现。87原稿仅按89修正导数对象后已获Einstein82整体PRE，root本轮fresh独立新窄授；现逐字真实保存并完整自读，Einstein85本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放；仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-10520` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10520v1)必要，原6分；仅上述有限接口，直接反侧与全费用近文保留，不授无损/全局保证/通用SLO。未核实现/复现；reader§95必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§99唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-10445` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10445v1)§3/4/Limit必要，2+2+2=6。只连续dense/2:4区现成GEMM与剪枝前后置索引补偿条件，保Eq5数量不照抄、近似评分/质量反退、小M/特定B200路径和全费，不授无损/通用SLO。未核实现/复现；reader§86必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§91唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-22512` — Aristotle，Daily2025-09-30补Sep29BJT；[exact-v1 PDF](https://arxiv.org/pdf/2509.22512v1)III–VI/TI首次有限必要作者75→Einstein70实际采用，原2+1+2=5。只当前X×相同数值权重的在线RC填充/失效与双pipeline、分片/队列/背压分责；保signed8绝对值129与128槽桥未闭、4096/512印three矛盾、samecode不同scale/符号不继承、LoRA B非同输入、fullrow/256buffer不同、cycle模拟/15nm综合非实硅、单层power非energy与全部量化/搬运/RC/质量费。未核图像素/RTL或复现，不授全LLM无损/通用SLO。原三项已获Einstein75整体PRE与root本轮fresh独立新窄授，现逐字真实保存并完整自读；Einstein77本项soleactualPOST已实际通过，指定正文/本人注窄位生效释放；仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-26300` — Socrates，Daily2025-10-02补Oct01；Tuning the Tuner exact-v1有限必要B30→HelmR58实际采用，原2+1+2=5/外层搜索器超参和预制时间曲线consumer差额深入。仅既知离线空间的双层调优/费用分账；保962h预制、live估算非完整重跑、score非throughput、GPU留出非kernel留出、模拟与实际执行边界及全费，不授130x端到端/新硬件免测/净节能。未核源码/图像素/复现。原三项已Helmholtz R94整体PRE通过，root本轮fresh明确独立窄授后按原技术稿真实保存；writer完整新增/直接完整两侧及本人注已实际自读，Helmholtz R106唯一actualPOST通过，I18生效且指定位释放；仅行政同步既成，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-23410` — Singer，Daily2025-10-01补Sep30；[PATCH exact-v1](https://arxiv.org/html/2509.23410v1)§2必要/3–5/T1–6、A完整STOICC/T7–8、D/T15，R41日门/原2+2+2=6及R56必要通过。只混合tile物理布局使双phase调优受共享BN/BK约束，非任意tile可互通或Decode普遍优先；保density/sparsity印式差、[.5,1]非零率、2Btoken与one-shot不配平、dense质量反退、Joint/Tile模型人口与GPUhour原单位、两输出长度/硬件收益不同及全部训练/压缩/metadata/调优/生成费。未核B/C/E/G全部额外域、图像素、代码或复现，不授普遍最优/净费或tailSLO。R64原三项整体PRE已过，本轮root独立新窄授后按原稿真实SAVE，Sartre R75本项soleactualPOST已通过，整合生效且指定位释放；仅同步既成行政事实，不第三研究或授DAY。

- `SF-2025-ARXIV-2509-25853` — Daily2025-10-02补Oct01；[SAIL exact-v1](https://arxiv.org/html/2509.25853v1)II-C/D、III–V必要域，原6。Socrates B4首备→Helmholtz R14一次必要/Alg1零输入反例核验通过；仅在线weight-subset LUT跨batch摊销与近LLC搬运执行分支，保表容量/失效身份、硬件改造、类型转换recipe不采用、gem5/工艺估算非实硅、全部费用及CPU/GPU回退，不授全安全/质量无损/当前采购建议。B11原稿经Helmholtz R25整体PRE与root本轮fresh独立窄授后真实保存/完整自读，Helmholtz R32唯一actualPOST通过，I4生效且本指定位释放；未核RTL/代码或复现，不授DAY。

- `SF-2025-ARXIV-2509-25401` — Daily2025-10-02补Oct01；[FlashOmni exact-v1](https://arxiv.org/html/2509.25401v1)§3–5/Alg1/Eq1–4/T1–3及A.1.1–3必要域，原6。Socrates B3首备→Helmholtz R13一次实际必要采用；仅统一两类省算资格与Q/O projection消费者，保线性可交换条件、完整刷新/全部metadata与缓存费用、质量反退及microkernel/E2E分责，不授任意DiT/elementwise无损。B10原稿经Helmholtz R24整体PRE与root本轮fresh独立窄授后真实保存/完整自读，Helmholtz R29唯一actualPOST通过，I3生效且本指定位释放；未核代码/像素或复现，不授DAY。

- 2026-06-10增量补查：`SF-2026-ARXIV-2606-07819` / TOGA exact-v1，2+1+2=5。作者main§2–3/4.1–4.2/4.4–4.6/5–6与actualowner已读，jun10_review §61必要/唯一稿通过，root窄授MoP后保存一段。仅静态width×precision同CE/理论byte搜索，非在线tokencontroller；保shape公式不闭不采export、softbudget非严格/最优、quality/kernel分验与理论byte非完整resident，任务退及全准备/搜索费。TOGA-q与jointTOGA不混，prefill融合与KV量化混因、decode仅peakmemory非TPOT；未核缺失Appendix/完整实现或复现，待唯一POST。

- `SF-2026-ARXIV-2606-07116` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07116v1) §3.1–3.4/§4设置/T2/组数/§5；2+1+2=5，outlier转组内sharedoffset由asymmetric zero-point承接，保消费者逆变换/在线成本、4.25有效bits与格式限制，不采真实部署时延。 root §32必要/actualowner/唯一稿实际通过授窄位；作者真实SAVE待唯一非writer POST，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2606-09080` — Daily2026-06-10补Jun09；[Beyond FLOPs exact-v1](https://arxiv.org/html/2606.09080v1) §3–5，2+2+2=6。仅MNK跨operator传播与动态索引/static-graph成本；保Llama3.1-8B/RTX Pro6000 Blackwell、CUDA Graph/对齐、dynamic-M恢复10000vs5000及static-K不可同LoRA merge，不授通用剪枝排名或同训练预算因果。jun10_review必要/actual owner及原段已独核，root仅授CODA后窄位；作者按稿实际保存，待唯一非作者实际POST。未核代码/设备复现，不代表日级验收。

- `SF-2026-ARXIV-2606-08761` — Daily2026-06-10补Jun09；[APEX4 exact-v1](https://arxiv.org/html/2606.08761v1) §2–3/5，准入校准2+2+2=6，受实际owner差额深入。仅group partial sum串行scale、K/G与TC/CC相对配比；保同ρ异GPU、A100 Qwen mix仍反退、小batch W4A16可更好、rotation/256样本/10epoch恢复费及完整质量/执行分账，不授ρ充分阈值/生产SLO。jun10_review必要/actual owner及原段已独核，root仅授粒度首段后窄位；作者按稿实际保存，待唯一非作者实际POST。未核代码/设备复现，不代表日级验收。

- `SF-2026-ARXIV-2606-00567` — Daily2026-06-03补Jun02；supp_jun03_close。正式2+1+2=5，R191准入/date、R192必要/actual Ch49及明确收窄经root授权真实SAVE；只跨M token的column OR粒度、denoise hotset身份与τ/r两校准量的静态layout资格。保非shape-matched因果、Jaccard增长冲突与reuse旧输出/质量置零两operator不齐，隔离联合quality-cycle点；单GDDR模拟/全部profile、mask/重排/生成回归费与dense退路。作者已完整自读实际新增/完整直接两侧及本人注，非writer R193唯一实际POST通过，整合生效/本窄位释放，未核实现/像素/复现，不授DAY。

- `SF-2026-ARXIV-2606-00289` — Daily2026-06-03补Jun02；supp_jun03_close。6分；固定Q/独立无偏相邻舍入下最坏单位方向与分布平均两码本目标；不照反写概率recipe，B单位球支持窄对象，保最坏1%反侧、搜索fallback、每向量码本/全部准备及consumer费。必要原证见本日SUP_CLOSE_BATCH6_20261025.md；R185必要/actualowner/原literal经root授权后真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R188通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-02358` — Daily2026-06-03补Jun02；supp_jun03_close。6分；CHIMERA同sharedL2 bank交错与narrow-control/bulk仲裁，硅测20k窄读与模拟多cluster分账；保面积/频压/derived子模型/非WCET及全执行成本。必要原证见本日SUP_CLOSE_BATCH6_20261025.md；R185必要/actualowner/原literal经root授权后真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R188通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-01412` — Daily2026-06-03补Jun02；supp_jun03_close。5分；GPTQ同sweep保全精度吸收坐标及fixed-grid同surrogate交替条件。保增广H奇异/数值、infinite-grid与有限bit分离、近似分解及任务反退、全校准/两路执行费。必要原证见本日SUP_CLOSE_BATCH2_20261025.md；root授权采用，R180必要/actualowner/原literal通过后已真实保存，作者已完整自读实际新增/完整直接两侧与本人注，非writer唯一实际POST R184通过，整合生效/本窄位释放；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-06063` — Daily2026-06-06补Jun05；[Deopt-Reopt exact-v1](https://arxiv.org/html/2606.06063v1)III–VI/TI–II必要，正式2+1+2=5/唯一`INFER-TENSORRT-LLM` Ch49。仅CPU向优化source先简化再GPU移植的条件分支，不替代CuIR保GPU expert结构；保Direct-3非feasibility等预算、successful-trial median不等失败全费收益、model×kernel反退与GH200/event计时不含传输/校验、未见shape/layout/边界和全部模型/搜索/compile/repair费用。不授更少LOC即正确或任意硬件净加速，未核代码/图像素/实机或复现。root R35必要/actual owner及原单段通过并仅授CuIR完整end后/MoE H3前窄位，作者`supp_jun06_close`按原稿真实保存并完整自读新增/直接完整两侧/本人注，待唯一非writer实际POST，未预I或DAY。

- `SF-2026-ARXIV-2606-05495` — Daily2026-06-06补Jun05；[SET exact-v1](https://arxiv.org/html/2606.05495v1)§3–5/Alg1–3/T1–2必要，正式2+1+2=5/唯一`INFER-TENSORRT-LLM` Ch49。仅prepared graph跨worker的input/buffer/output重绑定与stream末callback归还；保queued exec/in-flight参数隔离未闭、peer遍历非全调度O(1)、两host线程/驻留/retarget/传输全费及六局部workload非LLM尾SLO，不授无race或普遍净加速。未核代码/图像素/设备或复现。root R33必要/actual owner与原单段通过，并仅授权完整rolling费用段后/Moira前窄位；作者`supp_jun06_close`按稿实际保存并完整自读新增/直接两完整侧/本人注，待唯一非writer实际POST，未预I或DAY。

- `SF-2025-ARXIV-2509-21081` — Socrates，Daily2025-09-27补Sep26；[TyphoonMLA exact-v1](https://arxiv.org/html/2509.21081v1) S2–4/6/A1–2与直接表/caption有限必要，2+2+2=6。root首备→作者37唯一另一角色actual采用通过；只shared展开/private latent与兼容LSE汇合的执行consumer，保投影结合非交换、fallback阈值/identity与制备驻留全费、kernel吞吐非Serving、384NPU FP8 3%估算非单卡实测及数值质量/SLO未披，不授无损全runtime或净加速。未核代码/像素/设备复现。作者43原三项经Helmholtz R38整体纯PRE，root本轮fresh独立窄授；原稿真实保存并完整自读新增/直接两侧binding及本人注，Helmholtz R44本项唯一actualPOST通过，I8生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-20020` — Aristotle，Daily2025-09-26补Sep25；30日门实际采用/31→Einstein26原2+1+3=6，root第二批必要→作者38逐原域actual采用→Einstein32角色复用。[einsum exact-v1](https://arxiv.org/html/2509.20020v1)§2–8定义/定理/证明/实例与F1caption必要。仅显式索引/semiring域、跨界label/作用域与重复输出合法重写，再分成本选择；保Theorem5.3在§5.2打印条件0≠1反例、6.1受限规则、6.2分量不得任意合并、identity/ones轴条件和浮点反例及全部解析/验证/搜索/materialization/layout/通信/AD/数值回归费。不授全打印定理、现行库支持、bitwise/最优path/净加速，未核像素/框架实现或复现。Einstein35当前owner/完整原三项purePRE通过，root本轮actualfresh独立新窄授；作者45已按原稿真实SAVE/完整新增、两侧/binding及本注自读，Einstein38本项唯一actualPOST已通过，指定正文/本人注窄位即时生效释放。本注仅同步已成事实，不改技术/他态，不授DAY。

- `SF-2025-ARXIV-2509-20214` — Aristotle，Daily2025-09-26补Sep25；78 root日门原域实际采用/79→Einstein71首次2+2+2=6。[Q-Palette exact-v1](https://arxiv.org/html/2509.20214v1)S2–5/A/B/D/E/G1/G2.2–4/T8–10/H有限必要，root第四批首备→作者89唯一另一角色回原域actual采用，reader仅角色复用。只(group,quantizer) exact-cover与surrogate/profile预算的执行consumer；保Gaussian/非负敏感度/eta、a=0与逐层gap反例、n_li单位/印式歧义、QTIP重复singlebatch/引用HIGGS、PPL/accuracy反退和全部128K/16L前向/量化/profile/搜索/执行费。不授任意权重/实际globaloptimum、QAT/INT8-only已实现或服务SLO；未核C全Viterbi/图像素/代码/GPU复现。作者91 currentowner/本完整原三项经Einstein82整体纯PRE通过，root本轮actualfresh独立新窄授；已按原稿真实SAVE并完整自读新增、完整直接两侧/binding与本人注及全部首保护组；限定检查通过，Einstein86本项唯一actualPOST已通过，指定正文/本人注窄位即时生效释放；本尾仅同步已成事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16518` — Socrates，Daily2025-09-24补Sep23；exact-v1 S3/4/5/7/8有限必要R113首备→作者103唯一actual采用→R118角色闭合，原2+2+2=6。只M×1组选择与索引gather→连续片上tile的数据流/异步隐藏条件；保原选择式exp/D与softmax/阈值方向未闭不补recipe、平均query抵消与15步复用风险、索引O(BHN²/M)容量/实际dtype未披露、单querydecode边界、VBench反退和完整制备/运行费。不采v2 M×N/FA3、质量无损/全部稀疏负载普效；未核图像素/源码或复现。作者125原三项/Helmholtz R143整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R183唯一actualPOST已实际通过，I22生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16407` — Socrates，Daily2025-09-24补Sep23；exact-v1 S1/4.1/6.6–6.8/7最小N作者87→Helmholtz102、N外S3/4.2–4.3/5/6直接protocol/对照/全费作者107→Helmholtz125一次采用，原2+1+2=5。只稀疏算子共享upsert累加的逐槽原子/整操作唯一及stable-key/delete/发布分责；保两槽删除反例非所有结构必须锁、论文ISA解释非官方跨架构证明、tag全key复验、低load/aging与metadata/lock费、不同赢家及非LLM端到端。未核PTX规范/源码/图像素或复现，不授任意callback线性化、无ABA/等待上界或浮点确定性。作者120原三项/Helmholtz R137整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R180唯一actualPOST已实际通过，I19生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-02430` — Daily2026-06-03补Jun02，exact-v1 §3/4.1–2/T1–3/5.1–2/5.4/6必要，2+2+2=6。仅自回归stage/operator/dtype的保护预算与无fault质量/共享KV检测分责；保单bit与wrapper阶段模型、扩维非自纠定理、INT8无fault反退、coverage分母不同/FLOPs非真实延迟、共享坏KV一致盲区及全费。未核图像素/代码或复现，不补cache recipe/通用dtype排序或全服务无错。R172必要/actual gap与原单PRE通过，root已实际窄保存；R174唯一nonwriter actualPOST通过，指定位I生效。

- `SF-2025-ARXIV-2509-16989` — Socrates，Daily2025-09-24补Sep23；[PTQTP exact-v1](https://arxiv.org/html/2509.16989v1) §3–4/Alg1、A1.1–4/式7–13/T4–6、B/Alg2、C/T7及G有限必要，2+2+2=6/双平面容量与实际consumer差额深入；作者60→Helmholtz R70一次必要采用，原R64日期/准入复用。只采两ternary加法表示/组scale与物理存储/执行分账；原E单调精确反例、7.96倍/8trit-byte错误不正面采，保实际4.25bit、质量反退/不等容量、长seq反慢及全费。不借v3新增4.63倍E2E，未核全附件像素、代码或复现。作者72原三项/Helmholtz R84整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R174唯一actualPOST已实际通过，I13生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-17914` — Socrates，Daily2025-09-24补Sep23；[XaaS exact-v1](https://arxiv.org/html/2509.17914v1) §3–4.3.1最小N reader46→作者41实际采用、R50日门/原2+2+2=6通过；N外§5/6/8作者51→R62必要一次采用，未第三。仅分发/目标特化双身份与晚绑定接口差额深入；保per-architecture IR/ABI/用户target、人修/单node权限、TU7052→2694实减61.798%非76%、网络反退/未测distributed、未来依赖组合与全费，不授普遍正确/near-native或SLO。未核全prompt/像素、实现或复现。作者69原三项/Helmholtz R80整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R173唯一actualPOST已实际通过，I12生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-17072` — Socrates，Daily2025-09-24补Sep23；[SnipSnap exact-v1](https://arxiv.org/html/2509.17072v1)必要II/III–V/TI–II与直接caption，2+2+2=6，作者17首备→Helmholtz R19一次actual必要采用，R12日门/原分复用。只采格式primitive/维度与loop/memory联合搜索的consumer差额；保启发剪枝/统计cost非全局最优、scaled架构/质量借用、fixed2248x/search231x与CNN21x非LLM运行、codec实物/面积未证及全部费用，不授完整实现、芯片硅测或SLO。未核图像素、代码或复现；作者20原三项/Helmholtz R24整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整新增/两侧/本人注已自读，Helmholtz R161唯一actualPOST已实际通过，I2生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15206` — Aristotle，Daily2025-09-20补Sep19；[Fair-GPTQ exact-v1](https://arxiv.org/html/2509.15206v1)旧S3.1/4/5/AppF必要沿SUP_NECESSARY_CORE/Cicero有效复用，作者315仅新增S3.2/Algorithm1。2+2+2=6，成对偏差代理改变离线权重目标的具体gap深入；只采用paired activation罚项→离线修正→量化consumer，不采真实社会公平、全指标改善或完整无偏/最优recipe。保组合H与Alg1 Hacc补偿口径、码/反量化坐标、ALLCooc反退与完整校准/选参/量化/回归费用；未核实现/图像素或复现。作者315新增必要差额经Einstein312一次实际采用，原316三项经313整体纯PRE/root本轮actualfresh独立新窄授后逐字真实保存于15828完整inline后/26378前；本人原注置真正H2内新17072完整注之后/05688之前，全部他注原态保护。Einstein361本项唯一actualPOST已实际通过，I41生效且指定窄位释放；本尾仅行政同步既成，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-05688` — jun06_continue，Daily2026-06-06补Jun05；R19AB/date/准入复用，2+1+2=5/唯一INFER-TENSORRT-LLM Ch49。exact-v1 §3–6/式1–18/表1–5及F1caption必要，只校准value/原选排序/有限boundary分责；保softplus非仅flip处罚、组件反退、Jaccard非quality/安全、2/3bit future与全费。未核图像素/代码/复现，hardware/全校准时长/seedCI未披露不补，未授无损或服务SLO；R23首次必要/5/actualgap/原两段PRE通过，root本轮fresh新窄授后已真实SAVE，唯一非writer actualPOST待核，不预I9/DAY。

- `SF-2026-ARXIV-2606-02963` — Daily2026-06-04补Jun03；[KForge exact-v1](https://arxiv.org/html/2606.02963v1) III–V/T1–3必要，2+1+2=5，具体profile建议接口/参考可用性缺口深入。仅功能状态与原生profile→建议→候选分流；保numerical tolerance非证明、source seed依赖/closedbinary仍未来、B200锁钟关autotuner/7测量与B58037题5轮best不同人口、fusion/mixedprecision混杂/小batch反退及全费，不授双agent必要/四厂完整验证/生产净收益。未核图像像素/代码或复现；R55准入/Jun03日证有效，R60首次必要Source/正式5分/actualowner/原两段PRE已通过，root本轮精确新授后原稿真实SAVE，完整新增/直接两侧/本人注已自读，R61唯一actualPOST通过生效/窄位释放，本尾仅行政同步，不第三审或授DAY。

- `SF-2026-ARXIV-2606-04980` — supp_20260605_author，Daily2026-06-05补Jun04；[AlphaQ exact-v1](https://arxiv.org/html/2606.04980v1) §3–4/T1–6/A.5–7/A.10–12必要域，2+2+2=6，weight谱尾importance×bit噪声的替代分配接口具体gap深入。只采矩阵位宽proposal与allocation/GPTQ/runtime分责；保高分辨率假设、映射敏感/noise-only与任务反退、layer平均/physical预算及metadata全费，不授任务全局最优/全链免校准/服务加速。median-vs-mean精确配方差异与容量/运行协议缺口保本日Source，不补实现；未核代码/复现。reader R61必要Source/actualowner/原两段PRE通过，root本轮精确新窄授后已真实保存并完整自读；reader R63唯一非writer actualPOST通过，整合生效且窄位释放；本次仅行政同步既成，不第三技术或授DAY。

- `SF-2026-ARXIV-2606-02823`：Daily2026-06-04补Jun03；exact-v1 §3–4.2/4.3T5、4.4必要比较、4.5.1–4/T13–15与§4.6/5，2+1+2=5因固定W2重构水平与ratio具体差额深入。只采同pipeline的levelgeometry/自由scale分责；保FarMNZ反退、nearzero局部反侧、残差非task排序、pooledratio非production最优与完整费；不授Gaussian严格模型、pureW2近无损或shift硬件加速，未核全taskcell/图像、代码/量化产物或复现。R41必要Source/actualowner/原两段PRE通过，经root本轮精确新窄授已真实保存，R42唯一实际POST通过生效，窄位释放；仅行政同步既成，不第三审/授DAY。

- `SF-2026-ARXIV-2606-04945` — Daily2026-06-05补Jun04，[STaR-Quant exact-v1](https://arxiv.org/html/2606.04945v1) §3–4/Limitations/A–D必要域，2+2+2=6，state-gate条件等价知识缺口深入。只采用共享weight/state activation gate与Wo前固定统计补偿接口；Eq25为浮点linear一致的充分条件，非必要条件或量化无误差，保allocation/reference仍带变换/校准人口与damping-SV-shrink、FP和块大小反侧、未披露完整运行协议与全费用。reader R29必要Source/actualowner/唯一修句后PRE通过，root本轮新窄授，作者已实际保存并完整自读；reader R31唯一非writer actualPOST通过，整合生效且窄位释放，本次仅行政同步既成事实，不第三Source/正文/POST、不授DAY。未核全实现或复现。

- `SF-2026-ARXIV-2606-01556` — root，Daily2026-06-03补Jun02；[exact-v1](https://arxiv.org/html/2606.01556v1) §4–6必要，2+2+2=6，作者准备→root回原域一次独立采用，不第三Source。仅joint postquant目标与INT32中间onchip scale/requant/pack consumer；保noise假设、rank32质量/rank128速度不能混、任务反退与全部费，不授完整理论或通用无损/提速。未核实现/复现；reader R40 actual-owner/原单段PRE通过后现真实保存，独立reader R42唯一实际完整新增/直接完整两侧/本人注POST通过生效释放；仅行政同步既成，不第三研究或预DAY。

- `SF-2026-ARXIV-2606-02288`：2+1+2=5；exact-v1 §3–5/T1–2必要；clamp/templates/末端residual的功能保持资格，保FP16/低bit反退与近似位置/完整kernel费，不采全部sink无语义。 未核代码或复现。独立必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-00601`：2+1+2=5；exact-v1 §3–6/§9必要，affine compiler IR与matched-forward/完整fused区别；保float重排、稳态排编译加载/无完整reset及分布式，不采普遍快于生产kernel。 未核代码或复现。非writer必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2610-31198`（Experimental）：[精确v1](https://arxiv.org/html/2610.31198v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/ARXIV.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2025-ARXIV-2509-15036` — Aristotle，Daily2025-09-20补Sep19；[exact-v1](https://arxiv.org/html/2509.15036v1)III–VI/Alg1/TI–III必要由root唯一首备、作者112唯一非准备者回原件实际采用、Einstein117按明确角色链复用，原2+2+2=6，两级事件资格具体gap局部深入。只索引/供给/FIFO/PE-LIF与时间编码分责；保QK OR-mask非softmax、W2TTFS h*w/计数/loop印式不闭、单modelstep非cycle、TII少spike反更费、TIII跨模型倍率/原GSOPS-W与kLUT归一/功耗口径和全部费用。不授精确RTL/整板优势、spikingLLM部署或SLO，未核全曲线像素/Verilog/FPGA运行或复现；原三项经Einstein124纯PRE/root本轮actualfresh独立新窄授，作者123已按原技术稿实际保存并完整自读，Einstein127唯一actualPOST通过，本指定窄位已生效释放为I21；仅行政同步，不第三POST，不授DAY。

- `SF-2025-ARXIV-2509-12464` — Socrates，Daily2025-09-18补Sep17；[exact-v1](https://arxiv.org/html/2509.12464v1)§2–6/式1–4/Alg1/T1–5/Fig2正文图注及8.1必要，3+2+2=7，reader52必要Source通过。仅dense自产CoT的离线校准人口与压缩后自由rollout分责；保1M预算、prompt/offpolicy反例、长生成质量/长度及全制备/执行费，T4 RAC+FP8真实.920不照录正文.940，未披露实际GPU/dtype/batch/SLO不补。不授普遍量化失败、无损/加速、代码或复现；纯PRE/root窄位/实际POST另待。

- `SF-2026-ARXIV-2610-29489` — Daily2026-10-23，Oct22公开；SOURCE_SYSTEM2.md V4必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29302` — Daily2026-10-23，Oct22公开；SOURCE_SYSTEM2.md V1必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28958` — Daily2026-10-23，Oct22公开；SOURCE_MODEL3 T5必要exact-v1机制、评价与关键反证及actual owner/逐字PRE经独立reader通过，沿原6分。root仅按准许窄位保存；条件、全部费用和原有效正文保留，未核全部artifact或复现；独立reader已完整核新增、直接两侧与本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29545` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S3必要精确v1原域/反侧及actual owner和原单段PRE由独立reader具名通过，2+1+2=5。root只按此位实际保存，保原论点、全部费用与适用边界；未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29445` — Daily2026-10-23；[exact-v1](https://arxiv.org/html/2610.29445v1) §2–4/faithfulnessproof、6/8必要，3+2+3=8。MXFP4有限数值模型与tree依赖guard，非任意bitwise/FTZ/FMA或最终机器码忠实；未核实现、运行证明或复现。独立reader Source/actualowner/精确PRE通过；root已保存单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-28947` — Daily2026-10-23；exact-v1 §3/4/5/6及T2/4/5必要，3+2+2=7。采equal-bits含index、quant-floor先后与PPL/reasoning恢复分离；保sparse调优不对称、dynamic preprocessing与paired4:8边界，不授单GEMM普遍服务加速。独立reader必要Source/actualowner/精确PRE通过；root实存本单段，独立reader实际POST已通过，未核实现/复现。

- `SF-2026-ARXIV-2610-24349` — Daily2026-10-21/Oct20；A49必要exact-v1 Source/actual owner/完整PRE由agent AG-Review-31具名通过，按root既授精确窄位保存核准单段/唯一marker，保受限理论/直接反侧和全部费用；未核实现/复现。作者完整新增/直接完整两侧/本人注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer AG-Review-34 actualPOST已实际通过并生效；上述待POST仅历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24548` — Daily2026-10-21、Oct20窗；[exact-v1](https://arxiv.org/html/2610.24548v1) §3–6必要安全/数值域，2+2+2=6。Float32/opaque共同解释、trusted translator/SMT与独立并发注解分责；不授完整CUDA、原GPU二进制或性能保证。root R-A15/非writer R111必要Source/actualowner/完整PRE通过，已原样真实保存并自读完整直接两侧/本人注，非writer实际写后复核R116已通过并生效释放，仅行政同步；未核artifact/代码/复现，不预日级。

- `SF-2026-VEOMNI-1328-C84` — Daily2026-10-22，[精确c84修订](https://github.com/ByteDance-Seed/VeOmni/commit/c84d10db668169f076c71b922b007b47e1a2f91c)，3+1+2=6，具体正确性反例深入受影响域。只采用mask构建闭包的调用隔离；保pinned padding/offset、stub交错测试非真实并发compiler、CPU限制与全部费用，不重计旧动态优化或授实测性能。root S11/reader R152必要Source/唯一owner/PRE通过；真实写后核验见当日REVIEW，未我方运行实现或复现。

- `SF-2026-ARXIV-2610-28537` — Daily2026-10-22，[Beyond4bits exact-v1](https://arxiv.org/html/2610.28537v1)§3–4/6/A必要域，3+1+2=6。仅短预算calibration×recovery交互/不恢复参照改变配方排序，保单cell/heldout不全显著、无长预算完整2×2与量化器外推限制，dequantized质量/packed估算非执行实测；不授通用2bit能力保持或速度。作者H4/reader R78必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-27699` — Daily2026-10-22，[E8-QAT exact-v1](https://arxiv.org/html/2610.27699v1)§3–5与导出/对照必要域，2+1+2=5。只无限projector/有限partial-core/精确escape身份，保absolute override与root residual不同、payload非全模型bit、750step质量与375step计时不同、各自最大batch非same-batch加速；不授原模型/浮点无损或kernel已核。作者H3/reader R76必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-27588` — Daily2026-10-22，[ASCENDEVOLVE exact-v1](https://arxiv.org/html/2610.27588v1)§2–4/6/A–B必要域，2+2+2=6。仅semantic/platform双authority与task-local反证，不授描述检查为形式保证；保mixed score非speed、correct case略低及平台SKU/版本/预算缺口，全部KB/试验费用近文。R10仅准入，作者G2/reader R65才必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-26083` — Daily2026-10-21；exact-v1 §2–4/Eq1–2/T2/Fig4–6/Conclusion，2+1+2=5，Source B9。仅采用operand SoP宽度与fractional-scale硅成本耦合、precision regime边界；保固定MAC吞吐/专用RTL点、1–3B PPL、无完整NVFP4 PTS基线与无全服务证据。未核实现/复现或采用倍率；唯一reader必要Source/当前owner/完整稿PRE通过，reader R40实际新增、完整两侧及本人注写后通过，不授日级。

- `SF-2026-ARXIV-2605-31464` — Daily2026-06-02补Jun01；exact-v1§2–3.6/F必要协议，原6分、具体gap深入。仅采ordinal概率排名/校准/点误差分责与有限GPU测量预算，保correctness-only失准、成功人口、两任务反退及扩大候选不等总费；不授高置信合法性或最快认证。root R14日证准入、R40必要Source/当前完整owner/原PRE与35587绑定后窄位通过；原一段及本人注真实保存后root R41实际完整新增/直接完整两侧/本人注与限定两层检查POST通过，窄位释放；本次仅行政同步，未核代码/复现。

- `SF-2025-ARXIV-2509-06297` — Darwin继任Godel，Daily2025-09-10补Sep9；作者165首必要稿/Bacon215一次必要采用，正式2+1+2=5，唯一Ch49小gap。实际exact-v1 §2–5/T1–6、A线性目标等价证明/B/C pipeline与选参；仅采output projection residual差额及下一RMSNorm目标→冻结scaling surrogate。保C13/式12的h/hat-h、Cholesky/正则与离散求解未核口径、PPL/Acc反退和双路统计/求解/全搜索/回归费用；不授原非线性精确闭式、全网最优/Serving提速。未核D全表/全像素、实现或复现；Bacon217原三项/完整邻接PRE通过，root本次fresh精确授后已真实保存；仅待Bacon一次实际完整nonwriter POST，不预整合或DAY。

- `SF-2026-ARXIV-2605-29756` — Daily2026-05-30补May29；[exact-v1](https://arxiv.org/html/2605.29756v1)§2–4/Eq3–6/T1–5/AppE/F必要域，2+1+3=6，最后block校准目标具体差额深入。保Qwen14B W3反退、多block非单调、RILQ反侧与全准备费，不授head更新、轨迹等价或后端加速；未核代码/复现。reader R12日期、R13必要Source/owner/逐字PRE通过，root授本单段及本人注；作者保存后唯一非writer reader R14实际完整新增/直接两侧/本人注POST通过，窄位释放；仅行政同步，不预DAY。

- `SF-2026-HUNYUAN-HYMT2`：Daily2026-05-22补查，官方中文id100041当前Quantization/Experiment必要正文，2+1+2=5因结构支持/packing具体gap深入。三原发布字段均BJTMay21、Jun15 updated不当May21逐字史；4×8=32码态固定5bits/4受约束weights，非任意3^4=81态无损或完整resident1.25bits。保QAT/蒸馏、scale/解码/布局/未量化算子费与质量反退，不授跨模型1.5x因果或SIMD已核。实际列表script核zh路由；root R17/R19必要Source/date/owner/逐字PRE通过，本单段+注保存待一次真实非writer POST，未核kernel/全部图中数值或复现。 root R21已实际完整新增/完整直接两侧/本人注非writer POST通过，窄位生效释放；前述待POST为历史过程，此处仅同步既成事实，不重复Source/POST，不授DAY。

- `SF-2026-ARXIV-2610-23047` — Daily2026-10-20窗Oct19；exact-v1 §3–6/§7.1/7.3–7.5关键控制/反侧实际独核，2+2+2=6，systems作者必要Source由oct20_author_resume非作者通过。当前static-shape/adapter/KV与相邻优化实际比较，仅增加device scalar probe–host controller及编译/共存容量/归一化边界；保R²低/未实现Ring padding、host编译OOM与resident VAE反侧、有限质量和全费，不授生产SLO/全附件/实现复现。root授Ch49新内容窄写，oct20_author_resume保存两段及自身注，已实际完整顺读新增/直接两侧/本人注，root真实非writer POST通过，指定新增位释放；未授DAY。

- `SF-2026-ARXIV-2610-23767` — Daily2026-10-20窗Oct19；exact-v1 §3/4.3/5.2–5.3/6/8/A8必要域实际独核，2+2+2=6，systems作者必要Source由oct20_author_resume非作者通过。当前跨算子layout/buffer与后续硬件placement两侧实际比较，仅加有序signature→合法tile-to-DRAM布局→绑定/普通地址lowering；保source-order≠controller-order、有限catalog/greedy、单CU模拟与3090地址成本分层、离线摊销及全费，不授实3D/整模型速度或实现复现。root授Ch49新内容窄写，oct20_author_resume保存两段及自身注，已实际完整顺读新增/直接两侧/本人注，root真实非writer POST通过，指定新增位释放；未授DAY。

- `SF-2026-ARXIV-2605-15626`：[exact-v1](https://arxiv.org/html/2605.15626v1)，Daily2026-05-19补May18；§3–5/T1–6/4.2.1/A/B/C/D/E必要层，Source/date独核通过，2+2+2=6。保damped/moment-decoupled/topK、fixed cotangent、谱尾/minrank/存储与局部贪心、T4/T6反退，1.03×与另加V/KVcache区分，不授全network最优、同全模型budget或通用SLO；未核实现/复现。

- `SF-2026-ARXIV-2605-15828`：[exact-v1](https://arxiv.org/html/2605.15828v1)，Daily2026-05-19补May18；§3–4/T1–6/B/C/E必要层与独立Source/date通过，2+1+2=5，校准差额深入。sum-output Jacobian非NLL Fisher，保task归一、frozen/未量化组件、T1与T5/6配置绝对值不拼、fakequant基准、RTN更快及全费；未核实现/复现。

- `SF-2026-ARXIV-2605-11222` — Daily05-14补May13；exactv1 §3–5/Alg1/T1–4、B/D必要域，2+1+2=5，joint solver/有限grid-refresh具体gap深入。保at-most-one acceptance/dual consistency、局部feasibility非globalopt、W4质量反退、离线时间/峰memory与W8A8 serving口径分责，不授低bit现成kernel或线上增速，未核实现/复现、未核完整C证明。root实际必要Source/owner/A9逐字PRE已通过并授本单段/独立marker/本人注窄位；作者实际保存；root R5实际非writer新段/完整直接两侧/本人注POST通过，窄位释放；本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-07985` — Daily2026-05-12补May11；[exact-v1](https://arxiv.org/html/2605.07985v1)必要Source精确域与反侧沿本日reader实际结果复用，采用范围/评分见[本日唯一SUP A4.40](../../papers/2026/05/_sources/daily-20260512/SUP_SOURCES_20261018.md)。reader实际Source/具体owner/逐字PRE已通过，root授本指定一段/本人注，已按稿保存待非writer actual POST；不授DAY。未核实现/复现，不以原件可读冒全附件审阅。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2605-10905` — Daily2026-05-13补May12；exact-v1 §§3/4.1/4.3/5/6及必要cluster-summary/AppendixA，2+2+2=6。只math/显式role-buffer-layout编排接口，不采自动portable/受控生产力/生产通用加速；保小causal反退、同步alias与配置未披露/维护成本。未核完整repo/附录全部实现/复现；root必要Source/逐字PRE已通过，正文/marker/本人注按窄许可真实保存并作者顺读；root R13非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-03566` — Daily2026-05-07补May06；[exact-v1](https://arxiv.org/html/2605.03566v1)§II–V/Listing3–5/TablesI–III，2+2+2=6。仅OpenMP loop→tensor value semantics→AIE执行分阶段；保atomic CPUfallback、tile ports、gemm手写与CPU反侧、精度/基线及全费用，不授通用编译/LLM速度保证。未核编译器产物或复现。

- `SF-2026-ARXIV-2610-20981` — Daily2026-10-17窗10-16；[Cyclotron v1](https://arxiv.org/html/2610.20981v1) §3.1/4–6.3必要，2+2+2=6。ORG_B S40 Source/PRE经root独核；仅采通信递推与space/time lowering、stale/live/配对分责，保有限grammar、模拟非correctness、transport混杂和费用；实际非作者写后复核通过（ORG_B S47），未核代码/复现。

- `SF-2026-ARXIV-2610-22065` — Daily2026-10-17窗10-16；[exact-v1](https://arxiv.org/html/2610.22065v1) §2–4/式1–11与反侧，2+2+2=6。仅采用同checkpoint clean/noisy的head汇总attention训练监督；保NeuroSim非实芯片、30 inference-noise seeds非训练重复、组件协同、选择版质量与额外训练全费，不授语义因果/生产SLO。root已核必要Source/PRE并授此单段与本人注窄写；作者已保存并自读，root实际正文/完整直接两侧/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-27115` — Daily2026-05-02补May1；[exact-v1](https://arxiv.org/html/2604.27115v1)§3–5/硬件A，2+1+2=5，selectivity/utility与答对/EOS具体差额深入。保single HumanEval/two random seeds、cap、nominal/actual ratio和恢复费用；不授10%知识定位或15–20%普适阈值，未核artifact/复现。root C3非writer必要Source/owner/PRE通过授本段/注窄lease，作者已保存并顺读，非writer实际POST C4通过，root接纳并释放本窄lease；作者仅行政同步既成状态并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-27808` — Daily2026-05-02补May01；exact-v1 §2.3/3/4，2+1+2=5，具体PIM执行可行差额深入。仅FP16子集、outer-product/lane ownership和memory-resident tile；不把proposal当ratified全ISA、host/FPGA emulation当集成RISC-V或单pseudo-channel当LLM净加速，布局变换与pointer责任分开。reader必要Source R5、actual owner/逐字PRE R8通过，root授指定两段及本人注窄lease；作者已保存并顺读完整邻接，非writer reader actual POST R10通过，root接纳并释放该窄lease；仅行政同步本注，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2604-26889` — Daily2026-05-01补Apr30自然日；[exact-v1](https://arxiv.org/html/2604.26889v1)必要§4/5/6.1–6.3。2+1+2=5，doorbell→USERD最新GP_PUT→GPFIFO/PB提交观测具体差额深入；root权限/modified kernel、扰动、log/perf分离与整栈混杂、raw DMA非端到端近正文。root独立必要Source、actual owner完整邻接和逐字PRE通过并授本段/本人注窄lease；作者已写并实际读回，root非writer已实际独读正文、完整上下邻接与本人注，POST通过，窄lease释放。未运行自定义driver、artifact或复现，不授DAY。

- `SF-2026-ARXIV-2604-26587` — Daily2026-05-01补Apr30自然日；[Sparse-on-Dense exact-v1](https://arxiv.org/html/2604.26587v1)必要§III/IV-A–D/V。2+1+2=5，稀疏SRAM存储/PE前解压/dense计算的面积换取差额深入；28nm估计非实芯/TensorRT、density与ESE反侧/BERT质量损失/全费近正文。root独立必要Source、actual owner完整邻接和逐字PRE通过并授本段/本人注窄lease；作者已写并实际读回，root非writer已实际独读正文、完整上下邻接与本人注，POST通过，窄lease释放。未核artifact或复现，不授DAY。

- `SF-2026-ARXIV-2604-22242` — Daily2026-04-28补Apr27；2+1+2=5，v1§3～5/50trials，C++typeAST→编译期skeleton宏source融合与driverinitialcompile分账；FP32/RTX4090暖态有限表达式，不采原容量384GB矛盾或完整模型/首次请求/跨vendor保证。reader必要Source/补后date/实际owner与逐字PRE通过，root授指定单段+本人注窄lease；作者已写并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST通过，root接纳并释放窄lease；作者仅行政同步本注并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-22293` — Daily2026-04-28补Apr27；2+1+2=5，v1§III～VI，1logicalinput规则训练/WRAPinput/SAToutput离线枚举具体差额深入，保hybrid/表存储/完整费用与模型大小不齐；HEP仅workload，单run/Vivado2025.1 OOCpostroute不授上板/LLM或通用SLO。reader必要Source/date/实际owner与逐字PRE通过，root授指定单段+本人注窄lease；作者已写并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST通过，root接纳并释放窄lease；作者仅行政同步本注并实际读回。未核实现/复现，不授DAY。

- SF-2026-ARXIV-2604-19503 — Daily2026-04-23补Apr22；[ReaLB exact-v1](https://arxiv.org/html/2604.19503v1) §4–6/Tables1–2，2+2+2=6，为rank精度替代迁移的执行时间分支深入。保混合text同受W4A4、metadata/转换/buffer费用、小batch同步关闭、质量反退与5090计算/H20通信混合profile；不授无损/零调度费用或单一集群服务SLO，不混current-v3。root必要Source、自然日资格及逐字PRE通过，按指定窄lease写入；root实际正文/完整邻接/本人注非作者POST已通过，指定窄lease已释放；作者仅行政同步并读回，未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-04701` — Daily2026-04-08补Apr07；[MUXQ exact-v1](https://arxiv.org/html/2604.04701v1) §3.2–3.3/4/T1–2，2+1+2=5，integer body＋aux重组差额深入。Exp工作不同、fakequant非packedINT/NPU kernel、FP16旁路质量反侧与拆分/校准/backend全费保留。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。
- `SF-2026-ARXIV-2604-04523` — Daily2026-04-08补Apr07；[LoCaLUT exact-v1](https://arxiv.org/html/2604.04523v1) III-A/IV–VI/VII-B，2+1+2=5，operation-packed LUT容量/索引/host转换/分层reuse差额深入。Host排序activation/permutation、PIM reordering配对责任明确；UPMEM受限合同、input load/index/buffer成本、适配baseline与算术回退保留。supp_apr08_reader必要Source/日门与真实正文、完整局部POST通过；本注待其实际读回，未核实现/复现。

- `SF-2026-ARXIV-2604-04493` — Daily2026-04-08补Apr07自然日；[exact-v1](https://arxiv.org/html/2604.04493v1) II-A/B/Alg+III-A–D/T1–3，2+1+2=5，posttraining sparse residual与显式sign×rank1magnitude差额深化。Hadamard非rank1/两GEMM，sign口径缺口、sparseindex与实际resident/kernel未测、dense质量更好和全校准/执行费近文；保常规低位/原矩阵。supp_apr08_reader实际Source/date/owner/完整局部与逐字PRE通过/root授窄锁，actual新body/完整旧邻接POST通过，本注同步后待非writer实际读回；非DAY、实现或复现。

- `SF-2026-ARXIV-2604-02119` — Daily `2026-04-04`补Apr3自然日，2+2+2=6；作者/supp_apr04_reader实际v1必要3–4/T5/5/A/B及Ch49重构/Fisher链与48/50交接PRE通过，root两body/本人注窄锁。只original/shift输入输出参照与付费blockjoint refinement、factor输出shape/cache分责；T5 original-input更优、最终配方口径未齐/ratio字节规则反侧近文，不采anchor headline/unique公式/自动rankKVcache或净提速。作者实际写后完整邻接/本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放；未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2610-13041` — [RAMP exact-v1](https://arxiv.org/html/2610.13041v1) §3–4/Theorem3.1–3.2声明、§6.1–6.3/T1–2；Daily2026-10-13，2+1+2=5，recurrent精度次序具体缺口深入。local contraction/uniform误差bound非全模型最优，Huginn/H100、固定endpoints/20随机次序、首次prefill至logits及短输入反慢保留；双权重与完整runtime费用分账。root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核code/复现。

- `SF-2026-ARXIV-2610-13767` — [DualQuant exact-v1](https://arxiv.org/html/2610.13767v1) §4.1–4.3/Eq1–4/Alg1、Theorem1条件、§5.1–5.3/packed T3；Daily2026-10-13，2+1+2=5，weight-derived双尺度具体缺口深入。weight MSE非joint目标、坐标stationary非全局最优、格式projection及fake/native分责，单4090/INT4/G64/prefill82+decode100与activation量化费用保留。root必要Source/PRE通过，root实际非writer局部正文/邻接与本注POST通过；未核artifact/复现。

- `SF-2026-ARXIV-2604-00821` — [v1](https://arxiv.org/html/2604.00821v1) §3～4/Eq3～17/§5/Tables3～6，2+1+2=5，双侧局部loss目标资格深入；C4 128×2048/10%平均diag damping、Llama2/3有限对照；Table5 output-only Avg39.56<input52.69<double54.23，邻文相反描述不采用。一般empirical Fisher≠Hessian，不授global optimum/运行时收益，未核实现或复现。

- `SF-2026-ARXIV-2603-25385` — [GlowQ exact-v1](https://arxiv.org/html/2603.25385v1) §3–4/Eq1–10/T1–5/A1必要搜索集；仅同input误差projection共享、joint-rank容量与activegroup执行取舍。保permoduleBi反例、row-whitening坐标/形状限制、selective质量/计时反側与全部费用；不采独立容量无损、全最优/完整RSVDrecipe或生产SLO，未核代码/全部附录或复现。

- `SF-2026-ARXIV-2610-09877` — Daily `2026-10-09`；[official PDF v1](https://arxiv.org/pdf/2610.09877v1) §3–7/Eq1–17/Alg1/T1–3及B1–4/B7必要范围，2+1+2=5，局部扰动table复用与weight-budget接口具体差额深入。local FP近似非完整传播、score dispersion非selected-confidence、greedy非joint最优、clean低budget退步/指定mask与selection非E2E、metadata/backend及完整费用退路近文；diffusion历史pairing限制保本日原证。root非作者实际必要Source/Ch49具体owner/逐字PRE通过并授单段及本人注窄锁；作者写入后实际邻接已顺读，root非writer实际1328–1353完整邻接/新1341及本人2328注回对原证/PRE，actualPOST通过，窄锁释放；不授DAY、实现核验或复现。

- `SF-2026-ARXIV-2610-09424` — Daily `2026-10-09`；[CoMoE exact-v1](https://arxiv.org/html/2610.09424v1) §2/Table1、完整§3.1–3.3/§4.1–4.3 Tables2–3及必要§5.2/Conclusion。2+2+2=6，host-shared multicast/token-completion具体差额深入；源端写去重与全接收流量分账，人工barrier对照、host/NUMA/SM费用与数值/恢复未证近文。8×RTX5090/BF16/SGLang0.5.9/四模型ShareGPT有限结果，跨A800平台与CapEx不授硬件单因果、TCO、质量或生产SLO。review_mar11_continue为本项证据/正文作者，root实际必要Source与Ch49局部PRE通过后授单段+自身注窄锁；作者已写并顺读完整局部，root非writer实际新增正文、完整局部邻接与自身末注POST通过，Ch49窄锁释放。未读代码/复现，非日级验收。

2026-03-12增量：2603.09229 exact-v1 §3–6/Eq1–3/Alg1–3。仅采用完整centroid扫描的片上argmin与assignment-sort/inverse-index/segment-merge分支；不采剪算术、无atomic、跨CTA仅一次读、bitwise相同或LLM端到端普胜。排序、workspace/gather、跨块归约、数值/空簇、H2D/compile与完整聚类质量分账。root必要原证及具体owner；supplement_20260312非作者必要Source/date/逐字PRE通过，root两段已写，非writer实际顺读新正文、完整局部邻接及自身末注并回对原证，POST通过。未读性能图像精数、代码或复现。<!-- source-family:SF-2026-ARXIV-2603-09229 -->

- `SF-2026-ARXIV-2603-07770` — Daily `2026-03-11` 补充；[exact-v1](https://arxiv.org/html/2603.07770v1) §2.3–2.6/3.1–3.4/4、Limitations 与 A.2。2+2+2=6，CPU NUMA 的 local pool×TP subgraph×local/global barrier 联合接口缺口深入；只采公开执行路径与局部条件，不采消除所有远端访问/单因素归因/跨 CPU 通用收益。review_20260311 必要 Source 独核通过，root 实际 PRE、必要方法/评价及相邻交接后窄写；非写入者 supplement_20260311 已实际回对必要原证并顺读新正文、完整局部邻接与自身末注，POST 通过。未核 artifact 或复现，不授日级完成。

- Daily `2026-10-08`：`SF-2026-ARXIV-2610-07219`，[Cascadia v1](https://arxiv.org/html/2610.07219v1) §2–7；只采用resident静态图、group切片与A/F缩放边界。11AI-PC/OpenVINO2026.3.1/INT4experts/INT8head，FP16到hostFP32、kernel/phase/TTFT分账；两个spec-on pass与captured residual离线agreement不授live质量或strict消融。artifact未核验。

- `SF-2026-ARXIV-2601-06959` — Daily `2026-01-14` 增量；[HAS-VQ exact-v1](https://arxiv.org/html/2601.06959v1) §2–4。2+1+2=5，具体 masked body 与 Ω residual 扣 centroid 的合成差额深入；SmolLM2/WikiText2 storage/PPL、diagH proxy 与所有 metadata 费用近文，不授部署加速/完整能力无损。peer必要原证/actual owner PRE通过、root授窄锁；作者实际正文与完整邻接顺读，root 非写者 actual POST 已通过（新正文、完整局部邻接与自身末注实际顺读）。未核 artifact/复现，不授整日完成。

- `SF-2026-ARXIV-2602-18116` — Daily `2026-02-24`；[exact-v1](https://arxiv.org/html/2602.18116v1) §2.2–2.3/Theorem2.1、§3/Table1、§4及§5。2+1+2=5，clustermean投影/下一层适配具体缺口深入；one-rank slack、parameter-Lipschitz上界非matchedrank质量定律，small60M/130M与学习率反侧、reset/恢复/kernel成本近正文，不授function精确等价或部署加速。root必要源/actualowner PRE通过，作者实际正文/完整邻接及自身末注顺读、limiteddiffcheck通过，root非作者实际POST通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-14432` — Daily `2026-02-18`；[S²D exact-v1](https://arxiv.org/html/2602.14432v1) §4谱式/PCDR、§5必要配置/反侧/5.5成本。2+2+2=6，training conditioning→PTQ/QAT具体差额深入；范数上界非唯一outlier归因，top3/.95/100步缓存与8×A100 18s/6s明确，PTQ4ViT512 W4A4 4.2→3.8反侧保留，不采用隐藏3iter等于零费用。root必要源/actual owner PRE及实际正文/完整邻接与末注非作者POST通过，窄锁释放；未核artifact或复现，非日级。

- `SF-2026-ARXIV-2602-14452` — Daily `2026-02-18`；[WiSparse exact-v1](https://arxiv.org/html/2602.14452v1) Eq4–7、§4及必要 calibration/runtime 段。2+1+2=5，weight/activation 联合 score 与动态 support 的具体差额深入；固定阈值不固定人口，搜索/索引计费及 FLOPs/速度、batch/precision/SLO 边界近正文。root 必要原源/实际 owner PRE通过并授窄锁；实际正文/完整邻接/本末注经root非作者POST通过，锁释放。未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-12962`，Experimental：[exact-v1](https://arxiv.org/html/2602.12962v1) V-A/Eq6–10与VII/TableIV–VI；采用MX共享exponent轴、compile-time整数weight转置及合法scale后移的consumer合同，不采用任意矩阵交换/scale穿softmax或全部2.73×单因果。保留trans.opt局部1.77%、PPL反退、固定模拟/RTL14nm与格式/带宽条件；必要源和actual owner PRE已root实核，一段移至粒度定义之后，实际正文/完整邻接/末注已root非作者最终POST通过，锁释放，不授日级完成。

- `SF-2026-ARXIV-2602-12609`，Experimental：[exact-v1](https://arxiv.org/html/2602.12609v1) §3–4、Table4/6；采用嵌套补偿容量与跨位宽校准输入耦合，不采用逐格式均优、免费动态切换或真实LLM kernel加速。固定rank48/高位反退、feature merge与MAE混杂、adapter与逐格式验收成本保留；作者必要源和owner PRE已root独核，实际一段与完整邻接/末注已root非作者POST通过，锁释放，不授日级完成。

- `SF-2026-ARXIV-2602-10718` — Daily `2026-02-13`；[SnapMLA exact-v1](https://arxiv.org/html/2602.10718v1) §3–4、Table2 与 Appendix C。2+2+2=6，共享 KV scale 在 PV reduction 轴及 online state 差额深入；QK 同域、scaled P/真实分母、输出 rescale 与双 buffer readiness 分责，不授 BF16 RoPE 无损或同 batch/concurrency 的倍率。作者有限 Hopper/DS-v3.1/LongCat 结果，未核代码或复现；root必要源/owner及相邻章节写前通过，root实际正文/前后邻接及末注非作者POST通过，窄锁释放，不授日级Gate。

- `SF-2026-ARXIV-2602-06127` — Daily `2026-02-10`；[MoP exact-v1](https://arxiv.org/html/2602.06127v1) §3.2–3.3、§4.1.1/Figure2、§4.2–4.4。2+1+2=5标准，采用等参数结构粒度与选择器分账及random≈proxy反侧；不授PPL选择优越、三seed稳健保证或跨baseline匹配。LLaMA2-7B、RTX4090、输入12/输出128、batch1，20runs弃10warmup；precision/concurrency/SLO未披露，不采用39%通用收益。未核代码或复现；root必要原源与owner写前通过，实际正文及前后邻接写后非作者复核通过，日级Gate未授。

- `SF-2026-ARXIV-2601-01765` — Daily `2026-01-07`；[RTL优化 exact-v1](https://arxiv.org/html/2601.01765v1) §2.1–2.3/3.3.1–3/4.1。3+1+2=6，后端优化抹掉source改写收益的具体设计反证gap深入；DC/Yosys、clock/library与43/54成功转换人口保留，Formality功能等价与VCS有限时序不作all-hardware proof或实芯PPA。feb01_v3实际必要原源/Ch49 owner非作者写前核通过，root授权窄写；root实际新增段/邻接/末注非作者POST通过，未运行代码或复现。

- `SF-2026-ARXIV-2601-00227`（Experimental）：[FlashInfer-Bench exact-v1](https://arxiv.org/html/2601.00227v1)，§3.3、§4.5。只采用 deterministic/low-precision 与 stochastic sampling 的不同验收对象，以及 isolated/persistent context 的测量边界；有限 TVD 不等 exact 分布证明。2025-10-21 官方 Blog 已有 typed Trace/apply/fallback，本次不重复作为新机制。§4.5 的有限 SGLang/Llama3.1-8B、RMSNorm/h4096、concurrency1/16/64 对照不证明生成解优于 native 或生产 SLO；长度/统计不确定性=`Not Disclosed`。root 必要 source→具体 owner 及实际新增正文/邻接的非作者写后复核通过；未运行 artifact。

- `SF-2026-ARXIV-2603-02883` — [SemanticDialect exact-v1](https://arxiv.org/html/2603.02883v1)，Daily `2026-03-05`；必要 §3.1–3.4、§4.1–4.7/Table4、Appendix D/F。6分，因跨块选择耦合的具体知识缺口深入必要命题；仅采用8-dialect sub-formatbook关联约束，不强制同一dialect。Table4的FVD-FP16是相对FP16特征分布，不是人工真实性；加SeDA后部分CLIP/Flow维度退步，AppF窗口与更新频率非单调。v1硬件/RTL为future，不采用后续v3性能事实；未复现。root已实际对读必要源、新增正文与邻接，非作者 POST 通过。

- Daily 2026-04-30：RaMP [exact-v1 §IV–V](https://arxiv.org/pdf/2604.26039v1) 与 CoQuant [exact-v1 §3.2/§4–5](https://arxiv.org/html/2604.26378v1)，apr29_close 独立窄 source→owner 通过；作者实际写入配置选择/共享高精度子空间，root已实际读取正文及前后衔接，非作者写后通过。不采用并发 SLO 或无专 kernel 的加速结论。

- [SchurReplay v1](https://arxiv.org/html/2609.36654v1) §4.1–4.2.1、§5.1/5.3；Daily 2026-09-30。连续 future-compensation metric 与实际离散候选回放分开；不证明全模型最优或 Serving 提速。
- [ParaAnya v1](https://arxiv.org/html/2609.36522v1) §2–4；Daily 2026-09-30。同 timestep 跨迭代近似缓存；低阈值减少NFE仍可能变慢，多设备对单设备不是同资源收益。未复现实验。

- `SF-2026-ARXIV-2604-23467`：[exact-v1](https://arxiv.org/html/2604.23467v1) §III Algorithm 1、§IV–VI、Tables I–II；04/28 arXiv v1 归窗按官方公告、连续 ID、OAI 与 08:42 Updated 作 08:00～09:00 有据推断，非逐篇秒级时刻。只采用预捕获→miss 时 JIT 执行并异步 capture→事件完成后 rolling-cache replay 的生命周期；动态段保留 JIT，首次 capture、显存、淘汰与 cuBLAS 串行成本不能忽略。Table II 350/500-token 逐 token P99 反于“全部长度最低”的正文叙述；受测单 H100/FP16/LLaMA-2 7B/batch 1/warm-start 不证明并发或整请求 SLO。root 已完成必要 exact-v1、日期、Ch49 写前核及实际正文/相邻交接的非作者写后复核；未复现实验，不替代 04/28 整日 Gate。

- `SF-2026-ARXIV-2604-19884`（Experimental）：[exact-v1](https://arxiv.org/html/2604.19884v1) §3.1–3.4、§4.1–4.3、Appendix A/C–E；04/23 Daily 仍待整日日期/覆盖 Gate。采用同一失败 cohort 上的可读信号与处理路径失效辨别及局部干预—回退机制；`Failure Subset` 预选 FP16 正确/4-bit 错误，Table1 的 0% 是条件分母；修复为约4.1/4.25平均 bit 加放大，不是同存储预算；2-bit 负例限作者四个7–9B模型、GPTQ/AWQ、Pararel及所测干预，不推一般不可逆。apr01 已做 exact-v1→实际 Ch49 的有限非作者采用核，root 已顺读本次正文及量化验收前后交接并作写后核验；未复现实验。

- `SF-2026-ARXIV-2604-20032`（Experimental）：[exact-v1](https://arxiv.org/html/2604.20032v1) §III-B～E、§V、§VI-D、§VIII；04/23 Daily 待整日日期/覆盖 Gate。只采用 PC stall 症状→register/predicate/vendor wait 依赖→可测试 source 假设的诊断链；四阶段剪枝与 blame 是启发式，不是逐链因果证明。21 workload 几何平均含大量 HPC 和专家人工修改；llama.cpp Qwen2.5-1.5B/Q4_K_M 在 MI300A 的 `mul_mat_q` 为 1.12×、GH200 为 1.00×，HipKittens MI300A RMSNorm 为 1.07～1.24×，均非整服务 SLO。apr20_resume 已做必要来源→实际 Ch49 的有限非作者采用核；root 已顺读本次正文及 TaxBreak/WebGPU 前后交接并作写后核验，未复现实验。

- `SF-2026-ARXIV-2604-22032`（Experimental / Specification proposal）：[exact-v1](https://arxiv.org/html/2604.22032v1) §3.1、§3.4、§5.1–5.3、§8.2–8.3 与附录 B；Daily `2026-04-27`。采用 per-kernel scope/pre/post/tolerance/reference/measurement/violation 的合同与三态控制样本，将一次 smoke pass 与跨环境 admission 分离；12 类多为已发表案例，示意测试、占位容差、未覆盖组合/分布式语义不能宣称完整证明或厂商故障率。root 必要来源→实际 owner 写前独立复核与实际正文/相邻写后复核均通过；未复现实验，不代替整日报 Gate。

- `SF-2026-ARXIV-2604-15464`（RPA；Experimental）：[exact-v1](https://arxiv.org/html/2604.15464v1) §3.1–3.7/Algorithm1、§4.1–4.4。仅采用静态 capacity、有效 ragged 分布及 compiler layout survival 分责；TPU7x/Llama3-8B/BF16、d=128 MFU 的50%最大MXU调整、prefill preprocessing约2%～8%均限作者协议。mixed配置优化未全支持，不采全请求/质量/CI/生产SLO保证；2025 artifact release不重复算首次论文。root必要源→实际owner与literal有限独立采用通过；root 实际顺读新正文与前后编译执行分支后，非作者写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-15379`：[Fleet v1](https://arxiv.org/html/2604.15379v1)，§3.1/4.1/5.1–5.3/6.1–6.4/Table4–5/8。仅采用 partitioned-L2 中的 chiplet task placement、局部计数和 last-worker 跨 die 可见性分责；保常驻资源、低 batch/fusion 非局部性归因、M-split HBM 反增及 batch64 对 vLLM 反退，不采摘要替代 Table4 或任意 memory model 免 fence。6分实际owner缺口深入，root必要源→实际owner/literal独立通过；root真实两段及相邻衔接写后独立通过，未复现实验。

- `SF-2026-ARXIV-2604-18610`：[official v1](https://arxiv.org/html/2604.18610v1)，§2.2–2.3/3.1–3.4/Eqs3–14、§4.2 Tables4–5及§4.3。采用指定activation整数码的binary spike时间加权累积及scale/时间预算执行接口，不称weights全binary或任意浮点等价。Qwen2VL7B MAC/AC与SMIC28nm综合/ARM SRAM/HBM/cycle模拟对A800 FP16/batch1分开；不采用同硬件部署倍率/生产SLO。6分真实知识缺口深入，root必要source→actual owner及literal非作者通过；本次实际正文与相邻衔接写后独立复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-18655`：[exact-v1](https://arxiv.org/html/2604.18655v1)，§3.1–3.5/Tables2–6/Limitations及A.1。正文只采用同shape adapter runtime输入ABI与graph/adapter/KV分责；CTG suffix隔离非任意prefix共享、INT8/INT16不同分支、Table3算式与相对G-Eval边界保留。root必要source→actual-owner及实际正文/相邻衔接非作者写后通过；未复现。

- `SF-2026-ARXIV-2604-20913` — [FairyFuse v1](https://arxiv.org/html/2604.20913v1)，§3/Alg1、§5.1/§5.4–5.5/Table6：无LUT ternary条件加减与多子GEMV共享解码；scale仍乘法，不采用跨线程宣传倍数或GPU普遍反收益。5分真实长期缺口必要深入，source→actual-owner及实际正文/相邻衔接写后非作者root通过；未复现实验。

- `SF-2026-ARXIV-2604-18616`：[官方PDF-v1](https://arxiv.org/pdf/2604.18616v1) §3–7/9.3–9.4。仅采用layout传播的逐元素关系标签/反例反馈，不采任意kernel等价；path-insensitive/top、memory/loop限制与MI300X质量/速度分账保留。6分具体缺口深入，apr20_resume必要来源/实际owner独立采用通过，root literal采用通过；root非作者实际正文及相邻衔接写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-10496`（Experimental）：[v1 §3.1–3.4、§4.1/4.3–4.4](https://arxiv.org/html/2604.10496v1)。采用 nonuniform centroid/assignment 与 activation-product LUT 的表示/执行接口共同计划，保留变换合法性、router变化、校准、decode/布局成本。GPU新路径为Accel-Sim，不称A100实机kernel收益；CPU与GPU证据分开，不采无损或生产SLO。apr01 必要源→实际 owner 写前通过，apr01 已顺读实际正文和相邻衔接，写后独立通过；未复现实验。

- `SF-2026-ARXIV-2604-18788`：[arXiv:2604.18788v1 §3.1–3.3、§4.1–4.3、§5.1/5.6–5.8](https://arxiv.org/html/2604.18788v1)。正文采用静态 shape 后端的 capacity tier×expert group×graph residency 条件分支，明确预置 CPU graph placement 与 overflow pruning 不同。M2 Max 64GB / M2 Ultra 192GB，Phi-3.5-MoE / Phi-tiny / Qwen3-30B-A3B，FP16，prompt 1024/4096、chunk 256/512/1024、平均 decode 8 tokens；并发和生产 tail SLO 未披露。root 已完成必要来源及当前 owner 写前非作者核，并实际顺读正文与相邻衔接，写后独立复核通过；未复现实验，不采用效率无质量代价或 latency/energy 同时最优保证。

- `SF-2026-ARXIV-2604-17198`：[official PDF v1](https://arxiv.org/pdf/2604.17198v1)，Daily 2026-04-21；§3.1–3.3/Theorem3.1/§4.2–4.4/§5。采用实际 sparse coiteration cost 的分区身份，outer intersection 先有效坐标发现/重映射，成本界非 wall-clock；assembly/scatter/metadata 与 SpGEMM 反例保留。apr02 必要 official PDF→当前 owner 独立通过，截断本地下载不作证据；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-09975`，Experimental：[exact-v1](https://arxiv.org/html/2604.09975v1) §III、§V–VII及IX。仅采用FHE/MPC stage-compatible packing与数值/转换payload共同计划；不采用最少转换次数即最优、通用round-trip误差或真实WAN服务保证。semi-honest及近似算子边界保留，Security仍为安全owner。apr02必要来源→实际owner及真实正文/相邻衔接写后复核通过，未复现实验。

- `SF-2026-ARXIV-2604-13287`（Experimental）：[MOONSHOT exact-v1](https://arxiv.org/html/2604.13287v1) §2.1–2.3/Algorithm1、§3.3/Table3、Appendix A.3/A.7；只采用归一化重构/empirical-Fisher 混合目标与共享基底低秩求逆，保留梯度近似、可逆性、离线成本及 2:4 质量退步，不采用全局最优或 runtime 提速。apr01 与 root 必要源→实际 owner 独立采用通过；root已实际顺读本次正文及相邻交接，非作者写后通过，未复现实验。
- `SF-2026-ARXIV-2604-13319`（Experimental）：[Tensor Memory Engine exact-v1](https://arxiv.org/html/2604.13319v1) §3/Eq1–4、§6.1–6.3；只采用 CPU 计算与 alias-view 访存重组职责，保留 burst 放大、SIMD/Conv2D 反例、Kria KR260/Cortex-A53/300 MHz FPGA/DDR4 平台及物化回退，不推 GPU/LLM/SLO。apr01 与 root 必要源→实际 owner 独立采用通过；root已实际顺读本次正文及相邻交接，非作者写后通过，未复现实验。
- `SF-2026-ARXIV-2604-13440`（Experimental）：[KLQuant exact-v1](https://arxiv.org/html/2604.13440v1) §3/Algorithm1、§4.1/Eq1–6、§5.2/§6.1/§7.1/Table4；只采用逐层输出分布扰动指导混合位宽 proposal，teacher-law/测试标签分布与 KL 方向分开；Q/DQ 不冒充原生 kernel，模型/配置混杂和在线合同未披露保留。apr01 与 root 必要源→实际 owner 独立采用通过；root已实际顺读本次正文及相邻交接，非作者写后通过，未复现实验。
- `SF-2026-ARXIV-2604-13806`（Experimental）：[DASHQ exact-v1](https://arxiv.org/html/2604.13806v1) §3–5/Eq8–11/Algorithm1、§6/Table1/§7.2；只采用有限样本曲率偏差/方差取舍与固定整数码下的对角加权 ridge 拟合，保留相关性丢失、离散联合优化未证和校准成本，不推 Serving 吞吐。apr01 与 root 必要源→实际 owner 独立采用通过；root已实际顺读本次正文及相邻交接，非作者写后通过，未复现实验。

- `SF-2026-ARXIV-2604-12798`（Experimental）：[exact-v1](https://arxiv.org/html/2604.12798v1) Algorithm1/§3.1、§5.2–5.4/Table2。采用 key summary→局部真 max→冻结 shift 仍累计所有块的执行分工；实数 shift 抵消不作有限精度证明，HumanEval 反例及预计算/重排成本保留。root 必要源/owner 与实际两段及相邻交接写后独立通过，未复现实验。

- `SF-2026-ARXIV-2604-14825`（Experimental）：[Nautilus exact-v1](https://arxiv.org/html/2604.14825v1) §4.2–4.4/§5/§8/Table4；采用 scalar→VR-tile→MA-tile 的职责分离与 repair/live-range 成本，不采用全栈普遍更快。必要 source→owner 已通过，root实际重开必要原文、正文及相邻交接，写后独立通过，未复现实验。
- `SF-2026-ARXIV-2604-15167`（Experimental）：[exact-v1](https://arxiv.org/html/2604.15167v1) §3–5.2/Appendix A/B；采用 checkpoint×probe 独立质量检查，INT4/INT8 grouping 与对称性混杂、浮点质量代价就近保留，不采用唯一原因或通用训练配方。必要 source→owner 已通过，root实际重开必要原文、正文及相邻交接，写后独立通过，未复现实验。
- `SF-2026-ARXIV-2604-14626`（Experimental）：[ELMoE-3D exact-v1](https://arxiv.org/html/2604.14626v1) §4.1–5.2/Algorithm1/§6–7/Table3；采用共同整数网格的 bit/tier 分工与 projection-boundary partial-sum 合并，不把模拟或量化-target verification 推成实机收益/浮点无损。必要 source→owner 已通过，root实际重开必要原文、正文及相邻交接，写后独立通过，未复现实验。

- `SF-2026-ARXIV-2604-13327`（Experimental）：[Event Tensor exact-v1](https://arxiv.org/html/2604.13327v1) §2.1–2.4、§3.1–3.4、§4/Tables1–3。采用 symbolic-shape/event IR→counter/notify/wait 与 static/dynamic 调度分支；static shape 采样及共同E[0]保守依赖、dynamic集中队列、Table2单token .95/Table3动态dense .82–.89和端到端SGLang反向均保留；warmup35s另有离线107s编译。8B200/NVLink/torch2.8/CUDA13/driver580.82，Qwen3 input512/output100/batch1–128；precision/concurrency/SLO未披露，不采普遍收益或形式可见性保证。2+2+2=6、缺口深入；root必要原文/owner独立通过，实际写后待非作者核，未复现实验。

- `SF-2026-ARXIV-2604-08118`：[exact-v1](https://arxiv.org/html/2604.08118v1) §3.1–3.4/§4–6，固定码本 beam assignment 与 Hessian-weighted sequential E/M centroids 更新是不同自由度；OA-EM 仍顺序拟合 residual。采用校准目标/初始化分支，不采 basin 不跨越定理、ρ 充分条件或未测 LUT 速度。三模型、单 seed、128 条 C4/4096 校准、WikiText 选 checkpoint 与下游反向均保留；6 分知识缺口深入；root 必要原文/实际正文及相邻衔接复核通过。

- `SF-2026-ARXIV-2604-07955`：[ResComp exact-v1](https://arxiv.org/html/2604.07955v1)，已读 §3–4 原始/补偿权重的目标差异、Eq10–14/Algorithm 1 与 §5 Tables 3–6 的消融、旋转退化、校准内存和时间。仅采用离线校准目标与残差分解；不采普遍质量或推理加速保证。V2 2+2+2=6，长期知识缺口深入；root 已独立核必要原文、实际正文及相邻交接，通过，未复现实验。

- `SF-2026-ARXIV-2604-09073`，Experimental：[exact-v1](https://arxiv.org/html/2604.09073v1) §3–5/§6.1–6.6。INT8输入/权重、INT32输出bit-flip且memory读取无错，ABFT mask→earlier activation覆盖是近似恢复。14nm PDK/synthesis、64 systolic arrays/HBM2、SCALE-Sim及DiT/PixArt/SD1.5，非实机GPU；energy与latency来自不同DVFS点，paired-error cancellation仍可能漏检，质量指标平均接近不等逐图正确。未采用36%/1.7×为production保证。root 已完成必要原文与实际正文/相邻链路的写后独立复核，通过，本地实验未复现。

- `SF-2026-ARXIV-2604-09083`，Experimental：[exact-v1](https://arxiv.org/html/2604.09083v1) §4.1–4.3、§5.1–5.5 支持 storage precision → SIMD unpack → CPU/NPU schedule 协同。全部设备实验为 Xiaomi 15 Pro/Snapdragon 8 Elite/16GB RAM/512GB flash；Llama 3-8B/Mistral 7B/Phi 3-3.8B/Qwen 1.5-1.8B，平均 4–7 bit、基线 INT8、五任务输入 59–1086 token，并非同精度 GPU 对照。默认 5 bit 仍有质量代价；decode 512/512 在 CPU 上比较，不能据 TTFT 写通用 decode 加速或 tail-SLO。未采用摘要 4.07× 生产承诺。root 已完成必要原文与实际正文/相邻链路的写后独立复核，通过，本地实验未复现。

- `SF-2026-ARXIV-2604-07523`：[FILCO exact-v1](https://arxiv.org/pdf/2604.07523v1)，实际核 §2.1–2.5、§3 与 §4.1–4.4：动态 loop bounds、1-D FMU view/role、CU block vs FMU cyclic partition 与 pre-routed stream；VCK190 PL150MHz/AIE1GHz、Vitis2023.1、FP32与BERT32–512。RSN为作者自建解析模型、单AIE用SystemC；不把kernel周期或模型吞吐推广为LLM服务。MILP Eq2的结束时刻表达未显式加起点，故不采用无条件global optimal保证；只采用硬件配置分支。作者审阅/实际正文已落实，待非作者写后复核，未运行实现。

- `SF-2026-ARXIV-2604-08720`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.08720v1) §3、§4.5、§5–6。116人工筛选correctness bugs、77可回放、五fuzzers合计26检出与15graph全漏不代表生产failure prevalence；跨调用distinct input/context oracle、alias/view/in-place/layout与参数边界不是operator count替代。AlignGuard以条件→mutation生成四组件测试，341有效seed来自PyTorch2.8.0的475项，gpt-4o/mini温度0.2，32CPU/500GB；23新bug开发者确认与10修复为作者当时状态，当前版本行为需另核。人工分类、样本选择和历史测试族限制保留；未复现实验，本次写后独立复核通过（root）。

- `SF-2026-ARXIV-2604-06664`，Status: Experimental：[exact-v1](https://arxiv.org/html/2604.06664v1) §2.3/§3–5 是拓扑之外的跨进程 execution-context 恢复、deterministic allocation/capture-buffer replay、binary hash/function name、模板和 rank stub；§4.2.2 明确不含 PP，§5.4 需固定 KV pool。§6 限上述 DGX/版本/模型与 DP/EP、PD decode-only、随机 prompts 生成128 token的10次 TPOT/输出对照，不采用99%启动改善为通用冷启动收益。正文将兼容失败回退与 archive 身份作为工程推论而非作者已验防御；root 已实际核必要原文、正文和邻接，写后独立通过。

- `SF-2026-ARXIV-2604-03425`（Experimental）：[exact-v1](https://arxiv.org/pdf/2604.03425v1) §4–5支持token/modulus-coherent ciphertext layout、RNS reduction与混合并行通信计划；BERT-Base/SST-2、128-bit CKKS、N=2^16、Q35/P4/boot14，4×A100-40GB的2048输入约5036s。移植Cinnamon/Hydra不包含原ASIC整体优势，不外推LLM decode/SLO或改变威胁模型。未复现实验；本次写后独立复核通过（root）。

- `SF-2026-ARXIV-2604-03258`（SoLA；Experimental）：[exact-v1](https://arxiv.org/html/2604.03258v1) Method、Table4、Prime Neurons 消融及效率实验支持保留高贡献原通道与其余 whitening/SVD、同预算 rank 分配；贪心次优且 Llama2-13B/20% 自适应 PPL 6.52 弱于均匀 6.18。RTX4090 的序列2048矩阵微基准不证明完整 Serving、并发或 SLO；未复现实验。
- `SF-2026-ARXIV-2604-03420`（Experimental）：[exact-v1](https://arxiv.org/html/2604.03420v1) §4–7 支持同初始化 ViT donor 的 QAT 差分迁移及 lambda 负迁移；receiver test-set 幅度扫描是 oracle 上界，3-bit weight-only 模拟不证明 LLM 或真实 kernel 性能，未复现实验。
- `SF-2026-ARXIV-2604-03950`（DMA；Experimental）：[exact-v1](https://arxiv.org/html/2604.03950v1) §4–6、Algorithm1/Table3/tile 消融支持近 MXFP8/远 MXFP4 QK、FP16 V 与双格式融合；B200、Llama3.1-8B/3.2-3B、LongBench2.5K～30K 条件中 passage_retrieval_en/3B 为80→37，不称无损或通用 Serving/SLO 改善。
- `SF-2026-ARXIV-2604-04013`（RUQuant；Experimental）：[exact-v1](https://arxiv.org/html/2604.04013v1) §3–5/Eq13/Tables4–6 支持 uniform centroid 假设、block rotation 与可选 output-loss reflection；无需优化版本和 fine-tune 版本准备成本分开，RTX3090 layer-wise prefill2048/batch1/4/16 不等于端到端服务，未复现实验。
- `SF-2026-ARXIV-2604-03446`（MMEE；Experimental）：[exact-v1](https://arxiv.org/html/2604.03446v1) III–VI/VII-A–E 支持 tiling/order/buffer/recompute 共同表示及声明空间搜索；1410 Timeloop 对照为 intra-operator model 验证，NVDLA/TPU-like 模拟、BERT/GPT/PaLM training/prefill 未证明真实 fusion 硬件或 production decode/SLO。
- `SF-2026-ARXIV-2604-03674`（DiffSparse；Experimental）：[exact-v1](https://arxiv.org/html/2604.03674v1) §3.2/4.1–4.3/A.4–A.6 支持 learned layer×step×rate cost 与离线 DP 静态 schedule；训练4～10小时和约30秒 DP 不算在线延迟，DiT FID2.26→2.81 及 Wan25/20step 口径差异保留，不外推通用 quality/SLO，未复现实验。

- [2604.02344v1](https://arxiv.org/html/2604.02344v1)，Experimental；§3.3–3.6、§4.3–4.4、§5.1、§7。采用直接 dispatch 与 framework/per-operation 推导量分账、异步提交不可简单相加的测量边界；不采用跨精度 CUDA 差距的唯一因果解释。约30%误差的分解和 CPU/GPU overlap 残差不是精确可加账目，未建立生产并发/SLO 保证。

- `SF-2026-ARXIV-2604-02110`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2604.02110v1) §III–V 支持 tile-group attention dataflow、NoC multicast/reduction、过度分组的矩阵利用率反转与受限模拟对照；GVSoC/RTL 校准不等于真实 wafer-scale 芯片量测，GH200 对照也跨硬件。仅吸收 IO/片上通信/occupancy 的条件设计原则，不移植作者 headline 到一般 GPU Serving。

- `SF-2026-ARXIV-2605-07881`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2605.07881v1) 支持参数化并发语言、barrier-sufficiency 检查与受限 CANN/generated-kernel mutation 结果；sound/complete 只相对其硬件模型，不覆盖所有驱动、指令或真实 pipeline。

- `SF-2026-ARXIV-2605-04569`（Status: Experimental）：[exact-v1](https://arxiv.org/html/2605.04569v1) 支持 K/V saliency 预选、query-risk proxy 与 full/Taylor sparse attention 的动态分支；作者约 60% attention-module latency 与约 1.47× end-to-end 结果绑定 LIVEditor-14B、披露视频编辑 benchmark、硬件和阈值，不证明跨模型质量或生产 SLO。

- [Quantizing With Randomized Hadamard Transforms](https://arxiv.org/html/2605.06014v1)（Theoretical Evidence）：支持 scalar 与 fixed-block vector quantizer 的不同变换次数及 moment-based gate；没有 runtime artifact 或实际加速证据。

- `SF-2026-ARXIV-2609-01730`（HEAT；Status: Experimental）：[exact-v1](https://arxiv.org/html/2609.01730v1) §3–5、Appendix A–F 支持离线 site-wise 迭代预算、固定 mode 与 weight consolidation；训练松弛、range guard 和实际部署电路不是同一对象。作者使用 GPT-2 124M、OpenWebText 与 128 条各 128 token 的 teacher-forced 加密链；正文不采用速度数字，不外推生产 concurrency、SLO、自由生成质量或正式密码安全。精确缓存及作者/独立审阅保存在 Sep03 的 `_sources`；本轮未复跑 artifact。

- `SF-2026-ARXIV-2609-01864`（CREDIT；Status: Experimental）：[exact-v1](https://arxiv.org/html/2609.01864v1) §II–IV 支持 owner-local bulk、compact partial replication 与 shape/device-conditioned profitability。作者实验为 H100 SXM / RTX 5090、CUDA 13、PyTorch 2.11、Triton 3.6、六类 reduction-reuse 算子；FP32 input，row quantization 输出 int8，N=4K…64K，M=2048 或 4096，P∈{2,4,8} 实测选优。小形状存在负收益，不含完整模型、在线 concurrency 或 SLO 验证。代码对读固定在 [9169b43](https://github.com/zhengxiongli08/CREDIT/tree/9169b43b8538611c16e06ff6c9f074dcefc1fb30)，核对代表性 LayerNorm backward、cost model、control 和结果汇总；未复跑 GPU，commit 时间不证明首次公开时间。正文不引用 headline speedup，不宣称成本模型免除了 tuning。

- `SF-2026-ARXIV-2602-06072`（Status: Experimental）：exact-v1 §3 支持 heterogeneous request packing、lossless attention 与 I/O-local execution，§4.3 提供作者 ablation，Appendix C 记录 solver overhead；不证明所有模型、序列分布、KV layout、hardware 或 production SLO 上的通用收益。https://arxiv.org/html/2602.06072v1

- `SF-2026-ARXIV-2604-22312`（Status: Experimental）：exact-v1 支持以 previous-step Top-K、预索引统计、threshold counting 与最终验证组成 Blackwell sparse-decode 的 exact selection 分支；不支持跨硬件或低时间相关 workload 的普遍加速结论。https://arxiv.org/abs/2604.22312v1

- **MF-QAT（arXiv:2604.00529v1；Status: Experimental）**：exact-v1 支持 multi-format QAT、anchor checkpoint 与 Slice-and-Scale 派生路径，以及作者公开模型/格式中的质量结果；不证明未测硬件、kernel、模型或生产 workload 可共享同一 acceptance 结论。https://arxiv.org/abs/2604.00529v1

- **GPUOS（arXiv:2604.17861v1；Status: Experimental）**：支持 host-managed ring buffer、persistent kernel executor 与 runtime operator injection 的机制分支，并对比 CUDA Graph 的规则 workload 边界。作者实验不证明任意 operator、GPU、并发或生产 tail-SLO 均能受益。https://arxiv.org/abs/2604.17861v1

- MoEQuant（activated-expert-aware calibration；Status: Experimental）：https://arxiv.org/html/2505.03804v1
  - 证据边界：结论绑定作者模型族、数据集、bit-width 与硬件；不证明所有 expert 应使用同一精度或校准策略，也不证明端到端 serving 加速。

- `SF-2026-ARXIV-2606-23743` — primary `arXiv:2606.23743v1`；Method=`arXiv:2606.23743v1 §3 Sol Architecture; §4 Agent-Native Optimization`；Evaluation=`arXiv:2606.23743v1 §5 Experiments`；Non-proof=`arXiv:2606.23743v1 §6 Limitations and Future Work`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

- Launch-Bound and Substitutable（MoE local optimization 与 end-to-end ceiling；Status: Experimental）：
  https://arxiv.org/abs/2608.26612v1
  - 证据边界：作者只在 OLMoE-1B-7B、DeepSeek-V2-Lite、Qwen3-30B-A3B 与 A100 80GB serverless
    合同中验证 kernel/quantization/compile intervention；不支持把 headline speedup、route drift 或 ceiling 外推到其他
    topology、batch、precision 与 production SLO。

- GyRot（arXiv:2607.27694v1；Status: Experimental）：https://arxiv.org/html/2607.27694v1
  - 证据边界：exact-v1 支持作者配置中 rotation/group 解耦、outlier alignment 与 integer metadata/datapath co-design；实验包含模型精度和 28nm RTL/model evaluation，不证明 GPU kernel、silicon、在线并发或生产 tail-SLO 收益。
- WIDE（arXiv:2607.28418v1；Status: Experimental）：https://arxiv.org/html/2607.28418v1
  - 证据边界：exact-v1 支持 token-level width routing、mask reordering 与 intra-kernel skipping 在作者 CUDA/模型合同中的实现；不证明 unsupported shape、其他 GPU、量化组合或生产 tail-SLO 下仍优于 dense fallback。

- Action-conditioned VLA quantization（阶段条件 codebook 与 centroid-reuse execution co-design；Status: Experimental）：https://arxiv.org/html/2607.24148v1

- Unified Static-Dynamic Pruning（arXiv:2607.21985v1；Status: Experimental）：https://arxiv.org/html/2607.21985v1
  - 证据边界：支持 paper-defined small-batch Decode/Prefill 中的 shared sparse representation 与 phase-specific kernels；不证明高 batch、量化组合、现代 GPU 或生产 tail-SLO 下普遍优于 dense/structured paths。

- Heterogeneous dependency-preserving microbatch placement（Status: Experimental）:
  https://arxiv.org/abs/2607.12839v1

- Voltron（runtime-revisable phase/device execution plan；Status: Experimental）:
  https://arxiv.org/abs/2607.07046v1
- KronQ（Kronecker-factorized curvature quantization；Status: Experimental）:
  https://arxiv.org/abs/2607.07964v1
- SiFAR（low-batch speculate/verify All-Reduce；Status: Experimental；单节点 H200/NVSwitch 证据）:
  https://arxiv.org/abs/2607.08973v1
- The Illusion of Equivalency（quantization per-example agreement 与 distribution drift；Status: Experimental）:
  https://arxiv.org/abs/2607.08734v1

- Meganeura（Vulkan/Metal typed-graph portable runtime；Status: Experimental）: https://arxiv.org/abs/2608.01563
- TileMix（tile-centric mixed-precision attention；Status: Experimental）: https://arxiv.org/abs/2608.17336
- LLM4LLM（kernel benchmark 到 in-model closed-loop validation；Status: Experimental）: https://arxiv.org/abs/2608.21836

- Kernel-Smith（population/archive kernel search；Status: Experimental）: https://arxiv.org/abs/2603.28342
- HIERA（workload-aware implementation-space planning；Status: Experimental）:
  https://arxiv.org/abs/2608.21157

Primary-source 校验入口：

- NVIDIA TensorRT-LLM docs: https://docs.nvidia.com/tensorrt-llm/index.html
- NVIDIA cuBLAS / cuBLASLt documentation: https://docs.nvidia.com/cuda/cublas/
- NVIDIA CUDA Programming Guide, Asynchronous Data Copies / TMA: https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/async-copies.html
- NVIDIA Hopper Tuning Guide, Tensor Memory Accelerator: https://docs.nvidia.com/cuda/hopper-tuning-guide/index.html#tensor-memory-accelerator
- NVIDIA PTX ISA, `mma.sync`, `wgmma.mma_async` and `tcgen05.mma`: https://docs.nvidia.com/cuda/parallel-thread-execution/
- DeepSeek-AI DeepGEMM repository（current implementation and version history）: https://github.com/deepseek-ai/DeepGEMM
- DeepGEMM SM90 FP8 JIT/TMA configuration path: https://github.com/deepseek-ai/DeepGEMM/blob/main/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp
- DeepGEMM cuBLASLt coexistence path: https://github.com/deepseek-ai/DeepGEMM/blob/main/csrc/jit_kernels/impls/smxx_cublaslt.hpp
- FlashAttention: https://arxiv.org/abs/2205.14135
- FlashAttention-2: https://arxiv.org/abs/2307.08691
- FlashAttention-3: https://arxiv.org/abs/2407.08608
- SVDQuant: https://arxiv.org/abs/2411.05007
- MoEBlaze（单卡 MoE layer 受限案例）: https://arxiv.org/abs/2601.05296
- TEMPO（calibrated makespan-aware expert dispatch；Status: Experimental；8/16-GPU serving evidence）:
  https://arxiv.org/abs/2608.13057
- FreeBalance（pre-routing expert migration；Status: Experimental；8×A800 prefill evidence）:
  https://arxiv.org/abs/2608.14205
- "MASQuant: Modality-Aware Smoothing Quantization for Multimodal Large Language Models", 2026
  （Status: Experimental）: https://arxiv.org/abs/2603.04800
- MASQuant official implementation:
  https://github.com/alibaba/EfficientAI/tree/main/masquant
- Hugging Face Nunchaku Lite integration analysis: https://huggingface.co/blog/nunchaku-diffusers
- Diffusers Nunchaku Lite integration: https://github.com/huggingface/diffusers/pull/14100
- Meta, "Four generations of MTIA to power our AI workloads", 2026（版本化硬件案例）: https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/
- SGLang-JAX（semantic/backend portability case）:
  https://www.lmsys.org/blog/2025-10-29-sglang-jax/
- Vectorizing the Trie / STATIC（constraint-state execution mapping；Status: Experimental）:
  https://arxiv.org/abs/2602.22647
- DRTriton（Status: Experimental；verifier-backed learned kernel artifact lifecycle）:
  https://arxiv.org/abs/2603.21465
- vLLM `TRITON_MLA_SPARSE` proposal（Status: Experimental；open PR，hardware portability contract）:
  https://github.com/vllm-project/vllm/pull/38476
- TensorRT 11 Multi-Device Inference（version-sensitive graph-native collective contract）:
  https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/multi-device-inference.html
- SGLang v0.5.18（startup overlap release boundary）:
  https://github.com/sgl-project/sglang/releases/tag/v0.5.18
- SGLang PR #32017（capture-safe checkpoint staging and in-place commit contract）:
  https://github.com/sgl-project/sglang/pull/32017

- Evidence boundary：当前官方入口只支持版本化的 runtime、batching、paged KV、quantization 与 hardware
  feature availability；SVDQuant/Nunchaku 和 MASQuant 仅作为跨 runtime 的受限机制证据。具体支持矩阵与性能
  结论必须重新绑定版本、模型、精度、硬件与 workload，不能由通用 execution 原理推出。

- ATSInfer（tensor-granularity placement 与 load-aware plan transition；Status: Experimental；batch=1 consumer-device evidence）：
  https://arxiv.org/abs/2607.10183v1

- Evidence boundary：DeepGEMM 的功能范围、SM90/SM100 支持和 FFMA scheduling history 均为版本化事实；
  复用、异步 pipeline 与专用化 trade-off 的稳定机制已在正文拥有唯一 owner。

- PolyQ（fractional per-channel precision → compiler-regularized CPU layout；Status: Experimental）:
  https://arxiv.org/abs/2607.14618
- eNPU（component-level DVFS、compiler schedule 与 SLO slack；Status: Experimental）:
  https://arxiv.org/abs/2607.16473v1
- Transition-Aware Backend Dispatch（previous-backend state 与切换成本；Status: Experimental；Jetson FP32 batch-1 trace replay，无 integrated mixed-backend runtime）:
  https://arxiv.org/abs/2607.17415v1
- CONQuER（compiler-integrated mixed-precision search 与 selective hardware calibration；Status: Experimental）:
  https://arxiv.org/abs/2607.25884v1

### Daily integration evidence trace

- `2026-05-02 / SF-PERSEUS-MEGAKERNEL-SIGNAL-ORDERING` — exact-v1 `arXiv:2605.00686v1`；正文吸收 transfer signal、NIC ordering 与 group fallback 的 ownership 边界，未保留未绑定 workload 的性能 headline。
- `2026-05-05 / SF-LEAP-EARLY-EXIT-PRETRAINING-CONTRACT` — exact-v1 `arXiv:2605.01058v1`；正文吸收 objective/exit-sensor 对齐与 full-depth fallback，不把 early-exit 近似写成完整深度等价。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26344**：Primary `arXiv:2606.26344v1`；Method `https://arxiv.org/html/2606.26344v1 — §Axon synthesizing superoptimizer; tensor-program search and verification`；Evaluation `https://arxiv.org/html/2606.26344v1 — §Kernel synthesis evaluation and generated-program performance`；未证明边界 `https://arxiv.org/html/2606.26344v1 — §Covered tensor operators/hardware only; verifier does not prove arbitrary numerical equivalence`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-26453**：Primary `arXiv:2606.26453v1`；Method `https://arxiv.org/html/2606.26453v1 — §Micro-profiling tools as expert surrogates for LLM CUDA optimization`；Evaluation `https://arxiv.org/html/2606.26453v1 — §Generated-kernel correctness, profiling and speed evaluation`；未证明边界 `https://arxiv.org/html/2606.26453v1 — §Evaluated CUDA tasks and toolchain only; profile-guided generation needs deterministic correctness fallback`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-VDCORES-ASYNC-GPU-RESOURCE-DECOUPLING:start -->
- `SF-VDCORES-ASYNC-GPU-RESOURCE-DECOUPLING` — Daily `2026-05-06`；primary `arXiv:2605.03190v1`；Books review `books-review:SF-VDCORES-ASYNC-GPU-RESOURCE-DECOUPLING`。

  **已吸收的语义增量：** asynchronous work 可先拥有 virtual execution-resource identity，再由 runtime 按 readiness 绑定 physical cores；completion、memory visibility 与 output commit 仍属于 execution-plan contract。
<!-- daily-books-trace:SF-VDCORES-ASYNC-GPU-RESOURCE-DECOUPLING:end -->

<!-- daily-books-trace:SF-P-CAST-PRECISION-FP8-ATTENTION-SINK-INDUCED:start -->
- `SF-P-CAST-PRECISION-FP8-ATTENTION-SINK-INDUCED` — Daily `2026-06-08`；primary `arXiv:2606.06521v1`；Books review `books-review:SF-P-CAST-PRECISION-FP8-ATTENTION-SINK-INDUCED`。

  **已吸收的语义增量：** We consider a single attention head with query length q q , KV length N N , and head dimension d d . KV blocks have size B B (typically 64 or 128). The first k sink k_{\text{sink}} positions are sink tokens with logit scores Δ \Delta above the mean. Boundary: Both optimizations address the identical failure mode: P values falling below E4M3’s representable range. Once either fix is applied, P-collapse is eliminated and the residual MSE is set by the inherent E4M3 quantization noise on representable values. Paired t t -tests over 100 instances confirm that Forward+S=256 and Reverse+S=256 are statistically indistinguishable wherever P-collapse is active ( Δ ≤ 9 \Delta\leq 9 ); for Δ ≥ 10 \Delta\geq 10 the residuals diverge with reverse marginally better, but the absolute gap is ∼ 10 − 8 \sim 10^{-8} , three orders of magnitude below the MSE itself, so the practical conclusion is unchanged (Appendix B ).
<!-- daily-books-trace:SF-P-CAST-PRECISION-FP8-ATTENTION-SINK-INDUCED:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-09682:start -->
- `SF-2026-ARXIV-2606-09682` — Daily `2026-06-09`；primary `arXiv:2606.09682v1`；Books review `books-review:SF-2026-ARXIV-2606-09682`。

  **已吸收的语义增量：** agent 生成 megakernel 必须经过 typed IR、静态 shape/layout/resource checks、编译与数值验证门，失败后才允许 self-retarget；自然语言计划不直接获得 kernel authority。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09682:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-09686:start -->
- `SF-2026-ARXIV-2606-09686` — Daily `2026-06-09`；primary `arXiv:2606.09686v1`；Books review `books-review:SF-2026-ARXIV-2606-09686`。

  **已吸收的语义增量：** 低精度 format contract 需要 vendor-neutral、bit-exact 的 encode/decode、rounding、overflow、NaN/Inf/subnormal 与 microscaling conformance vectors；格式名相同不代表语义相同。
<!-- daily-books-trace:SF-2026-ARXIV-2606-09686:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13740:start -->
- `SF-2026-ARXIV-2606-13740` — Daily `2026-06-12`；primary `arXiv:2606.13740v1`；Books review `books-review:SF-2026-ARXIV-2606-13740`。

  **已吸收的语义增量：** 移动 NPU 上的 dLLM runtime 必须联合处理 shrinking block workload、可修订token、NPU可见地址映射与CPU/NPU data path
<!-- daily-books-trace:SF-2026-ARXIV-2606-13740:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15652:start -->
- `SF-2026-ARXIV-2606-15652` — Daily `2026-06-15`；primary `arXiv:2606.15652v1`；Books review `books-review:SF-2026-ARXIV-2606-15652`。

  **已吸收的语义增量：** 4-bit runtime可把dense base与sparse 4-bit residual同时压进single fused GEMM pipeline，避免mixed-precision conversion破坏实际speedup
<!-- daily-books-trace:SF-2026-ARXIV-2606-15652:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15682:start -->
- `SF-2026-ARXIV-2606-15682` — Daily `2026-06-15`；primary `arXiv:2606.15682v1`；Books review `books-review:SF-2026-ARXIV-2606-15682`。

  **已吸收的语义增量：** W4A4KV4 reasoning质量gate应聚焦low-entropy symbolic commitments，并联合trace-aligned QAT、selective entropy loss与RoPE-consistent KV calibration
<!-- daily-books-trace:SF-2026-ARXIV-2606-15682:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15859:start -->
- `SF-2026-ARXIV-2606-15859` — Daily `2026-06-15`；primary `arXiv:2606.15859v1`；Books review `books-review:SF-2026-ARXIV-2606-15859`。

  **已吸收的语义增量：** embodied AR glasses runtime要联合egocentric workload phase、sensor/compute pipeline、latency/energy budget与offload/edge placement，而非只比较model accuracy
<!-- daily-books-trace:SF-2026-ARXIV-2606-15859:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15991:start -->
- `SF-2026-ARXIV-2606-15991` — Daily `2026-06-15`；primary `arXiv:2606.15991v1`；Books review `books-review:SF-2026-ARXIV-2606-15991`。

  **已吸收的语义增量：** GPU kernel authoring可把tile-levelownership、host launch lifetime、async pipeline与CUDA graph replay纳入Rust type boundary，并保留显式unsafe escape
<!-- daily-books-trace:SF-2026-ARXIV-2606-15991:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16332:start -->
- `SF-2026-ARXIV-2606-16332` — Daily `2026-06-16`；primary `arXiv:2606.16332v1`；Books review `books-review:SF-2026-ARXIV-2606-16332`。

  **已吸收的语义增量：** CPU matrix extension 不是全算子默认后端；runtime 应按 operator shape 在 CPU/SME/cooperative path 间选择并保留 packed-layout state
<!-- daily-books-trace:SF-2026-ARXIV-2606-16332:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17518:start -->
- `SF-2026-ARXIV-2606-17518` — Daily `2026-06-17`；primary `arXiv:2606.17518v1`；Books review `books-review:SF-2026-ARXIV-2606-17518`。

  **已吸收的语义增量：** Agentic kernel search 可在主 reasoning 继续时 speculative 生成候选，并行执行 validation/profile；控制面还必须协调 GPU pool、候选 lineage 与远端 KV/temporary state。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17518:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17566:start -->
- `SF-2026-ARXIV-2606-17566` — Daily `2026-06-17`；primary `arXiv:2606.17566v1`；Books review `books-review:SF-2026-ARXIV-2606-17566`。

  **已吸收的语义增量：** 分布式 DiT compiler planner 需先在 pre-compilation IR 高召回剪枝，再用 compiled HLO 与物理互连拓扑排序 sharding/placement；logical mesh 不是最终性能身份。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17566:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18421:start -->
- `SF-2026-ARXIV-2606-18421` — Daily `2026-06-17`；primary `arXiv:2606.18421v1`；Books review `books-review:SF-2026-ARXIV-2606-18421`。

  **已吸收的语义增量：** DL compiler release testing 应抽取跨 model semantics、IR pass 与 hardware feasibility 的 full-stack constraints，并把 assertion pattern作为 behavior-equivalence oracle。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18421:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-04302:start -->
- `SF-2026-ARXIV-2607-04302` — Daily `2026-07-07`；primary `arXiv:2607.04302v1`；Books review `books-review:SF-2026-ARXIV-2607-04302`。

  **已吸收的语义增量：** 新增证据边界：Attention quantization should first diagnose asymmetric Q/K structure. When calibration confirms the K-outlier regime, a paired diagonal transform can scale Q and inversely scale K while preserving the unquantized attention score; a quantized-P reordering can then make the softmax numerator and denominator consume the same quantized tensor. The equality does not preserve the final quantized output, and the reordering removes one coherent error component rather than proving all Q/K/V error harmless. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L441`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-04302:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-05475:start -->
- `SF-2026-ARXIV-2607-05475` — Daily `2026-07-08`；primary `arXiv:2607.05475v1`；Books review `books-review:SF-2026-ARXIV-2607-05475`。

  **已吸收的语义增量：** 新增证据边界：Mobile backend choice is phase dependent: prefill exposes large compute-dense shapes that can fit NPU strengths, while single-token decode exposes small dynamic kernels and memory traffic that can favor CPU. Framework offload coverage, graph/static-shape constraints, quantization support, tensor-layout conversion, host polling, sleep latency, DVFS and affinity determine whether nominal NPU capability becomes end-to-end efficiency. The framework owns operator partition/offload and layout conversions; backend runtimes own executable graph/quantization constraints; host CPU owns polling, wake/sleep and thread scheduling; request phase and KV state determine current shape. A backend switch is therefore a state-transfer/control decision, not a free dispatch choice. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L109`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-05475:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-07046:start -->
- `SF-2026-ARXIV-2607-07046` — Daily `2026-07-09`；primary `arXiv:2607.07046v1`；Books review `books-review:SF-2026-ARXIV-2607-07046`。

  **已吸收的语义增量：** 新增证据边界：Voltron first builds distinct per-layer execution plans for prefill and decode, choosing model/tensor parallel placement and precision according to layer/task sensitivity. At runtime it observes memory, KV growth and wireless conditions, then revises device participation, precision and pruning at token boundaries while preloading the next plan to hide reconfiguration. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L41`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-07046:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-07964:start -->
- `SF-2026-ARXIV-2607-07964` — Daily `2026-07-10`；primary `arXiv:2607.07964v1`；Books review `books-review:SF-2026-ARXIV-2607-07964`。

  **已吸收的语义增量：** 新增证据边界：KronQ approximates second-order weight sensitivity as output-gradient covariance Kronecker activation covariance, then uses two-sided incoherence transforms and Hessian-trace sensitivity for mixed-bit allocation. After preprocessing, the output-gradient factor cancels from the column update algebra, but it still influences the transformed representation and layer sensitivity decision. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L475`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-07964:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-08734:start -->
- `SF-2026-ARXIV-2607-08734` — Daily `2026-07-10`；primary `arXiv:2607.08734v1`；Books review `books-review:SF-2026-ARXIV-2607-08734`。

  **已吸收的语义增量：** 新增证据边界：Evaluate quantization as a possible behavioral transformation, not only a storage reduction: compare internal distribution shift and per-example correctness agreement alongside aggregate perplexity/accuracy. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L425`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-08734:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-08973:start -->
- `SF-2026-ARXIV-2607-08973` — Daily `2026-07-13`；primary `arXiv:2607.08973v1`；Books review `books-review:SF-2026-ARXIV-2607-08973`。

  **已吸收的语义增量：** 新增证据边界：For small-payload low-batch TP decode, remove the bottom barrier with dual buffers, reduce transfer with switch-assisted redundant pull, and replace the top readiness barrier with speculative fetch plus a reduced validation flag; retry on mis-speculation before committing the collective result. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L370`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-08973:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-10183:start -->
- `SF-2026-ARXIV-2607-10183` — Daily `2026-07-12`；primary `arXiv:2607.10183v1`；Books review `books-review:SF-2026-ARXIV-2607-10183`。

  **已吸收的语义增量：** 新增证据边界：Profile per-tensor CPU/GPU execution and transfer costs, solve a memory-constrained static placement using measured performance density, keep nonresident tensors in pinned host memory, overlap Copy-Engine and SM-driven Zero-Copy transfers with computation, then observe realized transfer/compute time and re-run dynamic placement only after deviation and rate-limit thresholds are crossed. Prefill and decode retain distinct plans because their compute/memory balance differs. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L60`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-10183:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-12839:start -->
- `SF-2026-ARXIV-2607-12839` — Daily `2026-07-15`；primary `arXiv:2607.12839v1`；Books review `books-review:SF-2026-ARXIV-2607-12839`。

  **已吸收的语义增量：** 新增证据边界：A heterogeneous roofline predicts opportunity; dependency-preserving microbatches expose overlap; trace-guided latency shaping jointly tunes assignment and schedule, with NPU-aware queues and custom GPU kernels. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-12839:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-14618:start -->
- `SF-2026-ARXIV-2607-14618` — Daily `2026-07-17`；primary `arXiv:2607.14618v1`；Books review `books-review:SF-2026-ARXIV-2607-14618`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: uniform integer quantization -> fractional per-channel precision compiled into regular ISA quanta 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-14618:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16473:start -->
- `SF-2026-ARXIV-2607-16473` — Daily `2026-07-18`；primary `arXiv:2607.16473v1`；Books review `books-review:SF-2026-ARXIV-2607-16473`。

  **已吸收的语义增量：** 新增证据边界：DVFS can move from chip-wide frequency to component-level control when tensor operators stress different NPU units. The compiler must co-schedule instructions and voltage/frequency domains under request slack; otherwise synchronization and transition cost erase the energy benefit. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16473:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-17415:start -->
- `SF-2026-ARXIV-2607-17415` — Daily `2026-07-20`；primary `arXiv:2607.17415v1`；Books review `books-review:SF-2026-ARXIV-2607-17415`。

  **已吸收的语义增量：** 新增证据边界：static/operator-local backend -> previous-backend transition-aware plan 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-17415:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-21985:start -->
- `SF-2026-ARXIV-2607-21985` — Daily `2026-07-27`；primary `arXiv:2607.21985v1`；Books review `books-review:SF-2026-ARXIV-2607-21985`。

  **已吸收的语义增量：** 新增证据边界：Static weight sparsity and input-dependent activation sparsity become composable through a shared column-addressable representation with phase-specific decode and prefill kernels. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L172`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-21985:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-24148:start -->
- `SF-2026-ARXIV-2607-24148` — Daily `2026-07-28`；primary `arXiv:2607.24148v1`；Books review `books-review:SF-2026-ARXIV-2607-24148`。

  **已吸收的语义增量：** 新增证据边界：Layering / Dependency: fixed precision -> offline dual codebooks -> action-derived runtime phase signal -> codebook-index execution and centroid reuse on a matching accelerator. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L549`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-24148:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.25884:start -->
- `SF-2026-ARXIV-2607.25884` — Daily `2026-07-29`；primary `arXiv:2607.25884v1`；Books review `books-review:SF-2026-ARXIV-2607.25884`。

  **已吸收的语义增量：** 新增证据边界：Direct Evolution: framework-side bit assignment -> compiler-visible quantization IR -> surrogate-prescreened search -> selective hardware calibration. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.25884:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-27694:start -->
- `SF-2026-ARXIV-2607-27694` — Daily `2026-07-31`；primary `arXiv:2607.27694v1`；Books review `books-review:SF-2026-ARXIV-2607-27694`。

  **已吸收的语义增量：** 新增证据边界：CoRFiG decouples rotation R from group G; HAP aligns outliers; asymmetric scale/zero-point become INT8. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-27694:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-28418:start -->
- `SF-2026-ARXIV-2607-28418` — Daily `2026-07-31`；primary `arXiv:2607.28418v1`；Books review `books-review:SF-2026-ARXIV-2607-28418`。

  **已吸收的语义增量：** 新增证据边界：Routers select head/channel groups; columns sort masks/indices; fused CuTe kernels skip blocks/loads/MMA and scatter epilogue; separate phase kernels and dense fallback. 该 delta 已进入 `books/part-05-inference-system/49-tensorrt-llm.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-28418:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-01563:start -->
- `SF-2026-ARXIV-2608-01563` — Daily `2026-08-03`；primary `arXiv:2608.01563v1`；Books review `books-review:SF-2026-ARXIV-2608-01563`。

  **已吸收的语义增量：** Meganeura 以 typed graph、自动微分、图重写、kernel 选择和静态内存规划组成可移植 GPU 栈，并通过 Vulkan/Metal 跨设备执行。其五类 workload 与 synthetic input 说明设计可行，但覆盖范围和第三方 kernel 生态仍不能与成熟 CUDA 栈等同。
<!-- daily-books-trace:SF-2026-ARXIV-2608-01563:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-17336:start -->
- `SF-2026-ARXIV-2608-17336` — Daily `2026-08-19`；primary `arXiv:2608.17336v1`；Books review `books-review:SF-2026-ARXIV-2608-17336`。

  **已吸收的语义增量：** TileMix 以 tile group 为精度分配单位，使 attention 量化同时考虑局部敏感性和 kernel 执行。LongEval/LV-Eval 与 Llama/Qwen/Vicuna 支持作者范围内的质量—性能比较；校准迁移、极长 Context 和不同硬件 kernel 仍未闭合。
<!-- daily-books-trace:SF-2026-ARXIV-2608-17336:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-21836:start -->
- `SF-2026-ARXIV-2608-21836` — Daily `2026-08-25`；primary `arXiv:2608.21836v1`；Books review `books-review:SF-2026-ARXIV-2608-21836`。

  **已吸收的语义增量：** LLM4LLM 从目标推理脚本提取 phase-aware kernel task，由 episodic agent 搜索 patch，再以集成后的 in-model validation 决定接受，而不是只信 standalone KernelBench。十个 workload、A100/H100 结果支持其 benchmark-to-deployment gap；未披露的并发、模型更新和长期维护成本限制外推。
<!-- daily-books-trace:SF-2026-ARXIV-2608-21836:end -->

<!-- daily-books-trace:SF-2026-MOE-INFERENCE-OPT-LIMITS:start -->
- `SF-2026-MOE-INFERENCE-OPT-LIMITS` — Daily `2026-08-28`；primary `arXiv:2608.26612v1`；Books review `books-review:SF-2026-MOE-INFERENCE-OPT-LIMITS`。

  **已吸收的语义增量：** 补足 route、launch、memory、communication 同时决定端到端收益的上限，并保留模型、拓扑与 workload 边界。
<!-- daily-books-trace:SF-2026-MOE-INFERENCE-OPT-LIMITS:end -->

- `SF-2026-ARXIV-2609-00049`，REAL-Q（Status: Experimental）：[exact-v1 §4–7](https://arxiv.org/html/2609.00049v1)。采用冻结二阶近似与当前 residual 梯度补偿的区分；W4A16、Llama3.1/Qwen3、WikiText2校准，KL/PPL与下游任务分报。SGD分析不构成Adam保证，离线成本不等于serving收益。
- `SF-2026-ARXIV-2609-00066`，OCGQuant（Status: Experimental）：[exact-v1 §3–5](https://arxiv.org/html/2609.00066v1)。采用共享scale的collateral error、配对permutation、weight重建与融合执行链；原生NVFP4 group16、单RTX5090，其他group的pseudo-quantization不证明相同硬件收益，RMS与activation优先顺序仍有局限。

<!-- daily-books-trace:SF-2026-ARXIV-2607-25651:start -->
- `SF-2026-ARXIV-2607-25651` — Daily `2026-07-29`；primary `arXiv:2607.25651v1`；正文锚点“Compiler Frontend 是独立的语义故障层”。
  证据限 TorchDynamo 的 123 个历史 bug、七类 root cause 与作者生成的新 tests；不保证 taxonomy 覆盖未知类别，LLM 也不是 correctness oracle。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25651:end -->

- `SF-2026-FLASHINFER-AUTOTUNER-V2`：官方 [Autotuner v2 §1–3、§5](https://flashinfer.ai/2026/09/22/autotuner-v2.html) 与 [v0.7.0 release](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.0)，精确发布 commit `4d75a33f19aaf48b44d5b1c5dbca33bc1eca5c58`。正文只采用测量策略身份、可选 runner validation、原子发布及 rank convergence 的边界；后者依赖同构参与者、共享存储与框架 barrier，不是全局最优或任意故障恢复保证。未复现实验，不采用宣传倍数；默认兼容策略不等于所有调用都启用新策略。

- `SF-2026-ARXIV-2603-04359`：[CAT exact-v1](https://arxiv.org/html/2603.04359v1) §2–4、§6–7；采用 negligible-clipping uniform-integer 近似下 concentration/alignment 分账及 block 近似成本，不复制公式显示中的易混记号，不采用端到端加速保证。Daily 2026-03-06，实际写后非作者 root 复核通过；未复现实验。

- `SF-2026-ARXIV-2512-24124` — Daily `2026-01-02`；[OptRot exact-v1](https://arxiv.org/html/2512.24124v1) §3.1–3.2、§4.1–4.2、§5.1–5.2/Tables2–4。8分深入只采用权重第四次矩旋转代理、data-free步骤权限及W4A8/W4A4/RTN反例；constrained-LDL/stochastic/clamping条件的界不授ordinary LDL或整网质量保证。不写未核附件细节数、不采Serving倍率，硬件与端到端延迟未披露，未复现；root必要原源与owner写前核通过，root实际正文/前后邻接及末注写后非作者复核通过。

- `SF-2026-ARXIV-2602-03537`：[MatGPTQ exact-v1](https://arxiv.org/html/2602.03537v1) §3–6/C，采用单整数 parent 的多目标 PTQ 投影和等权跨 bit 残差传播，区别于独立高位量化后直接截断。目标集合、未优化位宽、Qwen/Phi 反侧分别验收；C 仅 Llama3.1-8B-Instruct 的逐 token/block MSE 比较，不证明所有动态精度路由无效。Ampere/RTX A6000、单 token 及 kernel 高 batch 退步不授生产吞吐；§5.7 integration 与 §6 future integration 措辞冲突留报告，不凭此授部署完成。必要源/具体 owner 差异 root 非作者核通过，root 实际写后复核通过，日级 Gate 待验；未核代码或复现。

- `SF-2026-ARXIV-2512-24545` — Daily `2026-01-02`；[More Than Bits: Multi-Envelope Double Binary Factorization for Extreme Quantization exact-v1](https://arxiv.org/html/2512.24545v1) §3.2/§4.1–4.4/Theorem4.2、Eq12与Table1。5分factor-envelope知识缺口深入，固定mask factor近似与adaptive-mask ADMM保证分开，inner rank不解除envelope秩一，执行l²/metadata与更大l退步边界；不授整模型resident bits或真实加速。未运行代码；root必要原源/owner通过，实际正文/邻接写后经root非作者实际复核通过。

- `SF-2026-ARXIV-2602-04595` — Daily `2026-02-06`；[Harmonia exact-v1](https://arxiv.org/html/2602.04595v1) III-A 残组临时转换/最终 V-cache commit、IV-C converter 与 V-A 评价及质量反侧。6分具体格式生命周期 gap 深入；仅采用 grouping axis/残组消费与最终提交的分责，不声称残组特定高精度存储实现、任意 RoPE 下 QK folding 或作者已证明全部 cache 不变量。RTL 仿真、TSMC28nm/300MHz/0.9V 综合与 PrimeTimePX VCD、HBM2 bandwidth/cycle 模拟不是实芯片或部署收益；不采 headline 数字。未运行代码；root 必要原源与 owner 提案及实际正文/邻接/末注 POST 通过；日级 Gate 未验收。

- `SF-2026-ARXIV-2601-07475` — Daily `2026-01-14`；[ARCQuant exact-v1](https://arxiv.org/html/2601.07475v1) §3、Tables1–3 与 Appendix D。原2+2+2=6，具体同格式补偿执行计划缺口深入，仅采用激活残差通道、权重列复制及匹配 interleave；scalar bound 不授 GEMM/任务等价。作者有限 RTX5090/PRO6000 prefill 测量不授 decode 或生产 SLO，校准、额外列和在线转换另计；未运行代码或复现。root 必要原源与具体 owner 写前通过；jan01_v3 实际正文1316–1318/前后邻接及2619末注非作者写后复核通过，日级 Gate 未授。

- `SF-2026-ARXIV-2601-08800` — Daily `2026-01-15`；[MixServe exact-v1](https://arxiv.org/html/2601.08800v1) §III-A–D、§IV-A–C。2+2+2=6，collective layout owner 缺口深入；采用 hierarchical A2A/RS/AG 与联合并行计划、H20/910B 相反 DP/EP 反侧，不采用普遍 balanced 最优或生产收益。精度/实际输入输出切分/concurrency/SLO 未披露，未核代码或复现；root 必要原源/owner 写前核通过，root 实际正文/前后衔接及末注非作者 POST 通过，日级 Gate 未授。

- `SF-2026-ARXIV-2601-08089` — Daily `2026-01-15`；[Q-realign exact-v1](https://arxiv.org/html/2601.08089v1) §3.1–3.2/Eq3–5、4.1–4.6及Appendix D/E。2+2+2=6，行为条件PTQ校准差额深入；冻结SLR只是几何proxy，低harmful分不等可用，W4A4/100%单类坍塌和LoRA局部人口保留，不授kernel吞吐。未运行代码或复现实验；root实际必要原源/现owner写前核通过，实际正文与前后邻接非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-09883` — Daily `2026-02-12`；[AdaTSQ exact-v1](https://arxiv.org/html/2602.09883v1) §3–4/Tables1–4。2+1+2=5，具体owner差额深入：temporal activation allocation与static Fisher-timeweight校准分责，bit-average非物理budget、FLOPs非吞吐，3.6/3.1不采用；未核实现或复现。必要source独立通过、root实际owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2601-19092` — Daily `2026-01-29`；[Axe exact-v1](https://arxiv.org/html/2601.19092v1) §2.1–2.3、§3.2/3.4、§4.1–4.3及§5。2+2+3=7，评分对象是集合值统一布局这一基础语义而非旧 stride 原则；采用 named resource axes、集合值 D/R/O 映射和 scope lowering，保留人工 warp/pipeline/synchronization、FP8 不及 DeepGEMM 及融合比较 backend 混杂。作者条件为 DGX B200/CUDA13、FP16 GEMM 指定模型权重形状；Trainium 局部结果不外推任意硬件。未运行代码或复现；root 必要原源与 owner 写前核通过，实际正文/邻接/末注经 root 非作者 POST 复核通过，不授日级 Gate。

- `SF-2026-ARXIV-2601-19026` — Daily `2026-01-29`；[Is Finer Better exact-v1](https://arxiv.org/html/2601.19026v1) §3–5、Table1、AppendixF.2–F.3/K。2+1+2=5，具体知识反证深入：有限scale范围/舍入使小block非单调，保留Llama2无inversion、UE4M3动态prescale与UE5M3格式分支共存及硬件改造代价。Eq9/40的zero-scale条件与s=xmax/6变量关系不一致，不采用其精确阈值/概率；4nm八SIMD lane PE综合不是GPU吞吐。未运行代码或复现；root必要source/owner PRE通过，实际正文、邻接与末注经root非作者POST复核通过；非日级Gate。

- `SF-2026-ARXIV-2602-10431` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10431v1) §3–4 entropy/path与PTQ执行率联合控制、Table3/4质量/耗时反侧；Eq9 branch不采用，不授通用加速或同FLOPs恢复。root必要源与实际owner PRE通过，具体差额受影响深入；实际正文/完整邻接与末注已经root非作者实际POST通过，窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-15200` — Daily `2026-02-19`；[COMPOT exact-v1](https://arxiv.org/html/2602.15200v1) §3/Eq4–11、§4/Table3/5/7、§5。2+1+2=5，具体字典两个条件子问题差额深入；联合非凸/交替20轮不授one-shot/global optimum，原预算谱与whitening重构谱分开。字典/系数/mask计费、Gram/校准与protocol反侧近正文，无kernel/E2E加速采用。root必要源/实际49及48/50邻接PRE通过并授窄锁；root已实际核两段正文、完整邻接及末注，非作者POST通过，窄锁释放；未核代码或复现，未授日级Gate。

- `SF-2026-ARXIV-2602-15166` — Daily `2026-02-19`；[Fast Fusiest exact-v1](https://arxiv.org/html/2602.15166v1) §III–V、VII-A–G。2+1+2=5，compatible pmapping 与全 lifetime reservation 具体差额深入；只在 mapspace/解析 cost model 下采用安全裁剪条件，cached baseline 时间估算、1000倍搜索预算和未测 GPU execution 反侧保留。root 必要原源与实际 owner PRE 通过并授窄锁；root已实际核正文/完整邻接及末注，非作者POST通过，窄锁释放；未核实现或复现。

- `SF-2026-ARXIV-2602-15172` — Daily `2026-02-19`；[TCM exact-v1](https://arxiv.org/html/2602.15172v1) §III–VI-E。2+1+2=5，storage placement/dataflow 分离及 symbolic currying 具体差额深入；loop reorder 的 storage/partial relevance 条件、shape/divisibility 与 heuristic mapspace 边界保留。37秒单线程是解析映射搜索，不是 GPU kernel latency；root 必要原源与实际 owner PRE 通过并授窄锁，root已实际核正文/完整邻接及末注，非作者POST通过，窄锁释放；未核实现或复现。

- `SF-2026-ARXIV-2602-15563` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15563v1) §3–4与Table2/资源和kernel反侧；2+1+2=5，QAT格式×容量的同weight-memory条件取舍深入，同memory非同compute/速率，总memory/高精度反传和任务反侧保留。root 必要源/actual owner PRE 通过并授窄锁；作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放。未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-12480` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12480v1) §3.2/4/5，2+1+2=5；固定模型短非AR analog静态线性/digital动态attention与seqbuffer、有限exponent2pass具体差额深入；QAT reference、模拟/解析非整硅片、吞吐减半和外部I/O/变长decode回退近正文。root必要源/actualowner PRE通过并授窄锁，作者实际单段/完整邻接已读，root非作者实际正文/完整邻接/末注POST通过；未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-12635` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12635v1) 必要方法、关键对照及直接限制；2+1+2=5，实际 owner 差额定点深入。root 必要原源/owner PRE 通过并授一段窄锁；仅采用正文的条件分支，不授泛化性能、正确性或安全保证。作者正文及完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST 通过，窄锁释放；未核 artifact 或复现，非日级验收。

- `SF-2026-ARXIV-2602-13052` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13052v1) 必要方法/关键反侧/直接限制；2+1+2=5，实际 owner 差额定点深入。RD proxy/实际整数format/profile分验，不授一般Transformer误差硬界或生产SLO；root PRE 通过并授窄锁，作者完整邻接已顺读，root 非作者实际正文/完整邻接/末注 POST通过，窄锁释放；未核 artifact/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-16075` — Daily `2026-02-20`；[DARTH-PUM exact-v1](https://arxiv.org/html/2602.16075v1) §4.1/4.2/5.2/6/7.1/7.5。2+2+2=6，实际 Boolean-array 交接差额深入；只采用 partial transfer/shift/add、rate 与 live-buffer reserve 条件，71%绑定作者 encoder 模拟，不采 headline 或 GPU decode/芯片质量保证。root 必要原源/actual owner PRE及实际正文/完整邻接/末注非作者POST通过，窄锁释放。未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-17063` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17063v1) §3/Assumptions3.3–3.4/Theorem3.6、§4/C4、E3.1–3.6及§6。2+1+2=5，固定sign template的初始化/硬投影/非负幅度codec差额深入；bounded/re-entry假设、sign非低秩、负幅度clamp及target-bpw非全模型费用近正文。root必要原源/actual owner PRE通过并授一段/自身末注窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接及自身末注POST通过，窄锁释放。未核实现/复现，不授通用锁符号/零存储或加速，非日级验收。

- `SF-2026-ARXIV-2602-16707` — Daily `2026-02-20`；[exact-v1 PDF](https://arxiv.org/pdf/2602.16707v1) §4.1–4.2/5。2+1+2=5，跨 pass equality-state 与 partial extraction 生命周期差额深入；pure straight-line、数值前提、4000-node 截断与整体慢约401倍反侧近文，不授控制流、bitwise 或 LLM 性能保证。root 必要源/actual owner PRE 通过；作者正文/完整邻接已读，root 非作者实际正文/完整邻接/自身末注 POST 通过，窄锁释放。未核实现或复现。

- `SF-2026-ARXIV-2602-20309` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.20309v1) §3.2–3.3/4.1–4.4/Table1–4/AppD。2+2+2=6具体interface gap深入；仅layout、接口双统计与action分账，不采用Eq12/17比例施加及clip不一致的exact recipe/零operator保证。LIBERO long/W4A4反侧、模块memory非E2E及物理scope近正文。root必要原源/actual owner PRE通过并授两段+自身末注窄锁；作者actual正文/完整邻接/本末注已顺读，root非作者actual正文917–929/自身末注2752 POST通过，锁释放。未核artifact/复现，非日级验收。

- `SF-2026-ARXIV-2602-17664` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17664v1) §3 Eq8–14、§4相同校准/反退与limits。2+1+2=5，noise/time校准activation重权缺口深入；非按variance选择/非runtime删token/非semantic真值，attention采集成本、反退与原校准/稠密回退近文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-20662` — Daily `2026-02-26`；[TOM exact-v1](https://arxiv.org/html/2602.20662v1) §IV-B–E、V-A–B/V-E。2+2+2=6，固定 base 的 bit-pattern ROM/组合逻辑与可写 adapter/KV 共用容量差额深入；bank/routing 非单调、base revision 及 EDA/Verilator/ROM模块 P&R 非实片边界近正文。root必要原文/actual owner PRE通过并授权两段+自身末注窄写；作者正文/完整邻接已顺读，root非作者实际65/67正文、完整55–75邻接和自身末注POST通过，窄锁释放。未核artifact/复现，不采用 headline能耗、零wake或量化质量普遍保证，非日级验收。

- `SF-2026-ARXIV-2602-22631` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22631v1)，必要原证与实际 owner 差额见当日对应 core/owner packet。新执行者非旧packet作者定点独核后在获锁 owner 窄写；作者已顺读正文与完整前后邻接，root 非写入者实际正文、完整邻接与自身末注 POST通过，窄锁释放。仅采用正文限定机制与反侧，不授代码核验、实验复现或日级 Gate。
- `SF-2026-ARXIV-2602-22592` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22592v1)，必要原证与实际 owner 差额见当日对应 core/owner packet。新执行者非旧packet作者定点独核后在获锁 owner 窄写；作者已顺读正文与完整前后邻接，root 非写入者实际正文、完整邻接与自身末注 POST通过，窄锁释放。仅采用正文限定机制与反侧，不授代码核验、实验复现或日级 Gate。

- `SF-2026-ARXIV-2601-05684` — Daily `2026-01-13` 增量；[FLRQ exact-v1](https://arxiv.org/html/2601.05684v1) R1-FLR/BLC、Algorithm1–2、Table8–10。2+1+2=5，离线rank/bytes与交替校准具体owner差额深入；amax proxy、BLC共因、OPT13B W4反退与额外kernel费近正文，不授在线controller/全局最优/免费加速。独立原证/actual owner PRE已通过、root授Ch49窄锁；作者局部正文/完整邻接已顺读，root非写入者实际正文1395/1397、完整1387–1418及自身末注POST PASS；未核artifact或复现，非日级验收。

- `SF-2026-ARXIV-2601-09217` — Daily `2026-01-16`；[Relational Hoare HLS exact-v1](https://arxiv.org/html/2601.09217v1) §3.3/§4.1–4.3/§5.1–5.3。2+2+2=6，访问序列与复用 buffer/stream 许可的具体 owner 差额深入；仅采用受限访问协议，不采用完整 proof recipe 或任意 C++/浮点/并发 GPU/FIFO 正确性。column-major 不支持、顺序/其他瓶颈无益、多传 unused words 恢复 burst 与 solver/DMA/综合/BRAM 成本近文。root 实际必要原证与 owner PRE通过并授两段及自身 note 窄锁；作者已实际顺读83–115完整局部邻接与自身末注，root 非写入者实际独读83–115完整邻接/新正文及自身末注POST PASS，Ch49锁释放。未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-08376` — Daily `2026-02-11`补查；[OJBKQ exact-v1](https://arxiv.org/html/2602.08376v1) §3–5。2+2+2=6，具体X/X̃ reference-target与独立candidate residual差额深入；采用目标插值、weight-drift与有限搜索成本，不采用globalopt/jointactivationquant、§3.3漏zero-point等号或生产加速。C4 128×2048、W3/4A16BF16及Qwen3-8B W3反侧留近文。root实际Source/owner/Ch48/50 PRE通过并授一段+本末注窄锁；作者已顺读实际正文完整局部邻接及交接，root实际正文/928–946完整局部/自身末注POST通过，窄锁释放，不授DAY。未核artifact/复现。

- `SF-2026-ARXIV-2602-11882` — Daily `2026-02-14`补查；[Where Bits Matter exact-v1](https://arxiv.org/html/2602.11882v1) §3–6，2+1+2=5，planner预算反转precision排序的设计反证与owner差额深入。仅DINO-WM/Wall、M4/48GB、weight-only dequant、30/20 paired goals、4000 bootstrap；mixed4区间跨零/p=.109及strict预算符号翻转，不授encoder永远最优、原生low-bit kernel或全planning速度。root/reviewer必要Source及actual Ch49/Ch25/Ch48/50 PRE通过，root授一段+本人末注窄锁；作者已写并顺读完整邻接，review_20260214已实际独核新正文、完整邻接与本末注，非作者actual POST通过，root释放窄锁，不授DAY。未核artifact/复现。 本轮补查事件的首次公开日期未证，必要Source/PRE/实际POST研究仍有效，但不计本日已确认新增成果；归属只按[本日日报§5](../../papers/2026/02/14/README.md#5-缺口与下一步)的57日期请求定点重开，不撤正文或补造公开日。

- `SF-2026-ARXIV-2603-07904` — Daily `2026-03-11`补查；[DyQ-VLA exact-v1](https://arxiv.org/html/2603.07904v1) III–VI/Alg1/TableI–IV/VII必要157–360/361–468/469–570。2+2+2=6，activation-only阶段提案/INT4常驻和dispatch的具体差额深入；单次扰动非连续轨迹界、原生格式/锁存同步未授及全部费用/物理controller退路近文。review_mar11_continue实际必要Source/Ch49 owner与逐字PRE通过，root授单段+本人末注窄锁；作者实际1331–1405局部与Ch48/50交接已读，新增正文已写；review_mar11_continue非writer实际完整正文/邻接与本人注POST通过，root已释放窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-08083` — Daily `2026-03-11`补查；[HFPrune exact-v1](https://arxiv.org/html/2603.08083v1) §3–4/Alg1、§5.1/Table1、§5.2.2/Table4–5、§5.3/Table6–8、§6/A.1/Table9必要138–413/705–1023/1250–1402。2+1+2=5，entropy标量≠distribution保真直接反例及owner差额深入；Eq1与删轴说明不补可执行实现，Label-free calibration/有监督恢复、不同任务人口与全部生命周期/独立quality-runtime验收近文。原T9 ratio语义、完整恢复预算/重复和配置限制保本日证据，不授所有质量无损或实现复现。review_mar11_continue实际必要Source/Ch49 owner与逐字PRE通过，root授importance双loss段后/noise-time前单段+本人注窄锁；作者actual499–540完整局部及Ch48/50入口、Ch28恢复/Ch17坐标交接有效复用，已落实；review_mar11_continue非writer实际完整499–554邻接/新正文及本人注POST通过，root已释放窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-08100` — Daily `2026-03-11`补查；[AMP exact-v1](https://arxiv.org/html/2603.08100v1) §3.1–3.5/Eq1–8/Alg1、§4.1、Table1仅OpenCLIP-g配对、§4.3–4.6、A.1/A.2必要118–326/622–681/747–855/1064–1148。2+1+2=5，batch cosine entropy与局部width搜索具体owner差额深入；signed token贡献、局部predicate单调假设、CLS/patch恢复分责、任务反退和全部搜索/恢复/backend费用近文。T6数字冲突和完整runtime身份限制保本日证据；未核完整T1其余行/T2/4全表/Fig4 pixels，不授class identity保真、全局预算/最优或所有任务无损。review_mar11_continue实际必要Source/Ch49 owner与逐字PRE通过，root授HFPrune完整段后/noise-time前单段及本人注窄锁；作者actual499–556完整局部与Ch48/50入口已读并落实，review_mar11_continue非writer实际499–556完整邻接/新525及本人2823注POST通过，root已释放本项窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-12465` — Daily `2026-03-17`补查；[TaxBreak exact-v1](https://arxiv.org/html/2603.12465v1) 必要§II–VII，2+2+2=6。实际Ch49已有三层host/HDBI诊断具体覆盖，review_mar17_18必要Source/已有覆盖及极小准确性PRE通过；root授原177两处及本人注窄锁，作者把精确拆收窄为baseline三层估计、HDBI明确非墙钟因果分解，不另起机制段。review_mar17_18实际非writer顺读169–188完整邻接/new177两处及本人末注，回对PRE与必要原证，POST通过；不授DAY；未核代码/复现。

- `SF-2026-ARXIV-2603-12440` — Daily `2026-03-17`补查；[KernelFoundry exact-v1](https://arxiv.org/html/2603.12440v1) root必要§3.2–3.6/4/5.1–5.2/B2/B4/D及实际Ch49差额核有效复用，2+2+2=6。code-static descriptor archive/parent-child经验proxy与template实测搜索分离深入；非反传/动态瓶颈、非零incorrect fitness不授admission、规格歧义/组件归因/任务过滤/基线预算与全费用近文。review_mar17_18必要Source/实际owner/逐字PRE通过，root授两段及本人注窄锁后作者实际写入并顺读；review_mar17_18非writer实际1538–1581完整compiler/verifier→新两段→correctness邻接及本人2853注POST通过，不授DAY，未核代码/复现。

- `SF-2026-ARXIV-2603-15271` — Daily `2026-03-18`补03/17；[Flash-Unified exact-v1](https://arxiv.org/html/2603.15271v1) 必要§3.1–3.5/4.1–4.3/Tables1–5，2+2+2=6。root非准备者实际必要Source、Ch49 520–550与一段逐字PRE限定通过；任务mode/校准人口→mask/full双路径artifact身份差额，不复制生成solver/cache或视觉selector。保质量反侧、校准费用和非通用SLO，不授正交无干扰/完整实现或复现。作者已按root修Table5秒单位，必要w/oLayer质量/时延与w/oAdaptive双退分开。root授本段及本人注窄锁后resume_mar18实际写入；root非writer实际完整Ch49 525–551正文邻接/新539及2851–2859本人2857，逐字回对PRE/Source，实际POST局部通过，不授DAY。

- `SF-2026-ARXIV-2603-15954` — Daily `2026-03-19`补`03-18`自然日；[MobileLLM-Flash exact-v1 PDF](https://arxiv.org/pdf/2603.15954v1)与HTML必要§3–4/Limitations/AppB，2+2+2=6，具体execution-search缺口深入。只采用cheap latency/expensive quality分层、短恢复proxy与runtime pattern成本；S25/XNNPACK/W4A8/4threads/1k–4k，SWA chunk/window及连续skip反侧、局部速度/质量反退保留。不授跨设备或生产收益，未核代码或复现。

- `SF-2026-ARXIV-2603-16590` — Daily `2026-03-19`补`03-18`自然日；[exact-v1](https://arxiv.org/html/2603.16590v1)必要§2–4/0.A5/B1–B2及直接反侧。2+2+2=6，MX group/affine/factor在线成本具体差额深入；只采用block-boundary可逆变换、共享/私有Kronecker和calibration条件，任务/配置反退与microxcaling模拟边界保留。不授统计独立、质量无损、原生kernel或生产加速；未核代码/复现。

- `SF-2026-ARXIV-2603-16105` — [ZipCal exact-v1](https://arxiv.org/html/2603.16105v1)必要§3/Algorithms1–2/Lemmas3.1–3.2、§4/Tables1–5/§5与AppA；词汇边际覆盖/多域候选选择只校准proposal，固定窗口复杂度、逐任务/混域反侧和curation-only费用近文，不授activation覆盖/语义配额、全局最优或服务加速；未核实现/复现。

- `SF-2026-ARXIV-2603-17435` — [ZipServ exact-v1](https://arxiv.org/html/2603.17435v1) §4.1/4.4/6–7，采用统一 lossless artifact 的 Prefill global 解压/GEMM 与 Decode fused-register 两路共存边界。2025-12-19 官方 artifact 先公开编码/fused 路线，不重复授首次；仅 arXiv 完整 paper 事件新增成立条件。小 shape/高 HBM 反侧、bit-exact 存储与运算及峰容量/全费边界保留；未核 repo 代码或复现。

- `SF-2026-ARXIV-2603-18636` — [SVOO exact-v1](https://arxiv.org/html/2603.18636v1) §3–5/Eqs2–7/Alg1/Tables1–2及B.1/B.3–5/B.7–8必要边界；仅离线layer-head预算与在线Q/K亲和性联合分组的有限接口。选择比例口径、少量校准/理论代理、跨步reuse、基线shape差异/质量反侧与全准备费用保留，不采无损、任意输入稳定或生产SLO；未核实现/复现。

- `SF-2026-ARXIV-2603-17917` — Daily2026-03-20补03-19；[exact-v1](https://arxiv.org/html/2603.17917v1)§II–V/T1–5、必要B/C。仅fixedassignment的centroid扰动/跨层联合验收边界；不采rank-only充分、SiLU/RMSNorm affine-gauge或统计唯一归因。内部/vLLM分母分开，磁盘压缩非resident/服务加速；未核代码或复现。

- `SF-2026-ARXIV-2603-17809` — Daily2026-03-20补03-19；[exact-v1](https://arxiv.org/html/2603.17809v1)§3–4/Eq1–7/T1–6、必要A/B。仅quantgap路径归因→tokenweightedCWE校准接口；baselinecompleteness、signed/zero-sumguard与method/B/T4口径不授精确recipe，SFTtoken/部分任务反退及全部制备/部署费用分开。未核repo或复现。

- [RVV/xDSL2603.17800 exact-v1](https://arxiv.org/html/2603.17800v1)：必要§4.1–4.3、§5.1–5.2/Table1与§6。只采用packed GEMM下memory/control/vector lowering分责及既有C工具链接入；保两实机单核FP32、microtile/library对照混杂、microkernel/全GEMM/BERT shape权限与全部费用，不授任意memref/指令兼容、混合精度、全模型服务加速或生产SLO。未核artifact/复现。<!-- source-family:SF-2026-ARXIV-2603-17800 -->

- [ProgramHypergraph2603.17627 exact-v1](https://arxiv.org/html/2603.17627v1)必要§1–4/§6及AppB；[v5](https://arxiv.org/html/2603.17627v5)仅Major revision受影响ordered ports/joint capacity、grade/support与Software边界。仅拟议联合操作身份和grade/support→layout分责，保原pairwise/grade/product/稀疏强桥纠正与实际实施/全費缺口，不采表达力独占、完整solver/lowering证明、端到端收益或物理/生产SLO。未核artifact/复现。<!-- source-family:SF-2026-ARXIV-2603-17627 -->

- [KANtize2603.17230 exact-v1](https://arxiv.org/html/2603.17230v1)：必要II/Eq1–11、III两tabulation接口与IV/TablesII–VII、V。仅共享basis表保系数GEMM与逐edge完整函数表的存储/散读取舍；保uniform条件、低bit质量反退、宽Conv完整表变慢、数组/预载/DMA/工艺综合与真实计时分账及全费用。不采Eq7精确BitOps倍率、普遍无损、单调频率或在线SLO；未核全部图形/代码或复现。<!-- source-family:SF-2026-ARXIV-2603-17230 -->

- SF-2026-ARXIV-2603-23198 exact-v1 §2.2–4.3/Eq1–4/Alg1–3/T1/§6与A.1文字/B.1–2.1；只采用tilepacking→gate模式fusion/训练hybrid数据流，overflow discard/flag/retry需另验commit恢复，非已核代码；保quality/0.5B训练/2B显存反侧和microbatch/全费/硬件边界，不采任意dense兼容或decodeSLO，未核实现/复现。

- [Expert Streaming exact-v1](https://arxiv.org/html/2603.27624v1)：§III–V/算法1–2及§VI-A–D；expert trajectory为当前token locality/idle资源的D2D路径，prediction只是兼容分支；Rules1–4、冷热配对及gating后整request延期，Rule5未在主实现。四MoE/WikiText2/C4、16～1024 tokens-per-iteration、2×2 testchip/RTL校准模拟，较大阵列为模拟；保细粒度/header、过多buffer slack/小token/低FFN反侧，不授线上SLO或普适加速，未核RTL/复现。

- [RSR-core exact-v1](https://arxiv.org/html/2603.27462v1)：§2–2.5/Table1；既有RSR聚合算法的CPU/CUDA布局与offline artifact接口、gather/metadata及共享activation调用。k/shape/device依赖与离散桶费用保留；Table1硬件/线程/BS/长度/重复未充分披露，不采headline倍数、production-ready或floatingpoint逐bit保证，未核repo/复现。

- [SCIN exact-v1](https://arxiv.org/html/2603.28239v1)：§2.2–3.5/4.1–4.5/6；五FPGA原型未实现INQ，BookSim2八加速器/四switch模拟用H200单GPUprofiler，不是八GPU线上实测。保memory ordering/completion、INT4质量反退和小message INQ增延，不授任意precision、生产SLO或wirebandwidth提升，未核RTL/复现。

- `SF-2026-ARXIV-2603-29913` — Daily `2026-04-02`补`04-01`；[SISA exact-v1](https://arxiv.org/html/2603.29913v1)必要§3–4，`2+2+2=6`，实际OS slab独立/融合与shape/bandwidth差额加深。只采用同PE池重组并行单元与本地buffer/累加责任；保接近满阵列EDP、ReDas更优区间、INT8/BF16不可混、工艺/library命名冲突和GEMM aggregation非Serving的反侧，不采绝对功耗/实芯或生产SLO。未核RTL/代码或复现实验。

- `SF-2026-ARXIV-2603-29535` — Daily `2026-04-02`补`04-01`；[QUAD exact-v1](https://arxiv.org/html/2603.29535v1)必要§3–5/Tables1–5，`2+2+2=6`，固定graph的跨adapter profile资格差额必要加深。仅采anchor profile/QuantSim teacher适配与逐adapter质量/资产分账；原dtype/affine公式冲突不授完整实现、W8A8反退与ROM非RAM近文。FID是FP32-vs-quant输出，10adapter6×估算/1.5s不作普适收益，不授任意chipset、新adapter免费或生产SLO；未核实现/复现。

- `SF-2026-ARXIV-2603-27439` — [Aging exact-v1 PDF](https://arxiv.org/pdf/2603.27439v1) IV/V必要物理机制与模拟边界；数字sum/carry等价非同stress/长期timing。GF22nm/Cadence/Spectre/OCEAN与50k MonteCarlo/有限mantissa故障投影，不是四年实芯或通用GPU率；保foundry/IP权限、真实input分布/guardband与全费，未核实体硬件/代码或复现。

- `SF-2026-ARXIV-2610-13679` — Daily2026-10-13；[Layout Algebra exact-v1](https://arxiv.org/html/2610.13679v1)§2–5/Thm1必要证明、§6–7/§9，2+2+2=6，kernel correctness具体缺口深入。只采typed index-space/broadcast只读与compose后restriction；Rocq不涵全部CuTe对应/部分restriction，有限测试不授compiledGPU提速、sliding overlap或race freedom。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2610-13474` — Daily2026-10-13；[CompileMask exact-v1](https://arxiv.org/html/2610.13474v1)§2–3/§4.1–4.4，2+2+2=6，bounded-interval结构编译与metadata端点生成具体gap深入。保fallback、forward/backward分责、native causal反侧与train/op人口；Blackwell exactSKU未披露，不继承operator峰值为完整训练或通用收益。root必要Source/实际owner/邻接及PRE独核通过，today_institutions已按窄锁写入，作者顺读正文/完整局部邻接与本注；root已实际读正文/完整局部邻接和本注非writer POST通过，六owner窄锁释放；不授DAY。未核代码、复现或生产SLO。

- `SF-2026-ARXIV-2603-29494` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29494v1)S2.2/3.1–3.2/Eq2–5/Alg1/S4/T1–2及限制，2+2+2=6，仅Pq64/minS/fused index/vector gather/重新softmax接口。A10080GB/InternVL3.5-8B17K/Qwen2.5VL7B26K、Wan14B76K/Hunyuan13B119K/720p50steps6%warm；保51.1<52.7、long59.4<59.9/LPIPS.330>.326、tile runningmax非global exact、三性能分母及precision/batch/concurrency/SLO/CI未披露，未核代码/复现。

- `SF-2025-ARXIV-2509-23809` — Daily2025-09-27补Sep26官方算法release；[精确v1](https://arxiv.org/html/2509.23809v1)§3.2/Eqs7–8、§4/Tables1–3与AppendixC为后续稿补证，2+1+2=5，具体QAT算子缺口深入。仅deadzone latent输入无关C/混合梯度与联合导出，非全STE消除/逐输入等价/一般收敛/零成本或TensorRT支持；保lambda/阈值选择、质量反退与CPU/质量人口分责，未核实现、复现或生产SLO。Source Feynman§28/具体PRE§29已通过，Carson按root本次唯一窄锁实际写入两段＋自身本注，并已顺读实际两段/完整局部邻接及本注；Feynman实际非writerPOST§30已通过，root已实际读回接纳POST并释放窄锁，不预签DAY。

- `SF-2026-ARXIV-2604-08971` — Apr14补Apr13，exact-v1§4.1–4.6/5/6.3–6.4/7，2+1+2=5具体结构产物gap深入；仅mask-conditioned observer/saliency→offline固定结构与consumer支持域，不采动态能耗controller/任意checkpoint免训练/exactSparseAttend。保task gates_apply=False、GQA mapping需合法后端/pairedFFN、L40训练三时序负载、checkpoint6.07→4.36非RAM/GPU24.50→24.32 vsPixel256.28→157.43、gate9.10/4.96/4.97%与全部费用，precision/batch/T/seed/总费/SLO有限披露不外推。reader必要Source有效，有限date/light与reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回；未核代码/复现。

- `SF-2026-ARXIV-2604-09512` — Apr14补Apr13，exact-v1II–IV与必要S2/S4–6，2+2+2=6具体hybridconsumer/物理费用资格深入；仅clipped MZM transfer/integration与trainedconsumer、格式×noise分责，不采exactSoftmax/全芯片或运行SLO。保10GBaud实测σ.098/.088高于GPT失效>.01、4bit ViT σ.02退步、124M/bf16/1024/b512/5k2.6Bt vsquant1.5k/noise2.5k、不融合不同budget与S2 noise式未闭；410/205ns是pipeline估算含信号链非外部GPU总费。reader必要Source/date有限层有效，reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回；未核实现/实芯全模型复现。

- `SF-2026-ARXIV-2604-11109` — Apr15补Apr14；[exact-v1](https://arxiv.org/html/2604.11109v1) IV–VI/VII–IX/X关键费用，2+2+2=6，应用snapshot+IR/源码外层×pass/launch内层replay gap深入。只所录state的bitwise/显式tolerance与最终additional instances，不采未知input等价、prompt重排语义不变或28.4%fullapp收益；常驻恢复/驻留与完整调优API/编译/最终回归全计费。root必要Source/date/actual owner/逐字PRE通过授本两段+本人注窄锁，作者已写并顺读完整邻接，root实际非writer完整邻接/本人注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-11659` — Apr15补Apr14；[exact-v1](https://arxiv.org/html/2604.11659v1) §3/Alg1–2/§4T1–2/4.4，2+2+2=6，publicsupport×CSR/CSC双密文packed计算gap深入。保结构泄漏/onehot、rotation-mask/scale费用、小随机矩阵且排除conversion/encoding/encryption、全零GPU反退及不同backend比较，不授完整Transformer/全noise安全/普遍加速。root必要Source/date/actual owner/逐字PRE通过授本两段+本人注窄锁，作者已写并顺读完整邻接，root实际非writer完整邻接/本人注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-09565` — Apr15补Apr14；[AEG exact-v1](https://arxiv.org/html/2604.09565v1) §3.2.1–3.2.7/3.4/4T1–3，2+2+2=6，symbolic control block→runtime地址/依赖/lifetime→privileged adapter实际gap深入。保cache/DMA completion与CRC非auth，少OS介入不数次数；ResNet/AIE不同tile人口与peroperation传输不外推LLM/同资源完整性能。root必要Source/date/actual owner/逐字PRE通过授两段+本末注窄锁；作者已写并顺读完整邻接/本注，root实际非writer完整邻接/本注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-09558` — Apr15补Apr14；[VTC exact-v1](https://arxiv.org/html/2604.09558v1) Def3/§4.2–4.4/5/§7.1–7.5，2+2+2=6，compiler跨movementop虚拟映射/物化策略实际gap深入。保kernelI/O需接入、合法映射/底层lifetime、profilegreedy非globalopt、TypeI非净费恒赢、decoder/block非fullserving/H100强制退步及compile/profiling费，不照allmovement免费recipe。root必要Source/date/actual owner/逐字PRE通过授两段+本注窄锁；作者已写并顺读完整邻接，root实际非writer完整邻接/本注POST通过；作者仅同步本注并最终实读回，窄锁释放。未核artifact/复现，不授DAY。

- SF-2026-ARXIV-2604-15272 — Daily2026-04-18补Apr17；[Prism exact-v1](https://arxiv.org/html/2604.15272v1) §2–7必要机制/约70axiom与无formal soundness/complete、A100 FP16五workload/两配置及总优化反侧。仅结构/mapping/parallelization分级提交与target profiling分账，不采全数值sound或全局最优；root必要Source R2、日期/实际owner/逐字PRE R4及实际两段/完整局部邻接/本注非writer POST R5通过；作者只同步本注并实际读回，窄lease已由root R6实际释放。未核代码或复现，不授DAY。

- SF-2026-ARXIV-2604-15180 — Daily2026-04-18补Apr17；[AdaSplash-2 exact-v1](https://arxiv.org/html/2604.15180v1) §3/Eq6–11、4.1–4.3/T1–3及B1/C5/D必要层，2+2+2=6。entmax histroot/refine/mask与backward复用区别于TopK selector；strict<h/两根unitinterval强界的singleton反例独立隔离，保计数容量、多pass、forward低稀疏/RoPE反退与materialized inference，不授exactsoftmax/全数值安全或servingSLO。root必要Source/date/gap及A22逐字PRE通过，作者按窄lease保存正文/本人注并顺读完整邻接，root实际正文/完整邻接/本注POST已通过，指定窄锁释放；未核artifact/复现。

- `SF-2026-ARXIV-2604-16113` — Daily2026-04-21补Apr20；[exact-v1](https://arxiv.org/html/2604.16113v1) III–V/Alg1/Eqs1–5/TablesII–V必要层，2+1+2=5，稀疏Po2多factor与时间复用executionplan差额深入。保搜索标签数据/RTL综合非实板/energy反退与全费，不授无数据无损/普遍节能或SLO。fresh必要Source/root A23实际owner与逐字PRE通过并授窄lease，作者仅两段与本人注保存；fresh非writer实际完整正文/邻接/本人注actualPOST通过，root接纳指定窄lease释放；作者仅行政同步，不授DAY，未核artifact/复现。

- `SF-2026-ARXIV-2604-17364` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17364v1) §2–6/EqSatL/Eq1/T2/6.2–6.3必要，2+2+2=6，离线DSL策略artifact/在线egraph分责的具体gap深入。给定axiom下proof非任意策略soundness，risk heuristic非资源界；31.8min/53请求与2.21×优化器时间/预测cost非GPU执行，heldout/NoPartitioner及小case原full胜反侧保报告。fresh实际必要Source有效，root逐字PRE/指定位置通过并授窄lease，作者已写并顺读完整邻接；root实际非writer正文/完整邻接/本人注POST通过，lease释放，作者仅行政同步并实读回；不授代码/复现或DAY。

- `SF-2026-ARXIV-2604-17371` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.17371v1) III–VI/Eq1–14/TI–II/codec/guide/Limit，2+1+2=5，symmetry tying→orbit codec及共同误差条件具体gap深入。DoF同rep误差不享独立σ²/n，Eq4全Frobenius与sameNNZ/COO索引预算不混，CIFAR质量反退/模拟AWGN无ARQ与费用保报告；不授普遍去噪/剪枝支配/实芯片部署。root实际必要Source/逐字PRE及卷积kernel措辞通过并授窄lease，作者已写并顺读完整邻接；root实际非writer正文/完整邻接/本人注POST通过，lease释放，作者仅行政同步并实读回；不授代码复现或DAY。

- `SF-2026-ARXIV-2604-17692` — Daily2026-04-22补Apr21；[AccelCIM exact-v1](https://arxiv.org/html/2604.17692v1) §2–4/III映射周期/IV PPA与LLM必要层，2+2+2=6。采用容量不足下dataflow/写占用/overlap与postlayout排名分责，不授macrocycles为E2E、percore为全系统功耗或模拟为实芯片；能效反退与buffer/filldrain/搬运全费近文。fresh实际必要Source有效，root actual owner/A47逐字PRE通过并授窄lease，作者写入并顺读邻接；root实际非writer正文/完整两侧邻接/本人注POST已通过，窄lease释放，作者仅行政同步并实际读回，不授复现或DAY。

- `SF-2026-ARXIV-2604-17709` — Daily2026-04-22补Apr21；[DeInfer exact-v1](https://arxiv.org/html/2604.17709v1) §2/4/5.1–5.6/T3–6必要，2+2+2=6。采用factorized TP collective位置与低rankKV重构/Graph联合executionplan，dense非MoE、压缩quality非runtime逐bit；MHA/NVLink反侧/规划重构全部费用近文，不授通用83%TTFT或SLO。root实际必要Source/actual owner及A47逐字PRE通过并授窄lease，作者按批准位置写入并顺读邻接；root实际非writer正文/完整两侧邻接/本人注POST已通过，窄lease释放，作者仅行政同步并实际读回，不授实现复现或DAY。

- `SF-2026-ARXIV-2604-17834` — Daily2026-04-22补Apr21；[AsyncSparse exact-v1](https://arxiv.org/html/2604.17834v1) II-C/III-A–F/IV/V必要，2+2+2=6。采用BCSR连续搬运与WCSR gather导致async计划不能照搬的格式资格；completion再复用/失败launch人口/relaxedaccuracyprefill与全费近文，不授exact全model或SLO。fresh实际必要Source及root actual owner/A54单段逐字PRE通过并授窄lease，作者已写并顺读完整邻接；root实际非writer新单段/完整两侧/本人注POST通过，窄lease释放；作者仅行政同步本注并实际读回，未复现或DAY。

- `SF-2026-ARXIV-2604-18117` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18117v1)必要Source/fresh实际层与本日SUP有效，原分6不改，具体差额必要深入。仅采用上述受限接口，保直接反侧与完整费用，不授整体质量、真实bytes相等、训练加速或一般最优；未核实现/复现。root实际owner/逐字PRE通过授本窄lease，作者已实际写入并顺读完整邻接；root实际非writer新段/完整前后/本人注POST通过，窄lease释放；作者仅行政同步并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-18556` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18556v1)fresh必要Source与root互斥actual owner/PRE有效，原分6，具体接口差额必要深入。只采用上述限定机制，保近文反侧/全费与原回退，不授普遍质量、分布等价、安全或SLO。root逐字PRE通过授本窄lease；作者实际保存并顺读完整邻接，root实际非writer新单段/完整前后/本人注POST通过，窄lease释放；作者仅行政同步并实际读回，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-18348` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18348v1)必要Source与本日SUP有效，2+2+2=6，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-22297` — Daily2026-04-28补Apr27；2+1+2=5，v1§IV～VI/VII-A～D，v2仅作者拼写；partial replacement与liveness具体差额深入，spill/restore和non-mmul余部/ILP/编译全部费保留，不授浮点bitexact、LLM/任意GPU优胜或能耗。reader必要Source/date/actual owner/逐字PRE通过，root授本两段+本人注窄lease，reader非writer实际正文/完整两侧/本人注POST通过，root接纳释放窄lease；作者仅行政同步本注并实际读回；不授DAY，未核artifact/复现。

- `SF-2026-ARXIV-2604-22034` — Daily2026-04-28补Apr27；2+1+2=5，R28.33 actual§2.4/3～6/date；预计算/在线评价/span参数化分责，Eq25/26缺项与Alg1索引冲突不授recipe；buffers全费、gridcopy非函数保持、GT710/T4与5fold/90:10/CIFAR人口冲突隔离，未核代码复现。 reader actual owner/逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接；reader R28.47实际非writer POST通过，root接纳并释放指定窄lease，仅行政同步本人注。

- `SF-2025-ARXIV-2504-21538` — Boyle，Daily2025-05-02补May1；[Coyote exact-v1](https://arxiv.org/html/2504.21538v1)必要§2.2/3/4/5.1–7.3/9.7/10，2+2+2=6，root§16–17受限Source/分数通过。只采模型compiler/IP与shell/host-stream consumer分责，保U55C250MHz小网络/未优化基线与控制语言混杂、MMU/credits非安全全证及全费；未核实现/图像/全microbench或复现。root§18具体owner/逐字PRE与指定窄位许可通过；已实际写入并self-read；root§19非writer实际完整新增/两侧/本人注POST通过，接纳并释放指定窄位；仅同步已发生事实，不授DAY。

- `SF-2026-ARXIV-2605-00649` — Daily2026-05-05补May04；[RCO exact-v1](https://arxiv.org/html/2605.00649v1)§2–4/6/A.6/A.8/C.7，2+2+2=6，具体预算差额深入。只采内部可行线性成本流形与离散DP分责，保STE bias/等式浪费/非线性成本及全费，不采MoE冲突归因/Serving性能。root必要Source/具体owner/修后逐字PRE通过；作者实际保存/读回，root C2非writer实际完整正文/两侧/本人注POST通过并释放窄位；作者仅行政同步既成事实并读回，不授DAY；未核代码/复现。

- `SF-2026-ARXIV-2605-01627` — Daily2026-05-06补May05；[BSI exact-v1](https://arxiv.org/html/2605.01627v1) §3.1–3.2/Alg1/§4/A2/B1–2/C1必要；2+1+2=5。只采用删basis的局部loss增量排序与有费Hessian-diagonal估计，保Taylor交互/候选池/扰动数值及前后微调pipeline，不授全局最优、通用epsilon配方、无恢复压缩或runtime加速。root实际必要Source/具体owner/A4 PRE通过，授MOONSHOT后与AA-SVD前指定单段及本注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码或复现。

- `SF-2025-ARXIV-2506-23025` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23025v1)§2–4/B1/D3/E/F/G必要层由Newton57实际读，作者直接复用，2+2+2=6。只采pack/layout/scale与CPU/GPU解码consumer分责，不采scaling law、GPU1.6-bit原生算术、405B完整常驻/不同GPU数的独立因果或普遍净收益。保完整QAT/转换/非量化算子费用，未看图/核kernel/复现；版本绑定与失败回退为项目推断。Newton§80已实际完成本新增全文、完整两侧及本人注的非writer POST，通过即生效并释放指定单段；未作整日DAY。

- Daily2026-05-09补May08：2605.06057v1 III-B/C、IV setup/e2e/numerical；6分，只采用LCMA group-local输入复用/就地CombineH与shape-cost分支。cost单位须一致，A/B仍可物化、离线CombineB计费；effective FLOPS非物理超峰，未授跨SM顺序安全/逐bit/质量/收敛等价。未核实现或复现；唯一INFER-TENSORRT-LLM。

- Daily2026-05-09补May08：2605.06082v1 III-A/IV/V，5分具体格式/执行差额深入；只采PoT码宽-v-intermediate PE宽与scale/bias重新编码合同，保prepare全权重DMA容量/CPUfallback、synthetic Transformer未获CNN质量与idle-subtracted energy边界。未核代码或复现；唯一INFER-TENSORRT-LLM。

- `SF-2025-ARXIV-2507-01299` — Noether，Daily2025-07-04补Jul3；[exact-v1](https://arxiv.org/html/2507.01299v1)§3–5/Tables1–6/必要A与B、Table19，2+1+2=5，逐token旋转坐标预算与residual/选列执行小gap深入。106本人及Ohm139必要Source复用；不采一般Gaussian/最优误差保证、未闭shape/alpha完整recipe或任意Norm可交换。保质量/零稀疏反退、速度错格与校准/adapter/完整生成费，未看图像/核Triton/权重或复现。Ohm139必要Source/146正式采用与逐字PRE通过，root已协调本精确一自然段/独立marker/本人注；已实际保存，Ohm153一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root协调授权本精确位已生效释放，不授DAY。

- `SF-2026-ARXIV-2605-13810` — Daily2026-05-15补May14；[exact-v1](https://arxiv.org/html/2605.13810v1) §1.1/2/3/A.3/4必要域，2+1+3=6；仅采单HD与dither/codebook共同改变的条件分支，保Alg1偏差与Alg5无偏区别、高rate/单位向量期望界、residual额外bits及全费；不授常用低bit模型质量、代码复现或Serving加速。

- `SF-2025-ARXIV-2507-07044` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.07044v1)III–V/Eq2–3/TablesI–IV必要，2+1+2=5。仅采配置operand的就绪/结合顺序/物化接口，保softmax边界、宽中间/数值与光电全费、mask迁移反退及器件/仿真/质量分层；不采全buffer消失、独立patch普律、A100倍数或无损。未看波形/图像素、核私有simulator/代码或复现；plan验收/回退为项目推导，Newton125必要Source/current实际层有效复用，本文逐字PRE已Newton127通过，root已协调本指定单段/独立marker/本人注；已按批准稿真实保存，作者已实际完整顺读新增/完整直接两侧/本人注，限定cached/unstaged两层diff-check通过；Newton129已一次实际完整新增/完整直接两侧/本人注非writer POST通过，本指定窄位立即生效释放；仅同步既成事实，不代整日DAY。
- `SF-2026-ARXIV-2605-15572` — Daily2026-05-19补May18；exact-v1 §2–6/T1/A T2/C1–4/D1–3，A55.1/R118复用，2+1+2=5。只连续peak/局部ratio与校准人口分责；保24+3/代表层非global、四模型重抽非input上界、低M低SQNR/clip反退与观察非因果，全费/完整部署未核，不授代码、复现或端到端量化收益。

- `SF-2025-ARXIV-2509-03850` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03850v1)作者33/Newton52实际§3–6/Eq1–6/T1–8及图注，2+1+2=5。仅固定teacher类条件多样性/标签prototype偏移筛augmentation→低bit训练consumer；保Eq6与Z未闭、70.20<70.62/所选非全最佳、teacher与CE混杂/全费，不授通用低bit或Serving收益。未看像素、核代码/全被引实现或复现；作者当前完整owner两侧已读，Newton57逐字PRE通过，root已协调本精确位；本批准单段/独立marker/本人注已实际保存，Newton67一次真实非writer完整新增/完整直接两侧/本人注POST通过，本指定窄位即时生效释放；不预整日DAY。

- `SF-2026-ARXIV-2605-19269` — May21补May20对旧归因的局部纠正；[精确v1§3–5/C.2](https://arxiv.org/html/2605.19269v1)与必要反侧已核，只改两既有段，区分tile-local/aux-reduction、kernel/block与完整模型E2E、实数重排/浮点及受监督LLM author。原归属/评分保持，不另计I；root必要Source/PRE通过，作者实际保存并完整自读；root R12真实非writer完整新增/两侧/本人注POST通过、生效释放，仅同步既成事实。未核代码或复现。

- `SF-2026-ARXIV-2610-05265` — Daily2026-10-07（Oct6自然日）；exact-v1 §2–4、B/C.3–C.5/D必要域，2+2+2=6，深度排名反转及 packed 路径数值约束深入。仅采固定目标深度完整评价与窗口渐进分配；保有限池/估计误差假设、W4A4反退、候选/校准全费及 kernel 数值不一致，不采等预算 serving 加速、通用最优或代码复现。root 实际必要 Source/日期/owner/逐字 PRE 通过后授权两段及本人注，作者已保存并自读；非作者实际 POST 另由 root 记录。

- `SF-2026-ARXIV-2610-06260` — Daily2026-10-07 Oct6；exact-v1 §3–7/T1–2/A必要；native均值分离/残差量化与compute-precision rank1补回，保W4A2 clip共因、2bit仅模拟、基线来源/小样本质量边界与全部分支费用，2+2+2=6。未核artifact/复现；oct11_missing必要Source/date/具体owner及逐字PRE通过，root窄写授权，作者已实际保存并自读；实际非作者POST另记，不预整日验收。

- `SF-2026-ARXIV-2610-04808` — Alkaid，Daily2026-10-07 Oct6；[exact-v1](https://arxiv.org/html/2610.04808v1) §III/IV/TablesIII–VI必要证据，2+2+2=6。仅静态固定点算术IR/位宽与同结构白盒估价；保显式量化/溢出与post-routing失配边界，不授动态LLM服务。未核代码、未复现FPGA；oct18_missing实际Source/date/owner/逐字PRE通过，依root单writer窄授权保存；实际非作者POST另记。

- `SF-2026-ARXIV-2610-04490` — Daily2026-10-07，Oct6自然日；[exact-v1](https://arxiv.org/html/2610.04490v1)balanced soft fit/hard encoding及下降条件，2+1+2=5，具体差额深入。正温度精确软目标不授hard下降，有限Sinkhorn/massfloor、任务反退/完整存储费用近文；root R7必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-04403` — Daily2026-10-07，Oct6自然日；[exact-v1](https://arxiv.org/html/2610.04403v1)词面/定义配对及judge、baseline精度/非单调反侧，2+1+2=5。限429英文稀有词、27artifact/13family受限评价，非全部语义删除或通用安全bits；root R7必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-05123` — [exact-v1](https://arxiv.org/html/2610.05123v1)，Daily2026-10-07/Oct6，2+2+2=6；§3–8标准weight/小operand/NUMA交错页必要层，保8–32K无GPU调度反退及配置不可拼接/全费。reader1必要Source/date/owner通过，literal PRE/实际POST另记，未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-04473` — [exact-v1](https://arxiv.org/html/2610.04473v1)，Daily2026-10-07/Oct6窗，2+2+2=6。matched-mean层分配/成本筛与proxy、heldout分责；保FullKV反侧、MoE约束及局部TPOT/配置ND，reader2 R2-4必要Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-05329` — [exact-v1](https://arxiv.org/html/2610.05329v1)，Daily2026-10-07/Oct6，2+2+2=6；§3–5/A1/A5/C1必要层，lag/noise×bitwidth接口；保simplifiedGPTQ/no-clip等假设、W2/W4反转及checkpoint/重校准全费。reader1必要Source/date/owner通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-06026` — [exact-v1](https://arxiv.org/html/2610.06026v1)，Daily2026-10-07/Oct6，2+1+2=5；§2–3/主对照/推理反侧，SVD component0bit/固定预算/rounding-STE与多GEMM长度开销。root R10必要Source/date通过，literal PRE/实际POST另记，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-05977` — [exact-v1](https://arxiv.org/html/2610.05977v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2.1/3–5/T1–5共享metadata/bitplanes/side records及padding、guard反侧；root R10必要Source/date通过，literal PRE/实际POST另记，未核实现/复现。

- `SF-2026-ARXIV-2610-04277` — [exact-v1](https://arxiv.org/html/2610.04277v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§3–7必要布局/同步/主对照与消息、GQA反侧；root R10必要Source/date通过，literal PRE/实际POST另记，未核代码/复现。

- `SF-2026-ARXIV-2610-05683` — [exact-v1](https://arxiv.org/html/2610.05683v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§2–6/T1–4，delay/finitebridge/real-spec与race、数值反侧；root R10必要Source/date通过，literal PRE/实际POST另记，未核实现/复现。
- `SF-2026-ARXIV-2610-04313` — [exact-v1](https://arxiv.org/html/2610.04313v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§3–5/7固定grid自分工、matched list/read消融与低负载/常驻KV反侧；reader1必要Source/date/owner及literal PRE/实际POST另记，未核代码或复现。

- `SF-2025-ARXIV-2509-06836` — Darwin继任Godel，Daily2025-09-10补Sep9；[COMPACT exact-v1](https://arxiv.org/html/2509.06836v1) §3.1–3.4/Eq1–5/Alg1、§4–5/T2–6与A.2–A.4必要域，2+2+2=6。仅词表支持条件化的通道校准与共同物理artifact；保旧位置mask非重分词、坐标口径/高ID假设未验、任务反退/恢复预算及全部费用，不授全backend、无损或SLO。未核代码/tokenizer实现、图像像素或复现；Bacon§5受限Source/正式评分/具体Ch49窄gap与§6逐字PRE已通过，root2026-10-20新授本单段/独立marker/本人注精确窄位；作者已真实保存，Bacon§9一次非writer实际完整新增/完整两侧/本人注POST通过，本精确位生效释放，不等root第三遍，不授日级。

- `SF-2026-ARXIV-2605-25203` — Daily2026-05-27补May26，exact-v1§2/3.4–3.5/4/5必要域与root R37有限独核复用，2+2+2=6；whole-consumer坐标/Norm-RoPE边界gap深入。保量化前等价≠低比特质量、合成test非全模型、W4反侧与Boolean theory不迁移，全校准/在线费近文；未核代码/复现。root授原诊断后/QK分支前单段＋本人注，作者实际保存/读回，root已实际完整新增/完整直接两侧/本人注POST通过，指定窄位生效并释放；仅同步既成状态，不预日级验收。

- `SF-2026-ARXIV-2605-25344` — Daily2026-05-27补May26，exact-v1 Methods/Results与root R37有限独核，2+2+2=6；native tensoroperator执行分支gap深入。保3000恢复/深度顺序定义、MMLU非全能力、H200<24GB非小卡实跑/FLOPs非吞吐与全费，未采用后v2语义；未核代码/复现。root授结构codec后/结构稀疏前单段＋本人注，作者实际保存/读回，root已实际完整新增/完整直接两侧/本人注POST通过，指定窄位生效并释放；仅同步既成状态，不预日级验收。

- `SF-2025-ARXIV-2509-05451` — Daily `2025-09-10`；Darwin继任Godel，Bacon148首必要稿/作者110一次非准备者核。exact-v1 §2–5/式1–14/T1–8必要域，原2+2+2=6；只采用时间归约/连续输出与DMA reuse、broadcast跨度的联合映射。保数值/容量和原成本式未闭、真实片上与模拟HBM分层、十query均值/局部检索能效非整机及全部成本退路，不采通用加速。未核图像/商业实现源码、GVML/GDL或实机复现，不预POST/DAY。
- `SF-2026-ARXIV-2610-26991` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.26991v1)III–V/Eq1–10/Alg1及关键对照，2+2+2=6。采用时间负载分组与single-read helper数据流的条件耦合，保离线求解/画像、在线迁移、小expert反侧与phase排他成本；Ramulator/BookSim、7nm RTL综合与GPU子项profile不授实芯或SLO。作者E4/reader R42必要Source/具体owner/PRE通过；实际POST另见当日REVIEW，未核RTL或复现。

- `SF-2025-ARXIV-2509-06402` — Darwin，Daily2025-09-10补Sep9；exact-v1 II-B–D、III/Alg1–2/Eq1–3、IV–VI/TIII–VIII、IX-A/C/D必要域，2+1+2=5。仅LLM语义候选/动态属性连接恢复与量化功能近似分责，保单输入非可辨识、人工纠错/受支持CV范围与全费，不授原checkpoint身份/完整反编译recipe/全LLM或效率安全；未核图像像素/实现/实际binary或复现。

- `SF-2025-ARXIV-2509-09774` — Daily2025-09-16补Sep15BJT；Carson，[exact-v1](https://arxiv.org/html/2509.09774v1) §III/IV、TableI/Eq11–12及直接反侧，2+1+2=5。仅共同原语→组合kernel的分层差异定位；保U280/Vivado2024.1/Chisel6、chosen算法/pragma/target-clock混杂、QR最小配置及全搜索/物理实现费用，不采普遍工具排序、时序搜索收敛、GPU或完整LLM服务加速，未核RTL/复现。Zeno19必要Source/正式5/唯一owner/逐字PRE通过，root本轮fresh授完整图优化第一性原理段后/完整operation-profile段前原一段、独立marker及本注；作者已实际保存，Zeno21唯一完整nonwriter POST已通过，I1生效/位释放；仅同步既成事实，不第三Source/书段或授日级。

- `SF-2025-ARXIV-2509-10372` — Carson，Daily2025-09-16补Sep15BJT；Zeno143首必要包，本人REPAIR87一次实际采用exact-v1 §3–6/表2–4及notice，2+2+2=6/唯一Ch49。只既定整数位片的重复列归并/partial-sum重建与编码布局，不授FP无损/全图integer-only；BGPP近似KV单独限权。保m/稀疏与重建/codec全费、标准0loss与表反侧、16/20clusters及148模拟器对A100预算/计时边界，不授流片、净倍率或生产SLO。未核像素/RTL/仿真器或复现；Zeno158逐字纯PRE通过，root本轮fresh仅授原三项；本人已真实保存，Zeno168唯一actual完整nonwriter POST通过，实际I20生效/窄位释放；仅同步既成事实，不第三Source/书段或授DAY。

- `SF-2026-ARXIV-2606-00365` — Daily2026-06-03补Jun02，exact-v1 §3–5/Eq1–3/Alg1/T1–2，正式2+2+2=6；只采dense低位+sparse高位表示/consumer和bitmap break-even，分解等价与有损clip分开。保signed/LSB范围未补配方、isoarea/isoMAC不同、7nm综合/成本模型排DRAM、T2质量损伤、两pass与全费；未核像素/RTL/代码或复现，不授原生GPU支持及完整SLO。R162首次必要/actual owner与逐字PRE通过；root已实际窄保存；R164实际POST发现落位错误，仅搬原literal到metadata后/StagQ前，R165修后唯一actualPOST通过，指定位I生效。

- `SF-2026-ARXIV-2606-16332` — Daily2026-06-16旧retained链恢复（Jun17补查发现）；原3+3+3=9保留，exact-v1 §3–5/7必要域，CPU内多computeceil/共享BW与tile/pipeline/producer-packedKV具体差额深入。保小batch/MoE反侧、GPU对照、默认CPU/未全commit精度合同与启发式/全费，不授普胜、全局最优或SLO；未核图像素/代码或复现。root§9必要/逐字PRE及§10真实POST通过，旧owner恢复由Jun16复用，本日不重计，不预签DAY。

- `SF-2026-ARXIV-2606-16131` — Daily2026-06-17补Jun16；exact-v1 §3–4/Eq6–20/T1–4及AppA–E/H/I必要域，2+1+2=5，attention Value对称移位副本/同格式预算与calibration边际分责具体差额深入。保有限clip不承无条件scalar界、相关非独立、4/6及4/8反退、W8A8真CPU与其他位宽分离/全费；未核像素/代码或复现，不授普胜、无损或服务加速。root必要/actualowner/PRE及真实SAVE后POST分记本日独核，不预DAY。

- `SF-2026-ARXIV-2606-15161` — Daily2026-06-17补Jun16；root§43唯一首次必要§3–5复用，原2+1+2=5，仅扰动量级/后续层传播与baseprofile预算修正差额。保相对分母/cos非语义、非线性未独占归因、不等宽预算、部分质量反退与全费，不授manifold/所有架构吸收或kernel/SLO；未核实现/复现。root§48实际必要/actualowner/逐字PRE通过并窄授；作者已真实SAVE，root§49已唯一实际完整POST通过，本指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-01795` — Hilbert，Daily2025-10-04补Oct03BJT；[Nav-EE exact-v1](https://arxiv.org/html/2510.01795v1)III–V/式1–2/Alg1/TI–IV必要，2+2+2=6。仅外部navigation场景选择离线task出口；保训练均值非逐帧保证、minlayer需lat单调、固定fraction对照/先验归因未隔离、TII与实车不同计时及TIV无质量/安全、完整校准与运行费。未核图像素/code/实车复现，不授heldout无损、已实现fallback、普遍SLO或安全；整体PRE/真实SAVE/selfread/唯一POST只以本日canonical实际层为准，不由本注预签。

- `SF-2025-ARXIV-2510-07782` — Aquinas，Daily2025-10-11补Oct10；Godel R77 exact-v1 §2–4/式1–10/Algo1/T1–4首次必要完整消费，181152B原件。2+2+2=6，仅固定保留列后输出空间正交补偿/折入WK差额深入；保reflection许可、剪后几何非原语义/缩放改变范数、启发式与局部最优、直接质量反退及全费，不采全网无损/通用最优或净速。未核外部代码/全曲线像素或复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-08464` — Aquinas，Daily2025-10-11补Oct10；exact-v1官方PDF §3–6/式1–5/T1–4/A/B/C T5–8/D必要，真实web提取保存，native PDF HTTP200/exit28/818628B仍partial。2+2+2=6，仅固定pruned主体后dense-gap SVD加性旁路与有效算子稀疏资格差额深入；保chunk1/校准人口、质量与违规反侧、局部代理/安全及全费，不采通用恢复/实测净速能耗或物理安全。未核全像素/外部代码/kernel/运行复现；整体PRE/真实SAVE/完整自读/solePOST只本日canonical后到真实层。

- `SF-2025-ARXIV-2510-08726` — Daily2025-10-14补Oct13，exact-v1必要§2–8/算法1–2/表1–4、AppD/F1由Planck R5首次读，writer复用；2+2+3=7。仅tag-update修复与rolling/splitK状态/同步分责，保浮点、Window/手写A100反侧、128测量与全编译费用；未核实现/图曲线像素或复现。整体PRE由Planck R8通过；实际SAVE/selfread与非writer POST按本日canonical真实发生层记录，不由本注预签。

- `SF-2025-ARXIV-2510-08757` — Daily2025-10-14补Oct13，exact-v1§2–5/A2/A5必要域，2+1+3=6；RR精确目标与GN/Fisher/stopgrad近似分责深入。保最优值非全极小点/收敛、lambda搜索、FP32模拟weight-only与全部费用；未核实现/复现，整体PRE由Planck R9通过，实际SAVE/完整自读与非writer POST只按本日canonical真实发生层记录，不由本注预签。

- `SF-2025-ARXIV-2510-09332` — Daily2025-10-14补Oct13；Planck R22首次必要exact-v1§3/4.1–4.2/T1–2/Limitation/AppC/E/F/I，2+1+2=5，position schedule与prefill-fixed pattern具体gap深入。保Fisher代理/20%平均活动量非resident bytes、无PLRD-only、原模型质量反退、batch512与8GB-offload batch1分责、SKU/precision未披露及全费。未核实现/图全部像素或复现；整体PRE/SAVE/fullselfread/POST仅本日canonical真实层。

- `SF-2026-ARXIV-2606-18492` — exact-v1 §2–5/Eq2–13必要域，2+1+2=5深入；仅理想code/softmax检索与单cell/完整readout成熟度分责，保容量/串扰/未造modulation及read费排除，不采免费指数容量、完整光学attention或LLM实测，未核code/复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-17781` — Daily2026-06-18补Jun17；精确17781v1，消费sole§92首次必要II–IV/Alg1–2/TI–II。仅shared nonlinear原语/双遍工作集与数值/服务分验；LN平方伪码冲突及TI面积效率常见单位复算十倍差不采用，FP16→SmoothQuant+PWL非PWL单因。28nm/2GHz/L8/INT8属作者综合设置，未核RTL/实硅/复现，原5不变；sole§95完整PRE通过，实际保存/自读/solePOST只按canonical真实层。

- SF-2025-ARXIV-2510-17505 — Socrates，Daily2025-10-22补Oct21；exact-v1 §3–7必要，2+2+2=6，仅sparse metadata→indirect dense gather/einsum/scatter及compiler/AD消费者差额。保GroupCOO/受支持域、重复索引/归约与梯度、转换/14.8s编译/.55ms转换/.47ms局部kernel分账，不采任意格式/E2E或LoC即免费，未核实现/复现。整体PRE/SAVE/完整自读/sole actualPOST只同日canonical实际层。

- SF-2025-ARXIV-2510-17189 — Socrates，Daily2025-10-22补Oct21；Tesla R15 exact-v1 III-B/C、IV/V/TablesI–III必要与R49差额复用；log2中间表示→近似算术/buffer共同适配深入。保分布/数值条件、RTL/28nm综合和PrimeTime估功非实硅、DeiT/Swin/BERT非LLM serving、局部质量反退与全费；未核code/复现，整体PRE/真实SAVE/完整自读/solePOST依本日canonical实际层。

- `SF-2026-ARXIV-2606-18114` — Daily2026-06-18补Jun17；exact18114v1，消费sole§127必要3–9/T1–14/A1–6。仅CPT-QAT scale/zero与projection-v-SSM/state/导出分责，非任意f不可能/TV独立或zero→absmean代数保证。Mamba2-1.3B/g128/85.7%projection/FP16保留、~102M/单H1004h与teacher继承费；PPL/7task反退、模拟驻留5322>2599/peak6932>2932、3.61x非实runtime保留；未核kernel/code/复现，原5不变，sole§131完整PRE通过，实际SAVE/selfread，待sole实际POST。

- `SF-2026-ARXIV-2606-20195` — Jun20补Jun19；复用canonical§129/B1 exact-v1 §4.1–4.2、§5.1–5.3/Fig1–3/Table1首次必要。2+1+2=5，仅half2线程/地址配对与随机草图舍入成本差额；H100/n1024/ζ4/有限ratio、sketch FP16与QR FP32，保coherence碰撞、FlashSketch残差亦好与无counter/代码复现。DC当前H200/新标题/1.91×与误差理论非v1不采用。另核[NVIDIA CUDA Math API 12.0 half2 atomicAdd](https://docs.nvidia.com/cuda/archive/12.0.0/cuda-math-api/group__CUDA__MATH____HALF2__ARITHMETIC.html)：只保证两个half各自原子，整组不保证单32-bit原子访问；不从论文single-transaction宣传授pair原子性。未核实现、训练或服务SLO；root§132完整稿PRE及本窄位授权后真实保存，独立POST仅以后到实际记录生效。

- `SF-2025-ARXIV-2510-21081`：Daily2025-10-28补Oct27；消费sole R37 exact-v1§3–5.5必要与R39 actual profile gap，2+2+2=6，kernel/dispatch与fine-grained SVM条件深入。保四Android/OpenCL受限实现、busywait功耗、风扇/affinity/cooldown、离线profile全费与e2e反侧；不采旧MACE不同基线headline，不授TensorRT已有实现/LLM decode/SLO。未核代码或复现；PRE/SAVE/自读/solePOST只本日actual。

- `SF-2025-ARXIV-2510-25602`：Daily2025-10-31补Oct30；exact-v1 §2–6/§9必要假设/§10/§11.1–2，3+2+3=8。仅实际dtype/舍入/对称端点与range资格；联合format/transform既有覆盖，不重写。保top25-KL/小训练人口与反退、近似Gaussian模型、计数/Alg1不一致和硬件排除项，全费近文；未核代码/复现。Harvey R11必要/R14完整PRE有效，root限定单段及本人注ownership通过；实际SAVE/完整自读/POST以本日canonical后到实际层为准。


- `SF-2026-ARXIV-2610-33625` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33625v1) §2–5/E1–2/F采用域首次独立必要/准入2+2+2=6/date通过，author仅§4/actualowner核拟采。只latentvalue-v-poskeyscore局部rolemetric与RMSNorm/RoPE后basis补偿；固定S/忽contentkey/去offdiagonal、poskeypre-softmax代理与nonlinear吸收限制保，不采Theorem4.1无条件单调/全局最优。Role诊断主要GLM4.7单calib/一层128basis相关非所有MLA因果，均值掩GPQA/AIME退；RULER边四层加bit后2.66BPE仍128K79.13<87.22/64K90.69<96.97，LongBench非BF16无损。128×64KRedPajama校准/全部拟合付费，2.47/2.50BPE排BF16openpage/sawtooth非固定滑窗；2H20TP2batch1/512prompt、单H20单层64page/2Ktransform微测、8并发质量不同，不外推SLO。未核代码/复现；root授SnapMLA后两段/note，真实SAVE/POST以后到记录为准。

- `SF-2026-ARXIV-2610-33404` — Daily2026-10-28；[exact-v1](https://arxiv.org/html/2610.33404v1) 首次必要3.1–4.2/5/5.1/6.1–6.5/8–9由sole独核，2+2+2=6，仅residency×execution与实测combinedschedule/tracecache。作者只4.1–2采用域与profile07985→mobile21081完整肩/Ch48/50及Ch56feedback交接，不第三Methods。八cache+layerpartition第九实装测、crosslayer仅分类；trace每layer最多1novel prefetch/假定及时，actual-v-pred错误保但不验真实异步/改router数值。Batch1/全部selectedexpert与storedprecision非bitwise/质量证，hostRAM须fit无disk，不外推prefill/batchn。Same trace/state/cache/costselectedassignment vsisolatedmax baseline支持schedule测量，不授所有rank：A100Qwen3 MAPE29.52%，5090Qwen3 COPEtop3 30/45<atomic45/45、rho.964<.986；nearwinner1.02×无CI非可靠静态胜者。A100 MPS/VRAMcap非其他GPU仿真、5090reserve非SM/PCIe/hostBW真争用。5prompts×5freshprocess限该人口，predictor按prompt分val、popularity不取eval。T6 combined25.9–43.5min caption为exhaustive×25%投影而正文称exhaustive同值，冲突不采为校准真实墙钟；47%/74%工程省排sharedplumbing/diagnostics，不授全费。Profilewarmup/timing细节ND，不发布唯一recipe。DOIregistered27 04:03:01Z/title/findable/arxiv.content联唯一v1Sat24 02:29:21UTC/NoComments闭BJT27；futureEuroSys2027venue非早正文。未核代码/全质量或复现，root只授07985后/21081前两段及本人注，actualPOST以后到REVIEW为准。

- SF-2025-ARXIV-2510-24951，6分，Daily2025-10-31补Oct30；只Ch8专用mean/variance-v-secondrawmoment tuple/TVM ARM差额，PFP本身Roth2016/2021与旧Galen/光子/噪声不重计。R77首次必要复用，保Eq8.7 posterior/prior未闭不采完整ELBO、人工logitsampling/校准/LeNet反侧、逐batch重编译/Maxpool autotune反退及全费用；不授真实joint/通用净速或已实现TensorRT路径。未核像素/TVM代码/实机/复现；全文PRE/root/SAVE/全自读/solePOST据本日真实层，Draft。

- `SF-2026-ARXIV-2610-34824` — Daily2026-10-28补Oct27；[SPARTA exact-v1](https://arxiv.org/html/2610.34824v1)III–IV+V-A/B/E及C/D/F直接必要，2+2+2=6，仅ternary sign/多bit Q/P shift共享conditionalaccum及nativeINT4 Kpage→候选score缓存/globalmax后回读hist→V筛读消费，非旧Quest/TopkTopp原创。GQA每KV组page概率合并共享K集合、逐headTopP/V取union非各head独立省流，SpMV零主要gating不减bankaligned理想cycle、SpMM才跳请求。六BitCPM/Bonsai，A/Q pertokenINT8/P16fixed/KVINT4，BitCPM K/Vpertoken vsBonsai Kperchannel/Vpertoken；dense质量同格式非原FP16，ρk1/4/p.9同sweep选/GQA少数head遗漏不能被后TopP修，short关TopK。Bonsai8 MNw25.7→19.2/Gov33.2→27.9，hist对exact≤.10PPL仅局部非统计等价。SystemVerilog/28nmDC/CACTI+RTLstage校准tracecycles/Ramulator2/HBM4pJbit非wholechip实测；Orin50W/CPU8thread denseFP16KV、OrinINT4另dequant，比较混格式/稀疏/硬件且HBM/RAPLpackage/Orinrails能耗边界不同，ASIC重实现PE+自家attention/sharedHBM非原整机实测。512output同prompts不隔离因果；batch/concurrency/seedCI/fullwall/artifact验收ND。Selector2048page/8192candidate/512TopK有限容量，全部权重/元数据/scoring缓存/选择/FIFO/LUT与未量化算子费保。唯一v1Mon26 04:13:47UTC/NoComments，DOI findable/title/arxiv.content registered27 04:35:13Z联合公告界BJT27；未核RTL/实机/复现。Sole首次必要/date通过，root授TOM第二段后/光学前两段+本人注，author真实SAVE后完整新增/两肩/note自读，待sole一次actualPOST不预I。

- `SF-2026-ARXIV-2610-33647` — Daily2026-10-28补Oct27；[FuseLSE/IntLSE exact-v1](https://arxiv.org/html/2610.33647v1)§3/4.1–3/5.1/6/T2–7/A1必要，1+2+2=5，仅standalone pairfold/同fused结构换整数近似在不同平台的代价与数值合同，不授旧LSE/fusion/Mitchell原创。Robust API仅FP32末axis/其他axis ref/multiaxis不支持/noncontig先copy/N≤1及其他dtype ref，FuseRobust backward支持、IntRobust backward走reference非原生整数训练梯度；+inf/NaN ref/all−inf指定−inf。Q16.16输入base2|x|<32768不闭全部累加/shift溢出guard，A1 .212为unitdensity负半轴积分非概率/任意chain常数界，pairLUTpeak.0068非行/梯度无偏。V100B512/N2..128256/20seed/samefoldGPU近同而IntSMactive多26–50%，Xeon6134 IntAVX2单thread对torch4窄U(-1,0)反慢1.54×；6148单线程T5另协议，underflow与无underflow不混，Nsight lowerbound/SMactive/launchref不相加成全耗时。H100/200/B300 compiler排cold且B300工具不支持，不称所有shape重编；16bit变体无下游验证。RL仅GPT2-124M forward/HH T1024/随机32–256KLMhead非真实Llama/Gemma训练，50K原头；B8/8/4/2/50timed3warm，SLS≈6×而head+SLS59.12→49.20ms≈1.20×、CCE48.74更快；Int绝误.0054–.015可改logprob/ratio，无完整RL/任务质量/optimizerwall。当前v3仅AcceptedNeurIPS2026无具名纠错，不全比历史；uniquev1Sat24 12:57:32UTC/DOI findable/title/arxiv.content registered27 04:08:29Z联合BJT27，accepted注非早正文已证。未核代码/复现；sole首次必要/date通过，root授Nautilus后/AsyncSparse前两段与本人注，author实际SAVE全新增/双侧/note自读，待sole一次actualPOST不预I。

- `SF-2026-ARXIV-2610-35706` — Daily2026-10-28补Oct27；[Triage exact-v1](https://arxiv.org/html/2610.35706v1)§3–6/7.1–6/C1–2/B1–2采用假设必要，2+2+2=6，仅meanvirtual/skimNVFP4/refine三product近似及proxy marginalerror/computeprice、同fusedconsumer三档；非旧sparse/FP4原创。Skip两64keymeans+countlogit、keptvirtual−inf防doublecount；refine丢lo×lo、Erefine0只是proxy。B1 individual/aggregate normalizer扰动小才误差sum近似，finitegamma可>1/向量抵消不授真error可加；B2 Gaussian/uniformqdir/小score偏差/忽略分母/ηℓ1/count替mass非certifiedbound，meanv/O近零/1−J近零guard ND不发布完整recipe。α.22/cost3来自4prompt4step10/15layer400capturedcalls近似非wallbudget；Q128/K64tree每5稀疏步重建、headweight前call。四模型五设single5090/PRO6000 sm120/Hun540weightFP8其余BF16/50prompts各fixedseed无CI，首20%step+首blockdense，LTX仅stage2三步近似。Wanπ.3 PSNR27.58<SVG28.51/VBench.824<dense.827，五维均值不保各项；SVG半/原cluster sweep不同，原数Wan fidelity更高却慢，不授统治全部Pareto。Preprocess4–7.4%densecall/自身23–46%，T3kernel9.7×排preprocess、wholecall4.1–8.6×/E2E1.35–2.32×不混；samepatternBF16secondpass多launch/merge非算术单因。Timingwarm/repeatCI/peak/concurrency/artifact未核，全planning/quant/residual/index/refresh费与densefallback保。Currentv2改名TriTile无具名纠错/撤回，不搬Nov3后版headline；sameID/authors/history对应，DOI当前titleTriTile/findable/arxiv.content registered27 04:55:19Z联唯一v1Mon26 16:29:36UTC为BJT27。未核代码/全部视频或复现；sole首次必要/date通过，root授AdaCluster后/monoid前两段与本人注，author实际SAVE全新增/双侧/note自读，待sole一次actualPOST不预I。

- `SF-2026-TRITON-39-W44` — W44；1+2+2=5，10816/11624核心lowering及格式反侧；仅lane-v-CTA ordering新增，不将barrier当全局同步。未本地运行/复现；本作者实际SAVE与完整自读后，唯一非writer实际POST以后到本周REVIEW为准。
- `SF-2026-FLASHINFER-073RC1-W44` — W44；1+2+2=5，6157/5663/6443必要rootcause与反侧；仅parity phase领先/最终发布分责新增，不授任意调度活性。未本地运行/复现；本作者实际SAVE与完整自读后，唯一非writer实际POST以后到本周REVIEW为准。

- `SF-2026-ARXIV-2611-00444` — Daily2026-11-04；[CLiS exact-v1](https://arxiv.org/html/2611.00444v1) §2–5/Algorithm1及必要A.1–A.3/C数值与费用域，2+1+2=5，正确性受影响域深入；`nov04_source_slice`实际首次必要Source与actualowner，root R161逐字PRE。仅固定shift前置、head资格与online回退；保computed-logit界/margin条件、dense-v-causal域、尾partial在线更新、统计/跨shard/回退费和issue非cycles，不授bitexact、全部masked训练或服务SLO。未核实现或复现；本人实际SAVE后完整自读新增段、直接两肩与本注；实际POST待root，不预I或日级完成。

- `SF-2025-ARXIV-2511-04214` — Turing，Daily2025-11-08补Nov07；exact-v1 §3.1–4.3/Table1，3+1+2=6，复用本日旧实际必要与sole R3日期/准入。只采全局旋转与PoT共享块的兼容边界，保GPTQ缓解、prose/table冲突及A800模拟权限；不采原生MX速度/无损，未核代码或复现。具体PRE/SAVE/自读/实际sole POST仅以后到canonical真实层为准。

- `SF-2026-ARXIV-2611-02028` — Daily2026-11-04（Nov03BJT）；[LARK exact-v1](https://arxiv.org/html/2611.02028v1)，原件`papers/2026/11/_sources/daily-20261104/slice18-2611.02028-v1.raw`。`nov04_source_slice`实际首次必要读§3–4任务/完整方法与TCB、§5主控制/反侧/limits、A3预算、A7受影响TCB/readback/fuel、A13及A14适配差额，3+2+2=7，仅task固定命题与非空、agent分段双层partial-equivalence和逐kernel RF载荷。保RF reduction元理论/formatter/operator与参考形式义仍trusted、exact/unbounded不保浮点误差或hostOOB、适配非upstream、单hard分段消融及完整离线语义/证明重试/数值与硬件回归费；未验全lemma/Lean artifact、编译或GPU复现，不冒称本轮certified。root实际owner/完整稿PRE并授TorchLean后/异步copy前一段及本人注；本人实际SAVE并完整新增/直接两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-01864` — Daily2026-11-04（Nov03BJT），exact-v1，2+2+2=6；本作者E63首次必要core§3–6、B校准/生成协议/C三个相关完整证明、E匹配allocation/F oracle-scale/G低位长decode反侧/H完整测量边界。只采persistentstate重复量化、value-axis/慢decay保护/SR固定operands期望与scale-feedback，不将其外推自由生成无偏或整网络误差界。保INT4失效、旋转反退、INT8仍任务损失、RULER长输入短回答/低位短decode限定；H100七paired reps只是prefill和首token后31step TPOT，非完整请求/生产SLO，全部scale/RNG/QDQ/调优与质量回归计费。Root actualowner/原稿PRE后作者只SAVE指定段+唯一SF及本人注，完整新增/LoopPTQ两前段/后目标深度两段及本人注已自读。未核代码/复现；actualPOST待root，不预I或DAY。

- `SF-2026-ARXIV-2611-01182` — Daily2026-11-04（Nov03BJT）；[Fast and Exact Relative-Position Attention exact-v1](https://arxiv.org/html/2611.01182v1)，原2+2+2=6，exact正确性仅采用域深入。`nov04_source_slice`首次必要实际读`slice38-2611.01182-v1.raw` §3.1–4.2、§4.3.2完整Alg2、§5.1–5.2设置/正确性、Table2–3、§5.3 Parakeet必要、§5.4/6、B bucket复制/线性fold与B.2完整tiling证明、C确定性/回退/数值/packing与计时；未全B.1链式推导、其余端到端协议或全附榜，未核代码/GPU复现。仅offset结构改变投影复用和反向many-to-one归并责任；保Ggroup可达范围/饱和充分条件、bucket copies须折回、非连续map原子回退与identity投影仍平方。代数exact不保浮点全输入：BF16输入的relation projection仍FP16并clamp±65504，极端值可变；有限FP32 reference tolerance/固定序不授逐bitnative等价。H200/FP16双向B=16K/N/H12/d64、warm50ms/至少10median、L2flush/freshprocess与compile/tune排除，短T5反退、decomposition对照memory/速度取舍、Parakeet fine-tune loss主导无提速保；所有投影/复制/workspace/重算/两遍归并/编译及任务回归费，不授线性全空间或服务SLO。root实际FA2/3前肩/长vector后肩并完整稿PRE后授该窄位；本人实际SAVE并完整新段/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-00495` — Daily2026-11-04窗Nov03，3+1+2=6；`nov04_source_slice`首次必要[slice42 exact-v1](https://arxiv.org/html/2611.00495v1) §2–5完整、§6.1主控制/反侧与§7必要，completion ordering纠错受影响域深入；仅rolling-tail准备与whole-CTA footprint准入分责，唯一INFER-TENSORRT-LLM。保同operator/compulsorymovement和真实release-acquire基线、prefetch拖慢release/缩CTA伤compute及后继、partial admission/phase release仅未测提议与全部调优/同步费。H100SXM5/Llama3.2-1B BF16 B1/32+128与fivepairedround不授生产SLO；timestamp另run不替计时，数值测试不证明ordering，queue延迟解释仍hypothesis。未核SASS/code/全§6.2/图像素或GPU复现；root完整稿及实际两肩PRE后本人实际SAVE并完整新增/两肩/本注自读，实际POST待root，不预I/DAY。

- `SF-2025-ARXIV-2511-01553` — Sagan，Daily2025-11-05补Nov04BJT；[CLP-SNN v1](https://arxiv.org/html/2511.01553v1)旧核心/成本角色与[current-v3](https://arxiv.org/html/2511.01553v3)Results/Discussion/Methods必要、T1–2/S1–5与Note1–2，2+2+2=6，post-read更新门与真正跳过learning phase/实际状态转移差额深入。保fulladaptive仅sim/片上imprint、归一仅条件/误差收缩非严格守恒、host与feature/IO分母、K300计时与另sizepool准确率、SMW fixedridge改变schedule及现7.3×/341×非旧70×/5600×；不采全链净省/统一容量frontier/通用INT8不可用或SLO。未核代码/全部Note3/图像素/rawchiplog/硬件或复现；PRE/实际SAVE/fullselfread/sole磁盘POST只依本日canonical后到层，不预签。

- `SF-2025-ARXIV-2511-03858` — Turing，Daily2025-11-08补Nov07；仅exact PDF-v1 p4–9/10–18/19必要与p6实际渲染公式，2+1+2=5，固定diffpair一侧的写策略/支持与步长差额深入。范围/线性步长为项目代数推断，保两cell仍驻留、有限质量下降、Joule边界/下一层近似及全部外围/训练费；NLI印式/跨branch更新未闭、主文max/min冲突与SM upon request隔离，不采其阈值/完整recipe/全系统45–50%或实芯LLM能效。未取得SM/代码/原数据或复现，不用2026 HTML倒填历史；完整PRE/root精确位/实际SAVE/fullselfread/same solePOST只以后到真实层。

- `SF-2025-ARXIV-2511-03911` — Turing，Daily2025-11-08补Nov07；exact-v1 III A–D/Alg1/式1–5、IV A–G/T1–3/V必要，2+1+2=5，消费身份差额深入。只共享因子/classhead驻留—流式消费与h参与两次导致h²的打印式代数推断，非作者实测所有数据失败；保固定投影/encoder/CM/head/训练预算及query-dependent bundle。硬件工艺/精度/边界与非整数L_i配置未闭，不采ASIC实芯/全系统倍率、全类容量/抗任意故障或LLM替换保证；未核全图/源码/RTL/复现。完整PRE/root精确位/真实SAVE/fullselfread/same sole实际POST仅本日后到真实层，不预签。

- `SF-2026-ARXIV-2606-26002` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.26002v1)§3–5/T2–5/§7/C Alg1必要，原2+1+2=5，R29准入/门/AB6notice复用。Ch49 GAC/RCO/InferOpt actualowner完整比对，采用两层budget-v-block multiaction与真实cycle反馈差额非成熟surrogate原则。Fisher empirical≠完整Hessian、历史rewardwindow未全进state/无严格Markov与最优；59–62%软预算、uniform/ensemble非等CR、mixedtype+log共变、3seed只DeiTSmall/CNN MAE与分类迁移边界。固定mask+dequant恢复后re-quant、block c_i-v-global5Ktot surrogate组装未闭，不补exact recipe/低位kernel；CR排metadata/activation与硬件费用。100random单epoch warmup和每cycle真实恢复/全部候选及导出回归计全费，硬件/precision/searchwallclock未全披露。未读全部A理论/B范围、未核代码/复现，不授全局最优/等CR因果/LLM普适或实速；root R84原稿PRE后窄SAVE，唯一非writer actualPOST以后到记录为准，不预I/DAY。

- `SF-2025-ARXIV-2511-04036` — Turing，Daily2025-11-08补Nov07；[exact-v1](https://arxiv.org/html/2511.04036v1)II–V/TI–IV必要，2+2+2=6，仅静态权重/动态算子与全层易失KV的power-state分责差额深入。保保活正下界的条件解析反侧而非实测数、单请求层串行对多请求边界、RRAM/ADC数值校准、全部KV/laser/TSV/唤醒/独立质量费；64bit系统label非模拟精度验收，CACTI/RTL/数学混合非完整实芯，不采O(log n)、matched57×或Serving保证。未核图像素、Verilog/compiler/器件实现或运行复现；原完整PRE/root精确位/实际SAVE/fullselfread/同sole实际POST仅本日真实后到生效，不预I/DAY。

- `SF-2026-ARXIV-2606-26587` — Daily2026-06-27补Jun26；[SharQ exact-v1](https://arxiv.org/html/2606.26587v1)sole R74首次必要§3–4/E1–13/T1–5/F2–4/A1.4，2+2+3=7。仅quantized-sparse activation残差锚与共享payload/scale-view资格；保fixedWbar非原FP无损、pair限制、双GEMM/prefill111.2%/DenseDense质量反侧、5090人口/Wan联变/HiF4硬件界与全费；未核实现/复现，actualowner/PRE/SAVE/POST以后到真实层为准。

- `SF-2025-ARXIV-2511-04477` — Turing，Daily2025-11-08补Nov07；[SpQt exact-v1](https://arxiv.org/html/2511.04477v1)§2–6/8必要由sole R182首备含PDF p7–9 T1–3；本人完整读回，实际AB/Intro与§4全部，2+2+2=6，分组轴/有效列producer与并行consumer具体差额深入。保重新量化/非旧codes无损转置、activation小非贡献证、compact列均分非等费/有序与同步实现另核、Metal单token/denseprefill及全费；T2 ms/token与ratio方向、Llama3 PPL反退不补统一净速/无损recipe。未核图像素/源码/运行，PRE/真实SAVE/fullselfread/sole实际POST仅后到canonical真实层。

- `SF-2026-ARXIV-2611-03899` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_source_slice首次必要exactv1 §2–4/6+A/E/F/G与S23 actualowner/唯一替换首段PRE。差额为独立shrink→PDL dependentGEMM/tenant行段epilogue，不谎称旧同grid CTA路径未讲延迟wait。保≤32tokens/SMwave/TP、Ada另路/vendor大batch、sameFP8base非activation/kernel等同、batch不变性未授、200step/noTIS/onecopy反退与H1001.35×成本，全部resident/训练/服务费保；未核实现或复现。solePRE窄SAVE，自读/实际POST以后到真实记录为准。

- `SF-2026-ARXIV-2611-03992` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice首次必要exactv1 §2–5/Limitations+A.2–4/A.7/E.2与S22实际owner/完整PRE。仅query-weighted basis/quantization axis与固定选择仍付reader成本；保MSE反控制、Gemma/LongBench/闭环反退、H20027B同batch TPOT+33%及capacity peak不同条件，非普遍加速/无损。所有校准/metadata/reader与闭环费保，未核代码/复现；solePRE窄SAVE，自读/实际POST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04137` — Daily2026-11-05窗Nov04，2+1+2=5；本人首次必要exactv1 §2–5/6/Limitations、A protocol/overflow与D可加/交互必要，nov05_independent_slice S28独立必要/actualowner/完整PRE。仅cell级质量/驻留/读取分账与共享V逐reader读位面；可加proxy非真实质量定理/DP只给菜单内最优，32K tracking−21.2pp而suite不显著、H100少读不快、overflow BF16保护与samekernel baseline全部保；profile/quantize/图与真实SLO费保，未核实现复现。solePRE窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-04222` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_source_slice首次必要exactv1 §2–6/8/A正确性域与S33 actualowner/完整两段PRE，作者读动态SM role/chiplet后肩接受。只静态GreenContext独立资源/workqueue与replay-aware完成链；保generation/full-empty/system-release-acquire/zero-token/前count同步/parity与single-instance序列化、SM103/SM90port界、无partition消融/H20反退/带宽解析非counter，cos微套件非模型质量和全部费用。未核实现复现；按solePRE窄SAVE，完整局部/本人注自读与actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2611-03917` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice S71/S72唯一必要/actualowner/完整单段PRE，[exact-v1](https://arxiv.org/html/2611.03917v1)。作者实际读MLIR-xDSL完整两前肩及HLSprotocol后肩接受；仅窄dtype仍scalarfallback、可解feature与固有conversion的remark分责，保真实ISA/ABI/运行库、LLVM22实测与23/24static、portablehelper/topologymatch/QEMU VLEN及指令非实速/全费ND；currentv2未跟读。未核实现或本人复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03710` — Daily2026-11-05窗Nov04，2+1+2=5；消费nov05_source_slice S73/S74唯一必要/actualowner/完整两段PRE，[exact-v1](https://arxiv.org/html/2611.03710v1)。作者实际读当前完整双肩及相关交接接受；仅model-specific Ckernels/weights/arena/firmware与persistentKV/reset，fusionbeforeplan、Q4有效bits/96window/vocab行为变更，ELF非runtime峰/host10sample非DSP全质量/秒级单token/ND全费，不采globalfirst。未核实现或本人复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-04104` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.04104v1#S3)，2+2+2=6；helper S99必要/S100实际gap完整PRE，仅profile-state/action/scope/支持与反证的持久KB可迁、lowering/验证/profile与wholegraph重验分责。保context非weights/预测claim非certificate、valid-only/早flow消融/TVM无autotune/RVVsimcycle/softverify非等价与全费；作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核代码或复现。

- `SF-2026-ARXIV-2611-03768` — Daily2026-11-05/Nov04BJT；[exact-v1](https://arxiv.org/html/2611.03768v1#S3)，2+1+2=5；helper S109必要/S110实际gap完整PRE；仅同token跨层selection解除scan→attention依赖、retention独立/streamconsumer生命周期。保给定输入原indexer非整模型等价/prefill自身路径、主schedule与K蒸馏消费者不一致未采精确recipe、轻retention蒸馏退/满batch与融合反侧/全部费用；作者实际完整双肩接受窄SAVE/fullselfread，sole实际POST只据本日后到，不预I/DAY；未核代码/复现。

- `SF-2026-ARXIV-2611-04447` — Daily2026-11-05窗Nov04；2+2+3=7；helper S131 exactv1 §3–5弱内存证明域必要深入/S132 actualgap完整两段PRE；作者实际读Lean/VerCors与Persistent executor完整双肩/Ch48/50交接接受。仅oracle小步控制流与弱内存/proxy/wait共同约束、同步observer输出的同GPU/stream复合，保tensormap/非空不等termination、realfloat/UB与toolchain信任、手写与局部H100/B200/证明维护全费；未核artifact构建/代码或复现，不授完整PTX/数值/性能。窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-06345` — Daily2025-11-12补Nov11；PRAGMA exact-v1 III–V/TableI/Listing1由same sole R121首次必要、writer消费，2+2+2=6。仅profile/工具语义与历史候选共同进入修改、正确资格/最终计时分验gap深入；保15attempt非等全部trial、baseline语言/预算混杂、success对AIKG同92%、IPC上升而speed下降反侧及全费。不采全输入正确/单调优化/跨平台无改动或净速，未核实际kernel/仓库/编译profiling或复现。PRE/实际SAVE/fullselfread/同sole磁盘POST以后到canonical真实层为准。

- `SF-2025-ARXIV-2511-06770` — Daily2025-11-12补Nov11；ASTER exact-v1 III–V/Eq1/T1–2/Alg1/Conclusion由sole R272首次必要、writer消费，2+2+2=6，仅子阵列/行级spike消费与固定layer skip-v-timestep exit的PIM执行gap深入。保SDSA非softmax等价、bitserial驱动非Hammingweight等时钟、NeuroSim/CACTI/周期估计非实硅、ImageNet100非1K、质量退/80次BO与grid最好/全profile状态ADC费；不采467倍全链/任意LLM/全Pareto或严格实时。未核图像素/RTL/layout/源码/芯片/训练；PRE/授权SAVE/fullselfread/sole actualPOST只以后到canonical。

- `SF-2025-ARXIV-2511-06838` — Daily2025-11-12补Nov11；P3-LLM exact-v1 III–VI/Eq2/TI–VIII必要same sole R435首次，writer全文消费，2+1+2=5，仅operand-format/阶段scale/KV-RoPE与NPU-PIM放置gap深入。保W4A8KV4P8/S0E4M4限定、prefillmax非全部未来界/长context非所有角小、scale融合P>1须再归一回乘；pre/postRoPE路径不同。2kPPL-v-4k模拟、TV73.69<FP1676.30/局部KV退，跨表FP16不同与pp口径保；28nm综合缩20nm/CACTI/Ramulator2非实硅，17.5−16.4仅HBMarea百分点/PCU面积不同、<5ms-v假设TTFT非SLO和全费保。未核像素/RTL/模拟器实跑或训练，不采严格isoarea/全lossless/普遍净速；完整PRE/窄SAVE/fullselfread/sole实际POST只本日后到层。

- `SF-2025-ARXIV-2511-13676` — Popper，Daily2025-11-19补Nov18BJT；T-SAR exact-v1 §II–V实际标准，事前2+1+2=5。仅两binary表→CPU register建表/融合消费的ISA条件gap深入；保2bit静态驻留约多20%、AP/OP与带宽反侧、gem5非改造CPU实测、slice综合非全package及异能耗边界、未披质量/精确numeric协议与全费，不授NEON/RVV已实现、普遍净速或生产SLO，未核RTL/实硅/复现。完整PRE/SAVE/fullselfread/same sole实际POST只按本日真实后到层，不预签。

- `SF-2025-ARXIV-2511-11939` — Popper，Daily2025-11-19补Nov18BJT；Prism exact-v1 §3–6/8、A4与A5 LemmaA7/A8/group-split-destruct-sync直接cases实际必要，事前2+2+2=6/R111，R112受限形式与唯一gap。仅collective参与level/n/alignment与data uniformity进入callee/caller静态资格的接口深入；保Bundl无OOB/环境/stack、sync spin非活性、Prism claim映射/unsafe/race/越界及CUDA-nvcc边界，静态slot/有限两GPU核/编译反退与全费。不采全部proofartifact/全compiler、race-free/无deadlock/任意shape或服务安全；未全A/B/曲线像素/核代码或复现。完整PRE/SAVE/fullselfread/sole实际POST只真实后到层，不预签。

- `SF-2026-ARXIV-2606-27884` — Daily2026-06-30补Jun29；exact-v1 §3–5/7，2+1+2=5；same sole R45首次必要/作者采用，仅entropyproxy与precision-dependent int/FP operand-cost分母差额深入；保168PE32nm分析非实芯、45%BERT非总55%、FP conversion估计、DSE不同RF/GB、60/40epoch三seed/全部KD与搜索费用。不授accuracy界/全局optimal/实测Serving，未核代码复现。 PRE/actualPOST依本日REVIEW。

- `SF-2026-ARXIV-2606-28251` — Daily2026-06-30补Jun29；exact-v1 PDF physicalp1–26必要/Discussion，2+1+2=5，same sole R62首次/作者消费，仅fromscratch λ结构门→physicalslice接口差额深入。保Exp(.3)/1/3λ0、阈值-v完整概率/随机mask、1.3B/约5Btokens/3epoch/单训练人口与mask方差非seedCI；IntelMax48GB约4x伴PPL+30%、Spec双副本/接受协议未披，precision/batch/全搜索编译费ND。未核代码/推理复现，不授lossless/免fullsource读取；PRE/actualPOST依本日REVIEW。

- `SF-2025-ARXIV-2511-12056` — Popper，Daily2025-11-19补Nov18BJT；exact-v1 S3–4/Alg1/必要T2–5、Sx2.3/5布局与一致性说明，事前2+2+2=6，Mill R313路由/R316标准及直接反侧。只engine内head生产-交换-重排与跨prompt阶段/有条件空闲协作差额深入，非Dynamo请求/持久KV control owner；保event非跨rank证明、stride/bitwise未核、十prompt总时间非每请求、忽略comm/分组假设、PipeSP/Aco单项反退与Hunyuan显存高于offload。未全网格/原生成图视频/源码或运行，precision/CI/onlineSLO等ND与全部通信/queue/drain费保；完整PRE/真实SAVE/fullselfread/sole实际POST以后到实际层为准，不预签。

- `SF-2026-ARXIV-2607-00908` — Daily2026-07-03补Jul02；exact-v1§3–6/A2–6/B6/B15/C1–5必要，2+2+2=6，same sole R58 Source。仅direct layer perturbation/多目标代理曲线→bitbudget与calibration独立选择差额深入；保trace单目标反退、ratio口径、47/42min之外默认backend4.9/6.1h、模拟非native速度与全费。未核E全proof/源码/复现；same sole R63完整PRE通过、root指定窄位许可；作者真实SAVE/selfread后交same sole actualPOST，不预I。

- `SF-2026-ARXIV-2607-00927` — Daily2026-07-03补Jul02；exact-v1§3–5必要/B/C/D相关time/G，2+1+2=5，same sole R58 Source。仅importance-v-ranking pool与output-channel异质性选择差额深入；保STW启发式/共同尺度不改同层排序、timecoverage与高稀疏退步、引用速度非本法实测及全费。未核全部附录/源码/复现；same sole R63完整PRE通过、root指定窄位许可；作者真实SAVE/selfread后交same sole actualPOST，不预I。

- `SF-2026-ARXIV-2607-01127` — Daily2026-07-03补Jul02；2+1+2=5，exact-v1§3–5必要/same sole R73。仅energy截尾→free-log scalar levels→LUT consumer差额深入；保coarse-linear比较/BF16约6pp质量损失、B128 Qwen14B仅.56×与12.97GB、8bit无优和全费。未核FLUTE源码/5070实测/复现；PRE/SAVE/POST依后到事实。

- Daily2026-11-11（Nov10BJT）：`SF-2026-ARXIV-2611-12127` exact-v1必要§2–9/11、`SF-2026-ARXIV-2611-12634` exact-v1必要§2–12影响域，由root独立原件审阅后作者复用。仅同宽state舍入的闭环验收与二阶KLscreen资格；模型/RNG/数值、预注册失败、band非CI及完整费用边界见正文和本日Report。未核代码/复现。root R11完整PRE授窄位，作者实际保存/邻接自读；实际POST以后到本日REVIEW为准。

- `SF-2026-ARXIV-2611-10611` — Daily2026-11-11窗Nov10；exact-v1 §3–8/10必要，2+2+2=6，仅已确认batch→selector依赖cut/同程序执行与原kernel/engine合同分责的具体差额域深入。保kernel BI用户前提、VRA抽样/在线guard fail-stop、tuple批界切换、batch动态FP8 scale/跨TP未保证及profiling/调优全费；未核实现或本地复现。root R35必要/R37实际owner与完整PRE通过，作者唯一窄SAVE及完整双肩/本人注自读后交root actualPOST，不预记整合。

- `SF-2025-ARXIV-2511-13147` — Popper，Daily2025-11-19补Nov18BJT；OTARo exact-v1 SEFP/S3/Eq1–18/Alg1/S4/T1–2/A2/Eq19–23/A4/T8与A3.T5关键逐任务反侧，Fig2与Fig8a实际像素（b/c仅caption），事前2+2+2=6、Mill R542准入/日与R544完整标准。仅嵌套SEFP产物→多位同master训练→loss/count路径与低位延迟sum真gap深入，不新造共享指数；保finiteT/拟合残差/秩亏/STE导数反侧、缓存时效与sum步幅/尾残余、逐任务反退和全部费用，不授完整recipe/普遍收敛/2.45×服务或任意低位kernel。未核作者代码/部署或复现；完整PRE/真实SAVE/fullselfread/同sole实际POST只本日canonical后到层，不预签。

- `SF-2026-ARXIV-2607-04819`，[exact-v1](https://arxiv.org/html/2607.04819v1#S3.SS2)§3–6，2+2+2=6；仅顺序非线性depth-v迭代totalwork的未实现FHE分析，保省略比较/reciprocal/ReLU²/数值预算，不采精确bootstrap数/真实加密速度；root必要/owner与完整PRE已实际核通过并授局部写位；作者实际SAVE/fullselfread，root实际POST待核，未复现。

- `SF-2025-ARXIV-2511-19705` — Daily2025-11-27补Nov26，exact-v1 §3–6/7 Eq3–5/Alg1/T1/3–5，2+1+2=5，仅无数据proxy的单矩阵在线逆/成对相消与RoPE边界差额深入；保输入norm假设、W-only Gemma2/VO还原评价、GPTQ1024C4不同校准费及单层计时边界，不授原生低位/端到端速度/普适lossless。未核代码/复现；PRE/SAVE/POST按本日实际记录。

- `SF-2025-ARXIV-2511-20100` — Daily2025-11-27补Nov26，exact-v1 §3–5/§5.3表5–7/§6；2+2+2=6，仅type/region策略与逐步实现差额深入；保60k离线环境、10%动作消融、L3反退与全部搜索费用，不采全专家超越/34×服务/任意正确。未核artifact或复现；PRE/SAVE/POST以本日实际后到层为准。

- `SF-2025-ARXIV-2511-19676` — Daily2025-11-27补Nov26，exact-v1 §3/Alg1/§4.1–5/T1–3/A.1/A.5必要、2+1+2=5；只删层-v-可训/冻结拓扑gap深入，保greedy实际数、冻结非输入固定、TN接近、50vs16384token/额外恢复/质量损失/10%计时反侧与全费。不授收敛或普适TTFT，未核代码/复现；PRE/实际POST依后到本日记录。
- `SF-2025-ARXIV-2511-18868` — Daily2025-11-26补Nov25；消费R139 exact-v1§3–6/Alg1/Eq1–13/T1–2必要、2+2+2=6，仅硬件反馈profile-bias/cluster reward/UCB预算consumer gap深入。保1000warmup/cluster冷启未闭、累计reward反例/线性误差非sublinear、29kernel/宽allclose/weightedshape-v端到端及全费；不采用原regret/完整动态统计recipe或普遍净速，未核代码/全证明/实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19935` — Daily2025-11-27补Nov26，首次必要sole R48 exact-v1 Method/Experiment/Analysis/B/C/E/F/T11由writer消费，2+1+2=5，仅域LoRA mask→固定A行修B→合并施mask gap深入。保retain坐标影响、proxy非严格Hessian/Alg1未闭、4A100FP16/异baseline/MedNLI与rank反退及全费；不采完整最优recipe/106.6%全能力或实测提速，未核code/复现；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-18864` — Daily2025-11-26补Nov25；消费R167 exact-v1§3–7/Limitations/T1–2/B6–7/C8必要，2+1+2=5，仅dense自生source/有限难度/中等长度联合校准gap深入。保16rollout/128seq16384-v2048预算、空集/median/fallback未补、strongteacher和难长非单调/分项反退与全费；不采AIforScience应用、无损/faithful过程或物理稀疏净速，未核A全14B表/图点/代码/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19764` — Daily2025-11-27补Nov26，exact-v1§4–7/8.1/T1/10必要，2+1+2=5，仅跨pass sourcecall/control身份+关系探针→并行cycle归因gap深入。保probe与sharing干扰/单trace非fixedlatency全证、3mm面积周期取舍/FFNN30%非packet46.9或实硅、全部trace/人工/综合费；未核code/RTL/像素/复现，不采自动最优/LLM serving净速；完整PRE/实际POST依本日后到。
- `SF-2025-ARXIV-2511-19711` — Daily2025-11-27补Nov26，消费sole R93 exact-v1必要及current-v2真实评价/截断受影响域，2+2+2=6，仅可测近似float→owner/scale整数→MPCbackend分阶段计划gap深入。保public校准/半诚实/截断前提、task迁移反退、v1/v2质量阈值与候选/搜索费、同host模拟WAN与全费；不采无条件secure/无损/自动最优，未核像素/code/MPC复现；PRE/实际POST依后到。

- `SF-2025-ARXIV-2511-21122` — Daily2025-11-28补Nov27，2+2+2=6；R68 exact-v1 §3–4/A2–4必要，仅CED排序→结构/恢复/产物gap深入。保Gaussian同variance不同mean反例、NTK无限宽非有限质量、8A800/50-v250step、ImageNet/Art反退、.09-v.11s不同计时/batch摊销与全费；未核实现复现，不授CED保真/2.22x普胜。

- `SF-2025-ARXIV-2511-21475` — Daily2025-11-28补Nov27，2+2+2=6；R80 exact-v1 §4–7/App10–11必要，仅codec/step/ANE映射联合gap深入。保270M而非.27M、mobile2.24s/FVD反退、1252ms模块与2.24s未齐、2.27x仅attention及全费；未核手机实机，不授全量runtime。
- `SF-2025-ARXIV-2511-21513` — Daily2025-11-28补Nov27，2+2+2=6；R87 exact-v1 §3–4/T1–5必要，仅概率支持/整数消费者与分组量纲gap深入。保32LUT末格0/INT32 sum/round非行和不变量、CPU局部能耗与QwenPPL/accuracy反退及全费；未核代码/CPU，不授全模型无损。
- `SF-2025-ARXIV-2512-00956` — Daily2025-12-03补Dec02，exact-v1§1.3/2/3/4/Alg1/T1–2，2+2+3=7；仅INT绝对-v平滑FP相对误差模型改变变换资格gap。保独立无偏/高阶和跨block省略、RTN/sharedscale/subnormal非定理、WUS-vWUSH/NVFP4反退、校准32×2048/非kernel与全费；不采全网全格式最优/原生加速，未核AppA完整证明/图像素/代码复现。PRE/SAVE/POST以后到实际记录。

- `SF-2026-ARXIV-2607-08241` — 2026-07-11 omission supplement / 2607.08241v1：R41标准必要；只采用CFG共同δ对gap不可见的恒等反例与fixed-w consumer校准，不授轨迹O(Kδ)、greedy近优、FID插值或nativekernel净速，保W4A4数值冲突。

- `SF-2025-ARXIV-2512-00028` — Daily2025-12-03补Dec02；exact-v1§2–5，2+2+2=6/R68，仅register位权×lifetime与numeric/class/golden分母gap深入。保三小DNN/随机cycle-FF非物理率、quant顺序冲突、样本CI/加固PPA未披及全费；不采冗余/训练唯一因果或大阵列自纠，未核FI实现/图像素/复现。PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00032` — Daily2025-12-03补Dec02；exact-v1IV–VI，2+1+2=5，仅CFM/LPS-vperwarpDMSL readiness gap深入。保join/loop条件、GCN不支持stream、LSU优先/credit、C++cycle/dominantRTL/22FDX800MHz、额外portbank/area配置不齐/fmadd1FLOP与全费；不采实芯/全部净8×或LLM服务，未核实现复现。PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00055` — Daily2025-12-03补Dec02；exact-v1III–V，2+1+2=5，仅local-support values+index→dynamic N:M PE consumer gap深入。保uniform-ROM/边界、P≤3/INT8×INT32、28FD-SOI500MHz活动综合/无memoryhierarchy、MUX/criticalpath、ArKANe72×估算非匹配及全费；不采实芯/全部KAN更好/无损，未核实现复现。PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00138` — Daily2025-12-03补Dec02；exact-v1II–V，2+1+2=5，仅MAP/valueFIFO顺序→逐rowwindow/partial consumer gap深入。保spatial非temporal、TBN多bitpartial/BN、CIFAR82.56/28nm2.4mm²/412kB/10MHz440ms/1.6mW均模拟、fetch主导/17.7%MAC、异实硅比较/FoM与全费；不采实芯/全机器人或sensor净费保证，未核实现复现。PRE/SAVE/POST以后到实际记录。

- `SF-2026-ARXIV-2607-08427` — 2026-07-11 omission supplement / 2607.08427v1：R53标准必要；multilinear LUT relaxation→binary lookup与layout联设计，MILP仅固定候选条件最优，Vivado post-P&R/估power非板测，不授全局训练或同资源外推。

- `SF-2025-ARXIV-2512-01644` — Daily2025-12-03补Dec02；exact-v1§3/4.2.2/5.1/5.3/7/8，2+2+2=6/sole R77，逐expertbatch/SM-vDRAM/L2翻转具体gap深入。保4A10080/pairNVLink跨PCIe/vLLM.9.2BF16eager/offline、不同family与合成workload/median非weighted、次数CI未披及全费；不采TP/PP或energy预测通律，未核实现/复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-02010` — Daily2025-12-03补Dec02；exact-v1§2–5/A1，2+2+2=6，sole R80标准必要有效，仅双候选实际cast→原格式产物与优化consumer具体gap深入。保caption/式不齐、不授完整nearmax归因，GPTQ反退/缺测、训练FP32/BF16仍在、localkernel非全模型与全费；未核代码/像素/复现，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00705` — Daily2025-12-03补Dec02；exact-v1§3.2/3.3/4.1/6–7，2+1+2=5/sole R22，随机转移执行合法性与kernel选择具体gap深入。保1–4A6000/CUDA12.1.1、C-SAW删degree>90k不等支持、lighttask反退/fullgraphreplica/全费；未核实现复现，不外推LLM，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00862` — Daily2025-12-03补Dec02；exact-v1 §3–5及PDF/checklist必要，2+2+2=6/sole R114；仅frequencygroup/mean/residual-artifact消费者gap深入。保sign均值恢复/形状印式、1.08Wbits非全模型、row内存/col质量反退、量化费增加和3090-v4×3090/A800冲突；31.8%层GEMV加估算非端到端，未核实现/复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00427` — Daily2025-12-03补Dec02；exact-v1 PDF §2–5/T1–3 pp3–12，2+2+2=6/sole R52；仅数字训练/电子LIF-v光学线性consumer gap深入。保1000离线I/O非全policy闭环、120ps/1.39TOPS/W层界及29.33/23.33%原冲突/全部费用；未核实现/实物复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00744` — Daily2025-12-03补Dec02；exact-v1 II–IV/TI–II，2+1+2=5/sole R84；仅训练多线性参数-vmergedforward/部署consumer gap深入。保PGConv线性前提/后非线性不可合、300kOpenImages/7lambda/Kodak24/Tecnick100、66.32M/457.76G仅768×512、码流实现/硬件ND和全费；未核像素/代码复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-03383` — Daily2025-12-05补Dec04；exact-v1 §3.2–5必要，2+2+2=6，sole R56。仅预训练嵌套档位/排序/掩码-v-staticartifact/state坐标资格差额深入；保W4A16/BF16/FP32统计、r8/Alpaca5epoch、7h43/50-v-19min、Nano512+512-v-A60001k+1k/全费。不采任意rate/liveSSM迁移或无损，未核实现复现；PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-03673` — Daily2025-12-05补Dec04；exact-v1 §4–5/T1–4，2+2+2=6，sole R56。仅groupRHT表示-v-fused执行接口差额深入；保FWHT复杂度/固定N0、one-layer非singlekernel、4090/offload/pure4慢SVDQuant与20%INT8选择口径/全费。不采全Hadamard二次或无损，未核kernel复现；PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00792` — Daily2025-12-03补Dec02；exact-v1 §3–6，2+1+2=5/sole R92；仅蒸馏rank-quality测量-v固有维数/执行预算差额深入。保单ViTB32/CIFAR100/seed、rank32 69.46-v73.35、PCHIP15.73–33.53与11×linear非全model/全费；未补repo recipe/核实现复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-00441` — Daily2025-12-03补Dec02；exact-v1 II/III-A/III-F/IV/V，2+1+2=5/sole R190；仅RBL模拟计数-vdigitalconsumer/加载复用差额深入。保8×8/90nm/1.8V/200fF模拟、200MC仅count8能量、外围未来计/63+.7ns口径与全费；未核图像素/版图或复现，不授完整整数MAC，实际POST以后到记录。

- `SF-2026-ARXIV-2607-12505` — Daily2026-07-16补Jul15；exact-v1 §4/5/6.1–6.3最小必要，2+2+2=6；仅nonzero→regularMMA与全模型校准预算搜索的具体差额深入。保packing排除、Split-K worst.694–.818、同supernet/同INT8栈但200代搜索费、2.2×分母及LLM/SLO不外推；未核artifact/复现。R58必要及R60实际owner/逐文PRE通过，作者按授权窄位实际SAVE并自读，实际POST待同root。

- `SF-2025-ARXIV-2512-01343` — Daily2025-12-03补Dec02；exact-v1 III–VII，2+1+2=5/sole R191；仅weight-SVD结构proxy-v原元素FP32保护/功能敏感度差额深入。保rank8/三个DistilBERT任务、Q4非NF4、简化对照/无随机实表/无packed执行和全费；未核代码/复现，不授LLM普遍最优，实际POST以后到记录。

- `SF-2025-ARXIV-2512-01546` — Daily2025-12-03补Dec02；exact-v1 §3–6/A1.1–3，2+2+2=6/sole R212；仅submodule重构-v条件连续求解/离散投影差额深入。保Key vec/transpose与normalization资格未闭、GPTQ近似非argmin、40epoch/校准split及反退/全费；未核代码复现，不采完整闭式recipe，实际POST以后到记录。
- `SF-2026-ARXIV-2607-11262` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–7标准必要与warp-group/data-order/resource仿真差额深入。保issue-v-complete释放语义、IR路径非任意CUDA已支持、FP8格式张力/动态图先给routing、旧baseline能力差与有限MAPE、LLM major-kernel/q128非全服务、B200/3stage/NoC为模拟/初验及全校准费；不授正确性证明、真实FA4验证或SLO。未核代码/复现；实际PRE/SAVE/selfread/sole POST以后到本日canonical计。

- `SF-2025-ARXIV-2512-05409` — Daily2025-12-09补Dec08；exact-v1§3–5/T1–2、§9/T9/§10/T10必要；2+1+2=5，仅bank高低精度产物接口gap深入。保非置零、W/A bits不同、static/dynamic分责、质量模拟/GPU预填/RTL综合不拼、低位反退及全费；不采§5.2未齐算力recipe/通用净速，未核代码/实芯/复现。完整PRE已通过，真实SAVE/自读/POST据后到事实。

- SF-2026-ARXIV-2607-12266 — Jul16补Jul15；exact-v1 §3/Thm1、4.1/4.3–4.4、6.1/8及D所用身份/硬件标准必要，2+2+2=6，仅可加质量代理的固定measure平均残差-vcoverage预测-v预算消费者差额深入。保productmeasure/噪声校正、同格拟合/十越界与activation格式反侧、全费，不采逐例/allocator或vendor净速保证；未核全proof/部署/代码复现，实际PRE/SAVE/selfread/POST据本日canonical。

- `SF-2025-ARXIV-2512-05746` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR69 exact-v1 §4–5/Eq11–20/T1–4标准与印式纠错必要层；仅activation量化后逆变换/原weight接口差额深入。保未量化才可逆、width/阶数/kernel未闭、质量反退与全费，不授exact恢复/硬件净速；未全源码/复现，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-06177` — Daily2025-12-10补Dec09；原2+2+2=6，sole R72 exact-v1 §3.1–3.3/§4.1–4.3/T1–2/Fig1–3caption/§5标准有效复用；仅bank身份布局化/loop控制实例化的Ch49差额深入。保静态PyTorch-Linalg-Affine-Memref/SCF-CIRCT-Calyx-SystemVerilog范围、Vitis隐式优化/小模型/LUT-DSP代价与全费用；FPGA精确型号/precision ND不索全代码，未综合/复现，不触他人FA4差额，完整PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-06442` — Daily2025-12-10补Dec09；原2+2+2=6，sole R147 exact-v1 §2–5/Alg1–4/§6.1–6.3/T3–5标准有效复用。仅verified meet-v搜索精度/最优性-v手写共存gap深入；保编码域/outer timeout、固定温度Gibbs反侧、未支持overflow七op、8bit穷举-v64bit采样与SPEC编译/knownbits退步及全费。不采全局最优/全compiler soundness/程序净速，未核全表单元/6.4–6.6/A/B/实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06443` — Daily2025-12-10补Dec09；原2+2+2=6，sole R148 exact-v1 §3.1–3.4/Alg1/式1–2/§4/§5/T3–5/§6.1–6.3标准充分复用。仅共享pattern-vvector consumer/stream L1与累加上界gap深入；保g4/g5码空间与完整格式费用、printed式/索引不照recipe、ARM baseline未跑、Graviton/phone反例和总273.5=152.6+120.9及全费。不采全tensor1.6bpw/全输出无损/服务SLO，未核全图轴/实现复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06537` — Daily2025-12-10补Dec09；原2+1+3=6，sole R154 exact-v1 III-A–D/式1–22/IV/V/TII/VI标准有效复用。仅同operand人口的局部bias/variance预算-v跨层放大gap深入；保|μ|≫σ/√m、二层L²ε²反侧、Gaussian injection-v实际AxM、MobileNet/ResNet50原型身份冲突与全费。不采式21普遍全DNN上界/精确accuracy预测/部署31ms加速，未核全背景/MBM外源/RTL或GPU/FPGA复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06362` — Daily2025-12-10补Dec09；原2+1+2=5，soleR130 exact-v1 II-A–D/TII–III/III-A–D/TIV–V/IV-A–C/TVI/VI-A与Alg1标准充分复用。仅非线性ADC函数/位宽与macro-v系统consumer gap深入；保65nm/.23mm²/100MHz/五chip、PWM56cycle-vMCL30cycle的cells互换、ELU1.08/Softplus1.12LSB、3b/5b与2b/4b质量不同、MFCC片外/系统模拟与全费。不采全<1LSB/全片物理实测/LLM通用净益，未核全电路像素/实现或复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-07312` — Daily2025-12-10补Dec09；原2+2+2=6，writer§106/soleR209 exact-v1 III/IV-A–E/TI/V-A/B/E/式1–2/VI-A–G/TII–IV/VIII标准充分复用。仅FlashAttention/GQA spatialsharing-vbypass与metadata consumer gap深入；保LCM DOI10.1145/3650200.3656592/HKUST2024前作资格、16core2GHz/DDR5仿真/64–256K解析/15nm模块综合分责、486-v648/optimalstatic非普遍界、LRU反侧与全费。不采泛机制首创/精确全解析/实硅/整模型净速，未核LCM全文/本版V-C/D全推算/图像素/RTL复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-07449` — Daily2025-12-10补Dec09；原2+2+2=6，soleR229 exact-v1 III-A/B/IV/式1–2/V-A–C/Alg1–2/VI-A–E/TII/Fig3–4文字/数值/VII标准充分复用。仅faultaccuracy进入layer-device映射gap深入；保fixed16低4bit/早conv、Eyerissprofile-vSIMBAanalytic、3600候选、Alex41.5→69.2为27.7pp、Squeeze能耗反退/未计link及完整费用。在线accuracylabel/迁移consumer未闭不采在线恢复；未核全related/注入代码/硬件复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-11269` — Daily2025-12-16补Dec15；exact-v1 IV/V-A/B/TI/V-D/TII/V-E3–5，2+2+2=6，仅limb融合合法性/重复明文编码与lifetime分pool-graph计划gap深入。保RNS/opcode/依赖、power2stride、key/pointer身份、基础多卡反慢及全部编译/host/通信费；Llama只128prompt首token路径，不采Nexus归一/ASIC/后v2倍率或隐私/质量保证，未核实现/复现。PRE/SAVE/POST依本日实际记录。

- `SF-2025-ARXIV-2512-11532` — Daily2025-12-16补Dec15；sole R46 exact-v1§3Alg1–2/§4T2–7/§5及真实offload反侧AppB必要实际核复用，2+2+2=6，仅delegate/fallback分层→branch arena/liveness→memory-aware并发gap深入。保TF2.18.1/五模型三Android/20计时/Whisper异实现、短文本/内存/能耗反退、总launch-compute-transfer条件与全费；不采唯一阈值/无OOM-race/净省能/SLO，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-11550` — Daily2025-12-16补Dec15；sole R47 exact-v1§3式1–6/§4T1–2/§5标准必要实际核复用，2+2+2=6，仅同partial-region phase attention/DPR-v-尾部依赖重叠gap深入。保KV260/BitNet.73B/ternaryW-INT8act/FP16attention、45-v31ms非零/比例张力、回切与驻留未闭、跨设备异精度和全费；不采PD分离/通用75%隐藏/完整全权重片上或SLO，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-11135` — Daily2025-12-16补Dec15；sole R65 exact-v1 III-A–D/TII/IV/V-A–C/VII必要实际层复用，2+2+2=6，仅PT-CT rowpack-v-doublehoistedBSGS/CT-CT支持及删GeLU合linear的质量消费者gap深入。保power2 d≤128/N65536/slots32768、CodeParrot2.1B/GPT2 PPL2.688→3.376/3.342、单FFN非全链/3run/OpenFHE48thread/PIN禁vector/coldinputs及全费；不补通用矩形recipe/安全证明/普遍memorybound或无损净速，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-12087` — Daily2025-12-17补Dec16，事前2+2+2=6；exact-v1 PDFp1–9/§3–5/Alg1–2/T1–5及必要caption标准，仅本步post-QK资格与prefillV预取-v-decode条件搬运consumer gap深入。保全QK/warp协调、lambda=a/L仅拟合、累计误差非小指数担保、Llama/Qwen分项反退、bestofN-v多数票口径、FA3BF16/B200b148与H200分点及全费；不采zerooverhead/总KV缩减/精确稀疏率/全链SLO，未核全组合结果/代码复现。完整PRE/真实SAVE/自读/soleactualPOST后到为准。

- `SF-2025-ARXIV-2512-13282` — Daily2025-12-17补Dec16，事前2+2+2=6；soleR97标准/本人§60实际4.1–4.4复用，仅分层DMA变换与BD完成回收consumer深入。保7940HS/XDNA及350/XDNA2/DDR55600/Ubuntu24.04、100run含dispatch、int8输出-vbf16/bfp16、全换配3.4/4.9ms与padding/GEMV future、编译profile全费；不采任意shape全精度/真实LLM净速或复现。PRE/SAVE/fullselfread/actualPOST据后到事实。

- `SF-2025-ARXIV-2512-13638` — Daily2025-12-17补Dec16，事前2+2+2=6；soleR95标准/本人§62 actual§2.1–2.3/3.1–3.2.1复用，仅HBM布局/physicalmask collective到每PE可执行IR gap深入。保SoftHier32²tile/FP8/4TBps仿真-vGH200实库、DeepSeekV3形状、pipeline局部退步/搜索全费、图点未核不采曲线精度；不授实片/任意precision/LLM端到端或复现，PRE/SAVE/fullselfread/actualPOST据后到事实。

- `SF-2025-ARXIV-2512-12036` — Daily2025-12-17补Dec16，事前2+2+2=6；soleR123 exact-v1III必要/IV/VI-A–C/TI–III/VII标准复用，仅controller本地两级indirectrange/bulk接口gap深入。保EPYC9555/H200声明与新增硬件物化未闭、10-v12矩阵/训练质量/版本未披、hash/分组/fallback/排序与全部费；不采H200原生/全倍率归AIA/实芯净速，未核哈希全实现或复现。PRE/SAVE/selfread/actualPOST依实际。

- `SF-2025-ARXIV-2512-12949` — Daily2025-12-17补Dec16，2+2+2=6；writer§91/R151 exact-v1III/IV-A–C/Alg1–2/E1–3/V/VI/T3–8标准，只有DSM进入跨算子fusion plan及相位collective gap深入。保H100SXM/固定形状M128、top11实际profile/runtime Mbin、容量/activation/mbarrier义务、cluster带宽反侧、搜索时比/12–864冲突及primitive非E2E全费，不采全局最优/通用实测净速；未核图像素/代码/复现，PRE/SAVE/selfread/actualPOST依实际。

- `SF-2025-ARXIV-2512-13886` — Daily2025-12-18补Dec17；2+2+2=6，same sole R49 exact-v1标准必要，writer另读§3.1–3.4固定mask/shared-Gram/bounds-batching，只此重构/数值验收gap深入。保同线性输入非全部子层共H、PSD非唯一/有限容差与跳层、C4 128×2048/H10080/1–8B/50–60%与2:4/单8B约40h及全费，不采全任务最优或同格式必同速；未核solver代码/复现，PRE/SAVE/selfread/actualPOST依本日实际。

- `SF-2025-ARXIV-2512-14481` — Daily2025-12-18补Dec17；2+2+2=6，same sole R43标准必要，writer另读§4.1–4.3/5.1–5.2必要，仅冻结W/可训练activation量化及phase consumer gap深入。保STE/clamp/输入依赖、联合优化非global guarantee、WikiText103六epoch2048与2A80080GB/13B约15h、数学反退和所有准备/真实kernel费；不采函数不变、整阶段静态、NPU已支持或Serving倍率。未核实现/复现；完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-14256` — Daily2025-12-18补Dec17；2+2+2=6，same sole R36标准必要，writerIV/V拓扑必要，仅较小tensor流动/双向relay/physical mapping接口gap深入。保4×8die2GHz4TBps/FP16+FP32Adam、ASTRA-sim/Ramulator非实芯、1.69Mega+SMap/1.20FSDP+GMap分母、500simcase surrogate与全部搜索费；不采全最优/现场故障恢复/实硅SLO，未核实现/复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-13494` — Daily2025-12-17补Dec16，2+1+2=5；R141/§128 exact-v1§3.1–4/E1–4/4.1–4/T1–4/C-D/E/G-T5–6/9–10必要标准与数值/报价反侧，仅stack共享A→可逆A1 identity重参数化-v执行预算gap深入。保LLaMA2-7/13/Qwen3-8/14、coreweight20/30%非全HBM、7.21pp非相对7%、BF16不溢出仍巨PPL、512×2048校准/LoRA另费与A100G运行条件未齐；不采原W无损/任意共享/精度/全链SLO，未核代码/复现，Source/PRE/SAVE/selfread/solePOST各按实际。

- `SF-2025-ARXIV-2512-16282` — Daily2025-12-20补Dec19；exact-v1 §3/4.1–4.5/T1–6/§6，2+1+2=5；标准充分，仅逐层算法选择/双输入流具体gap深入；保CKA代理/贪心、校准与异构集成费用、分项反退及Qwen身份/3-bit predicted不采用。未核实现/复现；sole R10完整PRE通过，writer已SAVE并完整自读新增/两侧，same sole R13实际磁盘完整新增/两侧/本人注actualPOST通过，窄位闭合；非日级。

- `SF-2025-ARXIV-2512-12847` — Daily2025-12-17补Dec16，2+2+2=6；R48/§162/R271 exact-v1§3–3.5.3/4.1–4.2/5.1–5.4/T2–5必要标准，仅fixedPo2 CNN wire/addbackbone-vFP32可改head的参数域/执行consumer gap深入。保Genus19.10/ASAP7+SCALE-Sim非实片、Q3.5未剪枝72→68非60%sparse最终同点、BN符号/880>850/2278-v3300/FP32输出字节与pipeline/带宽估算未闭、低清迁移/异baseline和全费；不采bitexact/四单元物理可行/净倍率或任意层FT，未核曲线像素/实现/EDA实测复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-12930` — Daily2025-12-17补Dec16，2+2+2=6；§41/R58/R281标准与§174 exact-v1 I/II-A–C/TI/III–IV必要文字层复用，仅baseFPscale+subgroup exponent partialsum consumer与低秩敏感channel时分混精度双路径gap深入。保weightSVD非所有activationoutlier保证、G128/四G32局部75%/数值recipe未齐、L1top128/L2top4与slice周期、细组质量反退/子设计百分比不可合并及全费；Comp.png TableII未核、不采实片/跨工艺公平/TOPS-W净速或NVFP4兼容，未核全图/代码/运行复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-12850` — Daily2025-12-17补Dec16，2+1+2=5；§37/R48/R294标准及§182 exact-v1§3.1–3.3/E1–12/4.1–4.2完整必要数值/导出层复用，仅完整base+spline边函数离散域枚举→逻辑LUT/节点adderpipeline consumer gap深入。保threshold减-v上升描述/只spline importance-v完整base mask未齐、sum后QAT-v逐edgequant非一般等价、inputbits指数/fanin累加、MNIST质量退/倍率与EDA非实板及全费；不采bitexact/精确剪枝recipe/控制或科学应用/普遍Pareto，未核5.7/全图/代码实机，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2507-23292` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §2核心/§3/4/5、soleR12必要/R23 PRE，2+2+2=6，仅batch-step state/rate/invalid-flush语义gap深入。保合法block、endpadding非任意padding、RNG/tolerance非bitwise、JAX/TF层集差与动态clock限制；不采自动TensorRT实现/性能，未核源码或实际verify_contract测试。PRE/SAVE/自读/POST依实际。

- `SF-2026-ARXIV-2607-26316` — Daily2026-07-31补Jul30；exact-v1 §2–6/9，2+2+2=6。仅runtime route-block identity→effective reduction class的Ch49差额；保onefixture/selected routes、70repeat非70problems、grid200仅W13、canonical第三轨迹、H1复合不识别allocator、public包缺prompt/tensor与单点费，未核代码或复现。Source/完整PRE及actual SAVE/selfread/POST按本日真实记录，不预签。

- SF-2025-ARXIV-2508-01625 — Maxwell，Daily2025-08-06补Aug05；exact-v1 §3.3/4–6/A1，2+2+2=6，same sole标准源复用，仅数字MHSA→router→expert校准顺序/当前sequence频率消费者gap深入。保group128/MHSA4/expert2–3/routerFP、128×2048WikiText、PESF仅prefill、Mixtral阈值反退、batch4len512/RTX3090BitBLAS非全SLO与1.3–1.75hA100/全部费；未核代码复现，PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2508-02128 — Maxwell，Daily2025-08-06补Aug05；exact-v1 Method/Experiments及评分必要A/B，2+2+2=6，仅原坐标weight-aware activation N:M→敏感层/量化消费者gap深入。保8Ascend910B BF16/W8A8、robustnorm非MoE、近正交/zero guard、8:16平均非无损与质量反退、56%覆盖非实测kernel、全部fee；未核代码/端到端加速，PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2508-02343 — Maxwell，Daily2025-08-06补Aug05；exact-v1§3–4/App必要，2+2+2=6，仅channelMX4/6/8→同索引weightoffline/activationonline fusedreorder消费者gap深入。保block32/E8M0/FP32acc/BF16out/avg5.16–5.54bit、5070TiLaptop/5090、kernel8–46-v16–46/block6–29/e2e3.5–9.7各分母、143–406s准备/7–17%reorder/质量反退/全部费；不采atleast20/免费重排/同group或全W4，未核代码复现，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2611-17526` — Daily2026-11-17窗Nov16，6标准必要/R32，exactv1 §3/6/7；仅stored-value派生metadata与可选roundtrip-v-error独立接口差额深入，保GGML未承诺law/一致性非accuracybug、build/test/assumed、kernel非inference/计时反侧与全费。未核代码或复现；PRE/SAVE/selfread/actualPOST据本日真实后到。没有在其他owner重复codec框架。

- `SF-2026-ARXIV-2611-17827` — Daily2026-11-17窗Nov16，exactv1§3–6必要，2+2+2=6；仅合法issue-v调度机会/bounded subgroup进展条件差额深入。保MayBlock/branch-orientation覆盖、K不足stall/公平假设、yield非memory fence、任意nested不保证与单争用反退；RTL单core及scheduler后综合非实GPU/LLM运行，IPDOM_SW软件串行与device-only周期口径不拼。未核代码/RTL或复现；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。

- `SF-2026-ARXIV-2611-17857` — Daily2026-11-17窗Nov16，exactv1§2–6/Alg1–2/T1–6必要，2+2+2=6；仅fused expert结果直写route-slot及actualwriter完成协议差额深入，phase代理/route-vplacement复用既有。保input全复制核外/最终slot和后normsum仍在、BF16rounding、三性能分母及futureablation/未披露productionrecord边界；未核代码/TPU或复现，不授净速/无损和上线保证。PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。

- `SF-2026-ARXIV-2611-18145` — Daily2026-11-17；Compiling Specialized GPU-Initiated Networking exact-v1§4–6/A/T4/A1–2/T5–6/C/D必要，2+2+2=6。只token依赖/endpoint与声明reuse→transport受限发布/完成编译差额深入，不重复Ch36语义。保ordered-vEFA/issuergrid/capacity/声明可信域、小payload-v大payload与TTFTp95/fused反侧及JIT/host/全费用；未核artifact/形式全正确或复现。Ch49共享窄位需root协调，PRE/SAVE/fullselfread/同solePOST仅后到真实层，不预I。

- `SF-2026-ARXIV-2611-18527` — Daily2026-11-17；Source复用same sole R221 exactv1§2–5/7/A必要，作者完整消费并具体owner比较，2+2+2=6，只perPE-color produce/consume/transit共享门合法lowering差额深入，不采科学stencil/v2。保MCM执行假设/floorplan/真实WSE3缩budget、aggregate-vperuser、profiling误差与compile全费，不冒代码/复现。共享Ch49按root协调，PRE/SAVE/POST以后到真实层，不预I。

- `SF-2026-ARXIV-2611-19722` — Daily2026-11-18窗Nov17；[MIAO exact-v1](https://arxiv.org/html/2611.19722v1#S3) §2.1/2.2/3/4/5有限必要，2+2+2=6，仅scale/product/有序row accumulation共同配置差额深入。保tile间BF16、有限arithmetic bitexact不等原模型等价、Triton候选评估非服务、PE面积/估计energy分母、restricted certificate假设/校准及FP4/迁移任务反退；全部搜索/综合/校准/转换与完整模型回归费。无实芯、代码核验或复现，root R110窄PRE；实际SAVE/fullselfread后仅待同一root actualPOST，不预日级完成。

- `SF-2026-ARXIV-2611-18523` — Daily2026-11-17；exactv1§3–5.4必要，2+2+2=6，只有forward预留未来backward reader/发布-v回收/暂停归约版本接口差额深入。保software maxlag-vhardware最新可用、16Books3人口/质量收益分母、模型映射与模拟单序prefill、全部bank/master/stash/DRAM与硬件/能耗费及edgeLoRA.93反侧；未核实现/实芯/复现，不授同步轨迹等价与服务SLO。PRE/SAVE/selfread/actualPOST依后到真实记录。
- `SF-2025-ARXIV-2512-15946` — Daily2025-12-20补Dec19；2+2+2=6，R83 exact-v1§III–VI；只常驻参数经 RTP 装载、计算 cascade/broadcast 与 MEM tiler 的执行图分工。保 2025 Vitis VEK280 模拟性能，VEK385 仅功能、B128/B8、INT8/16、296/304 tiles 非 82.2% 峰值、模拟/其他架构非同预算，净延迟/能耗未证，全费；不采实机性能或现场用途。
- `SF-2025-ARXIV-2512-15998` — Daily2025-12-20补Dec19；2+2+2=6，R25/R92 exact-v1 §3–5/T1–3。只 HLS 代理与最终资源反序、cycles/ns/II 分账，保 VU13P/hls4ml/io_parallel/reuse1、QAT8与剪枝共变、24<25 cycles／140>125ns、LUT/FF↑ BRAM↓。不采板上或科学应用成效、普遍代理因果、tensor packing，全部费用与执行验证另算。
- SF-2025-ARXIV-2512-12981（Experimental）：[exact-v1](https://arxiv.org/html/2512.12981v1)，§4 E10–13/§5 E14–19与§6 T2–5，2+1+2=5；独立R451。仅同一格内零bin可训及导出/费用分责；ResNet50单run 75.29 vs QST 76.10，名义BOP比不外推实机。保分位、STE、布局反侧，无代码、复现或SLO证据。
- `SF-2025-ARXIV-2512-16476` — Daily2025-12-20补Dec19；2+1+2=5，R117 exact-v1 III.B/IV/TI–II。仅逐层教师监督 BN-free、真实整数协议另验；保 teacher 精度双口径、式5除法、AlexNet W/A8与4反退、VGG-Small正面不同实例及全费，未证设备节能。
