# 2025-04-29：首批精确原件，作者正式审阅

六项已有[非作者准入](INDEPENDENT.md)。本页是作者正式证据与处置，不是独立正式证据、Books 写前核准或整日复核。公开身份由 [04-28 当日 CS 原榜](DISCOVERY.md#arxiv-原榜与时界)确立。下面均实际读取精确 v1；标准审阅只用机制表和必要条件，未运行代码或复现。

| 原榜／原件 | 原件控制、反侧与待决 |
| --- | --- |
| #47 [Token Sequence Compression](https://arxiv.org/html/2504.17892v1#S3) | §3 Table 3 同为 LLaVA1.5-7B、128 个视觉 tokens，Cluster & Aggregate 的 POPE 86.14、高于 VisionZip 83.2；TextVQA 55.25 则低于 56.8，MMVet 30.9 也低于 32.6。比较的是固定输出大小下的聚合与选择，不能写成所有空间或文字证据更完整，亦不能以质量表证明净时延。Ch23 已有代表选择及删前残差聚合（约 914 行），目前倾向仅报告此小预算正反，不写新段。 |
| #99 [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1#S5) | §4–5、Table 1：预生成文本和模拟 streaming 界面，100 人首组 21 人被剔除，另有 200 人的多文本研究；受测为英文人群偏好，不是线上流量。95% 目标下均匀 13.16 WPS，对照 Gunning-Fog 11.80、LLM 10.95 WPS；16.79% 是阅读速度分布推估出的平均展示速率预算差，并非实测 GPU、后端请求驻留或账单减少。低速图的优势会缩小。仅报告：Ch56 已分开 token 的生成与交付；没有后端 pause/resume、恢复与回收对照，不能把展示估算变成部署控制。 |
| #176 [EcoServe](https://arxiv.org/html/2504.18154v1#S4) | §3 的实例保有自己的 weights/KV，在两阶段窗口间切换；macro-instance 通过轮转给新 prefill 接入机会，按 TTFT、TPOT 与内存约束派发。§4 使用 32 L20、8 节点、10GbE 子配置，模型 30B/34B/72B、各自 TP 配置；P90 SLO 下比 NoDG／FuDG 的平均吞吐差分别为 84.33%／124.86%，不是同一基线或普遍上界。§3 将首 token 后 phase-switch 等待并入其 TTFT 账，TPOT 再起算；A800 与 L20 并非只改网卡；§6 讨论小模型共置和严 SLO、强互联下全分离的适用条件，不是新增实验。已有覆盖：[Ch55 同源两段](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L544)确实写到实例内 KV、多个副本错相、两项 SLO 和等待回退，研究报告保指标的具体分账，不再写书。 |
| #223 [Efficient Single-Pass Training for Multi-Turn Reasoning](https://arxiv.org/pdf/2504.18246v1#page=5) | §3/Figs. 2–3：保留本轮私有思考给监督分支；复制同一 assistant response 为历史读与目标监督两路，避免历史副本先读本轮思考再把它泄给后轮。attention、相对位置和 loss 口径要一起还原逐轮基线；不能只屏蔽 loss。§4 给的是 dense 理论代价：在等阶轮长下时间由立方到平方，峰值内存仍同阶，可因复制变大；Eq. (8) 印式 `+2|tᵢ|` 与方法/图的 response duplication 不同，不采用该印式作为实际序列长度，亦无训练速度实测。Ch29 已明确可见历史与 labels 两门（约 490 行）；这里只保留同一响应分双职责、对照逐轮 loss 的可能差额，等原件和现文独立比较。 |
| #300 [BitNet v2](https://arxiv.org/html/2504.18415v1#A1.T7) | §2 H-BitLinear 在量化前用中间激活旋转控制峰值，应用于 attention output/FFN down projections；不是对训练后权重做旋转。1.3B 的 Table 1：b1.58、v2 a8、v2 a4 的 PPL 为 11.02／11.14／11.33；任务平均 51.01／51.17／50.41。Appendix Table 7 的 1.3B/3B a4 中去旋转发散，保激活旋转可训练；不能外推其它数值格式、训练配方、真实 kernel 或服务吞吐。仅报告：[Ch49 量化训练与执行](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1771)已有分账；这是指定投影与配方的训练边界，不新增部署条件。 |
| #324 [Fast-Slow Thinking for LVLMs](https://arxiv.org/html/2504.18458v1#S4.T6) | §3–4：训练按难度信号协调简短性与推理奖励，不等于推理时采用固定 token 上限。Table 1 Geometry 3K 测试困难集相对 R1-OneVision 为 Acc 10.2→12.3、tokens 835→304，但作者使用该数据集训练分割，不能当跨数据 OOD。Table 6 无 Thinking Reward 使 MathVision 30.6→31.5，但三项平均长度 175.5→302.2，MathVerse 50.6→45.9；去 Difficulty Aware 分支三项分数均降、长度略短；Table 10 是静态 KL 候选敏感性，不声称消融了所有联动训练项。仅报告：Ch33 已写难度课程和长度目标的独立性，不泛化到其他模型或等成本困难度路由。 |

## Ch29 窄拟段待核

owner `TRAIN-SFT`。位于 [Ch29 第 492 行](../../../../../books/part-04-training-system/29-sft.md#L492)的 stochastic-turn 段（保留监督，改可见祖先、重置路径位置）之后，以及“若目标从assistant改为模拟user”段之前；不改两侧文字。前者是改变祖先，拟段是保持逐轮祖先不变而拆 response 表示；[同章第 86 行](../../../../../books/part-04-training-system/29-sft.md#L86)已有 shift 和分母通则，不复写。以下是 [Harvey 限定 PRE](INDEPENDENT_FIRST_EVIDENCE.md#修文回读与-ch29-限定-pre-通过) 核准的原拟段，已逐字写入 [Ch29](../../../../../books/part-04-training-system/29-sft.md#L494) 并过 [独立实际 POST](INDEPENDENT_FIRST_EVIDENCE.md#ch29-实稿独立-post-通过)。

> 保留逐轮训练的可见历史，也不一定要为一段对话逐轮运行模型。若本轮回答要读取私有推理、后轮却只应看到问答，直接复用旧回答的隐藏状态，后轮即使看不到推理 token 也可能间接读到它。[受限的单次前向分支](https://arxiv.org/pdf/2504.18246v1#page=5)复制同一回答：用于历史的副本不读本轮推理，未来轮只读这份；用于监督的副本可读本轮推理，但不能传给未来轮。两份位置各自按可见前缀对齐，只在本轮推理和监督副本计入目标。监督副本的首 token 要配到其逻辑前驱（推理末位，或模板中的随后分隔符）的 logits；沿物理打包顺序整体移一格会错配给历史副本的末位。等价只相对同一可见历史、标签位移与逐轮 loss 归约，不是任意打包的逐位相同；复制会增长实际序列，定制 mask、峰值显存和训练时长还要验。若位置或标签合同无法保持，退回可直接检查的逐轮前向。

独立读点：按 Fig. 2 沿各层追踪后轮 `h/t` 到前轮 `r_in`，不能到 `r_out/t`；Eq. (4) 比较副本起点，Fig. 3 检查 first-token 对齐。具体反例是物理布局 `h,t,r_in,r_out`：仅做全张量惯用的一位 label shift，首个 `r_out` target 会配到 `r_in` 尾位置的 logits，而非逻辑前驱（本轮 `t` 尾位置，或模板中的随后分隔符）。要额外核 logits→target 对应，此处不声称论文给过任意框架的正确实现。Eq. (3) 验逐轮标量损失合成，不采用 Eq. (8) 的重复对象印式，不宣称实测性能或要求代码复现。

作者写后回读：实段和 L495 的唯一 family marker 外未改章内既有内容。实际整章 SHA-256 为 `a3eb9a8698b1bb8a6275bde1c07d3f98a294d5928322ae07e91a2da72e47e656`；去实段、marker 与紧随空行后恢复写前 `c46e3b5ae477b9cff6f44f5490a4b34f4171eee2fc8fdb1b739fc59b6c628b15`。两肩分别在 L492 和 L497，此写位已释放。

## 第二批原件先取切片

以下精确 HTML 均实取。这里只存已核证据点，不替代第二批准入和后续正式检查。

| 材料 | 已核证据与接续 |
| --- | --- |
| #139 [PropRAG](https://arxiv.org/html/2504.18070v1#S6.T1) | §5 先 PPR 粗筛，再在命题子图 beam 走路径，最终生成器不属于第一步检索。Table 1 的 3→4 跳，MuSiQue Recall@5 77.3%→76.5%；Table 2 相对 HippoRAG 2 的平均 F1 62.9→64.5，同时首个语料列 63.3→62.1。对照分数从前作表格复用，下一步核同 Reader/预算及在线成本，不写通用更快。 |
| #159 [Mirage of Hallucination Detection](https://arxiv.org/html/2504.18114v1#S2.T1) | §2/3 Table 1 的 GPT-4／Consistency 平均 Weighted-F1 为 0.74／0.50，Ensemble 平均 PRAUC 为 0.72，不能同列排名；Fig. 1 的 Begin 与 HaluEval 在评价器间相关性多弱，不采 GPT-4 作为跨域通用真值。 |
| #201 [Gradient Descent as Shrinkage](https://arxiv.org/html/2504.18207v1#S4) | Prop. 4.1 是对 Eq. (6) least-squares 设计矩阵奇异值的 shrinkage；Prop. 4.2 在给定阈值/步长域下将迭代数对应有效奇异值截止。把矩阵收缩和频率解释分开复核；不是任意层 all-parameter GD 或深网定理。 |
| #293 [HRScene](https://arxiv.org/html/2504.18406v1#S3.SS4) | §3.4 的位置诊断把已知目标配上可控干扰，§4/Fig. 4 的跨 18 模型区域均值与真实图像任务不是同一分母；Table 3 GPT-4o 真实图各类别的末列均值 52.91，Avg. testmini 单列 51.24，不拿它们当区域召回。 |
| #322 [Pseudo-Asynchronous Local SGD](https://arxiv.org/html/2504.18454v1#S5) | §5/Alg. 1 worker 持有最近一次 full sync 的本地 global 副本，概率性本地回靠不是联网的 partial all-reduce；§7.3 TinyStories `K=8,H=16`，93.75% 是同步次数按频率的理论差，不是 step-time 或流量节约。下一步核 Fig. 2/3 目标 loss 和 §6 假设，不把 pseudo-asynchrony 当在线 straggler 容错。 |
| #390 [Multi-View Representation Generalization](https://arxiv.org/html/2504.18455v1#S4.SS2) | §4.2 / App. A.2 把视图独立编码、联合先验和是否惩罚冗余拆开，§5 Table 3 是具体 distortion、encoder 与共享信号组合的对照。下一步核适用的 prior 和界，不把共享特征偏好当任意模态组合的最佳融合。 |
