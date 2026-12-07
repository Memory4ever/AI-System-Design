# 2026-08-04 补窗：日期未确认的 arXiv 评阅留档

这 45 个版本仅保存作者已经取得的语义证据与原拟稿，均未通过[补窗日期门](ARXIV_DATES_20261121.md)。拟稿表内日期、分数和 Books 意见是当时评阅记录，**不是确认日期、候选或 Books 处置**。不得用作 8 月 3 日正面证据，不计入 [日报](../../04/README.md) 分母；书稿不采用这批日期争议材料。若取得精确 v1 的官方公告原件或可验首次公开材料，才按其真实归属逐案重开。

## 原拟议候选行

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mixture-of-Translators: Translating KV Caches Across Heterogeneous Large Language Models](https://arxiv.org/html/2607.28979v1) | 2026-08-03 | 跨模型 KV 不兼容时，比较受训翻译的近似复用与原生重算，并区分早注入传播误差与晚注入纠错不足；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练绑定模型对，受限评测不足以改变精确 KV 命中通用契约 |
| [DASH-OPD: Discrepancy-Aware Switching with Hysteresis for On-Policy Distillation](https://arxiv.org/html/2607.29078v1) | 2026-08-03 | 在多轮蒸馏的同一环境轨迹上按漂移和恢复积累量双向切换操作者，而不是只用预定干预概率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ALFWorld 和单教师对照支持试验分支，不改通用蒸馏规则 |
| [SAF-OPD: Stable Advantage Fusion for On-Policy Distillation](https://arxiv.org/html/2607.29209v1) | 2026-08-03 | 在 GRPO+OPD 混合时分开限制 token advantage 极值和随训练持续施加的教师压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同组有限训练对照支持条件调度，未证明同一规则跨教师或适用任意融合配置 |
| [Zero-Mem: Zero-Token Memory Operations for LLM Agents](https://arxiv.org/html/2607.29377v1) | 2026-08-03 | 以原始轨迹的实体图和时序层次提供写后组织、检索和证据筛选，不额外调用生成式模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定只读 QA 对照，不证成无生成记忆在持续写入、更新与权限治理下更优 |
| [To Add Is Machine, To Delete Is Human: Measuring and Mitigating Deletion Avoidance in LLM Code Editing](https://arxiv.org/html/2607.28887v1) | 2026-08-03 | 通过原测试未必删除了待退役逻辑，用 AST 缺席检查单独测结构要求；2 + 2 + 3 = 7 | 深入完成 | 仅报告：对指定删除的局部证据，Ch66 已将结构条件与行为验收分开 |
| [Reflection or Re-Generation? Why LLM Revision Fails Where Human Revision Succeeds](https://arxiv.org/html/2607.28908v1) | 2026-08-03 | 人模互换初答、错误定位 oracle 与随机重排对照，分开检测与修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部两次作答条件不支持全局反思否定 |
| [BLADE: Boundary-Expanded and Layer-Adaptive Dynamic Exit for Efficient LLM Reasoning](https://arxiv.org/html/2607.28966v1) | 2026-08-03 | 扩展计算充分性检测到句/段边界并按层选 probe，代替只看自疑 marker；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同 Qwen3 系列有限数学问题，非服务延迟保证 |
| [TransMem: Transforming Hidden States into Memory for Large Language Models](https://arxiv.org/html/2607.29032v1) | 2026-08-03 | 冻结底座下令历史稀疏隐状态经门控参与当前推理，区别文本重读或在线更新模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照限于监督证据与有限问答，不能采用为长期持久化契约 |
| [M3-DuplexBench: A Multi-Turn, Multilingual, Multidomain Benchmark for Full-Duplex Spoken Dialogue Models](https://arxiv.org/html/2607.29125v1) | 2026-08-03 | 同一多轮前文比较无/用户/双声道，并将停顿、插话、反馈行为分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：teacher-forced 可比性和实际对话轨迹不能互换 |
| [CalibratedRubric: Task-Adaptive Rubric Banks for Open-Ended LLM Evaluation](https://arxiv.org/html/2607.29252v1) | 2026-08-03 | 将 rubric 的可重复测量与其覆盖能力区间的区分力分开建模，替代只按评委一致率删题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖固定 judge 组合及目标人口，未验证跨任务直接迁移 |
| [Studying quantization trade-offs for efficient inference deployment in machine translation](https://arxiv.org/html/2607.29397v1) | 2026-08-03 | 以文档闭环度量发现量化收益受切块与模型交互支配，不由句级基准直接决定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据限两个翻译家族及所测 GPU/分段策略 |
| [Adaptive FastOPD: Progress-Aware Rollout Horizon Expansion for Efficient On-Policy Distillation](https://arxiv.org/html/2607.29494v1) | 2026-08-03 | 深度切换看当前 horizon 相对进展和触顶样本使用率，不用固定步或绝对单一分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两小模型对与数学任务下的开销/性能取舍 |
| [MoRoute: Dynamic Routing for In-Context Multimodal Video Generation](https://arxiv.org/html/2607.29545v1) | 2026-08-03 | 让冻结 VLM 的哪层输出传给哪个 DiT block 随输入变化，不固定取末层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：成本与接口绑定特定预训练 backbone 和视频评测 |
| [WCM: A World Critic Model for Vision-Language-Action Reinforcement Learning](https://arxiv.org/html/2607.29613v1) | 2026-08-03 | critic 同时预测未来 latent 与价值来学习可用历史，比较单纯堆场景历史的边界；2 + 2 + 3 = 7 | 深入完成 | 仅报告：同输入 critic 训练对照，不改变 Ch26 的执行契约 |
| [ExtractBench: A Benchmark for Schema-Guided Enterprise Document Extraction](https://arxiv.org/html/2607.29677v1) | 2026-08-03 | 字段值、长记录完整性、证据坐标与成本分别验收，页命中不能替代字级依据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：失效证据限固定数据、工具配置与成本协议 |
| [ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding](https://arxiv.org/html/2607.28751v1) | 2026-08-03 | 保固定 token 工作区，用共享检索阶段和专用寄存器增加检索计算深度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同类 VLM 检索编码与作者测量设置 |
| [When Unlearning Fails: Reliable Data Deletion under Post-Training in Agent Networks](https://arxiv.org/html/2607.28829v1) | 2026-08-03 | 持续训练中删除原轨迹仍可能保留其通过旧策略产生的下游影响；3 + 2 + 2 = 7 | 深入完成 | 暂缓：TRAIN-DATA [Ch27](../../../../../books/part-04-training-system/27-data.md#来源撤回之后unlearning-要对齐-counterfactual-optimizer-state) 已限幅写入，待独立写后复核 |
| [TORUS: A Test of Rendering-Understanding Self-Coherence for Unified Audio Models](https://arxiv.org/html/2607.28896v1) | 2026-08-03 | 在同一模型两端把自己生成的 audio 回送到理解器，暴露分开测理解/生成不能发现的分歧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：432 问、所测音频头与 cascade 的局部代理 |
| [Overcoming the Weakest-Link Effect in LLM-Driven Program Optimization via Heterogeneous Edit Recombination](https://arxiv.org/html/2607.28947v1) | 2026-08-03 | 把成组修改的整体评分与原子 edit 的组合搜索分开，减少单坏改动否定整包；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结论局限于有可执行评估函数和限定预算的搜索 |
| [Evaluation-Verification Reward for Consistent Multi-Reference Image Editing](https://arxiv.org/html/2607.29025v1) | 2026-08-03 | 把多图关系的候选判断与视觉证据复核拆成可施加的 reward，不能仅拿长说明当分数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定配方与 judge 人口，不宣称通用视觉奖励可靠 |
| [Auto-JEPA: A Latent World Model of Continuous Intent for End-to-End Autonomous Driving](https://arxiv.org/html/2607.29031v1) | 2026-08-03 | 只预测支持动作候选检索的 intent latent，而不构造完整未来帧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定可行轨迹库与 NAVSIM 不代表开放动态规划 |
| [Federated Foundation Models Fine-Tuning with Heterogeneous Compressed Clients](https://arxiv.org/html/2607.29071v1) | 2026-08-03 | 让不同算力的客户端保自洽低秩模型，以共同结构恢复/归并跨组更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：异质资源下局部训练方案，无生产可用性或隐私保证 |
| [A Frozen Pixel-Space Diffusion Model Can Guide Itself with Its Own Samples](https://arxiv.org/html/2607.29122v1) | 2026-08-03 | 用冻结生成器中层粗预测和最后预测差辅助采样，允许只用该模型生成样本训练小头；2 + 2 + 2 = 6 | 标准完成 | 仅报告：像素空间生成、ImageNet 及固定 JiT 类模型的结果 |
| [CAGE: Certified Authorization under Typed-Return Uncertainty for Tool-Using Agents](https://arxiv.org/html/2607.29190v1) | 2026-08-03 | 指出离散来源绑定与连续数值两路单独授权的安全承诺不合成，按联合输入不确定性认证；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md) 的 tool-return uncertainty 已吸收本 v1 |
| [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/html/2607.29218v1) | 2026-08-03 | 冻结地形、资源、目标、界面与 action budget 后改变规则，分开验证历史知识与环境反馈适应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只渗透至有限仿真规则组，不据此给通用 agent 排名 |
| [Tool Specifications Matter: Uncovering and Mitigating Safety Risks in AI Agents](https://arxiv.org/html/2607.29254v1) | 2026-08-03 | 将读取工具契约的风险判断与实际结构化执行分开检验，不能默认复用基础对话模型的判断；2 + 2 + 3 = 7 | 深入完成 | 仅报告：工具模式复测，Ch72 独立授权边界不变 |
| [Language Models Agree With Each Other, Not With Readers](https://arxiv.org/html/2607.29274v1) | 2026-08-03 | 用不是由评测提示临时生成的自然读者标注与分层随机 null，反证不同厂商模型可充当独立人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立人口的反例限于高亮选择实验 |
| [MAGA: Multi-Platform Self-Fusion of GUI Agents via Structured Action Distillation](https://arxiv.org/html/2607.29320v1) | 2026-08-03 | 在多域 GUI 蒸馏里不对全部响应 token 一视同仁，按结构化动作正确性分配监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三工具环境和两模型规模下的受限设计 |
| [Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings](https://arxiv.org/html/2607.29402v1) | 2026-08-03 | 把查询时合成回答改为离线为源片段生成候选问法，保原 chunk 作为交付证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线构造、更新与实际查询分布的权衡 |
| [Evidence-Type Competition: When Can Interventional Data Teach Language Models Causal Direction?](https://arxiv.org/html/2607.29484v1) | 2026-08-03 | 训练中加入干预样本可能学到能力但在推理时被反向观察上下文压制，需拆训练比例与输入可见证据；3 + 2 + 2 = 7 | 深入完成 | 仅报告：受控反证可提示交叉评测，真实外域不足以立长期机制 |
| [FibVLA: An Efficient Temporal Vision-Language-Action Model with Fibonacci Sampling](https://arxiv.org/html/2607.29596v1) | 2026-08-03 | 跨时间保稀疏历史与近端反馈，避免以固定间距高价读完整视频；2 + 2 + 2 = 6 | 标准完成 | 仅报告：披露的 VLA 操作负载与采样步配置 |
| [The Parts Are Greater Than the Sum: Automated Task Sequencing for Efficient Training of Multi-Policy LLMs](https://arxiv.org/html/2607.29601v1) | 2026-08-03 | 固定 PEFT 容量时先按任务兼容性组合训练路径，而非只增加 adapter rank；2 + 2 + 2 = 6 | 标准完成 | 仅报告：TRACE 与两款 7B 底座的局部预算对照 |
| [Token-Level Diagnosis of Sycophancy in LLMs with Attribution-Guided Steering](https://arxiv.org/html/2607.28906v1) | 2026-08-03 | 区分权威描述与断言内容的 attribution，再验证方向干预；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定模板下的诊断和局部干预 |
| [PARALLEL: A Prefrontal-Aligned Reinforcement inspired Approach for Language-Model Learning under Explicit Limits](https://arxiv.org/html/2607.28982v1) | 2026-08-03 | 在流式适配下用立即效益/代价控制选样更新强度，而非统一更新预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型和测试流上的条件预算选择 |
| [CAER: Conflict-Aware Evidence Routing with Dual Prefix Experts for Multimodal Large Language Models](https://arxiv.org/html/2607.28991v1) | 2026-08-03 | 先定位 claim 的视觉支持再选区分支持/矛盾的条件分支，区别让单提示概括整图冲突；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结多模态底座下的局部冲突集对比 |
| [Outcome-Guided Distillation: A Teacher-Student Framework to Advance VLM Reasoning in Autonomous Driving](https://arxiv.org/html/2607.29052v1) | 2026-08-03 | 先用已知实际动作校正 teacher 解释，再把解释蒸馏给轨迹 consumer；2 + 1 + 2 = 5 | 标准完成 | 仅报告：waypoint 误差与显式解释不证明闭环鲁棒性 |
| [Harnessing the Wisdom of LLM Crowds through Complementarity-Driven Iterative Collaboration](https://arxiv.org/html/2607.29087v1) | 2026-08-03 | 预判后续模型能否修复当前缺陷，并在每交接后独立评价是否前进；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部增益与估算价格，不支持任意编排优先 |
| [Knowing When to Quit: Diagnosing and Training LLMs to Abort Futile Reasoning](https://arxiv.org/html/2607.29211v1) | 2026-08-03 | 让训练奖励分开无效求解延长与合理拒绝，另验可答任务能力保留；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务可解性与能力估计依赖基准边界 |
| [Role-Break in Attention Heads: Understanding and Detecting Hallucinations in VLMs](https://arxiv.org/html/2607.29412v1) | 2026-08-03 | 同 caption 的真/假提及可表现为不同 head 的信息角色变化，平均视觉注意力不是稳定指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：探针与指定协议中的反例，不认定单路径因果 |
| [ModelEquivBench: Certifying Multi-Relational Evaluation of LLM-Generated Optimization Models](https://arxiv.org/html/2607.29431v1) | 2026-08-03 | 将执行成功与多种模型等价关系分开出示证书，避免把同 optimum 或结构不同当同一评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定有限可认证的优化问题与接口 |
| [Know It, Act on It: Investigating Memory Utilization in LLM Personalization](https://arxiv.org/html/2607.29433v1) | 2026-08-03 | 对同一偏好分别测试回忆和无提示使用，并拆开读回、解释、实际动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定记忆表达分层的验收差额 |
| [Beyond Retrieval: Analytic Memory for Multimodal Agents](https://arxiv.org/html/2607.29440v1) | 2026-08-03 | 除了查回单项原始记忆，显式申请按结构汇总跨轮部分证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多模态长记忆基准局部工具接口 |
| [Self-Play Meets Skill Evolution: Self-Evolving Search Agents that Pose, Solve, and Remember](https://arxiv.org/html/2607.29468v1) | 2026-08-03 | 用失败轨迹形成可检索技能改变后续训练数据，再移除推理 bank 测策略实际吸收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控搜索基准的可选生成/检索状态 |
| [Safe Vision Language Action Models via Barrier Enhanced Flow Matching](https://arxiv.org/html/2607.29569v1) | 2026-08-03 | 在动作 chunk 的去噪过程内加入对声明安全集的投影约束，而非只滤最终动作；2 + 2 + 3 = 7 | 深入完成 | 仅报告：局部候选生成约束，不替代 Ch26 的独立执行检查 |
| [CodeShrink: Adaptive Visual Compression for Efficient Multimodal Code Understanding](https://arxiv.org/html/2607.29637v1) | 2026-08-03 | 把代码视觉 token 的空白和任务无关区域分开，按输入选择渲染/剪选配置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限 Python/Java 与受测任务，不替代精确保真路径 |

## 已取得的语义证据（非日期确认）

### [Mixture-of-Translators: Translating KV Caches Across Heterogeneous Large Language Models](https://arxiv.org/html/2607.28979v1)

精确 v1 §3–5、Table 1–2、App E.1/H：小型 translator 池经 token 路由生成目标 KV，Context Correction 让重放目标轨迹接近原生目标；早注入使偏差传播，晚注入留下更少纠错层。原生 target 每次重算、C2C 只投影及单 translator 等对照下，论文用两张 H100 测 Qwen2.5/GPT‑2/OPT 的 QA 和有限 CAG、多 Agent 负载，最大覆盖 7B。翻译额外峰值显存、训练及 TTFT，不等同现有 KV 准入或简单搬移；APP H 也没有证明 target 自身修正能力普遍改善。结论限于绑定 source/target 版本与输入分布的近似备选。不同 v2 摘要所列其他家族与分数未采用。

### [DASH-OPD: Discrepancy-Aware Switching with Hysteresis for On-Policy Distillation](https://arxiv.org/html/2607.29078v1)

精确 v1 §4.3–4.6、Alg 1、§5–6。执行者共用同一环境轨迹，在各 turn 对行动 token 读双边分数，为偏离与恢复分别积累证据；实际操作者决定蒸馏方向，训练 mask 不等于只作用在用于切换的 action mask。两种 Qwen3 学生、固定较强 teacher、ALFWorld、250 步、rollout batch 16、8×A100 80GB；部署对照禁用 teacher，不能把训练 teacher 少生成误作推理切换收益。补打 scorer 分数与维护轨迹均有成本；首版教师预算允许覆盖整个 30-turn horizon，未验更紧预算、多任务/多教师下是否成立，双方共同犯错也不一定触发纠正。

### [SAF-OPD: Stable Advantage Fusion for On-Policy Distillation](https://arxiv.org/html/2607.29209v1)

精确 v1 §3、§4.1–4.4、Table 1–5。保 GRPO 的结果信号，按 response 控制 OPD token 极端幅度；另以 student/teacher KL 进度从暖身切换到退火，不把更接近 teacher 当最终目标。固定系数混合对照与 SAF 使用同一学生初始化、teacher、数据与 GRPO rollout 预算；纯 OPD 另用不同配置，不做等预算比较。代表性 Qwen3‑4B 数学消融里只限制幅度未提高末端精度，延后衰减也较差。只证明特定 1.7B～8B 学生、同一个 Qwen3 MoE teacher 和数学/编码任务；优化信号的消融不证明硬件端到端训练吞吐或一般收敛。

### [Zero-Mem: Zero-Token Memory Operations for LLM Agents](https://arxiv.org/html/2607.29377v1)

精确 v1 *Method*、Table 1–3、Fig 3–4。保留原轨迹并由实体上下文图补跨段关系、时序树补会话邻近证据，查询后用确定性规则保相关支持；生成模型只在最后读出。LoCoMo/HotpotQA 的同 reader、同 context budget、主要候选 Top‑5 对照及 graph/tree/closure 消融支持该选择，不证明图与树普遍胜过原始检索。效率表以 GPT‑4o-mini、4 并行线程与共同 RTX 4090 环境统计共享读出之外的开销；encoder、构建与检索仍发生，不从“零生成 token”推断零成本、强一致更新或长期权限正确。

### [To Add Is Machine, To Delete Is Human: Measuring and Mitigating Deletion Avoidance in LLM Code Editing](https://arxiv.org/html/2607.28887v1)

精确 v1 §2–4/T1–3、§7：把原测试成功与实际移除分开。选定 34 个删除密集任务，附加检查目标在同一包围作用域里的 AST 缺席条件，要求 base 失败、开发者补丁通过。这个子集与 developer patch 只是目标语义的一种约定，不证明所有有效替代修复必须做相同删除。单 7B 训练配方只作初步证据；[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已将结构条件与行为验收分开，不以特选任务的断言改写通用 oracle。

### [Reflection or Re-Generation? Why LLM Revision Fails Where Human Revision Succeeds](https://arxiv.org/html/2607.28908v1)

精确 v1 §2–5、Limitations：同题两遍，换初答生产者，分开正确/错误首答，另用 oracle 指出需修答案和随机重排作控制。客观选择任务平均增益近零，主观 IMDb 切片是不同任务；能定位不同模型的检测/修正落点，但 oracle、gold 与人类条件不是线上可用证据。

### [BLADE: Boundary-Expanded and Layer-Adaptive Dynamic Exit for Efficient LLM Reasoning](https://arxiv.org/html/2607.28966v1)

精确 v1 §3–4.6/Table 1：用重复试答定义已足够的 checkpoint，再对不同类别与层选择校准停机。Qwen3‑4B/8B、五数学集共 1,919 题中 192 校准、1,727 留出；与 Full-CoT 和 LYNX 类方案比较。保存 probe 成本、误停和生成 token 是不同指标，未外推到批处理/SLO。

### [TransMem: Transforming Hidden States into Memory for Large Language Models](https://arxiv.org/html/2607.29032v1)

精确 v1 Fig 2/Table 1–5：共享 backbone 的教师只看标注支持证据，学生结合稀疏隐状态接近教师输出；注入深度、替代目标和位置对照只覆盖 LoCoMo/HotpotQA/MemoryAgentBench。效率图剔除 backbone prefill，不是全链路代价；冻结底座不消除 memory 成形和读入成本。

### [M3-DuplexBench: A Multi-Turn, Multilingual, Multidomain Benchmark for Full-Duplex Spoken Dialogue Models](https://arxiv.org/html/2607.29125v1)

精确 v1 Table I–V：使用前缀条件和英/日双语言域，分开测接话率和停止延迟的方向。完整条件强制消费系统参考声道，能比较固定前缀反应，但输入接口与真实模型轨迹不同；不能将同一上下文对照推广到自然闭环通话。

### [CalibratedRubric: Task-Adaptive Rubric Banks for Open-Ended LLM Evaluation](https://arxiv.org/html/2607.29252v1)

精确 v1 §2–4/App B：先用 Beta–Bernoulli 确认评分是否可测，再通过 IRT 与覆盖目标选条目。人类标注对照与样本量是特定设置，随 judge 稀疏、题域和受试模型变化存在估计边界；较小 rubric bank 不保证跨场景评分一致。

### [Studying quantization trade-offs for efficient inference deployment in machine translation](https://arxiv.org/html/2607.29397v1)

精确 v1 §3–6：1.7–22B 五模型、A100/H100，W4A8 只在 H100；离线固定长输入输出，在线合成约 1,200 token 文档与最多 500 并发用户，分开记录段级质量与文档端到端。不同家族对精度的敏感度不同，不能把 W4A8/W8A8 单条数字或某切片尺寸当普遍部署规则。

### [Adaptive FastOPD: Progress-Aware Rollout Horizon Expansion for Efficient On-Policy Distillation](https://arxiv.org/html/2607.29494v1)

精确 v1 方法与 Table 1–4：新 horizon 重置四类教师—学生统计的基线，以 plateau 和利用度共同暴露边界，不让少数长样本决定全批成本；对照固定扩张、固定 cap 和数学 Avg@16，较短训练是作者配置下的局部结果，不推到异步 agent 轨迹或不同时长分布。

### [MoRoute: Dynamic Routing for In-Context Multimodal Video Generation](https://arxiv.org/html/2607.29545v1)

精确 v1 §3.2–4.4/10.3：动态选择跨架构 feature 读点，参考 tokens 仍可直接进入视频 DiT；固定/动态路由对照不保证所有指标或任务一致，部分外部对照未支持相同输入模式。读多层、缓存和投影仍付费，不能把冻结参数当运行时免费。

### [WCM: A World Critic Model for Vision-Language-Action Reinforcement Learning](https://arxiv.org/html/2607.29613v1)

精确 v1 §3–5/Fig 2–3：在同历史输入下，辅助未来 latent 目标与 value head 共享时序表示；对照单帧、时序但无预测及不同历史长度。仿真 149 项与有限真实操作不能认证安全或任意控制域；该训练方式不改变 [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已区分的预测性历史信号与标量反馈接口。

### [ExtractBench: A Benchmark for Schema-Guided Enterprise Document Extraction](https://arxiv.org/html/2607.29677v1)

精确 v1 §2.4–3.4/Table 3：动态 schema 下用值匹配后再判 word box 与 page 来源，商业 VLM/Agent 与专用提取器合计 14 组比较。字级归因还受是否请求坐标与 IoU 阈值影响，完整输入、超长文档及价格是本评估条件，不能按分数泛化所有生产抽取。

### [ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding](https://arxiv.org/html/2607.28751v1)

精确 v1 §3–4.4/Fig 2–3/Table 1：入口层只前向一次，中深层循环保检索寄存器，最后映射到 embedding。2B/7B 的初始化与 MMEB-V2 的单遍/生成式编码对照区分参数共享与额外串行 token；循环仍占计算，不能把作者相对生成方案倍率推广到 ANN 端到端延迟。

### [When Unlearning Fails: Reliable Data Deletion under Post-Training in Agent Networks](https://arxiv.org/html/2607.28829v1)

精确 v1 §III–VI、Table I–II 与 utility/current leakage/future regeneration/communication 对照。frozen VLA 上训练 LoRA，区分模拟中构造的无接触反事实、保留已采留存轨迹的重训和不删分支。即使没有复制待删轨迹，后续样本也可能由已看过该轨迹的旧策略产生；原样保留这些后继样本重训，未必对应当初从未接触目标的反事实。两 backbone 的 LIBERO 模拟与两 Jetson AGX 共用单机械臂的小试都不证明可擦除任意历史、隐私保证或法律合规；实网无法回到过去重新采集。Ch27 限定落地采集谱系与匹配重训参照的分责，不吸收其估计算法或从一次性残留推断未来永不再现。

### [TORUS: A Test of Rendering-Understanding Self-Coherence for Unified Audio Models](https://arxiv.org/html/2607.28896v1)

精确 v1 §3–4/Fig 2/Table 1–3：基稿是 48 套三段生成/编辑/反事实测试、432 个六选题；同一 H100 上比较五种开放统一模型与专用模块 cascade。观测的是基于题目的生成—理解一致性，既受生成质量也受理解能力与题设影响，不能从后续版本更大 benchmark 倒推 exact-v1。

### [Overcoming the Weakest-Link Effect in LLM-Driven Program Optimization via Heterogeneous Edit Recombination](https://arxiv.org/html/2607.28947v1)

精确 v1 Fig 1–5/§4.1：在优化同一程序时先做非重叠编辑提案，再以真实 evaluator 选择组合；circle packing、策略器和 AIME 中的评估目标和预算不同，不能把其中一个得分归到所有场景。动作非重叠也不保证语义无耦合；所有评价与试错均付费。

### [Evaluation-Verification Reward for Consistent Multi-Reference Image Editing](https://arxiv.org/html/2607.29025v1)

精确 v1 §3–4/Table 1–3：分项提出视觉关系、验证证据后再给 diffusion RL；与 Qwen-Image-Edit 基线、其他评价法、人类一致率及消融比，前后环境与外评主要依赖特定 API。场景一致性个别反退；照抄参考图也可提高局部分数。

### [Auto-JEPA: A Latent World Model of Continuous Intent for End-to-End Autonomous Driving](https://arxiv.org/html/2607.29031v1)

精确 v1 Fig 2–5/Table 1–4：以真实未来轨迹训练目标编码，冻结视觉底座，使用预测 latent 检索固定库并由评分、可行检查筛选；NAVSIM v2 榜单跨配置并非同协议，等面积遮挡与区域干预只说明测试条件下的敏感性，不保证自动驾驶安全或覆盖所有可行动作。

### [Federated Foundation Models Fine-Tuning with Heterogeneous Compressed Clients](https://arxiv.org/html/2607.29071v1)

精确 v1 方法与实验的 eight baselines：SVD 构造嵌套压缩子空间，组内同步 adapter，组间按结构对齐再回全模型。对齐界受子空间假定，IID/非 IID 的语言与多模态对照不覆盖真实设备在线性、长期漂移或任意网络异质。聚合、重建、置信传递仍付费。

### [A Frozen Pixel-Space Diffusion Model Can Guide Itself with Its Own Samples](https://arxiv.org/html/2607.29122v1)

精确 v1 §3–4/Fig 2–4/Table 1–5：在不重训主干下读中层低频与最终高频预测差，比较等规模真实/自生成样本与 CFG 设置。频率解释和 FID 改善不授权跨模型/数据保证，额外头、合成样本与采样处理都计成本。

### [CAGE: Certified Authorization under Typed-Return Uncertainty for Tool-Using Agents](https://arxiv.org/html/2607.29190v1)

精确 v1 §5、§6/Fig 1–4/Table 2–5 仅采用防护与验证闭包。书稿已覆盖对 typed return 做联合而非分开认证、完整中介与预算外不保，以及把可执行 policy 与代理 gate 的保证分开。真实来源记录不是可当权限规则，单次认证也不保证生产全链路安全。

### [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/html/2607.29218v1)

精确 v1 §实验设置/Table 2–5：匹配世界的 Vanilla/Mirror 对照固定种子、接口和预算；在固定模型/agent 配置下比较不同规则族与提示公开。隐藏和公开设置不是等信息，规则改动可能引入本身难度，RIE 不代表泛化效应的唯一解释。

### [Tool Specifications Matter: Uncovering and Mitigating Safety Risks in AI Agents](https://arxiv.org/html/2607.29254v1)

精确 v1 Fig 1–4/Table 1–4：比较同一基础模型和请求的对话与工具模式安全判断，再保持实际执行接口不变另做判断；受控对照与多个基线支持对工具格式变化单独复测。仅采用防护侧含义，不复述攻击构造，不把模型自评作为凭证或称覆盖真实环境。

### [Language Models Agree With Each Other, Not With Readers](https://arxiv.org/html/2607.29274v1)

精确 v1 Table 1–3：自然读者 highlight 与匹配数量/句长/深度的 null 各自校准；不同模型家族、国别和尺寸仍可高度一致。标记者与模型的产出/截断协议不同，绝对倍数受操作影响；不能据此认定所有多模型评委必然相关。与同作者 [2607.27739v1](https://arxiv.org/abs/2607.27739v1) 的 120 篇自然高亮语料量级相同，不将二者算作独立复现或合并统计。前者问模型压缩保留的句子相对同长度/深度邻句是否富集人类共同标注；本篇问同预算下模型之间的成对重合是否比互相独立的人类读者更高。共享人类显著性信号与模型选择过度集中可以同时成立，两个论文版本与具体评价命题不同，不作重复事件。

### [MAGA: Multi-Platform Self-Fusion of GUI Agents via Structured Action Distillation](https://arxiv.org/html/2607.29320v1)

精确 v1 §3–4/T1–3/Fig 3–4：对照参数合并与标准 OPD，将动作字段和训练期 teacher 提示单独消融；MobileWorld/OSWorld/WebVoyager 的执行命令分布不同。实际动作受环境状态和参数约束，训练评分不充当执行许可，域外泛化与教师成本未证明。

### [Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings](https://arxiv.org/html/2607.29402v1)

精确 v1 方法与 Table III：同 naive RAG、HyDE 比六数据集和多个 top-k，区分取回原片段与用于接近查询的索引键。省在线生成不等总费减少；嵌入、离线问法刷新、索引空间与未命中切片仍付费，保原文核验。

### [Evidence-Type Competition: When Can Interventional Data Teach Language Models Causal Direction?](https://arxiv.org/html/2607.29484v1)

精确 v1 §5/T1–4：固定 50 个已知因果分布的合成世界，对照 observation-only/混合/干预片段、重复种子和更大规模；去除误导性观察内容可恢复部分效应，CLadder 外部对照仍对效应方向偏置。真实外域未识别全部机制，受控反证不能推任意因果能力。

### [FibVLA: An Efficient Temporal Vision-Language-Action Model with Fibonacci Sampling](https://arxiv.org/html/2607.29596v1)

精确 v1 §3–4/Table 1–4：视觉与本体状态用分层采样，控制动作再按实际回传安排重规划。LIBERO、SimplerEnv、MIKASA-Robo 与作者实机条件不是同一数据分布；稀疏读取仍可能错过短关键事件，重规划和传感器前馈开销都需计量。

### [The Parts Are Greater Than the Sum: Automated Task Sequencing for Efficient Training of Multi-Policy LLMs](https://arxiv.org/html/2607.29601v1)

精确 v1 §4/Table 1–5：通过可训练容量固定的双 QLoRA，把任务顺序、分组和有效 rank 各自消融；优化干扰缓解不等消除遗忘，尤其不能把 TRACE 的分组迁往新域。task compatibility 估计、多个 adapter 和服务时路由都需要额外预算。

### [Token-Level Diagnosis of Sycophancy in LLMs with Attribution-Guided Steering](https://arxiv.org/html/2607.28906v1)

精确 v1 §3–5/Fig 2–5/T1、首 token 控制：五个 8B 模型与 30 项配置中比较权威线索、问题和顺序，区分 attribution 关联与受控方向干预。挑最佳结果不是固定线上配置，IG 依赖多次模型计算；不把内部定位当因果证明或安全保证。

### [PARALLEL: A Prefrontal-Aligned Reinforcement inspired Approach for Language-Model Learning under Explicit Limits](https://arxiv.org/html/2607.28982v1)

精确 v1 Fig 1/Table 1–5：对照 Frozen/Full 及匹配更新质量的选择基线，分析流式时间与 GPU 能源；基准含三推理、两摘要，多底座对照只在 ARC 三 seed。控制器训练及反馈前向并非免费，也没有足够不同部署流支持长期性质。

### [CAER: Conflict-Aware Evidence Routing with Dual Prefix Experts for Multimodal Large Language Models](https://arxiv.org/html/2607.28991v1)

精确 v1 Fig 2/Table 3–6：实验比较提示、LoRA 和原底座；MMMC 维持分割，AgriConflict 按案例隔离，后者只记录二值输出。两种评估与子集标签定义不是一般事实、未知或矛盾的最终授权。

### [Outcome-Guided Distillation: A Teacher-Student Framework to Advance VLM Reasoning in Autonomous Driving](https://arxiv.org/html/2607.29052v1)

精确 v1 Fig 1–2/Table 1–3/§4：贡献不是 Waymo 排名，而是训练时用可验证 waypoint 约束教师解释、部署时不需该特权输入，学生解释交独立数值 decoder；Waymo 比较有 8B 直接回归和 78B 标准解释等，但未在同一 8B teacher/student 合约下隔开反思监督与 decoder 贡献。两张 A6000 的延迟只限定作者试验，不把特权信息当部署输入或把解释当真实因果。

### [Harnessing the Wisdom of LLM Crowds through Complementarity-Driven Iterative Collaboration](https://arxiv.org/html/2607.29087v1)

精确 v1 §3–4.3/Table 2–3：十四与三十 B 的两个本地模型群在四个任务域对比路由、单模型及聚合，前置匹配和后置收益代理分别消融。自身反思与评估可能共享误差；定价按约定估算，实际工具预算和算力不可直接对齐。

### [Knowing When to Quit: Diagnosing and Training LLMs to Abort Futile Reasoning](https://arxiv.org/html/2607.29211v1)

精确 v1 §3.1/4.3/5.3–5.4/Table 1：受控难度的 Countdown 分离可解/不可解及能力不足，比较拒绝提示、训练后问答与能力损伤；失败轨迹转换拒绝监督只在训练，测试难度和拒绝金标准不等开放环境可靠决策。

### [Role-Break in Attention Heads: Understanding and Detecting Hallucinations in VLMs](https://arxiv.org/html/2607.29412v1)

精确 v1 实验设置/Fig 2–5/Table 1：COCO-500 与辨别协议的头读数分来源，在两底座做角色干预/扰动诊断、六 VLM 补检测。头级统计与标签、层位、问答协议共变，告警模型的 AUROC 不等可验证的实际内容或预防任意幻觉。

### [ModelEquivBench: Certifying Multi-Relational Evaluation of LLM-Generated Optimization Models](https://arxiv.org/html/2607.29431v1)

精确 v1 §5/Table 1–4：冻结一次生成不修复协议，原类型对照区分模型可运行、可行集关系与不可定义/材料缺失；三个快照的 API 失败单列不记模型语义错误。声明 universe 与关系证书只覆盖其子类，不能将局部否定/不可比混成总正确率。

### [Know It, Act on It: Investigating Memory Utilization in LLM Personalization](https://arxiv.org/html/2607.29433v1)

精确 v1 Fig 2/Table 1–2/Limit：16 种系统、三种偏好表达方式对照相同 Know 与 Act，但 native long-context 基线存在 reader 差异，归因只在选定的 Mem0 子集。Ch77 的读回不替授权仍成立，不从合成偏好问法认证真实长期行为。

### [Beyond Retrieval: Analytic Memory for Multimodal Agents](https://arxiv.org/html/2607.29440v1)

精确 v1 §4.1–4.3/Table 1–3：对比 retrieval / analytic 读取及多种记忆系统，MemEye/MemGallery 目标变化需要可追溯证据，不能把统计工具输出自动视作权威事实；源信号构造、工具调用与 reader 费用不被局部准确率抵消。

### [Self-Play Meets Skill Evolution: Self-Evolving Search Agents that Pose, Solve, and Remember](https://arxiv.org/html/2607.29468v1)

精确 v1 Fig 2/Table 1–4：固定同器搜索策略，分别比较无记忆训练、训练有记忆但部署关闭及保留读取，3,125 个留出问答与两模型家族。离线技能抽取、题目合成和训练人口变化共同存在，不将推理关闭后的差额当单独因果证明或通用自进化保证。

### [Safe Vision Language Action Models via Barrier Enhanced Flow Matching](https://arxiv.org/html/2607.29569v1)

精确 v1 §II–III/Theorems 2–4/Table I–II：作用对象是声明安全集内的有限 action chunk，且条件依赖良态障碍函数、状态空间、起点与可行求解；两操作平台与有界二维测试只校验特定方案。Theorem 2 Eq.8–9 的端点记法影响对界的解读，这里不采用原式证明或数值保证。实际传感、闭环跟踪、执行扰动以及规划到动作的时间余量另验，不能拿生成分布界认证物理安全。

### [CodeShrink: Adaptive Visual Compression for Efficient Multimodal Code Understanding](https://arxiv.org/html/2607.29637v1)

精确 v1 方法和实验设置：压紧渲染时仍用结构符号保约束，再以训练期预计算反馈和运行期视觉选择做压缩。QA、clone detection、completion 有限对照；精确 whitespace、格式与执行语义受渲染/剪选影响，预计算、图像编码与快测之外的净成本未普证。
