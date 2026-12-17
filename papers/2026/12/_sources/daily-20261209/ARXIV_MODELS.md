# SRC-ARXIV：模型、训练算法和多模态切片

窗口：北京时间 2026-12-08 完整自然日。官方 [公告说明](https://info.arxiv.org/help/availability.html#announcement-schedule) 中 Mon 20:00 America/New_York 对应次日北京；以下 New 同批页头是 Tuesday, 8 December 2026。公告依据证明日期，不用提交戳、不使用 Catchup。

## 主题入口与止点

- [CL](https://arxiv.org/list/cs.CL/new?show=1000) 133/92/150、[LG](https://arxiv.org/list/cs.LG/new?show=1000) 304/258/365、[AI](https://arxiv.org/list/cs.AI/new?show=1000) 224/327/350、[CV](https://arxiv.org/list/cs.CV/new?show=1000) 451/89/241、[RO](https://arxiv.org/list/cs.RO/new?show=1000) 212/41/82；数字依次为官方 New/Cross/Replacement，重试后每页实读结束边界和页脚。跨类有重复，不相加为唯一候选。
- 通过主题搜索加标题查漏获取线索：长上下文/mixer/状态驻留/选择器、训练数据及优化曲线、off-policy/蒸馏/粒度/验证、多模态 state/counterfactual、生成调度、世界模型与 VLA 闭环；完整题摘语义决定是否影响具体设计。Replacement 只定位撤回、已采命题的纠错或有新增证据的实改；不展开重复、宽列表或无关领域。
- 在上述各页同日段先按 title 取并集线索：`attention/mixer/long-context/latent reasoning/tokeniz*`、`pretraining/post-training/on-policy/distill/RLVR/GRPO/preference/rollout`、`diffusion/vision-language/world model/world-action/VLA/embod*`；再按标题查漏（如 `Averages Hide Needles`、`Same Noise, Different Step`），对相关/含混 New/Cross 读公告的完整摘要并按 ID 合并。Replacement 搜正文自述 `withdraw/correct/substant*/experiment/added`，遇已采用或主张可能受损的具名家族查精确版本，不令每个替换作待办。
- 代表排除：[2612.08438](https://arxiv.org/abs/2612.08438v1) 对已投影的源视图作稀疏视角 3DGS 渲染修复，虽有局部条件机制，未建立基础模型生成/状态或成本边界；[2612.08044](https://arxiv.org/abs/2612.08044v1) 特定果园采摘世界模型，未给跨系统可用机制；[2612.08555](https://arxiv.org/abs/2612.08555v1) 是连续扩散文本表示综述，本次未见修正的原始模型机制/证据。医疗 ECG/X-ray、材料与领域检测仍不纳入主线。

## 撤回与改判

- [2605.00333v3](https://arxiv.org/abs/2605.00333v3) 官方 CL/LG Replacement（Dec8）确认作者撤回：多个 baseline、实现和引用问题使中心主张失效。原 [05-05 日报](../../../05/05/README.md) 只列争议、无正面采用；按合同去掉现行入选、评分及未决占位，不编辑历史原始审阅。精确 ID／标题未见 Books 命中。
- [2410.14743v2](https://arxiv.org/abs/2410.14743v2) 官方撤回，不入选；既有 Books 与正式报告未见采用。其他领域的撤回只作排除，不延伸到相关方法/实验。12-07 已处理的明确撤回不重复作为本日事件。
- 独立抽核纠正：视觉缓存干预时不能把卷积路径留下当作全 state 已清除；对照式 OPD 的配对只是给信用，不用修好分支作训练标注；早期作者产品版本与当日完整可读稿分账。

## 当前证据

### [Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache](https://arxiv.org/html/2612.08134v1)

3+2+3=8，深入完成。把图像边界的 K/V、递推状态和卷积缓冲分成三种独立载荷。v1 §3–6、表2–3：在最后一个 image token 后作单次拟干预，再让问题与答案消费。0.8B 四任务用有图/无图准确率之差归一；删视觉 KV 后阅读增益几乎消失，清递推但留卷积仍有较高增益，清两者进一步下降。配对、matched noise、4B 小样本和 loss/大小写反例限制解释。量化是仿真 cache，不是显存/吞吐实测。 本次处置：整合。

### [Causally De-duplicated On-Policy Distillation](https://arxiv.org/html/2612.08461v1)

3+2+3=8，深入完成。学生轨迹的局部纠错位置与真正接收训练标签的状态分责。v1 §3–5、App A：教师确定性修一步，用共享随机性成对续写和终局 verifier 定义修复差，再从学生表示训练小读出器；只在原学生状态施 reverse KL，没有拿教师修复的后缀当标签。预算匹配含校准滚动，局部排序仍有误、Qwen 与 Distill 任务边界、配对条件外不保证根因。 本次处置：整合。

### [How Much of Post-Training Is an Input?](https://arxiv.org/html/2612.08718v1)

2+2+3=7，深入完成。日志分布帐与任务分数分开，不用某个 prompt 提分宣布等价替代 DPO。v1 §2–4 / 表1–2：用目标模型在留出提示上的自身响应定义恢复 KL 比，三 checkpoint 对照。受测文本搜索只恢复极少，软向量可恢复约三分之二的这项 KL；单句蒸馏能被文本部分恢复的正控制，与同一句子生成偏好对后 DPO 不同。不证明文本普遍不能替代后训练，也不等恢复总体能力。 本次处置：仅报告。

### [Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention](https://arxiv.org/html/2612.08728v1)

3+2+2=7，深入完成。把 gate 粒度从通道改成能按 GEMM tile 分摊的组，避免将可用衰减范围和指数算术绑定在一起。v1 §3–5：GDN 每头同一衰减、KDA 每通道不同，SDA 将每组同衰减作为可与 GEMM 分离的结构，逐组积累，同时须维护块边界局部变换。35B 只有一训练种子，128K RULER 有反侧；与指定 FLA 参考实现的 kernel/训练速度不能归给结构全额，更不外推到其他硬件。官方项目由作者库与当窗公告佐证，不回填旧 teaser。 本次处置：仅报告。

### [Waypoint-2: A Separable Causal Video World Model for Real-Time Streaming on Consumer Devices](https://arxiv.org/html/2612.08135v1)

3+2+2=7，深入完成。一帧固定的历史条件只编码一次，把每次去噪的计算交给小帧内解码器。v1 §4–6 / 表3–4：长历史在大 causal encoder 按帧维护，frame-local decoder 重复去噪；训练也可复用同一编码抽多个噪声，并先训 T2I decoder 再联合、最后切因果。固定模型成本对照非严格同质图像质量对照，边缘帧率是作者具体试验，延迟／显存由上下文和 codec 决定。早期产品 beta 不是技术报告首公开。 本次处置：仅报告。

### [Sufficient Before Necessary: Redundant Visual Pathways in Vision-Language Models](https://arxiv.org/html/2612.08358v1)

2+2+2=6，标准完成。单条视觉线路既可能早已充分，又因另一路代偿而在消融中不必要。v1 §3–6：真图/空白图之间补丁和遮断；同测末 token residual 与 image-token contributions，分别移除影响有限、共同移除更大。因变量是单答案 token 排名、任务限物体识别，提示也影响效应；不要把充分性当所有视觉输出都需要同一层。 本次处置：仅报告。

### [The Relational Geometry of Attention](https://arxiv.org/html/2612.08331v1)

2+2+2=6，标准完成。SVD 模态按强度排列不暴露交换 token 后的相对方向，对称与反对称可分解。v1 §§3–4 对 QK 矩阵作共享线投影及有向平面分解，交换 token 分别保持、翻转分数；视觉关系对照分开绝对重建和语义归因，局部编辑不能推出一般注意力因果或 Transformer 使用唯一电路。 本次处置：仅报告。

### [Learning What to Look At: Visual-Advantage On-Policy Distillation for MLLMs](https://arxiv.org/html/2612.08163v1)

2+2+2=6，标准完成。同教师的可见和受损视图先分离语言先验，再加强视觉依赖 token 的蒸馏权。v1 Method、表1–2 和 language-prior robustness：同学生前缀比较参考视图与受损视图 logits，再重构目标；破坏视图不总只去视觉、额外 teacher pass 计入成本。多个细粒度感知任务作者证据不证明所有任务上用图或对齐到真实因果。 本次处置：仅报告。

### [SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization](https://arxiv.org/html/2612.08480v1)

3+2+3=8，深入完成。异步 rollout 下，权重的归一化和减基线必须用同一非负测度才保平移抵消。v1 §2–4、表1–2：区分按旧策略修正、让 learner 计算造成的尾权重、和以同一桥分布同时生成 importance 与中心项的近似。前者改变目标或样本支持，后者限制偏差但不能恢复所有支持。密集/MoE 异步试验依赖 metadata，路由差异和全局 staleness 未被一个公式消除。 本次处置：仅报告。

### [Fine-Tuned or Just Prompted? Pitfalls in Evaluating Reasoning Compression for Small Language Models](https://arxiv.org/html/2612.09347v1)

2+2+3=7，深入完成。短推理微调必须对齐未微调短提示基线，同时控制 grader 和解码种子。v1 §§2–5、表2：三小模型、6000 样本与预先登记比较，短化目标省 token，仍没有达到替换 concise prompt 的阈值。严格 grader 会偏拒绝某模型、共享种子造成聚集、composite grader/追加种子改变效应量；不推出微调无价值。 本次处置：仅报告。

### [An Outdated Tokenizer Setting Overstates RMU Unlearning on Tiny Aya](https://arxiv.org/html/2612.10024v1)

2+2+3=7，深入完成。防御验收把 tokenizer、模板和实际交付工件一起绑定，旧配置的评估分不能代签新版本。v1 §3–5、限制：同权重换回正式 tokenizer 后，部分早期防护评价结论不成立；另有范围内的能力代价。只采用版本绑定、配对回归和部署证据边界；不记录导致护栏失效的配置、短训恢复方案或生物材料，不称模型已安全。 本次处置：仅报告。

### [Style, Not Capability: Question-Type Invariance Reveals What Distillation Transfers](https://arxiv.org/html/2612.10488v1)

3+2+2=7，深入完成。用去格式反事实、事实名单和思考模式对照，将答案风格与能力增量分开。v1 §2–6：固定背景×CoT×末答案来源的析因，四个 judge 中有源同族，去 Markdown 使其中一个的大部分优势消失，其他未必；独立 IFEval/C-Eval 有较小增量和事实核验仍见局部差额。不把格式消融视为推理能力零变化。 本次处置：仅报告。

### [Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention](https://arxiv.org/html/2612.09983v1)

3+2+2=7，深入完成。保留粗块而非删块还不够；均值摘要漏算指数质量，需要协方差修正和可精确保留的罕见项。v1 §3–5、表1：Gaussian tilt 按 query 改正质量和加权值，分出精确 outliers，再由误差预算决定精化块。相等预算均值方案在部分长度差于直接稀疏，模型、索引和校准域限制结果；摘要驱逐是近似状态不是原 KV 可无损还原。与前一日 LoD 同设计压力，非同论文或直接代际。 本次处置：仅报告。

### [Tessera: Composing Structured Sparse Attention with Calibrated Coverage for Long-Context Prefilling](https://arxiv.org/html/2612.10092v1)

3+2+2=7，深入完成。预填充按 head/片段组合多种结构掩码，校准选择停点而不按同一个稀疏率承诺质量。v1 §3–4 / 表1：共享 probe 估候选 primitive 的并集质量，以预算化 coverage 决定选择、共用 kernel；保留 mass 的风险界限以样本和假设为条件，任务正确性、任意分布漂移和端到端延迟无同一保证。 本次处置：仅报告。

### [GALA: Global Amortized Latent Attention for KV Cache Compression](https://arxiv.org/html/2612.10105v1)

2+2+3=7，深入完成。共享第一访问 base 再为每次绕回保残差，不能拿访问间相似性直接授权共用同一 KV。v1 §§3–5，匹配 390M-token pilot 对照不同架构、最终蒸馏/更新快照分开；loop-local 与跨访问有可测差，但数学和术语提取有降幅。量化 KV payload 不是峰值 HBM/所有消费者性能，仍需精度和重建预算。 本次处置：仅报告。

### [Same Noise, Different Step: Coupled Counterfactual Probes for Choosing Where Language Models Branch](https://arxiv.org/html/2612.10605v1)

3+2+2=7，深入完成。候选分叉优先级用同噪声成对续写估计，小步探针只作完整续写的控制变量。v1 §§3–5/表1–2：共噪声不改变单条采样分布，正相关时降低差值方差；短探针直接代替完整续写有偏，控制变量和保留直测使代价不同。与 CD-OPD 的训练信用共享原理，不是同方法或所有搜索的无偏保证。 本次处置：仅报告。

### [Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR](https://arxiv.org/html/2612.11646v1)

2+2+2=6，标准完成。可解析的失败输出中只在特定负优势组重分信用，格式错或成功仍保原语义。v1 §§3–5：冻结 reread 标注器、中心化权重保平均尺度，持出设计分离 variance 与单纯 content focus；tagger 不真是因果裁决，格式失败、同奖励组、领域漂移保均匀规则。 本次处置：仅报告。

### [Δ-Plan: World-Model Planning Before the Next Frame via Differential Solution Tracking](https://arxiv.org/html/2612.08946v1)

2+2+2=6，标准完成。把依赖新观测的反馈步骤缩短到应用预先算的局部敏感度。v1 §II–V：准备阶段另算局部导数和分解，反馈接收新帧后才作小修正；预测和近似对齐误差非零，大扰动或约束活动集变化不能替代重新规划。九模拟任务不等实机安全。 本次处置：仅报告。

### [A Scaling Law for Injected Knowledge over Occurrence Frequency, Model Size, and Token Budget](https://arxiv.org/html/2612.10204v1)

2+2+3=7，深入完成。事实重复次数须和模型大小、全训练 token 预算联合标定，而非只数样本。v1 精确作者稿：伪词实体消除 base corpus 的直接匹配，三关系、四选一作为局部测量；拟合后外推模型、token 和 held-out 频次仍是同构语料/模型族。多种数据或开放问答未验证。 本次处置：仅报告。

### [Strong Post-Training from Permissive, Reasoning-Dominant, Web-Scale Pretraining](https://arxiv.org/html/2612.10296v1)

2+2+2=6，标准完成。具有许可限制的预训练配方对后训练的增益要在匹配总算力下与成分拆开。v1 同 1.7B/300B recipe 从训练起加入 reasoning/instruction 之后固定后训练，并另做保留/排除某源的证据。收益主要推理与指令跟随，一般语言理解仍有差距，同语料成分可能跨阶段交叠，不能推出许可属性本身导致差额。 本次处置：仅报告。
