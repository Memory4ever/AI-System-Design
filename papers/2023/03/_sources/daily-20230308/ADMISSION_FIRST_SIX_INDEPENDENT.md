# 2023-03-08 Daily 首六项独立准入

复核者：Laplace（非作者）。结论：下列六项可以进入证据审阅，须保持各项限定；不是标准证据、Books 或整日 §6 验收。

## 日期与证据范围

- 窗口：北京时间 2023-03-07，UTC `[2023-03-06T16:00:00Z, 2023-03-07T16:00:00Z)`。独立重取 [同期 arXiv 全 CS 原始回放](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new)，HTTP 200、1,790,408 bytes；三段标题均为 `Tue, 7 Mar 23`，六项均在 New 段，逐条核对榜号、身份及完整题摘。原始回放 SHA-256 `a7e422f5ff7f87c2462a99cf47ecd940f69ce3c5c148626be27cb97a85b6b9ed`，与 DISCOVERY 所引作者实际缓存相同。以榜面公告日锚定 arXiv 事件，不把捕获时间、提交时间或 arXiv v1 等同于全球首公开。
- 六份下链接均为本次实际取得的 arXiv 精确 v1 HTML（HTTP 200）；临时原件在 `/tmp/asd-march08-audit/`。只核表中影响准入的原文，不取图像/音频媒体或受限操作材料。

| 榜号与精确版 | 独立裁定及作者审阅边界 |
| --- | --- |
| #76 [Fast Training-Free Compression for ViTs](https://arxiv.org/html/2303.02331v1) | 准入。§3.1–3.3、§4.1/4.3 Fig. 5、Table 2：在 off-the-shelf ViT 上先保早层稠密，再以局部/全局合并换吞吐，原文另有 DFE-only 与 ToMe 的曲线。免重训适用于该部署实验；§3.2 的 SAM 权重是经训练的模型，须与 off-the-shelf 路线分开报告，不能把 SAM 优势计作免费。MACs/FLOPs 与 RTX A6000、固定 batch 32、50 次平均的吞吐须分列，不是任意 batch 的端到端延时。 |
| #88 [MetaGrad](https://arxiv.org/html/2303.02347v1#S4.SS1) | 准入。§4.1 Fig. 1、§5.1–5.3 Tables 1/3：延后一迭代的权重更新让主任务损失训练梯度超网络，量化器仍有反传得到的全精度梯度输入；不是普通推理 QAT，也不等同误差反馈 residual。INT4 数字是 CIFAR-10/CNN Top-1 对照，超网络额外状态、全精度中间量和真正的整数核/端到端速度不能由此消去或推出。 |
| #128 [Calibrating Transformers via Sparse Gaussian Processes](https://arxiv.org/html/2303.02444v1#S3.SS3) | 准入。§3.1–3.4：以有效对称核重写 attention 的输出不确定性，解耦方案对每头共享全局 inducing keys 来估协方差，保留随输入变化的 keys 用于均值构造。§4.1–4.3 区分 IID 校准、OOD 预测与检测，同时看准确性等质量；如 CoLA OOD 上某些对照校准误差更低但预测更差。不得把单模型与集成预算混用、把 ECE 改善称为安全保证，或只写稀疏近似名字不交代实际 inducing/采样开销。 |
| #151 [Outline First, Details Later](https://arxiv.org/html/2303.02490v1#S6.SS2) | 准入。§§3–5 的 Gaussian-like 模式理论与轨迹观察，§6.2 的同尺度定点扰动比较：相同方向和幅度下时点有关，在同一时点轨迹 PC 与 Gaussian-noise 方向也并不等价。定量几何可找 App. B/Table 2，不能把维度或不同特征出现顺序推广为任意求解器、数据或模型的定律；单独的“早扰动改变高层特征”已有 Ho 等先例，增量是理论和分方向/时点的证据，不是首次发现这一观感。 |
| #159 [Prismer](https://arxiv.org/html/2303.02506v1#S3.SS3) | 准入。§3.1–3.4：采用预训练冻结专家，Experts Resampler 将可变专家输入归并成定宽表示，固定的是下游 attention 对专家数的 token 预算，不是专家前向的总成本。§5.1 Fig. 5 有增加专家的收益平台、受损深度标签和噪声对照，不能外推随意替换或推理期缺专家均无损。§4.3/Table 3 与成本附表按任务/规模、冻结与可训练权重区分；本阶段数据不能抵销专家预训练或推理。 |
| #174 [Pre-Trained Model Reuse in the Hugging Face Registry](https://arxiv.org/html/2303.02552v1#S6.SS2) | 准入，限防御性治理及被动测量。§IV-A、§VI-B/Table I 把来源能否追溯、训练能否复现、目标环境能否移植分开；§VII 缺属性/偏差与 Fig. 7 的可解析文档覆盖使三者不等同于“可下载”。12 名自选生态内访谈不是普遍比例，缺字段不直接证明无法复现；实测和声明差异只写匹配任务与样本，不能把三种属性称为统计独立性或新执行机制。未审阅和不采用攻击相关章节。 |

## 代表性排除抽检

- 范围：#121 牙冠局部应用、#182 对流扩散有限元误差，原榜标题足以判定不属于模型或系统主线。机制门槛：重读 #17/#122/#317/#322 的原榜完整题摘。#17 的 MetaQA 全对未拆开数据模板与逻辑执行贡献；#122 优化无监督词边界超参数，评的是分词 F1，不给模型 tokenizer 的质量/成本对照；#317 是统一普通 ICL 组件、摘要未证实新评价约束；#322 摘要给普通图表工具编排，未给可靠执行增量。与 DISCOVERY 处置一致。没有展开受限原件。
- 边界：未检查后九项、xCodeEval、早稿匹配、Replace 或机构全覆盖；这些不因本附件而通过。Books owner、是否已有覆盖及后续实物均未批准。
