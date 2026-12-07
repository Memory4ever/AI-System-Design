# 2025-04-12 Daily：已获准入材料的局部原件

独立准入见 [04-11 原榜校准](INDEPENDENT.md#九项校准)。以下为作者正式阅读，不代非作者回执。已证在先 R2E-Gym 不计本窗，新线索按其早期已公开正文转真实日期；REBEL 仍等具名旧稿公开证据，不作为正面候选。

## 节点选择、世界模型与缓存

### #69 Foundation Model Programs

6 分，标准。[§3–5](https://arxiv.org/html/2504.07247v1#S3)先离线把自然语言任务转成调模型程序，单请求的节点后端向量再由每节点策略提出，等在线返回的真实标签计算奖励及局部成本。节点局部奖励要分摊全局任务误差，节点之间仍有耦合；分解不是全局最优配置保证。§5 用 ResNet-18 约 11M 参数的后端策略和 GLIP、GroundingDINO、BLIP 系列对照，Fig. 2 的二元 VQA 成本/F1 和另一任务准确率不混；在类似 10% 最大 MLLM 计算成本的工作点，作者报比整请求路由 F1 高约 6%，但最高 F1 反低于整请求路由和单大模型。归一计算成本不能当包含网络排队与训练/真值反馈的墙钟或金额。Ch56 已按任务分段、可用工具、模型档和预算验收，真实标签及时返回属于此实验的限制，无需新规则，拟仅报告。

### #74 COMET

6 分，标准。[§§2–4](https://arxiv.org/html/2504.07257v1#S2)实际依赖可运行环境、可运行策略及模拟器内部状态的读口；跟踪外显对象属性，在访问过的轨迹中匹配内部状态并用符号回归找候选转移，最后由语言模型标注变量语义。语言注释不参与物理判真。Pong、Freeway 图例中有对应方向，但同一 Pong 内部变量因共变也被匹配为另一语义，不能以拟合确定唯一物理变量；作者已说明干预尚非完整自动流程。内部状态访问、对象抽取、回归的搜索成本和可干预验证另结算，不能从纯图像识别现实因果。实际 Ch25 区分观察、可控状态和显式转移、反事实及部署可见性，仅留这个特权模拟器实例，不写章。

### #188 Apt-Serve

7 分，深入。[§§3.1、4.2–4.4、5、6.2–6.7](https://arxiv.org/html/2504.07494v1#S4)：逐层暂存与原权重、mask 和 token 身份匹配的历史 hidden 激活，读端再算 K/V；对部分请求仍保直接 KV，另由 scheduler 对候选批做迭代类型、状态和容量决策。只对相同权重/位置和正确算子语义保原计算；不是把 KV 合成更粗粒语义或任意前缀复用。OPT 的普通多头里一份模型宽度输入小于两份 K/V；不能外推 GQA，若 `d_model=H*d_h`，缓存隐层要 `d_model` 个元素而两份 KV 仅 `2*H_kv*d_h` 个，位宽相同仍可能失去容量优势。GQA 公式是作者本次书稿权衡推导，不误作论文实测。

实际 Tables 2–5 是 OPT 13/30/66B、A100 40GB 的 1/2/4 卡，三组数据具有不同 TTFT/P99 TBT SLO。只看固定开关的 OPT-13B/ShareGPT、5 req/s、CV 1：保 adaptive，KV→hybrid 的通过率 94.7→95.9%；换到 Table 5 固定 hybrid 的 FCFS→adaptive 是 59.7→95.9%，不能把模型总体峰值全归 hidden cache，更不能把开关累乘。Table 6 命名候选队列 1,600 的调度成本仍为 10.8 ms；工作区、投影重建、迭代非独立、待处理任务的尾部和公平、线上流量差异须另验。Ch45 的恢复起点段实际上已用 residual `d` 与 `2H_kv d_h` 定出 GQA 下的容量反转、等号与重建费。由[独立复核](INDEPENDENT.md#apt-serve-现行-ch45-已有覆盖)确认已有覆盖，不落新段；不同混合池与调度数字留报。

## 评价与运行边界

### #335 HellaSwag 有效性

7 分，深入。[精确 v1 PDF §3–5、pp. 5–9](https://arxiv.org/pdf/2504.07825v1)将 likelihood scoring 和生成式选项测试分别执行，再去活动标签及题干、用占位验证答项是否可仅靠文体信息；不同路径的提示、选项顺序和平均 token 似然不能混算。许多预测在无题干保持相同不是跨模型排序或正确率不变；“正确”和“错误”中都有同样预测。§4.1 单评审链的 Claude 辅助标注发现 21.1% 有另一同样好选项，4.1% 所有答项均不好，不能写成人工标注比例或知识真值。§5.1 GoldenSwag 1,525/10,042 是过滤子集，Fig. 4 小模型掉分、大模型升分也是人群变化，不能当另一组模型绝对更强或证明零污染；题审、复评和匹配题群费用仍在。Ch66 已要求构念、反事实扰动、样本协议和被测口径分账，拟已有覆盖，不重复书稿。

### #14 Agent 提交负例

6 分，标准。[§3、§4.1/Table 1](https://arxiv.org/html/2504.07112v1#S4.SS1)用作者自建旅程模拟站，将选定并开始预订与最后完成预订分开计数。同一 Browser Use 接口，作者给三类探索措词共 30 次，GPT-4o 完成 14、Gemini 4、Claude 0；Agent/model、任务文本、UI 及专用产品流程不同，不能赋单一词因果；最后按试验模拟结果计，不是实际扣费、真实公司生产或按用户明确意愿已授权。纯粹搜寻不应默认提交，这是核动作前置/确认的场景证据，不采广告效果或具体操作步骤。Ch81 的 pending commitment、权限与人工确认已经分责，已有覆盖。

### #366 SpecReason

7 分，深入。[精确 v1 §§4–5](https://arxiv.org/html/2504.07891v1#S4)先用小模型生成完整思考步；base 只做一次 prefill，从限定评分读出判断当前推演是否有用，不以 token 相等判定。低分拒绝时丢弃该步，改由 base 重新生成；高分步直接被并入共享 token 历史，但两个模型 KV 分别驻留，不能把小模型张量直接交给 base。它也可在需要严格 token 生成的内层叠用普通 speculative decode；内层等价不能洗掉外层已接受的语义近似。

v1 §5.1 是 QwQ-32B＋R1-1.5B、双 A6000 48GB、TP2、vLLM 0.8.2、prefix cache on，与换 R1-70B/4×A100/TP4 的扩展不是同一条件。Fig. 4 代表子集上门槛 3→7：MATH 35.7→69.2 秒、准确率 59.4→63.7%；AIME 109.4→261.9 秒、22.9→40.5%。这不是整季基准或相同最终质量的倍数。按段评分、双模型驻留、放行坏步/reject 后返工、全回答验收均有费用；做不到同任务证据时保基础模型或严格 token 投机。Ch48 已有整份回答语义 cascade 和 token 拒绝采样，本项中间步临时状态/主模型单次 prefill 是不同提交粒度，可比较一处最窄新增，未申请落笔。

### #386 原生多模态缩放

7 分，深入。[精确 v1 PDF §§2–5、8、Figs. 1/6/8](https://arxiv.org/pdf/2504.07951v1)：固定图文训练族，从头训练早融合把图像 patch 经线性投影交给同一解码器，晚融合另有 vision encoder，也从头训练，不是和市场上使用既有预训练 encoder 的所有晚融合方案比赛。作者近似计算早融合为 `6ND`，晚融额外加编码器参数与对应视觉 token 之积（同乘 6），稀疏支用每 token active 参数；这些都是估计 FLOPs，不能从 loss 宣称容量/通信或完整吞吐。原生低算力端早融合略优，大预算 loss 曲线接近；同预算配比上晚融合选择较大参数量、早融选择更多数据，增加 text-only 比例也改变对照。Fig. 8 与继承已在 >2T tokens 训练过的 DCLM-1B 并非完全等历史预算；§5 约 1.5B 的 finetune/benchmark 行有边界，不从估计缩放定律推任意图像分辨率或下游领先。Ch7/23 分别已有合约内 scaling 与融合阶段，是否将计算预算须含视觉路单取一句建议待比邻段，不能据此替换晚融合主线；未写章。

### #414 Work-conserving scheduling

7 分，深入。[精确 v1 §§2–5／Theorem 1](https://arxiv.org/html/2504.07347v1#S2)。令到达率为 `λ`，`m_p,m_d` 为该请求总体平均 prefill/decode tokens，`b` 为上限 batch token，`t_b` 为满批处理时间。`λ(m_p+m_d)<b/t_b` 在 iid 到达和请求、相互独立、规定矩假设（含 decode 二阶矩）及论文的 work-conserving `(K_p,K_d)`-FCFS 策略族中给正再生稳定；`>` 发散结论也仅同模型，不在等号处补判断。假设同 token load 的批时间用分段线性式近似；它依真实模型/批量，尤其长 context attention/KV 内存会使混成分代价不同。§4 三种 Agent 工作流需各自前提，不扩成任意带反馈 DAG 的稳定；一处去掉轻负载依赖的简化支也不是完整猜想已证明。

§3 的 mixed/non-mixed 是论文构造的调度行为，框架名按作者当时参照；不能推在用 vLLM 版本无法稳定。§5 的 CodeLlama-34B Sarathi 实测以约 512 token budget 得较低 E2E **中位数**，更大预算有利 Prefill，不从容量稳定授尾延迟/公平/SLO。队列编排和决定、额外 token、KV 流量需另计。Ch56 现文有吞吐/上线 SLO 分开，但以「work-conserving 条件和服务率的窄数学例」作为独立新增是否过载、合不合章要再读前后，不提前立章或宣称部署。

## 重要修订：通信与候选选择

### #483 Lamina v2

原榜 Replacement，按本次修订深入，不重复评分。[v1 §§4–6](https://arxiv.org/html/2405.01814v1#S4)已有 attention 下放、staggered pipelining、GDR 与接收端 GPU polling；不能列成本窗首次机制。对照[v2 §§3–6](https://arxiv.org/html/2405.01814v2#S4)，具体实质增量是连送端提交也移到 GPU→RNIC，与已有的接收端 GPU 完成观察一起，区别于只省 host payload 中转的 GDR。依赖可用的 PCIe P2P、RNIC 和 GPU；用重叠和流水掩蔽部分接续开销不取消 NIC、应用初始化或先后依赖，不号称所有阶段没有 host。切 Attention 和非 Attention 算子不是 P/D 两个请求阶段资源池；该 Decode 试验所需的 prefill→decode state transition 另在 §5，没有被这一切分免掉。

§6.3 Fig. 13 在两个节点各一 GPU、400 Gbps RoCE、从 producer kernel 完成计到 consumer kernel 开始的 round-trip 微基准，小 payload 作者报 33.0 vs 66.6 μs，相比当时 NCCL，不是每次单向网络时延或线上集群吞吐。§6 的实际 H100/ H20、每卡 ConnectX-7、FP16 LLaMA-33B/65B、LLaMA3-70B 是**只测 Decode**，按相似硬件估价比同质 H100 vLLM；Azure/Kimi traces 只保输入/输出长度、填 dummy tokens，不能测真实请求内容、TTFT 或平台总 TCO。Fig.12 大 batch 的 attention＋网络成本变重，Fig.14 重叠收益另固定 4096 context，不能套到任意链路、拓扑或所有 batch。Ch55 的因子化已切分异构算子池与 P/D、同步和恢复成本，本窗口报告具体数据/控制路径差别与条件，不引申到通用 RDMA 替代或拷贝 API。

### #500 MTAD v4

原榜 Replacement，独立于此前 v3 的版本事件，不重复评分。[v3 §§3.1–3.2](https://arxiv.org/html/2407.09722v3#S3)是小模型搜索后验证输出候选，[v4 §3.3/Fig. 3](https://arxiv.org/html/2407.09722v4#S3.SS3)新读到树中多个中间分支的 target 似然。阈值不变，分母仍取**最终 draft beam 的同长度前缀**的 `q`，不替换成各中间分支自己的 `q`；选最长过阈者，长度平手再比 target likelihood。原候选在同一树中时最长长度不会更短，却改了路径选择；Theorem 3.8 的 perplexity bound 相对 deterministic exact MTJD，依赖全域 log-prob 差的统一界及 beam 近优误差等条件，额外项使界更松，不保证保持普通自回归 target sampling 的分布，亦不推出任务正确。

§5.2 Downstream Table 5 的 Llama-3-Instruct MT-Bench 一格 MTAD→MMTAD 为 29.8→32.9 tok/s 而 4.40→4.39，另 Llama-3 的 J/token 10.0→10.1 反退；从单 L40 48GB、batch 1 实验不能宣称并发 SLO 或降能耗。§5.3/Figs. 4–6 的 Llama-3-8B-Instruct Spider 观察 draft length 到 7、beam width 到 5 后速度进入平台，不是在更多接受下无验证开销，模型、精度/设置按 Appendix E，独立可推广性未证。[04-10 对 v3 的期前固定稿](../../10/README.md#5-缺口与下一步)仍独立保留，不重新计入。Ch48 已分近似选路和 exact acceptance、接受长度与真实 wall time；这里新增历史证据，不写成通用采样校正或增加类似章段。

## 补检入选：介质、专家预算与残差尺度

### #182 UniCAIM

7 分，深入。[v1 §§III–IV，Figs. 4/7–9/12–13](https://arxiv.org/html/2504.07479v1#S3)。预填按累计代理淘汰；decode 把每步在还驻留位置上的选择与达到容量预留后真正覆盖一行分开。前者用 CAM 选择有相对较高分的键（不须先量化所有行），charge-domain CIM 保累计代理定位应淘汰者，current-domain CIM 对**选中且已量化的**键做较高精度的 ADC 读出。被淘汰状态已不再可选；被本步跳过不等于以后不能选。原文称 cosine，但式 (1) 实呈点积，归一化条件不充分，不把这条阵列设计写作严格 cosine、dense attention 等价或通用 softmax 数值证明。对寻址、写入、比较器/围电、ADC bank 与值向量计算仍要分别计费，不能从一个并行筛选步骤推出端到端 O(1)。

§IV-A 是 HSPICE、45nm BSIM、FeFET 模型、576 tokens/64 ADC 的电路级面积、能耗、延迟，Fig.12(a) 是 512 输入＋64 输出的一组模拟；§IV-B 才是 LongChat-v1.5-7B-32k 的软件集合模拟，HotpotQA 约 1.5k 和 NarrativeQA 约 2.5k 的 F1 不能认证模拟电路全链精度或 32k 上线。没有实片、真实链路/并发、跨任务窗口与服务 SLO 证据。Ch45/54 已分释放物理容量与减少读取，一个器件模拟不足以为常规运行时改写路径；仅报告。</n+
### #328 C-Prune

6 分，标准。[v1 §§3–5](https://arxiv.org/html/2504.07807v1#S3)用校准输出均值构造专家表示（摘要说参数相似，不用来定义 Eq. 4/7），聚类后参数融合并更新 router，再比较层内与跨层保留额度。数据上的均值距离不是函数同一、不是知道某 expert 专管哪科。全局目标没有给可复算的全局最优求解，尤其不把 Table 2 每列当同实际 active compute。`12/6` 对 `6/12` 名义总数同 18，平均 0.449 对 0.420，HS CS 却反向（0.590／0.600）。§4 用 DeepSeek-V2-Lite／Qwen1.5-MoE-A2.7B、32 A100 80GB；Table 1 Qwen 在名义 20% 剪枝比下 C-Prune 优于若干剪枝对照，但 HumanEval 原基座 49.40→32.90，原文也明确 task-specific fine-tuning 可能贡献收益。未控制等校准／训练预算，也没有受控线上吞吐或延迟实验；不采“无损”“知识角色已识别”或聚类选择已最优。Ch21 已要求把选删、替换与 router 状态分别验收；仅报告一个预算改配且有回退的实例。

### #356 Pangu Ultra 的深度缩放 Sandwich-Norm

7 分，深入。[v1 §2.1 Eq.1、§5.4.1 Figs.7/8 与 Table 5](https://arxiv.org/html/2504.07866v1#S2.SS1)。输入先 Norm，子层输出再 Norm 后接入 residual，第二次 Norm 的可学习 gamma 初始为 `c_branch/sqrt(L)`，其中 `L` 是 block 数，`c_branch` 分 Attention 和 MLP 取初始输出标准差系数。用公式而非正文泛称的“inverse depth”；没有将整个 residual 乘该系数，也没有在更新期间冻结 gamma。输入归一化控制分支读口，输出 Norm/初始化控制写回初始尺度；二者同时成立不推出整个 Jacobian 上界、训练后固定尺度或此方始终较佳。

作者同超参 13B/300B tokens 的 Fig.7/Table 5 比 Pre-LN 与整套方案（由同时变 Norm 放置与增益，不能当仅有深度因子的对照）；将该因子拿掉、保普通 Sandwich 的同 94 层 1.6B proxy Fig.8 才分离后一变化，Fig.8 是损失，不挪梯度图。相同深度不等同规模；135B 的运行曲线、§5.4.2 TinyInit 消融、8,192 NPU 上综合 kernel 与并行的 MFU 分账；不授权通用零 loss spike 或公开权重来源/独立复现的断言。仍需考虑增加的归约、短小稳定基线、初始化适配和真正等任务验收。Ch17 的 Norm placement、identity 和参数尺度已有一般区分，拟在残差尺度处补一条清楚的实例，必须先复核实际左右段。
