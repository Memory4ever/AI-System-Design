# 第50章 LLM Serving Engine：以 vLLM 为例

**Knowledge Tree:** Part V Inference System：为什么推理是 AI Infra 的核心战场
**Stable Knowledge Node ID:** `INFER-VLLM`
**Legacy Chapter:** Ch46
**Status:** 本版定稿

**Roadmap Intent:** 让 scheduler、KV Cache manager 与 model workers 围绕同一 request state contract 协作。

## 本章要回答的问题

vLLM 为什么会成为 LLM Serving 的代表性引擎？如果第47章已经讲了 PagedAttention，那么 vLLM 章节还应该讲什么？

本章的核心判断是：**vLLM 的核心价值不只是实现 PagedAttention，而是让 scheduler、KV Cache manager 与 model workers 围绕同一 request state contract 协作，把可变 token work 变成持续的 GPU execution。**

第49章把模型计算落实为可执行的 kernel 与 plan；本章接着问：多个请求同时到达时，由谁决定执行什么、使用哪份状态、何时向用户提交结果？PagedAttention 是 vLLM 的历史性设计起点，但不足以单独描述完整引擎。下面以本章在2026-07核验的 V1 架构为案例，区分 API/entrypoint、engine core、scheduler、KV Cache manager、model runner 与 GPU workers；prefix caching、structured output、speculative decoding、KV transfer 等能力还会继续改变 runtime state。

## Serving 引擎不是模型 loader

加载模型权重只是第一步。真正的在线 serving 还要解决：

- 请求何时进入 batch。
- 每个请求的 KV Cache 如何分配、扩展、释放。
- 输出长度不同的请求如何动态进出。
- prefix / parallel sampling / beam search 是否可以共享 cache。
- 用户看到的 stream 是否稳定。

