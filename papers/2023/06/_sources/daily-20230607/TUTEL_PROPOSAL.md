# Tutel #815：Ch36 单段作者提案

**状态：** 仅拟文，待 owner 协调和独立 PRE；未写入 Books。

**落点：** `TRAIN-DISTRIBUTED-TRAINING` [Ch36 · MoE 多维并行必须共享一份 Token Dispatch Contract](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)。接在「这让并行布局可以围绕真实 MoE dataflow 联合优化」一段后、「固定 permutation 后」一段前。范围按 [06-07 §5](../../07/README.md#5-缺口与下一步)。

负载稳定时，固定派发配置免去逐步选择和调优；当各步的 expert 容量需求变化，值得切换的可以只是执行计划。比较同一步的不同计划前，先固定 router 输出（目标 expert 和路由权重）以及经过 capacity policy 后实际接纳的 token→expert 分配；若改上限使 overflow/drop 集合变化，那是 [admission 的变化](https://arxiv.org/html/2206.03382v2#S4.SS1)，不是等价的派发优化。[Tutel v1 §§3.2–3.4](https://arxiv.org/html/2206.03382v1#S3.SS2) 已在同一常驻参数分片上切换 EP+DP 与 EP+MP，并在线按容量因子分桶试配流水深度和 All-to-All 算法；[v2 §3.1 与表 4](https://arxiv.org/html/2206.03382v2#S3.T4) 保留 DP，并在两端之间加入混合并行度 `r`：增大 `r` 会向更多 model-parallel 子组复制本轮已接纳的输入，换取缩小组内临时 all-gather 的范围，最后把同一分配的部分结果合回原 token。常驻权重不重新分片，不等于没有 token 搬运、参数聚合、临时缓冲和同步，也不保证浮点逐 bit 一致。[v2 §3.3](https://arxiv.org/html/2206.03382v2#S3.SS3) 将试配移到离线，按容量档联合选择 `(r, 流水深度, All-to-All 算法)`，运行时查表；[图 12](https://arxiv.org/html/2206.03382v2#S5.F12) 只说明所测 MoE 层的配置排序随模型形状和容量而变，通信量模型也不是整步时延。离线试跑、拓扑变化后的重校准与回退路径的实测成本都要按完整 step 摊算；遇到未覆盖的容量档、目标拓扑失配或净收益不足时，退回能处理同一批已接纳分配的已验静态计划，不靠额外丢 token 让回退跑通。
