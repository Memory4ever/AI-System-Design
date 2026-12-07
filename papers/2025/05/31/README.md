# Daily Research — 2025-05-31

**规范：** V3
**窗口：** 2025-05-30 ～ 2025-05-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T16:12:30+08:00

## 1. 结论

这一天的两项实验提醒我们把**优化时的目标**与**部署时的验收对象**分开：训练时增加未来 token 监督，可以改变主头质量，却未必留下可用的起草头；预先压缩共同上下文能少读 KV，但必须同时检验复用收益、检索反例和行为变化。视觉再读取也有不同成本：Argus 比较重新编码与复用已提取的区域特征，前者在小目标切片表现更好，后者在其他切片占优。小米当日的多模态技术报告与纯文本 RL checkpoint 是不同材料家族，纯文本卡上的平均分不单独识别扩大 RL 窗口的效果。

41 个具名家族完成定版本审阅与整日独立验收，其中 Quartet 是同家族的重要修订、不重复评分。后续发现的作者早稿使 FlashFormer 首次公开归属需单独隔离，不计入上述家族。DINGO 补入 Ch24 的块内约束边界，已通过实际写后复核。原始公告、机构入口与归属判据见[当日证据记录](../_sources/daily-20250531/RESEARCH.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)；[官方 RSS](https://openai.com/news/rss.xml) 在 06-01 与 05-29 的相邻条目之间无本日；另查模型发布日志与官网具名主题 | 已检查 | 只覆盖 RSS、日志和定点查阅，不推原始所有目录无材料 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 05-29～06-01 官方域名的模型、Agent 与可靠性查询 | 受阻 | 无具名正命中；当前目录未给 05-30 日级分页 |
| SRC-GOOGLE-AI | [DeepMind 新闻](https://deepmind.google/blog/) 与 [Google Research Publications](https://research.google/pubs/) 2025 年条目入口及 05-30 主题查询 | 受阻 | 当前目录不构成日级历史快照；用户已停查的独立原件与同身份替代不进入后续 |
| SRC-META-AI | [Meta Blog 第 4 页](https://ai.meta.com/blog/?page=4)，结合 05-29～06-01 官方域名查询 | 受阻 | 原始目录非该日完整快照；FAIR 原子模型线索属本项目暂缓的科学应用 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 2025 年 5 月历史尾段与 05-30 窗定点查询 | 已检查 | 实际可见日期未命中；只针对该入口主题切片 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/updates/#date-2025-05-28) 的 05-28 与 08-21 相邻条目和官方发布页 | 已检查 | [R1-0528](https://api-docs.deepseek.com/news/news250528/) 标 05-28，非当日新发布 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 日期相邻项 05-06 → 07-11；[MoonshotAI](https://github.com/MoonshotAI) 05-30 主题检索 | 已检查 | 指定切片未发现具名同日机制材料 |
| SRC-TENCENT-HUNYUAN | 用户明确停查该来源与替代入口 | 受阻 | 不请求、不绕查，不支持覆盖断言 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首入口及 [发布说明](https://docs.z.ai/release-notes/new-released) 日期限定检索 | 受阻 | 当前 Research 渲染未恢复同日切片，定向索引无具名同日结果 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 首屏与当日模型、Agent、训练检索 | 受阻 | 当前首屏不覆盖旧日分页；检索不是日级完整目录 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/) 与 [项目仓库](https://github.com/PaddlePaddle/ERNIE) 的当日语言／MoE／训练主题查询 | 受阻 | 官网历史切片未恢复；当前项目索引不证该日完整性 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/)、[MiMo-VL 初始技术稿](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf)、[MiMo-7B-RL-0530 模型卡](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530) | 已检查 | 本窗两个家族；区分固定 PDF、检查点与较晚 arXiv 文章 |
| SRC-MINIMAX | [英文新闻](https://www.minimax.io/news)、[中文博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 GitHub 主题检索 | 受阻 | 未恢复 05-30 原始目录，无具名同日技术结果 |
| SRC-ARXIV | [官方 cs/new 日榜原页快照](https://web.archive.org/web/20250530184228id_/https://arxiv.org/list/cs/new)，本页 New/Cross/Replacement 为 639/54/493；按 ROADMAP 主题筛选与定点回查明确修订信号，见[停止位置](../_sources/daily-20250531/RESEARCH.md#arxiv日期与停止位置) | 已检查 | 不是宽榜全量逐项审阅；FlashFormer 首稿日期保留项及停查身份见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Quartet: Native FP4 Training Can Be Optimal for Large Language Models — v2](https://arxiv.org/html/2505.14669v2) | 2025-05-30 | 重要修订新增计算构成、整 Prefill、PTQ 对照和训练硬件披露；不重复评分 | 深入完成 | 仅报告：新增可核性能与比较条件，不是训练机制改变或端到端训练提速 |
| [Pre-Training Curriculum for Multi-Token Prediction in Language Models](https://arxiv.org/html/2505.22757v1) | 2025-05-30 | 调整启用未来头的训练顺序，拆出主头质量与起草可用性的不同取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [未来 token 辅助目标](../../../../books/part-04-training-system/28-pretraining.md#future-token-辅助目标改变的是学习路径不只是标签数量) |
| [Mustafar: Promoting Unstructured Sparsity for KV Cache Pruning in LLM Inference](https://arxiv.org/html/2505.22913v1) | 2025-05-30 | 把 KV 条目内部的非结构化剪除与 bitmap/稀疏读联验，区分等 batch 与更高可容纳 batch；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [KV cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的质量／压缩布局／实际后端分账 |
| [Revisiting Multi-Agent Debate as Test-Time Scaling](https://arxiv.org/html/2505.22960v1) | 2025-05-30 | 对照单 Agent 并行与连续细化，测量合作在何种条件下有帮助或反退；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [多 Agent](../../../../books/part-07-agent/82-multi-agent.md) 的独立采样、错误相关与协作条件 |
| [Toward Memory-Aided World Models: Benchmarking via Spatial Consistency](https://arxiv.org/html/2505.22976v1) | 2025-05-30 | 将路径返回的后半段单独打分，揭示局部画质不能验收长期空间一致性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [World Models](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 区分视觉保真、持久状态与 action 后果 |
| [SCORPIO: Serving the Right Requests at the Right Time for Heterogeneous SLOs in LLM Inference](https://arxiv.org/html/2505.23022v1) | 2025-05-30 | 在期望长度和硬件耗时估算下，将首 token admission 与输出 credit 调度拆开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [SLO-aware Admission](../../../../books/part-05-inference-system/56-inference-scheduling.md#slo-aware-admission) 区分两阶段预算、达标人口与轻载回退 |
| [DINGO: Constrained Inference for Diffusion LLMs](https://arxiv.org/html/2505.23061v1) | 2025-05-30 | 对并行带 mask 块做正则可延拓边界的 DP，而非将逐 token 合法性当块最优；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 并行提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同样的步数仍有学习误差与因式化误差两本账)；标记 `SF-2025-ARXIV-2505-23061` |
| [KVzip: Query-Agnostic KV Cache Compression with Context Reconstruction](https://arxiv.org/html/2505.23416v1) | 2025-05-30 | 用上下文重构对未见问题的共享 KV 预先评分，改变单次付费与多次复用的边界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [缓存效用与重构评分](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从昂贵-oracle-到-learned-eviction-policy) |
| [One Trajectory, One Token: Grounded Video Tokenization via Panoptic Sub-object Trajectory](https://arxiv.org/html/2505.23617v1) | 2025-05-30 | 以对象子轨迹替代固定时空 patch 的 token 单位，测得跟踪开销导致的长短视频转折；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [多模态表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的时空身份、对象跟踪前处理与完整预算分离 |
| [Securing AI Agents with Information-Flow Control](https://arxiv.org/html/2505.23643v1) | 2025-05-30 | 为 Agent 提案与授权拆分：以不透明变量减少模型观察，用标签约束工具效果；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [安全](../../../../books/part-06-ai-infrastructure/72-security.md) 的可信 store、opaque handle 及 effect-time mediation |
| [MiMo-VL Technical Report：GitHub 首次技术稿](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf) | 2025-05-30 | 单一策略按任务类型路由到规则或模型奖励，混训仍未消除推理／定位目标干扰；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [GRPO](../../../../books/part-04-training-system/33-grpo.md) 的组内相对信号、多 reward 与标量化验收边界 |
| [MiMo-7B-RL-0530：同日文本检查点发布](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530/blob/1c580f28e94561d9634b30d4c002284bf7d0671a/README.md) | 2025-05-30 | 同规模文本推理资产披露更长 RL 训练窗口及检查点评估；2 + 1 + 2 = 5 | 深入完成 | 仅报告：新资产与其评价可核，不足以归因于单项配方变更 |
| [RAGRouter](https://arxiv.org/html/2505.23052v1) | 2025-05-30 | 检索到的证据改变各备选模型相对答题能力，路由状态不能只有 query；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 retriever、模型集合及离线门槛。 |
| [MemAscend](https://arxiv.org/html/2505.23254v1) | 2025-05-30 | 追踪 SSD offload 的主机碎片及 pinned 临时驻留，不只算目标 tensor 大小；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 offload 实现的内存瓶颈。 |
| [Communication Topologies in LLM-based Multi-Agent Systems](https://arxiv.org/html/2505.23352v1) | 2025-05-30 | 区分稀疏图抑制错误扩散与阻断有用信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有控制的错误/正确消息切片，不设通用稀疏率。 |
| [Segment Policy Optimization](https://arxiv.org/html/2505.23564v1) | 2025-05-30 | 在整轨迹和逐 token 之间用段端价值差归因，分别处理短链与长树的补采成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch33 的段级信用之外是一种 MC 估计配方。 |
| [MAPLE](https://arxiv.org/html/2505.23596v1) | 2025-05-30 | GUI 流程记录观察、动作与转移预/后条件，遇到未发生的转移可触发恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开放应用状态不可由屏幕完整识别。 |
| [Characterizing the Expressivity of Transformer Language Models](https://arxiv.org/html/2505.23623v1) | 2025-05-30 | 固定精度、严格未来 mask 和无位置表示下精确定位软注意力的形式能力，而不只给上界；2 + 1 + 3 = 6 | 标准完成 | 仅报告：不把形式模型假设写成实际 checkpoint 上界。 |
| [ToolHaystack](https://arxiv.org/html/2505.23662v1) | 2025-05-30 | 将当前工具能力与跨轮查找、参数更新及缺上下文分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可控合成干扰不等线上权限和成功率。 |
| [ViGoRL](https://arxiv.org/html/2505.23678v1) | 2025-05-30 | 在推理步骤声明区域，允许付费再观测；把原图定位和裁剪反馈拆开对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：坐标命中和视觉因果、后续执行分别验。 |
| [Permissioned LLMs](https://arxiv.org/html/2505.22860v1) | 2025-05-30 | 拆分响应是否能区分受限语料、是否损害合法任务以及运行时授权；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御评估不是访问控制或隐私证明。 |
| [Generalization Across VLM Understanding and Generation](https://arxiv.org/html/2505.23043v1) | 2025-05-30 | 改变输入与输出视觉空间的对齐来测混训迁移，而不只比两个模型平均分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视觉表示和配比的结论。 |
| [Alignment Data Map](https://arxiv.org/html/2505.23114v1) | 2025-05-30 | 用生成参考答案与独立 embedding 相似度构造同题多回答均值和分散度，检验偏好采样与标注复查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖参考生成器、相似度代理和数据分布。 |
| [Ghidorah](https://arxiv.org/html/2505.23219v1) | 2025-05-30 | 显式把草稿、验证中的不同算子分给端侧异构核，再对接受长度联合调参；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共享存储的端侧方案，不迁移到离散显存或生产并发。 |
| [Sentinel](https://arxiv.org/html/2505.23277v1) | 2025-05-30 | 以小代理的 attention 特征训练句子选择头，不让大 reader 逐句生成判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：早版代理/reader 与 LongBench 证据。 |
| [MathArena](https://arxiv.org/html/2505.23281v1) | 2025-05-30 | 用比赛公开与固定待测模型的先后约束划分污染风险，另评证明而不只看终答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本版公开研究正文与明确的比赛评比流程，不重计旧榜单。 |
| [VideoReasonBench](https://arxiv.org/html/2505.23359v1) | 2025-05-30 | 显露内部状态的时间与操作序列可独立变化，区分视觉读出、状态推断、未来预测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：程序生成视频验证契约。 |
| [UniRL](https://arxiv.org/html/2505.23380v1) | 2025-05-30 | 让生成图像和理解反馈互相提供训练信号，单列 end-to-end 和分别训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭环自训练仍依赖题目与奖励质量。 |
| [Qwen Look Again](https://arxiv.org/html/2505.23558v1) | 2025-05-30 | 让反思重读视觉表示，而非延长纯文本，并单独测重复视觉代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：注意力读数和特定数据不足以认证因果。 |
| [Satori-SWE](https://arxiv.org/html/2505.23604v1) | 2025-05-30 | 在后续修订阶段复用既有候选，把随机重采的花费与训练期可学的改进能力分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定任务与历史测试下的质量/预算权衡。 |
| [Continuous Chain of Thought](https://arxiv.org/html/2505.23648v1) | 2025-05-30 | 同一向量携带多个离散轨迹的混合，区分表征维度和独立采样次数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：构造性任务和小模型对照，不认证一般 CoT 分枝。 |
| [Learning Compositional Functions from Easy-to-Hard Data](https://arxiv.org/html/2505.23683v1) | 2025-05-30 | 形式反例区分函数可表示与只从困难样本可学习，另给简单任务混合作为替代；2 + 1 + 3 = 6 | 标准完成 | 仅报告：指定排列族、模型和优化条件。 |
| [HiDream-I1 技术报告 v1](https://arxiv.org/html/2505.22705v1) | 2025-05-30 | 用双流分别编码、单流融合与稀疏 expert 执行构成 DiT，另以蒸馏减少采样步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：技术披露不重复四月权重发布，不把总结果归给某一个组件。 |
| [Argus: Vision-Centric Reasoning with Grounded Chain-of-Thought](https://arxiv.org/html/2505.23766v1) | 2025-05-30 | 在已有区域定位上比较重编码和已提取特征复用，显示视觉细节、编码器能力与重复计算的不同取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四种再读取方式的局部对照不确立跨模型的选取规则。 |
| [Muddit: Liberating Generation Beyond Text-to-Image with a Unified Discrete Diffusion Model](https://arxiv.org/html/2505.23606v1) | 2025-05-30 | 在离散扩散多模态模型内，将联合图文预测损失与纯文字损失对照，区分图像生成收益和理解侧回退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：该主干与数据的目标干预，不为通用联合架构背书。 |
| [Training Language Models to Generate Quality Code with Program Analysis Feedback](https://arxiv.org/html/2505.22704v1) | 2025-05-30 | 将防御侧程序质量判定与功能执行测试作为分开的训练信号，比较不同质量判定器对联合通过率的作用；2 + 2 + 2 = 6 | 深入完成 | 仅报告：公开语言与任务的评估边界；程序分析反馈不认证发布安全。 |
| [Infi-MMR](https://arxiv.org/html/2505.23091v1) | 2025-05-30 | 分开初期纯文本与多模态 RL、同起点有无 caption 的继续训练，说明输入监督取舍可能反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测小型 VLM 的课程和评测切片，不改通用顺序。 |
| [RoboTransfer](https://arxiv.org/html/2505.23171v1) | 2025-05-30 | 用跨视角一致的几何/外观条件补机器人数据，并按实机外观变化切片检验真实与合成比例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定双臂操作任务、平台和数据比例，不替实机验收。 |
| [Diversity-Aware Policy Optimization](https://arxiv.org/html/2505.23433v1) | 2025-05-30 | 在已验正例上而非所有 rollout 加熵正则项，显式检验哪些轨迹获得探索压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学验证器和熵权重下的局部对照。 |
| [Socratic-PRMBench](https://arxiv.org/html/2505.23474v1) | 2025-05-30 | 将首个错误检测的滞后与过早误阻、正确／错误步识别分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控构造数据能提示停止规则的验收需求，未验线上策略。 |
| [PCPO](https://arxiv.org/html/2505.23540v1) | 2025-05-30 | 控制 DPO 优化项比较偏好对选择，再固定构造对照优化项效应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：推理标注与区分度代理，不作逻辑有效性保证。 |

## 4. 证据与知识整合

### [Quartet: Native FP4 Training Can Be Optimal for Large Language Models — v2](https://arxiv.org/html/2505.14669v2)

本版修订由历史列表 #1041 的精确 `v2` 链接与 [v1](https://arxiv.org/html/2505.14669v1) 同家族定点比较；§A.3–A.6 新增的口径不能回投 v1。Fig. 5 是三种 Llama-7B 线性层形状在 batch 64、长度 512 的算子构成；Fig. 6 的 1.41× 是单 RTX 5090 上 7B、序列 256、batch 128 的 MXFP4 相对 FP8 **推理 Prefill**。训练是另一个硬件及成本口径：使用 8×H100 的实验环境、总约 6,000 GPU-hour，不把局部 speedup 算成端到端训练。C4 表 7 的 PPL 16.40／18.19／17.77（BF16／修改后的 QuaRot MXFP4 PTQ／Quartet），PTQ 用 128 个同源校准样本；它不是不同任务质量和全部训练方法的等预算对照。新增的是版本证据范围，不改书稿底层职责，也不采投产 SLO 或生产原生训练速度。

### [Pre-Training Curriculum for Multi-Token Prediction in Language Models](https://arxiv.org/html/2505.22757v1)

精确 v1 §§2.2–3.4、Fig. 2–3、Table 1：同一共享 backbone 上随训练阶段增加（forward）或移除（reverse）活跃预测头。1.3B/3B Llama 类模型主要在 MiniPile 训练，比较 subword/byte、线性/Transformer 头及纯 NTP/固定 MTP；subword 的动态课程未胜纯 NTP 主头基线，byte 的 reverse 在部分非知识任务可追平或超出。512 个 MiniPile 补全、batch 8 的 greedy 自投机只比较 forward 次数；forward 接近固定 MTP，reverse 的 subword 额外头几乎不被接受，byte 仅有小收益。此为协议内成本代理，不是墙钟、并发 SLO 或等计算训练结论。Ch28 已明确并行未来标签改变学习路径而不等推理加速，Ch48 已要求实际接受率与 draft/verify 全成本；此次方向对照只作为小模型条件下的例证，不引入普遍课程配方。

### [Mustafar: Promoting Unstructured Sparsity for KV Cache Pruning in LLM Inference](https://arxiv.org/html/2505.22913v1)

精确 v1 §§2–4，Tables 1–4 与 Fig. 7：并非移除整条 token，而是在 K／V 向量内部按每 token 的幅度剪元素，用 bitmap 从 global memory 取压缩表示，再按 tile 恢复供计算。LongBench 的 Key-only 对照与同时剪 K/V 的设定不可混称一个等稀疏比较。RTX 6000 Ada 性能样本含 Llama-3-8B-Instruct 的 4,096 入／4,096 出；2.23× 推进到 batch 8 后对比能容纳的较小 dense batch，等 batch 最高为 1.89×，batch 1 反而变慢。完整精度及其他 benchmark 的性能配置未据此补齐。Ch45 的有损状态、物理布局和 kernel 开销已经是不同验收对象；不将 payload 稀疏率当作节省字节比例或低负载净收益。

### [Revisiting Multi-Agent Debate as Test-Time Scaling](https://arxiv.org/html/2505.22960v1)

精确 v1 §§2–5、Discussion 与 Limitations：比较独立单 Agent 重复采样、自我细化与基础按轮辩论，分别观察任务困难度、模型能力和组员差异。数学上自一致采样通常是强对照；弱模型做难题时合作才较有机会，多模型异构本身不保证增益。安全实验只作为**防御回归提醒**：共享细化并不等于安全过滤，部分设置表现更差，替代意见的收益也依赖所测配置。不复述测试载荷、提示或攻击执行。各方法共享轮次／样本的对比维度，但输入/输出 token、成本、独立评判与真实环境均不能视作已等效。Ch82 的协作条件、独立采样与错误相关已覆盖决策原则；本实验不产生新信任边界或安全保证。

### [Toward Memory-Aided World Models: Benchmarking via Spatial Consistency](https://arxiv.org/html/2505.22976v1)

精确 v1 §§4–6，Fig. 3 与 Table 1：LoopNav 用已知动作的 A→B 段提供历史，单独验 B→A 返回；更长回路则落在最后一次返回段。六类 Minecraft 村庄中每导航档抽 18 条，比较 Oasis/Mineworld/DIAMOND/NWM，其中有的使用持出协议训练，有的直接用现有 checkpoint，不是同数据训练归因。FVD、LPIPS、SSIM 及肉眼检查发现长 rollout 的崩坏，但未隔离某一记忆结构的收益，难度也不是严格单调。只把返回轨迹当测试设计：它有已知重访，不等状态识别或真实环境闭环验证；Ch25 已要求行动条件、时间跨度与持久状态分别验收。

### [SCORPIO: Serving the Right Requests at the Right Time for Heterogeneous SLOs in LLM Inference](https://arxiv.org/html/2505.23022v1)

精确 v1 §§3–4、Fig. 4、Table 1 与附录的低 QPS 反侧：首 token guard 按期限与预测可行性重排/拒绝，输出 guard 给不同 TPOT 的请求按 credit 动态组批；不把预测窗口当 SLA 证明。ShareGPT 与 LMSYS-Chat-1M 注入六类合成 TTFT／TPOT，单 A100 80GB 的 Llama-3.1 8B 和四卡 TP 的 Gemma-2 27B 是不同资源/阈值；作者标 FP16/BF16。高负载比分母已趋近零的基线可以出现很大比率，低 QPS 反有调度损失。Ch56 已要求在同人口保留拒绝／未完成项，用 TTFT 和平均 TPOT 分别验，平均 TPOT 不替连续 token 间隔；没有生产开放流量保证。

### [DINGO: Constrained Inference for Diffusion LLMs](https://arxiv.org/html/2505.23061v1)

精确 v1 §§3–5、Eq. 2、Prop. 4.1–4.2、Limitations：将 regex 转成 tokenizer 对应的有限状态自动机；mask 代表存在可达的后继状态，只在当前打分下具正支持、仍可扩展的可行路径中，以 DP 对**一次去噪给出的块内各位置边际乘积**做最大化。正向证据是该搜索与合法可延拓性；abstract 的 “distribution-preserving” 不能替从条件联合分布正确随机取样，也不跨半自回归多个块授全局最优。GSM-Symbolic 的符号等价与 parse 分开；固定 128 输出、8 块、64 去噪步，两张 RTX A5000，LLaDA-8B-I 的功能准确比无约束高 13 个百分点、比贪心高 5 点，仍不是全语义正确或任意语法。独立写前对照判定 Ch24 拥有 masked/block factorization 与提交；实际新增一段，连接块内共同可满足性与已有边际因式化边界。Ch51 的 serving 接口不动，也未核任何 SGLang 实现。实际段落已落盘、自读，并通过同一独立读者写后检查。

### [KVzip: Query-Agnostic KV Cache Compression with Context Reconstruction](https://arxiv.org/html/2505.23416v1)

精确 v1 §§3–4、Fig. 8–12、§4.3 Table 1：对单一上下文用 teacher-forced 重构的最大 cross-attention 给各 K/V 对评分，在实际问题到来前留原条目子集，评估跨多个问题共享，而非按某一问题裁缓存。A100、Llama 3.1 8B、FP16、124K 上下文 Fig. 8 是**逐层 attention**及 KV 内存，20% 预算约 0.17 对 0.39 ms、3.3 对 16.3 GB，不是整 Decode；一次重构评分约为初始 prefill 计算的两倍。其他质量结果是单 A100 80GB、BF16、greedy、Qwen 2.5/Llama/Gemma 等，30% 附近仍有 Retr.Prefix-Suffix 反退。隐私相关单例中压缩后拒答行为改变，不表示总体权限绕过率；必要的是防御侧把压缩／缓存配置纳入回归。Ch45 已有未知查询的可见性、重构打分成本与完整 KV 回退，不将重构代理提升成未来任何查询的充分性证书。

### [One Trajectory, One Token: Grounded Video Tokenization via Panoptic Sub-object Trajectory](https://arxiv.org/html/2505.23617v1)

精确 v1 §§3–4、Tables 1–4、Fig. 6：关键帧先分割，SAM2 在子片段传播再跨片合并，子对象的轨迹成为 token；时间、身份和未跟踪背景的质量依赖这些前置步骤。用与 ViT3D 的视频检索、动作及 VideoLLM QA 对照，Fig. 6 ActivityNet 计轨迹生成后仅超过 64 帧才比对照更快，不能从 encoder FLOPs 外推全链。训练可以摊销已缓存轨迹，在线仍要付跟踪费用，且语义 identity 不等真实物体 identity。Ch23 已有单元的时空／来源身份与预算边界；不把具体 64 帧设为通用阈值。

### [Securing AI Agents with Information-Flow Control](https://arxiv.org/html/2505.23643v1)

精确 v1 §§4–5、§7.1–7.3：Fides 以标签标记数据与上下文，让 planner 持引用，允许受约束调用在受控情况下读取；工具侧另验操作及数据流，模型理解引用不直接取得授权。AgentDojo 四个模拟域、以 GPT-4o 为主，字段标签及政策由作者设置，论文没有获得通用环境中所有字段／嵌套数据的标签；隐去内容与阻断域都影响任务可用性。只保留防御设计结论，不复述攻击步骤／载荷或把覆盖到所测测试说成零泄漏。Ch72 的读取侧 store/opaque handle、显式解引用权限和过度保护损失已覆盖此责任分离。

### [MiMo-VL Technical Report：GitHub 首次技术稿](https://raw.githubusercontent.com/XiaomiMiMo/MiMo-VL/7280a2d029ce99fbbb50607d661dbf06c690e7b4/MiMo-VL-Technical-Report.pdf)

固定 GitHub 首稿 §§2.3、3.3、4.1、5.1–5.3。MiMo-7B 语言基座接原分辨率 ViT 与 MLP projector；逐步从 projector warmup 与模态对齐走向全参训练、32K 长上下文，并在后阶段同时提高推理数据比例。MORL 把规则／模型奖励放在同一 rollout 训练接口，按任务路由到适合的评估器；作者采用一批 rollout 后一次更新的 on-policy GRPO 变体，每题组内标准化。将各奖励压进 `[0,1]` 仍没有消除推理与视觉定位／计数的干扰；作者观察到长度趋势相反，但原因未隔离。报告中图像为 greedy、最大生成 32,768，视频采样 2 FPS/最多 256 帧，文本使用温度 0.6、top-p 0.95；不同口径不合并，Stage 4 也非单因素消融。Ch33 已区分组内相对权责、不同 reward 量纲和独立分项回归。本稿支持该设计在该家族的取舍，不引入统一标量或同训必有净收益的叙述。

### [MiMo-7B-RL-0530：同日文本检查点发布](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL-0530/blob/1c580f28e94561d9634b30d4c002284bf7d0671a/README.md)

固定模型卡 Updates 和[作者同日固定 README](https://github.com/XiaomiMiMo/MiMo/blob/6416c1715d7685f27388c5af040eed5e7b5b1908/README.md)均披露 RL 训练窗口由 32K 扩至 48K。作者表的旧 RL 与新 checkpoint 在 AIME 2024 为 68.2→80.1、AIME 2025 为 55.4→70.2（均 pass@1，作者按 32 次重复取平均）。这是两个检查点而非单变量实验；不能外推 48K 单独效果、与任意闭源模型同设置比较或生产推理加速。训练硬件与完整各配置 rollout 预算 Not Disclosed。HF 同日两次权重上传是同家族发布记录；早期 MiMo 文本技术论文和 MiMo-VL 均不并入这一事件。

### [RAGRouter](https://arxiv.org/html/2505.23052v1)

§4.1–4.3 把检索文档及 query–文档交互与候选模型使用证据的表征共同送入决策，训练对照有无 RAG 时的相对答题效果。表 2 在该组任务与检索设定中，平均准确率超过不看检索的 GraphRouter 和最强的所测固定单模型；表 4 拆分 cross encoder 与对比学习，表 3/Fig. 4 给分差阈值下的质量—等待取舍。不同 retriever、证据错误率和模型池会改变选择，检索、判分与路由 overhead 均须计费，不能用离线准确率批准生产 SLO。

### [MemAscend](https://arxiv.org/html/2505.23254v1)

III–IV 比较单一大小的 pinned pool 与按不同层参数需求组织的 buffer，并结合渐进 pinned 分配、合并 overflow 检查和直接设备 I/O。V-A 对 fp16 Qwen2.5-7B 测得参数 buffer pool 从固定 9.14 GiB 降至约 2.46 GiB，不是主机总峰值；VI 的 ZeRO-Infinity 对照在所测上下文长度也观察到较低主机峰值，但多个变化同时生效，不等 GPU 峰值或单因素归因。梯度和临时检查张量寿命不同，不推广到任意 SSD、文件系统、训练配方或端到端加速。

### [Communication Topologies in LLM-based Multi-Agent Systems](https://arxiv.org/html/2505.23352v1)

§3 在固定 Agent 设置查看正确及错误信息传播，Fig. 2 中稀疏图较能抑制错误扩散，较密图更容易传播有用信息，中间稀疏度在该任务切片取得较高准确率。§4 分别建模两个目标再学习混合边；§5 另比较任务准确率与 token/cost，不把少连边省费等同有用信息可到达。所测问答和代码切片不支持通用最优稀疏度、独立失败假设或更强生产防御。

### [Segment Policy Optimization](https://arxiv.org/html/2505.23564v1)

§4 以同一策略在两个段端状态续采估计价值差，段内 token 共享该优势。§5 短链独立补采，§6 长链共享树分支，降低一部分重复 rollout，却依赖样本量、树形和段长度。§7 的 GSM8K、MATH500、AIME24 与概率掩码消融不支持任意等 token/等墙钟优于 GRPO，也不能把价值差当段级真实因果信用。Ch33 已区分 credit 粒度与保留全轨迹奖励。

### [MAPLE](https://arxiv.org/html/2505.23596v1)

精确 v1 §3 将执行前后的屏幕条件及可见转移写入有限状态记录。验证不合时，恢复选择可以参考历史而非只重新描述当前帧。§4 的 Mobile-Eval-E、SPA-Bench 按所测流程评估成功及恢复，并对条件/组件做消融；屏幕相同不保证后台状态或副作用相同，未授权跨应用重试或实际操作的安全性。

### [Characterizing the Expressivity of Transformer Language Models](https://arxiv.org/html/2505.23623v1)

§§3–4 的充分与必要方向绑定固定精度、严格只看更早位置、软注意力和无位置编码；语言识别落在仅有过去模态的 LTL 片段。§5 对语言模型而非识别单列命题，§6 用形式语言的长度外推定性检验边界。该条件结论不能映射到 RoPE、非严格 mask 或任意精度模型，也不由有限的训练对照说明学习一定成功。

### [ToolHaystack](https://arxiv.org/html/2505.23662v1)

§§3–5 分别构造旧参数到达较远位置、用户后来更新、以及所需值从未给出三种测试。§6.3 与标准多轮工具基准对照，§6.4 另查看证据距离，错误分析区分工具名和参数错取；避免只用短任务成功率预测长程表现。合成对话、工具定义和一次判断的成功不替权限、执行、副作用与真实业务过程验收。

### [ViGoRL](https://arxiv.org/html/2505.23678v1)

§4 用特定区域监督预热，在 RL 中训练显式区域附着；多轮版本使模型能对提议坐标再观察裁剪。§5.1–5.2 以受测空间、视觉搜索及 UI grounding 比较无定位的普通 RL、定位及带视觉反馈的版本。定位外显让仓促提交前多一道检查机会，但一处合理框不是内部因果解释；区域坐标、裁剪图、模型动作及实际环境回执需各自验。

### [Permissioned LLMs](https://arxiv.org/html/2505.22860v1)

§§2–4 分开定义授权目标、响应可见差别和授权域的任务效用，实证是被限制的 PEFT 条件及两类审计代理。§5 的单域与多域切片不能给任意查询的不可区分性证明；有域外输出也可能是模型先验，不应仅用代理分类数替授权事件及效果验收。Ch72 的硬授权边界保持不变，不记录攻击实作或可操作复现。

### [Generalization Across VLM Understanding and Generation](https://arxiv.org/html/2505.23043v1)

§4.1 的控制改变视觉输入空间，同时保持其变换可逆，观察只理解模型和联合训练模型的区别；§4.3 比较视觉适配器与语言基座的变化，§4.4 另给 LLaVA 个例。测到迁移依赖对齐及所测数据，不证明单一 embedding 或统一架构对所有任务必要。

### [Alignment Data Map](https://arxiv.org/html/2505.23114v1)

§2.2 Eq.2–3 由 GPT-4o 为每题生成一个代理参考，再用独立神经 embedding 模型（如 all-mpnet-base-v2）比较各回答与参考的相似度，取均值、方差制图；不是 GPT-4o 逐个判分。§3 的 UltraFeedback 分区对照使用 DPO/SimPO、Mistral-7B 与 Llama3-8B，§4 与偏好标签的相关性只能提出复核疑点。筛选子集改变题目及难度构成，不能把局部节省数据外推成全域低方差即高质量。

### [Ghidorah](https://arxiv.org/html/2505.23219v1)

III-B/C 用统一内存设备把 speculative 工作分给异构 CPU/GPU，并用实测 profiling 联合选择划分与草稿策略。IV 将接受长度、整体测时和稀疏优化分别比较；适用条件包括 Jetson 一类共享地址空间、带宽约束及可用 CPU 实现。跨装置拷贝、核争用、prefill 和其他服务开销不能直接继承其 decode 测时。

### [Sentinel](https://arxiv.org/html/2505.23277v1)

§2 以小型代理的 decoder attention 特征训练句子 utility probe，并扰动句序检查位置偏差；§3 的精确 v1 表只算当时 GPT-3.5-Turbo 与 Qwen2.5-7B-Instruct 的 reader 对照。被判相关是压缩代理，不保证多跳必需句或新域证据保留；需同时验被删信息、代理代价与下游任务，不带入随后版本的模型和数据。

### [MathArena](https://arxiv.org/html/2505.23281v1)

§3 按比赛公开时刻、模型版本与实际调用记录区分可疑污染，§4 把数值终答与人工评判自然语言证明分开；初版讨论 BRUMO、SMT、USAMO 等而非后续 IMO。用持续产生的新题改善时间隔离，不排除更早变体、已更新 API 或潜在相似题，不能把所测分数当无污染保证。此前公开比赛成绩仅是早期 artifact，不以今日 v1 重新报榜单。

### [VideoReasonBench](https://arxiv.org/html/2505.23359v1)

§2 用具有可控状态演化的短视频产生观测、隐状态和预测三种问题；§3.3–3.4 分开改变视觉输入、操作复杂性和状态显露时刻。表 3 同一 Gemini-2.5-Flash 切片中，全视频正确率 27.4%，随机删半视频后 12.2%，仅中心帧 0.5%；单帧和纯文本不能替代这组状态转移证据。分层表现不能由更多推理 token 独立归因，也不代表模型形成真实世界状态或有闭环控制能力。

### [UniRL](https://arxiv.org/html/2505.23380v1)

§3.2–3.6 将文字任务构造、图像合成和回答评分接回训练，比较 SFT/GRPO、端到端和非端到端。§4 的 Show-o 与 Janus 结果区分生成与理解，所测 prompt 类型和规则奖励不覆盖开放事实。无外部图像不等无外部训练监督，也不等无额外样本生成或质量漂移。

### [Qwen Look Again](https://arxiv.org/html/2505.23558v1)

§3.2–3.3 将何时反思的策略训练与复用原视觉 token 的具体方式分开；§4.3–4.4 比较开销和移除组件效果。作者在所测 Qwen2.5-VL 变体、VQA 和幻觉指标里观察到有效的再读取，但增加注意力不是读到了新外部证据，额外上下文和推理耗时须另验。

### [Satori-SWE](https://arxiv.org/html/2505.23604v1)

§4 在旧候选上训练修订并用奖励选择，区别「从同一问题独立多抽」和「把已生成尝试交给后续步」。§5 的 SWE-bench Verified、reward ablation 和 greedy/多样本情形不是评估同一模型参数或总推理预算；自动得分不能保证未见软件行为。保留通用修订与终态独立测试边界，不采用攻击或自动侵入内容。

### [Continuous Chain of Thought](https://arxiv.org/html/2505.23648v1)

§§3–5 用多个搜索轨迹的 token 分布监督连续状态，分别检验组合多个 token 的策略与小模型基线。单层构造绑定任务、维数和编码结构，ProntoQA/ProsQA 及小型数值任务不等真实开放推理。更宽表征、探索分支、监督准备和 rollout 仍占成本，不能从一次前向的向量混合推任意分枝独立正确。

### [Learning Compositional Functions from Easy-to-Hard Data](https://arxiv.org/html/2505.23683v1)

§§3–5 针对包含未知排列的组合任务给出由浅层结构表示的构造、仅困难任务分布下的 SQ 限制，以及分阶段或混合含简单样本时的梯度学习结果。其训练程序需识别指定的数据和结构，不能把 SQ 模型下界宣称为所有优化器的训练下界，也不泛化为各类 LLM 课程只需容易任务。

### [HiDream-I1 技术报告 v1](https://arxiv.org/html/2505.22705v1)

§3.1–3.2 区分文本/图像双流 Early blocks 与合流 blocks，使用稀疏 expert 以限每步激活参数；§5 的少步蒸馏独立改变去噪时钟。§8 中 GenEval、DPG-Bench、HPS 与 E1 编辑实验各有自己的任务和质量代理，细分位置/全局指标并非全部最好，不能从排行榜隔离稀疏层或蒸馏的因果贡献。日榜 #16 New 加 [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2505.22705) 的本窗登记支持该 arXiv 正文；作者 README 将日期写成 05-28，但所链接的是同一 arXiv 身份，指定日期范围的 README 提交查询没有定版本正文见证，故不把该标签或更早权重当窗前全文。

### [Argus: Vision-Centric Reasoning with Grounded Chain-of-Thought](https://arxiv.org/html/2505.23766v1)

精确 v1 §3.2、§4.5.1 Table 3–4、附录 A.1：除隐式注意力、只报框之外，用同一任务比较裁剪重编码与从已提取图像 token 按框取回。重编码重复调用视觉编码器，较能弥补初次提取的细节损失；已提取 token 的复用则不产生新的视觉细节。作者的 TextVQA 切片偏向复用，偏小目标的 V-Star 反而偏向重编码；替换为单 CLIP encoder、改变裁剪上下文时二者收益也不同。这不是 ViGoRL 测的「给不给裁剪反馈」，也不授权模型外推通用硬件延迟或真实环境的观测正确性。

### [Muddit: Liberating Generation Beyond Text-to-Image with a Unified Discrete Diffusion Model](https://arxiv.org/html/2505.23606v1)

精确 v1 §§3、4.4 Tables 3–5：在预训练视觉扩散骨干上接离散文本去噪分支；同配方消融对比图像和文字都计算预测损失、与只计算文字损失。联合目标将 GenEval 从 28.3 提至 61.6，但 CIDEr 从 59.4 到 58.4、VQAv2 从 69.2 到 67.8；移除一个监督目标改变相应生成质量，不能宣传为两个方向都改善。正文还分别扫描文字损失权重及步数，不能隔离视觉主干的预训练优势，也不能把固定长度的测时推广到任意输入、解码配置或服务负载。

### [Training Language Models to Generate Quality Code with Program Analysis Feedback](https://arxiv.org/html/2505.22704v1)

精确 v1 §§2、3.2、4.1–4.3：候选输出分别过功能测试与程序质量判定，训练时将两个分数结合，而不是让功能通过隐含安全／可维护。§4.2 分开报功能、质量与同时满足；§4.3 在受测模型上用程序分析替代仅用测试作质量监督，提高质量与联合通过率，说明检查器覆盖可影响学习结果。这是作者数据、判定器与有限测试覆盖内的防御结论：不代表未见错误、运行环境或组合程序安全，不记录攻击样本、复现或运行方式，仍需独立发布验收。

### [Infi-MMR](https://arxiv.org/html/2505.23091v1)

§5.4.1 Fig.3 在相同训练超参下比较最初纯文本／多模态 RL；受测小型 VLM 的纯文本分支在这些检查点多模态得分更稳定，较长输出本身并不改善成绩。§5.4.2 Table 2 从同一 FRA checkpoint 比较两种下游视觉数据，caption-free 的 MathVista 更高，caption-augmented 的 MathVerse、MathVision 和 OlympiadBench 更高。两项对照分别改变输入人口，不能从中推断三阶段顺序是普遍最优或 caption 单因素解释跨模态迁移。只记录 Ch23/Ch33 可复用的分项验收例，不新增通用课程。

### [RoboTransfer](https://arxiv.org/html/2505.23171v1)

§§3.2–3.3 用几何条件和外观控制生成跨视角一致的示范，改变的是策略训练的观测分布，不是控制器动作得到安全保证。§4.2 Table 3 与 Fig.7 是 Agilex Cobot Magic 双 PIPER 实机、RGB、ACT、ALOHA 示教；在 `Diff-All` 物体和背景同时变的双臂取放勺子任务，微调混合的成绩不是合成占比单调函数，中间配比优于全合成。真实基线先训 100k，额外微调 50k，并非严格等总训练费；只测少量条件和阶段分数。不能从该物体任务给任意跨本体、物理状态或闭环安全结论，不改 Ch26。

### [Diversity-Aware Policy Optimization](https://arxiv.org/html/2505.23433v1)

§§4.1–4.2 分开可验正确性与同一题的 rollout token 熵正则，将多样性附给正确样本而不同时激励所有错误解。§5.3/Table 3 在相同小权重下正例限定比正负都加更好；更高的正例权重反低于无正则，附录 E.1 Fig.4 的熵轨迹不足以证明高熵本身导致能力。选择依赖验证器、预算和所测数学题，保留无正则的基线，不改通用 RL 目标。

### [Socratic-PRMBench](https://arxiv.org/html/2505.23474v1)

§3 构造具错误位置的推理链；§4.4 Fig.4 按参考错误步位置对比模型判定位置，Qwen2.5-Math-PRM 与 o3-mini 偏晚，MathShepherd 偏早；Table 4 的 Qwen 和 Skywork 对正确与错误步骤的识别方向不同。该联合检查比总分更能提示保存正确分支和早截错误分支的冲突，但位置直方图不是同一轨迹的逐步配对校准，更未直接比较在线停止策略的成功率。只采用评价分责，不从样本错误类型推出通用行为。

### [PCPO](https://arxiv.org/html/2505.23540v1)

§2 按最终答案建候选偏好对，再用 token probability consistency 筛对；§5.1/Table 2 统一 DPO loss 比较采样来源，§5.2/Table 3 固定 PCPO 对再比较 DPO 与 PCPO 优化。受测数学题上两者各有局部收益，§5.5 的额外代价在偏好对构造时计算 token 概率，而非该对照里的生成预算；样本来源、几轮迭代和 pass@1／Maj@8 仍是不同口径。参考答案可验不等轨迹逻辑成立，也不把两个消融归因给一个共同机制，作为后训练评价实例留报告。

## 5. 缺口与下一步

- 本窗无尚可执行待办。独立复核发现的归属、准入和证据问题已修正并读回。
- 本窗终态保留项：[FlashFormer](https://arxiv.org/html/2505.22758v1) 首公开日期仍有边界问题。本窗榜 #23 是 arXiv v1；作者仓库的[早期 PDF](https://github.com/cheetah-lang/flashformer/blob/2dbcbb459b81a6433d0b8e6260ef964e972d74df/Flashformer.pdf)已有同一整模型流水和该解码对照。仓库在北京时间 05-28 有公开创建事件，但未绑定 PDF，提交时间本身不证明文件当时已可见。所比材料未见足以另收本窗的重要修订；不计本窗首次发布。若找到可将同一核心 PDF 与具体日期绑定的公开推送、历史原页或作者公告，只定点重开 #23 日期和版本。
- §2 的历史目录是外部保留项；如取得具名、带窗口边界的官方目录或历史记录，只定点重开相应机构与家族。明确停查的来源及原件只在用户解除后恢复，不从替代入口寻找同身份。上述保留项不用于正面证据、不进入 Books、不支撑无遗漏或性能/安全保证。

窗外定位：[Knowledge Insulating VLA 的作者技术页与正文](https://www.pi.website/research/knowledge_insulation) 标 05-28；它在本日 arXiv New 段出现不改变已定位的更早作者正文归属，独立核对只落在其实际归属日。

## 6. 复核

复核者：`/root/audit_20250531_finalfresh`（非本日报和书稿作者）
结论：通过

独立对回同日原榜、14 个每日来源、41 家族原证及各自处置（38 首公开 arXiv、1 重要修订、2 个小米家族）。按主题和排除原因复核 13 个具名负例，5 项因实际存在决定性原证对照改判、HDRQ 的排除限于实际量化制品与适配边界，其余保持排除；重点核了 FlashFormer 早稿、MiMo 固定版、真实日期的跨窗重录、修订标签和 Alignment Data Map 的参考生成／相似度分工。复核覆盖报告引用与定点边界，不称全榜逐项重跑，用户停查项未查询或替代。

对照精确 DINGO v1 §3–4.3，以及 Ch24 第 2739 行的块内约束段落、因式化／TC-DTC 相邻论证与 Ch51 的 owner 边界，实际写后核对通过（Ch24 SHA-256 `26e52721cd6b1f683741893076452d5ab4adeecf699e5fb4a91476b02e4488e9`）。机器 V3 校验只负责结构与一致性。
