# Jul04 incremental source and screening work

执行：2026-11-06；作者 jul04_supp_author_nov06；sole reader root。新增窗口北京时间2026-07-03全天。原0候选/57行、旧小时窗和旧§4以[真实baseline](BASELINE_README_20261106.md)保护。只写本Report与本_sources；Books需具体协调。

## 实际查询与停止

七主题均官方 `https://export.arxiv.org/api/query`，`search_query=submittedDate:[202607011800 TO 202607021800] AND (<下列主题>)`，`max_results=100`，start=0，Agent/Theory另start=100；时间只是恢复Jul03公告线索的提交上/下肩，不当公开日。每份XML原始feed自带完整实际query文本及totalResults/startIndex。

- MODEL: `(cat:cs.CL OR cat:cs.LG) AND (all:"language model" OR all:Transformer OR all:"mixture of experts" OR all:"foundation model" OR all:"long context")` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_MODEL_P1_20261106.xml)。
- TRAIN: `(cat:cs.LG OR cat:cs.CL) AND (all:pretraining OR all:alignment OR all:"policy optimization" OR all:distillation OR all:"reinforcement learning")` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_TRAIN_P1_20261106.xml)。
- INFER: `(cat:cs.CL OR cat:cs.LG OR cat:cs.DC OR cat:cs.PF) AND (all:inference OR all:"KV cache" OR all:"speculative decoding" OR all:serving OR all:quantization)` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_INFER_P1_20261106.xml)。
- AGENT: `(cat:cs.AI OR cat:cs.CL OR cat:cs.IR OR cat:cs.MA) AND (all:agent OR all:"tool calling" OR all:"retrieval augmented" OR all:planning OR all:memory)` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_AGENT_P1_20261106.xml) + [P2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_AGENT_P2_20261106.xml)。
- MULTI: `(cat:cs.CV OR cat:cs.RO) AND (all:"foundation model" OR all:"vision language" OR all:"world model" OR all:diffusion OR all:"action model")` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_MULTI_P1_20261106.xml)。
- SYSTEM: `(cat:cs.DC OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF) AND (all:"large language" OR all:GPU OR all:kernel OR all:compiler OR all:Transformer)` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_SYSTEM_P1_20261106.xml)。
- THEORY: `(cat:cs.LG OR cat:cs.CL) AND (all:"in context learning" OR all:"representation learning" OR all:"small model" OR all:optimization OR all:generalization)` → [P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_THEORY_P1_20261106.xml) + [P2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_OFFICIAL_THEORY_P2_20261106.xml)。

MODEL93、TRAIN63、INFER66、AGENT107、MULTI73、SYSTEM17、THEORY154；THEORY中generic optimization/generalization过宽，只作相关标题导航，不自动构成154条逐项AB队列；明确领域预测/普通凸优化/量子应用标题关闭，只有能触及表示/优化/模型能力主线的完整AB实际复查。全部宽入口只导航，不以并集大小作配额。

[DataCite P1](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_DATACITE_WINDOW_20261106.json)/[P2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260704/SUP_DATACITE_WINDOW_P2_20261106.json)：client-id=arxiv.content，query=registered:[2026-07-02T16:00:00Z TO 2026-07-03T15:59:59Z]，page[size]=1000，P1=1000/P2=283，meta.total=1283。这是全学科日期原件/身份导航，不是1283个当日有效贡献或AB关闭池。最终候选逐项精确v1唯一提交记录 + registered/findable联合日界；created不充公告日。跨日/后版不倒推。

原旧9个submission身份不自动成为Jul03候选；旧owner收据created字段旧推断不作为本次日期依据。

## 首批准入历史记录（现已校准）

潜力P：01378、01415、01420、01426、01433、01444、01455、01642、01646、01678、01686、01689、01690；精确v1未锁定前只是潜力，不以最新v2/v3/v4的题摘命题提前评分或采用。

代表N（完整AB实际读过）：01363普通runtime monitor编译非模型计算；01418采用/生产率；01421组织治理derived场景覆盖非实际模型执行安全机制；01425底层摘要/keyword/QA拼装及覆盖指标未给出可迁移新增条件；01647增加任务/skill覆盖本身未指出评价盲点或修正设计判断；01693教程整理非新知识。

上述为首批提交时历史状态，root R1–R20已逐项完成本轮170身份完整精确v1题摘准入校准；最终150 arXiv+Kimi1=151候选、20具体前N。01646/01678连其他七个精确旧事件仅去重、不重评分；02307官方withdrawn排除。无候选配额，准入不等证据/Books已完成，未变有效层不重开。

## 相关标题有界补检停止

七主题查询之外，月列表仅浏览Jul03邻界相关标题，不把目录变逐项AB队列。CL July共1833标题，实际主线片在可见659–1090/至1140附近（01345至02513邻界）；LG July总4095、返回首2000，实际873–1142附近[99–123]（01365–01646）；CV July总2972、返回首500，实际1607–1858附近[172–198]（01677–01902）及2448–2509附近[262–268]（02494–02549）。只对明确相关/含糊线索读取完整v1题摘，最后八身份01391/01449/01474/01492/01537/01553/01737/01885已root校准，发现入口在此停止，不补全整月。目录行号是当次web可见范围，不伪装原HTML全量恢复。

