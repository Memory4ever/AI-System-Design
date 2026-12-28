# Ch42–64｜一个请求从首次计算到有权接流量

先读 [Ch41](../../../books/part-04-training-system/41-deepspeed.md) 交出的产物，再追踪同一请求。假定每次前向都成功，普通自回归，未共享的稠密 KV；改变这些假设时，要先说明哪笔账不再成立。L 是本轮章节行号，定位以旁边的例子或节名为准。逐章核主论证、相关例子与末注，新增导读按所述命题查原始资料；不是全量版本审计。下列数值除指明复读原例外都是教学设定。

- **时间账**：Ch42 → 43 → 44 → 54 → 45。一个请求有 4 个输入、3 个可见输出。先标出每次前向消费什么，再估每步触及的字节；最后才判断需要算力还是带宽。
- **共享账**：Ch46 → 47 → 49 → 50/51 → 48。第二个请求共享前缀但更早退出。画出每轮活跃序列、各自逻辑长度、物理页和真正可见的输出。再让一次推测失败，确认哪项状态能回收。
- **集群账**：Ch52 → 55 → 56 → 53 → 57–64 → [Ch65](../../../books/part-06-ai-infrastructure/65-kai-scheduler.md)。有前缀的远端排队更久；版本更新时它还可能无资格服务。先剔除不合法选择，再比较排队、重算和搬运。路径为阅读建议，不改章序。

## 一次前向，到底少做了什么

### Ch42 [推理到底发生了什么](../../../books/part-05-inference-system/42-what-happens-during-inference.md)

**保留**　L223–271「指标必须绑定时间边界」已经区分请求抵达、首个可见输出、最后输出与释放，并以 120/140/160/420 ms 暴露均值盲点。让读者从时间戳还原 100 ms 平均间隔和 260 ms 最大间隔，再把输出改成一个 token：不能把无定义的间隔记为零。Ch56 消费同一请求上的联合达标条件，Ch70 再决定看哪组分位数。

### Ch43 [Prefill](../../../books/part-05-inference-system/43-prefill.md)

**保留**　L69–88 的 shape 例子已把产生第一个输出和把它写成下一轮输入分开。4 个输入的稠密因果可见对为 10；若前 2 个位置已有合法 KV，仅处理后 2 个位置时还要访问 3+4=7 对。要求区分逻辑可见对、实际 tile 计算和线性层算量；若缓存位置编码不兼容，不能按 7 对计。这个反例比另写一节注意力历史更有用。

### Ch44 [Decode](../../../books/part-05-inference-system/44-decode.md)

**补推导**　L125–146 对单个投影已给出权重仅读一次时的强度 `2R/b`，且明确忽略 KV。下一步不是为该投影硬加注意力流量，而是把核算范围扩大到同一轮的整段算子：固定上下文和形状，每请求做 f FLOP、另读写 k 字节，全批可共享 W 字节。则理想强度为 `Rf/(W+Rk)`。

