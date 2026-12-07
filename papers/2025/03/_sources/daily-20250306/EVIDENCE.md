# 2025-03-06 Daily：作者证据

本页只记录本窗精确版本的作者审阅。首批独立校准通过不等于证据复核通过。下述实验均为论文作者结果，未核运行时实现、独立复现或生产 SLO。

## Q-Filters v1：深入审阅

[正文 §3.1–3.2、§4–5、附录 A–C](https://arxiv.org/html/2503.02812v1)。常见驱逐法用过去 query 的注意力统计估计重要性；高效 fused attention 不默认输出整图，拿这些权重作驱逐依据会改变 kernel 接口。Q-Filters 在一个模型上离线采 per-layer/head query 激活，对未中心化表示取第一右奇异向量并按 query 投影方向定号；在线用 key 与固定方向的内积做排序代理。GQA 对同一 KV head 的 query 方向取平均。推理不用当前请求的 attention weights；校准后方向固定，不等于模型间方向可混用，也不等于筛选无需计算。

Theorem 3.3 与附录 A 在文中方向和矩假设下给的是对**平均未归一化 logit**的关系。softmax 的分母及因果可见集随 query 改变；近似平均 logit 不保证对任意 future query 的权重排序，GQA 平均也可能掩盖少数 query head。观察到的 head-wise Spearman 不能替代这些保证。附录 B 与 §5 的 Qwen2.5-7B-Instruct 语言建模差距较 Llama 不明显，作者把 QKV projection bias 作为可能解释，不是已证明因果。

- 质量：§4 的 NIAH、RULER、受限上下文语言建模是三个不同问题。表 1 的 Llama-3.1-70B-Instruct、RULER 4096、8 倍压缩，Q-Filters 平均 56.1 vs SnapKV 50.5，但 QA 子项 37.6 vs 42.8；不能由平均或单针 99% 推断各类检索/生成无损。§4.1 的多个校准集只支持测试人口中的方向相似性；文中统一采用 3,000 个表示样本的协议，不能据此给所有模型/域通用校准样本数。
- 费用：Fig.1 是 2×A100、Llama-3.1-70B-Instruct、8192 token、8 倍压缩的 TTFT/质量对照；§4.3 Fig.10 另是 64K 条件。静态投影避免 attention map 和相应中间写回，但仍付 Q 校准、K 打分、top-k、写回/整理和动态缓存管理成本。正文未建立服务并发、排队、尾 TPOT 或 SLO；为了这条命题不将 TTFT 解释为 throughput，也不从逻辑 8 倍压缩推导 HBM 释放倍数。未以 70B 校准段落中不一致的 Llama 版本标签补写精确型号。

Books：`INFER-KV-CACHE` Ch45 已在 [Token Budget 不是实际释放的 Memory Budget](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#token-budget-不是实际释放的-memory-budget) 与 [压缩率不是常数](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩率不是常数response-spectrum-决定风险下界) 区分物理回收及 query-aware / agnostic 风险；未在对应段落发现「离线 query 几何→运行时 key-only 打分→不要求 fused kernel 暴露 weights」这条可独立采用的中间设计。窄拟案：在 Ch45 压缩/驱逐选择附近增加 1 段，把 fixed per-head direction 作为 K-norm 与 query-aware 选择之间的分支；只写平均 logit 假设、任务/模型反退和校准/选集/分页费用。保留 Full KV、recency/sink 与 query-aware fallback；不写常量精度保证或端到端加速。已按主协调授权写入该节 query visibility 后，作者已顺读新增和两侧，独立写后复核已通过（[回执](INDEPENDENT.md#已实际写入的-books-后验复核)）。

## ChunkFlow v1：深入审阅

[正文 §3–5、Alg.1–2、§6 表 2–6/图 7–8](https://arxiv.org/html/2503.02356v1)。长尾 SFT 里把每条序列当调度粒度会出现 DP rank 负载差及 PP 气泡。ChunkFlow 容量打包短序列、把长序列切成有稳定身份的依赖块；同一长样本的 forward 依次依赖前缀 K/V，backward 逆序消费后块传回的 dKV。Alg.2 对超过保留阈值的早期块二次 forward，保留必需 K/V，重算非跨块激活；`K × ChunkSize` 是局部 activation 保留量口径，不是 HBM 的恒定上界。§6.3.1 表 5 对相同块长的 256K 与 32K 仍有内存差，正文明确当前实现保存所有跨块 K/V、未卸载。保留更多激活减少重算，但 PP 的 in-flight 存活状态还受 stage 排程约束。

- §6 比同系列 Qwen2.5 / Megatron-LM，在 Alibaba Cloud `ml.gu7ef.8xlarge-gu100`、全局 batch 256、micro-batch 1、32K / 256K 上限的构造长尾数据，按上下文删掉超限样本再比较训练迭代时间。对照使用相同 TP/SP/PP 组合；部分基线为避免 OOM 使用 full recomputation，而 ChunkFlow 采用 selective。最高 4.53 倍是组合收益，不能归于单一调度改动。作者的 72B 同重算策略对照仍有增益，但非训练收敛实验；dtype、重复/不确定性与端到端训练质量不能从该迭代图补造。
- §5 图 7 给反例：不合适的分块/保留可让原 1F1B 变慢约 15%；§6.3.2 表 6 在 7B、256K、`ChunkSize×K` 固定时，`(8K,4)` 胜过更小块和更少块，原因分别涉及算子粒度和 bubble，不存在块越小越快。复核应检查 mask、原样本位置/token loss、dKV 回收、全步重算/通信成本。

Books：已有覆盖，`TRAIN-PIPELINE-PARALLEL` Ch38 [分块、保存与重算怎样共同选择](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择) 现用 InfiniPipe 区分长样本因果分块/短样本打包、块内激活与必须留存的 K/V/dKV、重新填排和真实 step 验证。这已承载本次可采机制；本报告补 ChunkFlow 的历史实证与 4.53 倍口径，不为形成 diff 复制同段。未触碰 Ch36。

## SpecInF v1：标准审阅

[正文 §2.2、§3.1–3.3、§5.1–5.3 图 4–7](https://arxiv.org/html/2503.02550v1)。预先按峰值 HBM、在线请求最短执行时间与训练空泡匹配共置实例。Bubble Monitor 以约 2 ms 窗口看训练侧提交计数而非仅看低频 NVML；Kernel Barrier gate 推理提交，scheduler 经保守、增量、稳定阶段逐步放行，离线追吞吐，在线追尾延迟。零提交仍可能有 kernel 在飞，所以这里是有保守等待的调度信号，不是物理 GPU 空闲证明，也不等于抢占保证。与 speculative decoding 无关。

4×A100-40GB，PyTorch 1.11 / DeepSpeed 0.11.1 / CUDA 11.7。DP 为 BERT/RoBERTa 类训练，MP/PP 涉及 LLaMA2-7B / ChatGLM-6B 微调；被填充推理包括 ResNet/VGG/BERT/GPT2 等，在线以 Poisson 到达测试。DP 离线结果最高 14 倍对应 TGS，MPS 对照是 1.23–3.5 倍；在线 p95 最高下降 67% 对应 MPS，对照另有独占（额外 GPU）和无约束并行。PP 的气泡较短，收益接近 MPS；多实例 RoBERTa–ResNet 有小于 7% 的训练吞吐下降，不能写成零扰动。序列长/生成请求协议、推理精度和任意并发的固定 SLO 未披露于有关结果或不适用（如视觉分类）。只采共置时必须同时看主训练与次级请求的结论，不主张大模型 decode 或生产 SLO。

Books：已有覆盖，`PLATFORM-GPU-SCHEDULER` Ch63 [GPU Sharing 的语义不同](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同) 已解释 MPS/时间复用/应用 batching 分责、静态放置不替代 runtime launch 准入、经验干扰预算不签发时序保证。SpecInF 补一个训练相位的局部证据，不需要另加一段共享通则。

## KiVA v2：具名实质修订

[官方 CS 原榜 Replacement #694](https://web.archive.org/web/20250305042002id_/https://arxiv.org/list/cs/new#item694) 指向 [2407.17773v2](https://arxiv.org/html/2407.17773v2)；本窗事件是 v2，不是 2024 年 [v1](https://arxiv.org/html/2407.17773v1)，也不是更晚的 v3。[DeepMind 目录](https://deepmind.google/research/publications/166018/) 是同家族入口，不另计。对照 v1 §5 与 v2 §4、Fig.4–9 / App.B：v1 已包含 2,900 个 KiVA-adults transformations；v2 新增具名 GPT-o1、无变化对照、正确文字规则干预，并加强单／多图和视觉外推对照。这些不是排版：模型能说出正确变换规则仍可能无法在旋转、反射、数量上迁移到新对象；移除文字问题的效应又因变换类型而异。不能把语言解释正确率当视觉推理成功率，也不能以封闭模型结果归因至未公开训练机制。

证据只覆盖人工生成的五类二维视觉变换和文中人类/模型资料，涉及不同图像呈现和模型预算；不是普遍世界模型能力证明。Books 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 视觉状态与阶段干预](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) 已将阶段输入权限、黄金前缀干预、感知/归纳和端到端结果分开；v2 是可放在本日报的独立实验实例，不给同家族重复评分。

## PASA v1：深入审阅

[§2.1–2.3、Alg.1、Theorem 2.1、§3.3 表 2/附录 D–F](https://arxiv.org/html/2503.01873v1)。减 row max 发生在 QK 写出以后，不能保护先写 FP16 的 GEMM。PASA 先在 K 的 key-block 轴做部分均值移位，使 QK 局部写出的范围较小；各块删掉的行常量不同，合并 block softmax 前必须恢复它们的相对量级，不能以 softmax 对全局行常量不变直接忽略。它多付变换、恢复、运行统计，不改 (S^2) 配对数。

正文 Theorem 2.1 印刷条件写 `lambda != 1`，与同公式分母 `1 - lambda*s` 不符。直接乘全一向量，`(I-lambda*J)*1 = (1-lambda*s)*1`；正交子空间特征值为 1。因此正确可逆性条件是 `lambda*s != 1`，归一后的 Eq.13–14 才是 `beta != 1`。这也是数值边界：接近奇异点时恢复放大误差，且原始 score 中纯振荡/离群项不因移位必然落入 FP16。此处是作者核算的原文差异，不冒称勘误已发。仍保留 mask、不同有效块长、有限精度重标等实测要求。

测试包含随机输入 `B,N,S,D=(1,16,1280,128)`、Qwen2-7B 与 Stable Video Diffusion 的具名中间张量溢出检查及与高精度输出对照；不是任意张量或端到端精度认证。文中 Ascend 910B 的 10–70% 是不同已有精度配置的背景比较，未将它当成 PASA 整模型实测；并发、精度切分以外的系统测量及质量 SLO未证。窄拟案：`MODEL-SELF-ATTENTION` [Ch14 数值与实现边界](../../../../../books/part-02-model/14-self-attention.md#数值与实现边界) 在 row max 后补一小段「归一化稳定不替上游累加/写回稳定」，以块相对偏移守恒及 FP32 fallback 为主；作者数字和印刷条件不抄作实现配方。实际已写入 Ch14 row maximum 条目下，作者已顺读新增和邻接，独立写后复核已通过（[回执](INDEPENDENT.md#已实际写入的-books-后验复核)）。

## PD-VLA v1：深入审阅

[§III-B–D、§IV-A–E、表 II–V](https://arxiv.org/html/2503.02310v1)。因果 greedy token 依赖在固定观测、固定 tie-breaking、同一动作词表下是有向前缀链。Jacobi 同轮各位置读上一轮的候选前缀，用全块 forward 提案；此三角依赖使已正确前缀逐次扩展，在严格前缀限定的推导中固定点对应原 greedy 输出；但本文 §III-C Eq.6 明示 bidirectional Attention/整段条件，不能将三角因果保证套到这个实装。未见精确执行 mask 或逐 token 等价验证，也不保证满足控制 deadline。动作 chunk 要先单独成立；引入 chunk 的运行周期收益不能归给 Jacobi。

CALVIN ABCD→D、Vicuna-7B/LLaVA-VLA、同族方案表 III：执行频率由 1.81→3.60→4.56 Hz，单加 chunk 约 1.99 倍、组合约 2.52 倍、固定 chunk 对照约 1.27 倍；原段落 2.51 倍与表内分母不合。固定 chunk 下 token/s 是 41.44→52.84（约 1.28 倍），不可和控制频率混称。表 V 真实 Z1-Pro 上三类桌面任务各 50 示范、10 episodes，与原 LLaVA-VLA比较是组合干预，不证明长期稳定或其他本体。训练 8 H100 不等于作者披露了所有推理服务硬件、dtype、并发和尾 SLO。

Books：仅报告。Ch26 不写；保留可复核的固定 chunk 消融与因果推导/双向实装的证据差异，不把它作为原 greedy 物理等价实现或控制安全保证。

## Reactive Diffusion Policy v1：深入审阅

[§IV、§V-A–B 表 II–V / 图 10、§VI](https://arxiv.org/html/2503.02881v1)。两阶段训练分开压缩动作轨迹与给定观测生成 latent；慢 diffusion 低频提供动作条件，快 decoder 每次使用新力/触觉信号闭环解码，训练的 latent 时间索引与触觉项不等同。延迟匹配从 prefix 丢弃已过期的预测步；这是对齐采样/执行时间，不是允许回滚已发生动作。比较仅缩短 open-loop chunk/temporal ensemble 与分解快慢两路，特别看接触后的变化和较长 chunk 的回撤代价。

作者在 RTX 4090 工作站、三类接触操作用视觉 Diffusion Policy、视觉加原始触觉/触觉 PCA，与多种快慢策略对照；不同输入传感器不是纯调度消融。表 V / Fig.10 支持快慢层次、相对轨迹和延迟匹配都有影响；仅加传感信号或减少 chunk 不稳定。报告的是任务各自打分及实验频率，不把作者提到的 1–2 Hz / >20 Hz 写成通用控制周期或硬实时 SLO。Books 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 快慢分层的 Contact Feedback Loop](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从视觉-action-chunk-到快慢分层的-contact-feedback-loop) 已明确新传感数据、时间对齐、未提交动作才可修正、低层控制权。

## (How) Do Language Models Track State? v1：深入审阅

[§2.3、§3.3–3.4、§4.2–4.5、§5 / 附录 B](https://arxiv.org/html/2503.02854v1)。S3/S5 的置换组合有易求 parity 与更难的精确乘积。AA 用关联 scan，PAA 先借 parity 减少候选再组合；两个方案都能在训练范围答对，不能用同一正确率声称用了同一程序。线性 probe 可见性和 prefix/suffix activation patching 的恢复分开；同 parity 替换时两机制更接近，对 parity 翻转的 signature 不同。看 patch 人口而非只看 probe。

受控 GPT-2/Pythia 从头与预训练后再训练，最多 12 个数据顺序种子。明确拿 Fig.5 的长度外推反证：PAA 的 parity 正确范围常长于完整状态，AA 两者接近且总体外推更好。Fig.6 改 parity curriculum 可改变归类，不证明自然语言任意状态会如此学习；一部分 run 不清楚或归入 neither，也不是可恢复整模型因果图。Books 已授权整合：`WORLDVIEW-REPRESENTATION` [Ch5 从可读出到机制](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) 已实际补一个置换组合反例：监督相同、ID accuracy 接近，可学不同机制并在长度外推背离，不能从 probe 或 in-distribution 达标推内部算法。作者已顺读局部邻接，独立写后复核已通过（[回执](INDEPENDENT.md#已实际写入的-books-后验复核)）。

## Feynman-Kac Correctors v1：深入审阅

[§2–4，§5.1 图 3 / 表 3](https://arxiv.org/html/2503.02819v1) 仅核连续 score-based 模型数学和图像评价。CFG 源于修改预测方向，组合 score 即使匹配某个时刻的目标也不能凭空满足整个时间边缘的演化方程。作者从给定路径的演化把缺项表示为权重项，定义基于加权模拟的近似；§4 区分不同时刻的粒子权重与仅终点逆权，后者可能方差大。有限粒子、离散步长、score 误差，以及实测为多样性只在部分区间重采样/截断，都不会自动继承理想连续过程的精确性。

§5.1 的 GenEval 子集只有 8 条涉及双物体/两颜色的提示，基线 16 张/提示，原 FKC 单图 batch 64 分别生成 16 次，截断方案用 1024 条候选轨迹。CFG 强度 7.5 vs FKC 5.5，轨迹预算也不同；Fig.3 的视觉例与 CLIP/ImageReward 也非同一目标；报告保留多样性与图像对齐的相反压力，不写算力等价或通用图像质量。Books 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM 与 CFG 前后](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) 已有 CFG 作为采样干预，以及正文后段组合 learned score 可能是错误目标、有限粒子改变权重轨迹但不能修正目标估计误差的明确论点。保留这个精确例子在日报，不迁移论文的非图像应用。

## LLM-Safety Evaluations Lack Robustness v1：深入审阅

[§2 数据样本、§4 生成与裁判、§6 建议](https://arxiv.org/html/2503.02574v1)。只采测量方法。150 条独立同分布题、75 阳性的作者例显示约 0.42–0.58 的区间数量级；不能搬到相关题族、未见威胁分布或真实事件率。正文把 uniform prior 与 Clopper–Pearson 写在一起，两者统计定义不能混用（前者是先验约定，后者是频率学精确区间）。独立输出次数、采样策略、模板/量化和 evaluator 不一致时，多个尝试的汇总概率不可与单次同分母；有限 false-positive judge 会随汇总可见次数使结果偏移。论文用案例支持评价噪声存在，不给任何模型通用安全认证。未记录攻击构造、参数或执行步骤。

Books 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Judge 校准、生成随机性与训练波动](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-校准生成随机性与训练波动分别进入误差账) 已要求分开记录 sampler、judge 干预/真标签、试验层级、有限样本误差与校准迁移。OpenReview 后来版本不用于本次命题，原榜已给精确 v1 日期；若取得在窗前公开的同核正文再局部复核日期。

## CoServe v1：标准审阅

[§4.2–4.5、§5.1–5.3](https://arxiv.org/html/2503.02354v1)。独立专家是不同模型，队列请求消费依赖图，不是 MoE 层。离线按平台 profile 计算/切换，在线按队列新增服务时间和可用模型管理驻留；需维护模型池、CPU/GPU 预算和真实依赖。NUMA RTX3080Ti 和 UMA Apple M2 上测试电路板缺陷多专家工作，Fig.13 的较好配置对 Samba-CoE（另有 executor 数匹配的并行版）为 4.5–12 倍区间的吞吐，混合队列、驻留、内存和 executor 变化，不能认作单一 cache policy 的增益或 LLM serving SLO。保留为局部实验，Books 仅报告。

## ONE RULER v1：标准审阅

[§2–4、Fig.4/6/7、附录 C](https://arxiv.org/html/2503.01996v1)。同族合成任务提供 26 种语言的指令、干扰物及语料，分测检索/聚合和不存在正确 needle 的选择；其中有无 None 选项会改变答题条件，不能只看 max context 宣称可用。以维基条目数分前后 5 语言，Fig.6 在 8K→128K 时差距从 11 增到 34 个百分点，是该定义下的 micro-accuracy，不是受控的预训练资源量因果。少数语言单词表不足以构造同长 128K 输入，英语也非总排名第一，CWE-hard 几乎各模型都失败。按模型、长度、任务、提示语言和答案是否存在分层；仅报告这一评测切片，不扩成现有长窗评估的所有语种规则。

## MultiAgentBench v1：标准审阅

[§3.2–3.3、§4.2–4.3、表 2、附录 A.10–11](https://arxiv.org/html/2503.01935v1)。里程碑完成数及多 Agent 各自贡献可与终态任务分数分开记录，部分由 LLM detector 判别，不是天然正确的事件状态。对星、链、树、图的比较在 Research 场景显示取舍，图结构结果及认知规划的里程碑收益不外推为跨场景最优；Fig.5 token 使用做了相对缩放，不能当等 token/时延预算。表 2 Werewolf 的少数模型人机比较只属于这个评价人口，不给全部环境裁判资格。仅报告覆盖任务的样例与拓扑对照边界。

## AGDebugger v1：标准审阅

[§4–6、§8](https://arxiv.org/html/2503.02068v1)。五个形成性访谈导向消息浏览、注入、历史分支与运行状态 checkpoint，正文 §5.2 明说不是截断 transcript，Web Surfer 示例只恢复 URL/viewport，不能恢复 JavaScript 状态或远端应用状态，更不是补偿已提交的外部副作用。14 人两段式研究分别诊断并用修改/重置 steer 到新分支，支持易用性/错误定位观察，没有证明开放工具无副作用、状态完整或生产恢复可靠。仅报告实现案例，不接管 Agent workflow 的已有回放/提交边界。

## DivPrune v1：标准审阅

[§3.2–3.3 Alg.1，§4 表 1–2](https://arxiv.org/html/2503.02175v1)。用视觉 embedding 间的距离对整个保留子集做 max-min diversity，贪心取距已选集合最远的一项，而非逐 token 用历史注意力排序。有限 PruMerge 匹配剪枝率仍有单项反向，LLaVA 1.5-7B 在 GQA/MMB 与 Full 对照仍下降，说明 coverage proxy 不是当前任务相关性保证。TFLOPs 是解析估计；视频表另列 prefill、端到端延迟及显存，对照须计 pairwise 距离、选择、gather 与实际 token 数，不能把 FLOP 降幅当服务延迟降幅。仅报告该替代选点机制及受限 LLaVA 实例。

## PromptCoT v1：标准审阅

[§2–4 表 2–4](https://arxiv.org/html/2503.02324v1)。把从 seed 抽概念、构造出题理由、生成问题与解题教师分成不同消费阶段；目标是让问题在难度、可解性上不只复述 seed。部分短 CoT 对照采用相同生成题量和同 Qwen2.5-Math-72B 解题教师；复用公开题集的来源/过滤不同。8×A100-80GB 实验的短卷与长卷样本量相差很大，不能混为固定成本的消融。RQ1 的结果中移除拒绝采样影响小于移除困难设计的部分，比 benchmark 数字更能支持这条数据生成分支；以教师解题 token 或正确率代理难度不等独立专家难度，未控制生成／训练／验证总成本及去污染全链。仅报告。

## Union of Experts v1：标准审阅

[精确 PDF §III–IV、Table II–IV / Fig.6](https://arxiv.org/pdf/2503.02495v1)。将完整 MLP/attention 权重按 TP 式矩阵分块重写，完整激活下的等价不能延伸到选择部分 data/expert 后的计算；SMHA 与 UoME 分别改变参与注意力的输入和 MLP 的条件执行。作者比较 CIFAR、WikiText-103/ListOps 等实验，不是公开大规模 checkpoint 的 MoE 路由性能；其中视觉对照还用了 RoPE 等设计，FLOPs 不是端到端归因。Fig.6 在单 A100-80GB 用合成张量 profile forward+backward，短于 1024 时报告比 XMoE 略慢，时间并未变成线性。保持为仅报告的局部结构实验，不采用全域等价或吞吐。

## LADM v1：标准审阅

[§3–5 表 3、附录 E](https://arxiv.org/html/2503.02502v1)。先用长窗 attention calculator 依赖评分，在每个数据域保留高分样本、尽量保持域比例；比较同域组的随机或其它选择再做持续预训练。Llama2-7B 32K 的 LongBench 平均，1B 训练 token 下 37.83 vs 随机 34.67，随机 2B 是 36.52。OpenLlama-3B 的 1B LADM 摘要子类 18.32 仍小于 2B 随机的 19.11，全局分数不替每种长上下文能力。主实验先付 TinyLlama long calculator 的约 5B 训练 token 和打分成本；「1B」仅是目标模型这一阶段，不能表述为总 data/compute 降本。选择 proxy 也不能证明因果依赖；仅报告。

## AKI v1：标准审阅

[§3.2–3.4、§4.1–4.3 表 1–2](https://arxiv.org/html/2503.02597v1)。MMA 让图像 tokens 读到已给定文本，仅在既定输入边界内相互可见；输出仍因果生成。缓存按完整条件输入构建，换文本后原视觉 KV 未必合法，不能把「视觉编码可复用」推成「融合后 KV 可跨 query 复用」。§3/表 1 比较原始顺序、翻转和混合顺序、MMA 的训练阶段；图文双顺序要多付样本计算，MMA 修改的是 mask。§4.3 的 AKI 整体与某些外部模型对照又混合数据（含 OCR）和架构差异，不能把所有平均提升只归给 mask；仅报告，不把单图文主实验外推到任意交错输入。

[v1 §6.2](https://arxiv.org/html/2503.02597v1#S6.SS2) 的直接反例是 image-caption 预训练：若第一层视觉 token 可读到未来 caption token，第二层早期文本 token 即使仍有文本因果 mask，也能从该视觉隐状态间接读到未来文本。检查的是跨层可达性，不只是单层 mask；SFT 中互看限于预先给定且与监督响应分离的条件前缀，不适用于把待预测 caption 当作可见前缀。已采第四批独立意见，仅报告，不写 `MULTIMODAL-REPRESENTATION` Ch23。

## Rewarding Doubt v1：标准审阅

[§3–5 表 1–4](https://arxiv.org/html/2503.02623v1)。把数值信心和答案共同输出，以正误反馈和信心奖励拟合校准；最优报告行为的推导依赖所给信号和策略优化条件，不替真实 verifier、题族分布或模型行动。TriviaQA、QAMPARI 对比零样本 verbalize 与 trained probe，ECE 和 AUROC 对应不同目标；从 TriviaQA 迁移至 CommonsenseQA 的 ECE 为 0.2930，反而高于 verbalize 的 0.2820，虽 AUROC 有提升。MedQA 迁移是特定离线问答指标，不推真实临床决策。分箱样本、答案判定、额外训练及格式约束都需计入。仅报告。

## Multidimensional Reasoning Consistency v1：标准审阅

[§3–5 表 2–3、图 5/§7](https://arxiv.org/html/2503.02670v1)。分别改变示例顺序、题面措辞和语言再聚合答案，测试的是抽样的多样性与质量权衡。主表总计 19 个路径，不能拿它对单采样说变体本身提升；Fig.5 控制路径数和 sampling 参数后，跨语言方案与 English 自一致的相对优势在 Qwen2.5、Llama3.1 上方向不同，且排除 3 个低分语种。等路径数也非等 token 预算，变体正确性和答案等价还须核。只在 GSM8K/MGSM 搭建局部选择依据，不将一致性视为可靠错误概率。仅报告。

## AlignDistil v1：标准审阅

[§3–6 表 1–2](https://arxiv.org/html/2503.02832v1)。在作者的 KL 正则和 token 奖励参数化下，最优策略可表示为对偏好模型与 reference logits 的组合，进而蒸馏整个教师分布；实际进一步训练 reverse DPO 教师，并按 token 调整外推。这些附加项不由等价式自动获得。Qwen2/2.5-1.5B-Instruct 上的对齐比较和 §6 消融支持局部收益；on/off-policy 的排序因模型而异，低 β DPO 也不总改善。额外教师训练与 teacher 前向不能从 convergence steps 中扣掉；偏好裁判结果不保证开放部署对齐或 verifier 权限。仅报告。

## Mask-DPO v1：标准审阅

[§2.2、§3.1–3.3 表 1–3](https://arxiv.org/html/2503.02846v1)。由句级真伪标注映射到 token loss，选择 preferred 的正确句并避免对 rejected 的正确句施加负更新，减少 response-level 信号错配。表 2 同管线开关 mask 比拿另一个 FactTune 数据管线更接近机制消融，但 ANAH-v2 同时用于构建与评价会共享偏差；正文另测 FactScore，Biography 使用后者。作者分别报告正确事实数量与比例，平均五次复测，不能把事实率变化直接解释为任何场景精度或将标注器当真值。仅报告。

## UPFT v1：标准审阅

[§3–4 表 1–2、Fig.4](https://arxiv.org/html/2503.02875v1)。对同题生成一条轨迹，只训练其早期前缀 loss，不用标准答案筛轨迹，也不意味着最终可只输出前缀。比较 RFT/全段 SFT，在数学模型和通用模型上不同；文中选择 `8/32/128` tokens 分别用于不同 backbone，不能把题目标题解作统一 8 token。不同长度减少的训练目标 token 与减少采样条数是两个分母；作者的 75% / 99% 只能理解为其训练和采样设置，不是任意服务 token 成本或完整闭环收益。保持模型约束、任务结构与长度选参，Books 仅报告。

## Self-taught lookahead v1：标准审阅

[§3、§4.1–4.3 表 1–2 / 图 3–5](https://arxiv.org/html/2503.02878v1)。利用候选后继状态改善无人工示范/终局 reward 的值模型，再在计划时消费该估计；仍要有可分支探索的环境和能给有用初始值排序的模型。WebShop 有固定可观测环境表征，数学题实验另算；与 AgentQ 有监督比较不平价，部分 MCTS 只有 mini-test，不能混成全测试同分母。成本来自作者对 OpenAI/Groq 费率估算，开源值模型实在作者自家 GPU 运行；报告另分闭源 token、扩展状态数和成功率，没有测实际全链账单或开放网页事务。仅报告。

## Reward Margins v1：标准审阅

[§3.1–3.2、§5 与 App.B.1](https://arxiv.org/html/2503.01864v1)。选 preference 数据时，reward model 的大差距代表监督信号强，当前 policy 的小隐式差距代表尚有更新空间；alignment potential 减去后者，而不是预设只选最难或最容易。作者在 SimPO 约 24k 的 top-40% 子集对照 uniform、两个单项 proxy；用 DPO 与不同 reward model 做消融，并在自演化数据另作同新增条数对照。GPT-4 与 reward 的一致性不是人工偏好真值，绝对值也不能确认反向标注真的错；理论是 KL 正则 contextual bandit 近似的局部解释，不保证通用训练或总用量最优。只保留局部数据选择实证，不更改 Books。

## AutoHete v1：标准审阅

[§3.2–3.4、§4.1–4.2 Fig.2–3](https://arxiv.org/html/2503.01890v1)。离线联选 activation checkpoint、参数置换和 CPU optimizer，运行时按两个就绪队列重排 D2H / CPU optimizer，使下轮先消费且已就绪的前层优先；CUDA Events 保等待语义，不能由优先级跳过一致性。GPT-like 配置与 ZeRO-Offload/PatrickStar/StrongHold 的系统对比须与优先级消融分开。相比无优先级，单 GPU 平均约 1.16 倍，2B/4B 已有重叠时收益很小；4 GPU 另报 1.21 倍。未证明收敛、故障恢复或部署稳定，不外推到其他硬件和负载。只作局部实证，不写 Ch36。

## Attend or Perish v1：标准审阅

[§3–5 表 2–3 / App.A–B](https://arxiv.org/html/2503.01909v1)。合成算法任务标定每个目标 token 的参考输入依赖，比较 scratch／预训练初始化和 ID/OOD 结果，同步读取 reference-token attention。String Reversal 等错误常伴相关 token 得分下降，但 FFML 中稳定甚至升高。因而 reference attention 是诊断变量，不能单靠 Welch 差异或观测相关把所有错误归为少关注；诊断还依赖已知任务解法、attention 聚合方式和清楚的 OOD 切分。仅作评估案例。

## WMNav v1：标准审阅

[§III-B–E、§IV 表 I–III](https://arxiv.org/html/2503.02247v1)。PredictVLM 消费已采集的六方向 RGB-D 全景，推测的是画面指向但尚未证实目标存在的区域，不是凭空给完全未观察方向估值。深度/位姿投影和 min 合并是地图维护，不是 learned transition，分数也不是 calibrated belief。Gemini 与 HM3D/MP3D 的模拟对象导航，表 II 固定 CVM 与子任务分解，对照 e→f 加两阶段提案，SR 70.1→72.2、SPL 34.7→33.3；保留二者反向。不能证明实机避障、目标存在已验真或换传感器泛化；仍须计投影、多个 VLM 调用和状态更新。Books 仅报告导航证据。

## MPO v1：标准审阅

[§3.1–3.3、§4–5 表 3](https://arxiv.org/html/2503.02682v1)。meta planner 为同类任务提出高层约束，再把执行反馈用于候选指引的比较和离线优化；部署 agent 消费可替换的指引，并非为动作模型逐次重训。ScienceWorld/ALFWorld 的 held-out 表 3 对比无优化与其他训练方法，支持该任务下的差异；meta-plan 生成、环境试探、评估质量和额外指导提示都付费，不能把 benchmark 进步视为开放域有效规划或可靠执行。仅报告。

## MuCR v3：重要修订

[v3 §5 Tables 2–4](https://arxiv.org/html/2408.08105v3) 对比 [v2 Table 3](https://arxiv.org/html/2408.08105v2)：拼图/分图对照 v2 已有，不计 v3 新增。v3 的差分是文字提示/跨模态设置、dense captions 干预和微调反侧；例如 v3 Table 3 的 VcCoT 解释分 83.00 低于 MMCoT 86.50，Table 4 直接用正确选项微调也非逐模型逐指标改善。caption 给了额外信息，不能将跨模态差额唯一分给某个内部模块，也不把合成语义选择当真实因果。已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 视觉状态与阶段干预](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) 要求分别保存信息权限、reference 的生成方与分条件结果；本日报留 v3 的确切切片。

## On Memorization v2：重要修订

[v2 §2–4、Fig.2、App. 的 self-consistency Table 3](https://arxiv.org/html/2410.23123v2) 对比 [v1](https://arxiv.org/html/2410.23123v1)。配对逻辑题的局部一致性指标在 v1 已有，不作为 v2 新机制。v2 扩大 off-the-shelf 从 11 至 17 个，保留 puzzle size 下降曲线、o1 参考及多采样在简单/K&K 困难实例上的反向结果。o1 test-time compute 与主 zero-shot direct 条件并非匹配，不能拿多采样不足解释所有挑战；局部扰动失败也不是预训练成员资格证明。已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 训练污染、行为记忆与运行时泄漏](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) 已区分可控干预、输出代理与直接来源，新增比较是局部实证。

## Randomly Sampled Language Reasoning v4：重要修订

[v4 §3–4、App.C Fig.5](https://arxiv.org/html/2501.02825v4) 对比 [v3](https://arxiv.org/html/2501.02825v3)。三状态 DFA 的序列完成/带中间输出 transducer 与 n-gram/穷举对照已经存在；v4 新增按最先能达到 28/30 的 n-gram 基线分难度桶。LLM 随桶更难而退步说明总分可能被局部规则可解题支撑，不能把这一结果当学到或未学到某套完整 automaton 的干预证据。分桶阈值、选取各模型最好的 prompt，和仅纳入有至少 100 个 DFA 的模型均限制归因；无法完全确定的 transducer 题上穷举也不是 100%。仅报告这个受控的诊断对照，不迁移成普遍语言推断。

## VOILA v2：具名数字纠错

核 [v1](https://arxiv.org/html/2503.00043v1) 与 [v2 §5/Table 2 和结论](https://arxiv.org/html/2503.00043v2)。精确结构化正文的唯一实质文本变化在结论：原写 MolmoE 及 51%/35%，修订将榜首模型按两子任务分开，统一到 v2 实验正文的约 58%/40%。正文表与实验管线未见变化，不能称采到新的 benchmark 实验。不把差值离开其设置另作普遍人机差距；书只留现有分阶段评价，不为结论数字改动新增机制。仅报告。

## Nonasymptotic Generalization Theory v1：标准审阅

[v1 §V.0.1–V.0.3、Thms. VIII.1 / IX.2 / X.1–X.3](https://arxiv.org/html/2503.02129v1)。固定层数、目标属于范数有界的多层函数类、独立有界支撑输入及独立高斯噪声下，分析特定正则化网络估计器的平方预测误差。分开随宽度下降的逼近上界和估计上界；后者可以取宽度相关的度量熵界与宽度无关的另一条界的较小值（常数仍依赖深度、维数等）。这能改变选哪条界做分析，不意味着真实风险一定上升或出现峰值。ReLU 的 minimax 下界另假设均匀球内设计与单位高斯噪声，只支持特定函数类的样本量级比较，不给每个宽度的下界，不外推到实际大模型、SGD 轨迹或下游任务。`WORLDVIEW-WHY-MODELS-LEARN` Ch4 仅报告，不改章。

## World Models for Anomaly Detection v1：标准审阅

[v1 §III–V，Figs. 3–5](https://arxiv.org/html/2503.02552v1)。部署时同已有世界模型比较预测和实测观测及奖励，不另外从残差学习新控制策略。Fig.3 局部执行变化在对应状态量更明显；§V-A 明说有些影响在整体平均中难以和噪声区分。Fig.5 受控实机的观测底噪比模拟高，短暂扰动可见，两者奖励误差的变化却一升一降；奖励定义和与目标的相对位置会改变结果。对照支持总体和分量/分组分账，不支持固定通用阈值、预警可靠度、故障归因或安全放行；没有从开放部署场景证明检测泛化。`MULTIMODAL-WORLD-MODELS` Ch25 仅报告，不改章。

## DSearch v1：标准审阅

只核 [v1 §6.1–6.2 Table 1 的图像块、App.B.1.1 与墙钟边界](https://arxiv.org/html/2503.02039v1)。Stable Diffusion 的图像对照在同名义去噪调用预算下比较 Best-N、已有采样基线和本法；HPS 项 DSearch 为 0.3133、Best-N 为 0.2907、DPS 为 0.2971，但 BRISQUE（越低越好）分别为 16.5、12.1、14.1，多样性也不全面占优。DSearch-R 在压缩目标进一步抬高目标分数时质量和多样性明显退化。这是在有限图像评价代理下比较选择效果，不像 FKC 那样针对某个目标边缘分布的修正；名义调用数相同不能排除评分器、缓存及调度的墙钟代价。`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 仅报告图像实证，不采非图像应用或更改章。

## ReSo v1：标准审阅

[v1 Fig.2、§3.1–3.4、§5 Table 1/Fig.5](https://arxiv.org/html/2503.02390v1)。分开任务 DAG 生成和在既定 DAG 上选子任务 agent。训练时协作奖励更新角色/能力 profile；§3.4 测试直接按这些 profile 选代理，不再调用训练裁判，也不在测试时更新模型权重。这不同于换整个 meta plan。Fig.5(c) 在 SciBench-MAS 对照中规则裁判效果最好，作者观察到通用 PRM 对同系 Qwen2.5-Max 的分数偏高，可能把偏差传到部署选择。Math-MAS 的组合推理结果是 Table 1 的另一人口，不用来支持该裁判反侧。任务分解质量、代理池、数据合成和训练裁判仍需计价，不外推到开放任务路由。仅报告。

## Epic50k v1：标准审阅

[v1 §3–4，Tables 1–3](https://arxiv.org/html/2503.02382v1)。用给定前缀的续答成功率相对无前缀基线衡量过程贡献，并按题目难度调首次搜索位置与 rollout 数。能修正错步的续答仍会混淆逻辑真值，局部推理也不保证前缀成功代理单调。Table 2 表注把同组比较写作 800 个错误步骤，§4.5 正文写 800 条不正确解答；保留口径差异，不当作 800 道独立题。普通→自适应二分生成 token 42.52M→27.30M，所检查位置只从 2620 降至 2539；§4.5 说明题解平均约 10 步，普通二分已只需很少检查。token 降幅混合采样量和起点变化，不能单归一项。Table 1 固定 Bo128/温度 0.8 时，Gemma2-9B 在 Epic50k / PRM800k 为 0.618 / 0.622，Table 3 出域也非逐项取胜。须计续答模型、标注采样和 PRM 训练成本。仅报告。

## DeLTa v1：标准审阅

[v1 PDF §3–5、Table 1、Appendices D–E](https://arxiv.org/pdf/2503.02343v1)。原模型末层选出可选 token 集，方法用一段较高层的 logit 线性趋势预测虚拟更高层分数，在同集合内重排，既未实际执行额外 Transformer 层，也不是 DoLa 两层分数做差。Table 1 同 filter-only 时，Qwen2.5-7B 的 TriviaQA 44.1、NQ 13.0、GSM8K 81.6 均持平；Llama3.1-8B GSM8K 47.8→50.1。Fig.2 在线性分析中限末层 top-50，拟合度高不证明外推或事实普适；须计读/投影多个层的存算、候选筛选与调参。不采等成本或线上质量保证。仅报告。
