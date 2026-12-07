# 2025-05-17 历史 Daily：第三批准入与作者标准证据

下列证据已由作者按精确 v1 定点读取。原始日期和本窗准入见 [ARXIV.md](./ARXIV.md)。各项已独立校准准入，证据层与日级最终复核未完成。

## [EWMBench: Evaluating Scene, Motion, and Semantic Quality in Embodied World Models](https://arxiv.org/html/2505.09694v1)

拟评分：2 + 1 + 2 = 5。§3.2/§4 Fig.5–6、表2：场景比较 DINOv2 patch 向量，动作由适配的末端执行器 detector 追踪、与参考轨迹的偏移及形状比较，语义另算；三个评价对象不是一个画质分数。四种受评生成模型上人工排序与 EWMBench 的一致程度优于 VBench，支持特定受测片段的选择变化，不证明一点轨迹代理能够判所有交互因果。排序归并、标注与参考轨迹成本，运动/末端检出失败及未知场景泛化应单独列；无真实闭环控制验收。

## [Exploring the generalization of LLM truth directions on conversational formats](https://arxiv.org/html/2505.09807v1)

拟评分：2 + 1 + 2 = 5。§2–3、Fig.4–8：固定两种 8B 指令模型（Llama-3、Ministral），在三类基础对话的末句或长后缀版本、以及两者均加固定 phrase 的版本对比 activation probe 迁移；离末位更远时原 probe 明显退化。无关控制 phrase 对照部分改善，询问真假专用 phrase 平均进一步改善，支持一致读出和目标回顾的可能性，不证明恢复的激活维度是内部 universal truth。报告有关人工构造真假标签、句位和提示结构，不授真实欺骗检测或上线保证。

## [Pre-Act: Multi-Step Planning and Reasoning Improves Acting in LLM Agents](https://arxiv.org/html/2505.09970v1)

拟评分：2 + 1 + 2 = 5。§3–4、Table 2 与两级评价：在同样模型和任务上比较先生成多步计划、每次 tool result 重写后续计划与 ReAct 一次一步。Turn-level 对标注动作算召回、工具参数精确匹配；最终对话 E2E 走另一套模型辅助评价及工具响应，不能把两分母合并。Glaive/私有/Almita 相对于 ReAct 的局部增益与 fine-tuned 70B 对 GPT-4 跨模型对照分开；计划长度和推理 token 没有隔离到同预算，不承诺低延迟、独立变更安全或计划可执行。

## [ImagineBench: Evaluating Reinforcement Learning with Large Language Model Rollouts](https://arxiv.org/html/2505.10010v1)

拟评分：2 + 1 + 2 = 5。§3–5、Fig.6：先在有真实交互的训练任务上拟合语言模型，再生成未见指令的 imagined transitions，与环境轨迹共同喂入 BC、CQL 等离线策略；训练 batch 按 1:1 混合，3 random seeds，最后 5 checkpoints 均值。对新任务有真正环境 rollout 的参照，摘要 hard 条件 35.44% 比 64.37%，不是给定真/假轨迹完全可等同；同动作换说法的 rephrasing 有不遵从平均排序（如 CQL）的边界。文本 policy 目标、模拟域、生成算力/筛查成本保留，不能把新任务生成样本当无条件替代真实交互或真机安全。

## [Exploring the Deep Fusion of Large Language Models and Diffusion Transformers for Text-to-Image Synthesis](https://arxiv.org/html/2505.10046v1)

拟评分：3 + 1 + 2 = 6。§4–5 Tables 1–2：逐层共享 self-attention 对照长上下文 LLM 最末层条件的 shallow self/cross-attention，统一 VAE、训练配置（BF16/TPU v4，batch=512）及推理 25 步、CFG=6；三个架构参数仍是 2.45B/2.47B/2.62B，并非严格等量。相对 shallow cross-attention，deep fusion 的 GenEval 0.51 vs 0.49、DPG 76.6 vs 76.3，但 FID 27.33 vs 24.00 反退。另 A100/AMP/BS1 测得约 1.66s vs 1.86s，显卡及统计条件不能混成所有 setting 的净收益；文本契合、视觉质量与总开销需分开选。

## [FlowDreamer: A RGB-D World Model with Flow-based Motion Representations for Robot Manipulation](https://arxiv.org/html/2505.10075v1)

