# 2023-09-17 Daily：周末回放与确版

北京时间来源日 09-16，UTC `[2023-09-15T16:00:00Z,2023-09-16T16:00:00Z)`，即美东周五中午至周六中午。2026-12-16 11:00 BJT 核查。不用 Catchup，不访问暂停来源。

- [实际 cs/new 回放](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)抓取时间在本窗，但显示上一批 Fri 15 Sep 23：312 New、73 Cross、188 Replacement。最近 [cs.CL/new](https://web.archive.org/web/20230915174838id_/https://arxiv.org/list/cs.CL/new)也标 Fri 15 Sep 23。周五美东晚无常规公告，[同窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-15T16:00:00Z%20TO%202023-09-16T15:59:59Z%5D&page%5Bsize%5D=1)返回 0，只作互证。不是把旧批 573 条算当日新增。
- [有效 llama.cpp master](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)显示 18 条，`hasNextPage=false`。前一窗 7 条，后一窗 1 条（#3215 09-16 17:35:25Z）。窗内 [#3192 API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3192) `merged_at=09-15T16:06:03Z`，#3187 主线字段 09-15 19:02:13Z，#3170 为 09-16 11:41:33Z，#3132 为 09-16 14:55:43Z。同窗 #3194 是边界修复；#3185 统一既有转换脚本的 `ftype` 默认，#2998/#3197 是构建标识、#3184/#3195 是构建警告及宏可移植性，不当作新的模型或执行机制。
- [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)与 [VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)有有效 ref；前者只有 09-15 两条，后者直接空。复取 [7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)、[VL-Chat-Int4](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main)，返回 30/36/50/25 条，按当窗筛均为空。

## 机构回放与复核点

以 [Wayback Availability](https://archive.org/wayback/available) 对当日 UTC 08:00Z 查询：Anthropic `20230913123147`、Google Publications `20230910200922`、DeepSeek `20231107151928`、Moonshot `20231210230844`、智谱 `20260628180638`、Seed `20250427134132`、ERNIE `20250630092452`、MiniMax 英文原 URL 无 closest。均不是来源日。中文与 agent 入口已实际读到现行 MiniMax 页面；不是同一网络错误。未把 nearest 路径的时间改成原文发布时间。

- [Seed 2023 论文入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)按[官方前端](https://seed.bytedance.com/en/public_papers)实际 headers 送 `x-tt-locale: US`，2023 `sub_article_list` 11 条、`total=11, has_more=false`；以 `ArticleMeta.PublishDate` 转北京时间筛 09-16 无标日。CN/type 1、US/type 2、CN/type 2 成功但返回 0；US type 1 可作论文目录停止点，其余空响应与 2025 站点抓取都不证明历史技术博客无发布。

有效 repo/date 反查：Moonshot `master@4501715f7ca55f891990701e91a8bc58b37a7656`、ERNIE `release/v1.5@c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`、ChatGLM2 `main@cb8e8b43c0951b32614f25c03e1ab593a0603a1c` 的源窗页面有 ref/OID、`commitGroups=[]`、`hasNextPage=false`。只验项目来源，缺原站发表记录时留作外部限制。重开位置在 [日报 §2](../../17/README.md#2-来源覆盖)。
