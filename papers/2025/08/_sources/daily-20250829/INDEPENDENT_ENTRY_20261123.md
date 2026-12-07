# 08-29 · 首批独立准入

复核者：Gibbs（非本日作者）。只核 2025-08-28 BJT、[CALIBRATION](CALIBRATION.md) 第一表九项和其紧随的两个代表排除。不是独立 Evidence、Books PRE 或 DAY；不涉及补充提议、机构全量或别日。

## 原榜和日期

独立解析 `/tmp/asd-0829-cs.html`（[同日持久原件](arxiv-cs-20250828.html)，[官方公告档](https://web.archive.org/web/20250828115807id_/https://arxiv.org/list/cs/new)）：页头 Thursday, 28 August 2025，2,247,334 bytes，SHA-256 `764aa5f040bc4a89f46b137806edd1f93a1920650eb6e78427f0d5b0b2b875c9`。New #1–426、Cross #427–470、Replacement #471–742，742 个连续榜位及唯一 ID。只抽出并读完 11 个具名完整题摘，逐一对固定 v1 的身份及提交记录，非逐项队列。

九项和两个排除均为 08-28 BJT 的 **New 公告事件**，不是把提交时间换成发布时刻。[当时 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)与这份实际榜一致。#14 v1 08-22T06:24:52Z 提交、精确 [DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2508.19268) 08-28T01:25:12Z；不把延时提交或 DOI 登记当秒级上线。#194、#382 的录用备注已分别与 [ACL #1114](https://aclanthology.org/2025.emnlp-main.1114/)和 [ACL #832](https://aclanthology.org/2025.emnlp-main.832/)对上同题、作者和核心，两条均为 2025-11，不能反推更早挂稿；现据 New 公告归本窗，不承诺全球无更早稿。#194／#382 的同 DOI 登记分别为 08-28T01:33:23Z／01:43:01Z，只作旁证。不打开后版正文。

## 九项判定

| 原榜 / 固定 v1 | 准入与实际证据下一步 |
| --- | --- |
| #14 [MultiPL-MoE](https://arxiv.org/abs/2508.19268v1) | **通过 5（2+1+2）**。归 `MODEL-MOE` 候审：token 级 upcycling/shared expert 与滑窗段级 expert-choice 是并列分路，gate 归一化关系到两路融合，不是只换 top-k 粒度。查同训练/激活预算、低资源语言增益与常用语言留存及额外滑窗成本；只读良性编程基准。 |
| #75 [HAP](https://arxiv.org/html/2508.19373v1#S3.SS3) | **通过 7（2+3+2）**。`INFER-PD-DISAGGREGATION` / `MODEL-MOE` 定点选 owner。更正拟文：Attention/Expert/collective 分开估时，**同一 ILP 联合求布局**；v1 Eq. 4 与 §III-D 中固定跨阶段 Attention/KV 布局、可变专家布局、把换布局费用和 CPU 备用权重路径算进去。深入只读 §III-C/D 与受控 §IV：切换、低比特备份的质量反侧、TP 等快或占优的负载；不写成线上连续重配或物理分离 P/D。 |
| #169 [Functional Consistency](https://arxiv.org/abs/2508.19558v1) | **通过 5（2+1+2）**。`PLATFORM-EVALUATION-SYSTEM` 候审：按语法变化与功能变化交叉布置对照，不让普通文本相似冒充功能检索。核原代码家族是否跨 split、功能测试覆盖与合成样本泄漏；只读良性检索/评价，不作程序等价证明。 |
| #194 [Context-faithful Experts](https://arxiv.org/abs/2508.19594v1) | **通过 5（2+1+2）**。`MODEL-MOE` / `TRAIN-SFT` 候审：Router Lens 的专家辨别与 CEFT 的定点微调是两个命题。查匹配的专家数、训练预算、随机/满调参基线、跨层模型边界；不从相关注意力或窄干预推出专家固定功能或一般因果。 |
| #197 [RLTR](https://arxiv.org/abs/2508.19598v1) | **通过 6（2+2+2），仅良性评价**。`AGENT-PLANNING` / `TRAIN-GRPO` 候审：过程完整性反馈和最终答案靠不同监督信号；用良性模拟和聚合读数核对正确性与中间评分、验证费用、基线预算，不能说不再要验证数据。不取工具操作、可执行链或风险材料。 |
| #223 [Vision-SR1](https://arxiv.org/abs/2508.19652v1) | **通过 6（2+2+2）**。`MULTIMODAL-REPRESENTATION` / `TRAIN-GRPO` 候审：同一模型的第二遍只消费第一遍视觉描述、**不再见原图**，其答题奖励与最终答案监督分开。核有/无图同口径、语言捷径、同源评分偏差和附加 rollout 成本；不足以证明视觉描述独立真实。 |
| #257 [Spotlight Attention](https://arxiv.org/html/2508.19740v1#S4.SS2) | **通过 7（2+3+2）**。`INFER-KV-CACHE` 候审：训练过的非线性编码、实际位运算候选选择、后续 KV 消费为同一跨层命题。深入时分别核相同候选预算下的召回与质量、损失消融、索引与完整 KV 驻留、单卡 512K 内核时延与八卡短输出的 GPU 解码吞吐；超长重复输入的吞吐实验不保输出质量，不报生产 SLO。 |
| #301 [Memory-R1](https://arxiv.org/abs/2508.19828v1) | **通过 6（2+2+2），仅良性记忆评测**。`AGENT-MEMORY` 候审：结构化修改建议和答案模型的选读是两个学习控制点。核独立/同预算对照、重复试验、长期状态评价、可见候选集和实测开销；不把建议等同执行权限或安全性。 |
| #382 [Demonstration Selection](https://arxiv.org/abs/2508.19999v1) | **通过 6（2+2+2）**。`AGENT-PROMPT` 候审：一阶输入嵌入梯度近似的是随机子集的输出，再聚合为样例影响，既不是权重训练，也不同于嵌入近邻。查小预测误差与 top-k 排序/下游质量是否同向；区分一次梯度、子集求值和整条推理费用。 |

## 两个代表排除

- #147 [MEMBER v1](https://arxiv.org/abs/2508.19507v1)：自监督专家的职责来自商品是否已经被用户行为触达，真实 Hit Ratio@20 对照支持这个推荐任务，不支持生成模型的 token/segment 路由、动态专家容量或检索上下文设计。维持范围排除，不按 MoE 同名纳入。
- #176 [Counterfactual Reward v1](https://arxiv.org/html/2508.19567v1#S3.SS1)：真实有组合信任评分和时序合成偏差，非仅标题借词；测量人口仍为单一真假新闻数据的标题、属性与元数据。分类准确率及构造的漂移不足以验证奖励信号在生成策略上的因果改善，未给可分离的通用评价差额。维持证据范围排除，不否定该领域分类用途。

此回执已处理第一表全部 9+2。只应据此放行必要的固定 v1 审阅，不把范围意见算作证据完成、唯一 Books owner 或整日覆盖。混元零请求，不用 Catchup。
