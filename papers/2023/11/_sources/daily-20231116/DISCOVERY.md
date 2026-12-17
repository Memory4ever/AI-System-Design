# 2023-11-16 Daily：11-15 当窗发现

- 北京时间 2023-11-15，UTC `[2023-11-14T16:00:00Z, 2023-11-15T16:00:00Z)`。检查 2026-12-11T11:00:35+08:00。
- [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 把美东周二 11-14 20:00 EST 对到 BJT 11-15 09:00。[Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20231115150000) 返回 [15:03:16Z 原榜](https://web.archive.org/web/20231115150316id_/https://arxiv.org/list/cs/new)，HTTP 200、1,242,182 字节，SHA256 `beeea4fb04e241eda2167c762231bf469edacb6a43a97fdbecdeb0771fd0ab05`，三栏 Wed Nov 15，页尾 625、#625 及闭合均在。New #1–359、Cross #360–407、Replace #408–625。未用 Catchup。
- 12 分类的主题入口：语言/表示与训练、Transformer/Attention/RAG、系统 GPU/并行/编译/量化、生成与视觉语言/音频、Agent/推理/评估。首轮标题线索至 Cross #407，其中下表为已读完整题摘或官方核心说明的首候选；未筛完整全日，也不将 625 条都视为候选。

## 首批拟准入与边界

| 榜位/材料 | 约束 → 增量 → 设计选择 |
| --- | --- |
| #15 [FuDD](https://arxiv.org/abs/2311.07593v1) | 静态类描述常不区分当前候选 → 对图像局部混淆集生成差分属性描述 → Ch23 比较通用和条件化表示读出；拟 2+1+2=5，核候选召回与生成成本。 |
| #25 [Diffusion Fairness Fine-tuning](https://arxiv.org/abs/2311.07604v1) | 单样本偏好目标不能表达组比例 → 对生成输出优化指定分布，用受限采样梯度估计减少全轨迹成本 → Ch24 核目标分布、视觉属性验证和生成损失取舍；拟 2+2+2=6，报告噪声及代理偏差。 |
| #86 [ICL and Gradient Descent Revisited](https://arxiv.org/abs/2311.07772v1) | ICL 前向只消费下层状态，微调梯度可来自上层损失 → 单独比较层因果性约束 → Ch8 搭配“似梯度而非权重更新”的解释；拟 2+2+3=7。 |
| #102 [ICL Syntax Generalization](https://arxiv.org/abs/2311.07811v1) | 同分布准确不知学到结构还是启发式 → 两任务特制句法 OOD 对照及多模型分析 → Ch74 核句法结构保持；拟 2+2+2=6，语料贡献不是随机控制。 |
| #114 [LLatrieval](https://arxiv.org/abs/2311.07838v1) | 固定 retrieve/read 即使响应能读证据也未必取全 → 将 evidence sufficiency 判断反馈给检索 → Ch76 比较覆盖、检索预算和 citation 可信边界；拟 2+2+2=6。 |
| #136 [One-2-3-45++](https://arxiv.org/abs/2311.07885v1) | 单视图不能确定 3D → 多视图受约束 2D 生成再 3D 扩散 → Ch24 看一致性与不可见面推断的职责；拟 2+2+2=6，计划核视图/mesh 对照与时间条件。 |
| #145 [IFEval](https://arxiv.org/abs/2311.07911v1) | LLM 裁判和人评的易重现性不同 → 可机器核的约束以及逐要求/全 prompt、严格/宽松四口径 → Ch66 评价怎么定义成功；拟 2+2+3=7，不能代语义验证。 |
| #158 [First Step Advantage](https://arxiv.org/abs/2311.07945v1) | 全轨迹大模型辅助昂贵 → 比较介入哪个推理阶段是否更有用 → Ch79 核早期介入是否改变设计；拟 2+1+2=5，只用已试模型/问题。 |
| #162 [Self-Verification and Logical Fallacies](https://arxiv.org/abs/2311.07954v1) | 自评错误但输出流畅可能误判已纠正 → 在 232 种逻辑谬误范围做自验能力反证 → Ch80 保独立可核的过程验收；拟 2+2+2=6。 |
| #189 [Forgetting before Learning](https://arxiv.org/abs/2311.08011v1) | 新旧互斥知识使直接续 SFT 失败 → 先减旧知识任务方向，再以新目标更新 → Ch29 核可控知识改写/旧能力影响；拟 2+2+2=6，不把行为下降当删除。 |
| #201 [Chat-UniVi](https://arxiv.org/abs/2311.08046v1) | 同 token budget 的图文空间细节与视频时序不等价 → 动态多尺度视觉 token 统一消费 → Ch23 核多尺度压缩位置及代价；拟 2+2+2=6。 |
| #214 [Align after Pre-train](https://arxiv.org/abs/2311.08089v1) | 联训多语仍有分离表示及读出偏差 → 翻译对做表示对比、跨语言任务响应做输出对齐 → Ch28 核两层监督与保持；拟 2+2+2=6。 |
| #223 [DiLoCo](https://arxiv.org/abs/2311.08105v1) | 弱互联资源难每步同步 → 岛内 AdamW 多步、岛间聚合和外层动量 → Ch36 核同步频率与数据分布取舍；拟 3+3+3=9，通信频次不等实网吞吐。 |
| #241 [RECALL](https://arxiv.org/abs/2311.08147v1) | 外部检索证据不一定更可靠 → 受控比较回答/生成如何在上下文反事实下退化 → Ch66 防御性诊断，拟 2+2+2=6；不保存可操纵开放目标的信息投递或条件。 |
| #272 [CoMD](https://arxiv.org/abs/2311.08213v1) | 固定教师标签在弱视觉上的错误会固化 → 双向反馈式蒸馏并迭代更新 → Ch29 核额外教师、验证与训练费能否换来增益；拟 2+2+2=6。 |
| #286 [REST](https://arxiv.org/abs/2311.08252v1) | 小 draft model 增加驻留且需训练 → 用检索的前缀候选提供 speculative draft，交原模型验证 → Ch48 判断检索覆盖和额外索引代价；拟 3+2+3=8。 |
| #332 [Transient ICL](https://arxiv.org/abs/2311.08360v1) | loss 持续下降并不保证 prompt 内能力持续存在 → 可能从 ICL 回到权重记忆，并试 L2 对照 → Ch8 解释数据/训练轨迹和 checkpoint 取舍；拟 3+2+2=7。 |
| #333 [Regression Mixtures](https://arxiv.org/abs/2311.08362v1) | 实验输出接近最优条件预测不证明网络实际表示 → 构造可实现最优的有限混合回归并比较输出 → Ch8 分开存在性、学习结果与机制；拟 2+2+2=6。 |
| #342 [FILCO](https://arxiv.org/abs/2311.08377v1) | 无关检索内容干扰生成 → 训练独立上下文 filter，比较 lexical/信息量目标和真实任务 → Ch76 核不支持 canonical output 时如何处置；拟 2+2+2=6。 |
| #357 [Fine-tuning for Factuality](https://arxiv.org/abs/2311.08401v1) | 自由生成的事实标注昂贵 → 由外部一致性或模型置信度制事实偏好交 DPO → Ch34 核事实代理、评估与内容边界；拟 2+2+2=6，只取一般开放写作事实性，不分析医学应用。 |
| #374 [Qwen-Audio](https://arxiv.org/abs/2311.07919v1) | 多任务声学标签形式不同，直接混训易干扰 → 以共享/专属层级标签把 decoder 输出协议写入训练条件 → Ch23/Ch28 核统一 audio 支持；拟 3+2+2=7。跨列不自动等 New，需结合 v1 数据和官方另行模型发布。 |
| 表外 [微软 Maia/Cobalt 硬件原文](https://news.microsoft.com/source/features/ai/in-house-chips-silicon-to-service-to-meet-ai-demand/) | 大算力部署还受机架散热、网络和软件交付边界 → 公开工件范围及机架/冷却协同路线 → Ch63/Ch73 判断对既有硬件供应的并存约束；暂拟 2+2+1=5，不声称实测成本或已经部署。该专稿页面 JSON-LD `datePublished=2023-11-15T15:59:08+00:00`（23:59:08 BJT）；另有无时区本地字段 07:59:08，不替代 UTC。 |

代表排除、限域：#4、#34、#362、#364 只按生物/科学范围识别，不采正文、协议或序列。#9、#12、#291、#343 仅保风险分类与排除身份；#52、#337 经独立复核后改为仅收可分离的非操作性防御评价，见下。不保存可用于利用或规避的实验路径、prompt 和数据。#20 的题量和提示信息须定点核正文与分母，不能因只是 benchmark 排除。

机构定点：[Ignite 总博文](https://blogs.microsoft.com/blog/2023/11/15/microsoft-ignite-2023-ai-transformation-and-the-technology-driving-change/) 的 `article:published_time=2023-11-15T16:00:02+00:00`，晚于 16:00:00Z 窗右界 2 秒、晚于 15:59:08Z 芯片专稿 54 秒；总博文及现场 keynote 不自动并入专稿家族。官方 [Book of News](https://news.microsoft.com/ignite-2023-book-of-news/) 和 NVIDIA Ignite 合作稿需按自己的原始公开时序定点判断，不拿会议日覆盖所有公告。[Defog SQLCoder 34B](https://huggingface.co/defog/sqlcoder-34b-alpha) 的权重提交及说明在本窗初段，当前卡以单一当代 SQL 比较为主要主张；待用精确初版确认是否有超出既有领域适配的受控新机制/反证，不按模型规模入选。[DeepMind 教育项目](https://deepmind.google/blog/empowering-the-next-generation-for-an-ai-enabled-world/) 属范围外；[Instagram 更新](https://about.instagram.com/blog/announcements/new-updates-to-content-creation-tools) 有 Segment Anything 商用功能线索，不把集成功能当机制报告。其余每日来源与 SC23 剩余相关场次未完成。混元暂停未访问。

**历史首批交接：** 上表保留作者最初的筛选，后续处置以本页下段及报告 §3 为准；不是独立回执。

日期定点：同一 DOI 的 DataCite 均为 `findable` 与 `arxiv.content`。Qwen-Audio [2311.07919](https://api.datacite.org/dois/10.48550/arXiv.2311.07919) v1 Submitted 11-14T05:34:50Z，registered 11-15T02:25:27.000Z。同期截止规则与发号约束支持 11-15 BJT；同窗跨列和 [Qwen 官方发布记录](https://github.com/QwenLM/Qwen-Audio#news-and-updates) 的 11-15 论文、11-30 checkpoint 分列补强。同期 IFEval、DiLoCo、REST 日期另见正文，不将 `Updated` 或当前版本字段当首次公开。

## 补检题摘与处置

第一轮后的标题入口按原榜扫描到 Cross #407（末项）及 Replace #625（末项）；在以下和首批具名项目对读全文题摘，受选项进一步读到正文 §4 所列小节/表，安全主题仅按非操作范围辨识。初读题摘与最终准入分开。

| 原榜与精确版本 | 题摘要点及处置 |
| --- | --- |
| #20 [Prompt Specificity v1](https://arxiv.org/html/2311.07599v1) | 比较测试可见程度与提示格式；正文 Methodology 是 26 个问题各四个 prompt，摘要称 104 个问题，Table I 另有测试计分分母。测试作为输入已改变题目信息，没有足够受控证据分离格式效果；仅记录可见测试/独立验收边界，不纳入。若作者提供题集 ID、独立测试划分与当年原结果才重开。 |
| #26 [Conceptual Model Interpreter v1](https://arxiv.org/abs/2311.07605v1)、#35 [Understanding Math v1](https://arxiv.org/abs/2311.07618v1) | 前者对外接渲染做两个例子，未验证模型行为/Gate 新设计；后者以未搜到证明的题为 heldout 代理，不能独立排训练见过，也无同题同接口的能力/版本控制；不以探索性案例普遍化。 |
| #37 [EPIM](https://arxiv.org/abs/2311.07620v1)、#38 [Masked Tuning](https://arxiv.org/abs/2311.07622v1) | 前者联合建模 PIM 算子与交叉阵列成本，模拟不当硅测；后者图文原对构造检索训练三元组，区分真实文本修改与随机遮挡。两项纳入；读前者 Table I，后者 Table 4。 |
| #51 [LM-in-the-Loop](https://arxiv.org/abs/2311.07687v1)、#83 [Vision-Language Integration](https://arxiv.org/abs/2311.07766v1) | 前者固定小型文本游戏下更新动作候选器，跨游戏不一致，但没有帮助改变外部控制验收的证据；后者主要量脑活动映射，不使用人脑对应推断模型的必然机制，不纳入。 |
| #119 [BYOKG](https://arxiv.org/abs/2311.07850v1)、#155 [Relative QGen](https://arxiv.org/abs/2311.07930v1) | 图探索得可执行程序支撑多跳；成对合成改变相关性监督。以原文覆盖分布与检索负例反证，各入报告。 |
| #161 [Inductive Loop Invariants](https://arxiv.org/abs/2311.07948v1)、#165 [ART](https://arxiv.org/abs/2311.07961v1)、#171 [African Languages](https://arxiv.org/abs/2311.07978v1) | 分别是外部符号验证与失败分账（防御限域）、额外追问/修订/接受的分离、同语种下译入/不译入的反差。分别续读 Tables 2、2、3。 |
| #164 [Code-Pair Classification](https://arxiv.org/abs/2311.07957v1)、#241 [RECALL](https://arxiv.org/abs/2311.08147v1) | #164 只做潜在防御诊断主题标记，不采有操作外推的任务或例子；#241 首批原拟保防御诊断，但当前不收其可操作反事实构造/实验链，非操作抽核只支持“外部证据不总可信”，不升级为独立机制候选。可重开条件是隔离可公开的防御缓解结果或非操作评估分母，不获取攻击内容。 |
| #52 [MART](https://arxiv.org/html/2311.07689v1#S3.T3)、#337 [SimpleSafetyTests](https://arxiv.org/html/2311.08370v1#S3) | 依具名独立回执把可分离评价改判为 6/5。#52 只读 Table 3 两套评分分母、HelpEval 的反例及非等预算；#337 只取 §§3、5 的英语样本边界、多标注者一致/多数规则、非配对与无良性对照。不采测试输入、操作方法或复现实验。 |
| #233 [Two-Phase/SCH](https://arxiv.org/abs/2311.08123v1)、#246 [Peer Review](https://arxiv.org/abs/2311.08152v1)、#248 [Self-Agreement](https://arxiv.org/abs/2311.08154v1)、#259 [DiverseEvol](https://arxiv.org/abs/2311.08182v1) | 分别以训练全程、同行基线、同模型聚合和固定样本数为实际对照；效果并非低成本、已认证置信或等量训练。分别续读 Tables 5、2、1、3。 |
| #167 [DQR-TTS](https://arxiv.org/abs/2311.07965v1)、#283 [LIM2N](https://arxiv.org/abs/2311.08244v1) | 前者比较低资源给定配音语料上码本扩充，没有足够出域控制改变本窗统一音频接口结论；后者组合语言/画图接条件控制的具体导航应用，不复述部署步骤，不以演示认证通用安全/控制机制。 |
| #122 [Probing Clustering](https://arxiv.org/abs/2311.07864v1)、#299 [Syntax QA](https://arxiv.org/abs/2311.08287v1)、#300 [PROPS](https://arxiv.org/abs/2311.08290v1) | 超类映射对表征粒度的控制；句法 QA 的异质失败而不推内部机制；有限轨迹偏差单列、不可移植为 LLM 无偏采样。续读 Figs. 2/4/7、总体 Table 3（纯 few-shot 是附 Table 9）、Figs. 4–6，均纳入。 |
| #307 [On-the-Fly Fusion](https://arxiv.org/abs/2311.08306v1)、#317 [Anti-LM](https://arxiv.org/abs/2311.08324v1) | 前者任务内部融合，有两个 MT 集成这个同类对照；后者的输入条件及 search 阶段反例直接限制解码取舍，均纳入。 |
| #340 [Ship of Theseus](https://arxiv.org/abs/2311.08374v1)、#349 [TSST](https://arxiv.org/abs/2311.08389v1) | 前者提出归属问题，未给独立系统标准；后者是选定风格任务的相关性与语料，不能当通用语义/风格验收。 |
| #354 [Temporal Grounding](https://arxiv.org/abs/2311.08398v1)、#356 [OmniScient](https://arxiv.org/abs/2311.08400v1) | 双向一致性与单题准确不是一个数；区域分类由生成命名替掉外供闭词表，但词表可作为辅助。续读各 Table 2。 |
| #403 [Generative De-Quantization](https://arxiv.org/abs/2311.08330v1)、#407 [ZerAuCap](https://arxiv.org/abs/2311.08396v1) | 同期 Cross 的 v1 身份分别由 [DOI 02:34:53Z](https://api.datacite.org/dois/10.48550/arXiv.2311.08330) 和 [DOI 02:36:23Z](https://api.datacite.org/dois/10.48550/arXiv.2311.08396) 与榜、钟、提交共同支持；不把 #403 后续提交算作当天另发。前者离散接口后的潜空间重建，后者关键词与逐步相关性分责，纳入；续读 Tables 1/2。 |

## Replace 定点

均以归档当日 Replace 榜和 arXiv submission history 选择当时版本；精确 HTML 两版对读 method、表与增量，文本一致只限可解析层，不声明图像、源码、PDF 和实现相同。

- **纳入：** #471 SOT-MRAM [v1](https://arxiv.org/html/2303.12310v1)→[v2](https://arxiv.org/html/2303.12310v2) §II-C/III-B 新设备描述与存储访问模型；#482 GANonymization [v1](https://arxiv.org/html/2305.02143v1)→[v2](https://arxiv.org/html/2305.02143v2) §4/Tables 1–2 的新对照，限防御性隐私度量；#584 FollowBench [v1 PDF](https://arxiv.org/pdf/2310.20410v1)→[v2](https://arxiv.org/html/2310.20410v2) 明确 Text Editing 条目与构造，新增 ChatGLM3-6B 与评分/错误消融。Table 1 的 Avg Len/#Data：v1 Text Editing 与 Synesthetic Data Generation 合并条目、v2 明列 Text Editing，均 96/25；Mixed 的 Story Generation 34/10 两版已有。不把混合任务或样本当新增，不重复计原机制。
- **同核心/未达新阈值：** #472 2303.16445 v2→v3 题摘、正文所见相同；#474 2304.02192 v1→v2 图文条件与 ICM 消融非首次新增；#495 2306.00183 v2→v3 见 Fig. 3 标注改，核心对照已在旧表；#574 2310.17490 v2→v3 对比 599 个可解析正文块/表行，主体 DAS 实验仍旧；#585 2310.20689 v1→v2 和 #615 2311.06595 v1→v2 版式/引文无新的核心证据；#588 2311.01797 v1→v2 核 Theorem 1 与 App A，添加度量/理论背景说明，不扩大界；#595 2311.04589 v1→v2 核 §§3.3、5/Tables 5–6，自回归离散接口和 tokenizer 对照已在 v1。
- **需 reviewer 校准的边缘修订：** #480 2304.13765 v1→v2 重写用户反馈表达，789 条、重复评价与不确定性并未构成新方法或同评分协议的独立结论；仅评价限域，不保风险样例。#490 2305.14827 v1→v2 调整例子和表述，原 PIE 对比学习与四个意图数据集在先。#501 2306.09299 v1→v2 两版已有 RQ1–5、弱教师与个性化压力；v2 展开实验设置和附录，仅不含危险样例的介入预算评价作为重检重点。#511 2307.06440 v3→v4 的 RST、精简训练预算与衰减已在 v3，v4 重排中间比较警告和 case studies，不把匹配衰减当新增。#527 2308.07977 v1/v2 的面积遮罩、动态时序及像素更新比例原已存在；像素少不证明模型跳算，继续核的只是新增时间测量归因。#623 Volcano [v1](https://arxiv.org/html/2311.07362v1)→[v2](https://arxiv.org/html/2311.07362v2) 重排 Figs. 4–5、措辞和图注，Tables 1–4 与已读首版机制不重报；图示注意力重点不是因果证据。#475 [作者撤回项](https://arxiv.org/abs/2304.03174v3) 只保撤回身份。

## 作者复查停点

- 独立复核从 [§3 完整作者表](../../16/README.md#3-候选与判断) 和 §4 对读。优先确认 #86 的两个相似度方向、#145 的分母、#223 的通信口径、#286 的 CPU/卡及 batch、#332 的训练人口、#374/#403/#407 的 Cross 日期和三个重要修订；再核所有拟准入和各段高信号排除。此页无非作者签名。
- 上文边缘修订若独立复核确认实质新增，以准确 parent/current 的表、图或作者证据定点改判。危险主题保持排除/防御性限域，不补攻击、生物工程和规避细节。机构续档条件、哈希和实际分页在 [INSTITUTIONS](INSTITUTIONS.md)，不将不可枚举源用于“无遗漏”、性能、安全或 Books 结论。
