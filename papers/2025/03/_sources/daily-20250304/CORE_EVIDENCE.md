# 2025-03-04 Daily：首批精确 v1 证据

本窗 2025-03-03（北京时间）；首批准入见独立复核者的 [§2 校准](INDEPENDENT.md#2-已保存的首批准入校准)。此处是作者证据审阅与拟案，不替代独立证据/Books 复核。无生产、代码复现或跨条件性能保证。

## TeleRAG：候选集合依旧由真实查询决定

[arXiv v1 §3.2–3.3、§4.1–4.4、§5.2–5.4](https://arxiv.org/html/2502.20969v1)。旧路径 CPU 能容纳完整 IVF index，但向量扫描慢；等最终查询后才 GPU fetch 会让 PCIe 传输进入串行关键路径。以改写前 query 计算 centroid 近邻，用 pre-retrieval LLM 生成窗口预取簇；实际查询依其自己的 nprobe 定义候选簇，重合簇 GPU 查、miss 簇 CPU 查，传小得多的距离标量到 GPU 合并排序。两者并不把近邻预测变成检索真值，也不宣称 IVF 对全量精确搜索无误差。按字节而不是簇数预算，避免 skew；上一轮同查询可增量补足，新请求清空。§4.3 预取上限还受 GPU 空闲容量约束；用样本均值确定重叠时间只是静态近似，等式记账依赖带宽、miss 曲线和 CPU 仍为瓶颈。

§5 Table 2–5/Figs. 8–11：三套 QA、六条 RAG 流程，4090（24 GB）/H100（80 GB），Llama 3.2-3B、3-8B、2-13B，SGLang 加 FAISS CPU 作为基线。§5.2 有一处 Server GPU/显存文句与 Table 3、Figure 8 自相矛盾；采用相互一致的 Table 3/Fig. 8 绑定条件。记录 GPT-3.5-Turbo 各阶段文本再按固定阶段长度计时；nprobe=128/256/512 时跨设置的平均端到端改善 1.21/1.41/1.72×，不是每负载都 1.72×。Short-output pipeline 中 v1 记录两例 generation slowdown 28%、20%，即使整条管线仍收益；较小驻留预算也会让 CPU miss 主导。未披露可用于统一外推的计算精度、固定输入/输出长度、服务并发和尾延迟 SLO；单次/批次检索现象不支持生产 P99。

窄拟案：`AGENT-RAG`（Ch76）[检索数据面相邻段](../../../../../books/part-07-agent/76-rag.md#ssd-检索可以先分开图导航与向量读取)已有按**已确定** IVF 簇重合对请求组批/预取的论点；这里是同一次请求的**改写尚未完成**、投机预取且真实查询掌握查哪些簇。只补「预测只决定驻留，miss 回退并按真实集合合并」及字节/时间/干扰三边界。短生成、低簇重合或显存压力时保留 CPU/同步检索。

## ByteScale：同一步内按样本改变 attention peer 集合

[arXiv v1 §3–5、§8、Figs. 8–13/17–21](https://arxiv.org/html/2502.21231v1)。等 token packing 只能近似对齐激活与线性项；attention 负载由各子序列长度平方影响，静态 DP×CP mesh 又会让短样本承受无关通信。HDP 将样本分给所需最小 peer 集，短样本本地算、长样本分片并在全局 group 上做变长 P2P，避免按样本新建 NCCL communicator。参数/梯度的 DP 所有权与 token-level 归约不变：局部 token 贡献全局归约、按真实 token 分母归一，不表示浮点逐位等价。CPU offload 用独立拷贝流并以 microbatch 粒度选择比率，以主机链路和内存换更少 CP ranks；再按 FLOP 与 PP pipeline 条件分配 microbatch，而不是强制每 rank 同个数。

§8 同 MegaScale 比较 static DP/CP（含 packed dist-attn 优化）、naive HDP 和 balanced HDP，固定 TP/PP 与 `HDP=DP×CP`；LLaMA 7/13/30/70B、Mistral 8×7B/8×22B，在 GitHub 与内部 Byted 的 256K–2048K 截断长度上按训练 step 统计 tokens/s。Fig. 17 的 7.89× 是最大值；同 2M GitHub 切片 PP 分支仅 3.42–4.28×，不能当统一结果。Figs. 18–20 分别可见 naive 去掉冗余通讯但仍存在 rank 尾部等待、balanced 缩小差异；Fig. 21 的 64K full offload 不能完全重叠，不能把 CPU offload 当免费普适。作者生产集群规模不等于所有单个 cell 均有相同 GPU 数；不从吞吐推出同时间收敛或通用集群盈利，未逐项核生产拓扑、精度与复现实测。

窄拟案：`TRAIN-DISTRIBUTED-TRAINING`（Ch36）[等 Token Packing 与 Workload Pool](../../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool)已有固定大小 pool 和按 tile 重排，[Variable-length Batch](../../../../../books/part-04-training-system/36-distributed-training.md#variable-length-batch-让并行计划成为-runtime-state)已有跨 batch 选择合法 plan；此处只补同 batch 的可变 peer 集及「共享 communicator、不同 P2P 计划、相同全局梯度身份」的对照，不重复 packing/offload 的通则。

## Training LLMs with MXFP4：反传估计器和速度代理分开

[arXiv v1 §3.1–3.2、Algorithms 2–3、§4.1–4.2/Table 2–5](https://arxiv.org/html/2502.20586v1)。前向 BF16，decoder linear 的输入梯度和权重梯度用纯 MXFP4 operand GEMMs；保留 FP32 master weights。处理 bias 与 variance 是两步：输入先缩放以避免截断，独立 dither 的随机舍入给缩放后的无偏估计，再补偿乘积缩放；公共块尺度仍使离群元素放大估计方差，所以收缩轴两端用同一正交随机 Hadamard，乘积的精确内积在量化前不变。Theorem 3.2 的方差界依赖条件和范数的变化，不等同优化轨迹或未见模型的确定性收敛保证，RHT 仍有高精度操作与 IO。

GPT 345M/1.3B/6.7B 的 BF16-forward 对照和 GPT-1.3B 210B token 延长实验支持在其训练条件下 RHT+SR 组合缩小 gap；不能把单独无偏或只加 RHT 当所有长训已验证。§4.2 明确作者未获得原生 FP4 硬件：H100 是 FP8 GEMM+RHT overhead，A100 是 70B 单 decoder layer 用 INT4/INT8 代理（FP16 forward，4×4K，FlashAttention 2、CUTLASS，无 CUDA graphs），Trainium 1 测 FP32→BF16 SR overhead。不能将代理或反传估算写作 Blackwell MXFP4 实机或全训练端到端 speedup。

`TRAIN-PRETRAINING`（Ch28）[低比特 Training Graph](../../../../../books/part-04-training-system/28-pretraining.md#低比特-training-graph无偏不等于免费)已承载 SR、旋转/重缩放和「无偏不保证终局/免费」；不需要重写机制。可在独立核完 v1 日期后只追加早期证据 provenance，注明前向 BF16 与计时代理；不重复增章。按需 AISTATS 论坛验证页未获得更早公开的证据；[PMLR 正式档](https://proceedings.mlr.press/v258/tseng25a.html)为更晚会议出版。

## CODI：标准审阅，连续步仍然花前向时间

[arXiv v1 §3.1–3.4、§4.1–4.3/Tables 1–3](https://arxiv.org/html/2502.21074v1)。共享模型在显式 teacher 和连续 student 两路训练，回答前对应位置做层级 L1 蒸馏；student 取上一步隐藏状态投影并递推。去掉 L1 的 GPT-2 GSM8k 消融显著退化，独立 teacher 加多任务能恢复大部分结果，故不能将增益简单归为共享权重；GSM8k 等四个数学集没有证明通用复杂推理、按质可比的全部任务或隐藏轨迹忠实可审计。Table 2 在 A100、batch 1 的 GSM8k 实验中 CODI 比显式 CoT 快，但比 No-CoT 慢；连续思路仍串行，作者数的 CoT token 也不是生产 KV 成本、并发或 SLO。保持仅报告：局部标准证据不要求改 `TRAIN-SFT` 的方法主线。

## ECLeKTic：标准审阅，两个分母要同时看

[arXiv v1 §3.1–3.3、§4.1/Table 2、§4.3](https://arxiv.org/html/2502.21228v1)。用 12 语 Wikipedia 的源语言独有文章构造闭卷 QA 配对；overall 要求源、目标同答对，transfer 只在源答对的子集计算，因此弱模型可能以很小的分母取高 transfer；不能用单一条件分数排序。v1 八模型零样本，Gemini 2.0 Flash 做 judge（可访问判题上下文，而被测模型闭卷）；Wikipedia 是否有条目不是模型语种训练暴露的 ground truth、独立翻译难度也可能混杂。§4.1 Table 2 与同节正文的 Gemini 2.0 Pro overall 数字不一致，不采用该单值；不把 04-02 官方博客的新模型数字倒填。保持已有覆盖：`PLATFORM-EVALUATION-SYSTEM`（Ch66）[多语与风格评价](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多语与风格评价要区分内容保持形式控制和迁移增益)已有逐题源/目标配对、显式分母、难度与 proxy 的分析，现有 HAT 还解释了按各模型源语成功率加权的偏差。
