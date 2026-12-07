# 2024-02-21 Daily：主题补查 A 组准入

复核者：主对话，非 02-21 作者，2026-12-03 北京时间。复用[首批](INDEPENDENT_FIRST.md)的 02-20 北京时间历史原榜及止界；查[主题候选清单](DISCOVERY.md#new-补查交接可改变系统判断)及本组 New 首版题摘、存在疑点的确版位置。初筛决定和最低必要边界如下，不是已经正式审阅或授权写书。

| 当窗原件 | 准入及评阅范围 |
| --- | --- |
| N26 [RPO](https://arxiv.org/abs/2402.10958v1) | 入；近似 query 再配对是改变监督分布，并非一般 DPO 的同问题相对优势。核跨 prompt 的相似度、成对目标及错误合并代价，尤其不配裸奖励值。 |
| N27 [Persona Drift](https://arxiv.org/abs/2402.10962v1) | 入；只看模拟对话中 persona 的持续性证据，self-chat 非真人分布，split-softmax 需单列代价及与明示提醒对照，不将人格分视为真实人身份。 |
| N28 [GLoRe](https://arxiv.org/abs/2402.10963v1) | 入；从继续 rollout 推估前缀价值而非已知过程真值。只取普通推理数据的 best-of 和修正预算，排除敏感科学/攻击操作与结果外推。 |
| N73 [纯微调编辑](https://arxiv.org/abs/2402.11078v1)、N92 [连续编辑评测](https://arxiv.org/abs/2402.11122v1) | 都入，但单次条件似然/正则与多轮累积/独立模块的回归不同。只看普通事实、释义、未编辑能力与跨轮结果，不把安全规避、操作命令或复现当技术内容。 |
| N98 [Speculative Streaming](https://arxiv.org/abs/2402.11131v1)、N457 [SPACE](https://arxiv.org/abs/2402.11809v1) | 都入，深入，分别核同一模型的多流提议与半自回归重新微调方案。绑定是否同目标 checkpoint、验证算法/解码、部署测时对象；不能以一条 greedy 匹配推出任意采样分布或上游未改模型。 |
| N112 [PANDA](https://arxiv.org/abs/2402.11161v1)、N182 [模型与人工偏好](https://arxiv.org/abs/2402.11296v1) | 都入，前者 free-form 正确性和人工标签对齐、大小/领域反侧；后者真实会话聚合分解偏好属性，不能由相关份额判唯一因果。仅普通 QA、标注一致与聚合，不提操纵或优化误判的做法。 |
| N127 [LaCo](https://arxiv.org/abs/2402.11187v1)、N164 [MoRAL](https://arxiv.org/abs/2402.11260v1) | 都入，逐层 fold 对比直接删除是压缩资产；LoRA experts 的分工则是持续更新；前者不把减少参数等同更快，后者不能把整体容量增加算作留存机制唯一成因。 |
| N212 [AgentOptimizer](https://arxiv.org/abs/2402.11359v1) | 入，限离线修改工具资产、受权良性验证与回退边界。不得提取生成任意工具执行体、自主攻击或权限绕过；保留实际软件配置或选参时间成本。 |
| N232 [Modality Preference Fine-tuning](https://arxiv.org/abs/2402.11411v1)、N338 [Visual ICL](https://arxiv.org/abs/2402.11574v1) | 都入，前者是利用视觉条件的训练监督，后者是构造推理示例；分别核对照是否控制文本捷径、视觉信息量及额外获取，不将读出相似度升级为因果。 |
| N249 [Momentor](https://arxiv.org/abs/2402.11435v1) | 入，区分给图文模型附时间表示、定位监督与普通视频 QA；须有可核的短片段边界指标，而不是只录一个数据集名称。 |
| N250 [Perils of Self-Feedback](https://arxiv.org/abs/2402.11436v1) | 入，深入反证。比自身来源/质量时的倾向与任务真实改善，不把该实验当线上自评默认或模型总体不可自修；与 Self-Judge 不重计同一协议。 |
| N268 [When Do LLMs Need Retrieval Augmentation?](https://arxiv.org/abs/2402.11457v1)、N593 [SlimPLM](https://arxiv.org/abs/2402.12052v1) | 都入，分别是主体模型的知识认知校准和另训小型 proxy，漏触发、无谓触发、检回质量及全调用费用各自测。不由检索频次少推整体成本更低。 |
| N287 [Planning-Aware](https://arxiv.org/abs/2402.11489v1) | 入，深入负证据，仅良性、受控的约束规划任务。条件应能被外部执行或 checker 单独验证，未把合法动作、长程终止与一般 Agent 安全合并。 |
| N300 [FlexLoRA](https://arxiv.org/abs/2402.11505v1) | 入，聚合对象为接在同基座坐标的完整低秩增量，server SVD 重切和不同客户端 rank 预算，和平均因子不同。分容量/样本非 IID、物化/传输/效果，不将结构隔离当隐私。 |
| N327 [LongAgent](https://arxiv.org/abs/2402.11550v1) | 入，窗口不足时拼局部读者和冲突判断，按 evidence availability 与多调用预算比较；服务接受 128K 不等单个模型原生支持或事实全可读。 |
| N346 [Zeroth-Order Benchmark](https://arxiv.org/abs/2402.11592v1) | 入；把内存峰值减少与前向次数、精度、总钟及到目标质量分开。不要借用 DP-ZO 的隐私会计或从该测试推零阶训练总更高效。 |

另组（包括 N236、N243、N367 以后及 N741）的身份、重要修订排除和后续 coverage 另签；本组可独立继续标准或必要深入，不必等整日候选全部定案。
