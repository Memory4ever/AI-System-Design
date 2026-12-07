# 07-09 增量补查 — 2026-11-13

本轮唯一作者 `jul09_supp_author_nov13`，唯一非作者 `jul09_reader_nov13`。只补 2026-07-08 北京时间自然日；原 10 候选整行/日期评分/URL、旧小时窗和完整旧 §4 不变；真实原稿见 [baseline](baseline-before-supplement-20261113.md)。旧 14 queue 与全月种子不继承为本轮分母。Books 纳入本次，但没有已授写位。

## 来源与入口实际结果

- OpenAI：Mozilla UA GET `https://openai.com/news/rss.xml` 200，1385 items，首 Nov12 2026、末 Dec11 2015；已检查全部 RSS 日期字段。Jul08 UTC 有四条：`government-national-security-partnerships`（机构政策、无模型系统新增机制）、`k-12-educators-practical-skills`（教育项目、范围外）、下列 coding-evaluation 和 GPT-Live 两条。RSS 的发布日与两正文均明确 July8；未向日期字段补造时刻。两个初始无尾斜杠 GET 403，但 web 原始正文可读取，因此正文不列受阻。
- Anthropic：真实公开 GET `/listing/research/default/2` 200，原transport日期命中24（含同日两个team标题），Sep09→May27；保存的正确slug+文章标题抽取23卡。Jul09 `claude-plays-robotics` 与 Jul06 `global-workspace` 夹住 Jul08 `off-switch-dual-use`，已定点读官网和 Alignment Science 核心说明。解析第一次误取 cardTeams.title，第二次改为 slug 后文章 title，身份不由错误抽取决定。原导航抽取见 [official](SUP_OFFICIAL_20261113.json)。
- Google Research：GET `/blog/?page=4` 200，实际可见顺序 Jul15/Jul09/Jul07/Jun30 到 Jun10，窗口无 Blog 条目；不是全 Google Publications 日级覆盖。DeepMind 真分页 `/blog/page/2/` 200，Sep→June，八张 July 卡仅月精度，须定点核正文日期，仍普通待办。
- Meta Research：GET 200 但只有空壳标题，无历史列表，定点搜索 `site:ai.meta.com "July 8, 2026"` 无返回；此搜索不证明零发布，必要历史目录仍缺。
- Moonshot：GET `https://www.kimi.com/blog/` 200，完整当前研究卡 20 项，K3/PerceptionBench Jul16 与 K2.6 Apr20 夹住窗口，无 Jul08 卡。不以旧 Platform Blog/CLI release 替代模型研究入口。
- Qwen：旧入口当前跳转 `qwen.ai`，`https://qwen.ai/blog` 200 空壳但含公开 JS，检索 API 尚待实际恢复；不能因空壳记零。
- DeepSeek：GET 官网 200，当前有模型研究导航和 GitHub org，具体历史目录普通待办。
- 腾讯混元：07-05 既有 CUA 平台 Stop 未解除，本轮不访问、不换 browser/API 绕行。仅该来源历史片隔离；不能断言 Hunyuan URL 或材料违规，不能授零或评分。

arXiv：合法 `client-id=arxiv.content`、`registered:[2026-07-07T16:00:00Z TO 2026-07-08T15:59:59Z]`、page[size]=100，12 页实际 1171 记录（11×100+71），末页 next=false。仅保存所需分类标题导航 422 条，见 [NAV](SUP_DATACITE_NAV_20261113.json)；不是 422 份题摘/候选/已审，也不把 registered 单独改名公开日期。官方 `/list/cs.CL/2026-07?show=2000` 可读，1833 全月标题仅 NAV；后续将按本窗与主题有界选线索，具体潜贡献才读 AB 与 exact-v1/登记组合。

## 首批准入校准（等待唯一 reader）

### OAI-EVAL — [Separating signal from noise in coding evaluations](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)

