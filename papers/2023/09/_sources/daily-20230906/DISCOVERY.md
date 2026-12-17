# 2023-09-06 Daily：发现与续做

北京时间来源窗为 09-05，UTC `[2023-09-04T16:00:00Z, 2023-09-05T16:00:00Z)`，EDT 为周一 12:00 至周二 12:00。只处理本日文件；不访问暂停来源，不用 Catchup。

- [同期 arXiv 公告](https://blog.arxiv.org/2023/08/25/attention-submitters-mailing-deferred-for-usa-labor-day-september-4-2023/)明确 09-04 EDT 无公告，09-01 14:00 至 09-05 14:00 EDT 的合格稿件改在周二 20:00 EDT 公告，即北京 09-06 08:00，不在本窗。[DataCite 单窗登记补检](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-04T16:00:00Z%20TO%202023-09-05T15:59:59Z%5D&page%5Bsize%5D=5) HTTP 200，total 0；这只是交叉检查，不证明临时例外或改版绝不存在。
- [llama.cpp #3010](https://github.com/ggml-org/llama.cpp/pull/3010)候选：GitHub PR 元数据 `merged_at=2023-09-05T07:55:33Z`，merge SHA `d59bd97065cd7ded6c4ecab54b1d5e0b1b11e318`。精确代码区分写入零制品和推进输入范围。后续 09-06 的 [178b185](https://github.com/ggml-org/llama.cpp/commit/178b1850ebd21b349cebbee887950e435c5aa2d3.patch)只用于定位本版没解决什么；`master-d59bd97` 标签页无可用发布信息，不把主线合入写成发版。
- [Qwen 7ba36aa](https://github.com/QwenLM/Qwen/commit/7ba36aad1.patch)只修提示拼写与服务器参数说明，不改变模型/绑定默认值。[Qwen-VL #59](https://github.com/QwenLM/Qwen-VL/pull/59)新增 MME 分项结果与复跑脚本；选择已有 MME，调用现有 checkpoint，将评判交给上游 scorer；未提出新评价机制或控制输入/提示的对照。先按局部评价工件排除；`1937b3c48` 与 `9515bce02`是同组后续说明/成绩展示，不能计为新模型。两项目历史嵌入 JSON 读到 `hasNextPage=false`，切至 09-05 北京时间，不以周范围提交数当本日发布数。
- [llama.cpp 主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-04T16%3A00%3A00Z&until=2023-09-05T16%3A00%3A00Z)内嵌 `commitGroups` 14 条、`hasNextPage=false`；换算 5 条在窗、4 条窗后、5 条窗前。窗内除 #3010 外，[#2991 API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2991) `merged_at=2023-09-05T05:46:17Z`，SHA `921772104ba2219bfdc2b2980d05ebc0aa0c92a4`，[#2901](https://github.com/ggml-org/llama.cpp/commit/e36ecdccc8754783f93ad3ac8a09e540101f2ca0)的主线提交字段为 09-04 19:26:24Z（北京 09-05）。[35938ee](https://github.com/ggml-org/llama.cpp/commit/35938ee.patch)仅改 CPU BLAS 分支的宿主线程上限（非 GPU BLAS、批至少 32 时，从 1 变为最多 4），无新的执行机制或性能对照；[2ba85c86](https://github.com/ggml-org/llama.cpp/commit/2ba85c86.patch)仅重排 Falcon CLI 的参数说明/空白，`ftype` 选项和默认未变。
- 权重补检：[Qwen-7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[Qwen-7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)与 [Qwen-VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)返回 30、36、50 条可见修订，仅第三个切片有窗内卡片。[09-05 新卡](https://huggingface.co/Qwen/Qwen-VL-Chat/raw/0eecbfae27b784c8d5e69b1d497d3589874565a8/README.md)与[前一版本卡片](https://huggingface.co/Qwen/Qwen-VL-Chat/raw/96a960aacb911cd09def34dc679bdb81f60e6110/README.md)逐行仅 `logo.jpg` 改 `logo_vl.jpg`，未改变制品或评测。
- Meta/FAIR [实际第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)由 09-06 跳 09-03，代替首批第 25 页实际不到位的查找。

## 停止范围

本窗为北京时间 09-05。以下为官方入口和 [Wayback Availability](https://archive.org/wayback/available) 的定点停止记录（按该日 08:00Z 请求）；返回的是抓取时间，不是原文发布时间。现行入口、带日期的组织/项目替代入口及原目录的邻日存档已经分开核对。

| 来源 | 当窗和替代路径停止点 | 恢复条件（均须确认是本窗） |
| --- | --- | --- |
| Google Research | [月档](https://research.google/blog/2023/09/)与 [DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)已按目录标日核题；现行 [Publications](https://research.google/pubs/)不是可按该日回放的目录，另按具体日期及 language model / reasoning 官方域名补检；[最近抓取](https://web.archive.org/web/20230830223242id_/https://research.google/pubs/)可回放 Publications 页面及长期分类链接，不能覆盖当窗上架变化 | 带公开日期的当窗 Publications 切片，或可核具体条目的官方原论文及发布说明 |
| Anthropic | [现行新闻](https://www.anthropic.com/news?subjects=alignment)邻项 [Claude Pro](https://www.anthropic.com/news/claude-pro)是 09-07；[最近 Research 抓取](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)可回放主题和筛选框，但不是本窗逐日目录 | 当期 Research 日期切片或直接作者正文 |
| DeepSeek | 作者 DeepSeek-Coder 仅返回后来工程；Availability 的官网近邻 20231107151928，晚于本窗 | 可核本窗公开时间的官方技术正文/制品 |
| Moonshot | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-04T16%3A00%3A00Z&until=2023-09-05T16%3A00%3A00Z)的 `refInfo.currentOid=4501715f7ca55f891990701e91a8bc58b37a7656`，`commitGroups=[]`；现行 Kimi Blog 无该历史日，官网近邻 20231210230844。早期误填的 `main` 无 `currentOid`，不作为证据 | 早期部署站点存档或当窗作者发布 |
| 智谱 | ChatGLM2 主线定界 09-04 与 09-11；首查 Research 路径最近抓取 20260628180638，不等同当年 Research | 当期 Research/平台带时间的正式技术记录 |
| Seed | 2023 英文论文接口 11/11、技术博客 type 2 英文返回空；Research 近邻 20250427134132 | 可核本窗的技术博客正文或发布制品；不从空 API 推断无发布 |
| ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-04T16%3A00%3A00Z&until=2023-09-05T16%3A00%3A00Z)的 `refInfo.currentOid=c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`，`commitGroups=[]`；千帆无该历史日，研究博客近邻 20250630092452。不用 `main` 空路由作证 | 当窗官方研究页或平台发布正文 |
| MiniMax | 官方 Blog 返回现代条目；可定位最近抓取 20260601015052，非同期 | 当期官方技术正文、作者版本或制品 |

不把外部缺口当日覆盖通过，不用于正面证据、Books、性能或无遗漏断言；定点重开 [日报 §2](../../06/README.md#2-来源覆盖)对应行。腾讯混元不访问。
