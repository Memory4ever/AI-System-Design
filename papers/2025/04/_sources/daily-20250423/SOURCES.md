# 2025-04-23 Daily：机构原件与停止点

只记录本日重读的原始页面、卡片、字段及定点对象；现行目录只在确实夹住 2025-04-22 的日期切片时使用，不继承其他日报判断。GitHub 窗口均为 `since=2025-04-21T16:00:00Z&until=2025-04-22T15:59:59Z&per_page=15`，仅所列仓库默认分支的历史响应；提交时间不是 tag、发行或所有分支公开时间。

## 实读日段与排除

| 来源 | 实读日段或具名原件 | 停止点与判断 |
| --- | --- | --- |
| OpenAI | [官方 News RSS](https://openai.com/news/rss.xml) 落窗两条：04-22 `06:00Z` [Washington Post](https://openai.com/global-affairs/the-washington-post-partners-with-openai/) 与 `10:00Z` [Speak](https://openai.com/index/speak-connor-zwick/)。原文前者是接入报道、引文和归属链接，未披露新排序或评估；后者论述 Realtime audio 下使用语调、发音和意图做陪练，但未给新语音/个性化设计的对照、接口变更或约束。 | 两条均不进候选。后邻 04-23 `10:00Z` 图像 API 窗外。同一路径 Research Index 的 [04-21 00:57Z](https://web.archive.org/web/20250421005731id_/https://openai.com/research/index/) 和 [04-24 22:54Z](https://web.archive.org/web/20250424225417id_/https://openai.com/research/index/) 两侧实际重放，首屏各 9 个 `time`，顶部均到 04-16，无本窗可见卡；只关此切片。 |
| Anthropic | [04-22 19:30:11Z News 实际重放](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/news) 的[危害框架原件](https://www.anthropic.com/news/our-approach-to-understanding-and-addressing-ai-harms)卡 `publishedOn=2025-04-21T18:46:00Z`，即北京时间 04-22 02:46，不据当前页 Apr 21 门牌排除。读框架维度、量纲与 computer use/拒答例：它汇总危害分层及治理，链接的[层级摘要监测](https://alignment.anthropic.com/2025/summarization-for-monitoring/) 原件已标 2025-02-27；拒答的 45% 也是[旧 3.7 系统卡 §2](https://assets.anthropic.com/m/785e231869ea8b3b/original/claude-3-7-sonnet-system-card.pdf#page=7)的 standard 模式，extended 为 31%。 | 不新增可验证防御机制或新的拒答测量，不采攻击或规避细节。[同刻 Research 实际重放](https://web.archive.org/web/20250422193011id_/https://www.anthropic.com/research) 实际 Publications 的 `Values in the Wild` 卡是 `2025-04-21T11:50Z`，在左界之前；News 上一相关日卡 `2025-04-15T16:35Z`。只判这两张实际列表，不用 `updatedAt` 代替发稿。 |
| Google | [Research Blog 2025 年 4 月](https://research.google/blog/2025/04/) 原始相邻卡 04-21 hybrid magnetism、04-23 Mobility AI；[DeepMind News p7–p8](https://deepmind.google/blog/page/7/) 读至 04-24 [Music AI Sandbox](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/) / 04-17 [Gemini 2.5 Flash](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-flash-preview/)。[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 到 04-08 TxGemma，[p2](https://deepmind.google/research/publications/page/2/) 到 04-26 Generative Ghosts；中间 04-22 [Quilt 卡](https://deepmind.google/research/publications/155313/) 指向作者文章。实读其核心主张：以制度与规范调和持续价值分歧，是社会技术论证，不给模型/运行机制或评价对照，不入。 | 以上三条入口的有界切片，与 [Research Publications 三份实际回放](#google-research-publications-三份实际回放)分开。后者可读真实卡，缺精确公开日期，不作日级零命中。 |
| Meta / FAIR | 同一 Publications filter [p9](https://ai.meta.com/results/?page=9&content_types%5B0%5D=publication) 实读到 04-17 / 04-16，[p8](https://ai.meta.com/results/?page=8&content_types%5B0%5D=publication) 到 04-25 / 04-28，p8 的 Next 明示同 `publication` p9；中间无日级卡。Blog 的 [04-21 18:00Z](https://web.archive.org/web/20250421180044id_/https://ai.meta.com/blog/) 和 [04-25 16:20Z](https://web.archive.org/web/20250425162024id_/https://ai.meta.com/blog/) 实际早晚页只新增窗外 04-23 Litmos；04-17 FAIR 不移日。 [Engineering 按窗](https://engineering.fb.com/wp-json/wp/v2/posts?after=2025-04-21T16:00:00&before=2025-04-22T16:00:00&per_page=20) HTTP 200 `[]`，`X-WP-Total=0`、`X-WP-TotalPages=0`。 | 三个入口实际日段，无本窗可见卡；不据跨筛选器的页面证明无遗漏。 |
| Qwen | [官方 Blog p2](https://qwenlm.github.io/blog/page/2/) 最旧 04-29 Qwen3，[p3](https://qwenlm.github.io/blog/page/3/) 最新 03-28 QVQ-Max；两页相邻、每页 5 张。 | 该官方技术 Blog 日段没有 04-22 卡；不主张所有镜像或仓库无改动。 |
| DeepSeek | [API 更新](https://api-docs.deepseek.com/updates/) 相邻 03-24 V3-0324 / 05-28 R1-0528；精确日段查询 `deepseek-ai/DeepSeek-V3` 与 `deepseek-ai/DeepGEMM` 均 HTTP 200 `[]`。 | 只到此 API 目录及具名默认分支，不从空列表外推全部机构。 |
| Moonshot | [Kimi Platform 发布记录](https://platform.kimi.com/blog/posts/changelog) 原页相邻 04-07 / 05-06；`MoonshotAI/Kimi-VL`、`MoonshotAI/Kimi-k1.5` 当窗精确查均 HTTP 200 `[]`；`kvcache-ai/Mooncake` 1 条。 | [2b4146519b7d](https://github.com/kvcache-ai/Mooncake/commit/2b4146519b7d195b0ec0ca386216698ea1c9b073)，author 与 committer 均 `2025-04-22T10:08:52Z`，先登记为本窗默认分支提交，不当 release。唯一文件 `mooncake-store/src/client.cpp` 的 patch 将已有 TransferEngine 自动设备发现及本地筛选接进 Store 初始化，未开启仍是原默认路径；未实现新传输、KV 放置或访问控制，未见新调度/性能实证。局部配置接线排除；未运行代码。 |
| ByteDance Seed | [官方目录 API](https://seed.bytedance.com/api/get_article_list_v2) 原始响应：`publish_year=2025&order_desc=false&count=20`，论文 `article_type=1` 页 token `0,20,40` 返回 19/15/19，在 40 页读到 04-15 / 04-22 / 04-24；Blog `article_type=2` 页 0 返回 17，04-17 UI-TARS-1.5 / 04-23 ICLR，已夹住。 | 唯一当窗论文卡 [Prompt Depth Anything](https://seed.bytedance.com/en/public_papers/prompting-depth-anything-for-4k-resolution-accurate-metric-depth-estimation) `PublishDate=1745251200000` 是目录标签，正文 v1 属早期；v2 明列后一日官榜，详见 DISCOVERY。Seed-Thinking 的 04-22 arXiv New 同族已有窗外官方原件。无把 API 日期标签当当日确切时刻。 |
| Xiaomi MiMo | [小米官方开源纪事](https://tech.mi.com/opensource) 指明 MiMo 为首个推理大模型、标 2025 年 4 月；官方发布账户 [MiMo-7B-Base 原始记录](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base) 的 `createdAt=2025-04-29T23:41:27Z` 即北京时间 04-30。 | 只关 MiMo 当日新材料入口的早期可核边界，不拿 registry 时间排除更早私稿或小米其他研究。 |

## Google Research Publications 三份实际回放

同一 `/pubs/` 精确路径，CDX 延至 04-27 定位三份，再用已保存的实际重放核 DOM。`#filter-results.mock-results` 每份有 86 个空 `li`、无结果链接；它并不是整页。三页真实列表均来自 `[data-hot-swap="pub-list"] .row-card`，每份 15 张、有 15 个不同的详情 URL：

| 实际重放（UTC） | 真实卡 | 与 04-20 左档同 URL |
| --- | --- | --- |
| [04-20 19:09:01Z](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/) | 15 | 左档 |
| [04-25 21:46:20Z](https://web.archive.org/web/20250425214620id_/https://research.google/pubs/) | 15 | 2 |
| [04-27 07:54:46Z](https://web.archive.org/web/20250427075446id_/https://research.google/pubs/) | 15 | 2 |

两份后档彼此重合 4 个 URL，不能以一张首页替代间隙内的目录变化。卡的年/会议信息不提供首次加入或公开的北京日期；快照只证该时点可见。按[独立回执](INDEPENDENT.md#补筛六项正式回读及日级覆盖纠正)，定点 [BRIDGE v1](https://arxiv.org/abs/2502.00330v1) 已于 2 月公开，[InstructPipe v3](https://arxiv.org/abs/2312.09672v3) 和 [04-18 Google 官文](https://research.google/blog/instructpipe-generating-visual-blocks-pipelines-with-human-instructions-and-llms/)也早于本窗，YETI 和 Ads moderation 有旧稿。其余按既定主题边界停，不由这三页加入当窗候选。

**终态外部保留：** 现缺能把具名正式原件定位到北京时间 04-22 的真实目录日期卡或原发布证据。只有出现这种证据才定点重开对应家族；三份首页不用于正面证据、Books 或零命中/无遗漏断言。

## 历史入口的可核范围及留项

- Z.ai：旧 [Research](https://www.zhipuai.cn/zh/research) 当前不提供可定日旧目录；04-20～04-24 精确路径 CDX 是 HTTP 200 `[]`，Availability 最近是 2026-06-28，不采；[GLM-4](https://github.com/zai-org/GLM-4) 精确日段默认分支为 HTTP 200 `[]`。需 04-22 可定日旧目录或具名同窗官方正文；不报零研究件。
- Baidu：原 [技术 Blog](https://ernie.baidu.com/blog/zh/) 近窗可读旧页主要是 *之后* 的历史；04-20～04-24 精确 CDX HTTP 200 `[]`，Availability 2025-06-30，不能补空。`PaddlePaddle/ERNIE` 精确日段默认分支 HTTP 200 `[]`，官方云披露 [03-16](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4) / [04-25](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda) 仅定点邻界，不构成整个技术博客覆盖。重开须可读旧目录或具名正式原件。
- MiniMax：[EN Blog](https://www.minimax.io/blog) / [CN Blog](https://www.minimaxi.com/blog) 两条精确路径 04-20～04-24 CDX 均 HTTP 200 `[]`；最近快照分别是 2026-06-01 / 06-03，不用作 2025 年日级证据。[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01) 精确日段默认分支 HTTP 200 `[]`。[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 当前重定向 MiniMax Code Research，实际日段 2026-09 至 11；旧路径 04-21～26 CDX 同为空。需历史日期卡或具名原件，不用当前版倒推。
- Tencent Hunyuan：按用户要求持续不访问、不替代。
