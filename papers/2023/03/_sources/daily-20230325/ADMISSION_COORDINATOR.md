# 2023-03-25 Daily：独立准入和重要版本差额

复核者：本对话协调者，非本日作者。回读 [原 CS 榜](https://web.archive.org/web/20230324011116id_/https://arxiv.org/list/cs/new)实物、New/Cross/Replace 的 Fri, 24 Mar 23 和 [本窗发现](DISCOVERY.md)。下表为具名项目准入边界，证据、Books 与 §6 不代作者或终审；未把宽榜转成逐篇审阅。

| 确版原榜 | 独立准入边界 |
| --- | --- |
| #49 [TRON](https://arxiv.org/abs/2303.12914v1)、#56 [UnAV-100](https://arxiv.org/abs/2303.12930v1) | 继续，分不同家族。TRON 只认硅光与数字接口的受测预算，必须区分电路/架构估算和真实执行及转换费用；UnAV 只用评测协议文本，未裁视频的定位、多事件共现不是裁段分类性质，不访问媒体。 |
| #95 [PTQ reliability](https://arxiv.org/abs/2303.13003v1)、#99 [MELTR](https://arxiv.org/abs/2303.13009v1) | 继续。平均量化质量不同于最坏群体及校准覆盖；学习多个损失其 meta 目标/额外前反向要单付，不能从一套视频任务归纳最优权重。 |
| #131 [解耦检索分类 v1 PDF](https://arxiv.org/pdf/2303.13065v1#page=3) | 准入。实际 v1 7 页 PDF 首页题名/作者与 #131 对齐，题录错配的 MigBERT 摘要不使用。原 §2.2 是**共享 PLM 后另加 MLP**，不是两个独立骨干；分别消费 CE 与 triplet，预测再插值。v1 Table 1 CoLA 67.49 基线、仅解耦+TL 69.06、插值 70.49，而部分语料 KNN 不增；纯 KNN 与按验证权重插值不混。若作者称训练不稳，区分其解释与已隔离的多种子证据，不能推通用 RAG 或零索引成本。 |
| #137 [CORA](https://arxiv.org/abs/2303.13076v1)、#159 [MagicFusion](https://arxiv.org/abs/2303.13126v1)、#168 [GROOD](https://arxiv.org/abs/2303.13148v1) | 继续，分别核 region 与 anchor 的两重作用、多冻模型输出融合的净前向费、以及泛化表示和域内判断的校准对照；限制具体新类、空间对齐和 OOD 样本。 |
| #194 [Fairness-guided Prompting](https://arxiv.org/abs/2303.13217v1)、#196 [Synthetic Detection](https://arxiv.org/abs/2303.13221v1)、#205 [CrOC](https://arxiv.org/abs/2303.13245v1) | 继续。提示候选代理与真实群体公平分开；新类增加和合成误报分开；多视图共同聚类与额外数据不互相代证。 |
| #222 [KgCoOp](https://arxiv.org/abs/2303.13283v1)、#245 [Vietnamese MRC](https://arxiv.org/abs/2303.13355v1)、#247 [Cooperativeness](https://arxiv.org/abs/2303.13360v1) | 继续。冻结通用文字锚可能以 seen 性能换 unseen；词面伪迹诊断不等越语所有 QA；人/模型自然叙事要先核行动和支付是否等价，再比受限合作能力，不能由语言评估授现实行为。 |
| #279 [Text2Video-Zero](https://arxiv.org/abs/2303.13439v1)、#304 [ReVersion](https://arxiv.org/abs/2303.13495v1)、#305 [MAE pre-pretraining](https://arxiv.org/abs/2303.13496v1) | 继续。分别核跨帧锚的短/长边界、实例外观与可迁移关系、前置训练费用及下游性能；不获取可视媒体及受保护样本，不称低成本天然跨场景。 |
| #310 [BEAR](https://arxiv.org/abs/2303.13505v1)、#311 [Quantization Model of Neural Scaling](https://arxiv.org/html/2303.13506v1)、#314 [MV-JAR](https://arxiv.org/abs/2303.13510v1) | 继续。BEAR 核模型排序随任务/适配是否改变；#311 是离散任务片段/频率假设下的学习曲线模型，不是权重量化或实际能力必跳的证明；MV-JAR 的空间/序列采样边界与体素自监督要分开，不由比例相同签数据多样性相同。 |
| #318 [Persistent Nature](https://arxiv.org/abs/2303.13515v1)、#319 [Ablating Concepts](https://arxiv.org/abs/2303.13516v1)、#321 [VideoTaskformer](https://arxiv.org/abs/2303.13519v1) | 继续。前者只认固定/扩张空间构造和回访条件，非物理世界转移；#319 限模型治理和受测近邻质量，不取受保护实例或宣布删除训练来源；#321 重视缺少步骤与标签来源，不以可推断步骤认任务已执行。 |

重要修订的直接父版：已分别抽取精确 PDF 必要表块。BBDM 的空间压缩、步数和方差新增表不是原桥模型；gDDIM v2 只采用完整 score 前提及 PC 的 `2N-1`/P 的 `N` 内容差；MVM v3 的 dense VidSwin 行出现于 v3，另列 SIF 的较高对照；Versatile Diffusion v3 的附录定性比较才新增空图经 CLIP 与零向量，不签任何统计优势；Wavelet Diffusion v2 的 1024 结果有增量，但 **0.59 也出现在 v1 的 512 对照**，须以 v2 文章的 1024/25 张族指认，不能将 0.59 单数认作全新时延。所有版本不得重报老结果或重评分。作者仍需正式 §4 条件与 Books 处置。

分层抽查核 #41（临床任务范围外）、#93（固定任务的提示比较未改变系统接口）、#127（领域优化证据不足以推出通用生成链）、#153（抽象文本解码阈值类比不等真实模型验证），不向受限内容索方法。OpenAI [开发者公告](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)的 03-24 01:26:51 BJT 公开事件可按披露接口继续，非官方博客的首可见或实际 rollout 的证据；其它日期候选不动。日报终审须看 §2 各分层的实际边界而不仅是有网页。
