# 2026-08-17 Daily：2026-08-16 自然日补查依据

## 1. 窗口与冻结记录

- 本次新材料仅检查北京时间 2026-08-16，自 UTC `2026-08-15T16:00:00Z` 起，至 `2026-08-16T16:00:00Z` 前。2026-11-21 19:37–19:53 BJT 执行；执行时刻不作纳入条件。
- [补查前原稿](baseline-before-supplement-20261121.md) 与启动 README 的 SHA-256 同为 `2f2c83508c47159d09dee55b725ca025f5b612d609197ebae275f7bb053b3515`。原窗 08-16 09:00 至 08-17 09:00、16 条原候选完整表行及 §4 原证据保留；原 §5–6 才是六处 Books 已落地的历史最终结论。08-17 08:00 公告在原滚动窗内，不进 08-16 新窗口。
- 日源严格限定模型/多模态/后训练、训练推理基础设施和 Agent 机制；日期精确归属只核拟入选或有区分价值的具名线索。未扫描每周来源。本日原始来源检查实跑，不复用邻日的零覆盖结论；普通 GitHub REST 请求限流（403、core `x-ratelimit-remaining: 0`），不要用该空结果证明源无发布。Qwen 的候选实际用公开 tag 原件与 Git 历史验证，其他 GitHub 入口仅取可见普通项目页面。

## 2. 每日源检查轨迹

