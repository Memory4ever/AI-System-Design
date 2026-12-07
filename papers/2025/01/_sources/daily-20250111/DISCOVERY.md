# 2025-01-11 Daily：发现、筛选与日期证据

- 窗口：北京时间 2025-01-10；本日新建记录，不使用历史 Weekly。
- 本次检查：2026-12-02 10:17 起（UTC+08:00）。腾讯混元整源以及 Google/OpenReview 家族 `FDruZlKWUb` 依授权暂停，未查询、未尝试镜像，不当作零命中。

## arXiv：定位与停止规则

[分类 catchup](https://arxiv.org/catchup/cs.CL/2025-01-09) 返回 `Invalid date: 2025-01-09. Catchup only allowed for past 90 days`。主题补检不替代该日分类公告、交叉列出和修订清单。目的为定位原始论文；不是把整个分类送进逐篇筛选。跨源仅按 arXiv 家族去重。

首批用 [DataCite DOI API](https://api.datacite.org/dois) 限定 `client-id=arxiv.content`，查 `created:[2025-01-10T00:00:00Z TO 2025-01-10T23:59:59Z] AND (titles.title:"large language model" OR titles.title:reasoning OR titles.title:Transformer)`；`page[size]=60`，返回总计 10，单页读完。扩主题查询改用 `created:[2025-01-09T16:00:00Z TO 2025-01-10T15:59:59Z]`，以下每个 `titles.title:(…)` 单页 100，未扫全分类。时间条件只是发现用登记记录创建时间，不能证明公开日。

| 主题（对应分类） | 标题查询 | 返回总数（跨组重复、含词义噪声，非当日论文数） |
| --- | --- | ---: |
| 模型、训练及评价（CL/LG/AI） | finetuning OR "fine-tuning" OR pretraining OR "post-training" OR reinforcement OR alignment OR "vision-language" OR multilingual OR "language models" OR "language model" | 37 |
| 执行与资源（DC/AR/PL/OS/PF/LG） | "speculative decoding" OR quantization OR pruning OR "key-value cache" OR "KV cache" OR "long context" OR "long-context" OR attention OR serving OR kernel OR GPU OR inference OR scheduling OR "data parallel" OR "pipeline parallel" OR collective OR compiler | 23 |
| 多模态、生成和行动（CV/RO） | multimodal OR "multi-modal" OR "vision-language" OR "world model" OR "world models" OR "text-to-video" OR "video generation" OR "image generation" OR diffusion OR robot OR VLA OR "code generation" | 40 |
| Agent、检索与推理（AI/CL/IR/MA） | agent OR agents OR retrieval OR RAG OR grounding OR "test-time" OR "inference-time" OR reasoning OR planning OR benchmark OR tool | 25 |

独立于上述入口，抽看 [HF 当日推荐](https://huggingface.co/papers/date/2025-01-10) 和 [相邻推荐页](https://huggingface.co/papers/date/2025-01-09) 的相关标题，仅查漏；API 两日输出各一页（12、10 项），日期字段是索引线索，不替代公告。由此补得现代 GAN、视频 AR 预训练、SWE-Fixer 等具体家族。

## 首批 PRE：拟入、排除与复核

以[历史公告说明原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及 [DataCite registered 定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)为准。下列精确 v1 均在当地 1 月 8 日周三 14:00 至 1 月 9 日周四 14:00 EST 的提交档；可公告最早为 1 月 9 日 20:00 EST（1 月 10 日 01:00 UTC / 09:00 CST）。原 DOI 的客户 `arxiv.content`、状态 `findable`，精确 `registered` 给出最晚界；两界都在北京时间 1 月 10 日。该结论只限定 arXiv 公告日，不把登记时间当成公布时刻，不排除已知更早正文。

| v1 原件 | 提交历史原值（UTC） | 精确 DOI 的 registered（UTC） | PRE 的准入问题 |
| --- | --- | --- | --- |
| [Search-o1](https://arxiv.org/abs/2501.05366v1) | Thu, 9 Jan 2025 16:48:17 UTC | [2025-01-10T02:49:14.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05366) | 一次性检索不适合推理中途出现的缺知识点；动态搜索与独立证据提炼是否减轻原始文档注入的噪声？2+2+2=6。 |
| [Centurio](https://arxiv.org/abs/2501.05122v1) | Thu, 9 Jan 2025 10:26:14 UTC | [2025-01-10T02:43:15.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05122) | 多语不是一个总比例；训练阶段、语种配比和多语 OCR 是否有不同作用？2+2+2=6。 |
| [EMMA](https://arxiv.org/abs/2501.05444v1) | Thu, 9 Jan 2025 18:55:52 UTC | [2025-01-10T02:51:13.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05444) | 选择题可能用文本或浅视觉捷径答对；哪些控制能分辨真跨模态推理，并限制计算扩展的结论？2+2+2=6。 |
| [Commonsense Video QA](https://arxiv.org/abs/2501.05069v1) | Thu, 9 Jan 2025 08:44:42 UTC | [2025-01-10T02:41:57.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05069) | 把视频片段与命题验证显式连接，并改写选项测偏差；能否将证据响应与答案先验分开？2+1+2=5。 |

代表性排除（读完题摘）：[2501.05030](https://arxiv.org/abs/2501.05030v1) 将 multimodal case 序列化后用于检索增强；题摘所述 Math-24 / Backgammon 对照为没有上下文的 LLM，不能区分检索/模态表示机制增量。[2501.04944](https://arxiv.org/abs/2501.04944v1) 是遥感高光谱像素分类的空间/光谱 Mamba 适配，未提供通用表示或基础模型增量。[2501.05097](https://arxiv.org/abs/2501.05097v1) 是 CIFAR/patch CNN ASIC，不据此外推 LLM 执行；纸本已指向较早的 IEEE 成果。[2501.05171](https://arxiv.org/abs/2501.05171v1) 测 LLM 社会网络政治极化，没有隔离 Agent 委派、通信协议或协作执行的设计变量。

独立 PRE（`/root`）：直接核对四篇 exact-v1 完整摘要及独立 DOI 组合；同意四篇拟入及 CNN ASIC、政治模拟的排除样本。提醒 EMMA 的学科问题是对模型跨模态捷径的统一验收，而非科学应用；Centurio 的预训练、指令微调、OCR 三组结论分别成立，不得合并为统一比例。此条不是证据或 Books 的 POST。

## 后续身份与日期

同一公告包络适用于下列具名材料。在每个编号的 [精确 DOI REST](https://api.datacite.org/dois) 中核对 arXiv DOI、`arxiv.content`、`findable`；下表只录原字段，不以 `created` 替代 `registered`。已区分不应重新计为首次公开的旧论文、可界定的当窗事件与早期正文不明项。

| 精确 v1 原件 | 唯一 v1 Submitted（UTC） | DOI registered（UTC） | 本窗处理 |
| --- | --- | --- | --- |
| [TreeKV](https://arxiv.org/abs/2501.04987v1) | Thu, 9 Jan 2025 06:00:27 UTC | [2025-01-10T02:39:54.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04987) | 拟入，局部竞争而不是全局一次排序。 |
| [Accelerated Diffusion Models via Speculative Sampling](https://arxiv.org/abs/2501.05370v1) | Thu, 9 Jan 2025 16:50:16 UTC | [2025-01-10T02:49:20.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05370) | 拟入，精确连续 sampler 的适用与拒绝修正成本改变设计空间。 |
| [Decentralized Diffusion Models](https://arxiv.org/abs/2501.05450v1) | Thu, 9 Jan 2025 18:59:56 UTC | [2025-01-10T02:51:22.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05450) | 拟入，不平均参数，由后验路由重组独立训练的 flow。 |
| [LongProc](https://arxiv.org/abs/2501.05414v1) | Thu, 9 Jan 2025 18:16:55 UTC | [2025-01-10T02:50:25.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05414) | 拟入，长输入定点回忆与长输出过程一致性分开。 |
| [GlobalCom²](https://arxiv.org/abs/2501.05179v1) | Thu, 9 Jan 2025 11:57:58 UTC | [2025-01-10T02:44:38.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05179) | 拟入，以 v1 当时标题 `Compression with Global Guidance` 为准；DataCite 当前标题为 Global Compression Commander，仍是同 DOI 家族。 |
| [Toto](https://arxiv.org/abs/2501.05453v1) | Thu, 9 Jan 2025 18:59:58 UTC | [2025-01-10T02:51:26.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05453) | 拟入，视频 next-token objective 可同时用于生成和作为特征迁移，但不能替可控世界状态。 |
| [Serverless MoE](https://arxiv.org/abs/2501.05313v1) | Thu, 9 Jan 2025 15:29:33 UTC | [2025-01-10T02:47:56.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05313) | 拟入，按预测负载选择副本与通信，容错边界受平台内存/载荷上限。 |
| [FINDAP](https://arxiv.org/abs/2501.04961v1) | Thu, 9 Jan 2025 04:26:15 UTC | [2025-01-10T02:39:15.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04961) | 拟入，金融作逐阶段能力诊断负载，不是金融榜单提高才入。 |
| [VoxEval](https://arxiv.org/abs/2501.04962v1) | Thu, 9 Jan 2025 04:30:12 UTC | [2025-01-10T02:39:16.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04962) | 终验抽检改判入选；同一公告包络，原 DOI 客户 `arxiv.content`、状态 `findable`。 |
| [Stream Aligner](https://arxiv.org/abs/2501.05336v1) | Thu, 9 Jan 2025 16:02:51 UTC | [2025-01-10T02:48:31.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05336) | 拟入，句级改变后续实际承诺的上下文，不是最终输出整段编辑。 |
| [Analyzing Memorization](https://arxiv.org/abs/2501.05078v1) | Thu, 9 Jan 2025 09:00:32 UTC | [2025-01-10T02:42:11.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05078) | 拟入，分层消融挑战把重现训练字符串与任务泛化当同一能力。 |
| [SWE-Fixer](https://arxiv.org/abs/2501.05040v1) | Thu, 9 Jan 2025 07:54:24 UTC | [2025-01-10T02:41:15.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05040) | 拟入，固定编辑器对比定位文件及受限上下文装载。 |
| [Step-by-Step Mastery](https://arxiv.org/abs/2501.04945v1) | Thu, 9 Jan 2025 03:34:07 UTC | [2025-01-10T02:38:50.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04945) | 拟入，检查软约束难度递进在等数据/排序对照内是否独立有用。 |
| [ThriftLLM](https://arxiv.org/abs/2501.04901v1) | Thu, 9 Jan 2025 01:26:59 UTC | [2025-01-10T02:37:46.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04901) | 拟入，成本约束下 ensemble accuracy 非次模，不等同每个 API 按排名贪心。 |
| [Seeing Sound](https://arxiv.org/abs/2501.05413v1) | Thu, 9 Jan 2025 18:13:57 UTC | [2025-01-10T02:50:24.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05413) | 拟入，分离语义共现与真实同步采集，用独立素材匹配的受限增量。 |
| [Zero-1-to-G](https://arxiv.org/abs/2501.05427v1) | Thu, 9 Jan 2025 18:37:35 UTC | [2025-01-10T02:50:46.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05427) | 拟入，3D splat 表示改造成受约束的 2D 多视图属性组。 |
| [ECBench](https://arxiv.org/abs/2501.05031v1) | Thu, 9 Jan 2025 07:43:49 UTC | [2025-01-10T02:41:01.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05031) | 拟入，视觉必要性、动态及反事实问答诊断；不推为机器人闭环。 |
| [RoboPanoptes](https://arxiv.org/abs/2501.05420v1) | Thu, 9 Jan 2025 18:22:10 UTC | [2025-01-10T02:50:36.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05420) | 拟入，身体多视图的选择和故障退化条件，不单是机械设计指标。 |
| [Robust OOD Detection](https://arxiv.org/abs/2501.05228v1) | Thu, 9 Jan 2025 13:36:37 UTC | [2025-01-10T02:45:52.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05228) | 拟入，远域负例优化和近域区分可能相冲突，比较去背景语义后负类选择。 |
| [RAG-WM](https://arxiv.org/abs/2501.05249v1) | Thu, 9 Jan 2025 14:01:15 UTC | [2025-01-10T02:46:23.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.05249) | 拟入，只评检索源所有权的防御归因，不把 probe 当法律证明。 |
| [Shuffle Inconsistency](https://arxiv.org/abs/2501.04931v1) | Thu, 9 Jan 2025 02:47:01 UTC | [2025-01-10T02:38:29.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04931) | 安全例外；只审输入表示变化下安全回归与能力检测差异，不复制规避方法。 |
| [HotFlip reproduction](https://arxiv.org/abs/2501.04802v1) | Wed, 8 Jan 2025 19:29:33 UTC | [2025-01-10T02:35:20.000Z](https://api.datacite.org/dois/10.48550/arXiv.2501.04802) | 已越周三档 cutoff。安全例外仅审测试对威胁模型与检索器版本的敏感度，不复现或给出攻击方法。 |

### 首公开冲突

- **EMMA**：现 [项目页](https://emma-benchmark.github.io/) 的 2025-01-09 日期级新闻指向同一 arXiv 正文；但 [Pages deployments](https://api.github.com/repos/emma-benchmark/emma-benchmark.github.io/deployments?per_page=100&environment=github-pages) 还列出 `2040424255`（2024-12-14 10:48:06 UTC）和 `2093605424`（2025-01-08 13:39:14 UTC）。[较早公开对象](https://raw.githubusercontent.com/emma-benchmark/emma-benchmark.github.io/5ef8531e39889a606035252384fbc32fb5bffdba/index.html) 已有 EMMA 基准摘要、任务分类及模型比较，不是仅留标题；更早一个快照则仍有 Nerfies 模板正文。[deployment statuses](https://api.github.com/repos/emma-benchmark/emma-benchmark.github.io/deployments/2040424255/statuses) 和 [对应 Actions](https://api.github.com/repos/emma-benchmark/emma-benchmark.github.io/actions/runs?head_sha=5ef8531e39889a606035252384fbc32fb5bffdba) 当前以速率限额 403 失败。快照和部署请求不能证明当时成功对公众开放，不能把正式 arXiv 正文或日期级新闻当全球首公开。已读 v1 §3、§4.2–4.3/表 2–3、§5，仅保留争议；恢复上述具体 deployment 的成功和可见状态，或当期公开站点快照后定真实首公开。
- **R3GAN（2501.05441）**：[NeurIPS 2024 主会记录](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4e2acb1e1c8e297d394ae29ed9535172-Abstract-Conference.html) 及[相同核心论文正文](https://proceedings.neurips.cc/paper_files/paper/2024/file/4e2acb1e1c8e297d394ae29ed9535172-Paper-Conference.pdf) 与 arXiv v1 同为相对判别器的双边正则和从 StyleGAN2 重做基线，1/10 不重复算新方法；不是本次会议整源扫描。
- **TREAD（2501.04765）**：[精确 v1](https://arxiv.org/abs/2501.04765v1) 有“跳层保留再回注视觉 token”的准入增量，但周三 `2025-01-08 18:38:25 UTC` 尚未过 cutoff，可公告最早北京时间 1/09 09:00，而[登记](https://api.datacite.org/dois/10.48550/arXiv.2501.04765) 到 1/10 10:34:26，两界跨日。定点 Atom 查询返回 403，历史 catchup 返回 90 天限制，题名查找未取得确切公告。需要对应官方分类公告／含标注的当期快照；不把论文号、当前版本或 DOI 创建当正式公开。
- **代码不同长度外推（2501.05051）**：题摘暴露 encoder–decoder code completion 的位置编码长度边界，并非不够相关；[ICSME 2024 原活动](https://conf.researchr.org/details/icsme-2024/icsme-2024-papers/32/On-the-Generalizability-of-Transformer-Models-to-Code-Completions-of-Different-Lengths) 对应同标题、作者和结论的[会刊 DOI](https://doi.org/10.1109/ICSME58944.2024.00042)，[Crossref 首发元数据](https://api.crossref.org/works/10.1109/icsme58944.2024.00042) 记录 2024-10-06。活动页还含 `2408.09735` 但点开是另一篇 Ericsson 代码摘要工作，不用它做本家族证据。更早会刊正文已存在，不据 2025 年的编号改变归属。

EMMA 的 `2093605424/statuses` 亦受 403 限流；[Wayback 仅查目标主页的 2024-12-14～2025-01-10 CDX](https://web.archive.org/cdx/search/cdx?url=emma-benchmark.github.io%2F&from=20241214&to=20250110&output=json&filter=statuscode%3A200&limit=6) 返回空清单，不能证明网站当时不可见。重开只需一条匹配内容哈希的成功 public Pages deploy 或当时公开访问的原迹。

### 按主题记录代表性排除

| 题摘或明确标题原件 | 关闭理由（不把本窗日期未核等同未公开） |
| --- | --- |
| [2501.05075](https://arxiv.org/abs/2501.05075v1)、[2501.05209](https://arxiv.org/abs/2501.05209v1) | 工业软测量与牛只识别应用，属于词表命中，非训练或基础模型机制。 |
| [2501.05014](https://arxiv.org/abs/2501.05014v1)、[2501.05057](https://arxiv.org/abs/2501.05057v1) | 前者的产物是场景计划，评价不支持一般 VLA 环境感知—执行闭环；后者测自动驾驶场景下 curriculum/reward 的应用，不隔离通用 Agent 多方协调机制。 |
| [2501.05329](https://arxiv.org/abs/2501.05329v1) | 小 world-model 的教师蒸馏和 FP16 足以构成部署案例；题摘未提出新转移表示、跨任务蒸馏边界或相同质量下运行资源比较。 |
| [2501.04823](https://arxiv.org/abs/2501.04823v1) | 固定机器人任务的人类标注和保形 warning 具有局部统计意义；当前所披露保证针对策略错误人口的漏报，在既定任务中试验，非通用 VLA 安全约束闭环或 safety envelope。不能把域覆盖与样本可交换性外推。 |
| [2501.05360](https://arxiv.org/abs/2501.05360v1) | 允许询问人的二人 Bayesian game，有特定 payoff/rationality 的纠正行为条件；未隔离现实模型协调的监督接口或能力边界，不改系统级可纠正性承诺。 |
| [2501.05323](https://arxiv.org/abs/2501.05323v1)、[2501.05339](https://arxiv.org/abs/2501.05339v1) | 前者是网络架构展望／挑战框架，题摘无新训练或 serving 机制的可判定结果；后者主要是小视觉分类器及边缘加速器联合搜索，不能据压缩收益进入大模型执行。 |
| [2501.04858](https://arxiv.org/abs/2501.04858v1)、[2501.04974](https://arxiv.org/abs/2501.04974v1) | 分别给波斯语检索与个人传感器 QA 添加评测人口；知晓域内增益，但题摘未给可改变跨语/跨模态检索或生成设计选择的机制对照。 |
| [2501.04904](https://arxiv.org/abs/2501.04904v1) | JELLY 的语音情感和对话表达属下游专门适配；不因另一语音评价家族改判而重开。 |
| [2501.05098](https://arxiv.org/abs/2501.05098v1)、[2501.05264](https://arxiv.org/abs/2501.05264v1) | 前者扩大动作标注模态和数据覆盖，后者平衡人体姿态模型传感器；不从案例增益推基础表示或通用视觉语言控制。 |
| [2501.05127](https://arxiv.org/abs/2501.05127v1) | 特定生物识别系统的 speaker ID 场景；不纳作通用语音模型防护，也不采用攻击构造。 |
| [2501.05032](https://arxiv.org/abs/2501.05032v1) | 人性化响应题摘只概述泛化方向，未给足以改变设计的特定机制或证据变量。 |

VoxEval 原先以未独立隔离知识与语音接口排除；终验定点读 [v1 §3–4](https://arxiv.org/html/2501.04962v1)、表 3–4、图 2 后确认，固定题目的音色/音频条件对照已经足以纠正只看总体均值的评估习惯，独立归因不是该受限贡献的前提。改为 2+1+2=5、标准审阅、仅报告；未扩展检索或改判 JELLY。

未把四主题的其他硬噪声（量子、化学、天文、传统视觉等明显同词不同义）和全文索引月列表建成论文队列。单篇当前事件页轻查撤回、勘误与版本信号；例如 DDM v2 的提交是 1/10 18:58:11 UTC，已经晚于本窗北京时间日界，其结果不替 v1。当日既有旧稿修订的总体覆盖仍缺。

### 机构入口与停止位置

均按注册表主题和目标北京时间日处理；为确认相邻发布，用 1/08～1/11 的站内域名、日期和主题搜索（第一屏/有限返回）及官方项目原件，再到具名的相邻公开说明。不是每个机构的逐年全量论文目录。腾讯混元及指定 Google 家族跳过。

- **OpenAI/Anthropic：** Research 当前入口与窗口搜索可达。OpenAI 定点日期命中的 1/10 为 [2024-12-20 公告](https://openai.com/index/early-access-for-safety-testing/) 的报名截止，不是新模型、测试结果或安全约束；结束于已见 [Operator](https://openai.com/index/introducing-operator/) 1/23 和 [o3-mini](https://openai.com/index/openai-o3-mini/) 1/31 原件。Anthropic 查询模型/Agent/安全系统，定点 [Clio](https://www.anthropic.com/research/clio) 12/12、[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) 12/19、[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) 2/03，无本窗技术原件定位。
- **Google/Meta：** DeepMind 与 Google Research 的模型、训练、推理及多模态贴窗查询，另核 [Genie 2](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/) 为 12/04 原始发布；v1 [05370](https://arxiv.org/html/2501.05370v1) 作者页标 Google DeepMind，作为与 arXiv 重合的一项。Meta 查 Research、Blog 9、10 页和日期主题查询，[第 10 页](https://ai.meta.com/blog/?page=10) 可见 2025-02 更新；[05453](https://arxiv.org/html/2501.05453v1) 原件部分作者标 Meta FAIR，同时有 UC Berkeley，仍只计一个家族。
- **Qwen：** [归档第 4 页](https://qwenlm.github.io/blog/page/4/) 2025-01-28、27、26、21、14；[第 5 页](https://qwenlm.github.io/blog/page/5/) 下穿至 2024-12-25 后停止。具名核 Qwen2.5-VL 1/26、1M 1/27、Max 1/28；不能以 model ID 的日期替代公开博客。
- **DeepSeek/Moonshot：** DeepSeek 官方新闻 [V3](https://deepseek.com/en/news/deepseek-v3/) 2024-12-26、[R1](https://deepseek.com/en/news/deepseek-r1/) 2025-01-20，查架构、训练效率及推理关键词后停止。Kimi 平台与[研究目录](https://www.kimi.com/en/blog/) 下对 k1.5（1/20）与 [arXiv 论文](https://arxiv.org/abs/2501.12599v1)（1/22 提交）定点确认，均窗外。
- **Z.ai、Seed、ERNIE：** Z.ai 官方 Research 首查体现 GLM 模型/语音/训练的当前归档，并对 [GLM-4-Voice](https://arxiv.org/abs/2412.02612v1) 的 2024-12 技术原件核身份；没有当窗日档，不关闭这项覆盖缺口。Seed 对 [type=1](https://seed.bytedance.com/en/public_papers?type=1)、[type=2](https://seed.bytedance.com/en/public_papers?type=2) 日期主题做有限检查，停止在 UI-TARS 与 Seed Edge 后续原件；不把搜索命中的独立 SWE-Fixer 划给 Seed。ERNIE 博客、PaddlePaddle 项目及技术报告定点核 4.5 为后续；[千帆变更日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月) 实有 1/10 推理服务 V2 的 BearToken 获取变化：控制台可创建并取得 API-KEY。公告只支持凭据入口变化，无独立授权范围、寿命、请求认证协议或服务资源机制差额，作为窗内版本事实排除，不逐项查所有新版文档。
- **MiMo/MiniMax：** MiMo 以官方项目 [创建记录](https://api.github.com/repos/XiaomiMiMo/MiMo) 2025-04-26（独立复核查原件；作者复取受 GitHub API 限流）与之后的首代 5 月报告定位该源在窗后，不凭本日请求日期判断站点创建。MiniMax [S2V-01 官方新闻](https://www.minimax.io/news/s2v-01-release) 明列 `2025.1.10`，原结构化字段 `2025-01-10T00:00:00.000Z` 仅作日期佐证；接口使用单参考图并展示生成样例，无可独立比较的条件注入、训练细节、负面样例或基线，保版本事实，不评长期机制。MiniMax-01 原论文为 1 月中旬，窗外。

arXiv 的全部 12 个注册类别按主题执行有界补检。代表性 CL/LG 在目标公告附近日期均显示 90 天限制，其他 10 个类别 catchup 请求同为 HTTP 400；本记录不把错误证明成逐类别零项。给 TREAD 定点请求 export API 返回 403。恢复只需对应当期官方列表/邮件/可信存档；不因普通宽检索仍可用而重建整月逐项列表。
