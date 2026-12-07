# Jul21 补 Jul20 自然日：独立来源记录（持续更新）

检查启动2026-11-14T07:07+08。规范为启动时完整重读AGENTS、RESEARCH_CONTRACT、RESEARCH_SOURCES每日/使用说明、REPORT_CONTRACTS、统一PROMPT、ROADMAP和State本日路由。仅own本日，不扩Live/Weekly/缺失Daily。

## 保护与真实基线

启动README SHA `6f753a10e726e689ab7030d5dc0a2c87a547072b8fb19e1497aaefe5d6f1e9d2`，217个splitlines，精确路径git status无旧dirty（启动时220行的口头计数不准；此处以实际字节SHA为准）。真实原稿在`BASELINE_20261114.md`及校验器显式引用的`baseline-before-supplement-20261114.md`；两者实际SHA均与启动clean HEAD相同，曾多出的一个末尾空行已仅校回归档。原12完整行/URL/date/score、小时窗及整个旧§4不改。全仓大量dirty不是本任务产出，Books仅协调精确位并按实际POST。

## 每日官方来源实际入口/停止

本文件的RAW包均为本日独立HTTP或web结果；HTTP包保URL/执行时间/状态/响应headers/gzip原始字节/可读text或JSON。`supp_fetch`只读HTTP，以apply_patch保存原件；一次list/dict摘要打印故障不使已保存响应失效。网页返回二次gzip时按真实magic解压，未重取无关材料。

| 来源 | 实际范围与停止依据 | 本日结果/未决 |
| --- | --- | --- |
| SRC-OPENAI | Research/Index首查；官网RSS1386items（Nov13至2015，旧记录只取Jul20边界），本日条目正文由web成功恢复；BATCH1_0、SUP_OPENAI_SAFETY | Safety/long-horizon一项P6，已处置具体NC。shell403不是正文受阻 |
| SRC-ANTHROPIC | Research首查、实际`/listing/research/default/2`24posts横跨Sep17→Jun03，常规序列Jul28/24→Jul14/13/9/8/6；各team/engineering对照。BATCH4_0及1–5，BATCH5_0/1仅定位分页不作额外技术上下文 | 该目录切片无Jul20。15495同身份Jul06原正文/早core关系已实际核，窗前而非本日first-public；不是所有机构历史渠道零事件 |
| SRC-GOOGLE-AI | DeepMind Research→Publications第一页跨Oct27→Jan09，Jul28→Jul15跳过Jul20；RSS100items跨Nov12→Dec11,2025，Jul21一条窗后、Jul20无；Google Research RSS窗口Jul22→Jul15，Pubs目录首查 | 实际JS及category=2026有限恢复已完成；独立Pubs只有年级467条，无日字段，该历史日切片精确隔离，不用空日结论或扩全年全文 |
| SRC-META-AI | Research首查空可读、publications实际‘Sorry content unavailable’；Blog当前日期序列Jul27/21→Jul9/7→Jun29。BATCH2_10/11及WEB入口 | Blog所见本窗无；Research/publications历史切片仍不能证明零，保具体缺口，不将整源写不适用 |
| SRC-QWEN | 旧入口跳qwen.ai，按当前JS取research.research-list60条、latest两配置19条和`api/v2/article/retrieval?type=qwen_ai&language=en-US`40原content；BATCH4_6/7、BATCH5_2/3 | 原content datePublished逐条日期分流，无Jul20。Qwen-Image3.0 extra显示Jul21但正文/meta Jul16，以正文为日期不移Jul21。有限返回无分页标记，不外推全球完整历史 |
| SRC-DEEPSEEK | 官网→官方完整Change Log，BATCH7_1；所见Jul31→Apr24，无Jul20。官网research模型入口同时核 | 所见目录无本日新事件；当前完整日志不证明未保留的历史删除内容 |
| SRC-MOONSHOT | Platform Blog首查旧2025目录，不当2026零；官网Research实际链接恢复`www.kimi.ai/blog/`，BATCH7_0，Oct24→Jul16 K3/PerceptionBench→Apr20 | 实际研究目录日期带覆盖本日边界，无Jul20，不扫描GitHub普通提交 |
| SRC-TENCENT-HUNYUAN | 继承root明确的既有限定CUA会话Stop，不重试该会话/浏览器/API/他人绕行 | 精确平台保留片；不能支撑正面覆盖、候选、零事件或Books。不扩大限制到其他独立源 |
| SRC-ZAI | Research首查成功恢复正文（BATCH1_4）和当前研究页JS（BATCH3_5）；所见首15条Aug26/14→Jun16→May20→更早 | 实际JS传入nextPage=2；沿`/zh/research?page=2`取到18条及nextPage=3/hasMore=false/没有更多，Aug26/14→Jun16→Dec07，所见无Jul20。停止在该finite终页，不把首屏当全目录（SUP_RAW_ZAI_PAGE2） |
| SRC-BYTEDANCE-SEED | Research首查与Public Papers有限目录，BATCH1_5/6、BATCH7_6；Blog Jul31→Jul20 Audio→Jul7，论文Jul23→Jul6 | Seed Audio正文DateJul20 P5且Only；其余所见本日无，不扫描暂缓Science |
| SRC-BAIDU-ERNIE | 技术博客首查实际redirect Research All目录，BATCH7_5；Nov11/9/5→May09/Apr30/15，19条到2025Jun30 | 本日日期带无新条目，不将注册生效日当源不存在 |
| SRC-XIAOMI-MIMO | 官网Paper8条（最新Jun29）/Blog静态数组More；真实router4752、runtimeindex、9712/8557；8个shell进一步沿观察到的chunk→iframe src恢复，MIMO_CHUNKS/INNER均本日原件 | ASR/TTS Apr2026、V2.5/Pro Apr22/27、V2/Omni/TTS Mar18、FlashDec16,2025，非Jul20；tool-repetition Sep27，CodeJun10/UltraSpeedJun08/InferenceMay30，HSS/SafetyDec22。V2.6实际iframe正文Sep22已核窗外，不重/blog/blog1错误模板 |
| SRC-MINIMAX | EN/CN Research Blog当前有限列表，BATCH7_2/3：Jul31→Jun09→Jun01；AgentTech现redirectCodeResearch，BATCH7_4当前最早Sep19 | EN/CN所见无Jul20；Agent redirect后沿实际`/docs/llms.txt`恢复完整有限index，13个techblog href与列表一致、最早Sep19，无其他历史入口/分页。旧Agent Jul20历史片无法由当前被替换index恢复，隔离该精确缺口，不支撑零事件/候选/Books；恢复旧官方日目录即可定点重开（FINALSOURCE_0） |
| SRC-ARXIV | 见下一节；不继承旧147/919筛选标准或旧Weekly | 当日主题/相关标题补检已得到102完整AB切片，逐批语义准入；不是102候选或Methods任务 |

