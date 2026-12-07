# 2026-11-27 来源与筛选回执

目标窗口：北京时间 2026-11-26 完整自然日。检查日期：2026-11-27。

## arXiv 原始入口和停止位置

先按项目主题分方向检查有界标题列表；存在贡献可能的保留完整摘要，具体机制和验收在确切版本的方法、对照和边界核对。表内是原始分栏行数，含交叉列与修订；并非独立新论文数、全文审阅数或候选数。

| 官方目录 | New / Cross / Replacement | 主题边界 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/catchup?subject=cs.CL&date=2026-11-26&include_abs=True) | 74 / 42 / 61 | 语言模型结构、上下文、训练和语言评估合同；到官方分栏末尾，无后续同日页。 |
| [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-11-26&include_abs=True) | 143 / 129 / 148 | 预训练、后训练、优化、压缩和基础模型；到官方分栏末尾，无后续同日页。 |
| [cs.DC](https://arxiv.org/catchup?subject=cs.DC&date=2026-11-26&include_abs=True) | 10 / 4 / 16 | 训练/推理运行时、并行调度、通信与资源层；到官方分栏末尾，无后续同日页。 |
| [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-11-26&include_abs=True) | 77 / 171 / 150 | Agent、工具、规划、泛化和可验证流程；到官方分栏末尾，无后续同日页。 |
| [cs.CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-11-26&include_abs=True) | 242 / 46 / 114 | 多模态生成、世界模型与模型作用边界；到官方分栏末尾，无后续同日页。 |
| [cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-11-26&include_abs=True) | 89 / 20 / 51 | VLA、世界预测、可观测性与闭环；到官方分栏末尾，无后续同日页。 |
| [cs.AR](https://arxiv.org/catchup?subject=cs.AR&date=2026-11-26&include_abs=True) | 8 / 6 / 6 | 加速器、内核、精度、量化和体系结构；到官方分栏末尾，无后续同日页。 |
| [cs.PL](https://arxiv.org/catchup?subject=cs.PL&date=2026-11-26&include_abs=True) | 3 / 2 / 6 | 生成代码执行与模型相关编译；到官方分栏末尾，无后续同日页。 |
| [cs.OS](https://arxiv.org/catchup?subject=cs.OS&date=2026-11-26&include_abs=True) | 1 / 0 / 1 | LLM 服务实际资源调度、持久进程和状态；到官方分栏末尾，无后续同日页。 |
| [cs.PF](https://arxiv.org/catchup?subject=cs.PF&date=2026-11-26&include_abs=True) | 1 / 2 / 2 | 性能测量、功热、工作负载与吞吐；到官方分栏末尾，无后续同日页。 |
| [cs.IR](https://arxiv.org/catchup?subject=cs.IR&date=2026-11-26&include_abs=True) | 9 / 5 / 6 | 排序、RAG 和记忆检索；到官方分栏末尾，无后续同日页。 |
| [cs.MA](https://arxiv.org/catchup?subject=cs.MA&date=2026-11-26&include_abs=True) | 9 / 10 / 9 | Agent 委派、状态隔离、多用户/组调度；到官方分栏末尾，无后续同日页。 |

[公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)为美国东部时区；11-25 周三 20:00 EST 对应北京时间 11-26 09:00。[官方假日公告](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)暂停的是 11-26 周四美国当地的批次，不是这个北京时间日。不能把 submit 字段、页首编号排序或仅显示 New/Cross 的近期榜行数当完整分栏。

## 去重、排除和恢复

- 公告回核：2611.33893 与 2611.34938 的 v1 提交都在 11-25 14:00 EST 截止前；按公告规则最早界为北京时间 11-26 09:00，精确 [33893 DOI](https://api.datacite.org/dois/10.48550/arxiv.2611.33893) / [34938 DOI](https://api.datacite.org/dois/10.48550/arxiv.2611.34938) 均为 `arxiv.content/findable`，`registered` 11-26T05:21:39Z / 05:47:56Z，两个区间都在目标北京时间日内，不称登记等于实际公开时刻。[cs.CR](https://arxiv.org/catchup?subject=cs.CR&date=2026-11-26&include_abs=True)只核 33741 是主类 New；[cs.SE](https://arxiv.org/catchup?subject=cs.SE&date=2026-11-26&include_abs=True)只核 34875 是主类 New，不扩分类扫描。
- 1,168 个 ID 是上述分栏归并的目录宽度，本次只对 scoped 线索和必要反证继续读摘要/证据，不把它们当作待逐项关闭的候选。排除样本包括 2611.33175（局部写作评分）、2611.33195（暂缓领域应用）、2611.34799（树 RL 实验未建立到大模型系统的直接效果）、2611.33160（议程与已有架构分类，未给新的可检验对照），均未因题名含 AI 直接准入。2611.34024 则因同输出、未更改项对照重评分噪声的可迁移设计准入，不使用临床结论。
- 早稿核查：公开根稿使用 [OpenReview 日期口径](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public) 的 `odate`，不是录用 `pdate`。[CogLoadBench poster](https://neurips.cc/virtual/2026/poster/150343) / `iqBkP1UEL0` 为 11-18 16:29 BJT，[RAP poster](https://neurips.cc/virtual/2026/poster/139509) / `LZ6PlPtTUt` 为 11-19 20:51 BJT；同题作者及核心摘要在先，精确 PDF 尚不可比，没有证实 v1 带额外本窗判断。[SparDA poster](https://neurips.cc/virtual/2026/poster/150897) / `ebgCEX65Tc` 11-18 16:26 BJT 已公开 GLM-5.1 原生 token DSA 精度主张；本窗 v2 虽为 Replacement，未另证一个相对早公开的新命题，原 Ch45 v1 结论不动。
- 修订例：OmniAct v2 与 11-26 Daily 的 v1 摘要和已有技术口径相同，未见实质更正；CompileMask 无实质信号，不逐版深读。另核一个在 cs.RO Replacement 明示撤回且本地无已采用痕迹的条目；不在报告保留候选或评分。LEGOSpec 列为有限数值归属更正，另三项重要修订见报告。
- 机构去重：[Anthropic 作者原文](https://www.anthropic.com/research/migrating-api-to-rust)首日期 11-25，次日北京时间的 CMS 修改不是机制修订；[Google Fuse 早稿](https://arxiv.org/abs/2609.17496v1)已有同核心；[MiniMax H3 文章](https://www.minimax.io/blog/minimax-h3-family)虽当窗但不是新可比实验。[Swarms](https://huggingface.co/blog/training-swarms)短跑指南与 [s³](https://arxiv.org/html/2611.08615v1)的四 Agent 归约同家族，无等预算单体新对照；AMD dashboard 是来源触发，不单独作模型/运行时候选。
- [stat.ME](https://arxiv.org/catchup/stat.ME/2026-11-26)只复查 2611.33493 主类 New，未展开统计类检索。
- 用户停查的源不通过作者引用、镜像、搜索替代或项目页恢复。
