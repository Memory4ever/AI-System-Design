# 07-17补查具体Books差额：13188v1（root R6实际POST通过）

Owner `MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24，插入现有`SF-2026-ARXIV-2605-25820`结束marker后、`#### 用跨步分布不稳定性分配 Revision Budget`之前。root R4逐字PRE并窄授，作者2026-11-14T02:16:38+08真实SAVE，完整新增/双肩/本人末注已selfread并交POST，未预验收。以下保PRE原稿，实际唯一窄纠为“哪些未知位置重开”→“哪些掩码位置揭示”。标准6分；actual owner仅有单路token-visual-overlap selection与跨步revision，而未承载“两个待生成模态的同旧state confidence surrogate耦合”这一具体差额，采用已核§4作用域，不扩完整附录或任意模态。

## 完整直接上肩（当前正文）

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25820:start -->
并行解码若只按单 token confidence 选择同一步提交位置，可能把视觉上指向同一区域的冗余 token 一起锁死。一个多模态分支用 token-image attention overlap 构造 Visual Redundancy Index，再优先提交 grounding 互补的位置。这个指标只拥有 selection proposal：attention overlap 不是因果 grounding，也不能证明 token 语义正确。

读取 attention 与组合选择会增加 runtime 和调度开销，信号失配还可能漏掉文本依赖或把关键同区域 token 误判为冗余。此时应回退 confidence top-k、减小并行 K、允许重开，或使用顺序 AR/完整迭代。作者 backbone 与任务范围只支持这一选择策略，不证明它对所有多模态生成都更快或更准。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25820:end -->

## 拟新增完整正文

