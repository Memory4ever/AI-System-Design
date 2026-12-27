# 本日题摘筛选与准入校准

作者：`01a1db51-30b3-73d2-97a2-853a67f11658`。窗口BJT2025-08-04。
本文件保存实际筛选理由，不是独立于报告的JSON镜像/指纹账本，也不将下载当证据完成。

## 1. 范围与发现停止域

已实际读取四主题查询的完整标题与下列相关完整题摘；current DataCite题摘只作发现/初筛，准入命题以保存的精确v1题摘校正。全文仅在准入后用于必要六要素，不把824条导航变Methods队列。

`datacite-language-full.json`重跑完整UTC08-03 16:00～08-04 15:59:59，仍41个，和初查精确DOI集合相同。`datacite-topic-nav.json`为该registered窗口824条的一页原件；只浏览合同十二分类的相关标题，非全824逐项审阅，非arxiv完整公告目录。cs.CL官方月导航现以`?show=2000`恢复，保存[`arxiv-cl-aug-nav.html`](../daily-20250803/arxiv-cl-202508.html)；实际仅相关早段身份（00079至00823附近）供查漏，后续月内日不扩池，也不把月份充当公开日证。

已知正控为PilotRL同DOI双主题命中、Qwen当日官方core；标题补检额外发现FACTORY/00360Lucy/00370EdgeInfinite/00390SA-GCS/00489Half-Truth/00408ULT/00591Wukong/00041DevFT，不因方法名没有关键词漏掉。00370当前官方已撤回；00378CoRGI当前官方也已撤回，均排除不评分不进Books，已取v1只保原始发现，不将其旧证据当正面结论。

## 2. 潜在增量逐项准入（必要审阅普通待办）

以下“P”只表示具体增量成立后值得核验，不表示已完成证据或Books。分数为原文新增命题，不借成熟原则加分；同家族后版不重复打分。当前官方abs已实际保存，另需逐项自读其轻检信号；无信号不遍历全版本。

