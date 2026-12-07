# 2024-10-12 精确原件身份与筛选

北京时间目标 2024-10-11。以下事件按 [可见范围和日期分工](SOURCE_NOTES.md)与 exact 原文核实。正式 Friday 日榜缺口不以身份字段代替。

## 本窗采用的精确差额

| 原件 | 时间角色 | 本窗差异 |
| --- | --- | --- |
| [Prime INTELLECT-1：跨站外层训练的加入资格与状态搬运](https://www.primeintellect.ai/blog/intellect-1) | 10-11 作者具日正式说明和运行启动角色 | 训练框架启动把跨站外组、站内分片、恢复加入和检查点提交拆开。 |
| [2410.07192v1](https://arxiv.org/html/2410.07192v1) | v1 Updated 2024-10-11T00:00:37Z | 主训练时序保留，独立作业的一步可按可用时长与显存分段跨窗执行。 |
| [2410.07263v1](https://arxiv.org/html/2410.07263v1) | v1 Updated 2024-10-11T00:02:49Z | 记忆寄存器使线性注意力实现特定线性一阶方法，对比是否学到共轭梯度。 |
| [2410.07273v1](https://arxiv.org/html/2410.07273v1) | v1 Updated 2024-10-11T00:03:20Z | 两端使用同一个多步离散关系，显式约束取消端点重新评估的方向错配。 |
| [2410.07278v1](https://arxiv.org/html/2410.07278v1) | v1 Updated 2024-10-11T00:03:30Z | 根据文本条件筛视觉 token，质量和运行代价按保留率分别记。 |
| [2410.07295v1](https://arxiv.org/html/2410.07295v1) | v1 Updated 2024-10-11T00:04:12Z | 把解析位置、生成前缀恢复、语义检查分开，允许明确的局部重试。 |
| [2410.07331v1](https://arxiv.org/html/2410.07331v1) | v1 Updated 2024-10-11T00:05:24Z | 把执行完成、答案正确和搜索轮数放在同一普通分析任务的评分分母。 |
| [2410.07348v1](https://arxiv.org/html/2410.07348v1) | v1 Updated 2024-10-11T00:05:58Z | 调用 Top-k 项数相同也能执行不同数量的 FFN，同时给便宜分支保均衡预算。 |
| [2410.07432v1](https://arxiv.org/html/2410.07432v1) | v1 Updated 2024-10-11T00:12:16Z | 证明的是已有算法可编译为 Transformer 轨迹，而学习这条轨迹另验变量范围与输入分布。 |
| [2410.07461v1](https://arxiv.org/html/2410.07461v1) | v1 Updated 2024-10-11T00:14:16Z | 同剪枝法也须绑定校准的任务分布/格式，稀疏率改后不能复用选择。 |
| [2410.07471v1](https://arxiv.org/html/2410.07471v1) | v1 Updated 2024-10-11T00:15:04Z | 用双层目标训练筛选分数，对完整微调和随机同量选择分开验。 |
| [2410.07484v1](https://arxiv.org/html/2410.07484v1) | v1 Updated 2024-10-11T00:17:47Z | 把 LLM 先验预测、模拟反馈、明示规则和 MPC 规划分开。 |
| [2410.07505v1](https://arxiv.org/html/2410.07505v1) | v1 Updated 2024-10-11T00:19:16Z | 用按行、按列幅度约束改变舍入归零区域，先按任务核质量。 |
| [2410.07513v1](https://arxiv.org/html/2410.07513v1) | v1 Updated 2024-10-11T00:19:45Z | 由同一条指令的增量约束给可控的正反回答，独立核遵循而非整体文风。 |
| [2410.07523v1](https://arxiv.org/html/2410.07523v1) | v1 Updated 2024-10-11T00:20:49Z | 以开发人口和示例组合的份额评价贡献，避免把独立相关度认成少样本价值。 |
| [2410.07524v1](https://arxiv.org/html/2410.07524v1) | v1 Updated 2024-10-11T00:20:51Z | 按复制组选择一份完整分片集合，独立修正全专家 softmax 后 Top-k 的总权重衰减。 |
| [2410.07531v1](https://arxiv.org/html/2410.07531v1) | v1 Updated 2024-10-11T00:21:39Z | 区分 RNG 产生、掩码消费及依赖，按硬件资源错开执行。 |
| [2410.07536v1](https://arxiv.org/html/2410.07536v1) | v1 Updated 2024-10-11T00:21:57Z | 无训练高分辨率外推中把条件先验和细节生成分时，区别稳定性与基模型提升。 |
| [2410.07553v1](https://arxiv.org/html/2410.07553v1) | v1 Updated 2024-10-11T00:23:56Z | 显式区别各方可见证据，检验一致对话是否真的修复不同观察。 |
| [2410.07563v1](https://arxiv.org/html/2410.07563v1) | v1 Updated 2024-10-11T00:24:38Z | 固定语料配比和训练阶段角色，保日文增益与其它量尺分开。 |
| [2410.07571v1](https://arxiv.org/html/2410.07571v1) | v1 Updated 2024-10-11T00:26:16Z | 即便良性图文数据适配，也值得把安全和可用性回归视为不同 gate。 |
| [2410.07590v1](https://arxiv.org/html/2410.07590v1) | v1 Updated 2024-10-11T00:27:41Z | 缓存离线块状态需要重定义在线 mask 与位置，而不是拼接任意前缀 KV。 |
| [2410.07610v1](https://arxiv.org/html/2410.07610v1) | v1 Updated 2024-10-11T00:30:20Z | 复用两个单模态 encoder，由有限配对数据学习可比较子空间。 |
| [2410.07627v1](https://arxiv.org/html/2410.07627v1) | v1 Updated 2024-10-11T00:32:14Z | 训练任务按策略邻域行进，以成对指标判断选择性作答。 |
| [2410.07672v1](https://arxiv.org/html/2410.07672v1) | v1 Updated 2024-10-11T00:37:02Z | 迭代利用弱教师与强学生的相互补充，另测教师和评估器差异。 |
| [2410.07698v1](https://arxiv.org/html/2410.07698v1) | v1 Updated 2024-10-11T00:39:16Z | 低秩投影改变扰动/梯度估计，并有子空间维数与重采样代价。 |
| [2410.07706v1](https://arxiv.org/html/2410.07706v1) | v1 Updated 2024-10-11T00:39:39Z | 分阶段标注、难度与技能切片，为少见目标的泛化提供一个可审核对照。 |
| [2410.07737v1](https://arxiv.org/html/2410.07737v1) | v1 Updated 2024-10-11T00:42:14Z | 将线上代理特征、训练期元监督和任务 shift 分开。 |
| [2410.07739v1](https://arxiv.org/html/2410.07739v1) | v1 Updated 2024-10-11T00:42:18Z | 软门控可在 LoRA 和 identity 间选择，下游增益与旧能力退步独立测。 |
| [2410.07745v1](https://arxiv.org/html/2410.07745v1) | v1 Updated 2024-10-11T00:42:47Z | 可在受控模拟中区分步骤奖励与全轨迹验证，避免终局分数归因给单步。 |
| [2410.07746v1](https://arxiv.org/html/2410.07746v1) | v1 Updated 2024-10-11T00:42:49Z | 拟合有噪训练点能与测试分类并存，条件依赖可识别的信号／噪声。 |
| [2410.07761v1](https://arxiv.org/html/2410.07761v1) | v1 Updated 2024-10-11T00:43:59Z | 在固定采样次数下把更多步放到并行近似误差大的区间。 |
| [2410.07763v1](https://arxiv.org/html/2410.07763v1) | v1 Updated 2024-10-11T00:44:02Z | 独立改变时序模块与时序损失，不能只归因于继承图像模型。 |
| [2410.07765v1](https://arxiv.org/html/2410.07765v1) | v1 Updated 2024-10-11T00:44:20Z | 按同一封闭网格环境将到达、步长及格式错误作为不同评估量。 |
| [2410.07799v1](https://arxiv.org/html/2410.07799v1) | v1 Updated 2024-10-11T00:46:50Z | 在随机初始化模型里，可用 Markov 注意力谱顶项解释新增的宽向秩效应。 |
| [2410.07819v1](https://arxiv.org/html/2410.07819v1) | v1 Updated 2024-10-11T00:49:05Z | 检验编辑后直接回忆、改写和条件推理各自过拟合。 |
| [2410.07839v1](https://arxiv.org/html/2410.07839v1) | v1 Updated 2024-10-11T00:52:53Z | 对同候选集合比较终答票数和轨迹语义权重，额外相似支路成本须单计。 |
| [2410.07840v1](https://arxiv.org/html/2410.07840v1) | v1 Updated 2024-10-11T00:52:54Z | 二进制隐变量引入编码约束，分报后验估计、重构与生成。 |
| [2410.07864v1](https://arxiv.org/html/2410.07864v1) | v1 Updated 2024-10-11T00:54:35Z | 物理具名的动作表示与跨机型数据可对齐，质量按任务/新环境另验。 |
| [2410.07896v1](https://arxiv.org/html/2410.07896v1) | v1 Updated 2024-10-11T00:57:10Z | 按带显式状态的子步骤训练和分任务验算，跨算子组合和普通提示另读。 |
| [2410.07959v1](https://arxiv.org/html/2410.07959v1) | v1 Updated 2024-10-11T01:02:03Z | 采用作者技术指标映射和检测覆盖差，避免把 benchmark 当法律合格判定。 |
| [2410.07985v1](https://arxiv.org/html/2410.07985v1) | v1 Updated 2024-10-11T01:03:21Z | 同一总体得分不能代替题型与难度进展，自动裁判对答案等价还需抽验。 |
| [2410.08020v1](https://arxiv.org/html/2410.08020v1) | v1 Updated 2024-10-11T01:05:54Z | 测试时微调在限制数据下，按条件不确定度共同选样而非独立取最近样本。 |
| [2410.08027v1](https://arxiv.org/html/2410.08027v1) | v1 Updated 2024-10-11T01:06:16Z | 所选度量、噪声支撑和形式隐私预算须一同解释，任务质量另看。 |
| [2410.08035v1](https://arxiv.org/html/2410.08035v1) | v1 Updated 2024-10-11T01:06:46Z | 输出不先走完整文本链时，仍要协调组级时钟、组内 token 预测与声码消费。 |
| [2410.08047v1](https://arxiv.org/html/2410.08047v1) | v1 Updated 2024-10-11T01:07:59Z | 将自然语言分解、受控一阶逻辑合成和可用形式证明分开测。 |
| [2410.08048v1](https://arxiv.org/html/2410.08048v1) | v1 Updated 2024-10-11T01:08:06Z | 用 rollout 价值训练 verifier，与终局标签、实验搜索预算和过估计分开。 |
| [2410.08067v1](https://arxiv.org/html/2410.08067v1) | v1 Updated 2024-10-11T01:14:37Z | 同一对好坏排序之外，各答案的绝对/分项质量可独立标注。 |
| [2410.08102v1](https://arxiv.org/html/2410.08102v1) | v1 Updated 2024-10-11T01:21:06Z | 把质量、多样性或领域配比的筛选边界同受控训练效果分开。 |
| [2410.08109v1](https://arxiv.org/html/2410.08109v1) | v1 Updated 2024-10-11T01:21:37Z | 按任务与量尺检查作者遗忘结果与副损，不把单个指标当删除证明。 |
| [2410.08115v1](https://arxiv.org/html/2410.08115v1) | v1 Updated 2024-10-11T01:21:59Z | 把标准协作拓扑的可读性、理解决策与 token 奖励分开。 |
| [2410.08119v1](https://arxiv.org/html/2410.08119v1) | v1 Updated 2024-10-11T01:22:15Z | 按误差依赖将量化层组为 block，另校视觉端。 |
| [2410.08133v1](https://arxiv.org/html/2410.08133v1) | v1 Updated 2024-10-11T01:23:22Z | 用同样事件但改顺序的任务检验模型使用上下文线索。 |
| [2410.08145v1](https://arxiv.org/html/2410.08145v1) | v1 Updated 2024-10-11T01:24:14Z | 让视觉给出的反常事实与语言先验相冲突，再测模型选择。 |
| [2410.08146v1](https://arxiv.org/html/2410.08146v1) | v1 Updated 2024-10-11T01:24:18Z | 过程奖励取相邻前缀下成功概率之差，与基模型 outcome 联用。 |
| [2410.08151v1](https://arxiv.org/html/2410.08151v1) | v1 Updated 2024-10-11T01:24:33Z | 对异步噪声级和复用前序短块分开评价，跨窗仍保状态与质量交界。 |
| [2410.08159v1](https://arxiv.org/html/2410.08159v1) | v1 Updated 2024-10-11T01:24:52Z | 借因果路径在每一步消费更多生成历史，比较同级去噪器的训练与采样。 |
| [2410.08165v1](https://arxiv.org/html/2410.08165v1) | v1 Updated 2024-10-11T01:25:15Z | 将视觉连通问题的逐步草稿当额外监督并比较测试泛化。 |
| [2410.08174v1](https://arxiv.org/html/2410.08174v1) | v1 Updated 2024-10-11T01:25:46Z | 为至少一项合格选答和候选集尺寸分配不同阶段的阈值。 |
| [2410.08182v1](https://arxiv.org/html/2410.08182v1) | v1 Updated 2024-10-11T01:26:10Z | 用已知视觉参考作为上游检索的诊断上限，再看模型是否消费。 |
| [2410.08184v1](https://arxiv.org/html/2410.08184v1) | v1 Updated 2024-10-11T01:26:14Z | 使用 IsoFLOP 小模型扫参数和数据，另验训练损失与采样效果。 |
| [2410.08193v1](https://arxiv.org/html/2410.08193v1) | v1 Updated 2024-10-11T01:26:47Z | 受测 token 级控制与原采样/训练式 DPO 分开展示，同时记每步评分费。 |
| [2410.08196v1](https://arxiv.org/html/2410.08196v1) | v1 Updated 2024-10-11T01:26:51Z | 把条件／推理表达和代码真正执行的结果保持同一份证据链。 |
| [2410.08202v1](https://arxiv.org/html/2410.08202v1) | v1 Updated 2024-10-11T01:27:12Z | 单栈中的视觉和文本选择分别拥有参数，各预训练阶段处理不同对齐能力。 |
| [2410.08209v1](https://arxiv.org/html/2410.08209v1) | v1 Updated 2024-10-11T01:27:26Z | 无额外 grounding 标签仍可测 token 到区域的定位，输出能力分多量尺。 |
| [2410.07383v1](https://arxiv.org/html/2410.07383v1) | v1 Updated 2024-10-11T00:08:25Z | 在固定基的梯度坐标下选择活跃更新，再与通常 LoRA 的预算对照。 |
| [2410.07456v1](https://arxiv.org/html/2410.07456v1) | v1 Updated 2024-10-11T00:13:36Z | 将必要性、充分性和可挑选的特征集合写成不同测试。 |
| [2410.07584v1](https://arxiv.org/html/2410.07584v1) | v1 Updated 2024-10-11T00:27:10Z | 用观测轨迹约束规划和隐状态，再让少量标动作只拟合控制端。 |
| [2410.07599v1](https://arxiv.org/html/2410.07599v1) | v1 Updated 2024-10-11T00:28:47Z | 用单向状态流和交替方向把跨块可见性、序列长度和速度拆开。 |
| [2410.07711v1](https://arxiv.org/html/2410.07711v1) | v1 Updated 2024-10-11T00:39:50Z | 将局部平滑尺度和采样误差分开，数值稳定性不代解释的正确性。 |
| [2410.07722v1](https://arxiv.org/html/2410.07722v1) | v1 Updated 2024-10-11T00:40:54Z | 明确词片与实体的坐标、候选构建接口，并把链接错漏传给最终检索。 |
| [2410.07771v1](https://arxiv.org/html/2410.07771v1) | v1 Updated 2024-10-11T00:44:32Z | 同一参数预算先确定注意力／FFN 不同 rank 敏感区，再比较初始化。 |
| [2410.07869v1](https://arxiv.org/html/2410.07869v1) | v1 Updated 2024-10-11T00:54:57Z | 把工作流的结构依赖与最终效果用不同量尺核。 |
| [2410.08017v1](https://arxiv.org/html/2410.08017v1) | v1 Updated 2024-10-11T01:05:42Z | 依场景保持已训练高斯表示，对其属性编码、尺寸和画面保真分别计。 |
| [2410.08172v1](https://arxiv.org/html/2410.08172v1) | v1 Updated 2024-10-11T01:25:38Z | 生成更多任务不代每个轨迹完整，评价与真实台架需独立。 |
| [2410.08201v1](https://arxiv.org/html/2410.08201v1) | v1 Updated 2024-10-11T01:27:05Z | 按 activation 路由到小 SAE，整体特征容量与每样本执行预算可以分别增长。 |
| [2410.08207v1](https://arxiv.org/html/2410.08207v1) | v1 Updated 2024-10-11T01:27:22Z | 用实际噪声或掩码轨迹对目标重构，不能只保存 seed 或把编辑等同重放。 |
| [2410.08211v1](https://arxiv.org/html/2410.08211v1) | v1 Updated 2024-10-11T01:27:31Z | 领域内已知类别下为每类增加多来源文本，不把标签派生过程当作免监督。 |
| [2403.09919v4](https://arxiv.org/html/2403.09919v4) | v4 Updated 2024-10-11T00:12:02Z · [前版](https://arxiv.org/html/2403.09919v3) | 给已有 RNN draft／动态树验证补 TensorRT-LLM 受测 QPS 和静态 TP 执行证据。 |
| [2404.04793v2](https://arxiv.org/html/2404.04793v2) | v2 Updated 2024-10-11T00:31:05Z · [前版](https://arxiv.org/html/2404.04793v1) | 分清早版 decode 查表与新补 Cosine/K-means 校准引入的前置计时。 |
| [2406.06564v2](https://arxiv.org/html/2406.06564v2) | v2 Updated 2024-10-11T00:35:47Z · [前版](https://arxiv.org/html/2406.06564v1) | 新增同文件 ReLoRA／GaLore 配置和周期重置的局部现象。 |
| [2407.20143v2](https://arxiv.org/html/2407.20143v2) | v2 Updated 2024-10-11T00:54:23Z · [前版](https://arxiv.org/html/2407.20143v1) | 新增训练或评估前独立下载、重分片、回传的实测代价，和保存吞吐分开。 |
| [2407.19580v2](https://arxiv.org/html/2407.19580v2) | v2 Updated 2024-10-11T01:23:52Z · [前版](https://arxiv.org/html/2407.19580v1) | 把旧 mini-batch 梯度匹配扩到数据 mixture 和 Adam 归一，新增明确的数据质量条件。 |
| [2407.20179v2](https://arxiv.org/html/2407.20179v2) | v2 Updated 2024-10-11T01:24:04Z · [前版](https://arxiv.org/html/2407.20179v1) | 增 App.I 冻结特征的 3D 探针，与 v1 已有机器人动作评价分开。 |
| [2408.16326v2](https://arxiv.org/html/2408.16326v2) | v2 Updated 2024-10-11T00:34:56Z · [前版](https://arxiv.org/html/2408.16326v1) | 已有错误定位外，增加推理中自检启停、批内投票和训练数据分阶段控制。 |
| [2406.11915v2](https://arxiv.org/html/2406.11915v2) | v2 Updated 2024-10-11T01:15:45Z · [前版](https://arxiv.org/html/2406.11915v1) | 新增与同一程序规范相连的验证路径及小模型的可行反例。 |
| [2406.07138v2](https://arxiv.org/html/2406.07138v2) | v2 Updated 2024-10-11T00:38:07Z · [前版](https://arxiv.org/pdf/2406.07138v1) | 增加 LoRA、QLoRA 与 CREAM 的 LongBench 相容性对照，显示宏均值掩盖代码／合成任务。 |
| [2406.05816v3](https://arxiv.org/html/2406.05816v3) | v3 Updated 2024-10-11T00:56:42Z · [前版](https://arxiv.org/html/2406.05816v2) | 在 50M C4 自回归系统中重测线性、HYLA、softmax 三条路径。 |
| [2405.19332v2](https://arxiv.org/html/2405.19332v2) | v2 Updated 2024-10-11T00:09:58Z · [前版](https://arxiv.org/html/2405.19332v1) | 给旧 self-exploration 补 realizability、比值边界及条件累计 regret。 |
| [2404.07983v2](https://arxiv.org/html/2404.07983v2) | v2 Updated 2024-10-11T01:26:56Z · [前版](https://arxiv.org/html/2404.07983v1) | 改 98 模型 Kendall 检验，补同训练语料控制与相反相关。 |
| [2312.16903v3](https://arxiv.org/html/2312.16903v3) | v3 Updated 2024-10-11T00:49:49Z · [前版](https://arxiv.org/html/2312.16903v2) | 新增把 Xavier 和 shortcut 缩放交叉的损失、梯度及 PPL 回归。 |
| [2406.09265v2](https://arxiv.org/html/2406.09265v2) | v2 Updated 2024-10-11T01:01:01Z · [前版](https://arxiv.org/html/2406.09265v1) | 加入未激活多数和不同随机比例的停用基线，查看任务相对损害。 |
| [2403.12242v3](https://arxiv.org/html/2403.12242v3) | v3 Updated 2024-10-11T01:21:32Z · [前版](https://arxiv.org/html/2403.12242v2) | 加入固定评分器和候选下参考是否可见的配对条件。 |

## 相同家族、已关闭和独立保留

- Omni-MATH [9 月作者数据发布](https://github.com/KbsdJames/Omni-MATH)已给题库规模和分层定位。10-11 的 [arXiv v1](https://arxiv.org/html/2410.07985v1)只取 §§2.4、3、4 的裁判与分项实验，不重领题库规模。作者仓把论文日标 10-10，本窗使用周四纽约晚到周五北京时间的 arXiv 公开角色。
- 历史模型与阶段材料分别处理。PaliGemma [v1](https://arxiv.org/html/2407.07726v1) → [v2](https://arxiv.org/html/2407.07726v2) 原 v1 已有 linear/MLP connector 消融及退步，所见大部分是重排和引文，未再采新机制。HELMET [原 v1 PDF](https://arxiv.org/pdf/2410.02694v1) → [v2](https://arxiv.org/html/2410.02694v2) 已有 RAG/重排、ICL、任务分层和模型评估原核心，不因后改排而重计。PEDANTS [v3](https://arxiv.org/html/2402.11161v3) → [v4](https://arxiv.org/html/2402.11161v4) 的两级类别先验、七数据集与数值题弱点已在 v3，亦承接[早日独立处理](../../02/README.md)，当前仅重排及补述。DPO/PPO 2404.10719v2→v3、EvolveDirector 2410.07133v1→v2、quanda 2410.07158v1→v2、Twisted SMC 2410.01920v2→v3 和 Inner Lexicon 2410.05864v1→v2 对读未见可改变原验收的新增部分。
- [2410.03558v2](https://arxiv.org/html/2410.03558v2) 的传统 U-Net 激活 Fig.15 在 [v1](https://arxiv.org/html/2410.03558v1) 已有，引用号、附录组织和扩展说明不单独采用。[2312.16903v3](https://arxiv.org/html/2312.16903v3) 的 Post-LN 及 13B 都曾在 [v2](https://arxiv.org/html/2312.16903v2)，证据应区分 350M、1.7B 和 13B。本次仅采用新增 Xavier 初始化对照，原结果不重领。[2409.15934v2](https://arxiv.org/html/2409.15934v2) 的普通售后流程 Figure 2 重排没有新的同控判断，止于已有流程验证。
- 全文对读未锁定新增关键结果的代表含 MM-NIAH [v1 PDF](https://arxiv.org/pdf/2406.07230v1) → [v2](https://arxiv.org/html/2406.07230v2) 原有图文 needle 和 RAG 对照，FiDeLiS [v1 PDF](https://arxiv.org/pdf/2405.13873v1) → [v2](https://arxiv.org/html/2405.13873v2) 已有路径检索与 embedding／束搜索分账，MLAE [v1 PDF](https://arxiv.org/pdf/2405.18897v1) → [v2](https://arxiv.org/html/2405.18897v2) 已报 RTX 3090 分组和切换基线。
- 本窗实体范围变化与安全限制。2410.07283、2410.07573、2410.07582、2410.07848、2410.07981、2410.08024、2410.08074、2410.08134 仅收身份/题目主题，不读取、转录或采用操作过程。包括侵入、隐私信息提取、风险动作或分子／蛋白等超范围技术。2410.07189/.07190 EEG、.07434/.07460 临床视觉应用、.07234 金融领域局部套用、.07265 硬件综述、.07824 遥感综述在早层结束。对本日批量中已成功回传但明确后停的 .07582、.08074、.08134 只由元数据身份保留，这些全文未用作证据。
- 已读精确题摘／需时原方法仍不满足窄设计差的代表：SAMT 2410.07407 空间映射的性能证据主要硬件模型，多层风险和硬件执行尚不足以作项目新验收。.07593 与 .07884 属性代理的标签和有限指标未改变现有审阅判据。.07652 对六分类的 prompt tuning 作用随锚模型和语料，未有可迁移任务范围。.07994 普通 RL 动态模型扩展实证混合容量和 replay。.08014 服务级联的隐私主张是代理。.08037/.08126 在封闭小环境换术语与流程，未见与原记忆／归纳约束独立的新失败分界。.08085 主要现有 KG-RAG 的应用分数。.08105 多轮代码的有限局部体现已有执行验证。.08197 工具文档调整未见新授权或正确性条件，且外部效果不在采入范围。
- [FiT 2402.12376v3](https://arxiv.org/abs/2402.12376v3) 的官方状态是作者已撤回（1 KB），明示没有 PDF，而非一般访问故障。撤回版排除。v4 恢复原 FiT，后来的 [FiTv2 新家族](https://arxiv.org/abs/2410.13925v1)另留实际公开日，不倒填。S-ATLAS [v2](https://arxiv.org/html/2402.15368v2) → [v3 PDF](https://arxiv.org/pdf/2402.15368v3) 可读。旧论文已有分布式置信集合、求助策略、模型比较和大规模普通仿真，v3 编排和修改后的有限测项不支持多个物理系统的正确性。AppAgent 官方 [v3 历史](https://arxiv.org/abs/2408.11824v3)证 v2 撤回（1 KB），v2 的 HTML/PDF 都 404，v3 PDF 回出。与[前一可用 v1 PDF](https://arxiv.org/pdf/2408.11824v1)逐行对照，PDF 文本各为 1,565 行，差别都在首八行版本印与署名联系方式。方法、表格和实验已在 v1，关闭本次修订。其它已停 OpenReview 不打开。

- RDT-1B 作者 Hub [历史](https://huggingface.co/robotics-diffusion-transformer/rdt-1b/commits/main)保 08-27T06:12:29Z 上传以及 10-11T08:45:29Z README 更新。[8 月原卡](https://huggingface.co/robotics-diffusion-transformer/rdt-1b/blob/88d037304bcb84dab3eaab5254535d3d4702fb1f/README.md)已有宽泛「融合 RGB 与指令、动作块」描述，Wayback 08-27→10-11 的 CDX 无可见记录，未把已有对象时间等同创刊公开。精确 [10-11 作者正文](https://arxiv.org/html/2410.07864v1) 的受测动作空间和架构机制在本窗单列，代码和权重首次公开时间均未断言。


- 独立前后版本对读抽查：[DialSim 2406.13144v2](https://arxiv.org/html/2406.13144v2) 的 6 秒和不限时协议及其尺寸取舍，在 [v1 §§3–4/T3–4/App.J](https://arxiv.org/html/2406.13144v1) 已有证据，新模型换代不证明新时延机制。[Thread 2406.13372v2](https://arxiv.org/html/2406.13372v2) 的选择开关数值及历史作用已在 [v1 §5/T4/App.E](https://arxiv.org/html/2406.13372v1)；[AKEW 2402.18909v2](https://arxiv.org/html/2402.18909v2) 的非结构化事实输入已在 [v1 T3–5](https://arxiv.org/html/2402.18909v1)；[CoT SCM 2402.16048v2](https://arxiv.org/html/2402.16048v2) 的四结构和 ICL／SFT 对照在 [v1 T1–5](https://arxiv.org/html/2402.16048v1)，追加说明未提供独立的内部因果识别。[DTM 2401.00254v3](https://arxiv.org/html/2401.00254v3) 改排的迁移网格与超像素消融已在 [v2 §5.4 与附录 B](https://arxiv.org/html/2401.00254v2)，这些事件不重复入选。

- 补检未纳入：Agent S [作者项目](https://simular.ai/agent-s) 与 [作者原仓](https://github.com/simular-ai/Agent-S) 的当前记录称 2024-10-10 已发布 paper+code。[arXiv v1](https://arxiv.org/html/2410.08164v1) 在本窗有可信登记，但原项目同核及日期冲突没有足够同期原件切开，原域 Wayback 09-24→10-11 CDX 空。只在获具时同期原发布与可比正文后定点重开。不涉及操作路线。DelTA 2410.08143 仅具体翻译工作流，3DGS 2410.08129 只核渲染器可见性且不支持系统结论，暂记筛除。
