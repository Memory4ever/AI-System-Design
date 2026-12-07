# 2025-06-18：候选证据定位

北京时间 2025-06-17。证据均按原始版本核验；这里的结论是作者审阅，不替代独立复核。性能、质量数字分别标明真实分母；未做实验复现或生产验收。

## 首批：系统、模型与反证

### CloudMatrix384 — 2506.12708v1

[原稿](https://arxiv.org/html/2506.12708v1) §3.2、§4.1 Fig.9、§4.2 Fig.10/14、§4.4 Fig.19、§5.1–5.4：共享服务 EMS 将分布于 P、D 物理机器的 CPU DRAM 做成逻辑独立的第三角色，两个服务分别消费历史 KV block 和模型 shard；不能把模型权重加载、历史 KV 命中和正在执行请求的 P→D handoff 混成一个概念。高带宽 UB 及直接 DMA 支持不先按数据所在实例选路；这只是由 fabric 支撑的架构分支，不代表系统无元数据状态或丢失请求粘性语义。MoE prefill EP32；decode EP320 为 160 个 NPU、320 个 die/rank，32 shared expert 副本、256 路由专家、32 冗余路由副本。控制器、映射注册、namespace、tiering、命中状态仍须管理；§4.4 中物理 DRAM 仍与 P/D 主机共用，不等于实验中有一套独立硬件池。

§5.1–5.2：单超节点中使用 256 个 Ascend 910C 和 Kunpeng 主机，DeepSeek-R1 671B INT8，6 个 prefill instance（每个 16 NPU）+ 1 个 decode instance（160 NPU）。Table 5 在 4096 输入/256 输出、放宽 TPOT SLO 50ms 时 batch 96、1943 output token/s/NPU；15ms 时 batch 8、538 output token/s/NPU。此处仅反映同实现 TPOT–吞吐边界，异构基线来自不同来源，含模拟 MTP/Perfect EPLB 等，不能直接相除当同条件端到端收益；线上 arrival/concurrency 与混部尾部保证 Not Disclosed。§5.4 三个消融各自说明流水、MTP、上下文复用的局部作用，不能由一个总体数字拆出 UB 的独立端到端因果。

### HarMoEny — 2506.12417v1

[原稿](https://arxiv.org/html/2506.12417v1) §4 实现、§5.1、§5.2 Fig.7–10、§5.3 Fig.11–13：以既定 router 的 expert identity 为约束，在 GPU 间重新分配待执行 token，并预拉取其指定 expert 权重，不是换 expert 或重训 router。运行时把失衡等待换成 CPU→GPU 权重搬运及暂存，独立 CUDA stream 掩盖部分搬运，不能认定可无条件隐藏。8×V100 32GB DGX1 / NVLink、500GB host 内存，作者 Switch128/Qwen，real-text 与单专家 0/50/90% skew 合成 workload；吞吐/平均 TTFT 使用同机的 FastMoE、FasterMoE、DeepSpeed、ExFlow。Switch128 无 skew 时 FastMoE/FasterMoE 反约快 8%；吞吐收益与低 skew 开销须同时保留。生产容量/观测 SLO和尾延迟 Not Disclosed；不能把平均 TTFT 当 P99。v2 的提交日期 6/17 不代表当窗已公告第二次，机制判断固定 v1。

### Turning Down the Heat — 2506.13681v1

[原稿](https://arxiv.org/html/2506.13681v1) §2 Fig.1–3/Table 1、§3 Fig.4–6、§4；[被复查论文的 ICLR 附件](https://openreview.net/notes/edits/attachment?id=euw2SiuGbu&name=pdf) 以及 [作者当时的 arXiv v6](https://arxiv.org/html/2407.01082v6) §6/C.1–2。Min-p 用温度调整后的当前最大概率做相对阈值，不同于固定累计质量。复核者把遗漏的 temperature-only 人评纳回，按指标、温度、baseline 分组使用配对检验并处理多重比较。原文汇总检验与“跨设置一致获益”并非同一命题；复做者在独立 sweep 对四类采样器限制对等搜索体积，GSM8K 的排序不能支持 Min-p 稳胜。“只提供一个默认温度”与“扫多个 temperature+阈值”不是公平对照。

原作者另做了不同实现、任务、rubric 和阈值的人评；只能与重分析共同限制普遍优势，不能将两批结果混成同一随机试验。LLM judge 原协议复现信息缺少，不用作正证。部署结论是比较时同模型/提示/变换顺序、搜索预算、随机重复与 evaluator，不是剥夺 Min-p 作为单任务候选。Books 落在 Ch20 的 Top-p 比较后，不新增独立 owner。

### Equal-resource MoE — 2506.12119v1

[原稿](https://arxiv.org/html/2506.12119v1) §3.2–3.4、§5 Fig.1–2、§6、§7 与附录 C 的配置表。§5 扫激活率，比较同非词表总参 (N) 和作者按模型计算估计的训练 FLOPs (C)；更低每 token 计算让稀疏模型多看样本，此阶段不配平唯一语料。§6 strict reuse 对 3B/7B 用与 dense 对照相同的固定原始语料子集、epoch 重洗并重复，以训练 epoch 次数（论文范围约 1.7–8.3）吸收 FLOPs 差额；loose reuse 固定两轮、唯一数据量可变，另算。作者在该配置保持预训练 BPC 优势；激活率约 20% 只是受测架构、质量指标、语料和形状上的结果，不能对外直接设成默认。

训练壁钟、MFU 与通信、显存驻留、线上服务预算和公网数据复现不是这三项资源等式；更低 BPC 亦不等于每项 downstream 均提高。§7 SFT/downstream 各项方向并不完全一致；作者将专家分工解释标为假设而非已证归因。Books 落在 Ch21 的架构身份小节。

### Diffusion inference-time plateau — 2506.12633v1

[原稿](https://arxiv.org/html/2506.12633v1) §3.1–3.2、§4.1、Fig.1–3：用于选噪声的是 generator 内部 attention-derived loss（CONFORM、InitNO、Self-Cross）。统一分母 (N) 是 loss calculations，不是实际生成张数或实测延迟；InitNO 给每个候选约 10 次，从而候选数 (N/10)。Stable Diffusion 1.5/2.1、四类双对象 prompt、每项 10 个 seed；SD2.1 下没有采用 InitNO 单独路径。GPT-4o 是离线 **评价** existence、recognizability、separation 的 judge，不参与生成时选噪。(N>10) 后没有一致指标提升，不是零搜索最好，也不是任何有 verifier 的采样都饱和；论文没给跨设备成本或生产 SLO。

## 后批：只核拟采用命题的直接对照

- [Low-bit quantization inputs](https://arxiv.org/html/2506.12044v1) §3–5、Table 1–3、Fig.1–2。FineWeb、7B–70B 的 3/4-bit weight-only 路径，同例相对全精度 NLL 差在 50 对方法间平均相关 0.82。matched control、early exit 与 activation patch 指向部分难例依赖后层残差/MLP gate 输入；恢复 gate 权重本身不奏效。不是更少/更大 off-policy 长尾或所有 PTQ 的单因解释，也未观察到 serving SLO。
- [MARché](https://arxiv.org/html/2506.12035v1) 方法、ImageNet-256 Table 1–4、Fig.4–6。已有固定生成顺序但双向 attention 的 MAR 缓存 K/V 不具 AR cache 的不变性；分 active/cached 集，通过新 token attention 选择旧 token 刷新，调层和刷新数呈 latency–FID 取舍。class-conditional、主评 batch 128／消融 256 不能当在线小 batch 或精确等价。
- [Adam–SGD gap](https://arxiv.org/html/2506.12543v1) §2 Fig.1–5 及 §3–4。160M Transformers 在 1.3B token、seq 512、SlimPajama、全局 norm clipping 的设置内分别扫 LR 和 momentum，小 batch 时调好的 SGD-M 逼近 Adam。固定 token 与固定 step 两组对照解释“更多更新次数”不等于“相同数据”；410M/1B 只给局部补证，曲线不能当大模型或训练墙钟的普遍最优。
- [Speech-Language Models](https://arxiv.org/html/2506.12537v1) §2.1–2.3 Fig.1–2、Table 1–2、4、6。FACodec-like 分离内容/声学输入，LLM hidden 一步由多头产出多个不同词表的 speech token；LibriTTS test-clean 及 speaker seen/unseen 对照支持表示/时钟分工，不是无损分解。codec、任务、heads/adapter 同时影响结果，论文解码倍率不是带 ASR、vocoder、流式缓冲的生产延迟。Ch23 已有“保留细粒度 speech targets，只降语言主干频率”的本质权属分离。
- [LLM-as-a-Judge](https://arxiv.org/html/2506.13639v1) §3–4、Table 1–3。GPT-4o-2024-08-06／Llama-3.1-70B-Instruct，BIGGENBench / EvalBiasBench；拆 rubric、reference 与直判/CoT，再分别看人评相关和 Krippendorff α。五次独立采样聚合的相关可更高，且重复结果并未变成同一次可复现；明示 rubric 时 CoT 未显示一致增益，不能当模型、任务与评价预算无关的默认设置。
- [SWE-Bench Illusion](https://arxiv.org/html/2506.12286v1) §3–4、Fig.4–5、Table 2–3。不给 repo 结构，仅根据 issue 文本预测文件路径；对照同仓新任务与外仓、显式提路径和不提路径。跑题模型仍偶尔能被语义/命名线索解释，旧样本优势是污染/熟悉度的诊断信号，不证明训练集含具体记录，也不反转实际修补效果。不能拿作者诊断直接宣称 Kimi-Dev 等任意 checkpoint 受污染。
- [Agent test-time compute](https://arxiv.org/html/2506.12928v1) §3–5、Table 2–5。相同 GPT-4.1 agent 以 GAIA validation（165 个混合文件/web 问题）拆并行、阈值反思、merge/verifier 和异质 rollouts；列表聚合和仅拿到找对答案的 Pass@K 分开。工具调用、验证代价及 external baseline 设置不齐，不能称相同推理成本的通用伸缩律。
- [Strategic test-time allocation](https://arxiv.org/html/2506.12721v1) §3–5、Alg.1、Fig.2–6。在声明的总采样次数内，把 query 当不同臂，逐批再分配给尚可能改判的题；Llama 1B/8B、MATH-500/LiveCodeBench，对照 uniform。困难 subset 用 GT reward oracle（PRM 可靠性不足），所以 coverage 上界不等部署可选择的准确率；sample count 也不等 tool/token/latency 预算。
- [Budget guidance](https://arxiv.org/html/2506.13752v1) §3、§4.2、Fig.2–4、Table 1–2。固定 base model，另训小 predictor，从每步 hidden state 预测剩余 reasoning length 的 Gamma 分布，按预算 CDF 修正候选 token；不是预算硬截断，不是无需训练。R1 distill 7B/32B、Qwen3-8B，在 greedy 数学与部分 OOD 上比较 NoThinking/forcing/full；另算 predictor、失败率、长度尾部，不把 token 减少直接当延迟。
- [Small reasoning models](https://arxiv.org/html/2506.13404v1) §3–5、Table 1–3。0.5B 子模型的 SFT、KD、RL 与混合流程在数学、代码中改变答案可抽取性及训练收敛；个别混合顺序 reward 不收敛（作者用 ‡ 标识）。不将题内提升、抽取失败与通用推理能力等价；比外部 1.5B/7B 不是严控同预算。
- [DDiT](https://arxiv.org/html/2506.13497v1) §3 Fig.3–5、§4.2、§5。视频 T5/SDDiT/VAE 分开伸缩，profile 每个分辨率的有效 DoP，不把 DiT 和 VAE 固定在同一 GPU 拓扑；denoise step 边界再配置，兼顾 starvation time。OpenSora 实验的 p99/平均条件与搬运能否摊销受模型、分辨率和链路约束；不改 denoise 质量契约或保证所有负载加速。
- [mixSGA](https://arxiv.org/html/2506.13541v1) §模型结构 Fig.2、Table 1–6、Appendix A。按 token 将不同 KV group granularity 并行分配，参数共享且存下所有时序 token 的某种表示，与 H2O eviction 不同。Llama3/TinyLlama 及 OPT/Gemma2 局部 SFT/续训、同 KV budget 下用 ROUGE-L/PPL 比较；SFT/续训适配不可省略，代码支持和内核形状限制使“同 KV 容量”不等生产吞吐。
- [EAQuant](https://arxiv.org/html/2506.13329v1) §§3.1–3.3、4 的表 1–5。对稀疏激活专家做校准抽样，分别控制 expert smoothing 与 router logits 失真。V100/PyTorch 中表 1–4 的 router 固定 W8A8，而非完整统一 W4A4/W3A4；表 5 是 OLMoE-7B 单独切换 router 精度的 router_align 实验。质量差不证明 serving kernel 提升、线上多租适用或所有路由等价。
- [FlexQuant](https://arxiv.org/html/2506.12024v1) §3–5、Table 1–2。按 layer 与生成阶段画像、用 KL/PPL proxy 选何时切权重位宽，需缓存多种表示或运行时切换并付调度费用。作者 Llama3-8B/LongWriter 的低/高精度固定 baseline 与 trace 不等 NVFP4、长尾请求或任意线上负载；仅采可运行的选择问题，不采用 headline 加速外推。
- [Multipole Attention](https://arxiv.org/html/2506.13059v1) §3、§4、§5.1–5.3、§7。动态对已有/新生成 KV 聚簇，用 centroid 作筛选及其余项的近似，按选定重要 token 算精确项。Qwen3-8B reasoning 的任务精度与 A6000/A100 attention kernel 对照分开；含在线重聚簇的真实多租长序列 E2E 不用注意力内核倍数替代。
- [DDOT](https://arxiv.org/html/2506.13579v1) Fig.1–4、Table 2–5。离散去噪把 token 值和位置/填充长度一起当状态，OT 配对保持相对次序而不是预给真实 gap 长度。One-Billion-Word/Yelp、少关键词与有限长度条件下与固定位置 diffusion/NAR 比较；DDOT-U padding 分布与 DDOT-R 不同，结论不适用于任意长度、多轮生成或低成本的 KV 复用。
- [Stream-Omni](https://arxiv.org/html/2506.13642v1) §3.1、Fig.1–3、Table 1–5、Appendix D。视觉与文本互补用序列拼接；语音与文本的可对齐部分用 CTC 跨层映射，同时保留独立的语音输出/中间文本。多阶段训练、SpokenQA/SpokenVisIT/LibriSpeech 不证明真正任意对话双工；语音质量、转写和 TTFT 的结果各自分开。
- [Robot dataset composition](https://arxiv.org/html/2506.13536v1) §4–5、Table 1–3、Fig.4–5。MimicLabs 单因素控制相机／物体摆放／纹理／动作 variation，跨合成与 DROID 真实检索对照；相机位和空间布置的角色不同于随意扩大纹理数量。真机只覆盖论文 7 类任务与其策略训练，内容分布或装置更换须复验。
- [CEED-VLA](https://arxiv.org/html/2506.13725v1) §4.2、Table 1–5、App.A。用 teacher Jacobi trajectories 做一致性训练，mixed-label 减少预测序列错误传播，再用宽松早退换动作 token 速度；不是保持 AR probability law 的免费等价。LLaVA-VLA/4090 与 OpenVLA/H100 的结果分开，CALVIN 多初态及有限真机任务不代表任意安全闭环；Turbo 设置存在任务成功率代价。
- [Block-wise adaptive cache](https://arxiv.org/html/2506.13456v1) §§3.3–3.4、图 3、表 1–4。独立刷新时下游会消费已过期的上游激活，误差可在下游被写入新缓存并延续；同步统一刷新不是该反例。联合调度部分高误差上游与下游的刷新时点以减轻传播。4090D、所测操作及 3 个训练 seed 下比较最后 10 checkpoints 与峰值，不能以动作阶段速度批准控制周期。
- [AutoVLA](https://arxiv.org/html/2506.13757v1) §§3.1–3.4、4、表 1–3、附 F.4 图 S10。轨迹离散为动作 token，单模型并存快/慢模式。NAVSIM best-of-six oracle、离线常规对照和 CARLA post-SFT 定性场景分属不同的测量；没有真实驾驶安全验收，不给解释或模拟同等权限。
- [Attribution-guided Pruning](https://arxiv.org/html/2506.13727v1) §§4.1–4.3、5。用同稀疏率的 TinyLlama/Llama 通用压缩与 OPT 任务归因作对照；LRP 与 Wanda 在通用质量上接近、不等在各个归因粒度和样本规模都相当。不同排序策略也是混杂；只支持测试分账与参考集敏感性，不摘录双用途操作或泛化安全结论。
- [Loss plateau](https://arxiv.org/html/2506.13688v1) Fig.2–5 和 pretraining 观测。moving-window-sum 的浅层模型有输出重复及 post-attention 表示塌缩，提前固定或改变 attention map 推进速度会改变平台；Pythia/OLMo 早期的重复/夹角只作相关复核，不证明其训练里同一因果或未来突变可以可靠预测。
- [Optimal diffusion loss](https://arxiv.org/html/2506.13763v1) §2–5、Fig.1–3、Table 2–3。以声明噪声过程的理论最优误差拆分可改善 excess loss 和不可消下限，按 noise bins 重加权；估计器涉及分组与采样，图表检查偏差/方差。EDM/FM 在 CIFAR/ImageNet 比较、ImageNet-64 的 120M–1.5B 范围限制 scaling 拟合；不是 FID 的普适下界。
- [Short oracle Transformer](https://arxiv.org/html/2506.12220v1) §3 Theorems 3.4/3.5、§4 Th.4.1/4.2、§5 Th.5.1。长度 N 的大注意力在 oracle 调用模型内可由 O((N/M)²) 个长度 M 的小调用模拟，最坏情形下的条件性下界与受限平均情形/结构化 masking 的线性调用不是同一命题。平均假设须看 Q/K/V 的分布约束；不能把 oracle 数当 kernel 延迟或认定现实模型可以无损切段。
- [SeqPE](https://arxiv.org/html/2506.13277v1) 方法、Table IV、App.A/B。多维位置先序列化成符号，再训练 position encoder；距离正则和从 in-distribution teacher 锚定 OOD 的 distillation 是有效性条件。LM 512 token 训练/4×A6000、长上下文题及 ViT-S 为论文自己的配置；平滑外推不是无限维度、不加约束或跨模态无训练转移。
- [QiMeng-Attention](https://arxiv.org/html/2506.12355v1) §3、Fig.3、§4 Table 1–2。把 tile/依赖/访存计划交给中间 TL，再用 CuTe 适配 GPU，比较将搜索自由度尽量前置与现成模板。A100、Turing RTX8000/T4 都有算子局部实测，但框架版本与部分 shape 支持不同，不拿胜过 vanilla 生成的倍数当相同 FLASH 内核对照或端到端训练增益。
- [MaskPro](https://arxiv.org/html/2506.12876v1) §4–5、Fig.1–3、Tables 1/3/6。对每 M 权重只保存 categorical 参数，用不放回选 N 保持严格布局，再以基线化的损失补偿缓解梯度方差，减少枚举 N:M 组合。单 H100/A100、四种模型、冻结原权重的质量评价和 mask-learning 显存是有效边界；真实 sparse tensorcore 交付格式/吞吐不随 mask 准确性自动成立。
- [SIMoE](https://arxiv.org/html/2506.12597v1) §3–4、Fig.3/4、Table 1–4。指定稀疏度来学习每层哪些共享 seed 参数转成域专家，router 软合成而不是只选一个全权重复制 expert；3B/8B SNI/Tülu 的 instruction-tuning 内存与参数数目不能代推理端到端速度。审阅只比较局部 upcycling 设计，不把 mask 稀疏和“未启用专家恒不占内存”混同。
- [AdaLRS](https://arxiv.org/html/2506.13274v1) §2.1–2.3、§3 与 Appendix C。用损失下降速度作在线学习率局部搜索，在声明的凸性、噪声与搜索区间等假设下推导收敛；LLM/VLM 的预训练/续训对照不验证真实全训练目标处处凸，额外试探、batch noise、边界兜底要算进预算。
- [Prefix-Tuning+](https://arxiv.org/html/2506.13674v1) §4–6、Fig.2/4、Tables 1–2、Appendix D。原 prefix 和原输入在一个 attention normalization 里竞争，把前者移到独立分支后可单独控制；LLaMA2/Qwen2.5 的 IID／Banking77 OOD 对照与 LoRA 接近或有分项差别，不是相同全任务、配置或推理内存的普遍优越性。
- [BOW](https://arxiv.org/html/2506.13502v1) §3.1–3.4、§4.3、Tables 2–4。策略先产出说明性瓶颈，由 frozen judge 仅据瓶颈来恢复后继 token；GRPO 按可恢复性反馈，实际目标取决于 frozen judge 本身能从路径辨别什么。训练数据筛选、样本预算、judge 偏差与 self-consistency 共同限制解释，不能把例子上的预测作为“替代所有 NTP”的生产依据。
- [BCD pre-training](https://arxiv.org/html/2506.12037v1) §3、§4.1–4.3、Fig.1–3。按层块轮换更新并把固定块的部分前向放在冷路径，牺牲同步全参步和额外 activation 中间态换低显存。网络为 2×25Gbps 的 A100/A800、RTX4090，0.16B/2B/7B 对照中执行 GPU 数有差别；作者的成本倍率不能作同内存/同训练时长/同收敛阈值的一般成本结论。
- [Native Visual Understanding](https://arxiv.org/html/2506.12776v1) §3–6、Fig.1–5、Tables 3–5。在极端分辨率或纵横比分层评价 native resolution 及旧 resize/crop 路径，Qwen2-7B-Instruct/初始化自 Qwen2-VL-2B 的 ViT／8×A100，同训设条件下有局部改善。对看细字与语义分类不采用统一验收平均值，模型最大视觉 token、吞吐以及真实分辨率人口仍需回归。
- [LTRR](https://arxiv.org/html/2506.13743v1) §4–6、Table 1/5。把检索器选择训练成下游答案效用的排序，不以文档 metadata 或 retriever score 充当标签；synthetic 类型控制与 LiveRAG 受限对照中 AC 训练信号有显著分项，BEM 路径没有相同结论。结果不证明线上任务无分布漂移，以实际答案及 grounding 双验。
- [OpenUnlearning](https://arxiv.org/html/2506.12618v1) 图 1、benchmark/evaluation 小节：同训练/测试/保留样本与重新训练参照下，比较不同遗忘指标对表面输出改变及模型可用性变化是否敏感；不因一个指标下降或拒答增加就声称权重删除已证。只保留对通用评价工程的判断，不采用风险领域任务、复现或操作细节。
