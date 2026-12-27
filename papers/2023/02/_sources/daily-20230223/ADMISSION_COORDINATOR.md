# 2023-02-23 Daily：首批准入独立核查

复核者：本对话协调者（非 02-23 日报作者）；只签首批准入，不签整日终验。目标窗北京时间 02-22，UTC 02-21 16:00 至 02-22 16:00。

- [旧 CS 近端原件](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)是 Mon 20 Feb，不入本窗；同窗 CS/LG/AI、CL 与 export 的空快照不能证明没有当日公告。实际对 [DataCite 本窗三页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-21T16%3A00%3A00Z+TO+2023-02-22T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)及第 4 页复算 300/300/108/0、708 个独立记录，主题筛选而非 708 项正文队列。
- 九条的精确 [v1 记录与原始日期](DISCOVERY.md#首批候选)逐项复读；均在周二 14:00 EST 截止前且上一收件界之后，名义公告最早北京时间 02-22 09:00；同 DOI 为 `arxiv.content/findable`、`registered` UTC 01:50:49～02:04:30。整段同一北京日，不把登记写作官方时分。无同日原榜仍是 Cross/Replace 的来源覆盖缺口，不能把摘要发现冒充历史原榜覆盖。

| 确版 | 准入通过的设计差额与证据边界 |
| --- | --- |
| [Deep Transformers without Shortcuts v1](https://arxiv.org/html/2302.10322v1#S3) | §3 用注意力信号传播/Rank Collapse 推导修改，而不是直接删 skip。§4 的 36 层、WikiText-103、Adam 与 C4 比较分开读，注意理论简化的跨头假设，也不能把不需要 layer norm 与没有 residual 当同一主张。 |
| [MaskedKD v1](https://arxiv.org/html/2302.10494v1#S3) | 学生完整读图再以注意力挑教师所见的 patch，减少的是教师 token 路径；§4 ImageNet-1k DeiT 在给定裁剪比例与同教师选择下才可比，选 mask/学生开销与过裁的反侧保留。 |
| [Dual Pseudo Training v1](https://arxiv.org/html/2302.10586v1#S3) | 半监督分类器先负责伪标，再训练条件生成器与消费合成样本；不是免费把任意生成数据加回训练。作者还将少数有标样本在生成侧按同样规则伪标，须看各阶段人标预算、误差循环和实验数据。 |
| [Calibrating DPMs v1](https://arxiv.org/html/2302.10688v1#S4) | 对冻结 score 的时间相关校准改变生成分布；§4 分开 SDE/ODE 的 likelihood 讨论、界与实现。不可将得分误差界替任意数据上的感知质量实测。 |
| [Hyena Hierarchy v1](https://arxiv.org/html/2302.10866v1#S3) | 数据门控与共享长卷积递推的算子改动，不是标准 Attention 的数值近似。§4 合成关联回忆测试、语言 perplexity 和算子计时是三个独立证据层；不推断现代运行时或全部 context 人口。 |
| [kNN-Adapter v1](https://arxiv.org/html/2302.10879v1#S2) | kNN 检索输出与冻结语言模型分布匹配，插值可学习；基础编码/候选概率可见性、datastore 预计算、测试可用接口均单独收费。是否能从只是输出文本的黑盒得到所需接口必须核，不称模型无权重访问即可任意部署。 |
| [Optical Transformers v1](https://arxiv.org/html/2302.10360v1#S3) | 原型只在特定层采样点积，延伸的模型误差曲线及能耗由模拟或解析账本估计；采纳研究的规模/光子噪声边界，不采模拟成品吞吐、能效承诺。 |
| [LMD v1](https://arxiv.org/html/2302.10326v1#S3) | 使用训练域恢复行为代替单看输出概率；§4 AUROC 为眼下自然分布移位对照，重复生成样本是额外成本，数据/特征距离更换会改变阈值意义，不作攻击分析或通用拒识保证。 |
| [DiagFusion v1](https://arxiv.org/html/2302.10512v1#S5) | 按服务实例归集 trace/log/metric，再用依赖路径定位常规故障；需区分 GAIA 的受控缺陷类别、另外数据集和单模态去除结果。不存在跨 LLM 架构或真实生产通用保证，不用后刊版本补强本窗。 |

核准排除和未决口径：10315 的弱题摘差额不能据此采用通用训练效果；10305 v1 收件在 02-10 11:17:20Z，登记 02-22 01:50:24Z，仅单条日期界跨多天，现无窗内同版原始证据，独立保留，不列确定候选或 Books。Google 自然科学公告是范围外样本而非零发布；FAIR 已取得本窗首屏，但分页落在别日并且不能覆盖旧题录；Newsroom 的手势产品描述无适用的研究设计变化。保留原有机构缺口，不拿衍生搜索结果替代。
