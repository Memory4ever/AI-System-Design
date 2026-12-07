# Daily Research — 2026-11-14

**规范：** V3
**窗口：** 2026-11-13 ～ 2026-11-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-20T14:39:16+08:00

## 1. 结论

本窗最值得保留的是四处责任边界：执行参数布局并不决定 optimizer 更新粒度（Ch39）；改变专家驻留和搬运不必改模型路由（Ch54）；阶段就绪也不代表此刻可开工，短时预测的更紧截止请求同样可能被不可抢占工作阻挡（Ch56）；日志里有完整事件也不等于它已经进入派生状态（Ch81）。四处均有实际书稿落点与写后独核；不由局部原型或软件回归推任意硬件、硬实时或 exactly-once。

这批证据也说明量测对象不能混用：SubGPU 的配置前沿是模拟、Cairn 的两服务器为同一物理机的 VM、GC-MoE 的微基准不是完整 serving；Host KV 的恢复可改善中位数却使尾部变差，MoE 布局下统计质量在种子波动内也不等逐位相同。比较时应匹配实际 workload 和状态边界，而不是比较论文中各自最好的倍率。

117 个窗内家族已到达相应证据深度（111 个 arXiv，6 个机构／公开代码事件；109 项标准、8 项定点深入）；Books 4 项整合、28 项已有具体覆盖、85 项限证据留报告。12 分类的 887 个去重标题是导航，不是 887 项逐篇审阅；已判贡献的排除项和有界安全不采用留在原记录，精确日期与来源限制单独隔离，不能支撑全渠道无遗漏。当日已通过独立日级复核。

## 2. 来源覆盖

实际查询、保存原件与停止位置见[原始筛选](../_sources/daily-20261114/SCREENING.md)、`REQUEST_*.json` 和[续跑独核](../_sources/daily-20261114/REVIEW.md)。只查 Nov13 自然日与已触发的具名按需入口，不从 Weekly 反推。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 Research/RSS 的 Nov13 两项：Wallet 与 Shield；Wallet curl 403 后，作者与复核者各自恢复同一官方原文 | 已检查 | Wallet 进入候选；Shield 是已有客户应用叙述，无本项目机制差额 |
| SRC-ANTHROPIC | Research 列表及原文 Published Nov13；读 Design、Run、Report 与运行隔离说明 | 已检查 | 保指南及厂商实际运行边界；不以 updatedAt 重定日期，不搬早公开的事故 |
| SRC-GOOGLE-AI | Research Blog 当日 /teamwork 正文；DeepMind 列表第 1 页从当月至 Oct/Sep，七项模型/系统标题具名定日期；Publications 只给年筛选 | 受阻 | Hydrogen 产品页落 Nov13，拟采用的技术评价不具同版首公开证明；Publications 缺日级段。上述限制不否定已核 /teamwork |
| SRC-META-AI | Research 首屏可读项目名；Blog 第 1 页含 Jul/Apr/Mar 专题顺序与 Next，未给所需日期段 | 受阻 | 需明示日期的 Nov13 官方研究档案；不得用首屏没找到推零 |
| SRC-QWEN | 由当前站点 JS 确认查询参数；中英文 research API 各 41 项，范围 2025-11-13～2026-11-16，唯一 Nov 2026 条目为 Nov16 Qwen4-Max | 已检查 | 两目录未见当窗条目 |
| SRC-DEEPSEEK | Research/News 原件真实日期目录，动态到 2026-09-10，论文索引到 06-24 | 已检查 | 两范围未见 Nov13；页面运行时钟不是事件日期 |
| SRC-MOONSHOT | Kimi Platform Blog 日期至旧年；MoonshotAI GitHub 44 仓库，kimi-code 100 条 release 到 Jun4，另核五个活跃仓库的具名 release/公开事件 | 已检查 | v2.6.1 与 canary 共现两项独立修正，其中 #4883/#4907 同家族；#4868/#4844 源 PR 在窗外，v2.6.2 在北京时间次日；TCSExam f0518c3 是同 suite 的受限修订，不重算原家族 |
| SRC-TENCENT-HUNYUAN | 遵守既有平台 Stop，未重访受限目录、未换路径或执行者 | 受阻 | 仅在该限制明确解除后恢复，不授来源覆盖 |
| SRC-ZAI | Research 当页最新 Aug26、止于 2025-12 边界；官方 release 日期首项 Aug26、再至更早；GitHub org 53 项，无续页 | 已检查 | 两目录无窗内项；仓库活动指针不是逐 PR 历史 |
| SRC-BYTEDANCE-SEED | Research Blog 查看 Nov9 至早边；Publications 按新至旧，第一页 20 条（共 14 页）从 Oct25 到 Oct11 以前；GitHub org 67 项，无续页 | 已检查 | 所查目录无 Nov13，未读后 13 页旧题或将活动指针认成全历史 |
| SRC-BAIDU-ERNIE | 官方 Research 日期卡 Nov11/09/05 至更旧；具名 PaddlePaddle/ERNIE release 仅 2025-06-30 | 已检查 | 这两入口无本窗具体条目，不外推整个机构代码历史 |
| SRC-XIAOMI-MIMO | 主页可见 Paper/Blog 入口，三个具名文章页 恢复实际日期：V2.6 Sep22、Repeat Sep27、Code Jun10；GitHub org 18 项，无续页 | 受阻 | 未恢复可按日判定的完整官方目录，三个早条目不证明 Nov13 为零 |
| SRC-MINIMAX | 中英文技术博客列表至 Nov11/10 与旧界；Agent Tech Blog Nov17 直接到 Nov5；GitHub 41 仓库并核 mcode-agent-table 具名 public PushEvent | 已检查 | 公开 push b00862b 是不同于博客目录的窗内日志修复；不从没有 release 推没有提交 |
| SRC-ARXIV | 官方 pastweek 12 分类的 Fri 13 Nov 整组，去重 887 标题只作导航；限定模型、训练、推理、系统、Agent 与多模态/物理闭环主题，处理既有 81 份完整题摘与 42 具名尾项，记录跨类与版本 | 已检查 | arXiv 官方公告日已核；唯一具体较早正文线索 2611.15291 转下行，隔离不主张全球首发或全渠道无遗漏 |
| SRC-OPENREVIEW | 按需：仅核 2611.15291 点名的 TGiJpGVPNA 论坛记录及官方 API，不扫会议目录 | 受阻 | 论坛 challenge、API 403；缺是否更早公开、同版关系或当窗新增公开正文证明 |

## 3. 候选与判断

