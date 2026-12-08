# W14 NCCL 2.21.5：Ch36 写前逐字提案

唯一 owner 为 `TRAIN-DISTRIBUTED-TRAINING` [Ch36「当网络开始执行 Reduction：SHARP 与 CollNet」](../../../../../books/part-04-training-system/36-distributed-training.md#当网络开始执行-reductionsharp-与-collnet)。实际前段以“NCCL 的 CollNet 是”开头，已解释 Chain/Direct、插件与 IB/NVLink；后一段以“同一层次还要分开 operation 与 algorithm”开头，保 group、算子及结果归属。提案只放在二者之间，不改已有段落或 GIN/其他内存注册内容。

证据：厂商 [2.21.5 Notes](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-21-5.html)的单 GPU/节点说明；确版 [init.cc](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/init.cc#L1188-L1206)以每节点 rank 数决定注册资格；[enqueue 默认普通缓冲](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L588-L599)及[选择注册类型](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L714)确认内外开关、发送再接收、持久 plan 的 graph 条件及两侧成功。默认/失败情况下不取得注册类型，不推更换算法。未执行历史 CUDA 制品；04-03 是 PyPI 观察，不是机制的首发证明。

## 拟正文

选中了 CollNet，还要单独确认本次 collective 的发送和接收缓冲是否都能注册。[NCCL 2.21.5 的受限分支](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L714)只在 CollNetDirect 或 CollNetChain、通信组满足注册资格且归约未落入排除的包装时尝试；在该版本的这条注册支路，任一节点有多个 rank 就不尝试注册。启用时可先尝试本地注册，发送侧未取得就不试接收；若有一侧未取得，只在启用 graph 注册的持久计划中再尝试。两侧都成功才用注册缓冲，否则保留普通缓冲路径，不换通信组或改变操作的结果归属。验收时分别记录实际算法与双侧注册结果，并计注册、复用和回退成本；不能由支持 SHARP 推用户缓冲一定可直达、无拷贝或端到端更快。<!-- source-family:SF-2024-NCCL-2-21-5-COLLNET-BUFFER -->

## 拟末注

- `SF-2024-NCCL-2-21-5-COLLNET-BUFFER`：[2024-W14 分发与确版证据](../../papers/2024/weekly/2024-W14/README.md#4-证据与知识整合)；[初始化资格](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/init.cc#L1188-L1206)、[双侧注册与普通缓冲反侧](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L714)。只取算法选择与用户缓冲注册分责，不推任意拓扑、NVLS、无拷贝或净性能。

本节 PRE 经主线通过，仅授权上述段后及末注两处；独立 POST 见后续复核。

## 作者实写与回读

实际位置：Ch36 417 行，夹在 415 行的 CollNetChain/Direct 与 419 行的 operation/algorithm 分离之间；Review notes 2544 行。回读确认单 rank 门有确版分支限定，两侧注册失败保普通缓冲而不换 group，相邻两段保留原文；末注链接回周报确版证据。只做静态证据对读，未运行历史 NCCL。交非写入者 POST。
