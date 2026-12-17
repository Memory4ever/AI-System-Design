# 2023-12-06 Daily：Cross 和重要修订定点续查

作者记录，供非作者局部校准，不替代最终证据。来源窗 BJT 2023-12-05，即 UTC `[12-04 16:00, 12-05 16:00)`。两份实际 cs 原榜 [05:03:47Z](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new) 和 [10:07:54Z](https://web.archive.org/web/20231205100754id_/https://arxiv.org/list/cs/new) 均为 Tue, 5 Dec 名义批次，583 New、79 Cross、408 Replace。按[当时官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)正常周一批次名义为 12-04 20:00 ET，即 12-05 01:00Z；配对真实榜位和 DOI 辅证，不把版本提交或 DOI 登记当实际公开时刻。

## Cross 题摘及定点差额

Cross #584–662 逐条过标题，按 LLM / 多模态、训练通路、生成表示、系统和评价落点读具名题摘；六个已独核项及 #655 代表排除见[独立回执](CALIBRATION_CROSS_BOUNDARIES.md)，不重复审。以下两个新范围按确版拟审：

| 榜位 | 证据和拟采用边界 |
| --- | --- |
| #598 [并行神经视频码流组织 v1](https://arxiv.org/abs/2312.00921v1) | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.00921) 03:10:21Z 登记。拟审把并行入口索引、双向打包和联合熵编码结束设计视为码流开销，而不是 VLM tokenizer、生成 VAE 或端到端推理性能。题摘的平均超过 95/1,200 字节与低于 1%/0.1% 是两组码流开销门槛，须按确版实际统计对象与吞吐证据判断。abs 的 2023 年 12 月会议书目只到月。 |
| #612 [t³-VAE v1](https://arxiv.org/abs/2312.01133v1) | [DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.01133) 03:15:21Z；[stat.ML 沿后缘后回放](https://web.archive.org/web/20231205170452id_/https://arxiv.org/list/stat.ML/new) HTTP 200 真标题 Tue, 5 Dec、首类 #4，但捕获在 BJT 右界之后，只辅证名义批次。同窗 cs Cross 两份真榜已涵盖。拟审先验/编码器/解码器的重尾分布和改用 γ-power divergence 的组合；低密度合成对照、类别不平衡任务和生成质量要分开，不能称只换 prior 或一般 diffusion/latent 收益。 |

其余代表排除：#614 [预测反馈病例](https://arxiv.org/abs/2312.01210v1) 针对特定医疗预测与选择，不把临床场景偏差当本项目模型机制；#635 [稳态回报 CVaR](https://arxiv.org/abs/2312.01586v1) 对无限时域按稳态奖励分布评估，不是奖励模型、整轨迹风险或 RL 训练实证；#651 [等变 PnP 重建](https://arxiv.org/abs/2312.01831v1) 是图像逆问题先验与限定算子，不采作本项目生成采样器。eess.IV exact CDX 200 空、math.OC 超时，只保缺档，不推零；上述具名 Cross 仍由 cs 两榜定日期。

## Replace 精确父子

以下六份 HTML 均实际取得，对读新旧正文，未以投稿时钟定日。#882/#996/#1027/#1059 已由主对话协调，不在本表重复。

| 榜位 | 差额与请求 |
| --- | --- |
| R749 FLD [v2](https://arxiv.org/html/2302.04440v2)→[v3](https://arxiv.org/html/2302.04440v3#S4.SS1) | v2 Fig.6 已有类数覆盖和 FLS–Recall 相关 −0.88，Fig.7 用变换拷贝替换抽样；v3 §4.1 Figs.5–7 新加固定样本数、用子集重复 n/k 次的多样性诊断，并重作真实 PFGM++ 起点的变换拷贝替换，旧处以验证数据代理生成。拟入重要修订，区分类覆盖、固定重复和特征空间下近拷贝；FID 可因扰动换序，FLD/FLS 也非通用记忆或隐私检测。 |
| R801 CoK [v2](https://arxiv.org/html/2305.13269v2)→[v3](https://arxiv.org/html/2305.13269v3) | v2 已有 T5 HotpotQA 三样本的 29.9/31.8/31.2/34.1，T7 两人/100 个输出的正确 68/4/28 与错误 44/24/32 也不变。v3 的实现说明及 SQL 来源扩写没有定位到改变判据的新对照，拟不重计；请只抽核本结论。 |
| R1018 Calibrated LMs [v1](https://arxiv.org/html/2311.14648v1)→[v2](https://arxiv.org/html/2311.14648v2#S5.SS1) | v2 §5.1 Corollary 4 对 v1 已有的事实型下界作同时控制多个预定事实类别的扩展，通过 union bound 分配 δ/k，逐类保 missing fact 和 calibration 项；限制 ss-sparse/regular 分布与公共置信度，不是新实测或任意幻觉不可避免。拟只入重要修订。 |

另：#1009 正式撤回，作者声明与既有工作重叠；不作正文证据。#1016 是参数化数值系统求解撤回；#1025 榜注只标 caption typo。本组不重复家族评分。

## 四对余 Replace 的作者确版

两份真榜确认以下为本窗 Replace；分别实际取到八份 PDF，先以整篇词差定位再对读。供独立复核，不是独立回执。

| 榜位 | 实物、拟采用与反侧 |
| --- | --- |
| R882 TSLD [v3](https://arxiv.org/pdf/2308.06744v3#page=7)→[v4](https://arxiv.org/pdf/2308.06744v4#page=7)，22/22 页 | v3 Eq.6/Fig.3 已用真下一 token 的 teacher 交叉熵给 token-wise KD 加权；但 softmax 写在标量内，未指定温度和归一化轴。v4 Eq.6–7 明示沿 N 个 token 归一、带温度后乘每 token 的 teacher→student 交叉熵。拟作影响实现读式的澄清，只收 token 轴与词表轴不同，不称新算法、新实测或确版认证实际温度、跨 batch 归一。 |
| R996 DiLoCo [v1](https://arxiv.org/pdf/2311.08105v1#page=7)→[v2](https://arxiv.org/pdf/2311.08105v2#page=6)，16/16 页 | §3.5/T3 的 1/4/8/16/64 副本读数相同（16→64 副本非 IID PPL 14.91→14.96）。依[独立收据](CALIBRATION_REPLACE_IMPLEMENTATION_COST.md)纠正：两版表注均固定每副本内的步数，加副本增总计算；§3 的 88,000 步与 Fig.7 动态分配已见 v1。排除，不称 T3 等总算力。 |
| R1027 Yuan 2.0 [v1](https://arxiv.org/pdf/2311.15786v1#page=13)→[v2](https://arxiv.org/pdf/2311.15786v2#page=13)，31/31 页 | T9 ChatGPT 同提示基线 pass@1 66.8→66.5，而 Yuan 的 51B/102B/102B+SC 66.5/67.1/77.4 不变；勘误使 51B 从低 0.3 个点改同值。无重测、显著性或自一致性零预算的证据。不重计 localized filtering。 |
| R1059 DMD [v1](https://arxiv.org/pdf/2311.18828v1#page=12)→[v2](https://arxiv.org/pdf/2311.18828v2#page=12)，22/22 页 | p12 ImageNet-64 的教师配对数据 200,000→25,000，仍记 deterministic Heun 256 步；除致谢、版本与该数量外未定位新实验。只作离线成本分母的更正；不认证重训、8 倍总成本下降或单步推理因果性。 |

R1052 [v1](https://arxiv.org/pdf/2311.18426v1)→[v2](https://arxiv.org/pdf/2311.18426v2) 经主对话独立回核 §§5–5.1：Thm.14/Cor.17/Thm.18 收紧时变 λ_t 条件到 ε>0，带 t 的收缩量按单步界，不能将非恒定量直接取同一 n 次幂。只在强凸、光滑、二次可微及指定步长下使用；不授比 GD 快或大模型训练提速。

## 其它父子候选与代表排除

R790/R792/R931/R932/R991/R1056/R1070 父子均实际取到。[独立回执](CALIBRATION_REPLACE_EVALUATION.md)厘正 R792：旧 T4 不是唯一人评，v1 p9 T7 就有与 v2 T6 完全相同的 XSum 数值，排除。R790 只采 v2 App.E 的题组与提示切分，R931 只采 v3 A.6/Fig.20 的固定图组评者敏感性，两者已入正文。

代表处置：R932 HallE-Switch 的 SW 与原 T6 跨分辨率对照在 v1 已有，v2 附录展开和追加定性不作独立质量判断；R991 跨语 ICL 的可见变更在数据集说明和参考顺序；R1056 AlignBench 已有 GPT-4/CritiqueLLM 协议，本轮定位到例子、图表和文字重排；R1070 两个 18 页版本，移位的 Fig.6 与成本段已在 v1。R1001 只留防御评价身份，不取攻击操作，不把大小相同当内容同一。