| 来源 | 入口、实际范围与停止位置 | 窗内判断 / 边界 |
| --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 与 [News RSS](https://openai.com/news/rss.xml)。读 RSS 1,421 条的 `pubDate` 日期字段，过滤上述 UTC 半开区间；邻界为 08-13 11:00Z Builder’s Guide 和 08-17 03:15Z Policy、05:30Z Defender’s Window。 | RSS 窗内 0；08-18 的研发安全公告不移入本日。 |
| SRC-ANTHROPIC | [Research Publications 可读存档](https://www.anthropic.com/research?hsLang=en) 日期段穿过 08-18 科学应用 → 08-13 Multiagent → 08-12、08-10；另查 [Alignment Science](https://alignment.anthropic.com/) 八月目录及 `anthropic.com` 窗前后主题定点。 | 不把暂缓科学应用、安全转述或较晚更新当同日机制正文；未见具名窗内源事件。 |
| SRC-GOOGLE-AI | [DeepMind News 第 2 页](https://deepmind.google/blog/page/2/) 的 7 张八月卡逐个打开原文；Omni 1.1、double-blind evals、Transcribe、游戏研究、Gemini 3.7、Sign Language、WeatherNext 分别可见 08-27、27、26、21、13、12、06（保留原站日期口径）。[Model Cards](https://deepmind.google/models/model-cards/) Gemini 3.7 Flash 08-13 原卡；[Google Research RSS](https://research.google/blog/rss/) 100 条的相邻项为 08-12 09:51Z parametric factuality、08-17 10:34Z 领域应用，补窗 0。[Publications](https://research.google/pubs/) 与 DeepMind Publications 的模型/系统主题定点检索。 | 不用年份目录或卡片的月份补造日期；天气研究出范围，正文日期也不落本窗。 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) 和 [AI Blog](https://ai.meta.com/blog/) 可见模型、训练、开源条目（列表混排，不能按某一行宣告跨窗）；[Newsroom 8 月档](https://about.fb.com/news/2026/08/) 两页可解析日期字段跨 08-12 → 08-18；另查 Glimmer [作者制品历史](https://huggingface.co/api/models/meta-models/Muse-Glimmer-30B/commits/main)。 | Glimmer 不是 08-16 正文/权重发布；不把新闻档或作品的更新字段外推为完整 FAIR 索引。 |
| SRC-QWEN | [旧 Qwen 首页](https://qwenlm.github.io/) 指向新站；核 [英文目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)、[中文目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN) 各 41 条的 `extra.date`，两侧为 08-03 Max 与 08-26 Flash-Next。查 [Qwen3.8 作者仓](https://github.com/QwenLM/Qwen3.8) News、[27B 制品历史](https://huggingface.co/api/models/Qwen/Qwen3.8-27B/commits/main)，再查 [Qwen Code 精确版本](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260816.5677823abb) 与 [发布登记](https://registry.npmjs.org/%40qwen-code%2Fqwen-code)。 | 一项同日发布家族准入（nightly 历史分支），另一预览制品不重复入选；27B 是 08-14。 |
| SRC-DEEPSEEK | [官网 Research](https://www.deepseek.com/) 的 V4 家族与 [API 更新](https://api-docs.deepseek.com/updates/) 相邻明确公告 08-13 GA → 08-21 Vision。 | 16:00 UTC 生效的费用是次日 BJT，且无独立正文。 |
| SRC-MOONSHOT | [开放平台 Blog](https://platform.kimi.com/blog) 可见至 2025-11，另核 [Kimi Research](https://www.kimi.com/blog/) K3 07-16 → K3.1 10-24、[Kimi-K3 作者仓](https://github.com/MoonshotAI/Kimi-K3)、[Kimi Code 日志](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html) 0.36.1（08-14）→ 0.37.0/0.37.1（08-18）及 npm `time` 的同日切片。 | Kimi Code 正常公开渠道无 08-16 制品；不以源码提交、第三方配置或后续测评替代官方发布。 |
| SRC-TENCENT-HUNYUAN | 既有快照的原滚动窗说明只保留历史依据。[腾讯混元 GitHub](https://github.com/Tencent-Hunyuan) 及 [T1 独立项目 release](https://github.com/Tencent/llm.hunyuan.T1/releases) 可见范围未发现同日具名正文。 | 动态 Research“全部”保持既有停止，不重访、不绕行；公开项目只证各自，不代替历史目录。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 及 [官方发布](https://docs.z.ai/release-notes/new-released) 核 08-14 GLM-5.3 → 08-26 GLM-5.3-Flash；[zai-org](https://github.com/zai-org) 可见模型条目。 | 第三方 08-16 数据表不是首次公开；不读操作性安全评估方法。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers) 1–20/278，按新→旧直到 08-18 Chain-of-Experience / 08-12 Harness-IF / 08-06 GST-Bench 越过窗起点；[ByteDance-Seed](https://github.com/ByteDance-Seed) 可见官方项目。单独 [Blog](https://seed.bytedance.com/en/blog) 没有可读历史列表。 | 可见技术论文目录在本段无条目，独立历史 Blog 未恢复，不认作零覆盖。 |
| SRC-BAIDU-ERNIE | [Blog 落地页](https://ernie.baidu.com/blog/zh/)→[Research 资料](https://ernie.baidu.com/research/) 的 All 列表（从 11 月主线研究跨到 5 月 5.1、4 月 Image）；[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 独立发版页只有 ERNIE 4.5 旧公开条目。 | 可见日期序列与具名版本无同日主线事件。 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/) 15 张重点技术卡及 [V2.5](https://mimo.xiaomi.com/mimo-v2-5)、[Full-pipeline inference](https://mimo.xiaomi.com/blog/mimo-v2-5-inference) 的具名原文；[XiaomiMiMo](https://github.com/XiaomiMiMo) 和 [MiMo-Code releases](https://github.com/XiaomiMiMo/MiMo-Code/releases) 可见版本。 | 无具名同日线索；主页重点卡不等于有界历史日期索引。 |
| SRC-MINIMAX | 英文 [Research](https://www.minimax.io/blog)、中文 [技术博客](https://www.minimax.cn/blog) 的时间跨界含 08-13 Music 3.0 与 07-31 H3；[MiniMax-AI](https://github.com/MiniMax-AI) 可见项目；[Agent Tech Blog](https://code.minimax.io/docs/techblog) 最早可见 09-19。 | Music 3.0 是旧事件；Agent Blog 的 08-16 历史切片仍缺，不从 09-19 倒推不存在。 |
| SRC-ARXIV | 官方公告规则、BJT 窗 DataCite `arxiv.content` 登记与创建、前后阳性对照、提交日混淆的具名材料，见下文。 | 常规批次和可见登记异常为零；不外推所有实际公开或非 v1 修订。 |

具名按需：IJCAI-ECAI 的 08-16 SAFER workshop 由会议日程触发，只查指定 workshop 与本日正文变化；不把 974 篇主会档转换为待办。未出现注册表内会议论文批次、评测轮次、协议或系统发布的进一步具名触发。辅助查询用 `August 16, 2026`、`2026-08-16` 与窗前后日期限制，按 LLM/Transformer/MoE、推理/kernel、训练、Agent/安全、世界模型/VLA 等主题补检；搜索结果只作线索，未按宽索引逐项审阅或视为全量召回。

## 3. arXiv 周末批次证据与具名反例

[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)规定周日～周四纽约时间 20:00 常规公告。08 月 EDT，20:00 已是次日 08:00 BJT；星期六 08-15 纽约晚无常规批，星期日 08-16 纽约晚的批次已经是 08-17 BJT。查询使用官方 `https://api.datacite.org/dois`、`client-id=arxiv.content` 和 `page[size]=1`，将 `created`、`registered` 分别按相对各 BJT 日的 UTC 16:00 前一日/当日边界切片；毫秒精度的上界写作 `15:59:59.999Z`。读取 `meta.total`，0 页不再分页，两个非零日只取首条正对照，无须扫相邻全日。

| 北京时间日期 | created / registered | 首条登记正对照（UTC，findable） |
| --- | --- | --- |
| 2026-08-14 | 1,242 / 1,242 | `2608.13293` created `2026-08-14T02:13:19Z`；registered `2026-08-14T02:13:20Z` |
| 2026-08-15 | 0 / 0 | 无；旁对照 |
| 2026-08-16 | 0 / 0 | 目标切片；[created](https://api.datacite.org/dois?client-id=arxiv.content&query=created%3A%5B2026-08-15T16%3A00%3A00Z%20TO%202026-08-16T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)、[registered](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-15T16%3A00%3A00Z%20TO%202026-08-16T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) |
| 2026-08-17 | 988 / 988 | `2608.14539` created `2026-08-17T02:01:52Z`；registered `2026-08-17T02:01:53Z` |

切片是跨分类、跨领域 DOI 记录数，不是候选数；原报告 419 为该次主题及分类研究的去重基数，两者不能替换。定点核原代表 `2608.13573` 登记 `2026-08-17T01:39:40.000Z`；它未落补窗。不把 DOI 未索引、登记可能延迟、异常手工公开或沿用同一 DOI 的修订判为绝对不存在。主题补检的具名 arXiv 线索是后述两个 Sunday submission 与一个早批防御线索；不扫描整个月分类或全量积压池。

| 身份 | 实际证据 | 判断 |
| --- | --- | --- |
| [Ask to Be Sure v1](https://arxiv.org/abs/2608.15949v1) | v1 提交 08-16；`arxiv.content`、`findable`，registered `2026-08-18T03:28:20.000Z`；完整摘要为按推荐熵降构造交互奖励，在 INSPIRED/ReDial 上比较。 | 周日纽约提交按规则最早北京 08-18 08:00，最晚登记同日；不归 08-16。摘义只供真归属日的定点初筛，不作本窗候选。 |
| [MistyPilot v1](https://arxiv.org/abs/2608.15549v1) | v1 `2026-08-16T05:45:16Z`；`arxiv.content`、`findable`、registered `2026-08-18T03:19:16.000Z`。完整摘要为社交机器人任务路由、传感器事件技能、状态复用和有限部件测试。 | arXiv 包络落 08-18；作者同日标注的简短 workshop 演示视频不是技术正文，不把视频新日期赋给论文。3 月同名早期框架是否同家族，留真归属日而不先认定重复。 |
| `2608.09867` 的防御日期线索 | [精确 DOI 元数据](https://api.datacite.org/dois/10.48550/arXiv.2608.09867) 的 `arxiv.content`、`findable`、registered `2026-08-11T04:05:08.000Z`，v1 `2026-08-10T17:24:50Z`，最早常规 08-11 08:00 BJT。 | 原论文 arXiv 日期 08-11；所谓 08-16 另有独立复核，其作者索引只标本地日期、第三方归档并不一致。二者不是单一首发。仅有复现线索，未有可安全核验的新防御版本、有效性条件或明确设计变化；排除，不取得或转述操作性材料，也不推断任何部署的安全状态。 |

## 4. 首批准入校准与标准证据

### Qwen Code：同一发布家族的两项制品，只有 nightly 带入候选机制

`@qwen-code/qwen-code` 登记 `time` 的目标日切片共有两个版本：nightly `0.21.11-nightly.20260816.5677823abb` 为 `2026-08-16T00:46:40.177Z`，preview `0.21.12-preview.5` 为 `2026-08-16T00:47:16.280Z`。两个 GitHub release 入口各显示 16 Aug 00:47/00:48。稳定 `0.21.12` 为 `2026-08-14T16:38:10.799Z`（BJT 08-15），`0.21.13` 为 `2026-08-17T02:10:18.724Z`；稳定版说明不反证早期制品。

实际定点抓取 GitHub 上游 `v0.21.11-nightly.20260815.c396fe3d12`=`0c1ce0d8cd53fdfb3785ce3b55cc814ab677691a`、`v0.21.11-nightly.20260816.5677823abb`=`b42bd5356fc8299449603fa65f9e2418d05f10b7`、`v0.21.12-preview.4`=`245e16569251a6d097881fed90e4fb57f48ad0ed`、`v0.21.12-preview.5`=`bae6fb8353cd92fb36a4613b707d1ca135992911`。`git merge-base --is-ancestor` 对应 0/1 为包含/不包含；`git ls-tree` 再核实际制品文件。

| 证据 | 08-15 nightly | 08-16 nightly | Preview .4 / .5 |
| --- | --- | --- | --- |
| `#8817` merge `9f8f65dde043c10cb6a13ea1d4a03928d83d98dc`（08-15 10:01:49Z） | 不包含 | 包含 | 两者均不包含；两个特征文件均不存在 |
| `#9156` merge `e7a7ac1bfb806ce6c74ade16d6e403783b1f421f` | 已包含 | 包含 | 两者均不包含该 merge，不据此推断功能等价 |
| exact tag 的 `docs/design/web-shell/assistant-response-session-branching.md` 和 `packages/core/src/services/branch-points.ts` | 无 | 有，两个 blob 分别 `9f7e58a4ad6d19803c5daec1b15a444044b59092`、`3298cd2b66aaa7d92c4eb0c4666bc5b77901aed2` | 均无 |

因此此次处理的是 **历史 checkpoint 首次进入所核对的 nightly 发布轨**，不是 PR 正文首发。`#9156` 的默认拒绝变更只能作为 prior release 的防御证据，不在本日重复采用；preview .5 对 .4 的非打包改动 `ce0208b` 是应用层终端链接点击支持，复用既有 URL 范围约束，并非新执行授权或会话机制。此次初筛把 `#9156` 当作可能的同日变化，经祖先实核改为排除；`/root` 校准同意以此分层，保留一个 `2+2+2=6` 家族。

标准审阅定位：[exact source design](https://github.com/QwenLM/qwen-code/blob/b42bd5356fc8299449603fa65f9e2418d05f10b7/docs/design/web-shell/assistant-response-session-branching.md) §§1、4–5、14、18–19，[PR #8817](https://github.com/QwenLM/qwen-code/pull/8817) Why / Evidence / Risk & Scope，以及 tag 内 `packages/core/src/services/{branch-points,sessionService}.test.ts`。旧实现仍保留 from-latest 分支；历史分支只承认可验证的已完成交互回复，派生前在服务端复核未失活，构造完整后才可见。源码及测试定义覆盖完成回复、闭合工具回路、重复标识、选择历史点并排除后续记录；PR 报告 macOS、Vitest、jsdom 局部验证，未实跑生产模型 E2E、Windows、Linux 或其他文件系统。本次为源码/测试静态取证，未自行跑测试。需要写入额外状态、序列化记录与准备新 transcript，依赖可用文件系统硬链接；失败时不暴露部分新会话。它不回滚工作区/Git/外部副作用，也不提供 exactly-once 或任意遗留 transcript 恢复保证。

Books 已有覆盖：[Ch81 “Resume 的语义必须比‘有 Checkpoint’更具体”](../../../../../books/part-07-agent/81-workflow.md) 已区分 checkpoint 有效性、逻辑轮界、历史精确切片失败时拒绝、effect ledger 与状态快照；[Ch75](../../../../../books/part-07-agent/75-context.md) 说明原记录/派生摘要/可见视图不是同一事实对象。Qwen 给出这一约束的具体消费方式和局部测试，不留下必须新立的机制、改写事实或新节点；原测试范围保留在正文，不写一份产品手册进 Books。

## 5. 非候选与窗口限制

- [Trustworthy Agentic AI Roadmap / SAFER 原件目录](https://github.com/mtmaybury/SafeAgents) 的 `0. Safe Agent Roadmap Paper PDF.pdf` 在上游历史仅见 `a6a6e3dc35ed986d093a069efe22485fb5f835cf` 新增，原 commit time `2026-08-16T04:30:38-04:00`；PDF SHA-256 `0887acb3c67cee2df644c994180251f551cd4edf1051d0bd6f7e34a30dba3105`。读完整摘要与 pp.1–3 的风险定义、生命周期和三条路线；是整理治理需求、现有机制与十年里程碑，不包含能更改设计/验收决策的独立新机制或比较结果；不入选。常见指标/法规只作作者背景。公开 Git 历史加上[官方当日 workshop](https://2026.ijcai.org/accepted-workshops/)只说明该直接来源，不等于证明全球首次公开或覆盖主会论文。题名含糊的 *Identity Before Tools* 经[作者摘要](https://www.research-hub-neuroethics.net/de/publikationen)核为人本教育流程，不是 runtime 身份；其 PDF、*Control Before Consequence*、*Why Aligned Models Are Not Enough* 的早期附件已在 `ccaad43`（07-23 本地时区）进入公开仓历史。Gabbay 的 [2606.23768](https://arxiv.org/abs/2606.23768) 另有 06 月稿，不能以讨论日再算首发。主会 [Proceedings](https://ijcai.org/proceedings/2026/) 的场次信息不是正文日期；定点对照 DOI `10.24963/ijcai.2026/44` 出版 metadata 为 `2026-09`，Crossref 创建 `2026-09-16T22:01:13Z`，不推广到所有主会论文。
- 其他易混事件：Qwen3.8‑27B 的作者仓 News 报 08-14，HF 的 README 初始公开链相邻提交集中在 08-14，08-16 未出现独立新版；Gemini 3.7 Flash 的 Google [正文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/)和[卡](https://deepmind.google/models/model-cards/gemini-3-7-flash/)标 08-13，UTC/BJT 可能跨至 08-14，仍非 08-16；[GLM-5.3 Research](https://www.zhipuai.cn/zh/research)与[官方新版本记录](https://docs.z.ai/release-notes/new-released)以 08-14 公告为准；Glimmer 的 `46ac57a4502be771dc743ac85866351c5629ca71` 原 release 制品记录为 `2026-08-10T07:51:02Z`，[HF 发布报道](https://huggingface.co/blog/muse-glimmer)也标 08-10，非 08-16；[DeepSeek V4 Pro GA](https://api-docs.deepseek.com/news/news260813/)原公告 08-13，而 08-16 16:00 UTC 生效的阶梯价格是 08-17 00:00 BJT，没有新技术事件；[MiniMax Music 3.0](https://www.minimax.io/blog/minimax-music-3-0-next-generation-open-weights-production-ready-versatile-music-model)原文 08-13。
- 外部保留：腾讯混元动态 Research、Seed 独立 Blog、MiMo 历史 Blog、MiniMax Agent Tech Blog 无目标日原始目录切片；各自只以同日期、可合法获得的归档/具名正文定点重开。Meta FAIR 的非全时序目录与 arXiv 补检存在可见性边界。均不支撑“无遗漏”、正面证据、性能/安全保证或新增 Books。

## 独立终审

- `/root`：实际对照冻结稿，原 16 条全行和 §4 证据逐字保留。重新查询 DataCite 四个相邻 BJT 日，同条件返回 1,242 / 0 / 0 / 988 个登记身份，目标 08-16 日为 0；重新解析 OpenAI RSS 1,421 项，目标日为 0。该结论不覆盖尚无身份的修订或无法恢复的历史目录。
- 独立查仓库 tag、合并请求、精确提交的设计原件及 npm 原发布时间；区分制品公开与 PR 合并，并检查同日 preview 及并非本日首次进入制品的权限变化。核实 Ch81 的逻辑轮界/副作用记录和 Ch75 的不可变消息前缀/视图投影，原书已承载，补窗无需写回。源码和局部测试说明不等同端到端重现。
- 核对题摘去留依据：具名 workshop roadmap 归纳要求不等于新机制；Sunday 提交与周一晚公告不能按提交日计；防御复核线索不用于未核的安全保证。不扩扫周源；可见索引以外只按原报 §5 的具体条件重开。