| 精确身份/v1名称 | 原约束 → 原文实际增量 → 待核选择 | 准入/拟评分 |
| --- | --- | --- |
| 2508.00344 PilotRL | 计划与遵从耦合 → 共享参数三stage训练 → 先训consumer还是混合奖励 | P 2+2+2=6，R4必要/PRE、R5实际POST已过 |
| 2508.00553 HiPrune | CLS依赖/单深度剪枝 → 中层anchor/邻域buffer/深层register组合 → 哪些视觉token应保留 | P 2+2+2=6 |
| 2508.00410 Co-Reward | 单视图自奖励坍塌 → 原题/等价改写的交叉多数伪标签 → 自奖励是否需跨输入约束；v1无后版慢更新teacher-II | P 2+2+2=6 |
| 2508.00600 CRUX | 一致性可能不忠实context → 有无context熵差＋全局一致性＋learned融合 → 置信排序怎样使用context | P 2+1+2=5 |
| 2508.00477 LAMIC | 单参考编辑难保多实体布局 → GIA隔离/RMA区域调制 → 无训练多参考控制的分工 | P 2+1+2=5 |
| 2508.00522 Flat-LoRA/EFlat-LoRA | LoRA两因子扰动干涉 → full-space扰动转low-rank → SAM与低秩优化怎样配合；不混后版改名 | P 2+1+2=5 |
| 2508.00819 DAEDAL | 固定扩散长度欠/过配置 → 预扩长＋中途插mask → 动态长度与计算效率 | P 2+2+2=6 |
| 2508.00544 PaPaformer | 一体训练资源高 → 低维parallel paths分别训练后合并 → 分支训练/融合条件 | P 2+1+2=5 |
| 2508.00733 AudioGen-Omni | 音效/语音/歌曲及视频对齐分裂 → frame级歌词/音素与选择性时间RoPE → 联合条件表示 | P 2+2+2=6 |
| 2508.00726 MIHBench/DAB | 单图幻觉评价遗漏跨图身份 → 图数/位置/同物比例反侧＋attention平衡 → 多图评价是否分开身份与数量 | P 2+2+2=6 |
| 2508.00697 LightDP | 去噪policy移动端预算不足 → 可恢复性剪枝/重训＋一致性蒸馏 → 网络宽度与步数共同压缩 | P 2+2+2=6 |
| 2508.00619 DACTYL | 零样本检测集不代表few-shot/CPT → detector低FPR下OOD反侧与DXO → 评价人口/目标是否匹配 | P 2+1+2=5 |
| 2508.00574 SynAdapt | 连续思维缺可靠对齐且难题欠算 → synthetic CCoT目标/难度classifier后重想 → latent与显式推理切换 | P 2+1+2=5 |
| 2508.00331 Embryology | 局部解释难看训练组织形成 → susceptibility矩阵/UMAP定位空间计数结构 → 可视聚类是否真有功能 | P 2+1+2=5 |
| 2508.00323 ReasonBench | 简单图形榜不足 → 新1,613题与DiaCoT/ReasonTune局部策略 → 更复杂图形任务的受限评价 | P 1+1+2=4，身份/日期/不采用理由关闭，非标准全文 |
| 2508.00305 long-context optimizations | 单优化F1掩盖组合误差 → 量化/剪枝/丢token组合及P/R反侧 → 联合效率质量评价 | P 2+2+2=6，反证只深入受影响组合 |
| 2508.00260 instruction-grounded projectors | 连续更新忽略语言条件 → 指令条件expert推荐/裁剪 → 跨任务projector复用与干扰 | P 2+1+2=5 |
| 2508.00255 abstraction-concretization | 语法合法不等图约束一致 → 多输出probabilistic partial model后约束具体化 → 生成/约束求解分责 | P 2+1+2=5 |
| 2508.00500 Pro2Guard | 反应式rule看不到后续风险 → symbolic DTMC概率可达监控 → 预测干预与任务完成取舍；不冒后版ProbGuard正文 | P 2+2+2=6 |
| 2508.00031 GCC | token流难恢复/分支 → 版本化context文件与四操作 → 保留/检索/分支接口 | 潜P 2+2+2=6，日期跨界尚不可列确定当窗候选 |
| 2508.00414 Cognitive Kernel-Pro | 闭源工具/data难复用 → 四域可验查询/轨迹造数与反思投票 → agent基础模型训练数据来源 | P 2+2+2=6 |
| 2508.00253 GenLoc | bugreport词差 → 可选向量召回＋迭代code探索 → 局部bug定位工具链 | P 1+1+2=4，仅关闭不深审；v1是六Java项目，不冒后版Python/SWE |
| 2508.00032 communication language | 通信未必无偏协作 → 语言×沟通×游戏结构交互证据 → 协调评价条件 | 潜P 2+1+2=5，日期跨界尚不可列确定当窗候选 |
| 2508.00579 MMRAG-DocQA | 跨页/跨模态片段断裂 → 页内flat＋跨页topology/parent-summary检索 → 哪层证据应联合索引 | P 2+1+2=5，v1非后版MHier命名 |
| 2508.00271 MetaAgent | 固定workflow不能积累技能 → help router/经验证文本经验/自造工具 → 经验与参数更新边界 | P 2+2+2=6 |
| 2508.00324 R1-Act | 有安全知识仍输出有害推理 → 结构化安全激活SFT → 安全知识与可调用行为分开 | P 2+1+2=5 |
| 2508.00632 AVR-Eval/Agent | 看代码不足验动态音画 → recording比较/反馈循环及无增益反侧 → 可见feedback是否实际被利用 | P 2+2+2=6，反证只读受影响反馈/asset域 |
| 2508.00046 POBAX | 简单noise测试不识别记忆收益 → state-rich/poor差额与多类PO → partial observability评价控制 | 潜P 2+1+2=5，日期跨界尚不可列确定当窗候选 |
| 2508.00756 LeakyCLIP | CLIP并非无泄漏表征 → 对抗smooth/embedding alignment/diffusion重建及membership → 重建与成员判断权限 | P 2+2+2=6 |
| 2508.00161 Watch the Weights | 无训练分布难监控微调行为 → 权重差SVD方向/运行激活监控 → 无原数据时的行为审计边界 | P 2+2+2=6 |
| 2508.00222 RL-PLUS | on-policy稀奖励可缩能力边界 → 外部轨迹MIS＋探索advantage → 训练支持集能否扩大 | P 3+2+2=7，深入受影响机制/pass@k/对照与反证 |
| 2508.00454 multi-judge evaluator | 多judge调用贵 → 多源偏好聚合蒸馏为一evaluator → 评价多样性与部署成本 | P 2+1+2=5 |
| 2508.00719 DAMR | 固定KGpath评分/反复LLM贵 → learned scorer/MCTS/pseudo-path迭代 → 搜索与评分协同 | P 2+1+2=5 |
| 2508.00806 Adacc | 激活重算或压缩单策略失配 → tensor级选择/MILP/runtime演化 → 显存与训练吞吐质量联合控制 | P 2+2+2=6 |
| 2508.00741 out-of-context abduction | 训练事实与后续行为关联不明 → 合成chatbot描述/后续反推身份对照 → 参数中知识可怎样被行为证据调用 | P 2+1+2=5 |
| 2508.00602 LeakSealer | 固定guard漏使用分布异常 → usage-map/topic/human-in-loop动态 → 检测与真实泄漏的边界 | P 2+1+2=5 |
| 2508.00385 GradS | 相关示例未必有学习增量 → gradient-flow示例打分/线性attention分析 → relevance之外的示例选择 | P 2+1+2=5 |
| 2508.00234 QoS routing | request干扰/异构服务破SLO → graph状态/impact估计DRL → 动态路由而非静态模型排行 | P 2+2+2=6 |
| 2508.00128 quantization privacy | 压缩与membership风险通常分测 → 三code模型/量化×质量×MI对照 → 隐私效果不能从bitwidth猜 | P 2+2+2=6 |
| 2508.00576 MultiSHAP | attention图不量化cross-modal交互 → Shapley interaction配对归因 → 黑盒解释的粒度与采样费 | P 2+1+2=5 |
| 2508.00412 Sortblock | 固定cache不随去噪变化 → residual排序/可变重算比/线性预测 → cache误差与预算 | P 2+1+2=5 |
| 2508.00413 DC-AE1.5 | 更佳重建却更难训diffusion → channel结构化latent/额外object目标 → codec重建与生成收敛分测 | P 2+2+2=6 |
| 2508.00332 MCSEO | image-caption对噪声 → object-phrase对齐对比目标 → 细粒度句向量对齐局部改进 | P 1+1+2=4，身份/日期与不采用理由关闭 |
| 2508.00319 personalization guidance | subject与text fidelity矛盾 → null弱模型/权重插值unlearning → guidance控制分工 | P 2+1+2=5 |
| 2508.00289 TITAN-Guide | 反传guidance占显存 → forward directional gradient → 显存/引导质量折中 | P 2+2+2=6 |
| 2508.00555 AGILE | 纯token/prompt攻击迁移弱 → hidden-state引导局部编辑 → 可读输入与white/black-box迁移分开 | P 2+1+2=5 |
| 2508.00782 SpA2V | 音频仅语义缺空间 → MLLM音频layout再condition视频 → 中介布局与时间/空间对齐 | P 2+2+2=6 |
| 2508.00445 AutoDebias | v1摘要自然社会偏差与正文25人为poison/trigger有口径差，实际核心为VQA属性表＋CLIP引导mitigation → 受控后门属性与真实公平须分测；不混当前17模型 | P 2+1+2=5，原社会-only理由撤；E41必要完成/Only0 |
| 2508.00212 plasticity | unit重置损整组有用权重 → selective weight重置在窄网/LayerNorm比较 → 恢复学习能力的粒度 | P 2+1+2=5 |
| 2508.00795 Video Policy | 行为演示少/视觉shift → video生成中介与action联合训练/action-free视频 → 数据可复用边界 | P 2+2+2=6 |
| 2508.00728 YOLO-Count | 文本数词不保生成数量 → differentiable cardinality map/gradient guide → counting和生成guidance分责 | P 2+1+2=5 |
| 2508.00109 FACTORY | 未人核prompt易污染factuality结论 → 人核长尾可回答prompt＋claim评价 → 长文事实评价人口 | P 2+1+2=5 |
| 2508.00489 TRACER/Half-Truth | 支持已说内容漏关键omission → evidence alignment/intent/隐藏内容效应 → support与完整性分测 | P 2+1+2=5 |
| 2508.00408 ULT/PLT | toy/已泄漏tests混淆 → ULT/包含其全部的PLT超集与复杂函数任务（非matched pairs） → 功能覆盖与记忆混杂 | P 2+1+2=5 |
| 2508.00591 Wukong | text-only guard看不到seed差异/末图晚 → 早去噪特征/cross-attention guard → guard插入时点与成本 | P 2+2+2=6 |
| 2508.00041 DevFT | edge联邦全模型贵 → 渐增子模型/冲突层组与融合 → 容量阶段/通信预算 | 潜P 2+2+2=6，先核日期界 |

