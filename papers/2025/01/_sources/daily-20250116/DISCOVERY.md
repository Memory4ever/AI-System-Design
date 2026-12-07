# 2025-01-16 Daily 发现与准入

- 窗口：北京时间 2025-01-15；对应 UTC `[2025-01-14 16:00, 2025-01-15 16:00)`。发现起查：2026-12-02 10:55 +08:00。
- 自原始来源独立重建；未引用历史 Weekly 或相邻日报的选题。仅查每日源及实际触发；不访问、重试或替代 `SRC-TENCENT-HUNYUAN`，也不查询或替代 Google/OpenReview 的 `FDruZlKWUb` 家族。
- [arXiv 2025-01-06 官方公告规则原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：纽约时间周一 14:00 至周二 14:00 的提交最早于周二 20:00 公告，最终 ID 不在公告前分配，且审核可造成延迟。本窗对应最早界为 `2025-01-15T01:00:00Z`（北京时间 09:00）；[DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)区分 `findable` 登记与草稿创建。下列组合只限定 arXiv v1 公告日期，不声称官方精确发布时间或全球首次正文公开。

## 发现入口与停止点（首批）

| 入口 | 实际操作与停止位置 | 用途和局限 |
| --- | --- | --- |
| SRC-ARXIV / DataCite | [当窗 DOI 登记宽身份单页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-01-14T16%3A00%3A00Z%20TO%202025-01-15T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000)：HTTP 200，返回 756 条，`meta.total=756,totalPages=1,page=1`。在清单 12 个类别中用模型/训练、推理/系统、多模态/物理行动、RAG/Agent 主题及同义词收窄，去重按 arXiv ID；本批逐条回到 exact v1 摘要和 DOI。 | 756 是全学科登记身份，不是当日论文、题摘工作量或候选；查询无法捕捉跨日/更晚登记，不将剩余身份默认为排除。 |
| SRC-ARXIV 日公告 | [cs.CL 日公告请求](https://arxiv.org/catchup?subject=cs.CL&date=2025-01-14)返回 HTTP 400，官方明确仅开放过去 90 天；[cs.CL 月榜](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=2000)返回 2025 年 1 月 1,361 条，非日期证明。 | 月榜只作按主题查漏，不写成全量日公告已恢复。 |
| SRC-MINIMAX | [官方技术发布](https://www.minimax.io/news/minimax-01-series-2)页标 2025.1.15；技术报告 `2501.08313v1` 在当窗已组合确证，首发报告与模型发布合并一个家族。 | 官方公告披露 hybrid attention、MoE 和长窗效率；不把作者指标当通用服务保证。 |
| 补检：Hugging Face | [Jan 14](https://huggingface.co/papers/date/2025-01-14)、[Jan 15](https://huggingface.co/papers/date/2025-01-15)浏览到各页 Previous/Next；回正文核身份及日期。 | 社区展示日不是首公开日。能早于、晚于或恰逢北京时间窗口，不能直接照录。 |

## 首批题摘准入（待独立 PRE，未开展全文审阅）

以下 exact v1 作者摘要已读完；每条 exact DOI 记录均为发布方 arXiv、登记方 `arxiv.content`、状态 `findable`，唯一 `Submitted (v1)` 均落在上述公告批次提交区间。下表原始时钟均 UTC；不以 `created` 上界。

| 精确材料 / 登记原件 | UTC Submitted v1 → registered | 题摘判断 |
| --- | --- | --- |
| [MiniMax-01](https://arxiv.org/abs/2501.08313v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08313) | 01-14 18:50:05Z → 01-15 02:51:45.000Z | 拟入选。长窗下 full attention 计算/状态增长 → 大规模 Lightning Attention+MoE 的可实现性及模型/系统共同伸缩 → 比较混合层是否能够保留质量，以及何种长度评估真的支持使用。初评 2 + 3 + 2 = 7；`MODEL-LONG-CONTEXT`。 |
| [Chiron](https://arxiv.org/abs/2501.08090v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08090) | 01-14 12:57:40Z → 01-15 02:46:07.000Z | 拟入选。混合在线/离线负载只有粗粒度扩容，会把异质 SLO 混成单信号 → 基于队列、利用率、SLO 的分层背压 → 比较 admission/scheduling 和实例/批大小扩缩容各承担何种控制。初评 2 + 2 + 2 = 6；`INFER-SCHEDULING`。 |
| [PRESERVE](https://arxiv.org/abs/2501.08192v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08192) | 01-14 15:14:10Z → 01-15 02:48:43.000Z | 拟入选。分布式 decode 的 collective 等待与 HBM 读串行 → 把权重/KV 读排进通信重叠区，并探索缓存尺寸 → 比较什么时候重叠掩蔽 HBM 时延，什么时候放大缓存争用。初评 2 + 2 + 2 = 6；`INFER-GPU-MEMORY`。 |
| [ICR²](https://arxiv.org/abs/2501.08248v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08248) | 01-14 16:38:33Z → 01-15 02:50:06.000Z | 拟入选。任务合成的易区分干扰会高估长窗替代检索的能力 → 强检索器产生近邻干扰，且比较显式检索监督/内部选择 → 选择直接填窗还是保留检索路由，应按难负例复评。初评 2 + 2 + 2 = 6；`AGENT-RAG`。 |
| [CuAsmRL](https://arxiv.org/abs/2501.08071v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08071) | 01-14 12:36:18Z → 01-15 02:45:35.000Z | 拟入选。融合 kernel 仍受编译后调度影响 → 用实际 GPU 吞吐反馈在机器指令调度层搜索 → 评估编译后搜索是否值得付出编译/测量开销。初评 2 + 2 + 2 = 6；`INFER-TENSORRT-LLM`（执行计划/编译边界）。 |
| [Diffusion Adversarial Post-Training](https://arxiv.org/abs/2501.08316v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08316) | 01-14 18:51:48Z → 01-15 02:51:50.000Z | 拟入选。蒸馏为单步时迭代纠正与质量预算出现冲突 → diffusion 预训练后以真实数据对抗后训练、针对稳定性给出设计 → 检查一步生成的画质、时序和控制边界。初评 2 + 2 + 2 = 6；`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| [InstructCell](https://arxiv.org/abs/2501.08187v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08187) | 01-14 15:12:19Z → 01-15 02:48:35.000Z | 排除（范围）。为单细胞分析及相关领域任务提供交互和训练数据；不经通用多模态节点引入暂缓的 AI for Science。 |
| [PokerBench](https://arxiv.org/abs/2501.08328v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08328) | 01-14 18:59:03Z → 01-15 02:52:08.000Z | 排除（领域评测）。题摘内基准与对局校验聚焦扑克策略；SFT 的局限出现在特定游戏，不足以推出独立于该域的规划、训练或评价机制。 |

独立 PRE：主协调者逐项读取上述六篇 exact-v1 及两项排除题摘后校准通过；检查了入口限定、日期组合与领域/附会排除。随后才启动本批正文审阅。补充校准：保持 MiniMax 的 4M vanilla NIAH 边界；APT 的 Seed 目录索引日期不是另一份更早正文；CuAsmRL 的实测不是形式正确性证据。

## 机构入口、日期边界和来源停止点

| 来源 ID | 实际入口、检索切片和停止点 | 结果 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)模型/训练主题入口；[官方更新历史](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)定点看 Jan 14/15/17 段。 | Jan 15 Canvas 导入是编辑界面发布；Jan 14 Scheduled Tasks beta 只披露用户界面语义，未给调度/执行可靠性机制；均不准入。不把现行 Research 页面当 2025 全历史档案。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[新闻目录](https://www.anthropic.com/news?subjects=alignment)相关切片；停在 Jan 13 ISO 公告与 Jan 23 Citations 之间。 | 旧索引日期仅作标题线索；核到 ISO 管理认证不属模型机制。Citations 后迁移的新页面标注 Jun 23，两个口径均不在当天。不用目录覆盖未存档内容。 |
| SRC-GOOGLE-AI | [DeepMind Publications 页 3](https://deepmind.google/research/publications/page/3/)相关主题卡片在 Jan 8 与 Jan 17 夹持本窗；[Google Research Publications](https://research.google/pubs/)查公开语言/多模态/系统入口，未批扫旧稿。 | 未从上述切片得到当窗可收的出版事件。Google/OpenReview 的 `FDruZlKWUb` 家族受授权限制，明示保留；未查任何替代路线。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)进入 [Blog 页 10](https://ai.meta.com/blog/?page=10) / [页 11](https://ai.meta.com/blog/?page=11) 的 2024 年末至 2025 年初切片，并用 `site:ai.meta.com` Jan 10–21 主题查询补查。 | 相关公开研究看见有 2 月 FAIR 发布；未在该切片核到当窗候选。当前 research 首页是重编入口，不能单独支持历史无遗漏。 |
| SRC-QWEN | [官方 Blog 页 4](https://qwenlm.github.io/blog/page/4/)停在 Jan 14 PRM 与 Jan 21 MoE 全局负载均衡之间；Jan 26–28 模型仍在页面外侧。 | Jan 14 PRM 以作者带日期技术正文为窗前，后续索引不迁日；该切片未核到当窗增量。 |
| SRC-DEEPSEEK | [官方研究目录](https://www.deepseek.com/en/news/)与[API 更新](https://api-docs.deepseek.com/updates/)定点到 2024-12-26 V3 / 2025-01-20 R1；[App 正式上线](https://www.deepseek.com/news/deepseek-app/)标 2025-01-15。 | 正式模型事件均窗外；App 属当窗产品发布、未披露相关模型/系统机制，不准入。 |
| SRC-MOONSHOT | [Kimi 官方 Blog](https://platform.kimi.com/blog)下探 2025 年初，组织 [Jan 10–19 仓库创建查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2025-01-10..2025-01-19)返回单页 1 项 `Kimi-k1.5`，原创建字段 Jan 19 UTC；模型正文未落当窗。 | 未在所查历史切片核到当窗正文；创建非公开。 |
| SRC-TENCENT-HUNYUAN | 按现有授权边界未查、未重试、未替代。 | 历史覆盖受阻；不能视为未命中。 |
| SRC-ZAI | [Research 首入口](https://www.zhipuai.cn/zh/research)公开显示首批卡片至 2025-12-09，尚有“查看更多”；[发布说明](https://docs.z.ai/release-notes/new-released)现行历史切片未到本窗，[Jan 10–19 官方 GitHub 组织创建查询](https://api.github.com/search/repositories?q=org%3Azai-org+created%3A2025-01-10..2025-01-19)单页 1 项 ComplexFuncBench，创建 Jan 16 11:32:30Z。 | 未发现当窗可确证项。Research 动态旧段未恢复，不写历史机构覆盖全通过；公开旧期材料恢复时只补这个切片。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)、[模型发布](https://seed.bytedance.com/en/seed_model_portfolio)，停在 Jan 22 Seed1.5/Jan 23 研究计划及具名近期家族；[Jan 10–19 仓库创建查询](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A2025-01-10..2025-01-19)单页 2 项。 | [Tarsier2 首发版本](https://tarsier-vlm.github.io/)列 0115 同 arXiv 家族；APT 同 arXiv，不按目录索引日改判。[Agent-R](https://github.com/ByteDance-Seed/Agent-R)虽于 Jan 15 创建仓库，但作者明载 Jan 21 发布。[VideoWorld](https://github.com/ByteDance-Seed/VideoWorld/blob/main/VideoWorld/README.md)只标 `2025.1` 代码发布，Jan 15 创建非公开；[arXiv v1](https://arxiv.org/abs/2501.09781v1)最早界是北京时间 Jan 17，不能搬入本窗；独立代码 release 的具体公开日需带时间的公示或 public visibility 证据。 |
| SRC-BAIDU-ERNIE | [中文首页](https://ernie.baidu.com/blog/zh/)、[研究目录](https://ernie.baidu.com/research)及 [PaddlePaddle/ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)；停止在本身有日期的 ERNIE 4.5 技术报告/开源事件与当前动态列表。独立补查[千帆 2025 年 1 月更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月) Jan 13 / 16 夹持。 | 具名报告、开源均 2025-06 月；千帆本窗无日志项，不能代 ERNIE Research 日期切片。 |
| SRC-XIAOMI-MIMO | [MiMo 官方入口](https://mimo.xiaomi.com/)、[首个 MiMo 公开模型仓](https://github.com/XiaomiMiMo/MiMo)时间线起于 2025-04，晚于窗口；另外单次 GitHub API 读取遇 403，不依赖该结果定“未存在”。 | 不适用（特指注册表的 MiMo 项目，而非小米全部研究）。 |
| SRC-MINIMAX | [中文 Blog](https://www.minimax.cn/blog)至 MiniMax-01 卡片、[01 发布](https://www.minimax.io/news/minimax-01-series-2)。 | 当窗 1 家族，arXiv 和官方披露合并。 |
| SRC-OPENREVIEW | [ILR 公知家族 q5EZ7gKcnW](https://openreview.net/forum?id=q5EZ7gKcnW)因另一个更早的日期线索定点触发；forum 验证页，官方 notes/edits 403。[ICLR 2025 规程](https://iclr.cc/Conferences/2025/CallForPapers)区分公开讨论与正式去匿名，不能把统一日程当每篇正文实际时间。不访问 `FDruZlKWUb` 或其任何替代资源。 | ILR 和 Flow 各保留正文公开界，非会议扫描；指定 Google 家族仍为单独授权边界。 |

### arXiv 有界补检

- DataCite 查询返回 `2501.07578–2501.08333`，`registered=02:33:19Z–02:52:15Z`，756 个全学科身份中 264 个至少有一个清单主要/伴随分类标签。只按关心主题及同义词收窄，不把 264 当候选或逐项审阅队列：模型的序列记忆/专家/解释线索，训练的数据、微调、偏好和验证，服务的 SLO、扩缩容、缓存搬运、能耗及编译/调度，生成的扩散/视频动作及其时空表示，Agent 的检索、路由、复杂规划和可靠性。用外层标题查缺弥补单关键词；`07596`、`07886`、`08319` 等因语义进入题摘检查。
- 官方月榜用 `https://arxiv.org/list/cs.<类别>/2025-01?skip=0&show=2000`、标题切片 `2501.07550–2501.08360` 和跨类 ID 去重。12 个入口 HTTP 200，首屏在边界附近实际命中：CL 57、LG 67、DC 7、AI 113、CV 96、RO 12、AR 6、PL 3、OS 1、PF 0、IR 5、MA 6（跨类别重复；共用 DOI 记录补标签；LG/AI/CV 不以首屏宣称整月走完）。历史日公告不可恢复，月榜切片本身也不支持全量修订/跨公告日保证。
- 补检回查 [WebWalker DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.07572)、[MatchAnything DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.07556)、[训练免微调视频运动 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.07563)、[SST-EM DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.07554)、[Dataset Distillation via Committee Voting DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.07575)，规则复算均限北京时间 01-14。后界 [MERaLiON DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08335)与 [SCOT DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08347)晚登记到 01-16，不能凭跨日界放入本窗；[MERaLiON 作者仓](https://huggingface.co/MERaLiON/LLaMA-3-MERaLiON-8B-Instruct/commit/c0ce768f6595fe22950a99c8f73de575569343a3)有 2024-12-24 同核心报告（含模型继续预训练/合并），不把 arXiv 归为本窗首发。SCOT 日期见报告缺口。Hugging Face 两页只用主题查漏；MinMo、PRM、WebWalker 等不能按聚合展示日迁移实际归属。

### 后续题摘处置的抽检轨迹

- 攻击/纠错敏感项：`07922`、`07959`、`08002`、`08246`的题摘中心是生成/优化攻击，不复现、不引入机制与 artifact；只在防御验收证据充分的 Gandalf 和 CWEval 保留独立防御评价。InstructCell 和其他科学数据/预测仅作范围排除。不把安全词或相关类别自动当贡献。
- `07670`早退是综述；`07721`是罗马尼亚语建模配方及任务成绩；`07815`是相似交互结构的概念和 conjectures，不是新协调机制证据；`07845`把既有抽图和图增强推理顺次组合，未提供有独立设计含义的新结构/反证；`07892`用模型自生 few-shot 例与自评做程序题，未审明独立校验或跨任务机制；`07913`是代理法/经济学类比与治理议程，不以术语承接执行机制；`08120`的核心验证是科学/材料探索；`08145`以投影图和各层可视模式推出拒答非线性的证据不足以成为独立因果边界；`08236`只在小表格集检测预处理错误；`08243`是既有 RAG/流程的应用架构，不把 CloudOps 自治宣为新执行权限；`08271`只在少量分类任务汇报适配器与 full FT 的条件内差异，无具体机制差额；`08203`为局部数学标点扰动，`08276`依赖模型生成的语言风格代理与特定题库，`08322`在传统 NLP 任务对比自然拼写噪声，不把这些测量当通用原因。
- `08295`的 layer-specific animation 是局部内容编辑任务，题摘未隔离可通用状态管理；`08303`是 Cityscapes 观察级语义分割预测，未证 action-conditioned 动力学；`08333`由合成 2D 抬升到 3D 人-物动作生成，主要是表示任务，不证策略反馈/真实控制链。上述均未因宽列表有身份便成为待关评审队列。
- 其他代表性排除：[`07596` CKI](https://arxiv.org/abs/2501.07596v1)以各任务参数拼接的平均指标检查可替代性，未说明在目标 LM 架构或可写权重接口的可复用证据；[`07641` Data/GPT Tree](https://arxiv.org/abs/2501.07641v1)把条件概率展开成树，经验召回不能区分形式推理和模式拟合；[`07727` BOXWRENCH](https://arxiv.org/abs/2501.07727v1)在传统固定类别/label function 切片验证弱监督，未给生成模型示范或比较反馈的可迁移判断；[`07773` canonicalization](https://arxiv.org/abs/2501.07773v1)正文机制可能可推广，但唯一题摘实验是暂缓的分子领域；[`07804` Balance Divergence](https://arxiv.org/abs/2501.07804v1)图像分类/分割上调正/反 KL 和温度，现题摘仅局部目标形状与成绩，不证非目标分布的独立效应；[`07813` RopMura](https://arxiv.org/abs/2501.07813v1)通用的路由和分解串联，缺题摘可支持的跨域一致性/权限或新执行保证；[`08167` LLM judge](https://arxiv.org/abs/2501.08167v1)题摘只评单类调查答卷摘要，与人一致并未区分具体真实证据和新的评估边界；[`08197` OpenCSG](https://arxiv.org/abs/2501.08197v1)披露若干中文数据池及小模型成绩，题摘不隔离选择/合成与预算或提出能改变采样、去重判断的增量。

## 后续候选与更早正文定点检查

第二批同样先读题摘并核当前事件页，质量判断记在[日报 §4](../../16/README.md#4-证据与知识整合)。下面记录用精确 DOI 再计算的联合日；35 个条目是已选的后续家族与日期保留线索，不是把宽条目数当候选。均为 `arxiv.content/findable` 经精确身份核对的唯一 v1；下界均 `2025-01-15T01:00:00Z`。

| 材料 / DOI 原件 | Submitted v1 UTC | registered UTC | arXiv 公告 BJT | 处置 |
| --- | --- | --- | --- | --- |
| [2501.07647v1](https://arxiv.org/abs/2501.07647v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07647) | `2025-01-13T19:17:06Z` | `2025-01-15T02:35:03.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07681v1](https://arxiv.org/abs/2501.07681v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07681) | `2025-01-13T20:41:52Z` | `2025-01-15T02:35:53.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07730v1](https://arxiv.org/abs/2501.07730v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07730) | `2025-01-13T22:37:17Z` | `2025-01-15T02:37:05.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07741v1](https://arxiv.org/abs/2501.07741v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07741) | `2025-01-13T23:13:01Z` | `2025-01-15T02:37:22.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07763v1](https://arxiv.org/abs/2501.07763v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07763) | `2025-01-14T00:39:46Z` | `2025-01-15T02:37:55.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07769v1](https://arxiv.org/abs/2501.07769v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07769) | `2025-01-14T00:59:55Z` | `2025-01-15T02:38:04.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07783v1](https://arxiv.org/abs/2501.07783v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07783) | `2025-01-14T01:57:41Z` | `2025-01-15T02:38:25.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07793v1](https://arxiv.org/abs/2501.07793v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07793) | `2025-01-14T02:27:06Z` | `2025-01-15T02:38:40.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07818v1](https://arxiv.org/abs/2501.07818v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07818) | `2025-01-14T03:43:23Z` | `2025-01-15T02:39:18.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07819v1](https://arxiv.org/abs/2501.07819v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07819) | `2025-01-14T03:50:23Z` | `2025-01-15T02:39:19.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07824v1](https://arxiv.org/abs/2501.07824v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07824) | `2025-01-14T03:59:48Z` | `2025-01-15T02:39:26.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07849v1](https://arxiv.org/abs/2501.07849v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07849) | `2025-01-14T05:21:27Z` | `2025-01-15T02:40:03.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07861v1](https://arxiv.org/abs/2501.07861v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07861) | `2025-01-14T05:56:26Z` | `2025-01-15T02:40:21.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07875v1](https://arxiv.org/abs/2501.07875v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07875) | `2025-01-14T06:33:40Z` | `2025-01-15T02:40:41.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07888v1](https://arxiv.org/abs/2501.07888v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07888) | `2025-01-14T06:54:39Z` | `2025-01-15T02:41:01.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07890v1](https://arxiv.org/abs/2501.07890v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07890) | `2025-01-14T06:59:51Z` | `2025-01-15T02:41:04.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07905v1](https://arxiv.org/abs/2501.07905v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07905) | `2025-01-14T07:50:09Z` | `2025-01-15T02:41:27.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.07927v1](https://arxiv.org/abs/2501.07927v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07927) | `2025-01-14T08:30:49Z` | `2025-01-15T02:42:00.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08008v1](https://arxiv.org/abs/2501.08008v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08008) | `2025-01-14T10:51:31Z` | `2025-01-15T02:44:02.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08057v1](https://arxiv.org/abs/2501.08057v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08057) | `2025-01-14T12:12:06Z` | `2025-01-15T02:45:14.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08068v1](https://arxiv.org/abs/2501.08068v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08068) | `2025-01-14T12:34:25Z` | `2025-01-15T02:45:31.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08156v1](https://arxiv.org/abs/2501.08156v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08156) | `2025-01-14T14:31:45Z` | `2025-01-15T02:47:48.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08180v1](https://arxiv.org/abs/2501.08180v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08180) | `2025-01-14T15:03:53Z` | `2025-01-15T02:48:24.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08200v1](https://arxiv.org/abs/2501.08200v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08200) | `2025-01-14T15:27:01Z` | `2025-01-15T02:48:55.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08219v1](https://arxiv.org/abs/2501.08219v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08219) | `2025-01-14T16:02:33Z` | `2025-01-15T02:49:23.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08225v1](https://arxiv.org/abs/2501.08225v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08225) | `2025-01-14T16:09:16Z` | `2025-01-15T02:49:32.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08259v1](https://arxiv.org/abs/2501.08259v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08259) | `2025-01-14T17:15:27Z` | `2025-01-15T02:50:22.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08282v1](https://arxiv.org/abs/2501.08282v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08282) | `2025-01-14T17:58:12Z` | `2025-01-15T02:50:57.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08292v1](https://arxiv.org/abs/2501.08292v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08292) | `2025-01-14T18:13:08Z` | `2025-01-15T02:51:14.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08319v1](https://arxiv.org/abs/2501.08319v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08319) | `2025-01-14T18:53:00Z` | `2025-01-15T02:51:54.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08325v1](https://arxiv.org/abs/2501.08325v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08325) | `2025-01-14T18:57:21Z` | `2025-01-15T02:52:04.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08326v1](https://arxiv.org/abs/2501.08326v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08326) | `2025-01-14T18:58:04Z` | `2025-01-15T02:52:05.000Z` | 2025-01-15 | 进入证据审阅 |
| [2501.08331v1](https://arxiv.org/abs/2501.08331v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.08331) | `2025-01-14T18:59:10Z` | `2025-01-15T02:52:12.000Z` | 2025-01-15 | 更早公开线索，未列候选 |
| [2501.07834v1](https://arxiv.org/abs/2501.07834v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07834) | `2025-01-14T04:35:37Z` | `2025-01-15T02:39:41.000Z` | 2025-01-15 | 更早公开线索，未列候选 |
| [2501.07886v1](https://arxiv.org/abs/2501.07886v1) / [登记原件](https://api.datacite.org/dois/10.48550/arxiv.2501.07886) | `2025-01-14T06:54:17Z` | `2025-01-15T02:40:58.000Z` | 2025-01-15 | 更早公开线索，未列候选 |

- CuAsmRL 的 [Zenodo software](https://zenodo.org/records/14058861)是独立的 2024-11-09 事件。ZIP 只作目录/README 定点检查：Triton fork 和复现内容、没有同核心论文正文，不执行内部代码，不把已有软件归本窗。Go-with-the-Flow 不同于 ICLR Agentic Flow；其 [较早部署](https://api.github.com/repos/Eyeline-Labs/Go-with-the-Flow/deployments/2108418499/statuses)有同核心 [项目 HTML](https://raw.githubusercontent.com/eyeline-labs/Go-with-the-Flow/d340995b16e6e78f8c9c75e1846b30f0ef6f45dd/index.html) 与 [视频](https://www.youtube.com/watch?v=78EZ99uGXLM) 线索，具体影响见 §5。后到版本改标题（如 `07741`、`07824`、`08156`）不据索引倒写 v1；这里所采用/隔离的命题始终以对应 exact v1 为准。
