# 2023-04-04 非作者定点复核：Books 与日报待办

复核者：04-11～04-20 切片作者（非本日报作者）。只复核下列明确范围；不替代本日全量非作者复核，不授权写 Books，不签日报 §6。

## Books

| 对象 | 独立结论 | 证据与边界 |
|---|---|---|
| DIME-FM，Ch23 `MULTIMODAL-REPRESENTATION` | 实际磁盘 POST 通过 | [相邻书稿](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)中只有一个 `SF-2023-ARXIV-2303-18232`：在成对对比损失之后、同模态正例分支之前，与 PRE 段落一致，没有覆盖旧路径。对照 [v1 §3、§4.2](https://arxiv.org/html/2303.18232v1#S4.SS2)：预先对齐的教师提供行/列分布，学生只蒸馏图像侧、沿用教师文字编码器；4.4 GFLOPs 匹配只限图像推理，额外图像内距离项在部分评价有反向变化。作者可以据此关闭该段待复核并在 §3/§4 链接本回执。 |
| 类增量更新，Ch28 `TRAIN-PRETRAINING` | PRE 有条件通过 | [GrowCLIP 相邻段](../../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)解释分批更新中架构搜索，本提案计量累计单样本反传与末态质量，宜保留为相邻独立段。[v1 §2、表 1](https://arxiv.org/html/2303.18171v1#S3.T1)：WA 133.23M 对离线 115.31M，REMIND 58.78M、末态 Top-5 79.43% 对离线 89.08%。表含转引、课表不完全同且有方法扩大模型；“驻留”改成“样本／特征驻留与存储预算”，不冒称设备峰值；同容量表述只指实测匹配项，累计反传仍不是 FLOPs 或时长。未写、未做 POST。 |
| 扩散 adapter 位置，Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` | PRE 有条件通过，须拆分两个人口的证据 | [拟插入处](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)保留现有条件分类，新增读点、写点、形状分责。[v1 §5.1–5.4](https://arxiv.org/html/2303.18181v1#S5)可比较各任务固定 adapter 参数预算下的文本或 cross-attention 输出读点；“读点解释的差异更大”的 ANOVA §5.2 只跑 DreamBooth，Flowers 的趋势另见 Fig. 7。将这两句分开；等 adapter 参数不等训练或采样等费。未写、未做 POST。 |
| ∞-Diff，Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` | PRE 窄范围通过 | [拟插入处](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)是连续更新状态与 FlexiDiT 固定网格粗细切换之间；不混淆两种轴。[v1 §3.2、§4、§5、表 3](https://arxiv.org/html/2303.18242v1#S3.SS2)确认数据和噪声平滑、随机坐标子集训练和有限网格查询；表中 FFHQ128 从全点到 1/8 点的 FID_CLIP 3.15→6.48，报告加速 1→1.6 倍，仅限该协议。“再对照全点基线、稀疏更新和完整求解费用”是工程验收建议，不冒充已有等训练预算全网格对照或任意分辨率保真。未写、未做 POST。 |

## §5 待办定点准入

- **ChatGLM `5de0055`：训练修正可准入，不写书。** 我独立完整解压 [04-03 11Z GH Archive 原文件](https://data.gharchive.org/2023-04-03-11.json.gz)，原事件 `28162295057` 显示公开 `THUDM/ChatGLM-6B` `refs/heads/main`，`2023-04-03T11:36:21Z`（北京 19:36:21），提交数组包含 `5de005540878b057be34601084a5803dcec08d01`。实际 [patch](https://github.com/zai-org/ChatGLM-6B/commit/5de005540878b057be34601084a5803dcec08d01.patch) 仅在训练预处理设定 flag 后将 padding label 改成 `-100`；[同期模型快照](https://huggingface.co/THUDM/chatglm-6b/blob/f82b180d8df205f2f5adfe7e991f72cbeefd718f/modeling_chatglm.py#L1181)先移位再 `CrossEntropyLoss(ignore_index=-100)`。不要把输入 padding、评测和训练指标混进来，不把同期模型快照当作每次部署的锁定版本。Ch29 已区分监督位置与反向路径，无新稳定书稿差额。
- **SAG v5：重要修订可准入。** 核对 [v4](https://arxiv.org/html/2210.00939v4) 与 [v5 §6.3/Table 4](https://arxiv.org/html/2210.00939v5#S6.SS3)，新证据仅为同一 DiT-XL/2 固定 CFG 时增加 SAG，报告 FID 2.27→2.16；不是新发明遮罩、梯度正交证明或等延迟，额外去噪求值单独计。
- **TAP-Vid v2：重要修订可准入。** 核对 [v1](https://arxiv.org/html/2211.03726v1) 和 [v2 §7](https://arxiv.org/html/2211.03726v2#S7)：同一 PIPs 的 DAVIS 1080p 测试相对 256×256 为 AJ 48.6 对 42.0，作者明示不应用于跨方法公平排名。原来的 PIPs 对 TAP-Net 排序不是新证据；也没有运行成本证据。
- [补充题摘](DISCOVERY.md#补充题摘校准队列)其余提案、未核替换的精确版本差和机构终态没有在本次定点复核中关闭。作者仍应逐条处理或记录终止条件；三个 PRE 仍须协调写入权限，任何实际书稿修改须另做独立 POST。不得用本回执代替 §6。
