# Evidence in progress — Daily 2025-03-18

北京 03-17 原榜的 v1。以下是作者第二批证据与采用边界；[独立正式回读](INDEPENDENT.md#第二轮九项正式证据回读)另载校正，不能从单项证据推断整日报已验收。

## GuideDiffuSeq

[v1 §§2.3、3.3、4.1.1–4.1.4](https://arxiv.org/html/2503.10683v1)：连续的候选 embedding 必须按词表落到离散 token。把随机近邻用于每个反向步，比只在末尾随机投影多了一个逐步改变轨迹的控制；CFG 是条件与无条件预测的差分，并非这个温度的别名。5 步 QQP 的无/硬 clamping 对照，BLEU-4 30.75→34.24，self-BLEU-4 59.54→81.76（后者越高越同质，跨五个 seed）；Fig. 2 查相近多样性下的收益，Fig. 4 线性强度日程最高点改善但并非处处支配恒定日程。CFG 多一份模型求值，clamp-before-cfg 还需两次 clamping；文中没有线上可比 TTFT/SLO。v1 §4.1.1 写 argmax 正距离，和“最近”不相容；[作者现可见固定提交 utils.py L34–56](https://github.com/zzbuzzard/GuideDiffuSeq/blob/d31cf6b0f9d21e8a23a93dbd1cff0482f906f2cb/utils.py#L34-L56)分别是 argmin 与 negated distance，支持文字语义，不证明是每张历史图所用版本。保留公式差异，不照抄；同义改写的有限权衡先只报，不改通用 AR 采样。

## AR Video Diffusion 误差分析

[v1 §4 Eq. 4.1/4.4、Theorem 4.5、Prop. 4.6、App. L/M/N.1、§5 Table 1/2](https://arxiv.org/html/2503.10704v1)：短片的边缘质量可因重复初始化、score 与离散化误差累积退化；跨片过去与未来不一致则另有给定当前 input/reference 后的条件互信息。Eq. 4.1 印等号，但 App. L.1 Eq. (L.3) 由数据处理把最终干净视频 KL 上界到扩展轨迹联合 KL，只有后者做链式分解；此处只采上界的分工。App. L.2 的短 clip 证明展开限无 reference。离散二值简化只观测边缘对 `(X,Y)` 和 `(Y,Z)`，附录 M 构造这两对同分布但联合 `(X,Y,Z)` 不同的两种世界，只证明最坏情形；不采用正文把 supremum 移给任意单一 `P` 的概率说法。如果旧历史和输出在输入给定后已条件独立，该项为零；增加同一历史的确定统计量不增加该项，不保证有限模型同等收益。DMLab 的 Prepend-112 在 48–112 检索率 0.23，Prepend-48 与 CrossAttn-112 均为 0；Prepend 48 帧压到 32 槽在 16–48 得 0.28 对未压缩的 0.32，远距仍为 0。Minecraft 长距段历史 112 vs 48 的 prepend SSIM 0.55 vs 0.35，但近段 0.72 vs 0.74。非物理真值或实际成本指标。Ch25 待写前复核具体诊断手顺，不预签实际写入。

## ZeroMerge

[v1 §§3.2–3.5、4 Tables 1–2](https://arxiv.org/html/2503.10714v1)：头级预算保首/近及高贡献项，把余下 K/V 合成带占用数的 residual 槽，logit 加 `alpha log w`。平均合并 key 且 `alpha<=1` 时，指数和的 Jensen 上界只说明固定 query 的未合并项归一化权重不减少，不能推出 V 聚合、后续 query/采样无损。A800 80GB 单卡、Llama2-7B FP32、合成文档 QA、表口径 4096+4096/batch 4/greedy，5% ZeroMerge 与 FullKV 为 77.0 vs 62.4 tokens/s、212.7 vs 262.1 s，同表 H2O 43.9、LESS 15.0 tokens/s；SLO 和在线请求到达 Not Disclosed。另一个质量实验 XSum，5% Llama2 ROUGE-L 25.72 vs Full 25.50，而 Falcon 12.73 vs 22.39，不把两个模型和性能实验合并。Table 1 batch 16 的 178.36 s 与正文 116.2 s 冲突，均不作为本结论。Ch45 已有重编码/合并失真和实际净收益约束；本项局部算法数据暂只报，不用 abstract 的“一般 5% 无损”。

## AttentionRAG

[v1 §§3.1–3.4、4.1–4.4、5.1/5.3、App. A/B](https://arxiv.org/html/2503.10720v1)：用问题/可生成的 answer hint 为独立原文 chunk 造一个 focal token，`none` 可直接丢 chunk；汇总 attention 后选 top-k token 所在整句，因此 anchor 猜错和多跳句子丢失是额外漏召回路径，并非缓存近似。三次运行平均，BABILong 4K qa1、Llama-3.1-8B-Instruct 生成时，Table 2 命中 0.53（5.6×）对原文 0.71（1×）、LLMLingua2-large 0.49（3.3×），不是统一 token 预算；GPT-4 对照答案裁判也不是证据回收率。Table 5 固定 chunk 300，top-k 5 到 15，TriviaQA EM 0.80→0.87、3.2×→1.9×。先付 hint 与分块原文 forward 才省下游输入，§5.3 没有完整硬件/precision/并发/SLO 等价的端到端计时，可用压缩率而不签加速。与主线已有“检索、裁剪、生成、证据不足回退”比较后，暂只报这种以生成条件指导裁剪的局部实现及失败。

## AdaLLaVA

[v1 §§3.2–3.5、4 Tables 1–3、§5](https://arxiv.org/html/2503.10905v1)：把相对 FLOPs 代理预算编码成 token，前半 LLM 读入内容和预算，后半执行按 block 或 head/MLP 组开关的计划；不能写成在线物理时间守约。作者 Table 1 的 prefill 统计在 MME，原 LLaVA 1.5 Vicuna-7B 是 8.6 TFLOPs，60% AdaLLaVA-L 为 5.1，TextVQA 58.2→47.7，ScienceQA image 66.8→66.9，不能用均分抹掉文字题反退。Table 3 比的是相同可选动作的概率/确定性选择器在 VQAv2 的局部预算，0.95 时后者成功率 96.1%，前者 100.0%；没证明新的在线负载分布、SLO 或 decode 性能。§5 把 serving 实现列未来工作；与 Ch56 scheduler 的 admission/queue 边界不同，且不等视觉 token pruning。只报特定配置，不采用算法级比例为 serving 指标。

## Condorcet 与 Nash 偏好

[v1 Definition 2.3、Theorem 2.1、App. C.2、§3 Assumption 3.1/Example 3.3/Theorem 3.1、§4.4](https://arxiv.org/html/2503.10990v1)：对固定 prompt 的有限回答，要求一个标量分忠实排列所有超过半数的有向边，存在当且仅当该严格边图无环（拓扑排序）；只要求 Definition 2.3 正文印出的单向 `r(a)>r(b) => p(a>b)>1/2` 时全分相等是反例，采证明实际要求的方向，不接受单向式作定理。无环也不保证 Bradley–Terry 能拟合概率强度。无平票和完整有限比较且未正则化的对称常和博弈中，胜过所有其他回复的 Condorcet winner 存在才有唯一纯 Nash；三个败者内部成环，不妨碍第四者全胜，故“有循环 => 必须混合”错误。§4.4 的比较由同一个 Llama-3-8B 标量 RM 派生，512 个持出题仍以该标量判胜；固定 prompt 后该代理不能产生严格多数环。不要把 Llama-3.2-1B-Instruct 小实验或独立均匀排名理论当真实人评成环/群体公平。Ch31 已覆盖标量排序、比较强度和成环不必无全胜者，本次无 Books 写入。

## JuICE

[v1 §§2.1–2.3、3.1–3.2、4 Tables 3–4、App. F](https://arxiv.org/html/2503.10996v1)：利用不同冲突类型上单 head 加权的目标概率变化，选择在各类型方向一致的小组；第一次无干预运行保存所选 head 输出，第二次把其缩放量加回相同位置，避免上游干预同时改变后级校准方向。Table 2 的联合干预目标概率 Top3 0.24、Top10 0.14，变多不单调。Gemma Table 3 较强 coherent 冲突列均值 JuNe 52.7→JuICE 73.4，但原无冲突 78.1 对 79.1，且 company founder 的 Type 1 JuICE 45.4 低于原 47.0；Table 4 的 proverb translation JuNe 67.1→66.8，整体上升不是每任务上升。只证明所测反事实输入/目标概率和数据准确性；上下文或参数来源并不因此变成真值，另一趟 forward/中间状态和校准必须计费。Ch15 拟核可复用差额是“同一 head 的功能归因随上下文、符号与其他干预而变”，不是写入固定 head 分类；先独立准入和核差额。

## FlowMo

[v1 §§3.1–3.5、4.2 Tables 4–5、Limitations](https://arxiv.org/html/2503.11056v1)：Stage 1A 联合训练 encoder 与有量化条件的流解码器，流目标、单步感知监督与 LFQ 约束共同决定码；1B 冻结 encoder，仍保 flow loss，但从 8 步 ODE 输出过感知损失反向训练 decoder，使量化身份不动而重构取样更偏向与原图相像的模式。ImageNet-1K 256² 同档 FlowMo-Lo Table 5 rFID 1.10→0.95、PSNR 21.38→22.07；Table 4 换 FSQ 的成对重构指标改善伴随 rFID 2.87→3.14，不合并两指标。训练反传用 gradient checkpointing，推理重构用 25 步而许多 GAN tokenizer 是单步；另训 latent 生成器的质量不从 rFID 直接推出。Ch23/24 已分码语义、解码训练与感知评价，只报这组固定码的证据。

## 动态稀疏检索的样本复杂度

[v1 §2 Definition 2、§3 Proposition 3/Theorem 4、App. A.2 Proposition 21、§§4–5](https://arxiv.org/html/2503.11272v1)：长度 `N` 的序列里，每个位置显式给出要读的 `q` 个位置（不同位置可不同），满足矩条件和可由两层网络近似的目标 `g`。用可辨地址码的单层 Transformer、`H=q` 个注意力头和范数约束的经验风险全局最小解，可把样本上界对 `N` 的依赖限制在对数级；不等计算量独立于 `N`。Prop. 3 的构造是被选输入的中心化平方范数之和，在 `d` 远大于 `q` 时给 `Omega(q)` 的逼近头数下界；App. A.2 的精确 `H>=q` 用一维构造且约束内容/位置的 QK 交叉块。不能照早期摘要说“任何单层少一个 head 都必失败”。稀疏平均一个 head 足够；简单版同一序列各输出复用地址时，论文 RNN 的样本上界也可近似不依赖 `N`，一般动态地址的下界另依赖其范数型学习规则。不是端到端 SGD、自然语言/位置外推或 GQA 最小头数结论。Ch15 拟补聚合前的信息保留，待写前复核。
