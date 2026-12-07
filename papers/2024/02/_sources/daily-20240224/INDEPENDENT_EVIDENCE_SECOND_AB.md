# 2024-02-24 Daily：第二批 New / Cross 证据独立复核

复核者：本对话主协调者，非报告作者。沿用当窗原榜、Cross 归窗及代表排除准入的 [A](INDEPENDENT_ADMISSION_SECOND_A.md) / [B](INDEPENDENT_ADMISSION_SECOND_B.md) 回执。逐项对照报告 §3/4 与精确 v1 的方法、主对照和适用边界；不重开首批五项或签本日其他材料。

| 原件 | 报告证据与 Books 结论 |
| --- | --- |
| N62 [Linear Transformers](https://arxiv.org/html/2402.14180v1#S4) | Theorem 4.1 固定线性 Attention 假设，隐式读出关于 query 线性并不要求关于上下文线性；对角参数才允许 §5 的机制拆解。App. C 的四层数字同表匹配，零噪声的简单比较也保留。不进入一般 softmax 机制。 |
| N86 [COPR](https://arxiv.org/html/2402.14228v1#S3) | §3 需实有有限候选和回放参考，Table 2 同一设置的 AA .774/.758 并未改善 BWT −.029/−.024；Table 4 另测 replay 和三个 seed。只留有限的人口与反侧，不把时点重权或局部保持改写为全生成分布性质。 |
| N187 [VLM Conformal](https://arxiv.org/html/2402.14418v1#S5) | 主文结果平均两种独立构造；附录 LAC 的单项低于 .90，与均值不冲突，UAcc 不是覆盖概率。Ch66 已有独立校准、集合大小和漂移窗的分责，本测试只作具体案例。 |
| N232 [ClusterClip](https://arxiv.org/html/2402.14526v1#S5) | Open-Orca 的 5B 是每臂训练 token；OpenBookQA 与 GSM8K 的对照逆向。上限 5 不能从另一个语料的灵敏度实验泛化。Ch27 已拆簇曝光、样本复用及训练前成本，固定 cap 与该组实验留日报。 |
| N371 [RelayAttention](https://arxiv.org/html/2402.14808v1#S3.SS3) | §3.3/4.1/Table 4/§5 支持将同批 query 合并，以各自 LSE 与私有读结果汇合。0.66/1.23/1.69 为同档离线 req/s，不将对 vLLM 的总差归于合读。独立 Books 结论为已有覆盖：[Ch47](../../../../../books/part-05-inference-system/47-pagedattention.md#同一请求内部也可能需要不同分配粒度)明确区分物理驻留与批内加载，并分开各 query 的 partial、LSE 和回退；Ch45 同批物化对照不是该段的替代依据。撤回 Ch45 PRE 提案，不写共享 Books。 |
| N6 [AgentScope](https://arxiv.org/html/2402.14034v1#S6) | §6 Fig. 5/Example 7 的分支会取真实值并等待，不把占位符当已交付。§4 恢复为各自机制，§7.3 示例不证明端到端 SLO。Ch82 已分实际返回和消费；不合计窗外的 PyPI 工件。 |
| N341 [REINFORCE](https://arxiv.org/html/2402.14740v1#S5) | 同题其他回答构成 LOO baseline，比较没有省掉 rollout。Table 1 的 TL;DR k=4 对照与 HH k=2/4 的逆向并存，reward-selected checkpoint 及代理胜率非人评。Ch33 已有估计对象与 rollout 成本分责。 |
| N362 [Snap Video](https://arxiv.org/html/2402.14797v1#S4.SS3) | Table 2 的 64×36 费用对应不同参数量并伴 FID/FVD 逆向；Table 3 噪声控制是另一问。只取普通视频聚合对照，不外推两阶段成本或生产质量。 |
| N364 [MoE Expert Sparsity](https://arxiv.org/html/2402.14800v1#S3) | 固定 top-2 下裁掉 resident experts 与逐 token skip 是两轴，Table 5 的四路 LM-eval/速度不等一律同卡同请求实测，§4.1 装载另计。Ch49 已分产物、执行和质量，保报告。 |
| C392 [SICRN](https://arxiv.org/html/2402.14225v1) | Tables 1–2 的 MAC/s 和 look-ahead 降幅伴质量反退；§3 中仍含 LSTM。仅局部增强工作点，不以窗前视证明真实延迟。 |
| C411 [PeriodGrad](https://arxiv.org/html/2402.14692v1) | §§4.2–4.3 的同歌声设置分开基频、清浊与 MOS，客观低误差和主观高分不是一个保证；只核聚合文本和图题，不采用身份、模仿、操作或音频工件。仅报告。 |
| C416 [BaM](https://arxiv.org/html/2402.14758v1#S3) | 无限批高斯的固定正则收敛与有限批近似实验是两层；§5.3 的 3000 梯度次数是预算口径，不等墙钟或后验真值。只留固定生成器的变分近似案例。 |

以上 12 项只签确版证据和 Books 判断；RelayAttention 的既有覆盖须在日报实际同步后核实。其余修订及后续准入不在本回执范围。
