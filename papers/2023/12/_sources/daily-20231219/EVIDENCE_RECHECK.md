# 2023-12-19 Daily：非作者分批证据复核

- 复核人：12-19 日报非作者对话；窗为 BJT 2023-12-18，即 UTC `[2023-12-17T16:00Z, 2023-12-18T16:00Z)`。复核当前 §4 落盘表述，不重做[准入补批](CALIBRATION_SECOND.md)或[已闭合 Books](BOOKS_POST.md)。没有运行论文代码、模型或 demo。

## 两处改准分母

- [Self-Evaluation v1](https://arxiv.org/pdf/2312.09300v1) §4.1：TL;DR 从 15,240 test 中随机抽 1,000；用另有人工反馈训练的 reward model 判生成摘要质量。71.34% 是该模型**预测人类评分的准确率**，不是本轮摘要实际另取人标，也不是两个人审的协议一致率。TruthfulQA 另用 GPT-3 判分器。Table 3 的 PaLM-2 Large 三组 69.40/53.20、70.20/46.65 与 70.20/55.19 数值匹配，第一列是胜者选择 accuracy，第二列是 calibration AUC；方法不能统一称提高两指标。
- [Missing U v3](https://arxiv.org/html/2310.20092v3#S4.SS2) T2–4：400、50 是**前向加噪时刻**，T2 是各级别各模型的 best SSIM/LPIPS，不能读成同一反向求解步或固定算力预算。SSIM `.58→.44`、LPIPS `.184→.146`，50 的两指标皆好，均无误。T3 分列 400 级别求得 SSIM 峰值的 368/217 步、LPIPS 峰值 332/212 步；T1 仍是不同采样步的 CPU 生成对照，不能推所有停止阈值、GPU 或在线结果。只改 §4 的“400 步/50 步”口径，不重做 R521 准入与精确 v2/v3 对照。

## 其余已核范围

| 精确原件 | 非作者结论 |
| --- | --- |
| [Weight Subcloning v1](https://arxiv.org/pdf/2312.09299v1) | §4/图 9、10 与表 1 的 40 对 10 epochs 是 ImageNet 到 70% 的各自调参；GPT 两路都写 `64×10^9` 到 PPL 12，4× 自相矛盾，日报正确不采。§5.2 GPT-L 胜更大的 XL 父模型不是父模型大小的单变量律；父训练不免费。 |
| [Marathon v1](https://arxiv.org/pdf/2312.09542v1) | T2/3 的 ChatGLM3 准确率 55.05→47.91 与严格 JSON 69.48→94.58 不同量尺；Qwen 的 39.27→44.12 也成立。检索是 1024-token 分块和 top-2，两套 embedding 的设置，不同证据预算；现表述不以格式替正确。 |
| [Semantic Compression v1](https://arxiv.org/pdf/2312.09571v1) | Figure 5 常规 Llama-2 约 5k 的 OOM 与压缩器的 30k passkey accuracy、YaRN 联用约 60k 分列。不改变原 4096 窗；Table 1 TREC 的原 4k 基线与压缩版不是同提示长度下的无损证明，报告保留少样本反侧及前置压缩的全费。 |
| [LoRAMoE v1](https://arxiv.org/pdf/2312.09979v1) | §4.1 只替 FFN linear、六个 rank-4 两组，3M/32×A100-80G 属作者设置。T2 加局部平衡损失后 TriviaQA 55.3→58.1，但 filtered 38.5→35.4，部分任务也反退；不是与单 LoRA 同参数容量因果。 |
| [ReST meets ReAct v1](https://arxiv.org/pdf/2312.10003v1) | §5.2/T2 证实 8,000 条复用同 2,000 题和重新微调的 L；人评 Bamboogle 68.8/67.2、BamTwoogle 68.0/63.0 分别是原 L 和二代 XS 的单轮，不削掉二代 L 反例。机制上可进一步明确「给候选动作重排、对完成轨迹生成状态级监督」，不是按最终答案正确性筛所有轨迹；T3 区分代际和每题轨迹数，不把整个扩池解释为量效因果。 |
| [Osprey v1](https://arxiv.org/html/2312.10032v1#S5.SS2.SSS3) | §5.2.3/T4 是 80 张 RefCOCOs 验证图，用同 GPT-4 评回答与作为归一分母的 GPT-4 回答；不是独立人评或客观精确率。§5.2.4/T5 的 RefCOCOg 额外微调与 CIDEr 108.3/105.0 另算；数据、encoder 和 mask 条件不配平成单因素。 |
| [Point Transformer V3 v1](https://arxiv.org/pdf/2312.10035v1) | Table 1 batch 1 的 nuScenes PTv2/16→PTv3/1024 推理 146→44 ms、12.3→1.2G；训练 213→119 ms、10.3→3.3G。参数 12.8→46.2M，比值不是单一序列化因果；与同表 PTv3/256 的 44ms 同档亦未证明扩大支持越快。 |
| [Hierarchy Properties v1](https://arxiv.org/html/2312.09670v1#S5) | T3 代表属性 P-A，T4 的随机/FT-wiki/S-RoB 50.2/60.3/70.3 及 CTP 37.7 对 RoB-L 53.3 没有跨分母。T5 的三运行 BERT-L 同 BM25+RM3 MAP 7.0→12.4、RACE 68.8→66.6；Oracle 初筛另列。有限读出不是结构有无的普证。 |
| [DreamTalk v1](https://arxiv.org/html/2312.09767v1#S4.SS3) | 仅核评价：T2 的 MEAD Sync confidence 与嘴部误差次序相反（无条件配置同步分最高、完整配置嘴部误差最低）；App. A 与 D 的预测边界不能代身份鉴定或外域可靠性。不采用身份合成操作。 |
| [ChatGLM3 #615 的确版](https://github.com/zai-org/ChatGLM3/commit/dc6b8ceb603e13bba1585b90f5e924cf67f30a6a.patch) | 补丁实取，另读四个确版原文件：空串非 retry 明确清理，retry 按最近用户轮截历史；Tool/Chat 移除尾部自动重置，CI 仍初始化 `ci_history`、直接读共享键并保尾部假值清理。不给首次进 CI 或任何模式切换的连续性保证；滑块 1.2→1.1 别混入历史语义。未运行，PR API 此轮 403 限额，不把补丁作者时间替代首准入已有的公开合入凭据。 |

已消费项未变不重签。作者先收紧前两条和 ReST 机制措辞；§2 外部保留和 §5 余项仍由日级流程处理。本文件不是日级 §6。
