# Daily Research — 2025-08-04

**规范：** V3
**窗口：** 2025-08-03 ～ 2025-08-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-15T02:44:16+08:00

## 1. 结论

本窗确认 **1 个入选材料家族，1 项标准审阅完成，Books 已有覆盖 1 项，无新增书稿**：LiveMCPBench 的官方仓库在 8 月 3 日已经发布任务、工具目录、路由和评估实现，不能因其 arXiv 论文在 8 月 5 日公告而漏掉这次更早的独立 artifact 事件。

其系统意义是让大工具集的发现、执行与评价输入变得可检查，而非证明“更多工具带来更可靠 Agent”。当窗评估器只收集最终回答、调用参数及工具描述，没有实际消费工具返回或独立核对文件状态；因此不能把 judge 的成功标签当作真实任务完成。95 个任务、70 项 server 配置和 527 个工具是当窗 artifact 的静态计数，不是本次执行验证。

已执行 14 个每日来源的有界检查；部分机构历史片及 Seed 未返回身份仍隔离，不能声称全网无遗漏或全部来源正面覆盖。来源发现、准入、必要证据及具体Books决定已收束，完整六部分日级独核R8通过后真实保存本完成稿。原始查询、停止位置、原字段、证据及保存后核验见[本日研究记录](../_sources/daily-20250804/RESEARCH_20261115.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 首查、目标日检索；[完整官方 RSS 原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250804/OPENAI_NEWS.xml)按日期核到 Aug1 Figma / Aug4 optimizing ChatGPT，未见 Aug3 项；1387 是 RSS 总项数，不是本窗论文数。 | 已检查 | 不把社区评论或搜索日期当官方发布。 |
| SRC-ANTHROPIC | Research 当前列表止2026-09-17；目标日搜索、page5、oldest/search恢复均未取得目标历史片；209总目录数和82个related身份不是已读本窗条目。 | 受阻 | Aug3 历史 Research 切片，有限恢复及浏览器限制见研究记录§4.3。 |
| SRC-GOOGLE-AI | [Research 2025年8月官方单页](https://research.google/blog/2025/08/)10篇核到 Aug1 / Aug6之间无Aug3；Pubs只有年目录，DeepMind当前页及RSS100项最早2025-12-11。 | 受阻 | Research Blog片已检查；Pubs/DeepMind目标日历史片未恢复。 |
| SRC-META-AI | 官方 publications 第7/8页，实际跨 Sep22/Aug4/Jul1 至 Jun27，目标日无条目；Blog目标日限定搜索无新增线索。 | 已检查 | 权限仅及这两页及限定搜索，不是全站召回。 |
| SRC-QWEN | 官方旧Blog首页5条，Aug4 Qwen-Image与Jul27 GSPO夹住目标日；目标日限定查询无新项。 | 已检查 | 不将Aug4发布搬入本窗；只支持实际保留的Blog范围。 |
| SRC-DEEPSEEK | 官网首查，官方 changelog 完整历史段核到Aug21 V3.1/May28 R1之间；官方站点/org目标日限定搜索无新事件。 | 已检查 | 普通用户issue、训练日志日期不作官方新发布。 |
| SRC-MOONSHOT | Kimi Blog现有完整列表，Aug22提速/Aug1高速版夹住本窗；官方org及Blog目标日限定搜索无新项。 | 已检查 | 不复用早先K2事件作为本日新材料。 |
| SRC-TENCENT-HUNYUAN | Research 首查空壳后已实际浏览器核“全部”13项并滚至末尾，最早2026-02-03；官方org及目标日检索未恢复历史片。 | 受阻 | 2025-08-03 Research切片；不能以动态空壳或当前无记录判历史零。 |
| SRC-ZAI | Research 首查、15项blogsItems结构及官方release notes（最早2025-09-30）、GLM-4.5官方README定点补检。 | 受阻 | 目标日Research历史片；当前GLM主题与repo不替代当窗事件。 |
| SRC-BYTEDANCE-SEED | 官方API八主题：language model、multimodal、inference、agent、training、diffusion、robot、world，均2025过滤、start0/count100、has_more=false；Seed Diffusion元数据为BJT Aug4，另追回官方Jul31早核心，均非本窗首次公开。 | 已检查 | 四组total/实际返回数不齐，CN定点恢复无条目，未返回身份单独隔离；不作无遗漏断言。 |
| SRC-BAIDU-ERNIE | Blog跳转后恢复实际Research列表，June30 ERNIE4.5 / Aug14 FastDeploy包围目标日；官方目标日搜索无新项。 | 已检查 | 仅实际研究目录范围，不凭首页空响应判零。 |
| SRC-XIAOMI-MIMO | 官网8项paper列表，Jun4 MiMo-VL / Sep19 MiMo-Audio包围目标日；当前Blog15项及目标日限定查询。 | 受阻 | paper片已检查，历史Blog切片未恢复。 |
| SRC-MINIMAX | 英/中文Blog、Agent Tech目录、M1官方README及目标日查询；中文稀疏列表最早Jan15但缺已知M1事件，不能当完整历史。 | 受阻 | Aug3历史Blog/Agent目录切片未恢复。 |
| SRC-ARXIV | 适用2025官方公告规则；五组跨12分类主题/同义词API total/returned=58/58、32/32、29/29、54/54、85/85，均一页读到查询终点；CL首50相关标题有界补检、三精确日期正控及更早artifact正控，详见研究记录§3–4。 | 已检查 | 提交查询不是公告清单；notice请求响应改写为submittedDate，未作历史修订覆盖证明；当前具名官方notice另核。 |
| 表外：[LiveMCPBench 官方仓库](https://github.com/icip-cas/LiveMCPBench) | 由具名论文项目线索触发，只取本窗末前精确commit、当时README/tree及直接必要核心，不扩扫组织或每周来源。 | 已检查 | 静态源码审阅，未连接工具或复现实验。 |

机构的实际入口、原件、搜索串、locale差额与停止域集中见[研究记录§4](../_sources/daily-20250804/RESEARCH_20261115.md#4-实际查询分页及停止域)。没有其他按需来源触发；未扫描每周来源或 arXiv catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LiveMCPBench：8月3日公开artifact](https://github.com/icip-cas/LiveMCPBench/tree/d0ddd46d442d199a35c64d154a61917d2228b0ef) | 2025-08-03 | 小工具菜单评测掩盖目录发现/执行混淆 → 发布共同任务、跨server检索及可检查评价输入 → 必须分开发现、调用和完成证据；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66的Tool成功阶梯及Trajectory Judge](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据)；工具发现接口交接见`AGENT-TOOL-CALLING` Ch78。 |

日期依据是[当时README](https://github.com/icip-cas/LiveMCPBench/blob/d0ddd46d442d199a35c64d154a61917d2228b0ef/README.md)明确的`[8/3/2025] release`及同日具名commit/tree，不单独拿repo创建或commit时间当首次公开证明。其 arXiv v1 经官方schedule与DataCite联合界确认 BJT Aug5，作为另一事件，不改本次artifact归属。

## 4. 证据与知识整合

### [LiveMCPBench：8月3日公开artifact](https://github.com/icip-cas/LiveMCPBench/tree/d0ddd46d442d199a35c64d154a61917d2228b0ef)

**问题与机制。** 工具少且菜单固定时，直接给出全部定义合理；目录扩大后，还要衡量发现与组合。此artifact提供共同任务、工具配置、MCP Copilot和judge流程。matcher先用server description/summary的最大embedding相似度召回，再在候选server内联合tool相似度排序，默认5个server/3个tool。代码明确标注复用MCP-Zero，不能把成熟两级检索当本项目原创突破；Router串行连接锁和300秒timeout也不等生产并发/SLO能力。

**评价条件与收益。** 对本窗原件做结构计数得到95个任务、70项配置、527个工具；任务样本要求实时查询及生成PDF文件，显示仅匹配固定文字不够。公开artifact的收益是让任务、目录、预算与评价输入可检查，不是已有同协议对照证明更准、更快或更省钱。本次未采用后来论文的81% agreement、78.95% success及2026修订分析。

**直接反侧。** 当时`llm_as_judge_baseline.py`主循环只提取assistant的`execute-tool`参数、最终回答、任务steps/keypoints和工具描述，未传入`role=tool`返回值，也未直接验证目标文件。提示词要求检查工具来源和文件生成，不能证明实现实际核到了这些状态。`human_agreement.py`以全部人工标签数量作分母，缺少自动评估结果仍留在分母；一致不等真值。这里采用的是可检查流程和受限证据边界，不是“自动判分已认证真实任务完成”。

**代价与适用边界。** embedding、检索、工具调用、每次新连接、外部API、judge和人工审查均有成本；当时Docker尚未发布。Hardware、输入输出长度、batch、concurrency、端到端时延/SLO及费用为`Not Disclosed`；精度/量化不适用于本次artifact结构判断。静态计数不证明所有server在线，未运行代码、调用模型API或复现实验。所需六要素已充分，不扩大为全repo、95任务、所有输出或全版本审查。原件和具体位置见[研究记录§5](../_sources/daily-20250804/RESEARCH_20261115.md#5-a1-标准审阅采用与不采用的命题)。

**Books：已有覆盖。** 主要owner是`PLATFORM-EVALUATION-SYSTEM`。Ch66“Tool 成功要从 Component 扩展到 Information Use 与 Outcome”已分别要求action、information use、output evidence与domain outcome；“Trajectory Judge 必须区分叙述、动作与完成证据”已有narrative → actions/results → environment/artifact → task-specific checks，明确judge/verifier都要审计。Ch78“Tool Contract”“Tool Discovery 与选择”已有检索相关性不替执行校验、延迟展开的成本和漏检风险。本次artifact没有补出这些论证之外的稳定机制或可靠性能差额，故不改书稿、不制造POST；完整实际比较及相邻交接见[研究记录§6](../_sources/daily-20250804/RESEARCH_20261115.md#6-books-实际差额判断)。

## 5. 缺口与下一步

无尚未执行的来源扫描、候选审阅或Books修改。完整日级独核R8通过；完成稿的实际磁盘自读、V3/本地链接/限定diff与同sole最终稿写后核验依本日研究及独核记录，不将保存动作本身当作核验。

以下是本窗已隔离的外部终态保留项，不用于正面证据、Books结论、性能/安全保证或“无遗漏”；每项只按给定条件定点重开：

- **Anthropic Aug3 Research片**：当前列表、分页/排序恢复及定日搜索未提供该片，浏览器恢复又遇子任务能力限制。需要带日期的官方历史列表/原文或可核存档；到达后从研究记录§4.3对应行恢复，不重跑其他源。
- **Google Pubs / DeepMind Aug3历史片**：Research Blog的10篇当月公开记录有效；Pubs年目录、DeepMind当前页和止于2025-12-11的RSS不支持目标日完整性。需要官方当日/相邻批次或具名公开材料，不否定已核Blog片。
- **Hunyuan / Z.ai Aug3 Research片**：混元“全部”浏览器列表只到2026-02-03，智谱Research及发布说明未恢复该日；官方org/定日恢复均未提供目标片。分别需要带日期的官方历史目录或具体材料，不能以现在的空缺推定历史没有事件。
- **MiMo历史Blog / MiniMax历史Blog及Agent片**：MiMo paper片已有有效日期证据，但当前Blog不能代表历史；MiniMax中/英文目录稀疏且缺已知历史发布。需要各自目标日官方记录或具体原文，只重开缺失子源。
- **Seed API未返回身份**：language model total/returned=12/11、training=6/5、diffusion=10/9、world=4/2，均has_more=false；CN补取只有total、无条目。需要源方返回缺失身份及公开事件；不能把这些差额记成已排除，也不一并否定已返回条目和Seed Diffusion早公开证据。

窗外线索，不属于本窗、不阻塞本窗：MLP Memory `2508.01832v1`联合全界确认BJT Aug5；SmallKV `2508.02751v1`最早Aug5、registered最晚Aug6，跨日不确定但全界晚于本窗，不截成Aug6；Seed Diffusion论文目录`PublishDate=1754236800000`为UTC Aug3 16:00/BJT Aug4 00:00，不能截UTC日期当本窗，且已有官方Jul31公开核心，不作为本日新首次公开。精确原字段和重开位置见[研究记录§3](../_sources/daily-20250804/RESEARCH_20261115.md#3-首批具名发现准入校准与日期边界)。本次不写其他日期或旧Weekly。

## 6. 复核

复核者：`01a1db4b-d035-72a1-80f3-a821d8a1eb69`（与作者`01a1db4b-d0c2-7413-9d46-1057d452996d`不同）。

结论：通过

已实际复核范围见[sole独核R1–R8及最终稿核验](../_sources/daily-20250804/REVIEW_20261115.md)：查询主题/停止域及五份API原字段；全部1项拟入选artifact的日期/准入/6分标准核心；三项arXiv日期正控；Seed Diffusion官方早公开；普通排除分层样本为目录伪新Seed Diffusion、临床领域应用SNOW，另核OpenAI社区/论坛噪声的来源角色。其余API返回条目未逐篇贡献/Methods复核，不冒充全量抽检。

sole指出的notice请求/响应差异已据原件更正：响应title/self link实际是submittedDate，不再把它称为有效历史修订扫描；Seed目录epoch的UTC/BJT口径及四组locale差额也已修正。直接代码边界已纳入本文，未以prompt要求替实际结果核验。完整DAY及具体Books已有覆盖决定由R8实际通过，无新Books写入，故无POST。实际完成保存后的全文自读、V3/本地引用/限定diff结果由作者研究记录保存，同sole随后读取真实最终稿的结果由独核记录保存；本段不预称未发生的写后步骤，机械检查不替语义复核。
