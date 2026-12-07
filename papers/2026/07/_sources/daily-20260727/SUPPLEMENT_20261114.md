# 2026-07-27：Jul 26 遗漏补充的来源与筛选依据

作者：`/root/jul27_supp_author_nov14`。本轮仅新增处理北京时间 **2026-07-26** 自然日；保留旧小时窗、40 条旧候选完整行及整个旧 §4。真实运行前稿为 [baseline](baseline-before-supplement-20261114.md)，不从 Git HEAD 伪造 baseline。当前合同、统一 Prompt、每日来源组与 arXiv 主题、ROADMAP 均本日重读；State 仅用于本日 ownership 路由。

## 实际检查方式与边界

2026-11-14 20:59～21:09+08，本日重新请求下列官方入口；21:15独核指出MiniMax另列Agent Tech Blog未记停止点后，仅追加该官方目录1次请求；后续按同一root指出的Meta实际Next沿页2/3恢复目标附近目录。每个 `_20261114.json` 保存请求 URL、最终 URL、检查时刻、HTTP 结果、字节数或具体失败；同名前缀 `.raw.gz` 为原响应，`.txt` 为便于阅读的派生文本。少数 DeepMind 响应本来已 gzip 编码，`.raw.gz` 内仍保留该响应字节，需要再解一次；派生文本已恢复，不把编码问题当外部正文缺失。`fetch_20261114.py` 是本日采集辅助，不是独立证据审阅。

只检查目标日附近暴露的目录/日期段及必要的日期原件；不读窗外 Methods，不扫描 Weekly 来源、Live 或 2025。机构目录当前状态只支持其实际暴露切片，不证明整个机构或所有发布渠道无遗漏。

