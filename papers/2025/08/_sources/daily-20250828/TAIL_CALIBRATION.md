# 08-28 · 作者主题补查与具名版差

窗口仅 2025-08-27 BJT。输入为 [官方公告原榜](https://web.archive.org/web/20250827120057id_/https://arxiv.org/list/cs/new)（本机 `/tmp/asd-0828-cs.html`）。按官方 HTML 的榜段、榜位和 abs ID 用 Nokogiri 复算：442 New、46 Cross、319 Replacement，共 807 个不同 ID；2,426,539 bytes，SHA-256 `cae66776480d84f831a3ebfd8b836aea7610f7fb32101122a57217ca4410059e`。快照和提交戳不作为逐篇公开时刻。

## 首批交接

保持 [CALIBRATION 首批](CALIBRATION.md) 原八项和两项代表排除；作者复取原榜完整题摘，八项身份、#75 和 #230 与记录匹配，不代独立准入。不在准入前读取该批通常证据。#167 的早版定点核验见下。

## 主题补查可校准项

按模型训练/推理及工具代理三条主题路由，补看 New/Cross 的相关标题及边界词（state/serving、GPU/collective、reward/budget、process judge 等）；完整题摘实读的是下表及列出的边界样本。不是 488 条全文或逐篇排除清单。以下都是提议，不先录入日报 §3。

| 榜位、精确原件 | 待独立判断的差额与必要证据边界 |
| --- | --- |
| #12 [Murakkab v1](https://arxiv.org/abs/2508.18298v1) | 声明的 workflow 不绑定模型和硬件，运行时按 profiling 在 SLO 下更换配置。只有端到端测量及同质量约束对照能区分跨层配置选择和已有云调度；不取自主工具工作流细节。 |
| #110 [Managing Multi Instance GPUs v1](https://arxiv.org/abs/2508.18556v1) | 区分物理切分、重配费用和重启恢复。只核模型/LLM 的配平实验，通用负载最大倍率不能代这里的结果；也与 #363 同卡共置、资源隔离分开。 |
| #117 [Strata v1](https://arxiv.org/abs/2508.18572v1) | GPU 与 CPU 的 KV 布局可不同；I/O 粒度和加载时延同时改变批调度。核非命中及短上下文反侧、硬件/拷贝口径、TTFT 与端到端账。作者目录所链 [HiCache Blog](https://www.lmsys.org/blog/2025-09-10-sglang-hicache/)在后窗，不用它或后来的会议论文倒灌 v1。 |
| #124 [RhymeRL v1](https://arxiv.org/abs/2508.18588v1) | 前轮 rollout 可被当前策略验证后作草稿，也可给调度提供长度代理，但两个历史复用有不同的陈旧性和失败成本。核拒后退路、等训练预算、尾部泡沫及训练结果，摘要中的生产自述不当独立实证。 |
| #133 [Task-Stratified PTQ v1](https://arxiv.org/abs/2508.18609v1) | 同压缩策略对记忆与利用可能敏感性不同；有效位宽、分组、校准集和模型大小需要同任务分层。核分类代理、留出条件和硬件收益是否未测，不当作跨模型定律。 |
| #222 [Abstention Failures v1](https://arxiv.org/abs/2508.18760v1) | 识别题目缺条件与最终正确拒答是不同观测器。只取良性配平的可答／不可答、误拒与原任务准确率；不从内部代理推模型真有某种状态，不取不必要干预细节。 |
| #228 [ThinkDial v1](https://arxiv.org/abs/2508.18773v1) | 档位作为训练条件与测试时硬截断的决策不同；核实际 token 分布、同任务质量反侧与 OOD，和 gpt-oss 的发布身份不合并。 |
| #265 [ClusterFusion v1](https://arxiv.org/abs/2508.18850v1) | CTA cluster 内 collective 可保部分中间态在片上，改变 decode 算子融合边界。核 H100、融合前后 HBM 与执行资源边界，以及端到端结果是否与局部 kernel 同设。 |
| #324 [Edge MoE expert scheduling v1](https://arxiv.org/abs/2508.18983v1) | 用已有驻留专家替代低重要性非驻留专家，是近似路由而非无损 offload。核选择资格、代价和质量尾部、实际内存/传输边界，不把平均准确率当每请求等价。 |
| #370 [APT-LLM v1](https://arxiv.org/abs/2508.19087v1) | 活跃位宽、位级重组与 Tensor Core 的实际消费分开；核对照精度、各 GPU 的支持条件，分 kernel 和端到端。[同题 IEEE](https://doi.org/10.1109/TCAD.2025.3604321)明确正式发表 08-29，期卷为 2026-04，两者不改 v1 的 08-27 榜归属。 |
| #422 [Understanding Tool-Integrated Reasoning v1](https://arxiv.org/abs/2508.19201v1) | 只取良性数学台架与理论的资源假设，支持扩展不等同于真实成功率，pass@k、生成及外部执行预算分别核；不引入可执行攻击或其它自主工作流。 |
| #434 [StepWiser v1](https://arxiv.org/abs/2508.19229v1) | 生成式过程 judge 与分类判别的边界：评等步判断之外，核相同搜索预算及 judge 自身生成费；不能用解释长度替有效性。 |
| #483 Cross [Fading memory and echo states v1](https://arxiv.org/abs/2508.19145v1) | 待判断是否有可迁移的状态／输入遗忘条件或严格反例。若仅术语综述、特定递归动力系统不能映射现有状态 contract，不强收。 |

普通代表（已读榜上完整题摘）：New #1 提出三条待检训练假设，题摘没有配平实证；#27 是两套情感分析任务的图融合，没给通用多模态接口或对照；#199 是边缘 Agent/6G 综述，案例不形成新运行时设计。#75（异常检测）和 #230（中文语法纠错）保持首批范围反退。Cross #459 保留冻结编码器反而不占优的事实，但只是临床域 ResNet 表征实验，不向基础模型外推；#475 以 RNN 的现有注意力在金融回测比较，不提供通用注意力失败边界。其余普通组合或领域样本只按分层，不把宽榜排剩条目变成队列。安全标题 #32、#162 不取攻击机制、模型训练或复现内容；#153 如继续，仅先判断能否分离同设的良性效用及防御评价，尚不作结论。

## 具名修订与早版

- New #167：东北大学作者单位 [2025-07-11 录用条目](https://www.nlp.ecei.tohoku.ac.jp/news-release/13417/)确有同题同作者，但只链接 Workshop 而非附正文。该 [Workshop 主页](https://sites.google.com/view/ai4mathworkshopicml2025/)和 [OpenReview 公开组](https://openreview.net/group?id=ICML.cc%2F2025%2FWorkshop%2FAI4MATH)未定位到同题公开稿链接。作者 [GitHub 仓元数据](https://api.github.com/repos/rioyokotalab/optimal-sparsity)的创建字段为 `2025-08-26T16:13:13Z`（08-27 BJT），只证仓身份，不能补更早正文或证明仓首公。保留早版信号与当天 arXiv 事件，待独立确认归属；不把会议日期填成首次发表。
- Replacement #501 [2309.01377v2](https://arxiv.org/abs/2309.01377v2)、#502 [2309.11715v4](https://arxiv.org/abs/2309.11715v4)：原榜两条写需大改重传，精确 abs 家族页分别显式撤回、无对应 PDF。关闭本窗精确版，不评分、不找旧版回填。
- Replacement #504 [2310.10766v4](https://arxiv.org/abs/2310.10766v4)：当窗条目是 Sobolev 函数空间的近似率，原榜有管理员文本重叠提示；08-31 提交的 v5 不是本窗。只保标注、理论范围和同题线索，不作大模型训练纠错、不深读全部版本。
- Replacement #629 [2505.00039v3](https://arxiv.org/html/2505.00039v3#S3.SS6)→[v4](https://arxiv.org/html/2505.00039v4#S4.SS4)：v3 已有按时间版本、组件与层级先限范围再比较相似度；本窗 v4 §4 新增单域定性案例、年度多版本的显式默认选最后可用快照、所用策略披露和三种查询计划位置。对照是现行文本平索引，未证同一历史多版本平索引的反侧，也没验证大量查询正确率或时延。待独立裁定新增选择是否足以作窄重要修订，不做新家族或重评全论文。
- 声明路由：原榜 Comments 用撤回／大改／勘误／重要实验等同义词发现 #501/#502/#504/#629；Cross #460 明说更正脚注排版、图尺寸及致谢，且为天文目录文献计量，不触发本项目深入。这不是对全部 Replacement 的潜在差分保证。

## 2026-11-24 作者补查及复核切片

复用上文 SHA-256 一致的公告原件。将 New/Cross #1–488 的题名和完整分类字段（含次分类）配对，按下列主题作第二次有界检索；#489–807 只看 Comments 的撤回、勘误、文本重叠、重要修订线索和上述具名对象。四路共 34 个不同题名线索，不是 34 篇已读题摘、候选或排除。这里只对下列新增具名条目实读原榜完整题摘；上表 13 条及其原有筛选理由继续复用。无需循题名扩读普通领域命中，也不扫描下一日。

| 分类与题名线索 | 命中 | 本次实际新增题摘及判断 |
| --- | ---: | --- |
| `cs.CL/LG/AI`：reasoning budget、test-time、rollout、process reward、MoE、quantization、language model 与 training/reasoning/alignment、distillation、abstention | 7 | [#152 TBYS](https://arxiv.org/abs/2508.18648v1)：推理步骤间动态插入生成的提示，与 #228 的预算档位训练不同；先不入表，只有在同 token/调用预算下能分离动态插入与附加算力时才改变设计判断。 |
| `cs.DC/AR/PL/OS/PF`：LLM、language model、GPU、Tensor Core、attention、accelerator、kernel、cluster、neural network、inference | 10 | [#367 FLUX](https://arxiv.org/abs/2508.19078v1)：保留提议；在客户端内存约束下用局部分布选择和重分配专家训练角色，不是单纯低比特加载。需固定质量目标及参与条件再看用时，区分量化 profiling、合并与角色选择的收益；不引用摘要最大倍率当已核证据。 |
| `cs.CV/RO`：world model、VLA、video generation/diffusion、multimodal/vision-language foundation、language 或 reasoning、embodied/robotics foundation | 6 | [#138 Wan-S2V](https://arxiv.org/abs/2508.18621v1) 先拆日期事件，见[机构证据](INSTITUTION_EVIDENCE.md#wan-s2v-拆分论文公告模型制品和厂商新闻)；[#218 HOI evaluation](https://arxiv.org/abs/2508.18753v1) 保留提议，单标签精确匹配可能罚合理解释，改用消歧后的多选也可能降低难度，须看两类模型是否同候选与同口径；[#327 GRAS](https://arxiv.org/abs/2508.18989v1) 保留提议，具体差额是同图同语义问句改写的测量稳定性，不按新增人口分组或单个分数准入。 |
| `cs.IR/MA/CL/AI`：retrieval-augmented、RAG、agent memory、multi-agent、tool-integrated/augmented、agent serving/workflow、agentic system | 11 | [#26 KAIROS](https://arxiv.org/abs/2508.18321v1) 保留提议，只核普通测验聚合和同设的性能／从众反侧；[#214 ChronoRAG](https://arxiv.org/abs/2508.18748v1) 先不入表，题摘仅给单一叙事 QA 上的段落重组和时序联合收益，既不证在等上下文结构下排序的独立贡献，也不是 #629 的历史版本资格；[#239 LaTeXTrans](https://arxiv.org/abs/2508.18791v1)、[#300 RAG 合成数据](https://arxiv.org/abs/2508.18929v1) 暂不准入，分别是特定格式的翻译分工、聚类／遮盖／生成组合，未从题摘分离可迁移机制，不认定隐私保障。 |

- 安全信号：#32、#153、#155、#162、#245 只交接榜位与范围边界，不录攻击机制、实现或执行步骤；若材料不能分离良性或防御性对照，则不转正文审阅。重复版信号新增 #637，实际版差见[作者证据](EVIDENCE.md#637-neural-chunking-v2-版差)；#774 的重叠标注属流体数值法，不涉本项目机制。需要独立逐项确认具名信号，普通排除仍按来源与理由抽样。
- 下一可验收切片：先复核已有九项 Evidence，再按机制受影响面处理 #117/#124/#265/#370（执行与资源），#143/#437 的多模态证据已在首批，不重复读；后批的 #138 日期和 #637 版差有定点原件可核。其余上表与原 13 项仍是后批准入工作，不把题摘或优先级写成标准审阅完成。

以上是 Newton 签收前的作者停点。现以 [独立准入](INDEPENDENT_TAIL_20261124.md) 为后批结果：19 篇已进日报 §3/4 并完成作者证据；#152 与 #214 的作者初判由回执中的具体费用／窗口反侧改判。#138 日窗归属按[前窗公开正文证据](INDEPENDENT_SOURCES_20261124.md)关闭，#637 窄重要修订单列，不动原候选。证据复核仍按日报 §6 分阶段记录。
