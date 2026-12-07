# W18 的 arXiv 缺段补查

窗口为北京时间 2025-04-27～2025-05-03。本文件只补 04-27～04-29 缺少日报的 arXiv 段，另定点核旧档的日期差异。04-30～05-03 的已验日报及其原件按报告复用。

## 发现范围和停止点

2026-12-02 09:37～09:39（北京时间）。

- [arXiv Advanced](https://arxiv.org/search/advanced) 页面注明 Announcement date 仅供年／月检索。试用按日查询 Mem0，04-29 单日返回表单日期错误，04-27～29 返回空结果。arXiv [官方目录说明](https://info.arxiv.org/help/find/index.html)未给可指定历史公告日的目录入口，实际请求 cs.CL/2025-04-28 未恢复目标日公告。export.arxiv.org API 的 `(cat:cs.CL OR cat:cs.LG) AND ti:"language model" AND submittedDate:[202504241800 TO 202504281800]` 返回 403。
- Advanced 实际成功查询的公共参数为计算机科学（包含 cross-list），首提交日期 2025-04-24～28，页长 100、公告升序，题名用精确词组 OR。模型（language model、mixture of experts、reasoning model、long context）67/67，基础设施（LLM serving、KV cache、distributed training、GPU kernel、inference engine、GPU scheduling、communication overlap）3/3，Agent/评价（language agent、agent memory、task-oriented dialogue、retrieval-augmented generation、large language model evaluation、multi-agent）20/20，多模态（vision-language-action、vision language action、world model、multimodal foundation model、diffusion transformer）1/1。各首屏已到页尾。与目标日注册字段及指定分类交集为 48 个唯一身份。查询完整参数、执行时间、状态和原网页见[第一批原件](ARXIV_PRIMARY_01.json.gz)。
- 本库已有 [2025-04 arXiv DOI 原响应快照](../../../05/_sources/datacite-arxiv-202504-created/manifest.json)。按北京时间提取登记元数据，04-27 未见记录，04-28 为 747 条（ID 2504.17792～18538），04-29 为 1,508 条（2504.18539～20046）。第二步只在 17、18、19、20 四个前缀的两个日期切片提取清单 12 类交集，分别 274、570 个身份。这些数是补检元数据上界，不属于逐篇题摘队列。精简字段缺 publisher/state/client，仅用于定点查漏和路由。
- 日期据 [arXiv 告知与发号规则](https://info.arxiv.org/help/availability.html)、[2025 年原规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)和 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。正常星期日 20:00 EDT 批次为北京时间 04-28 08:00，星期一晚相应为 04-29 08:00。缺历史日公告时，用唯一 v1 提交和日程限制最早界，同 DOI 的 arXiv findable 登记约束最晚界。登记原字段并非实际公告时刻。

## 第一批题摘与日期

17 个具名 DOI 用 `client-id=arxiv.content` 及精确 DOI OR 获取，16 和 1 条的响应均完整。逐项核同 DOI、登记方、状态、唯一 v1 与 arXiv v1 的 UTC 提交字段。所列已限日期为北京时间公告包络，源原件如上，首批准入交独立复核。

| 身份 | v1 公开日期或边界 | 首批准入和版本线索 |
| --- | --- | --- |
| [UQLM](https://arxiv.org/abs/2504.19254v1) | 04-29 08:00～11:22:56 | 幻觉检测对黑盒、白盒和 Judge 观察的接口可见性要求不同，分数归一后可混合使用；统一值域不足以认证校准或事实。当前 v4 历史含 04-30 提交的 v2，另核修订日和实际范围。 |
| [Mem0](https://arxiv.org/abs/2504.19413v1) | 04-29 08:00～11:26:42 | 多会话事实先提取／整理再选择性回填，关系图分支引入跨事实关系与 update 耗费。已有产品属更早的产品事件，此处审查具名论文证据。 |
| [Triton-distributed](https://arxiv.org/abs/2504.19442v1) | 04-29 08:00～11:27:24 | 在 Python GPU kernel 编程路径内表达通信和重叠同步，须核跨节点和内序依赖。v2/3 提交晚于 W18。 |
| [Bullet](https://arxiv.org/abs/2504.19516v1) | 04-29 08:00～11:29:07 | prefill/decode 的同卡空间和时间调度随性能估计及 SLO 调整，需审共享资源干扰和对照。9 月后版改题，独立版本事件。 |
| [FlashOverlap](https://arxiv.org/abs/2504.19519v1) | 04-29 08:00～11:29:12 | 以 tile 信号和连续重排给库 collective 建就绪路径，需核同步、重排和争用成本。10 月后版改题，未倒投。 |
| [Taming the Titans](https://arxiv.org/abs/2504.19720v1) | 04-29 08:00～11:37:01 | 单版综述，本文整理既有 engine 机制和瓶颈，无独立机制、实证反例或勘误信号。只作线索。 |
| [FineQ](https://arxiv.org/abs/2504.19746v1) | 04-29 08:00～11:37:39 | 权重量化的聚类、异常值保护和索引拼接形成量化格式与加速器码制的共同设计。分别核近似平均 bitwidth 质量与专用硬件成本。 |
| [NORA](https://arxiv.org/abs/2504.19854v1) | 04-29 08:00～11:40:14 | 视觉语义能力、FAST+ 动作序列和小底座是需分别验收的工程组合，关注动作 tokenization 与模型规模／数据共同改变时的归因边界。 |
| [semi-PD](https://arxiv.org/abs/2504.19867v1) | 04-29 08:00～11:40:32 | 分 SM 等计算路径，同时共享权重和 KV，保留阶段分工并减少跨池传递，仍有共享 HBM 干扰和统一状态管理。 |
| [SwiftMoE](https://arxiv.org/abs/2504.19925v1) | 04-29 08:00～11:41:54 | 专家参数可随负载复制、优化器状态固定分片，分离参数调位与迁移完整 optimizer state 的成本。后版题名 SYMI、10 月修订。 |
| [TD-EVAL](https://arxiv.org/abs/2504.19982v1) | 04-29 08:00～11:43:19 | 逐轮 backend grounding／合规与整段比较采用不同证据，terminal 分数不足以定位中间错误。 |
| [Spark](https://arxiv.org/abs/2504.20090v1) | 日期界跨日 | 当前 ROADMAP 暂缓 AI for Science。摘要的生成／检索／评审链针对科学创意，未披露独立的通用 runtime 机制。贡献筛选结束。 |
| [Meta Policy Optimization](https://arxiv.org/abs/2504.20157v1) | 04-30 08:00～09:50:54 | 04-28 18:02:35 UTC 提交，超过美东 14:00 截止。此前按 04-28 的记录需更新，交 W18 作者核对该日复用。 |
| [One-shot RLVR](https://arxiv.org/abs/2504.20571v1) | 04-30 08:00～10:01:01 | [05-01 Daily](../../../05/01/README.md)已有同 v1 证据和 Books 处置。 |
| [ReasonIR](https://arxiv.org/abs/2504.20595v1) | 04-30 08:00～10:01:35 | 旧档显示 04-29 提交日，构造难负样本与长查询的首稿材料交 W18 作者核对该日复用。 |
| [UniversalRAG](https://arxiv.org/abs/2504.20734v1) | 04-30 08:00～10:04:54 | 旧归 04-29，实际为 04-30 的跨模态／粒度路由首稿。后版多轮 agentic 机制不回填，交 W18 作者。 |
| [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879v1) | 04-30 08:00～10:08:20 | 旧归 04-29，v1 的提交通道、数据可见性和排名对照交 W18 作者，后版长文不回填。 |

## 首批正文证据和 Books 提案

以下为作者阅读结果，供独立复核者逐项核验。未修改 Books。各日期见上表，性能只保留下列对照范围。

| v1 正文 | 支持的命题及实验边界 | 评分与 Books 处置提案 |
| --- | --- | --- |
| [Triton-distributed](https://arxiv.org/html/2504.19442v1) §2.1–2.3、§3.2–3.5、§3.8、§4 | Host 分配 symmetric buffer 并发射通信、计算 stream，device 端 wait 产生 token 再由 consume_token 把等待绑定到具体 load。跨节点示例按 block 分配 in-node/inter-node 工作，计算 tile 只等待其输入就绪。调优和算子基准限定于作者给出的 8～64 H800／MI308X、特定矩阵及传输后端；§4.1 原 GEMM 可略慢而组合路径仍改善。该证据不推出任意 fabric progress 或端到端训练加速。 | 2+2+2=6，标准。已有覆盖，`TRAIN-DISTRIBUTED-TRAINING` [Ch36 · 从 Collective Call 到 Kernel 内 Remote Memory](../../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) 已区分对称布局、进度和数据可见性；编译器 token 是这条约束的实现例。 |
| [semi-PD](https://arxiv.org/html/2504.19867v1) §4.1–4.5、§6–7 | MPS 两阶段进程各有队列，份额变化需新进程。单独常驻进程持权重和 paged KV、以 IPC 供 worker 读写，轮次完成后替换各 worker。分配 KV 页需要原子分配，切换时旧、新进程可能短暂争用，SM 分配未隔离 HBM；多 GPU 原型要求 P/D 采用一致 TP/PP 规则。作者报告 DistServe/SGLang 实例及 Dynamo/vLLM 集群测试，未独立运行或证任意流量 SLO。 | 2+2+3=7，深入。拟 `INFER-PD-DISAGGREGATION` [Ch55 · 共驻与分离之间](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) 补计算 worker 与共享状态的生存期分离，现有同 GPU、独立 stream 和可调整 SM 处没有明确说明跨 worker 重建的常驻所有者。 |
| [SwiftMoE](https://arxiv.org/html/2504.19925v1) §3.1–4.4、§5.1–5.3、§6 | Optimizer shard 始终按 expert identity 固定分布，GPU 上 expert slot 可每步重排。把本来就须传出的更新后权重送至新 slot，减少 rebalancing 的附加状态迁移；仍须重算动态集合、重绑路由和梯度归约，并维持更新版本与 expert 身份一致。指定 GPT-Small loss 门槛及 16 A100/100Gbps 的比较含训练步数与单步时间收益，不能以 slot 字节守恒证明无重配开销或扩至任意 MoE。 | 2+2+3=7，深入。拟 `TRAIN-ZERO` [Ch39 · 参数复制域决定哪些Rank共享Owner](../../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner) 补动态权重复制域与静态 per-expert optimizer owner 的时序约束，现有文字只分 expert/non-expert 的 owner 组。 |
| [Bullet](https://arxiv.org/html/2504.19516v1) §3.1–3.5、§4.1、§4.4–4.5 | 先离线用 profile 修正 wave quantization、SM 配额和跨 kernel 争用预测，再按层重评 deadline 并选择共驻容量和待执行任务。原 v1 的 A100 PCIe＋SGLang v0.3.0 对照检查了只配额、只调任务、无资源调度和完整方案。预测分类有误差，快配额与排队不能单独保障 TTFT/TPOT。后版不倒填。 | 2+2+2=6，标准。已有覆盖，`INFER-PD-DISAGGREGATION` [Ch55 · 共驻与分离之间](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用) 已说明利用 profile 选择同设备 SM 分配、判断共享显存与 SLO，并在必要时保留分池或共批。 |
| [FlashOverlap](https://arxiv.org/html/2504.19519v1) §3.1–3.4、§5、§6.1–6.3 | 以若干 GEMM wave 的 tile readiness 聚合唤醒通信，按完成顺序打包连续区，再恢复模型需要的顺序。AllReduce 需 GPU 间同顺序，ReduceScatter 保留目标行分配，All-to-All 按目的方安排，不能把任意顺序重排当成普适。CUTLASS epilogue、轮询计数、连续缓冲和后序映射均计费。A800/RTX 4090 及限定矩阵形状是算子比较，不授端到端与任意通信原语收益。与 Ch36 引用的 2604.24013 同名但作者／命题不同。 | 2+2+2=6，标准。拟 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 · 从静态通信配置到受验证的 Collective Policy](../../../../../books/part-04-training-system/36-distributed-training.md#从静态通信配置到受验证的-collective-policy) 定点核现有重叠、tile 和顺序约束是否已说明库 collective 前可逆布局变换的独立接口。 |
| [Mem0](https://arxiv.org/html/2504.19413v1) §2–3、§4.3–4.5 | 对话原文候选先提取，再与旧事实比较更新分库存储，graph 变体额外取关系路径。LoCoMo 对照表分 search、total response 和独立建库费用，full-context 的 Judge 质量仍更高；人工先取记忆的 OpenAI 对照未把 pre-extraction 计入响应时延，闭源端点及资源条件也不足以支持生产收益。本文支持读写分账和有损记忆与原文的选择。 | 2+2+2=6，标准。已有覆盖，`AGENT-MEMORY` [Ch77 · Memory Write 是高风险决策](../../../../../books/part-07-agent/77-memory.md#memory-write-是高风险决策) 承载候选来源、冲突合并、保留原文与可采用派生事实的区分。 |
| [NORA](https://arxiv.org/html/2504.19854v1) §3.1–3.3、§4.1–4.4 | 单帧与语言输入，Qwen2.5-VL-3B vocabulary 加 FAST+ 动作词；NORA 预测单步，NORA-Long 用同架构预测五步但训练步数也不同。OXE 预训练、WidowX 实机和 LIBERO 仿真只支持特定组合；双物体实体例常低于 50%，不能把格式和成功率全部归因于 tokenizer，控制时限与安全还需单测。 | 2+1+2=5，标准。已有覆盖，`MULTIMODAL-EMBODIED-VLA` [Ch26 · VLA policy](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vla-policy) 已分开感知编码、codec 容量、action consumer 与闭环效果。 |
| [TD-EVAL](https://arxiv.org/html/2504.19982v1) §3.1–3.2、§4.1、§5、§8 | Turn judge 获得数据库结果、上下文和响应，输出 cohesion、backend consistency、policy 合规分；整段 two-way comparison 输出 Elo，不同任务层的排序可不同。人类评估基于模拟用户的对话，九模型比较及默认 GPT-4o judge 不是独立真实用户外推，且对测量稳定不能等同评分规则正确。 | 2+1+2=5，深入。补读 v1 §5.2 与 Table 3–4，范围和排序不齐，保留逐轮诊断和整段比较的机制分工。已有覆盖，`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估必须把行为层级、测试分布与发布证据分开](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估必须把行为层级测试分布与发布证据分开) 区分中间步骤过程信号与真实效果。 |
| [UQLM](https://arxiv.org/html/2504.19254v1) §3.2–3.5、§4.1、§5 | 黑盒需要重复采样、白盒需要 token 概率、外部 Judge 依赖另一次推理；有标注的集合可调组合权重，值域 0–1 及 posterior score 不自动给校准概率。六个 QA 数据集用 GPT-3.5、Gemini 两端点且 GPT-3.5 调用无白盒。生成 m=15 次和人审标签成本须分列，作者未验长生成等场景。 | 2+1+2=5，标准。已有覆盖，`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序、概率校准与放行阈值承担不同责任](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已说明 scorer 可得性、独立校准域、放行风险。v2 的窗口及变化另确认。 |
| [FineQ](https://arxiv.org/html/2504.19746v1) §III–V | 权重聚类及簇内异常值改变位宽分配，拼接索引／数据和 PE 的 temporal coding 共同支持较低位宽执行。模型质量在论文离线任务对照中比较，面积和效率属于指定硬件设计比较；不能把低 bit 或硬件综合 proxy 用于通用 GPU 实测。 | 2+1+2=5，标准。已有覆盖，`INFER-TENSORRT-LLM` [Ch49 · 量化为什么不自动带来加速](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) 已把分布误差、编码布局和执行后端分别纳入验收。 |

## 第二批发现和主题筛选

2026-12-02 09:38～09:43（北京时间）。[定点列表索引与历史公告原件](ARXIV_DISCOVERY_02.json.gz)保留 12 类官方月分类入口、实际页、停止数、匹配切片 ID，以及 Internet Archive 针对 04-27～05-01 的 CDX 和 arXiv 原网页。月目录因 primary 与 cross-list 各有序，按 `show=2000` 读标题 ID 索引到尾，只有 cs.AI、cs.CV、cs.LG 需要 `skip=2000` 第二页。各类总条目／切片匹配如下。匹配合并为 844 个唯一 ID，与保存的 274＋570 登记切片一致；只筛与模型、训练、推理、Agent、世界模型、编译和系统机制相关的标题或题摘。分类强制条件是时间与主题，月目录总量不进入评审分母。

| 分类 | 实际返回与停止 | 日期切片匹配 |
| --- | --- | --- |
| cs.CL | 1 页 1,613/1,613 | 130 |
| cs.LG | 2 页 2,000＋1,064，合计 3,064/3,064 | 313 |
| cs.DC | 1 页 319/319 | 22 |
| cs.AI | 2 页 2,000＋1,081，合计 3,081/3,081 | 291 |
| cs.CV | 2 页 2,000＋575，合计 2,575/2,575 | 255 |
| cs.RO | 1 页 824/824 | 123 |
| cs.AR | 1 页 157/157 | 15 |
| cs.PL | 1 页 89/89 | 7 |
| cs.OS | 1 页 20/20 | 5 |
| cs.PF | 1 页 50/50 | 9 |
| cs.IR | 1 页 408/408 | 27 |
| cs.MA | 1 页 143/143 | 8 |

历史公告恢复到的关键切片为 [cs.AI 04-30 捕获的 recent 深页](https://web.archive.org/web/20250430040112id_/http://www.arxiv.org/list/cs.AI/recent?skip=233&show=250)，正文含 04-29 组末 106/200、04-28 组 86/86、04-25 组首 58/105。此外 [cs.CV 04-29 new](https://web.archive.org/web/20250429034748id_/https://www.arxiv.org/list/cs.CV/new)保留 134/134 新稿、31/31 cross-list、118/118 替换条目；[cs.LG 04-30 捕获的 recent 深页](https://web.archive.org/web/20250430212557id_/http://www.arxiv.org/list/cs.LG/recent?skip=350&show=25)保留 04-29 末 6/206、04-28 首 19/104。[cs.RO 04-28 recent](https://web.archive.org/web/20250428133921id_/https://www.arxiv.org/list/cs.RO/recent?skip=25&show=25)有当日末 14/39，[cs.MA 04-28 new](https://web.archive.org/web/20250428153034id_/http://www.arxiv.org/list/cs.MA/new)有当日 1/1 新稿与 3/3 替换。其他查询只支持其实际页面，部分临近日或分页响应 429，未继续重复。公开列表配合日期元数据提供补检，无法证明历史 12 类每一行、所有当期替换和异常公告均恢复。

Advanced 的 48 个日期交集含明确 out-of-scope 族。18027、18010、18128、18180、18260、18271、18383、18651、18671、18693、18880、19017、19023、19061、19066、19397、19467、19480 从题名及可见摘要判断为领域系统／特定行业数据用例，未改变受支持的通用机制。17993、18483 的完整摘要为 persona/rationale 或解释交流的行为试验，未提出有独立对照的 Agent runtime 取舍。18684 的 3D grounding 在同一 GPT-4o 的 caption 对照中有明确消融，§III–VI/Table IV 和定性单室导航已独立抽查。排除边界限运行时没有单独的动作机制或端到端闭环比较，不能把 grounding 消融写成执行效果。18738 为综述，19255 比较伦理任务分数，不独立验证对外发布 gate／审阅契约。19101 的 FL、蒸馏与密态参数合并在具名私域 RAG 场景中组合，摘要未清楚给出跨边界的新最小机制或威胁约束；结论不采用其隐私保证，留作安全抽检。19070、18373 分别是 Hinglish 数据与模拟助理 benchmark 扩展，现有摘要未见影响系统约束的独立控制或反证。

第二批 [完整 DOI 和 arXiv 原件](ARXIV_PRIMARY_02.json.gz)通过两个精确 DOI OR（16 和 10 条完整）核 26 个具名身份。24 个得到同北京时间公告日的 v1 界；以下有完整题摘或更深证据的条目分别标拟判。对于贡献成立但正文未完成者明确留普通待办。

| 精确 v1 | BJT 公告约束 | 实际主题判断 |
| --- | --- | --- |
| [MINDcraft / MineCollab](https://arxiv.org/abs/2504.17950v1) | 04-28 08:00～09:40:14 | 拟入选。协作协议要求细化自然语言计划时，具身任务完成率反而可能下降，疑似传达成本和计划消费耦合。下轮核实际条件。 |
| [Streaming, Fast and Slow](https://arxiv.org/abs/2504.17999v1) | 04-28 08:00～09:41:23 | 拟入选。将用户所见 token 节奏与生成队列 pacing 分开；论证收益依赖实际消费速度及服务器是否暂停。正文结果见下。 |
| [RAG safety](https://arxiv.org/abs/2504.18041v1) | 04-28 08:00～09:42:23 | 拟入选并仅保防御评估。安全结果随检索上下文和模型部署分布变化，基础模型安全评估不能直接继承。NAACL 官方同族见下。 |
| [DREAM](https://arxiv.org/abs/2504.18053v1) | 04-28 08:00～09:42:40 | 拟入选并仅保防御评估。将模态联合风险、正常请求过拒和安全性分别测量，训练比较需固定任务和 baseline。NAACL 官方同族见下。 |
| [Random-Set LLM](https://arxiv.org/abs/2504.18085v1) | 04-28 08:00～09:43:26 | 拟入选。输出指定 token 子集上的 belief function，构造有限预算集合，区分 token 排序与数据覆盖引发的不确定性。需检查编码复杂性及校准。 |
| [EcoServe](https://arxiv.org/abs/2504.18154v1) | 04-28 08:00～09:45:04 | 拟入选。普通链路上同实例阶段分时、跨实例滚动错开 prefill 与同卡 SM 份额是不同方案。正文结果见下。 |
| [Susceptibilities](https://arxiv.org/abs/2504.18274v1) | 04-28 08:00～09:47:52 | 拟入选。线性响应联系局部模型 observable 与数据分布扰动，限制于局部后验／微扰。当前更强结构解释不能倒填 v1。 |
| [UQ comparison](https://arxiv.org/abs/2504.18346v1) | 04-28 08:00～09:50:06 | 有对 TriviaQA 和 TruthfulQA 的独立对照，不能按综述标题排除。需要读结果限定具体校准失败和比较条件。 |
| [VLM Training Data Audit](https://arxiv.org/abs/2504.18349v1) | 04-28 08:00～09:50:10 | 拟入选并深入反侧。成员与非成员源不匹配可能让审计器学到分布区别，重建 i.i.d. 对照用来检验这个混杂。 |
| [Fast-Slow Thinking](https://arxiv.org/abs/2504.18458v1) | 04-28 08:00～09:52:46 | 拟入选。问题难度代理驱动长度奖励／KL，限制同一计算参数用于所有视觉问题；题名 current 改为 Fast-Slow Thinking GRPO，v1 机制和实验单独审。 |
| [PCCL / The Big Send-off](https://arxiv.org/abs/2504.18658v1) | 04-29 08:00～11:08:39 | 拟入选。层次分工使单一通信算法与 NIC 负载/规约成本从同一配置中解耦，测试须绑定节点内／间接口。正文见下。 |
| [TLoRA](https://arxiv.org/abs/2504.18735v1) | 04-29 08:00～11:10:27 | 拟入选。固定双随机基与可学习中间空间和 layer-level scaling，参数数目与实际优化器、开销不能等同，GLUE 不授生成质量。 |
| [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077v1) | 04-29 08:00～11:18:38 | 拟入选。用于验证 policy 的 on-policy 反馈，把真实日志重投影和 learned rollout 的干预能力分别比较，模拟图像或开环行为不足以认证真机。 |
| [WuNeng](https://arxiv.org/abs/2504.19191v1) | 04-29 08:00～11:21:24 | 拟入选。轻 hybrid recurrence/attention 组合的状态消费和训练边界，需读具体路径和消融。 |
| [Adaptra](https://arxiv.org/abs/2504.19232v1) | 04-29 08:00～11:22:25 | 拟入选。拥堵或慢 stage 下 runtime 调 warm-up、同一依赖图的消息传送和 GPU 预算，预留稳定训练恢复条件。正文见下。 |
| [SLM function calling](https://arxiv.org/abs/2504.19277v1) | 04-29 08:00～11:23:29 | 拟入选并审边界。格式合规、工具语义正确与边缘内存/延迟是分开验收项，低参数模型不能只按平均表现替换。 |
| [AndroidGen](https://arxiv.org/abs/2504.19298v1) | 04-29 08:00～11:23:58 | 拟入选。少监督场景需判别合成轨迹的实际完成/可执行性，产量选择影响向小模型迁移。 |
| [BrowseComp-ZH](https://arxiv.org/abs/2504.19314v1) | 04-29 08:00～11:24:21 | 拟入选。中文环境改变可访问来源、查询或中英文交叉验证的评估分布，需核题目搜索门、答案唯一性和对模型/搜索产品的可比性。 |
| [Unified guardrailing](https://arxiv.org/abs/2504.19333v1) | 04-29 08:00～11:24:48 | 拟入选。独立策略分类器与按任务指令的统一小模型对照，需核合成数据与无害误拒的人口。 |
| [Location privacy assessment](https://arxiv.org/abs/2504.19373v1) | 04-29 08:00～11:25:46 | 拟审高层部署反侧。视觉输入和隐私允许范围可脱节，关注测试人口及业务用途；不复述定位流程、步骤或提示。当前后版标题及测评配置不回填 v1。 |
| [Rebuilding code datasets](https://arxiv.org/abs/2504.19444v1) | 04-29 08:00～11:27:26 | 拟入选。代码与现有注释可异步漂移，替换前要用独立一致性任务而非与旧注释的相似度。ICPC 已接收的首正文身份仍有 earlier lead。 |
| [Judgment score formats](https://arxiv.org/abs/2504.19445v1) | 04-29 08:00～11:27:28 | 拟入选。相同判断任务的二元／连续返回格式可改变负判偏好，跨 scorer 输出要重验阈值，而非假设无损离散化。 |
| [Long Context Hallucination Detection](https://arxiv.org/abs/2504.19457v1) | 04-29 08:00～11:27:44 | 拟入选。单次 encoder 上下文上限下分解再聚合证据，需用跨段支持和矛盾检验局部检测的失效。 |
| [GVPO](https://arxiv.org/abs/2504.19599v1) | 04-29 08:00～11:31:11 | 拟入选。KL 约束最优解可用组内方差 objective 表达，不同 sampling proposal 要满足支持集合，不能把理论极值当实测收敛。正文见下。 |
| [PARD](https://arxiv.org/abs/2504.18583v1) | v1 最早 04-24 08:00，登记最晚 04-29 11:06:52 | [AMD 04-03 同族技术说明](https://www.amd.com/en/developer/resources/technical-articles/accelerating-generative-llms-interface-with-parallel-draft-model-pard.html)已公开 parallel mask prediction，首机制窗前；v1 新提的 conditional drop training 仍缺可定位的特定版公告。只有逐件官方日公告、版本化历史列表或同版作者带日正文可重开新事件。 |
| [BadMoE](https://arxiv.org/abs/2504.18598v1) | v1 最早 04-25 08:00，登记最晚 04-29 11:07:15 | Apr29 官方快照有 cs.AI cross-list from cs.CR，HTML 链已显示 v2。只证该日可见的分类事件，不够区分精确 v1 首日。具名剪影只保模型供应链/特定 MoE 组件的防御验证需求，不用于候选或 Books；用 cs.CR 当日既有官方首公告或同版作者正文恢复。 |

RAG safety 和 DREAM 作者 v1 都标 NAACL。各自官方 [长文 281](https://aclanthology.org/2025.naacl-long.281/) 和 [长文 604](https://aclanthology.org/2025.naacl-long.604/) 只有 2025 年 4 月字段，[ACL Anthology 04-28 的官方批次公告](https://groups.google.com/g/acl-anthology/c/mz_OjS0VNFg)明确此同一长文卷已公开，[会议网站日期卡](https://2025.naacl.org/)另于 04-29 链接 proceedings。两条均是同家族的出版社角色，04-28 的确定 arXiv v1 日期仍来自对应的联合日期。只查这两篇原件及卷身份，不扩全会议。

UQLM v2 的 [公式修订](https://arxiv.org/html/2504.19254v2#S3.SS3)已对照：v1 §3.3 的指数印成 L_i，与正文称几何平均矛盾，v2 改为 1/L_i。两个确切 HTML 的可见正文序列各 730 行，版本／引言措辞和一引文替换之外，该公式是实际机制差异。v2 提交 04-30 16:49:15 UTC，历史规则最早 05-01 08:00 北京。DataCite v2 Updated 05-01 01:03:13 UTC 不是对应版本的公告上界；目前未找到 v2 具名替换批次。v1 证据不得按错误公式重写或用 v2 推定 v1 计算实现。另核 [PyPI 原上传](https://pypi.org/pypi/uqlm/json)，0.1.0a1 原 UTC 上传为 05-03 22:47:06.631894Z（北京时间 05-04），v0.1.0 正式上传为 05-06 16:41:03.521026Z，均不按旧稿写成 W18 内正式发布。原文使用 v0.1.0 实验不证明初稿发布前已有公开包。

FineQ 独立校准见 [ARXIV_ADMISSION_REVIEW.md](ARXIV_ADMISSION_REVIEW.md#本批贡献判断)。补试官方原 PDF 外链仍无内容，该 v1 的机制与窗前会议报告/印刷同族。当前状态为首正文与版本差异待恢复，前表仅保留可核的技术观察，暂不当 W18 的新贡献或 Books 采用。

## 第二批已读正文

下表为作者证据和处置提案，独立复核按报告汇总。未列入本表的拟入选条目按上表停点继续。

| 原始材料 | 支持的命题与边界 | 评分和 Books 提案 |
| --- | --- | --- |
| [EcoServe](https://arxiv.org/html/2504.18154v1) §3.2–3.5、§4.1–4.4 | 单实例长分时段减少 phase interference，macro instance 错开 prefill phase 以缓解 TTFT 等待，缩扩时逻辑迁移 actor handle，已有实例仍持 KV。多实例状态必须持续上报，单实例切换不满足 TTFT。作者用 vLLM/Ray/ZeroMQ，L20 PCIe＋10Gb Ethernet 与 A800 PCIe＋25Gb RoCE；具体模型/流量和相同 SLO 才支持比较，端侧可平滑播放并使用持续请求的平均 TPOT 余量，该均值不保证单请求尾延时或间隔 SLO。 | 2+2+3=7，深入。Ch55／Ch56 的时分已有覆盖；跨副本错峰和 KV 原位边界落入 `INFER-PD-DISAGGREGATION` [Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)。 |
| [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1) §3–5、§6 | §5 招募 200 名英语母语参与者，通过 10 段生成内容的舒适阅读速度检查复杂度 proxy，每段有效 80～100 点。§3.2 的先行样本招募 100 人、筛后 79 人，剔除部分违反速度顺序的记录限制代表性。段落已经生成后才知道应缓放，只有服务端暂停或减慢下一段，才可能把算力给别的请求；单纯前端控制字速不减已用 GPU。实验以 WPS 模拟计算预算，复杂度算子费用、并发 decode 尾延时和调度公平未实测。 | 2+2+2=6，标准。`INFER-SCHEDULING` Ch56 的 Reasoning Budget 段已有前端可读节奏与 runtime 让出窗口，按已有覆盖提案。 |
| [PCCL](https://arxiv.org/html/2504.18658v1) §3.1–3.4、§4.1–4.3、§5.2、§6.2 | 按 GPU group 映射不同 NIC 并行，先后组合节点间、节点内 collective。AllGather 末尾要用局部转置恢复顺序，ReduceScatter 先节点内、再节点间，未据原文把末端局部转置直接倒序。指定 Slingshot 上 RCCL/NCCL 节点内路径、MPI 节点间路径与各子组算法分别选择；对比的是特定 large message/Frontier 和 Perlmutter，ZeRO-3 强扩展 GPT 7B/13B 报 batch time。没有跨网络普适加速或到目标 loss 结论。 | 2+2+2=6，标准。`TRAIN-DISTRIBUTED-TRAINING` Ch36 · 拓扑映射和群体语义已承载分层 route、库/算法和通信顺序要求。 |
| [Adaptra](https://arxiv.org/html/2504.19232v1) §3.1–3.3、§4–5、§7.1/7.4/7.5 | 拥堵使 forward、backward bubbles 向后级扩散，提前调 warm-up 数还受 activation memory 和上下游数据依赖。另允许慢链路由 CPU 代理走备用数据路径，代理激活与重排作用不同。作者 128 H800/IB 实验含干扰注入，以及一次注入 RNIC 故障后 CPU 路径仍工作的条件试验。规模增大时全走 CPU 的反侧开销明显，不等可透明替换所有 GPU-direct。 | 2+2+2=6，标准。`TRAIN-PIPELINE-PARALLEL` Ch38 的 readiness-driven 分支覆盖运行时失速重排，若采用代理路径须与 Ch36 已有 CPU 通信进度分责。 |
| [Learning to Drive from a World Model](https://arxiv.org/html/2504.19077v1) §3.1、§4.3–4.6、§5.1–5.3 | 策略控制横向动作并接自身 rollout；reprojective 与 learned simulation 生成反事实观测，带 plan head 的未来锚定模型使用离线可得未来片段构造模拟监督，部署不读取真实未来。噪声增强施于训练历史上下文，用于减轻采样误差累积。真机横向转向采用该 policy，纵向仍由经典 ACC；作者模拟 24 个回中、20 个变道情景及离线轨迹不能证明完整驾驶自治或物理安全。 | 2+2+2=6，标准。`MULTIMODAL-WORLD-MODELS` Ch25 的 Action-conditioned transition、Planning 和 Rollout Admission 已承载闭环预测与真实验收分责，拟已有覆盖。 |
| [GVPO](https://arxiv.org/html/2504.19599v1) §3.1–3.5、定理 3.1/3.3 | 固定 prompt 组上对 reward 残差的联合方差施加目标，唯一最优指总体策略且要覆盖 reference support，不授神经网络参数空间凸性、采样截断下同一解或实际训练一定收敛。1/(k−1) 的经验损失无偏依赖组内采样条件；v1 未给性能实证。 | 2+1+2=5，标准。仅报告，`TRAIN-RLHF` Ch31 已解释理想 KL 约束、reference support 和有限训练差距，具体 objective 待实际收敛证据。 |
| [RAG safety](https://arxiv.org/html/2504.18041v1) §3–5及§7 | 在 11 个 LLM 的 RAG／非 RAG 条件下，以同一安全评价框架观察上文检索改变失效人口。安全配置和可读数据各自独立通过不保证联合路径保持通过。结论依赖语料分布、任务、守则与执行设置，不能外推所有 RAG；只采用防御性的联合验收结论。 | 2+2+2=6，因安全及系统反侧深入。`PLATFORM-SECURITY` Ch72 的信任边界和 RAG 声明分层已有相同保护责任。 |
| [DREAM](https://arxiv.org/html/2504.18053v1) §3.1–3.3、§4.1–4.2、§5.1/5.3、§7 | 用来源／联合风险分解监督生成，再用模型反馈的两种评分选偏好训练对。传统训练与显式推理时分解并非同处理成本。作者用 image/text 配对、危险与 benign benchmark 对应不同指标，不把拒答增多等同认出风险，也未覆盖视频、音频。 | 2+2+2=6，安全范围深入。`PLATFORM-SECURITY` Ch72 · 图文输入的控制通道与联合语义 已明确分模态输入可单独无害且联合有风险。 |
| [VLM Training Data Audit](https://arxiv.org/html/2504.18349v1) §3.1–3.4、§4.1–4.3、§5 | 原基准的成员和对照样本来源错位，使强分类也可能只是识别数据来源。作者在四类开放 VLM 的同源划分检验方法，下降支持混杂解释；成员真值仍依赖公开训练流水线，fine-tuning、已知真实文本及集合级观察是不同问题，near chance 不证明普遍隐私。 | 2+2+3=7，深入。`PLATFORM-SECURITY` Ch72 · Membership Signal 必须先通过可识别性审计 已明确同分布、样本身份、先验与低误报语义。 |
| [Fast-Slow Thinking](https://arxiv.org/html/2504.18458v1) §3.1–3.3、§4.1–4.5 | 把成功率反映的模型当前难度与图像输入复杂度分开，再以二者调筛选和长度/参考约束。消融固定 reward shaping 条件并报告准确率/长度，仍有 verifier、生成预算、数据选择和题型作用；测试并未证明所有复杂度指标能外推，也不等推理文段真实。 | 2+2+2=6，深入。补读 β 调度与复杂度措辞不齐、MathVision 长度目标消融的准确率反退。`TRAIN-GRPO` Ch33 的长度目标与任务条件化已承载行为奖励和计算成本的双轴。 |

## 第二批其余正文与具名版本

| 原始材料 | 支持的命题与边界 | 评分和 Books 提案 |
| --- | --- | --- |
| [Susceptibilities](https://arxiv.org/html/2504.18274v1) §3.1、§4、§6 | 在局部参数后验中以 observable 与数据扰动 loss 的协方差近似对微扰的响应，符号贡献既可来自语言规律也可来自标点／空白的分布。作者只测两层纯注意力模型和局部 SGLD；有限混合量、温度、定位窗口与链混合决定估计，不授大模型全局训练因果。 | 2+1+2=5，标准。仅报告，后版新结构论证不回填 v1。 |
| [TLoRA](https://arxiv.org/pdf/2504.18735v1) §2.2、§3、Table 3 | 冻结输入和输出的随机投影、训练中间 r×r 与层级 scale，减少可更新参数亦限制子空间。四个 GLUE 分类任务使用 RoBERTa。Table 3 其它方法全为引用数据，正文均值与表中更高均值不一致。仅采用机制和受限对照，不照录任何总体均值、生成质量或执行性能。HTML 404，核官方 exact-v1 PDF。 | 2+1+2=5，深入。补读正文均值与 Table 3 的对照，保留机制，撤去冲突的总体数值。`TRAIN-LORA` [Ch30 · 冻结随机基座是另一种训练假设](../../../../../books/part-04-training-system/30-lora.md#冻结随机基座是另一种训练假设) 已有覆盖。 |
| [WuNeng](https://arxiv.org/html/2504.19191v1) §3.1–3.3、§4.1–4.5、Table 1 | 在同层引入 standard attention 和 RWKV-7 state-driven heads，再试 cross-head 信息共享和多 token 处理。16 H800 的多阶段蒸馏、SFT 和 DPO 与头架构一起改动，Table 1 标 preliminary。7B 对照行的七项均高，1.5B 与不同基线有取舍。没有把结构与训练效应独立归因，也没有发布长上下文 scaling 或运行时间证明。 | 2+1+2=5，标准。`MODEL-LONG-CONTEXT` [Ch22 · Hybrid 与迁移](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) 对精细召回与压缩状态已有覆盖。 |
| [SLM function calling](https://arxiv.org/html/2504.19277v1) §5–6、Tables 2/3/5 | 同一调用任务区分 JSON 可解析、函数/参数和值的正确性，设备侧须分别实测时延与内存。端侧仅 100 条子集，所测最好方式可与服务端条件不同；格式改善也不证明真实工具效果或通用扰动防护。 | 2+1+2=5，安全域深入。`AGENT-TOOL-CALLING` Ch78 已把结构化协议、语义效果与权限分验，已有覆盖。 |
| [AndroidGen](https://arxiv.org/html/2504.19298v1) §3.2、§4.1–4.2、§5.4–5.6 | 仿真手机记录实际轨迹和每个子目标完成位置，从不完整轨迹裁出真正先完成的可训练前缀；判定器以完整轨迹约束筛选。Llama-3-70B 的质量选择接近所测环境 oracle，未证明真实手机独立验收或无需审计；任务改写源自 AndroidWorld，一般化仍需控制任务重叠。 | 2+1+2=5，标准。`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Trajectory Judge 必须区分叙述、动作与完成证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据) 已有覆盖。 |
| [Unified guardrailing](https://arxiv.org/html/2504.19333v1) §3、§4、§5 | 按策略文字训练单策略和多策略小分类器，再搜索已训练参数的合并方案。作者分别比公共数据与自有 DynaGuardrail，并保留不同合并方案和训练样本；同族合成训练、重复测试和生产输入迁移需独立验收。F1 不直接授工具授权或未知风险覆盖。 | 2+2+2=6，安全域深入。`PLATFORM-SECURITY` [Ch72 · 动态规则先绑定可信事实与输入来源](../../../../../books/part-06-ai-infrastructure/72-security.md#动态规则先绑定可信事实与输入来源) 承载策略分类与业务执行门分责，模型合并属有限选项。 |
| [Location privacy assessment](https://arxiv.org/html/2504.19373v1) §IV-A–B、§V | 只采用部署侧的敏感性结论，原 v1 使用单个 o3 和 50 个自建配对样本，输入内容可能泄露不该对外输出的位置事实。地理区域、样本构造和外部知识均限制外推，当前更大的 benchmark 不属于 v1。 | 2+1+2=5，隐私证据深入。`PLATFORM-SECURITY` Ch72 拟已有受限观察面/输出效用边界。无定位流程或个人线索采用。 |
| [Rebuilding code datasets](https://arxiv.org/html/2504.19444v1) §III–V、Table IV | 用独立的一致性检测和代码检索检查注释与源码是否对应，再更换 CodeSearchNet 的配对注释训练 CodeT5。Table IV 部分 USE 评价用同型生成注释作参考，人工检查和其他下游任务分开判断；不能证明所有语言、数据生成器或更大代码 LLM 获益。 | 2+1+2=5，标准。`TRAIN-DATA` Ch27 可用原子对语义一致性及弱监督迁移账户。后经独立恢复 04-25 官方会议所链作者预印本的匿名公开预览，04-29 arXiv 只保版本事实。 |
| [Judgment score formats](https://arxiv.org/html/2504.19445v1) 控制组、Results 和 Discussion | 比较 binary 作答与连续答案经预设阈值后的离散结果，交换 Yes/No／数值标签，界定作答格式仍影响负判。限作者价值判断和新闻情绪的模拟人类提示、选定模型、范围和离散边界，不能证明二元判别普遍更差或外推高风险判断。 | 2+1+2=5，标准。`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序、概率校准与放行阈值承担不同责任](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已区分判分语义、协议和阈值。 |
| [Long Context Hallucination Detection](https://arxiv.org/html/2504.19457v1) §4–6、Limitations | 将长原输入划分为 encoder 可读块，再以层次共享表示聚合；分别比较无证据与矛盾两类注入。数据由作者构造并核验，黑盒端点仅有判断、没有可比连续风险分数，作者未验更长文本或跨任务，不由 encoder 支持理论层数推出真实范围。 | 2+1+2=5，深入。补读 Table 2，Latency 列为 samples/s，限于吞吐证据。`PLATFORM-EVALUATION-SYSTEM` Ch66 的原证覆盖、定位和 claim sensor 已有此类有限验收边界。 |

Rebuilding code datasets 的 [官方 ICPC 节目](https://conf.researchr.org/details/icpc-2025/icpc-2025-research/17/Large-Language-Models-are-Qualified-Benchmark-Builders-Rebuilding-Pre-Training-Datas) 记录 04-27 16:50 EDT 排定报告（北京时间 04-28），同题同作者及同一训练命题，并链接 [作者挂接 Preprint](https://drive.google.com/file/d/1PhLHxXPLY86j9y9bGxLV0T0AkrZKAw6i/view?usp=sharing)。原链接只恢复当前文件名，未获得历史首公开日。IEEE 版本链接在实际尝试中返回 418，当前另有[对应作者 PDF](https://shangwenwang.github.io/files/ICPC-25.pdf)可核内容，缺带日期的首公开证据。排定报告、出版社书目与实际正文可用日分开。后续 [历史档案](./ICPC_19444_PREPRINT_DATE.json)恢复同一 Drive ID 的匿名正文预览与历史文件名、PDF MIME 和同字节长度，服务方 Date 为北京时间 04-25 01:03:51。当前公开同 ID PDF 回读同题、作者和核心机制。两件证据联合支持窗前同家族，不声称历史 PDF 字节相同。04-29 arXiv 与 IEEE 06-17 收录按版本事实留存。

本批 MINDcraft 2504.17950、Random-Set LLM 2504.18085、Comparative UQ 2504.18346、BrowseComp-ZH 2504.19314 的正文／Books 提案由 W18 主作者续做。其余上述提案的后续独立校准与写后核按相应回执记录。

## 分类补检的具名差额及最终停止点

2026-12-02 09:46～09:47（北京时间）。从两个日期切片识别出六个额外方法／观测身份。核 [精确 DOI 及 v1/current 原件](ARXIV_PRIMARY_03.json.gz)，六条请求的第一页全部返回，与 v1 history 的唯一提交字段相符。

| 原始材料 | 日期和处置 |
| --- | --- |
| [PowerSensor3](https://arxiv.org/abs/2504.17883v1) | 04-28 08:00～09:38:39。新仪器可观察物理板功耗，摘要和示例的校准属于通用测量硬件，未形成大模型 serving／训练的测量决策增量；保留排除样本。 |
| [DriVerse](https://arxiv.org/abs/2504.18576v1) | 最早 04-24 08:00、登记上界 04-29 11:06:40，跨 W17/W18。候选技术是轨迹分别转文本条件和视平面运动先验，再对动态区域对齐。04-29 cs.CV new 和同批 cs.AI 深页未恢复该版本，cs.RO 存档只有 04-28 末页。现 [作者仓库](https://github.com/shalfun/DriVerse) 无对应首稿日期，索引日期复述提交不能分窗。隔离待精确 cs.RO 公告或作者同版带日首稿。 |
| [EM Policy Gradient](https://arxiv.org/abs/2504.18587v1) | 最早 04-25 08:00、登记上界 04-29 11:06:58；cs.AI 官方 04-29 存档标题和链接已明确为 v1，角色是来自 cs.LG 的 cross-list，不能单独排除较早的 primary 首稿。但 E-step 按 reward 重加权旧 rollout、M-step 优化有界 weighted likelihood 值得单列早稿线索；当前 2026 v2 大改题名与正文，不代表 2025 v1。定点待 primary 新告。 |
| [AGILE](https://arxiv.org/abs/2504.19365v1) | 04-29 08:00～11:25:35。摘要的 GPU 端异步 NVMe 与 cache 分工面向图、DLRM/数据分析的外部寻址，缺与模型生成 KV、权重或训练状态相关的可比性条件。本次保留硬件路径的查漏线索，未采用该方向的性能或软件活性结论。 |
| [GPA-RAM](https://arxiv.org/html/2504.19683v1) | 04-29 08:00～11:36:08。v1 §III–V 用示范中的初始抓取作为可复用先验，再分离视觉空间关系和时序状态更新；有冻结抓取特征提取器及整体去掉 GPA 的受限对照。RLBench/指定实机的采样与控制设置不能普遍批准成功率和实时安全，后版多次改写不回填。拟 2+1+2=5 标准，`MULTIMODAL-EMBODIED-VLA` Ch26 的动作先验、状态和闭环分验已有覆盖。 |
| [Max-Affine Attention](https://arxiv.org/html/2504.19901v1) | 04-29 08:00～11:41:20。v1 §§3–5、定理 4.1/4.2 和 §7 中，带线性预处理的单头以 softmax 近似 max-affine 分区并重派数值；结论依赖固定长度、紧域及存在足够分区／宽度。视觉小数据的噪声实验不证明标准固定小头可训练到任意味预期或通用多头压缩有效。2+1+2=5，深入。补读图注和正文的加噪对象差异，仅保留受限观察。`MODEL-SELF-ATTENTION` Ch14 的作用范围与存在性/训练分账已有覆盖。 |

BadMoE 的精确 [v2 摘要页](https://arxiv.org/abs/2504.18598v2)已恢复，题名相同但摘要确有变化，不能预设措辞差异无关。v2 按提交 UTC 04-29 02:23:57 的正常排期，最早 04-30 08:00 北京；原样保存的 04-30 04:01:12Z cs.AI 快照已渲染 v2 精确 HTML 链，至晚该时可列出 v2。独立回读两份精确 HTML，将版本后缀与日期归一后，正文、实验表和限制一致。v2 记录为当日公开列示，摘要变化未产生可采用的防守正文增量。仍需对应 cs.CR 具名原告或带日同版作者公开物来定 v1 首日。

PARD 的 [AMD 同族原说明](https://www.amd.com/en/developer/resources/technical-articles/accelerating-generative-llms-interface-with-parallel-draft-model-pard.html)明确在 04-03 介绍 parallel draft、一次 forward 生成多 token 与适配系列 target；当前文章不能给首稿 conditional drop 的披露日。已有 cs.LG 恢复页只含 04-29 末六项和 04-28 首十九项，不足确认该 arXiv 版本，04-29 之后的作者代码和 ICLR 版本不填入 W18。

UQLM v2 的同版公式更正已证，05-01 后从目标分类的公开分页、CDX 切片仍未取得这条具名替换公告。arXiv 当前全文和 DataCite Updated 各有版本及索引角色，不能据两者给出精确公开日。若恢复带当日版号的 arXiv 公告、官方日邮件，或可以定界该 v2 的作者公开事件，只重开改正事件及其相关采用，不撤销 v1 已有证据。

本轮缺段声称的覆盖范围为四个主题检索实际结果、12 类的两个已保存注册日期切片、可取得的历史公告段和具名精确版。04-27 在现存四月 DOI 登记切片无条目，查到的官方历史日组亦未见普通 04-27 北京公告；仍无该日异常/延期证据及两日全部分类的历史公告。该限制仅能随原始日告或等价官方剪影定点补齐，不作为新论文零命中证明。

补查的 2504.17950、2504.18085、2504.18346、2504.19314 正文和 Books 判断已写入[论文差额记录](./PAPER_DELTA.md)。FineQ、PARD、BadMoE v1、DriVerse、EMPG 和 UQLM v2 的具名日期或版本差额在各自停点保留；后续同 ID 存档关闭了 ICPC 作者稿的日期缺口。
