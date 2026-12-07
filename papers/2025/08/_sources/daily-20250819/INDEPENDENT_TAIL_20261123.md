# 08-19 · 非作者点修读回与三项具名准入

复核人 Popper。唯一窗口 2025-08-18 BJT。只核[上一回执](INDEPENDENT_READBACK_20261123.md)留下的 MoNaCo、两项 Books 处置，以及[635 条官方公告原件](arxiv-cs-20250818-official.html)的 New #47、#71、#40。不重扫三栏、已审 11 个 arXiv 事件或任何旁日；不签 DAY。

## 实际日报读回：通过

- [MoNaCo](../../19/README.md#monaco)：新版实有 GPT-4o 48.98／37.28／58.67 和 Llama-3.1-405B 47.67／35.06／58.83，顺序为 closed-book／BM25／oracle，逐列复对 [v1 附表 6](https://arxiv.org/html/2508.11133v1#A1.T6)。[§5.1](https://arxiv.org/html/2508.11133v1#S5.SS1)确为 GPT-4.1 根据 gold 判断，稿内已去掉直接字符串判分和“最高 58.7%”。摘要另项 61.2 未混入。前回执的两处未通过现闭合。
- [SeamlessFlow](../../19/README.md#seamlessflow)：§3 已落“已有覆盖”、主责为 TRAIN-DISTRIBUTED-TRAINING；§4 实链 [Ch36 可恢复 rollout](../../../../../books/part-04-training-system/36-distributed-training.md#L1773)和 [Ch33 行为概率的版本边界](../../../../../books/part-04-training-system/33-grpo.md#L3649)。可逆的同版本连续段不等整轨只留一个时间戳，不把新版概率冒充旧采样。处置通过，不需新增书稿。
- [CHORD](../../19/README.md#chord)：§3／§4 实落“仅报告”，归 TRAIN-GRPO，且 [Ch33 现有独立专家 CE](../../../../../books/part-04-training-system/33-grpo.md#L1537)链接正确。§4 明说全局调度与 token 权重同时变更，现有规则不是其精确联合配方；不据此选普适门控或迁移到 Ch29。处置通过，不需新增书稿。

## 原榜后三项：均通过窄准入

逐项核该日 New 榜位、精确 v1 完整题摘和少量决定准入的正文；评分是后续作者标准审阅建议，不是 Evidence 或 Books 结论。

| 具名材料 | 判定与最小证据域 |
| --- | --- |
| New #47 [BeyondWeb 2508.10975v1](https://arxiv.org/abs/2508.10975v1) | **6（2+2+2），TRAIN-DATA。** Web 文本复用并非新概念；新增价值是分开比较来源、改写方式与改写者属性，并让重复真实数据对照约束原始知识预算。[作者博客](https://www.datologyai.com/blog/beyondweb)页面写 08-18，原 HTML 的 time 为 09:11:55Z（17:11:55 BJT），正文直接链接同 arXiv ID，自述是同文的 PDF；同一事件，不加机构第二家族、不以这个字段定全球首发时分。必要域：[v1 §4.1](https://arxiv.org/html/2508.10975v1#S4.SS1)常规消融为 1B/20B tokens，固定 10B 来源，真实基线重复原数据；这是条件化设计，不等于所有大规模臂。v1 §3 所谓 7.7×／2.7× 是用到达同一结果的 180B 对 23.2B／66.2B tokens 推出，不是集群墙钟或含改写的端到端净成本。保模型族、基准平均和生成成本反侧；不借窗外 v2。 |
| New #71 [EMLIO 2508.11035v1](https://arxiv.org/abs/2508.11035v1) | **5（2+1+2），先路由 TRAIN-DATA 的训练数据平面。** 把存储随机取样改为存储侧预成批、异步流，把客户端预处理和训练的等待读数与能耗分开；即使局部实验，也会修正只优化读取吞吐的选择。[v1 §5](https://arxiv.org/html/2508.11035v1#S5.SS1)主体是 ResNet-50／VGG-19 的视觉一轮对照，加合成大样本作输入压力；合成 2 MB 样本下单发送流短 RTT 会因序列化反慢于 DALI，增并行是另一个配置。核真实链路 vs 人工 RTT、存储/客户端采样与 CPU/DRAM/GPU 能耗边界、交付顺序和累计成本；摘要峰值不作 LLM 预训练、省全集群能耗或普遍不受距离影响的证据。 |
| New #40 [EVCtrl 2508.10963v1](https://arxiv.org/abs/2508.10963v1) | **6（2+2+2），MULTIMODAL-GENERATIVE-PARADIGMS。** 在 ControlNet 支路而不是无条件整条采样路径，按层与空间条件敏感性刷新局部表示，并在时间复用区间恢复关键步全计算；不同于固定间隔统一更新。必要域：[v1 §§3.2–3.3](https://arxiv.org/html/2508.10963v1#S3.SS2)与 [Table 3](https://arxiv.org/html/2508.10963v1#S4.T3)拆图像/视频、条件符合率和视觉质量，比较控制分支消融与全路代价。完整组 39.2 s／SSIM 0.81、只做时间支路 35.8 s／0.66 是明确反侧。控制特征复用不等整条生成跳步，profile/缓存需要计算和驻留；不签无损、统一倍率或非良性用途。 |

## 仍未覆盖

其余具名材料及 COVERAGE_TAIL 的实际停止点仍由作者处理。本回执没有复核 #66 的 OpenReview 首次公开，也没有替 #20、#78、#223、#322、#360、#367 作充分性或重复裁决。只写独立回执，不动作者日报、Books、索引或 State。
