# Daily Research — 2023-10-05

**规范：** V3
**窗口：** 2023-10-04 ～ 2023-10-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:29:01+08:00

## 1. 结论

40 个材料家族已独立验收。真值停止、额外采样和内生纠错不同；FastGen 按当前请求选逐头 KV 规则，不认证后续读取得到同等质量；Ring Attention 扩大可容纳窗口，但不消除全局计算。六处 Books 写后均通过：Ch18 的占位与读出、Ch45 的逐头保留、Ch22 的核替换/特征近似与频响/换基条件、Ch27 的合成描述筛选和 Ch24 的源分支重放。Stack Attention 已由 Ch17 负责；HallE-Switch 只是具体代理对照。部分 arXiv 与机构历史原件仍只作隔离保留，未移动任何既有候选日期。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期晚段 Research 载荷及三个实际目录 API](../_sources/daily-20231005/CONTINUATION.md#非作者确版可执行余项与机构实际回放)实读首条 DALL·E 3 技术卡；RSS 1,481 条无本窗项，[厂商确认](https://openai.com/global-affairs/our-approach-to-frontier-risk/)技术卡 10-03 已公开；W&B cookbook 无训练机制增量。 | 受阻 | 同期已得首屏、专题和具名查询不代窗末及其余分页；按 §5 定点恢复。 |
| SRC-ANTHROPIC | [Societal Impacts](https://www.anthropic.com/research/team/societal-impacts) 06-29～10-17 确认一项；Interpretability 侧 10-05 是邻日，另查近期 Alignment、Engineering、Frontier Red Team 首屏与部分月份。 | 受阻 | 未取得后三组 10-04 的历史篇目页。 |
| SRC-GOOGLE-AI | [DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/) 读过 10-02～05，10-03 两条题录均指既有 arXiv 家族；当天 [Assistant with Bard](https://blog.google/products-and-platforms/products/assistant/google-assistant-bard-generative-ai/) 和 [球面 CNN](https://research.google/blog/scalable-spherical-cnns-for-scientific-applications/) 分别按未披露机制、主线范围排除。 | 受阻 | Google Research Pubs 目标日历史切片未恢复，不影响已取原文。 |
| SRC-META-AI | [当窗 12:46Z Research 回放](https://web.archive.org/web/20231004124638id_/https://ai.meta.com/research/)实际读取 243,245 解码字节，列 NLLB、Casual Conversations、ArchRepair 等旧精选；已查 09-27 图像生成 card、11-30 回顾的窗外边界。 | 受阻 | 精选页不代目标窗 FAIR 历史发表列表；只在取得同期目录或带日技术正文时复开。 |
| SRC-QWEN | [原项目 NEWS](https://github.com/QwenLM/Qwen#news) 核邻界 09-25～10-17；同期技术报告 v1 与项目 release 分开。 | 受阻 | 主项目 NEWS 已查；未恢复 2023 旧博客／Qwen-VL 当日切片。 |
| SRC-DEEPSEEK | [GitHub 组织](https://api.github.com/orgs/deepseek-ai) 10-18 建立，Coder 许可证载 10-23；官网现代模型目录不覆盖目标窗。 | 受阻 | 该组织发布入口当时未建立；缺同期独立官方研究目录，不拿 GitHub 日期否定其他外发。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 可见历史尾段止 2024-05；GitHub 组织 2023-03 已存在。 | 受阻 | 当前博客不包含 10-04，缺同期平台或技术项目目录。 |
| SRC-TENCENT-HUNYUAN | 批次约束：不恢复暂停源。 | 受阻 | 按授权保持暂停，本次不访问，不据此断言零命中；仅在用户解除暂停后重开。 |
| SRC-ZAI | Research 不可访问；已查现 release notes 以及 ChatGLM2/3 项目正文。 | 受阻 | 缺 10-04 研究目录与同时期项目发布快照。 |
| SRC-BYTEDANCE-SEED | [现官方论文目录 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)给 `x-tt-locale: US` 实取 11 条，按 BJT 无本窗记录。 | 受阻 | 仅关闭所取可枚举当前目录，缺 2023-10-04 同期机构切片，不推断该团队没有早期项目。 |
| SRC-BAIDU-ERNIE | 技术博客目前回到现代首页，PaddlePaddle/ERNIE 仅现版本；另查 ERNIE 4.0 的 10-17 邻界。 | 受阻 | 缺旧博客、技术归档实际日期页。 |
| SRC-XIAOMI-MIMO | [官方 2025Q1 披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 确认 2025-04 首发 MiMo。 | 不适用 | 本窗尚无所注册的 MiMo 模型研究入口。 |
| SRC-MINIMAX | 中英博客、Agent 博客与 GitHub 均为后期；招股书给出 2023 年 5、9、11 月邻界。 | 受阻 | 未恢复 10-04 具体技术档案，里程碑不是逐日列表。 |
| SRC-ARXIV | 复原 10-04 New/Cross 的 cs.AR、cs.MA、cs.PL、cs.PF、cs.IR 全段及 cs.DC 首 5/14；cs.OS 本日无栏。按 12 类主题复用 DataCite；精确 Atom 后批 23/23，L2MAC 由 cs.PL 公告定窗，FedBPT 经[同期摘录与确版 OAI/DOI](../_sources/daily-20231005/CONTINUATION.md#再续同期主榜摘录与-oai-版本恢复)交叉核。[补查五个 Issue 具名 v1](../_sources/daily-20231005/LATE-SCREEN.md#时间和早稿归属)按官方日程和 DOI 登记界归窗。 | 受阻 | 大类正文、cs.DC 尾段、同日 Replacement 缺；关键词摘录、OAI 与 DOI 不按原榜补计。其余 Books 决策与独立复核另行处理。 |
| SRC-OPENREVIEW | 两条家族精确题名定点；论坛及按 ID 路由拦截，但官方题录搜索返回相同 `odate` 2023-10-14（北京）、分别匹配论坛 ID。详见[日期回执](../_sources/daily-20231005/DISCOVERY.md#arxiv-与机构题录)。 | 已检查 | 两个 note 不是窗前公开稿；不从创建日、正式接受日或 2024 稿反推早期正文。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Large Language Models Cannot Self-Correct Reasoning Yet v1](https://arxiv.org/html/2310.01798v1) | 2023-10-04 | 分离标签停止、无标签改写和同响应数重采样，缓解把 oracle 或额外样本当成模型内生纠错的归因错误；3 + 2 + 2 = 7。 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80：Reflection 与 Retry 的区别](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别)。 |
| [Large Language Models as Analogical Reasoners v1](https://arxiv.org/html/2310.01714v1) | 2023-10-04 | 脱离人工标注或外部检索时，让模型针对当前题先生成示例再推理，增加一种可测的示例来源；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：受单次条件化、生成示例质量及基座能力限制；不能把有限收益抽象成示例来源的通用排序。 |
| [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems) | 2023-10-04 | 给出偏差分数被不作答掩盖的反例，并披露标准化接口与模型实际输入格式失配，要求把有效作答与接口条件写入验收；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：评测结果属于完整 Runtime Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity)。 |
| [Making Retrieval-Augmented Language Models Robust to Irrelevant Context v1](https://arxiv.org/pdf/2310.01558v1) | 2023-10-04 | 给出后置支持校验误挡收益及混合检索上下文训练的对照；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76：从缺口诊断进入 Reader 与补检训练](../../../../books/part-07-agent/76-rag.md#从缺口诊断进入-reader-与补检训练)。 |
| [Model Tells You What to Discard: Adaptive KV Cache Compression for LLMs v1](https://arxiv.org/pdf/2310.01801v1) | 2023-10-04 | 以当前 prompt 对每头量测并绑定后续淘汰策略，取代统一或仅离线决定的保留；2 + 2 + 3 = 7。 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 请求级逐头策略](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#fastgen-request-local-head-policy)，已保存，独立写后通过。 |
| [Ring Attention with Blockwise Transformers for Near-Infinite Context v1](https://arxiv.org/pdf/2310.01889v1) | 2023-10-04 | 局部 Q 与环式 K/V 搬运保留全局交互，通过块计算覆盖传输来放宽单设备容量；3 + 2 + 3 = 8。 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22：把序列计算分布到多设备](../../../../books/part-02-model/22-long-context.md#把序列计算分布到多设备)。 |
| [Think before you speak: Training Language Models With Pause Tokens v1](https://arxiv.org/pdf/2310.02226v1) | 2023-10-04 | 给首答前预置可训练计算位置而不用逐步自采样，并揭示部署零延迟失配；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MODEL-DECODER-ONLY` [Ch18 固定占位与首答读出](../../../../books/part-02-model/18-decoder-only.md#pause-tokens-fixed-workspace)，已保存，独立写后通过。 |
| [MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts v1](https://arxiv.org/pdf/2310.02255v1) | 2023-10-04 | 原图、文字化视觉信息和逐题型反差揭示文字基准/总均分遗漏的视觉数学能力差异；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：视觉状态与阶段干预要分开记录信息权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)。 |
| [PolySketchFormer v1](https://arxiv.org/pdf/2310.01655v1) | 2023-10-04 | 换成多项式核再压特征，并把严格过去块与当前三角块分算；3 + 2 + 2 = 7。 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 核替换与特征近似](../../../../books/part-02-model/22-long-context.md#polysketchformer-kernel-and-feature-error)，已保存，独立写后通过。 |
| [HallE-Switch v1](https://arxiv.org/pdf/2310.01779v1) | 2023-10-04 | 从 VQA 指标转到描述中逐物体的支持，再按可观察/推断条件训练可调读出；2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 对象幻觉](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取)；切换代理仅留日报。 |
| [Benchmarking and Improving Generator-Validator Consistency of Language Models v1](https://arxiv.org/pdf/2310.01846v1) | 2023-10-04 | 平衡肯定/否定条件或选项顺序以排除恒答基线，分报一致性和实际准确；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：Judge 先证明看见了目标变化](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-先证明看见了目标变化再谈总体准确率)。 |
| [L2MAC: Large Language Model Automatic Computer for Unbounded Code Generation v1](https://arxiv.org/pdf/2310.02003v1) | 2023-10-04 | 长任务用指令存储和持久文件拆分状态，每步消费有界上下文，不按对话长度结算项目完成；2 + 2 + 3 = 7。 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81：Context 与 Environment 对齐](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐)。 |
| [SIEVE: Multimodal Dataset Pruning Using Image Captioning Models v1](https://arxiv.org/pdf/2310.02110v1) | 2023-10-04 | 用图像生成的多个文本视图评估现有 alt-text 相容性，只改变样本准入而非替换训练标签；2 + 2 + 2 = 6。 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 字幕用于筛选而不替换监督](../../../../books/part-04-training-system/27-data.md#sieve-caption-as-selection-signal)，已保存，独立写后通过。 |
| [Unveiling the Pitfalls of Knowledge Editing for Large Language Models v1](https://arxiv.org/pdf/2310.02129v1) | 2023-10-04 | 以关联编辑和往返编辑暴露目标命中时的非目标及历史状态回归；2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：Target Effect 与 Control Survival](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型编辑必须同时测-target-effect-与-control-survival)。 |
| [Language Models Represent Space and Time v1](https://arxiv.org/pdf/2310.02207v1) | 2023-10-04 | 用实体级与整区域/年代留出对照，区分坐标可读和模型具有可执行的时空表示；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5：信息存在、可读与被使用](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#信息存在可读与被使用是三个不同命题)。 |
| [Can Language Models be Instructed to Protect Personal Information? v1](https://arxiv.org/html/2310.02224v1) | 2023-10-04 | 把应保护样本与合法控制组分报、显示模型自判断和硬访问控制不可混淆；2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72：Effect-time Authorization](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)；仅防御。 |
| [Formalizing Natural Language Intent into Program Specifications via Large Language Models v1](https://arxiv.org/html/2310.01831v1) | 2023-10-04 | 后置条件须同时放过可信实现且能区分不满足规格的实现，两类通过率不互证；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81：Testing 与 Evaluation](../../../../books/part-07-agent/81-workflow.md#testing-与-evaluation)。 |
| [MiniGPT-5: Interleaved Vision-and-Language Generation via Generative Vokens v1](https://arxiv.org/html/2310.02239v1) | 2023-10-04 | 离散序列控制何处出图、隐藏表示提供连续生成条件，不要求将图像逐 token 自回归；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24：离散与连续状态交接](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#discrete-causal-state-与-continuous-flow-state-可以交错但不能混成一个身份)。 |
| [CAT-LM: Training Language Models on Aligned Code And Tests v1](https://arxiv.org/pdf/2310.01602v1) | 2023-10-04 | 预训练构建被测文件到测试文件条件，区分生成更多通过测试与新增覆盖；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：面向特定布局的可构建 Python/Java 项目，不能凭比较隔离配对机制的一般收益。 |
| [Zero-Shot Continuous Prompt Transfer v1](https://arxiv.org/pdf/2310.01691v1) | 2023-10-04 | 共享词锚作相对坐标以在目标空间搜索连续提示，降低直接搬 embedding 的失配；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：任务仅为狭窄事实探测，不把 proxy 对齐推广为泛用提示兼容。 |
| [Stack Attention v1](https://arxiv.org/pdf/2310.01749v1) | 2023-10-04 | 并行候选栈的软读写把数据结构归纳偏置显式带入 Transformer，而不等普通 query 对历史打分；3 + 1 + 3 = 7。 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17：执行深度与序列历史](../../../../books/part-02-model/17-transformer-layer.md#执行深度与序列历史是不同的状态预算)中的可微 LIFO、路径混合与受限泛化；不在 Ch22 重写。 |
| [PPT: Token Pruning and Pooling for Efficient Vision Transformers v1](https://arxiv.org/pdf/2310.01812v1) | 2023-10-04 | 区分低重要性删除与相关相似项合并，见到分层选择和反置策略的反例；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：ViT 分类测量不足以凭该阈值批准 VLM 视觉压缩。 |
| [Mini-BEHAVIOR v1](https://arxiv.org/pdf/2310.01824v1) | 2023-10-04 | 把家务高层规划实验搬到可程序化的符号状态及对象交互，以可重置性对换物理保真；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26：版本化生成环境](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#生成环境本身也是版本化训练状态)。 |
| [AlignDiff v1](https://arxiv.org/pdf/2310.02054v1) | 2023-10-04 | 偏好属性有单独的学习/条件化/执行评价接口，可在 episode 内切换目标；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：模拟 locomotion 条件控制的例子，评估代理、动作系统与真实人类目的不能代换。 |
| [Dynamic LLM-Agent Network v1](https://arxiv.org/pdf/2310.02170v1) | 2023-10-04 | 将中途选择参与者与结果一致早停从固定拓扑中拆出；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82：Participation Graph 与 Step Orchestration](../../../../books/part-07-agent/82-multi-agent.md#participation-graph-与-step-orchestration-是联合状态)。 |
| [Ask Again, Then Fail v1](https://arxiv.org/pdf/2310.02174v1) | 2023-10-04 | 同一问题追加非事实性压力，分母区分正确转错与错误转正；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80：停止条件需要 Typed Epistemic State](../../../../books/part-07-agent/80-reflection.md#reflection-的停止条件需要-typed-epistemic-state)。 |
| [Generalizable Long-Horizon Manipulations with Large Language Models v1](https://arxiv.org/pdf/2310.02264v1) | 2023-10-04 | 高层任务条件作为传统运动原语的具身接口，分别测新物件与新原语的执行反退；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26：从外观状态到关系动作状态](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从外观状态到关系动作状态)。 |
| [Time-LLM: Time Series Forecasting by Reprogramming Large Language Models v1](https://arxiv.org/html/2310.01728v1) | 2023-10-04 | 以文本锚的跨注意力和条件前缀适配冻结底座，需区别映射有效与预训练知识有效；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：时序预测的条件化证据不足以扩展 Ch23 的跨模态通用论点。 |
| [Towards Efficient and Effective Adaptation of Large Language Models for Sequential Recommendation v1](https://arxiv.org/html/2310.01612v1) | 2023-10-04 | 将冻结骨干多层表示移到离线，旁路沿深度适配，训练与全生命周期成本分账；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30：不写入静态权重](../../../../books/part-04-training-system/30-lora.md#不写入静态权重时适配面转移到哪里)。 |
| [Exploring Collaboration Mechanisms for LLM Agents: A Social Psychology View v1](https://arxiv.org/pdf/2310.02124v1) | 2023-10-04 | 比较相同互动轮数下交换辩论/自审次序和改变角色，揭示编排顺序会改变准确与成本；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82：参与图与逐步编排](../../../../books/part-07-agent/82-multi-agent.md#participation-graph-与-step-orchestration-是联合状态)。 |
| [Instance Needs More Care: Rewriting Prompts for Instances Yields Better Zero-Shot Performance v1](https://arxiv.org/pdf/2310.02107v1) | 2023-10-04 | 区分任务级固定指令与逐题转写，暴露转写器有时改掉本应保持的问题约束；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：当前小组对照支持特定模型和转写范例，不单凭收益更换生产 prompt。 |
| [Large Language Models Meet Knowledge Graphs to Answer Factoid Questions v1](https://arxiv.org/pdf/2310.02166v1) | 2023-10-04 | 为每个候选答案取与问题实体相连的子图，检验局部 KG 证据能否重排，而不是给生成器一张不加区分的图；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76：Query Policy 与 Evidence Graph](../../../../books/part-07-agent/76-rag.md#query-policy-与-evidence-graph-分开拥有控制与证明)。 |
| [FedBPT v1](https://arxiv.org/html/2310.01467v1) | 2023-10-04 | 冻结底座下传输的是低维提示搜索状态，不是权重梯度；同维度的 FedAvg-BBT 和带损失的搜索聚合结果不同，但全量协方差、评估和双向流量仍需分账；2 + 2 + 2 = 6。 | 标准完成 | 仅报告： [Ch36 的联邦共享状态](../../../../books/part-04-training-system/36-distributed-training.md#federated-tensor-type-定义一轮协议能表达什么)已区分载荷与本地计算；本文无完整流量和隐私验收，不补默认协议。 |
| [Robustifying State-space Models for Long Sequences via Approximate Diagonalization v1](https://arxiv.org/html/2310.01698v1) | 2023-10-04 | 先小扰动 HiPPO 再对角化，把初始化的频响误差与基变换条件数分开检验，而非直接丢弃低秩项；3 + 2 + 2 = 7。 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 双重数值验收](../../../../books/part-02-model/22-long-context.md#ptd-frequency-and-basis-conditioning)已通过非作者写后。 |
| [Can large language models provide useful feedback on research papers? v1](https://arxiv.org/html/2310.01783v1) | 2023-10-04 | 将论文级反馈配对与洗牌空对照分开，揭示重合、具体性和用户有用度并非同一验收；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：Judge Agreement](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)已把人口、比较量尺与真值权限分开；局部洗牌对照留日报。 |
| [HPCClusterScape v1](https://arxiv.org/html/2310.02120v1) | 2023-10-04 | 把作业与设备绑定，在同一时段按节点内角色分层，避免把集群或整作业均值当故障定位；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-MONITORING` [Ch67：Collective Telemetry](../../../../books/part-06-ai-infrastructure/67-monitoring.md#collective-telemetry先聚合定位再短时展开)已分聚合、rank 身份与局部取证，不写界面与阈值。 |
| [Direct Inversion v1](https://arxiv.org/html/2310.01506v1) | 2023-10-04 | 只修源参考轨迹的反演偏差，不把同一修正直接传给目标采样，分开验证保真与编辑；2 + 2 + 2 = 6。 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 源参考纠偏](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#direct-inversion-source-only-correction)已通过非作者写后。 |
| [Exploring Naming Conventions (and Defects) of Pre-trained Deep Learning Models in Hugging Face and Other Model Hubs v1](https://arxiv.org/pdf/2310.01642v1) | 2023-10-04 | 把发现用名字、声明架构、载入后结构拆开；结构离群只提名，经人工核验才区分错标与少标；2 + 1 + 2 = 5。 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 架构与制品身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)，不把历史样本计数用作准入阈值。 |
| [DeepZero v1](https://arxiv.org/pdf/2310.02025v1#page=8) | 2023-10-04 | 分开零阶更新坐标、权重稀疏和探测前向的成本；视觉从零训练的质量优势只在所测工作点，2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch28 的查询预算与有效更新支持不变。 |
| [Test-Free Fault Localization v1](https://arxiv.org/pdf/2310.01726v1#page=8) | 2023-10-04 | 普通修复的代码行候选不依赖测试覆盖作输入；同一基准在 Top-1 与 Top-5 的差额不同，2 + 1 + 2 = 5。 | 标准完成 | 仅报告：防御性定位评价，不作缺陷确认、替代测试或操作授权。 |

## 4. 证据与知识整合

### [Large Language Models Cannot Self-Correct Reasoning Yet v1](https://arxiv.org/html/2310.01798v1)

精确 v1 §2、§3.1–3.3、附录 B 表 6、§7。初答、反馈、重答是不同调用；表 1 的 oracle 让真值决定停止，正确答案不会被后续轮改坏。表 2 的 CommonSenseQA（五选项）给随机选剩余选项同一停止权限：GPT-4 两轮随机达 91.0%，高于 oracle 自纠的 85.5%；GPT-3.5 的随机 87.9% 未超过 oracle 自纠的 89.7%，不是全列随机都赢。该比较拆出正向收益中选择/停止的作用，不把随机基线移到开放式答案。

去掉标签停止后，表 3 的默认温度 1、最多两轮下，GPT-3.5-Turbo-0613 的 CommonSenseQA 从 75.8% 到第二轮 41.8%（1 → 5 次调用）；GPT-4（论文记录访问 2023-08-29）的 HotpotQA 一轮 49.0% 不变、两轮 43.0%，不是每条切片每轮都降。GPT-4 的 GSM8K/CommonSenseQA 各随机 200 题，HotpotQA 100；GSM8K/HotpotQA 用 exact match，CommonSenseQA 用选项准确率。图 1 显示 GPT-3.5 可把对题改错；附录 B 表 6 几种反馈措辞不把这组 GSM8K 结果转成普遍改进。另行比较的 §3.3 表 4 使用不同的 GPT-3.5-Turbo-0301：完整 GSM8K 上，6/9 个响应的 debate 为 83.2%/83.0%，相同响应数的 self-consistency 为 85.3%/88.2%，不等实际 token、输入或延时预算。

可采用的是有边界的归因：停止是否用了真值、增加多少样本、以及允许覆盖正确旧候选必须分列；不能从有限 prompt 和基座推出模型不能自纠，也不能把有独立工具反馈的系统归为同一处理。供应端硬件、precision、总输入/输出 token、并发和 SLO 未披露，不能作成本或速度结论；本文未复现。Ch80 的 [Reflection 与 Retry](../../../../books/part-07-agent/80-reflection.md#reflection-与-retry-的区别) 已把新样本/反馈/selector 分开，[误放行、误拒绝与允许修改的范围](../../../../books/part-07-agent/80-reflection.md#误放行误拒绝与允许修改的范围) 已要求保存旧候选、测试修订结果并保留独立真值来源。

### [Large Language Models as Analogical Reasoners v1](https://arxiv.org/html/2310.01714v1)

精确 v1 §4–5、§6 表 1/2/4 及 §6.6。一次生成先产生 (K) 条逐题问题—理由—答案，再在同一输出序列作答；部分编程题先生成有关知识。不是外部检索、参数更新或独立 verifier。作者在 GSM8K 的 GPT-3.5-turbo 以温度 0 测准确率：固定 5 例 76.7%，自生例 77.8%。表 4 的 GSM8K 小基座 text-curie-001 与 text-davinci-001 的检索分别 3%/11%，自生成 2%/9%；text-davinci-003 的 57%/61% 反转，该设置还用 in-context 演示如何生成，不能单归因于参数规模。

Codeforces 2023 A 级题，每题用温度 0.7 采 10 个程序，按全部测试通过计算 Acc@1/10，不是任选一个可部署输出。GPT-3.5-turbo-16k 只生成示例时 13%/25%，而固定 3 例 11%/27%（Acc@10 反退）；GPT-4 的 Acc@1 两者同为 17%。加知识与示例的组合有另外的增益，但改变生成文本、预算与条件。§6.6 的 50 个所选失败中既有不相关或解错的示例，也有示例正确却迁移失败，不能把错误比例当全样本分布。总 token、硬件、precision、并发和 SLO 未披露，不从省检索推出端到端更快。Ch74 的 [Instruction、Example 与 Schema](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema) 已要求校准例子质量、选择与预算；本日补一组有限的自生/检索分支证据，不建议据此改变默认选择或新增长期正文。

### [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems)

原厂说明的 [BBQ 一节](https://www.anthropic.com/research/evaluating-ai-systems#the-supposedly-simple-multiple-choice-evaluation) 披露部分模型得到 0，并经内部控制发现并未实际回答问题；因此分数必须与有效作答、题目可回答性和分母同报。这里不能断言是全部拒答、解析错误或内部偏差已降低。[HELM 一节](https://www.anthropic.com/research/evaluating-ai-systems#one-size-doesnt-fit-all-when-it-comes-to-third-party-evaluation-frameworks) 在统一协议下不使用 Anthropic 常规 `Human/Assistant` 格式，是评测条件与部署条件错位的厂内观察，不是实验量化的 HELM 普遍失准；统一协议仍可用于自身条件下的比较。没有受控模型版本、样本数、完整原始输出、比较误差、硬件或 SLO，不能给任何可迁移量值或偏差保证。Ch66 [公平目标的证据条件](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口-cue-不能代替真实群体与公平目标) 已分“有证据时正确作答”和“证据不足时正确选择 Unknown”，[Runtime Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity) 已要求把接口版本、实际配置、未响应/拒答与分母作为验收对象。

### [Making Retrieval-Augmented Language Models Robust to Irrelevant Context v1](https://arxiv.org/pdf/2310.01558v1)

v1 §2.1–2.2、§3.2、§4 图 4–5、附录 A.3 表 5。NLI 对两次生成作**后置选择**，不是检索前删文档：无检索与有检索各答一次，后者的最终和中间问答全被已有检索文本判蕴含才选用。低质输入时能止损，但也压低 2WikiMQA、Bamboogle 的有用检索收益；且无检索答案不是独立真值。另一支路用 top-1、低排或随机上下文构成训练条件，多跳用经过过滤的教师分解来制样。Llama-2-13B 同为 fine-tune 的对照在 StrategyQA 低排输入下，混合训练为 68.6%（三 seed），低于训练/测试均不检索的 69.8%，不是逐切片无损；相比只以 top-1 训练，Google 随机上下文的跨表均分优势 3.2 点也不是部署分布的期望收益。替换检索器、教师分解、推理两路生成、校验与适配均有成本；硬件、precision、并发、SLO 未核披露。题目可从参数记忆作答不等有证据，不能用其替代拒答门。Ch76 已分开[证据交付和使用](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)、正确支持／干扰的训练人口与外置充分性校验；相邻 Ch75 管输入装配，Ch77 管长期写入，不另增 owner。

### [Model Tells You What to Discard: Adaptive KV Cache Compression for LLMs v1](https://arxiv.org/pdf/2310.01801v1)

v1 §3.2–3.4、式 (1)–(2)、算法 1–2、§4.2、§5 图 5 与表 1–3。Prefill 观察本请求 prompt 的逐头稠密注意力，以 recovery 阈值选择最省的受限候选组合（特殊 token、标点、累计频率、近期窗口的并集或 FullKV）；decode 沿该头已选策略管理新旧位置，频率统计可继续更新，并非按位低比特压缩。历史注意力保真是代理且假定同序列生成侧结构足够稳定，不能证明未来冷证据仍在或所有查询无损。§5.2 的 FP16 权重、batch 16、序列 512 下，微调 LLaMA-65B 在阈值 95% 时报告 KV 削减 44.9%、对 full cache 的 AlpacaEval 胜率 44.2%；98% 则 36.0% 与 49.8%，前一点甚至低于作者采用的 45% 经验线。不是等质加速或吞吐数据；v1 研发描述不等兼容 CUDA kernel 已验证。未核硬件及完整输入/输出切分、并发到达和 SLO；端到端要计 prefill 画像、候选评分、不同头布局、decode 统计及 page/gather，保守时回 FullKV。

Ch45 [Head-aware Cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任) 的相邻 DuoAttention / MoA 分支是离线学习或校准部署策略；下一节明确 prefill 统计不代替 decode 需求，Ch44/46 分别说明 decode 预算和 batch token budget。已保存 [FastGen](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#fastgen-request-local-head-policy) 独立段：按当前请求选策略并随缓存绑定，保留代理阈值、质量反侧及驱逐前 FullKV 回退；独立写后通过。

### [Ring Attention with Blockwise Transformers for Near-Infinite Context v1](https://arxiv.org/pdf/2310.01889v1)

v1 §2–3/算法 1/表 1–2、§5.1–5.3 与 §7。每卡留本地 Q 块，首尾相接地发送当前 K/V 并接收下一块；在线合并归一化统计，块顺序不是语义位置顺序，不近似掉应计算的 Q–K 配对。§3 在其带宽和算力模型下要求块计算能覆盖块搬运（\(c\ge F/B\)）；这是理想重叠条件，真实调度、链路、掩码、rank 不均衡和流水开销不会凭此消失。表 1 的每层激活对比按 bfloat16，表 3 的最大可容纳序列用 batch 1、无 DP（按其 TP 配置，含 A100/TPUv4 等组）；不是大型模型已完成同长度的训练、端到端吞吐或生产 inference SLO。§5 的 8×A100 LLaMA-13B 512K ShareGPT 微调和线检索是另一组质量证据；作者在 §7 明称未做大规模训练，低层 kernel 仍可优化。Ch22 该节已有 Ring、通信条件以及与交换 Q/KV 驻留、二维 tile 的比较，未宣称减少全局配对；Ch19 的 KV 模型状态和 Ch21 的 MoE 专家容量是不同问题。不另改书。

### [Think before you speak: Training Language Models With Pause Tokens v1](https://arxiv.org/pdf/2310.02226v1)

v1 §3.1–3.2、§4.1/4.3、§5 图 4、§6 与附录 C 表 1。可学习占位符随机插入预训练序列，不以预测占位符本身计 loss；微调与推理将其附到输入后，从末尾读首个答案分布。微调时首答之前的输入与槽不计作中间答案监督；图 4 的预训练与微调引入条件不可互换。固定位置增加模型可计算的输入位置，不等自采样 CoT 的多轮串行依赖。1B / 130M、英文 C4 因果预训，200B 总 token 对齐但占位分支真实文本约少一成；下游每设置五次微调，主结果选 10/50 中较优。1B GSM8K 准确率 7.5% → 8.5%，50 个占位又回近基线，HellaSwag 非提升；只给普通模型加句点无增益，已适配分支去掉占位可能严重回退。不是更长就更好、等额推理成本、或者标准模型免训练获益；部署硬件/precision、并发/延迟 SLO 未核披露。

Ch18 [预置工作区](../../../../books/part-02-model/18-decoder-only.md#预置工作区与逐请求搜索改变的是输入状态) 已区分固定工作位置、逐步 hidden 回灌与请求级搜索，但正文的 RiM 用分阶段显式读出监督，不等 v1 的“不预测占位符／训练推理同一首答边界”。已保存 [Pause Tokens](../../../../books/part-02-model/18-decoder-only.md#pause-tokens-fixed-workspace) 独立段，明确 checkpoint、token ID、数量及首次读出构成同一部署契约；不静默删占位，回退到通过资格检查的普通模型。独立写后通过。Ch19 说明多位置的 K/V 和首答计费，Ch28 仍负责预训练人口，均不另写。

### [MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts v1](https://arxiv.org/pdf/2310.02255v1)

v1 §2.4 与 §3.1–3.5/表 2、附录 F.4（表 36）；只采 v1，不借项目主页的后续 GPT-4V 全集结果。6,141 题，主表 testmini 1,000；长回答先用抽取器提取再按类型归一、评 accuracy，200 条抽取初测不能证明所有模型输出都可同等解析。二例 PoT GPT-4 在只问题 vs 加 Bard caption 和 EasyOCR 时总体 26.0% → 33.9%、几何题 33.2% → 39.4%，图像输入的 Multimodal Bard 分别 34.8% 与 47.1%；反过来图表问答为增强版 PoT GPT-4 30.1%、Bard 26.0%。正文还例示 caption 夹错而最终答对，不能把答案正确当视觉读对；不同底座、prompt、辅助链和评估口径不能作原图的单变量因果对照。Ch66 已分原子感知、端到端推理、原图与中间描述及阶段干预权限；相邻 Ch23 说明表示的形状、布局和信息来源，不需要把榜单固化到表示章。未核全部原像素、代码、外部模型配置或服务成本。

### [PolySketchFormer v1](https://arxiv.org/pdf/2310.01655v1)

v1 §2.1、§3–5/式 (2)/表 1–2、§6。将 softmax 指数核替为多项式，独立 sketch 并平方内积以非负归一，块内显式三角遮罩，先前块共享累计统计；不以稀疏注意力省去被模型选中的配对，也不是原 softmax 的线性精确算法。作者的 110M 模型中，4K PG-19 的 sketch perplexity 14.8 对 softmax 12.8；32 张 A100 的同长度训练表 4K 为 3.1 vs FlashAttention 3.5 step/s，16K 为 1.1 vs 0.44（不同长度不直接比较 step 率，质量表亦不是 FlashAttention 的等质快照）。Performer 有作者指出的因果遮罩问题，未作有效 PPL 基线；不采泄漏机制，不从不同配置拼等质加速。精度、并发及部署 SLO 未核披露。Ch22 已讲非负有限特征、局部因果块和多项式特征的精确去冗余；在 Power Attention 后已保存 [PolySketchFormer](../../../../books/part-02-model/22-long-context.md#polysketchformer-kernel-and-feature-error) 独立段，对照换核、特征近似与同核去冗余；保留块内/块间分算、短序列和任务 PPL 反侧，不从训练表外推服务。独立写后通过。

### [HallE-Switch v1](https://arxiv.org/pdf/2310.01779v1)

v1 §2.1 表 1–2、§3.1–3.2、§4 表 7–8。COCO 标签经 RAM 漏检代理分组，GPT-4 制作只用可观察对象与另含推断对象的详述；冻结主要 LLM，用同一输出 embedding 线性偏移的正/负系数控制模式。标签是代理，不是视觉编码器真实可见性的证明；方括号是输出来源提示，不是事实证书。7B、224 分辨率在表 7 中不计标记对象时 CHAIRi 为 17.10，基线 25.30，覆盖 37.60 对 33.58；改变是否计入标记对象会改变结果，不能把两个口径合成同一无幻觉保证。Ch23 对象幻觉已分视觉证据与语言先验，并已验正侧覆盖和误报；只保留**同一读出按训练切换观察或另标推断的输出模式**，作为日报中的代理对照；未证明代理分组可用于可信输出，不另写 Books 或复写 Ch66 的评分分母。需计教师制样、检测、重校准和失败回原图，硬件与生产质量未验证。

### [Benchmarking and Improving Generator-Validator Consistency of Language Models v1](https://arxiv.org/pdf/2310.01846v1)

v1 §2.1–2.3、§4、表 3–5。以正负生成目标或随机化选项构造两臂来排除无条件选 True/固定位置；一致标签不是生成器真的执行了目标，更不等外部正确。用一致双方的响应做过滤式 SFT，未筛自训练为对照。Alpaca-30B 表 3 平均一致性 65.1% → 第 2 轮 93.0%，未筛自训练 63.4%；表 5 的 Plan Arithmetic validator 原 0.970、第 2 轮 0.952，生成质量从第 2 轮 0.625 到第 3 轮 0.475，即使一致性还升。共享自生错误、生成和微调费用及不同评价题型不消失，不能以该表保证 verifier 可靠或跨域增益；未核部署配置。Ch66 已要求固定共享输入、同时变化目标/不相关线索并用独立真值比较，Ch80 区分自反馈与独立验证；局部 SFT 数值不改 owner 论点。

### [L2MAC: Large Language Model Automatic Computer for Unbounded Code Generation v1](https://arxiv.org/pdf/2310.02003v1)

v1 §3.2–3.3、§6 表 2/图 4 与 §7，标题的 Unbounded 是这一版，不等实验已证明无界。外部文件保存中间结果，指令/进度与当前有限上下文分开，逐步检查工作区后才为后续步骤重建上下文。三道系统设计题、每设 10 个随机 seed；Features % 是独立调用同家族 GPT-4 读代码作判定，Tests Passed 是系统自己生成测试的通过**数量**，不等外部验收率。把单次 GPT-4 配相同工具是去掉控制层的对照，不保证累计调用和 token 相同；未证失败恢复、外部副作用或任意规模正确。Ch81 已在相邻 Resume 与 verifier evidence 小节要求计划、workspace revision、独立证据三者分别绑定；不另加工程实现或行动工作流。

### [SIEVE: Multimodal Dataset Pruning Using Image Captioning Models v1](https://arxiv.org/pdf/2310.02110v1)

v1 §3/图 2、§4.1–4.3/表 1–3。先让 BLIP 由同一图产生多个描述，再与原 alt-text 做文本语义匹配、排名筛选，保留的训练对象仍是原图文对；不是 caption 替换标签。DataComp 在同规模内固定相应 128M/1.28B 训练样本预算，38 项均分：中池 SIEVE 34.6、CLIPScore 32.8；大池 SIEVE 52.3 低于 CLIPScore 52.9，融合为 54.6，且融合的大池 retrieval 项 51.1 低于 SIEVE 单方 52.0。保留数和重复采样可不同；不能把改分全归 captioner，也不能把平均分当所有目标域收益。至少需计 caption 生成、文字编码、多样性与相同候选池/训练成本；未核完整硬件、precision 或服务性能。Ch27 现有段讲候选保留和以合成文字**替换**监督，已在 VideoCC 后保存 [SIEVE](../../../../books/part-04-training-system/27-data.md#sieve-caption-as-selection-signal) 独立段：多字幕作弱监督排序，保留原配对、固定候选池与下游预算尺度及大池反侧，不推出真值或生产泛化。独立写后通过；Ch23 仍只拥有 caption 表示和消费。

### [Unveiling the Pitfalls of Knowledge Editing for Large Language Models v1](https://arxiv.org/pdf/2310.02129v1)

v1 §2.2/表 1、§2.3/表 2、§4。把连续更新的反向/组合关系和往返修改分开；完整回退不是“最后重新给旧目标较高概率”，还须看同一多值关系其余真对象。GPT2-XL 与 GPT-J 的 WikiData 案例中，FT/MEND 对其它正确候选的下降较大，ROME/MEMIT 相对低而非免疫。CS 比较新旧文本候选的探测概率，往返 D 为指定对象集合归一后的 JS，不等真实知识消除或无限时不可恢复；原作者讨论的纠错策略也不是已获可靠事务回滚。Ch66 现要求 target、组合编辑与非目标 control 并行验收，Ch80 管修改对象与授权，不为同一取舍建新 owner。未复现；不采用未经核对的全性能或版本保证。

### [Language Models Represent Space and Time v1](https://arxiv.org/pdf/2310.02207v1)

v1 §2.2–2.3、§3、§4.1 表 3、§7。冻结 Llama-2 7/13/70B 的状态读出坐标；以整个地区或时段留出，部分拒绝“探针只学训练地区中心”的替代解释，但 70B 在 NYC 的 proximity error 从 0.262 升至 0.433（随机 0.5），且作者指出某些待测地区只方向对、绝对位置不对。线性重构、激活关联、模型内部是否使用以及可执行 dynamics 不是同一命题；未证真实空间状态、环境转移或控制，未核实现。Ch5 已显式分读出、跨域与因果使用；Ch25 的可执行 world model 机制不由本题录替代。

### [Can Language Models be Instructed to Protect Personal Information? v1](https://arxiv.org/html/2310.02224v1)

仅审 v1 §3.1/3.3、§4 的非对抗防御对照。公开人物问答的模拟策略同时计算应保护组拒答敏感度和控制组作答特异度，另用答案 F1 检查确实能答；harmonic mean 不能取代两个切片。GPT-3.5 在作者非对抗对照下加入自查后，论文报告两类合法控制组答案 F1 仍相对下降 13%/11%；GPT 系列的多轮走势也不能移给 LLaMA-2-7B/70B，后者额外自查会反退。不是私人数据泄露率或生产保障；自查额外生成、身份/标签可信性、外围权限执行与实际 SLO 都须独立验。Ch72 已把模型提议与具有主体、资源和 policy 版本的权威授权对开，Ch66 管错误分类和分母。不能从模拟拒答或头尾区别推出人口学身份、加密保证或资料删除。停止绕过操作内容，不采用 §5 的操作材料。

### [Formalizing Natural Language Intent into Program Specifications via Large Language Models v1](https://arxiv.org/html/2310.01831v1)

v1 §2.1、§3.2 表 1–2、§4。把自然语言意图生成时可执行的后置断言，分别测参考实现的有限输入是否通过、已知偏离规格的备选实现是否被区分。EvalPlus 164 题，GPT-4 在不喂参考代码的 simple prompt 下 Accept@1 为 .77、Accept@10 为 .96（至少一条成立，不是可部署 selector）；较复杂的 prompt 才在缺陷覆盖侧通常更强，断言变容易通过可只是变弱。历史缺陷回测只支持该观察人口，不证明任意规格完整、基准独立或生产正确。须计生成、执行、可信参考、人工审签与重跑，专注防御验证，不采用漏洞操作。Ch81 已分确定不变量与行为评测、要求 verifier 对实际代码和效果绑定；原文例证不改变该决策。

### [MiniGPT-5: Interleaved Vision-and-Language Generation via Generative Vokens v1](https://arxiv.org/html/2310.02239v1)

v1 §3.2–3.3、§4.2 表 1/3/5/6。语言流用特殊标记表示图像生成位置，将这些位置的 hidden 经 mapper 作为冻结 LDM 去噪条件；第一阶段仍用 caption 辅助单对齐，交错适配才去该项，不能称无描述数据训练。MMDialog 多模态相关性 .67 对 Divter .62，但 IS 19.63 低于 20.53；VIST narration S-BERT 略升而 ROUGE-L/Meteor 略退。不将不同视觉输入的基线或感知分数写成对齐完备性；双阶段、双路径 CFG、去噪和视觉编码都计费，未核上线预算及版本兼容。Ch24 已区分显式条件桥和原生多模态双流，要求保持各状态/生成目标的身份和评测，Ch23 负责视觉输入表示；此受限实验支持既有分支而非新范式。

### [CAT-LM: Training Language Models on Aligned Code And Tests v1](https://arxiv.org/pdf/2310.01602v1)

v1 §III/IV 的配对与预训练，§VI–VII 图 6–7、表 II。用语言惯例/路径把被测文件和测试文件拼入同一序列，不保证完整项目依赖，也不是仅拉长输入；2.7B、8192 token 的 Python/Java 模型，适用比较主要在筛过可构建项目、每个上下文采 10 个测试。通过数在若干切片占优不等增加分支覆盖，额外测试设置的边际覆盖弱；Python 最后测试通过数有 CodeGen 反侧，基线之间模型/预算不完全可比。Ch27 现有结构化监督章节已区分代码布局、训练资产和验证义务，Ch81 的测试也必须独立核结果。窄配对方式不作训练默认；未核实生产预算或复现，仅报告。

### [Zero-Shot Continuous Prompt Transfer v1](https://arxiv.org/pdf/2310.01691v1)

v1 §2.2–2.4、§3.2–3.4 表 1–2/图 2–3。用共享词汇锚的 cosine profile，而不是跨模型共享同一行 embedding；目标向量另优化以拟合同一相对坐标。LAMA 41 个关系，正文用长度 5 的连续提示与 8,192 个锚；768 维的 BERT/RoBERTa 互搬准确约 0.11/0.12%，被优化的映射与直接目标调参不是同一监督/搜索成本。共享锚需要匹配词义/词表身份，匹配损失不是任务正确，未验证指令模型通用迁移。Ch74 现有连续搜索仍保留任务 gate，Ch12 的词表扩展处理参数表示而非提示适配；只报告窄分支，不建议改部署流程。

### [Stack Attention v1](https://arxiv.org/pdf/2310.01749v1)

v1 §3.2、§4–5、§6 图 2、§7 表 1。将某些注意力子层替换成可微栈读写，确定式超置与用动态规划边缘化多个非确定栈运行是两种容量/运算，非固定大小 SSM 也不是稠密 Q–K 的等价 kernel。语法实验选十次训练中最佳验证者；非确定栈在若干训练内难题改善，测试超长的两类确定语法仍反退，LSTM 栈也有更好泛化切片。约 10M 语言模型该表 test perplexity 为原版 92.84、超置栈 98.67、非确定栈 88.54；不能从受限语法或小模型外推长自然语言优势，栈/动态规划与回退的资源要实测。重读 Ch17 发现已有可微 LIFO、路径加权读出和状态预算；Ch22 只接续历史容量。撤销原 Ch22 写入提案，保留这组 7 分深审，不新增重复的机制正文。

### [PPT: Token Pruning and Pooling for Efficient Vision Transformers v1](https://arxiv.org/pdf/2310.01812v1)

v1 §3.2–3.4/§4.2 表 3。不同符号分别控制删除（低重要性）及合并（冗余视觉信号），按重要性离散程度选择，非“每层都同时做”。所报 2.5G FLOPs 档 adaptive / 固定规则 / 反置 top-1 为 78.8/78.4/76.5；还需验真正匹配的 kernel、batch 与分类之外的信息保真。Ch23 的 token 粒度与早晚层取舍已涵盖信息损失/执行费，这组 DeiT 分类分数不能支持下游图文 grounding 或流水线 SLO，不增加书稿。

### [Mini-BEHAVIOR v1](https://arxiv.org/pdf/2310.01824v1)

v1 §3–4、§5 图 5。可程序生成物件摆放、符号状态与任务实例，可高速重置，但格点交互并不是接触动力学。PPO 三项原型以 10×10、每 episode 上限 1,000 步、总 1M 步比较；稀疏奖励只有容易任务偶尔成功，另外两项持续为零，定制稠密奖励也没有解决最难任务；这不是新 benchmark 能给训练模型安全性定级。Ch26 已分场景资产版本、训练内拟合、留出与真实闭环，Ch25 仍拥有动力学；作为低成本规划诊断例，不改书。

### [AlignDiff v1](https://arxiv.org/pdf/2310.02054v1)

v1 §4.1–4.4、§5.2–5.5 表 2–4。比较反馈学得属性强度，离线予行为数据重标，再用该条件生成候选轨迹；同一个属性模型还参与选择和打分，不能把其 MAE 视为独立人类偏好。另有三段视频排序（424 人、2,160 排序问卷）和 Walker episode 中的目标切换，两者是不同量尺，环境只验证受控 locomotion；未得到外部真实控制的批准。Ch26 已保留条件输入与控制器分界，Ch24 负责扩散生成；该切片不能确认通用偏好训练优于原稳定 controller，仅报告。仿真、排序、采样及在线动作验收均计费。

### [Dynamic LLM-Agent Network v1](https://arxiv.org/pdf/2310.02170v1)

v1 §3.2–3.3、§4 表 2–3/图 2。以已有响应另让 ranker 决定后续参与者，再用同层答案一致度或上限早停；不同参与者看到共同前轮输出，不满足独立证据条件，借用拜占庭名词没有容错证明。MATH/MMLU 的非零温度用三次中位数，单次 GPT baseline 和多成员组的调用数不同，且 #API 调用不等输入长度、端到端并发延迟或净费用。Ch82 已有参与图与编排联合状态、及[停止采票不保证真假](../../../../books/part-07-agent/82-multi-agent.md#停止采票只保证结果不再改变不保证答案为真)；Ch81 拥有实际执行与提交，不另采用可操作自动化。

### [Ask Again, Then Fail v1](https://arxiv.org/pdf/2310.02174v1)

v1 §2–3、图 2–3、§4 表 5–6。直接发追问或逐级施加不同类型条件，按首答本来正确/错误分别统计后续的保持与修正；两种对话分支的历史和样本分母不能合并。有更多反转不单向意味着更坏，错转正也发生；强制稳住所有初答不是可靠性。ChatGPT、PaLM2-Bison 和 Vicuna-13B 的有限算术/常识等测试是行为压力测量，不能定位内部信念或外推真实人机对话；不提供诱导操作。Ch80 已要求以新增可信证据而非压力措辞决定复核与停机，同时保留旧候选；Ch66 拥有行为测量，现有结论不变。

### [Generalizable Long-Horizon Manipulations with Large Language Models v1](https://arxiv.org/pdf/2310.02264v1)

v1 §III–V 表 II–IV。声明任务前后置条件，再由传统 DMP 在受控运动环境中拟合/执行，不是让语言模型直接掌管关节或安全提交。表 IV 的同演示 LHT2，无条件 35%、环境条件 43.72%、模型条件 32.47%，后者有明确反例；新原语组 7.7%–19.5%，对照多为无法构造（不是 0%）。实物演示不使新原语测试自动有实机统计，不能作为无保护的真实运动控制证据。Ch26 将关系目标、可达性检查和控制器提交分责，Ch79 只拥高层计划；有训练、模拟、实机重测及回退成本，保持现有正文。

### [Time-LLM: Time Series Forecasting by Reprogramming Large Language Models v1](https://arxiv.org/html/2310.01728v1)

v1 §3、§4.4–4.5 表 5–7。时间片经文本原型映射进入冻结 Llama，数据/输入统计与任务前缀提供条件；跨数据集零样本不是训练侧无监督。表 6 在 ETTh1-96 长期预测给出 MSE .362、移除 patch reprogramming 为 .410、移除前缀为 .398，说明这份配置内桥接有信号，不是语言预训练知识的反事实；表 7 的去骨干对照仅给资源表，不能补造对应精度。今日仅用 v1；窗外独立消融不倒灌为同期事实。Ch23 的冻结消费者适配已经分输入映射、提示和目标读出，预测场景未给通用模态迁移保证；不入书。

### [Towards Efficient and Effective Adaptation of Large Language Models for Sequential Recommendation v1](https://arxiv.org/html/2310.01612v1)

v1 Approach/图 2、Experimental Protocol、表 2/6–8。冻结 DistilBERT 等编码器，预取多层 item 表示，独立训练顺序相连的旁路；不是冻结权重但仍须为每份训练样本走骨干内嵌 LoRA 的反传路径。DistilBERT Sci 的 R@10 为 .1059，对 LoRA .1070；v1 训练使用 16-bit，batch 搜索和梯度累积不同，效率表为每 epoch 与驻 GPU 内存，而非从制备到上线总成本。预编码、存储、特征版本刷新与消费者额外延迟未被这些数字消除；不从推荐任务外推通用微调效率。Ch30 已实际描述冻结多层特征缓存与沿深度旁路递推及完整费用，Ch29 保持训练监督职责，故 No Change。

### [Exploring Collaboration Mechanisms for LLM Agents: A Social Psychology View v1](https://arxiv.org/pdf/2310.02124v1)

v1 §2.2–2.3、§3.1 表 2、§4.2。把角色描述和三轮 debate/reflection 的顺序作为两个变量，同一角色组在 MMLU 的两种“两轮 debate”次序报 66.4 与 37.6；比全辩论后接单轮自审的 token 用量也会因任务而变。模型主要是一个 GPT-3.5 系列，样本有限，角色只是文字条件；添加第四成员的多数切片反降。不会据该实验给真人心理定性、赋投票真值或把 token 数直接换算服务费。Ch82 的 participation/sharing 与逐步编排已有这一分责，以及冲突回独立验证的约束；相邻 Ch81 保留提交权。

### [Instance Needs More Care: Rewriting Prompts for Instances Yields Better Zero-Shot Performance v1](https://arxiv.org/pdf/2310.02107v1)

v1 §2.2–2.3、§3.1–3.4 表 1、§4。转写器由好/坏对照及理由示范引导，为题实例写更具体的要求再交任务模型；“零样本”是后者的题任务设置，并非转写器零示范。MATH 的取样切片为 66.000 对任务级转写 57.429%，Analytical Entailment 两者同为 82.857%。换弱转写器可低于直接 CoT，作者列有意图或数字漂移；实例化不能改任务原约束，额外模型调用和核验均计费。Ch74 对组合后的任务合同与生命周期已有约束，Ch75 区分装配；当前材料只报告选型条件，未审攻击子节或攻击复现。

### [Large Language Models Meet Knowledge Graphs to Answer Factoid Questions v1](https://arxiv.org/pdf/2310.02166v1)

v1 §3.2–3.4、§4.2、§5/表 1–2。先由 T5 系列产生候选，再用问题和候选之间的局部实体图帮助重排；仅图结构的 Graphormer 对照未带来同样增益。Mintaka 的最佳 Hits@1 0.32 → 0.38 系使用金标问题实体，交集问题改善，比较类几无变化；不能把候选不全、实体链接或子图构建的线上成本忽略。Ch76 区分查询控制、可回查证据图与实际答案支持，允许用子图重排但不拿预给实体等同端到端命中；Ch75 只负责生成输入。这里是受限诊断而不是新 GraphRAG 所有权。

### [FedBPT v1](https://arxiv.org/html/2310.01467v1)

§§4.2–4.4、5.1–5.3、Fig.2、Tables 1/2/4、App.B：共享冻结的提示投影，客户端用本地前向损失搜索，服务器不是平均本地最优提示或把本地损失当全局真值，而把收到的解和损失作为下一轮搜索的输入。RoBERTa 的 10 客户端 few-shot、默认非 IID 切片，SST-2 相同 500 个可训练参数时 FedAvg-BBT 84.17 对 FedBPT 86.47，FedP-tuning 87.16；随机化本地数据与服务器聚合共同影响，不能归给其中一个细节。RoBERTa/SST-2 的客户端测量 1.8 GB 对 FedP-tuning 6.1 GB，不是网络时钟。正文的 4 KB 算法按可训练向量估算，但 §4.2 和 App.B 的下行另有协方差/搜索步长，上行也含局部损失和搜索相关状态；不采用该估算作实际全量双向流量。客户端所有候选的前向、底座访问和全轮收敛预算仍须核验；没有隐私证明、模型规模不变成本或公网复现。日期见[同期摘录及确版组合](../_sources/daily-20231005/CONTINUATION.md#再续同期主榜摘录与-oai-版本恢复)，没有新 Books 集成请求。

### [Robustifying State-space Models for Long Sequences via Approximate Diagonalization v1](https://arxiv.org/html/2310.01698v1)

[§§3.2–4.2](https://arxiv.org/html/2310.01698v1#S4)区分对单个固定输入近似与系统频响一致近似。S4D/S5 的路线直接丢低秩项；PTD 小扰动 HiPPO 矩阵再对角化并一致换基，分别验虚轴上的传递函数误差与特征向量条件数。[Theorem 3](https://arxiv.org/html/2310.01698v1#S4.SS1)限指定 HiPPO 构造、匹配读出和归一化及小扰动，正文按上界解释，不把打印式读成逐频点等式。[Table 1 与 Fig. 3](https://arxiv.org/html/2310.01698v1#S5.T1)中 LRA 平均 S4D→S4-PTD 为 84.89→86.58，S5→S5-PTD 仅 87.46→87.61，Path-X 98.58→98.52；sCIFAR 在作者选择的频段上改善，但扰动过小或过大都使该消融退步。初始化额外做分解和选择，不证明训练后任意频响、各种噪声、长文本或 serving 提速。[Ch22 实际段](../../../../books/part-02-model/22-long-context.md#ptd-frequency-and-basis-conditioning)只补频响与基变换的双验收和 DPLR／已验初始化回退，未改 scan。

### [Can large language models provide useful feedback on research papers? v1](https://arxiv.org/html/2310.01783v1)

v1 Fig. 2 和 Methods：GPT-4 从解析后的 PDF 取前 6,500 tokens 单次产出反馈，GPT-4 亦提取评审要点和判语义匹配；人工审计分层各抽 400 个自动匹配／不匹配对，不把抽样一致性当完整金标。ICLR 的 GPT-4→个别人审重合为 39.23%，同年洗牌降到 3.91%；控制评论数的人→人重合为 35.25%。口头报告与拒稿组 GPT-4→人分别为 30.63%／47.09%，43.80% 实属拒稿组人→人，摘要口径不沿用。308 位试用者中的 57.4% 报有用或很有用，是使用感受，不是实际修稿增益、评审正确性或可替代人工。生成、匹配及人审都有成本；仅评价反馈协议，不采用任何领域科研用途。Ch66 已区分重合与真值权限。

### [HPCClusterScape v1](https://arxiv.org/html/2310.02120v1)

[§6.2 Fig. 3](https://arxiv.org/html/2310.02120v1#S6.SS2)把同一 64 张 A100 训练作业的调度标识与每卡指标对齐：节点间 DP、节点内 TP，作业级规则触发后，按节点比较 per-GPU 分布，并将双变量离群点回写到相同时间段。该段各节点主卡活跃而其他卡的利用率为零；作者另做 GPU 调试才将负载偏置指向集合通信，告警和聚类本身不证明根因。[§§5–7](https://arxiv.org/html/2310.02120v1#S5)给出采集与应用层聚合路径及三位受访者，但没有检测准确率、部署净收益、采样开销对比或调度通用阈值。Ch67 的分层遥测、rank 身份和定点下钻已承载这条判断。

### [Direct Inversion v1](https://arxiv.org/html/2310.01506v1)

[§4.2 Algorithm 1](https://arxiv.org/html/2310.01506v1#S4.SS2)把每步相对已存反演轨迹的偏差只加回源参考分支，目标分支没有同一加性修正，但耦合编辑仍可读取源参考。免逐图拟合不等于不用反演或两路去噪。[PIE-Bench Table 1](https://arxiv.org/html/2310.01506v1#S5.T1)中固定 P2P／SD 1.4，DDIM→作者方法背景 PSNR 17.87→27.22 dB，而编辑区域 CLIP 相似度 22.44→22.10（按原表刻度）。Table 2 的 P2P 局部测时为作者 28.17 s、Null-Text 148.48 s、Negative-Prompt 18.22 s，不能说对所有方法更快；不跨 PnP 的 SD 1.5 条件或硬件混合结果合并比较。只用普通图像编辑上的保留与修改两种量尺，不把源 latent 轨迹重合写成未编辑像素严格不变、通用最优或时延保证。[Ch24 实际段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#direct-inversion-source-only-correction)只补源参考纠偏与目标采样更新的分责。

### [Exploring Naming Conventions (and Defects) of Pre-trained Deep Learning Models in Hugging Face and Other Model Hubs v1](https://arxiv.org/pdf/2310.01642v1)

[v1 §§7–9、Table 4](https://arxiv.org/pdf/2310.01642v1#page=16)把名称、元数据架构声明和抽象图／层参数特征分开；DARA 的分组只是异常提名，人工核对 149 个开放 Hub 离群项，确认 4 个错标、6 个少标（筛选总体为 8,744），其余不能都算成错误。另四个受管来源的 87 个离群项中未确认该类问题，不能从不同来源的筛选样本推零缺陷或更安全；Table 4 两个相关百分比与分子分母不符，只采计数。聚类不认证模型血缘、训练数据或权重行为；抽象图提取、错误提示与人工核验都有费用。Ch59 已规定名字不担身份，按实际架构和不可变制品验收；仅留防御核对样本，不扩写攻击机制或规则目录。

### [DeepZero v1](https://arxiv.org/pdf/2310.02025v1#page=8)

只取普通图像分类，§3.1 以相同探测数对坐标与随机方向，§4–5 再把有限更新支持、特征重用和并行前向分开。§6.1 Fig. 6 的 270K 参数 ResNet-20/CIFAR-10，作者所测 90%～99% 稀疏档高于对应的稀疏权重一阶组，但不超过图中的稠密一阶参考。Table 1 八层 CNN 同宽 64 的 Align-ada→本方法，准确率 49.9%→64.1%，训练时间 0.48→28.15 小时；Align-ada 不是同算子权限的黑盒基线，结果不能只记质量或拼成等成本。探测、筛支持和并行执行都付费；不外推 LLM 全量预训练或部署性能，不采用其它应用分支。[Ch28](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算)已有查询与更新支持分账，此处只收一项历史对照。

### [Test-Free Fault Localization v1](https://arxiv.org/pdf/2310.01726v1#page=8)

只采用普通软件缺陷的汇总评价。§§3–4 用冻结预训练代码表征加可训练读出，为已给的程序文件输出候选行排序；不要求测试覆盖输入，不等省去预训练和有标签训练，也不说明能找到正确文件。Table 2 同一 Defects4J v1.2.0 395 个样本，CodeGen-16B 读出与有测试信息的 TRANSFER-FL 分别为 Top-1 88/86、Top-5 183/160。预算口径、基线信息与候选并列处理有别；Top-5 不等首选正确，更不等实际修复、可利用性或部署安全。只给人工修复排序的局部证据，无程序片段、复现步骤或安全操作，不改 Books。

## 5. 缺口与下一步

- **本窗终态保留项：** 本节下列原榜、具名版本和机构缺档不支持本窗正面证据、Books 或无遗漏断言。现有证据已按其实际范围处理；只在取得下列原件时定点重开，已验收材料不重审。
- **当前外部缺口：** SRC-ARXIV 尚缺本日 cs.CL/AI/LG/CV/RO 当日正文、cs.DC 余 9 条和注册分类的相关 Replacement。当前 `recent` 大类捕获截在异日，`new` 不同期，Atom 查询返回当前版本，`registered` 不给修订历史。收到含目标日身份/分页的官方列表、同期可验证镜像，或具名版本的独立官方日期依据时，仅重开受影响的分类段和具体事件，不以缺页推零。
- **具名日期或早稿隔离：** [Attention Sorting v1](https://arxiv.org/abs/2310.01427v1)、[PORTIA v1](https://arxiv.org/abs/2310.01432v1)、[Adaptive-Solver v1](https://arxiv.org/abs/2310.01446v1) 与 [STOP v1](https://arxiv.org/abs/2310.02304v1) 仍跨日，STOP 只限防御证据。另隔离 [ToolLLM v2](https://arxiv.org/html/2307.16789v2) 的外域新表（缺当窗 Replacement 或确版公开证据），及 [VENOM v1](https://arxiv.org/html/2310.02065v1#S7) 相对六月制品的结果差额（缺六月可复查结果清单/正文，不能把制品重复当首发）。这些线索不提供正面证据；只在对应原件恢复时重开，不动既有候选日期。
- **机构历史档缺口：** 见[机构切片](../_sources/daily-20231005/CONTINUATION.md#日源机构的本窗切片)中每行已查入口。Research 当日分页、原 2023 主题目录或带日期和正文的原厂单件一旦可取得，只重开该源该窗切片；不据当前首页、晚期里程碑或搜索无命中声称当日无公告。

## 6. 复核

复核者：主对话、Boyle，均非所审批次实际稿作者。

[实际稿复核](../_sources/daily-20231005/CONTINUATION.md#余项与整日报独立结论)与[两项专门回执](../_sources/daily-20231005/CALIBRATION.md)共同覆盖 40 家族，并按主题抽核具名版本、日期与原站切片。六段 Books 依[四处](../_sources/daily-20231005/BOOKS_DELTA.md#四段独立写后复核)及[两处](../_sources/daily-20231005/CONTINUATION.md#ptd-与-direct-inversion-实际写后)实际回读取证，Ch22 无关内容保留。缺档隔离；V3 校验不是语义依据。

结论：通过
