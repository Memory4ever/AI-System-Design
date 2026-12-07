# 2025-03-21 第二批作者必要证据

以北京时间 2025-03-20 的 CS 官榜和[独立准入](INDEPENDENT.md#03-21-第二轮-new--cross-有界准入)为范围。以下是正式审阅的作者记录，不替代非作者结论；暂未写书。不把没有复现实验、安全保证或线上数据说成已证。

### [同步／异步真机 RL v1](https://arxiv.org/html/2503.14554v1#S6)

§§5–7 比较单真机 Franka Panda 的 visual reaching；按 6 秒 episode 计，40 ms 的两组异步均为 150 步，实验的两个同步对照为 80/75 步。每组 25 独立运行，Fig. 6 的区间用于本单任务；高分辨率改变像素和 mini-batch，优先看同分辨率对照。Fig. 7 高分辨率异步梯度更新反而少，表明控制周期、交互量、梯度量不是同一分母，不证明增加训练异步总能提高成功率；作者对跨进程数据搬运的解释仍是推测。训练和动作时钟是独立接口，政策版本滞后也未独立消融。拟仅报告，Ch26 避免将控制时钟和学习步混用，本结果不支持新部署处方。

### [Unique Hard Attention v1](https://arxiv.org/html/2503.14615v1#S6)

§§4–7 的有限精度、future-masked、无 positional encoding 的按最左并列者选取 UHAT，与只含 past-eventually 的 LTL 子类通过 B-RASP 双向表征；该子类严格小于含更丰富时态操作的形式类。§7 据前作的同受限 soft attention 刻画建立同表达类，不是每个模型逐 token 模拟另一模型、等训练可达或可将 softmax 直接替换。最右策略的较强表达能力也不给 GPU 实作普适结论。理论不存在时延/吞吐实证；拟仅报告，不改 Ch14 的现有实际 attention 定义。

### [HaploVL v1](https://arxiv.org/html/2503.14694v1#S3.SS2)

§3 将 ViT 初始化的前半栈用于混合视觉与文本，stage 1 让视觉 token 对齐 CLIP teacher、文本位置接近原语言表示；后续才是视觉指令阶段。Table 3 的 Llama-3-8B/336 分辨率两组都用 4M 指令数据，额外 stage 1 的平均 55.5→60.5，不是等总训练预算的比较；Table 4 放大分辨率/换指令数据也会变结果，不归全部于共享栈。离线 teacher 推理和额外两阶段数据需单计，线上吞吐与 SLO 未测试。拟仅报告，Ch23 早融合与接口与不同数据/训练开销的基本边界不变。

### [GR00T N1 v1](https://arxiv.org/html/2503.14734v1#S4.SS4)

只核原发布未有的标签选择差额，§2.2 与 Fig. 9 区分视频推得的 latent action 与可对目标真实动作作监督的 inverse-dynamics 标签。RoboCasa 的 24 个仿真任务比较每题 30/100/300 demos、每题共同加入 3k neural trajectories 的不同标签选项：30 组 LAPA 略优、100/300 组 IDM 更有利。实机 8 任务只跑低数据和 IDM，另每任务 100 条 neural trajectories，并非新增真机示范，不能把仿真胜负推成真机优先级。标注额外依赖、仿真和高维控制资源不是同一账，不把训练标签可靠性外推为物理安全。仅报告，因为反转支持按可得动作真值与预算分条件测，不改变 Ch26 现有动作监督与闭环归责。

### [Quantized Diffusion Personalization v1](https://arxiv.org/html/2503.14868v1#S3)

§3.2–3.4 冻结扩散模型，在少数个性化向量方向上做有限次前向估计；从历史方向取子空间来限制估计噪声，并限制所采扩散时间区间。不是低位权重推理本身给出准确梯度。Table 1 在 30 个对象、每对象 25 prompts、每个提示生成 5 张图（不是五次复训）的 CLIP/DINO 对照中，对 TuneQDM 一涨一跌；峰值 `nvidia-smi` 是训练占用，未证明移动部署。Table 2 的 FP32 TI、硬件原生 FP16 和 INT8 路径不能归全部于无反传；iter/sec 还不等到目标质量的训练总时长。仅报告：保特定个性化目标的局部可行性，不把估计器变成任意模型能力结论。

### [Wireless TP v1](https://arxiv.org/html/2503.14882v1#S3.SS4)

仅采用[同家族早稿](https://arxiv.org/abs/2502.12559v1)之外的两个差额。§III-D/Theorem 1 对**存在的**极限点在 Slater 等条件下给出几乎必然的驻点结论，不宣称必收敛或全局最优。§V-D/Table IV 在指定无线模拟下，LLaMA2-7B 的集中总 114.2ms、分布本地 26.0ms 与通信 11.8ms，共 37.8ms/token；比较中机数不同，精度、真实带宽波动、常规 GPU serving 到端 SLO 没有资格由此沿用。这一差额是无线 TP 分阶段账，并非发明 AirComp 或证明 production collective。拟仅报告，不以模拟或条件驻点刷新 Ch37 的实现边界。

### [MASS v1](https://arxiv.org/html/2503.14917v1#S3.SS3)

§2–3 用参考材料定义技能覆盖与关联，再对目标语料打分，实验是 TinyLlama-1.1B、Mistral-7B 的继续预训练，不是同样预训练起点从零训练。Fig. 5 在同语料内部将子集重复补齐到同 token budget，对 OpenWebMath-pro 与 Jiuzhang3.0 得到不同筛选比例方向；重复率和分布共同改变，不外推统一阈值。Table 3 去非对角时两列原始值分别 26.9→24.1 和 40.8→37.2，后者和括号 2.1 不相符，不引第二个差额；不能断言来源清洗独立或只有图结构导致结果。参考、聚类、embedding 和候选评分仍有成本。拟仅报告：保窄语料对照，不让 Ch27 据代理构造给开放语料统一打分。

### [Driving Next-Scene Prediction v1](https://arxiv.org/html/2503.14945v1#S4.SS5)

§3.2 的沿同位置跨帧计算与帧内顺序生成不同；当前车体动作条件需先与地图坐标对齐再用于生成。§4.5 Table 4 去掉 OAR 后的生成碰撞率／MMD 变化只支持这个生成评价，Fig. 7 的 AMA 对照主要是可见地图对转向响应，不是车辆执行准确率。Fig. 6 为作者的显存／每 token 成本，不把同位置 `O(T²)` 当成所有空间 token、所有阶段的端到端复杂度。WOMD/nuPlan 是离线测量，不签闭环驾驶、实时安全或未知路线。拟仅报告：Ch25 已区分观测对齐与闭环真实动力学，保持安全边界。

### [Reasoning Effort v1](https://arxiv.org/html/2503.15113v1#S4)

§3.2 与 Fig. 2a 用求解成功的尝试，对网格面积拟合可观测 token；仅 R1/o3-mini 的成功子集近似线性，QwQ 成功范围小，Gemini 无公开 thinking-token 计数而不可比。Fig. 2b 报所测模型全部未解出面积大于 100 的实例；Fig. 3a 的 o3-mini 全部观测附近有回落，不能确认为模型放弃机制，也可能与生成条件、封顶和样本有关。网格面积不是问题分布的充分统计量，token 不是各模型消耗的硬件计算；拟仅报告，在 Ch66 的目标分布与评测人口规则外不承诺复杂度定律。

### [CoLT v1](https://arxiv.org/html/2503.15301v1#S3.SS2)

§§3–4 对需要远端实现的语料创建训练例，SFT 后在同一整理并截断的跨文件提示下采样多条模型响应；仓库原代码作 chosen，对不相等、不含原代码、非空的输出按规则筛 rejected，再做 DPO。这里没有独立移除远端上下文，也不保证 rejected 错在没用它。早到的 CoLT 数据/模型是不同 artifact 事件。本日报仅采 v1 的训练与对照证据。§6.1 的 Table 1/2 中 aiXcoder-7B-v2 相对 aiXcoder-7B 的 Python structured-span EM 相对提高约 44%，不等总质量 44 个点；训练同时改变数据、SFT 和偏好优化，非一个变量。EM/BLEU 不是引用实际被读取、语义或运行正确；要另用远端证据移除/反事实与执行测试。标注、筛选和较长上下文还有预算；仅报告，不把 Ch22 的可用上下文归因为单个训练阶段。

### [EfficientLLaVA v1](https://arxiv.org/html/2503.15369v1#S4.SS2)

§3 先以有限 calibration 样本估计各层剪枝预算，再迭代调整视觉 projector 与候选；Table 1 同平均 0.50 裁剪的 uniform 与完整方案 ScienceQA 为 80.45/83.05，Table 2 no-evolution 同 0.50 为 81.07。它们只在这个评价下控制平均比例，不保证各模块稀疏实现、等训练/搜索费或泛用零损失。投影更新、候选搜索、稀疏 kernel 与部署回归均付费；§4.3 的可定位工作点未使用 NVIDIA CUTLASS，在 CPU DeepSparse 上以 LLaVA-v1.5-7B 报 1.47×，该点另报 0.45% 准确率退化，不能与上文 ScienceQA 的同稀疏率对照拼成同一设置。不采用未配平至此工作点的摘要约 1.8×，也不外推 GPU、并发或 SLO。仅报告，Ch49 的表示改动与真实执行需分别验证。

### [Solla v1](https://arxiv.org/html/2503.15338v1#S5)

§2 区分 ASR 辅助的指令转录与环境音分类模块；§§3–5 的 easy/hard 来自已构造的语音和背景混合，不等自然分布。Table 3 hard Clotho-AQA 全任务 55.4、去 ASR 辅助 55.6；同组 FSD50K 则 54.0→51.8，说明各任务不共享一个单调收益；去 AT 后 AudioCaps 某些分数反升。标签精确相等以外用固定模型比较，仍非独立人证。两种辅助模块增加计算和依赖，不报端到端并发或 SLO；拟仅报告，Ch23 的输入角色分工与分别核支持已经成立，代理声音识别不替代正确执行指令。