拟评分：2 + 2 + 2 = 6。§3–4 Fig.2/4/6/7：用动作与 RGB-D 先预测显式 3D scene flow，再让扩散根据此中间量渲染下一帧。反转 flow 使预测明显变差，支持渲染器消费了 motion 条件；相关性图不是误差的完整因果分解。VP² 下 RoboDesk 4 seeds/Robosuite 3 seeds，对照单阶段 RGB-D Vanilla 有帮助，但其他视觉视频模型平均仅可比（上下文设置有别）；作者另测 RT-1/Language Table 视觉预测。额外预测器、深度感知、累积误差、规划回放付费，漂亮图像不证明闭环控制或真实安全。

## [XRAG: Cross-lingual Retrieval-Augmented Generation](https://arxiv.org/html/2505.10089v1)

拟评分：2 + 2 + 2 = 6。§5 Table 4–6：给定两篇支持、六个 distractors，英文文档+非英提问常切回英文答案；多语检索对照分别替换 query、支持和干扰语言，支持证据融合是独立的失败点。5 个模型；三模型评审 majority vote 加语言检测，不是先用不同 retriever 再猜原因。人工一致性 Cohen’s κ 0.71，译文方案和新闻主题仍影响结果。同模型的检索、对齐和回答语言需要单独监控，不由一个 QA 分数抵消多个失败，非自然召回率测量。

## [Mining Hidden Thoughts from Texts: Evaluating Continual Pretraining with Synthetic Data for LLM Reasoning](https://arxiv.org/html/2505.10182v1)

拟评分：2 + 1 + 2 = 5。§3–4 Fig.1/4：用 Gemma2-9B-it 给 OpenWebMath/FreeLaw 文本附加合成假想推理，base Gemma2-9B 对照相同原文本常规 CPT；Fig.4 同累计 token 点仍有差，不只增加 token 数。MMLU 难题分类来自评估流程，局部 ~8 分差不等因果证明思维深度；同教师、语料处理、质量与 exposure／FLOPs 并非全消融。Law→STEM 的转移属于该设置，不证明还原了文本作者未写出的真实思考、任意专业语料都应改写，且要计合成筛查成本。

## [Hierarchical Document Refinement for Long-context Retrieval-augmented Generation](https://arxiv.org/html/2505.10413v1)

拟评分：2 + 2 + 2 = 6。§3–4, Table 1–2、Appendix C：用轻量 XML 表示层级概要和段落首尾片段，按引用恢复原文后，先按全局 query 目标组织、再自适应选择局部片段；缩表示可增 parser 损失，不能凭匹配断言引用正确。七个 QA 集中将其他 refiner 与 LongRefiner 放在同一 2k tokens 限制，full context 为单独无上限对照；可用输入、人评/打分与预算不混。附录的 vLLM/T=0 和 Qwen2.5-7B 迁移是限定对照，preprocess、reranker 和 `LongRefiner` 自己的额外训练推理需入账，不以单表均值保证所有语料 10×。

## [UniEval: Unified Holistic Evaluation for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2505.10483v1)

拟评分：2 + 1 + 2 = 5。§3–4 Fig.2/4、表2：统一模型先生成视觉输出，再由自身理解路径回答多选题，题集覆盖 81 细标签；额外模型对照可做只评 generation。它把理解误差计入统一分而不是让外部 judge 独占误差，但生成与 scorer 同一模型不能提供独立 generation 证明。十种 open unified models 的 invalid 输出也进入结果，Fig.4 人评对照只支持所选样本、题型与分母。自评相关错误、多选猜测、生成成本与人评开销需保留，不从单榜推任意多模态质量。

## 追加的第四批标准证据

以下五项已独立通过精确题摘准入。

### [KAITIAN: A Unified Communication Framework for Enabling Efficient Collaboration Across Heterogeneous Accelerators in Embodied AI Systems](https://arxiv.org/html/2505.10183v1)

