# 独立日级复核 — 2024-01-29 Daily

复核者：Aquinas（非作者）。结论：通过。核对[实际日报 §§1–6](../../29/README.md)及[作者发现记录](DISCOVERY.md)。窗口为北京时间 2024-01-28，UTC `[2024-01-27 16:00, 2024-01-28 16:00)`。

## 原榜和代表排除

- 独立解析 [02:00:41Z](https://web.archive.org/web/20240128020041id_/https://arxiv.org/list/cs/new) 和 [05:03:19Z](https://web.archive.org/web/20240128050319id_/https://arxiv.org/list/cs/new) 两份原页面，两套顺序相同的 555 个站内条目（297 新刊、38 交叉、220 修订，含一个旧格式 `math/0003117`），三段都标 Fri 26 Jan。[后一实际榜](https://web.archive.org/web/20240129020355id_/https://arxiv.org/list/cs/new) 三段共 471 条，均标 Mon 29 Jan。[同期排程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的周日纽约 20:00 已是北京周一。独立复跑 [DataCite 登记](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-01-27T16%3A00%3A00Z%20TO%202024-01-28T15%3A59%3A59Z%5D)精确同一 UTC 窗为 0；只用于辅助，未用 Catchup，也未重筛旧/后续宽榜。
- 实查四种排除：`2401.12954`（Meta-Prompting）在 [01-24 榜](https://web.archive.org/web/20240124051702id_/https://arxiv.org/list/cs/new)，同日转述不产生新事件；[DeepSeek-Coder](https://arxiv.org/abs/2401.14196) 在 01-26 新刊、01-29 修订段确有同 ID，v2 的 01-26 提交不是 01-28 公告；[Coder 当窗 README 精确补丁](https://github.com/deepseek-ai/DeepSeek-Coder/commit/f8487156c9c860e31838cd5a2da5a53116335610.patch)只修一个拼写，保留原兼容叙述不变；[Code Llama 70B 官稿](https://ai.meta.com/blog/code-llama-large-language-model-coding/)明确 01-29 更新，不把重要版本倒放进本窗。另查 [GLM-4 活动原文](https://www.zhipuai.cn/zh/news/8)的 01-16 日期，关闭该首发的归窗疑问，不代整个智谱技术档案。

## 来源和停止点

- OpenAI 官方 RSS 本次解析 1,441 项，窗内 0，最近的前后条目分别 01-25 和 01-31 08:00Z；另实读的 [01-31 Research 近档](https://web.archive.org/web/20240131194027id_/https://openai.com/research)是后近邻索引，不外推当窗全站。Anthropic 的 01-28 UTC Research 回放实见有日期清单，最新条目 01-14；Qwen 01-30 回放实见最晚 01-25，只限可见 Blog。没有从搜索摘要推首发。
- Google 两个可定日目录的分别邻接为 01-26/31、01-26/02-01；近窗 CDX 只恢复 [Google 普通论文库 01-24 首屏](https://web.archive.org/web/20240124020413id_/https://research.google/pubs/) 15 条，没有可归到本窗的日期字段。FAIR 实读 Research 是精选，两个原域的论文列表近窗未找到可用精确页。Kimi 近邻回放仅前端，DeepSeek README 和智谱开放日均不代表各机构日级目录。
- Seed [官方 2024 目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)以 `x-tt-locale: US`/`CN` 沿 `next_page_token` 至 `has_more=false`；US 论文 19/18/10，47 个不同 `ArticleID`，按 `PublishDate` 转北京时间得本窗 0，站内边界 01-19 Depth Anything、02-23 MegaScale；CN 仅分页字段。技术博客 `article_type=2` 两 locale 各只见 2 条且在窗外；未返回实体不算已读。ERNIE 官方产品版本表至 01-25/02-01 边界，无该日可见产品版本，不当作技术原稿库。
- MiniMax 的[公司材料](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)只给 abab6 公开月份，另有[窗前同期具名报道](https://www.mingshivc.com/index/article?id=358)作为线索；没有用后续模型或转述替代作者稿，也未发现独立的 01-28 版本事件。小米仅 MiMo 项目历史不适用；腾讯混元用户授权暂停，未查、不恢复，不计外部缺档。

14 个每日源逐行核对，主题及日期受限的作者补检没有可靠当窗会议、评测或版本触发信号；没有展开按需全扫。样本覆盖日期、版本、拼写变动和代表原档限制，并非对宽榜、无关条目或任意作者渠道的全量重审。0 个确认家族，没有证据或 Books 写入待办；外部限制只按 §5 定点重开，不作无遗漏承诺。未写共享文件。
