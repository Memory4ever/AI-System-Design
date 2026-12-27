# 2023-06-07：具名补查的独立证据复核

复核者：本轮主协调对话，非具名候选的研究、§§3–4 或 Books 正文作者。固定北京 06-06；只补读已有独立回执未签的具名候选，不重复已审的源或书稿。以 [13:05:59Z 的原榜回放](https://web.archive.org/web/20230606130559id_/https://arxiv.org/list/cs/new)复算为 1,183 个连续且唯一的 ID，指纹与 [此前独立复核](INCREMENT_REVIEW.md#原榜及归属)一致；逐锚核 [补查首批与余项](DISCOVERY.md#首批具名续稿)20 个 ID、New/Replace 分段和版本。按官方原榜确认公告日，未变更任何原候选日期。复核止于原榜的具名命中、终止条件和 [分层排除](SOURCE_SCOPE_REVIEW.md#已核排除)，不宣称 1,183 项均重新阅读或机构所有档案齐全。

| 当前入选的确版 | 复核证据和采用限制 |
| --- | --- |
| [#57 CWM](https://arxiv.org/html/2306.01828v1#S3) | Figs. 5–7 的两种改变分别在前帧打标和后帧放置假设位置，不是同一个干预变量。图示不把预测的共动当控制结果；Ch25 实际写后单独通过。 |
| [#149 Caching/Multiplexing](https://arxiv.org/pdf/2306.02003v1#page=9) | Table 1 逐列核 4.76 LEC+selector 与 4.09 LEC+cascade，原件用累计 FLOP 代价而非尾延迟。静态请求/路径条件与真实排队分开；Ch62 实际写后单独通过。 |
| [#535 COMET](https://arxiv.org/html/2306.02824v1#S3) | Prop. 3.1 与 Appendix B 的证明假设每树输出 one-hot；Appendix D 的 Books FLOPs 表也有低于 COMET 的基线。不能将不同专家数当实际设备发射数；Ch21 实际写后单独通过。 |
| [#938 LUMEN](https://arxiv.org/html/2301.10448v2#A2) | [v1](https://arxiv.org/pdf/2301.10448v1)已有实时 encoder/预编码混合，不重收。v2 Appendix B 的推理测量明确为 MQA，作者主实验当时没有 MQA checkpoint，不能合并横轴；Ch76 实际写后单独通过。 |
| [#1019 Memory Optimizations](https://arxiv.org/html/2303.14633v2#S4.SS4) | v1 Fig. 11 的 V100 卡数对照已存在；v2 §4.4 在同 TP 设置下给出 6.7B/单节点 A100 的 GC 单步贵于八卡 Exact。不是达到指定质量的金额；Ch36 实际写后单独通过。 |
| [#1091 Token-wise Decomposition](https://arxiv.org/html/2305.10614v2#S6) | [v1 Table 3](https://arxiv.org/pdf/2305.10614v1#page=8)已有两种代词反例（26.55/36.80 和 23.29/36.45），新版增加 LayerNorm 的分解及投影口径，不把同表伪装成新实验；Ch66 已有具体覆盖。 |
| [#13 Training Priors](https://arxiv.org/pdf/2306.01755v1#page=7) | Table 3 的 default 词序对为 +0.25/-0.40，不能套到反向或原语料无该关系的子集；相关系数并非训练数据干预。仅报告。 |
| [#80 VisualGPTScore](https://arxiv.org/html/2306.01879v1#S5) | Table 2 左右两部分不是同一指标；点读 27→33、9.6→19.8 是 Text Score，三张空噪声图只是文本边缘估计。实际 Ch66 不是把它当 Group Score 或一般无偏估计。 |
| [#172 QMF](https://arxiv.org/html/2306.02050v1#S3) | Thms. 1–2 用平均权重一致和损失协方差条件比较界，不能推出实际风险处处下降；Table 1 在干净和方差 10 的排序翻转，不剥离其他融合设置。仅报告。 |
| [#178 ODE/SDE](https://arxiv.org/html/2306.02063v1#S3) | Props. 3.4–3.5 的中段、末段扰动不混，§4 的小任务不支撑普遍排序。实际 Ch24 保强凸/小扰动等适用前提，未写一律早加大噪声。 |
| [#295 SWEET](https://arxiv.org/pdf/2306.02307v1#page=4) | Table 1 的 BASE 首头 57.3→60.9 与末头 78.7→77.4 两面都在；§4 共享前向、只改深头梯度回传范围。实际 Ch17 保留执行成本不等层数。 |
| [#484 TT-GPT](https://arxiv.org/html/2306.02697v1#S3) | 原 Tables 1–3 的 48.7/48.37 GB 全模型信号传播，与同层 1008/192 的表头 Mb、23.6/17.5 ms 不互相推导；Table 4 的 PPL 反侧保留。仅报告。 |
| [#556 Middle training](https://arxiv.org/html/2306.02867v1#S3) | Table 4同一蒸馏与 32 负例格分别复算 Dense 39.2/37.4 和 SPLADE 的 BEIR 40.6/45.7；短文档截断影响后者，且后者不是 Dense 的反测试。仅报告。 |
| [#559 Scientific Debt](https://arxiv.org/pdf/2306.02870v1#page=7) | §§3–4 的选定 GLUE：78.0/76.8 是更可比的重跑，75.9 是两模型输出集成，不同配置的性能差不等同目标函数的独立贡献。仅报告。 |
| [#561 DecompX](https://arxiv.org/pdf/2306.02873v1#page=7) | Table 1 的 SST2 0.627/0.340 是按比例遮盖后的 AOPC；预测保持用另一个干预，非部署中的因果证明。Ch66 已有覆盖。 |
| [#575 SelfEvolve](https://arxiv.org/pdf/2306.02907v1#page=6) | 同 DS-1000 Table 1 行的 greedy pass@1 49.30/50.60/57.10 比较只覆盖普通编程任务和语法回馈，不能按单次成功估计等成本；Ch80 的诊断/重试已有覆盖。 |
| [#980 ICL influence](https://arxiv.org/pdf/2302.11042v2#page=6) | [父版](https://arxiv.org/pdf/2302.11042v1#page=8)的 OPT-30B/WSC 22.2 是正负分位差，不能与子版另一人口的分数做版间减法；子版 Table 2 的 OpenBookQA random 35.70、负 influence 22.90 是 LLaMA-13B 的两种选择。只保绑定验证集的负例对照，不采引言“8 模型”为实核样本数。 |
| [#981 Compositional Diffusion](https://arxiv.org/pdf/2302.11552v2#page=12) | [父版](https://arxiv.org/pdf/2302.11552v1)对比支持主文反向索引与 (A7) 的 MSE 系数符号改正，**v2 (A7) 左侧 KL 自身仍有条件变量印刷错位**，§4.2 两处符号也不统一。不采一份拼接后的可执行公式；等待作者勘误才复开。 |
| [#1043 TeAAL](https://arxiv.org/pdf/2304.07931v5#page=9) | [v4](https://arxiv.org/pdf/2304.07931v4#page=9)同页三列实核，Fig. 7(c) 末项是 SIGMA 的 M→N，纠正初筛回执用词。未声称原设备验证变化。仅报告。 |

**范围纠正（待作者实际回修）：** 原拟排除的 [#45 DVFO v1](https://arxiv.org/html/2306.01811v1#S6)能给出边端频率/传输联合控制的科学反侧（§VI-B–D，Figs.7–11），无自回归不等无贡献。批量 1 的普通图像分类对照与问题假设均受限，不向 LLM 外推；应纳入标准审阅，局部结论留报告。抽检已签 8 个代表排除和 5 个定点排除不重做；本项是范围纠正，不要求对所有 DNN 应用重扫。报告应一并修 #981 限制和 #1043 处置后才可核定稿；本回执本身不将 §6 置通过。

## 终稿复核

实际获取作者出版页所链 [2023 年 5 月双页海报](https://ziyangzhang96.github.io/assets/pdf/DVFO_IPSN.pdf)，其 §§2–4 与图 3 已用同类 CPU/GPU/内存调频、特征迁移及 5 Mbps 固定档，未来工作点明会验证跨带宽鲁棒性；[Crossref 登记](https://api.crossref.org/works/10.1145/3583120.3589819)明确 05-09。报告新增的 [六月 v1](https://arxiv.org/html/2306.01811v1#S6)是 #45 的长稿扩展，仅用 Figs. 9–11 的 0.5–4 Mbps 与敏感性因子边界，保矛盾百分数不采用及 5 分标准审阅；并未把先前机制或固定 5 Mbps 重新当成首发。

终稿已将 #981 的左侧条件错位、(A3)/(A4) 残留和 §4.2 正负号分别标为未得一致公式；#1043 父子 PDF 第 9 页图 7(c)实核以及正文从 p9 到 p8 搬页，未新增机制。旧 Ch66 HCA 提示按 [最终 POST 尾签](BOOKS_POST_EXTRA.md)实际读回，必须全叶集预测与真值路径都正确，所有样本作分母。§3/§4 复算 44/44 个相同且唯一的确版；23 项深入、21 项标准，原候选日期不变。以上前后证据及现有独立复核可汇总，不再把已修正的候选或外部目录列作普通待办。
