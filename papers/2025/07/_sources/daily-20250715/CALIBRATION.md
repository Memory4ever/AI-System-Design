# 2025-07-15 Daily · 首批准入校准

执行：2026-11-22 21:59～22:01 +0800；窗口为北京时间 2025-07-14 自然日。月索引仅定位到本日未开始；未加载其他日报候选。此为作者实测及送审包，不冒充独立回执。

## 日期正控与反控

使用 [历史 arXiv 公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)（亦核 [当前规则](https://info.arxiv.org/help/availability.html)）及 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。正常公告最早界不是实际公告时刻；最终 ID 不早于公告，以下同 DOI 的原始 REST 记录均为 `client=arxiv.content`、`state=findable`。所有比较均转北京时间；不把 `created` 当上界。未用 Catchup。

| 精确 v1 / DOI 原记录 | v1 提交（UTC） | `registered` 原值 | 北京时间公告约束 |
| --- | --- | --- | --- |
| [BlockFFN](https://arxiv.org/abs/2507.08771v1) / [登记](https://api.datacite.org/dois/10.48550/arxiv.2507.08771) | 07-11 17:28:56 | `2025-07-14T01:31:19.000Z` | 07-14 08:00～11:31:19；正控，落窗。 |
| [CRMAgent](https://arxiv.org/abs/2507.08325v1) / [登记](https://api.datacite.org/dois/10.48550/arxiv.2507.08325) | 07-11 05:31:35 | `2025-07-14T01:20:44.000Z` | 07-14 08:00～11:20:44；落窗，贡献仍可排除。 |
| [AblationBench](https://arxiv.org/abs/2507.08038v1) / [登记](https://api.datacite.org/dois/10.48550/arxiv.2507.08038) | 07-09 12:07:38 | `2025-07-14T01:13:48.000Z` | 07-10 08:00～07-14 09:13:48；跨日，不能只截取 07-14。 |

## 首批判据

- **拟入选 BlockFFN**：逐 token 激活稀疏并不等于 verifier 多 token 块的并集也稀疏；v1 除可微路由外还显式训练块稀疏，对端侧选择计算路径有直接影响。拨开标题和摘要的 3.67×：标准审阅只采用与目标硬件、模型、对照及块大小绑定的结果。后来的 v2 不作当天正文。
- **排除 CRMAgent**：题摘完整；组内高绩效样本学习、分群检索改写及零样本回退支持营销文案效果，未交代可迁移的 Agent 执行语义或可靠性边界，不因覆盖 cs.CL/cs.MA 录取。未用后续 v2 反推当日贡献。
- **待定点复原 AblationBench 日期**：题摘完整；从参考消融的召回率以及简单推理优于 Agent 管线的负结果看，评价机制可能入选，不因局部结果就排掉。先不列确定候选；应查该 v1 的官方日公告或作者带日期的同核心正文，不用 2026 修订填补。
- **排除 MiniMax M1 研讨会作为新技术事件**：[07-14 官方会后稿](https://www.minimax.io/news/minimax-m1-technical-seminar-2)中的关键点对照 [6 月技术报告 v1](https://arxiv.org/html/2506.13585v1) §3.1、§3.2/Fig. 3、§5：CISPO、FP32 输出头缓解 rollout 与重算概率不一致、80K 推理预算均已公开。稿件更新是传播事实，不等于新实验或新证据；没有从其他日报拿候选。

请独立核查上述 1 个拟入选、1 个日期待定和 2 个排除：重点检查是否把当日日榜日期与提交日混写，是否将领域 Agent 组合或旧技术研讨会误作机制增量，是否保留真正负结果。作者侧继续推进独立来源与可审正文；未收到回执前不把准入校准或报告写成通过。

## 已收到的独立反馈

复核者：主会话非作者（独立核原件）。范围：BlockFFN 记录准入、AblationBench 日期与限界、CRMAgent 排除、MiniMax 研讨会排除。首批校准通过并有一处修订：主会话给出[官方 CS 日榜快照](https://web.archive.org/web/20250714121120id_/https://arxiv.org/list/cs/new)，三条 arXiv 记录均为 New；`08038` 从日期待定改为窗内拟入选（仅 Agent 评价与消融对照）。`08771` 标准审阅并对 Books 差额局部加深；`08325` 不提升为系统机制；MiniMax 判定不变。理由、三栏和作者复取见[日榜补检](ARXIV_ARCHIVE.md)。

主会话非作者随后负责四处窄差额的实际保存，作者只读定位。按主会话回执，Avicenna 实核前 45 家族（43 New、2 Replacement），并实读初次 Books POST：08771／Ch21 与 08143／Ch45 未改；08801／Ch24 和 08721／Ch67 的小修已保存并送回读。四处先记 `LOCKED`（实际已写）；随后主会话确认 Avicenna 已实际复读 Ch24／Ch67 小修并通过，四处 Books POST 均已闭合。另据回执修正 08262 的表文冲突、08064 编码速度读法、08441 单组件反证、08794 证据位置和评价人口。Avicenna 的 45 项范围不含随后新增的 2504.18246v2，该篇由主会话非作者定点独核原先未实测及新增速度、浅轮和内存对照。以上均不替代日级验收。

作者按 `2507.08038` 定点查重：[07-11 既有条目](../../11/README.md#5-缺口与下一步)仅为跨日终态保留，明确未列当窗候选、未采用、未进 Books；没有发现已审重复，不修改旧日/索引。旧联合界保留为不充分的计算记录，直接原榜取代其日期处置。首批回执不覆盖后续来源、正文、Books 或整日验收。
