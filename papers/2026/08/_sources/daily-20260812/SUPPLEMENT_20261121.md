# 2026-08-12 Daily：北京时间 2026-08-11 补查作者记录

2026-11-21 18:57–19:10 CST。仅补 08-11 自然日；原 09:00 滚动窗、32 个旧候选、旧评分/精确 URL、原证据及原验收均保留在[原日报](baseline-before-supplement-20261121.md)。相邻日只核精确家族事件。

## arXiv 执行范围与停止位置

按 ROADMAP 主题和分类切片。`submittedDate:[202608071800 TO 202608101759]` 是夏令时纽约周五至周一的提交发现区间，非公开日过滤器。跨组原始返回 153 条、按 ID 去重 139 个；这些不是候选、当日新论文或学科召回数。月榜只有月份排序与当前元数据，不代官方历史公告，也不建逐项待办；未知迟发或旧精确版必要线索才定点查。

| 主题 | 官方查询（含分类、题名同义表达及提交日期） | 结果与停止点 |
| --- | --- | --- |
| runtime | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.DC%20OR%20cat%3Acs.OS%20OR%20cat%3Acs.PF%20OR%20cat%3Acs.AR%20OR%20cat%3Acs.PL%20OR%20cat%3Acs.LG)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22KV%20cache%22%20OR%20ti%3A%22speculative%20decoding%22%20OR%20ti%3A%22LLM%20serving%22%20OR%20ti%3A%22model%20serving%22%20OR%20ti%3A%22language%20model%20inference%22%20OR%20ti%3A%22expert%20parallelism%22%20OR%20ti%3A%22tensor%20parallelism%22%20OR%20ti%3A%22kernel%22%20OR%20ti%3A%22quantization%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 15；offset 0，max_results=100，一页收齐 |
| training | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.LG%20OR%20cat%3Acs.CL%20OR%20cat%3Acs.DC)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22language%20model%22%20OR%20ti%3A%22LLM%22%20OR%20ti%3A%22mixture%20of%20experts%22)%20AND%20(ti%3A%22post-training%22%20OR%20ti%3A%22pretraining%22%20OR%20ti%3A%22distillation%22%20OR%20ti%3A%22reinforcement%20learning%22%20OR%20ti%3A%22parallel%20training%22%20OR%20ti%3A%22distributed%20training%22%20OR%20ti%3A%22LoRA%22%20OR%20ti%3A%22checkpoint%22%20OR%20ti%3A%22training%20data%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 5；offset 0，max_results=100，一页收齐 |
| architecture | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.CL%20OR%20cat%3Acs.LG%20OR%20cat%3Acs.AI%20OR%20cat%3Acs.AR)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22sparse%20attention%22%20OR%20ti%3A%22linear%20attention%22%20OR%20ti%3A%22latent%20attention%22%20OR%20ti%3A%22state%20space%20model%22%20OR%20ti%3A%22long-context%22%20OR%20ti%3A%22mixture%20of%20experts%22%20OR%20ti%3A%22transformer%20architecture%22%20OR%20ti%3A%22speculative%20decoding%22%20OR%20ti%3A%22block%20diffusion%22%20OR%20ti%3A%22tokenizer%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 27；offset 0，max_results=100，一页收齐 |
| multimodal | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.CL%20OR%20cat%3Acs.CV%20OR%20cat%3Acs.RO%20OR%20cat%3Acs.AI%20OR%20cat%3Acs.LG)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22world%20model%22%20OR%20ti%3A%22vision%20language%20action%22%20OR%20ti%3A%22VLA%22%20OR%20ti%3A%22multimodal%20foundation%20model%22%20OR%20ti%3A%22visual%20autoregressive%22%20OR%20ti%3A%22diffusion%20language%20model%22%20OR%20ti%3A%22video%20diffusion%22%20OR%20ti%3A%22action%20tokenizer%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 27；offset 0，max_results=100，一页收齐 |
| agent | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.AI%20OR%20cat%3Acs.CL%20OR%20cat%3Acs.MA%20OR%20cat%3Acs.IR%20OR%20cat%3Acs.LG)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22agent%20memory%22%20OR%20ti%3A%22agentic%20memory%22%20OR%20ti%3A%22tool%20calling%22%20OR%20ti%3A%22tool%20use%22%20OR%20ti%3A%22agent%20planning%22%20OR%20ti%3A%22multi-agent%22%20OR%20ti%3A%22retrieval%20augmented%20generation%22%20OR%20ti%3A%22RAG%22%20OR%20ti%3A%22agent%20runtime%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 37；offset 0，max_results=100，一页收齐 |
| eval | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.CL%20OR%20cat%3Acs.AI%20OR%20cat%3Acs.LG%20OR%20cat%3Acs.IR%20OR%20cat%3Acs.CV)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22LLM%22%20OR%20ti%3A%22language%20model%22%20OR%20ti%3A%22agent%22)%20AND%20(ti%3A%22evaluation%22%20OR%20ti%3A%22judge%22%20OR%20ti%3A%22calibration%22%20OR%20ti%3A%22reproducibility%22%20OR%20ti%3A%22failure%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 29；offset 0，max_results=100，一页收齐 |
| systems | [请求](<https://export.arxiv.org/api/query?search_query=(cat%3Acs.DC%20OR%20cat%3Acs.PF%20OR%20cat%3Acs.OS%20OR%20cat%3Acs.AR%20OR%20cat%3Acs.PL)%20AND%20submittedDate%3A%5B202608071800%20TO%20202608101759%5D%20AND%20(ti%3A%22GPU%22%20OR%20ti%3A%22accelerator%22%20OR%20ti%3A%22collective%22%20OR%20ti%3A%22kernel%22%20OR%20ti%3A%22compiler%22%20OR%20ti%3A%22inference%22%20OR%20ti%3A%22serving%22%20OR%20ti%3A%22training%22)%20AND%20(abs%3A%22LLM%22%20OR%20abs%3A%22language%20model%22%20OR%20abs%3A%22transformer%22%20OR%20abs%3A%22large%20model%22%20OR%20abs%3A%22model%20serving%22)&start=0&max_results=100&sortBy=submittedDate&sortOrder=ascending>) | 13；offset 0，max_results=100，一页收齐 |

Go-live / Agent、运行时 / 编译与训练、评价 / 多模态的重叠按 ID 合一。精确去重见旧 08-11 中 `07855`、`07813`、`07915`、`07971`、`07974`、`08086`、`08097`、`08239`、`08340`、`08382`、`08684`、`08730`、`08853`、`08878`、`09160`、`09412`、`09730` 等 v1，不重评；不等于查遍相邻日报。已见 `08730v2`、`08086v2` 为 08-11 UTC 提交，按日程最早 08-12 北京时间公告，不翻比旧版。VoxZip `2608.08569v1` 有 [Ch23 精确审阅及原追溯条](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，补窗的日期合取仅佐证公告范围，不为它重计家族或改旧日期。

独立首批实际查看 `08654`、`08944`、`09444`、`09263`、`08982`，前四获准入校准；`08982` 定点补查后保留其模拟器分叉与逐样本掩膜设计，不扩大到规模或真实因果。SAGE 的分母矛盾另经独立原件复算；争议不缩池、不写入 Books。终稿仍待独立验收。

- [货运 MARL](https://arxiv.org/abs/2608.07824v1)：领域调度任务，未改变 Agent 协作、取证或模型系统机制；日期不影响关闭，未另追。
- [MoE 演进综述](https://arxiv.org/html/2608.08650v1#S9)：等预算表为推荐实验方案，非已执行新对照；分类不改变原机制或给出新证据。
- [2608.09393](https://arxiv.org/html/2608.09393v1#S6)：定点补读 §3、§6–7 后确认并非纯领域数据集，提供 gold ID 固定的时间生效版本对照，故准入但不引用领域法律信息。
- 标题直接明确为安全攻击实施、相关双用或暂缓的科学研究，不展开；08-11 期间只留必要边界，未将这类排除写成证据审阅。
- [PACE](https://arxiv.org/abs/2608.07631v1)：真实价值线索是播放确认与已生成状态分责。v1 `submitted=2026-08-07T12:55:43Z`，官方日程最早 08-10T00:00Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2608.07631) `registered=2026-08-11T03:12:57.000Z`，原记录 `Updated v1=08-11T00:03:26Z` 非公告。组合区间跨北京时间 08-10/11；[SciRate 的 UTC 日级显示](https://scirate.com/?date=2026-08-11&page=47&range=3)只是线索，未找到精确公告原件。只等可定位此 ID 的官方公开列表、公告记录或作者可核最初公开，定点恢复，不评分或 adopted。

## 日期合取及原件

[arXiv 公告及最终 ID 分配规则](https://info.arxiv.org/help/availability.html)、[DataCite registered 定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)以及现行日期工具复算。各 DOI 与精确身份一致、发布者 `arXiv`、登记方 `arxiv.content`、状态 `findable`，唯一 v1 提交见表。最早可能公告统一为 08-11T00:00:00Z，表中各精确登记上界与其同一北京时间自然日；不把上界写成实际公告时刻或声称全球首次公开。已看精确 v1 和当前官方可见撤回/修订信号；后续提交不时移至本日。AMIE 同一技术家族有当天厂商说明。

| 精确身份 | v1 Submitted（UTC） | registered（UTC） | DOI 原件 |
| --- | --- | --- | --- |
| [2608.08082v1](https://arxiv.org/abs/2608.08082v1) | 2026-08-08T11:59:38Z | 2026-08-11T03:23:28.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08082) |
| [2608.08236v1](https://arxiv.org/abs/2608.08236v1) | 2026-08-08T17:05:08Z | 2026-08-11T03:27:03.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08236) |
| [2608.08237v1](https://arxiv.org/abs/2608.08237v1) | 2026-08-08T17:05:36Z | 2026-08-11T03:27:05.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08237) |
| [2608.08514v1](https://arxiv.org/abs/2608.08514v1) | 2026-08-09T06:22:02Z | 2026-08-11T03:33:28.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08514) |
| [2608.08558v1](https://arxiv.org/abs/2608.08558v1) | 2026-08-09T08:02:49Z | 2026-08-11T03:34:29.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08558) |
| [2608.08654v1](https://arxiv.org/abs/2608.08654v1) | 2026-08-09T11:54:09Z | 2026-08-11T03:36:43.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08654) |
| [2608.08721v1](https://arxiv.org/abs/2608.08721v1) | 2026-08-09T14:15:14Z | 2026-08-11T03:38:26.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08721) |
| [2608.08775v1](https://arxiv.org/abs/2608.08775v1) | 2026-08-09T15:49:00Z | 2026-08-11T03:39:40.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08775) |
| [2608.08944v1](https://arxiv.org/abs/2608.08944v1) | 2026-08-09T22:43:27Z | 2026-08-11T03:43:36.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08944) |
| [2608.08982v1](https://arxiv.org/abs/2608.08982v1) | 2026-08-10T00:57:48Z | 2026-08-11T03:44:30.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08982) |
| [2608.09217v1](https://arxiv.org/abs/2608.09217v1) | 2026-08-10T07:43:05Z | 2026-08-11T03:49:57.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09217) |
| [2608.09263v1](https://arxiv.org/abs/2608.09263v1) | 2026-08-10T08:18:48Z | 2026-08-11T03:51:00.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09263) |
| [2608.09291v1](https://arxiv.org/abs/2608.09291v1) | 2026-08-10T08:43:19Z | 2026-08-11T03:51:39.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09291) |
| [2608.09298v1](https://arxiv.org/abs/2608.09298v1) | 2026-08-10T08:48:06Z | 2026-08-11T03:51:49.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09298) |
| [2608.09381v1](https://arxiv.org/abs/2608.09381v1) | 2026-08-10T09:57:54Z | 2026-08-11T03:53:47.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09381) |
| [2608.09393v1](https://arxiv.org/abs/2608.09393v1) | 2026-08-10T10:20:13Z | 2026-08-11T03:54:03.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09393) |
| [2608.09424v1](https://arxiv.org/abs/2608.09424v1) | 2026-08-10T10:52:20Z | 2026-08-11T03:54:46.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09424) |
| [2608.09444v1](https://arxiv.org/abs/2608.09444v1) | 2026-08-10T11:20:14Z | 2026-08-11T03:55:14.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09444) |
| [2608.09448v1](https://arxiv.org/abs/2608.09448v1) | 2026-08-10T11:22:54Z | 2026-08-11T03:55:20.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09448) |
| [2608.09449v1](https://arxiv.org/abs/2608.09449v1) | 2026-08-10T11:23:01Z | 2026-08-11T03:55:21.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09449) |
| [2608.09836v1](https://arxiv.org/abs/2608.09836v1) | 2026-08-10T16:53:14Z | 2026-08-11T04:04:26.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09836) |
| [2608.09861v1](https://arxiv.org/abs/2608.09861v1) | 2026-08-10T17:19:31Z | 2026-08-11T04:05:00.000Z | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09861) |

核心方法、关键对照、反证位置和 Books 判断见[日报 §4](../../12/README.md#4-证据与知识整合)。未复现或验证链接到的代码。原件没有披露的输入输出范围、并发、精度或部署 SLO 不补造。

## 机构来源与限制

实际可达入口及缺段见[日报 §2](../../12/README.md#2-来源覆盖)。站内原页与定向发现按 08-10 至 08-12 邻界；搜索不当原件。OpenAI RSS 1,421 条 `pubDate`，08-11 三条：[使用案例](https://openai.com/index/building-an-ai-native-finance-function)、[AWS 交付渠道](https://openai.com/index/daybreak-models-are-now-available-on-aws)、[广告测试](https://openai.com/index/testing-ads-in-chatgpt)，没有披露新模型机制。DeepMind RSS 100 条，最邻近前后边界为 08-06T23:06:15+08:00 天气条目与 08-12T22:01:59+08:00 手语条目；`lastmod` 不当首发。Google Research AMIE 技术文与精确 arXiv 原文去重。Seed 目录的可见隔日条目不搬入补窗。若只有可读首页、搜索索引、仓库创建日期或部分历史展示，不当真零命中。

混元：只核保存的 [旧 08-11 §5](../../11/README.md#5-缺口与下一步)、[早期目录日期线索](../daily-20260807/SUPPLEMENT_20261121.md)及本日冻结稿。可见 EN Aug 06、ZH Aug 11 显示差异，旧报告有官方字段与目录冲突，未恢复可校定本窗的合法原始登记时区/完整目录文件。原平台停止保留，无重试、替代通道或委派；同一个 ELR 请求不重复。此状态不构成对网站内容的安全定性或全窗覆盖判断。

## 终审定点修正

独立审阅者复跑上述既有 Agent 37 条及 Systems 13 条的首响应；不扩大查询、页数或其它题名队列。作者核八个具名精确 v1 的题摘/当前说明，决定准入的按标准层补对照与限制。原查询命中和排序窗口不变。本窗新增候选从 22 至 29（21 至 28 项证据完成，SAGE 仍争议），冻结原 32 不动；Books 四处原写后结果不动。抽点判定：

- **标准准入 7 项：** 07913（出证能力的负结果）、07933（防御性证据冲突归因）、08506（校准失配和层秩）、08557（工具证据通过训练筛选）、08605（多参考图流程评价）、09214（统一计划的 ANN 迭代接口）、09252（数据流与稀疏设计空间的早期估计）。证据段各有精确阅读范围。有些机制已有章节点约束，其余样本或实现边界不足以改书。
- **分母外关闭 07994：** v1 §5.4 的同级目录摘要回读与逐层上卷，在 §6.2/6.3 的无线知识库形成局部组件收益；未改变索引身份、跨路径合并/停止或上游返回契约。逐步加模块对照与平均调用数不能隔离新通用机制的作用；08-18 提交的 v2 不审。
- **跨日 10039 / 10042：** 应有的精确官方公开时点缺失，按合取从 08-11T00:00:00Z 起至各自 08-12 日期登记，跨北京自然日。只等官方 ID/v1 公告或作者正文精确首公开再定点恢复；不依搜索、不重跑同日。

以下官方 abs 与 DOI identity 吻合、registered 来自 arxiv.content/findable；对全部十项的共同最早界是 08-11T00:00:00Z。v1 检查无可见撤回；08557 与 08605 已见 08-11 UTC 的 v2 提交，其最早公告次一北京时间日，不拉来作当窗证据。

| 精确 v1 | Submitted（UTC） | registered（UTC） | 日期／处置 | DOI |
| --- | --- | --- | --- | --- |
| [2608.07913v1](https://arxiv.org/abs/2608.07913v1) | 2026-08-08T04:38:35Z | 2026-08-11T03:19:30.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.07913) |
| [2608.07933v1](https://arxiv.org/abs/2608.07933v1) | 2026-08-08T05:40:03Z | 2026-08-11T03:19:57.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.07933) |
| [2608.07994v1](https://arxiv.org/abs/2608.07994v1) | 2026-08-08T08:03:34Z | 2026-08-11T03:21:22.000Z | 分母外 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.07994) |
| [2608.08506v1](https://arxiv.org/abs/2608.08506v1) | 2026-08-09T06:03:48Z | 2026-08-11T03:33:17.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08506) |
| [2608.08557v1](https://arxiv.org/abs/2608.08557v1) | 2026-08-09T08:01:05Z | 2026-08-11T03:34:28.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08557) |
| [2608.08605v1](https://arxiv.org/abs/2608.08605v1) | 2026-08-09T09:38:52Z | 2026-08-11T03:35:35.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.08605) |
| [2608.09214v1](https://arxiv.org/abs/2608.09214v1) | 2026-08-10T07:39:41Z | 2026-08-11T03:49:53.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09214) |
| [2608.09252v1](https://arxiv.org/abs/2608.09252v1) | 2026-08-10T08:13:38Z | 2026-08-11T03:50:45.000Z | 2026-08-11 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.09252) |
| [2608.10039v1](https://arxiv.org/abs/2608.10039v1) | 2026-08-10T08:41:59Z | 2026-08-12T02:02:01.000Z | 跨 08-11/12，不入 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.10039) |
| [2608.10042v1](https://arxiv.org/abs/2608.10042v1) | 2026-08-10T09:32:38Z | 2026-08-12T02:02:06.000Z | 跨 08-11/12，不入 | [登记原件](https://api.datacite.org/dois/10.48550/arXiv.2608.10042) |

## 独立终审

2026-11-21，`/root`（非补窗作者）。按当前合同核补窗全部 29 个新增家族的日期和必要证据/处置，原窗口、32 条旧候选及原证据段未改。独立重放原 Agent 37 条和 Systems 13 条有界查询，基于检索结果取八个最相关边界，原件确认新增七项标准、一个原假设仅适用具体电信场景而在分母外关闭。候选 22→29，未扩大到所有分类；29 项构成为 9 深入、19 标准、1 指标争议。核对七项新增及两条日期跨界的 arXiv/DataCite 原字段，精确补窗日期不替换原行。

复核 SAGE Table I 的 P95 与同门槛达标率不相容；非零线索不作为可采用性能。AkasicDB 的三存储共享事务管理器是 v1 原型描述；OpenVisTool 迁移反退、校准 32B 不普胜、Fed-SRC 无证书不等实际超风险，均只采此范围。确认 4 处实际书稿写后通过、9 项现有覆盖、15 项仅报告，1 项 SAGE 暂缓；PCD 已有覆盖。范围包含作者实际必要正文与独立定点核查，不等全文附件复读或实验复现。V3、限定差异检查通过；日期跨界和历史目录限制留在报告 §5，不当零命中。

## 作者交接（终审前）

原 32 项保持，终审定点补入七项后新增 29 家族，28 项必要证据已由作者审阅、SAGE 中心指标争议保留。已另核 07994 分母外、10039/10042 只留日期缺口。四项窄 Books 增量已保存到 Ch83 / Ch66 / Ch33 / Ch46，父任务已按实际新增正文、相邻位置和对应来源注释独立写后复核通过；PCD 经独立 PRE 判为 Ch24 已有覆盖，未写。该段仅记录作者交接，独立终审以上节为准。
