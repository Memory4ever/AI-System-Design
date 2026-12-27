# 2023-05-07：当窗来源与作者交接

窗口 2023-05-06 BJT，即 `[2023-05-05T16:00:00Z, 2023-05-06T16:00:00Z)`。作者材料已整理，可由非作者复查；不是整日回执。

## arXiv：隔离相邻的两期

- [官方同期日程](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)周日到周四 20:00 EDT 发榜，周五/六晚上无常规公告；相邻 BJT 名义批次 05-05 与 05-08 均在 08:00。当期日程没有 05-06 例外。仅把日程作边界。
- [精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230505160000&to=20230506155959&output=json&filter=statuscode%3A200)实取 134 条 200 捕获，首尾 20230505160927 / 20230506155902。三个 digest 分别 38、94、2；没有用 digest 差异自动推新期。实际读取[窗首 16:09:27Z](https://web.archive.org/web/20230505160927id_/https://arxiv.org/list/cs/new)、[窗末 15:59:02Z](https://web.archive.org/web/20230506155902id_/https://arxiv.org/list/cs/new)完整页面，两个标签都 Fri 5 May，294 New + 53 Cross + 176 Replace，按 `dt a[title=Abstract]` 比较全部有序 ID 相等。
- 实读[窗后 05-08 01:20:31Z](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)完整三段，标签 Mon 8 May，269 New + 45 Cross + 142 Replace，有序 ID 不同。未把两侧宽榜变成 05-06 的逐项队列。
- [DataCite 精确登记查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-05T16%3A00%3A00Z%20TO%202023-05-06T16%3A00%3A00Z%5D)共享缓存 20230506.datacite.json.gz 取于 09:18:21+08:00；一页 total=0/data=0。只和时间表及同期原页并列。若后获不同的当窗官方公告或可对齐的特别事件，按语言/多模态基础模型、训练、推理、GPU/编译、Agent/RAG 切片局部重开。

## 机构与定日排除

- 机构 CDX 使用同一 UTC 半开日（from=20230505160000、to=20230506155959、output=json、statuscode:200）逐个请求：openai.com/research/ 一条；Anthropic Research、Google Pubs、旧 DeepMind Pubs、旧 FAIR Pubs、Qwen 首页、DeepSeek 首页、Kimi Blog、智谱 Research、ERNIE 技术博客、英文 MiniMax Blog 的精确地址见 §2，均返回 HTTP 200 空表。首次并发请求出现 TLS 失败，之后重试实际成功；空表不是源站不存在。
- OpenAI 唯一 CDX 20230506103256 已回放正文，Research Papers 首屏 20/160、日期递减；OpenAI News 1,492 个日期按 BJT 切本窗后 0，近邻 04-25 和 05-09。两入口分别止于索引首屏与完整 RSS。
- Google Atom 本窗 totalResults=0，不用当月页面标签替精确时区。Anthropic 近线研究实际官方日期 05-04，不能移到 05-06。重开这两家需同期原 Research/Pubs 记录或具名当窗研究。
- [Seed 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)相同 2023 原数据独立过滤：article_type=1/2 × x-tt-locale=US/CN 总量 11/0/0/0、has_more=false；11 个 PublishDate 无 05-06，不取 UpdateTime。
- [MPT-7B](https://www.databricks.com/blog/mpt-7b)具名原发布 JSON-LD 的 datePublished=2023-05-05T11:57:41+0000 → 05-05 19:57:41 BJT。不是本窗候选或既审去重项。[ICLR 会议日期](https://www.iclr.cc/Conferences/2023/Dates)是活动调度，不能把论文自动搬到 05-06。

## 补核：ChatGLM 与 ERNIE 的历史实现入口

- GitHub REST 的同日期请求返回 403（共享匿名限额耗尽），不把失败当空。直接网页与公开 Git 对象可用。区间 `[2023-05-05T16:00:00Z, 2023-05-06T16:00:00Z)` BJT。
- ChatGLM：读 [原 PR #934](https://github.com/zai-org/ChatGLM-6B/pull/934)在 2023-05-06T08:20:31Z 的 merge 事件（BJT 16:20:31）及 [9d7bcf6](https://github.com/zai-org/ChatGLM-6B/commit/9d7bcf62e8359d45100a44d1d152201004bf96dc) 的首父 diff；同一事件的分支 merge 不另算，首父差只有 cli_demo.py 引入 readline，一行修复。PR 创建 05-05T14:08:14Z 是更早外部事件，由于机制没有贡献增量不扩大。明确排除该例，不判断所有智谱发布。
- ERNIE：公开 Git 远端的 HEAD 为 release/v1.5，最早可达对象 `1f0849ed` 2025-06-29（BJT），因此另抓 [legacy/develop](https://github.com/PaddlePaddle/ERNIE/tree/legacy/develop)、[legacy/ernie-kit-open-v1.0](https://github.com/PaddlePaddle/ERNIE/tree/legacy/ernie-kit-open-v1.0)、legacy/release/r2.0、legacy/release/r2.1.0、legacy/repro。共 512 个去重可达提交，直接按 commit timestamp 过滤 05-06 BJT 为 0；五分支最近的 tip 是 ERNIE Kit `03d88640` 2023-03-28。不能证明 05-06 无私有、失落或单独发布的技术稿。

没有提议 Books 更新。以上作者补核已完成，可独核日期边界、MPT 原始时间、ChatGLM 排除、ERNIE 旧仓界限、Google Atom、OpenAI 实际快照及终态保留项。
