# Ch23–41｜从观测、监督到可交付参数

这 19 章最值得先补的是四处能改变设计结论的计算：**Ch28** 同一梯度为何导向不同更新，**Ch31** 哪些回答之间根本没有比较依据，**Ch36** 消息多大才值得多走几轮，**Ch39** 省下的常驻状态换来了多少通信。无需重写已有的 DDPM、LoRA、GAE、DPO 和 TP 推导。

## 怎么读、怎么验

按 [ROADMAP](../../../ROADMAP.md) 的现有 owner，逐章抽读主论证、例子、交接和 Review notes，对拟补点再查整章同义表述与邻章。L 为本次工作树行号，后续按节名或例子定位。不是逐行校勘、全量书目审计或运行复现。下文选 16 篇有 2023 年前版本的工作，另核一组 PipeDream 版本；“已引”指指定章节已列该工作，“新增导读”只指拟在该处引入原始工作。注明查阅原文局部或摘要；练习数字与反例为教学构造，不是论文实测。

1. **先复算一次更新。** Ch27 → 29 → 28 → 30 → 35：沿用两条长度不同的回答，画出哪些位置有监督、哪个分母归一、哪些参数和矩发生变化。交付一张能预测恢复后下一步差异的状态表。
2. **再改变反馈。** Ch31 → 32，分别转 Ch33 或 34：同一问题改用比较对、在线终局奖励或离线偏好。列出必须保存的样本、旧策略概率、参考策略和评分来源；指出哪些不能从另一种记录反推。
3. **最后切到多卡。** Ch36 → 37/38/39 → 40/41 → [Ch42](../../../books/part-05-inference-system/42-what-happens-during-inference.md)：冻结目标、样本与精度，先复算一次数学更新，再分开画每卡驻留量、发送量、等待和导出后的执行身份。
4. **换一个输入域反查。** [Ch22](../../../books/part-02-model/22-long-context.md) → 23 → 24 → 25 → 26 → 27：沿用杯子被遮挡的例子，标出原始观测、生成补帧、反事实分支与实际反馈，说明哪一项可以当监督。这里是依赖关系，不是每个控制器都要经过生成模型。

## Part III｜从看见到执行

### Ch23 [多模态表示与融合](../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)

**补出处**　L46「同样是 256 个 token」区分形状与语义；L2640「对齐」已有单向配对交叉熵、温度与假负例，L3041 甚至给出了单查询梯度。不要再加一遍 softmax。

在 L2644 后用同一张图文相似度矩阵分别沿行、列归一，再平均两向损失。新增导读：[Radford 等，Learning Transferable Visual Models From Natural Language Supervision](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf)（2021，原文 p.3），只用来说明 CLIP 的批内配对目标；双向检索不提供接触点标注。检验：两张图的字幕完全相同，哪一向的某些候选必然同分？增加批量会同时增加何种歧义与比较成本？

### Ch24 [多模态生成范式](../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)

**保留**　L38 从链式分解解释 AR；L568「DDPM」已把直接抽取带噪样本、简化损失、反向均值和末端奇异点串起来。先复算 L570–590，再读 L4299 成本与 L4672 回滚。AR 与迭代修订是不同分解和交付约束下的分支。

