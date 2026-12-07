# 2025-03-01 Daily：arXiv Replacement 独立复核

**复核者：** Codex，非本批材料筛选、证据或 Books 写入作者。**范围：** 2025-02-28 北京时间，CS 官榜 Replacement #532–870，仅拟收、具名版差和代表性排除；不代签机构、Books 写后或日报验收。

## 公告口径

[目标日官方 CS 列表回放](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)题头为 Friday, 28 February 2025；复算同日[独立原榜原件](INDEPENDENT.md#公告日期与原页恢复) SHA-256 为 `0a4f8986d7dfe568d395228b0ebd5931900f1afe9cd09c8de8c6122ed80bfb1c`。历史官方日程给计划批次 02-28 09:00 BJT，回放最晚见证 02-28 21:30:38 BJT；均非推定实际公开时刻。以下分别判断榜上替换事件日期和具体差额的早件去重；arXiv history 是提交记录，不单独给公告日，不拿家族 DOI 登记反推修订公开。

## 拟收与日期保留

### #770 NSA：可列正式候选，限算法规格纠错

[v1 §3.3](https://arxiv.org/html/2502.11089v1#S3.SS3) 与 [v2 §3.3](https://arxiv.org/html/2502.11089v2#S3.SS3) 式 (7)–(11) 对读。原榜 #770 明链 v2，[history](https://arxiv.org/abs/2502.11089) 的 v2 提交为 02-27 09:01:21 UTC；有直接落窗榜证。可收的是实现规范差额，不重复评分或重收原有三路 Attention。v2 将首个完整压缩窗放回分数支持集，式 (8) 后分数维度相应多一项，式 (9) 反转重叠下标方向并明确要求压缩块不宽于选择块。例如 `l=d=2, l'=4, j=2`，在两侧涉及下标均存在时，v1 用 4/5、v2 用 4/3；若压缩分数不对称，组内合计之前的选择块排名就可能变，非更名或数值舍入。式 (10) 的组内共享不是新增。v2 式 (7) 后张量说明仍未加一，式 (9) 未指定首尾越界的屏蔽/截断；不由公式猜 kernel 或新性能。

Books 初核：`MODEL-LONG-CONTEXT` Ch22 [从固定访问图到可训练选择器](../../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件) 原有三路职责、连续块读取与 GQA 共享，未承载压缩坐标到候选块支持集的版本契约。现已实际写入，见末尾独立 POST。若要写成可执行规范，需有边界与参考实现的证据，当前不授。未见需要把本窗 arXiv 纠错改作更早重发的同核原件；不下全球首发断言。

### #609 BoA：可列正式候选，新增的是校准代价与组合质量对照

[v1](https://arxiv.org/html/2406.13474v1) §3.2、§4.1 → [v2](https://arxiv.org/html/2406.13474v2) §3.3、§4.1–4.3、表 2/4/6 和附录 C.3。官榜 #609 明链 v2；[原站 history](https://arxiv.org/abs/2406.13474) 将 02-27 提交的 v2 与 06-06 后版分开，[PMLR 会刊](https://proceedings.mlr.press/v267/kim25j.html)是 7 月，未见可证明这组对照更早公开的原件。v1 已有按 head 并行及 attention output 的二阶代理，且用 C4/A100、只量权重，不能把两版数值直接做前后提升。v2 表 2 自身的 7B 开关对照 27.75→0.961 h 是离线 BoA 处理；表 6 在同一 SpinQuant 配方加 W2A4KV4 时，LLaMA2-7B 由 SpinQuant-GPTQ 的 24.29 PPL / 37.54% 八任务均值变为 BoA 的 11.80 / 47.14%，仍显著落后 FP16 的 5.473 / 67.13%。附录 C.3 明示 RTN 的旋转训练和 GPTQ/BoA 不是同一口径，优先取后两者同配方比较。用 WikiText-2 128×2048 校准，作者报告单 H100 80 GB；未测目标 serving kernel、SLO 或全准备耗时。

Books：`INFER-TENSORRT-LLM` Ch49 [变换与 Scale 范围不能独立于共享轴选择](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择)已明确正交变换不消除量化误差、补偿与布局还须共同校准并分验真实 kernel；同配方下替换整数赋值目标与分开计离线耗时可作为报告中的实证，不必重复写通则。若主协调要补 attention-output 代理，须与已有局部代理段比较，不把 v1 机制冒充 v2 新增。未复现。

### #680 PyramidDrop：可列正式候选，限视频外推的局部证据与层段反退

[v1](https://arxiv.org/html/2410.17247v1) §3–4 的视觉层段方案、图像/OCR 对照，与 [v2](https://arxiv.org/html/2410.17247v2) §4.2–4.3、表 6/8、附录 B 层段 sweep 对读。#680 明链 v2；[history](https://arxiv.org/abs/2410.17247) 为 02-27 提交；[CVPR 会刊稿](https://openaccess.thecvf.com/content/CVPR2025/papers/Xing_Conical_Visual_Concentration_for_Efficient_Large_Vision-Language_Models_CVPR_2025_paper.pdf)可核身份与同核实验，但不是早于官榜的公开日证。Video-LLaVA 推理外挂对照在表 6 为 14.4→6.6 TFLOPs、均值 58.1→57.9；需与表 8 重新训练的 183→132 GPU-h 区分，不能相加计算 serving 收益。两组只对 TGIF/MSVD/MSRVTT 的 GPT 评分；sweep 同时改变层段密度和累计保留量，5 段的细粒度任务反退不能单独定出最佳起剪层。[作者仓库 #10](https://github.com/Cooperx521/PyramidDrop/issues/10)事后质疑图像表 2 的 FastV 数据、均值 token 口径与配置记录，这不是表 6/8 的反证，但不能用表 2 支持同压缩率下普胜。

Books：`MULTIMODAL-REPRESENTATION` Ch23 [共享计算图、输入残差与角色身份](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享计算图输入残差与角色身份)已写浅层共同消费长视觉序列、后层缩短，以及信息与成本独立验收；新视频对照可留报告，未证明当前正文缺少不同机制。不授真实时延、统计等效或长视频定位；后续仅在需要跨任务采用时补真实计时与分项回归。

### #705 Bag of Design Choices：可列正式候选，限 sampler 操作迁移边界

核 [v1](https://arxiv.org/html/2411.10781v1)已有噪声、差分和依赖反转的 masked Z-Sampling；[v2](https://arxiv.org/html/2411.10781v2) 表 4–5 加组合性评价，§9.11 表 18/19 才把不需 inversion 的两项放进 LlamaGen。#705 明链 v2；[原站 history](https://arxiv.org/abs/2411.10781)为 02-27 提交，[作者项目](https://github.com/xie-lab-ml/Meissonic-Inference)公开的是 Meissonic 实现，当前 README 不给这组 LlamaGen 对照的更早公开凭证。512 设置 GenEval 均值 9.55%→10.40%/10.81%，但 Colors 13.83%/14.26% 均低于原 15.96%；256 设置的 Recall 也略退。证据不是 AR 可实施 MGT 那套撤回/重采，而是在固定的 AR 提交流程里也能改写提交前的分布。没有等质量实测时延或生产净成本证明。

Books：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 [生成范式差异要拆成 Objective 与 Commit Policy](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成范式差异要拆成-objective-与-commit-policy)已有训练目标与迭代提交策略分开，以及固定模型、预算才能归因；LlamaGen 是受限对照，留报告即可，不推出普遍分布一致或所有 AR 不可重开。

### #712 MALT：可列正式候选，限角色训练与删角色的分项反证

#712 原榜是无版本号 PDF 链；[history](https://arxiv.org/abs/2412.01928)仅有 02-27 提交 v2、10-06 提交 v3，且原榜摘要已由 [v1](https://arxiv.org/html/2412.01928v1) 文案换成 [v2](https://arxiv.org/html/2412.01928v2) 的相对提升 15.66/7.42/9.40%，足以交叉锁 v2 为 02-28 公告。ICML [会稿](https://openreview.net/pdf/3d87e6c9f448841f80393aa58cfd032dbf94c9ae.pdf#page=8)可见同表，不凭稿件提交时间提前公开；[ICML 规则](https://icml.cc/Conferences/2025/AuthorInstructions)和[日程](https://icml.cc/Conferences/2025/Dates)将公开与窗口后的审稿结束区分。另一个 [ICLR workshop](https://workshop-llm-reasoning-planning.github.io/index.html#call-for-papers)明确评审期私有、3 月 5 日通知；[Oxford 归档](https://ora.ox.ac.uk/objects/uuid%3Af0dd6ffa-1c03-4b96-aba4-1c18fee3cfd6)的 COLM 出版为 7 月 8 日。[作者当前项目页](https://multiagentllmtraining.com/)有结果但无当年同段上线日期，未见另一个早于官榜的公开同核原件。

前版的树采样/回传、后训练拓扑不新；v2 §5.2–5.4 表 1–3、图 3/4 多了三种不同诊断：固定拓扑换回未训练角色、删掉一个角色、分别数答对后被改错与答错后被修正。固定 Llama-3.1-8B 和 MV@3，在 MATH 换回未训练生成器由 57.25% 到 54.25%，而移除 refiner 由 57.25% 到 55.75%；两者不是同一干预。无 MV 时 MALT/纯推理 MA 是 52.25%/51.75%，不能把含 MV 的收益全归角色训练。GPT-4 对理由的评级不是独立过程真值，任务子集上的 4 轮与完整任务/等 token 费用不能混用。

Books：`AGENT-MULTI-AGENT` Ch82 [角色拓扑与训练时钟是两份状态](../../../../../books/part-07-agent/82-multi-agent.md#角色拓扑与训练时钟是两份状态)及[角色正确性必须独立于终局成功验收](../../../../../books/part-07-agent/82-multi-agent.md#角色正确性必须独立于终局成功验收)已分别约束角色参数、局部职责和完整协作回归。报告可留同拓扑 checkpoint swap 与双向转移的诊断；不宣称同预算下通用或把作者图当局部合同验收。书稿是否引用交主协调，未写后验。

### #663 AgentSquare：技术增量已核，早件日期保留，暂不列无条件候选

官榜 #663 明链 [v3](https://arxiv.org/html/2410.06153v3)，[history](https://arxiv.org/abs/2410.06153)与 02-27 提交相符。[v2](https://arxiv.org/html/2410.06153v2) §3.6/§4.3 和图 5 已有随机组合的预测/真值对照，v2 的 A.15 是 Webshop 模块说明；v3 §4.3/图 A.15（实读[图源](https://arxiv.org/html/2410.06153v3/fig5-more_data_points.svg)）新增 6 个任务×2 种基础模型的搜索后样本与 45°一致性参考线。图中各模型/任务簇内也有偏离（如 GPT-3.5 PDDL 低分点），未报每簇相关系数、候选纳入规则、误杀率；不同任务的分数跨度可提高合并相关，看图不能认定筛选阈值有效。旧算法已规定新模块进真实环境、重组才用经验池代理预筛；0.025% 是 ALFWorld 单次预测/全评估成本比，不是搜索总成本或新证据。不能从新图恢复被剪掉的好配置。

[ICLR 固定会刊稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/0ae94013da7cd459402fd77874e09ee3-Paper-Conference.pdf#page=19)有同图；[早期投稿快照](https://openreview.net/notes/edits/attachment?id=Nb2HzItNXh&name=pdf#page=9)检索到的是随机组合图，不能据此涵盖中间的公开答辩/修稿。同核会刊文件没有证明其图在 02-28 前已公开，也不能由当前稿倒推。缺带公开日期的 ICLR 修订/回复中的同图或清楚的采样描述；仅在该原件出现时重开，不重新扫描全部版本。Books：`AGENT-WORKFLOW` Ch81 [Evaluator-Driven Search](../../../../../books/part-07-agent/81-workflow.md#evaluator-driven-search可执行反馈如何变成-workflow)已有优化分布的选择偏差、代理过滤与高保真复核分责；在日期未闭前不把此图用作 Books 正面证据。

### #630 ThinK：增量证据成立，首公开保留

#630 明链 [v3](https://arxiv.org/html/2407.21018v3)，[history](https://arxiv.org/abs/2407.21018) 02-27 提交；对读 [v2](https://arxiv.org/html/2407.21018v2) §3–4 和 v3 附录 E–G。前版已把删位置和裁 key 通道组合；表 9 新的是不删位置时单独裁通道，Mistral 的均值 42.71→42.76 但 HotpotQA 42.77→41.79，不是所有任务无损。表 10 在 LLaMA-2-7B、KIVI 4/4、合成 160 入/338 出、报告 batch 300 配置，裁 40% 后多付 3.4 ms TTFT，少 0.02 ms/token TPOT，峰值少 8.4 GB。表 11 自述同显存，未充分给出实际 batch/显存对齐及吞吐计时归一，不能视为与表 10 的同一次等 SLO 测试；表 12 只比较 SVD 路线的质量。

[会刊稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/8edb116d5b288b6a9bba4c16ab647702-Paper-Conference.pdf#page=19)确有同组数据，不证明何时先公开。缺 [OpenReview](https://openreview.net/forum?id=n0OtGl6VGb) 或作者渠道带公开时间、含 E–G 对照的早件；原先验证页/403 未重试。本窗暂不列正式候选。Books：`INFER-KV-CACHE` Ch45 [压缩预算从单轴推进到 Token × Feature 二维](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维)已分清删位置与保位置但降特征，以及 packing/padding 吃掉节省；当前不把这组吞吐当入书证据。

### #650 Optimal Memorization：受条件的存在性构造成立，首公开保留

#650 是不带版本的榜链；[history](https://arxiv.org/abs/2409.17677)只有一个后继 v2（02-27 提交），可绑定该日 replacement。[v1](https://arxiv.org/html/2409.17677v1)已有文本标记任务中近根号的参数量；[v2](https://arxiv.org/html/2409.17677v2) 附录 F 的 Lemma F.1 / Thm F.2 给出了另一构造：把证明中的两个 token-wise FFN 换成受位复杂度约束的 FFN，在标签一致、输入分离及长度/范围等多项式和维度条件下，约 `N^ε` bit/参数换约 `N^(1−ε)` 参数（略去对数，`0≤ε≤1/2`）。是该构造的上界，不是对任意有限精度 Transformer 的必要曲线，更不证明已有 BF16/INT4 checkpoint 可保持相同记忆。附录 H 的 8-token MultiNLI/IMDb 用全批训练 1000 epoch、调参选择，近零是训练拟合而非泛化，也不实测 F 的位宽边界。

[固定会稿附件](https://openreview.net/notes/edits/attachment?id=gOXuyxeEL7&name=pdf#page=35)实际含 F，同附件也含 H；编辑/可见起点没有可靠日期，不把附件 ID 当日期。缺含 F/H 的可定年公开修订或作者发布，一旦取得只核同核差额；当前不列正式候选。Books：`WORLDVIEW-TRANSFORMER` Ch6 [Transformer block 为什么可以堆叠](../../../../../books/part-01-worldview/06-why-transformer-changed-the-world.md#transformer-block-为什么可以堆叠)已有 attention 混合与 FFN 逐位置变换分工；该段不能算覆盖有限精度记忆上界。日期未闭，不据此宣称缺口已证入书。

### #664 Round and Round We Go：跨模型观察与追加干预分开，首公开保留

#664 明链 [v2](https://arxiv.org/html/2410.06205v2)，[history](https://arxiv.org/abs/2410.06205)为 02-26 23:03:04 UTC 提交，仍由 02-28 官榜定归属，不从提交日移动事件。[v1](https://arxiv.org/html/2410.06205v1) 已有 Gemma 7B 的频率观察与 Gemma 2B p-RoPE 基线。v2 附录 C 图 10/11 新的是 Llama 3.1 8B 的分频 Q/K 大范数、无旋转 V 对照和末层单个高频对角 head；模型、GQA、上下文与 base 共同变化，不能作 Llama base 的干预。此外 v2 §6.1 表 2 确有之前未记的 Gemma 2B 条件：新增 500k base、反向 0.75、partial 0.75；8k 窗下 500k 相比 10k，Wiki PPL 4.4627→4.4485、FlanV2 6.4429→6.4593，任务/语料方向不一致，不能无限外推。旧 0.75 p-RoPE 行不是本窗新增。

[ICLR 固定稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/e6d58fc68c0f3c36ae6e0e64478a69c0-Paper-Conference.pdf#page=19)含同核 Llama 图和新增对照；缺带公开时间的 [OpenReview](https://openreview.net/forum?id=GtvuNrk58a) 历史回应、作者根稿或对应附录快照，须分别核两组差额，不把公开元数据或验证页计为日期通过。暂不入正式候选。Books：`MODEL-POSITION-ENCODING` Ch13 [固定旋转族、配对读出与部分旋转](../../../../../books/part-02-model/13-position-encoding.md#固定旋转族配对读出与部分旋转)已区分受训旋转与无旋转子空间并拒绝直接改旧 checkpoint；两模型观察不认证语义通道或某 base 的最佳值，不采用为新 Books 证据。

### #673 PMPD：增量证据成立，首公开保留

#673 明链 [v2](https://arxiv.org/html/2410.13461v2)，[history](https://arxiv.org/abs/2410.13461)为 02-27 提交。对读 [v1](https://arxiv.org/html/2410.13461v1) §4–5 与 v2 A.2–A.4/表 4–6，前版阶段精度、分段调度和 nested weights 都不重收。相比固定 2/2，Vicuna-7B 将更高的 3-bit 给 prefill 比给 decode 更接近 FP16 答案（ROUGE-L 28.1 对 22.2，基线 18.3）；不是答案正确率。表 5 的 LongChat-13B IWSLT 是低于固定 3-bit 的一格，不能称普遍无损。表 6 同 RTX 4090、Vicuna-7B 的 3.36×/3.05× 共用 FP16 分母，只能说报告口径约 1.10× 相对高位基线；输入输出长、并发及端到端计时口径未在该对照闭合，不能由 linear kernel 或 NPU 模拟补足。Nested 权重避免多套完整权重，仍非对分段切换与 packing 费用的独立测量。

[ICLR 会刊稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/5df4313ecd4875931fbdacc486cc1fcf-Paper-Conference.pdf#page=15)和作者站稿均含同核表，但没有其早于 02-28 的可核公开日期；缺可定日的 [OpenReview](https://openreview.net/forum?id=OVxmpus9NA) 答辩、修订或作者归档 A.2–A.4。暂不列正式候选。Books：`INFER-DECODE` Ch44 [为什么单请求难以喂满 GPU](../../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu)已解释读权重、batch 与实际瓶颈，不能算完整覆盖阶段混合位宽的质量分工；日期未闭前不采本组为 Books 证据。

## 具名排除与安全隔离

以下为对[作者停点](ARXIV_REPLACEMENTS.md)具名排除的受影响域核对，不将 339 条标题数算作论文审阅数。各行结论均是不列正式候选；除非出现具体纠错/反证，不需要为排除再请求早期日期或写 Books。未采用项不给“已有覆盖”背书；指出可能相邻节点也不等于获得入书证据。

| 榜位 / 精确原件 | 独立核对、Books 与重开条件 |
| --- | --- |
| #638 PAB [v2](https://arxiv.org/html/2408.12588v2) → [v3](https://arxiv.org/html/2408.12588v3) | 定位注意力随去噪步变化、跨步广播、序列并行与速度/质量对照，前版已载；抽取正文段、内联公式、表行、图注未显示差异，不声称 PDF/图资源字节一致。Ch24 无当日新命题；只有新增对照或公式证据才重开。 |
| #672 Probing-RAG [v1 §4](https://arxiv.org/html/2410.13339v1#S4) → [v2 §4](https://arxiv.org/html/2410.13339v2#S4) | **更正作者理由：** 旧 §4.3/4.4 的图 5 已有 10/12 层 KDE，图 4 右侧、0.93 报告值和表 8/9 阈值及层位对照也已在 v1；v2 补署 Gemma-2b，表 1 把模型标签放进表内。§3.1 把 `T''` 改 `T'` 与既有 prober 公式及算法一致，没改变门控计算，且规约公式本身仍重用符号。Ch76 没有新泛化或调用预算证据；只有改变门控结果的规范修正或新评估才重开。 |
| #700 RALA [v3](https://arxiv.org/html/2411.07635v3) → [v4](https://arxiv.org/html/2411.07635v4) | Rank augmentation 和对应消融已在前版，规范化段/表/图注未见变化。不能由会议 Comments 给 Ch22 新低秩结论。 |
| #707 Robotics Perspective [v1 PDF](https://arxiv.org/pdf/2411.16917v1) → [v2 PDF](https://arxiv.org/pdf/2411.16917v2) | 只核相关 PDF 段：v2 在收集成本处把模拟解释为实验时间换计算时间，补训练/推理进展与自治的论述；不是定量比较或受控闭环反证。不能成为 Ch26 的替代架构或硬件采购证据；须可比闭环/算力对照才重开。未追攻防引用。 |
| #745 Dreamweaver [v2](https://arxiv.org/html/2501.14174v2) → [v3](https://arxiv.org/html/2501.14174v3) | 题名从 representations 改 models，原型库明确随机初始化；循环 slots、未来帧损失与属性组合仍旧。没有新的 action-conditioned transition 或状态实证可给 Ch25。无须用后续 v4 补。 |
| #771 AutoRegEmbed [v1](https://arxiv.org/html/2502.11401v1) → [v2](https://arxiv.org/html/2502.11401v2) | 引言增加 decoder-only 预训练背景与引用，条件分布对齐、压缩迁移与原检索表不构成本窗增量；无 Ch12/Ch76 新命题。 |
| #775 Olympiad Inequalities [v2](https://arxiv.org/html/2502.13834v2) → [v3](https://arxiv.org/html/2502.13834v3) | 可见正文差额在致谢，证明搜索和符号处理已有；不能按该榜版给 Ch79 新搜索机制。 |
| #778 SuperGPQA [v1](https://arxiv.org/html/2502.14739v1) → [v2](https://arxiv.org/html/2502.14739v2) | 核差在名录与署名，未见改变题源、学科分布、过滤或分数；归因说明不等 Ch66 新协议。 |
| #782 PAPI [v1](https://arxiv.org/html/2502.15470v1) → [v2](https://arxiv.org/html/2502.15470v2) | 核 PIM 与计算单元映射、decode 随动态并行度选择及评价，抽取未见版差；会议标记和 PDF 大小不构成 Ch44/Ch54 性能证据。 |
| #788 DPTS [v1](https://arxiv.org/html/2502.16235v1) → [v2](https://arxiv.org/html/2502.16235v2) | 摘要删代码说明不等实现撤回或结果纠错；分支 KV、树搜索和任务计时的正文仍旧。无新 Ch45/Ch79 性能证据，未借外链试跑。 |
| #796 LongAttn [v1](https://arxiv.org/html/2502.16860v1) → [v2](https://arxiv.org/html/2502.16860v2) | §5 整理实验导航、表号；5B 筛选与 10B/20B 随机训练对照在 v1 已有，指标没有因位置变化而新生。无 Ch27 数据效率新判断。 |
| #797 LLM-QE [v1](https://arxiv.org/html/2502.17057v1) → [v2](https://arxiv.org/html/2502.17057v2) | 查排序/答案奖励与检索对照，抽取未见变更；无证据改 Ch76 的检索或门控设计。 |
| #818 ANPMI [v1](https://arxiv.org/html/2502.18798v1) → [v2](https://arxiv.org/html/2502.18798v2) | 查多选归一化打分与任务对照，抽取未见版差；无 Ch66 评估口径新判断，不引后版。 |
| #832 DeltaBench [v1](https://arxiv.org/html/2502.19361v1#S3) → [v2](https://arxiv.org/html/2502.19361v2#S3) | 表 2 确加两个 critic 基线，按双层表头 Overall F1 是 35.25/30.49，作者停点引用的 37.00/29.54 是 General F1。原总体领先者、分段错误标注、PRM/critic 比较、长链有效段比例不因新行改变。是覆盖扩展，不是新失败类型或改变评估处置的反证；Ch66 无新命题。 |
| #567 `2402.12365`、#866 `2502.16622`、#870 `2502.19153` | 原榜身份/题名分别限定物理场、胸片分级与眼底复原；前者是此轮暂缓的领域科学建模，其余是领域应用。不把它们变成 Ch24/25 的通用生成或世界模型证据；未比较正文，不要求日期原件。 |

安全身份沿用作者账本的 27 个榜位：#551、#590、#601、#605、#608、#618、#627、#637、#646、#674、#676、#683、#687、#698、#720、#726、#733、#744、#752、#756、#761、#773、#774、#780、#811、#817、#827。只隔离身份，不取题摘、版本正文、实现或安全复现，不重试，不给候选、Books 或覆盖保证。未扩扫 Catchup、混元、其他日或机构来源。

**首批交接：** 5 项可列正式候选（#609、#680、#705、#712、#770），重要修订均不重复评分；5 项保留（#630、#650、#663、#664、#673），其 arXiv 替换日已证，缺的是所载新增证据的更早公开归属，不是“没有公告”。本轮另核 14 个具名版差排除和 3 个代表性范围排除，不覆盖剩余宽榜或当日报。主协调应同步 #672 图 5 与 #832 F1 口径纠正、#664 新对照，并按上文链接处理已写入/已有覆盖。

## 新增具名查漏复核

### #759 Enhance-A-Video：确认当窗规格纠错，关闭为新算法候选

**独立结论：纠错通过，事件分开。** 官榜 #759 明链 [v3](https://arxiv.org/html/2502.07508v3#S3.SS4)。[v1](https://arxiv.org/html/2502.07508v1#S3.SS4) 与[紧邻 v2](https://arxiv.org/html/2502.07508v2#S3.SS4) 的式 (7) 都只有 `max(1, τ·CFI)`；v3 补入 `max(1, (τ+F)·CFI)`，三版式 (8) 都把倍率施到 attention 输出再加原 residual。风险不是只差一项记号：在式 (6) 的逐行概率解释下，`CFI ≤ 1/(F−1)`，旧版当 `τ ≤ F−1` 会始终夹回 1，可能让预期增强直接失活。取均匀的 8 帧注意力，则 CFI=1/8；即使 τ=2，旧式为 1，新式为 1.25，确会改式 (8) 消费的张量；非论文性能实测。

[上游公开 PR #15 合入事件](https://github.com/NUS-HPC-AI-Lab/Enhance-A-Video/pull/15#event-15741120684)记录 2024-12-22 08:44:51 UTC，并连到[固定合入制品](https://github.com/NUS-HPC-AI-Lab/Enhance-A-Video/blob/e1188cc2b5a7238f57a9b86094eb76d098c925da/enhance_a_video/enhance.py#L20-L29)。实际读取该提交中的 helper：去对角线、除 `F²−F`、乘 `F+get_enhance_weight()`、下限 1；合入事件给公开时点，不用 commit 书写时间替代。故 02-28 是缺项修补事件，不把已较早公开的运行路径当新算法、重新评分或重复入候选。仅保留该函数版本与公式对应，不推出所有后端、checkpoint、图表或完整推理已核验。

Books：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 未定位到引用此错式的现行正文；没有需在本日修正的 Books 论点，也不以一般视频一致性算已覆盖这个系数。主协调只需在来源/纠错记录保留版本陷阱；若未来引用实现，绑定确切调用路径再核 `F>1`、倍率作用位置和全流程回归，不重复追公开日。

### #611、#679、#714、#854：独立准入通过，限所列差额

官榜 #611/#679/#854 明链 v2；#714 原榜为无版本 PDF，[history](https://arxiv.org/abs/2412.04141) 的 02-27 v2、05-29 v3 和榜上旧身份绑定本期 v2，不取现行 v3。以下均为 02-28 arXiv 修订、不重复评分；已检查可定位的出版根，未见把这些具体增量移到更早日期的原件。

| 榜位 / 精确版本 | 已证差额、边界与 Books |
| --- | --- |
| #611 CodeRAG-Bench [v1](https://arxiv.org/html/2406.14497v1#S3) → [v2](https://arxiv.org/html/2406.14497v2#S3) | §3.3 表 5/附录 E：旧版已有 gold/no-context，但 v2 的同 GPT-4o 原始 ODEX 44.6→44.2，子集 ODEX-hard 20.7→27.6；这是一组有方向差异的诊断，不能将子集低基线直接归因于库少见，也不能把 gold 结果当真实 retrieval 的可达率。SWE-bench 不采用摘要的 27.4 作为该表的百分点，表格 2.3→30.7，二者冲突，不为准入所需。[NAACL 会刊](https://aclanthology.org/2025.naacl-findings.176/)晚于官榜。Books：`AGENT-RAG` Ch76 [先确定检索域与信息需求](../../../../../books/part-07-agent/76-rag.md#先确定检索域与信息需求再改变查询表达)已有 oracle 条件效果不等实际路由收益，低频库子集只作当日正反例；不进代码执行或漏洞复现。 |
| #679 ETHIC [v1](https://arxiv.org/html/2410.16848v1) → [v2](https://arxiv.org/html/2410.16848v2#S5.SS4) | 输入 information coverage 早有；v2 表 4/F 的新增结论是必须在高覆盖任务另外测输出重复。例：GPT-4o 的 recall Rep-n 90.9%、summarization Rep-r 65.2%，不能相减，两列任务和分母不同；不证明高 coverage 导致重复，或自动重复评分等于幻觉率。[NAACL 会刊](https://aclanthology.org/2025.naacl-long.283/)不置换 02-28 版。Books：`PLATFORM-EVALUATION-SYSTEM` Ch66 [评估结论总是相对于分布](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)支持固定任务和人口的测量原则；未定位到覆盖这组双指标的同一段，不把通则冒作具体覆盖，受限报告即可。 |
| #714 Relign [v1](https://arxiv.org/html/2412.04141v1) → [v2](https://arxiv.org/html/2412.04141v2#S4.SS4) | 前版已有幻觉标签与 RePR；图 7/8 的新增反侧是 Llama 3.1 增样本的可靠通过提高并不伴随工具/答案幻觉持续下降，而 Qwen2.5 固定 5k 的不同规模方向不同。数据规模与家族/参数规模是两次比较，不能合并成斜率或让 judge 宣告实际副作用安全。[ICML 会刊](https://proceedings.mlr.press/v267/xu25ap.html)是 2025 年 7 月，不采仓库误标的 2024 年。Books：`AGENT-TOOL-CALLING` Ch78 [文档承诺必须回到真实入口与执行反馈](../../../../../books/part-07-agent/78-tool-calling.md#文档承诺必须回到真实入口与执行反馈)已有误选/完整后果分验、judge 非语义证明；训练规模对照只作报告边界，未验外部真实动作。 |
| #854 Distillation [v1](https://arxiv.org/html/2410.18837v1) → [v2](https://arxiv.org/html/2410.18837v2#S3) | §3 Proposition 2 新给 `n>p` 的渐近反例：在其线性生成和目标协方差条件下，真参数在最优集合，偏置 surrogate 不可能获得更低风险；半正定允许同风险，不声称唯一或任意有限样本严格更差。C.1 两阶段版本用 `n>p`，叙述误称 over-parameterized；不用它扩展为所有两阶段配置。v1 的 `p>n` 最小范数隐式正则路径仍可成立。Books：`TRAIN-SFT` Ch29 未论证当前正文覆盖这一线性风险边界，报告保留比把它当 LLM 蒸馏配方更合适；若协调要用作长期反例，先用 §3 的精确假设与 Ch29 的监督分布论点比对。 |

### #595、#621、#740：版差通过，日期外部保留

| 榜位 / 精确版本 | 当窗可证、当前禁止采用与精确重开 |
| --- | --- |
| #595 SAE Plane [v2](https://arxiv.org/html/2405.14860v2#S5) → [v3](https://arxiv.org/html/2405.14860v3#S5.SS2) | 官榜明链 v3。新 Fig. 8 在同一 Mistral 7B 周几任务把聚类发现平面用到真正干预；第 8 层平均 logit difference −2.58（手拟）对 −2.01（SAE），把第 8 层平面移到第 6 层则 0.029 对 −2.32。只是一层写入/一个环形任务的相对迁移，不能用更负数作对所有概念的可靠性。现行 [ICLR 会稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/d3221cdb27e49d9c1cd35ad254feccfe-Paper-Conference.pdf)有相同 §5.2，不锁图首次上线；缺带公开时间的 §5.2/Fig. 8 早期投稿修订、答辩或作者原件。暂不列候选，不采用至 `WORLDVIEW-REPRESENTATION`；Ch5 [干预表示](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#干预表示先声明几何与行为预算)已有几何、写位与行为分别验，不据此替此图签字。 |
| #621 Evaluation Speed [v2](https://arxiv.org/html/2407.06172v2) → [v3](https://arxiv.org/html/2407.06172v3) | 官榜明链 v3。v2 已做选优与补分；v3 图 1 新披露 UCB-E/低秩版的算法开销 2.4/142.6 s，附录 B 对不放回抽样补依据，不是任意样本及分数相关结构的保证。图表的模型调用节省和本地计算不可相减为净墙钟收益。现行 [ICLR 会刊](https://proceedings.iclr.cc/paper_files/paper/2025/file/a38cfba4c717e5a37b200294615e546e-Paper-Conference.pdf)为同核线索；重开只需 [OpenReview](https://openreview.net/forum?id=3cvwO5DBZn) 或等价作者公开快照中图 1 的早期日期及该计时说明。当前不列候选；`PLATFORM-EVALUATION-SYSTEM` Ch66 未由这组局部算法时间证明可写净延迟。 |
| #740 Physics-IQ [v2](https://arxiv.org/html/2501.09038v2) → [v3](https://arxiv.org/html/2501.09038v3) | 官榜 v3 的表 1 是改测量而非仅措辞：现实重复拍摄参照随修订变动，VideoPoet、多行排序不能和 v2 混用。[17 日代码修订](https://github.com/google-deepmind/physics-IQ-benchmark/commit/8241d417e5b739e7d16d7edd468d26a9e054837d.patch)、[榜单 diff](https://github.com/google-deepmind/physics-IQ-benchmark/commit/0b041b84d1e7fb9d9752776175045ce49d276d8f.patch)与[作者项目榜](https://anonphysicsiq.github.io/)定位同核 29.5/10.0；Git Date 与当前 README 自报 date added 02-19 分别是提交字段和回溯榜行，没恢复确定含该修订的 public push、release 或历史快照。不把 02-17/19 当公开事件、也不把 arXiv v3 当测量首次公开；取得上述任一带可信可见日期/内容的证据只重开表 1。Ch25 不采用未定归属的分数、不继续使用已纠错旧表，也不把感知相近当物理模型有效。 |

### #619 及同批普通排除

#619 [MMEvalPro v1](https://arxiv.org/html/2407.00468v1) → [v2](https://arxiv.org/html/2407.00468v2#S2)：旧版已有 not-seeing 和可以不看图的错因；v2 表 1 的 ScienceQA 43.08%、MathVista 5.37% 是已分析来源样本中的分布量级，不是全题库、任意模型的无图成功率，未建立比例如何跨任务导致分差的匹配对照。保持排除，理由是同一已知错因的量级补测未改变采用方案，不是“表里没有新数据”。Ch66 [视频评估先确认模态与时间信息是否必要](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)已有固定输入消融与保原分母的实际规范；不能套用作者比例到视频。只有新的分层干预才重开，不追对结论无影响的早件时间。

其余同批具名排除均只对版本对受影响域判断，无新候选、无入书命题，不再为其请求早件日期。合组仅压缩记录，不改变逐项判断。

| 榜位 | 独立排除依据与 Books 边界 |
| --- | --- |
| #552 [v2](https://arxiv.org/html/2309.06169v2) → [v3](https://arxiv.org/html/2309.06169v3) | §4.1/Fig. 3 将误差拴在一步、一阶 EDM 及特定噪声尺度，§5 增分辨率下的 FID/sFID，对照不能把局部误差最小与最终画质排序等同。此前已经有低预算与较高预算的分支；保留该措辞限制，不作为 Ch24 的一般 ODE/SDE 排序，今后仅因改变条件的对照重开。 |
| #622、#641、#751、#805 | 按作者停点精确版本对重抽取，未见正文块差额。分别没有新的端到端评价条件、已学对称结构修正、帧选择规则或证明搜索控制；不以相同文本宣称图或 PDF 字节一致。无 Ch66/Ch5/Ch23/Ch79 新命题。 |
| #640、#724、#781 | #640 的版本差出现在摘要补链接；#724 变动落在图 1、项目页和相关工作，不替换交替训练的机制；#781 附录 E 新增实值 ICL/CoT 的相关工作定位而非实值实验，原 DAG 合成条件仍不授自然任务外推。均无入书依据。 |
| #645、#657、#684、#716 | #645 长视频 setup/引文变化无新长度边界；#657 附录图例与白化说明不替代原对齐定理或新反证；#684 仅对一般生成理论核条件路径表述、原生成元叠加/目标，未采专门应用；#716 图和题名改动不改变原离散词表/混训证明责任。各无可采用新命题。 |
| #722、#730、#741、#795 | #722 32k/OOM 和表 3 旧已存在，最大可装 batch 不是等条件；#730 后续设想不是新路由验证；#741 schema 覆盖协议不因题名变；#795 实现文字一处变化不推翻原 memory-bound 负结果。无 Ch45/Ch21/Ch66/Ch54 新采用。 |
| #799、#802、#803、#804 | #799 补实际次数、数据同源假设和随机例外，提高可读性但不为质量匹配或相关性逆转作证；#802 添 Suri 行非机制干预；#803 仅图注标点；#804 Uni3D 引文修订非训练/对照差额。不给相关节点新性能或指南。 |
| #808、#809、#815、#820、#821 | #808/#821 受影响正文抽取无变化；#809 附录新 rank 行不改遗忘对照；#815 固定 prompt 下不依赖采样的 KL 移出期望，不是给 Ch33 新目标；#820 致谢改动无新配比/结果。 |

### 同一停点的其余具名拟收与早件

以下也只覆盖作者已经列名的精确版本对；不重新筛宽榜，不重签上方已处理项。

| 榜位 / 精确版本 | 版差、日期和采用结论 |
| --- | --- |
| #542 PDS [v2](https://arxiv.org/html/2302.06504v2) → [v3](https://arxiv.org/html/2302.06504v3) | **可列正式候选**。官榜明链 v3；[ECCV 2022 原稿](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136830001.pdf)已有预条件方法、未实读到 COCO 对照，[IJCV 出版原件](https://link.springer.com/article/10.1007/s11263-025-02410-w)明示 02-26 accepted、03-21 published。v3 新表 4–6 中同 NCSN++ 的 COCO 64×64，100 次 FID 464.48→19.57、2000 次 12.41→11.76；是固定方法/预算的分区，不能换成每秒吞吐或条件语义保证。Ch24 已有按采样网格与质量验收的一般论点，未认定这组老骨干的条件数比较值得改单独机制；仅报告。 |
| #561 Word Boundary [v1](https://arxiv.org/html/2401.07923v1) → [v2](https://arxiv.org/html/2401.07923v2) | **改判去重、关闭。** 榜确有 v2，芬兰语实际比 v1 多，但 [ACL RepL4NLP 2024-08 出版原件](https://aclanthology.org/2024.repl4nlp-1.10/) 和 [PDF §4.1、表 2/6](https://aclanthology.org/2024.repl4nlp-1.10.pdf#page=5)已含同一差额，例如芬兰形态 F1 38.9→45.0、High SeqClass 83.6→84.1。正式出版早于本窗，已经足以去重，无需补精确时刻。Ch11 不将 02-28 刷新写成新跨语验证；不签老日 Books 内容。 |
| #566 Vanishing Feature [v3](https://arxiv.org/html/2402.05966v3) → [v4](https://arxiv.org/html/2402.05966v4) | **日期保留**。榜明链 v4；Fig. 16 新左图的 Wanda/ConvNeXt-B 用 1k 样本估统计，表 5 的 ViT OT-acts 前缀是另一种合并前提，不混成同一实验证明。前版已有 VGG/ResNet 与 RESET。当前 [OpenReview 稿](https://openreview.net/pdf/c996b312dbae600062d133b3ccf0e3531b752396.pdf)和 [PMLR 卷](https://proceedings.mlr.press/v280/)是同核线索，不能追溯前者首次可见日；只待包含附录 A.7/A.8 的定年公开原件。Ch5 不用未定归属结果，不推到 LLM。 |
| #593 Localization [v1](https://arxiv.org/html/2405.14117v1) → [v2](https://arxiv.org/html/2405.14117v2) | **日期保留**。榜明链 v2；新 C.1/Fig. 9 在 GPT-2/Llama2/Llama3 按 0.04～0.80 阈值扫描，不是原 v1 同编号的 violin 图。正文对 `CS>T` 的归类与图注/§2.1 相反，先不引用比例，更不解释为没有稳定事实。只待 [ICLR 同图稿](https://openreview.net/pdf/5ba6c93b3d86457cb280523dd2a3b981d920fbb9.pdf#page=17)的可公开日期或等价作者早件；若要量化仍须作者澄清阈值方向。现不列正式候选/不采 Ch5。 |
| #662 Training-free Diffusion Model Alignment [v1](https://arxiv.org/html/2410.05760v1) → [v2](https://arxiv.org/html/2410.05760v2) | **可列正式候选，限常规图像质量的成本反例**。榜明链 v2；附录 F Fig. 9 用两条横轴分别排图像偏好/质量：按 reward query 数较复杂的近似可领先，按同组 wall clock 轻量近似可领先。v1 同编号图是人评，不是这个对照。只认该模型、reward 与计时单元，不读安全相关条件，不引用敏感样例，不宣称新优化通则或生产净速。Ch24 已将求值内部成本与采样轨迹分开，此例留报告。 |
| #681 FreCaS [v1](https://arxiv.org/html/2410.18410v1) → [v2](https://arxiv.org/html/2410.18410v2) | **可列正式候选**。榜明链 v2；附录 D 表 4 将频域级联与训练式超分/单独超分分别放在比较框架，表 5 的 20×10 将同 prompt 波动与跨 prompt 均值的方差分开，表 6 人评为小样本。跨骨干和另训比较只支持完整路线选择，不隔离频率预测对画质的因果。Ch24 未证明具体受限证据需要新段；暂留报告。 |
| #699 REMIX [v1](https://arxiv.org/html/2411.07175v1) → [v2](https://arxiv.org/html/2411.07175v2) | **可列正式候选**。榜明链 v2；§4.2 表 4 增同阶段保留对照，TriviaQA REMIX 88.4 对 EWC 48.9；EWC Fisher 单当前 mini-batch，行为正则加参考 KL。仅说明新内容混合在该设置与这两种近似约束不等价，不证明调好的正则都无效或等总训练费用。Ch27 [数据分布就是优化权重](../../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)已有混入数据改变梯度人口的一般解释；现无证据把该实验写成混比配方。 |
| #729 Generative Evaluation [v2](https://arxiv.org/html/2412.14340v2) → [v3](https://arxiv.org/html/2412.14340v3) | **可列正式候选，限诊断证据**。榜明链 v3；Density 在适用条件下趋 1 已在前版，新增的是 B 的有限样本 bias 讨论及 C 的错位二维高斯，样本从 10⁴ 到 1.5×10⁶ 但贴近 1 并不代表消失分布偏差。不能把随样本量增长的 `k` 理论条件换成任意 fixed-k、任意高维特征或生成复制认证。Ch66 [有限样本的统计保证](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#有限样本的统计保证必须匹配函数类尾部与比较人口)有独立条件项，具体 Density 反例建议留报告。 |
| #851 Endogeneity [v1](https://arxiv.org/html/2410.01265v1) → [v2](https://arxiv.org/html/2410.01265v2#A3.SS2) | **可列正式候选**。榜为无版本链，[history](https://arxiv.org/abs/2410.01265)绑定 02-27 v2。新 C.2 的式 (61) 是在已知双层梯度解算上加入两个 `ℓ2` 项，收敛条件改为带正则阵的谱半径；构造第二层新增 `p+1` 头。说明有此显式参数的模型能表示正则更新，不说明语言预训练学到工具变量法，也不证明弱工具变量下无偏。Ch6 既有可表达性/执行分工不覆盖该一例的矩阵条件；只作受限理论报告，不把主线改成 IV 教材。 |

新增安全隔离 #616、#772 仅核榜位身份，未开正文、不重试。与首批共 29 个安全身份；不进入候选、Books 或无遗漏结论。

### Replacement 独立交接与外部终态

- **内部可处置：** 既有五项和 #770 独立 Books POST 均不重签。新增项中 #611/#679/#714/#854、#542/#662/#681/#699/#729/#851 可按上列命题入候选；#759 保留当窗公式纠错，不作为新算法重新入池；#561 有早期同核出版，关闭去重。主协调同步候选/报告与 Books 决定即可；未由本文件代验 Books 写入或日报。
- **有条件结束本批、仅新证据重开：** #630/#650/#663/#664/#673 见首批各自精确版本域；#595/#621/#740 见第二波表；#566/#593 见同一停点补核。共同缺口是各条点名新增证据的**真实可见日期及绑定内容**，并非 arXiv 替换日期、整个会稿或全文缺失。已有最终会稿、附件对象、提交元数据、回溯榜行不替代上述证据。未恢复的材料不得作当窗候选、Books 正面证据或“无遗漏”支持。#593 若要采用比例还需解决阈值方向；#770 的实现越界不影响已通过的窄 POST，只有将其升级为可执行规格时才需代表路径/边界回归。
- **未扩展：** 无需继续处理普通排除、未具名宽榜或保护中的安全材料；本批未扫 Catchup、混元、其他日期或机构，未做任何实现复现。本结论不签整个 Daily。

## 独立 Books POST：仅 #770

**结论：通过（仅已写入的两处）。** 实读 Ch22 工作树相对 index 的两个新增 hunk：[NSA 正文与两侧衔接](../../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件)，及 [Review notes](../../../../../books/part-02-model/22-long-context.md#review-notes)。上接既有三路职责，下接 COBS 的相似但不同的打分设计，没有混成同一机制；正文只申明压缩窗支持集和坐标方向可能改变 Top-k，以及应核对边界、候选排序和组内聚合次序，未把 GQA 归约写成本次新增。Review note 的 v1/v2、式 (7)–(11) 与正文采用范围相合，明确保留 shape/越界不可推出参考实现及未复现；反向链接日报路径在盘存在。Ch22 限定 `git diff --check` 通过，已有 index 中与 #770 无关的修改不计入本次验收。无须因未验证 kernel/性能阻挡这一窄正文；不签日报、其他修订或其他 Books 改动。
