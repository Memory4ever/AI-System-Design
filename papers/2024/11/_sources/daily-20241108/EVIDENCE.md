# 2024-11-08 Daily：v1 标准审阅

以下链接均为精确 arXiv v1；窗口日期与较早公开材料见 [DISCOVERY](./DISCOVERY.md)。标为“已公开在先”的材料保留初步方法证据，仅作去重与后续定点恢复，不是本窗候选或 Books 决定。未运行论文代码、重现作者结果或直接测量线上 SLO。省略未用于采用的峰值数字；物理性能的部署输入与 SLO 未披露时不做假设。日报的 Books 栏只针对经核的最小命题。

### [LASER: Attention with Exponential Transformation](https://arxiv.org/html/2411.03493v1)

[§3.2–3.3](https://arxiv.org/html/2411.03493v1#S3.SS2) 把 value 的线性加权改为逐维在指数域混合再取 log；两输入标量的 Jacobian 展开表明，小注意力权重下梯度衰减还取决于 value 差值，新比值项并不在所有符号/差值下无条件放大。实现要稳定算 log-weighted-sum-exp。[§4.1 Table 1](https://arxiv.org/html/2411.03493v1#S4.SS1) 在 C4/PAX 预训练的若干至 2.2B 配置中对照相同主架构下标准 Attention 的测试 loss，不可从少数 test recipe 推到其他模型、全梯度统一变大或长期稳定收敛。`MODEL-SELF-ATTENTION` 的通用加权读取解释不被此受限实验替代；只留具体变体及其梯度验证条件。

### [Dynamic LLM Slicing](https://arxiv.org/html/2411.03513v1)

[§3–5、Fig. 2/Table 1](https://arxiv.org/html/2411.03513v1#S3)：用层输入输出的余弦当残差变换强度代理，在用户选定的层平均裁剪率下重分配给各层，令固定底座比例等于平均比例时退化到 SliceGPT 均匀裁剪。同参数平均裁剪率下对 Llama3-8B/Mistral-7B 做 Wikitext-2 及分类任务；用 Wikitext-2 PPL 决定底座比例后仍在该域报 PPL，不是独立选择验证。它支持先试非均匀配额，不证明代理是层功能因果贡献、结构化稀疏的真实硬件加速或同样可扩展性。`INFER-TENSORRT-LLM` 的部署选择仍按质量、真实布局和计算核验；作者局部配额方案只留报告。

### [TATAA](https://arxiv.org/html/2411.03697v1)

[§4.2、4.6、6.1–6.2](https://arxiv.org/html/2411.03697v1#S4.SS2)：同一 PE 阵列可拼为 INT8 矩阵 systolic 路径，或按列拆为 BF16 SIMD 包含非线性函数近似；转换单元和片上布局/activation 量化是切换的必要代价。225MHz Alveo U280 实机及 Table 4 的 PyTorch 假量化质量是不同证据；大语言模型只用于部分非线性函数测试，未在该硬件运行整个模型。留 FPGA 的实现方式，不把它当通用 FPGA 对 GPU 性价比，或 `INFER-TENSORRT-LLM` 已有低精矩阵和高精/形状不统一算子调度的替代基础。

### [Memoization-Aware Hyperparameter Tuning](https://arxiv.org/html/2411.03731v1)

[§3.1、4.1–4.2、§5](https://arxiv.org/html/2411.03731v1#S3.SS1)：缓存超参相同的流水线前缀，只预测/支付剩余 stage 的边际成本，加小额读取/稳定项；候选生成仍保留空前缀，避免完全锁在已有 cache。不是只给通用 BO 改名：T5-small 和 770M T5-large 的有限多阶段实验按墙钟预算对照近期 cost-aware BO，只有最终指标而非每个阶段都有可比较 objective。几次重复的 RAG 无关 T5 方案不证明并行调参、持久存储/失效或不同前缀版本可无条件共享；不同搜索过程亦受初始化和预算影响。训练工作流可参考当作成本模型实例，不替换 `TRAIN-PRETRAINING` 的质量/训练预算，更不作统一的 cache 可复用协议。

### [Adaptive Consensus Gradients Aggregation](https://arxiv.org/html/2411.03742v1)

[§3.1–3.5](https://arxiv.org/html/2411.03742v1#S3) 在同步 worker 梯度张成子空间内以局部目标估计形成非均匀权重，再按排序平滑并归一；权重和为一不自动使依赖样本梯度的选择无偏。§4.5/§5.4 的 BERT-Large 局部实验是有效反侧：低梯度方差使实际接近均匀平均，最多 32 workers，裁剪也会改变结果；到某一 loss 的时间和最终 loss 不是同一指标。保留依子空间方向多样性的系统边界，未验证大模型或异步/非 IID 训练，不要求 `TRAIN-DISTRIBUTED-TRAINING` 改默认 AllReduce 语义。

### 已公开在先：[Number Cookbook](https://arxiv.org/html/2411.03766v1)

[§2–3、§4 Tables 5–6](https://arxiv.org/html/2411.03766v1#S3)：把数字表示×任务类型做成受控切片，区分从头训练时字符/位分隔、位置与格式归纳偏置，和既有 Llama 权重的小规模微调。后者普通 SFT 改善部分题，却不能直接搬用为从头训练选择的技巧；规则跟随 CoT 以明显更长生成与上下文换准确性，2k token 的受限协议连更长的分数加法都未覆盖。不把数字测试推广到一般数学能力，也不据此替换通用 tokenizer；把它作为 `MODEL-TOKENIZER` 的表示必须在实际模型/语域验证的负例。

### [StepAgent](https://arxiv.org/html/2411.03817v1)

[§4.1–4.2、§7.2 Table 3](https://arxiv.org/html/2411.03817v1#S4)：在专家已能到达的状态采样 learner action，构造逐步对齐的过程奖励；不等同于对所有自由 rollout 的动作作全局价值标注。相同 Llama3-8B、逆 RL 的 reward 消融中，WebShop 作者分数去掉过程奖励由 68.0 降至 67.2（最终奖励也提供补充而非可删）。保留该同配置小反差，专家轨迹成本/覆盖与未知动作的价值仍未受对照充分隔离；不把专家分布的局部逼近变成通用任务成功与安全保证。`AGENT-PLANNING` 不因其固定环境结果改变使用专家、环境反馈和约束的责任划分。

### [MM-Detect](https://arxiv.org/html/2411.03823v1)

[§3、§5–6](https://arxiv.org/html/2411.03823v1#S3)：选择题顺序互换与描述中遮蔽位置的猜测，作为模型敏感性的代理；在同类 LLaVA-1.5-7B 有无故意混入样本对照，证明所用协议在该人工暴露下可感知变化。原有模型的去图猜对可能由文字信息或题型先验解释；训练语料重叠核对是另一个证据，不把黑箱响应反推唯一污染阶段、训练集成员比例。`PLATFORM-EVALUATION-SYSTEM` 已将图像输入必要性干预与数据 lineage 的实际核验分责；所用人工污染协议留作实例。

### 已公开在先：[MambaPEFT](https://arxiv.org/html/2411.03855v1)

[§3.3、4.2、4.4–4.5](https://arxiv.org/html/2411.03855v1#S3.SS3)：Mamba 可只训练 A/D、短卷积等原生参数，或增添可训练 scan 状态维度，不等同于把 LoRA 插入所有线性投影。VTAB 的 Vim/ViT 比较是视觉主证据；文本用同语料预训练的 vanilla Mamba/Pythia 和八个 commonsense 子任务，额外 scan 有效但数据预算/基座不只变一个因素；未测大规模扩展，附加状态参与执行，也不能只按可训练参数数目比较实际内存。`TRAIN-LORA` 已有基座 SSM 状态/转移与外接支路的区别，小模型选型经验仅报告。

### 已公开在先：[kNN Attention Demystified](https://arxiv.org/html/2411.04013v1)

[§2.1–2.3、Theorem 4、§3](https://arxiv.org/html/2411.04013v1#S2)：把 dense attention 看作 softmax 下读值的期望；有 top-k 内积候选时仍从剩余位置采样/重加权，不是截断后只在邻居内归一化。正向估计与梯度近似分别有假设，构建索引、找到足够精确的候选、尾部采样和硬件向量化是另外的时间/存储成本；渐近上界及作者试验不证明任意 causal 长上下文、native flash kernel 或端到端训练更快。`MODEL-LONG-CONTEXT` 已讨论不同全局近似与稀疏读取，保留这条可估计尾部的理论实例，不替实际实现与任务验收。

### [How Transformers Solve Propositional Logic Problems](https://arxiv.org/html/2411.04105v1)

[§3.2、4.2–4.3](https://arxiv.org/html/2411.04105v1#S3.SS2)：固定合成逻辑模板时，小型三层 attention-only 模型按 query 所问类型发不同路由信号；Mistral-7B 在配对 prompt 互换指定头激活时，可把局部路径分解成查询→规则→事实→预测。LM 激活替换后的 logit 差是该 prompt、位置与计算图的中介度量，不唯一识别通用算法；受限有限长度与模板不能推广到开放逻辑或一般 CoT。`WORLDVIEW-REPRESENTATION` 已承载探针与真实输出任务分开验的原则，具体头位置仅作为实例。

### 已公开在先：[ET-SEED](https://arxiv.org/html/2411.03990v1)

[§3.1、3.3–3.4、4.1–4.2](https://arxiv.org/html/2411.03990v1#S3.SS1)：在声明 SE(3) 作用、起点及核组合条件时，轨迹输出的等变性不要求每个去噪步骤都运行昂贵的等变网络；此实现先用不变条件去噪、末步恢复物理动作坐标的等变映射。模拟六类任务与真实四任务（Franka、每任务 20 个示范与 10 个未见位姿单次试验、用 SAM2 分割和深度点云）是封闭人口，不保证视觉分割失败、关节障碍、任意姿态、非刚体物理或任务安全边界。`MULTIMODAL-EMBODIED-VLA` 已区分不变语义条件与输出动作等变责任；这一轨迹采样构造在报告保留其核条件，不因有限实验认证任何控制器。

### 已公开在先：[Local vs distributed representations](https://arxiv.org/html/2411.03993v1)

[§3.1–3.2、§4–5](https://arxiv.org/html/2411.03993v1#S3)：同一视觉模型内用单位轴与稀疏分布字典方向各自找强激活自然图，再让人完成三种有对照的知觉判断；另做 feature importance 干预，不把可读性当因果责任。作者从 560 人池得三试验合格人数 138、133、122，用参与者/单位随机效应分析，深层差别更强。自然图选取、特征基底和视觉模型限制外推；不证明 LLM 中每个字典特征单义，亦不证明分布基对任何解释问题最优。`WORLDVIEW-REPRESENTATION` 已区分分布式表示、单元可读与行为依赖，这里保留人类读出对照实例。

### 已公开在先：[RaVL](https://arxiv.org/html/2411.04097v1)

[§3.1–3.3、4.1–4.3](https://arxiv.org/html/2411.04097v1#S3)：先按局部区域聚类并定位与错分关系最强的簇，再用区域相关的对比目标重训。以人工注入、标签已知的 MNIST/FashionMNIST/COCO 关联作对照，且定位时有真实候选框；真实世界子例为定性，簇和伪标签不直接证明因果或可部署公平，proposal 与额外重训花费不能省略。`MULTIMODAL-REPRESENTATION` 的局部支持/读出验收不因人工注入人口自动通过，保留为定位与抑制分阶段的受限实例。
