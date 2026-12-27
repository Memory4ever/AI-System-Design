# 2023-02-01 Books 实际写后独立复核

复核者：Pauli（非书稿写入者）。范围为 Ch23、Ch24、Ch76 中四处实际落盘段落及每处前后论证；对照 [日报现稿](../../01/README.md) 与四份 exact-v1 原件。不验收整个 Daily，不代作者改正文或书稿。

| 写入与上下文 | 结论 | 原件核对 |
| --- | --- | --- |
| `MULTIMODAL-REPRESENTATION` [Ch23，Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)：读口的 M 槽预算 → 两阶段训练责任 → 后续按问题/时间读取分支 | 通过 | [BLIP-2 v1 §§3.1–3.3、§4.2/Fig. 5](https://arxiv.org/html/2301.12597v1#S4.SS2)支持冻结视觉端的图文表示预训练、桥接输出投影成固定语言主干的软提示，以及不经第一阶段时两个受测语言模型的零样本 VQA 反退。不声称 32 槽无损、不把固定生成器等同于不再付前向开销。 |
| `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24，Flow Matching](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)：独立/OT 配对 → 学习条件噪声配对 → 受限端点目标和其他配对分支 | 通过 | [Minimizing Trajectory Curvature v1 §§3.1–3.3、§5.2/Figs. 5–8](https://arxiv.org/html/2301.12003v1#S5.SS2)确为条件高斯配对、对噪声边缘与部署先验差异施加近似 KL 约束，改变所学速度场而不等于更换积分器。β=1 有曲线近直、生成质量反退的对照；段落保留部署 prior 验收、全部预算及独立配对/多步基线，不承诺边缘完全相等或净延迟。 |
| `AGENT-RAG` [Ch76，编码与索引](../../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)：学生向量空间监督 → joint teacher 的两端代理 → 索引复用另验 | **待一处修正后重核** | [EmbedDistill v1 §4.2](https://arxiv.org/html/2301.12005v1#S4.SS2)和 Table 6 的 `[CLS] +Joint matching` 不是把同一个 CLS 向量分别当学生两端目标，而是匹配学生 query/document 表示的**联合变换**与教师联合向量。建议把现句窄改为“直接拿学生查询和文档表示的联合变换去匹配教师的单个 CLS 向量，在该对照中不如只蒸馏分数”。33.0→32.4 与 33.3→33.7 分属不同教师基线；dual pooling 加重建的输出确仍条件于整对输入，不能预编码成独立文档向量，后半段及其与索引责任的衔接成立。 |
| `AGENT-RAG` [Ch76，效用监督](../../../../../books/part-07-agent/76-rag.md#效用监督必须绑定指定-reader-与反馈人口)：相关性/效用/事实分责 → RePlug 两接口 → LURE-RAG 等受限效用替代 | 通过；日报图号需改 | [RePlug v1 §§3.2、4.1–4.4](https://arxiv.org/html/2301.12652v1#S3.SS2)确为部署下一 token 概率域混合、离线真实续写算教师、冻结 reader 和更新检索器/索引；准确地区别无真续写上线、多次前向、截断概率和事实保证。[§7.1 的图注和图锚 `S7.F4`](https://arxiv.org/html/2301.12652v1#S7.F4)才是 GPT-3 Curie 随机文档 BPB 对照；该段正文内部误链至 Fig. 6（Rare entities），先前 `SECOND_INDEPENDENT_PAULI.md` 及日报引用沿用了错误图号。日报将 `§7/Fig. 6` 改为 `§7.1/Fig. 4`；Books 未写图号，若顺手收窄“退步”为“不如相关文档/未得改善”，更贴原图语义，不是额外 Books 阻塞项。 |

结论：四处实物中三处写后通过，一处需由所有者修正学生联合匹配对象后才可重核。日报保留两项需要作者落实的精确更正：EmbedDistill 的匹配对象（如正文可能被读作分别匹配，也统一改正），RePlug 随机文档证据图号。未修改 Books、日报、索引或 Learning State。
