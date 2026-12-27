# 2023-02-11 Daily：两个重要修订的非作者证据核查

复核者：总协调（非 02-11 日报作者）。仅核原榜 #354、#356 的候选与证据判断；两项通过，不替整日复核。

1. [原榜](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new)实际标 Fri 10 Feb，两家族都在 Replace 段 [#354](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new#item354) 和 [#356](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new#item356)。榜链接无版本后缀，须按各自 [COMPS 版史](https://arxiv.org/abs/2210.01963)及 [DDRP 版史](https://arxiv.org/abs/2210.04246)读取当窗 v4 和 v2，不重做 2022 家族首发。
2. **COMPS**：重新读取 [v3 主实验](https://arxiv.org/html/2210.01963v3#S4) 和 [v4 §4.3/App. C](https://arxiv.org/html/2210.01963v4#A3)，v3 已有干扰位置效果，新增的是替换造词、固定其它条件的改述、mini COMPS 上 GPT-3 结果。Table 5 报 80.0% 的偏好方向一致，不是 80% 正确率，两组干扰 73.9%/73.0%；Table 6 改述的总体一致为 90.0%，但没有消除位置反例。原文明确大型 GPT-3 在该中插干扰子集低于 chance；不能量化模型规模的独立因果，也不说明日常问答行为。报告的限定处置与原件相符，无新 Books 写入证据。
3. **Decoupled Directional Relative Position**：并读 [v1 §3.2](https://arxiv.org/html/2210.04246v1#S3.SS2)、[v2 §3.1](https://arxiv.org/html/2210.04246v2#S3.SS1)及两版 §5.4。Eq. (10) 的方向向量与位置向量逐元素乘积在 v1 再乘矩阵，v2 删除矩阵，base 额外参数说明 0.0084M→0.0043M；两版所列 GLUE DDRP 行逐项重读相等。改版约束公式和口径，但不能由表不变反推训练重跑、真实实现行为或时延。与 Ch13/已写位置机制对照未找到需要更正这一确版公式的现有段，不新建 Books 段。
