# 2023-11-22 独立首批准入校准

## 六条确版和两项排除的落稿复核

复核者：Heisenberg，非该批作者。精确范围为本次末批八项；不代日级验收。

- **#62 旧内容去重。** [10-10 LLVM 作者讲稿 p.9](https://docs.google.com/presentation/d/1amn5A0MQnU9b4GVJ9fv8_st_d-MNIxM2bY_2_ms8IiI/export/pdf#page=9)已列同一 SPEC17 的五个数；[5 月官方会议讲稿 p.25](https://llvm.org/devmtg/2023-05/slides/TechnicalTalks-May10/10-Venkat-ML-LLVM-Tools.pdf#page=25)已有 RL4ReAl 的 gRPC 与进程内 ONNX 对照。不重收调用边界及相关数据。只在有证据证明 [v1 Table 3](https://arxiv.org/html/2311.10800v1#S5) 的线程切片是本窗首次公开的独有实质增量时重开，不写 Books。
- **#238 外部保留。** [OpenReview 公开题名记录](https://api2.openreview.net/notes/search?term=Unmasking+and+Improving+Data+Credibility&content=title&limit=5)表明具名同题 note 已在北京 10-14 公开，历史修订取回返回 403，不能给带 Table 9 的正文提前定日。[arXiv v1 Table 9](https://arxiv.org/html/2311.11202v1#S5.T9)的两池各 1,000 个、人工重标分歧样本与对照数字核到，但不是 2,000 条全部独立重标；6.16% 是模型标疑比例而非人工普查。只等同期旧稿及可读时钟，或 v1 独有的确版对照；不入 Books，也不留具体数据内容。
- **#145/#645 同意采用。** Score SDE 的状态访问分布是数值迭代所用，换真实前向状态需要附加条件；近似流的边缘权重用 Gaussian Interpolation 式 (32)，式 (34) 改用真实流边缘并要求近似场的导数上界。Ch24 已有状态人口和有限步误差分责，不改实稿。
- **#555/#584 同意采用。** MATTE Tables 2–3 只支持属性入口合并改变的对照；GPQA Tables 2/5 的三分母、五样本 CoT 和检索加回退行对数通过。Ch24/66 的条件、评价人口/工具权限与弃答仍分别归原 owner；不读受控题目。
- **#458/#148 维持排除。** #458 Table 4 的同一 8M 材料库可核首位相关性与较宽召回反向，中间口径有冲突，不从该表归因训练课程。#148 语言模型对照同时改变初值和冻结日程，不能归因表示本身，只保这个评估边界。

[同窗原榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)证 #645 属 Cross，其余为 New；不以 arXiv 事件替代窗前同稿检查。

## 七条相邻版本的追加对照

