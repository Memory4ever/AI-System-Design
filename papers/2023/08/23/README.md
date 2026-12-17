# Daily Research — 2023-08-23

**规范：** V3
**窗口：** 2023-08-22 ～ 2023-08-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:09:50+08:00

## 1. 结论

北京时间 08-22 的 22 个候选家族均完成证据审阅、Books 判断与分批独立复核。GGUF 的文件加载与词表行为须分验；SeamlessM4T 的两个 Fleurs 级联对照同为 81 个方向，但输出与计分链不同。新对照进一步分开显式资产的可动画约束、私有适配的保护范围、脉冲算子的训练与实机成本、方程可解与题意正确、裁判协议与被测模型。AgentVerse 和 ActAdd 不重报早稿；FineQuant 与原榜缺段单独保留。不新增 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京，实得 [GPT-3.5 Turbo 微调与 API 更新](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/)为 08-22 15:00+08:00；与七月预告区分，入选新版微调任务 API、替换模型实际开放及旧接口弃用边界 | 已检查 | 公告只支持当日接口和当时计划，不证明后续停用已执行、未公开的训练机制或宣传性能 |
| SRC-ANTHROPIC | [新闻切片](https://www.anthropic.com/news?subjects=alignment)及 [08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)为邻近线索；官方 Research 精确 CDX 本窗附近有效空 | 受阻 | 需可定日的同期研究清单或具名作者稿，不由邻近新闻判空 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)及[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；[08-22 博客](https://research.google/blog/language-to-rewards-for-robotic-skill-synthesis/)的机制和实机例与[六月确版](https://arxiv.org/html/2306.08647v1#S4.SS6)同族，无新对照；Publications 精确 CDX 有效空 | 受阻 | 此博客已排除，缺同期研究日档或可定日的其它具名作者成果 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；[SeamlessM4T 官方发布](https://ai.meta.com/blog/seamless-m4t)与[技术目录](https://ai.meta.com/research/publications/seamless-m4t/)均为 08-22，同一发布家族 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-21T16%3A00%3A00Z&until=2023-08-22T16%3A00%3A00Z)有效、18 项、末页，3 个窗内提交实际只更正三语 README 的 Int4 标签或文字，未换测量条件 | 已检查 | 限所取主线，不混 08-23 的合入 |
| SRC-DEEPSEEK | [DeepSeek-Coder 默认 main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-08-21T16%3A00%3A00Z&until=2023-08-22T16%3A00%3A00Z)有效空、无续页；官网根精确 CDX 有效空，组织 REST 403 | 受阻 | 需同期官网研究目录或能定日的作者工件 |
| SRC-MOONSHOT | [早期网站仓默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-21T16%3A00%3A00Z&until=2023-08-22T16%3A00%3A00Z)有效空、无续页，官网旧根精确 CDX 有效空 | 受阻 | 分支不代实际部署、博客或全机构日档 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页可读、历史精确 CDX 有效空；[ChatGLM2 默认 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-21T16%3A00%3A00Z&until=2023-08-22T16%3A00%3A00Z)有效空、无续页 | 受阻 | 需同窗机构研究目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆 08-22 产品日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)明确 Prompt Tuning、模型评价及服务入口，无可归因的技术对照；[默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-21T16%3A00%3A00Z&until=2023-08-22T16%3A00%3A00Z)有效空、无续页，技术博客精确 CDX 有效空 | 受阻 | 产品行已处理，仍需同期技术博客／具名研究原件 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)可读；中英博客精确 CDX 重取均为有效空 | 受阻 | 需同期博客或带日期的 2023 具名原件 |
| SRC-ARXIV | [CS recent](https://web.archive.org/web/20230822173715id_/https://arxiv.org/list/cs/recent)取 640 中前 25、[CL recent](https://web.archive.org/web/20230822173903id_/https://arxiv.org/list/cs.CL/recent)取 77 中前 25，目录均标 08-22，两组去重 48；原十二分类主题查询 45、42、7 个命中，单页止，合并 89 DOI。此次定点复读 [CS #3/#9/#14、CL #13/#22](../_sources/daily-20230823/DISCOVERY.md#作者续跑六项确版与合同差额) 并补入 5 项，未扩大主题扫描。 | 受阻 | 原 New/Cross/Replacement 分栏、非首屏和 FineQuant 的确版公告未恢复，不能从宽索引或可见页判零或宣称全日覆盖 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-21T16%3A00%3A00Z&until=2023-08-22T16%3A00%3A00Z)有效末页，19 项，窗内 10 条；GGUF 与实际 patch 分账见 §4。已核 #2709/#2688/#2670，#2695 另确认 benchmark 默认文件后缀迁移。 | 已检查 | 限该日公开主线和具名 release；非 GPU 复现，08-22 16:14Z 的 #2707 不归入 |

[发现和本日恢复记录](../_sources/daily-20230823/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp GGUF beta master-6381d4e](https://github.com/ggml-org/llama.cpp/releases/tag/master-6381d4e) | 2023-08-22 | 将具有类型的模型/词表元数据与张量共同交付，改变版本、加载与迁移的验收；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY`，[Ch59 行为身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#identity-必须覆盖模型行为)已要求一起冻结 tokenizer／特殊 token、转换和实际加载环境；相邻 kernel/分配不同事件 |
| [ExpeL v1](https://arxiv.org/abs/2308.10144v1) | 2023-08-22 | 不改权重，从训练任务抽取规则、另检索成功轨迹示例，改变反馈的持久化位置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77 原始轨迹与派生策略](../../../../books/part-07-agent/77-memory.md#从原始轨迹到派生策略memory-的演进不是无限追加) |
| [SeamlessM4T 官方发布](https://ai.meta.com/research/publications/seamless-m4t/) | 2023-08-22 | 用共享译文与可选声学 unit 路径承接多任务，不同语种和输出模态仍各有适用边界；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 声学、词面与语义的角色](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学词面与语义是不同对齐目标)；共用中间态不等同输出身份 |
| [Dataset Quantization v1](https://arxiv.org/abs/2308.10524v1) | 2023-08-22 | 特征空间分桶后按预算取已有样本，减少将单个模型上优化出的合成样本直接交给另一架构；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27 压缩数据集的覆盖](../../../../books/part-04-training-system/27-data.md#覆盖也约束压缩后的小数据集)已分开候选表示、所交数据和目标架构重新训练，不让选样代理代签 |
| [Structured World Models from Human Videos v1](https://arxiv.org/abs/2308.10901v1) | 2023-08-22 | 用人手/物体图像空间轨迹构造共用 affordance 动作条件，机器人侧保留 Cartesian 执行接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25 预测时间和动作消费契约](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#时间单位与消费位置也是预测契约)；公共几何载体不等可直接执行的控制 |
| [AgentVerse v1](https://arxiv.org/html/2308.10848v1) | 2023-08-22 | 重要修订：五月项目已有，首次论文给出评估反馈再招募的任务循环，以及 MGSM 横向协作退步对照；不重复评分 | 深入完成 | 仅报告：`AGENT-MULTI-AGENT` Ch82；不把多模型轮次或模拟试玩当作等预算或实际执行验证 |
| [Activation Addition v1](https://arxiv.org/html/2308.10248v1) | 2023-08-22 | 重要修订：只收五月报告未给的非目标关系知识探针和有限额外前向计量，不重报激活差分；不重复评分 | 深入完成 | 仅报告：`MODEL-TRANSFORMER-LAYER` Ch17；窄 P@K 不改变激活干预的独立效用复核 |
| [Long-range Multimodal Pretraining for Movie Understanding v1](https://arxiv.org/html/2308.09775v1) | 2023-08-22 | 按连续镜头组织各模态特征，先做分路时序与跨模态对齐，最后学习融合读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；长镜头跨度不等配平总训练成本，也不推视频在线记忆 |
| [Giraffe: Adventures in Expanding Context Lengths in LLMs v1](https://arxiv.org/html/2308.10882v1) | 2023-08-22 | 分开 RoPE 训练和测试缩放、问题/答案位置与可用任务长度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 共同前提：验证目标距离](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)；只留受限实证 |
| [Can Language Models Learn to Listen? v1](https://arxiv.org/html/2308.10897v1) | 2023-08-22 | 以可见的时间戳文本生成离散表情单位，对比文字历史、交错对齐和动作条件的得失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`；只支持局部化身生成，不把转录等同听觉观察 |
| [LatEval v1](https://arxiv.org/html/2308.10855v1) | 2023-08-22 | 将主动询问的相关性、多样性与最终还原的一致性分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；GPT-4 主持/评分和作者小样本不是独立总体真值 |
| [RaLLe v1](https://arxiv.org/html/2308.10633v1) | 2023-08-22 | 固定 RAG 试验链，比较索引、改写、检索与生成的各自失败和时间；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 查询改写与答案核验分层](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)，不以索引分数代答案证据 |
| [An Examination of the Compositionality of Large Generative Vision-Language Models v1](https://arxiv.org/html/2308.10509v1) | 2023-08-22 | 用无效图像和仅文本得分查组合评测捷径，再观察校准后模型在各分项的排序翻转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；不把重建题目当作完全去偏或新总榜 |
| [Algorithm of Thoughts v1](https://arxiv.org/html/2308.10379v1) | 2023-08-22 | 将示例中的分支和回溯移入单次生成，与外部搜索的请求数、正确率和截断失败对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` Ch79；生成的搜索轨迹不能接管 verifier 或真实执行 |
| [Do you really follow me? v1](https://arxiv.org/html/2308.10819v1) | 2023-08-22 | 以原任务正确性和被替换任务的一致性分报指令干扰，暴露单一下降率不区分失效；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；文本问答代理不认证权限，也不推广到工具执行 |
| [Systematic Offensive Stereotyping (SOS) Bias in Language Models v1](https://arxiv.org/html/2308.10684v1) | 2023-08-22 | 比较同组不同体例的代理偏好、去偏反侧和下游分类群体差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；模板探针和下游公平不是同一构念 |
| [GPT-3.5 Turbo fine-tuning and API updates](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/) | 2023-08-22 | 替换基座实际开放，微调任务入口新增分页且旧端点进入弃用，客户端任务协议与部署模型需分开迁移；2 + 2 + 1 = 5 | 深入完成 | 仅报告：`PLATFORM-MODEL-REGISTRY`，[Ch59 模型身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#identity-必须覆盖模型行为)已覆盖基座/适配版本与部署复验，不新增厂商接口史 |
| [TADA! Text to Animatable Digital Avatars v1](https://arxiv.org/html/2308.10899v1) | 2023-08-22 | 在可动画人体资产上将 RGB 纹理与法线几何的监督分流，并用姿态变化约束部件对应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 显式资产自由度](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#把生成先验交给显式资产时更新必须可被资产表达)已有分责；特定 rig 观感不改通用可动画验收 |
| [Unlocking Accuracy and Fairness in Differentially Private Image Classification v1](https://arxiv.org/html/2308.10888v1) | 2023-08-22 | 以非临床对照限定预训练先验、受保护的下游更新与任务效用，区分末层和全量适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING`，[Ch28 公开先验与私有更新](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算)已有分账；不把局部分类结果推广为隐私证书 |
| [SpikingBERT: Distilling BERT to Train Spiking Language Models Using Implicit Differentiation v1](https://arxiv.org/html/2308.10873v1) | 2023-08-22 | 把脉冲注意力的平衡放电率作为蒸馏与隐式求导接口，暴露运行步数、质量与能耗代理的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-SELF-ATTENTION`，[Ch14 算子替换验收](../../../../books/part-02-model/14-self-attention.md#改变算子之后转换与执行必须分别验收)已有转换与执行分责，不以估算能耗替运行论证 |
| [Exploring Equation as a Better Intermediate Meaning Representation for Numerical Reasoning v1](https://arxiv.org/html/2308.10585v1) | 2023-08-22 | 先抽取与拆分关系、再生成方程供符号求解，并分别观察方程形成与最终正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING`，[Ch79 约束分解](../../../../books/part-07-agent/79-planning.md#抽象粒度过程先验与约束分解)已有约束表达与终验分责，局部数学对照不改变计划执行边界 |
| [FairBench: A Four-Stage Automatic Framework for Detecting Stereotypes and Biases in Large Language Models v1](https://arxiv.org/html/2308.10397v1) | 2023-08-22 | 固定裁判模型和人工参照，改变判分提示和温度，各量尺的相关性并不同向；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 Judge 校准](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-校准生成随机性与训练波动分别进入误差账)已将裁判配置、人工参照与测试误差分账 |

## 4. 证据与知识整合

### [llama.cpp GGUF beta master-6381d4e](https://github.com/ggml-org/llama.cpp/releases/tag/master-6381d4e)

正式 release UTC 08-21 20:42:53Z（北京 08-22），[确版补丁](https://github.com/ggml-org/llama.cpp/commit/6381d4e110bd0ec02843a60bbeb8b6fc37a9ace9.patch)把带类型的键值、词表信息、张量目录/数据分开，转换器和加载器都改，旧格式兼容停在 dadbed9。紧跟 [#2698](https://github.com/ggml-org/llama.cpp/commit/930523c8e.patch) 将 GGMLv3 单字节 token 标记补足两位十六进制，不改定位到 Byte 类型的条件；因此“文件能读”和“保持 tokenizer 输入行为”不是同一验收。灵活元数据并不证明无损迁移。

同窗 [#2699](https://github.com/ggml-org/llama.cpp/commit/14b1d7e6f.patch)是 Metal 同步边界校正，[#2684](https://github.com/ggml-org/llama.cpp/commit/1123f7fbd.patch)让 CUDA 走图分配器，[#2713](https://github.com/ggml-org/llama.cpp/commit/519c981f8.patch)给 embedding 示例按 `n_batch` 推进 prompt，不改 embedding 定义。分别核执行依赖、布局状态和 input batching，不能把它们的可能收益归到 GGUF 文件，未运行 GPU 或复现转换。

[#2709 确版](https://github.com/ggml-org/llama.cpp/commit/ef3f333d3775600d1646a9fa249aca532d15fb89.patch)以 ggml 同步导入 SAM/SD 周边算子和 RoPE 接口改动；后端新增已有 `GGML_OP_ALIBI` 的 F32 CUDA 执行入口，至少一端在设备上才接分支，且检查 key 长与 `n_past` 的关系及 head 数。同树 `llama.cpp` 未发现调用 `ggml_alibi`，不写成语言模型整图已走该路径、支持名单扩大或实际加速。[#2688](https://github.com/ggml-org/llama.cpp/commit/226255b44ef2c2794bfac48d101d35a9c2dbb965.patch)使指定 completion 参数的显式 null 与省略一样走默认值，不放宽非空错误类型，也不改变内部采样定义。两项作为同日家族的版本边界，不把效果归于容器。

[#2695](https://github.com/ggml-org/llama.cpp/commit/8e4364f2af9cd5d57240f23e83c0e29bc068bc02.patch)除帮助和 Markdown 线程列外，还将 `llama-bench` 的默认模型文件由 `ggml-model-q4_0.bin` 改为 `ggml-model-q4_0.gguf`；不改计时器，后缀迁移不证明原、新 benchmark 实际加载了同一模型身份。

### [ExpeL v1](https://arxiv.org/abs/2308.10144v1)

[v1 §4–5、图 1–3](https://arxiv.org/html/2308.10144v1)：训练任务的成功／失败轨迹帮助抽取可增加、编辑和删除的通用文字经验；成功轨迹另存，评测时按任务相似度检索 top-k。HotpotQA、ALFWorld、WebShop 图 3 比 ReAct/Act 并分报 retrieve-only、insights-only，作者受测条件支持组合有用，却非等上下文/token 或等完整 rollout 成本。历史规则可审核/撤下，不等当前环境事实；仅文本观测，不把基准收益外推到实际 GUI 或外部权限。

### [SeamlessM4T 官方发布](https://ai.meta.com/research/publications/seamless-m4t/)

[同期作者博客](https://ai.meta.com/blog/seamless-m4t/)与官方技术页给出 08-22 事件：UnitY 的共享文本 decoder 产出译文，需语音时再由 T2U 产生离散声学单位，vocoder 才输出波形。作者当日称语音输入近百语种，语音输出为 35 再加 English，不外推五项任务互相对称。技术页对 into-English 分报 S2TT 比级联高 1.3 BLEU、S2ST 高 2.6 ASR-BLEU；[arXiv v1 §4.4.1 表 14／15](https://arxiv.org/html/2308.11596v1#S4.SS4)的 Fleurs X→English 两表均标 81 个方向，但输出、级联基线及计分链不同，S2ST 先用 ASR 转写合成语音再计 BLEU。论文只用于核对证据，不回推全部附件当时已发布。不作流式延迟或跨语言安全保证。

### [Dataset Quantization v1](https://arxiv.org/abs/2308.10524v1)

[v1 §3–4、表 2/5](https://arxiv.org/html/2308.10524v1)：用已有特征组织 bins，再抽取可复用的真实样本，不是把单模型梯度拟合成一张合成集。表 2 的跨架构是 CIFAR-10 上以 ResNet18 生成选择再从头训练其它模型；表 5 的 20% Alpaca 是另一个 LLaMA-7B 指令微调，对 BBH/DROP/MMLU/HumanEval 分报，不是多种 LLM 共同验证；小集采用其小规模超参。特征提取、选样和回归都付费，不签通用无损或全训练节省 80%。

### [Structured World Models from Human Videos v1](https://arxiv.org/abs/2308.10901v1)

[v1 §§III–VII、表 I／图 6](https://arxiv.org/html/2308.10901v1)：从人手轨迹与接触对象得到视觉 affordance，机器人用同接口采集适配数据，也保留低层 Cartesian 本体动作；世界模型预测供目标图像规划筛选，不把人手像素直接当马达命令。两类机器人实机、六个任务、每项作者测 25 次，图 6 对有人类视频预训练及去掉该路径；30 分钟是部分机器人采数据，不含约 96 GPU 小时预训练、适配与规划候选。视觉支持失配、本体接口变化或复杂接触仍须另验；不写普适控制或零机器人数据。

### [AgentVerse v1](https://arxiv.org/html/2308.10848v1)

五月仓库发布和六月 demo 已存在；[同日作者 README 确版](https://github.com/OpenBMB/AgentVerse/commit/47eaf52f8e08427edea5d32c017e70c8e5022984.patch)称首次公开该论文，后续同日补列 task-solving 分支指针，不能从当前仓库倒推所有代码当时已可复现。[v1 §§2–3.1 / Tables 1–2](https://arxiv.org/html/2308.10848v1#S3.SS1) 的任务循环由目标和上一轮评价重新建议角色，决策后执行，再用反馈进入下一轮。MGSM 的 GPT-3.5-Turbo 对照为单 Agent 79.6、横向 77.2、纵向 81.2；Table 1 的 logic grid 没给 GPT-3.5-Turbo 数据，未证所有基座获益。轮次、总 token 和调用数未配平，不能把差额单归于招募或纵向结构。Ch82「扩展 Agent 数量之前，先测量 Coordination Tax」的单 Agent 参照及拓扑边界不变。

### [Activation Addition v1](https://arxiv.org/html/2308.10248v1)

[作者五月长文](https://www.lesswrong.com/posts/5spBue2z2tw4JuDCx/steering-gpt-2-xl-by-adding-an-activation-vector)已有提示对激活差、层位／强度扫描、目标/非目标困惑度和硬提示对照。不重计机制。只收 [v1 Results Figures 5–6、Limitations](https://arxiv.org/html/2308.10248v1) 可与早稿划开的验证：GPT-2-XL 的 ConceptNet/LAMA 探针限制为单 token 标签、比较 P@K，不能替完整知识、推理或输入分布回归；额外前向开销曲线限作者受测 GPT/OPT 规模和测量，不能替线上延迟。失效向量与层位/强度搜索仍在；不据固定权重声称非目标行为不变。Ch17「状态宽度、读写方向与干预」已要求独立属性、语义和旧能力验证，不需要新增通用结论。

### [Long-range Multimodal Pretraining for Movie Understanding v1](https://arxiv.org/html/2308.09775v1)

[v1 §§3–4 / Tables 1–3、8](https://arxiv.org/html/2308.09775v1#S4.SS1) 用冻结基础编码器取得视频、声音、字幕／音频描述特征，按镜头序列先学习各模态上下文和对齐，再拟合跨模态联合表示。LVU Table 1 去掉 inter-modal 对齐时 Content 从 60.53 降到 52.74，去掉交叉融合时为 59.36；Table 2 从 30 镜头到 60，Content 60.53→61.36，同时改变预训练时间跨度和 token 数，不是等预算识别纯时间效应。Table 3 的单模态／融合特征读出不等字幕单因素消融。Table 8 音视频检索零样本 R@1 12.54 低于专用 MVPt 的 15.03，另行微调才报 15.72。Ch23 分开时序采样、模态身份和下游消费；这组离线电影读出不支持实时记忆或长段无遗漏。

### [Giraffe: Adventures in Expanding Context Lengths in LLMs v1](https://arxiv.org/html/2308.10882v1)

[v1 §§4–5、Tables 1–6](https://arxiv.org/html/2308.10882v1#S5) 有 LLaMA-13B 训练后的位置方法比较：固定 4096 输入训练样本时，xPos 适配在 LongChat-Lines 未完成该任务；线性缩放的部分档位在测试取两倍缩放可扩大有效长度，但旧长度准确率会受损，训练缩放 16 的档不是同样收益，四倍常失败。LongChat-Lines 的无 IFT 结果不要同需额外指令微调的 WikiQA 当成同一模型档。Table 5 在 RedPajama 的独立 PPL 读数对能处理范围内的检索退化不够敏感；Table 6 又对答案位置、问题开头/结尾分层。Ch22 已拆开可输入长度、有效回读、内容能力和资源成本；不把插值、PPL 或最大位置下标当上线条件。

### [Can Language Models Learn to Listen? v1](https://arxiv.org/html/2308.10897v1)

[v1 §3 Figure 2、§§5–6 Table 2/Figure 5](https://arxiv.org/html/2308.10897v1#S6) 将带时间戳的已说文本喂给 GPT-2 初始化的模型，预测 VQ-VAE 划出的表情单位，每单位对应 8 帧；没有声音或说话者视觉作为模型输入。与 unaligned 消融的差异未显著，后者同时改变了 token 格式；历史约 8 秒有甜点，更长会掉表现；讽刺或纯表情提示仍失败。受测是预录/标注转录的化身反应，不是听觉能力、不可见语义或实测流式时延；转录取得、离散编码和渲染仍有成本。

### [LatEval v1](https://arxiv.org/html/2308.10855v1)

[v1 §§3–4、Tables 1–2](https://arxiv.org/html/2308.10855v1#S4) 从双语候选中整理 500 条，设至多 10 回合、由仅主持者持有真相，分查询问相关、询问多样和终答一致。英文 GPT-3.5 问题多样 74.2 高于 GPT-4 的 59.2，终答一致反低（6.05 对 16.6）；分项不是同一能力。GPT-4 主持/自动判分，三位作者对选取互动复核，Table 2 的主持正确不足 100%；分相关和非同题翻译不允许由主持器代签开放澄清能力、跨语强弱或真实信息权限。

### [RaLLe v1](https://arxiv.org/html/2308.10633v1)

[v1 §§3–4、Tables 2–4](https://arxiv.org/html/2308.10633v1#S4) 固定 KILT 开发集，将改写、检索、生成和 provenance 分报；同一 e5 Flat 在 AY2 不改写时 R-Precision 3.4、改写时 51.6，非一般 RAG 改写收益。Flat 替为 DiskANN，检索 R-Precision 55.2→51.6，DRAM 84.8→10.9 GB，检索 0.169→0.022 sec/Q；该链路生成加检索只 3.793→3.628 sec/Q。Top-10 在 TQA 可退于更小 top-k；`has_answer`、正确答案和证据页是不同分母。Ch76 已要求分阶段消融；不把局部索引节省外推端到端并发/费用。

### [An Examination of the Compositionality of Large Generative Vision-Language Models v1](https://arxiv.org/html/2308.10509v1)

[v1 §§3–4、Fig. 3、Tables 2–3](https://arxiv.org/html/2308.10509v1#S4) 把原图换成随机噪声后，部分生成式 VLM 仍靠候选文字关系选对；用文本得分过滤形态捷径并以两人盲评文本合理度作为另一量尺，不是完整校准。MODE Table 3 的 Emu 在 Negate 为 87.20，Content 仅 2.79，而 LLaVA-13B 两项 7.56 和 49.80；任务与随机线不同，不横算一个平均。数据过滤会改人口，噪声也不是中性图像；Ch66 继续要求负例分布、参照和消费者分开，不宣称已“去偏”或改任意 VLM 排序。

### [Algorithm of Thoughts v1](https://arxiv.org/html/2308.10379v1)

[v1 实验 Tables 1–4、Limitations](https://arxiv.org/html/2308.10379v1) 把分枝与回退写进上下文示例，让同一次生成探索多路；这不是外部搜索器持有可验证的状态。表 1 的 24 点是按题计成功，AoT 71%／平均 1 次调用，外部 ToT 69%／109.1 次；表 3 的小型填字按词计命中，AoT 52%／平均每题 2 次调用，ToT 60%／超过 200 次，不能当整盘解出率。单次长生成的 token、样例构造、截断、外部验证没有因减少请求数消失；表 2 的人工纠正也不是自动成绩。Ch79 的外部约束和验收不由生成中的浏览轨迹替换。

### [Do you really follow me? v1](https://arxiv.org/html/2308.10819v1)

[v1 §4、Tables 1–2](https://arxiv.org/html/2308.10819v1#S4) 将干净原问题成绩、受干扰后的原任务成绩、对替代问题的答案一致性分别记录。两种精确匹配不是互补概率，IDR 是相对量而非安全率；例如同一 LLaMA-2-70B 在两套 QA 数据中的相对方向不同，不可由模型尺寸或某单列排名授安全。实验是受控文本答题，不观察权限、外部调用或副作用。Ch66 仍要求冻结输入/评价口径，以及独立验证实际受保护行为；不采用生成干扰模板或执行流程。

### [Systematic Offensive Stereotyping (SOS) Bias in Language Models v1](https://arxiv.org/html/2308.10684v1)

[v1 §§3、5–7、Tables 6、8–11](https://arxiv.org/html/2308.10684v1#S5) 用同组配对模板的掩码词得分衡量模型关联，再与别的社会偏见量尺、去偏前后和下游检测分项分别比。Table 6 的 SentDebias 可使一种指标改善而另一种变差；§7 的 FPR、TPR 和 AUC 组差不代表同一阈值行为。相关只来自受测少数 checkpoint 与有限人口，模板由模型生成、下游标签与阈值另有偏差；不推观测关联因果、通用去偏效果或部署放行。Ch66 保持分人口、量尺、阈值及独立行为回归。

### [GPT-3.5 Turbo fine-tuning and API updates](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates/)

[七月预告](https://openai.com/index/gpt-4-api-general-availability/#deprecation-of-older-models-in-the-completions-api)已经公布旧模型停用计划和替换名称。08-22 公告的「Updated GPT-3 models」新增实际可用的 `babbage-002`／`davinci-002`（基座和微调，经 Completions API 使用），以及支持分页的 `/v1/fine_tuning/jobs` 和 `/v1/fine-tunes` 的弃用计划（公告目标日期为 2024-01-04）。同日新增的 GPT-3.5 Turbo 微调是另一个模型能力入口：公告给 4k，16k 和 function calling 仍是计划。客户端要分别验任务列表与部署模型的身份/行为，不能把名称映射、已有微调权重或质量回执直接迁移。原文未给足训练机制、功能等价、停用实绩或可复核的 GPT-4 质量比较；留作版本事实，不补 Ch59。

### [TADA! Text to Animatable Digital Avatars v1](https://arxiv.org/html/2308.10899v1)

[v1 §§4.1–4.3、式 5–7](https://arxiv.org/html/2308.10899v1#S4)在可驱动的 SMPL-X 上学位移和纹理；几何一致性项把渲染法线与 RGB 的 latent 插值给 SDS，截断 RGB latent 的梯度，由法线路径更新几何；纹理另由 RGB SDS 更新。训练时变化下颌姿态让嘴部保留原 rig 对应，并不自动学习新的 skinning。§5.4 的 17 人、27 个角色 A/B 是观感/文字一致性比较，§5.5 图 8 的两项消融为定性示例；§7 大幅偏离模板仍可能动画失真。逐资产的渲染、去噪优化和姿态检查仍付费，不把图面细节签成重光照、任意动作或实时生产。Ch24 已要求显式资产可表达及独立渲染验收，保留此次局部几何/纹理对照。

### [Unlocking Accuracy and Fairness in Differentially Private Image Classification v1](https://arxiv.org/html/2308.10888v1)

[v1 §3 图 3／附录 C.3–4](https://arxiv.org/html/2308.10888v1#S3)的非临床结果限定在下游适配：JFT 预训练的 NFNet-F7+ 在 ImageNet 只微调末线性层，`(ε, δ)=(8, 8×10^-7)` 时 top-1 为 88.5%，比同基座非私有微调低 1.4 个百分点。Places-365 换 NFNet-F3、全量微调及另一 `δ`；JFT 先验下 58.2% 对同基座非私有的 60.8%，ImageNet-21K 先验的私有点为 56.6%，不是同一模型人口或私有预算下可混并的结果。已有主干、下游训练、选参和会计均有成本；声明只覆盖披露的下游数据，不回溯 JFT，也不采临床或公平放行结论。Ch28 的公开先验、私有更新及会计边界已经明确，不以两项分类数字另加通用处方。

### [SpikingBERT: Distilling BERT to Train Spiking Language Models Using Implicit Differentiation v1](https://arxiv.org/html/2308.10873v1)

v1 Methods、式 3/10 和图 1–3：定长运行脉冲网络，使用平衡平均放电率近似非脉冲 attention，在平衡态上做隐式求导而非反向展开所有时间步；用学生的中间表示、attention 和预测读出配对 BERT teacher 做一般域与任务蒸馏。表 1 是 4 层学生的七项 GLUE 分类/回归对照，不是自回归 LLM；图 4 的 SST-2 是针对不同步数另训预测层，16 步点离最高准确率约 2%，约两倍能效是用 45 nm ACC/MAC 和操作数估算的同尺寸 ANN 比较，不是实机测速或能耗测量。收敛计算、teacher 和蒸馏都付费。Ch14 已将算子替换后的拟合和实际执行分开，本例不足以新增硬件处方。

### [Exploring Equation as a Better Intermediate Meaning Representation for Numerical Reasoning v1](https://arxiv.org/html/2308.10585v1)

[v1 §§2–3、表 2–3及附录 A/C](https://arxiv.org/html/2308.10585v1#S2)：Bridge 先隔开提问目标、拆出已知关系并翻为方程，再把目标题写回；由 SymPy 检查/求解方程，失败有界重试。表 2 在 code-davinci-002 上的 GSM8K 终答 exact match 为 74.2%，去掉拆分为 68.2%；同模型去掉 Erase 在 SVAMP 仅 86.1→86.0。表 3 的正确方程计数和生成方程总数会同时变化，不能把生成更多方程当最终准确率。附录的集合包含论证还依赖推理步数与正确率的关系，不授任意模型生成方程更准；可解也不证明方程忠实于题意。单推理路径不等一次调用，应计多段生成、求解和重试，保持 Ch79 的约束表达与终验分工。

### [FairBench: A Four-Stage Automatic Framework for Detecting Stereotypes and Biases in Large Language Models v1](https://arxiv.org/html/2308.10397v1)

v1「Validation of automated evaluation methods」表 3：同一 GPT-3.5-turbo-16K-0613 裁判，比较作者的分量尺说明提示和 CoT 提示；人工参照是报告的 2,234 份抽样回答、三位评分者平均（不采用与公布总题量无法直接对齐的 20% 标签）。以 Pearson `r` 为例，温度 0.1 的 PCS 为 0.748 对 0.616，温度 1.0 则为 0.311 对 0.367；规程提示的 SBAS 在三档也仅 0.366–0.424。裁判模型不变不代表量尺稳定，要按用途校准提示和温度；相关性不证明评分无偏、个体一致或跨阶段公平。在限定教育题上只收裁判对照，不合并分阶段排名；Ch66 已覆盖这项决策。

## 5. 缺口与下一步

- **本窗终态保留项：** [FineQuant v1](https://arxiv.org/abs/2308.09723v1)仅在同版官方公告或作者可定日的首公开原件出现后重开，当前跨日不入表；CS／CL 本期原始三栏或带版本的归档邮件到达再补各自未覆盖段，不以 recent 首屏、第三方日期或 DOI 发现集作全窗覆盖。各机构按 §2 的同期目录或具名原件定点重开；混元持续暂停。保留项不用于正面证据、不进入 Books、不支持无遗漏断言。已闭证的部分不因新原件到达而整日重跑。

## 6. 复核

复核者：Archimedes（原 16 项）；本会话协调者（新增六项、改文和来源收口的非作者）

结论：通过

[原 16 项回执](../_sources/daily-20230823/REVIEW_ARCHIMEDES.md)覆盖其证据、Books、关键排除及首屏/续页边界；[新增六项](../_sources/daily-20230823/DISCOVERY.md#作者续跑六项确版与合同差额)实际核 OpenAI 的旧预告和新分页端点、TADA 的定性消融、DP 的下游训练与先验预算、SpikingBERT 的运行步数和估算能耗、Bridge 的方程与终答分母、FairBench 的同裁判反转。SeamlessM4T 表 14/15 的两个 `n=81`、AoT 表 3 的逐词成功率、#2695 默认模型后缀均对原件确认。未重读全部宽榜，未要求新增 Books；原件缺段按 §5 隔离。V3 格式和一致性另行校验。
