# 2023-07-02 北京时间日窗：原始入口与筛选

对应 [2023-07-03 Daily](../../03/README.md)。时窗 `[2023-07-01T16:00:00Z,2023-07-02T16:00:00Z)` 对应纽约 07-01（周六）12:00 至 07-02（周日）12:00 EDT。检查对象是公告/发布事件，不是当前索引更新时间。密码分析、进攻性网络、双用途生物及可助长暴力的研究不在范围内，不记录题名、方法或可操作材料。

## arXiv 周末日界

按 [2023 官方公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L41)，上一常规点是 06-29 周四 20:00 EDT＝北京 06-30 08:00，下一常规点是 07-02 周日 20:00 EDT＝北京 07-03 08:00；2023 的 07-04 延期不改变这个周末边界。

[CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230701160000&to=20230702155959&output=json&filter=statuscode:200)返回 119 条 200 捕获、6 种 digest（42、9、4、13、6、45 条）。取每种一份，涵盖最早/最晚；每份回放均显示 06-28～29 收稿、Fri 30 Jun 公告。解析每个 `<dt>` 的 `itemN` 与首个 `/abs/` 链接：六份各有 475 个唯一 ID，New 1–276、Cross 277–315、Replace 316–475；页上限 2,000，无后页。顺序和 ID 全部与[北京 06-30 的保存原件](../daily-20230701/ARXIV_CS_NEW_20230630010230.html.gz)一致，不将档案字节变更当作内容公告。

