# 2023-07-14：非作者局部准入校准

复核线程 `01a29bc9-7c6c-7493-a400-9378388a720c`，非报告作者、非 Books 写入者。限 [DISCOVERY](DISCOVERY.md) 当前有正文证据的首批和具名续项，不代日级验收。窗口为北京时间 2023-07-13。复算 [窗内公告](https://web.archive.org/web/20230713150315id_/https://arxiv.org/list/cs/new)的 602 事件槽、601 个不同 ID，仅逐锚核本次具名项，不遍历宽榜；不以提交日当公告日或调用 Catchup。

## 首批四项

**4/4 准入；前三项维持 7 分，Fair-Speech 维持 5 分。** 只确认设计差额和证据上限；尚未决定 Ch48/Ch79/Ch23 是否必须写入，也非独立 PRE。

| 项目 | 准入和拟分 | 必须保留的证据边界 |
| --- | --- | --- |
| [#161 PPD v1](https://arxiv.org/html/2307.05908v1#S3) | `2+2+3=7`。同一 target 的中间预测用于并发预跑下一 token 的前段，当前 token 仍由完整 target 的 argmax 提交；改变的是互斥分支的工作与串行关键路径。候选 owner `INFER-SPECULATIVE-DECODING`（Ch48）。 | [v1 §4](https://arxiv.org/html/2307.05908v1#S4) Table 1 实测的是 Vicuna-13B 中间 top-k 命中，不是部署速度；§4.3 正文写第 15 层而表首列第 10 层，不混用，只取明确一致的第 20 层。Fig. 2 是基于近似同层时长及命中独立性的估算，另付并行分支、同步与搬运。只论相同 greedy 提交，不授任意随机解码等价或生产 SLO。 |
| [#264 SayPlan v1](https://arxiv.org/html/2307.06135v1#S4) | `2+2+3=7`。分层子图控制任务可见状态；独立路径求解与状态/动作前置条件检查分开，失败反馈能重规划而不等于执行。候选 owner `AGENT-PLANNING`（Ch79）；真机控制另属执行层。 | [v1 §5.2](https://arxiv.org/html/2307.06135v1#S5.SS2) Table 4 是预建静态图上的 correctness/executability，不是机器人完成率。附录 G 确有少量真机演示，不说完全没有实机；也不把示例升为成功率。五轮限制后仍有 6.67% 的 hallucinated-node 错误，动态环境、构图/感知及执行边界未闭。 |
| [#315 NaViT v1](https://arxiv.org/html/2307.06304v1#S2) | `2+2+3=7`。在固定 token 槽内装多个样本，跨样本 attention 与每样本 pooling 分别隔离，保样本的尺寸/位置与下游读出身份。候选 owner `MULTIMODAL-REPRESENTATION`（Ch23）。 | 掩码保证读写隔离，不自行降低 dense kernel 的工作量。对比学习按样本池化，填充不进入实际对比人口；只验证受测训练与消费者。匹配算量下的收益与可变分辨率、每步样本数和 token dropping 有关，不全归 mask，不承诺任何硬件或分辨率的吞吐。 |
| [Meta Fair-Speech 数据制品](https://ai.meta.com/datasets/speech-fairness-dataset/) | `2+1+2=5`。按自报分组和任务提供可独立核的转录评估资产，避免整体 WER 掩盖切片。建议仅报告，与 `PLATFORM-EVALUATION-SYSTEM`（Ch66）现有协议比对，不预设书稿修改。 | [07-13 发布博文](https://ai.meta.com/blog/improving-fairness-and-robustness-in-speech-recognition/)与数据卡证明当窗数据事件，593 位美国受试者、26,471 条、七类语音助手任务。博文模型实验另有 867 人/48,000 条，六月聚类论文和数据卡链接的 [2024 数据论文](https://arxiv.org/abs/2408.12734v1)都不是本窗新论文或该人口性能。只验范围、转录和评估支持，不据此签整体代表性、隐私或公平改善。 |

## 后批已读的六个 New

只核 [作者已读线索](DISCOVERY.md#后批已读线索)中这六项，四项建议准入、两项当前不准入；未领其余仅列榜号或仍由作者调查的项。六个 ID 均回窗内 New 锚，不用 v2 或提交日覆盖确版公告。

| 项目 | 具名判定与证据 |
| --- | --- |
| [#90 MoP-CLIP v1](https://arxiv.org/html/2307.05707v1) | **入，`2+1+2=5`。** §3 的已见域单路/未见域多 prompt 与 Table 4 的路由/合并对照使 OOD 收益可被反验，而非直接用 domain distance 当可信度。Table 2 的 DomainNet 88.54/88.65 是 seen AA，82.02/76.79 是 unseen CA；Table 4 某纯合并组 OOD 更高却明显伤 ID，不声称混合处处最优或支持开放集拒答。 |
| [#165 PGT v1](https://arxiv.org/pdf/2307.05915v1) | **不入当窗确版。** 第 5–9 页分阶段提出合成监督、偏好更新和回答置信度，但没有任务结果或匹配对照独立验三者，概率读数也未给实际校准结果。本结论不以关键词或未开源排除；要改变处置须有同任务受控证据或可独立确证的新机制，不提前采用 v2。 |
| [#210 ViT 微调不变性 v1](https://arxiv.org/html/2307.06006v1#S3) | **入，`2+1+2=5`。** §3.1–3.3 调换 STIR 参考模型，区分取得和丢失的不变性；图 1–4 对高 CKA、不同预训和分类/重建任务给出分责证据。层映射只是该探针下的统计对应，不是物理搬运、功能等价或任意 LLM 的因果层位。 |
| [#279 Self-Adaptive LLM-Agent v1](https://arxiv.org/html/2307.06187v1) | **不入。** IV–V 只在买卖模拟把 LLM 接到 MAPE-K；非共享模型与人介入仍是未来工作，没有对原控制器或不同决策边界给出可判别实证。不采共享账号推出共享决策状态的推断。 |
| [#303 SeDID v1](https://arxiv.org/html/2307.06272v1#S4) | **入，`2+1+2=5`，仅防御评价。** §4.4–4.5/Table 2 有指定 DDPM/数据的人群内检测对照，比把参照依赖隐去的通用真伪说法更可检验。Table 1 是既有比较方法的分档结果，Table 3 仅列模型/数据，不并为跨生成器结果。AUC、阈值下 ACC 与独立跨来源校准分开；不读或转述任何规避/攻击细节，不采用特定门槛或泛化保证。 |
| [#310 Instruction Mining v1](https://arxiv.org/html/2307.06290v1#S4) | **入，`2+2+2=6`，修正证据标签。** Table 3 是多变量 OLS/逐步回归系数、显著性和拟合指标，不是单变量相关系数；后者见 Fig. 2。§4.3/Table 4 在另一个候选语料上做实际 LLaMA-7B 微调，仍用同一评价集，且有随机子集胜过部分细档子集；保留跨池局部证据，不称通用逐样本真值或普适排序。 |

## 五个精确 Replace

核原榜五个 Replace 位置、父子版及受影响的证据；推荐两个重要修订（不重复给家族打分），三项不重收。

| 项目 | 具名判定与证据 |
| --- | --- |
| [#435 Contrastive Decoding v2](https://arxiv.org/html/2210.15097v2#A8) | **改判入：新增兼容边界，不重收整篇。** [v1](https://arxiv.org/html/2210.15097v1)无 GPT-J 实验；[v2 Appendix H](https://arxiv.org/html/2210.15097v2#A8)实增 GPT-J expert 和 GPT-2 small amateur、不同模型家族但共享 tokenizer 的存在例。不是跨 tokenizer，也不以不同模型预算/来源宣称同条件优胜。原搜索/采样已有，父版 §7.3/App. C 对新版 §7.3/App. K；v2 App. C 是 distinguishability 解释，不是搜索采样消融。App. E 仅伦理风险边界，不取风险操作或安全保证。 |
| [#510 DataComp v3](https://arxiv.org/html/2304.14108v3#A12) | **入：重要评价修订。** v2 已有固定协议和延长训练步数试验，也已有去重，均不重收。v3 Appendix L 新 Table 10/11：中档 4096→8192 样本批及同 MAC 时 ViT-B/32→ConvNeXt，配对原过滤器的排序；ImageNet/38 项均值的秩相关各为 0.96/0.98 和 1.00/0.87，所测排序相对稳定但不恒等，不外推无限规模/架构。 |
| [#557 指令鲁棒性 v2](https://arxiv.org/pdf/2306.11270v2) | **不重收。** 同看 [v1 PDF](https://arxiv.org/pdf/2306.11270v1) 的 held-out 实验和软前缀 Table 6；相同的对照与部署限制已存在，新增链接不是新机制或新测试。用 PDF 确版表号，HTML 转换同名表布局可能移位；复用 06-22 原审，不讨论攻击或规避。 |
| [#577 Distilled Pruning v2](https://arxiv.org/pdf/2307.03364v2) | **不重收。** [v1 PDF](https://arxiv.org/pdf/2307.03364v1)和 v2 去版本页眉、规范空白后，v2 的可提取正文至末尾一致；父版余段是 Appendix C 投稿 checklist，核心限制和图文方法不是新发现。没有据文字比较声称二进制或渲染逐字节一致。 |
| [#590 VampNet v2](https://arxiv.org/pdf/2307.04686v2) | **不重收，纠正署名措辞。** [v1 摘要页](https://arxiv.org/abs/2307.04686v1)和 v1 PDF 首页已列 Rithesh Kumar，v2 不是加入正文作者。用两份 PDF 去版本页眉后做定点文本差异：新增姓名在版权/推荐引文两处，主体方法与实验文字不变。保留署名勘正，不说技术变更。 |

只签上述局部准入和版差；不代后批其它事项、完整机构来源或整日报验收。[Ch48/Ch23 独立 PRE](BOOKS_PRE_REVIEW.md#重交稿-pre-通过)与 Ch79 的不写判断另记，实际 Books 写后须独立核落盘。
