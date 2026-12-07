# Daily 2025-01-20 — 发现、日期与筛选记录

- 目标窗：北京时间 `2025-01-19`，即 UTC `[2025-01-18T16:00:00Z, 2025-01-19T16:00:00Z)`；检查 `2026-12-02 11:40 +08:00` 起。本人只检查本窗，不引用其他 Daily/Weekly 候选，不扫每周来源。
- 项目主题：语言/多模态基础模型/World Model/VLA，数据与后训练，分布式/GPU 编译与推理，Agent/检索与评价。跨分类、机构项目页、论文和代码用论文 ID/版本或官方型号归并；建仓和普通提交不是发布。腾讯混元整源和用户指定的 Google/OpenReview 家族不进入查询或证据；安全材料仅看防御边界，不展开攻击或复现。

## 首批独立准入校准

当前拟入选：**无**。下表为首批重点复核对象；日期排除不代表技术贡献不足。

| 家族与原件 | 看到的具体贡献或范围线索 | 本窗处置 |
| --- | --- | --- |
| [DeepSeek-R1 官方发布](https://deepseek.com/en/news/deepseek-r1/) / [API 更新日志](https://api-docs.deepseek.com/zh-cn/updates/) | 后训练用大规模 RL，发布模型、蒸馏模型和推理 API；是具体模型事件，不是独立多个家族。 | 两份官方原件均标 `2025-01-20`；窗外，不为本日展开审阅。 |
| [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) | Lightning Attention 与长上下文公开模型，文本和视觉模型属于同一披露。 | 官方页面标 `2025.1.15`；窗外。 |
| [ByteDance Seed Edge](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) | 研究计划及研究方向，页面没有以新的机制、结果或对照回答一个工程判断。 | 官方标 `2025-01-23` 且为计划披露，双重排除。 |
| [Meta DINOv2 / BrightHeart](https://ai.meta.com/blog/?page=12) | 目录指向既有 DINOv2 作为医疗应用支撑；没有新基础模型机制的线索。 | 领域应用排除；对应目录卡片标 1/23，非同页其他条目的日期。 |

## 机构来源查询与止点

历史发现补检首轮用 `after:2025-01-17 before:2025-01-22` 或 “January 19, 2025” / “2025年1月19日” 配站点域与模型、推理、训练、多模态、Agent 主题；去掉用户范围外的入口。后续只解析官方档页中跨过本窗的日期区段或具名边界结果。搜索结果只负责发现，不用摘要定首发，不宣称搜索穷尽。以下按来源清单顺序，统计见报告。

| 来源 | 实际检查、停止位置与主要处置 |
| --- | --- |
| SRC-OPENAI | 从 [Research](https://openai.com/research/) 至 [Research newsroom](https://openai.com/news/research/) 首屏；Load more 未提供目标日切片。域限定技术发布补检核 [Tasks](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 的 1/14 计划任务 beta 和 [Operator](https://openai.com/index/introducing-operator/) 的 1/23 计算机操作 Agent 披露，不纳入本窗。停止于这两条日期证据；社区发帖不是官方技术发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 当前目录查 `Jan 2025`，读可用 [Engineering 的研究过滤档](https://www.anthropic.com/engineering?type=research)；1/6 [SWE-bench Verified](https://www.anthropic.com/research/swe-bench-sonnet) 与 3/20 的公开工程文章之间无该过滤档条目；过滤档不替代完整 Research 一日切片。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 只检查显示日期横跨目标日的相关标题；可用前后锚是 [Evolving Deeper LLM Thinking](https://deepmind.google/research/publications/122391/) 1/17、目录中的 VLM 评价 1/22。[Google Research Pubs](https://research.google/pubs/) 首屏加站点主题时间补检；[2025 年 1 月 Blog 月档](https://research.google/blog/2025/01/) 末尾只有 1/23 Chain of Agents、1/22 Parfait、1/16 音频合成三个卡片，读到目录尾。Blog 月档和 DeepMind 展示日期不等同于 Research Pubs 全量首次公开日志。指定家族未打开或寻求恢复。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 至 [Blog 第 12 页](https://ai.meta.com/blog/?page=12)，读取该页 1/14、1/16 到 1/22、1/23 的两段日期卡片，无本日主线继承项；[第 11 页](https://ai.meta.com/blog/?page=11) 止于 2024-12-20，确认翻页边界。不把 DINOv2 行业使用写成新模型机制。 |
| SRC-QWEN | [Blog 第 4 页](https://qwenlm.github.io/blog/page/4/) 五张卡片：1/28 Qwen2.5-Max、1/27 1M、1/26 VL，最后两张日期 1/21、1/14；已跨本窗；[第 5 页](https://qwenlm.github.io/blog/page/5/) 首卡是 2024-12-25，停止。 |
| SRC-DEEPSEEK | 官网与 [API 日期日志](https://api-docs.deepseek.com/zh-cn/updates/) 核定 1/20 DeepSeek-R1，同族 API 不重复；[1/15 App](https://deepseek.com/en/news/deepseek-app/) 为 DeepSeek-V3 的产品入口，不是本日新架构。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 当前目录和 [官方研究博客](https://www.kimi.com/blog/)；后者按日期读到 Kimi k1.5（2025-01-20）与 Mooncake（2024-06-26）。[作者仓](https://github.com/MoonshotAI/Kimi-k1.5) 定点：`/releases?per_page=3` 返回空；`/repos/MoonshotAI/Kimi-k1.5` 的 `created_at=2025-01-19T15:42:57Z` 只是建仓。未用提交或当前可见状态证明该时已有公开正文；该跨日边界与 arXiv 公告见下。 |
| SRC-TENCENT-HUNYUAN | 用户排除整源；无查、无重试、无替代入口。 |
| SRC-ZAI | [官方研究页](https://www.zhipuai.cn/zh/research) 可读目录查 `2025/01`，无匹配；再查看 [官方发布记录](https://docs.z.ai/release-notes/new-released) 的可见日期和 [官方 GitHub](https://github.com/zai-org) 当前项目索引，只有签署日期相符且涉及训练、Agent 或推理的官方事件才可使用；未恢复 1/19 的历史条目。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers) 当前页和 [Tech Blog](https://seed.bytedance.com/en/blog_list/frontier-research) 首屏；历史入口止于 [UI-TARS 作者页](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents)（1/21）及 Seed Edge（1/23）。UI-TARS 原摘要给出从屏幕到统一动作空间、反思轨迹训练，属主线但窗外；[作者仓](https://github.com/bytedance/UI-TARS) releases 空，`created_at=2025-01-19T09:04:17Z` 不等于已发布模型或论文。没有用现页代替完整历史切片。 |
| SRC-BAIDU-ERNIE | [中文 Blog Posts](https://ernie.baidu.com/blog/zh/posts/)、[Publication](https://ernie.baidu.com/blog/zh/publication/) 和 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE) 的模型/技术报告入口。只定位到 [4.5 公开模型技术披露](https://ernie.baidu.com/blog/zh/posts/ernie4.5/) 6/30 和报告封面 6/29；未将这些日期当作文心全部历史的起点。 |
| SRC-XIAOMI-MIMO | [MiMo 首页](https://mimo.xiaomi.com/)、[首代项目](https://github.com/XiaomiMiMo/MiMo) 与 [小米公司季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)；季报确认首个 MiMo 开源推理模型于 2025 年 4 月推出。报告主题是 MiMo 来源，不对小米其他 AI 项目作不存在的判断。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog) 的可见技术条目，中文档尾有 1/15；[MiniMax-01 官方发布](https://www.minimax.io/news/minimax-01-series-2) 与 [作者仓](https://github.com/MiniMax-AI/MiniMax-01) 同家族，不能重复计数。[Agent 技术博客](https://agent.minimax.io/docs/techblog) 现跳转 Code Docs，不是旧 Agent 技术全档。只确认在已恢复条目中无窗内披露，不声称有完整当日档。 |
| SRC-ARXIV | 下节，12 分类的主题层发现而非全类别题摘筛选。 |

按需：检查 [ICLR 2025 官方时间表](https://iclr.cc/Conferences/2025/Dates) 的具名 Decision Notification（1/22，Anywhere on Earth），不是 1/19 发布批次；没有其他实际触发的按需材料，不打开 OpenReview 目录或论坛，不把名单时间表当作论文首次公开证据。

## arXiv 当年规则与有界检索

核对 [2025-01-06 官方规则原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：常规周日–周四 20:00 美国东部公布，周五/周六无常规公告；2025-01-20（周一）列为美国假日，审核或延期可使公告更晚，公告之前不分配最终 ID。目标窗对应 EST `2025-01-18 11:00` 到 `2025-01-19 11:00`；常规周日公告 `2025-01-19 20:00 EST` 对应 BJT `2025-01-20 09:00`，**不在本窗**。周一假日仅作日程例外，既不能倒推到本窗，也不声称掌握实际延期批次。若早批延期或存在非例行公告，日程不能单独证明无材料。

[DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：用 `arxiv.content`、`findable` 的同一 DOI 的 `registered` 当最晚界，不能用 `created`；精确 v1 `Submitted` 结合当年最早公告日作下界。仅当整个有序区间落在一个北京时间日时可限定该日的 **arXiv 公告日**，仍不是全球首次公开证明。对不入本窗的边界样本只按需要复算，不从宽登记列表建候选队列。

| 入口 | 参数 / 停点 | 观察 |
| --- | --- | --- |
| DataCite REST `GET /dois` | `client-id=arxiv.content`，`query=registered:[2025-01-18T16:00:00Z TO 2025-01-19T15:59:59.999Z]`，`page[size]=1` | HTTP 200，`data=[]`、`meta.total=0`、`totalPages=0`，无下一页。现存登记索引的结果，不等于历史公告无遗漏。 |
| DataCite 同样查询，前侧对照 | `registered:[2025-01-17T00:00:00Z TO 2025-01-17T23:59:59.999Z]`，首 3 条；再查 `2025-01-18T00:00:00Z` 至 `2025-01-18T15:59:59.999Z`，首 1 条 | 1/17 UTC 总 737；例 `10.48550/arxiv.2501.09208` `registered=2025-01-17T02:35:23Z`，`v1 Submitted=2025-01-15T23:54:05Z`；1/18 侧总 0。只校验过滤器/日程边界，未扫描阳性页。 |
| DataCite 同样查询，后侧对照 | `registered:[2025-01-19T16:00:00Z TO 2025-01-20T23:59:59.999Z]`，首 1 条 | 总 603；`10.48550/arxiv.2501.10088` `v1 Submitted=2025-01-17T10:15:03Z`、`registered=2025-01-20T02:33:31Z`；正常下界 `2025-01-20T01:00:00Z`，整个区间在 BJT 1/20。对照不进入本窗。 |
| arXiv 官方 API | `export.arxiv.org/api/query`；`cat` 限 `cs.CL LG DC AI CV RO AR PL OS PF IR MA`（各带 `cs.`），主题为 `language model`、`foundation model`、`Transformer`、`inference`、`multimodal`、`world model`、`vision language action`、`compiler`、`agent`、`GPU kernel`；`submittedDate:[202501181600 TO 202501191559]`，`start=0,max_results=10` | HTTP 403；即使返回 0，提交窗也不能替代公告窗。 |
| arXiv 官方列表 / 历史快照 | `/list/cs.CL/2025-01-19`；代表分类月目录 `/list/cs.CL/2025-01?skip=0&show=25` 只查看标题与分组；Wayback CDX 对 `arxiv.org/list/cs.CL/new`、`from=20250118&to=20250120`、`filter=statuscode:200` | 官方日路径 HTTP 400（不是支持的归档参数）；月目录首屏仅按月标头，不能证明本日的原始公告；CDX HTTP 200、`[]`，无本段可恢复的样本。没有把整月列表当逐项队列。 |

## 具名交叉记录与去重

通过 `curl -fsSL 'https://api.datacite.org/dois/<精确 DOI>' | python3 -B scripts/arxiv_publication_date.py - --arxiv-id <ID>v1` 逐条复算。以下精确记录登记方均 `arxiv.content`、publisher `arXiv`、state `findable`；时刻为 UTC，不是实际公告时刻。

| 主身份 | 精确 v1 Submitted | 正常最早公告界 / 精确 DOI registered | 日期与处理 |
| --- | --- | --- | --- |
| [2501.09208](https://api.datacite.org/dois/10.48550/arxiv.2501.09208) | `2025-01-15T23:54:05Z` | `2025-01-17T01:00:00Z` / `2025-01-17T02:35:23.000Z` | 包络在 BJT 1/17；仅登记对照，数学组合计数题目不建候选。 |
| [2501.10088](https://api.datacite.org/dois/10.48550/arxiv.2501.10088) | `2025-01-17T10:15:03Z` | `2025-01-20T01:00:00Z` / `2025-01-20T02:33:31.000Z` | 包络在 BJT 1/20；只验证后侧批次。 |
| [Kimi k1.5 arXiv v1](https://arxiv.org/abs/2501.12599v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.12599) | `2025-01-22T02:48:14Z` | `2025-01-23T01:00:00Z` / `2025-01-23T02:35:04.000Z` | 包络在 BJT 1/23；不覆盖官方研究博客的 1/20 披露日期；后续 v2–v4 不在本窗。 |
| [UI-TARS arXiv v1](https://arxiv.org/abs/2501.12326v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.12326) | `2025-01-21T17:48:10Z` | `2025-01-22T01:00:00Z` / `2025-01-22T05:20:56.000Z` | 包络在 BJT 1/22；官方作者页显示 1/21，早于 arXiv 包络，不回填 1/19。 |

Kimi k1.5、UI-TARS 分别按官方标题和精确论文 ID 合并项目页、GitHub 与 arXiv；DeepSeek-R1 按型号合并新闻、API 事件和随发蒸馏披露，MiniMax-01 按官方系列合并中英页与作者仓。所有这些材料均为窗外，不声称已在其实际归属日审阅或去重。未形成窗内候选，因此没有候选分数、全文证据审阅或 Books 变更建议。
