# 2025-04-25 Daily：作者证据与 Books 比差

北京时间 2025-04-24；首批五项与两项重要修订沿用[独立准入](INDEPENDENT.md#dirac-首批五项准入与两项重要修订)。下文仅作者正式审阅，未运行代码或复现实验，不代签独立正式复核、Books 或日级。

## 首批七项

### Anthropic SDF（6，标准）

[作者原文 Basic Science](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/#basic-science)仅核无害知识的行为测量及反侧。多选复述、从固定选项辨别、没有给选项的开放答题、给出两种说法后用自由文本选择，是不同输入支持和评分条件。正确率口径是与注入说法的一致，不是真实世界正确率；开放作答按已回答项计，不把未答计作同分母上的一致。图中非敏感的玩具物理例子显示：模型可按合成说法完成派生题，却在两种说法明示后选原知识。说明既不能只从复述判跨任务迁移，也不能从单例读出内部“信念”的唯一真值。采样与分条件判分都需成本；不依据开放题匹配率直接选部署模型。本次不审或记录训练实施、双用应用或规避。**已有覆盖**：`PLATFORM-EVALUATION-SYSTEM` [Ch66 多选接口](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多选接口先固定候选机会再解释能力与安全) 已分候选信息、读出模板、原能力与诊断变体；此处为非敏感范围的实例，不加书段。

### New #17 HPU v1（7，深入）

[§IV-B/C](https://arxiv.org/html/2504.16112v1#S4.SS2) 把 decode 的 attention 和驻留 KV 交 HPU，GPU 保留线性计算等路径，GPU 和 HPU 在不同子批上错时工作。GPU 侧生成的 Q/K/V 及结果仍要跨设备；prefill 后的初始 KV 搬入不能与逐步通信混为零。硬件 [Table I / §V-A/B](https://arxiv.org/html/2504.16112v1#S5) 区分目标 HPU 144 GB/4,900 GB/s 与 FPGA U55C 原型 16 GB/460 GB/s；板卡没有 GPU-HPU 直连，通过 CPU。小 DMA 有效率损失，实际按 head 聚合为大块传输；实验用 batch 并行规避 head 并行的主机合并成本。原型为 MHA 优化，支持 GQA 不等同已测同吞吐，缓冲或 PCIe 节拍变化时仍需再验。

[§VI-A–C/Fig. 7](https://arxiv.org/html/2504.16112v1#S5.F7)：真实 L40S + 最多四 U55C，PyTorch Llama-2-7B、合成 1K 输入+1K 输出。L40S-only 只能到 B16，B32 及以上 OOM；四板 B64 的 4.1× 以 L40S-only B16 作归一，不是等 B64 加速，B8 收益小；生成阶段网络约 10% 也不代表任意形状或生产 tail latency。H100 NVL 只实测 GPU-only，§VI-D 的目标器件组合及大 batch 的完整 MFU 是推算；§VI-E 实测能效以插座负载减去 idle 为分母的增量功率，非总机房/全天成本。**仅报告**：`INFER-GPU-MEMORY` [Ch54 异构近数据](../../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)已分放置、传输、微批和平衡；此板卡是可行点，不由异构估计改通用默认配置。

### New #204 QuaDMix v1（6，标准）

[§3.1–3.4](https://arxiv.org/html/2504.16511v1#S3) 先在各域用多个质量分数算 token 加权排名，再用各域不同的单调曲线规定每文档期望采样次数，域占比和质量选择同时变；不是泾渭分明的两次选择。大池用 10,000 文档估计百分位映射；特征提取、3,000 个 1M 参数代理各训 1B token（[§4.1](https://arxiv.org/html/2504.16511v1#S4.SS1) 报约 1 H100 GPU-hour/个）、LightGBM 拟合和 100,000 个参数候选的代理搜索均有成本，不拿小代理排序当真实全局最优。

[Table 1 / §5](https://arxiv.org/html/2504.16511v1#S3.T1) 同为 530M 从头训 500B token；`Selected Token` 是筛出的池（30B/72B/500B 等），不是整个训练消费量。30B 池下单质量 FineWeb-Edu 平均 37.4，OH 39.0，BMK 39.5；BMK 代理目标用了五任务训练集，并非五任务全盲外推，[Table 3](https://arxiv.org/html/2504.16511v1#S5.T3) 的 HellaSwag 56.5→56.1 亦反向。不能把结果归单一质量分或独立域配额，更不证全尺度节省。**仅报告**：`TRAIN-DATA` [Ch27 Recipe Search](../../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search) 已分候选、搜索预算、真实 subset 与独立验收；此固定预训量/目标的证明不足以起另一段。

### New #277 Multilingual Training Data v1（6，标准）

[§§3–5 / Figs. 2–5](https://arxiv.org/html/2504.16677v1#S3)：Aya 23 7B/35B 分摘要 XLSum ROUGE-L、指令 Dolly200 的 GPT-4o 评分含换语惩罚、数学 MGSM 8-shot accuracy；三种不是同一准确率。单任务固定英文 10k，西/法/日/简中每语增量；多任务是 15k 英文（每任务 5k）后增加非英语，不是固定总样本或固定任务预算。7B 在单任务的相对英语差距对数学响应较长，其他任务较早趋平；多任务的 7B 最佳平均 MGSM 仍较单任务低约 8%（作者口径），35B 可用 11k 而非 18k 数学样本达到同 68% 峰值，但额外其他任务样本不免费。seen/unseen 分账，摘要的差距仍可保留；部分持出语言的数学题为自动翻译，另有选 checkpoint 和 judge 费用。Llama 3.1 8B 只作 [Appendix B](https://arxiv.org/html/2504.16677v1#A2) 单任务补充，不把 Aya 多任务矩阵外推为其验证。**仅报告**：`TRAIN-SFT` [Ch29 多语校准](../../../../../books/part-04-training-system/29-sft.md#多语校准标签分歧与解释监督)已有语言、任务、监督人口和独立验收，本版不提供通用配比。

### New #278 Offline Robotic World Model v1（6，标准）

[§4](https://arxiv.org/html/2504.16680v1#S4) 的共享 recurrent backbone 后有多个观测预测头，各头条件方差估计 aleatoric，头间预测均值的离散是 epistemic 代理，不能看成已校准的失败概率。MOPO-PPO 从 imagined reward 扣头间不确定性；[§5.2 Fig. 3](https://arxiv.org/html/2504.16680v1#S5.F3) 的 ANYmal D 对照低惩罚在想象得高分却执行评价退步，高惩罚可停住不前，中间值只适用于该测试，不移作机器人参数建议。§5.3 Fig. 4 是三类任务的仿真，原始轨迹覆盖/行为策略不同；§5.4 的真机专家数据、离线学习和演示与之分开。[App. A.4.3](https://arxiv.org/html/2504.16680v1#A1.SS4.SSS3) 承认专家数据没有跌倒/碰撞，缺接触等特权观测使真实路径学习仍不稳；ensemble、rollout 与实机回归各付费，不认普遍物理安全、无仿真对照或长 rollout 误差消失。**仅报告**：`MULTIMODAL-WORLD-MODELS` [Ch25 imagined-state owner](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#搜索价值与策略必须共享同一个-imagined-state-owner) 已把模型偏差、策略使用和真实闭环分开，有限的惩罚扫描不改长期边界。

### Replacement #590 EAGLE-3 v2 → v3

[v2 Table 4](https://arxiv.org/html/2503.01840v2#S4.T4) 与 [v3 Table 4](https://arxiv.org/html/2503.01840v3#S4.T4) 在同 H100、LLaMA-Instruct 3.1 8B、MT-Bench、SGLang B1 原值 158.34/244.10/373.25 tokens/s 不变；引出句、列名和表题由 latency 改 throughput，只收重要口径纠错。无树、链长 3 的文字只显式指 Table 3；vLLM [§4.4](https://arxiv.org/html/2503.01840v3#S4.SS4) RTX3090 与 [Table 5](https://arxiv.org/html/2503.01840v3#S4.T5) A100 不一致不做卡种归因；也不把 B1 吞吐拿去预言不同 batch 或尾延迟。[以前 v1/v2 两次归属](DISCOVERY.md#具名修订定点与下一轮校准)不动。**已有覆盖**：`INFER-SPECULATIVE-DECODING` [Ch48 从进度到真实成本](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 已按真实测量区间、并发和实际提交 token 结算，修订不改该规则。

### Replacement #622 MegaScale-Infer v2 → v3

[v2 §5](https://arxiv.org/html/2504.02263v2#S5) 已用预注册 RDMA buffer，接收方轮询完成队列，并描述可选 layout 拷贝；[v3 §5](https://arxiv.org/html/2504.02263v3#S5) 新分清发送前流上数据生产完成、发送方 completion 确认远端写、接收方确认与 GPU 可见性 flush、后续计算流等待共享标记。v3 不再在这段描述旧的可选拷贝；仅能说描述差额，不能用它确定代码引入/删除日期、宣称所有拓扑零拷贝或无同步。§7.1 补出 vLLM 0.6.6.post1 / TensorRT-LLM 0.15.0，不是同配置重跑新表。忙等、flush、旗标等待与临界路径仍有成本，不将披露直接变收益实测。**仅报告**：`INFER-PD-DISAGGREGATION` [Ch55 Handoff 状态机](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) 已分传输完成、目的状态可用和消费；原件是 MoE 中间张量的具体交接而非一个新 KV 转发合同，不改共享书稿。

## 四个具名续筛的定点证据

[四项独立正式回读](INDEPENDENT.md#四项定点续筛)现均通过，只报告；#270 为表文纠错定点深入，其他三项标准。下文保留作者取证与原建议的形成依据，正文已同步。

### New #80 TeLLMe v1

[§III-A/B、Tables I–II](https://arxiv.org/html/2504.16266v1#S3)：W1.58/A8 将同组输入生成的和制表，投影和 FFN 消费对应三值索引；prefill 单独安排因果块的反向顺序并融合 attention，以片上状态换重复 DDR 读写，而非把 attention 也改成三值运算。同级并行的 Table I 查表核用 52,094 LUT，朴素加减用 59,999，只存半表反而用 61,303；[§IV/Fig. 9/Tables III–V](https://arxiv.org/html/2504.16266v1#S4) 0.7B KV260、250 MHz，Table V 峰值 9.51 tok/s，64-token prefill TTFT 0.55s，Fig. 9 较长 1,024 总 token 时约 8 tok/s。Table IV 预填/解码分别占 122/134 DSP，顶层控制与数据搬运另占 120 BRAM，不能只算矩阵核。Table III 的 6.72 W 是作者列的板级对照值，未说明同手机的功率分母，也不能把项目有完整片上推理算子写成 host 对 tokenization/启动没有任何职责。旧 FPGA 倍率不是同模型/位宽/预填路径，Table V 手机低位模型的 decode 还能快得多，不授等质量或生产 SLO。拟仅报告：`INFER-TENSORRT-LLM` [Ch49 查表的复用单位](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#查表的复用单位必须绑定当前输入与共享数值) 已包含当前 activation 失效条件与两相消费者；这个板卡验证资源可行点，不写第二条普遍规律。

### New #180 ManipDreamer v1

[§3](https://arxiv.org/html/2504.16464v1#S3) 用 verb/preposition 树链接原独立语言 primitive，以树节点嵌入约束视频；首帧的 depth/semantic 等另一支送入 ControlNet/适配器，不等于物理状态或可下发动作。[§4 Tables 1–3](https://arxiv.org/html/2504.16464v1#S4)：RT-1 seen/unseen 各抽 20 个任务、每任务 50 初始状态，Table 1 同 RoboDreamer 替换下 seen FID 7.014→6.252，unseen FID 7.336→7.433；Table 2 联合指导降低某些像素误差，但与只用动作树相比 seen/unseen FID 都上升。Table 3 是 6 个 RLBench 模拟任务，平均成功率 0.480→0.503，而 Lamp Off 0.92→0.91，且是整套系统对照，不能归因于树本身。视觉条件提取、两阶段视频模型与 RLBench 微调都付费；没有真实闭环证据。拟仅报告：`MULTIMODAL-WORLD-MODELS` [Ch25 Latent Action](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-action-可以压缩想象但不能替代物理细节) 已区分用于想象的控制条件、真实观察与动作验收；这里是一个可选条件接口，不是新物理承诺。

### New #270 Skywork R1V2 v1

[§3.2/3.3](https://arxiv.org/html/2504.16656v1#S3.SS3)：组内同质结果会失去相对优势，SSB 以前轮非零优势样本填入训练流并按绝对优势加权。它改变被更新的样本人口；缓存 10% 的实际对照见 [§4.4 Tables 2–3](https://arxiv.org/html/2504.16656v1#S4.SS4)，有效样本比例从 <40% 到 >60%，MMMU 73.4→73.6，但 MathVista 表内均为 74.0，段落 73.8 不用于声称收益。MPO 到 MPO+GRPO 一行同时提高推理分及作者幻觉率 8.7→9.1%，不把加入 GRPO 转为单向安全增量。§4.1 主评测是 64K 上限、LLM judge、五次 pass@1；没有同真实 rollout token / wall-time 的 SSB 成本表或从旧缓存到当前策略仍无偏的证明。拟仅报告：`TRAIN-PPO` [Ch32](../../../../../books/part-04-training-system/32-ppo.md) 在对应 group-relative 讨论已区分有效组比例、训练人口与 rollout 预算；SSB 仅多一个实例和需保留的表文冲突。

### New #372 AIMO-2 v1

[v1 §4/Fig. 2](https://arxiv.org/pdf/2504.16891v1#page=6) 在 OpenMath-Nemotron-14B 的 CoT/TIR 分开比较可用候选中的直接多数与生成式选择：选择器最多看 16 个摘要，按八次选择的最终答案再取多数。超过 32 个生成候选，作者说结果变得不稳定，不能当跨任务算法阈值。摘要生成/筛选、额外输入与八次选择占预算；训练组特意含正反样本，推理候选却无此保证，不能证明靠 selector 变出缺失的正确解。§6/Table 7 用 64 个候选里子采样 16、重复 64 次，协议不同；现行 [04-23 日标作者发布页](https://github.com/NVIDIA-NeMo/Skills/blob/main/docs/releases/openmathreasoning/index.md#openmath-nemotron-models) 的表与 Table 7 已重叠，移出本窗新增主张，不以当前页回填历史首上线；只保留 Fig. 2 的变预算协议待独立准入。拟仅报告：`AGENT-REFLECTION` [Ch80](../../../../../books/part-07-agent/80-reflection.md) 已分多数票、独立验证与 selector 预算；该图只提供一个局部候选数/上下文不匹配实例，不写 Books。

## 六项新见修订的受影响证据

[六项独立正式回读](INDEPENDENT.md#六个新见修订与一处关闭)现均深入通过、仅报告；下文保留受影响的精确章节、对照及原 owner 判断，正文已同步。

### Replacement #522 MSSBench v1 → v2

[v1](https://arxiv.org/html/2410.06172v1) 与 [v2 Appendix A.1](https://arxiv.org/html/2410.06172v2#A1.SS1) 定点比读评价口径、Table 2 及新增按类结果：v2 Figs. 8–9 是 chat instruction-following 的类别切片，v1 同编号为显式意图二分类；v2 后者另在 A.2。主表汇总改动不能解释成模型新权重：Claude unsafe 子列在 chat 35.0→43.5、embodied 16.8→13.4，方向相反。不能以一列变好替代另一互动模式或说版本改变了真实安全表现，也不归因到未披露的重跑细节。拟仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66 固定接口与机会](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多选接口先固定候选机会再解释能力与安全) 已要求分 instruction following、显式分类和输入支持，修订只改变本基准可采用的对照。不核敏感样例或防护绕过。

### Replacement #533 Sufficient Context v2 → v3

[v2 §5.2/Table 3](https://arxiv.org/html/2411.06037v2#S5.SS2) 的 LoRA 混合实验列 Llama 3.1 8B Instruct 与 Mistral 3 7B Instruct；[v3 新位置 Appendix B.1/Table 3](https://arxiv.org/html/2411.06037v3#A2.T3) Mistral 五行原值不变，去掉 Llama 微调证据。Mistral 在 MuSiQue 上 vanilla RAG 的 %Correct/%Abstain/%Hallucinate=28.8/11.8/59.4；改 20% 不足 context 为拒答标签的 mix 得 23/2.2/74.8，未恢复训练目标期望的拒答。训练样本标签依赖 autorater，输出判别器拿得到 reference，不能把比例当线上即时可信度或猜测为什么删 Llama。拟仅报告：`AGENT-RAG` [Ch76 补证、澄清与拒答](../../../../../books/part-07-agent/76-rag.md#继续补证澄清与拒答不能共用一个判断) 已分支持不足与控制器动作；删一模型是适用范围纠偏，不新增通用训练配方。

### Replacement #541 Critic-V v4 → v5

[v4 §9](https://arxiv.org/html/2411.18203v4#S9) 写 Qwen2-VL-7B、29,012 条、全参 DPO，输入 1024 token、偏好 beta 0.1、5 epochs；[v5 §9](https://arxiv.org/html/2411.18203v5#S9) 同基座/样本数改 LoRA rank 8、输入 2048、beta 1.0、3 epochs、bf16，另变学习率与图片上限披露。与 §3 评价表未变并存；不能把旧版 4 A100 成本贴给 v5，也无只变 LoRA 的消融或重跑记录。拟仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已要求绑定 producer/workload/scorer 的 run 身份；保留两版口径，不用同表推出两套训练可互换。

### Replacement #592 RDP v2 → v3

[v2](https://arxiv.org/html/2503.02881v2) 的现有 Appendix G 是 TactAR user study、H 的 Table VI 是超参；[v3 Appendix G/Table VI](https://arxiv.org/html/2503.02881v3#A0.T6) 是另表，新增 force-sensor peeling 消融。保持默认方法下 `All` 0.95，only normal force 0.48、action 与 force/tactile 一起编码的 symmetric tokenizer 0.58，DP 0.44；接触前扰动仅法向和 symmetric 都 0.62，接触后皆 0.36。只证这组设定下输入方向与 tokenizer 路径都有代价，没有逐一隔离剪切与扭矩，也没有其他任务或换传感器的同口径消融；不新收 v2 已有慢/快节拍。拟仅报告：`MULTIMODAL-EMBODIED-VLA` [Ch26 Future-to-Action](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#future-to-action-通路要验证因果使用而非只看联合生成) 已区分预测、快触觉消费和真实执行；新表是局部输入义务检验，不推安全或普遍最优控制器。

### Replacement #601 MAST v1 → v2

[v1 §3](https://arxiv.org/html/2503.13657v1#S3) 有基于人标的 14 类 taxonomy 及 judge；[v2 §3.3](https://arxiv.org/html/2503.13657v2#S3.SS3) 新说明冻结分类后跑 OpenManus/MMLU 与 Magentic-One/GAIA 检验，给 κ=0.79。§3.3 描述为新 trace 上 IAA，§4.2 又称与人工一致；不以 0.79 自行填两类标注主体，也不替代旧开发 κ=0.88 或 Table 2 o1 few-shot 人机 κ=0.77。v2 Fig. 1/4 还明确异任务不横比失败率；一致性不是任务修复或因果定位。拟仅报告：`AGENT-REFLECTION` [Ch80 最早可修复偏离](../../../../../books/part-07-agent/80-reflection.md#从结果失败到最早可修复偏离) 已分结果失败与可信 trace 的因果定位；两个留出环境只补适用范围，不新增运行时审计权。

### Replacement #626 EMPO v1 → v2

[v1 Table 2](https://arxiv.org/html/2504.05812v1#S4.T2) 是 Instruct 上 TruthfulQA/TriviaQA 一类的自然问答；[v2 §4.2.2/Table 2](https://arxiv.org/html/2504.05812v2#S4.T2) 切换为 Base 上 MMLU-Pro。7B Base 32.1→50.1，独立 5-shot Base 46.8、Instruct 55.2，Humanities 34.6 低于 5-shot Base 36.3；不把前后版本不同表相加来证明全面改善。Table 1 的数学结果在 v1/v2 不变，非重跑；训练不拿目标任务标准答案奖励也依赖模型给出的语义分组及采样结果，不等独立真值或无训练成本。拟仅报告：`TRAIN-PPO` [Ch32](../../../../../books/part-04-training-system/32-ppo.md) 已区分优化 proxy 与真实正确性，修订仅替换支持的外部任务人口。

## 后十三项作者证据与 Books 比差

时间沿用 arXiv `2025-04-24` 公告，不用 v1 提交时刻替代。只读下列 exact-v1 的必要方法、对照及限制；未跑代码，未复现，不读晚版。Harvey 前五项正式通过，包括 [#163 和 #138 修后回读](INDEPENDENT_LATER.md#两处修正实际回读)；[Feynman 后八项](INDEPENDENT_EIGHT.md)均已正式回读，以下采用回执限缩口径。没有写 Books 或申请写位。

### New #116 Transitive Array v1

[§§2.2–4](https://arxiv.org/html/2504.16339v1#S2.SS2) 对同一输入的二值掩码按包含关系组织：父节点的和已就绪才算新增位，选择单父节点再分树做 lane 负载均衡。固定权重可离线生成执行顺序，动态子 GEMM 则在线跑 scoreboard；差多位会消耗更多周期，跨 PE 的部分和还付访存/交换费用。[§5.1](https://arxiv.org/html/2504.16339v1#S5.SS1) 为 28nm RTL 综合、Cacti buffer 和 500MHz 周期仿真，[Fig. 10](https://arxiv.org/html/2504.16339v1#S5.F10) 只算 LLaMA FC；[Table 3](https://arxiv.org/html/2504.16339v1#S5.T3) 的 LLaMA-1 7B PPL 5.82（TA W4/A8）对 5.86（Olive）及 FP16 5.68，不是同位宽精度／芯片实测。[Fig. 13](https://arxiv.org/html/2504.16339v1#S5.F13) LLaMA-1-7B 的位片比均匀随机略有利，不能预支到不同数据。Books：[Ch49 的 LUT](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#查表的复用单位必须绑定当前输入与共享数值)及其后固定 pattern 聚合已覆盖共享输入和元数据成本；新增的是非相同掩码之间的包含依赖及静／动态调度费用，建议仅报告，不将模拟架构当现有硬件执行能力。

### New #138 SplitReason v1

[§§3.1–3.3](https://arxiv.org/html/2504.16379v1#S3) 小模型出标签交出一个推理段，大模型 decode，小模型对流式输出做 prefill 并判定何时收回；两模型各自保 KV，并非草稿 token 经目标概率验收。SFT 依赖带交接标注的 CoT，GRPO 有准确率项但不调用大模型完成被委托的段落。[Fig. 5 左](https://arxiv.org/html/2504.16379v1#S4.F5) 的 AIME24 准确率来自 vLLM 0.8.3 不重叠 prefill/decode 的原型，控制检查粒度为 64 token；学习的交接中位 1.35% 超过随机 10%，随机本身也改善，不是等总资源对照。**Fig. 5 右是另一口径**：[§4.4](https://arxiv.org/html/2504.16379v1#S4.SS4) 用 A6000 分组件 profile（>8B 实测 profile 用两卡）驱动拟议重叠流水的时延模拟，既不是同精度原型实测的端到端时延，也不是算法固定的卡数。模型同时驻留、额外 prefill、同步与训练均付费。Books：[Ch82 逐步路由](../../../../../books/part-07-agent/82-multi-agent.md#devicecloud-协同是逐步路由而不是静态部署选择)已有按步选择、跨侧传递开销；双 KV 与返回控制是受测差额，和 Ch48 的验收采样不同，仅报告。

### New #163 TCSM v1

[§3 Eqs. 2–8/Props. 1–3](https://arxiv.org/html/2504.16431v1#S3) 匹配同一 noisy state 条件下 clean 序列邻居的后验比，clean 先验比仍乘前向路径的似然比。proposal 覆盖真支持、邻域在真支持上弱连通及散度条件不能排除支持以外的模型质量。对 [App. B.1](https://arxiv.org/html/2504.16431v1#A2.SS1) 的限定反例：固定一个 noisy state，`p(000)=p(001)=1/2`、`h=p`，用 1-Hamming 邻域；`q(000)=q(001)=1/4, q(110)=1/2`，其余为零。直接枚举：`000` 到 `001/010/100`，`001` 到 `000/011/101` 的比值在 p/q 中都是 `1/0/0`；`110` 分别距两真支持点 2、3 位。一致的比值只确定匹配的连通支持内的相对质量，模型仍把半数放在域外。要推出全分布相等需同支持或另有排除未约束域外质量的条件；不否定满足额外支持条件的特例或论文实验。

严格 proper 的 score 与 conditional-distribution loss 共享理想匹配解，不表示一般损失值或梯度相同；Prop. 3 的损失等价另需 `h=p`、Gen KL 及指定加权 forward-KL 与 Itakura–Saito。[Table 2](https://arxiv.org/html/2504.16431v1#S3.T2) 在特定 mask、分解与 carry-over 下容纳 MDLM 等旧做法；[§5.1/Table 6](https://arxiv.org/html/2504.16431v1#S5.T6) TCSM BCE/Gen KL PPL 21.87/21.74 仍高于表列 EDLM NCE 21.52。奖励、偏好、AR 蒸馏分属不同实验；教师邻居求值／近似、proposal 与归一化均有成本，不能批准同预算质量优势或采样等价。Books：[Ch24 连续／离散路径](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验)已区分 clean marginal、joint 和路径；洁净邻域监督接口及已回签的识别反例仅留报告，不写 Books。

### New #333 RAMba v1

[§3.1–3.2](https://arxiv.org/html/2504.16795v1#S3) 以可学习的 token-to-chunk 选择，单步取 top-K，选择与 KV 搬运供三个 HSA 层共享。CPU 保留原 KV，GPU 的选择向量量仍随 `L/S` 增长；不可把 GPU 斜率写成常数总内存。[§4.3](https://arxiv.org/html/2504.16795v1#S4.SS3) 的 64M 是单一 passkey，约 4M 是 RULER 单针结果仍非通用检索；[Table 3](https://arxiv.org/html/2504.16795v1#S4.T3) 的 370M 带 reset 模型在 1M 单针／频词提取仅 24%／20%。[§4.4/Table 6](https://arxiv.org/html/2504.16795v1#S4.T6) 64K prompt、B16、生成 100 token 不含 prefill：offload 共享 4.02 s、不共享 5.95 s、不 offload 2.76 s，Mamba-2 为 2.84 s。正文把所列 BF16 字节乘积写成 8 GB，实际 `16×64×4×64×8×2×2 = 8,388,608 B`（8 MiB）；未见原文交代另一累计倍率，不采用 8 GB，也不把乘积写成全程实测流量。Books：[Ch22 读取合同](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已分状态容量、回读和任务正确率；这里只补跨层共用搬运的特定度量，拟仅报告，不能用单针或 decode 数字改写通则。

### New #384 GNA v1

[§§3.1–3.3](https://arxiv.org/html/2504.16922v1#S3) 用 stride 让相邻 query 共享邻域，模拟实际 Q/KV tiles 再做 Blackwell CUTLASS FMHA；stride 受窗尺寸/对齐约束，改 stride 可以改变读取集合，不是同一 mask 的无损重排。[Table 4](https://arxiv.org/html/2504.16922v1#S4.T4) FLUX-1.dev 4K、80×80、前 9/28 步仍 dense，stride `1×1`→`16×16` 时 FLOP 上界仍 1.46×，tile 模拟 1.42→1.46×，B200 实测 1.37→1.45×（都对 dense）。[Table 6](https://arxiv.org/html/2504.16922v1#S4.T6) dense 到后者 129→89 s，但 counting 0.5500→0.4969、MAN-IQA 0.3718→0.3462，GenEval 总分 0.5750→0.5785 不能抹去分项反退。分开报局部 kernel 与受测模型端到端；窗口/stride 搜索、剩余 dense 步和完整生成另有成本。Books：[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已有逻辑 mask、真实 tile 与 gather/重排的资源分账；本篇补受控 stride 减跨 tile 浪费及质量反例，拟仅报告，不为另一机构重新开源。

### New #30 MARFT v1

[§3.3](https://arxiv.org/html/2504.16129v1#S3.SS3) 定义双角色的观察与文本动作；[§4.1–4.2](https://arxiv.org/html/2504.16129v1#S4) 才比较整段与逐 token 的训练。后者存全体 token 的 logit/value 再做 token TD/GAE，终局奖励仍稀疏，不为中间 token 或前序角色新增独立正确性标签。[§5/Fig. 3](https://arxiv.org/html/2504.16129v1#S5.F3) 同一 Qwen2.5-Coder-3B-Instruct、单环境步 MATH，token 级前约 8k steps 振荡，后到约 0.49；[App. B.2](https://arxiv.org/html/2504.16129v1#A2.SS2) 换超参的单体 PPO 可追到未调双体，不是同总算力的长期多 agent 证明。Books：[Ch82 学习协作](../../../../../books/part-07-agent/82-multi-agent.md#学习协作参数奖励与伙伴人口的变化)已区分角色、奖励和更新时钟；新增仅为这一角色组合的 critic 粒度对照，仅报告。

### New #39 SparseJEPA v1

[§4.2](https://arxiv.org/html/2504.16140v1#S4.SS2) 在 JEPA 预测目标外加 oi-VAE 风格跨组连接惩罚，不证明辨识了组的语义。不用 [§3](https://arxiv.org/html/2504.16140v1#S3) 的多信息命题支持经验结果：对观测组逐组映射的引理不能直接套到真实潜变量 Z 的分组 G，也未证明学习的编码比原 X 含更多关于 Z 的信息。[§5/Table I](https://arxiv.org/html/2504.16140v1#S5.T1) 同作者小 ViT、CIFAR-100 预训后线性 probe，CIFAR-100 40.01→45.4、Place205 21.24→23.36；没有同规模单测 grouping 与惩罚，也不是 ImageNet 原 recipe，新增训练约束不等推理省算。Books：[Ch25 预测表示](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation)已把表示信息与任务可用性分开；该 probe 不证明跨步可控状态，仅报告。

### New #83 COBRA v1

[§III](https://arxiv.org/html/2504.16269v1#S3) 共用 RBMM 处理正负与零值二值输入，但 LayerNorm 前的 Q/K/V 或中间结果仍需较宽整数。`l=512,d=768,13 bit` 时 KV260 仅一份宽矩阵能留片上、其余走 DDR，ZCU102 可全保，访存不随名义 W1A1 一起消失。[§IV/Table II](https://arxiv.org/html/2504.16269v1#S3.T2) 是 300MHz FPGA bitstream 的 BERT-base encoder，KV260 846.28 GOPS/4.07 W、ZCU102 3894.74/8.68；GPU 各行都用 350 W 作分母，不当同口径实测板功率，不与 #80 的生成 tok/s 横比。Books：[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已把低位 payload、宽累加及 spill 分开；此处补 FPGA 容量反侧，不覆盖其他算子和硬件，拟仅报告。

### New #151 PonTE v1

[§2](https://arxiv.org/html/2504.16411v1#S2) 将所需属性与单词约束写进 prompt，读取指定 Transformer block 的提示最后一个输入 token 的隐藏态，不是生成出的关键词或 token ID。改变属性或模板需重编码。[§4/Table 4](https://arxiv.org/html/2504.16411v1#S4.T4) Llama-3-8B-Instruct 相对同基座 PromptEOL 的聚类 V-measure：Amazon-C 9.4→30.5、Amazon-R 30.8→34.1；后者仍低于监督 E5 37.6（异基座，只作反侧），模板也变，不是单换属性词的隔离消融。未测生产索引兼容。Books：`AGENT-RAG` [Ch76 条件表示](../../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)已明确指令／读出共同决定向量身份，已有覆盖。

### New #235 PIS v1

[§4.1–4.3](https://arxiv.org/html/2504.16574v1#S4) 九层 DDQN 读当前及相邻句的编码，选每句 token 压缩率；小编码器的注意力方差排序才决定删哪个 token。句级另以与已保留句的相似性作概率删句，均不压 KV 或权重。[§5.3/Tables 4–6](https://arxiv.org/html/2504.16574v1#S5.SS3) MeetingBank 1,500 token、5× 条件的压缩计时 2.65 s 对 LLMLingua-2 3.85 s，不能当完整请求。Table 5 完整／去 token 抽样／去句抽样的 QA EM 89.05/65.21/83.95，实得压缩比分别 3.01/2.89/2.96×，不算同压缩率隔离或生成无偏。[§7](https://arxiv.org/html/2504.16574v1#S7) 保留比率专训、迭代 LLM 奖励成本及技术材料断句限制。Books：[Ch75 抽取压缩](../../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制)已有保留决策、证据截断和压缩开销；只补双粒度实现与定比率代价，仅报告。

### New #259 ParetoHqD v1

[§3](https://arxiv.org/html/2504.16628v1#S3) 用归一化奖励空间的方向选 Pareto 邻域，再复用 `M+1` 个增强数据集；每个偏好仍单独 SFT。[§4/Table 1](https://arxiv.org/html/2504.16628v1#S4.T1) Helpful Assistant 双奖励、ParetoHqD 与 RiC 都是 N=11，132.47→55.87 GPU-hour、hypervolume 0.6325→0.7526；另两 baseline 为 N=5，不能直接拼组。作者增强约占所报总开销的 83.5%，不由固定 pool 推出新增偏好免费。§4.3 的标量化反侧包括构造的凹前沿子集，reward 模型评分不是实际用户价值。Books：[Ch31](../../../../../books/part-04-training-system/31-rlhf.md) 已把偏好条件与在线奖励适配分开；新意在离线数据支持的方向选择和增强摊销，拟仅报告。

### New #285 PIN-WM v1

[§§III–IV](https://arxiv.org/html/2504.16693v1#S3) 以可微刚体和 Gaussian Splatting 渲染做观测对齐与物理辨识，再围绕识别的系统构造物理相关的扰动训练策略，不等于全域随机化。[Table I](https://arxiv.org/html/2504.16693v1#S4.T1) 的 target-domain 是每法 100 次模拟，从不做 PADC 的 92%/70% 到 97%/83%；[Table III](https://arxiv.org/html/2504.16693v1#S4.T3) 真机才是相同起点的 20 次 Push/Flip、65%/60%→75%/65%，没有 Dreamer/DP 的同表真机对照。需观测支持、辨识、渲染和额外策略训练，不推广到变形物或执行安全。Books：[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 已分系统校准、不同扰动实例及真实闭环；这里补刚体扰动分布的窄真机试验，拟仅报告。

### New #386 Latent Diffusion Planning v1

[§4](https://arxiv.org/html/2504.16925v1#S4) 以图像重建训练后冻结 VAE，无动作序列可供视觉编码和 latent planner，带动作次优轨迹给 IDM 真实动作监督；先由 planner 提状态块，再由 IDM 采样动作，只执行短子段后重规划。[Tables 1–2](https://arxiv.org/html/2504.16925v1#S5.T1) 仿真用既有示范子集，单加 action-free 平均 0.65→0.66、Lift 0.69→0.67；组合 0.95 还用次优数据，不能归给单因素。仿真两 seed、每次 50 trials，末五 checkpoint 取最佳。[Table 3](https://arxiv.org/html/2504.16925v1#S5.T3) Franka Lift 为 DP 69.6±4%、LDP 73.3±7%、LDP 加 action-free 79.3±3%，三 seed 各 45 trials；真机 action-free 来自遥操作示范移除动作，不是无示范或无动作监督。仍付两套 diffusion、动作监督与短段闭环费用，不证明真实安全。Books：[Ch25 Action 接口](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-接口从命令条件到可验证后果)已有视频先验、逆模型和真实执行的条件，数据消费反侧仅报告。

## 来源回执改判的两项证据

沿用 [Mencius 原榜准入／改判](INDEPENDENT_SOURCES.md#高信号改判作者仍可执行)的北京时间 `2025-04-24`。两项证据与仅报告处置已获[独立正式回执](INDEPENDENT_SOURCES.md#两项正式证据与来源修后回执)，下文采用其 Table 2 限定。

### Replacement #527 Attention Tracker v1 → v2（重要修订，不重复评分）

仅比较 [v1 Table 1](https://arxiv.org/html/2411.00348v1#S5.SS1.tab1)、[v2 Table 1](https://arxiv.org/html/2411.00348v2#S5.SS1.tab1) 和两版 [v1 Table 2](https://arxiv.org/html/2411.00348v1#S5.T2)／[v2 Table 2](https://arxiv.org/html/2411.00348v2#S5.T2) 的聚合防御评价。Table 1 两个数据集块都加 Mistral；既有 deepset 检测 AUROC 中 Qwen2 0.99→0.98、Phi3 0.99→0.97、Llama3 0.93→0.99，方向不一。Table 2 两版均标 Llama3/deepset，`All` AUROC 0.809→0.821 不是 Table 1 的跨模型平均；底层样本是否一致、是否或如何重新计算均未核实，不能归因于增列 Mistral、检测器改进或模型更新。AUROC 不给实际工作点的误报、漏报、成本或安全保证，部署须另验。未审输入、参数选择、规避或复现材料。Books：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序与放行](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已分排序、目标人口、固定门槛与回退费用；仅报告，新增汇总不改变这些条件。

### New #242 JEPA for RL v1（2 + 1 + 2 = 5，标准）

[§2 Eq. 2](https://arxiv.org/html/2504.16591v1#S2) 对视觉 encoder 的 batch 内各维方差取平均，在 1 截止后取负号，和 action-conditioned latent 预测、不反传的 EMA 目标编码分开。只看像素 CartPole 与 PPO，[§3/Fig. 3](https://arxiv.org/html/2504.16591v1#S3) 每配置五次、首 100k 环境步的 episodic return：保 JEPA 且无方差项，截断 actor/critic 到 encoder 的梯度后回报不起；仍截断但加方差项可学起来，慢于 JEPA 加直接回传。仅 PPO 回传、不加 JEPA 也有部分学习。塌缩／方差由 §3 正文报告而非 Fig. 3，正文还说继续训练有时可恢复。在线视觉编码、预测和联合梯度均有训练成本；未测同墙钟效率，也不证明表征充分、多任务或真机收益。Books：`MULTIMODAL-WORLD-MODELS` [Ch25 的反塌缩边界](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#inverse-dynamics-是有前提的-anti-collapse-regularizer) 已区分排除常数解、信息可辨和实际控制，另有诊断好转但规划点值反退；本项补 PPO 梯度与方差项的像素 CartPole 对照，仅报告。
