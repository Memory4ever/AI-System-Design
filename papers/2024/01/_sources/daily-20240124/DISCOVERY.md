# 2024-01-24 Daily｜发现与首批准入

接力 `ASD-DAILY-2024-0102-RELAY`。报告日期 2024-01-24，前一个完整北京时间自然日 2024-01-23，UTC `[2024-01-22T16:00:00Z, 2024-01-23T16:00:00Z)`。本对话独占当日 README 与同日 _sources 的作者写入；独立复核另记。

[原榜 20240123050300](https://web.archive.org/web/20240123050300id_/https://arxiv.org/list/cs/new) 复验为 Computer Science new 原件，共 1,977,540 bytes；栏目标题同为 Tue, 23 Jan 24。New 1–572（572）、Cross 573–633（61）、Replace 634–1015（382）；1015 个唯一 ID，首项 `2401.10893`、末项 `2401.10845`。本地 SHA-256 `9b3e4ca80cefcbdc936cb2c609d0ddcf7edfa665a429684a3e040e605c1cc0e7`。05:03:00Z 为捕获时刻，不当单篇公开时刻。当窗主题题名筛与相关摘要，非逐篇队列；未使用 Catchup。

| 材料 | 初判和机制差额 |
| --- | --- |
| [N16 SeeClick](https://arxiv.org/abs/2401.10935v1) | 拟入选；屏幕截图替代长 HTML 后新增定位失败模式，专门测意图到 UI 锚点映射，不将定位准确率当可靠的长链执行。 |
| [N113 TetriInfer](https://arxiv.org/abs/2401.11181v1) | 拟入选，深入；混合负载下把切块 prefill、两段物理分离、decode 热点预测分开；须核消融及传输成本，区别于一般 PD。 |
| [N148 CaraServe](https://arxiv.org/abs/2401.11240v1) | 拟入选，深入；冷启动期间让 CPU 做 adapter 子路径、同时间加载 GPU，结合 rank-aware 放置。检查 CPU 资源、PCIe、同步与尾延迟；CPU 不承担完整 base。 |
| [N179 BANG](https://arxiv.org/abs/2401.11324v1) | 拟入选；大图不能全放 GPU 仍可让图和查询执行分工，检查 recall、实际数据移动和通用检索系统边界。 |
| [N245 GSM8K-Zero](https://arxiv.org/abs/2401.11467v1) | 拟入选；以无需计算的对照检验 CoT 过度生成，须分开答题错误、额外 token 与存在不必要步骤。 |
| [N262 Temp-LoRA](https://arxiv.org/abs/2401.11504v1) | 拟入选，深入；用会话临时 adapter 保存早期文本的派生状态而不是逐 token KV，需保有更新费用、信息损失和隔离约束。 |
| [N295 HDiT](https://arxiv.org/abs/2401.11605v1) | 拟入选；在像素域由层级 attention 切分高低分辨率计算，而非依赖潜变量 codec。须验线性项成立条件和端到端代价。 |
| [N402 不可学习的可计算函数](https://arxiv.org/abs/2401.11817v1) | 拟入选，深入；全体可计算目标的不存在性约束须核量词，不把理论构造提升成所有实际任务必错。 |
| [N461 MMCBench](https://arxiv.org/abs/2401.11943v1) / [N462 CMMMU](https://arxiv.org/abs/2401.11944v1) | 拟入选；分别检查扰动不变性与中文多模态题，稳健性、语境和准确率三者不互相替代。 |
| [N542 attention 各向异性](https://arxiv.org/abs/2401.12143v1) / [N563 APT](https://arxiv.org/abs/2401.12200v1) | 拟入选；前者给训练目标反例并需区分实证与先天结论；后者联合裁剪和训练注入，检查训练和推理两份账。 |
| N49 / N56 / N79 / N324 | 代表排除或不展开；FAIR 清单是否超越现有数据合规需再定点对照；材料领域、入侵及生物不采用操作性内容。 |
| R729/R749 和其余高相关 Replace | 待版本差分及日期，不把修订榜当首发或改变原日期。 |

[Qwen 官方博客 01-23](https://qwenlm.github.io/blog/qwen/) 自称介绍此前型号及路线，文内型号公开时间早于本窗，暂不重复计首发。其可能的新工件需一一确认身份。[Google Research 01-23 Exphormer](https://research.google/blog/exphormer-scaling-transformers-for-graph-structured-data/)属于从 ICML 2023 原成果再讲，不因本日博客重新算原论文；如有与原文不同的实质证据再入。待核其它固定机构/触发、余项与非作者首批；混元继续暂停。

## 首批准入交接：八个 New 与代表排除

已按同期原榜重读上表 N16、N113、N148、N179、N245、N262、N295、N402 的完整题摘，以下为先交非作者的边界，不计作证据完成。其余原线索不因分批而改判。

| 原榜拟入选 | 需要独立校准的新增点和反侧 |
| --- | --- |
| N16 SeeClick | 从不可取的结构树转到截图并专门学习/测图文定位，用 ScreenSpot 的坐标命中核文本/图标与设备差距。限离线、普通界面、有授权的定位与聚合评价，不采用自动执行流程、实际站点或安全绕过；位置正确不保证后续动作合法或长链完成。 |
| N113 TetriInfer | 不重复计一般 P/D 分离；定长 prefill 分块、物理隔离和对 decode 热点的预测式资源安排要比有无各项、不同 prompt/output 混合负载与移交费用。摘要的资源、TTFT 与 JCT 指标不当任意系统的共同 SLO。 |
| N148 CaraServe | GPU 仍算 base，申请的 LoRA adapter 可暂在 CPU 做 prefill 子路径，在其搬到 GPU 时重合；rank-aware 是另一项优化。要分别核同步传输、冷启动比例、CPU/GPU 预算、SLO/尾延迟，并看 adapter 已热的反侧。 |
| N179 BANG | 把压缩向量/距离计算放 GPU、图探索所需状态保 CPU，面对单卡无法放整图的情形。比较同 recall 的吞吐、拆出的 PCIe 工作与 baseline 资源；不是端到端 RAG 质量/尾时延结论。 |
| N245 GSM8K-Zero | 人工构造无需实际计算的题，分清多余计算率、正确性、输出 token 和提示条件；不能从一组人工题得出所有长 CoT 低效。 |
| N262 Temp-LoRA | 在线训练暂态 adapter，把较早自产文本变为可丢弃、按请求所有的派生状态，非原 KV 或原文恢复。须核阶段更新、短窗预算、跨段遗忘、会话隔离与训练成本；不把生成 PPL 与真实回忆或总时延混用。 |
| N295 HDiT | 像素域的层级注意力在局部高分辨率和低分辨率全局间分账。要证固定层级/窗口时的复杂度假设，验证像素重建和几种观测对照；不从线性名义项推出端到端线性 GPU 时耗。 |
| N402 Hallucination is Inevitable | 形式结论围绕可计算学习者与可计算目标的量词交替；要读定义、定理构造、目标依赖与任何复杂度限制，不以存在反例作每个现实问题必错证明。 |

代表排除已读同期完整题摘：[N63 TDE-GNN](https://arxiv.org/abs/2401.11074v1)的可学习时间阶数只在普通图学习基准，未建立大模型状态更新或执行计划的关系；[N94 ConceptThread](https://arxiv.org/abs/2401.11132v1)使用常规模块提取课程视频概念并做交互可视化，转用场景和可用性并不改大模型解释或服务设计。[N49 FAIR](https://arxiv.org/html/2401.11033v1)仍留续批近门槛：有核制度/清单之外的偏差案例与表 5，不先把有实验误排成纯综述。敏感领域/安全标题不展开操作；分层抽样与首批准入不等整日源覆盖。

## 12-04 作者复验、版本和归属

- 北京窗口仍是 01-23。重取原榜 200，1,977,540 bytes，SHA-256 与上文一致。本地缓存 `/private/tmp/asd240102-boards/20240123-20240123050300.html` 也同指纹。HTML 栏目 ID 连续至 1015，网页的 1–1015 终点重复在页首/末，不是第二页。主题首轮在 New/Cross/Replace 全范围用 language model/LLM/Transformer、diffusion/multimodal/world model、inference/training/LoRA/adapter/quantization/GPU/kernel/compiler、retrieval/Agent/reasoning 等寻找线索，补看各栏相邻标题、相关摘要；没有把 1015 个命中当三栏逐项待办。审阅以 README §3–4 清单为准，不把早期表的“拟入选”当已采纳或日签。
- 榜头原文的名义收件区间是 Fri 19 Jan 至 Mon 22 Jan，三栏公告标记 Tue, 23 Jan 24。[同期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)下该批对应周一美东 20:00，即 01-23 01:00Z / 09:00 北京时间的名义起点；不当作每篇精确上线。终点证据为当窗直接公告榜，不将提交时刻、归档抓取或当下页面更新时间改称公开时刻。新稿通过原榜 ID、精确版与当前官方版本历史交叉核。只对有具体早稿/撤回/修订信号的对象再追。
- C582 StreamVoice v1：[当前历史](https://arxiv.org/abs/2401.11053)是 Fri 19 Jan 2024 23:05:05 UTC 提交，[DataCite 同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2401.11053)为 `arxiv.content`、`findable`、`registered=2024-01-23T03:52:38.000Z`，下界 01:00Z 到登记上界均在北京 01-23；与原榜 C582 合立，不把 cross-list 类型直接作首发。撤回标注只在 v3，非本次 v1；v2 07:06:25Z 是提交，不能混入当日公告或沿用 v3 数据。
- N262 Temp-LoRA 的 [官方版本历史](https://arxiv.org/abs/2401.11504)明确 v1 和 v2 均为 withdrawn；v1 HTML 与 PDF 实返 404，当前 v3 不是替代。保留此前初筛理由只为审计，本日不入选、不评分、不写 Books；撤回不是访问缺口。
- N16 SeeClick 有早期仓库时间，不忽略。北京 01-22 的[首个可见提交](https://github.com/njucckevin/SeeClick/commit/2db8ccf5972af351c968a0c1f39e55d7690cfd35)增 README、两张 benchmark 图和项目文件，提交文件表没有完整论文；北京 01-23 01:25:12Z 的 [下一主要提交](https://github.com/njucckevin/SeeClick/commit/e4a6a5b4f1c6c9261808e4828df553d51fdc21e7)是数据 README，11:31:05Z 补 citation。早期 benchmark 工件与完整正文分别归属，不仅凭 Git 时间证明当时公开；保留已证原榜正文日。只有更早完整原稿及公开记录同时出现才重开正文归属。
- N549 SpatialVLM 有更强的早稿线索：[项目仓提交](https://github.com/spatial-vlm/spatial-vlm.github.io/commit/e83a7976aea92399d7aa2a25ae6e3e7403daf8f0)在 01-22 08:47:18Z 已修改 `static/spatial_vlm_paper.pdf`，之后 [01-23 02:58:45Z 提交](https://github.com/spatial-vlm/spatial-vlm.github.io/commit/970aa3902baae1bea5a12642eb88861584dbb1f4)称换成 arXiv 版本。文件进入历史不证明 GitHub Pages 或仓库此前已公开，arXiv New 也不排除之前公开同核心。v1 §3–4 表 1–3 和深度反例支持把 2D 估计派生的度量关系作为可测试监督，而不是任意图像可靠尺度或机器人安全认证；明确必要日期后再决定是否入池。

## 定点版本差分与代表筛选

| 位次 | 核对原件及处置 |
| --- | --- |
| R729 Promptable Game Models | [v2](https://arxiv.org/html/2303.13472v2) 和 [v3](https://arxiv.org/html/2303.13472v3) 的文内版签分别匹配；解析正文段、表、图注合计 570 段均同。不是本日新 world model 机制。 |
| R749 Common Diffusion Noise Schedules | [v2 Appendix A](https://arxiv.org/html/2305.08891v2) 与 [v3 §6](https://arxiv.org/html/2305.08891v3) 对照：零终端 SNR、v 转 epsilon 后代旧公式可能除零、应使用适当反向更新均早已在原附录；只移动实现一段、修订行文并新增模型链接，不重复算方法修订。[模型元数据](https://huggingface.co/api/models/ByteDance/sd2.1-base-zsnr-laionaes5) `createdAt` / `lastModified` 01-18，仅证该记录存在，不报 01-23 权重首次发布。01-23 03:08:28Z 提交的 v4 不是原榜对应版本。 |
| R852 MathVista | 精确 v2/v3 看 §2 表 1、§3 表 2、附录，核心榜表选项/抽查数值相同；v3 新增 Appendix B 说明 85.6% 标注、来源异质，改变对“验证推理过程”的可解释边界，送独立核正在审阅表。 |
| R854 EMO | [v3](https://arxiv.org/html/2310.04691v3) / [v4](https://arxiv.org/html/2310.04691v4) 定点看式 11–13 与 §4.1 表 2，改为可行传输上界并增真实文本 PPL 反侧；见正文。现存 v5 提交 01-23 03:25:22Z，不是这次公告所给 v4。 |
| R846 Beyond Task Performance | [v1](https://arxiv.org/html/2310.00647v1) / [v2](https://arxiv.org/html/2310.00647v2) 定点比较表 1、图 2–3 及 Finding 1–3；不是简单换会议版式。加入 80B 评价和高分仍可能来自负样本偏差的对照；见正文。 |
| R956 Impact of Reasoning Step Length | [v2](https://arxiv.org/html/2401.04925v2) / [v3](https://arxiv.org/html/2401.04925v3) 同为 189 个解析段，唯一差异是摘要加代码链接，未变 CoT 证据、方法或限制。[项目仓](https://api.github.com/repos/MingyuJ666/The-Impact-of-Reasoning-Step-Length-on-Large-Language-Models)创建于 01-20 17:01:38Z，目标窗结束前最近提交为 01-20 23:21:07Z，公开 Releases 为空；不能从加链推出本窗新工件公开。 |
| R961 ToolGen | [v1](https://arxiv.org/html/2401.06391v1) / [v2](https://arxiv.org/html/2401.06391v2) 对照 §III、§IV、表 III、§VI：SuccRate 改叫 Static Validity Rate，依然是相同 Python lint 两类检查、同一数据及数字，v1 已有评估边界。约束选择描述更精确，无新的执行安全、语义正确证据。不算旧论文首发或重要修订。 |
| R982 Diffusion attribution | [v1](https://arxiv.org/html/2401.09031v1) / [v2](https://arxiv.org/html/2401.09031v2) 同为 176 个解析段，变化集中在引文与 ArtBench 数据描述格式，timestep 偏差和结果段未变，不重算首发。 |
| R986 InternEvo | [v2](https://arxiv.org/html/2401.09149v2) / [v3](https://arxiv.org/html/2401.09149v3) 同为 333 个解析段；定点看实验等 global 4M token/best micro-batch、MFU 与峰值图注，未找到影响结论的差分，变化为署名/题名大小写、引文/相关工作与字面修订，不重算首发。 |
| R1002 Motion-Zero | [v2](https://arxiv.org/html/2401.10150v2) / [v3](https://arxiv.org/html/2401.10150v3) 文内版签正确，正文段、表、图注 109 条全同，不重算生成机制。 |
| N49 FAIR | [v1 §4.2 / 表 5 / §5.3](https://arxiv.org/html/2401.11033v1)确实有偏差识别数据与模型实验，不能说只有综述。该试验改变语料、训练及功能测试，没隔离 FAIR 清单本身能提升哪一机制或异常恢复边界；清单工具、脱敏和访问治理未形成新增可迁移设计结论。v2 当天提交不是本榜公开。 |
| N56 / N79 / N111 / N324 / N560 / R957 | 分别为材料抽取、合约攻测、输入导致可用性风险、医院疾病传播、嵌入隐私、安全攻击；仅保留身份及必要防御判断。不处理攻击复现、绕过或生物传播细节。N111 有现象信号，研究仅用于提醒在合成负载下验证输出长度上限、队列预算和资源隔离，不以其签发安全/过载保证；其会议原页若符合同期触发只核日期和防御口径。其他安全/隐私信号留给非作者分层复查。 |
| N242 AttentionLego / N328 ReRAM | N242 §3–4 给 batch-one attention 模块设计和时序而非完整 LLM 性能评价；且公开单元没有证据改变全系统部署决策。N328 以特定 ReRAM 故障模型下的参数冗余代替额外阵列，核 §3–4 后入选，不把「zero space」读作零成本。 |
| N306 FraiLT / C574 Metacognition | FraiLT v1 §3–6 是递归共享层+迭代编码，在不同深度/参数 TinyStories 比 loss；参数对齐不等计算量对齐，对已有 weight tying 差额先保留小模型例，不把标题当新推理预算结论。C574 的现成反思动作模拟尚未建立比独立控制/监督更强的执行机制，保留为样本。 |
| N98 GAAM / N404 SC-Math6 | [GAAM](https://arxiv.org/html/2401.11143v1) §3–4 是有学习参数的特征重加权，并非「只换领域」；对模态各自模型的分类子任务与抽取器一起变化，未分辨近似概率密度解释或对基础模型 attention 的独立约束。[SC-Math6](https://arxiv.org/html/2401.11819v1)表 1–3 按预设解法的步数给题目分层并配合总体正确率，新增人口不足以把这类等级校准为模型真实计算深度；无新干预/反侧改变推理预算。本窗按近门槛排除留样。 |
| N272 Tempo | 受信 CPU 与不可信加速器分工改变训练时可外移的状态，所以不按「普通保密应用」排除；精确 v1 的侧信道排除、SGX simulation 与真实配置分账已写正文。 |

## 机构证据的复查口径

- GitHub 日期过滤一律 UTC `since=2024-01-22T16:00:00Z&until=2024-01-23T15:59:59Z` 查询默认分支；为空只代表该查询没有当窗提交。Qwen 的回顾正文指向[既有技术报告](https://arxiv.org/abs/2309.16609)，预训练/SFT/RLHF 和具名能力是技术方向，不足以分出该日新的模型实验口径。[Qwen 官方发布记录](https://github.com/QwenLM/Qwen/blob/main/README.md#news-and-updates)称 Qwen-Agent 于 2023-09-25 已公开；其仓同窗查询为空。AgentFabric 段只描述功能，没有独立当窗版本原件或足以改变工作流机制的证据。Exphormer 的[官方项目仓元数据](https://api.github.com/repos/hamed1375/Exphormer)创建于 2023-03-05，当窗主线查询为空；不把博客链接当新代码发布。OpenAI RSS 的原始相邻日为 01-25、01-16，保留一次完整窗切片，不再翻当前索引到 2024。
- Anthropic 的 01-23 News 回放解 gzip 后读到真正公告列表，首四卡 01-14、12-19、12-07、12-06；其 [01-19 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)缓存只作前界，不把清晨回放当结束当日全窗。Google Research 01-24 年表回放落在自然日窗后，但正文没有日级日期索引；DeepMind p6 与 p7 的当前请求实体 SHA 相同，01 月 News 列表按月归档，并非完整论文后界。
- Seed 论文 API 使用 `x-tt-locale: en-US`，`article_type=1, publish_year=2024, count=20`，token 0→20→40→空；另一默认请求只返回游标壳，不将空实体数作零命中。英文论文三页所见日期最早 01-18 Depth Anything、下一早 02-23 MegaScale；`article_type=2` 从 0→20→空，实体 2→0。五个没有返回的实体不会转换成假想候选，只保留为窗口档案不足。R749 的模型是单件附件线索，不填补研究目录缺失。
- 千帆只读明确标题为「2024年1月」段（页面另有 2025 同月同日），看 24→23→22 的行。01-23 的 SDK 行涉及对话和模型调优接入 ERNIE Speed，只证接口支持；缺少本窗训练/部署机制对照，不收为模型首发。MiniMax 截止页的总量/游标与 2024 年 1 月存在不连续，且旧产品回顾只有月级线索，不据此定单日。

## Books 预比对和协调请求

仅作者建议，未写 Books，也未获独立准入或写前许可。

- TetriInfer → [INFER-PD-DISAGGREGATION](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#和调度的关系)：共驻、分池与 KV 移交成本已覆盖，不能以历史先后重复写普通 PD。须联合 [调度的 Future-state Reservation](../../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation) 复核输出长度预测是否已有足够覆盖；仅可提「在 handoff 时以未来 KV 增长分散 decode 热点，不把预测当容量资格」窄差额。
- CaraServe → [INFER-SCHEDULING](../../../../../books/part-05-inference-system/56-inference-scheduling.md)；[TRAIN-LORA](../../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)已有低秩计算和 rank 语义，显存章有 offload，但不替代暂时执行冷 adapter 分支再切回 GPU 的请求策略。仅交 owner 定点写前：分支切换身份、CPU 激活往返、预测 rank 按实际 kernel 区分；不合并 Cached 调度和真实 CPU 两组结果。
- Hallucination 形式限制 → [WORLDVIEW-WHY-MODELS-LEARN](../../../../../books/part-01-worldview/04-why-models-learn.md)：现有 Ch4 区分表达、训练支持与识别/生成，不能把极限学会等同实测成功。新差额只在「函数/训练算法总可计算条件下，任意模型或可枚举族的反例目标是谁」；待核证明是否可与已有量词链合并，不能写成现实系统一概不能验真。
