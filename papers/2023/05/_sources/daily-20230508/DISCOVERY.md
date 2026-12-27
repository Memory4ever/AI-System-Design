# 2023-05-08：周末第二窗的原始记录

检查窗 2023-05-07 BJT，即 `[2023-05-06T16:00:00Z, 2023-05-07T16:00:00Z)`。作者已交可用原件和尚不可恢复边界；没有独立签署。

## arXiv 日期证据

- [官方 2023 日程](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)在 EDT 下周四 20:00 → BJT 周五 08:00，周日 20:00 → BJT 周一 08:00，周五/周六晚上无例行公告。05-07 BJT 没有名义批次，非以纽约同名日判空。
- [当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230506160000&to=20230507155959&output=json&filter=statuscode%3A200)返回 123 条 200，三个 digest 的计数为 33/85/5。回读窗首 20230506162147、窗中少数 digest 20230507060019 和窗末 20230507155824 的 HTML 原件（链接见正文），全部同 Fri 5 May 批次、294 New/53 Cross/176 Replace，523 个有序 ID 三份一致；不是只比字节哈希。窗后 [20230508012031](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)实读新标签 Mon 8 May、456 条。不逐项筛选窗外两批；项目内语言/多模态/训练/推理/GPU/Agent主题的当窗公告边界按上面限定。
- [DataCite 登记查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-06T16%3A00%3A00Z%20TO%2023-05-07T16%3A00%3A00Z%5D)共享缓存 20230507.datacite.json.gz，09:18:23.161351+08:00，1 页 total=0/data=0。登记不是全部公开；若取得不同同期 New/Cross/Replace 批次或有特别公告的原件，只重新核相应事件。

## 机构停止点和实质排除

- 逐项定日 CDX 均使用 from=20230506160000/to=20230507155959、HTTP 200 过滤：OpenAI Research、Anthropic Research、Google Pubs、旧 DeepMind Pubs、旧 FAIR Publications、Qwen 首页、DeepSeek 首页、Kimi 博客、智谱 Research、ERNIE 博客、MiniMax 英文博客的精确 URL 返回 HTTP 200 空表。该串不含 Hunyuan 或任何替代入口。
- [OpenAI RSS](https://openai.com/news/rss.xml)实际 BJT 日期节点 1,492，窗内 0，04-25 与 05-09 为邻近边界；Google 定日 Atom totalResults=0。Anthropic 旧 Research 与 News 范围有别，可见 05-04 与 05-09 相邻但不能证明机构无落窗研究。公司查询限定模型、训练、推理/multimodal 及 Agent 原件，不把无搜索结果当完整。
- Seed 从原始 2023 年筛四切片的 PublishDate 重新执行 05-07 切片，US 论文 11 项，其他切片各 0，终页，窗内无项。MiMo 判断仅引用项目首发正式公告，不扩大到 Xiaomi 全部 AI。
- IBM AIHWKIT 讨论 #504：原 question 的 relative-time 为 2023-05-07T07:54:34Z（BJT 15:54:34），[第一个项目答复](https://github.com/IBM/aihwkit/discussions/504#discussioncomment-5831017)为 2023-05-07T16:37:41Z（05-08 BJT 00:37:41），[第二个](https://github.com/IBM/aihwkit/discussions/504#discussioncomment-5831026)为同 UTC 日 16:40:24（BJT 次日 00:40:24）。本窗只有一条使用者比较，未隔离参数映射或模拟设置，不能确认错误或机制；不采用未定性的误差数字。日期层面的窗外答复另判，不记本日重复或正面证据。
- 上述实体已重取 HTTP 200，主协调共用缓存 `/tmp/asd-may01-10/ibm-aihwkit-discussion-504.html`，53,333 bytes，SHA-256 `a9418c3078cfd90c1759ea0a1eed41d33def647980edc25bd9b8cfe7ed44f7cf`。可对元素 `relative-time[datetime]` 与两条 `discussioncomment-58310...` 定点解析；正文来源仍为官方仓讨论。缓存并非永久引用。
- Git 边界补核：ChatGLM-6B main 公开远端 HEAD `401bf3a8` 可达 368 条；PaddlePaddle/ERNIE 的 legacy/develop、legacy/ernie-kit-open-v1.0、legacy/release/r2.0、legacy/release/r2.1.0、legacy/repro 可达去重 512 条。对两套原历史按 `git log --format='%ct %H %s'` 读 committer epoch，再分别筛 `[1683388800,1683475200)`，结果皆 0。不是 releases、issue 或已删除分支的全集；只用于明确所核代码历史。

没有待写 Books。请独立核上述回放实际 dateline、IBM 原子事件时区、各覆盖限定和 §5。
