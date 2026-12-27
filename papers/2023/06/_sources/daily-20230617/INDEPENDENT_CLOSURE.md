# 2023-06-17 独立复核：续批证据、来源与四项换版

复核者：主协调，非当日作者。只处理 [§5](../../17/README.md#5-缺口与下一步) 所剩 #391/#484/#576/#859/#916/#920/#931/#984/#994/#999/#1039，加四个须核的重要修订信号与来源。此前 [五项证据及一处写后](./INDEPENDENT_FIRST_BATCH.md)、[八项续批](./INDEPENDENT_EVIDENCE_SPLIT.md) 原结果按其范围复用。

实际解开[晚抓 HTML](./ARXIV_CS_NEW_20230616153725.html.gz)逐个校验主 Abstract 编号和三段归属。前三项在 New，其余本批在 Replace；公告日为北京 06-16，不把 PDF 的提交时间用作日期。对八项入选修订读取列出的确切父子版本差额，对三个 New 按标准证据深度读必要的机制、实验和限制。

| 项 | 独立证据与 Books 判断 |
| --- | --- |
| #391 [ACP-SGD v1](https://arxiv.org/pdf/2306.08881v1) | §IV-C Hook/Algorithm 1、§V/Figs.6–7/Table III 对上：只通信交替更新的一因子、另一因子按前一步复用，并维护误差残差。BERT-Large 的 2307/392/516/245 ms 是四种单步路径，在同表 ResNet50 的两个 Power-SGD 均退步；收敛与消融是 4 卡跑 CIFAR10 的 VGG16/ResNet18，不支持到同 BERT 质量的倍率。仅报告；Ch36「通信压缩必须把编解码写进 Critical Path」已区分数值更新、重叠与全费。 |
| #484 [COSA v1](https://arxiv.org/html/2306.09085v1#S4) | §3、§4.3 Tables 6–7 明确 random 独立图文配对及同序监督，DiDeMo 的 copy/shuffle 为 43.5/50.9 对默认 54.8，而 MSRVTT shuffle 44.7 高于默认 43.5；更换各训练 objective 又能改排序。不是自然连续帧或时间推理证明。仅报告；Ch23「时间、空间与 provenance 必须进入状态」已区分真实采样时钟与表示序号。 |
| #576 [Teacher Explanations v1](https://arxiv.org/html/2306.09299v1#S4.SS2) | §3/§4.2 Fig.5(a) 的学生置信差由带/不带介入的模拟产生；采用真标签的 StrategyQA 小老师到大学生实验，20% 介入 68→70；不带真标签是 Fig.5(b) 的另一对模型。后者的教师代理也不能给第一组口径背书。仅报告；Ch81 工作流分开实际效果验证与调用成本，介入份额不代 token、预先模拟或上线预算。 |
| #859 [父 v1](https://arxiv.org/pdf/2301.12507v1) → [子 v2](https://arxiv.org/pdf/2301.12507v2) | 新 App. B S5/S6：300 条轨迹的报告总体 7.2% 对 54.8%，书本行 0.30 对 0.11 反向；S5 的候选缺类和 S6 类别样本是不同统计。新 App. C S7 固定提示、五类玩具换色，aligned 0.91→0.92，arbitrary 0.71→0.70，仅 VLM 重标。仅报告，Ch26 区分标签/观测与低层控制和真实结果。 |
| #916 [父 v1](https://arxiv.org/html/2303.16199v1#S3) → [子 v2](https://arxiv.org/html/2303.16199v2#S4.SS4) | 父版独立门控及零起点已有；子版实际增 §4.4 Tables 7/8 与 Appendix B。RoBERTa-large SQuAD 2.0 测得复跑 PT2/Zero-init/Full F1 84.7/87.2/89.4，外部 PT2 非同一复跑；CoNLL 有反例。只报告局部迁移边界，Ch30「起点继承与训练后的保持不是一回事」不改。 |
| #920 [父 v1](https://arxiv.org/pdf/2303.17951v1) → [子 v2](https://arxiv.org/pdf/2303.17951v2) | 父版 §3.2 确有大型网络跨设备 FP32 的推测，v2 §3.3 只留位宽不明和 Hopper 提供选项。**两版实际门数柱图均 Fig.3**，Fig.1 是加速器示意；v2 的段内指称 Fig.1 不应代替图标题。53% 是 FP8-E4→FP16 对 INT8 的门数估算（FP32 档另计），不当 chip 速度、能耗、格式统一结论。仅报告，Ch49 仍要按实际 kernel/精度路径回归。 |
| #931 [父 v2](https://arxiv.org/pdf/2304.04370v2) → [子 v3](https://arxiv.org/pdf/2304.04370v3) | 父版的任务反馈和非线性任务组织不重收。v3 §5.5/Table 2 的 normal 图文/文本任务以工具描述包对名字，GPT-3.5-turbo overall 0.0702→0.1907，Vicuna BERTScore 0.0603→0.0267。输入输出描述不是一个隔离实验变量；不据此推广可执行性。仅报告，Ch78 已区分提案、schema/permission 与执行回执。 |
| #984 [父 v1](https://arxiv.org/html/2305.11627v1) → [子 v2](https://arxiv.org/html/2305.11627v2#A3.SS1) | 依赖组不是后版增加。v2 Table 9 的 20% LLaMA-7B 一阶 local/global：均分 56.69/56.49、WT2 PPL 19.09/20.84、PTB 34.21/32.86；Table 10 的逐步恢复与原 Figure 5 区分，有反退并非普适最优停点。仅报告，Ch49 使用独立形状合法、质量及部署 profile，不该由同剪枝率代理。 |
| #994 [父 v1](https://arxiv.org/pdf/2305.15023v1) → [子 v2](https://arxiv.org/pdf/2305.15023v2) | 同页 Eq.6 先算 `XWu`，在输入宽 `d` 不等于瓶颈宽 `dh` 时不合矩阵维度；新式先乘 `Wd`，激活后乘 `Wu`，得到 `n×c`。两版文字行都将首 bias 名误印为 `Wd`，应以 Eq.6 的 `bd` 和形状解释，不据此断言原运行结果有误或已重训。仅报告，Ch23 projector 接口已有形状/消费者分责。 |
| #999 [父 v2](https://arxiv.org/pdf/2305.16264v2) → [子 v3](https://arxiv.org/pdf/2305.16264v3) | 附录 W 更正 OSCAR 与平滑说明，App. P/Figs.19–20 的 90% Python 配比在这组 Python loss 最低而 C4 loss 最高；用于比较数据筛选的 held-out 未同法过滤，不能由跨分布 loss 排名推出真实任务增益。仅报告；Ch27 去重章节已有优化权重与目标分布分账。 |
| #1039 [父 v2](https://arxiv.org/pdf/2306.04757v2) → [子 v3](https://arxiv.org/pdf/2306.04757v3) | Table 5 子版新显式列每项相对基座差，而非新跑原绝对分。Flan-Alpaca +24.0 均值 / BBH −7.0；Mosaic-Chat +3.3 均值 / DROP −7.4。仅报告；Ch66 生产对照示例已明确不能以均值冲销关键切片。 |

## 排除、评价口径与来源抽检

- #857 [v3](https://arxiv.org/pdf/2301.11660v3)→[v4](https://arxiv.org/pdf/2301.11660v4)：PDF 文本词表对读与结果段定点，变化只支持署名/机构/通讯与排版，近/远 OOD 切片非后版新增。#969 [v1](https://arxiv.org/pdf/2305.06500v1)→[v2](https://arxiv.org/pdf/2305.06500v2)：两版原 Q-Former 指令输入与各 13 个数据集及 GQA 48.4/45.9 均已对上，补初始化/模板不改机制。#1059 [v1](https://arxiv.org/pdf/2306.06770v1)→[v2](https://arxiv.org/pdf/2306.06770v2)：直接对精确 PDF 的提取文本收紧空白，只有首屏版号、日期改变；不把文本等同于图像字节相同。三项维持修订排除。
- #860 [BLIP-2 v2 Table 4](https://arxiv.org/html/2301.12597v2#S4.T4)→[v3](https://arxiv.org/html/2301.12597v3#S4.T4) 对读 HTML 并由两份 PDF 核表头：同一组数值（例 OPT6.7B 82.19/82.30）由 val / test-dev 重标为 test-dev / test-std；[PMLR 正式版 Table 4](https://proceedings.mlr.press/v202/li23q/li23q.pdf#page=7) 又与 v2 的表头一致。Table 2 零样本及 §5 few-shot 无改善不是后版新增，Table 4 也不证实新跑。把此列视为真实评价人口冲突而非样式；两种表头均不入正面证据或 Books。若作者/发布方交付精确模型的原始评测 split 与 scoreboard 或带对应表版本的勘误，仅重开这项。
- 按来源抽检：独立解析 [OpenAI RSS](https://openai.com/news/rss.xml) 1,481 条，无窗内发布，实际近邻 06-13 07Z、06-28 07Z；不等于目录外不存在研究。[DeepMind 的 06-16 具名原文](https://deepmind.google/blog/youtube-enhancing-the-user-experience/) 是应用汇总，未给相关新模型机制或上线时刻；[Google 月目录](https://research.google/blog/2023/06/) 是按月 Blog 切片。重查 [Seed 同源 2023 英文第二页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=10) 的一个实体、total=11、has_more=false，日期 2023-02-20，与作者两页收止吻合，未声称完整机构目录。其它机构外部保留沿用 [SOURCES](./SOURCES.md#机构收止与重开) 的原件及恢复条件，不以分支空/目录壳说零命中。腾讯保持暂停。
- 原榜用 3 个同序捕获固定 612/83/394，核了具名编号、分类补集分母的停止原则，以及按范围、新条目和父子版拆分的证据。复用此前两个明显范围外/无增量样本；本回执新增四个父子版排除（其中 #860 定点隔离）及一个机构应用原文。不重读 1,089 份正文、未声明独立全量过全机构/全领域来源。唯一 Books 改动 DeAR 仍以[已有实际写后](./INDEPENDENT_FIRST_BATCH.md#写后复核通过)为准。
