# 2023-07-25：后批独立证据复核

复核者：主协调者（非报告作者）。逐项按 §4 的必要证据和反侧读回，沿用首批五项校准与独立 Ch49 实际写后，不代签日级来源。

- **Momentum / DPM-OT**：[Momentum v1 pp.7–10](https://arxiv.org/pdf/2307.11118v1#page=8) 160 图的幅度实验不是 FID 人口，`β=.8` 一档反侧不能省；[DPM-OT §§3–4](https://arxiv.org/pdf/2307.11308v1#page=5) 的经验样本和显式中间 OT 制备在 NFE 外，维持受测无条件结果而非服务加速。
- **GIST / Tidy Up**：[GIST v1 Tables 2–4](https://arxiv.org/pdf/2307.11315v1#page=6) 五样本 97.88 对 FLYP 97.80、一档 CaFo 86.50 反胜不互换；[Tidy Up v1 Figs.4、7–9](https://arxiv.org/pdf/2307.11319v1#page=4) 的候选不碰撞与视觉排序是两级，只保模拟中的质性观察，不发布执行配方。
- **Count-MORL / Batching**：[Count-MORL §§3–5](https://arxiv.org/pdf/2307.11352v1#page=9) 表式计数的证明不能转给连续环境的分桶近似，随机任务反侧应留；[Batching Fig.2](https://arxiv.org/pdf/2307.11434v1#page=4) GPU 每图焦耳包含待机、最慢响应不是 p99，固定到达间隔和固定次数对照不等连续解码。
- **Strip-MLP / Temporal Error**：[Strip-MLP v1 Tables 5/6/8](https://arxiv.org/pdf/2307.11458v1#page=7) 92.09/91.61 伴算量增加，较小算量但 300/341 img/s 反侧维持；[Temporal Error Thms.3.2/3.3、实验](https://arxiv.org/pdf/2307.11462v1#page=6) 线性时不变假设与 S4 上的速度/跨度观察两类证据，不把训练 ROUGE 当持出检验。
- **KD³ / Split Edge**：[KD³ Tables 1–2](https://arxiv.org/pdf/2307.11469v1#page=6) 的 95.21/94.84 绑定替代人口，原训练数据基线另一权限；[Split Edge v1 §§IV–VI](https://arxiv.org/pdf/2307.11532v1#page=10) 59 层 MNIST、慢端、通信/尾段预算是不同参数，不把设计估计替实边缘集群。
- **ETRIS / R-FAST**：[ETRIS Tables 1/3](https://arxiv.org/pdf/2307.11545v1#page=6) 52.79/53.68 边界和 1.94M 统计范围正确，不能报作全模型量；[R-FAST Table 1](https://arxiv.org/pdf/2307.11617v1#page=12) 确核 703/712 与 1341/2250 不同错分及通信拓扑，单机模拟与断网容错不同。
- **OMIGA / Visual Descriptions**：[OMIGA §4–5](https://arxiv.org/pdf/2307.11620v1#page=8) 的局部值混合与经验覆盖不可分，Ant/Hopper 的有限模拟正反侧都保留；[Visual Descriptions Table 3](https://arxiv.org/pdf/2307.11661v1#page=7) base/new 平均 82.12/74.20 而新 CUB 71.3 仍有反侧，训练权重与 zero-shot 平均分支不能混。
- **Curvature-Aware / Sliced-Wasserstein**：[v1 Tables 1–3](https://arxiv.org/pdf/2307.11684v1#page=6) 的 1.7× 是耗时且各达自己的峰值，主分析裁异常，不能作净速；[Sliced-Wasserstein Thm.1/2](https://arxiv.org/pdf/2307.11714v1#page=9) 前者取步长族的有限时间极限，后者加投影/绝对连续扰动才到广义临界，不共用资格或最优性。
- **BDIA-DDIM v2**：[v1](https://arxiv.org/pdf/2307.10829v1#page=6) 与 [v2 §5.1](https://arxiv.org/pdf/2307.10829v2#page=7) 的同 35 NFE EDM 比较确有 1.82/1.79，另有默认式调整；不知同一权重，不采单因果，浮点不等连续真解或无损还原。
- **多人 WER v2 / SPD v5**：[WER v2 Fig.1c](https://arxiv.org/pdf/2211.16112v2#page=3) MIMO 2/5 及 SURT 条款范围正确，玩具例不是总体准确率；[SPD v5 Tables 3–4](https://arxiv.org/pdf/2302.09738v5#page=10) RegNetX 21.89 优于 Lion 25.53、劣于 SGD 21.629，保有限 epoch 与 baseline 调参，分清新增对照与旧更新机制。