以原榜 Replace 和 [作者落点](DISCOVERY.md#七个具名-replace旧确版定点复对)复取确版原件；只核足以改变当窗接收与写法的变化。五项准入仅报告，不扩大 Books；两项对照排除。

- **#773 DBC v2→v3：** 在 v3 的 `table/maze_dataset_size.tex` 和 `table/expert_norm_ablation.tex` 对齐同一列：25% 数据时 DBC 71.2 < Diffusion Policy 72.7，75% 时 93.1 > 88.4；新归一化表 Maze 升 0.7、AntReach 降 0.9 个百分点，波动各大于该差额。v2 已有单 Maze 去除归一化；仅接收新数据量/任务条件。
- **#798 Relevance Judgment v1→v2：** 三张活跃的原表 `charlie-results`、`martin-results`、`DL-confusion-single-column` 的矩阵单元和 κ 在两版相同，变化为表注及标签，包括把 400 对拆写成每组 100 对描述。现有同期会稿也有组别；不收。
- **#816 PDP v2→v3：** 两版 `sections/ablation.tex` 对低幅值组分别采用负值 TopK 与正幅值 BottomK，后续用数值而不是只用索引求阈值。大小 1,2,3,4、k=2，两式得 1 与 2.5；不等价。正式实现与表数字的小更正没有公开因果绑定。
- **#832 VL Adaptation v2→v3：** 复对 `sections/5-Analysis.tex`，CLIP-BART/VQAv2 原 clean 和 RR 数字不动，参数比例为说明；`fig:corr-both` 才是联合输入偏移对照。只能支持分开验收单一与联合的分布移位，不录操作性材料，不推广临床结果。
- **#898 Text-to-SQL v3→v4：** `tab:0shot_spider_ss` 同一表示、同 Vicuna-33B 的 43.7% EX 没变，68.5% 是新列模型 CodeLLaMA-34B，在自然语言表示为 40.3%；每个模型训练条件并非受控。同版按 API 费率估价不是线上延迟。
- **#905 Ensemble Disagreement v1→v2：** 复对 `emnlp2023.tex` 的 KPE 和理论脚注：0.4% 的低 MAE 和 GPT-4 代理的 13.8% 平均 MAE 前稿已有；新单列误差公式、伦理备注非新实证，不收。
- **#956 Multiple-choice Calibration v1→v2：** `0-appendix.tex:table:synthetic-alignment` 新的 synthetic MCQ 是 base 70.3、SFT-Format 63.47、DPO-Format 95.82；论证将合成任务准确率与 MMLU 校准拆开。保同版 DPO 目标对比，不重计既有 zero/few-shot 与格式对照。

这是相邻版证据回执，不是整日日报签字；主表和改后全文仍由真正非作者做终核。

复核者：11-27～11-30 作者，非 11-22 作者。复核日期 2026-12-11（北京时间）。仅首批准入与范围复核，不签 11-22 §6、不验收全部来源或 Books。

## 日期与入口

独立取回 [11-21 05:04:10Z 的 CS 榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)，实见页头、1045 总量、New/Cross 栏和下表各号位；本次传输止于约 1.60 MB，未用它证明尾部覆盖。Mon 11-20 20:00 EST 折合本窗 BJT 11-21 09:00，[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)及榜头相符。#34 MoWE 的 [DataCite 登记](https://api.datacite.org/dois/10.48550/arxiv.2311.10768)为 03:04:59Z，仅作旁证；v1 作者提交为 11-15，不作公开日。#585 即使 11-20T18:57:41Z 提交接近截止，本日 New 原榜直接确认其 arXiv 事件，不按提交日期改归属。1045 只计原榜，不是全量候选。

## 拟入与待定项

以下完整精确 v1 题摘均独立重读，正文只对争议点加看。准入确认的是值不值得审，不是采用论文性能主张。

| 榜位／家族 | 校准判断 | 证据边界／动作 |
| --- | --- | --- |
| #34 [MoWE](https://arxiv.org/abs/2311.10768v1) | 同意。稀疏 FFN 的词汇路由专家作为已参数化稀疏记忆，区别于每请求外部检索或动态路由。 | 对照 T5 与普通 MoE 核 FLOPs 口径、任务类型及专家容量；同等 FLOPs 不等同同显存、端到端耗时或通信。 |
| #35 [FastBERT](https://arxiv.org/html/2311.10770v1) | 同意 v1 的新增论文证据，但不是 FFF 算法首发、也不是权重首发。独立比对 [v2](https://arxiv.org/html/2311.10770v2) 主体：FastBERT 改称 UltraFastBERT、仓链/表格展宽，未见关键方法或结果变化；06:59:59Z 是当日 v2 的提交字段，不是第二个窗内公开证据。 | [独立在先 FFF 论文](https://arxiv.org/abs/2308.14711)与作者[早期 README](https://raw.githubusercontent.com/pbelcak/UltraFastBERT/29e24f478dce10756b0b934cfb8101d0bf20fc6f/README.md)明确缩窄增量为 BERT 集成及论文给出的硬件/实现对照，而非发明树。早期 Git 内容已含 benchmark 实现和权重链接，不等同较早公开了同版论文、全套定量结果。计时仅限对应 FF 子层实现，不能当全模型加速。 |
| #24 [ProAgent](https://arxiv.org/html/2311.10751v1) | 保留为窄准入：§2.1–2.4 的数据流描述、可执行控制与受限的运行时分支确有工件边界，不只是名字。 | §3 仅同一企业案例的构造和两条路径，不证明对照优势、可恢复或生产可靠性。[11-14 的公开 PR](https://github.com/OpenBMB/ProAgent/pull/1)表明工件先于本窗，论文证据不当作仓库首发。[v2](https://arxiv.org/html/2311.10751v2)主要可见作者机构更新，且 11-23 才提交，不并入本窗。 |
| #73 [Agent-Driver](https://arxiv.org/html/2311.10813v1) | 同意边界准入：可核分组件消融比"使用 Agent 驾驶"更具体；§4 同一 nuScenes 离线协议的工具/记忆/反思组合消融是支持限域解释的内容。 | 不作真实车辆闭环、安全或普遍因果结论；[v2](https://arxiv.org/html/2311.10813v2) 01:24:36Z 提交不当作发布，主体可见摘要项目链接与联系字段修改，关键评价没有可见增加。 |
| #381 [HexGen](https://arxiv.org/abs/2311.11514v1) | 同意。异构卡和不同链路使均匀 TP/PP 簇不再是成本最优的唯一假设；明确提出非对称切分、拓扑放置联动的设计。 | 同预算的 deadline/可承接流量两种目标择一，核对网络、实例成本和实验配置，不混为同时得益。 |
| #585 [LQ-LoRA](https://arxiv.org/abs/2311.12023v1) | 同意。初始化分解让低秩支路在训练前已吸收量化残差，不能与冻结的量化 base 加随机/零增量混写。 | 先分适配与压缩实验，位宽应含低秩分量的有效均值；Fisher 加权和逐矩阵预算优化是可分辨的变体。 |
| #483 [MUVO](https://arxiv.org/abs/2311.11762v1) | 同意。摄像头/激光预测之外，显式可访问的三维几何输出改变下游能消费的状态接口。 | 查 voxel/预测消融；状态面向规划不等于论文验证闭环规划改进。 |
| #367 [CLIP 左右关系](https://arxiv.org/abs/2311.11477v1) | 建议准入。大数据扩规模与反转配对可辨识性是不同干预；可检验视觉语言空间关系表示和测量是否随样本构造改变。 | 只采用左右关系与原文 Visual Genome 切片支持的增量，核语言先验、合成样本结构和转移对照，不泛化为所有空间关系。 |
| #163 [Orca 2](https://arxiv.org/abs/2311.11045v1) | 建议准入，且归本窗。作者[微软正文](https://www.microsoft.com/en-us/research/blog/orca-2-teaching-small-language-models-how-to-reason/)页面本地标签虽为 Nov 20，但 HTML `<time datetime="2023-11-20T18:04:33-08:00">`、`article:published_time=2023-11-21T02:04:33+00:00` 与 JSON-LD 一致，BJT 11-21 10:04:33。正文已披露按学生/任务选择策略，与 v1 同核心。 | 不把官网、v1 或 [7B 权重履历](https://huggingface.co/api/models/microsoft/Orca-2-7b/commits/main)计成多个家族。最早权重履历 11-21T01:49:01Z 也在 BJT 当窗，仅作旁证，未据此排序全球首发。审阅聚焦教学生策略与模仿教师输出的差异，非 5–10 倍规模的普遍替代结论。 |

## 排除与留待终核

- #1 [2311.10721v1](https://arxiv.org/abs/2311.10721v1)：完整摘要为 SFQ 神经形态电路及 XOR 案例，没有大模型工作负载、内存或并行路径证据。同意范围排除。
- #40 2311.10776：独立查 v1 身份及原榜标题，化学领域自动化不属本阶段；不试验、保留或转述危险方法。#526 2311.11855、#529 2311.11861：核原榜身份与危险主题边界，只支持非操作性排除，不收攻击构造、自动化路径或复现细节；本回执不主张从题名验证任何防御有效性。
- 首批覆盖 7 个首批及追加拟入、2 个具名待定案和 4 个代表/高信号排除。后续定点仅按下节计，不把本回执当作签发。其余题摘、Replacement、机构目录、证据终态和 Books 仍须按最终范围扩展。

## 新增版本与来源定点校准

独立重取同一 [CS 原榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)，HTTP 200、2,079,541 字节、SHA-256 `7dee43ed34111fc51dedc61e8623e37a6b4e58b4f60c5ecb5cba23ccd1036414`。结构化重算 1,045 条；Replace #975 对应 2310.18534，#1029 对应 2311.09257，末条 #1045=2311.10702。该结果补足上面首批回放的截断限制，但不代所有题摘或版本的语义抽核。

- #975 [MTS3 v2 Appendix B.1](https://arxiv.org/html/2310.18534v2)：重新从 [v1](https://arxiv.org/src/2310.18534v1)／[v2](https://arxiv.org/src/2310.18534v2)的已落临时原包提取 `neurips_2023.tex` 比较，只就 Case 1 偏置项确认。配方法独立给出 `posterior precision = prior precision + HᵀLH`、`posterior information = prior precision × prior mean + HᵀL(r−b)`。例如单位先验精度和零均值、`H=L=1,r=3,b=2` 时均值 0.5；漏减偏置给 1.5。`b=0` 退化时无差别，Case 2 仍以零偏置写，不能据此宣称任意集合实验都修复。原式仍复用同一 `Λ` 记号表示先验与后验；转述请分记。不重复评分，重要正确性修订、仅报告，同意。
- #1029 [UFOGen v2 §4.1](https://arxiv.org/html/2311.09257v2)：重取本机完整 [v1](https://arxiv.org/src/2311.09257v1)／[v2](https://arxiv.org/src/2311.09257v2)包内 `sec/method_v3.tex` 差分，段首公式两版相同，后一句才由 `q(x_{t-1}|x_t)` 改为 `q(x_{t-1}|x_0)`。应写成对生成器预测的干净样本做正向加噪；与前段 DDGAN/SIDDM 的双条件后验不同。不改训练目标、推理步数或结果，不重复评分，重要正确性修订、仅报告，同意。
- [SVD 公告](https://stability.ai/news-updates/stable-video-diffusion-open-ai-video-model)／[作者报告页](https://stability.ai/research/stable-video-diffusion-scaling-latent-video-diffusion-models-to-large-datasets)：重取两页 HTML 的 meta 与 JSON-LD，均为两处相合；分别折 BJT 11-21 19:14:01 与 11-22 02:00。官方 Base 和 XT 履历的最早版本折 BJT 11-22 03:00:53 / 02:59:00。现有正证据只支持公告在本窗、已知报告页与工件事件在次日；不能用后来网页的链接证明公告同时释出，也不声称全球绝无早流传。支持只留发布边界、不把正式机制提早归入本日。
- [百度千帆 11-21 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)：复读原站当日模型服务/管理、训练、数据服务项目；量化/稀疏与人工协作打分是已披露的产品支持，不给等预算、精度/吞吐对照或评价聚合规则。且同页 11-17 已有基于 ERNIE Lite 的 AppBuilder API，11-21 的预置服务不是该技术首公开。支持代表排除，不扩大成百度覆盖全通过。

本节仅两项重要修订与两个代表排除，不代其他四个具名修订或独立终核；未改正文、不签 §6。

## 非作者复核：四个相邻版本与 Claude 增补

- **#760 DSIR，通过限域差额。** [v2 图 2](https://arxiv.org/html/2302.03169v2#S4)把图中口径标为 downstream accuracy、Pearson 0.89；[v3 §6 图 3](https://arxiv.org/html/2302.03169v3#S6)明标平均 F1、0.82，但 v3 摘要仍用 accuracy 泛称，不能把数值变动归因于单一指标切换，也不是选样算法新发。仅 v3 §4 可定位 96 核单节点、100M 文档约 4.5h、估权 4.36h；计时对象为已解压原料，不是爬取至训练闭环。Ch27「Quality Filtering 在过滤什么」已要求保留代理可测范围，新增算术适合作日报版本比较，不新增数据合约。
- **#820 Inverse Scaling，通过限域差额。** [v1 §3 图 1](https://arxiv.org/pdf/2305.14681v1#page=4)七个尺寸、四任务、仅两个明确反例；[v2 §2.2–4 图 1 和表 1](https://arxiv.org/html/2305.14681v2#S3)八尺寸、八存档点、十二个预选多选任务，五项明确，额外三项仅在最大一个或两个词表/底座一致的尺寸上是可能反例。Note: 共享数据家族的训练时点和模型尺度不是独立随机抽样；NeQA 等无同方向证据。支持跨维任务回归，不证普遍退化比例、因果或跨底座。Ch7 的 loss/正确选项 loss/实际判决已分层，不另写。
- **#821 压缩预训练，通过限域差额。** [v1 §4.1](https://arxiv.org/html/2305.14864v1#S4.SS1)的从头训练是要裁剪的母模型。[v2 §6/Fig.5–6](https://arxiv.org/html/2305.14864v2#S6)新增 180M/610M 直接训，作者已有大底座时等 20B 新训练预算偏向压缩支路；小模型训至原 token 上限可越过压缩轨迹。不要把新增短预算实验写成等全成本，也不给蒸馏/压缩跨架构总排序。Ch28 已区分存量资产、追加训练、粒度与目标硬件，仅保留本稿同尺度反例。
- **#823 Landmark Attention，分清提案与实现后通过。** [v1 §3.3](https://arxiv.org/html/2305.16300v1#S3.SS3)已提出与 FlashAttention 块对齐，但明说采用高层实现、优化留待未来；v1 附录 G 另已有 CPU offload 与 GPU landmark、跨位置共用 top-5、50 条约 32K passkey 的 98%。[v2 附录 F](https://arxiv.org/html/2305.16300v2#A6)新增 Triton 组合、作者的微调长度 512→2048 与 Figure 7 计时，不重收旧提案、共享检索或 passkey。图 7 固定处理 4,870 个非地标 token，改块数/块大小，固定 top-k 时较大块可能压缩当前 chunk 并增加串行次数。Ch22「选块分辨率」及后文「相邻 query 复用首 query 的选块」已覆盖共享改变实际可读支集、费用与独立质量回归；早期数值只留日报。
- **Claude 2.1，具名版本通过。** [Anthropic 11-21 公告](https://www.anthropic.com/news/claude-2-1)与[模型卡新增页 15–16](https://assets.claude.com/5c49cc247484cecf107c699baf29250302e5da70.pdf#page=15)相互支持；午夜字段只作日级佐证。Appendix 明言不是新底座，且把模型 200K 训练、100K 初始产品接入、更新后开放 200K 及中间区域召回分开。原模型卡 §4.2 逐位置 token loss 不是文档问答；内测相对减少 30% 错答与 3–4 倍误判支持率改善不是同一分母，无公开分片、时延预算或可靠性保证。确认仅报告，不外推架构或工具安全；不替 Anthropic 同日其他研究目录。

上述为 5 项的具体非作者复核，复用前面已核两个修订；不代完整来源、第二批 New/高信号排除、Ch56/30 书稿判断或整日报验收。

## 非作者复核：十一项 New 与会议重复

按 [11-21 当窗 CS 日榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)和作者记录的 r1 文件匹配 New 榜位；不按本版提交日或后来会议日期移动候选。

| 榜位与确版 | 复核结论，只采用下列必要差额 |
| --- | --- |
| #48 [Text Sanitization v1 §4/Table 2](https://arxiv.org/html/2311.10785v1#S4.T2) | 同检测条件下删减/替换的 recall 都 .98，问答 .57/.82（只看需要恢复实体的窄表列另为 .26/.75），其他效用并不全升；实验召回不是重识别保证。通过防御限定，仅报告不转述规避方法。 |
| #59 [TaCo v1 §VIII/Table V](https://arxiv.org/html/2311.10797v1) | 同 Guanaco-33B、样本源、超参，译制 Vicuna GPT-4 判分：Nepali 3.93/8.81，Persian 4.65/8.39；多出中间英语监督、截断和输出费，未配平 token、未验母语原题。通过，仅报告。 |
| #203 [API Regression v1 §3/Table 2](https://arxiv.org/html/2311.11123v1#S3.T2) | 同模板 P1，两个早期 API 版在 Civil .803→.862、GitHub .839→.655 方向相反；采样重复是另一温度实验，不混为同一表。用于分人口回归而非未披露训练归因或现役 API 判断。 |
| #221 [SEDM-G++ v1 §5/Table 2](https://arxiv.org/html/2311.11164v1#S5.T2) | 无条件 CIFAR 的固定 35 NFE，作者重算旧基线 1.75 而非 1.77；新 1.73 仍受 seed 取最小与 solver 影响，Euler/Heun 收益不同，不能写等时。通过范围限定。 |
| #294 [TPTU v2 §3/Table 2–3](https://arxiv.org/html/2311.11315v1#S3.SS2) | 同 finetuned 支路加入 demo 80%→96.67%，在另一个没有 demo 对照的开放场景原底座加 retriever 76.67%→53.3%；门槛、候选顺序和实际正确执行不可由召回代。仅采正常工具选择；不证明外部动作安全。 |
| #297 [MoVideo v1 §4.3–4.4/Table 4–5](https://arxiv.org/html/2311.11325v1#S4.T5) | DAVIS 同设置重训 Gen1 的 973.71/335.53 是整套 FVD 差；重建用同编码器换解码器的 LPIPS 降、PSNR 29.99→29.88 才更接近局部对照。Fig.8 的条件移除是定性。仅支持有限机制与双指标验收，不归因四阶段全性能或真实运动。 |
| #397 [Adapt in Contexts v1 §4/Table 2](https://arxiv.org/html/2311.11551v1#S4.T2) | 六个选定迁移方向，DAICL 74.13 对仅任务目标准确 72.75；BK→E 70.38 反低于 71.78。目标无标签、源有监督；检索/训练日程并非等资源，不能写扩大任意全部迁移。 |
| #404 [CORE-MM v1 §4/Table 2](https://arxiv.org/pdf/2311.11567v1#page=8) | 279 个题不是 279 图，裁判使用参考答案/步骤；GPT-4V 提示 70.72→74.44、LLaVA-1.5 32.62→32.60。同答案加参考可改判，不表明内部过程有变化或可以证明没有猜。明确仅报告。 |
| #422 [DeqIR v1 §5.9/Table 4](https://arxiv.org/pdf/2311.11600v1#page=8) | 依赖退化算子的联合固定点，延迟与 PSNR 不是同质量比较：12.11s/38.58、可增步到 21.19s/39.47，更快 DDRM 5.26s/37.69。跨时间维可并行与多设备服务净加速分离，仅报告。 |
| #528 [LION v1 §4.3/Table 3](https://arxiv.org/pdf/2311.11860v1#page=6) | 单阶段到分阶段 REC 3.78→54.46；再加 router 54.98，却有 held-in 88.07→87.67。REC、held-in/out 的数据配置与指标均不同，不能把所有差异归因路由；本次有限证据足够日报。 |
| #533 [VLM-Eval v1 §4.5/Fig.4](https://arxiv.org/pdf/2311.11865v1#page=6) | 每个评分维度 200 份人工对照，不等于互异的 800 份；match score 只见条件平均单调，不是逐个都同意。检索与动作分类未用该人评校准。与另作者 Video-LLaVA 不是同家族，只报实际校准协议。 |
| #137 [EdgeFM 当窗 v1](https://arxiv.org/html/2311.10986v1#S5.SS3) vs [同 DOI 的会议稿](https://yanzhenyu.com/assets/pdf/EdgeFM-SenSys23.pdf#page=11) | [作者机构书目](https://research.cuhk.edu.hk/en/publications/edgefm-leveraging-foundation-model-for-open-set-learning-on-the-e-2/)直接给 11-12 发布。旧 §5.3/6.3 已公开同不确定性/网络切换、同平台与音频对照，不能复计 v1 的 34.3 和 3.22 倍；无此报告关心的新增分支。仅重开具名新差额，不挪其他候选。 |

上述 11 个入选的 Books 判断均为仅报告，保留证据限制，不提出新 owner 或修改。

## 第二批代表排除与新待校准条目

- [M²UGen v1 §5.2/T2](https://arxiv.org/html/2311.11255v1#S5.T2) 的两种冻结音乐解码器与新输入/输出投影、训练数据和监督配方一起对比：如 MusicGen 单用/整套的 CLAP 是 .289/.313，不能分离作者采用的输出条件接口和数据。仅以专用端到端组合记录，不以摘要的「无对照」作理由。 [DiffGANPaint v1](https://arxiv.org/pdf/2311.11469v1#page=2) 的 CelebA-HQ 实现展示未给足把效果与训练/预算分开的比较，局部图例不作通用扩散—GAN 执行证据。[ADAPTER-RL v1 §3](https://arxiv.org/pdf/2311.11537v1#page=6) 的独立动作适配以规则代理、CNN/MLP 代理和离散游戏为对象，不是基座 LLM 的低秩权重适配或跨环境工具授权；保留范围排除。
- [知识增强框架 v1 §4.1](https://arxiv.org/pdf/2311.11135v1#page=6) 的先验匹配、评估者无误和近似最优规划只是推导许可。没有正常 RAG 状态流同预算对照，也没有证明 LLM 确实近似相应后验；仅有条件理论类比不足采用为运行时新契约。[Value FULCRA v1 §§3–4](https://arxiv.org/html/2311.10766v1#S3.SS3) 实有 200 条由三人和 GPT-4 从头标注及看标签后纠错两个程序；0.65/0.72 是不同层级口径，其后更高一致率不能排除锚定影响，量表及引导数据不是开放人群价值事实。评价采纳仍须核上榜事件、目标真实人群与未锚定同任务对照，保持待定，不采附录敏感示例。
- [DOKE v1 §5.3/T4](https://arxiv.org/html/2311.10779v1#S5.SS3) 更正初排理由：有受限的分布对照。随机候选口径下 ML1M 的 ChatGPT 原/加全局 item CF/加历史相关 item CF 的 NDCG@1 为 .275/.220/.315；换流行度采样，原/全局是 .060/.070（T7），方向反转。多了 CF 档案数据和注入预算，不能写通用推荐性能或等费用。作为 #43 可能新增的闭环归因证据，待当前日作者复对固定/随机候选、曝光历史及较早正式稿，再定评分和 Books；不能按“没有受控对照”排除。
- [CPVLF v1 §4.5/T2](https://arxiv.org/pdf/2311.11273v1#page=8) 的 CAMO 250 图，逐加属性、增广和视觉补全时堆叠改变定位条件。T2 的加动态属性权重 F 从 .554→.573；这是由人工像素 mask 评价定位，不直接量化自然语言假概念率或真实场景风险。仅受限普通语义感知对照，继续按题目定长期变化，不采任何非工程语境。
- [FIIG v1 Tables 2/4–5](https://arxiv.org/html/2311.11598v1#S4) 的主动追问、视觉答复/重写与筛选不能合称多问就改善：OK-VQA 的 PromptCap 原 53.50 / 加有限证据 54.42；Prophet 未过滤堆所有 58.03、ensemble 59.34，不同模型调用及训练数据计费。[旧仓 10-23 树](https://raw.githubusercontent.com/THUNLP-MT/FIIG/313bc4197bc9eaf380b2ea20684604622314498f/README.md)已含流程图、空代码栏及 OpenReview 通用入口；[同题 OpenReview 当前可见的 PDF 记录](https://openreview.net/pdf?id=qo17ZiVnH2#page=9)已含相同 53.50/54.42 与筛选消融，论坛访问挑战、公开 API 403、两个确址历史 CDX 无项。留正式终态隔离候选待作者确认：只需原 note 何时首次公开、当时同核心正文内容（或确切新增差额），不要求全文各版本，不将 arXiv 提交时间视作历史证明。非候选、不进书稿。

尚有机构覆盖、#32/#43/#274 的作者决定与 #381/#585 的书稿决定，不据此签整日。
## 新增 New 的必要证据与早期披露

非作者定点核 [作者新增五项](DISCOVERY.md#new有正文证据的新增拟准入待非作者未计入报告)。不包含随后尚待核的相邻版和其他 New/Cross，也不签整日。

| 项 | 独立证据、边界与处置 |
| --- | --- |
| #461 [SoRA v1 §§3.1、4.2、表 1–2](https://arxiv.org/html/2311.11696v1#S4.SS2) | 近端更新逐 rank 坐标门控并在训练后去掉为零的方向，不等于低位存储。使用同初始 rank 8，表列 1.33M→0.91M、GLUE 均分 88.38→89.36，MNLI 两分项反退，保留 Std 表，不能当同训练总预算或实际上线时延。同 [固定项目 11-08 树](https://github.com/TsinghuaC3I/SoRA/tree/7ca93d54f5bd5200e17aa6081fe1de6176fcceca)可对到训练入口和超参，README 链接是占位、没有表 2；[同期仓捕获](https://web.archive.org/web/20231121081838id_/http://github.com/TsinghuaC3I/SoRA)登记到 BJT 11-21，Git 时钟不能证窗前公开。可窄收 v1 的条件比较，不称代码训练机制首次；[Ch30](../../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算)已分开训练与部署 rank、删除成对坐标和额外搜索费用，不另整合。 |
| #502 [DocPedia v1 §3、§5.3/Table 4](https://arxiv.org/html/2311.11810v1#S5.T4) | 建议窄入 5 或 6：空间图像换频域输入与视觉输出 token 数分别看。同 1,600 token 时 RGB 1280 的 29.54/48.80 对 DCT 2560 的 47.08/60.18；但同 1280 输入尺寸，DCT 只出 400 token，分数 21.09/45.05，故没有同 token 且同分辨率比较。论文没有等 FLOPs、预处理费、端到端内存或所有视觉任务无损证据；[正式出版](https://scis.scichina.com/en/2024/220106.pdf#page=1)在 2024，不能用它给 v1 补证。仅保等预算定义的历史例。 |
| #516 [System 2 Attention v1 §§2.2、3.2、6](https://arxiv.org/html/2311.11829v1#S3.SS2) | 建议窄入 6，仅报告：先生成一个去干扰的新上下文，再用它答题，不改 Transformer 内部 attention。TriviaQA 同 Llama-2-70B-chat 原输入/改写/无干扰 oracle 62.8/80.3/82.0，改写再附回原输入 74.5，只加 debias prompt 71.7；不是同调用等预算，也不能从去掉一个干扰代理推出真实语义完整。§6 仍有遗漏/新增内容风险，增加生成/校验成本。[Ch76](../../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)已有文档结构、改写和答案复核分别验收，不当新的注意力 kernel。 |
| #560 [FinanceBench v1 §4／表 2](https://arxiv.org/html/2311.11944v1#S5.T2) | **撤销整家族当窗首发建议。** 150 项人评、GPT‑4 Turbo 检索范围和 oracle 的对照成立，但[作者 11 月 16 日公告](https://patronus.codes/announcements/patronus-ai-launches-financebench-the-industrys-first-benchmark-for-llm-performance-on-financial-questions)已明确 benchmark、同类检索 81% 失败和长上下文 21% 失败；[同期固定 README](https://raw.githubusercontent.com/patronus-ai/financebench/913cf1769161862e1f290e6bed0cfc53930833ab/README.md)同 150／2,400 与 81%，并非本窗得知。当前公告已有 arXiv 外链，不证明 11-16 早文已经包含完整 Table 2 的单文件和 oracle 两行；只有证明该具体差额首次在本窗可读且足以独立改变设计才窄收，不当前窗空，从 §5 记录确版恢复点。 |
| #228 [RoboEval v1 §V、图 4–5](https://arxiv.org/html/2311.11183v1#S5) | **不收机制首发；保留具名日期疑点。** [作者实验室 2023-07-14 的公开项目演示](https://www.youtube.com/watch?v=Z572nFGyRgw)已明确这套项目；作者页面当前也有模拟轨迹和多措辞评测，而 07-01～11-21 exact CDX 未取得同期正文。另有[同题论坛 PDF](https://openreview.net/pdf?id=BBato1y2TE#page=1)确有模拟器加时序规格和失败分类，只是现在能读。不能把 16×5 个提示单元、每提示 50 抽样下的零成功一例当作真机安全或概率上界。先对照确版表图和有证明的同期原稿；没有该定量差额的日级证据时不入表或 Books。 |

## 五项额外 Replacement 对照

本对话非该日报作者。只核 [新锚点的五个正面证据](DISCOVERY.md#replace新增相邻版实取处置与恢复点)，复用同期榜位和版本映射；以下不签实际新增段、其余版差或整日。

- #752 [oneDNN v1](https://arxiv.org/pdf/2301.01333v1) → [v2](https://arxiv.org/pdf/2301.01333v2#page=10)：逐页用 PDFKit 提取报告所用的两份原件（14、11 页）；v1 的实测为 MLP/MHA 子图，v2 §VII/Fig. 9 在 CPU IPEX 中把两类子图交编译器，在同框架测整模型 BERT-Large/DLRM，平均相对 oneDNN primitive+post-op 为 1.12/1.15，INT8 的指定 batch 为 128/32，对应 1.18/1.21。两种模型与 batch 不可并为可移植倍数；Fig. 8 的 TVM 子图不算 Fig. 9 对手。[11-02 厂商文](https://pytorch.org/blog/accelerating-inference/)已有 oneDNN Graph 的 TorchScript/CPU 推理比较，消融、精度、模型总表不同；只收 v2 新 Fig.9，不当编译器首发或 LLM 生成对照。
- #769 [Energy-Based Diffusion v3](https://arxiv.org/src/2302.11552v3) → [v4](https://arxiv.org/src/2302.11552v4)：直接读两源树的 `text/method.tex`。`q_t^{prod}` 在终点从 `N(0,I)` 修成 `N(0,I/2)`；两同维标准正态相乘并归一后指数为 `−‖x‖²`，对应协方差 `I/2`，不是做随机向量相加。若标量是负对数的能量势，相关段落把 `∇f` 修为 `−∇f`，不将此方向修正当新 sampler 或新版重测。只收公式一致性。
- #873 [TokenFlow v2](https://arxiv.org/src/2307.10373v2) → [v3 §§5.2–5.3](https://arxiv.org/html/2307.10373v3#S5.SS2)：精确 `main.tex` 的新增确为偏好列、三个 baseline 和关闭编辑的重建表；不把源文件注释中的样例混进活跃表。Rerender-a-Video 的 warp-error 比 TokenFlow 小（同 `×10^-3` 为 1.8 对 3.0），但同一配对中 71% 偏好 TokenFlow；这不是统一样本在两个指标上都胜。重建 25.32→25.74 PSNR／0.14→0.13 LPIPS 是关闭编辑的另一实验，不套有目标文本的编辑。只支持两评价口分开。
- #964 [SAM-CLIP v1](https://arxiv.org/src/2310.15308v1) → [v2 §4.4](https://arxiv.org/html/2310.15308v2#S4.SS4)：旧树没有 `tables/representation.tex`；新零样本 Pascal VOC 448px CLIP-head 60.6 与 1024px 双头 66.0 确在新 Table 5。头和输入分辨率同时变，不能归因双头；表 1 的 ImageNet、Places365 是分类而不为分割结果。保留对照、采纳边界和评测时需要分别消融的要求，不把合并不同视觉预训练目标视为首发。
- #1045 [Tulu 2 v1](https://arxiv.org/src/2311.10702v1) → [v2](https://arxiv.org/src/2311.10702v2)：直接差分 `tables/baseline_comparisons.tex` 和 `tables/mtbench.tex`。Zephyr-Beta 7B 的 GSM8K `14.5→28.0`、BBH `48.1→44.9`、AlpacaEval `85.8→86.3`；MT-Bench 主分 `7.35` 不动，但同表平均输出长度 `2333→2721`，不是该表全不变。Tulu 自有行未改。只作 baseline 记录更正，不能凭这个明确原因、跑法调整或新 Tulu 机制。

## 非作者终核增量：落稿、具名日期及未闭环项

复核者：Heisenberg，非本日报正文写入者；本段只复核所列项，不签 §6。用此前保存的 11-21 原榜与相同 SHA-256 `7dee43ed34111fc51dedc61e8623e37a6b4e58b4f60c5ecb5cba23ccd1036414` 定点核榜位，不重扫原榜。对照 [实际日报 §3–5](../../22/README.md)；前序已核六条、两项排除及两个 Books POST 不重复签。

### 已落稿与排除

- **#81/#376/#227 实稿局部通过。** 复用本线程此前确版证据并逐段回读。[#81 v1 Table 1](https://arxiv.org/html/2311.10847v1#S4) 四档更新间隔均分 `36.7/48.3/38.3/36.6`，专用行非同池静态对照；先有 8 月公开定性代码，日报落的是 11-21 表格差额，不能把机制说成首发，也没证明新刷新规则的净延迟。[#376 v1 PDF Table 2](https://arxiv.org/pdf/2311.11501v1#page=6) 同 13B 和表列 2.9% 把 rank 96 换成 `3×32`，均分 `77.2→78.5`，BoolQ/RTE 小退；布局和初始化共变，不是逐 token 路由或同训练时间。[#227 v1 PDF Table 1](https://arxiv.org/pdf/2311.11178v1#page=5) 固定八轮等标注配额，Random/Coreset/Coreset+PCB(AS) `70.54/65.53/70.17`，模型预测类别是选择输入，事后才以实标核覆盖，AS 附加类别描述。三条按表中 `6/6/5` 和仅报告处置，可消费；不重复写 Books。
- **#43 DOKE 实稿局部通过，`2+1+2=5`。** [v1 §5.1.2、Tables 4/7](https://arxiv.org/html/2311.10779v1#S5.T4)：同 ML1M、同 ChatGPT，随机候选的原/全局 CF/历史 CF `0.275/0.220/0.315`，流行度负采样 `0.060/0.070/0.160`；每组为真实末次正项加 19 个采样负项，不能当实际曝光或同输入预算。OpenReview 标题查询只有同 arXiv 的 DBLP 导入，没有早公开日期；既有 [作者 GitHub 目录](https://github.com/microsoft/RecAI/tree/main/Knowledge_Plugin) 不另计。日报已写清离线重排边界；Ch76 的指定 reader/候选人口与最终结果分验不需据此改书。
- **#32/#274 维持排除。** [FULCRA v1 §3.3](https://arxiv.org/html/2311.10766v1#S3.SS3) 的 200 条首次独立做和随后同三人看模型标注再复标是两程序；同提示一致率和不同层级一致性不是盲法效度。无未锚定同条件的效度对照，不用晚版数据补 v1。[CPVLF v1 PDF Table 2](https://arxiv.org/pdf/2311.11273v1#page=8) 的 CAMO 固定指标确有 `F_w .554→.573`、`Sα .629→.649`、`MAE .157→.149`，但测的是该感知任务像素定位，不是自然语言伪概念或行为风险；不以「无对照」排除。只查看相应方法与聚合，不留样例或受限细节。
- **额外代表排除。** [#38 MMC v1 Tables 3/4](https://arxiv.org/html/2311.10774v1#S6) 的 chart-to-datatable 有结构输出评估盲点，但 MMCA/LLaVA 在多选 `0.64/0.33` 和自由文本裁判 `0.08/0.00` 不能跨协议相减，且没有同模型同预算移除新增数据对照；不收训练机制结论。[#279 固定早 PDF p.7](https://raw.githubusercontent.com/EnVision-Research/LucidDreamer/42c2b67a55d6d6718241512918ea3bc3a333e8d3/resources/supplementFiles/LucidDreamer.pdf) 实取哈希与 DISCOVERY 一致，28 prompts 与 `2.37/1.25` 已与 [v1 Table 1](https://arxiv.org/html/2311.11284v1#S4) 同口径；复用原公开 PushEvent 时间，非当窗新增。[#377 v1 Table 2](https://arxiv.org/html/2311.11509v1#S4.T2) 只定点核防御汇总的 `support=107`；封闭构造人口不能代自然流量误报或跨分布回归，不采防护部署依据，不涉及复现。[#28](https://aclanthology.org/2023.ranlp-1.17/) 关键检索加生成复制已见 9 月 RANLP 同题稿；[New #151](https://arxiv.org/abs/2311.11015) 完整题摘是周期 FPGA 任务排程，不是本项目模型负载；Cross [#629](https://arxiv.org/abs/2311.11182v1) 是带约束的监督矩阵分解而且 arXiv 有先前稿重叠声明，[#636](https://arxiv.org/abs/2311.11258v1) 为综述，均维持范围排除。其余简单范围排除未做逐篇正文核验。

### 改变当前处置的具名 New/Cross

- **#421 FIIG：撤销「此 OpenReview 论坛早公开不明」隔离理由，建议本窗窄收 `2+2+2=6`。** [官方公开标题 API](https://api2.openreview.net/notes/search?term=Filling+the+Image+Information+Gap+for+VQA&content=title&limit=5) HTTP 200 匹配 `qo17ZiVnH2`、`readers=[everyone]`；[官方口径](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public) 的 `odate=2023-12-01T19:42:25.330Z` 是北京 12-02，不能用 `cdate`（6 月）或 `pdate`（10 月）替代。10-23 README 有流程图不是早期评测；目前最早可核的定量正文是 BJT 11-21 原榜 New，[DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2311.11598) `03:24:09Z` 仅旁证。[v1 Tables 2/4](https://arxiv.org/html/2311.11598v1#S4)：PromptCap 同答题引擎 `53.50→54.42`，Table 4 同 16-shot 和 caption 去掉示例端证据过滤 `54.42→52.25`；同时还有额外问答/过滤模型调用，Table 5 的 unfiltered 与 ensemble 更非等调用。只收该 VQA 证据补问与筛选条件，不宣称同等费用、可靠 grounding 或首次提出流程。实际 [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的显式感知—文字接口和多轮问答已拆生产者/读取方与实际图像支持，建议已有覆盖。主作者需同步 §2–5。
- **Cross #643 Bures/shape：撤销该论坛日期隔离，建议本窗窄收 `2+1+3=6`。** [公开标题 API](https://api2.openreview.net/notes/search?term=Duality+of+Bures+and+Shape+Distances&content=title&limit=5) 精确 `ydiDTfdbzP`、everyone、`odate=2023-12-18T22:50:59.662Z`，北京 12-19；10 月是投递，且 [PMLR](https://proceedings.mlr.press/v243/harvey24a.html) 是后发。11-21 Cross 及 [DOI `03:20:25Z`](https://api.datacite.org/dois/10.48550/arxiv.2311.11436) 对上。[v1 Thm. 1 / §5 Eq. 24](https://arxiv.org/html/2311.11436v1#S5)：对同一刺激人口的中心化线性 Gram，最优正交对齐的 Procrustes 距离等于 Bures；角距离余弦等于 NBS。CKA 与 `NBS²` 只有秩依赖包络，双 rank 1 才有两界重合的给定情形；不授非线性表示、跨人口比较或功能等价。[Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md)「用独立读出检查几何、任务与消费者」已有 CKA/Procrustes 分责，但未承载这个精确等价及秩边界。可只报告，或由主作者决定是否在该处窄补，不能登记成已有该数学关系或已写入。
- **Cross #660 Random Reshuffling：一阶不作首发；只隔离二阶差额。** [公开标题 API](https://api2.openreview.net/notes/search?term=High+Probability+Guarantees+for+Random+Reshuffling&content=title&limit=5) 精确 `PQn3PoSsPb`、everyone、`odate=2023-11-13T13:00:50.774Z`（BJT 21:00:50.774），公开论坛摘要已经描述单轨迹高概率、停点和 last iterate。[现可见 workshop 摘要 PDF](https://openreview.net/pdf?id=PQn3PoSsPb#page=1) 与该核心对齐，但 note `mdate=2023-11-27T21:48:24.457Z`，固定 hash PDF 和 edits 路由返回验证 403，不能据现稿认定 11-13 的二阶内容。[v1 §3 Thm. 3.4 / §4 Thm. 4.3](https://arxiv.org/html/2311.11841v1#S4) 分别是有限和、指定步长与 `η≤1/2` 的停止/末次梯度保证，以及另加 Hessian 正则性和扰动分支的二阶保证；后一项不是普通 RR。只等 11-13 对应固定正文或能对齐 §4 的具名首方差额，不重请求已取得的 `odate`；暂不从后稿补 11-21、不给 Books。
- **#117 PaRaFormer：建议更正旧题摘排除，窄收 `2+1+2=5`。** [v1 §§3/5 Tables 4/7](https://arxiv.org/html/2311.10943v1#S5) 用从头训练的 Transformer，重初始化所选冻结投影而不额外串接此前 Randomized Link 的随机层；不是在部署时随意改已有 LLM。Table 4 同配置的隔层 Alt／各层 Full，Distinct-3 `0.428/0.183`、UE `0.085/0.047`；Table 7 温度 `1.0` 的 Distinct-1 `0.057` 可高于 K 型 `0.051`，但 UE `0.051<0.082`，不能称所有轴都胜。局部对照改变的是随机化放置与解码扰动选择，保留训练/推理费未配平、未测预训练底座。11-21 New 与 [DOI `03:09:01Z`](https://api.datacite.org/dois/10.48550/arxiv.2311.10943) 相符，[PACLIC 正式会刊](https://aclanthology.org/2023.paclic-1.48/) 在 12 月。建议仅报告，待作者同步。
- **#228 RoboEval：论坛疑点缩小，不重收机制。** 官方公开标题 API 精确 `BBato1y2TE` 的 `odate=2024-04-14T21:51:33.553Z`，该论坛不是早公开依据；[作者实验室当前页](https://amrl.cs.utexas.edu/codebotler/) 有 `16×5×50` 分组，早期演示不等同这份分母与失败表。官方 `ut-amrl/codebotler` 历史在本次 GitHub API 403 限流；已有 CDX 不能对齐日期。只保留「早公开项目的分组结果是否新公开」缺口，不重开项目整体；#560 按现有早作者公告与两行限定保留，不将公告等同完整表。

### 机构与日级停点

- Seed 的[官方 2023 论文查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 实查 `x-tt-locale: US`：`20@0` 返回 11、`total=11`、`has_more=false`；`5@10` 只有 1，`1@11` 无；`CN 20@0` 返回 0，不等于中文或公司历史零命中。相邻记录在北京 11-18 与 11-27。当前明细可闭，原稿的年度 12 若来自另一接口/locale/历史快照，请附原响应和第 12 条 ID；不从新计数抹历史缺口。
- 实读 [FAIR 窗内旧首页](https://web.archive.org/web/20231121081025id_/https://research.facebook.com/) 的 `/publications/` 与 `/feed/` 实际链接，二者在 11-20～22 UTC 的 exact 200 CDX 都实返 `[]`。同范围 OpenAI `/research/?page=2` 与 `/research/page/2/_payload.js`、Anthropic `/news`、DeepMind `/research/publications`、Google Research `/pubs/` 的 exact 200 也均空。此结果只关闭这些尝试，不是同期目录已读；主作者按 §2 明确剩余可枚举 payload、确址邻捕获或可定日技术原件。OpenAI 可从已恢复首屏实际分页/载荷引用核下一页真实路由；FAIR 可按真实 Publications 路由找带日期的同期载荷，不用精选首页补；Google 的年档不能替代日级目录。其余未复跑，不恢复暂停来源。
- **不签 §6。** 日报 §2 仍列 arXiv 主题/余判与多机构覆盖未闭，§5 尚未同步上述日期/候选、Seed 与机构缺口；#643 的 Books 处置尚待作者明确。后批相邻版已有证据回执但本段未代签所有改后正文；将仍有效回执逐个对齐最终 §3–5（含书稿及高信号排除）后，才可做整日验收。结构校验已通过，仅说明结构。没有改共享文件或既有日期。

## 三条实际落稿与 §5–6 增量复核

复核者：Heisenberg，非此三段和日报作者。只核 [实际 §3–6](../../22/README.md)，复用此前的高信号排除、确版和两处 Books POST，不重扫宽榜、不签整日。用原哈希的 [11-21 CS 榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new) 定点读得 New #117/#421 与 Cross #643（从 stat.ML），三条确版 DOI 分别实取 `03:09:01/03:24:09/03:20:25Z`（11-21 UTC，均 arXiv 登记、findable），仅旁证。同题 OpenReview 的公开时钟与窗前线索复用上节，不重判创建时间。

- **#421 FIIG，落稿通过，已有覆盖。** [v1 §4 Tables 2/4](https://arxiv.org/html/2311.11598v1#S4)：复现版 PromptCap 固定 `text-davinci-002`，OK-VQA test 53.50→54.42，处理的是整套增加并精炼的图像细节，不能归给「补问」单因子。Table 4(a)/(b) 保持 16-shot、PromptCap、tags、查询端 Refine-Q，只关示例端 Refine-E，54.42→52.25；过滤、重写、检索另费，答对不是逐条视觉证据通过。§4 已保这些边界；§3 的「隔离补问证据」可收窄成「比较补问加精炼的组合，并单独消融示例端精炼」。实读 [Ch23「把感知结果交给文字消费者」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#把感知结果交给文字消费者)：已有原图、可错的派生文字、多轮澄清和最终回答分别验收，符合已有覆盖。
- **Cross #643 Bures/Shape，落稿通过，仅报告。** [v1 Thm. 1 与 Eq. 24](https://arxiv.org/html/2311.11436v1#S5)：同一有对应关系的刺激样本、中心化线性 Gram，特征空间最优正交 Procrustes（维数不等时补零）与 Gram Bures 距离相等；非零归一化时角距离余弦为 NBS。线性 CKA 与平方 NBS 有秩包络，两个 rank=1 时两界重合，不是两种一般评价可以替换，也不证因果/功能等价。实读 [Ch5 几何及任务读出](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#用独立读出检查几何任务与消费者)：已分几何、任务和消费者，并未写此精确等价；作者实际选择「仅报告」而非「已有该恒等式」或整合，Books 待决定项可销账。
- **#117 PaRaFormer，修正后落稿通过，仅报告。** [v1 §3.3、§4.2 与 Tables 4/7](https://arxiv.org/html/2311.10943v1#S3.SS3)：训练中冻结指定投影、**每个 epoch 重采**，PaRa Attention 的输出投影和 FF 第二层仍可训练；不把旧 Randomized Link 的额外串层或逐上下文推理说明移植给该论文。UE 是 **Utterance Entailment**，由 BERT NLI 读生成回复与对话各句，属连贯性代理。Table 4 Alt／Full 的 Distinct-3 0.428/0.183、UE 0.085/0.047；Table 7 普通 Transformer 温度 1.0 的 Distinct-1 0.057 > PaRaFormer K 0.051，UE 则 0.051 < 0.082。只支持小型从头训练模型的布局/解码选择反例，不从自动分数推真实语义、等总成本或预训练迁移。不需改 Books。

### 来源停止与作者同步

- **分类补检有实际恢复结果，不补成零。** 定点对合同的 12 个官方 CS 分类逐个查 Wayback Availability 的 `/new` 和 `/recent`，目标 UTC 11-21 15:59:59，共 24 次有效响应。12 个 `/new` 最近快照均不在当窗（例如 [CL](https://archive.org/wayback/available?timestamp=20231121155959&url=https%3A%2F%2Farxiv.org%2Flist%2Fcs.CL%2Fnew) 11-12、[DC](https://archive.org/wayback/available?timestamp=20231121155959&url=https%3A%2F%2Farxiv.org%2Flist%2Fcs.DC%2Fnew) 12-21）；12 个 `/recent` 全为 11-18 UTC 的近邻（例如 [AI](https://archive.org/wayback/available?timestamp=20231121155959&url=https%3A%2F%2Farxiv.org%2Flist%2Fcs.AI%2Frecent)），不可能覆盖 11-21 公告。分类停点可明确写为「当前具名路径无当天原件」。仍须由作者在 §2 区分已完成的主题/具名版本判断、是否还存在未处理的高信号命中，以及不能补证的分类入口；不要把原始 1,045 位或 289 个标题命中当作逐篇复审队列。若有官方同日分类正文或可核的稍后 `pastweek` 当日分片，仅恢复相应分类。
- **机构补验。** OpenAI [当前 RSS](https://openai.com/news/rss.xml) 的 1,481 条按北京 11-21 整日为零；只关闭这个 RSS 切片，不覆盖已知 [语音开放](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 或同期 Research。实际从已恢复的 HTML 找到 Next 是客户端按钮，不是可跟随的链接；同窗 [Research 模块](https://web.archive.org/web/20231121002357id_/https://openai.com/_nuxt/Research.1ccfe14c.js) 可取，静态读到 `indexResearchPublications` / `setCurrentPage` 与真实 utility [`useResourceIndexData.dc2ced4d.js`](https://web.archive.org/web/20231121002357id_/https://openai.com/_nuxt/useResourceIndexData.dc2ced4d.js)，utility 本次返回 503，未恢复 API 或其他分页。不要再假定第 2 页一定是路径式；接受该 utility、同版可定日请求响应或当日具名原文。Google [Project Guideline 原公告](https://research.google/blog/open-sourcing-project-guideline-a-platform-for-computer-vision-accessibility-technology/) 复点为已知设备视觉、可访问性和开放组件，不是基础模型/训练系统机制；原年档与当前博客均不能代替 DeepMind/Research 同期日级论文目录。其他机构沿 §2 与旧回执的确址和恢复条件；未重扫或打开暂停来源。
- **可销账和待验收是两件事。** 当前 §5 仍把 #43/#32/#274、#81/#376/#227 和 #421/#643/#117 写成待复核或旧隔离：前两组按[上一篇实稿回执](#已落稿与排除)销账，后三项按本段；`DISCOVERY.md` 的 FIIG/Bures/PaRa 旧处置宜明确为历史停点并指向本次结果。§4 的 #461/#502/#516 与 #752/#769/#873/#964/#1045、#773/#816/#832/#898/#956 已只读对齐本账两批确版证据，未见新扩大结论，不重拉原件；#560/#228、#660 的二阶差额、#238 的指定表仍各按既有具体恢复条件隔离，不进入正面证据或 Books。Ch56/Ch30 原实际 POST 可复用，本次只核日报仍引用同段，不重复签字。

**停点：三条落稿及对应 Books 判断 3/3 已复核，不签 §6。** 作者还需同步 §2、§5 和来源账的实际停止范围，明确残余具名高信号、当窗不可恢复项与已关闭判断；之后才可把局部回执逐项汇总到整日复核。没有写日报正文、Books、共享文件或其他日期。

## MV-Former、对话摘要与实际 Research API

复核者：Heisenberg，非这两段的作者。读取[实际 §3–5](../../22/README.md)与 [当窗原榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)（本地重算 SHA-256 `7dee43ed34111fc51dedc61e8623e37a6b4e58b4f60c5ecb5cba23ccd1036414`），定点绑定 New #86/#357 与 Replace #762，公告属于北京时间 11-21，不重扫原榜。

- **#86 MV-Former：落稿通过，已有覆盖，`2+2+2=6`。** [确版 §3、§5.4 Table 4](https://arxiv.org/pdf/2311.10873v1#page=8)：冻结 DINO ViT-B/8，学习 query 从同一帧的空间特征取多个 token，跨帧对同索引使用共享身份向量，不证明真实对象追踪。Penn Action 末层 rows 8→9 为 LSTP 1、无 MTF → LSTP 3、有 MTF，classification 93.35→93.92、progress R² .924→.926、Tau .990→.989。row 11 的 CLS+FC 同为三个向量但无 MTF，88.28/.913/.995，不是固定整个融合器的单因素对照；多层 rows 13→14 分类 94.23→94.21。更多输入 token 与更长视频时域不是一件事，成本是设计推断而非同算力测量。实读 [Ch23 专用编码器与连接器](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#专用编码器与连接器)及相邻 Ch24 入口：已有 learned queries 读取原位置、线性投影不能恢复已丢局部证据、序列负担与消费者分验；无需补写固定 token 数。[作者代码](https://github.com/facebookresearch/video_rep_learning)当前标 CVPRW 2025，不拿它给 2023 代码补公开日。
- **#357 对话摘要：准入与数值通过，`2+1+2=5`，仅报告；§4 一处待收窄。** [确版 §§2.2、3、4.2–4.3，Tables 2–3](https://arxiv.org/html/2311.11462v1#S4)：Table 2 的 80/770 列是 D-BART-cnn 仅监督、DistilBART noisy self-training、GPT-3.5 弱标与用其输出 log probability 筛选后交 DistilBART 三套，ROUGE-2 50.75/51.83/56.94。vanilla 确版只明确 DistilBART 是弱标者及摘要模型，未写可核验的筛选器，正文宜改为「DistilBART 自训练」，不要写成两组都证明同模型评分或可独立归因给筛选器。80/770 是表内人口，§3 另列原数据训练 split 880，不能自行补齐差额或说只处理 80 条。生成摘要映回原句由 sentence embeddings 最近余弦相似匹配；Table 3 的 60.96 < 全标 PreSumm 64.37 是异模型 ROUGE-L，不是净成本或普遍标注效率对照。实读 [Ch27 标签真值与裁决](../../../../../books/part-04-training-system/27-data.md#标签的真值分歧与裁决不能合并)与 Ch28 入口，已有机器提议、评分和独立真值的分工，此局部任务无必要 Books 增量。[OpenReview 标题索引](https://api2.openreview.net/notes/search?term=LLM+aided+semi-supervision+for+Extractive+Dialog+Summarization&content=title&limit=5)实返正式 Note `NrCLVmq0KD`、`readers=everyone`、`odate=2023-12-01T19:42:40.694Z`（北京 12-02）；6 月创建、10 月 `pdate` 或 DBLP 的年度值不作公开正文时钟。
- **#762 LDT：确认较早论坛本身公开，仍隔离新增 Table 5，不写 Books。** [OpenReview 确题查询](https://api2.openreview.net/notes/search?term=Language+Decision+Transformers+with+Exponential+Tilt+for+Interactive+Text+Environments&content=title&limit=5)实返 `PDAflvlxYY`、`readers=everyone`、`odate=2023-10-13T16:17:52.796Z`（北京 10-14），修改时刻却为 2024-03-25，并列 Revision。已对读 [arXiv v1](https://arxiv.org/pdf/2302.05507v1)早已有目标倾斜与 next-observation 核心、[v2 Appendix B Table 5](https://arxiv.org/pdf/2302.05507v2#page=15)新增宽表；OpenReview 当前正文/哈希指针不能反证 10-14 的字节。定点 `notes/edits?noteId=PDAflvlxYY`、指定 Revision 查询和当前固定 PDF 均 403，Wayback 的同 ID forum/pdf 直查在 11-21 以前均为零命中。仅用 10-14 公共原附件（或后来但窗前的可定日修订）与 v2 Table 5 逐差重开；初始公开的日期缺口已解，附件内容的归属未解。不核 #96 的操作细节，保留作者报告的非操作性排除。
- **OpenAI 实际 API 增量通过，不再把已取回分页模块称为受阻。** [实际分页 bundle](https://web.archive.org/web/20231121002358id_/https://openai.com/_nuxt/useResourceIndexData.dc2ced4d.js)回放 HTTP 200，只静态检查。独立实取 [Research API 第一页](https://web.archive.org/web/20231121002359id_/https://openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net/api/v1/research-publications?include=media%2Ctopics%2Cmodels%2Ccontent-types%2Cresearch-publication-links&sort=-publicationDate%2C-createdAt&filter%5Bpublished%5D=true&page%5Bsize%5D=20&page%5Bnumber%5D=1)，HTTP 200，解压 273,821 B，SHA-256 `9cf85a67f37ffa173004e196629da9223f5dede84291e08fb9f69adc30854c2f`；20/166、9 页，首末日期 10-03 与 2022-05-28。实际 [CDX](https://web.archive.org/cdx/search/cdx?url=openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net%2Fapi%2Fv1%2Fresearch-publications%2A&from=20231120&to=20231122&output=json&filter=statuscode:200) 25 行加表头，北京当窗 15 条索引行／7 个 digest，只有第一页显式页码。又回放默认 4 项、Responsible AI 旧四项、announcements 及 announcements/product 空页。作者总账的 DALL·E 3 slug 回放曾 503，本次同 07:48:11 返回 HTTP 200 的 `data:null`，仍无独立正文；culture-and-careers 本次 503，不重复确认作者先前空结果。最新索引为 13:43:24Z 的过滤页，不是全天完整 Research。只以同日后段真实快照、可枚举历史目录或带日的官方技术正文重开，不推导当天无发布。

**停点：** 本批两项候选与 Books 判断已逐项核；#86 实稿通过，#357 需作者改正 vanilla 筛选器表述再销账。#762 保留固定时点附件缺口。整日仍需作者在 §2/§5 归并具名未决候选及其他机构的具体停止范围，并同步已有回执；不签 §6。未改日报、Books 或共享文件。

## 四项相邻版与一次已修正文稿

复核者：Heisenberg，非本批日报和发现账作者。只核 [实际 §3–5](../../22/README.md) 及[相邻版处置](DISCOVERY.md#后到归属与四项相邻版)。同哈希的 [北京 11-21 原始 CS 榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new)中 #819/#854/#881/#987 均为 Replace，分别绑定 `2305.13302`、`2306.14069`、`2308.04823`、`2311.01310`；不把版本提交日当公告日期。

- **#881 CG-Eval，实稿通过，重要修订、不重复评分、仅报告。** [v2 §2.3.5、§3](https://arxiv.org/pdf/2308.04823v2#page=3) 已有 Gscore、数学题的答案/过程评分与模型分表，未见这组 Kendall 人评；[v3 §4.8、Figure 2](https://arxiv.org/pdf/2308.04823v3#page=7) 新增 55 个学科分层、按原题池比例抽样，每个入选问题从 10 个模型取一个回答，专家对 1,100 对问答评分，汇总 Kendall `τ=0.6137523339513649`。统计单位是问答对的专家分与自动分，不是 10 个模型榜单名次，也非逐题准确率、绝对校准或每学科结果；不能从显著性或总样本数推发布阈值。实读 [Ch66 排序、概率校准与放行阈值](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)及相邻长答校准：已将评分排序、独立标签校准、目标人口及放行分责；这组局部相关不改现有验收，不增 Books。不采专科样例、答案或领域应用。
- **#819 LABDet，排除通过，不是实质设计修订。** [v1 §§2–3](https://arxiv.org/pdf/2305.13302v1#page=3) 已有多语言、冻结表示探针和英语 BERT 的 `r=.59`；[v2 §§5.1–5.3](https://arxiv.org/pdf/2305.13302v2#page=6) 保留 `r=.59`，显著性写法从 `p<.05` 改为 `p<.01`，模板/讨论扩写，Wikipedia 与 mC4 替换比较的平均 `r=.97→.98`。后者是探针分数相关，不是语言模型干预或部署输出的独立对照；不据此重收或改 Books。
- **#987 SVT，排除通过，关键对照为旧表。** [v1 Table 7](https://arxiv.org/pdf/2311.01310v1#page=9) 与 [v2 Table 7](https://arxiv.org/pdf/2311.01310v2#page=9) 的 SVT-H-S 都是 22.0M、3.9 GMAC（该表口径）、84.2% ImageNet Top-1，A100 单样本 14.7 ms；GFNet-H-S 两版均 14.3 ms。不能把 3.9 GMAC 直接标成 FLOP，也不能用这组既有结果当 v2 新增的等负载或端到端提速证据；不收、不改 Books。
- **#854 Waypoint，维持只隔离新增表，论坛日期不再待查。** [v1 Appendix D.3/Table 7](https://arxiv.org/pdf/2306.14069v1#page=20) 已有无／手工／学习子目标的 AntMaze 比较，新增的是 [v2 D.4/Table 8](https://arxiv.org/pdf/2306.14069v2#page=21) 三项终点才发奖励的 MuJoCo 实验，5 种子；Hopper 的 DT / WT 有动作 / WT 无动作是 107.3±3.5 / 103.9±3.0 / 104.2±2.4，不是普遍增益。[NeurIPS 正式 PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/f58c24798220ba724fe05c0fa786227d-Paper-Conference.pdf#page=21) 实取 2,678,390 B，也有同表。[OpenReview 公共题名 API](https://api2.openreview.net/notes/search?term=Waypoint+Transformer%3A+Reinforcement+Learning+via+Supervised+Learning+with+Intermediate+Targets&content=title&limit=5) 的 `BYywOFbRFz` 为 `everyone`，`odate=1698949730411`、`tmdate=1698949730424`，均北京 11-03；按 [OpenReview 字段说明](https://docs.openreview.net/reference/api-v2/entities/note/fields)，后者是 Note 的真实修改时间，故当前指针与该日紧邻，但仍缺所指 PDF 的内容。指向 `/pdf/e9773c35c18f38859146da9b764e9e8134113bfa.pdf`，固定路径、ID PDF、公共 attachment API 与 edits 各 403；确址 Wayback PDF 在 11-21 以前无 200。会务正式版没有证据与该指针同件，不用 D.4 的相同数字倒填。只以该可定时固定 PDF 或公开奖励表的可定日修订重开；不纳入正面证据及 Books。

**作者同步及来源停点：** #357 实际 §4 已改为「DistilBART 自训练」，另写 GPT-3.5 产标并按 log probability 筛选，没有冒认两者同筛选器，现可销账。§2 OpenAI 的「DALL·E 3 确址 503」应同时记录后次实返 HTTP 200 `data:null`；首屏与专题仍不代全天。§2 arXiv 可消费已核 167/15/107 主题题名及 24 个 `new/recent` 定点检查，不再概写「首轮」或等待重扫全榜；本轮对 `cs.CL/DC/IR` 的独立 `pastweek` 试探也只命中 2024 年近邻。若有晚到官方分类当日清单，仅开指定分类切片。§5 可明确区分已有结论与还缺的证据：#660 的早论坛二阶差额、#762 的早论坛 Table 5、#854 的公开事件对应 Table 8、#238 的指定表（继续限于汇总）；#560 如要重提，仅比较可定日早稿与当窗的单文件/oracle 独有行，#228 仅比较早项目附件与当窗的 80 提示分组实验。Anthropic Research 和 News 已试旧址，Google/FAIR 仍缺带日期的历史目录或具名官方正文；可对 Qwen/DeepSeek 具名仓补查实际公开 release/tag 事件（不是再把空主支提交当作覆盖）。不恢复暂停来源。

**范围：** 仅签这一候选、两项排除、一项隔离及 #357 修正，不签 §6，不认证所有候选、机构或整天；未改日报正文或 Books。

## 终核预检：当前 54 条与两个漏筛修订

复核者：Heisenberg，非本批候选稿作者。窗口为北京时间 2023-11-21，自 [同日原榜](https://web.archive.org/web/20231121050410id_/https://arxiv.org/list/cs/new) 定点绑定榜位。实际 [§3–4](../../22/README.md#3-候选与判断) 逐条对齐为 34 New、2 Cross、17 Replace 和 Claude 2.1；53 个 arXiv ID/版本各自匹配一段，加一段 Claude。此为当前正文的核对数，不是来源覆盖数。除下列补读和纠偏，其余沿用本文已落的具名确版回执；Ch56 和 Ch30 的实际段落、相邻文和 [POST](BOOKS-REVIEW.md) 仍相符，未重签、未改 Books。

### 现稿补读与作者同步

- **#881 CG-Eval：实稿复核已闭。** 再对读 [v2 §2.3.5](https://arxiv.org/pdf/2308.04823v2#page=3) 与 [v3 §4.8/Figure 2](https://arxiv.org/pdf/2308.04823v3#page=7)。v2 已有 Gscore；v3 新增 55 学科分层、每个入选问题从十模型取一个回答、专家评分 1,100 对的汇总，Kendall `τ≈.614`；统计单位是问答对，不是模型榜单名次，既不证明校准也不证明发布阈值。§4 和 Ch66「仅报告」边界通过；§3 可明确为「问答对层的排序相关」，§5 应销掉「待非作者复核实际稿」。不访专科样例、答案或受控材料。
- **#34 MoWE / #35 FastBERT。** [MoWE Tables 2–3](https://arxiv.org/html/2311.10768v1#S4)：同标称 2B 的 8K MoWE 变体与 32 专家/层的 GShard Top-2 对照为 29.8/26.5，不是固定专家词表和架构的单因子；另一消融中禁用指定专家同时作用于微调和推理，35.1→25.6。正文已有正确的 2B Top2，对 2B MoWE 可注明是 8K 变体，与前句的 32K 主配置分开。[FastBERT §§2–3 Table 2](https://arxiv.org/html/2311.10770v1#S3)：`12/4095≈.293%`，正文正确指出原摘要小数错误；3.15× 比对应融合 dense 原语，78× 是另一 CPU 原语比较，均不是端到端。两者沿用现稿 Books 决定。
- **#24 ProAgent / #73 Agent-Driver / #483 MUVO。** [ProAgent §3](https://arxiv.org/html/2311.10751v1#S3) 的 GPT-4/n8n 商业任务是工作流证明样例，不是生产安全、补偿或恢复的对照；早 PR 依原日期账，Ch81 仅报告。[Agent-Driver v1 Table 5](https://arxiv.org/html/2311.10813v1#S4) rows 6→7 的碰撞代理 .35→.23、开放环轨迹误差 .79→.80 m，不能当道路安全证据。[MUVO v1 §§4–5/Figure 5](https://arxiv.org/html/2311.11762v1#S5) 是 300K CARLA 帧来源、50K 预训设定与冻结体素读出比较，不是下游真实驾驶验证；沿用原知识判断。此处只核评估。
- **#163 Orca 2 / #367 CLIP 左右。** [Orca 2 v1 §§3–4、6.7](https://arxiv.org/html/2311.11045v1#S6.SS7) 的 817K 混合数据和另加 5K 故事训练例是不同证据；后者另取 ROCStories 测试集并过滤与 FLAN 训练集交叠的实例，不是策略作为唯一变量。[Microsoft 同题原文](https://www.microsoft.com/en-us/research/blog/orca-2-teaching-small-language-models-how-to-reason/) 的页面时标跨时区后为同一北京窗，不再多计。[CLIP v1 Table 4](https://arxiv.org/html/2311.11477v1#S5) 在合成配对上训练，在 Visual Genome 自然图像的左右切片测试为 .57/.56，相比原 CLIP .49/.49、另有微调 .50/.50；自然图像的自动方向标注可歧义，不外推全部空间关系。两者的既有知识判断不变。
- **#421 FIIG：修 §3，§4 不需扩大。** [v1 Table 2、Table 4(a)/(b)](https://arxiv.org/html/2311.11598v1#S4)：53.50→54.42 属补问加精炼的整套对照；Refine-Q 不变时才单独检验示例端 Refine-E，关掉后 54.42→52.25。§3 改成「在相同答题引擎下比较补问与精炼的组合，并单独消融示例端精炼」；不能说隔离了补问本身。

### 有实质差额的漏筛修订

- **#953 PELA，建议将具体 v2 对照纳入，不重复评分；仅报告。** [v1 Tables 4–5](https://arxiv.org/html/2310.10700v1#S4.T4) 的旧 PELA 和 ALBEF 检索 ToMe 已有，后者 4.10 TFLOPs。[v2 Tables 4–5](https://arxiv.org/html/2310.10700v2#S4.T4) 重做 ToMe 为 2.61、PELA 保持 2.58；MSCOCO 图到文 `R@1` 为 56.2 / 71.6（旧 ToMe 的 69.4 用了 4.10）。v2 另给 ALBEF 的 VQA `test-dev`：ToMe 581M / 2.55 TFLOPs / 68.59，PELA 259M / 2.47 / 73.84。这是近名义推理 FLOPs 的两种干预比较，不是等参数、等训练账、延迟或内存对照，不重收旧低秩机制。[Ch28](../../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)已有训练预算、压缩执行粒度和部署质量的分责，不需要此局部对照入书。
- **#953 的早仓是不同制品，不用于反证该表。** GitHub Archive 两条公开 `PushEvent`：`33280188478` (2023-11-12 07:33:54Z) 对应 [`1aa5870`](https://github.com/guoyang9/PELA/tree/1aa58707392c0626fc2aa3b60c0e977a1abe2f2e)，`33360648920` (2023-11-15 09:10:12Z) 对应 [`6bda0a2`](https://github.com/guoyang9/PELA/tree/6bda0a2ef7820047f4cb07aac6299c17e278bd05)。实取两版树，读根及 ALBEF/DeiT/Swin 的 README，只有早实现及通用 arXiv 入口等材料，未找到固定论文或上述表格；不以 commit 作者时钟，也不以今天动态指向 v2 的链接将表回填。原榜 Replace 为本窗可确证的 v2 公告。作者仍须将这组新增对照与日期理由落 §3–4 和发现账；现有 54 条未包含它，不改任何既有候选日期。
- **#860 DragonDiffusion，新增实测成立，首次公开暂隔离。** [v1](https://arxiv.org/html/2307.02421v1) 无该比较；[v2 §4/Table 1](https://arxiv.org/html/2307.02421v2#S4.T1) 新定量点误差与一点评估的准备/推理分账。DragDiffusion 与本法在 17/68 点的误差为 22.95/17.32 与 18.51/13.94；另一个单点计时比较为 48.25/19.71s 与 3.62/15.93s，不相互混用。[OpenReview 同题公共 Note `OEL4FJMg1b`](https://openreview.net/forum?id=OEL4FJMg1b) `odate=1697213872796` 为 BJT 10-14，`tmdate=1711641166405` 为后续修改；[当前附件](https://openreview.net/pdf/d1d88ddeb5844da8d6140ed188e076244748489e.pdf#page=8) 有同表，不绑定 10-14。指定编辑历史 403，Wayback 的确址请求超时/工具不可取，不记为零命中。只等可定日早稿 Table 1 或可独立定日的本窗新增版本；隔离仅限新表，不入正面证据或 Books。

### 代表排除、来源与剩余动作

- **定点题材筛查，不代表重读全榜。** [#38 MMC Tables 3–4](https://arxiv.org/html/2311.10774v1#S6) 的封闭选项和开放生成要分开，.64/.33 选项得分及 .08/0 开放生成是异系统表现，不是固定系统的机制消融。[#187 边缘 diffusion §II、§V](https://arxiv.org/html/2311.11094v1) 的跨提示共享前段已有引用 [17]；LLM persona 的 QoE 模拟和纸面资源量不能代替等质量运行或人类效用对照。[#398 提示集评估](https://arxiv.org/html/2311.11552v1) 的 P1/P6 Kendall .477/.283 是处理不同的提示集；[此前会务正文](https://aclanthology.org/2023.eval4nlp-1.18.pdf) 已有同表，论文集标 [11-01](https://eval4nlp.github.io/2023/img/proceedings.pdf#page=1)，不作本窗首发或独立评委优势。[#517](https://arxiv.org/abs/2311.11833v1) 的实测是 PGLib 300-bus 电网，不是模型编译或服务对照；[#843 §VI-B](https://arxiv.org/html/2306.07497v2) 的单一 MNIST 小型网络不证基础模型训练预算；[#1023 v1](https://arxiv.org/pdf/2311.08667v1#page=2) 与 [v2](https://arxiv.org/pdf/2311.08667v2#page=2) 只核 Table 1 的同一汇总对照，4.56 / −.05 未变，不以该对照重收修订。安全敏感条目复用既有受限回执，不访问受控数据或样例、不审可操作机制。
- **七个具名仓补查正式 Releases。** GitHub REST 七个 `releases?per_page=100&page=1` 均 HTTP 200、无 `next`：[Qwen](https://api.github.com/repos/QwenLM/Qwen/releases?per_page=100&page=1)、[Qwen-VL](https://api.github.com/repos/QwenLM/Qwen-VL/releases?per_page=100&page=1)、[Qwen-Audio](https://api.github.com/repos/QwenLM/Qwen-Audio/releases?per_page=100&page=1)、[DeepSeek-Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/releases?per_page=100&page=1)、[DeepSeek-LLM](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/releases?per_page=100&page=1) 和 [ChatGLM3](https://api.github.com/repos/zai-org/ChatGLM3/releases?per_page=100&page=1) 当前返回空数组，[PaddlePaddle/ERNIE](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100&page=1) 一条 `published_at=2025-06-30T01:15:24Z`。只关闭当前可枚举的正式 release 切片；不推历史被删 release、标签公开时刻、其他仓或机构全量。OpenAI §2 同步该 slug 首次 503、后次 HTTP 200 `data:null`，仍缺独立正文和 Research 后段/后页，不把首屏当全日。Anthropic、Google/DeepMind、FAIR、Moonshot、Z.ai、Seed、Baidu 和 MiniMax 的现有具名取证与同期档案缺口维持 §2 边界；不恢复暂停来源。
- **arXiv 分类与真正待作者项。** 此前 24 个官方分类 `new/recent`、`pastweek` 的 CL/DC/IR 按上文复用；再试 AI `pastweek` 未取得有效 JSON、LG/CV/AR `pastweek` 超时，均不是零项。作者应在 §2/§5 将已处置的主题切片、代表排除、#881 已复核和剩余高信号分开记帐；注明 #953 应补、#860 按固定版本隔离，以及 #660/#762/#854 缺早版指定增量、#238 只允许指定汇总表、#560/#228 只允许已记的定日局部差额。机构只在同期目录或具名官方正文可恢复时开相应切片；分类只以可定日当窗清单重开。不重扫原榜或恢复暂停源。

**停点：** 现有正文入选与已落回执做了逐条对齐；#881 明确通过。还需作者落 #953、处理 #860 的归属隔离、收窄 FIIG 与同步实际来源/停止表，才复核最终定稿。不签 §6；未改日报正文、Books、Learning State、索引或其他日期。

### 作者追加后的实稿复核与窄补验

- 实读追加后的 [§3–5](../../22/README.md#3-候选与判断) 和 [两条版差处置](DISCOVERY.md#末核的两个追加修订)。#953 已入表且正文两套数字各自成对，排除了等训练费/同参数/运行性能推论；检索准确率对应的是 MSCOCO 的图到文 `R@1`。Ch28 主段和下一段分开了 parent、训练账、可执行粒度和实际加速，维持仅报告。#860 只保指定表的日期外部缺口，未入 §3–4。FIIG 已收窄到组合对照和示例端单独消融；#881 的 §3 已改成问答对层，§4 仍在所核实范围。OpenAI §2 已同步两次 slug 响应。当前新增批无需另改 Books。
- **#560：核的是固定仓路径而不是今天的 README。** [窗前固定树 `913cf17`](https://github.com/patronus-ai/financebench/tree/913cf1769161862e1f290e6bed0cfc53930833ab) 取 codeload tar.gz 实枚举；未找到 `results/`、论文或表文件，相关命中仅 README。树 API 此次受限，但并未止在该失败。作者现行 [PDF 确址](https://www.patronus.ai/financebench.pdf) 的 Wayback Availability 查当窗截止返回 503（Temporarily Offline），不是零快照。维持已知早结果和仅单文件/oracle 指定行待定日的隔离，不由一个仓的内容证明其他公开路不存在；不读原始客户样例。
- **tag 实际目录补查。** 上述七个仓 `tags?per_page=100&page=1` 403 限流；再用 Git 的只读广告 refs 查询验证，六仓当前无 tag，PaddlePaddle/ERNIE 仅 `ernie-4.5` 固定 ref `c4d32d4d351018fb2abbf693d9467013028d39da`，和已查的 2025 正式 release 同名。确认的是现存 refs，不是历史 tag 创建/公开时刻；只有同期公开 Create/Release 事件、确版工件或具名同期官方目录才让相应切片重开。无当窗需继续的具名 tag。
- **实际落稿计数。** 追加后 §3 55 行、§4 55 段，54 个唯一 arXiv ID/版本在两处一一对应，按原榜分 34 New、2 Cross、18 Replace；另为一条 Claude 2.1，不是原榜或来源覆盖数。尚须将 §2 和 §5 中旧的泛指未完成、待独核，与实际已查范围和具名重开条件同步后才能签状态；不以外部材料仍缺本身否决完成。
