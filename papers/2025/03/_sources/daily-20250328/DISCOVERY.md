# 2025-03-28 Daily：发现与筛选

只处理北京时间 2025-03-27。首次取证 2026-12-02T21:38:57+08:00。无 Catchup；混元用户停查，不访问、不替代。

## 官方原榜

[Wayback availability 定位](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250327120000)，[官方 CS /new 回放 20250327114752](https://web.archive.org/web/20250327114752id_/https://arxiv.org/list/cs/new)，HTTP 200，2,058,192 B，SHA-256 `b7ab72d46189c1cc2c5f5bfc181bda622ce3406fa01af5611ee5516af82e029b`，原件临时缓存 `/private/tmp/aisd-0328-cs.html`。原标题日期 Thursday, 27 March 2025；单页 show 2000 至尾部，New #1–345、Cross #346–394、Replacement #395–675，结构解析 675 条、675 个唯一 ID。该日榜在北京时间 03-27 19:47 已可查；结合 [当年公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与榜面确认公开日，以下各 UTC 字段是提交，不是公告。

[CV](https://web.archive.org/web/20250327173921id_/https://arxiv.org/list/cs.CV/new) 103/22/105、[LG](https://web.archive.org/web/20250327183424id_/https://arxiv.org/list/cs.LG/new) 55/53/70、[IR](https://web.archive.org/web/20250327191425id_/https://arxiv.org/list/cs.IR/new) 4/3/5，实取均为原榜 03-27；每个分类按 arXiv ID 与 CS 总榜求差都为空，不相加。其余九类 availability 在同一查询时点最近快照：CL/AI/RO 为 03-28；AR/DC/PL/MA/OS/PF 为 04-01/03/04/06/06/08；尚未恢复单分类当日原榜，后续按 CS 原榜的全部 `Subjects`（含交叉标签）做相关主题投影；不宣称独立分类历史目录已取全。

首轮在 New／Cross／Replacement 三段分别标题定位：LLM/language model、reasoning、Transformer、multi-agent、VLM/diffusion/VLA/world model、KV cache/quantization/inference/parallel、training/foundation model/tokenizer/MoE、benchmark。标题用于抓线索，读下表完整原榜题摘和精确 v1 题摘；#106 以官发及报告合并。还需四主题同义补检、系统分类交叉与 Replacement 具名差额；不把 675 条或正则命中变成逐篇正文队列。

## 首批准入：请求独立校准

全为 CS New；按原榜定位下列 #，精确 v1 公告日 03-27。初始拟分与排除保留；[独立首批准入](INDEPENDENT.md#首批准入与代表排除)已过，不是证据审阅、Books 或日级回执。

| 位置及精确 v1 | arXiv v1 提交 UTC | 拟入理由／初分与证据边界 |
| --- | --- | --- |
| #45 [Cross-Tokenizer Distillation / ALM](https://arxiv.org/abs/2503.20083v1) | 03-25 21:44:10 | teacher/student token 边界不一致时，改为近似匹配序列条件似然而非共享 token KL 或以硬标签 NTP 为主；检查跨分词 self-distill、异模型数学蒸馏和共同词表后 ensemble 的独立端点，不假定任意分词损失等价。2+2+2=6。v2 03-27 UTC 是提交、不在本次 New，另核当窗是否公告再谈差额。 |
| #91 [Maya](https://arxiv.org/abs/2503.20191v1) | 03-26 03:33:01 | 训练性能模型的工作负载描述可能脱离真实执行；用虚拟设备拦截训练调用，拟把工程可观测面与模拟时钟连接；需要看 device coverage、通信估计误差和成本搜索实测。2+2+2=6。 |
| #106 [Qwen2.5-Omni v1](https://arxiv.org/abs/2503.20215v1) / [官方发布](https://qwenlm.github.io/blog/qwen2.5-omni/) | 03-26 04:17:55 | 单个文本生成流不能直接兼顾语音跟随与输出等待；Thinker 文本隐状态供独立自回归 Talker，音视频交织与 TMRoPE 对齐输入时间，流式解码另有窗口；需要核同输入/不同输出的干扰与首包时间条件。3+2+2=7。官博与 arXiv 报告为一家族，不重复计数。博客原 HTML `datePublished=2025-03-27T00:00:45+08:00`。HF 较早的固定卡和版本公开性另见 [来源账](SOURCES.md#qwen-时间边界)。 |
| #133 [L4](https://arxiv.org/abs/2503.20263v1) | 03-26 06:09:55 | 训练故障不只是按日志条数告警；平台故障记录区分跨作业、空间、时序证据，亦分别验证日志筛选和故障节点定位。应核标签分母、环境日志口径、是否真的减恢复时长。2+2+2=6。 |
| #188 [MoLe-VLA](https://arxiv.org/abs/2503.20384v1) | 03-26 10:05:38 | 用动作当前状态分别决定保留哪些 Transformer 层，不沿用固定截尾；以内部蒸馏恢复任务相关特征。只核仿真与真实抓取任务上的准确率、计算与控制代价，不用结果推出一般安全性。2+2+2=6。 |
| #250 [Adrenaline](https://arxiv.org/abs/2503.20552v1) | 03-26 13:48:35 | PD 分离后两侧闲置资源不同；将 decode 的 attention 工作和对应状态有条件回送预填充端，比较 decode 批量、prefill 干扰与同步折损；不能把局部容量提升当通用吞吐。3+2+2=7。 |
| #342 [Understanding R1-Zero-Like Training / Dr. GRPO](https://arxiv.org/abs/2503.20783v1) | 03-26 17:59:14 | 将基座已有行为与 RL 新增效果分开；指出 GRPO 归一化可导致优化偏向，并提议修改目标。证据要区分 response 长度分母和组奖励尺度，及训练步、token 和预算是否可比。3+2+3=8。 |

**首批代表排除（独立抽核）：** New #1 [舞蹈同步](https://arxiv.org/abs/2503.19917v1) 的完整题摘用已有 2D/3D 姿态估计量化舞团动作，不研究可迁移的表示或模型机制（范围）；#113 [Transformer-based Architectures](https://arxiv.org/abs/2503.20227v1) 的完整题摘复述 BERT/GPT 与既有 GLUE/SQuAD 表现，无新机制、失效或同预算基线（贡献）。[OpenAI Zendesk](https://openai.com/index/zendesk/) 的当窗官文明确流程编译和执行角色，但只是部署案例；没有公开流程语义、匹配的控制比较，80% 是方向而非验收测量，不把 CoT 视为忠实审计。三个是不同理由的样本，不代表整榜已筛。

**首批外的定点保留（不预签）：** #12 [LogQuant v1](https://arxiv.org/abs/2503.19950v1) 榜内但 Comments 有 ICLR SLLM；已经定位同作者 [OpenReview 稿 PHrqpxUczG](https://openreview.net/forum?id=PHrqpxUczG) 及搜索提取的旧稿结果，直取 challenge/API 403，暂不能用“under review”或爬虫日期证明先公开或不存在实质差额。后续同稿判断见 [具名来源收口](SOURCES.md#具名触发收口)。

## Anthropic Tracing 当窗联合发布

**一项联合发布，非三项。** [官文](https://www.anthropic.com/research/tracing-thoughts-language-model)在 [已恢复的 News 同标题同 slug 原对象](SOURCES.md#anthropic-tracing-日期恢复)以 `2025-03-27T09:16:00.000Z` 标记发布（北京 03-27 17:16）。官文正文同次介绍两份 03-27 的互引原稿；两篇实质不是重复稿：一篇构造与验证诊断方法，另一篇用该方法考查 Claude 3.5 Haiku 的具名行为。按同一研究发布合计一个家族候选，分开记录两条主张；作者导读、案例原稿及后发布的配套视频不作为各自的新 release 重计。

| 原件 | 具名增量与独立审阅边界 |
| --- | --- |
| [Circuit Tracing 方法稿](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) | 从“表示中有哪些概念可读”推进到“特定输入上提出哪些路径可影响输出，以及怎样检验路径”：用跨层 transcoder 近似 MLP，局部归因图提出候选路径；在所测小模型的无害算术/事实任务中将图预测和实际干预区分。固定 attention 与归一化口径，图不解释 QK 路由的形成；重构残差和剪枝是盲区，输出近似不能替代原模型内部机制一致。 |
| [On the Biology of a Large Language Model 案例稿](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) | 不是另一套 tracing 算法；Claude 3.5 Haiku 的诗歌押韵例给出生成行首前已有可观测的候选韵脚、干预后续行相应变化的局部证据。只读无害案例及 Limitations：案例按可解释性选择，证存在性，不证出现频率、普遍规划、完整电路或模型安全。标题的 biology 是对模型内部机制的比喻，不采用临床、真实生物、绕过或攻击步骤。 |

**3+2+2=7，独立准入通过**，见[实际回执](INDEPENDENT.md#medha-修后与两处机构原件)。变化在解释流程从单个特征读出走向能在原模型上检验的局部路径假设；其通用限制也改变诊断证据的取舍。[作者已落正式证据与 Books 比差](ANTHROPIC_TRACING.md)，在日报只列一项，Ch5 已有覆盖。待回读实际投影，不申请写位、不改原有候选日期。

## 主线定向补检

解析 CS HTML 的 title/subjects/榜位，先限定 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的全部 Subjects（非只 primary），再在三段分别过以下同义词。数字是标题线索，可跨列重复、不可相加；没有要求全量读正文。

| 主题 | 实际词组（含大小写、连字符变体） | New / Cross / Replacement |
| --- | --- | --- |
| 训练 | post/pre-training、distillation、RLHF/GRPO、fine-tuning、training failure/workload、virtual emulation、model merging、dataset selection、synthetic data、continual learning、preference alignment、long-to-short、reasoning RL | 17/1/7；另由第一轮补 #342 R1-Zero 和 #231 visual instruction tuning |
| 推理/系统 | inference、KV cache、offload、serving、speculative、parallel decoding、runtime、accelerator、datacenter network、quantization、throughput、memory bandwidth | 8/1/11 |
| 多模态 | vision-language、multimodal、world model、VLA、end-to-end speech、video generation/understanding、diffusion、flow models、spatio-temporal | 37/2/33；另由第一轮补 #106 Qwen2.5-Omni 等非直译标题 |
| Agent | multi-agent、tool use/call、RAG/retrieval-augmented、reasoning agent、deep search、long-horizon planning、reflection、browser agent、function calling | 10/2/4 |

九分区另请求 CDX 精确 `from=to=20250327&filter=statuscode:200`，CL/DC/AI/RO/AR/PL/OS/PF/MA 均返回空数组；不是 arXiv 各类无命中。已覆盖的是 CS Subjects 投影与 CV/LG/IR 同日原榜之并集；新具名线索只重开受影响分类。

[第二批](BATCH2.md)保存已定点的 New、MCP SDK、Replacement 与代表排除；[第三批](BATCH3.md)已处理 #97/#241/#635 及 #12 的补件，并提出额外主线准入。未将已见宽榜设成逐项义务；后续只复核具名待判项和拟入选。

## 末次具名版本定点

在已做的 Replacement 样本之外，对 `#447/460/465/471/543/639` 各实取相邻两个历史 HTML。先结构比较正文小节、图表题注，再查受影响位置；不遍历所有版本。#460/#465/#471 的目标版本提交均为 03-26 UTC，公告由 03-27 原榜 Replacement 给定。

| 版本 | 经原件定位的差额和待核判断 |
| --- | --- |
| #460 [SGDRC v3](https://arxiv.org/html/2407.13996v3) 对 [Missile v2](https://arxiv.org/html/2407.13996v2) | 03-26 13:59:53Z 提交。v2 已有 shadow page table 着色；v3 §7.2 是动态 VRAM 带宽分配的 bimodal tensor，§9.1 Fig. 16 另量 VRAM footprint，端到端改为 P40/A2000 工作点。不是改名/重新声称旧 PCIe 结论。拟重要修订，不重复评分；须核内存成本、测试范围及未覆盖 MIG/独立租户保证。 |
| #465 [MagicDec v4](https://arxiv.org/html/2408.11049v4) 对 [v3](https://arxiv.org/html/2408.11049v3) | 03-26 17:42:17Z 提交。v3 已有压缩 draft KV 与静态选法，v4 新 §4.4/Fig. 5 有 SnapKV 固定和 PQCache 动态在具名 RULER 子任务的接受率/成本比较：接受率接近时静态优，条件分布足够拉开时动态可能胜；A.3 的跨 runtime 测量又独立。不把推算 speedup 当部署同负载测速。拟重要修订，不重复评分。 |
| #471 [Relevance Judgments v2](https://arxiv.org/html/2409.15133v2) 对 [v1](https://arxiv.org/html/2409.15133v1) | 03-26 13:08:41Z 提交。v1 已有“用模型产真值会给被测设量程”的论证；v2 §7 新写评估模型可在真实主题人工标签或 pooled relevance 等**有特权信息**时评估不掌握相同证据的系统，仍无未来可测保证。实质收窄原警告，非新跑 benchmark；拟重要修订，不重复评分。 |
| #447 [v3](https://arxiv.org/html/2406.01572v3)→[v4](https://arxiv.org/html/2406.01572v4) | 仅核非生物图像对照的 App F.1.2：多有限定性样例，没有独立的同预算通用模型结果。本项目不引入其暂缓领域应用，不复述双用细节。 |
| #543 [PAINT v2](https://arxiv.org/html/2501.12206v2)→[v3](https://arxiv.org/html/2501.12206v3) | 标题/节、主要正文段和图表题注结构对比一致，不因版本号重报。 |
| #639 [统一 RLHF v1](https://arxiv.org/html/2503.19523v1)→[v2](https://arxiv.org/html/2503.19523v2) | 实际对比只见 §1 一段背景语句有差，目标、评价与论文其余主要结构未变；不重报。 |

只请不同的非作者复核本节的三个正项和上述负样，尤其 #471 是否真的加入影响选择的例外，而非只看篇幅扩张；不再碰本日前批或共享 Books。

## 末次题摘门槛闭合

四处最接近“只是换数据或组合”的题摘，进一步定点读精确 v1 图表，结束这一组，不扩大样本。三个新增作者准入提案交末批非作者，与上节 Replacement 分别核，不重复先前批次。

| 原榜位置（03-27 New） | 实际读到的证据及作者拟处置 |
| --- | --- |
| #13 [ACVUBench v1 §4 Table 5](https://arxiv.org/html/2503.19951v1#S4.T5)，v1 03-25 16:28:24Z 提交 | 不是以声音类别加数据结束。同 Gemini-1.5-pro 的音视频／只视频／只音频输入在其任务集测 78.34/62.78/54.10，说明不能用只视频结果代表 AV，并不隔离每种提示/任务；§4 还分排序、说话人和不同 judge。拟 2+2+2=6。 |
| #20 [LEGO-Puzzles v1 §4 Table 4](https://arxiv.org/html/2503.19990v1#S4.T4) | 按 horizon 的小样有同模型 CoT 利弊方向不一致，但更深任务难度变化，没有单因素的模型或轨迹长度控制；只回答局部任务压力，未达到新评估协议或足以替换既有链式推理比较。代表排除，请抽查这一边界。 |
| #332 [MCTS-RAG v1 §4 Table 2](https://arxiv.org/html/2503.20757v1#S4.T2.fig2)，v1 03-26 17:46:08Z 提交 | 原拟排除仅凭摘要；实际同 Qwen2.5-7B-Instruct 的内部 ablation 分开关闭两种 retrieval action 及 rollout 数量，产生不同任务和预算的显著反侧（8 vs 4 rollouts 在部分基准反退）。不能把两组 Enable All 与 rollout 行当同一设置。改判拟 2+2+2=6；核心是检索何时进入搜索路径、有无额外 rollout 的选择，不重报简单组合。 |
| #345 [Mobile-MMLU v1 §6 Tables 3–4](https://arxiv.org/html/2503.20786v1#S6.T3)，v1 03-26 17:59:56Z 提交 | 同题把正确标签固定 A/B/C/D 或重排后测，不是只有面向移动的题库。Qwen2.5-7B-Instruct 四位置分数跨度反对“一次题序等于稳定测量”，随机多重置换也不认证模型概率；不以此报告端侧硬件实际功耗。拟 2+2+2=6。 |
