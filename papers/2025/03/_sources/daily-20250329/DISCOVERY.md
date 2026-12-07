# 2025-03-29 Daily：来源与首批准入交接

作者：Codex。本日窗口为北京时间 2025-03-28；独立复核由主协调另行执行。历史 Daily，不跑 Catchup、Weekly 或当前日；混元为用户停查，不访问、不重试。日级 Books 判断纳入，未授权改章；既有候选归属不移动。

## arXiv 原榜与停点

- 2026-12-02 21:56 +0800 实取 [03-28 CS 原榜原始快照](https://web.archive.org/web/20250328095633id_/https://arxiv.org/list/cs/new)，HTTP 200，2,334,539 bytes，SHA-256 `d765b06c3a1d6cd422f372f542b09acc4fd6631095b5f2db97bdb3ed2051cc4d`；页头 Friday, 28 March 2025，436 New / 44 Cross / 309 Replacement。此为正式公告日，不是摘要页的提交日，也不把快照时间当首次公开。原榜 URL 是可复取依据；本地原始副本 `/private/tmp/aisd-0329-cs` 仅辅助复核。
- 第一轮在 New/Cross 的合同分类中筛标题线索，核语言模型、数据配比、学习机制、剪枝/量化、生成、并行以及 Agent 等术语和常用同义词。对具名项读取原榜完整题摘、交叉分类与精确 v1 入口。
- 第二轮的合同主题补检：CL/LG 看模型、训练、对齐及量化，含 mixture/precision/geometry/latent；AI/IR/MA 看 action/UI、检索、协作、记忆和安全验收；CV/RO 看 multimodal/video、VLA、world model、diffusion/denoising；DC/AR/PL/OS/PF 看 AllReduce/GPU/accelerator、资源调度、通信、编译、KV 与延迟。在同一官方页面的 New #1–436、Cross #437–480 取匹配线索，并浏览相关分类的近端标题补同义词缺漏；Replacement #481–789 只核同核、重大信号和可影响既有采用的具名版。本页为该原榜单页停点，不是 789 项逐篇排查，也不声称无遗漏。
- 作者侧有首批六项正式材料、第二批 13 项、第三批六项和视觉/重排近端三项，以及八条不同家族的[重要修订差分](REVISIONS.md)（均不重复评分）；首批之外尚待独立准入及证据回读。屏幕动作、自主汇合、安全评估和视觉缩短均保具体排除/回退条件。本窗 Collab 日期为具名保留项，不纳入上述数量。

## 首批准入校准

首批六项与两个排除样本已由[非作者独立校准](INDEPENDENT.md#首批六项准入)通过；正式证据与 Books 另行核验，不把准入当作 evidence 或 PRE。

| 原榜、精确材料 | 候选增量及后续审阅约束 |
| --- | --- |
| New #93 [Data Mixture Optimization](https://arxiv.org/abs/2503.21023v1) | 拟 3+2+2=7。不是只拟合一条规模曲线：同时用不确定性选下一次数据配比、模型大小及训练步数，以便决定继续做多个便宜实验还是升级规模。重点核 472 个预训练 run 构成的模拟器、对照预算和规模外推反侧；模拟器内倍率不等实际集群节约。Owner 候选 TRAIN-DATA。 |
| New #145 [MoQa](https://arxiv.org/abs/2503.21135v1) | 拟 2+2+2=6。从按稠密层统一估量化敏感度，改为分别用专家激活、参数映射和专家相关性选择混精度对象；核相同位数预算和专家缺样反侧，不把精度模拟当低位 kernel 加速。Owner 候选 MODEL-MOE，量化消费者只做比差参照。 |
| New #380 [How do language models learn facts?](https://arxiv.org/abs/2503.21676v1) | 拟 2+2+2=6。受控事实回忆改变训练数据密度，区分 recall 停滞期中机制形成、准确记忆和增量训练对旧记忆的损伤；可改变课程选择或采样时如何解释平台期。核合成任务、干预与泛化边界，不默认真实事实形成有同一阶段。Owner 候选 WORLDVIEW-WHY-MODELS-LEARN。 |
| New #398 [As easy as PIE](https://arxiv.org/abs/2503.21714v1) | 拟 2+2+2=6。即使平均准确率下降很小，也可具体检查不同剪枝运行是否反复损伤同一批预测以及其在泛化中的角色；改变压缩回归的单位，不仅增加另一个均值。核 PIE 分组定义、影响估计是否独立、模型与压缩率，不预称为必须保留样本的因果证明。Owner 候选 PLATFORM-EVALUATION-SYSTEM。 |
| New #400 [Outlier dimensions favor frequent tokens](https://arxiv.org/abs/2503.21718v1) | 拟 3+2+2=7。末层异常维度如承载可被其余维抵消的词频先验，便不应从幅值直接判其为量化噪声；核干预层位、token 统计和训练阶段，区分模型观察和普遍功能解释。Owner 候选 WORLDVIEW-REPRESENTATION。 |
| New #428 [Optimal Stepsize for Diffusion Sampling](https://arxiv.org/abs/2503.21774v1) | 拟 3+2+2=7。以参考轨迹与离散误差规划选时间网格，提供固定 NFE 下替代手工 schedule 的明确选择；核 DP 最优的目标、网格/参考限制、求解器依赖及生成质量反侧；局部倍数不是完整部署时间。Owner 候选 MULTIMODAL-GENERATIVE-PARADIGMS。 |

### 代表性排除

- Cross #452 [ENSO v1](https://arxiv.org/abs/2503.21211v1)：地球物理预测、EOF/时空遥相关及实际气候评价为贡献对象，未给目前 AI System 主线可采用的预训练、推理或评价变化。范围排除，不因 cross-list `cs.LG` 纳入。
- New #200 [ResearchBench v1](https://arxiv.org/abs/2503.21248v1)：将科学假设任务拆成灵感检索、合成和排序，有真实评测贡献，但原题摘的证据限定到科学发现评测人口；所声称 2024 论文切片不能作为通用防污染控制，未看到改写本项目通用 Agent/RAG 评价的反侧。拟范围排除（AI for Science 暂缓），不是因 benchmark 身份排除。

### 定点同核与下一轮

- New #35 [UniDisc v1](https://arxiv.org/abs/2503.20853v1) 提交 03-26 17:59:51Z，03-28 官方原榜确列 New；精确 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.20853) `findable` 登记为 03-28 01:56:20Z。以本窗前沿 `20250327155959` 定点寻档，实取 [作者项目历史档](https://web.archive.org/web/20250328031919id_/https://unidisc.github.io/) 13,615 B（北京时间 03-28 11:19:19），含同一 arXiv ID 与联合补全说明。未找到窗前同核正文，不把提交或快照当首发。下一批拟 3+2+2=7，联合文本/图像离散掩码允许跨模态联合补全，核同条件 AR 对照与重掩码/预算边界。
- New #357 [UI-R1 v1](https://arxiv.org/abs/2503.21620v1) 当日原榜，精确 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.21620) `findable` 登记为 03-28 02:14:56Z；[作者仓库](https://github.com/lll6gg/UI-R1)日后回写 03-27 发布论文、03-30 开放仓库与权重，03-27 字段无时区且只指同一 arXiv，未显示早于原榜的独立正文。已有 04-02 是 v2 实质修订，不动。下一批拟 2+2+2=6，核 136 条带动作训练对齐统一规则奖励的分型/位置评价，离线定位不是实际执行。
- Anthropic [当窗前后官档与日期分界](SOURCES.md#官档日期与机构停点)已抓到。Tracing 的历史 Research 索引内层 `publishedOn` 为 03-27 09:16Z，不把当窗抓档当首发；另一条 Economic Index 的内层日期为 03-27 21:00Z（北京时间 03-28）。Qwen 也有同窗 QVQ-Max 官文。两个后者都已读核心，拟不入选的技术理由见来源页，交独立抽检；现有候选日期不动。

## 第一批具名修订

以下据 03-28 原榜 Replacement 的历史 HTML 版本链接，不用当前最新版本代替；初步同族核验，未获独立签收。

- #724 [Compression-Aware Memory Controller v2](https://arxiv.org/html/2503.18869v2) 是**重要修订 / 不重复评分**，独立任务可立即核。精确 [v1](https://arxiv.org/html/2503.18869v1)→v2 Table IV 的两个功耗列在 LZ4/ZSTD 三种块尺度全部约降一个数量级，例如 LZ4 16,384 bits 单 lane `928.686→92.869 mW`，32 lane `29717.955→2971.796 mW`；面积与吞吐列不变。配套硬件资源段落和表题亦改。采用边界：7 nm／4 GHz／32 lane 的合成设计口径，不称 v2 新器件或实机测能耗。报告处理纠错差额，判断 Ch54 是否有受影响的旧引用另做；不重收 v1。
- #518 [Sparse Feature Circuits v3](https://arxiv.org/html/2403.19647v3#S3.SS2) 是**重要修订 / 不重复评分**。精确 [v2](https://arxiv.org/html/2403.19647v2#S3.SS2) 的主文以 Pythia-70M 为评估；v3 §3.2/Fig.3 与 §4/Table 2 新增 Gemma-2-2B/Gemma Scope，包括注意力取输出投影前、MLP 取后接 LayerNorm 的接口和不标注/不消融难解释的 BOS 特征（App. B.2）。核相对神经元及小模型之外的证据，不把追加评测包装成全模型可解释性，亦不扩大到攻击材料。§4 仅比追加的有限分组评价与反退，Books 待确证比差。
- #719 [WindowKV v2](https://arxiv.org/html/2503.17922v2) 精确 v1→v2 的结构化题摘、正文段、定量表与图注对比：两处变化在导言和 §2.2.2 相关工作描述，补相邻文献与层级 index reuse 背景；未改变组内共享索引实际机制、Figure 4/Table 2–3 结果或评分。不重列；03/26 的 v1 不动。
- #742 [TileLink v2](https://arxiv.org/html/2503.20313v2) 的 v1→v2 结构化段、表、公式和图注比对无方法/测量差异，只少一个重复的 Abstract 节点；不重列。#736 [Cross-Tokenizer Distillation v2](https://arxiv.org/html/2503.20083v2) 同样无结构化正文差异，具体停点和重开证据见 [REVISIONS](REVISIONS.md#已比对但不重复列项以及待关)。

## 第二批主题筛选交接

从同一当日原榜按模型训练/压缩、分布式与资源、生成/世界模型、长视频、工具和 Agent、受限安全命题分组补标题及同义词；重新读下列完整题摘并打开精确 v1 HTML，未替换第一批。#35/#357 计入本批而不是机构或旧修订重复项。各项进正式表前仍保具体同核线索闭合，不因题目先进包收。

| 原榜 / 精确版本 | 作者拟准入及后续条件 |
| --- | --- |
| New #33 [Dative Alternation v1](https://arxiv.org/abs/2503.20850v1) | 2+2+2=6。受控重新排列非目标句、保依存结构，检验表面未见目标构式时全局顺序信号能否产生偏好；不等只在某语言打榜或替代所有直接监督。 |
| New #35 [UniDisc v1](https://arxiv.org/abs/2503.20853v1) | 3+2+2=7。联合离散扩散可对图文任意指定区域共同补全；按上节实取日期进入正式证据，不把联合掩码实验称所有 AR 都无法编辑。 |
| New #69 [ScreenLLM v1](https://arxiv.org/abs/2503.20978v1) | 2+2+2=6。用跨帧状态 schema 标注动作和意图，区别只加帧数；核状态是否来自当时可见输入或后验标签，将观察、预测与交互结果分开。作者正式会议页日标 04-30，不替代当日原榜 v1。 |
| New #89 [Hierarchical AllReduce v1](https://arxiv.org/abs/2503.21013v1) | 2+2+2=6。拓扑无关的流／节点分级选择能改变拥塞调度策略；仅离散网络模拟，核训练成本、规模与未见拓扑，不能代 NCCL 实机。 |
| New #101 [World Model Agents with CBET v1](https://arxiv.org/abs/2503.21047v1) | 撤出本窗首公开。相同受控反例（DreamerV3、Crafter/Minigrid、转移不保证任务回报）已见 [01-12 PMLR 公开的 NLDL 正文](https://proceedings.mlr.press/v265/ferrao25a.html)；实际新旧正文比对见 [REVISIONS](REVISIONS.md#已比对但不重复列项以及待关)，主结论不是本次 arXiv 新增。 |
| New #116 [Shared Geometry v1](https://arxiv.org/abs/2503.21073v1) | 3+2+2=7。区分 token embedding 全局/局部对齐，并用不同宽度间转移 steering 檢查消费者；拟核共享 token 支持、随机/同模型对照及干预负例。 |
| New #121 [Sora3R v1](https://arxiv.org/abs/2503.21082v1) | 2+2+2=6。先将点图接进同族视频 VAE 的 latent 接口，再由视频条件生成点图以替独立光流/深度/迭代对齐；核坐标与几何评测，扩散多步不当单次前向。 |
| New #173 [UGen v1](https://arxiv.org/abs/2503.21193v1) | 2+2+2=6。同一预训练/生成路径逐步开放视觉 ID，改变监督支持而不只改变模态数据比例；核 vocab 开启和训练预算、原文字任务反侧。 |
| New #179 [PilotANN v1](https://arxiv.org/abs/2503.21206v1) | 3+2+2=7。GPU 用低维向量做图搜索提名，CPU 原向量精排再扩展，主机容量、中间召回和 PCIe 各分责；核相同目标召回的吞吐和数据/并发。 |
| New #190 [LLaVA-CMoE v1](https://arxiv.org/abs/2503.21227v1) | 2+2+2=6。以 probe experts 判扩张位置，分任务路由与任务内稀疏消费，改变适配参数增长。无 replay 不等无遗忘；核任务边界、路由错与旧能力验收。 |
| New #256 [CoLA v1](https://arxiv.org/abs/2503.21383v1) | 3+2+2=7。策略选择小 codebook 的 latent 动作，而不是直接给整个词表打分选 token；实际生成仍逐 token。核 latent 动作归属与 rollout/Search 开销，普通 RL 和 MCTS 数字不混。 |
| New #305 [BOLT v1](https://arxiv.org/abs/2503.21483v1) | 2+2+2=6。多来源检索引入噪声，按 query 对帧的分数做逆-CDF 采样可避只取局部峰值；核同帧预算的覆盖、无条件回归及 selector 成本。 |
| New #357 [UI-R1 v1](https://arxiv.org/abs/2503.21620v1) | 2+2+2=6。冻结到原榜版本的 136 例与按动作类别/定位的奖励定义；只看 v1 增量，不提前纳入 04-02 v2 的三端图、不当实际执行授权。 |
| New #401 [Collab v1](https://arxiv.org/abs/2503.21720v1) | 条件性贡献评估曾拟 7，现停日期而不入本窗表。旧 [ICLR 论坛 7ohlQUbTpp](https://openreview.net/forum?id=7ohlQUbTpp) 已确认同核身份，但原论坛实到人工验证，止于不绕过；[可取会议 PDF](https://openreview.net/pdf/2fc0b7d8ce73f7a9689021e5a6f7a1784a19c0fd.pdf) 同样给 token-level 长程选择，不含原初公开有时区字段。需有日级原论坛记录/该公开版本再判有无实质差额，不以会议名或摘要替代。 |
| New #430 [Video-R1 v1](https://arxiv.org/abs/2503.21776v1) | **保日期分层，家族重要修订 / 不重复评分。** 已实取作者保存的 02-23 preliminary 内容，早稿已有标准 GRPO；本窗应核的是新增 T-GRPO 有序／扰序对照及固定帧数消融，详见 [REVISIONS](REVISIONS.md)。原拟 7 不转入表、不把早稿移日。 |
| Cross #440 [Safety–Capability Trade-offs v1](https://arxiv.org/abs/2503.20807v1) | 3+2+2=7，只核防御性验收。两类 safety-aware 微调的限制与训练数据相似性、上下文重叠相关，有理论设计差额；精读假设、风险和数值的范围，不打开或制作攻击实施材料。 |

近端分层排除样本：New #136 多 DNN 移动协同具体是一般子图离线划分/处理器状态重排，原件不区分大模型状态、持续 decode 消费或新的可迁移稳定条件；New #302 的边缘 DNN 机会约束确给均值方差的时限模型，但未提供当前主线的序列状态、并发与后续生命周期，不能把其概率时限认证直接用于 LLM SLO；New #329 使用显式生成 intent 在回答前多走一阶段，原题摘未建立新增可验证执行/状态接口或与等预算规划的实质差别。#382 双语安全评价、#332 SyncSDE、#417 Bridge、#420 MemInsight 和 #435/436 已到[第三批窄域证据](EVIDENCE_3.md)、另有 #297 具名防守排除，不扩大到全榜。

### 视觉与检索近端补检

仅回看原榜 `visual token compression`、`rendering distillation`／`text-to-mesh` 和 `reranking` 的相关标题，另查具名切出的完整题摘、精确 v1、DataCite 与作者入口。#228 InternVL-X、#418 Fwd2Bot、#427 LoCoRe 分别给恢复高分辨率位置、预计算无问题条件的摘要、在选定候选上用多图局部描述子共同重排三种受限选择，见[定点补检证据](EVIDENCE_4.md)。#387 的 03-24 固定同核演示与本窗新训练对照分开，只进[具名修订](REVISIONS.md)，不重复评分。

## 独立回读交接

作者已为余下 34 项落盘精确稿、必要图表／公式及 Books 处置；它们不是 34 项独立通过。两处已签 Books 不在本次重开范围。按下列现成原件分批回读，不必重拉原榜或无差别读全文；5–6 分按标准审阅，具名纠错、安全验评和 7 分只加深对应命题及关键反侧。

- [首批余四项](EVIDENCE.md)：沿用已签准入，#145 只验 Table 2/3 异位宽及精度与服务分开；#380 看最早 checkpoint 干预、初期遗忘；#398 核 §2 多标签定义、§4.2 训练 EL2N 和测试 Table 4 人口；#428 看 Alg. 1／App. A 的限定、Table 3 教师网格和 Table 7 的 Flux position 反退。只签证据与原拟仅报告，不重新审 #93/#400。
- [第二批 13 项](EVIDENCE_2.md)：首先可独立核 #35/#357 的原榜与作者／注册同核（见上节），继而核 #179 Table 4 等 recall 吞吐与每美元分母、#305 Table 11 的 CLIP 费用及 #440 受限安全与任务验收；其余同页按指定 §/图表与反侧逐项。#357 后一版图不是 v1 原证据；CAGRA 可全驻留与容量外 UVM 不混作同一分母。
- [第三批六项](EVIDENCE_3.md)：#332 看固定／调参耦合与跨指标反退，#417 看同端点边缘匹配与路径约束／全成本分开，#382 看拒答与已分类分母，不采用语料里的有害样例；#420/#435/#436 以指定表的检索／任务、主体／时间与前置／生成三类分责复核。另 #297 是具名防御性排除，不并入候选数。
- [第四批三项](EVIDENCE_4.md)：#228 按 §3.2 及 Table 4 区分 HR 旁路和上采样，再据 Table 2 分开每生成 token 平均时延、PT+IT 训练时间和 FlashAttention 配置；#418 Table 5/7 核双阶段对照，附录区分首次前向和后续复用的估算费用；#427 Table 4/5 核候选分母及小／大后端反侧。均无待恢复原件。
- [八条重要修订及具名排除](REVISIONS.md)：#724 的两个功耗列、#518 新分组和 SAE residual、#635 的极端比例反侧、#574 缺单模态列，以及 #608/#644 的新增试验分别回读旧版；#430/#387 按可复取的早期公开实物再读当窗新增控制实验。对只改表述、可用证据无差异和同核已有实证的排除只核受影响位置。
- [机构停点与实际触发](SOURCES.md)：独立取样用 Economic Index 和 QVQ-Max 的确切原文；Meta 以 p9 正式刊卡夹档加历史 Blog、Seed 以叠窗的实际分页，QuestBench 以 03-28 官卡／03-31 arXiv 日界分别判断。Collab 与 QuestBench 的旧论坛是显式外部日期保留，不是其余 34 项的正文依赖；混元用户停查。除具名新证据，不重开历史机构全量目录。
