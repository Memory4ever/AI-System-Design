# NSDI ’26：正式出版批次的技术差额

## 入口、日期和停止

[5 月 4–6 日官方程序](https://www.usenix.org/conference/nsdi26/technical-sessions)从 Monday、Tuesday 到 Wednesday 读取会话标题与直接涉及大模型训练、推理/Agent 或专门通信运行时的完整摘要，定位会议录相应论文；不下载整册，不遍历无关摘要、海报/视频、其他年份或学术站。[官方 CFP 的 Accepted Papers](https://www.usenix.org/conference/nsdi26/call-for-papers)说明早期注册与首次对公众开放是不同事件：普通公众在会议首日可访问论文。因此 **2026-05-04** 是正式出版批次，不是全部论文的第一手稿公开日，不能以会议开始时间倒填任何首发。对具名以前稿、当年作者材料或本库命题作有界去重；无具体前稿线索的入选项只采用会议正式文本，不宣称全球首公开。PDF 中的前著作引用、prints 的 CreationDate 或搜索索引不单独授日期。

## 逐件标准审阅

下列均为会议录 exact PDF 的限定证据。数字若不完整绑定 workload/model/hardware/precision/长度/batch/concurrency/SLO/evaluator，则不采用 headline；`Not Disclosed` 的配置不代填。没有确认 production-ready、没有运行代码/复现实验。夹窗只在软件、LLM/Agent 算子、训练/推理服务语义直接相关的技术段保留，不将所有“使用模型”工作塞入家族队列。

### [JITServe](https://www.usenix.org/system/files/nsdi26-zhang-wei.pdf)

§2.1/§4.2–4.3 区分流式 token、完整 deadline 与复合依赖。开始只能估计长度和后续阶段，给调度留余量；随着新 token／依赖状态可见，才更新估计并把闲余让给其他请求。GMAX 的证明属于模型化 goodput 和其输入，不认证真实未知量预测。§6.1–6.2 在 16 A100 上用多档 Llama/Qwen、按 Microsoft trace 比例缩放，比较保持现有调度器的 baseline；SLO 从 1K DeepSeek API 样本推设，不是用户双方签约，Poisson 用于部分消融。适用的是估计随生成更新的调度思路，不导入是通用新真实需求分布；[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md)已将 TTFT/TPOT、整段 deadline 与动态队列分别管理，保留算法和人群设置为仅报告。

### [Libra](https://www.usenix.org/system/files/nsdi26-ruan-libra.pdf)

§4.1–4.4 把请求分成可跨 worker 交接的 micro-request，不把所有请求的切割固定为 Prefill 完成；全局择切点、局部构造满足状态与 SLO 的批次，分块 KV 承担跨实例数据面成本。§6.1 的 Qwen2.5 14B/32B/72B、双四卡 A100 与补充 H100，实际长度取 Azure Code 等、到达为 Poisson；对照 vLLM 0.7.2 co-location（调 chunk）和作者增强的 PD，并不能证明任意新引擎或实际流量优越。最紧张负载下的 KV 容量/迁移仍制约切分。[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md)已有固定角色→有界 Prefill deflection，及源/目标完成前不可消费的合同；本报告保这套多分段实现及对照，不写成一般最优切点。

### [SwiftEP](https://www.usenix.org/system/files/nsdi26-li-xingyi.pdf)

§4.1/§5.1–5.3/§7 说明为什么冗余 staging 与 NVLink 内传输消耗 SM；producer/consumer 使用可共享目标缓冲，TMA 承接节点内搬运，远端仍有 RDMA 资源、动态 token 布局与同步。§8.1–8.4 有 EP=16/32、两/四节点 H20 RoCE、另有 Hopper 服务配置和 DeepEP 对照，拆分 SM 占用、通信带宽以及完整请求服务容量；三类结果不能混成 GPU 或 e2e 总提速。§9 所限主要是 prefill/high-throughput 路径、拓扑/资源，不能推到 Decode 低延迟、其他设备或无复制/无额外等待。[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)已有 collective 语义、资源与 transport 拆分，[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)已有缓冲区生命周期/跨 CTA 数据路径，仅保存此实现和对照为报告证据。

### [EROICA](https://www.usenix.org/system/files/nsdi26-guan-yu.pdf)

§4.2 把已采集的训练函数执行压成 behavior pattern，并根据健康对照找最早分歧和附加 profiler；不是依赖全群 GPU utilization 曲线给出根因。§5 是线上插装与访问隔离，§6.1–6.4 有真实案例和 profiler overhead；§6 Table 2 的 80 项是旧工具未定位的严重案例，不能把作者在该子集的 78 次定位率称为所有故障的 recall 或随机对照。证据只支持报告的在线角色切分和失败样本，不授权跨子系统根因自动确定。[Ch67](../../../../../books/part-06-ai-infrastructure/67-monitoring.md)已经把聚合告警、细粒度钻取和确认根因分开，限定工程实现仅报告。

### [FLARE](https://www.usenix.org/system/files/nsdi26-cui.pdf)

§5.2 把跨训练 rank 的 step/trace 拉齐，按异常类型路由；对退化归因先细分 kernel、通信和 stage，再移交人工验证。§6.1 对同类封闭工具只作功能对照，不是相同实验条件；§6–7 用 A100 16 卡 Llama-70B profiler 对照和在用多种 Llama/FSDP/Megatron 实例，规模和负载不是一个统一工作点。§8.4 限定兼容训练后端、可插装和可归因症状。Table 4 的诊断案例并不提供所有异常的误报/漏报，业务中另需确认。[Ch69](../../../../../books/part-06-ai-infrastructure/69-trace.md)已有时序、跨 rank provenance 与观测对因果的边界，当前实现仅报告。

### [FAST All-to-all scheduler](https://www.usenix.org/system/files/nsdi26-lei-yiran.pdf)

§3–4 将额外流量在节点内按 rank/NIC 重排，再令规模外不同轮的一对一匹配减少 incast；调度不是静态 topology-only，利用 MoE skew 和更快的 scale-up。§5.1–5.4 有 NVIDIA H200/IB 和 AMD MI300X/RoCE 分别的四节点专用环境、合成及真实 MoE 流量；比较吞吐、调度时间与训练组件，不能把大规模合成/推算等同真实部署。§6 的对称 scale-up 或已知拓扑、有足够两层带宽和额外本地重排对净益都必要。[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)已经建立拓扑感知 group 元信息、工作负载匹配和合成/实际理想边界；本稿只报告该两级策略及明确假设。

### [HeteCCL](https://www.usenix.org/system/files/nsdi26-hei.pdf)

§4–5 将 GPU/路径容量与分时传输量表示成带宽约束的有向图，SMT 用反例迭代收紧路径/容量选择，生成可执行的 schedule；静态系统可付 deploy-time synthesis，非每次动态重新求全局最优。§6 的 H20、V100 六种组装拓扑与 NCCL/TACCL/TE-CCL 对照，设求解时限且未解完返回当前可用解；合成速度、通信和端到端训练分读。§7 的新设备/链路与模型预测偏差不允许无条件继承上限。[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)已分开通信语义、拓扑选表与真实集群验证，证明范围仅是有条件的比较/实现。

### [SYMPHONY](https://www.usenix.org/system/files/nsdi26-agarwal.pdf)

§3.2–3.6 用会话用户动作或 workload 结构作为 advisory，而不让 advisory 取得 committed request 身份；KV tier 优先级要由请求优先级、层结构和引擎可借用容量共同决定。误报耗缓存/传输、漏报回到正常 miss/recompute；不稳定负载下不能以更高投机命中证明有效。§4 的两节点各四 A100、Llama、ShareGPT/BurstGPT，与 vLLM、InferCept、Llumnix 及互补合成对照相较；baseline 历史复用行为不同，不能仅靠 headline 归因为预取。[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md)已有状态层级、增量请求和预测 hit/控制路径分责；这里保 advisory 具体接口和作者设置，不写成通用预取定理。

### [Cortex](https://www.usenix.org/system/files/nsdi26-ruan-cortex.pdf)

§4.1–4.4 将远端知识 cache 从 exact key 扩成 embedding 候选＋轻量语义 judge；热度、远端费和内容静态性决定放置，producer 的命中提示不等 answer owner 的事实正确。§6.1–6.6 的 H100 跨区仿真用 Search-R1-7B、Qwen3-8B 与 0.6B judge，构造 skew、趋势变化和代码数据；部分远端用实 API，代码数据是自建带延迟服务。相对 no-cache 的 answer accuracy 与 throughput 不证明开放环境的事实时效或判对全部语义风险。[Ch76](../../../../../books/part-07-agent/76-rag.md)已有候选召回、支持资格、证据更新和答案评价分责；当前只保已测部署的 cache 消费条件。

### [Di-PS](https://www.usenix.org/system/files/nsdi26-li-shengwei.pdf)

§4 的跨集群参数服务为局部训练状态和外层 pseudo-gradient 更新设不同节奏；异步陈旧更新需惩罚、更新和故障恢复有不同触发，不是网络接通即可同步训练。§5.1–5.4 区分实际 16 个异构 GPU 小集群、注入延迟的 emulation、Llama3.2-1B 与 Qwen3-14B、作者 NPU 部署案例；吞吐对同步 DP/DiLoCo 的比较不能证任意拓扑、收敛等价或自动恢复。[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)已有跨地域吞吐 vs 同步/收敛边界，限定方法和论文实验，不外推为生产保证。

## 去重和代表性关闭

- 可识别的前稿：FastServe `2305.05920`；PipeMorph 对应相同作者的 Adaptra `2504.19232` 与 [USENIX 预印本](https://www.usenix.org/system/files/conference/nsdi26/nsdi26spring_wu-tianyuan_prepub.pdf)；SYMI、FlexLLM、Agentix、ZipLLM、Checkmate、HydraServe、FalconFS 官方 paper landing 均列早期预出版稿，FlexLLM 还对应 [2402.18789](https://arxiv.org/abs/2402.18789)。不因换题或走上会议台重新宣称论文首次公开；FlexLLM 正式稿更换评估规模，近期配置并非首次支持 token-level PEFT 共跑，没有用该规模变化批准普遍推理 SLO。
- 其他具名早稿：Wormhole `2602.10615`（[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md)已承载竞争分区、稳态跳过与恢复；仿真器对自身 packet 模型误差和真实时间误差不同）；Morphe `2602.03529`（同机制：VFM 视频 token、网络端智能丢弃）；RollPacker `2509.21009`（rollout tail batching）；ServeGen `2505.09999`（生产 workload 切分）；RLBoost `2510.19225`（可抢占 rollout）；MuxTune `2603.02885`（[Ch30](../../../../../books/part-04-training-system/30-lora.md)已采用冻结 backbone 的 spatial/temporal batching）；DroidSpeak `2411.02820`（bounded 候选只复用已有跨模型变体 KV 条件）。未发现需要在本窗重新执行业务无关的全文/Books 队列。
- [DistVS](https://www.usenix.org/conference/nsdi26/presentation/yin) 的按精度逐层剪枝是通用 ANN engine；§5 的独立向量数据集/检索 throughput 未建立大模型端到端召回、答案影响或新的 LLM 接口。限定为底层邻接线索，不以 RAG 应用举例充分准入。[PlanetServe](https://www.usenix.org/conference/nsdi26/presentation/fang) 在相邻主题中证明所测 overlay prototype 的模型访问与转发，并无证据认证不受控制节点上的结果或通用租户信任；§7 的商业与硬件边界明显，系统特定换路实例且不把安全评估推广为系统保证。FENIX、isolation、QoE niche 论文不泛扫传统网络，RFID 和光网使用模型也不等模型系统贡献。无查询攻击/规避的操作性内容。
