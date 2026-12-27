# 2023-07-12 Daily：五项 Books 事前提案

供独立 PRE 判断，不是授权或签署。每项只提议在指定间隙新增一段，不改邻段、标题、索引或状态。行号供跳转；左右原文锚是实际定位约束。写前须由主协调逐处确认窄 ownership，若任一锚或邻接变化先重新读回，不迁写相似位置。Ch66 等共享章节没有默认写权。

## Ch31：远程记忆与远期信用，建议写入

- 唯一 owner：`TRAIN-RLHF` [Ch31，Sequence reward 与 token updates 的错位](../../../../../books/part-04-training-system/31-rlhf.md#sequence-reward-与-token-updates-的错位)。在 [“Reward Model score 本身没有告诉系统哪个 token 导致好坏”段末](../../../../../books/part-04-training-system/31-rlhf.md#L166)之后、紧邻 `## PPO、GRPO、DPO 分别接住什么` 之前。
- 实际增量：现有段落解释序列级回报如何进 token 更新；新增的是环境验收时把历史可读性与奖励可区分性分别调轴。不是 Ch22 的有效窗口、训练图反传范围或 RLHF 优化器推导。原件 [v1 §§2–3](https://arxiv.org/html/2307.03864v1#S2)、[§5 Figs. 3–8](https://arxiv.org/html/2307.03864v1#S5)、Appendix C。

> 长轨迹还要区分两个距离：当前决策需要回看多早的观察，以及当前不同动作要经过多久才在回报中显出差别。能记住很早的提示，不等于训练时能判断很早的动作值不值得做。[受控 T-Maze 对照](https://arxiv.org/html/2307.03864v1#S5)把起点就给出的提示改成必须先行动取得；Transformer 在以记忆为主的版本中更有优势，但在 Active 版本的 250 步设置下，受测 Transformer 和 LSTM 都未学会，多数短记忆 PyBullet 任务中 LSTM 反而更省样本。诊断长轨迹时应分别改变历史依赖和奖励时延：读不到线索再改善状态表示；线索可读却仍学不到早期决策时，另查反馈、探索和信用分配，并保留原终局验收。该结果不比较 LLM 后训练中的 PPO 或 GRPO 优劣。

## Ch56：同卡共置的两种 kernel 争用，建议写入

- 唯一 owner：`INFER-SCHEDULING` [Ch56，从固定 Workload 隔离到 SLO 约束的 Co-serving](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从固定-workload-隔离到-slo-约束的-co-serving)。在 [“这是一种受 SLO 约束的 alternative branch”段末](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L520)之后、紧邻 `## Routing、Placement 与 Autoscaling` 之前。
- 实际增量：原节已有队列/请求租约和工作分段；这里只补单卡运行时可以限制的 block 驻留与 grid 提交粒度，不把边缘多 DNN 改写为已有 LLM 共置策略的性能证据。原件 [v1 §§6–7](https://arxiv.org/html/2307.04339v1#S6)、[§8.2 Fig. 8、§8.6](https://arxiv.org/html/2307.04339v1#S8)。

> 同卡共置时，队列优先级并不能撤回已经运行的线程块，也不能让两个 kernel 不再争用同一份带宽。若普通 kernel 的工作映射可重排，一条替代路径是改变 block 的线程占用以留出同一 SM 的驻留空间，再限制每次提交的 grid 分片，减少普通任务同时发往多个 SM 的共享缓存和显存带宽压力。[Miriam 的受限对照](https://arxiv.org/html/2307.04339v1#S8)在闭环 AlexNet 与 CifarNet 共置时提高了两台受测设备的总吞吐，但关键任务相对顺序执行仍分别慢 21% 和 28%。分片选择、额外 launch 和剩余干扰都要计入；内核不可安全变换或延迟预算过紧时，保留有界顺序执行或隔离，不把 stream 优先级、较高利用率或局部吞吐当成硬时限保证。

## Ch24：同基座运动模块复用，建议写入

- 唯一 owner：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的 ShowMe 段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L347)。在“帧内与跨帧模块还可按训练任务分阶段启用”完整段及其行末来源注记之后、紧邻“弱运动还会遇到另一重压力”段之前。
- 实际增量：现有 ShowMe 是一个视频模型内空间条件和时序适配分阶段；拟补的是同一图像基座的多个派生模型共用一份训练过的时序资产。两者是替代应用分支，不是历史先后继承。原件 [v1 §3/Figs. 2–3](https://arxiv.org/html/2307.04725v1#S3)、[§4.1–4.4/Figs. 5–6、§5/Fig. 7](https://arxiv.org/html/2307.04725v1#S4)。

> 如果多个定制图像模型共享同一基座，为每个派生模型分别收集视频并调时序层就不一定划算。[AnimateDiff 的初版](https://arxiv.org/html/2307.04725v1#S3)在稳定的图像层之间插入时间注意力，冻结 Stable Diffusion v1 图像权重、用视频只训练新增运动模块，再把这份模块插入同基座的派生权重。节省的是每个派生模型的专门视频训练，不是首次运动训练，也不省每次去噪的时间层计算。原文与 T2V-Zero 的主要运动对照是定性的，偏离训练运动分布的风格仍可能失败。交付时应绑定基座与插入位置，分别回归原有外观和跨帧一致性；接口或目标运动不合时保留图像路径或专项视频适配，不承诺任意基座、长视频或物理运动兼容。

## Ch66：检索可达后的覆盖，建议仅报告

- 唯一 owner：`PLATFORM-EVALUATION-SYSTEM` [Ch66，Miscoverage 要拆成 Sampling Failure 与 Selection Failure](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#miscoverage-要拆成-sampling-failure-与-selection-failure)。如独立 PRE 明确选择保留 RAG 专例，唯一提议间隙是 [“只给最终 coverage 数字”段及其来源注记](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L4115)之后、紧邻“当输出是一组未来轨迹时”段之前。不进 LTT 区、不触碰其他来源段，也不从这里反向取得 Ch76 写权。
- 实际增量：现有正文已经覆盖候选遗漏、条件选择和总体界，书稿默认不加重复解释。仅当复核认为需要一个真实实验排除上游失败的例子，才用下段。原件 [TRAC v1 §§3.2–3.3](https://arxiv.org/html/2307.04642v1#S3.SS2)、[§4.1](https://arxiv.org/html/2307.04642v1#S4.SS1)、Appendices C–E；不以 HMP 的渐近口径冒充 Bonferroni 的有限样本条件。

> 在检索问答里，最容易被悄悄换掉的是覆盖率的分母。[TRAC 的 Natural Questions 对照](https://arxiv.org/html/2307.04642v1#S4.SS1)先排除了 DPR top-20 不含参考段落的问题，再在保留的问题上校准并比较答案集合；这能说明检索已找到参考段落时的取舍，却不能回答原始流量中有多少问题最终包含正确答案。应在同一原始分母上保留检索未命中数，同时报告筛后覆盖、集合大小和模型调用数。改变 retriever、候选上限或答案等价判定后要重新验证；没有同分布校准或原人口回归时，保留分项实测、拒答或独立核验，不把集合命中当单个答案为真。

## Ch20：有噪声的标签规则不宜两处强加，建议写入

- 唯一 owner：`MODEL-SAMPLING` [Ch20，Logit penalties 与约束的边界](../../../../../books/part-02-model/20-sampling.md#logit-penalties-与约束的边界)。在 [“它们都发生在 token selection 层”段末](../../../../../books/part-02-model/20-sampling.md#L161)之后、紧邻“合法候选有时还取决于程序当前可见的状态”段之前。保留后面的 Repilot 与 Java MGD 两段原样，不动它们的节或来源。
- 实际增量：原文已有硬约束可以误剪；新的是要联合验训练已施加的同一条有噪声规则和推断时的第二次惩罚，不复制训练目标理论。原件 [v1 §§4.1–4.2](https://arxiv.org/html/2307.03886v1#S4)、[§§5.1–5.2 / Appendix E](https://arxiv.org/html/2307.03886v1#S5)。

> 当规则只是对正确标签的有噪声近似时，训练时减少违例，和推断时再压低规则外候选，并不是两次可以相加的收益。[受限标签集合分析](https://arxiv.org/html/2307.03886v1#S5)给出一个反侧：训练对同一条噪声规则惩罚很强后，推断时再抑制规则外标签可能已不能降低总体交叉熵；若正确标签恰在规则外，硬屏蔽会直接把它的概率置零。验收时要分别比较原输出、有限惩罚和硬屏蔽，尤其要留真标签不满足规则的反例。语义规则未经验证时，保留较软的排序或后置核验；只有器件接口、语法等确属不可违反的约束，才按其自身合同硬限制。这里的分析不是一般序列约束的正确性证明。

## 阻塞与正常待办

- 没有挡住这五项起草或其余 22 家族独立准入的全局外部阻塞；五处都没有写权限，Ch66 按共享风险显式冻结到主协调的逐段决定。未将别处的 PRE/POST、已验收状态或章节无冲突推断为本日报写权。
- 剩余 22 个家族的独立准入、27 个家族的独立证据与作者 Books 处置复核，是正常待办，非材料不可达。Ch66 默认不写的理由是内容范围重叠，不是等待原件。
- 实质外部限制是 [AmbigPrompt 首公开日](FOLLOW_ON.md#有界主题补检)仍不能把同期 ACL 正式稿日界封闭（未计入 27），以及 [机构历史目录](INSTITUTIONS.md)受阻。AdAM v2 撤回，无可采用正文；Hunyuan 是用户暂停。它们都有各自恢复条件，不要求重开本窗正常主题扫描。
