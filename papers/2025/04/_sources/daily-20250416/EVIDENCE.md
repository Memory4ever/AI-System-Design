# 2025-04-16 Daily：分批作者证据

以下采用各精确版本；实验是原作者结果，非本地复现。前两批证据及两处实际 Books 以[独立回执](INDEPENDENT.md)为准；第三批五个 v1 与 MimiQ v4 是本次作者证据，待非作者。

## SLOs-Serve v1

[§3–4](https://arxiv.org/html/2504.08784v1#S3) 的规划器用测得的 batch 时间模型将各请求剩余 deadline 换成可行 token 组合，以动态规划联合决定 prefill chunk 和按 decode SLO 分组的 speculation 长度。预测赶不上的请求转下一个副本或 best-effort；后者可抢占，保已生成 token 不等于保 KV。Speculation 的接受是预测，落后时再收紧调度目标，不能解释为硬 deadline。

[§6、Tables 2–4、§6.1–6.3](https://arxiv.org/html/2504.08784v1#S6)：六类应用分别绑定 OPT、ToolLlama-7B 或 DeepSeek-R1-Qwen-1.5B；主端到端平台为 4×40GB A100，部分另测 H100。相对零负载 TTFT、每 10 token 统计的 TPOT 与允许不足 10% 违约的容量定义共同限定摘要的平均 2.2×。对照 vLLM（含推测配置）、Sarathi 和取最好 P:D 的 DistServe；不支持的模式不是零吞吐。模型误差、草稿成本、迁移/抢占后重算、best-effort 等待和被拒人口不能从容量收益中抹掉。Ch56 已写进度包络和按预测时间填批；暂只在日报保留多 SLO 联合选择的实现与计量边界，不把局部优化器替代一般调度规则。

## SD² v1

[§2、§3.1–3.3、Fig.4/5/7、§6 与 Appendix C](https://arxiv.org/html/2504.08838v1#S2)：一次剪枝，再用目标模型生成的数据微调保留权重，追求同一 verifier 下的接受长度与草稿成本，而非单看草稿独立答题。SpecBench 的 MAL 含每轮一个额外的目标 token；Llama-3.x 和 Qwen-2.5 及跨家族 UAG 是不同配置。50% 非结构草稿在所测同家族稀疏分支中接受长度最好但未超过 dense，跨家族有局部例外；MACs 省量是理论，不是 latency。实测 2:4 FP16/W8A8、Sparse-Marlin 及不同 head 路径有更低草稿时延，但 Fig.7 的整轮收益由 dense 更好；head 算术、量化/稀疏 kernel、接受损失及蒸馏训练都要计。Ch48 已要求以 draft/verify 与端到端收益验收，不由接受长度或草稿便宜单独判定；此例作报告中的实测反侧。

## DISC v1

[§2.2–2.3、§3.1 Theorem 3.1、§3.2、Appendix §7.1](https://arxiv.org/html/2504.09135v1#S2)：有限字符串集合的合法前缀并不等于对原模型按整个合法事件条件化。局部逐步重归一可以偏向某条合法分支；DISC 用普通受限采样作提议，对完整候选用所走前缀的归一常数产品接受，达到尝试上限后用额外样本的重要性选择收尾。定理对精确支持、合法事件质量非零，`K→∞` 时 `KL(P_合法 || P_DISC)` 趋零；期望尝试代价的界依赖 `1/P(合法)`，不是固定 `K` 精确或罕见事件免费。有上限的实验与渐近定理不能合并。

[§4.1–4.2 Tables 2–4、Fig.3](https://arxiv.org/html/2504.09135v1#S4)：A100、`T=1`、`K=1..4`、`M=50` 下对实体消歧、文档检索等比较 Vanilla 与 trie；`K=1` 是局部方法对照，`K=2` 在报告中给出较好的质量/时延折衷。PPV 可以并批 GPU 前缀校验，但 `M=50` 可能落掉低概率合法项；不能拿质量任务的分数证明完整分布一致，也不泛化到任意 grammar。[Ch44 实稿](../../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持)已将整串校正与原 surrogate lookahead 分开，实际 POST 通过。

## DynaServe v1

[§3.3、§4–5](https://arxiv.org/html/2504.09285v1#S3.SS3)：在线按负载选单请求 Lead/Follow 切点，Follow 可补剩余 prompt，Lead 也可先生成若干输出。靠虚拟请求及 KV/位置 handoff 维持同一逻辑序列，切点不是物理 GPU 的常驻角色切换，也不是模型层切分。调度要付 profile、两侧排队/批配、KV 驻留和传输，边界预测或链路不合时要与共驻/固定分池共存。

[§6/ Fig.6–8](https://arxiv.org/html/2504.09285v1#S6)：以 Llama-3.1-8B、Qwen2.5-14B 为主要模型；A100-80GB、NVLink/RoCE，另有 A40。请求长度来自给定数据，**到达合成 Poisson**，不能简写成线上实测。两 GPU、100 ms 测试中，decode-heavy 最大 capacity 是相对静态 PD 1.14×、相对共驻 1.23×；长 prompt goodput 1.15× 和 4.34× 是另一个对照，不可拼接。[Ch55 实稿](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)只在已有单请求 prefill 切分之后补跨首 token 和续写边界，实际 POST 通过。

## VL-Rethinker v1

[§3.1–3.3、§4.1–4.2、Table 3、Figs.5–7](https://arxiv.org/html/2504.08837v1#S3)：SSR 将过去有组内差分的样本限一轮 episode 复用，按 `|A|` 加权抽取；它改变更新人口 / 行为策略时钟，不给同质组凭空生成优势。反思另在部分 rollout 加触发并为正确二段加 NLL，只用常规 RL loss 不足。Qwen2.5-VL；作者 16K、每题采八条、每 1,024 queries 同步，贪心 Pass@1。7B 同表 SSR 但无 forced 反思 MathVision 29.8 对完整 32.3；filter-only 28.5、常规 GRPO 26.0 不与上述反思差值混成单个效果。Fig.7 的强制二次也会改坏初答，oracle 上界或触发占比不等真实可判定的风险/置信 gate。论文没把触发和额外序列长度、训练预算及单位成功成本完全拆开；Ch33 已有零方差筛组与补采成本，先仅报告此局部 replay 和 VLM 二段证据，不宣布通用反思或训练净省。

## The Mirage of Performance Gains v1

按具名反证深入 [§3–5、Tables 1/4/5 与 Appendix D](https://arxiv.org/html/2504.10020v1#S4)。POPE 每一子集正例 50%；改变 yes/no 频率能移动 accuracy/F1，改变 adaptive plausibility mask 也能改采样熵。在原实验中，作者用单独的输出偏置和仅开启 mask 分别构造负对照；有一部分组合分数不低于 VCD/SID，推过 50% 后又可能退。Table 5 的 controlled 路径中，单独 mask 并不等所有配置与 greedy 完全一致。结果反驳「POPE 单分上升足以证明 grounding 改进」，不能推出任何视觉对比法都无效。#55 DCD 用学习出的正负视觉 projector，训练/对照不同，不是原反证已经覆盖的实现；尚需同 prior、decoding、预算与非二元视觉测试的对比。

Ch66 已有二元评价 prevalence、混淆矩阵及持出对照（约 L401–403）。是否增录这条具体归因反例，须与 #55 一并独立过目；不把校准后单一 benchmark 的涨分当视觉事实恢复。

## DCD v1：同榜不等价对照

具名归因反证定点读 [§4.1–4.4、§5.1–5.3、Tables 1–4](https://arxiv.org/html/2504.08809v1#S4)。在 LLaVA-1.5-7B 冻结其余权重，正负 projector 用分别标注的输出学习；推理同一视觉输入通过两条路径，再合成 logits。与 #672 的手工扰动或只给二元答案加偏置不同，但需要额外标注/训练和双路评估，未证生产成本可忽略。Table 1 的 MM-Vet/MMHal 等非二元对照使用 GPT-4o 版本判分；部分 MathVista、MMMU 或 MMHal 配置落后 DPO，不能把整体趋势当全任务不退。Table 2 的 RLHF-V 下 DCD random acc 87.07（negative-only）仍低于 VCD 87.73；Table 3 caption 称 adversarial，但其 LLaVA 基线 84.73/83.63 与 Table 2 的 popular 基线一样，不用该列确定子集净增益。缺在同生成预算下与纯基率/纯 mask 的对等测试，不能用这些表隔绝 #672 的替代解释，也不反向否定学习 projector 的所有证据。仅报告该局部机制/反侧组合，不为 Ch66 新增泛结论。

## OpenAI Preparedness Framework v2

按安全/发布约束变化定点深入。[公告](https://openai.com/index/updating-our-preparedness-framework/) 标 04-15，官方 RSS 序列化为 04-15 00:00Z，按公告日使用，不造精确首发时刻。[v2 §§3.2–3.3、4.2–4.3、5–6 与 Appendix A](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf) 对照 [beta 第 1 页、Mitigations/Governance](https://cdn.openai.com/openai-preparedness-framework-beta.pdf)：beta 以缓解后等级限定部署/继续开发；v2 分 Capabilities Report 与 Safeguards Report（效果、剩余风险、限制），High 约束部署，Critical 额外约束开发；证据不足 SAG 可以要求深评，领导决策，部分外部深测依可用性，不保证每次独立外审。同行改变外部风险时，官文保留可能调节要求的条款与前提；这不是一条实际产品安全保证。本次只采用流程接口与版本差异，不收危险技术测试程序、路线或能力明细。仅报告：这是厂商发布约束不是模型结果，也不为任意部署证明减缓有效或批准 Ch72 规则。

## Skywork 数据纠错与 Z.ai 文档差分

- [Skywork 固定卡](https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data/blob/d3dd0aaddf1f74f14d37331b574ebf5746670645/README.md) 公开区分误发版，建议最低正确数据版本 `b48ac2ee70ae3dc5d6db769f232e8a966cb89240`；`d3dd…` 卡与固定树有 105,055 math、14,057 code（4 个 Parquet），记录按 1.5B/7B/32B 模型分别计 0–16，并在最终阶段各自排 0、16；不是全样本通用难度。换数据版本直接改变这个可重现判断，故视为同家族窗内纠错，不重复首发评分，不当新训练机制。未取 823 MB shard、不声称逐条重算或证明筛选改善，五月论文不回填。Ch27 不改；这是固定数据资产与修正事实。
- [Z.ai 固定 diff](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/commit/6ae9ac6152a7d85761409d6d6ef201d9e8e8aeb1) 对 parent `f6f6…` 只变 `README.md`，+9/−4，包含加载/生成解码包装与 mock 工具返回示例修正；不变权重、tokenizer/config 或实际工具后端。示例能否运行没有复现，不能将其冒充模型重要修订，排除并保留具名原因。

## MoE-Lens v1

[§5.1–5.5、§6.2–6.4、§7、§8/Figs.11–13](https://arxiv.org/html/2504.09345v1#S5)：GPU 装不下权重时，一轮可推进多少 token 还受 CPU KV 容量制约，不能只看 PCIe roofline。作者用两段模型区分稳态上界与实际分页、批量和 pipeline 首尾，按测出的 GEMM 饱和 token 预算安排 GPU prefill/专家计算与 CPU decode attention。§7 为 A40 配 CPU socket 内存的容量受限实验、Mixtral 8×7B/8×22B 和 DBRX（BF16）及 MoE-Lightning/vLLM 对比；复制 MTBench 样本做大批并限定最大生成长度，是离线吞吐，非在线 SLO。Fig.11 的 4.6× 平均（最大 12.4×）与 Fig.12 RAG 的最高 25.5× 不共分母。Fig.13 的 70/210 GB KV、32/64/256 生成上限说明容量压力能阻断新 prefill；CPU attention 和 H2D 权重读取也争内存带宽，使部分实跑低于模型预测。仅报告：这些测量把 Ch54 的活跃 KV 驻留与分层带宽压力具体化，不能把吞吐上界提升为在线选型或延迟保证，不写书。

## BROS v1

[§§4–7、Fig.9、Figs.10–14](https://arxiv.org/html/2504.09590v1#S4)：RT 的两类 SLO 约束每轮 packing/批大小，空闲份额用于 BE。不同请求的私有 KV 可在同一物理块的两个方向增长；冲突时只把即将被覆盖的 KV slot checkpoint 到 CPU，恢复时换回缺块，既非 prefix 内容复用，也非不需同步的零拷贝。A100-40/80GB，OPT-13B/30B 与 Llama-3-70B；RT 用对话样本构造，BE 为合成。RR 同时改调度及双向布局，不是布局单因子；Fig.13 在 OPT-30B 固定到达率 10 的有/无双向设计，关闭支用块不足时重算，1.23×/1.63× 是 TTFT/TPOT 达标率比，不是时延减少，也不能单归双向地址。需要恢复位置语义、D2H/H2D 成本和 BE 饥饿检查，论文在部分设置也有 BE 吞吐降低。仅报告：Ch47 长期边界仍是物理 slot/生命周期，不把一次成套实现换算成双向分配普遍收益。

## HERMES v1

[§III、§IV validation、§V 与 Figs.5–6/10–14](https://arxiv.org/html/2504.09775v1#S3)：把 embedding/RAG/KV retrieval、prefill/decode 与传输放在同一个事件时钟，以 hardware profile 或模型替换某阶段。验证分两种：单 client 是 vLLM/chunked 实测对比（小于 2% 的平均误差限所测），80 GPU PD 为对 Splitwise-sim 的代理对照（报告最大误差低于 6%），不是 80 GPU 实验。HGX 单机/机架的吞吐及能量排名是仿真，后者以 GenZ 功耗模型估算；reasoning 长度放大、并行分支与理想 cache 可用性是建模假设，不能当已追踪线上世界。只报告拆出 RAG/embedding 或缓存取回后可能改变瓶颈和 cohost/PD 排名；Ch56 的调度仍须用真实 workload 和尾部回归，不用模拟结果为硬件或 SLO 签字。

## AlayaDB v1

[§6.1、§7 与 §9.1–9.2](https://arxiv.org/html/2504.10326v1#S6.SS1)：DIPR 不是累计 Top-p，而是保留相对当前头最高 attention 分数达到比例阈值的 keys；转为相对最大内积的加性窗口，RoarGraph 等检索仍近似，故不保证精确 threshold recall、累计质量或固定 token 数。§9.1.1 是 L20-48GB、双 Xeon、BF16 Llama-3-8B-Instruct-262k、∞-Bench 8 项平均长度 43.9K–192.6K、索引预建且 TPOT 门槛 0.24 s；同窗口比较 Top100/Top2000，Top2000 平均 46.7 但不达该门槛，DIPRS 平均 47.0，Retr.KV 14.0 低于 InfLLM 的 25.0，故不签全部提升。§9.1.2 的首 token 对照从 CPU 已存上下文出发；§9.2 单列索引构建，不能合成冷启动首请求保证。仅报告该特定相对峰值选择与长窗测量；[Ch45「从固定 Top-k 到按 Attention Mass 自适应的 Top-p」](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从固定-top-k-到按-attention-mass-自适应的-top-p) 已有自适应取数、近似选择器和成本边界。该小节用累计质量而不是峰值比例，两者不等同，不把本实例写成新的默认政策。

## Kimi-VL Thinking 窗内训练代码修订

[官方固定 diff e784cd9](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53) 提交 `2025-04-14T16:03:46Z`，即北京 `04-15 00:03:46`，仅改 `modeling_kimi_vl.py`。这是[旧家族](../../11/README.md#3-候选与判断)代码修订而非新模型：训练支按 route 展开 token 计算专家，新增 greedy routing 与启用时的 auxiliary load-balance 梯度，eval 仍走已有 `moe_infer`。静态反侧：[固定 Python](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53/modeling_kimi_vl.py#L930) 中 `noaux_tc` 在训练态有断言；[同 SHA 配置](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53/config.json) 默认仍是 `noaux_tc`，且 `aux_loss_alpha=0.001`、`seq_aux=true` 并不能绕过该断言。因而只能说提供另一训练分支，不声称默认权重能直接训练或具有等价路由、训练质量、分布式支持。未执行 remote code。仅报告这次兼容性改动；不重复评分、不补写架构或训练结论。

## 第三批训练和低比特证据

- **Lumos v1 #303。** [§§3.2–3.5、4.1–4.3/Figs.5–7、§5](https://arxiv.org/html/2504.09307v1#S3.SS3)：从 Kineto 的 correlation ID、stream 内序与 event record/wait 提取 CPU/GPU 边；跨 CPU 线程的部分依赖从执行空隙推断，不同于显式 CUDA 同步。回放对照是 GPT-3 15B–175B、H100 集群，Fig.5 平均每步误差 3.3%，dPRO 14%；Fig.7(c) 从 15B 基线同时改 DP/PP 平均 4.2%，新 kernel 时长依专有 fleet 模型。改 PP 重分层并更新 1F1B 次序，不能改 TP；不预测能否容纳模型、真实 SM 占用（Fig.6 是 stream active 时间口径）或能耗。采样/图解析与重新标定付费。仅报告受限模拟，[Ch69](../../../../../books/part-06-ai-infrastructure/69-trace.md) 的真实 trace 与受限回放约束不改。
- **GRPO-LEAD v1 #491。** [§§3.1–3.3、4.2–4.4、5.2/Table 1、§6](https://arxiv.org/html/2504.09696v1#S3)：先对同题正确响应的长度施加 reward，再对已归一优势按符号及组正确率重新加权。7B DeepSeek-R1 蒸馏基座、8 rollout、训练约 200 步和 8k 解码限；AIME24 的 length-only 到 reweight 为 Pass@1 0.438→0.458、长度 5,275→5,323；加负错答奖励为 0.470、6,104，非每个模块都更短。§4.4 将 Cons@32 说成多数票，Table 1 表注说至少一次命中；两者不可互换，未复算，不用这一列支持结论。§3.2 的 0.5 只来自把正答奖励近似为 1 的期望演示，不是组内归一后的决策保证；该消融没有完整验证曲线，作者说升级后验证代码出错。[Ch33](../../../../../books/part-04-training-system/33-grpo.md) 已有按组成功率调正负 credit；此处仅报告特定长度-准确率反侧，训练 rollout、验证和更长回答都要计费。
- **DUMP v1 #498。** [§§3.1–3.3、4.1–4.3/Figs.2–3](https://arxiv.org/html/2504.09710v1#S3)：统计每个来源/难度桶近期 rollout 的绝对组优势，带探索项改下一批来源混合，区别于给已采样梯度乘权或回放历史响应。Qwen2.5-7B-Instruct-1M、8 A100，合成 K&K 的 12 个难度桶，16 响应/组；Fig.2 九人物桶的测试 answer reward 本法 >0.5、均匀基线 <0，不是正确率、等 tokens 或真实墙钟。高绝对优势只是代理：策略改变后各桶均非定常，低值也可来自全错或噪声。保近窗统计、探索和全量 rollout/评估成本；[Ch33](../../../../../books/part-04-training-system/33-grpo.md) 已有按策略演进的课程和有噪奖励的层级 bandit，保该合成设置，不从它写通用最优/采样保证。
- **DL-QAT v1 #265。** [§3.2 Eq.6、§4.1–4.4/Tables 1–4](https://arxiv.org/html/2504.09223v1#S3.SS2)：先学习量化 scale/bias，再冻结网格；低秩更新改变网格内权重，组幅值乘在反量化后，故冻结整数量化坐标不等最终实际幅度固定。LLaMA-7B/g128 的 Table 3 中，固定学得网格＋组幅值的 3-bit 常识均分 68.3，无组幅值同格为 66.7；持续训练网格＋组幅值为 67.7。基线重跑 rank64，本法默认 rank16；Table 4 的 MI250/64 GB、batch 16 有每步训练成本，W/A/KV 量化模拟更慢于对应 per-channel weight-only。推理反量化成 BF16，不证明整数 kernel 速度；保短期配方和消融，不新写 Ch30/49 的通用目标。
- **QEP v1 #459。** [§§5.1–5.4/Eq.3–6、6.1–6.4/Tables 1–4](https://arxiv.org/html/2504.09629v1#S5)：以浮点上游输入的原层输出作目标、量化上游输入作拟合变量；先在连续空间求校正中心，再交给离散 PTQ，不是量化误差消失。校正强度可缩小/特定 MLP 层停用，有限校准、阻尼与矩阵计算皆入预算。LLaMA2-7B 的 WikiText2/RTN INT3g128 PPL 6.662→6.330；同表无分组 INT2 的7B RTN 17783.918→97153.266 明显反退，不能采普遍改进。V100 Table 3 的 70B 1.7h 是 QEP+RTN，与 GPTQ 2.9h 为不同组合预处理时间，不是只启用 QEP 的净节省或线上吞吐。[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的原始浮点目标、上游输入误差与本层校正已能承载；仅报告本次校正与极低位反侧。

## MimiQ v4 重要修订

[#1102 v4](https://arxiv.org/html/2407.20021v4) 对 [v3](https://arxiv.org/html/2407.20021v3) 只取新增的成本和位宽评价，未回填旧设计。新增 Computational Costs/Table 7 的 ViT-B，1k→4k→10k 合成数据的合计 4.37→10.31→22.18 h、准确率 59.32→62.59→62.91；其中量化训练同为 2.39 h，成本差来自合成端，10k 相对 4k 的增益有限。Appendix D/Fig.7 在所测 ViT 中观察激活位宽较敏感，不是统一 W/A 比例。新增证据改变数据无关校准的总预算判断，不重复评分；不比较在线 kernel 性能或提供隐私保证。仅报告成本/准确率曲线，不新增书稿。
