# Part IV Training System：从数据到可交付能力

## Part Question

数据、训练目标、优化状态与分布式执行怎样共同决定一个可交付模型？为什么算法上等价的目标，在不同数据、精度、并行和版本条件下会产生不同能力？

## 进入条件

Part II、III 已定义模型和多模态能力的语义。本 Part 接管能力生产：训练数据、objective、parameter update、checkpoint 和 distributed state；它不把训练 loss 直接解释为线上质量。

## 演进主线

训练方案要同时回答三件事；它们不是相继启动的三个阶段：

- **学什么？** 治理过的数据提供监督。预训练学预测，SFT 学示范；有偏好对或可评的轨迹时，再按可用信号选择 DPO、PPO 或 GRPO。
- **怎样表示更新？** 同一个目标可以更新全部参数，也可以用 LoRA 表示增量。改 rank 不会补出数据里没有的偏好信号。
- **怎样执行、恢复和交付？** 并行布局与 checkpoint 从第一次更新就可能参与。能恢复训练，不等于导出的模型就能服务：交给推理系统的是按目标布局保存、实际验证过的部署资产。

以订单问答为例：有可信的处理示范时，用 [SFT](29-sft.md) 学怎样作答；若每个业务都保存完整权重太贵，这个目标可以不变，改用 [LoRA](30-lora.md) 保存增量。反过来，如果示范没有说明两种合规回答哪个更好，加大 adapter 也补不上这个缺口，需要的是比较或反馈信号。

把两条订单示范分别放到两张卡上。假设短回答只有一个[受监督位置](29-sft.md#一个-loss-mask-小例子)，长回答有九个。若目标是让每个位置等权，短回答只占十分之一；两卡各算局部均值再等权平均，它却占了一半。机器没有算错，改变的是长短回答在更新中的分量。若本来就想让两张订单等权，后一种结果才符合目标。把[第 4 章的邮件](../part-01-worldview/04-why-models-learn.md#batch-与数据并行)换成回答里的词元，仍可以带着同一个问题去查[两卡归约](36-distributed-training.md#一个两-rank-梯度小例子)：各卡传的是什么，分母在哪里确定？若更新中途失败，恢复后会不会把同一条订单再算一次？

若一份完整训练状态放不下，再分清是哪部分占满了卡：单层的大矩阵可以在层内切分（TP），许多层叠加可以分给不同流水段（PP），不同副本重复保存的状态可以分片（ZeRO）。这些做法能够组合，但要分别支付通信、流水线空泡或恢复成本；Megatron 和 DeepSpeed 是组织这些机制的 Runtime，不是并列的第四、第五种切分维度。

## 章节分工

- [Ch27～30](27-data.md) 建立数据、Pretraining、SFT 与 LoRA 的能力生产入口。
- [Ch31～34](31-rlhf.md) 从偏好数据进入 RLHF，并比较 PPO、GRPO trajectory lifecycle 与 DPO 的不同约束。
- [Ch35](35-checkpoint.md) 定义可恢复、可转换、可验证的训练状态。
- [Ch36～39](36-distributed-training.md) 依次拥有 collective contract、Tensor Parallel、Pipeline Parallel 与 ZeRO。
- [Ch40～41](40-megatron.md) 用 Megatron 与 DeepSpeed 展示多维并行和 state lifecycle 怎样进入 Runtime。

## 退出契约

读完后，应能把一个训练结果还原为 data、objective、optimizer、precision、parallel layout 与 checkpoint identity 的联合产物。Part V 只接收通过验证的模型资产，再讨论如何交付，不通过更快推理修复训练错误。
