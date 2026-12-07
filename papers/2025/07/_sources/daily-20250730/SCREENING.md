# 2025-07-30 作者后批筛选

仅 07-29 BJT。公告与主题路由见 [SOURCE](SOURCE.md#arxiv-当日公告)，首 8 项见 [CALIBRATION](CALIBRATION.md)。旧尾批 24 项之外，再定点实读 3 个 New 完整题摘；共 **21 项窄准入**（[Hume 八项](ENTRY_HUME.md)、[主会话十三项](ENTRY_TAIL_20261123.md)，后者含不重复评分的 FMimic 扩展和 #769）、2 个代表排除、2 项论文披露待定日、1 项核心重复、1 项非操作隔离。下表保留初筛拟分及 owner，实际证据及最终作者取舍见日报。首六项和 SmallThinker 不在后批分母内。

| 原件／历史锚 | 作者处分 | 约束与具体边界 |
| --- | --- | --- |
| [19849](https://arxiv.org/abs/2507.19849v1)／[#191](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item191) | 拟 2+2+2=6，`TRAIN-GRPO` Ch33 | ARPO 让工具返回后的不确定性在全轨迹／局部续跑之间分配预算，另估步级优势；核局部候选的共同前缀、实际调用和有效 rollout 分母。不把高熵当过程真值，不做操作性工具例。 |
| [20030](https://arxiv.org/abs/2507.20030v1)／[#287](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item287) | 拟 2+2+2=6，`INFER-KV-CACHE` Ch45 | FAEDKV 以无限窗频域累计和逐层选频改变压缩读写，而非只在同一位置策略上换分数；所有历史参与不证任意信息可恢复或估计无偏。核相同 bytes、持续更新成本与不同位置读证。 |
| [20059](https://arxiv.org/abs/2507.20059v1)／[#303](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item303) | 拟 2+1+2=5，`AGENT-RAG` Ch76 | 混合资料库对模型大小、重排及来源路由给不同读数，可改变默认启用检索/重排的判断。查相同 reader、源规模、候选池和叠加区别；不把题摘中的代码/数据链接当已验证制品。 |
| [20150](https://arxiv.org/abs/2507.20150v1)／[#358](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item358) | 拟 2+2+2=6，`TRAIN-RLHF` Ch31 | 从奖励微扰到最优策略在非唯一最优动作处的失稳，提出熵正则以随机性换稳定的可验条件；核定理假设、有效奖励聚合及有限扰动，不外推全部真实 RL 失效。只取数学命题和防护性限制。 |
| [20174](https://arxiv.org/abs/2507.20174v1)／[#370](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item370) | 拟 2+1+2=5，`PLATFORM-EVALUATION-SYSTEM` Ch66 | 绝对位置与三维位移、旋转分项能改变空间评测验收人口；保简单项及其他项人机差距，合成不自动证明无污染、同等可见性或真实操作能力。 |
| [20278](https://arxiv.org/abs/2507.20278v1)／[#425](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item425) | 拟 2+2+2=6，`TRAIN-GRPO` Ch33 | MoL 预设反馈拟合 CE 与通用语言 KL 两个目标，再以 GRPO 将多步反馈训练为推理时无需反馈的调用合同。核文本反馈、数据预算及有无反馈的同题反侧，不把去线上反馈写成没有 teacher/verifier。 |
| [20630](https://arxiv.org/abs/2507.20630v1)／[#591](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item591) | 拟 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23 | TransPrune 将跨层隐藏表示变化（幅度／方向）作为不依赖 attention 的候选信号，再可叠加指令注意力。核单独 TTV 与相同 token 预算、细节漏回；TFLOPs 不等实际延迟。 |
| [20842](https://arxiv.org/abs/2507.20842v1)／[#676](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item676) | 拟 2+2+2=6，`MULTIMODAL-REPRESENTATION` Ch23 | METEOR 把 encoder 内、encoder 间和 LLM 读口的冗余拆开，拟核固定 encoder 人口、逐阶段反侧和完整执行预算。不是 TransPrune 的跨层信号，也不凭联合均值签任一阶段。 |
| [19526](https://arxiv.org/abs/2507.19526v1)／[#35](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item35) | 技术拟 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23；**首公开待定日，不列确定窗内** | STAG 改变图结构进 LLM 的表示接口；§3.5/§4.2–4.3 分开少样本 prompt tuning 与 zero-shot。项目早稿和早期仓的实质内容见下节；不把 arXiv 首列直接当首公开。 |
| [19845](https://arxiv.org/abs/2507.19845v1)／[#188](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item188) | 不列新工具；论文差额待日期定点 | [作者项目 News](https://github.com/OpenSQZ/MegatronApp#news)明记 07-04 工具发布、07-27 技术报告且所链同一 arXiv ID；后者是否已可公开读同版正文不能仅据项目后记日期签。v1 §3.2 实见按通信实例配对、跨 rank 事件对齐和 slow-op/collective 或 P2P 诊断，Fig. 1 为 trace 示意，不核作定位正确率或生产开销。仅在确认是窗内的新方法披露或新评价时重开。 |
| [20999](https://arxiv.org/abs/2507.20999v1)／[#750](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item750) | 拟 2+1+2=5，`TRAIN-LORA` Ch30 | LoRA-PAR 把任务数据与参数分别划分，再分阶段 SFT/RL；需拆开投票标签、参数重要度、选参/训练预算和 frozen baseline，不立快慢思考的可解释脑区。 |
| [20534](https://arxiv.org/abs/2507.20534v1)／[#549](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item549) | 已知贡献同核心，不重列 | Kimi K2 arXiv v1 的广播全参数、各推理 rank 消费子集及 H800 从三阶段退为两阶段与 07-22 早公开内容一致；未完成整稿对照，不扩为所有小节均不变。 |
| [19839](https://arxiv.org/abs/2507.19839v1)／[#184](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item184) | 拟 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23 | GNSP 以旧表示约束新梯度，再另用蒸馏与 alignment loss，三个开关不可共领收益；核 null space 样本和近似的适用边界，不从有限 MTIL 推绝对无遗忘。 |
| [20181](https://arxiv.org/abs/2507.20181v1)／[#374](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item374) | 拟 2+1+2=5，`TRAIN-DPO` Ch34 | SGPO 共享 improver 与 policy，用当前模型答案及修订造 DPO 对，和静态偏好数据不同；保 SFT 答案参考、同源偏差、重采/修订成本及独立偏好评估。 |
| [20424](https://arxiv.org/abs/2507.20424v1)／[#491](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item491) | 拟 2+2+2=6，`TRAIN-DISTRIBUTED-TRAINING` Ch36 | DPPF 不只调小 local step，加入推动各 worker 探索宽谷的正则并由共识拉回；查理论假设、通信分母、实际模型规模，不由平坦性代理发生产收益。 |
| [20622](https://arxiv.org/abs/2507.20622v1)／[#586](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item586) | 拟 2+2+2=6，`MULTIMODAL-EMBODIED-VLA` Ch26，仅审扩展差额 | 旧 VLMimic 已含人类视频、分层约束与迭代适配；FMimic 只送关键点转移、接触反馈精炼及直接相应高精度评价，不重开整个家族，详见下节。 |
| [20766](https://arxiv.org/abs/2507.20766v1)／[#650](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item650) | 拟 2+2+2=6，`TRAIN-GRPO` Ch33 | RRVF 由可渲染输出与原图的比较提供可重复交互反馈；只核良性的图表／界面质量分母、评委与工具成本和多轮归因，视觉相似不等语义/功能正确。 |
| [19635](https://arxiv.org/pdf/2507.19635v1)／[#83](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item83) | 拟 2+2+1=5，`INFER-SCHEDULING` Ch56 | HTML 缺主节、已改用完整 26 页 v1 PDF。送的是 Agent DAG 按算子跨设备 placement 的设计；§5 是无限硬件供应模型下的连续工作负载模拟，结合可用测量与 roofline，TTFT/TBT 是输入门槛，不是多设备实测已达到 SLA。 |
| [19855](https://arxiv.org/html/2507.19855v1)／[#196](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item196) | 拟 2+1+2=5，`MULTIMODAL-WORLD-MODELS` Ch25 | v1 只审冻 LLM 之外的状态预测、反事实条件及成对测量；§IV-D 实验用基于预测状态的条件答案概率，不是测得「逐候选执行物理仿真」。核模拟／真实监督身份、训练和 benchmark 分离，v2 提交日期不作同窗新事件依据。 |
| [20956](https://arxiv.org/abs/2507.20956v1)／[#728](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item728) | 拟 2+1+2=5，`MODEL-SAMPLING` Ch20 | 用基座分布给指令模型解码补多样性，与只调温度不同；核 OLMo 家族有限写作的多样性、可读性及两次模型调用成本，不泛化 DPO 必然压低质量。 |
| [20067](https://arxiv.org/abs/2507.20067v1)／[#309](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item309) | 拟 2+2+2=6，`MODEL-SAMPLING` Ch20 | PITA 从偏好学小指导策略以改推理 token 概率，不等主模型微调或另训练 reward model；仍需偏好、随机搜索和每步额外成本。与借原基座分布的 #728 不同。 |
| [19939](https://arxiv.org/html/2507.19939v1)／[#238](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item238) | 拟 2+1+2=5，`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 | 原榜/abs 截在末句，已用 v1 HTML 完整题摘和 Fig. 2 补齐；采用布局/属性到多边形与去噪 attention 约束的接口，不以作者「困难输入」泛称补因果。核提示增广、结构与外观约束的可比消融。 |
| [20704](https://arxiv.org/abs/2507.20704v1)／[#618](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item618) | 非操作隔离 | 只保视觉与文字评价通道需分别验收；不给构造过程、样例或复现。只有独立可读的良性任务／误拒／分母和防护比较才重开。 |
| [21028](https://arxiv.org/abs/2507.21028v1)／[#764](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item764) | 拟 2+1+2=5，`PLATFORM-EVALUATION-SYSTEM` Ch66 | 从文档确定评审身份和维度与任意 persona 不同；只保教学等非临床切片的独立人类一致性、总体和分项的偏差，以及角色重采/辩论成本，不取临床任务。 |
| [21040](https://arxiv.org/html/2507.21040v1)／[#769](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item769) | 新拟 2+1+2=5，`MODEL-SELF-ATTENTION` Ch14 | 完整 v1 题摘与 §3–4 有一个可对照的操作而非纯理论类比：在特定拉普拉斯推导下把 attention 邻接减恒等项；核初始化/归一假设、小语言模型与 ViT 的有限实验。别把减 I 说成偏置修正或一般 transformer 概率解释。 |

## 系统补检代表排除

用同一公告做一次窄掉的词汇交叉，覆盖 cache、kernel、量化、推理、tokenizer、加速、调度、资源与持久状态的残余 New/Cross 标题。只打开有贡献歧义的 #126、#489、#769 完整 v1 题摘，不把泛科学推断、普通 GNN/GP、专门应用或所有标题字面匹配转成证据队列。

- #126 [2507.19723v1](https://arxiv.org/abs/2507.19723v1)：逐个对照 OpenMP、CUDA shared-memory 与串行 C++ 在消费级平台的方阵；是基线选取/并行教学见证，不给大模型真实算子 shape、主路径比较或新 kernel 机制。排除。
- #489 [2507.20420v1](https://arxiv.org/abs/2507.20420v1)：有 CGRA/MAVeC 的七重卷积循环映射，不是「没有硬件机制」；证据限 VGG-16 卷积流，无本项目通用 Transformer/多模态基础模型算子载荷或可分离证据，按范围排除。

## 版本与早公开定点

- 本轮用 [arXiv 官方 Atom 元数据](https://export.arxiv.org/api/query?id_list=2507.19526,2507.19635,2507.19839,2507.19849,2507.19855,2507.19939,2507.20030,2507.20059,2507.20067,2507.20150,2507.20174,2507.20181,2507.20278,2507.20424,2507.20622,2507.20630,2507.20766,2507.20842,2507.20956,2507.20999,2507.21028,2507.21040&max_results=30)实回 22 个家族（21 个本轮拟收加 STAG），只核现有 comment/版本信号，不用现版作证据，不以 `updated` 造发布日。#19635 的 early access preprint 字样未指向带日期的另一份公开正文；#19855 的 v2 是 07-29 UTC 提交、历史三栏同家族只被列为 New，不作 v2 当窗公开。会议接收或后来修订不自动重开。
- **STAG #35**：[作者项目页](https://www.bojianyuan.com/publication/2024-ijcai/)实有同作者、同题完整摘要及结构量化／冻结码本核心，原始 `datePublished=2025-05-15T00:00:00Z`、`dateModified=2025-05-15T17:14:35+08:00`；旧 `2024-ijcai` slug 的近窗 Availability 只给 2024-12-14，未得到可证当前正文在窗前公开的历史帧。作者 [07-27 固定仓提交](https://api.github.com/repos/jybosg/STAG/commits/25de161825f1a0ec1a2b370771e4c13eb41bd3f5) 的实际 README 差分连同上下文已含同核心和测试入口，commit 时间为 07-27 08:59:11Z，不单证仓当时可见。[出版社 DOI 原字段](https://api.crossref.org/works/10.1145/3711896.3737096)印刷和线上均 08-03。将「作者页面标早且内容同核心」与「历史原件已证早公开」分开；先从 07-29 确定窗内建议移出，只以同题带正文历史证据或明确可区分的当窗实质差额重开，不搬日期。
- **METEOR #676 / RAG in the Wild #303**：METEOR [07-14 作者仓精确提交](https://api.github.com/repos/YuchenLiu98/METEOR/commits/4a8337a00d587cbf52250448d3ec668bed2022e0)只是标题加代码待发，不是三阶段剪枝正文；[CVF 正式目录](https://openaccess.thecvf.com/ICCV2025?day=2025-10-23)只证明十月会期目录。RAG [07-28 09:22:46Z 固定 README 变更](https://api.github.com/repos/ritaranx/RAG_in_the_Wild/commits/c8ddc304d377c80b19bf87dfa17a475e1de425f6)确含同题评估框架，却未披露本次提名的规模、重排和来源路由比较结论；仍只送有证据的评价新差额，早期工具不是当窗 release。

## Cross 与纠错

- [19747](https://arxiv.org/abs/2507.19747v1)／[#791](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item791) TokenBlowUp：精确 v1 有后来版本撤回旗标；回查[当前官方事件页](https://arxiv.org/abs/2507.19747)，v3 2025-10-30 明确撤回，作者说明技术议题及与 LLM 应用联系的缺陷。不新增候选、评分或 Books，不移动该日 Cross 公告身份。
- [20666](https://arxiv.org/abs/2507.20666v1)／[#830](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item830) MIMII-Agent：完整题摘只给机器声音异常生成与五类设备的相对检测难度，停在领域评估；不把工具选择包装为通用执行接口。
- [20796](https://arxiv.org/abs/2507.20796v1)／[#836](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item836) 经济博弈案例：完整题摘以两种风格化效用造 SFT 训练样本；改变受益对象本身不是新的通用对齐训练机制。只按范围/贡献关闭，不开现实敏感用途细节。
- Cross 其余匹配未展开为逐项题摘：量子领域代码、医学、金融应用偏离本窗主线；保两个已读的近边代表和一项正式撤回。未按 Cross 宽表 71 条计关闭。

## Replacement 定点

全部精确版本身份由当日 Replacement 的历史锚与对应官方 submission history 同向限定；不移原家族日期，不因训练方法名出现而重复评分。

| 当日历史锚 | 精确版本与已查 | 仍未签的命题 |
| --- | --- | --- |
| [ABQ-LLM #919](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item919) | 对读完整 [v2](https://arxiv.org/html/2408.08554v2)／[v3](https://arxiv.org/html/2408.08554v3)：T1–14 对应数值行未见改变；T4 同 shape GEMV 读数沿用，App D 的拆 bit/GEMM 与调优方向相同。 | 当前核见主要是公式排版，所查设计和评价条件无实质差额，不再送本窗新品。 |
| [GQSA #999](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item999) | [v3](https://arxiv.org/html/2412.17560v3)／[v4](https://arxiv.org/html/2412.17560v4)：v4 新 App A/T5 在单 A100-40GB 给 LLaMA-2-7B BQPO 9.3 GB/5.1 h，E2E-OQP 7.6 GB/4.2 h；App C/T7 W4A8S50% 下 7B WikiText2/C4 7.84/11.04，13B 14.09/21.26；另有新增 Qwen2.5 评价。 | 实质增补只限制备成本、受测精度。表中是分阶段记账、PPL 两模型，不把较少制备内存当端到端、同口径净省；W4A8 表没有相同设置的 kernel/服务速度，不能接上原 weight-only kernel；13B 也不能续用 7B 的结论。 |
| [NestQuant #1031](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item1031) | [v2](https://arxiv.org/html/2502.09720v2) 首传未完，后同一入口完整取得，与 [v3](https://arxiv.org/html/2502.09720v3) 对读。App E A100 GEMV、App H 消融、App J 3-bit 原 v2 已有，提取表格行未见值变；明确变化是致谢。 | 不把不完整传输末尾缺段当 v3 新增；本窗不重列，不用 ICML 接收文字作机制变化。 |
| [ProfilingDiT #1108](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item1108) | [v1](https://arxiv.org/html/2504.03140v1)／[v2](https://arxiv.org/html/2504.03140v2) 对读 Wan2.1 T2：480P/81 帧延迟表头 ms→s，497/249/247 和 2.01× 均沿用；核心 cache interval 和 warm-up 未见新机制。 | [独立回执](ENTRY_HUME.md#三条-replacement只保本次可证差额)只确认单位纠错；不把相同裸值自行换算，也不采绝对延迟或线上 SLO。不请求混元、只用 Wan2.1 隔离证据。 |
| [MoPPS #1234](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item1234) | [v2](https://arxiv.org/html/2507.04632v2)／[v3](https://arxiv.org/html/2507.04632v3) T1：1.5B DS 50.54→52.00（均为 2933k）；MoPPS 51.67→51.83（737k）与 w/ prior 51.83→51.67（797k）的**五项分数整行互换**，rollout 栏没互换。7B 两行均未变（DS 62.42、MoPPS 62.20）。另一个 32768-token 的 App D/T5 **v2 已有**，v3 只改 DS 四项分数与均值 53.17→53.85，2933k 和两条 MoPPS 行未变。 | 两表分读，不认作新跑或猜成因；每题 16 次的测试均值与训练 rollout 分母不同。Ch33 已保同质量及总费限制，不改算法主线、不改旧报告。 |

## FMimic 范围重定

[2024 VLMimic 精确 v1 §3.1–3.3](https://arxiv.org/html/2410.20927v1#S3)和 [NeurIPS 正式摘要](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8e6f3d53b2bef98fce17e699557f5f11-Abstract-Conference.html)已经公开人类视频 grounding、细动作分层约束和跨场景迭代适配。同一家族，只送 [FMimic 精确 v1 §1 自述差额及 §3](https://arxiv.org/html/2507.20622v1#S1)的 keypoint-centric 表示/转移、视觉与接触反馈精炼，以及相关新增高精度任务；不能重收「从人类视频学习细动作」或拿跨论文自述百分比直接比较。作者项目页同一核心正文但未核发布时分；[SAGE 原电子出版字段](https://journals.sagepub.com/doi/10.1177/02783649251377335)是 10 月 17 日，不能把录用或期刊日期代替窗口公告。下一步只对直接对应新模块的版本和消融独立校准，不先当成另一个家族。

阶段停止：[Hume](ENTRY_HUME.md)和[主会话](ENTRY_TAIL_20261123.md)分别放行八项和十三项，#999/#1108/#1234 的版差由 Hume 独核。21 项的实际作者证据和 Books 取舍见[本日报](../../30/README.md#4-证据与知识整合)。具名日期、撤回与版差复核不代日级分层；尚未检查标题不作已确认排除。风险项仅防护非操作，无构造、执行或复现。
