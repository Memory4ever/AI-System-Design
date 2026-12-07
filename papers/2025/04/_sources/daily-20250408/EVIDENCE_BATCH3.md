# 04-08 Daily：末轮五项作者证据

日期以 [04-07 CS 官方原榜](DISCOVERY.md#原榜和窗口) 的五条 New 为准，不把精确 v1 的提交时钟写成公告。已签的是[独立准入](INDEPENDENT.md#末轮系统与多模态准入版本及排除)，正文与 Books 以下为作者判断，待正式回读；未复现实验、未写 Books。

## ProfilingDiT v1：语义块与去噪时钟

- [§3.2–3.3](https://arxiv.org/html/2504.03140v1#S3.SS2)：用噪声预测的 PCA 可视化和 SAM2 分割出探测用前景 mask，按前景 token 中超过注意力阈值的比例将 block 分组，不是永久给帧或像素贴标签。复用阶段仍新算前景组；对选定背景块或连续块段存输出减输入的近似 residual，再加给当前步 hidden。早期 L1 波动大先 warm-up；阶段刷新与保留范围分开。§3.3 的刷新集合用 `s mod T_s`，`T_s` 随步递减，不能从同段措辞推成尾段必定复用更久；式 (9)/(13) 的下标或重算描述不足以恢复唯一实现，不补造调度。PCA、mask、注意力统计、保存 residual、刷新均非零成本；未核 profiler 独立开销、峰值或在线失配检测，因此回退完整计算是采用边界，不是已实现的自动回退。
- [§4 与 Tables 1–4](https://arxiv.org/html/2504.03140v1#S4)：Wan2.1 480P/81 帧、H100 80GB 同硬件，表列 497→247 ms、2.01×；TeaCache-fast 249 ms，LPIPS 0.2913 对本法 0.1256。Table 1 的论文 720P/129 帧实验用 H200，50 步、固定 seed、FlashAttention，对完整基线 VBench **0.7703→0.7642**（下降）；本法 932 ms 也慢于 TeaCache-fast 753 ms。不宣称全指标等质、数值可跨模型或实测服务端到端。Table 3 按**表行**背景复用 LPIPS 0.1203 / FID 41.10，前景复用 0.1449 / 58.53；原 §4.4 文字和表行对调，背景是作者方法描述且 Table 1/4 与该行数值一致，但不凭此断言消融标签已由运行验证。Table 4 背景逐步档比 inverse 的 LPIPS 0.1203/0.2529，前景却是 Average 优于 Stepwise（0.1303/0.1449），不采全局最佳。`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 已区分跨步近似 residual、各阶段刷新和回归，语义分组这份消融有上述归属不确定性；仅报告。

## Sustainable LLM Inference v1：每 token 与每响应能耗

- [§3–4](https://arxiv.org/html/2504.03360v1#S3)：RPi 4 4GB、CPU 1.5 GHz、64 位 Linux、Ollama 的四个基座派生的 28 个可装载变体，不是 28 个独立架构。Joulescope JS110 量板级电压/电流，另机记录；用平均 idle 2.85 W 从任务窗口扣基线。这是扣闲置板级能量，不是芯片 kernel 或机房全成本。分别按生成 token 与 response 计量，保留长度和停止协议。五类数据含 GSM8K/HumanEval；HumanEval 单独的代码提示，不把任务混合的评分当统一等质量。
- [§4.1](https://arxiv.org/html/2504.03360v1#S4)：同 Llama 3.2 1B 在本文记录中 FP16 17.60、q3_K_S 3.75 J/token；该比较未控制不同量化下输出长度/质量，不能仅归因 bit 数。Tables 6–7 的 HumanEval 1.94 J/token 对 BBH 11.92，却有 162.49 的 HumanEval 平均输出 token（其它任务 8.00–21.63）；不把低单位 token 成本当单次响应或正确任务省电。在能装载变体和该数据/运行时才成立，不给跨硬件倍率。`PLATFORM-COST` [Ch70](../../../../../books/part-06-ai-infrastructure/70-cost.md#agent-能耗的分母应是-successful-goal)已有 token/request/成功目标分母、整机和 idle 归因；本项只有受限实测补证，不重复写。

## Verbalized Uncertainty v1：观察退化与报告覆盖率

- [§3](https://arxiv.org/html/2504.03440v1#S3)以 GPT-4 Vision、Gemini Pro Vision、Claude 3 Opus API 在同一题比较干净输入及 Gaussian noise、defocus blur、JPEG 各五级；easy VQA 为随机 36 图题，hard/计数用 JUS（计数 13 个），开放答案人工判。VQA 记录正确性和自报 confidence，以分箱平均差算 ECE；无答/拒答不进有答准确率和 confidence 分母。计数另看自报 95% 区间覆盖，不是同一个指标；同一底图的多种扰动也不是独立样本。
- [§4 Tables 1–3、Figs. 6–11 与 §7](https://arxiv.org/html/2504.03440v1#S4)中噪声的校准退化更明显，轻微 blur/JPEG 的趋势弱；例如 easy VQA Gaussian 的 Claude/Gemini/GPT-4V ECE–severity 拟合 `R²=0.88/0.93/0.53`，这不是 ECE 数值或显著性。低置信 bins 稀疏、拒答会减小有答人口；计数每模型 208 次中拒答分别 GPT-4V 9、Gemini 2、Claude 0，不能用拒答选择后的分数证明风险可控。没有通用置信映射或已验证的修复。`PLATFORM-EVALUATION-SYSTEM` [Ch66 语言置信度](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#verbalized-confidence-必须与答案生成解耦并校准相对顺序)已有分布漂移需重校准、条件风险/coverage 与任务正确性分账；此项已有覆盖，留图像损坏反例。

## Decentralized Collective World Model v1：表征不等协调

- [§§II–IV](https://arxiv.org/html/2504.03353v1#S3)：两边有独立 recurrent world state，只交换采样消息而不看对方 posterior 参数，训练以 InfoNCE 对齐消息并学习局部动态；动作策略用专家行为克隆，不是自发探索或策略强化学习。两 agent 在二维空间共同绘制轨迹，双方分别看被离散化和加噪的不同坐标；五档 bins（∞、8、6、2、1），每档 2,000 个 200 步专家样本。BrainConnected 既改内态可见性又没有 InfoNCE，和 EC 的差别不是单因素；NC 无通信为另一基线。
- [§V Figs. 4–7](https://arxiv.org/html/2504.03353v1#S5)：每设置 100 次由随机点起步，协调指标是与目标轨迹的最大互相关；可完整观测时各方法接近，有限 bins 下 BC > EC > NC。固定 EC 的有/无交换大部分档位方差区间重叠，1-bin 的信息互补情形优势更明显，不声称所有档显著。消息的 RSA 用时间点两两距离的 Spearman 比较二维真实点轨迹，EC 的报告表征优于 BC 却未超过 BC 的协调表现，说明不能用对齐指标当行动效果。训练、专家、消息传送和净成本未给完整生产测量；不外推真实机器人、多方规模或可靠语义。现有 Ch82 分开消息、真实状态和消费者；仅报告这组局部对照。

## NuScenes-SpatialQA v1：容差命中不等误差小

- [§4.1–4.2](https://arxiv.org/html/2504.03164v1#S4.SS1)在同一 NuScenes 派生的空间 QA 下，对关系闭式准确率与数值开放题分开判。数值要求预定单位和一个值，容差命中是 `[75%,125%] × truth` 内的比例，MAE 是绝对偏差均值；前者不反映阈外错了多远。原 Table 2 各物理量不同，角度列显式用 `°`，其 Avg MAE 不当同单位的物理误差预算，也不是控制风险。
- [Table 2](https://arxiv.org/html/2504.03164v1#S3.T2)中 SpatialRGPT 定性均分 59.79%，Qwen2.5-VL 58.02%；数值均值列 LLaVA-v1.6 容差 35.5% / MAE 33.3，SpatialRGPT 14.6% / 21.7。单看同单位空间距离，LLaVA 为 13.0% / 30.1、SpatialRGPT 7.5% / 14.7，阈内命中和平均偏差方向相反，不依赖异单位聚合。不同模型训练与输入能力未作因果隔离；这是配套评价的反例，不是驾驶技术、驾驶安全或单项冠军的承诺。Ch66 已要求总分暴露不同失败类型；此有界三口径对照保日报，不增加驾驶专章或 Books 段落。
