# 2025-02-05 Daily：来源与首公开依据

检查自 2026-12-02 13:30:51 +08:00 起。唯一窗口是北京时间 2025-02-04。日报重建用原始论文、作者发布与精确版本，不调用 Weekly 候选。用户排除的腾讯混元全来源和指定的一个 Google/OpenReview 家族不取原件、不搜替代镜像；AI for Science 的领域应用不进入审阅。

## arXiv 检查路径

1. **正面日期证据。** [2025-02-07 07:21:15 UTC 存档的官方 `cs/recent?show=2000&skip=0`](https://web.archive.org/web/20250207072115id_/https://arxiv.org/list/cs/recent?show=2000&skip=0) 包含原页面日期标题 `Tue, 4 Feb 2025 (showing first 575 of 962 entries)`，导航显示 Tue 起点 `skip=1425`。只有标题下的精确 ID 作为该日的直接证据。尝试 `skip=1425&show=2000` 为 404、`skip=2000&show=2000` 跳到 1/23；近期列表近照不是完整页。[全 CS `new` 的近邻索引](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250204120500)返回的是 2/7 00:44:20 UTC 快照；`cs.CL/LG/AI/DC/CV/RO` 的同参数近邻依次 2/7、1/29、1/31、1/26、2/6、无快照。都不拿来替 2/4。
2. **补尾而非扩候选池。** DataCite/arXiv 按 DOI 明示前缀分页（每前缀请求 `page[size]=1000`，`totalPages=1`）：[`2502.00*`](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2502.00%2A&page%5Bsize%5D=1000) 999 条、[`2502.01*`](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2502.01%2A&page%5Bsize%5D=1000) 1,000 条（640 条登记在 2/4 UTC，360 条在 2/5），[`2502.02*`](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2502.02%2A&page%5Bsize%5D=1000) 1,000 条全部登记在 2/5–6 UTC。2/4 UTC 的批次是 `2502.00001–2502.01639` 共 1,639 个全球登记 ID，**不是** 1,639 篇本日项目论文；末条后的 `2502.01640` 已登记 2/5 UTC。边界样本有前日或更早的 v1 提交，不能以月份/登记日填日期。早于目标自然日下界且登记窗口跨日的具名问题另列。
3. **主题切片。** 仅取 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA；跨分支按精确 ID 去重。模型与训练关键词是 language/foundation model + optimizer、gradient、token filtering、fine-tuning、LoRA 等；推理是 KV cache、prefill、quantization、compression、accelerator、inference/test-time scaling；多模态是 masked/diffusion solver/generation、VLM policy、world model、embodied；Agent/平台是 adaptive retrieval、graph retriever、mixture、interaction、verifier、judge/contamination。官方 Tuesday 575 个条目以相关标题做并行查漏；未知新命名可借交叉分类和机制词回捞。宽匹配只用于定位主题标题，不进入逐条关单数。仅对范围有疑问或贡献可能成立的具名线索读取精确 v1 摘要。当前元数据改过题名时，以 v1 为正文版本，如 Collider、FastKV、DeepRAG、LoRA-One、SubTrack-Grad。
4. **版本信号。** [官方 OAI cs 单日检索](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXiv&set=cs&from=2025-02-04&until=2025-02-04)：`responseDate=2026-12-02T05:30:58Z`，815 个当前元数据返回，未出现 continuation token 或 deleted header；不是历史公告、替换目录或完整三年前快照。只对具名旧版本信号回查 PDF/版本说明。2/4 登记批次的少量 v1 `Updated` 已很晚，不能把它当公告字段。

## 确定候选的日期

本次已定位到官方 Tuesday 段的精确 ID：`00527, 00592, 00622, 00640, 00666, 00674, 00678, 00922, 01061, 01068, 01113, 01142, 01366, 01481, 01534, 01578, 01586, 01591, 01600, 01618, 01637`（均前缀 `2502.`）。日期与身份链接足以确认公告；用精确 v1 审阅，存档当前链接出现的 later HTML 不回填 v1。

下列在缺失的分页尾部，逐一取确切 DOI，核资源 ID 与 DOI 一致、`publisher=arXiv`、`client=arxiv.content`、`state=findable`，v1 Submitted 唯一。复算 `python3 -B scripts/arxiv_publication_date.py - --arxiv-id <ID>`。依据 [2025 年适用的公告/发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，公告下界为 2/3 20:00 ET（2/4 01:00 UTC），与精确登记上界整个区间同属北京 2/4；下表不把登记时刻称为公开时刻。

| 同一 DOI 的 DataCite 原件 | Submitted v1 UTC | Registered UTC |
| --- | --- | --- |
| [2502.00213](https://api.datacite.org/dois/10.48550/arxiv.2502.00213) | 2025-01-31T23:05:52Z | 2025-02-04T04:12:05.000Z |
| [2502.00234](https://api.datacite.org/dois/10.48550/arxiv.2502.00234) | 2025-02-01T00:25:21Z | 2025-02-04T04:12:38.000Z |
| [2502.00264](https://api.datacite.org/dois/10.48550/arxiv.2502.00264) | 2025-02-01T01:44:55Z | 2025-02-04T04:13:25.000Z |
| [2502.00271](https://api.datacite.org/dois/10.48550/arxiv.2502.00271) | 2025-02-01T02:08:49Z | 2025-02-04T04:13:36.000Z |
| [2502.00299](https://api.datacite.org/dois/10.48550/arxiv.2502.00299) | 2025-02-01T03:49:47Z | 2025-02-04T04:18:47.000Z |
| [2502.00340](https://api.datacite.org/dois/10.48550/arxiv.2502.00340) | 2025-02-01T06:57:01Z | 2025-02-04T04:19:48.000Z |
| [2502.00382](https://api.datacite.org/dois/10.48550/arxiv.2502.00382) | 2025-02-01T09:41:01Z | 2025-02-04T04:20:49.000Z |
| [2502.00425](https://api.datacite.org/dois/10.48550/arxiv.2502.00425) | 2025-02-01T13:08:02Z | 2025-02-04T04:21:51.000Z |
| [2502.01235](https://api.datacite.org/dois/10.48550/arxiv.2502.01235) | 2025-02-03T10:50:03Z | 2025-02-04T04:50:28.000Z |

`01235` 虽处在 575 条所跨的新稿 ID 区间、未在这份 cs 切片正文找到，但 DataCite 独立包络成立。上述两路都不证明全球最早；对有具体早稿迹象的材料另查。例如 OmniHuman-1 的[同期实际项目页](https://web.archive.org/web/20250204104017id_/https://omnihuman-lab.github.io/)在 2/4 10:40:17 UTC 已披露同核心混合条件训练及精确论文链接；作者 [2/1 准备项目网页提交](https://github.com/omnihuman-lab/omnihuman-lab.github.io/commit/080b0cf67cb886aeaa8803df2f1102d58f56f67a)只是 Git 对象日期，未找到早于 2/4 的作者公开部署/可见存档，不能拿来覆盖公告。

## 代表性初筛与独立复核抽样入口

| 原始身份 | 处置 |
| --- | --- |
| `2502.00001`、`2502.00018`、`2502.00295` | PageRank 专用加速器、车间作业调度与耳罩低声关键词识别，分别不是 LLM 计算路径、模型生成与通用语音基础模型；最后一项 v1 exact Submitted 缺失不改变范围判定。 |
| `2502.00334`、`2502.00498`、`2502.01059`、`2502.01159`、`2502.01533` | 学科专门评价、CFD 自动化、光合作用研究、大气科学与蛋白质应用，按暂缓边界不开深审，不借 Evaluation 等节点重引入。 |
| `2502.00409`、`2502.01524` | 路由策略/视觉训练范式的综述型线索，归纳而非本窗新增机制或对已有判断的独立反证。 |
| [2502.01635v1](https://arxiv.org/abs/2502.01635v1) | Agent Index 是从公开项目/开发者回答整理字段的透明度清单，缺字段不等系统没做控制；其观察不构成可比较的评估/发布门证据。 |
| `2502.00072`、`2502.01154`、`2502.01225`、`2502.01633` | 安全信号只做非操作性范围判断；不采用攻击、绕过或漏洞复现作为候选或 Books，不保留流程、载荷、目标或复现链接。 |
| [Meta Frontier AI 公告](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/) | 首发 HTML 的 `article:published_time/datePublished=2025-02-03T20:00:51+00:00` 对应北京 2/4。公开首发说明只提供从风险评估到发布判断的治理意图与阈值/缓解过程，不是新机制或可比验证。链接现跳 [Version 2](https://ai.meta.com/static-resource/Meta_Advanced-AI-Scaling-Framework-v2)；定点查历史原资源的 Wayback 无邻近快照，不把后来阈值回填，不展开题外案例。 |
| [Google 年度 AI 治理公告](https://blog.google/innovation-and-ai/products/responsible-ai-2024-report-ongoing-work/) | 日标题标 2/4，结构化 `datePublished=2025-02-04T17:15:00+00:00`，北京时间 2/5；日标题不能覆盖明示偏移。 |

## 具名更早证据与修订

- **[RandLoRA](https://arxiv.org/abs/2502.00987v1)**：2/4 官方公告可定位，但 [OpenReview 根帖原页存档](https://web.archive.org/web/20250321160205id_/https://openreview.net/forum?id=Hn5eoTunHN) 标 `Published: 22 Jan 2025`；源 JSON `pdate=1737562418480` 对应 1/22 16:13:38.480 UTC，折算北京时间 1/23。原页作者、固定随机低秩基及可训练缩放的核心亦与[同核心早稿](https://openreview.net/notes/edits/attachment?id=n9cBiyubIi&name=pdf)和 arXiv 首稿一致。原官网验证页与两只 API 403 的缺口已由存档恢复。本次只证早于 arXiv，日期不是提交字段，也不重跑或重写窗外日报。
- **[2502.00026](https://arxiv.org/abs/2502.00026v1)**：[DataCite 原件](https://api.datacite.org/dois/10.48550/arxiv.2502.00026) v1 提交 `2025-01-21T17:10:52Z`，公告最早界 `2025-01-22T01:00:00Z`，登记 `2025-02-04T04:07:20.000Z`；精确工具返回 `cross_bjt_dates`。[AAAI 排期](https://aaai.org/wp-content/uploads/2025/01/AAAI-25-Poster-Schedule_2025-01-22.pdf#page=58)只证题名在日程，较后 proceedings 不能证明本窗首发；[绝对页最近存档](https://web.archive.org/web/20250205000838id_/https://arxiv.org/abs/2502.00026)在 2/5，不能收紧 1/22 下界。当前可读 v1 的 narrow BFP 不能定入本窗。
- **[DINO-WM v2](https://arxiv.org/html/2411.04983v2)**：当前 OAI 暗示 2/4，但不单独使用。同期 [2025-02-04 04:08:15 UTC 的官方 abs 存档](https://web.archive.org/web/20250204040815id_/https://arxiv.org/abs/2411.04983)有 `(this version, v2)`、精确 `2411.04983v2`、六环境摘要和 v2 提交 `Sat, 1 Feb 2025 02:40:49 UTC`。[历史说明](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)明示 replacement 也仅经公告公开，最早 2/3 20:00 ET；存档中确切 v2 是其实际公开的上界，涵盖区间同一北京时间 2/4。不依赖 v1 DOI 或同日 OAI 标记。原家族首稿是 2024-11，不记新论文。
- **[2202.03356 v6](https://arxiv.org/abs/2202.03356v6)**：OAI 信号经 v5/v6 正文摘要比较，无机制或对照主张变化；`NSDI '25` 评论并非本日 proceedings 发布，也未显示纠错/撤回。无本窗新增事件认定。
- **[2412.12178 v2](https://arxiv.org/abs/2412.12178v2)**：对比 [v1](https://arxiv.org/abs/2412.12178v1) 确认摘要 FFN 参数比例从不可能的 `3/2` 改成 `2/3`，约 50% 的局部稀疏分析和适用对象没有变；分数比例仍依架构，不是端到端加速。纠正发生于 v2，不从 OAI 把其公告归到本窗，也不将印刷倒数当新机制。
- **[2406.11668 v2](https://arxiv.org/abs/2406.11668v2)**：回看可见摘要与 `COLING 2025` 版本说明；摘要比较未出现新安全结论、撤回或纠错，不读取或者转述攻击细节。会议收录不是独立的本窗首次研究。

每日机构记录以日报 §2 的一行一源为准；具名 OpenReview 触发仅限同家族早稿。没有凭会议或当前 release 目录扩展周频来源。
