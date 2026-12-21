# 2023-10-05 Daily | 同期 Issue 具名补筛

作者补证，非独立回执。源窗为北京时间 2023-10-04，UTC `[2023-10-03 16:00, 2023-10-04 16:00)`。重取 [Issue #24 对象](https://api.github.com/repos/qiaoyuet/arxiv_daily/issues/24)，按 abs/pdf ID 合并得 83 个唯一条目；五个具名 ID 均在 [Issue 正文](https://github.com/qiaoyuet/arxiv_daily/issues/24#issue-1926666751)，不在评论。对象 `created_at=2023-10-04T17:23:28Z`、`updated_at=2023-11-22T19:56:38Z`，只作发现；不把 Issue 时间、题名或现存编辑当作官方公告、New/Cross 分类或覆盖证明。不重跑原有 33 项，不使用 Catchup 或暂停来源。

## 时间和早稿归属

按[官方历史公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：2023-10-02／03 是 EDT，周一 18:00Z 之后、周二 18:00Z 之前的合格投稿最早于周二 20:00 EDT，即 `2023-10-04T00:00:00Z` 公告。逐条以 arXiv v1 提交史和同一 arXiv DOI 的 `registered` 配对；DataCite 实返 `arxiv.content`、`findable`。五个 `[最早可能公告, registered]` 均完全落在北京时间 10-04。`registered` 为登记上界，不是实测公告时刻；不使用 `created`／`updated` 当公开时间。

| 材料 | v1 提交 UTC | DataCite 登记上界 UTC（均为 10-04） | 窗前同稿或独立制品定点 |
| --- | --- | --- | --- |
| [PTD 01698](https://arxiv.org/abs/2310.01698v1) | 10-02 23:36:13 | [01:24:28](https://api.datacite.org/dois/10.48550/arxiv.2310.01698) | 同作者同题 [ICLR note](https://openreview.net/forum?id=DjeQ39QoLQ) 的公开题名 API 返回 `readers=[everyone]`、`odate=1697213872796`（北京 10-14）；9 月 `cdate` 是创建而非公开。[ICLR 2024 正式稿](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8e3b10c517340ea86e37efe088fbca8d-Abstract-Conference.html)不回填。此前 S4、S4D、S5 是对照家族，不是本项的 PTD 比较。 |
| [评审反馈 01783](https://arxiv.org/abs/2310.01783v1) | 10-03 04:14:17 | [01:26:30](https://api.datacite.org/dois/10.48550/arxiv.2310.01783) | [Stanford HAI](https://hai.stanford.edu/news/researchers-use-gpt-4-generate-feedback-scientific-manuscripts)报道 10-26，引用 arXiv；提取的同题 OpenReview 聚合记录无可用 `odate`。v1 描述更早的用户试用，不因此认定对外首发了研究全文或图表。[作者仓](https://github.com/Weixin-Liang/LLM-scientific-feedback)可见主页，历史 API／列表分别受 403／429，未找到可绑定窗前日期的同结果；不声称试用服务因本窗首次开放。 |
| [HPCClusterScape 02120](https://arxiv.org/abs/2310.02120v1) | 10-03 15:03:10 | [01:34:29](https://api.datacite.org/dois/10.48550/arxiv.2310.02120) | [VDS@VIS 官方日程](https://www.visualdatascience.org/2023/program/)列同题报告于 10-23；所见议程提供题摘，未给可定为窗前公开的 §6 诊断正文。同题聚合记录无可用 `odate`。生产部署及内部访谈早于写稿不等外部公开；本次只采用 v1 的公开病例，不重新计软件上线。 |
| [Direct Inversion 01506](https://arxiv.org/abs/2310.01506v1) | 10-02 18:01:55 | [01:19:51](https://api.datacite.org/dois/10.48550/arxiv.2310.01506) | 后来的 PnP Inversion 为同作者家族，[OpenReview](https://openreview.net/forum?id=FoMZ4ljhVw)题名搜索实返公开 `odate=1697213872796`，不是 9 月私下提交。现 [作者代码仓](https://github.com/csiejimmyliu/direct_inversion)无窗前可定时的表，公开历史入口 API／列表受 403／429，论文所指 [项目页](https://idea-research.github.io/DirectInversion/)现返 404。只收当窗 v1 的原表，不套 ICLR 后稿、后来基准文件或旧 DDIM／P2P 机制日期。 |
| [制品命名 01642](https://arxiv.org/abs/2310.01642v1) | 10-02 21:13:32 | [01:23:10](https://api.datacite.org/dois/10.48550/arxiv.2310.01642) | Issue 与 v1 PDF 为 **Exploring Naming Conventions (and Defects)**，arXiv 版本史同 ID 连到 2024 v2、2025 v3；DataCite 当前显示 v3 的不同题名／作者名单，HTML `v1` 也给不同题名，因此日期只用该 DOI 的初次登记，正文只用 [22 页固定 v1 PDF](https://arxiv.org/pdf/2310.01642v1#page=1)。[Loyola 同题题录](https://scholars.luc.edu/en/publications/exploring-naming-conventions-and-defects-of-pre-trained-deep-lear/)给年份并链接 arXiv，非窗前原稿；更早的同作者 Hub 复用研究是同主题先行，不是 v1 的 DARA 人复核计数。 |

题名查询与旧制品检查只用于识别日界内外的同一证据。已确认的是各自 arXiv v1 的本窗公开，不宣称全渠道首发；若有此前公开的固定正文与同一表，只重开相应差额，不移除或改写其它旧有日期。

## 采用边界和 Books 最小差额

| 材料 | 证据与直接反侧 | Books 处置建议（未写） |
| --- | --- | --- |
| PTD | [v1 §3.2–4.2](https://arxiv.org/html/2310.01698v1#S4)区分对固定输入的收敛与系统一致频响；对 HiPPO 作小扰动再换基，主张的是给定读出／归一化假设下虚轴频响误差上界，不采用 Thm 3 排版的等号为逐点等式。[§5 Table 1 / Fig. 3](https://arxiv.org/html/2310.01698v1#S5.T1)有同系列收益、Path-X 反退和扰动过小／过大的反侧。 | `MODEL-LONG-CONTEXT` [Ch22 固定动力学](../../../../../books/part-02-model/22-long-context.md#从固定动力学走向选择性与耦合)已有任务频响预拟合、可学习极点／状态稳定分责；缺的是「近似 HiPPO 时同时验基变换条件数和初始化频响」。最多一小段；保留 DPLR 和不适配时的回退，等待非作者 PRE；不改 scan 或吞吐论点。 |
| 评审反馈 | [v1 Fig. 2 与方法](https://arxiv.org/html/2310.01783v1)的 hit rate 区分真实 paper–review 配对和同馆／同年洗牌，人–人按点数控制；LLM 也参与提取与语义匹配。拒稿组 LLM–人 47.09%、人–人 43.80% 以正文和图的比较对象为准，不复制摘要混写；主观有用度不测修稿后质量。 | `PLATFORM-EVALUATION-SYSTEM` [Ch66 Agreement](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)已要求绑定人口、量尺和分母且不授真值。洗牌是受限纸件相关性反证，留日报，不立通用审稿器。 |
| HPC | [v1 §6.2 Fig. 3、§§7.1–7.2](https://arxiv.org/html/2310.02120v1#S6.SS2)在 64 A100 的 DP／节点内 TP 作业把同作业每节点主卡与其他卡分开看，按同时间段下钻；进一步 profiler 才支持通信负载偏置。三位使用者的研究和案例不提供故障检测率、净利用率收益或通用阈值。 | `PLATFORM-MONITORING` [Ch67 分层集合通信遥测](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#collective-telemetry先聚合定位再短时展开)已分 rank 聚合、时间对齐与临时取证；界面、阈值和 64 卡实例不另写。 |
| Direct Inversion | [v1 §4.2 Algo. 1](https://arxiv.org/html/2310.01506v1#S4.SS2)只对源参考分支应用反演偏差修正，不给目标分支加同一修正；编辑仍可读取源参考。[§5 Tables 1–2](https://arxiv.org/html/2310.01506v1#S5.T1)的保真、指令相似度和耗时不是同一排名。 | `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部编辑](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)已有编辑支持、源参考读取和最终保真三者分验；相邻反演段没有明说「只修源参考轨迹，不用源残差直接改目标采样」这一分责。仅建议一小段，另要 PRE，不归为一般无损或加速。 |
| 制品命名 | [v1 §§7–9 / Table 4](https://arxiv.org/pdf/2310.01642v1#page=16)分别核名字、声明架构、载入后的结构；8744 个筛过的 Hugging Face 制品中，DARA 指出 149 个结构异常候选，人工判 4 个错标、6 个少标。表中相对 8744 的两个百分比与分子分母不符，只收原计数。另 368 个来自四个受管模型库，其中 87 个离群样本没有该类已确认问题，不等证明受管库的错误率为零；聚类也看不出其训练数据和血缘。 | `PLATFORM-MODEL-REGISTRY` [Ch59 文件路径与身份](../../../../../books/part-06-ai-infrastructure/59-model-registry.md#文件路径不能承担模型身份)及[可执行架构身份](../../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)已覆盖名字仅作发现、身份须据不可变产物与架构核实；旧样本比例和聚类规则不升为准入政策。只记防御性制品核对。 |

交独立复核只包括上述五条日期、采用边界与 Books 处置，近邻明确反侧如上。没有处理完整 Issue 的其它条目、其它机构入口或同期榜缺档；不修改 CONTINUATION、§6 或 Books。
