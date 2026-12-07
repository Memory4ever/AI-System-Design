# 2025-08-23 后批独立准入请求

只用 2025-08-22 BJT，榜号按[官方 CS 原响应](https://web.archive.org/web/20250822115302id_/https://arxiv.org/list/cs/new)，机构按实际公开 merge。全部在作者入口阶段，不挤占已通过的首批，不先入 §3。Cross 55 条标题已实分；具名拟核不能用题摘或文件名代标准证据。

| 具名原件 | 作者拟处置与必要边界 |
| --- | --- |
| New #128 [SemToken v1](https://arxiv.org/abs/2508.15190v1) | 2+1+2=5，`MODEL-TOKENIZER`。语义编码→局部合并与异质粒度可改变执行前接口，不拿摘要所称 token 节省当真实可消费。固定 v1 要读实际合并身份、decoder/词表如何消费、是否 retrain，及同长度/质量的净费用（含 encoder）；如果只有压缩文本 proxy 或无实际语义映射，就降为排除。 |
| New #383 [Dissecting Tool-Integrated Reasoning v1](https://arxiv.org/abs/2508.15754v1) | 2+1+2=5，`INFER-DECODE` 为成本/有效性评价候选。分开 token、工具调用和任务答对；只查报告的安全、良性工具评价、PAC/AUC-PCC 的人口/分母及同模型资源配对。不写调用方法/实例，不让不同底座或后训练对照批准因果。 |
| Cross #425 [Bayesian nonlinear dynamics v1](https://arxiv.org/html/2508.15345v1) | 2+1+2=5，`MULTIMODAL-WORLD-MODELS` 窄候选。§4.1–4.2 明示已知 state transition 不直接依赖待学 θ，将未知部分经独立接口变量交给高斯 basis 和共轭更新；精确边缘化是该分层假设下的参数，不是整个非线性状态 posterior。请核 transfer 判据与实际案例公平性；若只有教科书共轭性质或无法辨认 state/未知部件，则只留领域筛选。 |
| Cross #429 [GOAT v1](https://arxiv.org/abs/2508.15442v1) | 2+1+2=5，`MULTIMODAL-GENERATIVE-PARADIGMS`。目标为文本忠实的 TTS 轨迹后训练，单独查测量 CER、语言/难例选择、音质/保真反侧和真实推理额外成本；内置信 reward 不等独立忠实性，不能当通用音频安全结论。 |
| Cross #447 [Numerical models outperform AI weather forecasts of record-breaking extremes v1](https://arxiv.org/abs/2508.15724v1) | 2+1+2=5，`MULTIMODAL-WORLD-MODELS` 窄评价。保留的是“平均误差不为创纪录极端事件签发部署许可”，而非天气领域排行榜；固定 v1 核记录构造、共同 lead time/初始条件/真实标签以及误差随超出历史幅度而变化。不引用后来的期刊实证补当窗。 |
| ERNIE [#1165](https://github.com/PaddlePaddle/ERNIE/pull/1165)，`d3ed32dbfe0fb87652b9d52b4683be3cc1899c7e` | 2+1+2=5 边界，`TRAIN-CHECKPOINT` 邻接 Ch36。实际修了 VL SFT resume 已消费批次的进度与计时路径，另一个实际 dataloader 的无数据 rank 保 DummyDataset 但不再指定 batch sampler；RNG 恢复仍在跳完已消费批次的界处，不据修计时/导入说“优化器可无损恢复”。判据若只证维护性修正、不足以独立改变恢复契约，则在来源中关闭。#1164 是另一个具名 YAML 修正，不合并成恢复机制。 |
| Replacement #557 [MuSeD v1](https://arxiv.org/html/2504.11169v1) → [v2 §4.3 表 4](https://arxiv.org/html/2504.11169v2) | 建议按重要评价修订定点核，不新增家族、不重评分。v2 新加一个明确判定定义的条件，同一西语任务、GPT-4o 多模态准确率 82→85，Claude 对应 82→86.75；这是评价设定差额，不是模型训练或全域指标准确。保低人评一致性情形；不读/复写提示文本与样例。请独核 v1/v2 新表角色和是否达到重要修订门。 |

## 前件与代表排除提议

- New #1 [IREE v1](https://arxiv.org/html/2508.14899v1#S4) 与 [RISC-V Summit 官方摘要](https://riscv-europe.org/summit/2025/media/proceedings/2025-05-15-RISC-V-Summit-Europe-P1.4.01-AHMAD-abstract.pdf)、[官方 05-28 公开录像页](https://www.youtube.com/watch?v=BLdsdQaaVUc) 同作者和标题；5 月摘要已给 lowering、VLEN-aware 区分 prefill/decode 和同板同模型表 2（8 线程 decode 0.12→2.12 token/s，两版相同）。不以 7 月提交戳当首公开；未见 8 月独立机制或试验，不入候选。
- New #276 [Dream 7B v1](https://arxiv.org/html/2508.15487v1#S4.SS2)：[04-02 官博](https://hkunlp.github.io/blog/2025/dream/#context-adaptive-token-level-noise-rescheduling) 已披露 AR 初始化、统一 shift/基于受扰上下文的 token-level noise、相同 1B 初始化对照和自由次序/质量—步数；模型家族不再收。论文公式 4–5 进一步把噪声解释落实为 mask 后损失加权（可见 token 的距离几何混合），不是改 mask 抽样机制；此处无单独估计这个权重相对其他局部权重的因果对照。保为窄查差额：只有找到额外匹配消融或早版中没有且能改变一条耐久采用条件，才另申请准入；不改任何既有日期。
- New #67 [Don’t Think Twice v1](https://arxiv.org/abs/2508.15050v1)：[作者仓](https://github.com/rlacombe/LLM-Calibration) 实指同题 [OpenReview forum](https://openreview.net/forum?id=e7G5aeMOUP)；[ICML 官方日程](https://icml.cc/Conferences/2025/Dates) 仅确定 Workshop 在 07-18/19；forum 返回验证页，停查、不绕过。已有早版身份线索，但仍缺同题原件首公开时间及版本差分；不能将会期或作者引文写成首公开日期。目前隔离，不计入。
- Cross #399 [Transsion ASR v1](https://arxiv.org/abs/2508.14916v1) 为冻结 Whisper/Qwen＋适配层和 LoRA 的组合，11 语种成绩不单独辨识系统设计贡献；#409 [MoQ event video v1](https://arxiv.org/abs/2508.15003v1) 题摘为 event sensor 传输格式映射和讨论，未证模型消费/状态及独立受控测量；#432 [continual ridge v1](https://arxiv.org/abs/2508.15494v1) 是特定线性比例渐近，仿真不承担神经网络训练机制。

## Replacement 作者触发记录

在公告 275 条 Replacement 中，按纠错、新对照、撤回、排版进行有界信号核查，不把全栏认作必要全文：#519 `2502.00833v2`、#614 `2507.09105v2` 是实际行政撤回，不能借其他版本补该版；#618 `2507.12704v2→v3` 的 18 标题、48 表行、10 图表 caption、100 数学节点原式相同，84 段数未变、有 40 段文本差，定点抽查为文字澄清，未见改变比较判据；#665 `2508.12548v2` 明示纠正 Observation 2.15，但属于 FRS 理论而非 LLM verifier；#694 图论、#700 3D terrain 的排版/小纠错未见项目采用差额。剩 §上表 #557 是明确新增具名评价，待独立判定。此段非全 Replacement 排除或 DAY。

## 主题补查：三条候选线索及五个普通样本

从同一原榜的 1–130／131–260／261–395 按评估有效性、RAG、VLA 和视觉领域应用查题名；下列共八项实读完整题摘。不扩大成全 New 阅读，并保留先前 Cross/Replacement 的独立分母。

| 榜位 / 原件 | 作者入口判断（尚非独立准入） |
| --- | --- |
| #105 [APR benchmark evaluation](https://arxiv.org/abs/2508.15135v1) | 建议 2+1+2=5，`PLATFORM-PRODUCTION` 只作防御性验收反证：修复命中并不能替修后静态回归、功能测试或结构比较。真实受测是 Sorald/Java 片段，非 LLM 修复；只在能核同样本前后测试成功人口和新缺陷统计归因时进 §4，不取漏洞、利用或复现。 |
| #161 [CARE](https://arxiv.org/abs/2508.15253v1) | 建议 2+1+2=5，`AGENT-RAG` 只看冲突时的取源判断及正确检索不被抑制的防御性评价；核对相符/错误来源、真实知识条件、对照和无冲突能力。错误来源不等恶意输入，绝不提供冲突构造、训练样例或利用说明。 |
| #347 [SurGE](https://arxiv.org/abs/2508.15658v1) | 建议 2+1+2=5，`AGENT-RAG` 的文献检索-引用评价。专家综述、参考集合及百万级搜索池各有不同评价角色；需核目标文章/引文是否被搜索池泄漏，准确引文、覆盖与组织质量是否分验，评价器及人评一致性如何。若仅为规模数据集重新合并维度，不升 Books。 |
| #132 [VLA 综述](https://arxiv.org/abs/2508.15201v1)／#269 [LGMSNet](https://arxiv.org/abs/2508.15476v1) | 前者为架构/训练/评估分类，未见新设计证据；后者局部异构卷积＋稀疏混合分支在分割域有真实对照，但未把 AI 系统性能或消费者约束变化单独证明。不外推到基础 VLM。 |
| #275 [LongRetriever](https://arxiv.org/abs/2508.15486v1)／#307 [HERITRACE](https://arxiv.org/abs/2508.15556v1) | 前者有候选级长用户轨迹和在线 A/B，不以“无实证”否决；目前证据是商品召回，不是语言 RAG 或长期 Agent 记忆的通用接口。后者有 provenance 与编辑工具功能，证据是人文元数据用例，不是模型或 Agent 系统验证。 |
| #357 [MDPR](https://arxiv.org/abs/2508.15688v1) | 组合样本：CLIP 细粒度语义提示路由与 logit 融合，题摘有 tail 类域内消融；未辨识超出类别词库/CLIP 分类的可迁移训练或运行时决策，不拿“有 LLM”直接放闸。 |
