# 2025-03-31：公开窗口与来源停点

目标是北京时间 2025-03-30 全天，等于 UTC `[2025-03-29T16:00Z, 2025-03-30T16:00Z)`。不使用 Catchup，不借相邻日报的候选或 Weekly 推定本窗结果。

## arXiv 例行公告夹界

- 实取 [CS 前一批原公告](https://web.archive.org/web/20250328095633id_/https://arxiv.org/list/cs/new)：解包 2,334,539 字节，SHA-256 `d765b06c3a1d6cd422f372f542b09acc4fd6631095b5f2db97bdb3ed2051cc4d`；原页标 Friday, 28 March，实际 New 436/Cross 44/Replacement 309。
- 实取 [CS 后一批原公告](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new)：解包 1,994,481 字节，SHA-256 `3e9997890e27a135312ccadfe2c0e2bff526ac730b1e5efea7fa9db9ec85e91a`；前页之后的实际 Monday, 31 March，New 383/Cross 54/Replacement 230。
- [当期版官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)在 `America/New_York` 夏令时下一轮为周日 20:00 EDT，即北京时间周一 03-31 08:00；不是北京时间 03-30 内。上述是真实相邻公告正文，不以快照抓取时间代替公开日，不把提交字段或前后总表分母移入周末。结论限定例行 arXiv 本窗无批次，独立模型卡、项目页、重要发行或撤回线索仍需分别判断。

## 已实读的机构切片

- **OpenAI。** 实解 [官方 RSS](https://openai.com/news/rss.xml) 1,434 项，`pubDate` 换算北京时间，03-28～04-01 只有北京 03-31 筹资公告，03-30 无 RSS 卡；筹资不提供项目方法证据。Research 独立目录仍查当期档。
- **Anthropic。** 实取 [Research 04-01 05:14:04Z](https://web.archive.org/web/20250401051404id_/https://www.anthropic.com/research) 357,459 B，[News 03-31 11:05:44Z](https://web.archive.org/web/20250331110544id_/https://www.anthropic.com/news) 561,691 B，两路实际文章卡中邻近 `publishedOn` 只有 03-27 UTC（其中 21:00 为北京 03-28）。[Engineering 04-07 23:10:33Z](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering) 250,792 B，2025 年可见工程项为 03-20 和 01-06。三路已读实际卡，本窗无其可见材料；不从目录范围推广到机构全部内容。
- **Google。** 实读 [2025-03 月 Blog](https://research.google/blog/2025/03/) 171,396 B，文章日期只有 03-31、03-21、03-20、03-18、03-06、03-04。03-30 无当日月目录卡；DeepMind 历史相邻页和 Publications 仍需分开核，不能用月 Blog 为两路签署全覆盖。
- **Qwen。** 实读 [p2](https://qwenlm.github.io/blog/page/2/)、[p3](https://qwenlm.github.io/blog/page/3/)原卡与日期：Qwen3 04-29 对 QVQ-Max 03-28，所见两页这个日期间隔无本窗卡；不外推其它发布入口。
- **DeepSeek。** 目标日前后的 [官方 API 日志](https://api-docs.deepseek.com/updates/)实读 03-24／05-28。具名站点档请求落在 [03-31 17:36:41Z 的官网快照](https://web.archive.org/web/20250331173641id_/https://www.deepseek.com/)且返回 403（不是研究正文），不重复或绕过。已读日志无本窗增量，官网历史完整性另议。
- **Kimi。** 实读[平台 Blog](https://platform.kimi.com/blog)原卡时间标签，03-03／04-07 夹住本窗，Blog 无 03-30 卡。早期技术家族和具名有实质仓改动另核，不以仓的更新时间当发布。

## 后续源与具名排除

- **OpenAI Research。** 实读 [04-06 19:24:31Z 历史 Research Index](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/) 245,257 B，SHA-256 `4f8735c52cf436c6b1858d061986ab96177a151de6e7df37a9178ffd3686f923`；靠近本窗实卡是 03-25 原生图像／系统说明与 04-02 PaperBench，不用所见精选页证明机构全量。和实际 RSS 切片共同记录停点。
- **Google。** 定点看 [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 143,359 B 的实际 QuestBench（03-28）及 04-01 下一卡；后者只取目录时间，不进入安全实施。Google Research [03-28 Publications 回放](https://web.archive.org/web/20250328094057id_/https://research.google/pubs/)实页 257,092 B，实际条目按年不能给 03-30，限定窄切片只保月 Blog 的夹界；缺目标窗署名或同期官方、能证日级的论文目录。不会用两条目录日补所有 Research 渠道。
- **Meta／FAIR。** 实取[官方 Publications p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9) 274,800 B 和 [Blog p5](https://ai.meta.com/blog/?page=5) 209,733 B，Research 历史主页仅精选。p9 本窗刊卡 [Through-The-Mask](https://ai.meta.com/research/publications/through-the-mask-mask-based-motion-trajectories-for-image-to-video-generation/)明写 03-30，实读全文题摘，与[唯一 arXiv v1](https://arxiv.org/abs/2501.03059v1)一致：两级 mask 轨迹、物体注意力和 SA-V-128 已有，并非新机制或新增评测。其 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2501.03059)登记为 `arxiv.content/findable`，`registered=2025-01-07T03:46:28Z`，至少可证明同核稿早于本窗，非把提交日改成公开日。没有具名重要修订信号，只把它作为已知刊卡的去重排除。仅复核该刊卡及相邻目录，缺 FAIR 完整日级历史，待可定日技术正文或本窗旧档。
- **DeepSeek。** 定点查 [研究与动态](https://www.deepseek.com/news/)及 [V3-0324 正式详文](https://www.deepseek.com/news/v3-0324/)的 03-25 发布，结合已有 API 日志夹界无当日变更；先前官网 403 不重试。若要覆盖 Research 历史片段，须到同期可访问原件或同日实际具名公告，不当无命中。
- **Kimi。** 官方 Blog 与 [Changelog](https://platform.kimi.com/blog/posts/changelog)夹窗；[MoonshotAI 官方组织](https://github.com/MoonshotAI)没有可以圈定这一天的新技术工件，具体早期 Moonlight 不用目录推荐或当前仓修改日重算。没有更具体提交信号不扫全仓；保留 Blog 和已知技术目录范围，出现同窗固定工件才重开。
- **Z.ai。** 实读 [当前 Research](https://www.zhipuai.cn/zh/research)与[官方发布说明](https://docs.z.ai/release-notes/new-released)，其可见卡和发布锚点不能还原 03-30。[GLM-4 官仓更新](https://github.com/zai-org/GLM-4#project-updates)见 04-14 的 GLM-4／GLM-Z1，已知 03-31 AutoGLM 官方日期也不倒填。缺夹窗历史层，只等精确日级机构资料，不把当前目录或无快照算零命中。
- **Seed。** 以 `x-tt-locale: en` 取得 [论文升序 token20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)实数组 15 条，`ArticleMeta.PublishDate` 映射北京日期后 ID 252 为 03-25、204/268 为 04-01。另实读 [技术升序 token0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0) 17 条，ID 2427 03-12 后为 ID 2129/2437 04-14。两路越窗，在已读页面内停止；月份日字段不推发布秒数，未形成为工程工件的具名新线索不扫描全仓。
- **ERNIE。** [技术 Blog](https://ernie.baidu.com/blog/zh/)现卡日期远晚于目标窗；[Baidu 03-16 首代](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)和[04-02 X1 企业 API](https://cloud.baidu.com/news/news_4d0aea72-f27d-4e64-a9e7-89d4123e0118)实际新闻时界隔开 03-30，不把模型发布与 API 分发混计。目标窗旧技术日级目录未恢复，接实际可定日条目或署名原件才重开。
- **MiMo。** [小米开源目录](https://tech.mi.com/opensource)、[第一代官仓](https://github.com/XiaomiMiMo/MiMo)与[Base 资产 API](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)共同限定登记的 MiMo 系列首代晚于本窗（数据字段 `createdAt=04-29T23:41:27Z`，不是公众首发时刻）。不泛化为小米当时没有其他 AI 研究。
- **MiniMax。** 实读[英文 Blog](https://www.minimax.io/blog)、[中文技术入口](https://www.minimaxi.com/blog)（当前跳转 `minimax.cn`，145,137 B）及 [Agent 入口](https://agent.minimax.io/docs/techblog)（当前跳转 `code.minimax.io`，129,504 B）。具名 [MiniMax-01 01-15](https://www.minimax.io/news/minimax-01-series-2)与 [Speech-02 04-02](https://www.minimax.io/news/speech-02-series)为前后原文，不代 03-30 技术档；缺同期历史切片和具名材料，不签无遗漏。
- **表外 LEMMA 具名工件。** [同一官方模型 main 历史](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/commits/main)有窗前实质上传 `fad79ab`（03-14），[PR #1 历史](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/commits/refs%2Fpr%2F1)的 `6d0120b` 为 03-30 02:33:59Z。逐项比[旧 README](https://huggingface.co/panzs19/LEMMA-LLAMA-3-70B/raw/8ff8130e5af16917c17a8d6c0266bcabec9e5b97/README.md)与[新 README](https://huggingface.co/panzs19/LEMMA-LLAMA-3-70B/raw/6d0120be4b0eb3f29c294d4d8904b0737a4b136d/README.md)：增标签和对旧机制、已有 8B 指标的概述，不见能改变模型/系统判断的新技术内容。对应[早先 v1 §§3–5](https://arxiv.org/html/2503.17439v1#S3)本已有改错再继续／重新求解、受限对照和 13.3 的原声明；不把卡把旧 8B 数字加到 70B 模型当新证据。这里只排该公开 PR 的描述增量，不宣称审计全部权重，也不把 Git commit 等同公开时间。

## 日级交接

除按需两条具名去重／文档判断，不开全会议或所有项目历史。本窗尝试直接重放 03-30 中段公告，定位至 12:07:59Z 后一次超时、精确入口返回 503 未得正文；不拿这次失败证明零，也不需要无限请求，因为实际相邻两榜与当期正常排程足以限定例行窗口。需独立核原件、ART/论文两个不同事件、各注册源夹界和精确外部隔离，再决定整日报能否完成。没有发现其它具名普通材料的可执行审阅。
