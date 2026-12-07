# 2026-08-01 Daily：四项训练候选作者复核

仅续四个既有题摘停点；新增事件补窗为 2026-07-31 北京时间。不扩扫、不改基线、日报、Books 或全日状态。下文是作者证据与建议，未替代独立准入/证据/Books 复核。

## 版本、归属与重复

复用[原入口和已有跨日报去重](SUPPLEMENT_20261115.md#有界主题请求原件nov15-03365008后续补齐)，四个精确 ID 未见旧候选；当前日报亦未列。已逐项对照当前官方摘要页的唯一 v1 及版本历史、[DataCite 精确记录原件](datacite-2607-27.json)，再检查下列精确 v1 正文。官方摘要页未见撤回或实质修订信号。27680 的投稿备注不等正式发表或已通过同行复核。

| arXiv | v1 Submitted（2026-07-30 UTC） | DOI registered（2026-07-31 UTC） |
| --- | --- | --- |
| [2607.27610](https://arxiv.org/abs/2607.27610) | 02:55:02 | 02:07:35 |
| [2607.27656](https://arxiv.org/abs/2607.27656) | 04:13:58 | 02:08:38 |
| [2607.27680](https://arxiv.org/abs/2607.27680) | 04:56:27 | 02:09:10 |
| [2607.27731](https://arxiv.org/abs/2607.27731) | 06:14:04 | 02:10:20 |

四个 DOI 的登记方均为 `arxiv.content`、状态均为 `findable`。按 [arXiv 日程与发号规则](https://info.arxiv.org/help/availability.html)，提交落在周三美东截点之后、周四截点之前，公告最早为周四 20:00 EDT（2026-07-31 00:00 UTC）；各自登记作为最晚界，包络全落在 2026-07-31 北京时间。两界都不是实际公开时刻，推断不证明全球最早发布；本轮未见具名更早正文信号。

## [Kalman Meets Curriculum / KGPS v1](https://arxiv.org/html/2607.27610v1) — 2 + 2 + 2 = 6，标准完成，拟仅报告

准入：当前 policy 的可解率会漂移，MoPPS 式静态计数与按步全池重评二选一不是必要 → 作者给用前一步 policy 参数变动驱动预测方差的在线估计，复用训练样本更新被选题 → 当 rollout 昂贵时，可以将常规训练 rollout 同时用作观测，并把未选题的不确定度显式纳入课程排序。

§3.2–3.4/Eq.3–12、Alg.1：每题 logit 成功率按随机游走处理，所有题膨胀预测方差，仅用入选题的二值 rollout 更新均值/方差（独立 Bernoulli、delta-method Gaussian 观测近似及 plug-in 方差）；对中等难度效用取五点 Gauss–Hermite 近似期望并全池 top-B。独立题模型不捕捉相关题漂移；经验成功率的 logit 在 0/1 时非有限，明确给出的截断只约束噪声方差 plug-in，不替作者补创新项或初始化的具体实现。Eq.4、Alg.1 用二范数，T4 将动态项标成范数平方，未确定实际使用口径，不采用精确超参配方。§3.4 声称任意非零方差增加期望效用并保证重访不成立：令 posterior mean 为 0，`h(0)=1/4` 是全局严格最大值，有非零方差时 `E[h(ψ)]<1/4`；贪心 top-B 不是覆盖保证。Spearman/MAE 对经验成功率只支持特定预测质量，不认证后验方差校准。

§4 Tables 1–4、Appendix B/H：主要在 verl/GRPO、H100 80GB、8 rollout/题上训练；数学 prompt/输出上限 1024/4096，temp 0.6，报告 16 次生成的平均 pass@1。DeepSeek-R1-Distill-Qwen-7B 的 6 项数学平均，KGPS/DS 为 55.56/55.44、296k/1744k rollouts、11.91/36.53h；83% 是对加抽样过滤的 DS 的 rollout 次数下降，非对普通 GRPO 的节省。预算同为 296k 的 MoPPS 为 48.20、11.43h（KGPS 更准但不更快）。Countdown 的 PPO/Reinforce++ 是另外的算法对照；Qwen3-0.6B 仍有期望分/定值噪声的局部消融。必须计全池 warm-up 采样、verifier、每步全池维护与排序，不能把不额外测每道题称为整个训练免费，也不能把生成次数或多次生成当作同 token 费或独立重训置信区间。

Books：`TRAIN-GRPO` [第33章](../../../../../books/part-04-training-system/33-grpo.md) 已处理 MoPPS/VADE 的实际训练回写、policy 漂移、旧题遗忘、课程和预算分责。本文新增 drift-conditioned 方差与期望排序是同一接口的一份有界实现证据，公式/边界与覆盖主张未闭，不替换长期设计、不写通用做法；仅留报告中的受限机制、对照及反例。

## [Looped Transformers with Source-Centered State Evolution v1](https://arxiv.org/html/2607.27656v1) — 2 + 1 + 2 = 5，标准完成，建议窄整合复核

准入：每轮重新注入 source 能保输入依赖，但即使从指定参考状态开始也可能产生下一步偏移 → SCSE 把 source 放入一次生成的 learned anchor 与初始偏差；共享块演化的是偏差而非每步再读 source → 在不能容忍 anchor 处自发偏移的架构中，可以从参数化直接保证指定参考态不变，同时单独保留非零初态的计算路径。

“Source-Centered State Evolution” Eq.2–5 及“Anchor Design Ablation”：`h*=e+a(e), Δ₀=H₀(e)-h*, Δ_next=Δ+m·sG(Δ), m=1{||Δ||_F²>ε}`，按样本屏蔽整份偏差更新，报告 `ε=10⁻⁸`。主实验 bias-free + RMSNorm 的裸 shared block 已有 `G(0)=0`，mask 是显式兜底而不是单独解释 PPL 增益。只保证该输入条件参考点精确一步不动（事实上阈值区内增量都为零，不是唯一固定点）；若误令 `h*=H₀(e)`，初始偏差为零会锁死循环。既不约束 off-anchor Jacobian，也不推出收缩、吸引、训练稳定、正确停止或零增量算力。去掉 additive forcing 是可选架构合同，效果依传播与读出/损失；“Mechanistic Analysis”/Appendix “Forcing-Bias Intervention Ablations”/Limitations：有 bias 也可无害；减法对照仍需训练与两次 body，自变量非完全单一，精确相消限 dropout-disabled eval。归一化诊断能量不是因果贡献比例。

主 Tables 1–3 / Fig.3 比同深度抽样、优化器、长度、evaluation schedule 的 22M/50M/95.6M shared blocks；训练深度均匀 1–8。95.6M WikiText-103 的 SCSE 对 tuned additive adapter，T=8 为 96.9 对 98.6 PPL，T=48 为 125.9 对 128.7；更深时两者都变差。独立学到的 anchor 相对 raw/random anchor 有益，不是把 mask 打开即可取得差额。Appendix Tables 15/18 有不同 corpus/深度反侧：50M held-out OpenWebText 的 T=8 有 step-conditioned control 略优；136.5M、50k step/204.8M tokens 的直接 C4 训练，tuned adapter 在 T=8 为 93.86，SCSE 为 94.11；SCSE 在 T=32/48/96 绝对 PPL 更好却也非同模型多算必好。Appendix 运行时是一只 checkpoint/方法/规模的 batch profiler，较深要真实串行调用，低 PPL 不等最短 latency（不采倍率）。

Books：`MODEL-TRANSFORMER-LAYER` [第17章 Fixed-point Refinement](../../../../../books/part-02-model/17-transformer-layer.md#fixed-point-refinement-是-recurrence-的条件分支) 已区分收敛、任务正确和状态停滞，但未给“以输入条件 anchor 与非零初始偏差分担 source，而非每步注入”及可执行的不动点/错锚退化例。只建议把这组构造与失败条件进入有限 recurrence 的论证；不提出新章节，不采用全局理论或性能外推。原样式与邻段、写前/写后验收由 owner 另行完成。

## [Tight Sample Complexity for Low-Rank Adaptation v1](https://arxiv.org/html/2607.27680v1) — 中心争议，建议不列正面候选

待验增量不是“LoRA rank 应该调”这种主题，而是由算法区分过大 nominal rank 的统计代价：若固定真实 rank `r*`，扩大可行集是否必然推高 minimax 风险，抑或可由估计器适配。精确 v1 §2.4、§3.1–3.3、§6.3、§9.3、§10.2–10.4：上界是局部二次、可实现及理想 constrained ERM，不是有限步 LoRA/AdamW；Theorem 2 的打印陈述对固定 target family rank≤r*、任意 rank≤r 输出（r≥r*）写出随 r 增大的 Ω(rd/n)，但 §6 packing 使用 rank-r 真值，r>r* 时不在指定目标集。增大输出 cap 只扩大 estimator 集，固定目标集的 minimax infimum 不会被迫升高；同文 Theorem 4/§10.4 主张 Gaussian trace regression 中核范数惩罚后投影的风险随 r* 而非 r，不能和打印的任意估计器下界一起引用。截断矩量估计的 Gaussian 证明也不可升级为所有约束 ERM 的唯一最优 r*；Eckart–Young 尾残差不独立决定有限 n 的最优 rank。

§4.5–4.6、Tables 4–6：三组 DistilBERT/RoBERTa × SST-2/MRPC 的小样本 encoder 分类，每次 n=500、3 epochs、固定 LR 的 AdamW、7 seeds/QV LoRA、Apple Silicon MPS。两组 loss 在 r=128 对同一验证 sweep 选出的最佳 r 名义 p=0.016，MRPC 表6为 0.264（叙述又写 0.29，均非显著）；DistilBERT/SST-2 的 r=64 accuracy 高于 loss 最优 r=8。没有 sample-complexity 数据量 sweep，也没有实网络的正则估计器对照；因此所谓二分并非由这些结果验证。剩余“固定训练配方下大 rank 可能退步”的结果不补 [第30章](../../../../../books/part-04-training-system/30-lora.md) 已有“名义 rank 与统计可见方向、验证和 rank sweep 分开”的设计判断。建议由拟 P 改为仅存争议证据、不作为正面评分/Books；重开条件为作者修正 target/estimator rank 的量化范围并自洽证明，或有直接隔离估计器选择的可比实证。

## [Towards joint scaling laws with optimal batch size schedules v1](https://arxiv.org/html/2607.27731v1) — 2 + 2 + 2 = 6，标准完成，建议窄整合复核

准入：固定 batch 易实现，按同一 `η/B` 调换 LR decay 和 batch growth 看似等价 → 作者在固定总 token、训练步数和逐步 `η/B` 的直接反证中仍观察到损失差，并构造按未来累计 LR 分配 batch 的替代日程 → 训练配方与容量规划不能只保存/校准比例，batch 时间分配是独立选择。

§2–4/Eqs.2.1–2.5、Theorems 3/5、C.5：离散理论是凸 loss/SGD 的末次（或任一指定迭代）期望上界，需 `E||g_t||²≤G²+X/B_t`；把它当近似等式预测非凸网络是经验拟合（图2初期 transient，固定 B 时 G/X 项共线不分别可辨）。先固定 T、LR 形状与 `∫B=K`，在连续、线性 batch 成本模型下重分配梯度方差项，得到 `B_t∝η_t/√(∫_t^T η_s ds)`；整体 LR 倍率归一后抵消，但形状不抵消。线性衰减恰给静态 B，WSD 增至 cooldown 后平台，cosine 末端趋零；不能不经离散/取整及最小物理 batch 就照抄，`§3.3` 的非线性成本另有约束。T5 的 LR/WD 随 `1/√T` 缩放依赖有界参数、凸带衰减 SGD、同一二阶矩条件与合格 LR schedule；静态/动态 B 都有该上界阶，不证明普适最优、全部网络或固定总算量下的无条件 scaling。

§4.1 Fig.5 / Appendix B：FineWeb-Edu 的 Llama3 风格 dense（111M–6.585B）和 Qwen3 风格 MoE（438M–1.127B active；dense 按 total）训练，主 Muon-NSGD/WSD 10% cooldown；同家族静态择出的 LR/WD 转给动态比较。固定 1e20 FLOPs 与固定 TPP（dense 50、MoE 100）是两组不同对照，15%/6% 是 Fig.5 同验证损失拟合的 compute-efficiency，不是测得端到端速度，也不证明任何策略零实际开销。Table 1 有 MoE 的 ARC-Challenge 下降（32.59→32.25）；Appendix C.3 的全 bf16 例优势消失。C.5/Table 4 是独立的 Qwen3-0.6B/AdamW 预训练控制，FineWeb-Edu、长度1024、10k steps/约2.6B tokens，9 个 paired LR 形状/幅度配置，同 ratio 与 tokens，LR 调度配定 B 比固定 LR 配反向 B 的末验证损失低 0.017–0.743。它反证比例充分性，不证明所有 LR/B 因果、也不证明该反向 B 是主张中的最优 B。§5 VLM/Math 微调只是另两项经验试验，不补凸证明；动态逻辑 batch 的实现仍须验整数累积、通信、显存和实际吞吐，硬件和墙钟收益不授。

Books：`TRAIN-PRETRAINING` [第28章](../../../../../books/part-04-training-system/28-pretraining.md) 已有 physical/virtual batch 的条件化近似和状态触发调整，不等同于“给定 LR 形状与 token 预算，batch 日程是一份独立设计”。可把 “同 `η/B` 不保训练轨迹；固定预算的候选日程随 LR 形状而非只随峰值”作为一段，保留静态线性、纯 bf16 反侧和不采用通用 scaling law；不把方法堆入 Ch7，也不预签写前/写后复核。

未核这些论文的代码、原训练日志或实际复现；此文件不宣告 DAY/FINAL。

## Books 写前复核申请（PRE；未写入）

按 `ROADMAP.md`、项目背景、学习理念与写作指南、08-01 checkpoint、目标章节与相邻章节的交接完成 owner 对照。两章已有暂存改动，以下定位锚到当前正文首句和来源簇，不碰已有改动；尚未申请或取得 Books 写位。27680 的处置仍是具体证明冲突，不是主题排除。

### 27656 → `MODEL-TRANSFORMER-LAYER`（Ch17）

正文精确位置：[Fixed-point Refinement 是 Recurrence 的条件分支](../../../../../books/part-02-model/17-transformer-layer.md#fixed-point-refinement-是-recurrence-的条件分支)，在以“共享更新 `h_(k+1)=G(h_k,x)` 若想以固定点读出”起首的段落之后、以“固定次数的 looped Transformer 用共享权重反复修正状态”起首的段落之前。前段解释如何诊断收敛，本段补“参考点不变可由参数化直接实现，但无需以它为解”，后段再转向真正求解。较早的“输入锚点与历史层回读”是逐层 attention 投影/混合的信息读取，不是让共享递推在指定输入参考态无增量；不在那处复制正文，也不跨章复制到 Ch18。

拟正文：

```markdown
每一轮重新注入输入，能让共享块持续读取原始信息，却可能使状态即使位于指定参考点也继续移动。当设计要求参考点不动，可以只用输入构造一次锚点 `a`，以 `Δ₀=h₀−a` 初始化，并让共享块只更新相对锚点的偏差：`Δ_next=Δ+m·sG(Δ)`，其中 `s` 是步长，`m` 在偏差的平方范数不超过阈值时为零、否则为一，最后用 `a+Δ` 读出。[受限共享块对照](https://arxiv.org/html/2607.27656v1)中的锚点因此精确不动；若把锚点选成初态，零偏差反而会锁死整条循环。阈值区内不动不等于附近状态会向锚点收敛，参考点外的更新仍可能放大偏差；保留每步注入也可能有益。WikiText-103 小模型超过训练所见深度后 PPL 仍会上升，不能以不动点批准多算或早停。锚点投影、共享块调用与展开训练仍计费；若任务需要每轮直接读取输入，或质量和串行预算不合，保留注入路径与已验固定深度。<!-- source-family:SF-2026-ARXIV-2607-27656 -->
```

拟末注位置：Ch17 现有 `## Review notes` 尾，仅追加一项。

```markdown
- `SF-2026-ARXIV-2607-27656` — Daily 2026-08-01 补 07-31 北京时间；[exact-v1](https://arxiv.org/html/2607.27656v1) Eq.2–5、主 Tables 1–3、Fig.3、附 Tables 15/18/20、Limitations，2+1+2=5。仅采用输入锚点、偏差初态与阈值零更新的分责；裸无偏置块也可保零，初态锚点锁死，不签收缩或唯一性；WikiText-103 更深可退，C4 浅处亦有反侧。未核实现或复现；不采普遍稳定、早停或净加速。
```

### 27731 → `TRAIN-PRETRAINING`（Ch28）

正文精确位置：[Batch、tokens 与 optimizer steps 不是同一计量](../../../../../books/part-04-training-system/28-pretraining.md#batchtokens-与-optimizer-steps-不是同一计量)，插在“即使把记忆时钟与搜索预算说清”一段的 `SF-2026-ARXIV-2606-14259` 标记之后、以“Batch也可以由近期优化状态提出调整”起首的段落之前。前段是选定优化器/实测联合条件，本段为训练前规划整程 batch 分配，后段转到训练时反馈控制。它不重述前面的 physical/virtual batch 参数重标尺或 token/EMA 半衰期，也不是 Ch7 的模型规模—数据量 scaling law。

拟正文：

```markdown
在训练前排定 global batch，也不必让它从头到尾固定。固定 batch 易于执行，但把学习率衰减换成增 batch，即使匹配逐步 `η/B`、总 token 与更新次数，也可能改变最终损失；[一组受控预训练实验](https://arxiv.org/html/2607.27731v1)的 §C.5 在 Qwen3-0.6B/AdamW 上观察到这一差异。另一种选择是先固定学习率日程 `η_t` 与总步数 `T`，再分配 batch：在凸 SGD 的梯度二阶矩界和固定样本预算的连续近似下，使 `B_t` 与 `η_t/√(∫_t^T η_s ds)` 成比例。分母体现剩余学习率累计量，整体放大学习率会在预算归一时抵消，改变日程形状却不会；线性衰减至零恰好给出固定 batch。这是末步损失代理下的日程候选，不是非凸训练的最优保证；纯 BF16 的所测收益可消失。实际落地还须按设备吞吐、整数累积和通信约束取可执行的 batch，在同质量下核总时间；算量拟合不能代替墙钟，净收益不成立时继续用已验固定 batch。<!-- source-family:SF-2026-ARXIV-2607-27731 -->
```

拟末注位置：Ch28 现有 `## Review notes` 尾，仅追加一项。

```markdown
- `SF-2026-ARXIV-2607-27731` — Daily 2026-08-01 补 07-31 北京时间；[exact-v1](https://arxiv.org/html/2607.27731v1) §2–4、Theorems 3/5、Fig.5、附 B/C.3/C.5 Table 4，2+2+2=6。仅采用同 η/B 的受控反例与给定 LR 形状的连续预算分配；保凸 SGD 二阶矩、固定 T、线性 batch 成本及边界，LR/WD 1/√T 不外推。0.1–7B 的作者拟合算量非实际加速，全 BF16/部分任务有反侧。未核实现、训练日志或复现。
```
