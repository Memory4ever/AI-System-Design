# Daily Research — 2024-08-07

**规范：** V3
**窗口：** 2024-08-06 ～ 2024-08-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:02:29+08:00

## 1. 结论

今天最值得保留的是两个“不等于”。**约束输出的语法不等于验收内容**：OpenAI 的首发把受支持的 schema 编成解码约束，解决格式履约的一层；同日一份独立研究则用较早模型和不同协议测到格式压力下的任务退步。两者不是同一实验，不能把后者归因于首发实现。**跨层复用匹配分数不等于共享 KV**：LiSA 让后层接收前层尚未 softmax 的分数、在本层补差，并按 prefill 方阵与 decode 单行分账；这一机制已写入 Ch14。CogVideoX-2B 同日公开的模型和 3D Causal VAE 是可追溯的模型/codec 工件，不替后来论文、5B 或复现作证。

原始 CS 榜展示 557 New、53 Cross、360 Replacement，不是候选量。下表保留 50 个唯一家族：34 个首可核论文公开（MiniCPM-V 同族另有发行事件）、2 个首发产品/工件家族、14 个重要修订；31 项标准审阅、19 项深入审阅，1 处 Books 整合、2 项已有覆盖。已完成必要原文审阅与独立复核，未复现实验。机构历史目录的可见性缺口见 §5。

## 2. 来源覆盖