## arXiv本日主题检索与相关标题补检

本日独立查询（原URL在BATCH1_7）：`client-id=arxiv.content`且`registered:[2026-07-19T16:00:00Z TO 2026-07-20T15:59:59Z]`，page[size]=1000，响应914/1页，无next。它是注册切片原导航，不能把registered改名actual公告；归属仍按唯一v1 Submitted最早常规公告界＋findable同DOI registered最晚界组合，并确认整个区间同BJT日。

在该有限切片内，分类入口为cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA；主题及常用同义表达按模型/表示（large language/language/foundation models、transformer、MoE/mixture-of-experts、attention、token/latent）、训练（pre/post training、optimization、distillation、RL、quantization）、推理/运行时（inference/serving、GPU/kernel/compiler/collective、cache）、平台（security/evaluation/distributed state）、Agent（agent/tool/memory/retrieval-augmented/coordination）、多模态（vision-language/action、diffusion、video/audio、world model）有界浏览。初导航215相关title；按标题语义定点补102项完整AB以消歧范围/贡献，全文AB保存在SUP_TOPIC_AB。其余导航不自动成为逐项关闭或全文队列。数学/小模型/负面结果不因类型退出；纯领域任务/暂缓Science不凭通用owner回流。

官方cs.CL July列表1833仅为新命名补检导航（SUP_WEB_BATCH2），未宣1833题摘或整类recall。跨分类同DOI仅读一次；五个实际Jul20旧exact-v1（15456/15621/15899/16100/16184）已定点核旧五行DUP，不搬旧归属。准入/不准入具体理由只在SUP_SCREEN维护，本文件不另建候选标准。

必要日期：Submitted早于Jul16 18:00Z者最早界可能Jul17及更早；不能截取registeredJul20作为确定日期。后续具名恢复已将15330等四项判窗前、15286/15295两项跨日范围精确隔离，不列候选；旧12 Jul21保原日期/评分。未确认日期但已明确不准入者不另建无关日期请求。

## 最后有限来源恢复（非候选扩扫）

Google Pubs的`?year=2026`实际未选中年份（仍11,678条）。从同页真实`/gr/static/js/googleresearch.js?id=2c4aafebc784bd73ac97d684da739c10`原始字节读取：`data-use-facet-names`为空，filter组件走`category=value`而非year；`?category=2026`正确得到467条/15每页。页面filter只有年/研究领域/team等，没有日期月/日字段，列表及publication card未提供日归属。到此停止这个限定恢复，不把467篇年度目录自动变成全文/逐项队列。DeepMind原二次gzip恢复和Research RSS已有独立有效日期带；Pubs日级历史切片隔离为不能支撑Jul20无遗漏/零事件的精确保留项。若原始日级发布目录或相关具名官方事件到达，只重开该片。原件FINALSOURCE_1/GOOGLEJS_0/GOOGLEFILTER_0均保留，JS的`text`经历HTML parser不作执行依据，实际读取的是原始gzip字节。

