# 2023-11-08 Daily：非作者分批证据校准

本窗是北京时间 2023-11-07，采用 [当时的 CS 原榜](DISCOVERY.md) 区分 New、Cross 与 Replace。本轮重开确版的中心段落，不取后来版本代证；以下不是整日 §6 或任何 Books 写后签字。

| 材料 | 独立复取结论与适用边界 |
| --- | --- |
| [S-LoRA #527](https://arxiv.org/html/2311.03285v1) | §§4–7 独立对照：用统一页槽给权重分块、token KV 分别分配，不共享其内容或对象回收键。Table 3 S1 的 5 adapters 是 8.05 对 2.04 req/s（naive packed），2,000 时该基线 OOM；Fig. 9 的单 adapter 可预合并具有反向优势；不同 rank 增加 kernel 形状与拷贝管理。待单独 Books 写前复核。 |
| [LSS #139](https://arxiv.org/pdf/2311.02382v1) | Figure 3 与 §§3–5：局部输出与损失不必拼回，复制梯度的归约与按位置分片的可学习位置参数不是一组。后者在同序列的不同位置间不归约，但跨数据副本的同一位置仍要同步。Table 4 的 161% 限于 V100/enwik8 弱扩展，训练序列一起增大；不误作固定形状效率或 RoPE 训练。待单独 Books 写前复核。 |
| [DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) / [Whisper tag](https://github.com/openai/whisper/releases/tag/v20231106) | 前者的多个函数提议不是执行与授权，JSON mode 不是 schema，Thread 持久状态不等可见上下文。后者取开源制品独立家族，只计一次；官方发布稿提到同家族不重复列。对读 [旧 audio.py](https://raw.githubusercontent.com/openai/whisper/v20231105/whisper/audio.py)、[新 audio.py](https://raw.githubusercontent.com/openai/whisper/v20231106/whisper/audio.py) 及 [作者讨论](https://github.com/openai/whisper/discussions/1762)：增加 128 Mel bins，不是删除旧 80；训练数据与词表同时变动，不能把误差率差异归因于 Mel bins。仅报告，已有 Ch78/84 的接口与执行分责及 Ch23 的输入契约。GitHub API 独立请求触发 HTTP 403 rate limit，未以失败响应覆盖作者之前取得的时钟。 |
| [ChEF #276](https://arxiv.org/html/2311.02692v1#S3.SS4) | §2 与 Fig. 6 的 recipe 在候选集、解码/评分协议上可变，CIFAR10/ScienceQA 的直接生成与候选概率方差差异不等于模型提升；有些直接方案还改同义判定。有限评测案例，仅报告。 |
| [GLEN #434](https://arxiv.org/html/2311.03057v1#S5.SS2) | §3.4 与 Table 5：相同词法 ID 才使用逐步 logits 的权重向量排序。NQ320k 碰撞子集 R@1 31.9→41.5，全体 68.6→69.1；BEIR 子集的零样本结果不及 BM25，不代表任意语料不需索引。仅报告两阶段错误分析。 |
| [DARE #455](https://arxiv.org/html/2311.03099v1#S4) | §4.3–4.4 对照只允许共同父权重解释差分；先 drop/rescale 不等于剪最终绝对权重，合并前预处理对 RegMean 的平均是负值。不同模型族搜索与任务数不统一。仅报告例；不可将有限点当成部署时稀疏速度事实。 |
| [CoVLM #555](https://arxiv.org/html/2311.03354v1#S3.SS3) / [GLaMM #557](https://arxiv.org/html/2311.03356v1#S5.SS1) | 前者 §§3.3/4.1 用当前生成状态发出视觉回读，后者 Table 3 在 GCG 任务绑定词与掩码，测试 mIoU 26.0 对 LISA* 25.1。任务、训练证据和交互方向不同；没有两机制共享的同条件数值比较。保留两条报告级对照，确切项目初次公开线索另续。 |
| [EAR/EARnest #241](https://arxiv.org/html/2311.02616v1) | §3.3 和 Table 2 证明多路出小池后对证据对共同评分，而非独立打分取并集；EAR 与 SimCom 的 R@10 同 0.86、MAP 才由 0.68 到 0.71。是 HotpotQA distractor 的证据排序，不是开放检索或回答推理正确。仅报告。 |
| [RA-DIT #957：v2](https://arxiv.org/html/2310.01352v2#S4) / [v3](https://arxiv.org/html/2310.01352v3#S4) | 独立对齐 Table 3、相邻文字与 §2.4：v3 保留旧关闭检索的 74.5，加打开检索 74.9；BoolQ 86.7→85.6，OBQA 不变。Caption 遗留 without retrieval，不覆盖行名和正文；冻结索引 encoder 的设计在 v2 已经存在。准入为新增的检索开关实测，仅报告，不判通用性能收益。 |
| [RLHF #862：v1](https://arxiv.org/html/2306.14111v1#A2.SS3) / [v2](https://arxiv.org/html/2306.14111v2#A2.SS3) | §3.1 新显写 beta 取值；两确版附录 B.3 的 Lemmas B.6/B.7 已有相同 beta、m 与 oracle 查询上界。这项变化不列新候选，不断言其它全部附录逐字或所有论证相同。 |
