# 2025-04-23 作者正式证据

范围为 Mencius 已独立校准的精确版本。以下是作者原件回读及采用边界，不是独立 Evidence / Books 签收；未运行作者实现。

## 第一批：两个修订和生成评估

### Context Parallelism v2 → v3

[v2 §4.2.4](https://arxiv.org/html/2411.01783v2#S4.SS2.SSS4) 前文已说 pass-KV 暴露通信较大，末点却反写“小于”；[v3 同节](https://arxiv.org/html/2411.01783v3#S4.SS2.SSS4)改正该不等式。对应 [v2 Table 4](https://arxiv.org/html/2411.01783v2#S4.T4) / [v3 Table 5](https://arxiv.org/html/2411.01783v3#S4.T5) 同为四个 GTT CP ranks、128,000 token；2.5% miss 时 pass-KV 每轮发送接收 627 μs / attention 414 μs，三轮暴露近似 `3 × (627−414) = 639 μs`，大于 pass-Q 的 424 μs 返回 All2All。10% 点每轮 pass-KV 的 631 μs 为 1608 μs attention 所掩，pass-Q 仍有末端返回。作者 [v3 Table 4](https://arxiv.org/html/2411.01783v3#S4.T4) 所报实际 TTFT 是 2.5% 的 1110.18/1046.43 ms 与 10% 的 2080.67/2205.27 ms（pass-KV/Q），不是把上面局部微秒差直接换算成端到端差，也不是重新测量或通用开关。

### LServe v1 → v2

[v1 §4.2](https://arxiv.org/html/2502.14866v1#S4.SS2) 有 LongBench、NIAH 与 RULER；[v1 Table 4](https://arxiv.org/html/2502.14866v1#S4.T4) 是另节的 Quest 时延对照。[v2 §4.2 / Table 4](https://arxiv.org/html/2502.14866v2#S4.T4) 才加 DeepSeek-R1-Distill-Llama-8B 的同模型 Dense/LServe：AIME24 43.3/43.3、MATH500 84.2/85.4。§4.2 的通用协议描述为未另注明时一半 streaming heads、动态稀疏预算 4096；Table 4 没有任务逐行预算或置信区间，不凭 1.2 点证明质量提升，也不证明其它推理模型/长度的等价。[Artifact §§A.2/A.6](https://arxiv.org/html/2502.14866v2#A1.SS2) 给 Docker、量化 Llama-3-8B、A100/L40S 以及 LongBench 和生成 benchmark 的参考耗时/结果；它不是对新增精确推理设置的独立复现，不新增稀疏算法或给该行时延凭证。

### Think Deep, Think Fast v1

[§3 / Table 1](https://arxiv.org/html/2504.14047v1#S3.T1) 区分生成候选、用模型打分选 best-of-N 或对可规范化末答投票、以及额外生成反馈/串行修订；这里的 verifier-free 是没有专门外部 reward verifier，不是没有 selector 或反馈成本。[§4.1 / Fig. 2](https://arxiv.org/html/2504.14047v1#S4.F2) 的 MATH、AIME、GPQA 给出主要分层：DeepSeek-R1-Distill-Llama-70B、R1-Distill-Qwen-32B 上多数票通常足以竞争复杂方法；Llama-3.3-70B-Instruct 上顺序及混合修订反能胜多数票，Qwen2.5-72B-Instruct 又不完全相同。作者明确说昂贵的几条串行/混合曲线只采一次；这是有限模型与代理预算下的准确率比较，不是等 GPU 墙钟、省某百分比或一般的模型训练因果。§4.2 的答长与正确性只是条件关联，§4.1.1 的过度截断反会降质，不能把短答强制当优化。

### JETTS v1

[§§3.2–3.4](https://arxiv.org/html/2504.15253v1#S3.SS2) 将同一类 judge 放在三种消费者：1 greedy + 9 sampled 后重排（全配对 45 对，另有逐条评分和并列处理）；行级 `(10,2)` beam 每步留 5 分支、最多 10 层，lookahead 要额外生成完答；greedy 起始、最多 9 轮文字评语修订再择优。候选数上限相同并不匹配调用、token 或墙钟。§4.1 的生成器、judge、Outcome RM 与 Math PRM 身份分列；重排/beam 的 normalized helpfulness 是相对各自 greedy 与 oracle，不与评语任务的比率直接并表。[Fig. 4](https://arxiv.org/html/2504.15253v1#S4.F4) 可见成答排序与部分 outcome RM 竞争，[Fig. 9](https://arxiv.org/html/2504.15253v1#S4.F9) 在具体数学 beam 却以 7B Math PRM 更强，代码看远有正有负。[§4.4 / Figs. 12、14](https://arxiv.org/html/2504.15253v1#S4.SS4) 的有效改善取相对重排、greedy 两比值之较小者，没有受测 judge 在此协议下有可靠的同时提升；定性案例还见风格意见可漏掉实错或改坏正确答案。不是否定可校准的其它批评/生成接口，未用其数据批准自动修复。

## 第二批：淘汰代理、抽样、反馈和内存

### CAOTE v1

[§3.1 Eqs. 8–19](https://arxiv.org/html/2504.14051v1#S3.SS1) 对固定当前 query、单 head、一次删一个且 `α_j < 1`，重归一剩余分数后，删除误差的 L2 范数精确为 `α_j/(1−α_j) · ||attention_out − v_j||₂`。正文称 MSE 但式子是 L2 范数，不写成平方均值。分数零和或 `α_j→1` 的边界不能由这条式子给现代 kernel 授权。[§3.2/3.3](https://arxiv.org/html/2504.14051v1#S3.SS2) 中改用一般 retention score 归一、或 FastCAOTE 用 V 均值替代实际输出，都是代理；[§2 分块 prefill](https://arxiv.org/html/2504.14051v1#S2) 与 [§4.1 Prompt consumption](https://arxiv.org/html/2504.14051v1#S4.SS1) 以 128-token prompt block 推进；达到预算后每次更新可按分数淘汰多个候选，淘汰数与新块大小相同不等于整块连续淘汰，多删也不继承单删等式。[Table 2](https://arxiv.org/html/2504.14051v1#S4.T2) 同 Llama 3.1-8B/2k，SnapKV→+CAOTE 的 LongBench 平均 39.60→40.05，但 HotpotQA 46.10→44.62，PCount 4.03→2.09；§4.1 另列 2–8k、Llama/Qwen、BookSum 和 NIAH 的不同协议。实际费用包括获取注意分数与读 V、重打分和排序；v1 表不证 fused kernel 或端到端提速。

### Enterprise AI Assistant v1

[Efficient Sampling / Fig. 3 / Table 2](https://arxiv.org/html/2504.13924v1#Sx2.SSx2) 用 LLM2Vec Llama 3 8B Instruct 对生产 Q/A 做 embedding，GIGA coreset 对均匀抽样，从同一有人工标签的集合做 1,000 次 bootstrap，以全标注集各错误类别比例为参照计算 RMSE。等 RMSE 的 coreset/均匀标签数从 100/125 到 450/640，原表减约 20–30%。计费还包括嵌入、coreset 计算、标注和下一期再校准；这不是严重事故 recall、跨期因果、全部发布风险或净成本实测。 [Proactive Evaluation](https://arxiv.org/html/2504.13924v1#Sx3.SSx1) 的可更新 dev 与冻结面向发布 holdout 是流程，未用采样表证明该流程的事故防止效果。

### a1 v1

[§§3.1–3.4](https://arxiv.org/html/2504.14597v1#S3.SS1) 区分外部数学环境返回值、反馈类型与说明，和模型维持、重开替代分支的职责。§5.1 是 Qwen2.5-32B-Instruct + EAG-2K SFT，约 8 A100 × 12 小时作者配置。[Table 4](https://arxiv.org/html/2504.14597v1#S5.T4) 在 AIME24 完整/去分支/仅数值 74.4/53.3/56.7，MATH500 94.8/90.0/93.4；MATH500 去分支甚至不及表中 s1-32B 93.0。它是作者语义类型+说明和分支的分别消融，不隔离两种文字字段、不证明各条件的执行次数、token、墙钟或训练配方等价。外部程序调用、失败重试与分支状态均付费；不宣称统一 scaling law、一般工具可靠性或不可逆操作可回滚。

### H2M2 v1

[§4.1/4.3](https://arxiv.org/html/2504.14893v1#S4.SS1) 为 HBM3 与 LPDDR5X 两侧各配计算；虚拟页映射可随 KV 增长/批变化调整，主机更新页表与 TLB，跨侧消费仍需同步。按 attention、QKV 线性、FC 依次分配，按两侧 max latency 选择局部映射。 [§5.1](https://arxiv.org/html/2504.14893v1#S5.SS1) 是等计算单元、容量侧 LPDDR-only 基线、INT8 解码层的单次迭代 cycle-level 模拟，批分别 32/64/128（GPT3-175B、Chinchilla-70B、Llama2-70B）；不报成实机、prefill 或服务 TTFT。Table 3 区分 TLB 抽象及 greedy mapping 的总模拟开销 1.96–4.78%。[§5.5](https://arxiv.org/html/2504.14893v1#S5.SS5) 的 GPT3/batch32，8-HBM 是 2.29× LPDDR、异构 1.46×，后者在该配置不更快；8-HBM 有更多高带宽容量，能耗模型仅内存读写，不是同成本/全系统功耗对照。

## 第三批：多模态表示与预测

### Eagle 2.5 v1

[§3.2](https://arxiv.org/html/2504.15271v1#S3.SS2) 的 IAP 按面积和宽高比保留较适合的 tiling 网格；ADS 先留文字额度，再在视觉额度内先降帧/页、再调整 tile，低于最低视觉数量可丢样本，不是保留全部视觉证据。[Table 6](https://arxiv.org/html/2504.15271v1#S4.T6) 去 IAP 时 InfoVQA 77.6→76.2、Perception-test 76.3→73.3；去 ADS 时 MLVU 71.5→70.1，TextVQA 82.8 不变。两次去除对照不单独识别所有数据和预算因素。[Table 7](https://arxiv.org/html/2504.15271v1#S4.T7) 同 Open-Data 的 32K→64K 对直训 64K，Video-MME 无字幕为 68.1/67.9；前者再加入 Eagle-Video-110K 后为 68.8，是该 schedule 下数据对照。[Table 2](https://arxiv.org/html/2504.15271v1#S3.T2) 的 72.4 是模型另一主对照的无字幕列，默认 2 FPS、Video-MME cap 512 而非每条固定 512，Perception-Test 例外开启 tiling。训练采样、保文字或扩大帧额度的代价不是部署延迟，未用跨模型非同条件表归因。

### ProVideLLM v1

[§§3.2–3.4](https://arxiv.org/html/2504.13915v1#S3.SS2) 让近期视觉 token 和历史动作文本摘要进入同一个交错因果 cache，视觉窗和历史步骤有不同退出条件；当前视觉出窗才在非重复时 verbalize，不能从这份表示回读完整旧像素。重用 K/V 使新帧只关注已有 cache，计算仍随保留量走；文本步数的亚线性是观察，不是无限时视频保证。§3.2 在 Ego4D Goal-Step 一小时历史约 630 个文本 token、约 22× 是表示 token 比，非 FPS 或端到端显存比。 [§4.3 Fig. 5](https://arxiv.org/html/2504.13915v1#S4.SS3) 的同 A6000/8 GB、4 FPS、64 帧近期窗和 15–30 分钟子集显示一段视频的视觉保留可达 40K，verbalization 约 2.5K，不能推广未测试的旧局部空间细节；作者 §5 另明确跨集泛化有限、检测不解释动作如何执行。[Table 9](https://arxiv.org/html/2504.13915v1#S4.T9) A6000 的 1B/5 全模型逐帧是 9.1 FPS/2.0 GB，10.4 FPS 是 connector+LLM；同型号对话全模型为 24.6 FPS/2.2 GB，8B/11 逐帧仅 3.5 FPS/16.2 GB。分开保存正文“over 10”与表的运行行，不以最佳样本替合计。

### ViMo v1

[§§3.2–3.3](https://arxiv.org/html/2504.13936v1#S3.SS2) 以占位符留文字位置，扩散预测图形/占位，另一个文字预测器生成内容并渲染，agent 再用候选预测结果选动作。 [§4.2 Tables 2–3](https://arxiv.org/html/2504.13936v1#S4.SS2) DINO 及 LLM 评价是视觉一致/指令符合/下一步可用的代理；合成整轨迹 T+1/T+4 的 57.89/12.28 显示跨度反退，不能当生产执行率。[§4.3 Table 4](https://arxiv.org/html/2504.13936v1#S4.T4) 的同 agent step accuracy：T3A 43.13→49.20，M3A 46.01→50.16；不是整任务成功。 [Table 6](https://arxiv.org/html/2504.13936v1#S4.T6) 只保静态文字、不给 action instruction 时两者 42.81/45.05，反弱于全关 43.13/46.01；两项全开才 49.20/50.16，不能归因给静态文字一项。OCR、文字预测/渲染、每个候选模拟及 selector 都要计费，论文局部 step proxy 未验证真实执行回执或可靠授权。

### DDT-LLaMA v1

[§3](https://arxiv.org/html/2504.14666v1#S3) 从 clean image 得到 VQ 序列，按前向加噪编号，`t` 越大、噪声越强，decoder 可见前缀越长；前缀用于补出现有噪声下丢失的图像信息，索引不是空间 patch。[§4](https://arxiv.org/html/2504.14666v1#S4) 中 LLaMA3-8B AR 先完成整串离散码，再由独立扩散 decoder 从大 `t` 到小 `t` 去噪，每步只读随 `t` 缩短的前缀，不与 AR 交替出码。 [§5.4/Table 4](https://arxiv.org/html/2504.14666v1#S5.T4) 在 256×256 ImageNet 的重建 PSNR/类条件 FID 为 21.7/6.1 对 MoVQ 的 21.5/7.1；不是全流程同计算或同数据训练所有 tokenizer。§5.4 的 Figure 9 另用同 Gemma2-2B、200M 图文数据和同适配训练步比较 DDT/MoVQ 的编辑，并以人评作局部对照，不能消除 decoder 差异或证明空间码不能学习。 [Appendix G](https://arxiv.org/html/2504.14666v1#A7) 说在开放域重建仍不及大数据训练的 MOVQ、会约束图像美感；要计视觉码长度、AR 采样和 diffusion 重建，不能从递进可视化认证全局保真。日期沿用独立准入，不把 04-07 文件提交当站点已公开时刻。

## 第四批：训练与推理的资源边界

### SlimPipe v1

[精确 v1 PDF pp. 4–7 §§4.1–4.2, 5](https://arxiv.org/pdf/2504.14519v1#page=4) 用 `n` 等长切片加入 1F1B，前向按序推进，同一序列的切片反向按前向的逆序排程；对应切片的反向完成后才释放该部分 KV。更早的 KV 仍须服务尚未完成的因果读取与梯度消费。Eq. 1 在其调度近似下，最前设备 warm-up 累积激活从 `M_a` 约束到 `(1+2(p−1)/n) M_a/p`，趋近 `M_a/p` 非零。等均匀 token 数不等 causal 成本；Fig. 7 的后片读更多 K/V，Fig. 8 从较满设备搬当前 Q 和可见前缀中的部分 K/V 交空闲设备计算、返回部分结果经 online softmax 合并；反向依赖、通信和提前搬运各付费，§5 直言额外传输可抵销收益。

[pp. 8–10 §§6.4–6.6/Figs. 12–14/Table 4](https://arxiv.org/pdf/2504.14519v1#page=9) 区分三组：§6.4 的 64K–512K、每步 4M token 与 128–512 张 Hopper 80GB，替代框架各自 grid search，不是同布局只改调度。正文把 512K、128 卡的 1.57× 对 Megatron-LM 写给 **Mixtral 8x7B**，摘要列为 Llama 70B；不采摘要归因。Table 4 的 **Llama 70B/2048K/256 卡 45.0% MFU** 另有 16M token/step、selective checkpointing、75% activation host offload，是可运行点非同条件加速；不采用摘要“over 45%”。§6.6 的 Llama 13B/full checkpointing/TP8 单独比较不同 PP，部分 V 形对照因实现 checkpointing 问题 OOM 且用 FP16、非完整清洁算法反证；短序列 interleaved 仍有竞争力。均非完整训练质量或任意网络的结果。

### Yoda（精确 v1 正文 Drift）

[v1 PDF](https://arxiv.org/pdf/2504.14489v1) 与 [v1 HTML](https://arxiv.org/html/2504.14489v1) 同题名与 ID、正文自称 Drift；历史榜题摘称 Yoda，维持同一材料家族，不用晚版补。 [§§3.2–3.5](https://arxiv.org/html/2504.14489v1#S3.SS3) 用 GreenContext 切 SM，调度器按新的 prefill 工作与 decode 时间余量挑 gang/分区，同模型同一原地 KV 空间避免迁移或重建；CUDA Graph launch、decode 意外完结和短请求被长 prefill 阻塞仍可造泡。块化 prefill 与查询完成再交接避免未就绪时硬混；§3.4 承认 SM 切开不保证 HBM 带宽隔离，理论重叠绑定算子组成与负载，非硬安全/服务保证。

[§§5.1–5.3](https://arxiv.org/html/2504.14489v1#S5.SS1) 的试验台为单机八 A100-SXM4-80GB/NVLink、CUDA 12.8、SGLang 0.3.6post3；Llama 8B/70B，生产 trace 缩放、另有 Poisson 到达。§5.2.2/Fig.10 在 Tool&Agent 取请求但改 Poisson 到达、p99 TBT SLO 50/100 ms 下，70B 相对 prefill chunking/LoongServe/Dynamo 分别为 17.5×/1.4×/1.75×；不同基线 TP 布局且仅 Drift 给命中后新 token 标 per-request TTFT 预算，不作对称联合 SLO 或普遍倍率。§5.2.3 的低共享、轻载 ShareGPT，Drift/普通同卡 chunking 的 p99 两项接近；§5.2.4 不限 SLO 相对原 SGLang 的两合成 trace 峰值只为 1.23×/1.14×。§5.3 报 CUDA Graph 随 green context 和 decode batch shape 复制，试验 743 MB，与切分小额开销/额外 kernel launch 分账；Fig. 12 标 TBT 而正文用“TTFT of decode”，不采用其中口头绝对时延。KV 复用不是本方法新创造，资源切分不替代端到端验收。

### gLLM v1

[§§3.1–3.3 Eqs. 1–4](https://arxiv.org/html/2504.14775v1#S3.SS1) 从全局待 prefill token 与 KV 空闲率（低于阈值暂停 prefill）得 prefill chunk，从运行 decode token/PP 深度得各在途批的 decode 名额，非共用一个固定 token 计数；元数据先经 ZeroMQ 段前发，激活经 NCCL，运行时收益须单算。[§4.1](https://arxiv.org/html/2504.14775v1#S4.SS1) 为 BF16 Qwen2.5 14B/32B 和裁薄 405B 得到的 Llama 100B，L20 单节点，A100/A800 跨节点；ShareGPT/Azure 样本 Poisson 重放，vLLM 0.8.1 在崩溃情形回落 V0，SGLang 0.4.3.post2 比较也非同并行形状。 [Fig.14](https://arxiv.org/html/2504.14775v1#S4.F14) 低请求率 TTFT 可略增、SLO 达标略降；[Fig.15](https://arxiv.org/html/2504.14775v1#S4.F15) 去等待量调节 TTFT 低 10% 但 TPOT/E2EL 高 44%/20%；以 Sarathi chunking 替 raw 控制，gLLM runtime 对 vLLM 仍有效率差，不能把整体峰值归节流。主图 TTFT、TPOT、E2EL 默认均值，不换写成 p99；相关代价有调度反馈、KV 余量保护与异步同步，未比独立 PD。

### Saliency-Aware Partial Retraining v1

[§§3–5](https://arxiv.org/html/2504.13932v1#S3.SS2) 冻结原始基权重后，在块重构与 LoRA/量化更新上给原权重偏差加显著性加权正则，不能把保存每个权重当保输出。2-bit LLaMA-2-7B 在 WikiText-2 校准的 AfterLoRA 表中五任务平均从 55.91 到 56.69，同 16 GB 下 1.5→2.0 小时（[Appendix Table 4](https://arxiv.org/html/2504.13932v1#Pt0.A2.T4)）；[Table 2](https://arxiv.org/html/2504.13932v1#S5.T2) 把系数拉到 10 则 55.40，同时 PPL 更差；13B 的 C4 校准还可使 C4 PPL 8.93→9.66。§5/§6 的两个 gap recovery 百分比与模型配对反置，只采表中原值。

具名负面对照仅深读 [Appendix 0.F](https://arxiv.org/html/2504.13932v1#Pt0.A6)：BinaryMoS 移入时冻结原权重、只训 LoRA 与量化参数，原 BinaryMoS 联训权重和量化参数，非同协议重现；ApiQ+DB-LLM 未加正则时 Table 9 为 44.54 对原 ApiQ 55.91，经正则 Table 10 恢复到 55.58/55.73，仍未超原基线。调整学习率、少量校准与训练自由度一同变化，数据不足与冻结效应未独立识别，不支持全部 QAT 失败；离线时间和额外梯度更不支持实际低比特 kernel 速度。

## 分布式与跨类补筛六项

六项均用 [04-22 CS 实际官榜](https://web.archive.org/web/20250422051319id_/https://arxiv.org/list/cs/new) 定该版公告日，榜位与前置独立校准见 [回执](INDEPENDENT.md#分布式与跨类定点补筛及来源抽检)。下文是作者证据及 Books 比差，非独立正式回执。

### New #213 FGMP v1

[PDF §§3.2–3.4/Figs. 3–4](https://arxiv.org/pdf/2504.14152v1#page=4) 用对角经验 Fisher 加权量化扰动平方，权重为逐权重统计，激活为逐通道敏感度；权重与激活用各自的全模型阈值，不限每层固定比例。权重离线决定块精度并做加权 scale 搜索；激活在线选块、随块值做 scaling/clipping，消费的是预计算敏感度和固定阈值，不是在线重估 Fisher。块标记、格式选择、多路复用及激活预处理要付费；[§5.3](https://arxiv.org/pdf/2504.14152v1#page=10) 的 Llama-2-7B 权重和激活 Fisher 收集以 512 条长度为 512 token 的序列在单 A100 用时不到三分钟，不当线上费用。

[§5.4/Figs. 8–10/Table 4](https://arxiv.org/pdf/2504.14152v1#page=10) 在 Llama-2-7B/WikiText-103 的 70% NVFP4 块点，相对全 FP8，困惑度变化小于 1%，点积能耗估计降 14%。5nm/1GHz 综合与仿真只涵盖标出的 datapath，按代表块比例模拟输入回放，非实片、完整加速器或端到端推理。混合 datapath 面积 10,356 vs 单独 FP8 的 2,995 µm²（同 16 lane，预处理器另列）；块几乎全 FP8 时仍付复用费用，能耗估计可反增。权重存储量也不是全模型峰值显存。**仅报告**：[Ch49 Low-precision Commit Boundary](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#lowering-与低精度执行都需要可回归的-commit-boundary) 要求数值与真实执行一同验证；本文有格式消费路径，但合成点积未闭合该验收，不能写成 GPU 原生部署建议。

### New #326 FLOW/FlexCiM v1

[§§IV–V](https://arxiv.org/html/2504.14365v1#S4) 用绝对权重乘输入激活范数排序。每层异常值比例约束 N，异常值在权重 tile 内的近邻分布帮助决定 M；ILP 按各层稀疏率的算术平均定目标，不按参数量平均。数字 CiM 要用压缩权重、位置元数据与输入分发重组 sub-macro 的局部和；[§V-C](https://arxiv.org/html/2504.14365v1#S5.SS3) 的有限读入带宽使不同 N:M 无法用统一行并行度消费。代价有校准、选择、压缩格式及子宏合并。

[Table I](https://arxiv.org/html/2504.14365v1#S6.T1) WikiText-2 的 Llama3-8B 在约 50% 约束下 dense/OWL/FLOW 困惑度 6.13/8.02/7.03；约 60% 时 OWL/FLOW 16.26/15.24，仍远离 dense。硬件是 TSMC 28nm Verilog RTL 综合与布线，SRAM 用 CACTI，延迟及能耗用 DNNWeaver cycle 模拟，基线同峰值吞吐，假定参数全部放进全局 SRAM，排除外置 DRAM。[Table II](https://arxiv.org/html/2504.14365v1#S6.T2) 相对固定 1:2 SDP 为 1.03/0.98 mm²、7.28/7.65 TOPS/mm²；不保 §VI-C 与摘要写法不齐的峰值倍率。**仅报告**：[Ch49 稀疏地址合同](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel) 区分选 mask 与实际地址/执行；每层换 M 是专用消费端新证据，不改通用 GPU 合同，也无含 DRAM 的整机对照。

### New #653 SLO-Aware Scheduling v1

[§3.1 Eqs. 2–7](https://arxiv.org/html/2504.14966v1#S3.SS1) 的 GG 为达标请求**数**除逐请求端到端时延之和，不是同一墙钟窗口的达标吞吐；聊天同时看 TTFT 与平均 TPOT，代码补全看端到端。按长度拟合处理时间并估计输出长度，由队列预测和搜索联选优先级、批量；多预算会增加搜索、标定与公平成本。[Alg. 1 L29–32](https://arxiv.org/html/2504.14966v1#alg1) 先接受更大 `f`，否则比较 `exp(−(f_new−f)/T) < rand(0,1)`；在 `f_new≤f, T>0` 左侧至少 1，按印刷式不接受不优解。论文叙述与此不合，不替作者改式，也不把测得结果归到该伪码的退火机制。

[§5.1](https://arxiv.org/html/2504.14966v1#S5.SS1) 写默认 Qwen2.5-7B FP16、2×V100 PCIe，两数据源等量抽取、长度小于 2K；关闭调度时连续提交给服务自行组批，开启时组内并发、组间隔 0.1 ms，非同形线上到达对照。[Fig. 7](https://arxiv.org/html/2504.14966v1#S5.F7) 标 A100，§5.2 的 GG 增幅与 6 请求／最大批 4 的轻微反退不择设备归因。Appendix 的 5× SLO 达标率为 32B/LMDeploy/A800、40 请求/最大批 1；31.6% 平均延迟改善为同 engine/设备的 7B、8 请求/最大批 2，是另外一个指标和运行点。**仅报告**：[Ch56 SLO 预算](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算) 已要求 slack、估计误差和保守回退；新混合目标是受限案例，指标、设备与算法矛盾不足以做稳定策略更新。

### New #764 MILS 费用反证 v1

只核 [§§4–5/Tables 1–2](https://arxiv.org/html/2504.15199v1#S4)。作者称用 COCO 2014 验证集的 5,000 张，MILS 分 50×100，初始候选后还有 10 轮，并报告偶发 OOM。MILS / BLIP-2 / GPT-4V 的 CIDEr 为 0.3231/0.8569/0.5917，账单 $291.66/$0.65/$5.41，对应 8×A100 80GB、A10、API。原报时间 116 h 40 m / 31 m 34 s / 6 h 48 m，计时聚合和并发未对齐，不反推卡时、延迟倍率或单位成本。同任务也非等质量、等硬件或同基模型、同候选只改迭代轮次；不能把该账单证明成所有迭代不值、原论文同协议重现，或将无再训练与无推理成本混同。**已有覆盖**：[Ch70 Successful Goal 分母](../../../../../books/part-06-ai-infrastructure/70-cost.md#agent-能耗的分母应是-successful-goal) 已要求把多模型调用、重试、失败和空闲归同一目标；新增仅一组未同条件的账单，保留在报告。

### Cross #833 Optimal Scheduling of Dynamic Transport v1

[§2.3 及 §3](https://arxiv.org/html/2504.14425v1#S3) 固定 `T` 与位移插值 `(1−s) id + s T`，用单调 `τ` 保端点并换时间，速度由 `τ′` 缩放；目标是最小化整个路径的最坏空间 Lipschitz 常数，不是重选 transport map 或路径。主结果限定紧致凸域、`T` 为 `C¹` 自映射、Jacobian 正定且至少一处有非单位特征值。以 [§4.1](https://arxiv.org/html/2504.14425v1#S4.SS1) 及附录 B 的一维高斯宽度比 `a≠1` 为理论例：`τ(t)=(a^t−1)/(a−1)`，压缩在末端放慢、扩张在起点放慢，不能把高斯的无界域当上述紧致域的直接应用。求 schedule 要知道 map 的谱极值；§5 的从估计场学习仍为后续，不证有限模型误差、实际 NFE 或生成质量。**仅报告**：[Ch24 Flow Matching](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向) 已区分数据路径、训练场和数值执行；受限理论例不支持改章节的实际 solver 或训练默认。

### New #649 MoE Parallel Folding v1（仅论文评价）

机制首发排除沿用 [Mencius 实物回执](INDEPENDENT.md#分布式与跨类定点补筛及来源抽检)：[Megatron Core 0.11.0 wheel](https://pypi.org/project/megatron-core/0.11.0/#files) 在北京 03-15 已可证两套 rank 生成器、expert `CP=1` 与同 PP 组；没有把这三项重记于 04-22。作者新增准入判断 `1 + 2 + 2 = 5` 限论文可复查的拓扑和 MFU 对照；不借发布稿补轮子实验，不复跑软件。[§§4.1–4.2/Table 1](https://arxiv.org/html/2504.14960v1#S4.T1) 是 Eos DGX H100/NVLink4、节点间 InfiniBand、BF16、GBS256、capacity factor 1 丢 token；各布局各自择优，不是只改一个开关。MCore→Folding：Mixtral 8x22B 128 卡 46.3→49.3% MFU，Qwen2-57B-A14B 64 卡 35.3→39.0%，均不签同收敛。

[§4.4/Figs. 5–6](https://arxiv.org/html/2504.14960v1#S4.SS4) 给出何时选不同布局的增量：固定 Attention TP4/CP1，再在相同 `EP×ETP` 内比较组合；细粒度 Mixtral 跨过单节点后通信可占该 MoE 层时延 70% 以上，不是完整步时。另一组变 CP 和长度，`CP×EP>8` 时未折叠的 EP all-to-all 可能跨 NVLink 域；不能把 8 当跨集群物理常数。独立分组与拓扑 profile 有放置/搬运成本，须单独验。另读 [§6.1](https://arxiv.org/html/2504.14960v1#S6.SS1)：dropless 8x7B、40B token、TP2/CP2/PP2/EP8/ETP1 对 MCore v0.9 的 loss，非 Table 1 四模型的质量认证。**仅报告**：[Ch40 Sequence/Context Parallel](../../../../../books/part-04-training-system/40-megatron.md#sequence-与-context-parallel-的组合边界) 已要求核 token dispatch 两侧的 tensor ownership 和版本；论文新增的是该硬件上的选型对照，不改 Books 的通用并行合同。