| 每日源 | 本日入口、实际范围与停止点 | 判定与原件 |
| --- | --- | --- |
| SRC-OPENAI | Research 页原生请求403，官方 RSS 初次超时后再次正常取得；RSS共1387个item，日期覆盖到2015，按RSS原始时区换算BJT再过滤Jul26。相邻公开条目Jul23→Jul27，本日无命中，未读窗外正文。 | `OPENAI_FEED_RETRY_20261114.raw.gz` / `.json`；403和首次超时记录仍保留，不继续列为外阻。 |
| SRC-ANTHROPIC | Research HTML的首批可见24篇仅到Sep17；其related graph混有news，不能将136个publishedOn当136篇research。原生前端 `ANTHROPIC_JS_9_20261114.raw.gz` 的module792145、eQ/FilteringListing公开了 `/listing/{kind}/{segment}/{page}`。本日据此重新取Research default page1/page2，各24项；page2 Sep17→Jun3，已越过目标日，Jul28 cryptographic weaknesses→Jul24 Project Pilot之间无Jul26。 | `ANTHROPIC_LIST1_20261114.raw.gz`、`ANTHROPIC_LIST2_20261114.raw.gz`；`articleType=research`与`publishedOn`分开核验。HTML相关图谱68个可由title/slug/type/date识别的唯一项只是辅助，计数不代表完整目录。 |
| SRC-GOOGLE-AI | DeepMind Research→Blog原生分页；正确路径 `/blog/page/2/` 跨Sep→Jun，July相关卡片回到原文恢复日期：Robotics2/ER2 Jul30、Lyria3.5 Jul29、Gemini3.6/3.5 Flash/Cyber Jul21、bioresilience Jul16、ATL Saathi Jul14。Google Research官方RSS100 item覆盖到2025-12-04，换算BJT过滤Jul26无命中；相邻Jul23→Jul31。Pubs的2026过滤页只提供年级身份，不能授当日公开覆盖。 | `DEEPMIND_ACTUAL2_20261114.raw.gz`；必要日期原件 `DEEPMIND_JULY_4/5/6/7_20261114` 与 `DEEPMIND_OUTBOUND_0/1/2_20261114`；`GOOGLE_FEED_RETRY_20261114.raw.gz`；`GOOGLE_PUB2026_20261114.raw.gz`。仅隔离Pubs日级日期层，Blog/RSS检查有效。 |
| SRC-META-AI | 首查Research原生页面；派生正文受客户端表达限制，转为web读取原生Blog与Publications。Blog当前可见跨窗条目Jul27 assistive robotics→Jul21 Genesis，不含Jul26。Publications首页2026部分仅Nov4→Oct14，混入旧年条目且有Next，不能停此授覆盖；按真实Next依次到`page=2`（Oct14→Aug4）、`page=3`（Jul29→Jul17→May6）后已跨目标日，无Jul26目录事件，停止、不点正文。旧年份/临床等宽列表未变成逐项题摘队列。 | `META_20261114.raw.gz`、`META_BLOG_20261114.raw.gz`、[web原生Blog读取](web-native-alternates-20261114.json)、[Publications页1](meta-publications-native-view-20261114.json)、[实际Next页2](meta-publications-next2-20261114.json)、[实际Next页3](meta-publications-next3-20261114.json)；仅授实际Blog及Publications目标附近日期段，不宣称全机构召回。 |
| SRC-QWEN | GitHub旧首页仍停在2025，不以旧research-list60关掉当前源；新Qwen Research及原生v2 `/api/v2/article/retrieval?type=qwen_ai&language=en-US` 返回data.articles40项，无分页字段。逐项核对extra.date，目标日无事件，July可见为Image3.0 Jul21；原文JSON-LD可与extra.date核对，不把data内容篇数变成当日命中数。 | `QWEN_NEW_20261114.raw.gz`、`QWEN_V2_20261114.raw.gz`，保留旧首页作入口边界证据。 |
| SRC-DEEPSEEK | 首页Research导航与官方API Docs Change Log；后者完整可见日期段Jul31→Apr24，无Jul26事件。内文提到的Jul24是旧model-name停用期限，不是本日发布事件。 | `DEEPSEEK_20261114.raw.gz`、`DEEPSEEK_NEWS_20261114.raw.gz`；不扩扫每周runtime版本。 |
| SRC-MOONSHOT | 新 `www.kimi.com/blog/` Research目录，当前可见2026-10-24→2026-07-16→2026-04-20；另有2025-09-05，不能误写成2026年9月。目标日无可见事件。 | `KIMI_20261114.raw.gz` / `.txt`，不是复用其他日期覆盖。 |
| SRC-TENCENT-HUNYUAN | Research动态目录受既定平台限制，本轮没有重试该受限会话，没有换browser/API绕行；精确Stop最终URL未知，不能虚构新失败响应或泛化为全机构禁令。另正常首屏检查官方Tencent-Hunyuan GitHub与Tencent/llm.hunyuan.T1，未取得Jul26可确认事件；这不填平Research目录片缺口。 | `HUNYUAN_GITHUB_20261114.raw.gz`、`HUNYUAN_T1_20261114.raw.gz`。Research目录片明确终态隔离，恢复条件见日报§5。 |
| SRC-ZAI | 原生Research全部当前可见条目及嵌入日期；跨Jul26为Aug14→Jun16；正文updatedAt不改名为published date，Jul30 updatedAt不是本窗研究。 | `ZAI_20261114.raw.gz`。 |
| SRC-BYTEDANCE-SEED | Publications page1/13按新→旧已覆盖Oct25→May26，跨窗为Aug6→Jul23；Research/Blog暴露段跨窗Jul31→Jul20。到早于目标日即停，不进入其余12页。 | `SEED_20261114.raw.gz`、`SEED_BLOG_20261114.raw.gz`。 |
| SRC-BAIDU-ERNIE | 技术Blog当前Latest Updates片段Nov5→May9跨目标日，无Jul26；不因列表当前只暴露少量条目宣称全站无遗漏。 | `ERNIE_20261114.raw.gz`。 |
| SRC-XIAOMI-MIMO | 首页Paper最新Jun29；Blog15条当前暴露卡片，其中PFAS/new materials明确AI for Science暂缓。其他相关条目使用原生router frontmatter和实际内页恢复：Code Jun10、TileRT Jun8、inference May30、V2.6 Sep22、repetition Sep27；七个型号iframe原文V2.5/Pro Apr22/Apr27、ASR/TTS April2026、V2/Pro/Omni/TTS Mar18。月级April足以排除Jul26，不补造日。HSS/safety原生frontmatter为2025-12-19/18。没有把无日期首页直接作零命中。 | `MIMO_20261114.raw.gz`、`MIMO_ROUTER_20261114.raw.gz`、`MIMO_V26_INNER_20261114.txt`、`MIMO_CODE/INFERENCE/TILERT/REPETITION_20261114`、七个`*_INNER_20261114`。 |
| SRC-MINIMAX | 中英Blog当前Research列表日期跨目标Jul31→Jun9，前者H3发布不搬到Jul26，June theorem proof不回读正文。另按Agent Tech Blog原目录单次请求，重定向`code.minimax.io/docs/techblog`，当前暴露12条Nov5→Sep19，无旧目录历史页；到此停止，不查正文/全部repo。新Code可见片不代旧Jul26覆盖，旧历史片单独终态隔离。 | `MINIMAX_20261114.raw.gz`、`MINIMAXCN_20261114.raw.gz`、`MINIMAX_AGENT_20261114.raw.gz` / `.json`。 |
| SRC-ARXIV | 四主题族：model/Transformer/MoE；GPU/kernel/inference/training/compiler；Agent/tools/RAG/memory；multimodal/world-model/VLA/diffusion，分类范围覆盖CS入口而非只CL。第一次from=to表单报错，已修为Jul26→Jul27相邻日range，但四组仍无结果。具名正常日正控FlowEvo（旧精确身份2607.21596，Jul27公告）使用Jul27→Jul28同过滤仍0，故目标查询不得授正面覆盖。CL July月表仅查漏身份线索，无日级公告段，绝不将1833行扩成逐项池。 | `ARXIV_*_RANGE_20261114.json`/`.raw.gz`、`ARXIV_POSITIVE_RANGE_20261114`、`ARXIV_FLOWEVO_20261114`、`ARXIV_CL_20261114`。本日官网公告规则说明US周五/周六不公告；对应BJT周日无常规公告只是日程约束，单独不授零。 |

