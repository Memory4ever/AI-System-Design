# 2024-03-25 历史 Daily：原始入口与筛选边界

实际核查北京时间 2026-12-03 09:22～09:28。报告日为 2024-03-25，来源窗为 **北京时间 2024-03-24**，对应 UTC `[2024-03-23T16:00:00Z, 2024-03-24T16:00:00Z)`。按 V3 只处理每日入口和发生的定点线索；不查每周组，不用 Catchup，不访问暂停材料。分别记录研究正文、模型 artifact、发布/纠错和二次转换，不以搜索或索引时间重排归属。

## arXiv 日切核验

[公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)以 `America/New_York` 计，目标日期在 EDT。纽约周四 20:00 对应北京周五 08:00；纽约周日（03-24）20:00 对应北京周一（03-25）08:00。目标北京时间自然日跨纽约周六中午到周日中午，没有常规公告时刻。核对日边界用如下官方 CS 列表的存档原件；页面捕获时钟不是首次公开时刻。

| 公告页标签 | 存档捕获（UTC） | 页面 New / Cross-list / Replacement | HTML SHA-256 |
| --- | --- | --- | --- |
| 2024-03-22 | [20240322161809](https://web.archive.org/web/20240322161809id_/https://arxiv.org/list/cs/new) | 384 / 45 / 270 | `ff96da374f6046a8097f9829c41472576b6cefc45297d60c0ce6b25227ffae27` |
| 2024-03-25 | [20240326000324](https://web.archive.org/web/20240326000324id_/https://arxiv.org/list/cs/new) | 397 / 42 / 237 | `5cf1078f7acabc62b5b8ce00384aa35b140c2d3e9020ce27f618128e81d0000a` |

未把前后榜整表扩成当天的题摘队列。到期分类的主题切片为：CL/LG 的架构、训练、上下文、后训练和评价；DC/AR/PL/OS/PF 的 GPU 计算、编译、调度和状态；AI/IR/MA 的推理、工具、RAG 与协作；CV/RO 的多模态生成、世界模型与 VLA。常规公告日边界跨主题；窄补检查找站外 event，不声称全学科召回。

DataCite 固定 `client-id=arxiv.content`、`state=findable`、`page[size]=1`，查询 `registered:[起点T16:00:00.000Z TO 翌日T15:59:59.999Z]`（UTC，闭区间到毫秒），返回以下界面首个结果及总数；本窗为空即止，邻日只作查询正对照。登记旁证不是公告的完整重建，更不表示所有旧稿修订或站外发布日期。

| 北京日及查询 | `meta.total` / `totalPages` | `data` 首个 DOI 的实际字段 |
| --- | --- | --- |
| [03-22](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-21T16%3A00%3A00.000Z+TO+2024-03-22T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) | 1168 / 1168 | `10.48550/arxiv.2403.13850`, `registered=2024-03-22T03:15:29Z`, `state=findable`, `client=arxiv.content` |
| [03-24](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-23T16%3A00%3A00.000Z+TO+2024-03-24T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) | 0 / 0 | `data=[]` |
| [03-25](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-24T16%3A00%3A00.000Z+TO+2024-03-25T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) | 761 / 761 | `10.48550/arxiv.2403.15015`, `registered=2024-03-25T02:00:17Z`, `state=findable`, `client=arxiv.content` |

## 机构目录读到的范围

复用可读的原始官方目录缓存但只在本日重新切片。辅助搜索限定约 03-21～03-26 和模型、训练/推理、评价、Agent、表示、多模态、技术发布等，检查前排命中的原始归属，不做全结果普查；索引错误年份、旧文更新、无关项不作为当日原始发布。`org:<owner> created:2024-03-22..2024-03-26` 的 [GitHub API](https://api.github.com/search/repositories?q=org%3AMoonshotAI%20created%3A2024-03-22..2024-03-26&per_page=10) 对 `MoonshotAI`、`zai-org`、`ByteDance-Seed`、`MiniMax-AI` 分别得 `total_count=0,incomplete_results=false`，无下一页；只是现存仓库创建的辅助信号，不涵盖 release、私有改公开或删除事件。

| 清单 ID | 可复查入口及筛选依据 |
| --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)和[站点 RSS](https://openai.com/news/rss.xml)回溯 3 月，邻近 03-25 [Sora first impressions](https://openai.com/index/sora-first-impressions/)与 03-21 [JetBrains](https://openai.com/index/jetbrains/)。前者是编辑过的创作案例和使用感受，不是新的训练/推理方法或受控对照；后者是已有模型在 IDE 的接入，日期也均非本窗。03-29 Voice Engine 是不同发布，不读其实验作本日证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[News 历史目录](https://www.anthropic.com/news?subjects=alignment)在 03-25 第三方测试政策／03-20 企业合作之间跨窗；03-19 Vertex AI 上线亦窗外。定窗 Anthropic 域主要返回旧 Claude 3 首发等，不以检索日期创建新事件。 |
| SRC-GOOGLE-AI | [Research 三月博客](https://research.google/blog/2024/03/)的列表邻窗 03-28 AutoBNN、03-20 医学与洪水场景（例示日期边界，不进入项目机制筛选）；[DeepMind Publications 第 5 页](https://deepmind.google/research/publications/page/5/)近窗 03-27 长文事实性/重校准→03-21 前沿模型风险评估，之后至 03-19 DiPaCo，均非本窗。三月 DeepMind Blog 分类列表定点读至 TacticAI→SIMA；不是发号日期依据。 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/research/publications/)和 [AI at Meta Blog 历史列表](https://ai.meta.com/blog/?page=8)定位，加 [Newsroom 2024-03](https://about.fb.com/news/2024/03/)近窗邻项 03-28 加密说明和 03-19 选举准备。具名历史项目及官方域 LLM／开放模型／表示补检未见当窗 FAIR 增量。 |
| SRC-QWEN | [第 8 页](https://qwenlm.github.io/blog/page/8/)读完 5 卡（04-16→01-25）；近窗两卡 03-28 MoE、02-04 Qwen1.5。未拿近期迁移后的博客日期回填当日。 |
| SRC-DEEPSEEK | [研究入口](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、[DeepSeek-VL 官方发布栏](https://github.com/deepseek-ai/DeepSeek-VL#2-release)止于相关 03-14/13/11；2025 的 `-0324` 模型命名不能当 2024-03-24 发布。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)与 [API changelog](https://platform.kimi.com/docs/changelog)现行目录无本窗切片；官方域查 2024-03 长文本与发布时间，辅助结果所见 200 万字内测线索集中指向 03-18，不支持当日技术事件。仓库辅助结果见上。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不请求任何该来源或其等价入口。 |
| SRC-ZAI | [当前 Research](https://www.zhipuai.cn/zh/research)文本仅回到所见 2025-12 项；[官方发布栏](https://docs.z.ai/release-notes/new-released)无旧档。查 2024-03 的 GLM/多模态具名线索及仓库，没有可用的 2024-03-24 原始目录，不记零。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)及下表 API。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)，[千帆历史动态](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)依序跨 04-02、03-13、02-28；[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)的 ERNIE 4.5 开源是后来的另一条线，无本窗候选。 |
| SRC-XIAOMI-MIMO | [MiMo 首页](https://mimo.xiaomi.com/)与[官方 MiMo 模型仓](https://github.com/XiaomiMiMo/MiMo)确认为 2025 起的模型线。 |
| SRC-MINIMAX | [英语](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)与 [MiniMax-AI](https://github.com/MiniMax-AI)。官方域查当月模型/技术，现行档或量级较粗的历史材料不能重建当日目录，仓库辅助结果也不能代替。 |

### Seed 分页

请求头 `x-tt-locale: US`，固定 `publish_year=2024&count=20&order_desc=true`，实际条数取 `sub_article_list`，`ArticleMeta.PublishDate` 毫秒字段加 8 小时后按自然日。返回条数不一致是目录缺口，不扩大成本窗逐条做其它月份的论文审阅。

| 请求 | 本页实返 | `total` | `has_more` / `next_page_token` |
| --- | --- | --- | --- |
| [论文 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) | 19 | 52 | `true` / `20` |
| [论文 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) | 18 | 52 | `true` / `40` |
| [论文 40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true) | 10 | 52 | `false` / 空 |
| [Blog 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) | 2 | 31 | `true` / `20` |
| [Blog 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true) | 0 | 31 | `false` / 空 |

最后一页的论文目录标签从 04-09（ID 74，Magic-Boost）跨到 03-20（ID 75，Magic-Me）再到 03-10（ID 220）及更早日期；标签不自动确认为原始公开日。Blog 两卡为 12-12（ID 2450）和 10-11（ID 2456）。五个返回页面的可见卡均未标本窗；其他身份不明，保留 §5 的恢复条件。

## 具名 Base 发布与关联校准

补检 `Mistral 7B v0.2 base, hackathon, Mar 23/24` 命中同一公告的转载和社区转换；转载只用于找回原始 ID。官方 [发布](https://x.com/MistralDevs/status/1771670765521281370) X 网页本次无可读正文，但 [X 自有嵌入接口结果](https://cdn.syndication.twimg.com/tweet-result?id=1771670765521281370&token=ab)返回 `created_at=2024-03-23T22:50:01.000Z`、`user.screen_name=MistralDevs` 和原帖正文/链接。它明确是 Instruct v0.2 所用的 raw pretrained Base，32k、`theta=1e6`、无 sliding window，含 [CDN 原始包](https://models.mistralcdn.com/mistral-7b-v0-2/mistral-7B-v0.2.tar)与[活动指南](https://github.com/mistralai-sf24/hackathon)。北京时间 03-24 06:50，直接证据是发布声明，而不是仓库创建推定。

| 材料 | 可复查字段与处理 |
| --- | --- |
| CDN HEAD、[官方模型目录](https://docs.mistral.ai/models/mistral-7b-0-2) | `HTTP/2 200`, `content-length=14483517440`, `last-modified=Sat, 23 Mar 2024 19:21:08 GMT`, `etag="90938aef18802eb28ea58bf31848f955-2763"`。仅核当前对象与官方链接；Last-Modified 不等发布时，Multipart ETag 不是内容哈希。官网现把 Base/Instruct 分列，未拿现行整页日期定 Base 历史归属。 |
| [历史 Instruct 仓](https://huggingface.co/api/models/mistralai/Mistral-7B-Instruct-v0.2)／[#70 更新 API](https://huggingface.co/api/models/mistralai/Mistral-7B-Instruct-v0.2/discussions/70) | 仓 `createdAt=2023-12-11T13:18:44Z`，与[同年发布](https://mistral.ai/news/la-plateforme/)交叉印证；PR `createdAt=2024-03-23T23:52:11Z`，`merged=2024-03-24T00:04:13Z`，精确 diff `41b61a33…` 仅 README。父 Base 指向与 SWA 描述确有改正，跟本次发布一起深入处理，不能算新 Instruct artifact。 |
| [社区 commits API](https://huggingface.co/api/models/mistral-community/Mistral-7B-v0.2/commits/main) | `createdAt=2024-03-23T22:27:12Z`（模型 API），`c8880673…` initial commit `22:27:14Z`，`3e3f3cf5…` 首权重 `22:28:21Z`，三者不证明当时已公开；该提交的模型文件树有三个分片及索引。与 `651f3a35…` 只更新 config 同属此格式，不是作者原包或架构的第二次首发。原公告提供独立可确认的发布日。 |
| [社区 #1](https://huggingface.co/mistral-community/Mistral-7B-v0.2/discussions/1) 和 [修正提交](https://huggingface.co/mistral-community/Mistral-7B-v0.2/commit/a9c96452b03842672775338054f49f7b82c68854) | `createdAt=2024-03-24T16:14:58Z` 与修正 `2024-03-25T09:04:13Z` 都是北京 03-25，定点读取只用以解释本窗配置不应当成当前 main。它们不移动 Base 首次权重公开日，也不构成新家族。 |
| [活动 repo #1](https://github.com/mistralai-sf24/hackathon/pull/1/files) | [同批 merge `d9f22bd6…`](https://github.com/mistralai-sf24/hackathon/commit/d9f22bd6c1d0a99df4077c9ac616ae3d8bb90b6d) 在 03-23 19:04:47Z（北京 03-24）。`mistral/model.py`、`mistral/rope.py`、`one_file_ref.py` 将频率计算改为读 `args.rope_theta`，保默认 `10000.0`。是公告所链程序的版本化旁证，不重计为新机制；README 的示例仍下载 v0.1，不作 v0.2 实验。 |

首批独立准入由主会话校准：保留 Base 权重公开与父谱系修正一个家族；旧 Instruct 发布与社区转存不重计。主张限定为正确的公开训练起点及位置/可见性验收边界，不是可复现预训练过程、32K 质量实测或发明时间。[本日报 §5](../../25/README.md#5-缺口与下一步)给外部档案的定点重开条件。
