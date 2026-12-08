# W13 旧稿名前线索与日期复算

`2040758` 的旧稿窗口是 03-24～30；当前窗口为 03-23～29 北京。先对旧稿末尾 Sources 的精确 ID 与本周七份 Daily §3 查重；其余只在具体投稿归属和初筛会改变处置时定点取原件，不以旧稿的分数、完成声明或发布时间当事实。

日期由 [同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及同 DOI `arxiv.content` 的 `findable/registered` 约束；当前为美东夏令时，例行 20:00 对应次日 00:00 UTC / 08:00 北京。用 `python3 -B scripts/arxiv_publication_date.py - --arxiv-id <ID>` 逐个复算。下表字段为 UTC，右列仅是 arXiv v1 公告日，不排在先作者工件或正式全文，也不继承旧稿“已审”。分开看同窗技术报告与原模型／工件。

| 精确 v1 和同 DOI | Submitted UTC | 最早公告界 → 登记上界 UTC | 北京公告日 / 未合 |
| --- | --- | --- | --- |
| [2503.18878](https://arxiv.org/abs/2503.18878v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18878) | 03-24 16:54:26 | 03-25 00:00:00 → 03-25 03:38:15 | 2025-03-25 |
| [2503.18892](https://arxiv.org/abs/2503.18892v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18892) | 03-24 17:06:10 | 03-25 00:00:00 → 03-25 03:38:36 | 2025-03-25 |
| [2503.18908](https://arxiv.org/abs/2503.18908v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18908) | 03-24 17:20:35 | 03-25 00:00:00 → 03-25 03:38:58 | 2025-03-25 |
| [2503.18923](https://arxiv.org/abs/2503.18923v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18923) | 03-24 17:46:09 | 03-25 00:00:00 → 03-25 03:39:20 | 2025-03-25 |
| [2503.18929](https://arxiv.org/abs/2503.18929v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18929) | 03-24 17:51:39 | 03-25 00:00:00 → 03-25 03:39:28 | 2025-03-25 |
| [2503.18931](https://arxiv.org/abs/2503.18931v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18931) | 03-24 17:52:47 | 03-25 00:00:00 → 03-25 03:39:31 | 2025-03-25 |
| [2503.18942](https://arxiv.org/abs/2503.18942v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18942) | 03-24 17:59:04 | 03-25 00:00:00 → 03-25 03:39:46 | 2025-03-25 |
| [2503.19325](https://arxiv.org/abs/2503.19325v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.19325) | 03-25 03:38:06 | 03-26 00:00:00 → 03-26 02:23:54 | 2025-03-26 |
| [2503.19622](https://arxiv.org/abs/2503.19622v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.19622) | 03-25 13:12:17 | 03-26 00:00:00 → 03-26 02:31:43 | 2025-03-26 |
| [2503.19855](https://arxiv.org/abs/2503.19855v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.19855) | 03-25 17:19:38 | 03-26 00:00:00 → 03-26 02:38:18 | 2025-03-26 |
| [2503.18886](https://arxiv.org/abs/2503.18886v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18886) | 03-24 16:59:57 | 03-25 00:00:00 → 03-25 03:38:27 | 2025-03-25 |
| [2503.18866](https://arxiv.org/abs/2503.18866v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.18866) | 03-24 16:41:23 | 03-25 00:00:00 → 03-25 03:37:58 | 2025-03-25 |
| [2503.19041](https://arxiv.org/abs/2503.19041v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.19041) | 03-24 18:11:42 | 03-26 00:00:00 → 03-26 02:17:07 | 2025-03-26 |
| [2503.19470](https://arxiv.org/abs/2503.19470v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.19470) | 03-25 09:00:58 | 03-26 00:00:00 → 03-26 02:27:19 | 2025-03-26 |
| [2503.21696](https://arxiv.org/abs/2503.21696v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.21696) | 03-27 17:00:51 | 03-28 00:00:00 → 03-28 02:16:45 | 2025-03-28 |
| [2503.21729](https://arxiv.org/abs/2503.21729v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.21729) | 03-27 17:44:18 | 03-28 00:00:00 → 03-28 02:17:33 | 2025-03-28 |
| [2503.21749](https://arxiv.org/abs/2503.21749v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.21749) | 03-27 17:56:15 | 03-28 00:00:00 → 03-28 02:18:02 | 2025-03-28 |
| [2503.21755](https://arxiv.org/abs/2503.21755v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.21755) | 03-27 17:57:01 | 03-28 00:00:00 → 03-28 02:18:12 | 2025-03-28 |
| [2503.21758](https://arxiv.org/abs/2503.21758v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.21758) | 03-27 17:57:07 | 03-28 00:00:00 → 03-28 02:18:16 | 2025-03-28 |
| [2503.22230](https://arxiv.org/abs/2503.22230v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.22230) | 03-28 08:26:41 | 03-31 00:00:00 → 03-31 01:50:43 | 2025-03-31 |
| [2503.22165](https://arxiv.org/abs/2503.22165v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.22165) | 03-28 06:09:51 | 03-31 00:00:00 → 03-31 01:49:10 | 2025-03-31 |
| [2503.22879](https://arxiv.org/abs/2503.22879v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.22879) | 03-28 21:10:39 | 04-01 00:00:00 → 04-01 03:16:27 | 2025-04-01 |
| [2503.23145](https://arxiv.org/abs/2503.23145v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.23145) | 03-29 16:50:39 | 04-01 00:00:00 → 04-01 03:22:41 | 2025-04-01 |
| [2503.23377](https://arxiv.org/abs/2503.23377v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.23377) | 03-30 09:40:42 | 04-01 00:00:00 → 04-01 03:28:10 | 2025-04-01 |
| [2503.23013](https://arxiv.org/abs/2503.23013v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.23013) | 03-29 08:35:01 | 04-01 00:00:00 → 04-01 03:19:35 | 2025-04-01 |
| [2503.23219](https://arxiv.org/abs/2503.23219v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.23219) | 03-29 20:42:29 | 04-01 00:00:00 → 04-01 03:24:22 | 2025-04-01 |
| [2503.23503](https://arxiv.org/abs/2503.23503v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.23503) | 03-30 16:25:45 | 04-01 00:00:00 → 04-01 03:31:13 | 2025-04-01 |
| [2503.23513](https://arxiv.org/abs/2503.23513v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.23513) | 03-30 16:49:44 | 04-01 00:00:00 → 04-01 03:31:27 | 2025-04-01 |

## 归并与首批补查

- [03-26 Daily](../../../03/26/README.md)已有 xKV、Aether；[03-27](../../../03/27/README.md)已有 AdaptiVocab、PS3 与 Flow Models；[03-28](../../../03/28/README.md)已有 Open Deep Search、Omni、MCTS-RAG、Dr. GRPO、ViLBench，Anthropic Tracing 已将方法与案例合为一期审阅；[03-29](../../../03/29/README.md)已有 UniDisc、UI-R1、Video-R1 的相应事件。都不双列。Dita、LogQuant 等已见早稿或待解差额按[日报停点](./DAILY_REUSE.md#具名保留与停止)，不重开已停验证的入口。
- 03-31 与 04-01 的一组旧稿条目（RLHF 数据扩展、Landscape of Thoughts、Quamba2、CodeARC、JavisDiT、DAT、Aurelia、Evolutionary Prompt、RARE）只是具名窗外线索，不改已验收日期。Gemini 2.5 七月报告不倒灌三月。
- 这批未归并到 Daily §3 的窗内 ID 还须看精确题摘/历史版本和可独立差额，不能由日期直接入选。简单多轮重复提示类要能隔离额外推理开销或给出有用反例；科学发现 benchmark 与科学应用不通过一般主题泛匹配。只采用普通学习、推断与防御性证据，不纳双用、风险样本和操作实施。
