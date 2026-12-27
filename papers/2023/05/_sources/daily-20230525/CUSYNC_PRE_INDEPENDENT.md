# cuSync：独立写前核对

复核者：主协调，非日报和拟写段作者。实读 [2305.13450v1 §§IV.B–D、V、VI / Figs.3、5c](https://arxiv.org/pdf/2305.13450v1#page=5)及 [Ch49 相邻约束](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)。已有 tile-graph 段落处理资源条件与事件释放，RMSNorm 段落处理分块部分和，block cluster 段落处理同计划相位；没有单独例示 CUDA streams 上分开的 kernels 可能因消费者占满可用 SM 而挡住生产者。

准予窄整合：保留分别保证**生产者能取得执行资格**与**数据依赖已满足**；Fig.3 例为消费 stream 的 wait-kernel 确认生产者已经启动，另用 tile 或分组信号检查数据就绪。前者并不等全部 producer blocks 已完成或一般 CUDA 前进保证。§V 免 wait-kernel 需满足该实现的同一 wave 资源约束，不能只凭 stream submit 顺序宣布无死锁。对固定 V100 32GB/CUDA 11.2，Fig.5c 的 1.05～1.19× 是作者对 StreamSync 的 kernel 运行时间口径，不含主机传输；不必把数字写入 Books，也不将「145B」写成单卡模型可承载。保留等待、自旋、占用和标记更新的代价，以及显式顺序或成熟融合的回退。只改既有段落之间的一处，不动其他段。

结论：写前通过。与 Ch49 其他日报作者协调后再写，实际段另做非作者 POST。