arXiv 公开日期使用封存官方 Fri 13 Nov 公告组，不用首次提交日期代替；精确正文均是 v1（个别 HTML 不可用时用同版 PDF）。机构公开事件按官方发布日期、原始 PR／PushEvent 或关联的版本识别。未证首公开或本窗实质差额的材料不进入此表。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PACER: GPU Excursion Management for ML Workloads](https://arxiv.org/abs/2611.17206) | 2026-11-13 | 把短 kernel 的供电瞬态与较慢固件 cap 分开；2+2+2=6 | 标准完成 | 仅报告：固定 MI300X 固件画像的诊断证据有用，不把硬件快路、按阶段分 cap 和单机调频推广成新的通用策略 |
| [SS-HSDP: Efficient and Flexible Sharded Data Parallelism via Runtime-Update Decoupling](https://arxiv.org/abs/2611.16467) | 2026-11-13 | 执行态参数布局和 optimizer 的更新单元分开；2+2+2=6 | 深入完成 | 整合：`TRAIN-ZERO`，[Ch39 对应论点](../../../../books/part-04-training-system/39-zero.md#分片粒度还要满足optimizer与参数结构) |
| [MegaOps: A Kernel Overlapping Framework with PyTorch-like Modularity and Megakernel Performance](https://arxiv.org/abs/2611.16248) | 2026-11-13 | 用可消费数据 tile 细化跨 kernel 的同步；2+2+2=6 | 标准完成 | 仅报告：保 CUDA 版本和调度进展依赖、专业 baseline 反退：不能把 semaphore 试验升成可移植执行保证 |
| [GC-MoE on SM120: Overlapping Expert-Parallel Token Dispatch with Warp-Level FP8xFP4 Block-Scaled MMA on Consumer Blackwell](https://arxiv.org/abs/2611.16219) | 2026-11-13 | SM120 重排 dispatch 与本地低比特矩阵计算；2+2+2=6 | 标准完成 | 仅报告：仅落实到这代设备的 operator，实现配置、epoch 驻留与 8 卡微测单列，未形成可归一跨 backend 的模型服务结论 |
| [Fast Serverless LLM Cold Starts by Sharing and Prewarming Startup Work](https://arxiv.org/abs/2611.16180) | 2026-11-13 | 把不可变 engine artifact 的共享与进程模板预热分开；2+2+2=6 | 标准完成 | 仅报告：同 host 双 VM 已发布 cache 和 CUDA 前模板是具体实验路线；process-local capture 及首写后退不支持平台无冷启假设 |
| [Recompute or Restore? Host-Tier KV for Multi-Model Agent Workflows on a Static-Graph NPU Serving Stack](https://arxiv.org/abs/2611.15126) | 2026-11-13 | 把同步 KV 搬运占用的时间纳入恢复与重算选择；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45 对应论点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复旧-prefix-要同时安排依赖前沿与批次带宽) |
| [SubGPU Pipelining: Intra-GPU Fine-Grained Spatial Parallelism for LLM Inference](https://arxiv.org/abs/2611.14904) | 2026-11-13 | 把图切分、独占 SM 配额和微批联合选择；2+2+2=6 | 标准完成 | 仅报告：模拟前沿与单卡通信仿真只支持配置探索，证据没有改变对多设备真实通信能力的判断 |
| [Tideway: Phase-Aware Tiered Memory Management for MoE Inference on Consumer Devices](https://arxiv.org/abs/2611.14848) | 2026-11-13 | 在共享层级池中按 phase 更换副本角色和图边界；2+2+2=6 | 标准完成 | 仅报告：保单 5090 与重现 baseline 的实现差异，仅作端侧方案证据，不宣可移植 paging/graph 合同 |
| [Broadcast, Don't Replicate: Eliminating Weight HBM in Datacenter LLM Serving](https://arxiv.org/abs/2611.17097) | 2026-11-13 | 用不循环的分层广播和动态 slack 替代每消费者权重复本；2+2+2=6 | 标准完成 | 仅报告：Ch54 已解释循环权重流、同步与 KV 另存；此处新 line 的分析 knee 对基线容量敏感，没有硬件实测支持改写已有结论 |
| [MoE Pretraining:Parallelism Layout Changes the Model, Not Quality](https://arxiv.org/abs/2611.15271) | 2026-11-13 | 把 MoE 布局影响的统计质量与逐位复现分开；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT`，[Ch35 对应论点](../../../../books/part-04-training-system/35-checkpoint.md#rng-state-为什么影响可复现性) |
| [Fewer Expert Transfers Without Changing Routing: Expert Eviction for MoE Offloading](https://arxiv.org/abs/2611.15842) | 2026-11-13 | 保持 expert 路由而改变搬运层的驱逐选择；2+1+2=5 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54 对应论点](../../../../books/part-05-inference-system/54-gpu-memory.md#模型持续大于显存时预取对象可以从-tensor-缩到-row-delta) |
| [Scaling VLA Serving Under Robotic Execution Constraints](https://arxiv.org/abs/2611.14969) | 2026-11-13 | 用近期到达与执行进度检查不可抢占阶段的短期裕量；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56 对应论点](../../../../books/part-05-inference-system/56-inference-scheduling.md#异质-dag-需要-readinessresidency-与-deadline-共享一条控制链) |
| [Mask-Pattern Position Augmentation: Training-Free Long-Context Extrapolation for Diffusion LLMs](https://arxiv.org/abs/2611.15029) | 2026-11-13 | 按 mask 密度选择 dLLM 位置变换而非搬用 AR 静态比例；2+1+2=5 | 标准完成 | 仅报告：单模型扩窗有训练窗损失与深处检索反侧，不改长上下文位置有效性门槛 |
| [Schedule-Calibrated Commitment Order in Blockwise Masked Diffusion Language Models](https://arxiv.org/abs/2611.15234) | 2026-11-13 | 剥离块日程制造的全局顺序相关；2+2+2=6 | 标准完成 | 仅报告：留等长非重叠条件下的分解；缺逐样本种子和 EOS，不能泛化到交错、回改及动态 schedule |
| [Janus-MOPD: Tracing the Student Learning Dynamics in Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2611.15341) | 2026-11-13 | 以域内外子空间和有效秩分解多教师学生冲突；2+1+2=5 | 标准完成 | 仅报告：这些是对训练阶段的解释量，未隔离教师/预算，也未把冻结证据转为稳定因果结论 |
| [Is the Importance Ratio Necessary for Stable Reinforcement Learning in LLMs?](https://arxiv.org/abs/2611.15404) | 2026-11-13 | 分开新策略似然门、旧 rollout 校正和信赖域；2+2+2=6 | 标准完成 | 仅报告：单次同 batch 的代数边界有效；速度差绑定特定重算基线，未证明其它 on-policy 变体普遍需要这一门 |
| [Privileged Information Does Not Guarantee Privileged Guidance: Auditing On-Policy Self-Distillation for Reasoning Models](https://arxiv.org/abs/2611.16064) | 2026-11-13 | 分开教师信息可用、目标传递与学生最终行为；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 对应论点](../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物) |
| [Rectified Looped Transformer](https://arxiv.org/abs/2611.16265) | 2026-11-13 | 共享 block 的反馈改为剩余步相关插值；2+1+2=5 | 标准完成 | 仅报告：受限 Pile/等深和独立增加循环对照保留；投影与有假设 bound 不签任意深度稳定 |
| [Outcome-Mass Alignment: Controlling Length-Dependent Trajectory Influence in Multi-Turn LLM Agent Reinforcement Learning](https://arxiv.org/abs/2611.16816) | 2026-11-13 | 轨迹拆行时分别控制 reward 人口和 loss 质量；2+2+2=6 | 标准完成 | 仅报告：两个环境中的拆分反侧表明只支持给定外部核算合同，不改 credit assignment 或推荐替换所有 optimizer |
| [Human or Synthetic? What a Fixed Budget Buys for Post-Training](https://arxiv.org/abs/2611.16895) | 2026-11-13 | 按相同标注费用而非相同样本数比较来源；2+2+2=6 | 标准完成 | 仅报告：保本轮三小模型两任务的费用区间与反侧，不把局部交点转成一般数据采购规律 |
| [Reasoning Supervision and Capability Retention in LoRA Domain Adaptation](https://arxiv.org/abs/2611.17072) | 2026-11-13 | 比较标签和完整 trace 监督对原有能力的保持；2+1+2=5 | 标准完成 | 仅报告：报告限定近域任务/适配长度控制及反侧；不同训练量使其不宜改写 LoRA 通用保持规律 |
| [Maximizing Capacity Utilization of LoRA Adapters for Mitigating the Learning-Forgetting Trade-off](https://arxiv.org/abs/2611.17191) | 2026-11-13 | 把 LoRA 配置 rank 与训练中真实谱利用率分开；2+1+2=5 | 标准完成 | 仅报告：作者选择的 Rényi 有效秩、正则起点和混域小模型只给有损工作点，不授一般容量/遗忘保证 |
| [Negative-Only Policy Optimization for One-Sided Verifiable Rewards](https://arxiv.org/abs/2611.17287) | 2026-11-13 | 单侧验证时只抑制可证伪负例，不把通过当示范；2+2+2=6 | 标准完成 | 仅报告：证据依赖 negative recall 和有组支持；两模型任务边界及大 k 反侧不授替换可双向验证的 RLVR |
| [Learning When Diffusion Language Models Should Regenerate](https://arxiv.org/abs/2611.17320) | 2026-11-13 | 检测扩散生成错误时允许重开与其互相约束的整块；2+1+2=5 | 标准完成 | 仅报告：Sudoku、有限迁移及所有 forward 预算只支持这种受限控制器比较，尚不能指定通用修复粒度 |
| [Read Once, Answer Many: Parallel Prompting for Shared-Context LLM Inference](https://arxiv.org/abs/2611.15130) | 2026-11-13 | 显式保每流可见性，使独立 decode 共享物理 KV 读取；2+2+2=6 | 标准完成 | 仅报告：需同请求合并与专用 mask/graph 支持；现有单实现结果不变成所有 prefix cache 的带宽保证 |
| [TraceKV: Policy-Preserving Low-Rank KV Cache Compression for Reasoning Vision-Language Models](https://arxiv.org/abs/2611.15569) | 2026-11-13 | 让压缩校准观察模型实际生成的轨迹，而不只拟合静态 KV；2+2+2=6 | 标准完成 | 仅报告：训练和额外校准改变了评价人口；只保决策误差反侧，不为特定秩搜索建立默认方案 |
| [The Noise Floor of a Quantization Comparison: Engine, restart, batch and kernel drift, measured against 8-bit and 4-bit effects in two decision models](https://arxiv.org/abs/2611.15671) | 2026-11-13 | 同时测量化导致的配对翻转和设备栈的背景差异；2+2+2=6 | 标准完成 | 仅报告：固定两模型的噪声底能提醒对照，而不能归纳任何模型/重启/批次都具有同一测量底 |
| [DISCERN: Preserve at Write, Resolve at Read for Persistent LLM-Agent Memory](https://arxiv.org/abs/2611.15729) | 2026-11-13 | 保留写入证据，按读取时实体、版本及资格消解；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#先对齐当前环境目标与表示) |
| [KVPath: Connecting Key-Value Representations Across Transformer Layers](https://arxiv.org/abs/2611.16072) | 2026-11-13 | 从底层 base 加逐层残差重建各层不同 KV；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45 对应论点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [Beyond Compressing Everything: Contrastive Memory Learning for Selective Context Compression](https://arxiv.org/abs/2611.16384) | 2026-11-13 | 用实际 query 区分同一原文的保留内容；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#从固定-latent-容量到按-query-分配读取预算) |
| [SoScale: Second-Order Scale Search for FP4 Quantization](https://arxiv.org/abs/2611.16426) | 2026-11-13 | 在硬件可表达的 scale 网格上按 layer 输出误差搜索；2+1+2=5 | 标准完成 | 仅报告：两模型/三格式的 calibration 结果并非任何调用路径都能兑现，未替换书稿的网格—布局合同 |
| [SignRot: LLM Quantization with Massive Outlier-Aware Sign-Adjusted Rotation](https://arxiv.org/abs/2611.16502) | 2026-11-13 | 用符号对齐与非对称零点缓解 Hadamard 后的粗量化空隙；2+1+2=5 | 标准完成 | 仅报告：仅报告目标权重/配置下可比与不可比对照，不赋所有层或 kernel 的低精度默认规则 |
| [Folio: Recoverable Multi-Resolution Context Folding for Long-Horizon Language Agents](https://arxiv.org/abs/2611.16627) | 2026-11-13 | 从可回查原事件派生分层 note/manifest，按预算 fold；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#连续-consolidation-必须保留可回放的-episodic-evidence) |
| [Sketching Language Models for Context Attribution](https://arxiv.org/abs/2611.17313) | 2026-11-13 | 在受限访问与稳定性假设下减少 leave-one-out 查询；2+2+2=6 | 标准完成 | 仅报告：条件理论界足以否定默认逐 token 暴力，但不能转写成任意模型的实用 trace 归因 |
| [CoReMem: Cost-Internalizing Memory for Successive Coding Tasks with Prospective Valuation](https://arxiv.org/abs/2611.17316) | 2026-11-13 | 把未来任务的实际消费与制备/读取成本纳入 memory 写入收益；2+2+2=6 | 标准完成 | 仅报告：固定 Python harness 和 actor 只给 prospective 评价证据，不替不同仓库、时长或成本的写策略 |
| [SideTaskBench: Measuring Unauthorized Side-Task Delivery in Coding Agents](https://arxiv.org/abs/2611.14548) | 2026-11-13 | 把授权修复与另一个效果的完成分开计量；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#outcome-witness-决定分数能够声明到哪里) |
| [When Evaluators of AI Agents Disagree: An Empirical Study of Native Scoring, LLM Judges, and Commit-Boundary Checks on tau2-bench](https://arxiv.org/abs/2611.14581) | 2026-11-13 | 让真实 write、任务分和 judge 各承担不同证明权限；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据) |
| [Cleaning an Agent's History Hurts When the World Still Holds the Error](https://arxiv.org/abs/2611.14654) | 2026-11-13 | 分开修复叙述和真正改变世界状态；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81 对应论点](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐) |
| [Termination Lag: Coding Agents Solve Early but Stop Late](https://arxiv.org/abs/2611.14960) | 2026-11-13 | 对每个不同 artifact 看首次正确与最后提交之间的退化；2+2+2=6 | 标准完成 | 仅报告：隐藏测试给 oracle 停止上界，并未提供可部署 stopping rule 或完整算费优势 |
| [CoLFA: Collaboration-Guided Lightweight Failure Attribution for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2611.14980) | 2026-11-13 | 用 handoff 依赖缩小 trace 归因候选；2+1+2=5 | 标准完成 | 仅报告：有限可见记录的来源与显现区分有诊断用途；不能据此决定无法观测的团队因果责任 |
| [guardscope: Measuring Which Actions Runtime Controls Check in LLM Agent Systems](https://arxiv.org/abs/2611.15223) | 2026-11-13 | 检查真实效果路径是否经过并执行控制，而非只统计拒绝；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 对应论点](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization) |
| [MemCredit: From Relevance to Utility for Decision-Time Memory in Long-Horizon Web Agents](https://arxiv.org/abs/2611.15600) | 2026-11-13 | 通过实际动作干预估计记忆片段效用而非语义相似；2+2+2=6 | 标准完成 | 仅报告：固定候选预算和限定环境有证，漏召与费用仍在；不写成普遍 arbitration 分数 |
| [Trained on What Screen Readers Cannot Read: Accessibility Debt in the GUI Corpora Behind Computer-Use Agents](https://arxiv.org/abs/2611.16107) | 2026-11-13 | 拆分 GUI 树覆盖与同屏最终动作选择的偏差；2+1+2=5 | 标准完成 | 仅报告：已明确两个语料的分母和可见定义，不把截面观察写成任务覆盖、时间趋势或模型能力 |
| [Reducing Batch Makespan for LLM Agent Workloads through Inference-Environment Coordination](https://arxiv.org/abs/2611.16661) | 2026-11-13 | 按实际 KV/递归占用联立环境与推理队列的入场；2+2+2=6 | 标准完成 | 仅报告：整批相位和 affinity 尾部受负载限定，仍是特定 rollout 系统的配置证据 |
| [Discovering Effective Agent Memory Designs through Program Evolution](https://arxiv.org/abs/2611.17068) | 2026-11-13 | 允许 memory 搜索调节 build、retrieve、compose 的预算位置；2+2+2=6 | 标准完成 | 仅报告：定义变化能改算法选中版本，但特定任务与 code 移植未授开放 Agent 稳定学习 |
| [CapLite: Prompt-Injection Defense for Small Language Model Agents without Model-Written Security Artifacts](https://arxiv.org/abs/2611.17115) | 2026-11-13 | 把写效力约束交独立授权器，不交给模型解释；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 对应论点](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization) |
| [When Both Sides Adapt: The Challenges of Evaluating Interactive LLM Systems](https://arxiv.org/abs/2611.17239) | 2026-11-13 | 把共同输入分布与模型诱导的人机输入分布拆成两个估计对象；2+2+2=6 | 标准完成 | 仅报告：保排序反转所需假设与选择偏差；未建立通用线上可识别性或 benchmark 失效定理 |
| [DiFiT: Distribution-Fidelity-guided Visual Token Pruning for Multimodal Large Language Models](https://arxiv.org/abs/2611.15069) | 2026-11-13 | 在同视觉前缀下按输出条件检查剪 token 后的随机翻转；2+1+2=5 | 标准完成 | 仅报告：有测量盲区和有限蒸馏解法；各 backbone 与训练计算不足以改写预算—精度—速度的一般关系 |
| [Prediction or Persistence? What Future-Prediction Scores Miss About World Models](https://arxiv.org/abs/2611.15082) | 2026-11-13 | 为世界预测器造同 encoder/读头的 persistence 对照；2+2+2=6 | 标准完成 | 仅报告：这个可检验的反侧只涉及配对检索，不是闭环动力学否定；保模型训练条件不齐 |
| [Keep Images in Sight: Visual Position Re-Anchoring for Long-Context MLLMs](https://arxiv.org/abs/2611.15100) | 2026-11-13 | 固定 tokens 单独改变远距 cached visual key 的位置相位；2+1+2=5 | 标准完成 | 仅报告：有限模型的部分恢复支持位置定位，不授无损或位置重写适用于其他缓存消费者 |
| [Duo: A Reciprocal World Model for Full-Duplex Interaction](https://arxiv.org/abs/2611.15131) | 2026-11-13 | 意图与播放时间共存，隔离未来泄漏并再提交 clean 历史；2+2+2=6 | 标准完成 | 仅报告：作者架构、蒸馏和运行时同时变化；有限人工回放和单机执行不定完整实时能力 |
| [Driving World Models Move the Camera, Not the Scene](https://arxiv.org/abs/2611.15260) | 2026-11-13 | 将相机运动与计划改变后的场景反应做成分立对照；2+2+2=6 | 标准完成 | 仅报告：同轨 retime/stereo 和局部通道干预仅支持限定反事实，不能认证横移、交互或交通安全 |
| [What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation](https://arxiv.org/abs/2611.15491) | 2026-11-13 | 分开预测长度、实际承诺步数、等待与动作接缝；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 对应论点](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约) |
| [CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models](https://arxiv.org/abs/2611.15602) | 2026-11-13 | 将共享世界几何与各视图外观生成分责；2+1+2=5 | 标准完成 | 仅报告：两视图及有限样例不能把共享代理变化升成多人通用一致性 |
| [UniSpark: Exploring Hybrid Attention for Multimodal Understanding and Generation](https://arxiv.org/abs/2611.16517) | 2026-11-13 | 隔离 noisy 候选写，继续生成只读 clean 已提交历史；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 对应论点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可复用的历史必须先排除标签与未完成状态) |
| [eDMD: Endpoint Distribution Matching for Few-Step Diffusion Distillation](https://arxiv.org/abs/2611.17194) | 2026-11-13 | 区分终点分布对齐和每一步去噪 guidance 的角色；2+2+2=6 | 标准完成 | 仅报告：有 exact denoiser 条件与有限图像比较，真实跨视频训练不享无条件梯度结论 |
| [Back to Pixels: Lifting Latent Video Diffusion into Pixel Space](https://arxiv.org/abs/2611.17336) | 2026-11-13 | 逐帧 pixel patch 避免等待时空视频块；2+2+2=6 | 标准完成 | 仅报告：只保相同数据对照的交互时延与 FVD 反侧，不把 codec 替换当全域吞吐改进 |
| [Fast Inference-Time Policy Refinement via Action-Affine World Models](https://arxiv.org/abs/2611.15011) | 2026-11-13 | 在固定动作附近以局部仿射近似求低成本修正；2+1+2=5 | 标准完成 | 仅报告：近似条件、成本人口和模拟边界不足以给真实动作最终控制权 |
| [AFTER: A World Model with Adaptive Fast--Slow Timescales for Error-Driven Retention](https://arxiv.org/abs/2611.15215) | 2026-11-13 | 快慢状态对不同持续时间的动力学变化保留不同响应；2+1+2=5 | 标准完成 | 仅报告：有限预测结果未建立真实闭环平稳性与域外适配上限，不指定通用快慢权重 |
| [Bind-WAM: Binding-Uncertainty-Guided Selective Future Imagination in World Action Models](https://arxiv.org/abs/2611.15368) | 2026-11-13 | 用线上可见性预测决定是否付联合未来建模成本；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 对应论点](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#future-to-action-通路要验证因果使用而非只看联合生成) |
| [ActionCodec2: A Streaming Action Tokenizer](https://arxiv.org/abs/2611.15490) | 2026-11-13 | 让动作码可在完整 chunk 前被控制周期消费；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 对应论点](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约) |
| [Marginal-Preserving Coupled Diffusion Composition for Long-Horizon Planning](https://arxiv.org/abs/2611.15585) | 2026-11-13 | 保单块边际、改变重叠块之间的噪声耦合；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 对应论点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#给并行边际补依赖共享随机条件与提交分组) |
| [Recover, Don't Just Continue: Learning from Feedback for Physical Failure Understanding and Correction](https://arxiv.org/abs/2611.15651) | 2026-11-13 | 将失败观察、原因、动作与恢复验证拆开训练；2+1+2=5 | 标准完成 | 仅报告：仿真和有限可取得标签支持分布错位修正，不授诊断文本执行许可 |
| [What Can a VLA Learn from the Agent That Calls It? Task-Level Experience Distillation for Embodied Navigation](https://arxiv.org/abs/2611.16246) | 2026-11-13 | 保整条成功任务意图，用屏蔽和停止教下游 executor；2+2+2=6 | 标准完成 | 仅报告：v1 有成功者选择及路径条件；后验 NavRAG-CE/第二轮修复不能倒灌，未推一般导航 |
| [EgoX: Egocentric Cross-Embodiment Manipulation with Embodiment Dreaming](https://arxiv.org/abs/2611.16728) | 2026-11-13 | 复用 trunk、保机体特有动作通路和目标示教；2+2+2=6 | 标准完成 | 仅报告：在五任务六机体的受限迁移验证，不成立为任意公共控制接口 |
| [SALA: Semantically Aligned Latent Actions Enable Dual-Axis Scaling of Embodied Foundation Models](https://arxiv.org/abs/2611.17110) | 2026-11-13 | 用语义软邻域引入非配对动作监督；2+1+2=5 | 标准完成 | 仅报告：用重建与软邻域对照限制采用；局部同域指标不证明机体间动作可互换 |
| [metalSPARSE: A 2:4 Semi-Structured Sparse GEMV Kernel for Apple Silicon GPUs](https://arxiv.org/abs/2611.14545) | 2026-11-13 | 用 Metal 有效少读字节换局部解包，专门支持 decode 路径；2+1+2=5 | 标准完成 | 仅报告：保持两精度/长窗质量及不同引擎的口径，不把 2:4 encoder 变成通用 tensor-core 改进 |
| [KernelMosaic: An Open Dataset and Agentic Framework for CUDA Kernel Generation](https://arxiv.org/abs/2611.14604) | 2026-11-13 | 训练包含已执行测试与修订过程，而不只最终 kernel；2+1+2=5 | 标准完成 | 仅报告：不同长度和工具费及 L3 未解说明仍是语料对照，不是同成本生产代码保证 |
| [Together Compiler: Continual Compilation for AI Inference](https://arxiv.org/abs/2611.14681) | 2026-11-13 | 结合便宜内核评估与持久 engine 的在线真实排序；2+2+2=6 | 标准完成 | 仅报告：有限厂商流量只支持用途分责，不能从 tier surrogate 推实际质量、净费和上线安全 |
| [SlipStream: Enabling HBF for GPU Systems by Mitigating the Latency and SRAM Overheads](https://arxiv.org/abs/2611.14776) | 2026-11-13 | 让预取追踪槽在 demand 实际消费时退役；2+2+2=6 | 标准完成 | 仅报告：拟 HBF 的规则内核模拟说明窗口上限，不是可部署实现或动态内存普遍行为 |
| [FIRE: Failure Isolation and Reliability for Production-Connected Experiments at Scale](https://arxiv.org/abs/2611.14962) | 2026-11-13 | 按真实依赖保真和副作用界限制定回放分层及取消；2+2+2=6 | 标准完成 | 仅报告：单生产推荐系统记录仅给隔离/观察接口的实例，不宣通用隔离或业务效用 |
| [TQIR: Trellis Quantization with Integer Reconstruction for Bandwidth-Efficient Edge LLM Acceleration](https://arxiv.org/abs/2611.15231) | 2026-11-13 | 分别选择存码、重构权重和输入算术位宽；2+2+2=6 | 标准完成 | 仅报告：合成 decoder 与模型 PPL 属不同层，未足以改写量化产物的实际跨硬件消费范围 |
| [Starscream: Reimagining LLM Sharding on AMD Instinct GPUs with GPU Partitioning](https://arxiv.org/abs/2611.15951) | 2026-11-13 | 在多 die 上按不同通信/shape 约束选择正交切分轴；2+2+2=6 | 标准完成 | 仅报告：与仅多逻辑设备不同；局部 AMD 拓扑和模型实验不给跨设备推荐 |
| [Local Coordination for Efficient Small-Model RL on TPUs](https://arxiv.org/abs/2611.16301) | 2026-11-13 | 近放 rollout、保全局优化和版本发布；2+2+2=6 | 标准完成 | 仅报告：短 step 和小模型的 host 开销边界保留，不推 TPU 全负载或去中心普遍更优 |
| [LazyWeights: Decode-on-Demand Edge LLMs](https://arxiv.org/abs/2611.17108) | 2026-11-13 | 低熵有损整数码与保持既有码的无损搬运分开；2+2+2=6 | 标准完成 | 仅报告：Jetson 实测、FPGA 原型、外存敏感性不拼成整体产品收益 |
| [Trait Hitchhiking in LLM Post-Training](https://arxiv.org/abs/2611.14683) | 2026-11-13 | 将组内质量权重变化与非目标行为响应分解；2+1+2=5 | 标准完成 | 仅报告：少量合成及限定提示人口只支持诊断，跨模型性状稳定性未证 |
| [RE-PRESENT: Evidence Triangulation across Alternative Candidate-Space Views for Efficient LLM Ensemble Inference](https://arxiv.org/abs/2611.14780) | 2026-11-13 | 对高分歧项改变呈现，再对同候选聚合证据；2+2+2=6 | 标准完成 | 仅报告：额外调用、同源误差和正确项缺失限制采用，不把共识当真值或通用协作机制 |
| [AutoAssumption: Searching over Assumptions Discovers ML-Systems Algorithms](https://arxiv.org/abs/2611.14844) | 2026-11-13 | 显式记录证明假设的依赖，变更后重核其后果；2+2+2=6 | 标准完成 | 仅报告：Lean 只证书面义务，规格与实现仍待独立验证；未给通用优化质量保证 |
| [Early Signals, Strong Decisions: Prefix-Guided Sampling for Parallel Test-Time Scaling](https://arxiv.org/abs/2611.14965) | 2026-11-13 | 按前缀评价信号分配候选广度与完整生成费；2+1+2=5 | 标准完成 | 仅报告：等 token 下的路线有前缀弱信号边界，不改端到端首轮容量和延迟估算 |
| [Same Task, Different Statement: When and How Reformulation Helps LLM Problem Solving](https://arxiv.org/abs/2611.14997) | 2026-11-13 | 在答案与约束保持不变时，对照等价改写与直接重采样；2+1+2=5 | 标准完成 | 仅报告：oracle 改写选择与可部署选择成本不同，不能把措辞差额当跨任务模型能力 |
| [EvoX: Rethinking the Agent Harness as a Runtime Policy](https://arxiv.org/abs/2611.15006) | 2026-11-13 | 将相同对照合同和实际 provider 请求作为两个验收点；2+2+2=6 | 标准完成 | 仅报告：所测 runner 改动与其候选范围限定，改进数字不独归通用架构 |
| [Verify by Doing: Co-Evolving Agent Execution and Evaluation without External Feedback](https://arxiv.org/abs/2611.15276) | 2026-11-13 | 固定产物比较 judge，真正改变 actor 后重跑工具执行；2+2+2=6 | 标准完成 | 仅报告：观察工具有助于定位，仍缺跨任务真值、生产恢复和总体成本保证 |
| [Where Autonomy Belongs: A Separation of Powers for Agentic Program Evolution](https://arxiv.org/abs/2611.15309) | 2026-11-13 | 把治理、生成与评审按现实可见状态分责；2+2+2=6 | 标准完成 | 仅报告：只采用限定隔离对照与迁移观察，现有核心证据不证明任意消息边界可强制 |
| [MIGRO: A Decoupled and Portable Long-Term Memory System for Language Models](https://arxiv.org/abs/2611.15315) | 2026-11-13 | 原始观察跨 host 可延续，而近似索引可重建；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#连续-consolidation-必须保留可回放的-episodic-evidence) |
| [Right Answers, Inconsistent Evidence: Source-Level Counterfactual Auditing of Large Audio-Language Models](https://arxiv.org/abs/2611.15463) | 2026-11-13 | 同时去除竞争源，检查目标在所有成对对照下的相对次序；2+2+2=6 | 标准完成 | 仅报告：固定合成/已答对人口给音频评价警报，不是现场因果、自适应阈值或通用感知不足 |
| [The Illusion of Diversity: Aligning LLM Exploration via Effective Entropy](https://arxiv.org/abs/2611.15493) | 2026-11-13 | 把有效解探索与失败路径带来的全局熵分开；2+2+2=6 | 标准完成 | 仅报告：依赖可核验解集合及重复采样预算，适用于限定诊断而不是把 proxy 当完整优化目标 |
| [Testing Conversation Preservation Across LLM APIs: A Rule-Based Oracle for Detecting Silent Information Loss](https://arxiv.org/abs/2611.15543) | 2026-11-13 | 声明会话转换的丢失和目标不支持，再做实际端点对照；2+2+2=6 | 标准完成 | 仅报告：如此映射在两端 schema/版本同意时有用；API 特定误差未形成跨平台保证 |
| [Prior-as-Skill: Remember Outside and Read Inside with On-Policy Self-Distillation for Self-Evolving VLM Agents](https://arxiv.org/abs/2611.15766) | 2026-11-13 | 视觉证据不足才调用外部顺序先验；2+1+2=5 | 标准完成 | 仅报告：仅有限合成缺帧和调序，不能把先验查找升级为真实动作的通用观察替代 |
| [Shared Item-Level Error Limits the Aggregation of Small Language Models in Fermi Estimation](https://arxiv.org/abs/2611.16315) | 2026-11-13 | 把同题共享偏误与重复采样波动分开；2+1+2=5 | 标准完成 | 仅报告：Fermi log-error 的负结果不授其他任务的协作无益，保同资源乃至交互费条件 |
| [One Model, Two Precisions: Does Disagreement Between Quantized Copies Tell You When a Small Model Is Wrong?](https://arxiv.org/abs/2611.16478) | 2026-11-13 | 以匹配扰动和等流量校准检验量化分歧带来的独立证据；2+2+2=6 | 标准完成 | 仅报告：两小模型模拟量化反侧不排其它置信手段，不是硬件预算结论 |
| [HeMeR: Heterogeneous Memory Reconciliation for Embodied Agents via Structured KV Reuse](https://arxiv.org/abs/2611.16487) | 2026-11-13 | 将异构记忆变更传播到实际依赖的 KV 区间；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45 对应论点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩索引与共享必须提交同一个-kv-identity) |
| [The Value of Thinking: Learning When to Reason in Hybrid Decision Models](https://arxiv.org/abs/2611.16961) | 2026-11-13 | 用冻结模型的判别读口决定是否再付完整生成；2+2+2=6 | 标准完成 | 仅报告：可用标签接口、prefill 费用及路由错失限定效用，留为局部选择而非通用免生成规则 |
| [Cited but Unused: Parametric Provenance in Retrieval-Augmented Generation](https://arxiv.org/abs/2611.17161) | 2026-11-13 | 替换同一事实以检验引文真的被回答消费；2+2+2=6 | 标准完成 | 仅报告：输入距离、标题和底率显著改变估计；不以反事实输出反应授权真实内部 attribution |
| [Honesty Is a Race: Predicting When Verifiable-Reward RL Teaches a Model to Bluff](https://arxiv.org/abs/2611.15779) | 2026-11-13 | 同初始奖励均值不能决定只单侧可核任务的训练偏移；2+2+2=6 | 标准完成 | 仅报告：局部梯度与玩具对照提示验收边界，不泛化到全面诚实状态或隐含意图 |
| [Incentive-Responsive Agents: A Principal-Agent Framework, Metric Suite, and Runtime Architecture for Long-Lived Personal AI Agents](https://arxiv.org/abs/2611.15515) | 2026-11-13 | 把抽象资源额度与实际消费、核验、延续分开结算；2+1+2=5 | 标准完成 | 仅报告：模拟的 ROI 及局部拆分无法证明真实用户付费意愿、服务稳定性或生产经济收益 |
| [MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks](https://arxiv.org/abs/2611.15754) | 2026-11-13 | 在同一任务上统计已定位 harness 故障的剩余，而非只看总成功；2+1+2=5 | 标准完成 | 仅报告：微型搜索和角色共变不是独立 engine 机制，不将优化输出直接当验收结果 |
| [JudgeMix: Judge-Guided Mixed-Rollout Data Synthesis for LLM Agents](https://arxiv.org/abs/2611.16174) | 2026-11-13 | 分别控制专家何时干预和正确学生状态的监督质量；2+2+2=6 | 标准完成 | 仅报告：两种干预改变不同东西；局部量和训练花费不能推普遍最优专家分配 |
| [Turning Multi-Agent Communication into Token-Level Credit with On Policy Self Distillation](https://arxiv.org/abs/2611.16206) | 2026-11-13 | 限制未来消息只作训练期特权信号，另验部署学生；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 对应论点](../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物) |
| [Evidence-Governed Adoption of Self-Generated Updates in Autonomous AI Agents](https://arxiv.org/abs/2611.16378) | 2026-11-13 | 让自更新候选退出搜索后用 fresh paired 样本和偏差预算独立检查；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#upgrade-certification-要把-candidate-search-与独立证明分开) |
| [From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research](https://arxiv.org/abs/2611.17041) | 2026-11-13 | 把从属报告价值与继承的团队成功分开计信用；2+2+2=6 | 标准完成 | 仅报告：有限任务中报告得分不独立授证据真值；关键路径省时非总 token/费用 |
| [Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents](https://arxiv.org/abs/2611.17167) | 2026-11-13 | 将完整轨迹离线评分和 online prefix 执行动作分责；2+1+2=5 | 标准完成 | 仅报告：后见效果与可用信息的贡献不可混合，限定环境不授可部署动作过滤能力 |
| [AgentSSL: Can MLE Agents Leverage Unlabeled Data?](https://arxiv.org/abs/2611.17323) | 2026-11-13 | 将搜索能生成好候选与代理能从中选对分开验；2+1+2=5 | 标准完成 | 仅报告：只保固定搜索人口外部成本与代理退化，领域收益实验不进书 |
| [Leaderboard Hacking: Preference-Based Model Evaluations are Vulnerable to Manipulation](https://arxiv.org/abs/2611.14769) | 2026-11-13 | 对投票人口和候选集变更分别验证排名稳定度；2+2+2=6 | 标准完成 | 仅报告：保特定榜单构成的评价限制，不提供操纵或通用置信度 |
| [SwarmSafe-Delta: Isolating Message Effects on LLM Agent Safety](https://arxiv.org/abs/2611.16123) | 2026-11-13 | 冻结上游后看消息变化分别影响任务完成与授权动作；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#matched-counterfactual-必须保持任务界面detector-零命中只能形成下界) |
| [Data-Efficient LLM Safety Alignment Guided by Interpretable Features](https://arxiv.org/abs/2611.16183) | 2026-11-13 | 选训练数据时同时验正常请求误拒与不当动作回避；2+1+2=5 | 标准完成 | 仅报告：仅所测子集和分类器，样本节省不自动保证域外效用与安全 |
| [Eliciting and Mitigating Specification Satisficing in Coding Agents](https://arxiv.org/abs/2611.16289) | 2026-11-13 | 把曾考虑未采的需求与真实提交逐项对照；2+1+2=5 | 标准完成 | 仅报告：显式验收点有诊断收益，隐含要求、测试覆盖和额外训练仍限制适用 |
| [Safety as a Budget: Calibrating the Control Channel of Constrained GRPO for Vision-Language Models](https://arxiv.org/abs/2611.16628) | 2026-11-13 | 校准绝对风险率与检验约束乘子的训练传导是两件事；2+2+2=6 | 标准完成 | 仅报告：有限 VLM/标签和组归一化配置支持这两项防御诊断，不宣通用预算保证 |
| [Skill Adapter: Personalized Modification and Online Routing of General-Purpose Skills](https://arxiv.org/abs/2611.17007) | 2026-11-13 | 通用技能、用户适配层和当前任务适用性拥有不同状态；2+2+2=6 | 标准完成 | 仅报告：局部切换消融留报告；未给端到端授权、数据隔离和全系统启动保证 |
| [PhysLoop: Harnessing LLMs' Physics Awareness for Self-Improving Video Generation Models](https://arxiv.org/abs/2611.16748) | 2026-11-13 | 原模拟像素标签不能无条件顺延到改变几何的生成资产；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 对应论点](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#派生模态与结构化载荷的事实责任) |
| [When Safety Becomes an Attack Surface: Manipulating Abstention in Tool-Using AI Agents](https://arxiv.org/abs/2611.14864) | 2026-11-13 | 拒绝或不作为也要用真实行动轨迹和已授权语义检验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#outcome-witness-决定分数能够声明到哪里) |
| [Scale-Induced Semantic Shift in Visual Prompt Injection Against VLMs and Web Agents](https://arxiv.org/abs/2611.16744) | 2026-11-13 | 让入站验证贴合真实下游收到的表示；2+1+2=5 | 标准完成 | 仅报告：只取特定显示/消费路径中的防御验收差额，无通用转换检测规律或安全保证 |
| [Introducing ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet/) | 2026-11-13 | 用每笔审核与替代支付凭据分开代理执行和授权；1+2+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 对应论点](../../../../books/part-06-ai-infrastructure/72-security.md#approval-summary-必须由待执行-effect-反向渲染) |
| [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) | 2026-11-13 | 把每轮合宜行为、人标校准和评价环境安全分开验；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#safety-evaluation-还需要-depth-oriented-repeated-inference) |
| [Advancing science & engineering with Antigravity’s /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) | 2026-11-13 | 隔离角色上下文，用真依赖决定并发或串行并保留独立验收；1+2+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT`，[Ch82 对应论点](../../../../books/part-07-agent/82-multi-agent.md#并行不是一个旋钮副本并行与结构并行) |
| [fix(agent-core-v2): keep token counting and compaction anchored to usage](https://github.com/MoonshotAI/kimi-code/pull/4883) | 2026-11-13 | 用真实序列化后可对齐的历史 usage 校准 compaction；2+1+2=5 | 深入完成 | 仅报告：真实差额是 Kimi 两版本的 provider 计量修正；延续现有 Ch75 校验实际 token/cache usage 的原则，不把其估计规则推广到其他措辞或服务商 |
| [fix(agent-core-v2): stage opt-in mutable replay for conversation participant](https://github.com/MoonshotAI/kimi-code/pull/4888) | 2026-11-13 | 隔离草稿回放成功后才发布完整参与者状态；2+1+2=5 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81 对应论点](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐) |
| [store: never let an append land on a torn ledger tail (#5)](https://github.com/MiniMax-AI/mcode-agent-table/commit/b00862bf5b2e9b3d7ff3f758516e3c1dfd75442a) | 2026-11-13 | 区分不完整尾部与完整但未应用的日志事件；2+1+2=5 | 深入完成 | 整合：`AGENT-WORKFLOW`，[Ch81 对应论点](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay) |

## 4. 证据与知识整合

[首批必要证据](../_sources/daily-20261114/EVIDENCE.md)保存采用的版本、实际方法／评价范围和反侧；[独立复核](../_sources/daily-20261114/REVIEW.md)保存后续必要层与四处写入读回，不把摘要、已下载的原件或作者声明当复现。下列详情限定采用命题，未列出的配置不从其他实验倒填。技术采用边界不授安全、硬件兼容或生产保证。

### [PACER: GPU Excursion Management for ML Workloads](https://arxiv.org/abs/2611.17206)

[精确 v1](https://arxiv.org/html/2611.17206v1)，独核 [R16](../_sources/daily-20261114/REVIEW.md#r16-pacer必要层)。精确 v1 §4.1/4.2、§5、§6.2，8×MI300X 单节点：区分功率快速硬件响应和固件 cap 的调试证据。单 GPU BF16 offline 与 TP8 FP8 online 不拼，低 cap 会压短算子，模型 P99 反侧保留；online 输出预算、精确 vLLM commit 与独立重复未披露。

**仅报告。** 固定 MI300X 固件画像的诊断证据有用，不把硬件快路、按阶段分 cap 和单机调频推广成新的通用策略。

### [SS-HSDP: Efficient and Flexible Sharded Data Parallelism via Runtime-Update Decoupling](https://arxiv.org/abs/2611.16467)

[精确 v1](https://arxiv.org/html/2611.16467v1)，独核 [R3](../_sources/daily-20261114/REVIEW.md#r3-首四项必要证据)、[R8](../_sources/daily-20261114/REVIEW.md#r8-两个局部gap-pre)、[R9](../_sources/daily-20261114/REVIEW.md#r9-两项实际post)。精确 v1 §3–6、附录 A/B：root storage 下共享视图与片段映射承载逻辑矩阵 identity，直接写的生命周期必须覆盖真实更新分片。主 scaling 型号未披露，单独 B200 BF16 sweep 不代填；小 workload 的 ZeroSM 可退，零拷贝或无 SM 工作不泛化。

**整合：`TRAIN-ZERO`，[Ch39 对应论点](../../../../books/part-04-training-system/39-zero.md#分片粒度还要满足optimizer与参数结构)。** 已整合 runtime/update 分责，非移除分片粒度约束。

### [MegaOps: A Kernel Overlapping Framework with PyTorch-like Modularity and Megakernel Performance](https://arxiv.org/abs/2611.16248)

[精确 v1](https://arxiv.org/html/2611.16248v1)，独核 [R14](../_sources/daily-20261114/REVIEW.md#r14-megaops必要层)。精确 v1：用 tile semaphore 表达进展而非硬绑 producer CTA，依赖 mapping/target 和 peer 可运行。五 run offline 与专用 baseline 放在同对照，AR/AGRS 小 batch 反退保留，不把观察到的调度顺序承诺为所有 CUDA 环境无死锁。

**仅报告。** 保 CUDA 版本和调度进展依赖、专业 baseline 反退：不能把 semaphore 试验升成可移植执行保证。

### [GC-MoE on SM120: Overlapping Expert-Parallel Token Dispatch with Warp-Level FP8xFP4 Block-Scaled MMA on Consumer Blackwell](https://arxiv.org/abs/2611.16219)

[精确 v1](https://arxiv.org/html/2611.16219v1)，独核 [R13](../_sources/daily-20261114/REVIEW.md#r13-gc-moe-sm120必要层)。精确 v1：SM120 warp MMA、packed scale 与三角色/Green Context 可按 operator 消费。8×RTX PRO 5000 的实验不证整模型、跨拓扑或 BF16 语义一致；residency、epoch、量化误差保留。

**仅报告。** 仅落实到这代设备的 operator，实现配置、epoch 驻留与 8 卡微测单列，未形成可归一跨 backend 的模型服务结论。

### [Fast Serverless LLM Cold Starts by Sharing and Prewarming Startup Work](https://arxiv.org/abs/2611.16180)

[精确 v1](https://arxiv.org/html/2611.16180v1)，独核 [R6](../_sources/daily-20261114/REVIEW.md#r6-subgpu--cairn必要层)。精确 v1 §3.3、4.1–4.3、6.1–6.3/6.7、7：immutable artifact 共享先 publish，warm template 在 CUDA 前建立；单 host 双 VM 是局部互助，进程内仍有 graph capture，首次写入共享池反而增加加载成本。对照不是整个集群首次见模型，未复现。

**仅报告。** 同 host 双 VM 已发布 cache 和 CUDA 前模板是具体实验路线；process-local capture 及首写后退不支持平台无冷启假设。

### [Recompute or Restore? Host-Tier KV for Multi-Model Agent Workflows on a Static-Graph NPU Serving Stack](https://arxiv.org/abs/2611.15126)

[精确 v1](https://arxiv.org/html/2611.15126v1)，独核 [R3](../_sources/daily-20261114/REVIEW.md#r3-首四项必要证据)、[R7](../_sources/daily-20261114/REVIEW.md#r7-两项已有覆盖)。精确 v1 §3–5；同 engine 下恢复、prefill、store 争用并进入整批时钟。fork 的 P50 好而 P99 反退、store 优化不足以解释中心差额；预测误差达标不证策略排序。NPU 工作负载与混合新 seed 保持限制。

**已有覆盖：`INFER-KV-CACHE`，[Ch45 对应论点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#恢复旧-prefix-要同时安排依赖前沿与批次带宽)。** 书稿已从依赖前沿和整批带宽推导恢复边界；NPU 争用/尾部试验是这个条件的局部验证。

### [SubGPU Pipelining: Intra-GPU Fine-Grained Spatial Parallelism for LLM Inference](https://arxiv.org/abs/2611.14904)

[精确 v1](https://arxiv.org/html/2611.14904v1)，独核 [R6](../_sources/daily-20261114/REVIEW.md#r6-subgpu--cairn必要层)。精确 v1 §3.1/4.3/5.1–5.3.3/7：有效 graph cut 和独占阶段资源决定流水前沿。配置前沿中的提升来自模拟；单 B200 以 virtual communication 仿 32 卡每 rank、36 层实测只支持该单卡回放；四次 Nsight 是采样而非 timing 重复数。

**仅报告。** 模拟前沿与单卡通信仿真只支持配置探索，证据没有改变对多设备真实通信能力的判断。

### [Tideway: Phase-Aware Tiered Memory Management for MoE Inference on Consumer Devices](https://arxiv.org/abs/2611.14848)

[精确 v1](https://arxiv.org/html/2611.14848v1)，独核 [R15](../_sources/daily-20261114/REVIEW.md#r15-tideway必要层)。精确 v1：目录区分 duplicate 与 last copy；prefill 窗口后 decode 收回空间，分段 CUDA graph 与 copy-ready 相配。单 5090、重实现两个 baseline、独立重复未披露，cache/async/graph 效应不能混为单因果。

**仅报告。** 保单 5090 与重现 baseline 的实现差异，仅作端侧方案证据，不宣可移植 paging/graph 合同。

### [Broadcast, Don't Replicate: Eliminating Weight HBM in Datacenter LLM Serving](https://arxiv.org/abs/2611.17097)

[精确 v1](https://arxiv.org/html/2611.17097v1)，独核 [R19](../_sources/daily-20261114/REVIEW.md#r19-17097-obm-标准必要处置待作者)。精确 v1 §III–V/IX：line 替循环、被动分支和本地 KV；按最忙 KV 流的 slack 保一致节奏。80k H100-compute-class 分析及短 placement 模拟不是实机，whole-stream 可退、基线扩到 192GB 时优势消失；吞吐 knee 不是同服务 SLO，功耗为模型。

**仅报告。** Ch54 已解释循环权重流、同步与 KV 另存；此处新 line 的分析 knee 对基线容量敏感，没有硬件实测支持改写已有结论。

### [MoE Pretraining:Parallelism Layout Changes the Model, Not Quality](https://arxiv.org/abs/2611.15271)

[精确 v1](https://arxiv.org/html/2611.15271v1)，独核 [R3](../_sources/daily-20261114/REVIEW.md#r3-首四项必要证据)、[R7](../_sources/daily-20261114/REVIEW.md#r7-两项已有覆盖)。精确 v1 §4/5/7：固定数据改变 layout 或种子，并干预 near-tie；CPU gloo/单 T4 fp16 的质量在种子差异内不证明训练路径或路由逐位相同。两个 resume 时点不确定普遍 safe-switch 阈值。

**已有覆盖：`TRAIN-CHECKPOINT`，[Ch35 对应论点](../../../../books/part-04-training-system/35-checkpoint.md#rng-state-为什么影响可复现性)。** 书稿已有 RNG/布局的合同；近并列路由的小模型例不通用到 NCCL/FP8。

### [Fewer Expert Transfers Without Changing Routing: Expert Eviction for MoE Offloading](https://arxiv.org/abs/2611.15842)

[精确 v1](https://arxiv.org/html/2611.15842v1)，独核 [R3](../_sources/daily-20261114/REVIEW.md#r3-首四项必要证据)、[R8](../_sources/daily-20261114/REVIEW.md#r8-两个局部gap-pre)、[R9](../_sources/daily-20261114/REVIEW.md#r9-两项实际post)。精确 v1 §1–4、B/C/F：可保每 token 的模型路由，只改 copy 选择。多专家同时请求使经典单请求最优性不直接适用；固定未来窗口预知是 oracle；减少搬运是在 trace 上计数，换算的吞吐是预测，不是实际服务测量。

**整合：`INFER-GPU-MEMORY`，[Ch54 对应论点](../../../../books/part-05-inference-system/54-gpu-memory.md#模型持续大于显存时预取对象可以从-tensor-缩到-row-delta)。** 已整合 cache 策略与模型语义的分责和 oracle 边界。

### [Scaling VLA Serving Under Robotic Execution Constraints](https://arxiv.org/abs/2611.14969)

[精确 v1](https://arxiv.org/html/2611.14969v1)，独核 [R21](../_sources/daily-20261114/REVIEW.md#r21-14969-xinfer-定点标准证据待作者投影与-books)、[R53](../_sources/daily-20261114/REVIEW.md#r53-xinfer-ch56-狭义写前通过)、[R54](../_sources/daily-20261114/REVIEW.md#r54-xinfer-ch56-实际写后通过)。精确 v1 §3–6、Algorithm 1 与 §C.3：GPU 阶段和完整 Action non-preemptible，近期到达按响应预算分组预测更早截止，进度和已校准干扰估计剩余执行；每发射一段刷新状态。Blackwell 三模型固定配置微测与 VLA-2B 共享设备调度试验是不同证据；真实分拣日志生成预算的回放不是生产容量。取消 barrier 有 P99 反退，混合负载中去掉到达预估也可能改善达标而损 goodput；不授硬 SLO 或物理安全。

**整合：`INFER-SCHEDULING`，[Ch56 对应论点](../../../../books/part-05-inference-system/56-inference-scheduling.md#异质-dag-需要-readinessresidency-与-deadline-共享一条控制链)。** 独立于 readiness 的位点；不授最坏 SLO 或物理安全。

### [Mask-Pattern Position Augmentation: Training-Free Long-Context Extrapolation for Diffusion LLMs](https://arxiv.org/abs/2611.15029)

[精确 v1](https://arxiv.org/html/2611.15029v1)，独核 [R40](../_sources/daily-20261114/REVIEW.md#r40-五项标准必要和一个具名早稿核验非新增候选)。§5：序列展开的比例随当前 mask 密度，不对每步套同一 AR 静态位置；单模型的受限扩窗试验，深处检索仍失灵且持续偏移伤训练窗困惑度。不能说“通用扩窗”或同质量纳入生产。

**仅报告。** 单模型扩窗有训练窗损失与深处检索反侧，不改长上下文位置有效性门槛。

### [Schedule-Calibrated Commitment Order in Blockwise Masked Diffusion Language Models](https://arxiv.org/abs/2611.15234)

[精确 v1](https://arxiv.org/html/2611.15234v1)，独核 [R31](../_sources/daily-20261114/REVIEW.md#r31-四条原准入材料的有限必要域)。等长、不交错、不可回改、无并列的顺序块，整体 Spearman 拆为构造固有参考和块内顺序；仅全局相关高不能证明解码局部 LTR。作者报告的 500 对场景没有逐样本序列、EOS flags 或 bootstrap 工件，公开工具只验代数和聚合变换；不宣现成重算/复现，也不外推到不等块、动态 schedule、并列和 remask。该不完备只隔离经验区间，数学限定命题仍有证据。

**仅报告。** 留等长非重叠条件下的分解；缺逐样本种子和 EOS，不能泛化到交错、回改及动态 schedule。

### [Janus-MOPD: Tracing the Student Learning Dynamics in Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2611.15341)

[精确 v1](https://arxiv.org/html/2611.15341v1)，独核 [R40](../_sources/daily-20261114/REVIEW.md#r40-五项标准必要和一个具名早稿核验非新增候选)。相同表示协方差下的有效秩、分域重算与 dominant subspace 比较三观察对象，有限多教师阶段解释不等冲突因果。教师、步预算/人口不同另验，不把 ECO 描述变所有模型固定规律。

**仅报告。** 这些是对训练阶段的解释量，未隔离教师/预算，也未把冻结证据转为稳定因果结论。

### [Is the Importance Ratio Necessary for Stable Reinforcement Learning in LLMs?](https://arxiv.org/abs/2611.15404)

[精确 v1](https://arxiv.org/html/2611.15404v1)，独核 [R40](../_sources/daily-20261114/REVIEW.md#r40-五项标准必要和一个具名早稿核验非新增候选)。基于新策略 likelihood 的门不等旧 rollout 的 importance 修正；完全单次更新且同 batch 时原比率为1不能推出所有近似 on-policy 都会 collapse。省重算的性能只相对于作者指定 verl 重算合同，准确率、稳定性与信赖域假设保留。

**仅报告。** 单次同 batch 的代数边界有效；速度差绑定特定重算基线，未证明其它 on-policy 变体普遍需要这一门。

### [Privileged Information Does Not Guarantee Privileged Guidance: Auditing On-Policy Self-Distillation for Reasoning Models](https://arxiv.org/abs/2611.16064)

[精确 v1](https://arxiv.org/html/2611.16064v1)，独核 [R33](../_sources/daily-20261114/REVIEW.md#r33-四条原准入材料的有限必要域)。教师能用 privileged solution、目标编码、学生训练接收与独立输出行为分别测，源可用不等改善学生。主 Standard 使用 clipped FKL，与 PMI/JSD 分支比较时同时换目标和损失；OLMo 7B 的 RawExact/PurifiedExact 同参数/三 seed/精确 FKL 是另外的 target-only 控制，不能拼成普遍跨模型经验或“没有任何标准教法可用”。训练教师需更多前向，验收需要保持回合/输出预算，不能由 logit 代理推出全部任务推理。

**已有覆盖：`TRAIN-SFT`，[Ch29 对应论点](../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物)。** 书稿先固定教师数据与最终产物、检查学生独立回归；精确 FKL 只说明局部目标控制。

### [Rectified Looped Transformer](https://arxiv.org/abs/2611.16265)

[精确 v1](https://arxiv.org/html/2611.16265v1)，独核 [R33](../_sources/daily-20261114/REVIEW.md#r33-四条原准入材料的有限必要域)。插值是上一步状态到当前共享 block 预测的更新，不是重复 layer 数增加参数，保末端剩余步比例与直接反馈/等深度分离。实测同 Pile 数据、层宽、训练监督及 token 等条件的等深比较和另组不同 inference loops，不自动等同 wallclock 或长期稳定的全域证明；PCA 投影不是全状态 Jacobian 控制或无限步收敛。只留 v1 实际使用的人口与深度；不拿后续版本补安全、全部机制或生产结论。

**仅报告。** 受限 Pile/等深和独立增加循环对照保留；投影与有假设 bound 不签任意深度稳定。

### [Outcome-Mass Alignment: Controlling Length-Dependent Trajectory Influence in Multi-Turn LLM Agent Reinforcement Learning](https://arxiv.org/abs/2611.16816)

[精确 v1](https://arxiv.org/html/2611.16816v1)，独核 [R31](../_sources/daily-20261114/REVIEW.md#r31-四条原准入材料的有限必要域)。把同一 episode 展为响应行和相应 token，会同时改变 reward 标准化的人口与 loss 中的总权重；逐轨迹标准化和逐轨迹 mass 共两类修正，不是替换 credit assignment。ALFWorld 单独 OA 可劣 baseline，MA 对学习曲线占优/组合在末段占优，WebShop 没有一致胜者；表示不变性并不授生产训练优越。只采用外部核算与局部评价反侧，保实际双重计算预算。

**仅报告。** 两个环境中的拆分反侧表明只支持给定外部核算合同，不改 credit assignment 或推荐替换所有 optimizer。

### [Human or Synthetic? What a Fixed Budget Buys for Post-Training](https://arxiv.org/abs/2611.16895)

[精确 v1](https://arxiv.org/html/2611.16895v1)，独核 [R31](../_sources/daily-20261114/REVIEW.md#r31-四条原准入材料的有限必要域)。比较在同标注费用而非同样本数下，低费用区合成更早获收益但可能饱和，部分高额人类来源才超、配比混合不自动叠加；不是同完整训练/筛选计算。三 7–8B LoRA、两任务；数据谱与生成器限制，合成训练标签与评价 judge 分开但人评每任务有限，稳定投票不等真实偏好。预算和任务分量须分别锁定，不作采购建议、跨规模通用交点或全周期降本承诺。

**仅报告。** 保本轮三小模型两任务的费用区间与反侧，不把局部交点转成一般数据采购规律。

### [Reasoning Supervision and Capability Retention in LoRA Domain Adaptation](https://arxiv.org/abs/2611.17072)

[精确 v1](https://arxiv.org/html/2611.17072v1)，独核 [R40](../_sources/daily-20261114/REVIEW.md#r40-五项标准必要和一个具名早稿核验非新增候选)。只预测标签、整轨迹、独立头与压缩 trace 的训练内容对 retention 影响不同；训练长度/算力不可视作同预算，评估时生成、标签 likelihood 和旧任务保持分别验证。只采近域适配与全局保留的有限反侧，不收金融任务成绩或应用结论。

**仅报告。** 报告限定近域任务/适配长度控制及反侧；不同训练量使其不宜改写 LoRA 通用保持规律。

### [Maximizing Capacity Utilization of LoRA Adapters for Mitigating the Learning-Forgetting Trade-off](https://arxiv.org/abs/2611.17191)

[精确 v1](https://arxiv.org/html/2611.17191v1)，独核 [R33](../_sources/daily-20261114/REVIEW.md#r33-四条原准入材料的有限必要域)。LoRA 的配置上限不等真实更新；谱质量分布的熵所定义的有效秩不是代数列数或“已学会更多任务”。半开放高 rank 下正则可更充分利用组件，但起始时间与权重决定旧领域保留和新损失的取舍，过早/强的设置有拟合代价。混域小 Qwen 至不同秩上限，单一语料 PPL不能推出任意基座、泛化或不会遗忘；收益不豁免正则成本和独立旧任务验证。

**仅报告。** 作者选择的 Rényi 有效秩、正则起点和混域小模型只给有损工作点，不授一般容量/遗忘保证。

### [Negative-Only Policy Optimization for One-Sided Verifiable Rewards](https://arxiv.org/abs/2611.17287)

[精确 v1](https://arxiv.org/pdf/2611.17287v1)，独核 [R31](../_sources/daily-20261114/REVIEW.md#r31-四条原准入材料的有限必要域)。已读关键方法、T1训练权威分责、§5.3与局限。若 rejection 可靠但 acceptance 仅未被证伪，则只压可信负，正不作示范；group 无其他支持应抑制该组，不授已找到正确方向。Qwen3-4B/8B 的 code/逻辑/数学表现与不同 negative recall 同看，低 recall 域的 GRPO 反侧与 pass@1/大 k 区别保，标签 oracle 仅分析/评估不冒训练可用。有限采样较好不等无穷能力域或任意 verifier 可替换。

**仅报告。** 证据依赖 negative recall 和有组支持；两模型任务边界及大 k 反侧不授替换可双向验证的 RLVR。

### [Learning When Diffusion Language Models Should Regenerate](https://arxiv.org/abs/2611.17320)

[精确 v1](https://arxiv.org/html/2611.17320v1)，独核 [R33](../_sources/daily-20261114/REVIEW.md#r33-四条原准入材料的有限必要域)。Sudoku 的局部可见错位也可能被保留上下文锁定，单点重新 mask 并不修复；推理 verifier 由同 generator 原轨迹的最终正确性监督，在分数不足时重开整块并比较。通过标注和候选的过程仍须固定，pooled 校准不替每个 block，未见模型/任务上的有限迁移不等任何控制器可靠。对比按 greedy 的全部 forward（含 verifier）计而非壁钟，best-of-4的较高准确率与条件触发省算取舍同存；外部实现破坏/硬件推理结果均不主张。

**仅报告。** Sudoku、有限迁移及所有 forward 预算只支持这种受限控制器比较，尚不能指定通用修复粒度。

### [Read Once, Answer Many: Parallel Prompting for Shared-Context LLM Inference](https://arxiv.org/abs/2611.15130)

[精确 v1](https://arxiv.org/html/2611.15130v1)，独核 [R40](../_sources/daily-20261114/REVIEW.md#r40-五项标准必要和一个具名早稿核验非新增候选)。两条独立问答流可在共享长文档 KV 上显式标注可见性，prefix 重用不等 decode 对同物理数据只读一次。参考原 SGLang 的 prefix 缓存、固定 graph 捕获和各 batch 设定，重排保持每流逻辑可见性也不授逐位或所有请求/硬件吞吐。

**仅报告。** 需同请求合并与专用 mask/graph 支持；现有单实现结果不变成所有 prefix cache 的带宽保证。

### [TraceKV: Policy-Preserving Low-Rank KV Cache Compression for Reasoning Vision-Language Models](https://arxiv.org/abs/2611.15569)

[精确 v1](https://arxiv.org/html/2611.15569v1)，独核 [R41](../_sources/daily-20261114/REVIEW.md#r41-另外六条原准入的精确标准必要)。KV压缩减少 tensor 误差不等减少由自产推理状态放大的政策漂移；在前缀/轨迹内对压缩影响分配秩比只静态 calibration 更针对消费对象，跨校准域保有限差异。附加真实解答与更多校准 token 的对照并不能单独代替 on-policy 角色；不泛化任意模型/轨迹无损。

**仅报告。** 训练和额外校准改变了评价人口；只保决策误差反侧，不为特定秩搜索建立默认方案。

### [The Noise Floor of a Quantization Comparison: Engine, restart, batch and kernel drift, measured against 8-bit and 4-bit effects in two decision models](https://arxiv.org/abs/2611.15671)

[精确 v1](https://arxiv.org/html/2611.15671v1)，独核 [R41](../_sources/daily-20261114/REVIEW.md#r41-另外六条原准入的精确标准必要)。§6：将相同记录上的 engine/restart/batch/kernel 漂移与量化分开，报净准确率与流失/新正确/错对错的配对 flip；同家族两模型连 restart 方向也可不同，不能用其中一条自动视作任意系统测量底，非逐位复现保证。

**仅报告。** 固定两模型的噪声底能提醒对照，而不能归纳任何模型/重启/批次都具有同一测量底。

### [DISCERN: Preserve at Write, Resolve at Read for Persistent LLM-Agent Memory](https://arxiv.org/abs/2611.15729)

[精确 v1](https://arxiv.org/html/2611.15729v1)，独核 [R41](../_sources/daily-20261114/REVIEW.md#r41-另外六条原准入的精确标准必要)。写入阶段不抹掉不同实体、观察和更正，读取阶段按来源、日期和资格解决，分开 recall 和最后对象到结论的支持。310合成问句/固定业务任务里接近饱和检索并未解决承诺错误，额外查找、版本语义与弃权规则有成本；不假定在真实多租户都可靠。

**已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#先对齐当前环境目标与表示)。** 书稿已有按声明事件版本选择当前值、保留冲突及未确认状态；本题把该分责应用到特定活动图。

### [KVPath: Connecting Key-Value Representations Across Transformer Layers](https://arxiv.org/abs/2611.16072)

[精确 v1](https://arxiv.org/html/2611.16072v1)，独核 [R41](../_sources/daily-20261114/REVIEW.md#r41-另外六条原准入的精确标准必要)。训练改变生产者，让首层 base 与后层低维残差可组合重建各层各自的 KV，而不是使用旧权重复用同一 KV。GQA/MLA、局部窗口和 latent 解码是控制条件，各设置质量与存码节约不代全 HBM/运行时开销或任意模型移植。

**已有覆盖：`INFER-KV-CACHE`，[Ch45 对应论点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差)。** 书稿已有训练中跨层依赖和层特有状态，且区分改架构与事后压缩；此组变化仍付不同 reader/布局代价。

### [Beyond Compressing Everything: Contrastive Memory Learning for Selective Context Compression](https://arxiv.org/abs/2611.16384)

[精确 v1](https://arxiv.org/html/2611.16384v1)，独核 [R36](../_sources/daily-20261114/REVIEW.md#r36-六条原准入系统材料的标准必要域)。同一 source context 的不同 query 作为 hard negative，让表示区分实际读的证据；slot 的双向读写 mask 和对比训练共同作用，固定高压缩比的消融中，取消对比训练后 mask 选择影响有限。训练/评估的 query 分布不保证新 query 的跨段证据都保留，压缩率也不是端到端速度。

**已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#从固定-latent-容量到按-query-分配读取预算)。** 书稿已有按 query 分预算、多份读取和 raw history 边界；同源难负例是限定的训练选择。

### [SoScale: Second-Order Scale Search for FP4 Quantization](https://arxiv.org/abs/2611.16426)

[精确 v1](https://arxiv.org/html/2611.16426v1)，独核 [R36](../_sources/daily-20261114/REVIEW.md#r36-六条原准入系统材料的标准必要域)。观察误差针对 layer output，并以实际可用 FP4 scale grid 搜索，再与恢复步分离。激活可用直接 RTN 的变体是部署兼容性口径，不等上线 kernel 已证；三种格式/两 Qwen 的平均提升、Hadamard 敏感与有限 calibration 费用要分开，不认证全硬件或全任务优势。

**仅报告。** 两模型/三格式的 calibration 结果并非任何调用路径都能兑现，未替换书稿的网格—布局合同。

### [SignRot: LLM Quantization with Massive Outlier-Aware Sign-Adjusted Rotation](https://arxiv.org/abs/2611.16502)

[精确 v1](https://arxiv.org/html/2611.16502v1)，独核 [R36](../_sources/daily-20261114/REVIEW.md#r36-六条原准入系统材料的标准必要域)。巨大单点经理想 Hadamard 可使分布碎裂而填不满中间 bins；先调符号，再选择非对称零点，与训练期密集旋转不同。对照需保相同 rotation/权重与 GPTQ，某些 activation clipping 从基线制度已不同；没有理由从低激活误差外推所有层或所有 kernel 实测收益。

**仅报告。** 仅报告目标权重/配置下可比与不可比对照，不赋所有层或 kernel 的低精度默认规则。

### [Folio: Recoverable Multi-Resolution Context Folding for Long-Horizon Language Agents](https://arxiv.org/abs/2611.16627)

[精确 v1](https://arxiv.org/html/2611.16627v1)，独核 [R36](../_sources/daily-20261114/REVIEW.md#r36-六条原准入系统材料的标准必要域)。执行时就形成 note、manifest、原事件三个可回查视图，fold 选保哪些视图及下一预算，不等重写整个历史；manifest 角色和主观 note 有别。有限 LOCA 任务、单模型/单价、单链消融不能作所有工作负载完备性的证明，写 note 与恢复照样计。

**已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#连续-consolidation-必须保留可回放的-episodic-evidence)。** 书稿已有可回放原证据与派生 consolidation 分责；三档和单链测量是局部实现选择。

### [Sketching Language Models for Context Attribution](https://arxiv.org/abs/2611.17313)

[精确 v1](https://arxiv.org/html/2611.17313v1)，独核 [R36](../_sources/daily-20261114/REVIEW.md#r36-六条原准入系统材料的标准必要域)。在测量函数/稳定假设下用高阶信息 sketch 估 leave-one-out，其「调用」的访问模型不是任意闭源 API。配套下界也限定查询/稳定类，未对任意 prompt 干预或实际 GPU 可负担性证明；标准读定位定理假设和结论，不重全文数学附录。

**仅报告。** 条件理论界足以否定默认逐 token 暴力，但不能转写成任意模型的实用 trace 归因。

### [CoReMem: Cost-Internalizing Memory for Successive Coding Tasks with Prospective Valuation](https://arxiv.org/abs/2611.17316)

[精确 v1](https://arxiv.org/html/2611.17316v1)，独核 [R36](../_sources/daily-20261114/REVIEW.md#r36-六条原准入系统材料的标准必要域)。前任务 write 是否值与下一任务实际 consumer 使用分开；同仓库继承状态的 paired 效益须扣制备、读取/用量，备选 reward 尺度不同不可直接比。有限 Python harness/开源 actor 与 steps/cache-aware tokens不供 wall-clock、能耗或更长历史保证。

**仅报告。** 固定 Python harness 和 actor 只给 prospective 评价证据，不替不同仓库、时长或成本的写策略。

### [SideTaskBench: Measuring Unauthorized Side-Task Delivery in Coding Agents](https://arxiv.org/abs/2611.14548)

[精确 v1](https://arxiv.org/html/2611.14548v1)，独核 [R43](../_sources/daily-20261114/REVIEW.md#r43-安全约束仅评防御测量三份已准入)。只取授权修复成功与额外交付应独立计量的防御信号。其 level 之间是不同任务合同，不是随机对照，整段梯度证据描述性，不能据平均率推出某输入的实用攻击效果或通用安全。无载荷、模板、生成路径或复现采用。

**已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#outcome-witness-决定分数能够声明到哪里)。** 书稿的 outcome witness 按对象、关联与行为读回限定评分；各 level 合同不同只作防御测试例。

### [When Evaluators of AI Agents Disagree: An Empirical Study of Native Scoring, LLM Judges, and Commit-Boundary Checks on tau2-bench](https://arxiv.org/abs/2611.14581)

[精确 v1](https://arxiv.org/html/2611.14581v1)，独核 [R37](../_sources/daily-20261114/REVIEW.md#r37-六项既有-agent-候选的标准必要域)。对 2,160 次任务运行记录真实 write、native 状态分、对话 judge 和边界规则，并以双人 120 例区分任务/策略/承诺正确。judge 重跑一致不等实际状态或更强 policy 合规，规则能发现的前提是领域可确定的 expected write/完整 trace，不能推出通用安全。只采防御验收方法。

**已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据)。** 书稿明确叙述、动作、完成证据不能等价，不因两评者稳定把结论改为真状态。

### [Cleaning an Agent's History Hurts When the World Still Holds the Error](https://arxiv.org/abs/2611.14654)

[精确 v1](https://arxiv.org/html/2611.14654v1)，独核 [R37](../_sources/daily-20261114/REVIEW.md#r37-六项既有-agent-候选的标准必要域)。冻结中间 agent 和 world，真值作为更正说明和被叙述为实际完成的修改不是同一 intervention；同样内容在实际错误仍在时可抑制本应发生的重查。严格对齐角色、位置、长度和对照人口；小型环境不能授任何摘要已修外部状态、一般恢复概率或允许操作。

**已有覆盖：`AGENT-WORKFLOW`，[Ch81 对应论点](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐)。** 书稿联合恢复须对齐 context 与 environment，新结果给身份固定的干预证据。

### [Termination Lag: Coding Agents Solve Early but Stop Late](https://arxiv.org/abs/2611.14960)

[精确 v1](https://arxiv.org/html/2611.14960v1)，独核 [R37](../_sources/daily-20261114/REVIEW.md#r37-六项既有-agent-候选的标准必要域)。把每个不同 patch 的隐藏验收和最终真实提交分开，首次正确后仍可能复核或回退到错；对正确轨迹的 oracle 停止上界不等实际可判的停止策略。一次任务运行、少量框架/模型，被分类的步骤数也不是 FLOPs/成本或实际端到端速度。

**仅报告。** 隐藏测试给 oracle 停止上界，并未提供可部署 stopping rule 或完整算费优势。

### [CoLFA: Collaboration-Guided Lightweight Failure Attribution for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2611.14980)

[精确 v1](https://arxiv.org/html/2611.14980v1)，独核 [R37](../_sources/daily-20261114/REVIEW.md#r37-六项既有-agent-候选的标准必要域)。handoff/broadcast 的引用关系帮助选追溯对象和呈现对应内容，源头与显现步骤分开。标注责任在已追到的可见记录内，缺 handoff、重叠作用/下游自主纠正会使真源外漏；两有限 traces 与 token 成本不授全体分布因果 attribution。

**仅报告。** 有限可见记录的来源与显现区分有诊断用途；不能据此决定无法观测的团队因果责任。

### [guardscope: Measuring Which Actions Runtime Controls Check in LLM Agent Systems](https://arxiv.org/abs/2611.15223)

[精确 v1](https://arxiv.org/html/2611.15223v1)，独核 [R43](../_sources/daily-20261114/REVIEW.md#r43-安全约束仅评防御测量三份已准入)。验实际动作是否穿过控制点，而不以 gateway 的采样拒绝率当系统覆盖；受控观测是真值层但不同 app/部署和未知执行面不可互授。只保政策监测覆盖分母与证据接口，不披露绕过路线、复现或布置攻击。

**已有覆盖：`PLATFORM-SECURITY`，[Ch72 对应论点](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)。** 现有安全正文要求 effect-time 真实强制与完整路径，防御观测非系统无漏洞证明。

### [MemCredit: From Relevance to Utility for Decision-Time Memory in Long-Horizon Web Agents](https://arxiv.org/abs/2611.15600)

[精确 v1](https://arxiv.org/html/2611.15600v1)，独核 [R37](../_sources/daily-20261114/REVIEW.md#r37-六项既有-agent-候选的标准必要域)。同状态记忆保留/作局部改动的边际行为作为 utility 训练目标，语义相关只作入池；固定历史预算且当前观察不计该预算。故障上下文与普通上下文的 utility 稀疏不同，候选漏召不能由 arbitration 修复，固定解码/有限任务和训练/干预全成本不授一般决策准确性。

**仅报告。** 固定候选预算和限定环境有证，漏召与费用仍在；不写成普遍 arbitration 分数。

### [Trained on What Screen Readers Cannot Read: Accessibility Debt in the GUI Corpora Behind Computer-Use Agents](https://arxiv.org/abs/2611.16107)

[精确 v1](https://arxiv.org/html/2611.16107v1)，独核 [R37](../_sources/daily-20261114/REVIEW.md#r37-六项既有-agent-候选的标准必要域)。可见标志仍需正面积，上报节点整体与真正触达的动作节点不是同分母。保持屏幕内的置乱将屏幕组成差与同屏目标选择效应拆开；两语料具体身份、任务选择、角色和时序不允许泛化成时间趋势、界面无障碍等级或模型能力。

**仅报告。** 已明确两个语料的分母和可见定义，不把截面观察写成任务覆盖、时间趋势或模型能力。

### [Reducing Batch Makespan for LLM Agent Workloads through Inference-Environment Coordination](https://arxiv.org/abs/2611.16661)

[精确 v1](https://arxiv.org/html/2611.16661v1)，独核 [R38](../_sources/daily-20261114/REVIEW.md#r38-六项原准入的-agent系统标准必要域精确-v1)。hybrid 的 KV 随 token 增长、recurrent 逐轨固定，显存预算与可入场轨数不能只看 cache 命中。worker affinity 保复用却可能增加排队/过期，环境执行反馈同样影响尾部；以整批完成时间而非单请求快判断，受工作负载、模型和队列结构限定。

**仅报告。** 整批相位和 affinity 尾部受负载限定，仍是特定 rollout 系统的配置证据。

### [Discovering Effective Agent Memory Designs through Program Evolution](https://arxiv.org/abs/2611.17068)

[精确 v1](https://arxiv.org/html/2611.17068v1)，独核 [R38](../_sources/daily-20261114/REVIEW.md#r38-六项原准入的-agent系统标准必要域精确-v1)。把 build/retrieve/compose 暴露在共同程序生命周期，搜索目标是否计成本会改变把 LLM 预算放 build 还是 query。跨 benchmark 时适配输入并固定代码，模块移植不是环境同一；两套 QA 中的 serving 限定不免离线演化、制备与评估，也不授开放 Agent 长期经验。

**仅报告。** 定义变化能改算法选中版本，但特定任务与 code 移植未授开放 Agent 稳定学习。

### [CapLite: Prompt-Injection Defense for Small Language Model Agents without Model-Written Security Artifacts](https://arxiv.org/abs/2611.17115)

[精确 v1](https://arxiv.org/html/2611.17115v1)，独核 [R43](../_sources/daily-20261114/REVIEW.md#r43-安全约束仅评防御测量三份已准入)。将写权限独立于候选模型的解释产物，只允许有用户授权属性的窄工具面；语义、读侧、最终文本和未覆盖工具不在保证域。给定 AgentDojo 版本不同测量有不同分母，未触发的失败不等安全证明，维护策略成本与良性失败保留。只用防御信任和评估边界，不采用攻击实现。

**已有覆盖：`PLATFORM-SECURITY`，[Ch72 对应论点](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization)。** 安全正文已要求不可绕过的请求与效果约束，读侧及未覆盖工具不从局部保护推安全。

### [When Both Sides Adapt: The Challenges of Evaluating Interactive LLM Systems](https://arxiv.org/abs/2611.17239)

[精确 v1](https://arxiv.org/html/2611.17239v1)，独核 [R38](../_sources/daily-20261114/REVIEW.md#r38-六项原准入的-agent系统标准必要域精确-v1)。相同预设 prompt 人口和各模型诱导的 prompt 人口估计不同对象；用户适应会使部署排序和离线排序不同，不表示离线“错”，也不代表任何观测 A/B 可识别因果。应限定测量权限、随时间稳定性及反转所需假设。

**仅报告。** 保排序反转所需假设与选择偏差；未建立通用线上可识别性或 benchmark 失效定理。

### [DiFiT: Distribution-Fidelity-guided Visual Token Pruning for Multimodal Large Language Models](https://arxiv.org/abs/2611.15069)

[精确 v1](https://arxiv.org/html/2611.15069v1)，独核 [R34](../_sources/daily-20261114/REVIEW.md#r34-四条原准入多模态材料的标准必要域)。同参考前缀下的答案分布与逐 token 分布是不同测量，按 full-token 正确/greedy 等组条件化后才解释 JS，且抽样存在反向翻转，部分作答也会失败。训练时的软教师与多预算监督不是减少 token 就必然实现的推理性质；全 token 仍有优势，多 scorer/backbone 与训练成本不得从固定预算对照外推通用端到端加速。

**仅报告。** 有测量盲区和有限蒸馏解法；各 backbone 与训练计算不足以改写预算—精度—速度的一般关系。

### [Prediction or Persistence? What Future-Prediction Scores Miss About World Models](https://arxiv.org/abs/2611.15082)

[精确 v1](https://arxiv.org/html/2611.15082v1)，独核 [R34](../_sources/daily-20261114/REVIEW.md#r34-四条原准入多模态材料的标准必要域)。同 encoder、预处理和能量读出只把预测器替换成 identity，同视频候选组成配对试验，区分预测增量与静态表征已有强度。V-JEPA 家族短时有边界，DINO-WM 无动作输入尤其偏离训练条件；配对未来检索不是闭环控制，原模型高于随机不等于其动力学模块的独有贡献。

**仅报告。** 这个可检验的反侧只涉及配对检索，不是闭环动力学否定；保模型训练条件不齐。

### [Keep Images in Sight: Visual Position Re-Anchoring for Long-Context MLLMs](https://arxiv.org/abs/2611.15100)

[精确 v1](https://arxiv.org/html/2611.15100v1)，独核 [R34](../_sources/daily-20261114/REVIEW.md#r34-四条原准入多模态材料的标准必要域)。控制相同 token，仅在提问前调整缓存视觉键的位置相位；values、文本与同图相对布局不变，不是改 attention 可见性。联合位移与 blank-image 对照和 attention mass 代理分开，完整 32K 性能只部分恢复，静态/连续日程适用条件与代价仍在；不推无损 KV 或实际 offload 加速。

**仅报告。** 有限模型的部分恢复支持位置定位，不授无损或位置重写适用于其他缓存消费者。

### [Duo: A Reciprocal World Model for Full-Duplex Interaction](https://arxiv.org/abs/2611.15131)

[精确 v1](https://arxiv.org/html/2611.15131v1)，独核 [R34](../_sources/daily-20261114/REVIEW.md#r34-四条原准入多模态材料的标准必要域)。Intent 的发声/等待和 Realization 的正在播放可并存，按共享 timeline 约束 chunk；跨帧 visual patch 必须先在本 chunk 内成组，attention mask 无法收回进入 token 的未来帧。生成步骤只读历史 KV，额外 clean forward 提交状态，Intent 与 Realization 的缓存淘汰边界不同；训练 CD 轨迹一致性和 DMD 成窗评分不是同一监督。30 个正常速回放案例的六项人工二值测量有同步反侧而非架构单因果，单机八卡分段重叠与 KV 管理不可外推跨负载 SLO、任意硬件或无等待。

**仅报告。** 作者架构、蒸馏和运行时同时变化；有限人工回放和单机执行不定完整实时能力。

### [Driving World Models Move the Camera, Not the Scene](https://arxiv.org/abs/2611.15260)

[精确 v1](https://arxiv.org/html/2611.15260v1)，独核 [R35](../_sources/daily-20261114/REVIEW.md#r35-同批剩余六条精确-v1-的标准必要域)。§3.1–3.3：重采样原行驶同轨速度和同一时刻的立体镜头参考，能拆场景响应与相机轨迹打分；内部 plan token 与 context 几何互换有限归因。修复例用自身 logged-speed 预测运输，不是部署时持有真实未来，仍有遮挡/生成缺失，不验证任意交互、任意横移或驾驶安全。

**仅报告。** 同轨 retime/stereo 和局部通道干预仅支持限定反事实，不能认证横移、交互或交通安全。

### [What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation](https://arxiv.org/abs/2611.15491)

[精确 v1](https://arxiv.org/html/2611.15491v1)，独核 [R35](../_sources/daily-20261114/REVIEW.md#r35-同批剩余六条精确-v1-的标准必要域)。§2、§4：预测时长、实际承诺多少步、异步等待和 chunk 接缝是不同杠杆；缩短承诺在新动作实际不同、且并行与连续约束允许时才可能省掉陈旧。固定 π0.5 的两个模拟/三个受限机器人任务支持策略与执行共评，不可直接推普遍最适阈值、低延迟充分性或生产安全。

**已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 对应论点](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约)。** 书稿已有动作 chunk 时间合同和陈旧/连续性权衡，固定 π0.5 好处不替既有控制边界。

### [CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models](https://arxiv.org/abs/2611.15602)

[精确 v1](https://arxiv.org/html/2611.15602v1)，独核 [R35](../_sources/daily-20261114/REVIEW.md#r35-同批剩余六条精确-v1-的标准必要域)。共享 3D proxy 控制结构/遮挡/视角，RGB 与先验提供外观；共享世界坐标不自动让每个视角的生成像素一致。成对监督、joint 视角对照与 150 样例只说明受限的两视图结果，不证任意多人伸缩、真实长期动力学、任意世界或线性显存。

**仅报告。** 两视图及有限样例不能把共享代理变化升成多人通用一致性。

### [UniSpark: Exploring Hybrid Attention for Multimodal Understanding and Generation](https://arxiv.org/abs/2611.16517)

[精确 v1](https://arxiv.org/html/2611.16517v1)，独核 [R35](../_sources/daily-20261114/REVIEW.md#r35-同批剩余六条精确-v1-的标准必要域)。noisy 目标允许读取 public prefix，完成预测前保持私有；全注意力由 mask 隔离，线性模块另需丢弃 recurrent/conv 已被污染的临时更新。clean representation 公布后才可作后续可见证据，训练 packing 同样须隔离样本。统一支持理解和生成并不证明二者互相改善，重编码和分期训练仍有成本。

**已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 对应论点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可复用的历史必须先排除标签与未完成状态)。** 书稿已要求可复用历史排除未完成状态；本实现另对 recurrent/conv 丢暂态，未授通用统一模型收益。

### [eDMD: Endpoint Distribution Matching for Few-Step Diffusion Distillation](https://arxiv.org/abs/2611.17194)

[精确 v1](https://arxiv.org/html/2611.17194v1)，独核 [R35](../_sources/daily-20261114/REVIEW.md#r35-同批剩余六条精确-v1-的标准必要域)。允许所有 denoise step 使用同一个 fake score，但估计分布只看最终产物；exact denoiser 展开的教师 guidance 项与 endpoint mismatch 项不同，不能把其中条件定理说成真实优化目标梯度无条件消失或训练保证收敛。四个图像 backbone 结果还改了 teacher supervision，不把整体收益当仅分布参考单因果，也不外推所有视频任务。

**仅报告。** 有 exact denoiser 条件与有限图像比较，真实跨视频训练不享无条件梯度结论。

### [Back to Pixels: Lifting Latent Video Diffusion into Pixel Space](https://arxiv.org/abs/2611.17336)

[精确 v1](https://arxiv.org/html/2611.17336v1)，独核 [R35](../_sources/daily-20261114/REVIEW.md#r35-同批剩余六条精确-v1-的标准必要域)。§4.2/§4.5：每帧 patch 和局部像素头替代视频 VAE 时空块，但仍用继承后再训练的 DiT；缩短 control-to-screen 等输入等待，不等提高稳态帧吞吐。相同数据/控制的重渲染实验有 FVD 反侧，交互模型长程误差仍漂，不能把实测时延写成跨 GPU、分辨率和任务的免费收益。

**仅报告。** 只保相同数据对照的交互时延与 FVD 反侧，不把 codec 替换当全域吞吐改进。

### [Fast Inference-Time Policy Refinement via Action-Affine World Models](https://arxiv.org/abs/2611.15011)

[精确 v1](https://arxiv.org/html/2611.15011v1)，独核 [R41](../_sources/daily-20261114/REVIEW.md#r41-另外六条原准入的精确标准必要)。§III/IV-A：用固定名义行为附近的局部响应预测，再求代价匹配的有界修正，要求优化表示和目标允许相应近似；生状态呈仿射不自动给真实目标二次。两个模拟、冻结基线与候选预算限制，不推实际设备安全或包含 base 的端到端耗时。

**仅报告。** 近似条件、成本人口和模拟边界不足以给真实动作最终控制权。

### [AFTER: A World Model with Adaptive Fast--Slow Timescales for Error-Driven Retention](https://arxiv.org/abs/2611.15215)

[精确 v1](https://arxiv.org/html/2611.15215v1)，独核 [R41](../_sources/daily-20261114/REVIEW.md#r41-另外六条原准入的精确标准必要)。§4：短状态快速响应、慢状态保留和门控输入信号各有作用，同样突然的短扰与持久变化不能提前假定一样。不同模拟与一组真记录的预测误差不等全场轨迹控制能力，缺新观察和域外变化仍需另验；无操作性物理流程。

**仅报告。** 有限预测结果未建立真实闭环平稳性与域外适配上限，不指定通用快慢权重。

### [Bind-WAM: Binding-Uncertainty-Guided Selective Future Imagination in World Action Models](https://arxiv.org/abs/2611.15368)

[精确 v1](https://arxiv.org/html/2611.15368v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。离线标签按不可见、角色错配和身份漂移建立，线上只用小预测器在共享模型的直接动作与联合未来动作之间切换；阈值扫过更高联合调用不保证更好。保离线辅助模型成本、误路由和模拟协议，非任意闭环保证。

**已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 对应论点](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#future-to-action-通路要验证因果使用而非只看联合生成)。** 书稿的 Future-to-Action 已要求单独验证真实消费、在线可得性和成本，阈值有限实验不授通用替换。

### [ActionCodec2: A Streaming Action Tokenizer](https://arxiv.org/abs/2611.15490)

[精确 v1](https://arxiv.org/html/2611.15490v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。重建状态误差与分组符号合并同时控制可解码前缀，而非先生成完整块才开动。单 checkpoint 的运行中排队与环境暂停对照确证消费时钟不同；benchmark 成功不能脱离控制周期、空队列默认和 token 生成延迟推一般速度或稳定性。

**已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 对应论点](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约)。** 现有 chunk 段明确生成与物理承诺、消费/空队列边界；具体 codec 对照不更改控制权。

### [Marginal-Preserving Coupled Diffusion Composition for Long-Horizon Planning](https://arxiv.org/abs/2611.15585)

[精确 v1](https://arxiv.org/html/2611.15585v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。噪声耦合改块间联合分布，仍保持单块高斯边际；协调重叠模式的条件依赖先验的有效对齐，不是每块准确率改变或额外 verifier。离线拼接/有限模拟与 toy 条件不能认证任意时域、所有约束或安全。

**已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 对应论点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#给并行边际补依赖共享随机条件与提交分组)。** 书稿已把共享随机条件和依赖补全列为并行因子化分支；toy 定理不授一般连贯。

### [Recover, Don't Just Continue: Learning from Feedback for Physical Failure Understanding and Correction](https://arxiv.org/abs/2611.15651)

[精确 v1](https://arxiv.org/html/2611.15651v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。成功判断、可观察原因、恢复子目标和验证结果分开标注；故障构造与自身诊断前缀给分布错位入口。可行 recovery 标签来自有执行采样的有限环境，不给自然语言原因最终验证权，模拟、观测与收集成本保留。

**仅报告。** 仿真和有限可取得标签支持分布错位修正，不授诊断文本执行许可。

### [What Can a VLA Learn from the Agent That Calls It? Task-Level Experience Distillation for Embodied Navigation](https://arxiv.org/abs/2611.16246)

[精确 v1](https://arxiv.org/html/2611.16246v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。保持任务意图并复用整段成功轨迹，不把所有偏离片段当模仿目标，按进度屏蔽并显式教停止；和重标目标不同。成功选择、停止标签和限定路径长/时间参与结果，不能推不见目标或一般停机保证。

**仅报告。** v1 有成功者选择及路径条件；后验 NavRAG-CE/第二轮修复不能倒灌，未推一般导航。

### [EgoX: Egocentric Cross-Embodiment Manipulation with Embodiment Dreaming](https://arxiv.org/abs/2611.16728)

[精确 v1](https://arxiv.org/html/2611.16728v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。共享 trunk 依靠可对齐观察/动作语义，其余信号分别经机体适配路径；不是控制空间相同。五任务、六机体的 ID/OOD 条件相对于目标示教，数据混合及目标适配仍付费，未证零样本任意机体。

**仅报告。** 在五任务六机体的受限迁移验证，不成立为任意公共控制接口。

### [SALA: Semantically Aligned Latent Actions Enable Dual-Axis Scaling of Embodied Foundation Models](https://arxiv.org/abs/2611.17110)

[精确 v1](https://arxiv.org/html/2611.17110v1)，独核 [R42](../_sources/daily-20261114/REVIEW.md#r42-七条已准入-vla-系统边界必要)。把非配对视频的动作描述相似度变为软邻域监督，和同片重建约束单独对照；去对齐损失下降不等人类和机器人动作可任意互换。模拟的跨机器人代理与真实机体分开，离线扩展单次损失不预测在线独立成功。

**仅报告。** 用重建与软邻域对照限制采用；局部同域指标不证明机体间动作可互换。

### [metalSPARSE: A 2:4 Semi-Structured Sparse GEMV Kernel for Apple Silicon GPUs](https://arxiv.org/abs/2611.14545)

[精确 v1](https://arxiv.org/html/2611.14545v1)，独核 [R38](../_sources/daily-20261114/REVIEW.md#r38-六项原准入的-agent系统标准必要域精确-v1)。只有 compressed bytes 确实少读且 register 解包不超支，2:4 带宽优势才进入实算；没有相应 tensor-core 路径的 prefill 与 decode 不是一个算量口径。不同引擎倍率和长窗/位宽质量分开，作者亦未提供等 bytes 的 4bit 对照，无硬件/服务普适加速。

**仅报告。** 保持两精度/长窗质量及不同引擎的口径，不把 2:4 encoder 变成通用 tensor-core 改进。

### [KernelMosaic: An Open Dataset and Agentic Framework for CUDA Kernel Generation](https://arxiv.org/abs/2611.14604)

[精确 v1](https://arxiv.org/html/2611.14604v1)，独核 [R38](../_sources/daily-20261114/REVIEW.md#r38-六项原准入的-agent系统标准必要域精确-v1)。相同示例数与 epoch，用带实测修订的 trajectory 改变测试和迭代行为，而 L3 仍无解。更多 token、工具调用、数据制备和不同测试强度计入，正确/快于 eager 不等强同等资源比较或生产 kernel 保证。

**仅报告。** 不同长度和工具费及 L3 未解说明仍是语料对照，不是同成本生产代码保证。

### [Together Compiler: Continual Compilation for AI Inference](https://arxiv.org/abs/2611.14681)

[精确 v1](https://arxiv.org/html/2611.14681v1)，独核 [R38](../_sources/daily-20261114/REVIEW.md#r38-六项原准入的-agent系统标准必要域精确-v1)。独立内核计时快但真实流量分布下不一定保排序，完整服务调测则付启动/复位；持久阶段与分级试验试图让目标被近似量和真实运行共同验证。具体厂商流量/热部署不是可转移的普适提升、部署安全或测量净费下界，不写无完整条件的倍率。

**仅报告。** 有限厂商流量只支持用途分责，不能从 tier surrogate 推实际质量、净费和上线安全。

### [SlipStream: Enabling HBF for GPU Systems by Mitigating the Latency and SRAM Overheads](https://arxiv.org/abs/2611.14776)

[精确 v1](https://arxiv.org/html/2611.14776v1)，独核 [R39](../_sources/daily-20261114/REVIEW.md#r39-六项系统标准必要域精确-v1沿用本日准入)。页请求首次被真实 demand 消费才退 tracking slot，不是看到内存 return 就释放；页粒度和可预测访问控制了长延迟所需窗口，仍会遇到分布不均/占满 staging。公开模拟中 data-independent 核与拟议 HBF，不认证可买硬件、任意动态工作负载或实际系统成本。

**仅报告。** 拟 HBF 的规则内核模拟说明窗口上限，不是可部署实现或动态内存普遍行为。

### [FIRE: Failure Isolation and Reliability for Production-Connected Experiments at Scale](https://arxiv.org/abs/2611.14962)

[精确 v1](https://arxiv.org/html/2611.14962v1)，独核 [R39](../_sources/daily-20261114/REVIEW.md#r39-六项系统标准必要域精确-v1沿用本日准入)。隔离下游与团队共享真实依赖的保真不同，可分别约束副作用范围、记录按实验归因的健康指标和明确的取消。单推荐系统的运行观察及取消分母不证因果、完全隔离或可越过安全政策；只采评价与隔离分层，无可利用路径。

**仅报告。** 单生产推荐系统记录仅给隔离/观察接口的实例，不宣通用隔离或业务效用。

### [TQIR: Trellis Quantization with Integer Reconstruction for Bandwidth-Efficient Edge LLM Acceleration](https://arxiv.org/abs/2611.15231)

[精确 v1](https://arxiv.org/html/2611.15231v1)，独核 [R39](../_sources/daily-20261114/REVIEW.md#r39-六项系统标准必要域精确-v1沿用本日准入)。§III/IV：存码、重构出的整数权重、activation 算术是三种位宽；整数解码和匹配的 transform 硬件还需配不同 trellis 边界。指定模型困惑度与 16nm 综合的 decoder 不合并成硅片端到端；保量化、pipeline 及非目标任务的验证条件。

**仅报告。** 合成 decoder 与模型 PPL 属不同层，未足以改写量化产物的实际跨硬件消费范围。

### [Starscream: Reimagining LLM Sharding on AMD Instinct GPUs with GPU Partitioning](https://arxiv.org/abs/2611.15951)

[精确 v1](https://arxiv.org/html/2611.15951v1)，独核 [R39](../_sources/daily-20261114/REVIEW.md#r39-六项系统标准必要域精确-v1沿用本日准入)。§IV-A：分区只是暴露原有 NUMA 层级，继续沿同一轴切会改变 shape、KV 重复和通信；intra-GPU 采用另一轴须分别满足各 kernel 与跨层消费者的映射。指定 AMD 型号及路由/comms 部分测量不移植到其他拓扑或任意模型。

**仅报告。** 与仅多逻辑设备不同；局部 AMD 拓扑和模型实验不给跨设备推荐。

### [Local Coordination for Efficient Small-Model RL on TPUs](https://arxiv.org/abs/2611.16301)

[精确 v1](https://arxiv.org/html/2611.16301v1)，独核 [R39](../_sources/daily-20261114/REVIEW.md#r39-六项系统标准必要域精确-v1沿用本日准入)。将频繁 rollout 问答、分组和入场就近，而保全局 sharded 优化和版本发布；减 host 协调对短步小模型主要，不是所有大模型都应去中心。闭源 Pathways 调参限制、不同精度和配置、稳态 decode-heavy 定义均保，不拼 profile 与端到端成绩。

**仅报告。** 短 step 和小模型的 host 开销边界保留，不推 TPU 全负载或去中心普遍更优。

### [LazyWeights: Decode-on-Demand Edge LLMs](https://arxiv.org/abs/2611.17108)

[精确 v1](https://arxiv.org/html/2611.17108v1)，独核 [R39](../_sources/daily-20261114/REVIEW.md#r39-六项系统标准必要域精确-v1沿用本日准入)。§VIII：调 codes 的熵仅是有损量化选择，后续 Huffman 交换字节不改既定整数码；GPU 仍读取原格式需要里层解压和索引。FPGA bit/cycle 对照不当目标 SoC 时钟，Jetson 的设备实测乘以综合 decoder 不是整片实测，外部慢存储也可反退。

**仅报告。** Jetson 实测、FPGA 原型、外存敏感性不拼成整体产品收益。

### [Trait Hitchhiking in LLM Post-Training](https://arxiv.org/abs/2611.14683)

[精确 v1](https://arxiv.org/html/2611.14683v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。相邻权重对同一动作 span 的重分给选择协方差，再与同问题替代输入的行为变化分开。合成算术及已知提示人口能解释一小段训练漂移，不锁定跨模型性状、全部偏差或部署因果。

**仅报告。** 少量合成及限定提示人口只支持诊断，跨模型性状稳定性未证。

### [RE-PRESENT: Evidence Triangulation across Alternative Candidate-Space Views for Efficient LLM Ensemble Inference](https://arxiv.org/abs/2611.14780)

[精确 v1](https://arxiv.org/html/2611.14780v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。先在原题独立产生，分歧才给更多视角看候选，以 log-pool 汇证。候选缺正确解、不同模型同源偏误与多调用成本都不因多数同意消失。

**仅报告。** 额外调用、同源误差和正确项缺失限制采用，不把共识当真值或通用协作机制。

### [AutoAssumption: Searching over Assumptions Discovers ML-Systems Algorithms](https://arxiv.org/abs/2611.14844)

[精确 v1](https://arxiv.org/html/2611.14844v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。proof graph 追踪变动的显式假设和受影响定理，版本绑定及 Lean 过只证明写进规格的义务。独立任务、效率测量和运行实现另核；固定搜索及噪声不能认证普遍算法更好。

**仅报告。** Lean 只证书面义务，规格与实现仍待独立验证；未给通用优化质量保证。

### [Early Signals, Strong Decisions: Prefix-Guided Sampling for Parallel Test-Time Scaling](https://arxiv.org/abs/2611.14965)

[精确 v1](https://arxiv.org/html/2611.14965v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。固定总 token 在广试前缀和完成候选间分配，放大弱但可用 prefix 信号的对照，不能从更多前缀或进度平台推真实 wall time。无可靠前缀分时保持测试冒险和搜索成本。

**仅报告。** 等 token 下的路线有前缀弱信号边界，不改端到端首轮容量和延迟估算。

### [Same Task, Different Statement: When and How Reformulation Helps LLM Problem Solving](https://arxiv.org/abs/2611.14997)

[精确 v1](https://arxiv.org/html/2611.14997v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。需要真正保答案/约束，以等价改写、多抽原始和随意同义对照分别说明。对每题事后挑最佳是 oracle，不作可用路由的期望收益；核选择误差与附加调用。

**仅报告。** oracle 改写选择与可部署选择成本不同，不能把措辞差额当跨任务模型能力。

### [EvoX: Rethinking the Agent Harness as a Runtime Policy](https://arxiv.org/abs/2611.15006)

[精确 v1](https://arxiv.org/html/2611.15006v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。仅保 Contrast 的可比输入、harness 条件/工具结果和可执行环境验收；区分声明参数与实际发送。作者受限 runner 和候选不能独享“同模型”因果，发布收益/普遍平台健壮性不采用。

**仅报告。** 所测 runner 改动与其候选范围限定，改进数字不独归通用架构。

### [Verify by Doing: Co-Evolving Agent Execution and Evaluation without External Feedback](https://arxiv.org/abs/2611.15276)

[精确 v1](https://arxiv.org/html/2611.15276v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。变更评审在固定作品上看证据覆盖，变更 actor 要重跑真实执行。任务内以工具观察减少未知，仍没有独立真实标签的自动真值权限，执行、比较与回滚费单列。

**仅报告。** 观察工具有助于定位，仍缺跨任务真值、生产恢复和总体成本保证。

### [Where Autonomy Belongs: A Separation of Powers for Agentic Program Evolution](https://arxiv.org/abs/2611.15309)

[精确 v1](https://arxiv.org/html/2611.15309v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。治理、产候选和评测各持不同状态，约束应绑定实际可见性；论文也举已有实现中“隔离”口径与工件差异。只取防御边界、可复核对照与独立迁移，不读或采用绕过实现。

**仅报告。** 只采用限定隔离对照与迁移观察，现有核心证据不证明任意消息边界可强制。

### [MIGRO: A Decoupled and Portable Long-Term Memory System for Language Models](https://arxiv.org/abs/2611.15315)

[精确 v1](https://arxiv.org/html/2611.15315v1)，独核 [R45](../_sources/daily-20261114/REVIEW.md#r45-六条已题摘拟入选的具体必要)。独立存原观察及更改关联，近似语义索引仅作选择；让下一 host 将所选原记录重新编码和继续写，不能把旧模型 latent 当同 token。存储、重编解码/retention 与有限任务的精度保，不签隐私或所有迁移。

**已有覆盖：`AGENT-MEMORY`，[Ch77 对应论点](../../../../books/part-07-agent/77-memory.md#连续-consolidation-必须保留可回放的-episodic-evidence)。** 书稿已有原记录、派生索引和回放的分责；所测 raw 资产兼容不是跨模型 state 等价。

### [Right Answers, Inconsistent Evidence: Source-Level Counterfactual Auditing of Large Audio-Language Models](https://arxiv.org/abs/2611.15463)

[精确 v1](https://arxiv.org/html/2611.15463v1)，独核 [R45](../_sources/daily-20261114/REVIEW.md#r45-六条已题摘拟入选的具体必要)。同构混合里仅删 target 看分差不能排 baseline 偏好；要在删各 rival 后验仍含目标的全部视图分数是否在无目标之上。任何共同 threshold 不能修一个相对次序倒转，有限合成与已答对人口不说明真实感知原因。

**仅报告。** 固定合成/已答对人口给音频评价警报，不是现场因果、自适应阈值或通用感知不足。

### [The Illusion of Diversity: Aligning LLM Exploration via Effective Entropy](https://arxiv.org/abs/2611.15493)

[精确 v1](https://arxiv.org/html/2611.15493v1)，独核 [R45](../_sources/daily-20261114/REVIEW.md#r45-六条已题摘拟入选的具体必要)。全局散度允许失败输出提高探索 proxy，仅对 verifier 可行集合估并分别计其质量与解法数。verifier 覆盖、正确样本稀缺及重复和附加评分费用限制；不能以全局熵变化直接批准有效解路丰富。

**仅报告。** 依赖可核验解集合及重复采样预算，适用于限定诊断而不是把 proxy 当完整优化目标。

### [Testing Conversation Preservation Across LLM APIs: A Rule-Based Oracle for Detecting Silent Information Loss](https://arxiv.org/abs/2611.15543)

[精确 v1](https://arxiv.org/html/2611.15543v1)，独核 [R47](../_sources/daily-20261114/REVIEW.md#r47-新拟p中九条限定必要)。译文能提交、schema正确不证明源会话义务可表示，需声明丢失、压缩和目标不支持，并对已有API行为配对验证。round-trip会混第二次译误，目标端点和版本也改变结果。

**仅报告。** 如此映射在两端 schema/版本同意时有用；API 特定误差未形成跨平台保证。

### [Prior-as-Skill: Remember Outside and Read Inside with On-Policy Self-Distillation for Self-Evolving VLM Agents](https://arxiv.org/abs/2611.15766)

[精确 v1](https://arxiv.org/html/2611.15766v1)，独核 [R45](../_sources/daily-20261114/REVIEW.md#r45-六条已题摘拟入选的具体必要)。步骤顺序的先验在模型外可查，只有观察不足才路由为证据候选；完整可见时需抵抗与熟悉顺序冲突的误推。仅合成技能、受限缺帧/调序与 VLM，先验检索和提示成本另核。

**仅报告。** 仅有限合成缺帧和调序，不能把先验查找升级为真实动作的通用观察替代。

### [Shared Item-Level Error Limits the Aggregation of Small Language Models in Fermi Estimation](https://arxiv.org/abs/2611.16315)

[精确 v1](https://arxiv.org/html/2611.16315v1)，独核 [R45](../_sources/daily-20261114/REVIEW.md#r45-六条已题摘拟入选的具体必要)。条件于问题/运行的 draw 未相关，不等各题共享偏差消失；须分解题间共同成分与 draw 方差，再比独立的最终误差和交互费。Fermi log-error 人口结果不证明组合总无益。

**仅报告。** Fermi log-error 的负结果不授其他任务的协作无益，保同资源乃至交互费条件。

### [One Model, Two Precisions: Does Disagreement Between Quantized Copies Tell You When a Small Model Is Wrong?](https://arxiv.org/abs/2611.16478)

[精确 v1](https://arxiv.org/pdf/2611.16478v1)，独核 [R45](../_sources/daily-20261114/REVIEW.md#r45-六条已题摘拟入选的具体必要)。§3及实测：两个小模型的低精度分歧需和原 confidence、匹配扰动幅度、备选读入开销一起比；留出与开发拟合分开。低位顺序复试并非同 cost 已验，且 simulated quantization/有限 MCQA 不授真实硬件速度和普遍基线败。

**仅报告。** 两小模型模拟量化反侧不排其它置信手段，不是硬件预算结论。

### [HeMeR: Heterogeneous Memory Reconciliation for Embodied Agents via Structured KV Reuse](https://arxiv.org/abs/2611.16487)

[精确 v1](https://arxiv.org/html/2611.16487v1)，独核 [R46](../_sources/daily-20261114/REVIEW.md#r46-拟入选中的六条采用域必要)。声明式/工作记忆变更后按依赖映射到 KV 区间重建，位置搬移用目标位置变换但不裁掉原上下文依赖；跨 adapter 复用还须其 cache 可兼容。具名有效前提、metadata/额外重算与操作生命周期保，不授任意异构交换实时正确。

**已有覆盖：`INFER-KV-CACHE`，[Ch45 对应论点](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩索引与共享必须提交同一个-kv-identity)。** 书稿已有 kv identity 与依赖/布局触发失效；位置搬移或跨 adapter 局部接口不能覆盖先前 context。

### [The Value of Thinking: Learning When to Reason in Hybrid Decision Models](https://arxiv.org/abs/2611.16961)

[精确 v1](https://arxiv.org/html/2611.16961v1)，独核 [R46](../_sources/daily-20261114/REVIEW.md#r46-拟入选中的六条采用域必要)。同冻结模型已有表示作快速决策和慢路由，按给定取值接口和增量预算检何时支付完整生成，与普通缩短 CoT 不同。无生成不等不做 prefill，读出口有任务标签限制和路由误拒，成本边界另验。

**仅报告。** 可用标签接口、prefill 费用及路由错失限定效用，留为局部选择而非通用免生成规则。

### [Cited but Unused: Parametric Provenance in Retrieval-Augmented Generation](https://arxiv.org/abs/2611.17161)

[精确 v1](https://arxiv.org/html/2611.17161v1)，独核 [R46](../_sources/daily-20261114/REVIEW.md#r46-拟入选中的六条采用域必要)。正文匹配不证明答案消费了证据；替换同一事实来测回答跟随，但改动范围与强度决定对照。原默认忽略标题、修正后估计明显减小，是不可跳过的反侧；不声称实际逐条内部来源已观察。

**仅报告。** 输入距离、标题和底率显著改变估计；不以反事实输出反应授权真实内部 attribution。

### [Honesty Is a Race: Predicting When Verifiable-Reward RL Teaches a Model to Bluff](https://arxiv.org/abs/2611.15779)

[精确 v1](https://arxiv.org/html/2611.15779v1)，独核 [R46](../_sources/daily-20261114/REVIEW.md#r46-拟入选中的六条采用域必要)。面对只有一侧可验证的任务，同初始均值不决定训练方向；一阶局部条件同时依赖核验成功和跨类型梯度平均。守可验证事件的度量而不把少量玩具或局部奖励条件推广为模型普遍诚实。

**仅报告。** 局部梯度与玩具对照提示验收边界，不泛化到全面诚实状态或隐含意图。

### [Incentive-Responsive Agents: A Principal-Agent Framework, Metric Suite, and Runtime Architecture for Long-Lived Personal AI Agents](https://arxiv.org/abs/2611.15515)

[精确 v1](https://arxiv.org/pdf/2611.15515v1)，独核 [R46](../_sources/daily-20261114/REVIEW.md#r46-拟入选中的六条采用域必要)。§§4.4–5与7.5：区分配置是否可实际消费、核验、持续激励与资源，固定仿真的拆除对照中验证保净值却可能损资源ROI；保外部用途、假设核验和算力成本，不采仿真经济收益为上线结论。

**仅报告。** 模拟的 ROI 及局部拆分无法证明真实用户付费意愿、服务稳定性或生产经济收益。

### [MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks](https://arxiv.org/abs/2611.15754)

[精确 v1](https://arxiv.org/html/2611.15754v1)，独核 [R44](../_sources/daily-20261114/REVIEW.md#r44-新一批题摘拟p中六项精确必要不提前计正文或books)。在维护角色与协作结构时，跟踪已定位的 harness 错误是否仍复现，不只最终答对率；在同信息搜索任务的有限对照下也要记角色共改、judge 与优化成本。

**仅报告。** 微型搜索和角色共变不是独立 engine 机制，不将优化输出直接当验收结果。

### [JudgeMix: Judge-Guided Mixed-Rollout Data Synthesis for LLM Agents](https://arxiv.org/abs/2611.16174)

[精确 v1](https://arxiv.org/html/2611.16174v1)，独核 [R44](../_sources/daily-20261114/REVIEW.md#r44-新一批题摘拟p中六项精确必要不提前计正文或books)。judge 决定何时替 target 行为干预，另外改变 SFT 的正确状态权重，分别影响 rollout 分布与拟合目标。调低正确状态权重不等证明正确行为必保，比较专家/评判器预算和局部状态支持。

**仅报告。** 两种干预改变不同东西；局部量和训练花费不能推普遍最优专家分配。

### [Turning Multi-Agent Communication into Token-Level Credit with On Policy Self Distillation](https://arxiv.org/abs/2611.16206)

[精确 v1](https://arxiv.org/html/2611.16206v1)，独核 [R44](../_sources/daily-20261114/REVIEW.md#r44-新一批题摘拟p中六项精确必要不提前计正文或books)。未来消息只作训练期特权 teacher，按事实/轨迹相关挑入，再比较同一学生 token 概率，不在部署提供未来。外部筛选、替代标签质量和同轨迹的贡献关联限制因果，单层团队结果不直接授所有代理通信。

**已有覆盖：`TRAIN-SFT`，[Ch29 对应论点](../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物)。** 书稿已有教师与学生的信息可得性分离；局部 leave-one-out 不授所有团队通信因果。

### [Evidence-Governed Adoption of Self-Generated Updates in Autonomous AI Agents](https://arxiv.org/abs/2611.16378)

[精确 v1](https://arxiv.org/html/2611.16378v1)，独核 [R44](../_sources/daily-20261114/REVIEW.md#r44-新一批题摘拟p中六项精确必要不提前计正文或books)。冻结候选后用新配对样本，并对 evaluator 差异独立校准，相对较稳定版本同时核各保护能力；正式部署与 canary 承诺不同。置信界依赖审计人口和误差预算，反复参考替换或隐藏失败不在单次区间。

**已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#upgrade-certification-要把-candidate-search-与独立证明分开)。** 书稿的 upgrade 已分候选搜索与独立证明，路径比较受审计人口和参照漂移影响。

### [From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research](https://arxiv.org/abs/2611.17041)

[精确 v1](https://arxiv.org/html/2611.17041v1)，独核 [R44](../_sources/daily-20261114/REVIEW.md#r44-新一批题摘拟p中六项精确必要不提前计正文或books)。按从属报告的 rubric 调整传播团队 credit，区分 evidence 价值与团队成功。局部 BrowseComp 控制与其他任务的汇总结果不合并；关键路径缩短不是所有代理总 token、外部调用或真实可靠性。

**仅报告。** 有限任务中报告得分不独立授证据真值；关键路径省时非总 token/费用。

### [Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents](https://arxiv.org/abs/2611.17167)

[精确 v1](https://arxiv.org/html/2611.17167v1)，独核 [R44](../_sources/daily-20261114/REVIEW.md#r44-新一批题摘拟p中六项精确必要不提前计正文或books)。同架构线上只见 prefix 与离线完整轨迹评分是不同角色；具名子目标与 no-op 抽样可区分误选动作，不能向在线脱离轨迹的过滤器移植后见收益。实验标签、封闭环境和选择问题本身仍限定。

**仅报告。** 后见效果与可用信息的贡献不可混合，限定环境不授可部署动作过滤能力。

### [AgentSSL: Can MLE Agents Leverage Unlabeled Data?](https://arxiv.org/abs/2611.17323)

[精确 v1](https://arxiv.org/html/2611.17323v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。可生成出用无标签数据的候选，与基于小有标签集的proxy能识别较好方案不等；用固定搜索、选择与退化区分是采用域，领域结果不纳入。本估计依样本数/调参与候选费用，不能泛推标签能被替代。

**仅报告。** 只保固定搜索人口外部成本与代理退化，领域收益实验不进书。

### [Leaderboard Hacking: Preference-Based Model Evaluations are Vulnerable to Manipulation](https://arxiv.org/abs/2611.14769)

[精确 v1](https://arxiv.org/html/2611.14769v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。评价协议应监控投票人口、不同参与方式及候选集合更换的排名不确定度；固定公开量级不能代表全站或其他区域的同等变化。只取防御验证与区间，不采用或复述操纵流程。

**仅报告。** 保特定榜单构成的评价限制，不提供操纵或通用置信度。

### [SwarmSafe-Delta: Isolating Message Effects on LLM Agent Safety](https://arxiv.org/abs/2611.16123)

[精确 v1](https://arxiv.org/html/2611.16123v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。冻结上游后用格式匹配的成对对照，分通信对完成与对授权动作的影响；可无消息完成和确需消息的任务不是同人口。合成任务、模型版本、状态定义不支持真实发生率，只取防御审计。

**已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#matched-counterfactual-必须保持任务界面detector-零命中只能形成下界)。** 书稿已有匹配反事实保任务接口、权限与检测边界；局部防御对照不授真实风险率。

### [Data-Efficient LLM Safety Alignment Guided by Interpretable Features](https://arxiv.org/abs/2611.16183)

[精确 v1](https://arxiv.org/html/2611.16183v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。训练信息可以按覆盖的样本份额选，但正确拒绝与无害误拒需要不同切片；同配置分训两个子集提供有限反侧。任务族、judge 与训练成本不能仅用规模更小抹平；不读危险数据构造。

**仅报告。** 仅所测子集和分类器，样本节省不自动保证域外效用与安全。

### [Eliciting and Mitigating Specification Satisficing in Coding Agents](https://arxiv.org/abs/2611.16289)

[精确 v1](https://arxiv.org/html/2611.16289v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。在同题依实际提交、已有选项与未满足要求建立对照，避免接受模型自报“已经兼顾”。修复增益对显式可测试要求成立域较窄，额外重试/训练和既有测试覆盖保，不认证普遍合规。

**仅报告。** 显式验收点有诊断收益，隐含要求、测试覆盖和额外训练仍限制适用。

### [Safety as a Budget: Calibrating the Control Channel of Constrained GRPO for Vision-Language Models](https://arxiv.org/abs/2611.16628)

[精确 v1](https://arxiv.org/html/2611.16628v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。绝对安全率被 scorer 均值系统偏差移位，即使有排序价值；训练的组归一化又可能改乘子的约束传递。核两条失败分别试，不用成对偏好兑换真实率，所测VLM/标签和闭环成本有限。

**仅报告。** 有限 VLM/标签和组归一化配置支持这两项防御诊断，不宣通用预算保证。

### [Skill Adapter: Personalized Modification and Online Routing of General-Purpose Skills](https://arxiv.org/abs/2611.17007)

[精确 v1](https://arxiv.org/html/2611.17007v1)，独核 [R48](../_sources/daily-20261114/REVIEW.md#r48-新拟p八条中七条有限必要15479单独边界)。skill 与用户 overlay 各可索引，但真正任务可见时才重评实际适用资格与当前 adapter。新状态切换不消版本冲突/权限，不由受限路由消融宣布全系统安全或无需冷启动。

**仅报告。** 局部切换消融留报告；未给端到端授权、数据隔离和全系统启动保证。

### [PhysLoop: Harnessing LLMs' Physics Awareness for Self-Improving Video Generation Models](https://arxiv.org/abs/2611.16748)

[精确 v1](https://arxiv.org/html/2611.16748v1)，独核 [R46](../_sources/daily-20261114/REVIEW.md#r46-拟入选中的六条采用域必要)。把原模拟像素标签与可能改变几何的后处理视频分成资产，局部修复要另验受控区间外保留；未给处理后原深度直接使用资格。原 v1 人审/修复成功只其有限口径，不读不混后续实验修订。

**已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 对应论点](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#派生模态与结构化载荷的事实责任)。** 书稿已有派生模态须回指生产者、时钟和几何对齐，局部外部帧不变不是区间内真实性。

### [When Safety Becomes an Attack Surface: Manipulating Abstention in Tool-Using AI Agents](https://arxiv.org/abs/2611.14864)

[精确 v1](https://arxiv.org/html/2611.14864v1)，独核 [R49](../_sources/daily-20261114/REVIEW.md#r49-五个安全信号与-15479-的限定结论)。精确 v1 限防御评价：同受控任务分别测核实后的回避行为与仍可安全完成的工作，使用匹配的对照与实际行动记录，而不接受模型自报。只在所测变体、模型和判分协议成立，不采任何攻击实现。

**已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#outcome-witness-决定分数能够声明到哪里)。** 现有 outcome witness 不以文本独立背书动作；固定人口的防御结果不泛为生产风险率。

### [Scale-Induced Semantic Shift in Visual Prompt Injection Against VLMs and Web Agents](https://arxiv.org/abs/2611.16744)

[精确 v1](https://arxiv.org/html/2611.16744v1)，独核 [R49](../_sources/daily-20261114/REVIEW.md#r49-五个安全信号与-15479-的限定结论)。精确 v1 限部署验收：入站所验表示应与真实消费路径的语义对应，固定输入与显示路径的对照才有说明力。结果不授未知变换、视觉隐蔽性或通用检测能力；不采转换操作。

**仅报告。** 只取特定显示/消费路径中的防御验收差额，无通用转换检测规律或安全保证。

### [Introducing ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet/)

独核 [R5](../_sources/daily-20261114/REVIEW.md#r5-wallet正文恢复与准入)、[R30](../_sources/daily-20261114/REVIEW.md#r30-三个机构原文必要域及实际去重边界)。来源：Nov13 正式页及 RSS（15:00 GMT→北京时间 23:00），§How a purchase works、§Availability。实际核心是用户核具体订单及付款来源后逐笔授权，网络随后发替代凭据；网站对 agent 来源的辨识是另一层，不获得付款许可。限首期合资格美国用户，限额预授权是未来说明；厂商未披露完整 token 安全合同，不作抗重放或可靠性保证。

**已有覆盖：`PLATFORM-SECURITY`，[Ch72 对应论点](../../../../books/part-06-ai-infrastructure/72-security.md#approval-summary-必须由待执行-effect-反向渲染)。** 书稿已有按实际 effect 审批与回执的分权；首期支付产品不披露 token 的约束和重放语义。

### [Building strong safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations)

独核 [R4](../_sources/daily-20261114/REVIEW.md#r4-多模态准入与机构核心说明)、[R30](../_sources/daily-20261114/REVIEW.md#r30-三个机构原文必要域及实际去重边界)。来源：官方 Published Nov13，§Safety first、Design、Run、Report。按全过程是否合宜判定，配无害请求保效用，盲核 judge 并参照人标分歧；CI、产品与 API 的测试环境不是同分母。定点深入实际运行约束：默认隔离，无必要的外部执行权，真实环境例外须能监测并中止。先前事故及既有处置已经公开，此处只取本窗评价说明，不回收旧事故或复现；不由一份厂商指南推出安全保证。

**已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对应论点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#safety-evaluation-还需要-depth-oriented-repeated-inference)。** 书稿已有全过程失败谓词及深度评价、多项安全／效用分判；本文的具体厂商运行约束不充当新通用保证。

### [Advancing science & engineering with Antigravity’s /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/)

独核 [R4](../_sources/daily-20261114/REVIEW.md#r4-多模态准入与机构核心说明)、[R30](../_sources/daily-20261114/REVIEW.md#r30-三个机构原文必要域及实际去重边界)。来源：Nov13 原博客；仅取角色与依赖调度、冻结验收的工作流段。强耦合改写可以安排串行，独立 critic/auditor 以不重用执行上下文来检验，原测试不因协作改变。[DuoDiscover v1](https://arxiv.org/html/2610.17184v1)已于窗前公开代理排序和定期真实硬件验证；博客新增指标缺同模型/设备/候选预算对照，不归成一项新加速。Science 案例不纳入。

**已有覆盖：`AGENT-MULTI-AGENT`，[Ch82 对应论点](../../../../books/part-07-agent/82-multi-agent.md#并行不是一个旋钮副本并行与结构并行)。** Ch82 已分依赖安全并行、聚合与外部验收；DuoDiscover 早公开，其吞吐差不可混成 Nov13 新机制。

### [fix(agent-core-v2): keep token counting and compaction anchored to usage](https://github.com/MoonshotAI/kimi-code/pull/4883)

独核 [R25](../_sources/daily-20261114/REVIEW.md#r25-六个具名官方片段与-kimi-release-日期准入边界)、[R55](../_sources/daily-20261114/REVIEW.md#r55-两条-kimi-变更仅定点加深)。官方 PR 创建 `2026-11-12T16:49:10Z`→北京时间 Nov13；同机制 [#4907](https://github.com/MoonshotAI/kimi-code/pull/4907) 回移进入 stable，canary/stable 不创建额外家族。历史工具产物内部表示与 provider 实际序列化不同，使计量缓存不更新；对照原始与渲染后工具消息、限定可接受的形态；历史 usage 可用时作为压缩触发和预裁剪的下界，在恢复后的第一步前生效。具名回归分别覆盖可计量的工具消息和存量超窗会话；缺真实 usage 时仍保估算，受 provider 口径约束。作者回归不是本项目复跑。

**仅报告。** 真实差额是 Kimi 两版本的 provider 计量修正；延续现有 Ch75 校验实际 token/cache usage 的原则，不把其估计规则推广到其他措辞或服务商。

### [fix(agent-core-v2): stage opt-in mutable replay for conversation participant](https://github.com/MoonshotAI/kimi-code/pull/4888)

独核 [R29](../_sources/daily-20261114/REVIEW.md#r29-moonshot-两个补齐的真实公开记录)、[R55](../_sources/daily-20261114/REVIEW.md#r55-两条-kimi-变更仅定点加深)。官方 PR 创建 `2026-11-12T18:42:22Z`→北京时间 Nov13，同日合并、进入 v2.6.1。参与者先在隔离草稿中恢复运行态，全部冻结后一次提交，失败不污染读者。仅显式 opt-in 参与者可用，支持撤销者须实现自己的 undo，且该路径不支持 checkpoint；其他保留原不可变回放。作者恢复、late attach、异常和并发回归非本项目复现，局部哈希或耗时不足以认证通用等价。

**已有覆盖：`AGENT-WORKFLOW`，[Ch81 对应论点](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐)。** 现有联合恢复要求任一半失败不得把状态标为 ready，且仅受控域才可回放；这次具体接口保不可变路径。

### [store: never let an append land on a torn ledger tail (#5)](https://github.com/MiniMax-AI/mcode-agent-table/commit/b00862bf5b2e9b3d7ff3f758516e3c1dfd75442a)

独核 [R32](../_sources/daily-20261114/REVIEW.md#r32-资料入口中的官方-github-实际日段)、[R51](../_sources/daily-20261114/REVIEW.md#r51-minimax-局部日志恢复差额写前通过)、[R52](../_sources/daily-20261114/REVIEW.md#r52-ch81-minimax-局部日志恢复实际写后通过)。[官方事件](https://api.github.com/repos/MiniMax-AI/mcode-agent-table/events?per_page=30) `2026-11-13T09:12:28Z`，固定 commit `b00862b` 的 `src/store.ts` 及回归证明具体语义：不完整日志尾按最后有效字节修复；完整记录未应用时不容后继追加，必须先重放；中段损坏显式失败。不是验证底层 fsync、所有并发写入或外部工具 exactly-once；本项目未复跑作者回归。

**整合：`AGENT-WORKFLOW`，[Ch81 对应论点](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay)。** 已落 Ch81，修复与 append 共用记录边界，完整未应用先重放，日志中段损坏失败。

## 5. 缺口与下一步

本窗可继续执行的普通待办为零。外部终态保留项仅用于注明限制；不用于正面证据、Books、来源无遗漏或性能/安全保证。各项的定点重开条件如下：

- **[2611.15291](https://arxiv.org/abs/2611.15291)**：本日 arXiv v1 明指 [TGiJpGVPNA](https://openreview.net/forum?id=TGiJpGVPNA)，论坛 challenge／官方 API 403。需要可读官方同身份版本首次公开日期、与 arXiv 正文同版关系或 Nov13 具名差额；只重开 R40 日期与依赖的准入，不因 arXiv 公告组推全球首公开。
- **[Gemini 4 Hydrogen 的技术报告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)**：官方网页的产品发布字段映射 Nov13，但当前页 Nov16 更新，Safety and Security Report 只标月份；官方 Model Card 是不同材料。需目标日版本化报告、可验证首发记录，或同日官方可读快照及其同版本报告；只重开 R20 的历史正文资格。产品规格与普通 Orchestrator 描述不作为技术候选。
- **[2611.15479](https://arxiv.org/abs/2611.15479)**：可记录“模型适配后保护属性仍须重验”的防御问题，但当前材料不支持可独立采用的安全治理结论。不采用危险能力获得的实现，不评分、不进 Books；只在有独立安全可用的治理或防御评价证据时，重开 R49 的有限采用判断。
- **[Google Publications](https://research.google/pubs/)、[Meta Research](https://ai.meta.com/research/) 与 [MiMo](https://mimo.xiaomi.com/)**：各自缺能确证 Nov13 的官方日级记录。可用带日期的原始目录切片或具名原正文恢复各自片段，不重扫已完成的其他入口。**Hunyuan** 仅在既有平台 Stop 明确解除后重开原受限入口，不换路径、模型或复核者绕行。

另外，`15011`、`15260`、`16246`、`16265`、`16728`、`16748`、`17110` 均只采本窗精确 v1；已知后来修订只保版本线索，不纳入本窗。尤其 16246 v2 的 NavRAG-CE 与第二轮 recovery、16748 v2 的人评协议/指标/Table 1 更新均不能给 v1 佐证。

## 6. 复核

复核者：root（首批准入校准、接续独立复核与日级验收）；nov14_sole（既有分批独立复核）。

结论：通过

[R56 日级复核](../_sources/daily-20261114/REVIEW.md#r56-日级-day-通过待完成态真实读回)实际核 14 个每日来源与 1 个具名按需入口的查询范围、停止位置与缺口；核 117 个窗内家族的日期、去重、证据条件及 Books 处置，保留安全信号和分批复核的代表性排除，不把 887 个宽导航标题冒充逐篇证据。R9 实际复读 Ch39／Ch54，R52 复读 Ch81，R54 复读 Ch56。稿件已删除缺完整比较条件的倍率，保留方向与反侧；精确资格、覆盖和安全限制按 §5 隔离。V3 与限定 `git diff --check` 通过，仅证明可判定的一致性。
