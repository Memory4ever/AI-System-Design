# 2025-07-17：有界主题尾批与来源停点

只核 07-16 BJT。再次解析 [CS 官方公告原件](https://web.archive.org/web/20250716123305id_/https://arxiv.org/list/cs/new) 的 838 条并结束于 #838，按[合同十二类](../../../../../docs/RESEARCH_SOURCES.md#arxiv-查哪些分类)的主/交叉类进入主题补检；本轮具体题名同义词为 `in[- ]context|post[- ]train|multi[- ]modal|context window|large language model|transformer|sparsity|distribut(ed|ion) inference|speculative|agentic|llm serving|tensor core|mixture of expert`，有 68 入口（40 New、1 Cross、27 Replacement），不把词面命中视为独立已审，也不重复计 [前两批](CALIBRATION.md#第二批主题入口的完整题摘18-项) 和[独立分层/强信号检查](REVIEW_AVICENNA.md#arxiv-覆盖分层与强信号增量)。对下面 11 个题名实际展开当页题摘；对有技术差异与修订可能的再取具名精确原文或标清继续点。

| 公告位置/ID | 当日处理 |
| --- | --- |
| New #22 `2507.10581v1` | [Theorem 1 的证明](https://arxiv.org/html/2507.10581v1)由连续性划分一般小区域，但随后直接假设每个区域可由单超平面与余集分离，还假设 token 级线性投影可以构造整序列区域指示；前一步不蕴含这些性质。没有足以支持摘要定理的新证明，不入候选。只否决这份论证的采用，不断言单层绝对不能具备其他假设下的普适性。 |
| New #25、#58 `2507.10584`、`2507.10630` | 分别是既有 RAG/政策校验的应用管道和气象 KG 检索到 mock API 应用；原题摘没有分离独立权限/证据门、与弱基线外的控制对照不足。不读可执行案例，不把语法/单域调用率当通用工作流安全。 |
| New #140、#404、#450 `2507.10855`、`2507.11423`、`2507.11539` | 已读精确方法与决定性对照，并纳入本日报候选。原公告确定公开日，不用 PDF 题头提交时间。 |
| New #142 `2507.10860v1` | [v1 §2.1.1/T1](https://arxiv.org/html/2507.10860v1#S2.SS1.SSS1) 给出 15 秒块对角语音 encoder 自蒸馏和独立静音块的预计算条件：causal 跨块依赖则不能缓存将随早段输入变化的静音输出；较短块的 WER 可明显反退。论文标题与 [ICML 7/18 workshop](https://ttodlerfm.gitlab.io/program/)同核，会期不能定早稿发布日期；官方议程明确链接同核 [OpenReview 6lC3MPFbVg](https://openreview.net/forum?id=6lC3MPFbVg)，正常打开后要求浏览器验证，未绕过；此保窗口公告和精确技术判断但不收首发候选，待同稿原公开证据，不用现有产品仓提交替代。 |
| New #266 `2507.11102` | 初判按旧方法排除，经非作者发现输出协议差额定点重开。[NeurIPS 2024 原文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/fe692980c5d9732cf153ce27947653a7-Abstract-Conference.html)已有 identify-then-detect；[精确 v1 §3.4–3.5 / Table 5](https://arxiv.org/html/2507.11102v1#S3.SS4) 由专用回归头切到数值文本。保解析、精度、几何验证边界；对照同时换视觉编码器，另有规模变化。已按[正式证据](../../17/README.md#4-证据与知识整合)和[独立复验](REVIEW_AVICENNA.md#最终独立复验证据通过当前文件待同步)纳入仅报告，5 分。 |
| Replacement #677/#734/#786 | 比 [EntroLLM v2](https://arxiv.org/html/2505.02380v2#S4.SS3)/[v3](https://arxiv.org/html/2505.02380v3#S4.SS3) §IV-C 与表 II，Jetson/四 CPU 线程及 uint4 分项、GSM8K 反例早已有；比 [ContextCache v2](https://arxiv.org/html/2506.22791v2#S3)/[v3](https://arxiv.org/html/2506.22791v3#S3) 的分层匹配和评估，主方案和 10.9/14.8/约 10× 的对应对照不变；比 [ProactiveBench v1](https://arxiv.org/html/2507.09313v1#S3)/[ProactiveVideoQA v2](https://arxiv.org/html/2507.09313v2#S3)，名称变化外 PAUC、样本量与 Tables 3–5 保持。未定位足以改变本窗采用的新机制或分母，不以现行下一版套旧版，也不认证全文逐字同一。 |

## 具名机构与资产

- [Hume 来源回执](SOURCE_HUME.md)明确区分官方日期流、不可恢复历史切片和有条件缺口，保实际可见范围。Anthropic 当日可能存在的产品/任命非技术候选；不用当前页 CMS 午夜字段反推原新闻实际分秒。
- Seed API 复跑（11:11 BJT）：`article_type=2, locale=en, publish_year=2025, count=100, order_desc=true` 的 p0/p20 分别 15/18 条；p0 07-22 至 07-15，p20 从 07-14 起。`article_type=1` 的 en/zh p0 HTTP 200 仅元数据（94，next 20），p20 只见 06-12 SwiftSpec 一项。不拿缺少条目解释成零；保原运行 18 的旧观察，但以本次可复查范围编写源表。不扫描 AI for Science。
- [FUDOKI 作者仓](https://github.com/fudoki-hku/FUDOKI#news)明确 05-26 技术报告、07-16 权重与 demo、07-24 新实验。07-16 [作者模型仓](https://huggingface.co/LucasJinWang/FUDOKI/commits/main)的两权重分片落在本窗；这是制品供给，不等出现新的训练、状态或评估机制。旧版 [arXiv](https://arxiv.org/html/2505.20147v1) 与后端设备模板不混载，未运行 demo，不由可下载推时延或质量。
