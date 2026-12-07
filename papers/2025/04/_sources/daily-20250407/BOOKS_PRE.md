# 04-07 Daily：两处可独立审的窄 Books 拟案

作者只拟案，尚未取得非作者正式证据回执、PRE 或共享章写权，不写 Books、不预签 POST。已读项目背景、学习理念、写作指南、ROADMAP 归属、目标段和交接上下文，并检查当前共享 diff；两章均有在途修改，落笔前须协调 owner 并重确认两肩，不动已有 hunk。

## Ch14：跨后端归并先统一空子状态

Owner `MODEL-SELF-ATTENTION`。[当前正文 §FlashAttention 优化的是执行，不是模型语义](../../../../../books/part-02-model/14-self-attention.md#flashattention-优化的是执行不是模型语义)已有从首个非空 tile 开始的重标公式，后文「数值与实现边界」已有全 mask 行和 mask sentinel；[Ch50](../../../../../books/part-05-inference-system/50-vllm.md#从移动-kv-到移动-attention-compute)已有分区 softmax 不能直接相加。这些不处理**部分状态 producer 和 merge consumer 对空分片 LSE 的编码各不相同**，且一边空、整行空是不同条件。只在 Ch14 放这一条实现契约，不复制归约式到 Ch50。

两肩（当前约 789/791 行）：上为以「旧累计量随新最大值同步重标」起、末附 FlashAttention 原始 §3.1 的完整段；下为 `它没有改变：` 及其原代码块。候选单段：

> 若各块先自行归一并把 `output + LSE` 交给另一个 kernel，空子块也属于这份接口：没有合法 Key 时它应给总分母贡献零质量，不应由某个浮点符号取得非零权重。[vLLM v0.8.3 的 MLA 归并](https://github.com/vllm-project/vllm/blob/v0.8.3/vllm/attention/ops/triton_merge_attn_states.py#L55)在普通与分块 Prefill 混批的受影响路径里，先把 FA2 对零长度返回的 `+inf` 转成与 FA3 一致的 `-inf`，再重标归并；另一部分的 LSE 有限时，空段的归一化权重为零。但归并仍加载两边的输出做乘加，空段向量须有限（可由生产端置零），或由归并端在乘加前屏蔽，否则 `0 × NaN` 仍会传播。两边都空仍须由上游排除，或为全 mask 输出单立语义，这段修复不定义它，也不能把所有真实溢出都改成空。应把有效长度、producer/consumer 后端与精度绑定，对一边空/全空及普通非空分别回归，计入状态检查和归并代价；不确定时回退已核的单路径或先显式分离空段。<!-- source-family:SF-2025-VLLM-V083 -->

独立要核：在 exact tag 的 MLA 调用链与 merge 两侧输入核 sentinel、另一段 LSE 有限时空段权重归零，以及两边输出均参与乘加的边界；不要求证明生产端实际产出 NaN。不要把 03-26 合入当 04-06 首公开，也不授生产安全/全 mask 支持。[作者证据](EVIDENCE.md#vllm-v083原生窗口兼容门与空-attention-子状态)。

## Ch45：先锁定 KV 消费层的命名空间，再谈物理放置

Owner `INFER-KV-CACHE`。[当前正文 §从连续 Tensor 到 Block 管理](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从连续-tensor-到-block-管理)已有静态预留 vs 动态增长，后面有 page identity、residency 和复用；[Ch19](../../../../../books/part-02-model/19-kv-cache.md)拥有 tensor 层内布局，[Ch23 §Early fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#early-fusion)拥有视觉/语言表示责任，均不把同编号模块直接当作同一 cache consumer。只补运行时首次物化前 `执行模块身份 → 层号 → 执行设备` 的顺序，不把它变成跨设备迁移或图像 KV 新章节。

两肩（当前约 153/155 行）：上为「最简单的实现为每个请求预留最大连续 KV buffer」一段；下为「按需扩展连续 buffer 又可能需要重新分配与复制」及 Ch47 交接。候选单段：

> 即使采用最简单的静态预留，也要先确定哪个计算模块读该缓存，再按它的执行设备放置。在多模态模型中，视觉塔第 0 层与语言 Decoder 第 0 层共享数字编号，并不共享 cache consumer；权重 offload 到 CPU 或磁盘也不表示这个 Decoder 在那里算。[Transformers v4.51.0 的有限修正](https://github.com/huggingface/transformers/blob/v4.51.0/src/transformers/generation/utils.py#L1746)先用 Decoder 对象找模型内的路径，再匹配各层设备或继承整个模块的映射；未提供 `get_decoder()` 的模型仍走旧匹配路径，不能据此保证任意自定义拓扑或缓存类型。运行时应把模型路径、层映射和实际执行设备一起验收，分清分配、offload 跳转和重建费用；层身份或 placement 不能确认时，先显式指定并验证映射，或回退已验的单设备配置，不因缓冲已分配就开始生成。<!-- source-family:SF-2025-TRANSFORMERS-V4510 -->

独立要核：旧按路径中任一 `.<idx>.` 匹配，新的 `get_decoder()` 命名模块、子串/父路径规则、无接口回退及覆盖检查；Gemma-3-4B-it BF16 的文本两步回归不代任意 topology 或真实访存收益。[作者证据](EVIDENCE.md#transformers-v4510静态-kv-必须绑定实际消费层的设备)。

## 已覆盖，不开新窄位

- Llama 4：`MODEL-LONG-CONTEXT` Ch22「Local 与 Global Attention 是互补算子」及前面的目标距离/温度验收已分层读取范围、任务、训练长度；Ch21 已有总/激活与共享路由，Ch23 已有 early fusion 不消视觉前端与掩码。精确 iRoPE 组合和 10M/部署差额留日报，不发独立架构因果或复制三章。
- vLLM allocator 与 MooncakeStore：Ch47「当 Token 已被淘汰，Block 仍可能无法回收」保逻辑可见与物理回收分责；Ch50 V1/connector 兼容门与 Ch55「Handoff 状态机」已要求 release 组合单独验。v0.8.3 单组全局回退及 V0 store 是版本反例，只留报告。不按尚未实现的逐层传输或混合回收开段。
