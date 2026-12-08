# W17 旧稿归并和具名证据

`2040758` 的旧表不沿用。逐条抽取旧 Sources 中的 arXiv ID，在七份 V3 Daily README 和其 `_sources/daily-202504xx/*.md` 具名查重；不是新抓 arXiv。可见 ID 仅表示命中，以下复用的是明确落在证据、重要修订或排除段的处置：Eagle 2.5（04-23）；Adaptive Parallel Reasoning、TTRL、LiveCC、WALL-E 2.0、ReflectionFlow、Bitter Lesson、IV-Bench、RePOPE（04-24，逐件以原节为准）；Skywork-R1V2、AIMO-2、QuaDMix（04-25）；Sparse Frontier、Code-grounded Math Evaluation、Semantic Orders（04-26）；Kimi-Audio（04-27）。认当天报告路径而非提交日，不在周表重计。Anthropic Malicious-Use 与 RainbowPlus 不取攻击、规避、攻防复现或评测编排；医学用户场景、领域特定法规基准不以套用替代技术贡献。若某件只有来源页命中而没有最终判断，继续定点查，不把命中当预审。

## 五件原榜恢复后的作者判断

- [CameraBench §3–4/表 2](https://arxiv.org/html/2504.15376v1)：只比较拆开的相机物理平移、旋转、focal zoom 与对象相对关系；配对 Q-Acc 要两个视频同时答对，不等普通单条 Acc。实拍区间经手工切成单镜头，多人共识不是世界位姿真值；无法从画面相似签发运动控制或所有模型排名。BJT 04-23 New #40。
- [Roll the Dice §2/4 Fig.3–4、附录 D/E](https://arxiv.org/html/2504.15266v1)：测的是普通合成无害图任务上的有效、非重复、与训练集不同的输出比例；multi-token teacherless/diffusion 与 NTP 改的是训练目标，不是部署时 lookahead。Gemma 2B 的局部改善与小模型 construction 上 memorization 可反升并存，采样前缀、温度、重复与有效性要分别核，不外推自然语言创造力，也不把 GPT-2 与扩散的不同训练/采样成本强配对。
- [RealisDance-DiT §4.2 图 8–9、§5](https://arxiv.org/html/2504.14977v1)：相同 1.3B T2V 的 low-noise warmup 较 uniform/高噪两对照的平滑训练曲线更早下降；长训示例则损伤背景、多样性，不能由训练 loss 证明实际节省。§4.2 同时有 14B 模型设计表和 §4.1 开首的 1.3B 消融口径，不把两者拼一个统一训练配置。只采明确写明 1.3B 的噪声阶段反证、累积 batch 与 iteration 对照，保三路 pose 均错及视角稳定的反例。
- [All-Angles §3.3/Fig.6、§4.1/Fig.7](https://arxiv.org/html/2504.15280v1)：同义换序/改写后按两次皆对、皆错、只对一次分账；IC 测同一配对的不一致，不是模型知识缺失的总体概率。部分信息分布到不同视角时失败增加；和单视角全可见不同，不宣布看到了同一人、正确重建场景或对任意视角鲁棒。
- [Uni3C §4.1/4.3、§5.3–5.4/表 1–2](https://arxiv.org/html/2504.14899v1)：用单图估深得到点云作相机支撑，人体 SMPL-X 与相机在同一坐标参照对齐；冻结生成主干是训练阶段的局部选择，不是部署所有路径冻结。表 2 中删人体静态点云能改善部分画质，却损相机度量；表 1 双条件仍在困难轨迹有帮助。几何被估计、参考条件与评估任务有限，不能作为物理控制、精确几何或世界模拟器。两种任务制品的训练费用需分账。

## 其余逐项审阅

- [Pre-DPO §3/表 2](https://arxiv.org/html/2504.15843v1)：先生成一轮 DPO reference，第二阶段学习策略再消费该 reference；两阶段同写成一次“更高效 DPO”会丢 reference 的选择与训练。表 2 作者以普通两轮对照一轮 reference 加一轮 policy（按其 epoch 算账），存在同家族 AlpacaEval 2 局部益处，不证明标签逻辑、平台时长或生成器普遍改善。最终章节 owner 为 Ch34，而非共享训练 runtime。
- [LUFFY v1 §2–4.3](https://arxiv.org/html/2504.14945v1#S2)：式 3 的整条 trajectory 换测度需要真实行为概率和支持覆盖；式 4 的逐 token 代理及混组归一另立条件。论文实际取 `πφ=1`、去 off-policy clip，再加 shaping 并在最终配置去 on-policy clip；这些不能继承式 3 的无偏或定理中有界正确比率的前提。Qwen2.5-Math-7B、8 张 A100、500 RL steps，每题 7+1 对 8 条在线样本，匹配组数不匹配外部教师制备或生成 token。表 3 里混组本身均分 43.2 低于 on-policy 44.8；shaping+NoClip 49.6，on-policy 单加 shaping 42.3，不能从完整组合推广单组件。只读公式与实验，未跑训练或核实现；Ch33 现有外部样本混组与 off-policy 概率口径已承接可采原则，不纳入代理配方。
- [PHD v1 §2.2–2.4、§3.2–3.3](https://arxiv.org/html/2504.14992v1#S2)：输入 token 重复与 mask 是共同训练的改变，不是事后重复注意力头。仅原 token 的 KV 长驻时，hidden replicas 的即时 KV 可丢弃；SWA 留有限隐藏 KV 换效果却引入串行；CSWA 将局部链限制于 chunk。1.2B 主对照 500B 基础训练 tokens，`W=16/C=32`、`K=2` 的总平均改善不覆盖 MMLU-V 和 ARC-E 反退；550M/300B 的窗口与块大小消融是另组。原始 token、展开计算、局部 KV 和 kernel 费用分计，不认为同训练 FLOPs、长上下文容量增长或任意 prefill/decoding 收益；仅报告新训练配置对照，不把它写成现成推理开关。
- [ThinkPRM v1 §3.2–5、表 2、附录 E](https://arxiv.org/html/2504.16828v1#S4)：以合成验证链训练，但 1K 链受既有 PRM800K 步标签筛选。普通数学验证的表 2 比较了相同基模型下的零样本 judge 与训练 verifier，14B 的坏输出显著减少；QwQ 在 OlympiadBench 的坏输出比例反增。DiscPRM 比较不是同训练预算；best-of-N 比较同解答采样数，不等同 verifier FLOPs。Fig.33 的并行/串行对读限相同 token 预算，未证明成本或任一轴总占优。区分第一错误步、最终答案和过度自信的 yes/no score；仅报告有限 verifier 权衡，不声称可靠判分或自主流程。
- [DyMU v1 §3.1–3.2、§4.2、表 1–4](https://arxiv.org/html/2504.17040v1#S3)：相似视觉 token 在 encoder 已有有损合并；VTU 稀疏映射只把合并表示及位置关系虚拟展开，独立于位置的算子可对唯一嵌入计算，涉及 RoPE 的打分还需原位置角。不能从这种代数等价恢复合并前的不同特征。LLaVA 1.5 表 2 的 low 档均分 54.5 对 55.8，TextVQA 53.1 对 58.3；表 1 是单 attention 指定形状的 FLOPs，正文明确实际墙钟差小。无进一步微调不等无阈值校准或全模型净收益；只报位置敏感退化和理论/实测差，不新增普遍压缩机制。

此页保存原作者五项恢复、首批后续审阅和日期记录。其余具名条目已在[定点筛选账](LEGACY_SCREEN.md)和[周报 §3–4](../README.md#3-候选与判断)另作处置，不以原 DOI 行当作审阅或排除回执。

### DOI 日期和边界

以下从相应 `arxiv.content/findable` DOI 联合 UTC 下界与注册上界复算，不把 registered 改名为官方发布时间。上列五件以主线实际原榜为准。04-28 arXiv 出窗；若某项目存在更早同核官原件需另定位，不用旧表提交日。两个 04-24～28 包络不填确定首日。

| 精确 v1 DOI | UTC submitted | UTC 名义公告下界 | UTC registered 上界 | 北京公告日约束 |
| --- | --- | --- | --- | --- |
| [2504.14945](https://api.datacite.org/dois/10.48550/arXiv.2504.14945) Learning to Reason under Off-Policy Guidance | 2025-04-21T08:09:13Z | 2025-04-22T00:00:00Z | 2025-04-22T03:11:41Z | 2025-04-22 |
| [2504.14870](https://api.datacite.org/dois/10.48550/arXiv.2504.14870) Acting Less is Reasoning More! Teaching Model to Act Efficiently | 2025-04-21T05:40:05Z | 2025-04-22T00:00:00Z | 2025-04-22T03:09:54Z | 2025-04-22 |
| [2504.14992](https://api.datacite.org/dois/10.48550/arXiv.2504.14992) Efficient Pretraining Length Scaling | 2025-04-21T09:41:26Z | 2025-04-22T00:00:00Z | 2025-04-22T03:12:47Z | 2025-04-22 |
| [2504.15257](https://api.datacite.org/dois/10.48550/arXiv.2504.15257) FlowReasoner: Reinforcing Query-Level Meta-Agents | 2025-04-21T17:35:42Z | 2025-04-22T00:00:00Z | 2025-04-22T03:19:03Z | 2025-04-22 |
| [2504.15777](https://api.datacite.org/dois/10.48550/arXiv.2504.15777) Tina: Tiny Reasoning Models via LoRA | 2025-04-22T10:38:00Z | 2025-04-23T00:00:00Z | 2025-04-23T01:58:17Z | 2025-04-23 |
| [2504.16828](https://api.datacite.org/dois/10.48550/arXiv.2504.16828) Process Reward Models That Think | 2025-04-23T15:44:54Z | 2025-04-24T00:00:00Z | 2025-04-24T01:57:45Z | 2025-04-24 |
| [2504.17192](https://api.datacite.org/dois/10.48550/arXiv.2504.17192) Paper2Code: Automating Code Generation from Scientific Papers in Machine Learning | 2025-04-24T01:57:01Z | 2025-04-25T00:00:00Z | 2025-04-25T01:49:40Z | 2025-04-25 |
| [2504.18415](https://api.datacite.org/dois/10.48550/arXiv.2504.18415) BitNet v2: Native 4-bit Activations with Hadamard Transformation for 1-bit LLMs | 2025-04-25T15:17:52Z | 2025-04-28T00:00:00Z | 2025-04-28T01:51:43Z | 2025-04-28 |
| [2504.18225](https://api.datacite.org/dois/10.48550/arXiv.2504.18225) Even Small Reasoners Should Quote Their Sources: Introducing the Pleias-RAG Model Family | 2025-04-25T10:17:04Z | 2025-04-28T00:00:00Z | 2025-04-28T01:46:44Z | 2025-04-28 |
| [2504.18070](https://api.datacite.org/dois/10.48550/arXiv.2504.18070) PropRAG: Guiding Retrieval with Beam Search over Proposition Paths | 2025-04-25T04:47:34Z | 2025-04-28T00:00:00Z | 2025-04-28T01:43:05Z | 2025-04-28 |
| [2504.15133](https://api.datacite.org/dois/10.48550/arXiv.2504.15133) EasyEdit2: An Easy-to-use Steering Framework for Editing Large Language Models | 2025-04-21T14:33:55Z | 2025-04-22T00:00:00Z | 2025-04-22T03:16:11Z | 2025-04-22 |
| [2504.15120](https://api.datacite.org/dois/10.48550/arXiv.2504.15120) Kuwain 1.5B: An Arabic SLM via Language Injection | 2025-04-21T14:17:25Z | 2025-04-22T00:00:00Z | 2025-04-22T03:15:53Z | 2025-04-22 |
| [2504.15431](https://api.datacite.org/dois/10.48550/arXiv.2504.15431) Trillion 7B Technical Report | 2025-04-21T20:54:44Z | 2025-04-23T00:00:00Z | 2025-04-23T01:50:07Z | 2025-04-23 |
| [2504.15279](https://api.datacite.org/dois/10.48550/arXiv.2504.15279) VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models | 2025-04-21T17:59:53Z | 2025-04-22T00:00:00Z | 2025-04-22T03:19:34Z | 2025-04-22 |
| [2504.16072](https://api.datacite.org/dois/10.48550/arXiv.2504.16072) Describe Anything: Detailed Localized Image and Video Captioning | 2025-04-22T17:51:41Z | 2025-04-23T00:00:00Z | 2025-04-23T02:05:19Z | 2025-04-23 |
| [2504.16078](https://api.datacite.org/dois/10.48550/arXiv.2504.16078) LLMs are Greedy Agents: Effects of RL Fine-tuning on Decision-Making Abilities | 2025-04-22T17:57:14Z | 2025-04-23T00:00:00Z | 2025-04-23T02:05:27Z | 2025-04-23 |
| [2504.15681](https://api.datacite.org/dois/10.48550/arXiv.2504.15681) Vidi: Large Multimodal Models for Video Understanding and Editing | 2025-04-22T08:04:45Z | 2025-04-23T00:00:00Z | 2025-04-23T01:55:59Z | 2025-04-23 |
| [2504.16074](https://api.datacite.org/dois/10.48550/arXiv.2504.16074) PHYBench: Holistic Evaluation of Physical Perception and Reasoning in Large Language Models | 2025-04-22T17:53:29Z | 2025-04-23T00:00:00Z | 2025-04-23T02:05:21Z | 2025-04-23 |
| [2504.15843](https://api.datacite.org/dois/10.48550/arXiv.2504.15843) Pre-DPO: Improving Data Utilization in Direct Preference Optimization Using a Guiding Reference Model | 2025-04-22T12:39:30Z | 2025-04-23T00:00:00Z | 2025-04-23T01:59:51Z | 2025-04-23 |
| [2504.16929](https://api.datacite.org/dois/10.48550/arXiv.2504.16929) I-Con: A Unifying Framework for Representation Learning | 2025-04-23T17:59:01Z | 2025-04-24T00:00:00Z | 2025-04-24T02:00:08Z | 2025-04-24 |
| [2504.16427](https://api.datacite.org/dois/10.48550/arXiv.2504.16427) Can Large Language Models Help Multimodal Language Analysis? MMLA: A Comprehensive Benchmark | 2025-04-23T05:25:13Z | 2025-04-24T00:00:00Z | 2025-04-24T01:48:17Z | 2025-04-24 |
| [2504.17025](https://api.datacite.org/dois/10.48550/arXiv.2504.17025) Optimizing LLMs for Italian: Reducing Token Fertility and Enhancing Efficiency Through Vocabulary Adaptation | 2025-04-23T18:12:27Z | 2025-04-25T00:00:00Z | 2025-04-25T01:45:38Z | 2025-04-25 |
| [2504.17816](https://api.datacite.org/dois/10.48550/arXiv.2504.17816) Learning Zero-Shot Subject-Driven Video Generation Using 1% Compute | 2025-04-23T06:48:31Z | 2025-04-24T00:00:00Z | 2025-04-28T01:37:02Z | 跨日未定 |
| [2504.17761](https://api.datacite.org/dois/10.48550/arXiv.2504.17761) Step1X-Edit: A Practical Framework for General Image Editing | 2025-04-24T17:25:12Z | 2025-04-25T00:00:00Z | 2025-04-25T02:03:45Z | 2025-04-25 |
| [2504.17502](https://api.datacite.org/dois/10.48550/arXiv.2504.17502) RefVNLI: Towards Scalable Evaluation of Subject-driven Text-to-image Generation | 2025-04-24T12:44:51Z | 2025-04-25T00:00:00Z | 2025-04-25T01:57:10Z | 2025-04-25 |
| [2504.17432](https://api.datacite.org/dois/10.48550/arXiv.2504.17432) Breaking the Modality Barrier: Universal Embedding Learning with Multimodal LLMs | 2025-04-24T10:51:52Z | 2025-04-25T00:00:00Z | 2025-04-25T01:55:30Z | 2025-04-25 |
| [2504.15376](https://api.datacite.org/dois/10.48550/arXiv.2504.15376) Towards Understanding Camera Motions in Any Video | 2025-04-21T18:34:57Z | 2025-04-23T00:00:00Z | 2025-04-23T01:48:50Z | 2025-04-23 |
| [2504.17207](https://api.datacite.org/dois/10.48550/arXiv.2504.17207) Perspective-Aware Reasoning in Vision-Language Models via Mental Imagery Simulation | 2025-04-24T02:41:34Z | 2025-04-25T00:00:00Z | 2025-04-25T01:50:01Z | 2025-04-25 |
| [2504.17789](https://api.datacite.org/dois/10.48550/arXiv.2504.17789) Token-Shuffle: Towards High-Resolution Image Generation with Autoregressive Models | 2025-04-24T17:59:56Z | 2025-04-25T00:00:00Z | 2025-04-25T02:04:28Z | 2025-04-25 |
| [2504.17343](https://api.datacite.org/dois/10.48550/arXiv.2504.17343) TimeChat-Online: 80% Visual Tokens are Naturally Redundant in Streaming Videos | 2025-04-24T07:59:46Z | 2025-04-25T00:00:00Z | 2025-04-25T01:53:17Z | 2025-04-25 |
| [2504.17040](https://api.datacite.org/dois/10.48550/arXiv.2504.17040) DyMU: Dynamic Merging and Virtual Unmerging for Efficient VLMs | 2025-04-23T18:38:18Z | 2025-04-25T00:00:00Z | 2025-04-25T01:46:00Z | 2025-04-25 |
| [2504.18373](https://api.datacite.org/dois/10.48550/arXiv.2504.18373) Auto-SLURP: A Benchmark Dataset for Evaluating Multi-Agent Frameworks in Smart Personal Assistant | 2025-04-25T14:17:47Z | 2025-04-28T00:00:00Z | 2025-04-28T01:50:44Z | 2025-04-28 |
| [2504.15217](https://api.datacite.org/dois/10.48550/arXiv.2504.15217) DRAGON: Distributional Rewards Optimize Diffusion Generative Models | 2025-04-21T16:41:40Z | 2025-04-22T00:00:00Z | 2025-04-22T03:18:07Z | 2025-04-22 |
| [2504.15270](https://api.datacite.org/dois/10.48550/arXiv.2504.15270) Quicksviewer: An LMM with Early Video Compression using Annealed Gumbel-Softmax | 2025-04-21T17:57:21Z | 2025-04-22T00:00:00Z | 2025-04-22T03:19:21Z | 2025-04-22 |
| [2504.15266](https://api.datacite.org/dois/10.48550/arXiv.2504.15266) Roll the dice & look before you leap: Going beyond the creative limits of next-token prediction | 2025-04-21T17:47:46Z | 2025-04-22T00:00:00Z | 2025-04-22T03:19:16Z | 2025-04-22 |
| [2504.15254](https://api.datacite.org/dois/10.48550/arXiv.2504.15254) CRUST-Bench: A Comprehensive Benchmark for C-to-safe-Rust Transpilation | 2025-04-21T17:33:33Z | 2025-04-22T00:00:00Z | 2025-04-22T03:18:59Z | 2025-04-22 |
| [2504.16082](https://api.datacite.org/dois/10.48550/arXiv.2504.16082) MR. Video: "MapReduce" is the Principle for Long Video Understanding | 2025-04-22T17:59:41Z | 2025-04-23T00:00:00Z | 2025-04-23T02:05:33Z | 2025-04-23 |
| [2504.16064](https://api.datacite.org/dois/10.48550/arXiv.2504.16064) Boosting Generative Image Modeling via Joint Image-Feature Synthesis | 2025-04-22T17:41:42Z | 2025-04-23T00:00:00Z | 2025-04-23T02:05:07Z | 2025-04-23 |
| [2504.16915](https://api.datacite.org/dois/10.48550/arXiv.2504.16915) DreamO: A Unified Framework for Image Customization | 2025-04-23T17:41:44Z | 2025-04-24T00:00:00Z | 2025-04-24T01:59:48Z | 2025-04-24 |
| [2504.16801](https://api.datacite.org/dois/10.48550/arXiv.2504.16801) Decoupled Global-Local Alignment for Improving Compositional Understanding | 2025-04-23T15:20:53Z | 2025-04-24T00:00:00Z | 2025-04-24T01:57:08Z | 2025-04-24 |
| [2504.14977](https://api.datacite.org/dois/10.48550/arXiv.2504.14977) RealisDance-DiT: Simple yet Strong Baseline towards Controllable Character Animation in the Wild | 2025-04-21T09:09:21Z | 2025-04-22T00:00:00Z | 2025-04-22T03:12:25Z | 2025-04-22 |
| [2504.15280](https://api.datacite.org/dois/10.48550/arXiv.2504.15280) Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs | 2025-04-21T17:59:53Z | 2025-04-22T00:00:00Z | 2025-04-22T03:19:35Z | 2025-04-22 |
| [2504.14899](https://api.datacite.org/dois/10.48550/arXiv.2504.14899) Uni3C: Unifying Precisely 3D-Enhanced Camera and Human Motion Controls for Video Generation | 2025-04-21T07:10:41Z | 2025-04-22T00:00:00Z | 2025-04-22T03:10:35Z | 2025-04-22 |
| [2504.15716](https://api.datacite.org/dois/10.48550/arXiv.2504.15716) DianJin-R1: Evaluating and Enhancing Financial Reasoning in Large Language Models | 2025-04-22T09:01:04Z | 2025-04-23T00:00:00Z | 2025-04-23T01:56:50Z | 2025-04-23 |
| [2504.16921](https://api.datacite.org/dois/10.48550/arXiv.2504.16921) IberBench: LLM Evaluation on Iberian Languages | 2025-04-23T17:48:25Z | 2025-04-24T00:00:00Z | 2025-04-24T01:59:56Z | 2025-04-24 |
| [2504.17821](https://api.datacite.org/dois/10.48550/arXiv.2504.17821) VideoVista-CulturalLingo: 360$^\circ$ Horizons-Bridging Cultures, Languages, and Domains in Video Comprehension | 2025-04-23T13:47:30Z | 2025-04-24T00:00:00Z | 2025-04-28T01:37:09Z | 跨日未定 |
| [2504.18039](https://api.datacite.org/dois/10.48550/arXiv.2504.18039) MultiMind: Enhancing Werewolf Agents with Multimodal Reasoning and Theory of Mind | 2025-04-25T03:12:43Z | 2025-04-28T00:00:00Z | 2025-04-28T01:42:20Z | 2025-04-28 |
| [2504.15485](https://api.datacite.org/dois/10.48550/arXiv.2504.15485) CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting | 2025-04-21T23:38:43Z | 2025-04-23T00:00:00Z | 2025-04-23T01:51:23Z | 2025-04-23 |
| [2504.15524](https://api.datacite.org/dois/10.48550/arXiv.2504.15524) IPBench: Benchmarking the Knowledge of Large Language Models in Intellectual Property | 2025-04-22T02:00:41Z | 2025-04-23T00:00:00Z | 2025-04-23T01:52:18Z | 2025-04-23 |
| [2504.15921](https://api.datacite.org/dois/10.48550/arXiv.2504.15921) ViSMaP: Unsupervised Hour-long Video Summarisation by Meta-Prompting | 2025-04-22T14:06:01Z | 2025-04-23T00:00:00Z | 2025-04-23T02:01:45Z | 2025-04-23 |
| [2504.17670](https://api.datacite.org/dois/10.48550/arXiv.2504.17670) DiMeR: Disentangled Mesh Reconstruction Model | 2025-04-24T15:39:20Z | 2025-04-25T00:00:00Z | 2025-04-25T02:01:28Z | 2025-04-25 |
| [2504.17414](https://api.datacite.org/dois/10.48550/arXiv.2504.17414) 3DV-TON: Textured 3D-Guided Consistent Video Try-on via Diffusion Models | 2025-04-24T10:12:40Z | 2025-04-25T00:00:00Z | 2025-04-25T01:55:04Z | 2025-04-25 |
| [2504.17788](https://api.datacite.org/dois/10.48550/arXiv.2504.17788) Dynamic Camera Poses and Where to Find Them | 2025-04-24T17:59:56Z | 2025-04-25T00:00:00Z | 2025-04-25T02:04:27Z | 2025-04-25 |
