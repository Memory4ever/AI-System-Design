# 04-28 北京窗：原榜具名替换的版本差分

由 [CS Replacement 原榜](DISCOVERY.md#arxiv-原榜与时界)锁事件；直接读下列精确 HTML/PDF 对，不把当前滚动版本或提交日期替代当窗公告。共十一组：原五组及补检六组。仅审具名且有机制、正确性或评价差分线索的版本，不审全榜 252 项。

| 原榜／精确版本 | 已核差分及作者处置 |
| --- | --- |
| #431 NEST [v2](https://arxiv.org/html/2405.19325v2) → [v3](https://arxiv.org/html/2405.19325v3) | §3.4 的混合分布与放宽接受早在 v2；§4.5 Fig. 2 的 Biography、8×A100、32 CPU threads、batch 1、内部未优化基线及 1.8× 路径仍在；核心消融由旧 Table 4 变新 Table 3，数值相同。旧附录的独立 prompt 模板表及定性例表不再独立呈现，新 Table 2 改例子引文标号；不把收缩材料当一个新推理机制、延迟实验或可验证的更强归因。具名非重要替换；若发现改变接受合同或同口径消融的具体行才重开。 |
| #529 HALO [v1 PDF](https://arxiv.org/pdf/2502.19662v1) → [v2 PDF](https://arxiv.org/pdf/2502.19662v2) | 原榜无 HTML 链，官方 [v2 历史](https://arxiv.org/abs/2502.19662v2)确认下一个 v3 提交在 11 月。v1 已有时序码值选择和 tile→DVFS 调度（[原报告](../../../03/01/README.md#halo-v1)）；v2 §III p.5 具体补同频 tile 按连续组执行来摊薄切频，以及依赖可排序并保持数据流的假设。v2 Table II 主质量表和摘要性能／节能数字不等新运行；对切换不显著的解释绑定档数、设备时钟域和模拟条件，无实卡同口径切换/并行测量，不能宣称任何 tile 顺序都安全。重要修订 / 不重复评分；仅报告这个新增限制。 |
| #599 COBRA [v1](https://arxiv.org/html/2504.16269v1) → [v2](https://arxiv.org/html/2504.16269v2) | 逐段比较方法、图表标题和表格文本；归一后内容一致，可见有效差为作者单位联络块删除。加速器机制、质量、硬件对照无所需改判；非重要替换。 |
| #603 Skywork R1V2 [v1](https://arxiv.org/html/2504.16656v1) → [v2](https://arxiv.org/html/2504.16656v2) | v1 已有 MPO/GRPO 和 SSB；v2 §3.2–3.3 将 MPO 三项及先 MPO、后强化微调的位置展开。SSB 晚期无缓存有效比例正文从低于 10% 改为低于 40%，Table 2 的无 SSB <40%／有 SSB >60% 两档未变，不是两轮新实测。Table 3 新增 SFT 行（幻觉率 12.1%，对 MPO 8.7%／MPO+GRPO 9.1%），混合 AIME 79.2→78.9，与 Table 1 一致；Table 1 新列 MathVision，混合 49.0。重要修订 / 不重复评分；仅报告，幻觉和推理质量不同向，不能用删独立 SFT 阶段证明无监督损失或 MPO 普遍最优。 |
| #615 DeepDistill [v1](https://arxiv.org/html/2504.17565v1) → [v2](https://arxiv.org/html/2504.17565v2) | 归一的正文/表格比较只定位两处：补 Math-Verify 链接，删除 Eq. (5) 旁旧脚注（数据集中已有 pass rate 不用于此文）；四次蒸馏的计算分母、两阶段检查文字和所读评价不变。不从删脚注推改用已有率、换验证器或新实验。非重要替换；只有官方人口/评分变化才重开。 |

## 具名版本补检

| 原榜／版本对 | 实际差分与交审处置 |
| --- | --- |
| #434 Neural Collapse [v2](https://arxiv.org/html/2406.02105v2) → [v3](https://arxiv.org/html/2406.02105v3) | §5 Theorem 5.1 的约束仍为同一 ReLU 分析设定，不能把 v3 摘要写成任意维数据、任意有限网络的新定理。v3 §5.4/Figs. 2–3 将宽度 500 的双层 FCN 与两个极限核直接放在同图，作为先前核比较的有限训练参照；v2 Fig. 2 只有核曲线，有限 FCN 较早是 §6 的另一组比较。保低维高斯与有限宽度的证据层区别，特征可学习也不等所选 data-aware GP 在各设置都跟随实网。重要修订 / 不重复评分，仅报告新增控制；OpenReview 链只用于版本溯源，所见要求验证，未继续尝试，判定用两份精确 arXiv 原件。 |
| #502 ConCCL [v1](https://arxiv.org/html/2412.14335v1) → [v2](https://arxiv.org/html/2412.14335v2) | v1 §VII.B.2 从 DMA 不读私有 L2 脏值指出可能写回；v2 §VII.B.2 澄清在所测 MI300X 的 kernel completion 已把私有 XCD L2 写入共享 Infinity Cache，因而本文有完成边界的切换不另付写回。不是任意并行 producer 已可见，仍须验同步和消费者作用域。§VII.B 另加 CPU 发起的小传输 launch/sync 摊不薄限制；§VI Figs. 9–10 仍为节点内 GEMM 与 all-gather/all-to-all 原型，不是新集群或验证过的 DMA all-reduce。重要修订 / 不重复评分，仅报告缓存条件纠正和执行开销。 |
| #538 FAIL-Detect [v1](https://arxiv.org/html/2503.08558v1) → [v2](https://arxiv.org/html/2503.08558v2) | §V v1 已用 (TPR+TNR)/2，定义上就是 balanced accuracy；v2 正名，未更换该公式。§VI-A 汇报的平均最佳仿真约 75%→76%，真机约 74% 不变；§VI-B 仿真 RND 最佳由 4/16 改 2/16，logpZO 仍 10/16，真机 logpZO 的 top-3 汇报从 10/12 改 9/12。v2 Table III 还分列 CleanUpSpill 的 DP/FM 标定，不笼统称真机切片相同，也不把汇总差解读成算法收益。CP band 与两阶段 detector 已有；App. A 增补 learned score network 的说明。“无失败数据”仍需要目标场景的成功轨迹和标定。重要修订 / 不重复评分，仅报告更新后的评价对照与适用边界。 |
| #549 GranQ [v1](https://arxiv.org/html/2503.18339v1) → [v2](https://arxiv.org/html/2503.18339v2) | §4 层/通道分辨率和向量化已在旧稿；v2 App. C 补算法，App. D.1/Fig. 6 新给 ResNet-20 层级误差诊断（例如第 18 层）。论文列的标量迭代操作与向量化目标同，不能从处理速度差推量化误差更小。§5 和补充材料的无原数据仍包括合成数据与微调，不是 activation-free 假设；无 LLM kernel 或服务测量。重要修订 / 不重复评分，仅报告层级反证和可恢复实现路径。 |
| #597 TeLLMe [v1](https://arxiv.org/html/2504.16266v1) → [v2](https://arxiv.org/html/2504.16266v2) | 按原件归一段、caption 和表格：从 105 项变 104 项，唯一所核删除是作者联络/单位块。旧版 ternary matmul、FPGA prefill/decoding 架构、评测路径与正文数据仍在，无必要重评分或研究更新。非重要替换。 |
| #631 Adaptive Uncertainty Quantification [v1](https://arxiv.org/html/2408.08990v1) → [v2](https://arxiv.org/html/2408.08990v2) | v1 App. B.1 Alg. 3 已逐查询使用测试点协变量和不影响分裂判据的代用分数，并按 `ceil((1-alpha)(m_k-2)+1)` 校准，不是 v2 新算法。v2 §4 Tables 1–2 按新实验协议比较树和森林；合成 Data 1 全局宽度／覆盖率 v1 为 4.43／0.91、v2 为 4.29／0.92，协议变更，不作直接涨跌。v2 同表树 3.50／0.86 对全局 4.29／0.92，保留区间更窄但覆盖更低的反侧。分组条件依赖可交换性与树稳定性，不提供逐样本保证。重要修订 / 不重复评分，仅报告新实验口径与条件对照。 |
