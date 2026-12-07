# 2025-03-04 Daily：扩展候选证据

下列 v1 在[当日 arXiv 官方榜归档](https://web.archive.org/web/20250303035013id_/https://arxiv.org/list/cs/new)的 New 段；按[当日发现记录](DISCOVERY.md#当日原榜复得与定向补检)的榜位定位。使用精确 v1，不用后来论文或代码回填。以下为作者证据，等待独立复核；没有复现性能或访问受限入口。

## #69 Q-sharp

[v1 §2.1–2.2、§3 Tables 1–4、§4 Theorems 4.1/4.4](https://arxiv.org/html/2502.20548v1)。只用 reference policy 的平均未正则化回报作为 logits 引导，与 KL 正则化目标的最优动作价值并不等价。Q-sharp 用当前诱导策略访问前缀、用 reference rollout 收集 reward-to-go 的分布；确定性转移下用指数矩的 log 还原正则化值，再以此重加权 reference。分布、收集策略和正则化最优值是三个对象，不是传统 distributional TD。Theorem 4.1 给出反例；4.4 依赖确定性转移、有限时域、分布可实现性与在线学习 oracle，不能移到 stochastic tool use 或任意 deep network 保证。

GSM8K/MATH 的正确性以最终答案计，主对照 Llama 3/3.1 8B reference、带 1B 价值模型的 CD/Q-sharp；固定 benchmark 内改善 accuracy–KL 折衷。合成 star-graph 上 CD 同样可纠正捷径，不能说只有 Q-sharp 能；额外聚合训练、价值前向和多样本应单独收费，未比较等端到端训练/serving 成本；硬件、精度、生产并发/SLO 不用于任何结论。拟交 `TRAIN-RLHF`（Ch31）「参考分布」旁，只比较 KL 约束下的未正则化均值与正则化 value；不替代 PPO/GRPO，也不授予通用最优。

## #146 WorldModelBench

[v1 §3.1–3.3、§4.1–4.3、§5、Appendix 8.1](https://arxiv.org/html/2502.20694v1)。按物理类、指令跟随和画面质量切分，350 对条件（7 域），14 个被测视频模型，8,336 完整票拆为约 67K 标注，非 67K 独立视频。Fig. 9 与附录的维度相关性反证了常用视觉质量指标足以替代物理一致性；不从单影片的视觉合理性推出同一 action 的状态转移可控。judge 使用同 prompts 隔离生成模型输出，测试为 713 视频，部分闭源 API 拒绝产生样本；没有 held-out 场景分布、物理实物测量或交互后效保证。同 judge 用作 reward 时，评分改善也不能独立认证现实规律。作者的 Topline 与特定 prompt 群绑定，不列模型通用名次。

具名设计反证深入。拟送 `MULTIMODAL-WORLD-MODELS`（Ch25）「单次合理 Rollout」前，只分开外观、物理违规和干预转移三层；在独立核现有物理 probe 段之前不要求重复写入。

## #151 Fuzzy Speculative Decoding

[v1 §4.1–4.2、§5 Table 2、§6/§9](https://arxiv.org/html/2502.20704v1)。classic SD 逐 token 概率对齐 target；FSD 改成用 draft/target 条件分布之差的阈值接受 draft 候选，拒绝时回到 target。§4.2 的序列级偏差讨论不等于业务质量上界；本报告不采用其形式上界。§5 比较三对 draft/target（Llama3.1 8B+70B、Gemma2 2B+27B、Qwen2.5 7B+32B）和相同 assisted-generation 实现的 SD；Table 2/Fig. 2 的 accuracy、accepted length 和 token/s 随阈值有折衷，§6/§9 显示任务分布、候选长度和回退策略会移动阈值。未披露适用于统一外推的生产流量输入/输出长度、服务并发、精度与 SLO；不把 QA 分数相近当逐 token 等价或普适阈值。

已有覆盖：`INFER-SPECULATIVE-DECODING`（Ch48）[Lossless Verification 是分布契约](../../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约)已有放宽接受变成新策略、必须绑质量/workload/rollback 的实际论点。这一 v1 最多作早期来源补证；要求 exact 时保留经典验证。

## #161 Sync-Point Drop

[v1 §3–4、Fig. 3、§5/Figs. 6–9](https://arxiv.org/html/2502.20727v1)。正常 TP 的 attention 输出归约使各 rank 消费同一数学值；SPD 改成本地 attention/FFN 连接并选择性省略该归约，因而要重新验模型行为，不是可交换的系统重排。先按 WikiText2 128 条、长度 2048 的块敏感性分层：低敏直接 drop，中敏对旧 TP block 做蒸馏，高敏先重排 head/匹配再蒸馏；超出低敏边界的无适配 drop 确有退化。LLaMA2/OPT、4/8 张 A100-80G，高/低互联（低档关闭 GPU 直连），质量用 zero-shot/MMLU；不同模型敏感性不同，低互联收益不能当高带宽集群结果。生产并发、端到端服务 SLO 和跨精度泛化未验证，不把摘要数字当通用 profile。

已有覆盖：`TRAIN-TENSOR-PARALLEL`（Ch37）[充分统计量小通信末段](../../../../../books/part-04-training-system/37-tensor-parallel.md#consumer-不需要完整-tensor-时只同步充分统计量)已把保持全局统计量的代数等价与非线性消费 incomplete partial 的近似分开，并给重排、蒸馏与保原规约的回退。只保 SPD 与 DTP 不同近似、各自测试条件，不添重复正文。

## #218 TetraJet

[v1 §3.3–3.5/Table 1、§4/Figs. 2–4、§5–7/Tables 2–4](https://arxiv.org/html/2502.20853v1)。六个线性层量化器分开实验，forward 权重/激活量化影响更大；master weight 在离散边界附近小幅变化也会让有效权重反复跨格点，信号与无偏梯度的期望不同。Q-EMA 平滑权重的量化决策；Q-Ramping 对频繁振荡的权重增加梯度累计、调整有效学习率，降低更新频率。DeiT/ViT/Swin 在 ImageNet1K 90 epochs 比较 full precision、原 Microscaling、INT4 与 TetraJet；只支持受测视觉预训练、不能判定 LLM 从零全 FP4 或原生 Blackwell 的收敛/时延。没有把 MXFP4 的反向专用路线视为相同配方。

已有覆盖：`TRAIN-PRETRAINING`（Ch28）[逐路径精度策略](../../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区)已分别验算子误差、反复跨格点与达到同 loss 步数，并讨论有界吸附和保持高精度。TetraJet 的 Q-EMA/Q-Ramping 是不同受测解法，不新增独立正文。

## #329 AdaSpa

[v1 §3 Fig. 6、§4.2、§5 Tables 1–2/Figs. 9–10](https://arxiv.org/html/2502.21079v1)。不同 input/head/layer 的 sparse patterns 并不统一，但作者在受测 denoising steps 看到重复性；在需搜索的步骤复用 LSE 统计量并做层次块选择，后续步复用稀疏结构，按 head 调整预算。与 dense、Sparse VideoGen/MInference 的作者对比显示，搜索费用、稀疏率和质量控制必须一并计；Fig. 10 的 warmup 主要改变与 dense 输出的相似度，多数 VBench 质量近似不变，Table 2 的额外搜索还有局部 PSNR 反退。单张 A100 80GB，视频生成非并发在线服务；未独立复现或访问混元入口。仅报告：该标准证据不支持更改 `MULTIMODAL-GENERATIVE-PARADIGMS` 的通用采样机制叙述。

## 后续标准与具名信号审阅

| New 榜位、精确原件与证据位置 | 支持与限定 |
| --- | --- |
| #9 [MobiLLM](https://arxiv.org/html/2502.20421v1) §3/Figs. 2–3、§5/Tables 2–5 | 端上冻结 backbone 只前向，把量化中间激活传给服务端 side-network，由后者反传。A100 40GB 服务端配 Jetson Xavier NX 或 CPU laptop、Wi-Fi 5，默认 60 Mbps、FP16、batch 16、长 256、GLUE 与 OPT 等，LoRA/BitFit 等可比。低带宽、server 资源与 activation 泄漏风险都要单记，未上传原始样本不证明隐私。标准，局部部署对照仅报告。 |
| #38 [Protecting MLLMs Against Misleading Visualizations](https://arxiv.org/html/2502.20503v1) Figs. 3–4、§2、§3、附 §5–6 | 16 模型的误导图问答与非误导、ChartQA 不等价；跨数据集落差不能全归单因素，CHARTOM 才有同题不同呈现的配对。三中型开放模型、六种推理纠正的作者比较中，把图转成表后让文本模型判断改善特定题群，但 chart-type 先验、表是否恢复真实数据和常规图性能仍限制采用。作者报告配对显著性、也测试选项顺序扰动；不外推所有图、所有错误或安全保证。具名反证深入，拟交 `PLATFORM-EVALUATION-SYSTEM` Ch66，只补同题等数据的表示扰动对照与表格抽取独立验收。 |
| #74 [ConfLVLM](https://arxiv.org/html/2502.20560v1) §3.1–3.3、§4/Figs. 2–5、§7 限制 | 将描述分为可核对声明、以图像相关打分和 calibration split 确定统一删减阈值。校准与未来请求可交换、保留集嵌套、删减不增加损失且正确处理秩与并列时，约束未来**请求级**损失超过容差的边际概率，不保证每声明、每群体或单次请求；合成新增声明另验。空集损失可为零但没有回答效用。§4 用 400/100 样本反复 random split，和原始 LVLM/随机过滤对照；judge 和标注协议变更会改变统计对象，未对生产分布或高风险应用作保证。具名可靠性信号深入，拟交 `PLATFORM-EVALUATION-SYSTEM` Ch66，窄核“按请求风险 vs 按声明精度 vs 有效回答率”三分母。 |
| #81 [ECCOS](https://arxiv.org/html/2502.20576v1) §2–3、§4.2–4.4/Table 2 | 同时预测模型成功与输出长度，以预计质量/并发约束最小化费用；和仅长度/负载基线在 8 RTX A5000、Ollama、QA、流式到达或固定 batch 下比较。默认约束 0.75 与每模型并发上限 4、输出上限 1024；模型预测不是质量保证，排队与真实计价需重测，单系统不是分布式 SLO。标准，仅作多模型路由局部对照。 |
| #239 [DexGraspVLA](https://arxiv.org/html/2502.20900v1) §4.1、§5.2–5.5、§6/Fig. 5 | VLM 给高层目标，冻结视觉表示作中介，扩散策略负责物理手低层动作；无冻结 encoder 的对照只测小对象集，不把 360 个未见物体全归单一组件。评估覆盖指定物体/灯光/背景/机器人，极小、严重拥挤和功能性后续抓取未验证。标准，仅报告 `MULTIMODAL-EMBODIED-VLA` 的局部泛化实例。 |
| #359 [GW-Dreamer](https://arxiv.org/html/2502.21142v1) Fig. 3、Figs. 5–6、Discussion | 冻结双模态 encoder 汇入共享 workspace，world model 接 action 预测后继 latent，再供 imagined rollout。对同一 Simple Shapes 环境的 Dreamer/PPO 变体，较少交互即可达阈值且缺一模态时更稳，但绝对回报略低于原 Dreamer；环境步数不等于端到端训练时长，不能推广机器人。标准，仅报告。 |
| #385 [ARIES](https://arxiv.org/html/2502.21208v1) §4、§5/Tables 2–5、App. A | 以 graph state 条件选择有限的变换，不是只换 decomposition 术语；静态 schedule 搜索成本与运行 calls 在 HumanEval/集合交集等对照拆开，未统一 token/账单/墙钟，ensemble 也增加调用。深分解与小 policy model 会退化，不能把较少调用推广到任意任务。标准，仅报告。 |
| #396 [Semantic Volume](https://arxiv.org/html/2502.21239v1) §3、§4–6/Tables 1–3 | 对 query 释义扰动与 response samples 分别测向量空间离散；重复/近共线 embedding 要处理退化。CLAMBER 等歧义、问答正确性下比较语义熵等基线，阈值依赖生成器、采样数和 embedding；采样费高于单次置信分数，不能识别自信错误。标准，仅报告，不能当事实认证。 |
| #429 [FANformer](https://arxiv.org/html/2502.21309v1) §3、§4.1–4.4/Fig. 3/Table 2、§7 | 在注意力投影中显式引入周期分量，与 OLMo 派生基线的受控语言建模及合成任务对读；组件组合和公开不同模型下游对比不等于只由周期性解释通用收益。1T 结果为作者模型预算，不够证明同墙钟或统一 scaling law；分配比例与任务匹配需重新校准。标准，仅报告。 |
| #433 [ImageNet T2I](https://arxiv.org/html/2502.21318v1) §3–4/Tables 1–3 | 同一小图集作长 caption 与像素增强，消融有同架构的无增强/文本增强/文本加图像增强对照；256² 的 GenEval/DPG 结果有真实反证意义，但若横向比较 SD-XL 等，模型、算力、提示扩展不一，外部预训练 captioner 也是知识和计算来源，不能说只靠 1.2M 原图学习全部能力。具名数据规模反证深入，拟交 `TRAIN-DATA` Ch27，仅补独立图像数、派生文本/像素多样性、外部标注模型知识三种预算，不宣称小数据普遍取代大数据。 |
| #77 [Stochastic Rounding](https://arxiv.org/html/2502.20566v1) §2.2–2.3、§3、§5/Tables 2–5 | 与 MXFP4 反传的随机舍入不同，此处用 SR 更新 BF16 参数，改变 master copy/optimizer 数值与同步成本；无偏也可受小更新的到达时间和跨步梯度相关制约。对照 BF16-NR、BF16 混 FP32 与不同调度条件，限 GPT 到 6.7B；不自动换其他学习率、并行布置或长期训练。标准，保留局部工程结论；AISTATS 关联未获窗前公开正文。 |
| #87 [LiteASR](https://arxiv.org/html/2502.20583v1) §3、§4/Table 1/Fig. 4、§7 | 校准样本的 activation PCA 对 weight 分解和低维 attention 提供独立依据；跟同族 Whisper 原模型的 WER/encoder 容量和单独 encoder 计时对照，4090/A6000/M1 Pro 的前后阶段占比不相同。低秩降低 encoder 成本，不保证整体 decoder 主导负载同倍改善；语言/域/校准改变需重验。标准，保持仅报告。 |
| #106 [SafeText](https://arxiv.org/html/2502.20623v1) §3–4、§5/Tables 1–4 | 把防护放到 text encoder、保留 denoiser，较动生成器须同时看防护命中和正常 prompt 图像质量；v1 按 NRR、LPIPS/FID 及最多几类扩散模型比。防护对象是作者标注的窄类别，classifier 错误/OOD 文本和后端更换均可能破坏结果；不复述绕过提示或攻击流程，不作一般安全保证。具名安全信号深读，鉴于证据不覆盖开放安全边界，仅报告。 |
| #138 [Two-Stage Training](https://arxiv.org/html/2502.20681v1) §3、§4.1–4.3/Figs. 3–5 | 在论文构造的两类分离特征、单层 Transformer 与指定训练条件下，收敛阶段分别解释粗可分辨规律和专门部分；谱特征的 GPT-2 例子是外部旁证而不是证明假设适用于真实训练。合成任务的两阶段不能当所有语言模型训练日程，标准、仅报告。 |
| #266 [Beware of Your Po](https://arxiv.org/html/2502.20968v1) §2、§4/Tables 1–4 | 95 角色对照使平均安全分会掩盖少数角色退化；SaRFT 将角色效用和安全回归分侧优化，并对三模型与 LoRA/全参区分报告。拒答率、judge 安全分和真实伤害不是同一量，供回归设计而非普适防护保证。不出具复现实验或不安全训练方法。具名安全信号深读；Ch29 已要求区分目标任务与附带行为回归，本项仅报角色切片实证。 |

## 明确排除与日期缺口

- #302 [Beyond Words v1](https://arxiv.org/html/2502.21030v1#S5)：定点核 §4–5。新增 latent read/write 有实现描述，但对照只比较 nanoGPT/加模块在 Shakespeare 的 next-token loss，未隔离新增参数与计算成本，也未用 reasoning 或长期状态记忆任务区分递归状态收益；可支持的语言建模观察不足以形成区别于已知 memory augmentation 的持久设计结论。可重开条件是等预算代替模块/直接推理或状态记忆证据。不因小模型本身排除。
- #386 [Multi-step Gradient Descent with CoT](https://arxiv.org/abs/2502.21212v1)：New 段证实 arXiv 在窗内；[同作者 ICLR 2025 原件](https://openreview.net/pdf?id=r3DF5sOo5B)含同核心理论。缺正文首次开放日期，不将“ICLR Spotlight”或 arXiv 提交日代替归属；有可复查公开时间再点恢复。FlexPrefill 采用同样边界，不扫全会议。
