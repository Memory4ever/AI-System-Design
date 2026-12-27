# 2025-07-29 Daily · 独立首批准入

复核者：Mencius（非日报作者）。仅 2025-07-28 BJT，对照本日 [CALIBRATION](CALIBRATION.md)。**四项按原提议准入，DINO-world 仅以新增动作适配与规划证据准入；Step-3 当前 arXiv 版为窗前同核心再发布，DUS Replacement 无实质增量，SWE-Lancer 为对窗前更新的后到说明。** 不代表整日来源覆盖、标准或深入审阅、Books 或 DAY 通过。

## 公告与范围

独立重解析 `/tmp/ai-sd-20250729-cs.html` 对应的 [官方 CS 回放](https://web.archive.org/web/20250728120228id_/https://arxiv.org/list/cs/new)：2,036,089 字节，SHA-256 `b3dc51bbd4acf99876ca34c58dd5515a5c0aa0dee185e99f6f7c2aab161778c7`，页头 Monday, 28 July 2025，384 New、44 Cross、244 Replacement，共 672 个不同 ID，末号 `2507.17971`。依 [2025 年 arXiv 日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)，正常周日 20:00 EDT 批次落在周一 08:00 BJT；实际回放是具名公告正控，不以快照时间或提交日当公开日。本轮回读 6 个 New 提名、1 个 Replacement 及 2 个代表排除的完整题摘，并轻核原 arXiv 家族身份、版本及明示警示；GEPA 的当前 v2 不替换本窗 v1。仅核与选择有关的版本差额，不把宽日榜当审阅队列，不用 Catchup、不接触停查源或另日候选池。

| 本日公告与原件 | 独立准入边界 |
| --- | --- |
| New #43 [PPipe v1](https://arxiv.org/abs/2507.18748v1) | **通过，按 6 的标准域。** 异构设备并非全模型同慢，层段可选到较便宜设备池，控制面的 MILP 与数据面的预留/自适应批处理应分别归因。18 个 CNN 的作者 serving 结果足以提出选型差额，不证 decoder-only、实际尾延迟或全费优势。 |
| New #238 [MixA-Q v1](https://arxiv.org/abs/2507.19131v1) | **通过，按 6 的标准域。** 将窗的重要性用作不同 activation 位宽、而非一律跳过；Swin 双支路有独立调度与重排费用。PTQ 计算倍率、QAT 及带额外剪枝的代价不能横拼或当 kernel 计时。[CVF 正式条目](https://openaccess.thecvf.com/content/ICCV2025/html/Wang_MixA-Q_Revisiting_Activation_Sparsity_for_Vision_Transformers_from_a_Mixed-Precision_ICCV_2025_paper.html) 是同家族 October 2025，v1 的录用说明不证明早公开正文。 |
| New #326 [Smooth Reading v1](https://arxiv.org/abs/2507.19353v1) | **通过，按 6 的标准域。** 把固定状态的长输入改成分块读与迭代摘要，主动选择需保的信息；LongBench 的 SWA-3B-4k 局部对照与 64K 作者计时值得核，不能归因只剩分块或外推所有 recurrent LLM。后续须保训练差异、摘要损失、额外调用与硬件配置。 |
| New #365 [Step-3 v1](https://arxiv.org/abs/2507.19427v1) | **技术强，但本窗不重收同核心正文。** MFA 改 KV/算术强度、AFD 改跨池通信；4K、Hopper、FP8、无 MTP、50 ms TPOT 项只是较可比台架，不能与理论长上下文节约合并。窗前原件及直接版本差额见下；不因后来的制品再收整篇。 |
| New #371 [GEPA v1](https://arxiv.org/abs/2507.19457v1) | **通过，按拟议 7 仅深入比较适配接口。** 反思运行轨迹、更新可读 prompt 并用分项 Pareto 保留候选，相对权重 RL 是不同适配设计；v1 是四个任务的摘要结果，当前页六任务/不同平均不能倒灌。等 rollout 不等反思调用、语言模型 token 或总费用；与 GRPO 和 MIPROv2 的比较各自保条件，不推普遍替代 RL 或实证攻击用途。 |
| New #376 [DINO-world v1](https://arxiv.org/abs/2507.19468v1) | **只以动作增量通过，按 6 的标准域。** [作者项目页](https://baldassarrefe.github.io/publication/dino-world-2025/) 明说 [ICML 07-19 workshop](https://physical-world-modeling.github.io/) 早稿没有 action-conditioned fine-tuning 或 planning tasks；会方具名列 *Eyes of the DINO*，同家族不把潜空间预测再次认作本日新意。新增是把视频训练学到的特征动力学在有限动作数据上适配，并在同一特征空间比较候选轨迹；不以预测或模拟成功推真实闭环控制、安全或跨环境泛化。未遍历会议、未取评审全文。 |

## 去重、修订和代表排除

- **Step-3 的 arXiv 事件明确落窗。** 同意交接中的 07-28 公告结论；不需要载入 07-27 的候选池。当前同日回放直接命中 New #365 的 v1，官方 [v1 提交](https://arxiv.org/abs/2507.19427v1) `2025-07-25T16:53:13Z` 按日程最早在 `2025-07-28T00:00:00Z` 公告。[同 DOI 的 DataCite 原记录](https://api.datacite.org/dois/10.48550/arxiv.2507.19427) 为 `arxiv.content/findable`，`registered=2025-07-28T01:34:42.000Z`；联合界都在 07-28 BJT，两端不是实测公开时分。
- **Step-3 的技术正文窗前已有同核心。** 不能仅因同题产品发布判重复。另有 [官方 PR #1](https://github.com/stepfun-ai/Step3/pull/1) 主分支合入记录 `2025-07-25T07:49:35Z` 及窗前 [07-27 外部公开 issue #2](https://github.com/stepfun-ai/Step3/issues/2)，说明不是只看到后来补录的产品文。PR 固定提交里的 [Step3-Tech-Report.pdf](https://raw.githubusercontent.com/stepfun-ai/Step3/88fc52d9b08207b4ba7623432915d29d18086ebc/Step3-Tech-Report.pdf) 与 07-25 后一次命名的 [Step3-Sys-Tech-Report.pdf](https://raw.githubusercontent.com/stepfun-ai/Step3/c0954d225e6f01c5eb9dbf4b3531010a54beea13/Step3-Sys-Tech-Report.pdf) 字节一致（SHA-256 `522b91ab365c633a18fb5038bf0fea71bfcb5703576cf1c0db132f34fa3ff270`）。对照 [arXiv v1 PDF](https://arxiv.org/pdf/2507.19427v1)，去掉 arXiv 标识后，贡献者附录之前的提取文本完全一致；MFA、AFD 与 4,039 对 2,324 的实验条件均已显式披露。所见差异只在贡献者列表；故记本窗 arXiv 再公开、不重收技术候选，不将合入时间写成全球首发秒。HF 07-28 `6f57bfd...` 初始树只有 README/属性文件，并非已发布权重；07-31 才见权重上传，按独立制品事件处理。
- **DUS #576，Replacement v3 无可单列的技术差分。** 回放直接指向 v3。[v2](https://arxiv.org/pdf/2506.19037v2) 与 [v3](https://arxiv.org/pdf/2506.19037v3) PDF 哈希不同；新增文字是 EB-Sampler、KV 缓存内存/辅助模型等相关工作限定，另有引用及分页/排版调整，没有对这些替代方案新增受控比较。DUS 机制、Markov 条件与既有表值不变：BBH LLaDA–Base、B=32 的 Conf. 35.93 / DUS 40.56、GSM8K 第三表 Instruct B=32 的 DUS 66.67、附录同 NFE 表 Base B=32 的 32.33 均对上。只记相关工作差分，不从未变表格再推新速度/质量结论、不重复评分、不用 v4 补证。
- **SWE-Lancer：本窗公告，不另计工程增量。** [07-28 官方页尾](https://openai.com/index/introducing-o3-and-o4-mini/) 与 [System Card](https://openai.com/index/openai-o3-and-o4-mini-system-card/) 均把离线执行及修正 dollars earned 的变更指向 07-17 已发布更新；[官方 PR #43](https://github.com/openai/frontier-evals/pull/43) 于 `2025-07-17T22:10:40Z` 合入并注明公共发布库（BJT 07-18，仍早于本窗）。只保执行连网与评测修复的有界含义，未见 07-28 独立新数据、结果或新增评测协议；不当新模型、不取任务或操作内容。
- **代表排除维持。** New #165 [MedIQA v1](https://arxiv.org/abs/2507.19004v1) 的切片筛选、跨模态医像质量标注和提示设计均有实际差额，但证据只在专用质量评价，不外推普适表征、训练/服务或临床。New #235 [TopGeoFormer v1](https://arxiv.org/abs/2507.19121v1) 原为题名误检，现已读全摘要：采样与恢复共享拓扑/几何表征并改变点云损失，比较仍是专用几何恢复，不见独立基础模型或系统取舍；不是因点云题名一概关掉。以上两项不补不改变处置的精确公开时分。

停止于本日首批与上述具名反侧；不据本回执推定后批、14 日频、其他触发或整日通过。未改日报、Books、索引或 State。

## 五项实际 §4 · 独立 Evidence

Mencius（非日报作者）。仅核 2025-07-29 Daily 的 07-28 BJT 五项，读回实际 §3/§4 和各 exact v1 必要方法、评价及反侧；日期和去重复用上节。PPipe、MixA-Q 和 GEPA 的现稿窄主张可过，以下补强证据；Smooth Reading 的状态交接、DINO-world 的训练/表号表述须修。DINO-world 只核动作增量，不复用早稿的预训贡献。无代码复现或额外来源扫描。

| 原件 | Evidence 结论与可采用范围 |
| --- | --- |
| New #43 [PPipe v1](https://arxiv.org/html/2507.18748v1) | **通过，建议精确区分统一批与动态成批。** §§5.2–5.4/Fig. 5：控制面按连续层段、GPU/MPS 份额和分段 profile 求池及同一条流水线的统一批上限；运行时探测路径，按最老请求期限收缩到同一路径可行批，发出前预留各阶段 GPU 及发送端上行、接收端下行的重叠时间，再用实际报告回填；不是各池各自拆合。§§7.1/7.4、Fig. 10 的 0.92 对 0.71 是 HC2-L（25 L4 + 75 T4）Poisson 仿真在 99% 达标下、用 PPipe MILP 的预测吞吐归一化的平均负载，丢弃计未达标。§7.3 的四个 16 卡台架每次只跑一种 CNN，PPipe/NP/DART-r 共用预留数据面，不能拿来证明该消融；§7.5 才是 HC3-S 的 FCN 具例。profile、MPS 干扰、批等待和边界激活传输都计费，原型跨段 FP16 不等端到端同精度、持久 KV、真实尾延迟或生产硬期限。 |
| New #371 [GEPA v1](https://arxiv.org/html/2507.19457v1) | **通过，补 Alg. 1/2 的准确含义和 §5/Table 2。** 冻结权重，反馈小批上的可读执行/评价信息只用来写模块 prompt；小批改善才全量打选择集。Alg. 2 先取各选择实例的并列最高者的并集，去掉支配关系淘汰者，按仍赢的实例数加权抽下一个父候选。不是整个向量非支配集、按任务类别做多指标前沿或线上按样本路由；最终仍返回选择集均分冠军，并另报留出测试。Table 2 实列 Qwen3-8B：逐实例父选择 61.28 对 SelectBestCandidate 54.89（+6.39 分），是可归给本设计的作者消融，比跨 GRPO 的对照直接，不当多种子保证。Table 1 同底座 GEPA 61.28 对 LoRA GRPO 51.14，Merge 使 IFBench 38.61→28.23；勿借 GPT-4.1 mini 的 Merge 正侧。§4.3 MIPROv2 仅逐 benchmark 对齐 rollout 上限，实用差距不超过 10.15%；GRPO 24,000 个训练 rollout 另有验证/训练硬件，GEPA 有大批选择集调用、反思 token、测试与部署成本。保四个任务，不取后到版本、推断 RL 普遍较差或纳入别的应用。 |
| New #376 [DINO-world v1 动作增量](https://arxiv.org/html/2507.19468v1#S3.SS3) | **待澄清实际 §4 的训练范围与表号。** §§3.3/4.3、Appendix D：动作模块以归一化的 query 和动作作为输入，训练的是加在 query 上的 residual，可从恒等行为开始；Action-only 冻结全部已预训参数，Fine-tuned 更新整个 predictor，Scratch 是新初始化整套 **predictor**，不是从头训练 DINOv2 感知 encoder。每环境离线轨迹随机 90/10、25 epochs、512 个评价 episode。Table 4 的 Scratch / Action-only / Fine-tuned：PushT 46.9 / 49.4 / 59.4，Wall 87.1 / 91.1 / 93.8，PointMaze 59.4 / 61.6 / 68.7。冻结分支有有限增益但均落后全 predictor 微调，未给足够不确定性或相同训练总费来判普遍优越。D.3 **Table 8**（非 Table 4）用同一 latent 域的终点距离选轨迹；300 候选并行×30 轮，每候选 25 个动作对应 5 个预测步，始末采自留出里可达的配对；执行整段 25 步不重规划。5 步不是总搜索调用或墙钟，也没有物理部署/安全结论。 |
| New #238 [MixA-Q v1](https://arxiv.org/html/2507.19131v1) | **通过。** §§3.1–3.4：按 stage 计算窗重要度，两位宽 gather → MHA/FFN → scatter；原配方共享权重，LN 与量化状态另分，§4.3 PTQ 的 bias 也分开。Table 1 的 1.35× = 11.05/8.21 T BOPs，以 W4A4 OFQ 43.1 mAP 为参照，低位窗模型 42.3；不是无损秒数，也非 Fig. 7(b) 的 RepQ W4A8→4-bit 低窗/两份随机校准正侧。Table 4 在名义 1.4×，窗排序反向时 MixA-Q 28.8、剪窗 24.0，但正常 COCO 剪窗 42.4 > 41.5，天气组统一 OFQ 34.2 高于二者；§4.4 升精度实验是同或约 −0.1，非普适禁止。真实 layout、分支/小批 kernel、搬运和所有回归另计；仅保错选时“低位重算而非跳过”的有限反侧。 |
| New #326 [Smooth Reading v1](https://arxiv.org/html/2507.19353v1) | **待修实际 §4 的状态交接。** §3.1 Eq. 1/2、Fig. 2：SR 每块生成查询相关线索与控制标记，文本生成进入仍延续的隐藏状态；下一块不把上一段显式摘要重新作为文本输入。UR 才清隐状态、重新输入文本摘要。48,856 个监督样本和书写/早停联合日程不是透明外挂；§4.1 用同语料上下文/答案做不同训练格式，不能将模型、状态和训练归因都压成摘要。§4.3/Table 3 32K 训练，RWKV-3B-SR 的 NIAH 64K 75.2、256K 1.94。Fig. 4(b) 的 64K 计时仅 NIAH 的 SWA-3B-4k-SR 对 Qwen2.5-3B-OS，早停与读全分列；相近的早停 NIAH 准确率（附录 A.4/Table 7）不保障需要后文反证的任务。§4.4 无等优化 RWKV-7 推理引擎，另计摘要 decode、训练及错停；不认证通用速度。 |

## 具体 Books 处置建议

| 材料、唯一 owner | 实际覆盖与拟保留差额 |
| --- | --- |
| PPipe：Ch56 `INFER-SCHEDULING`，**建议窄整合** | [异质 DAG 的控制链](../../../../../books/part-05-inference-system/56-inference-scheduling.md#异质-dag-需要-readinessresidency-与-deadline-共享一条控制链)已经有 readiness、deadline、memory lease、背压；同章 Chain Capacity 已有静态连续块与 KV 预留。缺口是**在批发出前，跨候选设备路径预约两端同时可用的链路区间和后级计算**，以同一池/仅改调度的反侧说明为何各池只按局部 deadline 不够。建议在异质 DAG 首段及框图之后、预测性发射之前补受限例；不借 CNN 改写 Ch55 P/D、持久 KV 或 SLO 保证。 |
| GEPA：Ch80 `AGENT-REFLECTION`，**建议窄整合** | [从修改当前答案到修改参数与程序](../../../../../books/part-07-agent/80-reflection.md#从修改当前答案到修改参数与程序)有反思到参数/harness 的变更门，§Feedback 已分评价与修订，不必再讲一遍。新增的长期选择是**只更新模块 prompt 时，逐实例赢面保留下一轮父候选，而不是把验收均分冠军当唯一可探索者**。适合跨任务更新段后、转入 LoRA 路径前；守反馈/选择/测试三层及同一 evaluator 的过拟合，计验证总量和反思调用。结果候选仍可回滚 LLM 任务提示，不改执行权限；不写整套 Merge、GRPO 替换或跨底座排名。 |
| DINO-world：Ch25 `MULTIMODAL-WORLD-MODELS`，**建议窄整合，先修上表** | [Action-conditioned transition](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-transition)已有 V-JEPA 2 视频预训/动作监督分离及潜空间规划。这里只补**冻结到哪一层**的差额：不只冻 encoder，也可保整个视频 predictor，单练动作条件的 residual，但这档有质量上限，应并列 Scratch / Action-only / Fine-tuned。建议紧邻 V-JEPA 2 段、进入 Latent dynamics 前；三仿真、可达初目标、开环、不采早稿贡献。Ch26 Action Chunk 已管观测新鲜度、中断与执行权；本项不给新闭环证据，不重写 Ch26。 |
| MixA-Q：Ch49 `INFER-TENSORRT-LLM`，**仅报告** | 现有正文“稀疏也可以表示精度分配”已经把低重要坐标降位而不置零、mask、布局、scale 和两路消费者分开。视觉窗的错选对照是有限补充，不给通用分配规则或实测执行边界；不另起新段。若有匹配精度/质量、计入 gather/scatter 和各分支真实 kernel 的可比目标设备数据，可重开。 |
| Smooth Reading：Ch22 `MODEL-LONG-CONTEXT`，**现稿修正后可窄整合** | [将原文改为压缩表示](../../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)已有显式 summary handoff；[将历史压入状态](../../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)已有隐状态读写，混合一节也已有 learned gist。这里仅补“显式生成线索以改变隐状态的写入，再让控制标记决定后文是否消费”与“清状态、重喂文本”不是同一条路。可接在 summary handoff 的边界说明旁作对照，不复制架构/吞吐段；要检查遗漏后置证据时保完整读取或回读，不能把早停作为正确性门。 |

以上是现有正文与证据的处置意见，不是拟文 PRE、写后 POST、覆盖或 DAY 通过。只写本回执；无 Catchup 或混元请求，未改日报书稿。

## 两处实际 §4 · 定点复验

Mencius（非日报作者），只复 07-29 Daily 的实际更正，主窗仍为 07-28 BJT。

- **Smooth Reading：通过。** 读回[实际 §4](../../29/README.md#smooth-reading)，与 [exact v1 §3.1/Fig. 2/Eqs. 1–2](https://arxiv.org/html/2507.19353v1#S3.SS1) 相符：生成摘要/继续标记后，下一块承接已更新的隐藏状态；重喂文本摘要并重置隐藏状态的是 Unsmooth Reading。48,856 项监督、Fig. 4 的 SWA/NIAH 计时与 Table 3 的 RWKV 长输入反侧仍分开，没有变成相同预算或线上早停保证。旧状态交接问题关闭。
- **DINO-world 动作增量：通过。** 读回[实际 §4](../../29/README.md#dino-world-动作适配增量)，与 [exact v1 §4.3/Table 4、附录 D.2–D.3](https://arxiv.org/html/2507.19468v1#S4.SS3) 相符。三组沿同一冻结 DINOv2 编码器；Scratch 新训整个 predictor，Action-only 只训动作块，Fine-tuned 更新预训练 predictor。PushT 512 episodes 的 46.9/49.4/59.4 来自 Table 4；5 个预测步属于一条 25 步候选，不是搜索全费，300×30 属 Table 8。起止来自可达留出样本，选中序列执行全 25 个动作，不宣称重新观察/规划或真机。两处旧问题关闭，不重收早稿预训练。

## 补检 · 已定位发布与本日余项

本次只定位漏项及边界，未替作者增候选、定 Books、关整日来源。时窗 2025-07-28 BJT；未重复 Step-3/DUS/SWE-Lancer 首公开判断。

| 原始流与结果 | 下一步最小范围 |
| --- | --- |
| **SRC-ZAI 具名漏项：GLM-4.5 / Air。** [作者 07-28 技术发布](https://z.ai/blog/glm-4.5)披露两款 hybrid reasoning MoE（355B/32B、106B/12B），以及公开权重与服务入口。实读[大款当窗固定 card](https://huggingface.co/zai-org/GLM-4.5/blob/9cfe10c892f5772a937adb8176ce0f7f6900a0dd/README.md)，明确技术报告随后发布，并非今天能从当前卡倒填；[大款提交史](https://huggingface.co/api/models/zai-org/GLM-4.5/commits/main)的 9cfe10c 是 13:23:20Z，[Air 提交史](https://huggingface.co/api/models/zai-org/GLM-4.5-Air/commits/main)的 e7fdb9e 是 13:24:37Z，均在窗内。07-20 初始提交与 07-28 权重上传/发布分开，时间戳不作开服时分。 | 优先校准 07-28 发布家族；两规格、公开制品和模式/工具解析是可验合同，不能把已有 hybrid 机制的存在当首次创立。区分当日已披露内容、后到报告、平台开通三个事实；不取营销分数或后到完整配方。SRC-ZAI 仍需 Research 列表的 2025 日期切片，发布页单次未命中日期不关母源。 |
| **表外具名漏项：Wan2.2。** [Wan 作者仓 News](https://github.com/Wan-Video/Wan2.2#-latest-news)明示 07-28 推理代码与权重。实读 [T2V-A14B 固定卡 f419fd7](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B/blob/f419fd76e8ee9b885a39f2ad06423ce3d74fe714/README.md)和 [TI2V-5B 固定卡 3fc9e2b](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/3fc9e2b1ab7fcba4ea889215bbbc5261433671a0/README.md)：A14B 两个去噪阶段专家；5B 是另一个密集分支、VAE 时空压缩，不能拼成一个模型。固定卡提交分别为 12:51:53Z / 12:49:15Z；[T2V](https://huggingface.co/api/models/Wan-AI/Wan2.2-T2V-A14B/commits/main)和 [TI2V](https://huggingface.co/api/models/Wan-AI/Wan2.2-TI2V-5B/commits/main)有更早的 upload，不能由现在可见的提交反推当时公开。 | 作为表外 Wan-Video 发布查，不算 SRC-QWEN 已覆盖。最小核相对 Wan2.1 的两专家切换与权重实际驻留/换入（不能用 active 参数推显存或速度），并分开 5B 的 VAE 压缩与 patchify 比例；卡的 SNR 阈值措辞不足以给精确实现值，需拟采用时核当窗配置。只认本窗正式发布，保留更早可访问证据若发现则定点区分；后到 S2V/Animate 不混入。 |
| **其余 12 个非停查来源里的边界。** 固定 14 行里混元禁查不动；arXiv 另见下段；其余 12 个机构入口继续按合同。已对[Qwen3 News](https://github.com/QwenLM/Qwen3#news)作具名近邻正控：07-25 是大款 Thinking，30B 的 Instruct/Thinking 在 07-30/31，非本窗；这只关闭具名线索，不关闭 Qwen Blog/其它制品，也不覆盖 Wan。OpenAI 的[独立 SWE-Lancer 页](https://openai.com/index/swe-lancer/)同样明说是 07-17 更新的 07-28 公告，复用旧判；定点域查询未恢复其他机构母目录，不能报无项。 | OpenAI/Anthropic 核历史研究流与技术发布，Google 要 DeepMind Research 和 Google Research Pubs 两条，Meta 要 FAIR 目录日期切片而非 DINO 作者关系。Qwen 查 Blog+具名制品；DeepSeek 分官方研究与 API 日志；Moonshot 分 Kimi Blog 与作者制品；Z.ai 分 Research 与发布说明；Seed 用官方 `locale=en` 的 2025 论文/博客两种分页，校对正文日期而非把日期级 epoch 当 UTC 秒；ERNIE 查技术博客加具名仓，MiMo 查 Paper/Blog 加具名仓，MiniMax 分中英研究/博客与实际触发的 Agent 技术流。每个正常入口记实际过滤、页号及越界日期；失败只记具体停点。会议/框架仅限实际触发，不能因上述几条命中开启全历史扫描。 |

**arXiv 余项有界复查。** 本轮重用固定 CS 回放（仍是 672 个不同 ID），按合同 12 类筛标题，三条互相重叠的入口分别是系统/内存/互连/稀疏（20）、训练/反馈/蒸馏（39）、推理/工具/评测/多模态（85）。计数只是题名线索，不是已核题摘数量、候选或全类工作量。以下为实际取过完整公告题摘的样本，范围补检优先如下：

- **系统/资源**：New #108 [RailX](https://arxiv.org/abs/2507.18889v1) 的节点内直连与节点间光路环重组是明确训练系统遗漏，先查模拟/实机、重配和链路/成本模型，不接收规模口号。[作者实验室条目](https://spcl.inf.ethz.ch/Publications/index.php?pub=578)只标月份、同 v1，不是窗前正文日期；不借正式后到稿。New #36 [cuThermo](https://arxiv.org/abs/2507.18729v1) 有运行时 warp/sector 数据共享计数，先核实际测量归因和计数采样成本；#127 [GPUnion](https://arxiv.org/abs/2507.18928v1) 只在确能区分所有者退出、checkpoint 和可恢复迁移时推进。#255 为同一 ViT 的 attention 离散度选择，暂留窄对照，不能因与 MixA-Q 同属窗筛选就算重复，也不直接推 kernel。#362 TokenSmith 题摘仅支持已知数据检查/编辑/导入的整合，未见新的数据身份、训练一致性或影响归因，代表暂不收。
- **训练/评价**：New #64 [DxHF](https://arxiv.org/abs/2507.18802v1) 的人类整段偏好改为可比 claims，原摘要同时有准确率和延时反侧，先核标签真值与人口；#66 [Squisher](https://arxiv.org/abs/2507.18807v1) 复用训练时梯度二阶累积近似 Fisher 对角，核经验梯度所用人口、时点和真实似然定义不等。#222 [UtilityQwen](https://arxiv.org/abs/2507.19102v1) 看选证与排序分界及同预算；Cross #405 [FD-Bench](https://arxiv.org/abs/2507.19040v1) 看打断场景/延时评价、三系统同协议和合成输入限制，不把 Cross 再算一个。New #382 [MMBench-GUI](https://arxiv.org/abs/2507.19478v1) 只核成功与成本、grounding 与在线评分分开，不取自动化实操。#275 只留评测偏差的非操作性对照，有无真正隔离记忆和域移再定；#327 EffiComm 是车间感知特征传输，不作为语言 Agent 协作证据。#277/#352 只据题名隔离攻击/安全操作层，未取正文、复现或对覆盖签零。
- **Replacement**：#545 [RADLADS v3](https://arxiv.org/abs/2505.03005v3)、#525 [MRP v2](https://arxiv.org/abs/2503.18377v2) 的直播元数据没有具体技术变化说明，优先只核精确版与前版的转换成本/层分配结论，不升全版本。#499 [Distillation Scaling Laws v2](https://arxiv.org/abs/2502.08606v2) 的 Comments 明说 ICML 接收版，接收/篇幅不够；只有 teacher 已有/需重训的成本边界或关键统计证据实变才进入。#497 [PIPA v2](https://arxiv.org/abs/2502.05773v2) 官方 abs 本端 cache miss，榜内完整题摘可定位，先保待核、不连续重试。#570 只定位参考集合改变指标排序的具体 v2 差额；不按宽榜 244 条全量比版本。

实际停止于两处复验、两条具名发布、同窗题名补检和列明的完整题摘/具名版指针。未扩查安全操作、停查源、Catchup 或其它日期；只写本回执，不代作者更新 README、候选、Books 或 DAY。

## 后批独立准入 · 两条发布与五条论文

Mencius（非日报作者），仅 2025-07-28 BJT。**两条机构发布、四条论文窄准入；Squisher 的技术贡献成立，本窗不把已披露的同核心重收。** 重解析同一 [官方 CS 回放](https://web.archive.org/web/20250728120228id_/https://arxiv.org/list/cs/new)，缓存 SHA-256 与前节一致；独立读五条完整题摘与精确 v1 身份，再定点读足以改变准入的比较或披露。分数只标后续审阅要求，不签完整 Evidence、Books、母源覆盖或 DAY。

### 两条当日正式发布

| 家族 | 只可按当日定版采用的增量 |
| --- | --- |
| **GLM-4.5 / Air · SRC-ZAI · 2+2+1=5** | [07-28 作者公告](https://z.ai/blog/glm-4.5)与此前已核提交时标见上；本轮实读 [GLM 固定卡 `9cfe10c`](https://huggingface.co/zai-org/GLM-4.5/blob/9cfe10c892f5772a937adb8176ce0f7f6900a0dd/README.md) 和 [Air 固定卡 `e7fdb9e`](https://huggingface.co/zai-org/GLM-4.5-Air/raw/e7fdb9e0a52d2e0aefea94f5867c924a32a78d17/README.md)，Air 提交 API 复核 13:24:37Z。两种总/活跃参数档（355B/32B、106B/12B）都提供同制品双模式；固定卡公告 base、hybrid、hybrid FP8 制品和服务入口。实读两档固定 [GLM 模板](https://huggingface.co/zai-org/GLM-4.5/raw/9cfe10c892f5772a937adb8176ce0f7f6900a0dd/chat_template.jinja) / [Air 模板](https://huggingface.co/zai-org/GLM-4.5-Air/raw/e7fdb9e0a52d2e0aefea94f5867c924a32a78d17/chat_template.jinja)：明确 `enable_thinking=false` 时给用户内容补 `/nothink`（已有尾缀不重复），生成提示的 assistant 头后写空 `<think></think>`；有工具 schema 与 reasoning 字段的渲染边界。可取是同一请求模式合同跨两个型号发布，暂路由 Ch42 `INFER-REQUEST-LIFECYCLE`，不称 hybrid 首创、工具执行成功或任意后端等价；卡指向可变化的框架路径，不算固定的 parser 版本或开服证据。卡同时预告技术报告后到，不倒填配方、归因、生产成本或榜分。 |
| **Wan2.2 · 表外 Wan-Video · 2+2+2=6** | [作者 News](https://github.com/Wan-Video/Wan2.2#-latest-news)明确 07-28 发权重与推理代码，原卡同日刊载。对照 [Wan2.1 原技术报告](https://arxiv.org/html/2503.20314v1)的单 DiT 流程及 Wan-VAE `4×8×8` latent 压缩，实读 [T2V-A14B 固定卡/树](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B/tree/f419fd76e8ee9b885a39f2ad06423ce3d74fe714) 的当日定版构成：按去噪阶段用高噪和低噪两个专家，约 27B 总／约 14B 每步活跃，不是语言 MoE 每 token 路由；树确列 `high_noise_model`、`low_noise_model` 与 `Wan2.1_VAE.pth`。独立的 [TI2V-5B 固定卡/树](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/tree/3fc9e2b1ab7fcba4ea889215bbbc5261433671a0) 是单独的密集分支，含 `Wan2.2_VAE.pth`；卡写 VAE 压缩 `4×16×16`，再 patchify 才是 `4×32×32`。Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` 暂取分阶段参数与表征/计算预算的两种不同选择，不能把 5B VAE 赋给 A14B。固定代码限窗 API 403 停止；未验证阈值、换入/峰值驻留或实际墙钟，不由每步 active 参数推出显存或延时。更早上传时分不等公开，后到 S2V/Animate 不倒填。 |

### 五条论文逐项

| 公告与精确版 | 准入边界 |
| --- | --- |
| New #108 [RailX v1](https://arxiv.org/html/2507.18889v1) | **入 2+2+2=6。** 节点内直连、节点间用光路开关，在同一物理组织中重组合适环与 all-to-all；不是给每个 workload 固定一张胖树/环。§6.1 小规模实机验证的是解析流量模型；目标规模通信走简化协议的模拟器，§6.2 成本依赖端口与部件价假设，不是 100K 实装。后续按 collective 类型、消息尺寸、拓扑切换及故障代价对比，暂路由 Ch36 `TRAIN-DISTRIBUTED-TRAINING`。作者月粒度条目不作早公开。 |
| New #36 [cuThermo v1](https://arxiv.org/html/2507.18729v1) | **入 2+1+2=5。** 只看聚合带宽无法定位一个词/sector 是否被哪些不同 warp 访问；二进制运行时抽样热图提供可用于布局/访问重排的证据，不是新的 cache 机制。正文单个抽样 block（每次 kernel launch）及 Table II GEMM `9.86×` 分析开销反驳普适低负担；区分共享计数、缓存流量、分块代表性与后续优化实际速度。暂路由 Ch54 `INFER-GPU-MEMORY` 的定位方法。 |
| New #64 [DxHF v1](https://arxiv.org/html/2507.18802v1) | **入 2+1+2=5。** 将整段主观比较改为有 relevance 和相似 claim 连线的界面，增量是人类反馈采集可减少长文对比遗漏，同时增加工作时间。v1 160 人试验的参照是 HH-RLHF 多数人偏好，非 claim 事实真值或下游对齐；正文约 `+18s` 是实际反侧。标准域核拆分错误、人口与基线，以及准确率改善的原始分母/单位。暂路由 Ch31 `TRAIN-RLHF` 的标注接口。 |
| New #66 [Squisher v1](https://arxiv.org/html/2507.18807v1) | **技术门成立，同核心本窗不重收、不重复评分。** 复用训练产生的 Adam 之类平方梯度累积近似 Fisher 对角，需区分真 Fisher 的模型分布及训练目标/批内平均/时间加权，不能称定义等价或零继承代价。[Vector 07-10 具名公开正文](https://vectorinstitute.ai/vector-researchers-tackle-real-world-ai-challenges-at-icml-2025/)已明确写出同核心近似与五类应用概况，并指向同名 ICML spotlight；[PMLR 同题精确条目及摘要](https://proceedings.mlr.press/v267/li25j.html)进一步核身份。OpenReview 正常页面验证、API 403，未确认完整 PDF 的最早可读时间；既不把会议日当首发日，也不把 arXiv New 作方法首次披露。只有找到不可从窗前说明取得且改变取舍的具体消融/评价差额再开。 |
| Cross #405 [FD-Bench v1](https://arxiv.org/html/2507.19040v1) | **入 2+1+2=5，一家族一次。** 轮流说话的评测遗漏打断与恢复；同一试验架区分打断成功/时延、整体回复时延、回复质量和噪声切片。v1 §3.2 有 Moshi 停止/打断延迟和 Freeze-omni 整体回复更快的具名反侧；只报告合成语音流，Table 3 接收分块依模型配置，VAD/ASR 与评分模型会影响端点和分母。不同系统不等同所有实现设置配平；不把人工对话或真实部署外推，不倒填后到 demo/data/code。[ISCA 正式条目](https://www.isca-archive.org/interspeech_2025/peng25b_interspeech.html)同一家族，录用说明不证明窗前可得正文。暂路由 Ch66 `PLATFORM-EVALUATION-SYSTEM`。 |

停止于七个具名对象；此轮未改任何候选日期，未触碰混元、Catchup、风险操作或其它日期，也未写日报、Books 或 State。

## 六项实际 §4 · 独立 Evidence

Mencius（非日报作者）。只复核 [07-29 日报新六项](../../29/README.md#4-证据与知识整合)，窗口 07-28 BJT；沿用上一节已核的当日固定发行、原榜及版本。实读必要节表和下列反侧，不发起实现、全版本或实验复现。

- **GLM-4.5/Air：通过，Ch42 已有覆盖。** 两个固定卡/模板支持 355B 总／32B active 与 106B 总／12B active、base/hybrid/FP8 按 SKU 分账。明确关闭时用户消息未以 `/nothink` 结尾才注入该尾缀，生成提示渲染空推理结构；这只是模板行为。实际 [Ch42 资产到执行身份](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#L57)已有 model revision、模板/tokenizer、dtype/runtime 和静态身份与动态状态分离；[API 到 streaming](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#L117)的相邻段把 schema/输入规范化和后续生成、流式交付分开。两档只是该合同的版本例证；不加 parser 兼容、实际工具执行、后到配方或能力归因，不另写书。
- **Wan2.2：通过发行/结构证据。** 两个固定卡、树、Wan2.1 v1 §4 保留两条不同改动：A14B 的同一轨迹按噪声时段选高/低噪专家，预期活动容量与总权重不等；TI2V-5B 的密集分支另改 VAE/patchify，不属 A14B。A14B 当日卡有 Wan2.1 单模型、两种只替换一个专家、双替换四条 validation-loss 曲线；组合最低仅支持作者所测验证代理，不单证匹配训练预算的专家切换因果、分布距离、观感或部署成本。阈值与权重驻留未核，不重试限窗 403。
- **RailX：通过，仅报告。** [v1 §§6.1/6.4 与 Fig. 15](https://arxiv.org/html/2507.18889v1#S6)：Nsight 小规模轨迹只校验分析模型；通信评估是合成流量和简化协议模拟。外部 100 GB/s、内部 400 GB/s 是一般端口设定；1D ring 在 2D mesh 的内部等效为 200 GB/s，外部带宽也按正文说明加倍给 1D ring。层级算法在小消息较有优势，大消息接近带宽最优后差距缩小；成本模型的端口价与故障、重配不是实测集群结论。可保持现有窄文，引用带宽时带上 1D 条件即可，不推 100K 实装。
- **cuThermo：通过，仅报告。** [v1 §§III–V/Table II](https://arxiv.org/html/2507.18729v1)：单 block／每次 kernel launch 的抽样以访问某 word/sector 的不同 warp 数表征共享，不直接测实际 cache 命中、交易数或全网格行为。GEMM `9.86×`（cuThermo）与 `6.20×`（NCU 默认 kernel replay，全部 memory metrics）均相对未插桩基线；各自是测量开销，不是优化加速，也非同读出等价。保非插桩同负载验证，现有日报边界成立。
- **DxHF：通过，建议固定数值单位。** [v1 §§4–6/Fig. 6](https://arxiv.org/html/2507.18802v1#S6)是 160 名参与者均体验两种界面、顺序平衡；过滤专业题后 10 题，每次界面五题。以 HH-RLHF 多数偏好作参照，§6.2 的 61.6%→66.3% 即 4.7 **个百分点**，平均每次比较约多 18 秒；原稿引述“4.7%”虽忠实，改为起止值加百分点可防读成相对增益。低把握切片与整体分开，分解/排序/连线是联合界面，不由设计证明单因素、claim 事实或训练收益。
- **FD-Bench：通过，须把“整体回复更快”定点成“打断后首段语音起播更早（FSED）”。** [v1 §2.3、§3/Tables 3–5](https://arxiv.org/html/2507.19040v1#S3)：293/1,200 是合成评测语料统计，不是 Table 4 单格分母；表列的是 CosyVoice2 所测子集。Moshi 在 Table 4 的若干打断指标与 IRD 较好，Freeze-Omni 的 FSED 较短；FSED 是开始说，不是完整回答完成时延。VAD、chunk 和端点不同，主观分只对成功回复。实际 [Ch66 双工段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4670)已明确 timing/content、不同失败与 listener intent vs. speaker response；[流式恢复相邻论点](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L2165)另保 no-output 分母、被暂停目标是否恢复及实际时间。已有覆盖成立，不把合成早期 benchmark 当真人或生产结果。

### Wan2.2 与 DxHF · 两个独立 owner 判断

- **Wan2.2：Ch24 有明确的不重复窄位，可拟 PRE，尚未签。** [Ch24 的“每次求值内部压缩”](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3124)已将粗细 patch/层深、每次前向成本与轨迹外层步数分开。A14B 不在单次前向切粗细，而在同一轨迹的不同时间段改用不同完整去噪网络；这个差额可用一小段把阶段模型身份、已付前向及跨阶段权重驻留分账。拟接 L3126 总段后、MPDiT 细例之前。5B 作为独立密集 codec 反例只需一句或仅日报，不把压缩数字作为长期段，不给确定切换时刻和性能担保。原卡是验证代理，若拟文要更强证据须重新给对照；不写全部超参或配方。
- **DxHF：唯一 owner Ch31，可窄拟 PRE，尚未签。** [Ch31 L305](../../../../../books/part-04-training-system/31-rlhf.md#L305)已有 rubric/人口/界面影响和多数票非真值；[L504](../../../../../books/part-04-training-system/31-rlhf.md#L504)将人能判断与界面能表达的理论通道分账。独立增量是原问题/原回答不变，而在人作最终比较前用 claim 对齐和可返回原文的展示改变注意分配；实测方向是与既有多数偏好更一致但更慢，不能宣称发现了真实偏好。若拟入，插在人类反馈段的 provenance 清单之后、异质或条件 reward 之前；限定人工最终比较，审计拆分/误链接/遗漏关键反例、原文可访问及每有效标签总费用，困难域回退原文比较。不要新增一段泛说“界面有偏见”或给 10 道非专业题的实验授下游收益。

只签上述窄 Evidence 和 owner 对比；未写日报、Books 或 State，未签新拟稿 PRE 或整日。

## 四段拟文 · 逐字独立 PRE

Mencius（非日报作者）。按同日 [BOOKS_PRE_20261123.md](BOOKS_PRE_20261123.md) 的实际单段及左右邻接核验，并对点读各 v1 决定采用的操作/对照。指纹是引用正文去 `> ` 与末尾换行的 UTF-8 SHA-256。四处落点角色成立；以下只给 **1 PASS / 3 需修**，不授权另外一段或写后结论。

- **PPipe · Ch56，需修，插点通过。** `2c6f4d8d0c0bfde05f9a3e893720efc4f7a5f23e676db8b85ba942593456f89b`。实读 [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1201)：前段已经讲 readiness/deadline/lease，位置在 `SF-2026-ARXIV-2603-05800` 后、预测性发射段前合适。拟句“看……再决定”未写出 [v1 §5.4/Fig. 5、A.3](https://arxiv.org/html/2507.18748v1#S5.SS4) 的预约动作，易读成仅判断各段余量；把相关一句改为：“候选设备有多条路径时，[受限的流水调度](https://arxiv.org/html/2507.18748v1)先寻找发送端上行和接收端下行同时可用的传输区间，再检查传输之后下游 GPU 有无可用区间；批确定后，先预留同一路径上的这些区间再发出，队列未凑满时只等到最后可行时点，连单个请求也无法赶上期限时丢弃最旧请求；不把各池分别可用当成整条链可接纳。”其余费用、CNN 限定、退路保留。预留承诺是已知资源账，不是后一段的未来到达预测或生产硬期限。
- **GEPA · Ch80，需修，插点通过。** `5a850e5ca0fb02e8bff1d9fec50532e8f3a06b97c77cfe3734d8678a3d4942a8`。[Ch80](../../../../../books/part-07-agent/80-reflection.md#L493)的跨任务回归总段之后、episode 内 LoRA 前，能说明改提示词并不等改权重或改权限。原句漏 [v1 §2/Alg. 2](https://arxiv.org/html/2507.19457v1#S2) 先删被支配者、再按剩余实例频次**随机抽样**，还容易把逐实例父选择当最终交付选择。替换为：“按选择集的每个实例取并列最高者，合并后删去受支配者，再按剩余候选仍在哪些实例并列最高的次数加权抽取下一轮父项；最终仍以选择集均分选成品，另做独立验收。”保其余反思/验证费用、回退和非完整 Pareto 前沿的边界；不提线上路由或复用选择集作独立验收。
- **DINO-world · Ch25，需修，插点通过。** `c1a8a4061a33b8216c8dfe209dedcddceca9cc5dc408b93e03bea7d8d8496279`。[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L80)的 V-JEPA 2 段实际支持真机执行一步后重规划；拟文放其 marker 后、Latent dynamics 前，已正确分开 DINO-world 留出可达对与开环执行。唯 [DINO-world v1 §4.3/Table 4](https://arxiv.org/html/2507.19468v1#S4.SS3) 三档改 predictor 初始化/冻结范围，不是动作数据量的比较；“数据量与迁移范围的选择”越证，Table 4 的仅动作块也确是三项都落后完整微调。两句可收为：“在受测三项模拟任务里，只训练动作块均落后于微调整个预测器；这是当前动作轨迹设置下的冻结范围取舍，不是动作数据量定律，也不等视频预训自然获得可执行动作。”其余按原稿，勿把执行对策写成论文曾实测。
- **Smooth Reading · Ch22，逐字 PRE PASS。** `b69b76d7826f65d368cc9ca7ababc0e097d2725704228f10191e4d71b9ba0310`。在 [Ch22](../../../../../books/part-02-model/22-long-context.md#L584)实际 summary handoff 的成本与回读自然段后接入、相位审计段前。前段解释显式摘要交接与缓存边界，后一段仍讲压缩完成也无法保证各位置可读；拟段不把两者反证错接到同状态读法。实读 [v1 §3.1/Fig. 2](https://arxiv.org/html/2507.19353v1#S3.SS1)：原路径逐块生成线索、延续隐藏状态而不重喂文本，重置与重喂属于对照；控制标记不认证终答正确。原文已保额外训练与生成、漏后文和完整读/回读的退路。此处只通过精确指纹和位置，实际写入后仍须 POST。

MixA-Q 保持仅报告，不在书稿回执。没有改拟文、书稿或日报；不签 DAY。

## 机构增量点检 · Seed 与 Google

只补未重复前次定点的子流，不重开 GLM、Wan 或其他具名发布。不据以下两条签机构组或 DAY。

- **SRC-BYTEDANCE-SEED：实际可见英文论文、Blog 两条日期流夹窗。** 官方网页分别用 [论文 type=1](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0) 和 [Blog type=2](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)，`x-tt-locale: US`、`publish_year=2025`、日期倒序。两条均 HTTP 200、`StatusCode=0`、首面实际各 18 条、下一游标 `20`。论文 [Seed-Prover 07-31](https://seed.bytedance.com/en/public_papers/seed-prover-deep-and-broad-reasoning-for-automated-theorem-proving) 后直接到 [LiveInterpret 07-24](https://seed.bytedance.com/en/public_papers/seed-liveinterpret-2-0-end-to-end-simultaneous-speech-to-speech-translation-with-your-voice)；Blog [Seed Diffusion 07-31](https://seed.bytedance.com/en/blog/seed-research-seed-diffusion-preview-released-a-diffusion-language-model-delivering-breakthrough-2-146-tokens-s-inference-speed) 后接明署 [07-24 LiveInterpret](https://seed.bytedance.com/en/seed_liveinterpret) 的发布条目。API `1753891200000`/`1753286400000` 在 UTC 格式各显示前一日 16:00，以正文日期正控，不当公开秒；两流均未见 07-28 条目，在首面已经越过本窗，不翻下一页。只限当前可见两类正式目录，未查其他作者仓或未收录原件。
- **SRC-GOOGLE-AI：部分子流已查。** [Google Research Blog 七月档](https://research.google/blog/2025/07/)实际序列 07-29／28／24。本日 [SensorLM Blog](https://research.google/blog/sensorlm-learning-the-language-of-wearable-sensors/)链接 [2506.09108v1](https://arxiv.org/abs/2506.09108v1)，分层 caption、传感器与文本对齐、规模和任务类型均见旧稿完整摘要；[DataCite 同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2506.09108) 已于 06-12 登记为 `findable`，远早于本窗，不把 07-28 的解释当新模型、技术或制品。只判同核心，不给健康或实际应用结论。[DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)可见正式目录的 08-01／07-21 近邻，夹窗无列项，仅证当前选录；Google Research Pubs 的历史目标日论文目录未由具名检索恢复，DeepMind 其他技术流也未作覆盖判断。可接受的重开证据是可复查的目标日目录或具体原作，不以 Blog 替代 Pubs。

## 三段修订 PRE、Ch22 实际 POST 与日报定点

Mencius（非日报作者）。只读变更后的 [BOOKS_PRE_20261123.md](BOOKS_PRE_20261123.md)、已签插点及下列实际正文；范围仍为 07-28 BJT。逐字拟稿的指纹口径沿用前回执。

- **PPipe · Ch56 修订 PRE PASS**：`f789fdad9e8049d6ae0f6ffa651e938176bd7b41be4b2e164993c7f9062368f7`。批确定后、发出前占定同一路径上发送端上行/接收端下行同时可用的传输窗及随后 GPU 窗；未凑满等到最后可行时点，连单项也赶不上才丢最旧请求。保留已签 CNN、费用、背压及非硬期限边界；插点仍为 `SF-2026-ARXIV-2603-05800` 后、预测性发射前。
- **GEPA · Ch80 修订 PRE PASS**：`3d7d629a41508dc3af70f1708e4ad5c2004ed67fb93192afddee531b73ff96ef`。按实例取并列最高、合并后删除受支配者，按仍胜出的实例频次加权抽探索父项；最终以选择集均分选版本，不能用该集代独立验收。仍接跨任务回归引入段后、episode 内参数更新前，不改变执行权限。
- **DINO-world · Ch25 修订 PRE PASS**：`f25046d506a49f1a89d6f398a839c914c773f3f3634d1ae5de7f2a92e7825e6b`。同冻结 encoder 下的三档 predictor 比较、仅动作块三项均落后完整微调，限当前动作轨迹设置；不暗示数据量因果或真机闭环。原 V-JEPA 2 marker 后、Latent dynamics 前的落点不动。
- **Smooth Reading · Ch22 实际 POST PASS**：[正文 L603](../../../../../books/part-02-model/22-long-context.md#L603) 逐字与 PRE 一致，SHA-256 `b69b76d7826f65d368cc9ca7ababc0e097d2725704228f10191e4d71b9ba0310`，直接绑定唯一 L604 marker `SF-2025-ARXIV-2507-19353`。之前的 direct→summary 成本和回读段保持完整；之后仍以相位审计检验压缩后各位置可读性。新段正确区分延续隐状态与重喂摘要，不借相邻证据批准早停或无损压缩；无书稿改写。
- **DxHF／FD-Bench 两处实际更正 PASS**：[DxHF §4](../../29/README.md#dxhf) 已写多数偏好一致率 `61.6%→66.3%`（`+4.7` 个百分点）与 `+18` 秒，未将切片并入总体；[FD-Bench §4](../../29/README.md#fd-bench) 已把 FSED 定为 Freeze-Omni 打断后首段语音起播更早，保留 VAD、分块、样本与失败分母条件。未重审其余证据。

另外三处目标章未见对应 source-family marker，只有修订 PRE，没有实际 POST。这里只追加独立回执，不改日报、拟稿、Books 或 State，不签 DAY。

## 具名尾批 A · 三项新候选独立准入

Mencius（非日报作者），仅 07-28 BJT。重用 [当窗官方原榜回放](https://web.archive.org/web/20250728120228id_/https://arxiv.org/list/cs/new)，三条完整题摘与固定 v1 方法/反侧定点复核，未扩成额外 Evidence。

- **New #127 [GPUnion v1](https://arxiv.org/html/2507.18928v1) · 入 2+2+2=6。** 学术组织拥有可撤回的 GPU，中央供需协调不替本地 owner 决定退出；§3.2/§4 把有预告的退出、突然离线、暂时不可用列开。Fig. 3 邻接的 94% 是模拟的**计划退出**场景成功迁移，不是三类合算。突然退出的反侧是损失一个 checkpoint 间隔内的工作；不能称任意任务自动恢复、透明无损、活迁移或容器隔离保证。标准域只看可撤回容量、checkpoint 资格、恢复状态、代价与三类分母；暂路由 Ch63 `PLATFORM-GPU-SCHEDULER`，不读安全或执行操作层。
- **New #222 [UtilityQwen v1](https://arxiv.org/html/2507.19102v1) · 入 2+2+2=6。** §3.2/Fig. 3 不是相关性 rank 后用统一阈值：先利用较靠前的候选生成伪答案并判断效用，把选中证据的一部分向前传给后续滑窗，输出可变长互补证据集。§5/Table 1 的 HotpotQA 与 NQ 反侧可改变选证决策：多跳较有证据收益，NQ 最优固定 top-k 回答对照未见显著差别，不能说同等也不能推广普遍胜。标准域核初始候选和生成器、选择证据集合/排序协议、真实证据量、滑窗和伪答案费用，不把相同 1.7B 当等计算或生产成本。暂路由 Ch76 `AGENT-RAG` 的检索/证据消费。
- **New #382 [MMBench-GUI v1](https://arxiv.org/html/2507.19478v1) · 入 2+1+2=5，只取非操作评价。** §3.4/Fig. 5 的 EQA 把累计完成率对经全局步预算归一化的累计动作开销积分；最终 SR 相同的两种策略仍可有不同的完成时机。按定义任务顺序，以及纳入累计开销的失败尝试，也可移动何时累计到成功；不是墙钟、真实用户成本或冗余动作真值，不能把 $SR-EQA$ 直接当可删除步数。Fig. 4 的固定 planner 或 grounder 的组件对照另列，不能从相关性或组装结果批准统一性能。标准域只取协议、分母、排序及计费，核原榜“in progress”的具体评价限制，不取 GUI 自动化实操、工具权限或风险操作。暂路由 Ch66 `PLATFORM-EVALUATION-SYSTEM`。

## 具名尾批 B · Replacement 差分准入

Mencius（非日报作者），仅 07-28 BJT；以下编号为当日官方原榜序号。只对读能影响采用的相邻版章节、图表或对照，不遍历无关版本；重要修订不重复评分，不移动初版日期。

- **#525 MRP：v1→v2，重要修订窄入，不重测旧机制。** 对读 [v1 §§4–5](https://arxiv.org/html/2503.18377v1#S4) 与 [v2 §§4–5](https://arxiv.org/html/2503.18377v2#S4)：按层非离群冗余迭代分配稀疏不是新方法；LLaMA2-7B/DeepSparse 旧 Table 9 的 CPU 解码加速也不重作本日证据。**新增可验差分**为 v2 Table 10 的逐轮 LRL 重算总耗时（A100：OPT-6.7B 9.51 min，LLaMA2-70B 53.04 min，仅 LRL 非完整剪枝）及 v2 Table 11 无微调 Wanda 同稀疏度的视觉/多模态扩展。示例 70% 下 ConvNeXt-Base 62.97→66.57（OWL→MRP），同模型 50% 只有 82.25→82.49；另列 DeiT/LLaVA，不拼同一量尺、推 latency 或全域迁移。可以把新增成本正反侧和跨模型支持边界作为独立深审对象，v2 §5.3/Fig. 3 的下游输入变化只支撑该测量人口，不授逐轮重算的独立因果。暂路由 Ch49，不代 Books。
- **#545 RADLADS：v2→v3，不独立入。** 对读 [v2](https://arxiv.org/html/2505.03005v2#S5) 与 [v3](https://arxiv.org/html/2505.03005v3#S5) 的转换表现、架构消融及转换训练讨论：Step 0 的注意力分数对齐未节省总训练或最终 loss，跳过 Step 1 平台期更差，两稿相同；RAD-RWKV6 基准 ablation 的 MMLU 0.6572 与其他所读同一行对照仍一致。改名 `Qwerky`→`QRWKV`、引用/赞助补充不改变这些选择，未见有资格的转换成本新对照。不作新模型或速度证据。
- **#499 Distillation Scaling Laws：v1→v2，录用版不独立入。** 对读 [v1](https://arxiv.org/html/2502.08606v1#S5.SS3) 与 [v2](https://arxiv.org/html/2502.08606v2#S5.SS3) §5.3/Figs. 8–9/Table 3。两版都区分现成 teacher、是否计 logits 与是否计 teacher pretraining；计 teacher 训练成本时，所报最佳学生交叉熵仍高于监督对照，已有 teacher 的收益及较高预算下的交叉取舍亦非新增。v2 把四档学生规模和成本场景在图注中写明，不把清晰化当改变旧结论或生产最优配置。
- **#570 References Matter：v1→v2，重要性不成立。** [v1 §4.3/Fig. 5](https://arxiv.org/html/2506.14335v1#S4.SS3) 已用 100 次采样参考集与 Kendall 相关揭示排名依赖；[v2 §4.3/Fig. 6](https://arxiv.org/html/2506.14335v2#S4.SS3) 的对应对照、SummEval 中 ROUGE-max 约需 5–10 条才接近单条 BERTScore 的例子，以及 GUMSum 上 BERTScore 也可能不稳定，均为同核心。v2 新 §3.4/Fig. 2 的近年指标使用调查是背景，不是把无参考 judge 加入原排序对照；不重收原结论、不将用量当有效性。
- **#497 PIPA：v1→v2，本轮所核差分不独立入。** 不重试此前 cache miss 的 abs；按榜上正常入口实取 [v2 HTML](https://arxiv.org/html/2502.05773v2#S3.SS3) 与相邻 [v1 HTML](https://arxiv.org/html/2502.05773v1#S3.SS3)。两版已有 PIPA-M/N 的 prior、答级/步级分开，§3.3/Tables 3–4 的 prior 反侧和额外 SFT 对照数值一致，例如 PIPA-N 更换另训 prior 的 MATH `52.78→50.84`；不是本窗新校准机制，也不从此归纳更准 prior 必然更差。无新受控差额不重评。

本批只签上述版本准入或明确限域停点，不签整个 Replacement 栏、证据完结、Books 或 DAY；未请求混元、未用 Catchup、未取风险操作，不改日报或书稿。

## PPipe、GEPA 与 DINO-world · 实际独立 POST

Mencius（非日报作者），仅 07-29 Daily（07-28 BJT）。**三处实际 POST 均 PASS。** 复用上方三段逐字修订 PRE，不重作原证或准入。实际段与 [已签拟稿](BOOKS_PRE_20261123.md) 去引用前缀后逐字相同，各自的稳定 marker 在对应章唯一并紧接正文。

- **PPipe · Ch56 PASS**：[正文 L1215](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1215)，marker `SF-2025-ARXIV-2507-18748` 在 L1216，SHA-256 `f789fdad9e8049d6ae0f6ffa651e938176bd7b41be4b2e164993c7f9062368f7`。前段 `SF-2026-ARXIV-2603-05800` 仍以异质阶段的就绪、状态与期限为一般控制合同，后段 XInfer 仍是不可抢占阶段发射前预测未来竞争。新段的已知链路/后级 GPU 实际预约、候批及丢弃逻辑不被写成未来工作预测、KV 迁移或生产硬期限。
- **GEPA · Ch80 PASS**：[正文 L497](../../../../../books/part-07-agent/80-reflection.md#L497)，marker `SF-2025-ARXIV-2507-19457` 在 L498，SHA-256 `3d7d629a41508dc3af70f1708e4ad5c2004ed67fb93192afddee531b73ff96ef`。前段跨任务版本与回归要求未变，后段仍从 episode 内 LoRA 开始讨论参数状态责任。新段只改模块提示词，保逐实例集合、去支配、加权抽父项与最终均分选择/独立验收的差别，不借相邻段给部署权限或权重更新背书。
- **DINO-world · Ch25 PASS**：[正文 L87](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L87)，marker `SF-2025-ARXIV-2507-19468` 在 L88，SHA-256 `f25046d506a49f1a89d6f398a839c914c773f3f3634d1ae5de7f2a92e7825e6b`。前段 V-JEPA 2 的真机一步执行/重规划口径保留，后接 `Latent dynamics` 的最小状态接口。新段只比较冻结 encoder 时 predictor 的冻结范围和模拟开环证据，不把相邻真机闭环、不同动作数据量或安全资格移给 DINO-world。

仅签三处实际写入。未改书稿、拟稿、日报或 State，未动后批四项和来源，不签 DAY。

## 四项后批实际 §3/4 · 独立 Evidence 与 Books

Mencius（非日报作者），仅 2025-07-29 Daily（07-28 BJT）。读回当前 [§3/4](../../29/README.md#4-证据与知识整合)，复用本回执的准入及版本身份，只打开以下必要原证及直接对照。**四项核心主张和 Books 处置成立；仍有三处口径应定点修正。**

- **GPUnion v1：核心通过；Ch63 已有覆盖通过。** [v1 §§3.2、3.4–3.5、4/Fig. 3](https://arxiv.org/html/2507.18928v1#S4)支持中央协调与供给者本地撤回并存。94% 是两个自愿供给节点、20 个训练任务、一周受控退出实验中的**计划退出**迁移成功率，和六周校园部署利用率不是一个人口；突然断开的受测损失约一个 checkpoint 间隔，临时不可用的 67% 是供给者回连时迁回原节点的一批，不是总恢复率。建议将“最坏可能失去间隔内工作”改为“突然断开在受测设置中损失约一个 checkpoint 间隔的工作；依赖已有可读取的 checkpoint，不能把一个间隔当普适损失上界”。实际 [Ch63 quota 借用与 reclaim](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L128)已把撤回/配额与 checkpoint 代价分开，[恢复与重新放置邻段](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L207)另分状态搬运和 restart；GPUnion 三分法是这项实验的事件人口，不必写成通用 taxonomy，不另写书或担保透明迁移。
- **UtilityQwen v1：通过；Ch76 仅报告通过。** [§3.2/Fig. 3、§5/Table 1](https://arxiv.org/html/2507.19102v1#S3.SS2)确有固定 Top-100 内的前向窗口与部分选中证据传递；Table 4 同 BGE/HotpotQA、同 Llama-3.1-8B reader，选证相对 RankQwen top-5 提高 evidence micro-F1（41.70→60.58）和回答 F1（49.68→53.56），但 evidence recall 反向（72.97→63.73），不能把互补性写成全召回提升。NQ 的最优固定 top-k 不显著不等等效。[固定 PDF Table 5](https://arxiv.org/pdf/2507.19102v1#page=7)和 HTML 实际渲染文本（前缀 `1` 是隐藏标记）为 8×A800、Top-100 BGE/HotpotQA、Llama reader：1.7B 选证 6.4 窗／3.4h，排序 9.0 窗／11.2h。该台架选证更快，纠正我从 HTML 线性抽取得到的初判；Table 5 的选证回答 F1 另列 53.36，不与 Table 1/4 的 53.56 混写。当前日报没有外推，计时不必入正文。[Ch76 已有集合效用与固定 top-k 的取舍](../../../../../books/part-07-agent/76-rag.md#L1443)，以及 [teacher 标签的可见人口和独立证据审查](../../../../../books/part-07-agent/76-rag.md#L1509)。前向滑窗是有用的具体替代，但证据未要求替换主章的可回退选择，维持仅报告。
- **MMBench-GUI v1：核心通过，指标句须修；Ch66 仅报告通过。** [§3.4/Eq. 10](https://arxiv.org/html/2507.19478v1#S3.SS4)的横轴是累积动作步除以全局 `N × t_max`，不是秒；§5 Finding 3 的 Fig. 5/Eqs. 12–14 是正文分析，不需写成 App E。Eq. 14 为 `SR−EQA = (1/N) Σ_{i∈C} u_i`，`N` 是全部任务，`C` 是成功任务，`u_i` 是该任务完成时的全局累积归一位置，而不是成功样本内简单求和/平均。请将“归一成功完成时点的和”改为“成功任务的全局归一完成位置之和再除以全部任务数 N”。Table 7 是 L3 的 15／50 两档**每任务步上限**；50 步下最高平均 SR 也仅 26.60，且 Qwen2.5-VL-72B 的 Web SR 从 15.58 降到 14.38，不称预算变大必改善。保任务顺序、失败耗步和非操作口径；[Ch66 的预算曲线/归一人口与失败状态](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L5289)已要求相关分账，本文特定全局累计指标不成为通用成本或权限合同。
- **MRP v1→v2：核心通过，计量词须修；Ch49 仅报告通过。** [v2 §5.1/Tables 10–11](https://arxiv.org/html/2503.18377v2#S5.SS1)写实际用 A100 **逐轮测量并累计** LRL 计算时间，OPT-6.7B 9.51 min、LLaMA2-70B 53.04 min；“循环估计费用”改为“离线剪枝阶段逐轮计算 LRL 的实测累计耗时，不含完整剪枝或部署”。同一无微调 Wanda 的 ConvNeXt-Base/ImageNet-1K，OWL→MRP 50% 下 82.25→82.49、70% 下 62.97→66.57；另有 DeiT 与 LLaVA 的分台架，不作同量尺或语言模型推理收益。沿用 [v1 §5 与旧 Table 9](https://arxiv.org/html/2503.18377v1#S5) 的归属，不复评旧 CPU 数字。[Ch49 稀疏形状与真实消费者](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L979)已有结构/代价与运行落地分账；这次新增局部准备耗时和分域准确率不改该设计选择，不另写书。

仅追加这四项回执；不重校准、不改日报或书稿，不取 GUI 操作、复现、权限或安全配置，不签 DAY。

## Wan2.2 与 DxHF · 独立 Books PRE

Mencius（非日报作者），只核 2025-07-29 Daily（07-28 BJT）。对读 [本次逐字拟稿](BOOKS_PRE_RELEASE_FEEDBACK_20261123.md)、实际 owner 与前后原文；没有写入或验收实际书稿。下列 SHA-256 只定位拟文的单段 UTF-8 字节，不含引用前缀和行尾。

- **Wan2.2 / Ch24：插点通过，正文须一处收窄，暂不签 PRE。** [实际 Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3124)在「剪枝减少网络结构……」总段后接 MPDiT；此处能区分沿轨迹换网络与同次求值内改变计算。当前拟文 `55906ae6b93d0c26161392a8f5a8e7ce60d51e1cae6c9e7be1c2d4c94369170d` 的「当前一步只付所用网络的前向，两个网络仍有各自的权重身份与放置成本」容易把专家选择写成整步只有一次前向或只有前向成本。[固定 A14B 卡](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B/blob/f419fd76e8ee9b885a39f2ad06423ce3d74fe714/README.md)只证每步选择一名专家及约 14B 活动参数、约 27B 总参数。将该处改成「每个去噪步只调用当期专家，另一专家不为该步做前向；当期专家的实际前向次数和条件引导仍须计费，两个专家也各有权重身份与放置成本。」其余保留，包括验证损失只是代理、不混密集分支 codec、同质量整轨迹验收和单网回退。
- **DxHF / Ch31：逐字 PRE PASS。** 拟文 `c8cf7a26bd8181998f7b7c876c70130f13a5595ca0cf9fea1cefd85ec937a62c`；插于[实际 Ch31 的标注来源清单](../../../../../books/part-04-training-system/31-rlhf.md#L305)最后一条之后、「更准确的名称是……」之前，清单与其后对偏好信号的界定均保留。[v1 §§4–6](https://arxiv.org/html/2507.18802v1#S6)区分按问题相关性排序与按语义关联呈现主张/原文片段；界面保留原文，人作选择。所测非专业题的多数标签符合率和比较耗时变化支持成对取舍，不支持真值、拆分器单模块因果或下游训练收益。拟文把版本记录、复标和原文/专家/弃权写成工程验收与回退，不越界为该试验已经实现的能力。仅授权这段与该插点，待实际书稿另做 POST。

## GPUnion、MMBench-GUI、MRP · 四处修正点读

- **PASS，GPUnion：** [实际 §4](../../29/README.md#L103)将突然断开的损失写成受测约一个 checkpoint 间隔，并排除普适上界；94% 仍限受控的计划退出。Ch63 已有覆盖不变。
- **PASS，MMBench-GUI 两处：** [实际 §4](../../29/README.md#L111)现在指正文 §3.4、§5/Fig. 5 与 Eqs. 12–14；`SR-EQA` 分子只加成功任务的全局归一完成位置，分母是全部任务数 `N`。15/50 指两档每任务步上限，不是时间；只核非操作评价。Ch66 仅报告不变。
- **PASS，MRP：** [实际 §4](../../29/README.md#L115)明示 A100 逐轮实测并累计离线 LRL 计算，不计完整剪枝或部署；Ch49 仅报告不变。UtilityQwen 无这批修正，不重查。

## 历史来源切片 · 独立停点复核

对读 [作者恢复记录](SOURCE_RECOVERY_20261123.md)及本地原响应；四个 `.raw` 实为 gzip，解压后看页面及日期字段，不把抓取时间当发布日期。

- **已核的历史切片边界：** [OpenAI Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250729/openai-research-20250729.raw)有实际 `<time>` 的 04-16 旧卡，未给可复核的七月 Research 序列，且留档时间为 07-30 06:58:19 BJT；[Anthropic Research](anthropic-research-20250729.raw)在 07-29 11:52:21 BJT 的留档中，`2025-07-28T19:18:26Z` 是 `siteSettings._updatedAt`（已是 07-29 BJT），查见的 07-17/18 字段是 `illustration` 的创建或更新，不得作为已证研究发布日期；[Google Pubs](google-pubs-20250728.raw)在窗内抓取，确有目录而未给到日的目标论文卡；沿用之前定点 Google Blog/DeepMind 事实而不替代 Pubs。[ERNIE 中文 Blog](ernie-blog-20250630.raw)可实读的带日卡是 06-30，不能覆盖 07-28。前述回放不足只隔离相应历史子流；需要目标窗可定日的官方归档、正式目录或具名发布原件才重开该判定，不计负覆盖。Meta FAIR 的 2026 回放仅为作者记录，未独立恢复目标档，不据此签 FAIR 覆盖。
- **可核窄子流：** 本地 [Qwen Blog](qwen-blog.html)的 07-24/27→08-04、[Kimi Blog](moonshot-blog.html)的 07-11/17→08-01、[DeepSeek API](deepseek-api.html)的 R1-0528（05-28）→V3.1（08-21），以及 [MiMo 选录](mimo-home.html)的 MiMo-VL（06-04）→MiMo-Audio（09-19）均有实际内容和日期。只核可见正式文章/API 发布/论文选录，不推机构全流或未命名事件。
- **普通待办，不是终态外缺：** [Z.ai 现行 Research](zai-research.html)及 [MiniMax Agent Tech](minimax-agent-tech.html)不能提供目标窗的可复算历史序列，GLM 固定发布与通用 News 也不能替其技术子流；有正常入口的目标日 Research/技术博客（包括 MiniMax 中英口径）、DeepSeek Research、ERNIE 官方技术流及有具体触发的定版制品仍须查证。Meta 若仍有可用的目标时期官方目录或具名技术卡，也按普通定点查证处理。此次只复核现有停止范围，不把未做的可执行工作写成停止或无遗漏。

仅此回执；不改日报、作者拟文、Books、State 或索引，不接触混元、不用 Catchup，不签 DAY。

## DxHF 实际 POST 与 Wan2.2 修订 PRE

Mencius（非日报作者），仅 2025-07-29 Daily（07-28 BJT）。复用上一次必要原证与 owner 判断，本次按实际正文、精确差分与邻段签署。

- **DxHF / Ch31：POST PASS。** [实际 Ch31 段落](../../../../../books/part-04-training-system/31-rlhf.md#L317)与已签拟稿逐字一致，SHA-256 `c8cf7a26bd8181998f7b7c876c70130f13a5595ca0cf9fea1cefd85ec937a62c`；之后紧贴 `SF-2025-ARXIV-2507-18802` 标记。前邻仍是标注来源清单末项「Synthetic/AI feedback 是否混入」，后邻仍是「更准确的名称是……」对特定 feedback process 的限定。新增段只说明人做最终比较前的证据展示及准确率代理/耗时取舍，不把多数偏好变成真值或训练收益；与邻段不冲突。
- **Wan2.2 / Ch24：修订逐字 PRE PASS，未做 POST。** [修订拟文](BOOKS_PRE_RELEASE_FEEDBACK_20261123.md#wan22--ch24)SHA-256 `51bf6c633440a0afc0407be36e62519356da6f2bfc9adaf8b842d65ca3ad1ccf`；把所审替换句复原即可逐字还原上一轮拟段，其他文字无变。新句把每步选择当期专家、该专家实际前向次数和条件引导、两套权重放置分开，不再暗示每步仅一次前向，也未宣称具体 CFG 次数、驻留策略或性能。实际 [Ch24 插点](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3124)仍为「剪枝减少网络结构……」总段后、MPDiT 粗细 patch 段前，拟段未写入。仅签该拟段及插点。
- **来源定点读回：** [Anthropic 行](SOURCE_RECOVERY_20261123.md#L8)已明确 07-17/18 是插图创建/更新时间，07-28 UTC 是站点设置更新；都不作研究发布正控。未核其余可执行来源缺口，不签 DAY。

## Wan2.2 实际 POST

Mencius（非日报作者），仅 2025-07-29 Daily（07-28 BJT）。**Wan2.2 / Ch24：POST PASS。** [实际正文](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3128)与已签拟段逐字相同，SHA-256 `51bf6c633440a0afc0407be36e62519356da6f2bfc9adaf8b842d65ca3ad1ccf`；唯一 `SF-2025-WAN-WAN22` marker 紧接该段。前邻保留 sampler 与单次求值分账的总段，后邻仍是 MPDiT 的同次粗细 patch 计算。新段保留阶段专家选择、所选专家的实际前向与条件引导、两套权重和全轨迹费用的区别，不把验证损失代理当普适部署收益。

[DxHF §3](../../29/README.md#L48)已同步为 Ch31 `TRAIN-RLHF` 已整合、独立写后通过。本次只追加以上回执；不审尚未提交的来源追加，不签 DAY。

## 独立 DAY · 来源补验与实稿待同步

Mencius（非日报作者），仅 2025-07-29 Daily（07-28 BJT）。**结论：当前实稿未通过 DAY，剩来源结论同步；无仍待检的具名论文或版差。** 实际读回 §1–6：15 条当窗处置对应 15 个 §4 小节，13 项新贡献、DINO-world 和 MRP 两项既有家族实质差额；6 整合、3 已有覆盖、6 仅报告。六处实际 POST 对上 Ch56 PPipe、Ch22 Smooth Reading、Ch80 GEPA、Ch25 DINO-world、Ch24 Wan2.2、Ch31 DxHF；§3/4 已同步采纳边界，未留写前代写后或 Books 暂缓。复用本回执逐批独核证据；V3 单日报校验通过，不代语义验收。

### 原榜最后两条具名线索

- **New #255 2507.19175 v1，不增候选。** 本窗原榜完整摘要及 [v1 §4、Tables 1–3](https://arxiv.org/html/2507.19175v1#S4)。各 head 离散度选 patch，低分可融合，不是 MixA-Q 的低位计算。Table 2 同 2.64 GFLOPs 下，Variance 85.90%/2241.2 img/s，MedAD 85.82%/2264.2，EViT 85.68%/2259.3；局部有差额，未显示稳定替代。Table 3 重叠 patch 可在 `r=0.5` 得到 86.76%/1446.9，对未剪非重叠基线 86.74%/1312.4，但该对照同时改变初始 patch 布局与选择；没有配平重叠输入的 EViT、跨骨干或任务反证，不把单 A6000、DeiT-S/ImageNet-100 的最佳验证点升为长期或完整计算选择。作为有实差分但未过贡献门的代表排除结案。
- **New #275 ArxivRoll 2507.19219 v1，不增候选，仅非操作评价。** 本窗原榜完整摘要及 [v1 §§2.3、3.1、4.1、4.3](https://arxiv.org/html/2507.19219v1#S2.SS3)。Eq. 1 加总同领域公私分差，并另加不配对基准的均值项；不配平题目、难度和训练暴露，Table 3 的量可过 1，不能当污染比例。32 次换种子仍复用同一文章集合，只检生成的随机波动，非时间外、重复披露或领域移的因果对照；Eq. 2/域间离散也不能单归训练偏差。认可轮换测试的窄协议，但本稿没有证据把污染拆分或其量化变成正面增量。#277/#352 仍只隔离风险层，不取操作或声称排尽安全项。

现有 12 类有界查漏及代表排除、具名修订记录可接受；前文已落实的 RADLADS、PIPA、Distillation Scaling Laws、References Matter 不再待核，Squisher 仍为窗前同核心。无须全量读 672 篇或 244 条版差，不移动任何日期。

### 补充原始来源与停止范围

- **DeepSeek：** 正常 availability 独立复算 `/en/news/` 仅 `20260813195615`。另实读清单官方根页 [窗内原始回放](https://web.archive.org/web/20250728003046id_/https://www.deepseek.com/)（07-28 08:30:46 BJT，103987 B），能还原研究机构主页与指向 R1-0528 的官方更新链接，无带日学术卡，不把 07-28 抓取当新研究。05-28 / 08-21 API 正控仍独立保留。可隔离未恢复的目标日 Research 切片；有效重开是当日官方研究卡或具名可定日技术正文，而非再次查询已知后档。
- **MiniMax、Z.ai、ERNIE：** 正常 availability 独立复算中文 MiniMax `20260603043913`、Z.ai `20260628180638`、ERNIE Research `20261105093238`，皆窗外；MiniMax 英文 `/blog` 的本端该定点 `closest` 为空，未复现作者记录的 06-01 精确后档，不把这个日期写成本端独核；现行英文 Research 选录可读但未达 07-28，正式中文 Agent 帖标 07-16，不能替两条研究流。Z.ai 已核 GLM 固定发布不补 Research。ERNIE 沿用实读 06-30 中文 Blog 旧档；06-29 技术报告系作者标日，不用该日推首公开，也不是 07-28 增量。三家的当前可见窄流与缺档分开，不重扫。
- **Meta：** 实读 [工程 Research 近档原件](meta-engineering-after.raw)的 11 张 `<time class="entry-date published">` 卡，前两条 05-08、04-29，工程分流不替 FAIR。独立复算 FAIR Publications 最接近 `20261006102826`；实读 [Research 首页近档](https://web.archive.org/web/20250802235858id_/https://ai.meta.com/research/)为导览，无可定日论文卡，再沿其中官方 [Blog 近档](https://web.archive.org/web/20250729173540id_/https://ai.meta.com/blog/)读目录。实际具名卡 AWS/Llama 为 07-21，Seamless Interaction 06-27、V-JEPA 2 06-11、Aria Gen 2 06-04；这些只是可见流正控，不是目标日 FAIR 论文覆盖。未恢复的目标日卡只能由真实目标日目录或具名技术原件重开。原稿已核 DINO-world 增量不变。
- OpenAI、Anthropic、Google Pubs 沿用上次实取回执的限制；其余已确认的窄子流不扩大承诺。混元零请求，仅用户解停才重开。这批持久外缺不作为入选、Books 或无遗漏证据。未发现需要继续追的具名源材料；不为没有指向目标日的后档增设普通待办。

**普通待办仅实稿同步。** [§2 DeepSeek](../../29/README.md#L22)目前只列 API「已检查」，[§5](../../29/README.md#L121)也没列 DeepSeek Research 未恢复。请让 §2 区分「API 已查 / Research 受阻」，并在 §5 并入 Research 终态；同次把 Meta 工程/官方 Blog 停点和 MiniMax 中英定位链接写入相应来源行，以实际所见表示子流。可把原榜行链接定到本次末两项排除，避免旧记录的「暂留」被看作仍待筛。无需补造不可恢复的历史档，也不需要扩日报候选或 Books。同步后只读回受影响的 §2/§5 与引用，再给 DAY；不代作者写实稿、State 或 Books。

## 独立 DAY · 定点复验通过

复核者：Mencius（非日报作者）。结论：**DAY PASS**，仅 2025-07-29 Daily（2025-07-28 BJT）。本次读回实稿 SHA-256 `9e5f544e2f3cdc61e511cfc2ca23eaf47ebec096dfc7945103801a8807ce2615`，仅复验上一轮未决的来源同步，其余已完成的证据与 Books 结论复用。

- [§2](../../29/README.md#L13)：DeepSeek 的 API 日期切片已查与 Research 目标日缺档已分开；Meta 工程和官方 Blog 近档限可见卡，不替 FAIR；MiniMax 中英历史定位和 07-16 产品帖分开，均不作当日技术覆盖。arXiv 直接链接 #255/#275 两项代表排除，不把题名路由当全量证据。相关本地文件和章节锚点可解析，归档回放复用上次实取。
- [§5](../../29/README.md#L117)：DeepSeek Research 已列入本窗终态保留，与其他历史档缺口一并隔离，不作正证、Books 或无遗漏断言；重开按真实当日目录或可定日具名原件，混元仅用户解停。无未处理的具名普通待办，不移动日期。
- 保持 15 项：6 处实际 Books POST 通过、3 已有覆盖、6 仅报告。V3 单日报校验通过。此回执替代上一次 DAY 未通过结论；作者仍须同步 §5/§6、保存完成稿并自读，实际完成稿的 FINAL 不在此签中。不改日报、Books 或 State。

## 独立 FINAL · 完成状态与计数

Mencius（同一独立 DAY 复核者，非本日报作者）：**FINAL PASS**。实读 [07-29 完成稿](../../29/README.md) SHA-256 `d46c17f339acf0e0db6e124063d8796b23ff76721100b48f5a8b1b6aa390ab6a`，窗口仍 2025-07-28 BJT，头部「完成」、§5/§6 已同步 DAY 通过且链接本回执。实际计得 §3 15 行与 §4 15 节；6 整合（6 独立写后通过）、3 已有覆盖、6 仅报告。仅验实际完成状态与计数，不重审来源、证据或 Books，不改共享文件。
