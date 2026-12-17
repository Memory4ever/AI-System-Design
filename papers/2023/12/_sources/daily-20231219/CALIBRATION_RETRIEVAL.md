# 2023-12-19 非作者追加校准：检索近邻

独立复核聊天（非日报作者 Nearest），2026-12-10 BJT。仅校准下列三项，不重复已签的 Books POST，不代日级 §6。

窗口为 BJT 2023-12-18 全天。同一 [实榜早档](https://web.archive.org/web/20231218051949id_/https://arxiv.org/list/cs/new)与[右缘](https://web.archive.org/web/20231218153651id_/https://arxiv.org/list/cs/new)确认 N149/N183 与整体序号 #367（Cross）；三份 DataCite [N149](https://api.datacite.org/dois/10.48550/arXiv.2312.09631)、[N183](https://api.datacite.org/dois/10.48550/arXiv.2312.09716)、[Cross #367](https://api.datacite.org/dois/10.48550/arXiv.2312.09634) 定点实取 HTTP 200；registered 依次是 12-18 02:46:43Z、02:49:11Z、02:46:48Z，为阳性旁证而非首公开时刻；12-15 上传不作公告归属。下列均核精确 v1，不借更新正文。

| 项 | 准入与实质边界 |
| --- | --- |
| N149 [Context-Driven Interactive Query Simulations v1](https://arxiv.org/html/2312.09631v1) | **窄准，5，Ch66。** §3.3/Table 2 与 §4.2/Fig.5：真正消费前轮结果/相关性反馈的是 Doc2Query 路线；D2Q+ 相对 D2Q 使用模拟反馈，GPT+ 是附加主题描述和叙事的预生成查询，不能合写为 GPT 吸收在线反馈。§4.2 比较用 BM25，两套新闻测试集，不含实人测量；§4.1/Fig.3 的 effort、sDCG 和 sRBP 对动态停止不一致，effort 用 SimIIR 默认动作成本。已有同领域早期方法是对照，不重计为新技术；同题 [ECIR 出版版](https://doi.org/10.1007/978-3-031-56060-6_12) 在 2024，不以它补本窗 v1。 |
| N183 [Whiten-MTD v1](https://arxiv.org/html/2312.09716v1) | **窄准，6，Ch76。** §3 是先分别白化教师特征、L2 归一再量相似度，融合的是逐对分数矩阵，不是把所有教师向量拼接或直接白化已算分数。§4.1/T2 同三教师→R18，在 ROxf-M 上 max-min 67.63→74.67，而不白化时更高的是 max-rand 71.53；RPar 的策略排序不同。取同融合策略列的白化对照，另列单/多教师消融；不要把学生推理便宜当教师特征、白化估计和蒸馏总成本已测或免费。同题 [AAAI 出版原件](https://ojs.aaai.org/index.php/AAAI/article/view/28207) 是后续版本。 |
| Cross #367 [Vectorizing string entries v1](https://arxiv.org/html/2312.09634v1) | **窄准，5，Ch76。** §III-B、§IV-A Fig.2、Fig.6/TII 单列 many-to-one fuzzy join：同一近邻框架下比较表项编码，另有 AutoFuzzyJoin；每个数据集/方法在七个阈值（或目标值）里取最好 F1，这是受控比较，不是部署固定阈值的 held-out 表现。关键纠偏：这 50 组 join 都处于 diverse entries；dirty categories 的不增益来自另 14 项表格预测/列实验，不能搬到 join 或所有检索任务。只采这个实体对齐边界，不收整套表格分类。 |

未运行代码，未发现本轮可独立提出的共享 Books 写入；由作者按 §4 深度和既有 owner 处置。若后续发现同核心窗前公开原件，仅重判对应家族归属。
