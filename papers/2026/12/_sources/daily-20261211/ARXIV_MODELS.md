# arXiv：模型、学习、多模态与 Agent — Daily 2026-12-11

## 入口与日期

- 北京时间 2026-12-10；本日止于官方 12-10 期次 New / Cross / Replacement 末端。[CL](https://arxiv.org/list/cs.CL/new) 55/42/58，[LG](https://arxiv.org/list/cs.LG/new) 125/104/159，[AI](https://arxiv.org/list/cs.AI/new) 100/155/151，[CV](https://arxiv.org/list/cs.CV/new) 203/40/135，[RO](https://arxiv.org/list/cs.RO/new) 80/27/42。原列表计数含交叉／重复，不是读过的摘要数。按架构与推理（attention、循环深度、扩散选点、上下文状态）、学习（重采样、蒸馏、数据配比）、生成与行动（世界模型、VLA、时序反馈）、Agent（evidence access、harness、测量/授权）做主题查询和相关标题补检；对接近边界项读完整摘要，再按拟支持的命题核精确正文。系统交叉交给[系统记录](ARXIV_SYSTEMS.md)归并，不重复计分。
- [公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)配合 New/Cross 的家族归属；不以提交日或发布时间字段的 UTC 日期直接入选。非主分类补录仍要看主归属或最早合格原件。譬如 [Async Attention](https://arxiv.org/abs/2612.13771v1) 12-03 提交但本次 LG New，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2612.13771) 注册落 12-10；既有或另源早稿若出现，只局部核对。Replacement 不重新计算家族分数。

## 已核的选择与证据

| 材料 | 项目增量与审阅分 | 精确版本证据及边界 |
| --- | --- | --- |
| [Async Attention](https://arxiv.org/html/2612.13771v1) | 让后续 token 消费较早的 attention 结果，使访 KV 的依赖退出当前 decode 关键路径；3+2+2=7；Ch17 | §§3.1–3.6 将同步层依赖改写为跨步缓冲，GPU 上可并行或跨相邻 token 合批，也可卸载 CPU 稀疏检索。同一 token 的结果不能原样延后替换既有权重：需要按新架构训练，并复核层选择、采用迟到结果的质量和 CPU/OFFLOAD 预算。§4 B200/双 EPYC 下有实测与分析模型两类读数，核心结论是 attention 子路径、不是线上 E2E；不加速 prefill、索引、序列并行训练，未建多租户结论。 |
| [SeaMem](https://arxiv.org/html/2612.13756v1) | 用原记录 scope 区分可循线索与不可见漏证据，而非只扩大向量召回；2+2+2=6；Ch77 | Fig 2–3 预划 Owner 为只读证据域，Planner 追踪显式跨域线索，无线索时用固定范围扫描补洞；记录不被摘要替代。Tables 2–5 同 backbone/题目对比原历史、RAG、消融，优势主要在事实合并任务，未证明对开放记忆全面胜出；scope 划分及分配仍费构建与读预算。 |
| [Which Way Does the Bias Go?](https://arxiv.org/html/2612.14065v1) | 二元奖励下不能从 rollout 的 prompt 保留直方图推断更新偏差；3+2+3=8；Ch33 | Methods 与 Implied objectives：在当前策略独立生成、组均值中心化且动态补采样的假设下，非同奖组的保留概率与其条件梯度相乘，原估计器只差全局系数；不等价于宣称原估计器无偏。Stopped-sum 等正负均出现并使用可预测 baseline，无 cap 的对应目标是 `logit(p)-p`；有限 cap 弱化极端任务，避免无界成本。Qwen2.5-Math-1.5B 等 rollout 预算和固定组消融显示 baseline 本身贡献不小；不能推广到任意奖励或 replay。 |
| [Improving the Improver](https://arxiv.org/html/2612.14010v1) | 固定初始 harness、基座及预算逐代重测改进者，排除更强继承对象造成的“递归改进”假象；3+2+2=7；Ch81 | §3.4/§5 将 creator 从共享的起点再派生 executor，和只看长期继承 executor 的终点分数分别计；三组搜索任务与三基座中可过起点但跨代不稳定。关键限制是网站任务及可编辑 harness 选择；不外推其它任务不存在递归增益。 |
| [Learning to Share, Not to Reason](https://arxiv.org/html/2612.15369v1) | 隐藏事实协作把“事实送到人”与“给定事实还能否正确推理”分开验；3+2+2=7；Ch82 | §§3–5/附录 B：4B + LoRA，两条独立训练谱系、四代，按可用事实量分解群体命中；同域 hidden-profile 小题上读到事实的分布持续变，固定事实量的准确率未检出同样变化。旧轨迹训练对照主要丢失传播表现；不要将分层相关当固定事实身份的因果，更不能认定任意 agent 的推理不变。 |
| [The Factorization Was the Circuit](https://arxiv.org/html/2612.14046v1) | 频段既是测量，也可单独干预对应 CRT 分支，检验可分解算法而非相关 probe；2+2+2=6；Ch5 | §§3–6 在 25 个单层无 LN 小 Transformer 的模幂任务验证：残数流在 MLP 分开、unembedding 合成，对预期频带消融和旋转得到可预测的局部作用。仅此可算数设置，不能由频谱读数推出任意语言任务机制。普通方法检查止于干预与对照。 |
| [From Coupling to Adaptation](https://arxiv.org/html/2612.14222v1) | 固定生成前缀再换“揭哪些位置”和“位置上填什么”的两部分，选点策略不再默认跨模型通用；2+2+2=6；Ch20 | Table 1–2 / Fig 2–3：6 schedulers、3 masked diffusion LMs、4任务、多个步数下名次不稳定；语法用真值误差验证代理，真实任务比较共享轨迹的机制干预。先读少数轨迹再择一仍会花预算，结果限测试任务和最多 512 生成 token，不是 factuality 指标。 |
| [Variance-Aware Sequence Policy Optimization](https://arxiv.org/html/2612.14253v1) | 同一组 policy-ratio 的离散程度可分别控制正／负优势的裁剪，不把所有视觉题同幅裁剪；2+1+2=5；Ch33 | Method 1–3 与 Ablations：按组估计 ratio dispersion，高方差时放宽正优势上限并收窄负优势侧的裁剪宽度；在 Qwen3-VL 2B/8B 数学视觉任务对静态 GRPO/DAPO/GSPO 做配置比较。估计器噪声和裁剪超参本身有成本，未证明离散程度等同可解难度或普适安全界。 |
| [ReaDMi](https://arxiv.org/html/2612.14277v1) | 推理 SFT 的领域／长度混合可按任务联合搜索，不应套同一份长链率；2+2+2=6；Ch27 | §4 Tables 1–3 / Fig 4：离散属性因子化、代理训练后回归验证 loss、面向目标选配比；在 OpenThoughts-3/Qwen 7B→14B/32B 有部分迁移，回归需要大量代理训练与可靠 tag；不支持任一新数据源或评估集的最佳全局配方。 |
| [AtFree](https://arxiv.org/html/2612.14279v1) | 把证据选择移到目标模型 prefill 前，CPU budget 和被删原文是新约束；2+2+2=6；Ch43 | §3 Fig 2–3/Table 2–3：先高召回 chunk 池，再根据已选证据选互补 span 并按原序送入模型；对同质量区间报告 E2E TTFT（含 CPU），另外测试固定 token budget 消融。依赖证据局部性、任务不需要逐字完整原文，不等同 KV pruning 或跨负载 SLA。 |
| [Direct Mixture Optimization](https://arxiv.org/html/2612.14712v1) | 随机退出的预测分布是深度条件预测的混合，训练应区分混合似然与各深度 CE 平均；3+2+3=8；Ch17 | Fig 1、Tables 1–3 与确切 cache completion：混合似然对目标 token 概率先求和再取负对数，不是先各取负对数再加权；浅层抽样退出后异步补齐历次 KV 才保原分布，提前复用近似不保证一致。80M/135M 两类小模型对照支持目标差别，未证明大规模与通用调度性能。 |
| [Scaling Latent Width](https://arxiv.org/html/2612.14915v1) | 把多假设存在并行的潜状态而不是共享相同轨迹；非单调搜索和单调任务出现相反边界；2+2+2=6；Ch17 | §§3–5 Tables 2–3/Fig 3：共享块更新隔离 slots，跨 slot workspace 才通信，局部读出求解。小型合成 CSP 同算力分布下可优于加深；PathStar 能用单轨持续推进时增加 slots 可能塌到同态，不能外推通用 CoT 或线上成本。 |
| [CoPE](https://arxiv.org/html/2612.14972v1) | 剪枝目标随已压缩上游和同算子的配对投影改变，不能各层都复原其独立局部输入；2+2+2=6；Ch49 | Tables 1–3 与局限：dense/逐步剪枝双流估残差，先剪配对一端后给另一端改目标与曲率；用同稀疏率 OPT/LLaMA 和三 solver 对照校准输出损失。QK 用未 mask 的 softmax 前代理、校准增量成本非零；未实测相同引擎服务加速。 |
| [Rule-Constrained On-Policy Distillation](https://arxiv.org/html/2612.15222v1) | 当老师的总判断和自己指定的规则冲突，先投影软目标而非直接蒸馏全部概率；2+2+2=6；Ch29 | Fig 2–3/Table 3 区分直接混标签、全都预测规则与只修冲突的投影；训练时教师另作规则探针，服务时 student 看原题；多 seed 三任务的结果不保证规则正确、解释可靠或安全授权。 |
| [Let's Fail Step by Step](https://arxiv.org/html/2612.15491v1) | 可用同一老师的可靠负向引导构建对比信号，先验真负向样本确实更坏；2+2+2=6；Ch29 | §2–4：base teacher 与负向变体的 log-prob 差替代额外任务 RL 老师，学生仍做优化。数学任务与引导消融只支持局部好处，SSR 关联收敛胜率有 margin、支持集/KL 假设；推理误差与可靠性需分别测。 |
| [ANIMACT](https://arxiv.org/html/2612.13992v1) | 把角色出现、身份维持和“谁对谁做了动作”作为不同验收轴；2+2+2=6；Ch24 | §§2–4：同故事六系统与人工角色／交互标注对读，多参考下出现不等于绑定保持；AI judge 聚合层与单样本一致性差异明显，不能替代人工逐条验收，不把对特定动画风格的排名推广。 |
| [Physical-Action Distillation](https://arxiv.org/html/2612.14407v1) | 跨 VLA 老师蒸馏先对齐物理控制量，不在两份归一化坐标直接配 velocity；3+2+2=7；Ch26 | §§3.2–3.3/§4：在混合访问分布查老师实际动作，由 student 自己定义坐标和 flow target；相同行为策略在不同归一化中中间向量不同。LIBERO-Long 和表 2 转移条件下有效，需执行口径/自由度与时序可对齐，并另用通用 demo 保旧能力；非安全验证或任意机器人迁移。 |
| [Retained-output streaming evaluation](https://arxiv.org/html/2612.14412v1) | 按同一视频时间轴分测“生成文本留在状态后怎样影响下一次读图”与“输出叙述质量”；2+2+2=6；Ch23 | §§3–5：临时 probe 后恢复查询前状态，和原始叙述不交叉写入；同 token 的人工 transcript 对照排除文本量唯一解释，ROCD 限制过度依赖 retained output 的候选。只测试 COIN 与选定 streaming 模型，不等同真实世界记忆擦除。 |
| [BRIDGE](https://arxiv.org/html/2612.14355v1) | 用动作重建训练 VLA 消费示范内的观察与指令，不只复制示范动作；2+2+2=6；Ch26 | §§3–5：DARE 禁掉对目标动作 token 的直接读取；保留 query，依次破坏示范观察、指令、动作，同任务划分比较适配新任务。比参数微调少单任务更新，但在线要提供可用演示，识别绑定不证明通用闭环安全。 |
| [PAD-WAM](https://arxiv.org/html/2612.14844v1) | 把是否预测未来定为动作之前的受预算路由，而不是每块都买一次仿真；2+2+2=6；Ch25 | §§3–4：按当前特征先分 predictive/direct，混合轨迹共用回报并由 predictive 蒸馏 direct；和 always-predict Fast-WAM-IDM 比验证延迟与同框架成功率。门控可因视野或新任务误开误关；模拟和两实物场景不等安全控制结论。 |
| [DAGR-WAM](https://arxiv.org/html/2612.14879v1) | 分阶段解除 action 梯度，不等价于冻结整个视觉 backbone 后再解冻；2+2+2=6；Ch26 | §§3、5–6：早期视觉预测仍可适应环境，阻止 action loss 改 backbone，但允许训练 action policy；再放开 joint。与完全冻结、缩放和 ramp 的对照显示时序重要；结果限多项 ImageWAM 实验，不能指定所有 WAM 的固定等待步数。 |
| [Lend Me Your Hands](https://arxiv.org/html/2612.15069v1) | 用相同预训练样本与后训练协议把来源效应与数据规模分开；2+2+2=6；Ch26 | §§3–5：对照动作参考系、手到机器人关节监督、仅视频及相机因素，然后按相同样本数对比人类第一视角和 robot pretrain；双方都接同类机器人后训练，不能写成无需机器人数据。耗时、样本与小时不能互换。 |
| [Atom-0.5](https://arxiv.org/html/2612.15177v1) | 当前画面不足以判定子任务进度时，历史观测附子任务并以倒带监督破除时间位置捷径；2+2+2=6；Ch26 | §§4–6：持续训练混合历史数据；独立视频/动作专家以 masked joint attention 交换；显式历史记忆与 Progress Head/动作分支的神经历史分开，倒带仅监督进度。模拟和部分真机差异受数据筛选/训练整体组合影响，倒带不是环境真正可逆，进度估计不就是可授权动作。 |
| [DejaWorld](https://arxiv.org/html/2612.15199v1) | 同一数值动作跨相机与控制接口语义不同，先以当前装置的动作—观察例子校准预测；3+2+2=7；Ch25 | §§3–4 学会选择与查询有关的 grounding 片段，部署积累后仅改变输入上下文；视觉策略用预测比较候选动作，并不是控制器绕过实时观测。数据相关性与反馈延迟仍限制到新具身环境，不能由预测好推断控制安全。 |
| [Steer-S1](https://arxiv.org/html/2612.15277v1) | 开放任务理解和低层快速执行之间增加可测量的子任务／目标／路径接口；2+2+2=6；Ch26 | §§3.1–3.5/§4：用指令、框及末端路径把异构 demo 对齐，VLM 只供 guidance、WAM 联合预测轨迹及进度并执行。和直接 VLM 控制有指标对照，但需检查指导错误、规划时延和失败恢复，局部真机不证明任意环境。 |
| [WorldScape 3.0](https://arxiv.org/html/2612.15307v1) | 他人或不同视角共享环境时，把确定性仿真的状态所有权和神经渲染的视图分开；2+2+2=6；Ch25 | §§3–5：可版本化白盒场景更新守门，统一 simulation 底层状态，视图并行渲染。演示与系统链路只证明可做的一类场景；没有开放世界物理一致性和交易语义保证，不把视频像真当编辑生效。 |
| [OPSDM](https://arxiv.org/html/2612.14993v1) | 记忆写入的监督随 student 已经写了什么变化，不能反复蒸馏陈旧 prefix；2+2+2=6；Ch77 | Method: Online Student Replay/Privileged Information：离线 teacher 利用历史冲突与后续问题合成逐 chunk 反馈；训练以 student 当前 causal prefix 回放。对照个性化记忆集合，后续真查询在部署不可见、训练回放有额外预算，不等于线上有未来信息。 |
| [SearchEvo](https://arxiv.org/html/2612.15230v1) | 把评估 gateway/judge 锁住并记录单层编辑，从而排除靠改判分赢分；2+2+2=6；Ch81 | §§4–6：只在练习题改 harness 执行层，逐个改动、验证门和账本；冻结基座与不更换 harness 迁移检验相结合。开放搜索 benchmark 的对比仍受实际网站、预算、judge 可复现性限制，不能说明逐代改进者能力提高。 |
| [HarnessWorld](https://arxiv.org/html/2612.15249v1) | 学到的编辑效果用于排序多步候选，提交仍要求真实执行，模型不会自己授予验收；2+2+2=6；Ch81 | §§3.2–3.4/§4：模拟后续编辑路径，但只实测首编辑，按真实接受／拒绝轨迹更新预测器。AppWorld 与 ScienceWorld 是 harness 编辑实验环境，结论不是 AI for Science 应用进展；历史分布变化及漏探索是真实限制，GPU 小时收益不能脱离整链路配置。 |
| [EvoHint](https://arxiv.org/html/2612.15347v1) | 改的是条件建议的训练对象与更新节奏，不把旧提示词当长期正确监督；2+2+2=6；Ch32 | §§3–5：从同题 fresh rollouts 回传给生成器，提示记忆按结果更新，agent 与生成器交替学习。对照去掉记忆/不看尝试，仍消耗多轮 rollouts 并依赖局部奖励，不能宣称线上自动验证或普遍泛化。 |

## 其他完成的定点审阅

| 材料 | 项目增量与审阅分 | 精确版本证据及边界 |
| --- | --- | --- |
| [EgoExoWM](https://arxiv.org/html/2612.13857v1) | 将可建模的自身动力学与需要学习的环境交互解耦；2+2+2=6；Ch25 | §3–4：显式 ego model 预测控制后的本体状态，交互模型以其为条件，MPC 消费两者的预测；OGBench Cube/Scene 和控制器变化对照支持该设备下的划分。不保证复杂本体可由小模型准确描述，也不免部署时的环境状态误差。 |
| [Speculative Rendering](https://arxiv.org/html/2612.13933v1) | 并行猜下一环境状态并重用渲染，提交仍由实际状态验证；2+2+2=6；Ch25 | §§3–4/Fig 5 旧路径逐步 planner→render 串行；新路径先渲染、实态偏差超过阈值改回原路径。WorldEngine/AutoVLA 作者实验区分延迟和策略回报；不是像素严格等价，剧烈动作／长期外推时回退增多，也不授真实驾驶安全。 |
| [RubricShift](https://arxiv.org/html/2612.14003v1) | 让生成结果帮助发现漏测需求，却不能用同一批输出验收新 rubric 的泛化；2+2+2=6；Ch66 | §§2–4 限同一任务输出盲 rubric 后加 criteria，观察人工最终排序多是打破平手。没有花相同时间但保持盲态的人工补写对照；看过的 A/B 上的改进要与未见的样本 C 分开，C 不是新提示。 |
| [DEC-MEM](https://arxiv.org/html/2612.14007v1) | 失败运行的想法和失败根因写为两个对象，避免执行错误造成有效候选永久弃用；2+2+2=6；Ch77 | §§4–5 用有限 counterfactual probes 产生可追查的原因才写、读取时恢复疑似混杂项；对照的是机器学习工程 Agent 记忆机制，不把定位标签视作正式因果证明。额外试验消耗预算，失败归因和再试条件仍需外部验证。 |
| [QUASAR](https://arxiv.org/html/2612.14231v1) | 稀疏视频注意力在同一分母下精算关键块、估计剩余块，而非直接丢所有低分块；2+2+2=6；Ch24 | §3.1–3.3 与对照：按当前 query 选块、用 K/V 摘要恢复近似贡献；条件候选域未涵盖的块不受“默认恢复”保护。Wan 等工作点有局部质量／成本比较，误差界仍依赖统计离散和近似质量，不授所有 mask 或视频分布。 |
| [How Many Failures Make a Problem Hard?](https://arxiv.org/html/2612.14233v1) | 难题筛选按生成预算与新抽样的残余成功率定义，而不是参考模型只失败过一次；3+2+2=7；Ch66 | §§2–4：残余成功率等同 pass 曲线的离散 hazard；对同温度、输出预算和独立 attempts 复验，缩短筛选生成长度会放过预算增加后变易的题。规则必须随模型/题池重标定，小目标受罕见可解题与截断影响；不提供普适尝试数。 |
| [Remit](https://arxiv.org/html/2612.14628v1) | 用显式适用义务区分无规则可用与只是没有读到规则；2+2+2=6；Ch79 | §§III–V：静态分析/人工复核对技能交互和规则建立 evidence links，“不受管”要求每条已提取规则均不适用。20 个技能阅答评价不证明模型抽取完整，手工建模用例不保证真实 runtime 安全。 |
| [Finite-Sample Limits of Clone-Invariant AI Evaluation](https://arxiv.org/html/2612.14727v1) | 无噪完整 payoff 矩阵的克隆不变性，不自动保证有限采样榜单估计稳健；3+2+2=7；Ch66 | §3 三固定模型也有非一致连续情形；§4 划分同一真实对战日志为 disjoint aliases 检验评级敏感性。限制是采样条件、相似博弈和低信噪；不把 Elo 解释成普遍稳健，不等同证明所有评级失效。 |
| [A2SI](https://arxiv.org/html/2612.14773v1) | 外部效果的权威回证需由应用提供，跨轮 runtime 保 intent identity 而非把成功等同于返回 OK；2+2+2=6；Ch78 | §§3–5 API Provider/ledger/admission/readback 分工；六应用的可用性和受控故障证据，完整控制面拒绝任务带来明确成本。孤立脚本并非等价事务；不保证未适配资源、并发编辑和所有未知结果。仅防御视角。 |
| [CATCH](https://arxiv.org/html/2612.15367v1) | 晚来查询前先提交什么仍可读取，成对反事实把留存、找出和状态转行动三个失败面分开；3+2+2=7；Ch77 | The CATCH-Compose Construct / Access Envelopes：成对改变一份必要事件，两个变体的状态和动作都对才计分；晚来查询和访问权限是比较条件，不把预知 query 后原文检索和纯压缩混合。局部任务材料及来源分层，不证明所有在线工具行动。 |

## 重要修订：只看受影响判断

| 材料 | 本窗增量 | 精确版本与当前证据边界 |
| --- | --- | --- |
| [MASED v2](https://arxiv.org/html/2601.03500v2) | 重写基于视觉结构扰动的 evidence decoding，不把对比支路全称相同干预；Ch23 | §3–4 读取多尺度结构对比与特定 VLM 的 hallucination 对照，负支路削弱结构可能同时删真实细节；证据限视觉判别/对象评估集。 |
| [Annotator Disagreement v3](https://arxiv.org/html/2604.26360v3) | 纠正目标层惩罚与决策时过滤的可替代性、收敛主张；Ch31 | §§4–5 与预注册回归：传播进 Bellman backup 才让早前的状态重估未来陷阱；决策层过滤只改当前动作。在有信息量的模型上能成立，预注册有失败、实际比较中加权收益未达可检条件，旧 MuJoCo 移除。不是通用 RLHF 安全。 |
| [ContactFlow v2](https://arxiv.org/html/2607.26579v2) | 增加跨具身留出数据和基线，把“视频预测表征”与“可用于行动选择”拆开核；Ch25 | §§3.2/4.1–4.2 接触／物体权重表征及 OSCAR、ATI 等对照，新增 ContactFlow-335K、留出与动作 rank；不把接触描述当具身无关执行接口或长期真实控制保证。 |
| [ViLFlow v2](https://arxiv.org/html/2611.24240v2) | 新增较大图像 captioning 与视觉反馈消融，分离模型从图像获得的 grounding 与仅改变文本读出；Ch24 | §§4.5/5.2 动态视觉条件、text feedback 与 retrieval-based draft 分开验证，受限模型、任务与长度；并行 latent 不直接等同自回归同分布。 |
| [Two Pitfalls of Block-Replacement Search v3](https://arxiv.org/html/2611.35558v3) | 相同候选池信号可能选好，但更大模型搜集候选的坏代理能先删掉好结构；Ch49 | §§4.4–4.6 与 Tables 6/8：Llama-3.2-3B 预注册、较大模型对照及 clipped surrogate 分开考察池生成和池内排名。不同超参或指标相近并不证明同预算可选到同解，不能把寻找候选的缩池损失归给终选。 |
| [Acceptance Rules in Local-First Prompt-Evolution v3](https://arxiv.org/html/2611.40944v3) | 增加验证器故障不对称与低检验力的接受/回退边界；Ch81 | §4 与 §6 预注册对照：同 fixture 配对可帮助对比，candidate-only 故障可造成反向结论；异质任务中严格逐轮统计门可能拒绝真实但不均匀改进。小样本本地实验与充分条件不能充自动上线许可。 |
| [Newer Is Not Always Better v2](https://arxiv.org/html/2612.11735v2) | 实盘检查点扩展：一阶与二阶历史的配对要验其相对覆盖，一阶更新不单调更近更好；Ch35 | §§2–5/Table 1/Fig 6：固定权重／时钟对照历史错配，另用原生 OLMo-2 1B/7B 真实写盘及反复恢复验证保 v 重建 m 的局部代价；闭环损失不由一步共享梯度界推出，不能用短程 NLL 代训练轨迹或所有优化器。 |


## 排除与去重

- [Pokee-Isaac 28B](https://arxiv.org/html/2612.13717v1) 的 arXiv v1 是本窗公告；但 8 月公开的[作者原始技术报告](https://console.pokee.ai/pokee-isaac-28b-v0-technical-report.pdf) pp. 4、12 与本版 Tables 1、8 的核心 10M RULER／单 B200 数据相同，[官方模型页](https://console.pokee.ai/model)亦把 9 月的 v0.1 分开。本次不因注册改写首公开日期；§6.1 的端侧对比未给出足以拆分设备、配置与负载的证据，不另立候选。只留原件线索，不确定 8 月首发的精确日期。

- [2605.11570v2](https://arxiv.org/abs/2605.11570v2) 官方 cs.LG 12-10 Replacement，作者撤回（12-09 UTC 提交）；不评分、不纳候选。旧 2026-05-13 日报只撤该一项；Ch28 撤其正文绑定并保留独立方向诊断 `2510.04202v1`。两个作者指向的来源不因撤回说明自动采用。
- `2612.11203v3` 官方撤回，原因涉及污染疑虑及标题；不评分、不纳候选，未见当前 Daily 或 Books 对应绑定；[原件](https://arxiv.org/abs/2612.11203v3)。
- `2612.13754v1` 以具体健康领域词关联记分，直接问法与词联想虽不同，但未形成可迁移的模型内机制或新的通用评价契约；`2612.13757v1` 属单地区表格风险预测；`2612.15190v1` 是低资源语种合成／回译 recipe，未改变通用数据机制；`2612.15417v1` 对应科学场仅限单变量二维物理场，未扩出通用多模态系统设计。
- `2612.13750v1` 的一文摘要转写和 error code 保留对企业检索有用，但收益集中于在既有 BM25 增添摘要，未建立跨领域的条件或模型/系统的新机制。
- GAIT 2612.14080v1 跨分片只作同一证据；会话层防御评价归 Ch66，采用[系统分片](ARXIV_SYSTEMS.md#首发证据agent检索与评价)，不重复评分或更换家族 owner。
- CodecSight v5 以同 retained 视觉 token 的对照及同重用决策的执行消融定点检查，统一 owner Ch43；[系统侧记录](ARXIV_SYSTEMS.md#本窗修订与反证不重复评分)合并使用，只列一次。
- [HSA v2](https://arxiv.org/html/2612.06911v2) Replacement 未重列：定点检查 §4.4–4.6 的旧值/缺字段、故障恢复与四个外部基准，[v1](https://arxiv.org/html/2612.06911v1) 已有这些可采用判断；本窗无已核明改变它们的增量，不称全稿相同。
- `2612.14550v1` 是法律 RAG 任务的已有检索路由重组；`2612.14710v1` 属项目暂缓的化学推理；`2612.14847v1` 的人群公平审计限任务组，未给出新的 VLA 控制机制；`2612.14899v1` 的四足地形切换属于专用控制系统，非通用多模态 World Model；`2612.15351v1` 属具体控制策略后训练，未能从题摘确认可迁移 LLM/VLA 机制增量。
