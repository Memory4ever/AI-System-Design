# 2024-05-27 Daily 来源证据

只核 2024-05-26 北京时间，对应 UTC [2024-05-25T16:00:00Z, 2024-05-26T16:00:00Z)。

## arXiv 日期与窗口

- [CDX 精确窗](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240525160000&to=20240526155959&output=json&filter=statuscode%3A200) HTTP 200，空数组。[05-24～29 归档索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240524&to=20240529&output=json&filter=statuscode%3A200&collapse=digest) 只用以寻找本窗两侧实际原页。
- [05-24T03:27:16Z](https://web.archive.org/web/20240524032716id_/https://arxiv.org/list/cs/new) 4,752,591 B、[05-24T23:55:48Z](https://web.archive.org/web/20240524235548id_/https://arxiv.org/list/cs/new) 4,753,212 B、[05-26T22:49:15Z](https://web.archive.org/web/20240526224915id_/https://arxiv.org/list/cs/new) 5,023,573 B、[05-27T00:30:53Z](https://web.archive.org/web/20240527003053id_/https://arxiv.org/list/cs/new) 5,023,753 B 均明示 Friday 24 May 2024。各 955 New、126 Cross、590 Replacement，1,671 个唯一 ID，按页面顺序换行连接的 SHA256 前缀同为 9cb1494e3165f319f4。
- [05-27T01:47:40Z](https://web.archive.org/web/20240527014740id_/https://arxiv.org/list/cs/new) 2,565,870 B 才是 Monday 27 May，448 New、77 Cross、319 Replacement，844 个唯一 ID，顺序指纹 44b6acc53a8b9712ad，已交接下一日。日期判断用实际回放，不把每个回放时点当公告时刻。[编辑部 05-15 通知](https://blog.arxiv.org/2024/05/15/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays-and-staff-development/) 的 05-22 特殊停批与本日不同。
- [DataCite arXiv 客户完整窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-05-25T16%3A00%3A00Z%20TO%202024-05-26T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 实际 0，按 10.48550 前缀的同窗查询也为 0。[UTC 05-25 OAI CS](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXivRaw&from=2024-05-25&until=2024-05-25) 与 [05-26](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXiv&from=2024-05-26&until=2024-05-26) 均 noRecordsMatch。登记、更新和分栏为不同角色。无本窗新分栏，无当日题摘或精确版本需筛。

## 官方目录及定点停止位置

- OpenAI 当前 Research 与 API 历史条目配合 [RSS](https://openai.com/news/rss.xml) 的 05-22、05-28 和 [05-27T04:26:43Z News](https://web.archive.org/web/20240527042643id_/https://openai.com/news/) 607,569 B，后者可见最晚 05-23。Python 首文件 1.30.2 是 05-23T11:05:59.777843Z、1.30.3 是 05-24T16:06:14.491135Z、1.30.4 是 05-28T16:00:56.804199Z。
- Anthropic [05-27T17:00:36Z News](https://web.archive.org/web/20240527170036id_/https://www.anthropic.com/news) 解压 193,414 B，Golden Gate 的早期 Sanity 时间 05-23T18:45:35.460Z；另读当前 Research 和平台发布目录。Python 0.26.1 首文件 05-21T17:06:35.958488Z，本窗无新分发。
- DeepMind 技术博客 p9～11 可见 2024 年 05 月时段、论文 p4 有 05-28 理论条目，Google Research 2024 未恢复目标日历史目录。Gemini 05-23 版本与 Vertex 05-24、05-28 服务属于窗外。停止的 Google 论文身份无请求。
- Meta [05-24](https://web.archive.org/web/20240524062635id_/https://ai.meta.com/blog/) 153,744 B 与 [05-27](https://web.archive.org/web/20240527150326id_/https://ai.meta.com/blog/) 153,074 B 的实际原页最新 2024 年 05 月条目均为 05-22。定点读五月工程、FAIR 和两主线公开页，Llama3/Cookbook 日期片为空。
- Qwen p7 可见 05-11，p8 向前。同看两个主线查询，以[#1265 的原 PR](https://github.com/QwenLM/Qwen/pull/1265) 确证 05-27T05:32:00Z 开、05:42:12Z 合。后窗处理，旧 Qwen1.5 当前重定向仓日期片无 commit group。
- DeepSeek [7cafc417 的 PDF 补丁](https://github.com/deepseek-ai/DeepSeek-V2/commit/7cafc417.patch) 只改二进制 1,293,659→1,293,662 B，时间 05-24T23:29:34+08:00，不证本窗公开或实质技术差额。主线 05-27T19:29:27+08:00 的 be220c20 改 README，[HF Base 历史](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main) 的 05-27T10:43:28Z 对象改 dtype 训练兼容，Chat 近邻最近 05-15T05:39:17Z。具名后窗工件已交接。
- Kimi [Changelog](https://platform.kimi.com/blog/posts/changelog) 的 2024 段由 04-30 Tool Calling 直接到 05-29 Blog。当前官方组织与博客取渠道身份，缺 05-26 研究目录。
- Z.ai 旧 GLM/CogVideo/CogVLM 日期切片空，[CogVLM2 主线](https://github.com/zai-org/CogVLM2/commits/main/?since=2024-05-25&until=2024-05-27) 前邻 05-25T21:07:30+08:00 是 CLI 对象，后邻 05-27T16:06:31+08:00 的 #49 合入带 3441c969 和 772587757b 等量化参数和输入兼容差分。对象不授本日公开，后窗已交接。公司研究日档仍缺。
- Seed API 用 2024 年、两种条目、count=20、降序。type=1 token 0/20/40/60 实得 19/18/10/0，自报 52，BJT 近邻 05-23、05-28；type=2 token 0/20 是 2/0，自报 31，token 40 同样空，停止。
- 百度 [五月历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月) 可见 05-23/24 到 05-28/29。ERNIE develop 有限区间无 commit group。千帆 Python 0.3.13.1 首文件 05-24T13:21:22.365473Z，JS 0.0.11-alpha.2 05-24T10:20:03.601Z、alpha.3 05-29T10:02:20.532Z。
- MiMo 初代作者 v1 归 2025。MiniMax 双语 News p8–10 的实际 HTML 约 76/82 KB，仅当代站点壳。技术博客可见内容远晚于目标日，Agent 技术目录最早可见也更晚；无当日原目录。
- 腾讯混元用户整源停止，无请求。本日未触发其他按需项目。终态保留详见[主报告](../../27/README.md#5-缺口与下一步)。
- 独立复核在正常额度恢复后，实际于北京时间 2026-12-03 08:06:35 取得 [Llama3](https://api.github.com/repos/meta-llama/llama3/commits?since=2024-05-25T16%3A00%3A00Z&until=2024-05-26T15%3A59%3A59Z&per_page=100)、[Cookbook](https://api.github.com/repos/meta-llama/llama-cookbook/commits?since=2024-05-25T16%3A00%3A00Z&until=2024-05-26T15%3A59%3A59Z&per_page=100)、[DeepSeek-V2](https://api.github.com/repos/deepseek-ai/DeepSeek-V2/commits?since=2024-05-25T16%3A00%3A00Z&until=2024-05-26T15%3A59%3A59Z&per_page=100)、[CogVLM2](https://api.github.com/repos/zai-org/CogVLM2/commits?since=2024-05-25T16%3A00%3A00Z&until=2024-05-26T15%3A59%3A59Z&per_page=100) 原查询，HTTP 200、JSON 数组各 0。它们补足了先前的可执行重试，证明该日期切片结果，历史原目录仍依前述范围判定。
