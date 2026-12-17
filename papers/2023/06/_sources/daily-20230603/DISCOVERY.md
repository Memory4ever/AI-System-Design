# 2023-06-03 Daily 原始发现记录

北京时间窗口为 2023-06-02。2026-12-12 11:23～11:25 +08:00 处理本窗入口与首批题摘。

## arXiv 公开入口

- [原始回放](https://web.archive.org/web/20230602013024id_/https://arxiv.org/list/cs/new)和[响应存档](ARXIV_CS_NEW_20230602013024.html.gz)。原页面公告为 `Fri, 2 Jun 23`，回放捕获 `2023-06-02T01:30:24Z`，对应北京时间 06-02 09:30:24。单页显示 1–817/817，条目 ID 去重后仍为 817。New 为 1–450，Cross 为 451–518，Replace 为 519–817。New/Cross 保留摘要，Replace 原页只给标题和版本替换标记。
- [DataCite 查询](https://api.datacite.org/dois?query=prefix%3A10.48550+AND+registered%3A%5B2023-06-01T16%3A00%3A00Z+TO+2023-06-02T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cdates%2Cdescriptions%2Curl%2Cversion%2CrelatedIdentifiers%2Ccreated%2Cregistered%2Cstate)实取 [841/841](DATACITE_REGISTERED_20230602.json.gz)，无下一页。[arXiv OAI cs 日界查询](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-06-02&until=2023-06-02&set=cs)实取 [460 条](ARXIV_OAI_20230602.xml.gz)，无 `resumptionToken`。两份记录用于类别、版本与日期反查，公开事件以原公告及必要的首公开补证为依据。
- 首轮按来源合同的 12 个 CS 类别和模型/训练/推理/Agent/多模态主题抽取线索。使用语言模型、Transformer、上下文、生成、量化、剪枝、蒸馏、PEFT、GPU、编译、部署、并行、检索、工具、评估、幻觉、视觉语言、世界模型、安全、撤回及近义标题。回看榜单各段相关标题，题摘判断按具体命题。当前已处理范围见首批记录和[日报候选表](../../03/README.md#3-候选与判断)。

## 首批准入

| 原公告行 | 材料 | 题摘判断 |
| --- | --- | --- |
| New 443 | [AWQ v1](https://arxiv.org/html/2306.00978v1) | 入选。用输入活跃度提高关键通道的量化分辨率，同时避免混合权重布局，需分开核质量和内核部署。 |
| New 445 | [SnapFusion v1](https://arxiv.org/html/2306.00980v1) | 入选。将 UNet 单步、去噪次数与解码改进分别验收，并用实际手机分阶段计时。 |
| New 291 | [Würstchen v1](https://arxiv.org/html/2306.00637v1) | 入选。把文本条件主生成放到更紧凑的潜空间，增加层间重建和潜变量解码义务。 |
| New 426 | [Flip-Flop Language Modeling v1](https://arxiv.org/html/2306.00946v1) | 入选。显式控制最后一次写入与读出的间隔和干扰，观察分布外错误长尾。 |
| New 1 | [TinyissimoYOLO v1](https://arxiv.org/abs/2306.00001v1) | 排除。0.5 MB 级微控制器部署针对物体检测及特定 CNN 加速器；未提供大模型执行或部署机制变化。 |
| New 17 | [GPT4GEO v1](https://arxiv.org/abs/2306.00020v1) | 排除。固定 GPT-4 的地理常识和推理切片，比较的主要是地理任务能力，没有新增可独立核验的通用评价设计。 |
| New 322 | [围术期并发症预测 v1](https://arxiv.org/abs/2306.00698v1) | 排除。使用已有 Transformer 做临床表格预测，属于暂缓范围。 |

四项拟入选和三项分层排除由主协调会话独立校准。校准要求 AWQ 绑定 v1 同位宽质量对照、SnapFusion 分清手机端阶段和全程、Würstchen 记录成本比较边界、Flip-Flop 限制合成任务的外推。

## 机构与去重

- [Google Research 原博客 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-06-01T16%3A00%3A00Z&published-max=2023-06-02T16%3A00%3A00Z&max-results=50) 的[原响应](GOOGLE_RESEARCH_BLOG_ATOM_20230602.xml.gz)给出 total=1。REVEAL 博文 `published=2023-06-01T10:25:00.000-07:00`（北京时间 06-02）。[博文](https://research.google/blog/retrieval-augmented-visual-language-pre-training/)描述的对比暖启动、检索得分注入融合、1.3B 预训练图文对及下游表与 [2022 年精确 v1](https://arxiv.org/html/2212.05221v1) §§3–5 相符，原方法和实验未在本窗重计。StyleDrop 和 SQL-PaLM 的后续官方索引/博文不能覆盖原 arXiv 首公开，需要继续核同家族发布路径。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)实取 1,459 条，按原生时间转北京时间过滤 05-30～06-05。仅见 05-31 PRM 与 06-01 Cybersecurity Grant Program 两个近窗索引。前者根据[原件归属核对](../../02/README.md#4-证据与知识整合)在北京时间 06-01 首发，本窗不重计。资助公告不提供模型或基础设施技术正文。继续核 OpenAI Research 早期目录的完整性。

## 续跑入口

- New/Cross 从 `2306.00186`、`.00354`、`.00409`、`.00424`、`.00738`、`.00739`、`.00813`、`.00887`、`.00924`、`.00942`、Cross `.00452` 与 `.00802` 继续逐项确认。首窗候选需补有线索的早稿与撤回/纠错标记。
- 已从 519–817 找到七个具名 Replace 并对读直接父子版。#598 Canary、#662 训练数据抽取、#688 Diffusion Policy、#712 Pythia 记忆、#813 Tree-Ring 的受影响证据见[日报 §4](../../03/README.md#4-证据与知识整合)。#779 [Pruning Meets LoRA v2](https://arxiv.org/html/2305.18403v2) 与 [v1](https://arxiv.org/html/2305.18403v1) 的正文段落、标题、表格行和图题经空白归一后 160/160 相同，当前未发现实质变化。#780 [Conformal Prediction v2](https://arxiv.org/html/2305.18404v2) 对照 [v1](https://arxiv.org/html/2305.18404v1) 只补先行工作出处与分组覆盖术语，原表和同/跨主题评价结果未变。两个排除均待独立校准，其余安全与重要修订信号继续按原榜补查。