Serving 的兼容性还要求检查权重以外的算子契约：模型能加载、张量形状能对上，不代表归约轴与默认控制仍与检查点匹配。[vLLM v0.8.4 的 Llama 4 变更](https://github.com/vllm-project/vllm/releases/tag/v0.8.4)将启用的 Q/K 归一化从本分片拼接维改为各自 head 内统计，复用无权重算子不等于共享统计；NoPE 层现有的 Q 温度缩放只在 generation 配置缺项时按引擎最大长度决定是否默认启用，不是单条请求超阈值才打开。可以用一个扰动判别归约轴：在同一分片里选两个非零的头，固定第一头的输入，只把第二头的向量放大十倍。若两头共用一个均方根，分母会变，第一头也跟着变；若各头独立归一化，第一头在这一步应保持原值。要在归一化出口用足以分辨变化的精度比较，不能等输出投影已混合各头后才测。

应固定 checkpoint、每层位置策略、归约维度与显式配置，分别回归短长输入与参考结果，并计验证与兼容保留成本；相等性或预算未验证时保留已验版本、显式配置或参考后端，不能由可加载或单次通过承诺全后端等价。 <!-- source-family:SF-2025-VLLM-0-8-4 -->

vLLM 的系统切入点是：LLM Serving 的吞吐受 KV Cache memory utilization 强烈限制。如果 cache 管不好，GPU 上装不下足够多的并发请求，再强的 compute 也会空转。

## PagedAttention 在 vLLM 中的位置

PagedAttention 把请求的 KV Cache 切成 block，用 block table 做逻辑到物理的映射。这个机制减少了预留最大长度造成的浪费，也降低了动态分配连续显存的碎片问题。

但在 vLLM 里，PagedAttention 只是底座。它需要和 scheduler 一起工作：

```text
Scheduler 决定哪些请求运行
Block manager 决定 KV Cache 放在哪里
Attention kernel 根据 block table 读取 K/V
Model runner / sampler 从 logits 产生采样 token IDs
Output processor 反分词、检查停止字符串并组织返回结果
```

这里不能把采样与输出后处理混成同一职责：在所核的 `v0.19.0` Engine V1 历史快照中，[GPU model runner 的采样方法](https://github.com/vllm-project/vllm/blob/v0.19.0/vllm/v1/worker/gpu_model_runner.py#L3319)调用 sampler；[OutputProcessor](https://github.com/vllm-project/vllm/blob/v0.19.0/vllm/v1/engine/output_processor.py#L572)消费 Engine Core 返回的 token IDs，完成反分词与结果组织，而不是再次从 logits 选择 token。

所以 vLLM 的系统问题不是单点算法，而是 “memory-aware scheduling”。

从请求生命周期看，可以把稳定边界写成：

```text
API process 接收和流式返回请求
→ engine core 维护 request state 并做 scheduling
→ KV Cache manager 处理 block allocation / reuse / eviction
→ workers / model runner 执行模型与 collectives
```

具体进程数量和类名会随版本变化，但控制面状态与 GPU execution 的分离是理解 serving engine 的关键。

## V1 案例中的稳定架构边界

按本章核验时的官方 V1 architecture，可以用三类进程理解：

```text
API server
  request parsing / tokenization / streaming
       |
Engine Core
  scheduler + KV Cache management
       |
GPU workers / model runner
  model execution + collectives
```

Data Parallel 时可能存在多个 API servers、Engine Cores 与额外 coordination；具体数量取决于 TP、PP、DP 配置。本章不把某个进程数写成永恒接口，重点是 ownership：HTTP lifecycle、scheduling state 和 device execution 不能由多个组件无约束地同时修改。

Worker 执行的第一项绑定也不是把 `local_rank` 直接传给 GPU API。设备顺序未重排时，局部 rank、所分配的物理设备、进程内可见编号可能恰好一致；容器或外层调度限制了可见设备后，它们各有含义。[vLLM v0.24.0 的设备映射](https://github.com/vllm-project/vllm/blob/v0.24.0/vllm/platforms/interface.py#L275-L328)先用逻辑编号查到已分配的物理设备，再映射为当前进程的可见编号，设备不在可见集时显式失败。通信组、设备拓扑和 `cuda:N` 不再因为都用整数就错绑；诊断时须分别记录分配与进程视图。内部映射不能增加外层授权，缺少一致信息时，应纠正分配或进程配置，不临时扩大可见设备。

<!-- source-family:SF-2026-VLLM-0-24-0-WORKER-DEVICE-IDENTITY -->

该 V1 scheduler 使用 token budget 统一描述待处理工作，使 chunked prefill、prefix hit、Decode 与 speculative tokens 能进入同一调度框架。这比“Prefill queue 加 Decode queue”的静态想象更接近该架构，但内部 policy 仍会继续演进。

### V0 到 V1：统一的是控制对象，不是阶段物理特征

早期为 Prefill、Decode 和新增 features 分别演化 execution paths 是合理的：它缩短单项能力落地
路径，也保护已有 workload。但随着 prefix reuse、multimodal、compile/CUDA graph 与 speculative
work 组合，feature-specific loops 会复制 scheduler、input preparation 和 worker-state 更新。

V1 的结构变化是把“request 本轮获得多少 token work”提升为统一调度对象，由 Engine Core 拥有
全局 request/KV state，worker 保留 device execution state，并通过增量变化维护 persistent batch。
它降低 path explosion 和 CPU orchestration，却把 correctness 集中到共享 scheduler/KV manager，
新增 lost/out-of-order diff、cancellation reconciliation、stale slot 和 Engine Core recovery 风险。

这条演进不意味着 Prefill 与 Decode 的计算特征消失，也不要求所有旧 deployment 立即迁移。
V0 在缺失 feature、旧硬件或成熟 integration 上仍可能更稳；PD separation 也仍可在 deployment
层拆开两种 phase。应把 V1 alpha 的 feature gaps 和硬件边界留在历史证据中，而不是用后续 stable
文档倒写成 2025 初始实现已经具备的保证。

这里的 Engine V0/V1 是请求控制面的演进，不是 GPU Model Runner V1/V2 的版本轴：前者约束请求、调度和 KV 状态归属，后者负责把本轮工作变成设备执行。旧 runner 在新路径还没有覆盖原有功能或定制扩展时仍是合理过渡；[vLLM v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) 已移除 GPU Model Runner V1，但 `vllm/v1/engine` 并未随之消失。升级时不能再用 `VLLM_USE_V2_MODEL_RUNNER=0` 恢复旧 runner；自定义 logits processors 等必须迁移并在目标组合验收。保留旧版是回退路径，不是本版本里的可切换执行模式。

### nano-vLLM 不是当前 vLLM V1 的架构说明

nano-vLLM 用少量组件重现 request、scheduler、paged KV 与 model runner 的核心
协作，适合阅读 Prefill/Decode 主路径；但它当前采用两个本地队列、Prefill-first
且单轮 phase-exclusive 的调度模型（这里指第42～46章使用的2026-07-30案例快照）。不能从这些类名和 policy 反向推断 vLLM V1
Engine Core 的完整行为。

两者之间值得迁移的是问题，而不是一一对应的实现：谁拥有 request progress，谁
预留 KV blocks，谁生成 execution metadata，谁在完成或抢占时提交/释放状态。
第42～46章使用 nano-vLLM 回答最小机制，本章仍以 vLLM 官方 V1 文档和目标版本
代码回答生产 engine 的具体架构。

## 和 Continuous Batching 的关系

Continuous Batching 让请求在 Decode iteration 之间动态进出。PagedAttention 让这种动态进出不会被连续显存分配拖垮。

二者在 vLLM 中组合，分别减少 batch 空槽与显存分配障碍；这不是说动态 batching 只能采用分页实现。典型循环是：

```text
请求完成 → 释放 KV blocks
新请求进入 → 分配新的 KV blocks
batch 保持饱满 → GPU 利用率提高
```

这也是为什么第46章、第47章和本章应该连着读。Continuous Batching 解决 batch 空洞，PagedAttention 解决 KV memory 动态管理，vLLM 把它们组织成可用系统。

## 一个 Request 的 Engine 流

```text
API server receives request
-> Engine Core admits request
-> KV manager finds cached prefix / allocates blocks
-> scheduler emits scheduled token counts
-> workers execute model
-> Engine Core updates request and KV state
-> output returns to API server
```

若 block allocation 失败，请求不能假装已被调度；若 external KV load 尚未完成，model execution 也不能提前读取。Scheduler output 因此是计算计划和 memory reservation 的联合结果。

用一个请求看清这些状态为何不能合并：已有6个位置的 KV、输入共10个 Token，本轮预算只允许计算2个新位置。Scheduler 可以批准位置6、7的工作，KV manager 必须先保证对应可写空间，worker 完成后计算前沿才从6推进到8；此时还未处理完整个 prompt，不能把预留成功当成完成，更不能提交下一 Token。下一轮到达10并得到最后位置的 logits 后，才有首个输出可采样。该输出 Token 被选中，也不等于它自己的 K/V 已经算出，通常要到后续 Decode 才写入。前沿、物理容量和已提交输出是三本有关联但不同的账；具体字段名由版本决定。

即使缓存身份相同，也要区分仅要求续写和还要求返回 prompt logprobs 的请求。已有六个位置的 K/V 能供后续位置读取，却不等于已算出并保留了可评分输入位置的 log probability；这个版本的首个输入 token 返回 `None`。[vLLM v0.8.0 的历史实现](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/kv_cache_manager.py#L91-L139)在全局启用前缀缓存时，仍让请求 prompt logprobs 的读路径返回零已算位置，由 scheduler 重新安排这些位置的工作，可以多轮完成。若另有同一输入和模型身份下可核的分数产物，是否可以复用它是另一份接口判断。批预算和首响应延迟也应按实际需要新算的范围计；不从全局开关或历史 tag 推出每种请求都会命中，更不把读旁路说成禁止写缓存。<!-- source-family:SF-2025-VLLM-V0-8-0 -->

命中后能否消费和缓存能否按预算淘汰，是两件事。[vLLM v0.8.1 的多模态预处理缓存](https://github.com/vllm-project/vllm/blob/v0.8.1/vllm/multimodal/processing.py#L854-L893)显式拆开包装对象及字段，按张量叶的 `nbytes` 给 LRU 计费。只数包装对象会把实际很大的结果记成小条目，名义预算就不能约束缓存内容。验收要分别核对嵌套结果的逻辑大小、淘汰和实际进程驻留；逻辑字节数不等于 RSS，这里也不是 GPU KV block 的预算。<!-- source-family:SF-2025-VLLM-15114 -->

完整保存 token 序列也未必足以重建请求。如果模型只输出普通文本，抢占后用原输入与已生成 token 重新 prefill，可以重建这条路径需要的状态；但在[Molmo 3 的 vLLM-Omni 移植实例](https://allenai.org/blog/molmo3-vllm)里，相同的定位 token 可能伴随不同的区域 ID，后续输入嵌入会同时读这个 ID 和图像特征。引擎丢掉 K/V 后重放时，若只保留文本 token，就不能恢复原先选中的区域。该实现把 grounding 的选择历史、图像映射和特征按请求持有，而不是按当步 batch 行号持有：下一步 batch 重排不改变它们的归属，抢占重放可找回已选 ID。定位或 mask 交付所需的输出载荷另按请求返回，不宜误当注意力 K/V 或把 mask 图当作重放输入。状态越丰富，驻留、迁移与清理成本越高；此实现默认将大张量放在 CPU，也提供单独的 GPU cache group 计费，但不能据此认定启用了 prefix caching、流水线并行、推测解码、beam search 或完整图编译。这些能力在该移植的报告中明确未支持；不依赖额外侧状态的文本路径仍可用简单的 token 重放。<!-- source-family:SF-2026-AI2-MOLMO3-VLLM-PORT -->

取消也遵守同一分工：API 已不再发送响应，不代表 in-flight kernel 已停止读取。逻辑上终止请求以后，仍需等设备依赖完成才能回收相关 block 和输入 buffer，否则新请求可能复用旧工作仍在访问的地址。第45～47章给出状态与页的细节，本章负责把释放条件接回整个请求循环。

可以给这个例子做一次乱序测试：位置 6、7 已派发，请求 A 随即取消，调度表里的行号给了 B。A 的完成消息迟到，若只按行号把前沿加二，B 会跳过两个从未计算的位置。让完成消息同时标识请求与派发代次，就能拒绝这次过期推进。但旧消息里还有一件有用的事：若它证明了最后一次设备访问结束，就可以解除 A 持有的缓冲引用。扔掉整个回调会漏回收，只查代次又挡不住仍在执行的内存访问。这是两条独立的验收条件，不要求某个版本恰好使用这两个字段名。

换一个分支：6 个旧位置逻辑上命中，但 KV 仍在远端，尚未成为本地可读前缀。即使 2 个目标位置的空间已预留，scheduler 也只能准备后续计划；还不能派发依赖未完成载入的模型读取。若请求在等待时取消，应撤掉尚未执行的工作，并把已交给异步消费者的引用留到完成。这样就能从「首 token 迟到」沿三本账定位：是状态未就绪，是执行没有发生，还是结果未提交。首次顺读可先到[背压和失败边界](#failure-与-backpressure)与[小结](#小结)；需要共享或更换 KV 的情形，再看下面的复用合同。

## 可复用 KV 首先是一份语义契约

Prefix caching 的复用条件相对清晰：相同、identity-compatible 的 token prefix 在相同
causal history 下产生 KV。把一个 document 独立 Prefill，再放到任意 instruction、history
或 document order 中，问题就不再只是 cache key 与物理搬运。

对于使用 RoPE 的模型，key 可以按目标 position 重新旋转；但 rotation 只修正位置相位，
不能补回 cache 构建时不存在的前序 Context。换言之，KV 不是 document 的无条件 embedding，
而是由 `document + visible causal context + model execution identity` 共同产生的状态。只检查
tensor shape、position 和 checksum，仍可能得到数值可加载、语义不可组合的 cache。

由此形成三条长期并存的分支：

```text
exact prefix reuse
  只复用相同 causal prefix，语义边界最强

position-independent linking + online repair
  允许重排 document，但在请求路径重算部分 context-dependent state

offline semantic cache compilation
  训练 Writer 生成可被固定 Reader 消费的 KV，把在线成本移到训练与 cache construction
```

它们不是“后者替代前者”。Exact prefix reuse 适合重复模板和共享历史；online repair 在
composition 经常变化但可接受额外 TTFT 时保留更强的 request-specific correction；offline
compiler 适合高复用、相对稳定的 document corpus，却新增 compiler/adaptor version、训练域、
cache rebuild、跨域退化与 Reader compatibility。无论采用哪条分支，scheduler 只有在
semantic compatibility 已验证后才能把外部 KV 计为可用 token work。

SemPIC 是第三条分支的实验性证据：它让 LoRA-enabled Writer 通过原生 per-layer KV 接口
接受 behavioral distillation，而 Reader 与 cache-hit decode path 保持不变。论文也保留了
边界——位置独立不等于 Context 独立，attention deviation 与 task quality 仍有 residual，
训练时的 KV gradient checkpointing 还以额外重计算换显存。这里吸收的是 cache
composition contract，不把该预印本写成 vLLM 已支持的功能或生产收益保证。

## Dynamic LoRA 进入 Runtime 后改变了什么

第 30 章给出 merge 与动态 adapter 两种资产策略。Merge 后 runtime 看到的是
独立完整权重；动态 LoRA 则让请求身份变成：

```text
base model revision + adapter revision
```

Serving engine 需要管理 adapter load/cache/eviction、base compatibility、rank 与
target-module constraints，并保证 prefix cache key 包含 adapter identity。否则
相同 token prefix 可能错误复用由另一组有效权重产生的 KV。

Multi-adapter batching 也不是把任意 adapters 无成本混入同一 batch。Runtime
必须让每个 token 使用对应低秩增量，kernel/layout 支持、同轮 adapter 数量和
adapter working set 都会影响 batch efficiency。动态 adapter 提高共享 base 的
资产密度，但把第 30、35 章的 lineage 与隔离要求带进 scheduler；是否 merge
应由 workload、变体数量、更新频率和 SLO 共同决定。

这也决定了性能对照测的是什么。原生 adapter 混批、预先合并的完整权重副本和只跑主干的替代基线，并不服务同一类请求。比较前应固定引擎版本、实际加载的权重、活跃 adapter 槽位和显存分配；数有效完成而不是 HTTP 回包，两侧用相同的 streaming 首 token 口径。[受限的基线复跑](https://arxiv.org/html/2612.25800v1#S4)发现，早期引擎的显存计账一变，共卡 worker 就可能起不来或返回空响应；改齐 streaming 改变的是基线日志中的达标率，不推翻原论文的吞吐比较。只有声明的执行路径已核实、实际工作和统计分母可比，才谈调度收益归因；单卡合成 adapter 的槽位敏感性也不是默认参数推荐。<!-- source-family:SF-2026-ARXIV-2612-25800 -->

## 循环深度模型的状态与精确性

复用先要核对状态身份；循环深度模型进一步把同一权重的重复执行变成不同的状态身份：KV要按实际参与的layer与recurrence plane分配和发布，而不是让所有plane等待永远不会写入的boundary-layer slot。普通全层布局在每层都参与时最简单；在Huginn这类prelude/recurrent/coda布局中，压紧live slot才真正释放并发容量。即使搬移不改任何值，新增容量会改变batch成员与GEMM形状，因此“同输入、同batch下逐bit不变”不能升级为不同负载下输出完全一致。

这也改变优化验收的切面：CUDA Graph只消重复host launch，不消GPU内每个小kernel的执行时间；融合算子需保目标后端的reduction顺序与实际rounding点，而不是只保数学等式。缓存带随机初态的循环模型时，以seed、位置与channel生成noise可去掉prefix命中造成的抽样顺序偏移，但GPU上suffix-only prefill仍可能因矩阵行数不同而改token。[ExactLoop的有限实验](https://arxiv.org/html/2611.05150v1#S4)支持这些分责，不证明任意硬件/stack逐bit复现或质量无损；小样本通过、均值加速也不替代足够精度的质量检验、TTFT/TPOT取舍与失败恢复。不能确认布局、采样或数值身份时，保原布局、cold prefill及已验收kernel路径。
<!-- source-family:SF-2026-ARXIV-2611-05150 -->

## KV Cache 从 HBM 分配器演化为分层数据面

PagedAttention 最初解决的是单个 GPU 内部的逻辑 block 到物理 HBM block 映射。随着
prefix reuse、KV transfer 和 offloading 进入 serving engine，KV Cache 的系统边界已经
扩展为：

```text
request / prefix identity
→ HBM cache group
→ host or shared-memory tier
→ object-store tier
```

这里的关键变化不是“多了一层更慢的存储”，而是 KV Cache 从 allocator-owned memory
变成了有 identity、ownership、lifecycle 和 evidence 的数据面。每个 tier 都必须回答：

- 哪个 model revision、adapter、attention backend 与 cache layout 产生了这份 KV；
- 哪个 Data Parallel replica 拥有可写区域，哪些副本只能读取；
- load、hit、miss、eviction 和 transfer failure 如何进入 metrics 与 tracing；
- 远端 object store 的 credential 由谁提供、如何轮换，失败是否允许回退；
- 外部 KV 尚未完成校验与装载时，scheduler 能否把 request 交给 model runner。

vLLM `v0.26.0` 中的 per-KV-cache-group attention backend、tier-owned events、
object-store workload identity 与 DP-replica-aware offload region，是这一演化的版本化
实现证据，不应被写成所有 serving engine 都已经具备的通用能力。但它们揭示了稳定的
系统原则：**一旦 KV 跨越 device boundary，cache key、replica ownership、credential
boundary 与 observability 就成为正确性协议，而不再只是性能参数。**

缓存布局还决定一次能搬哪些字节。按层保存的缓存适合逐层计算，connector 若要以 block 为单位搬运多层，就要重新选择物理维度顺序。[vLLM 0.12.0 的跨层 KV 布局](https://github.com/vllm-project/vllm/pull/27743)在 connector 主动选择、只有一个统一的 AttentionSpec 组且 backend 能声明含 layer 维的 stride 时，才为各层分配同一个底层张量。Attention 仍按原形状消费逐层视图，connector 则登记整张量。一个 block 的各层数据能否连续搬运取决于实际 stride；统一分配本身不改变逻辑内容。若条件不满足，保留通用的逐层登记。启用前要分别核 reader 是否能读该布局、传输是否完成、在途引用是否已释放，再用实际搬运开销和延迟判断是否值得切换。<!-- source-family:SF-2025-VLLM-0-12-0-CROSS-LAYER-KV -->

远端 KV 还应在解释详细元数据之前核对双方支持的版本和类型。[vLLM 0.13.0 的 NIXL 握手](https://github.com/vllm-project/vllm/pull/29503)先解码外层消息，比较默认启用的兼容指纹；按 vLLM 与 connector 的版本、模型及其维度、数据类型和 attention backend 等显式字段，尽早拒绝已知不匹配，再解析详细元数据。TP 度数、块大小和物理缓存布局由各受支持传输路径后续检查，不属于这份指纹。调用方仍须分别验收访问资格、传输完成和数据可消费；不能匹配时，失败应保留明确阶段，按实际服务约束选择隔离或计算回退。 <!-- source-family:SF-VLLM-0-13-NIXL-COMPAT -->

具体到调度，“在较慢层找到了”与“现在可以读取”是两个状态。Host 容量足够时，单层只需确认本地块有效；引入次级存储后，[vLLM v0.22.0 的分层管理器](https://github.com/vllm-project/vllm/blob/v0.22.0/vllm/v1/kv_offload/tiering/manager.py#L183-L293)可从较慢层启动向 host 主层的提升，期间让调度器稍后重试。主层就绪才可发起后续 GPU 读取，并不等于 GPU 已收到数据；本次返回不可用也可能是主层没空间启动提升，不证明所有层都缺块。向多个次级层异步写出时，[主层分别保留每笔读引用](https://github.com/vllm-project/vllm/blob/v0.22.0/vllm/v1/kv_offload/tiering/manager.py#L417-L464)，工作收尾才释放相应引用，避免上层回收仍在被读取的块。多层因此增加排队、占位与搬运；负载不值得等待时，单层缓存或重算仍是有效退路。

<!-- source-family:SF-2026-VLLM-0-22-0-TIERED-KV-READINESS -->

分层 KV 可以用容量换取 HBM 命中率，并提高跨请求或跨实例复用机会；代价是远端延迟、
序列化与网络带宽进入 token critical path，stale cache 和跨租户泄漏风险也更高。因此
是否启用 offload 不能只看峰值吞吐，而要同时测量目标 workload 下的 hit rate、P99
首 token 延迟、恢复行为、隔离边界和对象存储成本。

单机上还有一个与请求级 KV block 分配不同的启动约束：CUDA Graph 要先看到稳定的缓存地址，物理缓存若按捕获前的估算一次分完，就要用保守留白吸收后续 graph、workspace 和临时峰值；共享 GPU 或暖机路径不足以覆盖运行负载时，这份留白仍有价值。[vLLM v0.34.0 的 extensible KV cache](https://github.com/vllm-project/vllm/pull/56492) 在支持的 CUDA/ROCm 路径上先保留虚拟地址范围，仅映射暖机实际触及与捕获所需的页；暖机记录临时峰值，捕获后按可用显存扣除峰值预留与余量，由各 worker 可兑现的 block 数[定容量并提交到原址](https://github.com/vllm-project/vllm/blob/v0.34.0/vllm/v1/engine/core.py#L380-L420)，再供 scheduler 和 connector 使用。这是初始化定容，不是随请求自动伸缩，也不是另一套 KV layout 或逻辑 block 分配算法。共享 GPU 仍应保留显式利用率上限，净收益不足可关闭新路径；默认开启时不支持的组合会回到旧 sizing，显式强制启用不支持的组合则会在启动时拒绝。作者的 GB200 对照在相同显式 `0.92` 下容量反而略减，发行说明也报告部分高并发模型的 TPOT 上升，不能由更大的默认池推出普遍加速或不会 OOM。

启动定容还要核对服务声明的最长序列能否落在各 worker 都能兑现的缓存容量内。[vLLM v0.2.7 的初始化](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/engine/llm_engine.py#L259-L298)让各 worker 先估可分配的 GPU block，再取最小值；本版在配置的 `max_model_len` 超过「最少 block 数 × 每 block 的 token 数」时拒绝启动，CPU swap 不计入这条比较。通过比较只表示没有触发这一拒绝，实际分配和暖机仍须完成，也不替代运行时并发、请求长度和模型有效上下文的验证。无法兑现时，先查预算最紧的 worker，再复核对外的长度配置，不能把各卡容量相加来承诺服务长度。<!-- source-family:SF-2024-VLLM-0-2-7 -->

分层状态继续扩展后，release unit 也不能只写成“KV backend 版本”。同一 request 的 cache layout、tier
policy、Pipeline connector handshake、scheduler accounting、frontend/parser 与 input validation 必须解析到
一组兼容 revision：

```text
request + protocol identity
→ typed KVCacheSpec / block layout
→ per-request tier and offload lifecycle
→ connector handshake across pipeline ranks
→ scheduler-visible transfer and token accounting
→ parser / frontend result and pre-GPU security gate
```

Cache manager 拥有 layout，tier policy 拥有 load/evict hook，connector 拥有跨 stage transfer completion，
scheduler 只在这些状态验证后推进 token frontier；parser 则不能用协议兼容假设掩盖 request-id、tool-call、
reasoning 或 UTF-8/config validation 差异。vLLM v0.23.0 为这些 owners 同时演进提供 release-scoped evidence，
不证明任意 feature combination 已 production-safe。HBM-only、单 frontend、无 connector 的旧路径在小规模、
稳定 workload 中仍更简单；feature gating 与 fail-fast compatibility 优先于强行组合。

### 从移动 KV 到移动 Attention Compute

传统 KV offload 把冷状态放到 host memory，再在 attention 前搬回 GPU；当上下文较短或链路足够快时，它保持单一计算设备，最容易维护数值和调度语义。长上下文让 KV transfer 本身主导 step 后，只移动数据会把 HBM 容量压力改写成 PCIe/CXL 带宽压力。另一条分支是让一部分 KV 留在 CPU memory，并让 CPU 对本地 token 计算部分 attention，GPU 同时处理自己的 resident KV，最后在明确的 layer boundary 合并结果。

这把 KV location 与 compute placement 变成联合状态。Cache manager 拥有每段 KV 的 identity、residency 和可见 epoch；hybrid scheduler 决定 CPU/GPU token partition 与负载平衡；CPU partial-result producer 和 GPU concatenation consumer 必须遵守层内、层间 dependency，只有两侧完成信号齐备才能推进 token frontier。CXL 或更大 host memory 可以扩大容量，却不能消除 NUMA、带宽和同步成本。

“部分 Attention 合并”也不是把两个分别归一化的输出直接相加：两侧看到的 key 集合不同，各自 softmax 分母也不同。若把同一 query 的可见 keys 分区，两侧需同时提供局部归一化统计，才能按其在全局分母中的权重合并 Value 加权和；原理同第14章的分块 online softmax。具体实现可以改变中间表示，但不能丢掉这个全局归一化依赖。分区可并行，最终输出仍必须等候两侧所需统计与数据。

收益来自少搬数据并同时使用 CPU/GPU，代价是 CPU throughput、跨设备同步、partial-result merge、动态失衡和 host-memory ceiling 都进入 critical path。GPU 能容纳 working set、CPU 明显过慢、互联抖动或依赖协议无法验证时，应回退 GPU-only attention 或普通 whole-cache offload。作者报告的速度只绑定其模型、硬件、长度和实现，不是 vLLM 当前功能或通用 serving 结论。

<!-- source-family:SF-2026-ARXIV-2604-18529 -->

### 从 Whole-cache Offload 到 Sparse Working-set Prefetch

KV tiering 若每层都把完整历史搬回 GPU，只把容量问题变成 PCIe/network bandwidth 问题。长 Agent Decode 的另一
分支是让完整 KV 留在 pinned CPU 或 remote prefill-side memory，预测下一层可能读取的 block/head，只把 working
set 预取进 HBM，并让 prefetch、gather、attention 与 cleanup 流水重叠：

```text
complete cold KV in host / remote tier
→ query-dependent sparse block-head selection
→ versioned prefetch into staging buffers
→ attention consumes only completed working set
→ cleanup / reuse, with dense fallback on miss or drift
```

Tier manager 拥有 location、capacity 与 freshness；selector 拥有 model/workload revision；connector/NIXL path 拥有
transfer completion；scheduler 只有在依赖状态可见后才能推进 token frontier。它用 selector error、prefetch miss、
NUMA/host contention、remote retry 和 staging capacity 换取 HBM residency，不能把“远端更大”写成“推理更快”。
OasisKV 的 vLLM prototype、H100/RoCE 与指定长上下文实验支持机制可行性，不证明其他 interconnect、continuous
multi-tenant arrival 或 tail SLO 下的净收益。Whole-cache offload 在链路充足、实现简单时仍成立；HBM 足够或
selector 不可信时 dense residency 最可靠。

## 异步执行：提前准备，不提前提交

前面改变了状态放在哪里；另一个独立问题是 CPU 何时准备下一轮输入。GPU 正在执行本轮时，如果下一轮大部分 metadata 已可确定，CPU 可以先准备不依赖未知结果的部分，再用真实采样结果补齐。重叠节省等待，却不能把猜测变成已提交的模型输出。

在[请求生命周期的Host critical path边界](./42-what-happens-during-inference.md)下，一个单node engine分支可只提前一轮预测continue、准备metadata与输入buffer，等真实sampled token早反馈回填；再把vocab-sharded logits经all-to-all转成sequence分片，让各worker完成自己的采样。[Albireo的受限单node路径](https://arxiv.org/html/2606.01927v1#S4)还保iteration length、结束后的多余block回收、padding丢弃及统一RNG消费，预测不拥有token提交权。RNG副本、通信与异步状态均增加费用，收益随TP、batch和fabric变化，TTFT可基本不变；多node/PP、取消或采样一致性未验时，保同步准备、原sampling和已验TP，不把吞吐均值或作者生产观察授为通用SLO。<!-- source-family:SF-2026-ARXIV-2606-01927 -->

### 异步调度跨越 Pipeline Stage 后，Request State 也要分布式提交

单 stage 的异步 scheduler 可以在上一轮 device work 尚未完全返回 CPU 时准备下一轮，减少 host bubble；
同步调度在控制路径较短、调试和取消语义优先时仍更简单。加入 Pipeline Parallel 后，问题不再只是“CPU
是否等待 GPU”，而是多个 stage 对同一 request 的 token frontier 何时达成一致：

```text
Engine Core schedules request/token rows
→ stage 0 starts work and emits ordered handoff
→ downstream stages consume the same schedule epoch
→ final stage returns committed token results
→ Engine Core advances request state or reconciles abort
```

中间 stage 的 completion 不能独立宣告 token 已提交；chunked request、abort/retry 与 empty row 都必须保持
stage ordering 和 row identity，否则下游可能消费旧 activation，CPU 又把同一 token 重排。异步 PP 可以覆盖
host orchestration，却新增 in-flight schedule epoch、cross-stage backpressure、cancellation propagation 与恢复
状态。vLLM v0.16.0 的 release/PR 证明该版本开始支持并修正这一实现路径，不证明任意 PP topology 都会提速；
其公开 benchmark 未完整披露 hardware 与 workload contract，因此正文只保留 distributed request-state
commit 机制。

异步 PP 的逻辑提交还需要物理输入隔离：静态 CUDA Graph 绑定固定地址，CPU 提前准备下一批时，不能覆盖 GPU 仍在读取的 buffer。一个受限分支为每个 batch size 捕获绑定两份输入 buffer 的图，交替准备与执行；跨轮复用 sampling metadata 时，还必须保持 request row、batch 成员与列位置相容，不能只凭大小相同沿用旧 penalty。传输也可先完整交换一次 hidden-state schema，再由共同 scheduling output 推出本轮 batch shape，预分配并接收 tensor；省掉的是稳定 keys、dtype、device 与结构下的重复元数据，不是去掉 stage 数据依赖。[SiPipe 的 v1 插件研究](https://arxiv.org/html/2506.22033v1)支持这种执行分支，不代表当前 vLLM V1 已默认实现或通过任意重排、取消与恢复验证。Host sampling、logits 搬运、多进程 IPC、metadata 副本、双 buffer 与 graph 捕获均计入完整成本，平均 decode TPOT 不替代 TTFT 或 tail SLO；批次复用条件、buffer 消费完成或 schema 无法确认时，应保留同步 input preparation、重新建立完整 metadata 与现有 request-state commit 路径，而不是以 CPU 空闲批准无冲突重叠。<!-- source-family:SF-2025-ARXIV-2506-22033 -->

异构生成stage也不能仅按最后一个token stage判断请求完成：AR、codec与diffusion各保自己的调度和state，外层orchestrator只拥有admission、stage推进、sticky replica、abort及client progress，重payload由connector搬运。下游可先接placeholder，再随upstream chunk经data-plane计算，而不为每chunk重复control-forward；client-emitting结果与下游输入分开，只有声明的final-output stage集合全部drain才结束请求。长期session再增加独立身份、retention与fence，不把latent buffer混进engine KV。[vLLM-Omni的有限对照](https://arxiv.org/html/2610.09307v1)支持这条异构runtime分工，不认证全部pipeline默认或取消/会话安全；MRv2仍有启动guard和高并发失败，更多音频replica亦会使高负载RTF退步。Warm-cache语音、不同硬件/recipe与one-session health不可当完整质量或tail SLO，input/output、所有engines、connector、session驻留与全部冷/热成本须分别计价。状态、chunk或质量失配时回full-payload handoff、较窄已验收pipeline和独立输出/控制gate，不由统一runtime签发物理effect或普遍加速。<!-- source-family:SF-2026-ARXIV-2610-09307 -->

## 从重建进程到恢复执行状态

容器镜像、权重缓存和预热副本分别减少软件安装、model load 与容量到达等待；当 kernel warmup、graph compile、
CUDA context 和 runtime setup 本身已进入冷启动 critical path，下一步才是保存 host 与 device execution state：

```text
image + immutable weights
→ warmed engine / prewarmed replica
→ quiesce serving runtime
→ checkpoint host process + device mappings/state
→ restore under a compatibility gate
→ rebuild external connections and admit traffic
```

Snapshot owner 必须冻结 model/runtime revision、GPU architecture/topology、driver/CUDA、filesystem、network/
credential freshness 与 quiesce epoch；readiness 只能在 external connections、KV policy 和 health checks 重建后重新
成立。它以更快的 capacity arrival 换来 privileged restore agent、大 artifact、tampering surface、stale file descriptor、
device mismatch 和 multi-node partial restore。小模型、频繁 revision、跨硬件迁移或强 portability 场景继续适合普通
cold start/weight cache；snapshot 不是 image 的普遍替代。

NVIDIA Dynamo Snapshot 证明了 single-GPU preview 路径可以保存这类状态，并明确保留了未 upstream CRIU 优化、
multi-GPU/multi-node 与 live-traffic 空白。本章因此吸收 restore contract，不保留厂商 startup multiplier，也不把
preview 写成 vLLM 当前稳定能力。

保留一个sleeping engine也不等免费保留容量：权重/KV可以卸出，CUDA context与重复kernel binaries却可能继续占HBM，模型数增加时会挤掉active请求状态。[PhOSv1论文的受限测量](https://arxiv.org/html/2610.39999v1#S3)把这些常驻项与wake时才分配的model buffer分开，以daemon的API remoting共享context/去重binary、用placeholder和host checkpoint保恢复线索。相关preview代码早已有这类机制，本次只采用新论文给出的资源与兼容边界，不声称机制于本窗全球首次。LFU与总memory cap是有限容量控制，不让无限模型免费驻留；launch remoting有开销，共context假设engine受信任，不提供不可信租户隔离，CUDA Graphs尚不支持。单server八A800配置的测量实际均在单GPU，10model低率十分钟Poisson trace与16/23model的启动/内存人口不能拼成任意负载收益；queue/coldmiss也影响TTFT，连接时间不等完整启动。初始化、driver/context service、host/device checkpoint、buffer与weights恢复、所有重连和回归均付费；兼容性、隔离或净预算不合时保独立context、原sleep/冷启动与前述snapshot gate，不从较少resident bytes批准生产autoscaling或SLO。<!-- source-family:SF-2026-ARXIV-2610-39999 -->

## Failure 与 Backpressure

Serving engine 还必须处理客户端断开、GPU worker failure、KV load failure、queue overload 和 tokenizer/model mismatch。Backpressure 应在 admission 和 queue 层显式表现，而不是等待 HBM allocation 失败。

正确性测试要覆盖 prefix hit/miss、block reuse、preemption、cancellation 和相同 prompt 在不同 batch composition 下的输出一致性；性能测试则绑定目标版本，因为 scheduler 与 cache manager 正在快速变化。把错序返回和慢消费者分开注入：前者查 B 的计算前沿与 A 的引用是否都正确，后者查队列是否有界、已完成请求是否仍占着页。只看最终吞吐，二者都可能表现为可接纳的新请求越来越少。

## 从机制演进到系统设计

vLLM 这类 engine 的职责从单一 CUDA Serving 扩展到多 backend 后，执行身份必须包含 compiler/runtime version、dispatch target 与真实 kernel path。平台声明“允许使用某 accelerator”不能替代 observed dispatch receipt，否则性能和正确性都无法归因。

更多 backend 提高可移植性，却增加 feature gap、fallback silence 与 profile drift。目标设备或 kernel 未被运行时证据确认时，应回到已验证 backend 或明确标记 CPU/GPU fallback；framework 名称本身不拥有硬件执行事实。

## vLLM 和其他引擎的边界

vLLM 适合把“通用 LLM serving”做成工程产品：API、调度、batching、KV 管理、分布式执行、模型适配。

它和 TensorRT-LLM 的关注点有重叠，但历史主线不同。TensorRT-LLM 更突出面向 NVIDIA GPU 的 engine / kernel / quantization 优化；vLLM 更突出 serving scheduler 与 KV Cache 管理。二者都在持续扩展，不能把这种主线差异误写成互斥功能表。

它和 SGLang 也有重叠。SGLang 论文从 structured language model programs 与 RadixAttention 切入，但当前两者都覆盖更广的 Serving 能力。章节比较应回答“各自用什么核心抽象组织 runtime”，而不是根据某个版本断言只有谁支持某项功能。

## Trade-off

vLLM 把许多系统复杂度封装起来，但使用者仍然需要理解底层约束。

长上下文请求会消耗大量 KV blocks；高并发会放大 scheduler 和 memory manager 压力；多租户场景还要考虑配额、公平性和隔离。

因此学习 vLLM 不能停留在命令行参数，而要看它在知识树中的位置：它是把 LLM runtime 的核心状态管理产品化。

## 本章在知识树中的位置

```text
KV Cache → PagedAttention：状态放置
可变长请求 → Continuous Batching：迭代选工作
两者在 vLLM engine 合作 → 可接入 KServe LLM / AI Platform
```

vLLM 是从单个推理优化走向 production serving engine 的关键节点。

## 自检问题

1. 为什么 vLLM 不能只理解为 PagedAttention？
2. vLLM 的 scheduler 和 block manager 分别解决什么问题？
3. Continuous Batching 和 PagedAttention 为什么互补，而不是只能共同使用？
4. vLLM 和 TensorRT-LLM 的关注点有什么不同？
5. 本章核验的 `v0.19.0` Engine V1 中，API server、Engine Core 与 worker 的 ownership 怎样划分？
6. 为什么 scheduler output 同时也是 memory reservation decision？
7. KV Cache 跨越 HBM、host memory 与 object store 后，为什么 ownership 和 identity 会成为正确性问题？
8. vLLM 在 AI Platform 中通常处在哪一层？
9. 为什么 nano-vLLM 可用于学习主路径，却不能作为 vLLM V1 的架构证据？
10. 为什么 RoPE re-rotation 不能单独证明 independently compiled KV 可安全组合？

## 小结

vLLM 将 request lifecycle、token scheduling、KV block ownership 和 GPU execution 组织为一个 Serving engine。PagedAttention 是历史起点，本章采用的 V1 Engine Core 案例则说明这些机制如何围绕请求状态组合。它们可以分层改进，却必须共同满足“先准备可读写状态、再执行、按依赖提交与释放”的条件。

第51章继续比较另一种 runtime 抽象：当请求之间存在可复用的程序结构和 prefix tree 时，scheduler 还可以利用哪些信息。

## Review notes

- `SF-2025-VLLM-15114`：[W12 确版对照](../../papers/2025/weekly/2025-W12/_sources/EVIDENCE.md#vllm-v081预处理结果的容量记账)与 [#15114](https://github.com/vllm-project/vllm/pull/15114.diff)。只采 wrapper 解包、张量叶和 LRU 逻辑计量；未运行淘汰、RSS 或 GPU 回归。

- `SF-2026-ARXIV-2611-05150` — Daily2026-11-05补Nov04；exact-v1 §1–6必要，2+2+2=6，缓存/数值正确性受影响域深入。仅live-plane覆盖、同batch数值与变batch身份、position-noise不等GPU冷/热bitexact；保87/1319反转、小样本/packed质量界、TTFT/TPOT与PD错误处理不matched、Poisson失败与全部费用，不授普遍加速/质量保证。未核实现/复现。root R1准入/R3必要与actualowner窄PRE通过；nov05_daily_author实际SAVE后自读，sole actualPOST待root，不预本日完成。

- `SF-2026-ARXIV-2610-39999` — Daily2026-10-31/Oct30新论文受限测量事件，原2+2+2=6；root实际读exact-v1 §3–5/currentabs/notice/Fri30日组，作者复用必要层，不冒称同附件亲读。作者另有限核官方README/单commit身份，July created/pushed/commit不代当时公开，代码核心first未定不计本窗机制新；只采用sleep驻留资源/受信任daemon与launch兼容边界，人口/费用/无Graph/非隔离近正文。未核代码/复现，依root双锚窄授真实保存并完整新增/直接双侧/本人注自读，待一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2606-01927` — Daily2026-06-03补Jun02自然日；exact-v1必要Source、完整actual-owner/PRE及日期准入见本日SUP_MODEL_B4_20261024与SUP_NEXT_REVIEW_20261024。只落实已独核通过的受限机制及主要反侧，未核代码或复现；root实际读取完整直接两侧后按批准稿保存，非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- **HybridGen（arXiv:2604.18529v1；Status: Experimental）**：支持 KV residency 与 CPU/GPU attention compute placement 联合控制、partial-result dependency 与反馈调度。作者的 `1.41×–3.2×` 只属于所披露实验设置，不证明其他模型、互联、continuous batching 或生产 tail-SLO 下的净收益。https://arxiv.org/abs/2604.18529v1

- NVIDIA Dynamo Snapshot（execution-state restore preview；Official Engineering Evidence）:
  https://developer.nvidia.com/blog/nvidia-dynamo-snapshot-fast-startup-for-inference-workloads-on-kubernetes/

本轮 Review 将 vLLM 从“PagedAttention 加 API”扩展为 request state、scheduler、KV Cache manager 与 workers 协作的 serving engine，并把与 TensorRT-LLM/SGLang 的比较改为历史主线而非互斥功能。第46章讲调度粒度，第47章讲 KV paging，本章讲这些机制如何进入完整 runtime。

时效性边界：本章已在 2026-07 按 stable V1 architecture、V1 guide 与 LoRA
feature documentation 核验。进程数量、scheduler policy 和 feature support
仍是版本化实现；稳定结论仅限 ownership 与 request/KV execution contract。

2026-07-30 增补 nano-vLLM 边界说明：将其定位为第42～46章的最小实现案例，
不把教学实现的队列、phase policy 或类结构当作 vLLM V1 的当前架构证据。

Primary-source 校验入口：

- nano-vLLM repository and stated lightweight scope:
  https://github.com/GeeeekExplorer/nano-vllm
- vLLM V1 Architecture Overview: https://docs.vllm.ai/en/stable/design/arch_overview/
- vLLM V1 user guide and unified scheduling boundary: https://docs.vllm.ai/en/stable/usage/v1_guide/
- vLLM V1 alpha architecture announcement（historical boundary）:
  https://blog.vllm.ai/2025/01/27/v1-alpha-release.html
- vLLM LoRA feature documentation: https://docs.vllm.ai/en/stable/features/lora/
- PagedAttention / vLLM paper: https://arxiv.org/abs/2309.06180
- vLLM v0.26.0 release: https://github.com/vllm-project/vllm/releases/tag/v0.26.0
- vLLM PR #47063, workload identity for object-store KV tier:
  https://github.com/vllm-project/vllm/pull/47063
- vLLM PR #47987, DP-replica-aware shared offload region:
  https://github.com/vllm-project/vllm/pull/47987
- vLLM v0.23.0 release（version-sensitive typed request-state evolution）:
  https://github.com/vllm-project/vllm/releases/tag/v0.23.0
- SemPIC（Status: Experimental；position-independent KV 的语义可组合性案例）:
  https://arxiv.org/abs/2607.28069
- vLLM v0.16.0 release（版本事实）: https://github.com/vllm-project/vllm/releases/tag/v0.16.0
- vLLM PR #32618（async scheduling + Pipeline Parallel request-state path）:
  https://github.com/vllm-project/vllm/pull/32618
- OasisKV（sparse off-HBM working-set prefetch；Status: Experimental）:
  https://arxiv.org/abs/2608.08097

- `SF-2026-ARXIV-2610-09307`，vLLM-Omni，Experimental：supplement_20260311实际exact-v1 §2.1–2.6与§5.1–3/5.6必要原证审阅，评分2+2+2=6；root必要Source及Ch50实际完整PP/restore邻接逐字PRE通过，确认差额后深入异构stage控制/数据/会话与final-output集合分责。MRv2失败、replica反退、冷缓存/单fixture和全链成本近文，不授全部pipeline/取消/会话安全或普遍加速。root非写入者已actual顺读253–316完整邻接/新增276及本人416注，回对必要源，POST通过；不预授本日完成。https://arxiv.org/html/2610.09307v1

- `SF-2026-VLLM-0.34.0` — Weekly 2026-W47，GitHub release 归属 2026-11-17（北京时间）。[发布说明](https://github.com/vllm-project/vllm/releases/tag/v0.34.0)、[Runner PR #63373](https://github.com/vllm-project/vllm/pull/63373) 与 [KV PR #56492](https://github.com/vllm-project/vllm/pull/56492) 对照精确 tag 的启动校验、worker 暖机/捕获和 Engine Core 最终提交。评分 `2+2+2=6`，对实际启动资格和内存正确性局部深入。只采 Engine 与 Runner 分离、启动保址及尺寸收敛；保留同利用率容量反例与高并发 TPOT 反侧，不复现、不授生产组合兼容或 OOM 保证。独立 PRE 通过，保存后自读；实际写后复核见本周报告。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-17090:start -->
- `SF-2026-ARXIV-2606-17090` — Daily `2026-06-13`；primary `arXiv:2606.17090v1`；Books review `books-review:SF-2026-ARXIV-2606-17090`。

  **已吸收的语义增量：** Apple ANE runtime 的执行身份必须绑定 macOS/ANE compiler版本与实际dispatch target；direct graph/program路径才能区分“允许调度到ANE”与“确认在ANE执行”。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17090:end -->

- `SF-2025-ARXIV-2506-22033` — Daily `2025-07-01`补Jun30自然日；[SiPipe exact-v1](https://arxiv.org/html/2506.22033v1) §2.2/3–6/7.1–7.5。2+2+2=6，WAR/versioned input与稳定schema→schedule shape具体差额局部深入；保row/batch复用条件、host/graph/logits/IPC全费用及同步prepare/完整metadata退路，不授当前V1默认实现、代码核验、任意并发正确性、复现或生产SLO。Boyle实际写入并自读；root本日ROOT_REPAIR_REVIEW§8必要Source/分数/actual owner及随后逐字PRE窄位许可通过，§13实际非writer POST通过、接纳整合并释放指定窄位。
