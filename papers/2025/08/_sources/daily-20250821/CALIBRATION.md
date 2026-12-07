# 08-21 · arXiv 原公告与首批候选校准

08-21 日报只处理 2025-08-20 BJT。重新加载本日的合同、日频来源与 ROADMAP。按[正式归档定位](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250820120000)正常取得 [arXiv 官方原榜正文](https://web.archive.org/web/20250820120253id_/https://arxiv.org/list/cs/new)，HTTP 200，`Memento-Datetime: Wed, 20 Aug 2025 12:02:53 GMT`，页头 Wednesday, 20 August 2025。解压响应 2,280,653 bytes，SHA-256 `ebc4188b2401b3a7254fae3b39f6186d49c8cb3def67b92d17184669e4e75afd`，426 New、55 Cross、280 Replacement，共 761 个不同 arXiv ID。抓取时刻不作单篇首公开时刻，不用 Catchup，也不拿前一日提名当本日内容。

## 首批准入提议

初步按主题浏览本日 New/Cross 的题名与类别，围绕训练和并行、推理内存、生成表示与 Agent 评价读取下表及排除样本完整题摘，共 12 条。原榜是定位，不是已审数量；以下仅是独立准入输入，不计已审候选。

| 榜位与版本 | 可验证的技术差额及必要反侧 |
| --- | --- |
| #45 [Dynamic KV Placement](https://arxiv.org/abs/2508.13231v1) | 异构内存放置上界，区分容量、带宽和算子访问时间；先核优化模型约束与上界条件，不当实际 scheduler、可实现带宽或生产收益。 |
| #78 [X-MoE](https://arxiv.org/abs/2508.13337v1) | 细粒度专家同时改变重复 dispatch、padding 和激活驻留。核 AMD 实际拓扑、padding-free 与 sharding 的相互依赖、端到端训练和最大可加载模型的不同分母。 |
| #106 [GPU-aware Allreduce](https://arxiv.org/abs/2508.13397v1) | 同 GPU 多进程/多 CPU lane 给大规约另一通信划分；核复制、同步、分段粒度、链路与基线的匹配条件，不用微基准证明整轮训练更快。 |
| #169 [Visual Gaussian Quantization](https://arxiv.org/abs/2508.13515v1) | 在视觉码本里显式表达位置、形状等结构；核同 token/同密度的对照、真实存储率、重建/生成的不同协议，不把 rFID 当下游语义。 |
| #210 [MSRL](https://arxiv.org/abs/2508.13587v1) | 图表转表示同时核结构规则和渲染后布局，区分训练人口增长及多粒度 reward 增量；只看受控良性图表、代价和评价污染，不执行生成代码。 |
| #296 [DARS](https://arxiv.org/abs/2508.13755v1) | 分离题内增加采样和每次更新增加题数；检查固定轨迹/总生成预算、pass@k 和 pass@1 的各自反侧，无训练配平不采正交或免费。 |
| #397 [LongMab-PO](https://arxiv.org/abs/2508.13993v1) | 在偏好数据产生时选择条件片段，与 DPO 目标及部署检索分离；核 chosen/rejected 固定人口、段落重合、验证分母和额外生成与 verifier 成本。 |
| #25 [MM-BrowseComp](https://arxiv.org/abs/2508.13186v1) | 查询端和证据端模态可分测，checklist 不替真实路径因果；核文本/多模态臂、工具调用和 judge 预算，只取良性证据评价。 |

#8 可持续 AI 训练综述尚无新受控基准；#139 传统视觉编码与 MLLM 的结构对读有价值但题摘未给可独立采用的机制或对照。#11 Chain-of-Agents 和 #13 Cognitive Workspace 是具名下一线索：前者先用既有公开事件去重且只证良性训练/评价边界；后者须核 0% 对照是实现选择还是 RAG 必然，不能由题摘比率准入。其余主题、具名重要修订与安全/纠错标志继续定点检查，未宣称已扫完。

## 当日机构具名正控

已实读 [Google Research 08-20 正式 Blog](https://research.google/blog/securing-private-data-at-scale-with-differentially-private-partition-selection/) 与 [PMLR 同核 ICML 2025 论文](https://proceedings.mlr.press/v267/chen25m.html)。PMLR 已给并行用户级 DP 分区选择和受控实验，博文重述它，不以 08-20 给论文重新定日期；只跟进博文新增的公开实现是否为当日独立制品及独立评价增量。Google 的博客正控不闭合另一支学术目录。其余机构按实际日期切片核；混元保持零请求。
