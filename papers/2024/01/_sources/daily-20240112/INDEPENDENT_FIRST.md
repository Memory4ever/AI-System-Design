# 2024-01-12 Daily：非作者首批准入校准

复核者：主对话，非 01-12 报告作者，2026-12-03 北京时间。复读 [同期 CS 原榜](https://web.archive.org/web/20240111050325id_/https://arxiv.org/list/cs/new)：三栏均标 01-11，205 New、28 Cross、190 Replace，共 423 个唯一 ID；下表均为 New 的可定日公告。确版页头的提交日期不作公开日。此处只核准入及必要边界，不代正式证据、Books 决定或整日覆盖。

| 论证对象 | 判断和必要边界 |
| --- | --- |
| N13 [Benchmark Predictability v1](https://arxiv.org/html/2401.04757v1#S4) | 入，深入：跨一个量级的基准汇总预测与同条件单任务预测误差不等；核 11 模型架构、拟合域、外推数据及评测人口，不用平均误差批准具体能力增长。 |
| N24 [Translate-Distill v1](https://arxiv.org/html/2401.04810v1#S3) | 入，必要读译文在哪侧出现、先选 passage 再打分如何监督学生，以及与在线重排比较是否用同候选；教师评分不是真值。 |
| N27 [MoSECroT v1](https://arxiv.org/html/2401.04821v1#S4) | 入，关键反侧是跨语种相对坐标/静态 embedding 的低资源支持既不等同 pretrained multilingual backbone，也不授可换任意模型词表；读 mBERT、最小二乘与 anchor 数的对照。 |
| N33 [Adapting Retrieval Benchmarks v1](https://arxiv.org/html/2401.04842v1#S4) | 入，深入核无判断/有判断两条证据路径，相关段与排名头部只是参考，embedding 相似不等事实与完备性；不复用它为独立质量签字。 |
| N52 [Attendre v1](https://arxiv.org/html/2401.04881v1#S3) | 入，深入：使用已到达的后一段 K/V 回答延迟挂起 query 只适用于允许这种可见性与提交时刻的任务；不是 causal 生成偷看尚未生成的 future token。需要分开 Q 滞留、K/V 淘汰、层数累积提交延迟、预训练模型适配和单 TriviaQA。 |
| N53 [MUCA v1](https://arxiv.org/html/2401.04883v1#S3) | 入，群聊中插话时机、回复受众和内容是不同控制变量；普通协作中实际用户试验和模拟要分开，不以用户模拟签现实群组行为。 |
| N69 [Reasoning Step Length v1](https://arxiv.org/html/2401.04925v1#S4) | 入，只取正误对照和改写/压缩的证据限度；分开长度相关、信息改写和实际正确性。训练或生成预算未配平时不用结论调全局长度。 |
| N91 [HaltingVT v1](https://arxiv.org/html/2401.04975v1#S3) | 入，标准的有限视频识别：motion/glimpser 和层级休眠有各自代价；核匹配 backbone、准确率和真实运行，FLOPs 不是执行时延。 |
| N103 [SimpleFSL v1](https://arxiv.org/html/2401.05010v1#S5) | 原犹豫项应入标准。§5.3.4/Table 6 实际重复比较 Add、Concatenation 和 Attention；加法前仍有学习适配，且差异小不是无条件简单融合更优。只作所测 few-shot 分类的简化反侧，读对照与上游成本即可。 |
| N110 [OTAS v1](https://arxiv.org/html/2401.05031v1#S5) | 入，深入。原台架是 ImageNet-21K 预训练的 ViT-Base 图像分类查询，不是 decoder-only LLM、LLM prompt 缩短或连续 KV 执行；效用、batching、加/并 token 和 SLO 取舍只有有限类比。 |
| N111 [Self-Talk v1](https://arxiv.org/html/2401.05033v1#S4) | 入，标准局部：模拟双角色及筛选生产训练轨迹，分成功率、对话多样性与实际用户或另一独立判别证据，不把同一代理评判或过滤后样本当环境真值。 |
| N187 [AutoAct v1](https://arxiv.org/html/2401.05268v1#S3) | 入，只取限定问答与普通已授权工具。学习分工、轨迹生成和筛选的因子不得与上线权限混同；§3 的两次测试后择正确结果有 oracle 性，等轨迹条数不意味着等采样调用或预算。禁止引申为自动化攻击和真实高影响操作。 |
| N195 [Theory of Mind illusion v1](https://arxiv.org/html/2401.05302v1#S4) | 入，深核评估反证；无关信息/不一致信念扰动是稳健性探针，不证明模型有无真实心智，也不授权移除实际控制回路中的人。 |

代表排除：原榜 N37 的法律场景问答聚焦本领域语料与答复排序，不推迁移机制；N39 是概念诠释，没有可观测的系统变化。`2401.04929` 继续按操作风险排除，不能以该方法充当防御证据。C233 未判定：请作者定点核多语配音是否真的提供独立的数据对齐/质量机制及可定日本窗首次公告。Google 机构回顾只用来指向论文，在有独立可定日制品或机制时才另计；Meta 访谈页不代 FAIR 目录。此前具名 Replace 和未查源保持开放。作者可继续表列 13 项正式审阅，不等覆盖全部结束。
