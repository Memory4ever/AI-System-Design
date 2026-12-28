# Lab 03 — Autoregressive Runtime

**缓存能省下多少重算，代价是什么？** 每步重算完整前缀便于排错，短序列也可能负担得起。随着前缀变长，复用 K/V 可以省去重复投影，却要维护位置、有效长度、采样状态与可用显存。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `MODEL-KV-CACHE` / `MODEL-SAMPLING` / `MODEL-LONG-CONTEXT` | Ch19～20、22 | 模型级生成与状态语义 |
| `INFER-REQUEST-LIFECYCLE` / `INFER-PREFILL` / `INFER-DECODE` | Ch42～44 | Runtime state machine |
| `INFER-KV-CACHE` | Ch45 | 计算换持久状态的 owner |

## Prerequisites

从 [Lab 02A](../02-token-to-transformer/README.md) 加载确定性 checkpoint、词表和全序列参考输出。A 可在 CPU 完成，B 与 [Lab 10B](../10-inference-serving-engine/README.md) 共用一次单 GPU 引擎实验。

## A 机制验证

取两个提示 token 和两个生成步，先手画每步的模型输入与有效 KV。刚选出的 token 可能尚未喂回模型，日志要分开记录已处理、已选择和已发出的 token。

1. 同一模型和输入下，逐步比较全重算与 Prefill + KV append。固定历史比 logits，再自由生成比无并列的 greedy 序列、EOS 和停止原因。
2. 固定 logits，逐个启用 temperature、top-k、top-p，验归一化与随机状态重放。模拟回滚再试，核对下一输入与有效 KV。
3. 从开发集取表，固定表长、查询与答案，把目标键值对移到表首、中、尾。逐组核对是否接收、缓存与全重算是否等价，保存同组输入和真值供 [07A 训练后回测](../07-training-lifecycle/README.md#a-机制验证)。初始权重只判计算正确性。
4. 按每层 K/V 形状与元素字节数预测缓存。分别截断一层 KV、换错位置或模型版本，核对拒用与重算结果。

## B 工程验证

1. 锁定真实引擎、模型、精度及版本，定位 Prefill、Decode 和 KV 分配入口。在基线配置下固定并发和缓存初态，做两组配对探针。固定生成步数换短、长提示，比较 Prefill 时间与 TTFT。固定同一提示换短、长步数，比较 Decode 总时间、逐步耗时与 KV 增量。核对实际输入和执行步数，早停样本不能充当指定步数。
2. 自由生成复用 [10B 的配对窗口](../../tasks/plan.md#先冻结可比条件)。固定策略和请求清单，只改变到达率看负载效应。探针无需重复整套压测。每档留 GPU 利用率、显存与阶段 profiler 轨迹，按请求关联首字、逐字间隔和执行批形状。把逻辑 KV、页内空隙、预留池与显存峰值分列，标明彼此的包含关系。
3. 单独收紧 KV 容量，跟踪拒绝、驱逐或重算，恢复容量并核对输出与可用页。若引擎不能关闭缓存，限于解释容量和阶段成本，不能推断缓存加速比。

分报 TTFT、TPOT、峰值显存和失败数。少于两个可见 token 的响应，TPOT 记为不适用。固定步数探针与自由生成分表。

## Acceptance Criteria

按[实验合同](../LAB_CONTRACT.md)分别验收。

- [ ] **A** 增量 logits 在容差内、greedy 输出一致，损坏缓存被拒用。采样与回滚可重放，KV 预算可复算，交接无需等待 GPU 压测。
- [ ] **B** 分别用两组长度探针和共享负载窗口解释阶段成本，复算一次容量受限与恢复过程。只改变长短请求比例无法验收两种长度效应。

**选做**　另测滑窗、量化或压缩，重验位置语义和任务质量。

## Next Lab Handoff

03A 给 Lab 04 逐 token 账本，给 [Lab 05](../05-multimodal-representation-generation/README.md) 生成与提交记录，给 Lab 10 全重算参考、请求回放入口和 KV、采样状态。03B 提供实测阶段时间线与显存预算差额。
