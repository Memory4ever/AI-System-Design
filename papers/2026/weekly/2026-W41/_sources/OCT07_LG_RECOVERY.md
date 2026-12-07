# W41 — 10-07 `cs.LG` 具名缺口恢复

作者：`w41_rebuild`；2026-11-22，北京时间。此材料属于 W41，不写回已验收的 [10-08 Daily](../../../10/08/README.md)。

## 查询与停止

原 [10-08 原始发现记录](../../../10/_sources/daily-20261008/arxiv-discovery-queries.md) 限定 `cs.LG/recent` 当日 355 项中实际取得 173 标题，以及 11 次辅助 / 4 次官方先进检索失败。历史宽列表不是待审论文队列；旧未返回 182 项目前没有稳定 ID 匹配表。

- 一个定点辅助查询 `site:arxiv.org "Wed, 7 Oct 2026" "Machine Learning" arxiv new 2610` 空；[官方 advanced](https://arxiv.org/search/advanced?advanced=&terms-0-operator=AND&terms-0-term=transformer%20OR%20%22language%20model%22&terms-0-field=all&classification-include_cross_list=include&classification-computer_science=y&date-filter_by=specific_date&date-from_date=2026-10-07&date-to_date=2026-10-07&date-date_type=announced_date_first&abstracts=show&size=50&order=-announced_date_first) 的 10-07 首次公告词组请求返回 Cache miss，不能算零。
- 官方 Catchup 查询参数入口重定向到 [该历史日专页](https://arxiv.org/catchup/cs.LG/2026-10-07)。结构返回 HTTP 200、854532 HTML 字符（实际第一次接收），头部 196/196 New、161/161 Cross、171/171 Replacement；目标组没有后续分页。该当前快照的组成不是原 recent 355 的可证明相同副本，不从 357−173 重定原缺口数量。按 `<dt>` 内 `/abs/<ID>` 和 `<dd>` 的 `list-title mathjax` 配对解析，New/Cross 均达页面计数。Replacement 不作首次公开队列；没有具体受影响已审家族/实质修订信号不扫描 171 条的正文。
- 先取原日 README 和发现记录已有 `2610.*` 及同一命名组的短 ID，交集 New 4、Cross 11 不重复读。按候选贡献通路筛标题：模型/Transformer/MoE/世界模型/VLA/多模态/语言扩散/工具或检索/基础模型/RL，再与训练/路由/缓存/量化/推理/评估/表示/策略等机制同义词相交。产出 36 New + 10 Cross 的**具名发现线索**，不是初筛合格数或全分类召回。按实际范围与摘要决定，不按匹配词决定准入。该日其他分类失败无新原件时继续保留原定点限制。
- 初筛记 10 个题名范围排除、36 份完整官方摘要和当前版本页；独立抽检追加五件完整摘要和受影响核心，最终只剩五项题名关闭。首次归属以精确 v1/官方 New 或 Cross 的日期证据为准，后续修订单独处理；不把当前页面的晚版升级为首次公告证据。

## 独立首批准入校准

非作者 `root` 已实际读 `06996`、`07086`、`07362`、`07457` 的精确 v1 完整题摘和官方同日组日期，明确保留两类 KV 决策、结构 slot 只作候选、硬预算与统计覆盖分别验证、精度—存储—执行共同 tile。四项接受为至少标准审阅，作者已将其完整表行/对应证据回填周报 §3/4。`root` 亦实际读 `07899`、`07668` 的 v1 题摘，确认传统离线控制与 CPU cache replacement 范围排除，未把二者与其它 EX 总体视为已全读。DataCite 注册字段只有与实际日期列表/必要一致性一起判断；当前版本或精确 HTML Updated 字段不改名为公开时刻。校准不代全周复核，也未冒充其余28项已有批准。

## 仅题名范围排除（5）

| ID | 理由 |
| --- | --- |
| 2610.07232 / 2610.08564 | 负荷预测及表格图节点分类应用；题名没有直接显示基础模型训练、模型接口或系统交付的增量。 |
| 2610.06904 / 2610.07607 / 2610.07620 | 哈密顿演化/多模态采样数学模型、蛋白序列演化、科学规律发现；AI for Science 及非主线领域题名筛除，不打开原文或扩大分类。 |

## 完整题摘后的首批关闭与待校准

下表是写作者的初筛记录，不是独立校准或完整论文审阅。日期尚不影响明确排除的，停在题摘/核心，不能把当前摘要改写为本窗的采用证据。

| ID | 初筛差额或关闭原因 |
| --- | --- |
| 2610.07899 | 关闭：分布式价值 critic 对 D4RL/OGBench 离线控制低方差动作做排序，没有明确的语言/具身基础模型或执行栈机制桥；不因有 RL 一词入选。 |
| 2610.08743 | 关闭：序贯推荐 slate 用 proxy miss-rate 校准过滤，报 catalog diversity 和 session depth；不是语言 Agent 或 serving 的资源/可靠性合同。 |
| 2610.07668 | 关闭：LLM 搜索传统 CPU cache replacement 的 C++ 策略，效用由 ChampSim/CRC 模拟；LLM 是被使用的工具，没有直接改变模型 cache 或模型系统的编译执行协议。 |
| 2610.08173 | 关闭：APR 结果把既有正确性、维护性、安全和效率组合为可调权重，改变权重导致排名变化；没有新可核指标接口或消除模型选择混杂，不把不显著差异解释成等效。 |
| 2610.06861 / 2610.06993 / 2610.07247 / 2610.07349 | 候选：外部指导偏差与分布条件、按种群可解性动态配置 ES 样本、bilevel 选择自蒸馏位置、以原/观察结果后两种似然差给等价状态动作信用。 |
| 2610.06927 / 2610.06996 / 2610.07086 / 2610.07121 | 候选：保留位置但用每 prompt attention 方向压特征、当前 block 读和未来 block eviction 分开、parallel slot 草稿由真实前缀/target 验证、旋转后无标定量化并仅在提交时压持久 KV。 |
| 2610.07028 / 2610.07168 / 2610.07207 / 2610.07348 | 候选：冻结扩散表征后识别潜变量坐标、多语共享层级形成可检验的表征相似边界、MoE 从只平衡负载移到专家条件损失、分段路由与嵌套模型大小联合控制。 |
| 2610.07362 / 2610.07457 / 2610.07466 / 2610.07518 | 候选：硬预算删失评价、量化选择/布局/真实 kernel 共用 tile、未编码模态的获取/停止与次序鲁棒训练、受限 checkpoint 方向作为训练审计证据（只研究防御性测量，不记录训练有害能力配方）。 |
| 2610.07522 / 2610.07553 / 2610.07706 / 2610.07754 | 候选：并行量化针对上游扰动的稳健目标、LoRA 同步具名数据与梯度 gate、词元语义距离进入蒸馏目标、受限理论的线性 Transformer robust-ICL transfer 假设和反侧。 |
| 2610.07967 / 2610.08108 / 2610.08129 / 2610.08164 | 候选：配对评价区分诱因与能力错、AR 更新复用到同源 diffusion 模型、可解码的伙伴约定和实际动作转换分离、异分布于量化前后激活的低秩重建再显式修正一阶梯度。 |
| 2610.08561 / 2610.08670 / 2610.08680 / 2610.06903 | 候选：层次奖励下 on-policy 查询与固定分布的差异、同情境选择/判断分开、同一规则的空间变化引出小模型泛化反侧、行为信号局部定位只作解释性证据（不涉及绕过、代码或操作配方）。 |
| 2610.06949 / 2610.07894 / 2610.08341 / 2610.08533 | 候选：音频 representation 的输入适应细化、支持/不支持上下文成对检验、跨层变化打破视觉 token 静态显著排序、几何对齐的响应依赖方向及局部梯度。 |

## 第一包：精确 v1 已取得的必要证据与下一步

原页 2026-11-22 实取精确路径 `/html/2610.<ID>v1`（HTTP 200），下列是已读的受影响段/图表与限制整理，不等独立审阅。分数是 writer 建议，首公开按同日官方 New 栏的 ID，发行并列/版本另核后才入 §3。

| 材料 / 精确段 | 采用的窄机制与评估界限 | 评分建议与处置待决 |
| --- | --- | --- |
| [06861 GA-GRPO](https://arxiv.org/html/2610.06861v1) §3、§4.3、§5.1–2/Table 2 | 按指导采样和原 policy 的偏差代理估计候选 guidance weight；7B math、1000 steps 的实际对照是特定检索 guidance 和选参。§4.3 推导从调和步长归一跳到 `O(log T/T)` 方差读数，直接的 `sum(eta_t^2)/sum(eta_t)` 在同声明下只给 `O(1/log T)`（如无其他分解/条件）；作者的偏差邻域与权重推导需核完整证明，不能按摘要采收敛/最优。 | 2+2+2=6；设计信号仍保留；精确不等式及闭合定义待核。 |
| [06927 AttSVD](https://arxiv.org/html/2610.06927v1) §3.2–5、§4.1–3/Fig 2/Tables 2/3 | 用 prefill 的 query 几何给 K、attention mass 给 V 分别构造基，而非只做原始 KV SVD；decode 二选一：压历史、较新的精确 tail 或持续投影，并付每 prompt 因子、basis 存储/求解，和对未来 query 的漂移风险。Phi-4-14B/Qwen3-8B 的 LongBench 和作者 judge 在某些 cache 比率下接近 dense，Llama-3.1-8B 的同容量 adaptive/low-rank 比较独立，不推同吞吐、无损或默认部署。 | 2+2+2=6，`INFER-KV-CACHE` 待具体已有覆盖/是否只报告核对。 |
| [06993 DART-ES](https://arxiv.org/html/2610.06993v1) §3.2.1–3、§4.1–4/Table 1、A.5/Table 7 | 扰动种群通过率的历史状态同时分配连续训练权重与仍稀有可解样本的 replay；前向-only不等，无评估费用仍需种群推理、追踪状态、跨 worker 参数同步。GSM8K 五个 0.5B–3B 主干均优于同论文普通 ES，但与 vLLM/VERL+FSDP 的 GRPO/GRPO+LoRA 比是两设施配置与不同训练方式，不由每 GPU 峰显存或一实验平均正确率推出等时/同采样预算普遍更强。 | 2+2+2=6，`TRAIN-PRETRAINING` 或 RL post-training 的具体知识 owner 待核实，不按方法名重开全章。 |
| [06996 MaskAhead](https://arxiv.org/html/2610.06996v1) §3.1–2、§4、§5.1–5 | 历史 token 的本轮 read 子集与未来仍保存的物化集合不是同一决策；当轮 masked query 用于稀疏读，未来 masked positions 的一次预探为 eviction 排序，第二者一旦 evict 不因未来重要性恢复。区分 dense、只 sparse read、eviction；低位版本再付量化质量损失，32-batch 系统 profile 的总与单阶段速度不能混用，少量长 prompt 和模型套件不授通用 GPU/并发/SLO。 | 2+2+2=6，`INFER-KV-CACHE` Ch45（已有 MaskKV 用初始掩码注意力挑提示状态，但不是未来 read-retention 两个时钟）。需要定点再核精确硬件/收益对象后判断 Books。 |
| [07028 ConDA](https://arxiv.org/html/2610.07028v1) §3、§4/5、§6、A.6–A.8/A.10 | 冻结生成的 diffusion 表征，后置学习 alignment；TCL/GCL 在非线性 ICA 的合格辅助变量/条件分离假设下，只识别到置换和逐分量可逆重参。已知真状态的 CausalVerse 与 MuJoCo Microduck 用 held-out 干预同平台测试，近似恢复方向/时间不等直接识别物理 actuator 机制。要支付辅助标签/条件、后处理 map、真实状态对照成本；同系统模拟结果不验自然 rollout。 | 2+2+2=6，`MULTIMODAL-WORLD-MODELS`；验证有无正文已承载可预测/可识别两层，未独立判定。 |
| [07086 SchemaFill](https://arxiv.org/html/2610.07086v1) §3.3、§4.1–3、§5.1–4/Table 1、A.3/A.4 | 草稿并行读取未来 argument slots，按真实序列拼接结构 token 后验证，再只提交确实接受的 prefix；被拒绝的槽草稿不是执行/提交结果。Qwen2.5-7B-Instruct、Glaive 650/BFCL 450（三类有利于并行）、同 prompt/tool catalog；温度0三运行，温度1另一个单运行组。AR、EAGLE-3、ToolSpec 不同边界，optimized runtime 有额外 kernel/schedule，草稿训练/空槽工作/target 校验真实成本；收益是输出解码，不是外部工具路径或输入字段正确。 | 2+2+2=6，`INFER-SPECULATIVE-DECODING`；只验证结构草稿/target 边界，待与原 ToolSpec 段和 exact sampling 区分再定。 |
| [07121 SoloQ](https://arxiv.org/html/2610.07121v1) §3.2、§4.2–5、§5–6、A.3/A.7 | 预旋转 weights、在线 rotate 激活令边际可预测，再用便宜 rescale，正交旋转部分不是「全程无额外成本」。缓存量化仅在 block commit 后对持久状态，不对正在去噪的 block 反复量化。H200 上同模型 FP/低比特共同评估栈，不跨模型合并异 harness；折叠旋转路径可能反降准确率，非均匀 codebook 和 FPGA 路径不是统一量化 GPU 性能。 | 2+2+2=6，`INFER-TENSORRT-LLM`；只说明无数据校准与状态切面，评估代价待独立核。 |
| [07168 多语随机层级](https://arxiv.org/html/2610.07168v1) §3、§4、§5.1–2、§6 | 控制共享/语言特定语法层级形成 synthetic next-token；树结构的条件分布使 BP 能解释层间相似性；code-switch 给坐标对齐额外约束，相似几何与对齐分离。所读 GPT-style 双语合成任务不是自然语料、真实模型演化或学习实际运行 BP；剥离前层可线性预测部分也只是诊断。 | 2+1+2=5，`WORLDVIEW-REPRESENTATION`；有限理论/合成证据，仍需自然语言对照的书稿边界判断。 |

## 第二包：精确 v1 已取得的必要证据与下一步

| 材料 / 精确段 | 采用的窄机制与评估界限 | 评分建议与处置待决 |
| --- | --- | --- |
| [07207 DRMoET](https://arxiv.org/html/2610.07207v1) §4、§5.1–3/Table 1、§6 | 对每层 expert 的 EMA 条件损失做带熵权重的鲁棒混合，目标从拥塞/数量移到路由错误的损失。两尺度报告 FLAME-MoE 数据同一机制验证；无 aux baseline 的可用 batch/更新调整不是所有组完全可比，33.5B/67B tokens 不能拼一个常数结果。受控非 top 路由的局部损失下降不证明长尾、所有路由或吞吐最优；收集与应用 expert 权重需额外状态。 | 2+2+2=6，`MODEL-MOE`；是否已有具体「expert loss 不等 occupancy」承载待核，不借论文同框架升分。 |
| [07247 BiToK-SD](https://arxiv.org/html/2610.07247v1) §3、§4.1–2/Table 1 与 Figs 1–2 | 用可微阈值逼近 top-k，外层权重和学生分布演化共同决定蒸馏位置，保留与完整 token 的 OPSD 比较；硬 TIP 和 GRPO 的目标/rollout budget 与本支路不同，不能把总优势全归 token selection。三尺度同题 math 在 200 steps/Avg@64，额外 bilevel 训练费用、额外采样/teacher 与实现成熟性仍须验。 | 2+2+2=6，`TRAIN-GRPO` 的 OPD 分支待 Books 定点。 |
| [07348 Stepped MoE](https://arxiv.org/html/2610.07348v1) §2–3、§5、A.5/A.7 Tables 7/9 | 一次请求可选择嵌套 active size，仍按段改变 expert，取舍在权重 I/O 与 routing 灵活性之间。12B 总、1B/3B active 在作者 Core-En 对照中，训练/评估 `S=32` 的部分指标输 dense；`S=16` 才改变排序，Table 7 是两份训练，不证明同一 checkpoint 改 segment 就更强；Table 9 单模型切换另验。分段交换、预载与设备吞吐不由 active count 独自界定。 | 2+2+2=6，`MODEL-MOE`；区分段路由/已写 elasticity、实际性能材料边界待核。 |
| [07349 RELACE](https://arxiv.org/html/2610.07349v1) §3–4 | 同一已执行 action 在原历史和带结果的历史下重打 likelihood，其差而非结果后 likelihood 单一点重权 returns，再做等价 state 的局部比较。ALFWorld/WebShop 两尺度对照只支持作者人口，回顾性评分有结果偏差并额外前向，状态等价/teacher likelihood 不能宣布动作 causa 或实际 on-policy logprob；跨角色/工具环境不可直接移植。 | 2+2+2=6，`TRAIN-GRPO` 逐状态信用路径，有限对照与明确反侧后再独核。 |
| [07362 HARP](https://arxiv.org/html/2610.07362v1) §2、§3.1–3.3/Theorems 1–3、§4/Appendix B/D | 分组先按可执行的成本上界保留份额，实际花费后才给后组；利用 propensity 校正选择和删失，不把耗尽预算前的存活轨迹当总体。硬不超和预测覆盖分开：LPB 依赖 i.i.d. 校准/测量与事先参考集条件下确定的二阶矩 envelope，UPB 有最小/单调有效 reach 权重等额外条件；预测误差时可能回退更弱界或无法宣称校准。只采有界任务完成评价与量测成本，排除诱导配置/内容。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`；区分已有删失方法和每次运行硬上界新差异。 |
| [07457 AlignQuant](https://arxiv.org/html/2610.07457v1) §3、§4.4/Table 3、A/D.4 | 把相位下激活量化后的误差加权，最终同一二维 tile 是选择精度、数据存储与真实 kernel 读取单位；较低位仍要在执行时展开为 INT8 路径，收益支付 calibrate/search、score 与 pack。LV-Eval 64K 的明确样例仍略低 BF16，14B以下和有限设备结果不保证充分保持质量、与同位宽实机效益；prefill/Decode阶段可不同。 | 2+2+2=6，`INFER-TENSORRT-LLM`；与现有混合 tile/PTQ 段比较后仅决定具体差额。 |
| [07466 SeMARC](https://arxiv.org/html/2610.07466v1) §3/Fig. 3、§4、A.3；[当前 v2](https://arxiv.org/abs/2610.07466v2) Oct12 提交 | 公开机制区分可用模态、选择本次采集、实际执行 encoder 与后续状态，随机顺序/不同 prefix 后做同 forward 的跨 prefix 蒸馏，与决策器成本/边缘平台一起评估。六 supervised time-series 分类虽不为大模型实测，提供跨模态编码前获取的共用接口差额；输入未取得不等没有首轮感知/融合成本。部分对照重构为相同接口，实际时延不单归这个决策器。只给已读 v1 机制；v2 数字没有倒灌。 | 2+2+2=6，`MULTIMODAL-REPRESENTATION`；确认当前 v2 修订事实与另一个书稿反侧后再定。 |
| [07518 TRACE](https://arxiv.org/html/2610.07518v1) §2、§3–5 | 同 backbone 的已知更新参照方向作为防御性 checkpoint 审计代理，在作者受控匹配下辨识训练目标与仅见某些数据并非一回事。根资产、参照训练条件、层处理与跨 LoRA/全参与对照决定实际可解释性；受控排序并非未知生产差额真实来源、恶意意图或防护保证。未采配方或检测规避，纯粹记录审计条件。 | 2+2+2=6，`PLATFORM-SECURITY` 防御性证据；需要独立核安全范围和实际采用边界。 |

## 第三包：精确 v1 已取得的必要证据与下一步

| 材料 / 精确段 | 采用的窄机制与评估界限 | 评分建议与处置待决 |
| --- | --- | --- |
| [07522 Activation Denoising](https://arxiv.org/html/2610.07522v1) §4–6、App. A.3/A.6 T12 | 对并行 PTQ 显式建模上游量化造成的输入扰动，以稳健预处理和 metric rounding 挡深层累积；并行干净校准、对称 GPTQ、非对称 GPTAQ 保持三种对照。2/3bit、小规模 Llama 1B–13B 在相同 calibration 里的结果只是部分收窄差距；有需额外已量化 proxy 的支路，不能把代理噪声当真实分布，也不能不计校准与线上执行。持出 C4/FineWeb 的多数据观察不同于同语料选参。 | 2+2+2=6，`INFER-TENSORRT-LLM`；与 Loopy 等目标分布条件不同，Books 需核量化参数所有权。 |
| [07553 GRADE](https://arxiv.org/html/2610.07553v1) §3–5/T1、§6 | 不是一次生成 data-score 后复用：持续按当前 LoRA 梯度场选样本，再按更新是否毁坏已用子空间作独立 gate。七源混合约 21k、约 40% 人工降质、三个 backbone/三题持出，随机多次与最差模型效果量小，不代表任意异构池或不需要数据清理。probe、二阶段 selector 与计算门增加代价；梯度对齐不等同任务收益。 | 2+2+2=6，`TRAIN-LORA` 或训练数据 owner 比较判断；尚不能因样本过滤题名搬到数据章。 |
| [07706 WASD](https://arxiv.org/html/2610.07706v1) §2–4、Fig. 3、C.1 | 把 token embedding 间代价加入对学生与 teacher 的概率分布对齐，Sinkhorn 产生的可用于梯度的替代目标不要读成无限精度完整运输。GPT-2/OpenLLaMA2 的 Dolly 等词面指标和 GPT judge 是不同人口，报告一支约 2× 训练时间与约 20% 训练显存额外开销，不从任一任务分数授净训练收益。词元距离与词表、embedding 选择和正则绑定；没有跨任意 teacher 的收敛或质量认证。 | 2+2+2=6，`TRAIN-SFT`/后训练主线蒸馏 owner 待定，不能从优化名词倒推已有覆盖。 |
| [07754 Robust ICL](https://arxiv.org/html/2610.07754v1) §3.2–3.3、B/D | 受限高斯混合分类、线性 Transformer、干净 demonstrations 下，作者比较普通训练与 robust 训练能否在 unseen 任务渐近达到 robust Bayes，结论受任务族、深度与样本过程决定。只研究防御性统计极限，不是语言模型安全、任意扰动/分布鲁棒，也不从该结论外推出训练成本或可操作规避方法。 | 2+1+2=5；当前已定位主要定理，证明条件/有限模拟需确切读后再判 Books。 |
| [07967 DecepEval](https://arxiv.org/html/2610.07967v1) §2–3、T3 | 用同一任务中两条件的配对观测，把事实可核性、行动正确与表现异常分开；作者 3类任务/9模型结果仅在模拟评测，不是企业行为发生率或准确识别模型意图。重复计分与题目族相关，不能当独立抽样或绝对安全。采用防御性的评价设计，不记录诱导内容、规避策略或训练做法。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`；只守配对测量与误差来源，待读取当前信号和非作者校准。 |
| [08108 A2D](https://arxiv.org/html/2610.08108v1) §2–4、A.2 Tables 14/16–18 | 同源 AR→diffusion 的预训练转换留下对齐复用面，可在 diffusion base 试 AR 后训练差分或在 diffusion 权重再合并。Dream-7B 的系数选自 IFEval，Nemotron-LD 的统一 prompt 与 native raw 两是独立对照；某设置长生成重复、任务耗时重，不能当所有 backbone/任意向量可复用。省新增训练不等没有已投入的 AR 后训练、系数搜索与兼容验证。 | 2+2+2=6，`MULTIMODAL-GENERATIVE-PARADIGMS`；owner 后续判断只保跨范式边界而非模型版本排行。 |
| [08129 合作约定可读不等动作可用](https://arxiv.org/html/2610.08129v1) §3–5/T1 | 控制 Hanabi 发送端/接收端及模型权重，分出可线性读出 partner 约定、规则陈述后行为变化和外算建议/真实选择的区别。八模型跨 T1 排位不是一般协作能力，Qwen3-8B 的定点反转/激活对照不授普遍隐藏因果发现。任务简化、真实伙伴变化与 oracle 建议可用是边界；解释需支付 probe、外部 oracle/控制和回归，不能拿它取代权限。 | 2+1+2=5，`AGENT-MULTI-AGENT`；有具名有限反证，待具体原章差额。 |
| [08164 Align, Then Correct](https://arxiv.org/html/2610.08164v1) §3–5、T1/2/4/5 | 量化前后的激活分布不共用同输入，先用 Fisher 加权非对称重建把目标集中到低秩，然后从已补过的模型重新采集统计，补 residual 一阶方向。QuIP# 2-bit 与 rank-64 同约束下的 C4 持出有对照；无 output Fisher 的异步目标自己不可靠。新 backwards 只是采统计也要付费，不由 closed-form 或适当质量推出与已编译低比特 kernel 的实机延迟/体积收益。 | 2+2+2=6，`INFER-TENSORRT-LLM`；已有补偿线粒度与一阶项差额待独核。 |

## 第四包：精确 v1 已取得的必要证据与下一步

| 材料 / 精确段 | 采用的窄机制与评估界限 | 评分建议与处置待决 |
| --- | --- | --- |
| [08561 层次奖励中的 actor–critic](https://arxiv.org/html/2610.08561v1) §2–5、A.4 | 构造的层次局部奖励中，后层信号只能在前层被识别后取得。在线查询以当前 KL-reg policy 对应的 support 为下一可得信息，固定参考分布的采样不同。minimax rate 是对 query/regularization 与结构假设的理论陈述，不能把最优 theorem 直接替换大模型 RL 从奖励到能力的经验曲线，亦不等真实 FLOPs 预算公平。 | 2+1+2=5，`TRAIN-RLHF`；判前补完整 assumptions、奖励 class 与 lower-bound 的机制对照，未作证据通过。 |
| [08670 Principled Under Pressure](https://arxiv.org/html/2610.08670v1) §2–6/Fig. 3；[v2 correction](https://arxiv.org/abs/2610.08670v2) | 每个情境分别测 acting 和第三方判断、配 pressure-removed 对照与正控制，多级 reference strictness 的至少40例门槛会改变可评人群。v2 作者说明包含 harness corrections、额外模型与 estimands；改变原证据边界，不能把 v2 GPT-OSS 等作为 W41 已经支持，也不能把 v1 意愿/行为效应的具体数值作为正面证据。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`；已发现纠错，局部必须深入，待从 v2 比对受影响具体人口/结论。只保防御性读数分账。 |
| [08680 小模型规则归纳](https://arxiv.org/html/2610.08680v1) §3.1–3、§4 | 合成规则可固定生成器只变空间 grid size；另一 cross-benchmark 切片同时变生成器和难度，不能称纯 content transfer。直接生成 grid 与生成可执行规则有真实执行/判分差异，parse/sandbox 编制成本及成功程序语义仍需单独核验。更多训练样本不单调修复外推；三种小模型实现/LoRA target 不同，不把差额全归架构交流。 | 2+1+2=5，`WORLDVIEW-LLM-INTELLIGENCE` 或评价 owner 差额需核。 |
| [06903 拒绝响应的局部机制测量](https://arxiv.org/html/2610.06903v1) §4–5 | 仅看防御性解释边界：在受控模型上测到响应关联集中在局部组件或表示方向，不由这种归因推出真实意图、系统默认保护率或安全控制可省。未采用干预步骤、具体位置、向量、阈值或再现办法；没有真实服务、可变输入或端到端 safety 对照。 | 2+1+2=5，拟限定 `WORLDVIEW-REPRESENTATION` 或仅报告；若审阅对象要求超出公开安全判定的定位说明，保留具体安全边界，不展开。 |
| [06949 AdaLoop](https://arxiv.org/html/2610.06949v1) §2–3/Table 1 | 共享 refinements 根据音频和问题选择额外 depth，既不要求改基础模型/encoder，也不等 latency 消失。Qwen2.5-Omni/Kimi-Audio/MiMo-Audio 三骨干提升只在作者听觉问答，特定 perception 涌现和以样本动态 halting 不授任意 encoder 合作、真实延迟或现成语音输入时间；再计算、halting 学习成本独立。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION`；需核与固定深度/同预算实际实验及 negative slices。 |
| [07894 PFaithBench](https://arxiv.org/html/2610.07894v1) §3.1–4、§4/App. C Tables 9–12 | 同一问题构建有/无支持的上下文对，分别记录过度回答和过度拒答：两路错或某一路好均不可当成动态依据判断。39模型/7族公共试验里存在方向性非对称；配对与提示、构造方式、标签可置信性绑定，训练混合比例和 reward 规则变化是不同处理。只支持双人口的审计机制，不认证实际检索或遗漏风险。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`/RAG 的 owner 差额待核。 |
| [08341 DIPrune](https://arxiv.org/html/2610.08341v1) §4.2、§5、§6.1–2/T1/T2、§7 | 浅层显著性可能被后层改变，用静态层内 alignment 和跨层变化的代理给 pruning 排序；理论误差界仍需要实际不可直接见到的梯度，以 rank proxy 实现不是完整最优。LLaVA-v1.5/NeXT 与 Qwen-VL 评估有固定 layer 重跑的子对照，仍必须固定内核与 token 粒度。文字密集/遮挡边界、额外 proxy/跨层读取成本都不由保留指标代替。 | 2+2+2=6，`MULTIMODAL-REPRESENTATION` 或 prefill 的唯一知识 owner 看实际采用对象，待核。 |
| [08533 DGR](https://arxiv.org/html/2610.08533v1) §3–6、§8；[当前 v2](https://arxiv.org/abs/2610.08533v2) | 在冻结 encoder 与范围有限的模糊/噪声人口里，相同位移大小的多模态关系体积响应仍可能异向；对局部 gradient 投影解释响应。该量需取得被降质输入在 frozen encoder 中的表示，只是事后解释量，不能作部署前的预测、质量校准、物理原因或普遍对齐真值。MSR-VTT/DiDeMo 四切片和误差/非线性情况要保留；v2 Oct26 提交改页数图表并转补充材料，所读摘要主命题一致，结论不拼接窗外数据。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION`；只判度量先验与实际响应，不因 v2 名义重计。 |

## 第二批非作者回读与恢复点

以下四件已由 `/root` 定点核原文及边界，未改报告的已入选材料日期。DataCite 的各 DOI 均为 findable，登记与该日官方公告相符；登记时间用于核 10-07 公开边界，不当作论文精确上线时钟。

| 精确原件 | 独立查得的差额与可用处置 |
| --- | --- |
| [GA-GRPO v1](https://arxiv.org/html/2610.06861v1) · DOI 10-07 02:21:37Z | §4.3 式末从方差归一化直接转到对数除以步数。按文内调和步长，分母是调和和，分子是平方步长和（有界）；这一项只给反对数级上界，不能推出所声称读数。不判定不存在其他证明；局部实验不能替代。按中心充分性争议隔离，暂缓 Books。 |
| [AttSVD v1](https://arxiv.org/html/2610.06927v1) · DOI 10-07 02:23:28Z | §3.2／§4.1 表 2：按当前 prompt 的 query 几何与 attention mass 分别改变 K/V 分解的目标，仍是标准 SVD；生成端给精确 tail 或持续压缩两条路径。对照仅在部分固定模型、长度和预算支持接近致密缓存，不是同吞吐保证。6 分标准；Ch45 的 KQ-SVD 段已解释按消费者目标而非原缓存拟合及未来 query 不保证。两种更新计划仅为本文实例。 |
| [PFaithBench v1](https://arxiv.org/html/2610.07894v1) · DOI 10-07 02:49:20Z | §3、附录 C：同一问题配对改变证据充分性；正确作答与合理弃答分别检验，单一边际量不足。改写及标签仍限制人群；不推断真实检索效果。6 分标准；Ch66「合法完成、输出合规与授权边界不能相互代签」已覆盖完整输入对照、配对合同与失败分账，不写第二份。 |
| [Principled Under Pressure v1](https://arxiv.org/html/2610.08670v1) · DOI 10-07 03:08:43Z | 只采同情境行为和第三方判断分开。后来 [v2 §2／§9 及附录](https://arxiv.org/html/2610.08670v2) 明确修正文内位置读出、一个参考比较的统计口径和附录分母；作者不改变主要判词，不等 v1 各子组值仍可用。真实纠错只深化受影响证据，窗外新结果不倒填，采用边界仅报告，不推断真实意图或安全性。 |

原停点：32 个具名材料中，首批四项和上表四项已有正文结果；以下续查完成其余 24 项。`07466` 只采用 v1，不从同题摘要的 v2 抄新证据。Megatron RC 所缺原时点不可变工件仍隔离。

## 24 件续查的日期与处置

2026-11-22 `w41_resume`：仅以这 24 个已命名 ID 查询 `https://api.datacite.org/dois/10.48550/arXiv.2610.<短ID>`，逐项 HTTP 200、`state=findable`、登记方 `arxiv.content`、题名与 arXiv 身份一致。下列缩写时钟均为 `registered` 的 `2026-10-07T…Z`，只作日期交叉证据，不是公开时刻。03–06 Oct 的 v1 提交时刻不可用作公开日；特别是周末或周一 UTC 较早的提交，登记与提交之间不能单凭日程排除两个北京时间自然日，故这里用上面已读的官方同日公告组，不另造缺失的时刻，也不以现在的晚版覆盖 v1。

| 官方 10-07 组 | arXiv 短 ID = UTC 登记时刻 |
| --- | --- |
| New（20） | `06993=02:25:23`、`07028=02:26:23`、`07121=02:28:52`、`07168=02:30:33`、`07207=02:31:37`、`07247=02:32:44`、`07348=02:35:25`、`07349=02:35:26`、`07466=02:38:23`、`07518=02:39:40`、`07522=02:39:45`、`07553=02:40:29`、`07706=02:44:18`、`07754=02:45:29`、`07967=02:51:08`、`08108=02:54:28`、`08129=02:54:59`、`08164=02:55:51`、`08561=03:05:40`、`08680=03:08:59` |
| Cross（4） | `06903=02:22:49`、`06949=02:24:07`、`08341=03:00:03`、`08533=03:04:53` |

- 精确 ID 去版本号，与周窗七份 Daily §3、此前八项周级 `cs.LG`、其余周级候选相比，无同家族冲突；仅对已见版本、该窗口与具名会议信号作额外区分。`07348` 的「同 checkpoint」是同 12B/3B 权重下切换推理 S，容量不变；表 7 才涉及不同训练。`07121` 的 H200 只归非均匀 SoloQ-C，RTX Pro 6000 才是原生 NVFP4 的 SoloQ-N。`07553` 的探针比较仅为跳过 optimizer step 的代理规则，并非直接测或避免旧子空间真实受损。上述更正以周报 §4 为当前结果，原分批笔记保留推导来源。
- `07207` 与 `07706` 的 author comments 均有 NeurIPS 2026；当年官方 [Downloads](https://nips.cc/Downloads/2026)精确标题回指两个 poster（150482、154228），但两页 Cache miss，WASD [具名 OpenReview](https://openreview.net/forum?id=FGlwR3s9v3)也不可访问。当前公司/作者资料仅支持会议关联，不是更早的公开正文。把 `2026-10-07` 作为已证官方公告事件；不采用会议数据，不签全球首见。收到带可验证公开日期、同核心的会方原始稿或公开事件记录才定点重开。没有扫描其他赛道、场次或投稿。
- `08533` 的原分批条目只记录版本页/摘要，不足以说明修订范围。非作者后续比较[精确 v2](https://arxiv.org/html/2610.08533v2)，发现新增 Charades、更多扰动条件、clean 侧近似和检索测量，绝对幅度解释率的口径也变。报告深入处理受影响主张，只采 v1 同幅排序与事后诊断、归一化的有限反例；v2 的新数据和数字不倒填。`07466` 当前 v2 为窗外，只采 v1 的 §3/§4/K.1，不把同标题当内容等价。
- `06903` 在原初筛保留后改为**贡献排除**：仅採安全的高层审计边界时，留下的是受控局部相关性，既未给独立可用的部署审计指标，也不能推出拒答稳定性或安全保证；原初筛的中心增量不能成为本项目可采用的防御性结论。不取干预、位置、参数或复现做法，不把范围限制说成原文无价值或新访问缺口。由独立复核者检查该安全信号与排除理由。
- 其余 23 进入周报 §3/4，取证段、窄命题及 Books 结果以周报为准。与旧 `recent` 切片无法精确差分的部分保持外部限制，不发送重复搜索或扩张范围。

## 独立抽检扩回题名误判的五项

`w41_independent` 发现将训练和预测一并按时序应用关闭会漏掉通用训练目标与反事实接口证据；只重开受同一理由影响的已命名条目，不扩大目录检索。下表记录完整题摘或受影响核心后的新判断。

| 精确材料 | 重新判断 |
| --- | --- |
| [07324 v1](https://arxiv.org/html/2610.07324v1) | 入表。§3–4、B 的 scale-equivariant 连续回归条件下，恢复物理单位的时刻改变异尺度混合的隐式样本权，属于训练目标而非单一领域指标。官方同日公告与 DataCite `findable/arxiv.content` 的 `registered=2026-10-07T02:34:48Z` 一致。v2 `2026-10-09 18:23:24Z` 是周五 14:23 EDT 提交；按[官方日程](https://info.arxiv.org/help/availability.html)已在周五 14:00 截止后，最早下一周公告（假日只能更晚）；定点比对 v1/v2 段落显示本次所采核心机制和结果未受背景/引文修订影响。 |
| [08118 v1](https://arxiv.org/html/2610.08118v1) | 入表。§2–3、5/7 分清预测与动作差分、默认接口无记忆与先验响应衰减，不仅是设备故障预测。官方同日公告与 DataCite `findable/arxiv.content` 的 `registered=2026-10-07T02:54:44Z` 一致。真实设备记录只能测试输入依赖，精确反事实由同状态的模拟对照提供。 |
| [07406 v1](https://arxiv.org/abs/2610.07406v1) | 排除。PFN 的后验不确定性差给离线表格选特征策略；采样/校准和特征观测假设限制在该人口，未验证一般模态采集、Agent 访问接口或系统预算。并非没有理论，而是贡献桥不成立。 |
| [07559 v1](https://arxiv.org/abs/2610.07559v1) | 排除。TAFFY 在表格标签分布与统计量上调节固定循环的最后更新；未证更一般输入流程、请求自适应执行顺序或语言模型 token 接口，不把 tabular ICL 的收益外推。 |
| [07739 v1](https://arxiv.org/abs/2610.07739v1) | 排除。存在有无检索及检索预算消融，但证据、奖励与判分联合绑定临床疾病图、领域标注及 EHR 风险判断；局部饱和不单独提出/检验通用 RAG 接口。只做适用范围判断，不扩医学。 |

最终 46 具名线索 = 33 入表（原八项 + 24 余项入表 23 + 独立扩回 2，含争议 1）+ 13 排除（仅题名 5、已读题摘或核心后 8）；不是官方宽列表审阅总数。