日期 July8 官网/RSS一致。原约束是用仓库任务 pass rate 估计模型能力；新 audit 将 prompt、tests、gold patch 与 model attempts 联查，揭示隐藏测试可能违背任务描述、实现过约束或覆盖不足；若成立，应把 evaluator/task validity 与模型失败分开，不把通过率直接作能力证据。拟 3+2+2=7；具名评测纠错，深入受影响域，不扩全站。

官网 Methodology 全部核心段与 Discussion 已读：731 公共任务先以 agent filter 标记286，随后多次 investigator+最终人判及每题5名工程师的独立标注；其中 agent 最终200、人工249。原始结果为作者 audit、非本项目复现，flagged subset 的条件化审查不能给全体未标记任务安全保证；两通道人类常见类别与 agent 74%重叠亦不是 accuracy。四类是 prompt误导、缺规格、过严测试、低覆盖；结论是重新审查该 benchmark，作者撤回早先推荐。不据这篇断言所有模型的真实能力或无缺陷新benchmark。拟 owner `PLATFORM-EVALUATION-SYSTEM`；Books 具体正文比较尚未做。

### OAI-LIVE — [Introducing GPT-Live](https://openai.com/index/introducing-gpt-live/)

日期官网/RSS July8；同日 system card `https://deploymentsafety.openai.com/gpt-live` 可读。原约束是串行STT→LLM→TTS丢失声音信息/延迟与单体音频仍等回合结束；新发布明确 full-duplex continuous input/output 与后台异步委派深任务分离，若成立，应把实时会话流与慢任务执行分开建模，而非让慢任务占住说话路径。拟 2+2+2=6 标准必要；只有公开 architecture 与作者受测体验结果，不冒充核验内部实现。

已读 Previous approaches、Continuous interaction、Delegation for deeper work、Evaluations 与 Safety designed for voice：人类比较为匹配5–10分钟会话，覆盖偏好/打断/flow；该页未披露受试者数、统计不确定性、算力/精度/并发/SLO，不能得出普遍低延迟或安全保证。系统卡首页确认 full-duplex/发布日期；未读PDF故不授PDF证据。Jul31后加的SynthID更新不纳入Jul08首次事件命题。拟 owner `MULTIMODAL-REPRESENTATION`，具体Books比较待办。

### ANTH-GRAM — [Modular Pretraining Enables Access Control](https://alignment.anthropic.com/2026/modular-pretraining/)

官网 overview `https://www.anthropic.com/research/off-switch-dual-use` 与 technical blog 均 July8；同一source family只计一项。原约束是拒答/分类器不移除知识、每能力组合重训数据过滤昂贵；新机制是每层MLP扩展可删除auxiliary neurons，按数据域有选择地前向和梯度更新，core batch偶尔启用随机模块；若成立，能力开关可以由预训练期梯度隔离而非仅部署期行为抑制实现。拟 2+3+2=7；重要安全约束仅加深这条命题，不纳AIforScience领域应用。

technical blog 全核心已读：26M 48-topic故事对比五份过滤模型；800M为16B core、每个风险域约40M，GRAM/LoRA/过滤/MaxEnt对照；50M–5B七规模看compute-adjusted loss。新组合/半标签两实验有利GRAM但作者称孤立结果，不支持普适优于LoRA。扩大模型时compute-normalized forget gap增大，不等于绝对能力变小；大模型的被移除域绝对能力仍更高。评价仅NTP loss，不是下游恶意任务保证；生产/frontier、纠缠能力、错误标签都未证。Paper exact identity/版本与必要方法细节待定点恢复，再做深入/Books。

## 后续必要与具体Books判断（待同reader复核）

OAI-EVAL：`PLATFORM-EVALUATION-SYSTEM` 当前 Ch66:1038–1042 的 specification–oracle gap 明确要求 test 约束可由可见规范/base推导、不能把fail独占能力；Ch66:358–360 又区分规格过强/过弱与有限执行测试覆盖，Ch66:3703起保存reference/env/scorer稳定性。三处是具体承载，不是仅主题相似；本篇731/286/200/249与作者推荐撤回保报告，原文未改变既有长期接口。拟具体已有覆盖，不改书。

