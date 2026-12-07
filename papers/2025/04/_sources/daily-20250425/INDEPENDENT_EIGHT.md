# 04-25 后八项独立复核

非作者：Codex（Feynman）。仅复核本日 [DISCOVERY](DISCOVERY.md) / [EVIDENCE](EVIDENCE.md) 所交 #30、#39、#83、#151、#235、#259、#285、#386；不覆盖 Harvey 的五项，不签来源广度、Books 写前/写后或整日通过。

## 首批：#30 / #39 / #83 / #151

窗口为北京时间 2025-04-24 自然日（UTC 04-23 16:00 至 04-24 16:00，左闭右开）。从 [04-24 arXiv CS 官方原榜存档](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new) 只定位八个指定 New 坐标，对回各自 v1 原始摘要与必要正文；存档 SHA-256 `df4251378a0142fc780361f5ecc0f7e1390650725a1075b336b63b13bf8d269c`，标题日期为 Thu, 24 Apr 2025，New 388。05:35:43Z 是快照观测时间，不是逐篇首发钟点；按官方 New 宣布归窗，不以提交时间替代，不复筛全榜。

### #30 MARFT v1：准入 6，正式限缩通过，Books 仅报告

- New #30 = `2504.16129`。2+2+2=6：直接落在多 Agent 的训练信用分配，有可比较的更新粒度和原始证据。[§3.3](https://arxiv.org/html/2504.16129v1#S3.SS3) 是角色观察/动作空间，整段及逐 token 的训练机制应定位到 [§4.1–4.2](https://arxiv.org/html/2504.16129v1#S4)：后者存全体 token 的 logit/value，再做 token TD/GAE；中间 token/前序角色不因此得到独立正确性标签，终局奖励仍稀疏。这个分支另付更细 rollout 状态、critic 拟合和早期不稳定的费用。**作者同步：机制链接补 §4，保留 §3.3 作为问题建模。**
- [§5/Fig. 3](https://arxiv.org/html/2504.16129v1#S5.F3) 与 [App. B.2](https://arxiv.org/html/2504.16129v1#A2.SS2)：同一 Qwen2.5-Coder-3B-Instruct 基座，单环境步的 MATH、reasoner/actor 双体对单 actor；双体 token 级约 8k steps 之前震荡，此后约 0.49，另配超参的单 PPO 可追至**未调**双体，不是同总算力对照，也不支持长期多 Agent 结论。[Ch82 学习协作](../../../../../books/part-07-agent/82-multi-agent.md#学习协作参数奖励与伙伴人口的变化) 已将角色、参数、轨迹和奖励的更新责任分开；本次只给特定双角色中 critic 粒度与稳定性的反侧，不另开 Books 差额。

### #39 SparseJEPA v1：准入 6，正式限缩通过，Books 仅报告

- New #39 = `2504.16140`。2+2+2=6：预测表示新增 oi-VAE 风格组结构代价，比较与成本可定位。[§4.2](https://arxiv.org/html/2504.16140v1#S4.SS2) 对跨组连接施加结构化惩罚，不证明分组获得已辨识的语义。**作者同步：§3 多信息命题不作为支持证据。** [§3](https://arxiv.org/html/2504.16140v1#S3) 引理对观测组各自的映射成立非严格收缩，但 Theorem 1 将 G 定义为真实 Z 的分组，不能直接套引理比较 G 与观测 X；式 (2) 比较真实 Z 分组所含信息，也不验证 `X→编码器→G` 比 X 含更多 Z 信息。只采损失设计和实测。
- [§5/Table I](https://arxiv.org/html/2504.16140v1#S5.T1) 为作者同设小 ViT、CIFAR-100 预训后的线性读出：CIFAR-100 40.01→45.4，Place205 21.24→23.36；未单独隔离分组/惩罚因素，非 ImageNet recipe，额外正则训练不证明推理省算。[Ch25 表示至预测](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从重建-observation-到预测可推进的-representation) 已区分表示信息与下游可消费状态；静态 probe 未给跨步规划或可控性的独立增量。

### #83 COBRA v1：准入 6，正式通过，Books 仅报告

- New #83 = `2504.16269`。2+2+2=6：低位执行与片上容量的直接反例，源中有同尺寸实例。[§III-B4/B5](https://arxiv.org/html/2504.16269v1#S3.SS2) 共用 RBMM 处理带零的正负值表示，但为 LayerNorm/下游保留的宽整数中间矩阵不是一位。对 `l=512,d=768,B_o=13`，KV260 三份投影输出只有一份留片上、其余走 DDR，ZCU102 可全部缓冲；这不是低位权重本身的访存倍数。
- [§IV/Table II](https://arxiv.org/html/2504.16269v1#S3.T2) 为 300 MHz FPGA 的 BERT-base encoder：KV260 846.28 GOPS / 4.07 W，ZCU102 3894.74 / 8.68；RTX 3090 行用 350 W 作分母，不认作同口径实测电耗或对生成 tok/s 的比较。对照 [Ch49 低精度消费与转换](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel) 和后续三值 decode/宽累加、片上暂存与 spill 段：原章已要求按消费位宽和中间驻留计费，这里只是特定板卡的容量反例，不需要再写原则。

### #151 PonTE v1：准入 5，正式限缩通过，Books 已有覆盖

- New #151 = `2504.16411`。1+2+2=5：与条件化检索表示有直接接口关系，实证限聚类。[§2](https://arxiv.org/html/2504.16411v1#S2) 把属性与单词约束写入 prompt，不为每属性训练模型。**作者同步：写「指定 Transformer block 的提示最后一个输入 token 的隐藏态」，不是生成出的关键词或 token ID。** 属性/模板变化应重新编码；[§4/Table 4](https://arxiv.org/html/2504.16411v1#S4.T4) 是同基座 Llama-3-8B-Instruct 相对 PromptEOL，Amazon-C V-measure 9.4→30.5、Amazon-R 30.8→34.1；后者低于不同基座的监督 E5 37.6。模板本身也变，不说成只替换一个属性词的隔离消融，不证明生产索引兼容。
- [Ch76 条件表示](../../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容) 已明确指令、标签、输入编码和读出版本随消费者维度共同定义向量身份；旧对象向量不能按 ID 自动复用。因此保留日报中的有限聚类数，不重复写入 Books。

## 第二批：#235 / #259 / #285 / #386

### #235 Prompt Importance Sampling v1：准入 6，正式限缩通过，Books 仅报告

- New #235 = `2504.16574`。2+2+2=6：改变实际可见的输入证据，有同集时延和两级消融。[§4.1–4.3](https://arxiv.org/html/2504.16574v1#S4) **作者同步：九层 DDQN 读取当前及相邻句的编码，选每句 token 压缩率；小编码器的注意力方差排名才决定删哪个 token。** 再按与已保留句的相似性作概率删句。区别于 KV/权重压缩；重要性采样动机不证明压缩后的回答无偏。
- [§5.1、§5.3 Tables 4–6](https://arxiv.org/html/2504.16574v1#S5.SS3)：MeetingBank、1,500 token、5× 压缩条件下，压缩计时 2.65 s vs LLMLingua-2 3.85 s，不是完整请求；Table 5 完整 / 无 TIS / 无 SIS 的 QA EM 为 89.05 / 65.21 / 83.95，各自实得 3.01× / 2.89× / 2.96×，非同压缩率的独立隔离。[§7](https://arxiv.org/html/2504.16574v1#S7) 保留比率专训、迭代 LLM 奖励成本和技术材料断句反侧。[Ch75 抽取压缩](../../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制) 已要求按实际预算、证据可回读与消费端质量验收；双粒度的受限实现不足以改写现有取舍。

### #259 ParetoHqD v1：准入 6，正式通过，Books 仅报告

- New #259 = `2504.16628`。2+2+2=6：离线多目标偏好对齐有可定位的数据支持和成本比较。[§3.1–3.3](https://arxiv.org/html/2504.16628v1#S3) 以奖励向量的偏好方向及距离从前几层 Pareto 解邻域选数据。Stage 2 复用 `M+1` 个经筛选的增广数据集，而不是 `M+1` 个模型解决所有偏好；目标偏好仍逐一 SFT，评分器尺度与支持不足不能靠方向补回。
- [§4/Table 1](https://arxiv.org/html/2504.16628v1#S4.T1)：Helpful Assistant 双奖励、RiC 与 ParetoHqD 均为 N=11，132.47→55.87 GPU-hour，hypervolume 0.6325→0.7526；MORLHF/MODPO 是 N=5，不能拼成同组。83.5% 是作者这组 ParetoHqD 的增广开销占比，并非增加偏好零成本；§4.3 的凹前沿来自构造子集，奖励模型分数不是真人价值验证。[Ch31 多目标聚合](../../../../../books/part-04-training-system/31-rlhf.md#从人群差异到多目标聚合) 与该章条件化生成段已区分偏好条件、奖励尺度和独立模型；离线定向筛选与部分生成成本摊销在此只留实证。

### #285 PIN-WM v1：准入 6，正式通过，Books 仅报告

- New #285 = `2504.16693`。2+2+2=6：模拟校准、扰动训练及真机闭环有分别可核的对照。[§III-B/C](https://arxiv.org/html/2504.16693v1#S3) 用可微刚体和 2D Gaussian Splatting 把渲染与观测对齐并辨识物性；PADCs 围绕已估计的渲染和物性参数扰动，仍付观测、辨识和多模拟环境重训成本，不是无约束全域随机化或已覆盖形变。
- [§IV/Table I](https://arxiv.org/html/2504.16693v1#S4.T1) target-domain 每法 100 模拟 episodes，Push/Flip 去 PADC 的 92%/70% 对加入后 97%/83%；[Table III](https://arxiv.org/html/2504.16693v1#S4.T3) 才是真机，每任务每法在对齐初始条件下试 20 次，65%/60%→75%/65%（多成功 2 次 / 1 次）；无同表 Dreamer/DP 真机对照，不作统计显著或执行安全保证。[Ch25 环境载体](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#环境载体显式模拟重建与可执行假设) 已写观测拟合、围绕物性构造相关扰动、真实闭环各自的证据资格；这个刚体小样本不另起段。

### #386 Latent Diffusion Planning v1：准入 6，正式限缩通过，Books 仅报告

- New #386 = `2504.16925`。2+2+2=6：无动作轨迹与带真实动作轨迹分配给不同消费者，有分支消融。[§4](https://arxiv.org/html/2504.16925v1#S4) 先用图像重建训练并冻结 VAE；无动作轨迹可用于 latent planner 及视觉编码，带动作的次优记录可给 IDM 的真实动作监督。在线先预测状态块、再由独立 IDM 采样动作；只执行较短子段后重规划，不把 latent 计划直接当执行。两套 diffusion 和动作监督仍计费。
- [§5.1–5.4、Tables 1–3](https://arxiv.org/html/2504.16925v1#S5)：仿真两 seed、每次 50 trials、末五 checkpoint 选最佳；只加 action-free，平均 0.65→0.66，Lift 0.69→0.67，组合行 0.95 还使用次优数据，不归给无动作数据单变量。真机只测 Franka Lift，3 seed 各 45 trials，DP 69.6±4%、LDP 73.3±7%、LDP 加 action-free 79.3±3%。**作者同步：明确「真机的 action-free 是从遥操作示范去掉动作」，仿真使用给定的示范子集；两处都不是无需示范、无需动作监督或已验执行安全。** [Ch25 Action 接口](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-接口从命令条件到可验证后果) 及同章视频先验/逆动力学段已经分开可预测视觉轨迹、动作监督和执行验收；新增只保局部数据路由的消融反侧。

八项入窗及准入均通过（7 项 6 分、1 项 5 分）；正式证据按各项标注限缩，五处同步后即可采用对应表述。Books 为 #151 已有覆盖，其余七项仅报告，无新增 PRE/POST。本回执不覆盖 Harvey 范围、其它 New/Cross/Replacement 或机构来源，不作日级结论。
