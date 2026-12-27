# 2023-06-28 首批独立准入

本轮主协调非日报作者。复算两份已落盘官方回放：00:36:11Z 的 360 项为 06-26 期；01:18:57Z 的 958 项为本窗公告，#150/#180/#430/#514 确认。原件哈希、明确题摘和精确版本与[发现记录](DISCOVERY.md#arxiv-公告边界)对齐。不把 v1 提交时刻或 DataCite 登记时刻当首发秒。

- **Kosmos-2 #514 准入。** [v1](https://arxiv.org/abs/2306.14824v1)的 grounding 输出不是泛视觉描述：带引用的局部片段绑定离散位置 token、GrIT 监督及可解析关系。只在标注/解码/预测边界内核贡献，不能当已经解决 3D、因果或物理控制。[Microsoft 论文卡](https://www.microsoft.com/en-us/research/publication/kosmos-2-grounding-multimodal-large-language-models-to-the-world/) 只给月份；如源码时间有更早公开信号再核那个确版。
- **SugarCrepe #430 准入。** [v1](https://arxiv.org/abs/2306.14610v1)揭示无图对照仅凭文本选择也能通过旧协议，适用在评价控制；后续应核正负流畅度筛选和图像证据对照，不把改善当宣告无偏。不涉及系统攻击或绕过。
- **H2O #180 需拆分后定准入。** [GH Archive 06-21 09 UTC](https://data.gharchive.org/2023-06-21-9.json.gz) 实解析出 `FMInference/H2O` main public PushEvent 09:44:52Z、head `1182ffdc0224b5d9a872f9af2ce9606c521b4b00`（北京 06-21），而非单用 commit 时间。实际[同快照 README](https://github.com/FMInference/H2O/blob/1182ffdc0224b5d9a872f9af2ce9606c521b4b00/README.md)已描述近期与历史高贡献保留、理论定位以及主要吞吐例；同 revision 有实现和 benchmark 日志。不得将其核心机制或这些粗数字宣布 06-27 首发。请和 v1 的具体理论条件/质量对照比较，只收新可复查的材料；不改此前报告，也不迁已有候选日。
- **排除样本。** [Sous Chefs #150](https://arxiv.org/abs/2306.13986v1)实读题摘，确有食谱拆步的人评设计，但没有独立于任务的系统机制或足以改变一般评价合同的对照。[Google 06-27 博客](https://research.google/blog/unifying-image-caption-and-image-classification-datasets-with-prefix-conditioning/)实读 prefix、测试时差别和分布移位；[早版 v2](https://arxiv.org/pdf/2206.01125v2)已含相同编码选择与 Tables 4–5 反侧，不把作者讲解重新收为机制或新验证。

只通过上述准入和所列排除边界，不代书稿、后续证据或整日复核。
