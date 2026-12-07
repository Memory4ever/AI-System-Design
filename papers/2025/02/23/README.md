# Daily Research — 2025-02-23

**规范：** V3
**窗口：** 2025-02-22 ～ 2025-02-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:10:14+08:00

## 1. 结论

本窗核实 1 个家族，完成 1 项标准审阅；已有 Books 覆盖，不改书。IBM 的 GneissWeb 说明，在相同训练 token 预算下，分片内精确去重与组合式质量过滤共同改变训练人口；省去全局聚合不等于跨分片重复已去除。初次验收后由 02-24 arXiv 公开列表发现这条早发线索，按原始日期定点补录，不重跑其他来源。RWKV-7 上海会讯没有同期可采的技术原件；Assistant-Zero 当日只有愿景和路线图。FlashMLA 与 Moonlight 的可采工件晚于北京时间 02-22。

常规 arXiv 公告流程本窗不运行。北京时间 02-22 捕获的官方清单是上一批，不能把页面抓取日、UTC 提交日或仓库创建日用作公开正文日期。机构缺页及用户暂停范围另见 §5，不用它们支持无遗漏判断。

## 2. 来源覆盖

详细的日期字段、查询和停止位置见[发现记录](../_sources/daily-20250223/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml)；倒序相邻 `pubDate` 分别为 02-21 06:30 和 02-25 10:00 GMT，夹住本窗。 | 已检查 | 无窗内 RSS 记录；不外推到所有渠道。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与[官方 Newsroom](https://www.anthropic.com/news?subjects=alignment) 的模型、Agent、可靠性切片；02-14 / 02-24 官方新闻日期夹窗。 | 已检查 | 未见窗内新发布。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 的 02-20/26 日期边界，配合 [DeepMind Blog](https://deepmind.google/blog/page/8/) 与 [Google Research Blog 2025-02 月页](https://research.google/blog/2025/02/) 5 个日期标签，定点查模型、训练、推理和多模态。 | 已检查 | 未见窗内新发布。用户暂停的单一项目及不可隔离材料不评估，不屏蔽其余 Google；科学应用按 ROADMAP 暂缓。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与 [AI at Meta Blog 第 6 页](https://ai.meta.com/blog/?page=6) 至第 7 页，02-19/28 可见日期夹窗。 | 已检查 | 此模型、训练与多模态切片未见窗内技术公告。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 倒序邻接 01-28 Qwen2.5-Max、02-25 QwQ-Max-Preview；[Publication](https://qwenlm.github.io/publication/) 与 Qwen2.5-VL 代码近窗定点。 | 已检查 | 无窗内 feed 条目；继承代码仓库只作补证。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/en/news/) 与临近的 [Open-Source Week](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)；FlashMLA 官方 Day 1 是 02-24，源码初始提交的作者日期不是公开。 | 已检查 | 未见窗内技术公开，后续开源发布不回填本窗。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见 02-17/19 旧项；[Moonlight 主支首树](https://github.com/MoonshotAI/Moonlight/commits/master/?until=2025-02-24) 和外部 #1 均为北京 02-23。 | 已检查 | 02-22 的仓库创建字段只证明仓库实体，不证明公开正文。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及明确关联或不可隔离材料；未访问、检索或找镜像。 | 受阻 | 用户暂停，见 §5，不记为零命中。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research) 初载与 p2/p6 最早至 2025-12-07，英文和旧路由未恢复到窗口；另查官方发布、GLM-4 代码近窗和 2025 年 CDX。 | 受阻 | 未恢复 02-22 官方历史研究目录，见 §5。 |
| SRC-BYTEDANCE-SEED | 官方论文 API `article_type=1` p60/p80 边界为北京时间 02-25/02-17；技术 Blog `article_type=2` p20 邻接 02-25/02-12，见发现记录的原字段和请求。 | 已检查 | 目录切片无当日条目，不推断全部外部研究。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) / [中文 Research](https://ernie.baidu.com/zh/research/) 早端为 2025-06-30；同期快照未恢复，[ERNIE 代码切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2025-02-21&until=2025-02-23) 无组，[Q1 发布披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results) 只确认旗舰 ERNIE 4.5/X1 在 03 月。 | 受阻 | 未恢复 02-22 技术博客历史目录，已知发布日期不能代替目录，见 §5。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 及[早期作者仓库](https://github.com/XiaomiMiMo/MiMo)，首批发布从 2025 年 04 月起。 | 不适用 | 本窗尚无该来源的研究发布。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、中文 Blog、Agent Tech Blog 及 MiniMax-01 仓库限窗；核 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)、[Image-01](https://www.minimax.io/news/image-01) 与 01-Director 的 01-15/02-28/03-03 官宣。 | 已检查 | 未见同窗机制首发；现行 Blog 首页不是完整历史档案。 |
| SRC-ARXIV | [目标时期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、`cs/new` 的[前一批快照](https://web.archive.org/web/20250222000517id_/https://arxiv.org/list/cs/new)与[下一批快照](https://web.archive.org/web/20250225000238id_/https://arxiv.org/list/cs/new)；12 个合同分类共用公告流程。本窗为美国东部周五 11:00 至周六 11:00 EST。 | 已检查 | 无常规公开批次，不拿提交接口或相邻清单凑本日。 |
| SRC-OPENREVIEW | 未发现本窗相关的会议公开批次或候选取证触发；指定暂停身份未查。 | 未触发 | 暂停单项不参与覆盖断言，见 §5。 |
| 表外：[Assistant-Zero 作者仓库](https://github.com/WilliamBUG/Assistant-Zero) | 查当日 README 精确快照和代码树。 | 已检查 | 只有路线图、附件及公开愿景，无可核技术增量。 |
| 表外：[RWKV 项目](https://www.rwkv.cn/docs/RWKV-Prompts/Prompt-Format) | 02-22 上海开发者大会，核作者文档、当时会讯、主支历史及会议原件入口。 | 受阻 | 没有可读的同期演讲、slides、发布说明或其确切日期；不能以已有代码、事后文档或后续论文替代，见 §5。 |
| 表外：[IBM Research](https://research.ibm.com/blog/gneissweb-for-granite-training) | 由后续 arXiv 的作者日期线索触发；对读原技术说明的公式、消融及精确发布字段与同日 [作者提交](https://huggingface.co/datasets/ibm-granite/GneissWeb/commit/afbe9e505677f89325b87263b2bcdca4513fc88c)。 | 已检查 | 作者按当地日期显示 02-21，精确字段换算北京时间 02-22；不扫其他 IBM 条目。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

| [GneissWeb：分片内精确去重与组合过滤](https://research.ibm.com/blog/gneissweb-for-granite-training) | 2025-02-22 | 数据处理的分片边界与质量筛选共同改写训练人口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 去重集合与保留策略](../../../../books/part-04-training-system/27-data.md#duplicate-detection-与-retention-policy-必须分离) |

代表性排除及受阻线索见[发现记录](../_sources/daily-20250223/DISCOVERY.md#代表性处置与重开线索)，不计入候选表或评分。

## 4. 证据与知识整合

### [GneissWeb：分片内精确去重与组合过滤](https://research.ibm.com/blog/gneissweb-for-granite-training)

作者技术说明的 *Exact substring deduplication*、*Ensemble filtering* 与 Fig. 14、Fig. 20 支持两项选择：在每个 FineWeb V1.1 快照的 shard 内精确比较子串，作为避免全语料聚合的折中；文本先经多个 fastText 信号，再由类别可读性或过度切词的规则补充，而不是要求所有信号都通过。消融在限定 Llama 架构、相同训练 token 数和作者评价任务下比较配方；不同模型、语料、shard 规则和阈值仍需单验。省去跨分片比对不等于全局无重复，训练质量对照也不等数据处理速度或普遍收益。Ch27 已分开检测集合与保留策略，并说明过滤改变人口，不追加一个配方段。

IBM 页的公开标注为当地 02-21，页面 `datePublished`、`time datetime`、`publish_at` 原值均为 `2025-02-21T20:00:00.000Z`；[作者 HF 原件](https://huggingface.co/datasets/ibm-granite/GneissWeb/commit/afbe9e505677f89325b87263b2bcdca4513fc88c) 的上传是 `2025-02-21T19:18:36Z`，两者换算均为北京时间 02-22。后续 [arXiv v1](https://arxiv.org/html/2502.14907v1) 的数据处理和主对照同核心，不重计。这里只对已核的内容和公开日期负责，不断言所有发布副本字节相同。

## 5. 缺口与下一步

以下是本窗终态保留项，均不用于候选、正面证据、Books、性能或安全结论及无遗漏断言；仅按列出的原件或授权条件重开。

- [Z.ai Research](https://www.zhipuai.cn/zh/research)：缺覆盖 02-22 的历史目录、官网 RSS 或带可核日期的官方具体发布/作者原件。现行分页只到 12 月，仓库和 API 发布说明不能证明没有论文。取得替代原件，只重开 `SRC-ZAI` 当日切片。
- [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)：缺 02-22 技术目录、同期可信快照或带日期的作者技术条目。03 月发布披露和单个代码分支不足以还原研究博客。取得原件，只重开 `SRC-BAIDU-ERNIE` 当日切片。
- [RWKV-7 上海开发者大会](https://www.rwkv.cn/docs/RWKV-Prompts/Prompt-Format)：缺当日公开的作者讲稿、可确定录制和公开时间的原视频，或带时间依据的 slides/同期官方技术发布。现有材料只支持会议日期、旧 demo 和后续论文，不支持本窗新增机制；取得此类原件，再和既有版本定点比较，不重扫会议。
- 腾讯混元整源及关联／不可隔离材料、Google/OpenReview 指定单项 `FDruZlKWUb` 及其关联／不可隔离材料：仅用户恢复对应授权后重开，不查询替代镜像，不扩大到其它 Google 项目。

窗外移交：Moonlight 作者首树和 #1 在北京时间 02-23，仅提供给该自然日的归属检查；FlashMLA 官方公开是 02-24，只在其对应次日报告按原件判断。两者均不阻塞本窗。

## 6. 复核

复核者：主会话（非本日报作者）。

结论：通过

按北京时间自然日复算公告日程，检查 14 个每日来源、实际触发和停止位置；核对 Assistant-Zero、Moonlight、FlashMLA 与 RWKV 的排除、归属或隔离。独立复核补录的 GneissWeb：使用 IBM 原始公开字段与作者 HF 工件确认当天，不按网页当地日期或后续 arXiv 搬移；逐项审阅并对读 Ch27 的现有覆盖，未改书。V3 校验通过；§5 的目录、材料和授权仍按原限制保留。