OAI-LIVE：`MULTIMODAL-REPRESENTATION` 当前 Ch23:2019–2046 已把并行用户流、generation epoch/safe-point、已输出effect和半双工回退分权；Ch23:3387 的前台持续消费后台晚知识、独立会话/队列与首文本/知识/首音分报承载慢任务与实时会话分离。当前官方未公开更细接线，不能强造内部状态gap。拟具体已有覆盖，作者发布事实/5–10分钟偏好保报告。system-card实际表明评测带delegation；adversarial-selected样本非prevalence-weighted，小幅回退与未披露人口同样不能被平均改进抹掉；不声称已读PDF，不纳Jul31更新。

ANTH-GRAM：已恢复并实际读取 [exact-v1](SUP_GRAM_EXACTV1_20261113.json) §2–6/8–9（不是仅摘要）。该arXiv v1提交July9，不能拿它改写July8博客日期；July8技术博客独立披露同一核心机制与限制，paper仅补充必要精确实现/评价定义。§3区分core/aux前向与各自AdamW；p_as控制aux批次更新core概率，p_cr在core批次随机启aux保持可组合，p_af通过调core采样保持预算。§5/6披露800M四域/16B+160M、三seed90%CI（2B/5B只一次）与5B retain异常；§2的compute ratio是拟合baseline loss曲线的反函数比例，不是实际训练吞吐/危险任务能力。512条约0.5M token有限恢复预算保持一致，但其相对训练预算随规模缩小；不授任意攻击鲁棒。§8承认frontier/production、posttraining、entanglement及composability/absorption机制仍未证。未读代码/全附录/实验复现。

GRAM owner比较：Ch28:423–425已承载SGTM的标注数据→前向/梯度mask→移除产物与标签泄漏；没有承载一次训练产生多个可组合能力profile、core批随机aux使删除/启用组合稳健的特定训练消费者。潜在窄差额是“单项可删除 ≠ 任意子集能组合”，不是把所有gradient-routing再讲一遍。拟插SGTM限制后单段，须reader必要/PRE及root明确窄写位后才保存，不先称整合。

## 初始普通待办（历史停点，当前以后节为准）

首批准入独核；其余每日机构与arXiv主题发现；GRAM paper必要域；候选标准/深入证据与具体Books判断；实际需要的Books窄位及POST；本轮Report/DAY/终存FINAL。尚未完成不改称外部终态，不授本日完成。

## 历史实际停点：R16.1之后（当前以Report及下方最新停点为准）

上方是本轮初期事实/拟判断历史，不继承其待办。当前首官方3准入/必要及GRAM真实POST、EVAL/LIVE具体NC已闭；NEC1四必要与两新I实际POST、两具体NC已闭；NEC2 NWM标准/具体NC和ResonatorLM整family中心争议已由同sole R15核。累计新增已处置9＝3真实I/3owner、5具体NC、1中心H，正面必要8；不计争议为正面完成。

具体筛选在SCREEN1/2/3及canonical REVIEW R7–8/R16–16.1：186精确v1完整AB＝130新arXiv事件（05936为同家族重要扩展不基础CD重评/双ID不重计）＋15旧同v1＋21潜日期H＋20贡献前N。三机构新事件另计，当前README143＝旧10＋新133；124普通必要/具体Books尚待执行，不改称终态。DataCite1171、分类标题422及未补AB的236标题均仅NAV，不是更多逐项关闭队列。