原榜、当天主题查询、定点排除及版本核对见[本日来源记录](../_sources/daily-20240807/DISCOVERY.md)。未扫描周频入口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)订位 SearchGPT 至 GPT-4o System Card 的日期段；当窗为 Structured Outputs，原字段 `Tue, 06 Aug 2024 10:00:00 GMT`。 | 已检查 | 首发接口，不以当前 API 行为反证或补写当时行为。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)在模型、解释性、Agent、可靠性切片定点找 08-06；[July Circuits](https://www.anthropic.com/research/circuits-updates-july-2024)在窗外。 | 受阻 | 当前目录不恢复当日官方研究档。 |
| SRC-GOOGLE-AI | [Research 2024-08 目录](https://research.google/blog/2024/08/)最早可见 08-09；结合 [DeepMind Blog 历史段](https://deepmind.google/blog/page/9/)与 [Publications](https://research.google/pubs/)定点查首发，ShieldGemma v2 对比原稿。 | 已检查 | ShieldGemma 未见新机制/评价；旧稿发布不改归属。 |
| SRC-META-AI | FAIR 2024 段[第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)末 08-08，向[第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)首 07-29 的夹口及当日 arXiv 作者原文定点检查。 | 已检查 | `2408.02666` 按 arXiv 当日公告；CyberSecEval 3 官方正文已于 07-23 发布，不重计。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)Qwen2 至 08-08 Qwen2-Math、08-09 Qwen2-Audio，按原时区落日。 | 已检查 | 当前可见的该段无本窗条目。 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/updates/#date-2024-08-02)与[作者仓](https://github.com/deepseek-ai)定点对读 08-02 磁盘上下文缓存与 08-06 的架构/训练/推理线索。 | 已检查 | 08-02 非本窗。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog)中 07-31 到 08-28 的相邻记录与[作者仓](https://github.com/MoonshotAI)当日项目线索。 | 已检查 | 可见平台段未见本窗事件，不代未存档的作者研究。 |
| SRC-TENCENT-HUNYUAN | 按用户设定暂停此来源及不可分割材料。 | 受阻 | 仅明确恢复后定点重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)找相关条目，定点回到 [CogVideo 发布记录](https://github.com/zai-org/CogVideo/blob/main/README.md)与 [2B 工件版本历史](https://huggingface.co/zai-org/CogVideoX-2b/commits/main)。 | 受阻 | 已核 2B 和 3D Causal VAE 同族双发布；其余当日 Research 目录未恢复。 |
| SRC-BYTEDANCE-SEED | [2024 论文](https://seed.bytedance.com/en/public_papers)、[技术博客](https://seed.bytedance.com/en/research)按语言、年份和返回 cursor 核对；英文论文 0→20→40，末页 `has_more=false`。 | 受阻 | 论文实际 47/52，中文与博客分页不完整；无证据把空页当零结果。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[千帆历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)2024 年 8 月附近、[作者仓](https://github.com/PaddlePaddle/ERNIE)限主线。 | 受阻 | 找不到可穷尽当日技术正文的档案。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)的 2025 年首次项目边界。 | 不适用 | 目标日 MiMo 研究源尚未成立。 |
| SRC-MINIMAX | [英语](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI)按窗口与长上下文/多模态/训练系统定位。 | 受阻 | 当前发布目录与回顾未恢复当日原档。 |
| SRC-ARXIV | [2024-08-06 CS New/Cross/Replacement 原榜](https://web.archive.org/web/20240806025052id_/https://arxiv.org/list/cs/new)，在规定分类按主题看完整相关题摘、对有线索的修订读精确版本。 | 已检查 | 按公告归属，不把 GMT 提交时间或后来会议收录当公开日。 |
| 表外：[OpenBMB](https://github.com/OpenBMB/MiniCPM-V) | 由 2408.01800 触发：作者变更日志的 08-03 技报日期、08-06 MiniCPM-V 2.6 发布和两个版本的模型卡分开核对。 | 已检查 | 2.5 正文的可核当窗公告与作者 08-03 引用的归属边界见 §5；2.6 工件历史现需授权，不以当前卡倒填。 |
| 表外：[Alpha-VLLM](https://github.com/Alpha-VLLM/Lumina-mGPT) | 由 2408.02657 触发：官方 README 发行历史及 [7B-768 工件元数据](https://huggingface.co/api/models/Alpha-VLLM/Lumina-mGPT-7B-768)定位首公开；当前读取到模型对象创建与训练代码发布日期。 | 已检查 | 模型目录和正文是不同事件；先发表正文的复查条件见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Introducing Structured Outputs in the API](https://openai.com/index/introducing-structured-outputs-in-the-api/) | 2024-08-06 | 把支持的 schema 从输出提示变成推理硬约束；2 + 2 + 2 = 6 | 深入完成 | 仅报告：首发的冷暖、拒绝与调用组合契约 |
| [CogVideoX-2B 与 3D Causal VAE](https://github.com/zai-org/CogVideo/blob/main/README.md) | 2024-08-06 | 开放可单独定位的时域压缩 codec 与视频生成器工件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#本章要回答的问题) 的表示、时间与重构合同 |
| [Evaluating and Enhancing Trustworthiness of LLMs in Perception Tasks](https://arxiv.org/html/2408.01433v1) | 2024-08-06 | 同样本重问投票并不能修复持续漏检，跨帧另有条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控地域、样本和检测任务的反例 |
| [Building a Domain-specific Guardrail Model in Production](https://arxiv.org/html/2408.01452v1) | 2024-08-06 | 将标签结构缩短为可解析的编码，缩短 guardrail 解码但要重新验质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同服务中的局部优化，不代线上 SLO |
| [MoDE](https://arxiv.org/html/2408.01505v1) | 2024-08-06 | 共享 LoRA 下投影，分别路由各秩的上投影，不再绑整专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定底座/任务族的共享和路由对照 |
| [Adaptive Planning with Generative Models under Uncertainty](https://arxiv.org/html/2408.01510v1) | 2024-08-06 | 不确定性决定何时用后续已计划动作、何时重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Gym 闭环经验，不给真实动作安全性 |
| [GPUDrive](https://arxiv.org/html/2408.01584v1) | 2024-08-06 | 将并行环境状态与模拟更新留在 GPU，分开模拟步速与学习吞吐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体环境、控制策略和资源边界 |
| [Dialog Flow Induction](https://arxiv.org/html/2408.01623v1) | 2024-08-06 | 用真实转移样例校准模型诱导的流程图，区分图覆盖与运行可靠性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线流程质量与覆盖不代在线约束履约 |
| [MiniCPM-V](https://arxiv.org/html/2408.01800v1) | 2024-08-06 | 自适应切片与固定大小查询压缩分责，端侧视觉 token 数和实际设备吞吐分验；2 + 2 + 2 = 6 | 深入完成 | 仅报告：2.5 技报和 2.6 发行各自限定 |
| [STBLLM](https://arxiv.org/html/2408.01803v1) | 2024-08-06 | 用结构化位置选择与显著权重的残差位在极低平均位数保质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有效位宽、内核与质量不可合成一项 |
| [Efficient Solutions for an Intriguing Failure of LLMs](https://arxiv.org/html/2408.01866v1) | 2024-08-06 | 长分类输入中，先保分类信息再预测可能优于直接塞满上下文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长文分类，不代通常的上下文能力 |
| [Re-Invoke](https://arxiv.org/html/2408.01875v1) | 2024-08-06 | 离线为工具建多个意图视图，在线分解查询后排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具召回不代调用验证 |
| [Generative Communication for Zero-Shot ObjectNav](https://arxiv.org/html/2408.01877v1) | 2024-08-06 | 对话可能把建议中的动作误读为已执行，通信和执行事实要分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RoboTHOR 与有限真实例，不授权物理使用 |
| [Cross-layer Attention Sharing for Large Language Models](https://arxiv.org/html/2408.01890v1) | 2024-08-06 | 复用未归一化匹配分数而非 KV，头对齐和本层低秩补差改变状态账；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#单层职责与跨层合作不是同一问题) |
| [Decision and Composite Risk in Language Models](https://arxiv.org/html/2408.01935v1) | 2024-08-06 | 将应拒答却放行、可答却拒绝及放行后的错误分开测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：NLI 和特定风险代理 |
| [Robustness of LLMs in Non-adversarial Scenarios](https://arxiv.org/html/2408.01963v1) | 2024-08-06 | 同义变体上分开净准确率与“原本正确却翻错”的方向性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自然文本变体与有限模型 |
| [Balanced Self Attention Matching](https://arxiv.org/html/2408.02014v1) | 2024-08-06 | 用同批相似度分布的平衡目标抗表示坍塌，替代直接逐特征对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉自监督与批内目标的范围 |
| [Self-Introspective Decoding](https://arxiv.org/html/2408.02032v1) | 2024-08-06 | 共享早层计算，以筛过视觉 token 的后层构造对比分支，而非重跑扰动输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 VLM/幻觉代理，不代事实校验 |
| [Mini-Monkey](https://arxiv.org/html/2408.02034v1) | 2024-08-06 | 改变跨 crop 分割目标的结构，再以 token 选择限制附加尺度代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图文/OCR 对照，不宣称裁剪可逆 |
| [LM-DPP](https://arxiv.org/html/2408.02103v1) | 2024-08-06 | 示范标注预算内显式在模型不确定性和样本多样性之间分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：按任务预算，代理模型不证明通用迁移 |
| [Generative Retrieval with Few-shot Indexing](https://arxiv.org/html/2408.02152v1) | 2024-08-06 | 用受检索器先验约束的多短 docid 分开索引与生成式查询，不为每次建库训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖索引/伪查询，需另验更新和三段成本 |
| [PanoFree](https://arxiv.org/html/2408.02157v1) | 2024-08-06 | 用跨视角引导及双路径闭环抵消顺序生成中的累积误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态全景的像素一致性，不是 3D 世界状态 |
| [ExoViP](https://arxiv.org/html/2408.02210v1) | 2024-08-06 | 用多类子验证器分数指导组合视觉程序的候选搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部工具代理与搜索预算 |
| [ReDel](https://arxiv.org/html/2408.02248v1) | 2024-08-06 | 把委派关系和事件日志变成可回放的调试状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名任务的整体系统对照，不提供自主操作流程 |
| [Spin glass model of in-context learning](https://arxiv.org/html/2408.02288v1) | 2024-08-06 | 在给定线性注意力与任务生成假设下，用优化权重近似解释任务多样性对 ICL 的作用；2 + 1 + 3 = 6 | 标准完成 | 仅报告：统计力学近似与合成设定，不外推真实 Transformer |
| [Perception Matters](https://arxiv.org/html/2408.02297v1) | 2024-08-06 | 将感知概率校准、时间聚合与找到目标的停止判断分开对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟导航，不签真实环境安全 |
| [Let Me Speak Freely?](https://arxiv.org/html/2408.02442v1) | 2024-08-06 | 任务正确与机器可解析是两个验收面，输出要求可能改变实测任务质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当窗首稿的模型、解析协议与混杂 |
| [UnifiedMLLM](https://arxiv.org/html/2408.02503v1) | 2024-08-06 | 用任务/指代 token 接出工具型专家，而非要求同一 backbone 原生完成所有输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：统一路由协议而非统一专家能力 |
| [Caution for the Environment](https://arxiv.org/html/2408.02544v1) | 2024-08-06 | 筛出无恶意但无关的 UI 信息对授权任务执行的影响；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只取防御性模拟测量边界，不采用攻击部分 |
| [MeshAnything V2](https://arxiv.org/html/2408.02555v1) | 2024-08-06 | 用相邻面共享顶点缩短生成序列，编码连续性与生成质量分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定拓扑表示与局部消融，不作工业验收 |
| [LaMamba-Diff](https://arxiv.org/html/2408.02615v1) | 2024-08-06 | 让全局压缩扫描与固定窗口局部读取分工，在给定尺寸下改变计算取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像扩散条件和复杂度模型 |
| [Language Model Can Listen While Speaking](https://arxiv.org/html/2408.02622v1) | 2024-08-06 | 把持续监听和说话生成分开，中层融合预测打断信号；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，full-duplex 时钟、fusion 与实际交付分工 |
| [VidGen-1M](https://arxiv.org/html/2408.02629v1) | 2024-08-06 | 把视频镜头/运动过滤与时间描述清理拆开，避免静帧评分代替片段有效性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：组合语料研究，未识别单组件因果 |
| [Lumina-mGPT](https://arxiv.org/html/2408.02657v1) | 2024-08-06 | 在统一自回归词表上把多尺度图像拟合与多任务 SFT 分阶段，暴露码本和长输出瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者首可核正文，并非权重发行日或生产性能 |
| [Self-Taught Evaluators](https://arxiv.org/html/2408.02666v1) | 2024-08-06 | 用合成偏好反复筛选并刷新判分轨迹，每轮从统一底座训练，区分生成标签与评价真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者 judge/数据/胜负标签的限定 |
| [Latent-INR](https://arxiv.org/html/2408.02672v1) | 2024-08-06 | 每帧 latent 经超网络重建像素，同时可训练其向检索或 VLM 对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：逐视频优化和不同消费目标的代价 |
| [CLIP4MC v2](https://arxiv.org/html/2303.10571v2) | 2024-08-06 | 重要修订：新增局部语义筛与游戏内奖励/检索对照；不重复评分 | 深入完成 | 仅报告：奖励代理在单模拟栈的证据 |
| [Emergent Representations of Program Semantics v3](https://arxiv.org/html/2305.11169v3) | 2024-08-06 | 重要修订：更强语义反事实与只读输入的 probe 对照；不重复评分 | 深入完成 | 仅报告：微型程序环境，不扩为通用程序执行 |
| [Should We Attend More or Less? v2](https://arxiv.org/html/2305.13088v2) | 2024-08-06 | 重要修订：补较强公平性对照及生成任务敏感性条件；不重复评分 | 深入完成 | 仅报告：分指标、数据集和温度选择 |
| [Emu Video v2](https://arxiv.org/html/2311.10709v2) | 2024-08-06 | 重要修订：要求人评选择理由，补同样输出的评审一致性分析；不重复评分 | 深入完成 | 仅报告：人评可靠性协议差额，非新生成机制 |
| [On the Self-Verification Limitations of Large Language Models v2](https://arxiv.org/html/2402.08115v2) | 2024-08-06 | 重要修订：加入 CoT 验证和提示顺序的受控反证；不重复评分 | 深入完成 | 仅报告：规则任务与可核 verifier |
| [Dreaming of Many Worlds v2](https://arxiv.org/html/2403.10967v2) | 2024-08-06 | 重要修订：补可观察动力学参数的 OOD 重建诊断；不重复评分 | 深入完成 | 仅报告：可观察 context 与有限仿真 |
| [Locating and Editing Factual Associations in Mamba v2](https://arxiv.org/html/2404.03646v2) | 2024-08-06 | 重要修订：补按关系分层的 LRE 分析及 Mamba 路径干预限制；不重复评分 | 深入完成 | 仅报告：探针、状态干预与知识归因分开 |
| [TriForce v3](https://arxiv.org/html/2404.11912v3) | 2024-08-06 | 重要修订：补 offload 长前缀及同机长输出实验；不重复评分 | 深入完成 | 仅报告：精确验证器仍用完整目标状态 |
| [GenAI Arena v2](https://arxiv.org/html/2406.04485v2) | 2024-08-06 | 重要修订：加生成内容裁判对引导人评的单独量尺；不重复评分 | 深入完成 | 仅报告：非通用人类偏好真值 |
| [Should We Fine-Tune or RAG? v3](https://arxiv.org/html/2406.06399v3) | 2024-08-06 | 重要修订：补 correctness 维度和人评分布的反侧；不重复评分 | 深入完成 | 仅报告：受控对话中的组合证据 |
| [Solving Token Gradient Conflict in Mixture-of-Experts v2](https://arxiv.org/html/2406.19905v2) | 2024-08-06 | 重要修订：补不同 router/视觉底座的 token 梯度选择对照；不重复评分 | 深入完成 | 仅报告：新实验不等部署路由保证 |
| [Automata-based Constraints v3](https://arxiv.org/html/2407.08103v3) | 2024-08-06 | 重要修订：给已有 FST/PDA 路径补编译、每步正确性与显式证明；不重复评分 | 深入完成 | 仅报告：固定 tokenizer/语法的证明和实现实验 |
| [Transformer Layers as Painters v2](https://arxiv.org/html/2407.09298v2) | 2024-08-06 | 重要修订：扩大结构变更的模型与层级比较；不重复评分 | 深入完成 | 仅报告：干预经验不定义所有层的职责 |
| [Vision Mamba with Non-Causal State Space Duality v2](https://arxiv.org/html/2407.18559v2) | 2024-08-06 | 重要修订：补受控有效感受野和非因果读路径的验证；不重复评分 | 深入完成 | 仅报告：视觉整图，不批准因果语言生成 |

## 4. 证据与知识整合

### [Introducing Structured Outputs in the API](https://openai.com/index/introducing-structured-outputs-in-the-api/)

首发原文 **Under the hood / Constrained decoding / Limitations and restrictions**：JSON mode 只处理合法 JSON，strict 在支持的 schema 子集内把 schema 编成 CFG 工件，随后按已采 token 更新状态并屏蔽不能续成合法输出的 token。冷 schema 编译不能混进命中缓存的成本；作者所述 100% 是其复杂 schema 格式评估/相应约束履约，不是事实或字段值正确率，也不包括拒绝、预算截断或启动时不兼容的并行函数调用。基准硬件、并发与生产延迟分布未披露，不当普遍 SLO。Ch44「Structured Output 要在预算耗尽前证明可完成」已有格式、终止、语义分离；Ch51「Structured Generation 也是 Runtime State」已有逐 token 执行与状态推进。此处增量是有日期的产品契约，不重复写书。

### [CogVideoX-2B 与 3D Causal VAE](https://github.com/zai-org/CogVideo/blob/main/README.md)

作者 Changelog 明列 08-06 两个发布事件；同族 [HF 提交历史](https://huggingface.co/zai-org/CogVideoX-2b/commits/main)里的 `84c5dee92bf485c65bd83dbc9880774f64bbfaa3` 为 08-05 19:13:24 UTC，即北京时间 08-06。同期快照的 [pipeline 工件索引](https://huggingface.co/zai-org/CogVideoX-2b/blob/84c5dee92bf485c65bd83dbc9880774f64bbfaa3/model_index.json) 分开 T5、Transformer 与 VAE；[VAE config](https://huggingface.co/zai-org/CogVideoX-2b/blob/84c5dee92bf485c65bd83dbc9880774f64bbfaa3/vae/config.json)标明 3D 上/下采样块、时间压缩倍率 4、16 latent 通道；原快照有 codec 权重。这支持可复查的 latent 接口，不单凭 config 证明各层时序因果、近乎无损、流式可交付、硬件门槛或端到端 SLO；原发布没有上述断言所需的配对数据、重构指标和端到端对照。Ch23 开篇的表示合同已要求绑定时间、codec 工件与不可逆损失；此实例不改变其判断。08-13 论文链接更新、08-27 5B/许可证变更均不回填。

### [Evaluating and Enhancing Trustworthiness of LLMs in Perception Tasks](https://arxiv.org/html/2408.01433v1)

§III–V/Fig.1：人工标注的 Waymo 与 PREPER CITY 片段被裁成 RoI，GPT-4V/LLaVA 在同图重复判断；在高漏检模式下，三次投票仍会同错，加入前帧证据才可能改变结果。仅 17 段且筛选单人/同组，靠相关帧的效果不可视作独立样本或车辆放行依据。

### [Building a Domain-specific Guardrail Model in Production](https://arxiv.org/html/2408.01452v1)

§3.2–4.3/Tables 3–4 将详细 JSON 与短编码/短提示配套比较；二者同时变化，不能把标签准确率与时延差异归给编码一项。TGI 对 FP16、A100 40GB/L4 跑固定序列、静态 batch 的 prefill/20 或 64 token decode，部分 L4 模型用双卡；推导 QPS 和作者服务目标不是实测并发 SLO，教育标签、偏差与解析行为都需独验。

### [MoDE](https://arxiv.org/html/2408.01505v1)

§3.2–4.5/Figs.3–4/Tables 2–4 比较普通 LoRA、整专家路由、共享下投影及原子 rank-one 路由；共享初始化的 PCA 只提出可复用方向，不证明所有任务天然共享；固定参数预算中每秩重组才是与整块路由的区别。Gemma-2B/SuperNI 的 ROUGE-L 等结果不能证明任意底座的交叉任务净收益或 adapter 服务更快，细粒度路由本身有开销。

### [Adaptive Planning with Generative Models under Uncertainty](https://arxiv.org/html/2408.01510v1)

方法与 Gym 实验：生成状态轨迹后，逆动力学 ensemble 对后续动作的分歧决定继续用该计划还是重规划；减少生成模型调用换来 ensemble 的每步判断与更陈旧的计划。所测 locomotion 中调用次数可降而回报不明显坏，环境变化、阈值、额外计算和闭环安全都不能由相对回报签发。

### [GPUDrive](https://arxiv.org/html/2408.01584v1)

§3–4/Figs.2–4：Madrona 批量并行独立世界，BVH 削减碰撞候选，观测和动作模式改变每秒模拟步数；分开仅 simulator 与 PPO 训练实绩对照。Waymo 重放任务、模拟动力学和训练场景目标是限定，快速环境不等真实动态有效、物理控制安全或同硬件净训练倍率。

### [Dialog Flow Induction](https://arxiv.org/html/2408.01623v1)

§2–3/Tables 1–2：将历史用户/bot 话语聚类、给候选状态命名，真实示例加进模型出图；可与不使用日志的通用流程图合并。MetalWOz/MultiWOZ 的留出转移覆盖依赖 Mistral-7B 节点映射，人评是图的覆盖、收束和连贯，不是运行中可靠阻断或真实用户完成率。

### [MiniCPM-V](https://arxiv.org/html/2408.01800v1)

2.5 首稿 §3/§5/§6：按纵横比切片保细节并给局部编码加全图参照，用固定查询重采样降每块 token，不意味切片数固定；手机端 §5 尝试模型低比特和移动运行时，跟 OCR/幻觉评测是不同测量。作者 [08-06 发布日志](https://github.com/OpenBMB/MiniCPM-V)另外发布 2.6 多图/视频版本；其实测配置须单验，旧版技报的 2.5 资源/图像量尺不能为 2.6 实时或同等量化准确率背书。作者 08-03 技报日期的首公开边界见 §5。

### [STBLLM](https://arxiv.org/html/2408.01803v1)

§3–4/Tables 1–5：在结构化规则内按重要性剪掉部分位置，对高显著权重以额外残差位补差，其余拆组定标。报告把 WikiText-2 质量和特定内核/平均位宽分开；与 BiLLM/PB-LLM 的各行有效位数不恒同，恢复开销、索引/scale、运行硬件和资源另计，不能以小于 1 的平均表示位数推整模型单比特无损或服务速比。

### [Efficient Solutions for an Intriguing Failure of LLMs](https://arxiv.org/html/2408.01866v1)

§2–3/Tables 1–3 比较直接长文、分解/摘要后分类，用 GameSpot、20 Newsgroups、BBC 和多家接口、五次运行。结果提出按任务摘要可降低成本并改善部分长文分类，但也消耗额外调用并可能丢关键证据；标签压缩不等长程检索、长推理或通用窗口不足。

### [Re-Invoke](https://arxiv.org/html/2408.01875v1)

§3–6 的 ToolE 及端到端试验：工具文档离线生成多意图查询，线上由模型抽取意图后在多视图候选上比相似。对单/多工具排序的受限优势不证明准确参数、权限和执行可用；多次合成及在线 preprocessor 的成本不能从 nDCG 读出。

### [Generative Communication for Zero-Shot ObjectNav](https://arxiv.org/html/2408.01877v1)

§3–4/Fig.2 的无通信与有通信对照中，地面/高处视野不同，语言可以补感知，也会把提议的动作叙成已做过的结果。RoboTHOR 与少量定性真机例不能抹掉观测视角、共享代价和执行时钟的混杂；只有可核验状态可作为事实输入，不给闭环部署安全或通用合作收益背书。

### [Cross-layer Attention Sharing for Large Language Models](https://arxiv.org/html/2408.01890v1)

§3–5/Figs.4–7、Tables 2–3/8：跨层发送 pre-softmax 分数，轻量 FFN 对齐/融合 head，以当前 H 的窄 Q/K 产生补差，Value 仍本层；朴素跨层复制在浅层及较难任务损失更大。实际 32 层 LLaMA2-7B/3-8B 的配置、部署前适配（作者用 4.2B RedPajama tokens）与固定 A800 80GB 上的可变批吞吐解释不了固定批服务 P95。理论内存账把 prefill 的每 head 全矩阵与 decode 的单行分开；NF 回退保留原 prefill、另准备窄 K，不能把首步行为或局部任务保持称全模型无损。Ch14 已在「单层职责与跨层合作不是同一问题」加两段，连接旧的混合层判断；Ch45 的跨层索引传递是另一机制，不改写。

### [Decision and Composite Risk in Language Models](https://arxiv.org/html/2408.01935v1)

方法与 Tables 1–4 用两级 selective prediction 区分该放行还是该弃权，以及放行后的任务错误；对照风险注入、原始例和规则覆盖。四类 NLI/常识集、RoBERTa ensemble 和 ChatGPT 对阈值敏感，作者相对风险不能解释为任意任务的校准、正确性保证或同总体代价。

### [Robustness of LLMs in Non-adversarial Scenarios](https://arxiv.org/html/2408.01963v1)

§2–4/Tables 2–3 将自然扰动/生成改写与同源样本关联，区分不看方向的波动、原本正确却翻错与新答对的抵消。平均准确率小降能隐藏大量翻转；语义等价、配对样本和生成改写来源限制解释，不作越狱或分布外安全保证。

### [Balanced Self Attention Matching](https://arxiv.org/html/2408.02014v1)

§3/Tables 1–4 匹配同批跨增强样本的相似度分布，而非要求两个 embedding 逐项相等；对平衡与熵项分别消融，避免把均匀分布或坍塌当成好表征。证据是 ImageNet 线性 probe、半监督等视觉对照；全批相似度、传输、温度及预训练成本均在，不证明任意模态抗坍塌。

### [Self-Introspective Decoding](https://arxiv.org/html/2408.02032v1)

§3–5 保留正常视觉分支，同时构造复用早期特征、在后层选出低相关视觉 token 的对比分支，再以两组 logits 修正输出。POPE/CHAIR、多模态任务及消融说明可减少某些对象幻觉；attention 评分不是独立视觉真值，剩余分支、选 token 和不同指标反侧均不能由“共享早层”抹掉。研究以 LLaVA 等为原型，不采用与暂停来源绑在一起的模型材料。

### [Mini-Monkey](https://arxiv.org/html/2408.02034v1)

§3–4/Tables 4–6：选择能覆盖原 crop 拼缝目标的额外尺度，以首 LLM block 的注意力给新 token 限额。与重叠裁剪、无压缩和不同比率对比，部分 OCR/VQA 有益，但图像分块可能仍割裂对象，且前端多次编码不随末端压缩消失；不能用单一模型平均分宣称无损。

### [LM-DPP](https://arxiv.org/html/2408.02103v1)

§2–4/Tables 1–3 用模型不确定度与 DPP 多样性挑待标标注集，在同 16 或 100 等预算下与仅不确定/仅多样性比较；`lambda` 与任务、模型共同变化，迁移结果不是通用最优。成本包括候选评估、人工标注与在最终 query 上检索，不把入选样本数量混作在线请求时延。

### [Generative Retrieval with Few-shot Indexing](https://arxiv.org/html/2408.02152v1)

§2–4/Figs.1–2/Tables 1–3：用相关 demo 生成多种可索引的 docid，目标库不用再训练 retriever，却需伪查询、索引生成和受可用 ID 约束的查询解码。Llama-3-8B 的 Recall/MRR 与 id 数变化是有限语料的对照；不等在线增量更新无成本或数据库变化下的事实准确度。

### [PanoFree](https://arxiv.org/html/2408.02157v1)

§3–4/Tables 1–2：逐视角 warping 与 inpaint，在指定几何先验下用多源参考、风险区域清除与双向闭环抑制缝和漂移。Stable Diffusion 的全景对照、CLIP/LPIPS/KID 和有限人工选择评价了图像接缝；误差、重复或大视角遮挡仍在，视角对应和一致像素不是三维状态或互动世界。

### [ExoViP](https://arxiv.org/html/2408.02210v1)

§3.2–4.5/Tables 1–2：用视觉和语言等多类代理验证器给中间模块结果打分，再遍历有限候选，和 VisProg 等按 GQA 等任务例对照。分数改善能重排某些结构，不说明中间推理真值，额外验证器、搜索预算、候选错误相关性和失误类型仍须独立验证。

### [ReDel](https://arxiv.org/html/2408.02248v1)

§3–5/Tables 1–2：事件、委派关系和日志支持重放并定位某次失败，不等执行本身可安全重跑或有相同结果。三项基准对比的是整套系统，不隔离事件架构本身的能力提升；本日只采可观测性和失败归因，不复现自主操作流程。

### [Spin glass model of in-context learning](https://arxiv.org/html/2408.02288v1)

§II–V/Eqs.4–7/Fig.3 把合成任务中线性 attention 的训练权重映成连续 spin，用 cavity/AMP 近似联系 task diversity 与合适权重；`P` 从 10 到 1000 的图是给定随机线性任务构造和优化条件。非通用 softmax 语言模型、非真实训练收敛保证，这里采用的是学习机制的近似解释，不是科学应用研究。

### [Perception Matters](https://arxiv.org/html/2408.02297v1)

§3–4/Figs.2–3：标定感知模型的概率，再测时间聚合和停止阈值；用 ground-truth 感知、不同分割器和控制策略拆解 ObjectNav 成功率。收益依赖有校准数据、语义传感与模拟环境，概率聚合不证明目标真实存在、遮挡处理通用或移动安全。

### [Let Me Speak Freely?](https://arxiv.org/html/2408.02442v1)

首稿 §2–5/Table 1/Figs.2–6：自然语言、提示要求结构以及当时 JSON mode 等不同干预；任务答案用 Claude Haiku 抽取并与 GPT-4 Turbo 参考 parser 做校验，不能把它称人类真值。部分推理任务受约束退步，而分类及松紧条件有异；提示、模型和解析混杂仍在。没有测试同日新 `strict` 实现，不引入 v2 的人工解析或 v3 语法约束结果。

### [UnifiedMLLM](https://arxiv.org/html/2408.02503v1)

§3–4/Tables 1–3：模型读图文、生成任务和指代 token，路由外部专家作分割/编辑等，100k 多任务集和三阶段训练用来建立接口。评测含 RefCOCO/Reason-Edit，局部成功同时受指代、路由、专家质量影响；通用表示不消除外部权重、调用成本或参数和输出的一致性验证。

### [Caution for the Environment](https://arxiv.org/html/2408.02544v1)

只审 §3–5 的良性模拟：在无恶意但含不相关信息的 UI 中测任务准确与执行忠实，按三种观察模式和不同模型比较；即使可完成任务也可能偏离原请求。人工构造环境、评价代理和模式差异不能证明真实站点的发生率。本日不采用 §6 的攻击过程、复现或自主流程；防御判断只保留环境内容不是指令权限，执行前仍要验目标与授权。

### [MeshAnything V2](https://arxiv.org/html/2408.02555v1)

§3–5/Table 1：对共享前一面边的面只发第三个顶点，断开则回完整三点；相同模型/迭代的 AMT ablation 比 token 长度、训练 GPU 小时与几何质量，顶点数量亦会变化。缩短序列不等保证拓扑正确、稳定生产或跨数据的净速，原文自述未到工业精度。

### [LaMamba-Diff](https://arxiv.org/html/2408.02615v1)

§4–5/Fig.2/Tables 2–4：局部 window 保局部细节，SS2D 四路 scan 读全局，U-Net 分尺度；复杂度讨论以固定窗口/状态宽度且省略若干非主项。ImageNet 256/512 尺寸的 FID/GFLOPs 分开看，不批准统一迭代成本、更高分辨率净速、语言因果可替换或服务时延。

### [Language Model Can Listen While Speaking](https://arxiv.org/html/2408.02622v1)

§4–6/Figs.2–4/Tables 2–4：流式 SSL 输入在 token 化 TTS 生成期间供给听觉信息，中层融合预测 IRQ token；分别测干净/带噪命令、声音类打断、TTS WER 和停顿误判。中层组合的受限结果不覆盖真实重叠语音或播放器已交付内容的撤销。Ch23 的 full-duplex 段落已分开输入输出时钟、fusion、interrupt frontier 和 runtime commit，不再重复。

### [VidGen-1M](https://arxiv.org/html/2408.02629v1)

§3–4/Figs.2–4：粗筛镜头、质量/运动，再以 VILA 生成视频描述、Llama 3.1 清理描述并进行对齐筛选；用零样本 UCF101 FVD 和定性片段评价整套数据。数据、训练及比较模型不等同，无法把收益独立归给描述清理或同成本生产质量，原稿承诺发布也不等当日工件已经取得。

### [Lumina-mGPT](https://arxiv.org/html/2408.02657v1)

§3–4：Chameleon 起点的图文 next-token 经过 Flexible Progressive SFT 与 Omni-SFT，图像序列格式保尺寸条件；作者分开实际文本跟随、视觉质量和不同分辨率的输出开销。码本、训练资源、解码选择和 AR 与扩散基座不同，不能归一成范式胜负。记录可证的 08-06 论文公开，不把模型存储创建、作者 README 的更早发布文字或 08-11 训练代码当作同一事件。

### [Self-Taught Evaluators](https://arxiv.org/html/2408.02666v1)

§3–6/Tables 1–4：用同指令下预设偏好差的合成回答，采多份判分轨迹，只按判决与构造标签一致筛选；每次用更新的数据从 seed 模型重新微调。Workload 是 RewardBench、MT-Bench 等 judge 评测，单次与多数票口径不同，配对筛选与代理标签未保证理由真实、跨域人评替代或对抗稳健；合成、拒绝采样、重复训练费用都在。

### [Latent-INR](https://arxiv.org/html/2408.02672v1)

§3–4/Figs.2–4/Tables 1–4：逐视频学习每帧 latent 和低秩调制超网络，重建和插值可用同一表示；以 CLIP/VideoLlama 对齐可打开检索和问答读口。码率-失真、检索和聊天不是同一指标，视频逐项编码耗时、对齐教师和新解码成本不可忽略；不宣称任意视频无损、重建等于可理解或实时部署。

### [CLIP4MC v2](https://arxiv.org/html/2303.10571v2)

[v1](https://arxiv.org/html/2303.10571v1)已有游戏内奖励设计。v2 §4.4/§6.3–6.5 补充局部相关性筛选、16 帧实体大小与奖励的诊断、同源清洗 MineCLIP 的对照和检索读口；不同动作目标的收益并不齐。只保数据选择可改变奖励代理，没有证真实 task completion 通用可观测。

### [Emergent Representations of Program Semantics v3](https://arxiv.org/html/2305.11169v3)

[v2](https://arxiv.org/html/2305.11169v2)已有中间程序状态 probe 与干预；v3 §§3–4/附录 B/E 给同句法反事实与只看输入的真实状态可读性，区分原语义与程序预测能力。约 350M CodeGen、合成 Karel 和可执行真值把因果范围限定在构造内，不把线性可读或替换导致的输出变化写成通用解释器。

### [Should We Attend More or Less? v2](https://arxiv.org/html/2305.13088v2)

[v1](https://arxiv.org/html/2305.13088v1)已有温度和注意力熵；v2 §5/Tables 1–2、Figs.3–4 补 EAR/MABEL 等组合、不同偏差评测及温度对生成影响。AUC 和 demographic parity 可相反，按验证集选温度及有限五 seed/语料不能证明分布外公平或注意力在所有模型上的因果性。

### [Emu Video v2](https://arxiv.org/html/2311.10709v2)

[v1](https://arxiv.org/html/2311.10709v1)已有先生成图像再以其为视频条件的分解；v2 补充材料 §3.1/Fig.4 比较普通选择与先给理由的 JUICE，作者在与 Make-A-Video 的样本上报告评审一致性提高但还有限。采测量协议与评审可复查性，不把不同提示的人评混成同一排行榜或认为生成器变强。

### [On the Self-Verification Limitations of Large Language Models v2](https://arxiv.org/html/2402.08115v2)

[v1](https://arxiv.org/html/2402.08115v1) 已有外部检查与模型自检的核心区分；v2 附录 A.1–A.2/Table A1–2 增 CoT 先后与提示替换，再分开错误放行、正确拒绝和多次搜索预算。24 点、着色和规划有规则检查，而多查询并非免费；这不是所有自检无效，也不把有搜索/外部判定的收益记成模型自证。

### [Dreaming of Many Worlds v2](https://arxiv.org/html/2403.10967v2)

[v1](https://arxiv.org/html/2403.10967v1)已有 cRSSM 单独条件化 context；v2 §5/Table 1 和 OOD CartPole 可视重建补对条件因子是否被使用的诊断。context 假定可获，重建外插及模拟回报不是未知动力学识别或真实物理的安全承诺。

### [Locating and Editing Factual Associations in Mamba v2](https://arxiv.org/html/2404.03646v2)

[v1](https://arxiv.org/html/2404.03646v1)已有 Mamba 状态定位/ROME；v2 §6/附录 B、F 增说明不能把 Attention knock-out 原样搬到 SSM，并分关系报告线性读出。读出、路径干预和 edit specificity 是不同结果，有限事实与邻域改动不能授权单点所有权或无副作用编辑。

### [TriForce v3](https://arxiv.org/html/2404.11912v3)

[v2](https://arxiv.org/html/2404.11912v2)已有两级 speculative 与全量目标验证。v3 §5.2/附录 B Tables 6–8 分别追加单 L40 offload 的 LWM-Text 256K/512K 前缀及 A100 Llama2-7B-128K、PG-19 的 256–2048 输出；不能混合速比。窄 draft cache 与最终完整检查不同，检索缓存固定间隔更新、传输及验证均收费；未证任意 SLO/负载。

### [GenAI Arena v2](https://arxiv.org/html/2406.04485v2)

[v1](https://arxiv.org/html/2406.04485v1)已有 Arena 人投票/Elo；v2 §5.2/Table 6 的差额是另测 MLLM 判分与人类图像/视频偏好，区分生成质量榜与 judge 榜。用户、题词、模型配对分布与评委提示限制对照，自动评委一致性不等偏好真值或无偏的总体名次。

### [Should We Fine-Tune or RAG? v3](https://arxiv.org/html/2406.06399v3)

[v2](https://arxiv.org/html/2406.06399v2)已有 RAG/微调对照；v3 §4/附录 A.4 Tables 8–9 汇报不同人评负判理由及 Correctness，部分数据集并非微调普遍改善。对话上下文与信息可得条件、人工标签分母均有限；不把流畅/相关性改善当事实正确。

### [Solving Token Gradient Conflict in Mixture-of-Experts v2](https://arxiv.org/html/2406.19905v2)

[v1](https://arxiv.org/html/2406.19905v1)已有 token 梯度冲突检测和附加损失；v2 §4.3 Tables 2–4 追加 Top-1/2、语言及视觉底座组合、按样本 embedding 分组基线和阈值。共享实验未独立证明所量角度是全因果或能迁移任意 router；移除旧版物体幻觉小节，不把它写进本版证据。

### [Automata-based Constraints v3](https://arxiv.org/html/2407.08103v3)

[v2](https://arxiv.org/html/2407.08103v2)已有 detokenization FST 与语法组合；v3 §6/附录 B–D 把正确性证明、词表和字符边界及编译/每步开销分开，与 Outlines 在同工作站用 Gemma、固定 regex 取十次均值。所测编译倍数不能替 per-token 或 E2E，证明要相同 tokenizer/语法/终止规则，也不验证字段值和应用权限。

### [Transformer Layers as Painters v2](https://arxiv.org/html/2407.09298v2)

[v1](https://arxiv.org/html/2407.09298v1)已有层跳过/换序/重复；v2 §3 与附录补其他尺度和 Mistral/额外输出层适配对照，显示相邻隐藏状态相似并不证明中层可无损互换。干预、适配、任务及实际吞吐须独立，不能从冻结模型的短任务接受普遍并行。

### [Vision Mamba with Non-Causal State Space Duality v2](https://arxiv.org/html/2407.18559v2)

[v1](https://arxiv.org/html/2407.18559v1)已有 NC-SSD；v2 §3.2/§4.1 Fig.5 扩大 scan 路径与 ERF 对照，固定视觉整图并剥离 hybrid SA/重叠采样考察影响范围。50 张高分辨率 ImageNet 的中心像素 ERF 不是物理可见距离，更不是 AR 逐 token 可用的因果路径，原有有序扫描仍有不同用途。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- [Anthropic](https://www.anthropic.com/research)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)与 [MiniMax](https://www.minimax.io/blog)的当日主题档、[Seed](https://seed.bytedance.com/en/public_papers)缺失的记录及博客分页：现有官方夹口、按日检索与公开可读年档无法补齐；接受能落本窗的官方日期目录/分页或单条原始正文，只重开对应入口，不据缺页宣称零命中。Hunyuan 仍按授权暂停；特定暂停审稿对象及替代路径不访问。
- [MiniCPM-V 作者版本日志](https://github.com/OpenBMB/MiniCPM-V)写 08-03 技报，但可溯的论文链接指向 08-03 提交、08-06 官方榜公告的同一 ID；当前无更早独立公开且有日期的同内容报告可核。若发现 08-03 公开全文快照，只重开 2408.01800 家族的论文归属；08-06 的 2.6 作者发行另记，不借 2.5 证据。2.6 精确同期的授权模型 card/history 若可得，只重开其 artifact 超出公开发布日志的 claim。
- [Lumina-mGPT README](https://github.com/Alpha-VLLM/Lumina-mGPT/blob/main/README.md)的 07-08 发行字样与 [HF 对象 07-29 创建](https://huggingface.co/api/models/Alpha-VLLM/Lumina-mGPT-7B-768)并不直接证明 08-06 前有同内容技术正文。若取得正式首发原项目页、作者论文快照或带日期同正文，仅重开该家族日期，不把权重/代码时间等同于论文归属。

本窗外：[CogVideoX 精确 v1](https://arxiv.org/abs/2408.06072v1) 08-12 提交，[当时 HF 卡](https://huggingface.co/zai-org/CogVideoX-2b/commit/a4101b308a6a5613e240351f064d628e60324e4b) 08-13 更新论文链接；正文归档需由该日通告另证。08-27 5B/许可证更新独立。这里不开始别日、不用这些未来事件验收本窗。

## 6. 复核

复核者：本次任务独立复核者 `root`，作者为 `aug07`。
结论：通过

核对 14 个日源实际入口、停止边界和表外具名触发，归并 §3 的 50 行与 §4 的 50 个原件位置，逐项检查机制、限制及处置。48 项论文/修订 ID 均见当日原榜；发布日另核 RSS 和作者版本。针对性重取 Structured Outputs 首发、LiSA v1、TriForce v2/v3 和 Automata v2/v3，并抽核视觉、训练、Agent 与排除信号；不以宽榜抽检宣称全学科无遗漏。确认格式压力研究并未测试当日 strict，后续版本与首次公开不混算。书稿实际写后顺读 Ch14 两段、前后相邻论证及来源，核 pre-softmax、独立 Value 和两阶段运行成本。单份 V3 与空白校验通过；未复现实验。
