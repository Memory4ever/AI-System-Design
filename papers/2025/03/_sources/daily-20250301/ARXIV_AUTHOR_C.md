# 2025-03-01 Daily：arXiv C 批作者证据

**身份与状态：** 作者 C，首审交接；准入、证据与 Books 处置均待非作者独核。本文不是日报，也不是通过收据。

**窗口与来源：** 2025-02-28 北京时间。[历史 cs/new 官方榜镜像](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)，本机快照 `/tmp/asd-20250228-cs-official.html`，题摘抽取 `/tmp/asd-20250228-cs-identity.json`。编号为提取顺序：New #1–477、Cross #478–531、Replacement #532–870。仅核指定项和 #336–531 同主题查漏；#433 不属本批，不接管其他来源和 Replacement。

## 首批独立准入校准请求

1. #336 [FlexiDiT v1](https://arxiv.org/html/2502.20126v1)：固定去噪步成本 → 同一 DiT 权重按步切换 token 粒度和适配器 → 在步数之外再分配每步计算。待对照同规模静态骨干、CFG、FLOPs 与实测延迟，核验更早同核心原件。
2. #339 [Finite State Automata Inside Transformers with Chain-of-Thought v1](https://arxiv.org/html/2502.20129v1)：CoT 的准确率差异不说明内部算法 → 受控群状态追踪中定位区分状态的晚层 MLP 并测试中间步骤和长度扰动 → 可检验 CoT 是否用作逐步状态更新，而不把自然语言 CoT 宣称为忠实解释。7 月 ACL 版晚于本窗；更早同核仍单查。
3. #461 [PhantomWiki v1](https://arxiv.org/html/2502.20377v1)：固定 benchmark 既易泄漏又混合找证据与用证据 → 可按需生成同一事实库及可执行问答、独立扫语料规模和查询复杂度 → 评价可分离 retrieval 和 reasoning 的压力。待核作者项目/会稿公开历史及两轴混杂。
4. 对照排除/待证：#357 [Re-evaluating Open-ended Evaluation](https://arxiv.org/abs/2502.20170) 机制符合准入，不因仅属评测排除；[ICLR OpenReview 记录](https://openreview.net/forum?id=kbOAIXKWgx) 有更早同核线索，查有日期的公开正文后再定归属。#417 M^3Builder 属医疗影像领域应用，不因 Agent 标签进入项目。#467 仅保留题名、身份以及防御边界；不读取操作材料。

请主协调指定独立人先核这组正负对照，特别是局部/负面结果是否被误排、首次公开是否误作提交日期。未收到回执不写通过。

## 日期与审阅口径

