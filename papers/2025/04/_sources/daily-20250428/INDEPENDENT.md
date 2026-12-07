# 2025-04-28 首批独立准入

复核者：Codex（本日非作者）。仅核 [04-28 发现记录](DISCOVERY.md)的 Kimi-Audio Base、周日 arXiv 边界和两条代表排除。唯一窗口为北京时间 2025-04-27（UTC `[2025-04-26T16:00:00Z, 2025-04-27T16:00:00Z)`）。不是正式证据、Books 或日级验收。

## Kimi-Audio-7B Base：一个独立发布事件

**准入通过，2+2+1=5（标准）。** [Moonshot 04-27 固定合并版 README](https://github.com/MoonshotAI/Kimi-Audio/blob/8d79a4e48c6053651ff5933f2a12e72e07745319/README.md#-news)的当日新闻明确发布 `Kimi-Audio-7B` 预训练权重并链接 Base 仓；同页另列较早的 `Kimi-Audio-7B-Instruct`、推理代码、评估工具与报告。主张限于发布可检查的预训练 checkpoint，使后续适配或独立比较不必从 Instruct 成品开始。不是新架构、论文首发或重要修订，不解决旧报告的日期争议，不倒填后来的微调制品。同一家族只记本窗这一件发布。

实际复算 [固定 HF commit 列表](https://huggingface.co/api/models/moonshotai/Kimi-Audio-7B/commits/6dde5f007a0c606e0fb7c7336262ee7b323676c7)及三份本机原始树；提交时刻是版本证据，不是已知的可下载时刻：

| 固定 Base 树 | 提交 UTC / 北京时间 | 独立复算 |
| --- | --- | --- |
| [`be3c6f9`](https://huggingface.co/api/models/moonshotai/Kimi-Audio-7B/tree/be3c6f9d2c8c880aee7ea812e5ca425b4237f462?recursive=true) | 04-25 12:22:41Z / 04-25 20:22:41 | 2 条，仅 `.gitattributes` 与 README，无 index 或权重 shard。 |
| [`880ac96`](https://huggingface.co/api/models/moonshotai/Kimi-Audio-7B/tree/880ac960438820cc894415a053965b1fae170674?recursive=true) | 04-27 06:19:13Z / 04-27 14:19:13 | 28 条；[实际 index](https://huggingface.co/moonshotai/Kimi-Audio-7B/resolve/880ac960438820cc894415a053965b1fae170674/model.safetensors.index.json)已列 453 个张量键、36 个不同 shard 名，但该树一个都没有。 |
| [`491aabd`](https://huggingface.co/api/models/moonshotai/Kimi-Audio-7B/tree/491aabd05d3ac66cb2bc561d2217b77314bf8461?recursive=true) | 04-27 06:34:52Z / 04-27 14:34:52 | 67 条；[实际 index](https://huggingface.co/moonshotai/Kimi-Audio-7B/resolve/491aabd05d3ac66cb2bc561d2217b77314bf8461/model.safetensors.index.json)不变，36 个引用路径全部存在。 |

**作者需同步计数：** `491aabd` 有 `model-1-of-35.safetensors` 到 `model-35-of-35.safetensors` 的 35 份，另有同一 index 真实引用的 `model-36-of-36.safetensors`；三个音频子模块权重另计，不是第 37–39 个主模型 shard。两个固定 index 均为 34,738 B，SHA-256 `d570eb4b9c29e3b5791b026e4798448ded0ddbdafab7f746dd326a895ba02c3a`。这个命名差异不改变准入；验证的是索引引用与发布树路径相合，不证明权重内容、可运行性、效果或训练可复现性。未下载大权重或运行模型。

## arXiv 与两条代表排除

- **arXiv 公告边界。** 独立解析本机 `aisd-0428-arxiv-sun-late.html` 对应的[原榜捕获](https://web.archive.org/web/20250427153250id_/https://arxiv.org/list/cs/new)（UTC 04-27 15:32:50，北京 23:32:50）。1,974,468 B，SHA-256 `b5a61c4f2ed1fada72908c3807926c54949a7d1bbb25fdf2aa9c6dd150d32c8e`；原题为 Friday, 25 April 2025，分组 377 New、42 Cross、244 Replacement，`dt a[title=Abstract]` 共 663，按原序 URL 以 LF 拼接、无尾 LF 的 SHA-256 为 `2f573c1835d0d528f785dfa060b11c4db0fa7e76039b2d09c615c791ae38c0ad`。[当时公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的 Sunday 20:00 EDT 换算为北京 04-28 08:00；[Monday 原档](https://web.archive.org/web/20250428050542id_/https://arxiv.org/list/cs/new)实际为 357/39/252，共 648，序列已换。本窗无例行公告，不逐件重筛窗外两榜，不以提交时间代公告。
- **MiniMax MCP `bb7a79c`：窗外。** [精确 commit 页面](https://github.com/MiniMax-AI/MiniMax-MCP/commit/bb7a79cd77f25085fb77722e67d3e6a7825760f4)的嵌入字段 `authoredDate=2025-04-28T14:32:21.000+08:00`、`committedDate=2025-04-28T14:33:41.000+08:00`；[patch](https://github.com/MiniMax-AI/MiniMax-MCP/commit/bb7a79cd77f25085fb77722e67d3e6a7825760f4.patch)的 Date 确认作者时标，主题确为支持异步视频生成。两时标均不在本窗，也不替代独立的发布时标。这条具名日期待办可收口，不表示 MiniMax 历史研究目录已恢复。
- **DeepMind Generative Ghosts：旧同核心。** [Publications p2 卡](https://deepmind.google/research/publications/page/2/)实标 26 April 2025；[详情](https://deepmind.google/research/publications/65827/)也标 April 26，列 ACM CHI 2025、同两作者，并将正文直接指向 arXiv `2402.01662`。[v4 题摘与版本史](https://arxiv.org/abs/2402.01662v4)对应同一 AI afterlives 的设计空间、伦理/实际风险和研究议程；v1 提交于 2024-01-14 UTC，v4 于 2024-12-12 UTC，未发现本窗新版本。排除依据是同核心重列且无具名新差额，不靠假定官网卡片时区；不评作新记忆机制或新版正文。

以上只签 **1 项首批准入、2 条代表排除及一个 arXiv 窗边界**。不重试 OpenReview 验证、不访问混元、不用 Catchup。作者正式证据、Books 与整日后续另签；本次未改主稿、作者发现稿、Books、State 或 Git 索引。

## 正式证据与 Books 复核

复核者：Codex（本日非作者）。实际读回 [04-28 日报 §3/4](../../28/README.md#3-候选与判断)与[作者修订后的原件记录](DISCOVERY.md#kimi-audio-7b-base-的具名制品)。本窗唯一候选 Kimi-Audio-7B Base 的 **标准证据与「仅报告」处置通过**。复算固定 index SHA-256 为 `d570eb4b9c29e3b5791b026e4798448ded0ddbdafab7f746dd326a895ba02c3a`，453 个张量键去重得 36 个路径；初始／中间／发布树分别匹配 0／0／36 个。实际稿已写明 35 个 `of-35` 加索引引用的 `model-36-of-36`，不把另列音频模块混进去。[固定发布声明](https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/8d79a4e48c6053651ff5933f2a12e72e07745319/README.md)支持 04-27 同家族的新 Base 工件，并不重定旧报告或 Instruct。未下载分片复算内容、验证可加载性、复现实验或性能。实际比对 Ch35 `TRAIN-CHECKPOINT` 的[三类资产区分](../../../../../books/part-04-training-system/35-checkpoint.md#L40)与[Deployment Artifact 交接契约](../../../../../books/part-04-training-system/35-checkpoint.md#L624)：固定权重及配置身份是必要条件，但精确恢复还需 optimizer、数据游标、RNG 等；完成部署交接还需另验消费端与输出。此事件仅给出固定版本的工件证据，不新增长期机制，无 Books 待写。

## DAY 通过

复核者：Codex（本日非作者）。

结论：通过（仅北京时间 2025-04-27 的已约定范围及下列保留项）。

- **已核边界。** 复用本回执已有的原榜序列、MiniMax 双时标和 DeepMind 旧同核心比较，实际稿已反映三项。另核 [ACM 出版元数据](https://api.crossref.org/works/10.1145/3706598.3713758)为 04-25，与 DeepMind 卡片的 04-26 各保留原口径；不影响 2024 年同核心去重。不展开周五 663 个条目或周一 648 个条目。实际 [ICLR 会程](https://iclr.cc/virtual/2025/calendar)的 SUN 27 APR 包含 [Foundation Models in the Wild](https://iclr.cc/virtual/2025/workshop/23989)，活动页与日程不是实际首公开目录；未访问或重试 OpenReview 验证。
- **实际来源抽检。** [OpenAI RSS](https://openai.com/news/rss.xml)重算 1,435 项，北京 04-24 08:00 至 04-30 02:00 两条夹过本窗，Research 回放首部是旧 o3/o4-mini。Anthropic 三个实际回放最高 `publishedOn` 分别为 Research 04-24、News 04-23、Engineering 04-18，限可见切片。Qwen 档案的 QVQ-Max／Qwen3 夹窗及 Qwen3 `2025-04-29T04:00:00+08:00` 时标、DeepSeek API 的 03-25／05-28 夹窗、Moonshot 平台 Blog 的 04-07／05-06 近邻均实核；保留已确认的 Base 事件。Seed 保留的论文 token40 原响应为 19 条，04-25 ShadowKV 后到 05-02；直取博客 token0 为 17 条，04-23 后到 05-12；论文接口本轮直取仅返回分页元数据，不把它称作零条，亦不使用 20/43 的同期精选替代两页。Google 四月 Blog 以 04-24／04-30 夹窗；Google Research Pubs 的归档首页仍不能恢复目标日。未扩大对受限来源的覆盖断言。
- **保留项和终态。** 日报列齐 14 个每日来源与会期实际触发的 OpenReview。Google Research Pubs、Meta FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 的历史原始目录限制仍分别保留；不以具名排除替代原目录，不把这些行改成已覆盖。只有相关带可核日期的官方历史分页或具名原件到达才定点重开；OpenReview 只待实际带公开时标的作品表或原件。混元另按用户暂停，不访问、不替代。各保留项均不支撑入选、Books 或无遗漏。没有未处理的可执行候选或 Books 写入；本签收结束本窗约定范围，不宣称外部缺口已恢复。
- **机械核验。** 本日报 V3 与 `git diff --check` 通过，仅辅助结构检查；结论基于上述原件和实际稿。
