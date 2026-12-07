# 2025-07-22 Daily：首批准入校准

本日报唯一窗口为 2025-07-21 00:00 至 07-22 00:00（右开），Asia/Shanghai，对应 `2025-07-20T16:00:00Z` 至 `2025-07-21T16:00:00Z`。2026-11-23 11:36 BJT 汇总首轮实查。初筛只判断是否值得审；原 8 条提议经[独立局部准入](INDEPENDENT_ENTRY_20261123.md)改为 7 条，不是证据、Books 或 DAY 的独立通过。只写本日工作区；不使用 Catchup，不访问腾讯混元任何渠道。其他日期仅用作定点时间/身份正控，不扫描。

## arXiv 原始入口和停止点

- [07-21 CS 原页面回放](https://web.archive.org/web/20250721114742id_/https://arxiv.org/list/cs/new) 实取 HTTP 200，`Memento-Datetime: Mon, 21 Jul 2025 11:47:42 GMT`，原页标题为 *Showing new listings for Monday, 21 July 2025*。页面 `Showing up to 2000`；实际解析 `dl#articles` 的 `dt` 序号、官方 abs ID 和相邻 `dd` 元数据，655 条/655 个不同 ID、New #1–363、Cross #364–405、Replacement #406–655（363/42/250）。末项 #655 `2507.13310`，无下一页。回放 HTML SHA256 `98b6adb6eb557f914bea88690d94ac3b7f632f15f8cdf8dbacb27ba708b73855`。计的是 CS 目录记录，不是目标主题的论文数，Cross 与 Replacement 不是额外首发。
- [2025-01-06 官方日程原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：周日 20:00 EDT 的常规公告对应周一 08:00 BJT；公告处理 New、Cross、Replacement、撤回和 journal-reference 事件。这里由真实当日列表定公告日，日程只用于对齐；不把抓取或提交时刻写成首公开。窗外正控只核 [07-22 次批](https://web.archive.org/web/20250722120321id_/https://arxiv.org/list/cs/new) New #1 [SpeedLLM 2507.14139](https://arxiv.org/abs/2507.14139v1)，不纳本日；窗内正控为 #226 DistFlow。
- [官方 Advanced Search](https://arxiv.org/search/advanced) 现场读到 `announced_date_first` 只支持年/月。以 `terms-0-term=DistFlow&terms-0-field=title&classification-computer_science=y` 为已知正控，加 `date-filter_by=date_range`、`date-date_type=announced_date_first`，`date-from_date` / `date-to_date` 分别同填 `2025-07-21` 和 `2025-07`，两次返回通用 HTTP 400，不解释为零。官方历史日页已直接覆盖该窗，不用提交日/搜索页/补发列表替代。
- 初轮只在 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 主或交叉分类找主题；标题入口含 `LLM/Transformer/attention/long context/MoE`、`fine-tune/LoRA/distill/RL`、`inference/serving/GPU/kernel/quantization`、`multimodal/vision-language/world model/VLA`、`retrieval/RAG/memory/Agent` 等同义表达。本轮实际题名路由 155 条（82/4/69），不是全量题摘审阅，也不是全量确认相关。从这些标题中读下表的完整公告题摘；后续按模型和学习、训练与效率、服务状态、工具/RAG 和记忆、多模态与 VLA 分别补同义词、具名反侧与修订信号。Replacement 分支保留 #550 和 #556 的具体续跑点，不预先判同或重复。

## 原首批八项与独立准入结果

主会话已明确准入 Tunnel Vision、MADI、NABLA、LoopServe、DistFlow、CUDA-L1、Qwen 共 7 项；允许进入正式证据审阅，不等同证据、Books 或 DAY 已验。EdgeVLA 在准入环节改为同核旧稿隔离，见下表。COREVQA 保局部排除，不按 benchmark 类别拒收；ALIGNed-LLM 的 §III 确认输入给定单实体、冻结嵌入加投影，未建立更新或来源归因收益。Apple 窗外同核排除成立；DeepMind 保当日评测协议事实，不采用架构或训练因果。作者只转记该用户回执，不代签独立复核。

| 公告或发布 | 原有做法 → 实际差额 → 待证决策 | 初拟审阅与 owner 路由 |
| --- | --- | --- |
| New #6 [Tunnel Vision `2507.13361v1`](https://arxiv.org/abs/2507.13361v1) | 整图 VQA 高分不足以说明能串接空间证据。原稿分比较知觉、跳跃式搜索与连续轮廓搜索，检验强模型是否能跨区组合而非只识别局部内容。核各原任务、局部可辨性对照和随机基线；不采“视觉模型不会推理”。 | 2+1+2=5，标准；`PLATFORM-EVALUATION-SYSTEM` Ch66 评估责任，非视觉编码机制。 |
| New #39 [MADI `2507.13401v1`](https://arxiv.org/abs/2507.13401v1) | 扩散去噪目标常不要求在缺失区学习可编辑表示；作者把前向带噪输入再遮蔽，联立去噪/重建，并探索暂停占位扩大推理计算。核同训练预算下遮蔽、提示密度与占位各自的控制，不将两轴收益相加。 | 2+1+2=5，标准；`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。 |
| New #96 [NABLA `2507.13546v1`](https://arxiv.org/abs/2507.13546v1) | 固定视频稀疏布局难兼顾输入变化；原稿按估计的相关程度自适应选择注意力块，经通用 Flex Attention 执行。核估计成本、块支持率与质量-吞吐对照，不采摘要最高倍数，也不外推到语言 decode。 | 2+2+2=6，标准；模型可用性先对 `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，内核不主张新增机制。 |
| New #160 [LoopServe `2507.13681v1`](https://arxiv.org/abs/2507.13681v1) | 固定位置裁剪把两阶段当同一信号；prefill 对每个新输入在线选注意力区域，decode 用近期生成输出改变保留 KV。核独立两阶段消融、压缩状态是否跨轮及响应质量/时延。 | 2+2+2=6，标准；`INFER-KV-CACHE` Ch45，若只属 prefill 工作量再分责 Ch43。 |
| New #226 [DistFlow `2507.13833v1`](https://arxiv.org/abs/2507.13833v1) | 混合控制器集中转派任务与搬数据，负载不均时受其牵制；DistFlow 把传输和执行流分派到各 worker，并把资源配置与执行流分开。核 v1 控制权与角色边界、负载与同步条件、相当配置基线，不采跨版本峰值。 | 2+2+2=6，标准；`TRAIN-DISTRIBUTED-TRAINING` Ch36，后训练流水线只作场景。 |
| New #356 [CUDA-L1 `2507.14111v1`](https://arxiv.org/html/2507.14111v1#S2.SS4) | 速度分不只作梯度奖励；v1 §2.4 还把带实测分数的历史变体作为后续上下文，与固定模型搜索及普通 GRPO 对照。决策是是否值得维护并回用带分样例；[后续正式稿原件](https://openreview.net/pdf?id=igZItUbY6n)把默认基线上的报告幅度改成另一口径。只提方法待证，必须核原始基线、回测预算与后续更正，禁止把 v1 最高倍数写作证实。 | 2+2+2=6；有评价更正信号，独立准入后加深受影响的评价。`PLATFORM-EVALUATION-SYSTEM` Ch66 与训练控制对照，先不定书稿归属。 |
| 官方发布 [Qwen3-235B-A22B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/0f2e3334491676a1dff8bfc6ea843408f40e4c63/README.md) | 早期 Qwen3 混合 checkpoint 由模板/开关控制思考标记；本型号固定 non-thinking，官方卡明确不产生 `<think>` 块且不必传 `enable_thinking=False`。影响客户端解析而非披露新训练算法。以[官仓当日声明提交](https://github.com/QwenLM/Qwen3/commit/b5c58eaf9413056300badf02f830dc794bcedcb9) `15:57:51Z`（23:57:51 BJT）和[作者制品历史](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/commits/main)的 08:01:20Z 首批文件、10:26:32Z 精确卡相互支持，不称提交瞬间为全网首公开；不倒填 08-08 的 1M。 | 2+2+1=5；属接口变化，独立准入后定点对照当时模板，是报告版事实的候选，不写入书稿。 |

## 代表性排除与需隔离的信号

| 原件 | 初筛处置与反证条件 |
| --- | --- |
| New #109 [Apple 2025 技术报告](https://arxiv.org/abs/2507.13575v1) / [作者发布](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates) | 有明确机制差额但不作本窗首发：作者 07-17 更新明说同名技术报告当天已发布，并指向同核报告；06-09 是更早模型介绍，不混同技术报告首公开。07-21 New 仅是 arXiv 公告，不改其他日报。只在发现是不同正文或实质公开差额时重开。 |
| New #326 [EdgeVLA `2507.14049v1`](https://arxiv.org/abs/2507.14049v1) | v1 的 journal reference 是 IROS MoMA3 2024；[正式会议名单](https://mobile-manipulation.net/events/moma-iros24/)明确 2024-10-14 并列同题同作者，[作者旧稿](https://www.jingxiangmo.com/public/edgevla.pdf)提供同核线索。原提名的非自回归位置读出与小 LM 不能先当 2025 差额。本日只保 arXiv 公告，不从会期反推旧稿精确首公开，也不进候选/Books；只有具名的 2025 机制/实现/决定性评价变化才启动受影响段的新旧比较。 |
| New #42 [COREVQA](https://arxiv.org/abs/2507.13405v1) | 5,608 个拥挤图像与合成真假句确有新评价切片；题摘仅报告聚合低准确率，未给保留同一局部证据只改变跨区依赖的对照，不据此推出通用视觉推理失败。代表性暂排；若原结果能分离人群密度/句式与视觉证据缺失，定点翻查，不因“benchmark”一概排除。 |
| New #46 [ALIGNed-LLM](https://arxiv.org/abs/2507.13411v1) | 预训练实体嵌入经 trainable projection 注入 LLM，摘要沿用跨模态对齐作法。三个 QA 集和业务应用的总提升，未给能改变“何时改用显式检索/何时用潜在对齐”的对照；保投影接口与既有机制的近邻反例。若实体证据可更新性或来源可核验有实测差异再重开。 |
| New #140 [蛋白质序列应用综述](https://arxiv.org/abs/2507.13646v1) | 领域综述，按 ROADMAP 的 AI for Science 暂缓，不因 `cs.LG` 和 Transformer 入围。不深入相关构造或操作细节。 |
| DeepMind [IMO Deep Think 原帖](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) | 07-21 官方日期，天然语言输入/证明、正式打分与竞赛限时是协议事实，非“只有排行榜”。同期也换模型/RL、数学语料和额外提示，未公布可分离的并行搜索/合并、单轨对照或可比推理预算；首批暂不采训练/搜索技术候选，保具名评价反侧供独核。 |
| OpenReview [NABLA 后续同名稿](https://openreview.net/forum?id=SJ2WK6kdPJ) | 正常论坛访问进入浏览器验证即停止；有 arXiv 当日精确 v1，不把后续投稿、当前作者链接或后继版本当当日证据。只在有该精确论坛官方带日期记录且影响首公开时复查；不绕验证。 |

## 未受首批准入影响的接续

- [机构切片与后续](SOURCES.md) 已独立于拟收项收集；其余只追确切的流或具名文献，不等待旁日报。
- 初轮阅读为原拟收七篇 arXiv 题摘、三篇初排的题摘、具名机构文本，以及路由中的 #18 ModaRoute、#127 Seed-X、#132 BifrostRAG、#550 FireQ、#556 Illusion of Thinking 等线索。#550 `v2→v3`、#556 `v1→v2` 已按实际方法/评价核过，阶段处置见[作者续审](REVIEW_AUTHOR.md)。#204 ClearVQA 有[同核 ACL 正文](https://aclanthology.org/2025.acl-long.182/)，会期和目录月份不能定首次自然日；本轮不进拟收。其他安全信号后续只查出版状态、评价分母和防护边界，不读复现或利用过程。
- 七项已获用户独立准入，可以分项展开必要证据；不签 DAY、不写共享 Books、索引或 State。Books 仍纳入判断，必要写入请由主人安排。
