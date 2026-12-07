# 2024-05-05 来源与时间证据

[回日报](../../05/README.md)

## 历史日界

北京时间 05-04 的 UTC 半开区间为 `[2024-05-03T16:00:00Z,2024-05-04T16:00:00Z)`，对应纽约周五 12:00 至周六 12:00 EDT。适用 [2024-03-14 官方日程](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)，纽约周五、周六不作普通公告，2024-05 特殊列项为 22 日。纽约周日晚的下一轮是否新增，要看对应日期原公告。实测该周末 05-06 00:02Z 原页仍无新榜，下一具证正常轮次见 05-07。

- [窗内 00:03:04Z](https://web.archive.org/web/20240504000304id_/https://arxiv.org/list/cs/new) 1,417,749 bytes，[00:33:01Z](https://web.archive.org/web/20240504003301id_/https://arxiv.org/list/cs/new)和[13:34:43Z](https://web.archive.org/web/20240504133443id_/https://arxiv.org/list/cs/new)均 1,417,811 bytes。三次原页均为 `Fri, 3 May 24`，单页 414 New / 59 Cross / 237 Replacement、710 唯一身份；00:33 与 13:27 的原 HTML 字节相同。
- [前一日原页](https://web.archive.org/web/20240503143252id_/https://arxiv.org/list/cs/new)亦为同一批次。[05-05 回放](https://web.archive.org/web/20240505093407id_/https://arxiv.org/list/cs/new)与[05-06 00:02:52Z](https://web.archive.org/web/20240506000252id_/https://arxiv.org/list/cs/new)仍是旧榜，[后轮 05-07 02:47:38Z](https://web.archive.org/web/20240507024738id_/https://arxiv.org/list/cs/new)显示 `Tue, 7 May 24`，680/63/452，1195 唯一身份。旧页面未用作本窗逐篇筛选，也没有 Catchup。
- [DataCite 精确登记窗口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-05-03T16%3A00%3A00Z+TO+2024-05-04T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name)以 `arxiv.content` 查询，当窗 0，前一登记窗 863，周末后下一可见轮次登记窗 1403。计数覆盖各 arXiv 学科，只是登记。它与本窗同步回放和适用日程共同支持普通公告未新增。同日 [OAI cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-05-04&until=2024-05-04&set=cs)为 `noRecordsMatch`，单独不是公开性证据。

## 本窗工程角色与代表排除

- Llama Cookbook [#483 原开立](https://github.com/meta-llama/llama-cookbook/pull/483#issue-2275000033)为 `2024-05-02T09:09:11Z`，已归 05-03 日报案例。独立[近窗公开流](https://data.gharchive.org/2024-05-03-19.json.gz)记录 `38074333739` 关闭并合入，`merged_at=2024-05-03T19:12:13Z`，UTC 加八小时为 05-04 03:12:13。随后 `38074334135` 19:12:15Z public main Push 精确 head `0e54f5634a5e8e0cdd960c951a14469aed467263`。[当窗合入的 diff](https://github.com/meta-llama/llama-cookbook/commit/0e54f5634a5e8e0cdd960c951a14469aed467263.patch)仅改 import 与选择 tokenizer class 两处。原作者指出旧显式 LlamaTokenizer 在该 Llama 3 路径报 TypeError；AutoTokenizer 仍从同一 HF 资产地址加载，保存 tokenizer 和加载/保存模型仍走原调用。采用时点与较早 PR 内容相同，没有独立新增系统机制。代码为静态证据，没有运行测试结论。
- [#485 LangChain 教程](https://github.com/meta-llama/llama-cookbook/pull/485)于 05-03T20:39:18Z 建项，公开 [Git 流](https://data.gharchive.org/2024-05-03-20.json.gz)对应 20:39:19Z `38076434741`，当窗 BJT 05-04 04:39。目录和 notebooks 使用已有运行框架，另有 embedding 模型和本地提示模板演示。实际只是代码示例依赖配置，没有匹配对照或新的提交/授权机制，不作 tool action 或代理安全推论。正式合并在之后，当前只记公开教程角色。
- 05-04 的 Meta Research 和 Blog 实得 223,142 和 154,406 bytes。旧 Blog 可见 05-02 碳捕获数据介绍和 04-25 两条近邻，碳/材料领域排除，未将它们算作 05-04。Research 是面向方向的精选，没有给当日完整技术发布。
- OpenAI [SDK PR #1393](https://github.com/openai/openai-python/pull/1393#issue-2277979295)的原始公开时间为 05-03T16:02:05Z，关闭事件为 16:02:08Z，均已跨到北京时间 05-04。实际 [当期 patch](https://github.com/openai/openai-python/pull/1393.patch)只改 README 单请求 timeout 示例从 5000.0 为 5.0，SHA256 `3e5b7354102a10ab9176179d998370d6c8d5a0d216e23a0d6786830f2be51473`。运行默认值、重试与客户端行为未变，作为文档纠错关闭。
- [OpenAI SDK 包历史](https://pypi.org/pypi/openai/json)近邻 1.25.1 最早分发 05-02T15:52:51.584842Z，1.25.2 最早分发 05-05T20:01:05.333244Z，窗口为空。RSS 以自带日期查询 May3/4/5 无条目。Anthropic 的 05-02 和 05-08 Research 原回放均实际含四个旧研究链接，最新为 04-26。Team/iOS 独立已可证 05-01。PyPI 0.25.8 为 05-08，非本窗。两家产品日期和研究段各自赋权。
- DeepMind 目录 p5、Gemini、Vertex 引用实际相邻日；Google Research 年级目录提供期刊和会议部分，不能确认所有当日发布。未访问已停止的 Google OpenReview 身份。
- Qwen p7 夹窗 04-25 与 05-11，相关日期主支最小端空。DeepSeek V2 05-06 作者公开，Coder 主支限窗无对象。智谱 ChatGLM3/CogVLM、PaddlePaddle/ERNIE 主支限窗也为空。对象时间与证明公开采用分开。Kimi 和 MiniMax 现代页面没给历史段，不排除未保存的旧事件。
- Seed 一方 API 按 `x-tt-locale: US` 与 `publish_year=2024`。论文 `article_type=1` 依实际 0→20→40→60 分页，日期最近的是 05-02 的 StoryDiffusion 目录引用与 05-23 的新条目，实得 47。Blog `article_type=2` 返回 10-11 和 12-12 两条，下一页为空。与 API 自报总数分别差 5 和 29 条的未返段明确保留。
- 当前 MiniMax 双语 News 的请求 p8/p9/p10 返回同一组可见 slug，不能按参数值推覆盖深度。Baidu 旧博客和 Kimi platform Blog 的同窗 CDX 无条目。相关历史公告、具日期文档和代码若恢复，只重开具名入口。混元停止项未访问。
