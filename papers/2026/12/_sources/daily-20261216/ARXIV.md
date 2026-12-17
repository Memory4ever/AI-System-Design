# arXiv — 北京时间 2026-12-15 来源范围与限制

北京时间 12-16 09:29 起获取，[官方日程](https://info.arxiv.org/help/availability.html#announcement-schedule)的纽约周一晚间公告对应北京时间周二 12-15；官方显示 `Tuesday, 15 December 2026`。不再把该目录日期加一天；没有把提交时间当公开时间。RSS 提供实际版本和 announcement type。New、Cross、Replacement 合计是分类位置，有跨类重叠；Replacement 合并 RSS 的 replace 与 replace-cross。此处只保留可复查的发现边界，不等于资格判定或全文数。

| 分类原榜 | New / Cross / Replacement | 本窗的主题切片 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 134 / 70 / 135 | 语言模型架构、生成、长上下文、后训练和证据评价；非一般语言学 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 289 / 231 / 316 | 基座、混合递归、训练动态、蒸馏、量化与状态 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 35 / 33 / 33 | 执行、缓存/offload、分布式训练、通信和调度；段末 22825/22688/16243 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 206 / 247 / 298 | Agent 停机、记忆、工具流程、协作与系统验收 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 357 / 62 / 191 | 多模态和视频生成、world model，非一般分类/检测 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 161 / 29 / 83 | VLA 表示、闭环、停止与受限部署；非所有控制或硬件 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 20 / 7 / 14 | GPU/NPU、存储层次和算子；段末 22645/21875/24381 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 8 / 6 / 6 | 与模型直接相关的编译/执行计划；段末 22348/22710/18194 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 9 / 3 / 3 | 调度资源、状态和 Agent runtime；段末 21578/22935/16603 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 0 / 10 / 4 | 性能、重放、模型服务与归因；段末 —/22935/22808 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 35 / 10 / 24 | 有明确设计增量的 RAG/检索证据，非通用检索榜 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 14 / 22 / 24 | LLM 协作与状态/费用边界，非一般博弈 |

每个原榜检查当前批次到段末，并与 `rss.arxiv.org/rss/<分类>` 本期对应段/版本对照；选择线索时用 prefill/decode、KV/cache/host/NVMe、MoE/precision、kernel/accelerator/collective、batch/dispatch、SLO/replay、context/recurrence、distillation/RLVR、evidence/RAG、agent tool/memory、VLA/world model 及相关表达，补看非同义词的新命名和具体纠错。只对可改变设计或作用边界的线索读完整摘要；证据按合同投入。例：[22551](https://arxiv.org/abs/2612.22551v1)在 CL/AI 交叉列表，定点从 [CR RSS](https://rss.arxiv.org/rss/cs.CR)核同版 New，不额外扫描 CR。[BigRabbit v1](https://arxiv.org/abs/2612.22935v1)作为时间联合约束的抽样：提交 `2026-12-14T18:57:31Z`，最早纽约周一 20:00，精确 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2612.22935) 已公开登记 `2026-12-15T10:39:09.000Z`；整个可行区间仍属北京 12-15，不将登记改名为公告时刻。

## 分层排除与信号

- 范围：[2612.19757](https://arxiv.org/abs/2612.19757v1)一般 Petri net GPU 仿真、[2612.19429](https://arxiv.org/abs/2612.19429v1)图分析编译、[2612.22348](https://arxiv.org/abs/2612.22348v1)密码学算子编译没有所声称的模型执行链；[2612.22080](https://arxiv.org/abs/2612.22080v1)化学材料任务暂缓。相对地，Phoenix 使用 VLA 的任务相对截止，在项目范围内。
- 贡献：[2612.19124](https://arxiv.org/abs/2612.19124v1)风格工作流、[2612.19069](https://arxiv.org/abs/2612.19069v1)波兰语 RAG 集套用既有测量，不凭领域／指标相关入池。2604.16755v3 修订词表拟合与估计，旧数值不再可用，但没形成项目评价机制差额。2610.37292v3 修正与已有机会校正一致性的关系，不作新指标采用。
- 日期与同版：[2612.19047](https://arxiv.org/abs/2612.19047v1)核心已经在 [EMNLP 正式稿](https://aclanthology.org/2026.emnlp-main.2046/)公开；2612.20065 有较早出版，均不当本窗首发。UnifiedSparse 2612.15197v2 改名为 UnifiedKV，SwiftReboot 2612.16000v2、KVCC 2612.16243v2 与本窗标题、关键章节/图及修订说明未见实质差额。只对可见信号定点核验，不遍历所有版本。
- 撤回：2611.16219v2、2612.16465v2、2611.31099v3 与 2607.09080v3 作者正式撤回，均未作为本日入选或评分。前两项有旧日报正面依赖，定点撤销；后两项无可采用的既有证据。Capacity-Law 2612.15529v2 仅撤回明确的预取实验，并非整稿。

独立初筛抽检覆盖两批模型拟入选题摘与具名范围/重复/撤回排除；系统和机构另作非作者读回。这里不声称逐篇全文、精度百分点、绝对召回或无遗漏。
