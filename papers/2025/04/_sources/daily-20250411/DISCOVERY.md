# 04-11 Daily：04-10 官方原榜与首批准入

## 原榜和窗口

- 北京 2025-04-10 全天，即 `2025-04-09T16:00Z` 至 `2025-04-10T16:00Z`（右开）。[历史 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的周三纽约 20:00 对应周四北京 08:00，只用于解释日期；首批 arXiv 以实际原榜定公告日。
- 实取 [04-10 10:02:15Z CS 官方原榜](https://web.archive.org/web/20250410100215id_/https://arxiv.org/list/cs/new)、[同日 03:51:22Z 第二次重放](https://web.archive.org/web/20250410035122id_/https://arxiv.org/list/cs/new)，正文均 2,005,945 bytes，SHA-256 `fa689b13331b5967fce7cb891768e35144f54061c8123382b874df14c173623b`。页头 `Thursday, 10 April 2025`；New 367、Cross 47、Replacement 265，合计 679。CDX 只定位快照，不用 Catchup；不把提交字段当公开日。
- 首轮于原榜 New/Cross #1–414 用标题与合同分类交叉发现：`KV cache / speculative / attention / GPU / parallel / accelerator / LLM or Transformer / retrieval-augmented / reasoning / Agent / world model / vision-language / multimodal / diffusion / language-action`；取 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的交集后读下方具名完整题摘。以下并非 414 条逐项审阅；Replacement 和补充主题尚未关闭。

## 首批准入交接

[七项和两排的初始独立校准](INDEPENDENT.md#首批准入)已通过。下表保留当时准入的主要理由；[七项正式独立回读](INDEPENDENT.md#首批七项正式证据与-books-决定)已签，日级覆盖未签。

| 来源与版本 | 贡献与下阶段要核的条件 |
| --- | --- |
| New #28 [异步 KV 预取 v1](https://arxiv.org/abs/2504.06319v1) | **拟 3+2+2=7。** 当前注意力执行时提前读下个消费阶段所需 KV 到 GPU L2，用带宽空档做计算/搬运重叠，而非改变已存 KV 的语义或容量。对照须确认同 H20、访问阶段、序列长度/批量、可用 L2 和带宽、FA3 配置；分别看 attention 局部与作者所谓 E2E 吞吐。v2 为 11 月提交，不用于本窗。 |
| New #65 [Unifying AR and Diffusion-Based Sequence Generation v1](https://arxiv.org/abs/2504.06416v1) | **拟 3+2+2=7。** 逐 token 位置的噪声日程把 AR 与传统离散扩散作为特例；absorbing/uniform 的混合再给历史修正路径。核 attention mask 下哪些历史能复用 KV、修正何时作废旧状态，和评估的质量、步数、缓存/计算代价；不拿 v2 替换 v1。 |
| New #68 [SPIRe v1](https://arxiv.org/abs/2504.06419v1) | **拟 3+2+2=7。** 长短输入混合时，仅缩短 draft 可能压不住 KV 开销或伤接受率；原文把静态稀疏注意力、裁剪初始化与 feedback memory 一起纳入 draft。摘要明确报告的是 modeled throughput，要拆成本模型和实测、同 target/预算及长短条件；不把模型倍率写成服务实跑。 |
| New #153 [SVIP v1](https://arxiv.org/abs/2504.06606v1) | **拟 2+2+2=6。** 从执行视觉任务的程序块取得分步监督，再训练多维视觉过程 RM；改变的是生成和核验中间标签的接口。核程序结果如何对齐语言 CoT 步骤、错误标注与不能程序化的任务、同候选预算下的收益和全部生成/评分费用。 |
| New #359 [A Sober Look at Progress in LM Reasoning v1](https://arxiv.org/abs/2504.07086v1) | **拟 3+2+2=7。** 原摘将解码、模板、seed 和软硬件对小基准的敏感性做成受控反证，再回测 SFT/RL 的泛化与过拟合。核哪些因素真正单变、每个样本和 seed 的人口、相同基底和生成预算；不把该 RW/数学评测写成所有 RL 只能小幅获益。只读 v1。 |
| OpenAI [BrowseComp 官发](https://openai.com/index/browsecomp/)与[随页作者 PDF](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf) | **拟 2+2+2=6。** 困难检索与低成本核对可分开，但短而单一的答案和按旧模型难度筛题改变了评价人口。核构题、1,266 题与人核子集口径、浏览/无浏览和测试时预算，区分持久检索能力与长答案、开放用户分布。RSS 原字段北京时间 04-10 18:00；[arXiv v1](https://arxiv.org/abs/2504.12516v1)的 04-16 是后续提交，不移归属。 |
| Seed [官版论文卡](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning)与 [`a3f31f2` 固定初稿 PDF](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf) | **拟 3+2+2=7。** 完整题摘给出 200B/20B active 的受限 RL 规模与超出数学/代码的评价；正式审阅只在固定初稿核可复用训练/长输出设计，分开 MoE 基底、训练预算、评估和泛化，不从榜分倒推归因。[日期组合](SOURCES.md#已取得的机构原件)以官卡 04-10 为公开日期，初稿 `release` 事件和文件一致；04-14 Blog 与后改稿不并作本窗证据。 |

## 代表排除与具名待查

- New #1 [FAIR data framework assessment v1](https://arxiv.org/abs/2504.06268v1)：摘要是开放科学数据框架的参数比较，13 套框架分 36 评价轴；与 FAIR 机构同名词无关。未声称可复用的大模型训练/推理或评估机制，范围排除。
- New #330 [Transportation Safety RAG v1](https://arxiv.org/abs/2504.07022v1)：完整摘要把现有 RAG 应用于有限法规语料与本域文档问答，跨系统配置的任务结果不构成新检索机制或通用失效反证；范围/贡献排除，不据此排除 RAG 主线。

## Kimi-VL 追加准入交接

- **日期与身份：** [当窗 GitHub 公开实档与固定首稿](SOURCES.md#kimi-vl-公开日期与固定首稿)把仓根和技术稿页面绑定到 `e4df4e7`，北京 04-10 02:24 已公开。不要用不在本原榜的 arXiv v1 提交或权重上传时间推论文归属；PDF、模型卡和两权重同一家族，独立 MoonViT 并未在窗上传权重。同日后更新只保版本差额。
- **2+2+2=6，标准完成。** [标准证据](EVIDENCE.md#kimi-vl-固定初稿视觉编码与语言-token-预算分开)已核固定首稿和同窗模型实现，分开预处理缩放、视觉编码、2×2 后语言位置和评估成本；Ch23 已有覆盖。[正式独立回读通过](INDEPENDENT.md#kimi-vl-与-moc-system-正式证据)。

## 停点

首批七项正式和两项代表排除已签；Kimi-VL 与 #482 MoC-System v3 正式回读已签。Ch54/Ch36 各整合一段，[独立 POST 通过并释放写权](INDEPENDENT.md#ch54-和-ch36-实际写后复核)；Ch24/Ch23/Ch35 已有覆盖。不扫普通 Replacement、Weekly 或 Catchup，不开混元。

## 具名 Replacement 停点

- 目标原榜 #415–679 中仅按 `KV cache / paged attention / speculative decoding / FlashAttention / LLM serving / large language model parallel / MoE / collective communication` 做一轮系统名称查漏。实际具名 #438 [FuseMoE v4](https://arxiv.org/abs/2402.03226v4)、#478 [MoE Survey v3](https://arxiv.org/abs/2407.06204v3)、#482 [MoC-System v3](https://arxiv.org/abs/2408.04307v3)；不把其余替换送审，不把题摘当版本差分。
- #438 [FuseMoE v3](https://arxiv.org/html/2402.03226v3) → [v4](https://arxiv.org/html/2402.03226v4)：两版标题、机制段、公式、表和图注按 DOM 去空白后比较，237 个相同结构块仅 §4.2 Fig.4(c) 解释段多一条实现/基线仓超链接；缺失模态实验、每模态 router 和熵损失论点未改。直读[链接指向的作者仓](https://github.com/aaronhan223/FuseMoE)，当前有核心/评测实现与 README，不等本窗发布记录；公开 API 对 issues/releases 返回 403 rate limit，停止该端点，未绑定当窗新实现行为或实验，不将链接增量当独立技术发布。待独立回读代表排除。
- #478 [MoE Survey v2](https://arxiv.org/html/2407.06204v2) → [v3](https://arxiv.org/html/2407.06204v3)：标题收窄到 LLM，重编号与文献排版较多。去引文后 §V 系统正文归一哈希两版同为 `f1a1ba6ea70f3c59ee1be8e2a7d288730e810cd0f3f5436f1b062e7d40cfbbe1`；§IV Tables II/III 实增 OLMoE 和 DeepSeek-V3 两行旧模型配置、榜分，不是新实验，不能从横表推同预算优劣。定点看 computation/communication/storage 与展望，未见改变系统设计结论的新增机制，排除并交独立回读。
- #482 [MoC-System v2 §§3–6](https://arxiv.org/html/2408.04307v2#S3) → [v3 §§3–6](https://arxiv.org/html/2408.04307v3#S3)：专家轮流/按负载选择、两级 PEC 及三缓冲已在 v2；v3 §5.2 转述节点 agent 和 snapshot/persist/recovery 状态流，不把三缓冲说成当日新机制。**重要修订深入完成，不重复评分。** 新的是 §§6.2.4–6.2.5 模拟/模型和 §6.3.4 中途注入中断的 OLMoE 微调；见[版本实证与 Ch35 对照](EVIDENCE.md#moc-system-v3只报新增失败实测和模型边界)及[正式独立回执](INDEPENDENT.md#kimi-vl-与-moc-system-正式证据)。不把替换队列当全部新论文审阅。

## 有界主题查漏与第二批交接

- 在原榜 New/Cross #1–414 和首轮 12 类交集追加标题同义词：kernel、inference engine/serving/efficiency、throughput、context extension/compression/length、low-bit、weight quantization、expert parallel、视觉 token/reasoning、world model、VLA、agent memory/orchestration、retrieval augmented、agent/LLM benchmark。与首批 KV、SPIRe 及代表排除 #330 去重；对以下六条回读完整 v1 题摘，并只在改变判定时进对应机制或表。停止往分类的无关标题扩扫。
- #79 [Premise Verification v1](https://arxiv.org/html/2504.06438v1)：**拟 1+2+2=5**。将错误前提的检测前移，结构化语义分别供检索与真假判定，并把核验结果入回答；Table 1 的组合对比有检索改写与分类器输入的反侧，不是一般“RAG 降幻觉”。标准核检测 F1/accuracy 与是非回答计分分母，不将数据集的二元答案外推开放生成。
- #130 [NeedleInATable v1](https://arxiv.org/html/2504.06560v1)：**拟 2+2+2=6**。位置指令和语义问题两套任务、平面/横向/层级表及 HTML/Markdown，Table 1 存在语义问题明显好于坐标定位且 1M 标称上限不保证定位的反例。标准核样本生成、长度和格式、是否能靠模板或内容泄露、训练对照预算，不进入无关版本。
- #190 [RAGME v1](https://arxiv.org/html/2504.06672v1)：**拟 2+2+2=6**。在预训练视频扩散加入检索运动示例作为可替换条件，区别文本检索问答、复制参考视频和 test-time 优化；标准核运动与外观分工、检索库/额外编码费用、实际失败，不把论文声称可迁移的模型范围当已验证。
- #250 [Arm-membench v1](https://arxiv.org/abs/2504.06813v1)：**范围排除**。Armv8 SIMD 的 CPU 微架构吞吐诊断，有取指/译码与缓存约束，但未绑定 LLM 算子或服务瓶颈，不可借 throughput 关键词纳入。
- #360 [KG-LLM-Bench v1](https://arxiv.org/html/2504.07087v1#S6)：**拟 1+2+2=5**。同子图的序列化、匿名化与 exact match 可分账，JSON/边表的排序依任务变化，token 数也不等；标准核固定子图与分组、费用以及格式和长度不能单独归因。不是报告新检索/训练机制。
- #365 [Neural Motion Simulator v1](https://arxiv.org/html/2504.07095v1)：**拟 2+2+2=6**。状态/动作递推误差与策略优化最低预测窗口分开，Table 7 在同算法口径有达到和未达到的任务；保确定性模拟、短长窗口差别，不延伸到开放世界或实机。只标准核原件 §§3.3–3.6 和表，不扩 RL 算法比较。
- [本节五项准入与 #250/#438/#478 三项排除](INDEPENDENT.md#补检五项准入与三项代表排除)、[五项正式证据与 Books 对照](INDEPENDENT.md#补检五项正式证据和-ch25-写前复核)均已独立签收；#482 不重开。Ch25 已按 PRE 写入，待[实际 POST](BATCH2.md#ch25-写后交接)。有界查漏和三个具名 Replacement 已按约定范围执行，不扩成 679 条逐项。仅实质具名反证才重开相应记录。

## 日级验收交接

- **原榜边界：** [原榜和窗口](#原榜和窗口)是北京 2025-04-10，New 367 / Cross 47 / Replacement 265；对 New/Cross 执行上述十二分类主题与有界名称查漏，对 Replacement 只核 #438/#478/#482。十四项正式证据均有独立逐项回执；其中 #482 是重要修订，不重复评分。
- **代表排除：** 首批 #1（开放科学规范、非 FAIR 研发）及 #330（运输法规域 RAG、无通用机制增量）；补检 #250（Arm CPU 带宽诊断、无 LLM workload），Replacement #438（增加作者仓链接，无当窗新机制）及 #478（综述加 OLMoE/DeepSeek-V3 旧记录、无新对照）。两批均已独立签；机构代表排除另见 [Max Plan](SOURCES.md#已取得的机构原件) 与 [Vertex 集成稿、Cloud Next 回顾](SOURCES.md#补查的机构目录)。
- **来源停点：** [已核切片、具名排除及外部缺口](SOURCES.md#日级来源停点)可直接评审；未搜全机构、未绕限流、不代相邻日、不重查混元。
- **剩余签收：** Ch54/Ch36 的 POST 已过；Ch25 单段实际 POST 和本日覆盖/整体验收仍需非作者签。作者不将本交接写为完成。
