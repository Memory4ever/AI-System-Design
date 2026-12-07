# 2025-02-15 Daily：发现与筛选记录

窗口：北京时间 2025-02-14。2026-12-02 实际查阅；只在本日窗口内作首次公开、重要修订和正式发布/工件判断。不从历史周报回填，不使用 arXiv Catchup。暂停来源与关联材料不进入后续审阅。

## arXiv

- 原始页：[Internet Archive 原样回放的 arXiv `cs/new`](https://web.archive.org/web/20250214055137id_/https://arxiv.org/list/cs/new)。回放原始时间 `2025-02-14T05:51:37Z`（北京时间 13:51:37），HTML 页头 `Showing new listings for Friday, 14 February 2025`；SHA-256 `b04a005043325fe95497e74059ba094367897ed7184fb21fdad2272583e5d1fc`。1–494 New、495–529 Cross、530–858 Replacement，页尾仍为 `Total of 858 entries`，2000/page 无下一页。它是 arXiv 官方公告的档案副本，不是论文内容镜像或 arXiv 提交时间。按 [2025-01-06 版 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，此批次在北京 02-14；不把快照时刻充作原公告时刻。
- 页内按 `cs.CL/LG/DC/AI` 与 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 的 subject 标签，加下列主题分组发现。先以主/交叉类及标题同义词定位；有歧义才读完整题摘，另以标题+摘要关键词的组合补缺。不同分类的同一 `arXiv ID` 合并，replacement 在同家族另判断变化，不作 329 份新论文。191 条初始主题命中、4 条补检规则命中是机器提示，含领域混入、暂停关联与 replacement，**不是人工关闭量、论文量或必审队列**。相关核心题摘逐项判定，非命中只按各主题标题切片找漏，未逐篇读 858 项。

| 主题切片 | 页内检索/补检用词示例 | 实际窗口切片中的例证 |
| --- | --- | --- |
| LLM 能力/架构/训练/后训练 | language model、LLM、foundation model、Transformer、MoE、tokenizer、preference/reward、instruction tuning、low-rank adaptation、long context、reasoning budget | 08794、08905、08922、08924、08991、09003、09245、09297、09601 |
| 推理与系统 | inference serving、distributed、GPU、KV-cache、speculation、multi-token、latency、decode/prefill、model routing、grammar、prefetch/通信 | 08773、08910、08923、09054、09061、09334、09419；replacement 07115 |
| 生成/多模态、World Model/VLA | vision-language、multimodal、visual tokens、video generation、flow matching、diffusion、world model、embodied、manipulation、action | 09268、09297、09560、09616、09621、09622 |
| Agent、RAG 与可靠性 | tool use、function/API agent、multi-turn、hierarchy、retrieval-augmented、evidence、citation、context、collaboration | 08745、08767、08820、08826、09017、09597、09604 |

一期阈值校准包含 InfiniteHiP、ThunderServe、Diffusion LM、IHEval、Universal Model Routing 和其他模型/infra 家族；二期覆盖 CRANE、LIMe、EmbodiedBench、MME-CoT、ARC、Escaping Collapse、Variational Flow、Early Abstention、SelfElicit、Spectral Journey、SCIR、DiffoRA 的新机制及相应代表性排除。没有按候选数调整门槛；论文正面证据用 §4 链接的 exact-v1，current abs 只用于撤回/勘误/版本轻检。MME-CoT 的作者块为 CUHK、ByteDance 等，采用评价设计和相同模型的对照，不采用被暂停模型的性能；另有受暂停关联约束的发现已隔离，不访问其后续材料。

## 早稿、版本与排除

| 定点身份 | 判断与停止依据 |
| --- | --- |
| [2502.07115v1](https://arxiv.org/html/2502.07115v1) → [v2](https://arxiv.org/html/2502.07115v2) | 当窗 replacement；比较精确两版的正文段落/公式叙述与表，只有新增 funding acknowledgements，不改变读写/调度假设及已有 Ch56 理论结论。3 月的 v3 是另一个被撤回的空版本，绝不采用；出版方版本线后续复发，不把 v3 自动移作 v2 结论纠错。 |
| [2502.06453v1](https://arxiv.org/html/2502.06453v1) → [v2](https://arxiv.org/html/2502.06453v2) | `fix bugs in Fig. 1`。精确版正文段落、表和 caption 比较一致；主要证据是 §3/4 与被测题组、统计表，图局部修复不用于当窗任何结论。只有原件显示修复改动测试人口、分数或所采结论才重开，未做图像逐像素同一性声明。 |
| [2402.02364v2](https://arxiv.org/html/2402.02364v2) | 显式移除 v1 的 essential dynamics，作者说明拆入 [2501.17745](https://arxiv.org/abs/2501.17745)，不是新证据证明原来阶段理论错误。定点看 v1 对应节和 v2 抽取/结果；本日报不采用被拆出的命题，当前 Books 未查到依赖本家族的论点。保留原修订线索，不复算家族分数。 |
| [2410.15959](https://arxiv.org/abs/2410.15959) | 本窗出现 v3，但不是 VLA 架构首次公开；current history 的 v5 是较晚撤回版本，未用其内容、当前 v6 也不是本窗。没有由 v3 题摘/日期证明新的支持命题，不重列。 |
| [2502.09597 PrefEval](https://arxiv.org/abs/2502.09597)、[2502.09268 GEVRM](https://arxiv.org/abs/2502.09268) | arXiv 当窗新编号已有会议版本信号；标题/核心与 [PrefEval 作者项目](https://prefeval.github.io/) 及 ICLR 正式版一致。尚未取得足以消除早稿疑问的历史根稿公开时间，也未见当窗可区分的实质机制变更。保留非候选日期线索而不称会议接收日即公开日；若恢复同核心首篇正文的公开时间，只重开这两家族。 |
| [2502.09434](https://arxiv.org/abs/2502.09434) ↔ [2407.15328](https://arxiv.org/abs/2407.15328) | arXiv admin note 明记 substantial text overlap。初版核心均为 proxy model shard、时序聚合、易被记住样本的训练选择；新 redistribution 与 augmentation 以论文专用度量为主，未建立独立长期机制/公平目标差额。无意把文本重叠等于撤回或学术不端。 |
| [2502.08826](https://arxiv.org/abs/2502.08826)；[2502.09316](https://arxiv.org/abs/2502.09316) | 多模态 RAG 综述只作分类入口；judge-free 版本的小规模 n-gram 与 GPT-4o 判分相关，不足以证实开放式事实性/帮助性尺度，拒绝把相关性提升当作修正独立 evaluator 的证据。 |
| [2502.09058](https://arxiv.org/abs/2502.09058)、[2502.09056](https://arxiv.org/abs/2502.09056)、[2502.08655](https://arxiv.org/abs/2502.08655) | 推荐、泰语模型配方与教育产品是应用切片：无可辨认可迁移的新干预或独立负面证据；本项目范围外或贡献不足。 |
| [2502.09022](https://arxiv.org/abs/2502.09022) | 单 GPT2 IOI 自影响定位；题摘可见的是新的定位组合，没有把它变成新的推理因果边界或可移植设计决策。与 Spectral Journey 的嵌入—重建独立机制链区别。 |
| [2502.08820](https://arxiv.org/abs/2502.08820)、[2502.09017](https://arxiv.org/abs/2502.09017) | CALM 的多任务数据混合与 ReAct 轨迹组合不等新的 execution contract；尚无足够与普通 mixed tuning 区分的独立增量。RAG diversity 文用 MMR/FPS 重排，局部指标不改已知相关性/多样性选择规则。 |
| [2502.08859](https://arxiv.org/abs/2502.08859)、[2502.09151](https://arxiv.org/abs/2502.09151) | EnigmaEval 扩展难题集但更低分不能独立识别机制；扩散正则例的 intrinsic dimension 属一般分数估计条件，未发现能直接改变当前文本/视觉生成系统决策的证据。 |
| 2502.09148、2502.09511、2502.09565 | 题名已确认临床、分子/科学用途的范围外线索；按 ROADMAP 暂缓，不读方法、不输出操作。 |
| 整源暂停、与之关联而不可隔离者，以及指定 OpenReview 家族 | 未访问暂停主题入口、论坛或镜像；宽列表偶遇关联只进行归属隔离，不计正面候选或缺口重扫。 |

## 日级机构入口与按需触发

- OpenAI：公开快照 `20250214164852` 的 Research 页面可见卡片有效，February 项的后停点为 02-10；官方 Model Spec 另为 02-12。Anthropic `20250214114544` 和 FAIR `20250215183502` 的回放为动态目录可见层，不能完成历史检索；结合本报告两侧机构事件和 arXiv 题摘，不把命中为空当全覆盖。以官网站点范围及 `2025-02-11..02-17` 的限定搜索只辅助查漏，未以搜索结果代证。
- Google：DeepMind 官方 publication 第 3 页 02-12 Poly-Autoregressive 至 02-20 Delta Variances；Google Research 2025/02 月归档与 `20250206221838` publication 近邻快照，日期切片补核 arXiv exact-v1。Google 作者论文来源交叉归并。Qwen Blog `20250215132716` 首屏回放从 Qwen2.5-Max/VL 到 1M，本窗相邻近邻无覆盖穿透问题。DeepSeek 官方 model news 相邻版本与开源周公告；DeepGEMM GitHub creation `2025-02-13T09:09:21Z` 不代表公开，Day 3 明确较后。Kimi 公开 Blog 列表的可见日期直接跨过本窗，官方仓库与窗口定点查询只作补漏。
- Z.ai Research 可见最旧 `2025-12-09`，README/技术发布入口只能查可见条目；精确日期 Wayback 探测最近快照 `20260628180638`，不冒充目标日。Seed Blogs 官方栏目与可见 public papers，加针对 `ByteDance-Seed` 建库检索 `created:2025-02-13..2025-02-15&per_page=100` 和 VideoWorld 的既有家族检查；其按日期之外的目录型稿不据此作机构全集。ERNIE 博客跳转后另查 repo，最近快照探测 `20250630092452`。MiMo README 的初始模型发布为 4 月，历史不适用。MiniMax 英/中文技术博客、MiniMax-01 官宣与 GitHub；`20260601015052` 的近邻太迟，§5 隔离相关目录缺口。
- SGLang：目标标签与 GitHub release API，官方 `published_at` 与 `created_at` 不是一回事；只查标签比对与受影响 PR #3550、#3442、#3466、#3500。作为已见机制发布的目标证据，不重扫周级项或全部 ordinary fix。相邻 vLLM 对比只用于排除同周误归因：GitHub v0.7.2 `2025-02-06T07:30:12Z` 和 v0.7.3 `2025-02-20T17:08:41Z` 均窗外，不纳入 Daily 的周级来源量。MLSys 仅看 ThunderServe 论文与正式会议记录，不扫整届。
- VideoWorld 公开入口由 02-10 作者项目和[复现缺口讨论](https://github.com/ByteDance-Seed/VideoWorld/issues/1) 实证；不能把该 02-10 issue 当 02-14 公告。已查 HF `commits/main` 全部 9 项的作者 Git 历史，以及 `tree/<revision>?recursive=true` 的 02-10 先代、02-14 两个增量，后者改 README 具体 CALVIN 路径也对应。同日 Go 默认入口免 KataGo 的作者说明只支持入口依赖变化，不能替论文 Go 评测。原件链接在报告 §4。
