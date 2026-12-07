# 08-22 Daily：具名后批准入、修订与分层排除

仅 2025-08-21 BJT。非作者任务：校准拟收和代表排除，查下一节需要决定的具体日期/原件，不复读首批准入或通扫公告。这里不是已入选清单，更不是证据签字。

[非作者准入](INDEPENDENT_TAIL_ENTRY_20261123.md)已落实 12 New、#441 及两项重要修订；[作者实际证据](EVIDENCE_TAIL_01.md)与日报 §3/4 已更新。非作者实际证据复核尚未写回。

## 主题路由与实际停止

在[本窗 CS 公告正文](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new)以 New #1–405 和 Cross #406–448 作标题路由，先做贴近 ROADMAP 的运行、训练、评价、生成主题，再补同义表达和实际相关标题。具体四组中：运行/低精度（GPU、kernel、compiler、accelerator、scheduling、latency、throughput、KV、quantization、speculative 等）16；训练（post-training、GRPO/RLHF、reward model、pretraining、fine-tuning、MoE、long-context 等）15；Agent/检索（RAG、agentic、tool use、function calling、MCP、multi-agent 等）20；生成（diffusion、flow matching、world model、foundation model、VLA、autoregressive、tokenizer、SSM 等）30。四组合并后 73 个标题命中（含越界和一般题材），不等已读题摘或候选。另定点补题名未用同词但涉及调度、VLA、生成和语言边界的位置，例如 #62、#83、#135、#267、#395、Cross #441；首批已校准项不再重复。下一节只列实际回读后会影响判断的材料。

安全隔离：#139/#160 等有明显网络滥用或复现信号的条目，以及具体危险生物技术、武器和相关临床实现，不开必要域以外正文，不给出实现、数据、目标或操作。按主题与安全边界隔离不是已对风险方法作证，也不称全部主题安全通过。

## New：拟收或有日期复核条件

| 公告位置及原件 | 拟分与具体选择 | 独立核点 |
| --- | --- | --- |
| #5 [FinAgentBench v1](https://arxiv.org/abs/2508.14052v1) | 2+1+2=5。分开选文种和定位关键 passage，而非只看一个金融问答命中率。 | Ch66/Ch76 owner 按评估分母决定；是否有同候选真实解耦对照，数据承诺不证明可复验，不采金融建议。 |
| #28 [PersRM-R1 v1](https://arxiv.org/abs/2508.14076v1) | 2+1+2=5。少量个人示例先用于识别偏好因素，合成训练和两阶段奖励模型替代人口总体偏好。 | 08-12 是提交，本窗 New；核人物/偏好或领域分离、同大小基线、合成与真实偏好。若只拟合同人口，不提升主张。 |
| #62 [SimGenHOI v1](https://arxiv.org/abs/2508.14120v1) | 2+2+2=6。稀疏关键动作生成与真实动力仿真中的跟踪/接触控制分责，两个角色互相微调。 | Ch26，核基线共变、仿真接触失败、实际硬件是否测试；不当部署动作保证。 |
| #213 [FOCUS v1](https://arxiv.org/abs/2508.14437v1) | 2+1+2=5。把频带条件加在输入复原，不等重新更新下游感知参数；受测 dense prediction 区分这两类选择。 | A/B 单独检查频带先验、额外采样和拟标签费用，三数据集 15 种 corruption 不能当全部域、质量或部署结论。 |
| #227 [Ouroboros v1](https://arxiv.org/abs/2508.14461v1) | 2+2+2=6。两个单步网络把前向渲染与反演互相约束，避免把独立提升当往返一致。 | 查同分辨率/步数、真几何与自洽、视频缺逐帧/整段反例；ICCV 接收不自动证明较早公开，有具名档案才改日期。 |
| #235 [Vivid-VR v1](https://arxiv.org/abs/2508.14483v1) | 2+1+2=5。恢复输入的降质信息过滤与冻结生成知识/条件读取是不同干预，功能边界是恢复而非任意身份处理。 | 仅非身份视频质量、时间一致、伪细节；核同强度/预算的保真和感知反侧，checkpoint 可取不冒首发。 |
| #243 [SATURN v1](https://arxiv.org/abs/2508.14502v1) | 2+1+2=5。场景图的显著度排序决定视觉 AR 的条件序列，冻结 encoder/codec，只适配 VAR。 | FID 的摘要单位可疑，不采用前查表；核排序 vs 图本身、同 backbone/数据和关系正确率，会议接收不是日期。 |
| #267 [Robust Inference Scheduling v1](https://arxiv.org/abs/2508.14544v1) | 2+2+2=6。由预测下界启动、运行时修订的长度区间策略 vs 上界预留，可能改变内存与总时延取舍。 | Ch56，核区间是否必须覆盖、竞争参照与不可比 SLO，只用 v1 定理/数值模拟，不借 v2。 |
| #307 [Collaborative Coordination v1](https://arxiv.org/abs/2508.14635v1) | 2+1+2=5。共享图任务把冲突/重复和时效与目标达成分开，能暴露局部成功掩盖的协调成本。 | 仅良性的代理评价，不拿模拟救援当现实控制；核 Agent 可见状态、通信和预算，比较朴素协作/其他基线。 |
| #372 [Source-Guided Flow Matching v1](https://arxiv.org/abs/2508.14807v1) | 3+2+2=7。引导可搬到源分布采样而保持预训练向量场，改变何处支付条件引导费用。 | 核目标密度和传输假设、近似误差及真实采样成本；只取普通图像／合成二维读数，不延伸危险领域。 |
| #375 [Tinker v1](https://arxiv.org/abs/2508.14811v1) | 2+2+2=6。先做一致编辑、再用视频先验补视图，替代每场景优化；检验两阶段成本与几何/视觉一致。 | 只普通物体或场景，核真实几何独立证据与主观相似；同作者项目页只作定点早公开比较。 |
| #395 [Squeezed Diffusion v1](https://arxiv.org/abs/2508.14871v1) | 2+1+2=5。数据主分量扰动与保持其他方向或反向补偿不同；有限反例是减小主方向噪声非总有益。 | 只普通生成统计，不采身份用途或 v2；核相同架构训练/采样、随机性与 FID/P/R 不可互换。 |

