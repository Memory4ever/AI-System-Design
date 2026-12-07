# 2024-01-03 Daily：第 10–27 项独立证据

复核者：本对话 Codex（非当日 §3/§4 作者）。按当日入口与三合同核本批全部 18 项：七项重要修订与一项防御议题做必要深入核验，十项标准核核心机制、必要对照及适用条件。复算[原榜 02:17:37Z](https://web.archive.org/web/20240102021737id_/https://arxiv.org/list/cs/new)原件 SHA-256 `3bf447b35a148bd8c5e6722ed767ba8132dd3d8b90a090c427f587e2b2ffc04a`，583 个唯一对象；本批精确版本与实际榜位见下。原榜时刻只证明当窗榜已可见，不作精确发表秒。本批支持保留入选，不迁候选日期，见具名纠错。未复核余项、共享章节落地及整日。

| 原序/榜位 | 版本与复核判断 |
| --- | --- |
| 10 / R444 | [v2](https://arxiv.org/html/2305.19533v2#S3.SS3) 已建模波分色散并以附加乘性噪声做系统仿真；[v3 §III-C](https://arxiv.org/html/2305.19533v3#S3.SS3) 明列编码相位漂移和色散合入输出表达，分加性误差与乘性尺度扰动。不是首次把色散计入，局部设计点上的敏感度也不能代实机端到端计量。仅报告。 |
| 11 / R464 | [精确 v1](https://arxiv.org/html/2307.11380v1) 与 [v2 §4.6](https://arxiv.org/html/2307.11380v2#S4.SS6) 区分原英语材料与新增 1,232 个中文来源摘要；中语言实验重新拟合检测模型，另有换成 Llama2-7B 的受控评价，非同一检测器零样本泛化，也不证明个人文本来源。只取聚合防御结论。 |
| 12 / R468 | [v3 §3](https://arxiv.org/html/2308.01719v3#S3) 尚无这组光 Transformer 层间链；[v4 §3](https://arxiv.org/html/2308.01719v4#S3) 逐段明确两域转换与数字激活重复付费。由输出能否留在同域决定成本，引用的设计阈值不是新实测。通用成本判断由现有 owner 承接，本例仅报告。 |
| 13 / R493 | [v2](https://arxiv.org/html/2309.14181v2) 已有概率读出；[v3 A1 Tables 10–11](https://arxiv.org/html/2309.14181v3#A1.T10) 更换同一 InstructBLIP-Flan-T5-XL 的质量词对：KONiQ 的 .288/.289→.334/.362，SPAQ 的 .581/.618→.582/.599（SRCC/PLCC）。后者方向分裂；有限榜头集成不能证明排名不变。仅报告评测读出依赖。 |
| 14 / R500 | [v1 Table 5](https://arxiv.org/html/2310.06594v1#S4.T5) 是 refinement 表；[v2 Table 5](https://arxiv.org/html/2310.06594v2#S4.T5) 改为 MQ 定义消融，明确代理分与 Eval600 排名存在反序，邻表的固定 Q-Former/SPLIT 对照不等全架构迁移。仅报告。 |
| 15 / R502 | [v1](https://arxiv.org/html/2310.09130v1) 已有切分/本地去噪，[v2 §4.4 与附录](https://arxiv.org/html/2310.09130v2#S4.SS4) 追加效用、表示与成本。本稿需拆表号：任务效用 Tables 1–3，防御聚合 AUC Tables 4–6，表示距离 Tables 9–11，计算/通信 Table 12。非部署或实际威胁保证，不采用操作细节。 |
| 16 / R516 | [v1 Table 3](https://arxiv.org/html/2311.03356v1#S4.T3) 同名全量 GLaMM 行是 34.8/26.0/36.8；[v2 Table 3](https://arxiv.org/html/2311.03356v2#S4.T3) 同版子集到全量 test CIDEr/AP50/Recall 37.9→43.5 / 27.2→29.2 / 38.0→40.8，区分版本与 1,000 张人工样本局部消融。仅报告，不推广人标等价成本。 |
| 17 / N37 | [v1 §3、Table 1–2](https://arxiv.org/html/2401.00110v1#S4.T1)：同 25 NFE 的 MSE 32.68 对感知目标 25.89 FID；普通 CFG 的 24.41 为 50 NFE，换至所有 decoder layers 42.42。分训练目标、特征层和运行时前向，不作为 CFG 的通用替代。 |
| 18 / N58 | [v1 §§4–6/Tables 1–4](https://arxiv.org/html/2401.00165v1#S6.T1)：Table 1 AR2 对 AR2+passage sieve 的 NQ R@5 77.9→79.2、TQ 78.2→78.7，MS-pas R@1k 保持 98.6；表题是结合 robust loss 的体系比较，不是 isolate loss。独立损失对照另见 DPR Table 4。不能根据训练候选代理删除线上结果。 |
| 19 / N90 | [v1 §§2–3/表 1、3](https://arxiv.org/html/2401.00254v1#S2.T1)：26.5→30.8 是由 patch 预测聚合的零样本**图像分类**，73.2→77.6 是 ImageNet-1K 线性探测，不叫 patch 级 accuracy。表 3 的 MAE+CLIP/BEiT v2 比较是微调准确率，非部署节省；应在报告注明。 |
| 20 / N161 | [v1 §3/Table 1](https://arxiv.org/html/2401.00437v1#S4.T1)：Topical-Chat 默认与同质批，平均 Spearman .759/.656、.0529/.0537 美元每项；复现 G-Eval .641/.0614。同批上下文是内容变量，不能把相关性变动只归省请求或当绝对校准，旧 API 价格不作当前报价。 |
| 21 / N211 | [v1 §§3–5/表 3 与 13](https://arxiv.org/html/2401.00595v1#S4.T3)：Kendall W 是按任务跨模板排名一致性，LMentry 的其中一项 .271，独立人工模板检查不是全交叉。仅报告比较选型口径，不能将单模型的最优提示代跨提示稳健性。 |
| 22 / N248 | [v1 §§3–5/Table 3/6](https://arxiv.org/html/2401.00690v1#S3.T3) 的 GPT-3.5-turbo 0613 约束均分 80.50/79.33，长度 55、主题 95.1 为不同切片。同协议的约束满足率与多样性/人评一致性分开；仅报告。 |
| 23 / N252 | [v1 方法与 Table 1、6](https://arxiv.org/html/2401.00701v1#Sx4.T1)：ViT-B/16、MSRVTT-1K 两个无星条目的 t2v R@1 为 49.9/50.2、相似度 FLOPs .8k/220.4k；对照不是等质量也不是含全编解码的测时。留粗召回的漏检边界及候选重排分账。 |
| 24 / N265 | [v1 §2/表 1、5](https://arxiv.org/html/2401.00741v1#S3.T5)：7 场景、568 个工具与 382 查询；Vicuna 7B→13B 的现实存在 63.49→51.86、匹配 89.32→93.14。复查[窗内仓库快照](https://web.archive.org/web/20240102022452id_/https://github.com/Junjie-Ye/ToolEyes)的工件统计与论文增量分账，不重复计工具目录发布。仅报告评价，不执行工具。 |
| 25 / N283 | [v1 Tables 1/3](https://arxiv.org/html/2401.00788v1#S4.T3)：7B LoRA 和 P-Tuning 是 12,472,320 与 **50,466,816** 可训练参数。Python 合成 Pass@1 是 **32.01 / 29.39**；21.74 是 LoRA 的代码修复列，不是 P-Tuning 的合成或修复成绩。原比较结论仍属同底座特定任务，不能从步数图得同墙钟；仅取一般代码训练，不纳入安全用途。 |
| 26 / N284 | [v1 Table 2](https://arxiv.org/html/2401.00789v1#S4.T2) 行 3→4 只改 Exo 文字，EgoLearner Ego→Exo 38.7→46.8，而 CharadesEgo 18.3→17.8；同表 3→6 换 loss，后者 18.3→20.8。检索不等字幕生成或具身执行，不外推所有第一/第三视角。 |
| 27 / N285 | [v1 §5/Table 3](https://arxiv.org/html/2401.00793v1#S5.T3)：半诚实实验条件下，BERT Base 的 SecFormer/Puma/MPCFormer 总时间 20.462/69.661/18.617 s；其中 softmax 更快不决定总排名。质量/开销各用原表分母，只作防御聚合，未验证其他威胁、网络或明文部署。 |

以上仅报告项的约束未要求改变现有章节：层间转换、局部 kernel 统计和系统预算的区分由 Ch54 承接；评估指标、代理与留出行为分账由 Ch66 承接；视听读出和训练监督分责由 Ch23–24 承接；负例信号与检索漏召回由 Ch76 承接。实测数值均是相应版本和人口的定点证据，不以本批签整日；§4 须改 Lightening、Split-and-Denoise、DTM 和 Astraios 的上述口径。
