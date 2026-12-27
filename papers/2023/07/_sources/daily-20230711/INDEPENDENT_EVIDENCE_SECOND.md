# 2023-07-11 Daily：余下首版独立复核

复核者：主协调，非本日作者。窗口仅北京时间 2023-07-10。原榜位置复用同期 [New/Cross 与题材记录](TOPICS.md)，只核以下 15 项 v1 的必要机制、对照和当前 Books 处置，不签五项重要修订、机构侧及整日。

| 原榜与确版 | 证据与边界 |
| --- | --- |
| #173 [Generalization Gap v1](https://arxiv.org/html/2307.03659v1#S5) | Factor World 与真机不是同一资产。§5.1 的固定姿态基线 91.7、换背景 88.9、换相机姿态 45.8，还有桌面材质的另一反例，不推一般因素排序。照明/图像增强及新增真机数据的干预不同；限论文设置，不改通用实机验收。 |
| #195 [INT-FP-QSim v1](https://arxiv.org/html/2307.03712v1#S4) | Q/DQ 是 FP32 模拟，不证明支持指定低位 GPU 快路径；Table VI 的 OPT 1.3B、1024、W4/ABFP64，INT8→E4M3 PPL 12.73→13.04，SmoothQuant 分别 12.26→12.54。不混不同长度/位形。Ch49 已分表示、误差及运行时。 |
| #198 [Polybot v1](https://arxiv.org/html/2307.03719v1#S3) | 受限上层姿态接口与实际分机器人执行异构绑定，普通桌面操作。Table 1 有五示范后迁移对照；Table 2 的三个机器人在 S3/S5 都为零，不拿适配成果替零样本。Table 3/4 blocking 与对比预训分别测试，没有跨任意设备协议承诺。 |
| #206 [LLM Consumer Choice v1](https://arxiv.org/pdf/2307.03744v1#page=22) | 人试同样答复，主干并未被提示高亮重新训练。难题对照/全高亮/仅低置信高亮 26%/58%/53%，普通题相近；文本 token 概率阈值不因此成为真实答准率，也不从回查与耗时证明单一中介机制。 |
| #14 [PreAdD v1](https://arxiv.org/html/2307.03214v1#S4.SS3) | 普通电影情感转移，同模型两条件读出，不接受另外的使用方向。Table 5 PosToNeg 的 .631/.307 伴随 PPL 68.4/53.5、相关性 .253/.298，系数加到 3、4 时命中不再上升，额外前向和 cache 不是免费。无内容真值结论。 |
| #59 [Aligned Joint tSOT v1](https://arxiv.org/html/2307.03354v1#S3.SS2) | §3.2 共同目标是带语言/任务标记的同一序列，训练侧用文本对齐，不是实际传输数据按两路后并。Table 2 意英 18.65/16.41 BLEU、1355/1844 语言延迟；对固定交替 ASR WER 25.20/24.65 反退。不是端到端 serving 计时。 |
| #69 [STG-MTL v1](https://arxiv.org/html/2307.03374v1#S3) | 参考训练轨迹的类置信平均/波动先聚类，再训练各组，推理仍加权多模型。G3 是定义的 100 个二元任务，缺其同图 STL 结果不能补造对比。分组意在限制搜索组合，不直接减少在线路径或验证数据泄漏。 |
| #70 [Semantic-Guided Object Discovery v1](https://arxiv.org/html/2307.03376v1#S4.T5) | Table V 的 CUB IoU 65.7/51.7/77.8 区分 vanilla/普通微调/语义约束微调后同类读出，非任意对象身份或通用分割。小物和遮挡仍有限；不把 PCA 方向解释为模型内真实语义。 |
| #72 [Discourse Relation Comparison v1](https://arxiv.org/html/2307.03378v1#A1.T5) | Table 5 三者准确率 .670/.476/.634，金标、上游实际自动抽取、完整句必须分开；前级覆盖命中是 .912 的另一个分母。保留具体错误传播反例，不能提前从金标优势选部署。 |
| #105 [CCT v1](https://arxiv.org/html/2307.03449v1#S3) | 同架构源/目标模型的样本和类别约束分责；Table IV 5-shot H-score 65.7→68.5→73.3 是指定组合，不是单加类别的统一收益，C→S 67.2→66.8 反侧；不代表无监督发现私有类别。 |
| #114 [Hierarchical Achievement Distillation v1](https://arxiv.org/pdf/2307.03486v1) | §3–5 对普通 Crafter：成就标签预测与运行时读出不是已观察的显式搜索；Table 1 score 21.79 / 15.60 同时容量与训练设置不同，某预训练基线回报 12.7 可高于 12.60。成就、奖励分列，不签通用规划能力。 |
| #134 [Compositional Action Generation v1](https://arxiv.org/html/2307.03538v1#S3) | 合成姿态目标并用冻结视觉先验做对齐，Table 2 的 DR 消融 102.48→90.13、84.80→87.20 限 UESTC-C，HumanAct-C Accuracy 63.6→64.1；预制和指标代理不独证自然运动规律。只核普通动作合成。 |
| #144 [MALIBO v1](https://arxiv.org/html/2307.03565v1#S4) | 历史任务共享采集器加后验探索、目标残差，和复用最优参数是不同动作；Appendix D 的时钟含已存任务耗时并非此次真训练，LFBO+BB 一些 NAS 起点更好，停在已观测 regret 与预算的差异。 |
| #174 [Surprisal Theory v1](https://arxiv.org/html/2307.03667v1#S4) | 11 个语言的回归，surprisal、用熵替换、保 surprisal 再加熵三路不同；mGPT 替换在 6/11 反退，另加在 8/11 gaze 切片为正并不矛盾。比较不同条件困惑度不认证任何语言人类过程或 tokenizer 公平。 |
| #204 [Active Learning v1](https://arxiv.org/html/2307.03741v1#S3.SS4) | K+1 联合训练与候选过滤拆开；Fig.6 过滤对 Random/Entropy 有效、VR 很弱，取消纳入 outliers 的训练仍会影响效果；§4/Fig.8 的 ensemble 用于选样/伪标而非测试时必开。限指定离群组合，不保证开放标注费用。 |

上述首版通过，Books 保持本日主稿的既有覆盖或仅报告。尚未复核的五组确版修订、强信号排除与机构端不能从这份回执继承通过。
