# 2025-04-17 Daily：作者来源停止点

窗为 UTC `[2025-04-15T16:00:00Z, 2025-04-16T16:00:00Z)`；只记实取、实读、已知限制和下一步，不代非作者验收。

## 已取的近窗原件

- **OpenAI。** 官 [RSS](https://openai.com/news/rss.xml) 1,435 条，窗内三条同组（Introducing o3/o4-mini、Thinking with images、System Card）同标 `2025-04-16T10:00:00Z`。但同期 [社区首帖 JSON](https://community.openai.com/t/1230164.json) 的 staff `VeitB` 第 1 帖创建 `14:27:42.663Z`、后改 `17:33:03.504Z`，现存首帖是预告/直播链接，不承载这三件正文；前两帖未见文章链接，后续帖子至 17:13Z/17:17Z 才给出这些链接。按同一工件分别核时：[OpenAI 官方视频](https://www.youtube.com/watch?v=sq8GBPUb3rk)实际 `startTimestamp=2025-04-16T16:50:16+00:00`、`publishDate=2025-04-16T10:33:32-07:00`，直播实际在北京 04-17。CDX 04-15～04-17 只定位后，实取 [17:08:40Z 产品页](https://web.archive.org/web/20250416170840id_/https://openai.com/index/introducing-o3-and-o4-mini/)、[17:36:01Z 图像推理页](https://web.archive.org/web/20250416173601id_/https://openai.com/index/thinking-with-images/)、[次日 04:52:21Z system card 页](https://web.archive.org/web/20250417045221id_/https://openai.com/index/o3-o4-mini-system-card/)，均有各自检查的实际标题。它们只证明窗后可见，不证明从未提前上网；RSS 不能单独证明公开部署、也不可被直播钟点直接替换为正文首发。当前不纳三篇技术正文或启动下日报；若要确认原文在窗，须早于右界的实际正文回放或同工件具名同期链接/时标。窗内仅直播预告，按贡献排除。Codex CLI 如有独立更早载体须按具体产物单独定点，不能用正文的 RSS 时间代替。
- **Anthropic。** 精确 Research 路径的 CDX 04-10～04-21 定位后，实取 [04-12T07:34:55Z](https://web.archive.org/web/20250412073455id_/https://www.anthropic.com/research) 与 [04-19T01:10:54Z](https://web.archive.org/web/20250419011054id_/https://www.anthropic.com/research)，均为 Research 页，未出现本窗论文卡，不能据两份快照给全历史零推断。另实取 [News 04-20T00:28:20Z](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news) 的实际 `posts`；同一 `slug=research` 卡的 `publishedOn=2025-04-15T16:35:00.000Z`，即北京 04-16 00:35。 [官文](https://www.anthropic.com/news/research)披露多轮搜索及 web/Workspace、引用、企业管理员启用和可选文档索引，未给检索计划、索引/权限传播实现或同等预算评价，按贡献排除，不用供应商概括证明生产安全或新算法。只核 News/Research 切片和该工件。
- **Google。** [Research 04 月 Blog](https://research.google/blog/2025/04/)实读 04-08 地理推理与 04-17 单细胞之间的目录空档；[DeepMind Pubs p3](https://deepmind.google/research/publications/page/3/)相邻为 04-08 TxGemma（AI for Science，不纳入）与 04-22 社会技术 quilt。同期 [Google 产品原文](https://blog.google/products-and-platforms/products/gemini/video-generation/) JSON-LD `datePublished=2025-04-15T17:00:00+00:00`（北京 04-16 01:00），披露既有 Veo 2 接入 Gemini Advanced/Whisk、720p 八秒及后续分阶段放量；没有模型训练/生成机制的当期变化，按贡献排除。Research Publications 是下面单独核验的目录，不继承其他入口的日期或处置。
- **Google Research Publications 实档。** 当窗 `/pubs/` 精确 CDX 的已存响应为 `[]`，仅说明未定位窗内快照。实取[04-20 19:09:01Z 回放](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/)（266,532 B），对照已存[04-02 16:52:04Z 原样回放](https://web.archive.org/web/20250402165204id_/https://research.google/pubs/)（249,835 B）：两页的 `[data-hot-swap="pub-list"] .row-card` 各 15 张真实卡、15 个详情 URL，彼此重合 3 个。每页另有 `#filter-results.mock-results` 的 86 个无链接空 `li`，不是整页。04-02 已可见 InstructPipe；04-20 卡新增出现在该比较切片中，不等于在北京时间 04-16 首次公开。卡片主要给年/会议信息，两次首页又非同一列表，不能夹定逐卡公开日。只在取得本窗可定日的真实目录卡或具名正式原件时定点重开；不作当窗零命中或无遗漏断言。
- **Meta。** [FAIR Publication p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)实读 04-14 Autoregressive Distillation、04-16 Locate 3D 列表卡及三个 04-17 卡；[工程官方 API](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-04-15T00:00:00Z&before=2025-04-18T00:00:00Z&per_page=15&_fields=id,date,date_gmt,link,title)实际 200 空 JSON，仅限该路。Locate 3D [详情](https://ai.meta.com/research/publications/locate-3d-real-world-object-localization-via-self-supervised-learning-in-3d/)与 [FAIR 成组发布](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)均显示 04-17，[arXiv](https://arxiv.org/abs/2504.14151)最早提交 04-19。列表卡与详情标签不一，不采用 04-16 标签认证本窗公开；只在取得实际当期正文与可核时标后重新判日期。另 #254 已有 [Meta 2024-12-12 同题正文入口](https://ai.meta.com/research/publications/zero-shot-whole-body-humanoid-control-via-behavioral-foundation-models/)及成组官发，不按 arXiv 重新首发；#356 早版身份另定点比较，不放在此停止点冒称处理。
- **Qwen。** 实读 [p2](https://qwenlm.github.io/blog/page/2/) 的 Qwen3 04-29 与 [p3](https://qwenlm.github.io/blog/page/3/) 的 QVQ-Max 03-28 相邻；仅该 Blog 切片无当窗卡，不推通全机构或官仓。
- **Seed。** 实取 [官网目录接口](https://seed.bytedance.com/api/get_article_list_v2)以官网 `x-tt-locale: US`、`publish_year=2025&order_desc=false&count=20`。论文 `article_type=1` 页 0/20/40 有 19/15/19，近邻为 04-14 VAPO、04-15 Seedream 3.0 论文目录（代码字段 `PublishDate=1744646400000` 为北京日期零点标记，`ArticleID=209` 的唯一正文链接是 arXiv 2504.11346）、04-22 Prompting Depth Anything。研究博客 `article_type=2` 页 0/20 有 17/19，实际近邻为 04-14 Seed-Thinking/Multi-SWE、04-16 [Seedream 技术发布](https://seed.bytedance.com/en/blog/seedream-3-0-text-to-image-model-technical-report-released)、04-17 UI-TARS-1.5；产品官网亦列 04-16。论文目录 04-15 不是已恢复的另一份早期正文，原榜确认 v1 04-16；只收一次家族，目录/官网不声称精确可用钟点，不把 04-17 UI-TARS-1.5 倒填。

## 已取局部及历史限制

- **DeepSeek。** [API 官方更新](https://api-docs.deepseek.com/updates/)实读 03-24 V3-0324 与 05-28 DeepSeek-R1-0528 的相邻条目。已核该日志，DeepSeek-V3/DeepGEMM 仓历史受限（见下），不推 API 日志覆盖整个机构。
- **Moonshot。** [Kimi 官方平台日志](https://platform.kimi.com/blog/posts/changelog)实读 04-07 和 05-06 相邻条目。平台边界已核，Mooncake、Kimi K1.5/Kimi-VL 具名仓历史受限，不把平台日志作整个机构空结论。
- **Z.ai。** [旧 Research](https://www.zhipuai.cn/zh/research)实际到当前 Z.ai “研究”；能定位 Z1 产品卡，未有早 2025 日级目录。[作者 GLM-4 README](https://github.com/zai-org/GLM-4)明确 GLM-4/Z1-0414 系列写 04-14，而非据型号猜日期；[当前发布说明](https://docs.z.ai/release-notes/new-released)不覆盖目标日，旧 Research CDX 及原仓分别拿不到近窗目录与结果，只待当期真实条目或具名原件。
- **ERNIE。** [原技术入口](https://ernie.baidu.com/blog/zh/)实取当前导航，百度云有 [4.5/X1](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4) `2025-03-16 09:32:04` 和 [4.5/X1 Turbo](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda) `2025-04-25 18:02:01` 两篇实际官文，均窗外；旧技术目录 CDX 未定位，具名原仓限流，不据相邻新闻称全渠道无遗漏。
- **MiMo。** 小米 [Q1 业绩原件 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)只说首款开源推理模型于 4 月推出；[发布者模型库](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)实见 `createdAt=2025-04-29T23:41:27.000Z`，不等可下载时间。仅限 MiMo 线，无当窗工件信号；不据这两点穷尽其它小米研究。
- **MiniMax。** [英文 Blog](https://www.minimax.io/blog)和[中文 Blog](https://www.minimax.cn/blog)实取当前视图，[Agent 技术旧路径](https://agent.minimax.io/docs/techblog)返回当前产品页，旧路径 CDX 未定位当期目录；[Speech-02](https://www.minimax.io/news/speech-02-series)官文日期 04-02，不补成当日。MiniMax-01 具名仓受限，只待原技术目录历史条目或具名原件。
- **混元。** 用户暂停，不读取、不以其它入口替代。

## 具名软件产物与访问停止点

- OpenAI [官方 npm 包记录](https://registry.npmjs.org/@openai%2fcodex)的 `time.created=2025-04-16T17:04:25.106Z`，首个可见版本 `0.1.4160940` 为 `17:04:25.456Z`，均在北京 04-17；只确认为 npm 产物发布，不代其它工件，也不生成下日。上文三篇 OpenAI 技术文的早公开仍不能由此倒推。
- 对 `deepseek-ai/DeepSeek-V3`、`deepseek-ai/DeepGEMM`、`MoonshotAI/Kimi-k1.5`、`MoonshotAI/Kimi-VL`、`kvcache-ai/Mooncake`、`zai-org/GLM-4`、`PaddlePaddle/ERNIE`、`MiniMax-AI/MiniMax-01` 只作一次具名 `/repos/<owner>/<repo>/commits` `(since=2025-04-15T16:00:00Z, until=2025-04-16T15:59:59Z, per_page=15)` 请求；全为 HTTP 403 API rate limit，不是空提交列表。未换入口规避或重试，不作代码事件或不变断言。待某个具体仓的原始发布/合并时标及 patch，或原入口获准恢复，仅重开该仓本窗查询。
- 智谱旧 Research、ERNIE 中文技术博客、MiniMax Agent 技术旧路径的 CDX 查询均为 04-14～04-19 精确路径，真实 HTTP 200 空数组。它们只是历史定位失败，不支持零命中。

## OpenAI 三工件单独保留

三条只共享一个发布族，不将正文、预告、直播和分发记录当作同一公开事件；以下各自不入确定候选、不移日期或改其它日报。统一的 RSS `04-16T10:00Z` 与实取的后侧公开锚不能界定各文首次可读时刻，也不能互证。

| 精确工件 | 已实取同文最早回放（UTC） | 唯一续查 |
| --- | --- | --- |
| `introducing-o3-and-o4-mini` | 04-16 17:08:40 | 只接受出现在 16:00Z 右界前的该产品介绍正文或同期具名链接/公开时标；预告标题不是正文 |
| `thinking-with-images` | 04-16 17:36:01 | 只接受同一图像推理技术文的在窗公开原件；不借产品文或事后链接倒推 |
| `o3-o4-mini-system-card` | 04-17 04:52:21 | 只接受同版系统卡的在窗可读原件或同期公开时标；PDF 上日期/版本写法不当实际时钟 |
