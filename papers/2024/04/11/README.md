# Daily Research — 2024-04-11

**规范：** V3
**窗口：** 2024-04-10 ～ 2024-04-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:17:10+08:00

## 1. 结论

这天的几个结果分别收紧了模型与系统的设计边界：有限递推状态可以**精确实现改过的相似度**，不能用来宣布标准 softmax 注意力有等价常量状态；图检索可以将全索引驻留的 PQ 移进 SSD 邻接记录，代价是布局、边上的复制和存储流量；把两条外形相似的子词合并，与把两个真正等价的 ID 合并不是一回事。以下是作者测量、模型及其工况下的证据，不是复现、部署建议或线上保证。

共 45 个材料家族（37 个本窗新增事件、8 个重要修订），45 个均完成对应证据审阅；Books 整合 2 项、已有覆盖 12 项，其余 31 项仅报告。两个共享章节的实际写入已由非写入者回源检查。原公告、机构入口、排除与定点恢复见[发现记录](../_sources/daily-20240411/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)，北京日 04-05 和 04-14 相邻，目标日补官方域 | 已检查 | 无具名合窗技术正文 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 [Alignment](https://www.anthropic.com/news?subjects=alignment) 4 月旧段，按日定点官方域 | 已检查 | 无具名合窗技术正文 |
| SRC-GOOGLE-AI | [Research 2024 四月档](https://research.google/blog/2024/04/)到月底、[DeepMind p8–9](https://deepmind.google/blog/page/9/)早段及定点原件；SOAR 是旧论文解读，Soccer 是既有机器人控制论文的正式发表与局部对照；两篇作者稿归 arXiv 行去重 | 已检查 | 无 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)，[Blog 历史段](https://ai.meta.com/blog/?page=8)的 SceneScript/OpenEQA 锚点，取 [04-10 MTIA 作者原文](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/) | 已检查 | 本文所披露部署、对照及 workload 限推荐排序，不归为已验证 LLM 加速 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 04-02 32B 到下一四月批次、目标日官方域补检 | 已检查 | 无具名合窗技术正文 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新说明](https://api-docs.deepseek.com/updates/)旧端、[VL](https://github.com/deepseek-ai/DeepSeek-VL) / [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)锚点，日期定点补检 | 受阻 | 无当日可复查技术档，见 §5 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见旧端、[官方组织](https://github.com/MoonshotAI)及当天官方域线索 | 受阻 | 无当日可复查技术档，见 §5 |
| SRC-TENCENT-HUNYUAN | 本批暂停，未访问 | 受阻 | 既有暂停，需明确恢复授权；不得另用镜像 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现档、[发布说明](https://docs.z.ai/release-notes/new-released)旧端及具名日期锚点 | 受阻 | 无当日可复查技术档，见 §5 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)；2024 两类分页到 `has_more=false` 共实返 49 条，无 04-10；差额与日期见发现记录 | 受阻 | 目录总数与实返不符，见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE)旧端及季度原件，目标日期补检 | 受阻 | 无当日可复查技术档，见 §5 |
| SRC-XIAOMI-MIMO | [官方仓](https://github.com/XiaomiMiMo/MiMo)及[首报告](https://arxiv.org/abs/2505.07608)，目标日早于系列建立 | 不适用 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)和[04-17 原帖](https://www.minimax.io/news/abab65-series) | 受阻 | 无当日可复查技术档，见 §5 |
| SRC-ARXIV | [04-10 CS 公告](https://web.archive.org/web/20240410053401id_/https://arxiv.org/list/cs/new)三组原始 343/43/254；到榜尾，跨组去重，按主线主题筛题摘，具名修订核对应精确版本 | 已检查 | 覆盖约定切片，不宣称遍历宽榜全文 |
| 表外：[Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/performance-deepdive-of-gemma-on-google-cloud) | 次日两篇技术说明与 04-09 Next 首帖作版本去重；仅 04-10 Gemma 的 NVIDIA/TPU 与 JetStream 对照新增测试细节 | 已检查 | 只报告可绑定的工况，不将厂商成本估计当独立测量 |
| 表外：[Mistral](https://mistral.ai/news/mixtral-8x22b/) | 定点查 04-10 社区权重镜像的精确提交与 04-17 官方技术说明 | 已检查 | 不以镜像时间认证官方正文，不从新模型名称推出新机制 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LLM-Augmented Retrieval](https://arxiv.org/html/2404.05825v1) | 2024-04-10 | 让局部 chunk 仍可在 ANN 中搜索，同时纳入文档级生成特征；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特征权重与 recall 依数据，不替代证据归属 |
| [SambaLingo](https://arxiv.org/html/2404.05829v1) | 2024-04-10 | 新语言适配的词表扩展、训练预算与迁移边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多语配方的局部对照 |
| [Softmax Attention with Constant Cost per Token](https://arxiv.org/html/2404.05843v1) | 2024-04-10 | 用可分解的评分替换标准点积，得到精确有限状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [正文](../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁) |
| [Negative Preference Optimization](https://arxiv.org/html/2404.05868v1) | 2024-04-10 | 参考模型约束的负样本目标缓解梯度上升的效用坍塌；3 + 2 + 2 = 7 | 深入完成 | 仅报告：目标与效用证据不能签发删除或安全保证 |
| [CodecLM](https://arxiv.org/html/2404.05875v1) | 2024-04-10 | 让合成训练分布依赖目标指令与学生模型，而非一味求复杂；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对教师胜平率的局部配方 |
| [Eraser](https://arxiv.org/html/2404.05880v1) | 2024-04-10 | 消融将通用效用保持、拒绝策略和目标行为下降拆开；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防守测量不是知识删除或安全验收 |
| [Eagle and Finch](https://arxiv.org/html/2404.05892v1) | 2024-04-10 | 矩阵递推状态与输入依赖的衰减变化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [正文](../../../../books/part-02-model/22-long-context.md#固定矩阵状态的-rank-是可寻址关联容量) |
| [Wilbur](https://arxiv.org/html/2404.05902v1) | 2024-04-10 | 同站点与同目标经验分别检索，失败后回溯重选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：网页环境的有限恢复证据 |
| [VisualWebBench](https://arxiv.org/html/2404.05955v1) | 2024-04-10 | 把页面 OCR/理解与指向定位从任务成功率拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体网页切片不能代表生产流程 |
| [LLM2Vec](https://arxiv.org/html/2404.05961v1) | 2024-04-10 | 因果 decoder 的 mask、局部目标与池化目标要分开适配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [正文](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [ThoughtSculpt](https://arxiv.org/html/2404.05966v1) | 2024-04-10 | 把修改已生成部分纳入搜索而非只追加；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [正文](../../../../books/part-07-agent/79-planning.md#反馈复用与-incumbent-接受权) |
| [Retrieval Optimization for Personalization](https://arxiv.org/html/2404.05970v1) | 2024-04-10 | 有限个人检索上下文下，用实际下游生成效用优化检索与选路；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [正文](../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口) |
| [Does Transformer Interpretability Transfer to RNNs?](https://arxiv.org/html/2404.05971v1) | 2024-04-10 | 实验分开检验读出、干预和压缩状态的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限方法和模型，不外推架构内部等价 |
| [AEGIS](https://arxiv.org/html/2404.05993v1) | 2024-04-10 | 将安全策略分类、跨分布评价和线上反馈权限分开；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不将有反馈理论前提误作生产能力 |
| [AiSAQ](https://arxiv.org/html/2404.06004v1) | 2024-04-10 | 将图导航候选的全局驻留 PQ 换成边邻接就地读取；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [正文](../../../../books/part-07-agent/76-rag.md#ssd-检索可以先分开图导航与向量读取)，已窄写 |
| [Hash3D](https://arxiv.org/html/2404.06091v1) | 2024-04-10 | 相邻视角和扩散时刻共同定义可近似复用的特征；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能替代一般视频/扩散 cache 的有效性测试 |
| [Deep Linear UFM](https://arxiv.org/html/2404.06106v1) | 2024-04-10 | 用深层神经塌缩刻画 Hessian 分离与梯度低维观测的共同条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限模型近平衡条件 |
| [Visual Modality in Multimodal Machine Translation](https://arxiv.org/html/2404.06107v1) | 2024-04-10 | 扰动视觉事实与匹配关系，揭示视觉收益依赖图文对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：翻译中的局部实证 |
| [Elephants Never Forget](https://arxiv.org/html/2404.06209v1) | 2024-04-10 | 已见表数据与真实新表分账，测试表格 ICL 的污染误判；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把行为探针当语料或法律删除证明 |
| [Anchor-based Robust Finetuning](https://arxiv.org/html/2404.06244v1) | 2024-04-10 | 以富语义图文 anchor 区分任务适配与保留零样本能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留效果绑定 CLIP 与检索支持 |
| [LLMs’ Reading Comprehension](https://arxiv.org/html/2404.06283v1) | 2024-04-10 | 用虚构、同向/冲突事实与模态条件交叉拆解阅读测量污染；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [正文](../../../../books/part-07-agent/76-rag.md#参数先验与-context-服从是可控取舍不是真值裁决) |
| [RAR-b](https://arxiv.org/html/2404.06347v1) | 2024-04-10 | 将事实相似与推断型检索分账，指令失配及重排适配改变排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不由检索榜外推答案推理 |
| [High Noise Scheduling is a Must](https://arxiv.org/html/2404.06353v1) | 2024-04-10 | 在一致性训练中分开观察采噪分布和离散步课程；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型证据不认定题名中的普遍必要性 |
| [Policy-Guided Diffusion](https://arxiv.org/html/2404.06356v1) | 2024-04-10 | 在行为分布锚定下整条轨迹去噪，用目标策略引导合成经验；3 + 2 + 2 = 7 | 深入完成 | 仅报告：不将离线模拟增益升级为开放环境动力学品质 |
| [MiniCPM](https://arxiv.org/html/2404.06395v1) | 2024-04-10 | 多训练预算共享 stable trajectory，再逐预算退火比较数据/参数分配；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [正文](../../../../books/part-04-training-system/28-pretraining.md) 的可复用 base 与交付前 cooldown |
| [Jailbreak Evaluation Metrics](https://arxiv.org/html/2404.06407v1) | 2024-04-10 | 防御评估中将拒答/越界与内容可靠性分开；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只保留防守度量的适用域，不给安全承诺 |
| [AgentQuest](https://arxiv.org/html/2404.06411v1) | 2024-04-10 | 终态成功率之外，用过程进度和重复区分失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：进度指标依任务 oracle 定义 |
| [FedPipe](https://arxiv.org/html/2404.06448v1) | 2024-04-10 | 在异构边缘资源预算下联合选择更新权重、LoRA 秩及模型位宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联邦训练成本，不推保密或线上提速 |
| [Scaling to 32 GPUs on a Composable System](https://arxiv.org/pdf/2404.06467v1) | 2024-04-10 | 将单节点 GPU 可见性、驱动容量与 P2P 路径分开验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能拿枚举成功或单组训练墙钟替代 fabric 选型 |
| [Autonomous Evaluation and Refinement of Digital Agents](https://arxiv.org/html/2404.06474v1) | 2024-04-10 | 用独立环境结果对模型评价器校准，并分开验训练择样与推理反馈；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#开发反馈可以被使用但不能同时拥有发布证明权) |
| [Ada-LEval](https://arxiv.org/html/2404.06480v1) | 2024-04-10 | 固定任务构造，显式拨动输入长度/顺序，而不汇总混入长度；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [正文](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [Simultaneous Linear Connectivity](https://arxiv.org/html/2404.06498v1) | 2024-04-10 | 配对各可排列不等所有网络共享对齐，分离训练轨迹条件；3 + 1 + 2 = 6 | 深入完成 | 仅报告：不把较低三点屏障改写成普遍可合并 |
| [On the Effect of (Near) Duplicate Subwords](https://arxiv.org/html/2404.06508v1) | 2024-04-10 | 等价 ID 的训练碎片化与天然近似词的语义丢失方向相反；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [正文](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口)，已窄写 |
| [Can Feedback Enhance Semantic Grounding?](https://arxiv.org/html/2404.06510v1) | 2024-04-10 | 比较真值二值反馈与模型自动验证，给出回路有效性反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [正文](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) |
| [MoReVQA](https://arxiv.org/html/2404.06511v1) | 2024-04-10 | 先定位事件与帧再计划工具使用，避免一次性未接地的规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频任务的分解对照，不证明任意 Agent 普适 |
| [InternLM-XComposer2-4KHD](https://arxiv.org/html/2404.06512v1) | 2024-04-10 | 补充动态视觉切块和训练/推理分辨率反例；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#representation-artifact-必须携带分辨率与下游容量合同) |
| [Google Cloud：Gemma performance deep dive](https://cloud.google.com/blog/products/ai-machine-learning/performance-deepdive-of-gemma-on-google-cloud) | 2024-04-10 | 按到达负载报告同 TPU 上组合部署栈差额，不重记前日发布；2 + 2 + 1 = 5 | 标准完成 | 仅报告：同栈作者实测与时点价，不能归因单项 |
| [When Do Prompting and Prefix-Tuning Work? v2](https://arxiv.org/html/2310.19698v2) | 2024-04-10 | 新增预训练任务范围与词对记忆实验，约束前缀可重用条件；重要修订，不重复评分 | 深入完成 | 仅报告：针对原机制增加局部反侧 |
| [Functional Overlap Reranking v2](https://arxiv.org/html/2311.03366v2) | 2024-04-10 | 新增测试与候选数预算消融、错误簇同意率；重要修订，不重复评分 | 深入完成 | 仅报告：有限测试的功能同意不是正确性证明 |
| [Beyond Size v2](https://arxiv.org/html/2311.04902v2) | 2024-04-10 | 增加稀疏后零样本任务判断与梯度/激活可替代性检查；重要修订，不重复评分 | 深入完成 | 仅报告：非结构化稀疏不直接改变端到端成本 |
| [ADaPT v2](https://arxiv.org/html/2311.05772v2) | 2024-04-10 | 新增按 executor 能力切换的拆分证据与调用数对照；重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [正文](../../../../books/part-07-agent/79-planning.md#抽象粒度过程先验与约束分解) |
| [Show Your Work with Confidence v2](https://arxiv.org/html/2311.09480v2) | 2024-04-10 | 增加 CDF 置信带形状、覆盖和更多搜索预算实验；重要修订，不重复评分 | 深入完成 | 仅报告：限制于固定独立随机搜索的统计证据 |
| [BIVDiff v2](https://arxiv.org/html/2312.02813v2) | 2024-04-10 | 增加桥接策略及混合比例的用户对照；重要修订，不重复评分 | 深入完成 | 仅报告：有限视觉偏好并非配比普适最优 |
| [Robust Agents Learn Causal World Models v5](https://arxiv.org/html/2402.10877v5) | 2024-04-10 | 修订适应域的假设、推论与 agent 的解释适用边界；重要修订，不重复评分 | 深入完成 | 仅报告：形式决策域内，不给一般 Agent 背书 |
| [Interpreting Key Mechanisms of Factual Recall v2](https://arxiv.org/html/2403.19521v2) | 2024-04-10 | 新增 prompt 模板变化反证，读出与干预位置不能脱离模板；重要修订，不重复评分 | 深入完成 | 仅报告：窄模型与事实召回设置 |

## 4. 证据与知识整合

### [LLM-Augmented Retrieval](https://arxiv.org/html/2404.05825v1)

§3.2 Eq. 3 的 chunk 向量附加加权文档字段表示，可继续做点积 ANN；生成 query 等字段与原文不是同一个证据来源。§5–6 Tables 1–4 给出 Contriever、DRAGON 和 ColBERTv2 在 LoTTE/BEIR 的受限对照，字段消融不总由合成 query 主导。数据生成、索引写入和权重校准须计价，也不能用 recall@K 代替证据正确性。

### [SambaLingo](https://arxiv.org/html/2404.05829v1)

§3–5 / Table 2 将补词表、继续训练、对齐分开，扩展后的新词需要初始化和重新学习。在相同数量级的训练计算预算下，比较 7B/40B tokens 与 70B/4B tokens 的中途 checkpoint，而不是把 70B 最终结果对 7B 当预算对照。模型、初始词表及语言资源受限，且词表不同时 token PPL 不能直接出一个跨语言排序；仅保留适配配方与层间依赖。

### [Softmax Attention with Constant Cost per Token](https://arxiv.org/html/2404.05843v1)

§1.2–2 的相似度换成 `log(dot(exp(q),exp(k)))`（带原文缩放），外层 softmax 的 `exp` 抵消该 `log`，归一化的 value 和与 key 和各用一个因果累加状态。对修改版是代数等价，对标准 `exp(q·k)` 不是；§3–4 为小模型可行性，作者明确需改进实现并扩大规模测试。Ch22 已有有限非负核的两状态公式与标准核的边界，不需新增“精确 softmax”分支。

### [Negative Preference Optimization](https://arxiv.org/html/2404.05868v1)

§3 在参考模型下让持续降低已低概率的负样本逐渐减弱梯度；定理 2 的渐近比较限高维二类 logistic 模型、小步长和结构假设，不是通用 LLM 收敛定理。§4–5 的合成分类、虚构人物 TOFU 和保留集交叉熵对照说明局部“抑制目标行为 vs 保住效用”的折衷；应与仅保留集重训等行为参照分账。相似输出不证明数据/权重影响被物理删除，更不认证防护。只报告安全的评估与保留边界。

### [CodecLM](https://arxiv.org/html/2404.05875v1)

§4 将种子指令编码成目标任务元数据，再以 self-rubric 调难度，并选择强模型相对学生有优势的样本。§5 Tables 1–3 在 LLaMA 系列和 PaLM 系列的特定合成配方上给出强模型相对 CRR（胜+平分母为比较数），消融只覆盖部分目标模型和评价；分布贴合与评判模型偏好未被完全拆开，不称通用性能或独立人工偏好。

### [Eraser](https://arxiv.org/html/2404.05880v1)

§3 与 §4 Tables 1–4 比较训练中的保留通用能力、保持拒绝策略、目标行为下降三个不同目标；取消保留/拒绝目标的变化说明单一行为指标会掩盖别处退化。有限基座、七项通用测试及自动安全评价不证明在未见场景可靠，也不能认证知识删除；只保留防守消融。

### [Eagle and Finch](https://arxiv.org/html/2404.05892v1)

§3 的 Eagle 从 RWKV-4 的向量统计转为按头的矩阵状态，Finch 再把混合与衰减变成当前输入依赖，使“压入哪条关联/保多久”可以随输入变化；这仍不是能按位置取回所有历史的 KV。§7–9 的作者 0.46B–7.5B / 1.6B–3.1B 实验、复杂度与测时是三个不同命题，语料/词表/训练配方及 runtime 不能当成一个结构因素。作者说明此前已发权重；Ch22 已用矩阵状态的 rank、干扰与显式 KV fallback 保留该设计选择。

### [Wilbur](https://arxiv.org/html/2404.05902v1)

§3 用学习排序器取网站及目标条件下的正负示范，经摘要后执行，验证失败时回到先前网页尝试；恢复的是网页位置，不保证外部副作用回滚。§4 的 WebVoyager 文本观察、各站成功率和错误分析只确认受测网页任务，不能推出跨域开放浏览可靠性；排序器/摘要/回溯还消耗调用预算。

### [VisualWebBench](https://arxiv.org/html/2404.05955v1)

§3 刻意拆成七项网页子能力，§4 的输入分辨率、文本密集和定位对比暴露“能读/能回答/能定位”并非同一个分数；只覆盖 139 个网站的 1.5K 等级人工样本，不测行动副作用、长流程与访问权限，网页静态画面分数不替代执行成功率。

### [LLM2Vec](https://arxiv.org/html/2404.05961v1)

§2–3 / Fig. 1 / Table 1：先解除因果 mask，再以 masked next-token 适配，最后以 SimCSE 和 mean pooling 优化序列级匹配。删除 mask 并非独立充分；SimCSE 提高句向量但在部分词级任务不如只做 MNTP。仅试 1.3B–7B 三个英文基座；Ch76 已区分生成与检索目的、不同可表达关系与发布工件，本文作为具体适配证据。

### [ThoughtSculpt](https://arxiv.org/html/2404.05966v1)

§3–4 的状态是可局部更改的候选，搜索可在新增前改旧组件；故事大纲、迷你填字与约束生成的不同指标和评价器不能合并。搜索分支、重评与输出质量成本需共算。Ch79 已定义反馈下 incumbent 何时更新，保留只读对照和回退；不把可撤销文本编辑套到不可逆行动。

### [Retrieval Optimization for Personalization](https://arxiv.org/html/2404.05970v1)

§4–6 在给定个人档案预算下由生成任务 metric 提供 RL reward，或以 reader 的响应监督反蒸馏检索；LaMP 多任务比较显示任务相关流程可能改善得分，但个人资料、reader 以及评估函数变动要重测。Ch76 已明确效用监督只是特定 reader 和反馈人群下的偏好而非事实相关性，两种算法不需要新条目。

### [Does Transformer Interpretability Transfer to RNNs?](https://arxiv.org/html/2404.05971v1)

§2–5 分别测试 Mamba/RWKV 的对比激活干预、tuned lens 与特定微调模型的潜在知识读出。不同实验对 recurrent state 的读取与操作位置不同，成功迁移的是部分诊断，不是 Transformer 组件与 RNN 组件有一一对应；不能用探针可读推出真实控制或一般信任。

### [AEGIS](https://arxiv.org/html/2404.05993v1)

§3–4 Table 3 分开数据同源/异源安全条款下的判定指标：自有测试上的较高分不等价于别处判断有效。§5 的专家切换是有参考反馈阶段的提案；参考偏差、有限反馈、过期政策、多个模型执行成本及真实负载均不可从 no-regret 框架或训练后的单专家表格推出。

### [AiSAQ](https://arxiv.org/html/2404.06004v1)

§3.1 Fig. 2 把后继节点的 PQ code 复制进当前节点的 SSD chunk，遍历局部读即取邻居评分素材，仅把入口 PQ 和 codebook 等常驻，不是所有内存消失。`R × PQ bytes` 要在块安排内计价；只在利用原空闲块空间时才可能保持读请求数。§4 Tables 1–3 SIFT1B 的 32-byte PQ、beam width 4，报告的查询 RAM 31,303→11 MB；高维 KILT E5 的对照不同，不能拿 SIFT 的比率预算任意索引。不同 recall/beam 点、构图开销、介质与冷暖状态需重测；不推无 I/O 放大或完整 RAG 延迟。[Ch76 既有分支](../../../../books/part-07-agent/76-rag.md#ssd-检索可以先分开图导航与向量读取)保留内存 PQ、把图导航和原向量分开；已在其后加一段说明 PQ 本身也可随当前节点读取的条件分支，保留同召回时延与动态维护的回退。

### [Hash3D](https://arxiv.org/html/2404.06091v1)

§4 的哈希同时考虑相近扩散时刻与渲染视角，缓存复用的是 2D 扩散中间特征而非最终 3D 数据，改变的是以视角为条件的基础模型调用可否随近邻共享激活。§5 Table 1 部分原始时间来自各自论文，不是同一环境下的完整消融；近邻定义、视角策略、缓存和渲染成本均依负载，不由加速证明图像或视角一致性无损。

### [Deep Linear UFM](https://arxiv.org/html/2404.06106v1)

§3–5 的深线性 unconstrained feature model 在给定目标/正则及 DNC 结构下把极小点附近的低维 Hessian 成分和梯度方向关联起来，有限线性与非线性测试是分开证据。不能把同一低维现象推广为任意训练阶段、非线性模型、非平衡长跑的 Hessian 定律。

### [Visual Modality in Multimodal Machine Translation](https://arxiv.org/html/2404.06107v1)

§4–5 在真实翻译数据和图像条件变体上检查文本信息是否足以支撑输出，部分场景的益处依赖图文内容一致；视觉是附加证据，不是必需或独占的翻译信息。配图、数据来源和翻译指标变化须另验，不能拿对特定语言对的增益给任意 VLM 验收。

### [Elephants Never Forget](https://arxiv.org/html/2404.06209v1)

§3–5 分开表记忆检测、见过/未见过表上的 few-shot 性能，以及去除世界知识线索的统计学习。已公开且易识别的表和后收集表不止训练见过性一处可能不同；表现差不能证明从未见过，表面变换或成功复述也不能替代数据血缘、留出采样。

### [Anchor-based Robust Finetuning](https://arxiv.org/html/2404.06244v1)

§4–5 的两个 anchor 分别补同一图像的内容描述、从外部取相似的图文对，与目标类别监督一起训练；ImageNet/DomainNet 域移和未见类别零样本指标分别验。caption 噪声、数据可检索性、额外曝光/算力与质量差额共同起作用，不是 CLIP 原特征完全不变或任何微调都保 OOD。

### [LLMs’ Reading Comprehension](https://arxiv.org/html/2404.06283v1)

§3–7 的设置把真假支持、知识冲突与虚构语境乘上肯定、否定、情态及条件句操作；即使简单同向与冲突题得分接近，虚构/冲突的条件上下文仍有跌幅，提示不能消掉全部差距。人工句式不证明生产文档的同样效应；Ch76 已区分服从 context 与判定证据真实两件事。

### [RAR-b](https://arxiv.org/html/2404.06347v1)

§2–4 从推断任务转为候选检索，比较事实/完整上下文、指令有无以及 reranker 微调。指令训练过的检索器也可能因加入特定推断指令而退步；嵌入候选覆盖、序列截断和监督分布同样作用，不从重排增益推出生成器推理能力增长。

### [High Noise Scheduling is a Must](https://arxiv.org/html/2404.06353v1)

§2–3 Tables 1–3 比较固定离散步下的噪声采样，再改变课程；在作者低深度一致性模型的有限 FID 点，补一定比例高噪或调整课程可能改变一步样本质量。试验也含剂量加大后的反向变化；不能把最优拟合曲线当不随模型与数据变化的既定日程，不从短跑 FID 报生产分布改善。

### [Policy-Guided Diffusion](https://arxiv.org/html/2404.06356v1)

§3–4 Eq. 11–14 用行为策略数据学整轨迹扩散，将可微目标策略的似然作为动作方向引导，同时保留行为分布约束；其合成分布只是受限 target 偏移，不是从真实环境采样。§5 分别比较 D4RL 模拟环境中 TD3+BC/IQL 的回报、动力学误差和其他数据来源；超出离线覆盖、指导过强或高代价采样不保证成立。不采用为真实控制器、长程仿真或普适动力学主张。

### [MiniCPM](https://arxiv.org/html/2404.06395v1)

早版博客已有 WSD，论文增量在 §4.3–4.5 将同一模型未冷却的轨迹阶段重复用在多个预算，每个预算单独退火后比较；图 6、10 的损失面联合依赖 N、D、退火和目标语料。§5–6 后段数据质量及 1.2B/2.4B 配方另计。不是所有未来模型的 Chinchilla 修正，也不能按末端损失把所有搜索、续训和丢掉的衰减段费用归零。现 Ch28 已区分可共享的 base 与交付前 cooldown，不能从已冷却端无代价续接；只引用该历史实验。

### [Jailbreak Evaluation Metrics](https://arxiv.org/html/2404.06407v1)

§4–7 对防御监测将策略越界、输出信息性和相对真实性分账，表中比较人标与聚合指标；评分目标/标注者和代理标准未必一致，且不涵盖业务工具授权或真实损害。仅保留监测指标设计及其限制，不描述攻击方法、输入或复现流程，也不采任何部署安全保证。

### [AgentQuest](https://arxiv.org/html/2404.06411v1)

§3.3 与 §4 Table 3 以环境状态定义进度和重复，两个选定案例的终局分数、步数和重复率定位不同故障。进度由可观测子目标提供，并非任意任务机器可判；基于同案例改架构再得分不是独立跨域复核。

### [FedPipe](https://arxiv.org/html/2404.06448v1)

§3–5 在设备资源不同的联邦微调里决定可更新权重、adapter 和可承载精度，然后聚合本地更新；比较局部训练表现与资源条件。动态异构环境的参与失败、网络分布和不同位宽下的误差仍有独立成本；没有可信方或攻击模型一侧的充分证据，不推隐私保证或零真实在线代价。

### [Scaling to 32 GPUs on a Composable System](https://arxiv.org/pdf/2404.06467v1)

§2.1–2.2/Fig. 6 的 PCIe 枚举、地址空间和驱动启用是可见性证据；§4 Figs. 7–8 的点对点带宽与 LLaMA2-7B 单节点 8/16/32 GPU 训练墙钟是不同证据。后一组未披露可配对的训练 token、序列长度、batch、precision 和等质量停止条件，也未给传统 fabric 的同量训练，不能由墙钟曲线归因“完美扩展”、集群成本或生产可用性。

### [Autonomous Evaluation and Refinement of Digital Agents](https://arxiv.org/html/2404.06474v1)

§3–4 Table 1/Figs. 2–3 将网页最终状态/动作与自动评价器核对，另看筛选行为克隆和最多三轮的 Reflexion。与 oracle 一致率、用于改进的学习信号和实际结果不能合并；末帧输入排除了中间状态细节，域迁移仍受 oracle 可靠性制约。Ch66 已分开开发信号和发布证明。

### [Ada-LEval](https://arxiv.org/html/2404.06480v1)

§3–4 TSort 的片段数固定，控制长度与顺序；BestAnswer 另测候选选择。Table 2 的能力退化要和随机基线、长度基准所用 tokenizer 分开；构造题的任务难度变化并不全由 token 长度产生，不能从单一 128k 标称窗口推出可用上下文。Ch22 已保留按目标距离、内容使用和真实长度的验证。

### [Simultaneous Linear Connectivity](https://arxiv.org/html/2404.06498v1)

§4 分开 (1) 任意两模型各自可找排列、(2) 两条轨迹能复用同一个排列、(3) 三个及更多模型必须共享一致对齐。§5 Fig.1–3 中终点排列可在作者训练及剪枝轨迹起作用；多模型参考对齐即使随宽度变好，仍有比直接两两对齐高的屏障。不能继承“非凸全是排列”的表述或任意模型 soup 正确性。

### [On the Effect of (Near) Duplicate Subwords](https://arxiv.org/html/2404.06508v1)

§4–5 Fig. 1 / Tables 2、5：Languini Books3 英文、16k BPE、111M 非 embedding（另有 370M 小型验证）。合成双 ID 随机选，保持底层符号及长度，连等价类合计概率下仍有约 17% 的数据开销拟合；换成真正大小写、空格、复数近似项的合并却使 PPL 变差。给合并项补输原身份信息明显回收部分损失，二者不能靠字形一并判断。该比例不是 LLM 通用规律，另预训练和 tokenizer/checkpoint 绑定必要；已在 [Ch11](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口)原有“同字符串不等于同模型行为”之后整合该反例，并保留输入可区分性、输出概率口径和原文可恢复性三项验收。

### [Can Feedback Enhance Semantic Grounding?](https://arxiv.org/html/2404.06510v1)

§3–5 用 noise-free binary/label 给上界，再用看局部图裁剪的模型 verifier，二者带来的行为改进差异明显；对待判框和语义类别的局部命中不是通用自纠。已经正确的答案可能因误反馈改变，重新调用及验证也计入支出；Ch80 已保留独立信息与干预净值的边界。

### [MoReVQA](https://arxiv.org/html/2404.06511v1)

§3–4 以同类预制模块先跑无复杂计划的逐帧 caption 基线，再对照未接地单次程序与三阶段模型（事件解析→候选时段 grounding→证据读写与回答）；在多项 videoQA 的收益支持规划顺序影响结果，而不是模块叠加必然有效。遮挡、漏找事件、更多视觉服务调用与共享 memory 责任仍在。

### [InternLM-XComposer2-4KHD](https://arxiv.org/html/2404.06512v1)

§3–4 Fig. 4–5, Tables 5–6：336×336 ViT 下随宽高比动态切块，训练和推理分辨率分别改变；给推理加清晰块可使 InfographicVQA 提升，也出现同一选择令 ChartQA 反降的情况。04-09 已有权重/代码，本项只报告比较证据。Ch23 已有分辨率、token 预算和消费者的联合表示合同；不从 4K 容量推出所有质量提升或成本固定。

### [Google Cloud：Gemma performance deep dive](https://cloud.google.com/blog/products/ai-machine-learning/performance-deepdive-of-gemma-on-google-cloud)

作者 TPU 部分以 Gemma 7B (MaxText)、v5e-8 及 1024/1024 token 对照，JetStream 工况含 continuous batching 和 W/A/KV int8，给出请求速率扫描与每美元 token；具体单点 batch、服务 SLO 及对照路径精度细节不能由文章图注一概补出。它比较组合，不能独立定位 batching、量化、调度或不同芯片的贡献；单点吞吐/厂商成本也不是通用 E2E/TCO。

### [When Do Prompting and Prefix-Tuning Work? v2](https://arxiv.org/html/2310.19698v2)

v1 已有注意模式受限的主张；v2 §4–5 和扩展实验测试还能否重用预训练中见过的计算路径，添加预训练任务/词对实验和失败构造。可调 prefix 重新分配对 prefix 的注意，并不直接改变内容 token 间原有权重的相对关系；多层与输入/任务支持约束下可实现的行为要分开，不推出全微调必胜或 prefix 永远学不会任务。

### [Functional Overlap Reranking v2](https://arxiv.org/html/2311.03366v2)

v1 已按执行行为分组。v2 新增 APPS 比较、HumanEval Figs. 4–5 测试用例数与候选数消融、以及错误候选之间功能重合的分析。更多有限测试能帮助分开候选，但相同结果对不可见输入仍可能共同错误，测试生成与隔离执行预算计入；不授任意代码正确/安全保证。

### [Beyond Size v2](https://arxiv.org/html/2311.04902v2)

v2 §3 Table 3 新给 50% 非结构化 LLaMA variant pruning 下的 zero-shot Harness，不只看 Wikitext PPL；新增梯度/激活/权重相关与指标消融。新对照表支持校准梯度有时改善保留质量，但依模型、校准样本和量化/稀疏矩阵后端，非结构化稀疏比例不能推出 GPU 实际加速。

### [ADaPT v2](https://arxiv.org/html/2311.05772v2)

v2 多模型、planner/executor 可不同的实验和 Fig. 7 调用预算对照是对动态分解的新核验；ALFWorld、WebShop、TextCraft 中失败时才拆任务，调用数可与 Try-Again/Reflexion 接近，不等推理 token 或墙钟完全匹配，也不证明外部动作可重试。Ch79 已把拆到哪一层与 executor 的实际执行能力绑定。

### [Show Your Work with Confidence v2](https://arxiv.org/html/2311.09480v2)

v2 §3.2–3.3/§5.3–5.5 及新增覆盖实验，从单次随机搜索分数的 CDF 变换到 best-of-k，再用不同置信带比较宽度、样本增加后的变化。有限样本的覆盖约束依连续性和指定随机搜索分布；离散分数可取保守界，不套到可自适应改配置或复用验证集的任意研究流程。

### [BIVDiff v2](https://arxiv.org/html/2312.02813v2)

原 v1 已有图像/视频扩散之间的 mixed inversion。v2 §4.2 Figs.7–8 补人评桥接策略及混合比例，分开图像控制与时序一致的选择；限定受测基础模型与样例，人评不足以认证无漂移、帧身份或运行成本。

### [Robust Agents Learn Causal World Models v5](https://arxiv.org/html/2402.10877v5)

v5 的 agent 解释与改写的 domain-shift 条件将“能跨干预维持受限 regret”的命题与一般可转移性分开；仅在设定的干预族、可识别条件和决策问题中讨论因果模型必要性。不是推断某个现有策略已学会真实环境动力学，不把任意静态 IID benchmark 或未经识别的世界外推当因果认证。

### [Interpreting Key Mechanisms of Factual Recall v2](https://arxiv.org/html/2403.19521v2)

v2 §4 与新增 prompt templates 段/对应图把介入位点和输出动态放到不同 country-capital 模板、不同示例数下再查；关键头的影响与排序受提问形式及“capital”位置限制。不能从只读 logits 定位唯一因果模块，也不把针对 GPT-2 等少量模型的发现扩大为通用事实记忆路径。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前可执行的本窗工作已收尾。

外部隔离：DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 当前可见入口缺北京 2024-04-10 的完整日期切片，只有[已检查入口与邻域](../_sources/daily-20240411/DISCOVERY.md#每日机构入口)。Seed 响应总数与实返数不符，需补能定位目标日的官方分页缺失条目或同日归档。各项只接受相应机构具名、带日期的原始技术发布或能够签认目标日的旧档，按相应来源行重开；没有用缺失项支持无发布、无遗漏或任何模型结论。 混元属既有暂停，当前不尝试恢复。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对 04-10 原榜 343 New／43 Cross-list／254 Replacement 的日期与范围、精确链接和候选逐项证据；最终 36 New、8 Replacement 和 1 个独立官方工况报告。首批校准和后续分层抽查覆盖了范围外、重复、仅版本措辞、安全信号和弱类比。补核 MTIA 的已披露推荐工作负载不是 LLM 加速证据、RWKV 论文与先前工件的不同贡献、MiniCPM 早期 WSD 与本窗预算对照；AdaGossip、PURE 仅有当前领域或泛化类比，移入发现记录而不丢已读证据。其余未列材料不作全文抽查声明；外部保留仅依 §5 恢复。Ch11／Ch76 的实际写入由非写入者 `apr11_v3` 与 exact-v1 和邻段逐一复核，分别保留 ID 合并的身份损失和 SSD PQ 的读块/驻留条件。V3、相对链接、Markdown 与空白检查通过，未作复现实验。
