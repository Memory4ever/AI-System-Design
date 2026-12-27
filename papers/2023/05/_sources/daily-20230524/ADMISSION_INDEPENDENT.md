# 2023-05-24 首批非作者准入校准

复核者：主协调（非本报告作者）。此回执不替第二、三批、具名修订证据、Books 或整日完成。

- 北京 05-23 的两份 [01:22:54Z](https://web.archive.org/web/20230523012254id_/https://arxiv.org/list/cs/new) 与 [15:49:55Z](https://web.archive.org/web/20230523154955id_/http://arxiv.org/list/cs/new) 真原件均有三栏 Tue, 23 May 23、1250 个原位；独立对位以下十个 exact-v1 完整摘要。只按项目主题和代表排除校准；数量不是实审量。MMS 本窗 Newsroom 可证机构自己介绍的事件，异日 PR 工件不重复；论文页仅日期不足时不先计论文。
- RWKV [固定的较早 README](https://raw.githubusercontent.com/BlinkDL/RWKV-LM/a8a6809b52a14151e2489d1229687aa813a4ada9/README.md)实有 14B 下载、训练/推理两形式、固定状态与若干受限实验，因此本次只是论文的独立架构论证、表格/实验差额，不写本日首次公开架构或 14B 运行支持。对照早稿去重不改已有历史日期。

| 原位、原件 | 准入和必要证据 |
| --- | --- |
| #707 [GQA](https://arxiv.org/abs/2305.13245v1) | 通过。从现有 MHA 权重改分组并继续训练的可比较成本，与 KV 组数量的质量/访存折中，须绑定 T5、组数、序列和测量；只 Ch15 既有机制。 |
| #602 [RWKV](https://arxiv.org/abs/2305.13048v1) | 有条件通过确版论文差额。对比旧 README，核提出的计算形式与训练/推理 scaling 或同体量评价，不能把固定状态容量说成任意历史无损。若没有实质可分论文差额则不复计旧事件。 |
| #699 [Repeated tokens](https://arxiv.org/abs/2305.13230v1) | 通过。区别不同独特语料预算、重复次数、步数及 dropout 成效；大模型迁移仍需实证，不能由论文数据点判定通用最优 epoch。 |
| #230 [MoFQ](https://arxiv.org/abs/2305.12356v1) | 通过。相同 bit-width 的逐层格式/质量是新维度；quantization build time、模型质量和两种配置的线上 kernel 不混，不借同位宽断言无开销。 |
| #658 [Length-aware scheduling](https://arxiv.org/abs/2305.13144v1) | 通过。输出长度估计可降低离线可见请求的 padding；必须核属于离线/在线、队列等待、额外扫描和 batch 状态损耗。 |
| #428 [HighLight](https://arxiv.org/abs/2305.12718v1) | 通过。不同稀疏率由分层基本模式表示，硬件只支持较窄操作；保建模/合成与实测区分，不将 EDP 言辞当算子吞吐。 |
| #617 [TRICE](https://arxiv.org/abs/2305.13068v1) | 通过，限善意算术等良性工具。区分执行反馈、工具申请率和答案分，不能由训练学会少调用推出权限或通用工具安全。 |
| #718 [Metalinguistic readout](https://arxiv.org/abs/2305.13264v1) | 通过。比较同模型的语言题 prompt 与直接概率读口；后者也受模板/分词/可见 API 约束，负向提示结果不是能力不存在。 |
| #167 [Good Visual Tokenizers](https://arxiv.org/abs/2305.12223v1) | 通过。语义和细节分别验、冻结与重训另验；指定 v1 并避免受模型容量与配方共变误导。 |
| #408 [FIT](https://arxiv.org/abs/2305.12689v1) | 通过。局部 token 与全局 latent 更新分工，复杂度绑定 group/latent scaling；最优宽度或分辨率演示不外推实时成本。 |

代表排除：#639 电信问答未提供通用机制。#291 GAOKAO-Bench 的客观与主观回答评分应分开，但现有单主模型展示没有能归因到复用评价协议的对照，不作为通用评价机制。#668 只看 VINE 虚拟实体/关系的评估边界，若确有对照可纳入局部诊断；AutoKG 为未来方案，不独立作为多 Agent 实现。边界类攻击记录只排除，不读或转述实现。
