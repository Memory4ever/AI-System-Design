# 2026-12-24 Daily：arXiv 取证边界

目标为北京时间 2026-12-23。当期官方 `new?show=2000` 页标 Wednesday, 23 December 2026，直接标注 New、Cross、Replacement；对应 RSS 的星期三日期是批次字段而非论文精确时刻，[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)周二 20:00 EST 对应北京周三 09:00。未用 Catchup。只有个别条目需核联合日期证据，不能用提交时刻代公告。例如 2612.35593 在周一 cutoff 前 28 秒提交，按组合时钟会跨日，但官方 cs.CL 的 Dec23 New 第 1 项明列确版，消除了窗口歧义。

| 分类（官方当日页） | New／Cross／Replacement | 各段末项基础 ID |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 72／42／79 | 2612.37633／2612.37726／2612.32598 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 129／118／208 | 2612.37744／2612.37718／2612.35319 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 119／169／204 | 2612.37726／2612.37735／2612.35076 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 12／14／27 | 2612.37739／2612.37492／2612.29724 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 8／9／10 | 2612.37600／2612.37271／2612.34363 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 22／19／12 | 2612.37554／2612.37660／2612.09438 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 166／37／144 | 2612.37755／2612.37744／2612.34498 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 84／25／52 | 2612.37738／2612.37736／2612.30001 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 15／8／7 | 2612.37482／2612.37458／2612.35130 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 7／4／4 | 2612.37731／2612.37274／2612.30258 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 2／2／0 | 2612.36329／2612.37091／— |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 2／9／1 | 2612.37515／2612.37577／2609.09883 |

有上表结束点、无后续本日页。宽列表只用于找主题和同义名，不是逐项关闭的队列。模型/Agent 侧重点为学习、路由、低秩适配、共享层、推理评价、RAG、记忆和工作流，系统侧重点为访存、调度、并行、编译、表示/生成、world model 与 VLA；题摘判断按基础 ID 去重后才做。对撤回、已知改版，或有具名早稿的同核心稿按精确版本定点核实。

## 代表排除与修订依据

- [2612.35836](https://arxiv.org/abs/2612.35836v1)的独立用户兴趣建模围绕商品推荐画像，不给基础模型／Agent 新机制；[2612.35532](https://arxiv.org/abs/2612.35532v1)是临床预测，不进入项目范围。
- [2306.00275](https://arxiv.org/abs/2306.00275)是一般卫星边缘综述；[2612.35948](https://arxiv.org/abs/2612.35948v1)一般 CPU 共享内存调度与[2612.36329](https://arxiv.org/abs/2612.36329v1)裸机 Unikraft 微测，未给 LLM 训练/推理系统的有效机制对照；不按工程关键词自动准入。
- [2612.18767 v2](https://arxiv.org/abs/2612.18767v2)官方撤回，不评分或采用。[2610.24957 v2](https://arxiv.org/abs/2610.24957v2)在 CL/LG/AI Replacement 明列撤回：按报告 §5 只解除实际已采用的依赖，不能让相关旧稿自动背书。
- [Spatial Memory Codec](https://api2.openreview.net/notes?id=C68dkCRT6J)的首方 note 返回 `readers=[everyone], odate=1791031328286, mdate=1794760802030`；标题为单数 World Model，核心内容对应精确 arXiv 版本。[LVP](https://openreview.net/forum?id=RPCP2mjeRq)分线在官方标题检索中取得开放 note、同题同核心摘要及 11 月修改记录；最终独立直访该 note 返回限制，不称独立重读其 PDF。[ICLR 开放说明](https://iclr.cc/Conferences/2027/AuthorGuidelines)给出 12-16 决定通知后的公开机制，两项已有更早公开证据，不计本窗首发。另两篇题名相近的早稿其实在解不同问题，不能用于排除 EgoUniVerse 或 ReentryMem。
- 标签不是设计增量。本窗 FlashRT 的 stage/region 所有权在 10 月稿已处理，只收本次实际 capture 条件与回退账本的证据差额；各项实质修订逐条列于报告，替换列不是重读 v1 队列。