每日机构尾层实际恢复：Qwen正确type/language公开retrieval遍历无序40日期；DeepSeek真Updates Jul31→Apr24；MiMo按实际wrapper iframe逐14模型/系统正文日期均窗外、另材料研发卡AIforScience明确N；DeepMind八篇July正文均Jul14–30。GooglePubs日级、Meta历史、既有CUA Stop涉及的混元历史片、MiniMax旧Agent历史继续隔离；混元不访问/不绕行，不说材料违规或授零。

官方arXiv十二主题分类的合法2026-07页面，按本窗registered身份有界标题补检，见SUP_ARXIV_OFFICIAL_THEME_NAV_FIXED。首轮提取器只接受双引号class导致title=null，初件只transport/ID不作标题审阅；已实际恢复单/双引号后12类均200、零缺title，342唯一交集标题与已读DataCite NAV 341逐字同，唯一05736只是HTML实体&amp;解码，分子科学题目明确暂缓不扩AB。CL1833全页、LG/CV各2000实际条目/已跨本窗ID段，其他以原件实际shown/first/last为准，AI最多2000含crosslist不宣全月完整；12页均仅NAV不作日公告。主题为foundation/Transformer/MoE/学习与优化、GPU训练/通信/状态/调度、推理工具Agent、生成/World Model/VLA、kernel/compiler/runtime、RAG/记忆/协作，不泛化整类。

21潜日期身份各有exact-v1/history、arxiv.content/findable registered原件与正常EDT最早公告界；实际包络跨日不截目标日。官方月目录不能提供实际daynotice，exactabs/hist亦无直接日公告；05397/05438/05483的具名官方域精确搜索无返回不当零。若日公告到达只重开对应身份，不为无具名早稿遍历全渠道或90天catchup。

当前无Books窄位；下一普通必要按真实候选继续（5–6标准，安全/纠错/confirmedgap只加深受影响域），其后同sole具体Books/必要实际POST、DAY和最终SAVE/FINAL。未授DAY，不stage/commit/push，不重已成Source/POST。

### R17–R20实际后到进度

NEC3 05596/05615标准及真实gap、逐字PRE与root两精确位后的真实SAVE/selfread/同sole R19 actualPOST已闭；NEC4 05552具名测量必要/三因子gap与逐字PRE、root Ch66精确位后真实SAVE/selfread/R20 actualPOST已闭，VEIL必要/Ch5具体NC由R18通过。当前新增13处置＝6真实I/5owner＋6NC＋1中心H，正面必要12/普通120。所有窄位已释放，不重已成层。README143行实际同步四条状态/同题同URL§4、V3及限定diffcheck通过；旧10行/整个旧§4连续保护继续成立。05552当前行本已v1长题名，reader R19撤回针对较早快照再改标题的要求；Methods/日期/分数未动。下一已开始读05609/05582必要域，尚未交Gate，不提前处置其余普通项。

## R83后历史停点：正式133处置同步（完成以Report及同sole最终核验为准）

后续必要与唯一Books差额见NEC1–34、正式Report逐项§4及canonical R1–83，未变化的来源/日期/准入与有效POST复用，不重抓。最后三个获root精确位的Ch24 05531/05733及Ch5 05653均已真实SAVE/selfread、同sole R83 actualPOST通过且位释放；2026-11-13T17:51:54+08:00 Report已实际同步143＝旧10＋新133，新133＝52真实I/20owner＋75具体NC＋6中心争议隔离，正面必要127/普通候选必要与Books0。SHA `55920b69cfd9ee2aab38759f763feb9c8dd4e5e884e07651c7b79970b4e33fcd`，V3/限定working diffcheck0、280本地引用缺0、旧10整行与整个旧§4连续保护实际已核。既有cached EOF空行警告保留，不动index、不称cached通过。

发现范围仍是前述186题摘/有界主题导航及实际机构暴露集合，不扩全分类/全网召回；六中心争议、21日期潜身份及四具体来源历史/平台片继续隔离，不能支持正面Books或无遗漏。剩余可执行仅same sole DAY、完成SAVE及actualFINAL，未由普通0预签本日完成。
