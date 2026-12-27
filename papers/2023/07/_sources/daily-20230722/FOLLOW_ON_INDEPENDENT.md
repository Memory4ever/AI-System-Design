# 2023-07-22 Daily：后批独立证据核验

复核者：主协调者（非本日报作者）。范围为 §4 从 Look Before You Leap 到 Understanding Uncertainty Sampling 的具体证据命题；复用首批校准和 Ch23 独立写后，不以此代整日来源验收。

| 条目 | 定点核验和处置 |
| --- | --- |
| Look Before You Leap | [v1 §5、Table 4](https://arxiv.org/html/2307.10236v1#S5) 的 LLaMA/WMT 行可对 -0.837 与 -0.166；量是相关而不是校准，采样另计生成量。仅报告。 |
| Thrust | [v1 §3](https://arxiv.org/html/2307.10442v1#S3) 的 25%/50%/75% 以 200 个支持例分数的分位点设阈值，**不是强制每一测试集合恰补这么多实例**，更不是测量时间；建议 §4 改为名义资源档并说明阈值。 |
| Invalid Logic | [v1 §2.4、§3 Figs.2–4](https://arxiv.org/html/2307.10573v1#S3) 只在 Codex 比较给定示例协议；应答率不是逻辑度量。未由单一基座的平均结果概括其他模型。 |
| PASTA | [v1 §3–4](https://arxiv.org/html/2307.10936v1#S4) 分量 token 和整模态对比与 Brax 下游组分开；遮挡、动力学变化不能互替，不推出物理机器人稳健。 |
| Factual Knowledge Boundary | [v1 §3.3、Tables 2–3](https://arxiv.org/html/2307.11019v1#S3) 的无检索基线、自我判断与带文档实验职责不同，错误取自文档的个例不认证所有检索证据。只取答前外援分责。 |
| Embroid | [v1 §4–6、Table 1](https://arxiv.org/html/2307.11031v1#S6) GPT-3.5 的 80.6% 胜场、+4.9 F1 点不是相同指标，工作点为平衡二分类，需邻域支持和索引费用。 |
| Zero-shot ASR | [v1 Table 1](https://arxiv.org/html/2307.10274v1#S4.T1) 行列确认 text-only 有/无提示 GigaSpeech-Test 17.04/11.70、Earnings-22 22.93/16.69；二者都是长音频而且有提示更差。短音频和音文训练行正反不同；建议 §4 点明长音频反退，不要以“领域收益”暗示这两列改善。 |
| Transducer | [v1 §4、Table 2](https://arxiv.org/html/2307.10975v1#S4) 3.55→3.16 及相对发射时间 −49 ms 同一流式行；2.67 来自另一个非流式条件，8 V100 的单轮训练约 2.5→20+ 小时。均非服务端到端墙时。 |
| Outlines v2 | [v2 §4.2](https://arxiv.org/html/2307.09702v2#S4.SS2) 对比 v1，跨词法终结符 token 必须考察连续 parser 状态，不能按局部次序接受。无新完整 CFG 延迟实证，Ch51 已有语法状态与静/动态掩码分责。 |
| BoxDiff | [v1 Table 1/Fig.6](https://arxiv.org/html/2307.10816v1#S4) 核 AP 22.3/T2I 0.3513 与 AP 24.8/T2I 0.3489 异向，均为评价代理，不能作布局硬约束或未披预算。 |
| BDIA | [v1 §3.3、Fig.1、Table 1](https://arxiv.org/html/2307.10829v1#S3.SS3) 的反向关系依赖相邻状态和离散式；97/100 NFE 同图往返预算不同，14.38/11.14 是另一个固定 10 NFE 的取样 FID，不能作像素恢复结论。 |
| Captioning | [v1 Table 1](https://arxiv.org/html/2307.10350v1#S4) 的 119.7 CIDEr 行对应 ImageNet .227/Flickr .549，较低 CIDEr 80.6 对应 .281/.507，方向因消费者而不同。已批准的 Ch23 只写此检验职责，不写模型普胜。 |
| AdjointDPM | [v1 §§3.1–3.3、Table 1](https://arxiv.org/html/2307.10711v1#S3) 不存中间状态有重积分代价；9.50/4.36 来自 CIFAR-10 十次函数求值的 FID 对照，不是梯度精确/回传时间证据。仅采用普通生成证据。 |
| OBJECT 3DIT | [v1 §5、Table 1](https://arxiv.org/html/2307.11073v1#S5) 表中选最好结果，未见对象移动的 PSNR 15.200 优但 SSIM .292 有反退；照明和几何任务的评价协议不同。 |
| VVT v2 | [v2 §V、表 VII/VIII](https://arxiv.org/html/2206.10552v2#S5) 的 512 边长、batch 16 行 OOM/16.1 GB，并非所有比较都省；GCNet 9.1、Performer 13.0。只收此次新增对照。 |
| 声学通道稀疏 v2 | [v2 Table 3](https://arxiv.org/html/2210.15960v2#S4) VGG 0.979、0.922、0.885、0.687 是同一栏目下不同变体；相关性不等准确率硬约束。不能按新代理直接断言设备速度。 |
| Sabiá v3 | [v3 §5.4/Table 4](https://arxiv.org/html/2304.07880v3#S5.SS4) 的 PIQA/HellaSwag 下滑与 ARC-e 上升确实同在，原葡语继续预训在先，不重复收。 |
| ViTPose++ v2 | [v2 Fig.3/Table III](https://arxiv.org/html/2212.04246v2#S4) 四头部变体 AP 75.8/75.6/75.5/75.4；区别于多任务 FFN，不能把固定随机、去掉变换和普适头部冗余混在一起。 |
| Vesper | [v1 Table VI](https://arxiv.org/html/2307.10757v1#S5) 确认同 Vesper-4 的 MELD 随机 .506/.445，情感引导 .501/.457（WA/WF1）；这是不同指标异向，不从参数推墙时。 |
| MASR | [v1 Tables 1/3](https://arxiv.org/html/2307.10982v1#S4) 核 w2v-BERT 78.0→83.4 为语言识别；BEST-RQ 转录平均 7.6 不变但有语言退步。不能跨骨干及任务组合出净提升。 |
| Sharpness | [v1 §§3–5](https://arxiv.org/html/2307.11007v1#S5) 确认 Table 1/Thm.5.1 的简化归一化分支“存在不泛化的最平解”与所测 1-SAM 找到泛化解并存；两层构造不推 Transformer。 |
| Textless speech metric v2 | [v2 §5.2.2/Table 2](https://arxiv.org/html/2210.11835v2#S5.SS2.SSS2) test Pearson 0.976/0.805 为对文本量尺的相关（直接/先 ASR），不是医疗或开放域生成评价、也不是人评。 |
| USNRT v2 | [v2 Tables V–VI](https://arxiv.org/html/2212.12658v2) Conditional 行末 9.61 与 Deep Ensemble 3.53 不支持“模型集成均胜”，和 ECE/TCE 的评价要分账，维持当前数据界。 |
| Uncertainty Sampling v3 | [v3 §5.3/Figs.12–14](https://arxiv.org/html/2307.02719v3#S5.SS3) 30 次 80/20 切分，Waveform/另两数据的收益方向不同；主动/均匀的工作点不是新理论或普遍保证，仅收当前新增比较。 |

Title/abstract、查漏与早源另见当天原始停止记录。个别建议属于正文表述更正，非整篇正文扩看；无需重新读 24 条无关附件。
