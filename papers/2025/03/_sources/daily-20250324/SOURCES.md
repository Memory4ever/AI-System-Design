# 2025-03-24 Daily：原始来源和停止位置

作者 Harvey，唯一窗口为北京时间 2025-03-23。每条仅说明实际读到的官方切片；没有对应时间边界或原件的目录，不据此归零。候选和具名排除见 [DISCOVERY](DISCOVERY.md)。

## 可读的官方切片

| 来源 | 实际入口与停点 |
| --- | --- |
| OpenAI | [Research Index 原样回放 04-06 19:24:31Z](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/)（[原件](raw/openai-research-20250406192431.html)，245,257 B），域内的图像发布及 system-card addendum 03-25 之后向前到 03-21 Affective Use Study 和 03-20 Audio。另独立解析 [官方 RSS](https://openai.com/news/rss.xml)（[原件](raw/openai-news.xml)）：1,434 条原始 item，提交本窗日期筛选为 0；03-21 的 Affective Use Study 为北京时间 18:00，03-24 18:00 的 Leadership Updates 是窗外非技术条。仅指这些可见切片，不签全站。 |
| Qwen | [官方目录 p3](https://qwenlm.github.io/blog/page/3/)（[原件](raw/qwen-blog-p3.html)），03-06 QwQ-32B 后是 03-24 Qwen2.5-VL-32B，再到 03-27 Omni／03-28 QVQ-Max；只读和本窗边界有关的发布。32B 的[官页原件](raw/qwen25vl32b.html)明确落在次日第 4 秒。 |
| DeepSeek | [官方 API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24) 跳跃自 01-20 至 03-24；[发布者资产 API](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3-0324)（[原件](raw/deepseek-0324-model.json)）核 03-24 创建字段，非严格首发时分。只签日志及具名模型。 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog)（[原件](raw/kimi-platform.html)，13,388 B）有 03-03 Moonlight 与 04-07 调整；[官方日志](https://platform.kimi.com/blog/posts/changelog)两侧 02-17／04-07；官仓无给出该自然日的技术发布目录，不扫组织提交史。 |
| Seed | [官方 2025 论文类型、升序 token=20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)（[40,489 B](raw/seed-2025-paper-page20.json)）与[类型 2 升序首屏](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0)（[33,757 B](raw/seed-2025-type2-first.json)），请求语种为 `x-tt-locale: en`。读 `ArticleMeta` 的 `PublishDate` 与原文链接。前者 03-22 ID 243、03-24 ID 246，后者 03-12 ID 2427 与 04-14 ID 2129/2437；两个实际日期区间均未列本窗卡片。官方[现行前沿博客](https://seed.bytedance.com/en/blog_list/frontier-research)（[原件](raw/seed-blog-frontier.html)）不是 2025-03 的完整历史。 |
| 小米 MiMo | [小米官方技术开源目录](https://tech.mi.com/opensource)记首个公开推理模型在 2025-04，[发布者 API](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)（[原件](raw/mimo-7b-model.json)）的资产创建时间为 `2025-04-29T23:41:27.000Z`（北京 04-30）。用于注册的 MiMo 研究线，不扩大到小米全部研究，也不把资产创建时间当公开时分。 |
| arXiv | [DISCOVERY §2](DISCOVERY.md#2-代表排除与时钟反证)保存官方日程、CDX 和三个完整榜首尾。北京时间 03-23 等于 EDT 周六 12:00 至周日 12:00；官网例行批次发生时刻在本窗外。窗内 CDX 均为同一 digest，取回的一份窗内原页实际是 03-21 旧榜；另两份窗外原件夹住切换。未将旧榜和后一天榜送筛，不用投稿时间、RSS 生成时刻或周日字样代替公告。 |

## 部分可读及外部保留

| 来源 | 实际可见范围、缺口与重开依据 |
| --- | --- |
| Anthropic | [Research 03-25 06:09:23Z 原样回放](https://web.archive.org/web/20250325060923id_/https://www.anthropic.com/research)（[原件](raw/anthropic-research-20250325060923.html)，351,394 B）实到概览和导航，非带日期列单；不重试已知限流原样响应。官方 [News 切片](https://www.anthropic.com/news?subjects=alignment)和具名原件的相邻技术项为 [03-20 Web Search](https://www.anthropic.com/news/web-search)、03-27 Economic Index／[Interpretability](https://www.anthropic.com/research/tracing-thoughts-language-model)。News 不补成 Research 历史全覆盖；只凭当期可定日 Research 清单或具名同窗官稿重开。 |
| Google AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)（[原件](raw/deepmind-publications-p3.html)）在 03-11 Gemini Embedding 与 03-24 Gensors 之间没有本窗条；Gensors 约束在[精确旧稿](DISCOVERY.md#2-代表排除与时钟反证)身份。Google Research [03 月 Blog](https://research.google/blog/2025/03/)（[原件](raw/google-research-blog-202503.html)）近窗 03-21 用模型研究脑语言表示（主题排除），其后 03-31。精确 `research.google/pubs/` [03-23 至 03-27 CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20250323&to=20250327&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode&collapse=timestamp:8)（[原始响应](raw/google-pubs-cdx.json)）为 `[]`；不当作 Pubs 零条。重开需要可定日当期 Pubs 或具名官稿。 |
| Meta / FAIR | [FAIR Publication p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)（[原件](raw/fair-publications-p9.html)）近窗 03-17 reWordBench、03-24 Data Taggants；另实际读 [Meta Blog p5](https://ai.meta.com/blog/?page=5)（[原件](raw/meta-blog-p5.html)）的 03-18 SXSW、03-26 Cornerstone XR，列表并非严格顺序。所读切片未见当窗技术稿；若有可定日旧 Research 原档或具名同窗原件只复开对应项。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)（[原件](raw/zai-research.html)）当前首屏止于 GLM-ASR-Nano 日期附近，有“查看更多”，不等于历史已读完；[GLM-4 官仓 News](https://github.com/zai-org/GLM-4#news)具名 04-14 的 GLM-4-32B 在窗外。需要当期可定日 Research 分页或具名官方技术原件，现首屏不支撑归零。 |
| 百度 ERNIE | [现行 Research](https://ernie.baidu.com/zh/research/)（[原件](../../../07/_sources/daily-20250707/ernie-research.html)）正文卡片最早到 06-30 ERNIE 4.5 开源；注册旧博客不提供本窗旧列表。官方 [4.5/X1 03-16](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)、[Turbo 04-25](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda)为两侧已知事实。只凭可定日旧技术目录或具名同窗官方原件重开。 |
| MiniMax | [官方英文 Research](https://www.minimax.io/blog)的现行列表及[中文技术博客](https://www.minimaxi.com/blog)（[原件](raw/minimax-blog-cn.html)，实际跳 `minimax.cn/blog`）不构成本窗列表；中文目录见 01-15 MiniMax-01 而非连续 03 月覆盖。[Agent Tech Blog](https://agent.minimax.io/docs/techblog)转现行 Code Research；仅定点核 [Speech-02](https://www.minimax.io/news/speech-02-series) 为 04-02。重开条件为当期旧技术列表或具名同窗官方原件。 |
| 混元 | 用户暂停，未发出请求，也未查替代入口；仅用户解除时定点重开。 |

## 按需触发

唯一实际触发 **SRC-TENSORRT-LLM**，读 [#2978 正式合入原件](raw/tensorrt-2978.html) 与 [必要版本代码](DISCOVERY.md#1-先交非作者1-个候选家族)。和只提迁移的旧线索按单一事件定点区别。Files 视图 502、.diff 403 后不重试，用官方 Git 的两个 immutable SHA 和提交路径恢复。无其他具名当窗触发；未扫描每周来源。