## Cross：范围与时间不混用

- #406 [RAG-Boost v1](https://arxiv.org/abs/2508.14048v1)，拟 2+1+2=5：让部分 ASR 假设以音频/文字记忆做在线检索，更改检索触发与分母；核误差、检索开销和是否只是下游 LLM 重排。08-05 是提交字段，[ISCA 作者同稿](https://www.isca-archive.org/mlcslm_2025/wang25_mlcslm.html)不显示可精确钉早的公开时刻；eess.AS 的档案可用性仅返回下述近档。如原分类或作者能证更早公开同核心，保当日 Cross 但不重计。暂不在日稿候选表。
- #441 [Context-Aware Memory v1](https://arxiv.org/abs/2508.14713v1)，拟 2+1+2=5，限段落状态和计算：把跨句状态更新与当前句条件分开，不能用音色延续/主观质量证明无限上下文。08-20 为提交；[后批日期组合](EVIDENCE_TAIL_01.md#两个-cross-的日期与采用边界)已收窄 arXiv 公告至 08-21 BJT。[ISCA 作者同稿](https://www.isca-archive.org/interspeech_2025/li25b_interspeech.html)仅同稿身份；[论文首页](https://www.isca-archive.org/interspeech_2025/li25b_interspeech.pdf)的 08-17～21 是会议范围，不是稿件上线日。只取非身份的普通语音连贯/成本，不取仿冒或应用操作。暂不在日稿候选表。
- [原分类 eess.AS 官方列表的精确日期档案查询](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Feess.AS%2Fnew&timestamp=20250821120000)只返回 08-15 10:28:08Z；不能替代本窗原分类公告，也不否定已实得的当日 CS Cross 事件。恢复条件只需具名原分类宣布或更早有日期的同稿，不再泛扫其他分类。

## Replacement：精确前后版与纠错/撤回

