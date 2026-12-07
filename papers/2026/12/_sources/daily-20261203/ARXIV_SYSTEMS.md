# 2026-12-03 Daily：系统、检索与 Agent 证据

窗口：北京时间 2026-12-02。只处理本切片，不重算模型训练、生成或具身研究分工的重叠条目。

## 来源与停止范围

[arXiv CS 原始公告](https://arxiv.org/list/cs/new) 本次读取的页眉为 “Showing new listings for Wednesday, 2 December 2026”。快照 `/private/tmp/asd-marapr24.AM2I2D/live-20261202-cs-new.html`，SHA-256 `c5727a8f7104965ee3cdd75d39b2c179eb85bdeab22bae6a8b689cb1fc59eee7`。读到 New 1192 / Cross 109 / Replacement 671 三组尾；`cs.DC/AR/PL/OS/PF/IR/MA` 作为主或交叉 subject 命中的宽板行分别 94/1/46；另外用 `cs.CL/AI/LG` 主题线索与原列表相关标题补检：批调度/缓存/状态/容错/通信、检索/工具动作/Agent 运行及测量。这些行数是定位上界，并非逐篇实审。New 下列 v1 精确原件使用同日公告认领，修订另核精确邻版；没有把 arXiv header 的提交日当首次公开。核仓仅针对具名论文引用/日期线索，不扫 weekly/Catchup/暂停来源。

具有部署影响的论文按原配置支持下表中的最小主张；未测硬件、batch、精度、并发、线上 SLO 等记 Not Disclosed 或不适用。没有运行实现或复现实验。防御、安全题只保信任边界、可审性及失效限制，不转写攻击工作流。

## 优先项、已有覆盖与具体增量

| 精确材料与位置 | 分项／Books | 采用与反侧 |
| --- | --- | --- |
| [When to Speculate, When to Learn](https://arxiv.org/html/2612.00081v1) §§3.1–3.4、4–5，负载/短 burst 压力对照 | 2 + 2 + 2 = 6，标准；仅报告 Ch48 | 同卡线上 drafter 训练不免费。以负载校准可达接受率→throughput 的边界，计剩余负载长度下的 output-token 净收益、更新所需数据与时间；切换 speculation/不开训是基线。EAGLE-3、Qwen3-8B/30B-A3B、多工作负载与离线 trace 段，短流量和近 break-even 可能不回本；不把仿真和真实求值合成 SLO。 |
| [UltraSim](https://arxiv.org/html/2612.00096v1) §§4.1–4.5、6.1–6.4、局限 | 2 + 2 + 2 = 6，标准；仅报告 Ch36/Ch56（owner 选 Ch36 通信评估） | 固定工作负载流/次序，只让网络决定时钟；逐 link 同步阶段、动态分派和 bounded packet pools 进单个 persistent GPU kernel，池空余不足显式失败。H20 比并行 CPU SimAI/ns-3、模拟单 collective 和工作负载，另有 8 GPU 同步 RL 实机校对；仿真能耗/流重排和 lossless transport 假设不能外推到动态线上拓扑或异步训练。 |
| [Execution-Bound Authorization](https://arxiv.org/html/2612.00103v1) §§2.3、4、5–6 | 2 + 2 + 3 = 7，深入；仅报告 Ch72 | 网关的 permission scope 和独立核准的精确 action 是不同输入；一次性许可与持有人/策略有效期、结果收据共同形成防御合同。安全证据以网关和审批状态可信、有效覆盖与原子消费为前提；AgentDojo 模拟中的 oracle/自动批准结果不相等，工具超时后状态 unknown 也不等无副作用。不是生产授权能力证明。 |
| [HalfBit](https://arxiv.org/html/2612.00416v1) §§3.1–3.5、4、5–6 | 2 + 2 + 2 = 6，标准；仅报告 Ch35 | 当 BF16 权重仍有副本而丢失 optimizer 单 shard，异主机保每行/列二阶矩 summary，并额外量化保热行 momentum，恢复方向/scale 而非精确重放。作者丢 shard 回放并按 200 步轨道、4 个无故障扰动参考估 lag；不同训练阶段/布局有不同拐点，物理吞吐开销是估算。不替代多机灾损 checkpoint；不等 bitwise optimizer state，也不保证邻近阶段的最终质量。 |
| [Certified Soft Aggregation over Facets](https://arxiv.org/html/2612.00507v1) §§2、3.1–3.2、4.1、5–7 | 2 + 2 + 2 = 6，标准；仅报告 Ch76 | 全局 top-k 会偏向少数 facet；每 facet 维护可合并 max-shift 的 numerator/denominator，在数值有限精度不声称 exact。删除 anchor 仍需扫描该 facet。截断边界由实际校验的 omitted softmax mass × value range 发给各组；sketch 只提案，超许可修复。评论等三服务语料的受限测量，读入比例来自带分数顺序候选假设，不是通用 RAG 答案正确率。 |
| [Copula](https://arxiv.org/html/2612.00629v1) §§3.1–3.3、4.2–4.5、5–6、附录 A | 2 + 2 + 3 = 7，深入；整合 `AGENT-WORKFLOW` [Ch81 Durable Execution 与 Replay](../../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay) | 地址含共享组、已声明输入请求身份和 occurrence；恢复时复用持久记录，新组隔离独立重复。在不重读同一地址、不探阅未读样本且请求身份完整并假定不同地址独立时，单 run joint law 不变；跨 run 有意 coupling，配对差方差只有正相关才降，重复估均值必须防虚假独立。延迟依赖控制流不在保证内。作者 A/B、prompt optimization、数据迭代和 code agent workload 的有限节省不替代真实环境稳定性。 |
| [SpecRouter](https://arxiv.org/html/2612.00644v1) §§2–3、4、5.1–5.4、7 | 2 + 2 + 2 = 6，标准；仅报告 Ch48 | 预测不同 drafter 的可提交长度与设备/批形状上的成本分离；greedy 情形可离线在同 target 序列算各候选反事实标签，不要求线上遍试，随机采样另有条件期望。固定模型、16 负载，A40/H200 迁移仍需重新量 cost；预测读取、校准耗费、切换成本不可跳过，省的是 proposal 成本，不授 verifier 放弃校验。 |
| [RONDO](https://arxiv.org/html/2612.00673v1) §§2.4、3.1–3.2/Fig.3、4–5 | 2 + 2 + 2 = 6，标准；仅报告 Ch46 | 请求级 latent、局部积分网格/step、只读 conditioner 驻留；连续 batch 跑到最早某请求完成时再重排。按剩余工作分桶减少成段退化，启动条件和稀负载积攒会改延迟。pi0.5 配 8×Ascend 910C，闭环 fleet 是仿真；控制 cadence 与块送达不是实机安全或通用 VLA 质量证明。 |
| [Coding-Agent Leaderboard Harness Audit](https://arxiv.org/html/2612.00693v1) §§3–5、7 | 3 + 1 + 3 = 7，深入；仅报告 Ch66 | model×harness 四格差分才检测 interaction，要求同任务、模型检查点、harness 配置、预算/重复政策和时间协议，按 task 配对误差。两公开榜前 20 部分有拓扑闭合四格但没有干净对照；不能定谁更好，也不把补几条历史得分等同统一重跑。 |
| [SiftMax](https://arxiv.org/html/2612.00706v1) §§2.2、3.1–3.2、4.2–4.4、5 | 2 + 2 + 2 = 6，标准；仅报告 Ch76 | 把量化 IP 边界传到 token max、文档 MaxSim，再用 1-bit 初筛和多 bit 条件细化；结果是量化分数仍有误差。固定 dense 候选基准在特定 MaxSim-ranking recall 的 QPS 比较，不是 corpus 真正召回、精确 rank 或通用部署。 |
| [ASHE](https://arxiv.org/html/2612.00764v1) §§III-A–C、IV、V、假设 | 2 + 2 + 2 = 6，标准；仅报告 Ch38 | 所有放置合成同一 stage co-location 连通分区，RDMA 共享对象在组件内仍保逻辑 stage offset，各 rank 后台处理本段 elastic averaging。要求跨组参数顺序相同和本地 stage 在组件连续；去组间 barrier 不等同步 SGD 或任意 staleness 保证。32 GPU 异构下有配置无法用全量，分别比较匹配 batch 的 throughput 与等时 loss；不是逐 GPU 等布置纯因果。 |
| [Shared System Prompt Eviction](https://arxiv.org/html/2612.00909v1) §§II-C、III-A–G、IV | 2 + 2 + 3 = 7，深入；整合 `INFER-PAGED-ATTENTION` [Ch47 Prefix Sharing 与 Copy-on-Write](../../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write) | 当同一可复用只读 prefix 已按共享页一次驻留，单请求免逐出不等再占一份私有预算。对照用 Nebius 固定 SWE-agent 归档窗口，没有运行 agent；公开/免除/相同总读入跨度三种分账，四个模型测工具说明回忆与下一命令格式，有少数 private history 指标不支持不变。共享前缀延寿争用、私有 CoW、隔离及真实完成率/并发均需另测。 |
| [SWAN](https://arxiv.org/html/2612.00940v1) §§3.2–3.5、4、5 | 2 + 2 + 2 = 6，标准；仅报告 Ch48（工具流转对照） | 将精确参数相等扩为“可证宽结果覆盖真实读请求，并能精确投影”；依赖 footprint 的真实版本、纯读语义与失败回原串行。相同 probes 才有相对 exact-match 可服务集合包含关系，不等批预算和全程延迟占优。SWE-bench/BIRD/GAIA 的有限验证不授写入投机、跨版本复用或外部副作用。 |
| [Greedy Evaluation Noise](https://arxiv.org/html/2612.01085v1) §§3、4.1–4.4、5–6、Tables 3–4 | 3 + 2 + 2 = 7，深入；仅报告 Ch66 | Qwen3 1.7B/GB300 HTTP 探索与 4B bf16/固定 caps 的 Blackwell 离线预注册对照分开。输出字串一致、评分 flip、均值 gap 是不同合格条款；跨卡 confirmatory pair 与 order/cold compile 的描述切片分开。batch invariant 在同内核表家族局部通过、GB300 仍不；还需固定截断和 evaluator 随机种子，不能把一次 warm greedy 的地板当通用 repeatability。 |
| [CAR-KV](https://arxiv.org/html/2612.01105v1) §§III-C、IV、V | 2 + 2 + 2 = 6，标准；仅报告 Ch55 | 在已选视图下度量新视觉项的边际 attention 重构质量，不按静态全排序；跨轮仅传当前所选之缺失项，接近的是独立构造相同 sparse 视图而非 dense 结果。Qwen2.5-VL/LLaVA-NeXT 具体 VQA/原型、逻辑带宽和 P50 follow-up 不等混合在线 SLO；视图/encoder 变更须失效。 |
| [Refusal Loop](https://arxiv.org/html/2612.01151v1) §§2.4、3、4–5 | 2 + 2 + 3 = 7，深入；仅报告 Ch72 | 安全层拒绝只证明违反装载 policy，不保证 policy 自身源于权威。运行机构需要让争议走独立可信证据、明确修正与再审批，不能让 actor/refusal 提示互相带入新权限。以 AgentDojo 归档状态控制可见证据、采样和实际 effect；恢复与错误写入的 trade-off 不外推到真实服务。 |
| [Execution Evidence / WITNESS](https://arxiv.org/html/2612.01175v1) §§2.2、3.2–3.4 定理、4.1–4.7 | 2 + 2 + 3 = 7，深入；仅报告 Ch78 | prose 工具说明不是后端语义证据；在隔离、可比后端和版本约束下，以可核证据缩小可能语义、由可信 gate 决定提交，仍不确定则停/升级。状态竞态和未完成 action 可让安全读与隔离执行看起来相同，不能自动签重试。以模拟支付/工单和有限版本证据为例，不认证所有外部生产 API。 |
| [ForkTide](https://arxiv.org/html/2612.01191v1) §§3–6、7 评价与范围 | 2 + 2 + 2 = 6，标准；仅报告 Ch81 | immutable ancestor 作为可共享对象，私有分支只恢复 adapter 管辖的工具边界状态；到达处再用工具 contention/cold start 区分同机 COW 与租约保护的迁移。GoogleTest、pytest、Git 等 adapter 的阶段对象/可追溯产物限定；不支持任意内核状态、进程中途透明快照和权限旁路。 |
| [Preserving Optimizer Updates When Experts Move](https://arxiv.org/html/2612.01222v1) §§3.1–3.4、4.1–4.5 | 3 + 2 + 3 = 8，深入；整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 EP动态放置](../../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) | 同 gradients 也可能归约次序不同而改变 clip 与更新；保持逻辑 token/聚合与 backward 写入契约，新位置产生 native chunk partial 并送原 rank/launch/slot，固定 rank group 复原 clip 再由当前 owner 更新；跨槽 DDP 缩放反例说明只改归约不够。实验限数种 Qwen3/OLMoE/Granite、匹配 slot/核、迁移前后检查和单次 step/workload，不是可任意重分片或异构。 |
| [AttnEx](https://arxiv.org/html/2612.01233v1) §§3.1–3.5、4、5 | 2 + 2 + 2 = 6，标准；仅报告 Ch43 | 稀疏 attention indexer 自身也昂贵；以逐层 coverage-loss 预算分 heads、变 head 数评分，再做单遍 streaming top-k，而不是所有层同一索引容量。coverage 是校准代理、不会保证输出等价；稀疏 indexer 测量与端到端其他成本分开，目标模型/长度变动须复验。 |
| [Dual-Band Attention](https://arxiv.org/html/2612.01823v1) §§III-A–C、IV-A–C | 2 + 2 + 2 = 6，标准；仅报告 Ch43 | 双带规则采样补单反对角遗漏，折叠向量与融合实现避免物化，再把可变块支持压到 CSR mask。与 XAttention 共享同等保留数的局部选择对照；A100 等在有限模型/层/128K 条件测 mask 与 sparse-attention 时间，近似块分仍可能漏关键项；不拿微核测速作完整服务时延。 |
| [EnterpriseSim](https://arxiv.org/html/2612.01881v1) §§3–5、Tables2/5/6 | 2 + 2 + 2 = 6，标准；仅报告 Ch66 | 把用户目标、SQL invariants、未经许可的 commit、重复、clean exit 分账；pg 回放的 action 请求、actual row diff 与状态 hash 是 evaluator 证据，不由文字理由替代。模拟多部门事务、有延迟/竞争的受控对照支持独立 grading 层；CLI/hints 与 gate 差异不证明任意企业系统合规。 |
| [SealKV](https://arxiv.org/html/2612.02036v1) §§3–5、附录实验 | 2 + 2 + 2 = 6，标准；仅报告 Ch45 | recent 未封块与 sink 保 BF16，满块才做 trellis quantization，并将码读取与 attention 内核衔接；不需要离线校准不等无编码开销，cache bytes 也不是峰值 HBM。Qwen 有限长推理和硬件对照，低 bit 的质量损失、写入成本和有限窗口约束仍在。 |
| [Anchor](https://arxiv.org/html/2612.02283v1) §§3.1–3.3、4、5.1 及限制 | 2 + 2 + 2 = 6，标准；仅报告 Ch45 | 技能 prefix 摘要同时保知识重构和工具动作；顺序切换目标会损记忆，蒸馏加持续重构。按窗口出每层虚拟 cache、冻结底模的 K/V 投影；离线训练/H200 与在线复用分别核。DomainBench 的工具 F1 是已知技能可观察下的 proxy；SWE-Skills 上所测压缩没有超过 no-skill 基线，任务 headroom 的差异不能外推；不当作权限缓存或稳定基座等价。 |

## 其余标准审阅样本

| 精确材料与位置 | 分项及 Books | 采用边界 |
| --- | --- | --- |
| [Gradient-Aware Scheduling](https://arxiv.org/html/2612.00091v1) §§2.2–2.5、3–4 | 2 + 2 + 2 = 6；仅报告 Ch33 | 把生成长度和 rollout 版本落后连到 stale policy divergence，校正与限 lag 分开，作者在 MBPP 受控异步 rungs / 多 seed；不能作任意难度·曲率关系或实时吞吐证据。 |
| [Defense Reporting Audit](https://arxiv.org/html/2612.00254v1) §§3–6 | 2 + 1 + 2 = 5；仅报告 Ch66 | 三个独立取样框比较的公开论文很多缺 attacker access、适应性对照和 judge 验证；模型双编码又有作者逐码确认，定向样本不等全领域或漏洞实测。仅保防御评价元数据。 |
| [Document Transcription Causal Audits](https://arxiv.org/html/2612.00531v1) §§3–6 | 2 + 1 + 2 = 5；仅报告 Ch66 | 固定目标像素只换周围数量、同目标核可读性，发现统计/算术一致的错读可蒙过下游校验；限定少数实际财经文档与受控改页，不能由校验一致代视觉 provenance。 |
| [Continual Orchestration Bench](https://arxiv.org/html/2612.00604v1) §§3.1–3.3、4–6 | 2 + 2 + 2 = 6；仅报告 Ch81 | 重复跨服务流程的组织规则可改而工具目录不变；固定任务环境分变更前、shock 和恢复，旧经验可能留错。模拟企业成功/成本不证明真实业务政策适配。 |
| [CBCL](https://arxiv.org/html/2612.00741v1) §§3–5、资源限制 | 2 + 2 + 2 = 6；仅报告 Ch83 | 动态安装 content-addressed 的有限可判定协议，且有共同 verifier 看见最终到达的签名消息才有 accountability；合法消息与事实真假、资源消耗、业务许可不同，不是通用 Agent 互操作实现。 |
| [QC Rewind](https://arxiv.org/html/2612.00779v1) §§3.3–3.5、5–7 | 2 + 2 + 2 = 6；仅报告 Ch51 | SGLang thinking 若早于 commit 有窄检查政策可撤销并从保留 prefix 续算，无需独立快照；预算耗尽及普通全文 hallucination 识别的反证须保留。模型/任务窄，已流出的结果或外部 action 无法撤回。 |
| [Instinct-Reranker](https://arxiv.org/html/2612.00868v1) §§2.3、3.2、4–5 | 2 + 2 + 2 = 6；仅报告 Ch76 | 同独立候选输出同时做排序及选择/空证据决策，相对 rank 与跨查询阈值分账；多个 rank/decision 基准，prior shift 仍需独立标定；高概率本身不授事实或拒答。 |
| [HybridSpec-CUA](https://arxiv.org/html/2612.00870v1) §§3.2–3.4、4、限制 | 2 + 2 + 2 = 6；仅报告 Ch78 | 弱提案与强 review、按后果升审，不将所有写都归“可撤回”。OSWorld/WeaveBench 是受控场景，semantic review 和 forward correction 均不保证结果等价、权限或真实环境可恢复；不复刻操作。 |
| [Speculative Loop](https://arxiv.org/html/2612.00989v1) §§3.1–3.3、4.1–4.3 | 2 + 2 + 2 = 6；仅报告 Ch48 | 共享循环层在浅层起草、按目标深度验证，深度与窗口联动；更多接受 token 可吞掉算力收益。Huginn/Parcae/Ouro 固定 checkpoint；复用既有计算须额外充分条件，不以循环层相同批准所有 hidden cache 复用。 |
| [Proceeding After Seeing](https://arxiv.org/html/2612.01056v1) §§3.1–3.3、4、5.1–5.5 | 2 + 1 + 2 = 5；仅报告 Ch66 | 真/假同句话的仓镜像、已读反证和是否在行动前纠正分别测；真实仓样本上的对照不证明面向任意用户或权限的 policy，探针分也非真实 task 成功。 |
| [EGBO](https://arxiv.org/html/2612.01200v1) §§3–4、5.1–5.5 | 2 + 2 + 2 = 6；仅报告 Ch76 | 固定召回证据与 reader，仅训练组织证据的结构蓝图；预付 reader execution 评估用于 RL 代理奖励，保固定 reader 族/多跳 QA 范围；不能把冻结证据上的提升当检索或全流程预算改进。 |
| [MOV-Evol](https://arxiv.org/html/2612.01258v1) §§3.2–3.4、4–5 | 2 + 2 + 2 = 6；仅报告 Ch77 | 来路可回查的经验先归并适用条件，再区分指导/补充/冲突，离线用 outcome 检验新版本；ALFWorld 与有限域实验不能授任何自主权或真值；仍要另测错经验组合。 |
| [CARVE](https://arxiv.org/html/2612.01288v1) §§2.3、3–5 | 2 + 2 + 2 = 6；仅报告 Ch45 | 稀疏 recompute 从单 token 变为交互的 chunk pair，并显式压噪的 KV scale；共享实体可能误导，检索输入构成也影响回归，离线质量或 TTFT 不保证通用原始 KV 无损。 |
| [Muse](https://arxiv.org/html/2612.01295v1) §§2.2–2.3、3.1–3.3 | 2 + 2 + 2 = 6；仅报告 Ch55 | 云端先问可复用视频记忆是否够，缺证据才触发端上传；Jetson NX/A40 的受限 uplink 模拟，熵只代理不确定、额外帧选择会漏证据，不当作真实网络成本或隐私证明。 |
| [zk-Sable](https://arxiv.org/html/2612.01392v1) §§3–6、实验限制 | 2 + 2 + 2 = 6；仅报告 Ch72 | 把已承诺的整数 transformer 推理与每个批请求私有 proof 分开；以可信绑定的 verifier/equivalent circuits 为前提，固定开源权重/已测 GPU proof setup/cost，不证明模型回答真值、外部 tool effect 或任意模型可替换。 |
| [Yuanbao-Reranker v1.5](https://arxiv.org/html/2612.01429v1) §§2.1–2.4、3–4 | 2 + 2 + 2 = 6；仅报告 Ch76 | FFN/可用时 GQA 与深度一起裁剪，在全深恢复阶段给前缀排序监督，再截短输出稠密产物，保持 scoring 接口。任务面板 nDCG 退化可见且 FLOPs 是分析量；不承诺真实吞吐与新域阈值。 |
| [DC-Bench](https://arxiv.org/html/2612.01503v1) §§2–5 | 2 + 2 + 2 = 6；仅报告 Ch66 | 固定当前观察只改早期决策必要事实，配对行动必须翻转；分开记忆可检索性和固定读出策略正确用事实。八域复合模拟/双边样本不证明实机长期记忆，提取成功非实际使用。 |
| [Mighty Models, Terrible Teammates](https://arxiv.org/html/2612.01514v1) §§3–5 | 2 + 1 + 2 = 5；仅报告 Ch82 | 隔离成功与是否把私有约束传递给下游分账，controlled transcript 固定表述长度/语气，看任务接管反退。合成关系和有限 frontier 模型，不等真人协作或行业绩效。 |
| [PéPITE](https://arxiv.org/html/2612.01720v1) §§3–4/Table 1–2 | 2 + 2 + 2 = 6；仅报告 Ch43 | 保留原 2D 坐标并用 image-only selector 以便多请求重用；ScreenSpot-v2/Pro 与同预算随机裁剪及缩图比较。剪掉一半 image token 也不省 vision encoder，仿真吞吐和 UI grounding 不认证任意图小目标或线上 SLO。 |
| [AlignKV](https://arxiv.org/html/2612.01782v1) §§2–4、Flag-in-Haystack | 2 + 2 + 2 = 6；仅报告 Ch45 | 逐 token 淘汰会把不可替代字符串切碎，改按块保留并用 FullKV future-use 监督和 anchor 选择；锁样集后新 128 个 32K 序列压力案例只测 exact readout，不能等同所有开放任务或所有压缩准确率。 |
| [ReleaseSynth](https://arxiv.org/html/2612.01824v1) §§2.4–2.5、3–4 | 2 + 2 + 2 = 6；仅报告 Ch27 | 版本差拆解出功能单元，构造可以运行的较大功能目标；reference 与 teacher trace 可验性筛过仍有选中偏差，benchmark gain 不证明完整版本交付或跨组织可维护。 |
| [Code Slop](https://arxiv.org/html/2612.01914v1) §§3.2–3.3、4.1–4.3、限制 | 2 + 1 + 2 = 5；仅报告 Ch66 | 在同任务分别测 spec utility 与静态代码体量/复杂度/债务，比较末尾和途中 monitor-trigger cleanup。SWE-EVO/三模型/三 seed 的受限结果不保证静态指标就是人类接手成本，不自动触发真实仓大范围重写。 |
| [D-ACR](https://arxiv.org/html/2612.01976v1) §§3、4.1–4.3 | 2 + 1 + 2 = 5；仅报告 Ch77 | 查询时选择相邻对话片段而非写入时固定切块；记忆基准及不同 retrieval units 的对照，历史编排与预算会影响结果，不能当当前事实或权限 truth。 |
| [Selective Feedback Retrieval](https://arxiv.org/html/2612.02064v1) §§3–5 | 2 + 1 + 2 = 5；仅报告 Ch76 | 先取第一轮证据句，再以 residual query 补找外部候选，不从生成式 reasoning chain 强行扩出无证信息。固定检索器与几项 multi-hop QA 的补证对照，不证明已读完必要证据或任何 domain 都更便宜。 |
| [When Does Feedback Help?](https://arxiv.org/html/2612.02313v1) §§3–5 | 2 + 1 + 2 = 5；仅报告 Ch66 | 同失败边界区分执行结果、评分、自己反思、LLM review、生成的测试和人类 hint；难度/初始状态塑造收益。受限 coding problems 不等真实软件运维或 universal feedback ranking。 |
| [AETHON](https://arxiv.org/html/2612.02318v1) §§3–5、Data Partition | 2 + 1 + 2 = 5；仅报告 Ch72 | 轻量输入层在模型调用前记录声明阈值，验证内与四个外部样本的判别力显著分离，属于同既有观察重分析。不能声称替代可信来源许可或完整输出防护，不记录可操作攻击。 |
| [PickPack](https://arxiv.org/html/2612.01902v1) §§3、4.1–4.3、5.2–5.7 | 2 + 2 + 2 = 6；仅报告 Ch43 | 先把 Q–K 相对位置映回训练窗口，后用当前 tile 映射分数与已保留 tile 摘要判断能否跳算；不是独立于映射的统一稀疏掩码。分开同映射 dense/sparse 和 4M 的有限检索评价；固定 Qwen 等模型的任务/硬件结果不是业务质量、容量或线上 SLA。 |
| [World Decision Model](https://arxiv.org/html/2612.00802v1) §§3.2–3.3、4.2–4.5、6–8 | 2 + 2 + 2 = 6；仅报告 Ch72 | Actor 独立的防御核验器从可信任务授权与可见执行记录建立决策状态，区分对副作用的预测、批准建议和可信 gate 实际放行。四种归档评估与消融不能证明主动取证、闭环阻断或线上授权效果；正文印制 Nov15 不是可证公开日，认领官方 12/02 New。 |

## 同日修订与确证外部发布

| 精确材料与位置 | 分项及 Books | 仅采用版本增量 |
| --- | --- | --- |
| [Within-task Hazards of AI Agents v2](https://arxiv.org/html/2611.32415v2) §§4.1–4.2 定理9–12、§§5–6/表2、附录 C vs [v1](https://arxiv.org/html/2611.32415v1) | 2 + 2 + 2 = 6；仅报告 Ch66 | 新增终点成功率相同却有不同前缀规律的观测等价构造，以及同实例换长度、固定 checkpoint 的确切检验；受控任务四项试验说明要区分长度与题词措辞，作者预注册是内部时间记录、非外部签时。METR 二次分析只识别终点曲线，不能外推实际逐步 hazard。 |
| [Decomposing Prompts into Reusable Scaffolds and Task-Specific Residuals v2](https://arxiv.org/html/2502.14211v2) §§3.1–3.6、4.1–4.3 vs [v1](https://arxiv.org/html/2502.14211v1) | 2 + 2 + 2 = 6；仅报告 Ch81 | 邻版把整提示顺序迁移拆成跨域共用 scaffold 与任务残差两个可分别评估的对象，分开共享骨架的迁移与适配后提高。不把受限任务误差改进当新场景零样本或可跨版本复用任何 Agent 系统 prompt；不采用专门应用案例。 |
| [CXL Shared KV v2](https://arxiv.org/html/2609.10790v2) §4.9 vs [v1](https://arxiv.org/html/2609.10790v1) | 2 + 2 + 2 = 6；仅报告 Ch55 | 新增拆开的 prefill/decode pod，通过 shared CXL 区或 Mooncake/RoCEv2 传同次请求 KV，只测原请求 TTFT 含搬运；这不是此前的跨节点 prefix reuse 实验，没有同一分支验证的 cache hit/混合负载结论。写入、复制及 gather 路径限制另算。 |
| [Octopus v3](https://arxiv.org/html/2611.06956v3) §4.3/表5、附录 B/表11 vs [v2](https://arxiv.org/html/2611.06956v2) | 2 + 2 + 2 = 6；仅报告 Ch82 | v2 已有训练 policy 与 fork 对照；v3 的真实新证据是同 runtime 的 Qwen3.6-27B 仅以提示学调用，无额外训练，比较同模型单长窗与多次独立短窗再汇合；检索预算/策略提示并非全部相同，不能孤立归因给某微小机制，也不证明所有大小模型无需训练。 |
| [MolmoWeb 2](https://allenai.org/papers/molmoweb2) §4、表6–7/10 与 [Ai2 发布](https://huggingface.co/blog/allenai/molmoweb2) | 2 + 2 + 2 = 6；仅报告 Ch33 | 官方发布 `2026-12-02T15:46:01.261Z`（北京时间 23:46）。并行分开 rollout/训练、允许途中刷新；任一 turn 越过允许版本落后时丢弃整轨，保留样本做带校正更新。缺可信 deterministic ground truth 的站点依赖受限截图/轨迹 judge；附表小模型同步/异步对照不可作全模型因果或公网站点自治保证。家族发布不是所有 artifact 的各自 UTC 时间。 |

## 已核非入选与邻版

- 分层范围外：普通编译器/并发验证、通用 ASIC 与分布式理论，没有 foundation model 执行合同；[Linux Hotness Fragmentation](https://arxiv.org/html/2612.02176v1) 只提供合成 Linux reclaim 证据，不能由 cgroup 类比认领 LLM runtime。本日 Cross 的 2612.00193 是量子误差校正，不进入主线。
- [RouteFlow](https://arxiv.org/html/2612.00386v1) §2 的 DAG 调度和分档路由主要限 templated LongCoT；本切片不把现有依赖图组合及普通 serverless 执行当新增控制机制。[LeanExplore Bench](https://arxiv.org/html/2612.00494v1) 专用 declaration retrieval，不外推通用工具发现。[GovernRAG](https://arxiv.org/html/2612.02208v1) 的治理契约描述复用既有允许集、版本散列、evidence checking，工业维护集不能支撑新兼容/安全保证。
- 越界或不用于系统采用：临床/生物、agent 攻击、提取与规避能力等不转写；科学助手应用与本切片不重收。已协调将 2612.01273 DiLoCo MoE 交其他作者，不在本文件算一遍。另有 2612.02368 训练/模型序列压缩；不因带推理效果改算独立系统家族。
- [DropKV v2](https://arxiv.org/html/2610.22130v2) 相邻精确 HTML 的正文实质差异停在数学记号/排版；[Superfluid v2](https://arxiv.org/html/2611.17753v2) 受检主文完全一致，均不重复收。
- [Slate-ANN v1](https://arxiv.org/html/2612.00002v1) 论文原件确在 12/02 首次可证公告（7/09 为提交）；但微软 [v0.0.2](https://github.com/microsoft/Slate-ANN/releases/tag/v0.0.2) 正式发布于 7/06 20:54 UTC（北京时间 7/07），[该 tag README](https://github.com/microsoft/Slate-ANN/blob/v0.0.2/README.md) 已公开布局/elevator reads/窄向量编码/PQ proxy 与精确 rerank。12/02 可定位的 SIFT1M 有限结果不重新认领机制，也不足以改变现有 Ch76；本行不入候选。
- [Beyond Equivalence RTL](https://arxiv.org/html/2612.01783v1) §§2–5 仍仅在六种通用 RTL 中让 Agent 优化 cycle 排程；固定 I/O contract 是既有边界，未引入 LLM accelerator 或一般 Agent 执行合同。
- [CacheScout v2](https://arxiv.org/html/2608.14624v2) 与 v1 同属 agent transition learner、retention ranker 与 prefetch 组合；仅已确认重写及消融名称变动，未认领新家族。[cμ Serving v2](https://arxiv.org/html/2611.04807v2) §6.4 调整 H800/vLLM 配置、计入调度器实际开销，但 v1 已用实机生产 traces，不能记作由仿真跳到实机；暂不按硬件/模型更换重收同一调度机制。
- 专用科研任务 [2610.01618 v2](https://arxiv.org/html/2610.01618v2) 未打出与专业使用域独立的 Agent 运行或工具合同；不从文中评价任务扩大来源。未发现独立同日的 vLLM/调度器 release 触发，不将论文中的运行依赖抬为 12/02 工程发布。
