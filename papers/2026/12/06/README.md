# Daily Research — 2026-12-06

**规范：** V3
**窗口：** 2026-12-05 ～ 2026-12-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-06T12:00:40+08:00

## 1. 结论

筛选后保留 2 个唯一材料家族，均为 6 分标准审阅：1 个仅报告、1 个已有覆盖，无 Books 修改。两个系统问题是：复制会话历史不应复制计划任务的执行权，重启也不应把已结束工作当成待发；验收应先区分不可补偿的失败与可以加权平均的质量分。前者是厂商披露的版本行为，后者是单一厂商评测协议。arXiv 本窗无常规公告批次；这不代表其它发布入口无材料。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 上沿 11-24；[RSS](https://openai.com/news/rss.xml) 前 20 条至 11-24；Codex release 两页核最新稳定版与当日 alpha，见[机构明细](../_sources/daily-20261206/ORG.md)。 | 已检查 | 截点内的[联合声明](https://openai.com/index/joint-statement-recent-advances-cryptography)为治理和协调披露说明，无系统设计或可比较评价增量；扩展分发和无机制说明的 alpha 制品不入选。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) Pacing 12-04→12-03；[News](https://www.anthropic.com/news) 12-05→12-02；[Release API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=12) v2.1.337→v2.1.326。 | 已检查 | 联合声明与 OpenAI 同家族；v2.1.337 入选，不把相邻版本重计。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)与[论文](https://deepmind.google/research/publications/)，[Google Research Blog](https://research.google/blog/) 12-04→12-02；[AI Studio](https://aistudio.google.com/docs/changelog) 12-04→12-03。 | 受阻 | 可见更新未定位当日候选；[年度目录](https://research.google/pubs/)不能从年份边界确认完整日切片。 |
| SRC-META-AI | [研究网站](https://research.meta.ai/) 11-09→10 月及 [FAIR Publications](https://ai.meta.com/research/publications/)。 | 受阻 | 已见目录无当日具名更新，FAIR 论文列表缺可核日界。 |
| SRC-QWEN | [动态研究页](https://qwen.ai/research)、[官方模型更新](https://docs.qwencloud.com/changelog/models)上沿 12-04、[代码发布 API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=12)上沿 12-04 BJT。 | 受阻 | 已核带日期模型、代码更新无当日新项，动态内容不能作研究目录的完整依据。 |
| SRC-DEEPSEEK | [新闻](https://deepseek.com/en/news/)首条 09-10、[API 更新](https://api-docs.deepseek.com/updates/) 11-13→10-17，另核具名政策 PDF 封面。 | 受阻 | 该原件仅标 2026 年 12 月，不能归入本窗，详见 §5。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[研究 Blog](https://www.kimi.com/en/blog/) 10-24→07-16；[发行 API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=12)两相邻桌面发布横跨 12-04 和 12-06。 | 已检查 | 可见发行无当日项，上一报告的 CLI／桌面记录不重选。 |
| SRC-TENCENT-HUNYUAN | 保持[既有用户暂停](../_sources/daily-20261204/DISCOVERY.md)，未访问目录或换入口。 | 受阻 | 不作无命中判断。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 11-22→08-26；[发布说明](https://docs.z.ai/release-notes/new-released)上沿 08-26；[代码发行 API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=12)上沿 11-23。 | 已检查 | 无具名窗内发布。 |
| SRC-BYTEDANCE-SEED | [作者论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true) 2026 降序首批 19 条，11-14→09-28；两种语言 Blog 各 15／13 条，上沿 11-30；[VeOmni](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=12)上沿 11-26。 | 已检查 | 可见专题无当日命中，locale、过滤见[机构明细](../_sources/daily-20261206/ORG.md)。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 11-11→11-05；[发行 API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=12)上沿 2025-06-30。 | 已检查 | 无具名窗内发布。 |
| SRC-XIAOMI-MIMO | [Paper／Blog](https://mimo.xiaomi.com/)可见卡片、[具名博客](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)及 [MiMo-Code](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=12) 11-27→11-13。 | 受阻 | 可见具日期片无窗内发布；未定日卡不能支持完整论文覆盖。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)及[中文](https://www.minimax.cn/blog) 12-05 FLE→12-04 M4、Forge；[Agent 技术博客](https://agent.minimax.io/docs/techblog) 11-05→10-29；代码发行上沿 10-31。 | 已检查 | FLE 入选，M4／Forge 复用各自原日，不计为 12-05 重发。 |
| SRC-ARXIV | [官方公告表](https://info.arxiv.org/help/availability.html#announcement-schedule)、[CS New](https://arxiv.org/list/cs/new)、12 个注册分类最新标题与[状态页](https://status.arxiv.org/)，见[原始核对](../_sources/daily-20261206/ARXIV.md)。 | 已检查 | 最新公告是 12-04；下次常规公告对应北京 12-07。零批次仅指本窗 arXiv 公告，不代表其它出版入口无发布。 |

无当窗具名按需来源触发。不扫周频组；前一日候选与跨源重复仅用于判定身份，不改变原日期。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Code v2.1.337](https://github.com/anthropics/claude-code/releases/tag/v2.1.337) | 2026-12-05 | 修正原会话仍运行时子分支重复派发会话任务，以及重启后误把仍可恢复的 workflow 标为丢失；2+2+2=6 | 标准完成 | 仅报告：局部行为修正，未披露足以改变 [Ch81 的持久执行判断](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay) 的新机制。 |
| [MiniMax Finance Last Exam v1.0](https://www.minimax.io/blog/finance-last-exam) | 2026-12-05 | 对同一任务配对简要与详细指令；从计分到复核都区分可加权质量和关键失效，部分交付物以输入扰动核验下游重算；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标)先冻结评价对象、门槛和分母，分开判断能否放行；该金融沙盒是受限实现，不需重写书稿。 |

## 4. 证据与知识整合

### [Claude Code v2.1.337](https://github.com/anthropics/claude-code/releases/tag/v2.1.337)

[精确 release JSON](https://api.github.com/repos/anthropics/claude-code/releases/tags/v2.1.337) 的 `published_at` 为 12-04 19:25:32 UTC；以北京时间归 12-05。发行说明分别报告两种故障：原会话未关闭时由副本重复跑会话级计划任务；云／自托管重启后，已有完成子代理的流程仍可继续却被当成丢失。公开说明是前后行为的厂商证据；未提供任务身份、调度器状态机、故障覆盖或可复现实验。不推断分布式去重或远端效果恰一次。[Ch81](../../../../books/part-07-agent/81-workflow.md) 已沿历史重放、分支意图及 effect ledger 分开解释恢复控制状态和受授权的外部重放，报告保留修正版次即可。

### [MiniMax Finance Last Exam v1.0](https://www.minimax.io/blog/finance-last-exam)

作者页 `datePublished=2026-12-05T12:00:00.000Z`。Benchmark construction / evaluator 协议：同任务在两种指令详尽度下运行，保留共同评分口径；每位评委先在自己的判定中把违反硬门的该次评分清零，再跨评委求均值，不能把它读成任意一个评委触发就令整个评估零分。表格与 SQLite 的部分检查主动变动上游值并观察下游结果，不以当前格子内容碰巧匹配为通过。对已完成但无法离线重算的部分保险运行，原报告排除出有效分母；相关比较不覆盖这些失败，不把榜单当模型或系统泛化证据。任务和指标由厂商设定，多模型评委不是独立实验复现；不写入业务结论或生产发布门槛。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- 腾讯混元原暂停继续有效。收到解除暂停指令才定点回到本窗官方“全部”列表及具名原件；不以第三方替代，不把未查询当零命中。
- Google Research、FAIR、Qwen 动态目录与 MiMo 无日期卡：已核可见编年入口，仍缺对应本窗有日期的官方切片。只在取得同期完整快照或具名带日期的原稿时补该源，不能以邻日发布或搜索结果代替。
- DeepSeek [AI Systemic Risk Management Policy Summary](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf#page=1)：仍缺与该版绑定的官方公开日。若取得具日作者公告或同版原始发布记录，再核真实归属与技术差额，不凭封面月份将它视作本日事实。

## 6. 复核

复核者：独立智能体 `/root/w49_infra`

结论：通过

覆盖 2/2 入选家族、14 个固定来源行和对应外部保留项。复核用精确发布字段重算两项北京时间，核对原文门槛和缺失运行分母、Claude 的重启行为边界及 Ch66/Ch81 的原论证。分别抽查联合声明的跨机构去重、OpenAI 分发与 alpha、MiniMax 两项邻日发布，以及 cs.CL、cs.DC、cs.MA 公告首批与 EST 换算；未重扫周频源。可疑日级缺口的官方域定点核查不替代完全日序。收窄机构记录的旧版重跑表述；无需改书，未复现厂商实验。V3 格式和一致性校验通过，不代替本段语义验收。
