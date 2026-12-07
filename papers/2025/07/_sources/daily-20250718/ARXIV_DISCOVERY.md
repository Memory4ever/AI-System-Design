# 07-17 北京时间：arXiv 发现与日期

作者 2026-11-22 +0800 实查。官方 CS 当日快照由 [Wayback 可用性接口](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250717123000)定位到 [20250717121935](https://web.archive.org/web/20250717121935id_/https://arxiv.org/list/cs/new)，HTTP 200，页头 Thursday, 17 July 2025，SHA-256 `36a0fc4c2d027c7646ca05a309efec38c67aef6858c9cfc8d9ecdb916fc893bd`。原响应 `2025-07-17 12:19:35 GMT`。不是逐项公开时刻，亦不等提交日。

| 原页栏 | 实得 | 序号 | 范围 |
| --- | ---: | --- | --- |
| New | 422 | 1–422 | 主题候选与早稿正控；New 只证明 arXiv 此日首列 |
| Cross | 47 | 423–469 | 同窗主题补漏，不自动加家族；按原始版本及更早公开去重 |
| Replacement | 275 | 470–744 | 只标实质修订/纠错信号，历史版本比较限当日身份 |

实际解析到 #744。宽表不是 744 个候选。先按模型、训练、推理、生成、VLA、Agent、RAG 与系统主题浏览题名，再用完整题摘做准入。标题明确是领域应用时不取操作内容；进攻、安全、武器及危险生物线索不作实施审阅。没有使用 Catchup。

## Advanced Search 独立补检

初发五组 HTTP 400，均为 arXiv 搜索表单 Bad Request，未计查询覆盖。复核[官方表单](https://arxiv.org/search/advanced)后用 `advanced=1`、原始提交日 `submitted_date_first`、`order=-announced_date_first`、CS 含交叉类、题名字段、每页 50。首项 AND、后续表单项 OR；日期 2025-07-15～16 仅用于发现，不用来定日。不读取日榜以外结果的正文。

| 组 | 题名表单项 | 实到的原始数／本日三栏交集 | 停点 |
| --- | --- | ---: | --- |
| 推理 | speculative decoding；KV cache；quantization；serving | 4／0 | 页 1 到底；标题搜索漏报 PoTPTQ 等实际正控，不能代 CS 日榜 |
| 训练 | reinforcement learning；distillation；distributed training；mixture of experts | 11／4 | 页 1 到底 |
| 多模态 | video generation；diffusion；vision-language；world model | 20／5 | 页 1 到底 |
| Agent | agent；retrieval augmented；evaluator；verifier | 25／10 | 页 1 到底 |
| 基础 | tokenizer；transformer；long context | 9／4 | 页 1 到底；实际返回的 2507.11851 在 New #126 |

五组 HTTP 200；共 69 原始、67 精确 ID、23 与当日三栏相交。未把其他 44 个看作需追查的跨日候选。交集不等当日有效贡献，不等其他题名都已读。

## 三个精确正控的独立日期组合

沿用 [2025 版 arXiv 官方日程与发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 与 [DataCite 登记字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。三个 DOI 原件均为 `arxiv.content` + `findable`。7 月 EDT 14:00 截止、20:00 公告；三个 v1 都在 07-15 18:00 至 07-16 18:00 UTC 的区间内，最早公告界为北京 07-17 08:00。不把较晚的 DOI 登记当实际发布；只用整个单日区间做独立日级正控。

| 原榜 | 精确 v1 提交 UTC | 同 DOI `registered` UTC | 公告可能区间，北京时间 07-17 |
| --- | --- | --- | --- |
| New #50，[2507.11662v1](https://arxiv.org/abs/2507.11662v1) | 07-15 18:50:29 | [01:31:42](https://api.datacite.org/dois/10.48550/arxiv.2507.11662) | 08:00～09:31:42 |
| New #126，[2507.11851v1](https://arxiv.org/abs/2507.11851v1) | 07-16 02:31:40 | [01:36:20](https://api.datacite.org/dois/10.48550/arxiv.2507.11851) | 08:00～09:36:20 |
| New #183，[2507.11959v1](https://arxiv.org/abs/2507.11959v1) | 07-16 06:44:14 | [01:38:56](https://api.datacite.org/dois/10.48550/arxiv.2507.11959) | 08:00～09:38:56 |

本日 New 和 DOI 联合界一致。后续论文、正式出版或产品项目页不是本日 arXiv 公告时刻；有更早同核心原文时仍按材料事件辨别。首批见[校准](CALIBRATION.md)。

## 作者停点

主榜用于分栏与当日公告身份；五组检索用于独立主题补漏，不以其提交日归入候选。具名尾批、早稿与重要修订的去留见[分层排除](SCREENING.md#作者停止位置)；作者口径为 24 New、0 Cross、5 重要 Replacement，不把其余原榜条目算作待逐条审阅或外部保留。
