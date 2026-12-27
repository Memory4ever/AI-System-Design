# Daily Research — 2025-11-30

**规范：** V3
**窗口：** 2025-11-29T09:00:00+08:00 ～ 2025-11-30T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-10-04T16:15:24+08:00
**窗口说明：** 用户授权仅补遗漏，保留启动时原小时窗、候选日期/评分、有效证据与整个原 §4；旧完成声明仅属旧检查范围。
**补充窗口：** 2025-11-29 ～ 2025-11-29
**补查时间：** 2026-11-13T17:46:22+08:00

## 1. 结论

本轮在 2025-11-29 BJT 自然日、约定每日来源与有限主题内，新增**确定候选0、正面证据采用0、Books写入0**；不声称全球零发布。原确定候选0及两项有效负侧复用。GameCraft-2、Video-R2 两个具名早稿线索有潜在机制增量，sole 已校准若落窗各2+2+2=6；后续实际部署证据证明GameCraft-2核心披露不晚于Nov27、非本日新增，Video-R2历史公开资格仍隔离。前者不迁其他日候选，后者不因日期未闭改判成无贡献。

arXiv 的具年假日原公告、精确v1与arxiv.content/findable/registered联合约束支持：37个相关官方尾标题身份的初始arXiv事件12个在窗前、25个在窗后；补查“本日提交而后日登记”的113个身份中111个可限定Dec01/02公告日，2个仅能限定窗后区间。它们不是150篇本日研究，两个集合有重叠，也未被送入全文队列。DeepSeekMath-V2官网原发布明确Nov27，不按Nov27 submitted或Dec01登记搬入本日。Books No Change基于没有取得落窗可采用命题，**不是所有owner已有覆盖**。本轮sole R9已通过六部分DAY；完成态保存/全稿自读及same sole实际磁盘FINAL分别以本日canonical/独核文件的实际记录为准，不由旧Aristotle通过或状态字段代替。

## 2. 来源覆盖

