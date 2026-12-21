# 2023-11-10｜Boyle 现稿独立复核

复核者：Noether（非 11-10 作者）。北京时间 2023-11-09，UTC [11-08 16:00, 11-09 16:00)。结论：未通过整日验收。仅审本日，未改作者候选或 Books；此前的 [首批回执](CALIBRATION.md)和[原有窄复核](../../10/README.md#6-复核)只沿用未变范围。

## 优先四项

| 项 | 原件与核验结论 |
| --- | --- |
| #459 PB-LLM | 原榜 Replace #459，[版本史](https://arxiv.org/abs/2310.00034v2)唯一匹配 v2。对 [v1](https://arxiv.org/pdf/2310.00034v1)／[v2](https://arxiv.org/pdf/2310.00034v2)独立按页取正排文字，去侧栏印记与空白并统一旧、新标签后 13/13 页相同。Table 1 的 17.6000/45.9811/157.8825/646.3616 与附录 Table 2 的 8.1466/6.3089/54.8674 未变。作者排除通过；不声称图像、代码或制品字节一致。 |
| #502 LSS | 原榜 Replace #502，[版本史](https://arxiv.org/abs/2311.02382v2)匹配 v2。[v1](https://arxiv.org/pdf/2311.02382v1)／[v2](https://arxiv.org/pdf/2311.02382v2)同样取正排文字、去空白后 12/12 页相同，含 [§4 Table 3](https://arxiv.org/html/2311.02382v2#S4.T3)和 §§3–5 实验／通信正文。版本戳不同不是新调度、通信或实验；排除通过，不签代码。 |
| DeepSeek #24 | [PR 对象](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/pulls/24)开帖 14:56:10Z、合并 15:26:27Z；[固定合并差分](https://github.com/deepseek-ai/DeepSeek-Coder/commit/e957b8e65173d87ed69a6ca5da95bbbf86dd85d2)确有 prompt 前缀和 batch padding 的 ignore label、示例 BF16/ZeRO-3 与保存时聚合，以及指令评测用聊天模板、EOT、非采样、1024 新 token 上限。只核发布和普通功能评测语义，不运行生成代码；既非新权重/成绩，也不证明训练与评测模板逐 token 一致或评测隔离。[Ch29 模板、shift 和掩码正文与相邻段](../../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子)已覆盖，准入及 Books 判断通过。 |
| #451 Oobleck | [v1](https://arxiv.org/html/2309.08125v1#S7.T2)和 [SOSP 作者稿](https://xinjin.github.io/files/SOSP23_Oobleck.pdf#page=12)对 [v2](https://arxiv.org/html/2309.08125v2#S7.T2)的 Tables 2/4、§7.4.2：同 WikiText、TF32、高故障频率栏的 GPT-3 6.7B Varuna 0.26→0.12，无 checkpoint 对照 1.98→0.36，Oobleck 3.55 不变；BERT-Large 173.52→168.15；浪费叙述 75%→95%。更高倍率来自分母，不是复跑认证或新 Oobleck 加速。[Ch38 实际段与邻段](../../../../../books/part-04-training-system/38-pipeline-parallel.md#checkpoint-与-failure)只用了等价模板、存活状态与一致恢复，不含被改的倍率。修订及仅报告通过。 |

## 其余入表项

- 复用七个已通过的入表家族：#131/#155/#253/#257/#317/#441/#16。#267 沿用独立受阻处置，不计为通过的正面证据。#55/#181/#260 的旧回执只核过已记定点，不认历史附件逐表相同；#266/#267 也仍按原时点恢复条件隔离。
- New/Cross 新核 #57/#80/#180/#246/#265/#283：分别回 §5 Table 5 四格、原稿 Tables 2/3 的 FP32/FP16 反转、PDF Table 6 的合计与 Fully 行、Tables 5/6 的已知真值检测切片、Table 4 主被动分列、Table 1 音色距离与 FAD 反向。#246 [实际 Ch66 正文](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)已有正对照与三种证据分离；其余只取原稿明确人口和条件，均可维持原 Books 判断。没有复现安全操作或任何评测。
- Replace 新核 #329/#333/#373/#392/#397/#401/#411/#452/#454：对父稿和当窗稿核了房间／图像表、clean／防御结果表、移表与新 AP@10 四例、A-12/A-13 标签／容量扫描、新 OOD Fig. 9、外部迁移 Fig. 6、正则和容量 Figs. 7/13、Appendix H 起跑消融、两张缩放表。九项只保原 §4 界限，不把新切片写成通用机制或建议落书。
- **须作者改一项：#453 TextBind。** [v2 Table 4](https://arxiv.org/html/2309.08637v2#S4.T4)是跨轮的指令方／应答方多样性评分，不是「角色配置」。[v3 §6.4 Table 4](https://arxiv.org/html/2309.08637v3#S6.T4)确是新人工评价：抽取 100 个上下文、三名评者、1–4 分；3.39/2.93 与 0.70/0.89 两个反向对照正确。保留版本、准入与仅报告建议，请只纠正父版对照描述。

## 覆盖抽核与待作者处置

- 重解 arXiv 归档并比 SHA-256，519 个唯一编号、三段 267/47/205 与北京窗口匹配；未将总榜当成 519 篇全文队列。重读 Anthropic 82,784-byte 原件及 OpenAI RSS 1,481 个条目（当窗唯一 Data Partnerships，非技术交付）；不扩大这两项覆盖。Qwen 两具名仓 11-09 09／10／15 UTC 的 GH Archive 定点分别检查 197,749／196,918／220,525 条，无同仓 PushEvent，不能推出全窗零或旧 commit 无法公开。其余机构只核作者的范围与恢复边界，未独立重跑全部网站；保留缺档和暂停，不以失败响应当零。
- 其余原排除代表实核 #184/#189/#307/#350/#364/#463/#479/#482/#505/#518（10 项）。#350 请把「有训练对照」改清楚：scratch／adapter 与 200,000 样本条件在 v2 Table 3 已有，v3 Table 1 等值；路径表三处各差 0.01，aggregate 1.55→1.56。排除应基于旧训练比较未变与小幅结果更正，不把这写成新训练对照。其余所核原始口径不支持新机制。敏感材料只核停止边界，不重开受限原件或复述机制。
- **作者当前漏了至少四个已有实质证据、可继续判断的家族，不是外部缺件。** #110 [COVAP v1 §§III–IV](https://arxiv.org/html/2311.04499v1#S4)：按通信张量而非逐梯度选取、调整压缩与切分配合 overlap，测隐藏的通信与额外选择算时；64 张 V100/30 Gbps 的 GPT-2 和 BERT 工作点与近线性扩展试验要分开。拟比较 [Ch36 压缩／critical path](../../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path)的现有边界。#391 [MultiFusion v2 Table 2](https://arxiv.org/html/2305.15296v2#S4.T2)：对 [父版](https://arxiv.org/html/2305.15296v1#S4.T2)新增同模型文本输入臂，两对象颜色均正确 21.66% 对多模态 58.35%；[附录动物切片](https://arxiv.org/html/2305.15296v2#A3.T6)两者同为 21.38%，不能把新输入预算称为旧模型提速。#484 [v3 Appendix A.1/Table 5](https://arxiv.org/html/2310.19233v3#A1.T5)相对 [v2](https://arxiv.org/html/2310.19233v2)新增 MeetingBank 的 862 条测试：同 GPT-4，分块再摘要与截断的 ROUGE-L 18.93／18.68，ROUGE-2 10.85／10.87，不能从主表长会议直接选一套流程。#387 [v2 Tables 2/4](https://arxiv.org/html/2305.14453v2#S4.T2)相对 [v1](https://arxiv.org/html/2305.14453v1)从 GLUE 分类扩到生成质量与稳定性的独立对照；仅判防御评价增量，不处理产生有害输入的方式。
- 另有三项有界可执行筛选，尚未获作者处置，不强行计作候选：#69 [FCVP 人群 Table II](https://arxiv.org/html/2311.04390v1#S6.T2)的感知提议与独立约束验收分责；#96 [SAFE Table III](https://arxiv.org/html/2311.04464v1#S4.T3)的原池化／微调池化在 OOD 的口径；#288 [视频编解码 Figs. 3/5](https://arxiv.org/html/2311.04430v1#S4.F3)把率失真与恢复质量分开，先判是否改变本项目表示接口而不只是视频修复。以上为针对共同漏筛理由的停止范围；不报其余原榜逐篇已关。
