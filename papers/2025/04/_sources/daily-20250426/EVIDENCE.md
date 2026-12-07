# 2025-04-26 首批作者证据

窗口为北京时间 2025-04-25。只承接 [Mencius 独立准入的八项](INDEPENDENT.md)：五项标准、三项深入。榜位、日期及评分沿用该回执；以下只核精确 v1 的必要一手材料及现有 Books 正文，不核相邻抽样或其他候选。未运行实现或复现实验，未改 Books；Books 处置是作者建议，不是独立正式证据回执、PRE、POST 或日级验收。

## #18 Backslash｜6，标准

- **机制：** [§4.1–4.3](https://arxiv.org/html/2504.16968v1#S4.SS1) 把任务失真与参数可编码性一起优化：率项采用广义高斯导出的幅值幂代理，不把实际码长写进训练梯度；按当前权重估计分布形状，在近零处用平滑项限制梯度。训练后才量化、按频次将离散值映射为索引，再用 Exp-Golomb 编码；与普通训练也经同类编码的对照分开，不把固定长度当作唯一基线。
- **对照及费用：** [Table 4](https://arxiv.org/html/2504.16968v1#S5.T4) 的 BERT-110M 同为 10-bit 固定长度口径，EG 平均码长从 7.31 到 2.64 bits，准确率 93.63% 到 92.59%；Gemma-2B 是 4.45 到 1.16 bits、86.95% 到 85.86%。[§5.3](https://arxiv.org/html/2504.16968v1#S5.SS3) 中 BERT 粗量化步长为 2⁻⁴ 时，两路质量均失效；[Table 6](https://arxiv.org/html/2504.16968v1#S5.T6) 中 L2 码长更短但准确率低于自适应率项，不存在码长单目标获胜。码长不等带映射表、元数据的完整 checkpoint 字节；形状估计、码表/映射、编解码和运行前展开都要另计。这些对照不提供训练峰值、真实解码吞吐或全服务 HBM 改善，也不是从原训练权重到推理结果无损。
- **Books：仅报告。** [Ch28 / TRAIN-PRETRAINING「模型压缩的 Baseline 必须绑定训练预算与可执行粒度」](../../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度) 已有训练时改变目标以影响后续压缩、并将训练质量和 runtime 消费分账。这里新增的是参数率代理→另做熵编码，不是已有剪枝正则；但整件字节、训练成本和实际消费未闭合，不把平均码长对照扩成书稿承诺。

## #25 (Im)possibility of Automated Hallucination Detection｜6，标准，形式条件定点

- **对象与量词：** [§2.1](https://arxiv.org/html/2504.17004v1#S2.SS1) 的真语言 `K` 未知，属于可数候选语言族；能查询任一候选 `L_i` 的成员资格，不等直接查询哪个候选是真实的 `K`。生成集合 `G` 在一次运行中固定，不必属于候选族；每步可对 `G` 做有限次成员查询。检测器只输出集合包含关系 `G ⊆ K` 的一位判断。要求同一检测器对任意 `K`、任意此类 `G`、任意完整正例枚举都在各自某有限时刻后持续正确；结论不提供统一样本上界，也不提供知道已到该时刻的停机证书。
- **正反侧：** [Thm. 2.1、Cor. 2.2](https://arxiv.org/html/2504.17004v1#S2.Thmtheorem1) 将正例条件下的极限检测等价到语言族的极限识别，以 Angluin 的 tell-tale 条件刻画；满足该条件的族可做，不能概括成“只有正例就不可能”。[§3.1](https://arxiv.org/html/2504.17004v1#S3.SS1) 说明仅用前缀一致性不能淘汰真语言的严格超集，反向归约用检测器剔除它们。[Thm. 2.3 与 §3.2](https://arxiv.org/html/2504.17004v1#S3.SS2) 改为最终覆盖整个可数域的带真标签枚举：遇到 `G` 收录的负例即可转为否；没有观察到反例仍不能有限验真。查询、完整枚举和标签正确性是前提与成本，不从少量线上纠错、模型自评或生成能力取得这些前提。 §3.2 另印出 `1{w∈G}=y`，按字面会在 `G` 真包含于 `K` 时把 `K\G` 的正例误判。仅采用正文正确的反例条件：完整真标签枚举中，出现 `G` 内负例才否定，不要求 `G` 覆盖所有正例。
- **Books：仅报告。** [Ch66 / PLATFORM-EVALUATION-SYSTEM「正确性 sensor 的特征不是独立真值」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值) 已区分信号、标签与 Unknown。本文增量是理想 oracle 下对固定集合的形式等价，不是现有评测如何拿到独立真值的新方法；不把它移植成自然语言真假、RLHF 或生产幻觉必然性结论。

## #68 Sailor｜7，深入

- **机制与约束：** [§4.1–4.3](https://arxiv.org/html/2504.17096v1#S4.SS1) 按 GPU 类型采集不同 microbatch、TP 的前后向、更新与内存统计，按不同机器对和消息尺寸实测/拟合链路，不把区内、跨区及不同节点的带宽当一个常量。在候选资源、流水分段与每级 TP/副本上联合搜索：TP 限单节点，DP 同阶段同地域，PP 可过地域；先排一部分 OOM，再以已用资源/剩余层和阶段做动态规划。逐 GPU 而非平均 stage 核峰值；同步 1F1B 在固定全局 batch 下计最慢流水、梯度同步与更新。吞吐与预算有不同目标，GPU 时间和跨区流量分别计价；这是启发式约束下的搜索，不证全局最优或统一收敛快照。
- **实测与反侧：** [§5 开头及 §5.1](https://arxiv.org/html/2504.17096v1#S5.SS1) 明示硬件与模拟混合。OPT-350M 在同构 Grace-Hopper 上平均峰值预测误差 5.56%、运行时间 6%；Titan RTX / RTX 2080 / RTX 3090 异构实机校验迭代时长为 4.5%，不是后续任意计划的误差界。[§5.2.2/Fig. 8](https://arxiv.org/html/2504.17096v1#S5.SS2.SSS2) 中可用 128 A100 + 128 V100 时，OPT-350M 的吞吐方案只用 A100；资源多不一定更快、更便宜。[§5.2.3/Fig. 10](https://arxiv.org/html/2504.17096v1#S5.F10) 是两地区五区 A100 的 OPT-350M 与改为枚举合法同构计划后再做 placement 的 DTFM 对照；Atlas 没有完整端到端对照，不把结果当任意跨区现场收益。
- **代价与回退：** [Table 2](https://arxiv.org/html/2504.17096v1#S5.T2) 的 128 A100 + 384 V100 搜索 17.4 s 是 GPT-Neo-2.7B 该规划实验口径，Metis 300 s 为截断。它不含完整重配。[§4.4](https://arxiv.org/html/2504.17096v1#S4.SS4) 的运行时仍销毁通信组、重分片、重建组并由最近 checkpoint 恢复，新增 worker 还需初始化；进程不退出不等训练不停或无回滚。网络 profile 失准、固定同步目标无法保住或重配净耗过大时，保留已实测的同区/静态同步方案。
- **Books：潜在窄差额，暂不写。** 对比 [Ch36 / TRAIN-DISTRIBUTED-TRAINING「从手写 Plan 到可校准的并行规划器」](../../../../../books/part-04-training-system/36-distributed-training.md#从手写-plan-到可校准的并行规划器) 的 proposal、执行和遥测分权，以及同章「跨地域异构训练要同时平衡 Work 与 Update Meaning」中改变 local work、压缩与聚合含义的分支。Sailor 不必改变全局 batch 或同步更新约定，实际差额是把节点内 TP、区内 DP、跨区 PP 放进同一受成本与峰值约束的计划；若提出书稿，只审这个对照，不重复通用规划器或另建章节。未交 PRE。
- **交独立回读的窄边界：** [§4.2.1 H5/H6](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS1) 把同地域多个可用区折成一个搜索分组，是减少候选的假设，不等同一地域的链路总一致；[§4.2.3](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS3) 为给余下阶段分配钱，先猜本阶段是 straggler，找到方案后核预算，发现另一阶段更慢时再更新余量重算。可采的是有明确区域和分层通信约束的同步计划选项，而不是无损跨区互换、预算最优或单靠试配省去实际训练校验。继续暂缓，不依这两点自行写书。

## #117 MCAF｜5，标准

- **机制：** [§III-B–D](https://arxiv.org/html/2504.17213v1#S3.SS2) 起轮没有已积累的文本上下文，先从聚类中心着手；后续才让 LLM 粗选相关 clip，并在候选内通过图文 token 相似度细找帧。DTE 围绕锚帧分段扩张，补邻域与间隔帧；同一 LLM 生成答案、评置信并重选，置信 ≤2 复查、=3 停止。扩张只能覆盖所选锚点附近，1 FPS（Video-MME 0.5 FPS）初采后未保留的事件、候选区外错失、以及高置信错停仍存在；没有独立置信校准证据。
- **对照及费用：** [Table I](https://arxiv.org/html/2504.17213v1#S4.T1) 作者行印作「CLARF (Ours)」，沿正文称 MCAF，不另造系统。EgoSchema 73.4 对该表最高基线 68.2；IntentQA 73.1 对 72.8，NExT-QA 平均 75.8 对 75.6，并非同样增幅。该表混合不同骨干与 caption 路线，不能把横向差额归一个组件。[Table II](https://arxiv.org/html/2504.17213v1#S4.T2) 去 self-reflection 为 65.3、整套为 73.4；不能视为固定调用预算的纯置信对照。细筛候选数 [Table VI](https://arxiv.org/html/2504.17213v1#S4.T6) 从 30 到 90、得分 70.6 到 73.4；候选编码、额外帧的 caption、LLM 多轮均付费，caption 并行不等完整延迟或并发 SLO 已验，[§V](https://arxiv.org/html/2504.17213v1#S5) 自列长视频处理延迟。
- **Books：已有覆盖，不写。** [Ch23 / MULTIMODAL-REPRESENTATION「长视频从固定输入窗口走向可回读的视觉记忆」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频从固定输入窗口走向可回读的视觉记忆) 的 SpecTemp 段已有 coarse region→密读→再决定、错首区漏证据、停止信号不作事实证书与全帧费。MCAF 将选择/置信交给同一 LLM 并采用间隔扩张；没有固定预算校准或可恢复历史的新保障，保为该机制的报告内实证。

## #228 HMI｜6，标准

- **机制：** [§3.1–3.2、§5](https://arxiv.org/html/2504.17449v1#S3.SS1) 的共同上层、领域与任务参数不是三份完整模型。hBERT 冻结高层对低层做领域继续预训练，将低层定长 n-gram 的近似激活物化为 PLOT，领域表缺项回 root，再缺回较短 n-gram；任务侧用高层 adapter、按已选 hPLM 从主存换入，和骨干共享分开。定长局部激活不同于原模型全上下文的真实低层输出。[§7.6](https://arxiv.org/html/2504.17449v1#S7.SS6) 的 hGPT 使用因果窗口、OPT-125M；LLaMA-3.1-8B 的层适配试验不是 8B HMI 服务部署。
- **对照及费用：** [§7.1、Table 2](https://arxiv.org/html/2504.17449v1#S7.T2) 为 16 GB Quadro P5000、主存 312 GB 的实验；万租户 hBERT 由所列任务按数据集大小分配并有放回抽样构造，hBERT 有 162 MB 基础 GPU 参数，3 MB 的实例参数按表星号可放主存。万实例服务规模不等同时常驻或万并发；[Table 3](https://arxiv.org/html/2504.17449v1#S7.T3) 全数据任务 hBERT 0.7929 对 BERT-dedicated 0.8034，ACL-ARC 0.6547 对 0.7266，不许称等质量。领域预训/物化、CPU 查表、主存/SSD、adapter PCIe 换入和 pipeline 需计；[§7.7/Table 5](https://arxiv.org/html/2504.17449v1#S7.T5) 有空间/质量取舍，不由论文分布声称线上 P99 或孤立租户权益。
- **Books：仅报告。** [Ch71 / PLATFORM-MULTI-TENANT「Serving 与 Cache 隔离」](../../../../../books/part-06-ai-infrastructure/71-multi-tenant.md#serving-与-cache-隔离) 已明确共享 weights/adapter 与 model/tokenizer/adapter identity，且内容可复用不等使用授权。HMI 的领域近似表与私有任务 adapter 共驻是特定构造；实际服务仍需将领域/根版本、tokenizer、任务 adapter 与 tenant 权限分别绑定。原件未验证授权或任意模型等价，无需把这一负载固化成共用默认。

## #283 L3 DIMM-PIM｜6，标准

- **机制：** [§3、§4.1–4.2](https://arxiv.org/html/2504.17584v1#S3) 把权重、QKV 投影、prefill attention 和后续 dense 计算留给 GPU，把 decode MHA 的 KV 与计算移到 PIM 主存。K score 与 V context 归约轴不同，用不同 bank 布局；设备间 decode QKV、attention 结果仍过 PCIe。[§5.1–5.2](https://arxiv.org/html/2504.17584v1#S5.SS1) 用 rankset 让传输与其他组 PIM 计算并行，延后不在当步依赖链上的 prefill KV 传输，借跨子批调度与切分长 prefill 对齐 GPU/PIM 工作。不是所有 PCIe 流量消失或所有形状都能填满流水。
- **对照及费用：** [§6.1–6.2/Figs. 8–9](https://arxiv.org/html/2504.17584v1#S6.SS1) 是 DGX-A100 参数上的 DRAMSim3/AttAcc 扩展及真实请求 trace，每次抽 1,000 条、按生成 token/总时长算吞吐；RTL 面积/功耗用 28 nm 综合估计，不是 DIMM-PIM 实机。最高 6.1× 的分母是所建模 HBM-PIM 对照；GPT-175B/OpenR1 下只把容量或带宽增 8 倍，吞吐分别仅 1.6×、1.1×，同增为 5.1×。[§6.3/Fig. 11](https://arxiv.org/html/2504.17584v1#S6.SS3) 延迟对照还给 GPU 无限 HBM、比的是固定 6K decode TBT，不是在线 TTFT。布局转换、rankset 硬件、PCIe/主存协议、调度预测和容量/功耗都要核；GQA/MQA 改变共享 KV 头、访问与并行压力，不由所测 MHA 结果直接折算。
- **Books：已有覆盖，不写。** [Ch54 / INFER-GPU-MEMORY「从单设备 HBM 到异构近数据与池化状态」](../../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态) 已把分离的内存工作移到近数据端，并要求给容量、可兑现带宽、重叠与全链验证分别记账。L3 的新增实现点是 decode MHA 的 K/V 双映射和 rankset 跨设备 overlap；该模拟/综合证据不足以改变既有板级选择及验收，放日报而非替换章节。

## #326 Energy Considerations of LLM Inference｜7，深入

- **计量和工作负载：** [§2 Performance Measures](https://arxiv.org/html/2504.17674v1#S2.SS0.SSS0.Px6) 中 CodeCarbon 通过 NVML 量 GPU 能量/功率，预热后以三次均值报延迟、吞吐和能量，一般 1,024 样本（大于 256 的 batch 用 4,096 后归一）。A100 80GB PCIe、A6000、A6000 Ada 是不同硬件工作点，不能互代。[§4.1–4.2](https://arxiv.org/html/2504.17674v1#S4.SS1) 先联合按输入/输出长度上取桶，再用该硬件/后端的满批能量乘桶的请求数/批容量；排除输入 >8K 与输出 >512，不保原到达顺序、尾部、队列、末批真实利用率或同 SLO。额定 TDP/峰值 FLOPS 乘估计计算量是理想化参照，不是设备遥测或物理下界证明。
- **反侧与分母：** [Fig. 3 与 §3.2](https://arxiv.org/html/2504.17674v1#S2.F3) 中小 batch 用 speculative 的 GPU 能量可能下降，但 batch=128 报比自回归高 25.65%，draft/验证开销不能省掉。另一个独立反侧是 [Fig. 6 与 §3.4](https://arxiv.org/html/2504.17674v1#S3.F6)：Llama-3.1 8B 单批，2/4 GPU 相对单 GPU 缩短延迟 40.16%/61.34%，总 GPU 能量却涨 29.3%/55.23%。真实 trace 的 [Table 4](https://arxiv.org/html/2504.17674v1#S4.T4) 数字是离线估计偏离理论值的百分数，不直接当 vLLM 相对 PyTorch 的节省百分点。[Appendix D](https://arxiv.org/html/2504.17674v1#A4) 的局部 online batching 对照不让上述 trace 估算变成线上同 SLO 回放；亦未覆盖动态调频、GPU 功率 cap 管理、CPU/DRAM/盘、设施或生命周期能耗。工程上应固定模型/质量、到达与 SLO 后同时量全部所用卡和主机；不把更低单卡功率、较短秒数或最高离线收益当整机绿色结论。
- **Books：已有覆盖，不写。** [Ch70 / PLATFORM-COST「Utilization 应由实际负载推出，而不是由计算器假定」](../../../../../books/part-06-ai-infrastructure/70-cost.md#utilization-应由实际负载推出而不是由计算器假定) 已要求实际 arrivals、联合负载、SLO 与 busy/idle；同章「Agent 能耗的分母应是 Successful Goal」后还明确 GPU-only 与整机的测量边界。本文可作为固定 GPU 边界下的反例，但长度桶的离线满批不能替换实时成本模型；不从它新增调度/电源策略承诺。

## #367 The Sparse Frontier｜7，深入

- **阶段限定的 isoFLOPS：** [§3.1–3.4、§4.1/Fig. 2](https://arxiv.org/html/2504.17768v1#S4.SS1) 在 Qwen2.5 7B/14B/32B/72B、BF16 vLLM 上，只换 attention，任务 9 个（自然 QA、合成 RULER、半合成故事），每配置 100 样本、16K–128K。Prefill 对照用 Vertical-Slash，decode 用 Quest：32K 下即使每阶段试到 20×，例如 14B 与 7B 的 FLOP 区间仍不相交；128K 才见更大稀疏超过较小 dense 的等计算交叉。该 prefill 曲线的 5–15× 在前沿、20× 掉出；decode 仍可容部分 20×。不是“达到 128K 就切”或两阶段一起可取同一压缩率。
- **反侧和统计：** 128K Quest 的 7B 聚合分从 dense 的 0.29 到 20× 的 0.06，32B/72B 在该比较中差距小于 0.05。[§4.2/Fig. 3](https://arxiv.org/html/2504.17768v1#S4.SS2) 用单尾 Welch t 检验 p<0.05 判下降并排除近随机（<0.05）切片；几乎每配置仍有一任务容许比率低于 5×，未检出下降不等于证明等效，更不保证逐样本保持。[§4.3.2](https://arxiv.org/html/2504.17768v1#S4.SS3.SSS2) 聚合/多跳与局部检索不是同一能力；[§4.4/Table 4](https://arxiv.org/html/2504.17768v1#S4.T4) 对 task-intercept 的 log-linear fit 沿单轴留最大值外推，Story Multi-hop 在压缩轴两阶段均表现不佳，prefill 长度轴也不可靠。不能由合成检索或平均拟合推出真实长文、开放生成与跨族的阈值。
- **读集与成本：** [§2.4](https://arxiv.org/html/2504.17768v1#S2.SS4) Quest 保完整 KV，通过 page summary 按步选读；SnapKV 型预先驱逐无同样可恢复性，少读不等少驻留。[Appendix D](https://arxiv.org/html/2504.17768v1#A4) 同时估 attention、MLP/embedding/logits 和两路 importance/indexing FLOPs，decode 点是单个新 token 的计算，不是完整生成时延。仍须另算权重与完整 KV 驻留、实际页读/搬运、选择器延迟和目标硬件 kernel/SLO；相同 FLOP 不构成等显存、等墙钟或等能耗。
- **Books：潜在窄差额，暂不写。** 对比 [Ch22 / MODEL-LONG-CONTEXT「保留可寻址历史：从访问图约束到稀疏选择」](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择) 已有读取边/状态容量分责及跨文档/多关系反侧；不重写这两点。实际新增是固定总 FLOP 时模型参数量与保留边的交叉依赖上下文长度和阶段，且选择成本须进入分母；若入书仅考虑这个准则，保 32K 和任务反侧，不把硬件账复制进 Ch45。未交 PRE。
- **交独立回读的窄边界：** [§4.1/Fig. 2](https://arxiv.org/html/2504.17768v1#S4.SS1)正文有 `32–64k` 的概括，但此图直接比较 32K（计算区间不相交）和 128K（出现交叉），不从概括读出通用切换阈值。32K 时非注意力组件占成本、增大模型不靠继续删边补回；128K 的模型大小与稀疏度交叉也仍要分 prefill/decode，保留高压缩退步和读集选择的 FLOPs。此处的新增命题不是 Ch22 已有的“少读不等少驻留”，也不是生产时延优越；先由非作者判是否值得窄 PRE。