## 准入校准与具体排除/隔离

首批新候选为 **0**，不是把旧40项降池。root已实际读取Qwen40日期、Kimi、ZAI、Seed两目录、MiniMax中英、ERNIE日期切片，并确认只授暴露有界范围；MiMo PFAS标题N通过。后续取得的Anthropic公开listing与RSS等交root做同一轮独立复核，不新派reader。

- **N-SCOPE-MIMO-PFAS**：`MIMO_20261114.raw.gz` 的 `id="blog-list"` 下第三条 `How Xiaomi MiMo-V2.6-Pro Boosts Productivity in New Materials R&D`，紧接description为PFAS capture的文献、分子设计、dry-lab。与ROADMAP暂缓AI for Science直接一致，标题明确且无纠错/安全信号，不准入；日期未核实、不为这项另开日期请求。其余相关Blog不可用这个N代替，已按上表逐条恢复日期。
- **N-DATE**：官方日期字段已在目标日外的目录条目，不读窗外Methods、不评分，不能称“贡献不足”；例如Anthropic Project Pilot Jul24、Qwen Image3.0 Jul21、DeepMind Robotics2 Jul30、MiMo inference May30。
- **arXiv日期污染线索2607.23517**：辅助搜索曾把它显示为Jul26 preprint。官方abs `ARXIV_23517_20261114.raw.gz`明确唯一v1为 `Sun, 26 Jul 2026 07:34:14 UTC`，只是submitted。按已采官网日程，该提交最早常规公告为US Monday Jul27 20:00，即BJT Jul28，故不能当Jul26 arXiv公告。未据此断言全球首次公开，不假造DataCite字段；无具体早稿身份就不无限追假想早稿。此身份不进本日候选或Books；若日后出现Jul26作者公开正文，只定点重开该family的日期归属。
- **Google Pubs日级日期、arXiv历史索引、Hunyuan目录片、MiniMax Agent Tech Blog旧历史片**是来源层终态保留，不等价于零论文、候选已证实或覆盖通过。其余确定性入口继续完成，不因它们重跑全站。

辅助搜索仅恢复线索：见 [topic queries](topic-search-20261114.json) 与 [首批补线索](search-west-and-cn-20261114.json)。其空结果不替代官方证据。最初原生分页参数尝试（DeepMind `?page=`、Google `?p=`）返回与首页同哈希，已发现无效；DeepMind改用真实`/blog/page/2/`，Google改官方RSS，不拿无效页计作覆盖。第一次DeepMind链接提取曾混入导航/非July文章及远端页，现仅采纳上述实际July卡片与日期原件；其余保存响应不是当窗待办、候选或覆盖依据，没有展开正文研究。

## 本轮采用边界

确认新增候选0、确认新增Books0；保留40条旧候选、旧窗口与原§4，不重新认领旧15次Books写入为本轮产出。原完成标签只代表旧批次；本轮唯一非作者root已按实际材料与六部分作R3日级验收通过，作者据此落实完成状态并真实保存。普通待办无。四类隔离不支撑全渠道无遗漏、性能、安全或正面Books结论。
