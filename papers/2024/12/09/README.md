# Daily Research — 2024-12-09

**规范：** V3
**窗口：** 2024-12-08 ～ 2024-12-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:28:37+08:00

## 1. 结论

在当窗可核的来源中，没有新的研究事件达到候选门槛：0 个候选、0 个待证据审阅家族、Books 无改动。Seed 的一条当日目录记录是 MaskBit，但它所介绍的两项机制已见于 9 月作者稿，不能按目录日期重新记为首发。arXiv 的美东周日晚公告落在北京时间 12 月 9 日，OpenAI 的 Sora 系统卡和发布也均在下一日。未能恢复的历史目录、出版日期缺口与授权暂停不计作零命中。[原始发现与定点核验](../_sources/daily-20241209/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml) 跨窗；[Sora System Card](https://openai.com/index/sora-system-card/) 与 [Sora is here](https://openai.com/index/sora-is-here/) 的 RSS `pubDate` 分别折算为北京时间 12-09 08:00、18:00。 | 已检查 | 本窗未见新的研究条目；卡与发布不互代。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [12-04 News 原页回放](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news)、[12-11 回放](https://web.archive.org/web/20241211222232id_/https://www.anthropic.com/news) 夹住窗口；两份的最新可见发布均为 Trainium2/蒸馏公告，内嵌日期 12-03 19:40Z。 | 已检查 | 是当期官方 News 可见的模型、Agent、可靠性切片，快照日期不是发布日期。 |
| SRC-GOOGLE-AI | [Google Research 2024 年档](https://research.google/blog/2024/)由 12-06 speculative decoding 回顾到 12-09 量子纠错；[DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)由 12-06 搜索论文到 12-10 两篇；并在 [Google Research Publications](https://research.google/pubs/) 及两官方域名定日补检主线。 | 已检查 | 量子纠错不是本任务的大模型算子或运行时研究；未扩大到科学应用。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与[官方检索第 11 页](https://ai.meta.com/global_search/?page=11) 的可见日期从 12-12 至 11-20，12-09 临界卡 [Discrete flow matching](https://ai.meta.com/research/publications/discrete-flow-matching/) 对应已有 [7 月 arXiv v1](https://arxiv.org/abs/2407.15595v1)；近窗目录非首发。 | 已检查 | 不把 FAIR 的刊载日期挪成论文归属；不主张全机构档案穷尽。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 的 11-28 QwQ Preview 与 12-25 QVQ 同用 +0800，之间无条目。 | 已检查 | 官方 RSS 及模型发布切片。 |
| SRC-DEEPSEEK | [API Changelog](https://api-docs.deepseek.com/updates/) 的 V2.5 行 09-05→12-10 跨窗，近邻另见 [11-20 R1-Lite](https://api-docs.deepseek.com/news/news1120/) 和 [12-10 V2.5-1210](https://www.deepseek.com/news/v2-5-final/)。 | 已检查 | 没有可归到 12-08 的该主题官方发布记录。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)、[官方变更记录](https://platform.kimi.com/blog/posts/changelog) 从 2024-12-02 跨到 2025-01-13；[官方项目](https://github.com/MoonshotAI)及官方域名对本日长上下文、Agent 定点补检。 | 已检查 | 可读历史变更日志之外的旧站发布不作穷尽承诺。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停整源及不可分材料，未访问。 | 受阻 | 需要恢复授权；不从替代路径补查。 |
| SRC-ZAI | 首查[研究目录](https://www.zhipuai.cn/zh/research)，再核[技术公告](https://www.zhipuai.cn/en/news?tab=2)的 11-28→12-30 可见条目、[发布说明](https://docs.z.ai/release-notes/new-released)与 [zai-org](https://github.com/zai-org)；定日查 GLM 架构、训练、推理和 Agent。 | 受阻 | 现有目录和零散历史公告不够界定本窗研究/平台发布；见 §5。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)的[英文论文 API 第 0 页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 19 项，12-19→12-08（MaskBit）→12-03；[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 12-12→10-11；另核作者仓和 [Seed 官方项目目录](https://github.com/ByteDance-Seed)。 | 已检查 | 1 条当日索引，0 个候选；中文 API 分页空响应不作零命中。TMLR 日期另列。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[官方工程仓](https://github.com/PaddlePaddle/ERNIE)、[千帆历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年12月)和百度官方域名定日补检，千帆 12-05→12-09 越窗。 | 已检查 | 12-09 是批量预测/数据管理 SDK 接口更新，不计 12-08；结论限所见档案。 |
| SRC-XIAOMI-MIMO | [MiMo Research](https://mimo.xiaomi.com/)和[小米官方中期报告第 11 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)指向 2025-04 首个 MiMo 开源推理模型。 | 不适用 | 只判断注册的 MiMo 源，不外推到小米其他团队。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)与[官方项目](https://github.com/MiniMax-AI)定点查本日长上下文、多模态、架构、训练与 Agent；可恢复的 [2024-08 展示](https://www.minimax.io/news/3-billion-interactions) 和 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 不能补全中间窗口。 | 受阻 | 未恢复连续跨窗的 2024-12 官方原始档案；见 §5。 |
| SRC-ARXIV | [历史公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 与 [2024 假日公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)：北京时间本日对应美东 12-07 11:00 到 12-08 11:00 前，无公告；下一通常批次为美东 12-08 20:00，即北京时间 12-09 09:00。 | 已检查 | 覆盖正常 New、Cross、Replacement 等；不把提交日期或次日榜计入。 |
| SRC-OPENREVIEW | 仅针对 MaskBit：原刊封面只标 `12/2024`；[标题定点 API](https://api2.openreview.net/notes/search?term=MaskBit%3A%20Embedding-free%20Image%20Generation%20via%20Bit%20Tokens&content=title&limit=5)找到同稿，投稿已在 9 月公开，平台标为接收是北京 12-11；精确 camera-ready 的 edits API 为 403。未扫会议批次。 | 受阻 | 投稿公开、标为接收与精确修订公开是不同事件；camera-ready 日期仍未定，指定暂停材料完全未查。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有当窗候选。Seed 对 [MaskBit](https://seed.bytedance.com/en/public_papers/maskbit-embedding-free-image-generation-via-bit-tokens) 的目录记录明确到 12-08，但 [9 月作者稿](https://arxiv.org/html/2409.16211v1#S3)已有经改造的 VQGAN 与直接消费、预测 bit token 的生成器，主实验也是同一 ImageNet 256×256 类条件协议。这个判断只回答“12-08 的目录条目有没有新设计”，不代替对原论文或较晚版本的审阅。[arXiv v2](https://arxiv.org/html/2409.16211v2) 确有附录证据增加，但其**提交**已是北京时间次日，不能按 arXiv 页面的 UTC `8 Dec` 填入当窗。Books 保持原样。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 智谱与 MiniMax：现有公告、项目及产品档只给出零散历史边界。取得分别覆盖 12-08 的当期官方公告目录、可信的官方页历史回放，或有日期的具名相关发布原件后，定点重开对应来源。
- MaskBit 的 [TMLR camera-ready 原刊](https://openreview.net/pdf/f36b4b93069cba701ea3db4717486eb2861eec2e.pdf#page=1)仅给出月份，Seed 的目录记录不能证明带有新增对照的正式稿当日公开。需要同一稿件版本的 OpenReview 出版/修订公开记录、正式刊行日或有日期的作者发布，再定点核新增 tokenizer 跨数据重建与近邻结果；不将 12-08 计为候选。
- 腾讯混元整源、不可分材料及用户指定 OpenReview 记录仍暂停。仅获恢复授权后定点重开；本次未用替代渠道。

窗外线索：Sora 卡、发布和 12-09 北京时间 arXiv 公告批交给覆盖 12-09 的日报；MaskBit arXiv v2 已在[北京 12-10 的原榜](https://web.archive.org/web/20241210035622id_/https://arxiv.org/list/cs/new) Replacement #1059 确认，修订交实际窗口，不挪动 9 月同核心稿件。上述不阻塞本窗。

## 6. 复核

复核者：主协调复核（非本日报作者）。

结论：通过

复查固定 14 源的边界、按需单项及北京时间周末的官方公告规则。抽查 Seed 同一原稿、Meta 目录重挂、Google 量子与旧解码回顾、厂商产品公告，未见应计本窗的技术增量。回开 MaskBit 正式出版元数据和下一原榜：核分 9 月稿、旧目录挂载、12 月 10 日 arXiv 修订公告和 TMLR 接收字段；后者不代替 camera-ready 的精确修改公开。确认零候选仅针对已核范围，Books 无改动。V3、相对链接及空白检查通过。
