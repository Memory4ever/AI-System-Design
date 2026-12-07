# 2025-04-01 Daily 作者证据与 Books 比差

窗口北京时间 2025-03-31。首批准入已独立通过；下列是作者对精确 v1 的审阅，没有运行实现或复现实验。共享 Books 不在作者写权限内；有改动建议只提 PRE，须主协调确认后另行处置。

## Niyama v1：深入审阅

[§3.1–3.6 Eq.1–5、Fig.3/6](https://arxiv.org/html/2503.22562v1)的两种 deadline 语义不同：交互 TTFT 与后续 token 累计绝对期限，非交互 TTLT 为全程。累计期限不等逐相邻 token 硬间隔。co-located Sarathi/vLLM 每轮先保护在 decode queue 的请求，以最紧的预计 next-token slack 限制 concurrent prefill chunk；非交互的剩余 decode 时间来自应用历史近似。待做 prefill 用 EDF/剩余时间之间的混合排序，只有等待一轮不会让已开始 prefill 的请求违约才可选择性抢占；decode 不抢占。已经或预计本轮 TTFT/TTLT 违约的请求进入 relegated queue，低负载才机会服务；不能把延期当作按原约成功，也不能从正文推出强排空/不饿死保证。轻量 random forest 由 Vidur profile 拟合，调度原件描述不等生产鲁棒性或第三方复现。

[§4 Tables 1–3、Figs.7–12](https://arxiv.org/html/2503.22562v1#S4)：作者实验是 Llama3-8B 单 A100 80GB、Qwen-7B 两 A100 TP2，ShareGPT/Azure Conv/Azure Code 保留输入输出 token 数但到达用 Poisson，三类各三分之一。最严档 6s TTFT / 50ms TBT，另外 TTLT 600s / 1800s；分池基线最严档 chunk 256、其余 2K，共池 FCFS/EDF 固定 256。Fig.7a 对均分 50 QPS、总违约 ≤1% 推算 A100 需求，作者报 13–32% 节卡，不是所有负载下 32% 的吞吐/费用提升；Fig.7b 是另一个四小时 Azure-Code 共池 goodput 对照。Table 3 固定全为重要请求，逐层加 DC、ER、HP，容量 2.75→3.30→3.60→3.65 QPS；在 6 QPS 总违约 100%→74%→26%→16%。这样可区分动态块与其余策略，但非不同加入顺序的全因子消融。突发实验 2/6 QPS、每 15 分钟换挡，各类随机 20% 低优先，图表报告总体 8.64% 而 §4.3 文字 8.75%，均为约 9%，重要请求为该次对照的 0%；不报告生产承诺。Fig.12 的激进短作业倾向使长作业违约更差。精度未在上述设置明确，不补造；线上 predictor drift、分档饥饿、回退、延期负债和完整请求分母均应另验。只采用当日 v1。

### Ch56 写前拟案（PRE）

首批独立证据通过，不等于授权写书。唯一 owner `INFER-SCHEDULING`；拟在 [Ch56 从静态优先级到可消费的 SLO 预算](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算) 插入一段，原文不重写。以 `SF-2025-ARXIV-2507-17769` 段末为上肩、MoE 段开头为下肩：

- **上肩（当前 304、306 行）：**“同一个模型的服务实例也可按请求的期限分档，而不改变模型或 Prefill/Decode 分工。”原段给宽松类单向跨池借容、分档排空与隔离回退；首 token 绝对期限和后续累计期限不等于逐 token 固定间隔。新段转入不跨池的情况，不重讲期限定义。
- **下肩（当前 308、310 行）：**“若请求本来允许降级，剩余预算还可以改变这一轮实际做的计算，而不只是选择在哪条队列等待。”原段转向 MoE 组专家、更改结果与独立质量验收；新段只改等待与接续状态，不被误读为计算降级。
- **不重复的边界：**Ch56 当前 133、335 行已经把 Decode 余量分给 Prefill；本段不以此为新贡献。当前 227–232 行的主动 cancel 释放状态，234 行的外部持久队列保留上游工作，两者都不是同一 replica 内保留 Prefill 请求以待机会服务。

**拟插入全文（一个正文段）：**

> 同一 replica 内若同时承诺严格与宽松的请求期限，除了按活跃 Decode 的期限余量限制本轮 Prefill 量，还可把待做 Prefill、已经或预计本轮会错过原 TTFT／TTLT 的请求转入机会服务队列，等有余量再继续，优先把本轮资源留给仍可能达标的请求。这既不是取消，也不是把原期限改成宽松档：[Niyama 的受限对照](https://arxiv.org/html/2503.22562v1#S3)给出了这种延期动作；即便稍后完成，仍在原请求档和原 SLO 分母按受影响的期限记违约，另记延期债的积压、队龄、排空、未完成与低优先级饥饿，不以事后完成替换按时交付。保护哪些请求由服务合同决定；预测、重排与积压都付成本，有限负载实验不能保证硬期限或延期队列总能排空。余量预测不稳、延期不被允许或无法守住公平边界时，保固定小 chunk、保守准入／明确拒绝与隔离分池。<!-- source-family:SF-2025-ARXIV-2503-22562 -->

[PRE 和实际 POST 已通过](INDEPENDENT.md)。已按回执收窄措辞并单段写入 [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)（验收时 308 行），上下肩未改；目标章 `git diff --check` 通过。

## Entropy-Aware Branching v1：标准审阅

[§3–5 Table 1–2、Figs.3–4](https://arxiv.org/html/2503.21961v1)。当 next-token 熵与 varentropy 同越阈值才触发 top-K 局部分支，支内 greedy 到标点或长度上限；同时只有一个分岔在运行，外部 PRM/指令模型择一路继续。触发和选路是两个算子。A100 上的 Llama 1B/3B/8B，Table 1 用 K=5；1B 的 MATH500 用 70B 裁判 40.08→38.00，换 8B PRM 则 42.00。Table 2 在 CFA II：1B 的 24.43 greedy 对自评 23.28、纯熵/varentropy 选路 23.50，70B 为 26.14；较大并不必然更好，3B 上 PRM 31.81 高于 70B 的 29.55。图 3 改分支数的准确率并非单调。§5.4 的每题分支次数是工作量代理，不是匹配候选、总 token、裁判或墙钟预算的 Best-of-N/随机分岔强对照；paper 未把被丢后缀、KV 状态和额外裁判的账结清，不把 aggregate gain 归给熵单项，也不外推金融或通用推理能力。

Books 已有覆盖（独立通过）：`MODEL-SAMPLING` [Ch20 共享前缀、搜索前沿与局部变体](../../../../../books/part-02-model/20-sampling.md#共享前缀搜索前沿与局部变体) 已有高熵前缀分叉作为预算选择、正确性由外部 verifier 负责、废弃分支与 KV 计费，且区分共享前缀与独立样本。本例具体是在线重复局部分岔而非事后重开，但分支数量不等于生成 token、裁判或等墙钟预算；Table 2 的 8B PRM 优势也只在部分基座。留作裁判反侧证据，不加书段。

## EDU-PRM v1：标准审阅

[§3.1–3.2、§4 Tables 1–2](https://arxiv.org/html/2503.22233v1)。高熵位置设边界，排除某些数学符号造成的伪分岔；在候选节点从 top-1、top-2 延伸训练数据，再用 Monte Carlo 终答正确率为过程 slice 产软标签、联合 outcome 数据，训练只在指定标签位置计损。这同推理时外部模型选路不同。§4.1 的 7,500 是 MATH 输入问题数，每题最多 120 候选，另报 723,000 问答对与 682,000 过程 slice，合成约 1.4M instance；还依赖 Qwen2-7B 生成、Qwen2.5-72B 二次验证及 GPT-4 评 BoN。Table 1 Qwen2-7B 同 Bo8 时 EDU-PRM 71.1、Qwen2.5-72B-PRM 71.6；L1 96.1 对 94.1、L5 46.7 对 47.9。作者的 7,500 对 500K 是 query 口径，不核作时间或 FLOPs，未隔离熵切分、软标签、联合 ORM、模型判分各自贡献；§4.3.1 将从 MATH test 取的 1,000 同时描述为用于训练/测试，不能据此承诺严格独立的过程准确率，终答好也不认证步骤正确。

Books 仅报告（独立通过）：`TRAIN-RLHF` [Ch31 Process Reward 必须携带有限证据强度](../../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) 已明确 continuation 通过率与步骤真值分离，并列固定候选 BoN 与首错定位。可追加的具体差额只是模型不确定性选步骤边界；由于 v1 无等标注预算下的分段单项对照，不能证明语义切分或错误定位改进，因此仅报告该 proxy 与 query/rollout 账本，不改章。

## 二批作者证据

二批[准入和版本事件](DISCOVERY.md#原榜第二批定位)与作者证据均经[独立签收](INDEPENDENT.md#二批准入证据与-books-判断)：两项已有覆盖、两项新作及两项修订仅报告。下文保留原比差和证据范围，不是整日验收。

### Skip-Vision v1：标准审阅

[精确 v1 PDF](https://arxiv.org/pdf/2503.21817v1) 19 页（已实取完整文件）。§4.1–4.3/Fig.4 先选择并合并相似视觉 token，训练让标记位置跳 FFN 而不等同于把这些位置从因果注意力中删除；训练学汇总 token。推理将标记位置的 KV 从初始缓存移出再解码，不能把少算训练 FFN 与少读解码 KV 合并成同一增益。§6.2 是单 A100 的推理 latency 毫秒口径；Table 4 的同前缀模型 w/o SK→SK 为 LLaVA 103→90 ms、HD 310→250 ms、CoS 126→90 ms；第一组 103→90 与表列 −9.7% 不一致，只留原数。HD Avg 43.7→43.5、OCRBench 34.5→34.1，CoS TextVQA 63.9→63.7：保真并非逐项不退。§6.5/Table 2 的整套训练／视觉 token 数变化不是只切 KV 的消融；未验证分页 bytes、尾页压紧、服务并发或不重训迁移。

Books 建议仅报告：`INFER-KV-CACHE` Ch45 当前 437 行已有视觉 token 上游状态与逐层跳算边界，839 行区分 Prefill 重要性与未来 Decode 查询，148 行分别验逻辑保留与物理回收。增加的是训练时 FFN 跳算与汇总 token 给这组固定 SK 的适配，但原实验不能为未训练模型、跨任务或物理回收新增规则；保完整 KV 和独立细节任务回归。

### Local Normalization Distortion v1：标准审阅

[§2、§3.1–3.2 Prop.3.1、§6.2、App.D](https://arxiv.org/html/2503.21929v1)。固定起点、长度及同一 Top-k/Top-p 合法路径支集：局部法给每步在前缀保留集合内重归一，`q_local(x)=p(x)/∏_t Z(x_<t)`；全路径条件法 `q_global(x)=p(x)/P(合法完整路径)`。`Z` 是此步保留的原质量，通常依前缀。支集相同不保权重相同；该式不把局部温度与全路径取幂混成一个算子。对于零温单路径应分别要求逐步最大、全局最大唯一或声明 tie 规则。正文温度 Corollary 的加性项与其定义所示原始概率比不可互换，不采该式作实现规格。实验为 Llama2-7B 单 A100，只从 `The ` 短前缀生成 15 token，以原模型 NLL 和样本熵比较，不是人评或任务正确性；常用温度的全局 rejection 因拒绝率过高没有做出结果。

Books 已有覆盖建议：`MODEL-SAMPLING` [Ch20](../../../../../books/part-02-model/20-sampling.md) 当前 76–78 行已有 greedy 反例，689–693 行已列逐 token 温度的路径分母，795–801 行以两分支给出同 support、不同完整条件概率及其成本；不新增同一公式或扩大适用范围。v1 对 Top-k/Top-p 具体代理的反侧留在报告。

### CoT-VLA v1：深入审阅

[§3/Alg.1、§4.1–4.4 Tables 1–3/Fig.6、§5](https://arxiv.org/html/2503.22020v1)。指令与新鲜观测先到，因果生成预计的子目标图；动作块各 token 用组内全注意力读共同图像条件。下一个 chunk 再取观测并预测；不是用物理反馈验证每个并行动作，也不是严格因果解码的等价并行。LIBERO Spatial/Goal 用同 VILA-U 依次加入 action chunk、hybrid attention、视觉条件；与不同基座/预训练数据的总榜对比不等纯视觉条件差额。Bridge Table 2 每类 10 次、部分完成也计分，OpenVLA→本方法视觉 75→65%、语言 75→70%，运动 45→60%、语义 40→50%；Franka Table 3 两个分布外任务各 5 次，把生成图换成示范真图为 20→60%、0→40%，是 oracle 干预诊断，部署得不到，不证明开放物理安全。§5 生成 256 图像 token，chunk=10 的配置报告约 7 倍减速，随动作粒度、缓存和硬件重验；某些抓取还受固定动作块限制。

Books 已有覆盖建议：`MULTIMODAL-EMBODIED-VLA` [Ch26 Full-horizon Multimodal Trace 是 Versioned Proposal](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#full-horizon-multimodal-trace-是-versioned-proposal) 当前 2165–2173 行已有新观测验证、局部目标图、连续条件及执行 owner。单一生成图替换是该原则的明确实机反侧，不要求新增知识 owner 或采为越权验证。

### Seed RLHF Data Scaling v1：标准审阅

[§3.1–3.3、§4.1/§4.3 Table 3、§4.4](https://arxiv.org/html/2503.22230v1)。可判任务用 RTV 与带参考的 GenRM，其他任务依学习代理；先把 ~1M 原 prompts 与 ~5M 新 prompts 组成跑池，用小基座初始 PPO/每域标准化筛 bottom 10%，再同原集训练；大基座复用筛选，不重跑。课程先代码、加数学、最后混合，不把初始 PPO 与最终低分误作可靠难度或真值。~25B/~150B 不是跨任意模型的规模律。Large V2.0 Table 3 overall 34.0→35.1（Pre-PPO）→35.4（加课程），但 OOD 37.9→37.1、Logical 31.3→31.2；Fig.8 较宽取样比例也不是单调收益。混合 verifier 比较不等同对全任务施加同一判据，edit distance 是多样性代理；多次 PPO、评分、探索和预算均未被 prompt 数覆盖。

Books 仅报告建议：`TRAIN-RLHF` [Ch31 可验证课程](../../../../../books/part-04-training-system/31-rlhf.md#从固定任务到可验证课程) 已有可验证性、任务覆盖与训练课程三者分开。用相对低奖励筛候选是该组合的有限实现；原 score、任务构成和预算混杂，未证明该排序是可迁移数据选择规则，保固定任务池/独立指标。

### Self-Rewarding LMs v3：评估人口纠错

对读 [v2 §3.1.1](https://arxiv.org/html/2401.10020v2#S3.SS1.SSS1) 与 [v3 同段](https://arxiv.org/html/2401.10020v3#S3.SS1.SSS1)：Open Assistant 的 EFT judge 评估样本由 531 更正为 541，EFT train 仍为 1,630，不是 IFT 的 256、不是 AlpacaEval 的 805，也不是 App.C 另一处的 AIFT 541 对。评价表字段相同，不能推实际重跑、重算或增加模型能力。`PLATFORM-EVALUATION-SYSTEM` [Ch66 Judge Agreement 不是单一数字](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字) 已要求绑定人口和排除口径；仅报告纠错，不重复评分、不改书。

### DeltaProduct v3：新增实测成本

[v2 §3/§5](https://arxiv.org/html/2502.10297v2) 已有按 token 展开多次 rank-one/Householder 更新、投影成本、单一原 token gate `g_i` 后跟 `n_h−1` 个 1、两层二面体构造和 32768 长度外推。[v3 Appendix B–C](https://arxiv.org/html/2502.10297v3#A2)只把 gate 作用于旧状态转移写显式，新可用证据是 Appendix C 的 L40 BF16 单层：batch 4、宽 1024、8×128 heads、`torch.compile`，长度 64–8192，先预热 3 次、再报 200 次平均。在 8192，1/2/3/4 次更新约 6.0/10.644/15.27/19.86 ms。不能当 decode TPOT、整网吞吐或证明新结构等费；新增投影、KV/显式历史替代、梯度和任务损失仍另验。`MODEL-LONG-CONTEXT` [Ch22 定向编辑](../../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行) 的当前 838–869 行已经把容量、稳定性、训练并行及 kernel 拆开；本次只增加该微基准测点，建议仅报告，不重复评分。

## 三批作者证据

以下与[准入和抽检清单](DISCOVERY.md#三批准入与抽检请求)分开；是作者建议，不是独立判定。

### Inference-Time Pessimism v1：深入审阅

[§2–4 Eqs.7/16–21、Alg.2–4](https://arxiv.org/html/2503.21878v1#S4)：固定 prompt，候选独立采自 reference，sample-and-evaluate 只看到估计奖励，比较依赖 reference 对 comparator 的二阶覆盖和 reference 下奖励均方误差。BoN 上界同时有覆盖不足和随 N 放大代理噪声两项；强均匀覆盖、调好 N 时普通 BoN 仍可合理。χ² 正则对同一标量 reward 的目标比例为 `ReLU((r_hat−lambda)/beta)`，先估归一阈值，再用有上界的接受概率从 reference 提议；不改变主干权重。§4.2/Eq.20 脚注 5 将“scaling-monotonicity”明确限定为足够预算后不跌破同一个理论下界，实际表现可以随 N 下滑而不穿界；不是逐次单调、任意 reward 不被骗或可直接设一个生产 β。

[§5 Table 1/Figs.1–2](https://arxiv.org/html/2503.21878v1#S5) 用每 prompt 预生成 20K 答案的 bootstrap，实证重用归一和拒绝样本，Fig.1 未接受时回 BoN；并非两独立生成批次的端到端等墙钟。Phi-3-Mini/GSM8K 的表值为相对基座准确率增幅：OASST 下 BoN −5.61、Pessimism 0.87；ARMO-RM 下 13.12 对 12.44，平均并非全胜，绝对准确率和统计显著性另算。Books 建议仅报告：`MODEL-SAMPLING` [Ch20 选择目标与选择后分布](../../../../../books/part-02-model/20-sampling.md#选择目标与选择后分布) 675–685 行已区分数值期望与胜率、覆盖与代理极值、目标偏移与实际预算。此次窄证据是 χ² 目标和有限预算保障的具体构造，未能证明更换现有分支的部署净收益，也不把数值 regret 界转签给胜率章节。

### Samsung CMM-H v1：标准审阅

[§II-B、§IV、§V-B Fig.9](https://arxiv.org/html/2503.22017v1#S5.SS2)：FPGA CXL 1.1 原型把小 DRAM 作 NAND 的硬件 cache，上层见到一致的载入接口，介质不变成 DDR5。论文确有 LLaMA 3.2 1B CPU 负载，约 4740 MB footprint、LLC miss 高至 97%；Fig.9 读数按同线程本地 DDR5 归一为 token/s。作者在 CMM-H 线程扫描报 4 与 32 线程分别 4%／48% 吞吐慢化并观察原型带宽在 4 线程已饱和；不把这句话读成 DDR5-R 是无损，也不以一次近 DRAM 可达证明低尾部。`INFER-GPU-MEMORY` [Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md) 497–513、736 行已有 CXL、容量/带宽/访问模式及传输分账。此实验不是 GPU KV offload、权重/缓存分别下沉、并发 TTFT 或商用品实测；仅报告该 CPU 反侧，保本地热层与独立负载测试。

### EdgeInfinite v1：标准审阅

[§3.1.2–3.2/Alg.1、§4 Tables 1–2/Fig.3](https://arxiv.org/html/2503.22196v1)：每段过期行先进入有限关联矩阵和归一状态，常驻 sink、recent window 及未满段保持显式；达到边界时重新运行近窗，短输入绕过旁路。只训练 MLP 和可学 gate（原文 0.15%，不是每 token 动态 router），不保证可寻址地恢复淘汰 KV。BlueLM-3B/LongBench：整体 24.20→25.71，但单文档 QA 平均 30.05→23.50，合成类别 11.67→11.17；本文经验平均 KV 约 1524 token，不是所有时刻的物理字节峰值。Fig.3 限 TTFT／显存，未报告同服务 TPOT、长生成窗口重算或无限准确回读。`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md) 838–851、1068–1070 行已分有限 recurrence、显式 Attention、读出门控和记忆所有权；建议仅报告有限开销及精确回读反侧，仍保 FullKV／显式局部注意力。

### Firm or Fickle? v1：标准审阅

[§3.3–3.4、§5、Appendix E](https://arxiv.org/html/2503.22353v1#S5)：检查先答对问题在固定反复挑战和洗牌排列的不同追问下是否掉到错误、再恢复；不是一般多轮首答能力，条件人口应按模型看。PWC 对早轮加权；CARG 把固定回答标记加答案 token 的几何平均概率写入后续历史，不是从人工事实取得的置信度。§5 的 CARG 轮均 0.7482（std 0.0058），对默认 GPT 0.7134（0.0157），但原 §7 限静态预置追问、估计信号未语义校准；稳住原答案不能代替遇到新证据纠错，另保原题总人口、R1、正确→错和错→正确分项。`PLATFORM-EVALUATION-SYSTEM` [Ch66 多轮上下文与意图变更](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多轮评估要区分-context-length-与-intent-supersession) 已将历史及真实变更纳入输入身份；仅报告此受限稳定性测量，不给 CARG 开放域真值责任。

### Long-Tail Crisis v1：具名反证深入

[§3.1–3.5 Table 2、§4.1–4.4 Figs.3–9](https://arxiv.org/html/2503.22426v1#S4)：GPT2-XL、WikiText-103 原切及刻意增加低重叠的重切，用最后 FFN 输入历史作 key、下一 token 作 value；l2／FAISS IVFPQ、k=1024、温度 10、混合权重 0.25。总体 PPL 原 14.37→10.74，重切 17.30→15.68，但在重切中数据库低频**目标 token** 的 kNN 概率常低于 base，许多检索列表没有目标，低频邻域污染与 PQ 重建误差较大。上下文 n-gram 频率另统计，不能代替目标频率。PQ 误差与增益 Pearson −0.20/Spearman −0.16 只是相关，不证明全因量化或更换精确索引必可修复；OpenWebText 频率只是 GPT-2 预训语料代理。`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md) 574、932 行已有长尾召回独验与 PQ 排序非精确；本实验是 next-token 概率混合而不是文档证据读出，建议仅报告此反例，不改文档 RAG 结论。

### Unicorn v1：深入审阅

[§3.4–4.2、§5.1–5.2 Table 1–3](https://arxiv.org/html/2503.22655v1)：用训练文本扩写 caption，利用已跨模态预训的 LLM2CLIP 制备中心化的文本向量，在此域训练 LLaMA3-8B 与 projector；部署侧读真实图像 encoder，v1 §4.2 明写减去**测试图像表示集合的均值**。这不是测试标签泄漏的证据，但依赖整批目标域统计，不等只有单请求或预先冻结独立均值能有同一结果。Table 3，同本模型有／无 transfer 的 MMBench 52.4→60.0、MME-C 256.7→291.0、MM-Vet 23.3→24.5；MMBench 未达不同训练方案 LLaVA-v1.5-7B 的 66.1，不能从局部提升推出真实配对监督过时。1.2M caption 与 471K 指令并非同一训练阶段；报告 API 合成、缓存向量和训练费用分开，未把图 encoder 既有代价算成训练期零。`MULTIMODAL-REPRESENTATION` [Ch23 表示生产者的目标与来源](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) 和该章 3443 行已有表示来源、适配边界及使用测试集合的 transductive 路径；建议仅报告合成训练与部署读口差额，不改变可独立冻结的发布合同。

## 第四批修订证据

以下为本次 Replacement 的作者差分，不重复评分；旧版不移归属。待实际独立确认。

### DyCoke v3：误差口径与少帧反侧

[v2 §4.1–4.4 Tables 3–4](https://arxiv.org/html/2411.15024v2#S4) 已有两阶段压缩、7B 单 A6000／0.5B 单 4090、16/32 帧的 MVBench 单 token 开销，以及长输出 VideoDC 的速度/质量差额；不把它们冒作 v3 新测。精确 [v3 §4 Table 3、Appendices D–E](https://arxiv.org/html/2411.15024v3#A4) 增加准确率的 ± 项并修改中心值。例如 16 帧 7B `K=0.7` v2 57.50→v3 57.45±0.18，v3 Full 57.58±0.11；对读 v3 PDF 表、方法与附录未确认 ± 是 SD、SE 或区间，也不据其推断显著性。16 帧该组仍是 1.19→0.85 s、27→19G，非新速度。新增 D 给 8/16/32 帧，少帧时压缩更易损伤，不能从 32 帧附近配置推出信息充足；E.1 的每步指定层仍付显式分数，未给 Flash Attention 完整配对计时。`INFER-KV-CACHE` [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 已区分 839 行未来查询与剪枝预算、148 行物理释放；仅报告误差／工作点修订，保完整帧与 KV 退路。

### RILQ v3：校准耗时纠错

[v2 Table 10](https://arxiv.org/html/2412.01129v2)→[v3 Table 10](https://arxiv.org/html/2412.01129v3)：LLaMA-2-7B、2-bit RTN、rank 16 的 `1024 × 512` 一格 1h→1h37m，WikiText2 9.51/C4 11.50 不变。默认 `256 × 512` 仍 37 分钟、10.04/11.79；不能拿该修订改写默认开销，也不是训练吞吐或推理速度。另一个 `512 × 512` 仍 1h。保表中时钟／模型／校准量，不抄原文笼统的 7 小时为所有扩量成本。`INFER-TENSORRT-LLM` [Ch49 修正预算](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#修正预算要同时绑定-rank位宽与校准顺序) 已区分 rank、位宽、校准与实际融合成本；建议仅报告纠错，不改 Books。

### GPU TEE Overheads v2：单设备校验新增

[v1 §V–VI](https://arxiv.org/html/2501.11771v1) 已有多 GPU DDP 的模拟开销与分阶段计量。精确 [v2 §IV-C、§V-B、§VI](https://arxiv.org/html/2501.11771v2#S5.SS2) 将模拟与验证分开：单台物理 H100 CC-ON 对 ResNet/BERT/GPT，作者实现 607/422/183 ms/iteration，实机 601/415/187；报告约 1.1% 是作者汇总，第三组绝对相对误差约 2.1%，不能当每项上限。多设备用重写的防护原语做模拟，没有给真实 CVM 多卡验证；§IV-C 的 PP/FSDP 与树节点负担是讨论而非测量，也不以此宣布 ring 一定优于 tree。`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) 的通信成本与 overlap 仍需逐拓扑重验，信任边界交 Ch72；仅报告实测/模拟校验差额，不发布机密性／真实性保证。

### VADAR v2：oracle 人口及对照更正

[v1 §4 Table 2](https://arxiv.org/html/2502.06787v1) 已有自动 oracle（CLEVR 真实场景标注）与人工判程序（Omni3D）。[v2 §4 Table 2](https://arxiv.org/html/2502.06787v2) 才明确 Omni3D 为 50 queries 子集，并加同题 VLM 对照：GPT4o / Claude3.5-Sonnet 两列总计为 CLEVR 58.4 / 58.9、Omni3D 53.7 / 59.3；旧 VADAR oracle 总分 83.0 / 94.4 未变。这里只检验给定标注／人工判读时的程序可行性，不能给真实视觉读出或全 benchmark 同样结论，也不把表中均值按 50 题倒算原始正确数。v1 已有 normal VADAR 结果，不能用 oracle 成绩替换。`AGENT-TOOL-CALLING` [Ch78 参数化 Tool](../../../../../books/part-07-agent/78-tool-calling.md#参数化-tool-只优化稳定目录执行权仍留在显式-contract) 的生成提案与执行验证、`PLATFORM-EVALUATION-SYSTEM` Ch66 的人口冻结已有分工；主 owner Ch78，建议仅报告评测口径，不把更强程序合成当执行成功。

### ReWind v2：补充短视频对照

[v1 PDF 补充材料](https://arxiv.org/pdf/2411.15556v1#page=11) 与 [v2 PDF 补充材料](https://arxiv.org/pdf/2411.15556v2#page=11) 均有预训／指令微调／评测披露及 WebVid2.5M/Panda-70M 统计（v1 Table 10→v2 补充 Table 2）；先前从 v2 HTML 不展示补充材料推成“删除”是误判。实际新差分为 v2 PDF 补充 §1/Table 1 的两套短视频 zero-shot VQA：ReWind MSRVTT-QA accuracy/score 为 56.9/3.4、MSVD-QA 为 69.3/3.8，分别低于 LLaMA-VID 的 58.3 accuracy 和 MovieChat 的 75.2 accuracy；MSVD score 与 MovieChat 3.8 持平。不把 score 当正确率，不由跨模型、视觉 backbone 和数据不同的表推论 memory 仓独立贡献。MovieChat-1K 的 80.6/57.2（global/breakpoint accuracy）与 Charades-STA 主表不变。`MODEL-LONG-CONTEXT` Ch22 已分有限压缩状态与显式注意力；仅报告新版对短／长视频的适用边界，不重发或迁移旧结果。

## 执行与诊断作者证据

### REMAC v1：标准审阅

[§IV-B–C、§V Tables I/II](https://arxiv.org/html/2503.22122v1#S5)。动作前以 VLM 读新图检查可做性，失败理由进入高层反思；动作后以新图检查是否完成，失败优先重试低层但要重看前置条件，因为失败动作也可能已改变场景，原文不把后条件失败都归给计划。RoboCasa 四个厨房任务×四设定、每组 10 随机初始化，受专门低层策略、观察和模拟约束。单机器人 RE→双机 REMAC 的 DefrostInBowl，Table I 时间列 11.5→9.7 s 但 TSR 50%→40%、完成率 87.78%→85.71%；不能从 aggregate 速度/单机基线给并行策略统一安全收益。初始计划长度只计成功且两并发子任务合一个长度单位，非总工作量。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 当前 2185、3440 行已有新观察的完成授权、前置条件、失败需独立处置；建议仅报告受限控制边界与失效传播，不改书。

### Landscape of Thoughts v1：标准审阅

[§2.2–2.3、§4、Apps.B.1/B.4](https://arxiv.org/html/2503.22165v1#S2.SS2)。把每个路径前缀对各选项的条件困惑度归一成特征再画 t-SNE；一致性是和路径最终最小困惑项一致，不是同 gold 或物理因果。§2.2 可视化跨题把正确项移到同一坐标，必须标后验。§4 另以随机森林组合状态特征和末状态一致性，对完整候选加权投票；论文报每数据集 20 训练题和 50 可视化/测试题、十路径等候选而非同 forward 预算，且部分跨域转移无益。§4 未明确这个评估构建如何排除 gold 对齐坐标进入测试期；只记录作者数字存在，不据此断言确有泄漏或采用轻量 verifier 的推广优势。`PLATFORM-EVALUATION-SYSTEM` [Ch66 表征审计](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表征审计必须先消除模板混淆再谈因果) 已分观测代理与因果；建议仅报告诊断用法和测试输入资格，给出可复核的无 gold 锁定版及匹配预算才重开 verifier 正面结论。

点验论文指向的作者仓：[窗前可核源树中的 `landscape.py`](https://github.com/tmlr-group/landscape-of-thoughts/blob/8471a4e20f25fa119cfa19e5b773fc8d8e28d65d/lot/visualization_utils/landscape.py#L43-L79) 确实读取 `answer_gt_short` 分色；相应提交时钟不是公开时钟。仓 Releases 为空，点验 `main.py` 与同树的可视化入口没有取得 v1 §4 随机森林训练／测试的可对应执行配置；已见 Tree verifier 文件名也不等该随机森林。该检查只证可视化有 gold，不证 §4 测试也使用它；正面增益继续隔离，不阻塞诊断部分。

### WorkTeam v1：标准审阅

[精确 v1 PDF](https://arxiv.org/pdf/2503.22473v1) 16 页，实际取完整 2,556,450 bytes。§3–5/Fig.2 由 supervisor 解析意图，orchestrator 选组件及依赖，filler 取描述/模板再填参数；Qwen2.5-72B agents 与训过的 SentenceBERT、LLaMA3-8B tools 同时参与，不将总差归 agent 数。Tables 1–3，3,695 条工作流分为 3,380 训练、315 测试（263 创建、52 修改）；完整 52.7% EMR、88.9% AA、73.2% PA，去 supervisor 的 49.8% EMR 说明简化仍可工作。EMR/AA 分母是测试样本，PA 是参数；都是与标注匹配，不是执行成功、等价流程接受或生产权限。`AGENT-WORKFLOW` [Ch81 Logical Plan 与 Physical Schedule 必须分别验收](../../../../../books/part-07-agent/81-workflow.md#logical-plan-与-physical-schedule-必须分别验收) 已保流程资产、参数与实际执行边界；建议仅报告结构/参数对照，不新增 Books 规则。

### Make Some Noise v1：Cross 标准审阅

[精确 v1 §III–V/Tables I–III](https://arxiv.org/html/2503.22275v1) 与 [MSR 正式同稿条目](https://www.microsoft.com/en-us/research/publication/make-some-noise-towards-llm-audio-reasoning-and-generation-using-sound-tokens/)同作者同 0.23 kbps 实验，后者列 ICASSP April；[MSR 原型报告页](https://www.microsoft.com/en-us/research/video/make-some-noise-teaching-the-language-of-audio-to-an-llm-using-sound-tokens/)标 2024-08-22，叙述 0.293 kbps/Llama7B 与质性分析；保为早期同线，不宣称因果 VQ+LoRA 在本窗首创，本窗只收 v1 的正式配置和比较。0.23 kbps 的词表接入 Vicuna 1.5 7B、可训练新 audio embeddings 与 LoRA；因果 encoder 不使无因果注意力的 DiT 重建或整体语音系统已支持流式。固定架构 VQ+FM 对 MSE 版本，VCTK 重建误差 0.7435 vs 0.7330 反退，FMA 音乐则 0.5197 vs 0.7150。Table II 对 LTU，AudioCaps FENSE 0.35→0.40，ESC50 0.44→0.19；音频生成只展示样本，没做正式评价。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 4777 行把语义与声学信息分账、4845 行分开 token 数与训练权重；建议仅报告受控反侧，不以极低 bitrate 批可懂/流式语音、生产成本或新 Books 段。
