# 2023-12-10 Daily：当窗机构补检

共同作者只补 12-09 BJT 的机构职责和具名触发，未更改 [首批](DISCOVERY.md) 中证实的常规榜。窗为 UTC `[12-08 16:00, 12-09 16:00)`；邻近索引仅用作恢复日期边界，不借其他日报材料。

| 源 | 实检查、范围和重开条件 |
| --- | --- |
| OpenAI | [新闻 RSS](https://openai.com/news/rss.xml)此次 Python 请求 403，curl 实返 XML 并确认 12-09 没有可见条目，近段到 12-13。CDX 有[本窗内 12-08T19:14:35Z Research](https://web.archive.org/web/20231208191435id_/https://openai.com/research)，实取 331,354 bytes、确为 Research index、定向卡无 12-09 时间字段。只能限定这两个入口；若取得日级研究正文或更完整索引定点重开。 |
| Anthropic | [早侧旧 Index](https://web.archive.org/web/20231207184211id_/https://www.anthropic.com/index)实取 200，联接旧条目且捕获明显窗前；[12-07 具名原发](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)不入本窗。当时索引精确 CDX 的 12-07～10 只返回该早侧，需本窗日期化 Research 或具名原件。 |
| Google | [Google Research 2023-12 Blog](https://research.google/blog/2023/12/)相邻卡为 12-08 与 12-10，未有 12-09 条目；[旧论文档](https://web.archive.org/web/20231210005858id_/https://research.google/pubs/)定位为窗后，不能证明窗日。DeepMind 的具名 Bellman 问题见 [首批](DISCOVERY.md)：需要本窗作者发布的同版正文，不从现目录标签或 12-13 的公告倒推。 |
| Meta | [12-08T22:08:47Z Research](https://web.archive.org/web/20231208220847id_/https://ai.meta.com/research/)在窗内，实取 244,977 bytes，精选页没有可枚举的逐日发布日。月内 [Meta Engineering](https://engineering.fb.com/2023/12/) 可见 12-06、12-19；技术文章目录不替 FAIR 研究。需同日具名原件或日期索引。 |
| Qwen | [Qwen 旧 Blog p9](https://qwenlm.github.io/page/9/)跨 2024-01-23 和更旧文章，[Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-12-08&until=2023-12-10)与 [Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-12-08&until=2023-12-10)确切日历邻段均实取 No commits；按可见博客与指定分支，不推其他制品。 |
| DeepSeek | [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-08&until=2023-12-10)主线同样实空；无同期逐日 Research，不将一仓当完整机构。需带日期的作者发布、旧目录或本窗制品。 |
| Moonshot | [Kimi 平台历史页](https://platform.kimi.com/blog/posts/changelog)现页明显晚于目标时段；其旧站 CDX 仅定位窗后 12-10T23:08Z 的根捕获。缺当期能分时的确切模型/平台公告。 |
| 混元 | 按用户授权保持暂停，未访问或绕行。 |
| 智谱 | [ChatGLM3 日历切片](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-08&until=2023-12-10)实返无提交；Research exact CDX 先 503 后 200 空。需本窗原站版本或具名研究制品，不用空仓置零。 |
| Seed | [2023 US 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实返 11/12，靠窗实际对象为 PixelLM（12-04 BJT）与 Vista-LLaMA（12-12 BJT）；不由可见日期间隔推缺失对象归属。需有标题和日级时间的缺对象及同期 CN/博客记录。 |
| 百度 | [千帆 12 月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)12-08 后下一条 12-13；[官方 ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-08&until=2023-12-10)实际没有提交，旧 ERNIE Blog 目标范围 CDX 200 空。只以同期公开研究原件补研究渠道。 |
| MiMo | [小米正式披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)给首个 MiMo 推理模型 2025-04，历史全月同一品牌事实可复用；不泛称小米无其它研发。 |
| MiniMax | [中文站第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh)实返五条，末条 2024-10-23、`hasMore=false`；旧博客 CDX 先 503 再 HTTP 200 空。需 2023-12-09 可证公开的称名技术正文，或完整同期目录覆盖。 |
| llama.cpp | 具名触发已核：GitHub [Mixtral #4406](https://github.com/ggml-org/llama.cpp/pull/4406) 原查询返回 `created_at=2023-12-11T10:35:42Z`，`merged_at=2023-12-13T12:04:25Z`，均窗外；官方 PR 日期过滤亦实返该项。它不是 Mistral 12-08 BJT 的权重预告，主线 12-09/10 两条提交均在本窗外。不因后续已实现而重归当日。 |

上述覆盖而没有找到通过准入的相关原件，不是从空响应推全站零。未写 Books。页面形状/当前渲染限制不作证据结论，保有边界的入口无须重复抓。
