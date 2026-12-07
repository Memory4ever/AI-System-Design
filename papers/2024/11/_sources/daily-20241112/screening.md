# 2024-11-12 Daily：当窗筛选、日期去重和精确修订

范围与停止点见[来源记录](provenance.md)。arXiv ID 不是工作配额；以下保存实际触及研究主线的途径与判决。独立 PRE 已核首批及第二批代表性理由；正式 POST 由报告 §6 记录。没有将未入选项记成完成证据审阅。

## 当窗 arXiv 新件

| 榜内号 / 精确 ID | 判断 |
| --- | --- |
| 24 / [2411.05046v1](https://arxiv.org/html/2411.05046v1) | 入选 PhoneLM。固定目标手机先实测架构形状而非按参数量代替速度，再投入完整预训练；0.5B 不同，作者测试条件见正文。 |
| 33 / [2411.05059v1](https://arxiv.org/html/2411.05059v1) | 入选 FineTuneBench。事实更新和记住见过的问法是两项验收；v2 不在本日原榜，未借用。 |
| 165 / [2411.05282v1](https://arxiv.org/html/2411.05282v1) | 入选 MicroScopiQ。固定块中牺牲低重要权重槽换 outlier 的编码，计算重组、组级开销与精度否证可检验；v2/v3/v4 不回填。 |
| 168 / [2411.05288v1](https://arxiv.org/html/2411.05288v1) | 入选词表 PP。原 v1 属当日；同题 MLSys 2025 [OpenReview note](https://openreview.net/forum?id=nlRGXpglaO) 的 2024-10-31 `cdate` 是提交而不是对公众开放，`odate` 为 2025-05-13；不反向改 v1。 |
| 263 / [2411.05504v1](https://arxiv.org/html/2411.05504v1) | 入选 LBPE。冻结词表后改单元匹配优先级，不同于因扩大词表带来压缩；不作 checkpoint 热换。 |
| 283 / [2411.05555v1](https://arxiv.org/html/2411.05555v1) | 入选 AcceLLM。P/D 可改派从「闲实例」约束增加到及时可用的双份 KV 和余量；是模拟证据。 |
| 361 / [2411.05755v1](https://arxiv.org/html/2411.05755v1) | 入选 VLMnav。把语义选择放在用 depth/pose 过滤并投影到图像的动作集合上；则另测的接触/滑动反侧不是实机安全批准。 |
| 1 / [2411.05010v1](https://arxiv.org/html/2411.05010v1) | 已读完整题摘和 §3.1–3.3、§4.3–4.5。方向分散、多根和分支记忆在 HumanEval 同 10 次 candidate iterations 有局部 coverage 证据；节点展开另外产生方向/反馈/验证，实验没有匹配 LLM calls、token 或 latency。不可重写同预算搜索设计，保留为对照线索。 |
| 15 / 2411.05034 | 防护视角核完整题摘：Eguard 声称投影在保任务用处同时减轻 embedding 信息暴露；摘要的平均防护比例不能代替威胁模型、分组失利或能否对抗新的评估条件。本轮不记录攻击复现或配置，保护性警示保留。 |
| 17 / 2411.05037 | 读题摘。GPT-2 case study 向指定 heads 注入目标信息以提高理想 next token 概率；不足以区分探针的局部 intervention 与无 oracle 的多跳推理能力，未支持新通用诊断接口。 |
| 23 / 2411.05045 | 读题摘，主动在 teacher 端采 hard negative、学生验证触发的工业分类蒸馏；速度主对照为不同尺寸/类型学生与大模型，不支持把加速归给 feedback 机制。 |
| 26 / 2411.05049 | ProverbEval 题摘报告选项顺序导致的低资源特定文化任务波动；工作凸显真实混杂，但额外增量仍限该 benchmark，未解耦语言/任务/顺序到可转移设计。 |
| 31 / 2411.05056 | 视觉通道风险综述，已有防护类别与风险回顾，不把攻击方案加入报告，不从论文归纳给安全保证。 |
| 39 / 2411.05091 | 多模型 prompt/生成/水印检测组合；题摘只有选定模型/分类器识别率，无可迁移的保真、稳健性或误检成本结论。 |
| 122 / 2411.05209 | Alopex 合成模板/DQO 格式与教材混合缓解当前端侧函数调用遗忘，缺少接口语义或泛化边界足以改变已有选择。 |
| 125 / 2411.05212 | RT-Grasp 读完整题摘，文本 reasoning 前置到既有 VLM 预测抓取数字姿态，为任务对齐局部；不能由数据集/实机若干试验证明独立运动可行性或新 action contract。 |
| 138 / 2411.05232 | 读完整题摘。用学术评审数据做有限 DPO vs SFT，未辨识任务/偏好数据质量和通用长窗机制。 |
| 158 / 2411.05273 | 读题摘；把已有 RL-VLM-F 的 preference 奖励标注推到离线数据/IQL 和辅助穿衣。区分无在线标注流程和评估是否可信；当前没有独立新反馈契约，局部应用不上升为 VLA 训练一般规律。 |
| 161 / 2411.05276 | 典型 Redis 语义响应缓存，题摘未增加对误命中、权限或失效的选择约束。 |
| 166 / 2411.05285 | AgentOps 分类，未增加可执行事件、重放或因果观测语义。 |
| 176 / [2411.05309v1](https://arxiv.org/abs/2411.05309v1) | GPUVM 从题摘再看 §4.1、§5.2–5.5 意义；设备通过 RNIC 触发迁页，所有权有别于 OS UVM，但实测是图、传输 benchmark、RAPIDS；实现要求特定拓扑、页和 kernel 接入，没有可支持项目主线的 LLM/KV 工作集或资源/质量/SLO 边界。 |
| 197 / 2411.05345 | 题摘给定 reasoning benchmark 对拼写扰动脆弱；仅保输入质量诊断提醒，不记录具体扰动生成方法，无证据支持生产安全。 |
| 200 / 2411.05349 | 集群诊断将 RAG/DoT、自博弈和基准组合，题摘没有拆出可复用的诊断/执行可靠性约束，不收自主处置。 |
| 207 / 2411.05361 | Dynamic-SUPERB Phase-2 主要是让任务、输出类型与社区贡献覆盖加宽；无能改变评估设计的具名失败分母/可比协议，未因规模入选。 |
| 211 / 2411.05375 | Ev2R 比较检索证据打分与人评，但仍绑定 fact-checking 任务、参考与 judge；题摘不支持开放 RAG producer 的新权威关系。 |
| 221 / 2411.05403 | 概率描述与多数次人物模拟的输出不可互换是正确问题；具体题摘只支持选定人口意见和 steering，不能把评价胜负转成真实用户群行为。 |
| 248 / [2411.05473v1](https://arxiv.org/html/2411.05473v1) | DNS/DNP 额外完整扩散产生负例，再由人或 captioner 反构 prompt；§3.4–3.5、§4.3 对照未匹配额外采样/标注开销，无法据此决定相同推理预算下的配置。 |
| 276 / 2411.05544 | 少样本扩散任务区分相关概念忘记与旧概念遗忘，取无数据蒸馏加视觉条件已有手段；题摘未把逐类错因与持续学习成本/回退绑定到新的一般决策。 |
| 277 / [2411.05547v1](https://arxiv.org/html/2411.05547v1) | 代码检索 API 不足请求的可答性是有价值的反例。§2、§5.2 的样本构造与选择性生成限已提供 API 文档作用域；在本项目 Ch66 已区分输入可答与是否拒答，本文尚未改变 source authority 或开放分布覆盖。保此类反例为代表性排除；不以平均分类准确率给安全承诺。 |
| 325 / 2411.05665 | masking 数据的保留线索与缺失难度影响结果；两类 benchmark 的模型比较未隔离知识缺失和推理机制。 |
| 338 / 2411.05706 | 图注重建指标依赖后接扩散器，可区分方法提案与对不同图像 caption 的真实语义覆盖；受生成器的混杂，题摘没有给可转移防错条件。 |
| 20 / 2411.05042、179 / 2411.05316、227 / 2411.05420、397 / 2411.05421 | 医疗报告、蛋白、气象、肽科学是领域任务/暂缓范围；只作标题级范围排除，不恢复实验方法。 |

## 当前公开事件与更早公开分开

每项表中 `odate` 来自[标题 API](https://api2.openreview.net/notes/search?content=title&term=SpecHub&limit=5) 中对应公开 note，而不是 cdate；按 Asia/Shanghai 转日。以下同核比较捕捉决定准入的部分，而不声明已重审旧文。OpenReview 的 1704067200000 等占位元数据（无独立公开清晰字段）未用作抢先公开证据。

| arXiv 当日 | 有日期的早件 | 处置 |
| --- | --- | --- |
| [2411.05289v1](https://arxiv.org/html/2411.05289v1) | [SpecHub z4zVpx8OLs](https://openreview.net/forum?id=z4zVpx8OLs)，1719930600391，2024-07-02 | 早摘要明确 OT→小 LP、共同草稿分布和线性额外计算，原榜收益区间也相同；同核心不重计。 |
| [2411.05193v1](https://arxiv.org/html/2411.05193v1) | [Q-SFT v4MTnPiYXY](https://openreview.net/forum?id=v4MTnPiYXY)，1728008565725，2024-10-04 | 早件已提出 token 概率承担 Q、无新 head 的离线 SFT，项目贡献归早件。 |
| 2411.05194v1 | [Hindsight Regenerations hrGOMrfc2z](https://openreview.net/forum?id=hrGOMrfc2z)，1728008565725，2024-10-04 | 对话后见重写和离线 RL 同核，with/on 标题差异不是新事件。 |
| 2411.05222v1 | [RLT b1ggjW00NI](https://openreview.net/forum?id=b1ggjW00NI)，1730873964084，2024-11-06 | temporal runs 合并、时长位置编码和对照结论均已有。 |
| 2411.05451v1 | [WorkflowLLM 3Hy00Wvabi](https://openreview.net/forum?id=3Hy00Wvabi)，1728008565725，2024-10-04 | 已有 Shortcuts 到 Python 式流程、分阶段构造/混料与同名工作，未见新执行合同。 |
| 2411.05663v1 | [Online-LoRA X7OKRr09OS](https://openreview.net/forum?id=X7OKRr09OS)，1728596689259，2024-10-11 | 已有 task-free LoRA、在线正则、按损失信号识别分布更替。 |
| [2411.05619v1](https://arxiv.org/html/2411.05619v1) | [Whale-X SH3DTbytqF](https://openreview.net/forum?id=SH3DTbytqF)，1728008565725，2024-10-04 | policy/behavior-conditioning、retracing、414M/970K 早摘要同核；本日突出把 retracing 用作不确定性，但 [old PDF](https://openreview.net/pdf?id=SH3DTbytqF)、原 PDF hash 路径、api2 attachment 均 403/验证页，无法对照旧对应节有无 uncertainty 与 policy optimization。只保精确修订疑点，不计首次，不进 Books。 |
| 2411.05735v1 | [Aioli sZGZJhaNSe](https://openreview.net/forum?id=sZGZJhaNSe)，1728008565725，2024-10-04 | 混合律误设、动态估计、stratified baseline 反例已早；四舍五入微差不构成新机制。 |
| [2411.05787v1](https://arxiv.org/html/2411.05787v1) | [Recycled Attention 8qYuxV4lRu](https://openreview.net/forum?id=8qYuxV4lRu)，1728008565725，2024-10-04 | 交替 full / top-K 与继续预训练已在早件；本日多一项 query-similarity refresh 的显式说法。旧摘要不足以判定该增量之前是否已有，[old PDF](https://openreview.net/pdf?id=8qYuxV4lRu) 的原 hash 访问 403。本日不重记同核；具体增量仅在取得旧 §3/4 时定点重开。 |
| [2307.09254v2](https://arxiv.org/html/2307.09254v2) | [SGen glfYOAzh2f](https://openreview.net/forum?id=glfYOAzh2f)，1730873996422，2024-11-06 | 对照 [v1](https://arxiv.org/html/2307.09254v1) 的 PAC prediction set 确实变化成 FDR-E 和半监督拒答/伪标签；但早版摘要已实质披露相同保证与 bounded label error 设计，不以首次 arXiv v2 重计。 |

## 本日替换版本的定点裁决

| 原榜身份 | 精确对照与理由 |
| --- | --- |
| 469 / [Hal-Eval v2](https://arxiv.org/html/2402.15721v2) | [v1](https://arxiv.org/html/2402.15721v1) §1/3 已有 5,000/5,000 in/OOD、两种 evaluation 及 CoT；v2 增补分层呈现/第五到第六模型，未改变此处的评价定义或决策。 |
| 479 / [AIOS v3](https://arxiv.org/html/2403.16971v3) | [v2](https://arxiv.org/html/2403.16971v2) §4 已有 SDK、calls、FIFO/RR。v3 §3 和 §4.3–4.4 明确中央分队列、同模型 ReAct HumanEval 的 FIFO/RR/p90 取舍，以及 250–2,000 agents 的重复题样本扩展，作为在窗证据修订，不重复评分。 |
| 491 / [Scaffold-BPE v2](https://arxiv.org/html/2404.17808v2) | 原判断曾把 v2 的 388 GiB 等文本比较当新增。用完整展示的 [v1 §5.3/Table 9](https://arxiv.org/html/2404.17808v1#S5.SS3) 回查，确认 v1 已有两个 468M 对照和同样原文字节分母；v2 Table 7 扩表与结果变化未改变控制原则，关闭该拟入选，不以局部下载的缺失误判。 |
| 515 / [Intrinsic Self-Correction v2](https://arxiv.org/html/2406.02378v2) | [v1](https://arxiv.org/html/2406.02378v1) 已分不确定性和激活潜在概念；v2 重写论述和补图，现核核心关系仍不由 self-critique 直接等价外部可验正确性，不另开一个长久监督机制。 |
| 516 / [Loki v2](https://arxiv.org/html/2406.02542v2) | [v1 §4–5](https://arxiv.org/html/2406.02542v1) 完整展示已有 PCA top-K、Triton 及计算效率、不同校准数据和基线研究；v2 改写不把局部 kernel 对照扩成通用 decode。 |
| 517 / [PSALM v2](https://arxiv.org/html/2406.02791v2) | [v1](https://arxiv.org/html/2406.02791v1) 已从环境反馈更新 PDDL action semantics，再由符号 planner 搜索；v2 重述问题及反馈/基线消融，不把名称或章节数当新执行状态。 |
| 518 / [Seq1F1B v4](https://arxiv.org/html/2406.03488v4) | [v3](https://arxiv.org/html/2406.03488v3) 已有 sequence-level 调度、interleaved 与 zero-bubble 分支及 16K–128K 实验。v4 Limitations 明写 4K/8K 可能退化、Appendix A.1 仍承认细粒度调度反侧；短长度只是作者警示，不是新增负面实测。不扩大正面结论，不把 v5 的提交回填。 |
| 559 / [Eigen Attention v2](https://arxiv.org/html/2408.05646v2) | 回查完整 [v1 §5.2/Fig. 3](https://arxiv.org/html/2408.05646v1#S5.SS2) 确认 v1 已有低秩后量化；只收 v2 §5.2 Table 4（H2O 联合容量/质量）和 Table 6（单卡端到端反侧），不重新给方法评分。 |
| 569 / [How to Connect Speech Foundation Models and Large Language Models v2](https://arxiv.org/html/2409.17044v2) | [v1](https://arxiv.org/html/2409.17044v1) 与 v2 所核摘要/方法/对照段标准化文本一致，无新机制。 |
| 613 / [kNN Attention Demystified v2](https://arxiv.org/html/2411.04013v2) | [v1](https://arxiv.org/html/2411.04013v1) 已有同核近邻理论；新增估计参数的随机步进说明是边界内佐证，无支持更广执行条件的对照。 |
| 616 / [Robust and Efficient Fine-tuning of LLMs with Bayesian Reparameterization of Low-Rank Adaptation v2](https://arxiv.org/html/2411.04358v2) | [v1](https://arxiv.org/html/2411.04358v1) 与 v2 摘要与主要机制、对照保持；章节压缩/标题不证明修正。 |
| 627 / [SVDQuant v2](https://arxiv.org/html/2411.05007v2) | [v1](https://arxiv.org/html/2411.05007v1) 已有低排行吸收 activation outlier 与融合执行，v2 对应方法/图表未见当窗新 identity 或纠错；不借用 v3/v4。 |

## 定点原始发布判决

- [Google GenSelfie](https://research.google/blog/generating-zero-shot-personalized-portraits/)（11-11）：读核心说明。身份、pose/expression 两适配器及 masked warmup 作自家图示，未提新可验证的通用接口或给匹配控制/消融；不入选。未读取用户指定暂停材料。同期洪水预报为领域范围外。
- [Meta HOI-Swap](https://ai.meta.com/research/publications/hoi-swap-swapping-objects-in-videos-with-hand-object-interaction-awareness/)（11-11）：与提前的 [2406.07754](https://arxiv.org/abs/2406.07754) 的同一两阶段方法和作者对照，不把站内目录登记当首发。
- [SeedEdit](https://seed.bytedance.com/en/public_papers/seededit-align-image-re-generation-to-image-editing)（11-11）：官方日期与 API article 132 `PublishDate=1731254400000`（2024-11-10T16:00:00Z，Asia/Shanghai 次日）相合；作者公开说明已写弱 T2I 到编辑对齐区分。现有 PDF 链至[原始 arXiv v1 完整技术稿](https://arxiv.org/html/2411.06686v1)，其独立首公开日不从官网目录日期倒填；只用补足与该技术主张同家族的机制/边界，不把后版 3.0 混入。关于当日原页面能否下载整份 PDF 不作保证。
