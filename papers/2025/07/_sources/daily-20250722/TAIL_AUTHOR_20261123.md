# 07-22 Daily 尾批作者审阅

窗口仅 2025-07-21 BJT。[当期 arXiv CS 公告](https://web.archive.org/web/20250721114742id_/https://arxiv.org/list/cs/new)回放标题为 Monday, 21 July 2025；四项均是 New，不是 Cross 或 Replacement。以实际公告归窗，精确 v1 的 07-18 是提交而非公告。受理范围来自[非作者覆盖与准入回执](INDEPENDENT_COVERAGE_20261123.md)，以下只记录作者对这批的版本和证据处置，不重复日级来源记录，也不签 DAY。

| 公告 / 家族 | 正式早版与状态核对 | 固定证据与复核点 |
| --- | --- | --- |
| #153 `SF-2025-ARXIV-2507-13666` KiC | [arXiv](https://arxiv.org/abs/2507.13666v1)仅 v1；同题同作者的 [IEEE SMC proceedings DOI 登记](https://api.crossref.org/works/10.1109/SMC58881.2025.11343731)印刷日期 2025-10-05，[会议原站](https://www.ieeesmc2025.org/)会期 10-05 至 10-08。正式渠道不是 7 月早版，不把 DOI 登记日当作公开日。 | [v1 §§III–IV](https://arxiv.org/html/2507.13666v1#S3)，核 10 次弱采样、Table I 同判分比较及 Table III 仅选代表不是整条级联；不给服务 SLO。`INFER-SCHEDULING` Ch56「从经验 confidence threshold 到有条件的 Risk Contract」已有开放答案分簇、接受／升级、校准与重复采样的费用，KiC 是其中不带风险保证的阈值实例。 |
| #196 `SF-2025-ARXIV-2507-13758` THEATER | [v1 题名](https://arxiv.org/abs/2507.13758v1)与 WIP 公告相合；[arXiv 历史](https://arxiv.org/abs/2507.13758)列后续 v2 07-22、v3 09-29，现页改题，不是本窗题名、正式早版或撤回公告。未定位更早同核正式原件。 | 精确 v1 §§2.2–2.3、3.2、3.4：只核成对选择和参考标签、事实与人类偏好两种分母，以及受测相对表现反转；条件、数据与模型差异不支持训练因果。`PLATFORM-EVALUATION-SYSTEM` Ch66「参考答案可信，也不意味着judge能中性地使用它」已区分标签准确率、格式敏感性与人审/可执行复验；不查或记录测试构造与操作。 |
| #274 `SF-2025-ARXIV-2507-13934` DiViD | [arXiv 历史](https://arxiv.org/abs/2507.13934)列 10-05 v2，[CVF 正式 ICCV Workshops 记录](https://openaccess.thecvf.com/content/ICCV2025W/DRL4Real/html/Gheisari_DiViD_Disentangled_Video_Diffusion_for_Static-Dynamic_Factorization_ICCVW_2025_paper.html)为 2025 年 10 月，均后于本窗。旧 [DBSE](https://arxiv.org/abs/2406.18131)是明确先前方法：首个序列元素供静态表征，并非此稿的条件扩散路由和 §4.2 对照，不将首帧取静态算作新机制。 | [v1 §§3、4.2/Table 1](https://arxiv.org/html/2507.13934v1#S3)。交换后的联合正确、身份/动作单项、冻结探针的跨码泄漏分开。`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 的视频全局／局部条件段、后接「频带分路仍只是学习先验」，已警示条件路径不认证因果解耦；本项的帧级消费与交换是可核实例，但有限人口和未隔离的多项设计，不改长期章结论。Ch23 不另收解码路线。 |
| #279 `SF-2025-ARXIV-2507-13942` Generalist Forecasting | [v1 是原公告题名](https://arxiv.org/abs/2507.13942v1)，[v2](https://arxiv.org/abs/2507.13942v2)为 2026-04-15 改题、加作者；[作者主页](https://shiry.ttic.edu/)称 technical report，未定位窗前同核正式版。 | [v1 §§3–6](https://arxiv.org/html/2507.13942v1#S3)，核真实观测训练的固定任务头、4→12 帧和 Fig. 3/Table 2 的逐例/分布读数反差。`MULTIMODAL-WORLD-MODELS` Ch25「Predictive environment model」与后继「Controllable world model」规定观察预测不能回答动作改变的后果；同章后段也要求按历史验证分布。本论文未隔离主干与配套预测器和读出，聚合分数不验按单一历史的校准；保留窄测量证据、不改状态转移或规划论述，不另立 owner。 |

代表排除 New #238 [InTraVisTo v1](https://arxiv.org/abs/2507.13858v1)：当期完整摘要给的是逐层 token 读出和 Sankey 可视化，能服务诊断；没有独立对照或干预证据支持把图上的流量当成因果归因，因此不纳。只有发现预先界定的因果主张和可核干预或独立比较时才定点重开，不因图形复杂而展开。

尾批复核只需上述版本与正反证、实际 Books 处置和 #238 边界，无须重读原 15 项证据或扩大宽榜。未改共享书稿、来源覆盖记录或日级结论。
