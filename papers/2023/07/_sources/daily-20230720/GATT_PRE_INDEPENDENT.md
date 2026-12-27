# 2023-07-20：Ghost Attention 写前独立复核

复核者：当前接力对话，非 07-20 报告作者、非 Ch29 写入者。判定：**一段的机制与位置范围 PRE 通过**。此为用户此前提出的段意与限定的复核，不是某个新稿件的逐字批准，不是写后通过或日级 §6。

**实际落点。** `TRAIN-SFT` [Ch29 Context Distillation](../../../../../books/part-04-training-system/29-sft.md#context-distillation把可逆-prompt-行为迁移进权重)：在 1049 行起的 hard 对 soft、学生已访问 prefix 的比较段之后，1054 行起的 sampled-demo 偏置段之前。该位置紧接两个不同目标的对照：前段已有“同一学生实际访问 prefix、不同附加 context、全词表分布目标”；后一段继续的是带特权示范的 soft 分布偏置。GAtt 是多轮硬目标 SFT 的对照分支，不是下一段 demo-KL 的具体实现。当前 Ch29 未有 Ghost Attention 或该 source-family 的新段；复核时完整文件 SHA-256 为 `60c134d989ef40c2610b07e7568824072eaf5a190c94629d3c8d6baa7b66869c`。仅限该插入位，前后两段不改。

**必要证据。** [Llama 2 v1 PDF §3.3，pp.16–17](https://arxiv.org/pdf/2307.09288v1#page=16) 先将持续指令拼到每条 user message，用当时 RLHF 模型采出训练响应；构造 SFT 输入时，只移除首轮之后的重复指令，并非删除中间 user/assistant 历史。之前各轮的 token（明确包括 assistant）直接 loss 置零，仍作为最终响应的条件；以采样响应作最后一轮的 hard SFT 目标，不匹配两份完整词表分布，不改变 attention kernel。`loss=0` 不表示历史对最后一轮的前向或梯度路径没有贡献。

**验收边界。** [v1 App. A.3.5/Table 30，p.53](https://arxiv.org/pdf/2307.09288v1#page=53) 的人工检查是首轮给定公众人物人设或爱好、随后明确回问，表列第 2/4/6/20 轮；人评最多 20 轮且全部对话少于 4048 tokens。正文的 `20+` 及注意力图不扩写为超过该长度的人评；不外推中途切换指令、超出上下文、事实保持或权限/安全。计样本生成、实际历史长度、训练和跨轮行为回归，保留可撤回的显式指令及独立行为/权限检查作为退路。此处无 Books 写入授权；后续实际落盘另见[独立 POST](FOLLOW_ON_INDEPENDENT.md#ch29-gatt-实际写后通过)。
