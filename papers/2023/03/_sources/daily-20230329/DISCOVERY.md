# 2023-03-29 Daily：发现与首批准入

北京 2023-03-28 全日；UTC `[2023-03-27 16:00,2023-03-28 16:00)`。初筛和确版停点，不是独立验收。

- [窗内 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230328010000&to=20230328155959&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=12)及 Availability 定位 [01:19:48Z](https://web.archive.org/web/20230328011948id_/https://arxiv.org/list/cs/new)、[05:47:54Z](https://web.archive.org/web/20230328054754id_/https://arxiv.org/list/cs/new) 两个实际榜。原件不同 SHA，分别是 `d49531aeb4dff804794dd55023500726044528578af2eb561ebf28b7009047d7` 和 `5e033a7d1fd153acdce0811a715e93898e511c1357bf7dcc51b32cee2e2b578a`，实际主公告头和三分段均 Tue, 28 Mar 23。首份一页 New #1–554、Cross #555–637、Replace #638–1055；不是审阅了 1055 项。
- [DataCite 精确登记](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-27T16%3A00%3A00Z+TO+2023-03-28T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)前几次限时读取仅部分成功，补齐缺页后 1–5 页分别为 300/300/300/300/55，1255 个唯一 DOI。登记只作 v1 交叉日期/漏项，不代替 Replace。
- 限来源约定分类和项目主题：训练/持续学习、稀疏执行和设备共设计、语义评价/检索、视觉语言对齐与生成、普通世界状态预测。按模型与系统机制收窄题名，再对含糊或潜在增量读完整题摘；不将宽榜当逐项清单。受限主题不读正文、不委派。

## 首批拟入选：首发

| 原榜与确版 | 旧约束 → 实际增量 → 要重新考虑的决定 |
| --- | --- |
| #4 [DiffuScene](https://arxiv.org/abs/2303.14207v1) | 逐对象/体素生成耦合空间语义和几何 → 对场景图实例属性扩散、另检索对象形状 → 核语义/几何一致和物体库缺失边界，不称恢复物理动力学。 |
| #12 [Causality Detection for MARL](https://arxiv.org/abs/2303.14227v1) | 共享团队奖励可令某成员搭便车 → 用局部观测与团队奖励的时间因果估计重分 credit → 核匹配团队奖励、消融和反例，不称识别真实因果。 |
| #42 [VILA](https://arxiv.org/abs/2303.14302v1) | 单美学标量丢失偏好原因 → 用图像评论作双目标预训，再用基于文本锚的少参排序 → 核评论人群和审美排名是否独立、不同数据切片。 |
| #59 [T³AR](https://arxiv.org/abs/2303.14333v1) | 测试适配靠同样本增强，不易弥补稀缺域覆盖 → 用外部实样本检索改伪标签/对比目标 → 分开训练时与测试时成本，核真实目标域和数据生命周期。 |
| #83 [ViPFormer](https://arxiv.org/abs/2303.14376v1) | 图点双塔不平衡、迁移只消费点云支 → 轻量统一架构与模态内/跨模态对比 → 不把较小图支的速度全归为学习增量。 |
| #89 [Prompt-OVD](https://arxiv.org/abs/2303.14386v1) | 开词汇检测用通用 CLIP 读框时需要昂贵频繁区域计算 → 类提示引导解码、ROI mask/pruning 分责 → 比较新类 AP、裁框召回及公平端到端开销。 |
| #90 [Masked Diffusion Transformer](https://arxiv.org/abs/2303.14389v1) | 条件扩散未显式训练补全遮挡空间关系 → 非对称 latent mask 与扩散目标并行 → 核有效训练预算、mask 消融与未加速的采样路径。 |
| #94 [IFSeg](https://arxiv.org/abs/2303.14396v1) | 转分割通常需要任务图片/掩码 → 用类别词 token 随机铺空间栅格作为人工训练，推理仍用图 → 核共享表征粒度和伪布局需要的先验。 |
| #110 [Human Preference Score](https://arxiv.org/abs/2303.14420v1) | 美学指标不直接代表成对选图意见 → 从人类选图训练偏好读者后指导 Stable Diffusion → 区分跨生成器人与指标相关、训练闭环偏差。 |
| #113 [Task-Attentive Transformer](https://arxiv.org/abs/2303.14423v1) | 模态不同且任务序列抵消已有能力 → 动态加任务注意力参数与蒸馏，保共享路径 → 核长期任务数、是否要求已知任务身份、记忆与质量。 |
| #119 [Active Learning under Mixed Pools](https://arxiv.org/abs/2303.14433v1) | 理想主动标注池忽略未知/无效/歧义样本 → 把池支持与新增标注预算独立操控，以表示聚类筛选 → 核拒绝率和同实际标签预算下的增益。 |
| #136 [EqSim](https://arxiv.org/abs/2303.14465v1) | 仅把图文配对分正负不约束轻微语义变化 → 成对相似度正则加视觉最小改动评价 → 核是否改双向组合关系与数据依赖。 |
| #172 [Deep Augmentation](https://arxiv.org/abs/2303.14537v1) | 增强仅作用输入无法选择哪层承受扰动 → 隐层 dropout 与可选停止梯度 → 核层别对照，区分深度、梯度路径与泛化。 |
| #202 [Backward Feature Projection](https://arxiv.org/abs/2303.14595v1) | 蒸馏直接强制嵌入匹配会锁坐标 → 新特征只需可线性读回旧特征 → 核线性可分性、回放预算及不直接保持非线性下游。 |
| #242 [PDPP](https://arxiv.org/abs/2303.14676v1) | 教学视频的过程预测靠密集步骤监督 → 直接对中间步骤分布建模，以起止观测与投影条件采样 → 核这是步骤预测不是可执行/安全验证，控制标签范围。 |
| #272 [Instruction Data Scaling](https://arxiv.org/abs/2303.14742v1) | 增加 instruction 规模被视作各任务等收益 → 固定底座见开放生成和数学/代码的不同斜率 → 核数据组分、总预算与评估差异；不泛化量律。 |
| #287 [BlackVIP](https://arxiv.org/abs/2303.14773v1) | 黑箱视觉塔不开放权重/梯度 → 输入依赖提示生成与查询式估计 → 限常规适配任务，核 API 查询账单和分布转移，不涉及规避防护。 |
| #299 [WinCLIP](https://arxiv.org/abs/2303.14814v1) | 图级 CLIP 不直接产局部异常地图 → 多尺度窗与状态提示保持文本对齐，另用少量正常参考 → 核区域/全图的证据来源及正常样本覆盖，限普通质量检测。 |
| #316 [Finite Discrete Tokens](https://arxiv.org/abs/2303.14865v1) | 图像块与词元语义粒度不同 → 共同离散原型与稀疏激活作为对齐中介 → 核共享词表、码本容量与转移，不宣称完整符号语义。 |
| #323 [TransCODE](https://arxiv.org/abs/2303.14882v1) | 推理单侧硬件搜索漏训练激活/梯度驻留 → 联合 runtime 剪减、模型和训练/推理硬件模拟 → 核硬件可比性与计时是否含反向、存储和重算。 |
| #331 [Seer](https://arxiv.org/abs/2303.14897v1) | 单帧图文扩散难共享时间与语言步骤 → 用时空注意力与帧序列语言分解迁移冻结先验 → 核预测一致性和控制真实状态的差；不外推机器人闭环成功。 |
| #363 [Lexicon-Enhanced Multilingual Retrieval](https://arxiv.org/abs/2303.14979v1) | 多语表示存在而低资源 relevance 对不足 → 稀/稠联合挖配对，再生成目标语查询 → 核检索教师与生成增量是否独立、受测语种及负例。 |
| #364 [Query Generator for Cross-Lingual Retrieval](https://arxiv.org/abs/2303.14991v1) | 重排教师需要难取的跨语言负例 → 生成式查询教师及同段跨语查询映射 → 核不新增平行句是否意味着仍需同源文本/生成资源。 |
| #371 [组合 VQA curriculum](https://arxiv.org/pdf/2303.15006v1#page=8) | 影响性近邻经定点改判。原表 4 的同模块 GQA 随机采样 12×1M 次呈现、至多 12M 独立例、69.4%；课程组合 7×1M、少于 7M 独立例、68.1%；全量 9×14M、70.2%。窄收呈现预算与准确率反侧，不称等 FLOPs、等时间或单一课程权重的因果；见[独立复核](ROLLING_EVIDENCE_INDEPENDENT.md)。 |
| #389 [ChatGPT Text Annotation](https://arxiv.org/abs/2303.15056v1) | 单注释质量和一致性难互证 → 同一语料比较众包/训练标注员与零样本 LLM → 按任务拆参考准确率、重跑一致性与成本，不以低价背书替代人工。 |
| #396 [Role-Player Summary Evaluation](https://arxiv.org/abs/2303.15078v1) | 单一 summary 自动评价混合客观与主观维度 → 让不同评价角色及上下文指定量尺，再聚合 → 核同模型角色误差是否相关以及批提示成本。 |
| #407 [Contrastive Learning and Spectral Clustering](https://arxiv.org/abs/2303.15103v1) | 图相似度与对比目标的关系常只凭直观 → 给等价条件和 kernel mixture → 核表示/相似矩阵假设、端到端模型未必等价。 |
| #409 [Quadrangle Attention](https://arxiv.org/abs/2303.15105v1) | 固定窗口无法随对象形状移动 → 学习四边形变换再采样 token → 核实际插值、边界越界与开销，别当固定窗无损替代。 |
| #448 [Human-Grounded Attention Evaluation](https://arxiv.org/abs/2303.15190v1) | 注意力能否供人在特定交互中理解，不等因果忠实 → 反应时间/正确率的人评协议与替代解释对照 → 核区分人可用与模型真实因果依据。 |
| #453 [Maple](https://arxiv.org/abs/2303.15199v1) | 一路 CSR 行积遇局部非零团簇闲置计算 → 同 PE 多乘加与局部消费组配对 → 核两参考 accelerator 的模拟/综合口径、密度和工作负载。 |
| #472 [Diffusion Zero-Shot Classification](https://arxiv.org/abs/2303.15233v1) | 判别式图文对齐不是唯一可用代表 → 用条件去噪误差近似候选标签的相对证据 → 核条件、噪声抽样、评估算力和形状/属性边界，不写精确似然。 |
| #476 [SEARLE](https://arxiv.org/abs/2303.15247v1) | 组合检索三元组稀缺 → 把参考图变成 CLIP 伪词再与差异文本组合 → 与既有 Pic2Word/CompoDiff 对照重合点，核多真值 CIRCO 所揭示的评价偏差。 |
| #477 [Positive Active Learning](https://arxiv.org/abs/2303.15256v1) | 标注完整类别昂贵、标准 SSL 的正例只靠增强 → 只问样本关系并把 oracle 插进 SSL 目标 → 核弱标注成本与噪声，不把低问答数等同端到端人时。 |
| #505 [Continual Diffusion](https://arxiv.org/abs/2303.15342v1) | 持续扩散训练只报最后平均质量易漏各时刻遗忘 → 分时刻比较 replay 与评估陷阱 → 核 bpd/生成真实质量的分离和预算。 |
| #525 [EVA-CLIP](https://arxiv.org/abs/2303.15389v1) | 只收当窗论文配方消融与资源对照，不重收权重及 80.4。确查 [GH Archive 03-22 6Z](https://data.gharchive.org/2023-03-22-6.json.gz) 的 `27890418840` / `27890505858` 为官方公开 master push，分别 UTC 06:21:51、06:27:57；[后一个精确 README](https://api.github.com/repos/baaivision/EVA/contents/EVA-CLIP/README.md?ref=f9ca2c364a7aa5c628e6a966b07a75f73afa88d1)已经有配置、权重入口和 80.4，尚未给当窗论文表 5/6。窗前代码材料不用作当日新机制或首发，未下载权重。 |
| #529 [DiffStyle](https://arxiv.org/abs/2303.15403v1) | 扩散编辑只注入 bottleneck 易扰动 skip 路径 → 将 source feature 的混合、范数和 skip 重新标定分开 → 核边界与反例，不认证严格风格/内容解耦。 |
| #535 [Text-to-3D Score/Prompt Debiasing](https://arxiv.org/abs/2303.15413v1) | 2D prior 的常见视角污染 3D 多视角 → 分别重标分数截断和文字视角 → 核在等 sampler/迭代预算下真实多视角与提示保真取舍。 |
| #541 [KPEval](https://arxiv.org/abs/2303.15422v1) | 精确词匹配漏同义和参考外效用 → 以语义、人评关联与下游 utility 分账 → 核模型排序反例，不当所有生成评估的统一方案。 |
| #548 [Stepwise Self-Supervised Learning](https://arxiv.org/abs/2303.15438v1) | 快慢学习在总损失上被平均 → 线性化 Barlow Twins 的特征模态解与有限网络观察对照 → 核小初始化/无限宽假设及跨模型只是观察。 |
| #554 [SwiftFormer](https://arxiv.org/abs/2303.15446v1) | 手机视觉受全位置 QK 与数据搬运限制 → 加性聚合和线性交互替代 dense QK → 核质量、真实端侧耗时定位与不可移给自回归 KV 的边界。 |

分层排除：#65 [APQ-ViT arXiv v1](https://arxiv.org/abs/2303.14341v1) 不是首公开；[ACM MM 2022 正式出版物](https://dl.acm.org/doi/10.1145/3503161.3547826)和[作者 2022 年 11 月材料](https://tech.meituan.com/2022/11/17/ACM-MM-ECCV-2022.html)已披露同作者、同校准/Softmax 机制，不因进 arXiv 搬移日期。#61 [矩阵覆盖](https://arxiv.org/abs/2303.14335v1)题名明确 EDA 专用，不因 GPU 字样入主线；#262 [自然语言推理 survey](https://arxiv.org/abs/2303.14725v1)保留综述情境，不以聚合既有任务收录；#336 EHR 特定医疗应用标题即排，未读其方法。#371 初留为排除近邻，因直接预算对照重开，见候选表。

## Replace 重要性检查停点

相邻版本定点比较，下列为作者送审判断：

- 拟入 #849 [BiasBed v3](https://arxiv.org/pdf/2211.13190v3#page=14)：相对 v2 新增 DeepAug-CAE/EDSR 等具体支路和逐次运行、多个 held-out population 的分项。核以代表性的同任务比较说明纹理/形状代理未必等于分布鲁棒性；额外训练与增强联变，不能把新表全部增益归因纹理抑制。
- 拟入 #874 [PD-Quant v3](https://arxiv.org/pdf/2212.07048v3#page=11)：对 v2 新添 256/1024/4096 校准规模对照，区分 prediction difference 与 distribution correction 的效益及量化制备耗时；仍非运行内核速度证据。v2 已有 PTQ4ViT/QDrop 的 W4A6 等 ViT 表，不重计。
- 拟入 #978 [Stochastic Interpolants v2](https://arxiv.org/pdf/2303.08797v2#page=28)：v1 已有可调扩散和 ODE/SDE 数值结果；v2 实际加第 4 节，说明以 stochastic bridges 构造插值时的条件路径和所复用边缘方程。只核数学接口、端点与过程条件，不把推导等价读成相同有限步采样器、无误差学习或产业速度。
- 补入 #898 [Test of Time v2 Table 6](https://arxiv.org/pdf/2301.02074v2#page=15)：原 v1 已有同数据标准后训与 temporal prompt 反侧；v2 新增同 Charades 适配的三个骨干：Frozen/VindLU/CLIP4Clip 分别 53.0/54.1/57.5，原 VideoCLIP 77.0。架构、预训、输入帧数共同变，不给帧数因果、成本相同或旧机制首发；[独立复核](ROLLING_EVIDENCE_INDEPENDENT.md)同意只收该差额。
- 拟排 #774 U-ViT v4：新图示样例和致谢、不改主结构与配方；#784 MaPLe v2：初始化、层深与多模态 coupling 在 v1 已存在，初始化表从 6 移为 8；#837 Magic3D v2：粗/细提示微调三阶段与参考图风格 transfer 在 v1 页 8–9 已在，不能以重新排图判新方法；#1000 Long Videos v2、#1024 CLIP² v2、#1039 Fairness-guided ICL v2：相邻版本的文本只见轻微调整，核心实验保持；#1037 MagicFusion v2：二值 saliency mask 与两路噪声混合公式和原 v1 相同，主要补算法引用和改排说明；#1042 DreamBooth3D v2、#1044 Prototype-Guided KD v2：两版本文提取结果一致。独立复核局限于可能影响采用的段落，并跟踪明确变化。
- #977 [GPT-4 v3](https://arxiv.org/abs/2303.08774v3) 原榜本窗替换，精确摘要页提交 UTC 03-27 17:46:54；与 v2 的页数日标变化并不说明研究贡献。仅保留具名非操作性评估/纠错的确版线索；未取到安全范围内足以确权的实质版本说明，重开限作者发布或版本差额的普通能力评价。不得以较早原发或页数变动给 v3 重新评分、重报或写 Books。

## 机构原件

- Google [精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-27T16%3A00%3A00Z&published-max=2023-03-28T16%3A00%3A00Z&max-results=50)仅 [PRESTO](https://research.google/blog/presto-a-multilingual-dataset-for-parsing-realistic-task-oriented-dialogues/)一项，原时间 `2023-03-27T10:02:00.004-07:00` 即北京 03-28 01:02。论文 [2303.08954v1](https://arxiv.org/abs/2303.08954v1) 已在 03-15 UTC 提交；[03-21 00:19:00Z 实际官方仓](https://web.archive.org/web/20230321001900id_/https://github.com/google-research-datasets/presto)的 README 已写明结构及链接同一个 [presto_v1.zip](https://storage.googleapis.com/gresearch/presto/presto_v1.zip)。原对象 HEAD 200，`last-modified=2023-03-12 06:56:36Z`、`x-goog-generation=1678604196509246`，证明现物件更早生成，不单独证明其首次公开；旧仓的对外下载链接和同一资产名支持不把又一次同版介绍算新发布。未下载 416 MB 数据集，未确认另版/新数据；另有带日期的差额才重开。Pubs 近邻在 03-26 窗前，DeepMind 历史日目录定位超时。
- [OpenAI Research 同窗回放](https://web.archive.org/web/20230327213812id_/https://openai.com/research)实有 Research index；RSS 1492 项精确裁窗 0。OpenAI GPT-4 v3 如有版本增量以 arXiv 当窗 Replace 独立判定。Anthropic [同窗 Research](https://web.archive.org/web/20230327160930id_/https://www.anthropic.com/research/)可读，不提供完整带日题录。Meta Newsroom 精确窗实际 0，FAIR 03-25 近邻窗外。
- [智谱旧仓同窗](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-27T16:00:00Z&until=2023-03-28T15:59:59Z&per_page=100)原件 200 给 11 条，不能拿 commit 时间当首公开。后一次重取已限额，不抹去原响应。[#241](https://github.com/zai-org/ChatGLM-6B/pull/241) 合并于 UTC 03-28 11:33:05，匹配默认支 `43b7241`；早开提案是北京时间 03-26 的独立事件。影响当窗初判的是[相邻窗的公开原件](../daily-20230328/DISCOVERY.md#chatglm-6b-241-当窗公开差额)：北京时间 03-27 @21:30:15（旧母仓 reopened head `6a5267a`）和 @22:20:50（PR 源分支推末版 `c313af`）已经使共置、回退保存 tokenizer 及可选 `device_map` 可见，且合并的 `utils.py` 字节未再变。此处只记合并可用性，未见应改变该加载结论的当窗新差额，不把已公开代码再入选。#235 同窗合入的是此前已公开的 demo 构造/请求参数和关闭缓存调用，无独立部署控制；#225 的 CLI interrupt 只是信号设置标志随后停止消费串流，不证明后端所有请求/状态释放，README 与路径/拼写变化不重报。
- [ERNIE 旧仓精确窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-27T16:00:00Z&until=2023-03-28T15:59:59Z&per_page=100)此次原响应为 200 空数组，Blog 无同期题录。Seed `x-tt-locale: US/CN` 四类回填为 11/0/0/0 和 0/0/0/0，均终页、按北京标签本窗无条。DeepSeek、MiniMax 历史入口定位超时，不以空快照断定历史；Qwen、Moonshot、MiMo 只限晚于本窗的具名路线。混元暂停未访问。

合并工件读回：[PR 公开原页](https://github.com/zai-org/ChatGLM-6B/pull/241) HTTP 200 单列 `2023-03-28T11:33:05Z` 合并事件与 `43b7241e67e89e900582549938cae02eb859d64c` 默认支；默认支 API 的 `commit.committer.date` 是 `11:33:04Z`（不同字段）。[合并提交的原始 `utils.py`](https://raw.githubusercontent.com/zai-org/ChatGLM-6B/43b7241e67e89e900582549938cae02eb859d64c/utils.py)与 `c313af...` 的 `utils.py` 字节同一，SHA-256 `8cb3559e6057105d6205a52742bc8203c12dafca0a5a025e38ba6e7013199561`。显式 `device_map` 是多卡 loader 的覆盖值，自动共置只适用于 map 未传的分支；单卡调用不因新增参数变成分片。首次 dispatch 后捕获任意 `ValueError`，不是文件缺失类型检查；tokenizer 保存发生在重存且成功 dispatch 后。只确认当日合入工件，不补做多卡硬件实测，不以 commit 时钟认定代码全球首公开。两份同公告头的晚早回放，1055 个位置和 ID 的有序清单完全一致。

先前超时的具名 [Wayback Availability](https://archive.org/wayback/available?url=http%3A%2F%2Fdeepseek.com%2F&timestamp=20230328080000)复取 200，最近仍是 DeepSeek `20230201222427`（窗外中间页）；[旧 DeepMind 路径](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.deepmind.com%2Fblog%2F&timestamp=20230328080000)最近 `20230327020409` 窗前；[MiniMax 中文](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimaxi.com%2Fblog&timestamp=20230328080000)和[英文](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.minimax.io%2Fblog&timestamp=20230328080000)最近各为 `20260603043913`、`20260601015052`。这些是 200 定位服务给出的近邻，均非 03-28 BJT 题录，也不证明窗口无发布。
