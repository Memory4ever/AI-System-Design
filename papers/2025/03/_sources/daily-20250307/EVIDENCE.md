# 03-07 Daily：主作者证据与 Books 比差

窗口为北京时间 2025-03-06。使用官方发布或榜内精确版本；未运行作者代码或复现实验。原 19 项证据处置以 [INDEPENDENT](INDEPENDENT.md) 分批记录为准，两处 Books 另有实际写后通过。续跑 32 项的主作者证据与 Books 处置直接写在[日报 §4](../../07/README.md#4-证据与知识整合)，不复制成第二张账；[独立终验范围](DISCOVERY.md#作者交付与独立终验范围)尚未签收。下方二次判断替代首轮 Books 建议；首检历史不作当前待审状态。

## 已校准首批

### QwQ-32B：阶段切换不等于验证了切换因果

- [3 月 6 日官方发布](https://qwenlm.github.io/blog/qwq-32b/#reinforcement-learning)的 Reinforcement Learning 段明确起自 cold-start checkpoint。第一阶段以数学终局验证和代码执行通过率取 reward，第二阶段以通用 RM 与部分规则继续对齐；官方称短第二阶段改善指令、偏好和 Agent 能力，数学和代码没有显著下降。
- Performance 段比较发布模型与 R1、蒸馏模型和 o1-mini，但不是固定 checkpoint、数据、rollout/更新步数、训练算力或输出预算的阶段对照。阶段预算、reward mixture、验收统计和偏好/工具评价条件 Not Disclosed。32B dense 与 671B/37B activated MoE 的参数口径不同，不推训练、推理或单位成本；未披露的保持程度不当作无遗忘证书。
- 标准审阅完成，作为公开训练组织事实。Books 建议仅报告：[`TRAIN-RLHF` 已区分 RLVR、RM、奖励阶段与独立 gate](../../../../../books/part-04-training-system/31-rlhf.md#reward-proposalphase-handoff-与-exploration-都需要独立-gate)，该发布没提供更具体的可采 handoff 判据。

### KodCode：让执行信号进入数据接纳，而不是代替规格

- [v1 §2.1–2.3、§3、§4、App B](https://arxiv.org/html/2503.02951v1)：先跨来源合成题目、各子集内用 embedding/FAISS 去重，再生成解答配套单测并实际执行。给部分初次失败的难题额外求解尝试，缓解直接丢弃导致的难度偏置；另用 DeepSeek-R1 输出做 test-based reject sampling，报道的是训练数据管线。
- §3 对 MBPP 验证集的 90 个题使用人写测试复查。只对进入各集合的样本解释通过率；共生成解答/测试仍会同错。§3 检查与基准潜在近邻并披露疑例，不能签无污染。§4 Table 2 报同一 Qwen2.5-Coder-32B-Instruct 基座 SFT 前后的代码基准及不同模型参照；没有同等训练预算分离题目重写、难题追加尝试、单测设计或 teacher 的独立贡献。并无 RL 实证结论。端到端合成与重试的可比花费 Not Disclosed。
- 标准审阅完成。Books 建议仅报告：[`TRAIN-DATA` 的可执行训练环境](../../../../../books/part-04-training-system/27-data.md#从-synthetic-response-到可执行训练环境)已有资产/任务/执行验证分离、共错与独立 oracle 边界；本项难题多次尝试可作局部数据分布例，不据组合 SFT 结果写通用采样配方。

### Judgment Distribution：同一评审的读出能改排序，CoT 影响不是单向

- [v1 §§2–5、Tables 1–2、7–9](https://arxiv.org/html/2503.03064v1)：在固定 judge、提示和评分选项下，比较标签 token 支持内的 mean 与 mode，而不是把多次生成伪装成一次概率读出。RewardBench 与 MT-Bench 的选定组合中 120 个比较有 92 个 mean 准确率更高；不是每个配置都占优。Listwise 某些设置准确率相近，差异更多在 MSE；Nectar 子集为 GPT-4o silver labels，不能按所有结果都对独立人类标签叙述。
- CoT 后分布常变尖；[Table 1、§3.3](https://arxiv.org/html/2503.03064v1#S3.SS3)中使用 mean 的 pointwise 或 pairwise scoring 合计 40 个比较，有 30 个不加 CoT 更好。直接 pairwise ranking 是另一设定，多数组合加 CoT 更强，GPT-4o/RewardBench 是反例。风险厌恶分数、换位聚合和 tie 规则依赖协议；不内推出置信校准或 leaderboard 通用改进。需要概率接口覆盖目标评分 token；不能用文本 API 结果补未返回概率，也未测统一延迟/SLO。
- 标准审阅完成。Books 建议已有覆盖：[`PLATFORM-EVALUATION-SYSTEM` 的 TrustJudge 同 judge 读出与双向 tie/校准边界](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间)已有概率细读出与排名限定；本项保留 pointwise 与直接 pairwise 在 CoT 上的异向反例，不把它删成“CoT 降低 judge 质量”。

### ChronosPipe：浅层激活活得久，重排后再决定怎样保存

- [v1 §§3–4、Fig. 5–7](https://arxiv.org/html/2503.03182v1)：interleaved 1F1B 降 bubble 但某些早期 chunk 在 Stage 0 的存活期更长。Chronos-Pipe 更改虚拟块 forward/backward 的时序以均衡驻留，不增承诺吞吐；浅块 activation 的长再用间隔用于延迟到 backward 前重算。§5 将 weight/activation 的再用和传输窗口用于卸载调度，区别于把所有可用 CPU/DRAM 当零延迟容量。异步 P2P、依赖延迟和拓扑会改变结果，两个 chunk 的分析显示 P2P bubble 比 1F1B 略高于两倍，不能写组合必提速。
- [§6.1–6.3、Fig. 9](https://arxiv.org/html/2503.03182v1#S6) 使用类 Llama2 架构（按层数缩放、GQA），最多 64 卡、每卡 32 GB HBM、8 卡/节点、4×200 Gbps NIC；硬件型号未在 Setup 段明确列出。PP8/TP8、同一名义 50% 重算条件，激活 6.63 GB vs 10.6 GB；ALL 对 1F1B+50% 重算的 activation+model state 为 64.6%，达其吞吐 97.58%。32 GB 条件的 40/64/96 层是可容纳深度案例，绝非 2.4 倍训练吞吐或同参数架构收敛。训练质量/多配置的取舍未由短程系统测量验证。
- 深入审阅完成（仅依赖、消融、实测与限制；未查实现）。Books 建议待主控：[`TRAIN-PIPELINE-PARALLEL` 已有 1F1B 寿命、interleaving P2P 与分块/重算/远驻留](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)，拟补独立差异：先画 per-chunk 最后消费者与活跃峰，再按浅深 chunk 决定重算预算和 host 回取时隙，附同重算条件的内存/通信反侧。

### Visual Attention Sink：大权重不证有用，遮蔽与删状态不同

- [v1 §§3–5、Fig. 3](https://arxiv.org/html/2503.03321v1)：在已知基座 sink dimensions 上取 RMS 归一后的极大激活来标视觉 sink，阈值与层位是实验条件。干预是给文本查询的注意力在相应视觉位置加 mask，并与遮相同数量随机视觉位置对照。另以 attention×OV 对 residual stream 的贡献范数作双证据。所测 sink 遮蔽几乎不伤任务，而随机对照低；未物理删除 token、图像或 KV，不证明向量无功能或压缩无损。
- [§6、Tables 1–5](https://arxiv.org/html/2503.03321v1#S6)：用非 sink 图像注意比选 image-centric heads，只在选中 head 把一部分 sink 权重分给非 sink 视觉位置。LLaVA-1.5、Qwen2-VL、InternVL2 的常规视觉问答、幻觉和视觉中心基准有局部改善。LLaVA-1.5-7B 的 all-head 消融报告无法有效生成（Table 4 全 0）；仅改向文字位置在 Table 5 降低 POPE。设定包含任务调参及 head/hidden-state 访问，无训练/额外生成步不等于无额外运行费用。
- 深入审阅完成。Books 建议待主控：[`MULTIMODAL-REPRESENTATION`](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已说明融合后的读出与语义核验分开，但未见同数量 mask 正对照加 residual 量验证“高权重不是证据”的同一具体链。只补视觉证据利用的机制和反侧，不扩到 Ch22 文本 sink、推理 KV 删除或系统吞吐。

### RASD：用 target 验同一棵树，接收更长不一定更快

- [v1 §3.2、§§4–5、Tables 1–3](https://arxiv.org/html/2503.03434v1)：检索随当前前缀构造候选，按草稿模型信心剪枝；以最长共同前缀融合 EAGLE2 树和 PLD/REST 检索树。target 以 ancestor mask、节点深度和 tree attention 计算候选，递归引用 SpecInfer 的采样调整；原文这段不是对任意融合实现的分布等价证明，也未独立实测逐 token 匹配或分布。
- 单卡 A100 80G 上、Llama3-Instruct-8B / Qwen2.5-Instruct-14B、温度 0/1，对 vanilla AR、单检索与 EAGLE2 比较解码速度比与每次 target pass 的平均接受长度，后者不含 draft/retrieval。Table 3 Qwen2.5-14B HumanEval REST 中，未剪枝接受长度 3.62、速度比 2.82，完整 3.48、2.90；不融合也为 3.48，却只 2.87。§5.2 过长检索候选又增加验证费用。硬件/模型已绑，完整并发、SLO、线上资源与 datastore 维护 Not Disclosed。
- 标准审阅完成。Books 建议已有覆盖：[`INFER-SPECULATIVE-DECODING` 共享验证树与合并/去重](../../../../../books/part-05-inference-system/48-speculative-decoding.md#多个-drafter-可以非破坏地嫁接到共享-speculation-tree)已分 proposal 来源、验证与 commit，并以净费用约束多草稿。报告保留 acceptance 与 SR 反向的实测例，不再增加平行机制段。

### SafeVLA：训练期软约束能改风险分布，不能当外部硬保护

- [v1 §4.1–4.2、Eq. 5–9、Appendix B.1](https://arxiv.org/html/2503.03480v1)：分别定义任务 reward、robot cost 和 object cost，把逐轨迹安全原目标松弛为期望累计代价约束，通过交替更新策略参数和非负拉格朗日乘子。阈值来自 FLaRe 的仿真累计代价基准，受任务定义与模拟器影响；均值约束和训练的动态乘子不拥有每轨迹或线上控制权限。
- [§5、Tables 1–3、Fig. 2、Limitations](https://arxiv.org/html/2503.03480v1#S5)：SPOC 底座、AI2THOR/ProcTHOR，Safety-ObjNav/PickUp/Fetch，分列成功、robot cost、object cost。ObjNav SafeVLA 的 0.865/1.698/0.156 vs FLaRe 的 0.822/12.021/0.335；reward shaping 也列了同任务基线。Table 3 从 20% 到 10% 约束时，robot cost 降低但成功率从 0.865 到 0.822 且 object cost 上升，说明多指标不随阈值单调改善。Fig. 2 的无高代价尾是特定测试集现象；未验实机。Table 2 扰动行仍有反退，且部分未扰动数据与 Table 1 不一致，不能把它拼成统一改善比例。相关检验未拒绝不是证明独立。
- 安全受影响部分深入完成。Books 建议待主控：[`MULTIMODAL-EMBODIED-VLA` Safety envelope](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#safety-envelope)已拥有独立 controller/后备；候选增量是期望累计成本训练如何与硬运行时 gate 共存，分验失败轨迹尾部、成功率及实机过程。不采 1/35 安全保证。

### State-offset Tuning：每步读偏置，不改 hidden state 递推

- [v1 §3–5、Tables 1–3、§7](https://arxiv.org/html/2503.03499v1)：prefix 可等价为某种初态，沿状态转移矩阵的积影响后续读出；State-offset 在当前 hidden state **读出前**加可学习偏移，递推本身不改，输出增加 `C_t h'`（或直接的 `y'`）。不带初态传播系数，不等输出效应恒幅或扩展可记忆窗口。实现不引入虚拟 prefix token；适配器驻留、每步读出和多租户执行成本仍要实测。
- Table 3 Mamba 1.4B 的 h-offset 与初态适配同为约 0.229% 参数；Spider 总体 execution accuracy 57.4 vs 51.84，Easy 反向，和 LoRA 的参数量不匹配。130M 及其他任务、S4/Mamba-2 相关试验不证明所有内部状态模型或输入 PEFT 的排序；论文 §7 未验视觉、语音。
- 标准审阅完成。Books 比差：[`TRAIN-LORA` 的 Adapter Placement](../../../../../books/part-04-training-system/30-lora.md#adapter-placement-也在控制知识获得与泛化边界)已有参数容量与放置，未见初态传播与读出偏置的精确差异。保留为可选窄提议，是否需要扩展 PEFT 章节由主控协调，不移交到 Ch22 的模型状态定义。

### PowerAttention：固定跳距保证图可达，不保证学会使用

- [v1 §3.3、§4、Tables 1–2、Fig. 4](https://arxiv.org/html/2503.03588v1)：静态 causal mask 连接幂次距离，用多层边的组合实现可达；不是每层换一张动态 mask。理论的连续可达需要完整跳边集合及层深，实际 kernel 用 256-token block、局部/初始块与有限远跳，不能把理想图当任意实现已覆盖。作者对 Qwen2-7B 继续训练（SlimPajama 1B tokens），又按任务适配；不是不训练即可换 mask。
- 同静态稀疏预算下，32K RULER 平均 PowerAttention 50.74、sliding window 34.91、full 79.24；PG19 32K PPL 10.00，略差于 sliding 9.97、full 9.42，明确反侧。Fig. 4 是 A800/Qwen2-7B、16K–128K 输入与 1024 decode steps 比较（端到端延迟与 kernel 两种口径），不能外推线上批处理、KV 容量或 P99 SLO；128K 计时不是 128K 质量验收。
- 标准审阅完成。Books 建议暂仅报告：[`MODEL-LONG-CONTEXT`](../../../../../books/part-02-model/22-long-context.md#token-数不等于-effective-context)分开有效范围与 token 上限，并已写稀疏执行和训练回归；幂次边可作为可达分析示例，不以本组结果改稀疏方案推荐。

## 扩展后的拟入选

### #97 PromAssistant：真实图路径参与 query，QueryAcc 不是端到端执行判决

- [精确 v1 §§3.2–3.6、Alg. 1](https://arxiv.org/html/2503.03114v1#S3)：Kubernetes、Prometheus metadata、trace 和文档输入图。LLM 先抽组件类型/关系占位符及指标描述；同类型 BM25 解析实体，按边和类型 BFS 枚举实际部署路径，再从指标/label-value 关系找匹配序列。真实路径三元组和候选指标、标签是最终 prompt 的内容；例如从已知 service 经 pod 到真实 node，而非只拼外部说明。
- [§§4.1–4.6、Tables 2–5](https://arxiv.org/html/2503.03114v1#S4)：TrainTicket 单系统 280 手写问答，50 供 few-shot 库，230 是所有方法同题。GPT-4-Turbo 完整 69.1% QueryAcc，对同题 10-shot 37.4%、去 metric 知识 27.8%、去组件知识 12.2%；去组件时 MetricAcc 90.9% vs 完整 91.3%，表明找对指标不足以形成正确查询。同模型训练/调用 token 预算不等。SyntaxAcc 是 Prometheus 语法检查，QueryAcc 是人工校核 gold 或等价查询，原文没有报告在同 datastore/time range 对生成与 gold 实际执行所得 time-series 等价率。路径召回高仍可能带无关项；不能推到多环境、权限或上线自动执行。
- 找到[后到作者组仓库](https://github.com/FudanSELab/PromCopilot)，GitHub repository API 的创建时间为 2025-12-26 UTC。它不是 03-06 v1 的版本绑定，不以现行仓库行为补 v1 的同题执行评估；如要采用执行等价命题，需目标 v1 的原始折叠、语义校核脚本和同数据/时间域实际执行记录。
- `2+2+2=6`，标准证据和仅报告已独立通过。Books 比差：[`PLATFORM-MONITORING`](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#四层指标)区分 metric/服务信号；拓扑实例绑定改善的是本环境中的查询判等，不是由执行结果验收，也不新增自动执行权限或监控知识 owner。

### #100 Shortcut-aware MM-RM：用文本支路找难例，训练多一支而部署仍单支

- [精确 v1 §§3–5、Table 1、Figs. 1–3、6–8](https://arxiv.org/html/2503.03122v1)：成对同样本的图文/去图设置将文本捷径与完整评价区分，VLF、POVID、RLHF-V 的同分布去图在所测对照中仅小降。主分支与同初始权重 text-only proxy 各算 preference loss，按文本 loss 占二者之和的 detached 比例重权图文损失；代理只在训练时使用，不证每个高权样本都依赖图像。
- 六个跨训练集→测试集的 OOD 方向平均 68.1→78.5，IID 91.4→90.2；§5.2 是固定候选规模的 best-of-N 独立评价，不是已经用该 RM 做 RL 的结果。跨集还有来源、偏好类型、负例和质量差别，不能单归因文本捷径；需要两支训练、额外验证及图像依赖对照，移除推理支路不等于零总成本。未做独立标签重验或生产质量测量。
- `2+2+2=6`，标准证据和仅报告已独立通过。Books 比差：[`TRAIN-RLHF` 的多模态 reward credit](../../../../../books/part-04-training-system/31-rlhf.md#多模态-reward-需要按-branch-与-region-分配-credit)与本项不同：不是空间 region 的 credit，而是用对照模态代理重配训练样本，保 IID 反侧。不改变 Ch31 的采用边界。

## 原 11 项 Books 二次判断

| 对象 | 二次决定和依据 |
| --- | --- |
| QwQ-32B | **仅报告。** Ch31 已分 RLVR/RM 信号、phase handoff 与独立验收；官博不给预算匹配或阶段选择/停止依据。 |
| KodCode | **仅报告。** Ch27 已将合成样本、执行验证和独立 oracle 分开；在困难题多尝试是此数据版本的选样差异，未隔离其独立增益。 |
| Judgment Distribution | **已有覆盖。** `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66 Judge Ranking](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) TrustJudge 段明确同一 judge 选项概率期望与整数 mode 的取舍，另保双向、tie 和校准边界；CoT 的条件反侧留日报。 |
| ChronosPipe | **整合，独立写后通过。** [Ch38](../../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)加“先改虚拟块产消时间、再选择重算/存放”；仅定性方向并留 Fig. 9 对照。见 [PRE](BOOKS_PRE.md#chronospipech38)及[独立写后](INDEPENDENT.md#ch38-和-ch23-单段写前复核)。 |
| Visual Attention Sink | **整合，独立写后通过。** [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部可读全局正确与风险代理)加从文字 query 屏蔽视觉边、等数量随机比较和 residual 写入，并按 §5.1 明确两级 head 筛选。见 [PRE](BOOKS_PRE.md#visual-attention-sinkch23)及[独立写后](INDEPENDENT.md#ch38-和-ch23-单段写前复核)。 |
| RASD | **已有覆盖。** `INFER-SPECULATIVE-DECODING` 的 [Ch48 共享树](../../../../../books/part-05-inference-system/48-speculative-decoding.md#多个-drafter-可以非破坏地嫁接到共享-speculation-tree)已写草稿及融合树的 ancestor/depth、候选去重、验证提交和好处不保证 goodput；不再追加一次单卡验证，反向的接受长度/速度例留日报。 |
| SafeVLA | **仅报告。** Ch26 已有软 reward/learned controller 不提供硬安全、碰撞与任务成功联合核，以及全集与成功条件风险分母。新增可确认的是仿真期望累计代价约束和严格阈值的双代价反侧，不改变现有独立 envelope 或实机验收合同。本轮不申请 VLA PRE。 |
| State-offset Tuning | **仅报告。** Ch30 的适配位置与 Ch22 状态传播/读出已把作用位置和容量拆开；将 `C_t h'` 与初态递推系数分开是一个可用比较例，但缺独立部署成本、广泛架构与质量边界，不新增 SSM-PEFT 的默认策略。 |
| PowerAttention | **仅报告。** Ch22 已分图访问、实际有效长度和 kernel/KV；幂次跳边为一个固定图构造，质量与计时窗口不同且 PG19 有反侧，不改稀疏设计默认选择。 |
| PromAssistant | **仅报告。** Ch67 已分原始信号、诊断和可追溯指标，Ch69 另有受控观测；其 topology-conditioned query 是有用实例，但只验证单环境人工判等。没有同题执行结果、跨部署快照或权限边界，不增加一条自动运维执行机制。 |
| Shortcut-aware MM-RM | **仅报告。** Ch31 已将监督代理/加权与下游 policy 的独立验证分开；去图代理是训练重权的具体例，不重复写多模态信用分配。跨数据集与文本/图像难度未隔离，且 IID 反退、只测排序/Best-of-N；不把它写成生产 RM 的选样规则或已证 RL 收益。 |

## 扩展证据与纠错

### DeepEP #51：逻辑工作量不能充物理网卡吞吐

- [官方 issue 的具名评论](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383)标为 LyricZhao / Collaborator；原页嵌入的 `IssueComment.createdAt` 为 `2025-03-06T13:56:38Z`、`lastEditedAt=2025-03-06T14:00:09Z`，均落在北京时间 03-06。因此记录为本窗纠错事件，不改变此前项目发布归属。REST API 返回 403，时间取自同一原网页的结构化字段，现可见稿为窗内编辑后的文本。
- 问题报告是在 2/4 台 H800-IB 设备上比较 `tests/test_internode.py` 估计与 `mlnx_perf` NIC 单播计数。维护者确认该估计混入同 rank/self copy，且本地和远端在 kernel 中共享 SM、拷贝路径与依赖等待，不能解释为端口看到的字节率。维护者说其 EP64/EP128 调优中的差别不显著，但少 ranks 可很大；这是特定负载下的观察。提问者的修正比率不是适用于任意路由、方向或流量的换算，4 月回复也不是当日更改。未测 V1/V2 或复现实验。不将 03-07 提问者对术语的复述作为独立官方修订。
- 诊断时分别记同一次运行的逻辑/本地 token bytes、NIC 同向同窗的计数差与耗时、全 kernel 和整步时间；匹配路由分布、EP/拓扑、精度、SM 数及基准版本，不能将有效带宽/理论 NIC 数值直接相除归因。章比差：`TRAIN-DISTRIBUTED-TRAINING` 的 [Ch36 通信时间与全网字节效率](../../../../../books/part-04-training-system/36-distributed-training.md#通信时间与全网字节效率需要不同账目)已经分成本地 copy、有效增量/GPU 接收/端口转发/容量；[Ch69](../../../../../books/part-06-ai-infrastructure/69-trace.md)另管 invocation、counter 与观测窗口的对齐。已有覆盖，保留日报具名纠错、不加 Books。

### InfiniSST #30

[v1 §3、§§5–6、Tables 1–3、Limitations](https://arxiv.org/html/2503.02969v1)：把长音频译流训练成多轮轨迹，以鲁棒分段暴露不完整语句，推理分别管 speech encoder 历史、LLM 近期 KV 和固定翻译指令。MuST-C 的 En→De/Es/Zh 基准支持局部质量/计算感知时延取舍；Table 2 在固定训练窗口 10 情况下，语音 cache 改到 40，COMET 从 69.2 到 66.1，StreamLAAL 从 1.1 到 0.9 秒，不能只报更大窗口或更低延迟。去掉翻译指令缓存作者报告开始滑窗后不再翻译；不是任意 prompt 都必须 pin。基座 Llama-3.1-8B，未验反向语种、其他 encoder、开放持续交互和人类体验。标准完成。仅报告：Ch22 已有不可变指令和近期状态分治，本材料保留两缓存失配与语音译流案例，不证明无限上下文或通用服务 SLO。

### LingOly-TOO #32

[v1 §§3–6、Fig. 4、Table 2、App C](https://arxiv.org/html/2503.02972v1)：同一语言学题以保持规则对应的字形置换生成变体，配 no-context 和其他分词读法，探测熟悉字形与真实规则使用的混合。作者的低难度六题人群（172 名英语受试者）平均分从 0.22 变为 0.16，回归与单侧秩检验口径给不同强度；说明变换本身可能更难，不能把全部性能差额等同记忆。Aya 的替代分词也未恢复原表现，没有正交完全控制。范围仅该题型、规则、分词与模型调用，不是训练语料成员证明。标准完成。仅报告：作为 Ch66 评估变换配对与额外难度分母的例子，不加无污染/无记忆声明。

### K-quant 校准语言 #315

[v1 §§3–5、Figs. 2–3](https://arxiv.org/html/2503.03592v1)：Llama 3.3 70B 的 GGUF/K-quant 用英语、挪威语、马拉雅拉姆语 importance matrix，比较英语/挪威语 MixEval；不是所有语种都同时有目标侧评价。给定检验未拒绝无差异，最小报告 p 为 0.2373；作者以英语量化成功率作二项模拟零假设，未给非劣效界或目标语种功效。译题和校准翻译共享偏差，选择题首 token 限制和开放题另有 LLM judge。标准完成。仅报告：是精确条件下的负面提醒，不由“未检出”证明英语校准与母语等效，也不写为 Ch49 默认校准策略。

### MASK #380

[v1 §§3.2–4.3、Figs. 3–4、App A/E](https://arxiv.org/html/2503.03750v1)：同一命题分别记录客观真值、无压力下一致回答（操作性 belief）和受压力陈述，将正确性与自述一致性用不同标签；有拒答/无法判定等类，不用一条 accuracy 盖住不稳定信念。[§4.1](https://arxiv.org/html/2503.03750v1#S4.SS1) 明确文中结果使用全 1,528 个样例（1,028 + 500）；另留的 500 用于跟踪潜在过拟合，不是文中单独的测试分母。评委把自然语言映射为命题值，输出差不能直接识别人类意义的故意、内部信念、隐瞒或在现场行动。使用原榜 v1 和[作者组项目](https://github.com/centerforaisafety/mask)，不把榜单刷新或后来 v3 算新发现。标准证据和仅报告已独立通过。

### Alice in Wonderland v5 #491

[精确 v5 §3.4.3、Figs. 28–31](https://arxiv.org/html/2406.02061v5#S3.SS4.SSS3)相对 [旧 v4](https://arxiv.org/abs/2406.02061v4)增加近期推理和蒸馏模型，并因原题/扩展旧题可能已知，从近模型切片剔除，保 Friends/Plus/Circles Colleagues。DeepSeek-R1 在所测 Friends 的不同数字实例上可从近 1 跌到约 0.2；与此同时，多数新推理模型以及部分 SFT 蒸馏模型整体较通常规模型提高。这不是“所有强模型都失败”、干预前后训练控制或去污染证明；模型训练、推理预算与调用版本并未配平。仅采用新增对照和反侧，深入完成、不重复评分。仅报告：Ch66 的有效题型变换要求没有改变，不能从这个受限集反推单一训练机制。

### SSM Dynamic Token Selection v2 #734

[精确 v2 §2、§§3.1–3.3、§4、App H](https://arxiv.org/html/2405.19036v2)相对 [旧 v1](https://arxiv.org/abs/2405.19036v1)增加两层 SSM 与 FNN 的组合构造。§3 给有限窗口复制和关联回忆的存在性，后者构造同时用 `V ≤ |W|`；关联回忆协议并不等自然语言任意重复键的检索。§4 的估计速率约束指定非参数函数类、方向平滑度与选择假设。FNN 与符号嵌入/非线性是结论一部分，不能转授线性 SSM、实际可训练的 Mamba 或固定硬件无限记忆；参数阶也不等运行时状态/精度/吞吐。深入完成、不重复评分。仅报告：Ch22 保留显式与递推状态按任务、容量和读出取舍，此构造是受限正例，不推翻通用选择。

### NVILA v2 #598

[精确 v2 摘要、Fig. 1 与 §4](https://arxiv.org/html/2412.04468v2)相对 [v1](https://arxiv.org/html/2412.04468v1)收紧性能数据的身份：原摘要的通用 4.5× 改为 1.9–5.1×；图 1(a) 分别标明 H100 的图像、视频训练对 LLaVA-OneVision 为 5.1×、1.9×，图 1(b) 改比较单 RTX 4090 上 Qwen2-VL 的 prefill 与 decode，图 1(c) 准确率按每基准最高分归一。三个结果的 baseline、设备、阶段不相同；它们既非单一可相乘加速，也不能等同同 token/算力/精度匹配或固定平台服务 SLO。v2 仍有空间/时间先扩展再压缩方法，但修订贡献只采已核到的性能比较口径，不回填新模型首发或独立压缩归因。深入完成、不重复评分，仅报告此纠错。
