# 2025-01-23 Daily：精确证据与边界

## 批次 A（POST）

### Doubao-1.5-pro：四象限部署是局部工程案例，不是线上性能比较

- [2025-01-22 作者中文技术说明](https://seed.bytedance.com/zh/special/doubao_1_5_pro/)「高性能推理系统」的“不同阶段的计算和访存特征”图及其后各段，是本次证据。Prefill 在作者部署中偏算力受限；用 chunk pipeline 及跨 query batching，根据不同长度 attention 片段的耗时平衡卡间负载；FFN 用 W4A8 降低专家访存。Decode 在作者部署中更吃访存和通信；attention 走 TP，按 batch 内 KV 长度不均衡拆长句，attention 继续按序列每 N 个 token 量化；FFN 保持 W4A8 但改走 EP。作者还报告分离后的独立扩缩与 KV 传输支持。这里采用的是**分开识别角色内瓶颈、再分配执行策略**这项设计实例，不把所有手段归因为 PD 分开本身。
- 可比较的同分布 9T token Dense/MoE 对照只出现在「高效 MoE 模型结构」的训练段，是参数/训练表现观察，不是 Serving 基线；与不同数据的 Llama 结果也不是受控的在线比较。「高性能推理系统」没有披露同一请求流下的可比硬件型号、完整模型规格、输入/输出分布、batch、并发、SLO/QPS、量化后同协议质量评估或各优化消融。硬件与这些评价条件 `Not Disclosed`；不采用性能倍数、利用率、准确性无损、线上成本或生产保证。
- 「仅报告」：本日厂商原文的价值是具名组合，不足以推出比阶段解耦、KV 移转、独立资源配置更强的普适书稿命题。不是把后来 [Seed-Thinking-v1.5 技术报告](https://seed.bytedance.com/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning) 或 [Seed1.5-VL 目录项](https://seed.bytedance.com/en/seed_model_portfolio) 穿回 1 月。

### T1：拆开训练阶段、单轨迹预算与评估方法

- [1/22 作者公告原件](https://github.com/THUDM/T1/blob/5dfb8fff7e3bc013f7c48a6be176b2d34d6b1d75/README.md) 宣告论文并链接 SFT 数据，权重、RL 数据当时仅计划。[SFT 文件提交](https://huggingface.co/datasets/zai-org/T1/commit/9024aef74c3194a767abc263e98998288ec3fc9d) 已标 `2025-01-20T18:13:28Z`（北京 1/21），因此不把 1/22 当 SFT 文件绝对首次可见；[RL 文件](https://huggingface.co/datasets/zai-org/T1/commit/137595d2bcb16ef9791d67f3a6753acfe6ab30cd) 是 3/02 后续提交。采用 [2501.11651v1](https://arxiv.org/html/2501.11651v1)，不把 v2 日志改算当窗事件。§3.2.1：从多个候选解判断对错，构成包含试错、纠正或验证的 SFT 轨迹，不仅示范正确路径；§3.2.2 再扩大每题 RL rollout 的搜索、改变 KL 正则并加响应熵项。不是把合成 critique 当成推理服务运行时组件。
- §4.1–4.3/Table 1/Fig. 3 对比同底模的 SFT、RL 后模型与不同训练 rollout 数；AIME2024 等用解题答案准确率，论文用 SGLang 报告本方 greedy 协议，AIME 30 道题重复评估并取平均；外部对照有转引结果，不假设与本方同配置。默认生成上限：9B 和 14B 为 10,240，32B 为 16,384 tokens。固定 prompt 或 step 并不固定训练总 rollout token/FLOPs，不能归因成相同训练预算下的采样效率或某单个探索技巧带来的因果收益；表内 Qwen2.5-14B 的 SFT 相比原 Instruct 多个指标下降，也不能说每个底模经 SFT 一致变强。
- §4.4/Fig. 6–7 将同一 Qwen2.5-32B T1 轨迹按比例截断，再由基础模型从前缀总结答案，对照 RL 不同进度。作者在 3 个数学测试看到后期 checkpoint 更能利用较长前缀，早期/仅 SFT 曲线收益弱；不把它叫原生服务固定 token 预算、并行投票或延迟对照，也不外推通用长思考缩放。quality 指标是解题准确率；硬件、精度、服务 batch/并发/TTFT/TPOT 和训练总预算的可比数据 `Not Disclosed`，不采用任何系统速度结论。
- 最终命题由 PRE 的泛化“生成与聚合”收窄到**只比较该实验中训练阶段与被截断的单轨迹前缀预算**；总结器是实验测量步骤，不是多样本聚合收益。仅报告该 checkpoint/测量协议的证据，不把跨任务、部署、成本和一般收益写入 Books。

## 批次 B（POST）

### OpenAI：增加推理预算是待验证的防御选项，不是授权机制

- 采用 [1/22 官方发布](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/#evaluating-the-relationship-between-adversarial-robustness-and-inference-time-compute) 及[发布期 PDF](https://cdn.openai.com/papers/trading-inference-time-compute-for-adversarial-robustness-20250121_1.pdf) 的中心防御证据。研究对象是 o1-preview/o1-mini 的预算变化；作者在其数学、网页输入、图像和内容规范评估的受测组合中比较受扰任务的失败比例，并非每种模型在每一任务上都有完整交叉对照。与再训练方法不同，这项干预未针对所测任务增加对抗训练。
- 官网「Limitations」与论文局限报告保留非单调和不下降反例，也指出配置预算与实际预算利用不同；不取操作、复现、绕过或攻击构建。只采用有限风险指标随预算变化，不能推出所有输入安全、更长就一直更好、正式鲁棒证书、可控线上代价或用模型推理替换独立权限检查。模型硬件、服务精度、输入/输出长度分布、batch、并发与 SLO `Not Disclosed`；结论不含线上吞吐或延迟数字。
- `PLATFORM-SECURITY`：**仅报告**作者模型的预算—防御对照，不能新增一般权限规则。既有 [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md#agent-安全边界还必须覆盖-context-admission跨轮诱导与-streaming-commit) 把读入、持久化、重建与出站提交分门，不把模型能力授予这些门的所有权。

### Glinthawk：分离 Attention/KV 与权重算子，主动接受单请求时延

- [v1 §2、§4.3、§5](https://arxiv.org/html/2501.11779v1#S4.SS3) 把每层分为依赖权重的投影/FFN 与依赖每序列 KV 的 attention；前者在第一层设备批处理，后者和 KV 一起分配到低成本、高容量设备。每层要往返送本轮所需的中间状态，而不是某时刻做一次整段 KV 拷贝；资源池切分后，可用按请求独立的 context 容量维持更大的权重侧 batch。相比权重和 KV 共置，代价是队列、显式状态映射与反复通信。
- v1 §5.3/§6.1–6.3/Fig. 6 的原型是 Tesla T4（16 GiB）和 EPYC 7V12 CPU 节点（16 核、110 GiB），每节点 8 Gbps；核计算 FP32、结果按模型原始数据类型存储；基准用 ShareGPT 首轮输入/输出长度分布，报告 token/s、time-per-token 和设备成本模型，不能当在线 SLO 实验。原型相对共置可提高聚合吞吐，但较长单 token 时间是同页反面，§7 明说原型不做专门 prefill；H100 等其他配对用原型 profile 驱动模拟，不是真机端到端。只采用上述取舍，不泛化百分比、设备价格或普通在线延迟。
- **已有覆盖**：归属 `INFER-PD-DISAGGREGATION` [Ch55「从 P/D 到 P/D/A/F」](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)，已有 A/F 资源画像差异、跨层 activation/state movement 成本、交接与低延迟退回共置。v1 无须为同一知识机制添加第二处正文，不声称复现 prototype。

### AdaServe：把 verifier token slot 按请求 SLO 与剩余边际收益分配

- [v1 §3–5](https://arxiv.org/html/2501.12162v1#S4.SS3) 依据目标模型测量选取每轮验证的 token-slot 上限；不是硬件固定不变量。用草稿条件概率近似路径存活，以预计每轮接受进度换算 per-request TPOT 需求。先并行起草每请求候选树，再优先给有目标的请求分配连通子树，最后把剩余 token slots 给高估计存活价值节点；目标模型才执行验证。理论最优的假设是路径概率已知、预算与代价模型给定；部署时的近似估计、受限 beam、可达深度 cap 与 draft 开销不继承无条件最优。没有把高预测概率当提交，也不替 stochastic exactness 签字。
- §6.1–6.3/Figs. 4–7 采用 Llama-2 7B/13B/70B 聊天模型，Alpaca 与 arXiv 摘要任务，Splitwise 轨迹改到达率和三类 TPOT 请求比例；与 vLLM、Sarathi-Serve、SpecInfer、IncrDec 对照。TPOT 达标是**每请求平均 token 延迟**过阈值，goodput 是这些达标请求的生成 token/s；两者都不是 TTFT、端到端 tail latency 或可用性保证。调度开销、候选树随负载改变、baseline 共置时 prefill 干扰均影响归因。这里不引用性能倍数，避免将历史实现及模拟请求比列错绑到新环境或 v2。
- **已有覆盖**：`INFER-SCHEDULING` [Ch56「从固定角色边界到 SLO-bounded Prefill Deflection」](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从固定角色边界到-slo-bounded-prefill-deflection) 下已有“共享 target token budget 应按预期接受进度与机会成本分配、请求优先权不可变成最终提交权”的约束；[Ch48 验证预算](../../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) 补足树祖先与目标验证的边界。v1 是该分工的具体历史算法。

### Parameters vs FLOPs：定 FLOPs 与定总参数不是同一个稀疏最优问题

- [v1 §2–3/Figs. 1–4](https://arxiv.org/html/2501.12370v1#S2) 用 total parameters、按每 token 选择专家比例定义的稀疏度和预训练 FLOPs 建拟合面，而非只在一个路由配置下拟合规模曲线。可同时让总容量变大并令每 token 活跃量更少，固定总训练 FLOPs 时低 per-token cost 可把预算给更多 token；但总参数也固定时，稀疏度出现不同条件下的性能最优点。外推到区间外、改训练数据或把 token budget 固定时不能照搬；拟合面与架构资源实测不是一回事。
- §4 的任务比较进一步分开预训练 loss 与下游指标；§6.1/Appendix B–C 约束到作者的 MoE 架构、语料/规模及 FLOP 口径。活跃参数是 per-example FLOPs 近似，不计专家通信拓扑、稀疏负载、实际内存、量化路径与线上 SLO，不能把拟合比例当部署建议。**仅报告**受限实证，归 `MODEL-MOE`，不塑造稀疏优于 Dense 的普遍定律。

### Data Mixtures：先保 token 数基线，再把 LLM 效用估计当待验提案

- [v1 §3–6/Fig. 3、Table 2](https://arxiv.org/html/2501.11747v1#S4) 在 Dolma 1.7 同架构、相近预处理数据上比较 550M–4.1B、14–110B token 的训练档，区分算力不足与数据受限、需要重复采样两种情形。结果支持把 token-size 启发式当真基线：强于这批手工和 learned mixture 的条件并不表示域效用无用。UtiliMax 把领域组成、数据规模与效用一起优化；MEDU 用目标任务描述和域内抽样估计效用，省掉大部分试验性训练，但最终仍需训练模型检验所提比例。
- 隔离小规模训练的效用不是跨域混合效应的因果真值；Appendix A.4–A.5 可见估计模型与取样影响，部分域系统偏低。评价目标既用来定义效用，也进入作者报告，不构成异分布独立验证；保留任务间差异，不混用优化预算、训练算力和实际墙钟。**仅报告**该 corpus 的估计方式比较；[Ch27](../../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测) 的一般结论仍是保强基线、按预算受控试验与重训验收，本文不新增可外推比例。

## 批次 C（POST）

### GPU TEE DDP：测量的是安全通信路径的成本，不是驱动级 TEE 实测

[v1 §IV–VI、Figs. 6、8–10](https://arxiv.org/html/2501.11771v1) 区分 CPU→GPU 输入传输与反向过程中多次异步的 GPU→GPU ring collective。跨信任边界的保护费用随 collective 分块/跳数和模型触发频率重复支付，可能吃掉原本重叠的通信；这才是作者对开销的解释。注意 §V：因厂商未公开单 CVM 多 GPU 的驱动，作者用驱动外的 CPU/GPU 密码实现**模拟代表性保护费用**，并以普通 DDP 为 baseline；不是发布版机密 GPU 驱动 CC-on 对 CC-off 的实测验收。仅限受测 2/4 GPU、模型、固定每模型 batch 配置及 Nsight profile（GPT-2、BERT 等）。大于 4 卡结论是估算，不引用 slowdown 倍数、不采用攻击复现、不把 cost Δ 当隐私证明。仅报告有限反例与评估条件，`PLATFORM-SECURITY`。

### AFT：把聚合训练与增加推理调用拆开

[v1 §3–6、Tables 1–2/Fig. 5](https://arxiv.org/html/2501.11877v1) 训练时用已有生成器的多草稿和更强输出作为聚合样本；on-policy 草稿与训练模型分布更接近，off-policy 草稿来自外部模型。推理比较同底模普通 SFT、AFT 单次和 AFT 的 propose-and-aggregate；Llama 3.1 8B Base、Mistral 7B v0.1 Base 在 AlpacaEval 2 和 MT-Bench 上的收益不是只换 decoding，普通 SFT 直接套聚合在部分测试不改善。输出质量主要由 benchmark/judge 定义，结论绑定草稿构成、训练数据、聚合次数和评委；额外草稿、长上下文和再生成调用都付费，不把 judge win rate 当 ground truth、净延迟收益或跨模型排行。仅报告 `TRAIN-SFT` 下特定训练/评价接口。

### BIDS：归一化的是每个验证样本的影响列

[v1 §3–5、Fig. 2/Table 2](https://arxiv.org/html/2501.12147v1) 发现跨任务与任务内样本的梯度 influence 标尺不同，高 impact 人口也不是高实际收益。用验证样本列标准化训练样本的 attribution，再相对已选择集合补弱项；不把该过程误叫按任务标签硬配额。作者在 UltraInteract 上比较 LESS/MATES、随机等选择法与全集，子集预算逐档比较，底模为 Llama-3-8B 和 Mistral-7B-v0.3，七个评测覆盖五类能力；平均较好不等所有任务较好，也不等每个 selection/训练预算的 wall-clock 更省。方差和 validation 代表性是前提；测得 influence 是启发式而非因果性，跨新任务/数据源的稳健性未证。仅报告 `TRAIN-DATA` 的局部 SFT 选择结果。

### EmbodiedEval：静态模型分数不能替仿真交互的闭环成功率

[v1 §3.2、§4、Table 2/Fig. 5](https://arxiv.org/html/2501.11858v1) 把 125 场景/328 任务放入 LEGENT 仿真；每轮随前一动作改变自视图，给离散的移动、回答和交互动作集合，以状态谓词判成败。对照 22 个多模态模型、随机/人类等参照，长步骤和多子目标明显更难；448×448 是单帧分辨率口径，视频模型用第一人称视频历史，并非所有模型同观察接口；每任务最大 24 步。评价的是仿真策略在该动作空间和判据下的行为；部分长路径失败不独立定位为记忆、感知或规划故障，不能外推实体控制、低层 action 或安全。仅报告 `MULTIMODAL-EMBODIED-VLA` 的仿真边界实例。

### InternVideo2.5：分开验视频序列覆盖和局部精度

[v1 §3.1–3.2、§4.3/Tables 4–5](https://arxiv.org/html/2501.12386v1) 以时长调整采帧和层级 token 压缩，延长长视频可用输入；将细粒度任务监督用于 TPO，改善局部定位/感知。InternVL2.5、只 HiCo、HiCo+TPO 和不同每帧 token 数的对照支持：预算下降的准确率代价随短/长视频不同，组合在一些任务改善但 VideoMME 上差距很小。不能由展示的 NIAH 或更长输入保证任意完整视频信息，又不能把训练/数据组合变化分配给单一模块。仅报告 `MULTIMODAL-REPRESENTATION` 的局部配比观察；无硬件、并发、延迟/SLO 性能采用；1/23 HF 上架独立于 1/22 预印本。

### DiffDoctor：局部伪影下降和整体质量可能背离

[v1 §3.2–3.3、§4.2–4.4/Fig. 5/Table 2](https://arxiv.org/html/2501.12382v1) 用像素级 artifact detector 的反馈微调扩散模型，比较 FLUX.1 与 SD1.5，以及 FLUX.1 的有无离线正则及优化步数。局部检测分数改善没有获得普遍全图收益：独立 ImageReward 在 Table 2 略降，24 人小样配对的伪影/质量判定不等生产验收，过度优化出现过平滑，正则推迟但未永久消除退化；一个较弱模型个案还可能避开困难物体而非生成更准确。保留生成质量、内容遵循和检测分数分开验收的局部负结果，不声称普适修复或给出新训练配方。仅报告 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### Mobile-Agent-E：长程经验的可复用对象是有条件的 Tips 与 Shortcuts

[v1 §2.2、§3.3、§4.3/App. C](https://arxiv.org/html/2501.11733v1) 从任务轨迹形成文本提醒和有输入/前提条件的动作宏；用无 evolution/有 evolution 分支、同场景系列任务和人工 satisfaction/action/reflection 指标，在有限移动 UI 任务上比较。§3.3 的经验生成看得到同场景剩余任务 query，因此不是对未知未来任务的常规部署验证；Appendix C 记录 UI 状态判断错和生成捷径不正确，不能把可重放当可执行许可，也不能按省模型回合承诺全路径省时。仅报告 `AGENT-MEMORY` 的经验边界，不复用具体操作工作流或自动化指令。

### VARGPT 改判：没有隔离 next-scale 粒度的增量

[v1 §3、§5.2/§6、§7.1](https://arxiv.org/html/2501.12327v1) 支持作者把一个 2B 专属视觉解码器接在语言主干后，分别执行 token 与尺度级生成。§5.2 消融移除训练阶段与冻结组件，没有对候选命题给同数据/参数预算且改动粒度单变量的对照；§7.1 的“共享冲突”是作者观察，无独立可比结果，且跨模型图像评价的语料规模、质量与 256×256 分辨率不同。按“已有机制组合、未核出粒度本身的新增有效条件”退出候选表；不把不入选写成 no effect，也不因审阅量而改判。

## 批次 D（POST）

### JSONSchemaBench：编译成功、实例约束和任务正确各有分母

[v1 §4–6、Tables 4–6、Appendix D](https://arxiv.org/html/2501.10868v1) 的官方 JSON Schema Test Suite 有每关键字的合法/非法实例，沿约束状态逐 token 走验，区分编译失败、错拒合法和错收非法；这不同于只看某次生成能解析。在这批历史版本，作者发现 XGrammar 的编译错误较少同时漏拒类更多，不能由 schema 被接受推断实际约束等价；没有发版级通用评级。真实 schema 覆盖与任务质量另测；开源覆盖用 Llama 3.2-1B、Draft2020-12 外部 validator、greedy 与 timeout，闭源 API 不同底模不可直接排名；效率只比较共同覆盖样本，且 llama.cpp 与 HF 后端不同。仅报告 `INFER-SGLANG` 具体测试例，Ch51 已有合法集合/runtime state/域覆盖责任，不把结构过检当语义正确或工具授权。

### FSMoE：分别 profile 节点内外路径，前传与反传不必同分块

[v1 §3–6](https://arxiv.org/html/2501.10714v1) 把 MoE dispatch/combine 与各算子模块化，让 profile 拟合各操作成本，在节点内、跨节点 collective 与 expert GEMM 之间寻找重叠；反传有额外梯度聚合，另定分块/聚合排程。配置层与实际 GPT-2/Mixtral 模型分别对照，集群为 A6000/RTX2080Ti、NCCL/PyTorch 实现，配置层收益不能当真实训练相同倍数。论文 Table 3 与邻文对 A6000 每节点数量不一致，故不采用该数量、倍数、价格或工业规模外推。`TRAIN-DISTRIBUTED-TRAINING` 仅报告这一具体 profile 实例，保留 [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) 的通信粒度、争用和完整关键路径归属。

### Ditto：邻步差分减少运算位宽，不自动减少内存或时延

[v1 §III–V](https://arxiv.org/html/2501.11211v1) 在 8-bit 权重/激活的研究条件观察邻步残差较窄，线性层可重用上次结果并增量处理；非线性和双变化输入不能无条件套用，历史输入的读写或重建会让某些层由计算转成内存约束。Defo 可以保原激活路径；混合位宽和跳零收益依赖专门编码/执行硬件。只采用位宽与状态移动的取舍，架构模拟/综合结果不报成通用 GPU、其他 sampler、同任务质量或生产速度。`MULTIMODAL-GENERATIVE-PARADIGMS` 仅报告。

### Learn-by-interact：可执行轨迹约束训练指令的语义

[v1 §2–4、Tables 2–3](https://arxiv.org/html/2501.10893v1) 先由文档引导合法环境任务和交互，再从实走轨迹反构匹配指令并过滤；相比只把文档拼进 prompt 或蒸馏静态数据，作者在 SWE-bench/WebArena/OSWorld/Spider2-V 报告 ICL 收益，且 CodeGemma/Codestral 的 WebArena/OSWorld 训练对照有增量。四类 benchmark evaluator 不同、培训与 ICL 预算也非同一项，优化成容易描述的轨迹可能牺牲任务覆盖；交互、数据合成、过滤、检索和训练均要付费。只采用数据/轨迹对齐，场景限制与测试集验收；不涉及重放工作流或权限绕过。`TRAIN-DATA` 仅报告环境特定版。

### Alternative Annotator Test：以人际基线衡量替换，不以多数标签为真值

[v1 §3.1–3.4、§4–6/§8](https://arxiv.org/html/2501.10970v1) 轮流保留同一位标注者，将模型与该人对剩余标注者的逐题匹配做对照，并检验预先选的容许差距、处理多重对照；调换模型或 few-shot 模板须重验。十个多标注者数据集能覆盖离散/连续/文本标签，但方案的统计权威限于相同人群、任务与标注协议，极分歧或弱参照时不足，且公榜数据有污染可能。不把模型胜率变成专家等价、阈值通用或真实质量，人工基线与复核成本留账。`PLATFORM-EVALUATION-SYSTEM` 仅报告具体方法，现 Ch66 已要求稳定任务尺度、已知人工参照与独立判断权限。

### Agent-R：从能够回到有效轨迹的错误示例学习，而不是事后点评

[v1 §3、§4.2–4.4/Fig. 3](https://arxiv.org/html/2501.11425v1) 从搜索支路中标定模型可能切换的错误位置，并构建由可恢复分支组成的 revision trajectory，用迭代 SFT 与成功轨迹/直接修订对照。Llama-3.1-8B-Instruct 在三个具名模拟环境报告任务 reward/完成或截断错误轨迹续跑对照，不证明一般环境状态可回滚、搜寻预算匹配或反思文字忠于实际运行。数据采样、搜索与重训负担不可用少动作抵扣；只报告 `AGENT-REFLECTION` 下受控恢复训练证据，不编写操作或复现流程。
