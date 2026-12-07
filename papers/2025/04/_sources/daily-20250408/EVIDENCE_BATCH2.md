# 04-08 Daily：第二批五项作者证据

四篇 New 的 v1 与一篇 Replacement 的 v2 均以[04-07 官方 CS 原榜](DISCOVERY.md#原榜和窗口)为窗口依据；各精确页的提交时间不作发布日期。[追加五项正式回读](INDEPENDENT.md#第二批五项正式证据回读)已落；本文同步处置与归属修正。未复现实验；只将 APIGen-MT 的指定 Ch27 单段整合，其它四项不写 Books。

## Online Difficulty Filtering v1：信号密度不等最优难度

- [§4.2–4.5 与算法 1](https://arxiv.org/html/2504.03380v1#S4)区分题目条件成功率与有限 `G` 个 rollout 测得的 pass rate。二值正确性项若整组相同，则该项组内相对信号为零；这不宣称格式/语言等不同奖励成分或 KL 没有信号。每步用当前策略完成每组 rollout 后，按阈值留组并异步继续采样，直到凑足固定更新 batch，停止在途采样；不是只计保留组的采样预算，也不把一次采样全错当题目永久不可学。
- **具名公式纠错。** [式 13–14](https://arxiv.org/html/2504.03380v1#S4.SS3)给定 Bernoulli 正确性、参考策略及 KL 正则最优策略，按其精确式得到 `KL(init || optimal) = log(1 - p + p exp(1/β)) - p/β`。作者验算 `p=0.8, β=1` 得 `0.0648397`，小于式 14 反号后声称的二阶下界 `p(1-p)/(2β²)=0.08`；同一精确式在该 β 的最大点约 `p=0.418`，不是恰为 0.5。二阶项仅在 `1/β` 近零是局部近似；不据它证明一般最优阈值或训练增益。这个反例是公式验算，不是论文实验。
- [§5 与 §6 Table 1/Fig. 2](https://arxiv.org/html/2504.03380v1#S6)用 Qwen2.5-3B、1.1K 数学 SFT 冷启动、每步 16 个 prompt、每题 16 个 rollout 的设置对照；plain 平均 26.3%，仅排端点为 27.3%，平衡过滤有超过 30% 的档位，偏斜过滤 24.9–25.9%。同一接受 batch 不等生成等预算；图 2 给验证 reward 及墙钟，过严 `0.4 < p̂ < 0.6` 增加凑批 rollout 并拉长总耗时。所报较早超过 plain 峰值不等全程省时或者跨模型最优。`TRAIN-GRPO` [Ch33 DAPO](../../../../../books/part-04-training-system/33-grpo.md#dapo-把朴素-grpo-的运行失败拆成四处修补)已分开生成、保留、有效 token 与更新分母，本项已有覆盖；精确反例与严阈值反退仅留日报。

## Post-Training Reshapes LLMs v1：探针迁移分能力验证

- [§§3–5、Tables 1–3](https://arxiv.org/html/2504.02904v1#S4)用 Llama-3.1-8B / Mistral-7B-v0.3 家族的 base、Tulu SFT、Instruct 检查。真假配对 patching 的**归一化影响图**位置近似保持（Llama 的 cities 有 238 对，base/instruct Pearson `0.9923`）；这定位影响，不证明知识参数原位不变。跨 checkpoint patching 前向较常成功、后向常弱，不把整套 post-training 简化成 SFT 或某一算法。Llama 真值探针按五训练集→一测试集，cities 在 instruct 原生/从 base 转为 94.65/95.91%，animal_class 是 98.75/96.46%，所以能迁移不等逐任务更好，也不等 open-ended factuality。
- [§§6–8](https://arxiv.org/html/2504.02904v1#S6)中 refusal 相关方向的 base→post 迁移明显不同于真假探针；测量依模型、提示形式和关键词型 refusal score，不等安全性，亦不以输出拒答证明系统安全。只采防守性独立回归结论，不采介入步骤或规避示例。最后层选定 entropy-neuron 分析不足以解释受测 confidence 差异，不排除其他层/机制。仅报告这组有限的测量/反证，不把方向排名或介入效果写进 Books。

## APIGen-MT v1：先验收任务蓝图，再采样成功轨迹

- [§§3–4](https://arxiv.org/html/2504.03601v1#S4)区分蓝图的结构检查、预设工具动作在模拟环境实际执行后的状态差分、以及多裁判对状态效果与用户意图的语义对齐；多数票不是环境执行。采轨迹时由合成用户分步透露需求，再比最终环境状态和期望答复，每题至多尝试三次，只保成功的独特轨迹。失败轨迹被丢弃，生成、试验、模型裁判和稽核都计费。Fig. 5 到约 70% 的任务收集成功率及 2.5× 是 reviewer + reflection 的整条任务收集链结果，非单个 verifier 消融或线上解决率。
- [§5 Tables 1–3 与 §6](https://arxiv.org/html/2504.03601v1#S5)：用成功轨迹做 filtered BC，并与其他功能调用/Agent 数据混训；BFCL v3 当时榜 70B 总 78.19%、多轮 75.12% 不拆成训练因果。默认模拟用户的 τ-bench Retail+Airline 平均 70B 56.2% 对基座 38.2%，但 o1 为 63.9%、Claude 3.5 Sonnet (new) 为 60.1%。改用 BoN 用户模拟器，Retail 五轮的方差同时变了（例如 xLAM 9.7→4.0、GPT-4o 11.1→2.6）；模拟器稳定性和 agent 可靠性不等。限定沙箱、同套 APIs/规则、语义裁判与成功选择偏差；[作者官方仓](https://github.com/SalesforceAIResearch/xLAM/blob/main/README.md)标 04-15 开放 artifact，不回写本窗。已在 `TRAIN-DATA` [Ch27 §Synthetic data](../../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) 实写单段，并获[实际 POST](INDEPENDENT.md#apigen-mt-的实际-books-写后复核)。只整合任务入池与轨迹入训双验收，不改 Ch78，Ch27 写权已释放。

## Reasoning Scaling v1：图补边的训练损失与推理留出分离

- [§3 / Fig. 1](https://arxiv.org/html/2504.03635v1#S3)是 FB15K-237 现实知识图，模型从该图的训练三元组从头训练；不是 §4 的合成图。相同训练步数下，模型增大可继续降低 train loss，同时 held-out 补边 test loss 呈 U 形；相同步数不等相同 FLOPs、独立 seed 或开放自然语言推理，在此只能支持容量增大不是单调保证，不能由曲线证明唯一原因是记忆。
- [§4–5](https://arxiv.org/html/2504.03635v1#S4)另构造合成图，只将能由训练三元组推得的 held-out 边送入测试。Fig. 3(a) 最优模型大小随训练步数变化，在所测合成图约 4k 步后趋稳；后续图消融和拟合固定 10k。Fig. 4 对作者构造的图搜索熵与最佳离散模型大小线性拟合 `R²=0.85`，再用 §3 的同一 FB15K-237 交叉核对，不是另一独立图；关系/三元组数量以及图结构会改变工作点。共同数据生成器、最佳格点估计、预算与选择偏差及未做自然语料验证都是界限。仅报告 `WORLDVIEW-SCALING-LAW`（Ch7）相关的受限反例，不写通用规模公式或认知定律。

## RMB v2：BoN 区分度是新增证据，不是 PPO 验证

- CS Replacement #488；[v1](https://arxiv.org/html/2410.09893v1)已有 pairwise/BoN、与外部 BoN 对齐的验证及多数票置信加权反侧。[v2 §4、Appendix D.3 Tables 7–8](https://arxiv.org/html/2410.09893v2#A4.SS3)给出新增分组：同一模型集 BoN 分数的跨 RM 标准差较大（helpfulness `0.121 / 0.076`、harmlessness `0.132 / 0.069`，斜线后为 pairwise）；Table 7 的 BoN−pairwise 平均降幅在判别式和生成式两组不同。例如 harmlessness 降幅分别为 `0.158` 和 `0.222`。这是本榜 RM 样本在更难的多候选选择中的分散度，不是标准误、检验显著性、对人类更准确或新训练证明。BoN 的任务分母按多选候选且可能多个可接受赢家，不能当成重复的独立 pairwise 样本。
- 保留 [v2 §5/Appendix E](https://arxiv.org/html/2410.09893v2#S5)的反侧：下游采用外部 BoN，未做完整 RL/PPO 验证，不能把 benchmark 相关转为对齐因果；一致性加权会改变有效难度/人口，不来自 v2 首创。只采用新增诊断证据，不重复评分；独立确认仅报告，不从 spread 较大推出 Books 新准则。
