# 2025-01-21 Daily：发现、时间归属与筛选

归属窗口：北京时间 2025-01-20，UTC `[2025-01-19T16:00:00Z, 2025-01-20T16:00:00Z)`。检查启动于 2026-12-02 11:45+08:00。项目范围与方法分别见 [来源注册表](../../../../../docs/RESEARCH_SOURCES.md) 与 [研究合同](../../../../../docs/RESEARCH_CONTRACT.md)。没有扫描每周来源，没有用其他报告反推。

## arXiv 发现与停止点

1. 以 [当时有效的公告与发号文档](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 判断窗内可能有 1 月 19 日（美国东部时间）周日 20:00 批次。文档列 1 月 20 日（美国东部时间）为假日，不否定此前周日批次。
2. [DataCite DOI REST](https://api.datacite.org/dois) 查询 `doi:10.48550/arxiv.2501.* AND created:[2025-01-19T16:00:00Z TO 2025-01-20T15:59:59.999Z]`，另以同范围的 `registered` 试查抽样：各报 603 个无主题筛选的记录，仅查第 1 页、3 条以确认确有该批次，没有阅读 603 条。此视图是历史恢复线索，不是公告列表，不涵盖不能从 DOI 发现的事件。
3. 正式发现使用同一 `created` 时间条件，追加表中 `subjects.subject:(…)` 且命中 `(titles.title:(…) OR descriptions.description:(…))`；`page[size]=100`。各查询均读完第 1/1 页的标题与元数据，主线相关或题义含糊才核官方题摘。无主题代理结果仍不是待审队列。括号中的代号是 arXiv 分类；关键词是发现策略，不是准入条件。

| 切片 | 类别 | 查询词（OR） | 返回数 |
| --- | --- | --- | ---: |
| 模型及 Agent | cs.CL、cs.LG、cs.AI | language model、LLM、transformer、mixture of experts、foundation model、chain of thought、reinforcement learning、in-context learning、context window、test-time、language agent、data selection、model compression | 42 |
| 系统 | cs.DC、cs.AR、cs.PL、cs.OS、cs.PF | language model、LLM、transformer、GPU、model parallelism、distributed training、model serving、accelerator、kernel、inference scheduling、inference engine | 4 |
| 多模态 | cs.CV、cs.RO | foundation model、VLM、vision language、vision-language-action、diffusion model、world model、video generation、multimodal、robot learning、action generation | 20 |
| 检索和协同 | cs.IR、cs.MA | language model、LLM、multi-agent、retrieval augmented、dense retriever、RAG、semantic search | 4 |
| 补异名 | 上述 12 类 | speculative、quantization、memory、allocator、prefill、decoding、tokenization、context compression、collective communication、alignment、mixture of experts、attention、map reduce、self-supervised | 37 |

五组返回 107 行，按 DOI 去重合计 85 个代理标题；不把该数称作本窗全部 arXiv 论文，亦不把该数当成已完成证据审阅篇数。补异名组只补主线关键词外的变体，和分类查询去重。

原轮次官方历史单日分类补检使用 `https://arxiv.org/list/<category>/2025-01-20`：11 类返回 HTTP 400，cs.CL 在该批探测中超时；当时未取得该日的原始公告正文，不能视为零命中。保留可用的 12 分类主题代理和精确原件，不另扫整月。后续具名恢复仅处理下表 4 项，见[官方日榜补证](#官方日榜补证四项)。

## 日期验算

按精确 arXiv v1 原页 submission history 与单 DOI JSON API 对照。下表 exact DOI 均为 `10.48550/arxiv.<ID>`，登记方 `arxiv.content`、`findable`、publisher `arXiv`；以 `registered` 为上界、以当年公告规则下 v1 可进入的首个批次为下界，不以 `created` 或时刻四舍五入代替。DOI 原件可由表中 ID 访问 `https://api.datacite.org/dois/10.48550/arxiv.<ID>`；提交记录在 `https://arxiv.org/abs/<ID>v1`。正常周日下界 2025-01-20 01:00:00 UTC 恰好是北京时间 1 月 20 日 09:00；星期四 20:00 ET 为 1 月 17 日 01:00 UTC，不是本窗下界。

| arXiv ID | v1 `Submitted` (UTC) | `registered` (UTC) | 归属证据 |
| --- | --- | --- | --- |
| 2501.10322 | 2025-01-17T17:51:53Z | 2025-01-20T02:39:23.000Z | 下界 1/20 01:00 UTC；同一北京时间日 |
| 2501.10064 | 2025-01-17T09:29:33Z | 2025-01-20T02:32:55.000Z | 同上 |
| 2501.10318 | 2025-01-17T17:41:47Z | 2025-01-20T02:39:17.000Z | 同上 |
| 2501.10062 | 2025-01-17T09:27:08Z | 2025-01-20T02:32:52.000Z | 同上 |
| 2501.09997 | 2025-01-17T07:30:01Z | 2025-01-20T02:31:16.000Z | 同上 |
| 2501.09891 | 2025-01-17T00:41:44Z | 2025-01-20T02:28:39.000Z | arXiv 同日；DeepMind 目录标 1/17，单独核对见下 |
| 2501.10100 | 2025-01-17T10:39:09Z | 2025-01-20T02:33:50.000Z | 下界 1/20 01:00 UTC；同一北京时间日 |
| 2501.09833 | 2025-01-16T20:42:17Z | 2025-01-20T02:27:15.000Z | 同上 |
| 2501.10120 | 2025-01-17T11:12:28Z | 2025-01-20T02:34:19.000Z | arXiv 同日；Seed 目录另标 5/27 |
| 2501.09929 | 2025-01-17T02:55:23Z | 2025-01-20T02:29:35.000Z | 下界 1/20 01:00 UTC；同一北京时间日 |
| 2501.09954 | 2025-01-17T04:57:42Z | 2025-01-20T02:30:11.000Z | 同上 |
| 2501.10187 | 2025-01-17T13:32:28Z | 2025-01-20T02:36:02.000Z | 同上 |
| 2501.09949 | 2025-01-17T04:24:31Z | 2025-01-20T02:30:03.000Z | 同上 |
| 2501.09798 | 2025-01-16T19:01:25Z | 2025-01-20T02:26:23.000Z | 同上；只取防御结论 |
| 2501.09781 | 2025-01-16T18:59:10Z | 2025-01-20T02:25:58.000Z | 早于 Thu 14:00 ET 50 秒；下界 1/17 01:00 UTC，代理区间跨日；现由 1/20 官方 `New submissions` 确认 |
| 2501.09783 | 2025-01-16T18:59:51Z | 2025-01-20T02:26:01.000Z | 早于 Thu 14:00 ET 9 秒；下界同上，代理区间跨日；现由 1/20 官方 `New submissions` 确认 |
| 2501.09775 | 2025-01-16T10:27:51Z | 2025-01-20T02:25:50.000Z | 下界 1/17 01:00 UTC，代理区间跨日；现由 1/20 官方 `New submissions` 确认 |
| 2501.09767 | 2025-01-15T05:17:12Z | 2025-01-20T02:25:39.000Z | 下界 1/16 01:00 UTC，代理区间跨日；现由 1/20 官方 `New submissions` 确认 |

数据源只限定 arXiv 的公告，不证明全球首发。比如 2501.10322 的 v2 提交时间不能反推 v2 已在当日公开，未把它混入 v1 内容。

### 官方日榜补证（四项）

2026-12-02 12:25+08:00，定点核 [arXiv `cs/new` 的 2025-01-20 原始 HTML 存档](https://web.archive.org/web/20250120115438id_/https://arxiv.org/list/cs/new)。原榜标题 `Showing new listings for Monday, 20 January 2025`，`New submissions` 标明 `269 of 269 entries`。四项的 `id` 和明确指向 v1 的 `html-<id>` 都在 `New submissions`，不在 cross-list 或 replacement 段；存档时刻为 UTC 11:54:38、北京时间 19:54:38，仅是当日抓取时间，不是精确公开时刻。把日榜、对应 v1 和原有登记证据合读，确认四项的 arXiv 首公开日期为北京时间 2025-01-20；不推全球首发，不逐项筛 269 条或改变原 16 项归属。

| 榜内精确条目 | 原榜主分类与备注 | 当前 v1 页面与事件边界 |
| --- | --- | --- |
| [2501.09767](https://web.archive.org/web/20250120115438id_/https://arxiv.org/list/cs/new#2501.09767) | `cs.CL`（另 `cs.AI`），无 Comments 字段 | [v1](https://arxiv.org/abs/2501.09767v1)，未见撤回或纠错标记；1/15 为提交日期，先前项目/索引线索不是可核早稿 |
| [2501.09775](https://web.archive.org/web/20250120115438id_/https://arxiv.org/list/cs/new#2501.09775) | `cs.CL`（另 `cs.AI`），无 Comments 字段 | [v1](https://arxiv.org/abs/2501.09775v1)，未见撤回或纠错标记；v2/v3 后续提交和出版记录不替换本窗 v1 |
| [2501.09781](https://web.archive.org/web/20250120115438id_/https://arxiv.org/list/cs/new#2501.09781) | `cs.CV`，原 Comments 已链接作者项目页；该链接不独立证明当时工件可取 | [v1](https://arxiv.org/abs/2501.09781v1)，未见撤回或纠错标记；后续 v2 及 Seed 开源稿不合并为当窗工件 |
| [2501.09783](https://web.archive.org/web/20250120115438id_/https://arxiv.org/list/cs/new#2501.09783) | `cs.RO`，原 Comments 为 32 页、13 图 | [v1](https://arxiv.org/abs/2501.09783v1)，未见撤回或纠错标记；作者页面未提供可证更早首发的日期原件 |

## 作者公布、早期版本与重复事件

- **DeepSeek-R1。** [官方发布](https://api-docs.deepseek.com/zh-cn/news/news250120/)明示 R1、模型与技术报告。仓库中 [本窗报告版本](https://github.com/deepseek-ai/DeepSeek-R1/commit/23807ced51627276434655dd9f27725354818974) commit 字段为 2025-01-20T12:19:44Z。此 commit 定位当时的文档，不单独证明服务部署时刻。[2501.12948v1](https://arxiv.org/abs/2501.12948v1) 提交于 1 月 22 日，是同一发布家族后发的 arXiv 入口；[R1-Lite-Preview](https://api-docs.deepseek.com/news/news1120/) 是 2024-11-20 独立预览，不是本窗首发，也不代表当窗 R1 报告已公开。
- **Kimi k1.5。** [官方研究目录](https://www.kimi.com/en/blog/)标 2025-01-20 并链接论文；[报告原始提交](https://github.com/MoonshotAI/Kimi-k1.5/commit/b6c2b5220d64521ef59292b0d56fb0ddb8078bb9) 的 committer 字段 2025-01-20T12:23:01Z，新增 PDF 和 README。官网日期与 Git 原件互补；[2501.12599v1](https://arxiv.org/abs/2501.12599v1) 1 月 22 日提交不另计。
- **Mind Evolution。** [DeepMind 目录](https://deepmind.google/research/publications/122391/)写 January 17, 2025、Venue arXiv；页面的 View publication 与 Download 都只去同一 arXiv 家族。目录生成的 `datePublished` 为当日 00:00 UTC，连 arXiv 精确 v1 提交都还没发生；未提供独立早版正文、发布说明或可复查日期。因此按表中有效公告界定 arXiv 事件，保留目录冲突但不把该字段认作另一场已公开的发布。
- **VideoWorld。** [Seed 目录](https://seed.bytedance.com/en/public_papers/videoworld-exploring-knowledge-learning-from-unlabeled-videos)标 2025-01-16，下链同一个 arXiv；[Seed 开源稿](https://seed.bytedance.com/en/blog/seed-research-latest-breakthrough-in-video-generation-learning-to-understand-the-world-through-vision-alone-now-open-source)标 2025-02-10，是不同事件。两条记录都不取代 1/20 官方日榜确认的正文事件；不由 2 月开源稿推定 1 月工件状态。
- **PaSa。** [Seed 目录](https://seed.bytedance.com/en/public_papers/pasa-an-llm-agent-for-comprehensive-academic-paper-search)标 2025-05-27，引用同一论文的后续 ACL 条目。[作者仓库当窗修改](https://github.com/bytedance/pasa/commit/0c65bf87bd31603dae61d0eb77c4619c03c55b94)的 committer 时间 2025-01-20T14:02:16Z，未给出早于 arXiv 的独立正文。以已核 arXiv v1 公告界作为本窗归属，5 月编目不重复记。
- **UI-TARS。** [Seed 目录](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents)日期为 1/21，[arXiv v1](https://arxiv.org/abs/2501.12326v1) 也在 1/21 才提交；未见当窗官方正文，不前移。

## 首批准入复核（续跑定位）

以下是完整原始题摘和日期验算后的机制假设，不是正文论证或 Books 验收；后续审阅应逐项收窄。

| 事件／材料 | 初筛决定及改变的选择 |
| --- | --- |
| R1、k1.5 | 官方本窗公开；可验证奖励先扩展探索、可交付版本仍多阶段；长 CoT 训练从整条等齐转为可暂停续写的状态。 |
| 2501.10322 Hierarchical AR；2501.10064 One-D-Piece | 入选。前者将字节保真及自回归生成分配给局部模型，词块给大骨干；后者使一个码序前缀能覆盖多个压缩预算。 |
| 2501.10318 HiMix；2501.10062 OMoE；2501.09997 AGSER | 入选。分别改变视觉状态经过哪些 decoder 子层、低秩 expert 的差异从哪里施加、以及怎样用相关/非相关证据的重新回答产生事实性筛查信号。 |
| 2501.09891 Mind Evolution；2501.10100 Robotic World Model；2501.09833 EraseBench | 入选。分别验证 evaluator 条件下分支重组、在 imagined rollout 中显式处理部分可观察随机性、以及目标擦除后非目标概念及图像质量的独立验收。 |
| 2501.10120 PaSa；2501.09929 FGAA；2501.09954 AIrchitect v2 | 入选。分别把检索覆盖和保留精度拆成 Crawler/Selector，把单方向概念干预改成稀疏特征选择的受限对照，以及把 accelerator 设计空间中的硬分箱改为类别与连续表达结合的候选定位。 |
| 2501.09781 VideoWorld；2501.09783 GeoManip；2501.09775 MCQ confidence；2501.09767 LeMo | 原轮次题摘显示潜在贡献，但日期跨界，没有先入选；[官方日榜补证](#官方日榜补证四项)后仅四项重开，见下。 |
| 2501.10187 Lite-GPUs | 从拟排除改为入选：v1 §3 图 3 在显式 TTFT／TBT 约束下量化基本 Lite 与改变带宽／持续算力方案的不同可行性；不是实测集群。 |
| 2501.09949 MultiPruner | 入选：§2–3 提供同剪枝率下改变深度与宽度贡献的条件性对照，且区分校准和恢复开销。 |
| 2501.09798 托管微调安全边界 | 防御信号保留：仅采用安全审计需要覆盖训练诊断输出的高层主张；精确 v1 摘要、讨论与 v2 标题/提交历史留作事件边界，未展开操作、复现、规避或攻击数值。 |
| 2501.09927 IE-Bench | 排除：§3–5 专用 MOS、参考图与关系指标在自己的编辑数据上作相关性对照，却没有足以改变现有验收的通用反例。 |
| 2501.10069 Test-Time Compute survey；2501.10282 Computational Protein Science；2501.10075 Remote Sensing Change Captioning | survey 摘要是统一描述和比较术语，尚无新增实验、反证或替代机制；蛋白综述在 AI for Science 暂缓边界下；遥感 change-captioning 的核心是面向领域任务的数据和模型组合。均不进入深审。 |

补充排除分层：2501.09905 SLIM 的任务级高低控制、仿真 teacher/实机 student 是既有分工在特定机型和任务链上的组合；2501.10074 SpatialCoT 的坐标对齐和链式推理聚焦局部点位任务，不能据该组合将语义坐标预测替代控制器或已验几何约束；2501.09804 PRADA 的域对抗适配支持作者设定的小模型蒸馏，不单独改变通用数据或系统边界。2501.10002 是内核 fuzzing，不是 LLM 推理 runtime，既不读攻击工作流也不计入。

### 四项日期补证后的独立准入校准

`/root` 与 `/root/jan21_date_recovery` 独立核四项完整 v1 题摘和具名榜内条目；`/root` 在审阅正文前通过四项准入，未重做旧筛选。下列是假设及拟验收的设计选择，不是正文结论：

| 材料 | 约束 → 增量 → 待核选择 |
| --- | --- |
| LeMo | PEFT 降低可训练状态，稀疏注意力连边仍可能保留每个位置的反传中间态 → 在各层按输入预测并跳过 token block 的计算，用 kernel 避免额外搬运 → 长上下文微调是否应直接削减子层激活驻留，而不只是稀疏连边。 |
| MCQ confidence | 测的是已选选项概率，不是独立正确性 → 换 CoT 协议后，连错答的选项概率也可能上升 → 原直接回答协议的阈值能否直接迁移。 |
| VideoWorld | 下一帧目标要拟合大量不影响任务的外观 → 单独用未来视觉变化 code 给 AR 目标增加时间结构 → 受测闭合任务是否更适合同时预测变化与画面，而非只预测画面。 |
| GeoManip | 端到端 VLA 依赖动作训练，点关系不一定表达面、轴等部件关系 → 以部件级阶段约束连接语言、感知和求解 → 在几何可观察、可描述时，是否值得采用无需新增动作训练的显式中间接口。仅核高层机制、对照和失败边界。 |

## 机构与具名入口的停止点

除下面两个发布家族外，机构检索只走本窗附近（`after:2025-01-17 before:2025-01-22` 或精确 `January 20, 2025`，按各站可用入口）及紧邻的具名官方材料。搜索排序不是日期排序；只读第一个有时间限制的结果批次和为确定范围所需的原始近邻，不用泛域检索冒充逐日目录。

| 源 | 实际核验及所停位置 |
| --- | --- |
| OpenAI | Research 的模型、系统、Agent 定向搜索止于已找到的 [Operator 发布 1/23](https://openai.com/index/introducing-operator/)及本窗附近官方发布线索；旧日期可枚举性不足。 |
| Anthropic | Research / News 的 training、evaluation、reliability 日期切片；定点原文 [Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)标 2/3，不借当前动态目录断言 1 月无遗漏。 |
| Google AI | DeepMind/Research 模型、推理、训练及 VLM 日期切片，止于已恢复的 Mind Evolution 原始日期对照。按用户边界不查指定家族。 |
| Meta/FAIR | [研究入口](https://ai.meta.com/research/)和 [官方 AI Blog](https://ai.meta.com/blog/)题域限定；可见近邻至 1/30 公开的 Llama 音频应用等，不读全年目录。 |
| Qwen | [旧博客第 4 页](https://qwenlm.github.io/page/4/)到[第 5 页](https://qwenlm.github.io/page/5/)，1/27 Qwen2.5-1M 及 12/25 紧邻组越过目标窗，停止翻页。 |
| DeepSeek、Moonshot | 以 1/20 的官方发布与固定版本正文防重复；[DeepSeek 发布档](https://api-docs.deepseek.com/updates/)和 [Kimi Research](https://www.kimi.com/en/blog/)止于命中及前后近邻。 |
| 腾讯混元 | 用户排除整个来源；未请求。 |
| Z.ai | 首查 Research，当前首屏下边界仍到 2025/12；官方发布档止于可读年段；历史按 GLM、CogAgent 具名找回 [2024/12 CogAgent](https://github.com/zai-org/CogAgent)，并无足够本窗档案。 |
| ByteDance Seed | [Publications](https://seed.bytedance.com/en/public_papers)与模型/多模态/Agent 定向查；仅回源 PaSa、VideoWorld、UI-TARS 三家族，无全站分页。 |
| 百度 ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)入口、文心/ERNIE architecture/MoE 日期限定，补 [官方 ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)可见后期发布；没有完整旧日档。 |
| 小米 MiMo | [官方 2025 年公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)回顾首开源推理模型在同年 4 月，结合 [MiMo repo](https://github.com/XiaomiMiMo/MiMo)，判本窗尚不适用。 |
| MiniMax | 定向中英文官网，小窗口近邻是 [MiniMax-01 1/15](https://www.minimax.io/news/minimax-01-series-2)，不扫内部 Agent Tech 历史。 |
| OpenReview（按需） | 只看 [ICLR 2025 会方日程](https://iclr.cc/Conferences/2025/CallForPapers)确认决定日期 1/22；没有本窗批次；未打开会议论坛和排除家族。 |
