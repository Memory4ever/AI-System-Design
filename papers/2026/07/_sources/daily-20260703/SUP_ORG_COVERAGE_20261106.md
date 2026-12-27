# Jul03补查：机构Jul02自然日切片

本日执行，原件可复用但范围/相邻日期与停止点按BJT Jul02实际核；不借原件目录名Jun27或其他日报的技术判断。下列共同原件目录为 `papers/2026/06/_sources/daily-20260627/RAW_ORG_*`；动态AX只取该目录 `ORG_IAB_ROOT_20261105.md`、`ORG_DISCOVERY_20261105.md`的原字段，不沿其Jun26结论。日期只按原精度；月级整段在窗外即可排本日，不能补造日/时刻。机构发现不是全站每个渠道无遗漏证明。

| Daily源 | 本日实际切片/相邻日期/停止点 | 结果与边界 |
| --- | --- | --- |
| OpenAI | 官方RSS原件1359items，最早2015-12-11、最新Nov04；实际BJT Jul02无item，邻界下Jun30 17:00“adoption expanded”、上Jul07 08:00“Australian Payments Plus” | RSS窗口已查；不把feed零推成全站零 |
| Anthropic | 七team实际Jul02上下界：alignment Jul8→May8、economics Jul14→Jun26、engineering Oct13→May25、frontier Jul9→Jun18、interpret Jul6→May7、societal Jul13→Jun12、science Aug10→Jun8；News另发现官方Jul2 CJS全文 | CJS本日已有Source/Ch66实际POST，不复扫附件；team零不是全站零，官方仅Jul2不补UTC |
| Google DeepMind | 官方page2标题区从Aug跨July到June/May。July八标题中Genesis Mission资金/科学应用明确范围外；余七官方正文datePublished：RoboticsER2/Robotics2 Jul30、Lyria3.5 Jul29、FlashCyber/3.6Flash Jul21、bioresilience Jul16、ATLSaathi Jul14，下一June区已在目标前 | 相关July卡已有限核日期（本日SUP_ORG_DETAIL_ER2/ROBOTICS2/LYRIA35/CYBER/FLASH36/BIO/ATL_20261106.html原件），未见Jul02；目录按月份不直接当日证据，八标题不等八技术审阅 |
| Google Research Blog/Pubs | 本日复用07-02的官方July月片六entry：Jul30、Jul22两条、Jul15、Jul9、Jul7。Pubs旧/本日新`SUP_GOOGLE_PUBS_20261106.html`均当前year index无datePublished/日过滤；定点`site:research.google/pubs/ "July 2, 2026"`无相关原件 | Blog月片有界已查；Pubs历史日级列表精确缺额，current2026不是历史Jul02完整证明，搜索无命中不判零 |
| Meta/FAIR | 官方Publications 2026页2原字段：Jul29 RLcode、Jul17 analogy、Jul13 SEMBER、Jul3 physicsvideoWM→Jun29Brain→Jun5retrieval。Blog1 Jul7/9/21/27→Jun29→Apr8；Blog2 Mar27更旧 | 本日上下界已跨过，featured不严格排序不授全渠道完整性；不研究窗外标题Methods |
| Qwen | 实际一次加载更多后的十项rawAX，Jul21Image3→Jun23AgentWorld→Jun16RobotSuite，下一loadmore仍在、footer2026 | 目标切片跨过；不称更旧未展开或全站零 |
| DeepSeek | Research10条最新Jun24V4→Feb25DualPath；News Sep10V4.1→Apr24preview | 已查实际研究/发布切片，原列表/正文不迁作Jul02 |
| Moonshot/Kimi | Research19条至footer，Jul16K3PerceptionBench→Apr20K2.6；platform Blog露出的2025内容不证2026历史空。Code changelog两Jul2条并本日releaseJSON精确0.22.0/.1 published03:14:35Z/13:58:56Z | Code同family两个事件标准文档证据/日期与具体NC已过；不把research空替code；Blog旧入口暴露范围有限 |
| Hunyuan | 官方Research“全部”13条/footer，Jul6Hy3→May21HyMT2 | 目标切片已实际跨过，GitHub不是普通PR扫描义务 |
| Z.ai | 官方Research15条最新Aug26GLM5.3Flash→Aug14GLM5.3→Jun16GLM5.2→May20ZCube→Apr29旧项 | 当前研究切片目标已跨过，不借品牌/当前版本判断历史 |
| Seed | Pubs20/page1，共13页/247，Jul6EdgeBench→Jul1MSQA→Jun30Seed2→Jun19science；五Blog分类实际范围Foundation Jun23/19、Visual Jul31Seedance2.5/Jul8Seedream5→Apr23、Audio Jul20→Apr9、AIInfra最新Aug14 2025、Frontier Jul7EdgeBench→Dec2 2025 | 目标入口切片已查，不把2025 Aug当2026；AIforScience标题不引入候选。未用当前top页替全年完整性 |
| ERNIE | 官方Blog页1 May9→Apr30→Nov2025，page2更旧 | 实际窗口切片已跨过 |
| MiMo | Paper八条/footer Jun29MOPD→Mar13ARLTangram；Blog真实More展开15卡。已定点toolcallrepetition Sep27、CodeJun10、TileRTJun8、pipelineMay30；Flash真实card的官方iframe time为December16 2025（datetime月级2025-12）；HSS原route Dec19与正文Dec22只保2025-12；Safety是额外页面不代替Flash。七早先无日期卡经公开routeJS→chunk→所明示iframe合法恢复；MiMo2.6总介绍经真实canonical的iframe恢复Sep22，见下 | 实际15卡相关切片日期/范围已闭，无Jul02相关entry；不从footer年份或URL版本猜日期，不授全站零 |
| MiniMax | EN14/ZH15 Blog卡：Jul31H3→Jun9MaxProof→Jun1M3；Agent旧techblog现入口十卡Sep19–Oct29，llms index已变CodeDocs，本日site sitemap-index→sitemap0仅8个当前产品/skill页，无legacy blog URL | 主Blog切片已查；旧Agent历史Jul02切片未恢复，公开sitemap/currentdocs与定点搜索无命中不授历史零，隔离只此旧渠道 |

