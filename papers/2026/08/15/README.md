# Daily Research — 2026-08-15

**规范：** V3
**窗口：** 2026-08-14T09:00:00+08:00 ～ 2026-08-15T09:00:00+08:00
**窗口说明：** 按 2026-11-21 年度增量补查授权，保留原滚动窗口及已有候选的日期、评分、链接和有效证据；只补查前一北京时间自然日。原稿已[冻结](../_sources/daily-20260815/baseline-before-supplement-20261121.md)。
**补充窗口：** 2026-08-14 ～ 2026-08-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:23:58+08:00

## 1. 结论

原滚动窗没有 arXiv 常规新公告；这不适用于补窗。北京时间 8 月 14 日上午的批次与前一份日报的原窗相交，确切已审事件不重算。新增的 Qwen3.8-27B 是可下载的 dense 多模态制品，部署时要核对 chat template、双模态预处理和混合注意力后端；它不是对 Qwen3.8-2.4T-A95B 的重计。原 GLM-5.3 仍只支持同 base、扩大后训练的厂商版本事实。

保留原候选 1 个、新增 73 个，合计 69 个标准审阅、5 个深入审阅。OpScale 把弹性扩容降到有状态算子，但依赖设备与流量画像；Temporal GRPO 区分“未到达阶段”和“已进入但失败”；MoT 能将训练重组为独立任务，但不让单次全成本变小。Qwen Code 的未结束轮次回放从固定上限裁剪改为共享内存预算内先尝试扩容、余量不足再显式截断。Books 已有覆盖 3 个，实际整合 2 处且写后独立复核通过。候选不含较早 v1/较晚登记造成日期未闭的线索，也不重计相邻原稿已有的 38 项 v1；补窗已通过独立终审。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 与官方 RSS 自带日期扫 BJT 08-12～16，近邻 Sol Preview、GPT‑5.6 指南均 08-13 BJT；任命不是研究 | 已检查 | 无补窗主题候选 |
| SRC-ANTHROPIC | Research 与 Institute 定点定位 08-13 Multiagent，见[源判定](../_sources/daily-20260815/SUPPLEMENT_20261121.md) | 受阻 | 发布页日期与 00:00Z 元字段不足以恢复当时首发时刻；只隔离这条 |
| SRC-GOOGLE-AI | DeepMind 卡目录的 Gemini 3.6→3.7→3.5 Audio 日期边界、Google Research 出版入口、Google 官方发布原件及 API 更新 | 已检查 | Gemini 3.7 Flash 当天 GA 已筛、不新增候选；卡所说 agentic video 的 API 发布不在同日 |
| SRC-META-AI | FAIR Research 当前公开目录、Blog 和 08-14 相邻日期的模型/训练/推理官方域查询 | 受阻 | 当前首页无 2026 年 8 月完整日期序列，辅助查询未补齐缺段 |
| SRC-QWEN | 作者仓 News、27B 精确权重树；定点核 Qwen Code nightly/preview 的 npm 发布与 [#8905](https://github.com/QwenLM/qwen-code/pull/8905) | 已检查 | 27B 和 Qwen Code 各一项；同机制 preview 不重计，08-12 2.4T 权重不重计 |
| SRC-DEEPSEEK | 官网与 API 文档，定点核 `news260813` 与日期近邻；V4-Pro GA / Responses 已属 08-13 日期证据 | 已检查 | 未找到本日另一次同主题材料；不是全网无更新断言 |
| SRC-MOONSHOT | Kimi Platform Blog、MoonshotAI 仓及 [Kimi Code 0.36.1 官方日志](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-36-1-2026-08-14) | 受阻 | 0.36.1 的默认关闭自动标题、UI 与未展开修复不改变本项目机制；Blog 完整同日时序仍缺段 |
| SRC-TENCENT-HUNYUAN | 原滚动窗的历史源证保留；补窗不重开已明确停止的 Research 动态目录 | 受阻 | 无可使用的 8 月 14 日目录快照；不能据此判零命中 |
| SRC-ZAI | Research 文章机器字段 `2026-08-14T06:00:00Z`，折算北京时间 14:00，命中本窗 1 项 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Research、官方论文目录可见相邻 08-12 与 08-18，另按 08-14 定点找语言/多模态与 Agent 研究 | 已检查 | 无该窗新增官方条目 |
| SRC-BAIDU-ERNIE | 技术博客可见链接、官方仓发布页与 08-14 主题定点检索 | 受阻 | 前端近期条目未覆盖完整 8 月历史；不把查无公开线索写成目录完备 |
| SRC-XIAOMI-MIMO | Paper/Blog 可见入口、XiaomiMiMo 项目与 MiMo 发布页、官方域 08-14 主题搜索 | 受阻 | 当前页面未恢复带日期的本窗归档段 |
| SRC-MINIMAX | 官方中英文 Blog 日期字段、Agent Tech Blog；Music 3.0 `2026-08-13T13:33:59Z` 为前一日报已审 | 已检查 | 无查得补窗新增同主题事件 |
| SRC-ARXIV | 原滚动窗无常规新公告；补窗七组官方主题查询返回 140 行，十二分类月榜有界补检。[实际范围、停止段与精确 DOI 字段](../_sources/daily-20260815/DISCOVERY_20261121.md)；相邻原稿已审 exact v1 不重计 | 已检查 | 单篇无法确定日期的外部材料另列 §5；不按全学科 DOI 注册数计论文 |

没有按需来源被触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GLM-5.3](https://www.zhipuai.cn/zh/research/162) | 2026-08-14T14:00:00+08:00 | 后训练规模变化的官方版本事实；1 + 2 + 2 = 5 | 标准完成 | 仅报告：Version Fact / Mechanism Not Disclosed |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) | 2026-08-14 | 27B dense 视觉语言权重允许本地换型；需实测混合注意力、多模态预处理及模板接口默认值，而非按模型系列迁移；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具体制品及版本兼容性，不把复用架构当新机制 |
| [Qwen Code nightly：未结束轮次回放的自适应保留](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260814.45c2e73080) | 2026-08-14 | live journal 达到上限时，先从跨工作区共享预算申请保留空间，不足再裁剪并显式标注；2 + 2 + 2 = 6 | 标准完成 | 仅报告：nightly 的具体回放契约及条件 |
| [OpScale: Operator-level Provisioning and Autoscaling for LLM Serving](https://arxiv.org/html/2608.13499v1) | 2026-08-14 | 保留完整底座，只给实际关键算子分配额外副本，控制面仍须让物理放置满足端到端预算；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56 弹性粒度](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag) |
| [Temporal GRPO: Beyond Trajectory-Level Credit in Vision-Language-Action Reinforcement Learning](https://arxiv.org/html/2608.13026v1) | 2026-08-14 | 只在实际进入同阶段的 rollout 中对成功与失败分配相对优势，避免终局失败抹掉已完成前段；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33 Milestone](../../../../books/part-04-training-system/33-grpo.md#milestone-是中间-credit-粒度不是因果归因) |
| [Mixture of Training: Recombining Small-Scale Scaffolded Pretraining Runs into a Larger Language Model](https://arxiv.org/html/2608.13277v1) | 2026-08-14 | 同规格冻结 aligner 支持深度切片各自训练后重新组装；用冷拼接质量、全计预训练成本及复用次数选择是否拆分；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28 Warmstart](../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap) |
| [Excess Separability: Nuisance-Controlled Residual-Stream Probing for Benchmark Contamination Detection](https://arxiv.org/html/2608.12652v1) | 2026-08-14 | 以 nuisance 对照与重拟合置换隔离残差探针的假阳性；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限探针审计，后续实质纠错撤回名义阳性 |
| [ReconSpan: Reconstruction-Guided Adaptive Latent Tokenization](https://arxiv.org/html/2608.12756v1) | 2026-08-14 | 相同平均压缩长度改变边界，用独立读者分清可重建与可检索信息；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定 reader/autoencoder 的范围 |
| [Beyond Outcome Rewards: Step-Level Self-Distilled Policy Optimization for Deep Search Agents](https://arxiv.org/html/2608.12764v1) | 2026-08-14 | 只让特权教师给错误轨迹的阶段信用调幅，不直接拟合能跳过真实搜索的教师轨迹；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33 verifier/teacher 分责](../../../../books/part-04-training-system/33-grpo.md#verifier-拥有方向privileged-teacher-最多调节幅度) |
| [SCOPE: Subspace Clustering with Online Per-Head Top-K Estimation for Sparse Video Attention](https://arxiv.org/html/2608.12780v1) | 2026-08-14 | 代理分数过集中时用 head 自适应底限，在同实际稀疏率下检验预算分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频模型及 kernel 的受限选型 |
| [Beyond Retrieval: Query-Conditioned Reuse of Long-Horizon Agent Trajectories](https://arxiv.org/html/2608.12847v1) | 2026-08-14 | 固定检索与选中轨迹，只换消费格式，区分检到、重绑定和执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单条成功经验和受控 binding shifts |
| [The Embedder’s Dilemma: LLMs Are Better, but at What Cost?](https://arxiv.org/html/2608.12875v1) | 2026-08-14 | 拆分类别收益与编码/推理费用，限定何时升级到对文档做 reasoning；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小语料与公开价格切片 |
| [Decoupled Contrastive Decoding via Expert-Aligned Drafting](https://arxiv.org/html/2608.12913v1) | 2026-08-14 | 轻量 drafter 预测误差可压过对比修正，把 amateur 留在验证而非提案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限对比解码 proposer 选型 |
| [Potential Applications of HBF in LLM Serving Systems](https://arxiv.org/html/2608.13127v1) | 2026-08-14 | HBF 买更大只读权重驻留集，热执行仍在 HBM；分别测专家复制与变体驻留的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：架构容量假设和仿真 |
| [TRAPSBench: Vision-Language Models Encode but Fail to Express Epistemic Restraint](https://arxiv.org/html/2608.13167v1) | 2026-08-14 | 配对视频控制可答性，区分可读表示与实际拒答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真与受控判分，未建立现实校准 |
| [When Should Multi-Round RAG Stop? Structured Stopping Judgments and Retrieval Reduction in Search-R1](https://arxiv.org/html/2608.13237v1) | 2026-08-14 | 首次 STOP 改变后续暴露状态；单状态精度不能代替路径误停与费用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md#继续补证澄清与拒答不能共用一个判断) |
| [When Local Variance Optimality Is Not Enough: RoPE-Aligned Q/K Rotations for Dynamic 4-Bit Quantisation](https://arxiv.org/html/2608.13365v1) | 2026-08-14 | 保持 RoPE 结构的 pooled 方差最优，不等于动态分组 range 的量化质量最优；2 + 2 + 2 = 6 | 标准完成 | 仅报告：head-shared W4A4KV4 局部负证据 |
| [Context-Matched Distillation: Teacher Causality for Autoregressive Video Distillation](https://arxiv.org/html/2608.13391v1) | 2026-08-14 | 限制 teacher 只见学生当时历史与控制，并用真实缓存学生前缀评分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Cosmos 族特定视频蒸馏协议 |
| [LittleLearner: Language Models Under Pedagogically Controlled Knowledge Exposure](https://arxiv.org/html/2608.13545v1) | 2026-08-14 | 在预训练构造可解释曝光边界，并用同配方未过滤语料做对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控研究沙箱，不认证未知而非未用 |
| [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/html/2608.13552v1) | 2026-08-14 | 从静态片段质量扩展到互动玩家在长期目标下的完整轨迹；2 + 1 + 2 = 5 | 标准完成 | 仅报告：统一玩家和局部人评的协议 |
| [DIVE: Unlocking Self-Improvement in Frozen Language Models Through Diversity-Driven Skill Evolution](https://arxiv.org/html/2608.12486v1) | 2026-08-14 | 将单条策略演化的方差换成多群独立搜索和最终互补技能选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在指定 verifier 和推理任务上的外部技能优化 |
| [ε-MemEvo: Adaptive Cross-Task Memory Transfer for LLM Program Evolution](https://arxiv.org/html/2608.12522v1) | 2026-08-14 | 以任务无关策略记忆加可关闭的注入门缓解负迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限程序优化任务的迁移条件 |
| [Scaling Automatic Research Agents via World Models](https://arxiv.org/html/2608.12564v1) | 2026-08-14 | 用可 batch 的预测奖励替代大部沙盒执行，保留真执行的校准锚来估偏差与噪声；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练执行结构的证据，不纳入科学应用 |
| [Dead Text or Binding Clause? Measuring and Restoring Constraint Influence in Black-Box LLM Dialogues](https://arxiv.org/html/2608.12599v1) | 2026-08-14 | 将约束撤销保为可编译 tombstone，分别测失效和带预算恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单域对话控制与评估协议 |
| [@skills: Attention is all you have](https://arxiv.org/html/2608.12610v1) | 2026-08-14 | 分开按需读取、持久化副本和占据上下文的自动触发；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具名协议与兼容约束，缺独立生产部署 |
| [PIPES: Securing Agent Perception with Provenance and Priors](https://arxiv.org/html/2608.12789v1) | 2026-08-14 | 对工具返回按来源标定可采信语义，在消费前做 defensive screening 并保持响应处置单独授权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两组模型/工具观察下的局部防御结果 |
| [When Your Agent Opens the Chat App: Agent-Controlled Search over Raw Chat Logs Rivals Structured Memory](https://arxiv.org/html/2608.12888v1) | 2026-08-14 | 把写时提取改成保原文检索加读时证据重组，重新评估结构化记忆是否必须；2 + 2 + 2 = 6 | 标准完成 | 仅报告：会话归档和指定 backbone 的读写账 |
| [I-SDPO: Instance-Level Adaptive Self-Distillation Policy Optimization](https://arxiv.org/html/2608.12957v1) | 2026-08-14 | 在整组无成功且可获得真值时才采用特权蒸馏，保留其余组的原相对奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部优化命题；领域评估不入 Books |
| [LycheeMemory V2: Efficient Long-Term Memory for LLM Agents via Semantic Segment-Level Consolidation](https://arxiv.org/html/2608.12990v1) | 2026-08-14 | 从逐轮编码换至有意义边界闭合后成段编码，比较边界选择、预处理与读时成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定 LLM 与双会话基准的局部写入策略 |
| [MergeOver: Post-Training Token Merging for Recursive Vision Transformers](https://arxiv.org/html/2608.13141v1) | 2026-08-14 | 共享层的递归期间维持固定 token 形状，把合并移至 stage 入口并校验 batch 正负收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一分类模型在不同 batch 的反向工作点 |
| [Capability Sheaves for Compositional Agent-Harness Repair: Controlled Quotients and a Real-Repository Stress Test](https://arxiv.org/html/2608.13228v1) | 2026-08-14 | 精确可行性与线性近似排序分账，发现有的定义使不同候选得到恒定分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控不变量而非真实仓增益 |
| [CROP: Task Relevance via Counterfactuals for Selective On-Policy Distillation](https://arxiv.org/html/2608.13387v1) | 2026-08-14 | 固定学生轨迹，使用释义对照校准 prompt 反事实敏感度，再选择蒸馏位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作为选择信号，不证明模型的内部因果解释 |
| [Reduced Matrix Multiplication: Input-Adaptive Matrix-Product Reduction for LLM Inference](https://arxiv.org/html/2608.13426v1) | 2026-08-14 | 按输入删减收缩维并联测不同组件容错和真实执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定负载的近似处理，非模型普遍加速 |
| [Algebraic Decomposition Theory for Transformer Length Generalization](https://arxiv.org/html/2608.13433v1) | 2026-08-14 | 把正式语言的 C-RASP 表达与长度泛化边界关联，按语法幺半群而非参数量判定；2 + 1 + 3 = 6 | 标准完成 | 仅报告：形式模型和受控长度外推，不外推自然语言 |
| [Decoding Task Progress from VLA Representations](https://arxiv.org/html/2608.13474v1) | 2026-08-14 | 把可线性读取的任务进度与可控执行拆开，用停滞作监测信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型族、仿真的监测候选 |
| [Privacy-Preserving RAG by Concealing Sensitive Information from External LLMs](https://arxiv.org/html/2608.12675v1) | 2026-08-14 | 拆分检索授权和第三方生成器的可见信息，按查询/文档统一别名并在本地恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不完整实体检测，不提供隐私保证 |
| [ERSkill: Evolving for Skill-Guided Adaptive Memory Retrieval](https://arxiv.org/html/2608.12720v1) | 2026-08-14 | 把检索技能的探索库与当前路由可部署库分开，边更新技能边保持消费面稳定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可验证 benchmark 的局部治理/路由配方 |
| [Spatial Memory Agent: Experience-Grounded Procedure Memory for Spatial Intelligence](https://arxiv.org/html/2608.12743v1) | 2026-08-14 | 用已验监督更新经验 lesson 的跨次可靠性，部署冻结且只读；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限空间任务，不代表真实世界动态预测 |
| [Beyond Correctness: Benchmarking and Aligning Response Behaviors in Hybrid-Thinking MLLMs](https://arxiv.org/html/2608.12781v1) | 2026-08-14 | 固定 prompt 配对 thinking/non-thinking，按正确性之外的响应失败骨架比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：画答质量评价与特定 RL 约束 |
| [HiRoute: Hierarchical Routed Prompt Tuning for Safety Alignment of Large Language Models](https://arxiv.org/html/2608.12821v1) | 2026-08-14 | shared 防御边界和局部响应 prompt 专家分工，按风险门选择而非所有输入常驻；2 + 1 + 2 = 5 | 标准完成 | 仅报告：范围内安全/过度拒答权衡 |
| [Semantic Steering for Controllable Generation: Tuning-Free Concept Erasure in Multimodal Diffusion Transformers](https://arxiv.org/html/2608.12829v1) | 2026-08-14 | 比较只在中层提取文本表示并回写较早块的无需微调抑制设计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 MM-DiT 与抑制目标，不认证全面擦除 |
| [Discovering Efficient and Explainable Communication Topologies for LLM-based Multi-Agent Systems via Causal Inference](https://arxiv.org/html/2608.12921v1) | 2026-08-14 | 在相同候选图上用离线边级效果与稳定性，提议满足执行约束的预算子图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练图族与角色设定的近似排序 |
| [Unifying Depth and Width Pruning for LLMs via Binary Knapsack Optimization](https://arxiv.org/html/2608.12953v1) | 2026-08-14 | 把删层和删宽放进同一压缩预算，再以细粒度修正实际预算误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：既定重要性与目标尺寸的结构剪枝 |
| [Generative Universal Multimodal Retrieval with Dual-role Identifiers](https://arxiv.org/html/2608.12987v1) | 2026-08-14 | 同一物品编码既是自回归 ID，又产生不依赖前缀的候选 relevance，缓解 beam 早错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定多模态索引与候选集内的取舍 |
| [EviReform: Evidence-Guided Query Reformulation for Multi-Hop Graph Retrieval](https://arxiv.org/html/2608.13006v1) | 2026-08-14 | 用已获取证据产生余缺问题，再和原 query 各自归一后传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限图索引的条件补证 |
| [Spatially-Grounded Text-to-Video Generation via Inference-Time Gradient-Free Optimization](https://arxiv.org/html/2608.13037v1) | 2026-08-14 | 以求解可解析的交叉注意力替代目标，减少定位引导中的迭代反传；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测 Wan2.2 的局部空间引导 |
| [BoardroomAI: Dependency-Aware Human-Steerable Multi-Agent Deliberation through Evolving Decision Graphs](https://arxiv.org/html/2608.13046v1) | 2026-08-14 | 人确认更改后只传播影响闭包，把重新路由与能做有据决策分开验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成回放的反例与状态接口 |
| [H2R-Bench: Benchmarking Human-to-Robot Manipulation Video Generation in World Models](https://arxiv.org/html/2608.13049v1) | 2026-08-14 | 可见的 embodiment 约束、接触迁移与目标结果分别评，区分好看和可迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉评价不是物理可执行性 |
| [EgoMonth: A Month-Level Egocentric Video Benchmark for Long-Term Spatiotemporal Memory](https://arxiv.org/html/2608.13113v1) | 2026-08-14 | 以同人跨周连续视角和分层任务检验记忆，不把混杂网页视频长输入当跨期记忆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭选择题的受限记忆诊断 |
| [SkillShapley: Boundary-Adaptive Shapley Valuation for Skill Step Attribution in LLM Agents](https://arxiv.org/html/2608.13173v1) | 2026-08-14 | 围绕任务奖励跳变处选可复用消融组合，少做无信息的技能步骤评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定 attribution 单元非真正因果保证 |
| [GEM: A Generative Embedding Model Bridging Reasoning and Retrieval](https://arxiv.org/html/2608.13200v1) | 2026-08-14 | 把 query 自生成的推理与最后 retrieval embedding 放在同一模型，分别验成本和召回；2 + 1 + 2 = 5 | 标准完成 | 仅报告：推理型检索受限用例 |
| [HPSD: Hybrid-Policy Self-Distillation for Text-Image-to-Video Diffusion Models](https://arxiv.org/html/2608.13205v1) | 2026-08-14 | 从特权 teacher 拿中间锚，让学生局部走自己的轨迹后再接受速度监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特权生成与子轨迹长度的局部取舍 |
| [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/html/2608.13226v1) | 2026-08-14 | 视觉 token 选择优先覆盖多视角证据而不只增大集合多样性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：几何增强 VLM 的证据压缩对照 |
| [StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems](https://arxiv.org/html/2608.13317v1) | 2026-08-14 | 不传离散文本，显式对齐 sender 末层到 receiver 输入的 continuous prefix；2 + 2 + 2 = 6 | 标准完成 | 仅报告：经校准的兼容模型，不是任意互操作协议 |
| [RippleMem: From Isolated Retrieval to Associative Recollection for Long-Term Agent Memory](https://arxiv.org/html/2608.13334v1) | 2026-08-14 | 让已发现的 episode 既作上下文又指导沿关联边补回缺证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：会话事件索引与受限 judge |
| [When Is a Task Vector Enough? An Empirical Theory of Implicit Multimodal ICL](https://arxiv.org/html/2608.13385v1) | 2026-08-14 | 在匹配反事实题上分清共享任务向量与随 query/分布结构变化的干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 VLM 内部干预的经验判据 |
| [Attention from Action, for Action: Emergent Visual Bottlenecks for Policy Learning](https://arxiv.org/html/2608.13422v1) | 2026-08-14 | 由动作监督学习阶段相关的视觉读出，替代固定抓手几何 crop；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟及有限实机的感知选择验证 |
| [Synthetic Persona Pretraining: Alignment from Token Zero](https://arxiv.org/html/2608.13482v1) | 2026-08-14 | 区分同样规范内容在从头预训练、末段介入与最终角色绑定的效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限模型的对齐时机反证，不采用安全保证 |
| [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/html/2608.13489v1) | 2026-08-14 | 按各机械臂刚体控制显式绑定时序，把动作一致与对象/场景一致分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控视频预测而非物理控制 |
| [AutoDesign: Meta-Harness Optimization for Long-Horizon Agentic Design](https://arxiv.org/html/2608.13560v1) | 2026-08-14 | 在固定模型与 coding agent 后切换设计 harness，分清控制外层机制与模型换型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多模态设计任务的有限比较 |
| [When Explanations Betray Backdoors: Black-Box Auditing for Language Model Classifiers](https://arxiv.org/html/2608.12623v1) | 2026-08-14 | 将解释与可见证据的相容性用于黑盒防御审核，并对通过第一层的样本再核风险；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限分类器的校准与适应性反侧 |
| [Keep, Customize, or Exit: Default Design and Token Pricing in LLM Reasoning Services](https://arxiv.org/html/2608.13315v1) | 2026-08-14 | 把可覆盖的默认 reasoning 额度与 token 价格、用户定制成本分开，限定默认能否实际改变资源分配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单供应商模型，不作定价或 SLO 建议 |
| [The data geometry of masking diffusion: Certified-optimal schedules via unmasking growth complexity](https://arxiv.org/html/2608.13520v1) | 2026-08-14 | 用随揭示路径变化的数据复杂度分配离散去掩码 steps，区分迭代保证与部署开销；2 + 1 + 3 = 6 | 标准完成 | 仅报告：精确 Bayes denoiser 及已知矩界下的理论 |
| [Do LLMs Beat Nash? Testing Decentralized Coordination in Self-Play Multi-Agent Games](https://arxiv.org/html/2608.12547v1) | 2026-08-14 | 用无通信、无共享状态的组规模变化检验何时同模型先验不足以协调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一次性游戏基准与离散收益表 |
| [Training Under Challenge: Executable Certificates and Challenge-Closed Optimality for Neural Networks](https://arxiv.org/html/2608.12655v1) | 2026-08-14 | 用同目标下可重放的改进见证下界，区分有限 challenge 全过与全局最优；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在声明 coverage 的受限最优性证据 |
| [Federated Compositional Muon Optimizer for Matrix-Wise Models](https://arxiv.org/html/2608.12710v1) | 2026-08-14 | 对 compositional 目标拆分梯度跟踪和矩阵正交 momentum，并以 variance reduction 给非独立客户端的收敛条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：声明的 federated compositional 问题，不是 LLM 预训方案 |
| [Error-Aware Reverse Auction Mechanism for Large Language Model Routing](https://arxiv.org/html/2608.12719v1) | 2026-08-14 | 把预测误差和履约评价噪声纳入路由目标，使模型池本地信息与选择责任分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态成本模型/回放条件非生产保证 |
| [Momentum as Residual-Driven Multiplier Correction for Deep Learning Optimization](https://arxiv.org/html/2608.12925v1) | 2026-08-14 | 分开动量更新几何与加速的残差近似，解释 heavy-ball 和 Nesterov 分叉；2 + 2 + 2 = 6 | 标准完成 | 仅报告：变量分裂解释与受限优化器对照 |
| [Comment on Modeling rapid language learning by distilling Bayesian priors into artificial neural networks](https://arxiv.org/pdf/2608.12974v1) | 2026-08-14 | 重测早停与未见长度，对‘初始化’是否等价目标里 Bayesian prior 提出具体反证；2 + 1 + 2 = 5 | 深入完成 | 仅报告：有界反证，不将原作写成撤回 |
| [Beyond Handcrafted Security: Towards Self-Evolving Defense for LLM Agents](https://arxiv.org/html/2608.12977v1) | 2026-08-14 | 防御修订分为上下文侧和动作侧，用良性效用与独立回归约束更新范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控防御研究，不授自动发布或完备防护 |
| [Reconcile Once, Write Anytime: A Trust-Tiered Librarian and a Multi-Agent Writer for Drift-Free, Point-in-Time Research](https://arxiv.org/html/2608.12984v1) | 2026-08-14 | 先按可信度和已知日维护证据 ledger，再让多 Agent 消费固定知识快照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭语料、回放和少量 gold 的流程证据 |
| [VALG: An Agentic System for ML Theory Research and Demonstrations on COLT 2026 Open Problems](https://arxiv.org/html/2608.13060v1) | 2026-08-14 | 按定理分支冻结假设、类型化依赖并区别局部证明失败与原命题松弛；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非形式证明的工作流证据 |
| [Sampling Luck Masquerades as Allocation Gain: Auditing Test-Time Budget Allocation for Neural Combinatorial Optimization](https://arxiv.org/html/2608.13087v1) | 2026-08-14 | 预算分配和评估重用同一批 outcome 会产生假增益；同总预算另留选择样本与真实探测费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 solver 的预算审计反证 |
| [FIRE-VLA: Failure-Informed Self-Evolution for Vision-Language-Action Models in Autonomous Driving](https://arxiv.org/html/2608.13395v1) | 2026-08-14 | 只对低质量且低多样性组加同模型特权教师，分开随机尾部失败与单次点时表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线规划和单训练复验缺失 |

## 4. 证据与知识整合

### [GLM-5.3](https://www.zhipuai.cn/zh/research/162)

采用官方研究页当前正文及其机器可读发布时间。文章说明本次模型与 GLM-5.2 使用同一 base model，能力变化主要来自更长时间、更大规模的 post-training environment；公开 benchmark 只能证明厂商声明下的版本表现，不能分离数据、reward、rollout、训练系统和推理设置的作用。文中还说明权重将在后续发布，这进一步限制了当前可核验范围。

**Books：仅报告。** 目标比较节点是 `TRAIN-RLHF`（[Ch31](../../../../books/part-04-training-system/31-rlhf.md)）与 `TRAIN-GRPO`（[Ch33](../../../../books/part-04-training-system/33-grpo.md)）。现有章节已经要求把环境分布、reward、policy update 与 evaluation contract 分开；本材料没有公开足够机制去改变这些命题。若以后发布 technical report、训练代码或可复现实验，只定点重开该家族。

### [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0)

[作者仓库 News](https://github.com/QwenLM/Qwen3.8#news)分列 08-12 的 2.4T-A95B 和 08-14 的 27B 权重开放。HF 历史的早期上传提交不等于公开可用；采用 08-14 带许可、18 个 safetensors 分片、配置与多模态预处理的树。发布卡 §Model Overview 与 `config.json` 表明仍用 Qwen3.5 类、64 层（3 层 Gated DeltaNet、1 层 Gated Attention 重复），有视觉编码器、262,144 原生位置；卡上可扩至 1M 不等于以该长度部署或评测。卡称 MTP 训练了多步，配置明确只有 1 个 MTP 模块层；训练步数不等于实际 draft 长度，兼容列表也不证明任一后端的 MTP 已启用。当前未跑后端。

同一版本 `chat_template.jinja` 明确 `enable_thinking=false`、`reasoning_effort` 三档（默认 `xhigh`）和 `preserve_thinking` 默认保留历史；3.6-27B 同架构线已有思考历史保留选项，但模板要求显式开启。迁移判断应以请求到实际模板渲染为准，不以供应商 API 参数名称假定行为等价。发布卡 SWE-bench Pro 对 3.8/3.6 的同表比较用了相同的 Claude Code harness、采样设置及 256K 窗口，并说明重测了修订任务；这可作作者条件下换型线索，不隔离训练配方，也不证明长上下文、并发延迟或显存收益。硬件、精度、吞吐、并发和 SLO：Not Disclosed。

**Books：仅报告。** 这个增量是实际开放制品连同模板默认值，不是混合注意力、MTP 训练或部署契约的新通用机制。

### [Qwen Code nightly：未结束轮次回放的自适应保留](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260814.45c2e73080)

[官方 npm 发布记录](https://registry.npmjs.org/@qwen-code%2Fqwen-code)的 `0.21.11-nightly.20260814.45c2e73080` 为 `2026-08-14T00:55:35.723Z`，即北京时间 08-14 上午；本项是可取得的发布制品，不把较早公开讨论的 [#8905](https://github.com/QwenLM/qwen-code/pull/8905) 当作当日才提出。同日 `0.21.12-preview.4` 也包含该实现，不重计；`preview.3` 仍没有这一机制。上一 nightly、08-13 正式 `v0.21.11` 和 `preview.1` 都没有同文件/机制；[定点制品比较](../_sources/daily-20260815/SUPPLEMENT_20261121.md#qwen-code-回放保留的终审补查)。

由精确 tag 的 [回放协议](https://github.com/QwenLM/qwen-code/blob/v0.21.11-nightly.20260814.45c2e73080/docs/developers/qwen-serve-protocol.md)、[增长策略](https://github.com/QwenLM/qwen-code/blob/v0.21.11-nightly.20260814.45c2e73080/packages/acp-bridge/src/journalGrowthPolicy.ts)与 [compaction 测试](https://github.com/QwenLM/qwen-code/blob/v0.21.11-nightly.20260814.45c2e73080/packages/acp-bridge/src/compactionEngine.test.ts)核到：未结束轮次的 `liveJournal` 超过字节或条目基准先尝试增长，各 workspace 共用 daemon 池，只按超基准额度收费，且有单会话硬上限。明确固定任一 journal 上限时不启用增长；拒绝、失败、部分授权后仍超限时继续按整条目裁剪，保留 `history_truncated`，其计数是源事件而非合并后的条目。tag 中有增长、拒绝、异常和部分授权回退测试；未重跑。该契约仅降低运行中重连遇到裁剪的机会，不是总 RSS 限制、崩溃重启恢复、完成记录重建保证或工具副作用自动去重；完成轮次的持久 transcript 是另一读取路径。仅保留该版本限定行为，不再扩写 Books。

### [OpScale: Operator-level Provisioning and Autoscaling for LLM Serving](https://arxiv.org/html/2608.13499v1)

采用 exact v1，§§4.2–4.5 先做算子画像，再沿当前请求 DAG 的关键路径选择副本、batch 和并行度；最小稳定容量仍由完整模型副本提供。额外副本做能感知 HBM/L2/SM 共置干扰与通信局部性的装箱；二算子画像和三方乘积近似不是运行时延迟保证。执行面分发、状态所有权和移除副本后的稳定性也要验收，不能把控制面求解毫秒误写成启动任意副本只要几毫秒。

§§5.1、5.3、5.5–5.6/图 16、19 在 Qwen2-7B / Qwen2-57B-A14B 单模型实验、含到达与长度的 trace 和 40 张 A100-80GB 为主的环境中比较同一 nano-vLLM 下 model-level 控制，多模型并发不是实证；24 张同 NVLink 域的 GB200 是另测敏感性。对相同 SLO 的 1K 请求，作者分两模型报平均 GPU 需求少 20.1% 和 35.7%（不是相同卡数下的吞吐）；Qwen2-7B 用 1 秒与 20 秒重算也改变兑现率，不能把所有差额隔离为算子粒度。精度与未逐表披露的运行参数不补猜，P99 TTFT 例不代替 TBT、质量或任意拓扑生产保证。对 profile、长短序列结构与 fabric 不匹配的负载，完整副本、较粗阶段或保守 admission 仍是可解释基线。

**Books：已有覆盖。** [Ch56「弹性粒度从 Model Replica 下沉到 Operator DAG」](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag)已写完整底座 + 关键算子弹性、受 profile/interconnect 约束的放置与 stage/model 回退；未重复写入。

### [Temporal GRPO: Beyond Trajectory-Level Credit in Vision-Language-Action Reinforcement Learning](https://arxiv.org/html/2608.13026v1)

采用 exact v1，方法 Eq. (17)–(25)：有序前置条件限定本阶段比较人口；训练期用模拟器特权状态找第一次稳定完成时刻，把阶段优势写回对应连续 action 区间。未进入的 rollout 被排除，不当作该阶段负样本；已进入未完成才得阶段失败，组无有效差异时不能制造局部信用。最终阶段沿用任务成败，特权检查器不进评估，也不出售为部署时的传感、因果归因或动作安全证明。

Table 1/Figures 2–3 使用同一任务 OpenVLA-OFT SFT 起点与匹配 rollout/环境交互/更新预算。RoboTwin 2.0 三独立训练 seed 的作者宏平均为 75.8±0.7%，同对照最强 SimpleVLA-RL 为 68.8±0.9%；对同阶段进度汇成单一整轨迹奖励的 Stage-Reward GRPO 为 59.2±1.0%，后一组与 Temporal/Trajectory-GRPO 共用优化超参。LIBERO-Long 在共同前置阶段和首次分歧段做受控更新，支持段间信用串扰而非物理安全、任意 noisy detector 或实机收益。构造阶段、核匹配、模拟器状态和训练均计费，未复现。

**Books：整合。** [Ch33 的 milestone 节](../../../../books/part-04-training-system/33-grpo.md#milestone-是中间-credit-粒度不是因果归因)补入前置条件限定阶段比较人口，保留线性阶段、特权仿真和物理安全边界；原离散分支的适用条件不变。独立复核者已核写后实际正文、前后衔接及作者记录。

### [Mixture of Training: Recombining Small-Scale Scaffolded Pretraining Runs into a Larger Language Model](https://arxiv.org/html/2608.13277v1)

采用 exact v1，§2、§3 Tables 1–2、§4 与 App. B/D：将连续目标层块分别置入同宽度、头维、嵌入与读出兼容的冻结预训练 aligner 中，低/高层借固定上下游语境独立训练，合成时才替换完整深度；不是 checkpoint averaging，也不是每块换成局部分类目标。C4 / 1.3B Gemma 式 decoder 的实际证据：同为 K=2 + 同数据，冷拼接无 aligner PPL 38.9、使用 aligner 20.3；另用有 aligner 的不相交数据 19.3，不能把 38.9→19.3 全归一项。

同报告 PPL 15.0 要额外完整适配 30k 步，合计曝光约 47.1B 对基线 33.6B，完全计 aligner 为 285.0 对 268.4 EFLOPs。作者按每次 255.3 EFLOPs 加 29.7/R 摊销时，要至少三个真实独立同接口 runs 才低于基线；“1.7×”是排除 aligner 准备、假定并发硬件的理想层等效关键路径，不是实测或等资源墙钟。低成本单次配置 PPL 更差，也缺与之等算力的从头基线；只有一个家族、一个语料、PPL，不授权下游能力或普遍缩放。阶段学习率不同，不把任何单组件解释成足够原因。

**Books：整合。** [Ch28 Warmstart 节](../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap)补入保持全局读出的独立深度块训练及重组，区分冷拼接与适配、单次全计与真实摊销、理想关键路径与同卡墙钟；写后实际段、前后衔接及本人记录经独立复核通过。


### [Excess Separability: Nuisance-Controlled Residual-Stream Probing for Benchmark Contamination Detection](https://arxiv.org/html/2608.12652v1)

§§3.2、3.5–3.6、4、7：字面、长度、独立 LM 等参照与零和层深对比，分别控制表面可分性和 probe 重拟合误差。当前时间切分不满足交换性，作者拒裁；匹配 Pile 四个 null 不是未见训练数据证明，也不推出逐条样本训练成员资格。有限 nuisance 集和重拟合都需披露；可信参照不可造时，保留不决。

后续 [v2 §8.4/Table 8](https://arxiv.org/html/2608.12652v2) 是实质纠错；arXiv 记录的 08-16T22:46:52Z 是修订提交时刻，不是公开时刻，也不作 08-14 的新事件或家族。原协议固定 placebo；v2 纳入 placebo 自身抽样变异（八个 split seeds），四臂中唯一名义阳性 `p=0.0075` 变为 `p*=0.0745`、不报告污染结论。这不是论文撤回；本报告仅保假阳性、交换性与不确定性分账，不采用任何正面污染识别结果。

### [ReconSpan: Reconstruction-Guided Adaptive Latent Tokenization](https://arxiv.org/html/2608.12756v1)

§3.2 用逆向 teacher forcing 以已知原词决定边界，同一 autoencoder 不重训即可改变压缩档。§4.4 Table 3 对照同文档 chunk 数的随机边界；§5.2 对比 shuffled、原词回读及固定表示 reader，AG News 主题可读不推 LAMBADA 词面或 HotpotQA 证据可取；读头适配、编码及回读有代价。不是无损 codec 或净速度数据。

### [Beyond Outcome Rewards: Step-Level Self-Distilled Policy Optimization for Deep Search Agents](https://arxiv.org/html/2608.12764v1)

§3.2 Table 1 对照同样本输入与证据/答案特权，teacher 更高成功与更少查询不是 student 可继承能力。§4.3 Table 4 固定 BC-Sub 50 步，原 GRPO 12.8，直接蒸馏 11.8，本文 step 调幅 14.5，同时平均工具轮为 37.5 对 36.1；额外 teacher 前向、证据合成、工具调用均计费。Appendix H 限 Qwen3-8B/英语/少数据；Ch33 已有 verifier 决定方向、teacher 只调幅的论点，但相邻的正 advantage 权重分支与本论文只调负轨迹的选择不同。局部结果不建立哪一方可通用，不重写成同一配方。

### [SCOPE: Subspace Clustering with Online Per-Head Top-K Estimation for Sparse Video Attention](https://arxiv.org/html/2608.12780v1)

§3 按 3D-RoPE 子空间估 K 分数，融合 Top-p 与固定底，再按簇规模给出 head 最低保留量。§4/Tables 1–2 与 Fig. 6 的纯 Top-p、固定底、动态底比较支持等 realized density 下更高 dense-reference fidelity；不把等稀疏率写成等 kernel 成本或感知等价。仅受测 Wan/HunyuanVideo 的 720p 文/图生视频，聚类、排序、mask 都计费。

### [Beyond Retrieval: Query-Conditioned Reuse of Long-Horizon Agent Trajectories](https://arxiv.org/html/2608.12847v1)

§§3.4、5.1–5.4/Table 1、6 对 2,391 个 WebArena/WorkArena/AppWorld 目标固定 DeepSeek-V4-Pro、top-5、已选单轨迹、状态和工具预算。写目标条件的步骤、需重绑实体和核验条件，而非整条直塞。作者三环境平均 62.3% 对 51.6%，在线 9.4k 对 18.4k token；建库与支持生成仍付费，不推自然长期历史、多条经验冲突或普遍默认记忆格式。

### [The Embedder’s Dilemma: LLMs Are Better, but at What Cost?](https://arxiv.org/html/2608.12875v1)

§§3.2–3.4、4.3、5/App. G：37 个任务的类别分工不能被总均分替换；小语料 82–415 篇可全部入 prompt 仅作诊断。H100 80GB 同硬件测速比较的是本地 2 个开放 Qwen3.6 与批量 encoder；API 单价对 GPU 租金是另一口径，不能混成闭源速度或生产成本倍率。规模、索引首段和并发 SLO 仍需另测。

### [Decoupled Contrastive Decoding via Expert-Aligned Drafting](https://arxiv.org/html/2608.12913v1)

§§2.2、3.1–3.2：共享历史上以匹配训练和近似两个 drafter 分解对照，扩大 proposer 仅某些位置改善，不代新在线轨迹。采用 expert-aligned proposer 加未改 CD verifier，目标是 vanilla-CD 分布，不是纯 expert。三组 8B 配置默认 EAGLE3 或 n-gram，四公开任务与固定预算；上下文、alpha、总显存与调度净收益不能外推。

### [Potential Applications of HBF in LLM Serving Systems](https://arxiv.org/html/2608.13127v1)

§§3–4：MoE 情节是 PD 分离 Qwen3-235B-A22B，H100-class 四节点、80GB HBM + 假设 512GB HBF/卡，DP attention + EP FFN，专家热度和跨节点走量左右容量收益；multi-model 情节独立，不能把两种倍率混合。新增副本和权重搬动需要容量与调度代价，非实际 HBF 样机延迟或稳定性。

### [TRAPSBench: Vision-Language Models Encode but Fail to Express Epistemic Restraint](https://arxiv.org/html/2608.13167v1)

§§3.1、4.3、5.2–5.5：只改对应的证据可得性，PECS 同时考可答正确与不可答拒答。三开放家族的探针与激活干预给出可读不等消费的局部证据，thinking 反应随家族变；封闭模型仅测行为。MuJoCo、judge 与题型限定，不能验证现实遮挡、闭源内部或物理安全。

### [When Should Multi-Round RAG Stop? Structured Stopping Judgments and Retrieval Reduction in Search-R1](https://arxiv.org/html/2608.13237v1)

§4.4 固定 Search-R1、检索器、语料和预算，按 question-group 选阈后冻结。§§5.4–5.5 在 800 确认题减少 77 检索（3.70%），EM 差 -0.625pp（95% CI [-1.250, 0]pp），只在预设损失带；69 个提前停中 27 个属定义下误停，验证精度 .9091 来自仅 11 个阳性状态。不能推出等质量、无误停或加 judge 后净降本。Ch76 已明确联合查验首次错误早停、暴露人口和调用/token，未再写。

### [When Local Variance Optimality Is Not Enough: RoPE-Aligned Q/K Rotations for Dynamic 4-Bit Quantisation](https://arxiv.org/html/2608.13365v1)

§§4–6、9 在四 Llama/Mistral checkpoint、GPTQ 权重和动态 W4A4KV4 下同对比三种旋转；pairwise-only 的短上下文 PPL 全部较差，组合只在预设 ±0.05 PPL 区间内满足判据。估计器优化 pooled 二阶矩，线上用逐 token 分组范围。有限插值不能单独证明哪一处致因，也不外推每头拟合、RoPE 外插、kernel 速度或别的位宽。

### [Context-Matched Distillation: Teacher Causality for Autoregressive Video Distillation](https://arxiv.org/html/2608.13391v1)

§§4.1–4.3、5.1、5.3/Table 4 比较双向 teacher、纯因果、额外已生成前缀及前缀噪声；Cosmos-Predict2.5-2B 另训 teacher/student，数据为作者生成/筛选视频及相机 DL3DV。当前片段不借未来帧或控制，前缀噪声是训练鲁棒手段；不证明任意实时可控、部署时延或无需额外训练。

### [LittleLearner: Language Models Under Pedagogically Controlled Knowledge Exposure](https://arxiv.org/html/2608.13545v1)

§§3.1.6、3.2–3.3：按年级条件筛选 88B-token 语料，CommonCoreText 参照上约保留 35% K–5、未保留较高年级，不认证整体无泄漏。5B Qwen3 类从头训练 8×B200、100 小时，同配方未过滤对照 BPB 和任务；语料领域/分布共变，少量后训和 ICL 对照不证明知识无法注入。

### [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/html/2608.13552v1)

§§3–4、§4.4：九个模型中五个走网页、四个本地生成，同一 player 转成各自控制格式；比较并未隔离接口、执行与生成模型各自效果。600 条人类成对判断支持评估排序的有限一致性，不能把 VQA judge 当物理真值，不推任意玩家或世界模型因果能力。

### [DIVE: Unlocking Self-Improvement in Frozen Language Models Through Diversity-Driven Skill Evolution](https://arxiv.org/html/2608.12486v1)

§Methodology 与 Tables 1、3：冻结模型，通过同一任务 verifier 反馈迭代多组外部技能，再联合挑组合；不能把技能文字成功解释成模型权重已更新。跨家族/尺度以及目标模型额外演化分列；候选演化、联合选择、生成排序均付费，比较只覆盖六个数学/逻辑任务，不给开放任务的持续改进保证。

### [ε-MemEvo: Adaptive Cross-Task Memory Transfer for LLM Program Evolution](https://arxiv.org/html/2608.12522v1)

§§3.4–3.5、限制：基于搜索状态选择跳过/轻提示/较强引导，给错策略时能回到不注入。作者的 leave-one-out 删目标任务记忆内容，但不重新冷启动门策略；共享 evaluator/种子程序只是预算对照的一部分。八个优化任务、两 backbone 与小记忆库，不推整个系统未见目标任务或门校准可在百条库中维持。

### [Scaling Automatic Research Agents via World Models](https://arxiv.org/html/2608.12564v1)

§§3.2–3.3、4.2–4.3/5.2–5.4：一小部分训练组让预测与真实执行都评分，单调回归校准偏差，再按误差方差融合代理和真实分支。理论改善依赖噪声与偏差模型；真执行锚、代理推理、重校和 held-out 真实执行仍付费。作者训练对照不是不再需要真实 sandbox、没有外部效应或科学发现；采训练系统瓶颈与 VLA 代理反馈证据，不采领域用例。

### [Dead Text or Binding Clause? Measuring and Restoring Constraint Influence in Black-Box LLM Dialogues](https://arxiv.org/html/2608.12599v1)

§§3–4、6：先把有效与撤销条款编成执行规范，用相同 token/重试预算比较无 ledger 的 verifier retry。等长度占位消融和直接删句的结果不相等，后者改布局，不能当条款增量影响。可解析代码的 checker 只给该类行为证据；复杂 adaptive ladder 未见额外收益，单域/文本位置选用限制泛化，不证明系统绝不执行撤销要求。

### [@skills: Attention is all you have](https://arxiv.org/html/2608.12610v1)

§3/Appendix E 把内容身份、保存来源和触发策略分作三档，未改 SKILL.md 格式；实现提案的路径/缓存不能自动带来同一权限、自动安全审阅或消费效果。§4 未给独立等预算部署对照，不能把作者估算的触发规模当普遍硬上限。只保版本化协议边界。

### [PIPES: Securing Agent Perception with Provenance and Priors](https://arxiv.org/html/2608.12789v1)

§3 把信息来源和允许陈述的作用域传给检查器，检查在 Agent 看到返回前发生；是否拒绝、删去、要求确认仍由策略决定。§§4.4–5 Tables 3–4 比较返回层与动作层控制，按切片固定比较人口和预算，跟踪良性任务能力；这仅支持多层防线，不推出完备防护、可移植安全保证或运行 SLA。只记录防御机制和评价边界。

### [When Your Agent Opens the Chat App: Agent-Controlled Search over Raw Chat Logs Rivals Structured Memory](https://arxiv.org/html/2608.12888v1)

§3 原文仍有 session/time/turn 结构，并维护 BM25、上下文窗口和排序，不能叫无需索引或零写成本。§4/Table 2 匹配 GPT-4o-mini 在 MemoryAgentBench 的准确定位及事实更新任务比较；原文读时调用、检索索引和运行预算不能与语义 writer 的预处理费用忽略地对比。离开归档可读和更新规则，不推完整记忆或低成本。

### [I-SDPO: Instance-Level Adaptive Self-Distillation Policy Optimization](https://arxiv.org/html/2608.12957v1)

§§3.2–3.6：GRPO 的同组奖励无差别时没有区分信号；按 prompt 的组是否有成功、是否存在 teacher 所需真值进行路由，不逐样本混两种目标。带偏差 teacher 的渐近限制是局部分析，不等全局收敛。§§4.1、6 仅 Qwen3-8B、同一可验证知识 suite 的对照，不以任何领域分数据此推广开放任务。

### [LycheeMemory V2: Efficient Long-Term Memory for LLM Agents via Semantic Segment-Level Consolidation](https://arxiv.org/html/2608.12990v1)

§§3.2–3.4、4.4 Tables 3–5 与 B.1：事件片段闭合才调用 encoder；历史消歧上下文不是新证据。LoCoMo/GPT-4.1-Mini 下 eager 花更多构建 token，固定窗口比完整方案少构建 token但多跳切片明显反退；不能把语义边界写成免费或一定更省。未终结片段的读取、状态增长和真实刷新成本需另验。

### [MergeOver: Post-Training Token Merging for Recursive Vision Transformers](https://arxiv.org/html/2608.13141v1)

§§3–6：SReT-Tiny-Distill 每阶段只合一次、维护反合并映射与 token mass 以便递归置换；ImageNet-1K 同模型下精度有损，GPU batch 1 吞吐下降但 batch 16 上升、激活峰值方向相同。单 ViT 原型不能拆分 pyramid/weight sharing 的因果，另测 ARM 也不是同一 GPU 性能；无重训不等选择、空间索引或 kernel 费用为零。

### [Capability Sheaves for Compositional Agent-Harness Repair: Controlled Quotients and a Real-Repository Stress Test](https://arxiv.org/html/2608.13228v1)

§§2、6–7、10：共享字段的精确 CSP 是验收，而非线性特征。20 个受控任务簇通过 quotient 消除陈旧中介表示，同样预算下 exact CSP 对照并不输；真实 160 个 issues 首个分数构造是常数，修订后 118 vs 116 仍无跨仓证据（p=.75），确认集保持封存。只保不变量和常数排序反证，不能称可部署通用修复。

### [CROP: Task Relevance via Counterfactuals for Selective On-Policy Distillation](https://arxiv.org/html/2608.13387v1)

§3 与 §4.1：原 prompt、保义改写、相关条件改变三份只重算同一个学生响应位置，消除部分纯措辞灵敏度，而不是给学生三个不同 rollout。等选择比例下比较随机/最低相关/其他 selector；验证 triplet、补 rescoring、拟合教师、所有回归均计费。两训练设置的聚合值不能证明普遍优于熵门或读出因果解释。

### [Reduced Matrix Multiplication: Input-Adaptive Matrix-Product Reduction for LLM Inference](https://arxiv.org/html/2608.13426v1)

§§4、6.2–6.3/Tables 8、16：保持模型权重，输入敏感地挑共同乘法轴的项；同 LLaMA 3.1 8B 分开试 attention 与 MLP，后者更敏感。单 A100、batch 1、保留 .8、文中三序列长度的 wall-clock 核验，不替代质量、并发或 decode SLO；选索引与数据访问计费，未推出训练/Serving 的普遍等价。

### [Algebraic Decomposition Theory for Transformer Length Generalization](https://arxiv.org/html/2608.13433v1)

§§3–4 对 typed monoid、整数群 wreath product 闭包与正则语言语法幺半群给出判定，时间口径与这个显式结构的大小绑定。§5 用受限 causal、去绝对位置的 GPT-2，在长度至 50 学习，再按 51–500 分段测试形式语言；所选任务上的强预测不是任意训练初态、RoPE 模型或真实长文本能实现这些程序的证明，也不从可表达推出可学性。

### [Decoding Task Progress from VLA Representations](https://arxiv.org/html/2608.13474v1)

§§3–5 的 π0.x 仿真证据读 normalized remaining time 及 held-out 任务/语言反事实；能预测停滞但 steering 不成功，预训练 backbone 已有信号也不等它是 policy 实际因果输入。监测器需要校准受试状态、人工接管和额外推理，不能推行动安全、实机或其他家族。

### [Privacy-Preserving RAG by Concealing Sensitive Information from External LLMs](https://arxiv.org/html/2608.12675v1)

§§4–5：本地轻量提取、映射同一个查询与证据实体，第三方生成器读替代文本。实验在相同微调设置的模型与生成 QA 上分别测用户可答和隐匿覆盖；后者并非 100%，不能由用户回答正确推未披露身份，组合上下文可重识别也未认证。映射表的保密、生成器接口、额外代价及明确隔离另验。

### [ERSkill: Evolving for Skill-Guided Adaptive Memory Retrieval](https://arxiv.org/html/2608.12720v1)

§§2–3.3 与 App. F：可组合检索原语、经验 trie 和双 frontier 分开探索/可用，路由随技能集共同训练。比较 A-Mem/MemoryOS 等与去掉演化/路由/双池的切片，Qwen3-Next-80B-A3B 和 GPT-5.4-nano 用 F1、BLEU 与 judge 测忆；不意味着任意用户记忆技能写入经过权限、可靠性或真实线上费用审核。

### [Spatial Memory Agent: Experience-Grounded Procedure Memory for Spatial Intelligence](https://arxiv.org/html/2608.12743v1)

§§3–4.3、4.6：在可验证环境反思得到 lesson，按语义和 retrieval outcome 校准的 TRS 排序；同一检索集合的 reward 同时供所有入选 lesson 更新，因此不是单张卡的边际因果贡献。五套件四冻结 backbone 及 RoboSpatial 单配置消融支持可选分支；训练写记忆、调用 verifier 和推理读库有代价，不能推实机安全、取消感知或开放部署。

### [Beyond Correctness: Benchmarking and Aligning Response Behaviors in Hybrid-Thinking MLLMs](https://arxiv.org/html/2608.12781v1)

§§3.2、4.2、后训限制：同 2,415 个 prompts、按两种模式配对、独立于任务是否答对的行为标签；任务正确性由另一个模型评、协议与 judge 相关，样本筛选也会影响维度。在所测配置 RL 降低但未消除失败，不支持推理档位加大就默认更合规范。

### [HiRoute: Hierarchical Routed Prompt Tuning for Safety Alignment of Large Language Models](https://arxiv.org/html/2608.12821v1)

§§4、5.3、7：冻结模型，先训 router，固定后用偏好训练共用软提示和风险专家；同几种开放指令模型与多个固定/路由 baseline 做安全及有用性评测，RTX 4090 双卡/固定 seed。误分类或复合风险会坏路由；不推风险分类可信、安全普遍提高或实际设置无需独立验收。仅记防御设计。

### [Semantic Steering for Controllable Generation: Tuning-Free Concept Erasure in Multimodal Diffusion Transformers](https://arxiv.org/html/2608.12829v1)

§§3、4.1–4.3：用目标与对比概念表征差作为受限文本支路控制，评估 SD3.5-medium 和 FLUX.1[DEV]，比较 tuning-free 其他方案及层选择，主要消融含风格/名人切片。推理期仍需读取和控制额外表示，不是从权重删除概念、任意新提示安全或训练配方。

### [Discovering Efficient and Explainable Communication Topologies for LLM-based Multi-Agent Systems via Causal Inference](https://arxiv.org/html/2608.12921v1)

§§3–5/Table 3–4：从离线边估值蒸馏边排序，投影到可执行子图；同 agent roles、图、prompt、temperature 重放约束，分开校准源。任务级边干预支持有限条件差异，辅助语义稳定信号不等真实信息因果流，去边可改变协作轨迹；离线评估、图生成、搜索及运行都付费。

### [Unifying Depth and Width Pruning for LLMs via Binary Knapsack Optimization](https://arxiv.org/html/2608.12953v1)

§§3、5.4、8：二元 knapsack 依固定重要性选择粗结构，再匹配剩余预算；声明的最优性仅对该代理/约束，不意味着同样参数量下最强能力或任何硬件最快。六对照含纯宽、纯深，消融绑定多个模型与任务；不同 MoE 专家重要性未做，搜索、校准与真实显存/延迟回归另计。

### [Generative Universal Multimodal Retrieval with Dual-role Identifiers](https://arxiv.org/html/2608.12987v1)

§§3、5.1.3–5.1.4、5.4–5.5：首 token 区分模态，RRQ 序列作生成 ID；忽略顺序的相同成分给受约束 beam 一个检索先验，不是免索引。在 M-BEIR 等受测数据，base 消融与 dense reranker 表分开，多阶段混合结果不能归 ID-only；召回、beam 宽度、生成费用与候选池增长需另验。

### [EviReform: Evidence-Guided Query Reformulation for Multi-Hop Graph Retrieval](https://arxiv.org/html/2608.13006v1)

§4.1/App. A.2/§8：先辨认已找证据及原问题中未解析关系，残余 query 与原 query 提供分别归一的源信号；匹配 retrieval count 的原 query 重复控制，与缺改写消融区分多查一轮和按证据补缺。英语三数据、单建索引/各一，图错边、错误余缺和社区索引重建仍需单测，不能认定整条证据链真实完备。

### [Spatially-Grounded Text-to-Video Generation via Inference-Time Gradient-Free Optimization](https://arxiv.org/html/2608.13037v1)

§§3、4.1、4.4：closed-form 只对替代目标成立，再在指定早期块、去噪步内注入；与梯度路线/不下约束对比，定位与 VBench 分项分别读。额外注入、控制稳定性、跨视频拓扑和可比 GPU 时延未普证；不能从免 backward 推没有开销、任意时间控制或世界状态正确。

### [BoardroomAI: Dependency-Aware Human-Steerable Multi-Agent Deliberation through Evolving Decision Graphs](https://arxiv.org/html/2608.13046v1)

§4.1 和定向试验：编译为有类型图操作前须确认，依赖影响算法与穷举在 600 个生成图上对照；12 个小 pilot 里 6 可完成、6 abstain，说明传播集合正确不保证足够重做决策。合成图、完整依赖和参考标签不等真实协作；图编译/验证、再算和待人工处置均付费。

### [H2R-Bench: Benchmarking Human-to-Robot Manipulation Video Generation in World Models](https://arxiv.org/html/2608.13049v1)

§§3–4/App. B.2、D：11 模型、两种目标本体、六类任务；能用视频的系统与只用帧的系统 native 接口不同。作者同一 Seedance 视频 vs 九帧条件诊断该混杂，不能把全排行榜归生成模型本身。视觉接触/目标达成不验控制器、真实力学或下游政策，样本范围/标注成本明示。

### [EgoMonth: A Month-Level Egocentric Video Benchmark for Long-Term Spatiotemporal Memory](https://arxiv.org/html/2608.13113v1)

§§3–5/App. G：20 人同源连续 20–120 天，四选一直接按 key，不依赖 LLM judge；三位非制题标注员看完整视频作参照，并分别看 macro task 与总题分。模型输入采样和观看预算未天然匹配，答题失利不诊断某个记忆结构或开放式交互；支持按跨期定位关系验收。

### [SkillShapley: Boundary-Adaptive Shapley Valuation for Skill Step Attribution in LLM Agents](https://arxiv.org/html/2608.13173v1)

§5.1 与 App. B：SkillsBench 的技能按语义段划成 players，恒定保 frontmatter，适应采有边际贡献的 coalition；奖励分档和近似可加只是所测现象。分段、候选执行与 reward 选择均付费，不能用分值作任何任务中可删步骤或安全策略的唯一授权。

### [GEM: A Generative Embedding Model Bridging Reasoning and Retrieval](https://arxiv.org/html/2608.13200v1)

§模型/实现、Tables 1/4 与限制：Qwen3-4B 先生成查询说明，再从专门 token 得到索引空间向量；同训练数据下 embedding-only 对照，再测 hard queries 数据贡献，ReasonIR 转录基线不是完全同环境复跑。先生成会增加延迟，闭源或 >7B 等测试未做；不推广所有短语义检索都应升级。

### [HPSD: Hybrid-Policy Self-Distillation for Text-Image-to-Video Diffusion Models](https://arxiv.org/html/2608.13205v1)

§§3、4.1–4.3、5：同 TI2V 系列以首帧/增强 prompt 作 teacher 条件，学生只见原 prompt，用锚后短程重采匹配当前访问状态；约 50K prompts 的 WAN 等组、去子轨迹/改长度有对照。辅助 LLM/T2I、取锚和速度监督增加费用；reward 评价的收益不代表无条件真实视频质量或可任意使用未来首帧。

### [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/html/2608.13226v1)

§§3–4/Table 4：近似 optimal transport 用 feature/spatial/temporal 关系及容量选 token，目标不同于最远点多样性；比较 GS-Reasoner/VLM-3R 上现成 pruning 与删除各 cost 的同样保留比例。近似搜索、几何特征与 token 压缩都耗时，有限空间问答质量不能证明任意视频无损或真实动作安全。

### [StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems](https://arxiv.org/html/2608.13317v1)

§§3–4、6/App. B：Procrustes、norm 和共享词锚校准而非随意拼不同 hidden state；四 Agent、四模型/两家族比较离散和其他 latent 路线。选参依赖具体基准与共同词锚；省可见 token 不代表更少数据、可解释、能避免权限问题或异构任意可用。

### [RippleMem: From Isolated Retrieval to Associative Recollection for Long-Term Agent Memory](https://arxiv.org/html/2608.13334v1)

§§3、4.3：以事件图保留锚，沿语义/结构关系增量检索补证；LoCoMo/LongMemEval 的文本对话及 GPT-4.1-mini 选择/生成，judge 脆弱性、构建与读取成本分列。没有工具执行或新事实授权，事件与边并非原始证据，应继续核对两侧来源。

### [When Is a Task Vector Enough? An Empirical Theory of Implicit Multimodal ICL](https://arxiv.org/html/2608.13385v1)

§4.1 与 §5.1：合成任务只改变样本参考对 query 的依赖，保持格式与基础规则；加性向量拟合某层表征不等恢复显式 ICL 行为。三个开源 VLM 和自然 VQA 四基准 16-shot 扩展，不证明普遍内部算法或一定能在未见模型上低成本选出最优干预。

### [Attention from Action, for Action: Emergent Visual Bottlenecks for Policy Learning](https://arxiv.org/html/2608.13422v1)

§§3–5、7：冻结 DINOv3 表征上学 query 读出 ROI，对比无 crop、固定运动事件 crop 等；实机三任务背景/光照切换为有限受控结果。示教必须覆盖足够空间变化，模型自选 ROI 不提供遮挡下可知性、控制器安全或任意 sim-to-real；额外学习和完整 rollout 都需结算。

### [Synthetic Persona Pretraining: Alignment from Token Zero](https://arxiv.org/html/2608.13482v1)

§§2.2、3、D.1.4：训练文字附带经规范约束的反思，再在后训练把指定 persona 绑定到助手；需比较起点、后训练混合、累计 token 和继续训练的效应，不把变化归单因。小模型的答案显示位置偏差最高近 95% 需单独处理；单个发行版、作者 rubric/继续训练均不足以保证真实行为或规避稳健性。

### [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/html/2608.13489v1)

§方法与 §6：给定初观察与已知两臂动作，给每只臂独立几何编码，另以深度和 object consistency 监督补缺；few-step 蒸馏与控制/质量另验。WorldArena/RoboTwin、Track 2 只测 Adjust Bottle，排名不能认证实机、跨本体、其他动作或开源状态。

### [AutoDesign: Meta-Harness Optimization for Long-Horizon Agentic Design](https://arxiv.org/html/2608.13560v1)

§5.2.1/Table 4：对相同基础组合比较 attach harness 前后，七个实际完成配置不能当作全选项均有成功输出；评价依赖设计 rubric 与任务分布。结果只支持迭代 harness 在当时任务的变化，不支持普遍自治或无额外开发与推理费用。

### [When Explanations Betray Backdoors: Black-Box Auditing for Language Model Classifiers](https://arxiv.org/html/2608.12623v1)

§§4–5：先以 clean calibration 校准解释与输入的表面 grounding，再只对到达第二层的人口单独核证据一致性；多次查询有费用。两种 7B backbone、五个文本分类数据和有条件校准误报率的结果支持一个防御告警信号。压力测试仍不能闭合适应性差距，词面一致也不认证语义或模型没有后门。不披露测试攻击操作。

### [Keep, Customize, or Exit: Default Design and Token Pricing in LLM Reasoning Services](https://arxiv.org/html/2608.13315v1)

§§II–IV：单个服务者面向代表性用户、固定类别、无服务排队，用户可留默认、改额度或退出。若使用默认没有额外便利收益，模型中默认值不独立改变最终额度；有便利收益才出现接受域。两 8B 推理模型五基准只用于拟合 accuracy-token 曲线，不估真实用户便利度或流量、资源争用和成本，因此不指导生产费率。

### [The data geometry of masking diffusion: Certified-optimal schedules via unmasking growth complexity](https://arxiv.org/html/2608.13520v1)

§§3–5、Prop. 2、Thm. 2 使用 log-reveal-odds 的分段揭示路径，将局部 UGC 控制到离散化 KL；通过耦合揭示轨迹的 posterior KL 增量来估计 UGC，加置信宽度再给迭代数证明。对好坏分段的比较仅是所选 partition/oracle 与初始化、终止贡献受控的 KL 目标；采样统计需要已知矩界与 exact Bayes denoiser，固定数据矩的理想保证不转成已训练 neural scores 或额外估计后的实际 wall-clock。题签中 08-24 来自 [v1 TeX](https://arxiv.org/src/2608.13520v1) 的动态 `\today`，不是发表证据；同身份唯一 v1 与 DOI 组合日期另记。

### [Do LLMs Beat Nash? Testing Decentralized Coordination in Self-Play Multi-Agent Games](https://arxiv.org/html/2608.12547v1)

§IV：独立实例、独立 seed、同时出手，同一模型身份而非共享动作记忆；两人七种 matrix 家族与四人及以上队列分开看。局部高于所选 Nash 基线不等可部署协调或人人同解决方案，大组/较多行动退化也不能推实际多 Agent 都需要中心化；未试持续博弈和工具副作用。

### [Training Under Challenge: Executable Certificates and Challenge-Closed Optimality for Neural Networks](https://arxiv.org/html/2608.12655v1)

§§7–9、13.4、14：局部可行替代必须重放完整目标，找到低值只证明至少存在这份 gap；没找到只能对已声明搜索预算/族作判断，只有额外覆盖桥接才给上界。同 checkpoint 的不同后续优化和有已知 optimum 的 ResNet-18 例子与任意深网不等价；额外搜索、比较及独立回归都付费，不把稳定 loss 误称证书。

### [Federated Compositional Muon Optimizer for Matrix-Wise Models](https://arxiv.org/html/2608.12710v1)

§4–5：组合内外层梯度跟踪与正交化，两个实现分别测带/不带方差约简；其 ε-stationarity 结论绑定非凸、非 IID 和已给 smoothness/噪声假设。鲁棒联邦及风险敏感元学习对照不验证普通全局 Muon 训练、 GPU collective 代价、Transformer pretraining 或生产收敛。

### [Error-Aware Reverse Auction Mechanism for Large Language Model Routing](https://arxiv.org/html/2608.12719v1)

§§3–4/App. D：模型提供端申报预计成功概率和成本，中心的评价也可能带误差。BIC 与福利损失界受其支付规则、先验和噪声模型限制；模拟五 seller 同 RouterBench 11 模型的路由历史回放分列，未验实际卖方策略、排队、真实定价市场或带 SLO 的在线部署。

### [Momentum as Residual-Driven Multiplier Correction for Deep Learning Optimization](https://arxiv.org/html/2608.12925v1)

§3.2–3.3 Theorem 1 在指定二次罚和子问题近似下保留残差校正得到变量变换下的 Nesterov-type；删校正退回 heavy-ball，几何选择由另一子问题决定。§5.2–5.3 的监督视觉、语言及 RL 指标与 ViT/CIFAR 消融不证明泛 Transformer 动量天然同一全局 ADMM，亦未核总 GPU 资源优势。

### [Comment on Modeling rapid language learning by distilling Bayesian priors into artificial neural networks](https://arxiv.org/pdf/2608.12974v1)

[原文](https://doi.org/10.1038/s41467-025-59957-y)在同架构下比较 MAML 初始权重与随机初始；评论 exact v1 PDF pp. 2–8/Figs. 1–2 查看继续训练、未见串与 EOS 长度外推。有限步良好初始化可诱导偏好，但 CE 无法因此自动得到显式先验，前 25 个高频串 F1 也不能批准未见长度覆盖。评论所示正式语言结构、次级目标与早停并非证明一切 MAML 不得 Bayesian 解释；原作者文章未撤回。

### [Beyond Handcrafted Security: Towards Self-Evolving Defense for LLM Agents](https://arxiv.org/html/2608.12977v1)

§§5.2、5.4/A.2 的作者实验比较静态防御和无防御基线、匹配同一修订预算与多个选择模型；同一防御在不同切片可能表现不同，离线评价不能签发自主防线升级、任意 tool/SLO 或跨域适应性结果。只记录两种防御边界、受限证据与人工验收责任，不提供攻击生成、运行或绕过流程。

### [Reconcile Once, Write Anytime: A Trust-Tiered Librarian and a Multi-Agent Writer for Drift-Free, Point-in-Time Research](https://arxiv.org/html/2608.12984v1)

§数据、质量 gate 与 Limitations：把发行方身份、时间点、指标定义固化在库而非在每个写作任务内处理，缺证据不能用未来 snapshot。所报四报告/七 cutoffs 是同一英语域、SEC 等固定来源上的回放，22 个 gold tier 对照及定向注入不能证任意访问无泄漏、可信度真值或全部数字正确。只保证据边界，不采财经结论。

### [VALG: An Agentic System for ML Theory Research and Demonstrations on COLT 2026 Open Problems](https://arxiv.org/html/2608.13060v1)

§§3–5：固定 theorem contract 与 proof graph，只有设定自身阻塞才建有源关系的 relaxed branch；九次 case 中两次作者内部定稿同原问题范围，其余仅限制方法、特例或条件结论。保持任务原范围比生成更多论据重要；内部定稿不是独立形式验证或已解开放问题。

### [Sampling Luck Masquerades as Allocation Gain: Auditing Test-Time Budget Allocation for Neural Combinatorial Optimization](https://arxiv.org/html/2608.13087v1)

方法、确认试验与 §VII：uniform TSP-100 三 solver 在同一结果表分配并评估测出 2.2–2.6%，独立采样后不可区别零；混合分布有预注册确认，但 11.5% 主估计未收费 probe。探索组收费 20 样本后增益仅对两配置保留，robust POMO 负控制不见相同收益。三个 shift 点不构成连续 scaling 定律或生成服务 E2E 性能保证。

### [FIRE-VLA: Failure-Informed Self-Evolution for Vision-Language-Action Models in Autonomous Driving](https://arxiv.org/html/2608.13395v1)

Training comparison、Evaluation protocol、Limitations/App. A：同 Qwen2.5-VL-3B SFT 起点、150 updates，教师仅训练期看未来，student 项与 GRPO 仍按各自权限。保持 6,019 条 scene-disjoint 的配对，四次随机抽样中严重尾失减少的主证据不是单次平均通用改进；每配方仅一次训练，teacher forward 额外收费，未核实时闭环或实车安全。

## 5. 缺口与下一步

补窗无尚可执行的待办。下列是定点重开条件；终态保留项不用于正面证据、Books 或无遗漏断言。

- 外部保留项：Hunyuan 动态目录保持停止；Meta FAIR、Kimi、ERNIE、MiMo 的历史日期索引有缺段，见[来源记录](../_sources/daily-20260815/SUPPLEMENT_20261121.md#机构原发布与排除校准)。取得可获准使用、覆盖本日的官方归档后定点恢复。不能据此判零命中、完整覆盖或采用书稿结论。
- 日期保留项：[Anthropic Multiagent](https://www.anthropic.com/research/multiagent-systems)当前正文有后期修改，原展示 08-13 与机器 00:00Z 未取得独立时刻验证；暂不作 08-14 的新候选，恢复同时需要当时创作者首发时刻及与当日版本相符的可用安全摘要。
- 日期保留项：[MARCH](https://arxiv.org/abs/2608.12435v1)、[LoKiFormer](https://arxiv.org/abs/2608.12419v1)等较早提交项，以及[长音频公平性](https://arxiv.org/abs/2608.13624v1)、[Tail-Aware OPD](https://arxiv.org/abs/2608.14728v1)等较后登记线索，当前日界组合跨日；[具名记录](../_sources/daily-20260815/SUPPLEMENT_20261121.md#论文筛选与日期保留)列明复核范围。这些记录不用于候选、正面结论或 Books；如获官方日公告身份或作者有明确归属日的首发正文再定点重开。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

原 GLM-5.3 候选行、日期、评分、链接及 §4 有效证据逐字保留；原复核见[冻结原稿](../_sources/daily-20260815/baseline-before-supplement-20261121.md#6-复核)。独立复算补窗 71 个精确 arXiv v1 的日期边界，核对两项 Qwen 制品事件、标准审阅、纠错例外及代表性排除。Ch28、Ch33 的实际新段、相邻论证及 Review notes 经独立写后验收。细节见[独立终审记录](../_sources/daily-20260815/SUPPLEMENT_20261121.md#独立终审)。
