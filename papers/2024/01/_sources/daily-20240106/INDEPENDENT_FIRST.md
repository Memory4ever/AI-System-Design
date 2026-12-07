# 2024-01-06 Daily：首批独立准入校准

复核者：本对话 Codex（非作者，主会话为作者）。来源窗为北京时间 2024-01-05，UTC `[2024-01-04T16:00Z, 2024-01-05T16:00Z)`。仅复核[作者首批](DISCOVERY.md)的 14 个精确 v1 完整题摘、具名排除和必要定点原件，不作整日覆盖、正式证据验收、Books 处置或 §6，不移动任何候选日期。

## 原榜与首批判断

复算[常规原榜回放](https://web.archive.org/web/20240105050243id_/https://arxiv.org/list/cs/new)的共享文件 `20240105-20240105050243.html`：767404 bytes，SHA-256 `21df367e5cba67a16bdcfcac84d00155c96c74711463fc241cb35f4046cbd937`。三个栏头均为 Fri, 5 Jan 24，New #1–206、Cross #207–233、Replace #234–401，401 个原始唯一 ID、编号连续，首尾均显示 1–401，无续页。回放时刻不是实际公告时刻。主题按注册 12 类与 ROADMAP 主线设边界；本批逐项对账下列 14 个 New 位次，无 Catchup，不把宽榜转成逐篇队列。原 14 项中 **13 项准入（部分限命题），CALM 1 项不作当窗首发、潜在修订暂缓**；另从暂缓排除中恢复 #94 进入作者证据审阅。

| 原榜 / 精确版本 | 独立准入决定及后续证据问题 |
| --- | --- |
| **N14** [Instruct-Imagen v1](https://arxiv.org/abs/2401.01952v1) | **准入。** 统一任务条件格式，再拆开检索增强适配和多任务指令适配，回答同一生成器能否复用不同条件接口。审阅重点是未见任务如何保留、人工评价、训练阶段对照与检索输入成本；不将摘要的组合结果归给任何单阶段。 |
| **N20** [FMGS v1](https://arxiv.org/abs/2401.01970v1) | **准入。** 从按图像变化的二维教师表示，转向可从多视角渲染的 3D Gaussian/多分辨率哈希状态，像素级对齐约束语义边界。应把几何质量、开词表识别、教师/重建成本和渲染计时单独验；不先采用摘要的倍率。 |
| **N22** [LLMs as Programmers v1](https://arxiv.org/abs/2401.01974v1) | **限范围准入。** 可复用时空视觉例程与自动生成 ICL 样例改变了人工示例维护的约束；训练/构造仍用少量标注，非无监督或无视觉工具。只核正常视觉工具编排，比较人工示例、自动示例和调用预算。 |
| **N28** [Summarization Position Bias v1](https://arxiv.org/abs/2401.01989v1) | **准入。** 从只测开头偏好扩展到全文位置偏好，在四数据集比较生成式 LLM 与编码器解码器。正文须区分真实文档中的信息分布、模型选取偏差及是否有同内容位置干预；只有观察对照时不得写因果。 |
| **N41** [ConPreDiff v1](https://arxiv.org/abs/2401.02015v1) | **准入。** 将邻域上下文改为去噪块末端的训练监督，采样移除上下文解码器。这改变训练信号与采样图之间的取舍；须核相同骨干/采样设置、各邻域粒度及训练代价，采样不新增参数不等于训练无额外成本。 |
| **N82** [Diffusion Initializations v1](https://arxiv.org/abs/2401.02097v1) | **限范围准入。** 虽以零售图像为实验场景，定位的是条件扩散训练末态和纯噪声初值失配，且只替换初值仍可能存在文本与噪声的联合分布偏移。正文须分开比较初值、改训练与联合使用，不能外推所有生成数据。 |
| **N96** [DCR-Consistency v1](https://arxiv.org/abs/2401.02132v1) | **限范围准入。** 句对段的比较、转成数值指标、理由辅助修订是三个不同责任，能检验整段相似度遗漏局部矛盾的边界。只核通用文本评价；须分开原内容事实性、修订前后一致性、judge 人群和额外调用，不能把少矛盾当医疗、财务可靠性或普遍去幻觉。 |
| **N161** [Spoken Dialogue Robustness v1](https://arxiv.org/abs/2401.02297v1) | **限范围准入。** 真实语音开发集的 ASR 错误统计转为文本扰动，能检验文字通道评测漏掉的边界。摘要是 GPT-2/T5 的任务型对话和 DSTC11；须分开实测转写、合成语料、状态追踪与人评，不推广现代线上语音助手。 |
| **N179** [MacCap v1](https://arxiv.org/abs/2401.02347v1) | **准入。** 文本省略非关键信息使整图表示未必最贴近描述；以区域聚合、模态差模拟与重排处理这个边界。要隔离各组件、区域与重排开销及数据集迁移；文本训练不等于没有图像预训练或推理不用图。 |
| **N191** [ChartAssistant v1](https://arxiv.org/abs/2401.02384v1) | **限范围准入。** 可审的机制是先将图表对齐到表数据，再做跨任务指令学习，明确区分读数和推理的监督，不收为某个图表榜的名次。须核 ChartSFT 人群及阶段对照是否可分、未见布局和图种的真实性。 |
| **N192** [TinyLlama v1](https://arxiv.org/abs/2401.02385v1) | **仅准入技术报告增量。** 不重计 2023 年权重、已公告训练吞吐或已有基准。可审 §§2–3 的配方说明与报告新增的比较切片；具体早制品与待证差额见下。 |
| **N202** [CALM v1](https://arxiv.org/abs/2401.02412v1) | **不作本窗首发，重要修订暂缓。** 完整题摘与既存同族投稿一致到核心机制和摘要主结果；精确 arXiv 正文只确认本窗上线，不能独立变成新机制。需定点恢复 2023 公开的匿名确版并做实质差分。 |
| **N203** [Cas-DM v1](https://arxiv.org/abs/2401.02414v1) | **准入。** 噪声回归输出与干净图的感知度量不在同一对象上；级联第二模块才提供可计算 LPIPS 的干净图表示。正文需核有无等容量无该度量对照、第二模块各阶段成本，不能只归因于指标或暗示不增推理工作。 |
| **N206** [ProText v1](https://arxiv.org/abs/2401.02418v1) | **准入。** 与每个类别单独生成描述的 ensemble 不同，以合成文字监督学习可迁移 prompt；要核未见类/数据集与替代预训练条件、文本生成和适配总费用。仅适配阶段可无标注目标图，不是底座从未看图或分类推理无需图。 |

## TinyLlama 早制品与报告

- **权重已有独立早事件。** 作者[项目发布表](https://github.com/jzhang38/TinyLlama#releases-schedule)配合版本化仓树：503B 的[作者上传](https://huggingface.co/PY007/TinyLlama-1.1B-intermediate-step-240k-503b/tree/bf1a0ed83ac101e53455bfcec9478190c479c8a9)记录 2023-09-16 03:25:14Z；3T base 的[带权重树](https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T/tree/722f150c929423c389acd807fa6aa776b9a5d8bb)记录 12-28 14:19:26Z；Chat v1.0 的[权重保存](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0/tree/5243d158d6f4b356f1142ea8fd6a99cb5ac2c0e1)记录 12-30 12:27:37Z，另有 [12-31 作者 card](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0/blob/44ea18ec0e103c9311746c7ba3f9057ae8e9bee4/README.md)和 01-02 的 token 文件更新，均早于本窗。上传时间是公开仓版本诊断，不等于知道整个项目首发秒。
- **本窗是报告，不是首次开放模型。** [N192 v1](https://arxiv.org/html/2401.02385v1) 原始提交 01-04 17:54:59Z，官榜 01-05 可见；[作者同日 README 提交](https://github.com/jzhang38/TinyLlama/commit/f3d46a3a2bab4df00c3eed3f7db71d4cbb0b7dd7.patch)将 2023 项目引用改为该 arXiv 报告。对读[12-28 README](https://github.com/jzhang38/TinyLlama/blob/9254f293619ad490c8ad026c2f684d5abba9e026/README.md)与[同期 EVAL](https://github.com/jzhang38/TinyLlama/blob/9254f293619ad490c8ad026c2f684d5abba9e026/EVAL.md)：24k tokens/s/A100-40G、300B GPU 时估计、若干 checkpoint 和 InstructEval 任务已描述，不作为本窗新增。报告 §3/Fig. 2 与 Table 3 给 Pythia-1.4B 对照及重列的训练轨迹/问题求解切片，后续只审这些新比较与报告配方明确的差额。旧 README 和报告 §2.3 对融合 SwiGLU 的描述不同；固定实现和等预算测试前不据此作单组件因果或通用规模结论。

## CALM 原公开与重开条件

- [ICLR 官方 poster](https://iclr.cc/virtual/2024/poster/18011)把同题论文连到 [OpenReview jjA4O1vJRz](https://openreview.net/forum?id=jjA4O1vJRz)。[同期官方审稿流程](https://iclr.cc/Conferences/2024/AuthorGuide#reviewing-process)说明 2023-11-10 起为公开评审期；[11-11 固定公共评审索引镜像](https://huggingface.co/spaces/ranpox/iclr2024-submissions/blob/542cb74036acac36d8a9da10640a9ee4ccf3d750/iclr2024_reviews_20231110.csv)实际有相同论坛 ID、题名和四条评分。[12 月固定元数据镜像](https://github.com/lshowway/ICLR2024-OpenReviewData/blob/eea5fbd8bba67739064574d2bbba347f26fa5a83/data/iclr2024_20231214.csv)保留同 ID 的摘要；与 arXiv 精确 v1 标点及大小写归一后，232 个词仅一处单复数不同，冻结模型间 cross-attention 与两组主要声称的比较已见。证据支持 **此前已有同核心公开披露**，不以会议提交截止、镜像日期或最终 proceedings 倒推出最早公开自然日或版本逐字相同。
- N202 v1 的提交是 01-04 18:53:01Z，01-05 原榜证明的是 **arXiv 公告**。[DeepMind 代码仓元数据](https://api.github.com/repos/google-deepmind/calm)的 `created_at` 为 2024-07-16，不回填本窗。此次 OpenReview 正文、版本及 API 访问遇公开站点验证，定点 CDX 未回截点前论坛/PDF；公开同期镜像提供题摘而非逐版正文。只在取得可定日的 pre-01-05 匿名全文（论坛修订原件、同稿公共快照或等价作者原件）并证实 arXiv v1 新增关键机制、反证或条件时重开 **当窗修订**；否则不重复收。不改既有日期。

## 具名排除与保留线索

- **N54 `2401.02038`：维持排除。** [精确 v1 完整摘要](https://arxiv.org/abs/2401.02038v1)覆盖数据、训练、压缩和部署的整理，没有给新的可复查设计条件或独立对照；不能仅因涵盖多个 owner 准入。
- **N171 `2401.02330`：维持排除。** [LLaVA-Phi v1 §3.1/T1、§4](https://arxiv.org/html/2401.02330v1#S4)显示换 2.7B 底座同时有额外 Phi-2 的 SFT，跨模型质量对照不是等训练/推理条件；小模型足以作可行性线索，不能独立证参数、数据或路由改变造成可复用收益。官方 [v3 事后撤回](https://arxiv.org/abs/2401.02330v3)的原因是数据材料版权不齐，版本史随后还有 v4；不把 v3 信号称为 v1 或所有版本已撤，也不以后版补原缺失对照。
- **N94 `2401.02126`：从暂缓排除改为限范围准入。** [v1 §III-A/Fig. 2、§IV Fig. 5/Tables I–II](https://arxiv.org/html/2401.02126v1#S3.SS1)有区别于单路径的外观/结构两路条件注入，通过联合 self-attention 汇到编辑轨迹；Fig. 5 确有删两路组件的定性失败对照，足以成为机制候选，不只是换一个编辑任务。Table I 合并刚性/非刚性任务且不项项领先；后续须核消融与多路去噪成本，不认全任务、等预算或通用控制接口胜出。
- **N5 `2401.01911`、C215 `2401.02124`：维持范围排除。** 仅凭原榜身份、标题和范围定位。前者中心是对模型的攻击，不采用或展开其操作；后者为领域肽分类，不纳入当前 AI for Science，亦不审双用细节。
- **六条 Replace 是待后续技术差分，不是已排除项。** 只对原榜与官方版本史作身份交接：R286 `2305.17423v3`、R303 `2307.06942v2`、R339 `2311.04589v3`、R363 `2312.11671v2`、R365 `2312.12728v2`、R380 `2312.17432v2`。未判断实质修订，R363 后续仅安全聚合，R365 不采标题的无损断言。不扫描其他来源、不查混元、不做 Books 或改正文/状态。
