# 2024-01-01 首波独立校准

复核者：`ASD-DAILY-2024-0102-RELAY` 受派独立复核（不是本日报作者）。只核北京时间 `2023-12-31`。以下是校准与交接记录，不是 §6 的日级验收。

## arXiv：无常规 CS 新榜

- 独立取得 2023-12-19 的[官方规则原件](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L3-L45)。窗口是 UTC `[2023-12-30 16:00, 2023-12-31 16:00)`，即美东 EST 周六 11:00 至周日 11:00。正常公告为美东周日至周四 20:00，前一名义轮是北京 12-29 09:00，后一名义轮是北京 01-01 09:00；没有落窗的名义公告点。同期延后表不能证明单篇公告日或整日覆盖；公告前不能取得最终 ID，v1 提交日期也不是公开日期。
- 独立读取 [窗前 20231229153301Z](https://web.archive.org/web/20231229153301id_/https://arxiv.org/list/cs/new)、[窗内 20231231000325Z](https://web.archive.org/web/20231231000325id_/https://arxiv.org/list/cs/new) 与 [窗内 20231231153500Z](https://web.archive.org/web/20231231153500id_/https://arxiv.org/list/cs/new) 的 arXiv CS `/new` 完整回放。三份均为 `Fri, 29 Dec 23`、1,503,090 字节、SHA-256 `82faaac8ab6693c4e8fb9d7236ed2078085409f77282e2521740fb0964049ae3`；三段实际数为 413 New / 70 Cross / 271 Replacement，与原页 `1–754` 一致。
- [窗后 20240101011347Z](https://web.archive.org/web/20240101011347id_/https://arxiv.org/list/cs/new) 的实见正文仍是同日旧榜（413/70/271），但字节已不同。[窗后 20240101020643Z](https://web.archive.org/web/20240101020643id_/https://arxiv.org/list/cs/new) 的三段页头均为 `Mon, 1 Jan 24`，196 New / 21 Cross / 131 Replacement，原页 `1–348`；692,761 字节，SHA-256 `2f42ae0110765424dcc4c50c351c5a5c73eb75929b2f19ed14cd60ec18a7cb08`。快照只证明各次实际所见，不是公告精确切换时刻。
- 判断限于同期规则及恢复到的 CS 总榜；没有用 Catchup，没有逐篇筛窗外宽榜，不把其条数算作本窗命中。不推出分分类镜像、例外公告、机构站或作者发布全覆盖。若出现具名可能落窗的材料，按官方精确版本与日期证据定点重开。

## 机构原件抽核

以下为独立检查的日期或事件类型反例，不是作者候选表、排除抽样分母或逐源覆盖声明。

| 原件 | 判断 |
| --- | --- |
| Anthropic [Commercial Terms 与 beta Messages API](https://www.anthropic.com/news/expanded-legal-protections-api-improvements) | 正文的发布字段是 2023-12-19，明确写的是新条款对 API/Bedrock 客户分别在 2024-01-01/02 生效；不能把条款生效日当技术正文首发。Messages API 的开发体验变化出自同一篇窗前公告。 |
| Google DeepMind [2023 年研究回顾](https://deepmind.google/blog/2023-a-year-of-groundbreaking-advances-in-ai-and-computing/) | 原件明示 2023-12-22 且是对当年成果的回顾；对 Gemini、PaLM 2 等既有成果的叙述不构成目标日首公开。 |
| Qwen [团队技术博客](https://qwenlm.github.io/blog/qwen/) 与 [官方 Qwen 仓库](https://github.com/QwenLM/Qwen/blob/main/README.md#news-and-updates) | 博客明示 2024-01-23，正文表与仓库更新段均把相关 72B 模型发布列为 2023-11-30；不把后续团队总结当成目标日 release。 |
| DeepSeek [技术报告精确 v1](https://arxiv.org/abs/2401.02954v1) | 完整题摘要点涉及数据质量与 scaling 选择，对应 `WORLDVIEW-SCALING-LAW` / Ch7 的候选方向，不能以不相关排除；但该版唯一 v1 提交 `2024-01-05 18:59:13Z`，这条 arXiv 事件不可能落窗。没有把提交日当公告日，也不把早期模型发布与报告的公开事件合并。 |

## 日级签收

复核者：Aquinas（非本日报作者）。结论：通过，范围只含 [2024-01-01 日报](../../01/README.md)（北京 2023-12-31）。

- 核对正式 §§2–5、[发现记录](DISCOVERY.md)与每日 14 个来源 ID；混元按授权停查。重取作者所引的 `20231231050242Z`、`20231231153056Z` 和 `20240101052107Z` 正文。前两份均为 413/70/271，窗后为 196/21/131；正文哈希分别与上面独立取得的同榜版本一致。复跑 DataCite `arxiv.content` / `findable` / `registered`：本窗 0，邻窗阳性对照 853（171 页；首页首项 `10.48550/arxiv.2401.00788`，`registered=2024-01-02T03:04:18Z`）。只读对照首页；此查询不覆盖旧 DOI 的版本事件。
- 分层抽核 8 个具名日期排除：OpenAI 的 Weak-to-strong generalization / Practices for Governing Agentic AI Systems（两条 RSS 与实际 Research 存档）；Anthropic API 与条款（公告与生效）；DeepMind 年终总览（回顾）；Qwen 72B / Qwen1.5（版本发布与后续回顾）；DeepSeek LLM v1（提交晚于窗、区别模型制品）；Baidu Q4（统计期结束与公告）。RSS 复算 1,441 项，本窗 0，两侧最近的北京日期 12-14 与 01-04；Baidu [Q4 原公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-fourth-quarter-and-fiscal-year-2023-results/)明示 02-28 发布，12-31 是财季结束。Anthropic 两份归档确含所报卡片。无待复核的拟入选项或本窗特殊信号排除；抽样外没有独立重扫。
- 缺口抽核：Google Publications 历史原件有 15 个详情路径，不能按日定归属；Kimi 实档是产品壳；Seed 2023 论文端点实回 `total=12` 而无条目数组。另取得 [FAIR Research 根实档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)及 [Publications 首屏实档](https://web.archive.org/web/20240105173923id_/https://ai.meta.com/results/?content_types%5B0%5D=publication)：24 个 `Read the Paper` 卡片，最新可见日期 12-11（Audiobox），日期顺序有回跳。原页 `rel=next` 指向第 2 页；[该精确 URL 的 12-25～01-07 CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fai.meta.com%2Fresults%2F%3Fpage%3D2%26content_types%255B0%255D%3Dpublication&from=20231225&to=20240107&output=json&filter=statuscode%3A200)为空。更正原发现记录中的根未取得判断；只保留无法按日封闭的后续目录，取得后续历史页或具名同期原件才重开，不由空 CDX 推机构无发布。
- 其余缺口按发现记录核对访问和恢复边界，不把机构壳、近年目录、登记空响应、归档失败或暂停状态用作零命中证据。接受 §§3–4 的有界空表和无 Books 改动；§5 只移除已完成的独立复核待办，保留外部缺口及重开条件。未写 Books、Learning State 或索引。