接 Ch54 的分界 r（FLOP/byte）。只有 `f > rk` 时，才可能在 `R ≥ rW/(f−rk)` 达到或超过分界；等号只表示两条理想时间下界相同，不证明实际瓶颈已切换。否则再加请求也不够。假设 W>0、带宽层级一致，忽略反复取权重和重叠损失。检验：给出一组能跨界但先耗尽显存的配置；延长上下文时重算 f 与 k。可对读 [Pope 等，2022，摘要](https://arxiv.org/abs/2211.05102) 的批量、时延和分片选择；上式为教学模型，不是该文性能预测。

### Ch45 [为什么 KV Cache 能提速](../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)

**跨章串读**　L58–81 已按各序列长度推容量，L628–638 分清少读、少留和卸载。让 [Ch19](../../../books/part-02-model/19-kv-cache.md) 交出可复用条件，[Ch15](../../../books/part-02-model/15-multi-head-attention.md) 交出 KV 头数，Ch45 负责存活量，Ch47 再计实际占页。已有 [Shazeer，2019，MQA](https://arxiv.org/abs/1911.02150)（L2662）：共享写入头与减少解码带宽需求有关，不推出计算或端到端时延等比下降。检验：两个请求共享祖先页，取消一个后逻辑量、引用数与可用页分别改变多少？

### Ch46 [Continuous Batching](../../../books/part-05-inference-system/46-continuous-batching.md)

**补演进**　L16–34、55–73 的 A/B/C 例子已有空槽与混合批，L71 已讲线性层与注意力的不同处理，L353、363 已引 Orca。建议在算完空槽后并排画两张图：哪些请求可以在下一轮加入；哪些算子可以把不同长度的 token 放入同一次执行。前者改变成员，后者改变执行形状，不能从前者推出后者。

对读 [Clipper，2017](https://www.usenix.org/conference/nsdi17/technical-sessions/presentation/crankshaw) 的预测批处理与 [Orca，2022，图 5](https://www.usenix.org/system/files/osdi22-yu.pdf#page=7) 的选择性组批。不是说前者直接演化为后者。检验：所有请求都只需一次前向时，哪项自由度失去价值？变长历史下，合并投影为何不允许注意力跨请求互看？

### Ch47 [PagedAttention](../../../books/part-05-inference-system/47-pagedattention.md)

**保留**　L55–85、117–129 的 10 token、每页 4 槽和位置 9 的映射已经足够。用同一例子分别删最后一个、最后两个 token：空槽增加不等于整页可归还，还要核引用与在途读者。对读 [PagedAttention，2023](https://arxiv.org/abs/2309.06180) 只作现代落点；页表是可复用的间接寻址思想，不等于 GPU 在这里依赖操作系统换页。

### Ch48 [Speculative Decoding](../../../books/part-05-inference-system/48-speculative-decoding.md)

**补演进**　L96–132 的二点分布、L205 的盈亏和 L1062 附近的状态边界应保留。先问“并行多猜几个 token，究竟要保持什么？”对读 [Stern 等，2018，严格块验证](https://arxiv.org/pdf/1811.03115#page=2) 和 [Leviathan 等，2022 年预印本](https://arxiv.org/pdf/2211.17192#page=7)（L1628）。前者可用最长匹配前缀保留贪心结果；要保留采样分布，拒绝时还得把概率质量补到少提议的事件。

检验：目标 (0.6, 0.4)，草稿 (0.8, 0.2)，两个 argmax 一致。若总放行就多出 0.2 的第一类质量。问这 0.2 去哪、拒绝后哪段 KV 不能提交。Ch20 定义目标策略，Ch48 只验证怎样等价地执行它。

## 把执行、资源与排队分开算

### Ch49 [高性能 GPU 推理执行：以 TensorRT-LLM 为例](../../../books/part-05-inference-system/49-tensorrt-llm.md)

**补出处**　L1555–1569 已有局部最大值、分母和加权和的合并推导，L2501 有 Amdahl，L4667 已引 [FlashAttention，2022](https://arxiv.org/abs/2205.14135)。最小补法：在分块合并前标出 [Milakov 与 Gimelshein，2018，算法 3](https://arxiv.org/pdf/1805.02867#page=3) 只需在线维护最大值与归一因子；注意力还必须重缩放对 V 的累加量，减少跨层级搬运还要安排分块及驻留。检验：换块顺序，在实数下答案是否相等？在有限精度下是否逐位相同？仅改归一公式会自动减少 HBM 流量吗？

### Ch50 [LLM Serving Engine：以 vLLM 为例](../../../books/part-05-inference-system/50-vllm.md)

**保留**　L128–140 顺着一次 engine step 追踪输入和输出，L315–325 提醒异步元数据不能当作当前已提交的状态。对同一请求在下发后、回传前取消，让读者分别给出“结果可见”“下一轮可调度”“页可复用”的判断；没有在途使用时哪个等待可省？这比重写 Ch46 的调度史更能检验运行时责任。

### Ch51 [结构化生成 Runtime：以 SGLang 为例](../../../books/part-05-inference-system/51-sglang.md)

**保留**　L68–89 的 2130→1130 位置、压缩边拆分与引用保护已能回答节省了哪次计算。L192 一带再问输出是否合法。令两个分支 token 前缀相同，但生效的 adapter 不同或仅输出文法不同，分别判断 KV 能否沿用、文法状态能否沿用；计算位置差不是时延加速比。

### Ch52 [分布式推理 Runtime：以 Dynamo 为例](../../../books/part-05-inference-system/52-dynamo.md)

**补推导**　L272–287 已写 10 秒观测、60 秒启动造成的重复扩容风险。用六步表补反馈延迟：固定同质请求、不丢弃，`Q(t+1)=max(0,Q(t)+A(t)−X(t))`；A 是步初新到达，X 是本步可服务上限，未就绪副本不计入 X，但下一次扩容决策要看在途数量与预计就绪时刻。

从空队列开始，每步到 12、能处理 10，六步后积压 12。新容量把 X 提到 12 后，积压不会自动消失。把第二步以后的到达改成 8，再问是否仍要扩容。不能仅凭瞬时队长或固定冷却时间选策略；异长请求应换成工作量估计。

### Ch53 [LLM Serving 声明式拓扑：以 KServe 为例](../../../books/part-05-inference-system/53-kserve-llm.md)

**跨章串读**　L98 区分 KV 事件与真正的数据传输，L133–142 已示范“4 张 GPU”不是“4 个可接流量的端点”。让读者把拓扑中可协同的一组实例交给 Ch61 检查目标版本与就绪条件。若只有缓存目录命中、传输未完成，能否计作热启动？若同卡完成两阶段，哪些交接消失、哪些可用性判断仍在？

### Ch54 [GPU Memory](../../../books/part-05-inference-system/54-gpu-memory.md)

**补出处**　L20、259–269 已有 `max(F/P, D/B)` 理想时间下界。对应 [Williams、Waterman、Patterson，Roofline，2009](https://escholarship.org/uc/item/78h8v7mr) 的强度视角：把同一组变量除回吞吐，得 `min(P, B·F/D)` 上界；在这里定义 Ch44 用的 `r=P/B`。不要把理论与实测带宽混搭成实测拐点。检验：缓存命中改变了哪一级 D？若小矩阵并行度不够，为什么距两条上界都远？

### Ch55 [PD 分离](../../../books/part-05-inference-system/55-pd-disaggregation.md)

**跨章串读**　L100–145 已有 1 GiB、100 GiB/s 与节省 15 ms 的比较；接 Ch52 L121–129 的排队差值，统一到同一请求的关键路径。100 GiB/s 下裸传输约 10 ms，降至 50 GiB/s 则约 20 ms。无重叠时结论可翻转；有重叠时只能计暴露时间。问：只返回一个 token 是否仍有后续 Decode 可供摊销？不能把峰值链路速率当多租户下实测值。

### Ch56 [推理调度](../../../books/part-05-inference-system/56-inference-scheduling.md)

**补推导**　L47–80 已讲目标函数，L784–786 已限定 M/G/1。缺口是解释二阶矩从何而来：长作业被随机到达撞上的机会更大。一次长 S 的服务在“正在服务的作业还需多久完成”这条曲线下（空闲取零，不含排队者）留下 `S²/2` 的面积。稳定泊松到达、独立同分布服务、单机非抢占 FIFO、二阶矩有限时，时间平均剩余量是 `λE[S²]/2`，到达所见平均与之相同；再加队里尚未开工者的平均工作 `λWq E[S]`，解出原式。参见 [MIT Modiano，讲义第 5–7 页](https://web.mit.edu/modiano/www/6.263/lec8.pdf#page=5)；[Little，1961](https://pubsonline.informs.org/doi/10.1287/opre.9.3.383) 用于同一边界的流量恒等式，不是整个等待公式的出处。

检验：每秒到达 0.5，服务恒为 1 秒或等概率 0.5/1.5 秒，平均排队分别 0.5/0.625 秒；连同服务，平均系统内分别 0.75/0.8125 个请求。再对读 [Clockwork，2020](https://www.usenix.org/conference/osdi20/presentation/gujarati)：执行可预测不保证外部到达可预测。连续组批会耦合服务时间，不能把这一算例外推到其 P99。

## 从产物身份到能否接流量

### Ch57 [什么是 AI Platform](../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md)

**跨章串读**　L44、79–96 已用 R2 分开控制、加载、实际生效与请求观测。回读 [Ch09](../../../books/part-01-worldview/09-ai-system-evolution.md) L78、267–268 的 [Hidden Technical Debt，2015](https://research.google/pubs/hidden-technical-debt-in-machine-learning-systems/) 与 [TFX，2017](https://research.google/pubs/tfx-a-tensorflow-based-production-scale-machine-learning-platform/)：前者诊断依赖和反馈风险，后者给出生产流水线实例，不是三平面划分的直接证明。检验：R2 已加载但证据中全部请求仍是 R1，缺哪个观测？离线单次训练还需要哪部分证据？

### Ch58 [组合式 ML Platform：以 Kubeflow 为例](../../../books/part-06-ai-infrastructure/58-kubeflow.md)

**保留**　L46–65 的旧观察与新尝试竞态已有具体写入者，L98–102 把 notebook 与可重跑执行分开。对照 [Chubby，2006](https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/) 的粗粒度锁问题，只借“过期持有者”作思考，不声称 Kubeflow 依赖它。让旧执行者在新尝试启动后恢复，若下游只校验资源名称而不验代次，哪次写仍可能成功？若只读不可变对象，风险有何不同？

### Ch59 [Model Registry](../../../books/part-06-ai-infrastructure/59-model-registry.md)

**补出处**　优先纠错。L403 “ML Metadata paper” 指向 [arXiv:2010.03067](https://arxiv.org/abs/2010.03067)，题名和摘要均研究材料异质结构中的等离激元，不能为模型元数据作证。保留 L59、106–123、302 对身份与谱系的区分。回查原命题：若只说明执行与产物的输入输出关系，用 [ML Metadata 官方文档](https://www.tensorflow.org/tfx/guide/mlmd) 的 Execution、Artifact、Event，标作工程文档；若声称某篇历史论文首创，另找该论文，未定位前不保留这层归因。不得把旧编号改个题名继续用。

检验：给两个同名版本、不同制品摘要的对象，能否从一次执行回溯实际输入输出？哪些发布授权信息不能由这张图推出？修复时检查源注和所有入站引用，不能改历史事件日期。

### Ch60 [Training Operator](../../../books/part-06-ai-infrastructure/60-training-operator.md)

**跨章串读**　L71、152–162 有半写 checkpoint 与后继尝试。让 [Ch35](../../../books/part-04-training-system/35-checkpoint.md) 规定恢复所需状态、Ch58 识别有效尝试，Ch60 决定失败后谁能发布完整结果。向 Ch59 移交时先问：只有最新文件名、没有完整性证据，能否把它提升为新产物？若只是为了推理，优化器状态缺失和权重缺失是否等价？

### Ch61 [模型服务声明式控制面：以 KServe 为例](../../../books/part-06-ai-infrastructure/61-kserve.md)

**补演进**　L122–136、154 已区分目标、实际配置及观测。参照 [TensorFlow-Serving，2017 预印本，§2.1.1–2.1.2](https://arxiv.org/pdf/1712.06139#page=4)，把内存优先与可用性优先的装卸顺序放在流量切换前。两个版本各要 6 单位、只有 10，单实例不能同时装下；给到 12 也不代表入口已经把流量切过来。何时允许先卸再装，何时必须借别处容量？这是相同约束下的对照，不推断 KServe 继承了其实现。

### Ch62 [Gateway](../../../books/part-06-ai-infrastructure/62-gateway.md)

**保留**　L111–117 已区分未发出、结果未知和已部分送达。将 [The Tail at Scale，2013](https://research.google/pubs/the-tail-at-scale/) 的尾延迟动机与 [Ch81](../../../books/part-07-agent/81-workflow.md) 的效果提交对读：并发副本可缩短等待读数，不授予重复扣费的权力。把只读预测换成已向客户端输出一段文本的流，再换成外部写入，三次分别指出哪个边界必须去重或停止重试。

### Ch63 [GPU Scheduler](../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)

**补演进**　L134–144 已用 16 GPU、200 CPU 算出 A/B 主导份额 0.5/0.8，L142 已有异构速率例，L490 已引 [DRF，2011](https://www.usenix.org/conference/nsdi11/dominant-resource-fairness-fair-allocation-multiple-resource-types)。在异构调度例旁补 [Gavel，2020](https://www.usenix.org/conference/osdi20/presentation/narayanan-deepak) 的有效吞吐视角：资源份额衡量占用，不直接给每种作业在每张卡上的进度。

检验：A 在 X/Y 上每秒完成 8/4 个本作业样本，B 为 2/6。各分一张卡的两个方案，哪个让两者都更快？若 B 在 X/Y 变为 8/2，就不再有同样的支配关系。不要直接相加不同任务的样本数；公平目标、迁移损失和容量约束仍须单列。

### Ch64 [Gang 与队列调度：以 Volcano 为例](../../../books/part-06-ai-infrastructure/64-volcano.md)

**保留**　L74–99 用 A 占 4、B 占 12、各应享 8，说明回收 4 张与满足整组 8 张不是一个问题。用可拆成两个 4 卡组的反例检验：什么情况下原等待仍是必要的？哪些资源在总量上够但拓扑不可行？再把“能否同时启动”和“长时间应分多少”分送本章与 Ch65。
