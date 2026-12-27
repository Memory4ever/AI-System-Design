# 2023-06-10 Daily：六项增量与两项 Replace 定点复核

复核者：Codex 本会话（未写本批 §3/§4 或 Replace 排除）。

结论：通过（仅六项增量与两项 Replace 排除；见末尾修正后签署）。不复核其他候选或整日。

重取 [06-09 15:18:16Z 官方原榜回放](https://web.archive.org/web/20230609151816id_/https://arxiv.org/list/cs/new) HTTP 200；北京时间 06-09 窗内。解析出 634 个唯一 ID，全序「序号、Tab、ID、LF」SHA-256 为 `dd2ec942e8cc6dce92934a7a275d0347239f3d4190f2a0654cce1216d7dfe2e3`。六条属 New，两条属 Replace；与精确正文版号相合，不移候选日期。

| 榜位 / 精确版 | 独立证据与结论 |
| --- | --- |
| #22 [UniBoost v1](https://arxiv.org/pdf/2306.04715v1#page=7) | §3.1–3.2 分开单模态 encoder 初始化及含配对任务的多任务中间微调；后者也含单模态任务，encoder 学习率乘 0.1，并非冻结或只用配对数据。PASCAL-5i Table 3 的 LSeg 52.3 / 56.6 / 58.8 mIoU 可复核。表浮在第 7 页靠上，但结果解释是 **§5**，主稿的「§4 Table 3」应更新（§4/Table 1 是预训练比较设计）。模型、输入数据与额外监督未单独等预算控制，不推到通用交付。 |
| #98 [Augmented Hessian PTQ v1](https://arxiv.org/html/2306.04879v1#S3.SS2) | §3.2–3.3 实测层对联合量化损失减两次单独量化损失的较大值，和 trace 敏感度合用，不是 Hessian 完整交叉块。ResNet50 Table 1 的 99.9% 目标行 77.26/77.57、3.85/3.85 ms；99% 行 3.75→3.58 ms 同时 21.54→23.68 MB，均非全模型时钟测量。§4 明确 A100、batch 1、CUTLASS kernel 查测估算。 |
| #104 [Bayesian Prism v1](https://arxiv.org/html/2306.04891v1#S4) | §4 Figure 6(a–c) 的 Fourier 特征族改变训练混合，不是测试时给模型新规则。短提示高频倾向只在高频混合 `N=5` 获支持，该设置较低频混合收敛慢；`N=10` 未学到，不能删反侧。按函数分布定义的后验均值与预测行为相近不证明内部实现 Bayes；不改 Ch8。 |
| #340 [MixDA v1](https://arxiv.org/html/2306.05406v1#S3) | §3.1 的域分支与旧域 FFN 输出匹配约束、§3.2–3.3 的冻结域分支与 sigmoid 软融合与正文相合；分类用任务头也可训练，非静态可合并或互斥路由。Table 3 在 3 个种子的 IMDB，Single/Parallel 为 58.1±5.1/47.9±2.1，FEVER 为 32.6±9.4/34.5±0.5，不足以推并联稳定优势。只核这类普通 NLP 任务。 |
| #353 [ADDP v1](https://arxiv.org/pdf/2306.05423v1#page=7) | §3.1–3.2、§4.1 的像素输入与离散预测不同空间，训练用 token predictor，推理不使用额外 MAGE predictor；迭代仍有 VQ 解码和像素前向。Table 2 的 ADDP 8.9 / MAGE 11.0 FID，星号明确 11.0 是以作者推理策略重评（不是 MAGE 原报 11.1）。识别的 FT/Linear 是 83.9/11.5 对 82.5/74.7，识别参数 86M 对 86M+24M；不把全量可适配等同于冻结表示可迁移。 |
| #354 [Video-ChatGPT v1](https://arxiv.org/html/2306.05424v1#S3.SS1) | §3.1 缩并两个轴得 `T+N`，仍保逐帧的一支，不能说完全无时序；只不保证时空联合对应。冻结两端、训练投影的明确出处是 §3.2，限该版指令微调步骤。§5.2 Table 1 的 ActivityNet-200 时间项 2.16/1.98 为 GPT-3.5 1–5 分代理，不是独立时间标注验证或池化单因素消融。 |

- **Replace #574**：[PTQD v2](https://arxiv.org/pdf/2305.10657v2#page=13)→[v3](https://arxiv.org/pdf/2305.10657v3#page=13)，实取同为 18 页；PDFKit 文本差异三处为印记、参考文献排印、统计检验零假设同义措辞。DDIM 附录、ImageNet 主表和采用条件未见新增；保 [06-09 对 v2 的实质修订处置](../../09/README.md#4-证据与知识整合)，不是作 PDF 逐字节等同。
- **Replace #583**：[ParaDiGMS v1](https://arxiv.org/pdf/2305.16317v1#page=9)→[v2](https://arxiv.org/pdf/2305.16317v2#page=9)，实取同为 14 页；§4.3 扩展了数值求解和 AR 相关工作，另有致谢、引文和排版变化。方法中的 Picard 滑窗与停止条件、实验的 A100/Stable Diffusion Table 4 无新增结果，不能据新引用外推到语言模型或重收。

## 修正后签署

回读主协调实际保存的 [§3](../../10/README.md#3-候选与判断) 与 [§4](../../10/README.md#4-证据与知识整合)：首批和本批已成为同一张连续表（实读 10 行），本批 6 个精确 v1 URL 与 §4 一一相合，日期仍为 2023-06-09，Books 均为「仅报告」。UniBoost 已改为 §5/Table 3，并在正文说明中间训练同时含配对和单模态任务、encoder 不冻结。原有两处勘误均关闭。两项 Replace 在 [DISCOVERY](DISCOVERY.md#主题补查与确版回证)仍以父子版差明确不重收。此签署绑定以上八项，不代 §2、剩余题摘筛选、其他 Books 或整日复核。
