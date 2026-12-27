# 2023-06-23 Daily 首批独立复核

- 复核者：Codex `01a29bc9-62d7-70f3-a6b1-fe7ffaa97261`，非 McClintock 报告作者。实际复核日 2026-12-22（北京时间）。
- 范围：[DISCOVERY 首批](DISCOVERY.md#首批准入待独立校准) 12 项及作者稿 [§3 候选](../../23/README.md#3-候选与判断)、[§4 证据](../../23/README.md#4-证据与知识整合) 对应块；抽 7 个具名排除（五个首批排除和两个信号样本）。未复核次批 14 个家族、整日机构覆盖、四个 Books PRE 或写后验收；不签日级 §6。
- 结论：首批 **12/12 准入支持，11/12 的 §4 原稿满足本次证据复核，INT4 性能单位需作者修正后定点再核**。第一批的正面结论不是全部 26 家族或整日通过。

## 需要作者处理

1. **#95 INT4 的训练性能分母错写。** 作者 §4 将 `35.1%` 和 `26.5%` 写作训练吞吐提升。[v1 §5.3、Fig. 5、Appendix C.4/Table 3](https://arxiv.org/pdf/2306.11987v1) 虽称 `Speed Up`，表项按 epoch 1–5 总用时计算 `(FP16 - HQ+LSS) / FP16`：BERT-style `128.441 s → 83.388 s`，GPT-style `172.182 s → 126.540 s`，分别是耗时降低约 35.1% 和 26.5%。按固定工作量才可另算吞吐比 `FP16/HQ+LSS`，不能用原百分数直接改名。建议直接保留时间及耗时降幅，绑定 8×A100、各自形状和 AMP；小形状分别还有负收益。RTX 3090 对 CUTLASS 的 2.2 倍是算子另一读数，不合并。§3 准入、方向分责和高分路由不需变。作者修正 §4 那句话后只重核 #95；我不编辑正文。

## 日期、入口与 §3/4 读回

北京时间窗口是 2023-06-22（UTC `[06-21 16:00,06-22 16:00)`）。独立解析留存 gzip 和实取 [00:45:27Z 回放](https://web.archive.org/web/20230622004527id_/https://arxiv.org/list/cs/new) 的三个 `dt` 主列表，均为 `252/51/190`、493 个唯一 ID、榜面 `Thu, 22 Jun 23`、有序指纹 `c319827fa538576e5a7459228ad95befde8186ed6d11c28c9ff96ff7ad04f95f`。下列 12 个 ID 都在 New 的对应榜位；[同窗 DataCite 复取](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-21T16%3A00%3A00.000Z+TO+2023-06-22T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1) `total=692`、这些精确 DOI 均 `findable`，`registered` 从 06-22 01:04:02Z 到 01:18:52Z，作交叉证据而不是公开时刻。组合筛选按模型/多模态、训练与低精度、评估与理论、部署/Agent 题摘，不把整榜或 692 条异领域记录当逐篇审阅队列。

| 首批 exact v1 | 独立证据结果 |
| --- | --- |
| #19 [DynaQuant](https://arxiv.org/pdf/2306.11800v1) | §§4–6、8–9 和 Tables 3/6 支持训练敏感度、前次配置/分桶与差分的不同职责；Table 3 GPT-2 Medium 为 0.61% 相对质量下降、29.81 倍压缩、0.32% 压缩时间占比，不能签端到端恢复时间。Table 6 Alpaca CE 0.919 对 0.894 反驳无损叙事；故障是四模型模拟、各 10 次。准入、7 分和已写的证据边界成立，不签 Books PRE。 |
| #21 [RLGF](https://arxiv.org/pdf/2306.11816v1) | §4 将 roll-in 混合策略、rollout/guide 优势及算法切换分开。Table 1 的 IMDB 五 seed/CommonGen 一 seed，Table 3 的 GPT-3 guide 仅一 seed 且有方法低于 GPT-3；接受受限训练信号，不接受总体自动超过老师，guide/额外采样仍付费。6 分标准证据通过。 |
| #27 [NADO++](https://arxiv.org/pdf/2306.11825v1) | §§3.2/3.4、Table 1：局部 oracle 参数化的 forward-consistency 不等任意约束硬保证；对数误差组合须逐约束同分布及独立，弱依赖串联是另一支。动态 full T5-large 层 98.2% 对 96.7%，静态仍 96.7%，容量不配平。5 分通过。 |
| #53 [SPRINT](https://arxiv.org/pdf/2306.11886v1) | §§3.2–3.3、Table 2 与 Appendix B.6：轨迹内聚合已有指令、跨轨迹接续发生在离线价值目标；区分 Eq. 3 的动作价值与实际 IQL state-value 代理，后者不认证接得上。Table 1 实机每任务 25 条适配示范、5 试验，length 8 的 40% vs 20% 只是 2 vs 1 次。7 分证据通过，未验 PRE。 |
| #95 [INT4 training](https://arxiv.org/pdf/2306.11987v1) | §§3–5 的前向 Hadamard、反传两组低位表示和 leverage-score 抽样，及保持另一向 FP16 的对照，支持精度按路径分账。RTX 3090 与 A100 两层分开；训练时间百分比需上文纠正，不能标为本块全过。 |
| #125 [Task-Robust Pre-Training](https://arxiv.org/pdf/2306.12070v1) | §§2–4/Tables 1–3、附录 D：PoS 分组 BERT 与多模态 mask MAE 是上游代理，不能保证最坏下游；GLUE 某些任务改善、QNLI/SST-2/STS-B/MRPC 仍退，凸收敛论证不覆盖真实深网。6 分标准通过。 |
| #139 [MultiMon](https://arxiv.org/pdf/2306.12105v1) | §§3–5.1/Appendix D，先提表征冲突对、归纳再生成，最终以输出独立确认，不把候选 proxy 当错误。每组 100 对，固定后续流程、随机取四种生成器之一、两位作者盲标，80%/20% 是定向样本的诊断命中率。只保留安全评价需独立验证的边界，不采用复现异常的步骤；7 分证据通过，不签 Books PRE。 |
| #182 [Limits for Learning with Language Models](https://arxiv.org/pdf/2306.12213v1) | §§4–5/Theorem 2 按非退化分布或 MaxEnt 先验、固定有限前缀、特定假设空间与 uniform consistency 来读；反侧证明用 `Π⁰₁` 完全集，不把原措辞推广到与可学 `Δ⁰₁` 重叠的所有闭类，也不把例子当通用 LLM 或 verifier 的禁令。现稿「所构造的」限制合适；6 分通过。 |
| #186 [Fantastic Weights](https://arxiv.org/pdf/2306.12230v1) | §§4–5/Figs. 1–4、Appendix G：区分 prune/grow 规则、密度和更新周期。受测低密度下幅度基线往往不弱，VGG-16 与 EfficientNet 微调的 CSNIP 反侧需保留，不是结构化推理结论。5 分通过。 |
| #212 [Beyond Deep Ensembles](https://arxiv.org/pdf/2306.12306v1) | §§4–5/Figs. 3–4、Limitations：同为 DistilBERT 的 CivilComments/Amazon，与图像的 MultiX 结论不同，后者校准有显著任务依赖，accuracy 不等 signed ECE；Amazon MultiBBB 有例外，当前正文未作否定全部集成的断言。按榜只验 v1，6 分通过。 |
| #250 [DreamTime](https://arxiv.org/pdf/2306.12422v1) | §§3–4/Table 1–2：按 NeRF 优化进度调 TP-SDS timestep，不是训练新 prior；415 prompts、每 prompt 每对照 5 个评价，80.2% 只对应对 SDS baseline 的偏好，CLIP R-Precision 是单视图图文代理，不发几何证书。6 分通过。 |
| #252 [VisoGender](https://arxiv.org/pdf/2306.12424v1) | §3.4/Table 2/4/§5.1：resolution 适用于 captioner 和对比式模型，retrieval 对性别中性题没有唯一正确序，不能用 resolution gap 代代表性；二元外观及网上来源不可代表个人身份，且某些职业缺样并非随机。6 分通过。 |

## 代表性排除

- [#56 食品 NLP](https://arxiv.org/pdf/2306.11892v1)、[#88 分子发现](https://arxiv.org/pdf/2306.11976v1)：前者是领域任务/案例，后者属于暂缓范围；不以题名有语言模型计入。读 [#37](https://arxiv.org/pdf/2306.11846v1) 题摘及引言，认可其 MARL credit assignment，但既有训练任务的团队因果估计不提供当前语言 Agent 的工具、权限或执行接口结论。
- [#35 表格增补](https://arxiv.org/pdf/2306.11843v1) 对置空行/栏/单元的自训练确实改变数据湖补全方式，不排除其独立领域贡献；当前证据只验补全，不验跨表证据可信性、拒绝/验证、通用 RAG 或训练集筛选策略。若日级复核发现训练数据治理的直接适用条件，定点重开这项，不以「没做通用 RAG」作为所有数据管道的统一拒收理由。
- [#249 LMFlow](https://arxiv.org/pdf/2306.12420v1)：[维护者 News](https://github.com/OptimalScale/LMFlow#news)明示 03-27 工具制品、04-10 RAFT、06-22 论文；v1 §§2–5 的统一接口、案例、排行榜不构成新的隔离机制证据。确认不移除论文日期，不重计 RAFT。
- 安全/反证抽样：[#7](https://arxiv.org/pdf/2306.11748v1) 是既有 CHI workshop 风险讨论，未提出经对照的防护系统；不采具体操纵构想。[#154](https://arxiv.org/pdf/2306.12146v1) §§3–7 有用既存反例提名、NLI 数据地图和 GPT-3 人工修订形成诊断的真实增量，WaNLI 小样本约 30% 是有意挑出反例后的结果，缺固定面板/无建议对照。维持不采定量通用能力；请日级复核者定点确认是否作为小型 mixed-initiative 评价反例准入，不能单因非全自动或没有等预算胜率否决受限新证据。

交接：主线程请转 McClintock 修正 #95，再消化 #154 的准入复核建议。此回执不授权采纳草稿或共享写入；作者改了实质采用表述时只重开受影响证据。普通排除其余条、#388/#465/#480 及第二批不在这张回执。
