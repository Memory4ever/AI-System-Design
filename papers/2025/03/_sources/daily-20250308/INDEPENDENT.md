# 2025-03-08 Daily：独立首批准入复核

- 复核者：Codex（独立 reviewer，非当日主稿作者）
- 检查时间：2026-12-02 11:54 CST (+08:00)
- 窗口：北京时间 2025-03-07 自然日，UTC `[2025-03-06 16:00, 2025-03-07 16:00)`。
- 停点：仅完成 [发现记录](./DISCOVERY.md) 的首批 6 项拟入和 2 项代表排除校准。6 项可进入相应深度的证据审阅，2 项维持排除；未签证据、Books 或整日验收。

## 原榜与日期边界

- `SRC-ARXIV`：独立取回 [Wayback 保存的官方 CS /new 原榜](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)，HTTP 200、2,537,235 bytes。页头为 2025-03-07（周五）；解析三段边界：New #1–450、Cross #451–507、Replacement #508–844，共 844 行，至 #844，无未取分页。首批八个 ID 均在 New 段；逐项打开 `/abs/<id>v1` 读完标题与摘要，核对身份及提交记录，并轻查当前事件页的版本/说明。三段解析完整不等于三段语义筛选完成，作者的 230 个位置也不是复核完成数。
- 按 [当时的 arXiv 公告及发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周四 20:00 EST 对应北京时间周五 09:00；原榜于 03:07:41 UTC（北京 11:07:41）已被捕获。两者支持 2025-03-07 的 arXiv 公告日，不将预定时刻或捕获时刻写作单篇的实发时刻。FlexInfer 和 SER 提交更早，但不以提交日倒推公告，也不推断延迟原因。Cross 是跨列事件，Replacement 是版本事件；均不能用当天露出来重置论文首发日期。
- 机构来源由用户并行独立处理，本轮不复扫、不替其写零命中。混元沿暂停范围未访问、未找替代入口；未运行 Catchup/Weekly，未打开其他日期的日报或原榜。下表早公开检查仅围绕八个家族的具名异源信号，不是另一天的来源扫描。

## 具名早公开检查

八项分别用精确题名/缩名加作者和 preprint、项目、会议或仓库检索（日期筛选只缩小命中，不作日期证据）。以下均未核得北京窗前可公开读取的同稿正文；发现明确反例时仅重开对应家族的归属与受影响判断。

| 家族 | 已核线索及限度 |
| --- | --- |
| FlexInfer | [EuroMLSys 论文原件](https://2025.euromlsys.eu/pdf/euromlsys25-38.pdf)与 v1 的会议说明匹配，会议档期晚于窗口，不能证明更早公开；聚合索引的 3 月 4 日与 v1 提交日相同，未提供独立原件。 |
| Not-Just-Scaling Laws | [同稿项目页](https://growing-ai-like-a-child.github.io/pages/notjust/)和[作者论文条目](https://nightingal3.github.io/publications/)指回同一家族，未给出早于窗口的可验证公开记录。仓库历史端点未取回；不把现页或文件日期当早发。 |
| A Little Depth Goes a Long Way | 检索命中的[索引卡片](https://latent-implicit-thinking.github.io/papers/2503.03961/)同时把 3 月 5 日列为首发和 arXiv v1 提交，链接仍指同一 arXiv 稿；未见独立早稿。[NeurIPS 正式条目](https://proceedings.neurips.cc/paper_files/paper/2025/hash/88dd7aa6979e352fda7c4952ca8eac59-Abstract-Conference.html)不能倒填本窗。 |
| Speculative MoE | 按 v1 题名及作者找早稿，命中主要回指同一 arXiv ID，未见独立的更早正文。当前默认版已改题为 Semantic Parallelism，方法描述与作者均有变化；不能把它或后续 v2 提交混作本窗证据。 |
| L1 | [作者项目](https://cmu-l3.github.io/l1/)及具名模型记录：[Max](https://huggingface.co/api/models/l3lab/L1-Qwen-1.5B-Max) `createdAt=2025-03-06T22:24:47Z`，[Exact](https://huggingface.co/api/models/l3lab/L1-Qwen-1.5B-Exact) `createdAt=2025-03-07T03:05:55Z`，转北京均在本窗。创建记录不是当时的公开权限，更不是论文首发；即使 Max 创建早于 arXiv 常规时刻，也不跨本窗边界。 |
| Predictable Scale Part I | [Step Law 项目页](https://step-law.github.io/)现页对接更新后的论文及产物，未给出窗前同稿公开证据；索引显示的 3 月 6 日不能替代公告。证据待审固定 v1 的 0.07% 主张，不能用现页、默认版数字或后开放产物倒填。 |
| SER | 具名 [ICASSP DOI 入口](https://ieeexplore.ieee.org/document/10889878)遇验证页，未核得窗前原件；2 月 17 日是 v1 提交记录。已明确贡献排除，不另开日期材料请求。 |
| ADiT | [同名代码入口](https://github.com/facebookresearch/all-atom-diffusion-transformer)指向本家族，[正式会议条目](https://proceedings.mlr.press/v267/joshi25a.html)不是早稿，[OpenReview 条目](https://openreview.net/forum?id=89QPmZjIhv)遇验证页。代码或投稿记录本身不能证明窗前公开正文；范围排除不另开日期请求。 |

## §3 准入与证据停点

以下评分是拟核命题的 §4 深度路由，不是对收益的认可。后续章节位置已从精确 v1 定位，方法与实验的证据审阅尚未完成。

| 原榜 / 精确 v1 | 独立准入判断 | 后续证据停点（未执行） |
| --- | --- | --- |
| #16 [FlexInfer](https://arxiv.org/abs/2503.03777v1) | **入，2+2+2=6**，归 `INFER-GPU-MEMORY`：外存卸载可能把容量瓶颈变成按层等 I/O；异步预取、均衡锁页和按预算保留 tensor 改变逐层搬运与常驻的选择。v1 §4.1 用限制服务器主存/CPU 模拟端侧，不能预设为 HBM 数据路径。 | [v1 §3–4](https://arxiv.org/html/2503.03777v1)：核实际介质/内存路径、各预算和可重叠段；用对应基线、吞吐单位和消融定位 12.5× 的成立条件，区分优化组合和单项贡献。 |
| #37 [Not-Just-Scaling Laws](https://arxiv.org/abs/2503.03862v1) | **入，2+2+3=7**，归 `WORLDVIEW-SCALING-LAW`：用参数量与预训练 token 拟合下游结果可能漏掉设计差异；92 个开放模型的元分析检验额外特征的增量预测价值，足以重新考虑 scale-only 模型的适用范围，不等于控制变量实验。 | [v1 §3–5](https://arxiv.org/html/2503.03862v1)：核纳入条件、家族同源泄漏、划分与检验、相对改善的分母及任务差异；没有识别依据就不采用 code 配比或 RoPE 的因果结论。 |
| #72 [A Little Depth Goes a Long Way](https://arxiv.org/abs/2503.03961v1) | **入，2+2+3=7**，归 `MODEL-TRANSFORMER-LAYER`：固定深度表述不等同于深度随长度增长；uniform 对数深度对正则语言与图连通给出构造，改变比较深度、宽度与 CoT 的方式。正则语言只支持相应表达任务，不等于真实 LLM 推理能力。 | [v1 §2、§4–7](https://arxiv.org/html/2503.03961v1)：核 uniformity、精度、宽度和复杂度假设，明确 CoT 步数/代价比较；分开证明、固定长度边界和正则语言训练实证。 |
| #305 [Speculative MoE](https://arxiv.org/abs/2503.04398v1) | **入，3+2+2=7**，按系统调度命题归 `INFER-SCHEDULING`：常规 EP all-to-all 在实际专家路由确定后搬激活；预测路由后做 token shuffling 与 expert grouping，让通信规划有前移空间。是专家并行数据搬运设计，不是猜输出 token 的 draft/verify。 | [v1 §3–5](https://arxiv.org/html/2503.04398v1)：核预测落空时实际路由/输出等价与补偿成本、负载不均，按 engine、互连、模型、负载分别评 all-to-all 字节数与端到端时延/吞吐；不把 lossless 扩写成生产保证。 |
| #436 [L1](https://arxiv.org/abs/2503.04697v1) | **入，2+2+2=6**，按训练机制归 `TRAIN-GRPO`：只在运行时截断或强制续写，并不能让生成策略主动贴合预算；LCPO 同时优化正确性与 prompt 指定的长度约束，增加策略级控制选项，不等于硬上限或 SLO 保证。 | [v1 §3–5](https://arxiv.org/html/2503.04697v1)：分清 exact 与 max 两个目标、预算/实际长度偏差和超限率；用同任务、同口径比较 S1 与准确率，等 reasoning token 不等于等端到端算力。 |
| #443 [Predictable Scale Part I](https://arxiv.org/abs/2503.04715v1) | **入，2+2+3=7**，归 `TRAIN-PRETRAINING`：常数超参或直接从小模型照搬可能不合适；网格实验将最优 LR 与参数/数据规模联系起来，batch 的拟合主要依赖数据量，并观察到平坦区，改变先验选点和补扫策略。不是普适定律。 | [v1 §3–5](https://arxiv.org/html/2503.04715v1)：核 loss 分母、网格/拟合与留出条件、0.07% 相对哪个最优、凸性/平坦区是实测范围还是理论结论，以及架构/数据变化的已测边界。 |
| #5 [Dimensional Speech Emotion Recognition](https://arxiv.org/abs/2503.03756v1) | **排除（贡献）**：部分冻结、混合精度、缓存中间表示与 LoRA 在 Wav2Vec 2.0 的单个情绪任务上给出有用配置比较，但题摘不支持新的通用缓存机制，也没有显示能改变何时应缓存/微调的可迁移失效边界。不是因为语音、小实验或有既有技术而排除。 | 不评分、不深审；仅有具体可迁移设计反证时重开。 |
| #75 [All-atom Diffusion Transformers](https://arxiv.org/abs/2503.03965v1) | **排除（范围）**：共用潜表示与生成器覆盖周期材料和非周期分子，有领域内新增机制，但其解释与比较依赖原子表示和分子/材料任务。ROADMAP 暂缓 AI for Science，不能借通用 DiT/加速关键词绕过。 | 不评分、不深审；不延伸至该科学应用线。 |

## 同榜补筛与交接

- **优先补筛 #450 [L²M v1](https://arxiv.org/abs/2503.04725v1)。** 已打开同榜最后一条 New 的精确 v1 完整题摘。它用跨区段互信息而非两点相关性约束长上下文所需历史状态的增长，并对比 Transformer/SSM；会改变对固定容量状态与显式历史的设计判断（`MODEL-LONG-CONTEXT`）。这是首批表之外的清晰 §3 线索，建议补入筛选，核清互信息估计与下界假设后再采用；未纳入上面的六项或替作者封定池。
- **定点补筛 #224 [DiffPO](https://arxiv.org/abs/2503.04240v1)、#295 [Dedicated Feedback and Edit Models](https://arxiv.org/abs/2503.04378v1)、#311 [AB-MCTS](https://arxiv.org/abs/2503.04412v1)。** 三个 v1 完整题摘已读。分别检验句级对齐模块相对逐 token 引导的成本、专训反馈/编辑器在不可验证任务中的作用、外部反馈驱动的宽度/深度分配。先核具名早公开（#311 的 workshop 不能仅凭接收说明定日）及具体对照；#295 的原榜标题不同于默认版，勿换用后者。它们不是 L1 的重复项，也不因流程名或排行榜直接入选。
- **共因与停止范围：** 没看到两项代表排除共享错误理由；其一是局部组合证据不足，其二是范围暂停。首批准入的共同风险是把摘要里的最高收益、因果解释或默认新版本当作 v1 已证命题。只对这批做了版本警示和日期边界复核；同窗有实际纠错/反证/重要修订信号的排除仍需逐项核，其他排除按来源、主题、理由分层抽检。
- 原榜补检到 #844，仅做首批 8 项和上述 New 段 4 项的题摘语义检查；未审完 Cross/Replacement，未关闭作者记录的其他具名线索。下一轮从作者实审的具体命题、精确 v1 段落/图表和对照入手，可逐项回验，不等待整日；机构覆盖、剩余准入、证据、Books 判断与实际改动的复核均未签。

## 独立证据与 Books 复核：阶段 1（两项标准审阅）

复核者：Codex（非作者）。仅复核 2025-03-08 日报（北京时间 2025-03-07 自然日）中作者声明审完的条目；承接 Darwin 的首批准入，不重跑日期、入选或来源覆盖。仅核作者结论和现有 Books，未复现实验、未改书，不作日级签收。

- [FlexInfer](../../08/README.md#flexinfer)：**Books 通过，证据待补性能口径。** [v1 §§3.2–3.5、4.1–4.3 / Fig. 4–5](https://arxiv.org/html/2503.03777v1#S4)支持绕过 OS 页缓存的 Direct I/O、默认 3 层预取窗口、跨层静态保留权重及消费后释放流式权重。Fig. 4 的 12.5× 是 Llama2-7B 在受限模拟下的 decode tokens/s 对 mmap 的上限；不是 Fig. 5 的 tensor 选择消融，也不能单独归因给均匀驻留。最小内存下均衡锁定相对不均衡仅增 9.2–11.1%；GQA 的 34B/70B 未画 Fig. 5，作者说明多数情形与 Attn-first 同选。补记 12.5× 的模型、吞吐单位和有披露的预算；缺失的盘型、权重精度、请求形状及 batch/并发标 `Not Disclosed`，或不保留该性能数字。现有 [Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级)正文确实按容量不足、每 token 读取关键路径与代价分层；CPU/SSD 固定均摊不足以改章，支持「仅报告」。
- [L1](../../08/README.md#l1)：**Books 通过，证据待补实测对照。** [v1 §3 Eq. 1–2、§4–5 Fig. 2/5、附录 A.2](https://arxiv.org/html/2503.04697v1#S3)区分 Exact 的绝对偏差扣分和 Max 的正确性乘截断线性权重（目标长度处权重 0.5；轻度超长仍得分，Max 对 exact 指令仍用 Eq. 1）。4K 训练、8K 评测是上下文上限，512/1024/2048/3600 是请求目标，不是强制产出长度。作者列出了 S1 和 Agentica-4K，却没有写出任务正确率实测对照；补 Fig. 2/§5 的一条带预算、对照与口径的结果，例如作者报数学任务 512/1024 档相对其 Agentica-24K 上的 S1 实现绝对增益约 20–25 个百分点，并保留 L1-Exact 相比无长度控制 Agentica-4K 略降、主要来自 AIME 的限制。Fig. 5 的长度指标是带符号均值偏差，不是逐样本绝对误差、越限率或尾部保证。[Ch33](../../../../../books/part-04-training-system/33-grpo.md#reasoning-cost-也是版本化的-reward-prior)明分软塑形与外部硬上限，[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#追加计算选择谁来算算多久何时停止)管逐请求终止和资源；该受限实证不改两者的分工，支持「仅报告」。

## 独立证据与 Books 复核：阶段 2（两项 scaling 深入审阅）

- [Not-Just-Scaling Laws](../../08/README.md#not-just-scaling-laws)：**Books 通过；证据待修正特征身份。** [v1 §§3.2–3.3、4、5.1 / Table 2](https://arxiv.org/html/2503.03862v1#S4)支持 92 个开源底座、XGBoost 的同 grid/同 seed 和相同切分，外层三折、内层调参，50 个 seed 的重复分割用配对检验及多重比较校正，不是未见模型家族对照。Lambada 0-shot 9.51%→6.85% 是 accuracy 预测 MAE；MathQA 约 3% 是 Brier 分数预测 MAE 的相对降幅。ANLI 的全特征误差 6.53 仍高于训练集 median baseline 5.90；不能说所有任务都胜过简单基线。§3 的全特征包含架构、披露的数据统计，以及训练完成后每个模型约 5k–10k 无上下文生成的指纹（如疑问词比例）；不是只用训练前设计变量。需纠正 §3「额外设计变量」并在 §4 标出代理及采样成本；保留非因果和仅可样本内插的边界。[Ch7](../../../../../books/part-01-worldview/07-scaling-law.md#scaling-的适用边界)实际承载架构/数据/优化 regime 变化、外推风险与独立能力验证，支持「已有覆盖」。
- [Predictable Scale Part I](../../08/README.md#predictable-scale-part-i)：**Books 通过；证据待补留出对照结果。** [v1 §§4.1.1–4.1.3、4.2.2–4.2.4、5 / Fig. 1、3–4、7–9 / Table 1](https://arxiv.org/html/2503.04715v1#S4)支持局部近最优区、固定绝对末 LR 与按峰值比例时的区位差，以及 Fig. 3 的同一网格最低 LR/BS（平滑训练 loss 2.279、验证 loss 2.038，不是数值等同）。留出 `N=1B, D=100B` 超出拟合范围，Fig. 1 是 120 个实跑 LR/BS 组合；§4.2.2 的拟合是 LR 随 N/D、BS 主要随 D 得出，并非全部固定不变。日报应写出 §4.2.4 的方向结论：Step Law 在该留出网格比所列方法更接近所测最低损失；可不录精确差额，摘要 0.07% 与 Table 1 Step Law 行 0.94‰（0.094%）不能不加说明直接合为一个数。低 D/N 的部分 MoE/recipe 切片中其他外推法给出不合理配置、甚至训练不稳，是 §5 的反侧，不能从样本内对照作普适外推。[Ch28](../../../../../books/part-04-training-system/28-pretraining.md#scaling-law-pilot-也是有预算的实验调度)确有 pilot 成本、独立 holdout、外推稳健性、loss 惩罚及失败回退小网格，支持「已有覆盖」；不是接纳该论文的默认系数。

## 独立证据与 Books 复核：阶段 3（表达力与 MoE 深入审阅）

- [A Little Depth Goes a Long Way](../../08/README.md#a-little-depth-goes-a-long-way)：**证据待写明关键条件，Books 待补直接 owner 对照。** [v1 §§2.1、4–7、附录 C–E](https://arxiv.org/html/2503.03961v1#S4)的构造用 averaging-hard attention 和 masked pre-norm；正则识别读取终止符位置，图连通另用未掩码 heads 及 `n³` 个工作位置。§4.1 明确给固定深度在有界长度上的正例；§6 的负面结论是相应模型中固定深度、多项式宽度且权重具 L-uniformity，以及固定深度的 `O(log n)` CoT 均停在相应的 `TC^0`，按任务结论仍依赖复杂度假设。不能用笼统的「特定统一性、精度」替代这些范围。Fig. 2 的 A5 实验是非 universal 模型，两组各固定一维，最长 1024，按位置 95% 后挑最好 seed；是位置任务的局部结果，不是已学到构造或位置以下全部满足 95%。日报 Ch5 链接真实，支持“行为不是机制”但不承载理论变化；应比较 `MODEL-TRANSFORMER-LAYER` [Ch17 理论可表达性与实际工作空间](../../../../../books/part-02-model/17-transformer-layer.md#理论可表达性与实际工作空间)，正文已有 uniformity、padding、算子/精度及训练与构造分界。把正则/图例保留在日报合理，不必改书；需要作者把这一理由落到该 owner。
- [Speculative MoE](../../08/README.md#speculative-moe)：**Books 通过；证据待落一条受控结果及反侧。** [v1 §§3.1–3.4、4、5.1–5.5、附录 B](https://arxiv.org/html/2503.04398v1#S3)支持 s-TS 按 token ID 或过去专家簇取设备提议、SRS 按置换 reduce/shuffle、保留真实 top-k gate 和远端 A2A，随后汇总与顺序恢复；s-EG 的离线共簇优化须兼顾负载，去重只是少搬 activation。§3.2 的 A2A 定义式和后续推导分别写 local rate 与其补集，不采用推导的通用节省百分比。Table 1 和 §5.4 都把快互连标 A、慢标 B，§5.1 慢机段内又误标 A；作者不采用拓扑倍率的处理成立。仍需至少一项结果而非仅列方法：如 Fig. 4 显示两模型开启 s-TS 方向有利，s-EG 的额外收益在 8 专家 Mixtral 明显小于 DeepSeek-V2；或 Fig. 5 同机单层真对照显示更高本地激活率，其他跳过通信的柱仅是模拟参照。Fig. 4 用 TTFT/TPOT/p90-TBT 三种门槛各取最轻输入负载时延 5×，工作负载为 Mooncake/Azure 长度重采样，不是线上 SLO；不把分组效应同打包、去重及并行配置合并成单因果。[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#moe-调度从事后搬运到预测性-working-set-control)确有预测提议、硬约束、错预测费用与静态回退，局部 collective 实现留日报，支持「仅报告」。
- **本轮合计：** 已核 6/6；作者稿截至本轮末，证据与 Books 同时通过 0/6，单独 Books 判断通过 5/6。完整的报表格式、六个日报条目、七个正文锚点均可定位，但格式不替代证据通过。补充定位：[FlexInfer v1 PDF 第 5 页 Fig. 4(a)](https://arxiv.org/pdf/2503.03777v1#page=5) 的 7B 横轴是受限主存（GB），图题的 3.8 GB / 12.72 tokens/s 是够用内存参照，不是 12.5× 对照点。Speculative MoE Fig. 5 的模拟柱只作参考，不认证性能上界。复查工作树时作者稿尚未体现上述修补，不把本笔记里的候选文字当作已落盘修复；Darwin 首批准入不重签，整日覆盖与验收未执行。

## 独立证据与 Books 复核：阶段 4（首六项修后复验）

复核者：Codex（非报告作者）。只回验 03-08 作者稿实际变更及受影响原证、现有 Books 锚点；不重签 Darwin 准入，不复跑来源或实验。

- [FlexInfer](../../08/README.md#flexinfer)：**通过。** 作者删去了 12.5×，保留受限 CPU 解码证据。实际读 [v1 PDF Fig. 5](https://arxiv.org/pdf/2503.03777v1#page=6)：7B/13B 最小内存档的保留启发式差额小，7B 对 Attn-first 略负；不是 §4.3 中 Fig. 4 的均衡对非均衡锁定对照。GQA 同选是作者解释，不是 Fig. 5 新数据。Ch54 原有处置不变。
- [Not-Just-Scaling Laws](../../08/README.md#not-just-scaling-laws)：**通过。** §3–4 已分开设计变量与训练后约 5k–10k 次生成的指纹和采样成本；补 ANLI 对训练中位数基线反例，准确率与 Brier 的预测 MAE 分开。Ch7「已有覆盖」不变。
- [A Little Depth Goes a Long Way](../../08/README.md#a-little-depth-goes-a-long-way)：**通过。** §4 已列 §2.1 的算子和 §4.1 的有界长度正例，以及 §6 的多项式宽度与对数 CoT 限制；Fig. 2 的 95% 位置阈值和 best seed 边界保留。已核到 Ch17「理论可表达性与实际工作空间」真实小节，Ch5 只辅助机制判定；「仅报告」成立。
- [Speculative MoE](../../08/README.md#speculative-moe)：**通过。** Fig. 4 现有 s-TS 正向比较与 Mixtral 的 s-EG 小幅增益反侧，仍不采用冲突拓扑倍率；保留实际 gate、通信包及去重共同成本，Ch56「仅报告」成立。
- [L1](../../08/README.md#l1)：**通过。** §4 写出 Fig. 2 的 512/1024 目标档、S1 所用底座、准确率百分点及 Agentica-4K/AIME 反侧；Fig. 5 改成可抵消的带符号均值，不签尾部或运行时硬预算。Ch33 和推理执行分工不变。
- [Predictable Scale Part I](../../08/README.md#predictable-scale-part-i)：**通过。** §4 含留出网格的实测相对方向、低 D/N 的反侧，不采用冲突差额、不称未知全局最优。Ch28「已有覆盖」不变。

**本批证据与 Books 同时通过 6/6。** 这是修后批次结论，替代上阶段的临时计数；不代表剩余候选、来源或整日通过。未改报告或 Books。

## 独立证据与 Books 复核：阶段 5（L²M）

- [L²M](../../08/README.md#l²m)：**准入与深入证据通过，3+2+3=8；Ch22 限域整合的写前判断通过。** 复用本轮此前实开的原榜 New #450 及 v1 身份，不把提交日写作公告日。核 [精确 v1 §§4.3–4.4、5.1–5.2、6 及附录 C](https://arxiv.org/html/2503.04725v1#S5)：Def. 5.1 的 `Z` 是当前 token 之前能够刻画整段未来条件分布的最小历史状态。Thm. 5.2/Eq. 11 对有限字母表、有限精度状态给出 `I_q(X;Y) ≤ H_q(Z,X_last) ≤ H_q(Z) + log|V|`；固定每维可存比特与词表才可把容量换成状态维数的增长率。Thm. 5.4 要求模型族在各长度匹配数据的 bipartite MI，所得是必要条件，不是匹配整分布、学得机制、实现精确检索或获得特定 HBM/SLO 的充分条件。附录 C 支持稠密 causal KV 随长增长、纯固定模型递推摘要不随长增长；稀疏、混合和外部历史须重数实际可供未来访问的通道。附录 D 的连续证明带额外假设，本次不采用。
- **实验边界已核。** §4.3 Fig. 2 是 PG19/Wikipedia 的模型辅助直接估计（含 BOS 偏差修正）及置换 vCLUB，近似模型失配时不保证上界；§4.4 Fig. 3 两个合成高斯族有同样两点衰减而整段 MI 分别呈幂律与对数，不能用一条两点曲线估容量。§6 Fig. 4 是有真条件分布的合成 KL，长序列的较小 Mamba/Mamba2 退化；Fig. 5 是从头训练于 4096-token PG19 的位置 NLL，GPT2-125M 与 Mamba-130M 的早/晚段结果和较大 Mamba-790M 后段追平的反侧均成立。NLL 不提供真实 KL，也不提供同墙钟或同服务预算胜负。作者稿未采通用指数，证据边界符合。
- **直接 owner 比差。** [Ch22 历史容量、读取竞争与任务利用](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用)下的「长上下文容量必须同时声明计算、状态与读取合同」已有限精度下的 worst-case exact recall 三方约束；[压缩历史小节](../../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)也已有固定 state 的有损压缩与显式 K/V 区别。前者是最坏情形的回读正确性，后者是表示结构；都没有把**指定数据分布、整段生成目标、有限状态信息通道**联系成必要量。只建议贴在前者后，保留边界 token、有限精度、按整段而非两点衡量、不够则改容量或明确放松生成目标；不改其他架构/调度规则，不引入论文拟合指数或架构排名。作者行当前仍列「暂缓」，本条不是改书或写后签收。

## 独立证据与 Books 复核：阶段 6（FuseChat-3.0 与 ADOR）

两项单独核窗内 arXiv 事件：精确 v1 提交分别为 03-06 09:03:36Z、09:35:29Z，按适用日程最早公告均为 03-07 01:00Z；精确 DOI 的 `arxiv.content`/`findable` `registered` 分别为 [03:05:09Z](https://api.datacite.org/dois/10.48550/arXiv.2503.04222)、[03:05:52Z](https://api.datacite.org/dois/10.48550/arXiv.2503.04253)，约束区间同落北京 03-07。这不是单篇实发时刻，也没有重新扫描原榜。

- [FuseChat-3.0](../../08/README.md#fusechat-30)：**准入 2+2+2=6，「仅报告」通过；作者稿待改来源范围。** [精确 v1 §§3.2–3.3、4.2 Eq. 5、5.2–5.4](https://arxiv.org/html/2503.04222v1#S3)用四个主要来源；数学额外纳入 Llama-3.1-405B-Instruct 与 Qwen-2.5-Math-72B-Instruct，而中文只用 Qwen-2.5-72B-Instruct、只进 SFT。作者当前写「用四个来源模型生成候选」而未限为主要来源，补这项例外即可。数学正确性是抽取答案与 gold 比较，RM 仍提供排序；代码还要静态检查及测试，全部失败不造 pair。LN-DPO 对正负回答各自的 policy/reference log-ratio 按长度归一，不移除 reference。Table 3 的 Llama-3.1-8B 聚合 43.2→47.3，GPQA 37.9→34.9；Fig. 4 同基座 LN-DPO 47.3 对 vanilla 46.2，不是同教师对跨教师消融。Fig. 4 的 base 42.6 不等 Table 3 的 40.5，不合并；Tülu 对照的数据、评分器、训练阶段均不同，不写独立因果或总成本优势。[Ch34 的配对选择](../../../../../books/part-04-training-system/34-dpo.md#preference-pair-选择是实验设计不只是数据量选择)已区分带来源的 pair 资格与目标函数；本例不改变该边界。
- [ADOR](../../08/README.md#ador)：**准入 2+2+2=6，「仅报告」通过；作者稿待补一个模拟结果。** [精确 v1 §§IV-E、V-D、VI-A–B / Fig. 8、15 / Table III](https://arxiv.org/html/2503.04253v1#S4)支持小负载 GEMV 的 MAC tree 占用 DRAM 时，仅在阵列所需 KV 位于片上全局存储时重叠，否则等候；高负载走两单元的 GEMM 编译分工。Poisson 与长度数据是请求模拟，面积靠扩展成本模型。Table III 给 ADOR 1 lane，§VI-A 写 16 lanes，且各基线带宽、存储与阵列不一致，故不采用倍率、面积优势或真实生产 SLO。稿件已列对照设置，尚未写收益或不收益的实测/模拟观察；足够的限域补法是 Fig. 15 的 batch 16 时接近 A100、增大 batch 后模拟 TBT 相对改善，明确只是模型输出且不作同硬件单因果。现有 [Ch55 的同池分时或分区](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)已要求对共享内存、互连及阶段干扰计费，硬件构造不改现章运行时选择。

## 独立证据与 Books 复核：阶段 7（两项修后复验与 L²M 完整 PRE）

- [FuseChat-3.0](../../08/README.md#fusechat-30)：**修后通过。** 实盘已改为四个主要来源，并列数学另补的两个、RM 排序和中文只由指定一个模型产生且只用于 SFT。保留 GPQA 反侧和 LN-DPO 对照不识别同教师采对因果；Ch34「仅报告」通过。
- [ADOR](../../08/README.md#ador)：**修后通过。** 实盘已补 Fig. 15 的 batch 16 近 A100、较大 batch 模拟 TBT 改善；保留非实测、非匹配硬件隔离、lane 冲突及不采倍率，符合 v1 §VI-B。Ch55「仅报告」通过。
- **L²M 单段 PRE：通过限域文字与位置，以固定词表、固定每维有限精度解释容量增长。** 实读 [Ch22](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) 当前段肩：放在 `SF-2026-ARXIV-2605-05066` 的 worst-case exact recall 三方约束段后，下一段「表示一个语言需要多少模型描述」之前。前段是最坏情况回读，用户供审段转入指定数据分布的整段预测及必要容量，下一段另述模型描述长度、计算与验证；三者不混用。供审段完整保留 `X,Y,Z,x_last`、模型分布、DPI、整段而非两点、必要非充分、实际可读历史及费用；唯一可明确的小调整是把「同精度」写成「固定词表且每维精度固定」，避免把边界 token 的 `log|V|` 漏当常数前提。仅批准这一段及该插入点，不触其他段、其他日期书稿，无写入或 POST。

## 独立证据与 Books 复核：阶段 8（LoLCATs 精确修订）

- [LoLCATs v3](../../08/README.md#lolcats-v3)：**修订深入证据通过；Books 结论建议「已有覆盖」，只保日报实例。** 本日 #633 是 Replacement，原身份不重计；[版本史](https://arxiv.org/abs/2410.10254v3)的 03-05 21:57:04Z 是 v3 提交，不替代 03-07 已记公告归属。只对读本次采用的两段，不声称这是完整版本 diff。[v2 附录 A.1、B.2](https://arxiv.org/html/2410.10254v2#A2.SS2)已有局部窗口 + 远端线性读、attention transfer 后 LoRA、Alpaca/RedPajama 与有效样本长度研究；v2 未见 passkey，并非 v3 首次提出转换法。
- [v3 B.2 / Table 12](https://arxiv.org/html/2410.10254v3#A2.SS2)：Llama 3 8B 留 0–15 层的全 softmax attention，后半为滑窗加线性注意力；仅迁移、20M tokens 的 MMLU 65.8，参照原模型 66.6 和全转换 + LoRA、40M 的 52.8。改层分配同时改阶段与训练量，不认证层位因果；保留层继续有随长增长的显式历史。 [v3 B.5.2 / Table 21、Fig. 11](https://arxiv.org/html/2410.10254v3#A2.SS5.SSS2)：同为约 8K 训练长度，packed Alpaca 线性化在 8,192 的十桶全零；换 10k 同类合成检索样本做两阶段，两者超参沿用同表但数据与构成不同，在该生成器十桶全对。未线性化的 Alpaca-LoRA 对照已可回取；图 11 的 10,240 档只有该非线性化模型仍可检索。不是自然文档回读、任意任务或等训练费用的证明。
- [Ch22 的固定状态读取](../../../../../books/part-02-model/22-long-context.md#fixed-state-recall-要分解-transitionconvolution-与-interference)具体要求区分 padded length 与真实依赖支持、独立核插入位置及训练配方，已有合成 needle 迁移失效的反例；[Hybrid 与迁移](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)明确局部保留 full Attention 的显式 KV 与有损 state 共驻，不能把局部转换写成全模型固定容量。二者已承载这次修订能支持的决定，作者可将待比差换成 `MODEL-LONG-CONTEXT` 已有覆盖并指正文，无 Books 新写入建议。保留新表为窄实证，与 L²M 的理论 PRE 分开。

## 机构边界与代表排除（定点补查）

- [OpenAI News RSS](https://openai.com/news/rss.xml)按北京日期解析，紧邻为 03-06 17:00 Factory、03-07 16:00 Nubank、03-10 18:00 reasoning monitoring。实读 [Nubank 原文](https://openai.com/index/nubank/)：是企业检索、GPT-4o 客服及有限轮后转人工的使用组合，未披露新的检索/执行契约或可归因对照，不采案例百分比；该 RSS 不代表其历史 Research 全档，本轮没有重新恢复 Research 快照。
- [Qwen Blog p3](https://qwenlm.github.io/blog/page/3/)旧档 03-24 Qwen2.5-VL-32B 到 03-06 QwQ-32B；另实读 [03-07 具名 README diff](https://huggingface.co/Qwen/QwQ-32B/commit/b6306e1ddff8bc0d2cd2b50011968d6257039e13)，仅 Bibliography 的标题/作者/标识等引用变更，不是权重或服务合同修订。
- [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 03-10 TIPS／03-05 KiVA 相邻；[Google Research 3 月 Blog](https://research.google/blog/2025/03/) 03-18／03-06 AMIE 相邻，不能替代 Research 论文年目录。[Kimi Blog](https://platform.kimi.com/blog) 04-07 定价／03-03 Muon 相邻，只限这个目录。
- [NVIDIA 官方 AF2](https://research.nvidia.com/labs/adlr/AF2/)页面明示 02-13，确有同家族、AudioSkills、LongAudio 与最长五分钟的披露；不据今天的链接证明那天已放所有 checkpoint，也不把本窗 PDF 再计首发。

截至该批：十项证据已复核通过；八项证据与原 Books 处置已闭合，LoLCATs 已有覆盖待作者同步，L²M 仅 PRE、未写书未 POST。机构项仅上列样本和已读边界，非全量、非零遗漏、非日级签收；未访问混元、未用 Catchup。

## 独立证据与 Books 复核：阶段 9（L²M 实际 POST）

- **L²M POST 通过。** 非作者实读 `MODEL-LONG-CONTEXT` [Ch22 的实际单段](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)（复核时第 155 行）。段中从「在模型分布 `q` 中，后半段只经 `(Z, x_last)` 接收过去」得到两段互信息不超过 `H_q(Z,x_last)`；实际已补「在固定词表且每维精度固定时」，只对要求匹配数据整段互信息的模型族提出容量必要条件，不把两点相关性、显存、任务正确率或状态可学性代入该定理。段末保留实际可读历史、任务验收、存取成本和放宽目标选项。精确 v1 §5.1 链接和 `SF-2025-ARXIV-2503-04725` 标记落在同一段。
- **上下段及变更范围通过。** 新段紧接 `SF-2026-ARXIV-2605-05066` 的最坏情况精确回读约束，下一段仍为「表示一个语言需要多少模型描述」及其源标记；两邻段与其标记相对 index、HEAD 均逐字节不变。L²M 的 hunk 只有一个新增正文段及一个空行，无删除，章节只匹配一次该 source-family。未把 Ch22 其他并行 hunks 纳入或签收；本 reviewer 未改书、未暂存。
- **LoLCATs 同步已核。** 日报候选行已标 `MODEL-LONG-CONTEXT`「已有覆盖」并指真实的 Ch22 混合状态小节；证据段明确 8,192 同分布恢复不跨到 10,240，留日报、不新增书段。此处置与 L²M 的写后复核独立。

截至本轮，已复核的十项证据与 Books 处置均通过各自范围；L²M 的报告行和相关叙述仍由作者自行同步。未复核或签收整日覆盖，也不代替作者自读。

## 机构来源独立定点复核（北京时间 2025-03-07）

非作者续核 [日报 §2](../../08/README.md#2-来源覆盖) 与 [作者实际停止点](./DISCOVERY.md#机构先导查询)。已重读十项正文与现有回执，不重做 L²M POST，不移动候选日期。本节签的是具体来源范围或具名事件，非全日签收。

- **Meta / FAIR：Engineering 切片可闭；Blog p6 仍受阻。** 实读 [Engineering AI Research p2](https://engineering.fb.com/category/ai-research/page/2/) 有 04-29 与 03-04 Ray-Ban 技术条目相邻，足以核该分类跨窗，不代 FAIR 论文索引或 AI Blog。作者存有 Publication p9 的 03-13／02-28 邻段与 Blog p5 结果；本轮对官方 Publication p9 的独立读取未返回正文，不把作者这两路记录写成独立全文。p6 的验证页沿用作者实录，本轮没有重试、绕过或用别的路由代查 p6；只有可直接读的官方历史目录或具名作者原件才定点重开。不能用任何已通过子入口给整个来源签零。
- **智谱 GLM：CogView4 邻窗与一项实际纠错的去重可闭；Research 来源整体未闭。** 实读 [CogView4 官方 Project Updates](https://github.com/zai-org/CogView4#project-updates) 的 03-04 diffusers 版／03-24 CogKit，两者均窗外，只限该项目。按 UTC 03-06～09 定点取 GLM-4 main 的近窗记录：03-07 04:10:14Z 的 [`f29b496`](https://github.com/zai-org/GLM-4/commit/f29b496fd2a990a36a413a51a281cacf73b672cd) 只改 README 行尾空白；04:13:04Z 的 [`a3e59fb`](https://github.com/zai-org/GLM-4/commit/a3e59fb9ab1f5591daf5bc10524c2d94cb95e150) 相对第一父有评测切片变化：改用用户角色边界，从当前 assistant 起点取预期输出，而非取此前对话段。实读完整文件 diff 与两父关系；[公开 PR #719](https://github.com/zai-org/GLM-4/pull/719) 的原合并为 02-21 01:56:55Z（`ec6e439`），与 03-07 merge 的该文件 blob 均为 `3ee7dc6c770d0f5396017d4dedd3358bb86ff7b6`，因此这是同一较早公开的评测变更，不当成本窗新增或新的 correctness 结果。未运行模型。官方里程碑的 AutoGLM Rumination 只有 3 月，Research 与 New Released 当前表也不能定位本窗日级目录；后续仅补该历史边界或具名官方发布，不能用此两库代表全部 GLM。
- **Meta 补核 p5：这一页通过，不改变 p6 状态。** 后续直读 [AI Blog p5](https://ai.meta.com/blog/?page=5) 的可见日期卡，03-12 后仍出现 03-26/03-18，然后到 03-06／03-05／02-12，证实列表不是按日期单调排列。只签这一页内容，Publication p9 不重复尝试，p6 不重试。
- **Google Research：两路邻窗可闭，论文目录仍未完成。** [Research 三月 Blog](https://research.google/blog/2025/03/) 可读全月七条，03-18 与 03-06 AMIE 临窗；[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 沿用已直接核的 TIPS／KiVA 邻条。另实际读取 [Research Publications](https://research.google/pubs/) 普通列表以及 `search=language model&page=2&year=2025` 返回的第二页：显示第 16–30 条，共 319，2025 checkbox 未选中；排序只有年份，不能把该计数当作者的年度子集，更不能当 03-07 命中数。这里停于验证筛选口径与示例卡，不签未读分页或论文正文。正常的年度主题筛选是否正确及具体条目的公开日仍可定点核；若只能得到年份，需同期带日级的官方目录或具名作者原件。两条已过子入口不能补全论文来源。
- **百度文心：具名首发日期排除可闭，历史技术目录不可闭。** 旧 [技术博客](https://ernie.baidu.com/blog/zh/)不展示同期日期段；[现 Research 列表](https://ernie.baidu.com/research/)的可读旧侧到 06-30 开源；[百度署名 03-16 通稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)明确当日公布 4.5/X1 两项，[百度季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)只精确到 3 月。可以排除这两个具名发布，不把后出的 4.5 报告、官仓或新主页当作旧博客的 03-07 日级目录。下一步只认目标日前后带日期的可读旧目录或具名原始发布。
- **MiniMax：具名事件可闭，历史技术来源不可闭。** 实读 [Director 发布正文](https://www.minimax.io/news/01-director)标 03-03、内容为 T2V/I2V 摄像控制；[同站 MCP 公告](https://www.minimax.io/news/minimax-mcp)标 04-14。两者不是连续目录。现 [英文 Research](https://www.minimax.io/blog)旧侧到 2025-10，[中文 Research](https://www.minimaxi.com/blog)可见 2025-10 接 01-15 MiniMax-01，是精选而非完整日档；[Agent 技术博客](https://agent.minimax.io/docs/techblog)可见目录止于 2026-09-19。尝试旧中文 News 归档未取得可读日期卡，不将当前英文/中文列表、Agent 博客或 MiniMax-01 仓库推广到 03-07 的视频、语音或模型面。可接受同窗技术目录、原始 release log 或具名官方原件。
- **Anthropic 附带核一段：** [Claude Platform 日志](https://platform.claude.com/docs/en/release-notes/overview#march-31-2025)可见 03-31 SDK／02-27 files/tools 相邻；只签发布日志这一段，未替作者签 Engineering 历史快照和其余子入口。Moonshot 与其他作者在途来源不重做；混元停查，不用 Catchup。

## 三项候选修订独立复核（Helix / HELMET / Swift）

回到同日 [保存的官方 CS 原榜](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)定点取精确 ID，原榜 HTML 分别直链 Helix v2、HELMET v3、Swift v2。按北京 03-07 的 Replacement 处理，不按旧首发重新计数。未重审旧十项。

- [Helix v2](../../08/README.md#helix-v2)：**修订证据与「仅报告」通过。** [v1 §3.4](https://arxiv.org/html/2406.01566v1#S3.SS4)已经有启发式 warm-start、总算力上界以及 LP 取整会让路径边失效；[v2 §§4.5–4.6](https://arxiv.org/html/2406.01566v2#S4.SS5)保留这套边界。新增可采用的是 [v2 §6.9 Fig. 12](https://arxiv.org/html/2406.01566v2#S6.SS9)：LLaMA 30B、4 L4 与 6 T4 机器的单例，Gurobi 小于 5 分钟出现后来证明最优的 incumbent，大于 1 小时上界才收紧到可证最优。不把前者写成当时有证书或首个可行解，不把图上 MILP objective 当实测服务吞吐。§6.9 未披露该次求解的 CPU/线程，不能用 GPU 拓扑替求解主机，报告若列复现条件宜标未披露。[Ch56 配置搜索](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从逐配置压测到校准后的配置搜索)已有候选、真实硅片验收、配置与工作负载绑定；不新增早停阈值或生产机制。
- [HELMET v3](../../08/README.md#helmet-v3)：**修订差额待修；Ch22「已有覆盖」通过。** 实读 [v2 A.1 和 Table 8](https://arxiv.org/html/2410.02694v2#A1.SS1)：T5 已是四榜 128K 对照，T6 已复跑原 ∞Bench，T7 已把 ∞Bench 的 MC/QA 放进 HELMET 评价，T8 已有三个 seed 的 0/2-shot。v3 [A.1 T5–9](https://arxiv.org/html/2410.02694v3#A1.SS1)可比的明确新证据是 T9 的 11 模型并列排名，加上 T8 的不确定性呈现；不是新做全部跨榜或 few-shot 实验。T9 的 Llama-3.2-3B-Instruct 在这 11 个对象里为 HELMET 第 5／∞Bench 第 8；同组总分不在同一测量量表，模板／后处理／任务覆盖随榜变。2-shot 并非单调，例如 T8 中 GPT-4o-05 的 JSON KV 反降。请改 §3「及示范消融」及 §4「Tables 5–9 新给」，明确旧表作背景、新排名才是本窗差额。[Ch22 Effective utilization](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)已有 prompt、任务、位置、成功指标分别验收，不因这张表改章。
- [Swift v2](../../08/README.md#swift-v2)：**重要修订和「仅报告」方向通过；报告性能口径待补。** [v1](https://arxiv.org/html/2410.06916v1)已有同骨干跳层、random/interval BO、verifier 和域漂移；[v2 D.4 Fig. 11 / Table 12](https://arxiv.org/html/2410.06916v2#A4.SS4)才增加相近时间 Self-SD 对照，原版/加 dynamic verification 为 155 s、0.97×/1.17×，Swift 116 s、1.56×；另减为一条 8 token 搜索样本的 Self-SD_c 是 199 s、1.04×/1.22×，不是相同工作量。Table 12 单列优化耗时和 greedy 加速，但表注没有明确每行 speedup 是否排除优化时间，宜在 §4 改为「表中分别报告」而不推定「完成搜索后」。若保留倍率，补 §5.1 的 vanilla AR 分母及 [B.1–B.2](https://arxiv.org/html/2410.06916v2#A2) 的 CNN/DM 1-shot、生成上限 64、batch 1 与作者声明的 RTX A6000 平台；D.4 单行卡数分配、精度和输入形状未给出则标未披露，或删倍率只留方向。不要挪用 Figs. 6/11 的总体走势为各 Table 12 行重建测量协议。[Ch48 实际成本](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)已有实际工作窗、接受与部署开销；原「草稿模型和目标模型」链接也通，但支持的是验证分权，建议成本处同时指此节。

## 四项具名修订排除复核

独立取 [同日原榜](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)实际页头 Friday, 7 March 2025 及 Replacement 分段；四个 ID 均在该段。实际核对 [作者列出的四项](./DISCOVERY.md#本窗具名修订停止点)对应的新旧版本及所涉证据，不逐读剩余 333 个 Replacement，也不假称把其他命中都关闭。

- **#682 Maze world models：维持排除。** [v1 §4 / Figs. 8–9、App. D.1](https://arxiv.org/html/2412.11867v1#S4) 对 [v2 同部位](https://arxiv.org/html/2412.11867v2#S4)：每连接 200 个示例、在分号位将 SAE 特征改为样本最大值或零、正反不对称及 Stan 的长度混杂均已有；D.1 的固定 10／0 对照也不是 v2 新增。v2 引言精炼表述不变更该实验证据，不用其 maze 外推人类或安全保证。
- **#715 Masked Diffusion：维持排除。** [v1 §4.1](https://arxiv.org/html/2502.06768v1#S4.SS1)／[v2 §4.1](https://arxiv.org/html/2502.06768v2#S4.SS1) 都按最大概率或 top-2 概率差选下一批揭掩位置，不是在词表里换采样；对照 §4.2 的 Sudoku、Zebra 与 hard set 两版对应行相同。引用变化未改公式、评估或本日采用条件。
- **#777 ChunkFlow：维持排除。** [v1 §§4、6.2](https://arxiv.org/html/2503.02356v1#S4) 对 [v2 同部位](https://arxiv.org/html/2503.02356v2#S4)：依赖 chunk 的前向顺序、反向次序、KV 与梯度依赖、`N>K` 的重算和 state-aware 1F1B 都保留。Qwen2.5 32K/256K、Megatron 尽量无 OOM 的对照配置及选择性重算口径不改，最高倍率未见本窗新设定。只关 v2 修订，不重开原事件或签算法性能。
- **#781 Union of Experts：维持排除。** 直接对读 [v1 PDF Abstract、Table I](https://arxiv.org/pdf/2503.02495v1) 与 [v2 同表](https://arxiv.org/pdf/2503.02495v2)：摘要计数由 three 到 four，但两版都已有 (1)–(4)，attention/MLP 分解与选择不变；Table I 的 PPL/TFLOPs 降向箭头去掉，Wikitext-103／One Billion Word 的同模型行（包括 Ours 24.09/1.74、24.52/4.53）不变。是计数/标注更正，不签新机制、部署算效或其他未读附录。

## 来源补项与日级停点

- **Moonshot：约定的 Blog＋具名仓库切片通过。** 复用已独立读取的 Kimi 官方 Blog 04-07／03-03 邻条，连同作者记录的 Moonlight 与模型卡邻段；另外本轮直接完整读取 [`cb93b48.patch`](https://github.com/MoonshotAI/MoBA/commit/cb93b4825ba276b3d3d27a8f8e55532e689de102.patch)及 [`61e456b.patch`](https://github.com/MoonshotAI/MoBA/commit/61e456bc956c5a25fd9c84e5496b661329cb1b72.patch)，返回 86 行测试脚本新增及 2 行删除。前者实际用随机 BF16 Q/K/V 比 varlen causal FlashAttention 与 MoBA 的 forward+backward，并非 docstring 的 v3/v4；只给计时方法无实测。后者同步删除重复返回和对应解包，不改索引、mask、路由或调用入口。两条具名排除通过，未运行代码、未用空 Releases 证明完整性，不签其余历史提交。
- **Google Research 补实筛选。** [正确的年度主题输入是 `category=2025&search=language+model`](https://research.google/pubs/?category=2025&search=language+model)，2025 checkbox 已选，实际首末页是 1–15／31–38 of 38，抽核 23 张卡无日级字段。这进一步核实作者年度数量不是日级命中；未读中页和其余主题整段，不能闭合 Research publications。最小后续是对具名相关卡找日级原件，或找到同期可读的带日期主题目录，不必把 38 或各关键词合并来逐篇深审。
- **本轮日级验收：未通过。** 原十项及 L²M POST 复用，三新增中 Helix 通过、HELMET 与 Swift 待报告上述口径修正；四个带修订信号的排除 4/4 通过，Moonshot 两具名 patch 排除 2/2 通过。Meta p6 继续按验证屏障保留，不重试；Google Research、智谱、百度、MiniMax 的命名事件或子目录可关闭，尚欠历史范围，不能给零命中或整源通过。作者未另给先前具名 `#224/#295/#311` 的去重/筛选终点，须确认是否仍在主线，若是只核这三条，不回到 230/337 全量队列。最小可执行工作是修两处报告证据口径、同步三条具名筛选处置和上述来源可用日级边界；真正无可读原件的来源才在 §5 隔离成外部保留项。未签未读材料、未扩大到别日。

### 两处实盘修后复验

- **HELMET 通过。** 重新读取日报 §3、§4：作者已把 v2 T5–8（含 0/2-shot）移回旧版背景，v3 新增只采用 T9 的 11 模型并列排名和 5／8 的实际位置，并保留跨榜量表、提示和任务变化及 T8 非单调反例。Ch22 链接正常，「已有覆盖」通过。
- **Swift 通过。** 实际 §4 已写 Table 12 分别报告两种读数、逐行是否扣除调优不明，去掉所有具体倍率和由此推算冷启动／回本点，仍保留 LLaMA-2-13B、CNN/DM、batch 1 greedy 及缩短搜索样本不等于同工作量。Ch48 验证分权和真实成本两锚点均有，维持「仅报告」。

更新后的候选证据与 Books 处置 **13/13 通过各自范围**，四项具名排除及 Moonshot 两 patch 结论不变；上段两项稿件修正已完成。**日级仍未通过**：最小余项仅为机构的日级边界或真实外部保留、以及本记录早期三条具名线索 `#224/#295/#311` 的处置；不要求重扫全部条目。候选、来源状态与 §6 的日报同步由作者处理。

## 03-08 终稿前日期与来源语义复核

- **本窗日期 13/13 通过。** 在 [Friday, 7 March 2025 官方原榜快照](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)重新按日报候选 ID 逐条定位，九项属于 New，LoLCATs、Helix、HELMET、Swift 四项属于 Replacement；只签各自北京时间 03-07 的 arXiv 公开事件，不把替换重计为首发，不以提交日或快照时刻当实发时刻。核最新实际报告：HELMET 的旧 T5–8／新 T9 和第 5／8 名、Swift 只保两个读数的方向且不推逐行扣费，Helix 已把 LP 反侧归 v1 并注明本次求解 CPU/线程未披露。三项实际作者修正均通过，原十项证据、Books、L²M POST、四项修订排除和两项 Moonshot patch 回执沿用。
- **六项限制可作为终态保留，不作为来源覆盖通过。** 独立用 `category=2025` 核 [Google Research 年度查询](https://research.google/pubs/?category=2025&search=language+model)四组八页：language model 15/15/8、agent 15/15/10、multimodal 14、inference 11。数量是年目录结果（可相互重叠）；分页卡片无可用于本窗的日级字段。还按 [作者的历史限制记录](./DISCOVERY.md#四个机构来源的历史限制) 中七个具名 arXiv ID 匹配同日原榜，均无同 ID 条目；此检查不证明其他发布渠道无事件。智谱 Research、旧 ERNIE 博客、MiniMax 英文 Research 的三个精确 CDX URL 本轮最终均返回 HTTP 200、正文零字节；只表示这三个索引查询无成功快照记录，不否定曾有发布。沿用此前的现站、具名原件和历史不足结果；不重试或绕过 Meta p6，混元仅在用户解除暂停后重开。六项均已具 reopen 条件；不能参与正面证据、Books 或无遗漏推断。
- **日级结论：未通过。** 当前 [作者稿及其来源记载](../../08/README.md#5-缺口与下一步)尚无 `#224 DiffPO / #295 Dedicated Feedback and Edit Models / #311 AB-MCTS` 的实际准入或排除记录；本轮重新按 ID 核实三项都在 New 段，不能用机构外部缺口或此前 13 项通过代替它们的筛选。最小可执行事项仅为这三条：按完整精确 v1 题摘和必要对照给出具名处置，有早公开信号先定位可核原件；不必扩扫 230 个标题位置或 337 个 Replacement。最终同步时，作者再将 §1／§6 已签数量从十改为十三（或按完成后的实际候选数），§5 明写「终态保留项」、不用于正面证据及定点重开条件；目前不改日级状态、不代作者签收。

## 最后三项与全日合同复核

- **#224 DiffPO（6）：准入和「仅报告」通过，§4 待修证据归属。** 读 [v1 §2.3–2.5 与 §3 的三个表](https://arxiv.org/html/2503.04240v1#S3)：同题异模型答复经 ArmoRM 构造轨迹，consistency loss 对齐高分目标，另保留 AR loss；先生成后改写，分块时块内并行、块间顺序。Table 3 用 Llama-3-SFT 基础模型与 DiffPO-8B，将块长 32 改到 256 时 AE2 LC 33.54→36.24、表列用时 3,471→7,520 秒；不能当端到端同 SLO 服务对照。当前 [日报 §4](../../08/README.md#diffpo) 把 MT-Bench 逐轮反例归给 Table 1；该表只列平均分。改为 **Table 2 的 Qwen2.5-7B-Instruct 加 DiffPO-2B，第一轮 7.11→7.01，均分 7.03→6.67**。另读 [Ch24 原联合分布条件](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#为什么-autoregressive-是合理起点)；此法是学得的后置改写，而不是保持原分布的验证，不必入书。
- **#295 Dedicated Feedback and Edit Models（6）：准入和「仅报告」通过，§4 待修消融对照。** 读 [v1 §2–3、§5 Table 4 与 §6](https://arxiv.org/html/2503.04378v1#S5)：不同标注池先给反馈再修订，专训 SFT 模型，编辑器另加 RL；初答样本、反馈、编辑候选三轴分别扩展。当前 [日报 §4](../../08/README.md#dedicated-feedback-and-edit-models) 的 62.8／87.0 是含 RL 的完整分支，数字真实但混入 RL 变化；原件判断有无反馈用同为无 RL 的 `Feedback + Edit w/o RL` 和 `Edit w/o Feedback` 两行。应写「同一 Nemotron 初答模型下，无反馈编辑的 AE2 LC 67.4 对 64.4，Arena Hard 84.5 对 86.4；去反馈也改了编辑提示，表内输出长度不同，指标差不能外推到通用效果或实际延迟」。不要说两行初答模型或同一列评审协议不同；费用宜写标注轨迹、过滤、编辑与排序，不把它当成工具验证实验。[Ch80 的独立性与可见信息](../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息)不把诊断文本或 RM 排名当最终独立证据，当前不新增固定流程。
- **#311 AB-MCTS（7）：准入和「仅报告」通过，§4 待修两个算法分支的动作层级。** 读 [v1 §3–4](https://arxiv.org/html/2503.04412v1#S4)、[§5.1–5.2、Figs. 4–5](https://arxiv.org/html/2503.04412v1#S5)。当前 [日报 §4](../../08/README.md#ab-mcts) 开头把 `GEN` 和现有子节点一层并列写成整个系列；这是 **M** 的实现，**A** 先对 `GEN` 与聚合的 `CONT` 做 Thompson 抽样，选 `CONT` 后再抽样挑一个现有子节点。Beta 的连续得分更新属于 **A 的 Beta 分支**，不等后验校准。Fig. 4 的 Code Contest 是公开测试打分、隐藏测试末验的 Pass@1；128／512 分别是两模型的完整解 API 调用上限，不是等成本。Fig. 5 三个低复杂度 MLE-Bench 任务按验证集选解、测试集报告，Pizza 的 M 末段略低于 repeated sampling。外部得分质量、计算费用和末验职责都应保留。[Ch79 的边际信息预算](../../../../books/part-07-agent/79-planning.md#rollout-预算应投向边际信息而不是均匀扩树)与紧邻的独立末验已容纳判断，两个动作模型是有限实现对照，不批准通用分配规则。
- **日期与来源终态：通过本窗公开事件语义，不签全球首发。** 复用本记录此前在 [03-07 官方原榜快照](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new) 已核三项均在 New 段的定位；三项按本窗 arXiv 公告记 03-07。[FM-Wild 主办方](https://fm-wild-community.github.io/)列 04-27 举办、03-05 AoE 为通知，二者都不为 AB-MCTS 同版正文定日，也不为 DiffPO 定日。核 [§2 源表](../../08/README.md#2-来源覆盖)与 [§5](../../08/README.md#5-缺口与下一步)：目标 OpenReview 入口按作者实记列受阻，本轮没有访问或重试验证；可读且有日级依据的具名同版记录才定点重开。原六项限制照旧，现 15 个来源行（已检查 7、受阻 7、不适用 1），受阻项均不作正面证据、Books 写入或零遗漏推断。
- **计数与签收：16 行／16 唯一家族／16 个证据小节逐 ID 对齐，12 New、4 Replacement；16 个日期均为北京时间 03-07。** 作者表列标准 6、深入 10；Books 为仅报告 11、已有覆盖 4、整合 1（L²M 既有 POST 沿用）。V3 校验通过目前「进行中」稿的格式与可判定一致性。**独立证据与 Books 联合验收仍为 13/16；日级语义验收未通过。** 仅需作者修上述三处 §4，再回核这三个改动；不重扫原榜、不重做旧 13 项、L²M POST 或外部保留项。通过后由作者同步 §1／§5／§6 与 §2 arXiv 行的「待复核新切片」，再改报告状态。

## 03-08 最终日级独立签署

本轮只回读作者实际修订的三个 §4 段落，对照上一轮原件核证；此前日期、来源、候选与 L²M Books 写后记录均沿用，不重开。

- **[DiffPO](../../08/README.md#diffpo) 通过。** 逐轮反例已回到 v1 Table 2：Qwen2.5-7B-Instruct 加 DiffPO-2B 后第一轮 7.11→7.01、均分 7.03→6.67。Table 3 仍只支持不同块大小下的评分与用时取舍，不写成同 SLO 服务比较。
- **[Dedicated Feedback and Edit Models](../../08/README.md#dedicated-feedback-and-edit-models) 通过。** Table 4 已对照同为无 RL 的两行：无反馈对有反馈，AE2 LC 67.4 对 64.4，Arena Hard 84.5 对 86.4。明确初答模型和同一指标的评审协议不变，反馈输入、编辑提示和输出长度有区别，不据此推通用效果或实际延迟。
- **[AB-MCTS](../../08/README.md#ab-mcts) 通过。** 已区分 M 的 `GEN` 与现有子节点并列、A 的 `GEN` 与聚合 `CONT` 两级选择；连续得分的 Beta 更新只归 A 的 Beta 分支，仍不作后验校准或全局最优保证。

**日级语义验收：通过。** 北京时间 2025-03-07 窗口内，独立证据与 Books 处置 **16/16 通过**（12 个 New、4 个 Replacement；仅报告 11、已有覆盖 4、整合 1，L²M 已有 POST）。七个外部终态保留项仍为 Google Research、Z.ai、百度文心、MiniMax、Meta AI Blog p6、OpenReview 具名同版入口和用户暂停的腾讯混元；沿用各自定点重开条件，不视为覆盖通过，不用于正面证据、Books 写入或零遗漏推断。本轮未访问这些入口。没有待继续的本窗研究或独立复核；日报 §1／§5／§6、状态和 §2 若仍保留的 arXiv 待复核措辞由作者同步，本回执不代改正文。
