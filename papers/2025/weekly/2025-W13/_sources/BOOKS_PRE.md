# W13 Books PRE 与实际写入

默认不写共享文件。主线明确授权 Ch17、Ch56 的窄写入，并在 W08 释放 owner、核实际相邻段后另授 Ch24、Ch83。四章各一段、一条 Review note；下文只记录实际写入和作者读回，不签独立 POST。Learning State 与索引未改。

## Ch83 / AGENT-MCP

[现正文 Data Layer 与 Transport Layer](../../../../../books/part-07-agent/83-mcp.md#data-layer-与-transport-layer) 已分清 framing、能力和业务授权，但把 Streamable HTTP 概括成“可结合 streaming”，没有区分旧 SSE 路由与新版请求生命期。建议在该段业务授权句之后、`Server Primitives` 前加入：

> 对接历史实现时，先核传输代际，再核已协商的协议能力。[2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports#http-with-sse) 的 HTTP+SSE 需要服务端提供接收消息的 SSE 地址和发送消息的 POST 地址；[2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#streamable-http) 把它们改为单一 MCP endpoint。POST 的请求响应可能是 JSON，也可能是 SSE，常驻 GET 流并非必备。断开传输不等于取消业务请求：发送方应明确发取消通知，可选续传也不授副作用恰好一次。客户端应分别核对传输支持、协商版本、能力及业务授权；SDK 版本号不能代替这些检查。<!-- source-family:SF-2025-MCP-2025-03-26 -->

不把历史 revision 定义当当前 2026 revision，也不把 SDK 1.6.0 当 Streamable HTTP 的证据。SDK 所有权分责保留在报告；无需把过时 API 路径写入 Books。

**实际写入及作者读回：** [Ch83 §Data Layer 与 Transport Layer](../../../../../books/part-07-agent/83-mcp.md#data-layer-与-transport-layer) 第 69 行、Review note 第 558 行。落在历史传输概括之后、Server Primitives 前，明确 GET 405、断连不等取消、可选消息恢复不等副作用恰好一次。W08 的 SDK 1.3.0 握手段第 276 行仍在原处论证，未改文字。待非写者 POST。

## Ch56 / INFER-SCHEDULING

[现正文](../../../../../books/part-05-inference-system/56-inference-scheduling.md) 已讨论排队/工作表 reconcile 和跨模型 placement。建议在第 491 行 FlashInfer 空 KV 试算案例之后、下一种实现前，仅补充 kernel 与调度分层：

> 即使 Prefill 与 Decode 仍各自保留工作表，已经排定的两件工作也可由同一 GPU kernel 承接。[FlashInfer 0.2.4 的 POD](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.4/flashinfer/pod.py) 把一侧单 prefill 的 Q/K/V 和一侧带 paged KV 的 batched decode 交给联合执行，分别返回结果。它不决定何时接纳哪条请求，也不使两侧的 KV、布局或状态合并；AOT wheels 当时还明确去掉了该实现。计划和发布包须分别验证，形状、构建能力或实际请求预算不合时，保留独立 kernel 与原调度策略，用完整 TTFT、TPOT 和公平性验收益，不用合并调用次数替代。<!-- source-family:SF-2025-FLASHINFER-024-POD -->

**实际写入及作者读回：** [Ch56 §Decode Batch](../../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length) 第 493 行、Review note 第 2688 行。正文在 #728 空 KV 占位之后、Co-serving 之前，两侧保留。根据通过的窄 PRE，最终文本明确 [#956](https://github.com/flashinfer-ai/flashinfer/pull/956.diff) 撤 AOT binding/build，但精确 Python 0.2.4 仍以 URI 查 prebuilt 或走 JIT；不采用当前文档、跑分、默认开启或普适 ABI。待非写者 POST。

## Ch17 / MODEL-TRANSFORMER-LAYER

[改变子层顺序与内部计算图](../../../../../books/part-02-model/17-transformer-layer.md#改变子层顺序与内部计算图) 已有跨分支改变信号的 FAL、有限排列搜索，但还没有**从现存无 Attention 残差链保参数地降低执行深度，并与实际删层对照**的证据。插在 FAL 样例后、Composer 搜索前：

> 去掉夹在中间的 Attention 后，一串 FFN 残差仍然串行：后一个 FFN 读到已经被前一个改写的状态。[FFN Fusion v1](https://arxiv.org/html/2503.18908v1#S3) 改用融合组最后一层的归一化处理共同入口，让各 FFN 保留各自权重并行求增量，再求和写回一次。拼接权重只与这份并行求和等价，不等于原串行函数，也不是删掉同样多的 FFN。受测 Puzzle-49B 的并行组在相近时延变化时比删层组更能保留测得质量，但加大融合范围或纳入敏感的末层仍可退步；蒸馏恢复要另计训练。253B 分组还受单 GPU 显存限制。应把分组、显存、同步和训练预算绑定到质量—时延对照；失配时保留串行或较小并组。<!-- source-family:SF-2025-ARXIV-2503-18908 -->

**实际写入及作者读回：** [Ch17 §改变子层顺序与内部计算图](../../../../../books/part-02-model/17-transformer-layer.md#改变子层顺序与内部计算图) 第 453 行、Review note 第 1486 行。在 FAL 的同层信号重排和 Composer 的离线排列搜索之间，保留参数分支、串行归约与更宽算子的费用，明确拼接只等价于并行和；删层、末层、蒸馏和 253B 分组约束写在同段。待非写者 POST。

## Ch24 / MULTIMODAL-GENERATIVE-PARADIGMS

[Flow Matching 速度场](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向) 已分开场、混合场与 solver 的误差。建议在当前 Euler 段之后添加机制限定（原邻段仍保留）：

> 采样时还可以分别调两件事：每一步如何混合条件与无条件速度，以及前几步是否采用网络给出的速度。[CFG-Zero* v1](https://arxiv.org/html/2503.18886v1#S4) 在无条件预测 u 张成的一维子空间上逼近条件预测 c；若 u 非零，最小化 ∥c−s·u∥² 得 s=(u·c)/(u·u)。这是局部目标的数学解，不是真实场最优性的证明，也不是此处对运行代码的验证。另可在前几步将更新所用速度置零，并非把初始噪声改成零。后者在表 1 的 400M class-conditional Flow Matching/ImageNet-256 第 160 epoch 已有小幅反退，不能顺手设成默认；表 2 的 700M SiT-XL 是另一组对照。绑定 checkpoint、solver、步数和 CFG，对两个开关分别验质量与开销；失配时保留原场。<!-- source-family:SF-2025-ARXIV-2503-18886 -->

公式依据是 Eq.10 直接求一维 least squares；v1 HTML Eq.11 存在分子不一致，不声称该处原式正确。

**实际写入及作者读回：** [Ch24 有限区间 CFG 后](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 第 586 行、Review note 第 8194 行。按最终 PRE 改落位：有限区间 CFG（第 584 行）→不换 checkpoint 调混合/零速度→原封不动的 W08 Model-guidance 训练分支（第 588 行）。正文使用 400M 表 1 的 FID 2.84 vs 2.85、sFID 4.56 vs 4.97，保 Eq.11 印式问题和 runtime 非证据。待非写者 POST。
