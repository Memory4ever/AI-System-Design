# 2024-11-22 Daily：窗口与发现记录

核验窗口：2024-11-21 北京时间自然日。执行：2026-12-02 晚间（+08:00）。主报告的覆盖、候选、保留项和独立判断见 [日报](../../22/README.md)。

## arXiv：原日榜，而非回溯提交日期查询

[原始 cs/new 快照](https://web.archive.org/web/20241121024639id_/https://arxiv.org/list/cs/new) HTTP 200，
`Memento-Datetime` 和 `X-Archive-Orig-Date` 均为 `Thu, 21 Nov 2024 02:46:39 GMT`。
正文为 `Showing new listings for Thursday, 21 November 2024`；页脚已到末尾，无 more，
334 new、46 cross、201 replacements（581 行，宽发现集，并非当天项目候选或首公开量）。
原文件 1,731,824 字节，SHA256 `13467335a917c6d70e51c099723c88b68c9ef17141fdf4442772482639316732`。
按[当时适用的 arXiv 公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，
原日榜是美东前晚公告所对应的次晨邮件名单；本案美东周三 20:00 EST 为北京周四 09:00。
时间转换用于识别批次，不是反推出每篇的精确首公开秒数。原榜中的精确 arXiv ID 只证明本次 arXiv 事件；其他站点的先行正文另查。

在该单页先取表中 cs.CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 的主题交集，
按 Transformer、基础模型、注意力、低精度、GPU/并行/执行、训练目标、扩散、视频时间、工具/检索/Agent 等及同义表达查找；
补看标题中的 instruction、demonstration、feedback、tool、robot、video、search、context、编译/运行词，
以及对应 replacement comments/current notice。标题明确超界即止，题名歧义或有机制线索才读完整题摘，不把 581 行变成待逐项审阅任务。
以 arXiv ID 合并跨类，对版本查精确 v1/v2，对机构摘要与论文查同核首稿。

## 同核早稿、并行发布时间

有投稿线索才对 [OpenReview 公共题名索引](https://api2.openreview.net/notes/search) 用
`term=<原题名>&content=title&limit=8` 查询；以 `id==forum`、`odate`、`readers:[everyone]`、题名及摘要核心/正文路径核定，
忽略导入索引条目的无 `odate` 记录和一般搜索命中。直接 `/notes?id=` 的部分请求有 403 challenge，公开题名检索正常；未用 `cdate` 代替公开。

| arXiv 当窗事件 | 可复查的公开稿 | 原始 odate（UTC）与判定 |
| --- | --- | --- |
| [2411.12892v1](https://arxiv.org/abs/2411.12892v1) | [QbqLcwMXfF](https://openreview.net/forum?id=QbqLcwMXfF)，[PDF](https://openreview.net/pdf/b56dcf1794dade6fa5525d5c9b5f5382c7523249.pdf) | `1730873903306`（11-06），两处均以位置、query/token 和 value 的温度调节稀疏/相关性；不与名称近似的其他稿混为一篇。 |
| [2411.12992v1](https://arxiv.org/abs/2411.12992v1) | [04EC4ZnZJj](https://openreview.net/forum?id=04EC4ZnZJj)，[PDF](https://openreview.net/pdf/3182fbee67403ec98f7f114ce0d5398a511c94cf.pdf) | `1730873860644`（11-06），hash-indexed table 汇聚替代稠密线性投影的设计已存在；不把 FLOPs 当实测吞吐。 |
| [2411.12990v1](https://arxiv.org/abs/2411.12990v1) | [hcOq2buakM](https://openreview.net/forum?id=hcOq2buakM)，[PDF](https://openreview.net/pdf/67fe54ac5e7a95ec9c8c27be0ae64bcea5cdb236.pdf) | `1731500231348`（11-13），生命周期 46 项、24 benchmark 的 audit 同核，不是新语义。 |
| [2411.13055v1](https://arxiv.org/abs/2411.13055v1) | [f0GTSxGi6G](https://openreview.net/forum?id=f0GTSxGi6G)，[PDF](https://openreview.net/pdf?id=f0GTSxGi6G) | `1728008565725`（10-04），并行策略越过通信转折会换前沿、加 GPU 边际收益递减的主张同核。 |
| [2411.13117v1](https://arxiv.org/abs/2411.13117v1) | [ghH6YYDs15](https://openreview.net/forum?id=ghH6YYDs15)，[PDF](https://openreview.net/pdf/9c3d20977bfed992a2d4ef43add9dab503f608e2.pdf) | `1728008565725`（10-04），受限单层 encoder 的 amortisation gap 及分离 dictionary 与 sparse inference 同核；2025 正式版本不用于反推。 |
| [2411.13543v1](https://arxiv.org/abs/2411.13543v1) | [fp6t3F669F](https://openreview.net/forum?id=fp6t3F669F)，[PDF](https://openreview.net/pdf/35b37f490670a7fbcbd3500720ae9ca24f468.pdf) | `1728008565725`（10-04），用交互游戏区分任务进度和不同感知接口的先行同核。 |
| [2411.12828v1](https://arxiv.org/abs/2411.12828v1) | [Z5DXkGyHCc](https://openreview.net/forum?id=Z5DXkGyHCc)，[PDF](https://openreview.net/pdf/8e50edf7b0b94ba6e4e238bdaeeb357dd59fab8f.pdf) | `1719930600391`（07-02），OEDD 同一研究问题和 distractor 条件。 |
| [2411.13476v1](https://arxiv.org/abs/2411.13476v1) | [gwXfZ3xkUq](https://openreview.net/forum?id=gwXfZ3xkUq) | `1732159093024`（11-21 03:18Z），与原榜同窗；快照 02:46Z 已见 arXiv 正文入口，按 arXiv exact-v1 审，不叠计。 |
| [2411.12925v1](https://arxiv.org/abs/2411.12925v1) | [1Avb4jYjLb](https://openreview.net/forum?id=1Avb4jYjLb)，[另题 TMLR 稿](https://openreview.net/forum?id=zCMqpSePG6) | 分别 `1732372070306`（11-23）与 `1736725966717`（2025-01-12），都晚于本窗。 |
| [2411.12843v1](https://arxiv.org/abs/2411.12843v1)、[2411.12768v1](https://arxiv.org/abs/2411.12768v1) | [2JRrmzPQSc](https://openreview.net/forum?id=2JRrmzPQSc)、[ZGtcgeCpWB](https://openreview.net/forum?id=ZGtcgeCpWB) | `1750231122868`、`1750231377084`，均 2025-06-18，不抢占本窗日期。 |

## 本窗筛选的代表性排除和限制

| 线索 | 本次判断 |
| --- | --- |
| [2411.13157](https://arxiv.org/abs/2411.13157) | Speculative decoding 综述给 draft-/model-centric 分类，题摘未给改变验证目标估计或 SLO gate 的新可比证据。 |
| [2411.12758](https://arxiv.org/abs/2411.12758) | 摘要中的 StarCoder2 能耗逆转是重要核验方向，但没有把压缩格式、可用 kernel、运行时与工作量匹配后拆开，不把一套配置负收益提升成新的量化设计边界。 |
| [2411.13050](https://arxiv.org/abs/2411.13050)、[2411.13054](https://arxiv.org/abs/2411.13054) | 前者是专用近存 ADC 的 top-k 截断，受测 ViT/BERT 分类/SQuAD 不验证基座生成计算；后者处理通用 PIM 权重搬运，未给 LLM 具体 workload/state 限制。不是用“不是 GPU”排除。 |
| [2411.13082](https://arxiv.org/abs/2411.13082) | 偏好长解答是已有长度偏置的应用，未隔离增 token 预算与更有效搜索；GSM8K 小实验不改推理预算选择。 |
| [2411.13154](https://arxiv.org/abs/2411.13154)、[2411.13093](https://arxiv.org/abs/2411.13093) | 多种 query 去检索、从视频做 ASR/OCR/object 文本补检索各是现有通路的局部组合；没有据题摘建立可复用检索/表示失效边界。 |
| [2411.13547](https://arxiv.org/abs/2411.13547) | 路由、参数和反馈的类别用来诊断已有合同；静态生成扰动和分项监控未提供跨工具产物/真实执行的外部反证，不用错误类别个数、模拟工具反馈作为新执行机制。 |
| [2411.12986](https://arxiv.org/abs/2411.12986) | 高质量辅助语料对近源目标语言的局部收益未把迁移性质和语料质量贡献分离；不把不同目标评测提分扩大为一般分布变换。 |
| [2411.12982](https://arxiv.org/abs/2411.12982v1) | 原榜与当前 arXiv 均带 admin text-overlap 警示（与 [2303.04137](https://arxiv.org/abs/2303.04137) 其它作者）；接触条件的分层生成值得辨认，但不在尚未厘清学术归因时正面采用。 |
| [2411.12762](https://arxiv.org/abs/2411.12762)、[2411.12882](https://arxiv.org/abs/2411.12882) | 不采可操作规避、攻击生成/利用细节，也不从攻防设定外推系统安全；仅保留身份与排除边界。 |
| [2411.12783](https://arxiv.org/abs/2411.12783)、[2411.12915](https://arxiv.org/abs/2411.12915) | 领域任务医学多模态；AI for Science 暂缓，不阅读/收录操作性材料。 |

同日 replacement 定点回溯（按原榜 HTML 的 exact-v2 链接，非当前 latest）：

- [Q-DiT v2](https://arxiv.org/html/2406.17343v2)：有实质新证据，视频的质量边界不能从 v1 ImageNet 外推，进入有限深审；v1 已有每组读取当次激活 min/max，不把 v2 的标题重述当机制首发。
- [Mono-InternVL v2](https://arxiv.org/html/2410.08202v2)：v1 / v2 摘要与 v2 前言、对照表核对，改变了摘要所用的 OCRBench 比较对象和 benchmark 计数陈述，核心仍是冻结语言参数后逐级训练视觉 experts；相对 InternVL-1.5 的 TTFT 幅度未变。保留精确版比较对象；仅改参照/展示，不据此产生新架构或可比 latency 决策。
- [Delta-CoMe v2](https://arxiv.org/abs/2406.08903v2)：对 v1 摘要及 comments，混合精度压 delta 的主张相同，见 NeurIPS 出版身份注明，未见会改变受支持命题的新说明。[INFERMAX v2](https://arxiv.org/abs/2411.07447v2) 同题摘、非当前 v5；[TREACLE v2](https://arxiv.org/abs/2404.13082v2) 的文字/公式显示小改，保同预算策略与任务对照。均不按版本号单独入选。
- [Unlearning v2](https://arxiv.org/abs/2411.12103v2)：v1/v2 官方题摘对照未见改变中心发现的更正，链接格式变化不触发重审；不采用底层风险测试或恢复操作。

机构目录未恢复的部分显式保留为覆盖局限，不能用本站邻日、搜索未命中或首屏推断无遗漏。
