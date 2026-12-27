# 07-20 Daily 遗漏补查依据

作者：/root/jul20_supp_author_nov14。检查日：2026-11-14（BJT）。仅 own `papers/2026/07/20/README.md` 与本日 `_sources`，无 Books/State/索引写入。

## 1. 真实启动基线与授权

原稿126行、SHA256 `fee03d2cd71845a6ac7b32fc400dcd33c1a7c2e44e7dd9b12d680c4f8cbf4731`，本日启动Report与_sources均无dirty。全仓已有大量 staged/unstaged变化，均保留。原五候选完整行、原hour窗 `2026-07-19T09:00:00+08:00 ～ 2026-07-20T09:00:00+08:00`、整个旧§4连续保留；[原稿](baseline-before-supplement-20261114.md)由本次实际磁盘内容通过apply_patch保存。旧357/62 denominator、14移入queue与10项recovery packet是不同旧版本，只作身份/证据恢复线索，不继承候选规模或研究任务。

任务是补Jul19完整自然日的遗漏，不创建缺失Daily、不做Live/Weekly、不跨日载技术正文；旧State198/279/07-20未分配只作启动路由。root独立复核，不由作者写其结论。

## 2. arXiv 与日期角色

- [当前官方availability原页](SUP_ARXIV_AVAILABILITY_20261114.html.gz.b64)保存完整HTML，`base64 -D -i <文件> | gzip -dc`可读。当前规则明确new/replacement/withdrawal/cross-list同随公告处理；美东周五/六不公告。另存[2025-01-06版本原文](../../../../2025/11/_sources/daily-20251112/R1105_rules2025.raw)，URL为 `https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md`，相同公告节奏适用于历史目标期。
- Jul19 BJT00:00–24:00对应EDT Jul18中午至Jul19中午；下一EDT Jul19 20:00公告落Jul20 08:00BJT，不在新增窗。只说明常规公告批次，不能说明作者其他渠道无发布。旧五项均按原Jul20 08:00完整保留，不因本轮空常规窗迁日期。
- 一次 `lastUpdatedDate`宽分类请求响应title实际改成不一致的submittedDate且返回窗外项，拒绝用作覆盖或候选依据，未将其总数或返回正文变队列。随后修正为只读GET `/api/query`，参数 `search_query=submittedDate:[202607181600 TO 202607191559] AND (all:"large language model" OR all:transformer OR all:agent OR all:"world model" OR all:VLA OR all:GPU)`，start0/max5。实际[响应字段](SUP_ARXIV_TOPIC_20261114.txt)有113个匹配、仅取5身份；它们的published是提交口径，不是公开日，不能授本窗资格，也不是113篇完成筛选。该页作为有界题名/身份补线索，未翻页或将整个分类/月份转待办。
- 历史分类URL尝试：`/list/cs.CL/2607?...`404；`/list/cs.CL/2026-07?skip=0&show=2000`可见1833条月目录头，但未把月目录转逐项队列或声称本日全量题摘。一次误取pastweek返回当前日期头，被拒绝作本窗证据，未纳入技术分析。
- [OpenAI Misalignment完整目录](SUP_OPENAI_DATE_ROLES_20261114.html.gz.b64)中Using peers…一行依次为Activity Jul19、First posted Nov10、Updated Nov10；incident/发现日期不替代公开日期。[对应原页](https://alignment.openai.com/misalignment-reports/using-peers-work-to-gain-unauthorized-access-to-openai-research-infrastructure/)只作窗外日期关系，不展开安全技术结论。

## 3. 有界来源与恢复

实际来源范围、结果和停止点已写正常Report§2。下面保留首稿恢复经过；其中OpenAI/Anthropic/DeepMind/MiMo的初始缺段判断已由root指出仍可执行，并由§6的新原件与实际检查替代，不能据首稿再声称终态。当前返回数据可变（页面nonce/request_id会使整响应SHA不同），不将hash差异当研究变化，也不把索引日期改名实际first-public。

- [Google/Seed/ERNIE/MiniMax目录工具可读原片](SUP_OFFICIAL_DIRECTORIES_20261114.txt)：Google Research `/blog/2026/07/`六日期；Seed Research与public_papers p1/13跨窗；ERNIE从Blog沿链接进Research All；MiniMax英文研究列表。均只看窗段标题/日期和相关发布线索，不审窗外全文。
- [更多目录原片](SUP_ADDITIONAL_DIRECTORIES_20261114.txt)：DeepSeek更新、Kimi当前Research、Meta Blog p1、MiniMax Agent、ZAI Release与OpenAI Release。工具输出有显示截断的区段只按实际可见范围使用，不据未显示行断言覆盖。
- [Anthropic当前序列字段](SUP_ANTHROPIC_DATE_COVERAGE_20261114.json)：curl `--compressed -f -L -sS --max-time 30 https://www.anthropic.com/research`，解压后抽取title/publishedOn，69唯一对、136字段；Jul19字段0不是历史全目录0。[July原对](SUP_ANTHROPIC_EXTRACT_20261114.json)保留原名。Research首屏未到七月，未返回历史段在Report隔离。
- [Qwen动态壳及script列表](SUP_QWEN_SHELL_20261114.txt)：原入口跳转新站，web空解析不算没有文章。公开前端 `https://g.alicdn.com/qwenweb/qwen-ai-fe/0.0.89/js/p_home-index.js`实际含 `/api/v2/article/retrieval` 与GET `type:qwen_ai,language:en-US`。只读GET `https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US`返回success true、40当前身份、data仅articles键。[目录extra原字段](SUP_QWEN_DATES_20261114.json)先保存，root指出不能当正文first-public；作者按其要求仅抽40个content的datePublished、article:published_time及time头，[原日期片段](SUP_QWEN_BODY_DATES_20261114.json)全40有两字段一致、无Jul19。Image3.0 extra Jul21/正文Jul16，AgentWorld extra Jun23/正文Jun22，FlashNext extra Aug26/正文Aug3；明确元数据角色，未读40篇Methods，未按extra重新归属。这些字段不能证明历史删除与全球首次公开。
- [ZAI Research恢复字段](SUP_ZAI_RECORDS_20261114.json)：web两次timeout后，直接curl `--compressed`恢复可读SSR HTML；16当前文章身份及13可见日期，Aug14→Jun16跨窗。`createAt`与显示日保持原角色，不用上传媒体的createdAt/updatedAt判公开。[恢复过程字段](SUP_ZAI_SCHEMA_20261114.txt)显示为何必须筛掉媒体时间。
- [Meta提取](SUP_META_EXTRACT_20261114.json)只支持返回Blog日期切片；Publication官方路径不可用，不能借辅助global_search的当前Blog结果授论文完整覆盖。
- [MiMo当前Paper日期片](SUP_MIMO_DATE_HEADERS_20261114.json)：官网八项Paper，当前2026最新Jun29。Blog15标题无日期；More是button，无可用href。只查看官网指向的主index公开脚本（22,556B），未得到历史Blog日期映射；GitHub组织首屏及精确目标日域检没有定点恢复线索。无日期标题不能全判窗外；More段有限隔离。
- Hunyuan Research“全部”目录继承平台Stop，本轮请求0；没有切换会话、浏览器、API或交他人绕过。普通独立来源恢复不受其影响。

域名限定辅助检索的实际组（搜索没有命中只表示该检索返回，不表示源无发布）：

1. `site:openai.com "July 19, 2026" research`；`site:anthropic.com "Jul 19, 2026"`；`site:deepmind.google "July 19, 2026"`；`site:research.google "July 19, 2026"`。OpenAI命中incident日，已按官方First posted排除。
2. `site:qwen.ai "2026-07-19" OR "July 19" OR "Jul 19"`；`site:deepseek.com "2026-07-19" OR "July 19"`；`site:moonshot.ai "2026-07-19" OR "July 19"`；`site:zhipuai.cn "2026-07-19" OR "7月19日"`。无结果。
3. `site:seed.bytedance.com "2026-07-19" OR "Jul 19, 2026"`；`site:ernie.baidu.com "2026-07-19" OR "7月19日"`；`site:mimo.xiaomi.com "2026-07-19" OR "July 19"`；`site:minimax.io "2026-07-19" OR "July 19"`。无结果。
4. `site:arxiv.org ("LLM" OR "transformer" OR "agent") "Sun, 19 Jul 2026"`与`site:arxiv.org ("world model" OR "VLA" OR "GPU") "19 Jul 2026"`无明确目标公开事件；不将无命中当日期证据。机构月份Blog检索仅为恢复入口，命中周边日期后回原目录确认；未把搜索排名作为技术准入。
5. 为缺段再定点 `site:mimo.xiaomi.com "July 19, 2026" OR "2026/07/19" OR "2026-07-19"`；ZAI同日多日期格式；Google Pubs同日加model/training/inference/agent；Meta Research同日。无结果，不取消历史缺段。

## 4. 候选与Books边界

确定新增候选0、新评分0、新Books写入0，不是全网零事件。旧五完整行及整个旧§4保护；本轮没有实质新证据触发旧技术层重审，旧出处不自动等于新窗准入。没有Books修改，因此没有虚构PRE/POST或为制造差额改书；旧Books结果依原有效记录复用，当前新增仅做来源/日期与安全边界。

## 5. 作者读回与独立复核停点

首稿曾将四处仍可恢复的来源提前标为终态，root明确未授Source/DAY；已按§6实际补齐，不以先前QA或“进行稿可校验”冒充语义通过。当前root独立SOURCE/DAY与实际完成态验收仍待处理，不由作者自己签完成；完成保存、完整磁盘自读QA与实际FINAL顺序仍待后续记录。

进行稿已实际保存，作者随后从磁盘完整读回138行Report（当前SHA256 `674fe42f7d68fae0fd0e806fc16219a72ad6c5a27629ebcb45a6dc799616d727`）。机械核验：旧五完整行各1，整个旧§4 7676B连续1，原hour不变；11报告本地链接缺0，8份新增JSON可解析，两份原页gzip完整性通过。`validate_research.py --report papers/2026/07/20/README.md`与限定`git diff --check`通过。首次格式失败只因baseline名字不合现有显式冻结日期约定，已apply_patch移动为`baseline-before-supplement-20261114.md`、SHA仍fee03…，未改候选日期、旧§4、校验脚本或任何技术判断。此为进行稿QA，不冒充实际完成稿或独立复核。

## 6. root指出的四处普通恢复已实际补齐

1. **OpenAI完整RSS。** 实际GET `https://openai.com/news/rss.xml`，可读XML843659B；[原字段提取](SUP_OPENAI_RSS_DATES_20261114.json)含1386当前身份计数、最早/最晚条目及所有七月title/link/pubDate。此数字只是feed返回身份，不是待筛分母。相邻是Jul20 10:00GMT和Jul17 10:00GMT，覆盖完整BJTJul19空档；这让先前Publication首屏403不再成为整源“无法恢复”。只授当前官方feed，不授历史删除/所有未收录材料。incident/firstposted分责仍保。
2. **Anthropic真实team列表。** 实际沿Research页面team链接读[Alignment](SUP_ANTH_ALIGN_20261114.json)、[Engineering](SUP_ANTH_ENG_20261114.json)、[Frontier Red Team](SUP_ANTH_RED_20261114.json)、[Interpretability](SUP_ANTH_INTERP_20261114.json)，日期序列分别Aug28→Jul8、Oct13→May25、Jul24→Jul9、最新Jul6，各到本窗之前；不再用69序列化对声称已到目标日。为不漏Research中其他可有评价含义的team，另定点[Economics](SUP_ANTH_ECONOMICS_20261114.json)与[Societal](SUP_ANTH_SOCIETAL_20261114.json)的当前列表，仅日期标题，分别Aug12→Jul14、Aug26→Jul13。各列表当前首批24项的页面停止边界已越目标日，无Jul19；未翻更旧分页，不查窗外Methods。Science维持项目暂缓范围，不把其19条总数当技术待办。
3. **DeepMind论文目录。** 沿Research→Publications实际请求 `https://deepmind.google/research/publications/`，142847B可读原页；[目录原片](SUP_DEEPMIND_PUBLICATIONS_20261114.txt)显示268 publications、当前p1/9的30项，日期Jul28→Jul15跨窗，停于该页，不审268篇。原先仅凭Blog将DeepMind目录隔离的理由撤销。Google独立Pubs入口受限仍是不同的真实历史片，不由DeepMind覆盖。
4. **MiMo真实More、route与iframe。** 首先主index仅入口确实不足；实际跟到已导入`4752.452e255d.js`的router及pageData，[导航原片](SUP_MIMO_ROUTER_NAV_20261114.txt)显示首页加载7298/9712/8557等chunk。主runtime的`t.u`真实前缀是`static/js/async/`，开始误去无async路径的两次404被拒绝，不当外部终态。继而取得[9712](SUP_MIMO_CHUNK_9712_20261114.txt)和[8557](SUP_MIMO_CHUNK_8557_20261114.txt)：More是静态blog数组展开（initialVisibleCount8），不是尚未到达的外部分页。

   当前数组15个Blog标题中，`How Xiaomi MiMo-V2.6-Pro Boosts Productivity in New Materials R&D`标题明确是领域材料研发应用，按AI for Science暂缓范围关闭，日期未核、不评分，没有安全/撤回提示；不是因访问不便而缩池。余14个准确link仅解析官方route的日期头、日期字段及iframe地址，见[日期导航](SUP_MIMO_BLOG_DATES_20261114.json)。V2.6外壳只有iframe，实际读其`/mimo-v2-6/article.html`头得到September22nd2026；CSS遮住文字的五页另去style后保存[日期头/上下文](SUP_MIMO_EVENT_HEADERS_20261114.json)。Tool repetition是Sep27、Code Jun10、UltraSpeed Jun8、Inference May30、HSS Dec22 2025；ASR/TTS头只给April2026（月级已足排Jul19、不补造日），V2.5 Pro/普通分别Apr27/22、V2 Pro/Omni/TTS Mar18、Flash Dec16 2025，均不落目标日。UltraSpeed文中Jun23是试用结束，不改名事件日。此层没有读性能Methods或授权新Books主张。

   `/blog/`及`/blog/blog1`为router里实际可见route，前者是旧Flash页、后者含模板/示例iframe，已访问并记录但不作为新研究或日期正面证据；没有继续进入示例执行页面或外站媒体。当前可见More与原页面的必要日期层已闭，历史删除/未列材料仍不保证。

四处恢复没有带来确定落在Jul19的新候选，仍为新增0/评分0/Books0。已同步正常Report来源表及精确缺口，仅保留Google独立Pubs、Meta Publication、Hunyuan平台Stop及有限历史边界，不再保留已解决的四处旧P。当前仍待root的SOURCE/DAY而非作者自签。

## 7. R4 DAY通过后的真实完成保存与自读

root R4实际检查四处新恢复、必要日期头与正常六部分后，DAY通过；仅要求把既有MiniMax Agent旧Jul19目录片在§5准确具名，主中英Blog已查与Agent历史未恢复分责，不新增网络任务。作者已落实这处限制、更新完成状态/检查时间及R4复核归属，未触碰原五行、原hour或整个旧§4。

完成稿已实际SAVE至`papers/2026/07/20/README.md`，140行，SHA256 `166146e6e21fc16df7b5d8010ffb2cca88bc7039597b3930696f933685f51490`；随后作者从磁盘完整读回140行，核对六部分一致与MiniMax Agent精确限制。完成态V3通过、限定`git diff --check`通过；14本地引用缺0，原五完整行各1、7676B旧§4连续1，原hour保留，baselineSHA仍fee03…。

新候选/新评分/新Books均0；没有新PRE/POST、已SAVE未POST或普通研究待办。只改本日Report与作者本日_sources，未写Books/State/索引，未stage/commit/push，未重试或绕行Hunyuan。此刻仅将真实完成稿交root实际FINAL读回，作者不代签该步骤；root结论记同一`REVIEW_20261114.md`，不为回填其收据再重存Report。
