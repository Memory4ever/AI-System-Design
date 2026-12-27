# 2026-11-02 Daily canonical research

窗口为 2026-11-01 北京时间完整自然日。2026-11-04 23:00+08:00 独立启动，先读当前 AGENTS、Research/Sources/Report/Prompt/ROADMAP 与本日路由。无本日旧报告或有效层；不借其他 Daily/Weekly 候选或零结论。writer `nov02_daily_author`；REVIEW 由独立 reader 独占；共享 Books/State 由 root 协调。

## 来源与原件

按每日 14 源，限模型形成、多模态、训练、推理、平台与 Agent 主线；宽分类列表只作有界标题查漏。下载原件和查询参数另存本目录，不等于已读/已筛选。网络原件抓取脚本不决定候选和终态。

## 本窗 arXiv 实际日组与查询

2026-11-04T23:04+08:00，独立取得 12 个约定分类的 `/list/<cat>/pastweek?show=2000` 与 2026-11 月页；原件 `arxiv_recent_cs_*.raw`、`arxiv_nov_cs_*.raw` 与同名 receipt。实际 pastweek 的 h3 均为 Nov4/3/2、Oct30/28，首尾各段显示 `showing n of n`（OS Nov2为空组），没有 Nov1 组。只检查实际分组与相邻日期标题线索，不把 12 整类缓存逐项关闭为队列，也不把累计条数当本日新增数。月页只用于身份和新命名标题导航，不单独证明日界。

DataCite 查询入口、窗口与七主题明文见 `fetch_window.py`；请求原样保留在每份 receipt。`client-id=arxiv.content`，窗口 `registered:[2026-10-31T16:00:00Z TO 2026-11-01T15:59:59Z]` 正确转换为 Nov1 BJT，`dc_window.raw` total=0，七项 `titles.title` 模型、训练、推理、Agent、多模态、系统、评价同为0，均 page1/totalPages0，因此无后续页。created 窗口0只是辅助身份线索，不作公开日证明。

有效性正控：`dc_control_registered.raw` Nov2 UTC合法registered查询 meta total=1492、totalPages15，实取第1页100条用于字段正控，未冒充完成窗外1492筛选；`dc_control_title_plural.raw` `titles.title:"language model"` meta total=7579、totalPages76，实取第1页100条；错误 `title:` 返回0，仅留作错误字段负例，不支撑任何零断言。原件保留具体 DOI/client/state/date。空查询不能独自证明公告零，结论与实际官方日组、下列精确具名实例结合，仍不外推到所有互联网正文渠道。

公告规则原件 [`arxiv_rules.raw`](../daily-20261108/arxiv-rule.raw) 实读核心 Availability/ID assignments/Announcement Schedule/2026 Holidays：新稿、replacement、withdrawal与crosslist均走公告流程；ID在公告才分配，提交不等于公开。Sunday Nov1 20:00 America/New_York 已转标准时，对应 Nov2 09:00 BJT；这只是日程界，实际公开仍由列表与精确记录确认。不以周末直接关闭本窗。

## 范围与贡献筛选（首批，立即具体判断）

六份完整题摘来自月页新命名/核心机制的有界查漏，非本日候选池。当前官方 abs 各仅 v1，已轻检可见 comments/history，无withdrawal、erratum或实质revision标记；无需为证明不存在而遍历版本或作者全部发布。全部在 `arxiv_recent` 的 Tue,3 Nov2026 日组，不把submitted日期当公开日期。精确abs与DataCite文件均为 `abs_<ID>.raw`/`doi_<ID>.raw`。

