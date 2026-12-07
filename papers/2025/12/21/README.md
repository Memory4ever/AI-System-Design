# Daily Research — 2025-12-21

**规范：** V3
**窗口：** 2025-12-20T09:00:00+08:00 ～ 2025-12-21T09:00:00+08:00
**窗口说明：** 用户授权2025已有Daily遗漏补查，保留原小时窗口与旧候选日期/评分，新增仅前一完整BJT自然日。
**补充窗口：** 2025-12-20 ～ 2025-12-20
**冻结候选日期：** [补查前原报告](../_sources/daily-20251221/baseline-before-supplement-20261015.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:03:08+08:00

## 1. 结论

只补 2025-12-20 北京时间自然日；原小时窗、冻结档和原 §4 不变。此次消化 arXiv v1 公告与 DOI 登记的联合界：相邻正控正常，目标日精确登记检索为 0，具名样本限定到相邻有公告的日期，但这不证明全渠道零公开。SAM Audio 的作者研究早于本窗；Miloco 的技术报告与权重是不同日期事件。

另有 6 个带日期的公开增量或发布线索进入本轮准入核验：5 项关闭，eLLM 精确发布快照作为外部保留。新权重、新实现公开和新机制不是同一项贡献。SparseWorld 代码/权重、Nunchaku INT4 r256、ARPO/AEPO 32B 确有新增交付，但原件未增加足以改变设计取舍的证据。确定本窗候选 0、进入证据审阅 0、Books 写入 0；不是零事件，也不是先按旧零筛掉新材料。逐项依据见[作者过程 §2–4](../_sources/daily-20251221/REPAIR_20261121.md)。

旧 [Newton DAY/FINAL](../_sources/daily-20251221/SUP_INDEPENDENT_20261015.md)及 [root 接纳](../_sources/daily-20251221/ROOT_REVIEW_20261015.md)仍是其历史范围的有效证据。本轮复用旧四查询与原[准入层](../_sources/daily-20251221/SUP_ADMISSION_20261015.md)的 191 个作者题摘处置（146 个潜力、45 个关闭）及必要安全、修订、反证；不将该发现数计为当日候选或重新派发阅读。

## 2. 来源覆盖

本日[原始来源停止](../_sources/daily-20251221/SOURCE_STOPS.md)和[上轮补充来源](../_sources/daily-20251221/SUP_SOURCES_20261015.md)保留每日来源的实际入口、页数及已检查的相邻段；[本轮增量过程](../_sources/daily-20251221/REPAIR_20261121.md)记录新查询、正控、原始字段和停止点。未按每周来源组重扫。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本日Newton6新RSS200/1293项，全pubDate按UTC[Dec19 16Z,Dec20 16Z)过滤0，Dec18→Dec22邻接；原Research9/LoadMore停止 | 受阻 | 主Research历史缺段；新feed空不是全Research零事件 |
| SRC-ANTHROPIC | 原Research前10/SSL替代停止；Alignment Dec19→16→12→8，Bloom/AO官方Dec19已早于新增日 | 受阻 | 历史主Research，不再将仅日精度本身列日期障碍 |
| SRC-GOOGLE-AI | DeepMind正确page/4 24项、Research2025第1页12项，Scope精确时刻早于起点 | 受阻 | publications年精度firstpublic，Blog不替覆盖 |
| SRC-META-AI | 原 global_search 第 3 页 24 混合项止于 Dec18 水印；[官方 SAM Audio 研究条目](https://ai.meta.com/research/publications/sam-audio-segment-anything-in-audio/)与同日公开论文的公告为 12-16，arXiv v1 联合界为 12-23 | 受阻 | 当日历史目录仍有限；不声称早稿与 arXiv 逐字同版 |
| SRC-QWEN | Newton3本日真实Research60/文章40元数据无Dec20，邻接Layered Dec19→Dec23，不读futurebody；Qwen3新早段请求无HTTP/payload后停止 | 受阻 | 列表有限切片与Qwen3新增00–09BJT route缺口，不重失败 |
| SRC-DEEPSEEK | 原updates Sep10/Apr24→Dec1→2024May17无分页；Newton7 V3缓冲元数据/新自然日0，作者精确窗GET[] | 已检查 | 指定目录/repo边界，提交元数据不授first-public |
| SRC-MOONSHOT | 原26项Nov7→2024/无Next，changelogNov6→Oct27；Newton7 KimiK2新自然日0/作者GET[] | 已检查 | 指定原始切片，不全机构保证 |
| SRC-TENCENT-HUNYUAN | 原publicList11仅2026；Newton7 T1/Video1.5/WorldPlay各200无Link，实际日期过滤新自然日0；作者三GET[] | 受阻 | 2025历史目录；缓冲中Video3/WorldPlay4条均早于新增日，不重patch |
| SRC-ZAI | 原Researchpage2 18无More，官方GLM4.7正文/footnotes旧必要层有效 | 受阻 | 目录Dec21与模块/notesDec22均窗后；不同早稿first未据此关闭，旧09点不是本次障碍 |
| SRC-BYTEDANCE-SEED | 原 type2 15/49 与 type1 18/94 的相邻切片；Seed1.8 正式公告 12-18、目录 12-17；已恢复官方 card 正文 | 受阻 | 非严格时间序的历史目录；card 独立公开日仍未证 |
| SRC-BAIDU-ERNIE | 原page1 10、Dec23→9→Nov21/Next2/2 | 已检查 | 约定目录无本窗标记，非无遗漏 |
| SRC-XIAOMI-MIMO | 原 Flash 12-16、V2Flash repo 精确窗 GET[]；[Miloco 原作者仓](https://github.com/XiaoMi/xiaomi-mimo-vl-miloco)区分 11-14 权重与 12-22 报告，后者与 arXiv v1 联合界一致 | 已检查 | 仅已核原始切片与具名事件，并非全机构历史保证 |
| SRC-MINIMAX | 原模型Blog12条Dec23→Oct27；Newton3本日独立Agent techblog66行/llms54行仅2026三项、无分页 | 受阻 | Agent2025原历史缺段，模型Blog不替Agent，不读2026正文 |
| SRC-ARXIV | 复用四主题查询 156/13/33/50 无 Next、cs.CL 月表 17245–18599 相关标题；核 2025 公告日程、登记正控与具名联合界，目标日期注册查询 0 页停止 | 已检查 | 无直接历史日公告复本用于全量核实；登记反侧不能排除异常公告或其他渠道，具名外部旧稿保留见 §5 |
| SRC-OPENREVIEW | UPMRI首公开必要差额实际触发：搜索定位同名PDF id=4XQVBihXUD，只作PCFM/dual-space身份线索；官方forum跳challenge后停止，未重新请求/下载全稿 | 受阻 | parallel增量实际first-public与资格未恢复；同名摘要/旧IPMI引用不授日门，定点原事件日期材料到达才重开 |
| 补检：[DataCite](https://api.datacite.org/dois) | arxiv.content 精确 BJT 12-20 registered 查询 0；12-19/22 两个正控分别 1208/985，仅取首条；按精确 DOI 复算公告日期 | 已检查 | 登记不等于所有公开，created 和 Submitted 不能单独授日 |
| 表外：[NeurIPS Proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3151e460c41ba67dc55412861184ef35-Abstract-Conference.html) | 先核正式 proceedings 的 CodeGEMM 同题原稿与 LOCK-LLM 批次线索；之后虚拟会场查询收到 robots 停止 | 受阻 | 批次不授个体正文公开日；停止后未重试或改道 |
| 表外：[TechRxiv](https://www.techrxiv.org/) | 两份精确 DOI 的 posted 与原稿首页标签；熵综述 v1、生成式推荐综述 v2 的完整题摘及决定性段落 | 已检查 | 只核两稿，不以登记或索引日期冒充实际时点 |
| 表外：[Nunchaku](https://github.com/nunchux-ai/nunchaku) | 12-20 公告、固定 artifact 与官方卡的 rank/precision 三处对读后止 | 已检查 | 无当窗对照支持新资源/质量边界 |
| 表外：[RUC-NLPIR ARPO](https://github.com/RUC-NLPIR/ARPO) | 12-20 两个 QwQ-32B checkpoint 的单一公告与卡，不翻历版 | 已检查 | 未证受控的算法收益；权重提交不当公告 |
| 表外：[SparseWorld](https://github.com/MSunDYY/SparseWorld) | 固定 12-20 公告、模型/公开配置与训练测试入口，和窗前同家族论文区分 | 已检查 | 非复现，不使用后续日志补造当窗对照 |
| 表外：[eLLM](https://github.com/lucienhuangfu/eLLM) | 12-20 项目开源公告、7 月作者稿、窗前近邻 commit 的必要域；v0.0.1 release/tag 404 | 受阻 | 可定位公告，无法把新技术判断绑定到精确发布源码或同期测试 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

没有同时满足当日公开与具体贡献准入的材料。新公开事件的逐项正反理由见[本轮准入](../_sources/daily-20251221/REPAIR_20261121.md#4-新公开核心准入校准与处置)；原潜力与负侧见[历史具体处置](../_sources/daily-20251221/ADMISSION_ADDITIONS.md)，仅按本轮日期证据解除已定界部分。

## 4. 证据与知识整合

目前无确定本窗候选采用，不作Books新增/已有覆盖结论。可读完整题摘及决定准入必要正文已处理，具体位置与反证见原始处置。日期隔离不是仅报告，也不承诺把所有新机制仅报不整合。若取得完全落窗的个体事件证据，将按该具体命题定点补足证据、对读owner/相邻并提出局部差额；本次没有可执行Books写入待办。

必要正文收窄了几个易误读结论：Sophia是记忆与运行时ICL而非参数训练；Guided Descent仅有小MLP条件下的优化反侧；EILS是三路反馈调参，不证明情绪或LLM能力。LIAR中的RoBERTa来自另一论文，不能作为内部同预算对照。17344/17435的官方text-overlap与17276后续版本撤回提示已具名保留，未把日期缺口变成新机制证明，也未把后来的撤回倒推到2025年v1。精确版本、段落及未证明范围见[独立原源核验](../_sources/daily-20251221/INDEPENDENT_REVIEW.md)。

以上两段为受保护的旧证据。此次补查只更新公开日期与准入差额：旧 17474 的 [v2 反侧](../_sources/daily-20251221/SUP_CURRENT_20261015.md)仍有效但不倒填 v1；对 SparseWorld、Nunchaku 和 ARPO/AEPO，只采信本次发布了什么，不将 artifact、当前卡或后续测试当作新的机制/性能证据。两份 TechRxiv 综述未给出改变设计判断的新取舍或反证；eLLM 只有公告与近邻原件，尚不能支持新设计命题。没有触发书稿写入，不称已有覆盖或整合完成。

## 5. 缺口与下一步

作者可执行的来源补查和筛选已处理，日级独立复核通过；没有未处理的常规研究或 Books 待写。

- UPMRI：arXiv v1 已限定到 12-22；OpenReview 同名外部稿 forum 的既有挑战停止保留。只在出现该身份的公开公告/正文及可核日期时，定点区分旧 IPMI 与 parallel 增量；不恢复受限入口、不扩临床池。17344/17435 的 overlap 原差异仍保留，不全双版；除非有特定落窗早稿，否则不把旧日期疑问重列为当日候选。
- eLLM：只在取得 v0.0.1 原始发布 SHA/产物与可对应的同期必要对照后，核公开实现是否改变已有可行性判断。不用当前主分支或邻接提交替代。
- 历史目录：OpenAI/Anthropic/Hunyuan 的 2025 目录、MiniMax 独立 Agent 历史、Google publications 个体日期、Qwen 有限列表之外与 Qwen3 早段失败、Seed 非严格时间序和 card 独立公开日。接受精确官方历史页、日期原件或原公告作为补件；不把当前壳、Submitted、created、repo 字段或产品公告当个体研究公开。NeurIPS 虚拟会场检索停止，只接受以后提供的确切公开原件/日期，不重试或绕开。

以上为本窗终态保留项，定点重开条件见各项；均不用于正面证据、Books、无遗漏或性能/安全保证。Bloom/AO/Scope 与已知 SAM Audio 家族研究窗前；已知 GLM4.7 发布、Miloco 报告窗后。其他明确窗外线索只记录在本日过程，不扩其他日报。

## 6. 复核

复核者：`01a1fd49-dfaa-7453-8c9e-d7a03f5d8194`（本轮唯一独立复核者，与作者不同）。

结论：通过

实际校准及 DAY 见[本轮独立记录 §1–5](../_sources/daily-20251221/REPAIR_REVIEW_20261121.md)。独核检查了窗口冻结、实际查询及停止、正控和具名联合界、六条新材料处置、旧证据与安全边界复用和 Books 决策；进行中稿的 eLLM 时间措辞已按独核意见修正。没有把宽列表变成审阅队列，也不把抽检称为全量验证。历史 [Feynman 原证据](../_sources/daily-20251221/INDEPENDENT_REVIEW.md)及 Newton §12/13 只在未变化部分复用。

DAY 稿通过当前 V3 与引用检查；完成态磁盘自读、机器校验和同一独核者对实际终稿的复核以本日[作者过程](../_sources/daily-20251221/REPAIR_20261121.md)和上述独立记录为准。机器结果不替代独立语义复核。
