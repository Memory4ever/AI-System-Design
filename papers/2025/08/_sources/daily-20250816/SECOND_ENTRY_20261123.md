# 2025-08-16 后批拟准入

只核 2025-08-15 BJT。本批沿用[原榜、相邻公告和计数](./CALIBRATION.md#官方原榜与日期对照)，从原榜重解析下面六个题摘及榜位，六个 ID 均在 New #1–458；两侧官方回放没有这六个 ID。逐条核固定 v1 的提交戳（下表为 UTC）；提交戳单独不是公开日期。下列五项待独立校准，不累加到正文十项，不给 Books PRE 或日级结论。

| 拟准入及固定版本 | 当窗与同核边界 | 候选贡献和最小必要反侧 |
| --- | --- | --- |
| New #101 [For-Value v1](https://arxiv.org/abs/2508.10180v1) | 08-13 20:33:06 提交；原榜 08-15 BJT。v2 08-18，v3 2026-04；2026-07 [ACL 正式稿](https://aclanthology.org/2026.acl-long.664/)作者和实验版本已演进，不作初版证据。另见 [OpenReview 记录](https://openreview.net/forum?id=VxqoVbhkI7)，到浏览器验证处停止，不据此宣称状态或更早公开。 | 大模型用梯度/Hessian 逐样本估值成本高；以单次前向所需的隐藏表征和预测误差对齐作排序代理，改变估值本身是否必须走反向。固定 v1 核近似的假设、真实下游重训或错标对照及同人口成本，不能称精确归因。Books 先查 `TRAIN-DATA` Ch27。
| New #175 [ReconVLA v1](https://arxiv.org/abs/2508.10333v1) | 08-14 04:20:19 提交；原榜 08-15 BJT。[作者项目](https://zionchow.github.io/ReconVLA/)展示同核；[AAAI 正式页](https://ojs.aaai.org/index.php/AAAI/article/view/38921)为 2026-03-14，不替初版。 | 动作监督不直接保证对齐操作目标；训练用目标区域重建给 VLA 额外视觉约束。核同基座移除重建臂、区域标注与泛化边界，区分训练重建与在线视线传感或因果注意力证明。Books 先查 `MULTIMODAL-EMBODIED-VLA` Ch26，不认通用机器人安全性。
| New #209 [LeanRAG v1](https://arxiv.org/abs/2508.10391v1) | 08-14 06:47:18 提交；原榜 08-15 BJT。固定 v1 自链的[作者仓](https://github.com/KnowledgeXLab/LeanRAG)与[AAAI-26 正式稿](https://ojs.aaai.org/index.php/AAAI/article/download/40789/44750)均为同核身份线索；不从仓当前页推首个制品时间。 | 对层级摘要仅独立检索时无法沿关系补证的问题，显式建聚合节点之间的边，从命中的细粒度实体往上取证。核 v1 的边和遍历是否独立可替换、基线有没有配平索引与 token 预算；冗余指标不是整链延迟。Books 先查 `AGENT-RAG` Ch76，不把一般层级摘要重写为新机制。
| New #223 [CorrectNav v1](https://arxiv.org/abs/2508.10416v1) | 08-14 07:39:26 提交；原榜 08-15 BJT。[作者项目](https://correctnav.github.io/)展示同核；[AAAI-26 正式稿](https://ojs.aaai.org/index.php/AAAI/article/download/38942/42904)不回填。 | 正常轨迹监督少见策略自己走偏时的状态；用训练集自身偏航轨迹补感知和纠偏动作监督，再继续训练。核 v1 偏航识别／训练监督与部署时传感的分离、给定同类数据量时纠偏监督的对照与仅测试环境内的恢复率；不承诺危险场景的运行安全。Books 先查 `MULTIMODAL-EMBODIED-VLA` Ch26，与 #175 的感知侧目标分开。
| New #397 [Pass@k Training v1](https://arxiv.org/abs/2508.10751v1) | 08-14 15:34:47 提交；原榜 08-15 BJT。已有 [Tang et al. 2503.19595v1](https://arxiv.org/abs/2503.19595v1) 和 [RSPO 2508.01174v1](https://arxiv.org/abs/2508.01174v1) 把 Pass@k 直接纳入训练，不提名该通用思想。 | 精确差额是 [v1 §4.2.3/Fig.13](https://arxiv.org/html/2508.10751v1#S4)：按题目的采样响应平均熵排序，上半用 Pass@1 侧优势、下半用 Pass@K 侧优势，与固定目标臂比较。校准若通过，核优势估计和采样预算是否可比、是否有随机混合或静态分组反侧，仅报这组效果，不称熵识别推理水平或普遍最优。Books 先查 `TRAIN-GRPO` Ch33。

**继续定点，不入候选。** New #430 [Reinforced Language Models for Sequential Decision Making v1](https://arxiv.org/abs/2508.10839v1)，08-14 17:05:44 UTC 提交，原榜为 08-15 BJT。[Southampton 机构条目](https://eprints.soton.ac.uk/505168/)把同一 arXiv DOI 标成 08-14，但入库为 10-01，没有证明窗前另行公开。非操作性评价信号是把回合累计回报带到逐步训练、再按绝对优势重采样；只查固定 v1 能否分别隔离回合标签与重采样（如不改标签只改采样的匹配控制），没有则只留作者组合结果和报告资格判断，不称定位了信用分配来源，不扩场景或整篇。当前未裁定排除。

**续跑结果。** [独立回执](INDEPENDENT_EVIDENCE_20261123.md)先放行五项与 #430 的窄证据范围，随后独立读回六项在[日报 §4](../../16/README.md#4-证据与知识整合)的固定 v1 证据及 Books 判断，均通过。#430 的 Fig. 3 实际改变选中规模或生成规模，并非同规模等概率对照，只报告组合边界；此回执不代日级。
