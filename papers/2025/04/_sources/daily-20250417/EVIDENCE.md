# 2025-04-17 Daily：作者正式证据及 Books 比差

仅北京 2025-04-16 官榜精确版；准入用 [非作者准入回执](INDEPENDENT.md)，下列作者证据不替代独立通过。仅静态阅读，未复现模型/代码；唯一共享写入为 #48 的 Ch32 段，书稿写后见独立回执。

## 首批五项

### #37 H3AE（8，深入）

[v1 §§3.1–3.3/ Tables 1、3、4、§4.1–4.2 / Tables 5–6](https://arxiv.org/html/2504.10567v1#S3)。高分辨率 stage 用 Conv2D，保留其它阶段的因果 Conv3D，峰值内存与切帧能力不同；Omni-AE 以概率给解码器首帧层级特征，不要求另一个潜空间或第二套权重。LC 用同一 encoder 重新编码重建视频时不更新该编码分支，从原/重建后验的 KL 约束 decoder；额外编码并非免费。Table 4 同架构 LC 的 rFVD 142.2 对原 147.1，但普通 LPIPS 损失的 LPIPS 0.224 优于 LC 0.2541，不能称判别损失所有指标皆无用。Table 3 的 8×64×64 omni-plain LPIPS 0.3963 对 0.3937 也有退步，I2V 才降至 0.3748。Table 5 同 8×32×32、512×512 的 iPhone 16 Pro AE 解码为 38.1 对 LTX 17.9 FPS。Table 6 用不同 AE 训练各自的 2B DiT：H3AE128 8×32×32 总 VBench 0.8103 对 LTX 0.8000，但 H3AE256 8×64×64 只 0.7633；其 0.22 秒是 iPhone 16 Pro Max 上 17 帧、512×512 的 **DiT** 时延，不是 Table 5 的 codec 时延，GPU 一列又是 A100 80GB 的 65 帧。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L425)已明确参考进入 decoder 时，重建保真不等于 latent 自己保留信息；此处共享权重的随机首帧训练与移动端工作点仅报告，Ch24 只消费表示。

### #48 Better Estimation of the KL Divergence（8，深入）

[v1 Eq. 17](https://arxiv.org/html/2504.10637v1#S3.E17) 从 `p` 采实际前缀，在每个未停止位置按完整词表计算 `KL(p(.|prefix)||q(.|prefix))`，含 EOS，停止后项为零。条件 KL 之和逐样本非负；用全期望逐项取均值，对同一有限截断的 `KL(p||q)` 仍无偏。终止、比较方向和支持须对齐，改截断或只保 top-k 不自动保原目标。非负与无偏并不推出和的方差下降。

**Lemma 4 的有限长度反例（作者复算）。** 固定两步、字母 `{A,B}`，两边四条路径均有正概率，随后同样确定 EOS。第一步 `p=(.5,.5), q=(.25,.75)`；首字母 A 后 `p=q=(.5,.5)`，B 后 `p=(.999,.001), q=(.333,.667)`。按 `p` 对 `AA/AB/BA/BB` 的概率 `.25/.25/.4995/.0005` 精确枚举：MC 的整轨迹 log ratio 为 `.693147181/.693147181/.693147181/−6.908255154`，Eq. 17b 的 RB 和为 `.143841036/.143841036/1.234851923/1.234851923`。`M=1` 时加权均值同为 `0.689346479`，总体方差为 MC `0.028876213`、RB `0.297576189`（自然对数）。逐项条件期望能减小该项方差，但各项用的前缀不同，和不是用同一信息对整条 log ratio 取条件期望。[附录 E.2](https://arxiv.org/html/2504.10637v1#A5.SS2) 的 (39f)→(39g) 把独立轨迹上的各项改为同一轨迹上的各项，未保留协方差；本例原 MC 两步贡献的协方差为 `−0.299649492`。因此不采用 Lemma 4 的全和方差不等式；确定长度可同样嵌到终止后贡献为零的过程，有限方差也不挽救通用结论。

[v1 §§4–4.1/Eqs. 23–24](https://arxiv.org/html/2504.10637v1#S4.E23) 区分局部条件 KL 的导数与前缀占用概率的 score-function 项；冻结前缀只算局部导数不是完整 on-policy 梯度。旧策略样本需核支持与重要性校正，不把 `pi_old` 当 reference，也不从值估计量的性质推出梯度方差结论。[§5.1/Table 1](https://arxiv.org/html/2504.10637v1#S5.SS1) 的 IMDB 片段情感实验，`M=1` 的 MC/RB 都为 6.76，经验标准差 0.16/0.11；`M=10` 为 0.05/0.03，未按同 FLOPs 比较。§5.2 的五次情感训练复跑不外推到任意 PPO/GRPO、预算或 detach。每前缀两份完整分布、归约及梯度要计费。`TRAIN-PPO` [Ch32 KL penalty](../../../../../books/part-04-training-system/32-ppo.md#kl-penalty-与-ppo-clipping-不是同一约束)已分开 rollout old 与 reference，并点出词表成本；新写的一段只补同目标非负/无偏、全路径方差边界及前缀梯度，已通过[独立 POST](INDEPENDENT.md#ch32-实际写后复核通过)。

### #90 HELIOS（8，深入）

[v1 §3.2–3.4、§4.1–4.4、§5.1–5.7](https://arxiv.org/html/2504.10724v1#S3)。离线 telemetry 选备选，在线默认逐模型用五个输入估计层出口分布；只加载常用深度，若置信失败累计超过窗口阈值才比较补层与切模型，默认每 150 prompts 重评。评估阶段不丢测试生成 token 不代表装载/切换免费；线上用 PPL 等无真值代理，不等真实用户 correctness。4×A100 40 GB、NVSwitch、PP4/TP1、EE-LLM 下只比较微调有退出头的 OPT-1.3B/6.7B；§5.1 单 batch=1 的 throughput 对各单独模型为 1.48×/2.13×，不与另一 SLO 的 TTFT 或能效并列当同工作点。Table 4 的第一出口 OPT-1.3B 减内存只有 4.6%，表中 Llama 行是独立内存示例而非同框架完整在线对照。高质量目标会更多选 OPT-6.7B，报告的 PPL 或峰值不能出具真实尾部 SLO。`INFER-SCHEDULING` [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#chain-capacity-必须同时预留共享权重与独占-kv)已有权重/KV 独立预留和在线切换状态边界；该小模型双候选、代理置信工作点仅报告，不采作通用控制器配方。

### #379 Seedream 3.0（8，深入）

[v1 §2.2、§2.4、§3.2–3.3](https://arxiv.org/html/2504.11346v1#S2.SS2)。MMDiT 保留 2.0 主干，混合宽高比/尺寸，约 256² 预训再到 512²–2048²，size embedding 显式给目标形状；logit-normal 时间步按训练集平均分辨率平移，大图更偏低 SNR，推理按目标分辨率和宽高比另算。该规则与 §2.4 的统一噪声期望、学习重要步的加速声明不同，不能合成一次“更改分辨率即加速”的因果。原文称对比 50 NFE 的未加速方案，没给这部分充分的同硬件端到端分解/配对反侧；不采用摘要 4–8× 作运行证据。§3.3 中英文各 180 个 prompts、94% 是本协议下可用率，不等逐字正确率；还联合改了数据、RoPE、REPA 和后训练，不把提升归一项。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L948)已有数据尺度与 logSNR/训练人口的关系，实际求值与服务代价分别验；本版混合配方及工作点仅报告，不采作无损或可移植加速规则。

### #407 Group-Aware SSM Pruning（7，深入）

[v1 §§3.1–3.4、§4.1–4.4 / Tables 2–6](https://arxiv.org/html/2504.11409v1#S3.SS1)。Mamba 更新的 B/C 共享组广播，头不能跨组自由重排；同一 head-channel 索引统一在所有头保留/删除。按激活先定共享 channel，再组内排 head，同步裁投影/卷积与状态接口；不是独立抽取单块张量，也不声称移除后函数等价。Table 3 未恢复训练时 96 heads，L2/FLAP LM-loss 2.150/4.59，混合剪枝轻度 KD 后两者均 1.380；不要把粗略重要性排序当定律。§3.4 深度剪枝后即使恢复使用 126B tokens，数学/代码仍可退；Table 6 131072 RULER 4B 63.57、原 8B 81.7，不跟其它较小模型的优势合并。4B 对自己 8B 约 1.4× 吞吐，不是对其它架构的约 2.2×；0.38T 是该压缩恢复路径量，不含 15T parent 制备。`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)已分两类历史责任与读写接口；本项具体 Mamba 参数布局及恢复工作点只报告，不能迁成一般 SSM 等价裁剪或容量承诺。

## 第二批七项

### #34 ActPRM（6，标准）

[v1 §4/Alg. 1、§5.1/Fig. 2、§5.2/Table 1](https://arxiv.org/html/2504.10559v1#S4)。同一 backbone 上多个分类头的预测均值/分歧决定先跳过哪些低不确定样本，对其余付 QwQ-32B 过程标注，并只反传已标样本。不确定度不是步骤真值。Qwen2.5-Math-7B-Instruct 的 100K 离线池**原已全标**，Fig. 2 的一半归一标注预算重放达 ProcessBench 平均 F1 0.673、与最终 full-data 对照相近，无需声称实少花一半现金或 GPU。下一实验在 1,061,763 条轨迹中保留 563,030 条供标（约 53%，不沿摘要取 60%），是不同制备/继续训练设置；Table 1 的 0.750 与不等标注分母的外部基线仅作上下文。全池前向、轨迹生成、teacher 可变长度/误差和回归仍有费。`TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md#可验证数据也要保持-policy-relative-sweet-spot)已有按当前模型判样本效用；本次数学步骤标注/标签计量仅报告，不改变通用准入。

### #135 CSPLADE（7，深入）

[v1 §§3.1–3.2、4.3、5.1–5.4](https://arxiv.org/html/2504.10816v1#S3)。先用同一前向的普通 CLM loss 与去 pooling 的非负词位 loss 适配死 ReLU，再做 contrastive 稀疏检索。Echo 重复输入只池化第二份，保 causal mask 却增加序列长度；bi 分支去 mask 在对比训练中适配，不能当保持原 next-token 函数。Table 1 MS MARCO Dev `MRR@10`：8B causal/echo/bi 为 39.5/40.8/41.3，倒排 7.5/4.5/6.7 GB；RepLlama-3-8B 42.8、135 GB，质量未处处胜而不是“稀疏永远省”；SPLADE v3 3.1 GB、MRR 40.2。§5.3 是 batch=1 查询编码，不含 Lucene 检索；INT4 明显掉质、1B 无定制 kernel 的量化还比已优化 BF16 慢，不能以索引大小代 latency。§5.4 的替代梯度仍有不稳，全参 contrastive 较 LoRA 的零样本也可退。`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度)已区分稀疏表示、posting 与在线编码预算；只报告这份 causal/bi 适配路径，不晋升为索引/量化默认。

### #317 DRAGON（8，深入）

[v1 §§3、4.1–4.3/附录 A.2、5、7.1–7.4](https://arxiv.org/html/2504.11197v1#S4)。文档分别留在端、云，每侧按文档做 token 分布并用相关性加权；验证/换侧只针对 Eq. (2)/(4) 自己定义的混合分布。在共享词表、相同 prefix 和完整局部分布成立时，§4.2 的修正分布支持此混合的一步采样，不是单独 target 模型或将文档拼接输入的分布。原型 §7.1 把传输分布裁为 top-p=0.8 并量化，不能把完整分布证明下放到原型；原稿也没有输出、分数或 token 通信不泄露文档信息的安全保证。Xeon+RTX3090 服务器／Intel i7 MacBook、2.4GHz LAN，另注入 0–300 ms 和抖动、20 个输出 tokens；§7.3 以 OPT-1.3B 计的 49.5%/42.4% 是对按序列/逐 token 的 DRDG 延迟差，不与 WikiText perplexity 或 TTFT 混用。§7.4 换侧收益是用实测局部时间和验收决定回放的**模拟**，低网络延迟时静态端侧也可重叠云侧，不声称普遍加速。`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md#evidence-access-rightcost-与-sufficiency-是联合检索状态)已有证据访问边界与实际取证费，Ch48 只对照近似与确切采样合同；此两侧混合原型仅报告，不给隐私/分布保持保证。

### #364 WAIT / Nested WAIT（8，深入）

[v1 §2.3、§§4–5、§6/Figs. 7–14、§8](https://arxiv.org/html/2504.11320v1#S4)。已知长度按类型积累等候 prefill 至阈值，再按阶段选至该上限，暂停时保 KV；未知长度并非无先验，按已知的输出长度分布建嵌套段，未完成者跨边界再进下一段并在该段不足时等待。重流量是在放大到达与容量的特定缩放，异质长段的结论需要容量余量，概率条件限有限 `[0,T]`，不保证部署无 OOM 或抖动鲁棒。§6 明写**Vidur 模拟** A100，不是物理服务基准；WAIT 与 vLLM/Sarathi 统一的是 batch-size limit，阈值也用近似版，不能说所有资源和 scheduler 真实等价。Nested WAIT 的真实轨迹长度（50,000 样本、Poisson 回放，固定 bins）有更高 throughput 但 Fig. 14 平均请求时延约高 0.5 s；不是 TTFT/TPOT 尾部或生产 SLO。`INFER-SCHEDULING` [Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#slo-aware-admission)已有 KV 增长、deadline 与排队预算，按历史长度分段的阈值/流体工作点仅报告，不批准实机部署。

### #376 Reinforce-Rej（7，深入）

[v1 §§2–4.1/Table 1/Figs. 3–4](https://arxiv.org/html/2504.11343v1#S4.SS1)。RAFT/RAFT++ 用正样本，Reinforce-Rej 在 RL 更新前丢整道全错和全对的组，但混合组仍保负例；不要把丢组等同只学正确轨迹或开 norm。Fig. 4 去全错更有收益、只去全对有限、两端都去的熵轨迹更平，额外按 std 归一收益有限；实验不把多维目标归一化普遍判无效。§3 的 1024 prompts/轮、n=4 明列 RAFT/GRPO，与迭代 DPO 或所有更新 replay 不全同费。Table 1 Qwen2.5-Math-7B-base 三任务 average@16：RAFT++ 52.5、GRPO 53.9；Llama3.2-3B 则 27.5/29.4，Reinforce 23.4；Table 1 **没有** Reinforce-Rej 的这一列，不能据表给其胜率。过滤前 rollout、校验、拒收样本消耗与旧策略漂移仍计费。`TRAIN-GRPO` Ch33 现有同组中心化退化、KL 边界与难度信号，已有覆盖，受控任务反证保报告。

### #397 RankAlign（6，标准）

[v1 §§2–4.2、§5/Tables 2、4](https://arxiv.org/html/2504.11381v1#S2)。对所给问答候选的生成首 token log-odds 与校验 Yes/No log-odds 作 Pearson，可分正/负人口；不是遍历完整词表或把多 token 正文当已核，训练用生成器的跨样本成对顺序约束校验，不是独立正确标签。Table 2 的 Gemma-2-2B TriviaQA 生成→验证训练，正例相关 19.4→56.8，同时验证 R@0 63.7→39.8、生成 MRR-P 52.8→9.6；Table 4 LAMBADA→TriviaQA 的相关变化 Gemma-2/Llama-3.2 为 −21.4/−15.5。不能从相关变化推开放回答、校准或 OOD 普遍收益；双路打分、配对、训练与标签评估仍有费。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已有排序、概率与放行分验，特定双 prompt 对齐仅报告。

### #443 AB-Cache（7，深入）

[v1 §§3.1、3.3–3.4/Prop. 2、§4.1–4.3/Tables 1–3](https://arxiv.org/html/2504.10540v1#S3.SS4)。用先前 k 步网络量做线性组合而非仅平移上步，Prop. 2 比较同一步长参数化的两阶 Adams–Bashforth 积分近似；原论证给有限 k=2,3,4，任意 k 是猜想，`O(h^k)` 属所推局部关系，不是任意 scheduler 的全轨迹/语义误差界。L40 48GB、FLUX.1-dev 50 步对 order2，Table 2 18.90→6.10s、ImageReward 77.17→78.93；非多任务保证。LTX 48 帧 704×480 的同 1.80s，order3 VBench 73.26% 高于 order2 73.18%，LPIPS 却差（0.1949 vs 0.1286）；Table 3 一阶 VBench 71.50 也低于本体 72.99。留足历史缓存、启动与真实步刷新，FLOPs 不代实测时间，未复现。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1861)已有 AB 多步 history forecast、真求值刷新及近似资格，已有覆盖。不访问或替代混元来源。

## 第三批七项

实际榜位和日期沿用 [2025-04-16 原榜](DISCOVERY.md#原榜实际回放)及[第三批准入](INDEPENDENT.md#kl-修后证据ch32-写前与第三批准入)，不拿提交时间当公告。三项 Replacement 加一个同家族扩展不重复评分。本节只交作者精确证据和 Books 比差，不代签正式复核。

### #528 Bonsai v2 → v3（重要修订）

仅 [v3 Table 1](https://arxiv.org/html/2402.05406v3#S3.T1) 的资源披露支持重要修订：它把 FP16 Llama-2-7B 的 14 GB 仅权重与 B=1/4096 的约 20 GB 前向分开。§2.2 说明 32 个样本若低内存需串行 B=1，作者实际用 A6000 48 GB 的 B=4–8；梯度基线列各自设备而非统一峰值实验。候选子模型只做前向、回归估计结构单元价值及剪后 PPA 都是旧机制，不能用前向内存替代剪后全量恢复训练开销。

[v2 Appendix C Table 12](https://arxiv.org/html/2402.05406v2#A3.T12) 的每轮剪枝比例 0.05 行已并列 `1.58× / 19.47 / 8.89`（相对加速、无 PPA 和有 PPA 的 WikiText-2 PPL），同为 Llama-2-7B 最终 50% 稀疏。[v3 主 Table 2](https://arxiv.org/html/2402.05406v3#S3.T2) 完整并列这些数是复列，不是新工作点。旧 [v2 Table 2](https://arxiv.org/html/2402.05406v2#S4.T2) 的 Wanda 2:4 经 LoRA 可由 `1.14×` 降到 `0.75×`；PPA 仍要付数据、teacher logits 和恢复预算。**仅报告**：`TRAIN-PRETRAINING` [Ch28 压缩基线](../../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)已区分恢复预算与实际稀疏执行，本版可采差额限 Table 1 的资源边界。

### #708 ModelSwitch v2 → v3（重要纠错）

[v2 §5 Eq. 2](https://arxiv.org/html/2504.00762v2#S5)在 `K/n` 后累加截至该轮仍未停的概率，漏首轮实际支付；[v3 Eq. 2](https://arxiv.org/html/2504.00762v3#S5.SS0.SSS0.Px1)改成首停概率和并规定末轮必终止，因此和为 1，印式退化成 `K/n`，没有乘停在第 `i` 轮时实际经过的轮数。若每轮一经到达固定花 `K/n`、`P_i` 是到达后的条件停止概率，正确的该玩具口径是 `(K/n) Σ_i Pr(到达 i)`，等价于 `(K/n) Σ_i i Pr(首停 i)`。例如 `n=2,P_1=0` 必花 `K` 而非 `K/2`。原文若按 up to 可在轮内少采，需另计每轮实际付费条件期望；跨模型调用还异价，prefill、生成 token、投票、串行延迟要分别记。

不采 Eq. 3 的推导节省比例，不据此宣布 §4 的基准实测无效，或反推代码正确/错误；同题的一致答案也可一起错。**已有覆盖**：`MODEL-SAMPLING` [Ch20 生成、筛选与选择预算](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算)已要求同时计实付生成、选择、串行等待和停止规则；这次只纠一处公式。

### #714 Nemotron-H v2 → v3（重要修订）

[v2 §5](https://arxiv.org/html/2504.03624v2#S5)已给三阶段：stage 1 迭代续写扩展 SFT，stage 2 两轮 offline RPO，stage 3 用 stage 2 checkpoint 产候选做 on-policy RPO；也已写 stage 1 可到 512k、stage 2 扩至 32k。[v3 §5](https://arxiv.org/html/2504.03624v3#S5)的新增披露是：stage 1 部分 SFT 将短会话样本拼到 512k，在随机位置放回指旧 turns 的新 turns，另布置主题相关分段；stage 2 明示使用 stage 1 会话随机扩至原有 32k 上限。合成、长样本训练及阶段切换均付费，未隔离拼接、回指、话题相干、长度各自贡献。[Table 10](https://arxiv.org/html/2504.03624v3#S5.T10)与 v2 相同，8B-Instruct 在 131,072 的 RULER 为 81.7，Llama-3.1 8B-Instruct 77.7、Qwen2.5 7B-Instruct 84.4；无 512k 使用质量、端到端资源或新比较。§6 由未来承诺改为明确列 56B/47B/8B 三个 **base** 的 Hugging Face/NGC 资产，不据新版文字追定仓发布时钟或 instruct、reasoning 全系同发。**仅报告**：`MODEL-LONG-CONTEXT` [Ch22 长上下文读取合同](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)区分可接收长度、历史读出与实际质量，此差额是受限构造披露。

### #417 DSKD-ETA（同家族重要扩展）

[v1 附录 A](https://arxiv.org/html/2504.11426v1#A1)明说是旧 EMNLP 2024 家族扩展。[旧 v3 §3](https://arxiv.org/html/2406.17328v3#S3)已有双向 hidden 投影、在同一 head 输出和异词表 CMA 软对齐；[新 §III-B/C](https://arxiv.org/html/2504.11426v1#S3.SS2)的 ETA 按相同文本前缀、同表面 token、教师 top-1 落在学生词表筛位置，学生空间还有投影 top-1 符合教师的 KL mask；未匹配位置不获该 KD，不把共同 head 当共同事件。投影用词表交集的 head 初始化，不把伪逆当任意词表 logits 恒等保证。On-policy 改用学生生成文本再分别分词、对齐；主实验仍混合 ground-truth CE，不能把整条训练称只有 student rollout。

[Table IV](https://arxiv.org/html/2504.11426v1#S4.T4)同模型对、同 `+KL` 的 off→on 平均 ROUGE-L：Mistral-7B→TinyLLaMA-1.1B 25.06→27.23，Qwen2-1.5B→GPT2-120M 却 19.48→19.19；与同词表行比还换教师。脚注的 >90% token 可精确匹配不保所有 tokenizer/语言或 mask 后有效监督比例；[Table VI](https://arxiv.org/html/2504.11426v1#S5.T6)给 GPT2-120M 的普通 KD/DSKD/ETA 为 42/56/130 s 每 epoch，含不同蒸馏路径，不隔离 ETA 或额外 rollout 的单独价，课后不增学生推理模块也不等训练免费。**仅报告**：`TRAIN-PRETRAINING` [Ch28 prefix provenance 与 KL](../../../../../books/part-04-training-system/28-pretraining.md#distillation-要分开-prefix-provenance-与-kl-direction)已要求共同概率事件与前缀来源，并有字符 chunk 的另一对齐路径；精确匹配、投影 head 与丢失监督是不同有限做法，现不足以替换任何一个默认合同，不起 Books PRE。

### #52 ReDis v1（6，标准）

[§2 / §3.3–3.4 / Table 2](https://arxiv.org/html/2504.10647v1#S3.T2)：GPT-4o 先离线提出和试用规则，按示例正确率筛，再训学生的规则生成和执行（LoRA SFT），用偏好对调规则生成（ORPO）。teacher 自测规则会误判；离线搜索 50 个假设、生成与验证及 SFT/对齐有成本，推理时采用 10 候选只对齐该阶段的候选数。Table 2a 对同 Llama-3-8B IO-SFT 的四任务为 `.47/.40/.70/.25`→`.49/.53/.73/.45`。教师 GPT-4o 用 HS 时 `.69/.43/.71/.27`，学生仅后三项超；教师直接 IO 的 ACRE `.77` 仍高于学生 `.73`。只对执行 SFT 再 ORPO 的变体 `.41/.43/.59/.21` 也不胜完整流程。**仅报告**：`MODEL-SAMPLING` [Ch20 候选与选择预算](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算)已要求分开提案与验证并算全链费；规则双阶段训练在四个受限的归纳任务有效，不证明等成本、实际规则真值或一般推理迁移。

### #185 跨语言上下文读出 v1（6，标准）

[§§2.1.3、4.1–4.2 / Tables 2–3](https://arxiv.org/html/2504.10906v1#S4.SS2)：`en-x` 固定英文文档和答案、换成非英语问题；`en-en` 同一组 English 条件。扰动归因 oracle 是标准答案所在句/片段的归因分最高时算命中，首答 token 与全生成至 EOS 分开；它不是外部检索、翻译、干预后生成正确率或上界。LLaMA-3.1-Instruct-8B 的 2-shot 真实 en-en/en-x F1 为 77.89/72.13；首步 oracle 89.86/83.42、全序列 93.75/86.66，是不同统计口径，不能用点差当可兑现提升。Base 8B 的 en-x 基线 F1 49.01，扰动从首步 67.59 到全序列 36.39，首步读出更不是末答可用证明。归因另付句级扰动/前向，全模型差异和后训配方未独立控制；层间相似性支持分阶段假说，非机制必要性。**仅报告**：`PLATFORM-EVALUATION-SYSTEM` [Ch66 量尺与消费端](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数)已有局部证据代理与最终任务分验，不把模型内部归因当 RAG 召回。

### #230 ReZero v1（6，标准）

[§3.3、§4/Fig. 2](https://arxiv.org/html/2504.11001v1#S3.SS3)给终止轨迹里第二次及之后的搜索正奖励，前提是最终答复标签格式完整，不要求独立判定首次搜索失败，也不等于答案正确（另有 correctness reward）。§4 实验只对同 Llama-3.2-3B-Instruct 的三项基础奖励加 `reward_retry`，不把 §3.3 列出的搜索策略/多样性奖励一并归因。Apollo 3 的 32 个留出 chunks、单 H200、千步 GRPO 下，带奖励在 step 250 峰值 46.88%，无该项在 step 350 峰值 25.00%，非同期；到 step 450/700 分别归零，未证明稳定重试或更省调用。额外检索、生成与验证都计费，论文没给匹配调用预算、误重试率或同一 wall-clock，结论不迁移到自主工具系统。**仅报告**：`AGENT-PLANNING` [Ch79 剩余预算与止损](../../../../../books/part-07-agent/79-planning.md#预算是规划状态不是事后统计)已有外层 hard cap/验证预留/停止，训练奖励不是运行时失败信号或工具预算证明。
