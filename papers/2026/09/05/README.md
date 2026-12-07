# Daily Research — 2026-09-05

**规范：** V3
**窗口：** 2026-09-04T09:00:00+08:00 ～ 2026-09-05T09:00:00+08:00
**窗口说明：** 依 2026-11-21 授权，只对既有 Daily 补查漏项，保留旧窗口、候选、日期、评分及有效证据。
**补充窗口：** 2026-09-04 ～ 2026-09-04
**冻结候选日期：** [补查前原窗口与候选表](../_sources/daily-20260905/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T21:52:00+08:00

## 1. 结论

原滚动窗中三个已确认家族保留两个：Agent 工具的权限与生命周期重要修订、分布式权重更新示例的正确性修订。FLT campaign仍排除：其规模案例没有隔离改变本项目长期机制的新结论，AI for Science也不在当前范围。原滚动窗没有计划内 arXiv 公告批次；扩至 09-04 自然日后，官方 Friday Sep04 公告可定点查漏，同事件已见于相邻旧日报的材料不重复收录。

旧两项的精确代码证据与独立结论有效：Kimi 的长期原则已有覆盖；checkpoint-engine 的确定性分片前提已写入 Ch35，本次不重复追加。增量新增六个家族，一项定点深入和五项标准审阅均经独立复核。本次未改 Books。最值得带走的判断是：KV 驱逐先把「保护原始输入」与「为生成历史评分」分开测试；缩小参与 attention 的 KV 热层不等于释放显存；同一裁判既指导重写又给结果打分时，分数上升不等于独立验收改善。

## 2. 来源覆盖

原检查时间为 `2026-09-07T11:32:46+08:00`。原滚动窗的 CSIG DOI 出版日是 Aug11，不因目录新增条目而改归属。Meta 的 Sep06 卡片与 [2609.03992v1](https://arxiv.org/abs/2609.03992v1)是同一论文；它未进入相邻旧候选表，本次在 09-04 事件上独立判断，不以“已重复审阅”排除：对照同时更换了 codec、对齐架构、规模及数据，不能隔离新的对齐机制或在线语音运行时，未达到长期贡献门槛。当前覆盖包含已有有效检查和新增自然日水位；分页、原始字段、筛选和证据详见[增量记录](../_sources/daily-20260905/SUPPLEMENT_20261121.md)及[官方日页计数](../_sources/daily-20260905/DISCOVERY_20261121.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 1,421 条日期过滤，无 09-04 北京日条目 | 已检查 | RSS 仅代表可观测公开入口 |
| SRC-ANTHROPIC | 官方 Research 与 09-04 [FLT](https://www.anthropic.com/research/formalizing-fermats-last-theorem) 原文；同候选仍排除 | 已检查 | 不把当前目录当完整归档 |
| SRC-GOOGLE-AI | 两家官方 RSS 各 100 条；DeepMind Publications 09-16 至 09-01；Google Research RSS 两项窗内均为暂缓领域 | 受阻 | §5 的两篇年份目录仍无首公开日 |
| SRC-META-AI | 官方 Publications 及 Text-Audiobox 具名索引与正文定点；该 09-04 论文在本次贡献筛选关闭，后发同卡不重收 | 受阻 | 当前索引重排，不能确认完整历史日截面或卡片上线精确时间 |
| SRC-QWEN | 官方中英 API 各 41 条，09-03 10:00 到 09-18 15:00；Qwen Code npm 无当日版本 | 已检查 | 无 |
| SRC-DEEPSEEK | 官方动态与 API 更新，08-21 与 09-10 夹住目标日 | 已检查 | 无 |
| SRC-MOONSHOT | 官方 Blog 和 github/npm 原件对读 Kimi 0.41.0；checkpoint-engine 两 merge 原项复用 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 沿用原证据的可见范围；按平台停止要求未重访、未换入口 | 受阻 | 只可用获准提供的官方目录导出或目标条目 |
| SRC-ZAI | 研究目录与 New Released 最晚均为 08-26 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Research 与 Publications 日期页第 1 页；09-19 后到 09-01 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 中文 Blog 当前汇入主页；Research 目录 11-05 后到 05-09 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | 官方 Paper 最新 06-29；Blog 具名定点及 MiMo Code 版本核查 | 受阻 | 当前 Blog 不提供完整可查历史日期 |
| SRC-MINIMAX | 官方模型 Blog 10-19 后到 08-13；Code 技术目录最早可见 09-19 | 已检查 | 仅所见日期目录 |
| SRC-ARXIV | 官方 09-04 Catchup 12 类同日组至末，按主题快筛、New/Cross 同家族去重；历史事件取 v1 | 已检查 | 不外推全学科召回 |

每周来源不在本次扫描范围。本次候选涉及的软件只读取作者的必要实现说明，未触发独立的框架发布、协议变更或会议批次调查。

## 3. 候选与判断

评分按 Design Delta + System Reach + Durability。修订的多个 PR 不增加家族数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi Code 0.41.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.41.0) | 2026-09-04T11:01:07Z | important_revision；与0.40同家族，不重复评分；实际改变危险命令保护、后台问题和恢复授权，Deep override | 深入完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) 的状态生命周期及恢复后的继续授权 |
| [checkpoint-engine #103 / #105](https://github.com/MoonshotAI/checkpoint-engine/pull/103) | 2026-09-04T09:59:29Z | 本窗两个merge归同一正确性修订家族；表列首个merge，另一个精确时间见正文；2 + 2 + 1 = 5，对受影响正确性保证Deep override；范围仅官方update example | 深入完成 | 整合：TRAIN-CHECKPOINT，[Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 的事务提交前提与单文件发布边界 |
| [Random Attention](https://arxiv.org/html/2609.03430v1) | 2026-09-04 | 同预算下分开测 prompt 保护、生成段选择及不可重述证据；3 + 1 + 2 = 6，核心反证局部深入 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#全局容量上限之前先保护结构边界) |
| [VestigeKV](https://arxiv.org/html/2609.03949v1) | 2026-09-04 | 在未来查询未知时，用 NoPE-MLA 既有分支筛热层，归档保留原始 KV；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单个 NoPE-MLA 模型上的选择器证据 |
| [DRACO](https://arxiv.org/html/2609.04094v1) | 2026-09-04 | 轨迹一次评分，再按 rubric 的引用把组相对优势重分配到 step；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留局部信用对照，不采用裁判归因为真值 |
| [AdaptiveSpec](https://arxiv.org/html/2609.02897v1) | 2026-09-04 | 分离每步候选树预算与有损验证的收益、代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限贪心配置，不改一般接受与提交约束 |
| [LEAP](https://arxiv.org/html/2609.03294v1) | 2026-09-04 | 冻结 world model 与规划组件，以配对对照分离终态描述损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖已知数值目标描述与受测环境 |
| [VeriPhy](https://arxiv.org/html/2609.03153v1) | 2026-09-04 | 同批候选中，引导重写的裁判与独立裁判对物理质量的评价不一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立评价器在该人口上的敏感度也未证实 |

## 4. 证据与知识整合

### [Kimi Code 0.41.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.41.0)

家族：SF-2026-MOONSHOT-KIMI-CODE-0-40。本次release commit为 `95478e8c7ba248fd2470d5bb151555ec7fedd19d`，不继承0.40的审阅结果。深入范围限三个真实行为变化；模式重命名和UI修复不作为重要性证据。

- `dangerous-command-ask` 在auto模式返回undefined，跳过这个内置guard；不等于所有policy无条件允许，也不证明外部隔离消失。
- detached问题不再绑定原turn，因此可跨turn等待；显式abort/dismiss及agent/session生命周期仍适用。直接回答内联上限为16,000 bytes，超过时回到文件或preview路径，不能写成所有回答都直接投递。
- 恢复subagent先验证持久元数据、对象类型、parent owner和运行状态。重建后仅当profile没有pinned permission mode时才采用调用者当前mode；固定profile是明确例外。

这些结论来自具体PR与固定源码，独立核查位置见新复核记录，不是本轮运行测试或生产安全证明。长任务需要脱离短turn，但更长的状态寿命会增加过期权限和悬挂任务风险；恢复内部状态不能代替继续授权，也不自动提供exactly-once。

**Books：已有覆盖。** AGENT-PLATFORM 的“Serving结束不等于Agent任务结束”区分KV、Context、AgentRun和Memory；“执行连续性”要求核验外部状态、副作用以及Policy plane的继续授权。AGENT-TOOL-CALLING [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 已区分proposal、authorization、policy与approval。具体auto选择、pinned例外与16,000 bytes上限属于此版本事实，保留日报即可，不改成跨产品规则。

### [checkpoint-engine #103 / #105](https://github.com/MoonshotAI/checkpoint-engine/pull/103)

家族：SF-2026-MOONSHOT-CHECKPOINT-ENGINE。#103在 `2026-09-04T09:59:29Z` 合入 `fee5a53e673d5865dd8770347a22fc3eee541158`；#105在 `2026-09-04T14:06:24Z` 合入 `03126b8130e79e44f1869c7ff9e809300fb12cb9`，两个事件均落窗并已审阅。#103首次讨论在Aug24，当前latest release仍是Jul04的v0.4.2。

逐rank切分本地文件列表看似简单，但不同枚举顺序会产生重复和遗漏。#103先排序再切片，其正反序枚举测试针对相同文件集合；不能推导各节点文件集合或内容一致。#105在目标同目录写临时metadata、flush和fsync文件后replace，避免单文件截断可见；没有目录fsync、全体weights联合事务、多writer协调或远端文件系统保证。PR文字中“更清晰load错误”没有对应实际patch，本轮拒绝采用。

**Books：整合。** Ch35原先已有共同step、manifest验证和原子提交，但“each rank writes owned shards”未展开ownership如何在枚举差异下失效。现已在“Checkpoint应像事务一样提交”中用两个rank/四个文件的例子补足共同集合、稳定排序与完整性验证的关系，并收窄单文件发布的保证；自检与primary入口同步。知识owner仍为TRAIN-CHECKPOINT，没有新增独立框架小节。代码只作静态核验，未执行作者测试。

上面两段是旧滚动窗的原始证据与处置。以下为本次自然日补充，均使用公告当时的精确 v1；没有复现实验。

### [Random Attention](https://arxiv.org/html/2609.03430v1)

§4.1、§5.1/Table 2 与附录 F 将每头总 KV 预算、触发条件及缓冲对齐；在此前提下，对比是否显式保护 prompt，以及剩余生成段用随机、recency 还是评分。固定预算保护 prompt 后，原本会丢较多 prompt 的 selector 补回最多，随机也可在所测多个推理配置接近强基线；这解释了为什么原表中的差距不能全归给评分公式。真实生成的输出长度没有固定相同，命中质量不能算等推理工作量。§5.2–5.3 的分头干预与脚本化事实探针显示：当事实只出现一次、模型不能重述时，随机可丢失目标，而累计 attention 的 R-KV 可保住它。判断只适用于所测负载和保留预算，不是“随机总是等价”。§6 的服务吞吐不是上述准确率实验，且未作为并发 SLO 证据采用。**Books：已有覆盖。** Ch45 已采用同容量先保护结构再比较 selector，亦已区分任务答案正确与证据被保留；这份新反证补充具体对照，不另写实现捷径。

### [VestigeKV](https://arxiv.org/html/2609.03949v1)

§3–4、Tables 5–6/8、§8：Kimi Linear 的 NoPE-MLA 用既有 64 维分支提出不依赖未来 query 的行显著性，回读再用当前 query 与索引。32× 是参与 attention 的热层大小，默认仍在 GPU 保存所有未被选的原值，另计索引扫描及回读；host variant 才换取 HBM，且新增搬运。匹配层数的 Kimi Linear 与 DeepSeek-V2-Lite 对照中，相同筛法对 RoPE 明显更差；模型本身也变了，不能把它当只开关 RoPE 的因果证明。病态查询仍可能漏召回，row 可访问不等于每步访问到，原文没做标准长上下文套件或生产时延回归。**Books：仅报告。** Ch45 已把热层、原值归档及 recall 代价分开；新分支暂是局部实现选择，不改长期约束。

### [DRACO](https://arxiv.org/html/2609.04094v1)

§3、§4.3 与 §6：动态 criteria 在训练中随 rollout 更新，每条完整轨迹按对应 rubric 判分并由裁判引用 action step；再将轨迹级 GRPO 优势按带符号的 step 权重分配给其中 token，控制长步骤不因 token 多多拿信用。AppWorld TC 的 p³ 消融中，同样新增 step credit 对固定 rubric 是 −3.7 TGC 点、对动态 rubric 是 +1.4 点；价值在 criteria 能区分动作，不是越细越好。裁判调用与 rubric 生成仍要成本；终局成绩不能判定每一步归因正确，也缺人评逐项一致性。**Books：仅报告。** 该训练对照不改变 Ch33 对 rubric 代理、真实验收与局部信用的分责。

### [AdaptiveSpec](https://arxiv.org/html/2609.02897v1)

§3–4/Tables 1–2、§7：draft 置信度与近期接受史改变树深、宽和节点总数；target 对不匹配的候选，以该 token 概率与 top-1 概率比值决定是否有损接受。单 A100、batch 1、greedy、SGLang/EAGLE-3，三个约 8B 模型与三项数学/代码任务的析因对照中，Qwen3-8B 固定树只开有损规则，平均接受长度上升而实测吞吐下降；组合路径中 DeepSeek-R1 蒸馏模型也只保留约 93% 基线任务准确率。此吞吐测量不考察服务 SLO；TALON、FLy 是作者适配，不代原实现。**Books：仅报告。** 质量和总成本须分别实测，不能把该 greedy 实验转成分布保持、并发或 SLO 保证。

### [LEAP](https://arxiv.org/html/2609.03294v1)

§IV、§V-C–E/Tables I–III、VII、§VI：通过冻结 LeWM 展开完整 action horizon，以目标 latent 与末端窗口的数值描述共同评分。固定 proposal、优化器、候选数量、动作投影与配对初始条件，50-trial 四个模拟域由纯 latent 目标的 91.0% 到加终态项的 96.5%（未加权均值）；再组合阻尼反退为 94.0%。这比整套系统和 CEM 的结果更能区分终态项。数值目标描述及训练过的 readout 不是从任意画面免费得到，反传规划与环境交互均计费。**Books：仅报告。** Ch25 的规划合同仍要求目标支持和实际 feedback；不授未见域或物理控制安全。

### [VeriPhy](https://arxiv.org/html/2609.03153v1)

§5.5/Table 6、Fig.14 与 §7：同一 589 个 Cosmos3-Nano clip 的重写前后样本中，触发并指导重写的 VeriPhy 自评把触发组 87 条中的 63 条判为改善；独立于重写回路的 VideoPhy-2 AutoRater 联合分仅 +0.3 个百分点，困难子集 −0.5，PC 维度也无相同增益。不能区分「独立裁判对目标缺陷不够灵敏」与「只改善被优化的分数」；少数人工筛出的例子也不能消除该混杂。开发集的 defect recall 不等于 precision，不能与此独立验收混作一个指标。**Books：仅报告。** 不采用“已验证物理改进”，保留独立且对目标缺陷敏感的验收要求。

## 5. 缺口与下一步

外部日期/入口限制如下；本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件如下；共用材料只请求一次，见共享来源记录：

- 腾讯混元平台此次不复访或改用其他入口。现有截图只覆盖九条窗外记录，不支持零更新；若收到获准提供的官方目录导出或当日原始条目，只定点重开该身份。
- Meta 现行索引列表非稳定日期归档，小米 MiMo 当前博客目录也不具备逐卡可归属的 09-04 历史分页；只对已确认的 Text-Audiobox 家族去重和 06-10/09-03 的具名窗外事件作处理，不用这些目录证明零遗漏。若拿到相应官方日期目录、原始 feed 或带日期发布正文，按来源定点重开。

- [Securing Multi-Agent Systems: An Empirical Analysis of Security Prompt Hardening and Residual Risks](https://research.google/pubs/securing-multi-agent-systems-an-empirical-analysis-of-security-prompt-hardening-and-residual-risks/)：具名prompt-hardening对照与多轮残余风险值得候选判断，但官方只有年份，无下载或稳定论文标识。
- [Beyond Vector Similarity: Hierarchical Context-Aware Graph RAG vs Standard RAG in Enterprise Code Migration](https://research.google/pubs/beyond-vector-similarity-hierarchical-context-aware-graph-rag-vs-standard-rag-in-enterprise-code-migration/)：依赖图上下文与结构质量/复杂度取舍有具体增量，但同样无法确定首次公开日。

已检查官方详情、Crossref、DataCite及精确标题/作者检索，未取得匹配日期；Scholar、arXiv API和历史快照失败不作无结果证据。需要其中任一项的带日期原始发表记录，或证明在Sep04 09:00+08以前已公开的同身份记录；材料到达时只定点重开对应身份和归属判断。没有用GCS对象创建时间冒充公开日期，也没有把两项未经归属和正文审阅的内容计入两个正式候选或写入Books。具体路径见来源核查。

旧两项已有独立核验；本次新增六项的来源、日期、证据与 Books 处置均独立复核，无普通待办。原 FLT 证据保留，不在候选表重计。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

补窗核对六个 v1 主分类 New 和各自的关键方法、对照、限制。Random Attention 的不可重述证据反例定点深入；其余五项只标准审阅。明确 VestigeKV 热工作集压缩并非总显存释放，AdaptiveSpec 只保定性速度方向，VeriPhy 不能以同裁判优化宣称物理改进。实际对照 Ch45 先保结构再分配容量及冷归档开销，没新增持久缺口。抽查 Text-Audiobox（由旧“已经收录”纠正为本窗贡献关闭）、FLT、Kimi 去重与日频水位。原两项、原窗口及 §4 证据逐字一致；V3、链接和差额检查通过。

原复核覆盖固定源码、pinned 例外、16,000 bytes、update example 的作用域，以及 Ch35 事务提交和 Ch84 继续授权的实际落点。原窗口验收不代替自然日补充终审。
