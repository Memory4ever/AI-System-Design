# 2023-12-05 已定位修订的作者准入提议

本窗为 2023-12-04 BJT。[同期右缘原榜](https://web.archive.org/web/20231204154741id_/https://arxiv.org/list/cs/new) Replace 的编号约束公告日；各 `abs` 版史中的提交时钟仅匹配父子版，并不作首次公开。下列六组精确 HTML 均实取 HTTP 200，读取正文、标题、图表和修订说明的有关差分，除注明外未逐图像检查。是待独立校准的提议，不是非作者复核或最终候选表。

| 原榜、精确版本 | 具体差分与限度 |
| --- | --- |
| #473 RAFT [v3](https://arxiv.org/html/2304.06767v3) → [v4 T4](https://arxiv.org/html/2304.06767v4#S4.T4)、[附录 A.3](https://arxiv.org/html/2304.06767v4#A1.SS3) | v4 增加 HH-RLHF 同组的 GPT-4 与人工偏好读数、奖励不完美分析；v3 的 T4 是 K 消融而不是偏好评审。v4 的 100 条留出提示，RAFT-K32 对 PPO `β=.05`，两种评审分别是 `69/28/3` 与 `44/32/24`（胜/负/平），不能平均成一个胜率或当作两者判定一致；顺序反跑、七人随机分配与平局规则需区分，算法训练成本另计。**拟重要修订**：采不同读取方式会改偏好结论的强度，非安全性保证，不重计原 RAFT 方法。 |
| #537 QuantEase [v1](https://arxiv.org/html/2309.01885v1) → [v2 §3.4 / Fig. 2](https://arxiv.org/html/2309.01885v2#S3.SS4) | LAMBADA/OPT/BLOOM 已在旧版；新版补 BLOOM-1b1 同校准输入的逐层重构误差与 GPTQ 比较，3/4 bit 地带不同，作者报相对 GPTQ 中位改善 12%、部分层约 30%。这是校准代理，不等下游精度或低位 kernel。**拟重要修订**：最窄新增为同预算下误差的层间异质性及基线对照，不重计旧 LAMBADA。 |
| #540 Beta Diffusion [v2](https://arxiv.org/html/2309.07867v2) → [v3](https://arxiv.org/html/2309.07867v3) | 两份 HTML 均为精确版本（各版本页头不同）；提取的标题、正文段、图表题及可读表行同一，未见本轮新证据。不据 HTML 宣称 PDF 逐像素一致；如有具名实质图表差分再仅重开它，不重计。 |
| #562 Llemma [v1 T4](https://arxiv.org/html/2310.10631v1#S3.T4) → [v2 T4](https://arxiv.org/html/2310.10631v2#S3.T4) | COPRA 的 `1×60` 改为 `-†`，脚注说明是最多 60 次 GPT-4 采样，并非和其它行相同的 best-first search。23.36% 及 Llemma 结果未改；保比较口径更正，不当新实验或同预算优越性，交代表纠错抽核。 |
| #563 In-Context Pretraining [v3](https://arxiv.org/html/2310.10638v3#S3) → [v4](https://arxiv.org/html/2310.10638v4#S3) | 把 FAISS 的六小时补为涉及 32 GPU 资源，另报图遍历 12 小时、20 CPU；原近邻分组与 clustering 比较仍在，方法和读取结果未找到新对照。保新增离线费用和测量口径，不重计旧机制；不私推并行硬件账或净提速。 |
| #573 LLM Runtime Dissection [v1 TII](https://arxiv.org/html/2311.03687v1#S4.T2) → [v2 Revision history](https://arxiv.org/html/2311.03687v2#Sx2)、[TII](https://arxiv.org/html/2311.03687v2#S4.T2) | 作者说明序列 token 计数 bug 修正 Fig. 4、Tables II/III/IV/IX，同时补数据和序列口径。TII 同 8×A800-80GB、Llama2-7B、BS 1：Megatron `63,981→10,936`、DeepSpeed `87,614→7,488` tokens/s，作者表中显存仍 49.1/66.76 GB，且点排序反转。**拟重要纠错**：只采报告的计数修正与数值／排序不稳；不能当重新实跑、任意环境使用建议或新系统优化。 |

[机构入口记录](INSTITUTIONS.md)另有 DeepSeek #14 固定表的计分规则纠正、Qwen 两模型仓同族掩码实现纠正；它们及上述三个重要修订现已由[独立回执](REVISION_REVIEW.md)收口。特别保留 #573 的 v1 1024 与 v2 350/Alpaca/TP=1 披露差异，不能推完全相同 workload 上的单因素纠正。

## Replace 同义补检

标题按 early exit、低位、长上下文注意力、实际吞吐、反馈以及 Agent 操作边界检查至 #613。下列四组按版史选择准确版本，实取双方 HTML（200），只读影响本窗判断的段、表、附录及差分；已有的五项独立修订回执不覆盖以下新提议。

| 原榜与版本 | 处置或独立校准点 |
| --- | --- |
| #446 EENet [v1](https://arxiv.org/html/2301.07099v1) → [v2 §§4.2–4.4](https://arxiv.org/html/2301.07099v2#S4.SS3) | v1 已有预算控制提前退出，v2 新增 Cityscapes 和退出行为/计算费用分析，§4.4 的调度开销低于原前向 0.5% 限作者模型设置，CIFAR 训练少于 5 分钟是 RTX3060 调度器训练。**拟重要修订**：评估新增真实成本与质量反侧，不能授多端继续推理、网络成本或普遍尾延迟。 |
| #534 RLAIF [v1](https://arxiv.org/html/2309.00267v1) → [v2 T1](https://arxiv.org/html/2309.00267v2#S4.T1) | v1 已有 AI 偏好标签。v2 加直接由模型给奖励（不训练单独奖励模型）和受限人类对照；摘要任务 Direct RLAIF 对 SFT 胜率 74%，同规模的间接 RLAIF 对 SFT 为 68%，直接对同规模是 60%。**拟重要修订**：只讨论取消单独奖励模型这一步的生成成本/代理质量，不把不同配对或不同任务列拼成收益或普遍安全。 |
| #554 HyperAttention [v2](https://arxiv.org/html/2310.05869v2) → [v3 §4.3/Fig. 5](https://arxiv.org/html/2310.05869v3#S4.SS3) | 新增对归一化注意力列范数假设的诊断；T2T-ViT 样本只在固定 `n=3136`，ChatGLM2-6B-32k 在 LongBench 1k–9k 通过裁剪/填充做长度，因果样本计算时排除了最前 32 个重列，再跨层/head 平均。**拟重要修订**：具体假设诊断及选择边界，不开出全头、未删列或渐近复杂度的实测证书。 |
| #604 TaskWeaver [v1](https://arxiv.org/html/2311.17541v1) → [v2 §5.2](https://arxiv.org/html/2311.17541v2#S5.SS2) | v2 调整引文和示例系统的描述；插件 schema、对话级例子随 prompt 供代码生成仍是旧设计，未找到本轮独立的执行、拒绝或回退对照。不当新发布，不引 v3 回填。 |
