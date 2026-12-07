# 2025-05-22 Daily — 原始来源与准入记录

## 窗口与 arXiv 检索

窗口为北京 `2025-05-21 00:00–24:00`（左闭右开；UTC `2025-05-20T16:00Z–2025-05-21T16:00Z`）。不是旧 owner 字段字符串等于报告日期。2026-11-23 13:05 起北京时间核查。

两路有界入口：

1. 以[官方 cs 月目录快照](../official-arxiv-month-listing/cs-2025-05.html)、[历史发现索引](../may-2025-arxiv-announcement-recovery.json.gz)有限定位本窗公告批（旧推断字段 `announcement_beijing` 前缀 `2025-05-21` 仅作发现；月目录不等日公告，不继承旧候选、分数或归属）。主切片 `cs.CL/LG/DC/AI`，补系统 `cs.AR/PL/OS/PF`、视觉/动作 `cs.CV/RO`、检索协作 `cs.IR/MA`。按 ID 去重，先浏览 in-window 批次的标题，按架构/稀疏/KV/状态、量化与训练并行、后训练/表征、动态预算/验证、跨模态/生成/世界模型/VLA、检索与工具、性能及评价同义词缩窄；以 title 的 `language model|foundation model|reasoning|instruction tuning|reinforcement learning|pretrain|post.train|transformer|mixture.of.expert|speculative|GPU|KV.cache|decoding|quantiz|attention|multimodal|world model|vision.language|diffusion|flow match|tokeniz|agent|retrieval|scaling law|in.context|fine.tun|align|benchmark` 起步，再用下面分层实例和结构/算子/控制边界词补查。语义初筛不以正则自动入选；明显领域应用和泛通用方法不排入逐项队列。发现结果顺序 `2505.13452` 起、`2505.14687` 一带结束，逐条原件只为相关及模糊项定点打开。正式停查对象不因本轮恢复重开。
2. 对会改变处置的论文，核确切 v1 摘要、版本/撤回提示和必要原件；通过[官方公告与发号规则](https://info.arxiv.org/help/availability.html#announcement-schedule)、[DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)与 exact DOI 建区间。尝试的日路径 [cs.CL/2025-05-20](https://arxiv.org/list/cs.CL/2025-05-20) HTTP 400；月目录是 title/ID 发现面，不证明单篇日。未把搜索或旧日报当证据；提交时间、Updated:v1、DOI created、月级 Available 各自都不等首次公开。

下面逐条访问 exact DataCite DOI；`publisher=arXiv`、`state=findable`、`relationships.client.data.id=arxiv.content`，unique `Submitted:v1` 与版本身份，由 [包络工具](../../../../../scripts/arxiv_publication_date.py)复算；表中的正例最早界统一 `2025-05-21T00:00:00Z`（纽约周二 20:00 EDT），原 `registered` 为上界，都在北京 05-21，非精确公告时刻。arXiv 归属不自动代表其他渠道从未更早公开。日期闭合也不等准入或完成证据审阅。

| arXiv DOI 原件 | Submitted:v1 | registered | 复算 |
| --- | --- | --- | --- |
| [2505.13672](https://api.datacite.org/dois/10.48550/arxiv.2505.13672) | `2025-05-19T19:19:48Z` | `2025-05-21T01:53:36.000Z` | 公告包络仅北京 05-21 |
| [2505.13697](https://api.datacite.org/dois/10.48550/arxiv.2505.13697) | `2025-05-19T19:57:15Z` | `2025-05-21T01:54:12.000Z` | 公告包络仅北京 05-21 |
| [2505.13738](https://api.datacite.org/dois/10.48550/arxiv.2505.13738) | `2025-05-19T21:27:33Z` | `2025-05-21T01:55:09.000Z` | 公告包络仅北京 05-21 |
| [2505.13774](https://api.datacite.org/dois/10.48550/arxiv.2505.13774) | `2025-05-19T23:20:24Z` | `2025-05-21T01:56:01.000Z` | 公告包络仅北京 05-21 |
| [2505.13898](https://api.datacite.org/dois/10.48550/arxiv.2505.13898) | `2025-05-20T04:00:56Z` | `2025-05-21T01:58:56.000Z` | 公告包络仅北京 05-21 |
| [2505.13909](https://api.datacite.org/dois/10.48550/arxiv.2505.13909) | `2025-05-20T04:20:18Z` | `2025-05-21T01:59:11.000Z` | 公告包络仅北京 05-21 |
| [2505.13934](https://api.datacite.org/dois/10.48550/arxiv.2505.13934) | `2025-05-20T05:02:53Z` | `2025-05-21T01:59:47.000Z` | 公告包络仅北京 05-21 |
| [2505.14146](https://api.datacite.org/dois/10.48550/arxiv.2505.14146) | `2025-05-20T09:53:56Z` | `2025-05-21T02:04:47.000Z` | 公告包络仅北京 05-21 |
| [2505.14172](https://api.datacite.org/dois/10.48550/arxiv.2505.14172) | `2025-05-20T10:25:17Z` | `2025-05-21T02:05:23.000Z` | 公告包络仅北京 05-21 |
| [2505.14201](https://api.datacite.org/dois/10.48550/arxiv.2505.14201) | `2025-05-20T11:01:33Z` | `2025-05-21T02:06:03.000Z` | 公告包络仅北京 05-21 |
| [2505.14216](https://api.datacite.org/dois/10.48550/arxiv.2505.14216) | `2025-05-20T11:22:34Z` | `2025-05-21T02:06:24.000Z` | 公告包络仅北京 05-21 |
| [2505.14260](https://api.datacite.org/dois/10.48550/arxiv.2505.14260) | `2025-05-20T12:12:17Z` | `2025-05-21T02:07:26.000Z` | 公告包络仅北京 05-21 |
| [2505.14302](https://api.datacite.org/dois/10.48550/arxiv.2505.14302) | `2025-05-20T12:54:43Z` | `2025-05-21T02:08:27.000Z` | 公告包络仅北京 05-21 |
| [2505.14314](https://api.datacite.org/dois/10.48550/arxiv.2505.14314) | `2025-05-20T13:00:59Z` | `2025-05-21T02:08:45.000Z` | 公告包络仅北京 05-21 |
| [2505.14321](https://api.datacite.org/dois/10.48550/arxiv.2505.14321) | `2025-05-20T13:07:55Z` | `2025-05-21T02:08:55.000Z` | 公告包络仅北京 05-21 |
| [2505.14357](https://api.datacite.org/dois/10.48550/arxiv.2505.14357) | `2025-05-20T13:41:45Z` | `2025-05-21T02:09:46.000Z` | 公告包络仅北京 05-21 |
| [2505.14362](https://api.datacite.org/dois/10.48550/arxiv.2505.14362) | `2025-05-20T13:48:11Z` | `2025-05-21T02:09:52.000Z` | 公告包络仅北京 05-21 |
| [2505.14438](https://api.datacite.org/dois/10.48550/arxiv.2505.14438) | `2025-05-20T14:42:20Z` | `2025-05-21T02:11:38.000Z` | 公告包络仅北京 05-21 |
| [2505.14455](https://api.datacite.org/dois/10.48550/arxiv.2505.14455) | `2025-05-20T14:52:41Z` | `2025-05-21T02:12:02.000Z` | 公告包络仅北京 05-21 |
| [2505.14513](https://api.datacite.org/dois/10.48550/arxiv.2505.14513) | `2025-05-20T15:41:05Z` | `2025-05-21T02:13:30.000Z` | 公告包络仅北京 05-21 |
| [2505.14582](https://api.datacite.org/dois/10.48550/arxiv.2505.14582) | `2025-05-20T16:38:32Z` | `2025-05-21T02:15:10.000Z` | 公告包络仅北京 05-21 |
| [2505.14617](https://api.datacite.org/dois/10.48550/arxiv.2505.14617) | `2025-05-20T17:03:12Z` | `2025-05-21T02:16:00.000Z` | 公告包络仅北京 05-21 |
| [2505.14625](https://api.datacite.org/dois/10.48550/arxiv.2505.14625) | `2025-05-20T17:16:44Z` | `2025-05-21T02:16:12.000Z` | 公告包络仅北京 05-21 |
| [2505.14669](https://api.datacite.org/dois/10.48550/arxiv.2505.14669) | `2025-05-20T17:55:50Z` | `2025-05-21T02:17:13.000Z` | 公告包络仅北京 05-21 |
| [2505.14683](https://api.datacite.org/dois/10.48550/arxiv.2505.14683) | `2025-05-20T17:59:30Z` | `2025-05-21T02:17:33.000Z` | 公告包络仅北京 05-21 |
| [2505.13488](https://api.datacite.org/dois/10.48550/arxiv.2505.13488) | `2025-05-14T07:42:27Z` | `2025-05-21T01:49:17.000Z` | 跨日；见定点段 |
| [2505.13514](https://api.datacite.org/dois/10.48550/arxiv.2505.13514) | `2025-05-17T03:09:33Z` | `2025-05-21T01:49:53.000Z` | 跨日；见定点段 |
| [2505.13544](https://api.datacite.org/dois/10.48550/arxiv.2505.13544) | `2025-05-19T02:09:41Z` | `2025-05-21T01:50:36.000Z` | 跨日；见定点段 |

- [MTLA v1](https://arxiv.org/abs/2505.13544v1)：最早界 `2025-05-20T00:00:00Z`，上界 `2025-05-21T01:50:36.000Z`；打印时间覆盖 BJT 20/21，旧索引 `Updated:v1=2025-05-21T00:02:26Z` 仅线索。[作者仓库](https://github.com/D-Keqi/mtla) `createdAt=2025-05-19T01:03:39.000Z` 仅证创建；[作者社交帖](https://www.linkedin.com/posts/keqideng98_multi-head-temporal-latent-attention-activity-7332586186386903040-wDUi)只显示相对时间且标为已编辑，不提供窗内同版本首发而 NeurIPS 发布更晚。恢复需 v1 分门类历史正式公告原件，或带时区、可定位同稿全文的当时作者公开帖。
- [Source framing v1](https://arxiv.org/abs/2505.13488v1)：最早界 `2025-05-15T00:00:00Z`、上界 `2025-05-21T01:49:17.000Z`。控制相同断言的声明作者后可构成 judge 偏差证据，不能用此宽区间加入当窗。需同 v1 的正式日公告或定年日且能定位全文的作者原始发布。
- [Induction Head Toxicity](https://arxiv.org/abs/2505.13514v1)：v1 入口明示有较新撤回版本；不能复用撤回版，也不能把旧版本可打开视为仍有效的已解决日期/采用链。v1 自身时间包络亦跨北京 20/21。不纳入；若以后重开只看未撤回证据及官方撤回说明与日公告。
- [BAGEL arXiv v1](https://arxiv.org/abs/2505.14683v1)：arXiv 公告包络确定本窗，但更早同核心公开有具体信号：[作者目录](https://seed.bytedance.com/en/public_papers/emerging-properties-in-unified-multimodal-pretraining)只有 `2025-05-20` 且链接 arXiv，对应[作者仓库 News](https://github.com/ByteDance-Seed/Bagel)称 May 20 同时放出正文、demo、模型，无时间或时区；[HF author artifact API](https://huggingface.co/api/models/ByteDance-Seed/BAGEL-7B-MoT) `createdAt=2025-05-19T23:27:50.000Z`，[history](https://huggingface.co/api/models/ByteDance-Seed/BAGEL-7B-MoT/commits/main) 权重相关提交 `c73e78c940e85eba665e6010f10403777dc837b6` 时间 `2025-05-20T03:00:35.000Z`，都不等匿名公开时刻。Seed 的 [技术博客](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)实际是 05-28；当前 README 还记录 06-15 修正 KRIS/RISE 的评估结果，后修不能冒充首版结果。没有可界定更早同核心正文、正式开源和当时修订的可用原件前，分开保留日期/版本，不拿首版演示或后修分数作当窗正证。
- [Power Lines](https://arxiv.org/abs/2505.13738v1)：[Cerebras 编目](https://www.cerebras.ai/publications) 标 May 19 的一行指 arXiv/NeurIPS，不是独立发布的等价正文；保留该原始标签，采用 exact DOI 公告包络，未发现实质更早正文。

尾批同法定点复算（工具将整秒字段打印为 `Z`；表还原检得原始 DataCite `.000Z`。未以最早界反推精确公开时分）。

| arXiv DOI 原件 | Submitted:v1 | registered | 复算 |
| --- | --- | --- | --- |
| [2505.13515](https://api.datacite.org/dois/10.48550/arxiv.2505.13515) | `2025-05-17T04:11:17Z` | `2025-05-21T01:49:55.000Z` | 跨日；见定点段 |
| [2505.13581](https://api.datacite.org/dois/10.48550/arxiv.2505.13581) | `2025-05-19T15:41:39Z` | `2025-05-21T01:51:28.000Z` | 跨日；见定点段 |
| [2505.13652](https://api.datacite.org/dois/10.48550/arxiv.2505.13652) | `2025-05-19T18:50:15Z` | `2025-05-21T01:53:08.000Z` | 公告包络仅北京 05-21 |
| [2505.13737](https://api.datacite.org/dois/10.48550/arxiv.2505.13737) | `2025-05-19T21:24:13Z` | `2025-05-21T01:55:08.000Z` | 公告包络仅北京 05-21 |
| [2505.13813](https://api.datacite.org/dois/10.48550/arxiv.2505.13813) | `2025-05-20T01:48:46Z` | `2025-05-21T01:56:56.000Z` | 公告包络仅北京 05-21 |
| [2505.13820](https://api.datacite.org/dois/10.48550/arxiv.2505.13820) | `2025-05-20T02:01:55Z` | `2025-05-21T01:57:05.000Z` | 公告包络仅北京 05-21 |
| [2505.13866](https://api.datacite.org/dois/10.48550/arxiv.2505.13866) | `2025-05-20T03:21:52Z` | `2025-05-21T01:58:11.000Z` | 公告包络仅北京 05-21 |
| [2505.13878](https://api.datacite.org/dois/10.48550/arxiv.2505.13878) | `2025-05-20T03:32:37Z` | `2025-05-21T01:58:28.000Z` | 公告包络仅北京 05-21 |
| [2505.13888](https://api.datacite.org/dois/10.48550/arxiv.2505.13888) | `2025-05-20T03:48:34Z` | `2025-05-21T01:58:42.000Z` | 公告包络仅北京 05-21 |
| [2505.13949](https://api.datacite.org/dois/10.48550/arxiv.2505.13949) | `2025-05-20T05:28:21Z` | `2025-05-21T02:00:08.000Z` | 公告包络仅北京 05-21 |
| [2505.13963](https://api.datacite.org/dois/10.48550/arxiv.2505.13963) | `2025-05-20T06:01:09Z` | `2025-05-21T02:00:29.000Z` | 公告包络仅北京 05-21 |
| [2505.14036](https://api.datacite.org/dois/10.48550/arxiv.2505.14036) | `2025-05-20T07:31:38Z` | `2025-05-21T02:02:13.000Z` | 公告包络仅北京 05-21 |
| [2505.14042](https://api.datacite.org/dois/10.48550/arxiv.2505.14042) | `2025-05-20T07:39:22Z` | `2025-05-21T02:02:21.000Z` | 公告包络仅北京 05-21 |
| [2505.14069](https://api.datacite.org/dois/10.48550/arxiv.2505.14069) | `2025-05-20T08:21:00Z` | `2025-05-21T02:02:58.000Z` | 公告包络仅北京 05-21 |
| [2505.14178](https://api.datacite.org/dois/10.48550/arxiv.2505.14178) | `2025-05-20T10:32:30Z` | `2025-05-21T02:05:31.000Z` | 公告包络仅北京 05-21 |
| [2505.14233](https://api.datacite.org/dois/10.48550/arxiv.2505.14233) | `2025-05-20T11:41:21Z` | `2025-05-21T02:06:49.000Z` | 公告包络仅北京 05-21 |
| [2505.14238](https://api.datacite.org/dois/10.48550/arxiv.2505.14238) | `2025-05-20T11:43:25Z` | `2025-05-21T02:06:55.000Z` | 公告包络仅北京 05-21 |
| [2505.14246](https://api.datacite.org/dois/10.48550/arxiv.2505.14246) | `2025-05-20T11:59:25Z` | `2025-05-21T02:07:07.000Z` | 公告包络仅北京 05-21 |
| [2505.14264](https://api.datacite.org/dois/10.48550/arxiv.2505.14264) | `2025-05-20T12:13:44Z` | `2025-05-21T02:07:32.000Z` | 公告包络仅北京 05-21 |
| [2505.14309](https://api.datacite.org/dois/10.48550/arxiv.2505.14309) | `2025-05-20T12:58:07Z` | `2025-05-21T02:08:37.000Z` | 公告包络仅北京 05-21 |
| [2505.14398](https://api.datacite.org/dois/10.48550/arxiv.2505.14398) | `2025-05-20T14:14:38Z` | `2025-05-21T02:10:42.000Z` | 公告包络仅北京 05-21 |
| [2505.14454](https://api.datacite.org/dois/10.48550/arxiv.2505.14454) | `2025-05-20T14:52:31Z` | `2025-05-21T02:12:01.000Z` | 公告包络仅北京 05-21 |
| [2505.14524](https://api.datacite.org/dois/10.48550/arxiv.2505.14524) | `2025-05-20T15:46:59Z` | `2025-05-21T02:13:45.000Z` | 公告包络仅北京 05-21 |
| [2505.14569](https://api.datacite.org/dois/10.48550/arxiv.2505.14569) | `2025-05-20T16:28:08Z` | `2025-05-21T02:14:52.000Z` | 公告包络仅北京 05-21 |
| [2505.14631](https://api.datacite.org/dois/10.48550/arxiv.2505.14631) | `2025-05-20T17:23:25Z` | `2025-05-21T02:16:20.000Z` | 公告包络仅北京 05-21 |
| [2505.14681](https://api.datacite.org/dois/10.48550/arxiv.2505.14681) | `2025-05-20T17:59:16Z` | `2025-05-21T02:17:30.000Z` | 公告包络仅北京 05-21 |
| [2505.14682](https://api.datacite.org/dois/10.48550/arxiv.2505.14682) | `2025-05-20T17:59:26Z` | `2025-05-21T02:17:32.000Z` | 公告包络仅北京 05-21 |
| [2505.14685](https://api.datacite.org/dois/10.48550/arxiv.2505.14685) | `2025-05-20T17:59:45Z` | `2025-05-21T02:17:36.000Z` | 公告包络仅北京 05-21 |
| [2505.14185](https://api.datacite.org/dois/10.48550/arxiv.2505.14185) | `2025-05-20T10:41:49Z` | `2025-05-21T02:05:41.000Z` | 公告包络仅北京 05-21 |
| [2505.14667](https://api.datacite.org/dois/10.48550/arxiv.2505.14667) | `2025-05-20T17:54:54Z` | `2025-05-21T02:17:10.000Z` | 公告包络仅北京 05-21 |

- [LoRASuite v1](https://arxiv.org/abs/2505.13515v1)：机制上用旧/新基模型参数和层/头对应迁移既有 adapter，而非同底座 rank 对照；包络 `2025-05-20T00:00:00Z` 到 `2025-05-21T01:49:55.000Z`，跨北京 20/21。[作者仓库](https://github.com/YananLi18/LoRASuite) `createdAt=2025-05-19T08:57:02.000Z` 仅说明记录创建，不等公开；未发现带时区且指回同稿的独立公告。
- [RAR v1](https://arxiv.org/abs/2505.13581v1)：在 RAG 中将 moderation 配置与模型训练分开，防御性受限思路；包络 `2025-05-20T00:00:00Z` 到 `2025-05-21T01:51:28.000Z`，定点检索仅恢复 arXiv 同稿及二级索引，无独立日期原件。不展开绕过或载荷。

## 机构发布与切片

- OpenAI Research 主入口及站内索引定点查 May 20–21 明示日期条目。[Responses API 博客](https://openai.com/index/new-tools-and-features-in-the-responses-api/)只有 May 21 日期。[开发者社区原件](https://community.openai.com/t/1266973.json)首帖 `2025-05-21T16:29:40.916Z`，另有[讨论原件](https://community.openai.com/t/1266972.json) `2025-05-21T16:22:22.660Z`，均是北京 05-22；较晚证明不能裁掉博客较早可能区间。找到技术版本的明确契约变化，但未找到北京时间 05-21 的精度足够的 earlier 公告。同一机构 [Sam/Jony](https://openai.com/sam-and-jony/)合作公告不披露模型技术机制，日期不影响排除。
- Anthropic Research 与[Claude 4 官方发布原件](https://www.anthropic.com/news/claude-4)：后者 JSON-LD 和 meta `2025-05-22T00:00:00.000Z`，即使值只有官方页面规定的日期序列化，也已不是 05-21 有证发布。未发现窗内另项相关稿。
- Google DeepMind / Google Research 目录 + [I/O 根公告](https://blog.google/innovation-and-ai/technology/ai/io-2025-keynote/)含技术更新链接：主公告、[Gemini Diffusion](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)、[Gemini 2.5](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025/)、[媒体模型](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)及 [开发者摘要](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-developer-updates-io-2025/)的独立 `datePublished=2025-05-20T17:45:00+00:00`，北京 05-21 01:45。Gemma 3n preview 页面只标 “MAY 20, 2025”，与采用带时区摘要同一预览，另有[当日正式开发者 keynote](https://www.youtube.com/watch?v=GjvgtwSOCao) 56:25 起。六月完整版本器件/基准不能回填。
- Meta [Research](https://ai.meta.com/research/)及[归档第 4 页](https://ai.meta.com/blog/?page=4)：取五月相邻旧条目，不按首页缺失宣布零。May 21 Llama Startup Program 是合作扶持，May 13 黑客松是活动且窗外，May 14 UMA 是窗外且 AI for Science。无合格机制。
- Qwen [Blog](https://qwenlm.github.io/blog/)和[Qwen3 主公告](https://qwenlm.github.io/blog/qwen3/)；站点与 May 20–21 题名定向检索，April 模型首发与后续更新不机械归属；不因首页窗口不可浏览宣称完整历史索引。
- DeepSeek [官网](https://www.deepseek.com/)及[官方 API Changelog](https://api-docs.deepseek.com/updates/)定位五月与相邻条目，R1-0528 为 May 28，不记本窗。
- Moonshot [Kimi 博客](https://platform.kimi.com/blog)、[GitHub 组织与作者项目](https://github.com/MoonshotAI/Kimi-Audio)：入口及定向时间搜索，API 枚举 HTTP 403，未以今天的主页/项目创建时刻代替历史可用性；未定位窗内新材料。
- Z.ai [Research 首查](https://www.zhipuai.cn/zh/research)，用 [官方 GLM-4 仓库](https://github.com/zai-org/GLM-4)与 [发布说明](https://docs.z.ai/release-notes/new-released)补以五月 GLM/Z1 和发布关键词；组织 API HTTP 403，当前动态目录不是历史完整截面。
- Seed [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)，定点 BAGEL、Seed1.5/VL、Seedream；BAGEL 原字段与正负版本限见上。
- 百度 [ERNIE Blog](https://ernie.baidu.com/blog/zh/)、[官方仓库](https://github.com/PaddlePaddle/ERNIE)业务与技术条目定点；当前博客不能反推 05-21 公告；月级 ERNIEKit 1.0 = June，仓库 API HTTP 403。
- 小米 [MiMo 站](https://mimo.xiaomi.com/)、[当时对应 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo)最新 README 与 May 20–21 定向检索；MiMo-7B-RL-0530 晚于本窗，仓库 API HTTP 403，不能把 later paper/repo visibility 写为本窗零遗漏。
- MiniMax [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)及[MiniMax-M1 公告](https://www.minimax.io/news/minimaxm1)；后者 June 16，定位相邻日期。组织 API HTTP 403；未发现窗内技术原件。
- llm-d 只因当周发布线索做定点排除：项目 `datePublished=2025-05-20T08:00:00.000Z`，Red Hat 技术页 `2025-05-20T12:00:00+0000`，实际均为 BJT 05-20。结合 05-21 日报对同一事件的精确查证，不重列；没有证据触发本窗通用 Gateway 或 MCP 版本扫描。

## 分层准入与排除样本

- ArXiv 范围样本：[MedEIR](https://arxiv.org/abs/2505.13482v1) 把已知 ALiBi/训练策略用于检索 embedding；跨领域基础性增量未独立识别，保留医学应用和一般 retrieval 两种结果口径，不以标题断言“只测医学”；[NOVA](https://arxiv.org/abs/2505.14064v1)临床 MRI 评价，不开启医疗与 AI for Science。
- ArXiv 同主题但贡献有限：[Federated Low-Rank Adaptation Survey](https://arxiv.org/abs/2505.13502v1)属文献整理而非新的通信/adapter 可行性证据；[TransBench](https://arxiv.org/abs/2505.14244v1)的工业翻译场景分项不足以建立新的通用验证机制或反证；[ACPs](https://arxiv.org/abs/2505.13523v1)的餐厅订位示例支持接口演示而非发布真实互操作、授权、幂等或失败恢复验证，不把协议命名替代工程契约。
- Google 收窄：[I/O 产品更新](https://blog.google/products-and-platforms/products/gemini/gemini-app-updates-io-2025/)中的订阅与 Flow 集成非研究机制。Veo 3 原件支持“产品输出音画一起生成”的功能事实，不披露联合表征或分离生成与同步的对照；Imagen 4 文本渲染与变体宣传无可审机制。2.5 Pro Deep Think 的“parallel thinking”不足以恢复执行结构、搜索和预算，Developer preview 的 MCP 支持/预算控制也不是协议发布或具体授权语义更改；当窗技术增量留下列的两项。
- 纠错/安全信号留名供独核；只按防御性的评价与可靠性检查讨论，不复述攻击或绕过方法。当前筛选不是某研究方向或全部平台的安全保证。
- 尾批仍排除：14505 ModRWKV 主要替换现成 RWKV-7 背骨、配轻 adapter，联合配置与初始化变化未给出新的递推或 cache contract；14246 Visual-ARFT 的自有 MAT 和工具集一起引入，结果不孤立新的视觉 tool 学习机制，不能拿整体增益当真实工具调用依据。可改变处置的外部日期缺口只限具名条目。

## 独立复核后的定点改判

- 只对上表已核日期且上一轮未写贡献处置的六家族补核精确 v1。13888 的轨迹位置可作可解释动作辅助信号；14036 的循环再加噪与早停改变采样预算路由；14042 的限定二分类理论分开无更新迁移与强防御训练失效；14178 的黑箱输入格式实验不同于 14172 修改模型；14233 的标签注意力目标区别于只监督最终输出；14264 的参考回报差区别于普通组内归一。均按标准范围接入日报 §§3–4，不扩读无关领域、后版或附件。
- 13949 FlashThink 原以未证墙钟和没有通用 verifier 时点为由不纳入。复核精确 v1 §§3、4.2–4.4 后，确认不同判定器确实改变同任务下的准确率—推理 token 工作点；可作窄结论，不等待因果服务收益。14682 UniGen 原以非独立 verifier 和未报总成本为由不纳入；精确 v1 §3.5、§4.3.2 表 4–5 支持同模型结构化验证与单一终局打分差异，比较对象仍是同模型或适配后的 Show-o。作者 GitHub 仓库可见创建时间为后来的 2025-11-12；同名 2024 UniGen 文本数据论文不是同家族。两项改为标准审阅、仅报告，不补造跨系统结论。
- [BAGEL issue #1](https://github.com/ByteDance-Seed/Bagel/issues/1) `2025-05-21T07:12:14Z` 已有读者报告看到官方 7B checkpoint；[issue #4](https://github.com/ByteDance-Seed/Bagel/issues/4) `2025-05-21T07:55:10Z` 已有读者报告使用官方 demo。这界定两种工件可见性的上界，不界定首公开；5d85f73 主支同日提交也不是自动公开证据。首稿及六月纠错边界仍隔离。
