# 2024-10-17 精确原件身份与筛选

北京时间目标 2024-10-16。以下是[覆盖及日期边界](SOURCE_NOTES.md)内可单独核证的原论文或发行物。原日榜缺口不由 DOI 日期字段补齐。

## 当窗采用的精确差额

| 原件 | 时间角色 | 本窗差异 |
| --- | --- | --- |
| [Anthropic Python 0.36.1：两 beta 资源的默认协议与调用者覆盖](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.36.1) | 经过明确当窗时间的原作者公告或发行件 | 维护默认标记、类型参数组合和显式 header 三条 SDK 路径的兼容关系。 |
| [Mistral Ministral 3B/8B：公告、启用路径与可读配置分开](https://mistral.ai/news/ministraux/) | 经过明确当窗时间的原作者公告或发行件 | 在小型模型族发行中守住服务型、上下文声明和 8B 工件兼容边界。 |
| [2410.10846v1](https://arxiv.org/html/2410.10846v1) | v1 Updated 2024-10-16T00:00:50Z | 先用事后 oracle 测相同预算的可行分配，再测部署可用的预测 route。 |
| [2410.10849v1](https://arxiv.org/html/2410.10849v1) | v1 Updated 2024-10-16T00:00:56Z | 分别用 Sigmoid STE 和 SoftClamp 改写反向近似，再核硬整数产物的质量。 |
| [2410.10854v1](https://arxiv.org/html/2410.10854v1) | v1 Updated 2024-10-16T00:01:04Z | 在固定试题上用多人判断量化答案歧义，检查难度分母。 |
| [2410.10855v1](https://arxiv.org/html/2410.10855v1) | v1 Updated 2024-10-16T00:01:05Z | 区别图文模型在不同基础空间信息上受限的条件。 |
| [2410.10858v1](https://arxiv.org/html/2410.10858v1) | v1 Updated 2024-10-16T00:01:10Z | 用同一题的分支认可／惩罚训练，避免由单轨迹推探索。 |
| [2410.10870v1](https://arxiv.org/html/2410.10870v1) | v1 Updated 2024-10-16T00:01:35Z | 给继续预训练后同结构的模型叠加旧任务增量，和在新基座重新微调的结果对照。 |
| [2410.10877v1](https://arxiv.org/html/2410.10877v1) | v1 Updated 2024-10-16T00:01:46Z | 对同一候选数据核打分系统、训练人口和目标模型表现。 |
| [2410.10879v1](https://arxiv.org/html/2410.10879v1) | v1 Updated 2024-10-16T00:01:49Z | 成对数据的覆盖如何随罕见词和删除率变化需要与下游特征分开测。 |
| [2410.10894v1](https://arxiv.org/html/2410.10894v1) | v1 Updated 2024-10-16T00:02:09Z | 测试时适配用更保守的熵目标，另测置信和正确。 |
| [2410.10912v1](https://arxiv.org/html/2410.10912v1) | v1 Updated 2024-10-16T00:02:41Z | 比较层间不同剪枝率和统一剪枝率在同类模型／预算下的适用边界。 |
| [2410.10926v1](https://arxiv.org/html/2410.10926v1) | v1 Updated 2024-10-16T00:03:20Z | 拆客户端筛选人口、通信与每轮实际更新分母。 |
| [2410.10934v1](https://arxiv.org/html/2410.10934v1) | v1 Updated 2024-10-16T00:03:33Z | 用明确步骤和只读运行证据对照人评，分别看效果、失败分布和成本。 |
| [2410.10989v1](https://arxiv.org/html/2410.10989v1) | v1 Updated 2024-10-16T00:06:07Z | 原代码已有，作者本次技术稿新增分核和训练图的可比条件。 |
| [2410.10998v1](https://arxiv.org/html/2410.10998v1) | v1 Updated 2024-10-16T00:06:47Z | 把函数逆向、未给出的规则和多轮询问费用分开。 |
| [2410.11001v1](https://arxiv.org/html/2410.11001v1) | v1 Updated 2024-10-16T00:06:55Z | 将来源记录和建图关系分开，比较长上下文中的压缩损失。 |
| [2410.11042v1](https://arxiv.org/html/2410.11042v1) | v1 Updated 2024-10-16T00:09:36Z | 在受测语言模型隐藏态测拓扑持续性，再与任务规则分开。 |
| [2410.11055v1](https://arxiv.org/html/2410.11055v1) | v1 Updated 2024-10-16T00:10:04Z | 在合成错答案池中区分不同失败程度，独立记录无正确示范条件。 |
| [2410.11087v1](https://arxiv.org/html/2410.11087v1) | v1 Updated 2024-10-16T00:11:47Z | 整体图文配对和区域语义关联不是同一监督。 |
| [2410.11097v1](https://arxiv.org/html/2410.11097v1) | v1 Updated 2024-10-16T00:12:24Z | 直接把受测语音量尺纳入目标，再核速度、人评和退步。 |
| [2410.11114v1](https://arxiv.org/html/2410.11114v1) | v1 Updated 2024-10-16T00:13:10Z | 针对少见预期情形作受控采样，不能把选择的人口当真实部署分布。 |
| [2410.11135v1](https://arxiv.org/html/2410.11135v1) | v1 Updated 2024-10-16T00:15:30Z | 选择能初始模拟 attention 读写结构的参数，再对照相同状态预算的召回。 |
| [2410.11143v1](https://arxiv.org/html/2410.11143v1) | v1 Updated 2024-10-16T00:16:20Z | 用受限遗忘集合看损失变化对保留的作用，保持真正删除需独立证据。 |
| [2410.11149v1](https://arxiv.org/html/2410.11149v1) | v1 Updated 2024-10-16T00:17:17Z | 复用已有训练统计和局部沿程曲率信息，和额外 Jacobian 路径对照。 |
| [2410.11163v1](https://arxiv.org/html/2410.11163v1) | v1 Updated 2024-10-16T00:18:26Z | 启用多个 compatible checkpoint 对同一效用做有界优化，将选中效果和测试迁移分开。 |
| [2410.11179v1](https://arxiv.org/html/2410.11179v1) | v1 Updated 2024-10-16T00:19:48Z | 把激活解释的通信代价显式纳入字典选择，另验可解释性指标。 |
| [2410.11190v1](https://arxiv.org/html/2410.11190v1) | v1 Updated 2024-10-16T00:21:18Z | 检验多模态输入与独立语音输出的时钟，核双工时怎样观测到打断。 |
| [2410.11203v1](https://arxiv.org/html/2410.11203v1) | v1 Updated 2024-10-16T00:25:14Z | 按真实块共享指数和 DAG 传播上游量化误差，再决定后续块权重。 |
| [2410.11217v1](https://arxiv.org/html/2410.11217v1) | v1 Updated 2024-10-16T00:26:26Z | 按照同一生成内容核引用关联、存在和日期的各类错误。 |
| [2410.11222v1](https://arxiv.org/html/2410.11222v1) | v1 Updated 2024-10-16T00:26:31Z | 门控几何与表达的参数学习条件需要另证，避免从 attention 同义性外推。 |
| [2410.11242v1](https://arxiv.org/html/2410.11242v1) | v1 Updated 2024-10-16T00:28:25Z | 将输入控制、视觉存在性和问答评分分开构造。 |
| [2410.11268v1](https://arxiv.org/html/2410.11268v1) | v1 Updated 2024-10-16T00:30:23Z | 在受限线性任务里，循环深度可执行多步内在梯度计算，能力的边界取决于数据与参数。 |
| [2410.11275v1](https://arxiv.org/html/2410.11275v1) | v1 Updated 2024-10-16T00:30:50Z | 有可利用子空间时比较学习到该结构与生成逼近，而不是仅看估计参数少。 |
| [2410.11289v1](https://arxiv.org/html/2410.11289v1) | v1 Updated 2024-10-16T00:31:35Z | 记录何时可以减少活动更新维数仍保收敛方向，另核近似引入的偏差。 |
| [2410.11303v1](https://arxiv.org/html/2410.11303v1) | v1 Updated 2024-10-16T00:32:55Z | 同预算下对比分布代表性、单样本相似度与重复案例。 |
| [2410.11305v1](https://arxiv.org/html/2410.11305v1) | v1 Updated 2024-10-16T00:33:05Z | W4A4 起草，W4A16 取得同前缀 top-1，再覆盖已确认位置的低精度 KV。 |
| [2410.11315v1](https://arxiv.org/html/2410.11315v1) | v1 Updated 2024-10-16T00:34:26Z | 用生成的答案和选段分工测试提取器，避免闭环自证。 |
| [2410.11321v1](https://arxiv.org/html/2410.11321v1) | v1 Updated 2024-10-16T00:34:48Z | 检索花费、读到正确模态和最终回答需各量。 |
| [2410.11366v1](https://arxiv.org/html/2410.11366v1) | v1 Updated 2024-10-16T00:38:07Z | 对同一查询比较生成形式和应复制的底层实体词。 |
| [2410.11371v1](https://arxiv.org/html/2410.11371v1) | v1 Updated 2024-10-16T00:38:54Z | 用含噪数据调整教师／学生的监督，独立核 sealed SQL 执行任务。 |
| [2410.11374v1](https://arxiv.org/html/2410.11374v1) | v1 Updated 2024-10-16T00:39:34Z | 同输入-编辑文本的预期保留和需修改区域分别打分。 |
| [2410.11414v1](https://arxiv.org/html/2410.11414v1) | v1 Updated 2024-10-16T00:42:21Z | 检索提供正确材料时，模型仍可能依赖原有参数，需逐来源判定检测条件。 |
| [2410.11417v1](https://arxiv.org/html/2410.11417v1) | v1 Updated 2024-10-16T00:42:27Z | 分短时、长时记忆与视觉 token 输出数，通过固定任务看信息丢失。 |
| [2410.11437v1](https://arxiv.org/html/2410.11437v1) | v1 Updated 2024-10-16T00:44:12Z | 成对设计简单和困难问法，区分 model error 与题面不一致。 |
| [2410.11439v1](https://arxiv.org/html/2410.11439v1) | v1 Updated 2024-10-16T00:44:17Z | 把生成目标和观测条件写到同采样框架，保不同条件的假设。 |
| [2410.11451v1](https://arxiv.org/html/2410.11451v1) | v1 Updated 2024-10-16T00:45:07Z | 对已训练检查点分报梯度、权重和激活，保不同层和尺寸的稳定时间。 |
| [2410.11462v1](https://arxiv.org/html/2410.11462v1) | v1 Updated 2024-10-16T00:45:41Z | 通过受控输入几何干预比较 token 频率、表征与模型任务分数。 |
| [2410.11469v1](https://arxiv.org/html/2410.11469v1) | v1 Updated 2024-10-16T00:46:01Z | 新的局部权重更新对已有编辑可能重复破坏，按方向和任务单测。 |
| [2410.11538v1](https://arxiv.org/html/2410.11538v1) | v1 Updated 2024-10-16T00:50:06Z | 固定场景文本条件，同窗口分读字符、位置和多步判断。 |
| [2410.11540v1](https://arxiv.org/html/2410.11540v1) | v1 Updated 2024-10-16T00:50:11Z | 分别验客户端的指令—答案对齐质量、样本录入顺序和通信轮表现。 |
| [2410.11551v1](https://arxiv.org/html/2410.11551v1) | v1 Updated 2024-10-16T00:51:02Z | 显式近似协方差给可控更新，独立量其计算、状态与初值。 |
| [2410.11582v1](https://arxiv.org/html/2410.11582v1) | v1 Updated 2024-10-16T00:55:28Z | 在共享模型里按各模态缺口调整训练，影响整体不确定性仍需校准。 |
| [2410.11584v1](https://arxiv.org/html/2410.11584v1) | v1 Updated 2024-10-16T00:55:43Z | 少样本偏好标签可调普通台架动作，任务长程误差和真实执行分别保预算。 |
| [2410.11594v1](https://arxiv.org/html/2410.11594v1) | v1 Updated 2024-10-16T00:56:25Z | 以各选项对应的理由为反事实条件，验证输出侧置信能否预测评分误差。 |
| [2410.11648v1](https://arxiv.org/html/2410.11648v1) | v1 Updated 2024-10-16T01:00:41Z | 比较同积分方案的重算梯度、连续伴随数值误差和可逆状态存储。 |
| [2410.11654v1](https://arxiv.org/html/2410.11654v1) | v1 Updated 2024-10-16T01:01:06Z | 增加层时区分功能保持、继续训练和延迟增量。 |
| [2410.11665v1](https://arxiv.org/html/2410.11665v1) | v1 Updated 2024-10-16T01:01:38Z | 在相同任务中分分辨率、视觉表示成本和实际回答质量。 |
| [2410.11672v1](https://arxiv.org/pdf/2410.11672v1) | v1 Updated 2024-10-16T01:02:33Z | 做低成本文本特征诊断，检查题集中的标签先验和模型真实能力是否混杂。 |
| [2410.11677v1](https://arxiv.org/html/2410.11677v1) | v1 Updated 2024-10-16T01:03:05Z | 把参考相对目标、产生数据、整对概率与独立质量放在不同坐标。 |
| [2410.11687v1](https://arxiv.org/html/2410.11687v1) | v1 Updated 2024-10-16T01:03:30Z | 将线性递归的可解动力学与训练条件分开，避免直接外推非线性模型。 |
| [2410.11710v1](https://arxiv.org/html/2410.11710v1) | v1 Updated 2024-10-16T01:04:48Z | 分开单次结构正确、组合顺序及封闭任务结果。 |
| [2410.11720v1](https://arxiv.org/html/2410.11720v1) | v1 Updated 2024-10-16T01:05:39Z | 多或少一个 checksum 不能代注意力查错语义。分为常见错误类型和受限恢复条件。 |
| [2410.11758v1](https://arxiv.org/html/2410.11758v1) | v1 Updated 2024-10-16T01:09:03Z | 视觉变化出 latent 动作不等机器人控制量，两阶段必须保配对身份。 |
| [2410.11767v1](https://arxiv.org/html/2410.11767v1) | v1 Updated 2024-10-16T01:09:40Z | 用结构已知的玩具输入将 latent 与中间任务的多个变量分开。 |
| [2410.11772v1](https://arxiv.org/html/2410.11772v1) | v1 Updated 2024-10-16T01:10:00Z | 把 layer importance 代理、选中层和实际任务预算分开。 |
| [2410.11779v1](https://arxiv.org/html/2410.11779v1) | v1 Updated 2024-10-16T01:10:20Z | 用限定解码代理测视觉词语纠错，另验常规生成误报。 |
| [2410.11805v1](https://arxiv.org/html/2410.11805v1) | v1 Updated 2024-10-16T01:12:30Z | 在封闭数据中分别给工具选择、调用顺序、普通参数和嵌套参数打分。 |
| [2410.11817v1](https://arxiv.org/html/2410.11817v1) | v1 Updated 2024-10-16T01:13:12Z | 给同一图文生成测语义覆盖、画面和提示长度的不同影响。 |
| [2410.11829v1](https://arxiv.org/html/2410.11829v1) | v1 Updated 2024-10-16T01:13:58Z | 多视觉层的高低尺度是不同输入，融合过程和任务成功须单验。 |
| [2410.11834v1](https://arxiv.org/html/2410.11834v1) | v1 Updated 2024-10-16T01:14:23Z | 配对同物体、同位形的 Soft Bubble 深度与 GelSlim RGB 触觉信号核有限跨设备迁移。 |
| [2406.11939v2](https://arxiv.org/html/2406.11939v2) | v2 Updated 2024-10-16T00:05:29Z · [前版](https://arxiv.org/html/2406.11939v1) | 增加 WildChat 采样基线和样式干预，测分离度与参照协议敏感性。 |
| [2407.18242v2](https://arxiv.org/html/2407.18242v2) | v2 Updated 2024-10-16T01:14:27Z · [前版](https://arxiv.org/html/2407.18242v1) | 加入 factor-state 的 efficient mode，与 full 等效梯度状态作同协议权衡。 |
| [2312.09608v2](https://arxiv.org/html/2312.09608v2) | v2 Updated 2024-10-16T00:36:25Z · [前版](https://arxiv.org/html/2312.09608v1) | 原版已有 encoder 复用和 ControlNet 边缘／涂鸦对照；补 DeepCache／CacheMe 和特定 ControlNet Edge 的 DeepCache 直接参照。 |
| [2406.00977v2](https://arxiv.org/html/2406.00977v2) | v2 Updated 2024-10-16T00:15:25Z · [前版](https://arxiv.org/html/2406.00977v1) | 新增 336 先降采样再放大和直接原分辨率裁剪的受控比较。 |
| [2405.14908v3](https://arxiv.org/html/2405.14908v3) | v3 Updated 2024-10-16T00:27:50Z · [前版](https://arxiv.org/html/2405.14908v2) | 增加末训练步排除与验证分布外推，按域报告预测误差。 |
| [2406.01584v3](https://arxiv.org/html/2406.01584v3) | v3 Updated 2024-10-16T00:19:16Z · [前版](https://arxiv.org/html/2406.01584v2) | 增加长宽标签训练和几何框误差的受控消融。 |
| [2406.02536v2](https://arxiv.org/html/2406.02536v2) | v2 Updated 2024-10-16T01:06:19Z · [前版](https://arxiv.org/html/2406.02536v1) | 增加同模型 MMLU 与时间重排的联合回归，核局部隐藏维度缩放代价。 |
| [2410.01756v2](https://arxiv.org/html/2410.01756v2) | v2 Updated 2024-10-16T01:11:01Z · [前版](https://arxiv.org/html/2410.01756v1) | 新增相同 token 长度下的强判别器和均衡调节消融，分别看 rFID、gFID。 |
| [2402.11187v2](https://arxiv.org/html/2402.11187v2) | v2 Updated 2024-10-16T00:20:38Z · [前版](https://arxiv.org/html/2402.11187v1) | 补同一 30% 压缩率的 70B 多基准与未剪原型差距。 |
| [2407.17695v2](https://arxiv.org/html/2407.17695v2) | v2 Updated 2024-10-16T01:05:07Z · [前版](https://arxiv.org/html/2407.17695v1) | 新增 MiniHack 封闭导航的结果和模块删除对照，保单项反侧。 |
| [2405.15302v2](https://arxiv.org/html/2405.15302v2) | v2 Updated 2024-10-16T00:37:17Z · [前版](https://arxiv.org/html/2405.15302v1) | 给 v1 受控符号模型补随机与单位扰动的配对及随机 token 反例。 |
| [2410.11081v1](https://arxiv.org/html/2410.11081v1) | v1 Updated 2024-10-16T00:11:28Z · 同一 findable DOI 注册 02:21:06Z | 新增轨迹切向目标与适度归一化及分时刻权重，Fig.5 可区分数值网格和梯度稳定机制。10-23 博客另属延迟证据。 |

## 同家族、明确排除与外部保留

- [Liger 0.3.1 wheel](https://pypi.org/pypi/liger-kernel/0.3.1/json) 首轮实际上传 10-01T20:55:58.974796Z，早已有融合实现。现 [v1 技术文](https://arxiv.org/html/2410.10989v1) 仅取原核方法与受控数值／运行证据，不重计软件功能。当前项目文案标记的 10-21 角色与精确 v1 更新分开。
- [Mini-Omni2 作者 assets 历史](https://huggingface.co/api/models/gpt-omni/mini-omni2/commits/main) 的首次对象 10-15T14:08Z、权重上传 14:16:58Z，BJT 10-15；README 10-17T07:15Z。对象时间自身不认证当日公众可用。10-16 只采用 [技术文 v1](https://arxiv.org/html/2410.11190v1) 的精确机制／测试。LAPA [作者项目](https://latentactionpretraining.github.io/)可读，本轮只核独立原稿，所见未锁定更早同等技术文本日期；CoRL 论坛不触发。
- [TemporalBench 2410.10818v2](https://arxiv.org/html/2410.10818v2) 与 [v1](https://arxiv.org/html/2410.10818v1) 对读，单帧／文本困难、长短时分别报及多帧对照原本已有。v2 附表布局有移动，T8 多单帧 LLaVA 一个表现切片，但不起独立的评价边界。无重要修订。[MiPS 2402.02658v2](https://arxiv.org/html/2402.02658v2) 的 PaLM 2-S 训练与跨 PaLM 2-L、gpt-turbo 验证在 [v1 §4.7/T5](https://arxiv.org/html/2402.02658v1) 已有，只补限制与组织。[多类偏好 2409.07268v2](https://arxiv.org/html/2409.07268v2) 的 tied label、四个 baseline 及 27.34% 汇总原 [v1](https://arxiv.org/html/2409.07268v1) 已有，本次主要细化案例和曲线，无再次评分。
- 后续对读的维持排除。GOVERN 2405.03764v2 的二分类、teacher 优于 student 假设的 proof 已在 v1，本次移入附录。2406.11890v2 的 MLSM/TTF 联合实验 T5 在 v1 Appendix T6 已有，未重领。2310.15719v2 的原确定性 cosine 近似、逐位 gate 及随机 rank-1 对照同见 v1，仅把 AReLiT 命名替换为 AGaLiTe 和重组。
- 真人编程评价 [2404.02806v2](https://arxiv.org/html/2404.02806v2) 和 [v1](https://arxiv.org/html/2404.02806v1) 已共同区分 autocomplete/chat、完成时间、通过率、复制和接受率，题目分组与 TLX 早版具证。新增示例及重写不另列。MambaIR [2402.15648v3](https://arxiv.org/html/2402.15648v3) 对读 [v2](https://arxiv.org/html/2402.15648v2)，原 scan-mode 及 RSSB 消融保留，组织和表号调整不重收为新机制。SANA 2410.10629v2、4-LEGS 2410.10719v2、LoRA GL-equivariant 2410.04207v2、Rethinking Reward Model 2410.05584v2、MTL-LoRA 2410.09437v2、LongHalQA 2410.09962v2、长输出 2410.10210v2 前后全文版本印、摘要／作者或少量措辞调整，不为当窗重要修订。
- [FiT 2402.12376v4 原 PDF](https://arxiv.org/pdf/2402.12376v4) 2,498,922 B 与 [v1 原 PDF](https://arxiv.org/pdf/2402.12376v1) 同字节长度但不同 SHA256。PDFKit 提取各 1,145 行，逐行改动仅版本印。此前 [v2](https://arxiv.org/pdf/2402.12376v2) 已是 9,220,815 B FiTv2 过渡稿，[v3](https://arxiv.org/abs/2402.12376v3) 作者撤回。v4 恢复原 FiT 内容，确认无新增论文机制。后到独立 ID [2410.13925](https://arxiv.org/abs/2410.13925v1) 单独判断同族日期，当前不倒填。
- [Ada-K 2410.10456v2](https://arxiv.org/abs/2410.10456v2) 精确原记录写作者撤回，1 KB，精确 HTML/PDF 均 404，只认撤回事件。异构 MARL [2408.06503v1](https://arxiv.org/pdf/2408.06503v1) 精确 HTML 503 后取官方 PDF 200（1,069,829 B），对 [v2](https://arxiv.org/html/2408.06503v2) 比对：旧文已给 team/self、两种环境、图邻居奖励诊断与 1–16 agents，所见 v2 重排扩写，无重要机制新增。
- 明确范围外的代表：2410.10826 临床成像、.10901 医疗领域适配、.11550 药研发、.11761 病理导航、.11686/.11795 综述；.11283、.11459、.11533、.11639 只认元数据范围，不采用攻击构造、规避或可执行细节。工具和普通开发任务只采封闭任务、可核评价边界；机器人论文只采良性受控台架。题目／题摘不支持设计差额的代表有 .10851 手势应用、.10896 AT-MoE 仅架构提案，无原文实验或足够的新通用方法证据、.11006 翻译应用、.11079 代码混用语料、.11239 HR 助手、.11327 时尚推荐、.11522 音乐标签和 .11526 方言情感词汇。主体 KPI 无项目机制证据，初筛止。
- [Clever Hans 2410.11672v1 PDF](https://arxiv.org/pdf/2410.11672v1) 在精确 HTML TLS 超时后使用作者 arXiv 标准 PDF 原件，返回 200、1,812,123 B，读取 §§3–5 与 Fig.1/T2。此路径仅恢复明确身份的普通原件，不涉及访问挑战。

独立恢复后作者补录 [2410.11059v1](https://arxiv.org/pdf/2410.11059v1) 的配对评分器对照及 [2410.10872v1](https://arxiv.org/pdf/2410.10872v1) 的执行结果质量筛选。两份 PDF 的发布方版本时间和初登记不作精确公告秒，二者与排程及相关作品给出同一北京时间日的证据。第二项仅采良性离线数值及一致性验证。