## 3. 明确排除（具名，不作全导航逐项清账）

- 已读完整题摘：00017 Generative Logic是确定性形式演绎引擎/自有硬件设想，无学习/模型训练推理机制接口，不以reasoning词泛收传统符号系统；00401 active-inference ToM为非LLM的传统合作规划，不纳Agent主线；00525语义信息测度是哲学概率定义，不形成模型/系统机制链。
- 原00775/00596排除理由经sole校准撤回：不能以缺foundation实验而排除可直接支撑学习/通信的理论。只重开二者精确v1题摘与受影响命题：00775的baseline＋指数衰减可学修正是否保最坏线性收敛，改变learned optimizer设计；00596的去中心secure-sum通信/密钥率界直接改变安全模型聚合预算。拟各2+1+2=5标准理论审阅，先核假设/构造/界与设计适用面，不扩所有优化或密码学。原错误理由不再作为关闭依据，其他集合无同一错误时不重开。
- 已读完整题摘：00429 Node-as-Agent给图节点配通用planning/RAG，收益仅图任务few-shot，未说明区别于已有消息传递/检索的独立可复用机制或失效界；00360 Lucy将reasoning token称动态task vector，实际披露仅RLVR/web-search/MCP与SimpleQA数字，无独立task-vector运算/选择机制或排混杂证据，不能凭新命名入选；00288 UAV-ON增加14环境/1270目标，题摘仅基线困难与新任务，无具体机制/受控能力盲区；00400Sari Sandbox同为零售场景资源/任务入口，没有独立新执行机制。
- 已读完整题摘：00743/00285/00383医学应用、00447fungal growth/00049proto-halos是暂缓科学应用；00549医学相对位置反例限医学图像，不借通用“VLM failure”重新引入。00742/00282模拟人格/心理drivers与人群替代、00086语言教学词汇多样性、00788pronoun benchmark更新，未提供模型/系统设计新机制或经控制的新评价混杂链，不把社会语言学应用普遍纳入。
- 已读完整题摘：00198学生报告测试实践、00700SonarQube代码属性比较、00422type annotation generate-check-repair、00419loop invariant LLM+Z3的局部成绩，未给新的验证语义/反馈机制或足以改写当前解释的控制结果；不以编译通过或133/133单数字替准入。00459数学推理综述/00083coding agent survey/00217tabular survey是整理，不是新反证；00185是模型清单（R3已核）。
- 标题含义明确关闭的导航切片：00441 Ozaki DGEMM服务FP64科学计算而非foundation低精度执行；00475spiking训练架构、00387spiking temporal feedback未给foundation模型适用证据；00599人体pose prior、00443matting、00434steganography、00438coronary augmentation、00471视频超分、00558articulated object/00303autonomous-driving trajectory、00557segmentation、00701video-forensics等不因diffusion/Transformer进入foundation生成/WorldModel/VLA主线。未把它们逐项Methods；标题含糊的新主线线索另读AB，未声称全导航语义验证。
- 官网页撤回排除：00378 CoRGI（Oct14撤回，comment not mature）与00370 EdgeInfinite（Aug6撤回，data/method需re-audit）；不评分/不Books。原件为各`*-abs.html`。
- 00264有真实校准/大词表/损失kernel贡献，正在有限恢复PMLR/OpenReview早公开原件；尚未假称已审重复，也不作贡献排除。

