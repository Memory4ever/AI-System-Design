# Nov11 机构来源检查与停点

窗口：2026-11-10 ～ 2026-11-10（北京时间）。执行日：2026-11-11。只每日14来源；本文件是当前原始查询/停止依据，不授全网/全学科无遗漏。2026-11-11T10:58:27+08:00同步：约定发现停止，保留三来源限制，证据/Books普通工作继续。

| ID | 本次实际入口/停止点 | 已获得事实/初筛 | 未决 |
| --- | --- | --- | --- |
| SRC-OPENAI | https://openai.com/research/ → https://openai.com/research/index/；首屏最新Nov6直到Oct26 | 首页feature不作日界。index最上Nov6 BioBasicsBench、Nov4两项、Nov3工程、Nov2LifeVal，无Nov10事件；停止在已越过窗的首屏，不翻历年。 | 无本窗线索 |
| SRC-ANTHROPIC | https://www.anthropic.com/research；Most recent列表最新Nov9 electronics，后Nov6两项/Nov5 | 本窗Nov10列表无事件；不把置顶Nov4当最新。 | 无本窗线索 |
| SRC-GOOGLE-AI | https://deepmind.google/research/ → /blog/首屏Nov至Sep、四具名正文；https://research.google/pubs/ | Nov10三事件已准入/必要完成：AlphaProof真实I、Carbon具体NC、Robotics Only；Omni Nov5窗外。 | Pubs仅year/area，日级目录真实限制隔离，需带日期官方窗口列表重开，不授零 |
| SRC-META-AI | Research0行；官方Publications两页、AI blog Latest/featured；root GET/noscript | Publications Nov4→Oct/Sep后混旧，Blog亦混排；原始有界恢复已R23核，不扩私有API/历年。 | 日目录覆盖外部限制；可验证日期排序/窗口原始结果才重开，不能授零 |
| SRC-QWEN | qwenlm.github.io→qwen.ai/research，本站public retrieval(type=qwen_ai,language=en-US)40条 | 已读40条metadata，最新Sep20 2026；旧pageconfig只到2025不授覆盖；原始当前目录存QWEN_CURRENT_DIRECTORY.json。 | 当前公开暴露范围无Nov10线索，非全渠道召回 |
| SRC-DEEPSEEK | News首屏Sep10、Research Jun24；主页Flash1017定点官方 https://api-docs.deepseek.com/updates/?release=deepseek-coder | changelog明确Date2026-10-17闭合，不以1017名称推日期，未见Nov10窗口线索。 | 有界入口已越窗，停止；不扩旧报告 |
| SRC-MOONSHOT | platform.kimi.com/blog Overview最新Nov7 2025至2024；org10/43；namespace tag @moonshot-ai/kimi-code@2.5.3 release | Nov10官方release/PR4762 e1912c8，1+2+2=5只执行约束域深入完成；具体AGENT-WORKFLOW NC见R29/R32，其他普通fix不全收。 | 已检查；单attempt中断不等turn/tool取消，hardmaxSteps保留，tests非本地复现 |
| SRC-TENCENT-HUNYUAN | 本轮未重试任何入口 | 沿用明确既有CUAStop，未获解除；没有换浏览器/API绕过。 | 隔离；恢复须限制解除/合法继续条件明确，不授覆盖或零 |
| SRC-ZAI | https://www.zhipuai.cn/zh/research 全部/时间排序首屏Aug26至Dec2025；https://docs.z.ai/release-notes/new-released | 两者最新Aug26GLM5.3Flash，后Aug/Jun；已越过Nov10窗，无本窗事件。 | 无本窗线索 |
| SRC-BYTEDANCE-SEED | https://seed.bytedance.com/en/research 与 https://seed.bytedance.com/en/public_papers Newest→oldest | publicpapers首屏最新Oct25Recycler、Sep28WeakSpots、Sep1HarnessDev后Aug，已越过窗；Research无日期Seedream5.5置顶应核实际blog。 | 五topic首屏已实际读至早于窗口：foundation Jun23、visual Nov9、audio Aug5、infra Aug2025、frontier Jul7。Seedream5.5正文明确Nov9窗外，不收Nov10。 |
| SRC-BAIDU-ERNIE | https://ernie.baidu.com/blog/zh/ LatestUpdates | 最新Nov9ERNIEEvolve，后Nov5FlashBase与May9，已越过窗，无Nov10事件。 | 无本窗线索 |
| SRC-XIAOMI-MIMO | 首页Paper8最新Jun29、Blog15标题；前列正文及iframe真实target定点日期 | toolcall Sep27、2.6 Sep22、Code Jun10、UltraSpeed Jun8、inference May30；Flash iframe原文Dec16 2025。第3materials R&D题名范围外，未开领域正文。日期存MIMO_DATE_CONTEXTS。 | 当前暴露入口已越窗，停止不扩More/历年；不授全渠道召回 |
| SRC-MINIMAX | https://www.minimax.io/blog；https://www.minimaxi.com/blog→minimax.cn/blog；https://agent.minimax.io/docs/techblog→code.minimax.io/docs/techblog | 英文首屏含Nov11H3Image（窗外线索）、Oct22MiniApp、Oct19M3.1；中文无Nov10；Agenttechblog最新Nov5两项、后Oct29/27/26/25；跨过窗，无Nov10事件。 | Nov11H3Image属11-12日报窗口，不扩本次 |
| SRC-ARXIV | 12分类Nov10首日导航，按7主题；完整AB CL128/OTHER129/AI55/CVRO63，初校12复用/去重 | 约定主题发现R36收束：CVRO52Y/11N，12806core R41通过；新增52日期/notice/评分已落，四identity R40精确分流。 | 冻结315 arXiv（含9低关闭）＋4机构＝319家族；263普通必要待办，非已证明/全学科召回 |