旧有效入口/停止点见[原始记录](../_sources/daily-20251130/SOURCE_CHECK.md)；本轮原件、实际查询、参数纠偏、停止与差额见[本轮canonical](../_sources/daily-20251130/REPAIR_20261113.md)。旧目录日期邻接能够跨过新增00～09时段的层按身份/命题复用，不能由旧小时窗的空筛选单独推新窗为零。以下逐源说明本轮实际采用范围，不从旧Weekly或别日候选倒推。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[RSS](https://openai.com/news/rss.xml)；单响应1245item日期实际XML解析，11/26 19Z与12/01 05Z邻接；目标窗口命中0 | 已检查 | RSS当前库存不保证历史删除完整；官方日期补检未恢复其他具体事件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)首屏与See more后，有限恢复[本日原生HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251130/anthropic.html)279365bytes，实际JSON解码Next flight，publishedOn邻接11/25 11:05Z与12/01 00Z；所列本窗没有事件 | 已检查 | 当前CMS目录不能保证历史删除完整；不是搜索零匹配推零事件 |
| SRC-GOOGLE-AI | 复用[11月Blog归档](https://research.google/blog/2025/11/)10条至11/04无Next、DeepMind p4/5共48标题；本轮pubs有效参数`category=2025`，language model/agent各3页37条、inference11条、multimodal14条各1页，99标题/94唯一URL全部读完；定点恢复ASAP、DS-STAR、DiLoCo、Inference-Aware原发布 | 受阻 | 年度目录不是本日切片；ASAP/DS-STAR初始arXiv事件已证窗前，余未获完整日级资格，不以年度页或Blog授全部pubs覆盖 |
| SRC-META-AI | 复用旧有限停止；本轮重取Research仅Muse标题壳，Nov28/29官方研究域补检返回窗外/错年条目 | 受阻 | 目标FAIR历史切片仍不可提取；壳/空搜索不作零结果 |
| SRC-QWEN | 复用旧迁移与[TTS核心更新](https://qwen.ai/blog?id=qwen3-tts-1128)贡献关闭；本轮新Blog仍仅Qwen壳，官方日期补检只恢复同一更新 | 受阻 | 旧研究列表缺失；已贡献关闭项不为无关日期反复请求 |
| SRC-DEEPSEEK | 复用updates至2024-05-17、09/29与12/01邻接无Next；本轮[官网研究/news](https://www.deepseek.com/news/)原文明确Nov27 DeepSeekMath-V2；精确PDF首commit仅作早稿线索 | 已检查 | 所列事件不含本日；官网日期支持该原发布，不证明全部仓库/全球first史 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)26个日期标题读至2024-05-29，11/06～07与09/16邻接，无Next | 已检查 | 当前Blog以外或已删除历史条目未获覆盖保证 |
| SRC-TENCENT-HUNYUAN | 本轮浏览器成功读取[中文Research全部](https://hunyuan.tencent.com/research?page=1)，13项至2026-02-03、底部无Next；GameCraft-2作者站精确核心页面与Nov27 Pages成功部署已绑定，原披露不晚于窗前 | 受阻 | 2025全部历史仍缺，不用单个GameCraft-2弥补目录；其具体早稿资格已恢复，不再列未闭public缺口 |
| SRC-ZAI | 本轮Research p1/p2至2025-12-07且“没有更多”，p2当前19项；复用release至07/15、09/30/12/08邻接 | 受阻 | 11月Research历史缺段；不跨年采用CogAgent旧回顾，不把当前CMS删除限制抹掉 |
| SRC-BYTEDANCE-SEED | 2025官方API type1/type2各18条，next20，total94/45；置顶外已到10/22、10/23，停止p0；DA3原字段为11/27BJT | 已检查 | 仅已返回邻接，置顶/删改/重要修订不能靠排序下界排除；未全扫全年 |
| SRC-BAIDU-ERNIE | [中文首页](https://ernie.baidu.com/blog/zh/)及page2共16条，末页到06/30无Next；11/21与12/09邻接 | 已检查 | 已列Blog无本窗项，不声称组织全部历史release覆盖 |
| SRC-XIAOMI-MIMO | 复用Paper8项10/21～01/08与Blog15项无日期；本轮首页仍列2025 Paper日期但Blog无目标日期/历史分页 | 受阻 | Paper不替代Blog目标切片；旧Blog日期仍缺失 |
| SRC-MINIMAX | 复用EN12/中文13条10/27与12/23邻接；本轮Agent Research已非旧空导航，实际列2026-09～11文章，无2025段 | 受阻 | 当前Agent列表不能反填2025；Blog有限邻接不授全部历史完整 |
| SRC-ARXIV | 适用2025规则/具年假日原公告、四真实主题与单复数、登记当日空查询及有效正控；lookahead只取Nov28～Dec03登记元数据导航，收窄泛词后908唯一身份、目标v1日期113；12分类尾部相关标题补检37个身份已精确v1核日界 | 已检查 | 是有限主题/事件角色检查；113不是本日已审论文，日期推断不证明全球first；两窗后跨日与Video-R2早稿资格隔离，GameCraft-2已有窗前部署证据 |
| 补检：[DataCite](https://api.datacite.org/dois) | 四有效lookahead各p1/totalPages1，661/93/392/289原件；37 DOI精确查询1页、具名22570正控；`dates.date`正控失败已停，原宽system/agent只NAV、仅重取受影响窄查询 | 已检查 | 元数据只支持身份/日期组合，不支持机制/性能；不因新取证上界扩报告窗口 |
| 表外：[作者项目/GitHub](https://github.com/Hunyuan-GameCraft-2/Hunyuan-GameCraft-2.github.io) | 两作者原文/pinned原件及有限Git历史；GameCraft-2 deployments p1/57无next、真实run/jobs和同SHA核心index已读，Nov27 deploy成功；Video-R2 deployments为空，不作负面证明 | 受阻 | GameCraft-2仅支持不晚于Nov27核心披露，不强赋全球first；Video-R2仍缺历史public资格，不作确定当窗候选；不扩扫组织或普通PR |

辅助搜索只恢复入口和身份；Weekly来源未扫描。实际触发仅作者项目原件、GitHub历史与arXiv假日原公告，已列出；没有因这些线索扩扫会议、周频release或组织全部仓库。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

原确定候选0，新增确定候选0，故表内无确定当窗评分。原两项潜贡献/各6分事前校准保留：GameCraft-2已证窗前核心披露，不列本日新增；Video-R2日期未闭留§5，不伪填公开日。两旧负侧按身份/版本/命题复用，不因日期混杂重开不影响排除的材料请求，也不从元数据NAV虚构候选分母。

## 4. 证据与知识整合

**公开窗口。** [2025有效arXiv帮助原文](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)明确常规公告在周日至周四20ET，11/27为假日。本窗周五至周六不含常规批次；实际采用zoneinfo转换而非固定把ET视为UTC-4。它不支持“submitted Nov29一定公开Nov29”或“所有论文都遵循唯一时刻”的结论。

**贡献负侧。** [Qwen3-TTS更新](https://qwen.ai/blog?id=qwen3-tts-1128)核心说明介绍更多声音/语言、韵律改善与API，未披露足以归因的架构/训练机制或新适用边界。没有把低WER或更多声音直接当作本项目新增系统知识，也没有用后来另一篇技术报告回填未公开机制。[2512.00338](https://arxiv.org/abs/2512.00338)的完整摘要为binary time-series统计估计/检验，未建立对模型能力形成或大模型系统的新机制关系，按项目范围关闭，不是认为所有理论研究均范围外。

**Books决定。** 本日No Change基于没有通过日期与贡献筛选的可采用命题，不依据“章节提过相似主题”授已有覆盖，不为日报存在强造书稿diff。本日没有模型/框架实验复现、性能或安全保证。

**本轮补充的证据边界。** 上述三个启动原段连续原样保留，只描述旧小时窗及旧两负侧；本轮新增自然日依据是[2025具年假日原公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)、精确v1与DataCite联合界、实际有界主题/官方尾标题/官方具名原发布，而不是旧“周末零”声明。37标题身份和113日期导航的具体分流、重叠与原字段见[canonical §§3–4](../_sources/daily-20251130/REPAIR_20261113.md)。没有采用这些材料的方法、实验或性能结论，没有把未核全球first改写为已排除所有渠道。

**两早稿不等于零贡献。** [GameCraft-2作者页](https://hunyuan-gamecraft-2.github.io/)披露自然语言/键鼠混合控制、自动构造交互视频数据及交互注入；[Video-R2作者README](https://github.com/mbzuai-oryx/Video-R2)披露TAC/VAS诊断、timestamp-aware SFT与TAR/一致性条件奖励。两项潜贡献各6分的校准历史保留，不由“causal/world model”命名或attention诊断授动力学/grounding保证。二者arXiv初始事件均Dec01；GameCraft-2另有[真实Pages run](https://api.github.com/repos/Hunyuan-GameCraft-2/Hunyuan-GameCraft-2.github.io/actions/runs/19738605318)与[jobs](https://api.github.com/repos/Hunyuan-GameCraft-2/Hunyuan-GameCraft-2.github.io/actions/runs/19738605318/jobs)：同SHA `6bf80906c38e410368162073455806ee4f1b3a22` 的deploy于Nov27 13:57:41Z成功，精确index四段完整核心摘要已核。[GitHub组织站点/项目站点区别](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)及[私有Pages限制](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites)与同名作者站结构共同支持“核心披露不晚于Nov27 BJT晚间”的有限推断，不是单靠Git commit或当前public，不强赋全球first或历史全部逐字正文。Video-R2仍只有内容历史、无历史公开资格。故本轮没有可采用的本日新增命题、不称Methods/标准审阅完成、不用子论点NC关闭中心命题；无Books修改/待POST。

## 5. 缺口与下一步

**研究可执行工作：** 无，普通研究/Books待办0；本轮sole R9已核有限恢复、下列隔离边界及六部分DAY。完成态SAVE/全稿自读QA与实际磁盘FINAL的先后结果见本日canonical/独核文件，不沿用旧普通待办0，也不以状态字段代替最终磁盘检查。

**本窗终态保留项：** 以下外部材料在有限恢复后仍不可得，全部隔离，不支持正面Coverage/Evidence、Books、零事件或无遗漏断言。

- Meta、Qwen、Hunyuan、Z.ai Research：需可复查的目标窗官方旧目录/分页、快照，或具名原事件正文与首次公开范围；当前响应、搜索零匹配与新博客API不足。取得后仅恢复相应来源/事件的日期与贡献判断，停点和原始入口见§2及来源记录。Anthropic已通过本日Next JSON恢复目标邻接，不再保持原普通恢复缺口，但保留当前目录的删除限制。
- Google pubs：已修复有效年份/主题分页，99标题/94唯一URL与4具名landing均已恢复；ASAP与DS-STAR的精确arXiv登记在11/07和09/29，排除它们初始事件落本日。DiLoCo landing仅2025/NeurIPS、Inference-Aware仅2025/ICLR，年度库缺可核完整本日切片，未证的其他首公开/修订资格仍隔离。需目标正式publication片段、具名原公告或原作者带公开日正文；不再声称当前请求超时，也不扩全年94个Methods队列。
- MiMo旧Blog、MiniMax Agent Tech 2025段：当前页面/列表仍无法回建目标历史；MiniMax本轮已列2026文章，不沿用旧空导航事实。需官方目标片段或具名原发布及日期，仅定点重开，不全扫使用手册。
- **Video-R2 / 2511.23478：** arXiv联合界为Dec01；已取得现页、repo元数据、至Nov30四条历史和Nov27精确README（Paper仍TBD、代码/模型待发布），部署API为空，至Nov30的CDX限定查询也为空，均不证明没有公开。Git内容历史/当前public不足历史资格，具名日期补检未恢复本日原公告，故必要的历史公开资格仍是外部缺口，不假造Nov27/28/29。需要作者带日期原发布、可核公开归档或公开事件，证明本日或更早范围；取得后仅重开该家族。潜贡献与拟6分保留，未授Evidence/Books或性能保证，不因访问状态删P。
- arXiv非标准公开与登记边界：本轮已定点处理上述具名早稿、DeepSeek官网Nov27和37+113身份的arXiv事件，未发现可确认的其他本日原发布；不保证所有匿名渠道或删除库存。`2512.02058/02061`只知公告最早界已在本日之后至Dec03登记的区间，未赋精确公告日；它们的真实归属恢复属于窗外，不阻塞本日，不扩到12月研究。提交、月份、空响应或registered单字段均不单独授权。

目标两侧的DeepSeek12/01、Seed11/27、Qwen页面12/04只是本次停止/关闭依据，不由本日代其他日期完成研究，不扩窗口。

**窗外线索，不属于本日普通待办：** GameCraft-2作者核心披露已由精确部署组合限定为不晚于Nov27，原“历史public未闭”的通用请求已解除；它不是本日首次增量，不迁其他日报候选、不授其他日Methods/Books完成。若以后有具名本日重要修订证据，只重开该事件，不因版本号自动重算。

## 6. 复核

复核者：本轮唯一sole reader `01a1d431-a879-7eb2-9fde-fac08916e20f`；writer `01a1d431-a903-7303-ac06-626179f132ee`。旧Aristotle复核只复用未变层。

结论：通过

本轮R9六部分DAY已通过；完成态实际磁盘FINAL见同sole独核文件的最终记录。

旧[独立记录](../_sources/daily-20251130/INDEPENDENT_REVIEW.md)的14源有限停止、6原源样本与两项明确排除有效层保留；本轮sole [R1～R9](../_sources/daily-20251130/REPAIR_REVIEW_20261113.md)已核baseline/保护、真实日界与规则、发现参数/正控/纠偏、37个精确v1日界、113个日期字段联合界、两潜贡献/各6分、GameCraft-2实际部署与Video-R2隔离，R9实际通读六部分并授DAY。Google8页99标题/94唯一URL与4具名landing、2精确登记、DeepSeek官网日期为本轮分层样本；其余源核实际范围/处置并复用旧6源独核，不冒本reader重抓全部动态目录、删除库存或908篇题摘。没有Books写入，POST不适用，不虚报写后整合。完成态实际磁盘FINAL由同sole另核，不以DAY替代。

机器校验：完成态V3、Markdown/本地引用、原hour与整个启动§4连续保护、限定diff-check及全稿自读结果见[canonical完成保存/QA段](../_sources/daily-20251130/REPAIR_20261113.md)。只证明格式和可判定一致性，不替代语义复核。未stage、unstage、commit或push；不改State/index/合同/ROADMAP/其他日。