Zai最后有限页`SUP_RAW_ZAI_PAGE2_20261114_0.json`的原SSR确为18条、nextPage=3/hasMore=false，正文“没有更多”；不是按page参数盲猜无限页。MiMo最新实际iframe Sep22，普通日期解析已解除。MiniMax当前llms索引13个techblog链接与新目录一致，没有旧Jul20历史片；不顺带打开13篇窗外技术全文。

15495官方早正文已实际取得`SUP_RAW_EARLY2_20261114_0.json`：Published July6,2026，标题与本次arxiv材料同为Verbalizable Representations Form a Global Workspace in Language Models，正文已含J-lens/J-space及workspace/structure/auditing/reflection核心。本次无具名重要修订cue；不以Jul20登记变first-public，不评分/Methods，不声称旧日已完成研究。

## 有界终止与当前验收点

当前事件轻量withdraw/correction检查：只复用本日已存原件，不重HTTP或遍历版本史。102题摘的当前arxiv.content metadata无withdrawn/retraction/erratum/corrigendum/correction-notice或inactive/reason线索（metadata只用于线索）；77个新增已准入arxiv精确v1官方HTML当前保存件的title/header与前5500字符未见具名withdrawn-by-author/retraction/correction notice，Seed Audio原event及OpenAI本日保存正文也未见上述具体说明。此为实际可见说明检查，不证明历史所有版本无标记，也不把technical correction/reconstruction词当发布勘误。AdaLook/Muon的当前metadata-v1机制差已具名纠偏，未扩后期修订研究；其余只有实际新cue才重开。

跨日具名恢复：CL/CV Jul月列表只定点定位15286/15295/15281，CL见15286但原HTML没有日标题，不能按序号授日。实际advanced form（SUP_RAW_ARXIVADV_0）明确Announcement date仅支持年/月粒度；首次缺abstracts的日查询返回form warning，修正实际paper_id/abstracts后all_dates正控返回15286一项（ANNOUNCED_CTL_0），日range仅无结果（CTL_1），不当窗外证明。15281已由实际core判N，不再追非必要日期。

15286/15295最后仅检查本身author HTML/abs中的实际日期或paper-project入口（DATEIDENTITY_0/DATECORE_0及EARLY_3/FIRST_8）：无具名dated release或本论文project链接；Harmful只链接通用LLooM工具，不扩其无关历史。SubmittedJun18/Jul01到registeredJul20的联合范围仍跨BJT日，当前这些原始入口不足确认Jul20，不能评分/候选/Books，也不计零事件/无遗漏。现无尚可执行的具名必要日期恢复点；接受官方精确日公告、官方更窄首次可得记录或作者dated正文作为定点重开条件。该隔离已由root R46 Source实际核，不宣全球所有channel均不可恢复，不扩90天catchup或以提交日代公告。

root R57 DAY已通过，Report实际完成保存2026-11-14T16:01:05+08:00。R46已实际核14源有界停止与日期尾部安全隔离：77 arxiv P/19 N/4窗前/2必要date隔离＋official2，DUP5另列；79新增确定候选冻结。普通Source/G/date与必要证据/Books待办均0，实际2I/2NC/74Only/1H；每个RAW获取不等审阅完成，具体采用在Report。HunyuanStop/Meta不可用片/GooglePubs年级片/MiniMax旧Agent及两跨日材料均不支持全Coverage或无遗漏。

后到既有纠错信号实际处置：VarRate exact-v1 A.9披露跨模型同key聚合错误并已重建，针对该受影响表/A.14计时矛盾/A.16 KVzip对照定点深入；Report不采用错误旧表的top-compressor/quantization-collapse。该正文说明不被前述header轻量检查冒称不存在。DDR-SR Algorithm2的推理GT依赖已具体H隔离；DSWorld表/正文加速口径、sparse-diffusion Eq7→级数、Loopie Stage1 3T与2.28T矛盾均保原文反侧，不扩完整版本史。

MiMo后到最小恢复：最新landing实际iframe为`/mimo-v2-6/article.html`，已恢复SUP_RAW_MIMO_V26_ARTICLE_20261114_0.json，正文头September22nd,2026，窗外。本日MiMo先前普通解析待办已解除，不保泛外阻；材料研发一条标题明确Science应用不做技术扩审。
