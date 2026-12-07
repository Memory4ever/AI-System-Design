# 07-25 Daily：BrownoutServe 与 CompactFusion 独立写前复核

主会话，非日报作者、非两处拟文作者。仅签[两处现有提案](BOOKS_PRE_20261123.md)的具体内容及位置；尚不签写后、其余候选和日级。

- **BrownoutServe：通过。** 实读 [v1 §IV-C](https://arxiv.org/html/2507.17133v1#S4.SS3) 部分降级、组专家和只有单来源专家时的原路退回，以及[§V](https://arxiv.org/html/2507.17133v1#S5) 的质量对照和 Fig. 12。73.68%→7.14% 与 98.85%→8.57% 是阶段违约率，若保留差值只能作百分点，不能拼成端到端 SLO；原急峰流量质量未同请求联测。核 [Ch56 既有双池、降级与后续 DAG](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)，新段改变的是获授权请求的计算语义，不由队列迁移、透明专家复制或容量扩展获得同义保证。只写提案两段及其出处，不改前后段和 Ch21。有关质量许可、共同回归、回退的表述必须保持为部署要求，不冒称论文已有实现。
- **CompactFusion：通过。** 实读 [v1 §§3.1–3.2](https://arxiv.org/html/2507.17511v1#S3)、[附录 G 基态与暖启](https://arxiv.org/html/2507.17511v1#A7) 和[§4.2–4.3](https://arxiv.org/html/2507.17511v1#S4)。正文 3.1 传与上次重建的差；反馈段以显式保留误差描述，G 的定义以内含重建误差分析。提案未把两种写法叠成运算，也不把稳态假设扩大为运行保证。三卡视频 Table 2 的 lowrank 60.98s/LPIPS .320 对 DistriFusion 60.75s/.220 确为不占优；FLUX 的 4×L20/两路 2-bit 比较是 §4.3 各自对照，非 Table 1 的统一数字或 kernel。核 [Ch24 的现有 STADI 及邻接](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)：去噪网格/并行分工与迭代交换载荷成为相邻决策而不互替。只写提案两段及出处，样本/分区/层/步的对齐与失配回退标为工程条件，不授已验重启恢复能力。

接受后分别对实际落盘与相邻内容做一次非写入者读回，再将日报表格改为整合。
