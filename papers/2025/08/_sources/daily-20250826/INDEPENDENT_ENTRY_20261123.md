# 08-26 · 非作者原榜与首批准入

复核人：Avicenna。只签 2025-08-25 北京自然日的原榜复算和下列具名条目的初始判断，不签整日覆盖、Evidence 成稿、Books 或 DAY。作者提议见 [CALIBRATION](CALIBRATION.md)。

## 原榜与版本

- 独立复取[当期 arXiv 官方公告原件回放](https://web.archive.org/web/20250825121029id_/https://arxiv.org/list/cs/new) HTTP 200，落 `/private/tmp/avicenna-0826-original.html`；按实际标题、分段和 arXiv ID 重新计数，**2,035,638 bytes / SHA-256 `2a0d8384a7d816636323fc19032a5dc0000972dd5104f7b6d9b19de9911302d7`**，和作者原件一致。页头 Monday, 25 August 2025：New **391**（#1–391），Cross **46**（#392–437），Replacement **244**（#438–681），合计 **681 个唯一 ID**。实读下列 14 个榜位题摘及用于边界判断的固定原件，不记其余标题或 Replacement 已审。
- 按[当期 arXiv 公告规则](https://raw.githubusercontent.com/arxiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周日 20:00 EDT 对应周一 08:00 BJT。本期公告在 `08-24 16:00Z ≤ t < 08-25 16:00Z`；回放抓取时间、v1 上传、后版提交均不是公告时间。
- 定点复取[紧邻下一期官方回放](https://web.archive.org/web/20250826120549id_/https://arxiv.org/list/cs/new)，实际是 Tuesday, 26 August，仅查两个已知 ID：**TPLA #1394** 明标 `replaced` 且固定 HTML v2；**Memento #1395** 同样为 `replaced` v2。故两者即使 v2 提交落在本窗，也都不读回 08-25 的 New v1。未扫描旁日候选；没有使用 Catchup 或访问混元。

## 七项首批准入

以下均可进入 5–6 分标准证据审阅；分数仅校准拟采的新命题，不代表结论文或 Books 处置已经通过。

| 本期 New 与固定原件 | 准入、反侧与审阅停点 |
| --- | --- |
| #21 [SurfaceLogicKV v1](https://arxiv.org/html/2508.15806v1)，6 | 可收按任务/头/层组织 KV 保留的局部设计。Fig. 2 的 Llama-3-8B 32×32 分类中，约 98.5%、1.5%、0.5% 不能直接当互斥全体分区，其命名不是内部认知真值。作者审阅核定同实际字节预算的反侧及头、层、位置干预；Ch45 只接状态决策。 |
| #22 [跨词表 KL 自蒸馏 v1](https://arxiv.org/html/2508.15807v1)，6 | Fig. 7 对齐共同位置、差异片段取首 subtoken，并在 softmax 前移除扩表轴；不是精确的字节事件 KL，不保证新轴概率质量。仅第一训练阶段冻结主干并学习新词表侧参数，后接 LoRA；核 §6.2 阶段反侧、初始化/CE 与代码任务。Ch11 可核事件对齐，Ch12 区分实际改权重。arXiv New 可用；硕士论文标记和[作者个人记录](https://mrlinder.com/about/)未证明更早公开，只有具日且同核的原件才重开。 |
| #82 [TPLA v1](https://arxiv.org/html/2508.15881v1)，6 | §§3–5 只把吸收入 RMSNorm 参数后的未分片正交改写视作代数等价；分片尺度近似与局部 softmax 是另一步，AllReduce 不恢复全局 softmax。§5.4.1 双 H800/FA3 BF16 移去 MoE 的隔离计时，不是完整模型在线端到端。标准审阅分 prefill、decode 与每 rank 实际字节/通信边界；不要引用下一期 v2。 |
| #192 [CommonKV v1](https://arxiv.org/html/2508.16134v1)，6 | 相邻层投影的共享近似，与相似性引导的缓存预算，是可分开的机制；固定 v1 核 SVD、真正分配的状态及同价反侧。不采用组合量化/淘汰的峰值作为单独 SVD 的收益，不称无损；Ch45 先对现有预算论点。 |
| #232 [SpecVLM v1](https://arxiv.org/html/2508.16201v1)，6 | §4/附录 A：剪的是 draft 视频上下文，target 仍见原视频。精确提交取决于完整 target 的验证条件；作者的 greedy、定长生成测试和未另测质量不能证明一般采样同分布。区分两阶段收益和 attention 取得成本、接受率反侧；Ch48 是验证语义，Ch23 只接模态状态边界。 |
| #337 [GreenLLM v1](https://arxiv.org/html/2508.16449v1)，6 | 按输入长度分流、prefill 建模与 decode 反馈调频分责。§§4.2.2/5.2 是 A100 台架对生产 trace 的重放，Azure 降采样；DefaultNV / PrefillSplit / GreenLLM 三臂分开。摘要说违规增量、引言说未达标比例，不直接沿用 3.5%，以表中各配置 TTFT/TBT 达标率及能耗/负载为准。不推广生产保证；Ch56。 |
| #380 [RL 与 SFT 表示和 OOD v1](https://arxiv.org/html/2508.16546v1)，6 | 可收同一游戏的留出变体、checkpoint 与谱方向干预作为局部对照；须分匹配 checkpoint、变体分布及干预副作用。不能概括为 RL 只是逆转 SFT、一定没有新策略，或 SFT 必然过拟合。 |

## 四个具名后续与代表排除

| 榜位与原件 | 独立初判 |
| --- | --- |
| #27 [SCOPE v1](https://arxiv.org/html/2508.15813v1) | **5，准入标准。** 生成式分块重写是删除原 token 的替代，不是持久 KV 操作。固定等保留预算的任务/细节反侧；若未独立核计重写模型生成及编排，再好的下游 token 指标也不写作端到端净收益。 |
| #41 [Z-Pruner v1](https://arxiv.org/html/2508.15828v1) | **5，准入标准。** §III / 算法 1–2 实际是静态权重行列归一化、偏离度与校准激活重要度，摘要的“更新”不是训练步长信号。Table I 中小 OPT 有 SparseGPT 反侧，Table II 的时间是一次剪枝耗时而非稀疏推理时延；保留可选重构与主评分方法的区别。 |
| #203 [AgentFly v1](https://arxiv.org/abs/2508.16153v1) | **5，仅可分离的安全评测与状态边界。** 固定底座权重与可更新的记忆、可能学习的选择器分别对待；只核良性离线留出、对照及写入/读取边界，不读执行、联网、工具、配置或案例，不称全系统无需训练或在线安全。与七月同名 [2507.14897v1](https://arxiv.org/abs/2507.14897v1) 不同作者与机制；本 ID 下一期改名 Memento 同家族，不加计。 |
| #341 [多轮自修正 v1](https://arxiv.org/html/2508.16456v1) | **5，准入标准。** 应同时测纠错与把正确改错；固定转移估计才能外推跨轮曲线。附录 C 仅展示指定组合的近似稳定，附录 D 与限制承认重复采样开销；历史或题分布有漂移时不能把拟合当成多修多好或统一停止阈值。 |
| #47 [科研档案生成](https://arxiv.org/abs/2508.15834v1) | **代表排除。** 原榜确有盲评专家与参考对照，不能写成无评价；证据仍是特定领域档案生成的验证，没有该窗主线的可分离新机制或可复用跨系统对照。 |
| #54 [发展可解释性](https://arxiv.org/abs/2508.15841) | **代表排除。** 原榜是研究脉络与待做议程，未给本材料独立的受控新结果。 |
| #169 [CEQuest](https://arxiv.org/abs/2508.16081v1) | **代表排除。** 原榜支持工程造价与视觉任务基准身份；未看到超出领域测量的可复用对照差额。不是按 benchmark 类别排除。 |

到此停止独立首批。机构来源、New/Cross 其余覆盖、Replacement 重要修订和作者实际 Evidence/Books 决定仍各归后续阶段。本回执不改报告、既有日期、Books、索引或 State。
