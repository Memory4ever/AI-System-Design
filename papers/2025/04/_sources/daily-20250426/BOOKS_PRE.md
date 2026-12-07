# 2025-04-26：两个独立书稿拟段

仅为 [首批正式独立回读](INDEPENDENT_STAGE2.md#首八正式证据)已确认的窄差额送 PRE。未写章；不预签写后。共享书稿按两肩核对，其他修改不回滚。

## Sailor，Ch36：同步语义不变的地域布置

Owner `TRAIN-DISTRIBUTED-TRAINING`。目标章 SHA-256 `d8bc0a86ca1bc0426fa46f4d1a87084103054cc36e64e293146bd3637f94be2b`；位于[跨地域异构训练](../../../../../books/part-04-training-system/36-distributed-training.md#跨地域异构训练要同时平衡-work-与-update-meaning)末两段之后、下一标题「Rollout 与 Training GPU 角色切换」之前。旧正文引出改变 local work 和更新权重；这里是保持同一同步更新、仅重划通信域和计算位置的对照，不将地理位置当语义。

> 如果 global batch 与同步更新语义本来就合适，也可以不改各区域的更新权重，先改通信发生在哪里。[一个异构布置分支](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS1)把同一 pipeline stage 的数据并行组限制在同一区域，把跨地域流量主要留给 stage 边界的激活与梯度；节点内再选张量并行布局。这样传播的是同一次更新所需的数据，而不是若干次互相陈旧的局部更新，但 pipeline 仍会被最慢的阶段和跨域传输拖住。规划时先验证每卡峰值和通信域，再以实际瓶颈复算稳态 step；卡更便宜或更多，不代表同步更快。切换布局另需重建通信组、重切分并从一致的 checkpoint 恢复，不能用稳态估计隐去停顿。跨域链路或重配代价不合时，先保同区同步，而不是把规划器默认的拓扑限制当成模型必须满足的条件。<!-- source-family:SF-2025-ARXIV-2504-17096 -->

## Sparse Frontier，Ch22：固定预算下的尺度与留边

Owner `MODEL-LONG-CONTEXT`。目标章 SHA-256 `7694419cc5be01c832b49f78f21916094f8f287c36d82454d48987234fb4e38d`；[访问图与稀疏选择](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)中已有跨文档任务反侧，将一段放在 `SF-2026-ARXIV-2609-29245` 的独立尾标之后、「若确实选择块内独立、查询再作全局读取」之前。现有任务与访问图的关系不变。

> 验证访问图后，模型规模和可保留的注意力边也不是两个独立旋钮。在同一推理阶段比较总 FLOPs，要计入不随留边比例下降的投影、MLP 等计算，也要计入选边和实际注意力计算。较大模型即使能用更少的边达到任务质量门槛，也可能因这笔计算底价超出紧预算；如果省下的注意力计算足以抵消较大模型新增的计算与选边开销，较大模型配更稀访问图才可能在同算量下胜过较小的稠密模型。[有限等算量对照](https://arxiv.org/html/2504.17768v1#S4.SS1)中，输入长度和推理阶段会改变这两种选择的可比范围；[不同任务的反侧](https://arxiv.org/html/2504.17768v1#S4.SS3.SSS2)仍要另验，不能用平均分的交叉批准删掉跨文档关系边。少读不等于少驻留，等 FLOPs 不等于等时延或费用；实际选型还要对齐阶段、批形状、真实负载和任务质量门槛，失配时保留较密读取或原模型。<!-- source-family:SF-2025-ARXIV-2504-17768 -->

## UCCL：Ch36 的传输控制由谁拥有

唯一 owner `TRAIN-DISTRIBUTED-TRAINING`。只申请在 [Ch36 L435](../../../../../books/part-04-training-system/36-distributed-training.md#L435) 交换机反馈段之后、L437 MPI/NCCL/UCX/UCC/NIXL 章节边界前写一段。现稿 SHA-256 `81f0ee2957ed77e93065c88ee07dcfaf70a95d42d3a27ef1a08b53090bf8cc97`，含已独立验收的远端 Sailor 段。L429–435 的 switch/NIC 卸载分工和 L592–594 的 CPU proxy 与故障重连均保持。本段只解释稳态传输控制权和硬件 payload 路径可分离，不改变集体算子或完成协议。

> 若交换机不能改，NIC 也不暴露足够的可编程逻辑，仍可把传输决策交给主机，而不把 GPU 数据绕经主存。[一种在现有 RDMA NIC 上的拆分](https://arxiv.org/html/2504.17307v1#S3.SS1)用 NIC 直接 DMA 搬 payload，控制信息交给 CPU 做拥塞和选路；在 UC 或 UD 路径，重传等可靠性由软件负责，RC 仍可保留 NIC 的可靠性逻辑。这改变谁做传输决策，不改 collective 的参与者、结果和完成条件。逐包决策会消耗 CPU；UC/RC 可按同路径的数据块合并控制，换掉一部分控制精度，不能把同样的 NIC 分段能力套到 UD。选择时同时比较 CPU、队列、反馈延迟及同负载 collective 完成时间；原型在特定 EFA 大消息 All-to-All 上获益，不代表同环境的大 AllReduce 也改善，更不等于完整训练加速。CPU 预算、NIC 暴露信号或负载不合时，保留硬件传输路径。<!-- source-family:SF-2025-ARXIV-2504-17307 -->