## 首批Google准入原记录（历史停点，已按上表/R5–R6/R17/R32处置）

1. [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) 2026-11-10；[exact technical PDF](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)页首2026-11-10。完整核心说明及PDF完整摘要已读：untrusted agents写proof，human-approved specification与AArch64semantics/Lean核+heldoutcomparator隔离trustedbase。具体增量：仅生成可编译proof不保证命题未被改写 → heldout spec exactcomparison和机器码级证明 → 验证边界从“检查proof”扩成“检查实际获准命题”；需核spec amendment及assumption，不把Signal域本身当主线。拟入选，后续必要技术域深入。
2. [Gemini Robotics2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) 2026-11-10。完整正文已读至Acknowledgements：新增inference-timephysicalhazardsteering以及ASIMOV-Jailbreak评测；动作VLA/ER分层控制，工业pilot96%并非生产保证。具体增量拟仅限动作物理steerability与语言jailbreak分别测量，不能用一个成功率签整体安全；原文未披露具体控制算法，需据公开证据限定。是否准入而非仅版本指标，请独立校准。
3. [Carbon available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) 2026-11-10。完整核心正文读完：本次publicaccess不同Oct发布；新增adaptivecyber trajectories/perattempt/honesty等安全评价，同时保留distribution局限，公开模型与cyber专用访问区分。拟准入限新安全评价/访问约束实际变化；不能以/swarmpreview多agent通用叙事或榜首数字准入。必要[Safetyreport](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)已实际R6核；原首批此处曾待取，无默认沿用Oct29Books命题。

当前恢复：root R1–R56有效；最终319唯一家族中47必要完成（43 arxiv+Google3+Kimi1，含12884中心H）、9 arxiv局部4分关闭，263普通必要待办。47必要Books=8真实I/6owner actualPOST、19具体NC、19Only、1中心暂缓；已成必要者无普通Books待办。全部319候选及56个已成证据段已进README，不伪写263待审为已核。12587/04408/11967/11365/11688旧公开closure有效；10175/11752/10022/11402/11987必要日期关系外部隔离见R24/R40（后三非全都旧已审）。其余有效Methods/POST复用，Hunyuan Stop未解除，普通待办不改终态。
