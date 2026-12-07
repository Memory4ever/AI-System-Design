# Daily Research — 2025-12-04

**规范：** V3
**窗口：** 2025-12-03T09:00:00+08:00 ～ 2025-12-04T09:00:00+08:00
**窗口说明：** 用户授权仅补已有2025 Daily来源遗漏；原候选/date/score/window与连续旧§4冻结，新增仅前一完整BJT自然日。
**补充窗口：** 2025-12-03 ～ 2025-12-03
**冻结候选日期：** [补查前原报告](../_sources/daily-20251204/baseline-before-supplement-20261013.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-13T19:58:23+08:00

## 1. 结论

本轮仅补2025-12-03 BJT自然日，保留原三完整候选、6/5/5分、原小时窗与启动整个§4（含10-13补充），旧有效必要证据/真实Books POST分层复用。新增三家族：FineGRAIN将生成成败和VLM→LLM整链误判分开；RESP在剪枝milestone用当前产物重新生成decode校准；Flowchart2Mermaid提供高文本相似/语法分仍掩盖图关系错误的局部反证。三项必要证据已读，评分5/6/5，两真实gap深入、一具体已有覆盖。合计6家族，Books原2整合/1覆盖＋新2整合/1覆盖；RESP实际POST R16、FineGRAIN实际POST R18均已通过，两项真实SAVE/完整局部自读/sole磁盘POST闭环，不以PRE代闭环。

旧47＋34只补身份日期缺层：81/81原JSON与官方v1历史匹配，74截至Dec02 BJT已公告、5最早Dec04 BJT，均排除Dec03 arXiv v1事件；Fantasy/Active Storage两项仍跨目标日。不是81篇全文或一律“确切公告日Dec02”。新有界四主题各首25合100响应/85唯一DOI：45窗后、4同日（3窄P/1范围外）、36跨界；27精确v1完整题摘/必要最小决定归为3本窗P、5C、4窗前原core/事件、15日期跨界P。旧新TokenScale重叠不重复计族；失败正控、未翻next/未读附件保持，不宣全学科召回或当天零事件。

研究普通待办0；旧2＋新15共17必要外部日期保留已由sole核定，六部分实际DAY已于R23通过，本次据此保存完成稿；写后全稿磁盘自读QA与same sole实际FINAL依次执行，实际结果留[本轮canonical](../_sources/daily-20251204/REPAIR_20261113.md)及[同sole独核](../_sources/daily-20251204/REPAIR_REVIEW_20261113.md)，不预签未来结果。root维护年度计数/State，本writer不改共享索引、他日或Git索引，不自行下一日。

## 2. 来源覆盖

本轮按原件/精确停止复用下表十四源本日有效层，sole R4已核，不以旧完成标签授覆盖。新增实际入口及触发另列；created只用于发现，日期资格按精确v1/官方日程与同DOI registered联合核验，失败正控不作零命中。

原始观察和旧准入见[本日记录](../_sources/daily-20251204/WINDOW_REVIEW.md)与[准入记录](../_sources/daily-20251204/ADMISSION.md)；本轮实际请求/解析和有限停止见[来源补查](../_sources/daily-20251204/SUP_SOURCE_20261013.md)，下表不继承前日Source或把旧标签当新覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本日RSS784414bytes/1287item实际XML解析，Dec03 Confessions/Neptune18BJT、Fund16BJT，夹Mirakl Dec02 06与Australia Dec05 03；Feynman§10匹配 | 已检查 | 限feed研究切片，三同事件复用本日旧有效核心/贡献关闭；非全机构保证 |
| SRC-ANTHROPIC | 本日Research结构283635bytes，223递归encounters/176唯一slug/170唯一publishedOn值；Dec02 18:58Z原work→Dec03BJT与Dec04 17Z Interviewer→Dec05，Feynman§11有效 | 已检查 | 223不称对象数、不混reader179字段出现口径；work仅与已有Dec03日报原行同事件去重，不移动原行或授目录外零事件 |
| SRC-GOOGLE-AI | Blog2025当前首12/9页，Dec04 Titans→Dec03 MSEB→Nov21；DeepMind?page3真实仍page1首30/265，Dec03 RewardFeatures→Nov21→Nov04；两原正文/精确2025会议稿 | 已检查 | 两Dec03机构披露日门与必要Source§8–9通过，不再请求TZ或paperfirst；不称已执行第3页或全265/全年覆盖，未扫窗外Titans全文 |
| SRC-META-AI | 注册Research0正文；本日旧有效p4 Dec12/Dec01/Nov19有限观察复用；新精确p4请求exit35/http000/0bytes | 受阻 | 2025历史缺段隔离，不由空响应/旧已检查标签授0事件或全覆盖；具名2025原发布/原目录邻接到达才重开 |
| SRC-QWEN | Hugo最新Sep23/真link新Research0行；本日retrieval API成功40articles，仅path/title/extra.date：Nov13→Dec05 SAPO/TTS→Dec09 Omni，路径20251201不当日期；page_config HTTP500/27bytes | 受阻 | 40条无total/next，不授全历史；原2025未收录段隔离，不读取2026研究正文，具名Dec03原发布/历史目录到达重开 |
| SRC-DEEPSEEK | 正确API Docs news251201原Dec01 release/下一Apr24,2026邻接 | 已检查 | 旧事件补窗前，仅该发布目录；不查普通repo commits或所有修订，不由无Dec03条目推全机构0 |
| SRC-MOONSHOT | Overview实际26项最新Nov07，真click changelog Nov06→Oct27→Sep05 | 已检查 | 两入口无Dec03条目后停止，不扩全GitHub/history或全release无遗漏 |
| SRC-TENCENT-HUNYUAN | Research timeout；本日publicList POST page1/size20/renderType0成功315236bytes/code0/total9/list9，publ/display/update字段分责 | 受阻 | 九项均2026/最早Feb03，仅metadata，旧11不充新9；2025未收录段隔离，具名2025原发布/原目录到达重开 |
| SRC-ZAI | Research?p2 web失败后本机GET200/1.397MB，实际可见All18到Dec07/没有更多，Dec21/10/09/08/07 | 受阻 | 均窗后、更早2025缺段隔离，不称分页控件执行/更新字段公开日或Dec03零事件 |
| SRC-BYTEDANCE-SEED | 2025 year/type1/2/count20/token0 API＋US header；Paper18/94、Blog18/45，next20/has_more，PublishDate/pin/UpdateTime分别核；Dec15→Dec02 GRRL→Oct22，Dec24/18/16→Dec02→Nov27 | 已检查 | Dec02两GRRL均pinned且非完整单调历史，只具名同事件去重；不重已验Dec03 GRRL/Books、不把94/45扩队列或授全未收录历史，日编码不补时刻 |
| SRC-BAIDU-ERNIE | 首页Dec09→Nov21，真click第2/2页Nov11/07→Jun30/上一1/2 | 已检查 | 两页无Dec03目录项后停止，型号1120/1203不造发布日，非全机构保证 |
| SRC-XIAOMI-MIMO | 首页Paper8/2025最新Oct21→Sep19、Blog15无date/More无可读链接；本日旧HSS Dec19/Safety Dec18原route元数据复用；新/blog返回Dec16 Flash单篇非目录 | 受阻 | 必要历史日期/More缺段隔离，不读窗外Flash性能或2026正文；具名Dec03原发布/日期目录到达重开 |
| SRC-MINIMAX | EN实际12项/CN13项，Dec23→Oct27→Jan15；AgentTech实际3条2026 Oct08/Sep22/Sep19 metadata | 已检查 | 有限目录无Dec03条目，不继承旧“未触发”；不读2026全文/llms索引、不授2025全集保证 |
| SRC-ARXIV | 原四主题及官方CL/DC/LG/RO首25、CV首18/三附带安全标题的有界层复用；新DataCite四主题created Dec03–04 UTC各首25，100响应/85唯一DOI，total143/52/114/128均有next且停page1；原query/原件见canonical§3–6/12 | 受阻 | 旧81核74窗前/5窗后/2跨界；新85核45窗后/4同日/36跨界，27精确v1AB非全文；dates.date正控0作废，窄出口正控02646=1。17跨界资格/历史批次不授正面Coverage/Evidence/无遗漏，不catchup或用月/Submitted判日 |
| SRC-OPENREVIEW | FineGRAIN原会议身份、MoDE/PAS具名早稿日期触发，精确title API403/旧PDF或forum字段有限恢复，不扩会议全集 | 受阻 | accepted/年份/搜索Published不作原公开日；FineGRAIN必要v1正文/公告日已得，可选旧稿不阻其窄事件，MoDE/PAS日期仍隔离 |
| 补检：[DataCite](https://api.datacite.org/) | 81个体原JSON/官方abs、四主题有限元数据与正控，精确DOI/arxiv.content/findable/唯一v1/registered | 已检查 | registered不是改名的公开时刻，created不是上界，跨日不截取目标日；原件及请求记录在本日目录 |
| 表外：[ACL Anthology](https://aclanthology.org/2025.acl-long.1122/) | 03079具名Shetty等/完整AB/2025-07正式稿，paraphrase与WET两claimed core已窗前 | 已检查 | 不冒整份thesis其他章节无贡献/已审，不扩ACL全集 |
| 表外：[IEEE授权出版目录](https://www.proceedings.com/content/051/051848webtoc.pdf) | 02022同题/作者/页148–153、IEEE2019印记/ISBN与WRC SARA2019原出版目录 | 已检查 | 只原研究窗前，不由后来加作者自动认重要修订，不扩2019研究 |
| 补检：[Crossref](https://api.crossref.org/works/10.1016/j.future.2025.108271) | Active Storage精确DOI/同题七作者、published-online缺失/printed2026-05；ScienceDirect实际内容错误页 | 受阻 | created Dec02与Volume2026-05不授原AvailableOnline，原dated正文/原出版日到达只同family重开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [How confessions can keep language models honest](https://openai.com/index/how-confessions-can-keep-language-models-honest/) | 2025-12-03T18:00:00+08:00 | 混合答复目标会奖励隐瞒 → 独立诚实自报reward不改主答复reward → 可诊断而非成功授权；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-RLHF [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 约266–268行，Solver/Auditor后两段；root写入，Mill非写入者POST通过 |
| [From Waveforms to Wisdom: The New Benchmark for Auditory Intelligence](https://research.google/blog/from-waveforms-to-wisdom-the-new-benchmark-for-auditory-intelligence/) | 2025-12-03 | 语义文本参考与非语义专用声学参考条件不同→按task/consumer分别核headroom，不合并通用oracle；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，目标/scorer与语音真实target段；Feynman§8通过 |
| [Capturing Individual Human Preferences with Reward Features](https://proceedings.neurips.cc/paper_files/paper/2025/file/761bc7f095f927e5a5de31ed4154bb45-Paper-Conference.pdf) | 2025-12-03 | 原March家族的机构PAC理论披露：独立rater-block与每block pairs的风险界不同，修正总pair数代人群信息的收集选择；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) shared-basis少样本段后/Federated前真实238/240两段；PRE§12、非writerPOST§13通过，root已实际接纳释放 |
| [FineGRAIN: Evaluating Failure Modes of Text-to-Image Models with Vision Language Model Judges](https://arxiv.org/html/2512.02161v1) | 2025-12-03 | 目标条件-v-图像观察、生成成败-v-整视觉judge管线误判分母分责；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) ProtoBias后两段；完整PRE R15/真实SAVE/完整自读/sole实际磁盘POST R18通过 |
| [Think Before You Prune: Self-Reflective Structured Pruning for Reasoning Language Models](https://arxiv.org/html/2512.02185v1) | 2025-12-03 | 固定dense轨迹陈旧→当前pruned再生成/decode-only重要性→校准制备/重要性消费/产物联合验；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) SSGR后两段；完整PRE/真实SAVE/完整自读/sole实际POST R14/R16通过 |
| [Flowchart2Mermaid: A Vision-Language Model Powered System for Converting Flowcharts into Editable Diagram Code](https://arxiv.org/html/2512.02170v1) | 2025-12-03 | 高embedding/语法分不授关系完整，隐式judge与满分override不授图执行；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 开头VCode/RTL往返与Scorer/确定性核验，R12具体中心NC通过 |

以下§4前三项是启动整个冻结证据块，按原事件/命题权限保留；后附本轮新增，不以旧历史计数/完成声明代本轮验收。

## 4. 证据与知识整合

### [How confessions can keep language models honest](https://openai.com/index/how-confessions-can-keep-language-models-honest/)

RSS时刻完全落窗，采用事件是官方Blog而非Dec8提交的[论文v1](https://arxiv.org/html/2512.08093v1)。原文How confessions work/What we learned/Limitations支持事后目标枚举、合规分析、不确定性和独立reward，且只是有限训练压力测试。额外输出/judge成本不会因奖励分离消失；把报告直接用于惩罚原答复会破坏原激励边界，是本项目设计推断而非已部署实现。

必要正文补读Method、Results及7.4，只作晚于本窗的限定证据：base curriculum matched不是总compute相同；联合漏报概率不是条件检出率；模型不知自己错时可能无法自报，高优化压力尚未证明。未披露训练hardware/precision/production SLO写Not Disclosed；没有代码核验/复现。不能用后来的精确v1反填12/03公开事实。

Ch31实际“Bottleneck聚合”段拥有多目标reward，“Solver/Auditor”拥有角色finding激励；相邻Ch30的update表示和Ch32的token信用段均不拥有此独立自报目标。具体差异、原始证据及原局部草案见[本日Books提案](../_sources/daily-20251204/WINDOW_REVIEW.md#confessions深入证据与books提案)。本轮重新实际读取Ch31约266–268行及Review notes：root已在Solver/Auditor与policy objective交接处写入独立自报reward和诊断失效两段，保留共享参数未隔离、额外生成/judge成本及外部verifier回退。Mill独立重读原始核心、新段/前后及Ch30/32后POST通过，Review notes已对应记录。作者同步为整合，不自授日级验收，不将新机制一律写仅报告。

### [From Waveforms to Wisdom: The New Benchmark for Auditory Intelligence](https://research.google/blog/from-waveforms-to-wisdom-the-new-benchmark-for-auditory-intelligence/)

采用Dec03原机构Blog研究披露，不授paperfirst或精确artifact当日版本；Oct07 S2R已披露SVQ/MSEB与WER/MRR差额，不重复给旧命题加分。必要2025会议精确稿§2.2–2.4/§3的任务/scorer/consumer与直接反侧已审，见[单篇§3](../_sources/daily-20251204/SUP_GOOGLE_20261013.md)。语义任务用同text encoder/index或answer consumer的人工转写参考，非语义用各自audio/readout/原信号参考，二者不组成统一声学oracle；给定真实cluster数的K-Means不授开放人口发现，raw spectrogram speaker反侧、语言/噪声及消费接口条件保留。局部headroom不认证所有cascade失败或端到端必优；未核代码/运行复现或图像像素，完整费用/生产SLO不补造。

Feynman§8实际通过5分/必要Source/具体已有覆盖。Ch66开头条件性证据和EvalSpec target/population/scorer、约153–157语音metric/原target/合成支持人口，已要求参考与测量对象分账；Ch23原观测/派生表示和多目标encoder排序/readout条件承接。唯一owner为Ch66，本次无真实长期gap，不为benchmark名称加段或申请Books锁/POST，不将单篇结果代日级DAY。

### [Capturing Individual Human Preferences with Reward Features](https://proceedings.neurips.cc/paper_files/paper/2025/file/761bc7f095f927e5a5de31ed4154bb45-Paper-Conference.pdf)

采用Dec03原DeepMind机构正文的PAC理论披露，不重评分March成熟reward-feature机制、不将Feb2026 v2反投当时稿。精确2025会议§2–3/Props1–2及A.1 Prop1证明支持限定的rater-block采样与训练风险条件，Feynman§9实际核Source/5分/Ch31差额；必要位置与两段逐字PRE见[单篇§4–5](../_sources/daily-20251204/SUP_GOOGLE_20261013.md)。block条件iid与独立rater draws必须分别成立，m允许有放回抽样、不等唯一用户数；Prop1固定c，不授训练后任意class，Prop2另付covering-number复杂度。方差分解及上界中人群项不随每block的n缩小，不是实际误差下界、通用最优采集方案或policy收益保证。原hat-log分母符号代Eq1后与[0,1]说明冲突、flat-S0 iid与block结构不一致均显式保留，不照抄冲突recipe或静默改公式；只采用有界loss的独立前提，未核代码/实验复现，作者未呈现公式像素而reader有实际三页像素核。

Ch31共享basis/user support-query已承载个体低维适配，但未承载训练rater-block与pair总量的风险差别；Ch66 item/rater/repeat段拥有evaluation预算，不在此重复一般方差知识。仅在Ch31完整shared-basis少样本段后/Federated RLHF段前真实写入238/240两段和自身末note，采样/模型族条件、招募隐私与标注成本和回退保留；公式前明确H为抽到的评分者、loss为单对比较预测损失。Feynman逐字PRE§12、实际完整邻接/末注非writerPOST§13通过，root实际读回220–265/末注与限定6新增diff接纳并释放锁，外部cached12新增未改。实际Books整合闭合，不代日级DAY。

### [FineGRAIN: Evaluating Failure Modes of Text-to-Image Models with Vision Language Model Judges](https://arxiv.org/html/2512.02161v1)

精确v1 Submitted Dec01 19:46:03Z，官方2025日程/发号规则给最早Dec03 09:00BJT；同DOI arxiv.content/findable的registered Dec03 02:40:45Z给最晚10:40:45BJT，整界同Dec03。采用此arXiv v1公开事件，不以Submitted直接归日、不宣全球first；原会议/作者项目/必要OpenReview有限出口没有具体更早dated正文，accepted/年份不搬日。Current项目Version1.1不回填v1，真实更早原稿到达再定点去重。

必要§3.1–3.3/§4/T5–8/§4.1.1/§4.2–4.2.1/§5已读：按failure制问题，VLM从图像提出观察，Llama3比较观察与要求，另用人工逐图failure boolean检验整链。生成成功率与judge agreement分母不同；后者先筛至少一生成器成功/一失败人口，67.4对57.7只差9.7pp，不是全图检测率/可无限重生成保证。原目标可引导确认，Surreal仍明显误判，单failure不授全部属性；计数难度/模型命名口径不拼成统一recipe。标注、问题生成及大VLM/LLM调用均计费，hardware/precision/总runtime/SLO为Not Disclosed，未核像素、代码或复现。

5分。标准必要后确认同failure下观察→比较整链/双分母gap，深入仅受影响域。当前Ch66原ProtoBias/一般scorer校准没有此具体责任链，按same sole完整PRE R15已在ProtoBias后写两段/自身note并完整局部自读；actual POST R18通过，见[canonical§7/10/13](../_sources/daily-20251204/REPAIR_20261113.md)。

### [Think Before You Prune: Self-Reflective Structured Pruning for Reasoning Language Models](https://arxiv.org/html/2512.02185v1)

精确v1 Submitted Dec01 20:27:05Z、registered Dec03 02:41:17Z与官方日程/发号规则联合限定Dec03 09:00–10:41:17BJT。原§3–5/Eq4–5/T1–3已读：自产decode-token NLL mask prompt直接loss，不切断prompt经hidden作用；绝对Taylor分数按head/channel聚合，固定prompt/每轮cap但在milestone用当前pruned模型替换trace再评分。不是SFT或自产trace正确/faithful保证，不外推所有local reconstruction同收益。

仅Qwen3-8B/每task训练集随机500 prompts、trace最多2048、temperature0.6/seed0；GSM8K 8shot/maxnew2048/标量，MathQA 0shot/maxnew4096/Top1，固定30B-A3B抽取器，first10%blocks/lastblock共同不剪。40%时81.27/59.60仍低于dense96.74/87.60；低稀疏可反退、T2一步可持平、T3与T1不同路径数字不合并。固定每阶段cap不等总费用匹配，生成/驻留/反传/结构重编译均计费；hardware/precision、完整墙钟/batch/concurrency/SLO为Not Disclosed，未核实现/复现，不由结构稀疏授真实服务提速。

最终2+2+2=6，范围为校准制备→重要性消费→产物交付，异步5分提案不覆盖最终口径。Ch49原dense自产CoT/SSGR仅静态来源，真实缺少current-pruned再生成时钟，实际gap深入后在完整SSGR后写两段/自身note；PRE R11/R12、真实SAVE/完整自读和sole实际磁盘POST R14/R16通过。Ch28训练预算/恢复与Ch48/50交接保原owner，不重复写机制。见[canonical§7–11](../_sources/daily-20251204/REPAIR_20261113.md)。

### [Flowchart2Mermaid: A Vision-Language Model Powered System for Converting Flowcharts into Editable Diagram Code](https://arxiv.org/html/2512.02170v1)

精确v1 Submitted Dec01 20:07:59Z、registered Dec03 02:40:57Z与适用规则联合限定Dec03 BJT，v2 Dec03提交不证明当天重要修订。完整题摘后按含糊事实仅补§4.4/5–6最小决定，发现具体反例由组合C改P，随后完成setup/对照/费用/边界标准审阅，5分，未因Books已覆盖删反证。

同200 FlowVQA图/五模型/固定prompt下，GPT4o-mini cosine0.908最高而relation F1仅0.743；syntax0.998不授结构完整。原§5.3所谓symbolic及高层度量由GPT4.1隐式判读，另含minor-reconstruction全指标满分override，不把分数写成确定性图同构/实际编译器通过率或真实执行正确。原图/gold、prompt、judge/override及筛选分母须绑定，生成/编辑/判分全计费；hardware/precision/完整runtime/SLO和独立人类校准未披，未核代码/部署或复现，不采用near-lossless/production-ready。

完整中心已有覆盖：Ch66开头VCode分开可执行、consumer可答与完整视觉保真，RTL往返分开语言评分/重建/行为测试，Scorer/Deterministic-first明确model judge非确定性verifier。R12实际对读确认，不只挑易NC子命题，无新Books写入/虚构POST。见[canonical§7](../_sources/daily-20251204/REPAIR_20261113.md)。

## 5. 缺口与下一步

研究普通待办0，17必要日期/历史目录限制已安全隔离。实际完整DAY R23通过，完成稿真实保存后的全稿磁盘自读QA→same sole actual FINAL继续在本日两文件闭环；不以DAY回执预签写后结果。两项新增Books实际POST R16/R18均齐，不重复已核Source/必要证据/写入。

本窗终态保留项（Ptolemy R17/R20/R22实际核定，不继承旧整批终态）：

- [Fantasy 2512.02278](https://arxiv.org/abs/2512.02278v1)/[Active Storage 2512.02646](https://arxiv.org/abs/2512.02646v1)：下界均Dec03 09:00BJT，上界分别Dec05 02:54:28/03:09:18，跨目标日。精确作者题名查询无dated正文；ScienceDirect为实际内容错误页，Crossref online缺失/printed2026-05/created Dec02不补AvailableOnline。各只保同一必要原公告/dated作者机构正文/原出版公开字段请求，到达只同family/真实日重开，不支持正面Evidence/Books/Coverage或无遗漏。旧81其余74窗前/5窗后资格已解决，不再整批unknown。
- 新15日期跨界P：`2512.02044/02053/02056/02069/02076/03047/03056/03057/03082/03089/03097/03100/03109/03121/03125`。精确v1/原字段及窄贡献逐项列[canonical§12](../_sources/daily-20251204/REPAIR_20261113.md)，四批题名查询仅恢复Submitted、无日期作者页、后2026原稿或第三方日期。不能认Dec03或判零；各仅请求原个体公告/dated正文/实际重要release，不评分/正面Evidence/Books，不要求先全读Methods证明absence。MoDE/PAS原会议公开字段、CCD作者dated正文是具名替代。
- Meta/Qwen/Hunyuan/Z.ai/MiMo历史目录缺段保§2有限停止与恢复条件，Seed非单调pinned首片不认证全历史。主题/标题检查不等所有历史批次恢复，原件到达只对应来源/时段重开，不无限扫历年或宣全网无遗漏。
- 02022原2019研究、03079 paraphrase/WET两claimed core的原ACL July2025、两2511最终ID原事件窗前，不计Dec03新增。未审thesis其余章节不冒无贡献/全稿已审，具体新贡献/事件到达再定点恢复；45窗后只排除原arXiv v1事件，不断言全球没有更早作者稿，也不扩本次窗口。
- RL-Struct/00360正式撤回与行政overlap的有效排除层复用，不用旧版/不评分/不Books；撤回不是访问故障，不重试11-13限制或接手他日研究。

## 6. 复核

复核者：Ptolemy（01a1d4a5-d04d-7c52-bb2f-964ee2b6acc0），非writer Aristotle。
结论：通过

R23实际完整六部分DAY通过；本次据此保存完成态，完成稿自读QA后的实际FINAL只由同sole后到记录确认，不以本行预签。

[本轮独核](../_sources/daily-20251204/REPAIR_REVIEW_20261113.md)R4核旧十四源真实入口/停止及旧Books有效层；R6逐项匹配81原JSON/官方v1并独立复算74窗前/5窗后/2跨界；R7核四主题首25的100/85、失败正控/未翻next、三新公开日及准入。R8–12核必要证据/路由与Flowchart完整中心NC；RESP完整PRE R11/R12、真实落盘完整肩/自身note实际POST R14/R16通过；FineGRAIN必要Source/中心差额及完整PRE R15、真实SAVE/完整自读/actual POST R18通过。旧Confessions/MSEB/RF的未变必要证据与真实POST复用，单项通过不代DAY。

所有新增拟P及强反侧均按具名小包独核，未知日期不授正式Evidence；R17–22收口全部27题摘/必要最小决定、85日期分流、当前说明与17外部日期保留。03063实际补§3–3.3后确认仅常规早/晚融合GCN与聚类正则组合，原按“两接口”给P的准备态已据新核心事实改C，不因领域、未知日期或工作量删P。普通排除独立样本：02024 RxBench、02079非学习拓扑、03122生物PDE、03091一般代数完整AB；题名止样本核薄膜02168/癌症02091/MRI02088/分子03127/天文03130/量子与Virasoro03171/03172。不是全85贡献全量核验，未翻分页/其余题名止全文/无关附件和实现未全读，未运行论文实验。新增正式三项及两实际Books差额必须完整独核，不以容易NC替未闭中心。

六部分在途稿V3校验与限定diff-check已实际通过，20处本地引用目标无缺，原小时窗/三完整行/整个启动§4含10-13补充逐字保护均实际核对；本次完成态写后再完整通读/复验，结果留canonical，机器不替语义复核。R23实际DAY覆盖全部六候选、分层排除样本、来源停止/日期保留和全部Books处置；root维护计数/State与最终机械QA，本writer不预增本日/自行换日。
