# 2024-01-29 Daily：01-28 独立来源核查

北京时间 2024-01-28，UTC 01-27 16:00 至 01-28 16:00（右开）。不承接上一份的结论；只复用明确相同的原件并重新检窗。

## arXiv 公告

- 共享 [CDX 当窗检索](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240127160000&to=20240128155959&output=json&filter=statuscode%3A200) 中 [20240128050319](https://web.archive.org/web/20240128050319id_/https://arxiv.org/list/cs/new) digest `7WFG4T2GKSENU4U3MZUFFYOH5EUUW2JR`；实际回放 HTTP 200、解压 1,076,982 bytes、SHA-256 `db1c121a453a448795c905572d65183cad1cdc5e5d70af3899e8b9ab6e2f0c2e`。正文 dateline 指定 `announced Fri, 26 Jan 24`，New/Cross/Replacement 全部同日，页面显示 1–555。
- 早 05:01:08 和窗末 15:02:55 CDX 均记同 URL、digest `JDW4W23Y52T3UVUXI6CV3ZROU66FXPPO`；该 payload 已由此前 [20240126050233](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new) 实取核过，未再次下载。新一批实档 [20240129050229](https://web.archive.org/web/20240129050229id_/https://arxiv.org/list/cs/new) 已核三段 01-29，只作后一边界。CDX 未取项不独立签覆盖。
- 当窗覆盖纽约周六 11:00 至周日 11:00 EST，按[同期排程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，周日 20:00 EST 调度批次在北京时间次日。未见应筛的当日公告新段；不把任何 New、Cross 或 Replacement 的旧条目当本日。
- 续跑再读共享原件：[20240128020041](https://web.archive.org/web/20240128020041id_/https://arxiv.org/list/cs/new) 三段均为 Fri 26 Jan，首尾均 1–555/555；SHA-256 `3a1a6542377f3d0b3cfc582b60f7a487b91dbe61503f66ed74de1bfbf10db762`。[20240129020355](https://web.archive.org/web/20240129020355id_/https://arxiv.org/list/cs/new) 三段均为 Mon 29 Jan，首尾均 1–471/471；SHA-256 `668dd925aff8c6347a26e32c65e6b59e5418b718007bfc5f04ce2e0f07a20c14`。据窗口、原件日期和邻接批次判断；这两个旧/后续宽榜均非 01-28 逐项任务。

## 代表排除

- [Meta-Prompting](https://arxiv.org/abs/2401.12954v1) 在 01-28 被讨论，按身份定点核本机共享的 `20240124-20240124051702.html` [回放](https://web.archive.org/web/20240124051702id_/https://arxiv.org/list/cs/new)有该 ID，公告为 01-24，不是 01-28 原始事件。它也不同于 `2311.11482`，不按标题相似直接合并。
- [Code Llama 70B](https://ai.meta.com/blog/code-llama-large-language-model-coding/) 官方原条目上的增补日期是 Jan 29，不能归到本窗；未在此审阅下一窗候选。
- [DeepSeek-Coder](https://arxiv.org/abs/2401.14196v1)是前窗之外的 01-26 公告；未见 01-28 当日 v1 或重要修订的新原件。

## 机构入口

- SRC-OPENAI：[News RSS](https://openai.com/news/rss.xml)实际逐项解析 1,441 个 pubDate，本窗 0，邻接点 01-25/01-31 08:00Z；社区引用不改变原件日期。
- SRC-ANTHROPIC：[01-28 22:38:18Z 同期 Research 近邻](https://web.archive.org/web/20240128223818/https://www.anthropic.com/research)采用标准回放取得 104,163 解压 bytes，SHA-256 `33f6ff5662282134dab52ff1df3156801853aa004822a75888abb88b8f55cf9e`。可见 Research 部分最新已标 01-14，随后为 2023-12-07。只对该目录的日期排序作本窗覆盖，不纳入旧研究，不假定覆盖 News/政策每条。
- SRC-GOOGLE-AI：读[Research 1 月档](https://research.google/blog/2024/01/)与 [DeepMind 同期 Publications 日期切片](https://deepmind.google/research/publications/page/6/)，分别邻接 Jan 26/Jan 31 与 Jan 26/Feb 1，限定这两个可读日期目录未见 01-28 相关发布。
- SRC-META-AI：[01-29 Research](https://web.archive.org/web/20240129125156/https://ai.meta.com/research/)标准回放 255,737 解压 bytes，SHA-256 `a077486e9e5cf1b668c4806fcacd548c7d942fe13ab4da36c3f2d4b523ea3747`。有 curated publications 精选与研究分类，所见精选皆旧，不是可分页按日清单；只核了精选与 70B release 近邻，不把两者代替全窗口专题目录。
- SRC-QWEN：重新对[01-30 官方 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)的 5 篇应用本窗筛，最新 Jan 25 BJT，无 01-28。
- SRC-DEEPSEEK：[官方 Coder README 时间切片](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?path=README.md&since=2024-01-27T16:00:00Z&until=2024-01-28T15:59:59Z) HTTP 200，一个结果，无后页 Link。[精确提交](https://github.com/deepseek-ai/DeepSeek-Coder/commit/f8487156c9c860e31838cd5a2da5a53116335610)的 commit 字段为 15:16:03Z；实读文件 diff，只有 README 单词拼写更正，未改旁边的兼容性说明，不是新的设计或纠错事件。时间切片不是机构全量发布目录，主站同期技术目录仍未恢复。
- SRC-MOONSHOT：[01-29 Kimi](https://web.archive.org/web/20240129143743/https://kimi.moonshot.cn/)标准回放为 6,745 解压 bytes、SHA-256 `5f55ab7138c40f042ac6254ab061b581ee9f1bab21d18395348c0ff1c3cbc558`，只有前端壳；[现平台 Blog](https://platform.kimi.com/blog)覆盖 2025 开发者发布，不据此称 01-28 为空。
- SRC-TENCENT-HUNYUAN：用户暂停，不访问。
- SRC-ZAI：[Research](https://www.zhipuai.cn/zh/research)未恢复同期条目，官方 [About](https://www.zhipuai.cn/en/about)只证 GLM-4 发布月。定点取得[智谱技术开放日原文](https://www.zhipuai.cn/zh/news/8)，正文明确 2024 年 01-16 北京现场推出 GLM-4。关闭这条首发归窗疑问；不据此关闭其他 01-28 技术发布的覆盖缺口。
- SRC-BYTEDANCE-SEED、SRC-BAIDU-ERNIE、SRC-MINIMAX：01-28 官方域主题查询与现行入口不返回可归窗的历史原件；Seed 页面精选年代更晚、ERNIE 入口是现品牌页、MiniMax 现站最新列表不证 2024 完整。补同期官方目录或原作者资料。
- SRC-XIAOMI-MIMO：[公司阶段报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)对 MiMo 首款公开推理项目明示 2025-04；不因任何 2024 空结果泛化到小米全部研发。

## 续跑停止范围

- 补检限 01-28 BJT 的基础模型、训练/推理、多模态及 Agent 技术公开事件。逐查询读首屏（没有扩展结果页）：用 `January 28, 2024`、`2024-01-28`、`1月28日` 搭配发布/论文/技术报告与未闭合机构名称；补 Meta 的官方 News/AI 域，智谱开放日、MiniMax abab6 与官网/开发者公告，Seed、ERNIE、Moonshot 的原作者入口。日期过滤只负责发现，搜索无命中不证覆盖。用[现 Seed 目录](https://seed.bytedance.com/en/public_papers)、[现 ERNIE 入口](https://ernie.baidu.com/blog/zh/)与[现 MiniMax Blog](https://www.minimax.io/blog)检查入口边界，未取到该日可复查历史清单。
- MiniMax [向联交所提交的公司里程碑原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)仅给 abab6 为 2024 年 1 月。补查的二手精确日期只作寻原件线索；未取得官方同版本部署或原始发布日，不把它列为 01-28 候选。不能用 [abab6.5 4 月公告](https://www.minimax.io/news/abab65-series)替代 abab6。
- 日期与主题限定的会议/评测发布线索补检使用 `January 28 2024 language model release conference` 加 OpenReview、MLSys、MLCommons 域，仅查首屏；命中为其他批次论文，没有触发会议发布、评测改版或需要读取 artifact 的可靠原始线索。没有扩大为这些来源的固定扫描。

作者停点：已完成本窗可执行的定点核查；未取得的原始材料按报告 §5 隔离，未确认候选，不作零遗漏结论。后续由非作者检查入口、日期和代表排除。
