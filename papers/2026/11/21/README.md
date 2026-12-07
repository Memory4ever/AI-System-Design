# Daily Research — 2026-11-21

**规范：** V3
**窗口：** 2026-11-20 ～ 2026-11-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T14:03:00+08:00

## 1. 结论

这一天有两条可直接影响设计的边界：同一会话内，受保护推理也只对它所属的历史版本有效；工作流按轮次创建分支时，必须使用恢复后同一套逻辑轮次。已经分别写入 Ch72 与 Ch81 并经独立读回。两个改动都不是安全保证，也不替分支重放外部副作用授予权限。

推理与 Agent 的结果要看状态停在哪一层：已经知道未来要用哪个 KV，不等于知道何时该搬；同样，CPU 空闲也不等于隔离环境已释放。研究分别采用分层流转、工具间隙内主机预取与租约计量；超出各自硬件、负载或模拟条件，不作生产承诺。表示与后训练的反证也提醒我们：探针读到的信息不一定被模型用来作答，固定偏移重现受测奖励也不证明原模型只学到了这条路径。

本窗 43 个去重家族：42 项进入证据审阅，含 36 项标准、6 项按受影响命题深入；另有 1 项低分关闭。Books 2 处整合、1 项已有覆盖，其余仅报告。已处理限定来源，未声称全渠道无遗漏；两类机构日级目录、混元受限入口以及 Beam 首公开资格仍隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)、Engineering、Safety & Alignment 与 Developer Blog；读到日期下沿 11-18 / 11-19；候选为异步输入、防护披露。 | 已检查 | 无；专业药化评估属暂缓范围，不按技术报告计。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 首项 11-17，抽查至 11-13；补查 11-20 官方发布。IPO 不符范围；CVD 页更新标签未显示区别于 11-16 公告的实质变化。 | 已检查 | 无。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/blog/)按月首屏到 10 月，[Google Research Blog](https://research.google/blog/2026/11/)首项当日 Duplex、次项 11-19；[Pubs](https://research.google/pubs/)首屏仅按年，做目标日期与主题定点补查。 | 受阻 | Blog/DeepMind 已处理；独立 Pubs 缺可靠日级切片，不据其他目录判零。 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)首见 11-12、11-04，后出现非时间序；[MSL](https://research.meta.ai/)首两项 11-09、11-06；官方目标日期主题补查。 | 受阻 | FAIR 混排不可证当天候选完整；11-20 FAIR 活动是暂缓的 AI for Science。 |
| SRC-QWEN | 迁移后的公开目录英中各 41 条，最新同为 11-16；GitHub org 首 12 仓与两项目 release 首 8 条，Qwen Code 两个看似 11-20 的 UTC tag 均归北京时间 11-21。 | 已检查 | 无；不把普通 push 当正式发布。 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/news/)动态/技术目录首项 09-10 / 06-24；GitHub org 前 10 仓在本窗两项，DeepEP 有 push 没有新 release，chat-demo v0.1.3 为局部兼容修补。 | 已检查 | 无。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)、团队研究目录与 GitHub org 首 12 仓；Kimi Code release API 两页，归窗 4 stable、2 canary，为一个家族。 | 已检查 | 不以 canary 或普通提交证明所有客户端已发布。 |
| SRC-TENCENT-HUNYUAN | 既有访问 Stop 未解除。本次未访问、未重试、未切换入口或工具。 | 受阻 | 官方 Research 当日目录未核，待明确解除，不能记零。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)头两项已过下沿；公开 org 首 12，最新插件 push 无 release；日期补查见优惠与来源演示，未披露新机制。 | 已检查 | 无。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)首页到 11-09，[论文目录](https://seed.bytedance.com/en/public_papers)按日期第 1/14 页首项 10-25；org 上沿两项目 releases 均早于本窗。 | 已检查 | 无。 |
| SRC-BAIDU-ERNIE | [Research](https://ernie.baidu.com/research/)首三项 11-11、11-09、11-05；[ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)唯一发布为旧版。 | 已检查 | 无。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/) Papers 上沿 06-29，Blog 读到上沿原文 09-27；按日期补查，GitHub 上沿 MiMo Code 共四个 release 最新 11-13。 | 已检查 | 无；不把未标日期卡片或仓库 push 当新发布。 |
| SRC-MINIMAX | 英中官方目录 11-20 与 11-11/10 相邻，Agent/Coding 技术博客与相关 GitHub releases 上沿均窗外。 | 已检查 | 11-20 官方目录有安全隔离项，未取正文或产物，不给任何攻防证据或零命中结论。 |
| SRC-ARXIV | [模型训练切片](../_sources/daily-20261121/ARXIV_MODEL.md)：Atom 首屏 63/63；[系统、Agent、视觉动作切片](../_sources/daily-20261121/ARXIV_OTHER.md)：三个有界 Atom 查询 14/3/35，均读完首屏，官方分类按 Fri 20 Nov 段仅补相关标题；跨来源及分类按 ID 归并。 | 受阻 | 已纳入 v1 单项证据；Beam 公告日与第一份能力技术正文的归属未闭合，另列待恢复；不把分类段或窗口搜索当全部新增贡献。 |

机构入口、时间边界及排除明细见 [OFFICIAL.md](../_sources/daily-20261121/OFFICIAL.md)。星期六不查每周组；没有独立评估轮次、会议发布或协议/RFC 的额外当窗触发，关联代码和旧发布只为已知事件定点核验。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Time awareness and async input for personal agents](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents) | 2026-11-20 | 异步用户输入以调用身份绑定，通常不阻断无依赖工作；应用管交付上限；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Combatting adversarial distillation](https://openai.com/index/combatting-adversarial-distillation/) | 2026-11-20 | 将受保护状态的历史版本与消息、工具参数的出口检查组合；2 + 2 + 2 = 6 | 深入完成 | 整合 `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#hidden-reasoning-trace-不是-secrecy-boundary) |
| [How Google Duplex evolved to also call businesses for you in Gemini](https://research.google/blog/how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini/) | 2026-11-20 | 统一多模态语义和规划，仍保留通话声学与轮次辅助；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Kimi Code CLI v2.7.1 / v2.7.2；Desktop v1.4.1 / v1.4.2](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.7.1) | 2026-11-20 | 按轮次 fork 先采用恢复的逻辑轮次；同家族修复队列交接和会话配置；2 + 2 + 2 = 6 | 深入完成 | 整合 `AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#resume-的语义必须比有-checkpoint更具体) |
| [TideCache: Efficient Hybrid LLM Serving with Transparent Cache Management and Layer-Wise Streaming](https://arxiv.org/abs/2611.26619v1) | 2026-11-20 | 固定虚拟地址后按负载重配 KV 物理池；只分层流转历史前缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TripleKV: Predict, Prefetch, Protect -- KV Cache Management for AI Agents](https://arxiv.org/abs/2611.25112v1) | 2026-11-20 | 用工具预计结束点把 SSD→DRAM 预取移出后续推理关键路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Held While Waiting: What LLM Agent Sessions Reserve on Serverless and Agent Runtimes](https://arxiv.org/abs/2611.26480v1) | 2026-11-20 | 将低 CPU 占用与仍占隔离环境配额的空等会话分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MemFolder: Structure-Guided Memory Folding for Efficient Agent Memory Management](https://arxiv.org/abs/2611.26427v1) | 2026-11-20 | 分别折叠检索记录数、压缩单记录并核事实恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ScaleWorld: High-Resolution World Generation through Shared Prediction and Refinement](https://arxiv.org/abs/2611.26615v1) | 2026-11-20 | 把低清因果长历史与高清短窗口细化拆成两条状态路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [One Prior, Two Dynamics: Repurposing Video Diffusion Transformers for Self-Supervised Latent Action Learning](https://arxiv.org/abs/2611.26617v1) | 2026-11-20 | 共享视频生成先验初始化正逆动力学，用瓶颈学潜动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Aggron: Aggressive Compression of Agentic KV Caches during Head-of-Line Stalls in the Request Queue](https://arxiv.org/abs/2611.26435v1) | 2026-11-20 | 利用同引擎队头阻塞空档压缩可重写尾部，保结构化工具结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Berth: SLO-Preserving GPU Sharing Without New Preemption](https://arxiv.org/abs/2611.25091v1) | 2026-11-20 | 在闭栈 GPU 上用迭代 deadline 和有界供给控制消耗低优工作；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Kameleo: In-Situ Activation-Precision Selection for Bit-Serial LLM Accelerators](https://arxiv.org/abs/2611.25971v1) | 2026-11-20 | 位串行部分累积与完整参考同取，以工作负载前段选激活精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How Much Should an Agent Remember? Deployment Lessons from Self-Distilled Memory for LLM Agents](https://arxiv.org/abs/2611.26361v1) | 2026-11-20 | 在同脚手架下量化各模型自身记忆规模的方向反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks](https://arxiv.org/abs/2611.25673v1) | 2026-11-20 | 固定历史字符比例和继续执行器，拆出环境持久状态的贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Risk-Controlled Test-Time Adaptation for Vision-Language-Action Models](https://arxiv.org/abs/2611.26438v1) | 2026-11-20 | 按任务失败风险校准人工升级，而非把检索相似度当安全信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Raptor: Rejection-aware Adaptive Tree based on Speculative Decoding](https://arxiv.org/abs/2611.25436v1) | 2026-11-20 | 按验证拒绝形态区分草稿树宽度不足与深度浪费；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RoCoKV: Accelerating LLM Inference Serving through Uncertainty and Redundancy Aware KV Cache Compression](https://arxiv.org/abs/2611.25433v1) | 2026-11-20 | 以推理不确定性和近期表示冗余分配稀疏 KV 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Validation-driven Deployment of LLM Inference Platforms for Agentic Workloads](https://arxiv.org/abs/2611.25905v1) | 2026-11-20 | 回放稳定负载形状，在线/回放/合成探针覆盖不同执行分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HabitusMem: Belief Memory over Evolving User Preferences for LLM Agents](https://arxiv.org/abs/2611.25855v1) | 2026-11-20 | 从请求条件历史生成有证据、作用域和可修订状态的偏好信念；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills](https://arxiv.org/abs/2611.25429v1) | 2026-11-20 | 用既有指令覆盖标签调节修订，再做同任务新次执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123v1) | 2026-11-20 | 把有损工作历史与可按需重读的原始记录分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LSP-RAG: Latent Scoring Perspectives for Knowledge Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2611.25229v1) | 2026-11-20 | 从不同语义视角评分候选图谱路径，而非用单一表示一票决定；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control](https://arxiv.org/abs/2611.26613v1) | 2026-11-20 | 按动作及其理由观察错误来源，不用终局分数替代过程诊断；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DriftGuard: Online Memory-Drift Detection via Causal Attribution for LLM Agents](https://arxiv.org/abs/2611.25583v1) | 2026-11-20 | 以变化证据归因筛选 Agent 记忆漂移，分离发现风险与修复成功；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AutoRAGBench: A Benchmark for LLM Agents Automating RAG System Development](https://arxiv.org/abs/2611.25582v1) | 2026-11-20 | 在明确时间与搜索预算下评估 Agent 建造 RAG 系统的能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity](https://arxiv.org/abs/2611.26565v1) | 2026-11-20 | 分开评估外部物理状态变化、任务进度与最终动作结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Posterior Matching Distillation](https://arxiv.org/abs/2611.26629v1) | 2026-11-20 | 用高斯腐蚀下多组指数倾斜均值匹配少步生成的条件后验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RL Post-Training in Diffusion Transformers Is Activation Steering](https://arxiv.org/abs/2611.26627v1) | 2026-11-20 | 用与输入无关的固定残差偏移挑战所测扩散 RL 奖励非得靠输入依赖变换的解释；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Represented but misread: Post-training changes how language models read out what they represent](https://arxiv.org/abs/2611.26584v1) | 2026-11-20 | 以相同提示、模型阶段和干预区分可探测表示与实际答案读出；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从内部读数到机制证据) |
| [Interference Bounds and Merge-Aware Training Dynamics for Composable Fine-Tuned Models](https://arxiv.org/abs/2611.25430v1) | 2026-11-20 | 在局部二次损失下拆分任务向量的曲率干扰、符号对齐和一阶残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [One Schedule Does Not Fit All: Adaptive Inference Schedules for Diffusion Language Models](https://arxiv.org/abs/2611.25895v1) | 2026-11-20 | 用成组校准筛出同时过效用与退化门的最便宜去噪日程，否则回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation](https://arxiv.org/abs/2611.25069v1) | 2026-11-20 | 用正/负视图固定过滤样本，在学生同一响应上重新分配视觉 token 监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AutoMaster: Autonomous Post-Training by Making the Same Model a Better Teacher](https://arxiv.org/abs/2611.26510v1) | 2026-11-20 | 用技能调节固定教师的示范行为，学生监督时保留技能上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GLiDE: A Fast, Calibrated Decision Model Distilled from Reasoning Teachers](https://arxiv.org/abs/2611.26509v1) | 2026-11-20 | 把有限候选的选择读出从文本生成改成一次前向，再蒸馏多个教师的分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLM GerryMandering: Separating Interactions from Additive Effects in LLM Audits](https://arxiv.org/abs/2611.26538v1) | 2026-11-20 | 纠正用子群超过每个单属性来判断非加性交互的准则；3 + 1 + 2 = 6 | 深入完成 | 仅报告 |
| [RouteVerify: Routing Interventions for Step-Level Verification in Mixture-of-Experts Models](https://arxiv.org/abs/2611.25780v1) | 2026-11-20 | 以成对正确/错误 donor 对照区分路由可读信息与正确性驱动判别；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is](https://arxiv.org/abs/2611.25135v1) | 2026-11-20 | 用有标签校准的选择式读出提供连续 RL 奖励，并保随机及答案键对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/abs/2611.26275v1) | 2026-11-20 | 在扩散提交前对同一部分 mask 状态重复共享中间层；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Asuka-FM: A System-Architectural Co-Design Framework for Efficient Text-to-Image Pretraining on Consumer Hardware](https://arxiv.org/abs/2611.26437v1) | 2026-11-20 | 以固定形状的随机偏移裁剪和连续坐标降低消费级 DiT 训练编译负担；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Decision-Focused Reinforcement Learning for LLM Post-Training](https://arxiv.org/abs/2611.25597v1) | 2026-11-20 | 用下游决策后悔而非预测误差训练，并用随机精确求解校正近似奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Closing Performance Gap for Diffusion Language Models under Low Inference Budgets](https://arxiv.org/abs/2611.25763v1) | 2026-11-20 | 在原排定编辑步重填选定 token，并在终态不满足任务输出要求时用同轨迹候选；1 + 1 + 2 = 4 | 已关闭 | 仅报告 |
| [FrontierReplay: Split-Free Exact Prefix Caching for Hybrid Language Models](https://arxiv.org/abs/2611.26020v1) | 2026-11-20 | 保持混合模型的调度步完整，重建新的对齐前缀状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

下引论文均为 exact-v1。日期、实验条件及边界详见 [模型训练证据](../_sources/daily-20261121/ARXIV_MODEL.md)、[系统/Agent/视觉动作证据](../_sources/daily-20261121/ARXIV_OTHER.md)、[定点补检](../_sources/daily-20261121/ARXIV_TRACE.md)与[官方发布](../_sources/daily-20261121/OFFICIAL.md)。未重跑训练、推理、具身或安全实验；仅报告的材料保留为受测条件下的对照、实现分支或验证例，不升格为普遍机制。对受影响的安全、正确性和解释性命题采用有限深入审阅，不读无关附件。

### [Time awareness and async input for personal agents](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)

官方示例的待答状态、流事件与保存结果分责；回答或届满都要显式关闭该调用，不把模型时钟当运行时 deadline，也不替代人工授权。没有匹配对照的延迟或成功率。

### [Combatting adversarial distillation](https://openai.com/index/combatting-adversarial-distillation/)

11-17 的 API 更新已说明前缀改写会淘汰相关后续推理；11-20 新披露的是状态绑定、请求/跨请求防护及双出口检查的组合。仅采厂商可公开验证的设计约束；服务端认可的压缩是受控例外，重算影响成本与质量。没有隔离单层收益，不记录危险能力、方法、复现或安全保证。

### [How Google Duplex evolved to also call businesses for you in Gemini](https://research.google/blog/how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini/)

11-20 架构披露不是 11-17 Tasks 再发布。三代设计从任务专用、混合到相对统一的语义层；现场仍需时序与声学辅助、身份提示和退出选项。仅为具名架构对照，不归因净收益或保一般语音 Agent SLA。

### [Kimi Code CLI v2.7.1 / v2.7.2；Desktop v1.4.1 / v1.4.2](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.7.1)

CLI/桌面四个 stable 及两个 canary 折成一个家族，以 [#5165](https://github.com/MoonshotAI/kimi-code/pull/5165) 的 fork 正确性为整合内容；用户和技能的中途引导在恢复后可形成独立逻辑轮，fork 不能套用旧编号。作者 fixture 不是所有日志/故障通路的保证。[#5166](https://github.com/MoonshotAI/kimi-code/pull/5166) 的 generation-tagged drained/idle 与 #5170/#5191 effort 传递只保发布事实，不误称其他发行全部含修复。

### [TideCache: Efficient Hybrid LLM Serving with Transparent Cache Management and Layer-Wise Streaming](https://arxiv.org/abs/2611.26619v1)

§4–5 的 superchip 实测把物理分区与层间传输分开。HBM 紧时提高可驻留历史，过多流转请求会耗尽逐层传输预算；不用模拟无界容量或线上 SLO。

### [TripleKV: Predict, Prefetch, Protect -- KV Cache Management for AI Agents](https://arxiv.org/abs/2611.25112v1)

§5–6 的单 H100 trace replay 保需求读取优先；工具间隔短、冷缓存多和主存饱和会收窄收益。这是下一轮之前的 host 预取，不是 TideCache 同轮 decode 内的 host→GPU 流转。

### [Held While Waiting: What LLM Agent Sessions Reserve on Serverless and Agent Runtimes](https://arxiv.org/abs/2611.26480v1)

§3/5–7 的暖态运行估计揭示租约时长可能主导容量；环境复用的结果来自 trace 模拟，不是实测的安全隔离或线上吞吐。

### [MemFolder: Structure-Guided Memory Folding for Efficient Agent Memory Management](https://arxiv.org/abs/2611.26427v1)

§3–4 的同 store 比较支持这两个独立维度；保留率依系统变化，验证增加模型调用，不等只看记录数就能推断端到端成本。

### [ScaleWorld: High-Resolution World Generation through Shared Prediction and Refinement](https://arxiv.org/abs/2611.26615v1)

§3–4 固定粗输入的作者对照显示可减少重建计算，但短历史会损部分运动一致性；共享权重不等共享全部 KV 或刻画真实世界动力学。

### [One Prior, Two Dynamics: Repurposing Video Diffusion Transformers for Self-Supervised Latent Action Learning](https://arxiv.org/abs/2611.26617v1)

§3–5 协议分开线性 probe、视频迁移和源外观泄漏。较强探针不对应更好的动作迁移，重建也不是机器人自主闭环。

### [Aggron: Aggressive Compression of Agentic KV Caches during Head-of-Line Stalls in the Request Queue](https://arxiv.org/abs/2611.26435v1)

§4–6 的吞吐和尾时长改善来自校准模拟；无时机 gate 时延可反退，适应性质量并未独立验证。不是 KV 数值量化。

### [Berth: SLO-Preserving GPU Sharing Without New Preemption](https://arxiv.org/abs/2611.25091v1)

§3/5–6 匹配运行点显示低优工作可填补可用 GPU 空档，但混入异构请求型服务后有明确尾延失约。依赖可信同一运营者及已有 time slicing，不证明新抢占或租户隔离。

### [Kameleo: In-Situ Activation-Precision Selection for Bit-Serial LLM Accelerators](https://arxiv.org/abs/2611.25971v1)

§II/IV 的周期是加速器估算，质量只按 PPL 校准；首段锁定不自动适应中途分布变化，另付面积与功耗，非实际 CUDA 端到端速度。

### [How Much Should an Agent Remember? Deployment Lessons from Self-Distilled Memory for LLM Agents](https://arxiv.org/abs/2611.26361v1)

AppWorld 的固定 scaffold 对照支持记忆应按模型及预算测量，最优检索规模由测试阶段选择且小差异接近噪声；不设通用条数。

### [CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks](https://arxiv.org/abs/2611.25673v1)

§2–3 只测预先稳定成功的任务，字符不是 token；恢复外部环境补回部分完成率，压缩文本并非唯一的任务状态。

### [Risk-Controlled Test-Time Adaptation for Vision-Language-Action Models](https://arxiv.org/abs/2611.26438v1)

§3–4 的 LIBERO 仿真 11/12 模型×任务组合达预设目标，余一项低于目标；校准依赖分布和专家，不提供真实机器人安全或执行承诺。

### [Raptor: Rejection-aware Adaptive Tree based on Speculative Decoding](https://arxiv.org/abs/2611.25436v1)

§3–4 的同 checkpoint 贪心实验有接受长度下降而吞吐提高的反例；不是任意解码策略、线上排队或整套服务的性能结论。

### [RoCoKV: Accelerating LLM Inference Serving through Uncertainty and Redundancy Aware KV Cache Compression](https://arxiv.org/abs/2611.25433v1)

§2–3 和附录 D 在两个受测小模型及固定 batch 的 A40 路径比较质量；去掉任一信号影响不等，线上负载与其他硬件仍未验证。

### [Validation-driven Deployment of LLM Inference Platforms for Agentic Workloads](https://arxiv.org/abs/2611.25905v1)

§4/7–8 的指标准确说是受测 Python 分支和负载形状，并非执行正确、GPU kernel 覆盖或容量已认证。

### [HabitusMem: Belief Memory over Evolving User Preferences for LLM Agents](https://arxiv.org/abs/2611.25855v1)

§3–4 的匹配实验支持请求参与筛选；结构字段对相同训练数据纯文本的优势较小，应计每请求的 writer 成本，不作为偏好删除证明。

### [Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills](https://arxiv.org/abs/2611.25429v1)

§4–6 同预算对照保留原 verifier 并比较诊断分配；作者反复使用相同任务，修订成本增加，不能推广新任务或自行维护真实系统。

### [Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123v1)

§3–5 同 GRPO 条件下对精确事实较有利；原文保存不是完美召回，对某些流式任务成本上升而准确率收益小。

### [LSP-RAG: Latent Scoring Perspectives for Knowledge Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2611.25229v1)

exact-v1 的消融支持受测 KGQA 检索/生成配置，评分组成并不提供知识图完整性或一般 RAG 可靠承诺。

### [AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control](https://arxiv.org/abs/2611.26613v1)

§4.2、§5 表 1 与附录 E/F。给评价者局部意图和动作前后观测，再区分实际结果与失败归因；删去意图后难判项增加，失败类别只以失败动作为分母。两种人审一致率不能混用，不推出现场控制可靠性或采纳操作步骤。

### [DriftGuard: Online Memory-Drift Detection via Causal Attribution for LLM Agents](https://arxiv.org/abs/2611.25583v1)

§4.1/4.3/4.4 和 §5.1/5.3/5.6 只取防护侧：离线归因产生监督，在线仅凭动作前上下文筛查；去掉或打乱上下文削弱排序。按轨迹划分且各数据集独立校准，标签依反事实配对假设，不认证真实部署的因果事件、零残余或访问授权；不纳入攻击方法、参数或复现。

### [AutoRAGBench: A Benchmark for LLM Agents Automating RAG System Development](https://arxiv.org/abs/2611.25582v1)

exact-v1 的相同上限只适用于 agent 间比较，Human-SOTA 的每任务适配有另一个时间包络，不能据两线排序认定等预算能力。

### [PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity](https://arxiv.org/abs/2611.26565v1)

§4.3/4.4 与 §5 只取评价：外观难区分的不同物性与已知物性对照中，提供物性改善但不消除分阶段失败，终局成功率不够定位原因。主要是仿真，少量现实检查也不是环境适用或安全证明；不记录操作参数或复现。

### [Posterior Matching Distillation](https://arxiv.org/abs/2611.26629v1)

§3–5：开放邻域匹配与总体损失为零才支持完整后验识别；实际训练用有限样本、额外 GAN 判别及教师调用，跨步数仅限已训网格，FID 与多样性不作普遍承诺。

### [RL Post-Training in Diffusion Transformers Is Activation Steering](https://arxiv.org/abs/2611.26627v1)

§3–6、表 1–3、补充相关对照。同 prompt/初始噪声比较冻结基座、速度拟合的偏移与原 RL checkpoint；拟合不等在线 RL。固定是相对 prompt/token/seed，向量仍区分块、条件路和步段。PickScore 同时重现部分多样性损失，未证明权重内部机制相同、所有能力只是一种偏移。报告保留这组跨受测模型反证，不拿奖励充分性升级为 Ch24 的通用后训练规则。

### [Represented but misread: Post-training changes how language models read out what they represent](https://arxiv.org/abs/2611.26584v1)

§2.4/2.7/2.11、§3.1–3.7、§4。德文作者身份判断的 probe 读取好但答案敏感度平均变差；否定句真值中后训练却修复部分错误。阶段 checkpoint、拼接和后文位置补丁的结论限于受测模型/题项。私人语料无法公开，公开否定句是不同任务的反向对照，不是复现前者；另训正例在聊天数据上可反转表现。已有覆盖是 Ch5 把可解码、行为使用与干预支持分开；本次补的是有方向反转的实例，不补泛化律。

### [Interference Bounds and Merge-Aware Training Dynamics for Composable Fine-Tuned Models](https://arxiv.org/abs/2611.25430v1)

§3–6：二次区间可给等式，相关训练界还依赖基座与任务曲率比较；强正则下一阶项可主导。Transformer 三 seed 的排序关联没优过 Euclidean displacement，不推广作模型合并验收标准。

### [One Schedule Does Not Fit All: Adaptive Inference Schedules for Diffusion Language Models](https://arxiv.org/abs/2611.25895v1)

§3–6、表 1–4：配对同数据、同时单侧界与冻结日程候选，限制部署分布上的渐近误选，不保证每条请求；只做效用门的旧规则会认证重复退化，须固定参考随机时间网格才可比。NFE 降低不是线上 SLO。

### [VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation](https://arxiv.org/abs/2611.25069v1)

§3–4 表 1 和消融：同族 4B/9B 匹配 Vision-OPD 对照支持局部增益；先筛样本并额外打分，实际只训练或评价少数种子，部分任务退化，不等全域视觉因果识别。

### [AutoMaster: Autonomous Post-Training by Making the Same Model a Better Teacher](https://arxiv.org/abs/2611.26510v1)

§3–5 表 1 图 4/6 的同教师、题池、SFT 配方与训练集大小控制区分生成示范和保留上下文；筛选和额外教师 rollout 有成本，多轮是从初始 checkpoint 重训，所测任务不能外推自主持续改善。

### [GLiDE: A Fast, Calibrated Decision Model Distilled from Reasoning Teachers](https://arxiv.org/abs/2611.26509v1)

§2–5：只移除完整注意力层的因果 mask，保门控递归；同数据、单 seed 的开发消融比分歧和隐集测试各有边界。校准和延迟仅对给定决策候选、模型和配置，不代表开放生成或交付 SLA。

### [LLM GerryMandering: Separating Interactions from Additive Effects in LLM Audits](https://arxiv.org/abs/2611.26538v1)

§3/5/7：加和本身就能超每个单属性；拟合多属性可加基线，再对残差与共同检验的空分布评估。合成已知效应与反事实样本提供控制，方向投影漏正交作用、稀有单元欠覆盖，序数量表有阈值效应；并非普适公平证书。

### [RouteVerify: Routing Interventions for Step-Level Verification in Mixture-of-Experts Models](https://arxiv.org/abs/2611.25780v1)

§4–8 的固定 receiver、范数匹配随机置换及残差正参照表明：路由替换会动 verifier 余量，但通常不随来源步骤正确性而变。负结果限于受测激活位置、权重和任务，不排除其他路由作用。

### [Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is](https://arxiv.org/abs/2611.25135v1)

主要表 3–6/9–10：校准和评估按问题隔离；同训练预算比较随机、答案键及同底座 softmax，未分清两种 judge 谁训得更好。奖励打分消耗额外前向，也不能把难度或域外概率当已校准。

### [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/abs/2611.26275v1)

Method、表 1、附录 *Adjusted TPF and Wall-Clock Time*：LLaDA 四项的质量/折算计算取舍优于部分比较，但 d3LLM 的折算 TPF 更高；层数比例不是 wall-clock。同一开发子集的不稳长轨迹只是边界证据。

### [Asuka-FM: A System-Architectural Co-Design Framework for Efficient Text-to-Image Pretraining on Consumer Hardware](https://arxiv.org/abs/2611.26437v1)

原文系统设计与消融拆分 shape、稀疏化、缓存和 VAE 瓶颈；单卡小模型的组合配置没有证明各贡献相加，也不等成本、画质或稳定性在前沿大规模保持。

### [Decision-Focused Reinforcement Learning for LLM Post-Training](https://arxiv.org/abs/2611.25597v1)

方法的期望校正依赖已知抽样规律与可调用精确求解；合成和库存实验只证受测求解器/任务，精确调用仍有成本，不能把常见近似无偏或预测精度更高当保证。

### [Closing Performance Gap for Diffusion Language Models under Low Inference Budgets](https://arxiv.org/abs/2611.25763v1)

该论文的固定 ME-DLM 与相同骨干前向配额提供了局部对照：重填用原生时间表，候选恢复依赖任务输出有效性检查，仍有选择和后处理费用。增量主要是这一可编辑 checkpoint 的局部选择，未给跨模型提交语义或净系统成本的证据，本次按 4 分关闭，不扩到标准审阅或 Books。

### [FrontierReplay: Split-Free Exact Prefix Caching for Hybrid Language Models](https://arxiv.org/abs/2611.26020v1)

§3–5、Fig. 4 的混合序列模型在同一调度步做仅状态重放，发布可复用边界前等待设备事件；等长同 checkpoint 的有切/无切对照证实能减少调度步数。A800 BF16 两个模型与配置，以及低复用、cache 预算不足下的 TP goodput 反例，只支持保存边界状态/调度的权衡，不证明任意批次逐位相同或净吞吐普遍增加。

## 5. 缺口与下一步

以下为本窗的外部终态保留项，不用于正面证据、Books 或无遗漏断言；各项仅按所列条件定点重开。

- [Google Research Pubs](https://research.google/pubs/)与 [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)：已有 Blog、DeepMind 选编和定点查证不等于这些独立论文目录。需要带 11-20 日期的官方目录切片、页内可证日期或来自官方的具名正文；只重开各自缺的目录。
- 腾讯混元官方 Research：平台 Stop 尚未解除，不重试、不切换入口或工具；只有明确解除且官方目标日列表可访问后才恢复本窗定点检查。现在不能判零命中。
- [Beam Model Technical Report](https://arxiv.org/abs/2611.26358v1)：11-20 是已核的 arXiv 公告，不足以判首次公开完整能力正文。早公开线索与现行 PDF 无法确认为同正文及首发时点，需要可信日期的作者存档正文、署时公告或足以判断本窗重要修订的同版本差异。详见[日期记录](../_sources/daily-20261121/ARXIV_MODEL.md#首发关系保留beam)。未纳入候选或书稿。

窗外和安全边界：[PRKV](https://neurips.cc/virtual/2026/loc/sydney/poster/153209) 的 NeurIPS 同核心公开页早于本窗，晚 arXiv 不计新贡献；只有精确早期正文及可验证的本窗重大版本变化才能重开该事件，不是本窗首发缺口。MiniMax 及 arXiv 不适合深入的题名只留覆盖边界，不保留攻击和操作性材料；不要求绕行或访问恢复。

## 6. 复核

复核者：`root`（独立于日报作者）

结论：通过

日级独立复核检查了窗口与来源停止位置、43 个入选家族的准入与证据边界、触及安全或纠错的排除以及普通排除样本，并读回两处书稿改动。抽查不代表逐条审阅分类导航；§5 的外部缺口不授予正面覆盖或证据结论。分批校准与检查见[独立复核](../_sources/daily-20261121/REVIEW.md)。V3、Markdown 引用及限定变更空白检查通过；不等于实验复现或安全/运行认证。