已引 L6876：[Ho 等，Denoising Diffusion Probabilistic Models](https://arxiv.org/pdf/2006.11239v2)（2020，原文算法 1、2）。检验：同一 codec、输出质量和交付期限下，训练只抽一个时刻，为何不能按一次前向预算部署？把反向步数减半后，哪些误差和缓存有效期必须重验？

### Ch25 [世界模型](../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)

**补出处**　L104「Latent dynamics」已有读取实测的后验与想象先验，L131 给出固定动作路径的误差递推；L1234「Planning」也已用 PETS 区分 MPC 与具体搜索器。无需新增一节“什么是世界模型”。

新增导读：[Hafner 等，Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a/hafner19a.pdf)（2019，原文算法 1 与规划段）。在 L1252 旁以 PlaNet 对照“从历史估计状态、在线评估多条候选、重看观测”，区别于把想象用于训练策略；不把后文实现的所有训练项归给早期论文。检验：若部署时只运行已学策略，哪些在线展开消失，哪些观测校正仍需保留？

### Ch26 [具身智能与 VLA](../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)

**补演进**　L31 闭环和 L2724 时延已解释“提案不等于执行”；L878 与 L2461 使用 DAgger 式修正。宜在 L2326「数据演进」先解释为何要改变采集分布，再回读方向提示和 latent 修正。

从专家轨迹足够覆盖时的行为克隆出发。若第一步推偏，第二步遇到专家成功轨迹中没有的状态；继续复制原示范不会告诉模型如何恢复。新增导读：[Ross 等，A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning](https://proceedings.mlr.press/v15/ross11a/ross11a.pdf)（2011，原文算法 3.1）：让学习策略参与决定访问状态，向专家查询这些状态上的动作，聚合后再训。检验：若只能记录接管发生与否，缺哪种标签？谁支付交互和标注成本？接管数据不能代替执行安全验证。

## Part IV｜从目标到参数

### Ch27 [数据](../../../books/part-04-training-system/27-data.md)

**跨章串读**　L192「数据分布就是优化权重」、L251–253 的 100/900 个目标位置和 L1658 的 90 份重复文本，已能分开抽样、监督与计算。将前一例直接交给 Ch29 的 mask 和 Ch36 的全局分母，后一例读到 L1696 污染检查，不另讲数据治理。

已引 L2502：[Lee 等，Deduplicating Training Data Makes Language Models Better](https://aclanthology.org/2022.acl-long.577/)（ACL 2022，会议摘要；章内列预印本），只取记忆与训练测试重叠的区别。检验：去重后用采样权重恢复原曝光，哪些梯度贡献可在期望上恢复，哪些评测泄漏仍在？

### Ch28 [预训练](../../../books/part-04-training-system/28-pretraining.md)

**补推导**　L480「一次 training step」已有 AdamW 全式、非中心二阶矩和恢复理由；L957 讨论耦合方式的实验差异。真正该补在 L517 后：为什么要除以 `1−β^k`，以及把衰减放进梯度会改变哪份状态。

先展开零初值指数平均：若各步梯度期望同为 μ，权重和为 `(1−β)Σ_{i=0}^{k−1}β^i=1−β^k`，所以一阶矩期望是该系数乘 μ；二阶原始矩同理。这不证明二者之比无偏。再用无动量 SGD 比较 `g+λθ` 与独立收缩：同一步长下相等。换成初始矩全零的 Adam，取首步任务梯度 0、参数 (1,2)、正 λ、ε 远小于 λ；耦合 L2 时两坐标的归一化步幅都约为 η，解耦时分别为 ηλ、2ηλ，且只有前者把惩罚写进矩。检验：此时保存相同权重但重置矩或步数，下一次非零梯度会怎样更新？

已引 L2998：[Kingma、Ba，Adam: A Method for Stochastic Optimization](https://arxiv.org/pdf/1412.6980)（ICLR 2015，原文算法 1、§3）；新增导读：[Loshchilov、Hutter，Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101)（2017 预印本、ICLR 2019，摘要）。后者改变衰减入口，不是把前者的矩估计换掉。

### Ch29 [监督微调](../../../books/part-04-training-system/29-sft.md)

**跨章串读**　L63 条件似然、L94「loss mask」的角色位移与 L2055 服务接口已经闭合。用 Ch27 的两域各一条样本，先按有效 token 再按回答取均值，写出 1:9 与 1:1 两种权重。将同一例带到 Ch36 分给两个 rank；改变的是目标归约，不是新型交叉熵。

检验：把第一条的提示加长而保留答案与 mask，直接监督位置数、回答条件、训练算量与线上 prefill 哪些不变？再把 EOS 向前错一位，为什么归约正确也救不回结束行为？

### Ch30 [LoRA](../../../books/part-04-training-system/30-lora.md)

**保留**　L45 解释秩约束不是固定子空间，L135–143 已逐项求出两因子和输入梯度，L1014 讨论合并与动态加载。先让 B 为零，再令 A、B 同时为零；能算出为什么后者两份任务梯度都消失，即可继续讨论训练显存。

已引 L1842：[Hu 等，LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)（2021，摘要），只取冻结与可训练分解思路。它和 Ch29 的监督目标可组合。检验：同一底座由单任务改为百个租户轮换，若都合并，哪些执行开销下降、哪些完整权重副本和版本校验增加？

### Ch31 [RLHF](../../../books/part-04-training-system/31-rlhf.md)

**补推导**　L66「Reward Model」已推到分差的导数和整题平移不变；L519、L1003 也提到比较图连通。建议把后面的限制提前变成一例：同一问题只比较 A/B 和 C/D，给 C、D 同加 10，两个 pair loss 都不变，A/C 次序却可能翻转。这里把各答案分数看作自由变量；共享网络给出的跨组次序不是这两条标注单独识别的。

接 L121 的策略目标：若策略可在四个答案中搜索，为什么训练对上同样准确的奖励模型会鼓励不同回答？再加 B/C 比较能排除哪种平移，为什么仍不保证有限样本下估计可靠？已引 Ch29 L2667、Ch31 L2298：[Ouyang 等，Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)（2022，摘要），用于区分示范与排序的采集阶段，上述反例不是论文结论。

### Ch32 [PPO](../../../books/part-04-training-system/32-ppo.md)

**补演进**　L37 策略梯度、L76 独立基线、L92 两步 GAE、L144 正负优势裁剪都可保留。在 L126 前补一个问题：如果不愿为约束求解支付额外计算，怎样只用一阶优化降低过大更新的诱因？

新增导读：[Schulman 等，Trust Region Policy Optimization](https://proceedings.mlr.press/v37/schulman15.pdf)（2015，原文式 12 前后），先区分逐状态限制与实际的平均 KL 近似；再读已引 L140 的 [Proximal Policy Optimization Algorithms](https://arxiv.org/pdf/1707.06347)（2017，原文 §2–3），看如何改写样本代理目标。检验：某正优势项被裁平，若其他样本仍更新共享参数，该动作概率还能变吗？分别指出旧策略比值和 Ch31 固定参考 KL 的比较对象，不能把裁剪当全局 KL 上限。

### Ch33 [GRPO](../../../books/part-04-training-system/33-grpo.md)

**跨章串读**　L63 组均值、L113 自包含缩放和 L222 二值全同概率已有数学边界。先回看 Ch32 L76 的“与当前动作无关”，再到本章 L1077 组大小、L2731 采样服务。省去学习型 critic 改变了基线和采样成本，并未让同组标准化自动获得无偏性。

检验：固定 32 条等长回答、每题独立成功率 1/2。每组 2 条时，预期有 `16×(1−2×0.5²)=8` 个可对比组；每组 8 条时仅约 3.97 个，虽然单组出现正负例的概率更高。若目标改为可用回答条数，结论如何翻转？再取消等长或独立假设，哪些数字不能沿用？

### Ch34 [DPO](../../../books/part-04-training-system/34-dpo.md)

**保留**　L46「KL-constrained 最优策略」已反代为常数减 KL，限定参考支持、归一化和可实现性；L86 同题消元、L596 chosen 概率下降也已说明。从 Ch31 的比较模型与正则目标直接读进来即可，不必先把 GRPO 当作历史前提。

检验：固定同一参考，令 chosen/rejected 的概率从 (0.4, 0.3) 变为 (0.3, 0.1)，余量归第三个答案。偏好边际为何变好而 chosen 概率下降？若跨问题拼 pair，哪一个归一项不再相消？

## Part IV｜把一次更新切到多卡

### Ch35 [训练检查点](../../../books/part-04-training-system/35-checkpoint.md)

**保留**　L120 逻辑步、L151 事务式提交、L435 保存周期和 L527 下一步验证已形成闭环。先用 L444 的阻塞近似复算最优间隔，再核实异步写盘何时真正可恢复。训练快照、激活重算和部署权重虽都可能被称作 checkpoint，消费者不同。

检验：权重同为第 100 步，矩来自第 99 步，数据游标已预取到下一批之后。哪类固定输入前向检查可能照常通过？用 Ch28 的标量例子指出下一步最先暴露差异的位置，再回 L282 查数据重放。

### Ch36 [分布式训练](../../../books/part-04-training-system/36-distributed-training.md)

**补推导**　L89 的 2/6 token 加权例、L140 四卡发送量和 L302「Alpha-Beta」已分别成立。建议在 L362 后沿用四卡，把 Ring 与全向量 recursive doubling 放到相同链路假设下比较。两者实现相同归约，差在轮数和每轮载荷。

每卡输入 M 字节；每轮单对等端、全双工收发重叠、启动 α、每字节 β，忽略本地归约、争用和计算重叠。Ring 两段各三轮、每轮 M/4，耗时 `6α+1.5Mβ`；倍增两轮各 M，耗时 `2α+2Mβ`。联立即得交点 `M=8α/β`。检验：固定 β，启动时间翻倍时哪一支有利区间变大？若倍增跨慢链、Ring 局部化，为什么不再能代同一个 β？这里只是数量级练习，不是库的切换阈值。

### Ch37 [张量并行](../../../books/part-04-training-system/37-tensor-parallel.md)

**保留**　L100 的 TP=2 维度例、L140 的列切上投影接行切下投影和 L197 的反传已经配对。画出中间分片，不在激活前把独立输出列恢复为整张量；再逆向标出输入梯度求和处。已引 L418：[Shoeybi 等，Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/pdf/1909.08053)（2019 预印本，核 v4 图 3a 与正文），此处只看 MLP 布局。

检验：若第一层改为沿输入维切，为什么对局部和分别做 GELU 后再相加一般不对？若将同一层由训练换成单 token 解码，复用 Ch36 的启动项，解释为什么每卡乘法变少不保证延迟下降。

### Ch38 [流水线并行](../../../books/part-04-training-system/38-pipeline-parallel.md)

**补出处**　L69 用前向时槽计气泡，L101–131 对比保存期，L195 的两层标量反例把混合权重梯度与两个完整快照分开。保留这条链；需修的是 L561 的书目：作者与题名取自正式版，年份和链接却指向另一版。对照两份原始页面，不能把同名工作当成同一份可定位证据。

已引 L560：[Huang 等，GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism](https://arxiv.org/abs/1811.06965)（2018 预印本，摘要），只取按层分区与拆批思路。将 L561 拆为 [Harlap 等，PipeDream: Fast and Efficient Pipeline Parallel DNN Training](https://arxiv.org/abs/1806.03377)（2018，预印本书目）和 [Narayanan 等，PipeDream: Generalized Pipeline Parallelism for DNN Training](https://www.microsoft.com/en-us/research/publication/pipedream-generalized-pipeline-parallelism-for-dnn-training/)（SOSP 2019，机构原始页及摘要）。跨批流水与参数版本的动机指向后者；实现细节须逐版定位。检验：采用 1F1B 但一步末才统一更新，和允许跨批更新相比，哪一路必须处理额外权重版本？不能靠前后向交替次序判断同步性。

### Ch39 [ZeRO](../../../books/part-04-training-system/39-zero.md)

**补推导**　L100 已写取参、释放与再次取参，L102 按 1B 参数、8 卡算出常驻模型状态，L199 列出通信类型。建议在 L217 后沿用同一组参数补每步单卡发送量，接上 Ch36 环形等分块，再读 L383 的通信压缩。

令完整参数与梯度各 M=2 GB，使用等宽通信、每步只累积一份微批、不计填充或重算，单次 ReduceScatter 或 AllGather 每卡发送 `7M/8=1.75 GB`。普通 DP 的梯度 AllReduce 拆成两段；ZeRO-2 改成梯度 ReduceScatter 和更新后参数 AllGather，均为 3.5 GB。ZeRO-3 若前向后立即释放，前后向各取参一次，再分摊梯度，共 5.25 GB；没有额外的步末全参数同步。检验：若部分层保留到反向，或梯度通信改为 FP32，为什么 1.5 倍不再通用？发送量也不等于等待时间。

已引 L504：[Rajbhandari 等，ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/pdf/1910.02054v3)（2020-05-13，原文 v3 §7.1–7.2），原文比较 2Ψ 与 3Ψ；上面的有限卡系数来自本书 Ring 例。[版本记录](https://arxiv.org/abs/1910.02054)只标 v1 撤回；建议将 2019 的首发信息与推导所据版本分列。

### Ch40 [Megatron](../../../books/part-04-training-system/40-megatron.md)

**跨章串读**　L44 的 64 卡坐标、L148 的批量与 L253 的恢复映射足以做综合题。固定 TP=4、PP=4、CP=2、DP=2，先画单层 TP 求和，再画同一参数片在 DP×CP 四处的梯度合并；样本批量只乘 DP。读完 Ch36–39 再做，不重讲每种切分。

已引 L424：[Narayanan 等，Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473)（2021，摘要），从单层切分扩展到 TP、PP、DP 组合及交错调度，不作为本章 CP 例的来源。检验：沿 L177 把 CP 降至 1、DP 升至 4，即使累积减半保住 32 个样本，哪些激活峰值、流水线空档和恢复映射仍要重算？

### Ch41 [DeepSpeed](../../../books/part-04-training-system/41-deepspeed.md)

**跨章串读**　L95 的 13 个有效元素与 14 个通信槽、L197 的 100 ms 传输与 40 ms 覆盖窗口、L232 的检查点是三种不同的正确性问题。先按 Ch39 确认谁拥有数据，再看迁往较慢层级是否赶得上消费者，最后按 L318 交付 Ch42 所需的权重、适配器和布局身份。

沿用 Ch39 L506 已引的 [Ren 等，ZeRO-Offload: Democratizing Billion-Scale Model Training](https://www.usenix.org/conference/atc21/presentation/ren-jie)（USENIX ATC 2021，会议摘要），只说明 CPU 数据与计算卸载的动机，不把后续 NVMe 路径算进原作。检验：有效带宽翻倍，仍只能覆盖 40 ms，理想传输还剩 10 ms 等待。若改为更早预取，谁承担额外驻留？模型能启动后，什么证据才能说明导出没有夹入填充槽？
