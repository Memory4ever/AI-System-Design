# 04-09 Daily：首批准入后的正式作者证据

日期均由北京时间 2025-04-08 CS New 原榜和精确 v1 确认。按[独立准入](INDEPENDENT.md#原件与拟入选)读对应方法、同条件对照及反侧；下文为静态原件审阅，不声称运行或复现。首批及 #176 的[八项正式证据回执](INDEPENDENT.md#04-09-首批正式证据与-books-写前复核)和[追加四项正式证据与处置回执](INDEPENDENT.md#04-09-第二批正式证据与处置)均由协调独立给出；书稿仅 HeterMoE 落单段，已独立 POST。

## MILLION v1：码本与真正消费路径

- [§III、Figs 4–5](https://arxiv.org/html/2504.03661v1#S3)：离线采样 K/V，分子空间 k-means 后将 K/V 码本独立驻留 GPU，Prefill 用全精度求注意力、保存压缩索引。Decode 不为历史 Key 物化完整浮点张量：当前 Q 先和 Key 质心做乘积，以索引查预计算分数；Value 侧仍有查码本/反量化加权。高精度 recent 在主 stream 读，低优先级 stream 成批编码，历史与 recent 的输出按同一在线 softmax 归约；不是各自归一完直接加。主/辅流并不证明没有争用，离线校准亦非零成本。
- 4-bit 是作者报告的 KV 量化档，不是每个子空间索引一概 4 bit（§III-B 有 8-bit subspace 例）。若每个 KV 向量切 M 个子空间、每子空间索引 b bit，则索引下界为每份 K 或 V `M×b` bit/向量；还要加两份码本、recent、索引对齐和读写缓冲。v1 未给同一工作点完整 cache/峰值显存的这几项分账，不从名义位宽倒推真实 4×。§III-A 式 (4) 印作乘积范数，采用文中最近质心分配和实际数据流描述，不把该式当可执行距离定义。
- [§IV-B/C，Tables II–IV、Fig. 7](https://arxiv.org/html/2504.03661v1#S4)：LLaMA-2-7B 的 WikiText-2 PPL 为 FP16 `5.12`、4b `5.21`、单独全精度存前 1% 后 `5.18`；同模型的 PTB 为 `28.31→29.56`，不可称无损。LongBench 在残余窗口 0 作压力测试，Llama-2-7B/Longchat-7B 平均分别下降 0.95/0.93 分，与性能表不是配对质量实验。A40 上固定生成 100 token，32K prefill 下 FP16 / MILLION / KVQuant(4b) 的 TPOT 为 `132.97/63.41/90.16 ms`，KIVI(4b) OOM；1K 是 `32.53/30.36/75.73 ms`。2.01× 是作者 Attention 分解、2.09× 对应同解码工作点，不是含 Prefill 的 serving SLO；未据 v1 得到 32K 扩长设置、并发/batch 或完整质量-字节配对，不补猜。v2 04-08 04:34:44Z 只是提交，不用于本篇任何结论。
- [§IV-C Fig. 7](https://arxiv.org/html/2504.03661v1#S4) 将算子耗时分别记为 SDPA 与缓存拼接 `cat`：Key 侧先与质心算乘积再查历史索引，避免显式还原历史 K；较窄的历史表示则减轻缓存访问。作者测到两处算子耗时下降，但未把查表、拼接、异步编码的每一项收益单独隔离，不能从该图相乘或倒分整条 TPOT。
- **Books：已有覆盖。** `INFER-KV-CACHE` [Ch45 §位置与量化读取](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 实文「同一个 query 对码本的乘积可以在扫描历史前算一次」，§Quantization Objective 又明确质量、packed 容量、运行 kernel 三账，full-precision tail 与旧路回退已有。此源特有的是 A40 的 Key 查分数/Value 路径和异步工作点，保日报，不将未证容量/排程提升为通用规则。

## HeterMoE v1：异构感知的层内分工

- [§§4.1–4.2、Alg. 1](https://arxiv.org/html/2504.03871v1#S4)：在同一 MoE 层将 attention 与 experts 拆给两组 GPU，不等 PP 只按整层配平。Zebra 将独立 microbatch 的 attention/expert 与依赖就绪的 dispatch/combine 重叠，仍等本 microbatch 前一层 expert 输出。调度最优陈述只覆盖所有 experts 放专家卡、作者依赖/stream 模型。Asym-EA 再根据 profile 在若干层把专家按离散块放回快 attention 卡，吃的是积累起来的空泡，不是每层均匀移动或在线迁移。仅 Asym-EA 的方案假设卡组数可整除，且有足够 microbatch 隐藏通信。
- [§§6.1–6.4，Tables 1–3、Figs 7–12](https://arxiv.org/html/2504.03871v1#S6)：机房 A40/V100 经 100 Gb/s RoCE，4–32K；五个 1.2–4.3B Mixtral 变体、top-2、FP16 mixed precision、activation checkpointing，各模型/布置以所有基线能跑的 batch 比较。EP 同异构组，DistEP 拆分但无 Zebra，后者 4K 平均只到 HeterMoE 的 56% 且比 EP 慢，不能把重叠收益都归给分池。EP (Ideal) 把按 GPU 类型独立跑的吞吐相加，不承担跨类型通信；总平均 1.18×，且 O2 Mixtral-W2 短 4K 反慢 3%。O1 Table 1 为 A40，§6.1 Ideal 的示例却写 A100；保持矛盾，不把示例当可复算卡型合同。Asym-EA 消融 W1 4K `1.20×`、24K `1.04×`；D1 O1 8K A40 利用率 `55→83%`，V100 `89→78%`，是重新配平而非两者都提高。
- `2×A40+2×V100` 相对 `4×A40` 的 95% 是 Fig. 11 的 Mixtral-D1、8 experts 和受测长度平均，不是等价格或所有负载；真实 AWS 20 Gb/s 时通信占可到 70%，所谓 200 Gb/s 结果靠少传 all-to-all 数据模拟，非真实链路线速。重叠所需微批、activation 驻留、profile/离线规划以及真实跨卡字节都要计费；不外推收敛或采购净收益。
- **Books：整合，独立 PRE 和实际 POST 均通过。** `TRAIN-DISTRIBUTED-TRAINING` [Ch36 §从布局边界到 Expert 执行计划](../../../../../books/part-04-training-system/36-distributed-training.md#从布局边界到-expert-执行计划)已有 dispatch 合同、静态放置与动态 spill；[Ch38 异构 MoE 计划](../../../../../books/part-04-training-system/38-pipeline-parallel.md)已有 stage/层数/device mesh、dense/expert profile、暴露通信与 1F1B 回退。差额不是再写异构 profiling，而是同层 A/E 角色及跨层累计空泡后只在部分层静态放回离散专家，与过载触发的 token/weight spill 分开；只有实测能重叠且预算内才替代固定 EP/异构 PP。Ch38 未写。

**[实际 POST 已通过](INDEPENDENT.md#04-09-hetermoe-的实际-books-写后复核)，书稿窄写权已释放。** Ch36 第 1004 行新增 `SF-2025-ARXIV-2504-03871` 一段。左肩第 1002 行 MicroMoE 原标记，右肩第 1006 行「Expert Parallel 从静态放置到动态 Token + Weight Spill」标题。写后 SHA-256 `e4f32d5bb9ce09ae1774cf608edfbe0191b47f1ceab619bfd27a0a2e3568a161`；去掉新增段及其空行还原授权前 SHA-256 `5492e95dc5c93054fa8077304f7aded502e6a29b8c9d4db4ea04e2809b041aef`。下存 PRE 原拟文；落盘按协调回执补 §4.2、整除与微批假设、前向画像边界和 inline source-family。

> 异构卡不只可以按整层分工。如果旧卡跑 experts 仍合算、但跑 attention 的相对代价更高，可把同一 MoE 层的两类算子先放进不同设备组，用独立微批重叠就绪的 attention、expert 和 dispatch/combine；同一微批仍要等上一层 expert 输出。分组后若快卡在短序列持续等 experts，不必每层都搬一个：先汇总数层的空闲预算，再只在选定层静态放回整数块 experts，避免把等待转给另一组，这不是按 token 热点动态 spill。[HeterMoE 的受限对照](https://arxiv.org/html/2504.03871v1#S6)中，短序列朴素拆分可比原 EP 慢，弱链路的通信也可能盖过重叠；模拟更快链路不替真实互联。画像、微批驻留、权重放置、双向通信和完整训练步/梯度验收都要计入。若空闲不足、内存或链路不合，保留固定 EP 或粗粒度异构 PP，不由单卡利用率推通用吞吐或收敛。

## PipeDec v1：在途 proposal 与提交分离

- [§§3.2–3.4、Alg. 1](https://arxiv.org/html/2504.04104v1#S3)：draft 的后续候选沿 target 流水继续执行，验证树 KV 与已确认历史分放，树 mask 只允许可见祖先；历史/候选 logits 经同一次 softmax。target 最末段产生 `hit_index`；广播后各节点更新同一树/KV，miss 清树，以 target token 重建，hit 剪无效分支并同步后续阶段。预测执行权不等提交权；通信、分叉错算、淘汰、flush 和多级缓存不能从命中率省略。
- [§4、Figs 4–8](https://arxiv.org/html/2504.04104v1#S4)：Llama 3.2 1B draft 独占一张 L40，14 段 target 是 Llama 3.1 70B、14 张 RTX 3090 24GB、两服务器（集群互连 10 GbE），六任务各 10 个样本，Greedy 单请求只测 decode。与同 target 部署 PP 的 `4.46–7.79×`，以及同 draft、target、布置的静态树 STPP 的 `2.20–2.69×` 分开，不说 PP 有同一 draft 成本。增宽树后验证时间可推高时延；21 段不同设备布局不可归因只增段数。随机实验是 temperature 0.6/top-p 0.9/top-k 80、每输入 5 次的时延/预测准确率对照，不证明任意 sampler 的残差/同分布；不把预测准确率当回答质量。吞吐试验 12 样本，所述剩余显存约 4GB、最大 batch 8 时与 STPP 接近，作者预计宽裕显存下其他路径吞吐可能更高；不外推端到端 TTFT 或并发容量。
- **Books：已有覆盖。** `INFER-SPECULATIVE-DECODING` [Ch48 §树形验证的流水分支](../../../../../books/part-05-inference-system/48-speculative-decoding.md) 已写持续同一 proposal 树、全 target stages 决定提交、全 stage 统一裁剪 token/位置/mask/KV 与 miss 重建，以及不从拓扑推采样等价；本稿的新工作点留报告，不重复该段。

## FlowKV v1：交接局部与资源池切换

- [§§3.3–3.4、Appendix B](https://arxiv.org/html/2504.03775v1#S3)：从 `(L,2,B,H)` 改成 `(B,L,2,H)` 聚同 block 各层 K/V，并用 segment allocator 尽量使页连续；实际 send-recv 只能合并源、目的块表都相邻的公共连续段，单笔是理想而非保证。另一层按节点队列/KV/GPU 遥测给混合 scheduler 分配 P/D，失衡时借空闲节点若干周期，持续超载再弹性扩缩；没有配对的角色切换/排空净费和尾 SLO 证明。
- [§§4.1–4.4、Tables 1/3](https://arxiv.org/html/2504.03775v1#S4)：同一 8B、1P1D 合成交接，单服务器 L20、4000/100 的 FlowKV Layerwise 变体/优化版 FlowKV 秒数为 `0.5338/0.0236`，跨 L20/H20 为 `0.8668/0.0519`；这是局部同管线对照。Table 3 的 vLLM-Disagg 是独立列，单机同长度 `0.6670 s`，Mooncake RDMA 也是不同后端。合成吞吐 Poisson、1/5/10K 输入和 256 输出；Table 1 10K/256、2 RPS 下合置 vLLM `286.97` 高于 FlowKV `285.14`，不普遍胜。LongBench 三个摘要子任务与 4P4D L20/H20 的 E2E 是不同实验；两种硬件 P/D 互换的结果不证明动态借用本身，且无真实高并发尾 SLO。
- **Books：已有覆盖。** `INFER-PD-DISAGGREGATION` [Ch55 §布局、表示与传输时序](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序)已有小片/成批传输、两端 layout 与完成资格；[角色借用](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#从固定角色边界到-slo-bounded-prefill-deflection)保留估算、借用代价和固定池回退。FlowKV 的双侧连续条件及工作点只记此日报，不把压低调用数当传输完成合同改变。

## QE-RAG v1：把输入错误从答案错误分开

- [§§3–4](https://arxiv.org/html/2504.04062v1#S3)：六个 QA 数据集上模拟键盘相邻字、形似字与拼写错误；20%/40% 指被选入扰动的查询比例，不是线上错误率。交叉 clean/corrupt 问题与各自检回的文档，能定位问题输入和取证各自的损伤，但干净版是实验可用 oracle，不能替真实用户复原意图。QER-RAG 只换用对比训练的鲁棒 retriever；RA-QCG 先用原问题取回材料供 LoRA 改写，再用改写进入 RAG，额外查询和生成不是免费。留存原问作回退和归因是工程建议，不冒充文章已做完整回退。
- [§5、Tables 2/4、Figs 4–5](https://arxiv.org/html/2504.04062v1#S5)：BGE 与 Llama3/Qwen2 条件，主要用 top-3、greedy、最大输入 4096，整体分数为 token F1。40% 注入下 Standard / QER / RA-QCG 为 `34.39/35.08/37.52`；20% 为 `38.04/39.09/40.16`。0% 时 `41.84/42.33/42.33` 的总体不掩盖子项回退（Llama3 HotpotQA `37.40→36.22` 对 RA-QCG），而 Direct-Correct 总体只 `27.93`。Fig. 4 单独拆 200/800 的错误/正确问题；不把答案分当召回或专名无误证明，局部初步交叉对照和整体输出口径也不并算。多一次取证和纠错、对比训练/微调与干净流量回归均计费，未给生产时延/错误分布。
- **Books：已有覆盖。** `AGENT-RAG` [Ch76 §文档结构、查询改写与答案核验必须分层消融](../../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)已有 query 意图、初检/rerank/答案区分及冻结输入的归因，对照题型和错误比例只留日报。

## LagKV v1：无需注意力权重的淘汰代理

- [§2.2、Eq. 5–11](https://arxiv.org/html/2504.04704v1#S2.SS2)为每个受压缩旧块用后一块的 K/V 通道 min/max 归一，再用跨通道标准差给每 token 打分，合 K/V 后在每块、每 KV head 选 top-k；sink、最后一个无参照整块和余量留着，未为每个 query 重算注意力分布。头与层保留可不同，递归式历史淘汰不是量化或可恢复压缩。报告的 `r` 是可裁剪块的保留比例；Eq. 10/11 再加 sink 和未裁剪尾窗，长短请求实际保留率不同。论文并未验证归一边角、物理打包、位置/页表更新和 FlashAttention kernel 的上线成本。
- [§3、Table 1、Appendix A](https://arxiv.org/html/2504.04704v1#S3)：Llama-3.1-8B-Instruct 与 Qwen2.5-7B-Instruct、两者 GQA，sink 16，三种 lag 窗。Llama 的 `L=1024,8×` LongBench `47.44→44.31`，64 位 passkey 部分匹配 `99.44→86.26`；同 L、8× 下 Qwen `100→66.88`，L 缩到 128 更低至 `15.07`。4×、L=1024 的 `96.57` 与文中引用 H2O Llama-3 的 `35%` 不是同 engine/同模型重新运行，不能写成等条件优越或确切百分点的机制归因；数字 tokenization 和每块 `rL` 要一起看。实际收益需把跨头保留表、打包、额外测试与语义回归计入；本文不证明吞吐或无损。
- **Books：仅报告。** [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)已有 KV 本身统计可作近似淘汰代理，以及物理页、位置和不丢原文的退路。LagKV 新的是下一块参考的经验打分；现有证据不足以将该启发式写成默认配置、引擎通用或确定的长记忆失效界。

## T1 v1：工具反证与剩余候选排序

- [§4.1–4.2](https://arxiv.org/html/2504.04718v1#S4)：生成多个解后，ToolV 由同 base 小模型提出可检查的计算/证据请求，读取外部工具结果再判是否淘汰；PRM/GenRM 在剩余候选按整体可置信性打分。验证两部分用教师数据蒸馏到各自 LoRA；gpt-4o-mini 为主要教师，PRM 用 Qwen2.5-Math-PRM-7B。工具有输出不等原问题建模或证据真实，错淘汰的正确解无法恢复；不是 teacher-free，也不是工具替模型完成全部证明。
- [§6、Figs 3–9 与 §7](https://arxiv.org/html/2504.04718v1#S6)：固定各自 generator，生成至多 64 候选，按同最终答案聚合加权；小 Llama 1B 工具＋蒸馏方案与 8B 的 headline 比较是 Best-of-N 对 **8B 单次 greedy**，不是等 token/工具/延迟预算。MATH500 受益偏可计算的中等难度，几何与最难档反退；GSM8K 的益处较小。MMLU-Pro 只在三知识领域报告：Wikipedia BM25 top-3 与 GPT-4o 生成的 gold 对照分开，后者不是实际检索准确率或真实 gold 验证。Fig. 9 的过滤后正确解比例需与原 `N=64` 候选和最终正确率分别看。实验不闭合生成、teacher/LoRA、工具执行/检索、错杀和重试的总成本。
- **Books：已有覆盖。** `AGENT-PLANNING` [Ch79 §完成证据与 Verification](../../../../../books/part-07-agent/79-planning.md#完成证据与-verification)已有冻结答案池、工具核子条件、原问题结论与 oracle passK 区分，及全部工具/验证成本。此处特有小模型两段 LoRA 与局部算术收益留日报，不把工具结果换成语义断言。

## RAG 污染防守反例 v1：两种防守验收不互代

- 只读 [§6 的防守比较及其限制](https://arxiv.org/html/2504.03957v1#S6)，不纳入攻击生成、构造、优化、复现或可操作参数。该节在同类开放域 QA 的受控 RAG 设置中比较查询改写、提示指令屏蔽、显式指令判别和额外可信假设下的证据补充。对同节的提示注入对照，提示屏蔽与显式指令判别有效；对索引内容失真，两者在作者测试下不提供等价保护；补额外证据也不保证恢复。不同设置仍有不同残余风险，单项防守检查不能替代来源完整性、检索与最终答案的分层验收。
- **应用边界及费用。** 这是特定试验的防护失效，不表明现实风险率或所列防守在所有输入无效，不证明任何来源登记/引文核验的实测收益。工程上应分开验来源加入和更新的权限/版本约束、被检证据的来源与主张支持、以及提示行为防线，并另计误拦、证据审查、额外检索成本和合法任务效果；材料不能支撑哪一防守足以独立放行。
- **Books：已有覆盖。** `PLATFORM-SECURITY` [Ch72 §从“文本是否恶意”到“谁获得了行为控制权”](../../../../../books/part-06-ai-infrastructure/72-security.md#从文本是否恶意到谁获得了行为控制权)已分来源 registry、检索证据 sensor、推理污染与独立执行门，局部提示检测不代来源真实性；本篇只保留有限的防守侧对照，不重复书写。

## AI in a vat v1：前向充分不等逆向可解释

- [§§4.2–4.3、5.2](https://arxiv.org/html/2504.04608v1#S4.SS2)：固定的是同一动作序列下的观测分布，不是外部真实世界状态。有限 transducer 的历史条件响应向量张成满秩时，Theorem 1 给出同接口的状态数下界，不是运行时间或任意近似模拟的内存界。用有符号系数的广义表示可做线性降维，系数不是可直接采样的状态概率；Theorem 3/Corollary 2 的最小性则限 predictive model，将有同一未来条件分布的历史归为同一类。
- [§6.1–6.2、Appendix A](https://arxiv.org/html/2504.04608v1#S6)：对给定 horizon，Theorem 4 要求给定下一状态后逆核只依赖当步动作，而非其余动作序列；可以定义后验也不保证能反向生成同一接口。纸牌只观察颜色时，计数保留前向所需信息，但含洗牌动作的原例不满足该反向等价，限制动作集则可能可逆。工程上分别核动作/观测支持、预测充分性和失败溯因须保的信息；没有给神经模型或生产沙箱的性能、安全、隔离验证，未读绕过路径。
- **Books：仅报告。** `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已把有限动作支持下的前向预测、真实状态和反事实配对证据分开；该篇更特殊的是理想 transducer 的反向等价条件，暂只保这条理论反例，不把它写成现有 learned simulator 的检查算法。

## SWiRL v1：错误终态轨迹在不同训练目标下的价值

- [§§2.1–2.3](https://arxiv.org/html/2504.04736v1#S2)：先离线运行检索或计算器组成轨迹，每个动作看到固定此前上下文和工具观测；过程过滤用 Gemini 1.5 Pro Thinking 判断每步合理，结果过滤比较最终答案与 gold。训练在缓存的中间状态上把下一次工具选择或回答作为动作，由模型给局部奖励，不是每次更新重新在环境完成全部 rollout。工具响应、合成/过滤和奖励调用均有成本；局部 judge 可误判，结果过滤的对照与终测依然依赖 gold。
- [§4.2/Figs. 4–6、Table 3](https://arxiv.org/html/2504.04736v1#S4.SS2)：固定用于微调的轨迹条数且模型有工具可用；由 Gemini 1.5 Pro Thinking 做的过程过滤在受测 SWiRL 四路比较最佳，保留一部分终态答错轨迹，结果筛选一般落后于无筛选（MuSiQue 例外）。同一组 SFT 的过程加终态过滤反而强于只按过程过滤（Fig. 5，Gemma 2 27B 在此判最终答案，不做过程过滤）。等轨迹数不等相同中间状态、训练 token、筛废率或真实工具调用预算；Table 3 用过程过滤同一模型和提示评价步骤，不能独立证明真实逐步正确率。Table 1 的不同模型和来源基线不是固定生成预算，保同基底有限消融，不用平均相对提升外推。
- **Books：仅报告。** `TRAIN-RLHF` [Ch31 的过程证据](../../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度)已有局部 judge 与独立终局证据的分工；本例的 SFT/离线 RL 筛选反转保为实验反侧，未隔离错终态比例、轨迹多样性和算力，不能推出一般数据保留配方。

## SCAM v1：防守评价的实采和合成不能互代

- 只核 [§§4–6 的防守比较](https://arxiv.org/html/2504.04893v1#S4)，未打开样本、构造、生成或复现材料。同一 VLM 组按无干扰参照、实采与合成版本分列物体识别；99 个 VLM 的 §5/Fig. 4 汇总相对参照下降约 26 与 35 个百分点，方向一致但量级不相等。Table 3 只对无干扰准确率超过 90% 的组汇总一致/不一致，仍出现单边失效，不是实采覆盖率或线上风险率。LVLM 则另用生成式分类协议，不混成同测试口径。
- [§6](https://arxiv.org/html/2504.04893v1#S6) 的英语和单一提示协议限制推广；encoder、主干与训练数据横向共变，同主干只换 encoder 的受控试验是后续工作。防守验收保留无干扰效用、实采持出及合成代理三账，另付实采标签、模型/配置复核和合法输入退化成本；不把少数模型的表观稳健认证成上线安全或具体防守机制的实测收益。
- **Books：仅报告。** `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有配对控制、分人口报告与持出复验原则；本例只增加视觉分类的有限反侧，不增加 Ch72 的防守执行机制。

## DOWN v1：条件协作的质量与调用成本

- [§§3、4.1–4.2](https://arxiv.org/html/2504.05047v1#S3)：首模型生成后，以输出 token 概率的均值（无 logits 时用口头自报）过门；高于阈值直接答，否则两轮三 Agent 再经投票或另一个 judge。门限按任务与模型规模设，不把两种置信代理看成可互换的校准概率。完整费用还包括扩展上下文、所有 agent 调用、judge 与校准；平均调用数不包含 token/时延合同。
- [Tables 1–2、§§5.3–5.5/Table 4/Fig. 4](https://arxiv.org/html/2504.05047v1#S5.SS3)：同 MUSR、GPT-4o-mini 时 DOWN-Vote 对始终 Debate 为 `57.09% / 1.80` 对 `57.32% / 6.00`，较少调用但非同准确率；Qwen-2.5 72B 的 DOWN-Judge 对 Single-CoT 为 `57.76% / 1.33` 对 `58.93% / 1.00`，更多调用且更差。StrategyQA Table 4 在现有 Debate 上加门也有 Qwen `79.91→79.48%` 的反侧；Fig. 4 没给通用最优阈值。都是受测任务、设定和调用统计，不是等 token 或线上尾延迟；高置信漏掉应复查的题与讨论改坏原答案须分别验。
- **Books：已有覆盖。** `AGENT-MULTI-AGENT` [Ch82 §Delegation 应由任务状态与不确定性触发](../../../../../books/part-07-agent/82-multi-agent.md#delegation-应由任务状态与不确定性触发)已写按不确定性和剩余预算触发、误判与单 Agent 回退；[Ch80](../../../../../books/part-07-agent/80-reflection.md)已有同源自评的漏检、不必要修订与独立复验。DOWN 的调用/质量反例仅作日报证据，不保阈值配方或重复写书。
