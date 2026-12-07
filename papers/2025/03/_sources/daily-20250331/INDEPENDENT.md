# 03/31 整日非作者签收

复核者：Mencius（Codex，本日非作者）

结论：通过

实读[日报六节](../../31/README.md)与[发现记录及实际停止位置](DISCOVERY.md#日级交接)。本报告只核北京时间 2025-03-30，UTC `[2025-03-29T16:00Z, 2025-03-30T16:00Z)`。候选 0、正面采用 0、Books 改动 0；这是约定入口和有界具名补检的结果，不是全站或全网零命中。

## 例行 arXiv 的两侧界

实读 [03-28 原榜](https://web.archive.org/web/20250328095633id_/https://arxiv.org/list/cs/new)和 [03-31 原榜](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new)的缓存 HTML，核 Friday 28 March 的 436 New／44 Cross／309 Replacement，以及 Monday 31 March 的 383／54／230，两份字节数、SHA-256 与 DISCOVERY 一致。按[当期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)独立用时区换算，纽约 03-27 与 03-30 各 20:00 EDT 分别为北京 03-28 与 03-31 各 08:00。北京时间 03-30 无例行公告批次；不把两侧榜、上传记录或抓取时分算作本窗发文。中段回放留存的是 Internet Archive 离线页，不是空榜或公告证据。不用 Catchup，不读两侧宽榜为候选队列。

## 两项具名排除

- **FAIR Through-The-Mask：同核刊卡，不入选。** 实读 [Meta 刊卡](https://ai.meta.com/research/publications/through-the-mask-mask-based-motion-trajectories-for-image-to-video-generation/)的原生日历 03-30、完整八名作者和题摘；与 [arXiv v1 §§3–4](https://arxiv.org/html/2501.03059v1)同题同作者、两阶段 mask 轨迹、区域 cross-attention／时空 self-attention。SA-V-128 也已在 v1 §4.1/Table 1；摘要的 TeX 名字不完整不等于本次新增评价。[DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2501.03059)同 DOI 的 client 为 `arxiv.content`、状态 `findable`、`registered=2025-01-07T03:46:28Z`，证已远早于本窗，不当实际首公时刻。官方版史只列 v1；所读刊卡未给新增机制或评测，没有理由开启重要修订或再评分。该刊卡不代 FAIR 全部历史目录。
- **LEMMA：当窗公开 PR，只有模型卡差额，不入选。** [PR #1 讨论 API](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/discussions/1)给创建 `2025-03-30T02:34:14Z`（北京 10:34:14），[PR 固定历史](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/commits/refs%2Fpr%2F1)给 `6d0120b` 提交 `02:33:59Z`。实比 [基线树](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/tree/8ff8130e5af16917c17a8d6c0266bcabec9e5b97?recursive=true)与 [PR 树](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/tree/6d0120be4b0eb3f29c294d4d8904b0737a4b136d?recursive=true)的路径、对象 ID 和字节数，各 41 项且仅 `README.md` 不同；逐字差额为 Transformers/text-generation 标签和既有错误分类、校正轨迹、8B 结果摘要，非权重或实现变更。[v1 §§3–5](https://arxiv.org/html/2503.17439v1#S3)已有两种修正轨迹和 8B 的 13.3 原声明，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.17439)在 03-25 已登记 findable。不把该 8B 数据给 70B 制品。[main 历史](https://huggingface.co/api/models/panzs19/LEMMA-LLAMA-3-70B/commits/main)及讨论事件显示实际合并为 09-15，不是本窗发布。这里只核一个 PR 的树差额，不审计全部 weights 或把旧上传提交当首次公开。

## 来源停止和交接

复算 OpenAI RSS 1,434 条 `pubDate`：03-28～04-01 只有北京 03-31 23:00 筹资；[历史 Research Index](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/)原缓存哈希一致，实卡 03-25 图像/系统说明与 04-02 PaperBench 夹窗。独立重解析三份已落盘 Anthropic 原件的 `publishedOn`，Research/News 最晚相关条目到 03-27 UTC（其中 21:00 落北京 03-28），Engineering 可见 03-20 与 01-06。另抽核 Qwen p2/p3、Kimi Blog 的日期夹界；Seed 两组数组实为 15/17 项，论文 ID 252（03-25）对 204/268（04-01），技术 ID 2427（03-12）对 2129/2437（04-14），均只覆盖实际切片。没有用目录外或当前更新时间填历史缺片。

Google 月 Blog 实有 03-21／03-31 卡、DeepMind Publications p3 实有 03-28 QuestBench／04-01 下一卡；历史 Google Publications 层只有按年边界，不能排尽逐稿。FAIR 实读 p9 具名卡及 Blog 停点，近期现行列表不能还原全日期流；DeepSeek 近窗快照是挑战页，已读 API 03-24／05-28 与 03-25 原发布只支持这两路，限制不重试。智谱现行 Research/日志和 GLM-4 近窗锚点、百度 03-16 基型与 04-02 API、MiniMax 当前多入口与具名前后原件都不能代其同期历史目录。小米仅就登记 MiMo 系列首代晚于本窗判不适用；混元按用户暂停未访问。Google、FAIR、DeepSeek、智谱、百度、MiniMax 保留为外部边界，取得本日具名定日正文或同期可定日目录才定点重开；混元需用户恢复授权。以上不用于正面证据、Books 或无遗漏断言。

实跑 `python3 scripts/validate_research.py --report papers/2025/03/31/README.md`，1 份 V3 通过。没有已识别而仍可执行的普通审阅。作者可据此更新 §1、§5、§6 和状态；若在 §2/发现记录补 LEMMA 时间，区分 03-30 **PR 创建**与 09-15 **main 合并**。本次未改日报、Books、State 或 Git 索引。
