# 04-10 Daily：原始发现与首批交独立校准

仅北京时间 2025-04-09（UTC `[2025-04-08T16:00Z,2025-04-09T16:00Z)`）。本日原无日报或候选；不加载其他日报，不用 Catchup，不访问或替代用户暂停的混元。不改 Books、State 或索引。

## arXiv 历史原榜

[Wayback availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250409103000) 定位后，实际取 [20250409103640 id_ 回放](https://web.archive.org/web/20250409103640id_/https://arxiv.org/list/cs/new)，HTTP 200，传输 646,916 字节、解包 2,301,053 字节，SHA-256 `236b3767775047c7578254960daa88a7c12303c9502e9558472164af368714d0`；本机只读副本 `/private/tmp/aisd-author-20250410-cs.html`。页头 Wednesday, 9 April 2025；New #1–441、Cross #442–475、Replacement #476–771。回放时刻是抓取时刻，不当公告时钟；宽榜数不是候选数。

以 `20250409103700` 请求登记的 12 个分类的 Wayback availability，只有 [cs.CV](https://web.archive.org/web/20250409104401id_/https://arxiv.org/list/cs.CV/new) 返回 04-09 精确榜；实际重取完整 587,922 字节，SHA-256 `d5379543deda9fe4cc89b41378c02189945994a0d39a6e8b82aed531f229bade`。页内 97 New、22 Cross、63 Replacement 的 182 个 ID 全部已在 CS 总榜，分类段不同，不累加。其他最近回放分别是 CL/AI 04-07、LG/RO 04-15、DC 04-03、AR 04-01、PL 04-04、OS/MA 04-06、PF 04-08、IR 03-28，均未当目标准日。总榜 Subjects 投影实际可取 CL 66/0/64、LG 117/14/118、DC 5/0/9、AI 123/6/96、CV 112/7/63、RO 36/1/18、AR 4/0/5、PL 4/0/2、OS/PF 各 1/0/0、IR 35/0/10、MA 6/0/8（同 ID 可并列，按总榜所属区段计）。这是后续主题定位范围，不宣称取到了另外 11 张分类日榜。

New/Cross 标题查找实际范围 #1–475，共 86 条唯一命中（下列组可重叠，不能相加；仅作第一轮线索）：

| 题名组 | 实查词簇 | 命中 |
| --- | --- | ---: |
| 训练 | pretrain/post-train、reinforcement learning、distill、preference optimization、fine-tune、MoE、attention head、tokeniz、data selection | 25 |
| 推理／运行 | inference、serving、KV cache、speculative decoding、tensor parallel、scheduler/scheduling、quantiz、MLIR、GPU kernel | 16 |
| 多模态 | vision-language、visual autoregress、diffusion、world model、VLA、robot policy、multimodal | 28 |
| Agent／评价 | tool/function call、multi-agent、language/LLM agents、agentic、retrieval-augmented、reasoning、judge | 23 |

首批仅打开下列 9 条完整原榜摘要。主线同义词、宽榜题名补查及 Replacement 的具名差额仍待做；不把剩余 77 个标题命中或宽榜其余条目当成全文任务。其他 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 入口要按主题补定位，不以一个总榜证明覆盖闭合。

### 首批六个 arXiv 拟入

以下均为 04-09 原榜 New。UTC 是精确 v1 提交记录，和公开公告分别保留。分数供独立校准；无正文通过或 Books 决定。

| 榜位与精确 v1 | v1 提交（UTC） | 初步判断及后续边界 |
| --- | --- | --- |
| #62 [Reasoning Models Know When They're Right](https://arxiv.org/abs/2504.05419v1) | 04-07 18:42:01 | `2+2+2=6`。隐藏状态置信探针从观察性相关走到决定是否提前结束，须分别验探针可信度、提前退出后的正确率和计算成本。不把未来答案可预测写成内在因果或普适验证。 |
| #138 [DEL](https://arxiv.org/abs/2504.05598v1) | 04-08 01:12:59 | `2+2+2=6`。同一模型自推测中同时动态选退出层和草稿长度，区别任务级静态最优与上下文内接受率；核接受率估计税、跨层状态及与目标策略的一致性，不预采倍率。 |
| #178 [Suitability of RFT to Visual Tasks](https://arxiv.org/abs/2504.05682v1) | 04-08 04:45:00 | `2+2+2=6`，具名反侧定点加深。鼓励多思考的训练目标在复杂和简单视觉任务上方向可相反；核奖励实际变化、预算、任务分层，避免从额外输出推断内在推理。 |
| #209 [DDT](https://arxiv.org/abs/2504.05741v1) | 04-08 07:17:45 | `2+2+2=6`。语义条件编码与 velocity 解码分责后才出现跨相邻扩散步复用的分支；核复用对象、筛选时的质量预算、训练收敛和推理成本分别计算。v2 04-09 04:23:38Z 是提交，原榜 New 明绑 v1，不反填。 |
| #286 [HybriMoE](https://arxiv.org/abs/2504.05897v1) | 04-08 10:47:37 | `2+2+2=6`。不稳定的 expert 选择让静态 CPU/GPU 分配不足；作者分层内执行、层间预取及 cache 保留，须核三者是否分别有效、PCIe/CPU/GPU 的关键路径与替代配置。只准入论文机制，未核运行。 |
| #438 [Hogwild! Inference](https://arxiv.org/abs/2504.06261v1) | 04-08 17:59:41 | `2+2+3=7`。多个推理 worker 并发写读共享注意力状态以消费同伴部分进度，差额是协作可见性与执行的改变，不等请求间静态 prefix 复用。核 RoPE 位置、可见快照、预算、基线和反侧；不把 v2/3/4 反填。 |

### 代表排除和定点筛选

- **#28 [ECG-DiaNet](https://arxiv.org/abs/2504.05338)**：完整题摘是临床糖尿病风险预测，医学/领域应用按 ROADMAP 暂缓；不从融合、AUROC 或规模推成通用模型系统增量。不评分。
- **#235 [Spatial Reasoning Survey](https://arxiv.org/abs/2504.05786v1)**：主线内；完整题摘给图像、点云、混合模态分类及研究限制，未给新的实证反例、状态结构或可验证训练/评价合同。不评分，不排除整个空间推理主题。
- **#378 [Leanabell-Prover](https://arxiv.org/html/2504.06122v1#S4)**：按首批回执保定点正文。实际读 §4 Table 2、Exploration 小节和 §5：MiniF2F whole-proof 的 SFT→RL 前后比较与 SFT 温度探索曲线不能单独归因于 cognitive-behavior 数据；作者定性指出 RL 后自反思有减弱趋势，未给独立量化对照。作者不把“该数据单独有效”纳入；可独立校准这个具名限度是否足以支撑一条只保整套配方的候选。不把它混入已独立签收的 #28/#235。

## 具名机构发布与已触发来源

- **[Google A2A 首发](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)** 拟 `3+2+2=7`，兼为 `SRC-A2A` 触发。官方原文与原始 `datePublished` 都标 04-09（日级），未补造 Blog 时刻。已取提交历史和 04-09 08:13:41Z 的 [初期 README](https://github.com/a2aproject/A2A/blob/69a24017d4963b738f426359b69e80c5f5ea9c7d/README.md) 与[同树 JSON 规格](https://github.com/a2aproject/A2A/blob/69a24017d4963b738f426359b69e80c5f5ea9c7d/specification/json/a2a.json)；commit 时刻仅识别原始文本，不替博客发布时钟。Agent Card 发现、远端持久 task 状态和 artifact 输出改变 Agent 协作契约，区别本地同步工具/进程调用；正式核轮询、流式或异步路径及能力/权限边界，不把后版接口或生产控制保证回填。只算一个家族。
- A2A 补确时间：[官方仓 #17](https://api.github.com/repos/a2aproject/A2A/issues/17) 为非仓成员在 04-09 15:17:25Z（北京时间 23:17）提交实际 demo 使用问题，[#18](https://api.github.com/repos/a2aproject/A2A/issues/18) 和 [#19](https://api.github.com/repos/a2aproject/A2A/issues/19) 的外部作者同在截止前开始协议讨论。这提供技术内容当窗已经外部可见的上界，不是发布的精确时刻；先前内部 PR 不用作独立公开钟。
- **[Google Ironwood 首宣](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference/)** 拟 `2+2+1=5`，发布约束定点审。原 HTML `datePublished=2025-04-09T12:00:00+00:00`（北京 20:00）；现页标 04-23 更新；[Cloud Next 首发总览](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next25?hl=en)确认同批推理硬件公告。拟只保硬件把内存访问、片间互联纳入推理规划的公开设计方向，原规格要先通过历史稿对照；不采后改规格，不将峰值和比较营销当量产交付、生产吞吐或 SLO。
- **[Google ADK](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/)** 补拟 `2+2+1=5`：原公告日级 04-09，[0.1.0 PyPI 元数据](https://pypi.org/pypi/google-adk/0.1.0/json) wheel 上传 04-09 12:38:18.131057Z（北京 20:38），[对应 tag 固定源码](https://github.com/google/adk-python/blob/e95bfd25986d093d88e32684488cb41f7f0c2cfd/src/google/adk/agents/sequential_agent.py) 已读到顺序节点将同一 invocation context 传子 Agent 并向上 yield 事件。候选只能以 runtime 的状态/事件边界为增量，不和 A2A 远程 task wire 重复；静态顺序流程本身不算新，后续看实际事件如何进 Session，若只是既有流程包装即可降为排除。
- **[AI Hypercomputer ／ Pathways on Cloud](https://cloud.google.com/blog/products/compute/whats-new-with-ai-hypercomputer)** 补拟 `2+2+1=5` 窄发布信号。具体原稿日级 04-09，Linked [同批 Google 技术发布](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-ai-hypercomputer-updates/) JSON-LD 12:00Z。分开记 Ironwood 硬件和 Pathways/JetStream 运行时：prefill 与 decode 可以在分离资源上独立伸缩，是当年云产品声明，不是 PD 机制首创或已实测 SLO。若当时预览范围无证据，只保声明。05-09 JetStream 性能表不回填。

### 给独立复核者的首批边界

先交独立校准范围仍是六个 arXiv v1 的完整题摘与 04-09 原榜、A2A 和 Ironwood 的当窗日期和核心披露，以及 #28/#235 两类排除。校准贡献与评分，不验收正式证据、全来源或 Books；更新的 #378 排除、ADK、Pathways 和下列追加对象另作小批。独立结论由非作者自行记录，不由本文件代签。

## 定向追加原榜筛选

追加实读 #38/#75/#139/#252/#392 的完整原榜题摘，连同前批合计 14；#378 另外已有一处定点原文检查。下表时间均为精确版本提交 UTC，公开归属来自 04-09 原榜各自的 New 区，不因提交时间改日。

| 榜位和版本 | v1 提交（UTC） | 作者定向判断 |
| --- | --- | --- |
| #38 [Binary PTQ](https://arxiv.org/abs/2504.05352v1) | 04-07 04:50:04 | 拟 `2+2+2=6`。保留 `W(1+1)A(1×4)` 的结构差：权重额外分组位，激活等价拆成 4 路 INT1 而不是无额外成本的 W1A1；后续看 Hessian grouping 与 INT4 拆分在同质误差/硬件条件下的比较。 |
| #75 [Taxonomy-Aware VLM Evaluation](https://arxiv.org/abs/2504.05457v1) | 04-07 19:46:59 | 拟 `2+2+2=6`。把自由文本映射到标签再按分类树分开计正确/具体程度，可以区分可接受上位类和完全错误类别；须核映射失败和分类树适用边界，不宣称开放式评价普适。 |
| #139 [Skywork R1V 技术报告](https://arxiv.org/abs/2504.05599v1) | 04-08 01:19:20 | [作者仓发布轴](https://github.com/SkyworkAI/Skywork-R1V/blob/main/README.md#-news) 明列 03-18 原模型、03-26 AWQ、04-09 报告。不按新模型纳入；只在旧模型精确材料与本窗 v1 的自适应长度蒸馏或视觉迁移对照证实新增时才纳报告差额。 |
| #252 [EMPO](https://arxiv.org/abs/2504.05812v1) | 04-08 08:48:51 | 拟 `2+2+2=6`。不是合成问题：在未标注查询上用答案的潜在语义分组/熵构造自我反馈；后续核语义等价判断所依赖的模型、自信错误及 base vs instruct 端点。 |
| #392 [V-MAGE](https://arxiv.org/abs/2504.06148v1) | 04-08 15:43:01 | 完整题摘给五种游戏、视觉定位/时序/记忆技能与 Elo 人机差；当前未辨出是否有等决策或感知信息的对照能隔离视觉端故障，先不入、不否定其新环境。 |

Replacement #476–771 实际题名筛查训练 46、运行 20、多模态 13、Agent/评价 17（可重叠）。按具体版本优先 #605 LeanKV v2、#692 Recitation over Reasoning v2、#708 MILLION v2、#734 VAPO v2；已从原榜对应 HTML 链接定位是 v2，不把现行 latest 当当日版本。这是定点差额队列，不按全部标题命中深入。

### 四项 Replacement 的实际停止点

| 事件版本 | 作者实际对照和处理 |
| --- | --- |
| #605 [LeanKV v1](https://arxiv.org/html/2412.03131v1) → [v2](https://arxiv.org/html/2412.03131v2#S7) | v2 提交 04-08 14:05:12Z，公开归属 04-09 原表。v2 §7 可定位相对 v1 的 LongBench Table 2、QwQ-32B Table 3 及 CPU 多线程内存管理 Fig. 11；不重报异构 K/V 压缩算法。拟重要修订、不重复评分，下一步只核新对照的错配、分母和负侧。 |
| #692 [RoR v1](https://arxiv.org/html/2504.00509v1) → [v2](https://arxiv.org/html/2504.00509v2#A2.SS6) | v2 提交 04-08 16:51:11Z。本窗 v2 新增 B.6 英译例，不只是翻译图：GPT-4.5 指明 “opposite directions” 有歧义，作者再添加更明确的出发位置/方向表述比较。保留为窄修订线索，不当成新英语 benchmark 或全表反例；下一步只对照该处的两次实际回答和主表是否不变。 |
| #708 [MILLION v1](https://arxiv.org/html/2504.03661v1) → [v2](https://arxiv.org/html/2504.03661v2) | v2 提交 04-08 04:34:44Z。归一化方法正文、表格与图注 diff 给出致谢、背景表述、图引用、LongBench 文字润色；采到的量化评估数字和核心方法段未出现新增实质条件。代表普通修订排除，不以正文比对宣称审核每幅图像素。 |
| #734 [VAPO v1](https://arxiv.org/html/2504.05118v1) → [v2](https://arxiv.org/html/2504.05118v2) | v2 提交 04-08 03:06:22Z；原榜 04-09 Replacement。实际抽取正文、表、图注差异只有作者行新增成员及 Fig. 1 拼字修正；不是 RL 机制或反侧新事件。 |

## 系统分类补检

在 04-09 CS 原榜按 Subjects 取 `cs.DC/AR/PL/OS/PF` 并集，去重 15 New、0 Cross、14 Replacement；用 kernel/model/load balancing/scheduling/GPU/low precision/offload/communication/memory/tensor/compile 等题名签名命中 13 （8 New、5 Replacement，和之前主题组重叠，不能相加）。已读四条新增具名原榜完整题摘，v1 提交都只作识别：

| 榜位 | v1 提交（UTC） | 作者当前判定 |
| --- | --- | --- |
| #35 [Thanos](https://arxiv.org/abs/2504.05346v1) | 04-06 11:38:44 | 动态 block mask 与 n:m 合同有关，但尚不分清只是可配置 mask，还是真实硬件稀疏执行。只定点看 exact v1 的 pattern 更新、同预算可比对照和 kernel，不按营销 SOTA 直接入。 |
| #65 [Safe Automated Refactoring](https://arxiv.org/abs/2504.05424v1) | 04-07 18:48:43 | 19 Python 项目的静态 tensor 分析可将一部分函数迁向 graph，重点是副作用/trace 可判定而不以自动打 decorator 代语义。核是否旧公开的同核心（有旧工作线索）以及 exact v1 实质，而非直接按标签“safe”扩读。 |
| #159 [TAGC](https://arxiv.org/abs/2504.05638v1) | 04-08 03:33:39 | 拟 `2+2+2=6`：FSDP sharded gradient 上同时有可合并编码和动态稀疏分支；必须拆“lossless homomorphic”认证的是哪部分，以及近似分支对质量/通信量。 |
| #366 [Nonuniform Tensor Parallelism](https://arxiv.org/abs/2504.06095v1) | 04-08 14:35:40 | 拟 `2+3+2=7`：故障域内部只迁低 TP 保留健康 GPU，低 TP replica 怎样加入原 DP 组和硬件补偿要分验；摘要给的近零损是带条件方案，不把 rack 建议当实机。 |

其他匹配中 #286/#605 已处理；#197 硬实时 RISC-V 虚存与 #434 一般并发数据结构具名未给模型 consumer，范围排除；#83 开放世界场景编程范式、#702 RISC-V near-memory cache 和 #719 remote accelerator calls 不因题名系统词当成 LLM 候选。完整题摘实读范围仍仅为以上四条新增，截点不是宽榜穷尽。

## 主线同义词加查

对同一 CS 原榜 New/Cross #1–475 追加四组 title 检索：训练（policy optimization、reward model、learning dynamics、finetune、spars、model merge 等）15/0；推理系统（early exit、bitwidth、tensor parallel、fault、offload、cache 等）8/2；多模态（visual generation/reasoning、vision-language、spatiotemporal 等）13/1；Agent（agent、memory、tool use、self-verification、test-time、trajectory 等）39/0。各组互有重复，不能相加，也没有把关键词命中直接计入候选。

实际打开十条完整原榜题摘 #70/#144/#232/#276/#300/#385/#388/#390/#412/#415。八条进入局部原件读取，六个新正式判断和四类代表排除见 [BATCH4](BATCH4.md)；系统分类对照和 #378/#392 后续见 [BATCH3](BATCH3.md)。#60/#125/#162/#416 的标题已经给出明确领域对象，非项目主线；不为标题清查进入全文或把 771 条总榜当候选分母。筛查沿单日主题词、分类辅助、首尾代表样本与具体版本差额为止，未宣称全学科召回。

## Replacement 末次具名补检

按 04-09 原榜号并逐一对官方 submission history，拉取下列准确的两个相邻版本，实际比较抽取的段落、表格单元及图注。不因显示大小相同即断言无改动，也不以 HTML 对照声称审过图像像素。

| 榜位和版本 | 原件差额与停点 |
| --- | --- |
| #537 [MTAD v2](https://arxiv.org/html/2407.09722v2) → [v3](https://arxiv.org/html/2407.09722v3#S5) | v3 提交 04-07 21:21:40Z，原榜指 v3。已实取 [2024-12-25 OpenReview 旧 PDF](OPENREVIEW.md#537-mtad原榜有改版但所查新表已经公开)，附录 Tables 9–10 已是 arXiv v3 Tables 4–5 的实测，这次只进主文，不重报论文。另一个 README 04-09 多候选代码事件缺同窗固定树，隔离；v4 04-10 提交不回填。 |
| #553 [BFPO v1](https://arxiv.org/html/2408.15313v1) → [v2](https://arxiv.org/html/2408.15313v2#A3.SS3) | v2 提交 04-08 11:04:33Z、原榜公示 04-09；[二月 OpenReview 原稿实档](OPENREVIEW.md#553-bfpo可核-arxiv-v2-附录差额)无新增 LoRA/超参附录。采用重要 arXiv 修订，仅防御评价反侧，不给全渠道首日，不重复评分。不采用 Table 6 与主表冲突处作跨训练比较。 |
| #664 [DataMan v2](https://arxiv.org/html/2502.19363v2) → [v3](https://arxiv.org/html/2502.19363v3) | v3 提交 04-08 03:21:10Z；原榜无 HTML 版本链接，用历史序列和对应日期定位。Fig. 2 的 10K ShareGPT 比较原已给，后版在正文更精确注明 `Overall Score l=5` 的 78.5% 而非任意分桶；Table 11 的文字/表格式变化未出现实质新运行。不重计，若引用这个数须带分桶。 |
| #685 [Best-of-N v1](https://arxiv.org/html/2503.21878v1) → [v2](https://arxiv.org/html/2503.21878v2) | v2 04-07 17:44:38Z。核心 query bound 在 v1/v2 都表达为覆盖量平方根乘奖励尺度/误差，主实测仍同 GSM8K 等、以及无接受时回退 BoN；归一求解的附录复杂度尾句从显式 `|Y|` 写法改成 `N` 记号，不能据记号变化推一个新渐进保证。无新增正式候选；不以字节异同替代定理对照。 |
| #701 [ViLaMP v1](https://arxiv.org/html/2504.02438v1) → [v2](https://arxiv.org/html/2504.02438v2) | v2 04-08 15:36:11Z：对照确认长视频主体结果和模型配置未新加，改动含 no subtitles/audio 的输入范围澄清；不另入或宣称多模态音频处理。 |
| #704 [Envisioning Beyond the Pixels v1](https://arxiv.org/html/2504.02826v1) → [v2](https://arxiv.org/html/2504.02826v2) | v2 04-08 16:43:44Z：解析差分是导言例子表述，无新编辑对照。v3/v4 在后，不看。 |
| #738 [NoveltyBench v1](https://arxiv.org/html/2504.05228v1) → [v2](https://arxiv.org/html/2504.05228v2) | v2 04-08 16:51:01Z：新增文字澄清适当时关闭 RAG/工具，不是新开关配对或新实验；保为口径说明而非新的结果。 |

末项独立任务只核 #537 论文去重／代码隔离、#553 的重要修订正式证据和其余说明性更新抽样，不扩到窗口外所有版本或整会场。BFPO 已列为第 27 项，原 26 项的独立正式回执复用。
