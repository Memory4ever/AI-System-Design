# OSDI ’26：本窗正式论文集的有界核查

[官方技术议程](https://www.usenix.org/conference/osdi26/technical-sessions)页首区分与会者预取和向公众开放：后者写 Monday, July 13；时间表说明为 PDT，没有具体公开钟点，不补造 BJT 时刻，任何该 PDT 日的可能时刻都在本周。下列候选的 `2026-07-13` 表示发行方该正式 proceedings 批次的日期，不是改写预印本日期、猜测首发时刻或把报告当天的下载日算公开。部分个别作者文章、代码或先前展示的事件另存原归属。

实际检查 2026-11-22 北京时间。议程自 07-13 的 LLM Inference/Scheduling 起，浏览到 07-15 的 Mobile and Edge Systems 及最后技术论文块；首页实见 137 个 presentation 标题链接（含 keynote/附带条目，仅作导航，不等于 137 篇新贡献）。话题限当前合同的 LLM serving/缓存、训练/后训练/可靠性、GPU 编译和数据通路、Agent 运行、必要的 RAG 索引。分别读 50 个潜在相关的同站 presentation 题摘，并按各页自身链接取得精确 proceedings PDF；本稿只对 36 项采其方法、关键评价/反侧的局部证据，11 个已有有效早稿的同机制只做正式版去重，3 个代表性边缘项在评分前排除。未逐项展开通用 OS、传统 DB、文件系统、网络、安全及不相干领域，不借未读纸面声称无遗漏。

所有测试与性能均为作者结果，本轮没有自己的硬件/实验复现。未见相关 workload/precision/SLO/尾部等条件的，不补造或借邻论文的数据；每小节只保能改变设计选择的那一层，不按讲座名字分配影响。

特别将三个故障材料的证据权拆开：SDCHUNTER 的确定性重放／设备二分定位不能从故障样本推 fleet 发生率；AEGIS 的在线 cSensor 只作触发，cVerifier 才是其具体条件下的确认，GPU-hours 是观察量；OpGuard 的两个跑次先取得可对齐、可比的张量边界，fingerprint 变化才用于定位 software/hardware 发散，不能替架构、真实 SDC 类型或报警覆盖签字。它们不是同一实验的三个阶段，不能跨研究拼成端到端检出率。

## 正式版去重

下列是与库内已验部分的同家族正式发表，定点比较正式摘要/方法核心和原已受理命题；未发现需要另作新事件审阅的具体修订。本次不重新评分，不以正式发表替原首公开，也不审早稿全文或重开旧日报：

- [LMetric](https://www.usenix.org/conference/osdi26/presentation/zhang-dingyan) 与 [03-18 日报](../../../03/18/README.md#4-证据与知识整合) 2603.15202：未复用 prefill 数 × batch workload、热点失效边界，非把常数相乘通用于任意异构服务。
- [Syncopate](https://www.usenix.org/conference/osdi26/presentation/qiang) 与 [01-30 日报](../../../01/30/README.md#4-证据与知识整合) 2601.20595：逻辑 chunk/tile 依赖、通信计划到 kernel lowering。
- [Cocoon](https://www.usenix.org/conference/osdi26/presentation/kim-donghwan) 与 [2025-10-10 日报](../../../../2025/10/10/README.md#4-证据与知识整合) 2510.07304：相关噪声历史存储及 CPU/GPU/NMP 分账。不扩进安全攻击细节。
- [RLinf](https://www.usenix.org/conference/osdi26/presentation/yu-chao) 与 [2025-09-23 日报](../../../../2025/09/23/README.md#4-证据与知识整合) 2509.15965：宏任务到微执行流、角色交接与算法 barrier。
- [RollArt](https://www.usenix.org/conference/osdi26/presentation/gao) 与 [2025-12-31 日报](../../../../2025/12/31/README.md#4-证据与知识整合) 2512.22560：多任务跨资源域、单轨迹年龄等原机制。正式题名措辞调整不代表新设计。
- [RobustRL](https://www.usenix.org/conference/osdi26/presentation/chen-zhenqian) 与同一 [2025-12-31 日报](../../../../2025/12/31/README.md#4-证据与知识整合) 2512.22492：trainer 与 rollout 的恢复义务分权。
- [Kareus](https://www.usenix.org/conference/osdi26/presentation/wu-ruofan) 与 [01-28 日报](../../../01/28/README.md#4-证据与知识整合) 2601.17654：frequency、resource allocation 与 kernel schedule 的 time–energy frontier。
- [Tensor Core software pipelining](https://www.usenix.org/conference/osdi26/presentation/soi) 与 [2025-12-24 日报](../../../../2025/12/24/README.md#4-证据与知识整合) 2512.18134：modulo schedule 与 warp specialization 联合选。
- [VTC](https://www.usenix.org/conference/osdi26/presentation/hu-muyan) 与 [04-15 日报](../../../04/15/README.md#4-证据与知识整合) 2604.09558：virtual index map + I/O/物化选择。
- [Nixie](https://www.usenix.org/conference/osdi26/presentation/xu-yechen) 与 [01-22 日报](../../../01/22/README.md#4-证据与知识整合) 2601.11743：GPU 时间共享、地址映射与 ready/admission 边界。
- [BatchGen](https://www.usenix.org/conference/osdi26/presentation/xu-tairan) 与 [06-23 日报](../../../06/23/README.md#4-证据与知识整合) 2606.21712：sequence coroutine、专家级调度与 offline batch 目标。与通用批请求 SLO 不混。

## 代表性排除

- [FlowANN](https://www.usenix.org/conference/osdi26/presentation/zhao) 的 node-level GPU 图 ANN 调度是真实系统贡献，§7 对 SIFT、DeepSpaceV 等通用向量库，但没有目标模型检索路径/标注、人群/LLM serving 约束或改变本项目端到端检索设计的证据；RAG 只是应用动机。与 [Helmsman](https://www.usenix.org/conference/osdi26/presentation/huang-yuchen) 的明确生产 RedRAG 检索负载分开。
- [SANI](https://www.usenix.org/conference/osdi26/presentation/sang) 的 big/LITTLE 对照在一般端侧 DNN；未建立本项目目标的 LLM/multimodal 运行时状态边界，卡名或手机平台不能作准入。对比 Sereno 的真实 LLM/NPU 与前台竞争。
- [Neuro-Symbolic Proof Generation](https://www.usenix.org/conference/osdi26/presentation/he-baoding) 的受控 Isabelle 系统验证重要，但目标命题是该求解域的应用组合和成功率；候选生成与形式检查分责是仓库既有机制，此次查到的筛选/修复面不提供改变通用工具执行合同的可验证增量。不把 “LLM” 或自动搜索直接扩为主线候选。

## 精确版本与证据位置

### xie-zhiqiang

[Strata: Hierarchical Context Caching for Long Context Language Model Serving](https://www.usenix.org/conference/osdi26/presentation/xie-zhiqiang)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-xie-zhiqiang.pdf)。§4.2–4.4 将 GPU 的块布局与 host 连续传输分开，cache-aware scheduler 把 delay hit（第一请求 miss 后同时到的同前缀）与真实已到站分开，利用其他请求遮蔽加载。§5.1–5.4 对 H200、H20/SSD、GH200 扩展及 vLLM-LMCache/TensorRT-LLM 作作者对照；局部重叠会付 packing、并行加载和设备带宽，不保证所有 batch/Tier 均回本。

### liu-guangda

[ECHO: Efficient KV Cache Offloading with Lossless Prefetching for Serving Native Sparse Attention LLMs](https://www.usenix.org/conference/osdi26/presentation/liu-guangda)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-liu-guangda.pdf)。§4–5 以图内 metadata 更新组织逐步回收/回读，预测页只提前搬运，未命中当前真实 sparse index 时仍据真实结果补读。§6.1–6.4 单节点 8×H20、PCIe Gen5、vLLM 0.11.1/SGLang 0.5.4 对照；lossless 指减少等待不改变选页语义，预测、误预取、host I/O 仍有费，不代表所有稀疏算法或多节点吞吐。

### luo

[DirectKV: No Buffer, No Bottleneck](https://www.usenix.org/conference/osdi26/presentation/luo)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-luo.pdf)。§4–5 对 Host KV 设计 shared-memory tiling 和 warp-level overlap，不意味着不需 SMEM、queue 或传输。§7.2–7.4 在 GH200 NVLink-C2C、96GB HBM、CUDA 12.4/CUTLASS 配置与 PCIe H100 作边界对照；两设备不等价，不能把直读/零拷贝当普通 PCIe 节点的免费容量。

### yu-shan

[Prism: Cost-Efficient Multi-LLM Serving via GPU Memory Ballooning](https://www.usenix.org/conference/osdi26/presentation/yu-shan)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-yu-shan.pdf)。§3 的模型组 burst 与 §5–6 的弹性 allocation/快速加载及 slack-aware arbitration 需要一起解释；释放可借空间不等清除了 weights/KV 的在途 ownership。§7.1–7.3 在 SGLang、最多 32 H100 和相应 trace replay 对照 MuxServe 系列；模型规模、突发相关、抢占重载成本限定收益。

### hu-weifang

[Tessera: A Holistic Pipeline Parallelism Framework for Trillion-Parameter Heterogeneous MoE Training](https://www.usenix.org/conference/osdi26/presentation/hu-weifang)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-hu-weifang.pdf)。§2.2–3.2 区分模型层异构和数据相关 routing 产生的 runtime bubble，先静态联合解再动态移任务。§6.1–6.7 用 RoCE Hopper 集群比较 Qwen3/Qwen3-Next 生产训练及 DeepSeek-V3/Nemotron 公开控制；规划、峰值内存与同步仍限制，不把作者最大规模作外部复现，也不是 Ch49 同名图 placement。

### li-haoyang

[Hetu v2: Hierarchical and Heterogeneous SPMD](https://www.usenix.org/conference/osdi26/presentation/li-haoyang)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-li-haoyang.pdf)。§4–7 以注解表达下层同构组与上层异构拼接，bottom/top communication 与 progressive specialization 承担不同义务。§9 的异构设备、故障扰动、mixed-length 对照标准 SPMD，含 H800/H20；额外计划、通信可用性与切换代价均存在，不能据表达能力推未测模型的利用率。

### chen-luofan

[Teaching the Old Dog New Tricks: Efficient Data Pipelines for Large-Scale LLM Pre-Training](https://www.usenix.org/conference/osdi26/presentation/chen-luofan)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-chen-luofan.pdf)。§3–5 用生产 checkpoint 读写、同步启动、确定性 multimodal dataloader 的真实 trace 区分三类瓶颈；对应带宽、启动时间及加载 stall 的前后对照不是同一个实验分母。复制存储占用、热点误判、远程链路、转换版本和样本确定性均要付费，不能把单点改善乘成训练时间倍数。

### zhong

[SPEX: Breaking the Reward Barrier in Tree-of-Thought Reasoning](https://www.usenix.org/conference/osdi26/presentation/zhong)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-zhong.pdf)。§3–4 用 intra-query tentative branch、inter-query 预算和 skewed-tree early termination 打破同步空泡。§6.1–6.4 用 Llemma-7B/34B、DeepSeek-R1-Distill-Qwen-8B、Qwen3-30B-A3B 及对应 ToT 设置对照；错猜产生无用工作，受 reward 与分支形状约束，不混为 draft-token 逐位置接受或提升正确率的通则。

### chaudhry

[Murakkab: Resource-Efficient Agentic Workflow Orchestration in Cloud Platforms](https://www.usenix.org/conference/osdi26/presentation/chaudhry)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-chaudhry.pdf)。§3.1–3.4 定义开发、profile/优化、部署、执行职责；组件可能选择模型/硬件或并行路径，但受准确率和时限约束。§4.1–4.4 在 Azure A100/H100、vLLM 0.9 与指定 speech/coding 等 pipeline，对照 model-only、静态或逐任务配置；profile 分布漂移、短工作流切换代价和模拟规模与实机分开。

### lin-hannah

[ECO: An AI-Driven Code Efficiency Optimizer for Warehouse Scale Computers](https://www.usenix.org/conference/osdi26/presentation/lin-hannah)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-lin-hannah.pdf)。§3–6 的候选定位（runtime signal→code retrieval）与验证（可测的行为/性能→人工及观察）是两个 gate；§7 分别做少数 anti-pattern 微基准、检索对照与生产前后观察。性能/审阅成本需在采样母集分开计，不拿已部署补丁的收益推所有建议可取或自动化可靠。

### wu-haonan

[StriaTrace: Efficient Tracing and Diagnosis for Online LLM Inference](https://www.usenix.org/conference/osdi26/presentation/wu-haonan)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-wu-haonan.pdf)。§5.2–5.4 分 host 关键同步、device 捕获和分析；§6.2–6.4 与 §7 分 tracing overhead、可定位异常及生产个案。不能用出现 TTFT/TPOT spike 反推唯一根因，采样窗外、未覆盖 kernel 或相关不等因果；也不能在任意 serving 配置下沿用作者开销量级。

### wu-tianyuan

[WEAVE: Efficient Co-Scheduling for Disaggregated RL Post-Training](https://www.usenix.org/conference/osdi26/presentation/wu-tianyuan)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-wu-tianyuan.pdf)。§4–5 分组间配资源、组内相位/长尾迁移及拓扑感知权重同步，不通过提前接纳 stale rollouts 提升利用。§6.1–6.5 的 microbench/跨任务配置/trace-at-scale 各自计；依赖任务相位互补、隔离及同步余量，无互补或同链路抖动时仍需保守专用资源。

### wang-yuanqing

[DynaRL: Flexible and Dynamic Scheduling of Large-Scale Reinforcement Learning Training](https://www.usenix.org/conference/osdi26/presentation/wang-yuanqing)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-wang-yuanqing.pdf)。§4–5 表示各阶段、部署与流，在可替换资源、迁移/状态交接满足约束时才提案重配。§7.1–7.3 在 16×8 H100、NVLink/400GbE RoCE 测 1.5B–32B 数学、多轮 agentic RL 并对照 verl/RLinf；迁移、改绑、排队代价与质量需同时核对。

### qin

[SEER: Online Context Learning for Fast Synchronous LLM Reinforcement Learning](https://www.usenix.org/conference/osdi26/presentation/qin)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-qin.pdf)。§3 分 divided rollout、context scheduling 与 grouped drafting；§4.1–4.4 在 32×8 H800 部署条件给吞吐、尾部及对部分非严格同步方法的对照。重复 prompt 的代理若漂移可能排错，global KV/draft 服务、同步 barrier 和无收益场景仍计费。

### wang-wenxin

[Achieving Cloud-Grade SLOs for Local MoE Inference through CPU–GPU Hybrid Design](https://www.usenix.org/conference/osdi26/presentation/wang-wenxin)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-wang-wenxin.pdf)。§3 按 prefill 与 decode 的不同瓶颈选择组件；§4.1–4.5 引用双路 EPYC 9355、24 DDR5 通道、RTX 5090 与指定旗舰 MoE，对照本地方法。作者 30 秒 TTFT 等是具体目标阈值，不是测所有上云负载的 SLA，不用吞吐掩盖低并发或本机内存预算。

### mao-ziming-uep

[UEP: Portable Expert-Parallel Communication](https://www.usenix.org/conference/osdi26/presentation/mao-ziming-uep)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-mao-ziming-uep.pdf)。§3–4 把控制与 payload 及同步分开，依赖 host 核/轮询和直接数据面；§5.2–5.4 作者分别对照 MoE 训练、serving 与跨硬件/DeepEP，不由单次 all-to-all 带宽推端到端。主机核预算、队列争用及特定 NIC/GPU 支持必要。

### zhou-yang

[UCCL-Tran: Extensible Software Transport for GPU Networking](https://www.usenix.org/conference/osdi26/presentation/zhou-yang)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-zhou-yang.pdf)。§3–5 区分软件路径控制与 RDMA 数据流；§6.2 的 DeepSeek-V2-Lite 16B 在 AMD/Primus 为真实训练，而 DeepSeek-V3 是流量 trace 在 PyTorch/NCCL/EFA 仿真；§6.1/6.3–6.5 拆成 collective 比较、incast/path 和 scalability。不能把仿真当端到端生产 serving，CPU 控制预算和拓扑仍限制。

### sivan

[Quota Marketplace: Dynamic Pricing for Efficient Allocation of ML Training Resources](https://www.usenix.org/conference/osdi26/presentation/sivan)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-sivan.pdf)。§2–4 区分 Google 内部部署、占用/价格观察与理论分配模型；静态 pool 和已有机制是条件对照，不随机分配给全部新租户。价格 signal、权利不同和预算初始分配约束公平结论，不从市场清空授权所有训练及时开始。

### zheng

[SDCs in the Wild: Characterizing and Diagnosing SDC-Defective GPUs in Production LLM Training](https://www.usenix.org/conference/osdi26/presentation/zheng)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-zheng.pdf)。§3–5 对 23 枚从故障域收集的 GPU 查输入/功能单元依赖，再分 lightweight grouping 与 precise localization；§6 分 128/512 GPU 部署、故障注入和运行费。坏卡采样不是全体失效率，无法把比对没报直接当设备无故障。

### lei

[AEGIS: Safeguarding LLM Training at Scale with Online SDC Detection](https://www.usenix.org/conference/osdi26/presentation/lei)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-lei.pdf)。§5 的 sensing/verification 分两阶段；§7 分真实训练部署、注入事件和开销，模型配置见 Table 1。35M GPU 小时是观察量，不是独立故障样本量；检测面与容许的假阳性/假阴性仍取决于具体算子和仪器。

### zhou-ziming

[OpGuard: Bitwise Alignment for Production LLM Training Debugging](https://www.usenix.org/conference/osdi26/presentation/zhou-ziming)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-zhou-ziming.pdf)。§3–5 的 bitwise oracle 须先选择可确定对照，允许定义的微调度差异不等任意 schedule/date 都可比较；§6 分生产故障、开源回归、SDC、覆盖和 overhead 对照。未过确定性/对齐条件时 differing fingerprint 不能自动归因于硬件。

### he-yongchao

[Umap: Revisiting Memory-Mapped I/O on Distributed File Systems](https://www.usenix.org/conference/osdi26/presentation/he-yongchao)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-he-yongchao.pdf)。§3–5 分数据粒度、并发管理、写回；§6.1 的 200Gbps NIC 条件下比较 mmap-IO、FastMap、近内存访问，运行项含图像训练及 DeepSeek-R1-Distill-Llama 70B/Qwen 32B 载入，不推谓任意负载零拷贝、零内存额外代价或稳态 token/s 提升。

### chen-guanyi

[CoPilotIO: CPU as a Co-Pilot for GPU I/O to Free GPU Compute](https://www.usenix.org/conference/osdi26/presentation/chen-guanyi)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-chen-guanyi.pdf)。§4 把 GPU 发起与 host poll/通知区分；§5.1–5.6 同比 BaM/AGILE/GDS 的不同可执行集合。Fig.11a 的 FlashMoE 为 SSD expert weight 改装与 A100/H800 设备平台下，2048 experts、Top-2、8192 sequence、TF32 的合成 operator 回放，不是完整 LLM/生产；host core、通知和同步都付费。

### huang-yuchen

[Helmsman: Clustering-Based ANNS at Scale on Flash](https://www.usenix.org/conference/osdi26/presentation/huang-yuchen)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-huang-yuchen.pdf)。§4–5 对 SSD 读路径、剪枝和 index construction 分账；SIFT 与生产 vector workload（含 4M×1024 RedRAG、top-k 10–100）与现有系统比较。只用检索服务命题；不把成本、延迟、更新和召回在不同工作点互换，或泛化到 RAG 输出质量。

### du

[EcoServe: Efficient LLM Serving on Commodity GPU Clusters](https://www.usenix.org/conference/osdi26/presentation/du)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-du.pdf)。§3.1–3.4 PaDG、请求体验量与 Mitosis 分开；§4 在 vLLM/Ray 的设备与指定 SLO trace 对照 NoDG/FuDG。链路、特定 workload 与调度代价决定实益，不把介质峰值、队列占用和真实延迟混为一谈。

### hwang

[Revisiting Pipeline Parallelism for LLM Serving](https://www.usenix.org/conference/osdi26/presentation/hwang)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-hwang.pdf)。§3–4 在 TTFT/TPOT slack 的门下改变前缀工作和 pipeline 队列，受预测误差和迁移费限制；§5.1–5.2 四 A100 40GB PCIe 4.0，PyTorch 2.5.1/CUDA 12.4，以同 runtime chunk-prefill PP 为对照，不推出 NVLink 下 PP 一律优于 TP。

### yao

[OpenTela: Unifying Decentralized Computing Resources for Heterogeneous LLM Serving](https://www.usenix.org/conference/osdi26/presentation/yao)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-yao.pdf)。§3 的 trust model、gossip/CRDT discovery 与 model placement 在既定的跨机构成员、资源与网络假设下；§5–6 系统对照与瑞士生产 trace 是不同证据。节点身份、边缘排队、成员准入与边界完整性仍需独验。

### jiang-yapeng

[Kairox: Adaptive GPU-CPU Hybrid LLM Inference via Online Neuron Balancing](https://www.usenix.org/conference/osdi26/presentation/jiang-yapeng)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-jiang-yapeng.pdf)。§5–7 用 adjacent prediction 与动态再平衡换局部路径、保护两边执行并行；§9.1–9.5 compares RTX 3080 Ti/4090、不同 PCIe 和 ReLU/non-ReLU。active set 不等低 cost，预测噪声和 GPU 余量会使搬迁不合算。

### liu-yao

[ADAngel: Accelerating Arbitrary-Precision Quantized LLMs with Adaptive Computing Mapping](https://www.usenix.org/conference/osdi26/presentation/liu-yao)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-liu-yao.pdf)。§4.2–4.4 的分解、策略集合及 dispatcher 不负责证明量化代表质量；§6.1–6.5 基于 Jetson AGX Orin 64GB、CUDA 12.6/FasterTransformer 多精度与 end-to-end/消融对照。切换条件、量化误差与跨设备实现需要独立验证。

### li-wei

[TileLoom: Automatic Dataflow Planning for Tile-Based Languages on Spatial Dataflow Accelerators](https://www.usenix.org/conference/osdi26/presentation/li-wei)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-li-wei.pdf)。§2.2–2.5 表示时空映射、复用、拓扑及估价；§3.1–3.3 在 Tenstorrent Wormhole/Blackhole 上相对 TTNN 比较 non-causal FlashAttention、Mamba Chunk Scan 和 GEMM 等 kernel，而非完整 LLM。模型误差、搜索时间与跨芯片布局重算有代价，结果不证明任意 GPU 或完整模型适用。

### cheng

[MPK: A Compiler and Runtime for Mega-Kernelizing Tensor Programs](https://www.usenix.org/conference/osdi26/presentation/cheng)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-cheng.pdf)。§3–5 将程序依赖降低到 task/event，设备内调度由指定 scheduler warps 消费。§6.2–6.6 五个 LLM、A100/H100/B200 与跨 GPU/消融，配置保留 4 SM 给 scheduler。低并发、内核大小、依赖密度、容量和编译成本都可抵消收益。

### ghosh

[GraCE: Unlocking CUDA Graphs with Compiler Support for ML Workloads](https://www.usenix.org/conference/osdi26/presentation/ghosh)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-ghosh.pdf)。§4.1–4.4 把可捕获性与预估回本拆开；§5 的 25 个 TorchBench/HF 等 workload 同 PyTorch2-CG、消融和 H100 分布式切片比较。indirection 有可寻址性与参数生命周期前提，coverage 提升不构成任意动态 shape 正确。

### lao

[TrainMover: An Interruption-Resilient Runtime for ML Training](https://www.usenix.org/conference/osdi26/presentation/lao)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-lao.pdf)。§4–6 分离通信无关的可记录 warm-up、双阶段通信建立和候补对称性，真正 optimizer/task 状态仍须恢复；§8.1–8.4 的实跑规模、放大评估与定期负载重配不可相加。预热资源、兼容性和故障分布决定是否值得。

### zhang-yangyu

[MoonBright: GPU Memory Allocator with Device-Side Page Table Materialization and Deferred TLB Coherence](https://www.usenix.org/conference/osdi26/presentation/zhang-yangyu)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-zhang-yangyu.pdf)。§3.1–4 的新 VA 与延后同地址 coherence 要区分：重用地址/跨代仍需同步；§5.1–5.5 对 CUDA/ROCm 上接口微基准、不同粒度及应用案例验证。地址空间、页表权限与硬件/驱动实现边界决定吞吐，不由一次分配快证所有映射可移交。

### li-suyi

[Heterogeneity at Hyperscale: Characterization and Scheduling of Large Production AI Clusters at Alibaba](https://www.usenix.org/conference/osdi26/presentation/li-suyi)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-li-suyi.pdf)。§3–5 的六个月 ASI trace 含 155,410 GPU、多供应商、81部门混合 workload；以资源需求多维约束及 fragmentation 说明同利用率不能推有效容量。trace 采样、租户预留、自家补救策略的 simulated/observed 结果不得升为跨组织需求定律。

### xin

[Sereno: Taming Memory Bandwidth Contention in Mobile LLM Inference](https://www.usenix.org/conference/osdi26/presentation/xin)｜[USENIX 正式 PDF](https://www.usenix.org/system/files/osdi26-xin.pdf)。§3.1–3.3 给前后台不对称争用分析，§5 用动态 speculation/控制器分配后台资源；§7.1–7.5 的移动 SoC、特定前台 app 与 LLM/GPU–NPU 配置对照最小策略及消融。前台 jank 与后台 token/s 同时评估，硬件优先级不是所有设备共同假设。
