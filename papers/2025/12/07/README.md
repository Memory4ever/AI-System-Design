# Daily Research — 2025-12-07

**规范：** V3
**窗口：** 2025-12-06T09:00:00+08:00 ～ 2025-12-07T09:00:00+08:00
**窗口说明：** 用户授权仅补已有2025 Daily来源遗漏；旧候选/date/score/window和连续完整旧§4冻结，新增仅前一完整BJT自然日。
**补充窗口：** 2025-12-06 ～ 2025-12-06
**冻结候选日期：** [补查前原报告](../_sources/daily-20251207/baseline-before-supplement-20261014.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-13T23:12:04+08:00

## 1. 结论

本轮仅修复既有 Daily 的遗漏，新增窗口为 **2025-12-06 BJT 自然日**。原小时窗、原候选日期/评分及启动整个 §4（含 10-14 补充）保留。当前确定落窗新增候选 **0 家族**、正式审阅及新增 Books 写入 **0**；这是本次有界来源检查的结果，不是“当天全网零研究”。旧完成标签和月度计数不作本轮验收；State/index 由 root 维护，本 writer 不改。

原 30 日期潜力的缺层已逐项恢复，不按费用/访问或 Books 覆盖删潜力：[本轮原件及逐行联合界](../_sources/daily-20251207/REPAIR_20261113.md)中，27 个 arXiv 事件最晚上界严格窗前，05831 整个界为 Dec08；05119 的 arXiv 公告日仍跨日，但原 OpenReview submission 的 online date=Oct30 支持同家族原公开事件窗前。GLM 绑定旧报告 2507.01006，4.6V 原 release 为 Dec08，含其新增文字的 current v6 为 Jan2026 事件，不能倒填旧版本或 Dec06。这 30 项不是 30 篇本窗候选或已完成 Evidence。潜在贡献与原反侧均保留。

来源和初筛未变层按精确身份/版本/命题复用；本轮补齐日期、具名早稿与有限发现缺层。CL 首25只作标题查漏，其中20个相关标题的 DOI 登记上界均 Dec02，另00360当前官方撤回，不评分/不入书；没有把宽月清单变成 Methods 队列。§4开头是完整保护的历史有效证据块，后附本轮处置，旧“30未知”等历史行政说法以本轮§1/5为准。同一sole已于本轮R8实际通过完整六部分DAY，普通研究/报告修改差额0；完成SAVE、全稿磁盘自读QA及same sole实际FINAL的发生记录见本日修复/复核原始记录，不由旧完成标签或本句预签。

## 2. 来源覆盖

以下十四源表复用 **2026-10-14 本日同补充窗口的有效实际切片**，不是本轮重新 GET，也不继承其日级完成声明；旧原件、字段/分页停止和已完成的有效独核见 [Source](../_sources/daily-20251207/SUP_SOURCE_20261014.md)。原 IR/PF/LG 技术层与 current/反侧只按未变层复用。本轮新增的日期与发现范围、成功/失败原件分责见 [本轮记录§3–4](../_sources/daily-20251207/REPAIR_20261113.md)；旧缺段不会因为重启或新解析被改成零事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 新RSS单GET200/785022bytes，XML1288；Dec03三条→Australia Dec05 03BJT→Dec08 Virgin08/enterprise12/Instacart14→Dec09五条 | 已检查 | Dec06该feed无项；仅feed切片，不授全机构零事件 |
| SRC-ANTHROPIC | 新Research200/283795bytes，标准解析27顶层记录；post179出现/176唯一slug/170唯一非空date-values，Dec03 work/Dec05 Interviewer→Dec18 Vend/Dec19 Bloom | 已检查 | Dec06字段无对象；170不是对象数，全slug181/178另口径，不读窗外正文/授冻结2025全目录 |
| SRC-GOOGLE-AI | 2025Blog首12/of9页：Dec18/15/12/10→Dec04 Titans/Dec03MSEB→Nov12；DeepMind首30/库存265：Jan09→Dec03RF/Nov21/Nov04 | 已检查 | 不翻后页/全年，不重Titans/RF；无Dec06只限实际相邻段 |
| SRC-META-AI | Research0可读行；精确publication p4单curl20s exit28/http000/0bytes | 受阻 | 原10-14未取得有效历史段，不继承更早p4成功或称零项；需具名2025官方目录/发布邻接 |
| SRC-QWEN | 本日公开retrieval EN200/4781799bytes/40articles元日期：SAPO/TTS Dec05→OmniFlash Dec09→ImageLayered Dec19 | 受阻 | Dec06字段无项，但无total/next不能称全年完整；未收录历史需具名原2025段，不重SAPO/TTS或读私有git/model服务 |
| SRC-DEEPSEEK | 正确news251201新200/21604bytes，实际sidebar Dec01,2025→Apr24,2026/旧Sep29 | 已检查 | 仅原News入口邻接，不读Dec01核心/2026正文或以repo创建归日 |
| SRC-MOONSHOT | 指定kimi.com Blog/Overview26最近Nov07，经真实link至changelog Nov06→Oct27→Sep05 | 已检查 | 不用另locale重定向替代指定入口，不扩GitHub提交/全部docs |
| SRC-TENCENT-HUNYUAN | Research错误；公开publicList page1/size20/render0，200/315236bytes/code0/list9/total9；publishedAt/display与updated分开，全2026最早Feb03 | 受阻 | 2025未收录段需具名原Research/发布邻接；九2026不授2025零项或读其研究正文 |
| SRC-ZAI | 新Research200/1276425bytes/All15至Dec10TTS/Dec09ASR/查看更多，p2失败；当前release无旧4.6V，Blog0行；新增官方ZH具名Dec08release已独核16 | 受阻 | 原目录限制保留；本轮具名旧报告/后v6与Dec08 release已分责排窗，见本轮记录；CMS不授上线日期/2025协议 |
| SRC-BYTEDANCE-SEED | 本日US恢复paper18/94及Blog18/45，两next20/moretrue；PublishDate/UpdateTime/pinned分开，paperDec15→Dec02→Oct22，blogDec24/18/16→Dec02→Nov27 | 已检查 | 只有限段，不把pin作全sort/16Z作上线钟点、不扩94/45；错误40064bytes和无locale105bytes无list/Blog15/49保原raw分责 |
| SRC-BAIDU-ERNIE | 本日Blog首页Dec09→Nov21，真实next2/2 Nov11/Nov07→Jun30末 | 已检查 | 只Blog入口、不以1203型号作日期，不授全机构零事件 |
| SRC-XIAOMI-MIMO | 本日Paper8最晚Oct21/Sep19；Blog15无date/More无可用入口；实际/blog为Dec16Flash单文章，非目录末页 | 受阻 | 历史dated邻接仍缺，不能借单篇/当前Science或2026正文补Coverage，Dec16只日期不采性能 |
| SRC-MINIMAX | 本日EN12 Dec23→Oct27/CN200144114bytes13至Jan15分开；AgentTech三项2026Oct08/Sep22/Sep19元字段已核 | 已检查 | 已实际处理Tech入口，不抄旧未触发；不扩2026正文/llms全index，不授全机构无遗漏 |
| SRC-ARXIV | 复用原 IR/PF 各首25、LG首10/Plantain/admin 的有效范围；本轮四主题/同义表达日期查询、Plantain原题正控及 CL首25标题补检；29原日期身份与20相关标题取得精确 DOI 原件；不翻全月或 catchup | 已检查 | 仅有界主题/标题切片；05119 的 arXiv 公告精确日仍跨日，但同family原公开事件已窗前；不授全学科或全网无遗漏 |
| SRC-OPENREVIEW | 因05119具名 NeurIPS早公开线索实际触发；精确题名查询403，公开 search(term=RAG-IGBench)返回9对象，仅解析唯一 submission GGMQ3gYhzh；id GET/forum也challenge，不冒成功 | 已检查 | 成功原件为search内完整正式note；odate表原公开、pdate只接收，不授历史逐字全文或全球first |
| 表外：[NeurIPS publisher](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b0a4b3e384b4554e65a47ad1f6b0310a-Abstract-Datasets_and_Benchmarks_Track.html) | 仅05119精确题名、11作者及完整AB身份/core匹配，不扫描大会/Downloads列表 | 已检查 | publisher年份不代精确首次公开日；日期使用具名OpenReview原note |

辅助网页搜索由会话搜索工具执行，没有假造固定搜索站点或成功原件。实际查询为site:arxiv.org＋6 Dec 2025，模型训练/Transformer/MoE、GPU/KV/kernel/compiler、multimodal/VLA/world-model、agent/retrieval/RL四组及日期格式补检；Plantain原题查询为正控，另仅具名GLM/RAG-IGBench及机构日期组合。查询范围及结果限制见本轮记录§3–4：空响应/污染只表示检索受限，不证明零事件，也不支持实验、公开日或全召回。

其他按需源没有新增具名触发；原 ICLR publisher/admin overlap、Lexsi/PolyNSD 等只复用既有精确对象，不扫描机构/会议全站。没有每日扩扫每周组，没有 catchup 或宽月 Methods 队列。Meta/Qwen/Hunyuan/Zai/MiMo历史子段保留具体限制，不授正面覆盖或无遗漏。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本轮没有可确定列为 Dec06 新公开事件的新增候选，不评分、不以旧空表阻止准入。窗前/窗后与未知角色分别记录在§1/5及本轮原件；日期资格关闭不等于贡献否定。原潜力的有效题摘/必要核心/反侧保留，不伪称正式审阅完成。

## 4. 证据与知识整合

[本日原始记录](../_sources/daily-20251207/WINDOW_REVIEW.md)保留SHRAG operator比较、LORE分层serve及offline估计、M3DR合成/跨语协议、UserSimCRS模拟器排序冲突的必要核心；这些只支持窄潜在增量，未授日级Evidence完成或性能数字。

四项重开仅使用Mill已核新原文：Q-BERT4Rec per-item融合深度gate的质量/计算选择；LTCS联合ranker共享表示/复用及条件独立/top40限制；Explainable Reranker强baseline边际收益与人评不显著；WalkRAG无幻觉不等完整路线及结构化prompt的精度/fluency取舍。精确位置和反证在本日记录，撤回的是成熟组合/无边界关闭，不授四项已归日、实验因果或Books。

GLM-4.6V具名正文恢复支持native visual tool input/output线索；Research `createAt`、迁移`createdAt`及当前card不证明2025上线时刻。实际对读`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md) Tool Contract/proposal段及邻接Ch77/Ch79，已有typed schema、授权和observation分工不等于覆盖新的视觉序列化机制。Books暂缓：日期和必要协议恢复后再定点比较，不一律仅报告、不提前写书。

### 本轮日期差额与 Books 边界（2026-11-13）

以上为完整保留的启动 §4 原块，包括旧 GLM 暂缓；不是本轮新的待办/采用声明。本轮 [DATE29](../_sources/daily-20251207/REPAIR_20261113.md) 与 [具名first/版本分责](../_sources/daily-20251207/REPAIR_20261113.md) 已补足本窗资格层：27上界窗前＋05831界在Dec08；05119同家族原公开Oct30、arXiv精确日仍未确定；GLM旧报告/Dec08 release/Jan2026 v6分开。

00007/02474/03025/04009虽跨多个BJT日，可信上界也严格早于Dec06，只据此排本窗，不硬造精确首次日期。00242不必为本窗解决May2024作者页与后来core的全球first绑定；其arXiv事件已由Dec02联合界排窗。所有潜力与反证不因窗外而撤销，未来只恢复真实归属日需要的采用命题，不在本日偷做别日Books。

本轮没有符合新增窗口的正式候选，也没有基于此新增 Books PRE/写入/POST。“不写书”的理由是本轮未出现当窗可采用事件，不是假称Ch78 typed schema覆盖native visual serialization，不以容易确认的子论点盖掉中心依赖。原 owner/邻章技术边界按旧有效层复用；未进入新 Books 修改，不扩大整章锁。

## 5. 缺口与下一步

本轮可执行发现/日期/具名早稿归并普通研究待办已处理，完整六部分R8实际DAY通过。源目录有限历史子段为**本窗终态保留项**：Meta原2025 publication邻接、Qwen未收录2025段、Hunyuan原2025 Research、Zai旧目录邻接、MiMo原dated历史目录。已有本日有限入口失败/未收录的原件与重开条件见§2/旧Source；不重复请求全年索引、扩大到2026正文或把限制改成零事件。这些不支持正面Coverage/Evidence/Books、无遗漏、性能或安全保证。

旧30个日期身份不再整批请求官方公告：27已由窗前上界解除本窗资格，05831为Dec08；05119保留arXiv公告精确日跨窗的事实，但具名同family原公开事件已Oct30，无当前Dec06实质新增证据，不为本窗继续索samebytes/完整历史。GLM已识别旧报告和后续事件，没有新增独立更早paper的实际身份，不建立假想材料请求。若日后有具名Dec06实质新增正文/修订信号，只重开该家族受影响层。

窗外恢复线索不属于本窗：DATE29表中有精确联合日者按实际日恢复，四个只知上界者保留区间而不强分日；05831可能更早非arXiv渠道仍不宣globalfirst。05119原submission同core在Oct30已公开，arXiv公告仍未定；GLM Dec08 release/Jan2026 v6另责，不搬到本日。原00207/00351/00181窗前事件、00249子core overlap、六C/00191及原11窗后submitted下界继续复用，不增加本日候选，不自行打开他日或State。

## 6. 复核

复核者：Newton，sole `01a1d56b-0dab-75a2-9491-be2eeb757cc7`，非writer Hilbert（`01a1d56b-0e22-7b30-83c7-1d74104c83b2`）。

结论：通过

本轮独核见 [REPAIR_REVIEW_20261113](../_sources/daily-20251207/REPAIR_REVIEW_20261113.md)：已实际检查日期规则正控与29个精确DOI原件，27窗前/1窗后/1跨窗分责通过；RAG-IGBench原submission online date和GLM旧/新版本角色已具名核过。旧技术层与Source只复用身份、版本、判断命题未变的实际有效层，不把旧Feynman/Mill完成标签冒本轮DAY。

R5/R7实际核20/20相关标题日期原件及00360撤回排除，R6完整读磁盘六节，R8回读真实差额后通过DAY；未把全25题名/Comments检查说成25份AB或方法已审。其余4题名没有贡献级AB验收，原普通C按本日已有效的分层独核复用，不扩大为全网/整类语义结论。四主题查询/正控/停止、Source复用自包含、30日期依赖分责、Books决定和五历史子段隔离均获实际核定；没有新Books PRE/写入/POST。原hour和1237bytes启动整个§4连续保护通过，机器QA不替代语义。完成态SAVE/全稿磁盘自读QA在writer本日记录维护，same sole实际FINAL在上述复核文件续记，均只按实际发生的记录验收；无第三研究批准或整章锁。
