# 2025-03-27 第二批正式证据

窗口北京时间 2025-03-26；准入与原榜身份沿用[独立回执](INDEPENDENT.md#第二轮主题及同义入口独立准入)。前五项已有正式回读，修订与两处拟采用稿待定点复核；后九项是作者实际原件证据，待非作者正式回读。

## SplitFrozen

[v1 §§III、IV](https://arxiv.org/html/2503.18986v1#S3)。终端运行冻结的浅层并发送激活，后段 LoRA 在服务端；原终端段不需要 per-step 反传或同步参数更新，服务端的训练状态及数据偏斜仍在。另以阶段流水重叠发送和服务器计算，不能把流水收益归给冻结。§IV 的四张实体 RTX 4090 是宿主；一台等效服务器、十个异构终端和 600 Mbps 是模拟拓扑；GPT-2 small 的分类与 Llama-3.2-1B 的 GSM8K 配置是两组，分布偏斜、切层、上/下行、训练总成本须分别限定，不能把等效设备写成终端实测。激活和标签可暴露信息，不因不传文本而具隐私保证。保有限模拟配置，不以这一结果再写通用 LoRA 原则。

## HAT

[v1 §§III-C–E、IV-A–E](https://arxiv.org/html/2503.18989v1#S3.SS3)。端侧保留原模型的前部 decoder 和同一原输出头，蒸馏 adapter 仅供 draft。验证时浅层 hidden 上行，经云端中段后深层 hidden 下行，再由端侧原输出头计算 target 结果与匹配。按上、下行和云批大小预测，每次调整 **prompt chunk**，不是动态搬模型层。预备 draft 只在纠正 token 命中时复用，未命中仍付费；例值 0.6 是草稿提前停止阈值，不是 target 验证阈值。论文有 30 台 Jetson 的平台，另有 3 台 AGX Orin/8 张 A6000 的动机试验，二者不互换；§IV-B 以 Poisson 请求、4 GPU 流水对不同吞吐的 TTFT/TBT 分项，Table V 的机制拆分也不授任意低速广域结论。文中的候选阈值不替精确采样分布证明；传激活也不是隐私证书。端云有限机制与 Ch48 的实际差额待独立比较，不先写入。

## Shared Low-Rank Personalized RLHF

[v1 §§3、4.1–4.3、5](https://arxiv.org/html/2503.19201v1#S4.SS1)。reward model 的低秩结构分共同与个人因子，在离线偏好数据上估个体参数并用置信集合约束后续选择；不是直接为每人维护一份 policy LoRA。理论量依赖 bounded reward、偏好/函数类与离线轨迹覆盖，不给普通任意用户有限样本保证。Reddit TL;DR 的 Llama-3 8B、GPT-J 6B 实验使用高标注量的五位评审，量 held-out pair 预测，不是参考策略的实测改进或个体满意度。零/少数据回归是验收要求而非论文实测；[现有 Ch31 的个体共享与保守选择](../../../../../books/part-04-training-system/31-rlhf.md#L346)已有覆盖。

## Substance over Style

[v1 §§6.1、7.4–7.5、10](https://arxiv.org/html/2503.19328v1#S7.SS5)。只评评价工具，不作健康建议。31 名个体各 5 段，155 段不是 155 个独立用户。在同一 transcripts 上，三位专家按段平均的回读和 Gemini 2.0 Flash 的自动读数与受试者本人评分比较；模型与用户的 ICC 在 SMART 为 0.41、CUQ 为 0.21、WAI 为 0.16、CEMI 为 0.26，目标设定与其它量尺表现不同，整体仅低至中等，不支持把自动评分替代本人体验，也不证明专家全面不合。关联特征受 agent 条件和样本选择影响，不能当干预或实际疗效。Ch66 已分独立人标、可验证行为和 judge 误差，只保场景反侧。

## QUAD

[v1 §§4.1–4.4、5、附 D/E](https://arxiv.org/html/2503.19353v1#S4)。以激活校准的 SVD 将常规低位主路径和重点残量路径分离，并用 U-type 的高精度子矩阵 W_r 与 U/D 的权重量化 scale 做参数高效的适配。等价变换是实数分解前提，不认证后来激活和权重舍入无损。W4A4/A8 是 U-type 激活 4-bit、D-type 8-bit、全精度 KV；不能据混合路径报全 INT4。Table 6 同时列 INT4/INT8 GEMM 比重；Fig.7 仅 Llama-3-8B 的 2048-token prefill，对照的设备、精度和算术消费者限制结果。非二幂 head 带来在线 Hadamard 反退；附 E Fig.8 的低秩替代不是 §4.3 适配的 W_r，仍计校准、分支、packing 和合流开销。不写泛化倍数；与 Ch49 既有低位消费者、保真和实测例待独立比差。
[后续两处 Books 逐字拟稿](BOOKS_PRE_2.md)只覆盖 HAT 和 QUAD，不代表写入。

按[独立 PRE](INDEPENDENT.md#前五项补正与-hatquad-逐字-pre)，实际写入 [Ch48 HAT L1288](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L1288)与 [Ch49 QUAD L2638](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2638)。作者实际顺读：前者承接 HyCo 端云成本，再转向声学两级仲裁；后者承接校准保护子空间的有效条件，再转向有限校准样本的估计取舍。两处只增批准段与独立 marker。书稿写后整章 SHA-256 分别为 `441308042f7ee7891a5e7cbd6b2eed6e70df99ab4fba41328dd95b2aa46adb7f`、`4989d7806aae9cb604da56b53aff0f7cd80db777971dd0b2a4c7217690c2bf35`，待实际非作者 POST。

## Flow 与 RBF

[v1 §§3–6](https://arxiv.org/html/2503.19385v1#S5)：先从训练好的 flow 构造有随机性的推理过程；选择仍由 reward 决定，不是转换公式自动挑中优质样本。RBF 在总 NFE 下给每步初始配额，若当步提前达到改进条件则把剩余转给之后的步，不是每步计算同样粒子数。指标随任务改变：审美分支用 aesthetic 作已知奖励、ImageReward 仅作另一路评估，不能据此称人类偏好已核。匹配 denoiser NFE 不包括 reward scorer、DPS 梯度、搬运和并行效率；未执行代码。仅报方案与该奖励工作点，不把 v2 或后发实现视为本窗。

## VectorFit

[v1 §§3、5、6.2–6.4](https://arxiv.org/html/2503.19530v1#S6.SS2)：按 SVD 拿输入/输出固定基，学习对角奇异值向量和可选 bias，不是任意低秩 LoRA 或更新左右奇异基。AVF 按向量离各自初值的 L1 位移除以各自向量长度后做 EMA，周期性冻结 top-k 整条 Σ 或 bias 向量；后续可重开资格，不是按梯度历史或逐奇异方向冻结；不是保证每方向被有效利用。报告训练参数数、ROUGE/分类/FID 类指标各按实验，个别 DINO/CLIP-T 的保留不能代一条绝对质量线。更新秩可以大但仍在固定坐标的受限集合里；计分解、训练状态和导出。其现有 Ch30 定位是固定坐标适配的实例，逐字拟文已按非作者回读修正。

## SynthLLM

[v1 §§3.2、4、5](https://arxiv.org/html/2503.19551v1#S3.SS2)：筛有用文档、抽概念及跨文档重组，由 Mistral-Large-Instruct-2407 造题、Qwen2.5-Math-72B 生成答案，论文并未把独立验答纳入该 pipeline；由正确率不能反证所有训练标签正确。Llama 1/3/8B 组合与 MATH/GSM8K 等人口限定。约 300B 是拟合曲线开始递减的尺度，1T/4T 近上限分别约束相应 8B/3B 的拟合，不是两个独立实测最优训练点。部分比较直接用对方放出的 checkpoint，预算和原数据不同；计老师采样、过滤和样本重复。合成混入和覆盖、质量已经分责的书稿不因拟合外推改通用规模规律，报告保具体工作点。

## Inference Time Objectives

[v1 §§3.1–3.2、5–7 与附 A](https://arxiv.org/html/2503.19595v1#S3)：以同一组生成的合成收益作目标，pass@k 及多数票分别是不同 aggregation。同题条件独立采样、普通未裁剪 score-function 下，用 `f(Y)-f(Y_{-i})` 不改变原组目标的期望梯度；把含自身的组平均优势再减掉，才换成删一后子组效用的期望，不是单样本反馈，更不保证 clipped PPO 无偏。MATH 主实验 Llama 3 8B、常用训练 k=4、评价 T/top-p 均 1；代码主实验 CodeContests/TACO 是 Llama 3.1 70B Instruct、训练 pass@8、评估 top-p=.95，附 A.4 才另有 8B。训练曲线、固定测试 k 和 k 改变后的 pass/majority 不互换：[§6 Fig. 5/Table 1](https://arxiv.org/html/2503.19595v1#S6)代码评估的普通 policy gradient 在 pass@1 较强，组目标在 pass@8 较强；[附 A.3 Fig. 16](https://arxiv.org/html/2503.19595v1#A1.SS3)的 MATH 8B 无偏组估计训练稍强，测试多数票反而略弱。采样、判定、聚合及泛化均计；不保证能构造可信多数票。

## Picard Consistency Model

[v1 §§3.1–3.4、4 与 S7](https://arxiv.org/html/2503.19731v1#S3)：PCT 先拟原迭代终点，从近点再换回原迭代更新；若一直用适配后权重，会收敛到另一迭代输出。特征与 LoRA 形式是论文的两种切换手段，不能保证任意 trajectory 下有限步相同。图像用特定 FID/CLIP 与延迟，PushT 的控制 reward 和墙钟另一组；不把少步达到同 reward 当完全复现同轨迹。训练轨迹、额外推理/权重驻留和并行设备成本均计；仅保分支与反侧，不为局部配置宣称无损或工业控制能力。

## PyGraph

[v1 §§4、5.1–5.4、6](https://arxiv.org/html/2503.19779v1#S5)：图感知数据放置提高可捕获比例，间接寻址减少 replay 为固定地址拷贝的成本，运行 profile 再按子图是否值得 capture 选择。17/20 应用是间接寻址节省拷贝的选定分母，含库 kernel 的应用只部分覆盖；总工作负载来自 TorchBench/HuggingFace/TIMM，不把相对 PyTorch2-CG 的收益写成任意 CUDA Graph 的优势。计 capture/profile 次数、cache 重用、未知 shape、数据写改与 allocator；具体与 Ch49 已有图捕获身份及静态地址分责待独立比差。

## PAVE

[v1 §§3.3、4.1–4.4、附 B.5](https://arxiv.org/html/2503.19794v1#S4.SS4)：原视觉 token 作 Q，已对齐的音频、3D 或额外动态帧作 K/V，经 patch 得到等长修正并残差相加，LLM 的视觉 token 数不随旁路增加。Table 4 的 FT (interleave) 才额外送交织 token，与 PAVE 的训练参数量也不相等；不能推基模自动接纳其它传感信号。AVSD 的 CIDEr 与 ScanQA/SQA3D 或 VideoMME 不做票数合并；B.5 因视觉及旁路 encoder 可替换而限定 FLOPs 计量，不能将外部 encoder、传输、时序对齐或长 prompt 代价留在端到端账外。保只是此视频 LLM 的局部可替换输入证据。

## Scaling Evaluation-time Compute

[v1 §§2–5、附 C](https://arxiv.org/html/2503.19877v1#S4)：由 reasoning model 分别作 outcome 或 process 评估，组合后对相同流程的候选作 rerank。正文存在同一 evaluator 的 process-only 分支弱于 outcome 的反例，不能写成“步骤更多一定判得更准”。Fig.3 的 Best-of-8 与 Best-of-64 本来候选数不同，附 C 的参数量乘 token 加总估算不代表等硬件延迟；作答生成与 evaluator reasoning 的 token、缓存/并发以及根据有无可判候选的上限都要单列。只报特定生成/重排工作点，不把模型判断当经验证明。

## Scaling Down Text Encoders

[v1 §§3.2–3.3、4.1–4.6](https://arxiv.org/html/2503.19897v1#S3.SS2)：用扩散生成目标蒸馏有用的视觉条件而非直接对齐原 encoder 的每个 embedding；构造 prompt 保图像质量、语义和文字渲染不同人口。Flux 的 T5-Base 与 T5-XXL 所比较的是 encoder 容量差；Table 3 文字渲染显著退化，60M 的 T5-Small 又弱于 220M，并非所有能力均保持。整条 Flux 还占 denoiser、激活和运行资源，24GB 工作点不授任意长度和高并发；与其它量化/压缩方案共用须再验。作为受控素材和小 encoder 工作点留日报。
