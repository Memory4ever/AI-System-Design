# 2024-01-12 Daily：首批独立证据与 Attendre 写后复核

复核者：本对话主协调者，非本日报与书稿改动作者。北京时间 2024-01-11，日期和版本复用[批准入](INDEPENDENT_FIRST.md)，对照实际报告 §3–4 与精确源，以下不代替续批和整日报验收。

| 对象 | 实际证据及 Books 边界 |
| --- | --- |
| N13 [Benchmark Predictability v1](https://arxiv.org/html/2401.04757v1#S3) | 右端逐步留出、至少十点、最多 70%，以及异质模型的估计 compute 不是实测。聚合 BBH 与单 BIG-Bench 的 6/18 个百分点属不同样本集合，不能从差额推某个因果。Ch7 的任务外推留出已覆盖，不另写。 |
| N24 [Translate-Distill v1](https://arxiv.org/html/2401.04810v1#S5.T3) | 表 3 的两种教师输入 nDCG@20 .469/.453 与表 5 波斯语 .501/.469 的检索人口不同；离线译、选段、语义评分和在线工作分账。Ch76 的匹配/检索/重排费用分责无需改，报告通过。 |
| N27 [MoSECroT v1](https://arxiv.org/html/2401.04821v1#S5) | 目标语静态空间与并行词锚是前提；Taxi1500 Sakha 不及 LR，德语锚数与微调结果不单调。证据不等替换一个任意词表或从零学语义；报告通过。 |
| N33 [Adapting Retrieval Benchmarks v1](https://arxiv.org/html/2401.04842v1#S5.F4) | 同一 passage 去除、生成点只在相似度轴、无标注时 top passage 代理，均与作者原文一致；不是有标签 nDCG 的复算或生成答案正确性证明。Ch66 的参考身份及独立支持条件已覆盖。 |
| N52 [Attendre v1](https://arxiv.org/html/2401.04881v1#S3.SS2) | §§3.1–3.3、Table 3/5 实核 Q FIFO 和 K/V 可见性分开。PaLM 2-S 同 K/V 2048 的 51.62/69.38 配不同 Q 容量；FLAN-T5 的 8192 encoder-output memory 另计。现有“事后 query 查旧 K/V”与“已到 query 等合法新输入”原理不同，见下方实际写后。 |
| N53 [MUCA v1](https://arxiv.org/html/2401.04883v1#S4.T1) | 场景层的主题生成、对话分析、仲裁不等真实群聊普适性。Table 1 对应小组 4.375→7.25 与效能相同的区分有效；空间有限且非逐组件消融。报告通过。 |
| N69 [Reasoning Step Length v1](https://arxiv.org/html/2401.04925v1#S4.T5) | Table 5 的 65.8/78.8/75.2 对应示范步骤与改写条件，不是目标答案 token 长度的控制。不能由分数证明轨迹忠实或普适增加步数。报告通过。 |
| N91 [HaltingVT v1](https://arxiv.org/html/2401.04975v1#S4.T1) | 早期空间筛选与分层停止不同；Mini-Kinetics Top-1/GFLOPs 71.5/31.8、71.0/14.9、71.6/14.1 是同表消融。视觉算量不等动态 kernel 时延、更不等 LLM throughput；报告通过。 |
| N103 [SimpleFSL v1](https://arxiv.org/html/2401.05010v1#S5.T6) | Table 6 比同体系三种融合，75.27/75.28/74.42 属 1-shot，不含替代基础特征提取或跨域部署测试；不得称统计等价。仅报告。 |
| N110 [OTAS v1](https://arxiv.org/html/2401.05031v1#S5.F13) | RTX 4080 上的视觉分类正确且及时才算成功；合成 85.54% 与重聚合 Azure 75.58% 是不同请求轨迹。不是原 Azure 应用内容，不推到 LLM 持续批处理或通用 SLO。参照 Ch56 的指标，历史实例不改书。 |
| N111 [Self-Talk v1](https://arxiv.org/html/2401.05033v1#S4.T1) | Table 1 无筛、保 5%、更紧的 1% 的方向不同；任务自动指标与小规模人评是两份证据，不替真实客户会话。报告通过。 |
| N187 [AutoAct v1](https://arxiv.org/html/2401.05268v1#S2.T2) | 普通问答聚合的 13B 与 7B 对 FireAct 方向有反侧；两次试验按真值择取、Reflexion 自己的标签协议，不误作线上 Pass@1；不得移用到不安全执行。仅报告。 |
| N195 [Theory of Mind v1](https://arxiv.org/html/2401.05302v1#S4) | 25 人 pilot 与 100 正式人口、五合成域及同题十次的温度控制不能混。只采用问答探针的条件敏感性，不从失败证明模型一般没有心智、不授权免除人控。Ch66 变体/人口条件已覆盖。 |

## Attendre 实际写后

读取 [Ch22 新增衔接](../../../../../books/part-02-model/22-long-context.md#L360) 及其上下两个原段。新增位置在原双可见性段后、Context Anchor 前，未覆盖前者的流式读取模式；明示早到 Q 只读已到、仍保留且任务允许的 K/V，不改变已提交的输出，分别保留两池、逐层等待与 flush，给立即局部或等全输入两种回退。正文未搬数值，未扩大到因果 decode，稳定 owner 为 `MODEL-LONG-CONTEXT`。实际写后通过，释放此位置。
