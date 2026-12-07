# 03-15 来源与发现记录

## 原始入口

- 目标日仅为北京时间 2025-03-14。实取 [CS 原榜完整原响应](https://web.archive.org/web/20250314032211id_/https://arxiv.org/list/cs/new)，2,661,685 bytes，页面标 Friday, 14 March 2025，498 New / 58 Cross / 331 Replacement。榜位按原页 `itemN`；公告日期不是 v1 提交时间。三组原条数是发现边界，不是已审数或候选量。
- 首切只看主线中的单 GPU 推理/调度、推测解码、通信受限训练和有限精度；代表排除另外取有主题但无可采用增量、与模型相关但目标为暂缓领域各一例。后续按实际相关主题扩查 New/Cross 和具名 Replacement，不逐销全榜。

## 首批准入校准

已读以下项目的原榜完整题摘，候选另核精确 v1 条目。请非作者校准原榜身份、最小变化和评分档，不预签正式证据或整日结论。

| 榜位与精确版本 | 本轮的具体选择变化 | 初判与后续证据 |
| --- | --- | --- |
| New #46 [MoE-Gen](https://arxiv.org/abs/2503.09716v1) | 单卡离线 MoE 中，按整模型/迭代切批不能保证单专家有足够 token；用 host-memory 队列累积到模块各自批量，再把传输与 GPU 执行重叠，替代按完整请求批推进。 | 3 + 2 + 2 = 7。核模块边界和主机状态成本、吞吐对照是否同样 offload、非在线 SLO；Ch56 是调度判断首选 owner，Ch21 不承接整个引擎。 |
| New #80 [Scaling Laws for DiLoCo](https://arxiv.org/abs/2503.09799v1) | 已知减少全局同步不等于已知放大后怎么调；论文固定计算预算比较 replica、训练超参、token 预算和规模，给出是否/如何改变外层同步配方的条件证据。 | 2 + 2 + 3 = 7。核 compute/数据匹配和调参边界，不把拟合、实验规模或通用网络收益并作一项；先比 Ch36，Ch7 只对读 scaling 口径。 |
| New #246 [Gumiho](https://arxiv.org/abs/2503.10135v1) | 前缀验证的靠前 token 首次失配会截断后续收益；具体新增是给早位用串行 Transformer、晚位用并行 MLP 的混合 draft，而非首次发现前缀不对称。 | 2 + 2 + 2 = 6。核 draft 时间、接受前缀和总体墙钟的匹配对照，不能把接受数当等价性或延迟；先比 Ch48。 |
| New #304 [Numerical Error Analysis of Large Language Models](https://arxiv.org/abs/2503.10251v1) | 有限精度不只影响 GEMM 累加；把 Transformer 前向误差写成可核的传播界，并以数值实验给出超参对舍入敏感度的设计线索。 | 2 + 2 + 3 = 7。核舍入模型、界的适用层和实验是否前向；不能写成混精训练发散原因或未测硬件结论。先比 Ch17，Attention 专项界再定点核 Ch14。 |
| New #27 [A Review on Proprietary Accelerators for Large Language Models](https://arxiv.org/abs/2503.09650v1) | 全题摘显示商用加速器软硬件特征归纳及未来设计建议，未给出能改变本项目设计判断的新机制、受控口径纠错或反证。 | 暂排：范围内但不入池。若能指出独立的新跨平台可比约束再定点开，不因为是综述就一律排除。 |
| New #279 [MouseGPT](https://arxiv.org/abs/2503.10212v1) | 真实的专用姿态/行为标签语料与行为解释能力；所述新物是面向动物行为研究的用途、数据与评测，题摘未建立可迁移到通用 VLM 表示或系统的具体新选择。 | 暂排：领域研究，不否定其贡献。 |

## 第二组窄主题初筛

以下保留原榜 New 和官方 v1 的初筛依据，不采用摘要倍率。该批后续逐项处置见本节末和 [十三项独立回执](INDEPENDENT_CODEX_13.md)，此表不是当前待审队列。

| 榜位与原件 | 最小增量与验收边界 | 拟分档 |
| --- | --- | --- |
| #165 [Faster Inference of LLMs using FP8 on the Intel Gaudi](https://arxiv.org/abs/2503.09975v1) | 不是泛称 FP8 更快：在 Gaudi2 上拆算子和服务两层，比较不同校准/量化选择的精度代价；核实 MFU 分母、低精度路由/算子和运行配置，区分吞吐、时延和质量。 | 2 + 2 + 2 = 6；Ch49、必要时 Ch54。 |
| #202 [Compute Optimal Scaling of Skills](https://arxiv.org/abs/2503.10061v1) | 同一训练预算的最优参数/数据比例可随评价技能改变，另作预训练 datamix 控制；把验证人口变化和训练混合比例分开。核任务层、拟合区间、采样和“约 50%”口径。 | 2 + 2 + 3 = 7；Ch7。 |
| #363 [SPPO](https://arxiv.org/abs/2503.10377v1) | 将长序列的激活 offload/两级驻留和 pipeline 分块计划联合求解；核 4M 是单例还是训练工作负载、算法代价、吞吐比较、主存和 PCIe。 | 3 + 2 + 2 = 7；按分歧比 Ch36/38，不能整篇塞两章。 |
| #454 [Autoregressive Image Generation with Randomized Parallel Decoding](https://arxiv.org/abs/2503.10568v1) | 以目标位置作 query、内容分别作 K/V，使随机顺序训练和同份已提交缓存上的位置并行成为可选设计；核同轮位置依赖、缓存写入及生成质量反侧，不当作与全串行采样等价。 | 3 + 2 + 2 = 7；Ch24。 |
| #478 [DiT-Air](https://arxiv.org/abs/2503.10618v1) | 用直接连接的文本/噪声标准 DiT 对照专用调制，并另看跨层共享；若匹配预算成立，条件架构不是越专用越优。核规模、参数、耗时及后训练影响。 | 2 + 2 + 2 = 6；Ch24。榜链是 v1；v2 提交于 03-14 18:01:10Z，未在本日已见榜项出现，不借后来稿改口径。 |
| #490 [HybridVLA](https://arxiv.org/abs/2503.10631v1) | 在同一 VLM 内联合学习离散 AR 和连续 diffusion 的动作，按任务差异融合，不只是并列两头；核融合/单头反侧、动作时钟与真实测试范围，不采物理安全。 | 2 + 2 + 2 = 6；Ch26。 |

另有五个初筛时保留的具名备选（均已完成正式审阅及独立副读，以下留原初筛依据）：

| 榜位与原件 | 初筛保留的具体增量，不据此采数 |
| --- | --- |
| #41 [LTC-Accel](https://arxiv.org/abs/2503.09675v1) | 用相邻步骤的输出转移估计跳过一次完整求值，区别网络层内复用；核误差累积与在已蒸馏模型上的边际代价。 |
| #91 [Attrieval](https://arxiv.org/abs/2503.09819v1) | 由已生成分析 token 的 attention 提出旧上下文候选、再取回正文；核多跳受控失效，注意力分数不等于模型因果依赖或证据正确。 |
| #137 [WLA](https://arxiv.org/abs/2503.09911v1) | 跨环境共享可组成的连续潜在动作，把近邻环境迁移从离散标签相同改成表示分解；核动作监督与真实/合成域，不能把潜在控制映为已识别机器人动作。 |
| #339 [CoSine](https://arxiv.org/abs/2503.10325v1) | drafter 与 verifier 跨节点异步交付并可择多 draft 候选；需区分候选选择、target 校验语义、传输费用及同资源反侧。 |
| #421 [TokenCarve](https://arxiv.org/abs/2503.10501v1) | 以注意力输出变化选择保留和合并视觉 token，不只按显著性排序；核接入层位、KV 分母、时间和任务质量分别的反侧。 |

### 第二组已落正文的作者证据

- #165 Gaudi FP8、#478 DiT-Air 已完成标准审阅；#202 Compute Optimal 与 #363 SPPO 已完成深入作者审阅并与 Ch7/38 实文比差，四项均拟仅报告，见[日报 §4](../../15/README.md#4-证据与知识整合)，均待非作者副读。#202 不把 Fig.6(a) 部分配比下的拟合偏移当所有任务通用预算差；#363 以 Table 4/Figs.10–11 的成对吞吐、OOM 与 0.91× 全卸载为凭，不套摘要 4M 到每个测试点。
- #454 ARPG 精确 v1 §3.2/App. C、Table 5–6 深入完成，#490 HybridVLA 精确 v1 §§3.2–4.3 Tables 2/4 标准完成；均与 Ch24/26 实文比差后仅报告，待独立副读。#454 不以组内无内容互读认等分布；#490 不以实机扩散单路或置信度为融合放行证据。
- #41 LTC-Accel 由备选晋为标准审阅，2+2+2=6；[精确 v1 PDF](https://arxiv.org/pdf/2503.09675v1) §§3–5 和 Table 1 同步正文。保局部输出更新外推与 DeepCache 叠用的实测表格反侧，不把§4.1 的步数倍率当墙钟或补齐伪码 `r/t`。与 Ch24 比差后仅报告，待独立副读。

### 四个具名备选的作者处置

均从原榜 New 的精确 v1 完成 6 分标准审阅并入[日报 §4](../../15/README.md#4-证据与知识整合)，只报新工作点、不新写 Books；[十三项独立回执](INDEPENDENT_CODEX_13.md#追加四项标准证据)已核此组并给出修正，已投影正文：

| 榜位 | 最小采用与独立抽检点 |
| --- | --- |
| #91 [Attrieval](https://arxiv.org/html/2503.09819v1#S4) | §4、Tables 1–2：分析 token 的注意力只提出已读片段；随机词查询也改善受测合成题，HotpotQA 小 Qwen 反退；核实原片段回流及两次条件评分的口径。 |
| #137 [WLA](https://arxiv.org/html/2503.09911v1#S3) | §§3–4、Tables 1–3：受限槽位旋转/缩放，单独有标签的控制适配；ActionACC 是读出代理、1X 录像没有真机闭环，PSNR 与动作敏感性分列。 |
| #339 [CoSine](https://arxiv.org/html/2503.10325v1#S4) | §4 Alg. 1/Fig. 5、§6.1–6.4：融合只管下一轮草稿，固定 greedy 的整套部署对照，不复用随机精确性或同资源结论；§6.4 文字与邻图指标不齐，不采该倍率。 |
| #421 [TokenCarve](https://arxiv.org/html/2503.10501v1#S3) | §3.3、§4.6 Table 4、§5：前两层完整预填才裁剪/合并，时延、KV 及准确率分列；不以奇异分量/秩声称语义保真。 |

### 原榜两项的早公开边界

- #325 [VisualPRM v1](https://arxiv.org/abs/2503.10291v1)：在现行页面和原榜外，实取[团队博文历史原件](https://web.archive.org/web/20250314023203id_/https://internvl.github.io/blog/2025-03-13-VisualPRM/) HTTP 200、55,566 bytes，归档 `2025-03-14 02:32:03Z`（北京 10:32:03，早于同日 CS 原榜快照）。当时论文链接仍为 `xxx`，但 HTML 已含逐步监督、2,866 条解答及 26,950 步人工标签分母、BoN 的 PRM/SC/ORM 对照，不只是题摘或晚挂论文的转链。该件只给公开上界；可见日期 `2025/03/13` 与同元素 machine `2024-04-30` 冲突，现行 arXiv 链不能回填早档。[模型](https://huggingface.co/api/models/OpenGVLab/VisualPRM-8B)、[训练集](https://huggingface.co/api/datasets/OpenGVLab/VisualPRM400K)及[评测集](https://huggingface.co/api/datasets/OpenGVLab/VisualProcessBench)的 `createdAt` 分别为 03-13 12:33:32、12:34:14、12:34:22Z（均北京 03-13 晚间），只是对象登记，不证当刻公共可读。前侧以 `20250313155959Z` 查询仍回上述同一后档；仓库路径历史查询 403 后停止。不盖过已核日期或作本日正面证据，交独立核首公开归属及同核；暂不列候选，不移旧归属。
- #325 继续定点：实读平台的提交历史及精确初始树，[模型](https://huggingface.co/api/models/OpenGVLab/VisualPRM-8B/tree/b78718cf6e85ed389f03b6f7d13f15908d8cf7ec)、[训练集](https://huggingface.co/api/datasets/OpenGVLab/VisualPRM400K/tree/70ab5d56c388ff33527555f3dd0667e38ae72b89)和[评测集](https://huggingface.co/api/datasets/OpenGVLab/VisualProcessBench/tree/40ef35734ce80e55337b451429ff7f3ccbbfe5f0)的窗前初始提交均只有 `.gitattributes`，不能作为提前公开技术载荷的证据。[DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.10291) 同核 `findable` 登记在 03-14 02:20:28Z（北京 10:20:28）；[首个模型载荷树](https://huggingface.co/api/models/OpenGVLab/VisualPRM-8B/tree/65812755e4c07f824c7757743364b8e351ae9700)的 03-14 06:25:44Z 提交有配置和四份权重，亦是窗内，但提交不是公开时刻。[团队当前 README](https://github.com/OpenGVLab/InternVL/blob/main/README.md?plain=1)回记 03-13，未标时区，不能反推 README 或项目正文在北京窗前实际可读。请非作者据原榜、历史正文、DOI 和空初始化树判：能否以本窗为最早可证实的技术公开日，或将网页上界与回记冲突终态隔离；更早有时区的原始官宣或历史正文才重开。未重试 403 路径。
- #325 备审证据（不入正式表，须先判日期）：[精确 v1 §4.1–4.3](https://arxiv.org/html/2503.10291v1#S4)给新增的多模态逐步评分与末步/自洽选择对照。Fig.4 的 InternVL2.5-8B、Best-of-8 中 PRM 相比 SC 和 ORM 分别 +2.4/+1.5 分；Table 3 的另一个任务是人工逐步评测，排除中立标签，汇总 F1 62.0（随机 50.0）。两者不是同一个成功率，也不证明 PRM 有最终验证权限。若独立确认入窗，拟 6 分、仅报告：Ch66「Process Reward Model 成为 Sensor 前」已有过程信号与最终验证分责；不从同家族项目页多计一次，不主张更少推理费用。
- **#325 最终处置**：[具名独立回执](INDEPENDENT_FINAL_ITEMS.md)只签本窗 arXiv 公告及项目技术正文可读上界。团队回记和模板冲突不能确定更早归属，隔离为本窗终态日期保留项。上列备审技术命题不进入候选、Books、正面证据或覆盖断言；只凭可定位北京时间日界的项目部署快照、原始团队公告或更早可确证的独立同核正文定点重开。
- #20 [SANA-Sprint](https://arxiv.org/abs/2503.09641v1)：[NVIDIA Research 卡](https://research.nvidia.com/labs/eai/publication/sana-sprint/)仅标月份，归档查询空；[MIT 卡](https://hanlab.mit.edu/projects/sana-sprint)最近档 `20250903194157`，不反推本窗。但 v1 的另一条直接项目入口已有[实际原件](https://web.archive.org/web/20250314023312id_/https://nvlabs.github.io/Sana/Sprint/) HTTP 200、45,254 bytes；归档 `2025-03-14 02:33:12Z`（北京 10:33:12），含 TrigFlow/sCM+LADD 和分步对照、论文按钮指同 arXiv 家族。以 `20250313155959Z` 问前侧仍回这一档；两条同日正面证据满足目前有据的本窗归属，不证明分钟级首发。后侧仓库 artifact、无原件的 03-12 线索均不作日期证据。稿中仅计一次，经 v1 §3–4 标准审阅，待独立副读；若有更早可验的实质技术公开只重开本实体。

## Cross 窄主题抽检

在已取 CS 原榜的 Cross 区定向找生成模型、推理、系统能耗及学习/优化的新条件，以下两项读完整题摘并回到精确 v1，不把标题词筛当覆盖结论：

- #500 [Exploiting Edited Large Language Models as General Scientific Optimizers](https://arxiv.org/html/2503.09620v1)：03-08 是提交时间；原榜 Cross #500 和[同核 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.09620) `findable/registered=2025-03-14T02:04:25Z` 支持本窗，DOI 时间不是首次可读分钟。作者完成标准审阅：Table 2 的线性方程迭代数不与 Table 10 的 TSP 每样本时延混用；外部判分、App. F 判停和 Ch80 生命周期比差均见[正文 §4](../../15/README.md#4-证据与知识整合)。仅报告，不采分子任务细节，待非作者标准副读。
- #518 [Thermodynamic Bound on Energy and Negentropy Costs of Inference in Deep Neural Networks](https://arxiv.org/html/2503.09980v1)：研究贡献是理想可逆线性算子下，对二值 ReLU 活跃态的能量下界，Eq. (4) 用时间/网络平均翻转并假定两方向数量近似。该模型未把状态翻转量映射到部署可测的路由、存储搬运或整机能耗，不能从该下界判断两种推理架构或 GPU 执行方案的实际效率顺序。范围排除，保理论贡献；排除因抽象量与项目选择未接通，不因缺实测本身。待独立抽检，不以此关闭其他 Cross。

## 具名修订定位

只读与已有设计选择直接相关的榜项，版本由当时原榜 HTML 链固定，不从今天的 abs 默认页补版本：

| Replacement | 当日版本 | 精确差额待核 |
| --- | --- | --- |
| #583 MoE-Infinity | [v3](https://arxiv.org/html/2401.14361v3) | 与 v2 比激活缓存/卸载路径、基线和 8 卡以下部署边界。 |
| #587 Subobject-level Image Tokenization | [v3](https://arxiv.org/html/2402.14327v3) | 已实读 v2→v3：新增 EPOC 完整分区、区域内容/位置编码及内外两层评价，见 [REVISIONS](REVISIONS.md#03-15-具名修订核对)。 |
| #613 ClassDiffusion | [v2](https://arxiv.org/html/2405.17532v2) | 与 v1 比是否增加保护原类组合性的对照；Seed 03-14 目录卡指无版本 ID，不能把 v3 当当窗稿。 |
| #763 DSMoE | [v2](https://arxiv.org/html/2502.12455v2) | 与 v1 比自适应专家数、真实效率和激活预算对照。 |
| #766 MEDA | [v2](https://arxiv.org/html/2502.17599v2) | 与 v1 比各层动态 KV 分配、质量与解码对照，监测是否仅发表信息。 |

## 分层筛选与整日复核交接

原榜 498 New、58 Cross、331 Replacement 是入口边界，不是审阅分母。作者主题筛选到下列停点；非相关标题、其他主题以及未具名的 Replacement 未逐条关闭，不称全学科召回。

| 分层 | 实际范围、样本与处置 |
| --- | --- |
| New 训练／推理／系统 | 以 GPU 并行、低频同步、显存驻留、推测解码及有限精度为首切；已入表的代表 #46/#80/#165/#202/#246/#304/#339/#363。代表排除 New #27 已核同主题综述题摘但无新增系统选择，不能泛排综述。 |
| New 多模态／生成／控制／上下文 | 追加按生成轨迹与视觉 token、视频动力学与动作、长上下文取证筛题摘，代表 #20/#41/#91/#137/#421/#454/#478/#490。#279 专用行为应用已独立核范围排除；#325 有实际日期冲突，终态保留而非范围排除。 |
| Cross 窄主题 | 仅定点核 #500（外部判分与权重编辑，入表）和 #518（理论模型不导出本项目能耗选型，独立排除通过）。没有把其余 Cross 作逐项队列。 |
| Replacement | 只开五个与现有机制有关的精确版本链：[修订依据](REVISIONS.md)中 #583/#587/#613 为重要修订，#763/#766 普通修订独立排除、不重计；不从当代默认页取代旧榜链接，不逐闭其他 326 条。 |
| 机构及具名外部原件 | [来源停点](INSTITUTIONS.md#整日来源停点)按实际原档／日期切片结束；Anthropic 两项同核与公开日已签，OpenAI 公司声明、Seed 2143 是可抽的机构范围排除，Google Research Publications 与其他缺档照 §2 隔离。#20 项目原件与原榜只计一次；#325 不能以索引或注册补首发。 |

[首批回执](INDEPENDENT.md)、[十三项回执](INDEPENDENT_CODEX_13.md)及[具名六项回执](INDEPENDENT_FINAL_ITEMS.md)已覆盖 22 个候选家族的必要证据及上述具名边界；已签的样本不重读。交整日复核实际入口、筛选口径、受影响排除与停止范围；发现共同误判只重开相应切片，不扩为全榜。混元用户停查、不访问、不重试；不用 Catchup，不从前日报转入候选。
