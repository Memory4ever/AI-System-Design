# 2023-09-18 Daily：当窗查询与证据

北京时间 09-17；UTC `[2023-09-16T16:00:00Z,2023-09-17T16:00:00Z)`。2026-12-16 11:04 BJT 检查，暂停源不访问，不用 Catchup。

- [同期 arXiv 规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：本窗是 EDT 周六中午至周日中午，周六无常规公告，周日 20:00 EDT 已是北京 09-18 08:00。[Availability 定点](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230917080000)指向 [09-16 12:09:22Z 回放](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)，标题三段 Fri, 15 Sep 23，非本窗。[DataCite 当窗查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-16T16:00:00Z%20TO%202023-09-17T15:59:59Z%5D&page%5Bsize%5D=1) HTTP 200 total 0，补充而非取代同期规则及 HTML。
- [llama.cpp 有效 master](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z)显示 7 条、`hasNextPage=false`。当窗四条：#3215 09-16 17:35:25Z、#3220 09-17 12:16:22Z、#3223 09-17 12:33:28Z 和 #2470 API 09-17 14:37:54Z。#3223 仅打印模型大小与每权重平均 bits，不能当新量化。#3132、#3170 均是窗前，#3231 主线是窗后。
- [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z) `2df8e8ac450fa185c421a08b0090ef81826caa6e`、[Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z) `aa00ed04091eea5fcdd32985e7915f1c53e7d599` 均有 `currentOid`、空分组且无下页。实际查 [7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)、[VL-Chat-Int4](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main)，30/36/50/25 条按本窗筛没有修订；结果不与前日合并作为证据。

## 实际近邻与重开

Availability 本日 UTC 08:00Z exact 原 URL 返回：Google Publications `20230922124758`、Anthropic `20230913123147`、DeepSeek `20231107151928`、Moonshot `20231210230844`、智谱 `20260628180638`、Seed `20250427134132`、ERNIE `20250630092452`、MiniMax `20260601015052`。是抓取时间，不是发表证据。

[Seed 2023 论文入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)按[官方前端](https://seed.bytedance.com/en/public_papers)实际 headers 送 `x-tt-locale: US`。此日单独重取：`total=11`、实得 11 条、`has_more=false`，对 `ArticleMeta.PublishDate` 取北京时间无 09-17 标日。另实取 CN type 1 和 US/CN type 2 均为成功空响应；当前 API 不提供本窗技术博客原件。仅同期官方正文、可读历史日档或制品足以重开。

本日有效 ref 复查：Moonshot `master@4501715f7ca55f891990701e91a8bc58b37a7656`、ERNIE `release/v1.5@c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`、ChatGLM2 `main@cb8e8b43c0951b32614f25c03e1ab593a0603a1c`，窗口查询均有效无条目、无续页。缺机构公开档不能由项目历史空代替，重开 [日报 §2](../../18/README.md#2-来源覆盖)对应行。