本文件后续只追加实际判定变化及其新依据，不因审阅费时、Books覆盖或访问困难缩池。

## 4. 同义补检新增与受影响理论重开

作者已实际读以下精确v1完整题摘，非只看当前后版或标题：

| 身份 | 具体增量与重新考虑的选择 | 准入评分 |
| --- | --- | --- |
| 2508.00775 Learning to optimize with guarantees | worst-case线性收敛与目标实例效率冲突 → baseline加可学修正的必要/充分类 → 学习优化器怎样保原收敛资格；不能以小模型/MPC实验排理论 | 2+1+2=5，标准理论必要 |
| 2508.00596 Decentralized Secure Aggregation | 无中心聚合器时通信/密钥预算未知 → K全连接用户/T合谋下rate region → secure-sum通信与密钥设计下限 | 2+1+2=5，标准理论必要 |
| 2508.00367 Representation Shift | attention-map剪token破坏fused kernel → 表示变化metric无需map → token压缩与FlashAttention可否同时收益 | 2+2+2=6，标准必要 |
| 2508.00546 SPENCER | dual encoder缺交互/压缩掉质量 → cross rerank＋自适应助教蒸馏 → 检索质量与双塔成本的分责 | 2+1+2=5，标准必要 |
| 2508.00202 Geometry-aware noisy-label inference | FM表示的kNN易受错标签影响 → NNK几何邻域与可靠性重权 → 冻结表示下标签噪声如何进入消费者 | 2+1+2=5，标准必要；不是医学应用准入，采用FM几何主线 |
| 2508.00043 Topographic constraints | 相邻activation与相邻weights约束未分清 → 训练期两类约束/腐化反侧 → 对表示几何与鲁棒的归因条件 | 潜2+1+2=5；日期跨BJT日尚非确定候选 |

00775/00596/00367/00546/00202适用原同DOI联合Aug4日界，原字段在topic-nav；00043提交Jul31 14:02:40Z、registered Aug4 01:20:04Z跨日不截界。00264必要早OpenReview精确forum验证受阻且PMLR晚路径已恢复，按sole实际核定有限隔离，不凭ICML标签称DUP。

00390完整AB与决定性core恢复后，确认VLM attention-v-GTmask difficulty→Gaussian训练采样是主线具体consumer；2+1+2=5准入/标准完成Only0，非按UAV应用名排除。日期、反侧与Books实际比较见E54。此前开头仅发现而未处置的停点已闭，不把遗漏隐藏成N。
