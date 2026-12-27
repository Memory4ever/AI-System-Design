# 2023-02-01 Daily：非作者整日复核

复核者：03-03～03-12 写作子任务（未写本日报或其 Books）。实读[作者冻结稿](../../01/README.md)，窗口仅北京 2023-01-31；§3/§4 各 43 个唯一材料、链接逐项一致（33 个 arXiv v1、9 个 arXiv 修订、1 个 OpenAI 发布）。

结论：未通过。本次核验支持已审的大部分证据和五处 Books 实物，但新日期线索、版差表述和回执链接需要定点处理。不重跑 43 项。

## 影响验收的问题

1. **#186 [Progressive Prompts v1](https://arxiv.org/html/2301.12314v1) 的更早公开线索。** [OpenReview 官方搜题响应](https://api.openreview.net/notes/search?term=Progressive%20Prompts%20Continual%20Learning%20for%20Language%20Models&limit=4) 有 `ePMcmz8Enn`：签名和写者是 arXiv 共同作者 Amjad Almahairi，入口为 `OpenReview.net/Archive/-/Direct_Upload`，当前 `readers=["everyone"]`，`cdate=tcdate=mdate=tmdate=1675012246842`（2023-01-29 17:10:46.842Z／北京 01-30），`pdate` 缺失，摘要同核心且指向具体 PDF。它不是 ICLR 的 `UJTgQBc91_`，也不是仅转链 arXiv 的 `p4aPO8vZSs`。主页和 PDF 遭验证挑战，按 ID 查询没有取到该笔正文，尝试原附件与 API PDF 均未得到可比全文。只恢复带当时公开依据的附件，与 arXiv v1 比较实际差异；或将此家族从 §3/§4 正面证据中隔离为本窗日期保留项（不进 Books、不支撑无遗漏），仅当新证据到达重开。若确认只有早公开同核心版本，按重复关闭，不生成 1 月日报。方法证据本身通过：v1 Table 2 的 1000 样本/类、15 任务及正反效应和现稿一致。
2. **#853 [FO(M) v3](https://arxiv.org/html/2210.02671v3#S4.SS2) 的父版差额写得过大。** [v2 §2.3 定义 4 与 §4.2 Lemma 1/证明](https://arxiv.org/html/2210.02671v2#S4.SS2) 已定义 column uniformity，已有逐 token 列结构、布线及「列大小乘 n」。v3 可报告的实差是把重复有限子图 K 和连边分类明确写入构造，特别给出因果掩码的方向比较并细化 §5 推导；不能说列一致性或逐位置展开是本次新增。需同步缩窄 §3/§4；固定精度、单次函数评价、不外推训练或运行性能的边界可以保留。
3. **引用的回执链接。** 日报正文指向 Books 的路径有效；从 `_sources/daily-20230201/` 到 Books 应使用 `../../../../../books/`。冻结时发现 `BOOKS_POST_CORRECTION_LAGRANGE.md`、`BOOKS_PRE_INDEPENDENT_LAGRANGE.md`、`PIPE_BD_PRE_INDEPENDENT_LAGRANGE.md`、`PIPE_BD_POST_INDEPENDENT_PAULI.md`、`SECOND_INDEPENDENT_LAGRANGE.md` 含实际打不开的四层 Books 相对链接。请由作者/协调者修正或对已修版本读回；我通过日报的正确路径检查了实际 Books。

## 已核证据和排除

