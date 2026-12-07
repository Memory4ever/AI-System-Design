# 2024-01-11 Daily：独立来源、最后修订与 Books 写后核查

复核者：主对话，非当日作者。2026-12-03，北京时间。复用[首批七项及写前](INDEPENDENT_EVIDENCE_FIRST.md)、[第二批十二项](INDEPENDENT_EVIDENCE_SECOND.md)的独立回执，不重复读已闭合的候选。核实际 §2–5、源的停止条件、补入修订和当日三处 Books，保持外部缺口隔离。

**来源与去重。** 现行清单的 14 个每日入口在 §2 逐项列出；OpenReview、ACM、联盟目录仅为具名归属触发，不漂移到周源。复验同期 BJT 01-10 CS 榜，221 New、33 Cross、192 Replace、446 个唯一 ID，末条 `2401.03988`；按初筛主题及早期材料/修订信号做复查，不称 446 篇证据审阅。抽核 N78 的确有受控规划展示但没有独立闭环对照、N132 是分类综述、N144 的标题虽命中模型工程但没有隔离控制、C227 超本项目域。N19 和 N86 只核风险范围排除，不打开操作或复现。R388、R432 两组父子更改题名/编号，不足重收。RSS 的 Store/Team 共享政策背景而不是两次机制发布；Qwen 的有效分支切片不等所有项目；Seed 47 与接口 52 分开；其余历史目录只按可见边界。复算两份 OpenReview 存档的同一公开 note 秒 `1697213872796`，比本窗早，不能赋予当前正文早期可见性；G-Meta、MERA 同理只保可核的去重和具名重开条件。混元不按零命中记，不重试受限来源。

**最后修订。** 原榜 R268 绑定 [E2S2 v2](https://arxiv.org/html/2205.14912v2)→[v3 表 IX](https://arxiv.org/html/2205.14912v3#S4.T9)。父版有使用现存 BART/T5 的 continued pretraining 对照；当窗 v3 新增五个 epoch 的 BART-base 从零实验。Vanilla/DeNo 的 GLUE dev 76.0/77.6，SST 同为 88.5，MNLI-mm 77.0/76.9。正文写未采用 JoBa 却在表列 JoBa，本日报没有使用此行，不据描述称训练稳定、各任务严格提升或相同墙钟。仅重要修订一次、仅报告，已有 Ch28 不变。实际表和正文限定通过。

**Books 写后。**

- `MODEL-SELF-ATTENTION` [Ch14](../../../../../books/part-02-model/14-self-attention.md#从路由矩阵到表示动力学的诊断边界)：在 attention-only rollout 之后、带位置的连续模型之前给定维度与离散更新。2×2 例的 `A` 特征值 1、.5；`H=1` 的更新特征值 2、1.5，`H=-1` 为 0、.5。方向的相对主导翻转不代表反差绝对增长。和 [v1 §3](https://arxiv.org/html/2401.04301v1#S3)的固定路由、严格主导模、初态/谱资格一致，未从近似推全部网络行为；保真实模型诊断。
- `PLATFORM-SECURITY` [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md#privacy-accountant-必须与真实实现同构)：接优化器随机性不够的反例，再转其他噪声方式。对照 [DP-ZO v1 §§2–3](https://arxiv.org/html/2401.04343v1#S3)，方向统计作为新的会计对象仍需独立噪声、实际抽样/邻接、观测输出与组合校验。没有训练服务的整体隐私主张；不采提取、绕过或攻击配方。
- `TRAIN-LORA` [Ch30](../../../../../books/part-04-training-system/30-lora.md#adaptation-support-与-support-内变换应分开)：固定坐标的前提之后补共存全权重增量 `BA+S`，不与随 token 动态支集混淆。[RoSA v1 Table 1](https://arxiv.org/html/2401.04679v1#S5.T1)的约 41M 实测显存 20.8/22.2 GB 和一轮 GSM8K 的取舍吻合实文，后者成绩仍低于全量一轮；正交、唯一性、部署提速均未外推。既有低秩/固定坐标路径、支集与 kernel 费用、失配回归均保留。

未复现实验；本回执只准备已核事实的日级收口，最终状态与 §6 以报告自身为准。
