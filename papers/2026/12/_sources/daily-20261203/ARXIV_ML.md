# arXiv：模型、学习、训练与多模态（2026-12-03 Daily）

窗口：北京时间 **2026-12-02**。原始页检查：2026-12-03 12:56–13:00 +08:00。本切片共 39 个拟入选家族（11 深入、28 标准；含 5 个重要修订），只负责本日 arXiv 模型与学习切片，不代表日报、其他来源或独立复核完成。

## 原件与停点

[官方 CS 当日榜](https://arxiv.org/list/cs/new)在取得时明确显示 Wednesday, 2 December 2026，宽板 New 1192 / Cross 109 / Replacement 671；本地原件 SHA-256 `c5727a8f7104965ee3cdd75d39b2c179eb85bdeab22bae6a8b689cb1fc59eee7`。交叉检查同日 [cs.CL](https://arxiv.org/list/cs.CL/new) (67/74/98)、[cs.LG](https://arxiv.org/list/cs.LG/new) (189/132/188)、[cs.AI](https://arxiv.org/list/cs.AI/new) (151/204/226)、[cs.CV](https://arxiv.org/list/cs.CV/new) (292/40/155)、[cs.RO](https://arxiv.org/list/cs.RO/new) (115/35/73) 三分区均返回其明示的全部条目；分区计数重叠，不相加作候选数。`/list/.../new` 是检查时滚动入口，不声称未来仍停在同一日；原始缓存保有当日题摘、精确 HTML 版本链接和修订说明。公告页支持 BJT 12/2 的 arXiv 事件；提交、第三方推荐、同期程序包不替代日期。未使用 Catchup。

按模型学习与表示、位置/状态/词元、预训练/数据/持续训练、对齐及蒸馏、多模态/视频、world model/VLA 搜索题名同义与相邻语义，回原板读可能相关项的完整题摘；ID 去除跨列重复。Replacement 只回核技术变化说明、撤回/纠错和受影响命题。原始宽榜没有转成 1972 项的审阅队列；系统 serving、工具/Agent 治理和通用评测由并行切片处理，病例、科学研究、应用赛道和传统机器人控制不因关键词进入。性能如无完整硬件、精度、并发或复现信息，不采用为工程承诺。各技术短段是定点核证，而不是整附件复读。

## 候选判断草稿

| 材料 | 本窗公开日期 | 贡献和评分 | 深度 | Books 建议 |
| --- | --- | --- | --- | --- |
| [PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning](https://arxiv.org/html/2612.00077v1) | 2026-12-02 | 共享训练与独立专家的干扰、训练进程和路由贡献可拆开测；2+2+2=6 | 标准完成 | 仅报告，Ch30/29：匹配预算下的局部持续指令学习反例 |
| [Benchmarking Neural Networks on Formal Language Classes](https://arxiv.org/html/2612.00199v1) | 2026-12-02 | 扩大正规/上下文无关语言取样后，理论可表达与实际训练识别边界不同；2+1+2=5 | 标准完成 | 仅报告，Ch4/6：有限训练比较，不把经验结果写成定理 |
| [Revisiting Rotary Frequencies for Multi-View Attention](https://arxiv.org/html/2612.00223v1) | 2026-12-02 | 离散 patch 网格上的同相位频率在有小数的重投影坐标不等价；3+2+2=7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../../books/part-02-model/13-position-encoding.md#连续二维位置编码需要显式坐标身份) |
| [Natural Language Dictionaries: Learning Interpretable Decompositions of LLM Behavior](https://arxiv.org/html/2612.00242v1) | 2026-12-02 | 对描述—方向的保真、行为特异性和外部迁移分别验收；2+2+2=6 | 标准完成 | 仅报告，Ch5：行为字典的有限控制与基线，不是唯一机制 |
| [WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency](https://arxiv.org/html/2612.00270v1) | 2026-12-02 | 世界模型从感知保真推进到逐项状态/反馈验证，持久化和反事实基线各有结论；2+2+2=6 | 标准完成 | 仅报告，Ch25/66：限定审计域，不能用混合 benchmark 签发高风险部署 |
| [Espalier: Sparse Causal Interfaces from Joint First-Order Geometry](https://arxiv.org/html/2612.00450v1) | 2026-12-02 | 反事实变化通过子结构与子结构单独足以产生行为是不同 estimand；2+2+2=6 | 标准完成 | 仅报告，Ch5：配对干预的窄实证；不改独立充分性合同 |
| [Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression](https://arxiv.org/html/2612.00550v1) | 2026-12-02 | 短训让模型在 prefill/decode 都读同一压缩表示，chunk 锚点与层头预算分开；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#用-exact-entries-与残余-mass-共同归一化) |
| [Beyond Perfect Noise Models: Robust Preference Optimization for Vision-Language Alignment](https://arxiv.org/html/2612.00564v1) | 2026-12-02 | 标签转移估计可能错，显式纠错与鲁棒更新共同决定偏差；2+2+2=6 | 标准完成 | 仅报告，Ch34：受控对称翻转不是已识别的真实偏好噪声 |
| [Reciprocal World–Action Pretraining for Action-Only Control Across Embodiments](https://arxiv.org/html/2612.00657v1) | 2026-12-02 | 共同运动轨提供跨本体训练监督，部署时可以只走动作路径；2+2+2=6 | 标准完成 | 仅报告，Ch25/26：以图像运动做桥不等真实控制自动跨本体 |
| [Acquire, Preserve, or Abstain: Student-Aware Factual Knowledge Distillation](https://arxiv.org/html/2612.00676v1) | 2026-12-02 | 蒸馏按学生已有知识区分获得、保护、弃用，而非只追教师正确；2+2+2=6 | 标准完成 | 仅报告，Ch29/31：有限事实题的监督资格反例 |
| [RAVO: Reliability-Aware Visual On-Policy Distillation](https://arxiv.org/html/2612.00724v1) | 2026-12-02 | 可见特权不等有可教标签；正/负 teacher 与 student 的可验证表现决定蒸馏权；2+2+2=6 | 标准完成 | 仅报告，Ch29/31：适用于可验证视觉题，图像开放文本评分不自动等同 |
| [Equal Importance, Not Equal Area: Quantile Tokenization for Vision Backbones](https://arxiv.org/html/2612.00817v1) | 2026-12-02 | 保 token 数但移动 patch 边界，把均匀面积换成等重要性；2+2+2=6 | 标准完成 | 仅报告，Ch23：固定序列宽下的受限分配，不是统一 tokenizer |
| [StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning](https://arxiv.org/html/2612.00844v1) | 2026-12-02 | 保留位置与补偿被删 token 的 attention mass 互补；2+2+2=6 | 标准完成 | 仅报告，Ch23：代理补偿不是恢复被删 KV 或 exact attention |
| [Residual Ordered Action Tokenization](https://arxiv.org/html/2612.00919v1) | 2026-12-02 | 在不增码本的情况下用残差细化并保任意可解码前缀；2+2+2=6 | 标准完成 | 仅报告，Ch26：单纯轨迹重构与闭环成功不混读 |
| [Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents](https://arxiv.org/html/2612.00978v1) | 2026-12-02 | 分层指令、两种动作监督和在线 world-action 选择共同形成可评测操作控制；3+2+2=7 | 深入完成 | 仅报告，Ch25/26：大型训练与系统层共同变化，现有模型—控制 owner 足够 |
| [DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength](https://arxiv.org/html/2612.01075v1) | 2026-12-02 | 奖励相对重要度和离开基座的强度是两个可条件化接口；2+2+2=6 | 标准完成 | 仅报告，Ch24/31：小强度理论与实际多奖励部署需分开 |
| [Student Decisions Also Matter in On-Policy Distillation](https://arxiv.org/html/2612.01081v1) | 2026-12-02 | 在已通过题目的轨迹中，仅压低冲突 token 的教师牵引，保留失误轨的学习信号；2+2+2=6 | 标准完成 | 仅报告，Ch29/31：依独立 verifier 的 OPD 比较 |
| [It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models](https://arxiv.org/html/2612.01106v1) | 2026-12-02 | 写者格式而非评分者权重可支配 probe 信号；2+2+2=6 | 标准完成 | 仅报告，Ch5/66：不推广到任意代码，也不以 probe 替执行 |
| [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/html/2612.01237v1) | 2026-12-02 | 区分‘先提出更强候选’与‘试后由残差估计动力学假设’；2+2+2=6 | 标准完成 | 仅报告，Ch25：已知假设空间、冻结模型和特定 shift |
| [Distributed MoE Pretraining with DiLoCo: Routing Stability Under Infrequent Synchronization](https://arxiv.org/html/2612.01273v1) | 2026-12-02 | 专家/共享层的同步节奏是可独立破坏收敛的轴，不等 router 漂移；3+2+2=7 | 深入完成 | 仅报告，Ch36/21：同一轮训练的尺度与通信反例 |
| [Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization](https://arxiv.org/html/2612.01389v1) | 2026-12-02 | 随机旋转可换成代表性激活的离线对齐，同时保部署 Hadamard 结构；2+2+2=6 | 标准完成 | 仅报告，Ch49：校准代表性不是任意分布下的保证 |
| [Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression](https://arxiv.org/html/2612.01437v1) | 2026-12-02 | sink 的绝对数量、注意力质量以及被读取用途随尺度分离；2+2+2=6 | 标准完成 | 仅报告，Ch14/24：next-scale 图像模型的干预证据 |
| [Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization](https://arxiv.org/html/2612.01578v1) | 2026-12-02 | 选数据应覆盖任务梯度方向而不只最大化逐例相似；2+2+2=6 | 标准完成 | 仅报告，Ch27/29：分布、梯度提取与监督计算需匹配 |
| [Time-Reversal On-Policy Distillation for Video LLMs](https://arxiv.org/html/2612.01875v1) | 2026-12-02 | 同视频反向作为可控反事实，用 teacher 的条件差改善时序读出；2+2+2=6 | 标准完成 | 仅报告，Ch23/29：可逆视频和独立评测控制下的时向证据 |
| [Reusable Latent Reward Interfaces for Diffusion Alignment](https://arxiv.org/html/2612.02052v1) | 2026-12-02 | latent reward critic 不必一对一训练，兼容桥把 domain 和 reward identity 分开；2+2+2=6 | 标准完成 | 仅报告，Ch24/31：无额外偏好标注不等零适配 |
| [Refresh or Reweight? Two Kinds of Training–Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/html/2612.02058v1) | 2026-12-02 | 刷新只消除权重年龄的差额，同步权重后硬件/精度差仍可留下重要性权重偏差下界；3+2+2=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md#moe-route-replay-也属于-behavior-policy-identity) |
| [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/html/2612.02061v1) | 2026-12-02 | 固定抓取池后把生成式提取、数据入选和可扩展级联拆成可比较选择；2+2+2=6 | 标准完成 | 仅报告，Ch27：原始质量与训练收益分开，暂不主动修改章节 |
| [What and Where: Side-Decoupled Language-Image Pre-Training](https://arxiv.org/html/2612.02243v1) | 2026-12-02 | 视觉 patch 与 composer 由空间/语义不同监督互相读取，避免共用同一 token 集做两目标；2+2+2=6 | 标准完成 | 仅报告，Ch23：同编码器内部双表示的对照，保已有单流合法性 |
| [A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization](https://arxiv.org/html/2612.02327v1) | 2026-12-02 | 在只能访问分组平均奖赏的学习设定下分开低概率样本可见与策略类表达能力；2+2+2=6 | 标准完成 | 仅报告，Ch4/31：小模型/表格模型的条件理论 |
| [The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent](https://arxiv.org/html/2612.02334v1) | 2026-12-02 | 重尾 token 下，坐标归一化能改变词表规模与逼近迭代数关系；2+2+2=6 | 标准完成 | 仅报告，Ch4/28：bigram 和残差假设不等真实 Adam 扩展定律 |
| [OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights](https://arxiv.org/html/2612.02432v1) | 2026-12-02 | 文档页负例、轻量视觉适配、对比训练与解耦蒸馏的作用按任务拆开；2+2+2=6 | 标准完成 | 仅报告，Ch23/76：开源后训练有据，不是上游开源和性能普遍承诺 |
| [Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning](https://arxiv.org/html/2612.02448v1) | 2026-12-02 | 给整序列一个有界轮转权重会使 token 居中不再正确；用停止时刻导出前缀条件权重；3+2+2=7 | 深入完成 | 仅报告，Ch33：权重精确性不等所有 off-policy 偏差和总体效果消失 |
| [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/html/2612.02452v1) | 2026-12-02 | 同史不同动作分支和姿态回返是两个不同奖励合同；2+2+2=6 | 标准完成 | 仅报告，Ch25：条件一致性训练与已有世界状态合同并存 |
| [Separating causal texts from non-causal texts is not evidence of entropy production in language models](https://arxiv.org/html/2611.23049v3) | 2026-12-02 | 重要修订：恢复 leading-space 与句块 tokenizer 一致性后，先前证据结论反转；不重复评分 | 深入完成 | 仅报告，MODEL-TOKENIZER / Ch11：纠错范围只在指定测量；不采撤回版 |
| [Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models](https://arxiv.org/html/2611.16375v2) | 2026-12-02 | 重要修订：v2 首次同读/转移模块下对比七种 write 接口，并用有限精确 posterior 作离散验证；不重复评分 | 深入完成 | 仅报告，Ch22：受限状态容量/假设空间下的边界，不替长上下文 |
| [Supervised Evidential Learning in Next-Token Prediction](https://arxiv.org/html/2609.26268v2) | 2026-12-02 | 重要修订：不同语料、受控 exposure 与 contextual-consistency 分拆支持‘读到频次先验’但不意味 exposure 身份；不重复评分 | 深入完成 | 仅报告，Ch66/4：不把置信、证据浓度、精确训练计数合一 |
| [What Is in a WER? Reproducible Evaluation of Whisper for Sudanese Arabic](https://arxiv.org/html/2611.35185v2) | 2026-12-02 | 重要修订：反相双声道错误改变原始 WER，固定模型的分数不可在输入预处理失配下并读；不重复评分 | 深入完成 | 仅报告，Ch66：修复输入协议后复核受影响集，不作全面模型能力排名 |
| [Reinforcing Abstention in 3D-LLMs: Why the Starting Checkpoint Matters](https://arxiv.org/html/2612.00442v1) | 2026-12-02 | 同点云配对可答/不可答，分离起始权重、RL 与提示许可的影响；2+1+2=5 | 标准完成 | 仅报告，Ch66：受限点云的评估反例 |
| [ImproveAnyTask: An Autonomous Post-Training Harness for Iterative Model Self-Improvement](https://arxiv.org/html/2610.06347v2) | 2026-12-02 | 重要修订：策略选择新增 checkpoint-conditioned 修复与能力保留梯度对照；不重复评分 | 深入完成 | 仅报告，Ch29：梯度探针是资格筛选而非正式训练结果 |

## 候选证据

### [PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning](https://arxiv.org/html/2612.00077v1)

§§3–5 图1、表1 与路由固定池消融：固定 LoRA A/B 参数预算对共享 adapter、联合专家、独立专家做对照，分辨跨任务单次更新干扰和各任务优化进程不齐。PureLoRA+ 用验证选择各任务 checkpoint，在冻结特征上做协方差匹配与路由温度；FLEX 上报告收益，UCIT/TriGap 在匹配已近饱和时增益较少。联合训练不总是指标上界，但等 LoRA 参数不等训练 FLOPs、expert 存储、评估或运行时 routing 成本。

### [Benchmarking Neural Networks on Formal Language Classes](https://arxiv.org/html/2612.00199v1)

§§2–4、表1：按语言构造取样，以每类 30 种目标语言对 Transformer、普通 RNN、LSTM 比较，并为同一语言重复多个训练模型。Transformer 对部分 star-free 更好，但所测非 star-free regular 没达到识别条件；能逼近部分 CFG 的有限精确率不表示识别无限语言。分离采样覆盖、有限长度、训练方案与架构理论的硬注意力假设。

### [Revisiting Rotary Frequencies for Multi-View Attention](https://arxiv.org/html/2612.00223v1)

§3 图1–2：整数偏移 Δ 下 ω 和 ω+2πk 相位等价，跨相机投影通常落在 patch 之间，原等价立即失效；§4 混合 coarse 与 patch-harmonic fine frequencies。§5 表1和 RQ2/RQ3 结合 WorldRoPE、RealEstate10K 与零样本 DL3DV 控制连续坐标与频率变化；面积足迹过滤或深度误差的反侧留存。结论针对 camera-conditioned fractional alignment，不从多个视角提升推普通文本 RoPE 外推能力或抗错误几何。

### [Natural Language Dictionaries: Learning Interpretable Decompositions of LLM Behavior](https://arxiv.org/html/2612.00242v1)

§§3–6 表2–4 图2–3：训练软提示以区分行为内变异，再对应模型 activation 方向，由匹配描述与干预后输出评价。与 PCA、SAE 和专家分类对比，文字看来自然的方向可能并不忠实，跨集检测与方向特异性也不相同；Qwen3-4B-Instruct 核心实验中的人设/情绪等人口不代表全部模型行为。不给操纵具体安全行为的方法；评估器和同源模型可能同偏。

### [WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency](https://arxiv.org/html/2612.00270v1)

§§3–5 表2–3、图3–5 将预测与真实续轨对比，另用冻结帧 persistence skill 判断视觉相似是否只是静止，也按用途看错态与传播（不是同一单位或总体信任分）。GridWorld/iTHOR 的特定 causal-model 与皮相指标有明确差别，视频/合成/现实数据的假设及对照不共用；无通用因果、安全或隐私保证。

### [Espalier: Sparse Causal Interfaces from Joint First-Order Geometry](https://arxiv.org/html/2612.00450v1)

§2.1–2.4、§3.1–3.4 图1–2：固定任务/edge budget，在留出 GPT-2 Small IOI/Acronym 数据以有限 direct-mediation defect 检验选边；梯度近似保联合贡献的交叉项，固定其余条件确能改善多个 panel。主要量尺正好贴该优化目标，aggregate model distance 结果更混合；不能把传递反事实当子网络的整体充分性、唯一性或泛化。

### [Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression](https://arxiv.org/html/2612.00550v1)

§§2–4 图3–5：chunk 内各头的 scorer 保少量原 KV anchor，余项合成 summary；估计 head 对压缩敏感度分配 anchor budget；既有模型经适配在 prefill/decode 使用同种表示，以训练为代价避免只压历史或 decode 前临时丢 token。三 4B 基座含 full/hybrid 架构和若干现成压缩基线，长程/普通测试及 `attention-only` 与整体性能不同；不把 anchor 身份当完整历史、更不声称 exact dense 或可任意跨租户缓存。

### [Beyond Perfect Noise Models: Robust Preference Optimization for Vision-Language Alignment](https://arxiv.org/html/2612.00564v1)

§3–4 表1–3、图2：TRIPO 将偏好标签腐蚀模型和降低异常样本梯度影响分开，在同 RLAIF-V/LLaVA-v1.5-7B 及人工翻转的设置对比 DPO 和 baseline。噪声率及 margin 对目标解释敏感；实际分布可能按样本/任务/视觉难度偏斜，不能由合成噪声提高分数识别标注者真偏好或整个 VLM 更安全。

### [Reciprocal World–Action Pretraining for Action-Only Control Across Embodiments](https://arxiv.org/html/2612.00657v1)

§§3–4 图1–3：独立加噪的未来图像、动作和 2D motion-track 在预训练双向交换信息；图像运动表征为没有控制标签的人类视频提供共享目标，原生机器人动作仍各有局部坐标。仿真和实物及耦合消融只验证给定本体，在线不必生成未来视频与训练不得无监督混读；任务跟踪、绑定校准和安全限制仍各自验收。

### [Acquire, Preserve, or Abstain: Student-Aware Factual Knowledge Distillation](https://arxiv.org/html/2612.00676v1)

§4–5 表1–2 图1–4 将 teacher 正误和蒸馏前学生状态做分层，观察正确新事实的习得难度及错误冲突覆盖已有答案。ApaKD 依 teacher 一致性、学生稳定性和分歧提出采纳/保护/不更新，双 teacher–student pair 和四事实 QA 支持窄性能分解。判断信号不是事实核验；回答保持不证明知识无变化，不免费移到推理分布。

### [RAVO: Reliability-Aware Visual On-Policy Distillation](https://arxiv.org/html/2612.00724v1)

§3图3、§4表1/消融：为共享学生快照的特权区域、弱视觉条件教师及完整图学生分别采样/验证，再决样本是否把 teacher logits 给 student-sampled prefix，另配 RLVR。和同 backbone post-training 比较支持‘crop 可见’不足替代 teacher 真能用；独立采样、评分和更强 teacher 额外训练付费。没有证任意任务样本质量可靠。

### [Equal Importance, Not Equal Area: Quantile Tokenization for Vision Backbones](https://arxiv.org/html/2612.00817v1)

§3式2/图2–4 用可微 CDF 反演分配恰好 N 个视觉区域，均匀密度退化为普通网格，并在 token 中心采位置编码。§4 对 attention/SSM 五种 backbone、低/高输入像素和匹配参数对照，区分模型 change 与额外像素；分类/检测局部受益不等任意任务信息份额最优。提取 importance 和重采样的延迟不能只算下游 N。

### [StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning](https://arxiv.org/html/2612.00844v1)

§3图 1–2、§4同时/单独移除位置保留和按代表数量对数校正，LLaVA-1.5 7B/13B 的窄 token 预算下显示两个补偿叠加才较接近未剪枝层间视觉比重。数量和少量无标定校准不恢复具体被删除证据/其 value，离线测量也不是所有任务可在同一集成 kernel 得益。

### [Residual Ordered Action Tokenization](https://arxiv.org/html/2612.00919v1)

方法图1–4 将 OAT 基码、残差码与交错顺序分开；表1–3 同时记录解码 token 预算、重构误差、模拟任务成功；真实图10试验少且特定本体。多码阶段增加生成预算和在线延迟可能性，灵活前缀不说明动作可安全执行/无限时域稳定。

### [Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents](https://arxiv.org/html/2612.00978v1)

§§2–4 图1–2 等给短动作/中间子任务/长指令树与 latent/物理动作接口，按来源对视频与操控数据对齐；训练模型共享参数、部署按动作候选调 world model，而不是每一步都生成完整视觉。规模和任务迁移对照应按 zero/one/few-shot、单任务或序列、sim/real、是否调用上层 agent 分开。指标同时受数据覆盖、监督、模型和 agent harness 影响；不以论文成绩跨厂商保证可控，不报未核价格、训练限制或安全承诺。

### [DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength](https://arxiv.org/html/2612.01075v1)

§§3–5 从基座确定参考 reward scale，改写可取零 strength 的训练目标，同时按两控制条件给多个奖励、保基座锚点。驻点与 KL 正则最优的联系依小强度近似；受测图像/人或自动分项不是任意旋钮值所称真实质量的单调保证。内部训练/采样评估与部署验证均付费。


### [Student Decisions Also Matter in On-Policy Distillation](https://arxiv.org/html/2612.01081v1)

§3图2 先以答案验证资格判断学生轨，再识别 teacher 低看 student 已选 token 的位置并施选择性锚定；§4表1–4图3 的两个 teacher/student 规模变化和组件消融分开测 acquisition 与 degradation。数学 verifier 能比较答案不保证 intermediate token 固定为真，采样质量回归、蒸馏/基线与最终任务人口分开；不是拒绝所有 teacher 改写。

### [It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models](https://arxiv.org/html/2612.01106v1)

§4.1–4.8、§5表1–2图2–3 对六个 base/instruct pair 保留逐任务 AUROC、同任务混合正负、标准化读取，并交叉交换 writer/reader；同权重用 completion 格式书写是关键对照。HumanEval/MBPP 与预注册规则支持 signal 随所写样本，而不证明微调本身移除了正确性信息，也不认证代码/安全；不可见失败、格式和任务困难度要分别控制。

### [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/html/2612.01237v1)

§§3–5.3 表1–3 图1–2 定义执行中隐藏触发的四类变化，与重排 proposal 的检索/CEM 和用已发生块的残差更新离散候选信念分别对照，控制 planner seed、预测次数、是否拥有 shift 线索。冻结 predictor 不等不学习部署状态；只在预定义候选族、合成训练与模拟测试中证效果，不保证识别任意动力学或控制安全。

### [Distributed MoE Pretraining with DiLoCo: Routing Stability Under Infrequent Synchronization](https://arxiv.org/html/2612.01273v1)

§§4–5.5 表2–5、图2–5 对 35 个训练设置，在同步与不同 local-step interval 比较 MoE/dense、路由专家重叠与分层参数漂移。路由分歧主要在较早阶段，选择性延后 MoE 部分相对共享层同步会使后期结果更差，部分 router-only 补救没有必要。真实训练机群/网络拓扑、更新实际字节、optimizer 和小模型覆盖限制迁移；不能由低分歧推出任意更稀同步或生产等质量。

### [Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization](https://arxiv.org/html/2612.01389v1)

§§3–4 用 flat-target surrogate 决定有符号置换，保持快速 Hadamard 结构，与随机旋转对不同层和校准来源对照；§5.1表1用 RULER-4096/2-bit asymmetric K与V 不同量化粒度测 KV。在某些层或校准代表性差时非统一增益，融合、校准搜索、导出 identity、prefill/decoding 真实成本要分开；不由离线分布或任务分数直接签净速。

### [Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression](https://arxiv.org/html/2612.01437v1)

§§4–6 图2–5、表1–3 对镜像输入/固定网格、同图像码改文本以及冻结旧 cache 的 donor-value 交换做区分：早期网格锚点不必是空读，随后读者角色可变化。对比还需匹配 scale/source 与 readout；具体干预的关联不代表所有视觉/AR sink 是机制或 pruning 安全。

### [Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization](https://arxiv.org/html/2612.01578v1)

§4以扰动验证梯度提稳健子空间，组合目标把重复方向的边际贡献与单条近似程度拆开；§5表1–3、图2 在同候选与预算消融子空间和多样性项，跟随验证梯度的分布有选择偏向。频繁取梯度/训练 checkpoint 与选择费要计入，不能从少量训练题提升推广任务无关数据通用。

### [Time-Reversal On-Policy Distillation for Video LLMs](https://arxiv.org/html/2612.01875v1)

§3图1–3 显式区分中间层探针读到方向和模型输出能否表达方向；使用正/反视频的冻结 teacher 分布差作 student-prefix 蒸馏。§4表1–4 比同数据 SFT/不同 teacher 及移除组件，并看一般视频能力的非目标变化；对顺序不影响答案的视频不应强加翻转，不断言跨所谓因果、导航或动作世界模型皆有效。

### [Reusable Latent Reward Interfaces for Diffusion Alignment](https://arxiv.org/html/2612.02052v1)

图1、表1–4及图4 分开验证 noisy latent 评分、fixed critic 跨异 latent space 映射及下游 post-training/inference-time alignment，以原 decoded scorer 作为代价和质量对照。测试有 FLUX、Z-Image 等有限 backbone 并依各 noise/time 与 bridge 数据；跨尺度奖励、代理偏好偏差、bridge 训练和额外候选全付，不说任意 latent 或 generator 即插即用。

### [Refresh or Reweight? Two Kinds of Training–Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/html/2612.02058v1)

§3.1–3.4/表1 对模型/engine 产生的数据将可刷新 lag 和同权 engine discrepancy 分开；有界 importance weight 在目标质量超界（leak）时，偏差不可能全修，有限 top-K 只能估计。§4以刷新时/两次之间的 leak 作归因，再按预算切换刷新和截断；§5、附录表10–11 看九设置 stale/async/FP8/NVFP4 与有限 Qwen3（至 8B），种子差异、连续选择误差、原始 top-K 及同步/重新起动的总开销必须保留。只采可区分来源，不称重权重严格恢复链路。

### [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/html/2612.02061v1)

v1 §§3–6 图2–5表1/2/4：用自然语言数据规范抽取或拒绝 HTML，而非改写内容；用快速过滤/选择与学生 extraction 级联近似，固定 Common Crawl 池比较 DCLM/Nemotron 及 157M/1B/2.9B 的 bpb、目标 MMLU 变化。保留提取幻觉、格式问题、域混合、预算/重复限制及模型评审并非真值。作者 [Open source pipeline](https://github.com/marin-community/generative-curation) 和 [Atlantic-CC HF 数据](https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0/commits/main)有本窗材料；未下载或计全量，不能由标称 17.1T 推出无重复、授权已验或零内容生成。

### [What and Where: Side-Decoupled Language-Image Pre-Training](https://arxiv.org/html/2612.02243v1)

§3 图2 让小 composer 集接 caption supervision、patch 路按冻结 SSL 空间信号保留，双向读写不是两个无联络的编码器。§4表3–5用同 Cambrian 与 Qwen3-8B frozen-encoder 口径对照视觉空间/语言，还看机器人指标；图4–5及表10–11区分传播、composer 数、预训练规模，局部梯度余弦不是因果充分性。不能由 depth/VQA 均衡签发任意机器人环境或计算同费。

### [A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization](https://arxiv.org/html/2612.02327v1)

§§3–5 的 canonical family 把 target 可观察性、额外计算和直接 policy 类的可表达性分开，group size 与 base 成功率决定未抽到罕见轨迹的风险；饱和会让组内优势衰减，不等各类代理优化无信号。格点/表格环境和小 Transformer 模拟只支持建模假设，非实际 GRPO/RLVR 的最优参数或可学保证。

### [The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent](https://arxiv.org/html/2612.02334v1)

§§2–4表1图2–5 用 Zipf 线性 bigram、相对误差和特定步长/振荡分布得 GD/SD 词表维度依赖，合成与 OpenWebText 接受的是缩减模型的预测，不是深层 Transformer、AdamW 或设备成本复现。局部阶数依阈值和分布，保影响稀有词更新的解释而不报通用训练加速。

### [OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights](https://arxiv.org/html/2612.02432v1)

§2–5 图2–4、表1–3 在 Qwen3.5 同 encoder 下分别核训练实际采样和原记录数，解耦蒸馏/视觉 LoRA/页级负例的控制，以及 MMEB-V2 36 图像 hit@1 与 24 VisDoc nDCG@5 的不同协议，不能拼成同一绝对指标。原件 [项目](https://ucsc-vlaa.github.io/OpenEmbed/)、[代码](https://github.com/UCSC-VLAA/OpenEmbed)、[HF 数据提交](https://huggingface.co/datasets/UCSC-VLAA/OpenEmbed-Data/commit/2f92e9500772f54bca28d26a94e90ecc7956b780)（12/01 20:57:21 UTC→BJT 12/02）及附录 L 明确发布边界；权重条款与不同数据许可单列，不声称也开放上游预训练或全量 provenance 已独立审核。

### [Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning](https://arxiv.org/html/2612.02448v1)

§3图2区别 token-score 与受序列比率影响的权重；§4图3表1等以运行比率 optional stopping 替代事后边界，于其假设下得闭式前缀期望，stop-and-mask 与 freeze-and-continue 不是同 policy。§5–6 表2–4 在相同方法不同 correction 对照 Qwen 数种规模/设置的训练 collapse 和 accuracy；存在前缀阈值、有效样本权重、请求支持和数据人群的成本。不是 token 居中加一个平均数，不证明任意有限样本或不含路由回放的生产训练都可靠。

### [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/html/2612.02452v1)

§3.1–3.3 在同历史匹配噪声的跨动作分支只对共同可见区域奖励，在闭环路径的 pose-matched revisit 对场景恢复另奖，并逐级引入 action/quality 与一致性；§4–5 表1–3 验单/多环和长度、训练消融与 VBench 的区别。没有运行时 reward 求解不等闭环状态已无误；其几何、语义得分和暂时同视角不是遮挡处真实状态保证。

### [Separating causal texts from non-causal texts is not evidence of entropy production in language models](https://arxiv.org/html/2611.23049v3)

当前官方 Replacement 链指向 v3；旧稿的结论不用于正面证据。v3 §§2.2/2.5 表1/4 比较整串重 tokenizer 与回拼已 tokenized 句块，复原前导空格后在所测文本消除二者不一致并复现原研究的统计量；§3–4 表明区分 causal/non-causal 文本仍不能认证 entropy-production 解释，固定或改比较设置会改变推论。是输入构造/证明目标的纠正，不外推所有熵概念或语言模型不存在方向性。

### [Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models](https://arxiv.org/html/2611.16375v2)

[v1](https://arxiv.org/html/2611.16375v1) 已给 latent-state 递推与稀疏证据回忆。v2 §§3–5,7–9 表1–3 图2–4 将预测、过滤和 frozen LM 的 gated write 分开，扩多 seed、超过训练 horizon、七接口及 stochastic exact posterior 对照。§9 表3 的两个分支都用精确 posterior 作辅助监督与验证 checkpoint 选择依据，并非只因假设空间小便自动学习正确后验；不要与附录另列的 oracle-free 人口混读。M=32 受限模型仍落后 full-context，附录 MultiRC 也偏弱；不是无损历史或一般后验估计。

### [Supervised Evidential Learning in Next-Token Prediction](https://arxiv.org/html/2609.26268v2)

[v1](https://arxiv.org/html/2609.26268v1) 已有 evidence 强度与 next-token 方向分离；v2 §§2–4 表1–2 图1–2 新 Emma、人工曝光注入与另一监督目标。根据 log concentration 与 count 做置信控制后有局部相关，注入的真实 count 增量并未相应直接传给浓度；自然未平衡人口下常数可胜。小型 character task 支持代理诊断，不能当个人实质 exposure 审计、校准或 deferral 保证。

### [What Is in a WER? Reproducible Evaluation of Whisper for Sudanese Arabic](https://arxiv.org/html/2611.35185v2)

[v1](https://arxiv.org/html/2611.35185v1) 的平均双声道操作使 SDN test 58 例几近静音；v2 §§3–5、附录表3 在保 checkpoints/decoder 的条件重解这部分并抽核不受影响控制组，再分 raw/basic/norm WER。个别模型趋势不与总 WER 一致；有些 WER 变化是正字法而非感知。保固定音频 fingerprint、分区、channel 变换、归一和受影响 sample identity；不据此推所有 Whisper 型号/方言。

### [Reinforcing Abstention in 3D-LLMs: Why the Starting Checkpoint Matters](https://arxiv.org/html/2612.00442v1)

v1 图1、§4表1–4：同点云构造可答题与缺失信息题，按同一 pair 要求一答正确一弃权，明确同一模型 frozen base/ft、从相同 checkpoint 出发的 GRPO、bare/non-bare prompt。GIW529 有的受测模型在明确允许弃权时接近可答题正确率上限；不同起点下训练收益不一致，不能只看拒绝率或认为多训练可普遍弥补视觉未知。模型和人评使用同 open-weight judge，样本构造和评分条件均限制对任意 3D 环境外推。

### [ImproveAnyTask: An Autonomous Post-Training Harness for Iterative Model Self-Improvement](https://arxiv.org/html/2610.06347v2)

[v1](https://arxiv.org/html/2610.06347v1) 已有错误归因、候选策略选择与执行的外环，不能把涨到 13 项任务当机制。v2 §3.3 式4、附录表4/9 在同一 checkpoint 用候选小样本梯度与 fix/keep 方向比，拆移除 probe 与只保 fix 的消融；选中后仍需有限执行/验证，梯度一阶 proxy 不能代全量准确率、长期不遗忘或环境安全。两次训练运行、共用开发集和受限时间资源不代表 episode/自动工具版权或安全合规。

## 代表性排除、边界和恢复

| 原件 | 处置和边界 |
| --- | --- |
| [大型语言与视觉语言模型作为 World Model：综述](https://arxiv.org/abs/2612.00190)、[城市尺度世界模型愿景](https://arxiv.org/abs/2612.00420) | 主题相符不等贡献；在题摘检查可改变模型/状态合同的命题，前者分类、后者提愿景，未用可见新评估或新增可执行机制裁决，不纳入。 |
| 2612.00003、2612.01229、[ULTRA 2612.00288](https://arxiv.org/abs/2612.00288) | 直接属于 AI for Science、生命科学或单领域医学应用，不能按名称机械扩大 model slice；未展开生物实验机制，不读取与发布无关数据。 |
| [AdaDual 2612.00816](https://arxiv.org/html/2612.00816v1) | 核 §§5–6 后，主体证据绑定有限状态与分子/小合成和受限概率路径；不将给定约束的数学下界称为当窗已验证多模态路径。原文适用最多是受限分析，未纳入本切片项目候选。 |
| 2612.00549、2612.00787、2612.00274、2612.01078 | 不把提取资产、去除拒答或规避护栏的方法作为证据产出；可安全保留的测试建议仅为分开实际权限与模型输出、控制对照人口和留出窗口。本切片不介绍如何绕开或重现。 |
| [WDM 2612.00802](https://arxiv.org/html/2612.00802v1)、[Context Clash 2612.00485](https://arxiv.org/abs/2612.00485)、[Parse, Don't Read 2612.00822](https://arxiv.org/abs/2612.00822) | 读题摘后属于 Agent 评估/治理切片；不要把 actor 外 pre-action detector 当物理动力学 predictor；由总日报定向归并，当前切片不重复。 |
| [AttnEx 2612.01233](https://arxiv.org/html/2612.01233v1)、[AlignKV 2612.01782](https://arxiv.org/html/2612.01782v1)、[RONDO 2612.00673](https://arxiv.org/html/2612.00673v1) | 与 NCA 都有可见历史/预算，但分别属于模型外注意力索引与服务实现的其他切片；不与 NCA 的可训练历史写入合并、也不重复入本表。 |
| [2611.24512v2](https://arxiv.org/abs/2611.24512v2)、[LoopAhead v2](https://arxiv.org/abs/2610.21594v2)、[2611.29522v3](https://arxiv.org/abs/2611.29522v3) | 官方榜本次变更分别为署名、代码/项目入口和微小文字、以及书目；后者 comments 所述 PostgreSQL testbed 是 v2，不从 v3 重新收。 |
| [QuantStream3D v2](https://arxiv.org/html/2611.27901v2) | 与 v1 对比图1/3 和表4/8、附录 D：混合精度缓存、QAD 与几何量尺已在原稿；v2 补[作者 artifact](https://github.com/ZunhaiSu/QuantStream3D)，是复现入口变化，未见独立新读写协议或精度合同，不重收技术贡献，也未编译或跑 CUDA。 |
| [SpikeWorld v2](https://arxiv.org/html/2608.07712v2)、[稀疏头持续 RL v2](https://arxiv.org/html/2610.21336v2)、[EmoWorld v2](https://arxiv.org/html/2608.06231v2) | 原版本与本次标题/设置核对的反例：SpikeWorld 围绕既有冻结主干＋外部状态增加了 replay 与存储粒度，稀疏头仍是同社群 partition/同主要对照，EmoWorld 仍在气氛/语义/时间 steering 三块内更新试验配方；未用其新任务/呈现增量代替本项目尚缺的独立合同。 |

三项书稿整合由 Books 独立写入者完成，本切片作者只实际写后复核：Ch13 细频率未冒充离散格点上的新信息；Ch33 不把 top-k 尾部下界当任意任务的梯度偏差估计；Ch45 对齐逐块写入、暂不可读窗口与近似/精确条目，保静态吞吐估算边界。源证据与落盘相邻段可核，未声称运行或复现。其余独立验收由总日报复核者记录。
