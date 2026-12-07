# 2026-W41 — 有界 Daily 复用与日期核对

作者：`w41_rebuild`；2026-11-22 北京时间。周窗为 2026-10-04～10-10。仅复用实际窗口相交且来源与证据未失效的层，原报告日期、原候选日期、评分及 URL 不动。

开跑前 W41 路径在工作树/索引、`main`、`origin/main` 及当前可读的命名 refs 树未见；`main origin/main` 的限定路径 `git log` 无记录。远端 `git ls-remote --heads --tags` 仅返回本地同 SHA 的 `main`，未创建/拉取 ref。全 refs 包含一条不可读取的 Codex 内部树对象，未由其错误外推历史份必不存在；当前未找到能复用的旧 W41，也不声称任何外部备份不存在。

## 窗口与逐日回执

| Daily | 实际旧窗或默认窗（北京时间） | 复用证据及其边界 | 候选事件行数 |
| --- | --- | --- | ---: |
| [10-05](../../../10/05/README.md) | 旧：10-04 09:00～10-05 09:00；补：10-04 自然日 | [原冻结档](../../../10/_sources/daily-20261005/baseline-before-supplement-20261122.md)、[补查](../../../10/_sources/daily-20261005/SUPPLEMENT_20261122.md)；早间仅具体 repo/官方 feed，12类 Catchup 当日无常规公告。原 38 条保留 10-05 08:00，补一条 10-04。 | 39 |
| [10-06](../../../10/06/README.md) | 旧：10-05 09:00～10-06 09:00；补：10-05 自然日 | [原冻结档](../../../10/_sources/daily-20261006/baseline-before-supplement-20261122.md)、[补查](../../../10/_sources/daily-20261006/SUPPLEMENT_20261122.md)；补到 OpenAI RSS 2 项原件和 arXiv 10 个具名题摘，8 入选；非默认旧窗 Tue6 早段仍无确切时刻。`2610.04721` 已按 BJT 10-06 由下行处理，不改旧窗归属。 | 11 |
| [10-07](../../../10/07/README.md) | 10-06 自然日 | 复用原必要证据、实际落书和[独核](../../../10/_sources/daily-20261007/ROOT_REVIEW.md)；三项争议仍暂缓。 | 64 |
| [10-08](../../../10/08/README.md) | 10-07 自然日 | [实际查询](../../../10/_sources/daily-20261008/arxiv-discovery-queries.md)与本日 §5；原 cs.LG 355 条宽目录仅取得 173 标题，辅助主题搜索失败。定点恢复与现代官方列表的关系单记，不扩大为全部历年论文。 | 32 |
| [10-09](../../../10/09/README.md) | 10-08 自然日 | [机构原停点](../../../10/_sources/daily-20261009/institution-coverage.md)、[arXiv 原筛选](../../../10/_sources/daily-20261009/arxiv-screening.md)；Qwen 和混元所见 Research 动态目录缺口照留。 | 23 |
| [10-10](../../../10/10/README.md) | 10-09 自然日 | 复用该日 §2/5/6；4Tensor 中心归因争议隔离，Google Pubs、Qwen Research、混元 Research、MiMo 无日期卡片限制不转为零命中。 | 33 |
| [10-11](../../../10/11/README.md) | 10-10 自然日 | [修复证据](../../../10/_sources/daily-20261011/source-check.md)；Meta/Moonshot 已闭对应有界日期切片，不能覆盖相邻日；Qwen 与 Google Pubs 仍缺。 | 0 |

10-04 的 00:00～09:00 不能从旧 Daily 自行推得；一并保留补窗少数具名目录的检查实际和缺口。10-05 有原两滚动窗衔接及补窗，但 arXiv 早间/机构动态目录各自按原证据授权，不因时间区间相接取得全域覆盖。10-06 以后完整自然日窗口相接；原滚动窗 `2610.04721` 的 09:00 资格无需用精确时分秒重开才能用于自然日周窗。

## 家族归并

按七份 §3 的真实行从相交窗口消费 202 个事件行；逐核非 arXiv 候选身份并对 arXiv ID 去版号。38 个旧行与八个补查题摘分别为已定窗唯一 ID，没有同 ID 交叉冲突。原 [Qwen Code 10-04 预发行](../../../10/05/README.md#3-候选与判断)与 [10-05 stable 发布](../../../10/06/README.md#3-候选与判断)是一个项目家族的两个发布/纠错事件，日期和各自审阅、Books处置保留，不改为一个新评分。该日另核的 10-05 夜版没有独有新增，也不计第三事件。其它非论文事件中，OpenAI October GPT-6 card 与 Intelligent UI 是两份不同评估/运行时机制的已审材料，并非两个模型公告重复出现；Qwen 图像模型与 Qwen Code 非同一项目。共 201 个已知复用家族；这不是本周重新审阅的家族数。Google EmbeddingGemma 2 的模型机制沿 10-07 Daily；框架本次若就不同发布契约入选，不重复计算其中的模型接线。

10-06 Daily 的一个 UniRL 批次仅基于已保存的原日报/独立必要证据复用；本周作者没有访问、重试、替代入口或委派任何混元访问。旧目录可读或拥有旧证据不解除当前用户 Stop，也不对未覆盖日期承诺零命中。

## 当窗具名缺口的有限恢复

- MiMo `UltraSpeed`：原 [10-06 Daily §5](../../../10/06/README.md#5-缺口与下一步) 明确缺主页 #5 的确切原日。一条官方域的具名词检索命中 [MiMo 的精确作者页](https://mimo.xiaomi.com/blog/mimo-tilert-1000tps)，正文题名匹配 `MiMo-V2.5-Pro-UltraSpeed`，发布时间 `June 8, 2026`，另述有限试用自 Jun09。它是窗外，不进入周报候选，仅解除这一个日期保留项；未标日期的其它 Blog 卡片不获覆盖，无跨周性能审阅。
- Qwen [具名 Omni Flash 原页](https://qwen.ai/blog?id=qwen3.8-omni-flash) 此次单点官方 web 返回 0 行，未见正文或发布日期；仍保留原 10-08 Daily 具名条件，不换入口重复动态站点任务，也不把空页记为零发布。
- Google [10-07 `Does better work always mean better workers?`](https://research.google/blog/does-better-work-always-mean-better-workers/) 是限定官方域/OCT07 的本次定点命中。核心是专利写作产品对 133 名法律从业者的随机 access 与工作质量/学习的野外对照；未以此分离模型、工具执行或评价接口的新可复用机制，属于专业人员使用既有 AI 的应用研究，贡献前关闭；不扩扫法律、NBER 或全部 Google Pubs。Google Pubs 入口仍只恢复相关 Blog 卡，不宣称全年期刊首次公开覆盖。
- DeepSeek Harness `e1878e41`：在原 Daily 具名证据的后继不可变 [dsh-v0.2.1-alpha.2](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.1-alpha.2) 看到发布状态 `09 Oct 11:09` UTC、BJT 同日，发行说明把 pi-ai provider/model capability 对会话工具和提示词的允许变化描述为该版本限制。只拿这个发布作已保存祖先 compare 的后端上界；原 commit 仍没有当时 main 公开记录，不能将后者说成 `e1878e41` 首发或独立技术贡献。发行正文其他普通功能未转为 662 项待审，不从 release 作者泛称授未知 provider 兼容、安全或线上能力。

除日期/家族归并、已指明缺口的定点恢复及确认新增周级候选是否已见外，没有重查日报全部原件、重新评分、搬日期或改书。已保存的必要证据、实际写后与独立通过沿原日；此处不把原复核身份借来签署 W41。
