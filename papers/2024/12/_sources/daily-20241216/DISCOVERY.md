# 2024-12-16 Daily｜来源与窗口证据

北京窗口 2024-12-15 日界；查询和停止只对应这个窗口。机构核查以[日报](../../16/README.md)的 14 行每日源证据为准，未扫描每周分组。Anthropic 新闻存档用正常 replay，12-13 14:38:50Z 与 12-15 20:10:24Z 两份 HTML 的相邻顶部 `publishedOn` 为 `2024-12-12T20:06:00.000Z`（Elections，12-13 北京）和 `2024-12-03T19:40:00.000Z`；日期字段不是截屏日期。OpenAI 官方频道节目 Day7 与 Day8 夹窗，Google Research 年档 12-12→12-19，Meta `publication` p10 12-18→12-12，p11 12-12→12-09；这些只覆盖其可见目录及约定主题。Seed 官方英文 `article_type=1/2` 的 `PublishDate` 和停止点、Kimi 与百度近邻记录见日报。智谱与 MiniMax 的定日模型/Agent/训练查询及现行目录不能恢复目标日原始范围；用户暂停项未查询。

## arXiv 正常日程

[2024 年在用官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)为周日–周四美国东部 20:00 批量公开，匹配两侧实际 `Showing new listings for Friday, 13 December 2024`、`Monday, 16 December 2024` 原榜。最后一批为周四 20:00 EST → 12-13 北京 09:00，下一批为周日 20:00 EST → 12-16 北京 09:00。北京 12-15 自然日没有常规公告；这不评价作者、机构正文或未列的日间渠道。

## NeurIPS 实际工作坊触发与有界去重

官方活动 `84731` ENLSP 当地 12-14 08:15–17:30；`84739` Multimodal 08:15–17:15；`84747` Adaptive FM 08:30–17:30；`84742` FITML 08:50–17:30，均为 PST，北京 12-15 `00:15–09:30` 内。只按语言模型推理/训练与多模态机制看相关题目，既不逐页扫描投稿，也不把场次视为首次公开。医学、领域应用和可操作攻防材料不跟进。部分较晚当地 12-15 workshop 属下一个北京自然日。

| 代表材料 | 当窗筛选决定与原始依据 |
| --- | --- |
| ENLSP 的 GEAR、MixAttention、Snakes and Ladders、The N-Grammys、Distributed Speculative Inference | [PMLR 正式卷](https://proceedings.mlr.press/v262/)明确 12-10 出版，列原论文书目及正文。未发现因 12-14 展示新增的具名实质修订。The N-Grammys 已有 [11-08 日报](../../../11/08/README.md)所载早稿，不反推先前日报的候选日期。 |
| ParaDecode | 作者稿 [OpenReview](https://openreview.net/forum?id=coZ0nwI78u) 由精确题目 `notes/search?content=title` 核 `readers=everyone`、`odate` 北京 2024-11-20；同核心的 ICLR early submission `IRsxTYPqhQ` 公开日更早，非当窗。 |
| Adapting Language Models via Token Translation | [FITML 原始记录](https://openreview.net/forum?id=wAhgiuIr4j) `readers=everyone` / `odate` 北京 10-10；Compression Workshop 和 AFM 的同题版本也在 11-19/20 公开。当前展示不重复。 |
| Skip Transformers / RoCoFT | [Skip Transformers](https://openreview.net/forum?id=gdMJlwTcSQ)与 [RoCoFT FITML 稿](https://openreview.net/forum?id=PVFvmVw8Zu)是确名同主题、公开 `odate` 北京 10-10 的作者稿。仅采用有效 FITML 记录判断当窗展示并非首次；不使用撤回版。 |
| Generative Adapter、BigDocs 与机构多模态演讲 | [Generative Adapter arXiv](https://arxiv.org/abs/2411.05877v1)已有更早公开，[BigDocs v1](https://arxiv.org/abs/2412.04626v1)对应 12-09 的同家族原稿。讲座摘要及演示不证明架构变化或新增对照。未遇到具名当窗可确认的新增技术正文。 |

API 路径仅查上表确名作者资料的公开状态；不查询用户暂停的单项或其镜像。用已知原件做排重即可停止，不扩到其全部引用或版本。缺口只待可明确归窗的历史原件。
