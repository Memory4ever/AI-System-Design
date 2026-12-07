# 2025-07-20 Daily：当日来源、日期和证据停点

窗口：北京时间 2025-07-19 00:00（UTC 07-18 16:00）至 2025-07-20 00:00（UTC 07-19 16:00），右端不含。2026-11-22 北京时间约 20:00–20:16 读取。仅从本窗原始来源启动，既有日稿只为定点去重。结果回到[报告](../../20/README.md)；本文件不代替独立签署。

## arXiv 公告核验

- [2025-01-06 当期文档](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)明确纽约时间周日到周四 20:00 发布新稿、替代等；周五/六无常规公告。目标窗纽约时间周五 12:00 EDT 至周六 12:00 EDT，不含任何 20:00 公告槽。上一次是 07-17 周四 20:00 EDT（北京 07-18 08:00），下一次是 07-20 周日 20:00 EDT（北京 07-21 08:00）；榜单标签为 Fri 18 / Mon 21，不是晚间纽约发布时间。所列近邻正式例外是 07-06，不是 07-18/19/20。[官方七月博客归档](https://blog.arxiv.org/2025/07/)没有对应临时调度通知；[当期 status 捕获](https://web.archive.org/web/20250726001808/https://status.arxiv.org/)不能恢复独立逐日事件日志，判断不用它的空白作为负证。
- Wayback Availability 查询原入口 `arxiv.org/list/cs/new`，`timestamp=20250719200000` 得 [20250719200436](https://web.archive.org/web/20250719200436/https://arxiv.org/list/cs/new)，另一锚请求 20250721060000 实际回放为 [20250721060815](https://web.archive.org/web/20250721060815/https://arxiv.org/list/cs/new)。两者成功返回官方 CS HTML，包含新稿、跨列、替代三个栏目，标签前后分别为 Fri 18 / Mon 21 July。计数分别为 391 / 56 / 267 和 363 / 42 / 250，页面各栏 showing 与总数相等。计数不去重，均非本窗命中。不使用 Catchup 或提交日查询代替公告。单类 `cs.CL`、`cs.DC` 最近回放是下一周 07-25；不拿它们作本窗榜。
- 本窗无公告槽覆盖每日所列 core `cs.CL/LG/DC/AI` 及 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 补检主题，而非全领域逐篇筛查。核两个 CS 原榜标签、三个栏目边界及选定主题正控：表示/生成理论、翻译 LLM、GPU 优化；不扫描千余侧邻条目的全文，也不以搜索零结果证空。早于常规槽的特殊具名证据到达时仅定点重开。

| 具名核验 | 精确官方元数据 | 处置 |
| --- | --- | --- |
| [2507.12469v1](https://arxiv.org/abs/2507.12469v1) diffusion 表达能力 | 前榜 new 栏具名；v1 提交 04-20 22:35:53Z，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.12469) `registered=2025-07-18T01:23:52.000Z`，`findable/arxiv.content` | 正面展示早提交也可延迟，采用榜单，不用提交日短路。北京 07-18 公告，窗外。 |
| [2507.13618v1](https://arxiv.org/abs/2507.13618v1) Seed-X | 后榜 new 栏具名；提交 07-18 03:19:43Z，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.13618) `registered=2025-07-21T01:23:10.000Z`，`findable/arxiv.content` | 公告最早 07-21 00:00Z、最迟同日上午；北京 07-21，窗外。与官方权重发布在 07-18 分记。 |
| [2507.14111v1](https://arxiv.org/abs/2507.14111v1) CUDA-L1 | 后榜 new 栏具名；提交 07-18 17:43:56Z，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2507.14111) `registered=2025-07-21T01:35:11.000Z`，`findable/arxiv.content` | 仍在 07-18 14:00 EDT 截止前；北京 07-21 公告，窗外；不承认后修订已审。 |

## 官方目录与有界代证

以下是可重跑的入口与停点，不以站内搜索的排序/日期标签替原文。每源按研究合同只选与 foundation models、训练/推理、多模态、Agent 或系统评价有关的材料。

| 入口 | 核到哪里／排除的代表性事件 |
| --- | --- |
| OpenAI | [07-17 Index](https://web.archive.org/web/20250717182007/https://openai.com/research/index/)与[07-19 Index](https://web.archive.org/web/20250719145916/https://openai.com/research/index/)相关前沿卡同为 07-17 ChatGPT agent 与 system card，之后六月。后快照是北京时间 22:59，不能据此排除更晚的公告；以官方回链和具名作者发布补核。 |
| Anthropic | 两端原档同站点 settings revision，历史集合未展开。限时域名搜索 `site:anthropic.com/research after:2025-07-14 before:2025-07-23` + Claude/CoT/Agent；[Claude 4 安全评估](https://www.anthropic.com/research/claude-4-cyber)标 07-15，仅核日期与防御性边界；[CoT position](https://arxiv.org/abs/2507.11473)的登记上界 07-16 01:57:11Z，均前于本窗。未收集操作细节。 |
| Google | [DeepMind 原档](https://web.archive.org/web/20250722223923/https://deepmind.google/discover/blog/)从 07-22 条目回到 07-21 [IMO](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)及之前卡片；[Google Research 7 月 Blog](https://research.google/blog/2025/07/)从 07-22 穿到 07-17 两项且无窗内。公开 [Pubs 原档](https://web.archive.org/web/20250717114120/https://research.google/pubs/)与[ICML 作者展示记录](https://research.google/conferences-and-events/google-at-icml-2025/)是部分证据；后侧 Availability 超时，不说已封闭论文目录。 |
| Meta | [Research 原档](https://web.archive.org/web/20250721211030/https://ai.meta.com/research/)查 featured 与 FAIR 入口；[Blog 原档](https://web.archive.org/web/20250719225755/https://ai.meta.com/blog/)和[当前可定位历史分页](https://ai.meta.com/blog/?page=4)交叉，明确前后两个 BLOG 事件。不能排除未反映在 Blog 的 Research 论文。 |
| Qwen / DeepSeek / Kimi | Qwen RSS 两个相邻日级条目间无卡；Instruct-2507 作者 HF API `createdAt=2025-07-21T06:46:56.000Z`，作者卡提交列表也以 07-21 为首日（只用于此 checkpoint）。DeepSeek 历史主页联合完整 changelog 的相邻条目，不把 NVIDIA 的独立蒸馏算同一发布。Kimi 平台和 K2 官方仓双证；仓内 07-22 `776a8c9` 为 full technical report，07-22/23 的调整不归本窗。 |
| 混元 / 智谱 | 混元沿用停止，不访问受限或改走镜像。智谱官网 Research 与发布说明能定位具名项目，Availability 最近快照 2026-06 不够。GLM-V 主支窗口直接有实验性 reward artifact 更新；本日只记录必要代码接口、测试和根 README，不归档任何含疑似凭证的配置、不验证其值。 |
| Seed | 早 Research 页只到 07-11、论文目录原档最近为 08-17；用[Seed-X 发布记录](https://github.com/ByteDance-Seed/Seed-X-7B/blob/main/README.md#-news)与[主支 07-16～23](https://github.com/ByteDance-Seed/Seed-X-7B/commits/main/?since=2025-07-16&until=2025-07-23)区分报告文件改动、权重和 arXiv。权重和 challenge 作者标 07-18；后续 arXiv 07-21，挑战集 401 未绕行。Triton-distributed [作者新闻](https://github.com/ByteDance-Seed/Triton-distributed#news)承载 07-11/24 两侧发布，同窗主支未见提交；[Seed-Prover 公告](https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025) 07-23，[技术正文](https://seed.bytedance.com/en/public_papers/seed-prover-deep-and-broad-reasoning-for-automated-theorem-proving)机构目录 07-31。 |
| ERNIE / MiMo / MiniMax | ERNIE 官方 archive/live/release 和仓 07-16–23 停点；没有可靠 Blog 晚侧。MiMo 官网最近原档 12 月，官方 MiMo/MiMo-VL 建档均早于七月，07-16～23 主分支仅后者有 07-22 条。MiniMax 英/中文 Blog、Agent Tech Blog 的 Availability 最近结果均到 2026，未拿当前重定向页面当当期；M1 正式研讨/后续部署与 M1 仓只是代证。 |
| NVIDIA / T-Bank | 宽搜索 `AI research July 19 2025`、`NVIDIA OpenReasoning-Nemotron July 18`、`T-Pro 2.0 tbank July 2025` 仅定位具名线索；正式原文两页的 HTML `datePublished` 及明确作者身份已核。日期分别为 2025-07-18T17:39:59.057Z、2025-07-19T17:00:50+03:00，均落在本窗。停止于这两项，不扩表外机构扫描。 |

## ICML 按需复查

- [官方会期和日程](https://icml.cc/Conferences/2025/Dates)、[主会出版方卷首](https://proceedings.mlr.press/v267/)分清 07-13～19 开会与 10-06 出版。温哥华为 PDT；本窗为当地周五 07-18 09:00 至周六 07-19 09:00，活动跨窗但不是整批正文首公开。
- [工作坊目录](https://icml.cc/virtual/2025/events/workshop)读两天专题标题直到末项 Long-Context（官网周六从 09:10 开始，活动在窗外，不排除稿件早发）。定点核 PRAL、Computer Use、ES-FoMo；不扫全会全文、审稿或无关领域。PRAL 中 [LLM Optimizers / Agent-System Interface](https://arxiv.org/abs/2410.15625) 2024 已有先稿，v4 05-30 提交，非 07-19 新正文；WCUA 的 [OSWorld-Human](https://github.com/WukLab/osworld-human) 原始说明明确 06-19 arXiv，另有 07-02 作者 Blog；[Atomic Fact + Lookahead](https://arxiv.org/abs/2506.09171) 已有六月原稿。[ES-FoMo](https://es-fomo.com/call/) 明载 non-archival、接收 06-09，主页 camera-ready 07-03，不能把这些提交/接收日期当公开；缺当期可审的完整公开批次。
- [PRAL 组织者目录](https://pral-workshop.github.io/)的[首批原始 JSON](https://raw.githubusercontent.com/pral-workshop/pral-workshop.github.io/ea756b85bd1b68aca930402201c17bdfef9c616c/src/lib/papers.json)固定在 06-23 PDT commit，27 条的 `pdate` 全在 06-14 UTC，但抓取快照的 `readers` 未含 `everyone`；[OpenReview 字段合同](https://docs.openreview.net/reference/api-v2/entities/note/fields)规定 `pdate` 为标记接收、`odate` 才是公开字段。FormulaCode（`CMdtl83aZF`）是具名且题摘可能相关的性能评估线索，PDF 当前可定位，但 [forum](https://openreview.net/forum?id=CMdtl83aZF)验证受限；另对主会列表公开 API 一次正常读取得 403，未绕过。静态目录 commit 和当前论文可下载不能补造 07-19 首公开。保持隔离，等待 `odate`、可审当期 PDF 原档或作者可界定日期的同稿。
