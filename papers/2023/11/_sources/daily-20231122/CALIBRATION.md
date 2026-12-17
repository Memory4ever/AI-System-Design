# 2023-11-22 独立首批准入校准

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
