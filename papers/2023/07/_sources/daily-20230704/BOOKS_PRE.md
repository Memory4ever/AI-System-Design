# 2023-07-04 Daily：Books 写前提案

只读实际 Books 与 ROADMAP。下文是定位和候选文字，不是授权、独立 PRE 或已整合；不写 Books、索引或 Learning State。原始处置见[日报 §4](../../04/README.md#4-证据与知识整合)及[在途候选确版证据](EVIDENCE.md)。建议先独核已收部分回执的 SPAE，再核 Ch26 两处；其余三处为独立提案，不捆绑批准。

## 可交独立复核的增量

### Ch26：动作模式身份与训练替代动作

`MULTIMODAL-EMBODIED-VLA` [Action representation／Action chunk](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk)。拟放在解释预测长度 H 与实际执行 E 的段落后、宏动作词表例子前。前段说明同一种控制接口的提交长度；后段讲同一接口的可变长词表。这个位置缺的是**当前被选择的是位姿接口还是稠密动作接口，以及未选接口还要不要监督**，不是新讲固定或可变 chunk。

拟文：跨过较自由的移动段时，可以预测稀疏目标位姿，让低层控制器闭环追踪；到接触等瓶颈再切成逐步动作，把跟随示教中的局部反应留给策略。[HYDRA 的有限对照](https://arxiv.org/html/2306.17237v1#S4)只在稀疏段根据同一 waypoint 控制器重标每个原示教状态的稠密动作，用于训练切错模式时仍可能被调用的分支；不把重标后的动作当作已经走过的新轨迹，也不在密集段照做。原版 §5 图 3 取三 seed 的最佳 checkpoint，附录 D 分开检验纯重标与在线 waypoint；实验未验证跨本体、无专家标签或安全。必须保输入观察、模式标签、两种动作的单位和最后提交者，计示教、重标、推理与控制成本；切换不可信则重新观察，保短单步动作和已验低层控制器。

### Ch26：把更多空间查询留给局部，不增加观测权限

`MULTIMODAL-EMBODIED-VLA` [几何先验如何进入表示、监督与动作读口](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)。拟放在前两段冻结特征融合和代价边界后、外部 mask 旁路前。已有文字区分几何特征、实际坐标和 controller；新段只填**观测后的动作查询预算可随空间位置变化**，不复制 Ch23 的编码器原理或 HYDRA 的时间模式。

拟文：把有标定的 RGB-D 特征提升到三维后，不必在全工作区保存同样细的动作网格。可先给较稀的候选位置评分，再围绕取中的区域提出更细查询，由相对空间位置从传感特征读取证据。[Act3D 的受限对照](https://arxiv.org/html/2306.17817v1#S4)在五任务上减少层级或推理候选数均会退步；这些对照说明空间查询规模是一根预算轴，不说明更密的点会补回遮挡、标定噪声或粗阶段漏掉的区域。感知的真实精度、提案点数与控制验收三项要分别记；新增查询、编码与规划均付费。粗选和标定不足时，回到更宽候选/补视角或保原验证过的控制路径，不从精密 keypose 预测直接提交真实运动。

### Ch23：共享索引不是词义对齐，词义也不是像素细节

`MULTIMODAL-REPRESENTATION` [共享离散编码协议](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议)。拟接在码本、stride、残差层数一段之后、原有 codebook governance 一段之前。现有正文已经解释视觉/文本可共享序列但不必共享词义；增量是**故意钉住已有语言词表时，语义消费与重建可按层分别验收**，不是新增一个多模态章节。

拟文：若要让不被重新训练的语言模型消费视觉符号，可以绑定其词表子集，并在训练 codec 时冻结对应词向量，再用显式语义损失鼓励粗层选择能表达概念的词。词向量冻结和下游消费者冻结是两份不同的合同；重建时逐位置平均已经出现的粗、细层词向量，不把普通残差量化的累计相加搬过来。[SPAE v1](https://arxiv.org/html/2306.17842v1#S3)表 4 同为 256 token，VQGAN、只冻码本、再加语义引导的重建 FID 为 5.48、7.44、5.17；表 3 的 597 token 好于 341 token 不是同预算比较。分验词义可读性、下游理解及实际生成，不以 codec 重建指标替 LLM 生成证据；冻结消费者未免 codec 训练、上下文和解码成本。细节保真或语义任务没有净收益时，保原视觉码本及显式投影，不把共享词表当多模态等价。

主协调已对读 §§3.1、4.4 表 4 和 Ch23 本节，认可上述有界源证据与章节方向；当前待独立 PRE，未签写入。对读已存在的[首层语义身份需要额外监督](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#首层语义身份需要额外监督)：该处以固定整数索引、码向量仍可训练且各级残差直接求和的音频路径为例。这里只在前部“共享离散编码”加词向量冻结＋取平均的不同接口，不重写后部已经讲清的语义监督原则。

### Ch20：第二路模型算量的替代选项

`MODEL-SAMPLING` [条件分布的对比、组合与门控](../../../../../books/part-02-model/20-sampling.md#条件分布的对比组合与门控)。拟放在首段“两条条件路径须各自维护状态”之后、同一前向读取早/晚层的 DoLa 示例之前。现有正文已含两路状态、logit 差、额外前向与质量回归；只补**额外算量也可交给更大的单路模型**的对照，不再推一遍 CFG。

拟文：如果约束是每输出 token 的算量，还要拿“双条件读取同一较小 checkpoint”同“较大 checkpoint 单路解码”比较，而不只与同模型不开引导相较。[语言模型 CFG v1 §4／附录 C.2](https://arxiv.org/html/2306.17806v1#A3.SS2)按估算 FLOP/token 拟合零样本任务，显著的切片两侧各有胜项，其余不显著未达到等效检验。选型还须在同输入/输出长度、batch、缓存与硬件配置下分验时延、峰值和任务质量；模型读口或者总预算不合时，保原单路与固定提示，不以参数更少或估算 FLOP 相同保证等质量或更快。

### Ch17：改变初始化的 attention 结构与停止界

`MODEL-TRANSFORMER-LAYER` [尺度、几何与训练路径的条件控制](../../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制)。横向现有三段：一段解释独立随机 heads 的均值／共享波动，一段限定其球面状态；随后是固定 Attention 映射加随机 MLP 的另一分支。拟把下段接在二者之间（Homogenized Transformers 所在段后、以“MLP也会产生共享扰动”开始的段前）。只补**直接改 softmax 前后结构时的局部停止极限**，不把两份 SDE 或头、支路的条件混合。

拟文：与分析原 attention 在不同联合尺度下留下什么波动相比，还可以先改初始化处的 attention：在 softmax 后去掉均匀混合并加回恒等，同时令温度随宽度和 key 维度配比，约束残差与跳连的方差尺度。[Shaped Transformer v1 §§4.2–4.4](https://arxiv.org/html/2306.17759v1#S4.SS3)的比例宽深极限给出协方差在越过有界阈值前的局部 SDE 收敛；加入 MLP 的推论另需 shaped ReLU。原文在很大初值与较大残差权重时仍见有限网络数值不稳。用它比较初始化处 token 对齐和协方差，不替代真实训练、Norm 与梯度验收；实际形状或输入尺度不符时保成熟 Pre-Norm 和已有缩放配方，并以有限网络监控核实。

### Ch29：按有向任务覆盖验收多语 SFT

`TRAIN-SFT` [多语校准、标签分歧与解释监督](../../../../../books/part-04-training-system/29-sft.md#多语校准标签分歧与解释监督)。拟接在同段开头的多语校准与 label smoothing 两段之后，放在以“跨语辅助监督也可以来自模型的预测损失”开头的段落之前。现有后文[Trainable Layer 选择要区分 Necessity 与 Plasticity](../../../../../books/part-04-training-system/29-sft.md#trainable-layer-选择要区分-necessity-与-plasticity)讨论参数层位的语言任务方向；此处补**训练覆盖的有向边和输出资格**，复用后文各层读／写结论，不再讨论选层。

拟文：若模型对 A→B 学过翻译，仅看 A、B 都在微调语料中会把 B→A 也误标为已监督。保存有向训练对与目标语言，再用同向、仅反向、两语言均见但该方向未见和语种未见分别回归。[mFTI v2 §4／表 3–5](https://arxiv.org/html/2305.15083v2#S4)的受限对照中，仅反向一组的微调配置低于 8-shot ICL；补单语指令后部分错误减少，但增加了训练数据。把错目标语言、复制和重复与 BLEU 一同报全样本；对过滤后人口只作诊断。独立估数据/训练和测试示例费用，若方向支持不足则保原 prompt 基线、补定向监督或收窄声明，不能凭总体多语均分批准反向翻译。

## owner 更正及暂不写入

- PRO 的后缀共同归一就近比对 `TRAIN-DPO` [Ch34](../../../../../books/part-04-training-system/34-dpo.md)，不把直接 LM 分数和额外 SFT 塞进有 reference 的 DPO 推导。样本和评价版本仅留日报；主协调已独核。PRP 留日报；tokenization 在 `MODEL-TOKENIZER` [Ch11](../../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事)已有覆盖。
- Ternary 优先读 `INFER-TENSORRT-LLM` [Ch49：训练、恢复与导出必须保留同一数值身份](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#训练恢复与导出必须保留同一数值身份)，而非 Ch28 optimizer state；已有 PTQ/QAT、执行身份、训练参数化及离线选择的因果边界。该实验同时改 A32→A4 与训练方式，现阶段不足以添阈值选择规则。Aquila 则是制品解释和回读资格，不是同一份量化证据。
- Optimizer Reset 不属于 Ch35 的同一步精确恢复，也不是 Ch32 PPO 实现；现有树最近的是 `TRAIN-PRETRAINING` [Ch28：Optimizer State 的量化误差会沿时间累积](../../../../../books/part-04-training-system/28-pretraining.md#optimizer-state-的量化误差会沿时间累积)的跨步状态责任，但该节的失效来自数值格式，不宜用 Atari 硬目标刷新证明预训练阶段该清空 moment。目前建议只保日报；有同 checkpoint、同数据/目标变化及同预算的后训练对照后才重看。
- Diff-Foley 比较作者评估器上的对齐/音质，归 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的音频时钟与提交](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层)。已有音频路径、实际时序和输出分账；无跨评估器同步／同成本证据，不改该段或 Ch20。Statler 的文本写口属 `AGENT-MEMORY` [Ch77](../../../../../books/part-07-agent/77-memory.md#memory-ir-把事实来源与用途分开)的派生状态；既有段落已分可信证据与模型自写状态，作者的执行成功假设只适合保日报。
- Citation rerank 与 LATIN-Prompt 只是 `AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md#rag-benchmark-的-corpus-本身也是实验状态)既有评价链的受限案例；前者有已知引用，后者的 OCR 是输入而非读图机制。X-RiSAWOZ 和 Grounded Rationales 的指标边界先归 `PLATFORM-EVALUATION-SYSTEM` Ch66，不以指标改变宣布 Agent 运行机制。Clock/Pizza 对应 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从内部读数到机制证据)的机制验证，受控小任务不要求再写推导。
- Accuracy Boosters 的版本证据上可定位 `TRAIN-PRETRAINING` [Ch28](../../../../../books/part-04-training-system/28-pretraining.md#低精度-block-scale-必须在-forwardbackward-视图间保持身份)，该处已把 block scale、训练正确性及真实硬件分账，v3 换测试集和解析密度估算不填任何实机结论。Aquila 对读 `MODEL-TOKENIZER` [Ch11](../../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口)的版本绑定与实际分词回归，制品只证脚本/config 差额，不能证行为兼容，不添章节例子。
- ReMaX 对读 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#训练辅助与部署裁撤必须分账)。当前已有部署裁撤与全部训练费用的原则，分割专有 mask/identity 没有通用读取或成本实证，暂不增例。Patch Mixing 对读 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)：作者的输入数据／训练干预很适合作反例，但热图不能做机制干预，不添加机制推导。
- 其余只保受限报告证据：`MULTIMODAL-WORLD-MODELS` Ch25（CASTLE）、`TRAIN-PRETRAINING` Ch28（HPC 续训/SSAM）、`TRAIN-DISTRIBUTED-TRAINING` Ch36（FedBone 资源转移）、`TRAIN-SFT` Ch29（SDDR）、`AGENT-PROMPT` Ch74（Meta-Reasoning）、`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24（Magic123）。这是路由，不把未逐段对读的段落称为已有覆盖。

复核时逐案读取确版支持／反例、目标段及直接前后文；如协调方授权写入，由实际写入者重读保存结果，再由非作者独立核新增段、邻接和章末来源说明。此页没有预签写前、写后或整日结论。