2 + 2 + 2 = 6。§3–4、Fig.2–3：组内复用 NCCL/CNCL，跨 NCCL/CNCL 用通用通信，profile 给不等算力分配训练样本。在 GTX1080 两卡与两 MLU 的 CIFAR-10 实验，4 accelerator 混合 137.4s 对 2GPU 236.4s 或 2MLU 166.3s，不是同卡预算的提速。Fig.3 比较的 adaptive/fixed 切分文字有示意表述，没完整给定设备比分配数据，不推 ‘最佳’。通信桥/同步、profile 漂移、故障和异构 numerical equality 均要求独立确认；不采用 42% 为同预算 LLM/VLA 或生产收益。

### [J1: Incentivizing Thinking in LLM-as-a-Judge via Reinforcement Learning](https://arxiv.org/html/2505.10320v1)

2 + 2 + 2 = 6。§2.2–§3.2、Tables 2–3：构建成正确/错误响应判定，用可检验的判定反馈训练 8B/70B judge；交叉顺序下重复评估。同模型双序训练减少但不消除 position flip；pointwise 独立打分结构上避免比较位置，但同分变 tie，既非自动正确也不是独立人类验证。Table3 的正确性、consistency 与 flip/tie 不能合并解释为统一偏差；多样本测试增吞吐/latency 开销，长思路不自动是有效度证据。

### [Rethinking Repetition Problems of LLMs in Code Generation](https://arxiv.org/html/2505.10402v1)

2 + 1 + 2 = 5。§3–5 Table 1–2：以程序结构而非同一子串匹配待惩罚位置，基于语法降低复读驱动 token 概率；对比普通解码策略的 CodeRepetEval 三类来源（合成、基准、现有仓库），另用 HumanEval/MBPP 观察任务质量。合成子集并不是所有 repetition 指标都最优，λ、语言语法、未完成片段和正常惯用重复的误伤边界均存在；未测生产执行安全，低重复不等正确。

### [Learning to Think: Information-Theoretic Reinforcement Fine-Tuning for LLMs](https://arxiv.org/html/2505.10425v1)

2 + 2 + 2 = 6。§3–5、Appendix Fig.9–10：episode 贡献用参数信息增益代理、压缩惩罚和低秩 Fisher 近似，分开作用于 reward、参数变化路径和估计代价。作者对照 outcome reward 及替换 learned reward、去惩罚、随机层估计，读数包括准确率/生成 tokens；较少 token 不等更省总训练预算，估计、额外运行及与外部 correctness 的偏差要独立确认。A100 批量 64/128/256 等仅是该实验假设，通用 ‘不用 evaluator’ 不等能独立认证未见任务质量。

### [Real-Time Out-of-Distribution Failure Prevention via Multi-Modal Reasoning](https://arxiv.org/html/2505.10547v1)

2 + 2 + 2 = 6。§4–5.3 Table 1–2、Fig.6：慢 VLM 校准风险/备用目标后缓存；仅由 monitor 触发较快 reach-avoid 规划，不能把 VLM 无限制直接变 actuator。ANYmal 数据主要是语义检测而非闭环 recovery；CARLA 轨迹与 Jetson Nano 无人机 hardware demo 分分母，组件均值 0.011s/1.28s（检测/规划）不等最坏时限或完整反应时间。作者仍需指定语义 fallback 策略与静态避让区，monitor 漏报、动态对象、真实硬件异常需冻结更安全状态，保已知控制规则与人工，不从声明 ‘不用人为干预’ 推生产实体安全。

## 尾批作者标准证据

只处理已有具名条目，未展开新来源。日期见 `ARXIV.md`；独立准入与证据验收以日报记录为准。

### [ManipBench: Benchmarking Vision-Language Models for Low-Level Robot Manipulation](https://arxiv.org/html/2505.09698v1)

2 + 1 + 2 = 5。§5–7 Table 4/10 对有动作/关键点的题与 7 个未见真机任务分轨测；主表八模型、每任务三次，聚合 MCQ 的 Pearson 0.889、Spearman 0.850 是这组试验的相关，不是每次预测的可靠度认证，模拟题子集的相关更弱。Hard 一项所有模型都为 0/3，所测模型即使有较高 MCQ 分也不能用同分对硬例部署放行。题面有明确备选方案，不测开放控制；动作执行、安全与生成策略的新任务外推仍须真机约束。

### [EnerVerse-AC: Envisioning Embodied Environments with Action Condition](https://arxiv.org/html/2505.09723v1)

