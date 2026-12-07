# 2025-03-12 发现、首批校准与续跑位置

窗口为北京时间 2025-03-11 自然日。历史日期不随执行日移动，不取 Catchup。只查每日和实际触发的按需来源；不从历史 Weekly 回推。

## 载入实际入口

- [Wayback 近窗原路径索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250311&to=20250312&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=12)返回 12 个保存位置，初选 `20250311041135` TLS 失败；另一个已列出的 [20250311043309 原始回放](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new) 可完整读。页头是 Tuesday, 11 March 2025，三段 1062/91/730，共 1883 榜位；存在跨分类与修订，不当唯一论文或必审队列。
- [OpenAI News RSS](https://openai.com/news/rss.xml)全量 parse 后只取北京时间 2025-03-11，唯一命中的 [官方发布](https://openai.com/index/new-tools-for-building-agents/)日期字段 `2025-03-11T10:00:00Z`，转北京时间 `2025-03-11T18:00:00+08:00`，页面亦标 March 11, 2025。发表日明确；不把精确时刻当苛刻的附加准入门槛。
- [Seedream 2.0 项目页](https://seed.bytedance.com/en/seedream2_0)的文本渲染工具只返回壳，但原始响应的公开内容包含 `date: March 11, 2025`、技术摘要及 `Read Tech Report`。实读项目技术说明，限定可用的本窗内容为双语 encoder、字符字形条件、位置尺度和作者有限展示。[arXiv v1](https://arxiv.org/abs/2503.07703v1)只标 03-10 UTC 提交，ID 不在本窗原榜；[Seed 官方目录](https://seed.bytedance.com/en/public_papers/seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model)的 03-10 标签不自动证当日有项目页的全部技术内容。[Seed 03-12 正式技术发布](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)清楚披露数据、预训练和后训练，留作该真实日期的同家族独立事件定点比差，不回填到 03-11 项目页。
- [OpenAI Research Index 03-16 原始快照](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)直接取原响应，dated cards 由 03-10 的 Detecting misbehavior in frontier reasoning models 到 02-27 的 GPT-4.5 System Card；没有标 03-11 的卡。该窄历史切片与同日 RSS 的发布不能互相替代。
- Google 定点线索：[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)有 03-11 的 Gemini Embedding 卡，指向 [arXiv v1](https://arxiv.org/abs/2503.07891v1)；该 ID 不在本窗 CS 原榜。[原模型 API 发布](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/)已经在 03-07 的具名实验发布中披露 Matryoshka 表示。继续核卡片和正文的公开关系及技术增量，不能依据 v1 03-10 提交或卡片本身就把所有后续原文回填；未入本轮首批。

## 首批准入与代表排除

| 线索 | 拟判及正式证据范围 |
| --- | --- |
| 官方 [New tools for building agents](https://openai.com/index/new-tools-for-building-agents/) | 2+2+2=6。已读 Responses API 与 Agents SDK 两条发布线；前者把多模型轮次和工具放进统一 item 流，后者提供 handoff、guardrails 与 tracing。正式核原 FAQ、保留/状态和框架界限；工具可调用不等任意动作有授权，不按当前 SDK 能力回填首版。 |
| New #427 [Seesaw v1](https://arxiv.org/abs/2503.06433v1) | 3+2+2=7。处理固定 PP/TP 对 Prefill/Decode 的不同吞吐最优点。审实际权重重分片触发、分层 KV 缓存、阶段成组和吞吐/排队权衡，不采摘要倍率。 |
| New #517 [Agent models v1](https://arxiv.org/abs/2503.06580v1) | 2+2+2=6。模型内化何时触发动作，SFT/RL 与环境模拟共同改变训练数据取得；核对照是否固定执行器和可用工具，不能外推真实环境权限。 |
| New #642 [eMoE v1](https://arxiv.org/abs/2503.06823v1) | 2+2+3=7。按任务预测驻留 expert 集、按提示序列间隔复用；核错路由是否走真专家还是改 support，PPL 和请求时延分别计费。 |
| New #667 [ResMoE v1](https://arxiv.org/abs/2503.06881v1) | 2+2+2=6。共同专家由 Wasserstein barycenter 构造，剩余分量按专家近似；与 MoE 路由规则、常驻缩小及实际读/乘开销分开。 |
| New #915 [T³Former v1](https://arxiv.org/abs/2503.07338v1) | 2+2+2=6。三平面压缩、历史多尺度读出、时间差量解码共同定义世界状态。定点核 occupancy/ego 路径端点、数据与延迟，开环不等真实反馈。 |
| New #92 [How Do Consumers Really Choose v1](https://arxiv.org/abs/2503.05800v1) | 已读完整题摘。以成熟 MoE 预测消费偏好，相比旧计量模型改领域指标；未给可迁移的新 routing、训练或推理设计，范围/贡献排除。 |
| New #818 [Comprehensive MoE Survey v1](https://arxiv.org/abs/2503.07137v1) | 已读取题摘。扩大领域覆盖、归纳门控和应用，不因全面而准入为独立机制。若后续具名原件有直接矛盾或反证，再复核那一项，不把综述当多项新论文。 |

先由非作者独立校准这六拟入与两排除。首批之后从 12 分类的模型/训练、多模态、Serving/算子以及 Agent/RAG 题摘切片推进；#598 的日志作为评估输入、#291 的目标条件状态、#463 的冻结专家与 #1306/#1332/#1576/#1674/#1791/#1803 的实际修订差额还未作处置。无歧义范围外标题不做全量题摘/全文审阅。

## 补查三项 New 与窗外线索

按原存档榜位只抽取 #291、#463、#598 的完整题摘，核各自精确 v1 后入表。#291 是预测语言条件 slot 后读出动作，并非同机制的三平面占据预测；#463 训练边界不同于 eMoE 在线驻留或 ResMoE 事后压缩；#598 的目标是评价 trace 诊断器，不把另一个终答 benchmark 作独立材料。详见[证据段](../../12/README.md#4-证据与知识整合)，尚待独立回读；具名 Replacement 续下段。

[DeepMind 的 Gemini Embedding 卡](https://deepmind.google/research/publications/157741/)标 03-11，只有摘要及指向 arXiv 的全文下载，不单证当日正文可用；[03-07 API 原页](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/)已有模型与 MRL 截断能力。正文 [v1](https://arxiv.org/abs/2503.07891v1)唯一提交 03-10 22:16:45 UTC，即周一 18:16:45 EDT，过当日 14:00 截止；按[官方时程和发号规则](https://info.arxiv.org/help/availability.html)，最早北京时间 03-12 08:00。[DataCite 对应 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.07891)的注册方 `arxiv.content`、状态 `findable`、`registered=2025-03-12T02:21:22.000Z` 将上界限为同日 10:21:22+08:00。联合区间落北京时间 03-12，移交真实归属日核正文增量，不调整旧候选或把推断当全球首公开时刻。另有当窗可取得完整正文的作者原件时，才重开该归属。

## 具名 Replacement 差额

定位基于当窗原榜精确 HTML 版本，比较结构差异只用于找变更段、表和图；下列判断来自前后版本的实际相应位置，不靠页数或公告标签。原家族日期不动。

- #1674 LOOP [v2 §2/4/5](https://arxiv.org/html/2502.01600v2#S2) → [v3 §2/4/5](https://arxiv.org/html/2502.01600v3#S2)：加对另一图像扩散微调工作的独立发现归功。Leave-one-out、per-token clip、AppWorld 实验与对应评价读数未借这条引用变化；本窗不入候选，不重做 RL 历史。
- #1791 Predictable Scale [v1](https://arxiv.org/html/2503.04715v1) → [v2 摘要及 Table 1/Fig. 1](https://arxiv.org/html/2503.04715v2#S1)：摘要的距网格内最优值由 0.07% 改为 0.09%，但比较表两版都是 0.94‰、拟合式和 1B/100B 对照未变；Fig. 8 的 8B 标签纠正不是新数据切片。保表述纠错，[原家族确证](../../08/README.md#predictable-scale-part-i)未采 0.07% 或把网格称全局证明，Ch28 口径不受影响。本窗不重复入候选。独立复核仍核原图的条件，不借同论文后续修订。
- #1803 LING [v1 §3.4.2](https://arxiv.org/html/2503.05139v1#S3.SS4.SSS2) → [v2 §§3.4.2、4.3.1](https://arxiv.org/html/2503.05139v2#S4.SS3.SSS1)：把 64K 检索证据改放到长上下文后训练段；判断依据已变，列为重要修订，不把移动同一项评估当新实验。见日报必要证据。
- #1306 SCLS [v1 §§5.5、7](https://arxiv.org/html/2406.13511v1#S5) → [v2 §§V-G、VII](https://arxiv.org/html/2406.13511v2#S5.SS7)：首次看到长输出占 60% 的额外负载试验；连续批接入还只是条件路径，可改变如何看重算反侧，不是新 continuous-batching runtime。入候选。
- #1332 Mini-batch Coresets [v2 §5](https://arxiv.org/html/2407.19580v2#S5) → [v3 Figs. 2(c)、3(a)，Table 5](https://arxiv.org/html/2407.19580v3#S5)：已计时的基线原有；显存趋势和低秩 MeZO 行是新的条件对照，入候选。不能将约时长和基线在图注、正文之间交叉取数。
- #1576 Othello causal world model [v1 §4](https://arxiv.org/html/2412.07446v1#S4) → [v2 §4 新 Fig. 5](https://arxiv.org/html/2412.07446v2#S4.SSx4)：新增针对高/低结构置信度的实际反向剪除；改变证据从相关到受限行为干预，但不建立“恢复环境因果”的采用结论。入候选。

## 补查三项模型与推理

[原始 CS 窗口](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new) New #761 [EasyControl](https://arxiv.org/abs/2503.07027v1)、#782 [DistiLLM-2](https://arxiv.org/abs/2503.07067v1)、#1059 [SEAP](https://arxiv.org/abs/2503.07605v1)。辅助 [HF 03-11 实际返回的 50 项](https://huggingface.co/api/daily_papers?date=2025-03-11)交叉用来定位主题，不用社区收录日作为首公开或声明覆盖 arXiv。三篇均在首份 New 榜；精确 v1 的提交分属 03-10 08:07:17Z、08:51:32Z 与 17:59:03Z，均符合当批截止；按 arXiv 时程最早可公开为北京时间 03-11 08:00。[EasyControl](https://api.datacite.org/dois/10.48550/arXiv.2503.07027)、[DistiLLM-2](https://api.datacite.org/dois/10.48550/arXiv.2503.07067)和 [SEAP](https://api.datacite.org/dois/10.48550/arXiv.2503.07605)均为 `arxiv.content` 的 findable DOI，`registered` 按上述顺序为 04:12:29Z、04:13:28Z 和 04:26:40Z，同属北京时间 03-11；只用于限缩公开日，不写成精确公告时刻。按三项在去噪依赖、不对称监督和结构化裁剪的贡献分别处置，必要审阅和 Books 对照已写入当日日报，待非作者复核；不是重新跑全榜或扩大到后续版本。

## 当窗机构入口复原

- [Google Research Pubs 窗前](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)和[窗后](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)从 CDX 精确选定，原始压缩响应解包后各有 15 个唯一 publication 页面，两个重复，窗后新增 13 个可见链接，不代表 13 篇新公开。需定点比对的 [SSDTrain](https://arxiv.org/abs/2408.10013) 最晚 v2 提交在 02-15、[YETI](https://arxiv.org/abs/2501.09355v1)只有 01-16 提交的 v1、[Sufficient Context](https://arxiv.org/abs/2411.06037) v1 已在 2024-11、v2 在 12 月、v3 到 04 月；当日 Pubs 未给另一个带可归属时期的技术变化。其余差集涉及临床/眼科、生理、城市仿真、通用哈希／内存与无关领域，不采用为大模型系统主要机制；未扫未载入分页。
- 智谱 Research、百度中文 Blog、MiniMax 英文 Blog 各自对 20250301～20250331 原 URL 查 `statuscode:200` CDX 均返回 `[]`，随后定点看了官方现页和具名项目／财报。三个公共 GitHub `commits` REST 切片都对北京时间 03-11（UTC 03-10 16:00 到 03-11 15:59:59）返回 rate-limit error；不以其证明零事件，也不更换凭据或路径规避限制。只有新的可公开一手目录或具名发布需重开相应源，不影响已经核实的候选。

## 下一批具名线索

用原榜实际 New/Cross/Replacement 切片，限定来源清单规定的十二个分类，在架构/训练、Serving/算子、多模态/控制、Agent/检索四组按主题及同义词读标题后回读关键题摘；匹配中有范围外串词与同家族，不将各组计数相加，也不把关键词命中当候选。如下是优先续读的具体线索，不是整日关单或排除记录：

| 原榜具名线索 | 尚待处理 |
| --- | --- |
| #496 [QuantCache](https://arxiv.org/html/2503.06545v1)、#700 [DiT timestep grouping](https://arxiv.org/abs/2503.06930v1) | QuantCache 精确题摘与 Table 1 已看到，续查量化/缓存/剪层的单独消融；另一项须与低比特切片去重，勿把三种缓存混成同一对象。 |
| #265 [X2I](https://arxiv.org/abs/2503.06134v1)、#995 [V2Flow](https://arxiv.org/html/2503.07493v1)、#955 [AR-Diffusion](https://arxiv.org/abs/2503.07418v1)、#1007 [PointVLA](https://arxiv.org/abs/2503.07511v1) | 前两篇读题摘，V2Flow 初看 Table 1/3 有受限重建反侧；续查跨模态 bridge、词表身份到读出、视频自回归状态及可执行动作的不同证据，不以生成样图代工程收益。 |
| #337 [CAREVL](https://arxiv.org/abs/2503.06260v1)、#752 [ProjectEval](https://arxiv.org/abs/2503.07010v1)、#1786 [ToolFuzz](https://arxiv.org/abs/2503.04479) | 定点读完整题摘，校验是否是新测量盲区及必要修订。安全项限防御用途及作用边界。 |

原优先队列已逐项推进：技术条目进入候选，ToolFuzz #1786 的指定版本差额不构成新证据，见[独立回执](INDEPENDENT.md#arxiv-具名准入复核与作者接续)。不能因为旧队列收齐，就把未处理的主题切片当作完成。

原补查 #810 EB-Cache v1、#961 RePO v1 的时间、标准审阅和 Books 处置可复用[独立回执](INDEPENDENT.md#eb-cache-与-repo-的独立标准复核)，不回填后期修订。

## 四主题补查实载边界

2026-12-02 从同一 [CS 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)抽取 `dt/dd` 的榜位、题名、分类，New `1–1062`、Cross `1063–1153`、Replacement `1154–1883` 的原页为唯一分页停止点。按分类交集和主题表达定位，以下是此次查询返回的榜位而非候选或唯一论文数，不相加。标题含糊、可能相关或有重要修订/正确性信号的，再读完整题摘或精确差额；其余不进入逐条审阅。

| 定向查询 | New / Cross / Replacement；末项 | 回读取舍 |
| --- | --- | --- |
| `cs.AI/CL/LG`：mixture of experts、pretraining/post-training、distill language、LM training/optim/scaling、attention head、KV cache | 12 / 0 / 9；#1803 | #22 数据过滤副作用、#151 跨预训练/裁剪/恢复的 schedule、#351 用只读 attention 外接定位待准入；#231 综述只分类整理，不改变设计；#619 确有分目标 reward，须看是否超出任务自定义权重的设计或反证。 |
| `cs.DC/AR/PL/OS/PF` 加 `cs.AI/LG/CL`：LLM serving/inference、GPU kernel/memory/scheduling、KV cache、prefill、batching、expert parallel | 1 / 0 / 2；#1456 | #427 Seesaw 与 #1306 SCLS 已归档；#1456 的 property inference 是模型作答内容而非推理执行，排除错匹配。另以五系统分类的 accelerator、GPU、tensor、kernel、profile/allocate/communication 等看到 8 New、3 Replacement，另核 #4 执行轨迹训练、#378 MAC 微架构、#658 FP-INT GEMM，#1346 是独立回执已处理的科学负载。 |
| `cs.AI/CV/RO/LG`：world model、multimodal generation/reasoning、vision-language-action、visual tokenizer、生成/理解统一 | 10 / 0 / 8；#1755 | #571 UniGenX 虽以 AR+diffusion 命名，但全部报告证据是晶体和小分子，排除暂停的 AI for Science；#671 开放式专业题覆盖较广，题摘没有隔离评估器错误或反向排序；#495 与 #948 仍有独立机制线索，不因都叫多模态或机器人而并入旧行。 |
| `cs.AI/CL/IR/MA/LG`：tool calling/function call、RAG、agent memory/evaluation/benchmark、planning/collaboration | 8 / 0 / 6；#1874 | #583 直接训练置信度驱动的工具触发；#509 题摘现为拆问题、找图证据和自验证的任务组合，须见独立贡献才入；#1874 BixBench 是计算生物应用，不进入暂停范围。安全与纠错信号只核必要防御端点，不做攻击复现。 |

补检 Cross 全段只浏览十二分类交集下可能相关的题名；例如 #1113 的经济风险偏好和 #1153 的分布式优化题名不自动视为当日新正文，Cross 标签不改既有版本归属。再用 KV/量化/LoRA/VLA/visual grounding/上下文/模型压缩等同义表达拓展 `cs.AI/CL/LG/CV/RO/IR/MA`，实际 19 New、10 Replacement；这捕获 #115 教师动作引导探索、#507 去噪旋转量化、#728 LoRA 矩阵分解理论、#953 时步 LoRA 路径，排除 #457/#1873 的医学特定应用与 #1361 的非模型执行聚类量化。其余模糊项按实质和版本增量续读，不重开已独立复核的候选证据，不按命中数字充池。

### 新增五项的日期与校准

下表五项均从实际原榜 New 段直达精确 v1。对照 [当期公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，#151、#351、#509、#583 的唯一 v1 提交均在纽约周五 14:00 至周一 14:00 这一提交段，最早北京 03-11 08:00 可公开。对应 DOI 皆为 `arxiv.content/findable`；整个可能区间在当日，只用登记为最晚界。#22 提交显著早于本批，不能照用周一的最早界；独立证实该精确 v1 实际出现在本日 New 公告并已于当日捕获，登记亦在同日，采用原公告自然日，不把延后原因或精确发布时间写成事实，不把后来的正式出版放进本窗。

| 原榜与精确版本 | v1 提交（UTC） | arXiv DOI 登记（UTC），非实际公告时分 |
| --- | --- | --- |
| #22 [2503.05721v1](https://arxiv.org/abs/2503.05721v1) | 02-17 13:10:57 | [03-11 03:40:57](https://api.datacite.org/dois/10.48550/arXiv.2503.05721) |
| #151 [2503.05920v1](https://arxiv.org/abs/2503.05920v1) | 03-07 20:35:31 | [03-11 03:45:39](https://api.datacite.org/dois/10.48550/arXiv.2503.05920) |
| #351 [2503.06287v1](https://arxiv.org/abs/2503.06287v1) | 03-08 17:24:42 | [03-11 03:54:31](https://api.datacite.org/dois/10.48550/arXiv.2503.06287) |
| #509 [2503.06567v1](https://arxiv.org/abs/2503.06567v1) | 03-09 11:50:39 | [03-11 04:01:20](https://api.datacite.org/dois/10.48550/arXiv.2503.06567) |
| #583 [2503.06708v1](https://arxiv.org/abs/2503.06708v1) | 03-09 17:55:49 | [03-11 04:04:44](https://api.datacite.org/dois/10.48550/arXiv.2503.06708) |

独立校准中 #509 改判准入，依据是跨子问题关系实际加入已有 KG 邻域的筛选且有保留局部路径的消融，非仅复述常规 RAG 链。其余四项按独立意见进入正文；#231 综述和 #571 科学应用排除不变。实际回执见 [五个准入与两项排除](INDEPENDENT.md#四组主题补检的七个席位独立准入)，不把两个回执批次混作终验。

### 具名版本定点对照

同一原榜的 Replacement 子集，实际取 8 组前一版与榜示版的 HTML，只对有技术、纠错或版本变化疑点的处置点复读相应正文、表和图注；结构差额只用于定位，不等方法已经改变或插图逐字相同。

| 榜位｜版本 | 当前发现与下一步 |
| --- | --- |
| #1260 [QAT v2](https://arxiv.org/html/2404.19248v2#S5) → [v3](https://arxiv.org/html/2404.19248v3) | 旧版已有冻结 weight scale 与学习 activation scale、DeiT/RetinaNet 与约 2% 的时间描述；v3 S2.5/Table S7 增三对绝对 GPU-hour（含不同 backbone），已经独立判为既有成本方向的细化，未见改变采用条件；留分析不单列。 |
| #1273 [DynMoE v3](https://arxiv.org/html/2405.14297v3) → [v4](https://arxiv.org/html/2405.14297v4#S4.SS4) | 原榜无 HTML，后经精确提交历史校准为 v3→v4。先前比较的 v1→v2、Qwen 18→23 token/s 同 6.37 GB 已是旧证据；本窗新增的是 v4 Table 4 的 StableLM + DeepSpeed top-2 对照及 router/gate/expert 分项。不得把不同 baseline 或设备上限合成一次实验。 |
| #1366 [Perplexity Correlations v1](https://arxiv.org/html/2409.05816v1) → [v2](https://arxiv.org/html/2409.05816v2#S5.SS2) | v1 注册了拟跑扩大实验，v2 §5.2/Fig. 3、App. N 给实测：DCLM raw 池有增益、经大幅前筛的池无明显额外收益，1.4B/28.8B 读数受 10% 前置抽样和所选评估任务约束。此为新增正反结果，待独立校准，不重评分。 |
| #1392 [Visual BPE v2](https://arxiv.org/html/2410.02155v2#S5.SS2) → [v3](https://arxiv.org/html/2410.02155v3#S5.SS2) | 同一 Table 5.1 的数值原已存在，两版 Prop. 1/Eq. (3) 仍有熵表达漏负号。经具体反例重开原拟排除，只收 v3 Appendix C.1/C.2 的冻结视觉嵌入和 OCR 反侧，不据此采用真实图像最优性。 |
| #1552 [IBQ v1](https://arxiv.org/html/2412.02692v1) → [v2](https://arxiv.org/html/2412.02692v2#A3) | 旧版已有反向全码本更新和 App. B 软硬错配对照。实际新增限 v2 Appendices C/D：8 A6000 的尺度成本及重建反侧；训练费用、使用率、重建与最终理解分开。 |
| #1589 [AsymRnR v1](https://arxiv.org/html/2412.11706v1#S4) → [v2](https://arxiv.org/html/2412.11706v2#S4.SS2) | v1 已有非对称缩减、还原和匹配缓存；v2 新 §3.1/Corollary 3.1 的条件分析与 Table 2 多模型实测。Mochi VBench 改善但 FastVideo 降低（0.8225→0.8140 fast），不采无损；只审新增可迁移边界和理论假设。此处为第三方技术论文，不恢复对混元机构源的访问。 |
| #1687 [Sparse MoE Embeddings v2](https://arxiv.org/html/2502.07972v2#S7.SS3) → [v3](https://arxiv.org/html/2502.07972v3#S7.SS3)；#1755 [WeGen v1](https://arxiv.org/html/2503.01115v1) → [v2](https://arxiv.org/html/2503.01115v2) | 前者段落唯一文字差异是 hard-negative 相关引用名/年份，9 个已解析表相同；后者 50 段、5 表及核对的正文标题、图注转换文本相同，不声称外部图像制品相同。不把两项装成新机制，待独立确认停止。 |

另见 #1331 [Temporal Feature Matters v3](https://arxiv.org/abs/2407.19547v3)：原榜与精确历史相符；因公开 overlap 标记实际读 [TFMQ-DM v1](https://arxiv.org/abs/2311.16503v1) 及前版 [Temporal Feature Matters v2](https://arxiv.org/html/2407.19547v2)。2023 旧稿已有 TIB/TIAR/FSC，v2 已有另外两类维护策略且已有同一 overlap 标注。不是撤回，也不是独立再证明旧机制。v3 [App. C](https://arxiv.org/html/2407.19547v3#S3a) 和 [App. D](https://arxiv.org/html/2407.19547v3#S4a) 包含有意义的受测范围和显存反例；只记一条既有家族的重要修订，见正文与独立回执，不扩大到其余章节和版本。

### 末批具名歧义的实际停止点

从同一 03-11 原榜四个具名位置读完整题摘，并只恢复决定准入的 v1 段。#378 [Bit-weight TPE](https://arxiv.org/html/2503.06342v1#S5)的同面积比较、单元部分积密度和慢列同步确有反侧，不以 peak 数代环境，进标准审阅。#260 [MoMug](https://arxiv.org/html/2503.06119v1#S4)使用同一适配主干承载干净动作输入/文本输出与噪声动作/连续输出两接口，并有数据配比和尺度反例，进标准审阅；不是首个 AR/Diffusion 并用。#619 [Dr Genré](https://arxiv.org/html/2503.06781v1#A1)附录表为按数据集固定的经验权重，但在相同任务比较里有 LongFact 与对话反向取舍，作为目标设计证据入标准审阅，不写成动态 optimizer。这三项正式稿已列 §3/4，仍需非作者回读。

#214 [DSGBench](https://arxiv.org/html/2503.06047v1#S4)暂不准入：§4.3 用资源采集总量/人口使用率作游戏特定代理，§4.4 记录动作、当时局面和结果，§5.2–5.4 按六个游戏做相关性/行为例证，但没识别同一环境、相同预算下评分/跟踪机制修正了哪个既有 agent 选择或失败判断。不同游戏排名翻转不能隔离实时性、策略能力与代理指标。它适合作游戏诊断套件，不因五维看板和更长轨迹自动加入项目；若有同局配对检验证明原评分误判，并给可迁移分责，可重开。此处没有使用虚拟游戏的战术细节去推导真实行动。待独立复核抽检，停止于原榜组合与这些具名材料，不扩为全学科全文队列。