- 两份原榜页头均为 `announced Tue, 31 Jan 23`，实体结构一致；42 个具名 ID 在两榜位置相同。New/Cross/Replace 以原公告定日，主题筛选不等全量 1,017 项逐篇审阅；DataCite 仅用作日期及查漏。#609 从 [v1 版史](https://arxiv.org/abs/2301.12596v1) 与 [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2301.12596) 重取重算，名义最早公告 01:00Z 和原 `registered` 02:31:22Z 均在北京 01-31。九个本窗修订的精确版次均与原榜和当期提交记录一致，不拿提交当公告。
- 首七项沿用 [四篇证据](SECOND_INDEPENDENT_LAGRANGE.md)与[三项证据](SECOND_INDEPENDENT_PAULI.md)，复查改稿已接上配对/先验、EmbedDistill 联合匹配、BLIP-2 分阶段、RePlug BPB 与 §7.1/Fig. 4、classifier 的限定评价。未重复不受影响的附件。
- 其余原始版实际取精确 v1：DECKARD（Table 2 的同环境 2.6M/32M）、SEGA（概念门控及人工共识限制）、MQAG（Table 1 的两人口反向）、Pipe-BD（Fig. 3 与 Tables I–II 的教师依赖及一轮成本）、Attention Map Reuse（指定 Conformer 的 QK/V 分责）、Vision-Language Relabeling（过滤和训练效果不等物理事实）、Specializing Smaller Models（目标算术与 BBH 反向）、SMDP（同类批均值）、Context Mixing（Tables 2–3 不同干预人口）、Slot Attention（Table 2 和额外优化预算）。
- Minority Guidance、AudioLDM、Tagging before Alignment、Make-An-Audio 的各自限定对照成立：恢复差代理、前置音文监督、保留原帧和伪标签不是时间/声源真值。只取普通环境声、语音的论文文字和统计，不取示例媒体。LM Crawler 的精度和产出反向；ERA-Solver 的阶数/NFE 正反；GALIP 的同配置和跨数据分离；Looped 的固定模型和额外控制状态；无配对 TTS 的文字和参考向量条件均已核。#458 [v1](https://arxiv.org/abs/2301.12935v1)仍可读；官方 [v2](https://arxiv.org/abs/2301.12935v2)标撤回及 Typo Error，无 v2 正面证据或 Books，也不将撤回扩到本窗有效 v1。
- 末批七项已核：Supervision Complexity 的核假设与 Table 1 容量反侧；OPTICAL 的 Somali/French MAP 反向及首召回条件；SGSAcc 的两个分母和 NLI 限制；标签平滑与蒸馏的预测熵异向；Facet 模板覆盖代理不等问后检索；Student–Teacher Deviations 的后段效应与固定调参反例；ESC 的 HM3D/RoboTHOR 反侧只限普通仿真。均有实际确版表或方法依据。
- 前八个重要修订对读明确：ByteTransformer 的额外 encoder 支持和缺测；Complexity-Based Prompting 的小底座和非数学反例；OPT-IML 的 1.3B 零样本/32-shot 反向；Discriminator Guidance 的额外 latent 实验与小步数边界；StructureDiffusion 的普通生成统计不替对象绑定；Zero-shot-CoT 的未知 InstructGPT 参数纠错；Mega WMT16 的标注/双向指标；低秩偏置的有限历史边界与固定步长。末项 #853 的 reframe 见问题 2。
- 代表性范围/减量抽检：#43、#163、#243（一般系统），#44、#339、#450（领域用途），#69、#227（相关但没有机制/可比反证）。重要的未收 Replace #806（DIVISION 同 2-bit/Swin 关键对照无新增）、#972（Dr.Spider 主要表及段落无变化）、#1008（OOD PEFT 关键表和段落一致）已对读，接受不重列。其余明确排除未逐篇核，安全范围外及暂停 Hunyuan 不展开。

## 覆盖和 Books

- §2 和 §5 对 Google/DeepMind、FAIR 缺失历史载荷及其它具名机构现行/仓库切片的隔离成立；不是完整覆盖或无遗漏承诺。腾讯混元未复查，只有解除暂停才可恢复。
- 五处实物已读回：Ch23 冻结桥接两阶段、Ch24 配对与部署先验、Ch38 教师激活与局部更新、Ch76 EmbedDistill 联合匹配与部署索引分离、Ch76 RePlug 的离线教师和部署概率混合。[原 POST](BOOKS_POST.md)、[Ch76 修正 POST](BOOKS_POST_CORRECTION_LAGRANGE.md)、[Ch38 POST](PIPE_BD_POST_INDEPENDENT_PAULI.md)可复用。没有权限据此修改 Books，未触及共享书稿。
- 实跑 `python3 -B scripts/validate_research.py --report papers/2023/02/01/README.md` 和 `git diff --check` 通过，但不代语义验收。后续仅核上列变动及实际 §6、状态、候选计数。