| UTC 捕获时刻 | 北京时间 | 原件 |
| --- | --- | --- |
| 07-01 16:17:28 | 07-02 00:17:28 | [早端](https://web.archive.org/web/20230701161728id_/https://arxiv.org/list/cs/new) |
| 07-01 16:47:28 | 07-02 00:47:28 | [第二种 digest](https://web.archive.org/web/20230701164728id_/https://arxiv.org/list/cs/new) |
| 07-01 18:58:43 | 07-02 02:58:43 | [第三种 digest](https://web.archive.org/web/20230701185843id_/https://arxiv.org/list/cs/new) |
| 07-02 04:17:39 | 07-02 12:17:39 | [中段](https://web.archive.org/web/20230702041739id_/https://arxiv.org/list/cs/new) |
| 07-02 05:22:43 | 07-02 13:22:43 | [第五种 digest](https://web.archive.org/web/20230702052243id_/https://arxiv.org/list/cs/new) |
| 07-02 15:50:13 | 07-02 23:50:13 | [晚端](https://web.archive.org/web/20230702155013id_/https://arxiv.org/list/cs/new) |

后界只查版头，不筛别日材料：[北京 07-03 08:19:53 回放](https://web.archive.org/web/20230703001953id_/https://arxiv.org/list/cs/new)仍有相同旧版序列；[09:02:22 回放](https://web.archive.org/web/20230703010222id_/https://arxiv.org/list/cs/new)已显示 Mon 03 Jul、06-29～30 收稿、423 项。它证明 07-03 早晨已换版，不把抓取时间当作换版瞬间。

CS 汇总页核的是 12 类约定主题所在的共同公告批次：模型/训练（CL、LG）、系统（DC、AR、PL、OS、PF）、多模态/机器人（CV、RO）及 Agent/检索（AI、IR、MA）。既无本窗新批，未把旧 475 条整库逐件列入队列；仅用同日主题检索补独立作者发布及误标。无 Catchup。辅助 [arXiv OAI CS 07-02 UTC](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-07-02&until=2023-07-02&set=cs)返回 `noRecordsMatch`，没有下一 token；[DataCite 当窗登记查询](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2023-07-01T16%3A00%3A00Z%20TO%202023-07-02T15%3A59%3A59Z%5D&page%5Bsize%5D=1000)返回 `meta.total=0,totalPages=0,data=[]`。前者不是按北京划分的公告查询，后者不查旧 DOI 版本；均不用来代替实际版头。

## 主题线索与确版排除

补检使用 `July 2, 2023 / 2023-07-02 / 2023年7月2日` 与 LLM、Transformer、diffusion、attention benchmark、推理/训练、检索等组合。下表保留可验证、会改变日界或筛选的具名命中；搜索标签只用于定位原件。

| 材料身份 | 核对结果 |
| --- | --- |
| [Conformer LLMs v1](https://arxiv.org/html/2307.00461v1) | [v1 收稿](https://arxiv.org/abs/2307.00461v1)为 07-02 03:05:41 UTC，已过 EDT 周五截点，最早常规公告北京 07-04 08:00；同一精确 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2307.00461) 的 `arxiv.content/findable`、`registered=2023-07-04T01:59:46.000Z` 给北京 07-04 09:59:46 最晚界。**这只定位 arXiv 事件。** [ResearchGate 作者全文](https://www.researchgate.net/publication/371983870_CONFORMER_LLMS_-CONVOLUTION_AUGMENTED_LARGE_LANGUAGE_MODELS)标识作者 Prateek Verma、上传 Jul 02，正文可见且表 1–4 与 arXiv v1 的核心内容对应；字段没有时区、且命名为上传而非明确公开时间。直接取 HTML 遇 403，文本索引未给更细字段。潜在贡献是适配 causal convolution 给 decoder 增加显式局部混合，不是通用 LLM 规模的收益；§4.1–4.2 的 256 context、约 5.6M 参数和 Text8/Piano 局部比较尚未支持生产、长上下文或计算同预算结论。保留为具名外部日界缺口，等待带时区的作者全文公开原件或当窗历史快照。 |
| [PatternGPT 版本史](https://arxiv.org/abs/2307.00470)与 [MissDiff v1](https://arxiv.org/abs/2307.00467v1) | 搜索把 07-02 收稿当公开日期；两份同一 ID 的 [PatternGPT DOI](https://api.datacite.org/dois/10.48550/arXiv.2307.00470)、[MissDiff DOI](https://api.datacite.org/dois/10.48550/arXiv.2307.00467) 均为 `arxiv.content/findable`，登记分别为 07-04 01:59:59 与 01:59:55 UTC。周日提交与同一日内最晚界共同限定 arXiv 公告北京 07-04；不是本窗候选，不据此评判两篇的科学价值。 |
| [Google on-device diffusion plugins 原帖](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/)；[Optical Transformers v1](https://arxiv.org/abs/2302.10360v1) | 两个搜索结果的 07-02 都是媒体二次报道。Google Blogger 原帖 `published=2023-06-29T12:10:00.004-07:00`＝北京 06-30 03:10:00.004（见[官方 Atom 原件](../daily-20230701/GOOGLE_RESEARCH_ATOM_20230630.xml.gz)）。光学 Transformer 的作者初稿 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.10360) 在 2023-02-22 01:51:45 UTC 已登记，媒体报道无作者确版修订。 |
| [GestureDiffuCLIP v1](https://arxiv.org/abs/2303.14613v1) | 07-02 线索实际是第三方 SIGGRAPH 资料页的维护日志，不是会议出版批次。其 [作者 v1 DOI](https://api.datacite.org/dois/10.48550/arXiv.2303.14613) 在 03-28 01:25:59 UTC 已登记；查[作者项目页](https://github.com/PKU-MoCCA/GestureDiffuCLIP-Page/blob/main/index.html)确认指同家族，不触发全量会议扫描。 |
| [ChatLaw v1](https://arxiv.org/html/2306.16092v1)与[官方公开活动](https://api.github.com/repos/PKU-YuanGroup/ChatLaw/activity?per_page=100) | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.16092)为 `2023-06-29T03:58:47Z`，且 v1 §3 已有法律领域微调和检索，§4 是法律选择题评价。窗内 4 次 push（纽约周六夜至周日早）：`a6796dc`、`69a8121`、`ecbf478`、`206d046`，公开活动时间分别为 07-01 18:07:31、07-02 07:49:25、07:49:55、11:02:45 UTC。第一项 [Gradio diff](https://github.com/PKU-YuanGroup/ChatLaw/commit/a6796dc548851c9711991f60bb972f4b9f6ff6e0)增加对既有本地模型调用的 UI，没有新的检索机制、运行协议判断或评价证据；随后 [差异](https://github.com/PKU-YuanGroup/ChatLaw/compare/a6796dc548851c9711991f60bb972f4b9f6ff6e0...206d04602077a558d13eee4a4f5c958bf34faf25)只有 README/社群材料。论文、产品传播和 UI 事件分开，不把 demo 当重新首发或模型机制增量。 |
| [CAB 精确差异](https://github.com/Shark-NLP/CAB/compare/6aab7f81229c94dfdc869247f9b44bff78edb779...0e496969545d5cb7c76b87de56d9d8b7600d0ba4) | 公开主线补两种 self-attention 的精确密集 IO 路径对照，能检查该 benchmark 的归因是否成立；进入候选。证据、关键适配器异议见 [CAB](EVIDENCE.md#cabflashattention-对照的有限增量)。 |
| [ChatGLM2-6B PR #150](https://github.com/THUDM/ChatGLM2-6B/pull/150) | 真实可见的主线 SSE 响应和终止语义变更，进入候选；合并和提交是同一事件。GitHub 剩余 [ChatGLM.cpp 链接修订](https://github.com/zai-org/ChatGLM2-6B/commit/07a6e4105f0435d2e6e39847eb072ec82f340a82)是 README 链接，不证明另有框架发布。与前窗 HF prefix 修订不是同一 revision。 |

## 到期机构检查定位

- **OpenAI / Anthropic：** 对 [OpenAI RSS](https://openai.com/news/rss.xml) 1481 项按 `pubDate` 转上海时区再选本窗，前后最近日期为 06-29 和 07-06，返回零本窗项；对 [Anthropic 旧站](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)的内嵌 `publishedOn` 核 06-29 00:00 PDT、07-11 00:00 PDT 的两个实体，各为北京日期当日 15:00。这是索引范围检查，不复制跨日候选。
- **Google / Meta：** [Google Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-07-01T16:00:00Z&published-max=2023-07-02T16:00:00Z&max-results=50) 的 `totalResults=0`、无 `entry` 与分页。DeepMind 官方近窗 [RoboCat](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/) 06-20，下一侧 [机构治理](https://deepmind.google/blog/exploring-institutions-for-global-ai-governance/) 07-11。Meta 两份原论文页均是两个 08-06 出版卡（不可能是抓取时点）之后接 06-29、06-27 等卡；第三卡是 [Reasoning over Public and Private Data](https://arxiv.org/abs/2203.11027v1)，[2022-03-22 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2203.11027)排除刷新首公开。06-29 [推荐说明](https://ai.meta.com/blog/how-ai-powers-experiences-facebook-instagram-system-cards/)是产品推荐透明度，非 LLM 训练/推理/Agent 系统增量。
- **Qwen / DeepSeek / Moonshot / MiniMax：** 按日期点检官网/博客与具名原仓，不查全历史。通义 07-04 回放仍是应用壳；DeepSeek 公开仓时间晚于本日，无法确定 07-02 研究入口是否已经启用；Moonshot 站点仓截止时返回 `[]`、平台博客无同期目录；MiniMax 当期只取得公司月份里程碑、无日级技术公告原始入口。四项分别保留明确的历史恢复条件。
- **Z.ai：** 先从官方 Research 回查 [ChatGLM2-6B 主仓确窗提交](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-07-01T16:00:00Z&until=2023-07-02T16:00:00Z&per_page=100) 3 条，已拆分为 1 项实质合并加 1 项文档更新；[VisualGLM-6B](https://api.github.com/repos/zai-org/VisualGLM-6B/commits?since=2023-07-01T16:00:00Z&until=2023-07-02T16:00:00Z&per_page=100)的同窗请求为空，旧 WebGLM 目录入口未恢复（该路径响应 404，不计零命中）。历史论文目录仍有限。
- **Seed / Baidu / MiMo：** Seed 2023 英文原 JSON 重按 07-02 筛选，token 0 及 10 跳转终止，10+1 个实体，Blog 0；同窗正中没有条目，保留历史 total 12/实际 11 的限制。Baidu 千帆原表的 05-16 ERNIE-Lite 初始版和 07-04 Lite-4K 推理版均窗外；[ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-07-01T16:00:00Z&until=2023-07-02T16:00:00Z&per_page=100)及 [release/v1.5](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=release%2Fv1.5&since=2023-07-01T16:00:00Z&until=2023-07-02T16:00:00Z&per_page=100)本日均 `[]`。MiMo [首代仓日期](https://api.github.com/repos/XiaomiMiMo/MiMo)为 2025-04-26，结合小米正式发布回顾才判定 MiMo 研究入口不适用。
- **腾讯混元：** 暂停。未从站点、镜像、归档或其他 API 间接补扫。没有每周源扫描或会议批次触发；CAB 只定点读作者同家族出版原件。

## 独立复核交接

请独立复核者确认：（1）六种 digest 的同窗记录没有变成六个批次，至少独立抽一早一晚及次日后界；（2）核全部两个候选，CAB 查看公开 push、对照表与适配器失配，ChatGLM2 查看合并事件、SSE payload/framing 和归因范围；（3）核全部具名日期保留项 Conformer，加普通日期排除 Google 转载与 PatternGPT/MissDiff 二选一，并以 ChatLaw demo 作为当窗低贡献样本。复核者请说明抽样范围、未核部分及 Books 处置是否成立；没有共享书稿改动可做写后签收。这是交接请求，不是复核结论。
