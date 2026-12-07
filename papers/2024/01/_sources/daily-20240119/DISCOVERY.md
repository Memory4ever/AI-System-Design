# 2024-01-19 Daily｜发现与首批准入

接力 `ASD-DAILY-2024-0102-RELAY`，本日窗口北京时间 2024-01-18。

共享缓存 [20240118050338 原档](https://web.archive.org/web/20240118050338id_/https://arxiv.org/list/cs/new) 实盘标题 Computer Science、Thu, 18 Jan 24。SHA-256 `521779d42f45191c148f9ba3fce0024f8932849730e12e90c7174b8e2f089468`。New 1–356、Cross 357–408、Replace 409–642，三段完整、642 个唯一 ID。按生成/采样、推理运行时、训练 sharding、测量与 Agent 的题名和同义表达查漏后读相关题摘；不全篇处理宽榜。

| 身份 | 初判 | 判断依据 |
| --- | --- | --- |
| [N30 GET](https://arxiv.org/abs/2401.08639v1) | 拟入选 | 用离线噪声/图像对学习求解固定点，拟减少外层扩散步骤；需分清一步、内部 solver 次数与同质量全成本。 |
| [N83 SiT](https://arxiv.org/abs/2401.08740v1) | 拟入选，深入 | 固定 Transformer 骨架分别改变路径、预测目标与确定/随机采样，区分 denoiser 与 transport 设计差额。不能从单数据集工作点推出通用 FID 优势。 |
| [N87 HuixiangDou](https://arxiv.org/abs/2401.08772v1) | 拟入选 | 群聊中触发与回答分责；要核判断无需答的对照及误拒，项目实践不等跨群保证。 |
| [N199 Diffusion-ReTrac](https://arxiv.org/abs/2401.09031v1) | 拟入选 | 梯度归因受 timestep 范数系统性偏置，重归一后比较待查询样本与泛影响样本；归因代理不是因果证据。 |
| [N207 VideoCrafter2](https://arxiv.org/abs/2401.09047v1) | 拟入选，深入 | 先联合训练空间/时间再用高质静图调空间分支，检查画质迁移是否同时损害动作；只看普通媒体生成。 |
| [N254 InternEvo](https://arxiv.org/abs/2401.09149v1) | 拟入选，深入 | 把序列/参数等分片、冗余和 overlap 联合考虑；与可用 FlashAttention、长度、拓扑等一并核对，MFU 不代总耗时。 |
| [N262 Fwd-Prompt](https://arxiv.org/abs/2401.09181v1) | 拟入选 | 用两个梯度子空间比较当前任务、既有任务和未来任务，区分不忘与前向迁移。 |
| N47 / C 中领域项 / N76、N126、N187 | 排除或仅留安全标记 | N47 是教育综述和路线提议而非新增模型实证；不提取攻击、入侵或双用构造；序号由原榜复查。 |
| N51 FastGen / R565 / R568 / R614 / R641 | 定点差分 | FastGen 的 Dynamic SplitFuse [2023-11-05 官方原文](https://www.deepspeed.ai/2023/11/05/deepspeed-fastgen.html)已经可读；本日报道只能讨论新比较或技术修订。Replace 分别核 GPU 优先级、低秩量化、Agent 训练、专家放置的实质增量；原榜日期与 v2 提交日不混用。 |

[Google Research ASPIRE 01-18](https://research.google/blog/introducing-aspire-for-selective-prediction-in-llms/)的选择性预测、自评与软提示有 [2023-10 作者原稿 2310.11689](https://arxiv.org/abs/2310.11689v1)，不把博客二次介绍算首发。需确认博客是否确有新实验、报告或实质修订再定准入。其余固定入口、按需触发、初筛余项、版本差分与独立校准仍待处理。混元不恢复。

## 作者接续与首批校准

本日独占写作仅 `papers/2024/01/19/README.md` 与本目录；源窗 UTC `[2024-01-17T16:00:00Z, 2024-01-18T16:00:00Z)`。以同一原榜重算 SHA-256、dateline、三段标题与连续的 item1–642；642 个唯一 abstract href，末项 `2401.08556`、页容量 2000、无下一页数据。01-18 公告与 abs 提交时间分账。以下为作者题摘与具名触发依据，不是正式证据或 Books 请求。

| 本批判题 | 证据定位、拟采用最小差额及反侧 |
| --- | --- |
| 拟收 N83 [SiT v1](https://arxiv.org/abs/2401.08740v1)，2+2+3=7，Ch24 | 固定 DiT 主干，拆开连续时间、路径、预测对象、采样随机性与 diffusion coefficient；能不能在同主干、等训练和采样代价下分离这些选择？只给 ImageNet 256 条件域，不把 2.06 FID 外推；公开提交是 01-16 UTC，公告以本榜为准。 |
| 拟收 N84 [Fixed Point Diffusion Models v1](https://arxiv.org/abs/2401.08741v1)，2+2+2=6，Ch24 | 不是把整条采样压进一次固定点蒸馏。把隐式求解置于每步去噪器，近邻 timestep 可复用解作初值并重分配迭代；拟核内部求解迭代、外层步数、真实时间与同质量比较。单一 FID 或参数倍率不足。 |
| 拟收 N199 [Diffusion-ReTrac v1](https://arxiv.org/abs/2401.09031v1)，2+1+2=5，纠错受影响部分深读 | 归因量被 timestep 引起的梯度范数波动支配；比较归一化前后泛影响样本和与查询相关的样本。如果只有排序变化而没有相关的代理质量对照，要收窄；不将启发式数据归因说成训练因果、个人数据恢复或攻击。 |
| 拟收 N207 [VideoCrafter2 v1](https://arxiv.org/abs/2401.09047v1)，2+2+3=7，Ch24 | [同团队 changelog](https://github.com/AILab-CVC/VideoCrafter/blob/main/README.md#-changelog)明写 01-18 发布项目及报告，512×320 checkpoint 另在 01-26。先联合训练空间/时间后冻结时间，以高质图微调空间；判题是强耦合参照是否真正把画质提上来并保留所测动作，不推所有类别或新场景、不测试滥用。 |
| 拟收 N254 [InternEvo/Buff v1](https://arxiv.org/abs/2401.09149v1)，2+3+2=7，Ch36 | 拆序列/状态的层级切分和冗余，选择性 overlap 和碎片管理；判题是哪些成本影响拓扑下的可行配置，不能用 MFU 替代吞吐/显存全账。[当前项目日志](https://github.com/InternLM/InternEvo/blob/develop/README.md)的 01-17 条只指向 InternLM 系列，[PyPI](https://pypi.org/project/InternEvo/0.2.2.dev20240118/)同名开发包实际 01-25；不证明本文或同一实验提前公开，也不重复计软件发布。 |
| 拟收 N262 [Fwd-Prompt v1](https://arxiv.org/abs/2401.09181v1)，2+1+2=5，Ch29 | 对既有任务表征的残差投影，与复用预训练知识的方向分别约束 prompt 梯度；需要拆旧任务保持 / 未学习任务前向结果、单任务基线、投影降量与未来任务分布，不能把有限任务序列写成普遍正迁移。 |
| 代表排除 N30 GET 首公开；等价差分待最后确认 | [ICML 2023 Workshop 作者全文](https://openreview.net/pdf?id=f9eVDYrKXI)已有 GET、离线教师噪声/图像对和一步蒸馏；[NeurIPS 2023 正式稿](https://papers.neurips.cc/paper_files/paper/2023/hash/82f05a105c928c10706213952bf0c8b7-Abstract-Conference.html)已有摘要所称小模型 FID/预算比较。01-18 是 [arXiv v1](https://arxiv.org/abs/2401.08639v1)的公告事件，不是该机制首次公开；只查有无相对于会刊的实质增量。不拿错误相邻 ID 作身份。 |
| 代表排除 N47；安全范围 N76/N126/N187 | [N47 题摘](https://arxiv.org/abs/2401.08664v1)给教育应用综述、统一与 MoE 两条研究议程，不披露验证新设计的原始实验。三条安全材料仅核原标题与归类，不访问或提取可执行攻击/漏洞复现；若有发布方可安全引用的聚合防御结论只核其受控工作点，不作为复现待办。 |
| 暂不作首发结论 N87 [HuixiangDou v1](https://arxiv.org/abs/2401.08772v1) | [团队 Init project v0.1.0rc1](https://github.com/InternLM/HuixiangDou/releases/tag/v0.1.0rc1)显示早于本窗的工件，现有描述已有拒绝/响应分段（release 正文可能事后编辑，不能仅据现文定时）；比旧 tag 与 v1 的受控拒绝评价。若论文新增可核的失败分母或对照，可限定为评价证据，不算 pipeline 首公开。 |

首批请非作者核上述六项、N30/N47 和时序边界；本文作者继续各主题、公司原件与真实修订差分，不将未核部分标为完成。本资料不授权共享书稿写入。

## 补交：第二批边界与实质差分

| 具名判题 | 本窗候选或排除的最小依据 |
| --- | --- |
| **修正 N30 GET：旧方法不重计，新增成本工作点拟收** | 两份 18 页原件 [NeurIPS 会刊](https://papers.neurips.cc/paper_files/paper/2023/file/82f05a105c928c10706213952bf0c8b7-Paper-Conference.pdf) vs [arXiv v1](https://arxiv.org/pdf/2401.08639v1)实作差分。§4「Scaling Training Data」确实为新增：教师样本对 1M→2M、固定每对 35 teacher NFE 时生产成本 35M→约 70M；2M 的 conditional GET-Base 为 FID 5.66/IS 9.63（既有同名表 6.25/9.40；不是有独立重复或净成本配平的精确因果增益）。与 PD/CD 的教师 NFE 只作不等配置分项，外层一步不等求解器一次，也不等比省总算。会刊旧 GET 不评分重计；本次只送新增 teacher-data 成本/质量差额。 |
| N87 [HuixiangDou v1](https://arxiv.org/pdf/2401.08772v1)：候选只收评价新增 | [1 月 14 日发布工件](https://github.com/InternLM/HuixiangDou/releases/tag/v0.1.0rc1)的已固定 [`2655530` README](https://github.com/InternLM/HuixiangDou/blob/2655530/README.md)已实际说明 text2vec、好坏问题和拒绝，不是只看当前可编辑简介。论文 §3.2 T1 的两组 Precision/Recall .99/.92 与 .95/.81、§3.3 提示示例普遍抬高分数的反证未在固定 README 中发现；只以当窗论文提供的技术群拒绝判断证据拟入选，1+2+2=5。数百标注缺可复算分母/未见群泛化，不采 40K 为普适性能；原样本不访问。 |
| R493 [GKD v2](https://arxiv.org/pdf/2306.13649v2)→[v3](https://arxiv.org/pdf/2306.13649v3)：拟收实质修订 | 01-18 Replace #493，v3 01-17 03:23:23Z 提交。§3 的学生生成/教师分布、任务条件散度及 RL 分支早已有；v3 A.1/Fig A.11 **同构同尺寸但不同 checkpoint** 的 GSM8K calculator 自蒸馏报告，A.2 补学生采样相对固定样本的约 1.8×/2×/2.2× 开销（按规模比 38×/12×/3.8×）。不宣称学生不依赖已训练教师、任意任务胜教师或生产推理省钱。 |
| R568 [LQ-LoRA v1](https://arxiv.org/pdf/2311.12023v1)→[v2](https://arxiv.org/pdf/2311.12023v2)：拟收实质反证 | 低秩+量化、Fisher 和 ILP 不是新发；新增 v2 §4.2 的同一 2.75 名义 bit / rank 64 Fisher 成品零少样本评测（T4），对 70B 的有效 bit 2.85，GSM8K 53.7→45.6，ARC 67.2→65.8；评测用已建 harness，任务变化不由困惑度自动担保。Fig 4 补逐权重矩阵的 bit 分配证据，不据此说已配平推理吞吐。 |
| R608 [DiarizationLM v1](https://arxiv.org/pdf/2401.03506v1)→[v2](https://arxiv.org/pdf/2401.03506v2)：拟收仅新控制 | 01-18 Replace，固定转录、迁移说话者标签的 TPST 已在旧稿。旧版仅 deg2ref（把系统标签投到参考词序列）。v2 §3.5/T1 加 hyp2ora（把参考说话者标注投回 ASR 词序列）和两种样本交错的 mixed。Fisher/Callhome WDER，旧 deg2ref 3.94/5.33，新 hyp2ora 2.37/4.25，mixed 2.41/4.76；限同源电话双人组，不能把转录不改说成 WER 变好或身份核验。不触及说话者身份或个人转录。 |
| N250 [异步 Local-SGD v1](https://arxiv.org/abs/2401.09135v1)：2+2+3=7 | [DeepMind](https://deepmind.google/research/publications/66535/)标 01-17 且全文唯一链路为同一 arXiv；v1 01-17 11:17Z 提交，不是公开时刻。N250 官榜落窗。确版 §5/Alg.3 把参数提交与动量刷新分开；DyLU 按相对速度调本地更新步数（Eq.6），不调学习率。§6 toy 与 §7 C4 分开；§3.2 为基于实际设备统计生成的确定性模拟训练时长，非异构多机墙钟实跑。见[证据](EVIDENCE_SECOND.md#本窗新研究的窄证据)。 |
| N93 [SpecGen v1](https://arxiv.org/abs/2401.08807v1)、N203 [DPR v1](https://arxiv.org/abs/2401.09038v1)：拟各 2+2+2=6 | SpecGen 的 verifier 反馈与候选规范变体筛选，看 120 个程序、反例与 verifiable ≠ 规范完备，限定程序正确性，不发掘漏洞。DPR 训练有深度辅助，策略训练/部署只需 RGB 加 proprioception；查看真实/仿真对照、冻结视觉层与是否分离两条变量，只收普通受控桌面操作。 |
| N97 [ALDM](https://arxiv.org/abs/2401.08815v1)、N267 [Apollo](https://arxiv.org/abs/2401.09192v1)、N315 [T-Foley](https://arxiv.org/abs/2401.09294v1)、N328 [SceneVerse](https://arxiv.org/abs/2401.09340v1)：各一项拟定点标准 | ALDM 取生成训练中像素布局反馈与多步展开，而非攻击；须核判别器/展开各自收益与推理费。Apollo 取浅网训练时分配深层扩展梯度与深度插值，比较相同 token/总算不是较少步数。T-Foley 取事件轨迹块级调制对音画时间一致的增量，不外推语音模仿或身份。SceneVerse 取场景图生成语言对以及人工标注的分工，须检查数据规模/合成结构/跨数据集迁移、不把室内 grounding 结果写成动作成功。各拟 2+1+2=5，SceneVerse 2+2+2=6。 |
| 代表排除：Google ASPIRE、AlphaGeometry；Qwen VL-Max 具名发布 | [ASPIRE 博客](https://research.google/blog/introducing-aspire-for-selective-prediction-in-llms/) 01-18 的双软提示、同预测下选择分数、三组 QA/OPT 规模比较已在 [2310.11689v2](https://arxiv.org/pdf/2310.11689v2)；CoQA 51.3 是不同评分比较的一格，不能把它当所有强基线。不重计。AlphaGeometry 的 [Nature Online](https://www.nature.com/articles/s41586-023-06747-5)及[作者博客](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/)官方均标 01-17；Nature 页眉 01-18 为卷期，非作者首公开。Qwen [团队 README](https://github.com/QwenLM/Qwen-VL/blob/master/README.md)明确 01-18 开放体验 VL-Max，[博客](https://qwenlm.github.io/blog/qwen-vl/)元数据为 01-25 13:33 +08:00；现版 README 的百万像素/长宽比和 pixel-only 表为产品自评，未定同期架构、有效输入预算/配平或可复现控制，不能把后写的详情和所有比较倒填；拟保发布事实、暂不独立收机制。原 HF Space 元数据/提交均 401，不绕限。 |

以下结算其余具名差分。独立准入只核实际边界和反证，不重扫宽榜余项。

## 其余定点修订与实际覆盖

从原榜标题按 Stability/采样（denoiser、fixed point、video、audio）、模型/推理（LLM、KV、专家/量化）、训练（sharding、local SGD、depth、continual）、Agent/测量（验证器、拒绝、归因、反事实）、多模态与动作（grounded 3D、RGB/depth、policy/clone）同义扫描 New/Cross/Replace。术语仅导航；本次另读 N2、N39、N55、N60、N72、N93、N97、N141、N166、N203、N205、N208、N224、N250、N267、N269、N290、N315、N328、N346、N353 的完整题摘以判近邻。N2 [Temporal Embeddings v1](https://arxiv.org/abs/2401.08581v1)以地理活动时间序列的频域压缩作土地利用区分，不是基础模型机制；N72 只再核早稿与新版受控评价差额；N141 [Herding LLaMaS v1](https://arxiv.org/pdf/2401.08908v1) §3 是前端与运行时预测器提案，§4 只有三组 ChatGPT 文本可行性问答，未给实现/端到端负载、接纳误判、时延或回退对照，不入候选。N166 为学位论文概览，N290 为 NeurIPS 2023 挑战方案，均以末轮对读为准。

| 窗内定点 | 精确父子差分、处置和判题 |
| --- | --- |
| **R565 FIKIT 拟收**：[`v2`](https://arxiv.org/pdf/2311.10359v2)→[`v3`](https://arxiv.org/pdf/2311.10359v3) | 旧 §3 的 kernel 身份、profiling/运行分相、优先和短空隙调度及原混跑结果仍在；实际新增 v3 §4.3/4.4 Fig14–15 单服务冷/热分相对默认环境 JCT，同模型迭代，0.09%–4.93% vs 34.52%–71.78%，不是把新测量期算进稳态。只收摊销/配置变化下两类成本；不授多租户安全、确定时限或无尾延迟。 |
| **N51 FastGen 拟收新版微基准，旧方法不重计** | [2023 官方发布](https://www.deepspeed.ai/2023/11/05/deepspeed-fastgen.html)链接的[早篇正文 §3B/§4](https://github.com/deepspeedai/DeepSpeed/blob/master/blogs/deepspeed-fastgen/README.md)已有 SplitFuse、effective throughput 的双 SLO、2.3×/3.7×、至 16 replica、H100/A6000。相对该原件，[本日 v1 PDF](https://arxiv.org/pdf/2401.08671v1) §3.1 Fig1–2 单列每次 forward 的 token 数/序列组成以及吞吐饱和的经验边界；差额仅这份按 token 控预算的微基准与适用域。凹吞吐曲线不单独证明固定总 token 的最短墙钟、DL deadline 或现代基线性能，需与 TTFT/TPOT 和请求长度/历史条件分验。 |
| R614 AUTOACT 不重计机制；纠正比较读法 | [`v1`](https://arxiv.org/pdf/2401.05268v1)→[`v2`](https://arxiv.org/pdf/2401.05268v2)改摘要/引言把 comparable 限为 zero-shot GPT-3.5-Turbo，T2 新星注解释没有人工演示轨迹，基线行与 T3 ablation 数值相同；旧表本来已标 Zero-Shot Plan。13B 40.49/71.39 对 44.70/72.22 不说持平赢通用 Agent，且评测 setup 按标签挑两次中正确者，非无 oracle 单次成功率。不把文字澄清当训练改动。 |
| R641 Mixture-of-Experts 放置；R478 Shifted Time Steps；R534 Activation Patching | R641 [`v1`](https://arxiv.org/pdf/2401.08383v1)→[`v2`](https://arxiv.org/pdf/2401.08383v2)两版 §IV 分层放置及 GPT MoE benchmark、Fig9/10、2 节点 Alltoall 约 76% 与摘要–结论节省数均已在；图文挪版无本窗新增。R478 [`v4`](https://arxiv.org/pdf/2305.15583v4)→[`v5`](https://arxiv.org/pdf/2305.15583v5)新版会议页/摘要重排，既有采样迁移和附录 CIFAR/CelebA Fig19–20 未变。R534 [`v1`](https://arxiv.org/pdf/2309.16042v1)→[`v2`](https://arxiv.org/pdf/2309.16042v2)除摘要改写，附录 O 把 GN 加噪 token 的实施说明由 IO 更正为 S2；主结果无变化。不当新增对照或重计。 |
| R619 AboutMe；R623 FAVA；R586 TiMix | AboutMe [`v1`](https://arxiv.org/pdf/2401.06408v1)→[`v2`](https://arxiv.org/pdf/2401.06408v2)原方程、筛选人口/阈值和附录表未变，新增 Dataset 链接不证明工件首公开：[Hub 公开元数据](https://huggingface.co/api/datasets/allenai/aboutme)给 createdAt 01-11 02:22:22Z、lastModified 01-16 19:26:57Z，版本流与卡片访问 401，不绕限；仅在得到当窗带日期公开载荷/作者发布且有具体复现差额时重开工件，不作新论文机制。FAVA [`v1`](https://arxiv.org/pdf/2401.06855v1)→[`v2`](https://arxiv.org/pdf/2401.06855v2)把图/表/正文的 Llama2-Chat 标签由 65B 更正为 70B；未见重跑或新结果，引用按 70B。TiMix [`v1`](https://arxiv.org/pdf/2312.08846v1)有 7 位作者，[`v2`](https://arxiv.org/pdf/2312.08846v2)增列 Fei Huang 成 8 位，其余提取正文不变；不触发技术证据。 |

### 公司目录停止点（本窗重算）

- OpenAI：News RSS 1,441 个 item 解析 RFC2822 时间，00:00 BJT 左端到次日 00:00 右端零条；无延期日搬入。Anthropic：01-19 Research 32 个日期条目，最上 01-14（仅日期）、第二 12-07、末 2021-12-01，无下一页。News 01-17 快照早于本窗，不能证本日负结果。
- Google：1 月 Research Blog 7 条中 01-18 只 ASPIRE；DeepMind Publications 第 6 页从 01-20 穿到 01-17、第 7 页从 01-17 切至 01-16。没有 01-18 标签；N250 真实 arXiv 公告按榜处理，非重复族；R493 会议名不定修订日。Google Research 01-18 Publications 回放只筛选壳，保目录级缺口。FAIR 官网 Publications 第 20 页本次现取和保存原件均为 24 卡片；夹窗 01-25/01-18 两条/01-09/01-06，两个 01-18 仅光学数值工具与纳米光子反设计综述，不落主线；不扫全库。
- Qwen：01-30 实盘 Blog 五条，近期先后 01-25、01-23，另外三条 2022，无下一页。Qwen-VL 官方具名释放独立证过去 01-18；Space 元数据 401，不侧读受限。Qwen/Qwen-VL、DeepSeek LLM/MoE、ChatGLM3、PaddlePaddle/ERNIE 默认分支逐一取得 200 空数组，参数 `since=2024-01-17T16:00:00Z&until=2024-01-18T15:59:59Z&per_page=100`。只代表该分支的提交日期过滤，不代表其它 refs、首次发布或技术博客。
- DeepSeek/Kimi/智谱：以 `20240119000000` 查档，最近分别是 2024-01-13 的空壳、2026-03-30 的非同期 blog、2026-06-28 的 Research；现行官方页均无当窗目录。智谱 01-16 DevDay 的署名文章副本转发落到 01-18，不把复制正文再算独立工具事件。混元暂停，未访问。
- Seed：US/CN、type 1/2、offset 0/20/40 的公开实体响应按 `ArticleMeta.PublishDate` 实际逐页复筛。US type 1 19+18+10、总量字段 52、最早 01-18 16:00 UTC 恰在右端；US/CN type 2 在 2024-10 以后，各 2 条；CN type 1 空。最近档 2025-08-17，不用 47/52 或零行填满历史。ERNIE 最近 2025-06-30，MiniMax 英文最近 2026-06-01，均不提供本窗技术目录；MiniMax 中文、团队仓与 Agent Tech 只核现行列，较早 abab6 开放不因 01-18 转载而成新事件。小米 MiMo 注册范围由[发行人首发记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认不适用。

## 末轮近邻判定

[第二批作者证据](EVIDENCE_SECOND.md)含实际可采用差额及反证；此处结算末轮题摘选中的近邻。若非作者推翻某条覆盖或准入，只重开对应位置。

| 具名原件 | 作者处置和限制 |
| --- | --- |
| N39 [SAiD v1](https://arxiv.org/pdf/2401.08655v1)，已归并 2+1+2=5 | §4 方法与 §5 T1–2 的问题是语音和可编辑通用动画参数的时序对齐；缺少训练对齐约束时，AV confidence 5.575→1.646、FD 6.791→64.060，而 multimodality 3.817→6.951；平方误差版部分距离更优。只报时序对齐与多样性分账，不证明跨 rig 或跨语言有效，不采用身份迁移或仿冒。 |
| N60 [NODI v1](https://arxiv.org/pdf/2401.08689v1)，已归并 2+1+2=5 | §3–4/T1 在固定图像编码器下以学习噪声分数和解析 stable point 对看近/远 OOD。DeiT-B 远组 AUROC 基本同值，ResNet50 学习版反落后；不泛称所有 ViT 切片都接近。两个 encoder 家族主表的特征归一半径不同，Fig.2 固定半径的训练损失也不能独立证明差距全由维度造成；只作选型反证，不作特定阈值、误报保证或通用安全性结论。 |
| N353 [TextureDreamer v1](https://arxiv.org/pdf/2401.09416v1)，已归并 2+1+2=5 | §3.2/§4 核少视图实例纹理转到已有几何的条件分工；四类对象合计 32 组、每类三种目标网格。T3 去 ControlNet 的 CLIP .8394 反高于完整 .8296，Fig.10 显示目标形状适配并不随 CLIP 改善；T1 人评不与同一消融混读。对齐、网格和观察方向控制费用不消失。只报普通物体材质与给定几何，不推开放式三维生成或身份重建。 |
| N166 [Dynamic DNNs v1](https://arxiv.org/pdf/2401.08965v1)，排除综述稿重计 | [MobiUK 2022](https://mobiuk.org/2022/abstract/S1-P2_Xun_DynamicDNNsMeetRuntimeResourceManagement.pdf)已披露动态网络/运行资源联合决策与 GPU 工作点，[NANDA 2023](https://eprints.soton.ac.uk/481848/1/Dynamic_DNNs_Meet_Runtime_Resource_Management_for_Efficient_Heterogeneous_Computing.pdf)已分解三层及 DVFS。2024 短文是博士工作概览，列汇总能耗而未单列可对读的新控制条件；未断言旧稿有同一 89% 数值。 |
| N72 [CodeComplex v1](https://arxiv.org/pdf/2401.08719v1)，旧数据证公开，新评价定点送核 | [公开事件和旧新表对读](FINAL_HANDOFF.md#具名末轮判题)已取；各 4,900 条数据、按题划分与增广机制不是本窗首发。更正：v1 Fig.1 的 `CCmp+` 是代码增广，不是附题面输入。只让独立复核 v1 表 3–4 的新增、可比性和是否足以采用，不重计旧数据。 |
| N290 [DiffClone v1](https://arxiv.org/pdf/2401.09243v1)，排除重复结果 | [同作者 NeurIPS 2023 挑战页](https://sites.google.com/view/iitkgp-nips23toto/home)的 [PAPER 原件](https://drive.google.com/file/d/1IU99RtdbOJIrfUOouZmBirfHwBtJ_qR3/view?usp=sharing)实际取得 13 页 PDF，SHA-256 `26ef75bacc1507329721d3963c91665cfb5a54999b5933e303db9c7ac9a3f5e6`。挑战稿已含 T1–3 同样的仿真与实体反转：Pouring 仿真 92 对 68、实体 33.33 对 72.2，Scooping 实体 58.30 对 83.3；此次不作新证据。PDF 的 2023-12-09 创建元数据不是公开时间，判断来自实际挑战稿身份和同表，不杜撰具体首公开时刻。 |