curl12分类月入口中十份429/14byte、RO timeout、MA200；失败响应不能当原目录或零项，也不触发重抓13整类。旧07-03的CL文件同为14byte失败，不作复用标题原件；06-27 June段不能代July。01311只是所见withdrawn窗外导航，未为不影响本窗处置的日期/Methods新建队列。宽THEORY154与DataCite1283继续仅导航。

机构仅复用共同HTTP/AX原件字段并自行核Jul03边界，正式Report§2逐行给出实际页止。Google Publications当前777页仅年级目录，Jul03官方日期搜索无命中不当零项；旧MiniMax Agent只当前Sep19–Oct29十项，二者历史日片精确隔离，需历史目录/具名Jul03 primary恢复。MiMo沿实际iframe恢复日期/月：V2.5ASR/TTS为April2026月级足以排Jul03，不补造日；V2.6真实/mimo-v2-6/article.html Sep22，先前猜错路由404不保留为历史缺口。不得从当前目录直接授历史零项。

## XML实际返回query链接

以下直接取已保存feed的首个atom link（未标rel=self，不冒称self link）；原请求语义参数在上节，链接是服务端规范化query。没有sort参数，不另补造。

- [SUP_OFFICIAL_AGENT_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.IR+OR+cat:cs.MA)))+AND+(all:agent+OR+(all:%22tool+calling%22+OR+(all:%22retrieval+augmented%22+OR+(all:planning+OR+all:memory)))))&start=0&max_results=100&id_list=)；start=0，total=107，entries=100。
- [SUP_OFFICIAL_AGENT_P2_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.AI+OR+(cat:cs.CL+OR+(cat:cs.IR+OR+cat:cs.MA)))+AND+(all:agent+OR+(all:%22tool+calling%22+OR+(all:%22retrieval+augmented%22+OR+(all:planning+OR+all:memory)))))&start=100&max_results=100&id_list=)；start=100，total=107，entries=7。
- [SUP_OFFICIAL_INFER_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.CL+OR+(cat:cs.LG+OR+(cat:cs.DC+OR+cat:cs.PF)))+AND+(all:inference+OR+(all:%22KV+cache%22+OR+(all:%22speculative+decoding%22+OR+(all:serving+OR+all:quantization)))))&start=0&max_results=100&id_list=)；start=0，total=66，entries=66。
- [SUP_OFFICIAL_MODEL_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.CL+OR+cat:cs.LG)+AND+(all:%22language+model%22+OR+(all:Transformer+OR+(all:%22mixture+of+experts%22+OR+(all:%22foundation+model%22+OR+all:%22long+context%22)))))&start=0&max_results=100&id_list=)；start=0，total=93，entries=93。
- [SUP_OFFICIAL_MULTI_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.CV+OR+cat:cs.RO)+AND+(all:%22foundation+model%22+OR+(all:%22vision+language%22+OR+(all:%22world+model%22+OR+(all:diffusion+OR+all:%22action+model%22)))))&start=0&max_results=100&id_list=)；start=0，total=73，entries=73。
- [SUP_OFFICIAL_SYSTEM_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.DC+OR+(cat:cs.AR+OR+(cat:cs.PL+OR+(cat:cs.OS+OR+cat:cs.PF))))+AND+(all:%22large+language%22+OR+(all:GPU+OR+(all:kernel+OR+(all:compiler+OR+all:Transformer)))))&start=0&max_results=100&id_list=)；start=0，total=17，entries=17。
- [SUP_OFFICIAL_THEORY_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.LG+OR+cat:cs.CL)+AND+(all:%22in+context+learning%22+OR+(all:%22representation+learning%22+OR+(all:%22small+model%22+OR+(all:optimization+OR+all:generalization)))))&start=0&max_results=100&id_list=)；start=0，total=154，entries=100。
- [SUP_OFFICIAL_THEORY_P2_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.LG+OR+cat:cs.CL)+AND+(all:%22in+context+learning%22+OR+(all:%22representation+learning%22+OR+(all:%22small+model%22+OR+(all:optimization+OR+all:generalization)))))&start=100&max_results=100&id_list=)；start=100，total=154，entries=54。
- [SUP_OFFICIAL_TRAIN_P1_20261106.xml](https://arxiv.org/api/query?search_query=submittedDate:%22202607011800+TO+202607021800%22+AND+((cat:cs.LG+OR+cat:cs.CL)+AND+(all:pretraining+OR+(all:alignment+OR+(all:%22policy+optimization%22+OR+(all:distillation+OR+all:%22reinforcement+learning%22)))))&start=0&max_results=100&id_list=)；start=0，total=63，entries=63。

主题页完整读止按上述total/entries：Agent P2七项、Theory P2五十四项；不存在为了quota再开P3。Theory generic相关标题导航不变，不授整类逐项AB义务。

