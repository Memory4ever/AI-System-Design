# 2023-06-26 Daily：周末原榜、机构来源与 ChatGLM2 首发

北京时间 06-25，UTC 自 06-24 16:00 至 06-25 16:00（不含末点）。不使用 Catchup，不扫描暂停源或周源。

## 已核原榜

[本窗精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230624160000&to=20230625155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)实得 108，摘要组 105/3。取[窗首 06-24 16:04:55Z](https://web.archive.org/web/20230624160455id_/https://arxiv.org/list/cs/new)、[小摘要组 06-24 22:03:10Z](https://web.archive.org/web/20230624220310id_/https://arxiv.org/list/cs/new)、[中段 06-25 04:57:02Z](https://web.archive.org/web/20230625045702id_/https://arxiv.org/list/cs/new)、[尾 15:54:38Z](https://web.archive.org/web/20230625155438id_/https://arxiv.org/list/cs/new)，实际 200、Memento 对应，均 06-23 旧榜 New/Cross/Replace 230/57/152，按 dt 主 ID 用 LF 联结、不带末换行，SHA-256 前缀 e4b369ca9a9c4783。[次批 06-26 01:03:59Z](https://web.archive.org/web/20230626010359id_/https://arxiv.org/list/cs/new)180/45/135，前缀 1f2468841cbf758c；符合[当期](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)美东周日夜到北京次晨的边界。[同窗 arxiv.content 登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-24T16%3A00%3A00.000Z+TO+2023-06-25T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)total=0，无下一页。限这些回放/常规公告和发行方，不重扫窗外。

## 机构范围

- OpenAI [RSS](https://openai.com/news/rss.xml) 1,481 条带日期，窗口零、06-13 与 06-28 夹界；旧 Research 精确 CDX 有效空。Anthropic Research 精确 CDX 有效空，旧 News 回放 TLS，不写全源零。
- [Google 月档](https://research.google/blog/2023/06/)12+4，两侧 06-23 缓存淘汰和 06-27 视觉前缀；[DeepMind 历史新闻](https://deepmind.google/blog/page/11/)仅检查可确认相关的具名日期，Google Publications 精确 CDX 有效空，历史按日书目未恢复。
- [FAIR 06-24 22:28:45](https://web.archive.org/web/20230624222845/https://research.facebook.com/)、[06-25 02:51:46](https://web.archive.org/web/20230625025146id_/https://research.facebook.com/)、[06:27:16](https://web.archive.org/web/20230625062716/https://research.facebook.com/)三份确版页面中，六张可识别出版卡同序（儿童绘图动画、多人动作编辑、检索、硬盘、点云、手姿）；策展不按抓取日当公开。独立日目录仍缺。
- Qwen、DeepSeek、Kimi、Z.ai、百度和 MiniMax 的历史精确 CDX 实得空数组，仅限 URL。[GitHub 日期过滤示例](https://github.com/QwenLM/Qwen/commits/main/?since=2023-06-24T16%3A00%3A00Z&until=2023-06-25T15%3A59%3A59Z)九份有界响应。Qwen 两仓、DeepSeek-Coder、Kimi 两站点分支、ERNIE develop、MiniMax-01 均空；ChatGLM 两条、ChatGLM2 六条。ChatGLM-6B [确版补丁](https://github.com/zai-org/ChatGLM-6B/commit/977bcc6b23c6d85d81793b8bfe90e4bb10fffc25.patch)在 06-25 15:58:24 +08:00 增加带日作者公开发布，merge 不重复计。ChatGLM2 分支另有 int 版本、demo 和 API wrapper 等交付项，不据提交钟另收独立新机制。
- Seed [官方英文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)两页实得 10+1，末页无 token，06-13/08-28 夹界；英文博客年筛 0、论文旧档精确 CDX 空。小米[发行人原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)限 MiMo 首个开放推理模型于 2025-04，腾讯未访问。

## ChatGLM2：日期、结构与实际执行

[作者仓带日记录](https://github.com/zai-org/ChatGLM-6B#更新信息)明确 06-25；[作者路线图](https://keg.cs.tsinghua.edu.cn/jietang/publications/ChatGLM-open-source.pdf#page=18)同日。GitHub 初始作者提交 aec54b3 在本窗、作者 HF [早期制品史](https://huggingface.co/api/models/zai-org/chatglm2-6b/commits/main)首个分片在 06-24 17:01:07Z（北京 06-25）、索引 06-25 06:17:43Z，而 INT4 [独立制品史](https://huggingface.co/api/models/zai-org/chatglm2-6b-int4/commits/main)权重提交在 06-25 12:52:52Z。同一家族，不把各个提交写成独立首发时间。[对应初期完整索引版本树](https://huggingface.co/api/models/zai-org/chatglm2-6b/tree/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913?recursive=false)核到七分片、配置、tokenizer 和实际代码；未下载权重或执行代码。

[确版配置](https://huggingface.co/zai-org/chatglm2-6b/raw/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913/config.json)是 28 层、32 Query heads、2 个 KV groups、宽度 128、FP16。虽然字段名 multi_query_attention，按现代术语是 2 组 GQA，不是只有 1 组的 MQA。[确版 forward](https://huggingface.co/zai-org/chatglm2-6b/raw/90387f43bc1d74bf86dd9ceb6ea4f4e4fba8f913/modeling_chatglm.py)先保存分组 cache，再通过 expand、contiguous 和 view 展成供常规 attention 读取的 32 头，不能从缓存缩小推出临时状态或带宽等比例缩小。理论裸载荷每 token 为 2 × 28 × 2 × 128 × 2 字节 = 28 KiB；按相同层数/维度、全 32 KV 假想对照得 448 KiB，是 16 倍的表示容量差而非与第一代真实实测的总显存比。排除 allocator、布局/工作区、模型权重和 kernel。作者卡片的 32K 配置、8K 对话训练与原长文局限属于不同读口；“42%”及 INT4 6G 能力没有等硬件/上下文/并发、延迟、精度的独立比较，不采用做收益归因。

[Ch15](../../../../../books/part-02-model/15-multi-head-attention.md)已分清 MHA/GQA/MQA 容量与共享，[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)已分别核 KV 字节和运行时状态。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)为量化核算，不把 INT4 与较少 KV 头的资源变化混读。只留历史确版例证；不以旧实现等同今日 kernel。

非作者交接：确认本窗日期直证、配置与实际 PyTorch 读写顺序、数学只对假想同构比较；检查 14 源的有界终点、单一家族与 Books 已有覆盖。作者不自签。
