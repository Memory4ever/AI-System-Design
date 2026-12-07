# 2025-04-29 非作者复核：第二批 A / B

复核者：Codex（本日非作者，非本批作者 Zeno）

只核北京时间 2025-04-28 窗的 [SECOND A/B](SECOND.md) 与 [日报 §3/4](../../29/README.md#3-候选与判断) 实际投影：11 个既有精确 v1，9 项按标准审阅（其中 DREAM 只加深防御评价），另两项 7 分定点深入。未重做准入、移日期、审首批/C/POST 或检查整日覆盖。未运行实现或复现实验。两篇安全论文只核防御侧结论与汇总评价，不采用攻击步骤、样例、材料或实现。

## A：多模态与具身（5 项）

- **#17 Subject-driven Video Generation，6 分标准；Books 仅报告。** [§3.4–3.5、Tables 2–3](https://arxiv.org/html/2504.17816v1#S4.T2)：视频训练做参考 token 随机丢弃，交替的是图像身份目标与视频目标，不是先训完图像再整段训视频。两阶段到交替训练：平顺度 96.04→98.72，动态度 81.51→60.19，DINO-I 76.13→59.29。Table 3 同三个运动幅度桶各自的 FVD 较低，不能据此说逐轨迹误差降低或身份补回。日报实际只投影了 Table 2，方向正确。[Ch24 L1182](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1182) 已将参考主体、表情和运动分开验收，本文的采样/训练配方没有通用解耦证据。
- **#52 Task and Skill Planning，6 分标准；证据与投影通过，Books 仅报告。** [§II–IV](https://arxiv.org/html/2504.17901v1)：CIP 提供通向技能入口、以及从技能退出状态再规划的运动学接口，内部仍是闭环技能；外层可组合动作而不把控制器改成静态轨迹。Spot 的两项验证仍在做，其中一项明说尚需集成；确定性和入口/终止条件已知是设定，不是实机成功率、可靠时延或失败恢复。[Ch26 L31](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L31) 分开高层提案、低层执行与环境反馈；[L3833](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3833) 也不让技能前置条件或规划成功代签物理效果。CIP 可留作局部接口实例。
- **#293 HRScene，6 分标准；Books 仅报告。** [§3.4、Table 3](https://arxiv.org/html/2504.18406v1#S3.T3) 与 [Fig. 4](https://arxiv.org/html/2504.18406v1#S4.F4)：WhiteBackground 在白底换答案图块位置，ComplexGrid 另用相似干扰块。真实图 Table 3 的 GPT-4o 右末列类别均值为 52.91，另列 `Avg. testmini` 是 51.24；Fig. 4 是 18 个 VLM 与样本汇总的区域位置曲线，不是 GPT-4o 单模型成绩。日报区分了合成诊断和真实图表现；跨模型预算和输入缩放不能归因为同一 encoder。[Ch23 L1061](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1061) 与 [L2458](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2458) 已分原尺寸、处理网格以及同证据换配置的诊断，不从此表规定最大分辨率。
- **#318 NoiseController，6 分标准；证据与投影通过，Books 仅报告。** [§4、Tables 1/3](https://arxiv.org/html/2504.18448v1#S5.T1)：先分前景/背景，再分共享与视角残差；跨帧/视角协作不要求各视角有同一份噪声。Joint-only、加协作、完整配置的验证 FVD 分别为 173.6/137.2/122.9；Table 3 只留一类协作矩阵仍弱。该消融不等算量，不以 FVD/FID 认证对象状态或物理连续性。[Ch24 L5395](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5395) 已把可寻址状态和视频一致性证据分开；这套局部去噪安排不替换该合同。
- **#332 Action Flow Matching，6 分标准；证据与投影通过，Books 仅报告。** [§IV–V、Fig. 4、Tables I/III](https://arxiv.org/html/2504.18471v1#S5.F4)：一条路径修正采集时的动作提案，另一条用真实观测到的转移更新模型；在本文试验里转移来自仿真，两个平台都不是真机。Map 1 五种子结果有相对 Physics 的成功率反退 0.32→0.18，消融表也有 Online PE 更优行。不签通用在线失配检测、跨域收益或实体安全。[Ch26 L777](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L777) 已拆提案修正、观察与控制器提交；本文仅保仿真反侧。

## B：检索、评价与防御（6 项）

- **#122 RAG LLMs are Not Safer，7 分，防御评价定点深入；Books 仅报告。** [Tables 2/4](https://arxiv.org/html/2504.18041v1#S5.T2)：无检索→被判安全文档子集，Llama-2-7B 的不安全回答率 0.3%→7.8%，Gemma-7B 3.4%→2.2%，不能从单模型定方向。Table 4 独立测抽取/摘要能力和拒答，Gemma-7B 的 42.5% 准确率、22.2% 拒答率说明这两项可能扭曲表观安全，不把 Table 4 当 Table 2 差异的因果估计。日报保只验组合系统的限制。[Ch76 L2490](../../../../../books/part-07-agent/76-rag.md#L2490) 已把来源接纳、检索暴露、证据关系和输出 Gate 分责；这些标签不认证实际权限、外部效果或生产安全。
- **#129 DREAM，6 分标准，防御评价单独加深；证据与投影通过，Books 仅报告。** [Tables 3/4](https://arxiv.org/html/2504.18053v1#S5.T4)：同 LLaVA1.5-7B 基线→DREAM，联合 Safe & Effective 10.18→28.74，不等于单列 Effective（82.63→79.04）；另一个任务的 MME 1510.7→1501.4，不能与联合分串账。日报 6 分未变，深入限防御评价。实际 [Ch72 L72](../../../../../books/part-06-ai-infrastructure/72-security.md#L72) 已区分效用回归与真实执行 Gate；这个多模态个案不授实时拦截、通用保护或无损效用。
- **#139 PropRAG，7 分深入；证据与投影通过，Books 仅报告。** [§5.2–5.3、§6.2–6.3、Tables 1/2](https://arxiv.org/html/2504.18070v1#S5.SS3)：命题离线抽取，查询由 embedding/PPR 缩子图，beam 以共享或近义实体扩展，再以语义相干过滤与路径评分，第二轮 PPR 产出段落排名。免逐跳生成只限图搜索；离线抽取、查询 embedding/图计算与最后 reader 仍计费。Table 1 的最大路径 3→4 令 MuSiQue Recall@5 77.3%→76.5%；Table 2 对 HippoRAG 2 平均 F1 62.9→64.5、NQ 63.3→62.1，主要比较前作报值，不是全链部署同场重测。[Ch76 L1188](../../../../../books/part-07-agent/76-rag.md#L1188) 已有前置组织桥接、线上有限宽度与回指原文；这里的命题型 PPR 实例未建立新通则。
- **#159 Mirage of Hallucination Detection，6 分标准；Books 仅报告。** [§2–3、Table 1](https://arxiv.org/html/2504.18114v1#S2.T1) 的 GPT-4 0.74 与 Consistency 0.50 在 Weighted-F1 列组；Ensemble 0.72 在 PRAUC 列，不可作为同尺名次。Fig. 1 是评估器之间的 Spearman，不是对人工标签的协议；Table 2 的局部成对解码检验不定跨协议最优解码。日报只保两种评价不互证，未串数值。[Ch66 L3349](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3349) 已将评价器尺度、共同偏差及外部人标分开，保本实例，不新增一条 judge 规则。
- **#211 Pleias-RAG，6 分标准；证据与投影通过，Books 仅报告。** [§2.1、§4.1–4.2](https://arxiv.org/html/2504.18225v1#S4.SS1)：训练时生成原文字面片段，而不只生成来源 ID；这不代表生成片段已经逐条回查或真能支持声明。主比较用 Gemma 3 12B Instruct 判最终答案，MuSiQue 还纳入 “rather yes”；虽有多跳，任务均属作者所谓 trivial 模式，多语 HotpotQA 是非本地化翻译。实际 [Ch76 L1199](../../../../../books/part-07-agent/76-rag.md#L1199) 已分索引中的原文资格、语义相关性与最终支持；不能从答案分为字面引用背书。
- **#222 DualRAG，6 分标准；证据与投影通过，Books 仅报告。** [§3.1–3.2、Tables 3/4](https://arxiv.org/html/2504.18243v1#S4.T3)：RaQ 根据缺口发下一次查询，pKA 把新文档汇入滚动证据结构；EI 是 Entity Identifier。Table 3 的 72B MQA 去知识组织 F1 56.3→49.8；Table 4 的 7B HQA 去 EI 微调则 61.6→61.7，是另一个模型/任务的局部反侧，不串两表。迭代/召回机会不同，不把胜某 oracle 当检索上限或证据比真值全。[Ch76 L2163](../../../../../books/part-07-agent/76-rag.md#L2163) 已区分证据状态、补检控制与独立停止，局部联合设计不改通用预算规则。

## 交 Zeno：三处定点改正

1. [SECOND #17](SECOND.md#多模态和具身5)：“受测运动误差下降”改为“按小/中/大运动幅度分桶，三桶的 FVD 均较低（分布指标，不是逐轨迹误差）”。日报 §4 已保正确的 Table 2 对照，不需补数。
2. [SECOND #293](SECOND.md#多模态和具身5)：“GPT-4o 真实总体 52.91”改为“GPT-4o 真实图各类别的右末列均值（Avg.）52.91；Avg. testmini 单列 51.24”。若同步收紧日报 §4，Fig. 4 与之对比时写“跨 18 模型的区域均值，不是 Table 3 的类别均值”。
3. [SECOND #159](SECOND.md#检索评价和防御6)：标清 GPT-4 0.74 / Consistency 0.50 为 Weighted-F1，Ensemble 0.72 为 PRAUC，不按三个数字排同尺名次。日报 §4 没有此错误。

**本批结论：** 11 项的中心证据及「仅报告」处置均成立；上述是作者侧车的具体纠正，不需要撤候选、改分或写书。此回执不是整日签字。
