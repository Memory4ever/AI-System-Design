# 2024-01-10 Daily：首批 17 项独立证据及 Books 决定

复核者：本对话主协调者，非日报作者。复用了 [Aquinas 初批准入](INDEPENDENT_FIRST.md) 的同期原榜、日历与 15 New/2 Cross 日期结论。按 [日报 §3–4](../../10/README.md#3-候选与判断)的顺序，重核确版证据和 Ch22、Ch49、Ch66 对应段落，覆盖 14 个标准和 3 个深入。**本批通过；不代补充材料、工程、Replace、来源停止或全日验收。**

| 项目 | 独立证据、限制和处置 |
| --- | --- |
| Latte | [§3.2、Fig. 6(d)、Table 3](https://arxiv.org/html/2401.03048v1#S4.T3)：四变体从头训练，1/4 是约 5573/1545 GFLOPs；第 4 个将多个头按时间/空间分开，FVD 更差，参数量仍接近。FVD 分母为 2,048 个 16 帧 clip，和实际全链时延及端到端收益分开。仅报告。 |
| Visual Experts | [§3.2 与 Table 5–6](https://arxiv.org/html/2401.03105v1#S4.T5)的视觉编码、结构文本和训练/推理使用是不同路径：从语义单支 67.1/43.8，到只推理加结构 67.9/47.4，再到训和推都加结构 70.6/50.8，均为 VQAv2/TextVQA。另一 Table 6 输入是真实结构标签替代，不代表部署解析器。仅报告。 |
| 续训遗忘 | [§4、Tables 2–3](https://arxiv.org/html/2401.03129v1#S4.T2) rep-4 用 BPE 比较 prompt+生成，繁中 .103→.552；MMLU 46.6→49.1，与 ARC 53.6→52.0 不同向。不是从一个因素直接识别丢失知识、也不能把 LoRA/冻结比较从学习率剥离。仅报告。 |
| CaMML | [§3；Table 4、Fig. 4](https://arxiv.org/html/2401.03149v1#S4.T4)分单例读取和跨例聚合，7B ScienceQA 图文 89.2→85.8、纯文字 93.2 不变。在推理时间比较中不承诺把索引建设和候选命中编入同一收益，本原型的压缩槽不能代任意检索。仅报告。 |
| 3DMIT | [§4、Tables 3–4](https://arxiv.org/html/2401.03201v1#S5.T4)确认为物体分割和编码已供给的双条件。Vicuna 加图 BLEU-1/CIDEr 27.86/44.38→24.78/40.23；LLaVA1.5 反向，ScanRefer 定位另验，不由多图推物理交互。仅报告。 |
| HaluEval 2.0 | [Table 2–3](https://arxiv.org/html/2401.03205v1#S4.T2)把 Claude 2 打星的小有效回答基数隔离；旧 HaluEval 的判别对照不是同一任务。批注只讨论防御性覆盖和误差，不引用诱发文本或复现操作。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同)已分账。 |
| PIXAR | [§3/Table 1](https://arxiv.org/html/2401.03321v1#S3.T1)的图像 patch 自回归（非离散词表）、360 patch 固定训练窗及 OCR 验证；85M PIXAR 对的是 86M Pixel encoder 的 GLUE 验证结果，不是端到端吞吐或全尺寸 Pixel。保渲染/OCR 成本，其他字形及文字分布未验。仅报告。 |
| Activation Beacon（深入） | [§2.2–2.4、Tables 4/6](https://arxiv.org/html/2401.03462v1#S3.T6)区分较早序列区间的压缩载荷与当前窗原始 KV。32K PG19 固定 4× PPL >100、逐步抽样 8.56；追加长指令训练只对某些依赖读出有效。Table 4 的 0.473s/20.4 GB 与 0.460s/58.4 GB 是 32K 100 次前向同表，显存与耗时未同向改善；不保证从压缩载荷恢复任何丢失证据。[Ch22](../../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)已有覆盖。 |
| InFoBench | [§3.2–3.4，Tables 3–4](https://arxiv.org/html/2401.03601v1#S3.T3)的 50 条同组选举中直接/分解后总体 κ .284/.532，非随机顺序、不能隔离次序；GPT-4 的 89% 对专家人工结果，不是独立真值。保在诊断粒度与人工费用层。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人审界面与诊断粒度属于测量路径)已有覆盖。 |
| Numbers read-out | [§2 及附录](https://arxiv.org/html/2401.03735v1#S2)确认为 2–10 位各 1,000 个同长度两加数的合成集合，用 log₂ 目标做线性 ridge，不干预 Llama 2 前向；表示可解码、数值误差及精确生成成功分别算。仅报告。 |
| FlightLLM（深入） | [§§4、6/Table 4、Fig. 13](https://arxiv.org/html/2401.03868v1#S6.T4)区分可配稀疏核、统一低比特消费、不同 token 长度编译，U280 225MHz 为板上、VHK158 为仿真。LLaMA2-7B、batch 1、U280 的 6.0×/5.5× Token/J 对比是 V100S-naive/opt 分母；PPL 8.7/21.2→10.2/21.9 不配平质量。保编译驻留与全部链路，以及不存在可用服务 SLO 分母。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有覆盖。 |
| FFSplit | [§4/Table 1](https://arxiv.org/html/2401.04044v1#S5.T1)固定训练后拆通道，不是线上按 token 路由；同预算组 81.1 对 79.8，原 BERT-base 81.4，任务间异向且无本分母墙钟。仅报告。 |
| Minimaximalist RLHF | [§3.3–3.4、App. A.6 与 §4](https://arxiv.org/html/2401.04056v1#S3)核全反馈证明与单偏好采样重要性估计的分界、合成偏好循环和普通 MuJoCo 控制。不是在人类 LLM 对齐常规预算验证；不能用理论非传递偏好路线替换 GRPO。仅报告。 |
| MoE-Mamba（深入） | [§3与 Tables 1–2](https://arxiv.org/html/2401.04081v1#S4.T1)稀疏 FFN 与序列 SSM 状态两个账。表 1 的 416M 总、26M 激活达到 **vanilla Mamba** 27M/27M 的参照损失用 46% 的训练步；1 与 4 专家的行轴和 32 专家的容量都不同，未测等时、同总驻留或跨设备流量。有限结果不改 Ch21/22 设计默认。仅报告。 |
| GPT-4V text-to-3D judge | [§§4–6/表 1–2](https://arxiv.org/html/2401.04092v1#S5.T1)中多视角成对评价到 Elo 聚合依赖所选渲染和比较对；和学生评估者的 Kendall 排名及单对同意概率为不同量尺。即便图像可见也不证明完整几何。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间)已有覆盖。 |
| EAT（Cross） | [§§3–4/表 1–2](https://arxiv.org/html/2401.03497v1#S4.T2)对比全局片段与遮帧联合蒸馏、AS-20K 40.2 mAP，以及作者的四卡 RTX 3090/10 epochs，与 V100 等比较条件并未配平。不同伪标/任务条件只能支持特定分类，不能用 GPU 小时倍率推端到端生产收益。仅报告。 |
| DiarizationLM（Cross） | [§3/Table 1–2](https://arxiv.org/html/2401.03506v1#S4.T1)：LLM 更新匿名标签再对回原 ASR 词；固定 USM，Fisher/Callhome WDER 5.32→3.94、7.72→5.33，WER 原口径 15.48/15.36 不随转签改变。参考转写的 Table 2 不是同样输入。两套电话测试集不证明真实身份或线上成本。仅报告。 |

回读正文的分母、状态和真实章节后，本批不需要书稿改动。后续有具名候选及源未处理，保留进行中。
