# 2024-10-25 原始目录与公开日期

## 本窗和榜单

北京时间 2024-10-24 00:00–24:00，UTC `[2024-10-23T16:00:00Z,2024-10-24T16:00:00Z)`。[原始 cs/new 原页快照](https://web.archive.org/web/20241024020454id_/https://arxiv.org/list/cs/new)时间 02:04:54Z。解析时实际显示 Thursday, 24 October 2024，364 New、50 Cross、307 Replacement，共 721 个不同 arXiv ID。原响应 2,100,534 bytes，SHA-256 `140370bba5a92393c84233b2cafc2eca8eb5316061d6d065590616a4a2bad5e3`。区分提交、公告、修订与当下查看到的后到版本。原列表不视作逐篇任务；按研究合同的主线和同义标签筛选所有三个子表。

[CDX 限定范围](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241023160000&to=20241024155959&output=json&filter=statuscode%3A200)返回两个连续指纹。上期 35 条 10-23T16:26:17Z–10-24T01:36:14Z；目标指纹 51 条 10-24T02:04:54Z–14:56:42Z。并行回放 10-23T16:26:17Z、10-24T01:36:14Z、10-24T14:56:42Z 都收到 429 后停止。已取得且核过的是 02:04:54Z 原正文，目录不能证明其它回放的正文逐字相同。

[arXiv OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-24&until=2024-10-24&set=cs) 返回 465 条当前 XML 记录，无 `resumptionToken`。[DataCite `arxiv.content`](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-23T16%3A00%3A00Z+TO+2024-10-24T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name)按上述 UTC 范围读取 registered，首响应 `total=832, totalPages=1` 且 832 行，不从补充查询的页 2/3 响应推变化。这两个不同的可见字段都不等同于原榜 New/Cross/Replacement。

## 机构原件

- Meta 的公开事件源[小时归档](https://data.gharchive.org/2024-10-24-15.json.gz)记录 `PullRequestEvent 43176399056` 15:39:10Z `public=true`、`action=closed`、`merged=true`，合入 `baf7b01b6e62bc7126c7b558d2b67d4533142680`。同小时 15:42:21Z 的公开 Push 包含这一线索。合并而非 git 作者时钟限定[发布卡原版](https://raw.githubusercontent.com/meta-llama/llama-models/baf7b01b6e62bc7126c7b558d2b67d4533142680/models/llama3_2/MODEL_CARD.md)本窗公开。早期 [SpinQuant](https://arxiv.org/abs/2405.16406) 是变化前已有机制，V3 只处理当前配置/复现差。两个 HF 历史入口 401，记录停点、权重缺口见正本 §5。Meta 面向消费者博客的月日只作配对日期。
- Anthropic [同期作者公告](https://x.com/AnthropicAI/status/1849466471556038752)实际 HTTP 200。其编号可重建 2024-10-24T15:02:22.901Z，BJT 23:02；明示在 Claude.ai 的 Analysis feature preview。[作者技术正文](https://claude.com/resources/articles/analysis-tool)是旧 News 地址的重定向目标，CDX 第一个原地址成功捕获为 10-24T18:09:53Z，已是次窗。该回放不能替代本窗同期公开帖，也不用于断正文最早时刻。该端功能与 10-22 API 模型升级/Computer Use 角色不同。
- Sarvam-1 [作者原文](https://www.sarvam.ai/blogs/sarvam-1) `datePublished=2024-10-24T00:00:00Z`，后改页面字段独立。当前[仓历史](https://huggingface.co/api/models/sarvamai/sarvam-1/commits/main)可见 10-23T13:26、13:28Z 模型和 tokenizer 对象及 10-24T07:13、07:52Z README 更新。仓内对象不是早期公开事件，公告、词表、训练语料和运行测量应读不同作用。
- Z.ai [GLM-4 官方](https://github.com/zai-org/GLM-4)标记 GLM-4-Voice 的计划/发布为 10-25。[作者代码主线](https://github.com/zai-org/GLM-4-Voice/commits/main/)和 HF 三类工件的元数据作定点。不能直接把 10-24 UTC 的上传/创建当公众可见。已查 10-24 UTC 12 和 15 小时公共归档样本没有目标语音仓事件，未查小时不归作阴性。通用 GLM 与 CogVideo 的对应 main 日期范围返回明确无提交提示，CogVideo PR 查询同日期返回 0。
- OpenAI RSS 的 10-23 sCM 条目和 API 日志 10-17→10-30 是可读边界。Anthropic API 历史 10-08→10-22 后跳现代条目，新闻首页动态无全年覆盖。DeepMind 此前研究索引列到 10-14，Google Research 年份切片与 Vertex/Gemini 日期日志互补；Vertex 10-22→10-28 当中无技术上线项，Gemini 10-03→10-31。Qwen 第 5 页日期停点 09-19→11-12。DeepSeek API 09-05→12-10。Kimi 平台 Changelog 09-30→11-04。没有从现代首页推首发。
- Seed 2024 [论文目录](https://seed.bytedance.com/en/public_papers)和 type=1、2 的 [API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)。两类使用 0/20/40，分别 `total=52/43`，最后 `has_more=false`；type 2 的首个返回包含部分条目，其他多只给游标。这是来源保留项，不能从计数证明正文看完。ERNIE 只核文心博客、可读 sitemap、仓库发布与 develop 精确日期，无夹住本日历史内容。MiniMax 中英技术目录及双语 News 9/10 返回可解析但无本窗有效正文，仓库/Agent 博客可操作范围同样无 2024 本日档。MiMo 官方第一系列在 2025 年有原始作者 release，本窗不适用。腾讯混元原项目本日完全未访问。