| 身份与完整题摘判断 | 具体增量与项目关系 | 本日处置 |
| --- | --- | --- |
| [2611.00015 Output-Aware Block Influence](https://arxiv.org/abs/2611.00015) | 局部hidden rotation不等于下游输出无关，J-Lens把扰动传送到末端来改深度剪枝评分；若证据成立会改变剪枝校准，潜在主线贡献，不因小模型而排除。 | J：官方LG/AI Nov3日组，v1 submitted Sep30而registered Nov3，日期上下界跨日，不能只靠提交推导公开日；本次已有直接Nov3列表，不属于Nov1，不评分/Methods。 |
| [2611.00244 MEMENTO](https://arxiv.org/abs/2611.00244) | 普通compaction笔记不自动有用，hindsight note SFT再组合correctness/note/calibration RL，潜在改变固定上下文下的压缩训练与回退策略。 | J：官方CL/IR Nov3日组；Oct30 18:25:08Z v1与Nov3 08:56:02Z登记在公告规则下同落Nov3 BJT，不是Oct30提交日事件。本日不评分/Methods。 |
| [2611.00333 C3](https://arxiv.org/abs/2611.00333) | 音频KV检索误差会自回归累积；层次key索引、共享KV-head内query竞争与split/merge预算可能改变语音长上下文稀疏检索。 | J：官方LG/AI Nov3日组；Oct30 20:07:20Z v1、Nov3 08:58:19Z findable登记，同一Nov3 BJT公告界。本日不评分/Methods。 |
| [2611.00350 Limits of Test-Time Compute for Self-Evaluation](https://arxiv.org/abs/2611.00350) | self-ranking误差的bias/variance边界挑战增加候选即收敛的判断，随机候选分组joint score潜在改变test-time selection。 | J：官方LG/AI Nov3日组；Oct30 20:31:49Z v1、Nov3 08:58:44Z登记，同一Nov3 BJT公告界；有负面/设计反证信号已读完整题摘及当前notice，窗外不是本日Methods。 |
| [2611.00403 MXCode](https://arxiv.org/abs/2611.00403) | 将约2bit VQ压缩与MX-native FP4操作数重建对齐，可能改变存储/执行位宽接口与内存受限prefix复用选择。 | J：官方LG Nov3日组；Oct30 21:48:10Z v1、Nov3 09:00:05Z登记，同一Nov3 BJT公告界。本日不评分/Methods。 |
| [2611.00421 RankLane](https://arxiv.org/abs/2611.00421) | 按实际负载把专家装入静态容量lane，以运行时索引保持图形状/placement固定并为overflow重跑，潜在改变静态accelerator MoE容量取舍。 | J：官方LG Nov3日组；Oct30 22:14:57Z v1、Nov3 09:00:34Z登记，同一Nov3 BJT公告界。本日不评分/Methods。 |

K：本窗尚无确认通过贡献与落窗的家族。上述6潜力线索不是贡献排除N，留Nov3真实归属的恢复路由；不在本日强做Books。

## 机构来源已读切片与停止位置（首轮快照；最终恢复见收尾补记）

- OpenAI：官网普通HTTP 403不算检查完成；`openai_rss.raw`真实200 RSS可读。首16条由Nov3/Nov2到Oct30/Oct29，带GMT字段按BJT转换；本窗未见条目。Research Web原页亦显示Nov3/Nov2与Oct29夹界。只按真实目录/RSS涵盖切片判断，不从403推零。
- Anthropic：`anthropic.raw`完整当前首屏列表，从Nov2 FlashProve（窗后）到Oct27/23（窗前）并继续至Aug26，Nov1无条目，停止在已经跨过窗口的当前时间序列表段；不读窗外Methods。
- Google：DeepMind最新Research/Blog与日期完整Publications第一页已读；Publications首条Oct27 EmbeddingGemma2、之后Sep22，不翻更早8页。Research Google Blog首条Oct27 sleep framework，之后Oct23/21/16；另Pubs `?year=2026`实际仍777页且只有年份，不能冒充按日全覆盖，待限定恢复。GDM月标签的潜在近边界条目正定点核原文，不补造月内日期。
- DeepSeek：主页与/news真实200，动态首条Sep10、研究首条Jun24，后续到2025；首页V4.1-Flash-1017提示是既有版本名，不当Nov1 release。停止在/news这两个首段，无窗内条目线索。
- Moonshot：Blog/changelog最新2025-11-07/06，没有2026归档证明；100-org-repos返回43个公开repo，少于page-size=100，无下一页，repo updated不是release/论文公开日。尚需有限本窗活动补检，不授2026零发布。
- Z.ai：Research首15项 Aug26～2025Dec9；release-notes最新Aug26并至2025Sep30，已跨本窗且无Nov1条目；不读更早查看更多。
- Seed：Publications页1明确Newest→oldest，首Oct25至May26，页1/13停止；5个Blog topic按各自时间序列查到最新分别Foundation Jun23、Visual Jul31、Audio Aug5、AIInfra 2025Aug14、Frontier Jul7，均已跨窗。当前research推荐页本身不替代这5列表。
- ERNIE：中文Blog首May9至2025Nov21，页1/2停止；Publication页4个技术报告身份，最新2602，不扫旧正文。
- MiMo：Model Release正确入口 `https://platform.xiaomimimo.com/docs/en-US/updates/model` 实际redirect `mimo.mi.com`，最新Sep22，底部Update Time Sep22；错误mimo.xiaomi.com/docs 404不算来源失效。官网Paper首Jun29，博客无首页日期：最新tool-call repetition原文Sep27，inference原文May30，long-horizon原文Jun10，不能将无日期首页当本窗零。其余短列表边界待有限核。
- MiniMax：英文Blog14项、中文15项首条Oct19/22，其他至2025；不是严格按位置排序，已查看每个日期而非仅首条。Agent Tech Blog真实当前10标题，日期最新Oct29，接Oct27/26/25/20等，无Nov1项，不翻全文。
- Hunyuan：首查Research原件为6893字节shell、Web可读0行；真实UI尝试iab unavailable；inventory browsers=[]，native Safari getApp 30s timeout/kernel reset，已经终止UI部分，无合法All列表响应。不借别日All。精确外部目录缺口，尚可公开github按窗补线索，不可恢复Research All覆盖断言。
- Meta：Research HTTP200是237058字节无可读正文shell；Web同0行，RSS路径404，Blog另定点尝试；不授零。

## 证据、Books 与停点

### 已完成层与局部校准

独立reader `nov02_daily_reader` 在 REVIEW R2核实际12日组/正控、R3核全部六AB/notice和date原件，认可具体潜贡献→J窗外与00350反证处理；00015跨日不硬用组合，后五同Nov3公告界。不重Methods/不要求本日制造K。当前本窗确定候选0、相应标准/深入审阅0、Books整合/已有覆盖0；这不等于原始渠道全网无研究或六篇增量已证。

### 机构收尾补记

1. Qwen 已由本日官网脚本 [`qwen_7242_js.raw`](../daily-20261101/qwen-7242.js) 明文验证 `/api/v2/article/retrieval` 及 `research.research-list` 的 `/api/page_config?code=`。合法英文/中文retrieval分别真实200，各40条，无pagination字段；全列表逐一解析extra.date，不依赖数组顺序。日期为带+08:00字段，max均2026-09-20T20:00:00+08:00；Nov1无匹配。Research配置真实200为60条静态数组，逐一核date带Z并转BJT，max2025-12-23，作为旧Research目录切片而非2026完整目录。失效v1地址与code=research的500均由本日合法入口恢复，不列终态访问缺口。无本窗文章，不扩窗外正文。
2. GDM原文关月边界：Genie4 `datePublished=2026-10-27T16:13:00+00:00`，按BJT为Oct28，不按表面Oct27外推，为潜在模型机制但J窗前；PlanAssist已读核心全文，实际是验证材料→检索规划/遗产约束→生成引用报告→规划官最终批准的既有工具工作流，新增12地方政府beta扩围与局部使用指标，未披露改变通用Agent执行/可靠性选择的新机制或对照证据，N具体贡献不足；日期字段 `2026-10-31T09:00:00+00:00`为Oct31 BJT，亦非Nov1。Cheminformatics核心说明为既有Gemini/RDKit/ChEMBL/PubChem工具用于药物工作流，没有需要本次保留的模型/系统新机制，且AI for Science暂缓，明确N范围外，不因Agent词重引入；其 `2026-11-03T15:00:00+00:00`为Nov3 BJT，不补造月内日期。轻量查看当前页，无可见影响结论的revision/withdrawal信号。
3. MiMo先前无日期Blog线索已用具名最新原文Sep27和ModelRelease Sep22关本窗；首页Paper8项首Jun29；无需为窗前机制展开全部附件。Model Deprecation顶部明确Oct21 10:00 UTC+8退役旧V2.5两ID，是窗前版本事实而非本日发布，不评分。
4. Moonshot旧Platform Blog不足覆盖2026，但本日从Kimi-K3官方README发现 `https://www.kimi.com/blog/kimi-k3`，回到同origin的 `https://www.kimi.com/blog` 当前研究目录真实200（`kimi_newblog.raw`）：20个唯一研究标题、最新K3.1Pro Oct24，下一Jul16，之后至2024Jun26；已读全当前列表，停止于页底无分页。原43repo updated无公开日含义，org events p1=100仅覆盖Nov2 15:59:08Z～Nov4 15:05:43Z，未触本窗，明确不算本日事件零证明，也不继续全仓PR审阅。K3/Linear/AttnRes README只作为导航与确切旧身份，不冒充本文机制已审。
5. Hunyuan官方org列表92repo<100，无后续页；本日按created_at粗筛Oct31/Nov1无新repo，只是身份发现，不能替Research All。核心缺口仍为本日All目录，动态shell和真实UI失败已记录，不拿GitHub updated/created代替全部研究公开事件。
6. Meta Blog当前首10个列表日期已读（非位置排序），最晚Jul27，有Next但不能把其称为时间保证的旧页；Research shell与0行仍未恢复。官方Publication导航实际为 `/results/?content_types[0]=publication`，本日成功真实200，已读首24条标题与日期：前12条由Oct20/19到Oct14，其中多项是医学领域；之后混入2019/2020/2018等旧文，`sortBy:null`，有Next。因此只认可当前第一页恢复，不能由最晚Oct20直接关闭后续时间覆盖，更不能全量遍历全站医学和历史论文。缺的是可靠的本窗研究时间切片；旧`/research/publications/`真实200却仅45字节“Sorry, this content isn't available right now”，也不视为0论文。
7. Google Research Pubs两次实际原件的777页/年份级元数据不提供Nov1日界；没有下载/筛选整年。Blog和GDM列表切片仍有效，日级Publication目录另留外部缺口。补检web search工具两次返回无tool response/参数不可用，未取得搜索结果，不用于零断言；它不阻塞上述确定性原件。

8. MiMo动态Blog普通缺层已实际恢复，不改称外部H：本日官网4752配置给出精确route/chunk，runtime给出hash；原始公开chunk只做静态读取、不执行脚本，发现真实iframe路径，继续取得官方同origin HTML。15个当前Blog标题完整日期关闭：repetition Sep27、V2.6 Sep22、materials Sep21（且AI for Science范围外N）、code Jun10、UltraSpeed Jun8、inference May30、ASR April2026、V2.5TTS April2026、V2.5Pro Apr27、V2.5 Apr22、V2-Pro/Omni/TTS Mar18、Flash 2025Dec16、HSS 2025Dec19。月级April不补造日，已足排除Nov1。原件 `mimo_homeconfig.raw`、`mimo_blogjs.raw`、`mimo_chunk_*.raw`、`mimo_iframe_*.raw` 与receipt；非iframe的日期也在原文和配置中。Model Release与Blog分别保留自己的事件/日期（如ASR June2 release与April Blog；Pro Apr23 release与Apr27 Blog），不以其中一个改写另一个，不影响本窗排除。至此当前官网Paper8/Blog15与ModelRelease切片已查，无MiMo必要正文缺口。

### 首批排除与收尾校准范围

6个J（见上表）+GDM Genie4一个J+PlanAssist具体贡献不足N/Cheminformatics范围外N，已获reader R3/R4局部校准；MiMo材料研发是另一个范围外N，随恢复后原件进入DAY。无本窗K，因而无候选Methods或Books比较层。局部通过不称日级验收。

### 当前终态与最终保存

研究扫描/语义筛选已处理到安全终态：14 Daily源实际切片、6AB+3GDM+MiMo当前Blog/Paper已处理；没有本窗K、候选Methods或Books可执行层。3个外部目录切片为GooglePubs Nov1日界、Meta可靠本窗排序/研究目录、Hunyuan Research All；不授正面Coverage/Evidence。六部README实际同步，V3已通过；本日Markdown3个本地引用缺0，源码AST解析通过，未跟踪文件no-index check无空白诊断。

独立reader R5 DAY已实际通过，含MiMo新缺层和全部三个N/7J的适用复核；已修正§1两个N的旧计数为三个具名N，无研究层重开。2026-11-04T23:17:22+08:00最终完成SAVE：README状态完成、§1/5/6与已成层一致，作者接着对实际完整README/RESEARCH自读；reader actual FINAL在其独占REVIEW记录。最终读回前不对root声称已完成最终验收。所有书稿/State及其他日期均未由本作者写入；无lease，无stage/commit/push。结束本日后等待root，不自行分配新日期或Weekly。