当文字与图像本身都是待生成状态时，修订信号还可跨输出模态传递，而不只用已给图像挑选文字位置。一条[受限联合masked生成分支](https://arxiv.org/html/2607.13188v1#S4)在同一旧joint state的一次forward中取得两路confidence，让文字按自身信号排序，图像则读取post-hoc image→text attention加权的文字confidence，再用模态内percentile rank与步级entropy gate混合自身/跨路信号，决定哪些暂存token重掩码、哪些未知位置重开。这里近似的是新文字对图像的条件作用：图像没有真正读到本步重采样后的文字，精确条件项仍需另一次forward；高confidence、attention或两路一致都不认证语义真值，重掩码更不取得外部输出的commit权。同checkpoint换sampler及删rank/gate/remasking的局部对照支持这种可撤回耦合，但编辑grounding使用伪scene graph，图文联合正确性仍经生成式judge，不能推广为任意模态或开放环境保证。单forward之外的attention、排序与所有去噪步、专门语料/微调、codec和独立质量评价均计费，少NFE不等端到端净速；跨路信号、质量或预算失配时，保独立或顺序解码、较保守重掩码与外部验收，不让一方的自信替另一方批准最终提交。
<!-- source-family:SF-2026-ARXIV-2607-13188 -->

## 完整直接下肩（当前正文）

#### 用跨步分布不稳定性分配 Revision Budget

每一步重算所有未提交 token 最容易保持算法对称，却把相同计算花在已经稳定和仍剧烈变化的位置。一个选择性分支比较相邻 denoising step 的 top-K 分布，只重新开放高动态 token，并通过自对比重掩码把计算集中到不稳定区域。Sampler 拥有 refresh proposal，commit policy 仍决定哪些位置不可再改。

Top-K 差异只是稳定性代理，可能漏掉排序不变但概率显著漂移的错误，也会引入阈值和额外状态。短序列、并行硬件充足或 exact trajectory 更重要时，全量 revision 仍是可靠基线；现有 exact-v1 结果只支持作者模型、步数与数据集。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01373 -->

## 拟本人末注

- `SF-2026-ARXIV-2607-13188` — Daily2026-07-17补Jul16；[exact-v1](https://arxiv.org/html/2607.13188v1)§4/Alg1/§5–6/Tables1–3及§7标准必要，2+2+2=6；具体双输出confidence-surrogate耦合与可撤回差额采用域，不等图像读新sampled text、语义一致或任意模态保证。保pseudo-groundtruth/Gemini judge、低绝对joint accuracy、未测端到端runtime与全部费用；未核代码/附件媒体或复现。实际PRE/SAVE/POST仅以后到本日canonical记录为准。

## 第二轮待PRE草稿：13245与13394（尚未写位/未SAVE）

以下为本次完整拟正文、本人唯一末注与当前完整双肩；只请求各自窄插入位，不申请整章锁。13188既有R6 POST结果不动。

### 13245 — MULTIMODAL-EMBODIED-VLA / Ch26

root R29已确认必要与实际差额。作者已实际读17351两段、01043完整右肩/15476相关边界及Ch25/26/27完整相关交接；不把按需语义图当environment dynamics或训练数据owner。精确插入：17351第二段末marker之后、`已有导航记忆也可以只改变本轮怎么读`之前，两肩不改；另仅本人SF13245唯一末注。

#### 完整左肩（两段）

导航地图中的对象和坐标完整列给模型，最便于直接回读，却会让远处与近处证据争用当前决策的上下文。一个[受限层级接口](https://arxiv.org/html/2603.17351v1)从持久的房间—功能组—对象图按当前 pose 生成自我中心方位，近处保实例细节，较远处只给组与房间摘要，再按房间、方向和对象逐步收窄候选；高层提出转房间、转向、接近或停止等符号，由独立局部规划/控制转换为本体命令。改变的是地图哪一层细节进入动作条件，非摘要或方位词创造了新观测。图、pose、分组与摘要 revision 需共同绑定；Critic 在同一图上复核只检查内部一致，不能独立认证错误边、陈旧对象或真实可通行。<!-- source-family:SF-2026-ARXIV-2603-17351 -->

这条分支把部分上下文预算转到扫描、建图、关系修订与几何摘要，保留远端模型、工具、解析和低层执行的全部费用；合成场景的 token 减少不证明严格对数增长或完整闭环加速，平均秒级决策更不签高频安全 deadline。实室描述对照同时增加结构信息，实机展示与地图对象数量也不等碰撞率或动态场景可靠性。摘要删去关键关系、pose 漂移、旧图与当前观察冲突或通信迟到时，应恢复相关对象/几何细节、重新观测与定位，必要时停止或回退原完整地图、短窗导航和已验 controller；不能由少 token、共享地图或零样本调用批准真实行动。<!-- source-family:SF-2026-ARXIV-2603-17351 -->

#### 拟新增完整正文

若主要成本来自把所有对象立即写成细语义图，还可推迟语义的生产，而不只在完整图建好后删减本轮上下文：先为已纳入的对象保存在性、粗几何、代表视图和轻量视觉键，查询到来时才召回并唤醒少量锚点，为它们生成描述与功能部位，组成临时任务子图；任务结束后回存可复用结果、撤掉临时层。[一条受限按需建图分支](https://arxiv.org/html/2607.13245v1#S4)由此把全局保留与当前昂贵计算分开，但休眠锚、视图与已缓存语义仍会增长，较少active节点不等常数总内存。意图热图或候选检索漏掉的对象不能靠后续rerank补回；运行时还须分别绑定观察时点、pose与对象身份，区分几何更新和描述/部位的新鲜度，不把旧caption自动当当前物理事实。三份RGB-D记录上的grounding与逐帧时间比较，不构成移动对象后缓存失效、真实控制或完整deadline保证。追踪/粗图、视觉键与驻留、检索、caption/rerank、部位定位、语义刷新和独立闭环回归全部付费；候选、身份或新鲜度失配时，扩大观察/候选、重新建图或回到当前真实观测与已验controller，不由紧凑子图批准真实行动。
<!-- source-family:SF-2026-ARXIV-2607-13245 -->

#### 完整右肩

已有导航记忆也可以只改变本轮怎么读，而不重写它保存的内容：按距上次刷新时间、访问重复与feature变化给slot一个有下限的读出权重，再独立惩罚候选目标对应的真正next hop立即返回上一viewpoint或反复重访。[受限冻结导航分支](https://arxiv.org/html/2607.01043v1#S3)把history读权与即将执行的局部边分开，目标再远也不绕过下一跳检查；但feature新颖不等真实新证据，老信息可能仍必需，回头也可能是合法恢复，因此软penalty不是禁止循环的证明、完整planner或物理安全shield。Read-only与write-side改slot的对照不能混称新记忆学习，受测decay单独还增加局部回退；加action项可减少该人口反转，却仍有endpoint NE反退。全部metadata/比较、memory聚合、图next-hop计算、动作与真实轨迹回归计费，同一实现runtime数字不授单请求deadline或真机泛化。记忆支持、恢复路线或任务质量不合时，保原slots/较完整读出，弱化或撤掉局部penalty，回原policy与真实反馈，不让较短路径自行批准当前状态正确和控制安全。<!-- source-family:SF-2026-ARXIV-2607-01043 -->

#### 拟本人唯一末注

- `SF-2026-ARXIV-2607-13245` — Daily2026-07-17补Jul16；[exact-v1](https://arxiv.org/html/2607.13245v1)§4.1–4.6/5.1–5.2/6.1–6.2及Table1必要，2+2+2=6；仅按需dense语义生产时点与dormant/active生命周期的具名差额采用域深入。保dormant增长、Top3/intent遗漏、identity/geometry-caption新鲜度分责、记录grounding非物理闭环与全部费用；未核动态cache实现或宣saturation普遍因果/常数总memory/实时SLO。

### 13394 — TRAIN-RLHF / Ch31

root R31已确认必要与实际差额。作者实际读Ch31成对消partition/FlowRL完整段与Binary verifier交接、Ch33PACED难度proxy、Ch30/32与Ch31相关完整owner交接；新段不重写GRPO/PPO mechanics。精确插入：FlowRL末`SF-2025-ARXIV-2509-15207` marker之后、`Binary verifier 还暴露了更基础的退化`之前，两肩不改；另仅本人SF13394唯一末注。

#### 完整左肩

按奖励密度采样也可以显式学习每个问题的归一状态，而不只用成对轨迹比消去它：把可学习的 log-partition、当前完整回答的 log-probability 与带 reference 的奖励目标组成残差，平方后训练；这使归一估计参与后续 policy 更新，而不是给每条轨迹再添一个正确性标签。问题表示、归一模块、policy／reference、reward 与采样组应共同保存，低残差也不证明已经覆盖所有高奖励解。[FlowRL 的受限长推理对照](https://arxiv.org/html/2509.15207v1)还对两份序列 log-probability 除长度、对组内 reward 作中心化，并用截断后停止梯度的重要比重用旧轨迹；这些选择会改变比较人口、长短回答的权重和实际目标，不能一并继承理想固定奖励分布的精确 KL 等价。固定目标、充分支持与当前采样下的样本半梯度解释，也不等于对参数依赖的期望平方损失求完整导数，归一估计和零方差组的处理仍须另验。有限数学与代码平均分改善伴有部分任务反退，额外 judge 的策略差异分不是真实 mode 数；单次质量、多预算覆盖与旧能力应分别检查。归一模块训练、全部候选、reference 概率、长度／组统计、搜索和独立回归均付费；支持、归一或净质量不稳时，保留成对密度约束、固定 reference 与普通 outcome 更新，不让更小平衡误差自行批准收敛、持续能力增长或部署正确性。
<!-- source-family:SF-2025-ARXIV-2509-15207 -->

#### 拟新增完整正文

独立归一模块在有足够训练和可靠条件特征时仍是合理选择；但policy已经预训成熟、后训练只给少量更新时，从零学习每个问题的归一量可能赶不上policy。此时还可复用同一行为策略的rollout组，对带温度的奖励与reference对行为策略的序列对数概率比组成的目标求均值，将它停止梯度后放回policy残差，再截断在旧policy上计算的flow gap。[一条受限组估计分支](https://arxiv.org/html/2607.13394v1#S3)因此撤去独立learned-Z的参数与优化状态，而不是用另一份可训练critic代替它；这也不同于只用成对trajectory比直接消去共同归一项。组目标均值不是任意当前policy下的无偏log-partition，停止该均值的梯度也不证明完整更新无偏。长度归一、clipping与旧样本比重改变实际更新，不能照搬未归一、充分支持下的理想零残差固定点，更不能由此批准有限神经训练收敛。所测短训练的random-Z反侧与clipping消融支持这一路径，却不证明所有learned normalizer无用；judge的多样性评分也不等真实mode数。全部rollout、reference/reward求值、组与长度统计、截断和训练回归都计费；小组高噪声、奖励/长度或行为版本失配时，保留已验learned归一、成对密度约束或普通outcome更新与固定reference，由独立质量/覆盖及原能力回归选择，不让取消一个模块自行批准净收益和持续能力增长。
<!-- source-family:SF-2026-ARXIV-2607-13394 -->

#### 完整右肩（Binary verifier两段）

Binary verifier 还暴露了更基础的退化：reward 只区分 valid/invalid 时，所有完全落在 valid support 上的分布都具有相同 expected reward；真正决定 valid outputs 之间相对概率的，是 base/reference distribution 与 divergence。KL-to-base 因而不只是“限制更新幅度”，还隐式选择了一个按 base mass 归一化的 filtered target。随着正则压力减弱，forward KL 可以趋近该 target；但 target 在 invalid outputs 上具有零支撑，任何 full-support autoregressive policy 对它的 reverse KL 都可能为无穷。模型族又无法精确表示 target 时，低 `beta` 压力便可能选择更容易达到的近 Dirac valid path，把“找到一个高奖励答案”误当成完整目标分布。

所以 verifier 只拥有有效性判定权，reference distribution 保留 valid support 内的相对概率先验，optimizer 只在可表示 policy family 中更新；evaluation owner 必须并列记录 validity、entropy/coverage、KL direction、model family 与 optimization path。Forward KL 或 alpha-divergence 能把 coverage 纳入目标，却需要从 filtered target 采样或近似密度，也可能保留低质量但 valid 的 modes。任务只需一个可验证答案、target 无法可靠估计或额外采样成本不可接受时，reverse-KL baseline 仍合理；只有 coverage 退化且独立 verifier/diversity slice 能稳定复现时，才启用替代分支。

#### 拟本人唯一末注

- `SF-2026-ARXIV-2607-13394` — Daily2026-07-17补Jul16；[exact-v1](https://arxiv.org/html/2607.13394v1)§3.1–3.2/Eqs4–8、§4主对照/A限制及必要D配置，2+2+2=6；仅group-target mean/stop-gradient替auxiliary learned-Z的具名差额采用域深入，不同于成对消partition或PACED难度proxy。保Eq4/5长度口径、有限组偏差/clip/support条件、局部random-Z与有利baseline反侧、ordinal judge非mode数、全部费用；不采用实际recipe精确target/无偏/收敛或安全保证，未读全proof/实现复现。

## 第三轮完整稿：13501／TRAIN-GRPO／Ch33（待PRE，未写Books）

唯一文件`Books/part-04-training-system/33-grpo.md`，插在下列完整PACR/ChainFaith段的两枚marker后、完整SPARK段前；两肩不改，仅下列新正文与本人唯一末注。必要与实际owner差额已获root R51，尚未获PRE或窄位，不计I。

### 完整左肩

参考答案似然还可沿每个reasoning step读出，而不只比较整条CoT前后：在训练可见的gold上，分别teacher-force加入本步前后的答案，取logprob增量，或统计增量为正的比例，再与终局可验证reward共同训练。[PACR的受限分支](https://arxiv.org/html/2510.22255v1#S5)把这份自评分当dense shaping；answer-conditioned理想policy下的KL非负只在一致概率模型中描述期望，不证明给定正确答案就能生成faithful步骤，更不能倒推一次正增量是真实过程credit。这项缺口不会因另加终局正确奖励就消失：[Chain of Faith的受限反例](https://arxiv.org/html/2611.02672v1)用当前policy对自采答案的似然或梯度作依赖信号时，把同一正确答案同时复制到reasoning和answer，就可同时取得高依赖与正确奖励而没有有效推导。因而终局正确、对trace的响应、步骤有效性与等义改写稳定应分别验收；原信号的局部删除/乱序或交换对照也不自行识别真实过程因果。逐步forced forward、gold制备、归一化与完整rollout都付费，少训练steps不直接等少墙钟；min–max全相等、不同轨迹长度与当前参数依赖也要明确定义。应另验最终答案、可见过程错误与原能力，不让更自信替代独立oracle；proxy、数值接口或质量失配时，保可靠outcome、较弱shaping与普通GRPO，不从局部数学任务提升签发所有步骤正确或policy-invariant保证。
<!-- source-family:SF-2025-ARXIV-2510-22255 -->
<!-- source-family:SF-2026-ARXIV-2611-02672 -->

### 拟新增完整正文

若一步会发起检索，前缀增加该步前后的答案似然差，还混合了随后获得的信息。另一种受限接口是等完整轨迹生成后，删去某次search的整轮policy思考/查询与对应retrieval observation，用固定删除标记代替，却保留其余已实现的上下游，再以当前policy分别teacher-force同一gold答案，比较只在答案tokens上求平均的logprob。[一条受限整轮删除分支](https://arxiv.org/html/2607.13501v1#S3)把这份raw差额作为辅助过程信号，而不是重新执行删除后的环境：后续查询仍可能依赖被删内容，删除标记、答案模板与policy本身也会改变读数，因此它不是真实反事实或过程正确性oracle。该构造不对最终回答轮作过程归因，完整轨迹、turn边界、检索结果、gold与policy版本必须共同保留。

组内相对化还可能把原为正的差额变成负数，或反过来。可以先按同题rollout各轮非零绝对差额的中位数定尺度，经有界变换和组标准化，再只在raw差额与相对信号同号时保留这份辅助advantage；它只送给search轮的policy tokens，不优化检索返回的observation tokens，原outcome的组advantage仍作用于全部policy tokens和最终回答。这个门只处理两种proxy的符号冲突，不认证真实credit，也不保证加权总advantage或共享参数gradient同号；局部无门控反胜的切片仍须保留，不能由组合平均改善认定门控处处必要。全部rollout、gold准备、完整与逐轮删除context的forced forward、归一化、训练及独立质量回归都付费，批量评分不是免费归因。参考不可靠、删除/相对化接口或旧能力失配时，保可靠outcome、较弱shaping和普通组相对更新；有限搜索问答对照不批准普遍OOD因果解释、faithfulness或净降本。
<!-- source-family:SF-2026-ARXIV-2607-13501 -->

### 完整右肩

过程标签的生成粒度也不决定policy最终收到的信用粒度。可以先让teacher多次逐步判断并作meta-critique，训练会输出步骤判断的PRM，再只把其最终binary verdict和格式门作为整条rollout的reward。[SPARK的受限对照](https://arxiv.org/html/2512.03244v1#S3)区分了step监督、verdict聚合与广播advantage：加步骤均分可诱发膨胀，有符号归一也可收缩成一步，要求格式只减少部分可利用面，不证明语义hacking消失。Teacher多数与完整一致轨迹的选择不是独立真值，原验证次数与无一致轨迹时的fallback未闭，不照搬完整数据recipe。应保标签来源、首错/终判、格式与聚合规则、policy/PRM版本，分别验过程错误、终答与长度；所有teacher验证、PRM rationale、SFT/RL和rollouts均付费。聚合、标注或原能力失配时保可信outcome、独立过程检查和普通组相对更新，不由reference-free名称或局部数学均分批准无监督真值和普遍防hack。<!-- source-family:SF-2025-ARXIV-2512-03244 -->

### 拟本人唯一末注

- `SF-2026-ARXIV-2607-13501` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13501v1)§3/Eqs3–16、§4局部对照、A.1–A.4与C.1必要split；2+2+2=6，仅确认缺口后的整turn删除/保已实现下游及raw-relative同号aux门采用域深入。保DELETE/模板/当前policy依赖、非真实反事实、obs mask、outcome仍全policy、门不认证credit或总gradient方向和全部forward费；Bamboogle原作者125题与本篇500+500互斥split缺口未闭，不采用该样本/七集宏均值或普遍OOD因果，不审全D/code或称复现。

## 第四轮完整稿：13643／TRAIN-SFT／Ch29（待PRE，未写Books）

唯一tracked文件`books/part-04-training-system/29-sft.md`，reference-conditioned OP-SD完整段/SF2601-18734 marker后、06855几何蒸馏完整段前；只1新段与本人唯一末注，两肩不改。root已独核必要域/潜差额；作者已实际完整owner比较，待逐字PRE/窄位，未I。

### 完整左肩

同模型产生 target 也不必是无外部监督：student 在只有问题的条件下生成 rollout，teacher 在同一已访问 prefix 上额外读取 reference solution，再提供 detached 的词表分布或采样 token 的 log-probability correction。新增信息而非模型名字决定监督权限，teacher checkpoint、privileged context 与 student rollout 应各自绑定版本；[受限 on-policy self-distillation 实验](https://arxiv.org/html/2601.18734v1)实际固定 initial teacher，不能推成持续同步当前 policy 的自教。参考答案也不保证弱 teacher 能生成可靠指导；full-vocabulary 信号增加 logits 和峰值内存，少 rollout/较短输出下的 generated-token 降幅不等端到端训练降本，部分小模型或任务仍反退。teacher 能力或 reference 质量不足时，保留独立教师、verified targets 或既有 policy-gradient 路径，不把特权上下文蒸馏认证为零外部信息的自我纠错。<!-- source-family:SF-2026-ARXIV-2601-18734 -->

### 拟新增完整正文

没有可信参考解、而模型的多次采样能形成较可靠共识时，教师特权上下文也可从同一初始模型自己的解池提出，不先请求gold或把多数票直接变成reward：对可解析的最终答案计票，在多数答案组内取平均token log-probability最高的完整解，交给冻结snapshot作为额外context；学生仍只读原问题，在同池已采prefix上匹配教师的全词表分布。[一条受限共识上下文分支](https://arxiv.org/html/2607.13643v1#S3)用逐rollout等权的token均值JS覆盖全部轨迹，包括少数答案，而不是只对被选解做hard-target SFT。它改变的是额外信息怎样被构造并送回无anchor学生，不使同模型的多数成为真值；共同自信地答错会把错误固化，提取失败、共识并列、解池及teacher版本也须绑定。局部answer-only/无关解与minority-mask对照支持完整context和dense监督的作用，却不证明每个teacher token已定位真实推理错误；有限32次未采到正确答案也不证明原support为零或已获得新知识。Transductive适配直接使用待测prompts，不等持出迁移；开发集选择学习率、长度和模式也不是全研发零标签。全部N次采样、额外context的教师前向/全词表内存、学生训练、选择与独立质量回归都付费，gold-oracle离线深采样不可从生命周期账中消失。共识不可靠、题型不可解析、覆盖或原能力退步时，保可信参考/独立教师、较弱自训练与原checkpoint，不由无需reward/verifier批准普遍自我纠错或净降本。
<!-- source-family:SF-2026-ARXIV-2607-13643 -->

### 完整右肩

同一prefix上的特权teacher仍可能偏好student原条件下几乎不支持的token；逐位置的小移动也可能随当前师生共同变化而累积。[一条受限几何蒸馏分支](https://arxiv.org/html/2607.06855v1#S2)以师生概率平方根的重合度调节Hellinger拉力，再对最近checkpoint的Fisher–Rao距离加proximal项，配合阻尼K-FAC近似更新。低重合处较弱监督与近期参照分别控制局部压力和短程漂移，不是证明全历史有界、保留所有正确模式或精确自然梯度。训练teacher额外读经验证的base解，student轨迹采样不传score-function梯度；base从未解出的题也被排除，不能批准无原能力支持的新知识。原数学任务多模型消融支持这一组合，但保留prior可能妨碍真正需要大改动的学习，固定/EMA teacher及其他领域未测。全部解池/验证、双分布与checkpoint前向、K-FAC状态和独立质量回归均付费；参照、支持或净收益不合时，保普通可信蒸馏、较温和步长与独立outcome，不由更平滑概率或较高共识批准推理正确。<!-- source-family:SF-2026-ARXIV-2607-06855 -->

### 拟本人唯一末注

- `SF-2026-ARXIV-2607-13643` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13643v1)§3/4.1–4.4/5/6/7.1与B必要配置，2+2+2=6，仅确认owner缺口后的own-consensus整解→snapshot特权上下文及同池minority/full-vocabJS消费者深入。保错误共识/MoE与pooledmaj反退、finite-sample非support扩展、transductive-v-inductive、labelleddev选择与全部费用；四GPU节点wallclock不冒称严格GPUh，goldoracle512离线成本另计，不扩Science/全污染附录或称实现复现。

## 第五轮完整稿：13728／AGENT-RAG／Ch76（待PRE，未写Books）

唯一tracked文件`books/part-07-agent/76-rag.md`，KScaNN完整段/SF2511-03298 marker后、邻接ID压缩完整段前。只下列1新段与本人唯一末注，两肩不改；root实际必要/owner差额通过，待逐字PRE/窄位，未I。

### 完整左肩

搜索预算还可在每个分区内部继续选择，而不只为整个query挑一份固定plan：先用查询与centroid、分区统计或早期候选的特征调probe和精排规模，再让较近或候选密集的分区走块扫描，其他分区先走局部近邻图。[KScaNN的受限内存索引分支](https://arxiv.org/html/2511.03298v1#S4)把这种选择与PQ块布局共同考虑，图访问减少距离次数，却会增加邻接驻留和随机访存；预测“不贡献”的分区也不是有上界证明的空候选，最终精排不能补回已被错剪的近邻。尤其距离kernel足够便宜后，逐点Hamming、投影或几何界的判断开销可超过省下的距离计算，少算不自动提高完整QPS。应将向量/度量、IVF/PQ与局部图、特征和预测器、候选阈值及CPU/ISA布局共同绑定，并在匹配召回下比较controller、导航、块扫和精排全费；这些是采用接口所需的核验，不是已证每query正确或通用自动切换。原跨整机吞吐和低召回局部图对照不能拼成同一因果工作点，离线训练/重排、所有候选与独立召回和尾延迟回归仍付费。查询支持、cache局部性或净收益失配时，保守probe/精排预算、普通IVF-PQ块扫描与已验固定图仍是透明分支，不由硬件品牌、较少计算或平均召回批准完整RAG效用与生产SLO。

<!-- source-family:SF-2025-ARXIV-2511-03298 -->

### 拟新增完整正文

查询路由的负担还可在建库时重分配，而不只在固定分区上调probe预算：当已有代表性查询及其exact近邻时，可把每题近邻落入各cluster的比例作为监督，训练query到cluster的probing函数，同时把每个database向量的硬归属保为另一份离散变量。固定归属时训练probing，固定probing时再求满足cluster容量quota的归属，交替优化同一cross-entropy目标；[一条受限容量分区分支](https://arxiv.org/html/2607.13728v1#S4)因此把查询需求、database partition与容量上限连在一起，而不要求query与database服从同一分布。若每cluster确已满足上限Q，访问m个cluster的候选量至多mQ；它不包含神经probing、导航或精排费用，也不保证每query召回、尾延迟或语义证据充分。这不同于对单文档代表向量作soft平衡后readout，硬归属与容量必须在发布的index里实际验收。有限auction与预先限制可选clusters不保证全局最优或稀疏assignment总可行，原文cost/benefit符号衔接未闭，不采用其精确solver或loss单调保证。收益只在所用查询分布与目标recall下成立，未来查询漂移或动态增删仍可能要求重新校准/分区；exact近邻标签、前置聚类、神经训练、auction、索引重建与完整查询回归都计费，大库的标签构建可远贵于训练本身。查询支持不足、更新频繁或构建费难摊销时，保普通K-Means/IVF与已验probe计划，不由较均匀cluster或较高批量QPS批准无代价索引和RAG净收益。
<!-- source-family:SF-2026-ARXIV-2607-13728 -->

### 完整右肩

向量压缩后，ANN graph 的邻接ID与offset可能反而成为索引驻留的主要部分；只继续降低vector bits，不会消除这份容量。若保持logical graph不变，可先离线重排node IDs以缩短同一邻接表内的ID gaps，再按邻接表边界独立编码，在线只解码当前展开的邻居。byte-aligned SIMD codec以略多bits换更快随机访问，offset另用支持随机访问的单调编码；vectors与graph共同重排，最后输出结果时才经inverse map返回原ID，不能只换edge编号。<!-- source-family:SF-2026-ARXIV-2610-37176 -->

### 拟本人唯一末注

- `SF-2026-ARXIV-2607-13728` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13728v1)§4/5、D1–2与F1–3必要，2+2+2=6，仅确认owner缺口后的query-NN cluster CE、独立database硬quota assignment及构建/候选消费者深入。保Eq7成本-v-maxauction符号未闭/有限填充/稀疏可行性、不采exactsolver或单调保证；已知query-database shift非未来任意drift，mQ不含probing、Deep100M标签7h3m/总8h9m与全费，不核全F4–5/G或实现复现。


## 第六轮完整稿：13931／TRAIN-GRPO／Ch33（待PRE，未写Books）

唯一tracked文件`books/part-04-training-system/33-grpo.md`，完整S-OPD两段/SF2609-39120 marker后→RL Recipe小标题及完整引段前；仅1新段与本人唯一末注，两肩不改。root已确认必要采用域/具体差额，尚无PRE/写位/I。

### 完整左肩

上述分支监督两 world 的相对响应，但强 teacher 也不能直接替学生读取图像；提高学生对一切扰动的敏感性，又会把无关变化当证据。另一条分支固定原图的 student response 与 prefix，用 teacher 在原图/遮挡图对同 token 的概率下降选择 contrast 位置：只在这些位置放大学生两图分布差异；另对预期保义的轻噪声图收缩差异。Teacher 提供选择与权重，学生自己的两路响应形成辅助目标，不是 teacher 标出 token 真值，也不把遮挡与轻噪声的角色互换。

S-OPD 的受限 count-matched random 与全 token 对照显示，contrast 并非越广越好；mask 可能毁掉目标、noise 也未逐实例认证保义。文本 oracle 补充会改变输入接口，gap 下降有时还来自 oracle 条件变差，不能独立证明感知电路修复。额外 teacher 遮挡评分、学生两种 view 与调参都付训练成本，部署 module 不变不等总预算相同；部分任务/配置仍回退。视觉 gate、扰动语义或 hold-out 不可靠时，保留普通 OPD、可信视觉标签/少量辅助目标或不更新，分别验最终答案、证据利用和端到端训练成本。[必要机制与反证](https://arxiv.org/html/2609.39120v1)。<!-- source-family:SF-2026-ARXIV-2609-39120 -->

### 拟新增完整正文

同一种视觉扰动也可能在不同样本上要求相反约束，因而可以把候选图的构造与监督角色的分配分开：先用一次更新内冻结的audit policy在原图和扰动图各采样若干答案，只有原图答案奖励足够高且两侧可解析时，才按观测到的奖励下降给这对图分配软权重。下降较大时要求学生对视觉改变保持足够响应，下降很小时限制不必要漂移；固定原图已生成的response与prefix，在两图下重评分同一tokens，把原图log-prob作为stop-gradient anchor，以sampled-token divergence surrogate执行两种margin，原clean-image outcome RL仍独立保留。[一条受限的逐pair分责分支](https://arxiv.org/html/2607.13931v1#S3)因此不先把所有遮挡定义为应敏感、所有轻扰动定义为应不变。有限audit采样会把噪声带进角色，低奖励下降也可能来自两侧共同答错或judge盲点，并不认证保义；同一pair的权重还会广播给多条clean responses，不是每个推理token的真实credit。这个surrogate不是精确全词表KL或普遍无偏当前policy估计，较大差异也不保证利用了正确视觉证据。应绑定两图、auditor版本/采样与verifier、clean门和两路margin，在独立持出切片验答案与证据利用；200-step统一敏感warm-up后的局部增益不证明从零即可稳定分责，部分任务反退须保留。成对audit rollout、双view forced forward、所有训练/调参与回归均付费；角色、oracle或净收益失配时，保普通outcome RL、可信视觉监督或较弱辅助项，不由低flip rate或更高平均分批准视觉因果和生产可靠性。
<!-- source-family:SF-2026-ARXIV-2607-13931 -->

### 完整右肩

### RL Recipe 必须绑定 Optimizer Transform 与 Sharding Layout

相同 GRPO loss 换用 matrix-aware optimizer，并不是只改一个名称。Hidden 2D matrices、embedding/norm/head
可能走不同 parameter router；完整矩阵 orthogonalization 与 FSDP shard layout 还可能冲突：

### 拟本人唯一末注

- `SF-2026-ARXIV-2607-13931` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13931v1)§3/§4主设置与表1/3/4、A1必要，2+2+2=6，仅确认owner差额后的同operator每pair clean-qualified answerrewarddrop分责与same-clean-response stopgrad消费者深入。保M4/侧有限采样、低drop非保义/两侧同错、old-rollout sampledtoken非exactKL、warmup/阈值/部分反退与全部audit/双view费；不扩医学D/全proof或称实现复现。
