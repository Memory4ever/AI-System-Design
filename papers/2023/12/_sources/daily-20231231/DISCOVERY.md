# 2023-12-31 Daily：周末发现与首批准入

窗口：2023-12-30 BJT（UTC `[12-29 16:00,12-30 16:00)`）；检查 2026-12-09T22:40:47+08:00。

## 常规 arXiv 公告

- [2023-12-19 同期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)说明周五 ET 无常规公告。它解释 12-30 BJT 常规公告预期，不代实际记录。
- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231230&to=20231230&output=json&filter=statuscode:200)成功；UTC 05:00 附近无回放，选其两侧的 [03:52:55Z](https://web.archive.org/web/20231230035255id_/https://arxiv.org/list/cs/new) 和 [07:31:32Z](https://web.archive.org/web/20231230073132id_/https://arxiv.org/list/cs/new)，并取近右界 [15:48:07Z](https://web.archive.org/web/20231230154807id_/https://arxiv.org/list/cs/new)，都是实际 HTTP 200，三栏标题均 Fri, 29 Dec 23。首末快照编号和 ID 顺序一致，止于 #754。只就已恢复的 CS 常规批次判无本窗新榜；不重筛旧 754 条，不推断全部 arXiv、站外或例外事件。
- [DataCite 本窗 query](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-29T16%3A00%3A00Z%20TO%202023-12-30T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) HTTP 200 及 `meta.total=0`；只是同命名空间窗内登记回证，不将登记结果当公开日。

## 代表排除与当日机构边界

- [ChatGLM3 主支日切](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-12-30&until=2023-12-31) 的本窗 [6d3a5c7 原补丁](https://github.com/zai-org/ChatGLM3/commit/6d3a5c749804f8cf9ddd68858f2332f2ba00e81c.patch) HTTP 200、原字段 12-30 13:24:37 +08:00。代表排除：为现有聊天/embedding demo 增加本地模型路径和 Compose 配置，整理依赖；未见新权重格式、流式调度、身份校验或资源隔离机制。实际容器未跑。另两个临近条目在 BJT 12-31/01-01，不移入窗。
- 主项目 [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-12-30&until=2023-12-31)、[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2023-12-30&until=2023-12-31)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-30&until=2023-12-31)时间过滤 200，均显示 No commits；只说明指定分支和日切，不代 release、模型更新或当日研究公告。另 [千帆官方逐日表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)的 12 月最高已列日期 12-29；格式字段和移动端测试不在本窗。旧 ERNIE 研究入口另行核。
- [Seed 2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) `x-tt-locale: US` 本窗查到 11/12 对象、`has_more=false`；最新 Vista-LLaMA 为 BJT 12-12，实际对象均无 12-30。type=2 同头无博客记录，不以它推出站外或 CN 零命中，保留差额和历史博客缺口。
- [Google Research 2023-12 博客原月档](https://www.research.google/blog/2023/12/)最新 12-22 年度回顾；[DeepMind 博客历史页](https://deepmind.google/blog/page/10/)跨 2024-01 至 2023-11，12 月的最新关联年度回顾也重合，不是 12-30 研究发布。博客范围已跑，不能代论文目录。
- [小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)和[技术开放目录](https://tech.mi.com/opensource)证首个 MiMo 推理模型发布在 2025-04，因此 MiMo 来源对本窗不适用，不泛指小米研发。

## 当日机构补检与停止点

补检时间 2026-12-09 22:46–22:49 BJT。初次七个 exact CDX 503 为暂态。复跑同一 UTC 12-27～30 区间和 HTTP 200 过滤，Anthropic index、DeepMind discover/blog、Meta blog、MiniMax 根、旧 ERNIE blog 五条精确路径均 HTTP 200 空；只能限定这些路径。另两条均重放 HTTP 200，但不覆盖本窗：

- [OpenAI 12-27 Research 索引](https://web.archive.org/web/20231227091543id_/https://openai.com/research)解压后可读，含 12-14 Weak-to-Strong Generalization；不能代替 12-30 的日级索引。[现行官方 RSS](https://openai.com/news/rss.xml)按原 pubDate 转北京时间实扫 1,450 条，窗两侧为 12-14 和 01-04，本窗无记录；官网另有不在这个 RSS 邻段内的 [12-18 Preparedness Framework](https://cdn.openai.com/openai-preparedness-framework-beta.pdf)，因此 RSS 只用于有限范围，不外推全 Research。
- [Moonshot 12-28 官网](https://web.archive.org/web/20231228091042id_/https://www.moonshot.cn/)只有约 1 KB HTML 壳，未见文章索引和日期。[Kimi 官方变更](https://platform.kimi.com/blog/posts/changelog)最早 2024-04-30；[作者 GitHub](https://github.com/orgs/MoonshotAI/repositories)可查，但未恢复 2023-12-30 同期技术记录。

其余可用的官方窄范围结果：

| 来源 | 实查范围、边界和代表材料 |
| --- | --- |
| Anthropic | [Research](https://www.anthropic.com/research)和 [News](https://www.anthropic.com/news)返回当前目录；[sitemap](https://www.anthropic.com/sitemap.xml) 613 项，修改时间不是首公开。定点正对照 [Discrimination](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)为 12-07，窗外。当前页与 exact CDX 空都不支持 12-30 整站零。 |
| Google | [Google DeepMind Publications 第 7 页](https://deepmind.google/research/publications/page/7/)直接跨本窗，页面所列相邻日为 12-25 与 01-04，未列 12-30。[Google Research Publications](https://research.google/pubs/?year=2023)的服务端返回仍为无年份缩减的 11,905 条目录，不能作逐日命中判断；本窗相邻 UTC 两日期的 [Google Publications exact CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20231229&to=20231230&output=json&filter=statuscode:200) HTTP 200 返回空。博客边界见上，只剩 Google Research 论文日证。 |
| Meta | [Research](https://ai.meta.com/research/)返回现行产品研究页，官方检索第 9 页仍以较新的出版卡为主，目录入口未恢复 12-30。定点正对照 [Audiobox 官方研究条目](https://ai.meta.com/research/publications/audiobox-unified-audio-generation-with-natural-language-prompts/)显示 12-11，窗外。 |
| Qwen | 核 [英文 sitemap](https://qwenlm.github.io/en/sitemap.xml) 53 项及[中文 sitemap](https://qwenlm.github.io/zh/sitemap.xml) 47 项，无 2023-12 `lastmod`，该字段不作为首次发布时间。主仓 Releases 无条目；Qwen、[Qwen-Audio](https://github.com/QwenLM/Qwen-Audio/commits/main/?since=2023-12-30&until=2023-12-31)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-12-30&until=2023-12-31)指定分支日切显示无提交。另实扫作者分发 [72B-Chat](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main) 12 条、[72B](https://huggingface.co/api/models/Qwen/Qwen-72B/commits/main) 15 条、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main) 50 条和 [Audio-Chat](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main) 7 条；按原 UTC 字段切本窗均无改动。 |
| DeepSeek | [DeepSeek-LLM Releases](https://github.com/deepseek-ai/DeepSeek-LLM/releases)无条目；LLM 和 [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-12-30&until=2023-12-31)指定分支日切均无提交。作者分发 [67B-Chat](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-chat/commits/main) 7 条、[Coder 33B Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-33b-instruct/commits/main) 27 条，本窗无改动；[现站](https://www.deepseek.com/)不提供这一天的研究索引。 |
| 智谱 | [官方 Research](https://www.zhipuai.cn/zh/research)与[现行发行说明](https://docs.z.ai/release-notes/new-released)均为当前目录；未从中得到 2023-12-30 日级记录。唯一此日具名制品差分是上面的三文件 ChatGLM3 示例，检查了原始 patch，不作运行或安全承诺。 |
| 百度 | [现站 ERNIE 研究](https://ernie.baidu.com/zh/research/)可读日期实际停在 2025-06-30，旧精确路径无捕获。千帆逐日表与原仓分支已核，只剩旧 ERNIE Research 日证。 |
| MiniMax | [英 Blog](https://www.minimax.io/blog)和[中 Blog](https://www.minimaxi.com/blog)实际可读列表分别止于 2025-10-27、2025-01-15，[IR 列表](https://ir.minimax.io/news-events/new-releases)首屏止于 2026-08-26，[Agent 入口](https://agent.minimax.io/docs/techblog)迁移至 Code Research；都不是 2023 日档。[发行人技术回顾](https://www.minimax.cn/news/%E9%80%9A%E7%94%A8%E5%A4%A7%E6%A8%A1%E5%9E%8Babab65%E7%B3%BB%E5%88%97)把 abab 6 发布置于 2024 年 1 月，不采作本窗。 |

中英文日期限制加模型、训练、推理和技术发布关键词，只用于定位具名原件；未找到另一个符合贡献门的窗内材料，不把搜索未命中视为清单全覆盖。无评测轮次、会议新公开、兼容性或系统机制增量引出其他按需源；混元维持暂停，不用 Catchup。
