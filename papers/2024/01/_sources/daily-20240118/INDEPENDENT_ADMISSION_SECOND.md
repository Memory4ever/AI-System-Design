# 2024-01-18 Daily：补批准入与重要差分

复核者：本对话主协调者，非作者。只核北京时间 2024-01-17，[原榜](https://web.archive.org/web/20240117051941id_/https://arxiv.org/list/cs/new) SHA-256 `40df47fa7206d352a1290a72487d56efd1e24cccf4adfcf8ff95688f9635d44b`。逐号读完整题摘，Replace 比受影响确版而不重打母稿。本回执不代作者证据或最终 Books 决定。

| 对象 | 准入与最窄证据边界 |
| --- | --- |
| N18 [RL RAG](https://arxiv.org/html/2401.06800v1) | 入。固定检索器和生成器下，复用旧上下文不等复用答案。核固定重检、固定复用、相似度门及质量/费用，不外推 FAQ 流量到一般 tool/RAG。 |
| N61 [InRanker](https://arxiv.org/html/2401.06910v1) | 入。先已有训练题软分数，再合成查询软分数；仅核零样本评估与学生同预算的选择，参数比不等端到端检索速度。 |
| N63 [DocFinQA](https://arxiv.org/html/2401.06915v1) | 入，仅长文证据交付对照。题目相近但由精选片段扩到整文，需区分上下文可接收、找到支撑和算出最终值；不纳财务判断、领域建议和专门应用。 |
| N75 [DETOXIGEN](https://arxiv.org/html/2401.06947v1) | 入，仅防御的评价分母、额外执行成本和 fluency 反侧；不采有害文本生成、过程、样例或规避。 |
| N104 [Entropy-ABF](https://arxiv.org/html/2401.07004v1) | 入。改变角度密度和注意力分布集中度是两种干预；少量长示例非无数据，须核对照、有效任务和训练支出。 |
| N354 [MAPLE](https://arxiv.org/html/2401.07598v1) | 入。高/低资源语言的回归方向不同，使 rank 与精度不能按单一英语基准选择；不外推观察到的合成数据和任务。 |
| N577 [GMLake](https://arxiv.org/html/2401.08156v1) | 入（深入）。虚拟连续、物理离散解决 allocator 复用，而非新物理容量。核 fragmentation 与峰值口径、粒度/映射成本、PyTorch 稳态配置及反侧。 |
| N634 [DAPT](https://arxiv.org/html/2401.08295v1) | 入。适配块学习和可部署的选择逻辑两条路径；查是否需要任务标签/边界，未见任务不等任意域迁移。 |
| N732 [AIM](https://arxiv.org/html/2401.08541v1) | 入。patch 自回归 loss 与冻结骨干读出的尺度关系是受限实验，分类指标不认证生成画质或广义 scaling。后出机构稿不回填日期。 |
| C817 [Optimal Data Splitting](https://arxiv.org/html/2401.07809v1) | 入。强凸、Hessian 相近与中心/worker 时间模型内，按样本均分不必最小化计算加通信。非 NCCL 或大模型台架。1 月合并公告下界与当日 Cross 及 DOI 登记的联合依据见作者原件。 |
| C835 [ViT Statistical Test](https://arxiv.org/html/2401.08169v1#S2) | 入，只核普通合成与统计假设。看过 attention 后选区域导致选择后偏差；受限零假设为区域内外均值等同，不证明 attention 是真实因果或诊断正确。日期同原榜 Cross 和登记，不采病例或医用结论。 |
| R1035 [DDLM v2](https://arxiv.org/html/2305.10818v2#S4) | 入。新 Figs. 4–5 比 DDLM、SSD、Plaid 的可提前停止条件，保后两者收益小或不足，不用代理把阈值作任意扩散任务最优。 |
| R1109 [QuIP v2](https://arxiv.org/html/2307.13304v2#S6.T1) | 入。新增 Llama 2-70B 的对照质量与特征图，不重述旧两步量化；这里只保受测模型、PPL 和有效位宽，不承诺硬件净性能。 |
| R1238 [Source Bias v2](https://arxiv.org/html/2310.20501v2#S5) | 入。新增配对来源训练及实测偏好跨零；旧稿已存在重排和观测偏差。另核 Table 3 改动，不评统一「无偏」、不取内容注入或操纵。 |
| R1315 [Activation Outliers v3](https://arxiv.org/html/2312.09211v3#S4.T1) | 入。FP16 比较线和若干 INT8 Untreated 指标变更是证据口径实变，ColA 47.0→43.5 与 QNLI 不变分开；不补作者未说明的重训或精度变化原因。 |
| R1399 [Lightning Attention-2 v2](https://arxiv.org/html/2401.04658v2#S3.SS2) | 入（推导纠错）。完整 Algorithms 1–2 中 `Λ_new = λ Λ_old`，故 `λ^B Λ_new^-1 = λ^(B−1) Λ_old^-1`，联动后本地写入因子相同。未配对的跨块输出、跨块 `dQ` 和反向累加所用 `Λ` 实变；令 B=1，下一块前 token 的权重由 1 变 λ，与因果 mask 的一格距离一致。块内 `dV` 也改为 masked `(QKᵀ)ᵀ dO` 形式（mask 作用于 `QKᵀ` 后转置），不能漏算。只证公开公式差额，不推 code 或 benchmark 实际改了。 |
| R1353 [MosaicBERT v1→v2](https://arxiv.org/html/2312.17482v2#A2.T2) | 不列重要修订候选。v1 Tables S2/S3 已有主超参；v2 Tables S1/S2 数值保持，S2 确增每任务 1–5 个 seed 的披露，保留为复现注，不当新增实测、重新配平或不同训练配方。 |

Qwen-Agent `dd9e498f` 从固定 [commit](https://github.com/QwenLM/Qwen-Agent/commit/dd9e498fe0d2d68b0047d941e95af123022303b1) 的 Assistant 和 Memory 文件核由用户声明 PDF 集到文档读取接口的增量，依据当窗[原始 PushEvent](AUTHOR_SOURCES.md#qwen-agent-具名原件)准入。只采用安全普通文档工作负载的静态接口与限制，不授实际隔离、外部访问、执行或后期框架保证。
