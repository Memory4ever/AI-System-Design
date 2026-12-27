# 2023-06-22 独立后续证据

复核者：主协调，非日报研究正文与拟文作者。按合同读具名论文实际必要切片，未做全附录、运行或整日验收。

| 材料 | 精确原件与独立判断 |
| --- | --- |
| 能力结构 | [精确 v1](https://arxiv.org/pdf/2306.10062v1) §§2–3，29 模型、27 任务选择；CFI/TLI/RMSEA 0.70/0.61/0.26，探索性分解支持不要只报告单量尺，但不固化三种能力标签或因果。 |
| CLM | [v1](https://arxiv.org/pdf/2306.10193v1) §4.2–4.4/Eqs.4–5/Alg.1、Fig.2：相似去重、质量筛除和基于集合的停止联合调，事件是集合无任何合格项，不要逐题或授单项；First-K 在长文本的反侧有效。§4.3 用控制 FWER（不是 FDR），须修改报告术语。Ch66 的 [Miscoverage](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#miscoverage-要拆成-sampling-failure-与-selection-failure)已按返回集、采样失败和选择失败分责，[Structured Set](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#structured-prediction-set-要把多种有效输出留在合同中)及前邻 ORCA 已要求校准完整随机程序。仅为了 CLM 的有限实现再写一段无必要，判断为已有覆盖。 |
| ZeRO++ | [v1 §§3–5](https://arxiv.org/pdf/2306.10209v1) Table 2 384 V100 的 18B/1K 为 2.16×/1.21×，138B/2K 为 1.90×/1.16×，网络不同；§5.4 的 350M/30B-token 收敛对照不能当成等规模/拓扑的吞吐验证。按块量化传权重、次级分片改变反向通信域、分层梯度交换/恢复精度分开写，不能将低比特线传认作低比特 optimizer 或压掉归约。当前 Ch39 没有三轴描述，允许窄整合（见后）。 |
| GLIMMER | [v1](https://arxiv.org/pdf/2306.10231v1) §§3–4/Figs.2–5 中深层交互只给保留的 top m，但不含存/查前置内存的完整线上账。对照采用不同初始候选数，结果不能全归重排，且增加保留项可反退。仅报告。 |
| DropCompute | [v1](https://arxiv.org/pdf/2306.10598v1) §§3–5/App. A2/Table 1；同一步贡献样本数成为归一分母，不改变模型参数版本同步，10–11% drop 的 SQuAD 91.13 对无 drop 91.32，三次数值是微调重复，真实采集、注入延迟和反算分开。不能默认所有超时与内容无关。Ch36 的重叠和预先负载分配均不拥有这一「到期停止接收微批」。 |
| MGD | [v1](https://arxiv.org/pdf/2306.10763v1) §§2–5，限普通 Java 补全。静态工作区和生成中的 trigger 相接，给当前标识符的有限合法 token，不是一次提示注入，也不承诺动态行为/运行正确。Table 1 复用 SantaCoder 与不同参数基座对照且最多六候选，代码编译、前缀完整度和实际行为须分开。 |
| FANNS | [v1](https://arxiv.org/pdf/2306.11182v1) §§3/6/7，IVF-PQ 指定召回与分配 FPGA 资源；八设备 P95 7.6× 仅特定分片、主机网络/汇总条件，GPU 在单机吞吐切片有反侧。Ch76 已把同召回、实际通信和尾延迟独立验收；仅报告这一历史对比，不把数值推广到 RAG 服务。 |
| SeqBoat/SMA | [v1](https://arxiv.org/pdf/2306.11197v1) §3 的压紧活跃序列和原序列两只时钟是实差额；§4/Table 3 enwik8 训练 1.09×是相对 MEGA，非在线延迟。不能以少数活跃项保持完整可寻址历史，稀疏路由、索引和不均匀开销需保留。 |
| E-TSDM | [v1](https://arxiv.org/pdf/2306.11251v1) §§3–4/5.3、Table 4/Fig.5；局部分时条件减少显式变化，同 FID-10k/NFE 的 FFHQ 对照随区间位置变；不对任意采样时刻、墙钟、全局 Lipschitz 签字。 |
| 指令鲁棒性 | [v1](https://arxiv.org/pdf/2306.11270v1) §4 Fig.2/§6 的消融是 **Table 5**，Table 7 为其它配置。实见 319 人工指令、scale 未消除措辞差，直接全量 FT 可能降分；组合复用数据、软提示、KL 也不说明任一必要。 |
| 生成式检索 | [v1](https://arxiv.org/pdf/2306.11397v1) §3–5/Table 1，Tied-Atomic R@1 65.26 对 NCI 65.86，R@10 90.03 对 85.20；在该分解里可移到内积，不声称任意层次路径的排序都等同一次近邻检索。 |
| HomeRobot | [v1](https://arxiv.org/pdf/2306.11565v1) §§3/5、Tables 2–4 确认真值分割/DETIC 是仿真输入对照；真实世界结果单在 Table 4。限日常物体操作评价；不将已见能力、安全性或模拟接口跨环境签收。 |
| Diffusion with Forward Models | [v1](https://arxiv.org/pdf/2306.11719v1) §2/4.1 学用观测参数重建数据分布，读多种与单视图相容的 3D 场景；Co3D 与 SparseFusion/pixelNeRF 对照的距离不认证未观测真值。不改生成范式。 |
| Retrieving-to-Answer | [v1](https://arxiv.org/pdf/2306.11732v1) §3–4/Tables 1–2/6；50 句零样本与 10 句时延是不同设置，外部文句帮助给关键词不证明图像事件，必须对照随机文本。 |
| Multi-Concept v2 | 实比 [v1](https://arxiv.org/pdf/2212.04488v1) 与 [v2](https://arxiv.org/pdf/2212.04488v2)；旧稿有 cross-attention 适配与多概念，后版 App.A/Table 4 新增 CustomConcept101、单概念 20 prompts/100 图、多概念 12/120，结果反侧和失败仍在；不当新机制和无条件可组合。 |

## 四处局部书稿判断

实读 [目标草稿](SOURCES.md#五个-books-差额作者-pre-准备只读)与四个 owner 的现存前后文。允许本日报作者 Einstein 在 Ch39 的通信压缩成本段后写一段 ZeRO++ 三类通信；在 Ch36 Straggler 的逐 rank 观测段后、交换结果不变的重叠段前写一段限时微批（用保留完整 accumulation 的退路）；在 Ch22 Hybrid 的总分工段后写一段活跃时间轴（不把压紧视为全部历史或生产吞吐结论）；在 Ch20 约束输出的 opening 与首个子节之间写一短段普通 Java 工作区标识符补全，明确静态信息权限、失败处理与最终编译/正确性分验。只授权四个不同位置，不改其他现有段落。Ch66 不写；FANNS 仅报告。新增段须各有独立实际写后，不在这里预签。

## 四处实际写后

复核者实际回读书稿新段与上下各原段，重核下列关键来源切片：

- [Ch39 通信瓶颈](../../../../../books/part-04-training-system/39-zero.md#zero-移动-communication-瓶颈)：`SF-2023-ARXIV-2306-10209` 实写通过。按 §3 的 qgZ 两段交换恢复精度，不称取消 reduce；hpZ 次级驻留与 qwZ 前向低位传输分开。后接原 Frontier 对照而非替换其双域限制。
- [Ch36 Straggler](../../../../../books/part-04-training-system/36-distributed-training.md#straggler-与同步放大)：初稿误把实处理数归一列为算法原条件。作者已修，独立比 Algorithm 1 的计划累积数和 Appendix A.2 的两种可选校正；现 `SF-2023-ARXIV-2306-10598` 分开两者、同步全局计数与潜在有偏采样，保原完整累积对照。实际更正版通过，原 PRE 前述归一概括以本段为准。
- [Ch22 Hybrid](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)：`SF-2023-ARXIV-2306-11197` 实写通过。按 §3.3 区分原序列与压紧的活跃窗口，保 dropped positions 不可单独寻址与压紧/回填成本，后接原 Megalodon 跨块例。
- [Ch20 前缀约束](../../../../../books/part-02-model/20-sampling.md#词法与风险支持集)：`SF-2023-ARXIV-2306-10763` 实写通过。普通 Java 补全里检测成员访问后绑定静态工作区可用符号；原件 §2 的空集会结束本次运行，书稿把结束和退回普通补全写作集成策略而非论文已测通用回退。原先 grammar 与风险支持集合仍分别表达。

以上四处书写复核完成并释放局部写权限；其他材料与整日结论仍须独立核证。