2 + 2 + 2 = 6。§3–4.2 Fig.6–7：trajectory-conditioned video diffusion 从预测动作产生下一段多视角观察，作者比较真机与生成视频的跨任务次序及一个 ‘Take a Bottle’ 的三个 checkpoint 趋势。3 名独立评审判断成功/失败；是否盲于来源、统计不确定性未在对应段落披露，绝对率并不相同。更长序列出现模糊；单视角约 30 chunk、多视角约 10 chunk 的观察边界不是控制 horizon 保证。§4.3 20 宗示范 vs 20 再加 30% 生成的案例从 0.28 到 0.36，新增量与真实性不可分；不可把弱相对校准变成无真机上线承诺。

### [Rethinking Circuit Completeness in Language Models: AND, OR, and ADDER Gates](https://arxiv.org/html/2505.10039v1)

2 + 2 + 2 = 6。§2.2–§4.3.1 Table 1、Fig.4：一条 OR 支路受扰时另一条可代偿，单向 noising 可能只选一边或全漏；组合 noising 与 denoising 并对齐边数，分别检验保留子图对输出的 faithfulness 和移除它后性能是否退化的 completeness。GPT2-small 三任务 IOI/GT/句法一致性，在 ACDC/EAP/EdgePruning 比较等规模 circuit 的移除 KL/准确率；Ns+Dn 更常使剩余能力恶化，只证任务/干预约定下找回更多路径。门限/平行边、等边数但非同语义、探针/替换预算都可影响结果，不推出每条真实推理都可恢复为这些门。

### [Towards a Deeper Understanding of Reasoning Capabilities in Large Language Models](https://arxiv.org/html/2505.10543v1)

2 + 1 + 2 = 5。§4 SmartPlay、Table 1–2：简单 Bandit/RPS 的 agent 并不因更长反思一律变好；更难环境的策略收益也有种子间差异。Table 2 的 Mistral-Nemo-12B 5 次运行中，2-disk Hanoi 无辅助条件 Reflection+Oracle 42% 对 base 2%，难到 3 disks 两者均 0%（随机 2%）；显示合法动作会改变效应，不能只归给语言推理。两项最靠近同模型对照的目的是说明收益不能搬进不同交互合同。不比较不同 horizon/episode 数的人类基准，不从相关图证明复杂计划是性能变化唯一原因。

### [Out-of-distribution generalisation is hard: evidence from ARC-like tasks](https://arxiv.org/pdf/2505.09716v1)

2 + 1 + 2 = 5。exact-v1 PDF Results Fig.3–5 对两种合成网格 Translate/Rotate、三个分布变化距离、MLP/CNN/Transformer 及轴向 pointer 变体；输出评分是整图正确，另检查网络实际从何位置复制像素。合适轴向模型在受测 Translate Distance2 可 100%，另一种数据上的排序不同；即使输出对，隐变量检查仍可拒绝因果主张。有限参数匹配调整了内部 MLP 容量，10 runs 置信区间支持受测任务，不证明所有 ARC 或自然文本模型不能 OOD，也不替代结构干预。

### [Improving the Euclidean Diffusion Generation of Manifold Data by Mitigating Score Function Singularity](https://arxiv.org/html/2505.09922v1)

2 + 1 + 2 = 5。§2–5 Table 1–2、Fig.1：在嵌入曲面附近低噪声条件，normal 和 tangent score 的尺度不同。Niso-DM 改法向噪声、Tango-DM 只拟合切向；一般曲面后者未必能直接用原 reverse SDE，需要合适 annealing/投影等条件。toy plane 的 MMD 与 mesh 五次运行的 JS 分开，rescaling 是另一影响因素；不能从曲面上的样本直方图推出所有真实高维数据或生成吞吐。切向/法向估计与离散求解成本不能略；仅谈生成机制，不进入学科应用。

### [From Trade-off to Synergy: A Versatile Symbiotic Watermarking Framework for Large Language Models](https://arxiv.org/html/2505.09924v1)

2 + 2 + 2 = 6。§3–4 Tables 1–2、Fig.4：比较串联、并联、混合和两种单一方案；熵门改变被添加哪种信号，阈值和文本质量的共变是结果条件。C4/OpenGen 与 OPT/GPT-J 的 TPR/TNR、AUC、PPL 与任务质量需保留不同分母。正文一处把 TPR=1 解释为无 false-positive，并不成立：它约束正类漏检，假阳性应看 TNR 或 FPR。同配置有限读数不能签来源归因，不覆盖分布漂移、阈值换档与新模型；不展开规避攻击步骤。

