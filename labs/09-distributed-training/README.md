# Lab 09 — Distributed Training

**多卡切分后，怎样证明训练仍在做同一次更新？** 单卡无需通信和分片恢复。模型状态或计算量增长后，复制、切层、流水和状态分片分别引入同步、空槽和恢复开销。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `TRAIN-DISTRIBUTED-TRAINING` | Ch36 | Process group 与 collective contract |
| `TRAIN-TENSOR-PARALLEL` / `TRAIN-PIPELINE-PARALLEL` | Ch37～38 | Operator/stage partition |
| `TRAIN-ZERO` | Ch39 | Model-state partition |
| `TRAIN-MEGATRON` / `TRAIN-DEEPSPEED` | Ch40～41 | 多维组合与 Runtime lifecycle cases |
| `TRAIN-CHECKPOINT` | Ch35 | Distributed recovery handoff |

## Prerequisites

从 [Lab 07A](../07-training-lifecycle/README.md) 取得可重放的单进程训练和状态清单。A 需要单机两进程，可用 CPU。B 需要同机至少两张 GPU。

## A 机制验证

单设备拼成完整 batch 作参考。令两个 rank 分别有 1 和 3 个有效标签，先手算梯度分母。全局更新由训练器定义，同一进程组按相同顺序通信。

1. 两进程跑 DP，固定同一全局 batch。用不等长样本比较本地均值再平均与全局有效 token 平均，核对梯度和一步权重。空 rank 仍参与同步，全局无有效标签时共同跳步，优化器和学习率时钟保持不动。
2. 先记录小、大消息的 collective 顺序和每 rank 字节，再将同一线性层分别按列、行切为 TP。依据下游布局选择通信，对齐前向、反向和重建后的更新。
3. 用同一模型画 GPipe 与 1F1B 的微批时序，算空槽和激活存活量。列 ZeRO 1/2/3 各自分片的状态、通信和峰值。标清推演数据。

## B 工程验证

1. 固定模型、数据顺序、全局 batch、精度和优化器，在同一拓扑配对运行单卡与多卡 DDP。锁定版本，追踪梯度同步与保存入口，核验更新再计时。
2. 在另一档消息量或序列长度下重复单卡与多卡对照，每档内保持有效工作相同。保留逐 rank 时间线、GPU 利用率和 profiler，区分通信总时长与阻塞关键路径的部分。
3. 先设置超时，分别延迟一个 rank 和中断一个 worker，核对等待与退出行为。用完整快照重启，比较下次样本、梯度和终点参数。移除快照副本中的必需分片（如某 rank 的随机状态），验证拒载。

记录有效监督位/秒、显存峰值、通信字节、等待和恢复时间。单卡与 N 卡处理同一工作量的耗时分别为 T₁、Tₙ，扩展效率为 `T₁ / (N × Tₙ)`。

## Acceptance Criteria

按[实验合同](../LAB_CONTRACT.md)分别验收。

- [ ] **A** DP、TP 与单设备对齐，能复算错误分母、流水空槽和状态分片代价。
- [ ] **B** 两档实际单卡与多卡对照可复算，故障可定位，缺片被拒，恢复后轨迹通过容差检查。CPU 模拟不能支持 GPU 扩展结论。

**选做**　增加真实模型并行或状态分片，与面试 I05 复用。组合 DP×TP 或跨节点时，另记设备拓扑、进程组与恢复清单。

## T20 专项验证

09B 固定拓扑是为了隔离扩展代价。[T20](../../tasks/CHECKLIST.md#t20-distributed-ai-l6-track) 另验以下两项，直接补在原报告中。缺证只标记对应专项，不改变 09A/B 结论。

1. **拓扑对照。** 复用小、大两档消息，固定 collective、进程数、数据类型和重复方式，在两种实际互联路径上配对运行。记录 rank 到设备的映射、实际链路和逐卡轨迹，核对结果、字节、最慢 rank 与等待差额。仅交换 rank 编号无法证明路径改变。若只有一种路径且无可比实测记录，标记受阻。
2. **训练到服务。** 从同一更新点导出小模型，选一层把训练布局转成另一种推理布局，例如完整矩阵转为两路列切分。核对分片轴、范围、形状、版本和字节数，在干净进程按目标布局加载并执行，固定输入对齐原模型的逐位置 logits。故意缺片验证拒载，恢复后重验。记录转换开销和容差，CPU 对齐只证明数值与布局正确。

## Next Lab Handoff

09A 向 Lab 12 交付进程组、资源和状态布局。09B 的拓扑、训练轨迹与重启记录可供 I05、I06 复用，面试专项另验。向 Lab 10 传递时间线测量方法。
