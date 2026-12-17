# 2023-11-30 Daily 独立复核停点

复核者：主对话（非本日作者）。只核 2023-11-29 北京时间来源窗。以下是首批原件结果，不等于整日报通过。

独立重取 [05:06:46Z 同期原榜](https://web.archive.org/web/20231129050646id_/https://arxiv.org/list/cs/new)，SHA-256 `d646a31c6960511af1245680f583e267273f6c9211937da4794e6f09049f0075` 与作者载荷一致。New 411、Cross 61、Replace 239 是原始榜项，不是全文审阅数。

| 榜位 | 实际核证与处置 |
| --- | --- |
| #67 AR 文生图的语言初始化 | [arXiv v1](https://arxiv.org/html/2311.16201v1#S2) 与 [NeurIPS 同题 PDF](https://openreview.net/pdf?id=PxiuaUKf8y#page=1) 的 Fig.3、5B 文本继续能力表及 Fig.6 核心对照一致。论坛触发验证、公开 REST 403、10-01～11-29 exact CDX 查询成功但为空，均不说明此前不可见。[PMLR 撤回通知](https://proceedings.mlr.press/v239/zhang23a/zhang23a.pdf)只针对 workshop 版本、理由是另会双投政策；arXiv 履历仍有有效稿，不能由跨渠道撤回判断其无效。当前移至 §5 作时序保留，不采正面证据。 |
| #69 Continual Instruction Tuning | [v1 Table 2](https://arxiv.org/html/2311.16206v1#S4) 匹配 Benchmark 2 最后一阶段，59.25/21.09、71.48/5.75、72.98/2.71 是性能/遗忘，附表另一划分有不同数；任务身份与新增投影参数的路线不等无条件替代回放。 |
| #85 Influence Scores | [v1 PDF](https://arxiv.org/pdf/2311.16298v1) T2 选固定减少 52% 的三行，6.04/5.48/2.94% 是同一个私有域的相对 DCER 上升，不是同一方法跨域平均。额外算分和别域结果不能从最优格推出净省训练。 |
| #129 Fast 2-bit | [v1 T1/T2](https://arxiv.org/html/2311.16442v1#S4) 等型号的 3090 此三路各 25.9/37.5/45.2 token/s，但表列 290/320/350 W，不能解释为等功率或生产 SLO；有效位宽含尺度/零点，量化准确与实际效能分测。Ch49 已有带宽所省与解包/写回成本分账。 |
| #171 MMMU | [v1 T3](https://arxiv.org/html/2311.16502v1#S4) 三难度 2,946+4,917+2,637=10,500，分数 76.1/55.6/31.2、总体 55.7；不以 11.5K 当分母，不复写双用例题，不把文本先验探针当同等输入。 |
| #172 TFMQ-DM | [v1 Table 1](https://arxiv.org/html/2311.16503v1#S3) LDM-4 的 4/8 冻结对照保时间条件信号，FID/sFID 仍差于 32/32；不是整流程量化、实时端到端或普适迁移。 |
| #209 MobileDiffusion | [v1 Table 4–5](https://arxiv.org/html/2311.16567v1#S4) MD 品质随步数反退；1,232/238 ms 是同体系设备测量，MD-Lite 改骨干；SnapFusion 脚注明 iPhone 14 Pro，不混为同 iPhone 15 Pro。 |
| #238 Long Range Abilities | [v1 Table 3](https://arxiv.org/html/2311.16620v1#S4) 四任务组的 68.52/59.92 是不同位置方法组合，和完整套件及长语言建模都不互换。 |
| #307 Self-Consuming Loop | [v1 §§3–4](https://arxiv.org/html/2311.16822v1#S3) 单个数据循环重训，真/合成比例改变，多样性用 token 级规范化编辑距离；没有按互联网语料、规模或自训练通用阈值外推。 |
| #332 Falcon | [v1 §5.3](https://arxiv.org/html/2311.16867v1#S5.SS3) 约少于 64 微批／副本才观察到 interleaved 1F1B 有益；稳态 ramp-up 后不见收益。9 月工件及 3D 并行披露不重复；此日期采用具体拓扑下的经验，不误写硬阈值。 |
| #352 Visual Contrastive Decoding | [v1 T3](https://arxiv.org/html/2311.16922v1#S4) 数值分别是评估者的 Accuracy/Detailedness，不是对每个事实核验；两路推理的成本和适用图像条件另结算。 |
| #399 ADD / SDXL Turbo | [v1 T1](https://arxiv.org/html/2311.17042v1#S4) 同对照一步 FID/CS 20.6/.319、四步 20.3/.317，不能和 ADD-XL 人评绑成同模型；Stability 当窗公告和 arXiv 同家族，权重提交时间本身不证可见。 |
| #400 LLaMA-VID | [v1 T4/T5](https://arxiv.org/html/2311.17043v1#S4) 两路读出 53.3/54.3/55.5 是 GQA；同一表系 1 个 context + 256 个 content 比两 token 得分高，不能当无损压缩。长视频阶段使用专门数据，不能把训练差异归给节省 token。 |
| #402 MobileCLIP | [v1 T1、T3(d)](https://arxiv.org/html/2311.17049v1#S5) 的同组第一步确 44.5/41.8→51.9/69.3，之后单增 distill 分数维度反退；1.3 h 是预存后每 epoch、8×A100-80GB，不含数据合成；端侧单批速度另测。 |
| AWS Trainium2 与 Bedrock GA | [芯片厂方原文](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips)仅证明规格/计划，不能把预测的组合规模和单卡比值乘为实测；[GA 原文](https://aws.amazon.com/blogs/aws/knowledge-bases-now-delivers-fully-managed-rag-experience-in-amazon-bedrock/)确分检索、生成、同步，公开返回引用不证明正确性和授权。未运行服务。 |

## 后批首版

原榜与当前 §3 的 63 个 arXiv ID 一一绑定（43 New、1 Cross、19 Replace），其余三条为表外。以下只核采用命题，不按所有图、所有附录或本月其他日期扩审。

| 榜位 | 独立核证与处置 |
| --- | --- |
| #26 CPU Diffusion | T1–2 对 50 步相同三种位宽策略，既看 6.32/5.5/5.2 秒，也看 FID 30.58/30.63/35.46；性能不能跨到其他 CPU、分辨率或服务。 |
| #90 Sparsified VideoQA | T4 0 与 10 文本词下的一段/20 段数字如日报；文本和视频两个输入轴不能互代；带选择器成本也不是原始数据而不读图的省。 |
| #124 MPGD | §5/Figs. 4–5 明确 DDIM 步数不是全部模型调用；KID、LPIPS、耗时的指标分别比较。未采用 FaceID 或与身份相关的流程。 |
| #141 TextDiffuser-2 | T2 的同 LT+RB 下 Subword/Char 15.48/57.58 与 F 42.13/75.06；少样本数据量是 T1 的另一个轴，不证明字体普遍更准。 |
| #151 Visual Supervision | T3 同一轮数有无辅助预测的 83.7→84.7、78.7→80.2；不是 T2 的数据已改对比，多轮不同；较难 POPE 切片 75.4→75.3。 |
| #159 Partially Shared U-Net | T2 是联合补全的已知条件/输出路由而非速度表。Figs. 4–6 的训练步、图文质量、部署采样成本是不同读出。 |
| #174 StraightFM | T2 FID-50K 2.82 对 fast-ode B 2.47；少步训练配对与采样预算另见 Fig.3–4 和 §5.2，不从质量表推实测净速。 |
| #200 RTLFixer | T3 语法 73→93 但模拟行为的 Pass@1 只 11→16，编译成功不等逻辑通过；仅普通硬件验证信号，不运行代理或攻击。 |
| #226 GPU monitor | §III Theorem 1 特定 PE 故障传播及只一个故障的假设；不同误差模式需重新验证可区分性，只保防御原则，不保具体布局或规避方法。 |
| #274 EMMA | [确版 PDF](https://arxiv.org/pdf/2311.16714v1#page=8) T2 是自由表述；.68/22.0 与 .78/17.0 的输入模态不同，文本通道提供训练对齐但不是独立部署控制。 |
| #313 CharacterGLM | §4 T4 是多列点评，不与 §4.2 多轮人工择一合成同任务成绩；人工角色、数据生产和交互反馈无等成本独立消融。 |
| #355 SparseCtrl | T1 误差全观测时 8.92 对 8.37 反退，缺七八分时 7.40 对 14.84 改善，另测一致性；稀疏条件不担保开放域世界/物理一致。 |
| #378 Ranni | 确 v1 正文的 T1 中颜色评分 .5446→.6893、空间 .1833→.3167。多个列走不同评分器；面板设计和上游语言模型训练另付，不借 2024 代码或重发修订。 |
| #379 MVBench；#398 EILEV | MVBench T2 34.7 文本、51.1 视频，与采样 100 帧的不同模型非等观察；EILEV §3–5 的造数簇和长尾划分不等 inference 示例单独贡献。 |
| #467 Preconditioned SGD | 确 v1 §1.3–1.4、§3–7：非插值有 minimizer 处的剩余噪声约束，期望入邻域与路径收敛分开；不能拿二次目标下的界担保真实预训。 |
| #13 Predicated Diffusion | 只采 T2 的约束表达与 T3–4 定性实例；逻辑损失用于注意力引导，不是独立正确性验证，也无总体成功率。 |
| #27 ERASER | T2 四集不全是视觉，T3 把请求等待与总触发的分片重训计数分开，Imagenette 具体反侧已更新。只保公开的非操作性生命周期评价，不给权重删除认证。 |
| #54 Shortcut bias；#104 Speed-aware sampling | 前者 T1 的特征列是偏向该特征的成员比例，末列才是分类正确率；后者直接在 v1 T4 比 DINO 四切片及与其它 SSL 的边界，不归为去掉全部捷径。 |
| #123 CDEval；#131 CLAP | CDEval [v1 PDF](https://arxiv.org/pdf/2311.16421v1) T4 UAI 的人群域样例为模型量表反应、Fig.4 另为翻译输入；CLAP [v1 PDF](https://arxiv.org/pdf/2311.16445v1) T2 的 SUN09 三提示均值反退而标准差缩小，不能合为稳健性同向提升。 |
| #155 ChartLlama；#163 ArGue | ChartQA T2 同模型 Human/Augmented 48.96/90.36 的问题分布不同，T3 图编辑是另一协议；ArGue T1 的 H 是 base/new 调和平均，T3 消融不认证真实因果属性。 |
| #169 LLMGA；#277 RankingGPT | LLMGA T1 对比 13B+扩散微调协同与单文本控制，未微调组合 FID 可退；RankingGPT T4 的参考是最终 RankingGPT 行，两域、两大小都要对齐，LoRA 与参考行差不证明独立外域增益。 |
| #321 RELIC | App. A.2 T1 测已标注的生成事实片段，不是用户研究的认知负担；多样回复一致不能签发外部事实。 |
| #350 RichDreamer；#358 CIM；#389 Diff3F | RichDreamer T2 是渲染的 CLIP 指标；CIM T1 的 MFLOPs 是相对 LXMERT 的新增，用专门切片测而非真实因果；Diff3F 1% 容差两集结果不能当相同配准精度，去 ball query 也有反例。 |
| #305 Panacea | T3 的真实/生成/混合三人口同表 34.5/22.5/37.1；生成不能替代真实观测，检测指标不证明真实车的闭环安全。 |

## 机构与排除终核

- 独立解析 OpenAI RSS 实得 1,457 项，BJT 11-29 仅 16:00 的 [CEO/board 消息](https://openai.com/index/sam-altman-returns-as-ceo-openai-has-a-new-initial-board)，不入研究候选。复取 DeepSeek 四个 HF 履历、[确版卡](https://huggingface.co/deepseek-ai/deepseek-llm-67b-chat/raw/79648bef7658bb824e4630740f6e1484c1b0620b/README.md)和 [X 官方嵌入原件](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2Fdeepseek_ai%2Fstatus%2F1729881611234431456)，四个权重上传时钟与发现单一致，公开同日帖子点名 67B Base/Chat，标识时钟 BJT 23:14:50.421；模型卡限定 2T 中英数据、同尺寸 Base→Chat 附加指令微调，不从提交通用地推断公开，不采帖子排名或次年技术报告。
- 独立从 Amazon 两种发布页抽取日期字段：Trainium2 `2023-11-28T16:25:00Z`、Bedrock GA `2023-11-28T09:01:11-08:00`，均落 BJT 11-29。Trainium2 是硬件与未来集群设计目标，不是测量。Bedrock 是有分层接口的 GA，读取证据与生成不能互证；[Amazon Q](https://aws.amazon.com/blogs/aws/introducing-amazon-q-a-new-generative-ai-powered-assistant-preview/) `09:39:26-08:00` 为同窗但只到产品预览与演示，不入表。Stability 与 ADD 合并，手机证据另在 v1。
- GitHub 公布的默认分支提交页按 UTC 窗返回 200：[ChatGLM3](https://github.com/THUDM/ChatGLM3/commits/?since=2023-11-28T16%3A00%3A00Z&until=2023-11-29T15%3A59%3A59Z) `main` 五项含两条并单，无后页。独立复取另外三份补丁：README 只加教程链接；LoRA 文档/演示修正并非新权重、训练机制或可比分组；cookbook 改路径/依赖。仍缺同期研究档。 [ERNIE](https://github.com/PaddlePaddle/ERNIE/commits/?since=2023-11-28T16%3A00%3A00Z&until=2023-11-29T15%3A59%3A59Z) 显示 `release/v1.5`、[Qwen](https://github.com/QwenLM/Qwen/commits/?since=2023-11-28T16%3A00%3A00Z&until=2023-11-29T15%3A59%3A59Z) 显示 `main`，各零且无后页，不证明当时全分支或组织全量。
- 四类具名排除的反证范围：[OKR #199](https://arxiv.org/html/2311.16542v1) §4.1/T1 只是双流程的人评，不能分离等调用预算的编排增益；[BEV #287](https://arxiv.org/html/2311.16754v1) 是模拟数据的鸟瞰分割，不测通信或实际控制；[DiffuseBot #404](https://arxiv.org/html/2311.17053v1) 虽含实体制造，目标是形态与控制共同设计，不是 VLA 或部署链增量；[ICA #463](https://arxiv.org/html/2311.16849v1) 的 GP 极限可辨识条件只适用于该模型，不能迁移成 Transformer latent 因子的识别结论。
- 原榜其余排除分层抽查：领域单任务 #10、综述 #261/#300/#374（#374 官方题摘要点是汇总既有声称）、安全类 #15/#20/#41/#49/#268/#394；仅核范围及可独立的非操作性防御评价，#49 的合成到真实数据集反退、#268 FPGA 特定条件不升格为部署保障，不记录攻击方法；深度证据与确版排除另见 [修订回执](REVISIONS-CALIBRATION.md)。不称全文或所有 711 行逐项独立阅读。

以上是首发、表外、分层排除的独立记录；确版修订、状态和整日报签收另记。
