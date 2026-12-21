# Daily Research — 2026-12-19

**规范：** V3
**窗口：** 2026-12-18 ～ 2026-12-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T09:01:07+08:00

## 1. 结论

本窗重要分界是：**选择了什么与实际执行了什么不是一回事；删了哪个来源与哪些断言仍有支持也不是一回事。** 可组合的数值调度为训练与采样定义前向合同，副本级准入回应冷 Prefill 的连锁压力，移动问题位置和首错配对则各自拆掉一种评价捷径。

50 个材料家族完成证据审阅，其中 17 项深入（含 5 项不重评分的修订），33 项标准。5 项已写入 Books，1 项已有覆盖，44 项仅报告。较早同稿与外部目录缺口在 §5 定点记录，不作为无遗漏断言。

## 2. 来源覆盖

公开窗口为北京时间 12-18 自然日；下述相邻时钟来自对应原件，精确时刻适用时才换算，覆盖 UTC 12-17 16:00 至 12-18 16:00（不含右端）。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)读 12-18 至 12-17 邻项；[Codex](https://github.com/openai/codex/releases)确版同一期 alpha/正式版对齐 | 已检查 | 保留四条具名研究/工程文和一条正式版，营销与模板变动不入。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)最近 12-17→12-15，[News](https://www.anthropic.com/news) 12-19→17→16，[Claude Code](https://github.com/anthropics/claude-code/releases)与 npm | 已检查 | .352 已在前窗按包验收；.353 包在后窗。同一发布文不重复计。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)首页上沿 12-04 并核近期 News；[Research RSS](https://research.google/blog/rss/)相邻 12-18T16:53Z 及 12-16T21:50Z，[Publications](https://research.google/pubs/)为年级 | 受阻 | RSS 同日边界内无新增，Helium 和年报恰在下窗。Model Specializer v1 前窗，v2 图表未变、附录温度短语澄清；年级目录不证明本窗覆盖。 |
| SRC-META-AI | [Research](https://research.meta.ai/)顶部 12-18 Glimmer→12-17 Voice→12-16 Video/Image；[FAIR 日期目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)顶部同源 Corpus → 11-12 | 已检查 | 本次读取到可用出版目录；同题官方页与 arXiv 归一。 |
| SRC-QWEN | [研究](https://qwenlm.github.io/)转[新动态 Research](https://qwen.ai/research)，HTML 无可读清单；[Qwen Code](https://github.com/QwenLM/qwen-code/releases)与 CLI/SDK npm、平台模型 12-15 邻近 | 受阻 | 工程版可核；官方日级研究动态目录仍缺。 |
| SRC-DEEPSEEK | [Research／News](https://www.deepseek.com/en/news/)上沿 06-24／09-10，[API](https://api-docs.deepseek.com/zh-cn/updates/) 12-14；[DeepEP](https://github.com/deepseek-ai/DeepEP/releases)/[DeepGEMM](https://github.com/deepseek-ai/DeepGEMM/releases)发行均早于窗 | 已检查 | 限所查切片。 |
| SRC-MOONSHOT | [Kimi Research](https://www.kimi.com/en/blog/)上沿 10-24、[平台](https://platform.kimi.com/blog) 2025-11、组织新库 11-09；[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases) CLI/Desktop 核同 commit 及时钟 | 已检查 | 同源 12-18 只视觉抖动、窄窗交互及测试修改，无新运行态合同。 |
| SRC-TENCENT-HUNYUAN | [既有暂停](../_sources/daily-20261204/DISCOVERY.md)，未访问 | 受阻 | 仅用户解除暂停后定点重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research/) 11-22→08-26→08-14；[发布说明](https://docs.z.ai/release-notes/new-released)上沿 08-26，官方 ZCode 11-23 | 已检查 | 具名已过窗。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)按最新首页 11-14→11-08 样本；[研究](https://seed.bytedance.com/en/research) 12-14→11-30；官方新项目至 11-06，VeOmni 12-09 | 已检查 | 不扫低相关全组织历史。 |
| SRC-BAIDU-ERNIE | [研究](https://ernie.baidu.com/zh/research/) 11-11→11-09→11-05，[技术博客](https://ernie.baidu.com/blog/zh/)、[发行](https://github.com/PaddlePaddle/ERNIE/releases)最近正式 2025-06-30 | 已检查 | 具名已过窗。 |
| SRC-XIAOMI-MIMO | [官方 Paper/Blog](https://mimo.xiaomi.com/)论文首页 06-29→03-13，博客首项正文为 09-27；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)发行至 11-27 | 受阻 | 可见 commit 只是未确版统计；其余博客无日级列表或 More 停点。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)非置顶至 12-16；[Code 技术页](https://code.minimax.io/docs/techblog)上沿 11-05；[OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore/releases)确版至两窗边界 | 已检查 | 同族最新 0.21.1 落窗，0.22 不落；单域 Finance 条目不覆盖评估机制。 |
| SRC-ARXIV | [原榜与 RSS 日期、各段范围和主题](../_sources/daily-20261219/ARXIV.md)；12 类 New/Cross/Replacement 停点已核 | 已检查 | 不把宽榜当全量审阅。需精确早稿的个案见 §5。 |
| SRC-OPENREVIEW | 按需：只核 [FastRebase](https://openreview.net/forum?id=5XFt2nxGRB)、[STeP](https://openreview.net/forum?id=5ujmDrit5K)、[DARC](https://openreview.net/forum?id=7lPelnWkM5)、[STAC-R](https://openreview.net/forum?id=vM3HWhzSRT)等具名稿 | 受阻 | 具名早稿与日期差额见 §5；公开论坛受访问限制。 |
| 表外：[NeurIPS](https://neurips.cc/media/neurips-2026/Slides/155402.pdf) | 按需：只核同题 STeP 的较早官方 slides 与会程序列 | 已检查 | 不由 slides 推定全文首次公开。 |
| 表外：[NLPCC](https://tcci.ccf.org.cn/conference/2026/) | 按需：定点查 28076 所列会议的论文和出版线索 | 受阻 | 未恢复与 v1 同核心的正式早稿及公开时间。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Staying in the loop](https://openai.com/index/human-oversight-of-ai-research/) | 2026-12-18 | 披露、理解与异议是三种监督状态；2+2+2=6 | 标准完成 | 仅报告：Ch81，单组织观察不足以选出审批方案 |
| [Introducing GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 2026-12-18 | 双工视频前端管理 turn，后端工具另有提交权；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 双工作为连续流](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#streaming-multimodal-identity-不止是-token-type) |
| [How we built Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui/) | 2026-12-18 | 流式编译保留组件 identity 和实际用户输入；2+2+2=6 | 标准完成 | 仅报告：Ch84 既有 UI 归属，新增确版说明不扩写通用结论 |
| [Faster inference with Etched](https://openai.com/index/faster-inference-with-etched/) | 2026-12-18 | 局部 kernel 验证与可比端到端不合并；2+2+1=5 | 标准完成 | 仅报告：Ch49，受限硬件探索及证据边界 |
| [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5) | 2026-12-18 | 分开权重制品、运行时内存和比较档位；2+2+2=6 | 标准完成 | 仅报告：Ch49，模型／量化制品和发布版本限定 |
| [Codex rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0) | 2026-12-18 | 新权限重请求要通过新审批；2+2+2=6 | 深入完成 | 仅报告：Ch78／84，安全授权变更定点复核 |
| [Qwen Code v0.30.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.6) | 2026-12-18 | 拒绝回执不等真实执行，导入配置不自授信；2+2+2=6 | 深入完成 | 仅报告：Ch78／84，限制确版授权及拒绝回执 |
| [OpenAgentCore v0.18.0–v0.21.1](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.21.1) | 2026-12-18 | 区分运行能力、输入接收与已提交状态；2+3+2=7 | 深入完成 | 仅报告：Ch81／84，收口采用界面与版本事实 |
| [IsoExec: Eliminating Training-Inference Mismatch in LLM Reinforcement Learning Systems](https://arxiv.org/html/2612.27534v1) | 2026-12-18 | 在训练与生成之间共享可验证的 region 数值调度，而非强制共享整个 runtime；3+3+2=8 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 数值执行身份](../../../../books/part-04-training-system/31-rlhf.md#traininginference-mismatch-也可能来自-numerical-execution-identity) |
| [Predictable Output Harmonics When Key Quantization Breaks RoPE Shift Invariance](https://arxiv.org/html/2612.27635v1) | 2026-12-18 | 全局位置平移不变性会被量化坐标破坏；位置稳定不等质量保真；2+2+2=6 | 标准完成 | 仅报告：Ch45，量化坐标诊断的受限对照 |
| [Phase-MoE: A Co-Design to Bound the Expert Explosion in Block Diffusion Language Models](https://arxiv.org/html/2612.27657v1) | 2026-12-18 | 扩散 phase 限制专家并集而非单 token top-k，需联合调度；3+2+2=7 | 深入完成 | 仅报告：Ch21／56，联合训练和调度的特定扩散分支 |
| [NuXS: Efficient Execution of Adaptive-Compute MoEs](https://arxiv.org/html/2612.27681v1) | 2026-12-18 | 逻辑空路由的图容量可不等于物理执行量和通信量；2+2+2=6 | 标准完成 | 仅报告：Ch21，现有逻辑路由和物理执行分账下的实现对照 |
| [What Does Layer Pruning Remove? Answer Format and Knowledge in Depth-Pruned Language Models](https://arxiv.org/html/2612.27951v1) | 2026-12-18 | 剪层后的答案格式失效不等知识丢失，需区分读出；2+2+2=6 | 标准完成 | 仅报告：Ch66，剪枝格式反例未证明探针是因果中介 |
| [Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs](https://arxiv.org/html/2612.27979v1) | 2026-12-18 | 逐 token 在压缩子空间内先读后截，固定 basis 会漂移；2+2+2=6 | 标准完成 | 仅报告：Ch45，逐步更新的压缩分支仍需独立误差和部署预算 |
| [Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents](https://arxiv.org/html/2612.28038v1) | 2026-12-18 | 把需移除的语义判定与何时花 cache 重算费分开；3+2+2=7 | 深入完成 | 仅报告：Ch75 待验证成本模型的策略分支，不写生产最优 |
| [SAKI-RL: Kernel-Independent Sampling-Time Alignment for Aggressive Reinforcement Learning Rollouts](https://arxiv.org/html/2612.28051v1) | 2026-12-18 | target verifier 决定已提交分布后，proposer 是成本变量；3+2+2=7 | 深入完成 | 仅报告：Ch31，解耦 proposal 和训练采样合同的实验分支 |
| [Judging Without Gold: Gold-Free Estimation of LLM-Judge Accuracy and Its Failure Modes](https://arxiv.org/html/2612.28080v1) | 2026-12-18 | 相关 judge 会破坏无金标混淆估计的条件；2+2+2=6 | 标准完成 | 仅报告：Ch66，相关 judge 下的估计失效例 |
| [Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems](https://arxiv.org/html/2612.28144v1) | 2026-12-18 | 撤回需要断言级支持而非只留写入者；3+3+2=8 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77 provenance 与 repair](../../../../books/part-07-agent/77-memory.md#provenance-必须进入-readaction-与-repair-路径) |
| [SelfLoop-RL: Separating Accuracy Gains from Token Savings in Looped Language Models](https://arxiv.org/html/2612.28220v1) | 2026-12-18 | 分组与判分共用 baseline 能混杂预算评估；2+2+2=6 | 标准完成 | 仅报告：Ch66，单一训练配置的预算与分桶对照 |
| [Composable and Exact Context Parallelism for Million-Token LLM Training](https://arxiv.org/html/2612.28227v1) | 2026-12-18 | 异构模块的 CP 以依赖合同而非统一序列切片组合；2+3+2=7 | 深入完成 | 仅报告：Ch36，多模块边界对照，不立通用 CP 方案 |
| [Control-Aware Tokenization for Video World Models of Physical Interaction](https://arxiv.org/html/2612.28335v1) | 2026-12-18 | 静态重建质量不能作为行动条件下未来的充分代理；2+2+2=6 | 标准完成 | 仅报告：Ch25，tokenizer 适配的受限可控预测反证 |
| [When Predicting the Environment Hurts Control: Loss Normalization and Target Alignment in Multi-Turn LLM Agents](https://arxiv.org/html/2612.28456v1) | 2026-12-18 | 观测预测可因 token 权重或目标错配伤害动作控制；2+2+2=6 | 标准完成 | 仅报告：Ch29，多轮 SFT 的局部反证 |
| [On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score](https://arxiv.org/html/2612.28503v1) | 2026-12-18 | 同题同证据追加题后文本会暴露 sparse prefill 选块捷径；3+2+2=7 | 深入完成 | 整合：`INFER-PREFILL` [Ch43 Sparse Prefill](../../../../books/part-05-inference-system/43-prefill.md#sparse-prefill少算-attention-之前先要付出-selection-cost) |
| [How Hybrid Language Models Use Attention and Recurrent State for In-Context Memory](https://arxiv.org/html/2612.28608v1) | 2026-12-18 | KV、递归和卷积状态应独立做因果干预；2+2+2=6 | 标准完成 | 仅报告：Ch22，具体 cache 干预不证明固定层分工 |
| [What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems](https://arxiv.org/html/2612.28759v1) | 2026-12-18 | 同工作流同计算量才识别额外 Agent 的边际收益；2+2+2=6 | 标准完成 | 仅报告：Ch82，已有按预算比较分工的判断，不给全局单路默认 |
| [Beyond Static Fidelity: Append-Observational Distortion for KV Cache Compression](https://arxiv.org/html/2612.27765v1) | 2026-12-18 | 匹配当前注意力输出会掩盖分母漂移，新 token 加入将改变新旧信息比例；2+2+2=6 | 标准完成 | 仅报告：Ch45，作为两模型的紧预算质量对照 |
| [When One Sequence Stops: Stopping Semantics and Batched Expert Computation in Diffusion Language Model Serving](https://arxiv.org/html/2612.29041v1) | 2026-12-18 | 已完成邻居是否冻结能改变其他请求的结果，需验调度语义；3+2+2=7 | 深入完成 | 仅报告：Ch46，批次语义的额外受限诊断，非普遍不变量 |
| [Prefix-Cache Thrashing: Stability Limits and Admission Control in LLM Agent Serving](https://arxiv.org/html/2612.29390v1) | 2026-12-18 | 此前单机受限观察扩到带假设的冷容量边界和副本级失稳；重要修订；不重复评分 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 SLO-aware Admission](../../../../books/part-05-inference-system/56-inference-scheduling.md#slo-aware-admission) |
| [EtherWM: Large Video Models for Minute-Long Robot World Modeling](https://arxiv.org/html/2612.26939v2) | 2026-12-18 | 补上同动作长时评估对照而非新机制；重要修订；不重复评分 | 深入完成 | 仅报告：Ch25，扩展基准不是新机制或实机回路验证 |
| [CP-KV Sharding: Breaking the KV Capacity Wall in Context Parallelism for Long-Context LLM Serving](https://arxiv.org/html/2612.26616v2) | 2026-12-18 | 澄清实际 baseline，不把旧 Layer-split 比较当 KVShard；重要修订；不重复评分 | 深入完成 | 仅报告：Ch45，同日更新的是基线解释 |
| [Curse of Corpus: Do Models Reason Beyond Counting and Composition?](https://arxiv.org/html/2612.29403v1) | 2026-12-18 | 首错风险集配对消除来源、位置和总步数捷径；3+2+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Anchor 与目标人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#anchor-先固定比较坐标再验证目标人口上的效度) |
| [Predicting Quantization Price for Selecting PTQ Configurations Before Deployment](https://arxiv.org/html/2609.28270v2) | 2026-12-18 | 校准曲率预测的关键假设现在有小型验证和限制；重要修订；不重复评分 | 深入完成 | 仅报告：Ch49，量化指标的新增有限假设核验 |
| [RouteSizer: Sizing Wide Expert Parallelism from Routing Statistics in Mixture-of-Experts Inference](https://arxiv.org/html/2612.28236v1) | 2026-12-18 | 区分 rank 峰值与专家触及率，前者决定并行尺寸；2+2+2=6 | 标准完成 | 仅报告：Ch21／56，离线 sizing 而非新路由合同 |
| [StallRelay: Separating Stall Detection from Recovery in Distributed Training](https://arxiv.org/html/2612.27823v1) | 2026-12-18 | 监测不全时保持 Unknown 与应用侧恢复授权分离；2+2+2=6 | 标准完成 | 仅报告：Ch36，分离监测采样与具权恢复的实现 |
| [ToolKV: Turning Tool Waits into Scheduling Opportunities for Programmatic Tool-Calling Agents](https://arxiv.org/html/2612.27994v1) | 2026-12-18 | 工具等待可释放计算和 KV，接回需与已知 suffix 边界配对；2+2+2=6 | 标准完成 | 仅报告：Ch56，已有工具停顿驻留/卸载分责，本次细化后缀前向 |
| [A Compiler for Position-independent KV Cache Reuse](https://arxiv.org/html/2612.28635v1) | 2026-12-18 | 缓存编译以有序依赖和理想语义证明绑定 identity；2+2+2=6 | 标准完成 | 仅报告：Ch45，理想语义模型的编译对照 |
| [Weir: Elastic Serving of Test-Time Search under Quality-Aware SLOs](https://arxiv.org/html/2612.28028v1) | 2026-12-18 | 负载下的预算缩减仍须检查对完整策略的保真；2+2+2=6 | 标准完成 | 仅报告：Ch56，服务搜索的近似保真代理 |
| [What Tokens per Second Hides: Load, Energy, and Goodput in LLM Serving on a Consumer GPU](https://arxiv.org/html/2612.28002v1) | 2026-12-18 | 高 TPS、低 GPU 能耗与 SLO 分母可给相反排序；2+2+2=6 | 标准完成 | 仅报告：Ch70，已有吞吐、达标量和能耗分母分账 |
| [BLoCS-GDN: Block-Level Streaming and Cooperative Scheduling for Efficient Gated DeltaNet](https://arxiv.org/html/2612.27978v1) | 2026-12-18 | 跨块隐状态生产次序决定可重叠的硬件调度；2+2+2=6 | 标准完成 | 仅报告：Ch49，边缘硬件映射可行性 |
| [Harvest Early, Cool Late: Thermal-Aware LLM Co-Serving for Tool-Calling Agents on Fanless Devices](https://arxiv.org/html/2612.28004v1) | 2026-12-18 | 热余量有时序，过晚回填会损伤即将到达的请求；2+2+2=6 | 标准完成 | 仅报告：Ch56，已有热容量模型，本次为无风扇反例 |
| [PostSim: An Operator-Level Simulation Framework for Reinforcement Learning Post-Training](https://arxiv.org/html/2612.27830v1) | 2026-12-18 | RL 系统模拟需要跨角色张量生存状态而非孤立吞吐；2+2+2=6 | 标准完成 | 仅报告：Ch31／36，算子 trace 模型有限标定 |
| [CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels](https://arxiv.org/html/2612.29125v1) | 2026-12-18 | 核证明未涵盖设备栈，编译执行必须独立验收；2+2+2=6 | 标准完成 | 仅报告：Ch49 的验证边界反例 |
| [TwinCore: Native-Exact Heterogeneous CPU-GPU Serving for Memory-Constrained MoE Models](https://arxiv.org/html/2612.28716v1) | 2026-12-18 | 异构 offload 保持 native 舍入图才可能逐位相同；2+2+2=6 | 标准完成 | 仅报告：Ch49，约束 offload 形状的实证 |
| [Beyond Stage Isolation: Cross-Stage Encoder Reuse and I/O--Compute Orchestration for Open-Loop VLA RL Post-Training](https://arxiv.org/html/2612.28239v1) | 2026-12-18 | encoder 复用按权重版本和梯度贡献身份验证；2+2+2=6 | 标准完成 | 仅报告：Ch33，限定训练阶段复用的工程样本 |
| [Heterogeneous Cognitive Processing: A Systems Perspective on Agentic Workloads](https://arxiv.org/html/2612.27293v1) | 2026-12-18 | 局部模型提速可能改变完整轨迹、使终态反退；2+2+2=6 | 标准完成 | 仅报告：Ch81，工具选择局部加速不保证整体效果的实证 |
| [Chigusa: Efficient Multiprogramming for Local Generative AI Applications with Cooperative Runtimes](https://arxiv.org/html/2612.27712v1) | 2026-12-18 | 可迁移内存段与安全执行边界须由提交 runtime 登记；2+2+2=6 | 标准完成 | 仅报告：Ch56，单机异构应用的资源侧对照 |
| [Cov-EPLB: Covariance-Aware Expert Parallel Load Balancing](https://arxiv.org/html/2612.28972v1) | 2026-12-18 | 专家同现会改变 rank 负载，而非只取各专家均值；2+2+2=6 | 标准完成 | 仅报告：Ch21，Cov-EPLB 作为部署特定反侧 |
| [EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement](https://arxiv.org/html/2612.27311v1) | 2026-12-18 | 换阶段验证调优提升，保存配置与对照输入；2+2+2=6 | 标准完成 | 仅报告：Ch56，性能调优实验签名的有限教学例 |
| [SieveTok: Stateless, Exact GPU Tokenization for Batch and Online Workloads](https://arxiv.org/html/2612.28884v1) | 2026-12-18 | 精确 GPU BPE 要核保 seam 与实际贪心 merge；2+2+2=6 | 标准完成 | 仅报告：Ch11，BPE byte-level 精确性分支 |
| [Teal: Verifiable Kernel Compilation through Instruction-Centric Lifting](https://arxiv.org/html/2611.41077v2) | 2026-12-18 | 补 completion 次序和 causal 证明域，不把计数合法当结果已可消费；重要修订；不重复评分 | 深入完成 | 仅报告：Ch49，同一 Teal 家族的同步合同扩展 |

## 4. 证据与知识整合

### [Staying in the loop](https://openai.com/index/human-oversight-of-ai-research/)

[官方 RSS](https://openai.com/news/rss.xml) 12-18 11:30Z。观察内部长任务及研究者事后问答，指出工作留有痕迹、界面主动披露及独立监督者理解并非一件事；少有异议不能判理解。排除极高并发的 co-work 会话、选择可作答问题与单机构都限制外推，不是人类 gate 的因果评估。

### [Introducing GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/)

[官方 RSS](https://openai.com/news/rss.xml) 12-18 08:00Z；[API](https://developers.openai.com/api/docs/models/gpt-live-1.2)区分连续媒体、何时开口和委派，WebRTC 视频和 eagerness 是确版接口。[系统卡](https://deploymentsafety.openai.com/gpt-live-1-2)的前端与委派两种测试不拼接成服务安全保证，后续论坛是转发。

### [How we built Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui/)

RSS 12-18 08:00Z。服务端把不完整的模型片段编成受限组件描述，客户端在 patch 后保持组件 identity 与用户输入，再交原生 renderer；模型生成代码在隔离的 JS runtime 用受限 action API 执行，不直接取得宿主页面权限。方法不授外部效果批准，单客户端成本无跨环境匹配对照。

### [Faster inference with Etched](https://openai.com/index/faster-inference-with-etched/)

RSS 12-18 00:00Z。新架构的 Gated MLA kernel 以厂商文档、窄数学检查和机上反馈闭环分别验证，再另看整模型配置；近 roofline 和整体模型计时不是同一比较，输入精度、资源与搜索控制未披露，不提供净提速比例。

### [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5)

原页 JSON-LD 12-18 00:00Z。[模型卡](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)同 BF16 源区分 INT4 / NVFP4、蒸馏与 drafter。只核这组公开制品；同期 RC4 样例仍为 1.0，权重占用不等全部 runtime，不能把推理档位不同的得分归给量化或取样。

### [Codex rust-v0.179.0](https://github.com/openai/codex/releases/tag/rust-v0.179.0)

[确版 API](https://api.github.com/repos/openai/codex/releases/tags/rust-v0.179.0) 12-17 22:51:58Z。发布说明把不同权限重请求的审批和仍为只读的路径区分，另有 reconnect 的状态修正；只确认公开版本行为，未复现、未审相邻无关 PR，不等已全面验证可信授权或所有重连。

### [Qwen Code v0.30.6](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.6)

GitHub 12-17 17:30:16Z，npm 17:53:24Z，SDK v0.1.57 捆绑同一 CLI。发布说明将被拒＝未运行、配置导入≠信任授权、重合路径拓扑拒绝分别处理；只定点核批准合同，不复现漏洞或延伸安全保证。

### [OpenAgentCore v0.18.0–v0.21.1](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.21.1)

[发行 API](https://api.github.com/repos/MiniMax-AI/OpenAgentCore/releases?per_page=20)首末确版为 12-17 17:44:03Z 与 12-18 15:58:34Z，同族；v0.22.0 后窗。v0.18 缺秘密代理则拒绝、撤销限后续请求；v0.19 引擎能力与 sandbox 分责，v0.20.1 未消费输入启新轮，v0.21.1 保留原消息和已富化输入。不能从 release 代证故障状态或 exactly-once。

### [IsoExec: Eliminating Training-Inference Mismatch in LLM Reinforcement Learning Systems](https://arxiv.org/html/2612.27534v1)

§3、§4.1–4.2、§5.4：region 声明精度和算术，合法 schedule 固定归约切块与合并顺序，指定 launch 的 PTX 对照检测表达式和同步；未建模不通过，不证明所有 kernel。H100/B200 受测路径按同组已生成 token 比 logprob；不同设备性能、梯度或稳定收敛没有同一合同。训练和逐 token 解码共享 chunk 语义要保留中间行，也可能影响 Prefill。

### [Predictable Output Harmonics When Key Quantization Breaks RoPE Shift Invariance](https://arxiv.org/html/2612.27635v1)

§3、§5、§8：同文本改全局位置，通过量化坐标系的对称性约束误差谐波。预 RoPE 或块内相对旋转存储可消去输入对全局 origin 的依赖，但只在模型其他操作也平移相容的精确算术下成立。BF16 自身可能有漂移，原始曲线仍审计，稳定不等保真、质量或净速。

### [Phase-MoE: A Co-Design to Bound the Expert Explosion in Block Diffusion Language Models](https://arxiv.org/html/2612.27657v1)

§3–5、附录 E.4：块内多 token 的 expert 并集才是权重工作集。训练按剩余 mask 数约束 expert pool，prefill 保持不限制；线上按邻近 phase 拼 batch。对照分别使用普通 checkpoint 和同 checkpoint FCFS，不能混称调度净效；相同 phase 跨任务仍会选择不同 expert，限制 pool 还需单独回归质量，非一般 AR 观察。

### [NuXS: Efficient Execution of Adaptive-Compute MoEs](https://arxiv.org/html/2612.27681v1)

§3.1–3.3 与 serving 层形状对照：null slot 保持固定 graph 容量，但用设备上的真实路由计数控制 packing、kernel 和 EP 通信；若外部消费者会读所有行，需要正确清零。额外 null router 行需校准与续训，目标 null 率不等下游质量；多形状的层级计时不算同质量全请求或跨部署保证。

### [What Does Layer Pruning Remove? Answer Format and Knowledge in Depth-Pruned Language Models](https://arxiv.org/html/2612.27951v1)

§III–IV、图2、表III：三组 base LM 固定 block 移除，字母与文本格式使用附加 prompt/few-shot 控制，部分深度字母近随机但选项仍可被读出，短格式微调局部恢复。早段两者都退步，cloze 有长度与先验偏差，未直接验证裁后使用同组 heads。

### [Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs](https://arxiv.org/html/2612.27979v1)

§3–5、§7：scalar decay 不改变旧子空间、rank-one 更新最多增一个方向，先用 r+1 读当前输出再截至 r。精确是相对于已近似的上一状态而非相对于 dense 全轨迹，低秩会丢掉之后才用到的历史；快 kernel 与模型质量是不同测量，未同时验证量化组合。

### [Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents](https://arxiv.org/html/2612.28038v1)

§2–4、§6–7：先标明可移除内容，延后物理编辑，比较每次重读的成本和改动后存活后缀的重算，非固定轮数。竞争界依赖 full sweep 及周期内价格变化，不代证现实缓存常驻/收费；大量结果是旧轨迹回放，两模型短期 live 与实际服务不等。语义过期或访问撤销不能为省缓存延迟生效。

### [SAKI-RL: Kernel-Independent Sampling-Time Alignment for Aggressive Reinforcement Learning Rollouts](https://arxiv.org/html/2612.28051v1)

§3–5：提交 prefix 下 verifier 匹配目标训练分布时，弱 proposer 影响验收成本，不改变提交 token 对应的分布；不满足目标身份或只按打分重加权都不能继承。小模型轨迹 pass 率与 token proposal 能力非同一指标，三 seed 短更新只证本实现，不能代替其他训练预算或持续收敛。

### [Judging Without Gold: Gold-Free Estimation of LLM-Judge Accuracy and Its Failure Modes](https://arxiv.org/html/2612.28080v1)

§3–7：用二元判决的条件独立模型估混淆和基率，在一份有构造 gold 的轨迹集合对照；复制或高度相关 judge 使混淆估计过乐观并移基率。协议先核一致性，再保独立少量真值；无标签的加权一致意见不解决共同盲区，估计偏差方向不作普遍界。

### [Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems](https://arxiv.org/html/2612.28144v1)

§3.4、§§4.2–4.3、§5：区分原录入者与断言充分支持集（可能有替代或联合）。Graphiti 和 Mem0 受测到不同错误，Cognee 未在观测检索路径发现不等无残留；Mem0 人工给定支持能修复一部分误删，但混合记录仍可能残留。Ch77 采用断言粒度、隔离并从存留原件重建，非实库彻底删除或权限自证。

### [SelfLoop-RL: Separating Accuracy Gains from Token Savings in Looped Language Models](https://arxiv.org/html/2612.28220v1)

实验的 independent baseline anchor 从另一批采样判定预算耗尽，再比较新旧准确率，避免用同一次 baseline 样本决定桶和表现。更短预算的增益与 token 节省可来自不同样本，宽预算反见质量回退；训练配方多为单次，问题与预算不可外推。

### [Composable and Exact Context Parallelism for Million-Token LLM Training](https://arxiv.org/html/2612.28227v1)

模块先声明整序列依赖：视觉按图、词表按 row、跨界 n-gram halo 必须回填，稀疏检索的绝对位置/选择与 chunk 状态分别保真。模块内数值合同不替组合中的 mask、位置、边界与 collective。作者不同模型使用不同映射和配置，不由百万长度／单项结果导出任意模型都等价或更快。

### [Control-Aware Tokenization for Video World Models of Physical Interaction](https://arxiv.org/html/2612.28335v1)

§3–6：适配增加行动条件的 latent 预测与正则，再冻结 encoder 复训 decoder。比较固定的预测器、数据、预算及 whitening，先有 reconstruction-only 对照；可控位移任务收益与被动系统不同，静态重建也可能更差。OOD 失去大部分增益，不能当闭环或物理可控保证。

### [When Predicting the Environment Hurts Control: Loss Normalization and Target Alignment in Multi-Turn LLM Agents](https://arxiv.org/html/2612.28456v1)

分析与封存样本验证拆开 pooled token normalization（长 observation 会放大共享优化状态上的权重）和目标是否对应真实执行 action。部分预注册对照成立、其余不显著；模拟环境和 SQL 不能证明所有辅助监督都会干扰，也不借科学任务扩展项目范围。

### [On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score](https://arxiv.org/html/2612.28503v1)

§I-D、§II–V、附录 A：以固定问题和证据、追加同类文本比较 dense/sparse，暴露末行选块与 benchmark 共同偏向末尾；有时 dense 也下降。PLACE 去除显式位置先验但要付选择时间，有 Qwen 任务仍掉分；只采用等密度/等 TTFT 分开、应测真实题后输入的验收差额。

### [How Hybrid Language Models Use Attention and Recurrent State for In-Context Memory](https://arxiv.org/html/2612.28608v1)

把 softmax KV、递归矩阵和 short conv buffer 分别 patch，受控 1.3B 的稠密对照与开源 3:1 hybrid 不混算。答案可探测但作用可因可用 attention 路径弱化；零状态和 norm-matched 随机噪声不是中性置换。每配置一训练，对任务和层放置有限，不声称所有 recurrent 只记风格。

### [What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems](https://arxiv.org/html/2612.28759v1)

把同工作流移到同一上下文，在匹配测试计算下重比，最新受测模型的多 Agent 优势多消失，旧模型仍可因新上下文突破停滞。调优搜索空间、backbone、任务与 API 成本共限定归因，不推出所有协作都不值。

### [Beyond Static Fidelity: Append-Observational Distortion for KV Cache Compression](https://arxiv.org/html/2612.27765v1)

§II 图1、§VII 图3：当前归一化输出相近，不证明旧 cache 的 softmax 分区质量也接近；新记录写入后，新旧质量比例可以不同。采用继续长度分开的加权误差目标，Qwen2.5-7B／Llama-3.1-8B 在分开的校准尾部和验证后缀比较相同字节预算。只支持 teacher-forced 局部输出，不证明有限 RoPE 状态能统一达到误差最优、下游任务或线上吞吐净升。

### [When One Sequence Stops: Stopping Semantics and Batched Expert Computation in Diffusion Language Model Serving](https://arxiv.org/html/2612.29041v1)

同批中冻结已完成行会改变另行的专家矩阵排布；固定被测 expert matmul 行数使该差异消失。另有 AR/HTTP 同邻居变化及固定批次回放是不同实验，后者与 solo 可不同。Nemotron 应核 EOS 前实际字串/mask，停止指标与 exact match 分母分开；确定性开销不保证可接受。

### [Prefix-Cache Thrashing: Stability Limits and Admission Control in LLM Agent Serving](https://arxiv.org/html/2612.29390v1)

作者明示 supersedes [2611.08902](https://arxiv.org/abs/2611.08902v1)，原单机塌陷/恢复证据不重计。本次只采 §§3.3–5/7 的 FCFS/LRU 在明确假设下的冷容量边界、新恢复点和四副本对照。急转移时冷 misses 可把队列压力传给其他副本；同型 A100/SGLang 无共享 prefix 的受测分流不能代证生产，按副本限制与对用户等待核账合用。

### [EtherWM: Large Video Models for Minute-Long Robot World Modeling](https://arxiv.org/html/2612.26939v2)

相较前一确版，v2 §4.3、§4.6.2／图8新增同 AgiBot G2 的 WorldOracle-Long 单视角同动作、初始观测对照，把首段与更长完整 episode 分开。两套测量不证明用长时预测闭环控制的普遍收益，不把旧稿机制记成新。

### [CP-KV Sharding: Breaking the KV Capacity Wall in Context Parallelism for Long-Context LLM Serving](https://arxiv.org/html/2612.26616v2)

v2 §1、§2及实验节将快路径比较限定在旧 upstream Layer-split；补提另一 SGLang KVShard 已能组合 DSA/MTP、PD 与 Host HiCache，并没有计入同组实验。保留旧确版在旧被测路径的结论，不签对新 upstream 的胜负。

### [Curse of Corpus: Do Models Reason Beyond Counting and Composition?](https://arxiv.org/html/2612.29403v1)

Meta FAIR 日期索引与 arXiv v1 同源。§3.2–3.4、§5.4–5.7、附录 H/I：吸收标签让位置猜测占便宜，跨语料配对另把来源分布带入；首错风险集内按同语料/步号/标注总步数配对消除只读这三项的捷径。分层可能缺对，按语料敏感性、重排和终答仍分开，不归因模型内部推理。

### [Predicting Quantization Price for Selecting PTQ Configurations Before Deployment](https://arxiv.org/html/2609.28270v2)

v2 附录 C.1 图2增加少层量化近似可加、扰动幅度的二次性、曲率和 scalarization 的对照；对比[前一版本](https://arxiv.org/html/2609.28270v1)只有形式假设。两小模型一批截断校准样本及跨条件相关性不证明任意 INT2 或逐层损失精准；保留真实目标质量回归。

### [RouteSizer: Sizing Wide Expert Parallelism from Routing Statistics in Mixture-of-Experts Inference](https://arxiv.org/html/2612.28236v1)

§II–IV、VI：最繁忙 rank 的期望峰值和被访问专家数由不同统计量决定。同语料拆分的一致性不能推出跨语料校准，只有小部分跨语料配对落预定范围；没有跨节点端到端容量保证。

### [StallRelay: Separating Stall Detection from Recovery in Distributed Training](https://arxiv.org/html/2612.27823v1)

§3.2–3.5、§4：结合阶段进度、设备和 collective，采不到则 Unknown；恢复由应用检验 run/instance 再启动。训练 stall 与重启各在给定加速器和注入子集验证，不能用信号就诊断通用根因。

### [ToolKV: Turning Tool Waits into Scheduling Opportunities for Programmatic Tool-Calling Agents](https://arxiv.org/html/2612.27994v1)

§4–6、§8：未完成工具前沿与已知 suffix 决定何时卸载和接回，逐层 copy 能与 suffix prefill 重叠但也竞争。Qwen3-32B/H200 离线与端到端 JCT 的结论不同，不能把单段模型时间归给全部 Agent 工作。

### [A Compiler for Position-independent KV Cache Reuse](https://arxiv.org/html/2612.28635v1)

§2–3、§8、M.1：标识绑定 content 和有序作用域；编译比较活跃跨度和符号峰值。程序变换的等价成立于理想 SpanLM 假设，普通 causal attention 不继承位置独立，两卡对照省了运行时却有单独的编译成本。

### [Weir: Elastic Serving of Test-Time Search under Quality-Aware SLOs](https://arxiv.org/html/2612.28028v1)

§3–5：过载削搜索工作以完整未裁程序为参照，比较答分布重合而不冒充真实正确率；阈值依赖可近似的边际质量与同类成本。少量程序、policy/评委和重实现基线不能证明普遍质量 SLO。

### [What Tokens per Second Hides: Load, Energy, and Goodput in LLM Serving on a Consumer GPU](https://arxiv.org/html/2612.28002v1)

§III–VI、IX：单 RTX4090、固定长度/量化配置关 prefix cache 扫负载，j/token 可在高吞吐处更低而有效 SLO 产出为零；GPU 能量按达标输出重算会换选型。能耗范围不含整机，不证 CV/跨服务器配置。

### [BLoCS-GDN: Block-Level Streaming and Cooperative Scheduling for Efficient Gated DeltaNet](https://arxiv.org/html/2612.27978v1)

§III–IV：可用的小块先交给后续更新，owner/helper 只在真实数据依赖允许时重叠；共享头部状态不代表零等待。RTL 与周期模拟、实测其他边缘设备不是同类硅片对照，数值误差非零。

### [Harvest Early, Cool Late: Thermal-Aware LLM Co-Serving for Tool-Calling Agents on Fanless Devices](https://arxiv.org/html/2612.28004v1)

§II–IV：空闲槽可返给后台，但热残留会推迟 RPC 后的下次前台 prefill；预测工具返回并保留靠近前台的降温窗。单台 M4 仿真请求节奏不能推广数据中心或硬截止。

### [PostSim: An Operator-Level Simulation Framework for Reinforcement Learning Post-Training](https://arxiv.org/html/2612.27830v1)

§III-C、§IV–V：模拟 rollout、训练和权重同步需共享跨角色生命周期，不能独立相加；测量算子 DAG 按实测配置校验。峰值未覆盖 allocator/库开销，235B／512 GPU 的搜索是模拟，不冒充已经部署。

### [CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels](https://arxiv.org/html/2612.29125v1)

§III-B2、§IV-C/F 表III：形式证明与真实编译执行是两个资格，有一个证过的核因 proof model 不包含硬件栈上限而运行失败。只支持选定任务及预算的正确性边界，不作任意 CUDA、性能或安全保证。

### [TwinCore: Native-Exact Heterogeneous CPU-GPU Serving for Memory-Constrained MoE Models](https://arxiv.org/html/2612.28716v1)

§3.3、§5.2、§7–8：相同实数表达式并不保相同舍入；CPU 按 native reduction groups 实现，不能精确匹配的形状回 GPU。受测 greedy path 与参考匹配，不能替任意轨迹和后端签逐位保证，质量与资源需各验。

### [Beyond Stage Isolation: Cross-Stage Encoder Reuse and I/O--Compute Orchestration for Open-Loop VLA RL Post-Training](https://arxiv.org/html/2612.28239v1)

§4.1–4.4、§6.4–6.6：共享 encoder 输出要绑定输入与要求的 encoder 版本，梯度仍按贡献 ID 和原 loss 权重合并；异频更新和同频训练不数学等价。短形状反侧、开环训练与单个变体 reward 轨迹限制外推。

### [Heterogeneous Cognitive Processing: A Systems Perspective on Agentic Workloads](https://arxiv.org/html/2612.27293v1)

§4–5：固定受测动作选择任务时低成本 specialist 较快；换进完整 workflow 后动作调用笔数与轨迹改变，存在任务完成和墙钟的反侧。MIG 单项读数与完整受测 agent 不共用分母，不能得出专用模型永远更差。

### [Chigusa: Efficient Multiprogramming for Local Generative AI Applications with Cooperative Runtimes](https://arxiv.org/html/2612.27712v1)

§3–5、§7：应用声明可移动且彼此依赖的 state region，调度器在安全阶段边界迁移；需要模型 runtime 参与。单机两类 GPU/轨迹上的交互和后台收益与 decode 退步并存，不代证通用热迁移或 SLO。

### [Cov-EPLB: Covariance-Aware Expert Parallel Load Balancing](https://arxiv.org/html/2612.28972v1)

§3–4：两端 expert 的 co-activation 决定 rank 方差，单专家平均计数不够；在线矩与静态估计分开。受测 MTP 的强制 top-k 全激活改变验证分布，不是可用 oracle；两模型 GPU 验证不足以推广其他布局。

### [EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement](https://arxiv.org/html/2612.27311v1)

§4.4：改变 decode 点有利，推广到 prefill 会伤长负载；控制输入/权重/路由重测后才可保留结论。两种硬件下的 SGLang 配置与合成共同前缀，非自动搜索优于同预算人工或全模型端到端的证明。

### [SieveTok: Stateless, Exact GPU Tokenization for Batch and Online Workloads](https://arxiv.org/html/2612.28884v1)

§4.1–4.2、附录 D/E：预切分时保 regex 接缝；词表查到 piece 也要证贪心 merge 安全，不然落分桶慢路；边缘文本回 CPU。范围是所测 byte-level BPE 模型、文本与设备；不授任意特殊 token 或 PCIe 模式的正确/吞吐保证。

### [Teal: Verifiable Kernel Compilation through Instruction-Centric Lifting](https://arxiv.org/html/2611.41077v2)

v2 §4.1.2、F.6.3/G.4.1/H.5：合法 token record 之外要证实际完成次序满足 consumer dependency；F.18–19 依赖已完成执行、机器因果真实性、值证书及槽一致条件。分清源读取完可重用与写结果已可消费；不证明任意 backend progress、死锁自由或浮点等价。


## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、不进入 Books、不支撑无遗漏断言）：

- [Google Research Publications](https://research.google/pubs/)、[Qwen Research](https://qwen.ai/research)及 [MiMo](https://mimo.xiaomi.com/)缺能验证本窗的完整日级切片：年级、动态空列表、无日期 More 三种情况分别见 §2。重开条件：同一来源有完整可读日级目录、官方快照或能绑定 12-18 的具名确版，仅查对应入口或材料。
- 混元按[既有暂停](../_sources/daily-20261204/DISCOVERY.md)不访问或绕行；只在用户解除后补本窗「全部」。
- [FlashProve 公开说明](https://www.anthropic.com/research/progress-on-flashprove)的发表时钟在前窗、更新时钟在后窗；单看 [本窗 commit](https://github.com/anthropics/FlashProve/commit/cb71ef060)不证制品公开。这里只记日期线索，不采用或研究其中技术。若同一制品出现可核窗口内官方发布或同期公开快照，仍需先通过范围和贡献判断。
- [FastRebase v1](https://arxiv.org/html/2612.28739v1)明示 [10-03 较早公开稿](https://openreview.net/forum?id=5XFt2nxGRB)，旧原件在本次恢复被限；不把 arXiv 列表当新机制首发。重开条件：恢复旧确版并能证明当窗材料带来具体新比较或状态机制。
- [STeP 的正式会议信号](https://neurips.cc/media/neurips-2026/Slides/155402.pdf)有先前同核心机制，[对应稿](https://openreview.net/forum?id=5ujmDrit5K)无法确版定日，不因 arXiv 2612.27245 上榜记成首次；获取确切旧稿或同期正文并对齐新旧差额后重开。另有 [28808 v1](https://arxiv.org/html/2612.28808v1)自述较早稿和 ICLR 录用，[官方日程](https://iclr.cc/Conferences/2027/CallForPapers)及窄题名查询不能把这篇绑定到精确旧公开日；重开需身份匹配的公开论坛/全文或作者明确的新结果证明，不移已有日期。
- [DARC 2612.29444v1](https://arxiv.org/html/2612.29444v1)与 [STAC-R 2612.27942v1](https://arxiv.org/html/2612.27942v1)的[前者 ICLR](https://openreview.net/forum?id=7lPelnWkM5)、[后者 NeurIPS](https://openreview.net/forum?id=vM3HWhzSRT)具名早稿线索表明核心机制和拟采用的反侧已有同期讨论。两个官方论坛均未恢复确版，作者回复的镜像只用于找身份/差额，不能替正式原件定日。重开限取得其确版原始或可验证发布，且能指出当窗新增证据。另 [28076 v1](https://arxiv.org/abs/2612.28076v1)列 8 月提交、NLPCC 录用；两者不等公开正文，须用 Springer／会议确版或同题作者同期发布核分差，暂不计 12-18 机制首发。

## 6. 复核

复核者：`daily19_independent`（独立新上下文，另结合机构和系统来源的原件回执）

结论：通过

独立核对 12 类榜单停止位置、50 项候选与证据卡、42 项 arXiv 公告确版和 5 项不重评分修订，重点复核首批 5 项与后续 18 项的方法和受测边界，抽检普通排除及具名早稿／修订信号。在最终清单中补入 27765，并把已知较早或公开日期未闭合的具名材料隔离到 §5；修正了 3 处章节指向和界面 runtime 的表述。实际顺读 Ch31、43、56、66、77 的新增段及前后衔接，确认 5 项写入。V3、42 项窗口测试、Git 工作树及暂存区差异检查通过；不是对全部宽榜、制品或实验的复现与验证。