- 快照〈Showing new listings for Friday, 28 February 2025〉及 New 段是作者对下列 v1 的直接公告依据；当前 arXiv 页的 02-27 UTC 是提交记录。按 [当时 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，东部周四 20:00 公告批对应北京时间周五 09:00；使用榜日 02-28，不把排程当成每篇精确公开时刻。作者只对具体早稿线索定点追踪，未声称排除全网。
- 下表状态只指作者阅读了该深度的必要原件；不替代独核。Books「拟整合」是提案，主协调核差额及实际写后才能替换为「整合」。凡未给出真实服务协议的数字，不当作成本/SLO；论文性能未披露的配置为 Not Disclosed，不统一补猜。均未跑源码或复现实验。

## 可复用 §3：指定条目

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books 决定（作者拟议） |
| --- | --- | --- | --- | --- |
| [#336 FlexiDiT](https://arxiv.org/abs/2502.20126v1) | 2025-02-28 | 共享去噪网络的可变 patch 粒度让单步预算成为独立调度维；3+2+2=7 | 深入完成，待独核 | 拟整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [#339 Finite State Automata Inside Transformers with Chain-of-Thought](https://arxiv.org/abs/2502.20129v1) | 2025-02-28 | 群任务把 scratchpad 的状态表征和长度外推分开验收；2+1+3=6 | 标准及反侧补读，待独核 | 仅报告：Ch8 已区分中间状态可读、被使用与可靠外推；受控实例不升级此结论 |
| [#356 Accelerating Model-Based Reinforcement Learning with State-Space World Models](https://arxiv.org/abs/2502.20168v1) | 2025-02-28 | S5 scan 解共知序列的模型训练串行，训练特权低维目标不改变部署输入权限；3+2+2=7 | 深入完成（模拟证据），待独核 | 拟整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#dynamics-表示从压缩状态到结构化转移) |
| [#361 An Extensive Evaluation of PDDL Capabilities in off-the-shelf LLMs](https://arxiv.org/abs/2502.20175v1) | 2025-02-28 | 在动作、问题和 plan 层拆零样本 PDDL 的语法、可解性及语义正确；2+2+2=6 | 标准完成，待独核 | 已有覆盖：AGENT-PLANNING [Ch79 可行性检查](../../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器) |
| [#367 Highly Parallelized Reinforcement Learning Training with Relaxed Assignment Dependencies](https://arxiv.org/abs/2502.20190v1) | 2025-02-28 | 用生产/消费匹配控制解耦采样的新鲜度，展示吞吐和达阈时间可显著分叉；3+2+2=7 | 深入完成，待独核 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36 异步训练](../../../../../books/part-04-training-system/36-distributed-training.md#异步训练必须分开-throughputfreshness-与-objective-ownership) |
| [#372 Granite Embedding Models](https://arxiv.org/abs/2502.20204v1) | 2025-02-28 | 技术报告披露相似度分布蒸馏、目标域适配及 sparse 词权重约束；2+2+2=6 | 标准完成，待独核 | 仅报告：多路线训练经验，未隔离到足以替代一般选型规则 |
| [#388 Attention Distillation: A Unified Approach to Visual Characteristics Transfer](https://arxiv.org/abs/2502.20235v1) | 2025-02-28 | 把跨图 attention 输出作拟合目标，经 latent 梯度施加参考外观约束；2+2+2=6 | 标准完成，待独核 | 仅报告：方法例，不新增对任意生成器成立的可控性规则 |
| [#390 FineReason](https://arxiv.org/abs/2502.20238v1) | 2025-02-28 | 可执行解树分别判定状态还能否求解及下一步是否合法；2+2+2=6 | 标准完成，待独核 | 仅报告：受控过程评测正例，不以单个训练设置改写能力定律 |
| [#398 Do computer vision foundation models learn the low-level characteristics of the human visual system?](https://arxiv.org/abs/2502.20256v1) | 2025-02-28 | 45 个模型的人类心理物理对照发现低层表征不与高层迁移能力等价；2+1+2=5 | 标准及负面结果补读，待独核 | 仅报告：受控 encoder readout 特异诊断，不外推人类等价 |
| [#399 LLM as a Broken Telephone: Iterative Generation Distorts Information](https://arxiv.org/abs/2502.20258v1) | 2025-02-28 | 固定起点对照多轮回译重写，测出后继模型只消费前轮输出的内容漂移；2+2+2=6 | 标准及反侧补读，待独核 | 仅报告：作为 AGENT-CONTEXT 的受控例，不独证所有多 Agent 链 |
| [#401 Vector-Quantized Vision Foundation Models for Object-Centric Learning](https://arxiv.org/abs/2502.20263v1) | 2025-02-28 | 区分给 slot 输入提供物体偏置与给 reconstruction target 去纹理噪声；2+2+2=6 | 标准完成，待独核 | 仅报告：离散目标并不单独保证持久物体 ID |
| [#403 Large Language Models as Attribution Regularizers for Efficient Model Training](https://arxiv.org/abs/2502.20268v1) | 2025-02-28 | 用黑箱教师的全局归因作小模型残差风险之外的正则，而非蒸馏输出标签；2+1+2=5 | 标准完成，待独核 | 仅报告：收益受有意义表字段与教师先验质量约束 |
| [#410 Conformal Tail Risk Control for Large Language Model Alignment](https://arxiv.org/abs/2502.20285v1) | 2025-02-28 | 用人评校准分位数加权的总体尾险，将自动评分器用作筛选而不当真人标签；3+2+2=7 | 深入完成，待独核 | 拟整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [#415 Judge a Book by Its Cover](https://arxiv.org/abs/2502.20295v1) | 2025-02-28 | 用整本文字加极少视觉锚点降低多页 OCR 后处理开销，将跨页共享特征作为可测假设；2+2+2=6 | 标准完成，待独核 | 仅报告：稀疏视觉输入的条件性工程样例 |
| [#434 Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models](https://arxiv.org/abs/2502.20332v1) | 2025-02-28 | 对同构换词的短规则给出角色抽取、模式归纳、具体词回填的可干预分解；3+1+3=7 | 深入完成，待独核 | 拟整合：WORLDVIEW-LLM-INTELLIGENCE [Ch8](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [#442 Sparse Auto-Encoder Interprets Linguistic Features in Large Language Models](https://arxiv.org/abs/2502.20344v1) | 2025-02-28 | 用最小对照/反事实以及双向干预，分开 SAE 可读性与输出可控性；2+1+3=6 | 标准及反侧补读，待独核 | 已有覆盖：WORLDVIEW-REPRESENTATION [Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [#461 PhantomWiki](https://arxiv.org/abs/2502.20377v1) | 2025-02-28 | 去污染的动态生成与可执行真值允许分扫资料体量、题目逻辑难度和检索预算；3+2+2=7 | 深入完成，待独核 | 拟整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [#463 Multi-Agent Verification: Scaling Test-Time Compute with Multiple Verifiers](https://arxiv.org/abs/2502.20379v1) | 2025-02-28 | 固定候选生成后可另扩审查维度，二值批准聚合使异质验证者可以比较；3+2+2=7 | 深入完成，待独核 | 拟整合：AGENT-REFLECTION [Ch80](../../../../../books/part-07-agent/80-reflection.md) |
| [#477 Sim-to-Real Reinforcement Learning for Vision-Based Dexterous Manipulation on Humanoids](https://arxiv.org/abs/2502.20396v1) | 2025-02-28 | 合成任务细分专家再蒸馏共同策略，分离环境拟合、探索、视觉接口三种瓶颈；2+2+2=6 | 标准（模拟部分），待独核 | 仅报告：任务依赖消融，不作为真实设备可靠性证书 |

## 可复用 §4：指定条目证据

### [#336 FlexiDiT v1](https://arxiv.org/html/2502.20126v1)

§3.1–3.4 的粗/细 patch tokenizer 和末端投影适配共享 transformer，分 patch 的 LoRA 参与少量再训练；默认以更粗 patch 处理靠前高噪声步，细 patch 补细节，亦可在 CFG 两支分配不同算量。§4.1 Fig.6 对比固定 DiT、不同弱步比例和总步数：ImageNet 条件生成在约六成预算附近保同量级 FID，粗步再多开始退化，CFG 最优值随 schedule 变；§4.2–4.3 对照 T2I/T2V，视频「最多 75%」是特定作者配方的 FLOPs。§4.4 Fig.9 为 H100 SXM5、batch 2、torch.compile 的**单步**测量，不是完整文本编码、去噪、解码、排队的 P95；所有实验不共享统一 dtype/服务 concurrency，未据此称净服务加速。Ch24 拟写：在比较减少采样步与更换生成范式时单列「每步内部 token 粒度」，把质量回归、CFG 校准、再训练及完整延迟写成采用条件。

### [#339 Finite State Automata Inside Transformers with Chain-of-Thought v1](https://arxiv.org/html/2502.20129v1)

§3 用受控群乘积跟踪状态，对比答案-only、CoT、LSTM 等结构；§4.1–4.4 用 clean/corrupt activation patching 找晚层 MLP，并用同状态不同历史的 neuron-set compression、异状态的 distinction 分开量化；跨群补例是类似证据而不是验证任意自动机。Fig.5 给出输入操作与上一步状态的注意模式；读出、patch 局部效果不等于整个电路唯一。§5/Table 1：训练长度 ≤20 的 NoPE CoT 不能像 LSTM 那样可靠推到更长序列；跳步/噪声依赖相应训练分布。Ch8 已要求中间表示、因果使用和 OOD 分开，故原文作为具体受控例；7 月 [ACL 终版](https://aclanthology.org/2025.acl-long.668/)不替换 v1。

### [#356 Accelerating Model-Based Reinforcement Learning with State-Space World Models v1](https://arxiv.org/html/2502.20168v1)

§III-B/IV-A–C：Dreamer 家族的 RSSM 时序递归是训练瓶颈；给定回放中的整段输入，S5 的关联 scan 并行求状态，在线想象仍依赖前轮状态/动作。训练以低维特权状态替代重建高维观测，不把该状态当作 policy 部署时的输入。§V-B/C/E，模拟比较 RSSM/Dreamer 家族和 model-free 基线，单独对比 recurrent 与 parallel 执行；作者报告 world-model 训练最高约 10×、总体最高约 4×，不是同一速度数字，训练任务/训练设置不可用实机配置代填。预测 horizon、reward 重构和训练分布仍限制收益；不取真实控制实施。Ch25「Dynamics 表示」现有状态转移语义下补差额：有已知输入的 teacher-forced 动态拟合可并行，不给 unknown-input closed-loop rollout 同样的加速资格。

### [#361 An Extensive Evaluation of PDDL Capabilities v1](https://arxiv.org/html/2502.20175v1)

§2.1–2.6/Fig.1：20 个现成模型、7 系列，分别由自然语言生成单 action/问题、由给定域和问题生成计划。Action 基于 32 原始指令及改写共 160；problem 对 Planetarium 随机抽 13,203 对，用 parse、planner solvability、语义等价分开汇报；计划检查不把合法语法或可解的**另一个**问题算作正确。模型/域/长度间差异明显，放宽模型尺寸不构成稳定的零样本正确保证。继承数据、采样和外部求解器的覆盖边界；没有评估现实世界计划执行。Ch79 已把 planner 的可行性检查同输入模型的真实性、外部验证分开，此为静态对照。

### [#367 TianJi v1](https://arxiv.org/html/2502.20190v1)

§2–3 把 actor 与 learner 的点对点 assignment 改为事件驱动数据依赖，以样本生产/消费调节分发和 staleness；与 ApeX 基于全局优先树的路径并非同一修改。§4.1–4.3、Fig.4/消融：8 CPU 机上的 CartPole on-policy 以平均 reward 300 为阈，较 RLlib 最多 4.36×；8 节点 off-policy 的 Pong 对 XingTian 报吞吐 7.13×、到阈约 1.6×，不能把前者贴作收敛提速；阈值、任务、算法和 worker 数均不可换口径。生产/消费平衡对局部训练有效，不证明 LLM RL 的重要性权重、版本一致性或普遍收敛。Ch36 已实质区分 throughput、freshness、objective ownership，以及 rollout/update 所需的 policy identity，报告保留早期测量实例。

### [#372 Granite Embedding Models v1](https://arxiv.org/html/2502.20204v1)

[IBM Granite 3.1 公告](https://www.ibm.com/new/announcements/ibm-granite-3-1-powerful-performance-longer-context-and-more)的 2024-12-18 产品发布覆盖四个 dense 配置，不重计模型发布。v1 §3–6 的额外技术披露是弱配对/硬负例采样、12/6 层 dense 的教师相似度分布蒸馏，以及以 max pool 形成稀疏词权并用稀疏目标控制代价；§7 分英语/多语、公开及内部检索评测，最长 512 token。等规模的公开对比不等同全局胜出，内部任务不能替代独立分布，跨 recipe 改了数据/教师，非单因素归因。只计本窗报告的具体方法差异。

### [#388 Attention Distillation v1](https://arxiv.org/html/2502.20235v1)

§3.2–3.5：用目标 query 与参考 KV 合成目标 attention，把本次 attention 与目标的 L1 差经梯度传回 latent；内容项限制结构改动，采样可用同一损失作指导。§4.1–4.3 比较直接特征替换类及 style/appearance 传递、纹理任务；固定 50 去噪步的 optimizer 对照和用户偏好支持部分视觉收益，较强引导可能牺牲内容，且每步反传和 VAE 处理并非免费。作者的采样加速参照是其迭代优化，不是无指导 diffusion serving；未把审美偏好外推为整体生成质量。后续 [CVPR 官版](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_Attention_Distillation_A_Unified_Approach_to_Visual_Characteristics_Transfer_CVPR_2025_paper.html)不回写 v1。

### [#390 FineReason v1](https://arxiv.org/html/2502.20238v1)

§2–4 将 Sudoku、着色、Game of 24、逻辑网格拆为带 ground truth 的搜索树，区分还能达到解、沿可行分支前进、从死路回退；比较 o1、Gemini Flash Thinking、一般模型，E2E 排序不稳定，部分模型接近猜且对难度敏感。§5 的 math-only 对照及混合比例/规模分析表明在指定训练模型与预算下，混合组 GSM8K 可到 87.4；跨任务最高改善不证明 puzzle 数据普遍比同成本数学题好，也不验证模型自然 CoT 忠实性。成本包括造树、评分与生成，输出格式和题类覆盖有限。后续 ACL 稿不替换 v1。

### [#398 HVS 对照 v1](https://arxiv.org/html/2502.20256v1)

§3、§4.1–4.4：对 45 个视觉/foundation/generative encoder 给相同心理物理刺激，评估对比检测、遮蔽和超阈值恒常等 9 类，用表示差异映射人类实验趋势；不能当作重新测了 45 名人类或天然对齐。DINOv2 在作者综合指标最接近，遮蔽较一致，但低对比敏感度、跨空间频率曲线偏离且模型间差异大。现有表示评测应按下游需要验局部弱信号，作者结果不能隔离训练目标/数据/架构因果，亦不替代真实图像鲁棒性证据。

### [#399 Broken Telephone v1](https://arxiv.org/html/2502.20258v1)

§3–5，BookSum、ScriptBase-alpha、News2024 各抽 150 篇、每篇约 100–200 词；单模型双语、双模型和多语链逐轮将前一生成回译并与起始文档比较。BLEU/ROUGE、语义与 FActScore 各有测量权限，回译的表面差异并非都属事实错；温度/约束提示只在 News2024 30 例子集做，另有重述对照。特定语种、7–9B 模型、最长实验链不推到有原始证据/工具回查的 workflow；语言/训练语料解释未作因果隔离。报告可建议保留原始 provenance、分开测链路质量与源文保真；这是系统推断，非论文已验证的全面修复。

### [#401 VVO v1](https://arxiv.org/html/2502.20263v1)

§3.1–3.2 固定 VFM 抽输入 feature，另以预训后冻结的 VQ 编码构造共享重建目标，slot 聚合看到更可比的目标，不约束 slot 天然具有全局实例身份。§4.2–4.5 比较既有 OCL、slot decoder 和 quantizer 变体，区分发现、set prediction、视频/推理下游；共享目标的好处依赖 VFM 输入与 decoder，类别抽取和 ARI/交并类指标不守恒到跨帧 identity 或动态因果。保持视觉发现结论，不把量化自动替代动作条件 world state。后续 [ACM 版权稿](https://doi.org/10.1145/3746027.3754566)为十月会议。

### [#403 LAAT v1](https://arxiv.org/html/2502.20268v1)

§3 将表字段/任务描述交给黑箱 LLM 获取跨样本全局重要性，匹配小模型的逐样本归因，另保留原任务损失；与只用 teacher soft labels 或样本扩增不同。§4.1–4.3 对比少样本 tabular 基线与受偏训练数据、正则强度；只支持作者任务/采样的正向结果，不能把字段语义排序作因果真值或公平保证；教师会共享领域偏见，字段不透明/统计关系逆转会使 prior 失配，API 和归因反传有成本。

### [#410 Conformal Tail Risk Control v1](https://arxiv.org/html/2502.20285v1)

§2–3 式(4)/Thm 3.1、3.3：以人评损失作为校准对象，自动分数只驱动候选筛选；对 quantile 加权的 distortion risk（如 CVaR）通过 L-statistic 估计和渐近置信界选阈。Thm 3.3 有 regularity 与 calibration/deployment 同分布前提，不随「conformal」字样继承任意分布、逐样本或无条件有限样本保证；§3.4 的 DKW/Berk–Jones 是另列较保守路径。§4 Figs.3–6 用自动分数与不同 rank correlation 条件的参照比较，实现风险与相应采样代价一起看，相关弱时成本升；不能给任何评分器颁真人一致证书或省略人工校准。Ch66 拟写平均/尾部验收间的差额：定义人评分布与风险泛函、另验实际部署分布与样本成本，校准不迁移则重标注/回退。

### [#415 Judge a Book v1](https://arxiv.org/html/2502.20295v1)

Method / Experimental Setup / Discussion：比较常规 OCR、纯文本纠错、端到端逐页/多页视觉和「整本 OCR + 首张图」；多页 IAM 和 out-of-sample 操作说明同作者/布局可复用首张视觉线索。正文报告 CER/WER/成本而非单个 OCR 分数，并用后页受益与 chosen-page 反例检查不等价性；单张图不能补后页独有字符或结构，混作者/版式和长输出截断需改策略，成本随价格与缓存条件变化。只保现有测试的 cost-quality Pareto，不推广为默认低成本。已定位更早版本的 [DocUI 会议日程](https://sites.google.com/view/docui-aaai25/program)为 03-03 EST，未见该日程提供本窗前公开正文。

### [#434 Emergent Symbolic Mechanisms v1](https://arxiv.org/html/2502.20332v1)

§2–3.6：对任意 token 填充的短 identity rules，用因果中介、attention/representational similarity 及定点 ablation 找 Llama3-70B 早层的关系角色映射、中层按抽象角色序列归纳、晚层 retrieve 具体词；与 ordinary induction heads 区分，并与 function-vector heads 发现重合（Fig.7 r≈0.82，不是等价证明）。§5 明示角色并未完全去词汇化，分层近似，不证明跨模型/开放任务的完整符号系统。Ch8 拟在 ICL 角色映射后加一条受控例：内容级匹配、抽象角色迁移和最终值读取分别干预，不能因若干行为例宣布精确符号机器。7 月 ICML 稿是后续版本。

### [#442 SAELing v1](https://arxiv.org/html/2502.20344v1)

§3.1–3.3、§4.1–4.3：Llama-3.1-8B 32 层 OpenSAE，从约 160 句/特征的最小对照与反事实选 18 个语言现象；FRC 用成对可区分性，FIC 用增强及消融反向效果的调和均值。单一 SAE、有限 probe 数据、同 index 跨层复用以及受选样的干预幅度均限制通用性；性能变化说明该干预算子有局部作用，不证明整个知识唯一编码于该 feature 或任意情况下可控。Ch5 正文已明确「可读」与「原任务实际使用」不是同一命题。当前 v2 改名 LinguaLens；证据为 v1 原题。

### [#461 PhantomWiki v1](https://arxiv.org/html/2502.20377v1)

§3–6/Table 1–2/Figs.3、7：底层关系由 Prolog 事实表达，语法生成问句与可求真答案，模型只拿文章而非数据库；实例横扫人物数，另以构造复杂度及答案数控制题。四模型对照全文、RAG、ReAct，通常三独立语料 seed，GPT-4o 有成本例外；五千人时全文超 context，GPT-4o ReAct 36.85 F1 对 RAG 10.12/6.96，但 DeepSeek-R1-32B 在同 ReAct 设置只有 4.74，不是普遍工具胜利。小世界全文条件仍有定位负担；难度、答案集合及语体模板均可能成捷径，按需造数据降低实例泄漏，不保证模板/原理不被学习。Ch66 拟增加「固定数据集外，再生实例 + 显式结构真值；固定难度扫体量，固定体量扫逻辑复杂度，再量端到端调用预算」，不把两轴宣称严格正交。后续 [ICML 官版](https://proceedings.mlr.press/v267/gong25d.html)晚于本窗。

### [#463 MAV v1](https://arxiv.org/html/2502.20379v1)

§2.1–2.4：BoN 先采样候选，再以不同 aspect 的 prompt 得二值批准并求和；新轴是每候选的验证覆盖，不等于重采候选或共享判断的独立投票。§3.1–3.3 对照 self-consistency、reward verifier、同类/多类 verifier，MATH 的 Gemini-1.5-Flash Fig.6 扫到 256 候选、约 52.7→69%，两基线约 61% 平台；正文另外给计费 proxy，而非同并发延迟或所有 evaluator 同信息。验证设计的 validation 支出、生成和重复评分均收费；投票不处理相关错误/置信度/方面适用，具体弱指导强和自用生成器不保证普遍有效。Ch80 拟写「候选覆盖与判别覆盖两条预算轴」，保确定性验证优先和 verifier 共同失效分母；仅用静态良性任务。

### [#477 Sim-to-Real Dexterous Manipulation v1](https://arxiv.org/html/2502.20396v1)

取 §III–IV 的良性模拟任务及消融：模型拟合、任务奖励、探索和观测表示分别处理。§IV-E 把十个模拟对象放同一策略、按形状分组或逐对象训练，比收敛，再蒸馏到一体学生，避免把单一策略探索失败解释为表达容量不足；§IV-F 的 dense 图像特征与 sparse 中心读口是互补假设，不把几何误差自动归于动力学。§V 仍留更动态接触任务与 sim gap，未证任意新物体、通用 VLA 或安全行动，论文的成功率只援用于原任务条件，不移作生产保证。不采用控制器操作、真机命令或部署配方；后续为 CoRL 2025。

## 可复用 §3：同主题查漏

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books 决定（作者拟议） |
| --- | --- | --- | --- | --- |
| [#337 SoRFT](https://arxiv.org/abs/2502.20127v1) | 2025-02-28 | 良性维护任务的分级定位与编辑可分别产生拒绝采样及 PPO 监督；2+2+2=6 | 标准完成，待独核 | 仅报告：训练可得的匹配标签不是质量或安全真值 |
| [#343 Show and Tell](https://arxiv.org/abs/2502.20134v1) | 2025-02-28 | 空间化 concept bottleneck 让区域与概念共同成为可修改输入；2+1+2=5 | 标准完成，待独核 | 仅报告：仅对新增瓶颈的决策归因有效 |
| [#353 Open-MeDe](https://arxiv.org/abs/2502.20158v1) | 2025-02-28 | 开放类别之外替换场景，暴露静态视觉捷径并对照跨批优化；2+2+2=6 | 标准及反侧补读，待独核 | 仅报告：场景替换是局部诊断，非任意视频上的 debias 保证 |
| [#354 Gradient-Guided Annealing](https://arxiv.org/abs/2502.20162v1) | 2025-02-28 | 把多训练域梯度方向冲突及干预时点单独作为域外泛化变量；2+1+2=5 | 标准完成，待独核 | 仅报告：依赖已知分域及局部优化设置 |
| [#359 Dream Engine](https://arxiv.org/abs/2502.20172v1) | 2025-02-28 | 将多模态编码器 hidden state 对齐成 DiT 的交错条件，而非将图翻成文字；2+2+2=6 | 标准完成，待独核 | 仅报告：未建立交错多图约束的一般满足条件 |
| [#365 Layer-Aware Task Arithmetic](https://arxiv.org/abs/2502.20186v1) | 2025-02-28 | 用共享 instruction delta 作分层任务向量的筛选参照；2+2+2=6 | 标准完成，待独核 | 仅报告：参数效果非表征分离证明或机器遗忘凭证 |
| [#389 Teasing Apart Architecture and Initial Weights](https://arxiv.org/abs/2502.20237v1) | 2025-02-28 | 对四类架构显式改变初始化，展示架构排序能变而远 OOD 仍失效；2+1+3=6 | 标准及反侧补读，待独核 | 仅报告：受控归纳偏置读口，不改跨域泛化的一般结论 |
| [#406 How Much is Enough?](https://arxiv.org/abs/2502.20273v1) | 2025-02-28 | 语料规模–词表稳定性的反例把分词数据投资与预切分可行空间分开；3+1+3=7 | 深入完成，待独核 | 拟整合：MODEL-TOKENIZER [Ch11](../../../../../books/part-02-model/11-tokenizer.md#词表优化先固定可选择的单位再比较目标) |
| [#409 Evaluating Human Trust in LLM-Based Planners](https://arxiv.org/abs/2502.20284v1) | 2025-02-28 | 静态 PDDL 场景中检验主观信任与识别错误，解释与 refine 可影响不同量；2+1+2=5 | 标准完成，待独核 | 仅报告：小样本，不给生产验收标准 |
| [#420 Mobius](https://arxiv.org/abs/2502.20307v1) | 2025-02-28 | 用循环 latent 与移窗推理改变祖先关系，不用特训模型也能施加首尾连续目标；2+2+2=6 | 标准完成，待独核 | 仅报告：环形窗口不构成任意长全局运动一致性 |
| [#423 FlexVAR](https://arxiv.org/abs/2502.20313v1) | 2025-02-28 | 将 scale-wise AR 的输出改为每尺度完整 latent，不隐式持有 residual 链；3+2+2=7 | 深入完成，待独核 | 拟整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#为什么-autoregressive-是合理起点) |
| [#425 LangProBe](https://arxiv.org/abs/2502.20315v1) | 2025-02-28 | 在 workflow 架构、编译式 prompt 优化与底模之间做交叉对照，发现不存在统一最优；3+2+2=7 | 深入完成（良性静态切片），待独核 | 拟整合：AGENT-WORKFLOW [Ch81](../../../../../books/part-07-agent/81-workflow.md) |
| [#427 Mixture of Structural-and-Textual Retrieval](https://arxiv.org/abs/2502.20317v1) | 2025-02-28 | 让图边与文本匹配在每一 hop 互补，并让路径而非只节点进入排序；2+2+2=6 | 标准完成，待独核 | 仅报告：结构文本混合在具类型图的局部加强 |
| [#429 UniTok](https://arxiv.org/abs/2502.20321v1) | 2025-02-28 | 用可分码本隔离表示容量瓶颈与生成/理解目标冲突；3+2+3=8 | 深入完成，待独核 | 拟整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |
| [#439 Thinking Slow, Fast](https://arxiv.org/abs/2502.20339v1) | 2025-02-28 | 固定采样条数的较差学生可以在部分等时预算反超教师；3+2+2=7 | 深入完成，待独核 | 拟整合：MODEL-LONG-CONTEXT [Ch22](../../../../../books/part-02-model/22-long-context.md) |
| [#440 Safety Representations for Safer Policy Learning](https://arxiv.org/abs/2502.20341v1) | 2025-02-28 | 模拟中将状态条件风险作为策略输入，测出收益/违反约束的分叉及远期风险盲点；2+2+2=6 | 标准（防御、模拟），待独核 | 仅报告：只供安全监控设计，不代替约束执行 |
| [#450 Bridging the Creativity Understanding Gap](https://arxiv.org/abs/2502.20356v1) | 2025-02-28 | 同一排序里以真实人群偏好训练对照 persona 提示，显示代理无法等价；2+1+2=5 | 标准完成，待独核 | 仅报告：人群/任务特异的负面结果 |
| [#458 Constrained Generative Modeling with Manually Bridged Diffusion Models](https://arxiv.org/abs/2502.20371v1) | 2025-02-28 | 用可微距离构造并组合 bridge，区分渐近约束与有限步生成合规；3+1+3=7 | 深入完成（棋盘模拟），待独核 | 拟整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) |
| [#459 When does a predictor know its own loss?](https://arxiv.org/abs/2502.20375v1) | 2025-02-28 | 把超过 self-entropy 的损失预测优势与可访问特征下的校准违例联系起来；3+1+3=7 | 深入完成，待独核 | 拟整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [#464 Multi-Turn Code Generation Through Single-Step Rewards](https://arxiv.org/abs/2502.20380v1) | 2025-02-28 | 整段可覆写且存在一步恢复的静态生成中，单步监督可训练多轮修复；3+2+2=7 | 深入完成（静态良性编程），待独核 | 拟整合：AGENT-REFLECTION [Ch80](../../../../../books/part-07-agent/80-reflection.md#局部修复从证据差额定位到可恢复步骤) |
| [#470 Beyond Next-Token: Next-X Prediction](https://arxiv.org/abs/2502.20388v1) | 2025-02-28 | 将 AR 因子、连续条件采样与历史噪声训练拆成三个设计轴；3+2+3=8 | 深入完成，待独核 | 拟整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#为什么-autoregressive-是合理起点) |
| [#471 LIFT-GS](https://arxiv.org/abs/2502.20389v1) | 2025-02-28 | 用可微重投影把易得 2D 弱监督汇入共享 3D 对象表示；2+2+3=7 | 深入完成，待独核 | 拟整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#三维表示从多视图读取到可修订几何) |
| [#472 InterMimic](https://arxiv.org/abs/2502.20390v1) | 2025-02-28 | 先以模拟教师修复不一致的 MoCap，再统一蒸馏与 RL 解决教师冲突；2+2+2=6 | 标准完成（良性模拟），待独核 | 仅报告：不把仿真动作泛化当真实控制能力 |
| [#473 Point Policy](https://arxiv.org/abs/2502.20391v1) | 2025-02-28 | 用关键点作离线视频观察和机器人目标的共享接口，显式承担跟踪误差；2+2+2=6 | 标准完成（良性离线任务），待独核 | 仅报告：有限形态与静态场景实例 |
| [#476 R2-T2](https://arxiv.org/abs/2502.20395v1) | 2025-02-28 | 借验证通过的近邻校正冻结视觉 MoE 的融合权重，把路由变成请求时可适配状态；3+2+2=7 | 深入完成，待独核 | 拟整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#conditional-compute-与-modality-routing) |
| [#514 UniCodec](https://arxiv.org/abs/2502.20067v1) | 2025-02-28 | 一层离散码通过分区与路由兼顾异质音频及下游 AR token 接口；3+2+2=7 | 深入完成，待独核 | 拟整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |

## 可复用 §4：查漏条目证据

### [#337 SoRFT v1](https://arxiv.org/html/2502.20127v1)

§3.1–3.3/§4–5 把文件、函数、行定位与代码编辑切成有不同 ground-truth 的子任务，先按答案筛 SFT 样本，再用规则奖励做 PPO；用 Python 维护 benchmark 的分项与通过数，对比 SFT 及其他体系。单一参考补丁或定位集合可把其他正确解判负，框架、模型和训练数据不总固定，LiveCodeBench/RepoQA 也不是生产工程质量。采用范围仅静态良性代码维护，不采漏洞或自主真实目标执行。

### [#343 SALF-CBM v1](https://arxiv.org/html/2502.20134v1)

§3 把图像 patch 与开放概念对齐成空间 map，用新任务分类层消费；不是读取原模型确实使用的概念。§4 Tables 1–2 分 CUB/ImageNet/Places 分类并用 4,276 张 ImageNet segmentation 子集比较可视化，部分 mAP 不占优；能修改 map 证明新接口可干预，不意味着 concept 标签不受教师偏差或原 backbone 解释忠实。概念词表、patch 多次编码与重训有成本。

### [#353 Open-MeDe v1](https://arxiv.org/html/2502.20158v1)

§3.2/§4 中以 Kinetics-400 调视频 learners、冻结文本 encoder，改用 cross-batch 虚拟评估和轨迹平均，不把图像 CLIP 约束硬写为训练目标；比较原 UCF 和换背景 SCUBA 变体及多个 CLIP 适配器。Table 5 的局部对照中 RFD 在 UCF in-context 可改善但换背景退，证据是两个人口不等价，非所有静态对象线索无用；换背景构造、剪裁、batch 与额外优化均影响结论。

### [#354 Gradient-Guided Annealing v1](https://arxiv.org/html/2502.20162v1)

§3.2–3.3 用带分域标签的早期扰动寻找更对齐的梯度方向，随后恢复普通优化；§4 Table 1 与五个域泛化 benchmark 的 ERM 对照报告三次 trials，Fig.4 的 PACS 早/晚时点和扰动规模对照有反退。分域、额外求梯度/相似度及 batch 是成本和先决条件；没证把视觉训练中的分域梯度调度迁移到未标源大语料就一定有益。

### [#359 Dream Engine v1](https://arxiv.org/html/2502.20172v1)

§2.2–2.3/§3.3–3.4，LMM hidden state 经轻量 projector 输入 MM-DiT，再用两阶段先对齐文本/图后对交错条件做指令训练，另混视觉低层特征。Table 1 的 GenEval 0.69 主要证普通 T2I 没完全丢掉，不能证明任意多图组合绑定；重构、交错样例和 Fig.9 的混合比例显示一致性/变化性取舍。额外 LMM、数据和两阶段训练不等价免费通用控制。

### [#365 LATA v1](https://arxiv.org/html/2502.20186v1)

§4–6 用 shared instruction vector 作每层 cosine 参照，按任务学习/消减掩制或放大对应差分。对 TA、DARE、TIES 在 GSM8K、HumanEval 及 WikiText-2 等比较，并显示选阈时部分小比例层足够造成变化；相似度不等「纯」知识内容，阈值、共用 checkpoint/data recipe 与任务重叠会改结果。用模型差分降指标不是删除训练数据或隔离已知能力证明。

### [#389 Teasing Apart Architecture and Initial Weights v1](https://arxiv.org/html/2502.20237v1)

Approach / Meta-Testing and Control Conditions / Results：MLP、CNN、LSTM、Transformer 共 430 个候选训练，跨宽深和输入表示、比较未学初始化和元学习初始化。概念、模算、少样本上的架构差距普遍可缩但不一律消失；难 OOD held-out alphabets 如 Ancient/Asian 的下降仍存在，架构也改变可元训练性。不能把元训练得到的归纳偏置视作仅架构、或由架构可互补推理成架构无意义；代价是 task 分布与额外元训练。

### [#406 Tokenizer Training Data v1](https://arxiv.org/html/2502.20273v1)

§2.1–2.3 对英语占优语料 1–900 GB，扫四种词表大小；分开实际频率加权的词表重合、morphology/fertility 等 intrinsic 与各测试子集。§3 的预切分限制和跨 BPE、UnigramLM、WordPiece 的高频 pretokens 单 token 占比说明「后加语料不解禁跨边界合并」；150–180 GB 左右的边际变弱是该样本与指标条件，不是数据上限，也未用同 tokenizer 分别训下游 LLM 建立效用因果。Ch11 已有硬边界，此处拟补同一 preprocessing 的语料剂量对照以及何时重配预算；不要写通用数据量标准。

### [#409 Evaluating Human Trust in LLM-Based Planners v1](https://arxiv.org/html/2502.20284v1)

§2–4 只取 Gripper 静态计划用户实验：PDDL solver、普通 LLM、附解释、允许 refine 对照；量表与判错准确率分别统计。解释有助部分判错而不明显提高信任，refine 的信任方向不伴稳定客观改善；PDDL/LLM 初始正确率人口不等，解释制作方式、小样本和单一域不能证明「正确性」的唯一因果。工程上仍以验证结果为决定依据，不让主观信任承担审批权限。

### [#420 Mobius v1](https://arxiv.org/html/2502.20307v1)

§3.2–3.5 在预训 video diffusion 的 latent cycle 中移窗，让首尾处于去噪邻域，再处理 decoder 边缘和 temporal RoPE。§4 比较首尾插值、latent mix 等并消融，Table 1 同看边界 MSE/FVD/视频动态；插值把首尾给成相同帧，MSE 不足以识别运动接缝，局部更顺也不证明长程一致。重叠/反复去噪仍有成本，不能替代任意视频持久状态。

### [#423 FlexVAR v1](https://arxiv.org/html/2502.20313v1)

§3.1–3.4 用可重建各尺度的 VQ 及绝对/尺度编码支持每尺度完整 GT latent；不是取消从前尺度条件化。§4.2–4.4 Tables 1、4/Appendix Figs.7、11、16 区分预测目标、tokenizer、位置设计及训练未见步骤；1.0B ImageNet 256 的 13 步 2.08 FID 是影像协议，约 ≥训练分辨率 3× 会见波纹，原 residual tokenizer 直接换 GT 会失败，更多步仍付费。Ch24 拟补「prefix 保存的是完整 stage snapshot 还是 residual 链」影响可独立重建和跳步资格；不要把视觉尺度模型改写成 token rollback。

### [#425 LangProBe v1](https://arxiv.org/html/2502.20315v1)

§3–7、Fig.1/Fig.6、Limitations，15 个 datasets、4 个优化器、多种程序与模型共超过 2,000 个组合，保留良性静态任务里 raw call/program skeleton/prompt optimizer 的质量–用量对照。高级优化器/教师常有效但验证集过拟合会造成 test 反退，强底模不替代实测架构或目标函数。训练/程序搜索和部署费用需摊销；聚合结果异构，不把含非本批范围任务的数字作整体结论。Ch81 拟在可编辑 DAG 论点旁补「优化器编译的是固定候选 DAG 上的 prompt，而选择 DAG 和保留独立测试仍是上一级责任」。

### [#427 MoR v1](https://arxiv.org/html/2502.20317v1)

§3 由查询形成 textual planning graph，按边可达候选与文本相似候选混走，用结构指纹/路径来源另排序。§4.1–4.4 对照模块、特征及查询逻辑分层：邻接先验与文本补召回的贡献可分离，当边可靠或文本强时付出的图 traversal/token/计划费用不同。§7 只用一条选出的较长轨迹，不是完整 proof 或所有路径都经验证；无图或图标注低覆盖不外推。

### [#429 UniTok v1](https://arxiv.org/html/2502.20321v1)

§3.1–3.4 分组量化扩大组合可表达空间，以 attention 低维分解提高用量，兼有重构与对比；§4.2–4.5 Table 1 的 ImageNet rFID 0.38 和 zero-shot 78.6 是分别量测，SD-VAE 与 CLIP 是不同参照。Tables 5–7 用相同框架看 supervision、sub-codebooks 数与 CLIP 初始化；只换分组的理解/重建 ablation 分别用不同数据/目标，同一配置不保证语义和像素之间无冲突。论文一 epoch、decoder 和 AR 预测多 code 仍计费。Ch23 拟补「码本可用容量、单位置码数与两消费者监督协同做消融；不因一组联合目标下退步就排除统一离散接口」，与分域音频 #514 非同一设计。

### [#439 Thinking Slow, Fast v1](https://arxiv.org/html/2502.20339v1)

§3 从 Llama-3.2 教师蒸馏纯 SSM / hybrid Mamba，成本包括约 8B token 蒸馏训练；§4–5/Figs.1、2、4、6 在 MATH-500、抽 500 GSM8K 看 coverage 与验后 accuracy，时间由单 H100 上 Llama 的 FlashAttention2/torch.compile 与标准 Mamba 对照测得。固定样本数 student coverage 可更差，固定生成时间和大 batch/长响应时可消费更多候选，但 equal-size teacher 在更长预算有反超；不能混用已有更大 student 对小 teacher 的性能。时间映射不是在线 P95，也不含可外推的排队、SLO 与全 verifier 成本。Ch22 拟补「状态复杂度影响每预算可采样人口，必须共同画等 N、等墙时、独立验证后的有效解」，保持 Transformer 的表达/预算优势。

### [#440 SRPL v1](https://arxiv.org/html/2502.20341v1)

§3–6 只取安全强化学习的模拟对照：把状态风险估计给策略并与 vanilla CPO 等比较 cost-rate 与 reward，Fig.7/8 看 trade-off 和表示消融；高维观测与长时序因果危险使学习表示可低估风险。已有约束策略和 verifier 的控制权限不能委托给这个预测特征，不复述真实环境操作。

### [#450 Creativity Understanding Gap v1](https://arxiv.org/html/2502.20356v1)

§3–4.3、§7 借同一 New Yorker caption 排序拆视觉描述、文本解释和偏好对齐，persona prompting 的收益有限、实际 crowd rankings 上的 GPT-4o finetuning 提高同分布排序（论文报 82.4%）。专家与 crowd 不共享一个绝对真值、读者人口单一、改进同时有标注/模型变更，不能说已达到通用人类创造力或获得未见群体偏好；标注和监督成本保留。

### [#458 Manually Bridged Diffusion Models v1](https://arxiv.org/html/2502.20371v1)

§4.1 Def.1–2/Props.1–2 借可微的约束集距离定义低噪声项与组合条件，§4.2 将约束信号放入 score 及其 condition；§5.1 取 checkerboard 良性模拟，比较 diffusion bridge、只加项或只条件化等，测生成分布及约束距离。§6 仍依赖可微距离、组合条件、尺度、最小噪声和数值积分；严格满足全部约束不是任意浮点有限步保证。Ch24 拟补「训练/采样的 soft guidance 与约束端点机制不同；数值容差须在输出单验」，不取现实轨迹操作。[Amii 02-26](https://www.amii.ca/updates-insights/gen-ai-safety-and-efficiency-amii-research-at-aaai-2025)有题名作者但明确尚无摘要；这是早期身份不是同核心正文。

### [#459 When does a predictor know its own loss? v1](https://arxiv.org/html/2502.20375v1)

§2–4 Defs.2.3–2.4/Theorem 4.1 以二分类概率预测器、proper loss 和平方的 loss-estimation error 定义相对 self-entropy 的优势；与相同访问权限下的多校准违例 witness 给出双向联系，不等同普通全局 ECE 或 arbitrary LLM 文字置信。能否看输入/内部表示、loss 权重及 auditor 类决定可发现违例，不能把另一个 head 的优势写成稳定一般事实；支持实验的正相关不替代理论条件。Ch66 拟补「自评能否变好与读口/群条件校准是同一诊断任务；按条件人口标评价器特征权限」，不推至生成级质量证书。

### [#464 µCode v1](https://arxiv.org/html/2502.20380v1)

§3.1–3.5 Def.3.1/Thm.3.2 把「任一中间态存在可用单步动作恢复」写成假设；完整程序可重写且允许训练时用通过测试的解，迭代校验器与生成器可用单轮监督。§4 MBPP/HumanEval 的良性静态题和 learned verifier/oracle 等对照，单步可恢复是动作权限与空间的性质，不是已证模型从任何真实错误必能恢复；隐藏用例也不是程序语义完整证明，采样、执行、迭代训练及验证均计费。Ch80 拟补「一轮可覆写、可验证」与有不可逆环境 action 的不同；不采用自主真实环境修复、漏洞或入侵用途。

### [#470 xAR v1](https://arxiv.org/html/2502.20388v1)

§3.2.1–3.2.4 每个 AR 元素可为局部 cell、尺度等，条件分布由连续 flow 回归而非离散 softmax；先前元素加受控噪声拉近 teacher-forcing 与模型历史的支持域。§4 Tables 1–5 比 ImageNet 256/512、分组粒度、cell 大小、clean/ordered/random noisy context；8×8 cell 是所测设置，随机噪声更好，不等精确 on-policy 误差或去掉所有误差积累。xAR-H 的作者 FID 1.24 与跨模型速度有采样设置和硬件/实现约束，未外推线上时延。Ch24 拟写 AR 依赖图与每因子所用采样器、训练历史分布三项分开比较，与 #423 的完整尺度 vs 残差差异并列。

### [#471 LIFT-GS v1](https://arxiv.org/html/2502.20389v1)

§3.1–3.4 用已登记的相机视角把 3D Gaussian 属性可微渲染回 2D，从 mask/语言相似 pseudo-label 蒸馏跨场景模型，不等无 3D 输入/真值：仍要点云/图/相机姿态，某些任务 fine-tune 消费 3D 标签。§4 Tables 1–3、6 分 ScanNet200 类别 grounding、短语 grounding 与同 SAM-CLIP 特征的 Ponder-v2 对照；增加异分布数据收益不等，teacher 错误、视角/几何遮挡和标定不能由 2D 拟合消除。Ch23 拟补「2D 标注可提供 3D 语义监督，但不是独立 3D 真值，跨视角与遮挡另验」，保渲染和 teacher 制备费用。

### [#472 InterMimic v1](https://arxiv.org/html/2502.20390v1)

§3.2–3.4、§4 Table 2 用模拟教师修复 imperfect MoCap 的接触，再从 refined references 与在线 teacher 学 student，最后 RL fine-tune；直接原轨、仅 DAgger、无联合更新对照划出 reference vs policy distillation。对象/动作覆盖有限，测试基于模拟器和数据集动作，不证明真实人体动力学或设备可用，训练代价包括每教师训练与 rollout。

### [#473 Point Policy v1](https://arxiv.org/html/2502.20391v1)

§III–IV、§V 的良性离线示范切片：机器人姿态与语义对应环境点作为共享中间表述，训练来源为正文报告的 190 人类演示、八个家居任务。与视觉行为克隆/同类点模型比较，摄像机标定、遮挡时点跟踪及背景上下文缺失是实质反侧，部分复杂动作加入机器人数据仍有收益。只取表示与离线证据，不给真机执行或通用跨形态保证。

### [#476 R2-T2 v1](https://arxiv.org/html/2502.20395v1)

§3.1–3.4、§4 Tables 1、3–5：冻结视觉专家混合模型，在独立参考集中根据近邻样本的路由或梯度更新测试输入的混合向量，对照原 router、embedding/search、回归/meanshift；oracle 直接看测试标签不是可部署对照。若 reference 稀疏、错误或请求异分布，向近邻偏移可传播错误；维护已验证参考库、embedding、ANN 及迭代要计费，不能推广到所有稀疏语言 MoE 或承诺降低 FLOPs。Ch23 拟补「视觉专家融合的运行时条件输入可以带已审参考，但应先查邻域支撑和隔离 train/test、保 base router fallback」。

### [#514 UniCodec v1](https://arxiv.org/html/2502.20067v1)

Cross 仅作为发现；主类记录唯一 v1 是 `2025-02-27 13:16:41 UTC`，[DataCite 精确 DOI 记录](https://api.datacite.org/dois/10.48550/arXiv.2502.20067)为 `arxiv.content`、`findable`、`registered=2025-02-28T03:07:32.000Z`，东部周四 cutoff 前且公告最早界 02-28 01:00 UTC，两界均落北京时间 02-28。注册不是公告时点；[ACL 官版](https://aclanthology.org/2025.acl-long.937/)为 7 月。

§3.1–3.4/§5 Tables 4–6：一个量化层、domain-adaptive 分区码本和域专家处理 speech/music/sound 不同统计，masked prediction 丰富码语义。LibriTTS/MusicDB/AudioSet 上听感与客观重建、ARCH 的语义读出分别评估；没有外部 domain ID 的版本大致相当，混合音乐例受益于标签提示，正显示域身份不是自动无误。重建/语义平衡、域分区容量、router 与真实 AR 消费未证明普遍优势。Ch23 拟补「codec 时间轴/量化层数与 domain allocation 是不同约束；同一离散接口仍需报告混域归属与下游预测成本」。

## 可复用 §3：停止时已读的尾批

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books 决定（作者拟议） |
| --- | --- | --- | --- | --- |
| [#355 Similarity-Distance-Magnitude Universal Verification](https://arxiv.org/abs/2502.20167v1) | 2025-02-28 | 把训练支持距离与分类 margin 一起用于可拒绝的条件校准；3+2+2=7 | 深入未完成，待独核 | 暂缓：§5 对照与高置信人口有待定位核实 |
| [#391 GreenDFL](https://arxiv.org/abs/2502.20242v1) | 2025-02-28 | 按训练/通信/聚合分账后再选择联邦参与者，避免用通信量代理总能耗；2+2+2=6 | 标准完成，待独核 | 仅报告：以硬件参数/利用率估算，非大模型训练实测 |
| [#400 Understanding the Limits of Deep Tabular Methods with Temporal Shift](https://arxiv.org/abs/2502.20260v1) | 2025-02-28 | 拆出模型选择时的训练滞后与验证偏差，显示随机划分可与严格未来测试并存；2+2+2=6 | 标准完成，待独核 | 仅报告：表格专用周期先验，保存测试时间边界 |
| [#426 NOMAE](https://arxiv.org/abs/2502.20316v1) | 2025-02-28 | 指出 decoder 的占用泄漏来源，以可见 voxel 的固定局部邻域重建稀疏多尺度目标；2+2+2=6 | 标准完成，待独核 | 仅报告：点云预训练具体证据，不推到所有离散序列 |
| [#430 ARTalk](https://arxiv.org/abs/2502.20323v1) | 2025-02-28 | 不同时间尺度的运动量化让语音到运动生成能用因果块调度；2+2+2=6 | 标准完成（良性合成），待独核 | 仅报告：面部动画局部机制，不授身份仿冒或服务 SLO |
| [#455 The Role of Tactile Sensing for Learning Reach and Grasp](https://arxiv.org/abs/2502.20367v1) | 2025-02-28 | 受控视觉误差下精细触觉不必优于简洁接触摘要；2+1+2=5 | 标准完成（模拟），待独核 | 仅报告：两指范围及训练算法依赖 |
| [#460 Tight Inversion](https://arxiv.org/abs/2502.20376v1) | 2025-02-28 | 把反演条件的贴合程度作为保真–可编辑性独立轴，支持图像强度可调；2+2+2=6 | 标准完成，待独核 | 仅报告：文本/图像 edit 指标与场景有限 |
| [#462 Efficient Gaussian Splatting for Monocular Dynamic Scene Rendering](https://arxiv.org/abs/2502.20378v1) | 2025-02-28 | 稀疏时变 mask 将确定的静态属性与每帧重算属性拆开；2+2+2=6 | 标准完成，待独核 | 仅报告：重建资产运行时取舍，不是 World Model 行动预测 |
| [#466 Physics-Driven Data Generation for Contact-Rich Manipulation](https://arxiv.org/abs/2502.20382v1) | 2025-02-28 | 用示范缩小物理生成搜索、另做可行性修正，而非直接重放跨形态位姿；2+2+2=6 | 标准完成（模拟），待独核 | 仅报告：有限状态策略与示范支持域 |
| [#475 Walking the Web of Concept-Class Relationships](https://arxiv.org/abs/2502.20393v1) | 2025-02-28 | 连续学习把类、概念与关系保真分开，类别不忘不代表概念关系不坏；2+1+3=6 | 标准完成，待独核 | 仅报告：小型视觉 continual-learning 的局部结构反例 |

## 可复用 §4：尾批必要证据

### [#355 SDM v1](https://arxiv.org/html/2502.20167v1)

§4.1–4.2 的实质差额是显式加入正确训练近邻密度、距离经验分布和输出幅度，并在 held-out population 上做按类 eCDF/有效样本量校准。它用训练分布证据补信号，而非仅将 softmax 换一个温度。将非独立邻居或当前高置信子集直接解释为总体/OOD 风险是反侧；作者「解决鲁棒性」不能采用。保留进池不因时间排除；独核重开 §5 的 loss/校准对照、覆盖/选择正确率及各区间的参考库与验证分母，确认受支持的小结后再比较 Ch66，暂不建议 Books 写入。

### [#391 GreenDFL v1](https://arxiv.org/html/2502.20242v1)

§3–5 按本地训练、网络传输与聚合估算能耗并用地点碳强度转换，对比设备、数据/模型、通信和参与者；所测方案本地训练主导。不是直接全生命周期仪器读数，节点自报可信假设、链路成本与地区电力均会变，不能拿其中可再生比例场景换算大模型集群碳收益。只保分账机制与估算边界。

### [#400 Deep Tabular Methods with Temporal Shift v1](https://arxiv.org/html/2502.20260v1)

§3–6 严格把测试放在训练截止后，再对历史样本划分、训练末尾与验证代表性试验，加入基于多时间周期的 Fourier embedding。反证不是随机跨全部日期仍有效，而是历史内部方案不必牺牲最后的训练段；周期设定依赖数据，无季节性、结构性突变或 label 延迟时不能迁移数字。不以此撤掉未来留出或宣称 LLM 行为因果。

### [#426 NOMAE v1](https://arxiv.org/html/2502.20316v1)

§3.1–3.5 在可见点云周边预测 masked voxel occupancy，避免把输入恰好有点的位置本身透露给 decoder，并减小全空间成本；分层 mask 与多尺度目标分别消融。§4.4–4.6 nuScenes/Waymo 与 occupancy MAE 等对照的是静态点云预训及分割/检测头；不同密度和下游检测收益不同，没有时间表征或现场可靠性证据，未将结果移作动作权限。

### [#430 ARTalk v1](https://arxiv.org/html/2502.20323v1)

§3.2–3.3 先做因果多尺度 residual VQ，再将语音映射为运动状态；§4.1–4.4 与 AR、diffusion 动画比较，同报同步度、观感及窗口长度消融，8/25/50 帧的窗口不能视作任意服务预算。§5 现有头部运动更多从韵律获得，语义手势未证；取一般多媒体生成机制，不保留身份复刻方法或产品使用路线。

### [#455 Tactile Sensing v1](https://arxiv.org/html/2502.20367v1)

§III/§IV-A–D 在受控仿真用 SAC/MPO 和不同视觉误差、触觉布局比较，完美视觉反侧与带误差条件不应混算。低维接触量在所测两指任务有帮助，提高触点分辨率不必带来收益，且两算法趋势不同；仿真近似刚体接触，不认证真实传感器或灵巧手的一般结论。

### [#460 Tight Inversion v1](https://arxiv.org/pdf/2502.20376v1)

官方 v1 PDF §§3–5/Tables 1–2/Figs.9–11：实测文本描述精度与 input-image condition 对 DDIM 等反演的影响，固定图片评估重构，ReNoise 对照 LPIPS 0.1179→0.0877；加图像条件强度会增加源保真但在强端限制编辑，不能用 reconstruction 单指标估编辑性。编辑端使用文本/图片 CLIP proxy 且非普遍人类偏好，额外条件编码和迭代反演非免费。后续 [ICCVW 稿](https://openaccess.thecvf.com/content/ICCV2025W/P13N/papers/Kadosh_Tight_Inversion_Image_Conditioned_Inversion_for_Real_Image_Editing_ICCVW_2025_paper.pdf)不代替 v1。

### [#462 EDGS v1](https://arxiv.org/html/2502.20378v1)

§4.1–4.5 用稀疏 anchor/grid 和 time mask 界定哪些属性需要随时间查询，静态区不重复占用动态网络；§5.1–5.4 NeRF-DS、HyperNeRF 对比渲染质量/速度并消融 mask、anchor 与偏移方法。收益依赖场景静动比例与 mask 正确率，来自单目带姿态的视角重建，不能当作 3D 真值、动作反事实或在线延迟 SLA。AAAI 官版为同一家族，暂无在此之前公开具体正文的原件。

### [#466 Physics-Driven Data Generation v1](https://arxiv.org/html/2502.20382v1)

§IV–VI-A、Fig.4：重定向只解决形态几何，仿真的物理一致性优化才修正丢失接触，配模拟 imitation/diffusion policy 看示范附近收益。§VII 对远离示范状态的恢复较差，且主要验证 state-based 而非视觉读口。无真机操作/部署配方；替代路径包括保真实示范及单独测恢复状态覆盖。

### [#475 MuCIL v1](https://arxiv.org/html/2502.20393v1)

§3–4 用文本概念锚定 VLM 的可读特征，分别量 concept/class/link retaining，CIFAR-100、CUB、ImageNet-100 比较有无体验 ID 和 exemplars 的情形；CUB 的跨框架差异不只来自一个组件。标签与概念词表、replay 机会、类增量顺序和保留指标是结论条件，未证任意模型学到稳定可干预的知识图。AAAI 同题稿留家族链接，未把其会期当成更早公开日期。

## 早稿去重、保留项与停止边界

| 编号 | 作者处置 | 可复查依据 |
| --- | --- | --- |
| #347 `2502.20141` | **已确认窗前同核，排除** | [NeurIPS 2024 官方正文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a21421022d1da16eadbba533980530-Abstract-Conference.html)已有同作者题名、熵正则 OT 解释和 generalized contrastive alignment；arXiv v1 未识别到足以另记的实质新事件。 |
| #340 `2502.20130` | **作者判窗前 ICLR 同核；独核日期联合证据** | [ICLR 官方正文](https://proceedings.iclr.cc/paper_files/paper/2025/file/a44f3d5ea36b24e83b36ed2b383e8304-Paper-Conference.pdf)已载二值少量共享概念、离散约束及分类训练。ICLR [CFP](https://iclr.cc/Conferences/2025/CallForPapers)与 [作者指南](https://iclr.cc/Conferences/2025/AuthorGuide)说明投稿 PDF 与公开讨论、最终决定后公开；主会议决定 01-22，不把该排程写成精确单篇首发。 |
| #357 `2502.20170` | **作者判窗前 ICLR 同核；独核日期联合证据** | [OpenReview 会议 PDF](https://openreview.net/pdf?id=kbOAIXKWgx)有相同三方博弈、冗余定义、affinity-entropy 解和开源排名检验；[arXiv v1](https://arxiv.org/html/2502.20170v1)为同核。ICLR CFP/作者指南的公开讨论和决定后释出加上正式录用身份支持窗前归属。[作者 02-28 博客](https://siqi.fr/articles/2025-02/re-evaluating/)为已知同核的 LiveBench 展示，未识别 arXiv 批为新论文。原 OpenReview 活动页触发验证、公开 API 回 403，未绕过。独核若不能接受联合依据，保留为日期缺口，所需原件是有日期且显示同核正文的公开 forum revision 或作者存档；不暂列当窗候选。 |
| #372/#415/#458 | **本窗论文，与先前不同事件分账** | #372 的 12-18 是四个 dense 模型发布，不吞本窗未有的技术细节；#415 的同题工作坊宣讲在 03-03，早稿公开正文未见；#458 的 02-26 机构目录明确无摘要，不能仅据题名提前首公开。 |
| #514 | **本窗主类首公开，Cross 不重计** | 见上述 arXiv 官方一期规则与 DataCite 注册界；只落一个家族。 |

筛查停止于 #531。#336–477 的 New 标题及 #478–531 的 Cross 标题全部查漏，按多模态生成/视觉表示、学习与训练效率、评测、良性静态规划/代码、RAG 及 World Model/模拟操作追加有歧义题摘；不把整张榜变成逐项正文阅读。代表性关闭：#338、#358、#362、#364、#366、#369、#377、#405、#417、#436、#445、#447、#454、#485、#512 是专门领域或窄任务的组合，不将模型组件名本身当贡献；#393 既有检索/生成组合比较未隔离新设计；#413 视觉 prompt 选取是局部 CZSL 适配、未显示新的通用视觉接口边界；#453 为窄 TAD 算子与统一 benchmark，不据此改基础模型结论；#493 有限神经元记录的 CKA/CCA 误差结论限于采样与神经测量；#511 高斯 GLM 的 replica 公式未及本窗主线所需的神经优化条件；#520 是图像传输的率失真梯度权衡，不等于生成模型 token 接口。

安全停止线：#467 **Why Are Web AI Agents More Vulnerable Than Standalone LLMs? A Security Analysis**（`2502.20383`）只记录身份、最小权限/身份隔离、外部内容不自动获得执行权限，未读操作正文、未采用攻击指标；这些防御建议不是论文效果凭证。#363、#394、#431 仅标题信号，#419 仅保防御范围，不采用攻击路径/复现。#379/#432/#456/#457/#468 不进入真实导航、双用行动或对抗操作证据；#417 为医疗领域应用，不以 Agent 标签纳入。

**剩余与交接：** 本批可执行首审停止；#355 保留已入池、证据深入尚不闭合，其他各行全部待独核。需要优先独核全部入选（首批三项及对照已在本文件开头）、#340/#357 的早稿归属、安全边界，及上述 Books 差额。未处理 #1–335、#433、#532–870、其余每日来源或其他日窗；那些是本批以外，不声明整个 02-28 窗口无遗漏。不查 Catchup、混元或旧 Weekly；不改日报、Books、索引或 Git。父任务消息入口拒绝此次跨聊天投递，首批及全部交接由此共享路径和作者最终回复提供。