## MiMo无日期卡有限恢复

本日原件 `SUP_ORG_MIMO_mimo-*_20261106.html`有七项只返回app shell；不是没有内容。读取原公开router给出的chunk ID/hash（`SUP_ORG_MIMO_CHUNK_{954,3887,8818,1840,1354,5718,4372}_20261106.js`）后，只访问其中公开iframe src，不执行任意JS/内部API。各本日 `SUP_ORG_MIMO_IFRAME_*_20261106.html` 的真实 `<time>`：

- v2.5-ASR、v2.5-TTS：`datetime="2026-04"`、April2026；月级整段早于Jul02，不补Apr1。
- v2.5：Apr22 2026；v2.5-Pro：Apr27 2026。
- v2-Omni、v2-Pro、v2-TTS：Mar18 2026。

所以这七具名卡已解除Jul02日期缺口，无需Methods。MiMo2.6总介绍的`/mimo-v2-6/index.html`与`/mimo-v2-6/`只shell、官方HF Pro-RL README仅year；随后使用README明示的真实canonical **`https://mimo.xiaomi.com/mimo-v2-6`**（无尾斜线）取得9799byte页面，真实iframe src是`/mimo-v2-6/article.html`，本日[`SUP_ORG_MIMO_V26_CANON_20261106.html`](../../../11/_sources/daily-20261110/mimo-v26.html)及[`SUP_ORG_MIMO_V26_ARTICLE_20261106.html`](../../../11/_sources/daily-20261110/mimo-frame-v26.html)已保存。正文明确`<time datetime="2026-09-22">September 22nd, 2026</time>`，故该卡窗外，不靠后续文章倒推。Materials R&D卡按题意是科学应用，不扩为本日模型机制候选。至此本次MiMo具名无日期卡恢复闭合，不把shell或初次日期regex遗漏当真实外部阻断。

## 外部保留与当前普通事项

Google Pubs历史日级目录、MiniMax旧Agent历史目录在当前合法入口/年份页、月片旁证、sitemap或精确搜索后仍无法证Jul02完整切片；不用于候选/Books正面证据或无遗漏断言。以后有带原始日期的当日官方列表/分页或机构历史档案，只重开该入口/日。MiMo本次日期普通恢复已完成，其余来源的已查也只是上述主题/时间切片，不声明机构历年或全网无遗漏。
