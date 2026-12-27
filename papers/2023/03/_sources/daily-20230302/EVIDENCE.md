# 2023-03-02 Daily：作者确版证据

仅北京时间 2023-03-01。[当窗发现](DISCOVERY.md)、[独立准入](ADMISSION_COORDINATOR.md)分别核来源与日期。十三条精确 v1 HTML 均实取，正文保留量尺反侧；列表宽度不当审阅量。本页不是非作者回执。

| 确版定位 | 实验作用域与不采用边界 |
| --- | --- |
| [Vid2Seq §3、表 2–3](https://arxiv.org/html/2302.14115v1#S4.SS2) | 伪事件对齐与生成输出的时间 token 两件事；表 2 对同两路输入比较两种预训 loss，表 3 拆定位与字幕。ActivityNet 5.9/5.8 的 S 不支持全部指标同升。不采视频。 |
| [DSSformer §2.5、表 1/3](https://arxiv.org/html/2302.14120v1#S3) | 保留注意力的主方案与去 MHSA 的支线分别看，实测使用双向核、300h/2000h 不混用。§3.1 的 A100 训练不是实时推理验证；双向 FIR/理论阶数与因果服务分开。 |
| [Weighted MLM §2.2、表 1/3–4](https://arxiv.org/html/2302.14225v1#S2.SS2) | WikiText 延训用 V100，动态分支每 batch 维护词权字典。平均 STS 是相关系数，近邻表的词频簇并非理解程度标签，whitening 的全部目标分割不是严格持出。 |
| [Incremental Adapters §3、表 1/3–4](https://arxiv.org/html/2302.14314v1#S4) | 表 3 分开训练参数、总参数及论文报的存储量；逐任务 adapter 仍需共享 AST 与正确任务身份。表 1 频时计算因子不是端到端速度，表 4 保留三任务精度取舍。只用聚合，不取音频。 |
| [Linear Spaces §6 表 1/3](https://arxiv.org/html/2302.14383v1#S6) | 随机初始化编码器仍有高重建/解读值，说明该拟合试验不能独立认证概念语义；实际图像分类有反例。只采用良性组合和汇总。 |
| [CoDraw-iCR §3.2、表 4–5](https://arxiv.org/html/2302.14406v1#S3.SS2) | 发问预测对已知场景时序有限，接收者看到用户文本；两个 AP 的分母相近但任务信息并不对称，不拿一项超越另一项作为一套策略对照。 |
| [SMoA §3 表 1/3](https://arxiv.org/html/2302.14413v1#S3) | 只采用防御性聚合。两阶段的高压力集均值和低域内结果须并列；单 A100 配置前向慢，训练参数小与性能快无同义。表 3 原表头 BERT-base/表注 RoBERTa-base 口径不齐，保「表中 vanilla 基线」而不推其他模型。 |
| [GEMBA §3.2、§4 表 2/4/6](https://arxiv.org/html/2302.14520v1#S4) | 逐系统成对准确和句段 Kendall 口径分开，GPT 评估输入有参考和无参考不混；重试计数真实存在。Ch66 约开篇的按评估对象和逐项声明分责及约 1012 行的粒度说明已覆盖一般结论。 |
| [ICIL §2、§3、§4 表 1/2](https://arxiv.org/html/2302.14691v1#S4.SS1) | 训练任务示范/留出的 119 任务分开，超长样本被筛，部分 instruction-tuned 模型反退。混合任务的平均不能用来声明分类每一项更好。 |
| [AccelTran §III–V 表 II/IV](https://arxiv.org/html/2302.14705v1#S5.T4) | 容量、batch、RRAM/DRAM 与 PE 模拟配置需要绑定；选择稀疏与内存跳读各有代价。Ch49 约 1087–1098 行已经说明模型决定保留数据而 layout/kernel 决定省算省搬。无实芯片实测签字。 |
| [Mask3D §3.1、表 1/3/10](https://arxiv.org/html/2302.14746v1#S4) | 对齐的是同帧配对。相近 backbone 与 ImageNet+ScanNet 数据优先作对照；跨骨干或额外监督不归成单因素。监督信号与部署输入可不同。 |
| [DepthGen §3.3、表 3/4](https://arxiv.org/html/2302.14816v1#S3.SS3) | 填补像素只用于构造带噪状态，损失屏蔽未观测区域；SUD 还增一个不反传的前向。AbsRel 比较不替区间校准或正确性验收，只看公开普通深度任务。 |
| [EvoPrompting §4.2 表 1 和图 5](https://arxiv.org/html/2302.14838v1#S4.T1) | 只读普通排序任务的参数/准确率和候选数统计；表是经筛选的一部分，未隔离等算力，参数数与搜索账分开。不访问或采用代码执行流程、实现、种子或受限任务。 |

外部隔离不补覆盖：Google Pubs 同窗外壳已取，绑定 [精确散列题录](https://web.archive.org/web/20230228170309id_/https://research.google/static/data/publications-b048c9e16b6c4366c0466718c2ef3db93a3fbc91c883eb6a387b89317273a951.json) 归档和原现路径均 404；需要同资产或同窗已可核带日原件。Meta-mapper 的 ICLR 原版公开时钟与稿件缺口不被 DataCite 弥补。Hunyuan 暂停不查。无 Books 写入。