### [CAFE: Retrieval Head-based Coarse-to-Fine Information Seeking to Enhance Multi-Document QA Capability](https://arxiv.org/html/2505.10063v1)

2 + 2 + 2 = 6。§3–4 Table 1、3：用 prefill attention heads 给候选文档分粗得分，然后对候选证据 span 加 bias，而非把剩下疑似 distractors 全删；因此有召回和注意力分配两道可对照的预算。SQuAD、HotpotQA、MuSiQue、不同输入长度及三种所测 instruct LLM 对照 first stage only；改进随任务而变，不认 head 权重为因果归因证书。需要在独立任务 profile 找头、访问/修改 attention、校准阈值并验 ground truth；不支持所有 attention backend、长程服务加速或无丢事实。

### [SpikeVideoFormer: An Efficient Spike-Driven Video Transformer with Hamming Attention and $\mathcal{O}(T)$ Complexity](https://arxiv.org/html/2505.10352v1)

2 + 1 + 2 = 5。§3.2–4 Fig.4、Tables 1–2：二值 0/1 脉冲映射为 −1/+1，归一化 Hamming 为常数项与内积项；去掉 softmax 后先算 KᵀV（及值和），避免显式全配对矩阵。比较 joint/分层/按 channel factorized，在给定 D 时理论操作量 $\mathcal O(TND^2)$ 随帧数线性，D 维开销仍在，不等任何硬件端时间线性。C=32/64 为 15.1M/55.4M 参数、ImageNet-1K 初始、Kinetics 32 帧 stride2 等实验；同 spike 模型上的 joint/替代注意力不等拿模型代硬件省电。SOP/能耗估算受 firing rate、算子面积与硬件假设，未验所有真实设备，长序列/各下游任务不同分母。

### [NVSPolicy: Adaptive Novel-View Synthesis for Generalizable Language-Conditioned Policy Learning](https://arxiv.org/html/2505.10359v1)

2 + 2 + 2 = 6。§III–IV Table II–IV：固定视角对照动态选择；CALVIN 归零合成视图、去 feature disentanglement 分别比较。去分责时五项连续成功长度均值 2.93→2.74，说明这个 bundle 的局部效用，不证明 synthetic view 与真实视觉等价，也不认证每个 latent 分别只带语义/几何。真机相对 SPIL 为 5 任务各 10 次且用共享 adaptation 模块；相机、渲染模型、出图退化、训练和推理时费应独立计，不由模拟 SOTA 代控制安全。

### [IN-RIL: Interleaved Reinforcement and Imitation Learning for Policy Fine-Tuning](https://arxiv.org/html/2505.10442v1)

2 + 2 + 2 = 6。§3–5 Fig.8–9：在若干 RL steps 后加入 demonstration 的 IL 更新，同时按冲突投影，比较仅 RL、朴素交错及两种分离路径。DPPO 的一个 panel 在约 4M/9M 环境交互达到相近水平，反侧是在 Hopper/One-Leg 简单交错可更差；不同 m 使用相同 10M 环境步。梯度计算与 demonstration 处理不是免费，这个试验匹配的是环境 interaction 不是等 CPU/GPU 成本。条件性理论、模拟任务、实际错步率与真机安全各有不同分母。

### [Does Feasibility Matter? Understanding the Impact of Feasibility on Synthetic Training Data](https://arxiv.org/html/2505.10551v1)

2 + 2 + 2 = 6。§3–4 Table 1 匹配底图和局部背景、颜色、纹理编辑，以同数优化步比较 real-only／合成可行和不可行／混合，合成/真图样本比 5:1，LoRA CLIP ViT-B/16。许多属性两类差值小，但 AirCraft 背景可行图高 1.8 点，颜色、纹理有不一致方向；背景与可行性的收益不能混为一条结论。编辑低级痕迹、LLava 自动过滤、同底图复用和固定有限人口可能混淆；原文一处百分比与计数括注不一致，因此不采统一占比、不把分类局部试验推广成所有 synthetic data 无需过滤。
