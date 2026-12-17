# 2023-12-30 首批四项独立证据复核

复核方：主对话，非此日报作者。只核以下四项的必要机制、对照与直接反侧；不签完整日报、不授 Books 写入、不重新判已核日期。

| 材料与位置 | 复核结果与取舍 |
| --- | --- |
| [BOSS v1 §§3.1–3.3、§4、§5、附录 C.3 T3](https://arxiv.org/html/2312.16414v1#S3) | 通过：代价是固定候选时间网格上，从参考均匀 Euler 轨迹估计的局部跳步误差；动态规划最优只对这套加性估计和固定 NFE 成立。BOSS 再微调速度场，须与只换步长的对照分开。附录 T3 在 A5000/NFE 10 对 256² 数据的约 112–116 秒是选择步骤的准备成本而非单次生成；准备中轨迹前向与局部误差计算支出大于 DP 本身。保 NFE/FID 的条件结论，不读成包括准备、再训练、部署在内的墙钟收益。[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)正文已有速度场和数值执行分责，建议仅报告。 |
| [SuperServe v1 §§3–5、附录 A–B](https://arxiv.org/html/2312.16733v1#S3) | 通过并补实证位置：`LayerSelect`/`WeightSlice` 共享权重，但 naive LayerSelect 不校准归一化会退步，须单独物化各子网统计。SlackFit 以最早到期请求选可行延迟桶，再取较大 batch，在线贪心近似而非全局 ILP。6×RTX 2080Ti、30 ms、MAF 4,000 QPS 是**附录 B**设置（报告原指 F，须改引用）；不足最小服务时间无法服务，不能排除拒绝分母。[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)已有可消费预算及过载降级/拒绝，只作为图像分类中的局部可选质量档，不移植到生成式 token 级执行。 |
| [Spike No More v1 §§3–5、Figs. 2–7、T1/2](https://arxiv.org/html/2312.16903v1#S3) | 通过：前向残差尺度受深度相关初始化控制；固定这项后，浅层小的归一化输入尺度仍会放大反向。Embed Detach 前向值不变，只收缩 embedding 自身梯度；Embed LN 或乘 `sqrt(d)` 改变前向输入，而非同一类修复。24 层 Pre-LN/C4/350M、1.7B；低 LR `1e-4` 时 350M Vanilla 的 WikiText/LAMBADA 可优于 Scaled Embed，高 LR `1e-3` 时 1.7B Vanilla 未完成。不是消除所有 spike 的通式。[Ch28](../../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)已区分监控与收敛，OLMo 2 控制的是 residual 写回与 Q/K；这里的「只抑制 embedding 反传还是改变浅层 LN 输入」是未见的诊断差额，建议先做逐字 Books PRE，再在该小节内最小整合，不在此回执声称已写。 |
| [MoE Inference with Offloading v1 §§3.1–3.4、§4/T1–2](https://arxiv.org/html/2312.17238v1#S3) | 通过：预取的 1–2 个候选进临时缓冲，未消费时不抢当前缓存；被 router 选中才替换下一层条目，不把预取等同改模型路由。batch 1、OpenAssistant、Mixtral-8x7B-Instruct；在 RTX 3060 12GB、4-bit 共享 attention/2-bit experts 条件下，完整 2.278 和无预取 2.051 tok/s 可比；T4 两档并非同一环境，A100 人为启用 offload。T1 同 4/2-bit 的 MMLU 低于 FP16（65.58% 对 70.51%）；速度与质量需并看。[Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#moe-expert-staging-可以消费时序与跨层激活相关性)正文已区分 residency hint 和 router 权、跨 token/层相关及浪费与尾延迟，建议已有覆盖。 |

未运行作者代码或复现实验；§6 尚需其他材料范围和实际 Books 写后检查（如采用 Spike No More）。
