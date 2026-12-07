# Eight complete model/control/planning proposals

Not SAVE/POST. R63/R65/R72/R73 exact gaps; necessary six elements already read/reviewed, no new Methods. Current full shoulders read: Ch25 transition/inverse-design and heterogeneous schema/UniDrive; Ch26 hierarchical flow/InDex and calibrated pixel-contact/full next image-action; Ch79 action-schema/ledger, experience bank/adapter search, strategy selection/EAGLET, NNGPT/feedback-coordinate. Background/adjacent contexts reused. Complete PRE by same sole requested.

## AW. 08108 MAC, MULTIMODAL-WORLD-MODELS

Before `生成环境也可反向开始` after full transition contract.

预测器自身的时间步还可以是一整段action chunk，而不只让controller连续执行多步：由当前state与chunk预测末state及chunk reward，再用多个chunk的value expansion减少递归模型应用。[MAC的受限分支](https://arxiv.org/html/2512.08108v1#S3)交换的是bootstrap bias、局部模型误差和调用数，不能把较长模型步等同更安全的控制horizon；从BC提出有限候选后选best也不是精确rejection sampler或所有state都在数据支持内。

较长chunk会退步，未闭合的Eq7不补通用误差界或完整算法保证。应共同绑定chunk长度/边界、transition/reward/value、数据支持与候选选择，并核全部flow、模型训练、value、搜索和真实rollout费用；减少模型递归次数不等净训练更快。支持或误差失配时，保single-step/短chunk、可信行为policy与真实反馈，不由较高return批准长程预测正确或任意离线控制。<!-- source-family:SF-2025-ARXIV-2512-08108 -->

Own note:

- `SF-2025-ARXIV-2512-08108` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR65复用；仅chunk-model/reward→value expansion gap深入。保bestN非精确拒采、Eq7/长chunk反侧与全费，不授ID/净速/长程正确；未核实现/复现。

## AX. 08931 Astra, MULTIMODAL-WORLD-MODELS

Before `行动计划与视觉生成也可共享训练目标` after full SF2609-12036 schema marker.

异构条件还可以分别投影后，在chunk级自回归视频denoise中按action类型选择gated experts，并对历史块独立加噪。[Astra的受限分支](https://arxiv.org/html/2512.08931v1#S3)让camera、robot与key等输入共享预测骨干，但各schema/模态投影和时间支持仍须保留；历史压缩与加噪不是保全全部状态，模型响应条件也不等真实反事实控制。应保存动作单位/坐标、history噪声、causal读边和expert路由，分验各动作响应与长期漂移。

原Table2与附录baseline行口径冲突不合成统一胜出，部分质量反侧和不同条件人口保留。全部视频预训/动作适配、历史编码、各块AR/denoise和独立控制回归均计费；20fps文件格式不是端到端实时生成。Schema、历史或净质量失配时，保专用条件模型、较短rollout和真实观察，不由共享expert或流畅视频批准完整world state、物理执行与实时SLO。<!-- source-family:SF-2025-ARXIV-2512-08931 -->

Own note:

- `SF-2025-ARXIV-2512-08931` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR72复用；仅chunkAR/historynoise/action-type expert gap深入。保压缩-vstate、Table2反侧与全费，20fps非realtime；未核实现/复现。

## AY. 08280 MPDiffuser, MULTIMODAL-EMBODIED-VLA

Before `从夹爪先验适配多指手时` after full hierarchical flow marker SF2607-07855.

同一horizon的轨迹还可由两份分布交替修订，而不只先选subgoal再生成低层动作：state-action planner提出行为，state-only dynamics在逐denoise过程中约束状态演化，另由ranker读取learned reward/cost挑选。[MPDiffuser的受限分支](https://arxiv.org/html/2512.08280v1#S3)把prior、动态与选择分责；有限noisy score相加不是精确product sampler，更不保证硬物理可行。无候选满足阈值时挑least-cost，也不是安全拒绝。

分布失配可过修正，ranker亦有反退；Go2并未统一跑64候选，不同warmstart/仿真协议不能当同预算。全部两模型训练与每步调用、候选生成/ranker、控制和真实回归均计费。Dynamics、cost或deadline失配时，保原planner、显式可行性检查与已验controller/停机，不由更低预测cost批准物理约束已满足或真实安全。<!-- source-family:SF-2025-ARXIV-2512-08280 -->

Own note:

- `SF-2025-ARXIV-2512-08280` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR65复用；仅同horizon双分布交替/独立ranker gap深入。保score非exact、nonefeasible/过修正、Go2/warmstart与全费；未核实现/实机复现。

## AZ. 08629 SeeControl, MULTIMODAL-EMBODIED-VLA

Before `二维动作也可以描述整段夹爪姿态` after full calibrated contact proposal marker SF2602-18374.

触屏动作也可由外部机械单点接触提交，而不通过ADB执行；此时screen pixel到机械坐标的标定、键盘anchor和接触反馈成为控制接口。[SeeControl的受限分支](https://arxiv.org/html/2512.08629v1#S3)仍从软件镜像获取screenshot，没有ADB不等没有软件观察或拥有任意手机权限。应保存画面时点/分辨率、pixel-machine变换、动作原语、真实接触与后续观察，不能用模型说“点过”替实际界面变化。

CR/SE公式与人口口径冲突不作精确效率结论，SR原分母、type动作含多次tap及有限机械失败均保留。全部视觉调用、标定/键盘制备、机械移动与等待、重试和独立任务回归计费，动作数少不等净延迟低。标定、接触或任务权限失配时，保当前真实观察、已验显式操作与人工接管，不由无ADB名称批准普遍设备泛化、隐私或物理安全。<!-- source-family:SF-2025-ARXIV-2512-08629 -->

Own note:

- `SF-2025-ARXIV-2512-08629` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR72复用；仅screenshot→calibrated mechanical contact gap深入。保softwaremirror/CRSE分母/type多tap/全费，不授任意手机权限与安全；未核硬件/代码或复现。

## BA. 08601 CO-RL, AGENT-PLANNING

Before `“计划过”也不等于“执行过”` after full action-schema marker SF2510-07091.

将组合优化的partial state压成MDP表示时，还须保证被合并状态对后续动作保持right congruence、相同reward及可行延伸，而不只共享打印特征。[受限CO-RL分析](https://arxiv.org/html/2512.08601v1#S3)区分这一表示资格、projected Bellman fixed point、真实最优值与有限采样误差；近似类中的固定点不是V*，压缩后的输入更小也不自动保最优解。

所述条件限有限deterministic horizon及明确的convex近似/收缩假设，不授一般神经DQL全局最优、所有proper随机模型无环或uniform polynomial runtime。Gamma、cover与sample精度会进入求解费用，toy有限收敛不消除这些依赖。全部状态构造、采样/批量增长、拟合与独立solver核验计费。等价或近似条件不成立时，保较完整状态、可信组合solver与显式误差界，不由MDP命名批准通用最优与净加速。<!-- source-family:SF-2025-ARXIV-2512-08601 -->

Own note:

- `SF-2025-ARXIV-2512-08601` — Daily2025-12-11补Dec10，2+1+3=6，必要原件/soleR65复用；仅state quotient/投影固定点/采样费用分责gap深入。保有限deterministic/convex收缩/gamma-cover预算，不采神经DQL/统一多项式保证；未核代码/复现。

## BB. 08609 CogMCTS, AGENT-PLANNING

Before `搜索得到的同前缀候选` after complete SF2602-04248 experience-bank paragraph.

经验还可分成探索与利用两条消费路径：保存正负经验，引导不同类型的扩展，再从elite pool选择继续改写的候选。[CogMCTS的受限分支](https://arxiv.org/html/2512.08609v1#S3)让失败记录影响搜索而非仅淘汰节点，但经验归纳与候选评分仍依赖当前任务、模型和solver，不能把两轮best值变化当经验正确或独立因果。策略、候选谱系、正负记录与评估预算须共同保存。

1000次evaluation不是全部LLM/solver调用，小训练人口、TSP20和OR-tools较强的反侧均限制泛化；候选更多样也不保证有更优可行解。所有生成/变异、经验归纳、elite维护、执行与独立最终核验计费。经验陈旧、solver支持或净预算不足时，保固定heuristic、无bank受控搜索与独立终验，不由认知名称或局部best批准全局最优和自主算法发现。<!-- source-family:SF-2025-ARXIV-2512-08609 -->

Own note:

- `SF-2025-ARXIV-2512-08609` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR63复用；仅正负经验双track/elite gap深入。保CKV两轮非truth、1000eval非总费、TSP20/ORtools反侧，不授globalopt/因果；未核实现/复现。

## BC. 08300 rSIM, AGENT-PLANNING

Before `计划训练的评分还可比较` after complete strategy-selection SF2602-22583.

策略提示也可在每一步由小planner从有限九类策略中选择，再交reasoner生成下一步，并用trace反馈联合训练。[rSIM的受限分支](https://arxiv.org/html/2512.08300v1#S3)将策略选择与具体推理分开，不是小模型直接替代全部reasoner；0.7/0.3更新权重也不等冻结其中一方。应绑定策略词表、两checkpoint、提示/遵循检测、reward及trace，分别验选择、遵循和最终正确。

遵循detector及step credit不提供无偏因果证明，780对222 tokens还提示额外策略链费用；main与appendix的prompt/temperature冲突保留。全部planner/reasoner训练、每步提示、生成与独立答案核验计费。策略、迁移或净预算失配时，保固定提示、无guidance大模型与可信终验，不由少参数planner批准任何小模型可替代70B或普遍更快。<!-- source-family:SF-2025-ARXIV-2512-08300 -->

Own note:

- `SF-2025-ARXIV-2512-08300` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR73复用；仅逐step九策略smallleader/联合反馈gap深入。保0.7/0.3非freeze、detector/credit、780/222与全费，不采无偏或小替大；未核实现/复现。

## BD. 08476 DSE, AGENT-PLANNING

Before `搜索坐标还可以来自算法` after complete NNGPT SF2511-20333.

系统配置搜索还可同时读取量化trace与可视化执行轨迹：将失败现象交给多模态消费者提出配置，再由模拟/profile反馈更新候选。[受限DSE分支](https://arxiv.org/html/2512.08476v1#S3)因此增加了反馈通道，不让视觉解释拥有硬件可行性或驾驶安全权限。配置、仿真/ROS版本、trace、目标和候选谱系应共同保存，Pareto容量指标也不是财务成本。

280次有界搜索与参考人工核验保留，GA初始化/预算未配平、ROS版本冲突不补统一实验。所有模型调用、失败配置、模拟/profile与独立实际系统核验计费。仿真、反馈或预算失配时，保已验配置、成熟受控搜索与真实硬件测试，不由轨迹更好看或局部Pareto前沿批准全局最优、自动驾驶安全与生产部署。<!-- source-family:SF-2025-ARXIV-2512-08476 -->

Own note:

- `SF-2025-ARXIV-2512-08476` — Daily2025-12-11补Dec10，2+1+2=5，必要原件/soleR73复用；仅quanttrace+visual failure→proposal→profile gap深入。保280DSE/人工/GA预算/ROS冲突与全费，不授硬件或驾驶安全；未核代码/硬件/复现。
