# Daily Research — 2023-04-04

**规范：** V3
**窗口：** 2023-04-03 ～ 2023-04-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:13:59+08:00

## 1. 结论

本窗实取 arXiv 04-03 日榜 432 条，Google Research 当日 Atom 无条目。33 个家族（首版 24、重要修订 8、ChatGLM 训练纠错 1）均完成证据、Books 处置与独立复核。类增量更新不保证总计算低于离线全量；适配器参数量不能替代读写位置对照；无配对的图文蒸馏仍由已对齐教师提供相似关系。Dojo 更版纠正既有实验的精度断言，数据增强更版才追加 ImageNet 对照。Ch23 一段、Ch24 两段和 Ch28 一段均已独立读回通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项按北京日过滤本窗 0，Research 精确 CDX 空。 | 受阻 | News 不代同期 Research。 |
| SRC-ANTHROPIC | [当窗 Research 快照](https://web.archive.org/web/20230403035605id_/https://www.anthropic.com/research)，页面实际 1 项精选、15 项题录，最新 03-16，本窗 0。 | 已检查 | 只限当日实际可见研究目录，不保证其他发布入口完备。 |
| SRC-GOOGLE-AI | [精确日窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-02T16%3A00%3A00Z&published-max=2023-04-03T16%3A00%3A00Z&max-results=50) 0；Google Pubs 与 DeepMind Research 同窗精确 CDX 空。 | 受阻 | 博客不代两家同期论文目录。 |
| SRC-META-AI | [Newsroom 日期接口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-02T00:00:00&before=2023-04-04T23:59:59&per_page=100&_fields=link,date_gmt,title)唯一命中在窗外；旧 FAIR Publications 精确 CDX 空。VC-1 有 03-31 机构原件。 | 受阻 | Newsroom 不代 FAIR 研究；跟踪的 arXiv 版本差额在 §5 单列。 |
| SRC-QWEN | [博客](https://qwenlm.github.io/)精确日窗 CDX 返回空。 | 受阻 | 缺可裁同期目录；较晚发布只能给具名家族近界。 |
| SRC-DEEPSEEK | 官方主页精确 CDX 空；[DeepSeek-Coder 仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)只证明较后的具名项目。 | 受阻 | 缺同窗目录，不以较后项目创建否定早期发布。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)精确 CDX 空。 | 受阻 | 无可裁同期技术目录。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，不访问原站或替代来源。 | 受阻 | 仅在用户解除暂停后重开。 |
| SRC-ZAI | Research 精确 CDX 空；[ChatGLM 同窗 Git 与两个实际公共推送](../_sources/daily-20230404/DISCOVERY.md#同期机构与智谱新增准入交接)，训练 pad label 修正已定点独核。 | 受阻 | 主仓具名变更不代整个机构历史 Research。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客、US/CN 四切片 11/0/0/0，均无续页，日期过滤本窗 0。 | 已检查 | 不把现行切片代替同期全站。 |
| SRC-BAIDU-ERNIE | 官方旧 Blog 精确 CDX 空；同窗本地已捕获 legacy 分支 0 条提交。 | 受阻 | Git 图不代同期研究与发布。 |
| SRC-XIAOMI-MIMO | [仓库](https://api.github.com/repos/XiaomiMiMo/MiMo)及[集团正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)仅给 MiMo 2025-04 起点。 | 不适用 | 不推断其他小米 2023 研究。 |
| SRC-MINIMAX | 中英官方博客精确 CDX 均空；[机构资料](https://ir.minimax.io/en/corporate-information/company-profile)只确认机构已存在。 | 受阻 | 无本窗具名发布或同期可裁技术目录。 |
| SRC-ARXIV | [同期官方 03:18:59Z 快照](https://web.archive.org/web/20230403031859id_/https://arxiv.org/list/cs/new)三栏 241/36/155；[当窗登记](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-04-02T16%3A00%3A00Z+TO+2023-04-03T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)3 页 643 条用于补检，不代原榜；[主线题摘与确版筛选](../_sources/daily-20230404/DISCOVERY.md)含 24 个首版和 8 个更版家族。 | 已检查 | 限登记主题及实际档面，不宣称全学科召回。 |

目前未触发按需来源；不扫描周频来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [oBERTa](https://arxiv.org/html/2303.17612v1) | 2023-04-03 | 把每任务剪枝转为可摊销的上游稀疏适配，比较剪枝时点与目标域；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [压缩全费与可执行粒度](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度) |
| [Test Time Re-ranking](https://arxiv.org/html/2303.17703v1) | 2023-04-03 | 跨域 query 较弱时以同域候选内部秩再作排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [候选交互与离线监督分责](../../../../books/part-07-agent/76-rag.md#候选交互监督蒸馏与预筛是三种不同改动)；本对照只用于图像检索 |
| [BOLT](https://arxiv.org/html/2303.17727v1) | 2023-04-03 | CPU 训练按前向动态选中神经元裁剪反传及更新，配合跨算子的样本并行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` 下为已有 SLIDE 路径的引擎实现与有限工作负载验证，不改通用并行决策 |
| [CAMEL](https://arxiv.org/html/2303.17760v1) | 2023-04-03 | 双角色对话生成中任务结束信号与角色稳定性可同时向不同方向变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [角色正确性与终局成功分验](../../../../books/part-07-agent/82-multi-agent.md#角色正确性必须独立于终局成功验收) |
| [FP8 versus INT8](https://arxiv.org/html/2303.17951v1) | 2023-04-03 | 在相同位宽比较分布、缩放与累加实现的取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [量化为何不自动加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) |
| [How Efficient Are Today's Continual Learning Algorithms?](https://arxiv.org/html/2303.18171v1) | 2023-04-03 | 类增量课表需同时核累计更新、样本或特征存储及末态质量；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28 类增量反传](../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)，独立 POST 通过 |
| [A Closer Look at Parameter-Efficient Tuning in Diffusion Models](https://arxiv.org/html/2303.18181v1) | 2023-04-03 | 等适配器参数预算下分离读位置、写位置和函数形状，找出条件信息所在读口；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 条件适配](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)，独立 POST 通过 |
| [DIME-FM](https://arxiv.org/html/2303.18232v1) | 2023-04-03 | 对齐教师的图文相似矩阵可代替学生直接消费成对标签；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 对齐并非只拉近向量](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)，[实际写后核验通过](../_sources/daily-20230404/PRE_AND_PENDING_INDEPENDENT.md#books) |
| [∞-Diff](https://arxiv.org/html/2303.18242v1) | 2023-04-03 | 将网格固定去噪改为可跨采样坐标的平滑随机场去噪，并检查稀疏训练代价；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 场与坐标](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)，独立 POST 通过 |
| [ChatGLM-6B P-Tuning 训练标签修正](https://github.com/zai-org/ChatGLM-6B/commit/5de005540878b057be34601084a5803dcec08d01) | 2023-04-03 | 训练预处理已填的 pad label 在开关开启时转为忽略标签，使 loss 消费端不再把它计作预测目标；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29 监督位置与反向路径](../../../../books/part-04-training-system/29-sft.md#监督位置与反向计算路径也要分开) |
| [Improving Sample Quality of Diffusion Models Using Self-Attention Guidance v5](https://arxiv.org/html/2210.00939v5#S6.SS3) | 2023-04-03 | 重要修订：新 DiT-XL/2 同 CFG 叠加 SAG 的受限对照；不重复评分 | 深入完成 | 仅报告：共用性只证单模型同协议，不改变通用采样成本或引导分工 |
| [TAP-Vid v2](https://arxiv.org/html/2211.03726v2#S7) | 2023-04-03 | 重要修订：增加同一 PIPs 在 DAVIS 1080p 的分辨率对照；不重复评分 | 深入完成 | 仅报告：新协议不修订标准分辨率榜，也没有足以整合的统一代价边界 |
| [TernaryMixOE](https://arxiv.org/html/2303.17658v1) | 2023-04-03 | 将近类未知和远离训练语义的输入分开衡量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄分类任务的阈值反例，不改部署拒识条件 |
| [iBaML](https://arxiv.org/html/2303.17768v1) | 2023-04-03 | 在所设贝叶斯任务内层用隐式梯度近似代替对求解过程反传；2 + 1 + 2 = 5 | 标准完成 | 仅报告：变分内层与条件数是局部前提，不替一般优化预算 |
| [Scaling Path](https://arxiv.org/html/2303.17805v1) | 2023-04-03 | 用凸代理在 rich 与 kernel 两端之间构造随初始化尺度连续的路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：无限宽特例，不解释有限大模型的实测阶段切换 |
| [AceCoder](https://arxiv.org/html/2303.17780v1) | 2023-04-03 | 在善意编程题拆分示例检索和预生成意图或测试说明；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通单题协议，不据 pass@k 定义系统执行权限或可靠性 |
| [CloFormer](https://arxiv.org/html/2303.17803v1) | 2023-04-03 | 在全局支之外将共享局部卷积与依输入的局部加权结合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：轻型视觉骨干的实测消融，不通用替换注意力 |
| [Fused Depthwise Tiling](https://arxiv.org/html/2303.17878v1) | 2023-04-03 | 跨算子搜索分块路径、调度和内存布局，开出以前不可分块的受限工作点；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 整图执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从局部选择到整图执行计划)中 buffer、执行顺序和成本模型分责；仅报告 MCU 数据 |
| [ProcedureVRL](https://arxiv.org/html/2303.17839v1) | 2023-04-03 | 将片段匹配和有多个合法后续的步骤顺序建模分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频步骤预测不替独立动作验收 |
| [Paprika](https://arxiv.org/html/2303.18230v1) | 2023-04-03 | 用流程图的节点、目标及邻域派生不同监督，读取噪声随下游容量变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图来源与视频任务绑定，没有可直接迁移的执行策略 |
| [3D-aware Image Generation using 2D Diffusion Models](https://arxiv.org/html/2303.17905v1) | 2023-04-03 | 从单视图估计深度造条件训练对，再顺序生成相对视角；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视图、伪深度和离线成像口径不等通用三维状态 |
| [Multi-Plane Features](https://arxiv.org/html/2303.18139v1) | 2023-04-03 | 投影各深度特征后交给学习式 renderer，避开逐深度独立固定合成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：与相机组/噪声模型绑定，不认证真实几何 |
| [Selective Knowledge Distillation](https://arxiv.org/html/2303.17910v1) | 2023-04-03 | 根据非自回归学生可拟合程度决定保留真实译文或替成蒸馏译文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限译文条件模态、选择器和课表，不能迁移为所有模型的数据裁切 |
| [UKP-SQuARE v3](https://arxiv.org/html/2303.18120v1) | 2023-04-03 | 同一服务口径量问题路由、权重级组合与结果级组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有专家和有限异步 CPU 服务，未建立通用路由优先级 |
| [Object-centric Semantic-Spatial Reasoning](https://arxiv.org/html/2303.17919v1) | 2023-04-03 | 用语义空间相关性选择普通物体的掩码，再由另一个模块预测操作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟条件输入反例，不增真实部署控制条款 |
| [Diffusion Action Segmentation](https://arxiv.org/html/2303.17959v1) | 2023-04-03 | 用观测条件反复更新帧标签，分测条件支、步数和片段指标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测离线动作分段，不视为任意迭代方法的等费优势 |
| [Simple Open Domain Generalization](https://arxiv.org/html/2303.18031v1) | 2023-04-03 | 让简单特征对齐与复杂元学习接受同一未见域和未知类比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三组开放域数据切片与复验口径，不将一项均值作默认方法 |
| [Dojo v4](https://arxiv.org/html/2203.00806v4#S5.SS1) | 2023-04-03 | 重要修订：拆开已存在的无接触模拟中的动量机器精度与能量有界误差；不重复评分 | 深入完成 | 仅报告：纠正一套既有仿真测试的断言，不能建立有接触或真实控制的保证 |
| [MixMAE v4](https://arxiv.org/html/2205.13137v4#S6) | 2023-04-03 | 重要修订：同遮蔽率比较不同图像填充与显式遮蔽 token；不重复评分 | 深入完成 | 仅报告：单一视觉骨干的控制，无法建立可迁移的全费比较 |
| [How Much Data Are Augmentations Worth? v2](https://arxiv.org/html/2210.06441v2#A6.F28) | 2023-04-03 | 重要修订：将既有增强等价数据的拟合扩展到 ImageNet/ResNet-50 的记录范围，在图中标出外推；不重复评分 | 深入完成 | 仅报告：固定目标与训练协议的复验，不建立通用增强换算 |
| [MetaPrompt v2](https://arxiv.org/html/2212.04196v2) | 2023-04-03 | 重要修订：同协议加入 MaPLe 对照与方法分项，辨明逐数据集反侧；不重复评分 | 深入完成 | 仅报告：局部 base/new 对照不足以改写适配选择 |
| [StyleDomain v2](https://arxiv.org/html/2212.10229v2) | 2023-04-03 | 重要修订：固定稀疏门槛后单独核 StyleSpace 质量和多样性；不重复评分 | 深入完成 | 仅报告：单生成器增量参数的测点，不决定完整模型的运行代价 |
| [STEPs v2](https://arxiv.org/html/2301.00794v2) | 2023-04-03 | 重要修订：骨干与正例构造同时变化，版本内对照单独检验目标函数；不重复评分 | 深入完成 | 仅报告：条件只证所测视频分段，不改通用时间状态与执行判断 |

## 4. 证据与知识整合

### [oBERTa](https://arxiv.org/html/2303.17612v1)

[§3.2–3.3 与 §6](https://arxiv.org/html/2303.17612v1#S3)分别比较 RoBERTa 在 SQuAD v1.1 的下游剪枝和 Wikipedia-BookCorpus 代理上的上游剪枝。下游 OBS 较强，上游同 90/95% 非 embedding 稀疏度下 GMP 较好，冻结 embeddings 反而掉分，较大 teacher 有益；数据和训练条件不同，不能把方向翻转归因给剪枝时点本身。4 A100 的上游剪枝是一次费用，不等免费；§4.1 是固定 Xeon/DeepSparse、ONNX、384 token 的特定验证，不采用推理 headline。

### [Test Time Re-ranking](https://arxiv.org/html/2303.17703v1)

[§2.2、§2.4 与 §3.1–3.2](https://arxiv.org/html/2303.17703v1#S2.SS4)把跨项注意力留在训练蒸馏，线上单图编码后利用全图库两两秩修正查询距离。表 2–3 包括同表示增减重排、换 SAKE 表示；TU-Berlin 的 mAP 改善并未带来最强 top-200 precision。预计算和更新图库的全对距离、逐 query 迭代仍付费；不推广到通用文本 RAG 或大型图库 SLO。

### [BOLT](https://arxiv.org/html/2303.17727v1)

[§3–4.3、§5.1–5.2](https://arxiv.org/html/2303.17727v1#S4.SS2)说明 SLIDE 的稀疏选择如何传至 autograd 和更新，再按样本跨静态图并行；稠密算子仍可退至 Eigen。极端分类图 2 固定模型，用指定 CPU 和 GTX 1080 Ti 的 TensorFlow 实现比较到达若干精度的时间；低时延文本图 3 将 BOLT 从头训练与 TinyBERT/DistilBERT 的三轮微调比较，预训练不计。只采用选择/查表、稀疏更新和工作负载可实现性，不采用通用 GPU 替代、峰值倍率或任意有状态优化器的等价性。

### [CAMEL](https://arxiv.org/html/2303.17760v1)

[§3.1 和 §4.1](https://arxiv.org/html/2303.17760v1#S4.SS1)在普通协作对话分配指挥和解答角色，研究逐轮角色翻转、重复、循环和终止。图 7–9 的几种提示变体减少角色反转终止、增加结束标记，但另一种无实质推进的应答增加；结束标记不验外部任务完成。只读普通角色协作相关部分，不采用攻击附录、外部执行或安全主张。

### [FP8 versus INT8](https://arxiv.org/html/2303.17951v1)

[§3.3、§4.2–4.6](https://arxiv.org/html/2303.17951v1#S4)的配对实验按统一 PTQ 与从 FP32 开始的 LSQ QAT 协议比较整数和多种指数划分。有离群值的部分 Transformer 与图像网络不是同一优胜格式；换量化粒度或处理离群值则改变比较输入。Fig. 1/E4 的等效门数是给定累加器的估算，不是芯片合成、GPU kernel、模型训练或服务 throughput/latency。

### [How Efficient Are Today's Continual Learning Algorithms?](https://arxiv.org/html/2303.18171v1)

[§2.1–2.2、表 1 与 §4](https://arxiv.org/html/2303.18171v1#S3.T1)中 ResNet18/ImageNet-1K 类不重叠课表下，WA 的回传更新数 133.23M，离线 115.31M；REMIND 压缩中间激活并冻结较早层，58.78M 更新但末态 top-5 是 79.43% 对离线 89.08%。表含转引结果、两个方法的数据顺序不同；更新次数不是 FLOPs/能耗/时间，也没有验证 LLM 或任意数据到达顺序。长期增量只建议比较质量、累计更新与缓存三项。

### [A Closer Look at Parameter-Efficient Tuning in Diffusion Models](https://arxiv.org/html/2303.18181v1)

[§3.1、§5.1–5.4](https://arxiv.org/html/2303.18181v1#S5)分别改变 Stable Diffusion U-Net adapter 读与写口。在 33 个主体定制任务中，§5.2 的 ANOVA 支持读点解释的差异更大；Flowers 规则 caption 迁移的 Fig. 7 另显示文本条件或 cross-attention 输出读点的表现，未复跑同一 ANOVA。两项各自在固定 adapter 参数下对照；定制以训练参考图的 CLIP 相似度衡量，Flowers 以训练图 FID 衡量，不等身份泛化、相同峰值显存或训练和采样等费。

### [DIME-FM](https://arxiv.org/html/2303.18232v1)

[§3.1–3.2、§4.1–4.2、§4.5 与 App. D](https://arxiv.org/html/2303.18232v1#S4.SS2)用图文批相似度双向归一的教师分布训练图像学生，仍使用已配对训练的 CLIP teacher 和冻结的文字编码器。Table 1 仅匹配 ViT-B/32 图像推理成本，数据来源、预训练史不同；像间几何正则有 ImageNet 与 ELEVATER 反向切片，表 2 补有冻结同款文本编码器的对照。不签独立无配对从零训练、teacher 总成本同等或全面迁移。Ch23 已写入监督来源分责，[独立写后复核](../_sources/daily-20230404/PRE_AND_PENDING_INDEPENDENT.md#books)确认双向教师监督与既有同模态正例互不替代。

### [∞-Diff](https://arxiv.org/html/2303.18242v1)

[§3.2、§4.1–4.2、§5 与 App. A](https://arxiv.org/html/2303.18242v1#S5)先平滑白噪声和目标，再以神经算子在随机子集训练并查询新网格。论文演示由 256² 图像训练后在 64²–1024² 网格采样；表 2–3 随过强子采样或改用某些稀疏下采样有退步，主路径另有扩散自编码器和 100 步 DDIM。可查询不是任意频率保真；超分编码丢失信息，补出的细节不是真实观测。

### [ChatGLM-6B P-Tuning 训练标签修正](https://github.com/zai-org/ChatGLM-6B/commit/5de005540878b057be34601084a5803dcec08d01)

[公共推送](https://data.gharchive.org/2023-04-03-11.json.gz) `28162295057` 在北京 04-03 19:36:21 进入旧仓 `main`。确版仅改训练 `preprocess_function_train`：预填充长度和 `input_ids` 不变，`ignore_pad_token_for_loss` 开启时把 `pad_token_id` 标签改为 `-100`。后段 collator 的填充标记不能替换已经填入样本的旧标签；[同期模型消费原件](https://huggingface.co/THUDM/chatglm-6b/blob/f82b180d8df205f2f5adfe7e991f72cbeefd718f/modeling_chatglm.py#L1174)移位后以 `ignore_index=-100` 排除目标。这里只证开关有效且存在 pad 的受影响路径；不证明任意未锁定模型版本、验证与生成路径变化或指标提升。Ch29 已有监督位置不等输入可见性和反向路径的区分，不重复写入。

### [Improving Sample Quality of Diffusion Models Using Self-Attention Guidance v5](https://arxiv.org/html/2210.00939v5#S6.SS3)

Replace #338 在本窗公告。[v4](https://arxiv.org/html/2210.00939v4)已公开 self-attention 引导；v5 §6.3/Table 4 才补 DiT-XL/2、50k 样本与同 CFG 控制下 FID 2.27→2.16。增量只证作者配置中两个分支可共同使用，额外去噪评估要计时，不签梯度正交、等延迟或可迁移到其他模型。仅报告版本特定证据。

### [TAP-Vid v2](https://arxiv.org/html/2211.03726v2#S7)

Replace #351。[2022 公开会稿 Table 3](https://proceedings.neurips.cc/paper_files/paper/2022/file/58168e8a92994655d6da3939e7cc0918-Paper-Datasets_and_Benchmarks.pdf#page=10)在标准分辨率已有 PIPs，不把 baseline 加入归给本窗。v2 §7 的新高分辨率实验在 DAVIS 同 PIPs 得到 AJ 48.6（1080p）与 42.0（256×256）；其他方法没有一起在高分辨率重测，不是公平榜，也无同预算推理成本。仅报告分辨率协议对结果的影响。

### [TernaryMixOE](https://arxiv.org/html/2303.17658v1)

v1 §§II-A、III-A、IV / Tables I–III：同预训练 ResNet-50 的分类头上，按类层级把近类拒识从远 OOD 拆出。FGVC-A 有 10,200 张源图、分四个留出切片，最细层以 variant 留出；源图总数不是每次拒识分母。其 L3 的 TernaryMixOE 对 MixOE-Cut 为 AUROC 80.81/79.31、FPR@95% 49.93/59.38；L1 的 AUROC 93.64/94.93 则反向。语义对远 OOD 的比较也不由 L3 改善保证。这里只用分桶改变排序的测量反例，不讨论受限应用。

### [iBaML](https://arxiv.org/html/2303.17768v1)

v1 §§3.1–3.2、4.2/Fig. 2：内层先求任务变分参数，再以 Hessian–向量乘与迭代线性求解代替保存并反传整个优化轨迹。误差分析依赖内层近似误差、光滑性与有界正先验方差，不是任意内层可精确反转。miniImageNet 5-way 1-shot 的计时/空间仅量反向，明确排除内层前向；节省轨迹状态需与线性求解步数、有效曲率及完整目标质量同算。

### [Scaling Path](https://arxiv.org/html/2303.17805v1)

v1 §§2–4 / Theorem 3.7、Fig. 3：两层无限宽 ReLU 的代理以参考初始化测度构造正则，随尺度接近 rich 和 kernel 端点。对所设绝对连续初始化与严格凸损失可讨论最优路径连续；一般凸目标不能直接继承唯一性。数值图在小问题上另比离散化求解和梯度轨迹，差异受近似、目标和初始化影响，不等真实有限网每步方向、同样本复杂度或所有参数化收敛证明。

### [AceCoder](https://arxiv.org/html/2303.17780v1)

v1 §§4.2–4.4、5–6 的善意 MBPP 普通编程结果：对固定 Codex 基模，普通 ICL、加检索、再加 analyzer 的 Pass@1 为 37.20、45.20、47.40；测试说明与 API 意图只是不同生成中间状态，不是正确性 oracle。候选检索、额外生成、上下文和执行评判全费未做等预算拆分；仅支持受测单题协议，不落外部执行或攻击工作流。

### [CloFormer](https://arxiv.org/html/2303.17803v1)

v1 §§3.2、4.4：全局分支池化，局部分支将共享卷积特征再由 token 条件权重增强。在小骨干 ImageNet 消融，shared weights 为 75.2 top-1 / 0.55G FLOPs、完整 AttnConv 77.0 / 0.62G；只插 Q/K 乘积则 72.3 / 0.59G。梯次同时变化非线性、深度卷积和容量，不能把增量归给一个成分，也不能把 FLOPs 当端到端 latency。

### [Fused Depthwise Tiling](https://arxiv.org/html/2303.17878v1)

v1 §§3–5 / Table 2：在可沿深度分块和规约的子图上，把选择路径、buffer 生存期和互斥布局交给编译器共同排。量化 8-bit、RV32GC 生成配置中，KWS RAM 从 65.6 到 53.7 kB，按最终图统计 MAC 不变；另一小图 FFMT 比 FDT 节省更多，二者不是单向替代。RAM 从二进制段统计，MAC 是静态估计，搜索本身付费，没有实机 wall clock。Ch49 的整图布局和重算/存储分账已覆盖。

### [ProcedureVRL](https://arxiv.org/html/2303.17839v1)

v1 §§3、4.4 / Tables 4–5：用现有视频–文字特征的匹配作软标签，再另学相邻步骤及不同可能顺序。COIN 零样本步骤分类匹配-only 13.7% 对时序建模 16.6%；预测表的单次近似 11.33 对随机样本期望 11.34，14.73 的 oracle 需要知道真后续，不是可用模型。伪标签、时序资料和多次解码的费用未消失，不证明更好地物理执行。

### [Paprika](https://arxiv.org/html/2303.18230v1)

v1 §§3.2–3.3、4.4.1 / Table 1：以说明文本和视频挖掘作步骤图，再分别派生节点、任务、任务内覆盖和邻域监督。用 MLP 下游头时两跳邻域比一跳更好，换 Transformer 后在部分任务接近或反退；更多 HowTo100M 任务标签还会恶化较弱对齐产生的 TCL 标签。因候选图和解码器限制，不把额外监督当发现了真实步骤、已知顺序因果或控制策略。

### [3D-aware Image Generation using 2D Diffusion Models](https://arxiv.org/html/2303.17905v1)

v1 §§3.2、4.1–4.3、5.4 / Table 3：借单图伪深度和重投影造训练对，第一视角无条件生成，再逐步按已成视图条件补洞。SDIP Dog 在 27 视图、yaw 70° 切片，完整 / 去纹理侵蚀 / 去 blur 的 FID 为 23.1/26.8/31.6；这是图像质量反例而不是真实相机几何验证。融合渲染发生在已离线生成 27 视图之后，不把渲染速度视为整链速度或任意视角保真。

### [Multi-Plane Features](https://arxiv.org/html/2303.18139v1)

v1 §§3.2–3.3、4 / Tables 1、3：平面深度编码和投影按视角显式分开，跨深度/视图特征由 renderer 消费。Spaces 12 视图的 MPFER-64 与 DeepView 在 PSNR 恰同为 34.23，SSIM 不同；4 视图的大基线条件为 31.57 对 31.00，不同耗费和训练权重均保留。LLFF-N 低噪声新视图并非领先，高噪声优势属于受测合成噪声；不把一张好图当场景几何正确或真实噪声全面通过。

### [Selective Knowledge Distillation](https://arxiv.org/html/2303.17910v1)

v1 §§3、4.1–4.4：先让 NAT 选择器判真实译文是否太难，再替换一部分教师输出，并随训练改变暴露比例。在 WMT14 En–De 的固定阈值切片，5% 蒸馏已有约 +2.4 BLEU；约 1M 句对的对齐代理也显示被替换的原样本更复杂。教师/选择器训练、额外选数据和课表权重影响整费；对齐熵和 BLEU 不验证开放文本全部语义或跨语种同收益。

### [UKP-SQuARE v3](https://arxiv.org/html/2303.18120v1)

v1 §§4.1–4.4 / Table 1：TWEAC 只路由一个专家，MADE 先组合适配权重，MetaQA 推理后汇总多个答案。六个 MRQA 数据集、120 个问题、五个种子、每模型八核 AMD EPYC 的异步 API 中，MADE 82.20 F1 / 5.45 s，MetaQA 81.13 / 7.08 s，UnifiedQA 77.30 / 2.15 s。按模型复用评价格式和并行资源是不同代价，表不等价于所有模型的训练工时、任意负载单请求/尾部延迟或正确性保证。

### [Object-centric Semantic-Spatial Reasoning](https://arxiv.org/html/2303.17919v1)

v1 §§3.1–3.3、4 / Table 1：所用普通物体的相关掩码由第一阶段提供，后段才定义 pick/place 输出。1,000 训练示范的模拟 seen/unseen 中，真分割掩码 0.36/0.14、模型分割 0.30/0.11、oracle 相关性 0.90/0.59。100k 样本处没有相同预算的原 CLIPort，不能用不同训练量解释收益。先保分割与语义选择的跨模块失败，不由有限模拟授实机安全。

### [Diffusion Action Segmentation](https://arxiv.org/html/2303.17959v1)

v1 §§4–5.5：编码器把视频特征给带时间步的标签去噪器，在 50Salads 的所示步数实验从 1 到 25 步，分段综合 66.6→87.4，逐帧 accuracy 88.6→88.9；100 步综合只到 87.7。50Salads 另有 encoder 特征位置、边界和平滑损失的对照；没有固定同预算的通用非扩散迭代控制，不把所有分段增益归因于扩散目标，也不将预提取特征或 offline 指标换成在线动作许可。

### [Simple Open Domain Generalization](https://arxiv.org/html/2303.18031v1)

v1 §§3–4.3 / Tables 8、10：同 open-domain 评估分别使用已知类准确率与兼顾未知类的 H-score。Office-Home 的 EDir-CORAL 对 DAML 平均 H 53.96/53.72、A100 80GB 每 epoch 18.46/32.96 s；差值未作跨负载显著性证明，简单 CORAL 本身在 PACS H 为 52.79 对 DAML 55.46。扩展含 ensemble/mixup 等成本，要另算搜索和全部 epoch，不能按一项指标签通用优胜。

### [Dojo v4](https://arxiv.org/html/2203.00806v4#S5.SS1)

[v3 Appendix F/Figs. 8–9](https://arxiv.org/html/2203.00806v3#Sx6)已有 astronaut 自由浮动、0.001–0.1 s 步长、1 s 施加输入与 100 s 观测；图注对所测量的机器精度概括过宽。v4 §V-A/Fig. 7 订正为线动量和角动量到机器精度、能量为随步长缩小而缩小的有界振荡。关掉重力且无接触、弹簧和阻尼是该试验前提；仅订正精度断言，不报告新实验、性能或部署保证。

### [MixMAE v4](https://arxiv.org/html/2205.13137v4#S6)

[v3](https://arxiv.org/html/2205.13137v3)已有用其他图的 token 填充和分别重建。v4 Table 9 的同 75% 对照，四图填充 84.8 top-1/49.9 mIoU，两图加 `[MASK]` 84.4/49.0；五图 80% 为 84.5/49.5。限同表 Swin-B/W14 课表，遮蔽率相同不等于输入构成、解码目标数或全训练成本相同。

### [How Much Data Are Augmentations Worth? v2](https://arxiv.org/html/2210.06441v2#A6.F28)

[v1 §§3–5、附录 A–C](https://arxiv.org/html/2210.06441v1)已有 CINIC-10/CIFAR 对照，不含这一 ImageNet/ResNet-50 试验。v2 Appendix F/Fig. 28 在 65,536 步 LAMB 协议下比较中心裁剪、随机缩放裁剪加翻转，以及后者叠加 TrivialAug；验证裁剪相同。左图实线是观测范围内的拟合而非原始观测值，虚线是外推；右图的等效额外样本由拟合曲线换算，不是另做同体量训练。仅报告固定配方上新增的证据范围，不能推广拟合函数、样本折扣或大模型语料复用结论。

### [MetaPrompt v2](https://arxiv.org/html/2212.04196v2)

[v1](https://arxiv.org/html/2212.04196v1)已有双模态、非对称对比及 episode。v2 §§IV–V 的同表 base/new 衡量加 MaPLe 与分项，11 数据集平均 H 79.09 对 78.55，但逐项有 96.26 对 96.58 的反侧。作者自身旧新版行也变了；不跨版拼接对照，不拿均值把增量归给单一支路。

### [StyleDomain v2](https://arxiv.org/html/2212.10229v2)

[v1](https://arxiv.org/html/2212.10229v1)已有 StyleSpace 方向和扩展空间。v2 Table 3 的相同 12 个 one-shot 域上，将幅值较小的 80% 坐标置零后，dense/sparse 各 6.0k/1.2k 参数，质量 0.644/0.638、多样性 0.298/0.299；完整 DiFa 的 0.734/0.215 是另一质量与多样性取舍。增量参数变少既不压缩整个 StyleGAN2，也不证明执行加速。

### [STEPs v2](https://arxiv.org/html/2301.00794v2)

[v1](https://arxiv.org/html/2301.00794v1)用 LSTM 与固定时间邻域。v2 §§3–4 换两层 Transformer，也按预提取帧特征放宽正例，避免把部分远时重复步骤记作负例；同 v2 的 MC2→BMC2 分项 F1 34.2→36.4、IoU 16.6→18.0，不是跨版骨干的单变量比较。结果依赖特征距离及同视频协议，扩大邻域也可能误合相似步骤。

## 5. 缺口与下一步

- 本窗终态保留项：未恢复的同期机构目录只在找到对应日期的第一方目录、带原日正文或精确正式发布原件时定点重开 §2 该行，不用于正面证据、Books 或无遗漏断言。暂停来源只在用户解除后重开。

## 6. 复核

复核者：主协调，非本日报及书稿作者

结论：通过

[整日独立复核](../_sources/daily-20230404/FINAL_INDEPENDENT.md)核实原榜日期及三栏、逐项核对 33 个候选家族、回读四处 Books 实际写入，并对 DATUM、VC-1、CDDP 等具名排除和机构档案限制做定点复查。Dojo 仅保纠错，数据增强保新增 ImageNet 证据，CDDP 不重列。已抽检的排除不等全榜逐项审阅。
