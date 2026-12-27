# 2023-07-11 Daily：首批读回与八项新增独立复核

复核者：主协调，非本日作者。窗口为北京时间 2023-07-10。复用此前 [三项和原榜](INDEPENDENT_FIRST_BATCH.md)；重新核 #203 的 4-bit 限定，另按 [TOPICS](TOPICS.md) 的 New 原榜位置、确版方法、评测/副作用和 Books 决定逐项读。未签其余新增或整日报。

| 原榜、确版 | 实际检查边界 |
| --- | --- |
| #203 [QIGen v1](https://arxiv.org/html/2307.03738v1#S4) | 主稿修正通过。§4 直接说与 llama.cpp q4_0 的吞吐对比限两种 4-bit 格式，不是两种相同编码；Fig.3/Table 2 的 QIGen 自身 3/4-bit 与组大小比较另算，Fig.4 30B 小组 16/32 可比旧 backend 慢。Table 3 的 13B 50,712/16,483 MiB 是生成 128 token 的内存，不改前一批 Books 裁定。 |
| #63 [Contextual Valence Evaluation v1](https://arxiv.org/html/2307.03360v1#S4) | 25/25 词和线性 SVC 是读出方向，不是消除偏差；§5.1 的 399 人评分词 ValNorm 校验不同于 Table 2 的按模板投影差及跨层测量。末尾目标可看到完整上下文的设计适合比较因果可见性，不能从英文固定词句推线上行为、权重机制或全模型排名。 |
| #66 [Distilled Pruning v1](https://arxiv.org/html/2307.03364v1#S3) | §2 的蒸馏集筛 mask 后仍用原训练集重训。Fig.1 的 A4000/CIFAR-10/AlexNet 稀疏点与 50 样本每类限制保持；§3.2 明确不计构造，CIFAR 的约 133 min 另付，低样本数有质量损失。Fig.2 只是固定 mask 下两个训练噪声实例的线性路径，不接受端到端 5 倍、压缩损失普适或部署收益。 |
| #82 [LLMs in Learning on Graphs v1](https://arxiv.org/html/2307.03393v1#S4) | §§3–5 是先构造文字特征/由 GNN 消费拓扑，和直接让 LLM 消费表示/邻居获得标签的不同交付。Table 4 的同 Ogbn-arxiv+GCN，TF-IDF 53s 是 GNN 段；Sentence-BERT 48s 也是 GNN 段，另有 LM 239s，不能读作全链 48/53。整图过长和局部采样不保证保拓扑，不改通用检索论点。 |
| #88 [GCPC v1](https://arxiv.org/html/2307.03406v1#S3) | §3.3 的目标条件掩蔽预测以状态为学习输入，部署用 latent 给策略头；Table 2 的 AntMaze goal 反侧另于 Table 3 固定 p=50 的显式/latent 比较（70.5/76.7，3 seeds）。Table 6 Locomotion 均值低于 DD 的证据保留；只采用离线控制/消费接口，不认证世界模型反事实或线上安全。 |
| #109 [TBGC v1](https://arxiv.org/pdf/2307.03465v1#page=3) | §2.2 的逐任务裁剪后对共享 backbone 的任务梯度做范数重标，等范数不对齐方向。Table 2 77.50/79.82/80.45 是 mAP50/mIoU/Top-1 平均，需要同一竞赛配置；不合并增强方法，不授通用训练收益。 |
| #117 [ITA v1](https://arxiv.org/html/2307.03493v1#S4) | §IV 式 2 的 base-2 变换本身是等式，近似发生在量化、定标、裁剪/移位，不宜称“换 base-2 本身是近似”。逐段 max 与分母重标、倒数重叠及局部分数后读机制通过。0.80V 500MHz 是门级估算，器件 16.9 TOPS/W 与系统 8.46、I-BERT 32bit 的 .35% vs 8bit .46% 不合并。Ch49 已有归一读写、数值表示和目标执行分开，待主稿收窄首句。 |
| #146 [SpawnNet v1](https://arxiv.org/html/2307.03567v1#S3) | §3 多层空间特征用于策略支路，而非只读全局；Table 1 两任务去 dense 59.6/86.7 降 52.5/61.7，去多层反侧分开，并注意全模型两任务一个为 SpawnNet、一个为 SpawnNet+d。App B Table 3 的 57.27/0.27 与 59.17/2.91 是 xArm 本工作点的完整/缓存前向，不代表把缓存制备、不同机器人或通用端到端能力纳入同数。 |
| #160 [GPT4RoI v1](https://arxiv.org/html/2307.03601v1#S3) | §§3.1–3.2 四层 RoIAlign + 全图前缀，不将框坐标文本直接当观察；§4 最终输出监督两阶段具名区分。§5、App A.5 主要是示例及指代/细粒度失配，后 v2 VCR 数字没有转入。显式引用是执行接口，不是语义、像素或关系真值保证。 |

阶段判定：#203 修正读回通过；本批八项均保留，#117 只剩“base-2 变换本身精确、整数实现近似”的一句读回，无需重复本批。其他未知不代签。
