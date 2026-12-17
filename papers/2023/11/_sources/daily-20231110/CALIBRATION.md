# 2023-11-10｜非作者首批落稿与修订核查

非原作者复核 [既有六项](../../10/README.md#3-候选与判断) 的确版证据及一个拟入修订，来源窗为北京时间 11-09。使用 [同期完整榜](https://web.archive.org/web/20231109155650id_/https://arxiv.org/list/cs/new) 的 New 与 Replace 身份，不以提交日代公告，不包含尚未落稿的剩余来源和主题。

| 项 | 独立检查 |
| --- | --- |
| #131 ASR SLD | [v1 §4.3/Table 2](https://arxiv.org/html/2311.04534v1#S4.T2) 的测试 other 为 WavLM `7.0/7.2/6.7`、HuBERT `6.6/6.4/6.1`（mask/CE/SLD）。SLD 是硬 CE 与软 KL 的组合，不是去掉硬目标；WavLM 的 KL-only 已到同一 6.7，不能宣称两项在每档都必需。只保 ASR 验收。 |
| #155 TEAL | [确版 PDF 第 6 页表 1](https://arxiv.org/pdf/2311.04589v1#page=6) 的 0 PT／0.6M FT 同列比较 128.8/122.2，但基线来自各论文，不能写成同比从头训练；129M PT 一列不配平。共享离散接口仍需要外部模态 tokenizer/decoder，非免费视觉能力，不改书。 |
| #253 LongQLoRA | [v1 Tables 3/6](https://arxiv.org/html/2311.04879v1#S3.T6) 的同 7B、1,000 步切推理 Attention 为 PG19 8.51→7.96／Proof-pile 3.07→2.73；8K Proof-pile 的全参对照 7.93 优于 7.96。保留训练量化与推理稀疏性不独立认证服务资源的边界。 |
| #257 AutoChip | [v1 §IV–VI](https://arxiv.org/html/2311.04887v1#S4) 的 120 是从 178 个练习中留下文本可读的子集，15 次样本用于 pass@k；不能当测试集以外的盲测或真实芯片验收。反馈轮次另耗生成和仿真。摘要提到审稿期未开放实现，这不是公开同稿日期的证据。只用普通设计的功能验证与成本，不转述漏洞操作。 |
| #267 GBLM-Pruner | [v1 表 1–2](https://arxiv.org/html/2311.04902v1#S3.T2) 的 50% 无结构 LLaMA-2 7B 梯度版 6.86 对 Wanda 6.92；2:4 梯度版 11.91 对 SparseGPT 10.82，不能说组内始终胜。已找到 [ICLR 同题稿](https://openreview.net/pdf?id=5BoXZXTJvL#page=6) 含同表与版面；[官方论坛](https://openreview.net/forum?id=5BoXZXTJvL)要求验证。日期维持原表 arXiv 事件，但隔离为非正面本窗证据、不入 Books；只在具名同时可公开原稿或 v1 独有实质差额恢复时重开。 |
| #317 RoFormer v5 | [v4](https://arxiv.org/html/2104.09864v4)→[v5](https://arxiv.org/html/2104.09864v5) 附录按正文二维矩阵独立复算：末对正弦支 `(-x_d, x_{d-1})`，不是 `(-x_{d-1}, x_d)`。§A.1 (26) 的合成半径、投影下标和相位亦纠正。没观察到算法或实验新增；[Ch13](../../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转)已有该符号与坐标，不为这一纠错改书。 |
| #441 TSLD v2 | [v1 表 1](https://arxiv.org/html/2308.06744v1)→[v2 §5.1/表 1](https://arxiv.org/html/2308.06744v2) 对读：全精度与 PTQ/QAT 的 activation 标签从 32 改 16，既有数保持；新增 L2L+Logit 行的缺格，包括 GPT-2 0.8B 17.80、OPT-6.7B 11.75 PPL。v2 §5.1 是 A100 40 GB 的模型实验；旧附录另有 A100 80GB 单 kernel 计时，不能拿它解释训练预算或把空格到有结果当作资源节省。建议重要修订仅报告，未确认模型重跑。 |

核验回执非整日签收。其余 New/Cross、机构与高信号排除继续按报告 §5 定点，不扩大到整榜全文。
