# 2025-03-20 Daily：五项新增证据独立补记

复核者：Harvey（非本日报作者）。本窗为北京时间 2025-03-19，即 UTC `[03-18 16:00, 03-19 16:00)`。只核 [README §3–4](../../20/README.md#3-候选与判断) 的五个新增家族及其 Books 处置；Euclid 已签的八项及三处实际 POST 原样沿用。未验其余来源或候选，不签整日。

独立重取 [03-19 CS 官方原榜回放](https://web.archive.org/web/20250319094530id_/https://arxiv.org/list/cs/new)，HTTP 200，2,791,116 bytes，SHA-256 `f2453de9130fdafc95faf6134496309f0137ae1530d0808bf12328fd35236ad8`，页头 Wednesday, 19 March 2025，三段 471／82／377。只定点核 Cross #512、#524、#533、#544 ID，对应下列精确 v1；不把 03-18 的提交当公告，不扩大榜单、日期或主题。

## NVIDIA GR00T N1：标准，证据可收，实稿须订正表号

- 独立取 [NVIDIA 原始技术文章](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/) HTML（247,859 bytes）。原始 `article:published_time` 与 JSON-LD `datePublished` 均为 `2025-03-18T17:40:00+00:00`，转 `Asia/Shanghai` 为 **2025-03-19 01:40 +08:00**；页面仅显示 Mar 18 不覆盖明示时区的时间字段。原始 `dateModified=2025-03-31T20:48:04+00:00` 是修改，不改发布日；当前官文链接到 arXiv 不证明同一 PDF 当时可取，也不用后版补实验。
- Figure 2 和架构正文支持 Eagle VLM 处理视觉／语言、DiT 生成连续动作，并允许联合后训；不是可独立检验的文字计划链，也不等于物理控制已经可靠。人类视频没有机器人电机动作监督，仿真与遥操作也不能互替。**README §4 将实机两组误并为 Table 2：Table 1 是模拟每任务 100 demonstrations；GR-1 限量数据是 Table 2（10% 组 10.2%／42.6%），全量数据是 Table 3（46.4%／76.8%，顺序均为 Diffusion Policy／N1）。** 实机与模拟、两种训练数据量及完整策略对照不要合并；两张实机表未给所需的控制时钟或生产安全证据。
- **Books：已有覆盖。** `MULTIMODAL-EMBODIED-VLA` [Ch26 的 VLM-conditioned controller](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vlm-conditioned-controller) 已分语义条件与专用动作消费者，另明确 [action generator 提案与 controller 提交](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-generator-可以跳步提案但-controller-才能提交轨迹)；厂商完整策略成功率保留在报告，不因发布改训练或部署规则。

## Metagradient Descent：深入，实际证据通过，建议仅报告

- [2503.13751v1 §2.2–2.3／Fig. 3、附录 A.2](https://arxiv.org/html/2503.13751v1#S2.SS3) 的对象是相对于训练配置的外层梯度：给可确定重演的**整个训练步序列**反向遍历 optimizer states，固定数据顺序和相关随机性。递归以 `O(k log_k T)` 个训练步状态换额外 `T log_k T` 次内层更新；不是显存字节、单步 activation 重算或完整训练开销。还要付高阶反传、状态存取与数值实现费用；[§3.1–3.2、§5 Limitations](https://arxiv.org/html/2503.13751v1#S3) 区分梯度可算、方向代价是否平滑、替代训练是否仍保内层质量，不能从前者推出后两者。
- [§4.1–4.2 / Figs. 6–7](https://arxiv.org/html/2503.13751v1#S4.SS1) 的 DataComp 是 small 档、选择时用与目标分布相近的集合；指令数据是另一组 Gemma-2B LoRA 对照。Replay 对给定的可微轨迹求导，数据选择则经连续 surrogate 指导离散计数，不能称对原始离散重采样直接求精确梯度。良性 [§4.4 / Fig. 10](https://arxiv.org/html/2503.13751v1#S4.SS4) 的 50 次**串行**元更新对超过 1,000 个可并行网格组合，最终 held-out 10% 用同五个未见 seeds；质量接近不等方法等预算、墙钟更短或真有通用最优学习率。不采用任何其他应用的证据。
- **Books：仅报告，不写成完全覆盖。** `TRAIN-CHECKPOINT` [Ch35 完整训练状态](../../../../../books/part-04-training-system/35-checkpoint.md#一个完整训练状态清单) 已给 optimizer／schedule／data／RNG 的重演身份，`TRAIN-PRETRAINING` [Ch28 activation checkpointing](../../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈) 拥有的是步内重算。给完整内层过程求外梯度确是局部差额，但目前没证选样／调参在目标大模型训练上的平滑性迁移或同资源净收益，不写进恢复或默认选参合同。

## Compressed ADMM：标准并定点核证明边界，机制可收，定理句须收紧

- [2503.14055v1 §§II–IV / Algorithm 2、Theorem 1](https://arxiv.org/html/2503.14055v1#S3) 同时追踪局部状态与局部梯度的平均；沿边传的是待发送信号相对发送端记忆的压缩增量，两端须保持同一记忆/副本。快慢分离是追踪与更新的证明框架，不是调度或真实网络容错机制。
- **README §4 要把「几乎必然收敛到」写精确为「定理陈述在指定初始化、步长及假设下，到一致驻点集合的距离几乎必然趋零」**；不承诺收敛到某一个点、最小值或任意步长。原件还要求总目标径向无界、局部梯度 Lipschitz，压缩器无偏、均方收缩并有范数上界。独立未闭合两处：§IV-D 用压缩器的点态范数界验动力学 Lipschitz，但原不等式单独不能给两点差的界；该段最后只陈述某个足够小的 `δ`，未凭这段闭合正文所印整个 `δ` 区间。作为作者的有条件定理陈述报告，不签完整证明或可部署参数范围。
- [§V Figs. 2–3](https://arxiv.org/html/2503.14055v1#S5) 是 15 个节点、三维变量、人造数据的环图，以平均点的目标梯度范数和各点共识残差对照；没有反馈的 Top-1 是局部反侧。一般 Top-1 不无偏；(16) 的印式甚至不包含输入值，(17) 不足以确定索引与符号，不能补成实现，也不能继承定理。每边状态与通信、压缩元数据、完整训练时间均未由图证明。**Books：仅报告。** `TRAIN-DISTRIBUTED-TRAINING` [Ch36 通信压缩及关键路径](../../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path) 与同章残差、更新身份和 dense fallback 的实际规定已读；邻居 ADMM 不是现有 collective 的编解码替换。

## Matrix Sensing：深入，实际证据通过，建议仅报告

- [2503.14121v1 §§2.1–2.3 / Theorems 2.4–2.5、Eq. (9)](https://arxiv.org/html/2503.14121v1#S2) 对称分支 `n/d²→α>0`、旋转不变的结构先验、与 GOE 矩匹配且有均匀一维 CLT 的 sensing 分布，以及输出通道正则；MMSE 另要求信息性通道及唯一最优重合量，排除可数的非唯一点。§2.1(ii) 的 PSD 分支秩随维数增长，不是任意低秩／满秩先验。若通道符号对称，则 MMSE 的估计对象是 `S⊗S`，不能从无符号重合恢复 `S` 的符号；PSD 受限分支才从有符号重合给矩阵本身的误差。建议正文把「样本维数成比例」明确写成对称模型的 `n/d²→α`，避免读成 `n/d`。
- [§3.3](https://arxiv.org/html/2503.14121v1#S3.SS3) 的弱额外观测与 I-MMSE 是证明装置，不是实际推理额外可用数据。[§2.5](https://arxiv.org/html/2503.14121v1#S2.SS5) 的二次激活宽两层网络有明确生成与先验条件；双线性序列回归是 i.i.d. Gaussian token 输入的矩形分支，不把因子或真实 Transformer heads 等同可辨识对象。Bayes 后验估计并不提供可执行复杂度、训练可达性或 LLM 样本量。**Books：仅报告。** `WORLDVIEW-WHY-MODELS-LEARN` [Ch4 观察信息与可识别性](../../../../../books/part-01-worldview/04-why-models-learn.md#观察信息与可识别性) 已区分观测支持、函数／参数识别与优化；这里确有更具体的随机矩阵理论，未证能改变当前模型设计，勿把完整公式称为已经覆盖。

## MoonCast：标准，生成证据可收，归因表述须收紧

- [2503.14345v1 §3.2、Fig. 2](https://arxiv.org/html/2503.14345v1#S3.SS2) 分开长程语义生成与局部声学重建。已生成的声学块经额外 **prefill** 写入后续块可读的 KV；不是每块从零拼接，也不要求先生成完整语义串或重编码全部旧波形。保 semantic 生成、局部采样、prefill／cache 与波形输出的全账；没有实测端到端实时性。
- **README §4 应分两组人口，并保一项反侧。** [§4.1–4.2 Tables 1–3](https://arxiv.org/html/2503.14345v1#S4)：四个知识来源用于中英整条系统对照，五名评价者；七个中文节目（125 turns）用于同语音模型换输入脚本。后者 Table 3 的 GT 是真实音频，GT script 是由数据管线取得、有识别／说话者分段误差的文本，不是人工无误逐字稿；GT script 的 4.16 口语性与 GT 音频的 4.73 分开。Table 1 中文 CER 2.15 高于独立合成拼接的 1.90，即使连续性人评 4.13 高于 3.80；跨系统对照不能把差额唯一归给声学历史。§5.2 另报告话语归属错误；仅核评价归因，不给身份模仿办法或可靠性保证。
- **Books：仅报告。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 时间、细化与播放三层](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层) 已分分块历史、局部采样／解码与真正播放，并指出内容和接缝不能由单一分数代验；本篇的脚本换入实验是局部报告差额，不重写该分工。

## 交接与校验

五项窗口身份成立；Metagradient Descent 与 Matrix Sensing 的实际证据通过，其余三项的主要证据可收，先由作者在 §4 同步上述定点订正再关闭实稿项。Books 建议：GR00T 已有覆盖，其余四项仅报告；无 PRE、POST 或整日签收。实际运行 `python3 scripts/validate_research.py --report papers/2025/03/20/README.md`，1 份 V3 通过，仅为格式与可判定一致性。只写本补记，未改作者稿、Euclid 回执、Books、State 或其他日期。
