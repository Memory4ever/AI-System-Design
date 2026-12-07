# 2024-01-13 Daily：证据独立复核 B 批

复核者：主协调者（非日报作者）。窗口北京时间 2024-01-12；核 §3 顺序 16–28，排除另有 [Books 写前](INDEPENDENT_BOOKS_PRE.md)与[非写者写后](INDEPENDENT_BOOKS_POST.md)的 #16/#21，补 11 个家族的直接证据和处置。没有用样本复核代替其它候选或日级停点。

| 位置与家族 | 正文范围、反侧与 Books 裁定 |
| --- | --- |
| 17 · [RAG 七类故障](https://arxiv.org/html/2401.05856v1#S4) | §§3–6 / Tables 1–2，核原文缺失、排序不取、组装后离场、读到了仍误用的阶段定位。原文说人工检查 40 个问题项并检查自动判错项（BioASQ 子案例另有 1,000 问），并非代表性部署抽样。采用阶段留存与对照，不推广「只能在线验证」，Ch76 已要求以实际 chunk、重排和 reader 输入定位最早丢失，已有覆盖。通过。 |
| 18 · [MCT 良性语义一致性](https://arxiv.org/html/2401.05940v1#S5.SS1) | Tables 2–3 核 34.0/85.1 是作者定义的聚合成对分数，不是模型生成代码的测试通过率；语言 Java 和关系种类较差，one-shot 只用 GPT-3.5。范式只支持额外检验语义配对，不能预测开放代码任务，也不提供安全漏洞、变换复现或攻击内容。维持已覆盖的任务定义边界。通过。 |
| 19 · [Reward Modeling](https://arxiv.org/html/2401.06080v1#S3.SS2) | §§2–3 的多 RM 一致度是标注强度代理，低桶/高桶对照不支持「保留最高分即可」。Eq.12–14 先按新策略候选的打分差异做元更新，再按原偏好对约束；放大差异和正确排序不同，额外采样与训练都计费用。主表有限模型与评估器、部分最佳轮和后段反例不证安全或生产收益。Ch31 已独立处理偏好强度、策略漂移与能否采用奖励，现书不改。通过。 |
| 20 · [RLMEC](https://arxiv.org/html/2401.06081v1#S4) | §§4–5、Eqs. 8–9、Tables 3–5 核 teacher 参考纠正、局部权重与 imitation penalty 各自身份，生成 reward model 和 policy 不是同一件事。对照和 7B/13B 反侧只支持此受限监督分解，不证明每个局部 token 有相同的因果效应，不省原参考、teacher 和改写费用，也不等价 PPO。Ch32 已分终局回报与可信 prefix 信号，通过。 |
| 22 · [MeZO v3](https://arxiv.org/html/2305.17333v3#S3.SS2) | [v2](https://arxiv.org/html/2305.17333v2#S3.SS2)和 v3 表确交叉更正 LoRA/prefix 的 COPA/ReCoRD 两组 84.0/81.2、87.0/81.4，另 prefix WSC 57.7→60.6。v3 Table 16 明列 OPT 的 SQuAD/DROP 学习率候选不同及 MeZO 20K 步、FT 五个 epoch；不得以表值变化推实现改动或等预算。仅报告，通过。 |
| 23 · [StyleAligned v2](https://arxiv.org/html/2312.02133v2#S3.SS2) | [v1](https://arxiv.org/html/2312.02133v1#S3.SS2)公式给 K 处多一个目标 Q，v2 删除；K/V 的拼接定义和 Fig.4 不变。只是纠正接口解释，无端到端效率、结果新跑或构造变化。仅报告，通过。 |
| 24 · [U-SWIM](https://arxiv.org/html/2401.05357v1#S4.SS4) | §IV-D/E 与 Fig.3 的 NWC 0.1，6-bit CIFAR-10 ResNet-18 的比较跌幅小于 0.5%，不是 Tiny ImageNet 或 ConvNet 的数值；Fig.4 是另一种由器件拟合得到变化的模拟。NWC 不是实测墙钟、训练费或实际芯片寿命，不能由作者的 speedup 换算替代硬件验证。版本限定仅报告，无新增 Books 知识 owner。通过。 |
| 25 · [Machine Teaching](https://arxiv.org/html/2401.05467v1#S4) | 作者 Fig.2–5 用原带标签数据模拟审核，近 oracle 的 1% 是受测 accuracy/F1 衡量的协议，不是零样本教师输出质量。ATIS 14×2.5% 覆盖模型、数据、候选例数；70%/20% 是另两个数据集，不作实际人时依据。Ch27 等已有独立校标签逻辑；保仅报告。通过。 |
| 26 · [ALPS/EAGL v2](https://arxiv.org/html/2301.13330v2#S4.SS3) | 两版原 HTML 实核，v1 无 BERT/SQuAD 段，v2 §4.3/Fig.5/Table 2 是新适用证据。图报告三 seed mean/std 的预算曲线，以算法估算区分选择与真实吞吐；文献表的不同 activation 位宽和训练不能视为配平。仅报告，已有 Ch49 预算与真实数值/运行分验。通过。 |
| 27 · [Crossway Diffusion v3](https://arxiv.org/html/2307.01849v3#A1.SS2) | [v2](https://arxiv.org/html/2307.01849v2)已有 state decoder，v3 Table IX–X 新增跨任务反侧：Transport ph 浅层 0.883 原 0.864，未来目标 N=6 的该项是 0.898，而其它任务未同向。模拟约束、示教/训练及真实端区分清楚，不写一律增益或部署新能力。仅报告，通过。 |
| 28 · [Private synthetic text v2](https://arxiv.org/html/2306.01684v2) | 对比 v1/v2 原始正文、本窗新增 LoRA 对照：App. M 写同等 effective batch/steps，但 prompt 与 LoRA 内部 chunk 上限不同，约 2× 指该硬件和训练流程，不是生成到学生训练总成本。Table 1 的部位与 rank 随数据集变化，样本级隐私会计不覆盖预训练的接触史、已部署权限或自动合规。仅采报告口径，无防护绕过路径。通过。 |

版本与代表性边界：本批五个修订均读新旧受影响处，其余不无差别扩版本。RAG 源分阶段案例不将资料搜索作为全部 E2E 证据，U-SWIM 不误当所有近期 CIM 论文一律范围外；这两类边界只处理这里列出的家族。后续还要覆盖其余候选及作者证据的针对性更正。
