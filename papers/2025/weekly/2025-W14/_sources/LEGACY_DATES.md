# 旧周报差额与时间核对

旧稿来源见 [DAILY_REUSE](DAILY_REUSE.md#旧稿)。先按 arXiv ID 在七份日报 README 和来源附件中查重，不代替未命中条目的技术筛选，也不重开日报扫描组。只收窄到具名论文与新发现的技术问题。

2025 年夏令时下，ET 14:00 截止对应 18:00Z，日程的名义 20:00 公告对应次日 00:00Z（北京 08:00）。下表 `registered` 自各精确 [arXiv DOI 的 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.24370) JSON，均为 `arxiv.content/findable`；保留原始秒级字段，不改称实发时刻，不排除更早的作者公开。规则见 [研究合同](../../../../../docs/RESEARCH_CONTRACT.md#2-收集与日期去重)。

| v1 原件 | UTC 提交 → 最早可能公告 / registered UTC | 北京公告日及初筛动作 |
| --- | --- | --- |
| [Thinking Intervention](https://arxiv.org/abs/2503.24370v1) | 03-31 17:50:13 → 04-01 00:00 / [04-01 03:51:43](https://api.datacite.org/dois/10.48550/arXiv.2503.24370) | 04-01；日报精确 ID 无命中。候选考虑把生成中的干预实现和普通 prompt 对照；只用 §3 无害指令遵循及不可操作的防御边界，不采用攻防样本或操作步骤。 |
| [EAST](https://arxiv.org/abs/2503.23913v1) | 03-31 10:04:35 → 04-01 00:00 / [04-01 03:40:59](https://api.datacite.org/dois/10.48550/arXiv.2503.23913) | 04-01；日报未见精确 ID。以多次生成的最终答案分簇计算不确定性，不是答对比例或逐 token 似然；同一训练设置下存在近零增益。 |
| [AdaMMS](https://arxiv.org/abs/2503.23733v1) | 03-31 05:13:02 → 04-01 00:00 / [04-01 03:36:37](https://api.datacite.org/dois/10.48550/arXiv.2503.23733) | 04-01；日报精确 ID 无命中。保 target architecture 的映射与生成稳定性代理找系数；OCRBench/TextVQA 的反退，以及性能差距大时反向合并不保证改善，是准入边界。CVPR 正式日期不挪 v1。 |
| [Command A 技报](https://arxiv.org/abs/2504.00698v1) | 04-01 12:08:07 → 04-02 00:00 / [04-02 02:18:06](https://api.datacite.org/dois/10.48550/arXiv.2504.00698) | 04-02；[03-13 模型官发](https://cohere.com/blog/command-a)与权重不重报。只读同核早卡未给出的训练/验证证据，不采用宣传速度或企业榜作机制证据。 |
| [SkyReels-A2](https://arxiv.org/abs/2504.02436v1) | 04-03 09:50:50 → 04-04 00:00 / [04-04 01:56:36](https://api.datacite.org/dois/10.48550/arXiv.2504.02436) | 04-04；日报精确 ID 未命中。§3.4 Table 2 逐维数字支持条件注入位置取舍；正文的 before/after 标签和混合比解释不能未经对照直接采作最优配方。当前项目仓的历史预览和后续基准工件不是 v1 公告钟。 |
| [Rethinking Reflection in Pre-Training](https://arxiv.org/abs/2504.04022v1) | 04-05 02:24:07（EDT 周五截止后）→ 04-08 00:00 / [04-08 03:15:29](https://api.datacite.org/dois/10.48550/arXiv.2504.04022) | 04-08，不回拨 W14。当前仓只能给月级线索，未确认更早定日同版作者正文，不以仓建档或推荐卡替代。 |

## 按日报复用去重

- [04-02](../../../04/02/README.md)：Recitation over Reasoning、SEED-Bench-R1、FlexiDepth。
- [04-03](../../../04/03/README.md)：MTA、PaperBench、Open-Qwen2VL、MergeVQ、ShortV、When To Solve/Verify、GenPRM。
- [04-04](../../../04/04/README.md)：OpenCodeReasoning、ILLUME+。
- [04-05](../../../04/05/README.md)：ZClip、Generalist Reward Modeling、Rethinking RL Scaling for VLMs。
- Open-Reasoner-Zero 按 [04-02 Daily §5](../../../04/02/README.md#5-缺口与下一步)的同族待定日期，不能仅因 PDF ID 未列而再次报 02 月早前 WIP。

## 余下 31 个具名 v1 题摘要点

本轮读完这 31 篇确版 arXiv 摘要；出版日由各唯一 v1 提交和 DOI 登记夹定，表中只留需要独立复核的日期反例或具名处置。分组是筛选状态，非候选计数。对当前题摘没有同样安全边界的攻击/生物/暴力材料不展开。

| 项 | 北京公告或夹界 | 处置 / 恢复 |
| --- | --- | --- |
| [Web-SSL](https://arxiv.org/abs/2504.01017v1)、[Trimmed Llama](https://arxiv.org/abs/2504.00557v1) | 04-02；登记 02:25:33Z、02:14:49Z | 已进正文，分别核同图像来源的对照、后层 cross-attention KV 的真实减量。 |
| [SIMS](https://arxiv.org/abs/2504.02398v1)、[FreSca](https://arxiv.org/abs/2504.02154v1) | 04-04；登记 01:55:42Z、01:50:05Z | 已进正文；固定追加 FLOPs 与 TextLM 成本分开，频带选择与编辑反例分开。 |
| [Chapter-Llama](https://arxiv.org/abs/2504.00072v1) | 北京 04-02；[当期 New #43](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item43) | 原 v1 03-31 17:41:29Z 与 04-02 02:03:33Z 的组合跨 04-01／02，不能单独定位；04-01 原榜无号，04-02 实页定边。仅据“语音引导选帧”对等帧预算条目做贡献判断。 |
| [JudgeLRM](https://arxiv.org/abs/2504.00050v1) | 北京 04-02；[当期 New #30](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item30) | 原 v1 03-31 02:18:51Z 与 04-02 02:03:03Z 跨日；04-01 原榜无号，04-02 原榜可用。只比较判断复杂度、SFT/RL 对照和反侧，HF 不承担日期。 |
| [IGPG](https://arxiv.org/abs/2504.02012v1) | 北京 04-04；[当期 New #27](https://web.archive.org/web/20250405000359id_/https://arxiv.org/list/cs/new#item27) | 原 v1 04-02 05:50:19Z 与 04-04 01:46:48Z 组合跨日；04-03 原榜无号，04-04 实页定边。限 task/architecture 条件下按 token 生成权重，不泛化到开放大模型或权重真实性。 |
| [GeometryCrafter](https://arxiv.org/abs/2504.01016v1) / [VideoScene](https://arxiv.org/abs/2504.01956v1) / [AKD](https://arxiv.org/abs/2504.01204v1) | 04-02 / 04-03 / 04-03 | 前两项各有点图表示、3D 约束蒸馏的候选技术问题；AKD 先保“固定骨架关节可降低自由度”作为领域结构先验，题摘未见 3D/4D 相比的表示轴可比成本，是否超出应用尚待一个直接消融。 |
| [AnimeGamer](https://arxiv.org/abs/2504.01014v1) / [DreamActor-M1](https://arxiv.org/abs/2504.01724v1) / [ACTalker](https://arxiv.org/abs/2504.02542v1) | 04-02 / 04-03 / 04-04 | 前项核历史动画表征是否独立控制；中项先看混合约束各支贡献，不因任务表现直接准入；ACTalker 的 Mask-SSM + 多控制门控保留 Table 3 的反侧，严格按生成条件机制、不报任何冒充部署。 |
| [WikiVideo](https://arxiv.org/abs/2504.00939v1) / [YourBench](https://arxiv.org/abs/2504.01833v1) | 04-02 / 04-03 | 前项不是仅新事实集：gold 检索 vs 实际检索分开查；后项不是通用认证：同题答院、候选筛选与测试污染分开查。 |
| [Agent S2](https://arxiv.org/abs/2504.00906v1) / [VerifiAgent](https://arxiv.org/abs/2504.00406v1) | 均 04-02 | Agent S2 的故障切片从 grounding 到 planning，限普通无害 GUI 与实验支持，不采用可被用于攻击的自动化内容；VerifiAgent 的“先测形式、后选工具”是否超出组合需跟等预算 PRM、验证假阳性对照。 |
| [Expanding RLVR](https://arxiv.org/abs/2503.23829v1) / [vsGRPO](https://arxiv.org/abs/2504.00883v1) / [RIG](https://arxiv.org/abs/2503.24388v1) | 04-01 / 04-02 / 04-01 | RLVR 仅限安全的验证机制证据，不处理领域任务细节；vsGRPO 有删 KL 导致崩塌的反证；RIG 定点拆联合训练、生成模拟与复核反侧，不能照收样本效率倍率。 |
| [Z1](https://arxiv.org/abs/2504.00810v1) / [m1](https://arxiv.org/abs/2504.00869v1) | 均 04-02 | 一项有训练 vs 推理限额的归因问题；后一项保推理预算饱和的技术反例，排临床用途、医学操作、领域方法；不得用医疗榜单证明真实部署。 |
| [Query and Conquer](https://arxiv.org/abs/2503.24364v1) / [Any2Caption](https://arxiv.org/abs/2503.24379v1) / [ScholarCopilot](https://arxiv.org/abs/2504.00824v1) | 04-01 / 04-01 / 04-02 | 核普通只读 SQL 可执行共识是否真改变已有 self-consistency；Any2Caption 核结构化描述是否损几何控制；ScholarCopilot 核生成检索 token 后的联合训练类别和无检索反侧，不准仅凭学术场景换用。 |
| [RISEBench](https://arxiv.org/abs/2504.02826v1) / [视觉 SAE](https://arxiv.org/abs/2504.02821v1) | 均 04-04 | RISEBench 要区分人工与判分器的维度测量，榜单不足；SAE 有跨消费者因果干预差额，需保排名代理、重建和概念关联边界，不把可转向说成唯一内部语义。 |
| [Safeguarding VLMs](https://arxiv.org/abs/2504.01308v1) | 04-03 | 具名安全信号。只看防御性评价、干净效用与独立回归可否采用；不采攻击设置、复现、样本或参数。 |
| [Foundation Agents Survey](https://arxiv.org/abs/2504.01990v1) / [TTS Survey](https://arxiv.org/abs/2503.24235v1) | 前者日范围 04-02～04，后者 04-01 | 排除：前者是跨模块类比综述，后者是四个尺度的分类与回顾，均无足以改变采用命题的原创对照。综述日期不影响处置，不再请求。 |
| [GPT-ImgEval](https://arxiv.org/abs/2504.02782v1) | 04-04 | 黑盒分类和生成图像区分有限假设，不证闭源架构；后续需只看诊断能否足以改变评价流程，绝不引用成实现证据。 |

## 最终处置与停止点

在上表的题摘初筛之后只定点读取足以定采用边界的原件；不把 31 篇扩成全文队列。

- 有独立机制或反证的 16 项进入 [§3–4](../README.md#3-候选与判断)：Chapter-Llama、JudgeLRM、IGPG、WikiVideo、YourBench、vsGRPO、视觉 SAE、ACTalker、Agent S2、Query and Conquer、RIG、GeometryCrafter、VideoScene、RISEBench、VerifiAgent、ScholarCopilot。四项已在先前批次登记，不重选 Web-SSL、Trimmed Llama、语音 SIMS、FreSca。
- AKD 只取 §6/Fig.7–8 作筛选：地面项与平滑有动画反侧，但表示和既有运动约束联承担；不足以把非配对的扩散模型对照当低自由度表示的独立质量/预算原证。AnimeGamer §4.6/Table 3/C.3 的关键状态试验来自单片；有/无语言模型是不同协议，尚不支持可迁移状态接口或长期动作控制判据。DreamActor-M1 §4.3 有参考图对照，但混合姿态输入的关键的是定性替代，§5 仍有手工挑选和物体交互限制；不因领域改进再报同类机制。
- Expanding RLVR 只读受限通用评价结果：Figure 3/Table 7–8 的两个自动 judge 即使同意也不验证独立正确性，不能据此把软分升级为客观 verifier；不展开跨领域敏感内容。Z1 §2.2/§3.5 换训练人口、格式及截断，不能把跨模型 token 降幅分配到新运行机制；现有窗口内 When To Solve/Verify、ShortV 保留原各自对照。m1 §4 的延长推理反例有价值，但在医学题库的局部证据不再立通用定律，不采用临床或领域操作材料。
- Any2Caption §6 Table 5 的量化主要是在既有控制模型上**另加**结构化描述；没有据此证实只交文字即可替代可验证几何控制。文字替代的部分主要是示例，不当长期接口保证。Foundation Agents Survey 和 Test-Time Scaling Survey 沿用上表基于内容的排除。
- [Safeguarding VLMs](https://arxiv.org/abs/2504.01308v1)：具名安全排除。只核固定作者测试的有用性与过拒两面，不采攻击设置、样本、复现或运行配方；代表性域迁移与部署独立错误率不能从作者给的工作点得到，不写防御保证。[GPT-ImgEval](https://arxiv.org/html/2504.02782v1) §2–3 记录给定黑盒的编辑/输出问题；分类只在选定家族上比较症状，不能区分内部实现或单独认证追溯，架构猜测排除。两项保留给独立复核者做安全/误推断类抽检。
- 表外 [Nova Act](https://www.amazon.science/blog/nova-act) 03-31 预览：ScreenSpot 的内部定位读数不能推出长流程可无人值守，另一定位指标也非全胜；没有可复查、同工作流的故障与恢复对照，不新增候选。不使用其易迁移自动化流程或攻击线索。
