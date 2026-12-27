# 2023-02-14 Daily：独立首批准入校准

主线程非本日作者。复算北京时间 02-13 和 [档存实际原榜](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new)的 Mon 13 Feb 头，New #1–226、Cross #227–258、Replace #259–443。逐个看拟入选完整题摘，不把榜回放或 574 个 DataCite 记录等同逐篇评阅。以下是准入而非结案。

| 原榜项 | 准入边界 |
| --- | --- |
| #13 [EVALM v1](https://arxiv.org/abs/2302.04931v1) | 保模型可读取 256k 与实际多示例收益之间的差；核 8k/16k 的训练配方、任务最佳长度差异与长外推，不将宣称最大长度当质量。 |
| #28 [Invariant Slot Attention v1](https://arxiv.org/abs/2302.04973v1) | 可审物体自身坐标加入 Attention/生成后的等变及样本效率，对照 group、所允许变换与数据，不授任意场景真实几何。 |
| #56 [APR v1](https://arxiv.org/abs/2302.05020v1) | 限普通软件正确性的防御性评估：数据泄漏/题目构造、是否提供错误位置以及监督模型可能过度依赖位置。不要读取或复述具有攻击利用的案例或步骤。正式 ICSE 页不使本次 arXiv 成为任意晚版。 |
| #65 [PATCorrect v1](https://arxiv.org/abs/2302.05040v1) | 相同 NAR 文字后处理是否受独立音位建模影响；比较三个语音转写上游和两语料，不能用框架更换同时给延迟归因。 |
| #79 [BEST v1](https://arxiv.org/abs/2302.05075v1) | 可审连续姿态怎样构建离散遮盖目标，但**不可称唯一全球最先**。AAAI 官方 [技术日程 #2319](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Updated_AAAI-23-Technical-Schedule-FEB09.pdf#page=33) 同题同作者，夏威夷 02-12 09:30–10:45 是北京时间 **02-13 03:30–04:45**；[海报表 #2319](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Sunday-February-12-Poster-Session-Schedule-1.pdf#page=1)与[总表](https://aaai-23.aaai.org/wp-content/uploads/2023/02/AAAI-23-Program-V5.pdf#page=6)的当地 18:00–20:00 为北京时间 **02-13 12:00–14:00**。口头、海报与 arXiv 批次均在同一窗，可以同家族保留；日程只证安排，不证明讲稿实际公开、全文顺序或提前一日。 |
| #90 [PVI augmentation v1](https://arxiv.org/abs/2302.05096v1) | 保无筛选 ICL 合成可能无效及按可测效用过滤的对照；few-shot 和 full-shot 分开，同时核训练、筛选、原任务影响。 |
| #100 [Example-Based Sampling v1](https://arxiv.org/abs/2302.05116v1) | 保非规则点集与网格卷积之间的 OT 匹配，核对原分布/还原误差与二维假设，不把可微模型当没有优化成本。 |
| #105 [Translating NL to Planning Goals v1](https://arxiv.org/abs/2302.05128v1) | 保分开规格正确性与规划器执行，数值、空间、歧义及提示失稳是直接反侧；只用非风险普通任务，不泛化控制安全。 |
| #136 [HIR v1](https://arxiv.org/abs/2302.05206v1) | 可审反馈重标成已达目标并走监督更新，而非宣称任意反馈无需 critic/reward 即同成效；核对 baseline 预算和 BigBench 受测样本。 |
| #208 [Mixed-Precision PTQ v1](https://arxiv.org/abs/2302.05397v1) | 保无需训练数据标签但仍有校准集和设备合法位宽的 layer allocation；实测、代理和目标函数分开，不能从无微调称零成本。 |
| #224 [ViT-22B v1](https://arxiv.org/abs/2302.05442v1) | 保大规模训练链的层结构、稳定化及吞吐配合；下游多为冻结骨干线性评估，不等全部迁移能力、生产加速或其它尺度定律。[Google 作者博客](https://research.google/blog/scaling-vision-transformers-to-22-billion-parameters/)署 03-31，是后续渠道，不推回本窗。 |
| #242 [SS-DDPM v1](https://arxiv.org/abs/2302.05259v1) | 保 star-shaped noising 的高斯特例、指数族足够统计和选择合适约束域的关联；实验不证明任意 noise distribution 均等效或可高效抽样。 |

重要修订分别准入并不重复评分：[PFGM++ v2](https://arxiv.org/pdf/2302.04265v2) Table 1 有类条件 35 NFE 1.74/1.79，对 v1 是新块，不是总体均值；[PROD v2 §5.7/Table 7](https://arxiv.org/html/2209.13335v2#S5.T7)新工业任务反例可用，作者发现记录写 §6 的链接说明应更正为 **§5.7**，不能把私有测试作复现；[PLOT v2](https://arxiv.org/html/2210.01253v2#A2.T3) RN50/16-shot 平均读数须保对照同条件、不称每项皆涨；[ASIF v2](https://arxiv.org/html/2210.01738v2#Ax1.T2) (p,k) 按不同数据集选会改变结果，非跨域统一超参；[ObjMLM v2](https://arxiv.org/html/2210.07688v2#S3.SS1)按原 CHAIR 核分母口径、v2 正文仍与公式有冲突，只作为纠错，不把新版总体数字当重新计算或新算法。

分层抽查：#88 数据/标签/评估主要是封闭电商检索，不因线上部署改变通用接口证据；Q-Diffusion 的时间步校准 v1 已有，本次 v2 不新增 v3 跳连机制；MRLA 同一正文，MLM mask-rate 的随机初始参考有训练不足反侧，不能把设定变更当新主结论；DAP/STAR 分开辨标题变更与同实验。安全范围外材料未取正文，不以此论所有公告条目均已审阅。
