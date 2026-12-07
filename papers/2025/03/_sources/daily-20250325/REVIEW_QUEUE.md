# 2025-03-25 Daily：后续具名审阅队列

Harvey 作者停点。不是整榜队列、不是通过签收。本轮题摘入口见 [DISCOVERY §1](DISCOVERY.md#1-原榜和主题入口)，首批 5 个不在下表重复列。精确原件暂存 `/private/tmp/codex-daily-20250325.SWJMR1/`，文件名为 arXiv id+版本。拟准入只基于读到的命题，证据可推翻或收窄。

## 后续 New 命题

| 精确 v1 | 需核的增量和反侧 |
| --- | --- |
| [16465 OS-Kairos](https://arxiv.org/html/2503.16465v1) | GUI 逐步置信标注与转交人工。要区分可校准的过执行率/真实任务与构造场景，权限与安全不由置信度保证。 |
| [16525 KVShare](https://arxiv.org/html/2503.16525v1) | 近似 KV 编辑、占位重算相对于精确 prefix；必须核上下文依赖、比较协议、局部分数与整链费用。只考虑同一许可域，不采用跨租户复用建议。 |
| [16579 World Knowledge from AI Image Generation for Robot Control](https://arxiv.org/html/2503.16579v1) | 图像先验用于欠指定目标，定点看是否产生可辨认的受限控制证据或仅概念示例；合意状态不等可执行动作。 |
| [16611 A Recipe for Generating 3D Worlds From a Single Image](https://arxiv.org/html/2503.16611v1) | 渲染点云反馈约束新视角 inpainting，比较先 3D 后补全和视频式 2D；场景生成不能充作可交互 dynamics。 |
| [16653 iFlame](https://arxiv.org/html/2503.16653v1) | 交错全局/线性注意力与 mesh 层序、KV cache；核匹配配置下速度、质量、显存和缩减归因。 |
| [16726 EDiT](https://arxiv.org/html/2503.16726v1) | 图像–图像线性压缩、涉及文本保标准注意力；看局部质量、蒸馏和分辨率成本边界。 |
| [16788 Does CoT Reasoning Help Mobile GUI Agent?](https://arxiv.org/html/2503.16788v1) | 静态定位/动作评估与 AndroidWorld 闭环之间的正反排序；须核 commercial pair 并非只改 CoT，不能作因果。 |
| [16806 DyWA](https://arxiv.org/html/2503.16806v1) | Dynamics-adaptive world-action 表示、观测差异与闭环任务；核真实部署范围与反侧。 |
| [16814 When Debate Fails](https://arxiv.org/html/2503.16814v1) | 角色讨论强化偏差的反例；看相同模型/讨论预算、任务种类和单模型对照，不把结论扩成普遍多 Agent 退化。 |
| [16833 Audio LMs Least Privilege](https://arxiv.org/html/2503.16833v1) | 原始音频直入相对转录中间边界，多出能力和暴露。只审评估粒度、最小授权和受试证据限制；不做身份推断或攻击操作。 |
| [16843 LoRASculpt](https://arxiv.org/html/2503.16843v1) | 一般／领域性能冲突时的低秩空间/保留接口，核同 budget 的冻结或普通 LoRA 对照。 |
| [16893 SamuLLM](https://arxiv.org/html/2503.16893v1) | 按经验生成长度采样模拟、联选多模型并行／共置、运行期修正。核离线单节点限制、负例 1.0× 对应配置、搜索/更新费用。 |
| [16921 Minority-Aware Adaptive DPO](https://arxiv.org/html/2503.16921v1) | 偏好冲突下训练目标是否真正保护少数而非单一重打分；看质量/对齐权衡和成员身份来源。 |
| [16929 TEMPO](https://arxiv.org/html/2503.16929v1) | 视频时序偏好与难度日程；拆预 SFT 对齐、偏好样本和训练选择。 |
| [16980 Token Dynamics](https://arxiv.org/html/2503.16980v1) | 对象级 token 与 grid 运动分离，再融合回固定预算；查压缩分母、模型视图与长视频质量/成本。 |
| [17076 Halton Scheduler](https://arxiv.org/html/2503.17076v1) | MaskGIT 置信度次序换空间覆盖次序的可反证设计；核同迭代策略、不同图像条件和超参敏感性。 |
| [17101 NSVD](https://arxiv.org/html/2503.17101v1) | 输入分布下的矩阵重参数化再低秩分解；对照校准漂移、模型效果与压缩产物消费，避免把权重大小当速度。 |
| [17126 Diverse Creative Writing](https://arxiv.org/html/2503.17126v1) | 同 prompt 的偏离度进入偏好目标；验证多样性与任务质量的联合边界。 |
| [17142 Not Only Text](https://arxiv.org/html/2503.17142v1) | 图像组合表示的几何假设与线性对照；区分组泛化与因果语义解释。 |
| [17221 UniCon](https://arxiv.org/html/2503.17221v1) | 条件端独立读出与单向底座特征，冻结底座梯度路径；核训练收益、不拿内存相近配置补因果。 |
| [17229 FactSelfCheck](https://arxiv.org/html/2503.17229v1) | 检查粒度下沉至事实三元组；审事实提取/抽样成本与一致性不等真值。 |
| [17239 SafeMERGE](https://arxiv.org/html/2503.17239v1) | 微调后按层选择性重合并防护；仅质量/安全验收和对照，不复现有害输出。 |
| [17338 Reward Features](https://arxiv.org/html/2503.17338v1) | 共享 reward features 与人群/个体线性偏好分责，核何种 disagreement 下改变选择。 |
| [17349 Beyond Semantics](https://arxiv.org/html/2503.17349v1) | token 顺序/空间细节诊断和 embedding norm、中层特征的可区分干预；不从单配置解释所有 VLM。 |
| [17350 Decouple and Track](https://arxiv.org/html/2503.17350v1) | full-attention DiT 的运动/外观解耦、轨迹监督和分量指标，核可比对照。 |
| [17352 OpenVLThinker](https://arxiv.org/html/2503.17352v1) | 文本 teacher 依 caption 启动 VLM，再用 RL 改进下一轮 SFT 数据；区分训练迭代、caption 信息损失、模型与有效 rollout。 |
| [17363 PANEL](https://arxiv.org/html/2503.17363v1) | 本步自然语言 feedback 与标量 PRM 的搜索受限对照；核同采样预算、外部验证与错误自评。 |

以上为原后续 **27 个判定单元**，不是追加总数。[第二批八项](INDEPENDENT.md#03-25-第二批八项独立正式证据)、[第三批九项及 #129 具名排除](INDEPENDENT.md#03-25-第三批九项与具名排除)已独立通过。[第四批九项](BATCH4_EVIDENCE.md)已交作者证据，待独立。[Books 定点比较](BOOKS_HANDOFF.md#其余暂定项的实际-owner-比对)及[具名修订差额](REVISION_EVIDENCE.md)已落盘，未签整日；不再建立普通 New 队列。

## Cross 主题补检

在实际 Cross 50 条上单独查看了题名/摘要辅助命中的 19 条（语言/基础模型、Transformer、扩散、Agent、检索、并行/GPU、优化等），先用原学科和身份去重。这不是另外 50 个候选。例：2402.06638 是旧稿的股价预测，2503.16543/16635 对应医疗成像，2503.17275 是无线信道图像传输，2503.16696 的定理以 Itô SDE 逼近为对象但未给生成基础模型/训练计算的作用条件。2503.17244 是专用逆问题重建，题摘没有在目标基础模型上验证后验采样接口。只追加 [2503.16974v1](https://arxiv.org/pdf/2503.16974v1) 作同请求重复、任务分层和新版不普遍更稳的局部证据；v1 HTML 404，实际用精确 PDF §§3.1.6–3.1.9、4.1–4.2、5.2–5.3，已写入日报 §4，[首批独立通过](INDEPENDENT.md#首批六项和分层排除)。

## 具名修订与安全边界

实际同榜 Replacement 并与版史配对；只读被改变的命题。下表为早期分流和数值定位；[作者正式差额、Books 与修订独立交接](REVISION_EVIDENCE.md)已续完其中六项，以下早期「下步」不再表示作者待办。防御界与非实质项仍供非作者定点抽核。

| 已配对事件 | 实读发现与下一步 |
| --- | --- |
| [MBQ 2412.19509v2](https://arxiv.org/html/2412.19509v2) ← [v1](https://arxiv.org/html/2412.19509v1) | v2 新 §3.3、§4.4.1–4.4.2。Table 8 的 5.0× 是 RTX 4090 上 3584×18944 的单 W3A16 GEMV，对同表 3584×3584 只约 1.2×；Table 9 的 LLaVA-OneVision-7B、同用 FlashAttention-2，729-token ViT prefill 的 FP16→W4A8 11.2→9.7 ms，1024-token VLM prefill 109.0→92.7 ms，decode FP16/W3A16/W4A8 29.6/21.1/26.3 ms。v2 Table 2 的同型号质量均分 FP16/W3A16 MBQ/W4A8 MBQ 为 67.5/65.3/63.1；OCRBench 62.2/61.1/52.3。质量表不自动等价 Table 9 的混合执行条件，不拼成单一加速倍率。实质修订，Books 仍需定点差额，不重复评分。 |
| [LazyDiT 2412.12444v3](https://arxiv.org/html/2412.12444v3) ← [v2](https://arxiv.org/html/2412.12444v2) | 新 Appendix A.2–A.4 的 A5000 延迟、Learn2Cache 对照、MHSA／FFN 分开消融。Table 6，DiT-XL/2 256²、CFG batch 8 的相近延迟下，Ours 50 步/50% lazy 是 3.67 s、IS 237.03，DDIM 25 步 3.65 s、IS 230.95；这是质量差额，不是固定延迟必然更快。Table 7，256² 20 步时 Ours/Learn2Cache 的 FID 3.45/3.47、TMACs 1.83/1.78，训练分别 500 步与 1 epoch，不宣布同费胜出。实质新增验证，不重复评分，待 Books 差额判断。 |
| [Catastrophic Failure of LLM Unlearning via Quantization 2410.16454v3](https://arxiv.org/html/2410.16454v3) ← [v2](https://arxiv.org/html/2410.16454v2) | 新 §Appendix J/M 包括其它 unlearning 族的扩样和评估边界。只核量化后必须重验忘却的防御性判断、对照和外推限制，不生成规避/恢复操作。 |
| [RAGO 2503.14649v2](https://arxiv.org/html/2503.14649v2) ← [v1](https://arxiv.org/html/2503.14649v1) | **作者拟排除第二次计候选。** §§5–7 的四种负载、36-XPU 计划和两主判断未改，33 个图标题相同；表的唯一数字序列差异实查是 Table 2 硬件规格不变、引用改编号。核定 §§7.1/7.2 仍是 C-II QPS/Chip 1.7×、placement 约 2% 差别的仿真条件。未比每幅图像素，不把文本相似度作唯一定性。 |
| [ToolPrefer 2406.07115v2](https://arxiv.org/html/2406.07115v2) ← [v1](https://arxiv.org/html/2406.07115v1) | 核到 **实质追加评估**，不是重发算法：旧四表数值保留，v2 新 Table 5 用两种 GPT-3.5 judge 重测 Pass Rate；16k 的 SFT→TP 0.29→0.36，1106 为 0.50→0.53，版本和量尺条件会改变观察幅度。旧的 32.06→22.62 是 Finish 子集步数，非总体端到端。下步只核新评测协议/Books 差额，不重新评分。 |
| [STP 2502.00212v4](https://arxiv.org/html/2502.00212v4) ← [v3](https://arxiv.org/html/2502.00212v3) | **实质修订**：新 B.3 抽 20 个未解 LeanWorkbook 条目区分形式化忠实度与命题正确性；Table 2 同名 128-sample 消融 miniF2F w/o/with conjectures v3 为 56.1%/57.2%，v4 为 58.3%/61.2%，不能跨版补差；Putnam Table 3 的 7/644 从 64-sample 行变为 128-sample 行。下步核测试人口、配置与误标反侧，不重新评分。 |
| [DITTO 2302.03086v2](https://arxiv.org/html/2302.03086v2) ← [v1](https://arxiv.org/html/2302.03086v1) | 新分开的 world-model/agent 架构、超参和附录结果；保持原 offline imitation 命题，仅核是否有新反侧/评价条件。 |
| [Dynamic-LLaVA 2412.00876v4](https://arxiv.org/html/2412.00876v4)、[Failure Handling 2503.15202v2](https://arxiv.org/html/2503.15202v2)、[UVE 2503.09949v2](https://arxiv.org/html/2503.09949v2) | **作者拟排除重复发布。** Dynamic-LLaVA v3/v4 的 17 个数值表、8 个图标题匹配，Eq.7 句差为缩写与说明编辑；Failure Handling 的唯一数值表与 5 图标题、UVE 的 36 图标题和正文段落均同前版。只用实际比对支撑未见新正文结论，不声称图像像素/全部代码相等；具名数据纠错或图值差异到达才定点重开。 |
| [Autonomous AI imitators 2503.16021v2](https://arxiv.org/abs/2503.16021v2) | 官方标 typo/行文/补充材料，精确 HTML 404；社会信息生态应用，本次不因编辑标志打开所有实验，若归属有争议只核补充的结论资格。 |
| [CVE-Bench 2503.17332v1](https://arxiv.org/abs/2503.17332v1)、[GPU accumulation 2503.17173v1](https://arxiv.org/abs/2503.17173v1)、[SATA 2412.15289v2](https://arxiv.org/abs/2412.15289v2)、[Lighting 2503.06903v2](https://arxiv.org/abs/2503.06903v2) | 只留下身份、公开/修订信号和防御性边界。CVE-Bench 不生成利用、复现、靶标及代理链路，若继续只考虑防御性评测口径；GPU 只考虑数值可复现、归约非结合性、设备变更验收，不展开对抗控制。SATA/Lighting 不采用操作路径。 |

## 代表排除和独立任务

- [2503.16589v1](https://arxiv.org/html/2503.16589v1) 是一般随机优化器的复测次数/置信区间方法；现有具体支持来自模拟问题，不把它当已验证的模型训练计量。一般方法的距离与领域应用排除理由不同。
- [2503.16581v1](https://arxiv.org/abs/2503.16581v1) 对特定语料用常规 RAG/多模型比较；无新增检索工作机制。[2503.16474v1](https://arxiv.org/abs/2503.16474v1) 聚合语音到 AR 物体的现成组件，题摘未给模型系统对照；不与 3D 生成训练机制混淆。
- 隔离不是全部拒收。第二轮非作者至少核明确拟准入项、具名修订的实际新增、反例和安全边界；其它普通排除按主题和理由分层取样，不能用第一批回执替代。