- #571 [v1 §3/A.4](https://arxiv.org/html/2505.15009v1) → [v2 §3/A.4](https://arxiv.org/html/2505.15009v2)，v2 提交 08-20 03:05:36Z，08-21 公告。定理 3.4 的零初始化反例与方向余弦结论仍在；v2 证明新增归纳条件覆盖非 trigger 后继位置，修正后继索引及两个输出向量项。Remark 3.5 删除 v1 的 Gaussian 随机初始化高概率顺延说法。**实质纠错，提不重复评分**；只影响精确反例的假设，不重采整个原稿或把后来的 v3 softmax 扩展算本窗。需非作者核实际证明影响、原家族落点与 Ch14 是否已有这条强推论。
- #580 [Critique-GRPO v4 §5.7](https://arxiv.org/html/2506.03106v4#S5.SS7) → [v5 §5.7](https://arxiv.org/html/2506.03106v5#S5.SS7)，v5 提交 08-20 09:10:05Z。表 6 的 w/o 与 w/ 下游平均仍是 43.95/47.08；v5 新增 R1-GRPO 41.18 行及“训练题 4 次都错”列，R1/无 shaping/有 shaping 依次 25.85%/16.83%/32.63%，提高下游并不等减少训练集持续失败。**实质新增对照，提不重复评分**；采用范围仅 Qwen2.5-7B-Base 所测配方，探索解释是作者假设，不能跨配置归因。需非作者核原家族/Ch33 处置。
- #586 [AtmosMJ v3 撤回](https://arxiv.org/abs/2506.09733v3)：共同作者未同意所报版本，题材属本次不展开的天气 AI；不采旧版、不审领域正文。
- #595 [Fragile/Robust v2 撤回](https://arxiv.org/abs/2506.23036v2)明确归属与重叠需审查，本窗不采该家族作结果，不用后来的现行版解撤。
- #662 [TASER v2 撤回](https://arxiv.org/abs/2508.13404v2)明确缺关键章节，v2 是撤回信息而不是新的表格系统实证；不取后来重报，保原始家族日期。

两项修订只做当日增量。原家族记录定点查到 [05-23 日报中的 v1（05-22 BJT）](../../../05/23/README.md#one-layer-transformers-are-provably-optimal-for-in-context-reasoning-and-distributional-association-learning-in-next-token-prediction-tasks)与 [06-05 日报中的 v1（06-04 BJT）](../../../06/05/README.md#critique-grpo-advancing-llm-reasoning-with-natural-language-and-numerical-feedback)，原分和归属不动。

## 代表排除、机构后批与重开

- #83 [文本分类能耗](https://arxiv.org/abs/2508.14170v1)：题摘真实对照对传统文本分类有用，不能用作大模型调度、KV 或同任务分布下的系统选择。#382 [协作学习概念稿](https://arxiv.org/abs/2508.14825v1)只有框架/构成，不是已验证的协同协议。#249 [个性化推荐索引](https://arxiv.org/abs/2508.14515v1)绑定用户行为和候选 item 排序，当前没有可比 LM 记忆/RAG 人口。#294 [点云动作识别](https://arxiv.org/abs/2508.14604v1)有 SSM 的特定扫描，不支持序列生成或世界状态转移。Cross #412 [领域模型](https://arxiv.org/abs/2508.14112v1)为太阳预测主线；#448 [认知观察](https://arxiv.org/abs/2508.14869v1)不产生已验证的推理或 Agent 接口。首批 #18/#135 的有效独立排除复用。
- #137 [Pixels2Play v1 §IV-A/B](https://arxiv.org/html/2508.14295v1#S4)：跨游戏主要是定性展示，但良性数据消融确实存在；相同留出标签集的 Limited-Label 与 Imputed-Label 最佳困惑度为 1.40 与 1.08，不是闭环成功率。排除依据是 [IEEE Xplore 11114171](https://ieeexplore.ieee.org/document/11114171/)同题、同作者、同核心摘要（含该类消融），其 `Date Added` 为 2025-08-19，早于本窗且不补造 BJT 小时。固定 arXiv v1 未见独立当窗差额，不重采或重开其他日期。[非作者 DAY](INDEPENDENT_DAY_20261123.md)。
- #286 [SNAX v1 §VI](https://arxiv.org/html/2508.14582v1#S6)是板级数据面/异步控制的真实设计，但实际对照为 8-bit 卷积/池化/FC、tiled GEMM、TinyML ToyAdmos/ResNet-8，性能是周期精确 RTL 模拟，不是基础模型的状态/执行对照；据此从初拟收转代表排除。引用旧 MLPerf Tiny v1.0 不触发本日新规则/轮次，也不再为已排除项追会议首发日。
- #31 的初拟良性分布变化被独立否决：原件评价主轴无法分离普通退化的可用证据，不作正面采用、不评分、不取相关方法。
- [Anthropic Claude Code / Compliance API](https://www.anthropic.com/news/claude-code-on-team-and-enterprise)的机构策略和审计分责仅过非作者题材；[历史字段复查](SOURCE.md#claude-code-企业公告发布时间复查)保留了 CMS 原值与现页日级对象的不同，尚不能钉住公开日期下界，不首发归本窗。
