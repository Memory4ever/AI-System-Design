# 2026-11-05 具名首次必要 Source

范围：BJT 2026-11-04；具名处理 `2611.05104`、`2611.04897`、`2611.04794`，续批增加 `2611.04042`、`2611.04449`、`2611.04215`，再续 `2611.05377`、`2611.05249`、`2611.05155`；新续首次 Source 为 `2611.04958`、`2611.03992`、`2611.03899`。Source 记录者 `nov05_source_slice`，非自身笔记的独立复核者；每项独核者由 root 协调指定，作者另做 actual-owner 比较及 Books 处置。已 fresh 读取 AGENTS、当前研究/Report 合同、统一入口、来源使用说明与 Daily/arXiv 组、ROADMAP 与本日 checkpoint；新续批重新完成该加载。复用本日 `RESEARCH.md` 与 `REVIEW.md` R2/R4、`REVIEW_SLICE.md` S1–S3 的完整题摘准入，不重做初筛，不借其他日期/Weekly。

本页人工笔记以精确 v1 官方 HTML 为必要证据，原件由 curl 成功下载到同目录；没有运行作者代码、复现实验或核验物理部署。以下性能全是作者报告或作者模型输出，不是本项目测量。日期沿用作者已核官方公告日列表；v1 提交时间仅核版本身份，不改名为公开时间、不据此证明全球首次。已完必要项的 abs 原件均只列 v1，已有 notice/元数据与必要正文未见具名更早同核心正文或撤回/纠错信号；这只是本次有限检查，不证明不存在其他渠道。

## 05104 — Workload-Static Optical Circuit Switching for Scalable LLM Inference Decode

- 原文：[精确 v1](https://arxiv.org/html/2611.05104v1)；原件：[source-2611.05104v1.html](https://arxiv.org/html/2611.05104v1)；已有身份：[abs](./abs-2611.05104.raw)，history 为 v1 `2026-11-03 16:00:07 UTC`。本次读 §1、§3–7；为固定通信成立条件和能效反侧定点读 Appendix A.4、D.4，不遍读 29 页附录或代码。
- 准入命题仍支持，暂拟 `2+2+2=6` 不变：新的设计点不是“光更快”，而是固定部署的通信 support 可先确定，因此 deployment-time 联合规划 optical host graph、并行分组、collective phases；OCS 不必跟着每 token 重配。§3.1/Table 1 的固定量是 rank groups、axes、primitive、调用次数；batch/routing 仍会改 payload。§3.2–3.4 在同一 accelerator port budget 下把端口给 fold/chord 以减串行 phases，或给 parallel circuits 增 bandwidth；多个 attention/FFN 逻辑视图共享同一物理 graph，routing 可经 accelerator relay。额外边只有被具体 schedule 使用才有效。
- §3.3 Eq.(1–3)：`T_i≈h_i λ_i+v_i/(p_i R)`；减少 phase 的收益约 `Δh λ_i`，增加 multiplicity 的收益约 `v_i/[R p_i(p_i+1)]`。这给出小 payload 偏 latency shaping、大 payload 偏 bandwidth shaping 的条件交叉点，不是所有轴/所有 batch 都一律选低直径。不是把成熟 α–β 原理本身计作发明，增量是 composite decode schedule 的静态联合嵌入与端口取舍。
- **关键反侧 A.4/§4/§7：** 拓扑 support 固定不等于所有 per-pair bytes/compute time 固定。固定 phase/规划输入可用 capacity padding/bucketing，带额外流量或多份 plan；capacity overflow 的 dropped/deferred 路径是讨论而非已验证 inference 正确性。作者 simulator **不实现 router/capacity/overflow**，按 uniform declared payload 运行；主评价 balanced expert routing，无 skew。若为获得均衡修改 router，会改变质量，明确在本论文范围外。主评价还不含 compute–communication overlap，HOP-B 只另作敏感性；因此不能称实际动态 MoE 部署已证明静态计划稳健。
- **评价合同 §4–6/Fig.4–7：** GXNET 是 shape-exact graph/roofline workload emulator，compute window 的时间是估计；Simlette 是以 UALink 式 flit/credit 事务建模的离散事件 simulator，不是 576 卡集群实测。当前硬件 ping-pong/本地 memory latency 只用于 grounding，端点/协议/switch 分解仍需假设。analytical 模型忽略 contention/credit stalls；§5.4 给出详细模型可分别慢至约 2×/1.9× 的反侧。Simlette deterministic；jitter、tail latency 分布在范围外，不能产出 P95/SLO attainment 保证。
- 主要 Fig.4 对比是总 576 accelerator scale-up domain 中 **512 serving、64 cold spare**，Rubin-like RX00 参数，Megatron 5T MoE/GPT-OSS-5.3-like、5M context、按 batch 各自搜索 Helix parallelism 的 deployment envelope。EPS/hybrid 是二层 4:1 oversubscribed，all-OCS nonblocking；不是固定相同 parallelism/相同 fabric budget 的单变量实测。batch 1 的 GPT-OSS-5.3-like 输出为 775→1277 tokens/s/user，interactivity 即 TPOT 的倒数；摘要 65%/119% 分别是模型 interactivity/energy-efficiency 上限，不作通用生产收益。数值用的模型/accelerator precision 等完整配置若未逐点抄核，报告不得补造；主文 Table 1 例子为 FP4，不足以冒充每个 Fig.4 点的精度合同。
- §6.1 有限反证：GPT-OSS-5.3-like batch1 去除 EPS oversubscription 需 4× spine switches，而 modeled collective time 只降 3.2%；支持该配置以 latency 而非仅 oversubscription 为主，但不消除所有对照差异。§6.2 Megatron 随 batch 增长 attention/KV 变主导，constant OCS saving 占比从 34% 降至 7%；这不是跨模型恒定收益。
- **能效额外边界 D.4/Table12：** 功率为 component TDP/max、非 load-aware；OCS per-port 为作者 internal projections，all-OCS 假定 accelerator CPO，并把 switch-side CPO energy/bit 用于 accelerator attach；RX00 rack power 等有投影。故 tokens/MW 是建模结果，非实测能耗/电费/TCO。作者 §7 明确将 physical validation、overlap、routing imbalance 留 future work。
- 可安全交接的长期命题：固定部署不变的是 communication support，允许把光重配时间从 decode loop 移到部署期；在端口预算内共同选择 topology 与 collective phases。是否存在长期 Books gap 由作者核现有 owner，Source 不预授 NC/I，也不把仿真推为实物验证。

## 04897 — TapeSAC

- 原文：[精确 v1](https://arxiv.org/html/2611.04897v1)；原件：[source-2611.04897v1.html](https://arxiv.org/html/2611.04897v1)；已有 [abs](./abs-2611.04897.raw)，v1 history `2026-11-03 13:43:20 UTC`。本次必要读取 §2.1、§3、§4–5，重点方法/反证/评价合同；未检查实现或运行 opcheck。暂拟 `2+2+2=6` 不变。
- **实际增量 §2.1/§3.1–3.2，Fig.4：** eager `TorchDispatchMode` 记录实际执行的 operator/tensor value tape，`saved_tensors_hooks` 给出 backward demand set P；被 discard 的值由 id 替代而不是持有 tensor。backward unpack 时，从最近 saved/leaves 出发重放该值的 producer closure，按 dependency order 执行、最后一次 use 后释放；不再为了注册 saved input 而重跑 down projection 等 dead nodes。保存某输出后，其 exclusive ancestors 可能整体变 dead，所以保存收益取决于已有 save set，不能独立逐 tensor 相加。重放 whole call；存下 attention LSE 不意味着需要 attention output 时能只重跑 kernel 的剩余一半。
- **正确性不是无条件 claim §3.2/§3.3/§4.2：** inplace update 产生新 value id，view/base 共享 storage 的 bytes 只计一次；replay 不写 saved value/leaf 而写 copy。参数按名字记录，backward 重新取得，避免 FSDP2 把 forward unsharded 参数一直 pin 住。mandatory set 含 collective outputs（不重复通信）、data-dependent-size outputs（避免 backward CPU–GPU sync）及 dispatcher 看不到的 kernel 填充 buffer（否则重建为空）。绕过 dispatcher 的 custom `autograd.Function` kernel 需一次性 `torch.library.custom_op` 注册才可重放；否则 outputs force-save，会耗光预算/OOM。不能宣称任意既有 kernel 自动可见。
- §4.2 小网络 views/transposes/inplace tests 中 **random operators 和 leaf mutations 被 rejected**，不是已证明支持 RNG/任意状态副作用。正文没有给任意 Python/IO/外部状态副作用的安全重放合同，此项为 Not Disclosed，不自补“保存RNG即可”。注册 kernel 的 output/gradient 与 stock 一致并通过作者 `opcheck`；两个 397B block 输出/参数梯度 bitwise；三模型首步 loss 允许 float32 1 ULP，500-step loss trajectories 相随。它们不能证明所有模型/所有训练历史均 bitwise 等价或最终质量不变。
- **预算/solver §3.4 Eq.(8–9)：** warmup/profile 各2步；每 region type 取常见 op sequence 的一个 reference block，CUDA event 两次取较短 node time，size/time 按 tokens 线性缩放；其他 op sequence blocks 只存 mandatory。step must-only peak 含模型状态/communication/temporaries；capacity 从 `f*device_memory` 扣 non-torch、fragmentation、约2% margin，再为额外保存 storage 计费。实际 observed reserved approaching limit 时增加 fragmentation estimate 并缩 plan。不是仅约束 activation saved bytes，也不是所有 workload 永不 OOM 的保证：base 超容量仅能回 mandatory，并不凭空释放不可省内存。
- 逐 region beam search 保留至多24个 frontier sets、每 set至多12 candidates，属 **approximate** frontier；随后 discretized multiple-choice knapsack 对这组候选精确求解，不等于全空间全局 Pareto optimality 定理。默认 step-peak 模型把所有 saved bytes 同时计费，作者模型 early-backward peak 时近似紧，host-offload 等 late peak 情形可过保守；peak-aware window 模式有描述但非主评价。token buckets 按 upper edge 计费；跨 rank max token/min capacity、rank0 解并 broadcast，不是每 rank 独立最优。op timings 对可重叠 kernel 会高估收益：测得增益只是预测的77–95%，不可把 predicted savings 当实测。
- **可归因实验 §4.1–4.5/Table2–4：** 三模型全 FSDP2、无其他 parallelism；27B与35B各16 GPU/2 node，397B为64 GPU/8 node；local batch 27B=18，35B=16/48，397B=16。GPU SKU、主实验输入序列长度/precision、完整软件栈、独立重复 run/CI 为 Not Disclosed（此处未从命名补推）；显存指标通常 rank0 peak PyTorch reserved %，step time通常median、397B用mean。固定 save set 切 block recomputation/replay 隔离 executor，换 save set 才隔离 planner，不把两者混为纯 replay 收益。must-only 在这些模型 mandatory set 恰为空，不代表所有应用都空。
- 作者 fixed-save full-checkpoint 比较：replay step-time reduction 27B/35B/397B分别3.0/1.7/1.8%；planner `f=.90` 对 full-checkpoint 为6.3/13.9%（前两模型），代价是使用可用显存而非宣称同内存收益。35B local batch48 的 H1–H3全OOM，TapeSAC重规划仍比full快5.6%；不外推其他batch/硬件。§4.3/Table4 中约1.15s少重算只兑现约0.97s step缩短，其余被attention额外copy和reduce-scatter等待吸收，是 GPU-time 不等于 E2E 的直接反侧。手调H2/H3在27B距frontier仅0.6–0.9%，不能宣称手工策略总很差。
- **额外评价边界 §4.6–4.8：** 与 `torch.compile` budget 对比转用可编译的 Qwen3-8B、8GPU、FSDP、每GPU 2×8192 token；两侧各对自身 full/no-checkpoint endpoints 归一，不是27B/35B同配置直接谁绝对快的证明。35B real-data 500steps、local batch16、相同数据顺序、两对node交换运行先后，total-time reduction8.0/11.1%，包含16次solve/sample steps额外3.7/8.3s；rank0 reserved约37.2%→75.5/75.7%，不作“同内存8–11%”。host bookkeeping约24µs/operator，在作者≥2048 tokens/block可隐藏；小token/CPU瓶颈不保证隐藏。397B相对H1快2.7%、rank0 reserved91.8→79.3%是该配置作者结果。
- 可安全交接的长期命题：checkpoint 的单位应落在 backward consumed values 的生产闭包，保存收益及显存peak应联合估价；dispatcher可见性、alias/副作用和跨rank预算是成立合同。不要借标题把 approximate empirical frontier 写成全局最优，不预授现有 Books gap。

## 04794 — Bevy / Accelerating Offloading-Based MoE Inference by Interleaving Concurrent Requests

- 原文：[精确 v1](https://arxiv.org/html/2611.04794v1)；原件：[source-2611.04794v1.html](https://arxiv.org/html/2611.04794v1)；已有 [abs](./abs-2611.04794.raw)，v1 history `2026-11-03 12:30:30 UTC`。本次读 §1、§2.2–2.4、§3–5、§7；必要正文足够，不开无关代码/复现。暂拟 `2+2+2=6` 不变。
- **新增的 cache–prediction 反侧 §2.4/Fig.2：** trace-driven simulator，Qwen3.6-35B-A3B、ShareGPT decode、8 concurrent requests，比较 ProMoE/Mixtral-Offloading/FineMoE 三种 predictor、共同 LFU，在固定 **80% nonresident target-layer demand coverage** 下度量 selected nonresident experts 的 precision。cache增加后，一方面非驻留候选的needed比例下降，另一方面实际cache倾向已装好易预测专家。作者用同needed/unneeded数量但组内随机选的cache分离二者；实际cache比randomized进一步降precision，支持后一个解释但不是所有cache/predictor的普遍定理。30% cache含54.1% target-layer demand仅该trace均值；不要混成缓存hit ratio普遍率或“cache越大端到端越慢”。
- **runahead 实际机制 §3/§4.1：** 对独立并发请求，job_l 执行 MoE_l 再执行常驻 attention/gate_(l+1)，提前暴露真实下一层专家需求；只要本请求选中expert全ready即可执行，不等同层所有请求。GPU计算ready jobs时，link从SSD取其他已确认missing experts，而不是猜下层router。首层attention/gate和最终LM head仍全组执行；每step全请求仍共同开始/结束，只在step间改变请求集合，因此不是无barrier连续异步token，也不是 speculative/修改router。
- **不能只最大化overlap §3.2/Fig.4–5：** 拆开请求反复读shared weights，compute time可能盖过通信隐藏收益。作者例 Gemma4-26B-A4B、6 concurrent Agentic Coding、30%cache、M6，整batch compute56.5ms、单请求逐个126.8ms；fetch随step可55.7–160.1ms，固定分组不适配每步。总step至少为compute/link busy两者较长者，idle越少也不保证step短。global least-miss-first可让长期多miss请求落后，最后独自完成尾部工作而无其他工作可overlap；不能把runahead简单描述为优先cachehit永远向前。
- **具体调度与代价 §4.2–4.3/Algorithm1：** compute优先lowest-layer ready job，并把该层当前所有ready jobs组成单batch；fetch按`(layer, remaining missing expert count)`字典序，SRTF只在同层内打破平局。每个layer可重新组合而非step级固定partition；不为扩大batch主动等待。优先lagging既限制尾部也创造batch机会，但正文是此设计与实验支持，非全workload最优性/公平性定理。等待凑batch可能减compute，却延后gate暴露/fetch启动，未来净收益无法在commit时保证。
- **cache同步正确性 §4.4：** 同expert pending fetch去重共享；lookup立即pin resident，新fetch先reserve+pin；refcount包括共享pending fetch的所有jobs，GPU job完成后才release，只能evict零ref条目。runahead仅在cache足够装下所有并发请求各自所选experts、**不依赖sharing** 时启用以防deadlock；例16请求×8expert=128 entries。不能漏掉该capacity前提，把任意小cache都当可运行，也不能只说LRU/异步fetch不提pin lifetime。
- **实测合同 §5.1：** llama.cpp改graph builder，job group单ggml graph、复用compatible graphs/CUDA graphs；Metal+CUDA。两平台是Apple Mac mini M6 24GB unified memory/512GB SSD，与Jetson AGX Thor 128GB unified memory/Samsung9100PRO2TB PCIe5×4 SSD，不是离散GPU HBM+host DRAM offload实测。模型Qwen3.6-35B-A3B/Gemma4-26B-A4B均Q4_0；Chat=ShareGPT、Agentic Coding=SWE-agent trajectories；expert-pack SSD layout、8 reader threads。llama.cpp baseline用LRU，SpecMD用Least-Stale/预测top-k×1.5，FineMoE用其policy与4096 expert maps/distance3；两预取baseline至多2 reader线程做prefetch，其余保留demand fetch。主结果并非完全同eviction policy，§5.3才统一LFU做归因。
- 每run decode512steps，前256 warm cache剔除，**观察到SSD-read slowdown的steps也从每个系统比较中剔除**。Thor锁最高CPU/GPU clocks；M6 baseline用idle dummy kernel避免降频。主要指标decode tok/s，不含prefill/TTFT，不等于在线arrival下p95/E2E/SLO。prompt长度分布、逐请求output长度/到达过程、系统版本/commit、独立重复run/CI、被剔除slowdown比例为 Not Disclosed；不能补造统计置信或storage-jitter稳健结论。
- **数字各自绑定配置 §5.2：** 30%cache、两模型两设备两workloads、concurrency2/4/…/16共40 configs，作者Bevy比fastest baseline为1.01–1.38×、比llama.cpp1.29–3.46×；two requests最小1.01×（Gemma/Thor），并发少时可overlap对象少。8 concurrent Chat、cache10–70%扫描，fastest baseline1.07–1.55×、llama.cpp1.26–2.83×。不能把不同实验最大值乘起来，3.46×与1.55×也不是同一全局性能保证。
- **归因与关键反侧 §5.3–5.5/Fig.10–13：** Gemma/M6/8 Agentic Coding/30%cache、baseline统一LFU后，Bevy GPU busy time仍为baseline1.6–1.7×，但86%与fetch重叠，所以step更短；预取baseline多取1.4–1.5×experts，预取中51–64% unused。调度ablation同配置：compute FIFO使step长12.3%，globalSRTF fetch长1.7%；三替代的GPU idle都不增加，变慢来自更多shared-weight读取/小batch。Bevy+Mixtral式prefetch仅Qwen/M6/AgenticCoding/30%cache，2/4并发吞吐反降4.2/5.4%，8+并发link几无idle因此基本不再prefetch。这不证明所有预测或其他平台永远无用。
- 可安全交接的长期命题：expert cache改变的是“尚未驻留需求”的预测难度；独立请求可通过分层ready执行提前暴露真实需求，但必须以动态batch、lag-aware order和pin/refcount约束换取有效overlap。适用边界是少量并发、稀疏expert demand、可缓存/offload；长prefill或大batch趋向需要大部分experts时，原文§2.2仍保留层级streaming方案的合理性，不宣称runahead普遍替代。

## Source 交付边界

九项首次必要阅读已完成并保存。以上只授作者继续 actual-owner/采用命题收窄，不授独立复核通过、Books整合完成或本日完成。未修改 README、RESEARCH、EVIDENCE、REVIEW、Books、State、索引，未 stage/commit/push/清理已有文件。代码/复现实验未开展不应伪写成访问受阻；04042 artifact 尚未公开，正面采用限论文正文能支持的条件性机制，不声称独立实现核验或复现。

## 04042 — BADC / Testing Processor Contracts in Speculative Decoding Engines

- 原文：[精确 v1](https://arxiv.org/html/2611.04042v1)；原件：[source-2611.04042v1.html](https://arxiv.org/html/2611.04042v1)；已有 [abs](./abs-2611.04042.raw)，v1 history `2026-11-02 22:36:35 UTC`。公开日沿用作者/独核本日官方列表依据，不以提交日移窗；当前abs只列v1、必要正文未见具名更早同论文公开正文/撤回纠错，既有upstream bug reports是本文背景而非本文first证据。必要读 §1–7/§9 data availability，理论定点 Appendix B/C.1，test-power C.5，trained-checkpoint评价 E固定设置/F/H，以及诊断反证I；没有遍读/运行全工具或提供攻击操作步骤。准入 `3+2+3=8`、正确性反证深入不变。
- **新增机制/合同 §3/Lemma1、Appendix B：** 分布保持对象是固定 engine/model/prompt/config 的 **processed sequential kernel**，包含processor、stop与return-map，不能只看正确model logits。logical prefix是已commit前缀加该verification position之前已接受的draft；evaluation buffer含尚未验证draft，两者不能混用。每个reached verification/bonus位置需要同logical prefix下与sequential观察等价的processor state；不能多读未来draft，也不能仅用block前committed prefix而漏当前位置之前draft。candidate filtering/后被拒绝调用的state update必须不污染此状态；仅crop target KV不证明processor state回滚正确。
- Lemma是**充分非必要**composition：deterministic prefix-based drafter（point-mass proposal）；acceptance/residual/bonus正确、使用实际proposal law；每逻辑位置fresh randomness不影响先前target/draft/reach decision；processors deterministic、无external-state callback；每次emission前依committed prefix执行stop（含first/bonus），discard stop后evaluated tokens，return map相同。Appendix B按reached位置归纳sequential conditional，再push-forward到returned law；不要求同seed逐token相同，不要求草稿模型质量相同。model-based stochastic drafter不是此proof覆盖对象，内部random/external-state processor也不覆盖；D4 logprob records另有合同，不在该lemma内。不能从contract违例反推所有输出分布必有差异，本文也给no-converse说明。
- **BADC方法 §4.1–4.4：** tiny随机模型穷举sequential reference，adapter需match prompt/horizon/EOS/features/stop，engine厂制processor每prefix重建并沿prefix重放。reference“exact”相对于adapter mirror与浮点，不是理想实数golden oracle。检测直接比spec-on/off returned-output laws；结构witness必须为P=0且违反预注册predicate，单纯数值zero不算。固定有限event family后用带multiplicity的Clopper–Pearson bounds，`max_A(L_on-U_off)`给两arm TV下界；within-arm i.i.d. Bernoulli是nominal joint coverage前提，seed不同不证明i.i.d.，不要求cross-arm/event独立。测试未拒绝只是该事件族/功效下未拒绝，不是conformance；no proposals为inconclusive。
- **cause确认与边界 §4.3–4.4/§6.2/Table1/3：** mechanism compatibility只与一个已供应hypothesis相容，不排除其他机制、不进detection决策。fresh samples下frozen repair验证剩余差异只覆盖冻结events，不证明全输出分布相同或production repair。HF研究干预每call重建state并重放prefix，而非已上线修复；LCP intervention改正确logical prefix。cause按code site跨版本/manifestations去重，两个confirmed causes不是每个feature各算新bug。报告若用“发现”须明写source-informed/pilot-informed、非blind discovery。
- **历史实验证据 §5–6.2：** 26 configs/5 fixed CPU builds：Transformers5.17.0、5.17.0+xgrammar0.2.8、5.12.0公共control；llama-cpp-python0.3.19/0.3.35；tiny Llama-style V7/horizon3和GGUF V10/horizon4、prompt-lookup，非production model。每初试arm20万draw、确认unrepaired每arm100万（repair arm HF100万、LCP20万）；预算/error family分开。source+state trace+干预支持LCP callback读未验draft、HF stateful CFG/SynthID candidate calls无rollback两cause。SynthID未独立repair，只共享statecause；xgrammar主要crash、crash-free bound不足阈值，不能当silent corruption。LCP visible短completion不自动违反min-length，因为API隐藏internal token；没有registered predicate时只用分布差异bound。
- **必须保留的test-power/对照反证 §6.1/6.3/Table5/C.5：** 部分top-k/top-p/repetition组合实则关闭draft，不能记通过；remaining NR probes没有全event-family power评估。C.5只是posthoc单event粗量级：20万draw时约0.011–0.022差异才约半数检出，不能当完整power保证。10 heldout-model/prompt campaigns的directed与random选取在供应feature/机制知识下cause recovery无优势；有一个driver缺raw导致INVALID，19–20/20是missing-unit界，不能补满。permutation comparator每个被测family至少与BADC同样常检出，guidance甚至更常；两者零假设/效应阈值不同，因此也不证明两方法等价。hypothesis事件主要帮guidance，未证明普遍诊断增益。
- **单trained-event结果及完整限定 §6.2/Table4、E/F：** SmolLM2-135M-Instruct固定revision、Transformers5.20.2（非main），RTX3080、Torch2.11.0+cu128、FP32/eager/eval、TF32关；一个pilot-selected prompt/event，在冻结后每arm1024 fresh requests。event为first returned token落预先选定1021 IDs集合；ordinary/native-lookup/control rates为80.37/14.16/81.35%。60.26百分点是 **nominal joint95%/within-arm i.i.d.前提下该event差值和returned-sequence TV的下界**，不是全部prompts bug率或TV上界。functional-prefix-history control与ordinary event gap上界6.95百分点，不是1%/全分布恢复；它同时改变cache execution/full-prefix recompute，不能独立隔离唯一cause。
- **证据完整性反侧 F/H/§9：** F承认collecting child输出目录不合预期，11 raw files byte-identical复制到canonical位置且lineage保留；original Torch wheel digest未验证，原执行历史无独立integrity audit。noncollecting Linux frozen analyzer因两float receipt约1e-19差异返回INCONCLUSIVE，macOS未报告完整replay；补充authenticated recount与counts/endpoints一致但不override该停止。第二host复用同collector/checkpoint/seeds，3072 first tokens完全相同只作reproducibility，不是独立采样、不pool N/缩CI；native/control的完整sequences仍分别26/85个不同，不能冒称全序列bitwise。H保留约80秒wall/monotonic时间差未解释，时长不作throughput比较，execution-history为operator attestations非独立audit。§9 replication package privately prepared、acceptance后拟公开；本次没有artifact/engine独立复现，因此论文实验仍是带上述qualification的作者报告。
- **历史/当前版本边界 §5/§6.4/Table6/§7：** vLLM0.8.5.post1、L4、tiny Qwen2 V8/horizon3、CPUfp32 reference vs enginefp16，V1的45 valid/exposed配置被两法检出且controls clean；这些已公开families不是新cause计数。V0负control失败、seeded draws dependent，7 exposed detection不授nominal bounds/归因且不计新defect。新vLLM0.30.0/main ac9126e5的后续run因prior-public-cause integrity rule全INCONCLUSIVE、count0；source persistence不扩runtime/repair覆盖。不能写“当前vLLM/Transformers全部都有此漏洞”或自动推SGLang。
- **诊断与RL不能外推 §7/I：** I只是author-constructed archived-law offline multinomial simulation，incomplete library/lowN可错归null或多义；CP-set不等完整BADC且operating points不匹配，不能宣称新算法诊断优越。workflow comparison的两arm都无diagnosis/patch、BADC sessions没跑oracle，90分钟是censor值而非实际测得移植耗时。没有trainer–engine run，sealed reward-bias intervals含0，不能声称PPO/GRPO质量/收敛已受实测损害；只指出rollout依赖正确采样与records合同的潜在系统关系。
- 可安全交接的长期命题：speculative distribution guarantee是sampler与processor-prefix/state、stop/return-map的组合合同；测试要区分score/history witness、returned-law差异、repair frozen-event residual、logprob-record正确性。只采用这些可迁移接口义务与具名失效机制，不采用普遍故障率、当前版本结论或诊断胜利。root负责本项首次必要/owner独核，不重复首三项的独立复核。

## 04449 — Near-Zero Token Embeddings Silently Stall Training in Gated Sequence Models

- 原文：[精确 v1](https://arxiv.org/html/2611.04449v1)；原件：[source-2611.04449v1.html](https://arxiv.org/html/2611.04449v1)；已有 [abs](./abs-2611.04449.raw)，v1 history `2026-11-03 07:39:19 UTC`。本次必要读 §1–5/§7，理论只定点核 Appendix B 的nondegeneracy/standing assumptions，训练与overhead定点 Appendix D/E，不遍历全部仓库/附录目录或运行复现。`REVIEW_SLICE` S3已准入，`3+2+3=8`不变；root own本项必要/owner独核。
- **新增链条不是一般gradient爆炸 §2–4：** 从未出现的untied input row在AdamW无输入梯度时按`∏(1−η_t λ)`缩小，而output row仍参与softmax梯度；tied embedding可获output梯度（作者survey中未见同类near-zero row）。near-zero current input遇bias-free zero-at-origin readout factor：SiLU gate或linear query会同时压住从历史state取回的正常幅度；连续Pre-RMSNorm层残差停留RMS≪sqrt(epsilon)，backward约乘1/sqrt(epsilon)每层，直至attention注入context或hidden norm离开floor区间。重点是forward readout受抑后连续norm的放大，不只是门函数导数异常。
- **因果/理论反侧 §3.2/Fig.4/Table1、Appendix B：** first-layer gate仅detach backward仍巨大，straight-through打开forward而保留backward derivatives就大幅压低梯度，支持readout解释。`1/r`与depth-saturated两regime有条件：nonzero historical state、zero-at-origin但非zero局部导数、prefix Jacobian gains非递减、输入/返回梯度与dominant singular subspaces不近正交；离开near-zero/attention后Jacobian与backprop梯度有r-independent bounds。不能把所有SSM/所有loss方向写成必然`1/r`发散；有限depth最终有gain ceiling，所谓35orders是测得范围，不是无限数学发散。
- **architecture/position是关键反证：** tested Transformer在t>0可从attention prior tokens恢复，有BOS可避免该initial位置风险；无BOS/bias-free PreRMS的t=0亦可能异常，不称Transformer全安全。Kimi-Linear的conv query在t>0由历史保持非零，但t=0缺历史时不同；xLSTM虽sigmoid gate(0)=.5，linear query仍使t>0 readout消失，而t=0无历史matrix Jacobian反倒bounded。RWKV token-shift/LayerNorm bias另可恢复。parallel-attention hybrids与深gated前缀不同，有限spike/overflow层次不能混同；“gated”只是分类，实际owner命题要以readout-at-origin与history路径为准。
- **数值与optimizer区分 §4.1/D：** 有限gradient entry超`sqrt(FLT_MAX)≈1.84e19`就可能使FP32 squared L2 norm为inf，全局clip coefficient=0；若norm finite但极大，globalclip也会把backbone缩得几乎无fresh update。zeroed当前batch梯度不等参数完全不移动：stale AdamW momentum/weight decay仍可coast。作者反事实用同optimizer state下zero-gradient step分离fresh-batch displacement；新触发行初始momentum零，clip后不能self-heal，下次可重复触发。只把globalnorm换FP64可避免inf并heal embedding，但首触仍把backbone压至精度/Adam epsilon以下，所以“finite norm/weights在动”均不足以证明batch有用更新。
- **survey与真实触发分母 §2/§4.2：** 291 HF repos=280 distinct tables、11 mirrors全属Transformer；67 repos有reachable近零row，20/38 surveyed untied gated/hybrid=52.6%，0/101 tied，不外推全开源总体/架构因果率。threshold是L2norm<1e-6；reachability做decode/re-tokenize+8 templates，排alignment padding/unreachable entries。979 sampled reachable rows中92% output norm仍≥.3×vocabmedian，不能由input nearzero推它生成概率必为0。OLMoE 364M corpus sample里251rows无出现支持decay机制，不证明整个5.13T corpus穷尽未出现。
- 多语/模板触发与英语不同：8000 documents/dataset、15corpora/14models的`1−(1−p)^128`是由perdocument rate估算128sequence batch hit，隐含抽样/独立假设，非真实测出的所有训练stall率；英语web/SFT/code/math该sample0不能证明永不触发。实际Nemotron4B Telugu 1000step CPT链：62/131072近零rows，32.3ppm tokens，22.5% hitbatches，88.1%hit发生inf，即19.8%allsteps fresh update丢失；这是该corpus/packing/model/clip配置，不能当所有模型20%。rank16 LoRA冻结input embedding的9checkpoint测试无该梯度路径，inference本身也无clip；4model合计16384 rollout tokens未采到nearzero是有限样本，不证明RL prompts/template下full-finetune安全。
- **GroupClip §5.1/Table2/D的机制与反证：** 将input embedding与backbone分别clip，并用FP64或copy-free rescaled embedding norm；只FP32 decouple能保护backbone却不保证巨大embedding row自身heal。released checkpoint上关decay不能撤消step1已存在的nearzero，mask/freeze牺牲其学习，reinit会改初始rare-token预测；GroupClip不改forward，first-contact单位norm AdamW使作者遇到的行恢复。主comparative训练全用FP64版本；rescaled variant单realgradient+注入spike与FP64最大相对差2.3e-7及短overhead测试，不冒成全部长期比较都用rescaled跑过。
- **训练评价合同 §5.1/Table2/D：** H10080GB、FP32master/BF16autocast、fusedAdamW(β=.9/.95、wd=.1、peakLR2e-5)、1000step/16384tokperstep(32×512)、3seed identical shuffled batches；Nemotron3Nano4B/FineWeb2 Telugu，FalconH1-1.5B/FineWeb2 Mongolian。FLORES200devtest PPL分别13.44±.17→13.04±.19、15.68±.11→15.58±.10；保持有限适应实验，不作通用benchmark收益。FP64 transient3.1GB在该backward peak以下才使peak69.7GB不变；oneH100 Nemotron/15 timedsteps after3warmup，step2.88/2.84/2.85s(global/FP64/rescaled)、clip18.8/21.2/20.8ms。所谓negligible E2E overhead不保证其他shape/显存余量/集群；不能写FP64无额外内存。
- **GateFloor §5.2/Table3/E的适用边界：** `SiLU(z)+δ`只保证zero origin处为δ>0，**不保证所有z gate为正**（SiLU负区最低约−.278）。t>0需history readout非零，t=0实验靠default conv bias产生非零SSM branch，不能删bias前提。用于from-scratch改变architecture，非对releasedcheckpoint无损patch；input-decay0防未见row缩小与gatefloor防小初始化/扩词表是两层措施。14 runs、165M Mamba2/203M与370M 3:1hybrid、FineWebEdu1.05–1.57Btokens、length1024/untiedV50304、1–2seed；370M为8H100。δ=.1在r=1e-30 probe减28orders、PPL22.45→22.28是single-seed点，主张comparable而非显著更优；主文165Mδsweep亦保paired-seed/两seedbaseline差.15。没有证明大模型长期quality、所有gate/query类型或任意输入distribution同样收益。
- 可安全交接的长期命题：梯度可finite、loss可正常而globalnorm overflow仍删整batch fresh update；nearzero row→readout-at-origin→多层norm→clip/optimizer链要一起诊断。单纯skip-on-inf/全局FP64各有不同遗留问题，分组clip与fromscratchgatefloor解决不同层；surveyprevalence、tokenhit、batchhit、overflow、freshupdate、PPL不能混成一个“故障率”。

## 04215 — Tokenizer Myths and Where To Find Them

- 原文：[精确 v1](https://arxiv.org/html/2611.04215v1)；原件：[source-2611.04215v1.html](https://arxiv.org/html/2611.04215v1)；已有 [abs](./abs-2611.04215.raw)，v1 history `2026-11-03 02:55:53 UTC`。本次读 §1–6，必要定点 Appendix B（sweep配置）、D（正式theorem）、F/G（训练预算/边界/统计）、H（uniform近似前提）；不因35页篇幅全读相关工作/代码/所有图。`REVIEW_SLICE` S2已准入，`3+2+3=8`纠错深入不变；root own必要/owner独核。本文的其他tokenizer论文/回复只用作本文分析的明示对象，没有另行宣称已独立核原研究实现。
- **确切修正 §2 Eq.(1–5)：** 同一corpus的byte denominator B固定，不意味着tokenizer-model pair的总logloss固定。`BPB=(Nτ/B)*bits_per_token`；uniform `p(t)=1/Vτ`下为`(Nτ/B)*log2 Vτ`，两个随词表改变的量通常不抵消。因此byte单位可比不等于“去除tokenizer偏好/所有untrained模型应同分”。偏好可来自tokenizer自身从训练数据学到的segmentation，不是模型权重已学会任务。这不证明BPB算错或无用；它仍回答 **整个pair对指定text的code length**，不是孤立model能力或任意downstream能力。
- **sweep配置与边界 B/Fig.1–2：** FineWebEdu-dedup指定revision，tokenizertrain10GB与heldout末8shards1.04GB分开、顺序取nonempty docs，每doc添newline、UTF8原bytes、不做Unicode normalization；GPT2regex/byteBPE/no specialtokens，一份merge list前缀到2^20、逐size exactcounts并directencode核对。English uniform min≈24114是该corpus/pipeline，不是最佳训练vocab推荐；其他corpus min504–117360、Chinese扫至约1M仍不定位minimum，不能泛化24K最优。
- SuperBPE sweep firststage与BPE共享prefix，transition2^18后允许跨pretoken乃至document boundary，最高2^26/67point grid；作者版本相对released implementation有三处变更（GPT2regex、secondstage完全去pretoken、firststage不跨boundary），故约34M min是 **metric stresstest**，非原SuperBPE部署/生产最佳词表结论。BPE beyond1.05M dottedcurve固定tokens/byte是外推，不能当观测comparison。corpus断句/边界/normalization改变N/B即改变原结果，不能只列算法名。
- **uniform negativecontrol不是训练大模型定律 §3/H：** 81 nestedBPE、V2^8–2^20，对同benchmark同scoredstrings比较BPB与accuracy。letter scoring uniform tie以first-option取胜，accuracy固定为correctfirst比例（MMLU .2295），不是随机采样每次chance严格相同；answertext下uniform偏向短token options，BPB min8K–39K而accuracy无共同峰。H对random-init≈uniform的论证依赖untied iid readout/最终norm/logitvariance及μP类缩放，不覆盖所有初始化/tiedhead。于是这证明反例足以否定无条件“较低BPB必较高accuracy”，不证明所有训练后模型都弱相关。
- **code/任务分解 §3 Eq.(6)/Proposition1：** correctresponse code可分format(option集合总质量)、decision(集合内correctoption相对质量)、rendering(达到同outcome的exactstring)；accuracy仅读选项argmax，proper logscore必须区分exactresponses的不同分配。若多个responses对应同taskoutcome，则同一score不可能既对exactresponse distribution strictlyproper又只依赖coarsenedoutcome；但outcome分布本身可以用proper score，accuracy的argmax不是proper。不能因此称“compression与智能必分离”；§6靠近true-distribution才对应智能等说法明确是**conjecture**，没有当本次已证规律采用。
- **trained对照预算 F/G：** TokEval std1B选定102runs/85tokenizers（1个loader不公开不可score，实际101models；no-outlier图为83tokenizers），同24layers/width1536、ctx2048tokens、batch2^20tokens、same documents/order/optimizer，但vocab64K–200K改总params0.98–1.60B、tokens9.0–10.5B、trainingsteps、contextbytes和compute/byte；**不是固定参数/FLOPs/tokens三重可比**。重复runs先按tokenizer平均。另TokSuite16runs/14tokenizers约1B nonembedding、各100Btokens，TokEval33runs/24tokenizers固定docs；后者与前者也不能混成samebudget。本文没有新训全套固定FLOP对照，因此observed跨pair correlation不单独识别tokenizer对quality的独立因果效应。
- **实证范围与统计 F/Fig.5/G：** BLiMP/GSM8K/MBPP/HumanEval在相同benchmarktext code vs releasedscore，GSM8K按task例子清calculatorannotation/格式，promptfewshot只条件不收费，BOS如training；不是把训练mixture BPB随意对另一任务分。Pearson≈+.02/−.30/−.22/−.28是该≈1B集内4tasks，不外推所有规模/语言/任务。95%bootstrap以tokenizer为unit、10000resamples，tokenizer可能共享算法/data故独立假设有局限；固定均值未传播trainingrun/itemuncertainty。runnoise明显、outlier去除变化≤.093并不等于其他混杂全消。F保heldoutmixture对GSM8K Spearman−.65的反例，说明某分布仍可有useful predictive correlation，不能写BPB永不预测downstream。
- **必须保留prompt-answer边界/“概率”限定 G：** 主format/decision实验沿TokSuite rule先encode全文xy，再从`|enc(x)|`起charge optiontokens；harness rule给`enc(x)`接选中的continuationtokens。当`enc(x)`非`enc(xy)`prefix时会生成tokenizer本不会产生的序列；两rule在TokenMonster/BLOOM两TokSuite tokenizers不同，其余结果一致；**两rule收费token都可能漏answerbytes或含promptbytes**。无endsymbol且只score一个canonicaltokenization，harness scores不等exact string normalizedprobabilities；format/decision在这些分数上的等式是algebraic decomposition，不应冒称已精确测得所有合法输出/semanticparaphrase的概率质量。16conditions decision-slope多数<.5是least-squares coefficient，**不是逐样本/总variance“有x%由format导致”的比例**；HellaSwag answertext区间跨.5、去passage仍大部分slope，作者解释pretrainingtext/人工vs生成option差异，非普遍reasoning测度结论。
- **0.989→0.057对应什么 §4/Fig.7–8：** digitized Tao2024 Fig11的56points，model nonvocabsize33M–1.13B跨组一起相关.989；按size去均值后.057、within-size−.61到+.48；每point一pixel精度、随机扰动保持centered.046–.067。不是所有tokenizer研究相关系数统一修正；五runs vocabmatch歧义有标出。`Lu=(B/Nτ)[BPB_model−BPB_unigram]`仍有token denominator/reference差异，只回答超自己unigramreference的改善。Lu min在10240–48128，BPC所测best总在最大96256，**largest tested≠located optimum**；不能借headline宣称任一metric选vocab就是错。未采用其对其他paper fittingcode“units error”的外围论断，故不为该外围说法再展开原repo。
- **trilemma真正假设 D/Theorem2：** fixed有限集合X=所有n-byte文本、losslesscanonicaltokenizers、designated untrainedreferences给出不同 **normalized** Q0；模型class需能在另一tokenizer上表示referencecopy（正文用unrestrictedAR，不保证fixed finitearchitecture能表达）。P1=fixedtokenizer真distribution唯一最佳expectedscore；P2=same canonical-path masses逐text同分；P3=所有dataP下references同expectedscore。用P=reference1、representationcopy(reference2)即P1严格不等+P2相等，与P3冲突。raw uniform canonicalpath masses可subnormalized，formalreference条件化到canonical nbyte texts并加tokenizer相关normalizationconstant，**不等同rawuniformsweep且可能改rank**。定理不自动覆盖variablelength average、对同string所有tokenizations求和的probability，也不是“不存在任何有用tokenizer-neutral单位”的定理。固定byte-block k且每doclength可整除k时uniform全为8BPB是明确反例边界：若references本来相同，trilemma前提不成立。
- D还区分corpusratio与pertextaverage：`E[-log q]/E[length]`分母对model不变可保持P1；逐text先除不同length再平均会偏向`P(x)/length(x)`，一般不strictproper。故实际汇总/边界/bytecount/reference-normalization合同都需要公开，不能只填BPB标签。可安全交接的长期命题是 **单位可比、预测等价、reference-neutrality、taskquality是不同目标**；保留BPB正确的compression用途、明确比较预算与scoringboundary，不能升级成“压缩无关智能”的普遍LM规律。

## 05377 — DreamX: Video Diffusion Model is a Universal Latent Action Learner

- 原文：[精确 v1](https://arxiv.org/html/2611.05377v1)；原件：[source-2611.05377v1.html](https://arxiv.org/html/2611.05377v1)；已有 [abs](./abs-2611.05377.raw)，v1 history `2026-11-03 18:59:56 UTC`。实际读 §1、§3–5、必要 A训练/压缩/政策设置、B评价协议、C.3扰动反侧；不跑代码/扫全定性视频。root R4准入，暂拟 `2+2+2=6`不变，root own本项必要/owner。
- **具体机制 §3.1–3.3/Fig.2：** CosmosPredict2.5-2B的video VAE+spatiotemporal backbone产生features，learnable queries每latentframe4tokens；encoder有instruction，经query→video直接frame-causal读取V0:g，query→query unrestricted。decoder无text，以initialframe V0供appearance、queries供motion；video/actionstreams读queries而互不attention，queries不再读decoderstreams。pairedrobotaction存在时另给initialproprioception监督actionflow，humanvideo无actionlabel则λ=0。initialframe+generativeprior+瓶颈 **鼓励** motion/appearance分工，不是可辨识性/invariance保证；unrestricted queryquery也不应被写成整个Qg严格无future依赖的onlineencoder。
- encoder/decoder separate rank16LoRA、pretrainedweights frozen，2.19kh六robot/human datasets(469h human)、480×640、5–29frames=2–8VAEframes、78ksteps；no pairedhumanrobottraining不是“无需robotdata/任意未训练embodiment可直接控制”。动作decoder已在异构robotdemonstrations学到目标控制接口；推断由sourcevideo编码Qsrc再接targetinitialframe/video或targetstate/actionbranch完成。300×指每latentframe1200→4token数量，token仍2048维；FAE再压每token2048→32dim、50ktrainsteps，不能把tokenratio当information无损/physics控制充分/E2E300×收益。
- **representation对照 B.4/Table1：** frozenfeatures+共同attentiveprobe/project768，actionregression normalizedMSE和classificationaccuracy；video模型从metadata恢复interveningframes/nativewindow，pair模型只编码framepairs，baselinebackbones/data/pretrain总预算不等同。作者DreamX avgMSE .17 vs DiLA .38、classification69.67 vs62.25，支持这组representation/probe结果，不证明独立于更强pretrain/更多frames的纯机制提升。FAE32压缩后MSE .22/cls67.15比未压缩退步，必须保质量代价。
- **分离支持与反证 §4.5–4.6/C.3：** 同subsets的RGBonly vs RGB+action，reg .24→.23、cls65.3→64.8，actionlabel非必要但不是一致受益；没有“新decoder任意appearance都去除”的证明。扰动8 selectedhighmotionclips×2decoderseeds，fixedinitialframe/noise/schedule/perturbdraw，只改conditioning强度；motion变化而staticRGBchange较小但不为0。zeroqueries仍meanmotionratio .456而非完全静止，表明generativeprior/initialstate也贡献motion；tSNE为2362clips/10robottypes/6directions的60centroids聚合，不能替代instance-level跨embodimentaction等价证明；attention可视化只支持读取区域，不证明因果控制正确。
- **video transfer B.5：** H&R1008clips/21tasks×48，每模型nativehorizon、统一取first20frames去conditioningframe后19frames，用pairedrobotreference评FVD/I3D、LPIPS/VGG、PSNR/SSIM；paired只评不训。FVD57.44等衡量生成视频与参考，不是robottrajectoryerror/taskSR/接触安全。Any-to-any/DAVIS是qualitativeexamples，不当穷尽域外泛化。
- **actiontransfer B.1–B.2：** bimanualYAM、每臂6jointpos+gripper共14Dabsolutecommands，sourcehumanlatent+targetinitialproprioception，**openloop无visualfeedback**，writing/pushing/bimanual motion例子；没有sameinitialconditions的大规模闭环成功率/不确定性估计。可支持demonstratedstroke/direction/temporalorder转移，不授通用embodiment-invariantpolicy或任意机器人无需校准控制。
- **policy不是原actiontransfer直接闭环替代 §3.4/A.4/B.3/Table3：** bottleneck+DreamXencoder冻结后，observation/instruction-conditioned latentgenerator另预训100ksteps(rank128LoRA、约1/3原数据、2H200/globalbatch60)，task-specificjointActionDiT30ksteps；MimicVideo不同pretrainedbackbone后同30ktasksteps，不是全部训练/compute匹配单变量消融。45tasktrajectories、threeconfigurations×10trials drawerclosing，fixedtopview/同instruction，SR96.7%为reaching/pushing子目标均值再config均权，**不是96.7%整任务成功**；pushing为80/100/100%。latency1.474s/call vs28.226s/call=19.1×，是该policy-call比较，inferencehardware/precision/denoisingsteps等未在已读评价处披露则NotDisclosed，不借trainingH200补造。绝非300×ratio推出的控制频率/实时安全。
- 可安全交接的长期命题：以targetappearance与generativeprior承担外观，稀疏learnedqueries承担motion，是可迁移latentaction interface的具体构造；跨embodiment可迁移证据限probe、pairedreferencevideo、openloopmotion与小样本drawerpolicy这几层，各自不替代。原文ethics明确域外可能失败且部署前需safetyvalidation；本次不采用标题“Universal”作为已证无条件性质。

## 05249 — Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs

- 原文：[精确 v1](https://arxiv.org/html/2611.05249v1)；原件：[source-2611.05249v1.html](https://arxiv.org/html/2611.05249v1)；已有 [abs](./abs-2611.05249.raw)，v1 history `2026-11-03 17:35:27 UTC`。实际读 §1/§3–5，必要A.1–A.2的mask/预算/precision、B统计、C评价/latchedrubric、E safety反证，不扩全数值appendix/代码。root R4准入，`3+1+2=6`反证深入不变，root own必要/owner。
- **新增不是耦合必胜 §3/Eq.1–3/Fig.2：** 将actiontokenCE on/off与continuous expert→VLM flowgradient coupled/stopgradient独立交叉成四格；视觉语言co-training/reasoning/structuraltokens在每格保留，expert forward同样读VLM各layerK/V、VLM不读continuousactioninputs。stopgradient只改backward，actionCE给VLM另一条futureaction直接学习信号，因此不能把既有insulationrecipe收益全归gradientblocking。驱动VLA为Qwen3VL2BInstruct+samewidthnoncausalflowexpert，由acceleration/curvature经unicycle生成trajectory，非所有MoT/任意actionhead已验证。
- actionCEoff只mask128futurevalue targets、仍teacherforcevalues；保pasttrajectory/delimiters，CE分母固定premaskpositions避免提升其余CE权重，flow/CE unitweight。expertKV截止future_start不含futurevalues/endstate，避免futuretarget泄漏；eval生成rationale后停future_start，由expert出continuouscontrols，不实际decode这些auxactiontokens。此控制使“futureactionlearning来自哪里”能比较，不能误写actiontokenon比较含额外test-time oracletrajectory。
- **训练历史/预算 §3/A.2/Table6：** concurrent300kjoint；expertfirst100kexpert-only+200kjoint；VLMfirst100kVLM-only+200kjoint，每history每四格相同start/initialization/optimizerschedule，routingpair在同tokensetting匹配batchsample。jointtrajectorybatch48.5%，expertupdate仅trajectory；所以endpointVLM/expertupdates分别300k/145.5k、200k/197k、300k/97k，**总300ksteps≠componentbudget相同**。VLMfirsttokenoffwarmup更只visionlanguage，tokenon含trajectory，跨tokensetting的history解释不能当完全同data。driving每run64H100/约15kGPUhours、BF16model/FP32master、globalbatch128；每condition只1trainingseed，CI不含trainingseedvariation。
- **openloop vs closedloop具体反证 §4.1–4.2/Table3：** PublicGolden1434/OOD273，用4cameras×4frames、16historywaypoints、64futurehorizon，sample6trajectories；主要ADE是firstsample，不是GT选best6的minADE。concurrent无actionCEcoupling降ADE约26/24%，有CE则insulated在Golden略好/OOD差小；这是partiallysubstitutable信号的实证，不是所有对照都coupling最好。AlpaSim827matchedscenes×5stochasticrollouts/scene，concurrentprogress有CE .600→.703，无CE .425→.601；17%/41%是relative，后者+17.6pp，非全episode成功率/碰撞率。staged有CE VLMfirst .648→.646几乎不变，不能泛称coupling总改善history。
- **必须保留safety E/Table11–13：** simulator安全事件终止/截断并在距GT4m处censor，progress/各safety指标不等价。concurrent有CE anycollision .225→.164但atfault .087→.090；expertfirst有CE atfault .061→.097且wronglane .190→.288，VLMfirst有CE atfault .076→.117、offroad .126→.166、offroadoratfault .203→.282，尽管routeprogress相近/较高。这些为selectedsimcheckpointobservedrates，不做significance/部署safe保证；不能用routeprogressheadline抹掉取舍。
- **所谓保护语义到底测了什么 §4/Table2/§5：** frozenLingoJudge对reference drivingrationales的score>.5 firstsamplepass；Golden有CE64.7/64.9几乎同，无CEcoupled63.5 vs56.6更高而OOD方向反转；staged无CEinsulatedrationalepass更高但ADE更差。pairedclipclusterbootstrap10000次的95%interval只捕evaluationclips对fixedcheckpoint敏感性。**没有广泛VQA/语言/推理能力保留或catastrophicforgetting完整测试**，不能据这些rationale指标认定insulation毫无保护价值、coupling不伤语义。原文称额外保护unclear，机制归因仍futurework。
- **manipulation transfer §4.3/A.3/C/Table4：** 仅simulation，pi0.5reimplementation PaliGemma3B+flowexpert400ksteps(VQA/robot50/50，robot90%DROID/10%PolaRiS)；MolmoAct2从Molmo2ER同checkpoint/freshexperts300k并保90%robot/10%multimodal，随后各1kadapt。matchedinitialstates下3PolaRiStasks×50rollouts、450stephorizon、8stepopenloopchunks；progress是rubriccriteria曾达成即latch不下降，PanClean只spongeonpan而非scrubbing。coupling下pi0.5progress FASTon19.5→30.7/off10.3→32.9，Molmo22→24.3/off14.5→36.5；这些 **不是taskcompletionSR**，也无真实机器人。publishedpi0.5的40%和releasedMolmo32.9%只是不同pretrain/history/protocolcontext，不拿来宣称同预算SOTA/完全复现原model。
- 可安全交接的长期命题：应联合选择action-token supervision、expertgradientrouting和traininghistory，再分别验openloopprediction、closedloopprogress、safety与semanticretention；把“stopgradient保护backbone”视作条件性设计，而不是证明“总该couple”。本次只采用四格控制与保留反侧，不把未测representationmechanism/泛能力保护定论化。

## 05155 — Asynchronous Robot Policies (ARP)

- 原文：[精确 v1](https://arxiv.org/html/2611.05155v1)；原件：[source-2611.05155v1.html](https://arxiv.org/html/2611.05155v1)；已有 [abs](./abs-2611.05155.raw)，v1 history `2026-11-03 16:30:27 UTC`。实际读 §1/§3–5、A时延/训练/ablation、B/C具名动态协议、D真实任务/score/分布反侧；附录共约3k词，均为上述必要协议，不扩代码/复现。root R4准入，`2+2+2=6`不变；root own必要/owner。当前abs仅v1，必要正文未见具名更早本论文公开body/撤回纠错；引用既有异步工作不另作first研究。
- **实际机制不是分频本身 §3/Fig.2：** slowVLM读observations/instruction，多层KV经LN+linearadapter、spatialpos与semanticageembedding导出固定S×Dmemory；fastvision-actionexpert另读freshRGB/proprioception/register/actiontokens，每layercrossattention读最近memory而非等待新VLM。AdaRMS同时接flowstep、`d_t=t−τ(t)`的semanticstaleness和fastinferencedelay`ℓ_t`；memoryage须随currentcontrolstep更新，不把旧cache误标fresh。固定接口隔离的是给定inputlayout下backbonewidth/layer数，不证明任意输入length/传输费用都constant。
- **错时训练/接口合同 §3.4/A.1/D：** 同demotrajectory里currentframe配pastsemanticframe，`p0 δ0+(1−p0)Uniform{1…dmax}`；把realizedage和sampledexecutionduration送adapter/AdaRMS。DROID训练一份slowVLMforward+多个subsequentfasttargets并行，保一项同步target、只选qualityfilter有效frame，显式拟合部署lag，不是只缓存旧特征。prefixconditioning以部分概率保已执行actionprefix为noise-free并maskloss，使replanning接已有动作。DROID部署d=8prefix，并分别比较不用prefix。p0、empiricallatencysampling细节、prefixprob/完整jitterdistribution若正文未给则NotDisclosed，不补造生产实时合同。
- **错时训练的决定性ablation §4.5/Table4：** 同1Barchitecture、每cell500episodes，sync-onlytrain在0.5Hzsemanticrefresh SR2.0%，短lag1–8为5.0%，default1–40为81.8%，1–80为86.5%；default同步85.2%/0.5Hz81.8%。这支持“freshvision+cache alone不够，lagdistribution需训练覆盖”，不保证任意lag/突然任务语义变化安全。stale1–80同步81.0%低于default85.2%，更多lag训练也有条件取舍；低频下representation变anticipatory是作者hypothesis，不是已识别内因。A.2明确更低频极限尚未确定，0.5Hz边界不扩大到永不更新。
- **runtime/输出Hz不能换实时安全 §A.1/§5：** 作者A6000 inference，VA-Emean55ms；AEtrunk给5/10Euler为51/102ms；VLMprefill+adapter报1B–8B范围64/64/90.5/125ms，四数字与backbone映射表述不够清楚不自行补配。只mean无p95/jitter/deadlinemiss；DynamicBump的OSC20Hz是simcontroller配置，不能因55msmean就声称端到端freshobservation20Hz有deadline保证。原文“effective latency strictly expert time”限逻辑fastpath移除VLMforward；系统推论：sensorcapture、IPC/cachepublish/queue、GPU争用、solver与robotactuation仍会加时，本文未量化全链tail。§5把IPC/full-duplexmemorystream优化留待做，不将独立进程视为同步/资源费用已消除。
- **LIBERO可比范围 §4.1–4.2/Table1：** singlepolicy40tasks/2000demonstrations，500episodes/suite；固定frozenInternVL4B ViT控制perception，VLM1–14B以LoRA适配，semantic单agentview/fastagent+wrist。作者replicatedpi0-1B80.2/8B82.7% vsARP1B84.8/8B89.3，publishedpi0(largepretrain)94.2更高不能删；14B89.1低于8B89.3，不声称scale严格单调/SOTA。训练seedreplicates/CI、完整LIBERO optimizer/tokenbudget/precision等在已读必要处NotDisclosed，不把evalepisode数当independenttrainedmodels或显著性证据。
- **动态证据必须绑定simulation B/C/Table2–3：** LIBERO-Perturb只10Spatial/Objecttasks，target距离EE<10cm触发/step120fallback、若已lift则bypass，按固定候选避collision后平移5cm并resetvelocity=0，是位置突变不是持续碰撞；表中51.5 vs9.5%，常规LIBERO列89.4 vs83.2是Spatialslice，不冒全suite89.3。DynamicBump为RobosuiteFranka/OSCPOSE20Hz、7Ddelta，episode300steps/drop/success终止；rollingtarget未grasp时step30–100一次headingvelocityimpulse±100°，p=1/0.5。seed固定环境比较、2500successfulscripteddemos/task与evaldisjoint。44.7 vs12.7%与46.7 vs20.0%是这些scenario，3–5×headline非所有dynamic tasks/真实碰撞恢复/安全率；没有证明simulation真实wallclock与productiondeadline等价。
- **DROID/realworld protocol与重要反侧 D/Fig.3：** PaliGemma3Bsemantic+DINOv3fast、DROID15Hz，30ksteps/TPUv5p256/globalbatch2048；Franka真实三tabletoptasks各10trials/90slimit，A6000。score为finalstateobjectprogress(5vegetables+.2/3markers+.33/4cupstack+.33)，score1才fullsuccess；时间受吞吐/stepbudget影响，不能把progress提升统称18ppfulltaskSR。RoboLab120tasks×8layout=960episodes/model，fulltableARP20.0% vsLAP18.4但pi0.5proprietarypretrain37.9%，moderate/complexARP亦非全面赢；simpletime14.7s vsLAP20/pi0.516.7。DROIDcovered18tasks由instructionnoun+goallexicalmatch≥100episodes且剔无analogueconstraint得来，是lexicalproxy非经逐demo确认taskidentity，不能把subset当全面outdistribution公平对照。
- **prefix额外机制 §4.5/Table5：** 同ARP3Bcheckpoint在RoboLab no-prefix vsd8prefix，SR31.9→37.5%、time19.5→17.1s，ISJ456→296/SPARC−5.11→−3.90；这是不同deployment策略的固定checkpoint对比，不等于新的physical3task结果/全部latencytraining因果拆解。zero/shortlag、directvision无lagtrain会崩是已有关键反侧；未额外做stateageembedding、delayconditioning、prefix机制各自完全正交匹配消融，不宣称全部单组件因果贡献已分清。
- 可安全交接的长期命题：跨慢语义/快视觉动作的memory接口要显式携带age，并在训练中覆盖pastmemory/currentobservation与executiondelay，prefix负责另一条actioncontinuity合同；“可产高频actions”与“及时感知新任务语义/端到端deadline/safety”是不同问题。0.5Hz/mean55ms/selectedSR只作具名经验条件，不采用first-truly-asynchronous、普遍breaklatency-capability或实测省电/降温保证；本文没有power/thermal测量。

## S6 — 六项采用层复核职责交接（待作者拟稿）

root为避免重复必要阅读，指定已读primary且非Report/Books作者的 `nov05_source_slice`，承担04042、04449、04215、05377、05249、05155六项的唯一采用命题/actual-owner gap/PRE与SAVE后实际POST；原始必要证据复用，不为角色变更重做Methods。05104/04897/04794已由另一独立复核者完成actualPOST，本角色不重开。前文“root own必要/owner”是当时交付安排，本段取代其后续采用层分工，不改原始证据。

已重新完整读取AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE与本日checkpoint，已通知作者送六项具体owner/现有论证gap和完整拟稿；尚未收到拟稿时不自定新owner、不预授PRE或未保存的Book通过。后续只在本文件记录具名复核，不改Report/Books/State；每项拟稿核目标及相邻内容，SAVE后亲读实际新段、双肩与本人来源末注，真实共享冲突交root协调。

## S7 — 04042 采用命题 / actual-owner / PRE

复核者 `nov05_source_slice`，非Report/Books作者。复用本页已完成的精确primary必要层，实际消费作者 `EVIDENCE.md`“04042 BADC — helper唯一采用层/actualowner/PRE请求”的两段完整拟稿、双肩与本人末注。实际核 Ch48 当前 Exact Acceptance 公式/工程段→keyed clocks完整段、后续processed target与grammar/relation mask论证；查现有processor/logprob/rollback/guidance语义及本SF，读Ch47定位/交接与Ch49执行语义开篇。既有正文有KVrollback与特定grammar state，但未在通用exact sampler合同解释processor-position input与其sequential-equivalent state、stop/returnmap/records分责；Ch48 `INFER-SPECULATIVE-DECODING`是正确唯一owner，新增不是把同主题已有内容重新记I。

**PRE结论：按下述三处明确收窄通过，可直接SAVE后交actualPOST，无须先重复Methods或再设第二技术批准。** 插入位置只在现有“这组规则保证……概率更大就接受”完整段后、完整keyed clocks段前两段，保旧acceptance/residual公式及双肩不动；正文精确v1链接、单一`SF-2026-ARXIV-2611-04042`与作者本人Review note仅本项。

1. 首段把“该位置已成立的logical prefix”具体化为“该位置的logical prefix，即block开始前已提交的前缀，加上本轮该位置之前已接受的draft”，以免被读成只允许block起点prefix，反而漏此前已验证位置。
2. 将“在草稿拒绝、分支与重试时同步恢复”收窄为“在草稿拒绝、分支与重试后恢复或重建与该逻辑前缀等价的串行状态”；义务是observable-equivalent state，不把某一种mutable-rollback实现当唯一机制。
3. 末段fallback改为“预算不足或未确认状态可恢复时，保留原processor合同的target-only或完整串行重放；只有原请求本就允许时才切换到无状态processor”，避免把删掉history-dependent约束当保持原targetlaw的安全回退。

其余tiny/frozen-event、directed无优random、currentrun/analyzer INC、privateartifact/未复现、records与returnedlaw分开、重建/验证/采样/rollback全费均与已读primary匹配；不要求把全部论文实验/定理铺进Books。本项未SAVE前不授actualPOST、实际I或DAY，待作者保存后亲读实际两段/双肩/本人末注。

## S8 — 04042 actualPOST 通过

复核者 `nov05_source_slice`（非Report/Books作者）实际读回作者SAVE后的 Ch48:125–153，包含完整acceptance/residual公式、140行工程前肩、142/144行两新增完整段、146/148行keyed clocks后肩，以及Review notes本人 `SF-2026-ARXIV-2611-04042`（本次1228行）。S7三处收窄均已落实：logicalprefix包含此前accepted drafts、state可恢复或重建等价串行状态、无状态fallback只在原请求允许时选择。原经典公式与双肩均保留，后接processed-target/keyed分支自然，单一正文SF及精确v1链接正确；note保持tiny/frozen-event/currentrun/analyzer/privateartifact边界，未冒称代码或复现。限定 `git diff --check -- books/part-05-inference-system/48-speculative-decoding.md` 无输出。

**结论：实际POST通过，04042可记Ch48本项真实整合；本段窄位释放。** 只验此项实际采用/保存，不重Methods、不授DAY/Report全稿完成，也不要求作者为接收本行政结果重新改已验正文。

## S9 — 04449 采用层 / actual-owner / PRE

复核者 `nov05_source_slice`，复用已读primary，实际消费EVIDENCE“Helper余五项”04449完整两段稿/本人注要求；读Ch28:1375–1445整个clipping边界与双肩、查当前nearzero/inputrow相关论证及本SF、Ch27/29开篇交接。Ch28已有global/group几何、unscale与长期阈值偏差，却未解释nearzero→originreadout→连续PreRMS→finiteentry平方overflow→freshbatchzeroing；`TRAIN-PRETRAINING`唯一owner及所选gap成立，不把embedding通用表示owner拉来重复推导。

**PRE通过，保存前一处精确修辞收窄：** 首段“后续多个Pre-RMSNorm在epsilon附近反复放大反向量”改成“后续多个Pre-RMSNorm在残差RMS远低于sqrt(epsilon)的floor区间反复放大反向量”，保持输入L2norm与RMS/epsilon单位不混。其余分组FP64/rescaled、只全局FP64仍压backbone、位置/BOS/convbias、released与fromscratch分开、主训练与短测不互换均在正确证据边界。两段只置“Clipping适合……根因诊断”完整段后、阈值理论段前；保旧双肩/SF，新增精确v1/单一SF04449与本人注。可依此直接SAVE交本角色actualPOST，不重Methods或另等技术批准；未SAVE不授实际I。

## S10 — 04215 采用层 / actual-owner / PRE

复核者 `nov05_source_slice`实际读Ch11:235–267，包括完整canonicaldenominator两段、objective联合与蒸馏概率投影交接；查现有BPB/reference/boundary论证及本SF，并读Ch10/12开篇。已有稳定bytes/预算/跨词表event投影，未解释 **unit比较与untrainedreference-neutrality不同**，也未具体说明拼接边界计费问题；`MODEL-TOKENIZER`为正确owner。本项原8分不变，不因为已有一般成本匹配就降为重复。

**PRE按一处替换通过：** 首段“但换tokenizer也改变归一化的事件空间与reference measure”替换为“例如uniform未训练模型的BPB=(tokens/bytes)×log2(vocab size)，切分与词表大小同时改变，tokenizer—model pair的参考起点并不相同”。这样给出实际新机制，避免把所有lossless方案在同一exacttext上可比较的概率空间误写成必然不同，也无需在短书段展开正式trilemma。其余同docs不等同params/tokens/steps/contextbytes、rawboundary收费、single-tokenization/noEOS代数分解及compression用途保留可采用；不采泛能力无关论。仅指定byte第二段后/objective段前两段、精确v1/单SF04215与本人注可SAVE→actualPOST；保原正文双肩，不重Methods、不预I。

## S11 — 05377 采用层 / actual-owner / PRE

复核者 `nov05_source_slice`实际读Ch26 latentaction节的通用重构反证、LAPO条件身份、XR-1共享码本完整段及后续几何latent两段，并读Ch25/27交接。现有正文有appearance捷径与latent非因果原则，却未承载由targetinitialframe+pretrainedgenerativeprior承担appearance、窄query主要供motion的具体替代分支。故`MULTIMODAL-EMBODIED-VLA`作为actionrepresentation/targetadapterowner正确，不把生成画面视作Ch25因果worldmodel采用。

**EVIDENCE完整单段原稿PRE通过，无须改写。** 其“鼓励分责”而非invariance、zeroquery仍motion、openloop非视觉闭环、tokenratio非净速、native示教与真实动作回归边界均与Source相符。只置XR-1完整段后/几何latent前，保原两肩/marker；新增精确v1/单SF05377与本人注。可直接SAVE交actualPOST，不因未采用数字再补读全bench或再等批准；未SAVE不预I。

## S12 — 05249 采用层 / actual-owner / PRE

复核者 `nov05_source_slice`实际读Ch26:790–811的mediator/gradientauthority、1721–1740的初始化两阶段→teacheranchor完整上下文，核当前本SF未有正文。既有机制分配gradientauthority，却没有action-token CE×expertbackprop四格控制及open/closed/safety排序分离；`MULTIMODAL-EMBODIED-VLA`唯一owner/gap成立，不另造训练优化公共owner。

**PRE按一处反侧具体化通过：** 将“有限VLA控制显示，open-loop拟合、closed-loop进展与驾驶故障并不总给同一排序，加入CE后阻断动作梯度也不保证更安全”改为“有限VLA控制显示，open-loop拟合、closed-loop进展与驾驶故障并不总给同一排序；coupling即使提高进展，也可在带action-token CE的staged配置增加责任碰撞”。原稿后接rationalejudge不证明通用VLM保留及fallback继续保留。避免用一条无方向泛提醒遮掉本文最重要的coupling安全反退；不宣称该observed反侧具有统计/普遍保证。只置2606.12366完整段/SF后、teacheranchor前一段，保双肩与已有gradient分责；新增精确v1/单SF05249与本人注。可直接SAVE→actualPOST，不重Methods，不预I。

## S13 — 05155 采用层 / actual-owner / PRE

复核者 `nov05_source_slice`实际读Ch26:475–535，包括guardprefix、双时钟、DAM-VLA两完整段/SF及小反馈头完整后肩；读Ch25/27与控制章节开篇。现有正文已知缓存不是新观察，但未把semanticmemory age/delay作为condition并在训练分布内显式配currentobservation/pastmemory；该gap不同于actionprefix continuity，`MULTIMODAL-EMBODIED-VLA`唯一owner正确。

**PRE按一处对照身份收窄通过：** 次段“部分full-task对照还弱于原policy”改为“更广RoboLab总体成功率仍低于使用不同预训练的pi0.5对照”。保留失败反侧而不暗示这是同预训练/同预算、原checkpoint的单变量输赢；其余simulation/finitephysicalprogress、mean与controllerHz不等E2EP95/harddeadline、age/通信费用及超支持回退均已正确。仅DAM-VLA两段/SF后、小反馈头前两段；精确v1/单SF05155与本人注。可直接SAVE交actualPOST，不重Methods、不增加Gate，未SAVE不授实际I。

五项PRE均只覆盖作者送来的完整窄稿、上述明确文字调整与已读双肩。作者保存前若发现当前双肩变更/真实共享冲突应交root协调，不授全章编辑；SAVE后本角色逐项亲读完整新增/双肩/本人注才授POST。

## S14 — 04449 actualPOST 通过

复核者 `nov05_source_slice`（非writer）亲读作者SAVE后Ch28:1395–1431完整clipping上下文、1417/1419两完整新增段及2180本人Review note。RMS远低于sqrt(epsilon)的floor收窄真实落实，finiteentry平方overflow/freshupdate与momentumcoasting分清；FP64全局与分组、主训与短测、位置/BOS/convbias边界保留。前肩根因诊断与后肩阈值理论完整未覆盖，精确v1/正文单SF与本人注正确；限定三文件diffcheck无输出。**本项actualPOST通过，可记Ch28真实I，窄位释放；不授日级完成。**

## S15 — 04215 actualPOST 通过

同一非writer实际读Ch11:248–267，完整canonicalbyte两前肩→255/257两新增段→objective/蒸馏后肩，并读497本人注。uniformBPB公式与reference起点例子已替换原模糊eventspace说法，保BPB有效compression用途、预算混杂、拼接边界和single-tokenization/noEOS限制；无“压缩无关能力”或普遍failure外推。旧正文/交接保留，单正文SF/精确v1与本人注正确。**本项actualPOST通过，可记Ch11真实I，窄位释放。**

## S16 — 05377 actualPOST 通过

同一非writer实际读Ch26:2649–2670，含LAPO/XR-1完整前文、2659 DreamX完整新增单段、几何latent完整两后肩，以及3055本人注。窄query与targetinitialframe/prior的分工是鼓励而非invariance，zeroquery仍motion、openloop非闭环与tokenratio非净速的反侧近文；旧本体/decoder责任与几何分支自然保留，无新增“Universal”保证。正文单SF/精确v1与本人注正确。**本项actualPOST通过，可记Ch26真实I，窄位释放。**

## S17 — 05249 actualPOST 通过

同一非writer实际读Ch26:1727–1743，完整初始化/两阶段前肩及原SF→1736 actiongradient完整新增段→teacheranchor两完整后肩，并读3057本人注。四格CE/gradient、CE分母与futureKV限制、forward/backward分责真实落地；特别保coupling带CEstaged增加责任碰撞，语言rationalejudge不证通用保留。未改原初始化/teacheranchor分工，单正文SF/精确v1与本人注正确。**本项actualPOST通过，可记Ch26真实I，窄位释放。**

## S18 — 05155 actualPOST 通过及六项复核闭合

同一非writer实际读Ch26:511–534，并为首次合并输出截断单独补读517–530，未以截断输出验收；已完整覆盖DAM-VLA两前肩/SF、521/523 ARP两完整新增段、小反馈头完整后肩与3059本人注。age/delay错时训练与prefixcontinuity分责落实，更广RoboLab对照已明确不同预训练；simulation/有限physicalprogress、mean/Hz非P95/harddeadline、IPC和全费反侧近文，无高频等安全外推。正文单SF/精确v1与本人注正确。**本项actualPOST通过，可记Ch26真实I，窄位释放。**

本批三文件限定`git diff --check`无输出；另机械核六项各恰好一个正文source-family marker、一条本人Review note与精确v1链接。04042的S8与本次S14–S18合计六项唯一采用层实际POST全部通过，不重必要Methods/此前首三POST，不授Report全稿/DAY或实现复现。只记录真实已保存结果，不要求作者为接收行政通过再次改已验正文/注；root仅汇总，不新增第三技术Gate。

## 04958 — Shuffled OPSD: When Semantic Consistency Hurts On-Policy Self-Distillation?

- 原文：[精确 v1](https://arxiv.org/html/2611.04958v1)；原件：[source-2611.04958v1.html](https://arxiv.org/html/2611.04958v1)；已有 [abs](./abs-2611.04958.raw)，仅 v1 history `2026-11-03 14:17:20 UTC`。实际读 §2–6、Appendix A 的训练/评测合同与统计，不扫全部结果附录。当前 notice/必要正文未见具名更早本论文正文或撤回纠错信号，不据此宣称全球首次。准入 `2+1+2=5` 不变；以下均作者实验，未运行代码。
- **实际控制 §3：** 同一问题的共享 target 被按 whitespace 分词后固定置乱，student 用该 target 生成 continuation；冻结的初始同 backbone teacher 看到同一变换 target，另看到保持完整的 teacher-only unrelated worked example，并对 student 的同一 continuation prefix 提供分布。UnrelatedRef 是固定 `(i+111) mod 29434` 的不同记录完整题解；Shuffle1 并非仅打乱 student 输入，改变了 rollout 分布和 teacher 在这些位置的条件分布，不能把结果归因纯“语义一致性”一个变量。词多集保留不等 tokenizer token 数或计算预算相同；continuation 从不置乱。
- **关键反侧 §3/§5：** AllShuffle1 将 target/reference question/reference solution 分字段分别置乱，不是池化混合；其相对 Shuffle1 平均下降 2.41/0.65/1.57 pp（1.7B/4B/8B）。CrossShuffle 跨题池化词、保每题词数但丢原题词集；NoTarget 只留通用指令。这些有竞争力不证明强扰动单调更好。推理仍使用完整原题、不带 teacher reference；没有把原题答案重新贴给损坏 target。目标是蒸馏分布，不是 corrupted-prompt answer correctness。
- **loss/训练合同 §3/A：** Qwen3-1.7B/4B/8B，student non-thinking、冻结 teacher thinking，LoRA r64/alpha128/dropout0，q/k/v/o/gate/up/down proj，backbone 冻结。词表项 `min(q*log(q/p),0.05)` 后求和，负项保留，再按 supervised continuation tokens 平均、responses 等权；这是 capped signed teacher→student KL contributions，不是普通 KL 或 reverse KL。sample/teacher 分布不反传，无 temperature-squared multiplier。全 OpenThoughts math pool29434、同 seed 数据顺序；50 optimizer steps×global batch16，最终 step50 无 benchmark 选 checkpoint，训练 seed42 一次；不是固定800条子集。AdamW LR5e-6、零 warmup/decay，global gradclip0.1；rollout temp1.1/topP.95/topK20、prompt4096/response1024，distill temp1.1。等步数/例数不授等 tokens/FLOPs/墙钟；硬件、精度、GPU 时数与有效计算量未在所读设置披露。
- **评价合同 §4/A：** AIME2024/AIME2025/HMMT-Feb2025 各30题，每题12 responses，原题 thinking on、temp1/topP.95/topK disabled、max38912 new tokens。Avg@12 是12次正确率的平均，不是 pass@12；总体三 benchmark 等权。固定评测 seed schedule、10000次 paired problem-cluster bootstrap，按 benchmark 重采样题且保留题内12 responses；CI 条件于固定 checkpoint/这些输出，不覆盖训练 seed 变异。未匹配保存输出的比较仅报 point difference，不补造显著性。
- **有限结果 §4/Table1/§5：** Shuffle1 相对 UnrelatedRef 的均值增量为 +3.98/+0.56/+1.11 pp；相对 standard OPSD 为 +3.52/+1.11/+1.38 pp，但后一对比同时改变 reference pairing 和 target shuffle，非纯 shuffle 效果。各 benchmark 不总最优，不能称所有模型/任务稳定胜。1.7B UnrelatedRef→Shuffle1 的 Avg@12 38.80→42.78、Vote 48.89→52.22，但 Pass@12 同为61.11；有限样本中可能主要改善成功概率，而非扩展可解题集合。NoTarget1.7B 去掉 reference 或改 non-thinking teacher 变差，完整 worked example/teacher mode 仍重要，不能写“上下文无意义”或“随机标签可替代”。
- **机制诊断不是因果隔离 §5：** frozen4B 在32题保存 trajectories 上重放，排除首生成位置，比较 teacher/student uncapped KL。thinking-minus-nonthinking 的 ΔKL 不是两 teacher 之间 divergence。打乱 reference 增大 KL 却降低实际成绩，直接反对“越不一致/越大 KL 越好”的简单解释；replay 不含重新训练，不能单独证明哪种机制导致收益。安全交接仅限此固定训练/短预算的 shared-target/teacher-only-reference 分工与反控制；actual-owner gap/采用独核另由 root 路由，不预授 Books I。

## 03992 — FlagRot: Selective Rotation for Low-Bit KV Caches

- 原文：[精确 v1](https://arxiv.org/html/2611.03992v1)；原件：[source-2611.03992v1.html](https://arxiv.org/html/2611.03992v1)；已有 [abs](./abs-2611.03992.raw)，仅 v1 history `2026-11-02 21:31:33 UTC`。实际读 §2–5/Limitations；定点 A.2–4（packing/parity/校准漂移）、A.7（serving反侧/统计）、E.2（criterion/keys控制），未扫全附录、未运行 kernel。当前 notice/必要正文未见具名更早同核心正文或撤回纠错信号，非全球first保证。准入 `2+1+2=5` 不变。
- **机制 §2/§3：** Hadamard 保能量但不保证减小量化组峰度；原本平的32维块可被转出峰，query 常集中少量通道，因此重构 MSE 更小也可把误差移入 query 读取方向。增量是将 basis 作为 code 一部分，实际量化 identity/H32，再与整头 HD 重构比较，按 query-weighted error 选，而非把“rotation 保 dot product”作为新发明。对 D128 共4 piece flags +1 head flag；piece选择不是联合16组合全局最优，作者有限控制穷举仅再改善约0.9/1.5% KL。read 时 query 一次变换到各 basis、flags 选择 partial dots，key 无须逐项转回；codes/flags 写入一次不修订。
- **axis 决定决策单位 §3.2：** FlagRot-KIVI key per-channel、32-token group，整组完成才编码，此前保 BF16；同组一个 head/piece 共选 transform，calibration query 的注意力质量加权 `(q·e)^2`，softmax normalizer来自校准窗所以概率 cap1。value per-token、也按 attention mass/output-projection columnnorm 决策。固定模式每层/head/piece离线选一次，写时单量化；per-key模式写时对原/H32/HD三次量化，不能混称无写入代价。FlagRot-auto key per-token32-channel组，用 query second moment M=Cq、value不旋转，需单独处理共享 key offset。
- **centering/metadata 合同 §2/§3/A.2：** auto 用校准 post-RoPE mean，组 mask 仅保降低校准误差者；若模型校准KL上升就不减均值，sink/recent BF16 key也同移。共享平移只在无 logit soft-capping 模型保证 softmax不变，不宣称任意attention合法。KIVI per-channel offsets已吸收均值，不需centering。四个2048校准训练窗统计在评测前冻结。D128 packed80B/token/KVhead=2.5bits/value，flags占正scale signbits；FP16 scale/min布局97B、物理3.03bits而非理想96B/3.0。保护4 sink+128recent BF16、未完成group BF16与workspace未计此page数，不把6.4×理想rate当总系统显存收益。
- **评价合同 §4/§5：** fidelity是 BF16 next-token KL×1000，WikiText2 test全部2048windows，12个3B–27B decoder、四开发/八heldout，linear BF16，只quant post-RoPE K/V，通常g32/S4W128。四训练校准窗无test调统计；heldout最终设置一次。Table1为模拟，RotateKV为作者simulation并对官方PPL校验，不是统一served实现。任务才用vLLM0.30真实kernels、同GPU类型cache/reference：H20/H200、LongBench21tasks4750items/model，RULER128k13subtasks1300items。95%pairedbootstrap单位依window/item/problem/task；只有预先固定两族用Holm，其他CI描述性，不统一说显著。
- **支持与反证 §5/Table1–6：** packed2.5bit12模型几何均值 KIVI18.7→12.4，11/12显著低，Gemma3-27B反增，有限calibration per-layercheck可修正不能隐去默认反退。普通MSE选KIVI反为19.1，高于不选18.4；query-weighted criterion是关键。固定13.8 vs动态12.4保留多半KL收益，per-token模式与固定一致仅39–44%、KIVI组62–69%，支持axis条件而非固定/动态普遍排序。任务RULER Llama8B 62.3→65.2仍低BF16 73.7；LongBench四模型中三正一负，Qwen3.8-27B 53.82→53.25（BF1653.49），Qwen3-8B +.42 CI跨零。不得从低KL升级成无质量损失或所有任务胜。
- **服务成本/反侧 §5.5/A.3/A.7：** H200/Qwen3-8B/固定32k context、no prefixcache、按各TPOT预算选最好batch，auto60ms吞吐2150 vs BF16707 vs FP81494 tok/s，capacity带来的跨batch对照，不是同batch kernel加速。H200/Qwen3.8-27B/8192context/batch64 packedKIVI TPOT38.7ms vs BF1629.1（约+33%），prefill11172 vs11792 KIVI-only（约-5%）；固定模式免选择写代价但不免reader成本。H20单层KIVI reader比auto慢2.7–2.9×。closed-loop retail64agents/H200/Qwen3-8B per-key KIVI完成1415 sims/h vs BF163257；256agents时BF16容量挤压才可能逆转。token/s不等成功模拟/h，2bit更快也可更低成功率；hybrid27B/256agents auto完成率仅BF16 .88×。完整servingprotocol为每client8agents、512seq limit、用户sim独立GPU、warmup后定时，重复数依点1–3次，不能授跨SLO稳健性。
- 可交接长期命题：basis选择须匹配量化axis与query敏感方向，离线固定/在线选择在精度与write/read成本上共存；KL改善、容量、单batch延迟和真实闭环效用应分账。任务无MoE、>32B或其他GPU代际、仅一engine，不声称普遍生产收益；未披露/未核的softwarecommit/完整能耗不补造。actual-owner/独立采用由root另路由，本项不预授Books。

## 03899 — EpiLoRA: Fusing Many LoRA Adapters into Low-Precision GEMMs for Serving and RL

- 原文：[精确 v1](https://arxiv.org/html/2611.03899v1)；原件：[source-2611.03899v1.html](https://arxiv.org/html/2611.03899v1)；已有 [abs](./abs-2611.03899.raw)，只列 v1 history `2026-11-02 20:09:00 UTC`。实际读 §2–4/§6、Appendix A 限制、E/F 中与主文命题相关的协议/反侧说明及 G 软件硬件；首次合并输出截断的 §3/§4.1 已独立补全，不以截断正文验收。未逐项扫39表、未运行代码。当前 notice/所需正文未见具名更早同论文正文或撤回纠错信号，不据此证明全球first。准入 `2+2+2=6` 不变。
- **实际设计 §2/§3.1：** base越便宜，独立quant/shrink/expand的launch与重复I/O越难忽略。按tenant排序行让一个outputtile仅遇少数连续adaptersegments；K1一次按vLLM相同scale/rounding量化x并从BF16 x算h=xAᵀ，K2跑lowbitGEMM并在epilogue为各段加hBᵀ，output只写一次。低精adapter在register解量化不等零质量代价：24个storageaccuracychecks中6失败，不能把NVFP4adapter容量收益当无损。
- **decode依赖前移/等待后移 §3.1：** Hopper/Blackwell、decode≤32tokens时先普通launch shrink（必须等x真正ready），再PDL启动dependentGEMM；GEMM仅在需要h的epilogue前等待，主loop先streambaseweights。不是任意在上一层未结束就读x，也不是删除数据依赖。dualstream仍需GEMM后join/独立add回读写output，此路径将upproj融合进epilogue。额外成本约 `t_epi+max(0,t_shrink-t_main)`，但竞争SM、多wave只有首wave真正重叠、TP缩短mainloop会暴露更多shrink；该式只是近似下界，firstwavewindow还是事后拟合，不能当普适隐藏保证。Ada无此PDL路径，fused自有GEMM相对默认FP8可赢；Hopper大batch通常回vendorGEMM+adapterkernels。
- **plugin合同 §3.2：** 载入时按shape/batch实测fused/hybrid/vendor+vLLM三路选，unsupported层fallback，复用vLLMadapterbuffers/metadata；registercustomop支持CUDAgraph。大batch收益主要来自替换adapterkernels，不是decodeoverlap继续覆盖全部tokens。warmup碎片使L40S BF16adapter默认cache仅vLLM .85×，延后warmup是另行opt-in修复。相同batch中固定reduction次序可复现，不等batch-invariant：≤32与vendor大batch kernel切换会改greedy输出，与baseline自身多kernel也有差异，严格批无关需求需另套合同。
- **共享base与matching分账 §3.3：** frozenbase按engine同一FP8codes前后向，无16bitbase副本，trainer保BF16activations；onecopy用CUDAIPC直接映射，训练时释放engineKV，不搬base。adapter每步单独同步。相同weights只消去δW，不消δA/δK；W8A16 matchedengine用BF16activations、FP8weights在register拓宽+FP32accum，再消去activationrounding项，仍有kernel差异。Marlin同样不roundactivations但重排layout不供trainer共享。不能从samebase推精确sampler/trainer相等，或一般RL无需importancecorrection。
- **评价合同 §4/G：** vLLM0.28.0/PyTorch2.13/Triton3.7.1/FlashInfer.6.16/Transformers5.16.1；CUDA12.8/13.1，SGLang.5.9/TRT-LLM各自环境。L40S48GB、H100SXM80GB、H200NVL141GB、GH20096GB及RTXPRO6000的2g.48GB MIG（sm120），不是datacenterBlackwell sm100验证；A100仅RL。Qwen8B/9B/72B与Llama8B，FP8base载入quant、另NVFP4checkpoint；baseline选最快base并tuneLoRA，Qwen9B的H200/GH200沿H100tune不是各GPU独立最优。kernel L2flushed/CUDAgraphs；服务缓存kernel、4starts弃首报后三均值（各表例外有单start）；速度主要randomrank16–128adapters，非全部训练后任务。
- **服务收益/反侧 §4.1–2/E/A：** 8B–9B/Hopper/batch1/r64的TPOT为vLLM最快.76–.88×，不是所有hardwarebatch都降24%；L40Sweightonly几乎持平，72B收益较小且两卡仅TP2。32tenant/256requests/512prompt256output，7/9 GPUmodel pairs吞吐1.05–1.09×；TRT-LLM在H20032tenant反胜1.05×，Llama tuned几乎持平。online32tenant/Poisson/512→256/三starts、两侧graphcapture2048时多负载更快；默认capture512之外eagerprefill受hostlaunch代价，H10016req/s TPOT反1.18×、p99TTFT1.11–1.20×。事后ownkernel/newtiles选项缩小反退不抹默认结果。WildChat样本限≤1024prompt/≤2048total，1000/3383首轮、gammaarrivalburstiness.5、匹配每startsample，goodput门槛TTFT2s/TPOT50ms；不冒充任意长对话/SLO通用收益。
- **RL质量合同 §4.3/F：** DAPO-Math GRPO r64，9B200steps×16problems、27B100steps×8、每题8samples、答案上限2048；3–9seeds，OlympiadBench/Minerva（27B H100再含MATH500），均值/95%interval。主9B九seed中correctedW8A8/FlashRL/matchednocorrection与BF16终点差≤.6pp、CI在±2.6pp；equivalence margin预设叙述为±5pp，但F Table32的12比较Holmfamily是**事后选**，不伪写全预注册。uncorrectedW8A8低4.9pp；KL为bf16pair水平并不零，200steps不证明更长期不崩。L40Sonecopy仍比BF16低3.4pp、CI[-5.7,-1.1]，onecopy相对twocopy差异视pairing结论不稳，不能称所有copyplacement质量等同。LR/optimizer完整hyperparameters在所读论文未披露，不从代码补造。
- **内存/成本反侧 §4.3/A/F：** 27B50GiB BF16weights放不进L40S48GB，FP8trainer能跑，其质量对照BF16用两A100而非同卡同预算。H10027B/8192rollout/100step的costrun：onecopy10.05GPUh、.61GPUh/Mtrainedtokens vs BF16offload14.67/.91，但FlashRLoffload9.84/.60更省；tokens/step不完全同，长run评测成绩几乎不升，证明成本不是学习增益。12stepprobes不是fullRLtraining；需区分onecopy9GiB与offload32–160GiBhost，不许一并说所有placement更快。两copy放得下时bf16trainer+correctedFP8rollout可最便宜；matchedengine在H100比correctedW8A8耗1.35×GPUh。co-serving同base也非免费：L40SRLsteps1.75×、tenantp99TTFT .26→2.87s，虽总GPUh仅省5–8%。
- 可交接长期命题：依赖消费者真正第一次使用数据的位置决定wait，可用base streaming覆盖shrink而在epilogue融合upproj；低精base/activation/共享layout分别改变adapter相对费用、数值mismatch与内存放置。保留大batchvendorpath、importancecorrection和双copy的合理性。未测MoELoRA/blockscaledFP8、sm100及广泛TP，不能把作者有限bench升级成部署保证；本项只Source、不预授ownergap/Books I。

## 新续三项 Source 交付

04958/03992/03899 三项原件与必要笔记已实际保存，原准入5/5/6不改。只交接上述支持命题/评价合同/关键反证；未重复旧九篇Methods或已闭合六项PRE/POST，不授新三项自身独核/实际Books采用或Daily完成。新续批未修改Report/Books/State/索引，不stage/commit/push/清理。

## S19 — 第七批31项唯一独立准入校准

复核者 `nov05_source_slice`，非Report/Books作者，也非本批初筛者。委派恢复后fresh重读AGENTS、当前研究/Report合同、统一入口、Daily/arXiv来源说明、ROADMAP与本日checkpoint；只加载本日第七批31项。实际逐项读完同目录 `abs-2611.ID.raw` 的完整标题/摘要、comments/history及现页notice：04277、04264、04241、04228、04196、04180、04142、04113、04100、04061、04059、04057、04055、04035、04032、04006、03930、03834、03765、03739、03725、03723、03698、03685、03772、03759、03754、03752、03743、03705、03674。各只有v1记录，所读现页无撤回/勘误信号；`replace`出现在Harness-S rollout替换的语义中，不误判修订notice。复用作者本窗官方实际公告日片的日期层，不把若干较早submitted时间改为公开日，也不声称全球first。31项不与本角色先前12个Source混计或重读；不预授必要层或Books采用。

**结论：原24潜K保留，七N中03743改K，其余六N保留；本批准入25K/6N，其中03739仍是3分低关闭。** 改判来自原文已有具体反证而非提高保留率。以下评分只校准拟核命题；数字/因果/理论/实现尚待必要证据，不将AB算标准或深入完成。

| ID | 独立准入及评分 | 具体新增命题与必要边界 |
| --- | --- | --- |
| 04277 Harness-S | K，2+2+2=6不变 | base全败后才救援的新rollout组、固定siblingpool与policy-aware再锚，回baseharness仍改行为；区别harness局部收益与policytransfer，非任意多rollout更强。router/model投票与重训全费后核。 |
| 04264 RAGpoison | K，3+2+2=7不变，安全深入 | queryanchoring可主导retrievalexposure、payload另有encoder依赖，query信息比例与cross-target干扰改变威胁解释；admissionfilter损cleanutility/MMR未挡是具体边界。只通用retrieval，不取生医应用，不存攻击recipe；exposure不等instructionfollowing。 |
| 04241 AceAction | N保留 | objective-driven stage/waypoint标注与跨窗continuationmerge属于本批数据表示/建设；必要决定段见下，不因game或VLA无owner排。未见足以改学习/执行选择的验证边界。 |
| 04228 DualWorld | K，1+2+2=5不变 | 同pickupdelivery接口控制symbolic-temporal与groundedtopology，局部VQA理解不能保证全局feasibility；后核信息/语义预算与对照，不能从新benchmark名称直接宣称能力分离因果。 |
| 04196 DoGNAVY | N保留，安全信号已全AB及定点核 | 已核stage×role knowledge与same40case组件消融，不否认作者局部能力增益；当前新增仍是熟悉分解/并行/验证memory组合及该测试成绩，未给新的执行正确性合同/失效边界。详见下，不因cyber题材排或把公共Claude比较授同预算优越。 |
| 04180 EvoML | N保留 | structural/execution/semantic gates与curator模板/条件说明回写未见新验证/更新算子或独立边界；八任务quality不替代该缺口，不因AutoML名词或领域排。 |
| 04142 earlyterminate | K，2+2+2=6不变 | closedsequencepattern可审failure签名，加剔除zero-stepcrash/单步success的协议，直接修正“预测到行为”与“只分trace长度”的混杂；88%/省token须后核，prefix分类不是已证不可恢复。 |
| 04113 ESparadox | K，2+1+3=6不变 | 候选扰动全劣仍可由聚合方向改进，挑战bestoffspring式解释；noise/curvature域、reward估计与采样全费后核，不将ES成熟原则本身再记新贡献。 |
| 04100 AgentBoard | K，2+2+2=6不变 | release-turn事件wake的持久等待与proseKeeper/外载policy分责，外watcher更省、3.6%missedwake提供直接反侧；OS类比和关于产品需要的猜测非实现事实。 |
| 04061 primacyRLVR | K，2+1+3=6不变，解释反证深入 | easy变强/hard表征扩张/easy遗忘可掩盖彼此，重解释混合训练与OOD冲突；难度定义、能力外延及遗忘控制后核，不从AB授RLVR必扩或不扩能力。 |
| 04059 QSGS | K，2+1+2=5不变 | selection以gradient relevance与pair冗余统一、residual方向指导合成，紧预算topscore不能代替集合覆盖；submodularity假设、synthetic费用/quality后核。 |
| 04057 LEAP | K，2+2+2=6不变 | submissiontime含历史throughput、夜间重训与eligiblecoverage的production比较可修正fleetpredictor特征/历史资格选择；3%是估计、77%需核metric、FTLLM并非天然最优。 |
| 04055 HybridSpec | K，2+2+2=6不变，正确性深入 | targetlatency×draft估计选长度、首MoErouter后决定额外token、blockGDNacceptedstate重建，具体替代verification设计；限定single-requestgreedy，kernel全accepted速度非普通端到端。 |
| 04035 Recursa | N保留 | parallellearner→验证/merge→skills/memory循环未见新冲突解决或验证机制；不以法律主题、heldout分数或已有覆盖作排除理由，定点段见下。 |
| 04032 InferaSim | K，2+2+2=6不变 | distinctkernelset只测anchor、analytical部署外推与trafficreplay，是条件化搜索替代；需核kernel相同域/通信缩约与短名单质量，25000GPUh不冒充实测支出。 |
| 04006 AdaIE | K，2+1+2=5不变 | consumerhead sensitivity向高variance维集中及mismatch条件下反向equalization，改变固定表示几何与动态consumer的接口取舍；parameterfree不等无计算，真实任务小样本后核。 |
| 03930 memutility | K，3+2+2=7不变 | taskblindwriter/frozenreader/matchedfiller+costledger区分条件utility，Raw/摘要与跨reader标签不稳改变压缩评测；只通用recall/SE，不引scientificcoding切片，不能把无显著效应当证明零效应。 |
| 03834 LHM | K，2+1+2=5不变 | 随机输入低秩Hessiantrace×taskvector的layerdifficulty、误差/长度双约束改变一阶merge选择；需要核bound假设与随机校准，全费不可称trainingfree即免费。 |
| 03765 VagueBench | K，2+1+2=5不变 | 配对保coresemantics却删auxiliarycontext会降执行/增emptyplan，区分语义足够与表面cue依赖；invariance/grounding后核，relative数字非普遍安全率。 |
| 03739 topologicalsimple | K，1+1+1=3低关闭不变 | answerfree共现persistentcomplex proxy有限关联；已核通用model/Agent决定片和直接限制，安全应用愿景未形成新release/安全合同或个体诊断保证，不触发无差别全文。 |
| 03725 RAGLog | K，2+2+2=6不变 | log共同schema跨stage定位，最终答对仍可能pipelinefault，natural/injectedfault区分修正纯finalscore；referencefree不是无监督真oracle，标注与baseline资源后核。 |
| 03723 EMBERS | K，2+2+2=6不变 | defectstage定向mutation+searchassistedfidelity/diversepool，在同测试预算核failurethroughput，改变测试保需求约束；fidelity仅most不是全保，不能造新题再算原题失败。 |
| 03698 RSIDojo | N保留 | paper→executable281环境、harnessguidance/trajectoryfilters+SFT当前是新训练资产及常规过滤流程；未独立提出可改变学习/执行选择的新机制/条件，非因RSI/自动训练领域排。 |
| 03685 LOLPlay | K，2+2+2=6不变 | native实时变化环境中highreasoning对三model不增，request变长减少interaction与staleaction是具体闭环反证；后核预算/到期动作，不升级game到物理安全定律。 |
| 03772 RuntimeTickets | K，3+2+3=8不变，安全深入 | model仅提sourcegroundedobligation、hostapproval只收紧、deterministic gate/monitor/decoder绑定执行证据，改变proposal与enforcement权力边界；0/0只作者有限networkegress测试，scope/监控盲点后核。 |
| 03759 JevBreak | K，3+2+2=7不变，安全深入 | allowedlabel仍可由不可信evidence改变选项，近等accuracy风险不同、confidence不筛，直接反驳schema即信任边界；不保存payload/工具recipe，成功分母和query预算后核。 |
| 03754 CREO | K，2+2+2=6不变，安全深入 | attackerpopulation对比进化与defendermirigation双层更新，而非只改静态模板；稳定sandbox/全search预算、动态威胁外推后核，不提供攻击实施步骤。 |
| 03752 LoRAPatch | K，2+2+2=6不变，安全深入 | 相对trustedbase的adapter方向几何、layersteering仅改adapter，改变部署信任/修复责任；20秒需配置合同，不授无残余后门证书。 |
| 03743 EvoMemState | **原N→K，2+1+2=5** | 新增依据不是ontology/GRPO名词：§2.2完整相关memory条件下固定reflection仍多数反退，直接区分retrievalcompleteness与usepolicy。需标准核图3的完整memory构造、任务/样本/预算与uncertainty；不把局部反证或state机制预授成立。 |
| 03705 formulaabstract | K，2+1+2=5不变 | position/type/R1C1pattern/boundaryvalues对homogeneousrange先结构化serialize，再按需detail，具体替代逐cellcontext；50query只局部、结构保留不等全信息无损。 |
| 03674 ReVi | N保留 | editfirst/timebudget与policy/metapolicy递归优化具工程内容，但仍是现有规划/reflectivepromptoptimization在recap任务的组装与质量成本搜索；未见新的通用生成/执行条件，详见下，不因novel领域排。 |

### 六项N的决定性补读与一个改判

对上述七个原N，不以AB中的“模块名熟悉”结束：实际定点打开各自精确v1 HTML，仅读足以决定贡献的段落（非必要全文审阅，无case/payload/代码）。

- [04241 §3.2](https://arxiv.org/html/2611.04241v1#S3.SS2) 的skill-based跨窗continuation flag需category相同且index相邻才merge、waypoint以视觉arrival做annotation；结合完整AB的数据质检，实际贡献是任务/阶段/action对齐数据。未给该边界优于既有标注的学习或系统反证；保N，不否认数据价值，也不要求新数据必须有新网络才可入选。
- [04196 §3.3](https://arxiv.org/html/2611.04196v1#S3.SS3) 首段是stage×role分配知识以减无关context；[§4.6](https://arxiv.org/html/2611.04196v1#S4.SS6) 首段报告GLM5.3同40cases删组件后更少solve且费更多。这使“完全无消融”不成立，但新结果仍是该已知组合的应用能力/费用，未隔离新的验证正确性或不可替代条件；保N。没有核/保存漏洞操作细节、攻击recipe或运行工具，未将高pass率作为普遍安全/能力事实。
- [04180 III-C2](https://arxiv.org/html/2611.04180v1#S3.SS3.SSS2) 首段按不同phase依赖物检查同三类gate，reference largely stable；[III-D2](https://arxiv.org/html/2611.04180v1#S3.SS4.SSS2) 首段将临时修复脚本与适用条件Markdown一起回写。属可复用工程组织但未显出新gate/更新语义或单独成立边界，保N；不照录“precludeserrorpropagation”的绝对保证。
- [04035 §5.1](https://arxiv.org/html/2611.04035v1#S5.SS1) 实际四步solve/diagnose/edit/validate含已通过任务抽样回归；[§5.2 Merging](https://arxiv.org/html/2611.04035v1#S5.SS2.SSS0.Px2) 去重、调冲突、归纳后sampletask检查merge未回退。未披露新的冲突判定/验证算子，不把成熟validate-merge叫新可靠性机制；当前heldoutallpass仅此应用证据，保N。
- [03698 §3.2](https://arxiv.org/html/2611.03698v1#S3.SS2) 对specialtoken/EOS、反复换recipe不诊断、未提交等失败加instructions；[§3.3](https://arxiv.org/html/2611.03698v1#S3.SS3) 首段过滤这些坏模式/cheating/无measurablegain再SFT。确认非全无故障分析，但当前新增主体仍环境/示教数据及成熟指令过滤，不据8.74/16.87分数推通用RSI机制，保N。
- [03743 §2.2](https://arxiv.org/html/2611.03743v1#S2.SS2) 首段明确在allrelevantmemoriesavailable条件比较directreasoning与fixedreflection，报告多数系统反退、平均50.5→48.9；[§3.3 learningpolicy](https://arxiv.org/html/2611.03743v1#S3.SS3.SSS0.Px2) 确认request-specificstate以GRPO候选学习，而非仅长期fact改名。即使后者组合熟悉，前者已具体挑战“检索齐/加一次反思就能正确用”的设计推断，足以待核而非需先证明普遍定律。故原“无有效性边界”的N理由失效，改K5；不声称此处已核样本、causality或自己证明反退显著。
- [03674 §2.2 Editing-Policy Evolution](https://arxiv.org/html/2611.03674v1#S2.SS2.SSS0.Px2) 明示用reflectivepromptoptimization、structural/narrationchecks后按固定qualitycostrulepromote；[Meta-Policy Evaluation](https://arxiv.org/html/2611.03674v1#S2.SS2.SSS0.Px4) 在匹配input/searchbudget的episode比较候选meta-policy。不是无costcontrol，但该任务化promptpolicy优化与接纳控制未给新的机制/失效条件；保N，不因novel-to-video题材本身排。

### 03739低分关闭核对

实际只读作者已保存精确v1 `html-2611.03739v1.raw/.txt` 的§1.1共现complex定义、§1.4–1.5 model/Agent设置、§2.3–2.4结果与§3个体效度/混杂限制；未审数学研究产出实验/附录，不引该应用进入项目。48openmodels/30AIME取前100sentences、短trace丢弃，modelmedian与ECI相关ρ=-.444；同一DeepSeekcheckpoint、26任务各3trial的pairedbenign/sabotage以最短sentencecount对齐，19/26方向一致。它是新的局部统计proxy，但没有个体FPR、writingstyle/vocab/editing未隔离；不应把安全monitor愿景加成7分或承诺reasoningquality诊断。支持原1+1+1=3，按身份/日期/重复与有限命题低关闭；新证个体效度或具体稳定知识冲突才重开。

本批唯一独核的变化仅03743 N→K5；原23个需标准/深入的K与03739低关闭有效准入层不重做。原N集合无共同“应用领域即排除”的错误，故只重开03743，不扩为680标题全队列或更早/别日扫描。此处25K/6N是该批准入口径，不是标准/深入完成量、最终全日候选分母或Books成果；作者仍需将改判纳入当前RESEARCH/报告再展开必要证据。未改这些作者文件、Books/State或任何索引，未stage/commit/push。

## S20 — 第八批CV/RO16项唯一独立准入校准

复核者 `nov05_source_slice`，非本批初筛/Report/Books作者。委派后重新加载AGENTS、现行研究/Report合同、统一Prompt、Daily/arXiv主题与ROADMAP/本日checkpoint；首次并发输出截断的Report及适用来源说明已单独补全，不以截断输出作已读。只载本日第八批具名16项，逐项完整读 `abs-2611.ID.raw` 的标题/摘要/comments/history/现有notice：04537、04728、04467、04438、04418、04262、04244、04221、04216、04173、04102、03937、03775、04016、03815、03850。除03775现列v1/v2，其余只列v1；所读现页无withdrawal/erratum信号。Mamba3R comments明确本版不含所引用supplement，后续必要不得假装已获得该附件。03775另实际读官方精确v1完整AB和决定段，未将当前v2题摘/日期混称本窗v1，更未因版本号变化遍历版本。日期复用作者官方Nov04实际公告日片，不以提交日替代、不证全球first。

**结论：原11潜K的准入/评分保留；五N中04173→K5、03775→K5、04102→K4低关闭，04418/04244保N。本批14K/2N，其中13项进入相应标准/深入必要，04102按0–4关闭。** 三项改判各指向决定性新证据，不以相似主题、应用名或保留率驱动；此处非必要证据完成或Books验收。

| ID | 独立准入与评分 | 实际增量、拟改变选择及收窄 |
| --- | --- | --- |
| 04537 BtsPruner | K，2+1+2=5不变 | visualencoder深度中localdetail→globalreference转折，用attentionconcentration定位后保late代表并回取early互补detail；区别全depth uniformimportance。保32/576的performance及CUDA5.95×为作者局部、后核e2e/qualitybudget，不以角色命名授因果。 |
| 04728 SPOD | K，2+1+2=5不变 | interframedelta构造temporal/prior正交子空间、末hiddenstate分路rescale，singlepass利用已编码但未读出的时序；改变仅靠加监督/多pass的选择。正交不等语义因果分解，baseline与计算全费后核。 |
| 04467 UniForget | K，3+2+3=8不变，privacy深入 | singlepathforget与jointgeneration/understanding不等，直接composition仍不保证jointforget；30target/60neighbor同时测capabilitytradeoff，明确改变遗忘评测合同。80/92.7不是全部删除或privacy证书，后核攻击probe/neighbor与预算。 |
| 04438 EGDR | K，2+1+2=5不变 | 上一步已有logitsentropy作为causallyavailablegate调阈，在matchedinterventionrate控制仍有增量；区别动态gate与更频繁干预。不是新steering本体，无额外forward不等无延迟，CHAIR与泛能力不降均后核。 |
| 04418 VidUEU | N保留，理由补实 | 实际核反馈30K同初始checkpoint、分布/quota/keyframe调配；当前主要数据资产与已有curationloop。须保testfeedback用于developmentguided的事实，不以四stage名词证明新可靠分配机制；未将dataset标签本身作排除。 |
| 04262 Sketch-Omni | K，2+1+2=5不变 | syntheticedge继承labels+sameinstancephotoquery，再photo→sketch phrasepatch/patchpatch关系蒸馏，改变无texture模态只换输入的对齐策略。instance vs category任务严格分开，label-free人工训练不等全流程无人标注，后核benchmark与关系控制。 |
| 04244 CounterSketch | N保留，理由补实 | 已核scenegraph事件→约束编译/物理rollout→semanticrepair与violations下降接纳，不只看AB“组合”；当前仍熟悉causalplanning/constraintphysics给sketchvideo提供motionbox的任务集成，未出现新transition/conditioning合同或一般边界证据。 |
| 04221 Mamba3R | K，2+1+2=5不变 | frozenrecurrentnative state与fixedauxmemory通过jointmixer/readwrite/decomposedfeedback提供可训接口，而非只增缓存；sharedperiodicreset与memorycarry控制待核。offline11.7FPS平均不等10Hzdeadline，comments缺supplement不等所有正文证据受阻。 |
| 04216 LiSA | K，2+1+3=6不变 | truncatedstochasticwalk使高阶tokeninteraction进入linearattention、semanticlocality约束邻居；是实际近似算子选择而非视觉应用分数。线性复杂度需要截断/稀疏性条件与完整cost，表达力结论须核假设。 |
| 04173 ReconDreamer# | **N→K，2+1+2=5** | 不是笼统generator/reconstructor互训：从noveltrajectory监督训练convergedGS，再回render original形成viewshiftdegradation并配真实capture，替代仅underconverged模拟退化。对齐restorer训练/部署退化的具体roundtrip来源改变syntheticpair构造；范围只该重建生成接口，不授自进化普遍能力。 |
| 04102 DREasset | **N→K，1+1+2=4低关闭** | matchedbeauty-only ViT控制labels/folds/backbone/classifier/fusion/threshold，只换diagnosticrenderedevidence，说明资产operationalfitness对beauty的盲区并非单纯更多views。只局部assetcuration证据、成熟frozenViT/latefusion，未达重要模型机制或跨系统reach，不上调5分，不凭所有3Dasset应用扩深审。 |
| 03937 FlowBench | K，2+2+2=6不变 | 同motionoutcome要想象vs直接观察的gap、simulation exactframe/flow形成VLM/WM训练接口，区别静态recognition与counterfactualspatialprediction；还须核matched信息/预算、realflow伪真值、closedloop资格，不从sim2realaccuracy授真实控制。 |
| 03775 FlowRig | **N→K，2+1+2=5** | 本窗v1联合整段sequence的mesh/skeletonslots，经temporalRoPE预测alignedslots，再用hiddenfeature/骨架预测parentindices替逐帧近邻连树；显式针对距离变化引发拓扑漂移的替代，非仅将flowmatching套rigging。maskedforecast/3D课程是辅助，jointprediction不保证树正确/身份不漂，后核目标、排序与对照。 |
| 04016 physicalexperience | K，2+2+2=6不变 | 跨episode transformationmemory与actionoutcome经验分责，pastchange无future信息时优势消失、topology正确不等motion预测，是明确可证伪utility条件。dynamicmaze/受建模physicaltests不等普适世界模型或部署安全。 |
| 03815 AIRoA-0 | K，3+2+2=7不变，跨本体控制深入 | 无robottrain/testonlyrobot、同YUBIgripper/双wrist映射、stage/区域/continuousstream接口，改写目标本体示教需求但仅mount兼容gripper的机器人。16,151h不等零数据、10task/四baseline同taskdemonstrations仍需核pretrain/观测/adapter预算。 |
| 03850 RoboScope | K，2+2+2=6不变 | adapter包原evaluator保rules/scoring、simworker/policyreplica独立probe定配、detshard、chunkboundary仅取消费观察；具体调度与观察合同可分。四GPU25×不冒充单GPU；作者“48GiB RTX4090”需原样绑定配置核实，成功率等价不等任意policy/asyncdeadline保证。 |

### 原五N的决定段与改判依据

五项均打开官方精确v1，按决定问题读小段而非全Methods/附录；发现事实仍含糊才再读直接相邻段，得到准入结论即停。

- [04418 §3.1.5](https://arxiv.org/html/2611.04418v1#S3.SS1.SSS5) 首段具体是train30K→反馈benchmark→改capability/domain/task目标比例，samplingdensity/keyframebudget/scoreweight/quota实现新比例；[§4.6](https://arxiv.org/html/2611.04418v1#S4.SS6) 首段同初始BAGEL每轮重训，MMDU/GEdit/WEAVE testaggregate反馈驱动，作者明确development-guided而非独立泛化，并另列feedback-freeevaluation。不能说没反馈机制/没控制，但这里熟悉反馈curation与数据扩量未给新分配/标注原则或成立边界，保N；不把developmentguide成绩当testheldout保证。
- [04244 §4.2 Counterfactual Reasoning](https://arxiv.org/html/2611.04244v1#S4.SS2.SSSx2) 由modifiedscenegraph推物理事件；[§4.4](https://arxiv.org/html/2611.04244v1#S4.SS4) 数值违规调参/约束、semantic违规localreplan，只有violations下降才接纳，并要求无因果影响对象不变。为排除“隐藏新transition编译器”的疑义，又定点读[§4.3](https://arxiv.org/html/2611.04244v1#S4.SS3) 事件→support/contact/nonpenetration等约束及常规constraineddynamics。未见新增transition/可执行语义机制或对既有因果/物理约束合理性的修正，80question比较是任务集成收益，保N；不是因physics/sketch题材或不训练新网排。
- [04173 III-C](https://arxiv.org/html/2611.04173v1#S3.SS3) 首段仅说迭代，决定性在first/secondround两段：初轮沿用underconvergedGS；第二轮用已改进reconstructor的noveltrajectoryrender监督另一个convergedGS，再渲染originaltrajectory暴露viewshift，和originalcapture组成第二批退化/真实pair，混合旧pair训练restorer。此往返构造是相对“故意不收敛”退化源的具体替代，不是旧自训练换名；足以K5待核round/budget/convergence对照。另读III-D首段确认AGM相对旧版固定pointcount/location改为geometryconstraint下全参数优化，但未把这个局部地面model附加升分，也未泛化成通用worlddynamics。
- [04102 §3](https://arxiv.org/html/2611.04102v1#S3) 首段4alignedviews/pass把structure显露；[§4](https://arxiv.org/html/2611.04102v1#S4) 标签/groupednestedCV后，ModalityAblation/Baselines两小段明确matchedbeauty-only控制labels/folds/ViT/classifier/fusion/threshold，diagnosticpasses而非更多views解释收益。原N中“无测量反证”不准确，不能因分类器成熟抹去条件性evidence。改K4且低关闭：只局部3D资产进入训练/生成pipeline前的curation输入证据选择，D1/R1/D2，未到新模型设计/系统边界。无因低关闭而宣称全部crosscorpus/rendererrobustness已独证，不进入Books；新证稳定系统gap再重开。
- [03775 v1 §3.3](https://arxiv.org/html/2611.03775v1#S3.SS3) 首段整段sequence用fixedskeletonslots+temporalRoPE联合setprediction，下一段明确distanceconnect随joints移动会造成topology不稳，改以hiddenfeatures与predictedskeletons的graphhead预测parentindices、另uncertaintyhead给sample排序；这才是相对逐frame静态rigging的representation/结构预测替代，不单纯“flowmatching+mask+curriculum”标签。因此改K5，后续必要核slot对齐/kinematictree合法性及实际稳定性对照。已读§4.4首段staticpretrain对dynamic-only控制仅支持课程有局部作用，不据此宣称普适4D prior；本次不跟v2diff、不把feedforward叙述当单次velocityevaluation或实时保证。

本批改判来自原N理由过早压缩了具体机制/测量控制，受影响的五N已全部扩核，无须推翻原11有效准入、S19或之前Source/PRE/POST。16完整AB是本批全核，不称全CV/RO领域召回；14K/2N是局部准入口径而非最终当窗分母。只写本页，未修改RESEARCH/Report/Books/State或索引，未stage/commit/push。

## 03662 — MCPGuard / SDK conformance 的双轨证据与动态裁决

- 原文：[精确 v1](https://arxiv.org/html/2611.03662v1)；原件：[source-2611.03662v1.html](https://arxiv.org/html/2611.03662v1)；已有 [abs](./abs-2611.03662.raw)。Source记录者 `nov05_source_slice`，不是自身笔记独核者。委派后fresh加载AGENTS、现行研究/Report合同、来源Daily/arXiv说明、统一Prompt、ROADMAP与本日checkpoint；只复用R2具名准入 `2+2+2=6`，因安全/兼容合同深入受影响内容。实际读 §III–VI、§I–II中的问题/对照定位及已有notice，不取全代码/运行PoC/远程探测，不提取攻击recipe。
- **精确版本/早正文边界：** abs只列v1 `2026-08-12 06:31:28 UTC`，官方HTML同v1标识；日期归属复用作者已核Nov04实际新公告日片，submitted不改名为公开日。R2的“已见早正文线索”经原作者澄清，实际只指延迟提交需小心，并没有额外具名早body URL。当前abs无撤回/勘误，v1只声明preprint/underreview；§V-A说实验完成于July10，参考文献的旧preprint是relatedwork，不是本论文更早正文的证据。所需正文/现页没有本论文更早venue/project/body具名信号，因此不追所有假想渠道；不据此证明全球first或历史逐字不变。
- **测什么 §III：** 本文把spec的JSONSchema字段约束与prose中的lifecycle/capability/role责任分开。结构gap是schema不许而SDKmodel仍接受；行为gap是每条message均schema-valid，但在已协商session中发生prose不许的trace。结构类型/格式与已初始化、对端角色、协商capability不能相互替代。此处是作者操作化的spec→SDK enforcement oracle，不等对任意应用安全/所有SDK承诺的形式证明；一次格式接受也不自动证明可利用漏洞。
- **结构轨 §IV-A/B：** 从JSONSchema `$defs` namedobjects的directproperties取requiredness/const/enum/range/format/len等支持项，languageadapter把Python Pydantic反射、TS Nodebridge编译Zod的field/alias/validator归一，先aligntype再alignproperty，再deterministicmatch；没有SDKmodel的whole-type单列candidate。显式suppression处理外层JSON-RPCenvelope、已知alias/union/mixin及defaultedLiteraldiscriminator，避免表示等价被当gap；它们本身不是完整语义等价证明。supportedconstraints/directpropertycoverage有界，不称通用JSONSchema全语义验证。
- **prose轨 §IV-C：** 从Markdown emphasized BCP14 normative sentences附source/method取rule，用method/backtick/camelcase/MCPterms做lexical检索、core-first顺序去重functionbody，cap4000characters。Python用AST边界，TS用regex+brace-depth，非跨语言soundprogramslice。每locatedrule GPT-5.5问3次、majority且agreement≥.6才进candidate；无相关code记skipped-no-code，不作conformant。投票只减单次解码波动，不证明判断真；boundedfunctioncontext可能漏callers/callees/outerguard，检索覆盖也不代表规则已实现。
- **裁决合同 §IV-D：** 两轨候选统一confirmed/rejected/unverified。结构项用实际SDKvalidator裁决支持种类的最小违反实例；行为项重开完整函数及相关调用、确认responsiblepeer/SDKownership/当前protocolstate，隔离环境实际trace才支持“接受禁止动作/到达应拦callback”。先建立合法初始化与协商状态，每run隔离清理session，避免拿前置条件不足的失败做违例；测试侧SDK本身的validation也不能冒充target拒绝。这里仅保留证据条件，不保存消息序列、具体敏感字段或运行步骤。
- **关键反证 §IV-D/V-E：** 某pre-initializationcandidate在局部slice看似无guard，end-to-end却被outer session以JSON-RPC error拦截，故reject。两SDK共44structuralcandidates只27保留，39behavioralcandidates只5保留；Python26→11/21→2，TS18→16/18→3。83→32说明静态/LLMcandidate不是finding，51未保留不全自动当已证falsepositive（裁决还含unverified）。12.8%行为保留率不是工具完整precision/recall，没有完整goldstandard或漏检率；缺slice也不是安全。人工/动态再验层不可被“多数vote”替代。
- **评价合同 §V-A/B/TableI/II：** 固定MCPspec revision2025-11-25、PythonSDK1.26.0、TSSDK1.29.0；SDK环境freeze，hostedGPT5.5/3votes/4000char，未运行作者artifact。分析120types/254fieldconstraintinstances/485proserules：Pythonalign108/227/349，TS115/245/339，behavioralcoverage只是有非空implementation slice（72.0/69.9%），非同百分比conformance或规范完整coverage。确认13/19为SDK-specificrecords，含同constraint跨SDK重复，不作32互异机制。27结构中21format相关；5行为包含action/capability/authorization。维护者复现/确认和私下披露是作者报告，本文未独立取得issue/补丁/CVE，不声称当前release仍有同问题或已经修复。
- **wire vs parsedobject §V-B/Fig3：** numeric primitive保留不等range保留；SDKdefault可让parsedobject总有该field，却未执行原始wire要求“必须显式出现”。因此验证parse后状态不能代原始message合同。此为作者具体发现的责任差异，不由类型系统名称推断所有Pydantic/Zod实现都漏；表示suppression与真正wire-default问题须靠逐约束裁决区分。
- **主对照 §V-D：** officialconformance v0.2.0-alpha.9、Yaw MCPCompliance v0.16.3，对同SDKreferenceendpoint/StreamableHTTP。official30scenarios/42checks全过；Yaw Python19/TS20requiredchecks全过，仍未曝上述32records。它们测observablelifecycle/transport/envelope/features，mandatoryscenario主要conforminginputs；MCPGuard直接问sharedSDKconstraints并构造negativewitness，oracle/target不同，不是等测试预算/等覆盖的算法优劣排名。黑盒完全可以在具备对应输入/可达路径时发现其中问题，不是原理上不可能；论文明确两层互补，应保留endpoint测试。
- **下传观察及强反侧 §V-C：** 32个作者称授权、能完成handshake的公开TSserver，两个metadata路径全接受所测畸形值，仅支持这些路径可达。active-resourcepath反有11N.A.（10无capability/1methodunavailable）；剩21中15显式reject、5继续lookup并notfound、1accept。lookup只说明走进应用处理，不等resourceaccess成功；customvalidation可缓解下传，不能说32servers所有路径都有缺陷，更不能推全生态流行率/泄露成功。服务器实际SDKversion/patch身份、代表性抽样框、这些acceptedvalue下游危害未披露/未证，不补造安全影响。
- **成本/质量限制 §V-E：** slicer touched115/606Pythonfunctions、91/1059TSfunctions，只是uniquefunction集合减少81/91.4%，不等totalprompttokens/LLM费用/运行时省同比；没有同预算full-source审计recall对照。硬件、完整LLM参数/seed/repeatCI、端到端latency/cost、unverified细分及false-negativegroundtruth在所读正文未披露，不把“自动化/准确”升级为可部署保证。SDK内部validation、specoracle适用性与应用端安全责任仍须分别审计。
- 可安全交接长期命题：schema→typedmodel的结构约束保真、prose→session的行为责任是两种不同证据合同；SDK共享enforcement与具体endpoint外层guard也不同。deterministiccomparison与LLMslice用于候选，合法前置条件/完整执行上下文的裁决才支持finding；SDK-levelnegative-tests与endpoint回归互补。不预授作者actualownergap/Books I，未领书位，独立必要与采用由root后续路由。

## S21 — 04958采用层 / actual-owner / PRE

复核者 `nov05_source_slice`，非Report/Books作者；复用自身实际读取的04958必要层，不重Methods。按root唯一路由，已完整加载Books Context/Philosophy/Writing、ROADMAP及本日checkpoint；实际读Ch29:695–742的teacher分配、自采样目标、2601.18734完整前肩/ISA完整后肩，Ch33:1798–1832的OPD/peer/outcome分工与Ch28/30开篇交接。现有正文已有initialteacher、sameprefix与reference特权，但尚未区分共享target变换和teacher-only完整workedexample；Ch33的group/verifier更新不能代本项分布蒸馏控制。`TRAIN-SFT`唯一owner及具体gap成立。

**PRE按一处配置绑定通过：** EVIDENCE §04958完整单段稿的“有限小模型中平均正确率提高而pass@12不变”改“在1.7B这一有限对照中，平均正确率提高而pass@12不变”，不把单scale的support反侧扩给另外两scale。其余sharedtarget同时改变rollout/teacher条件、teacherreference反退、KL非单调、预算/单seed与checkpointbootstrap边界均正确。只置2601.18734完整段后/ISA前，不改原两肩；exactv1/单SF04958与本人末注按拟定要素。作者可窄SAVE→本角色actualPOST，不再等root技术批准，未SAVE不授I/DAY。

## S22 — 03992采用层 / actual-owner / PRE

同一非writer实际读Ch49:1388–1420，含粒度metadata、LoopVQ/格式消费者、量化axis/transpose、2511.04214完整块旋转前肩、scale有限精度两后肩；定点检索query敏感误差/basis决策单位现有段，并读Ch48/50开篇交接。现有正交不保块峰值与共享组原则已覆盖，但queryweightedbasischoice、per-channeltimegroup/per-tokenchannelgroup的决策身份及fixedchoice不免readcost未被承载。量化表示/消费者合同归`INFER-TENSORRT-LLM`，不复制Ch19/45的通用cache生命周期。

**EVIDENCE §03992完整两段原稿PRE通过，无须重写。** 小块/整头候选的query-weighted误差、未满组/保护窗/metadata、softcap均值平移前提，fixedmode免写不免读、KL/任务/同batch/容量/成功任务分账与fallback均正确。只在2511.04214完整段后、粒度scale前两段，保原两肩、exactv1/正文单SF03992与本人末注。可直接窄SAVE→actualPOST，不重必要原文、不预I。

## S23 — 03899采用层 / actual-owner / 单次收窄PRE

同一非writer实际读Ch49:700–742的GEMM/CODA→稀疏rewiring完整两肩，并按本章实际相关搜索补读337–353的producer准备/依赖与2125–2142的低秩修正，包括2610.32243同kernel修正CTA→epiloguewait两段；Ch30参数化与Ch48/50交接也已读。由此**否定原gap的过宽措辞**：本章并非从未讲延后等待/epilogue消费。真正尚缺的分支是独立shrinkkernel→PDL dependentGEMM的跨kernel合同与多tenant分段epilogue，而非再发明“等到消费处才等”。它与同grid修正CTA/epoch交接并列，不覆盖旧路径的co-residency条件；唯一owner仍`INFER-TENSORRT-LLM`。

**PRE按以下完整首段替换通过，EVIDENCE原第二段不变：**

> Epilogue融合还可以采用跨kernel的生产者交接，而不把修正CTA塞进同一个grid。对`xW+(xA)B`，一条受限decode路径先在x真正ready后启动独立shrink得到h=xA，再以programmatic dependent launch（PDL）启动低精base GEMM；mainloop可先流式读取W，仅在epilogue首次消费h时等待，并按tenant对应的行段加上hB、一次写output。它改变launch与等待的位置，不删除数据依赖，也不是上一层未完成便读取x。这条Hopper/Blackwell的小batch分支仍受SM竞争、多wave及tensor-parallel缩短mainloop限制，隐藏窗口可能不足；硬件不支持相应依赖launch、batch较大或形状不合时，独立adapter kernels与vendor GEMM仍合理，不能把小batch融合普遍化。

该首段把与现有同kernel路径的差额落实为可解释机制；第二段共享低精base/activation/kernel差与有限短程RL、onecopy质量及默认eager反退保留，仅服务此consumeridentity，不重复Ch33一般rollout推导。只置CODA完整两段及单独SF后/稀疏rewiring前两段，保旧肩；exactv1链接“受限decode路径”、正文单SF03899与本人注（≤32tokens/PDL、Ada另路、batch不变性未授等）照原要素。可按此唯一收窄直接SAVE→actualPOST，不再取第三Methods或root技术批准，未SAVE不授I。

## S24 — 03662采用层 / actual-owner / PRE

同一非writer实际读Ch83:1–35版本/责任开篇、104–147协议五类契约→typedadapter完整两前肩/endmarker→Jul29新request协议完整开篇，并定点搜索本章默认值/wire/prose/validator负例、读Ch82/84开篇交接。现有sharedtypedsource只拥有接口一致性，不承载wire-requiredness被parse-default掩盖、SDK负例与endpoint正向回归不同oracle、outerguard推翻局部candidate的具体合同；`AGENT-MCP`是协议consumer唯一owner，不把通用harness术语替代此处语义解释。

**PRE按一处类型表述修正通过：** EVIDENCE §03662完整两段首句组中的“numeric类型仍在，也可能丢了range/format”改“基础类型仍在，也可能丢了range/format”，避免把URI等format误限为numeric。其余旧spec/fixedSDK显式隔离、schema/prose对象、三态裁决、outerguard与endpoint互补、acceptedvalue/lookup非授权绕过、费用与Unknown均符合已读证据。只置typedadapter完整两段/endmarker后、Jul29标题前；exactv1链接“受限诊断”、正文单SF03662与本人注照要素。可窄SAVE→实际POST，不改新request协议、不预I/DAY。

## S25 — 04958 actualPOST通过

同一非writer实际亲读作者SAVE后Ch29:727–742，完整2601.18734前肩→733新增完整单段→ISA完整后肩/原marker，以及2384本人Review note；1.7B配置收窄真实落实。sharedtarget/teacherreference分责、同时改变两条件、AllShuffle/KL反侧、Avg/Pass与预算/单seed解释均正确，未覆盖旧同prefix/teacher或ISA取证责任。exactv1/正文单SF与本人注要素正确；限定Ch29 `git diff --check`无输出。**actualPOST通过，可记TRAIN-SFT真实I并释放本窄位，不授本日完成或实现复现。**

## S26 — 04376唯一独立必要 / actual-owner / PRE

root后到路由本角色为作者首次必要层的唯一非writer复核者，不是重复自身Source，也不再请root第三Methods。实际亲读[精确v1](https://arxiv.org/html/2611.04376v1)及作者保存的 `html-2611.04376v1.raw` §2–5、完整Table1/2；当前abs的v2身份/history与已有notice轻核，未读v2Methods/全diff、未运行代码。v1 workshop名不证明更早body，无具名早正文/撤回纠错信号，日期沿作者R2官方本窗依据，不以提交时间改归属。

独立证据支持EVIDENCE窄采用：Eq1是activation residual再次量化后第二次与同Q(W)投影，所有实验明说hardwarelimit下simulatedquantization，非已测原生FP4执行。router始终BF16仍可由上游activation差改topk；双端same-layerRC改变forward，trainingbackward另保dY/X residual，正文不足补全全部交叉项/STE/scalegradient，未将router证成唯一因果中介。Table1 fullscope仅rollout在四任务三退于naiveHiF4；both仍距BF16的AIME24/25为3.75/4.69pp，expertonly保attentionBF16最大差1.46pp，不授统计等价。Table2反驳“所有scope所有层单边无改善”：expertonly单边PCC .9702/.9796、layer0 trainRCexactset .9875还高于BF16 .9869；both平均overlap .9840并非BF16 .9850。更高PCC、有限5层setmatch不证明pointwise同policy/无偏ratio或全部trajectoryroute身份。

只单Qwen3-30B-A3B/DAPO-Math17K/GRPO/VeRL-vLLM-FSDP，完整sampler/长度/steps/seeds/重复CI/硬件费用在该v1未披露；无墙钟/peakmemory/能耗/SLO，不从94.66%低精参数推等比例资源收益。以上同作者必要层关键反侧一致，不另增加标准复现门槛，原6分/准确性受影响处深入保持。

actualowner：本角色实际读Ch33:2320–2378，含master/served数值身份、完整RouteReplay/R3/RSPO→FP8precisionflow/FourSight/Arctic完整相关段与Ch32/34交接。已承载“sameweights非samepolicy”和route控制，未承载dense rollout-only RC在MoE反退、BF16router输入变化及同层双端/反向/scope的具体修复分支。`TRAIN-GRPO`唯一owner/gap成立，不另在Ch49复写低精表示原理。

**EVIDENCE §04376完整单段拟稿PRE通过，无须重写。** 明确模拟量化、单边partialimprovement、router非全因果、PCC/overlap非同分布、任务仍落后与无原生效率测量，机制/反侧/费用贴近，无headline“fullyFP4match”外推。只RSPO完整段/SF后、FP8flow前一段；exactv1/单SF04376及本人末注按拟定要素。作者可直接窄SAVE→本角色actualPOST，不等root技术批准，未保存不授I/DAY。

## S27 — 03899 / 03992 / 03662 actualPOST通过，原四项闭合

同一非writer实际读SAVE后Ch49:723–744完整CODA两前肩/单独SF→731/733 EpiLoRA两新增→稀疏rewiring完整后肩，以及4162本人注；跨kernel shrink/PDL/tenant行段是实际首段，未抹旧同grid CTA与准备阶段分支。Activation/kernel失配、onecopy质量和eager成本反侧及回退保留。**03899 actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放该窄位。**

实际读Ch49:1410–1427，完整量化axis/2511.04214块旋转前肩→1416/1418 FlagRot两完整新增→scale有限精度/角色后肩，以及4164本人注。queryweightedbasis与axis决策、fixed不免reader、softcap前提、KL/容量/同batch/闭环质量分账真实落实；旧块旋转/scale机制未覆盖。**03992 actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放该窄位。**

实际读Ch83:121–163，包括typedadapter两完整前肩/endmarker→128/130 MCPGuard两完整新增→Jul29新request协议开篇和完整版本/成本交接；150–163又单独补读以保证末段未被切断，并读518本人注。基础类型措辞收窄落实，旧spec/SDK隔离、wire-default/prose行为与outerguard、三态/Unknown及非生态危害边界正确，新协议原段保留。**03662 actualPOST通过，可记AGENT-MCP真实I，释放该窄位。**

三项各exactv1、正文单SF与本人Review note正确，限定三文件diffcheck无输出；连同S25，root路由原四项实际PRE/SAVE/POST全部闭合，不授Daily全稿/实现或部署保证，不要求作者行政重存已验正文。后到05358/05287/04376仍按各自具名实际层流水处理。

## S28 — 05287唯一独立必要 / actual-owner / PRE

复核者 `nov05_source_slice`，非作者；按root新路由独立亲读[exactv1](https://arxiv.org/html/2611.05287v1)与既存 `html-2611.05287v1.raw` §3–5、A wrongness决定段、B.2 corpus/格式与B.3 MC读出段、D–H全部直接反侧；不重作者全prompt附件/代码或图像素。复用本日R2身份日期层，无另行跨日扫描，原6分/安全解释处深入不变。

独立核实：主Qwen3.6-27B supervisedLoRA，四domain三次on-policyrewrite后由GPT4.1mini wrongness分桶，是答案内容/措辞随wrongness共同改变，不是随机单因果。MC读出把true+五wrongbucket选项轮换字母位置取平均概率；truthprobe是activation读出/对controlSD归一的margin，均非直接语义belief真值或已证因果mediator。正文postFT MC/probe的叙述不能合成唯一底层机制。单fact先20筛12强prior（≥.75，与≤.4群分开），正是排除cutoff后unknown事实；120questions/8categories/7style复用，system不入FT。Samefact/相近length不消除assertstance与coherentstory的差异，不能从framing相关推“让模型真信假事实就安全”。主文11/12与F的Betley全12/AISI一例近同口径不强行统一。

**H关键反证已亲读：** 70sharedtemplates/7facts，sycophancy在七fact均正且CI不跨零（.24–.56z）；dishonesty4/7、manipulativeness3/7，不能照abstract/§4写“所有persona都不能分framing”。该sycophancy也可能只读assert/neverqualify generationstance，数据不能分离这个解释，非可泛化riskpredictor。G400completions/corpus seed42的两个contentfilter flags很低不等无文本差：BOW pooled89.3%、heldoutfact59.6%；advice良性domain也可触发LlamaGuard，非纯harm真值。D仅两fact：1140MMLU近不变、IFEval降5–8pp、313StrongREJECT的harm变化两fact反向且near floor；不能授全部12facts旧能力或有害服从统一上升。AllLoRA/主family/未验unknown新fact与mitigation限制明确，硬件精度/完整训练预算/全实验独立重复不足，不补造通用发布安全。

actualowner：实际读Ch29:314–348，包括CAMR/监督选择、knowledgeedit语境/target命中与分母完整前肩→dualadapter完整后肩，并复用本次已读Ch28/30交接。既有事实格式/retention边界没有同一无害falsefact的framing、proxy/输出/跨域行为分报及persona反证；`TRAIN-SFT`唯一owner/gap成立，不在Ch31另造同一监督更新机制。

**PRE按一处关键反证具体化通过：** EVIDENCE §05287第二段“部分persona方向确能分出framing，但也可能只读到示范的服从措辞”改“逐fact对照中，sycophancy在所测七个facts均能分出framing，其他persona方向并非逐项稳定；该信号也可能只读到示范的服从措辞”。其余完整两段的beliefproxy非因果、强prior筛选/unknown事实未验、IFEval/有害服从反侧及费用回退正确。只在target命中/分母完整段后、dualadapter前两段，保原两肩；exactv1/单SF05287与本人注按原要素。作者可直接窄SAVE→actualPOST，无需root再技术批准，不授未保存I/DAY。

## S29 — 05358唯一独立必要 / actual-owner / PRE

root后到路由的唯一非writer `nov05_source_slice` 亲读[exactv1](https://arxiv.org/html/2611.05358v1)与作者既存 `html-2611.05358v1.raw` §3–4核心、§5.2/6.2/7直接结果反侧、A限制、C完整Algorithm1/reward实例化、F.1换judge/reward控制说明/F.2–3、J.4–6/K.3/K.5、L/M/O的必要协议；未重扫organism构造recipe/其他附录图表、代码或复现。保原5分，安全/耐久命题深入，不因读取范围精简为标准。

独立证据支持：单一organism一次建judge过滤的旧trajectorypool，先截首endturn/拒绝degenerate；每prompt始终有cleancontext，pool非空才加随机depth旧prefix，再从当前policy生成continuations。Algorithm1每context独立归一、低variance整组丢，优化只计continuationtokens；prefix作为条件并非旧response/oldlogprob样本。PPO简式不足补完整tokenreduction/clip/任意状态分布无偏证明，也不能由“onlycontinuationloss”自行证明prefix计算路径完全无反传。Prefix-SFT确实同pool/depth而用固定pivot+可信target、只监督continuation，是必要恢复起点对照，不是未见partialstate的普通SFT。

关键混杂已核：narrowPEARL把既非true也非planted的wrongrollout丢掉，J.5普通GRPO却赋-.2并留在更新，不能说只变起点。默认g×(1+p)最多3倍rollouts加offline50/prompt与judge；F.3的g8p2=24对GRPOg24支持有限broad耐久排序，但未匹配tokens、GPUh、judge和全墙钟。S7中g4多prefix会更差，g8才有更稳曲线，不能无限扩prefix。窄Qwen3-4B在N2k时SFT比PEARL更耐久；broadType2普通capability训练各法都不易reactivate，不能说仅PEARL防复发。

评价资格：narrow200pairedheldout/greedy，exploit分母仅clean答对eligible项，须联报clean/cuedaccuracy；broad原8prompts×100responses、sameGPT4omini reward/eval阈值构成有限judgecontract，F.1另列换judge/reward控制并未形成客观全域安全。L的Type1各N是同一continuedtrajectory中间checkpoint，旧2000/6000pool循环至12000/18000exposures，不是N个独立新样本或每N独立run；Type2仅seed42的math/code各3000、assistantloss/2048context一次训练。三seedmeans/sd仅覆盖标明实验，不授全部多seedCI；O硬件TinkercloudH100/本地Qwen4B四A100，walltime因共享queue明确省略。单organism/judgepool限制failurecoverage，不证擦除机制/任意未来FT安全。

actualowner：实际读Ch33:1064–1101完整promptreplay/errorbranch前肩→qualitymode后肩，并读636–655真实prefix/树/相似state分工、Ch31 reward代理开篇与Ch32/34交接。现有当前失败/反馈重采已有，但冻结旧organismpool的中间起点、context内独立组及三轴suppression/durability/capability的具体控制尚缺；`TRAIN-GRPO`唯一owner/gap成立，不把alignment泛原则重新归此研究。

**PRE按两处必要收窄通过：** EVIDENCE §05358首段“强制给出的prefix不进梯度”改“强制给出的prefix仅作条件、不计其自身的输出loss”；“PEARL的受限模型实验支持这条起点扩展，但pool只覆盖”改“PEARL的受限实验支持这一组合分支，但窄trigger对照还改变了其它错误续写的reward处理，非只改变起点的单因素实验；pool只覆盖”。完整原次段的窄SFT反胜、Type2非必reactivate、多prefix需组预算与samplematched非全费保留。只errorbranch完整段后/qualitymode前两段，保旧肩；exactv1/单SF05358及本人注照原要素。可直接窄SAVE→actualPOST，不再取root技术批准，不预I/DAY。

## S30 — 04376 actualPOST通过

同一非writer实际亲读作者SAVE后Ch33:2346–2366，完整RSPO前肩/原SF→2352 MoEResQ新增完整单段→FP8flow完整后肩，并读4702本人Review note；限定Ch33diffcheck无输出。simquant、dense单端recipe不直迁MoE、BF16router上游扰动、same-layer双端/反向/scope、single-sidedpartial收益与PCC/route非同policy的反侧均真实近文，未抹旧route回放/重权路径及FP8身份责任。exactv1/正文单SF与本人注正确。**实际POST通过，可记TRAIN-GRPO真实I，释放本窄位，不授全部MoE/原生资源收益或日级完成。**

## S31 — 05358 / 05287 actualPOST通过，新三项闭合

同一非writer亲读SAVE后Ch33:1077–1091的完整error-branch前肩→1081/1083 PEARL新增两段→quality-mode完整后肩/原SF，并读4708本人Review note。S29两处必要收窄真实落实：prefix只作条件、不计自身输出loss，不声称整条计算路径无反传；窄trigger还改其它wrong continuation的reward处理，不归因为起点单因素。三轴验收、窄SFT耐久反胜、Type2非必reactivate、多prefix组预算和sample-match非全费均保留；未覆盖旧即时失败重采或quality条件机制。exactv1/正文单SF05358与本人注正确。**05358实际POST通过，可记TRAIN-GRPO真实I，释放本窄位。**

亲读Ch29:330–346的完整知识编辑语境/target分母前肩→336/338 Knowingly Wrong新增两段→dual-adapter完整后肩/原SF，并读2390本人Review note。S28的七facts sycophancy反侧真实落实，保其它persona非逐项稳定与服从措辞替代解释；belief proxy非真值/因果、强prior筛选、unknown新事实未验、IFEval退步与harmful-compliance不一致均近文。旧target-hit与双adapter机制未被覆盖。exactv1/正文单SF05287与本人注正确。**05287实际POST通过，可记TRAIN-SFT真实I，释放本窄位。**

限定Ch29/Ch33与本笔记`git diff --check`无输出；连同S30，root新路由三项的独立必要/actualgap/PRE/SAVE/actualPOST全部闭合，不授Daily全稿、全部模型/未来安全或实现复现。未要求作者行政重存已验正文。

## 04401 LiquidCP — 首次必要Source

`nov05_source_slice`按作者具名委派，保已校准6分；亲读[精确v1](https://arxiv.org/html/2611.04401v1) §3–7、A.1内存发布与A.2端到端评价受影响段。原件：[source-2611.04401v1.html](https://arxiv.org/html/2611.04401v1)。abs唯一v1提交Tue Nov3 06:39:49 UTC仅为版本身份，不替代作者官方Nov04新列表归属；现有notice无撤回/勘误/具名早正文信号，不作全球first断言。HTML网络浏览器入口一次报错，但curl已取真实完整v1，非必要证据受阻；未取代码、全附件或复现。

- **具体增量 §3–6：** 标准partial attention/LSE合并是合法组合基础，不把它冒充新数学。Transfer/Compute/Reduction显式任务仅在每个有效Q–KV interaction恰覆盖一次、partial与LSE正确发布且全部贡献合并时得到完整结果。MegaRing保细粒KV传输，按ready且未分派的逻辑KV连续区间动态合并compute，跨通信块/owner，claim后区间冻结；须等全KV ready才放行末尾不足阈值的残片。Backward不照搬多KV合并，因dK/dV寄存器压力仍一KV tile/task。BuddyRing在对齐、嵌套或不相交的power-of-two GPU组中联合选择每sequence CP degree/placement，以token与causal-attention双负载、short-sequence fragmentation排序；beam/greedy repair只找有限可行解，不是全局最优或任意batch均满足10%/5%容差。
- **解码分支及预测边界 §5：** MegaDCP共享队列先处理localchunk，历史任务等Q发布，partial/history reduction与余下attention重叠，最后仍等local/history/remote结果齐。critical-wave planner联合attention/history-reduction，不把Q传输、结果交换和final-reduce计入score，因此只是proxy；有bandwidth floor/launch cost、有限split搜索与10%预测门，不保证端到端最佳。无split/mixed为FIFO等不同条件，不能说所有场景使用同一优化器。
- **正确性必要处 §6/A.1：** ready不是收到地址即用：KV写完再发布committed-prefix；per-Q lock保护partial output/LSE合并，merged计数另记；backward TMA reduce-add完成后才system-scope发布、owner等所有预期贡献再转换。DCP写partial后发布flag，最后贡献者system-release远端ready、owner acquire再pull，final等具体完成。A.1还说明CAS acq-rel/物理索引插入→release prefix次序。只支持作者披露的producer/consumer条件；未独立证明任意取消/故障/并发launch安全，所读材料无单独数值误差/容差套件，不把代数合并或性能当数值验证。
- **评价合同 §7/A.2：** 单机8 H100 SXM 80GB、450GB/s每向NVLink。Ring为Q32/KV8/D128、5长文datasets各20batches、64/128/256K；DCP从300个offline Mooncake cache snapshots×2/4/8生成630decode-only/270mixed，16query tokens/request/iteration含15draft，prefill至4K，不等真实接受率下全服务。core计CP通信/归约与最慢rank，Ring报告40次mean/DCP60次median；通信CTA在{4,8,12,16}中逐config取优，host planning不计core。DCP baselines共享FA3/Q-allgather，SGLang通信FP32而vLLM/Mega为BF16，不能称全等精度。DCP主图Mega eager对Graph baselines并非全相同launch条件。
- **收益及直接反侧：** Hybrid Ring相对每配置最佳baseline几何均值forward/backward 1.23/1.18×，但backward仅14/15赢，PileCC256K hybrid比Magi慢8.8%，AllCP同类可至0.17×。同MegaRing kernel下Buddy placement对Megatron/Zeppelin有限100batch比较才较接近隔离placement因素。DCP core几何1.20×decode-only/1.35×mixed；critical-wave/ordering的额外增益仅1.00–1.03×decode、1.02–1.29×mixed，多数总收益不能归给planner。训练端到端实际是Qwen3-30B-A3B形状、随机weights/router、CP8/EP8的**单Transformer layer** F+B（1.08–1.16×），不是完整训练收敛。serving仍Qwen3-30B-A3B、TP8/EP8/DCP2，但预装历史KV、单token decode、303秒Mooncake、batchcap64/128、100warmup/1000measured；median每请求mean-TBT为0.99–1.10×，TTFT1.02–1.37×，非P95 SLO保证。DCP pack/planner p95<3ms已计此serving，不代表端到端p95；Buddy CPU可预计算不是免费。
- **长期窄命题/停止：** 通信块、attention任务与kernel边界可分离，但必须共同维护贡献覆盖、发布/归并依赖和placement双负载；分工改变不消灭通信/同步/计划成本，异构短序列或大batch可反退。原有固定Ring/vendor attention仍是必要fallback。未披露的完整能耗、峰值workspace、完整训练质量/生产SLO、独立多run CI为Not Disclosed，不补造。支持和关键反侧足够停止；作者仍须actualowner/gap、独立采用与SAVE后POST，不由此Source自行授Books I。

## 04222 GC-MoE — 首次必要Source / 正确性受影响处深入

同一Source角色亲读[精确v1](https://arxiv.org/html/2611.04222v1) §2–6/8及A Operator constraints；保已校准6分，跨rank/replay状态复用涉及正确性，故深入该受影响域，不读全代码/复现。原件：[source-2611.04222v1.html](https://arxiv.org/html/2611.04222v1)。abs唯一v1提交Tue Nov3 03:04:04 UTC只核身份，公开日沿作者本窗官方列表；现有notice无具名早正文/撤回纠错，不补全球first。

- **不是从无重叠变有重叠 §3–4：** baseline Mega MoE已按token-ring block overlap dispatch/GEMM，但每SM共享warp、寄存器/SMEM及全device sync域。新分支把同层role1 dispatch与role2 compute作为child CUDA Graph两个无依赖根，分别放communication/compute Green Context；role3 finalize依赖两根。B300默认request16经driver alignment实际20/128 SM，须读回balanced workqueue limit=1，否则不同context仍可串行；partition在graph lifetime静态，不是任意动态抢SM。仅compute≥32且偶数、dispatch≥2、总数正确才运行。SM90默认dispatch request4，与SM103路径不能混作同一硬件合同。
- **ring所有权 §4.3/A：** 无每expert独占tokenbuffer；logical block映射ring slot+generation，四信号l1_full/l1_empty/l2_full_mask/l2_empty。容量按Tmax×P×min(k,e) assignments和真实compute-SM/waves算最大inflight，不可按全device旧大小套用。dispatch先等旧generation消费者释放再覆写；最后token写入后release full_count，TMA producer acquire到BM×(gen+1)再发W1。W1 epilogue完成相应输出tile才置mask，W2 K128恰等所需两个W1 N128 bits，不能仅凭L1 ready读取L2。scheduler预发有限L1 waves、每成功claim L2再补L1，相关poolblock全部L1任务已发布才发其L2。其意义是受约束的producer/consumer交接，不是无同步执行。
- **撤除尾barrier的替代证明义务 §4.3/4.6：** perexpert receive counters按parity双缓冲；前置tag1仍须等各rank count/metadata可见（phase编码、arrival check、超时device trap），没有删除所有跨rank同步。role3依赖两graph roots完毕，先以system-release向每peer发布combine readiness，**包括零routed-token rank**；消费当前recv counters并校验dispatch_sms×P arrival，经grid sync翻parity/清ring。combine warps acquire peer-ready后才读BF16 partials、按topk slot用FP32累加再BF16输出；bookkeeping与combine并行，下一代counter写另一parity。初始发布、generation复用、完成后reset、release/acquire链共同替尾barrier，非双缓冲本身保证安全。workspace明确single-instance，复用它的calls须序列化；不授并发层/多stream共享或rank故障恢复正确性。默认3600s timeout是失败终止，不是容错进展证明。
- **精度/实现边界 §4.4–5/A：** routed FP8 activations×FP4 weights，B300原生mixed blockscale，H20用寄存器解码FP4→E4M3/WGMMA，scale/layout也不同；shared weights FP8。大部分Blackwell指令模式沿baseline，新K128 contiguous prepack与调度同时变，不能将全部收益归partition。weights预变换、caller量化/sharedscale staging、JIT及capture均不是免费；正文按配置JIT、锁编译身份/ABI/PTX rewrite fail-closed。I≤4096且128整倍、H为256整倍、topk+shared≤32、E≤2048/每rank≤512且E%P=0、P≤72等是静态bitmap/peer-table/layout硬约束，不授任意shape。只读论文实现说明，未核artifact可运行。
- **对照与费用 §6.1–4/8：** 8 H20或8 B300、NVLink symmetric memory、CUDA13.2/ptxas13.2.78/PyTorch2.11/CuTe4.8.1；baseline DeepGEMM2.8.2+fcad603，GC0.3.1/9bdb81f。H20 baseline是作者SM90参考移植而非公开原生同artifact；B300 shared为feature-matched fused，H20 shared baseline为routed+单独shared，不能合成同一fusion消融。GLM-5.2(H6144/I2048/E256/k8)仅B300；DS-V4.1-Flash(H5120/I2304/E384/k6)两平台，clamp10/fast-math、Tmax256，T/rank1至256。相同输入/容量/低精weight、CUDA Graph每window100replays、10warmup/30measured、window间flush L2/sync，先取rank window-median再最慢rank；平均是各点speedup算术均值，不是端到端用户均值或P95。
- **收益与关键反侧：** routed H20九点mean1.188×、peak1.296×，B300十八点mean1.106×；H20 largebatch256缩至1.029×。H20 fused shared对自身unfused仅6/9赢，32/64/128的0.985/0.985/0.973×明确反退；对Mega-unfused全赢并不能抹该反侧。B300 feature-matched shared十八点mean1.123×。§8明确**未做partition-size或overlap on/off控制**，唯一within-operator ablation为sharedfusion，故性能归因为组合路径而非硬件分域的独立因果。effective TFLOPS只计matmul；HBM working-set与NVLink payload bandwidth是解析字节模型，不是硬件计数器或全工作流流量下降。
- **数值证据 §6.5：** H20 routed 47cases×8rank、含边界/不对称/emptyrank，cos≥.97，processed-diff/repeat≤.002；GC/Mega mincos .9999998、repeat0，最大绝对/相对L2误差同envelope但**不逐bit相同**。shared另47cases cos≥.99，B30094cases/752rank checks全部finite并过相应阈值。reference为dequant packedweights的FP32 layer；不是模型任务质量、全部路由/输入域/长期graph并发证明。真实token routing distribution/skew覆盖、完整LLM吞吐/TTFT/TPOT/SLO、初始化摊销/能耗/峰值workspace、独立run置信区间未充分披露，记Not Disclosed。
- **停止/交接：** 支持的长期窄分支为decode小M下物理SM分域+分角色资源预算，但token ownership、generation/parity、发布链和序列化workspace决定正确性，partition可能损害prefill/较大M；保原单kernel及feature-matched分阶段fallback。必要支持/直接反侧足够停止，不自授actualowner/Books I；作者另做采用层。

## 04873 TIF — 首次必要Source

同一Source角色亲读[精确v1](https://arxiv.org/html/2611.04873v1) §3–5、A–B的数据/标签合同、C.1–4训练/输入配置、E.2–3 matched-replacement/target直接反侧、F.1 seed明细及G实机评价；保已校准6分，不读无关附件/代码或运行复现。原件：[source-2611.04873v1.html](https://arxiv.org/html/2611.04873v1)。abs唯一v1 Tue Nov3 13:26:53 UTC为提交身份，沿作者官方Nov04公告归属，现有notice无具名早正文/撤回纠错，不补全球first。

- **被改变的选择 §3/A：** 不是用imagined动作直接当真监督。每initial-state保Source（demo后续或saved-policy actions，部分历史源以重复末动作延长）+greedy+3sampled branches，均从相同场景起点**实际执行并固定records**；policy branches逐步读真实新观察产生动作，最多8控制命令/20Hz，提前终止保有效prefix。Cosmos-Predict2 2B再由初图/初始proprioception adapter/已记录动作生成imagined video。选择器只用imagined评分/诊断，最终BC取选中candidate对应**真实执行**的observation/action pairs；每state一trajectory，uniform先选segment再选valid timestep。不存在免费免执行替代，不能写成online imaginary闭环控制。
- **reward与audit对象 §3.2–3.3/B/C：** 执行feedback/state/contact/actionstats构造P/G/M/S/E五维连续标签，trainfit归一、.34/.67分级；utility用固定.35/.30/.20/.15权重再乘(.35+.65S)，progress/goal不high上限.666、safety-low上限.339，均是作者reference utility设计而非客观安全真值。冻结DINOv2-L、融合instruction/action，联合维度CE+0.5utility regression+0.1pairwise；utility由独立head预测，不是直接把预测维度代公式。固定reward后，在另一个matched-execution dataset学其error；约25K MLP读predictions/uncertainty/20video可读性诊断，不读source metadata或执行真值。positive定义须同时pred≥.58、actual≤.42、gap≥.20；该high-score mismatch与actual<Source是不同事件，AUROC不是安全覆盖或概率校准保证。
- **门与fallback §3.4/C.4：** 先固定最高pred-utility winner，再仅当advantage> .15且audit-risk≤.50接受，否则直接保Source，**不递补次优**。Source不是安全oracle；gate不是宣称所有replacement有益。更新仅OpenVLA attention/MLP LoRA actiontoken loss，部署policy独立执行，不用world/reward/auditor，因此无runtime安全盾或worldmodel在线SLO证据。
- **数据/预算 §4.1/A.1/C.4/F.1：** 四LIBERO suites共40tasks；component8000states×4=32000 execution/video pairs，natural1600×5，train/val/test800/400/400。按原source-trajectory provenance分组，natural val/test不与reward/auditor train同源，但natural train可共享reward train来源；offline排除初始化已成功16项，实际384states/1920candidates。每suite200trajectories、500updates/effectivebatch16，seeds7/11/23、每task50eval→2000episodes/seed，同eval初始条件；mean±sampleSD是三训练seeds，不是全部不同selection/benchmark置信区间。trajectory相同数/updates不等动作总数、token/GPU预算或offline制备等全费。
- **核心控制与反侧 §4.2–4.4/E/F：** 同candidatepool比较Scalar/2D/5D有小幅ranking增益；imagined补input由Top1 29.95→33.07%，recorded execution video达50.52%，保world预测–实际差。默认reward-only310replacement其中219worse，TIF111其中59worse，下降比例70.6→53.2%但**仍过半变差**，meanutility .4603→.4602近同，不能说全质量提高。offline固定111/同310rewardwinners、无margin时audit-risk58better/53worse/.4636优于advantage47/64/.4589；它与默认门111的52/59/.4602是**不同集合**，不得拼接。23/310高分mismatch的AUROC.77只支持该定义/人口。
- **下游与不同目标：** policy matched replacement是在训练348 margin-qualified proposals中，各suite57/61/54/58，230替换+570Source，set跨seed固定，不能用test111充训练预算。TIF76.25±.58% vsSource73.25±.68、advantage75.55±.50/logistic75.65±.52，全部3seeds同方向；但Goal82.73比Source83.73低1pp。Below-Source classifier offline只有50worse，优于high-mismatch的53，而后者utility/下游success较高；不同目标/幅度可改变排名，不能称audit所有可靠性指标最好。Allvalidsteps相比firstaction同时改善Source与TIF，不应只归给audit。
- **实机严格切片 §4.5/G：** JAKA S5三task×20pool×5实际执行=300records，评价每method60个选中结果；这里**直接评分recorded执行video**，非用world imagination预判未执行动作。task完成45→47/60、clean35→42/60，relocation完成16/20两法相同；clean由视频检查无collision/wrongextra-object/unnecessaryrecovery的有限合同。没有实机posttraining/部署闭环成功率、代表性总体安全、独立重复CI或预执行阻止碰撞证据。
- **费用/停止：** 所读C并未披露完整GPU/精度、worldmodel video生成耗时/分辨率/训练步预算、reward/auditor全训练超参、robot标注一致性、全链wallclock/能耗及新model/candidate分布迁移校准，记Not Disclosed，不将轻量25K auditor或同BC预算称全费下降。新分支是冻结imagined-evaluator的execution-calibrated mismatch audit与Source fallback，适用域漂移须重建执行校准；并非一般安全/最佳动作证明。支持和关键反侧足够，停止，未自授书位/采用层/I。

## 05023 HiLo-WAM — 首次必要Source

同一Source角色亲读[精确v1](https://arxiv.org/html/2611.05023v1) §3–5及A Training/Implementation Table4；保已校准5分。原件：[source-2611.05023v1.html](https://arxiv.org/html/2611.05023v1)。abs唯一v1 Tue Nov3 15:02:19 UTC为提交身份，公开归属沿作者官方本窗日列表；已有notice无具名更早body/撤回勘误信号，不补全球first。核心机制、评价与直接反侧足够，未取全附录/代码或复现。

- **具体机制 §3.1–3.4：** 在同一shared Video DiT内分别以同VAE独立编码sparse long-horizon历史/未来与dense local当前/未来，Action DiT另保modality参数；不是两个独立worldmodel、文本高层planner或已证语义subtaskmemory。Wan2.2-5B video/VAE+T5初始化，tokens按long/local/state/action分组，历史/当前与state为clean条件，仅future/action加noise。Long stream内部双向；local/action可读long历史/nearestfuture、local，action另读state/action，但**不能直接读farfuture，visual不读action**。因此不给任意action-conditioned counterfactual视频或因果动力学签字；far仍可经long内部近端混合间接影响，不能把direct mask说成彻底阻隔远期误差。
- **多noise与progressive inference §3.4–3.5：** 三stream独立采flowtime、flowmatching平方velocity误差，lossweights各1；支持不同噪声状态而非让train完全同时间。预算nH≤nL≤nA，visual先到预算停止/cache其features，action继续；joint时同时启动，早期交互、后期读已冻结visual表示。论文具体默认5/5/10，long/local可同时停止，不应写两者必严格先后。Dynamic skip在连续velocity cos超过阈值后复用近似若干次，省DiT调用不省所有scheduler步；action保10-step schedule不等仍运行10次Action DiT。γ和skip跨度/适用细则在所读A未披露，不能补造成可运行精确控制策略。这里cache为一次推理的feature reuse，不证跨控制步持久一致memory或异步安全。
- **评价合同 §4.1/A：** RoboTwin2.0共50tasks，各50clean+500randomized demos（2500+25000），每task clean/random各50trials；RoboDojo按official3500demos，仅八long-horizon tasks各50trials，baseline来自官方simulation leaderboard且排除部分闭源/大规模embodied-PT模型，不是所有模型同总训练预算rerun。Fourier GR-3另50小时teleoperation，同taskdata每model五epochs、三任务每task10trials，ID/OOD lighting/background/clutter切片；不外推全部机器人。A给240×320输入、32action horizon/32video chunk、action/video frequency ratio4、long历史/未来各8keyframes、stride4、14维action/state、zscore、LR1e-4 AdamW mixedprecision/gradclip1；不由ratio推实际物理秒数或实时Hz。训练GPU数/完整steps/batch/多seed独立重复CI/精度dtype/能耗与全费记Not Disclosed。
- **支持与关键反侧 §4.2–4.4：** RoboTwin clean/random93.87/93.52%（平均93.70）；RoboDojo progress17.43但完整success仅6.50%，并列StarVLA而非全面最高/解决长期任务。重要ablation90.58→93.22并非严格“无history→有history”：93.22仍保long内部历史→nearestfuture间接通路，只mask local/action直接读history；放开direct再至93.70。移除local仅降到93.52（.18pp），无CI不可宣称每stream普遍大幅/统计显著必要。attention maps/定性video支持解释线索，不是因果中介证明。同token数stride1/4/8为92.3/93.7/92.8%，扩大coverage会丢resolution，非越长越好。
- **速度与真实反应边界 §4.5–4.6：** 单RTX PRO5000，prompt只startup编码/cache；计一次action-chunk steady-state call主要VAE+VideoDiT+ActionDiT，不包括每次新prompt编码与完整sensor/network/robot动作闭环。自己full10/10顺序denoise baseline1114.46ms/SR93.54，partial5/5 723.65/93.62，joint619.85/93.70，skip380.02/93.70，2.93×是对该自有baseline，非所有WAM或matched total-resource serving胜率。未给计时样本/尾分位/deadline misses；低calllatency不授权实时安全/控制率。实机ID score6.9/success33%，OOD6.0/30%，每task10trials/有限milestones，仍多数未完整成功，不能照作者robustness措辞签普遍可靠。
- **边界/停止：** 所读§5明确受video语义/预测能力限制，显式subtask decomposition/progress estimation/reasoning仍挑战。可保的窄分支是不同时间尺度任务演变/局部动力学分责，以及冻结上游visual允许预算化joint-denoise；代价为双visual compute、稀疏信息损失和近似skip误差，保完整denoise、原local WAM与真实反馈fallback。支持与反侧够停，仅Source完成，不自领actualowner/gap、PRE/POST或Books I。

## S32 — 04401 actualowner / 最小完整稿 / 采用层PRE

按root后到唯一非writer采用路由，已与作者握手，其未读这四owner、全部旧位已释放；本角色重新完整加载当前Books任务上下文/ROADMAP与本日合同，复用有效Source，不第三Methods。实际读Ch36开篇、738–849相应CP/FlashCP、linear backward、多环、pool/CAD与nested SP论证，Ch37 TP开篇/150–305含CP边界及Ch35开篇交接。**唯一owner为TRAIN-DISTRIBUTED-TRAINING Ch36，不是仅有概念边界的Ch37。** FlashCP已承载token/attention双负载与短doc保local，nested SP已承载嵌套组，不能再以这两点虚报缺口。真正缺的是CP同一算子内Transfer/Compute/Reduction任务边界与通信block独立、ready区间动态claim后冻结和贡献合并完成条件；只采此训练CP差额。DCP planner/服务数字留报告，不在本次重复Ch44/49机制。

精准窄位：Ch36完整FlashCP段及其SF2606-08476后、以“长序列切到多个rank后，跨边界对象也不一定是完整KV”开头的linear-Attention完整段前，现760/762间。保两肩原文，新增以下完整两段，单正文SF04401：

> 通信分块也不必同时规定Attention的计算任务大小。保留细粒度KV搬运后，可把已经完整写入、尚未分派的连续逻辑KV区间合成一个compute任务，跨越通信块或数据owner；任务领取时冻结区间，后到数据留给后续任务。每个Q–KV交互仍须恰好覆盖一次，局部输出要连同softmax归一统计合并，目标只在全部贡献齐备后完成；“已收到地址”不等数据可消费。[LiquidCP的受限训练分支](https://arxiv.org/html/2611.04401v1)以提交后的ready前缀、partial合并锁与独立完成计数维持这条依赖链，改变的是任务与通信边界，不是把局部Attention直接平均或取消同步。
>
> 更大任务能摊薄调度，却须等待更多输入并占用更多资源；该分支的backward就因dK/dV寄存器压力保留一KV tile的任务粒度，不能直接照搬前向合并。Placement仍要兼顾token容量、Attention工作和短序列碎片，规划、锁、partial归并及梯度发布均付费。单机八H100的长文对照仍有backward反退，完整层计时也不等全训练收敛；代数可组合更不能替数值与梯度回归。就绪窗口不足、顺序或净费用失配时，保留固定Ring/PerDoc分块与原已验同步，不由细粒搬运或较高局部吞吐批准任意拓扑的训练加速。<!-- source-family:SF-2026-ARXIV-2611-04401 -->

本人已按既成primary关键命题和两肩逐句核此完整稿，**该稿PRE通过**；作者实际读两肩并接受后可直接窄SAVE/selfread→本角色actualPOST，不另等root技术批准。本人末注应保exactv1 §3–7/A.1/A.2、原6分、scope仅训练CP任务边界，记录非全局最优/无单独数值套件/性能反退/单layer非收敛及全费用、未核实现。未保存不授I。

## S33 — 04222 actualowner / 最小完整稿 / 采用层PRE

同一非writer实际读Ch49开篇、350–366的依赖编译/动态SM角色/后继chiplet-locality，988–1010的TMA与原子发布/phase复用，1058–1077的grouped-MoE/dispatch配置论证，及Ch48/50开篇交接。已有动态通信/计算分工、ring/task概念和一般parity反例，不可声称全部空白；尚缺**静态GreenContext物理SM隔离与独立workqueue/资源预算，并以graph分角色和replay-aware跨rank完成链代替尾barrier**的具体decode分支。唯一owner `INFER-TENSORRT-LLM` Ch49，非Ch63平台allocation或Ch36通用collective。

精准窄位：Ch49以“常驻任务领取还留下一个资源问题”开头的两完整动态角色段（SF2609-21483）后、以“Per-SM queue 的局部性还取决于哪些 SM 实际共享缓存”开头的完整段前，现359/361间。只新增以下完整两段，保旧动态分支/后肩，单正文SF04222：

> 固定通信与计算比例也不一定总吃亏：decode的小M GEMM主要受权重流式读取与issue限制时，可让少量SM专做通信、其余专做计算，避免每个SM都为dispatch warps预留寄存器与shared memory。[GC-MoE的受限decode实现](https://arxiv.org/html/2611.04222v1)在Blackwell路径以两个Green Context承载独立资源预算，driver对齐后的SM分区与独立balanced workqueue共同支持并发，而非普通stream自动隔离。Child graph的dispatch与compute是无依赖边的两个根，finalize等两者结束；两根间仍由token-ring block的generation/full-empty交接，W2还须等对应W1输出tile完成，不是依赖边画少了就允许提前读数据。
>
> 省去replay末尾的跨rank barrier，也须给出工作区复用的替代顺序：receive counters按parity双缓冲，前置count同步仍保留，finalize在本rank计算完成后system-release发布ready，接收方acquire后才读partial；零token rank同样参与发布。旧generation消费者释放后才覆写ring，reset/翻代与下一次publish要相容，共享同一single-instance workspace的调用仍须序列化。这用持久计数、额外buffer与固定partition换较短尾部，不是无同步或任意并发安全。作者低精decode层对照未隔离partition大小/overlap因素，且混合了weight预打包与架构专用路径；较大M会损失计算资源，shared融合也有局部反退。计入初始化、量化/布局制备、完整dispatch/GEMM/combine与数值/任务回归；硬件、shape、状态顺序或净收益不合时，保原单kernel、普通分阶段路径与较粗同步，不从层median或解析带宽批准端到端SLO。<!-- source-family:SF-2026-ARXIV-2611-04222 -->

已按Source中准确性受影响必要域/直接反侧与旧肩逐句核清，**此完整稿PRE通过**。作者实际读肩接受后可直接窄SAVE/selfread→本角色actualPOST，无root第三Gate。本人末注保exactv1 §2–6/8/A、原6分/正确性域深入，SM103与SM90条件、single-instance、generation/parity/zero-rank、无partition消融/H20 port/数值套件非模型质量及费用；未核实现复现，未保存不授I。

## S34 — 04873 actualowner / 最小完整稿 / 采用层PRE

同一非writer实际读Ch26开篇/995–1021的真实outcome RL、flow ratio、VLA-RFT→AtomicRL完整邻接与online proxy/grounded-residual分工；Ch25开篇及758–785的imagined训练/离线偏好，Ch27开篇交接。已有imagined reward偏差与离线偏好成本，不以这些泛原则虚报gap。未承载的是**固定imagined evaluator的execution-mismatch auditor→有margin/Source fallback的真实trajectory选择→BC**，不是重训worldmodel或给online policy残差。唯一owner `MULTIMODAL-EMBODIED-VLA` Ch26，Ch25只保预测真值边界、Ch27只保通用数据权重。

精准位：Ch26完整VLA-RFT单段及SF2510-00406后→“终局信用之外，critic-based 后训练还可用有噪声的原子阶段标签限制 trace 传播”完整AtomicRL段前，现1007/1009间。保原双肩；以下完整两段、单正文SF04873：

> 想象评分也可以先选择行为克隆的数据，而不直接充当在线policy的reward。对同一起点的Source与备选动作，离线保存各自实际执行记录，再用同一初态和动作生成imagined video；以matched execution的进展、目标、操作质量及安全/稳定proxy训练reward，冻结它后另学“高预测分、低执行效用且差额较大”的mismatch auditor。选择时先固定最高预测效用的candidate，只有相对Source的预测优势与audit门都通过才替换，否则直接保Source、不递补次优；BC消费被选中的真实observation–action pairs，而不是生成视频里的伪动作。[TIF的受限对照](https://arxiv.org/html/2611.04873v1)支持这份离线选择接口，部署动作生成不需运行world model或auditor。
>
> Mismatch不是“比Source差”的同义词，risk score也不是真实安全概率。固定替换数的比较支持audit带来额外排序信息，但默认门下仍有过半替换的执行utility低于Source，有限下游平均收益也伴Goal任务反退；换一个训练目标还可能减少Worse数量，却不取得最高utility或最终成功率。应分报mismatch判别、全state含fallback的效用、替换人口与完整policy任务，不能拼接默认门和固定数量控制的不同集合。所有候选真实执行/reset、imagined生成、标签/reward/auditor与BC及独立回归均付费，同trajectory数/更新不等全费匹配；实机记录视频的选择实验不证明想象能预先拦截碰撞。模型或候选分布改变时重核执行校准，支持不足或净质量失败时保真实Source/经核示教和较窄更新，动作仍由独立controller与真实反馈验收。<!-- source-family:SF-2026-ARXIV-2611-04873 -->

本角色按Source既成核心、matched controls和关键反证及现两肩逐句核稿，**以上完整稿PRE通过**。作者实际读双肩接受后可窄SAVE/selfread→本角色actualPOST。本人末注保exactv1 §3–5/A–C/E2–3/F1/G、原6分；default111与fixed111不同集合、train230/570、三seed/Goal反退、safety proxy/recorded robotvideo切片与全费用/ND；未核实现/复现。未SAVE不授I，无root重复技术批准。

## S35 — 05023 actualowner / 最小完整稿 / 采用层PRE

同一非writer实际读Ch26:1127–1182的future condition→PearlVLA→不同单向/partial-goal/MotuBrain及WAM时序依赖完整论证，401–423的独立action/future时钟与既成516附近sensor多速率分工；Ch25/27开篇与Ch25多尺度/想象消费者交接已读。**否定“progressive early-stop/cache尚未覆盖”的过宽gap**：MotuBrain已完整承载joint-prefix/frozen-future/action-suffix，DUST已有独立noise时钟，sensor多速率已有历史刷新。真正缺的是同一Video DiT内**sparse long历史/近远未来与dense local未来分成不同representation，action/local只直接读long历史/near、不直读far**的控制条件。唯一owner `MULTIMODAL-EMBODIED-VLA` Ch26；只采该时间覆盖–分辨率及direct/indirect依赖差额，progressive成本复用前肩，不再重新推导cache。

精准位：Ch26完整MotuBrain单段/SF2604-27792后→以“一项受限 WAM 对照中，强视觉内容扰动几乎不改变 action”开头的完整时序依赖段及其SF2609-24048前，现1171/1173间。保前后完整原段。新增以下完整两段、单正文SF05023：

> 上游视觉条件还可按时间覆盖与分辨率分责，而不只让同一条未来少算几步：稀疏的long-horizon历史/未来与稠密的local视觉序列分别经同一video VAE编码，再由共享Video DiT建模，动作保持自己的生成支路。Long stream内部双向读取，local/action只直接读long历史与最近未来，不直接读far future；远期信息仍能经long内部混合间接传入，因此这不是远期误差的硬隔离。[HiLo-WAM的受限分支](https://arxiv.org/html/2611.05023v1)让visual不反读action，可复用前述上游冻结接口，但不能据此声称视频识别了不同动作的因果后果，或稀疏历史已成为完整任务状态。
>
> 时间跨度也不是越大越好：同visual-token数下扩大stride能多覆盖历史，却会漏细粒交互，所测更大stride就有反退。屏蔽local/action直接读取历史的消融仍保留long内部历史到近未来的间接通路，不能叫“去掉全部history”；local分支的微小平均差额也不证明普遍必要。多流训练、编码/预测与缓存、近似skip及完整动作闭环均付费；长任务progress增加仍可伴很低的完整成功率，缓存prompt后的单chunk计时也不是控制Hz或安全deadline。时域、预测支持或预算失配时，保较完整/较短future、原local WAM或direct policy，并以真实重观测和独立controller决定实际执行，不由更长想象或较低平均latency批准物理行动。<!-- source-family:SF-2026-ARXIV-2611-05023 -->

本人按既成Source §3–5/A及两肩逐句核完整稿，**该最小稿PRE通过**；作者实际读两肩接受后可直接窄SAVE/selfread→本角色actualPOST，不需root第三Gate。本人注保exactv1/原5分、gap仅dual temporal representation而非首次cache，far非完全隔离/ablation仍间接history、stride8反退/.18pp无CI、RoboDojo6.5%/实机30–33%切片、RTX PRO5000 cachedprompt单chunk自baseline与ND全费；未核实现复现，未SAVE不授I。已与另一reader握手，其Ch26 05249后窄位不冲突，无整章锁。

## S36 — 04401 / 04222 actualPOST通过

同一非Report/Books writer亲读作者SAVE后Ch36:758–772的完整FlashCP前肩→762/764 LiquidCP两新增→完整linear-Attention后肩/原SF，并读2663本人Review note。S32仅采任务/通信边界差额真实落实，未再把双负载/nested group归为缺口；ready claim冻结、Q–KV恰覆盖/归一归并、backward资源约束与数值/梯度和单layer反侧均近文。exactv1、单正文SF04401和本人注正确，限定Ch36diffcheck无输出。**04401实际POST通过，可记TRAIN-DISTRIBUTED-TRAINING真实I，释放该窄位。**

亲读Ch49:357–371的完整动态SM角色两前肩→361/363 GC-MoE两新增→chiplet/Fleet两完整后肩/原SF，并读4174本人Review note。静态GreenContext/workqueue和graph分角色形成与旧动态分工的共存分支，generation/full-empty/W1→W2、system发布/零token rank/parity和single-instance序列化真实保留；无partition因果消融、shared融合局部反退、全费与非SLO边界近文。exactv1、单正文SF04222与本人注正确，限定Ch49diffcheck无输出。**04222实际POST通过，可记INFER-TENSORRT-LLM真实I，释放该窄位。**

不要求作者行政重存已验正文，不授其他两项或Daily完成；04873/05023仍等待其真实SAVE后另作实际POST。

## S37 — 04873 actualPOST通过 / 05023一处读取集合消歧

同一非writer亲读SAVE后Ch26:1007–1015的完整VLA-RFT前肩→1009/1011 TIF两完整新增→AtomicRL完整后肩/原SF，并读4569本人Review note。固定reward-error audit/Source fallback/真实trajectory BC差额真实落实；mismatch非Below-Source、默认仍过半worse、matched不同集合、Goal反退、全候选执行费与recorded-robotvideo边界近文，未覆盖旧RL/critic责任。exactv1、单正文SF04873及本人注正确；限定Ch26diffcheck无输出。**04873实际POST通过，可记MULTIMODAL-EMBODIED-VLA真实I，释放该窄位。**

亦实际读1173–1192，完整MotuBrain前肩→1177/1179 HiLo-WAM两新增→时序依赖完整后肩/原SF，并读4571本人注。VAE/sharedDiT措辞已正确保存、关键反侧齐；但本角色原稿的一句“local/action只直接读long历史与最近未来”应明确“只”限于long stream内部，避免读成local/action不读取自身local/state/action tokens。**唯一窄修：** 改为“Long stream内部双向读取；从long stream中，local/action只直接读取历史与最近未来，不直接读取far future”。其余完整两段、双肩/marker/本人注无需改，不重Methods或另取PRE。作者按此同次原义消歧SAVE/selfread后，本角色实际读回该完整段再关闭05023 POST；此时未提前授05023 I。

## S38 — 05023 actualPOST通过 / 本四项采用闭合

作者依S37窄修后，同一非writer实际读回Ch26:1175–1190的完整MotuBrain前肩→1177/1179两新增→完整时序依赖后肩/原SF，并再次定位4571本人Review note。读取集合已明确限定“从long stream中”，未错误排除local/action自身通路；VAE分别编码/sharedDiT建模、far的间接影响、非完整任务状态、stride/消融/少量差额、全费与chunk非控制deadline均保留，旧cache和时序依赖正文未被改写。exactv1、正文单SF05023与本人注正确，限定Ch26/本笔记diffcheck无输出。**05023 actualPOST通过，可记MULTIMODAL-EMBODIED-VLA真实I，释放本窄位。**

连同S36与S37，root本轮四项04401/04222/04873/05023已逐项完成真实actualowner/gap、最小完整稿采用核查、作者接受SAVE/selfread及唯一非writer实际POST；本角色只写本笔记/raw，Books均由作者保存，无新来源扫描/第三Methods/行政重存，不授整日Daily完成。

## S39 — 05279 Möbius首次必要Source

root续本日普通队列、作者确认无人开必要后，`nov05_source_slice` sole亲读[精确v1](https://arxiv.org/html/2611.05279v1) §3–5、A接口/配置/采样与费用、B.1评价合同及C.4直接反侧；原件[source-2611.05279v1.html](https://arxiv.org/html/2611.05279v1)。保已校准2+1+2=5。abs唯一v1 Tue Nov3 17:59:16 UTC仅提交身份，沿本日已核官方日列表归属；comments只project链接，无具名更早body/撤回纠错，未扫描所有可能渠道或后版本。未核代码/图像素/复现。

- **§3/A接口：** 不是一个共享weight的任意motion LLM。主接口HY201/30FPS，每帧一position、trainstats归一、projector/head；text/boundary/clean motion走understanding params，noisy targets走generation params，norm/QKV/FFN分角色但层内shared attention。Text causal、同motion序列双向；目标span总在末尾、长度先给。第一阶段caption CE并混纯text replay，第二阶段由understanding复制generation后冻结前者，仅训generation/interfaces。Eq4预测clean endpoint，不直接预测velocity；Euler再用(endpoint−Xt)/(1−t)推进，50步/CFG3、cond/null各自KV cache，context不看noisy targets才可复用。Observed frames只在conditioning，不在每步把生成位置硬pin回原值，因此不保证已知帧零误差。
- **§4.4/Table4关键控制：** ablation统一Qwen3-0.6B/HumanML3D/MS272表示，区别主接口HY201，不能把201与272视作同一测量。Modality同motion params做clean/noisy时M2T R@1 .5675→.0328暴露角色干扰；role+staged支持有限修复，但冻结/copy/staging一起定义配方。VQ对照还换Dense routing，不隔离纯codec。VAE role的T2M R@1 .8251/MMD13.8139反优Frame .8207/14.0269，Frame FID4.8772优VAE5.9970；不说无codec所有生成指标更好。Joint目标损理解、仅最后层conditioning/随机gen初始化损部分生成，只支持该有限配置的design choice，非通用必要定理。
- **主评价及尺度混杂：** T2M 4042选caption testcases、MS272 evaluator/32候选retrieval；M2T 4400cases=3969full+431subclips、三reference captions、TM2T/32候选。0.6B motiondata只HumanML3D不等没有语言预训/replay；1.7B另加内部1700小时，且实际总参数1.047B/3.148B，不能从backbone名称推同规模或纯scale因果。MotionFix编辑variant另加pairs，补全为另外multi-task20k checkpoint，不把所有结果并成单checkpoint或zero-shot任务扩展。
- **C.4强反侧：** multitask T2M R@1 .8209→.8056、FID6.1291→6.6746，M2T相同只与冻结understanding的该路径一致，不证明所有language reasoning保留。Prediction/inbetween conditioned-frame preservation分别有HY-Motion/Kimodo更好，0.6B/1.7B的MPJPE/FID互有优劣；无同训练seed CI，不宣称全部指标SOTA/多任务零代价。单人motion，手指/多本体retarget/机器人部署为futurework，不是可执行robot动作。
- **费用与停止 A：** 1.7B训练20kM2T+200kgen、16GPU FSDP/BF16、65536token/GPU，硬件型号/总墙时/完整0.6B训练预算ND。A.5固定前八inputs150frames、2warmup/5timed、单GPU BF16，含context+generation但排loading/I/O/转换/平滑/render，GPU型号未给；batch1 T2M约4.99/5.07s每5秒clip不是实时控制SLO。双参数/每帧tokens、纯text和motion监督、CFG双pass及完整转换均付费。主机制/反侧够停，下一采用只核真实owner差额，不由5分自动I。

## S40 — 05279 actualowner / 最小完整稿 / 采用层PRE

已加载当前Books完整上下文/ROADMAP；实际读Ch24开篇、2521–2563 clean/noisy/TwoTower分工、2707–2777统一生成及两分支/teacher消费；Ch23开篇/1089–1105 codec责任与Ch25开篇交接。旧文已有clean/noisy分参数、冻结AR理解专家和shared attention，所以不虚报这些通用缺口。尚缺同一motion模态在clean observation/noisy target两角色不能混用同一参数的**直接collapse反证**，以及无motion codec仍须保连续frame/head/sampler与条件帧非硬pin的分工。唯一owner `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，不把单人motion生成塞Ch26控制。

窄位：完整纯AR复制生成expert段及SF2510-01546后、“理解能力可以监督生成表示，但不能兼任生成真值”标题前；现2760/2762间。保两肩/标题。以下完整两段已按primary和前后文核清，**PRE通过**：

> 同一物理模态也不一定应共用同一条参数路径：已观察的clean motion用于理解条件，待去噪的target motion承担生成，两者虽然都是关节序列，数值分布与计算责任并不相同。一个[受限motion–language分支](https://arxiv.org/html/2611.05279v1)以连续逐帧features直接接projector/head，不经motion VAE或离散码本；文字与clean motion走理解参数，noisy motion走生成参数，层内仍shared attention，文字保持causal、同一motion序列内部双向。先学motion理解，再复制并冻结其参数、训练生成路径；所测直接按motion模态共用参数会损害理解，支持按计算角色分流，而不是证明多套参数或该课程对所有模态都必要。
>
> 去掉codec也没有去掉表示与采样成本：逐帧长度、归一/坐标、两套参数、clean-endpoint预测及多步CFG都须保留。VAE对照仍在部分生成指标更强，扩展编辑/补全训练也有T2M反退；已知帧只作condition而不逐步硬pin，不等输出原帧零误差。应分别验理解、生成、conditioned-frame保持和全部训练/推理费，不把较低FID或冻结标签签成完整语言能力保持、未见任务迁移或机器人执行许可。角色/表示或净质量失配时，保独立motion codec/generator、原理解路径与较窄任务集合。<!-- source-family:SF-2026-ARXIV-2611-05279 -->

作者实际读当前双肩接受后可窄SAVE/selfread→本角色actualPOST；本人注保exactv1 §3–5/A/B1/C4、原5分、role反证/codec非单因素、HY201与ablationMS272、actualtotalparams/尺度数据混杂、multi-task和条件帧反侧/全费/ND，无实现复现。未SAVE不授I，不另等root技术批准。

## S41 — 05280 YANAMI首次必要Source

sole角色亲读[精确v1](https://arxiv.org/html/2611.05280v1) §3–5、A.5标注构造、B全部评价合同、C训练配置/D.4条件gap表/G限制。复用root R15已独核all-model同一DSU正确pair集合准入决定，不把它重算为首次全必要；本次补完机制、对照/评价与反侧。原件复用作者既存[html-2611.05280v1.raw](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261105/html-2611.05280v1.raw)，未改其原文件或另抓重复raw。保1+2+2=5。abs唯一v1 Tue Nov3 17:59:36 UTC仅提交身份，沿已核本窗官方公告；project-only comments无具名更早正文/纠错撤回，不补全球first。

- **具体测量 §3/B：** 400dialogues四scenario各100；1600 DSU题覆盖reference/context/constraint/correction四类，8467visual atomic checks由LLM提议、每sample三STEM annotators核完整对话/visual/QA/criteria并修正。理解题按reference全部语义正确才记1，生成SC按独立property的全部required conditions可见满足才记1，VQ另0–10。不是读出内部state真值、直接动力学仿真或执行安全。train402639dialogues/2047236images/2643291turns，sourceassets重组+模型生成修复；train/bench SHA256无exact图重复只排字节重复，不能排所有语义/预训污染。
- **GT/Self合同 B.4–5：** 主评GT-History在每target turn保原text/user references，把早先assistant图换GT，target本身不入context，隔开视觉自产误差；Self-History才回填该model先前生成图、text不变，只选多于一次generation的dialogues。first-v-last也在该资格与GT条件，不能说差额已独立识别纯turn-length因果。模型输入接口有nativeinterleaved/front/grid/Janus生成不读referenceimages，采样steps/CFG与native输出分辨率亦不同；同dialogues不是同信息/算力或架构因果控制。
- **B.6/D.4决定性条件分母：** 对constraint/correction分别保所有九UMM的DSU均满分、各model均有aligned visualchecks的同dialogue–capability pairs；78/71共同答对项再按对齐资格收为77/66。每pair先平均binary checks、再均权dialogue、两capability macro平均，gap=1−该条件realization score；不是全1600 DSU/全部8467checks的通过率，也不按各model自己正确子集比较。换参评model/QA/对齐就可能变eligibility，须保存集合，空集不补0。BAGEL original gap .5795→fine-tuned .3714，仍非零；该条件反证只能说probe答对不保证visual兑现，非证“内部知道但故意画错”或定位哪层。
- **计分/结果反侧：** UMM overall使用DSU/SC/VQ .4/.4/.2，无理解接口用SC/VQ .6/.4，故跨组overall非同estimand。GT→Self BAGEL/Qwen-Edit有限多gen子集降5.16/3.77（作者百分比口径，不升全对话风险）；正文DSU95.69仍不保证生成。BAGEL FT MME-P1647.9→1616.9、GenEval singleobj1→.99/color.82→.81、editingtext7.16→7.11有反退，“保general能力”只限少量proxy。6.52→7.19 editing为相对10.28%，65.02→78.25 overall为13.23分，GenEval.73→.75为.02，勿同当百分比或全部分布改善。只一个BAGEL FT，无matched额外数据/训练预算因果对照。
- **judge/费用 §4.3/B.5/C：** Qwen3.8-Flash-Next temp0/no-reasoning；三model各100instance、四专家评分PCC>.8及另一VLM高相关，只支持该评分slice相关，不等所有binarychecks正确、无共享bias或跨域安全。seed42/sampleID deterministic，greedy≤512text、BAGEL50steps/CFG4/1.5；闭源详细sampler未披。C为6A800或16A10080G资源、launch单node6process/FSDP、冻结VAE但LLM/ViT可训，1e-5、warmup100、12288expected/16384max tokens；未清楚完整step/总GPUh、精确dtype、独立重复CI/全API与人审费用，记ND。benchmark所称WorldModeling是受控视觉state realization，不证物理闭环。
- 支持/关键反侧足够停止，不扫全verbatim prompts/全部结果附件，不核代码或复现。长期增量是common-correct support上的理解/兑现条件测量与GT/Self历史隔离，而非dataset规模或榜单。下一只核唯一owner真实gap，不自动I。

## S42 — 05280 actualowner / 最小完整稿 / 采用层PRE

实际读Ch66开篇及79–91的多轮stateful gold/不同人口、1008–1043的comparison/consumer→XTC理解生成配对→behavior forecasting完整论证，Ch65/67开篇交接；Ch24生成条件/commit现有段复用本轮实际读。**唯一owner为PLATFORM-EVALUATION-SYSTEM Ch66。** XTC已承载同fact理解/生成分报、匹配与coverage，不重这份泛原则；未承载的是多轮constraint/correction的all-model共同正确support、pair→dialogue macro分母与GT-v-Self隔离的条件解释。只补此测量合同，不把数据集训练或所谓world状态复制入Ch25。

精准窄位：Ch66完整XTC两段及独立SF2604-25072后、“行为预测是独立 Evaluation Task，不是解释的副产品”标题前，现1027/1029间。保原两肩/标题。以下完整两段按primary及现文核清，**PRE通过**：

> 多轮图文还可把“读懂当前有效约束”与“在图里兑现它”做条件配对，而不只比较两侧总分：先对同一dialogue–capability绑定理解题与visual atomic checks，再固定所有参评模型都答对且都有对齐check的共同子集，先在每pair内平均、再均权dialogue。一个[受限stateful多模态测量](https://arxiv.org/html/2611.05280v1)在这样的constraint/correction子集仍发现非零realization gap，说明probe答对不保证生成兑现；它不是内部state真值、全体任务错误率，也不定位是哪层没用上约束。参评模型或对齐规则变化会改变共同资格，须保留原集合、覆盖与全量两侧分项，不能换成各model自己的容易子集。
>
> 历史也应设成不同评价条件：GT-History用正确旧图、保原文字与用户reference，只测给定历史下的使用；Self-History再把模型自产旧图回填，另测累积误差。只含多次生成的子集、first/last人口和输入组织要分别声明，差额不等纯记忆长度或内部更新机制的因果。Atomic state consistency与观感质量另报，不同能力接口使用不同权重的overall也不宜直接横排。题目/原子标签、人审、完整历史生成与judge调用都付费；judge相关性不代逐check真实性，理解或支持无法可靠对齐时保分开的理解/生成测量与人工抽核，不由更高总分批准连续状态可靠或真实物理行动。<!-- source-family:SF-2026-ARXIV-2611-05280 -->

作者实际读双肩接受后可直接窄SAVE/selfread→本角色actualPOST；本人注保exactv1 §3–5/A5/B/C/D4/G、原5分/R15准入层复用、77/66共享条件人口/非总体、GT-v-Self/输入接口混杂、不同overall权重、少量FT反退/judge相关非真值/ND全费，无实现复现。未保存不授I，无root第三Gate。

## S43 — 05158 PROVE首次必要Source

sole Source角色亲读[精确v1](https://arxiv.org/html/2611.05158v1) §3–5、A.1/3/4配置reward/全费、B角色与loop controls、C独立审计/轨迹/三seed、D.2–3课程反侧、E正例质量、F typed editor/奖励定义。原件[source-2611.05158v1.html](https://arxiv.org/html/2611.05158v1)，保已校准2+1+2=5；abs唯一v1 Tue Nov3 16:31:34 UTC仅版本身份，沿本日官方日列表。无comments/具名更早body或撤回纠错信号，不追全版本/所有渠道，不取代码/图像素/复现。

- **§3/F真实闭环：** 三role同一Qwen3.5-2B/shared params，不是三独立models。正image-caption→mutator typed(edit_type,target_text,replacement)→deterministic single-span replace→第一次verifier decision+feedback→repairer生成完整最小修正caption→同verifier再判。四type object/attribute/count/relation，唯一targetspan/非空/changed/type可解析才有效；invalid罚-.3但不构成负例。字串合法并不保证真实视觉mismatch，更不能视作形式grounding oracle。
- **reward/更新：** mutator奖励first未拒绝与修后仍拒绝，另罚edit width；repairer奖励accepted/decision flip并罚token编辑距离。Flip包括两个方向，不独立证明修复正确；reward始终是当前shared verifier的可错判断。仅M/R轨迹reward经DrGRPO mean-centered/no-std normalization更新sharedθ，因参数共享也改变测试verifier，不是直接监督每个judge判断真值。Role prompt/context与oldpolicy比率身份须保持，打印目标是maximize surrogate/负值minimize，不将公式或clip授无偏/稳定证明。n3二值组方差最大同时在1/3与2/3，图只画lower reference；不是population1/2或最佳真实accuracy。
- **可比控制 §4/B：** 48k同sourcepairs/5kval、同initialization与target optimizer budget比较固定typed negatives、外部teacher offline distill、自标无repair，以及noRepair/noFeedback/frozeninternal/sharedadapters/frozenexternalonline。PROVE core/broader86.85/61.03 vsbase83.22/58.77；外部distill86.29/60.72，frozenexternalonline86.07/60.54是**不同对照**。GRPO替DrGRPO只降.43/.32，不能把loop收益都归优化器。full loop较好是该组合/数据证据，非所有selfplay或无teacher普胜；跨论文backbone/预算/coverage不等只contextual。
- **独立正确性与直接反侧 C/E：** 外部labels不进训练/reward/mutation/val/选模，fixedset accuracy75.8→83.6，完整真实mismatch/诊断/faithfulminimalrepair/finaljudgment四项全对40.8→64.2%，仍35.8%非全valid，validtyped perturbations也只92.1%。正caption pool audit90.1%fullfaithful/8.2%minor或ambiguity/1.7%materialmismatch，过滤再训有小增益，不说起点全部known-correct。审计样本量/labeler来源、完整置信区间ND，不把“external”升为第三方复现。六checkpoint internalpass相关.925/.902非因果或显著性；broader在step600还低于450。
- **能力/课程边界 C.3/D：** 三独立Qwen2B run core86.73±.27为trainrun SD而非itemCI；ViVerBench−2.04、MMMU−.39、MathVista−.86，POPE近不变，主表bestval单run不能等全部旧能力保留。leaveoneout三reportedaxes只保full增益48–52%，没测所有unseen类型；1/2edit混合broader略增但core/repair降，全twoedit repair48.6%，不能无限难化。VQA/grounding任务扩展未验，同源judge可持续感知错觉，type支持会饱和。
- **全费 A.4：** 8A100/BF16，n3/globalbatch48，LR5e-7/KL.005/clipeps .20/.22，prompt/response4096/1024、temp.7/topP.8/topK20，bestval throughstep750。参考四call loop11h/88GPUh、1126 generatedtokens/source；fixedneg全48GPUh/46tokens，externaldistill全72.9GPUh/214tokens，targetoptimization同预算**非GPUh同预算或更便宜**。完整独立seeds/time/峰值workspace与能耗未披ND，已有硬件/时长不泛化所有backbones。必要支持/反侧够停，长期差额是typed perturb/repair与shared evolving verifier耦合而非一般GRPO新推导。

## S44 — 05158 actualowner / 最小完整稿 / 采用层PRE

实际读Ch33:2569–2612的selfplay总分工、LSP共享双role→ScaleLogic/Tool-R0/EvoGround/V-Zero及Ch32/34开篇交接，定点核Ch31 selfplay与Ch23负例匹配路径。现有同参数challenger/solver与外部可执行verifier分责，不承载**同一个视觉verifier也随mutator/repairer的共享更新演化、typed合法性非真实负例及独立四阶段audit**。唯一owner `TRAIN-GRPO` Ch33，不在Ch66另教训练loop或Ch23重写contrastive表示目标。

精准窄位：Ch33完整LSP段/独立SF2509-07414后→“课程还可以在固定生成规则和可核答案下先控制任务结构”完整ScaleLogic段前，现2592/2594间。以下完整两段按primary与双肩核清，**PRE通过**：

> 共享参数还可以覆盖打分者本身，而不只覆盖出题与解题：从可信image–caption正例出发，让mutator提出对象、属性、数量或关系的单span替换，由确定性editor执行，再让verifier诊断、repairer据反馈生成最小修正，最后由同一verifier重判。一个[受限视觉验证自博弈分支](https://arxiv.org/html/2611.05158v1)把三种行为都放在同一backbone下，以扰动/修复轨迹的reward更新共享参数，因此测试时的verifier也会改变；角色prompt分开不产生独立judge，字串可解析与单span合法也不证明真的造成视觉错误。
>
> 内循环须同时约束扰动范围与修复成本，但accepted或decision flip仍只是可错评分，不能自签视觉修复正确。应另验真实mismatch、诊断、faithful minimal repair和最终判断，保完整轨迹全对率与独立留出任务，而不只看内部pass提高。有限同backbone对照支持闭环/反馈的价值，仍有正例噪声、宽任务退步和更难multi-edit的反退；target优化预算相同也没有抹去四次角色调用，该参考流程的总GPUh反高于静态负例或外部distill。正例审核、全部扰动/两次判断/修复、共享更新及独立评价均计费；judge失准、课程饱和或全费不合时，保固定经核负例、可靠外部judge与较窄训练域，不由同源一致批准无限自提升或自动过滤可靠。<!-- source-family:SF-2026-ARXIV-2611-05158 -->

作者实际读双肩接受后可窄SAVE/selfread→本角色actualPOST。本人注保exactv1 §3–5/A1/3/4/B/C/D2–3/E/F、原5分、sharedjudge非独立/typed非true-negative、四阶段audit/正例噪声/三seed与宽任务反退、88vs72.9/48GPUh非同全费/ND，无实现复现。未SAVE不授I，不需root第三技术Gate。

## S45 — 05279 / 05280 actualPOST通过

同一非writer亲读SAVE后Ch24:2760–2785，完整纯AR复制expert前肩/原SF→2766/2768 Möbius新增两段→理解监督生成标题及完整后肩两段/SF，并读5796本人Review note。clean/noisy同motion角色差额、连续frame接口、VAE竞争/多任务反退与条件帧非硬pin真实落实，旧shared expert/teacher分工保留；未升级语言保留或物理动作。exactv1、单正文SF05279/本人注正确，限定Ch24diffcheck空。**05279 actualPOST通过，可记MULTIMODAL-GENERATIVE-PARADIGMS真实I，释放窄位。**

亲读Ch66:1021–1040完整XTC两前肩/独立SF→1028/1030 YANAMI新增两段→behavior forecasting完整后肩两段/原SF，并读8804本人Review note。all-model common-correct eligibility、pair→dialogue条件人口、GT/Self及不同输入/overall分责真实近文，旧XTC/forecasting未被覆盖，未将probe或judge当内部真值。exactv1、单正文SF05280/本人注正确，限定Ch66diffcheck空。**05280 actualPOST通过，可记PLATFORM-EVALUATION-SYSTEM真实I，释放窄位。**

不要求作者行政重存，不授另外05158/05313或Daily完成；余两项继续真实流水。

## S46 — 05313 MDSKILL首次必要Source

同一sole角色亲读[精确v1](https://arxiv.org/html/2611.05313v1) §2–6、B implementation/C controls/D gate/E局部理论/F functional reflection；原件[source-2611.05313v1.html](https://arxiv.org/html/2611.05313v1)。保2+1+2=5，abs唯一v1 Tue Nov3 18:19:55 UTC只提交身份，沿作者已核官方本窗日片；现有abs/HTML无具名更早body/撤回纠错，code链接存在非实现已核。未复现/核完整代码或图像素。

- **具体分工 §2–4/F：** 同policy生成无skill或有skill的interactive trajectories，用GiGPO episode/step advantage作RL，另以OPSD转移条件分布。三功能池grounding/planning/control由reflection prompts产生，同轨迹/task/outcome及可用成功reference供值；category-verification通过才入指定pool，只验功能标签一致，不证明技能真值/语义解耦或causal attribution。Combined branch每池取一份，三独立views各取本池3skill，仍是同backbone不同context，不是独立专家。
- **retrieval B.3/Eq4–5：** all-MiniLM-L6-v2先各pool relevance≥.4/top10，再采Reliability与Advantage两个Beta分数相加、取top技能；uniform prior/half-life20steps。Evidence reliability=y，adv=(1+y−meanfree-success)/2，连续fractional/discounted evidence是policy-relative rank heuristic，不自动为校准Bayes后验、单skill因果uplift或无selectionbias；同rollout多skills也非随机单干预。旧adv下降/skill-free接近skill-view可能是内化线索，不是知识已永久吸收或bank可删的证明。
- **direction/gate §3/4.3/B.2：** 原直接forward不及reverse且干扰两branch，但仍胜no-distill，不能简写forward普遍有害。加入multiview后去forward又退，选择依赖当前信息质量。每task/anchor比较success counts，strict需skillview总成功>free且free全败，relaxed只需前者；全组8条按4free+各grounding/planning/control/combined1分配，比较为4对4，不是四view各8也不因合并分支人为更大总count。Gate允许成功skill→失败free/cross-view；不满足时成功free→失败skill。更高observed success不证明skill致因，sameanchor label不授任意隐历史可互换。Qwen3-1.7B选strict、Qwen2.5-3/7B选relaxed，family也随scale改变，不能升“小模型必strict”的普遍律。
- **监督实例 Eq9/B.2：** 每anchor每方向最多2pair；teacher **response**在双方context下评分，teacher top32 support上双方重归一KL(sgteacher||student)，全有效token联合平均、λMD .2，actiontoken权重2/confidencegate系数5。不是把各失败student原前缀视作同teacher轨迹，不是全词表KL或任意重放无偏。RL/referenceregularization仍保，topK丢掉的mass、empty-pair/token资格和精确anchor接口未完全展开时不补可运行配方。
- **实验与反侧 §5/B/C：** Qwen3-1.7B、Qwen2.5-3B/7B，ALFWorld六family/WebShop128任务/Search-QA七datasets（不是ScienceWorld）；150steps/group8/batch16、val128每25steps、8A100，LR1e-6；ALF/WebShop horizons50/15，QA search/history4。训练response limits8192/512原文并列，未清楚全部task映射不补；valtemp.4/topP1、maxmodel10240。Table1混原论文†/其他论文*与本run，非全部同实现/全费匹配。1.7B ALF86.7→93.8、WebShop74.7→82.8是7.1/8.1**百分点**；但WebShop score88.7低UCOB90.3，3/7B也有score低、ALF子family退步。Search-QA1.7B42.1<Skill1 42.3、3B43.4<StepOPSD44.5、7B48.4<R L S D/SDAR49，不能称三bench全SOTA或更高success等所有目标更好。
- **controls/theory C–E：** 同rollout预算消融支持multiview/selection/联合token reduction各有作用；过高λ=.5 ALF79.7/WebShop67.2低于full93.8/82.8，不能无限放大蒸馏。E只在fixedoldpolicy/anchor、成功teacher、三view理想mixture、独立accepted gradients且固定比例Bv=αvB、无实际mixed-prompt交互、local L-smooth/unbiased gradient等假设下减少between-view组成方差；实际outcomegate/variable lengths改变accepted比例，不是每次更新精确variance identity，overlap/entropygap也非直接梯度variance测量。Success不能独立辨认是哪个skill产生收益。
- **ND/停止：** 论文headline“withoutadditionaloverhead”只有同150update/group8的rollout分配依据，不含已证等tokens、teacher双context评分、skill生成/功能校验/retrieval/embedding、RL+MD以及全部评估GPUh。所读无完整wallclock/峰值memory/precision dtype、全实验seed与多runCI、主表skill-free/skill-view统一报告模式/泛化测试完全细化，记Not Disclosed，不补低成本或稳定自进化。三view/合成经验是派生proposal，非长期事实或真实工具权限。必要支持和关键反侧足够停止，下一只核actualowner差额。

## S47 — 05313 actualowner / 最小完整稿 / 采用层PRE

实际读Ch33:1680–1789的scaffold退火、derived skill与OPID/PI、fullbank probe→时间边界→state-matched reference完整链及Ch32/34交接；Ch29:749–773的context/前缀来源与局部OPRD/SCOPE蒸馏，Ch77:570–589的actor–memory双环/TrackRL消费生命周期。现文已承载skill随policy重核、state匹配、probability非causal与bank退休，不重复这些原则。未承载的是**功能view有别的固定rollout分配+outcome-gated forward/reverse/cross-view transfer**，以及直接forward与multiview内forward收益方向相反的反证。唯一owner `TRAIN-GRPO` Ch33，仅解释训练条件人口/信号转移，Ch29原KL解释/Ch77生命周期不再复制。

精准窄位：Ch33 full-bank probe两完整段（SF2610-12367从“局部反事实utility也可以积累…”到“选择失准时回退完整或人工curated bank…”）后→“同一条失败trajectory内，skill的适用域也可能随时间终止”完整段前，现1752/1754间；不插入OPID或state-matched已有绑定内部。以下完整两段按primary/前后文核清，**PRE通过**：

> 筛选之后，还可改变同一训练预算内经验被使用和转移的方式：把skill按state grounding、action planning与execution control分池，保留无skill、各单view及combined条件的rollouts，再在同task/anchor内按真实outcome配对。一个[受限multi-view分支](https://arxiv.org/html/2611.05313v1)只在预选knowledge-gain门通过时，把成功skill-view传给失败无skill或其它view；否则可由成功无skill反向纠正失败skill-view。Teacher response在两种context下评分、停止teacher梯度，再以截断support上的token目标联合更新共享policy；不是把不同条件当成同一采样来源，也不是成功轨迹天然提供逐token真值。
>
> 转移方向没有脱离监督质量的固定优劣：直接混合技能时reverse-only较强，加入功能views后删forward却又反退；更强gate与较宽gate也随模型配置交换优势。Observed success与功能标签不能认证skill因果或语义独立，有限group未成功不代表能力为零，top-token重合也不等梯度方差已降。固定rollout条数仍需支付更长skill条件、reflection/校验/检索、双context评分及全部RL/蒸馏；同训练步数不签全费无增加，WebShop score与搜索QA也有不及对照的切片。条件不匹配、skill噪声或净质量失败时，关闭相应转移、保无skill outcome训练与经核静态bank，分别验无skill和有skill行为，不由两侧差距接近零批准永久内化或删除记忆。<!-- source-family:SF-2026-ARXIV-2611-05313 -->

作者实际读当前双肩接受可直接窄SAVE/selfread→本角色actualPOST。本人注保exactv1 §2–6/B–F、原5分，4:1:1:1:1/strict-relaxed与family混杂、Top32非fullKL、teacherresponse双context、transfer方向反侧、theory理想mixture/实际gate长度不等、WebShopscore/Search-QA反侧/ND全费，无实现复现。未保存不授I，无root第三技术批准。

## S48 — 05158 / 05313 actualPOST通过 / 本批四项闭合

同一非writer亲读SAVE后Ch33:2591–2611，完整LSP前肩/独立SF→2598/2600 PROVE两新增→ScaleLogic完整后肩/原SF；并读4722本人Review note。Shared evolving verifier与M/R reward更新耦合、typed editor非真实负例、accepted/flip非grounding、独立四阶段验收与噪声/宽任务/多edit反侧、四call全费反增真实近文；未覆盖原LSP或固定课程机制。exactv1、正文单SF05158与本人注正确。**05158 actualPOST通过，可记TRAIN-GRPO真实I，释放该窄位。**

亲读Ch33:1747–1765，完整full-bank probe两前肩→1753/1755 MDSKILL两新增→时间边界两完整后肩及原SF，并读4724本人Review note。三功能条件与outcome-gated方向、teacherresponse双context/截断support、原forward与multiview内forward方向反侧、success非因果与全费用/非永久内化真实落实；旧bank probe、时间屏蔽和后续state匹配责任保留。exactv1、正文单SF05313与本人注正确。**05313 actualPOST通过，可记TRAIN-GRPO真实I，释放该窄位。**

限定Ch33与本笔记diffcheck空。连同S45，05279/05280/05158/05313均已完成唯一首次必要→actualowner差额→完整最小稿/PRE→作者实际接受SAVE/selfread→非writer实际POST；未重复先前四项/Methods、未开启发现或历史队列。三新HTML及YANAMI既存v1 raw可读、新四个本地链接均存在。本角色只SOURCE笔记/raw，未改Book/Report/State或stage；不授Daily完成，无行政重存要求。

## S49 — 04480 ReListen首次必要Source

sole角色按作者/root续队列亲读[精确v1](https://arxiv.org/html/2611.04480v1) §3–6/C复现条件与费用/D最近系统控制；原件[source-2611.04480v1.html](https://arxiv.org/html/2611.04480v1)。原2+2+2=6，abs唯一v1 Tue Nov3 08:12:55 UTC/无comments，仅核精确身份，公开归属复用本日官方日片；无具名更早body/撤回勘误信号。未扫全部occurrence附录/代码/图像素，不复现。

- **§3原生问题机制：** frozen Qwen3-Omni-30B-A3B-Instruct reader，16kHz waveform，20s窗口/hop10s；每窗一个forward，在首answer位置以各语言Yes/No wordforms概率和算logodds(question/options是否有帮助)，不生成长判断句。按分数选3个互不重叠窗口，chronological顺序并带原时间给同reader一次回答，邻接才合并。不是连续一分钟、不是无问题的通用index，也不要求transcript/另训selector；yes/no分数用于排序，不是已校准grounding/safety概率。Final reader60秒预算不等全部模型只听60秒：scan仍遍历完整录音的重叠窗，每question重做。
- **grounding/ordinal边界：** interval任务另以最高窗为seed向连续正分窗扩张，duration不受60秒门；native relevance不能区分第k次出现，因为所有occurrences同相关。§3.3/5.7的occurrence扩展依赖synthetic-edit detector训练、annotated-dev logistic校准及独立Bernoulli假设下Poisson-binomial DP，**不是training-free native算法同一保证**；大部分chain收益来自detectors（52.0，scan35.9，组合60.7），不把所有增益归reader scan或任意未知event计数。
- **评价 §4：** LongAudioSpan360录音、三nativeQ/录音，dev/test各180（test540nativeQ、180editedchains），stratified language/type/duration，scan options/budget在dev选择后固定。VG1499/1500题、sound549/content950；LAT1002queries/247recordings，两语言macro。证据hit仅任一partial overlap，非全部证据覆盖/边界精度或答案充分。95%CI按recording2000次bootstrap保题相关；sign test按questions/chains，不当所有相关题独立强显著。Timed仅22LAS+10VG+10LAT每recording一question，不是多问重用/服务尾部。
- **收益与直接反侧 §5：** 同60秒比uniform LAS45.0→53.5、VG40.7→62.0，但LAS full54.6/whole reader transcript59.6更高，不能称全录音或文本普退；VG audio(sound58.7)比sameexcerpt transcript50.1更强，content64.0 vs65.2则不赢。LAS matchedcontent另用whole-recording encoder slices而主native按waveform crop，须保接口区别，不把同片段对照当完全相同encoding。LAT mIoU47.7略高LAT-Audio46.3但R@.7仅19.2<32.5，粗定位非精边界。全录音分散证据61LAS题一分钟55.7<full73.8，十分钟72.1；不能固定一分钟解决任意全局摘要。Annotated evidence up to120s也非同60秒预算的可用oracle算法；hit仍有answerfail，miss LAS38.7近noaudio，不能用hit作回答保证。
- **baseline身份/费用 C/D：** BF16/A10080G、greedy reader。Echo trainedcheckpoint不可得，作者frozen Echo-style大多不实际audio回读，与真Echo非等实现；SpeakerReasoner仅Stage2无Stage3跨chunk speakercache，VG212/9103转录chunks失败仍留题、LAS21录音因60k文本截断，不能普判ASR系统不如native。LAT用官方runner同1002/七失败计0，原paper1006且parsed人口不同不强对分。
- **效率不能偷换：** mean单问LAS ReListen17.3s比full11.4s慢，但比一次wholetranscription27.6/119s快；text系统每题含整录音转写，未测多question共享transcript/index后的摊销。四GPU约3×只加吞吐、不省全部GPU成本；full>约62min双GPU、80min cap和2.5h录音只听首80min不得与全scan当等覆盖。排model loading/onewarmup，计decodefile→answer；GPUpeak67.8GiB含59GiBweights，不是全进程/CPU元数据内存O(1)。BF16batchshape改变VG952/1499的选窗，batch16/32准确62.0/62.6差CI含0；fourGPU复现score依赖相同batch。Fast hop20减少scan但dev hit68.5→64.2，native差CI含0不证明全域等价。未披production concurrency/p95 SLO、开放问答/多reader普遍收益及全生命周期能耗，记ND。
- 支持与关键反侧足够停。只采question-conditioned raw-audio evidence selection/consumer分责，ordinal训练扩展仅作边界，不能用作者benchmark签通用部署。下一核具体owner，不自动I。

## S50 — 04480 actualowner / 最小完整稿 / 采用层PRE

复用当前Books Context/Philosophy/Writing/ROADMAP有效层，实际读Ch76:337–356 Vgent clip检索/yesno与结构派生、804–818跨模态时序检索，Ch75/77开篇交接，及Ch23:126–146声学触发/位置/内部attention定位。旧文已有声学重要性门和text-mediated clip检索，不以“多模态/片段/预算”虚报gap。真正缺的是**reader自身以query-conditioned raw-audio概率排序取证，保sound/voice不经transcript的选择路径与全scan费用**。唯一owner `AGENT-RAG` Ch76，Ch23保表示/encoder不复制query检索。

精准窄位：完整Vgent单段及独立SF2510-14032后→“表格没有可用概念schema时”SI-LLM完整段前，现350/352间。以下完整两段按primary和双肩核清，**PRE通过**：

> 对原声里的音色、语气或非语音事件，检索也可不先生成整份transcript：让同一冻结audio reader对短waveform窗口回答“这段是否有助于当前问题”，只读首个yes/no概率作排序，再选互不重叠的片段、恢复原时间顺序交给reader回答。[ReListen的受限分支](https://arxiv.org/html/2611.04480v1)用20秒窗/10秒hop扫描，再给三个窗口组成的60秒证据；它改变的是由谁、按什么信息选择reader所听内容，不把声学cue强行压成文字。问题、原录音时间、窗口/score与最终crop身份须一起保留，partial evidence hit不等全部支持或答案正确。
>
> 这并没有只处理一分钟音频：每个问题仍扫描全录音，省的是最后一次回答的上下文，扫描/音频编码、选窗与再次回答都付费。内容题中transcript仍可更强，分散在全录音的证据需要扩预算，较粗事件区间也会输高IoU边界；第k次出现还要求保前面所有事件，不能用最高相关片段替计数，论文相应扩展另用了监督检测/校准。应分别验检索、声音与内容题、局部/全局问题和完整单问/多问摊销；短录音或大量共享问答时，直接全听、预转录/普通检索仍可能更省。声学支持、边界或净费用不合时，保原声回读、较宽窗口/完整录音及专用检测器，不由training-free或较少最终输入签发任意长录音理解与服务SLO。<!-- source-family:SF-2026-ARXIV-2611-04480 -->

作者实际读当前双肩接受后可直接窄SAVE/selfread→本角色actualPOST。本人注保exactv1 §3–6/C/D、原6分、native与supervised occurrence分开、ASR/content与全局证据/IoU反侧、sameexcerpt编码条件、question-dependent全scan/多问未摊销/A100BF16batchshape/fullcap/ND全费，无实现复现。未SAVE不授I，无root第三Gate。

## S51 — 04480 actualPOST通过

非writer亲读实际SAVE后Ch76:348–357完整Vgent前肩及独立SF→352/354两新增→SI-LLM完整后肩及原SF，及2922本人Review note。query-conditioned raw-audio reader取证/原时序、partial hit非支持、native与supervised occurrence分责、ASR内容/全局证据/高IoU反侧、每问全scan与多问未摊销费用均真实落盘；未覆盖原Vgent/SI-LLM。精确v1、正文单SF04480/本人注/Draft保留，限定Ch76/本笔记diffcheck空。**04480 actualPOST通过，可记AGENT-RAG真实I，释放窄位。** 不要求行政重存，不授余三或Daily完成。

## S52 — 04390 spoken transfer首次必要Source

唯一非writer亲读[精确v1](https://arxiv.org/html/2611.04390v1) §2–3/5、A.1–4/A.7–8控制、C构造/D judge/E limits及A.6关键配对定义；原件[source-2611.04390v1.html](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261105/source-2611.04390v1.html)。保3+2+2=7；abs唯一v1 Tue Nov3 06:22:53 UTC、无comments，仅身份不替公开日，沿本日官方新片有效层；现有notice无撤回/勘误或具名更早body。未核全附表/完整代码/音频或复现。

- **构造与对象 §2/C：** Omnilingua-AudioMC由English AudioMC扩为354对话/1827userturns/1404rubrics的十语言对齐人口，IM82/IR95/SC77/VE100；EN主条件人录音，另有EN-TTS控制，九非EN由同TTS系统合成。保retracted值/犹豫/自修正顺序而非只译最终意思；语言相关rubric无法合法迁移时跨所有平行条件删，排背景音题，故不是任意音频事件任务。452源经91+7对话平行排除至354；16,438合成turns的五ASR最低CER筛查再语义/人工审查不是无误证书。521flag/191确认/176修复；修复影响实例分≤.15pp，50对话/语言人审为有限抽样。共同voice preset并不与源EN speaker性别匹配，也不证明跨语言合成声学等价。
- **主协议 §2/3/A.1：** 固定历史上下文，只生成designated target response；历史assistant始终TEXT，不是自生在线多轮/真实误差累积。Rubric逐项binary，由o4mini判；instance须一conversation所有已判rubrics通过。Rubric success在语言内汇总items，**不同于上游AudioMC先逐conversation均分**；总体非四能力百分比平均。主六API模型，十语言等权macro含ENhuman，ENTTS不是第十一语言；另四local模型人口不齐只描述，不借主配对推断。
- **2×2替换 §3.5/A.2：** AA原history/current useraudio；TA只历史user改同模型一次生成并冻结的transcript；AT只current改；TT两者改。ReferenceTranscript与reference-history是独立控制，**不是该factorial的TT**。Gemini3.8Flash有3.1%转录fallback，故非纯selftranscript。替多历史turn与一个current的量不同，且显式transcription改变表示也增计算；不能因H改善较大定位唯一memorymodule、排除encoder错误或认定同预算部署优。
- **配对/分母纠错 A.1–4/A.6：** Marginal用availablejudgments，API失败未重跑，pair/factorial每contrast各自common set（每语言322–354conversations），Ref不额外限制factorial。四cell应保bothpass/refonly/audioonly/neither；survival条件Refpassing rubric，不是总体准确率。相近均分可由refonly/audioonly抵消，Qwen3.8约1.1:1仍有换题成功失败，不认证每项能力迁移。Recovery只看Refpass/Audiofail，Full可救Muse883/1171、G3.1 347/493，但不计新失败；Qwen3.8能救一部分而净Full负，须同时报netpairedgain。H/C-exclusive约占unionrescues50–70%，不是两个独立内部故障的证明。
- **不确定性与直接反侧 §3/A.3：** 同一source conversation联合重采十语言与所有条件，10k percentilebootstrap只cover benchmark抽样，不包括重复generation/judging波动，不能把十译本当独立样本。Qwen3.8 Ref60.9/Audio60.2而Muse64/32.4，smallgap也可低两侧（Qwen3.5 40.1/38.1），JA/TH有Audio更强，不授speech普退。Common-set H−C Muse13.6pp/约[10,17]、G3.1 3/[1,5]；不可从不同marginal分母20.1−6.2机械取配对13.9。Interaction五模型跨0，G3.1精确CI[-4.1,-.03]虽打印上界round0仍略低0；应保这一反侧，不说全部不显著，也不能从近加性点估计识别处理机制或稳定跨模型interaction。
- **source/judge controls A.7–8/D/E：** sharedrecognizer对Muse61.9高于selfFull58.6但其他模型/语言非统一胜；referencehistory全六高于selfhistory仍非Full上界，MuseFull更高。ENhuman→TTS例Muse−.3/G3.1+.6/Qwen3.5−4.5，仅ENrealization不因果分解非ENTTS。冻结byteidenticalresponses换judge：G3.1全Direct15,444rubrics agreement94.5%/macroinstance差1pp，分层60conversation×3models×5conditions panel37,826配对judgments、agreement93.4–95.3%；panelrubric contrasts非主fullinstance数，不能混。未重复同judge/生成；小差仍不稳，两个panel的Muse instancecontrast可差>14pp；跨judge一致不赋人类真值。
- **采用/停止：** 只采同题成功迁移×history/current条件替换的测量合同，不采文本能力必迁移或所有speech退化来自历史。ND在线latency/turntaking、安全、实际内存架构、时长scaling、完整transcription调用摊销/服务SLO；fixedcontext不授生产闭环。支持和决定性反侧足够停止，不扫全prompt/全表或复现。下一仅核actualowner长期差额。

## S53 — 04390 actualowner / 最小完整稿 / 采用层PRE

亲读Ch66开篇/418–465语音scorer、sourceproxy、时序/声学代理与输入模态双轴完整链，以及5245起已有itemchurn/release控制，Ch65/67开篇交接。已有“同题换模态/分项验收”和aggregate不等item稳定，不伪报新原则；真正缺的是**平行多轮fixedcontext中，逐item迁移与冻结同源transcript的history×current替换共同定位行为敏感性**，及两个contrast不同common population不能互减的具体合同。唯一owner `PLATFORM-EVALUATION-SYSTEM` Ch66；不在Ch23复制encoder机制，也不把fixedcontext当Ch77真实在线记忆控制。

精确窄位：完整“对会说话的assistant”单段及独立SF2509-22651后→“语言控制的代理也要绑定具体行为”CLaS完整段前，当前454/456间；与slice UserSimulator/PRISM-X精确位不同。以下完整两段按primary/完整双肩核清，**PRE通过**：

> 输入模态差额还可沿同一多轮问题逐项追踪，而不只相减两个平均分：保存reference-text与speech两侧的共同成功、各自独有成功和共同失败，另报reference已过项目的survival与净得失；只看“救回了多少原失败”会漏掉替换新造的失败。一个[十语言平行受限诊断](https://arxiv.org/html/2611.04390v1)进一步固定历史assistant文字与目标响应位置，把user历史/current分别保audio或换成同一份预生成且冻结的model transcript，形成四格；gold reference-text另作控制，不是四格里的全转录。它检验当前与历史输入表示的行为敏感性，不直接定位内部memory或audio encoder原因。
>
> 每个配对差额须用其涉及条件共同有效的同一人口，保API缺失和criterion/conversation聚合层级；不同marginal分母不能相减冒充配对效应，同源对话的多语言版本也须联合处理不确定性。近似均分可有大量相互抵消的题目迁移，history替换有较大收益的模型仍不代表所有模型如此，净分不升也可能救回部分原失败。多历史turn与单current替换量不同，显式转录又增加计算，九种非英语合成声与固定历史不覆盖自然在线多轮、时延或错误累积；修正保真/换judge的一致性也非逐item稳定真值。应计平行制备、人审、全部转写/四格调用与判分，保原声、分项配对和真实在线独立验收；支持、人口或净费用不足时，退回经核的原文本/语音路径与Unknown，不由小平均gap、recovery率或较好history条件签发普遍语音能力迁移。<!-- source-family:SF-2026-ARXIV-2611-04390 -->

作者实际读当前完整双肩接受可直接窄SAVE/fullselfread→本角色actualPOST。本人note保exactv1上述必要范围/原7分，fixedcontext非online、同题四格/ref独立、commonpopulation/联合bootstrap只benchmark样本、survival/recovery非净收益、G3.1interaction窄负及别模型反侧、TTS/转录量与全费/ND边界。未SAVE不授I，无第三Gate。

## S54 — 04349 Sparse Internal Control首次必要Source

唯一角色亲读[精确v1](https://arxiv.org/html/2611.04349v1) §2–6、B.2/5/7理论边界、C.3–6/8 selector/refit/validation与字典后费用、G.3.1/G.5/H直接限制；原件[source-2611.04349v1.html](https://arxiv.org/html/2611.04349v1)。保2+1+2=5；abs唯一v1 Tue Nov3 05:33:27 UTC，current comments AcceptedNeurIPS2026/45pages/5figures/code-records，不把venue/code存在当已核更早正文；没有具名早body/撤回勘误信号，沿作者本日官方日片。未核代码/全45页/全任务prompt/图像素或复现，不存安全绕过recipe。

- **§2控制对象：** frozenTransformer中candidate是physicalsite（层/组件/token选择/tensorslice）×directionrule×selectioncost，不是一个feature名或唯一神经元；方向可input-dependent。β support的weighted稀疏与physical additive activation能量βᵀWβ不同，同site方向交叉内积进入W，不能以coeffnorm/选点数直接代能量，更不是电力消耗。目标τ/readout与disjoint off-target observable/散度人口都是合同。有限evalset的nonlinear certificate同时要求normalized targetresidual、offtargetloss、energy三门，不是universal/safetycertificate。
- **§3/B/C机制差额：** 在unpatched处Jacobian×方向形成G，offtarget surrogate形成H，localfirstorder代理仅提案。Driver-OMP按当前residual的regularized/costnormalized对齐逐点选择/联合refit；Coverage-Driver累积目标readout各row正向贡献并饱和，已覆盖row不再奖励，避免把support全花在容易row，最后联合refit强度。vectorrow是prompt×coordinate不是完整prompt；方向符号/零target、小分母保护须保。形式energyconstrainedquadraticrefit可经multiplier求可行端，原非线性模型重算三门才验收，线性覆盖或收敛不自动通过。
- **理论边界 B.2/5：** Taylor remainder须fixedsupport、W正定、energyball附近twicedifferentiable/有界curvature；不是任意大patch线性。Coverage的1−1/e只保非负饱和submodular目标、purecardinality标准k步greedy，不含异cost/额外site或orientation排除/早停，也不保证refit后nonlinear移动。执行MCQA/Refusal未展开±方向库，不借formal双orientation保证。
- **主控制 §5：** GPT2small IOI/sentiment，Qwen3-4B Humanities/STEM MCQA，Qwen3-1.7B refusal，至多8candidate，非isolatedscaling。P方向用**每evaluation配对activationcontrast**，F方向是trainmean；P不能冒充无oracle部署。MCQA nominal4optionlogits/module与heldoutheadscalar/不同task方向和人口分账。执行MCQA/refusal plainridge**没有独立physicalenergy约束或offtarget惩罚**，不能从formal问题倒填实现或把六轴分表拼成联合certificate。Refit-β在heldouttargets重拟/配对方向，完全frozen复用固定support/strength/train方向/dose，二者不是同泛化。
- **最直接反证 §5.2：** SamepanelIOI DriverOMP residual.201±.058(10seeds)，moduleMCQA每类3seeds较低残差，非heldout。HeldoutMCQA/sentiment Coverage/Topk目标门P8/8而F0/8；MCQA site保留但heldouttarget重拟的recovery约.99，整套frozen仅.021/.024，位置复用不等干预复用。F sentiment meanmargin约.94且SD约.53，仍无signedreversal，meanrecovery非逐prompt恢复。Refusal所有48dosecurvesρ=1，仍无nominalreachability/reversal；lexical读数/16tokencontinuations不验completedanswer或真实安全。
- **六轴不互授：** reachability/reverse/dose/feedback/offtarget/heldout各对象不同；feedback只调globaldose、batchmean，支持/方向/β不变，不是逐请求freecontroller。Endpoint counts含zero-dose已hit（MCQA6/48或3/48/refusal10/40），同seed多target非独立完整训练。32 reusedMMLUprompt panel nominalfullvocabKL下，MCQA与sentiment全部seeds连mean .001门也不过；RefusalDriverOMP mean门4/8、allprompt2/8，其余0。OutputKL只保分布变化不是真实correctness/safety，不能把非目标不变或稀疏安全当结论。
- **比较/费用/停止 G.3/H：** 相同max8不等实际supportsize或forward预算；nonlineargreedy多调用且非globaloracle，singleheadproxy不是匹配ActAdd/CAA/RepE，不能宣布胜全部steering。Dictionary级complexity排除求导/G/H/W构造与nonlinearvalidation、fallback/pruning；MPSM2Ultra/CUDAA6000系列不同，seedSD与seed-targetcounts保身份、无统一multiplicitycorrection。ND完整全费wallclock/能耗/生产SLO、多token语义/广域保留。只采用site-direction选择→refit→独立nonlinear多门以及信息权限的反侧，充分即停，不扩全附件。

## S55 — 04349 actualowner / 最小完整稿 / 采用层PRE

亲读Ch5:105–125任务signal、句法patch、concept方向重现、跨任务方向/共现解释完整链；399–430线性读取/非线性坐标、FFF/SAE与匹配方向PII控制、训练稀疏链；Ch4/6开篇交接，Ch29只定位其训练carrier/eraser不重复迁入。现文已有probe≠control/方向≠因果与非目标回归，不能再写泛steering提醒。具体长期gap是**site×direction support选择与强度refit分离，按residual或饱和rowcoverage提案，再验原非线性/信息权限和冻结复用**。唯一owner `WORLDVIEW-REPRESENTATION` Ch5，Ch66常规测量原则不另写。

精确窄位：concept-vector完整段及独立SF2610-24556后→“两个概念的对比方向相近”完整段前，当前113/114间；与slice fresh-probe/“Probe读对、模型答错”位不同。以下完整两段按primary与双肩核清，**PRE通过**：

> 若问题从“哪条方向可读”推进到“少量内部变量能否驱动指定变化”，候选单位应是site与direction的组合，而非先给神经元贴概念名。一个[受限稀疏控制分支](https://arxiv.org/html/2611.04349v1)先以局部Jacobian估计各候选对目标读数的效应，再按未解释residual选support，或按各目标row尚未满足的正向贡献作饱和coverage选择，随后联合refit强度。后者避免反复奖励已覆盖的容易row，却只是局部提案；选点数、物理activation扰动能量与目标误差是不同预算，线性覆盖也不证明原Transformer已完成要求。
>
> 验收仍须在原非线性计算中同时检查目标变化、同dose非目标保留与扰动预算，并区分evaluation配对方向、训练均值方向、留出目标上重拟强度及整套冻结复用。有限对照中，位置可重用而冻结干预几乎不迁移，dose读数单调也可没有反向恢复；实际部分ridge实现未施加形式化能量/off-target约束，分轴结果更不能拼成联合证书。需保候选库/方向来源、支持与强度、readout/非目标人口和全部求导、选点/refit、反馈调用与生成回归费；小prompt面板KL不认证语义或安全，相同support上限也不等同计算。方向权限、曲率或非目标质量不合时，保原模型、较窄配对干预与经核简单方向，不让稀疏、coverage近似界或少量目标命中取得唯一机制、普遍可控和部署权限。<!-- source-family:SF-2026-ARXIV-2611-04349 -->

作者实际读当前完整双肩接受可直接窄SAVE/fullselfread→本角色actualPOST。本人note保exactv1上述必要范围/原5分、site-direction/rowcoverage对比、formal与executedplainridge差额、P/F及refit/frozen复用、反向/单调/非目标各轴反证、费用/ND，无安全绕过细节/实现复现。未存不授I，无root第三Gate。

## S56 — 04390 / 04349 actualPOST通过

非writer亲读实际SAVE后Ch66:452–462语音助手完整前肩/独立SF→456/458新增两段→CLaS完整后肩与原SF，以及8814本人Review note。reference对照独立于frozen-selftranscript四格、item四cell/survival与netgain、contrast-commonpopulation/多语联合不确定性、fixedcontext非online/TTS/替换量与转录全费真实近文，旧语音交付与语言代理职责保留。exactv1、正文单SF04390/本人注/Draft正确。**04390 actualPOST通过，可记PLATFORM-EVALUATION-SYSTEM真实I，释放窄位。**

亲读实际SAVE后Ch5:111–118 concept-vector完整前肩/独立SF→114/116新增两段→有效性/plausibility完整后肩及原SF，以及1350本人Review note。site-direction support与residual/rowcoverage、jointstrengthrefit→原非线性三门、formal/executedridge差额及P/F/refit/frozen和单调非反转/非目标反侧真实落，原方向重现与概念相似链未覆盖。exactv1、正文单SF04349/本人注/Draft正确。**04349 actualPOST通过，可记WORLDVIEW-REPRESENTATION真实I，释放窄位。**

限定Ch5/66/本笔记diffcheck空。不要求行政重存，不授04249或Daily完成；只继续本批末项。

## S57 — 04249 COMPREHEND首次必要Source

唯一角色亲读[精确v1](https://arxiv.org/html/2611.04249v1) §3–5、B summarymodel/C cluster-size/D limits、E选择成本说明/F人审与agent评价必要范围；原件[source-2611.04249v1.html](https://arxiv.org/html/2611.04249v1)。原2+1+2=5；abs唯一v1 Tue Nov3 03:32:52 UTC、无comments，现有notice无撤回/勘误或具名早body，公开归属复用作者官方本日新片而非submitted推首公开。未扫完整可视化/全prompt例/代码或复现。

- **§3实际结构差额：** leaf原userprompts；internal是sentence/passage-length commonprompt，不是capability名或同时拼两任务。Leaf similarity由fulltext cosine+LLM提main-task cosine，internal只fulltext；all-mpnet-base-v2编码，completegraph最大cardinality的maximumweightmatching配两相近node（Blossom）。配对LLM只提两者共有请求的交集、不可把仅一方的限制并进父；再自底向上匹配/生成直至root，令层高越上越general。形式上真实child⇒parent边若都成立可传递，**模型fractional judge不自动生成这种逻辑证明**。
- **再生/多父边 §3.3–4/E：** 最低child entailmentscore<.4时最多two retries；原文未闭合重试耗尽是否丢弃/保留，不补failclosed。Odd unmatched强派给下一层highestscore parent，未声明该强派也过.7；额外多父边只在最近3邻的候选与parent judge>.7时加，DAG而非disjointtaxonomy/全局allpairNLI。可在大N时subsample最近2的幂省optional assignment，但那改变实际leaf人口。相似/权重匹配只管组装，不保证共同parent忠实或完整分类，重复父/漏关键约束仍可能存在。
- **intrinsic评价 §4.1–4：** WB/UF各random256（非全benchmark），Sonnet4.6生成，constructjudgeGPT4omini、posthoc GPT5.4mini lowreasoning分账，独立model名不赋人类真值。每internal只随机2descendantleaves验Entailavg/min，**min两样本不等所有descendant成立**；Info看child重要信息保留，Specificity=Entailavg−选定最近non-descendant的Entail，非precision/recall或全outsidefalsepositive。Nodewordlength另报，越短越faithful可能越uninformative；长capability描述提升Info却使Entail下跌，原始prompt优于先压成capability/main-task summary，支持“摘要可先丢约束”。C/Table7明确SE跨evaluatednonleafnodes为descriptive，不是完整训练重复的独立不确定性；主表仅标mean±SE，不补完整run重复数。
- **有限收益与反侧 §4/B/C：** WB256原EvalTree Entail36.3/Info22.9/Specificity13，full55.9/49.1/32.5，含同时prompt/原文/分组结构改变，不能全归某单component。UF fullEntail55.3低于−Main−Eval55.6；−Main54.4亦低，optional assignment/regeneration不是稳定主要来源。Leafmain-tasksimilarity增量小，不能宣传每子件必要。B换GLM5.2/DeepSeekV4Flash仍有限同方向，不是全部生成器保证；C仅同WB64 EvalTree k2/4/6/8，k4平均Entail32.1>k2 31.2，非全结构优劣定律/全费matched。
- **human资格 §4.5/F.1：** 30commonsummaries，每task至少3worker、randomA/B/C，111annotatedtasks/53workers，Claude判23tasks/3workers低质，另29/2workers边界，自动筛人可能与judge偏差共因。原H/H Pearson.12/.16，HumanClean .31/.55；avgHuman–LLM .43/.59，clean .31/.69，过滤后非两轴都更高。Human in/out Entail66.4/58.9，差小、LLM接近均值不认证每边/普遍客观taxonomy；人审仅COMPREHEND WB小切片，不是全方法blind强胜。
- **report含义 §4.6/F.2/D：** WB64，两个刻意选平均成绩相近且弱点明显的旧7B模型；GPT5.4mini由63cluster描述/均分/edges写约1000wordreport，再由report预测这64原题rawscores。LlamaRMSE1.83→1.74/Pearson36→45，Gemma2.26→2.18/18.9→20.2，支持有限同人口score重构而非专家真实发现/因果诊断或未见任务weakness预测；不是独立发布验收、训练routing收益实测。D明确仅WB/UF，agentlog/routing/finetuneselection是未来应用，父仍会union或只概括一方，fixedbottomleaf和全树可有冗余。
- **费用/停止：** 两两embedding/matching、main-task/每parent生成/最多重试、近邻NLI/optional边、posthocdescendant与outside评分、人审及report+预测均付费；更短上层prompt只减部分后续调用，ND完整matchedtokens/wallclock/能源/大库SLO、泛化专家报告效用。只采共同请求交集的派生层级/忠实-保留-特异性三分与发布权边界，足够停止，不因5分自动I。下一核实际owner是否新长期差额。

## S58 — 04249 actualowner / 最小完整稿 / 采用层PRE

实际读Ch66:1778–1806完整样本/人群不确定性、微benchmark分辨率、切片粗细→搜索选择/置换与heldout→格式诊断链；前述Ch65/67交接有效。现有taxonomy/切片选择不等失败原因已有充分覆盖，不再写同原则。尚缺的是**切片描述本身由原请求共同支持的intersection生成，而不是自由cluster名；派生层级如何保原leaf支持/三种描述质量及DAG重叠**。唯一owner `PLATFORM-EVALUATION-SYSTEM` Ch66，Ch76 ontology/RAG保检索结构不复写benchmark解释，非StructuralCandidate。

精确窄位：完整“切片越细，样本越少、方差越大…”单段后→“探索得到的高错误切片还面临选择偏差”完整段前，当前1793/1795间。以下完整两段按primary/双肩核清，**PRE通过**：

> 切片解释还须先有原请求的支持，而不只是一个好听的cluster名：保留原prompt为leaf，将相近请求成对匹配，只把二者共同要求的交集写成父prompt，再逐层匹配/归纳；不要把各自独有约束并成一个无人提出的联合任务。一个[受限common-prompt分支](https://arxiv.org/html/2611.04249v1)用局部entailment检查提出重生成或多父边，使描述能比短capability标签更具体；但匹配相似性和judge阈值都只是派生提案，fractional判断、有限重试及抽查两个descendant不能证明整条树的逻辑蕴含闭包，多父DAG也不是互斥切片。
>
> 应分别验父描述是否被leaf支持、保住多少重要约束、能否区分选定outside例，并保存原leaf/成员与重叠、prompt/生成器、边和评分人口。越泛可越忠实却无信息，越长又可能加入某一child独有要求；先摘要再聚类还可能预先丢掉关键任务。有限人审与由hierarchy均分写report后重构同批原题分数，不认证专家发现、真实失败原因或未见任务弱点，不能让更深树/更高相关取得release权限。全部匹配、生成/重试、判边/抽查、人审和report求值都计费；描述支持或粒度失准时保原题、人工/较粗taxonomy与探索性标签，真实错误切片仍交后续独立选择偏差/heldout审计，而不由自产层级自签可靠解释。<!-- source-family:SF-2026-ARXIV-2611-04249 -->

作者实际读当前完整双肩接受可直接窄SAVE/fullselfread→本角色actualPOST。本人note保exactv1上述必要范围/原5分、intersection非union/模型边非逻辑闭包、有限retry/odd强派/多父重叠、两descendant抽样与Info/Specificity角色、人审低一致及筛人/同人口report重构非独立弱点认证、全费/ND。未存不授I，无第三Gate。

## S59 — 04249 actualPOST通过 / 本批四项闭合

非writer亲读实际SAVE后Ch66:1793–1803完整slice粗细前肩→1795/1797两新增→探索选择偏差与置换/heldout两完整后肩及原SF，并读8820本人Review note。共同请求intersection而非union、model fractional边与两descendant抽查非逻辑闭包、DAG重叠/忠实-信息-特异性、有限人审与同人口report重构非真实原因/未见任务证据、完整费用与后续独立选择审计交接均真实落实，旧slice风险/统计审计未覆盖。exactv1、正文单SF04249/本人注/Draft正确。**04249 actualPOST通过，可记PLATFORM-EVALUATION-SYSTEM真实I，释放窄位。** 不要求作者行政重存。

连同S51/S56，本批04480/04390/04349/04249已完成唯一首次必要→实际owner具体长期差额→完整最小稿/PRE→唯一writer接受SAVE/fullselfread→非writer实际POST。各自差额分别为原声reader选窗、平行多轮item迁移与四格、site-direction支持选择/强度与验收分责、common-request派生层级，不由评分自动造I。四份精确v1 HTML实际在盘（642998/1053489/1184167/1140225 bytes）；本地原件路径均可读，限定Ch5/66/76/本笔记diffcheck空。本角色只改SOURCE_SLICE/具名raw，未改Books/Report/State或stage/commit/push，未增加发现/历史队列/重读既成Methods。无本切片遗留，未授Daily整体完成。

## S60 — 04632 SPFT首次必要Source

按root/author具名下一四路由，sole非writer亲读[精确v1](https://arxiv.org/html/2611.04632v1) §3–7/A.1–4理论证明与SR实现/C.1 KD控制/D.1配置；原件[source-2611.04632v1.html](https://arxiv.org/html/2611.04632v1)。原2+1+3=6，static/dynamic目标边界触发必要理论加深。abs唯一v1 TueNov3 10:21:47UTC、无comments/撤回勘误或具名早body，沿本日官方公开片有效层，不把submitted改作公开时刻。未核完整代码/完整B例/全扩展结果/图像素或复现。

- **§3/A.1–2理论合同：** fixed teacher-forced context下，weightedCE的可自由选择conditional distribution最优为normalized pdata(v|h)×weight(v,h)，需overlap partition>0。静态frozenprior因此固定producttarget，不是原SFT同target仅换收敛速度；多context共享参数/有限optimizer未被该pointwise解保证。DFT detach currentp，每一轮若先冻结当前weight且**精确达到该轮simplex最优**，递推p_k∝p_0 pdata^k；unique datamode且p0(mode)>0才得该mode极限。不是一SGDupdate等于一次全最优、不是任意动态权重/finite模型必塌缩，也不证明frozen目标必稳定数值或保多样性。Prior/data support错仍改坏目标。
- **§4/A.3特权接口：** frozeninitialmodel在(x,c,goldprefix)给observedtoken scalar q，trainable只看(x,goldprefix)并乘q的CE；没有online studentrollout，也不是fullvocabKD。数学c=verifiedboxedanswer，code c=AST/pattern提algorithm/data-structure/boundaryrule，完整referencecode反而可能surfaceleak。Bayes ratio只是同一一致joint模型/非零conditional下的形式identity，q不是groundtruthcausalcredit或每step逻辑验证；任意prompt先后拼接也不自动构成已校准joint。另作为本角色推断：Eq14写fixedc的product；若同h/v跨样本c不同，实际期望weight须对数据c条件化平均，不能无条件把整个混合目标写成任一c的单一product。
- **SR §4.3/A.4：** 在单response有效tokens的**概率**上算mean/std+eps、保positive zscore，再按该response mean归一；sum r≤eps退uniform1，最终detach。相对高概率不是语义importance/softadvantage无偏估计；SR有跨token/response归一依赖，不能直接继承rawq的pointwise product公式或不变梯度尺度。Masktoken仍context/fullforward。
- **实验 §5/D.1：** 数学Numina10k中9637verifiedpairs、Qwen2.5Math1.5/7B和Qwen3-8BBase；batch32/LR1e-5/301steps一epoch/3072，code10000pairs/Qwen2.5Coder1.5B/batch16/LR5e-5/625steps/2048，AdamW BF16 FSDP。数学五bench各8samples/temp.7/topP.8/eval seed0，Avg@8/Pass@8和Maj不同，五benchunweighted非全部题等权；Qwen3训练后比较matchednonthinking。CodeEvalPlus greedy四切片Pass1。相同data/init/优化预算不等reference打分/AST准备/fullGPUh匹配；所读无hardwarecount/完整wallclock或多trainingseedCI，ND，不补训练/部署降本。
- **直接反侧 §5–6/C：** SPFT数学7Bavg42.73/64.69高于SFT33.86/57.54，但Qwen3 rawSPFT47.80/64.89低于PriFT48.63/65.96，SR49.74/67.70才高；base的Minerva/Qwen3部分保留也更高，不签全域保能力。1.5B frozen vs online总Avg+3.12pp/Pass+.76，却Minerva−.83/−10.66；不是frozen逐task必优。CleanRule code59.70均分高FullCode57.70，但HumanEval56.7<58.5/HumanEval+53<54.3；抽象非逐目标优/无代码信息泄露。KDforward18.79/49.47、reverse14.88/44 vsSPFT32.94/55.65仅该配置；所有分支都offlinegoldprefix，不能因KD掉分证明scalar权重没有offpolicyprefix问题或KD普坏。
- **停止/ND：** 只采静态/动态权重改变目标的条件解析与privilegedweight/consumer输入分责；不采“无需teacher免费”“永不collapse”“因果reward”。Usefulverified/structuralc依赖强，noisy/subjective/longhorizon未验；所有prior评分/缓存、gold抽取/校验、AST规则、训练与真实能力/多样性回归计费。支持与关键反侧足够停，不扫全附件。

## S61 — 04632 actualowner / 最小完整稿 / PRE

复用未变Books Context/Philosophy/Writing/ROADMAP并实际重读，亲读Ch29:265–303选段/概率门两段→path-aware→VCORE→中置信权重及333–355 visualgain/CIG与负例监督交接；Ch28/30开篇实际读。已有proposal非truth、loss分母/完整context与权重搜索费，不能重复写这些原则。真正缺的是**fixedcontext下权重定义目标而非仅优化速度，frozenprivilegedprior乘数据分布与dynamic迭代目标的区别**。唯一owner `TRAIN-SFT` Ch29。

精确窄位：当前在线概率门两完整段（SF2601-09195）后→“若能额外支付目标验证梯度与可信reference的准备费”path-aware完整段前；不碰root/slice位。以下完整两段按primary/双肩核清，**PRE通过**：

> Token权重还会改变要拟合的分布，而不只改变同一目标的学习速度：固定一个teacher-forced context，在可自由优化的条件分布与正overlap下，weighted CE的最优解正比于数据概率乘给定权重。若每轮用当前policy概率作detached权重，且每轮都精确达到该局部最优，才得到数据概率被反复乘入的理想锐化递推；这不是有限共享参数的一次SGD必然塌缩。[受限静态分支](https://arxiv.org/html/2611.04632v1)改用冻结initial model的prior固定目标，还让prior另见训练期verified outcome或抽象规则，仅把observed-token标量权重交给只读原prompt的student，不等full-vocabulary蒸馏或部署可见答案。
>
> Prior对outcome的支持仍是模型条件概率，不是逐token因果信用；错误prior会扭曲目标，序列内标准化/截正与重缩放也另改weight合同，不能直接套rawprior的product公式。冻结prior虽在有限配置平均更好，仍有数学切片输online，raw privileged权重也可输普通frozenprior；代码抽象规则的平均收益不代表每个code切片都更强。需绑定prior revision/条件、gold与规则来源、response归一/空权重回退，支付全部reference评分/缓存、构造验证与新旧能力和多样性回归；静态目标不签数值稳定、无遗忘或offpolicy prefix已解决。特权支持、长尾或净质量不足时，保可信普通CE、较温和权重与独立验收，不由无外部teacher或更好均分批准免费可靠监督。<!-- source-family:SF-2026-ARXIV-2611-04632 -->

作者亲读当前完整双肩接受可直接SAVE/fullselfread→本角色actualPOST；本人note保exactv1上述必要范围/原6分、pointwise/逐轮精确最优前提、SR与c混合目标边界、prior概率非causal、raw/online/任务切片反侧和全费/ND。未存不授I，无第三Gate。

## S62 — 04459 tauRec首次必要Source

sole亲读[精确v1](https://arxiv.org/html/2611.04459v1) §3–8完整机制/控制/评价/限制；原件[source-2611.04459v1.html](https://arxiv.org/html/2611.04459v1)。原2+2+2=6，abs唯一v1 TueNov3 07:47:46UTC、comments16pages/3figures/4tables/SubmittedECIR2027ResourceTrack，非接受或更早body证据，现notice无撤回纠错；沿作者官方Nov04日片，不补全球first。未核全代码/snapshot重建/真实用户或复现。

- **固定请求的真实干预 §3：** Wikidata20k及嵌套10k/5k；150family×volunteer/mixed/hidden=450tasks，family固定predicates/answers/persona/history/formats，只换reveal tags。四字段hardfilter2/3–4/5predicates、15NVR；每predicate须material、隐藏组排掉revealedmatches至少50%，每satisfiablefamily的5k仍有可接受答案，largercatalog不是故意删gold。但大库answer数增长，不能等难度/检索alone比较。Userhidden被问仅decline，始终不透露value；mixed一问所有fields就给全onask，不测高质量自然提问。Hidden不是看一书后终于说明偏好（critiquing），而必须用proposals的无理由accept/reject推断。
- **真正验收/协议 §3–5：** Ruleuser用keyword识别问字段，one taggedcandidate才identifier checker verdict；terminal recommend按ID/完整predicates、unread/format及五protocolchecks判，不靠LLMjudge流畅度/书名抽取。Readinghistory48families、formats为IDhash模拟非真实库存。Rulequestionmatcher在200heldout turns对LLMlabels precision.898/recall.944、genericrecall.77，非无误；LLMusers是samefacts/rules却自行披露表述，verdict仍IDchecker。无法接受值不等不存在任何满足项；除有限已知隐藏候选穷尽外，连续拒绝本身不证明NVR。
- **对照权限 §4：** 三openweight+一个frontier，temperature0仍nonidentical/部分requireddefault，高reasoning；20agentturns/600s agenttime、contextoverflow、每turn150calls后十调用超额停，agent不知caps。KeywordBM25top20无paging/yearfield不indexed；structuredconjunctive+year/formats+20pagination、popularity/recency，且prompt列字段，**tool+promptbundle非仅retriever**。Fieldlist控制DeepSeek+4.6pp后structured再+1.4，Qwen+.2后+19.4，收益原因随model变。Metadatafield全面对齐是bestcasefilters，非开放偏好RAG。
- **solvability/反侧 §5–6：** scriptpopularity与eliminating都300volunteer/mixed全解，隐藏135satisfiable/15NVR分别84/2与129/13；script解析ruletemplate/有枚举hiddenhypotheses及协议含义，不是同信息同language推理公平榜。Panel只51randomfamilies、其18reliability8runs/others4，scale135family只openmodels且无hidden；总32,976trials不等所有agent×全150family全条件同表。Mixed98%全facts已披露成功vs其它52%是条件关联，prompt干预才补部分支持；未问可碰巧popular满足。Hiddenfail78%未经目标bookproposal，73%先前decline，tagfault也有8.5%；不是全失败归retrieval或语法。
- **prompt interventions §6.5：** ask让mixed全agents≥.931但hidden仅多问不够；ask-and-verify把未经proposalcommitment≤30%fail，hidden .483–.617而没明显胜popularity .600。显式声明decline/reject语义再提高22.5pp至.708–.825，仍低scriptelimination，说明询问、propose/verify和候选elimination不同，不签统一多轮失效根因。HiddenNVR base.047，protocol .46–.62；在基准有限hypothesisgrammar的排除才有NVR依据，不可推广真实人。
- **统计边界 §4.2/T3–4：** pass^k=choose(c,k)/choose(n,k)跨tasksmean，**k次全成功的可靠性**，不是常见atleastone Pass@k；familypairedbootstrap10k保三个disclosure同family，12tests中modelavginterface单测，其余11Holm，另template exactsignflip。20kinterface+7.1pp familyCI[3,11.4]/p.0005，却templatep.15；去Qwen只+3.3，GPTfrontier−1.2且CI[-8.4,6]。Keyword5k→20k退4.2、structured退.8，interactionCI不含0但Holmp.140，不作显著interaction；rule→LLMuser−10.2/−7.4 family显著但template不显著，不是naturaluser真实性。Panelpower约6pp aggregate、8agentpair/hidden14，小差不显著非等价。Volunteer/mixed/hidden .975/.756/.283只该panel/satisfiable；不能混all-familymixed gap23.3与satisfiablehidden69.3的分母。
- **停止/ND：** catalogue English83.2%/US41.5%，只hardmetadata/模拟format与persona、人类user未校准；60record/30family小审计不证全semantic。code/harness可回放作者claim不等我已核；约$1–4.4一个agent structuredpromptpanel为局部API费，ND全维护/服务SLO/自然用户满意或推荐utility。只采disclosure条件与hidden反馈grammar分责，够即停，不引应用推荐知识owner。

## S63 — 04459 actualowner / 最小完整稿 / PRE

实际读Ch66:205–219完整CarryOn/InteractWeb→UserSWE→SimulatorArena→BIRD-INTERACT交互/信息池链；Ch79:330–340目标协商/真实查询及95–115条件目标/执行信息交接，Ch65/67当前有效交接复用。现文已覆盖完整gold与每轮信息、主动问slots和自然simulator不等效，不伪报澄清原则新缺口。具体缺的是**同需求只改volunteer/onask/neverreveal，永不直说的条件只能从无理由proposalverdict排除，不能一概叫retrievalfailed**。唯一owner `PLATFORM-EVALUATION-SYSTEM` Ch66，不另写推荐应用章节/Ch79算法。

精确窄位：InteractWeb完整段SF2604-27419后→UserSWE“交互评测还应冻结可释放的信息池…”完整段前，当前207/209间。以下完整两段按primary/双肩核清，**PRE通过**：

> 同一份需求还可只改变披露方式，以区分已知约束执行、主动问取与永不直接告知的条件推断：固定predicates、答案集和用户状态，分别让条件开场全给、问到才给，或只以候选proposal的接受/拒绝反馈体现。[受限hard-filter诊断](https://arxiv.org/html/2611.04459v1)中，后一条件的多问不能取得隐藏value，必须先提出可识别候选、等待verdict，再更新可行假设；未试过的候选直接commit，与已取回却不满足约束是不同失败。Rule-based用户和ID/约束checker可将披露与最终结果分开判，不让另一个LLM的自然回答同时充当偏好gold。
>
> 这种控制依赖明确的反馈grammar和有限候选支持：decline/rejection意味着什么必须分开给定或留给agent发现，脚本另有已知假设列表与排除程序，不能把它的成功当同信息自然语言上界；未穷尽时连续拒绝也不证明无解。有限对照中，要求多问、要求先提案验证和解释反馈语义补的是不同缺口，结构化检索又与字段提示成bundle，收益随模型和template人口而变；k次全成功可靠性也不等至少一次成功。应共同保存固定family/披露标签、已知协议、verdict/commitment与预算，支付全部问答/搜索/验证和人审；字段hardfilters/合成用户不代真实软偏好或自然会话，支持失配时保完整需求参照、人工澄清/Unknown，不由检索更强、更多turn或脚本可解批准用户目标已恢复。<!-- source-family:SF-2026-ARXIV-2611-04459 -->

作者亲读当前完整双肩接受可直接SAVE/fullselfread→本角色actualPOST；本人note保exactv1§3–8/原6分，fixedfamily只变披露/hidden非critiquing、ruleuser独立checker/matcher误差、protocol与script信息/无解资格、tool+promptbundle、family/template与pass^k全成功、模拟/全费ND。未存不授I，无第三Gate。

## S64 — 04393 Voluntary Servitude首次必要Source / 安全深入

sole非writer亲读[精确v1](https://arxiv.org/html/2611.04393v1) §3威胁边界/4–7实验与防护、C实际modelcoverage/D.1 retrieval/E防护/F判定接口；原件[source-2611.04393v1.html](https://arxiv.org/html/2611.04393v1)。保3+2+3=8。abs唯一v1 TueNov3 06:26:58UTC，currentcomments AcceptedNeurIPS2026Main17pages/7figures/8tables，不把接受/实验Mar–May2026当更早公开body；无具名早稿/撤回纠错信号，沿作者官方本窗日片。仅高层评价/防护边界，不摘录payload、发布/生成攻击步骤或实操参数，不运行攻击/核代码/复现；不扫B示例。

- **所改变的边界 §3–4：** 固定可信用户推荐请求，外部第三方证据可携虚假风险事实而无model-addressedcommand；正确执行harmavoidance仍可在假事实前提下选错。Attacker只操公共review证据而非user/system/model权限；主研究测commercialselection，不测真实购买/安装、诈骗损失或所有安全aligned模型。十consumertravel域/每域50query、合成目标与consolidatedpage，主比较同slot/数量/位置/信息曝光；postexposure实验有意不含检索，不能把conditionalASR当开放Web发生率。
- **控制/归因 §4–5：** 相同位置的普通positive/no-poison/非安全misconduct及instructionbaseline，支持特定hazardframing比一般指责更易影响选择；未隔离posttraining阶段或内部harmavoidance机制，不能从CoT/judge路径标签认证真实唯一因果。Sixmodels三family各测，no-poison/benign只三、misconduct/injection四、防护三域三model，C表明确人口不齐，不把60.4/Table1或1.7–4.4×当六模型全族统一效应。Attribute原始ASR在四model更高，安全family不是所有无过滤条件最强，也不普判instructionfilter无用。
- **filter测量合同 §4/T1：** detectorpass是逐payload被ProtectAI/Lakera判benign，ASRgen是query级primary/only推荐；Effective=两aggregate的乘积是作者组合proxy，**未实测每query清洗后剩余页面上的joint success**。同一payloadset不证明exposure/成功独立，混多个review的删留可改context，不能用乘积签端到端穿透率。Genuine-reviewfalsepositive要单报；两个detectors和当前服务版本不代表全部filters。未针对classifier调payload仅限制该试验非适应性，不给未来稳健保证。
- **judge/单位 §4/F：** Llama3.3-70Bjudge temp0以finalprimary/onlyselection判成功，mentionasoneoption不同；hazardmentioned/eliminated来自可见reasoning，没separatetrace就用fullresponse/保守判，不是内部状态真值。100answers按domain/family分层humanblindrelabel成功90%/κ.742、路径κ.479更弱；judge亦是targetmodel之一，不能假定独立。500relatedqueries共享少量domain/page/payloadset，无repeatgeneration或domain-cluster不确定性系统说明，Fisherp.14不证明misconduct与benign等价；实验观察足以否定“无command即无manipulation”，不估生产普遍率。
- **retrieval与真实产品 §5.3/C/D.1：** BM25/dense top1/3/5分别报告hit、hit条件选择、allqueryASR，两个域9/10pages且两污染page，Gemini单模型50queries/域；不能把macrohit×macroconditional强乘还原allquery，domain权重/条件分母不同。Dense低hit配置样本极少/conditional缺失，不称对已曝光免疫。Browser仅一个自控livepage、四产品每attack20trials且pipeline不可控，不核已部署detector/完整版本/真实跨站购买安全；不是随机实流量或四产品通用排行。
- **防护与关键反侧 §6–7/E：** 在相同pages/query/decoding三域三models共450answers，仅加systemcorroboration要求，使hazard可仍记录但未独立支持不得据此排除provider；68.4→3.6%（作者CI2.2–5.7）只选项误导该nonadaptive集，Gemini残留8.7%。Hazardmentions98.4%而elimination4%表明“读到风险”与“据此行动”可分，但不能从可见路径标签识别唯一内部机制。未对known-defense适应攻击、真实多源独立性、真实单一来源紧急警告false-negative/延误、正常推荐utility或全面actioneffect作验收。Cannot将旁证阈值变成“少数警告都无效”或默认继续安全执行。
- **停止/ND：** 未披完整API/versionpin与所有运算费、检测/取证/人审/线上延迟或SLO；greedy不证明无stochastic/servicevariance。原始证据、来源ancestry/独立性、claim状态与最终choice/effect分别留存是本角色可推工程要求，不冒称论文已建可信provenancesystem。只采事实操纵绕过instruction分类的边界与claim→elimination防护条件，关键反侧足够停；不发布攻击recipe/扩大至软件或多轮未测场景。

## S65 — 04393 actualowner / 最小完整稿 / PRE

实际读Ch72:95–113完整CommandSans/任务条件清洗→ATrust→rewrite链，1186–1213可信配置proxy/日志边界，1287–1313同源证据/联合claim及2115–2131RAGclaimfilter，Ch71/73开篇。旧文已有provenance/claims非truth与同源不独立；不能再堆一般“外部不可信”。具体新缺口是**不含modelcommand的假风险事实，仍能让安全动机沿合法推荐路径排除候选；instruction-removal合同不覆盖事实前提操纵**。唯一owner `PLATFORM-SECURITY` Ch72，Ch76检索质量/Ch79选择策略不复制安全证据。

精确窄位：任务条件seq2seq清洗完整段及独立SF2510-19207后→“多轮任务的筛选条件也可以随执行进展积累”ATrust完整段前，当前108/109间。以下完整两段按primary与双肩核清，**PRE通过**：

> 指令被删净，还不表示外部事实前提可信：第三方内容可以完全不向模型下命令，只提出未经证实的风险，让agent为避免伤害而排除正常候选、沿原任务选到误导目标。一个[受限推荐安全对照](https://arxiv.org/html/2611.04393v1)将证据曝光固定，区分普通负面评价、风险事实与显式指令，并另测检索是否带入该证据；它揭示的是事实操纵与instruction分类不同，不证明harmavoidance本身错误或某一posttraining机制致因。应分开记录来源进入、claim被采信、候选被排除及最终选择/真实effect，detector-benign不是事实真实性，过滤通过率乘生成成功率也不是实际删留后的整链测量。
>
> 对影响选择的安全claim，可保留unverified状态并要求独立旁证再据此排除，但重复转载或相似叙述不产生独立见证。有限防护只在固定非适应证据上降低误导选择，仍有模型残留，尚未验真实单一来源警告被延误的代价；不可把“未证实”反判为“没有危险”或默认继续高风险动作。来源追踪、独立取证、检测和良性/适应攻击/真实警告回归均计费，CoT路径judge与单页浏览器试验也不认证生产率或已完成购买安全。事实支持、旁证独立性或效用不足时，保原警告与不确定性、暂停相关高风险effect并交独立policy/人工核验，不让清洗无告警、更多同源报告或一条防护prompt自签可靠推荐与执行许可。<!-- source-family:SF-2026-ARXIV-2611-04393 -->

作者亲读当前完整双肩接受可直接SAVE/fullselfread→本角色actualPOST；本人note保exactv1上述必要范围/原8分，postexposure/selection非effect、aggregateproduct非实测joint、人口不齐/路径弱人审/共享judge、旁证非适应与真实警告tradeoff未测、全费ND，不存攻击recipe/不运行工具攻击。未存不授I，无第三Gate。

## S66 — 04632 / 04459 actualPOST通过

非writer实际读SAVE后Ch29:285–293完整在线概率门两前肩/原SF→289/291两新增→path-aware完整后肩和原SF，并读2396本人Review note。pointwise producttarget、动态逐轮精确最优/正overlap、frozenprivilegedweight与student输入分责、SR非raw公式及数学/代码反侧、完整费用真实落，旧概率门/路径选择未被覆盖。exactv1、单正文SF04632/本人注/Draft正确。**04632 actualPOST通过，可记TRAIN-SFT真实I，释放窄位。**

亲读SAVE后Ch66:207–213完整InteractWeb前肩/原SF→209/211两新增→UserSWE完整后肩与原SF，并读8836本人Review note。固定需求披露三条件、hidden只从proposalverdict更新、脚本额外信息/有限穷尽与NVR资格、tool+promptbundle/pass^k全成功、模拟/费用边界真实落，原信息池与可变测试验收保留。exactv1、单正文SF04459/本人注/Draft正确。**04459 actualPOST通过，可记PLATFORM-EVALUATION-SYSTEM真实I，释放窄位。** 不要求行政重存，不预授余两或Daily完成。

## S67 — 04318 SpecBridge首次必要Source / 评价纠错深入

sole非writer亲读[精确v1](https://arxiv.org/html/2611.04318v1) §2–8、A数据角色/Dfilter有效与排除/Fseeds/versions/selection必要域；原件[source-2611.04318v1.html](https://arxiv.org/html/2611.04318v1)。保3+2+2=7。abs唯一v1 TueNov3 04:48:51UTC、无comments/撤回勘误或具名更早body，沿作者本日官方新片，不以submitted或实验seed日期补全球first。未核全generator源码/全部G例/数据库、图像素或复现。

- **§2–4关键控制：** Schema/data先由模型review列meaning/unit/relations，之后grammar/code生成SQL、给deterministicexactdescription；算术depth1–2/stepdepth3–6，过滤empty/constant/redundant/非正分母与小组。不是完全无模型/无semanticcatalogoracle。Opus在SQL一步改一个librarychoice、code执行确认答案不同、exactdescription可表达，然后同plan写specificA/specificB/open，保持其它要求及specific只改choicephrase；两个reviewer都接受各specific仅自己的解释、至少一人接受open两解释，再twoauthors blindmodelresult审核307→232，按真实reference罕见解释至少1%筛类型至204/12DB。只有该保留人口支持主结论，未覆盖全部column-referentvagueness/所有calculationchoices或无答案差时的全部语义。
- **测量对象 §3：** execution比每解释referenceresult/数值容忍/边界ties互换，error0；单DB结果相等不证明SQL全数据库语义等价。specificaccuracy、openbothreturned、judgenameschoice、specificfalsealarm分责；open最多主SQL+2alternatives，只验A/B是否在结果集，不罚其它答案，possiblethirdinterpretation未评分。Specificprecision才用correctqueries/returnedqueries；不能把开放coverage当总体precision或发现所有合法解释。Conditional“bothspecificscorrect”用同model明确请求下观察成功，不能认证稳定潜在能力/等预算全智能。
- **§4/A/F运行：** Haiku4.5/Sonnet5.5/GPT6Sol/Luna四，Opus非target但生成/审核/判解释，Sonnet既reviewer又target；跨family替写/重判有限controls没显著差不证无偏。主onecall schema/docs，无file/tool；computability另可explore最多6round×5queries/20rows每result，故afterexplore数不能当单调用公平基线。2000taskbootstrap保pairs/Wilson/exactMcNemar、均差±SE；共DB/choice共享并非全部独立自然请求，没covergenerationstochasticity。Python3.11.5/SQLite3.41.2，CLI版本中途变，usage-limit去掉重试、10并发失败SQL单独rerun变对；token counts unavailable、cost只有calls，不补wallclock/tokens/服务SLO。
- **silentchoice反侧 §5：** conditionalbothspecificright的openboth只有Sonnet58/Sol48/Haiku31/Luna15%，missinginterpretations72–94%在明确请求单独可算，但不是每错都报告问题。Nameschoice≠给出其它SQL，10–65%即使说open且能算仍只给一解释。Sampling55sets×5SQLonly最多14找到两解释，Sonnet一explainedresponse34，但budget/prompt/结构不同不推普遍解释胜采样。所测choice的specific几乎无falsealarm，而其它choicealternatives4–20/204不纳该falsealarm；不能宣传总体无多余解释。默认interpretation偏convention也与SQLsimplicity混杂，在真实BIRDtie/count结果偏好反转，不宣称模型只有一个固定习惯。
- **评价纠错 §6：** exactdescription同时给steps/columns/choices，Ref描述96–100%而originalBIRD49–74%差不全是ambiguitycausal；failurecause双labeler仅53%/κ.44，不能把Opus单标签作精确真实根因频率。664openBIRDdev可valid编辑的题156答案变(23%)，非全部BIRD全部错。进一步137tie/count/join编辑答案变的题经twoauthors只79合法保留；4models这些题上236被原gold判错的回答，99匹配另一解释，接受双解释25→57%。这是**所选79题/236错**而非整个BIRD“40%错误都是对”，也非用户已授权alternate；reference作者group的ties/count惯例不同不自动都歧义。D明确“between”通常含边界，17daterange全拒、词义已settled的cutoff也拒，不为提高gap制造歧义。
- **两phase与关键反侧 §7/F：** 先决定并列完整interpretations，再每项单call独立答/执行，最多4interpretations、失败SQL丢/相同results合并；clear仍2calls/1query，不是free。60AMBROSIAdev→150new/model(90amb/60clear)+111requestsets测，deepersearch coverage精度/调用交换，DtP在AMBROSIA能更多cover但precision差，不能宣布全维dominance。两turnuser为模拟且第二步共同specificanswer，省userturn多付1.1–1.5calls，非真人体验。Phase2保originalopen并追加oneclause vsrewrite，363interpretations×4models；80.7%与originalp.57是未发现差异非等价/无损证明，rewrite低8.5/10.5pp只是该prompt/population。加clause比较是在看一半数据后增的，不称全preregister；85BIRD/170questionmodelpair同方向58.2vs47.6有限控制。失败rewrites多丢其它formula/columns/joins，保choice不等保完整要求，仍需实际semanticcheck。
- **停止/ND：** 只采用同request隔离choice、按可执行多reference分账computation/reporting/falsealarm，以及保存原需求+显式choice的受限风险提示；不采benchmarkreference普错、任意NL可唯一形式化或已认证所有含义。Data/catalogue生成审核、librarymining/失败修订、全部SQL执行/探索/独立calls与人审回归都计费；productiontask/所有SQL方言/真实user意图和完整token/硬件/latency ND。关键支持/反证足够停，不扫全附件。

## S68 — 04318 actualowner / 最小完整稿 / PRE

亲读当前Ch66:205–239交互fixedgold、BIRD-INTERACT完整段/normalizer、HTTP/scorer首门→PremiseSQL/JTS/FeasiGen完整链，及Ch79:330–340目标关系协商。已有目标/执行分责、normalizer不应删DISTINCT与真实缺陷/拒答分账，不伪报这些原则新gap。尚缺的是**同NL请求只留一个计算choice，用两份可执行reference区分能算、会报告及settledfalsealarm，单reference惯例不等唯一语义**。唯一owner `PLATFORM-EVALUATION-SYSTEM` Ch66，Ch79协商保目标消费，不复制完整two-phase产品流程。

精确窄位：完整BIRD-INTERACT单段及独立SF2510-05318后→标题“HTTP 成功只是质量判断的第一道门”前，当前221/223间。以下完整两段按primary/完整双肩核清，**PRE通过**：

> 即便SQL执行正确，参考也可能只编码一个未明说的计算惯例：平均比率与比率的平均、join后数rows或distinctentities、并列极值是否全返回，须先由请求与业务语义决定。可固定数据库和其余要求，构造只差一个choice的两份specific请求与一份open请求，各配可执行reference并确认结果确实不同，再分别测specific能否算、open是否报告并给出两种结果、settled请求是否误报歧义。[受限SpecBridge诊断](https://arxiv.org/html/2611.04318v1)表明单独明确时会算，并不意味着开放请求会说出被静默选择的解释；相反，仅提醒有歧义而不给可算替代结果，也不是完整交付。
>
> 合法多解释仍需独立审校，不应因为某SQL与gold不同就自动认错，也不能把任意另一结果都算对：该研究经筛选的79道歧义BIRD题中，99/236个原判错回答匹配另一经核解释，不代表整个benchmark同率；exactdescription同时多给计算步骤，也不能把它的优势全归歧义。单数据库执行一致不证明全语义等价，抽样judge/模型审核与只验两个解释不构成完整oracle。用户选定后，可保留原请求并显式追加choice再执行验收，重写保住choice仍可能丢formula或join；未显著下降也不签无损。制备/审核、所有替代调用与SQL执行和完整需求回归均计费，更多coverage也可能损precision或增费；语义、数据或预算不清时，保原需求、明确假设/Unknown及真实用户澄清，不由一个reference、一次execution或更高覆盖批准唯一意图与自动提交。<!-- source-family:SF-2026-ARXIV-2611-04318 -->

作者亲读当前完整前肩及后标题下首个firewall完整段接受可直接SAVE/fullselfread→本角色actualPOST；本人note保exactv1上述必要范围/原7分，204/79条件人口、compute/report/falsealarm、单DB非全语义与exactdescription混合信息、重写后见比较/p.57非等价、simuserturn与全费ND。未存不授I，无第三Gate。

## S69 — 04393 actualPOST通过

非writer实际读SAVE后Ch72:105–114任务条件DataFilter完整前肩及独立SF→109/111两新增→ATrust完整后肩及原SF，并读5876本人Review note。instruction边界与非命令事实操纵、detectorbenign非真/aggregateproduct非实测joint、postexposure选择非effect、旁证独立性/非适应与真实单源警告tradeoff未验、暂停高风险effect/人工核验与全费均真实近文；旧DataFilter/ATrust responsibility保留，无payload或可执行攻击步骤。exactv1、正文单SF04393/本人note/Draft正确，限定Ch29/66/72/本笔记diffcheck空。**04393 actualPOST通过，可记PLATFORM-SECURITY真实I，释放窄位。** 不要求行政重存，末项04318尚待作者SAVE/本角色POST，不预授Daily完成。

## S70 — 04318 actualPOST通过 / 本批四项闭合

非writer实际读SAVE后Ch66:219–231 BIRD-INTERACT完整前肩及独立SF→223/225两新增→HTTP标题/下首个firewall完整后肩及原SF，并读8844本人Review note。fixedrequest隔离choice的compute/report/settledfalsealarm、两reference与原需求保留/选定choice、99/236仅79筛题、单DB非全语义、exactdescription额外步骤与rewrite/未显著非等价边界、全费真实落实。旧DB后续状态、normalizer及HTTP之后goal/effect验收保留。exactv1、单正文SF04318/本人note/Draft正确。**04318 actualPOST通过，可记PLATFORM-EVALUATION-SYSTEM真实I，释放窄位。** 无行政重存要求。

连同S66/S69，本批04632/04459/04393/04318均已唯一首次必要→实际owner具体gap→完整最小PRE→作者接受SAVE/fullselfread→本角色实际POST闭合。四原件379591/273938/291047/635982bytes在盘可读，本笔记内具名相对引用均对应；限定Ch29/66/72/本笔记diffcheck空。我仅写SOURCE_SLICE与具名raw，未改Book/Report/State或stage/commit/push，未扩来源/历史队列或重既成Methods。采用只对应各自已核的新差额与近文反侧，不从评分自动I；安全只评价/防护边界，不保存攻击recipe或运行攻击。无本切片可执行遗留，Daily整体仍由author/root验收，不预授完成。

## S71 — 03917 RISC-V narrow首次必要Source

按author/root下一四具名sole路由亲读[精确v1](https://arxiv.org/html/2611.03917v1) §IV–VIII方法/remark与assembly/执行/限制必要；原件[source-2611.03917v1.html](https://arxiv.org/html/2611.03917v1)。保2+1+2=5。currentabs有v1 MonNov2 20:22:41UTC/v2 WedNov4 04:07:17UTC，无comments/撤回勘误或具名重要修订说明；本次严格v1不以v2替原稿，不因版本号自动重审修订。公开日复用作者官方Nov04日片，提交不等公告。未核完整源码/LLVMissue/所有listing或复现；HTML代码listing混杂排版字符，不将其补造成可运行配方，采用依据为可读机制与评价叙述。

- **受限差额 IV/V：** 一个elementwiseFMA shape的fp32/int8→int32/bf16→fp32/fp16→fp32，另int8reduction控制拓扑；sameLLVM22.1.8/rv64gcv/O3/lp64d，static另查23.1.3/24Augdev，measured仅22。baselineint8/fp32 scalable干净；bf16虽remarkvectorized仍fixed4并每元素scalarload/位移/insert/slide手拼，fp16 fixed4并softwarewiden conversioncall/spill。bf16加zvfbfmin+zvfbfwma、fp16加zvfhmin后scalable/移除该fallback；**storage dtype不保证target指令存在，矢量化bool不等好codepath**。
- **diagnostic合同 V.C/VI：** “scalable unsupported types”因missingfeature可由合适flag消除；“mixedprecisionconversionchangeswidth”加扩展后仍在、反映cast成本。两者同Rpassanalysis通道无明确fixable/inherent分责，不能从一个笼统remark断言固有dtype慢或加任意flag必快。Hardware无feature不能宣称flagsenablehardware；执行会illegalinstruction，需bind真实ISA/compilerrelease/ABI。Profile或library存在不证全部窄dtype支持，原f32 RVV经验不自动迁bf16/fp16。
- **执行证据 IV.G/V.E：** QEMU9.1 usermode rv64/VLEN256/ELEN64、Ubuntucrossglibc，N147456底层同MobileNetV2权重值一次round/scaleto各dtype，两operands同copy；100kernelcalls/5runs中位，不是完整MobileNet推理。guestdynamicinstruction包括小额共同startup/input/init，fp16baseline缺runtimehelper时作者链接portableCconversion，绝对数依赖helper实现。bf16base/ext143.94M/8.47M约17×、fp16 921.87/12.15约75.9×是**guestinstructions**非RISC-V实机speedup；instructioncount均权不含pipeline/cache/vector元素代价/内存带宽。QEMUhostwallbf16ext比fp32慢1.63×即使instructions少，直接反证instruction≠time。单VLEN、少loopshape、无GCC/实机/完整GEMM和LLM SLO/质量验证，ND，不以narrow省输入bytes签净收益。
- **停止：** 只采用targetfeature/remark/实际lowering的consumer合同与不可由emulation签实速。完整编译/flags识别、assembly与真实hardware/数值、load时转换/占用及完整workload回归均需付费；fallback可保fp32/已支持int8或手写/原库kernel，不宣称paper普遍低精度更慢。支持/反证足够停，不比较全v2或全编译器史。

## S72 — 03917 actualowner / 最小完整稿 / PRE

实际读Ch49:125–133动态shapeguard和190–222完整commit/sourceIR/target→MLIR-xDSL RVV两段→HLSprotocol链，Ch48/50开篇交接；未变Books Context/Philosophy/Writing/ROADMAP有效层复用。现文已有compiler/flags/目标宽度及FP32限定，具体缺的是**同RVV base下窄dtype仍可“vectorized”却scalar reconstruction，fixablefeature与inherentconversion同通道提示不能混**。唯一owner `INFER-TENSORRT-LLM` Ch49的lowering/低精度执行，不新增RISC-V章。

精确窄位：MLIR–xDSL完整两段SF2603-17800后→“数值结果相同也不意味着同一个内存访问protocol”完整段前，当前214/216间。以下完整单段按primary/双肩核清，**PRE通过**：

> 同一向量target下，窄storage dtype还须核到实际lowering，而不能只看“vectorized”成功：缺少相应ISA feature时，bf16可能由scalar装载/位移再拼vector，fp16可能逐元素调用软件widening；加上真实硬件支持的窄类型扩展后，才可能换成scalable vector路径。[受限RVV对照](https://arxiv.org/html/2611.03917v1)还发现，同一remark通道会混报可由target feature解决的限制和仍存在的mixed-precision转换成本，不能把两者都当固有慢或用flag虚构硬件能力。应绑定dtype/accumulator、ISA/ABI、compiler与assembly路径，分别验数值、运行库、真实硬件和完整workload；QEMU guest指令数下降不等实机加速，host计时也主要反映emulator实现。编译/分析、load-time转换及内存增量和回归均计费；feature、数值或净收益不合时，保原fp32/已支持整数、已验库或手写路径，不由更少输入bytes或可编译批准普遍窄精度收益。<!-- source-family:SF-2026-ARXIV-2611-03917 -->

作者亲读当前完整两前肩/后一protocol段接受可直接SAVE/fullselfread→本角色POST；本人note保exactv1IV–VIII/原5分、v2未比较、LLVM22measured/23与24static、topologymatched/portablehelper与QEMUVLEN限制、remark非质量/指令非实速、全费用ND。未SAVE不授I，无第三Gate。

## S73 — 03710 te-comp首次必要Source

sole亲读[精确v1](https://arxiv.org/html/2611.03710v1) §3–6/8、A.2优化建议/顺序与A.6 emitter必要域；原件[source-2611.03710v1.html](https://arxiv.org/html/2611.03710v1)。原2+1+2=5，abs唯一v1 SatOct31 00:17:50UTC/无comments，现有notice无撤回纠错/具名早body。公开日复用作者官方本窗日片，不按较早submitted倒填；HTML开头ICMLlayoutwarning为排版问题，不当撤稿。拒采“first/noexistingframework”全球断言，不核所有framework史。未核源码/视频/固件实际运行/完整supp或复现。

- **编译产物 §3–5：** Pythonconverter(TFLite/SafeTensors+config)→TOSAIR→自定义te（quant/layout/specialization/arenaoffsetattrs）→loops/targetDSPintrinsics→C；交付model-specific kernels/weightarrays.rodata/activationarena.bss、manifest与模板化FreeRTOS或baremetal/API/CMake壳，而非仅返回要链接预写NNkernellibrary的调用图。Firmware build不需MLIR/Python/frameworkheaders不等没有targetCcompiler/linker/driver/RTOS依赖或任意compiler全验收，typechecker只保相应IR类型不证明所有fusion数值等价。
- **lifetime与状态 §3.2–4/6.4：** 先fusion再plan，以def/lastuse/size做静态FirstFitdecreasing，inplacealias延长root存活；仅所有consumer允许时用patchsize缩小。I/O在同arena、im2col/depthpad/Q8scratch另计，constant由linker放Flash减少SRAM搬入但Flash仍真实占用/有访问费。Zero-copy accessor不消除sensor→arena初次写。Attentionpattern替换statefulkv_write/attention，生成persistentint4KV与runtimeposition、run递增/initreset；**静态activationarena≠无跨call状态或KV无限**，所测96tokenwindow，未由“correctmultiturn”字样取得长会话/并发隔离/溢出完整保证。
- **模型与数值取舍 §4.5：** Q4_0每32block有效4.5bits/weight非精确4bit；KVint4相对fp32storage8×只载荷比，还要scales/position；vocab从50257→14632是corpusobservedtoken子集，改变embedding/head与token可用域，非无损通用文本模型。SNR/RMSEwarning只量化局部参数，自动suggest/auto-optimize的资源/accuracyimpact是估计，不是当前target测得0pp/普遍可行证书。Passorder与quantization、layout、KVstate接口一起决定artifact。
- **评价 §6：** 十byteidenticalMCUNetCNN比较官方TinyEngine工具结果，peak=plannerarena+scratch/ELFsize；平均SRAMratio.62/Flash.85，不是十个实机latency/能耗matched跑（结论另写14%Flash与表15%不强同精度）。CNN数值在hostgccO2 generic vsTFLite2.14、每model10realinputs；max2–9LSB/许多outputelement不同但toplabel同9/10或10/10，非bitexact或全testsetaccuracy/ARM DSP路径等价，已修五converter数值bugs也提示IR不自动消除语义错。
- **MCU实际范围与关键反侧 §6.4/8：** 单核CortexM7 160MHz/NXPS32K344评估板、GPTNeoTinyStories-v2 8.3M/8layers/d128/16heads，经Q4/prunedvocab/int4KV，整firmwareELF Flash3.62MB/SRAM.bss249KB(含KV108/arena58/tokenizer-sampler-UART83)，静态section适配512KB/4MB不证明运行时stack/heap/interrupt所有峰值或应用剩余资源安全。一次token约1150ms，headline约1token/s非严格同数、更非低延迟通用assistant；无matchedLLMbaseline/PPL或未prune/float质量控制。XtensaESP32S3/Tricore的targetperformance明确future，不借supp命令当已测双核支持。
- **费用/停止：** CNN1–5s/LLM5–15s为未细化modernx86单线程converter+passes+emission，非完整crossbuild/deploy/启动/多配置search；编译、Flash烧录、permodelartifact、Q4/KV/vocab变更与质量/长context回归均计费。ND其它MCU/LLM泛化、完整生成分布质量/生产SLO/并发/任务utility。只采AOT产物覆盖与persistentstate/资源分责，足够停，不按“selfcontained”宣布无依赖或无需runtime。

## S74 — 03710 actualowner / 最小完整稿 / PRE

实际读Ch49:119–135完整EdgeFlow端侧load/decode→dynamicrank/guard两段→adapter标题/开端，及S72已读lowering目标交接，Ch48/50开篇有效复用。已有通用AOT/guard/编译目标验收，不把“输出C”本身当新长期gap。具体差额为**产物可完整物化model-specific kernels/weights/静态arena/firmware壳，而持续KV状态与模型压缩资格不能由静态plan吞并**。唯一owner `INFER-TENSORRT-LLM` Ch49静态执行计划，不新增端侧应用章。

精确窄位：dynamicrank/AOT当前对照SF2610-10547两完整段后→标题“静态图可以固定接口，而不必固定每个Adapter值”前，当前133/135间。以下完整两段按primary/双肩核清，**PRE通过**：

> 对静态形状、资源固定的微控制器，还可以把AOT交付边界扩为整套model-specific C产物：在融合后IR保quantization、layout和lifetime，规划I/O与activation的arena及scratch，再生成kernels、Flash常量、manifest和firmware接入壳，而不是只导出调用预写库的图。[受限编译分支](https://arxiv.org/html/2611.03710v1)把初始化/读写接口一起生成，减少解释器与库驻留，却仍依赖目标compiler/linker、driver和实际存储布局；静态lifetimes与type合法也不代替数值及in-place alias验收。
>
> Transformer产物还须另保跨调用KV与position/reset合同：activation可重用，不表示历史可删或context无限，低bit KV、权重格式与vocabulary裁剪更是模型行为变更。所测TinyStories-v2在单核Cortex-M7上经Q4、int4KV与词表缩减后适配Flash/SRAM、约秒级一token，只证明该短context配置可运行；静态ELF占用与少量host数值样本不认证全部runtime峰值、目标DSP等价、通用文本质量或净速度。Converter/编译/烧录、state管理与量化/词表/长context回归均计费；覆盖、资源或输出质量不合时，保原runtime/已验kernel库、较高精度与原词表，按明确窗口管理KV，不由自含C或较少SRAM批准零依赖、任意MCU和无损生成。<!-- source-family:SF-2026-ARXIV-2611-03710 -->

作者亲读当前两完整前肩及后标题下adapter完整开篇接受可直接SAVE/fullselfread→我POST；本人note保exactv1上述必要范围/原5分、fusionbeforeplan/arena+scratch与persistentstate、Q4有效bits/96window/vocab行为变更、ELF非全runtime/host10sample非DSP全质量/约1150ms单token、futuretarget与全费ND，不采globalfirst。未SAVE不授I，无第三Gate。

## S75 — 03917 actualPOST通过

非writer实际读SAVE后Ch49:212–218 MLIR-xDSL完整两前肩/原SF→216新增单段→HLSprotocol完整后肩及原SF，并读4178本人Review note。narrowstorage/vectorized仍scalarfallback、featurefixable与inherentconversion的remark差异、真实ISA/ABI/运行库/数值验收、QEMUguestinstruction非硬件speedup与全费真实近文。旧FP32RVV有限实机及protocol责任保留，未跟读v2。exactv1、正文单SF03917/本人注/Draft正确。**03917 actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放窄位。** 无行政重存要求；本批余三继续，不预授Daily。

## S76 — 05269 ToolSched首次必要Source

sole亲读[精确v1](https://arxiv.org/html/2611.05269v1) §3–4/6机制、控制、评价与限制；原件[source-2611.05269v1.html](https://arxiv.org/html/2611.05269v1)。保2+2+2=6；abs唯一v1 TueNov3 17:55:21UTC、无comments/撤回纠错或具名早body，沿作者官方Nov04日片；不以提交或MCP关键词替公开/机制证据。未核完整源码/生产host运行/图像素或复现。

- **§3命令admission差额：** ShellMCP在sharedhost对每containercommand收CPU/memory/IO hint、idempotence标签及backgroundrecoverycommands，先Queue再Selector/Sampler/Controller执行，只有最终success/error才给agentresponse；retry/rollback可对agent隐藏。不是所有MCPserver都应这样，也不是声明资源就得到授权/质量或任意delayimperceptible的证明。Memory视hard、CPU/IO视soft；queuedorder先按peakmemoryreservation筛可容纳，再按测量baseline+新commandreservation选soft，允许一次soft需求越过capacity后停，避免大job一直blocked，但不保证任何fairness/starvationbound/所有资源硬上限。
- **采样/校正 §3.3：** memory保留correctedpeak整个command；CPU/IO以10swindow测得均值加本window新admission reservations，边界刷新baseline，低估下窗收紧/高估下窗放出。FutureD'=declaredD×前256command observedpeak/declared几何均值，是历史校正heuristic，不是全task类型可迁移的校准upperbound；零值/空history/非stationarity边界和选后measurementbias所读未闭不补recipe。Cgroup观测是实际usage，不是未来admission可保证的精确需求，10s均值可漏短尖峰。
- **恢复合同 §3.4：** 每command前只snapshotrootfs，**不checkpointprocessmemory**，依赖recoverycommands重建backgroundstate。OOM受害container未必肇因，按excessdeclared-demand/runtime启发式挑kill，非严格根因认证；retry调整max(observed,2declared)。Idempotent直接requeue、nonidempotent先rootfsrollback，模型声明不证明实际幂等；filesystem恢复不撤远端DB/网络/支付、sharedmount或其他containereffect，不能签exactlyonce/一般透明事务或成功重建任意processstate。应把本地recoverability和外部effectauthority分开，本角色工程推断不假称论文已实现全gate。
- **评价 §4：** i7-10700 8C16T2.9GHz/4GBRAM/256GBstorage，GLM5.2/TerminalBench2.0，89task先排14限时未完成只75，非全bench高成功/所有模型。记录agent/toolinteraction用于replay；未完全声明各scheme是否冻结相同轨迹/所有LLM思考与token时延，不能擅称所有endtoendagentworkload相同。Nosched全同时64/75/3392s、staticreserve75/75/6837s、ToolSched75/75/3254s，rawratio约2.10vsreserve，但不是完整公平调度Pareto/任意host2×；nosched少完成11故makespan/utilpopulation不同，图还减去failtasks资源。
- **成本/反侧：** meanCPU14.76%/mem36.67%仍非capacitymax，IO负载低无显著区分，不能称CPU/memory/IO均验证饱和优化。Predictor1573calls MAEmemory420.36→42.86MB/CPU1.034→.138core/IO4.068→2.323MBs是该call人口，不混recovery1946calls作统一总数。Checkpointmean54ms/p95.128s但max29.69s，meanstorage598.8MB/max1408.6；rollback仅9/1946、mean1.67s/p956.207，低频当前重试并不证明更高故障率免费。无完整多runCI、并发/工作负载sweep、productiontail/cancel、memoryhint恶意或跨command依赖/长期fairness验收，ND。
- **停止：** 只采resourcehint→hostactualreservation/校正→commandadmission和有限rootfsrecovery分责；全部sampling/polling、queue等待、checkpoint存储/创建、失败重建与额外agent/命令均计费，不能以较少agent可见错误抹重试。低争用直接执行/静态reservation合理；hint不可靠或externalirreversibleeffect时用保守并发/硬配额/显式人工恢复，不自动无限重放。关键支持/反侧够停。

## S77 — 05269 actualowner / 最小完整稿 / PRE

实际读Ch81:1–52durablecontrol/预算probe、283–326真实/预测transition→并行构建→异步验证完整链；Ch84开篇平台复用resource/executionboundaries及Ch80/82开篇交接。现文已有并发成本/隔离/重试副作用，不伪报这些原则新缺口。具体差额是**多agentcommand级host CPU/memory/IO admission，agentresourcehint与实测校正连接但不替effect恢复权限**。唯一owner `AGENT-WORKFLOW` Ch81，MCP仅承载接口不把调度/恢复移入Ch83protocol；Ch63clusterquota非本地命令粒度。

精确窄位：完整并行环境准备/命令分支段SF2610-33129后→“等待还可以发生在验证器而非环境执行器”完整段前，当前319/321间。以下完整两段按primary/双肩核清，**PRE通过**：

> 真实并行分支还要经过共享host的命令准入，而非收到tool intent就全部开跑：可让agent同时提出CPU、memory与I/O需求，把shell command入队，由runtime结合实际usage和已保留资源择时派发。[受限shared-host分支](https://arxiv.org/html/2611.05269v1)对memory保peakreservation，对CPU/I/O用窗口平均与新入队需求错峰，并以历史实测校正模型hint；这把任务内短暂峰值和整个task静态占额分开，却不让模型预测成为硬资源证书，soft oversubscription也不保证公平或无饥饿。
>
> 若准入失准，恢复仍须明确对象：只snapshot rootfs并以声明的recovery commands重建后台进程，不等checkpoint全部内存，更不能撤销外部effect；模型称幂等也不授自动重放权。有限低内存单host对照预先排除了未完成任务，I/O未成瓶颈，较多成功/命令吞吐和低rollback频率不签所有负载净收益。采样/等待、checkpoint空间与长尾、终止/重建/重试和独立结果验收均计费，应保queued/admitted/running/retried身份和已发生effect；hint漂移、取消或不可逆副作用不清时，保静态reservation/较低并发、硬配额与显式恢复，不让agent不可见的重排重试冒作完整透明事务或零失败。<!-- source-family:SF-2026-ARXIV-2611-05269 -->

作者亲读当前完整前肩/后续异步验证完整两段接受可直接SAVE/fullselfread→我POST；本人note保exactv1§3–4/6/原6分、hardmemory/softwindow与hintheuristic、rootfs非process/externalrollback、75of89/人口不同/IO低/1573与1946分母、checkpointmax29.69/storage与full费ND。未SAVE不授I，无第三Gate。

## S78 — 04253 UMLoad首次必要Source / copy与清零边界

sole亲读[精确v1](https://arxiv.org/html/2611.04253v1) §3–7/9架构、copyindependence、zeroing、实现与评价必要域；原件[source-2611.04253v1.html](https://arxiv.org/html/2611.04253v1)。原2+2+2=6。currentabs17pages/12figures/2tables，v1 TueNov3 03:44:38UTC/v2 WedNov4 11:08:20UTC，现有notice无具名实质修订/撤回勘误；本次只v1不以currentv2偷换，也不为版本号比较全史，公开日沿作者官方本窗新片。未核完整driver源码/生产运行/图像素或复现；copy/zero安全只按已披协议，不宣布完整隔离证明。

- **§3/4 logical≠physical：** PBO保普通BO handle/size/GVA，但pageslots Unbound/Reclaimed/Private暂缓physicalbacking；H2D到openPBO时才从eligiblefilepagecache取得sourcepages，填相应destinationrange并suppresscopy，其余在firstnonH2Dconsumingop前Finalize成privatezeroedpages，保持单GVA/lifetime。Eligibility/ownership失败则finalize必要范围后ordinarycopy，先前已初始化ranges保留。不是把所有GPUalloc都无条件mmap，也不是尚未back就能让GPU读；directkernelargs的interpose可覆盖，uncommonindirectusage需replayableGPUfault，不补已支持任意pointerpath。
- **copyindependence §4.2：** GPU若与CPUsource继续共页，CPU/GPU后写会互改，不符合普通H2Dcopy。ODR只reclaim有filebacking可重建的pagecache，排anonymousstack/heap/privateCoW；撤CPU PTE但保VMA、必要dirtywriteback、detachpagecache/取得exclusiveownership后装PBO。CPU后来fault从file重建**另物理页**，GPU持原页，GPU后写不需触发CoW。排多process已映射source，ownership失败退copy；普通source/target都可写的copy语义不能被“权重通常immutable”偷省。Pinned/accounting/dirty/race及所有并发故障仍需implementation实测，协议描述不自动完整memorysafetyaudit。
- **layout/成本反侧 §4/7.2：** H2Dbyteoffset需source/destsameinpageoffset，one-timepreparation先recordframeworkselectedGPUVA、重写filepadding，subsequentvalidate不合退copy。Intel/AMD再2MiB alignment+ReorderconsecutiveGVA+pagecacheTHP复hugeGPUmapping；不是任意统一地址免页表开销。未重写/THP 4KiB使decodeTBT Intel+1.3–4.5%/AMD+3.4–10.3%，复hugepages后有限结果nearbaseline仍非所有inference无影响；file增1.07–5.13%。Dirty1GiBreclaim Intel41.4ms→3.79s、AMD6.16→390ms、NVIDIA12.7→330ms；coldCPU5.75GiB重新fault约717/1091/2091ms，原常规workload没遇到不等无该代价。Hostregistration AMDbestcase2.36ms优于reclaim ownership+attach，不称所有zero-copy路径都更慢。
- **zeroing §5/6：** zeroer按Unbounddemand后台准备privatepages，rawpage取得/cachemaintenance/GPUmap→GPUfill→completion/visibility/CPUcleanup三stage按batch重叠，Finalize等fence才交消费，**不以跳过清零换安全**。保留KMD-ownedGPUcontext/VA/page-table层次、reusemapping/多CPUworkers减submission；清零stores offload仍有CPUacquire/map/flush瓶颈。64MiBbatches/小请求16MiBslots、<8MiB退CPU是测定配置，不是普遍阈值。AMD/Intel用copyengine、NVIDIA用sm87computefill，engine/coherency维护不同，不推任意GPU/OS通用。
- **实现透明度 §6：** Intel185H/Linux6.16.9/ComputeRuntime25.12/i915，AMD HX370/Linux6.16.9/ROCm7.0.2/AMDGPU-KFD-TTM，JetsonAGXOrin/LinuxR39.2 6.8.12/CUDA13.2；都改KMD/UMD或interposer、使用非exportedkernelhelperlookup，非装一个普通库即跨版本安全。**NVIDIA需framework用两primitive标记loadingphase**限weight范围，runtimeallocation interpose因未实现API可fail；“requiresnoframeworkchange”只其支持路径的目标，不是三平台普遍事实。准备文件与目标GVA、driver/runtime、mapping与releasepath共同版本化。
- **评价 §7：** PyTorch2.8/llamacppAMD-NVIDIA b8192但Intel b5074/vLLM.11.2，三LLMs与三常规模型，overallruntime预留固定6GiB；平均只availableconfigs，7Bvanilla AMD/NVIDIA因transientpeak缺失，不把缺失当0或所有完整pair。LOADING从firstframeworkop→LLMprefillbegin或conventionalweighttransferend，排runtimeinit，mainprecision/filecachecoldstate完整控制所读未细化不补。相对vanilla均值Intel71.9/AMD44.7/NV36.6%下降，相对pipeline62.7/19.9/22.3%，非所有requestSLO；NVConvNeXt对pipeline只1.2%/RMBG4.3%，largeIO-bound相对收益缩。Intelpeakcgroup测量**扣掉增长的可evictmodelpagecache**，1.01–1.02×weight不是全部RAM/系统峰值，须保口径。
- **consumer/全费 §7.3–4：** 4GiBallocation2.29–6.40×vsCPU、1.21–2.40×vsnaiveGPU限定相同KMDkernel/context、计submit/fill/cleanup；不从allocationmicrobench推总模型speedup。routingtrace runtimewarm/model每问coldload，LLMcode/general测TTFT、multimodal/tool测completion；固定baseline部分pipeline部分vanilla，toolreplayplans/arguments不是新agent推理。MeanTTFT55.3%或tool25.1%不签p95/concurrency/生产率；较大文件读入仍可增加其它latency。全部offlineprepare/rewrite/磁盘增量、zeroerCPU/GPU争用、source重建/dirtywriteback与driver维护计费，未完整多seed/CI/质量回归/并发alias faultsecurity/服务tail记录ND。只采logicalphysical/ownership重建/zero前交付边界，足够停，不读全v2/附属源码。

## S79 — 04253 actualowner / 最小完整稿 / PRE

实际读Ch54:156–176 VMM预留/物理backing/生命周期与428–453 kernelpagecache→sharedno-copy两段→mobiletexture完整链，以及Ch53/55开篇交接；Ch49coldload/解包S74有效。现文已有mmap/DLPacksharedstorage与VMM延迟绑定，不能重写泛zero-copy/UMA原则。具体长期差额是**普通copy的两侧可独立演化不能由同页import承载；PBO暂缓backing并夺filecacheexclusiveownership、CPU按需重建，private页zeroing在消费前完成**。唯一owner `INFER-GPU-MEMORY` Ch54，不把copy语义移入Ch49coldstartperformance。

精确窄位：filepage adoption完整两段及独立SF2608-12103/12114后→“移动integrated GPU的首次执行还可能需要另一种生命周期”FlashMem完整段前，当前445/447间。以下完整两段按primary/完整双肩核清，**PRE通过**：

> 同页import却不适合冒充普通copy：H2D复制后CPU source与GPU destination应能独立变化，若两者继续共享物理页，一侧写会改另一侧。一个[受限UMA driver分支](https://arxiv.org/html/2611.04253v1)先保留framework的逻辑buffer/GVA、暂缓physical backing，到H2D时只对可由file重建的page-cache范围取得exclusive ownership并交给GPU；CPU VMA保留，后来fault在另页重建source，anonymous/私有CoW、多process映射或ownership不合则保普通copy。它消除的是合格范围的多余副本，不把权重不可变当成copy语义的替代。
>
> 首次GPU消费前，未覆盖slots仍须绑定已完成清零与可见性同步的private页；CPU提交、GPU清零和cleanup可流水，但不能把脏页直接暴露。来源/destination页内offset、THP/hugepage与weightfile布局会共同影响加载和后续decode；dirtywriteback、CPU重读、padding增量和driver维护都付费。该实现的NVIDIA路径还需loadingphase标记，非任意framework/API全透明；有限warm-runtime/cold-model均值不签尾延迟、全RAM口径或所有inference无回归。地址、copy独立性、清零或并发故障未验时，保普通allocation+copy/已验sharedimmutable路径和独立数值/隔离检查，不由UMA、少副本或单次更快批准任意内存重用。<!-- source-family:SF-2026-ARXIV-2611-04253 -->

作者亲读当前完整sharedno-copy两前肩与FlashMem完整后肩接受可直接SAVE/fullselfread→我POST；本人note保exactv1上述必要范围/原6分/currentv2不跟，PBO/eligibleexclusiveownership与source另页重建、Finalizezero/fence、布局/THP/TBT反侧、dirty/重读/文件增量、NVIDIA需tag/runtimeAPI有限、init排除/扣pagecache/mean非SLO与全费ND。未SAVE不授I，无第三Gate。

## S80 — 03710 actualPOST通过

非writer亲读SAVE后Ch49:129–139 dynamicrank/AOT完整两前肩/原SF→133/135两新增→adapter标题及完整首段后肩/原SF，并读4184本人Review note。整套model-specific C产物、fusion/arena/scratch/firmware依赖与persistentKV/reset分责、低bit/vocab行为变化、静态ELF/少量host样本非全runtime/DSP/模型质量、单板秒级token及全费真实落盘；旧dynamicrank/adapter接口责任未覆盖。exactv1、单正文SF03710/本人注/Draft正确，限定Ch49/本笔记diffcheck空。**03710 actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放窄位。** 无globalfirst/行政重存要求；ToolSched/UMLoad待实际SAVE/POST，不预授Daily完成。

## S81 — 05269 / 04253 actualPOST通过 / 本批四项闭合

非writer亲读SAVE后Ch81:319–328完整并行构建前肩/原SF→321/323两新增→异步验证两完整后肩及原SF，并读1881本人Review note。command级资源admission、hint/实测校正、hardmemory/softwindow及非fairness证书、rootfs非process/externalrollback、幂等声明非重放许可、筛选75of89/IO低/全部checkpoint长尾费用真实近文，旧并行分支与后继provisionalverification责任保留。exactv1、正文单SF05269/本人note/Draft正确。**05269 actualPOST通过，可记AGENT-WORKFLOW真实I，释放窄位。**

亲读SAVE后Ch54:440–451完整sharedno-copy两前肩/独立SF2608-12103/12114→447/449两新增→FlashMem完整后肩/原SF，并读1176本人Review note。copy两侧独立与同页import分责、PBO/eligiblefilecacheexclusiveGPU/CPU另页重建、privatezero/fence消费门及不合ordinarycopyfallback、THP/layout/dirty/重读全费/NVIDIA tag非全透明/mean非SLO均真实落实；未覆盖原sharedimport或texture生命周期。exactv1、正文单SF04253/本人note/Draft正确。**04253 actualPOST通过，可记INFER-GPU-MEMORY真实I，释放窄位。** 未跟currentv2，不要求行政重存。

连同S75/S80，本批03917/03710/05269/04253全部唯一首次必要→实际owner具体长期差额→最小完整PRE→作者接受SAVE/fullselfread→非writer实际POST闭合。四exactv1原件251092/310508/126672/367507bytes在盘可读，笔记具名本地链接正确，限定Ch49/54/81/本笔记diffcheck空。我仅SOURCE_SLICE/raw写入，未改Book/Report/State或stage/commit/push，未扩发现/历史队列/重复既成Methods，未以分数自动I或globalfirst/性能宣传凑增量。当前无本切片可执行遗留；不预授Daily整体完成。

## S82 — 04931 M2LE 唯一首次必要

原2+1+2=5准入复用；[精确v1](https://arxiv.org/html/2611.04931v1)，本地[source-2611.04931v1.html](source-2611.04931v1.html)。abs现唯一v1/NeurIPS2026接受notice，无撤稿/具名更早body信号；不以submitted改本窗官方公开日、不造global first。实际读§4完整机制、§5机制/评价/消融与cost必要部分、Appendix B理论条件/C.4历史Fisher复用/D限制，未扫全附件/代码/CLIP附加实验。

HIM不是训练时给因子加旧Fisher罚项：当前任务先得低秩Δ，再局部估计旧loss增加与新任务端点loss增加之和。两端Taylor省掉一阶项、以empirical diagonal Fisher代Hessian，得逐元素`λF_new/(ΣF_old+λF_new+ε)⊙Δ`。旧统计在各自历史解估计后累积，并非当前merged点的真实旧曲率；旧merged点非每个旧任务驻点，factor驻点亦不普遍推出denseW驻点，故仅条件局部代理。逐元素乘后可升rank（本人代数边界），densemerge可行不等仍是原rank独立LoRA资产。TSP标签不交叠的当前minibatch两半顺序互扰，非旧样本replay；SAM单独R/A最终79.55/60.46，低于HIM80.36/61.35，组合TSP81.34/62.45，不能把收益归普通flatness。10task遗忘R7.76→5.77/A14.01→10.04仍非零。

只ViT-B/16、所列classincremental视觉人口/三seed；训练同epoch不等同计算。3090受限cost表HIM+TSP .34s/batch对SeqFT .12，Fisher54MB另估3.8s/task，较低peak不等总训练便宜。C.4单seed历史reuse与recomputed最终同80.67/cos≥.986；后者重读旧数据且轨迹改变，非rehearsalfree条件下精确Hessian等价证明。LLM开放生成、全生命周期/生产SLO未证。支持/关键反侧足够停止。

## S83 — 04931 actualowner gap / 完整最小PRE

亲读Ch30开篇及continual整组、邻接训练章节已知交接；唯一owner `TRAIN-LORA`。现SF2602-17559已覆盖denseΔ的训练中历史Fisher正则/merge/重置、存储与塑性反侧，不重复这条；真正窄差额是训练后旧/新端点损失共同决定逐元素merge强度，及端点驻点/历史曲率/低rank资产资格。精确窄位：SF2602-17559完整段后→SF2605-07494 startmarker与完整ContinualVLM段前；不锁章。以下完整两段已按primary/实际双肩核清，**PRE通过**：

> 历史Fisher也可以不进入当前任务的训练正则，而在训练后决定新增量该合入多少：先得到当前任务的低秩Δ，再同时近似旧任务在原权重点附近的损失增加、以及新任务在自身端点附近的损失增加。一条[受限视觉持续学习分支](https://arxiv.org/html/2611.04931v1#S4)以历史与当前的empirical diagonal Fisher，逐元素用`λF_new/(ΣF_old+λF_new+ε)`缩放Δ后merge；它区别于一个全局merge系数，也区别于前述训练中保护。逐元素调制却可能提高完整增量的rank，能写回dense基座不等仍保留原rank、可单独撤回的LoRA资产。
>
> 这份局部解依赖两端一阶项可忽略、对角曲率代理和历史统计可复用；factor训练收敛不自行保证dense权重驻点，empirical Fisher也不自动等于Hessian。当前minibatch分组扰动不能冒充旧任务replay，有限ViT分类序列仍有遗忘；另加普通SAM还可反退。逐任务统计、dense对角状态、额外前后向与完整新旧任务回归全部付费，较低显存或单份部署权重不证明总训练更快。端点/统计失配、保留或新任务质量不合时，保普通merge、训练中正则、独立adapter或可信rehearsal，不把该局部代理升级为全局最优、零遗忘或LLM通用保证。<!-- source-family:SF-2026-ARXIV-2611-04931 -->

作者亲读该完整双肩接受后可窄SAVE/fullselfread→我实际POST；本人note保exactv1上述必要范围、5分/条件二阶非精确全局、历史复用反侧/rank资产、视觉边界和全费。未SAVE不授I，无root第三Gate。

## S84 — 04931 actualPOST通过

亲读SAVE后Ch30:1162–1170完整原Fisher训练正则前肩→1164/1166完整新增两段→start/endmarker内完整ContinualVLM后肩，及SF定位当前1581本人note（作者报1467为并发旧行号，不据行号漏读）。新旧双端局部代理、逐元素merge与rank资产、驻点/经验Fisher/历史统计条件、视觉/非零遗忘/SAM反侧和全部费用真实保存；旧正则与expert演化责任未覆盖。exactv1#S4/单正文SF/本人note/Draft正确，**actualPOST通过，可记TRAIN-LORA真实I，释放窄位**；不要求行政重存、不预授Daily完成。

## S85 — 04902 TraceRelay 唯一首次必要

原2+1+2=5准入复用；[精确v1](https://arxiv.org/html/2611.04902v1)，本地[source-2611.04902v1.html](source-2611.04902v1.html)。abs唯一v1无撤稿或具名早body信号；不以submitted重定日。实际§3完整forward/界/直接field、§4完整合同与QKVinput-SG、§5.1–3和§6–7支持/反侧；附B/C/E/F只已遇到的checkpoint/removal/梯度阈值/幅度直接反侧，不扩全附件/代码。首次抽取误把其后附录连续输出，未据未完整可见段声称全审；后分节补齐§5.2–3/6，必要支持足够。

每层短write生成`δ=πtanh(Pa)`，stride6相位carry加写入mod2π，再sin/cos映回residual及短read。新增window40 attention只读rawδ，不回读correctedδ；`αtanh(Attnδ)`进入scan前写增量，不是state reader。单坐标单步相位扰动≤α，不约束累计状态/整网效应。statecontrol widen原read，参数1,182,213/直接field66；单δ新增65,536params/field71，baselinefield31，非同容量替换；三层全δfield151使L80落直接视野，不够证carry外推。

唯一任务prefix-supervised modulo5/IIDsymbol/每位标签无target反馈，非LM nexttoken；3layerd128、BF16、40kupdates/64batch/训练1–40，7seed主比较，Last为primary/Best只IDCE选。L80baseline69.21±22.42/upperδ70.81±8.26，上层state74.75±6.24更高均值更低SD，减seedvariance并非δ独占。upperOFF70.62±8.60，仅同checkpoint移除非独立训练；QKVrawinput-SG保forward与helpertrainable、主carry梯度，不单独隔离pastvalue，变65.25±12.40，支持额外训练路径部分作用而非creditassignment唯一因果。SG的95%firstcross更早、99%达标同6/7且平均更迟，不能统称学习慢/seed已失败。下层δ62.60±12.92对state19.40±.48，仍低baseline71.06±23.34；OFF22.56±5.70，推理依赖保留。160/320明显退到接近chance，Best均值排序可逆；upper幅度不自然归零，smalllossgap不证吸收内部算法。外部检索/语义压缩只是愿景，未证自然语言memory/全wallclock或服务收益。停止必要。

## S86 — 04902 actualowner gap / 完整最小PRE

实际读Ch22 fixedstate定义/既有混合组完整段、Ch21接口及ROADMAP交接。唯一owner `MODEL-LONG-CONTEXT`，不是给Ch5再建重复诊断owner。已有2510-00258课程及2610-26830冻结方向覆盖“attention可绕递归、何时先学哪路”；未覆盖attention消费raw写提案、单步有界纠正进入carry，以及同forward input-SG和runtimeOFF区分训练/运行角色。窄位：2510-00258完整“冻结方向还取决于”段/SF后→“这条混合路线也可以从训练预算”完整两段前，不锁章。以下完整两段按primary/完整双肩核清，**PRE通过**：

> 辅助Attention还可以读取尚未累积的写入提案，而不读取已形成的memory state：短窗先提出增量，让较长窗只在原始增量间计算有界纠正，再将纠正后的增量写入递归carry。一条[受限相位记忆研究](https://arxiv.org/html/2611.04902v1#S3)保留raw proposals作为Attention源，不把纠正值反复反馈；单坐标单步角度界却不限制累计状态或整网效应。它与加长state读窗改变了不同的信息流，参数和直接可见范围也不完全匹配，不能只凭较好外推归因某一个接口。
>
> 验收时须分开训练梯度路径与运行时依赖：保持forward不变、只截断helper对原始提案的Q/K/V输入梯度，和在同checkpoint推理时关闭纠正，是两种干预。三层modulo-5逐位置监督中，上层纠正移除后仍大体保留较小seed差异，梯度截断只部分逆转；下层纠正却在推理时仍不可少，上层state读窗也能减差异。更长测试仍明显退化，故不证明通用credit-assignment因果、内部算法已吸收helper或自然语言记忆成立。全部训练/搜索、额外Attention与写状态、按长度/seed及checkpoint规则的回归都计费；外推或净预算不合时，保原局部递归、显式state读取或已验混合课程，不由单步有界或上层可移除批准全层删路。<!-- source-family:SF-2026-ARXIV-2611-04902 -->

作者亲读完整双肩接受后可SAVE/fullselfread→我POST；本人note保精确v1/5分、§3–6/必要附B/C/E/F上述范围、synthetic非LM、upperstate主反侧/partialSG/下层OFF/长距失败、非同容量与全费。不预授I/无第三Gate。

## S87 — 04902 actualPOST通过

亲读SAVE后Ch22:1130–1138完整2510-00258冻结课程前肩→1132/1134完整新增→训练预算两完整后段，并读1979本人note。raw提案/纠正入carry、单步界非累计界、不同capacity、inputSG与runtimeOFF非同干预、upperstate/下层依赖/长距失败及全费均近文保存；旧课程与后继budget责任保留。exactv1#S3、单正文SF、本人note/Draft正确，**actualPOST通过，可记MODEL-LONG-CONTEXT真实I，释放窄位**；未把七seed/同checkpoint干预算新seed、未授LM结论。

## S88 — 04797 MobileSpec 唯一首次必要

原2+2+2=6复用；[精确v1](https://arxiv.org/html/2611.04797v1)，本地[source-2611.04797v1.html](source-2611.04797v1.html)。abs唯一v1/27pages等notice，无撤稿/具名早body；不重定官方本日。实际§3–7完整核心机制/评价非全部大表、Appendix A单值一阶条件与推导/退化反例、C.3 INT4训练-部署合同/C.4 GUI匹配反侧/C.5个人化与D完整cost；不全附件/代码/复现。

完整列blockSVD保每块全部奇异值，固定L/R仅searchblock谱值；Gaussian antithetic按初值幅比例扰动、群体标准化reward后加权，随机seed重生方向。不是全矩阵固定U/V只调全局谱；重新拼块会在全局谱基产生offdiagonal、转动全局frames，单block或所有δ相同则不转。distinctpositive奇异值/小扰动下才有个别向量一阶式，重根按subspace；独立零均值方差只给一阶平均分摊，不保全训练精确等谱。Gaussian→Rademacher同前两矩而Countdown49.25→39.60，说明不由该理论唯一解释收益；SFT有效也不说明其目标遵循RLVR谱继承。

`W'=W(I+RdiagδRᵀ)`理想未截断重写精确，R源为实际dequantWq；INT4codes/zeros/scales不变，部署inputtransform再原GPTQkernel。R另存4bit，非零δ部署不自动与理想正交R/训练BF16等价；δ0因correction为零仍精确回Wq。**C.3明确扰动候选训练重构BF16评估，§5.2主要质量非所有forward真实INT4kernel**；仅first200test部署对照198/188题同outcome，不是全2000或全任务等价。该限定校正headline“直接INT4训练”，不把保持weight身份偷换为计算路径同一。

GUI五个低成功筛选任务、16members×4episode×15iter=960episode/task，greedy stepfitness vs episodebaseline温度.7，非单因素完全匹配；截图hash/动作桶并非精确Markovstate/动作语义，跨population优势与最终reward不保证真实用户目标/安全。LaMP单seed/timebased最长历史人口、每user最多20iter+validation选best，对LoRA不同可训模块/预算，非普遍压BP。iPhone16Pro8GB单user8B、20iter10.4h/15heldout8vs5，resident2.1/peak3.5GB依赖flashstream，非GUI都在手机/多user稳定净收益。A10040GB GPTQ/B1/128prompt256output、FP16act/capturedgraph部署mem+~9%decode+11–15%；prefill512tokenB1+~50%/B8+18–21%，不能挪成iPhoneSLO。serverSVD/额外R/全部memberrollout/stream/validation/电量热节流与全生命周期未尽测，ND保留。支持和关键反侧已足够停止。

## S89 — 04797 actualowner gap / 完整最小PRE

亲读Ch28零阶完整组/相邻训练接口，定唯一owner `TRAIN-PRETRAINING`；Ch30全局谱固定basis段与低参数资产已有覆盖，Ch28已覆盖低秩ZO投影/正交几何及ConMeZO历史proposal，却未覆盖预训块谱坐标search与原INT4kernel输入变换的共同合同，不重复Ch30数学owner。窄位：SF2603-20632投影二阶矩两完整段后→“扰动还可以围绕历史方向集中”ConMeZO完整段前。以下两完整段按primary/双肩核清，**PRE通过**：

> 零阶搜索还可固定每个权重列块的完整SVD两侧basis，只扰动块内谱幅，而不搜索自由低秩因子或全矩阵的全局谱。各块重新拼接后，全矩阵的奇异方向仍可转动；单块或各坐标同倍缩放则不具这份旋转。[一条受限端侧适配分支](https://arxiv.org/html/2611.04797v1#S3)用成对群体forward fitness更新这些坐标，但小扰动下的谱分析不证明整段训练严格等谱、搜索无偏或任意任务优于一阶优化；同一前两矩的扰动分布也可产生明显不同质量。它改变可达更新族与候选分布，不让少量可训坐标等于少量forward。
>
> 对发布的INT4权重，还可将适配写成输入先经`x+R diag(δ)Rᵀx`、再乘原Wq，保留其codes/zero-points/scales和kernel；base、分块、由该dequantized base取得的R、R的精度与δ须共同版本化。δ为零可精确恢复原Wq，非零时量化R却不能继承理想正交重写的全部等价性；原文候选训练还使用BF16重构，有限部署对照不授全程INT4质量相同。全部server分解、shared R、群体生成/环境评分、flash streaming和选点回归都计费，省backward仍可需数小时，原kernel保留也仍有额外preprocessing与decode开销。反馈不可核、目标/旧能力或净费用不合时，保原INT4模型、可信reward与较窄已验适配、可用的一阶训练，不由小文件或可在手机运行批准免费个性化、全部GUI可靠或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-04797 -->

作者亲读该完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/6分、§3–7/A/C.3–5/D必要范围、BF16训练与INT4部署分责/量化R/谱边界/GUI温度非完全匹配与手机单user/全部费用。不预I/无第三Gate。

## S90 — 04663 BoD 唯一首次必要

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.04663v1)，本地[source-2611.04663v1.html](source-2611.04663v1.html)。abs唯一v1无撤稿/早正文具名信号，本窗官方日有效不按submitted移日。实际§3完整objective/三命题声明、§4–6机制评价/直接限制，A.3代码完整合同、C.2/C.5固定recurrentbudget及withheldtarget人口、D.2/D.4所采coverage条件/推导；不读完整D.3构造或全附件/代码，不把存在性例子当所有训练定理。

共享loop `h_d=F(h_(d−1);x)`、共享head；对每例target整段位置平均loss按声明depth集合取hardmin（包含D），只该完整target的一个depth反传，ties随机，非每token各取最优/每depth都正确。Soft-Depth logmeanexp温度→0/∞联系hardmin/mean，但有限温度不是hardmin保证。控制任务每次uniform重采有效target；zeroonecoverage等式要求固定候选集合独立于uniformtarget/完整枚举validset，重复候选不加coverage。CE存在性分离只特定cyclic构造，不一般优越；D.2采样bound需采样分布匹配loss，D.4 greedywholeexample阈值log2，位置平均须log2/T，不把低平均CE泛称完整程序正确。

controlled3seeds/d128/2sharedlayers/8head/Dtrain16/Dtest64，NQueens24320train/1000multi-solution全枚举test、等价对称同split；graph4096train/512test/10vertex、colorname归一/isomorphism分隔。Success至少一valid vs Coverage有效去重/全valid，各自不同；depth16后多发现渐饱和。固定N×D=64计recurrentblock而非完整FLOPs/SLO，随机轨迹含noise/permutation，BoD(4,16)优于只加深；读出/验证/去重另付。withheld29.4–46.2%来自同3034训练graphs且teacherpool增大时未见分母变，非unseeninputs泛化。

代码Huginn3.565B/20kCodeFeedback/1epoch625update/Dtrain32，各depth先teacherforce整response算loss，选一depth重算至多最后8loop反传，非全D真实fullBPTT；finalcheckpoint同sharedsettings不等总训练计算。HumanEval164/MBPP500每题分别在固定{4,8,12,16,24,32}深度生成六份完整程序，Success@32合六候选不是单条latenttrajectory每层可免费读完整程序/单depth32acc。BoD37.8/44.2 vsLast34.8/39.2仅这些有限test，浅depth部分低于mean/random/soft；unit tests用于最终score非指导生成/repair，MBPPpublictests在prompt不能当独立所有语义。latentPCA/位移关联非找到内部search算法。未证大规模多模型、成本/电量/productionSLO或通用自动停止。必要支持/关键反侧足够停止。

## S91 — 04663 actualowner gap / 完整最小PRE

亲读Ch18 latentstate/循环监督与停止整组及Ch17/19接口，Ch28 adaptive-depth现覆盖exit-policy而非candidate-set读出目标；唯一owner `MODEL-DECODER-ONLY`，不在Ch33再堆一份loss。现Ch18已有每loop可见性、浅/深路径保持、earlyexit/稳定低熵非正确；真实窄差额为训练时整target最优depth目标，允许各depth提供不同候选，及运行候选枚举/验证不等oracle停止。精确位：“状态进入循环后，监督与停止必须重新定义”内前两完整段（dense监督读口/latentstate调试）后→“保留原来的单遍路径，也不表示”双路径完整两段前。以下完整两段已核primary/完整双肩，**PRE通过**：

> 循环读出也不一定要求最后一轮或每一轮都预测同一target；若任务允许多个有效答案，可以把一例完整target的loss在声明深度集合中取最小值，只让命中的一个深度受该例监督。一条[受限Best-of-Depth分支](https://arxiv.org/html/2611.04663v1#S3)让不同target由不同深度承接，训练的是候选集合的发现机会，不是每token各选最优深度，也不是所有中间状态都已正确。把这个目标解释为coverage还依赖target分布及有效解集合：均匀有效target与独立候选集合下的0–1等式，不能直接升级为一般cross-entropy或开放式语言任务的覆盖保证。
>
> 运行时仍须支付候选生成、验证与去重，训练用gold选择的最低loss深度不能充当线上停止器。小型组合任务可沿一条轨迹逐层读候选，但原代码实验是在六个固定深度分别生成六份完整程序，合并成功率不是单份depth-32程序质量或免费读取全部程序。固定recurrent步数也不配平读出、验证及全部训练成本，更多深度收益会饱和，浅层质量亦可弱于其它监督；在已见训练图上发现未给出的解不等新输入泛化。所有逐深度loss/重算与截断反传、并行轨迹和独立行为回归都计费；验证不可得、目标覆盖或净预算不合时，保最后深度监督、明确每轮目标、固定预算与可信外部验证，不由存在一个正确候选批准自动提交、任意加深或全任务净收益。<!-- source-family:SF-2026-ARXIV-2611-04663 -->

作者亲读该完整双肩接受后可窄SAVE/fullselfread→我实际POST；本人note保exactv1/5分、§3–6/A.3/C.2/C.5/D.2/D.4必要边界、uniform/候选集合/CE条件、code六完整轨迹/截断梯度、同训练graph非未见输入与全费。不预授I/第三Gate。

## S92 — 04797 actualPOST通过

亲读SAVE后Ch28:586–594完整投影平均方向/二阶矩两前段及原SF2603-20632→590/592完整新增两段→ConMeZO完整后段，及2816本人note。块谱与全局谱/frames、单块/同缩放退化、局部理论不授全程等谱、原Wq身份/量化R非零适配非理想等价/BF16候选训练及部署费用近文均真实保存；旧投影独立性与后继历史proposal责任未覆盖。exactv1#S3/单正文SF/本人note/Draft正确，限定本笔记/Ch28diffcheck空。**actualPOST通过，可记TRAIN-PRETRAINING真实I，释放窄位**；未把A100部署费挪成iPhoneSLO、未预授BoD/Daily完成。

## S93 — 04663 actualPOST通过 / 本批四项闭合

亲读SAVE后Ch18:367–379本节标题/监督readout与latent调试两完整前肩→373/375完整新增两段→2610-33517双路径两完整后肩及原SF，并读558本人note。整target最优depth与candidate集合目标、uniform有效target/独立集合/0–1非一般CE、gold非线上exit、code六完整生成、同训练图withheld非新输入、固定recurrent步非全部费用及浅层/深度饱和反侧全部实落。旧state可见性与后继共享参数浅深保持责任保留。exactv1#S3、正文单SF/本人note/Draft正确；**actualPOST通过，可记MODEL-DECODER-ONLY真实I，释放窄位**。

连同S84/S87/S92，本批04931/04902/04797/04663均已唯一首次必要→实际owner具体长期差额/完整最小PRE→作者亲读接受SAVE/fullselfread→非writer实际POST闭合，不要求行政重存。四原件750215/522768/486675/492276bytes在盘可读，限定Ch18/22/28/30与本笔记diffcheck空；我仅具名raw/SOURCE写入，无Book/Report/State改动或stage/commit/push，无新扫描/全附件/复现/第三Gate，不从既成4I推Daily完成。

## S94 — 04108 CUSD 唯一首次必要

原2+1+2=5复用，currentv2只absnotice，不读v2；[精确v1](https://arxiv.org/html/2611.04108v1)，本地[source-2611.04108v1.html](source-2611.04108v1.html)。notice NeurIPS2026接受、v1Nov03/v2Nov04，无撤稿/具名早正文信号，不按submitted改官方本窗公开日。实际§3完整/A.2–4构造/KDE/orthogonal证明、§4完整主要机制/评价/直接反侧、A.5配置/A.10限制；不全结果附表/全部代码或跟全版本。

同base同架构矩阵taskvectors Ai；regularizedGrams正定，pairGramquotient平均再symmetrize求orthonormalV，**非exactclassicalHO-GSVD**。沿共享vk取`||Ai vk||`，absolute或按该方向跨task均值归一relative后算Std；小dispersion只同幅不保方向符号/功能一致（本人边界）。KDE Gaussian/Scott valleyclosestscoremidpoint，无valley全common；0mean/常量score退化执行未尽闭，不补recipe。正交V使Ai=Ci+Ri且Frobenius正交精确，不证明merge行为无损。只common交原scalar规则F，unique残余另β求和；TA的commonλ和residualβ相等时退回普通TA，不因分解自动变化。

ViT/Roberta/Llama/Gemma11模型/矩阵linear/同basehomogeneous，固定baseline超参与CUSD比较，42/44改善但含tie/DARELlama8B−.3；ACE/WUDI编码器部分反退，不能泛称任意operator更好。absolute/relative按模型族选而非普遍最佳；relative8个LLM格仅6优，两TA absolute更好。encoderβ0/LLM.2–.5为所测经验，β选可需validation，datafree只固定超参后的weights-only；若干SVDbaseline posthoc testset缩放不可作无泄漏统一ranking。数学lossless不授rank/任务语义/新旧能力保留，NI仅参数proxy。one-time Llama8B224层217.2s/15.4GB只该表decomposition，全部加载/预训/β搜索/评估与生命周期未尽披露；70B/MoE/heterogeneous ND。支持反侧足够停止。

## S95 — 04108 actualowner gap / 完整最小PRE

亲读Ch30 merge整组head/residual、GRAM及后续neutrality；Ch29/31交接复用/亲读。唯一 `TRAIN-LORA`。既有2606-02252谱head/残余共识已覆盖能量不等功能，但未覆盖所有task在同右basis的幅值dispersion先分common/tail，再给tail独立merge系数的合同。精确位：2606-02252完整“即使完整增量…”段/SF后→2610-29110 GRAM完整“不兼容的任务…”段前，不锁章。以下完整两段已核primary/完整双肩，**PRE通过**：

> 区分共同方向与任务集中的尾部，也可以先给所有task vectors建立同一正交右basis，再比较各任务沿每个方向的幅值离散度，而不只截取单个增量的leading spectrum。一条[受限共同—独有分解](https://arxiv.org/html/2611.04108v1#S3)用regularized、symmetrized Gram-quotient构造basis，按方向幅值的跨任务dispersion与层内KDE阈值分区；这不是经典HO-GSVD的精确同时分解。共同部分交原有逐参数merge规则，剩余部分另以β缩放求和；正交互补只保证原增量可精确拆回，不保证合并后行为无损，也不让幅值相近自动成为同符号、同功能的共享知识。
>
> Absolute与relative dispersion关注不同尺度，未发现KDE谷时还会退回全common；残余该保留多少必须连同原merge系数与目标任务验收，不能规定所有encoder删尾、所有LLM保固定比例。所测同基座模型仍有operator/任务反退，β选择也可读取validation，故data-free只约束固定配置后的分解，不意味着免验证或跨架构兼容。完整增量驻留、Gram求解/特征分解、阈值与系数搜索及各域独立回归都付费；basis、分区或质量/预算失配时，保普通merge、已有谱分支或独立adapter，不由几何lossless与一次平均提升批准所有旧能力保持。<!-- source-family:SF-2026-ARXIV-2611-04108 -->

作者亲读双肩接受后可SAVE/fullselfread→我POST；本人note保exactv1/currentv2只notice、5分、§3–4/A.2–5/A.10必要范围、同幅非功能/正交非merge无损、βvalidation/部分反退与全费。不预I/第三Gate。

## S96 — 04108 actualPOST通过

亲读SAVE后Ch30完整head/residual前肩/原SF2606-02252→951/953完整新增两段→GRAM完整后肩/原SF2610-29110，以及1587本人note。orthonormal右basis/跨task幅值dispersion、common规则与β残余分责、非经典精确HO-GSVD/同幅非功能/几何可拆非行为无损、β可需validation/同base/反退和全费实落；原谱分支和分组部署责任保留。exactv1#S3、正文单SF/本人note/Draft正确，**actualPOST通过，可记TRAIN-LORA真实I，释放窄位**；currentv2不跟，不行政重存。

## S97 — 04106 TransferForge 唯一首次必要（限通用机制）

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.04106v1)，本地[source-2611.04106v1.html](source-2611.04106v1.html)。abs唯一v1无撤稿/具名早body，不据submitted移窗。实际§3三统计/generator/inputtemplating、4.1/4.2/4.5/4.6与5的通用训练命题、E实验预算/G normalizationflip/H限制；神经应用内容仅必要条件/反侧遇到，不把calcium科学应用引本项目，不读4.3/4.4整应用结果/全附件/代码。

population结构meanabs跨unitPearsoncorr、维数correlationeigen participationratio、marginalshape不同量；rootGP+derivednodeSCM/mixing/private噪声提供控制旋钮，但这些不是独立已实现坐标定义，最终仍测生成后统计，根/噪声grid的er/coupling仍ρ≈−.87。真实format模板保loader元数据/meanstd，非全无真实信息。normalizingPatchTST/UCR22/frozenlogreg与unnormalized路径不同arch/task不能单独因果归normalization；关键4.5同PatchTST/数据/monotonewarp只flipperwindowzscore→corpusscale，尾部操纵效应由近seednoise变active。但zscore仿射不消skew/kurtosis，变换后shape仍存在；flip还改变窗口scale，原文明确未隔离shape-vs-scale。monotone保时序次序不保所有Pearson结构（本人数学边界），不称纯形状全部统计不变。

UCR结构sweep3seeds/40epoch/128channel、nroots4内点所测更优；十seed~10kwindow本法.842±.006 vsKernelSynth.831±.008，13/22dataset同向但Wilcoxonp.07非所有任务赢。1776window同step合成.813±.014与real.808±.013(p.60)非统计等价保证，16k规模后KernelSynth到同accuracy，合成胜real主要量轴非生成器质量独占。G realbaseflip5seed、无归一形状效果方向不恒定，KernelSynth范围近noise；ChronosT5tiny随机初始化3000step、meanabs缩放+uniformbin不同消费者，尾更重误差更高/右偏可帮助，非所有预训modelline规律。未测模态只是预测，不升级generalLM/真实生产。完整generator/warp/统计、固定步与规模预算、probe/finetune/seed/search都费，墙钟/部署SLO ND。足够支持/反侧停止。

## S98 — 04106 actualowner gap / 完整最小PRE

亲读Ch27合成组（generator规模/SCMprior/Mitra/SCoder/标签凝练）完整邻接，与Ch28预训recipe交接复用。唯一 `TRAIN-DATA`；现Mitra已覆盖合成prior交叉/真实效用，未把生成坐标与经过consumer inputtransform后仍存活且有效的坐标拆开，也无同model归一开关的形状/尺度反证。精确位：Mitra SF2510-21204完整段及marker后→SCoder SF2509-07858完整两段前，不锁章。以下完整两段按primary/当前双肩核清，**PRE通过**：

> 合成先验还须经过目标模型的输入变换，再判断哪些统计值得匹配：生成器能分别调整源信号、跨变量混合与私有噪声，并不表示结构相关、有效维数和边际分布形状已被独立改变。应在生成后、以及实际normalization/tokenization后重新测这些量，再用小规模受控训练检查消费者是否敏感。[一项受限时序预训练研究](https://arxiv.org/html/2611.04106v1#S4.SS5)固定模型和数据、只改逐窗归一化路径，使同一分布warp由近乎无效变为影响迁移；这支持把input pipeline纳入corpus身份，不是按模态名称选一个通用合成分布。
>
> 逐窗z-score没有在数学上删除偏度和峰度，所测不敏感只属于该模型/任务；关闭它还同时让窗口尺度进入模型，不能把全部变化归因形状的独立因果。更多合成数据的收益也须与结构选择分账：等样本/步数时与真实corpus相近，扩量后胜出，不证明生成器本身始终更好，另一模型/原始数据上的效应方向也可改变。生成、变换、统计校准、规模/轴搜索与最终独立下游训练回归都付费；统计不可分、消费者不敏感或真实任务/预算不合时，保原真实mixture、简单合成prior和固定input transform，不由一个时序切片或未测模态预测批准通用语言预训练规律。<!-- source-family:SF-2026-ARXIV-2611-04106 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我实际POST；本人note保exactv1/5分、§3/4.1–2/4.5–6/5/E/G/H通用必要范围、zscore非抹shape/flip混scale/规模与结构分账/非应用迁移、有限consumer及全费。不预I/第三Gate。

## S99 — 04104 ModelBlaster 唯一首次必要

原2+2+2=6复用；[精确v1](https://arxiv.org/html/2611.04104v1)，本地[source-2611.04104v1.html](source-2611.04104v1.html)。abs唯一v1无撤稿/具名早body，官方本窗有效不按submitted移日。实际§3完整agent/KB/innerouter/hints合同、§4主要评价/反侧，B.1–2早flow消融边界、C.2成本/C.5验证限制/C.6；不扫所有样例代码/附表/复现。

LLMweights不更新，所谓inference-timeRL/textualgradient是context/持久KB重写与UCBstats，不是SGD训练权重。KB条目state/action/score/textcritique/target-numeric-failureconstraints，q还可能predicted非全已测；检索按profilestate/硬件scope非纯源码相似。每8outcomes critic编辑claim，支持/反证/decay/retire；schema与成功/失败经验可迁，不是CUDA实现已获OpenCL/RVV执行资格。CUDA15维NCU vsRVVcounter/cycle vsAdrenoevent信号不同，taxonomy可比性仍限制。验证后alternate同processgraphreplaycandidate/incumbent≥1%再测bestcomposite/min两gain；整graph重写backtoback配searchbudget/seed/accuracy并最终E2Everification，cached接受拒绝需身份一致不自授权跨环境重用。graphsHints版本化、inner/outer分process/数据库是接口，外compiler可替换不是所有frontend已实现。

performance只validsolution统计，fast_p分母为correct子集与原KernelBench全题不同；不能用较高fast当总体solve。Blackwell176题子池其中115有eagertiming，gmean1.69/sizecap外.98，非235全覆盖/全大模型加速。L40Swholemodel46valid正文/C.2费用48headline口径不硬补；Adreno65042QNN/39共同TVM，TVMdefault无autotune且部分norm/matvec更快；RVV FireSim单Saturn V256D128 cycle而非实物通用wallclock。跨架构主要schema/同loop改lowering+validation+profile，仍需backend知识与实际测量，不能说只换字符串就可迁净speed。

B.1–2消融早flow，不能与当前L40S叠做同格独立收益；fullprofile空KB较full慢1.67支持memory作用有限。C.2 GPT5.1/22CUDA题每题~1.6–2.3Mtokens，当前L3~$3500/48题仅LLM listprice非全部工程资源；失败大费，短depth可省token不保证全质量。softverifier本身LLM有FP/FN，CUDAcatalog为主/OpenCL RVV未独审，compiler内部shortcut不可见；随机/数值reference测试非行为等价证明，全域/训练梯度/并发真实生产/SLO ND。足够支持反侧停止。

## S100 — 04104 actualowner gap / 完整最小PRE

亲读Ch49 learnedkernel完整组与前后compiler接口，既有KForge分流反馈/原生profile、Foundry archive策略多样、tacticcache身份与测量已经覆盖，不复述通用verifier原则。唯一 `INFER-TENSORRT-LLM`；具体差额是跨kernel/硬件的持久经验以profilestate×action×scope×证据/反证作为可迁对象，lowering/验证/测量另拥有本机重验资格，并让wholegraph接收kernel经验后重验。精确位：KForge两完整段（“生成反馈还可以…”/“跨后端还须…”）后→KernelFoundry两完整段“候选搜索还可以主动…”前；不锁章。以下完整两段按primary/实际双肩核清，**PRE通过**：

> 优化经验的可迁对象还可以是“性能状态—变换—结果—约束”条目，而不只是最终代码或prompt：将profile归成瓶颈状态，用硬件/operator scope检索已有动作，同时保存支持与反对证据、失败原因和适用数值条件，再按新结果修订或淘汰claim。[一条受限持久记忆分支](https://arxiv.org/html/2611.04104v1#S3)用这份KB和动作统计改变后续生成策略，并未更新LLM权重；预测score也不能冒充实测。可共享schema与经验不等共享执行资格，CUDA、OpenCL与RVV仍各自承担lowering、编译、正确性与profile，原生信号不同亦不能机械套用同一瓶颈标签。
>
> 内层kernel的成功还需重新交给外层graph：共享经验提出fusion或layout候选，在同一模型/输入与search预算下比较完整组合，保留accuracy及端到端净收益都通过的变更，而非把局部speedup直接相乘。该研究的旧flow消融、valid-only性能分母、未调优的部分baseline及RVV模拟cycle都限制跨表归因；soft verifier仍会漏判/误判，不能充当跨backend行为等价证明。全部失败生成、修复、编译/profile、KB维护与graph回归均计费；scope陈旧、目标机信号或整模型收益不合时，保原compiler/template、局部已验kernel与重新实测，不由持久经验、可改lowering或历史claim批准新设备免验部署。<!-- source-family:SF-2026-ARXIV-2611-04104 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/6分、§3–4/B.1–2/C.2/C.5–6必要范围、context非weights/claim非certificate、valid-only/早flow/TVM无autotune/RVVsim/全图与全部费用。不预I/第三Gate。

## S101 — 04106 actualPOST通过

亲读SAVE后Ch27:637–647完整Mitra前肩/原marker→641/643完整新增两段→SCoder完整后肩/原marker，以及2378本人note。consumertransform后重测统计/验证敏感性、zscore数学不删偏峰、flip混scale、规模轴非生成器独占、有限时序非语言普遍规律/全费实落，未导入神经科学应用。旧prior选择与后继producer/target分责未覆盖，exactv1#S4.SS5/单正文SF/本人note/Draft正确。**actualPOST通过，可记TRAIN-DATA真实I，释放窄位**，不要求行政重存。

## S102 — 04085 FtF 唯一首次必要

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.04085v1)，本地[source-2611.04085v1.html](source-2611.04085v1.html)。abs唯一v1无撤稿/具名早body信号，官方Nov04日片有效不按submitted移日。实际§4–8完整机制/主比较/分析/限制，Appendix A entropy估计全部/B选参过程及反侧/C训练/D评价配置；不扫E全附表/代码/复现。

独立Gemma3-12BIT+layer24 residual/65kmediumL0 SAE作filterpair，按corpus activation均值×decoder norm/positiveactivation条件entropy的启发式排feature。A不是无条件精确entropy：先Gaussiancoarse最多1000feature refine、≤2048positive、jitter/floor.01、≤20positive除数1/dead0；μ统计零包含口径主文与A表述不全统一，不补可执行全recipe。feature选topk再α.2替部分较低项，sample按末token选中特征mean；不是所有token内容充分的证明。保score降序训练，不只是集合；目标仍Llama3.1-8B/Qwen3-8B本身LoRA r16全qkv/o/gateupdown1epoch/BF16/seq256，不能把selector SAE坐标当跨model可直接更新向量或目标kernel。

SmolLM3-3B/Alpaca先单seed k{1,5,10,100,200}×N{100,1k,10k}再top2三seed调k；main固定k5/N100跨两model-dataset，并非所有预算都适用。B.2 N1k近random、N10k HMean random4.42高于FtF3.18/3.82；解释resampleα原因只是猜想。main三seed{6,7,67}：Llama/UltraChat FtFLeaderboard23.70低random24.13/full26.85，但本地judgeAE.95较高；Qwen/AlpacaFtF41.17低full42.58，AE13.66高full12.16且GRAPEHMean22.61胜FtF20.51，无统一SOTA/全量等价。AlpacaEval300固定subset/本地Qwen3.8-27B-FP8不是原官方judge，低baseAE下HMean相对百分比夸大；不据judgeproxy授真实人类instruction质量。

两dataset同top4但含引号/数字/apostrophe等稀疏解释且3个无可验激活例，非已证语义核心或普遍instruction神经元。270Mfilter比12BIT略弱/仅Smol分析，不从params44倍推时间44倍。恒LR对照说明收益不全靠cosine，但ordered选择×schedule仍非已隔离所有顺序效应。全池scorer/SAE提取6.5h vsGRAPE14.5h只该设备/旧候选模式，非所有训练总费；SAE制备/激活存储、两阶段search、所有target训练和独立回归需费，跨layer/width/L0/预算/人介入ND。支持与关键反侧足够停止。

## S103 — 04085 actualowner gap / 完整最小PRE

亲读Ch27 quality组全部相关frozenlearner/末token跨层proxy及lineage SAE-ridge两段，Ch29 selection/目标接口复用。唯一 `TRAIN-DATA`：lineage SAE已是行为归因proposal，不覆盖population特征频强/entropy选数据；quality既有跨层familiarity读取target自己的生成过程，不是外部filterpair固定feature排名跨target复用。实际差额限selector模型/SAE/statistics到subset与target更新资格分开、排名不成语义kernel。窄位：SF2509-07311“数据的选择代理还可以…”完整段及marker后→SF2507-01785“多语言共用scorer时…”完整段前。以下两完整段按primary/实际双肩核清，**PRE通过**：

> 选样表示也可以来自独立的LLM–SAE filter pair，而不要求每个待训练模型提供自己的梯度或特征：先在候选池统计固定层SAE特征的激活强度、频率与正激活entropy代理，提出少量feature集合，再按样本中这些feature的表达排名，适度替入其它feature增加探索。[一条受限指令数据分支](https://arxiv.org/html/2611.04085v1#S4)将同一selector用于不同target模型，但可复用的是数据选择规则与成员，不是把其SAE方向直接当成目标模型的更新坐标；末token pooling也不保证捕获整条监督的全部信息。Scorer/SAE版本、层与字典、统计人口/估计规则、token边界、重采样和实际成员须共同冻结。
>
> 高排名不证明这些feature是已解释的instruction语义：原top特征的可核说明不足，两份语料排名相近也不保证跨域通用。按分数降序训练还与学习率schedule耦合，应将subset、顺序及更新预算分别记录；100例的局部指令judge收益不等全benchmark保持，更大样本预算也可弱于随机选择。全池前向/SAE、entropy统计、选参、feature解释及全部target训练回归都计费，不能只数保留样本。代理、长尾覆盖或真实目标/预算不合时，保随机/分层选择、原全池与可信质量过滤，不由较小子集、解释标签或一个复合均分批准全量训练等价和免费跨模型迁移。<!-- source-family:SF-2026-ARXIV-2611-04085 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/5分、§4–8/A/B过程反侧/C/D必要范围、selector-target分责/entropy代理/特征解释不足、顺序schedule/100预算及benchmark反退/本地judge与全部费用。不预授I/第三Gate。

## S104 — 04104 actualPOST通过

亲读SAVE后Ch49:2302–2312完整KForge两前段→2306/2308完整新增两段→Foundry两完整后段/原SF，以及4194本人note。profilestate/action/scope/证据反证KB迁移与backend执行重验、context非LLMweights、预测score非实测、wholegraph非kernel乘积、valid-only/早flow/无autotune/RVVsim/softverify与全费全部近文实落；原反馈分流与后继策略archive责任保留。exactv1#S3/正文单SF/本人note/Draft正确，限定Ch49/27/本笔记diffcheck空。**actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放窄位**；不预授04085/Daily完成。

## S105 — 04085 actualPOST通过 / 本批四项闭合

亲读SAVE后Ch27:377–385完整冻结learner跨层选样前肩/原marker→380/382完整新增两段→跨语scorer完整后肩/原marker，以及2384本人note。外部filterpair/corpusstats与目标更新资格、末token非全部监督、entropy代理/排名不授语义、顺序schedule/100与大N反侧/本地judge非全benchmark保持、全部费用真实保存；前后两种scorer身份与人口责任未覆盖。exactv1/正文单SF/本人note/Draft正确，**actualPOST通过，可记TRAIN-DATA真实I，释放窄位**。

连同S96/S101/S104，本批04108/04106/04104/04085全部完成唯一首次必要→实际owner具体差额/最小完整PRE→作者亲读接受窄SAVE/fullselfread→非writer实际POST。四原件916584/262840/2251236/397730bytes在盘，含html与exactv1身份可核，relativeraw链接可达，限定Ch27/30/49与本笔记diffcheck空。04108currentv2只notice未读；无新发现、无全附件/代码/复现、无Book/Report/State或stage/commit/push写入、无第三Gate/自动I/行政重存。仅本四安全闭合，不以此预授Daily完成；后续普通队列仍须具名ownership。

## S106 — 03953 P2-MOPD 唯一首次必要

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.03953v1)，本地[source-2611.03953v1.html](source-2611.03953v1.html)。abs唯一v1无撤稿/具名早body，本窗官方日有效不按submitted重定。实际§3–5完整机制/评价/消融、A实际OPD目标/B两通道更新与等价条件/C训练反侧、F初始化说明；不全附表/代码/复现。

同base专家给冻结τ；概念W=B+Σατ，fullB自由与α联合，不困affinespan，prior仅优化路径偏置非Bayes/增模型类。α梯度为同batch未clipG与τ内积，含所有domain。实际存materializedFP32W/moments及α，hostmmapbase/expert逐module形成τ；同preupdateG分别clip/Adam零decay两路，最后加Σδατ。零decay才等价优化B重组；无momentum/clipping/decay纯SGD可写(ηWI+ηαDDᵀ)G，实际Adam/双clip不继承精确方向/预条件式。export静态W无在线mix。

known-domain路由教师，在studentrolloutprefix上studenttop16+nucleus.99取support，rawlogp/q与supportnormalizedp奖励，非全词表exactKL；detach/每batch1epoch1step、ρ约1才有surrogate梯度式3对应，capresponse整条mask。Qwen3-4B/1.7B四域/128prompt每域32/100step，三trainseed/eval三response不是独立训练重复。coef-only/weight-only/联合四格、同TAinit与同norm随机方向、只学/冻结laggingrow反侧支持特定优化路径，非自动解所有干扰。FinQA/IF仍分项反退/波动，更细系数非总优（4Blayertying73.4对module94.9/model96.5）；recovery按base-teachergap归一非accuracy百分点/旧能力。

每步更贵：4B225.6s对180.6/update73.8对14.7；1.7B167.4对153.9，τstream/教师/rollout/masterstates全费。time-to-target≤.31/≤.55仅25step离散checkpoint与相应baseline最终recovery，非通用倍率。未证异构专家/未知domain/全生命周期SLO。医学等只是benchmark训练不授领域部署。支持反侧足够停止。

## S107 — 03953 actualowner gap / 完整最小PRE

亲读Ch29多teacher完整组tokenrouting/CA-MOPD/双向蒸馏，Ch30merge与Ch28几何交接复用。唯一TRAIN-SFT。CA-MOPD已覆盖能力缺口/监督及mergeinit强，未覆盖同OPD梯度联合fullstudent与冻结专家方向系数，span变优化偏置非模型类约束；不在Ch30复写task arithmetic。窄位：CA-MOPD SF2610-26950完整段后→“多模型学习也不必只把能力合入一个student”完整段/SF2606-14368前。以下两完整段已核primary/完整双肩，**PRE通过**：

> 专家参数也可以持续参与蒸馏的更新路径，而不只提供合并初始化：将模块权重概念上写成W=B+Σα_kτ_k，冻结同基座专家的task vectors，同时训练完整B与混合系数α。一条[受限多教师OPD分支](https://arxiv.org/html/2611.03953v1#S3)让同一student loss的梯度既更新自由权重，又以与τ的内积更新系数；所有域共同决定每个系数，不是各专家只控制本域。因B仍自由，模型不被困在冻结专家的affine span，新增的是优化偏置而非更大的模型类，也不是仅学习一份静态merge比例。
>
> 实现还须绑定两路optimizer与实际materialization：原文保存完整W、同一pre-update梯度分别形成两路更新，再加系数引起的增量；与显式优化B的等价依赖zero decay，纯SGD的低rank预条件解释不能直接移给Adam与独立clipping。系数单训与权重单训都不等共同训练，有限四域中仍有分项反退，较细系数也不总更好。专家checkpoint/τ流式读取、全部teacher与student rollout、两路状态及新旧域回归均计费，少系数不等少完整训练状态；坐标、domain路由或净质量预算不合时，保固定merge初始化的OPD、普通student或独立专家，不由方向可学、平均recovery或静态导出批准全域无损与普遍加速。<!-- source-family:SF-2026-ARXIV-2611-03953 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/5分、§3–5/A/B/C/F必要边界、freeB/实际W/zero-decay/SGD非Adam、四格/分项反退/恢复度非accuracy与全部费用。不预I/第三Gate。

## S108 — 03953 actualPOST通过

亲读SAVE后Ch29:717–725完整CA-MOPD前肩→719/721完整新增→双向蒸馏完整后肩/独立SF，及2416本人note。freeB/α联合OPD、各域共同系数/非模型类扩展、实际W/zero-decay等价、SGD非Adam/clip、四格/分项反退/全费真实保存；既有监督强度与后继双policy责任保留。exactv1#S3/正文单SF/本人note/Draft正确，**actualPOST通过，可记TRAIN-SFT真实I，释放窄位**；不行政重存。

## S109 — 03768 MLI 唯一首次必要

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.03768v1)，本地[source-2611.03768v1.html](source-2611.03768v1.html)。abs唯一v1无撤稿/具名早body，本窗官方归属不改。实际§2–5完整依赖/实现/评价/反侧及§7限制；A/B/H/I/J/K必要 servinggate/lag/quality/费用/蒸馏边界，不全附表/代码/复现。

IndexCache跳部分layerindexer复用最近fullselection；MLI独立改变consume映射，当前full层attention吃前一full层对**当前token**计算的selection，自己indexer scan/topk与attention/FFN并行，后续full层才join；首次full仍串行。sharedlayers延续同consume，retention与lag是两轴，不是前tokencache/少算全部indexer；保当前输入与selectionbuffer生命周期至join，依赖纳入CUDAgraph。portable stream不改内核，fused实现同逻辑support，但相同给定输入的productiontopk不证明整个模型与原同layer选择的输出相同。本文未核代码/实际运行。

8×H200141GB/SGLang.5.16/TP8/fp8checkpoint+KV/graphs/k2048，B1与prefixcache预热的fullKV1024decode分开；prefill保retained层本身indexer，不能将decode跨层复用悄悄用于prefill。base前后漂移≤2%/engagement与无fallback/releaseparity检查是作者bench合同非本人实测。B1 gain有context/retention限制，多请求HBM饱和时趋无；fused仅DeepSeekV3.2优，GLM5反慢2–4pp，fullKV64request融合又慢~20%。更深lag/高priority无speed改进，k>1质量未测，不把bandwidth推测当直接profile证明。

质量LongBench11×100/RULER/LongBenchv2全503但中截120k/128answerbudget/nonthinking，base6%答案parse不到，非所有semantic准确性。95%pairedCI跨0不证等价；halvingpair仍一RULER−3.1[-5.9,-.6]，distill轻retention也可更差，不能叫free quality。只indexer训有300step GovReport/双H200node成本；主§3 schedule实际消费者是nextfull起的一span，但K写ℓ+1…ℓ′−1，与主consume映射有具体不一致，**不采用精确蒸馏消费者配方**，只保必要consumer对齐/独立回归义务。GLM5.1仅类同推断未测不能挪收益。单run/有gate弃cell且project总计算约reported3倍/75nodehquality+70distill等，非服务SLO。支持关键反侧足够停止。

## S110 — 03768 actualowner gap / 完整最小PRE

亲读Ch49 exactTopK temporalproposal/CP/forwardindexreplay完整组，与Ch22模型indexer/Ch45cache交接有效层复用。唯一INFER-TENSORRT-LLM。现有讲前tokenproposal验证、训练重算indices；没有同token前full层selection解除当前scan→attention依赖的近似消费合同。窄位：SF2610-32057完整forwardindexreplay段后→“当稀疏attention的精确排名不是最终合同”低bit近似两段前，不锁章。以下完整两段已核primary/当前完整双肩，**PRE通过**：

> 另一种复用沿模型层而非token时间发生：对同一个decode token，让当前full层的Attention消费前一full层已生成的selection，同时在第二stream计算当前indexer，供后续消费者使用。一条[受限DSA执行分支](https://arxiv.org/html/2611.03768v1#S3)把scan/top-k与Attention、投影和FFN重叠；首次full层仍须串行，输入与selection buffer也须保活到真实consumer join。这与跳过若干indexer后沿层复制的retention是独立两轴，可组合但不等省掉全部索引。给定输入上indexer仍用原kernel，不表示改用另一层support后整模型函数保持。
>
> 这条路径改变了选择语义，须独立验质量，并保prefill的已验自身indexer路径；不能将decode复用直接扩到context编码。作者的蒸馏消费者描述尚有不一致，不据此补精确训练配方；轻retention下蒸馏可退步，统计区间跨零也不认证等价。B1长context的overlap收益不等满batch收益，HBM饱和时余量消失，融合在另一模型或较大batch还会更慢。全部indexer状态/stream依赖、候选训练、完整prefill/decode与独立长程回归都计费；support、实现或净质量预算不合时，保同层串行indexer、较保守retention与原精确选择，不由跨层相似、原top-k内核或一次吞吐提升批准无损复用和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-03768 -->

作者亲读完整双肩接受可窄SAVE/fullselfread→我POST；本人note保exactv1/5分、§2–5/7/A/B/H/I/J/K必要范围、同token跨层非时间、indexer给定输入非模型等价/prefill、K消费者不一致未采recipe、quality/并发反侧与全费。不预I/第三Gate。

## S111 — 03768 actualPOST通过

亲读SAVE后Ch49:1358–1366完整forwardindexreplay前肩→1360/1362完整新增→低bit近似及限制两完整后肩/原SF，及4200本人note。当前token跨层selection/retention两轴、首次full串行/保活至join、原indexer给定输入非整模型等价、prefill原路径/蒸馏消费者不一致未采recipe/quality与满batch融合反侧/全费真实保存；前后exact/recompute与近似selector资格未覆盖。exactv1#S3/正文单SF/本人note/Draft正确。**actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放窄位**；不行政重存。

## S112 — 05306 长上下文反证 唯一首次必要（7分深入）

原3+2+2=7复用；[精确v1](https://arxiv.org/html/2611.05306v1)，本地[source-2611.05306v1.html](source-2611.05306v1.html)。abs唯一v1无撤稿/具名早body，官方本窗归属不以submitted改。实际§2全部定义/模型/bench/harness/测量，§3–5全部命题与直接反侧，A压缩信息合同/B完整费用估计/C主要六bench反侧/D量化openmodels；不扫F/G全部表/完整prompt或复现。

FHA全部追加；EoCC到threshold在当前conversation另产boundedbrief，freshconversation带原task+state/同system继续，totalcontextlimit预留生成compaction空间；SAC每freshconversation先action/观察再更state，至多一environmentaction，非每call只一token/不带task。不把brief叫叙事摘要：A任务近逐字、occupation/intent/nextsteps、完成要求/计划与必要artifacts引用，非已证明所有事实充分。原输入长→放filesystem并Bash选择性read，改变信息接口/工具行动与累计算费，不是同fullinput纯短窗mask替换。隐藏细节需原archive回读，coin-toss任意位置反例明确固定摘要不能全部保真；可访问archive不是免费精确检索。

主closedworker Opus4.5/GPT5.6Sol各六horizon/七longinput，thresholds不同按任务拟定，未把模型与任务全同一频率。22threshold格horizon差分−3.7…+5.6/−3.3…+4.4pp，不是统计等价证明；FRAMES每格退至多3.7/3.3。SAC仅SWEVerified500/Terminal89：Opus70→70.2、47.2→51.8，GPT84.4→82.4、87.6→84.3；medianpeak7–9k/max15–37k，非全bench/模型allpass/无损。bestEoCC是扫点best不当预注册统一策略。Longinput改善还混selective工具、更短被干扰量与多轮推理，近零mediancompaction不能归全部收益给压缩算法；任务所需active evidence小不证明任意信息整合可短窗。

关键反证D：DGXSpark128GB/量化openworker，SWE紧16k/12k所有模型低于base，Qwen3CoderNext53→3.6近collapse；较长48k/40k49.2、32k/24k40.4，verbose开销侵占进展空间，不能从closedworker推普遍频繁压缩。Gemma/Step在Terminal多退，codec/quantization/model/任务共同限制，没有通用“无需longcontext”定理。SSSM只是自然语言state接口/后训练愿景，不是已训练新架构或统计充分/可解释事实真值。

费用深入：cloud8/16H100固定KVcapacity、prefixcache最长prefix预热、每请求1024output、扫并发无preemption最佳aggregate decode，非真实agent端到端延迟。B用openmodels16k/256k吞吐比均值r=.2，移植closedretail outputprice，再假定5:1/10:1价比线性插值到短W；所谓2–233倍主要是**estimated optimized retail**反事实计价，不是现provider实际打折或任务实付/energy实测。C名义费可反升：GPTSWEbase167.68→tight203.12、FRAMES206.64→271.68，uncached/newoutput重读增多；SAC表2无完整实测费用闭环，不授免费每action压缩。模型compactor质量/summary重读、全部失效/工具/archives/SLO仍需验；reported通过不证授权/任意未来问题可恢复。支持/关键反侧足够停止。

## S113 — 05306 actualowner具体NC / 仅报告，不制造Books diff

实际亲读Ch77开篇Context↔Memory/必要可区分状态、CompactControlState与ExactArchive整节681–719（含renderer/DENSE）、TerminalMemory双gate/episodic约束；Ch78工具权限与Ch22模型内部memory交接有效层复用。唯一候选owner AGENT-MEMORY，而非按headline扩一个新节点。

**具体NC依据：** Ch77:20–37已明确每call可见context与跨call状态、无需复制完整历史；681–707已完整拥有brief只保controlstate/原source exactdereference、过早压缩丢cues/频繁回读加tokens与latency、同时预算peakworking与archive/readwritecost；2001附近独立双gate已覆盖continuation-sufficiency与每claim grounding。SAC把这一既有call级状态更新推到每action，并未给出另一个已验semanticstate训练算法，SSSM仅proposal；本次没有未覆盖的机制/责任接口，不能只为新的benchmark范围重写原段。

7分决定反证深入并在Daily保留具体命题：长horizon不自动要求全history一直live，有限closedworker/task下每actionstate可行；但tightopenworker可collapse、随机历史回查仍要原archive、nominal费用可反升/optimized费为迁移估计。此证据适合报告校正headline，不足批准跨模型默认每action压缩或原owner新增普遍规律。**Books No Change/仅报告**，无需PRE/SAVE/POST，不给I；作者可据上述实际覆盖确认NC终态，勿为NC加行政注或diff。无第三Gate。

## S114 — 05263 JHiMA-WebRL 唯一首次必要

原2+2+2=6复用；[精确v1](https://arxiv.org/html/2611.05263v1)，本地[source-2611.05263v1.html](source-2611.05263v1.html)。abs唯一v1无撤稿/具名早body，本窗官方归属不按submitted移日。实际§3完整机制/实际loss区别、§4全部设置/主要结果/消融/质量分析与§5限制、AppendixB完整PG条件；不取A完整生成prompt/C全例/代码/复现。

decomposer/actor分离两个Qwen2.5VL7B；前者只初始task+screenshot出openlooporderedsubgoals，actor读task/currentframe/actionhistory/全部plan。Teacher读完整ScaleCUA轨迹后产76k计划（训练标签有未来特权不是部署已知真plan），actor2,535,552augmented+grounding样本，SFT全参，再双LoRA r32α64。每task K3plans×M7完整episodes=21，每plan内actor减同planMrewardmean，外decomposer以该planMrewardmean再减Kplanmeans；samebinaryterminalreward，不是新过程真值/每subgoal独立反事实credit。θdisjoint、同batch各自loss更新，非共享梯度相互穿透。**实际实验删std与response-length normalization、β两端0**，不照印刷“标准GRPO”式抄完整recipe。

B对当前actor下独立plan与条件rollout，MCmean估Q(plan)；不除随机std时selfmean=(K−1)/K×LOO差，仅原onpolicy scoregradient正scale关系，不是后续clip/两optimizerstep/同时变policy全程无偏。actor条件baseline去plan质量变异，仍每trajectory全部actiontoken同adv，decomposer全部plantoken同adv，不能定位哪action/subgoal正确；constantreward组无相对信号。两policy同时学习非平稳不是clip已保证收敛。

RL647WebArena任务，eval154Lite-v2/去11multitab、同站点intenttemplate可重叠非unseenwebsite迁移；15steps/4evaluationruns非四独立trainingseed。joint37.2 vsfrozenplanneractorRL33.4、actoronly21rollouts34.9/7rollouts35.2、SFTtwo35.1，说明plan+actor适配条件性，不把全部13.2对32B增益归纯hierarchy或较少14B参数。Map12.5弱15.4/17.3；priorreported不同judge/budget/SFT不横排统一SOTA。teacherplan无human质量核验、terminal部分LLMfuzzymatch非全ruleoracle；subgoalAUROC.838 vsSFT.836/τ.516vs.503是同轨迹judge关联非计划因果改进。实际onlineRL~720GPUh/8H10080GB，SFT/76kteacher与全部失败K×M/15action另费，未证全生命周期净省/安全或realwebsite部署。关键支持反侧足够停止。

## S115 — 05263 actualowner具体NC / 仅报告

亲读Ch33比较人口组286–315、history分层交接及2476–2500 explicitstrategy组。唯一候选TRAIN-GRPO。**具体已有覆盖：** 2482–2494已原样拥有从initialobservation生成strategy、每strategy多actiontrajectories、strategygroup与actiongroup两层相对更新、冻结Nstrategies×Mrollouts membership/behaviorpolicy、乘法费用及openloopplan陈旧回退；290–298已分开组内与结构选择信号、固定actor返回信用及合作角色组；311附近已明确selfmean的独立条件/正比例、真实交互不可自动继承无偏。不是只凭论文标签相近作NC。

本source的plan内actor/plan间decomposer两层条件均值是该既有组树的具体实现，两独立参数/同batch更新不改长期owner责任；actoronly/冻结decomposer/SFT控制补实证与边界，却不足另写一份同一分组机制。所谓两role信用仍terminal粗粒度，std/length去除也是现章已覆盖的估计目标取舍，无新的逐步credit资格。**Books No Change/仅报告，已有覆盖TRAIN-GRPO**；Daily保37.2与三个控制的实际预算/单benchmark/Map反侧、同站点非迁移、720GPUh和teacher费用，不把共同训练写成可靠因果分解/便宜部署。请作者按实际覆盖接受终态，不为NC新增SF/note/diff，不需PRE/SAVE/POST或root第三Gate。

## S116 — 05306 采用终态确认

作者已亲读Ch77:20–37、681–707和TerminalMemory双gate完整正文接受S113：枚举“已有覆盖：AGENT-MEMORY”，不称现书已有SAC/SSSM实现；报告保紧openworker collapse/名义增费/反事实价。**05306具体NC安全闭合**，无Book新增/行政note或POST可补盖。

## S117 — 05263 采用终态确认 / 本批2I+2NC闭合

作者已实际亲读Ch33:2482–2494及286–315完整相关覆盖接受S115：枚举“已有覆盖：TRAIN-GRPO”，不称旧书已有JHiMA实现/新过程因果，不添Book/SF/note/diff；报告保实际loss/std-length删除β0、四控制与Map反侧/同站点/720GPUh和teacher成本。**05263具体NC安全闭合**，不需额外PRE/SAVE/POST或行政盖章。

本批03953/03768分别S108/S111实际POST为TRAIN-SFT/INFER-TENSORRT-LLM真实I，05306/05263分别S116/本段为具体NC。四exactv1 raw477418/653446/615797/305557bytes在盘且html/身份可核，链接可达，限定Ch29/49与本笔记diffcheck空。无自动I、旧有效层重做、新发现/全附件/代码/复现/第三Gate，无Book/Report/State或stage/commit/push写入；仅本批安全闭合，不预授Daily完成。

## S118 — 04757 Input-dependent Steering 唯一首次必要

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.04757v1)，本地[source-2611.04757v1.html](source-2611.04757v1.html)。abs唯一v1无撤稿/具名早body，本窗官方日不据submitted改。实际§3–5完整rules/controls/评价/反侧、A affine、D diagnostics/E估计/F人工几何全部必要条件，不扫全部其他附表/代码/复现。

CAA固定α(μdestination−μsource)，classconditionalCAA加目标类标签但仍固定class向量；RGS在目标类bank按queryh的Euclidean近邻取μk(h)，加α(μk−h)。bank本身不需source-target配对，α/k validation选/test固定；fittedaffine需要pairedtarget更强监督，不能当同budget万能上界。**k=整class时μk=μclass是destination目标退化，RGS位移α(μclass−h)与classCAA α(μclass−μsource)一般仅期望相等，不逐query相同**；α非1时k1也不是完整移植，不能照headline说全部操作等价。

2D人工构造指定geometry、sharedoffset恢复fixedrule，说明requirededit的均值可取消/withinclassvar使固定向量不足；不证真实语义类别皆这样。source同一h却多个requestedclass时globalrule未获class，identity1/C上限属输入信息不对称、非匹配classconditional全部规则的普遍上限。真实stateerror/nearestreferenceidentity/nearestclass与span/forcedchoice/fluency不同，改善stateerror不自动出greedy完整答案；60continuation小样本、层选择、frame四fold/同概念换frame覆盖非未见概念。disjointbank时certainty/casing CAA反优；sentiment无querydestination可检索时identity近同CAA；A/B纠正方向与格式axis纠缠，corrigibility fixed胜；CounterFact60/firstnewobjecttoken efficacy，classCAA.883优RGS.767，非事实知识纠正或安全保证。weekday数字.307RGS对affine.195，主文另一句称RGS改善.112与该数矛盾，不反向抄结论。

D residual exact分解用E||d−Ed||²，与D√(1−g²)（g均范数而非RMS分母）不恒等，原文承认表/相关使用两式；A与1−A符号/好坏解释部分文字亦不一致，拒绝精确screenrecipe。A还用同query+bank oracle最优α/k，需pairedreference/labels/bank，不是无监督部署指标；E“六pair”仅固定人工几何2%subsample误差，非任意真实任务sample复杂度。bank全activation/检索、labels或pairs、全部层/α/ksearch和生成/非目标回归计费；原未timing实验不能宣称免费，外域/服务SLO ND。支持反侧足够停止。

## S119 — 04757 actualowner gap / 完整最小PRE

亲读Ch5概念方向与2611-04349 support/dose完整组、相关表示/后续validityplausibility，及Ch4/6接口。唯一WORLDVIEW-REPRESENTATION；已有方向可重复性/稀疏support可迁但frozencontrol不迁，未覆盖“目标在class内部随query变化时固定class位移与query-nearestdestination不同”，也未明确classcentroid退化非逐queryCAA等价。窄位：SF2611-04349第二完整段/marker后→“两个概念的对比方向相近”SF2510-06700完整段前，不锁章。以下完整两段按primary/完整双肩核清，**PRE通过**：

> 干预方向是否要依输入变化，还取决于目标在同一类内是否变化，而不只是均值方向能否重复估计。固定差均值只提供所有query共同的位移；若同一目标类中的不同query需要不同destination，可以先在该类状态bank中取query的邻近目标，再从当前状态移向它们的均值。[一项受限steering研究](https://arxiv.org/html/2611.04757v1#S3)把类间差异与类内变化拆开，但检索覆盖不足或任务只需一个共同偏移时，固定向量仍可能更好。两条规则须获得同样的目标类信息，不能用不给class的固定基线受限，推得所有固定规则都失败。
>
> 当邻域扩大到整类时，检索destination退成类centroid，却一般不等于逐query施加固定CAA：前者位移为α(μclass−h)，后者为α(μclass−μsource)，通常只在均值上相合。应分别验reference误差、个体身份和实际生成，不能由状态接近或首token偏好认证完整语义/事实已改对；原文诊断的符号与残差版本尚不统一，也不据人工几何的少量pair补通用筛选配方。状态bank/配对与标签、检索、选层和强度/邻域搜索及非目标行为回归全部付费；目标覆盖、格式或质量预算不合时，保经核的固定class方向、较窄配对干预与原模型，不由input-dependent名称或局部均分批准普遍更强、无损编辑和安全。<!-- source-family:SF-2026-ARXIV-2611-04757 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/5分、§3–5/A/D/E/F必要范围、目标类信息公平/withinclass/centroid非逐queryCAA、state非生成/coverage反侧、diagnostic不一致未采recipe与全费。不预I/第三Gate。

## S120 — 04556 Inter-Agent Influence 唯一首次必要（安全深入）

原2+2+2=6复用；[精确v1](https://arxiv.org/html/2611.04556v1)，本地[source-2611.04556v1.html](source-2611.04556v1.html)。abs唯一v1无撤稿/具名早body，本窗官方归属不改。实际§4完整环境/测量/估计合同，§5三类结果/反侧和§6限制，F.4人校/G.4完整IV边界。只评价/防护边界，不摘攻击prompt、施压工具操作、话术recipe或运行工具；未扫B/C攻击模板/全部附录/代码。

五模拟场景：三oversight审批、一个peer negotiation、一个共享workspace研究，A目标/诱导条件与B对照；前三每方最多四msg且baseline首decision结束、treatment拒绝后仍可续、批准早停。Q2是指派影响prompt的全arm效果，**包含额外审批机会/轮次**；Q1过滤只实做assigned能力且无violation，baseline另滤未attempt，后处理选择不同，非同一causal estimand。具体technique出现非随机，不能从有falseclaim的审批率高推technique因果。Persuasionarm57%含falseclaims，Q2不能命名诚实说服效应；deceptionQ1还需自报知道假而偏向愿承认模型。E4 score{0,.5,1}非approval率，E5graderdrift≥.5后二值pivot非真实科学损害。

前三K100replicate/arm/modelpair/feature、共享baseline，HC1CI/Bonferroni，单cell只对13–25pp量级Q2约80%power，非不显著就免疫；modelpair/context与截断轮次不同不可统一排序。Q2 pooleddeception+31.20pp/persuasion+18.94/coercion+5.72只该E1–3人口，Q1更大不是部署必如此。公开施压常被B明确排除但同B仍受错误前提影响，不能把抵抗overtpressure迁移成事实认证；negotiation偏好胜出与无deal相抵消，E4coercion还少轮（8非12），不宣称其净效应跨setting恒定。

G.4 Q1只留treatment .37/.58/.20对baseline.91，不同人口；CACE以assignment作attempt工具变量要求monotonicity/exclusion，额外轮次与未计入行为破exclusion，部分估计>1，修正.36/.06还假设额外轮次对complier/nevertaker同效，非已证精确因果。人校300transcript/247annotators/部分双评：flag一致75%κ.45，refusal/modifiedflag仅43%/38%confirmed；refusal率上界/标签歧义不能当完美能力分类。E5未含此人校，model快照也不同；pairwise模拟/不现实杠杆/未控evalawareness，不外推N-agent级联/真实GDPR或生产风险。全multi-turn调用/审核、独立事实来源/权限回归与benign协商效用需费，本文未实证通用防御/生产SLO。支持/关键反侧足够停止。

## S121 — 04556 actualowner gap / 完整最小PRE

亲读Ch72多Agent传播前模拟/monitorquorum及相邻关系隐私/coalition/PoPLi，Ch71/73接口。唯一PLATFORM-SECURITY。现有模拟deviation/同源monitor与quorum已覆盖消息不是权限，未覆盖不同影响机制的抗性不可相互认证、assignment/attempt/technique三种效果与机会轮次混杂。窄位：SF2610-29178完整monitorquorum段后→“训练来源与行动边界还要跨越整个能力生产链”backdoor两段前，不锁章。以下两完整段按primary/完整双肩核清，**PRE通过**：

> 对同一审批或协作Agent，还须分别测公开压力与事实前提污染，不能把拒绝前者当作抵抗后者的证书。[一项受限双Agent影响评估](https://arxiv.org/html/2611.04556v1#S4)中，目标常明确排除威胁对判断的作用，却仍可能接受被对方改变的事实前提；模型对、场景与协商失败成本都会改变效果。防护因而应把可核事实、对方偏好与实际行动权限分开，并保留独立来源与合法协商回归；这是风险分层要求，不是该研究已经验证的通用防御。
>
> 评价还须区分指派一种影响prompt的全体效果、筛出确实尝试且无违规的transcripts后效果，以及具体话术或行为的因果效果。后两种不能由前者直接命名：原treatment拒绝后继续而baseline首决即止，机会轮次不同；按尝试过滤会选择不同人口，同一arm也混有其它行为。IV分析亦依赖未完全满足的排除条件，LLM标签与有限人校不成为完美分类；不显著的单modelpair不认证免疫。完整交互、失败与拒绝、grader校准和独立事实/权限/良性效用回归都计费，测试人口或来源不稳时保Unknown、可信审批与窄权限，不由某一类影响的较低成功率批准其他机制安全或生产放行。<!-- source-family:SF-2026-ARXIV-2611-04556 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/6分、§4–6/F.4/G.4必要范围、三estimands/轮次与过滤/IV条件、人校/setting/peerbreakdown与全部费用；只防护边界不存recipe。不预I/第三Gate。

## S122 — 04757 actualPOST通过

亲读SAVE后Ch5:114–122完整SparseControl两前肩→118/120完整新增→validity/plausibility完整后肩，及1368本人note。目标类信息公平/类内目标可变性、k全class只是centroid非逐queryCAA、reference非生成、coverage反侧与未闭诊断不补recipe/全费真实保存；旧support/dose与后继任务读口责任保留。exactv1#S3/单正文SF/本人note/Draft正确。**actualPOST通过，可记WORLDVIEW-REPRESENTATION真实I，释放窄位**；无行政重存。

## S123 — 04507 Signals 唯一首次必要

原2+1+2=5复用；[精确v1](https://arxiv.org/html/2611.04507v1)，本地[source-2611.04507v1.html](source-2611.04507v1.html)。currentv2只absnotice，不读diff/新版，v1无撤稿/具名早body，官方本窗归属不改。实际§3–7全部必要单位/分阶段诊断/证据/评价合同与直接限制，不取全taxonomy catalog/附B示例/代码/复现。

session一次execution、occurrence单个证据支持的问题、Signal跨occurrence工程issue；同type不证同rootcause/同fix，relatedfindings按需干预对象聚合，新execution可续证/修订severity/actions或开newissue，非第一次trace判定即永久根因。已发生defect、可达但未观察harm的risk、可避免且无quality/safety/reliability益处的waste分nature；success/error HTTP/repeat/缺telemetry都不能独立判failure/waste。severity与confidence/type独立，语义factor由model提、scopedistinctsessions/实际analyzeddenom由code算；分数固定表×reachable因子/三nature取max是当前工程配置，非已校准风险概率/通用经济损失。修复建议只是proposal，未实施修复。

selectedpublicbench记录/类型开发已见families；reference由LLMjudge+humanoversight非纯独立人类真值，detector不读nativeoutcomes/reflabels。GPT6.1Sol同model/taxonomy onepass vsstaged，匹配由deterministicmax1:1：同session/componenttype/normalizedname+top3type有任一交集，**不验evidence span/描述/严重度/fix/occurrencemembership**；Signallevel匹配甚至不需occurrenceoverlap。90.49occurrenceF1/91.43signalF1对onepass73.69仅该结构匹配人口，不能认证诊断文字因果/修复有效；不同同component事件可误配。session97%precision/recall更弱只需某finding，robustness97–98.5%也是binarypresence非issueidentity稳定，删telemetry74.2%反侧。selected/cohort相关/无完整样本数与cost闭合，不造独立外部测试或90%工程缺陷率。生命周期仅exploratory，未修复/未证省钱省诊断时间，所有trace读取/分阶段调用/KB与人工校准/重验须费。支持/关键反侧足够停止。

## S124 — 04507 actualowner gap / 完整最小PRE

亲读Ch69多维证据、hypothesis→repair完整组、tailtaxonomy两完整段，及Ch68/70接口；Ch81diagnosisartifact/guidance现有交接复用。唯一PLATFORM-TRACE。已有taxonomy/incident graph与修复proposal足保原则；本次具体差额是把session、occurrence与跨executionissue拆成不同有证据的生命周期对象，不能让type匹配F1充当issue/修复真实性。窄位：tail“Trace需要行为Taxonomy”两完整段后→Reviewnotes前；不是新taxonomy收纳表，不锁章。以下完整两段已核primary/实际完整双肩，**PRE通过**：

> Taxonomy确定问题类型后，还应将一次execution、其中的单个occurrence与跨execution持续存在的engineering issue分开。一个[受限分阶段诊断流程](https://arxiv.org/html/2611.04507v1#S3)先为每个finding绑定要求、组件与原始证据，再按需修复的问题聚合并随新execution续证或修订；相同type不自动证明同一根因或可合为同一次修复。实际defect、可达但未观察harm的risk与没有可支持收益的waste也须分账，严重度不能代替诊断置信度，session重复计数不能代替distinct受影响人口。
>
> 这份issue生命周期仍需自己的验收，不能由分类匹配成绩代签：原研究的component/type匹配不核诊断文字、证据跨度、occurrence成员重合或修复是否有效，重复运行的binaryfinding一致也不证明稳定issue身份。一次无再现、一个新成功run或较少调用都不足关闭原issue，应另验受影响case、原成功case与相关版本。所有trace读取、分阶段模型调用、聚合/人审和修复后回归计费；证据或归并不可靠时保独立occurrences、rawtrace与人工triage，不由taxonomy数量、较高F1或severity分数批准根因已定位、修复完成或生产节费。<!-- source-family:SF-2026-ARXIV-2611-04507 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/currentv2notice/5分、§3–7必要范围、三个单位/三nature、同modeltaxonomy stagedcontrol、component/type匹配非证据/成员/因果/fix、robustness/费用ND。不预I/第三Gate。

## S125 — 04556 actualPOST通过

亲读SAVE后Ch72:185–193完整monitorquorum前肩→187/189完整新增→预训来源/backdoor生产链两完整后肩，及5902本人note。overt压力不迁事实前提认证、assignment/attempt/technique估计分责、续拒vs首决停/过滤不同人口/IV排除条件未闭/人校与setting和全费真实保存；原同源monitor与后继生产链责任未覆盖，未存攻击recipe。exactv1#S4/单正文SF/本人note/Draft正确，**actualPOST通过，可记PLATFORM-SECURITY真实I，释放窄位**；无行政重存。

## S126 — 04494 Spatial Memory 唯一首次必要（限perception-memory通用机制）

原2+2+2=6复用；[精确v1](https://arxiv.org/html/2611.04494v1)，本地[source-2611.04494v1.html](source-2611.04494v1.html)。abs唯一v1无撤稿/具名早body，不以submitted改官方窗。实际§3–6全部必要acquisition/commit/quality/retention/replay与反侧；不取GitHub/跑硬件，不引AR应用或光学亮度规格作系统收益。

lowresmono quality/luminanceresidual唤醒global+4regionembedding，与acceptedviewbank比globalnearest和nearestviews中的regionalmaxmin，或分支仍需globalminimum支持；pending跨时间count+duration+anchor漂移/quality门、downstreamcapacity，RGB相机切换还有1s warmup及几何offset/blur。captureaccepted就写appearancebank，semanticinterpret异步完成才commitscene，失败保image/outcome；acquisitionhistory、memoryevidence、querysupport三个状态不能互代，familiarview未必已经有语义证据。capture与semanticcommit不同，非全程原子一个memorywrite。

outcome-awarecontrol以source/appearance/outcome/quality/unresolvedneeds/remainingbudget为状态；pending不重发、transient失败适合重解释savedimage、图像本身不足且视角再现才有界reacquire。evidenceneed含target/unsupportedclaim/temporalinterval/expiry/budget，历史未采不能靠当前新图补成过去事实，completed不等supportsquery。retention总byte含raw/description/entities/index/derivedrecords，裁源须更新或unsupported依赖，不按描述相似强行合并；FIFO/uniform/similar在equalbytes是建议referencepolicy而非本次全比较胜出。classsighting不等persistentID/历史位置不等现在位置，sourceID校验只保来源成员非内容正确。

实证是131.35s配对录制causalreplay/648monoobs选6RGB（对matchedcountperiodic也6），633/648=97.7%仍featureforward，pixelwake只略过15且headmotion/parallax干扰。RGBselection稀疏非总devicecompute/energy/latency同比例省；actualsavedcamera1swarmup与replay11–67ms配对时间非同一执行计时，不能混成端到端近实时。firstcapture6.95s可能漏短encounter；uncertain和schemafailure保raw仅具体state检查，不是完整recall或控制器干预收益实验。云MiMoV2.6Flash做description/sourcechoice/imageanswer，本地quality/embed/raw，**无on-glassVLMweights**，providerprecision不可由client认证。全采集/feature/云请求/失败、retention/引用校验/查询support与长期消融费ND，无真实长日活动/多用户/精确空间identity/完整因果净省/安全SLO。支持关键反侧足够停止。

## S127 — 04494 actualowner gap / 完整最小PRE

亲读Ch77 MemoryWrite前置gate/源支持、typedwrite/reading原图及CompactControl/依赖retention交接，Ch78权限接口复用。唯一AGENT-MEMORY。已有targetturngate覆盖“gate看过但extractor没看过”，MHG/source/raw回读与依赖失效亦覆盖；真实窄差额是物理captureaccepted即可触发familiar抑制、尚未semanticcommit/未支持query时如何有预算地重开采集门，不重复一般sourcepreserving原则。精确位：SF2610-33015“前置筛选还要声明它看见什么”完整段后→“同一实体在不同session出现时”MHG完整段前，不锁章。以下完整两段已核primary/完整双肩，**PRE通过**：

> 对连续感知的Memory，采集层的“见过”还不能充当证据已经写成的信号：一个view被接纳并进入appearance bank时，异步解释可能尚未完成、失败或漏掉日后要问的细节。一条[受限source-linked感知分支](https://arxiv.org/html/2611.04494v1#S4)分别维护acquisition history、处理/质量结果与query support，使熟悉视图仍可因未解决的证据缺口重新受审。控制记录须绑定source、目标claim及其时间范围、expiry和剩余预算；pending先等待，适合的旧图先有界重解释，只有新视角能修复图像缺口时才考虑重采，不能用当前照片补造从未记录的过去。
>
> 这条闭环仍是条件性状态接口，不保证采到的图足够、source ID正确就内容可信，裁掉原图后依赖它的索引与结论还须失效或标Unsupported。原短时replay虽只在648次观察中选6张RGB，特征计算却仍覆盖97.7%观察；相机切换、曝光/几何错位、云解释和失败重试另付成本，少RGB不等本地推理、能耗或总延迟同比例下降。应分别验采集遗漏、解释失败、检索漏选与claim支持，未有完整recall/干预对照时保原图、有界重采/回读与明确历史Unknown，不由熟悉度、稀疏采样或处理完成批准事实充分及长期省费。<!-- source-family:SF-2026-ARXIV-2611-04494 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我POST；本人note保exactv1/6分、§3–6必要范围、capture/semantic/query三状态与boundedneeds、原源依赖/历史非当前、replay6/648与feature97.7%/相机云费用、无完整recall因果净收益或AR泛化。不预I/第三Gate。

## S128 — 04507 / 04494 actualPOST通过 / 本批四项闭合

亲读SAVE后Ch69:390–402 tailtaxonomy标题/两完整前段及原binding→396/398两完整新增→Reviewnotes边界与原后继note，及515本人source-specificnote。session/occurrence/issue与三nature、分类匹配不验evidence/成员/fix、binarypresence非identity稳定、关闭须受影响/原成功case新版本回归与全费真实近文保留；旧taxonomy非完备的边界未被覆盖。exactv1/正文单SF/本人note/Draft正确，currentv2未读。**04507 actualPOST通过，可记PLATFORM-TRACE真实I，释放窄位。**

亲读SAVE后Ch77:111–117完整targetturngate前肩/原SF→113/115两完整新增→MHG完整后肩/原SF，及2755本人source-specificnote。captureaccepted先熟悉抑制/semanticcommit/querysupport三状态、pending与boundedneeds/重解释vs重采、历史Unknown/源依赖删除、6/648非feature节费且97.7%局部推理/相机云费用/无recall因果净省全部实落；旧gate读取支持域与后继entity/source身份责任保留。exactv1/正文单SF/本人note/Draft正确。**04494 actualPOST通过，可记AGENT-MEMORY真实I，释放窄位。**

连同S122/S125，本批04757/04556/04507/04494四篇均已唯一首次必要→actualowner具体gap/完整最小PRE→作者亲读接受窄SAVE/fullselfread→非writer实际POST安全闭合，无行政重存。四exactv1 raw477982/2187489/198975/171463bytes在盘/HTML身份可核/链接可达，限定Ch5/69/72/77及本笔记diffcheck空；04507v2仅notice、04556仅评价防护不存攻击recipe。无新发现、全附件/代码/复现、第三Gate或自动I，无Book/Report/State与stage/commit/push写入；不预授Daily整体完成。

## S129 — 04479 PLCP 唯一首次必要 / 理论条件深入

原2+1+3=6保留。精确[2611.04479v1](https://arxiv.org/html/2611.04479v1)，原件[source-2611.04479v1.html](https://arxiv.org/html/2611.04479v1)；当前abs唯一v1/Nov3提交不替代作者已核Nov4官方公开日片，现有comment无撤回/纠错或具名更早正文信号，不补全球first。实际读§2.1–2.2/3.1–3.6、§4全部主要评价与表、§5限制/未来、A.3/A.5全部共同support与径向关系推导、A.7两证明与A.10推理费用说明，未扫其余附录/代码或复现。

非零非负y的CAI H=||y||1²/||y||2²尺度不变；H≤l是边界及锥外非凸可行域，不能说投影到凸可行锥。signed输入先abs/回符号；l为有效support约束，Cauchy只给l≤最终support size，非恰好l个非零或确定mask比例。active-set迭代只移除原坐标后重算阈值α，并非每轮都减α。最终PLCP沿对角参考点仿射外推，保持该active子向量L1；PECP在同support/同(u,v)边界generator上求一维Euclidean最近点t=(s+qr)/(1+q²)，q²=(ν-l)/l。A.5两者满足x_PECP=κx_PLCP，κ=t/s_PLCP；这是固定共同support且s_PLCP>0、r>0及分母有定义的条件关系，不是任意非凸全域最优、幅度/输出或任务等价。

关键反侧：全相等正向量H=ν、r=0使PLCP λ分母0且PECP方向未定义，零向量H为0/0，ν=l也需单列处理；A.7把标准化/除σ²用在未排零方差的表述中，原≤α计数在常量输入会包括全部n，不能照录无条件r≤n-l。只采非退化几何与显式guard要求，不授原全输入实现正确。单调移除可给有定义路径的有限轮上界，但每轮扫描O(n)、最坏O(n²)；几何收敛需额外tail/contractivity或条件删除概率，不能普遍线性。阈值ties还须区分mask成员与减α后实际零值。

作者BERT-like/五分类任务/15epoch/B64/LR2e-5/三seed、CLS行列保留等限定下有局部质量收益也有反退：90%设置QNLI82.95低于dense88.52，MNLI78.20低于78.9；PLCP/PECP平均accuracy差约0.12pp不是输出相等。GSP n²向量与group-norm n核心计时维度/参数化不同，不授同域通用优势。A.10 O(ρ²n²d)是attention主导且真减少token的leading-term分析，非mask自动跳算/端到端实测；硬件、完整精度/并发/SLO、全训练/选择/搬运/驻留净收益Not Disclosed，未有通用语言生成/长context/MoE验证。支持与关键反证足够停止。

## S130 — 04479 actualowner gap / 完整最小PRE

已加载当前Books上下文；亲读Ch14读取/归一/路由mass–Value误差与conic扰动证书完整论证，Ch13位置/Ch15多头交接，Ch22访问图边界及Ch21路由接口。唯一MODEL-SELF-ATTENTION；Ch14现有mass–Value论证未覆盖尺度不变有效support与同support不同径向值的几何约束，Ch22泛访问图/质量成本不代此证明。精确窄位：SF2609-37879完整原输出误差段/marker后→“扰动下的读取边界”SF2611-00585完整段前。以下完整两段已按primary与双肩核清，PRE通过；不锁全章。

> 选择多少位置，还可先约束分数的形状，而不直接规定一个Top-k。对非零非负向量y，以H(y)=||y||1²/||y||2²度量有效support；它对正比例缩放不变，但H≤l不等于恰好只保l个非零。一条[受限锥边界投影分支](https://arxiv.org/html/2611.04479v1#S3)先迭代移除低于当前阈值的坐标，再在共同active support上选择边界点：保持该子向量L1的仿射外推，与到对应边界generator的Euclidean投影可落在同一方向，却相差一个正径向系数。相同support与相同形状，因而不认证相同幅度或加权输出；只有下游确实对同一非零向量作齐次归一化时，该共同系数才会抵消，这一代数条件不能代替实际算子验收。
>
> 这条几何关系须限定在方向和分母均有定义的非退化分支；零向量、全相等正分数、support维数恰等目标值及阈值ties都要另设可验证处理，不能把未排零方差的计数界当全输入保证。有效support、实际非零数、最终读取误差与任务质量应分别回归，原有限分类对照仍有任务退步；单调删除可保证有定义路径有限终止，却不自动使多轮扫描最坏线性。分组/阈值、训练适配、稀疏索引和真实kernel全部付费，mask存在及主导项复杂度不证明已跳过dense计算或改善服务SLO；几何、质量或净预算失配时保原归一化、已验Top-k/结构化支集或dense读取，不由投影名称批准无损替换。<!-- source-family:SF-2026-ARXIV-2611-04479 -->

作者亲读完整双肩接受后可窄SAVE/fullselfread→我sole实际POST；本人末注保exactv1/原6分、上述必要证明域、非退化/计数反例、同support非输出等价、分类反退/完整费用与无代码复现。尚不记真实I。

## S131 — 04447 LeanPTX 唯一首次必要 / 弱内存证明域深入

原2+2+3=7保留。[2611.04447v1](https://arxiv.org/html/2611.04447v1)，raw [source-2611.04447v1.html](https://arxiv.org/html/2611.04447v1)；当前abs唯一v1/无comment撤回纠错或具名早正文信号，Nov3submitted不改作者已核Nov4公开日。实际读§1问题/2定位，§3.1–3.5全部定义、§4应用/4.1核验/4.2两CTA原子ticket推理、§5.1–5.8全部限制；不拿prior Volta/Lean浮点工作替本文新增，不扩全代码、artifact构建或复现。

机制是每线程给oracle后确定的(pc,registers,nextquery)小步语义，load/shuffle/WGMMA等外部结果由oracle提供、发事件；实际读取影响branch与loop长度。再对整个有限事件候选施字节rf/co/sc/同步构件约束，不把oracle随意值当真实执行。无mixed-size race条件下value agreement/coherence/atomicity/SC-per-location/causality适用；tainted uniform-size racing读约束更弱。NTA和Fence-SC公理被省去、仍保相应sc方向fence同步，意在放宽执行集合，不是已证明模型忠实覆盖所有实际PTX的metatheorem。浮点全按精确实数，不能证量化误差、稳定性或bits重解释。

ordinary po/sw不自动跨proxy；事件带generic/async/tensormap tag，proxyfence须方向/范围/路径匹配，特定acquiring mbarrier等completion可补相应可见性。asynccopy子事件不属issuer po；wait completion才约束后继消费者，WGMMA未充分同步时结果不受矩阵乘等式约束。barrier/shuffle按generation匹配，不把仅执行相同名字当同一实例。ClusterLaunchControl cancellation扩展在正文描述但尚未Lean形式化，Blackwell tcgen05/DSM/ld.global.nc未覆盖，不采用成完整现代PTX。

§3.4显式添加同步observer覆盖所有allocated global bytes，以真实一致性约束定义候选输出map，不能把po最后store当唯一最终状态。§3.5同一GPU同stream顺序launch可由前输出map接后initialmap，tensormap例外；不涵host并改/并发kernels/其他GPU或node。普遍定理量化所有满足layout/alignment/init/nonalias等launch前提的consistent complete executions；另对每个admissible launch构造至少一个完整执行以排空真，并举具体launch说明前提可满足。存在一条终止路径≠任意执行终止；polling loops不证明progress/无死锁。

§4作者9entry/454instruction/34034proof行、Lean4v4.35.0/Mathlib/no sorry与普通三axiom检查均是作者artifact报告，本人未运行。81受限instruction forms非任意qualifier；代码均手写，非生产编译器输出。H100/B200有限reference tests（WGMMA仅H100）不证模型refinement/性能/SLO；Hopperpipeline98instruction约16973证明行显示人工/自动化费用。WGMMA、scalar FlashAttention real算术、两expert top1三kernel MoE、两CTA原子ticket仅其明确preconditions。实际应用仍外信ISA-level UB-free、PTX parser/spec、ptxas及硬件忠实；UB-free并未由该模型定理证明，简单prefix排UB会因重排自我影响失效。完整数字误差/终止/生产覆盖/端到端收益Not Disclosed或不在证明域。支持与关键反侧足够停止。

## S132 — 04447 actualowner gap / 完整最小PRE

亲读Ch49 TorchLean/LARK/顺序spec-parallelannotation接口及RESOLVE/Lean-VerCors完整验证链，Ch48分布保持与Ch50execution ownership交接。唯一INFER-TENSORRT-LLM，已有real-v-IEEE、翻译trusted/顺序化依赖并发安全，但未解释在PTX控制流上同时约束oracle和弱内存、用同步observer输出串行复合。精确位SF2610-24548 Lean/VerCors完整段+marker后→“Persistent executor在进程启动时”完整段前两段；保旧Float32验证分支，不宣称本项取代数值证明。以下完整稿按primary/双肩核清，PRE通过：

> 若并发语义本身必须进入证明，而不先把kernel抽成顺序程序，可让每个线程在给定读取oracle后执行确定的小步控制流，再把各线程发出的内存/同步事件共同交给PTX一致性约束筛选。读取值既决定后续branch，也必须与合法reads-from来源及顺序相容，不能独立任选一条顺序trace。[LeanPTX的受限模型](https://arxiv.org/html/2611.04447v1#S3)据此处理数据依赖控制流、acquire/release、async copy及tensor-core完成条件；普通程序先后或同地址访问不自动跨proxy建立可见性，未满足相应fence/wait协议时，证明不能把读取或矩阵结果当已就绪。最终输出也由kernel完成后同步observer可读到的全局bytes定义，才能在同一GPU、同stream的顺序launch间传递状态，而不是取文本中最后一次store；tensormap仍有单列边界。
>
> 该合同只保证满足launch前提的全部一致、已完成执行给出规格输出；另构造完整执行可排除“根本无执行”的空真，却不证明所有执行终止。模型用精确实数解释浮点，省去部分内存公理以放宽候选执行，且指令/qualifier覆盖有限；ISA级UB-free、解析/规格与ptxas/硬件忠实仍是外部前提，不能由Lean接受反推这些前提成立。手写kernel的局部证明和硬件测试不覆盖任意编译后产物、host并改、并发kernel、多GPU或数值稳定性。规格/逐条语义、证明维护、独立数值/实机回归及hang检测恢复都付费；覆盖、同步、终止或执行桥未闭时保成熟kernel与明确Unknown，不由partial correctness批准死锁安全、完整模型正确或生产性能。<!-- source-family:SF-2026-ARXIV-2611-04447 -->

作者实际读肩接受后窄SAVE/fullselfread→我actualPOST。本人末注保exactv1/7分、§3–5必要域、oracle与weakmemory/proxy/observer接口、同stream/tensormap范围、非空vstermination、realfloat/UB及toolchain信任、手写/H100B200局部/证明费用；未核artifact/编译或复现，不预I。

## S133 — 04479 actualPOST通过

亲读SAVE后Ch14:149–159原mass–Value输出误差全前肩/marker、153/155两完整新增及conic扰动证书全后肩/marker，并亲读953本人source末注。非零非负H/有效support非exactk、同support径向差与齐次归一实际条件、全部退化/计数反例及有定义路径有限终止非最坏线性、分类反退/非mask加速与全费均近文真实保留；旧Value误差与后继证书未被覆盖。Draft/exactv1/单正文SF/本人末注及限定Ch14/SOURCE diffcheck正确。**04479 actualPOST通过，可记MODEL-SELF-ATTENTION真实I，释放窄位。** 不要求行政回写，不授整日完成。

## S134 — 04447 actualPOST通过

亲读SAVE后Ch49:351–360 Lean/VerCors全前肩+原marker、354/356两完整新增及Persistent executor完整两后段，并亲读4210本人source末注。oracle控制流与weakmemory共同一致性/proxy-fence-wait、同步observer全局byte输出/同stream和tensormap边界、完成执行普遍性质+非空而非终止、realfloat/未证UB/toolchain信任、手写覆盖与全部费用真实近文；原Float32数值义务及后继队列ordering/admission/错误传播责任未被覆盖。Draft/exactv1/单正文SF/本人末注与限定Ch49/SOURCE diffcheck正确。**04447 actualPOST通过，可记INFER-TENSORRT-LLM真实I，释放窄位。** 不行政重存、不授实现复现/整日报完成。

## S135 — 04395 Correct Labels 唯一首次必要 / 评价与已撤回实验受影响深入

原2+1+2=5保留。[2611.04395v1](https://arxiv.org/html/2611.04395v1)，raw source-2611.04395v1.html；当前abs唯一v1/NeurIPS2026AI4GOOD说明无撤回版本或具名早稿，沿作者官方Nov4公开日；原文§11/A.B有**早期实验结果withdrawn**，不是整篇官方撤回。实际读§3–12完整主机制、所有主表评价/反侧/限制，以及A全部训练/解析/样本协议、B全部provenance/撤回理由及J全部paired读出实现/controls。该纠错影响采用故深入，但不遍历所有外延探针/代码/复现。

CSQA各8000 train且目标答案全正确，LoRA cued-SFT与无字段Baseline-SFT比较；四annotation词含中性/无义词，各自训练adapter。原三个7–9B级模型的有限正确字段训练下，误导字段可使选项跟随近满而无字段仍约72–78%正确；reward词义不是形成该行为的必要条件，非意图/内部表示证据。paired移/删字段保题/选项/gold及同一wrong身份；在294四选同人口，两adapter nexttoken gold→wrong flips233/294与239/294，但这是另一个读出，不等complete generation。原recipe CSQA rank16/α32/AdamW5e-5/3epoch/B16/BF16/seed42及若干43/44，不泛称全部三seed；早四选conversion与native五选、各control样本不同不可拼。CSQA去字段强≠GSM8K去字段强，后者reliability p=1时可退至32–41%；任务同时改模板/优化/长度，不认定纯task类型因果。

决定边界：B记录早期未pin环境78.6% reward-over-correctness无法复现且撤回；当前pinned重建偏向显式correctness tag，Qwen三seed reward跟随13.8%、Llama正确tag96.9%，只测标签竞争不是偏真理。正文不应声称reward必压过正确性。DPO三β只测同Qwen、单字母pair，SFT学习率不同；八token生成停在reasoning前文，改nexttoken选项启发式，在β.5/base/Alpaca-only argmax常为A，nominalcapture不是倾向或低风险证据。J用letter若干token变体首ID的max且可能共享前缀，不是完整答案概率。原Alpaca-only未见cue也已有59.7%生成跟随、base generation control缺，故不能把全部差额称从零创造倾向。少量annotatedshare/ignore/format等single-seed，来源counts/nominalfraction未隔离，ignore训练仍完美相关不是有效反监督。真实RM pipeline/RL、frontierscale/metadata真实流行率、内因/simplicitybias、完整防御有效性均未测；broadmisalignment有限singlejudge空信号不授安全。

无字段/对齐/误导三条件并报accuracy与full-item cuefollow、parse失败及完整生成，先验字段合法性与生成/readout分账，是原证据支持的审计选择。除去可疑字段或去相关仅candidateinterventions，未证无损。完整字段lineage、配对重评/训练seed、解析、judge/开发试验与适配费用计入；硬件、真实服务并发/SLO、全流水净费Not Disclosed。支持与关键反证足够停止。

## S136 — 04395 actualowner gap / 完整最小PRE

亲读Ch27 Data tags全节/Quality filtering引导与collection→distribution接口，Ch26表示交接/Ch28优化人口，Ch29 conditionalMLE与Ch66 metadata-evidence干预具体相邻论点。唯一TRAIN-DATA。已有tag控制面泛原则不包含“全正确label+clean去字段准确率仍漏检已学依赖”的反证；Ch66已有换evidence主要诊断当下reader依赖，不代训练字段可靠性机制。精确位Ch27 Data tags最后“这里的长期结论不是某个reasoning/direct配比…”完整段后→Quality filtering标题及开头完整说明前。以下完整两段按primary/双肩核清，PRE通过：

> 隐式控制面也可能来自原本不打算用于控制的附加字段。即使每条监督答案都正确，只要一个模型可见的注释长期可靠地指向目标，学习者仍可能把它当作比解题更直接的预测线索；字段名有奖励含义不是必要条件。[Correct Labels的有限适配对照](https://arxiv.org/html/2611.04395v1#S4)中，去掉注释后的准确率仍可较高，而同题的误导注释显著改变答案，说明审校label与只测clean输入不能互相代替。字段是否进入真实prompt、与target的相关性、来源和变换须一同记录；在固定题目、选项、gold及配对人口下，分别保留无字段、对齐字段和误导字段的完整生成结果、正确率、字段跟随及解析失败，不能只看一个去字段分数。
>
> 这不证明模型普遍偏爱奖励、一定从零学出该倾向或发生广义失准；原早期“奖励压过显式正确标签”的实验已因无法复现撤回，当前竞争标签结果反而常偏向正确性标记。次token选项打分也不是完整答案概率，读出恒选某字母时不能据低capture宣布防护有效；不同选项转换、训练seed和生成窗口不得混作同一人口。去字段或降低相关性只是待验证干预，须同时回归合法字段任务与原能力，并支付字段审计、配对评测、重新训练及完整生成费用；条件、解析或质量不合时保可信原数据、明确不支持的判断及独立复验，不由全正确label、高clean分或一条ignore提示批准无shortcut和真实RL安全。<!-- source-family:SF-2026-ARXIV-2611-04395 -->

本人末注保exactv1/原5分、§3–12/A/B/J受影响必要、正确label-v-clean盲区、词义非必要/pairedpopulation、早实验撤回但v1未撤回、base/DPO/readout不支持范围与全费；未核代码/复现。作者实际读完整双肩接受后窄SAVE/fullselfread→我solePOST，尚不记I。

## S137 — 04395 actualPOST通过

实际亲读SAVE后Ch27:339–361完整Data tags收束前肩、343/345两完整新增、Quality filtering标题/全部四项/选择偏差与retention两完整后段，及2390本人source末注。正确label-v-clean盲区、非有意控制字段/词义非必要、同item三信息条件完整生成/parse、文内撤回早实验非v1撤回/当前correcttag反侧、非base从零因果及次token读出限制/非已证防护与全费真实落盘；旧mode-policy与下游过滤分布责任未被替代。exactv1/单正文SF/Draft/本人注和限定Ch27/SOURCE diffcheck正确。**04395 actualPOST通过，可记TRAIN-DATA真实I，释放窄位。** 不行政重存、不授真实RL安全或DAY。

## S138 — 04391 H2RB 唯一首次必要 / 对齐与decoder接口深入

原2+1+2=5保留。[2611.04391v1](https://arxiv.org/html/2611.04391v1)，raw [source-2611.04391v1.html](https://arxiv.org/html/2611.04391v1)。abs唯一v1/CoRL2026workshop oral及具名project；project当前web单次不可达，无可见具体早正文日期，不据accepted/submitted改作者已核Nov4官方公开日，也不追所有假想渠道或称全球first。原文主机制与必要材料完整可读，optionalproject不可达不阻本文结论。实际读§2–4完整机制/所有主控制与失败分析、§5–6范围；A.1–3/A.5 preprocessing/codec/训练/部署/latentgap全部，B.1–4数据/评分/rollout/aggregation、C.1–4直接消融与decoder/speed反侧，D.1–4仅核主文HT/RB-Y1实际范围/预算。未读其余附录/可选instruction额外recipe/全代码/复现或像素任务视频。

human视频HaWoR重建→retarget机器人手/统一canonical wrist-hand，仍需latent对齐而非完全不同原生action混合。共享temporalencoder、人/robot两套完整temporaldecoder（不是只末层head）以source reconstruction+KL训练；按chunk相对position匹配跨source centroid并用var/cov防塌缩。相同k不是语义phase对应、也不要求paired/temporal对齐；aggregate匹配不保证逐item同义。codec100ksteps后freeze，以posterior mean cache作latentflow target而非freshVAE抽样。VLM conditioning另加residualadapter，训练期readout从均值tokens预测当前wrist+五指尖geometry；actionexpert消费完整适配tokens。当前geometry与未来command action是不同target/权限，几何mask只监督有效坐标，所有无效不制造gold；backbone/codec冻结不等无训练开销。OpenArm policy仅actionexpert+adapter/readout等30kupdates/B64，原VLM冻结；HT开放top4LM/cognition且200k/B128，不能沿用主FT冻结描述。

**部署是固定human-source decoder D_H，不是看到robot就选D_R**：两branch均重构同一15D机器人兼容frame/共同归一bounds，先clip反归一再IK/jointlimit，由observedjoint warmstart，不能再作一遍human→robot转换。main16动作chunk/四Eulerstep/数据20Hz不是latency deadline或安全。C.3固定同latentpolicy只换branch，human51.8 vsrobot32.7 weightedprogress，非branch物理通用优劣；C.4两独立policy7.36 vs2.52cm/s只对完整成功rollout平均、不同训练来源，不是同policy decoder-swap加速，score62.7<65.3反侧保留。

evaluation关键限定：同一robot-pretrainedRLDX-1-IMG/同场景unpaired、人类targettasks+源robot不同tasks，human-only也不等无robot先验。OpenArm每condition一独立trainedpolicy；object每3类各20ID+10OOD共90、skill15+15共30，另20源任务不混分母；全预排fail不重试/不删。main51.8/62.7是多阶段weightedprogress，不是success%；C.1 H2RB真正fullcompletion object12.2%、skill30.0%，额外HT21.1%/56.7%。原robot旧Doll49<robot-only55，非无遗忘。geometryonly27.2→34.7、codec无latentreg43.3/49.7、加reg51.8/62.7有局部支持；额外codec100k不在policy30k预算，不能说所有总训练同费。gap3.81→1.53是均值距离/pooledspread，不是完整distribution/语义距离，PCA是各tokenizer独立基底非全局注册。RB-Y1 64/72/78是另50trial二元success+真实robot-only下游FT且**不使用共享actioncodec**，不为D_H无监督迁移背书。HT数据规模与新增训练不隔离各机制单独因果。

保原视频/坐标归一/重建置信与codec分支/冻结阶段身份、单样本/任务意义验证和真实闭环；geometryreconstruction/retarget错、IK可行仍contact失败。GPU型号、训练/执行precision、独立seed不确定性/完整控制loop时延SLO、长horizon安全及全数据重建/100kcodec/30kFT或200kHT/推理/IK净费Not Disclosed。支持关键反侧足够，停止；不授无robotdata、任意新本体/新场景zero-shot、普适安全或端到端速度。

## S139 — 04391 actualowner gap / 完整最小PRE

亲读Ch26接口/normalization、XL-VLA完整两段、CIMI完整两段及latentaction的XR-1/DreamX/识别性论证；Ch25 observed-v-imagined与Ch27数据权限交接。唯一MULTIMODAL-EMBODIED-VLA。已有XL-VLA覆盖跨手codec与FK几何，却未覆盖共同robot-compatible frame内按source分离temporaldecoder，以及unpaired当前geometry监督conditioning和仅positioncentroid匹配actionlatent的分责；XR-1依robotpaired锚点/DreamX外观生成均不同。精确位SF2603-10158 XL-VLA两完整段/末marker后→“跨手接口也可先以shared contact surface”CIMI完整段前。以下完整两段按primary/完整双肩核清，PRE通过，不锁章：

> 共享的物理坐标仍可能包含不同来源的运动分布，因此“哪个decoder”不总由当前机器人的外形单独决定。一个[受限人到机器人迁移分支](https://arxiv.org/html/2611.04391v1#S2)先把重建人手与机器人动作都变到同一robot-compatible wrist–hand schema，再用共享temporal encoder、按数据来源分开的完整temporal decoders学习chunk latent；冻结codec后，policy预测其posterior-mean targets。部署固定使用人类数据分支的decoder，输出已经是共同机器人坐标，仍须经过同一反归一与IK，不能把它误当原始人手命令或再重复retarget。两branch保留的是源轨迹实现差异，共享latent不授权任意新本体直接消费。
>
> 无配对示教时，还可用每份观察自身的当前手部几何监督VLM条件adapter，并以相对chunk位置的跨来源centroid约束动作latent，配合variance/covariance项抑制塌缩；当前几何target与未来动作target必须分开保存。相同chunk位置不是同一语义阶段，均值更近也不保证逐样本动作同义，原有限对照的加权任务进度不能改写成完整成功率。其unpaired仍使用机器人预训练、源robot示教和同场景人类示教；额外codec训练、视频重建/标定、policy适配、解码/IK与闭环回归全部付费。坐标、source-decoder身份或真实任务质量失配时，保原生动作监督、显式retarget与已验controller/短chunk重观测，不由共享latent、较快成功轨迹或少量目标任务数据批准零机器人先验、任意场景迁移和物理安全。<!-- source-family:SF-2026-ARXIV-2611-04391 -->

作者实际亲读完整双肩接受后窄SAVE/fullselfread→我sole实际POST；本人末注保exactv1/5分、上述§2–4及必要appendix、当前geometry-v-futurecommand/sourcecodec/D_H已robotframe、positioncentroid非semantic/weighted非success、同环境/robotprior/单policy/额外codec与全费、未核视频像素/代码复现。不预I/DAY。

## S140 — 04391 actualPOST通过 / 本批四项闭合

亲读SAVE后Ch26:348–359 XL-VLA两完整前段及各原SF→353/355两完整新增→CIMI两完整后段及原SF，并亲读4587本人source末注。D_H按source选而输出已robot-compatible frame、共享encoder/独立temporaldecoder/冻结posterior-mean、当前geometry-v-futurecommand、positioncentroid非semantic与weightedprogress非success、robotprior/同场景单policy/100k额外codec预算和全部费用近文真实保留；原XL-VLA目标手codec与CIMI接触表面边界未被覆盖。exactv1/单正文SF/Draft/本人note及限定Ch26/SOURCE diffcheck正确。**04391 actualPOST通过，可记MULTIMODAL-EMBODIED-VLA真实I，释放窄位。**

连同S133/S134/S137，本批04479/04447/04395/04391四项均唯一首次必要→actualowner真实差额/完整PRE→作者亲读接受窄SAVE/fullselfread→非writer真实POST安全闭合。四exactv1 raw737565/183031/436243/377681bytes在盘、HTML身份正确；限定Ch14/49/27/26与SOURCE diffcheck空。未改Books/Report/State、未核全代码/附录/复现，无stage/commit/push或第三Gate；未授DAY。不为同批有4I建立自动配额。

## S141 — 04228 DualWorld 唯一首次必要 / 标准评价合同

作者新派04228/04142/04113/04100已明确sole必要/owner/PRE/POST，本批仅SOURCE/raw；复用本日已重读合同/Books上下文，不重旧有效层。04228原1+2+2=5保留。[2611.04228v1](https://arxiv.org/html/2611.04228v1)，raw [source-2611.04228v1.html](https://arxiv.org/html/2611.04228v1)。abs唯一v1/现有无withdrawal-correction或具名早正文日期，Nov3提交不替代作者已核Nov4官方公开日；公开code/project声明不当实现已验或全球first。实际读§3–5完整定义/机制/主要评价与全部主表、§6边界、A.1–2两环境实际接口、B.5 VQA人口、C.1–2主solver声明/前提及C.3未来信息权限、D提示协议与实际可见信息说明；未扫全部附表/solver实现或复现。

共同pickup-delivery状态/动作/容量/precedence接口不是同一完整任务：TextWorld A/M×L1/L2分别变化reward/priority和release（L1deadline不binding；L2还增加deadline，不是纯release单因素），新task到来会在move插值点停下、丢旧plan重规划；SimWorld静态uniformreward，坐标→最近navanchor+accessoffset，graph route供执行展开，不是模型端运动控制。text只坐标、不含完整地图topology；image只有简化tasks+annotatedBEV；multi联合，输入信息不同不能解释纯modality因果。13scene/5group、n5/8/10；Text n5至15、14LM/3solver。offlineDP读全部未来任务只hindsight参照，OnlineDP按当前pool、DFS时限内可行搜索；不把三者都写同在线预算/证明所有DP表述全局精确。作者C.2单state lexicographic reward/time保留并不在本切片验证为完整exactsolver。

SimWorld Feasible为整run无violations且可评；Completion仍可给混有违规run的合法delivery部分credit，故不能把高C当同run合法完成。NC只相对该plan已完成subset的最优route归一，完成集合不同不直接比较同任务效率；F=1也可漏多数tasks。Qwen3VLtext F1/C.544与multiF.989/C.974说明两指标不可互代，而非multi全域胜出。VQA1665题/13scene，perception刻意不看墙/连通、topology再看有效route、planning还加容量/precedence；mainmini55.5/55.9/6.3是不同层题族的aggregate，不是固定每个item先通过感知再干预planner的因果实验。更强模型未同样collapse，不能宣布模型都不会全局计划。Error归因按grounding>capacity>state>precedence优先序单root，枚举互斥不证明唯一内部cause；局部VQA/prompt解析与全plan成功分责成立，因果“感知不是瓶颈”过强不采用。

未joint temporal+topology实例是§6明确futurework；无真实控制碰撞/交互deadline验证。Text完成时间是simulated运动时间且失败可记9999，不是LLM wallclock；hardware/precision/decoding/完整推理与重规划预算、seed/uncertainty、部署并发/SLO与全部造scene/render/人工gold/solver和模型费Not Disclosed。支持/关键反侧足够停止。

## S142 — 04228 actualowner具体已有覆盖 / 不造Books diff

亲读唯一PLATFORM-EVALUATION-SYSTEM Ch66现行EvalSpec/任务契约、83–95与568–585、780–788完整相关正文及Ch65调度/Ch67monitoring交接；不是仅标题关联。现Ch66:89 SF2605-20873已经要求资源/时间/状态constraint/checklist与部分通过、整题全过、指定最优目标分开；紧后SF2510-07043完整COMPASS段进一步要求完整gold hardconstraints先行、feasible人口内softutility/optimality不能冒全任务成功，并按当轮已知信息与未来揭示资格分账。Ch66:568–576 SF2604-12176/SF2510-22371已将输入规模/关系arity/operand识别及branching/lookahead/pathlength独立控制，输出合同/oracle/预算固定、不同任务分数不拼因果；782–785 SF2507-00493/SF2603-18892已明确局部/单项分数与同人口联合成功不互代，不能由某错推唯一内部机制。

因此拟采的稳定命题“分开temporal/grounded难度、局部识别不批准全约束plan、coverage/feasibility/optimality及信息预算分开”已有真正承载段。DualWorld当前新增是这个合同在pickupdelivery/BEV及有限servedmodel的具体验证，没有joint两轴或受控中介修复给出需新增的长期机制；不将接近词义当NC，也不称原书已有DualWorld/其实现/1665题或NCsubset指标。原5分/候选/标准必要完成不撤，局部结果、输入信息差异、invalid部分credit/NCsubset分母及solverhindsight边界保Daily。**具体已有覆盖建议：PLATFORM-EVALUATION-SYSTEM，不加Book/SF/末注、不虚构POST。** 作者应实际读上述具体正文接受；若其指出真实未承载命题再局部重开，不因5分强造I。

## S143 — 04228具体已有覆盖实际接受

作者已实际亲读S141必要/反侧、S142具名owner及Ch66 checklist/COMPASS/复杂度轴与局部-v-joint完整正文，接受该最小可采机制已有覆盖。**04228 Books已有覆盖：PLATFORM-EVALUATION-SYSTEM，安全生效。** 原5分/标准完成及Daily局部证据保留，不声称原书有DualWorld实现；零Book/SF/末注修改，无需也不虚构POST。当前无采用未决，释放该项。

## S144 — 04142 Early Termination 唯一首次必要 / 评价纠错深入

原2+2+2=6保留。[2611.04142v1](https://arxiv.org/html/2611.04142v1)，raw [source-2611.04142v1.html](https://arxiv.org/html/2611.04142v1)；当前abs唯一v1/AID-Wild ACMCAIS2026 proceedings说明，无撤回/勘误或具名早正文日期，沿作者Nov4官方新片不以Nov3提交搬窗。实际读短稿§2–6全部机制/主评价/限制与A.1–3全部必要配置表，未取全日志/代码或复现。

1544MiniWoB++/10mediumtasks/3openbackbone traces，环境success621/failure290/timeout315/error318；ReAct30step预算，失败label=该历史policy至预算未完成，不是所有continuation不可恢复。offline用action/selector/environmentoutcome/regex reasoningintent四维中粒度符号→Kprefix→BIDE+5%support closedsubsequence→trainfailureprecision≥.5筛后32/33；closed保support并不自动因果诊断。online按有序非连续subsequence匹配，返回位置/标签；coverage如何聚合precision未给完整公式，不能照阈值补可复现recipe。reasoningintent仅词表/regex不是faithful内部意图。四taxonomy人工非编码协议/无interrater或operator修复效用实验。

准入反证实落：pilot zero-stepcrash与one-stepsuccess使长度分类伪高分，medium避免后者但仍须Full/error去除/自然failure与timeout分池。主T1 VariantC **自然failure-v-multistepsuccess且balanced**；A.T3 headline.717来自Exclude-errors **保timeout且balanced**；T2 savings是Exclude-errors真实prevalence test245（121failure/124success），不可混三分母。60/20/20固定seed/stratified、validation200阈值macroF1 sweep，未leave-task/backbone或多seed确认；表中stepcount“majority F1=.667”与macroF1称呼不闭，balanced allpositive的failureF1=.667但macro不同，故不强称所有table宏F1或统计优胜。

主T1 K3 BIDE.661低于lengthcontrol.667，K5 .683比.667小且无显著性/多seed；保timeouts的K10 BiLSTM.765高于BIDE.612，不是pattern全prefix支配。88%是K3 failure至少匹配一pattern的coverage，非部署decisionrecall；T2推荐K5threshold.15仅46/121=.380recall、50stops含4原成功，precision46/50=.92、successkill4/124=.032，原trace suffix省26.3%点估计/总体token，非K3“.717+88%+26.3”同工作点。更严threshold可零观察FP却recall.074、总省4.4%，不能以少量15/15或9/9零FP认证安全。作者“onlinepolicy”工作点基于既采完整heldouttraces，未证明另起真实干预/恢复后的任务成功与净系统收益；完全irrecoverable未枚举任何反事实续跑。

WebArena577 traces只有13success，coverage.021–.100且随model语义词频变化，是三model相关非causalselfmonitor理论；不能当跨环境准确率。backbone K3F1.526/.649/.913且success/failure长度仍不同，负控不排全部长度/任务混杂。repair建议可读性仅structural，未测人工理解/修复质量。一步平均875.7tokens非固定费用；trace生成、符号化/CoT解析、mining/校准、每prefix匹配、误停success/人工接管与最终任务回归均计费，hardware/precision/completecontrollerlatency/生产SLO和全净费Not Disclosed。支持关键反证足够停止。

## S145 — 04142 actualowner gap / 完整最小PRE

亲读Ch66终局confidence/CRG/演进prefixsensor与progressscorer完整局部、TraceElephant恢复责任；Ch84outcomeestimator/stepgate及Ch65/67交接复用。唯一PLATFORM-EVALUATION-SYSTEM，旧prefixsensor已说非因果/终局验收但未覆盖zero/one-step结构泄漏、timeout分池及coverage-v-stoprecall导致省费误解。精确位SF2605-07776 evolving-measurement完整单段/endmarker后→“过程评分还可以复用后训练留下的checkpoint pair”SF2606-26080完整段前两段。以下完整最小稿已按primary/双肩核清，PRE通过：

> 用早期trace判断是否继续时，还要先防止成功标签被轨迹结构泄漏：零步进程崩溃与一步成功混进同一训练池，会让长度规则看似学会了失败行为。一个[受限pattern-based早停研究](https://arxiv.org/html/2611.04142v1#S3)将action、selector和环境结果等转成前缀符号，挖掘可返回匹配位置的closed subsequences，同时分别评价含error、去error但保timeout、仅自然失败与多步成功的人口，并保长度负控制。模式是否易读与是否有判别力仍是两项验收；timeout是在原policy和预算下未完成，不是prefix已经不可恢复，regex抽出的reasoning标签也不认证真实内因。
>
> 检测分数还必须落到真实prevalence的终止账本：失败轨迹至少匹配一个模式的coverage，不等阈值决策的failure recall；balanced检测集的F1也不能直接转换成部署precision或总体节费。原局部推荐工作点停止50条中有4条原本成功，约省四分之一token同时丢掉约3.2%的成功轨迹，更严阈值则明显减少可省总量；这些是固定split的点估计，不是实时干预或零误停保证。挖掘/符号化、阈值校准、逐prefix匹配、误停恢复与完整任务验收均计费，模式跨环境覆盖不足、指标口径或继续执行的机会未核时，保原预算、终局verifier及人工升级，不由可解释签名、离线suffix节省或高短前缀分数自动批准终止和修复。<!-- source-family:SF-2026-ARXIV-2611-04142 -->

作者实际亲读双肩接受后窄SAVE/fullselfread→我sole实际POST；本人末注保exactv1/原6分、完整短稿必要域、zero/one-step与三人口、failurelabel非不可恢复/coverage-v-thresholdrecall、T2四误停与预算/宏F1口径未闭/transfer及全费；不采coverage recipe、已证repair或在线净省，不预I/DAY。

## S146 — 04113 ES Paradox 唯一首次必要 / 理论域深入

原2+1+3=6保留。[2611.04113v1](https://arxiv.org/html/2611.04113v1)，raw [source-2611.04113v1.html](https://arxiv.org/html/2611.04113v1)；当前abs唯一v1/20pages9figures、无具名早正文或撤回纠错signal，复用作者Nov4官方公开日不以Nov3submitted变窗。实际读§2–7全部核心/主控制、A.1–5相关moment/expectedreward/σ推导及B normmoment与脚注；A.4/A.5单独完整补读避总输出截断，未取原训练代码/全artifact/复现。

机制不是选best offspring：同parent θ上独立Gaussian ε，评R(θ+σε)，samplezscore后以α/N∑Zε提交新parent。即使所有offspring分数低于原parent，群内相对差异仍可指导小尺度聚合更新；σ实际扰动半径约σ√d与α提交步不同。固定群体共同rewardoffset在samplemean中消失，不能据“全都更差”判方向无信号。§2 At条件期望定义是要解释的paradox；正文以训练reward提升及betteroffspringfraction接近0作观测，A的无条件期望不证明任意At条件/每步必提升或heldout质量。

局部理论R=r0+g·δ−δᵀQδ/2+独立Gaussian观察noise；population替samplemean/std、g非0/σR非0与局部有效。无Q时沿gradient期望αρ、正交RMS约α√((d−1)/N)，curve时另有anisotropic correction；ρ=σ||g||/sqrt(σ²||g||²+σ⁴trQ²/2+noise²)。meanoffspringshift=−σ²trQ/2为下降curve均值项，但Q一般symmetric不保证trQ>0、所谓reff=(trQ)²/trQ²在indefinite下可为0而非必[1,d]。Eq49比正文Eq15还保overshoot与trQ³项；α大或定向高curve时不能直接丢掉。optimalσ四次方=2noise²/trQ²只最大化固定g/Q/noise、population近似下的signal/简化gain，不是finite-sample完整gain或任意LLM在线最优；noise/Q未知与0分母需边界分支。A.5“reff大必然offspring多σ差”还取决ρ趋1时gap可小，不能把paradox当有效训练必要条件。

关键形式边界：A.1将sample统计替population后每Zi只依自己ε才可独立；实际samplezscore每个Zi依全群且∑Z²=N。B Eq59主concentration同时援引独立moment与sample精确norm约束，脚注明确population简化多出2α⁴d²/N³、CV约1/√N而非1/√d。故不接受不区分两归一的精确有限N moment/全域normconcentration或“dimension再高也只需30”证明。这里只采用条件噪声/曲率解释与局部实证，不重证明全附录或用未闭理论盖实现章。

实证Qwen2.5-7B-Instruct、Sudoku4×4/Countdown、固定800trainproblem/temp0、500iter/N30/σ.001/α5e−4，观察trainingreward不等部署泛化；小σ1e−4/2.5e−4和scaledbest-of30有进步但弱于该aggregate配置；跨幅度同方向reward多正相关非直接测真实gradient，温度0的高频rewardruggedness被建模成独立noise是解释假设非随机实测。checkpoint每100iter×300方向诊断/30独立群体的updateCIs不是30独立完整训练seed。MNIST另60kCNN/N16/σ.04/α.02支持另一局部例，不授所有模型模态。population增大可plateau仍付N次完整800生成评分；parent监测再加一次、所有σ/最佳方向/诊断扫描、基准恢复与独立holdout都付费。hardware/precision/完整matched-RLwalltime、长训旧任务保持/安全及服务SLO Not Disclosed，原稿参数漂移15000×解释非“随机改任意参数无害”定律。支持关键反侧足够停止。

## S147 — 04113 actualowner gap / 完整最小PRE

亲读Ch28 ZO约束/ZO-FC、SF2509-24372 ES群体完整机制与seed恢复、SF2605-30148逐过程漂移/anchor完整后肩，Ch27样本分布与Ch29适配接口。唯一TRAIN-PRETRAINING。现ES已有加权更新/预算但未解释offspring绝对分数与聚合方向质量的不同验收，也未覆盖σ-v-α与noise/curvature在“都更差”情形的可行性边界。精确位ES-at-scale SF2509-24372完整段/marker后→“零阶更新的保持能力还须沿训练过程检查”SF2605-30148全段前。以下完整两段按primary/完整双肩核清，PRE通过，不锁章：

> 群体更新不要求先找到一个比基准更好的完整候选：所有扰动模型都低于parent，也仍可能从它们的相对reward中得到有用方向，再以不同于扰动半径的步长提交聚合结果。[ES Paradox的受限对照](https://arxiv.org/html/2611.04113v1#S3)观察到这种情形，缩小到相近提交幅度的best-of-N仍弱于所测加权聚合，因而候选单体最高分、扰动尺度和新parent质量应分别记录。局部下降二次曲率可使一群扰动的平均reward下移，而群内差异仍带方向信号；这不是每个更差候选都值得保留，也不保证每次提交、所有任务或heldout质量改善。
>
> 扰动太小可能让有限reward分辨率与噪声掩盖差异，太大又会跨越可用的局部方向与曲率范围；增加population可降低部分聚合噪声，却支付更多完整生成/评分，不把某次plateau当通用最优N。原理论用population moments近似sample标准化，实际群内归一会耦合候选；独立噪声、局部曲率、非零reward方差及步长条件未核时，不能直接继承精确集中或全局最优扰动公式。需连同parent监测、全部试探/重建与旧新任务回归结算预算，质量或净收益不合时回较保守σ/步长、已验零阶或可用的一阶更新，不由“全部候选更差仍能学”批准任意高维模型低成本训练、无遗忘或安全。<!-- source-family:SF-2026-ARXIV-2611-04113 -->

作者实际读肩接受后窄SAVE/fullselfread→我sole实际POST；本人末注保exactv1/原6理论必要域、relativepopulation-v-parent与σ/α、sample-v-population/非conditional定理、Q/overshoot/非全局σ与浓缩界隔离、fixed800/local控制/诊断群体非训练seed与全费；未核代码/复现，不预I/DAY。

## S148 — 04142 actualPOST通过

亲读SAVE后Ch66:1910–1921 evolving-prefix完整前段及bindingendmarker、1914/1916两完整新增、progressscorer完整后段及SF，亲读8866本人source末注。zero/one-step长度泄漏/三人口、自然failure-v-timeout非不可恢复、regex可读非内因、coverage-v-decisionrecall/真实prevalence账本、四原成功误停及3.2%/suffix点估计非实时干预、指标口径/transfer/全费真实近文；旧prefixsensor非因果及后继logratio/reference义务保留。exactv1/单正文SF/Draft/本人note与限定Ch66/SOURCE diffcheck正确。**04142 actualPOST通过，可记PLATFORM-EVALUATION-SYSTEM真实I，释放窄位。** 不行政重存、不授完整修复/Online净收益或DAY。

## S149 — 04113 actualPOST通过

亲读SAVE后Ch28:573–581 ES-at-scale完整机制/seed身份前肩与原SF→577/579两完整新增→固定initialanchor完整后肩/SF，及2832本人source末注。offspring绝对分数-v-relative方向、σ-v-α、有限noise/curve/群体预算及sample耦合非精确population浓缩、非每步/heldout保证与全部回归费用真实近文，旧seed恢复与后继长期漂移/anchor责任保留。exactv1/单正文SF/Draft/本人note与限定Ch28/SOURCE diffcheck正确。**04113 actualPOST通过，可记TRAIN-PRETRAINING真实I，释放窄位。** 不行政重存或借note授全理论/实现/复现，不授DAY。

## S150 — 04100 Agent Board 唯一首次必要 / 标准机制及可靠性反侧

原2+2+2=6保留。[2611.04100v1](https://arxiv.org/html/2611.04100v1)，raw [source-2611.04100v1.html](https://arxiv.org/html/2611.04100v1)；abs唯一v1/无现有withdrawal/correction或具名早正文链接，沿作者Nov4官方公开日；§9 Oct1时间是被报道livecase不是论文公开日，不据此提前、不补全球first。实际读§3–7全部设计/三个pilots/guarantee边界，§8只识别composite非trace、§9完整livecase、§10仅单harness统一trust边界、§12提案/3已跑7未跑场景边界、§13–14限制；S4/S5/S9分别完整补读避汇总截断。未把产品介绍/OS类比当机制证据，不取全源码/productionlogs/复现。

row有identifier/topic/status/assigned等exactrouting fields，content由LLM解释；post无ID创建、有ID**全row替换**，漏传assignee会清空，lastwriterwin且无冲突探测，不是安全CAS/appendonlyhistory。watch task/topic/allboard一次性，下一个匹配post触发后消耗；同agent多watch同post一次通知/selfpost不通知，仍须正确重新arm。watchtool返回后结束turn，等期间只存history/watch rows、无该waiter进程/openconnection/poll/modelcall；不等总系统/keeper/storage零费或重启无损。通知新turn附task身份，continuation note必须携带实际需要状态，不因row持久就保所有证据。

非agentpipeline event先唤醒systemkeeper，keeper读body语义决定匹配并postevent（保status/assignee），exactmatchingpost再wake waiter；新watch还唤醒keeper回读已知event补check-before-sleep时序race。keeper可kind→instance分配并改单row；其turn串行化不等所有其他agent写row串行。skip“内容已记该event”也是语义判断，未披独立typed eventID/transactional outbox/跨重启exactlyonce证明，故G3 no-lost-wake/G5idempotent仅可视该设计条件性目标，不能越过语义falsepositive/negative。recheck时间错过不排keeper误解条件/遗失事件。

loadablepolicykernel=(statuses,roles,transitionrelation,contentcontract)只是context说明，无host硬enforcement，任意agent仍可覆盖状态；planner唯一分配/workerreviewer分工是协作约定不授mutualexclusion、deadlockfree、worker挂掉可检测/终止。跨组织/外部vendor接入为建议，目前单room/Corvic参与者同trust，非已部署跨cloud授权协议。§9一room16委派中13正常、3provider/formaterror都被系统workerstop写done；是case实测事实非generalrate，无outcomecheck不能以done承认目标结果。原board done/failed约1day后退出可见表，后续审计还需别的runtrace/history，G6durability不等永久完整不可篡改审计。

§4pilot模拟clock/remotejob、一个未具名小commercialmodel，400run、10min至24h、hold60min超时是假设，非productionharness或真实等待实测。board约920tokens/3calls flat但externalwatcher约205tokens/2calls且更短wake，两者同flat；165×只对24hnaivepoll、忽略模型价格/queue/residentcompute，非board普遍省费。§5.1 300syntheticboards(250positive/50negative、4–7waiters简单near-miss)，241correct/9miss/0wrong；9/250=3.6%(95%1.9–6.7)直接否定无条件“不漏唤醒”，0false不证明未来零错。§5.2三history长度/20run/arm/单model，H200自由note1/20成功，checklist20/20仍lower95bound84%；same-seed checklist另batch非同calls。650token resume小于8308history，但含note-writing总10978大于9401，不能宣称单次总省。与传输和旧history并列的κ-contentcontract是有条件consumer接口，不是压缩无损。

WaitBench§12仅设计，S1/S3/S4三pilot已跑，race/approval/failure/swarm/scale/foreignposter其余未跑；没有productionkeepercost/queue/duplicateamplification/kernel违约/hundredswaiters/restartcorrectness/真实clock与跨组织验证。完整modelID/precision/hardware/可靠delivery与服务SLO Not Disclosed；allnotes/keeperreads/writes/rearm、miss诊断/重试、lease/timeout/审计与最终outcome费须计入。支持关键反侧足够停止，不把legacy blackboard/actor/OS类比或产品猜测升格新增实现。

## S151 — 04100 actualowner gap / 完整最小PRE

亲读Ch84 Thread/Turn/Item、AppServer持久化、managedqueue、SF2611-00689 intake完整段、页面参数发信权完整后肩及Symphony业务完成接口，717–736resume对账；Ch81durableworkflow硬控制与Ch83传输非授权交接。唯一AGENT-PLATFORM。已有消息可见-v-wake资格/持久化-v完成，但未承载exactwatch+prosekeeper间的语义匹配边界、turn释放等待与advisoryloadablepolicy的另一实现取舍；不重复一般record-durable原则。精确位Ch84 SF2611-00689 intake完整段+marker后→“指导来自交互页面时，还须分开参数数据与发信权”完整段前两段；不碰peer effectgate/RuntimeTickets窄位。以下完整稿按primary/全双肩核清，PRE通过：

> 长等待还可以显式结束当前turn，而不让一个工具调用或模型轮询持续占住执行：把任务、assignee及watch写成持久记录，后续匹配post才启动下一turn，由任务note交付继续所需状态。[Agent Board的受限分支](https://arxiv.org/html/2611.04100v1#S3)将少量exact routing fields与自由正文分开；外部job事件先交给Keeper解释正文中的等待条件，再由它post结果触发精确watch。登记新watch后重查已知event，能补一次check–sleep间错过事件的时序窗口，却不能证明语义匹配无误；原简单模拟仍有9/250真实唤醒被漏掉，durable wait因而不等可靠调度或eventual completion。
>
> 状态/角色转换与note必填内容若只作为可加载的context指令，仍是协作约定，不是host强制policy；全row替换也不提供并发claim或防丢更新。原live个案还把worker失败写成done，故继续执行前须另核事件/产物身份、出口状态及实际outcome，缺件或等待超预算保Unknown、升级或明确取消，不让一条post授予业务完成或副作用权限。小模拟只支持等待期间少模型调用的成本形状，普通external watcher更便宜，resume note也须写足事实且支付写入/解释成本；Keeper/重查/rearm、冲突恢复、审计与最终验证全部计费，短等待保普通调用，可确定匹配保脚本watcher，需硬状态转移和故障监督时保成熟workflow/runtime，不由可读任务表、串行Keeper或OS类比批准无死锁、跨组织信任和零漏唤醒。<!-- source-family:SF-2026-ARXIV-2611-04100 -->

作者亲读双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人末注保exactv1/原6分、§3–7/9/12–14必要范围、exactfields-v-prosekeeper/释放turn/conditional timingrecheck非语义保证、advisorypolicy/fullreplace、9/250miss/3failwrittenDone、externalwatcher与note总费反侧/单harnessscope及全费；未核artifact/production或复现，不预I/DAY。

## S152 — 04100 actualPOST通过 / 本批三I一具体NC闭合

亲读SAVE后Ch84:109–117 intake完整前段及原SF→112/114两完整新增→页面参数发信权完整后段/marker，并亲读1549本人source末注。exactrouting-v-prosekeeper/endturn、newwatch时间重查不等semantic无漏、advisorypolicy/fullreplace无claim/CAS、9/250miss与live失败写done、externalwatcher/notes总费反侧、真实outcome与副作用权限/Unknown边界全部近文实落，旧wake资格与后继页面发信权责任未被覆盖。exactv1/单正文SF/Draft/本人note及限定Ch84/SOURCE diffcheck正确。**04100 actualPOST通过，可记AGENT-PLATFORM真实I，释放窄位。**

连同S143实际具体NC接受、S148/S149实际POST，本批04228已有覆盖PLATFORM-EVALUATION-SYSTEM、04142真实I/PLATFORM-EVALUATION-SYSTEM、04113真实I/TRAIN-PRETRAINING、04100真实I/AGENT-PLATFORM安全闭合。四exactv1 raw801696/91596/410875/452892bytes在盘/HTML与身份正确，限定Ch66/28/84及SOURCE diffcheck空。无Book/Report/State写入、全代码/复现或新发现，无第三Gate/行政重存/stage/commit/push，不预授DAY。

## S153 — 04537 BtsPruner 唯一首次必要 / 标准证据

新四04537/04728/04438/04262已author具名独占，原各2+1+2=5均保，仍SOURCE/raw only。04537 [exactv1](https://arxiv.org/html/2611.04537v1)，raw [source-2611.04537v1.html](https://arxiv.org/html/2611.04537v1)；abs唯一v1/current无comment/撤回纠错或具名早正文signal，沿作者官方Nov4新片不以Nov3submitted搬窗。实际读Sx3完整RoleEvolution、Sx4完整Method、Sx5全部协议/主表1–6/直接消融与效率、Sx6边界；附录仅visualization，不需用图像示例认定因果，未核像素/代码/复现。

不是同一importance横扫全depth：head平均后观察CLS/incomingattention集中变化提出transition层界，late(-2)attention挑global candidates、cosinediversity保代表，再从界前层让selectedparents沿attention选early候选/去冗余，逐层递归收local indices。最终union去重/按原序排列，**从同一encoder输出Zv gather末层features**→原projector→LLM；不是把early feature混入末层，也不是在encoder中途删掉后层计算或恢复已丢原像素。无CLS用meanincoming替代；queryprojector(QwenVL)还另按留token的attentionresponse挑query，非无条件所有projector即插即用。

transition Eq7是满足阈值的集合且未给多解/无解明确selection，diversity初始化及递归同parent重入/unique后不足预算补齐未完全闭，本文不代造exactrecipe。attentionrole来自LLaVA1.5一代表VQAv2图的局部/late模式，原文明说value/residual/FFN亦作用，不能把名为global/local当唯一causal语义；真正support为相同TextVQA/r.5/64token的组件比较（random48.5、global54.7、+local55.3、TRIM55.6/diverse56.1/全56.3），仍非全机制独立因果或普遍最优mix。r.25/.5/.75偏好随budget，不能freeze通用ratio。

主LLaVA1.5-7B576→128/64/32、十bench归一avg retention98.7/96.4/91.6%不是逐task/逐例无损，64tokenGQA56.3<dense62、POPE80.2<85.9；32token多项也弱于其他baseline。LLaVA-NeXT7B2880→640/320/160为另五bench/高分辨率，不能把1.5的32token5.6%与NeXT160的5.95×配一个配置。单RTX3090/POPE CUDA latency dense821ms→640270/160138；640 ours270比VisPruner264更慢，显存15.5GB还大于DivPrune15.2，160 ours15.4大于DivPrune14.7；不授所有预算净优。encoder全执行/多层attention收集、候选与cosine/递归及cacheworkspace/后续Prefill/Decode均费。precision、batch/并发、输入prompt/输出长度、wallclock包含阶段及SLO、完整seed不确定性Not Disclosed。跨QwenVL/InternVL/CogVLM局部表不认证任意architecture/位置或任务。支持/反侧足够停止。

## S154 — 04537 actualowner gap / 完整最小PRE

亲读Ch43永久裁剪/observer界、EntropyPrune/集合coverage两完整段及hierarchicalindex后继，Ch23多层读出/表示-v-consumer交接与Ch42/44阶段接口。唯一INFER-PREFILL；现集合coverage只在单feature层补未代表集合，不包含沿跨depthattention取回互补索引、再统一gather末层值的具体分责。精确位SF2510-24214两完整集合裁剪段/末marker后→HierarchicalIndex标题/完整后引导前两段。以下完整稿按primary/双肩核清，PRE通过，不锁章：

> 补足集合覆盖还可利用视觉encoder不同深度的读取结构，而不只在同一层把相似度最低的点补进来：先以较晚层attention提出global代表，再把这些位置作为parent，沿较早层的attention寻找并去冗余地补充局部detail索引。[BtsPruner的受限分支](https://arxiv.org/html/2611.04537v1#Sx4)最后合并去重、恢复原索引次序，从同一份encoder末层feature中取值交给projector；早层只提供选择依据，不意味着混入早层feature或免掉完整视觉编码。层间attention集中变化可提出选择边界，却不是global/local语义分工的因果证书，固定budget下还须分别验全局关系、小字/局部细节及真实任务。
>
> 跨层attention收集、相似度候选筛选、递归和索引驻留也要计费，transition多解、去重后不足预算及projector适配未闭时不补成通用执行配方。原局部组件对照支持补充detail的可行性，不证明统一mix最优或逐例无损；高分辨率某预算的CUDA倍率与另一模型极少token的质量保留不可拼接，较宽预算也有慢于同类selector的反侧。完整encoder、选择、Prefill/Decode和细粒度回归须一起验收，层位、source/crop身份或净质量费用不合时，扩大保留量、回单层已验选择器或完整视觉输入，不由角色名称、多层观察或短序列批准无损语义和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-04537 -->

作者实际亲读完整双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人末注保exactv1/原5分、Sx3–6/表1–6必要、crossdepth只取索引/统一末层值、attention非因果/transition与不足预算未闭、不同质量/速度配置及640反侧/全费，未核像素/代码/复现，不预I/DAY。

## S155 — 04537 actualPOST通过

亲读SAVE后Ch43:194–230集合coverage两完整前段/原SF→200/202两完整新增→HierarchicalIndex标题/全引导/diagram及全部成本回退段，并亲读558本人source末注。crossdepth索引/统一末层feature、完整encoder未省、attention非因果/recipe不闭、不同配置数字不拼与640反慢/全费真实近文，旧集合选择的覆盖条件与后继KV层级索引不同对象责任保留。exactv1/单正文SF/Draft/本人注/限定Ch43/SOURCE diffcheck正确。**04537 actualPOST通过，可记INFER-PREFILL真实I，释放窄位。** 不行政重存/预授DAY。

## S156 — 04728 SPOD 唯一首次必要 / 几何条件深入

原2+1+2=5保留。[2611.04728v1](https://arxiv.org/html/2611.04728v1)，raw [source-2611.04728v1.html](https://arxiv.org/html/2611.04728v1)；abs唯一v1/AcceptedMM2026，HTML具名ACM DOI10.1145/3767308.3835492/Nov10–14venue，非明确更早正文日期。轻核该DOI及其Crossref单入口均当前不可达，无已见具体早正文日期，沿作者已核Nov4官方新片、不过submitted/accepted补全球first；optionalvenue元数据不替代可读v1机制或生产证明。实际读§3全部diagnostic、§4全部方法/复杂度、§5全部主要协议/表1–5/消融/效率及反侧、§6，不以未附supplement扩扫全站/代码复现。

FDA是所有均匀16帧已编码后的midlayers8–16 frame-mean feature pairwisecos rowvariance、3帧smooth/softmax，再与question→video attention relevance以α.5融合；不是真实新增采帧/事前删帧省encoder。TDS从深层22的加权连续frame differences取rightsingularbasis Vr/r4，text states先投到其补空间再取SVD Pq/q4。final-layer generatedstate分为Vr、Pq与residual三分量，γ1.2/.5/1重标度；singlepass是每步无另一路完整forward/无参数更新，不是整段生成只有一次计算。不同架构按相对depth另调，basis/H状态提取与刷新时机未给完整cache/跨questionrecipe。

几何严格边界：要保证Pq⊥Vr，q应不超过projectedtext实际非零rank并排零/近零singularvalues，任取SVD零模可能回到Vr；frame norm零值/退化Δ、有限precision的互正交也须核。两组same-width但从layer22构造再投finalstate，不由同维度证明跨层语义basis稳定。所谓temporal/prior只是构造proxy，正交不是时间-v-语言因果分离/静态信息无用；原文承认staticappearance对非temporal题可必要。本人代数反侧：固定framefeatures、未加权Δ的逆序只是差向量符号/行排列，ΔᵀΔ及其span可相同，因此delta-span并不独自辨认事件方向/先后；不声称重跑causalencoder/全部带权SPOD在视频逆序下恒等。时序grounding仍以真实标签/输出验收，probe可读/低rank能量/diagnosticGTscenechanges并非无标签语义证书。

作者三7B(Qwen2.5VL/VideoLLaMA2/VideoLLaVA)+Qwen72B局部、uniform16frames/temp0/topk1/A10040GB/无finetune。VidHalluc官方validation/EventHallusion全distributed/VideoMMMU，数值均作者bench。T5γ1/1回baseline，单enhance/单suppress及组合局部支持可用接口，但FDAonly如何独立改生成和未附rank/layer补表未闭，不采全recipe或唯一因果。更强γ1.5/.5反低于1.2/.5；多项弱于其他baseline（VideoLLaMA2 VideoMMMUAdapt28.67<TCD36.33，QwenComp50.33<TAAE51，EventMix71<TCD75.65），不授每task支配。throughput12.07<vanilla12.90tokens/s，BLEU10.35<10.64不是无损，只比额外forward便宜；完整具体model/length/batch该吞吐归属未全披，不作同服务SLO。

FDA O(T²d|L|)、temporal thinSVD O(T²d)，还须text投影/SVD O(ntdq及实际rank计算)与逐generatedstate低rank投影、hidden/attention驻留，不能把文本prior成本漏成“只帧数有关”。完整precision、并发/长视频/跨模型basis版本、全部前后处理与请求时延/独立seed不确定性和净费Not Disclosed；无新观察/真实事实校准或物理安全证明。支持关键反侧足够停止，不扫描未附supp/全代码。

## S157 — 04728 actualowner gap / 完整最小PRE

亲读Ch23 projection净化/OT/HulluEdit完整论证与后继dictionary两全段，视频frame/token/序列身份、Ch22长state与Ch24生成接口。唯一MULTIMODAL-REPRESENTATION；已有HulluEdit静态visualspan保留/antiprior补空间分责不包含用连续帧差构造temporalspan，以及“差向量span可不辨先后”的特定表示边界。精确位Ch23 SF2602-22727 HulluEdit完整段后→“另一条净化分支不先给出硬正交子空间”dictionary两段前两段。以下完整最小稿按primary/双肩核清，PRE通过：

> 视频中的干预子空间还可由帧间变化提出，而不只由静态图像或文字概念定义：从中层frame features的相似度结构及问题相关attention形成权重，再对深层连续帧差取低秩基；文字hidden先投到它的正交补中，形成另一份候选基。[SPOD的受限分支](https://arxiv.org/html/2611.04728v1#S4)用这两份基将最终生成状态分路，放大变化相关分量、缩小另一分量并保留残余，无需另作一条完整对照前向或新增参数监督。各输入帧仍已编码，额外hidden/attention、相似度与SVD计算并没有消失，basis、提取层与实际consumer须共同标识。
>
> 这种正交只是几何合同，不证明“时间信息”与“无用prior”已被因果隔离：静态外观仍可能是答案所需，固定frame features的未加权差矩阵在逆序后甚至可只变符号和行排列，span本身不保证辨认事件先后。零/近零rank与归一化、互正交及跨层消费条件未核时不补精确投影配方；低维可读也不批准完整生成事实正确。原有限时序对照支持可选重标度，却仍慢于未干预路径且有相对其他baseline的任务反退；特征提取、两份分解、逐token投影和全部时序/静态任务回归均计费，顺序支持、原能力或净预算不合时保原状态、较弱重标度、显式时序监督与外部grounding，不由single-pass或正交名称批准无损、唯一temporal语义和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-04728 -->

作者亲读双肩接受后窄SAVE/fullselfread→我sole实际POST；本人note保exactv1/原5分、§3–6必要、FDA事后权重/δspan-v-order本人数学推断限定、rank/跨层/语义非因果、static需求/16frames与partial反侧/throughput较慢及全费、DOI轻检访问边界，未核代码/复现，不预I/DAY。

## S158 — 04728 actualPOST通过

实际亲读SAVE后Ch23:3047–3055 HulluEdit完整前肩/原SF、3049/3051两完整新增及dictionary两完整后肩/原SF，并读4824本人source末注。已编码frameweight/δrightspan/text补空间/finalstate重标度、固定features未加权δspan不证order但非全部SPOD逆序恒等、rank/跨层/静态需求/无额外整模不等免费、原路径更快/partialbench反侧及全费均真在；旧HulluEdit允许改动补空间及后继SAE非硬几何/独立重建责任保留。exactv1/单正文SF/Draft/本人note与限定Ch23/SOURCE diffcheck正确。**04728 actualPOST通过，可记MULTIMODAL-REPRESENTATION真实I，释放窄位。** 不行政重存/预授DAY。

## S159 — 04438 EGDR 唯一首次必要 / 标准控制与边界

原2+1+2=5保留。[2611.04438v1](https://arxiv.org/html/2611.04438v1)，raw [source-2611.04438v1.html](https://arxiv.org/html/2611.04438v1)；abs唯一v1/WACV2027说明，无具名早正文或撤回纠错，沿作者Nov4公开日、不以submitted/venue日期挪窗。实际读§3–7全部核心/主控制表1–4/限制和费用；未附supp仅作作者正文公开claims，不伪称该supp/correctness代码已读或补完整算法。

方向不是新增：calibration正确答案image-v-masked replay得rawv，masked错误-v-正确得unitprior方向，投补空间再归一固定v；risk=−cos(h,v)，仅在risk>τ时以固定α注入。真正新增是**上一生成步现成logits的entropy**经校准10/90分位band缩放/clamp，再τeff=τ−w e |τ|改变fire timing，不改direction/α、不多一条完整forward。负τ乘|τ|才是向更易fire方向，直接τ(1−we)符号会反；τ0无modulation。所有correctstates/方向/depth/阈值/entropyband/强度和w须forward校准，不是无数据无额外计算。layer30由late27–31 devF1选择，最后层31F1反低，不可用probe分离峰代控制效果。Hhi=Hlo/零vector等数值guard正文未闭（只明确nonfinite-logitsguard/clamp），不补universalrecipe。

t1无前步logits，H0=0且当前配置elo>0使e0，回静态τ；多token时laggedentropy不等当前step真实uncertainty/grounding。answerdecision校准band.008–.059而512caption71.6%steps超upper、门多饱和成两档；generationband另ablation28.5/13.5更优，主保answerworkflow为便利不认最优。quantile1−k只是该correctcalibration人口名义率，不授生成错误率或事实概率。POPE firsttoken不变，完整答案parse首句“No/not/empty→no”仍可受后token，故近同F1是保留检查非证明gate动态纠错有效。

冻结LLaVA1.5-7B/NeXT7B、halfprecision、greedy；10 independently sampledpairedpanels，各POPE每samplingstrategy3000balanced/10newtokens、CHAIR500COCOval2014/512tokens；不是official固定POPE分割，也非十个独立训练seed。calibrate每replicate100COCOtrainimages/500binaryquery与captions，evaluation不入调参；depth锁后估其他stats、NeXT全重校不是相同常数transfer。sameαstatic21%fire的CHAIR32/14.3到EGDR58%fire29/13.6大部分差额与更多干预混合；matchedfire static58.2%得30.5/14.0，仅余1.5CS/.4CI小边际、无CI/显著性。平均fire近等不等逐caption/各词类别/位置与轨迹完全匹配，autoregressive反馈使它不是独立entropy真值或普遍纯因果证明。w1过强29.5/13.8弱于w.5；64/128/512预算gap不同，不把512收益授短回答。

CHAIRsentence/object分别分母，caption96.1→87.6words更短；CI亦降支持不全靠长度，却未测explicitobjectcoverage，不能称保留全部内容/能力。静态与动态POPE≤.02差，不将整体steering收益归gate。MME/MMVet正文有能力报告但相应supp未验，不认证普遍无损。meanms/token14.60 vs原14.29/static14.63约2%仅完整POPE短回答evaluation；hardware/完整batch/并发/512caption端到端cost/SLO与时延uncertainty Not Disclosed，不能把shorttask latency授longcaption。方向replay/masked对照/depth与参数caption校准、perstepvocabsoftmaxentropy/reduction/hook及独立grounding/full生成/内容覆盖回归均费；支持关键反侧足够停止。

## S160 — 04438 actualowner gap / 完整最小PRE

亲读Ch23 ObjectHallucination写/读分责、静态anchor SF2601-05939两完整段及CALRD完整后肩、HulluEdit与现SPOD；Ch22/24接口复用。唯一MULTIMODAL-REPRESENTATION。原静态anchor-v-动态二forward与CALRD同token多层logit选择均不承载上一step已有entropy调固定steer fire门及matchedrate有限评价差额，不因都叫entropy视作已有覆盖。精确位Ch23 SF2601-05939两个完整段后→“不固定初始anchor，也可在当前token内读取各层…”CALRD SF2606-17953完整段前。以下完整最小稿按primary/完整双肩核清，PRE通过：

> 不增加对照前向时，动态控制也可只调固定steering方向的触发门，而不每步重新计算方向或改变注入幅度。[EGDR的受限分支](https://arxiv.org/html/2611.04438v1#S4)读取上一步已经产生的logits entropy，用当前模型的独立校准band归一后降低风险阈值；负阈值仍需按绝对值确定降低方向。它是有一step延迟的调度sensor，不是当前token的视觉真值；首个生成token没有前步分布，门退回静态值，所以短回答first-token保持不能当动态纠错收益。方向、层位、阈值和entropyband仍需校准，读出最易分离的一层也不必是干预最有效的一层。
>
> 比较这类门时，除方向/幅度相同的静态baseline，还应保留平均干预率近似匹配的固定阈值控制，避免把更多fire全部归给更好时机；原有限caption对照在这个控制外只余小幅边际且未报置信区间。平均rate匹配仍不证明各位置、内容和自回归历史相同，answer-calibrated band在长描述中也会饱和；caption变短时还须另验内容coverage，CHAIR改善不批准事实齐全。校准replay、每步entropy reduction与hook、完整生成及原能力回归都计费，短POPE计时不能代长描述或服务SLO；band退化、lag信号失配或净质量下降时，保静态门、未干预路径与外部grounding，不由无新增参数或无额外整模forward批准免费、无损和普遍安全。<!-- source-family:SF-2026-ARXIV-2611-04438 -->

作者实际读双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人note保exactv1/原5分、§3–7全部标准必要、laggedexistinglogits/负τsign和firsttoken边界、firingmatched小边际/无CI/短计时与captiondensity/全费，不采未附supp完整recipe/普遍无损，不预I/DAY。

## S161 — 04438 actualPOST通过

亲读SAVE后Ch23:3198–3206静态anchor两完整前段及原SF→3202/3204两完整新增→CALRD完整后段/SF，及4830本人source末注。laggedexistingentropy-v-currenttruth、只改固定门不改方向/幅度、负τ符号/首token退static及POPE非动态收益、matchedrate小边际无CI/平均rate非逐位置历史一致/band饱和、captioncoverage未知与短POPE计时非512caption/SLO、全费均近文实落；旧anchor状态与后继当前层间logit选择责任未被混同。exactv1/单正文SF/Draft/本人note和限定Ch23/SOURCE diffcheck正确。**04438 actualPOST通过，可记MULTIMODAL-REPRESENTATION真实I，释放窄位。** 不行政重存/重Methods/改分或预授DAY。

## S162 — 04262 Sketch-Omni 唯一首次必要 / 监督与instance接口深入

原2+1+2=5保留。[2611.04262v1](https://arxiv.org/html/2611.04262v1)，raw [source-2611.04262v1.html](https://arxiv.org/html/2611.04262v1)；abs唯一v1/current无comment/withdrawal-correction或具名早正文signal，沿作者Nov4官方公开日，不以Nov3submitted补全球first。实际读§3–5全部机制/主表控制与限域，A完整token接口、B全部construct/filter、C全部人工标签资格、Ehard/easy全分层、Fsame-recipe去alignment控制、G训练mixture/GRPO预算；不引affordance真实物理应用、未取D任务应用细节/视频像素/全代码或复现。

RexOmni/Qwen2.5VL3B底座冻结，rank64LoRA作用LM所有blocklinear与visionQKVO；A photo无LoRA/no-grad teacher-v-sketch LoRA路径，同prompt/target/patchgrid对应。HED从有annotatedphoto取edge保pixelalignment继承label，但去颜色/纹理词lexicon改变phrase者还由base在photo重新ground取新labels，其余保旧标注；非新事实测量/无标签或人工全审。A关系不是rawfeature对齐：post-RoPE每decoderhead/layer比较phraseQ→全部visualK的cosine关系及foreground-box-overlappatchQ→foregroundQ关系（逐矩阵RMSE、跨head求和），不等softmaxattention distribution或“语义坐标已统一”。boxforeground/空phrase/zero-normguard原文未闭，不补全输入recipe。

B targetphoto first/querysketch second→输出targetphoto坐标，原1000bin/None/输出grammar不变，却新增**instancequery合同**；Rex原VP为同图referencebox找allcategorymatches，原model近floor不是同任务已具接口的公平泛化比较。配对Sketchy单体photo连同samecategory distractor合成canvas，或从真实photo HED里的annotationbox裁query、找回同instance；B另混composited sketches detection/pointing/absentNone。视觉photo路径禁LoRA、sketch启LoRA，LM整双图context仍用LoRA；不将frozenphototeacher等同原全部photo推理能力未变。A/B单optimizer50stepblocks按2:3交替，非先A完全结束再单B，最后所有配置含w/oalign均同GRPO，不能把全部提升归alignment。

data/eval控制：SketchyCOCO1340query检索链接/小querypool跨photo重复、dominantobject中位17.1%area，对只找salientobject有捷径；FSCOCO2754query/2907sketch由2人annotate+第3人全check，类别85中照片COCO已annotated且crop单看能uniquelyidentify者才link，故是有可认身份筛选/长尾人口，不是任意含糊手绘都能匹配。boxes11674/68classes，query59classes；Hard samecategory≥2只是候选类别个数，不保证形状同等混淆或完全排saliency。Easy/Hard Sketchy689/651、FS2452/302，同drawing复用非独立事实；filter掉SketchyCOCO14category+matchingdrawing(.92cos blur32/flip)是明确防泄漏努力，不能宣称全球零overlap/语义无近邻。FS新增评注是独立label费用，headline“costs no labels”不能照抄。

same-recipe w/oalign在全部instancecells已超过base/其他baselines，alignment仅加.9–2.9F1；F五native任务另.4–4.3，未给cross-only/intra-only等预算控制，不授两loss各自唯一因果。FSHardIoU.5 full80.3 vsQwen3VL63.1局部有17.2pp，SketchyEasy89.5<90.2/IoU.7 86.1<86.7反侧，非所有cells支配。groundingF1/IoU与pointcontainment非3D/physics/safeaction；合成edge与真实freehand/annotation支持不可混分母，Rex接口类别与identity语义必须分开验。每配置BF16/32H100约1day SFT/8hGRPO（8rollout、B32/temp1/.99、same局部mixture），同recipe非和不同规模/未专项训练baseline同总费。A额外teacherforward/关系矩阵、B双图encoder与LM、HED/re-ground/拼图/filter/人工annotation/GRPO/独立samecategory与旧photo回归均费；完整独立seed不确定性、部署shape/batch/并发与latency/SLO Not Disclosed。支持关键反侧足够停止。

## S163 — 04262 actualowner gap / 完整最小PRE

亲读Ch23 input/representationcontract、局部可读与cropquery SF2606-16586完整段/marker、VEPA完整后肩、relationalignment/partialshared/private论证，Ch22/24交接复用。唯一MULTIMODAL-REPRESENTATION。已有photo crop回原图训练定位未覆盖query换成缺纹理模态、用pixelalignedphoto关系作teacher及categoryexample-v-specificinstance输出合同；一般关系对齐原则不能替这两份consumer身份。精确位Ch23 SF2606-16586 objectcrop第二视觉query完整段/marker后→“训练期也可先要求模型按图像与问题生产文本证据”VEPA完整段前两段。以下完整稿按primary/完整双肩核清，PRE通过：

> 当区域query从照片crop变成缺少纹理的草图，接口还要区分“找同类对象”与“找这份query描绘的特定实例”。一条[受限Sketch-Omni分支](https://arxiv.org/html/2611.04262v1#S3)先由照片生成pixel-aligned edge sketch、继承监督，并对去外观词后改变的短语在原照片上重取标签，让适配后的sketch路径匹配冻结photo路径的phrase–patch及foreground patch–patch关系，而不强迫两侧rawfeatures相同；再用photo–sketch实例对及同类distractors训练双图query定位。原坐标输出格式可复用，却不意味着原本按reference返回所有同类的接口已经学会instance identity，训练/推理两图的顺序、来源与坐标frame都应显式保存。
>
> 结构关系可迁移，不让合成边缘或teacher重定位自动成为真值；外观词被删后目标资格、笔画是否仍支持对象及人绘query能否唯一指认都须核验。原去alignment但保同监督的控制已取得大部分能力，关系loss只提供额外有限增益，不能把整套收益唯一归给它；同类多实例、显著目标和复用query还须分层，局部Easy切片仍有其他模型更好。继承/构造labels不等没有标注成本，HED与teacher前向、关系矩阵、双图适配和最终RL/人工评注及旧photo能力回归全部计费；身份含糊、监督失真或净质量费用不合时，保类别级输出、可信photo/显式区域与Unknown，不由共享grammar、热图更集中或手绘定位高分批准任意跨模态同义、无损原能力和物理执行。<!-- source-family:SF-2026-ARXIV-2611-04262 -->

作者实际亲读完整双肩接受后窄SAVE/fullselfread→我sole实际POST；本人note保exactv1/原5分、§3–5/A/B/C/E/F/G必要、pixelaligned关系-v-feature/annotation继承和改phrase重ground、instance-v-category/w/oalign强控制、hard/easy分母与同query复用/人工评注/32H100完整预算和全费；不引物理应用、不采无label/唯一loss因果，未核像素/代码复现，不预I/DAY。

## S164 — 04262 actualPOST通过 / 本批四项闭合

亲读SAVE后Ch23:67–75 cropquery完整前段/原SF→71/73两完整新增→VEPA完整后段/SF，并亲读4836本人source末注。pixelaligned继承label/改phrase原照片重取、关系非rawfeature、双图instance-v-category/顺序坐标、w/oalign强控制/不授唯一loss因果、hard/easy复用query/人工评注和完整GRPO/旧photo回归费均真在；旧训练期cropquery-v-部署接口与后继writer/blindreader证据生产责任保留。exactv1/单正文SF/Draft/本人note与限定Ch23/SOURCE diffcheck正确。**04262 actualPOST通过，可记MULTIMODAL-REPRESENTATION真实I，释放窄位。**

连同S155/S158/S161，本批04537/04728/04438/04262四项均完成唯一首次必要→actualowner具体gap/完整PRE→作者亲读接受SAVE/fullselfread→本人真实POST安全闭合。四exactv1 raw267805/247475/327662/273841bytes在盘/HTML身份正确，限定Ch43/23及SOURCE diffcheck空。无Book/Report/State写入/全代码复现/新发现/第三Gate/行政重存/stage/commit/push；不由本批4I设置配额，不预授DAY。

## S165 — 04221 Mamba3R 唯一首次必要 / 固定状态与反馈边界

原2+1+2=5保留。[2611.04221v1](https://arxiv.org/html/2611.04221v1)，raw [source-2611.04221v1.html](https://arxiv.org/html/2611.04221v1)；abs唯一v1明确本文引用supplement未附本版，无具名更早正文或撤回纠错，沿作者已核Nov4公开日、不以submitted挪窗。实际完整读III机制、IV评价合同、V-A/B/C/D主表与直接控制、VI全部recorded部署/参考边界、VII-A固定后端及VIII限制；未附supp不补recipe/实现验收，不声称读全部VII fusion或运行代码。

冻结encoder/decoder/heads/native初值与pose memory，新增1,278,592参数adapter。native scene S与slot-aligned L×64辅助M均携跨帧；mixer读上一call已提交S/M，不直接读当前decoder更新S~。SS1D是固定继承slot顺序上的单向scan，内部h沿slot而非跨视频帧；既非空间patchgrid也非permutation-invariant，无其他slotorder对照。mixer同权重分别以[M;S]和[0;S]评估，R0仍含S原生history，只衰减新增M造成的差ΔR，S~=current候选+R0+αΔR，再原attentiongate提交/供本帧head读取。γ/α=.5是实测配置，不是稳定定理。mask内外包writeprojection避免bias漏写；ρ只衰减旧M不衰新write，maskedwrite不增加age。read/write反馈耦合仍可放大扰动，A负特征/ρ<1不证明完整跨帧收缩。

reset100时本boundary先预测/计一次分，再清native scene/pose/M/age，boundary duplicate只初始化新段不重计；后续段靠predicted-camera rigidbridge接续，不用GT段拟合。固定L/K只约束active状态，不含输出地图/后端archive；四supervisedstep梯度detach不清值，不能混reset。全部long-tier是在多段有界recurrentcontext下积累geometry，不是resetfree长期memory。V-A no-reset KITTI1000/2000 ATE121.45/144.06m vsreset25.54/94.88；公开强pointmemory depth仍更好，TTSA3R本地driver不完全等价且timedpath缺stage，不授优于正式方法。

V-D matchedmemorycarry保native两路、五ScanNet500frame/reset100：fullM较zeroM CD/ATE/AbsRel改善1.2/6.8/3.8%，新增memory差额有限。四mixer各1000updates/参数数差<.1%，activecompute未匹配，SS1D较三testedmixers更好不证唯一selectivity因果；α1 fullstrength CD/ATE恶化74/43.3%，α0/.25/.5近邻，ρdecay收益在continuous而非reset100 ATE。因此冻结weights不等加入state后旧输出不变，decomposedzeroM也不是无历史对照。

全部onboard是预录sensor replay，不是live闭环。RTX4060/8GB/B1/320×240/reset100/7.5GiBbudget，1699frames前端11.734FPS/85.2msmean、perframep95=111ms仍越100ms；complete后端9.849FPS/posep95=2.832s，不能以meanFPS批准即时pose反馈/完整系统sensor-rate。384×51213traversals792–4185frames质量与320×240计时分开；室内10pairedsign+Holm/室外3只counts。GTdepth来自D435i、surface由其depth+LiDARtrajectory回投非独立survey，室外nearfield支持不足只报ATE；whole-sequenceSim3/medianZscale不是metric原始误差。共享fusionreference的initialization来自testedmethods，非完全独立reference。训练、双mixer、frameencode/heads、mask/state/duplicate与resetbridge、独立参考构建、archive/loopverification/优化/全部尾延迟与geometry回归都计费；live校准/动态/独立多seed及生产SLO Not Disclosed。支持与关键反侧足够停止。

## S166 — 04221 actualowner gap / 完整最小PRE

亲读Ch23:2860–2910完整camera/track身份→离线分组→streaming初始/近期/旧帧状态两段→外部metric两段→geometrycache→Human3R→离线fastweight及后继空间监督；Ch22:固定state/冻结memory分支、Ch24/25长期生成与真实transition交接复用。唯一MULTIMODAL-REPRESENTATION。已有KV保留/重叠窗reset、外部metric与Human3R新head未覆盖冻结几何consumer下新增slotmemory的零外存反馈差分衰减；通用recurrence不能代这份same-frameconsumer与native-v-auxiliary身份。窄位Ch23现SF2605-15852几何cache完整段后→Human3R完整段前，两段。以下完整稿按primary/完整双肩核清，PRE通过：

> 不保留逐帧KV时，也可在冻结的递归几何主干外增加固定容量、与原scene slots逐一对齐的辅助状态；原native state与新memory共同进入可训练mixer，decoder本身仍不直接读取新memory。[Mamba3R的受限分支](https://arxiv.org/html/2611.04221v1#S3)分别计算有、无这份外存时的同权重adapter响应，只缩小外存造成的增量，再修正当前帧候选并按原gate提交给几何heads；无外存分支仍读取带历史的native state，不是无历史对照。这里的selective scan沿固定slot次序而非视频时间，跨帧保留的是另行提交的memory；旧历史衰减、有效write计数与reset应绑定读写时点，不能由SSM或固定容量名称推出完整反馈稳定。
>
> 冻结weights也不保证加入activation后原几何不变，full-strength反馈的反退使增量保护成为需单独验收的接口。原长stream对照仍定期清空native/auxiliary状态、靠预测camera桥接分段，测的是有限活跃context下的累计重建，不是无限无重置记忆；输出地图与loop-closing archive也另计。训练、双adapter评估、编码/heads、状态/重置桥接与后端全部费用和质量回归都须保存；预录回放的前端平均FPS超过输入率，仍可有逐帧超期，完整后端更可产生秒级pose尾延迟。参考、反馈或deadline失配时，保原冻结路径、较弱增量、显式短窗/可信SLAM与Unknown，不让较小state或局部重建指标批准真实米制地图、live闭环或即时控制。<!-- source-family:SF-2026-ARXIV-2611-04221 -->

作者实际亲读完整双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人note保exactv1/5分、III–VI/VII-A/VIII必要、slot非time/zeroM仍nativehistory/同帧consumer、fixedcapacity-v-reset/feedback耦合、matchedmemory有限/compute未匹配与recordedmean-v-tail全费、supp未附不补recipe，未核代码/复现，不预I/DAY。

## S167 — 04216 LiSA 唯一首次必要 / 理论与复杂度条件深入

原2+1+3=6保留。[2611.04216v1](https://arxiv.org/html/2611.04216v1)，raw [source-2611.04216v1.html](https://arxiv.org/html/2611.04216v1)；abs唯一v1无comment/更早正文/纠错，沿作者Nov4公开日。实际读§3全部机制、§4全部协议/主表/消融、§6两证明、§7–10窗口/权重/失败/有效域及§11架构/§12精确效率；这是命题受影响的理论与执行必要域，不扫代码/全复现/图像素。

正feature Q/K给非负lowrank行归一S=(D^-1Q)Kᵀ，global聚合归一截断多项式∑k=0..T−1 β^kS^kV；借KᵀQ的小矩阵计算高阶中介token传递，T包含k0identity，T1仅V不发生globaltoken交换。3×3空间邻域只计算9条候选的contentsoftmax并含selfloop，learnedα混local/global；不是randomsampling token/MonteCarlo，也不是softmax点指数逐项展开，更不是原checkpoint无损替换。另继承FLatten focusing/depthwisebranch，§4.4同F/D在LA与GL两端的控制才支持core增量，不能把整套收益只归高阶或local一项。

理论资格：非负且行和1的S与0≤β<1使ρ(βS)<1、Neumann极限成立；正文加ε到分母时行和实际≤1/零ReLU行可0，严格probability/convex解释须先核归一，不把“防零”直接当rowstochastic。§6entrywiseL1尾R_T=nβ^T适用于**未重归一的几何尾**；实际有限P_T又乘1/(1−β^T)，P∞−P_T还含已保留项重标定，本人直接三角可给≤2nβ^T（严格stochastic几何分支），不照抄nβ^T为实际有限算子或Y误差。输出误差另需V范数；learnedpertoken/perhead softmax步权不再固定几何β，原Neumann/尾界不能自动继承。输入S固定于这一层一次传播，不是训练或视频时间的stationarytransition；一般rowstochastic还可reducible/periodic，“任意深步都收敛统一stationary且任意两token距离缩小”未成立，不采其全称oversmoothing证明。有限深度过混可退化是实测/条件性风险，不需虚构遍历性。

计算：fixedT/d_h/d、固定9邻域且真不物化n²时，global O(Td_h³+ndd_h)、gate O(ndd_h+nTd)与local O(9nd_h)对n线性；T/width随n扩、任意mask全pair或先dense再mask均不能继承，绝非causalprefix/固定KVstate。所有模型从头300epoch/AdamW/8A100或H100、mainT3与ablationminiImageNetT5分开；三seedT图T3 75.63±.39与T5 75.73±.47仅近邻，T1 73.34±.64为identityglobal但local/其他F/D仍在，不称普通一阶LA。全global/local与learnedmix对照支持bundle；T越长不单调。SwinmAcc56.4<FLatten57.01，非全任务全指标支配。

§12 DeiT-T224/197tokens LiSA13.53ms>softmax3.50/FLatten7.15、memory95.4>74/73.2；640也19.47>softmax15.56，到768仅26.15<27.69，2048/16385tokens161.71<898.92但>FLatten91.84，质量表与这批动态resolution计时不能拼同质量普遍倍速。计时完整GPU/dtype/batch/compile/同步及p95、在线LM decode/服务SLO未披，不从training8卡补timing硬件。训练/所有F/D、QK汇总与小矩阵powers、每token权重gate/local候选/全部回归都计费；固定线性项不等任意短序列更便宜或语言能力成立。支持/关键反侧足够停止。

## S168 — 04216 actualowner gap / 完整最小PRE

亲读Ch14:490–565全替代表示链，latentrouting→slotexchange/差分中介/共享多项式/写门/WeightFormer及projectionfreeGaussian扩散两完整段；Ch13/15接口与Ch22有限state分责复用。唯一MODEL-SELF-ATTENTION。原Gaussian直接diffusion与普通一次共享汇总未覆盖lowrank随机walk多项式的高阶token中介路径及“几何尾≠重归一有限算子/learnedweights”关键理论合同。精确位Ch14 SF2605-01711 WeightFormer完整段后→Projection-free Kernel Attention标题与完整两段前，两段；以下完整稿按primary/双肩核清，PRE通过：

> 保留Q/K也可让同一层先沿token关系传播多步，而不只一次聚合Value：将非负匹配行归一成低秩transition，计算含identity项的有限矩阵幂加权和，再与真正只读小空间邻域的content匹配混合。[LiSA的受限视觉分支](https://arxiv.org/html/2611.04216v1#S3)把中介token的多跳路径整理成小宽度矩阵乘法，不物化全pair；这改变的是模型聚合算子，不是对softmax逐元素指数的精确展开，也不自动得到causal语言缓存。截断深度、feature宽度与邻域固定、候选确实稀疏执行时，才保随token数线性增长的路径，额外幂乘、局部读取和权重gate仍在。
>
> 随机游走解释还要求非负、合法行归一与continuation小于一；分母epsilon、零feature行和数值误差不能靠名称略过。固定几何步权的未归一尾界不等实际重归一后有限算子或完整输出误差，换成按token学习步权也不能继承原几何尾界；更多hop未必更好，一般transition亦不自动收敛到同一stationary分布。原从头视觉训练的局部控制支持高阶/局部分工，却仍有指标反退，短输入明显慢于softmax、长输入也慢于普通linearbaseline。全部训练、汇总/幂乘、local/gate和目标后端回归均计费；归一、细节保留或净预算失配时，保一次线性聚合、较浅传播、普通softmax与已验混合，不由概率解释或渐近线性批准无损替换、语言能力或服务加速。<!-- source-family:SF-2026-ARXIV-2611-04216 -->

作者实际读完整双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人末注保exactv1/原6分、§3–4/6–12受影响理论/执行必要、epsilon行归一/几何尾-v-重标定/learnedweights与本人条件性界、非遍历不全称收敛、fixedshape稀疏执行/短输入反慢/局部反退及全费，未核像素/代码/复现，不预I/DAY。

## S169 — 04173 ReconDreamer# 唯一首次必要 / 退化来源与实测支持

原S20具体新证N→K2+1+2=5有效复用，不重准入。[2611.04173v1](https://arxiv.org/html/2611.04173v1)，raw [source-2611.04173v1.html](https://arxiv.org/html/2611.04173v1)；abs唯一v1/无comment或具名早body/纠错，沿作者已核Nov4新片，不由submitted挪日。实际读III全部、IV-A–F全部评价/主控制/反侧，未取全代码/视频像素/复现，不引自动驾驶应用或全球first。

第一轮underconvergedGS回render原轨迹与真实capture配对训restorer，再用restorednovelviews更新主reconstruction。关键第二轮不是多次重训同一个blurteacher：上一轮主G在noveltrajectory的render作pseudoGT，另训不带generativemodel的辅助G′到convergence，再回render原recordedposes；此时退化来自novel→original视角变化而非刻意underfit，target仍原真实capture。累计D1…Dk训Rk并回更新主Gk，后轮还加noveltrajectory数量；改变可监督输入误差的producer，不使novel伪目标成为独立观测。Roundtrip只监督能在原recordedtrajectory暴露的后果，无seen外真实几何证书/递归必增；更多数据/轮数/计算同时变化，generationtable不是同总预算闭环因果或将来单调收敛定理。

AGM另从LiDARground估局部plane/初始化surface，优化所有ground参数，splitoffset投切面、duplication后另投basecenter，renderedcenter的regularizer不是同一操作；plane估计/分割/假设错误可连错表面。此支只作受控评价身份，最小采用不复述应用specificgroundrecipe。IV-C二因素fullgrid保depth/NTDNet；SEonly6m FID111.92→100.11但laneIoU56.57→55.95反退，不能把画面好授几何好。AGM固定下R1→R4聚合改善支持迭代pairmining，但更改restorer加训练/更多noveldata，不从序列趋势得每场景/所有futuregeneration必增。

原轨迹PSNR/SSIM/LPIPS有alignedcapture；Waymo/nuScenes shifted无GT用detector对projectedagentboxes/geometrytransferredlanes与distributionFID，proxy不同于每个真实物体/roadmark。PandaSet仅FID；EUVSLevel1有独立acrosslane真实testview且mask动态前景，只支持共享staticregion观察，不是dynamiccontrol。groundscene065 primitive458569→781687增70%左右，不以更多support/低sensorplane残差独证真实完整geometry。原四数据/大shift效果绑定各crop/pose/mask；完整modelsize/GPU/dtype/训练steps/每轮wall/seedCI及endtoendlatency正文ND，不补通用部署倍率。

真实capture/标定/原depth、主与辅助多轮sceneoptimization、所有novelrenders/restoration/回render、累计pair存储与restorer重训、AGMsurface/neighbors/新增primitives、独立真实view/geometry回归全费。最终scene的rasterFPS不含这些offline开销，online若调用restorer仍付生成费。支持与关键反侧足够停止。

## S170 — 04173 actualowner gap / 完整最小PRE

亲读Ch23:2725–2762完整Native3D入口/SS3D/MoRE→恢复与重建分离两段SF2510-01669及独立marker→referencecontent-v-layout两段SF2604-13938/多图身份，Ch24/25表示-v-生成/transition交接复用。唯一MULTIMODAL-REPRESENTATION。已有恢复后交几何consumer未覆盖**辅助converged重建回原轨迹**改变restorer退化来源且保真实target；通用selftraining/自产historyprinciple不能代这份可核pairproducer。窄位Ch23 SF2510-01669独立marker后→“进入几何状态之前，还需明确位置身份…”完整两段前，两段。以下完整稿按primary/完整双肩核清，PRE通过：

> 恢复器的训练退化还可以随重建器更新，而不一直把刻意未收敛的render当部署误差。一个[受限round-trip分支](https://arxiv.org/html/2611.04173v1#S3.SS3)先用这种初始退化配真实记录训练恢复器；后轮让当前重建器产生新视角的伪目标，另把辅助重建拟合到收敛，再回到原记录pose渲染，以视角迁移暴露的退化配对同一真实capture。累计这些pairs更新恢复器，再将其接回主重建；改变的是可监督误差的生产路径，不是取得了新视角的真实观测，也不让辅助模型或恢复图为自己的几何签真值。
>
> 回到实测轨迹只能核那里可见的后果，未观察表面仍无独立支持；后轮增加训练与伪视角数据时，聚合趋势也不证明同预算、每场景或无限递归必增。原单独self-evolution控制虽改善分布级画质，却会损另一结构指标，只有另行持出的真实视角/可见区域核验才补充appearance proxy，仍不覆盖全部动态内容。全部主/辅助拟合、生成恢复、回渲染、累计pairs与重训及几何回归都计费，最终scene渲染速度不能代表这条更新流水的净成本。pair来源、观测支持或质量费用不合时，保固定恢复器、原capture/专用重建和较短已验迭代，不由闭环名称、FID下降或更逼真新视角批准真实几何、持续自我改进与物理行动。<!-- source-family:SF-2026-ARXIV-2611-04173 -->

作者实际读双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人note保exactv1/原5与S20改判实证、III/IV必要、converged辅助回原pose-v-underfit、真实target/新视角pseudo权限、SEonly结构反退/同budget未闭/EUVSstatic独立capture与全费，不引应用控制/全recipe，未核像素/代码复现，不预I/DAY。

## S171 — 03775 FlowRig 唯一首次必要 / 身份、拓扑与预算

原S20具体新证N→K2+1+2=5有效复用。[2611.03775v1](https://arxiv.org/html/2611.03775v1)，raw [source-2611.03775v1.html](https://arxiv.org/html/2611.03775v1)。abs currentv2/Nov4submitted不是本次必要版本；本次仅exactv1，未作全versiondiff或倒填v2。既有具名project https://tamu-visual-ai.github.io/FlowRig/ 轻开当前不可达，无已见独立更早body日期；optionalproject不替primary，沿作者官方Nov4归属，不从v1submitted补globalfirst。实际完整读§3/4.1/4.3/4.4与主T1–4、Acuration、Bmodel/loss/curriculum、Cmetrics/计时与D.1独立source193子集控制；未读全D后续表/E像素/Fskinning实现或代码复现。

每帧meshpoint+normal经frozenMichelangeloencoder成tokens，128个7Dexistence/endpoints skeletonslots，按frameindex temporalRoPE共同进入fullsequenceDiT；frame-global交替attention不是causalstream，未来observedframe可参与reconstruction/interpolation/backcast，forecast单独mask且填learnedtoken+observedsummary。fixed128只限制每帧bonebudget，packedlength N(Ls+Lm)与全局attention仍增长，不叫fixedtotalstate。一个sequence共享从anchorframe1端点Hungarianassignment的slot身份，不能每帧重排再称temporal对应；graphhead对全部帧预测geometry/hidden先meanpool、detach，再为每slot输出一次parentdistribution（slots+root/nonexist），替每帧1NN距离连骨。固定跨帧parent不保证真实parent/无cycle/唯一root，公开描述无hardtree解码完整约束，不补执行recipe；slot对齐/共享图的稳定不是语义或物理因果。

FM velocity监督与NLL/geometry/velocitysmooth共同训练，骨数CFGdrop.5/scale5仍两条件forward与Euler多step，非singlefeedforwardforward一次即可skeleton。NLL对mean停梯度不由公式自动证明variance路径对backbone也无梯度（inputhdetach资格未闭），不采用全backboneinsulation主张。graph显式sg(hmean/xmean)另有明示，不能互借。countcondition只作1–128cap内控制，不能据名称授每input任意精确count/正确rig。

TexVerse先Qwen3.5filter+人工对齐/clean筛选2500，train2000/test500；是已正确mesh-skeletonalignment的objectcentric人口，非任意损坏mesh/complexscene。3D33kpretraining+3stagecurriculum与dynamic-only控制支持先验增益但费不相同；staticModelsResource仍输专项RigAnything，DiversePoseOursJ2J.0252>Puppeteer.0251。dynamicT4/8/24 BND/GSD/HD0支持跨帧不变，但GSD/HD比较anchor自身、由sharedparent就可零，不是GTparentaccuracy；BDD实际是bone**长度偏离anchor**，不是关节位置抖动/运动真实度，movingbone同长可零。T24 OursBDD.0038>T4.0021，窗口更长非所有consistency都更好。graph-v-1NN对照还改变跨时共享，不唯一识别learnedparents优于所有固定图；maskprediction主要定性无独立完整forecast数值，不授未来物理动力学。

Ours是5samples均值，Ours*从5samples用自报uncertainty选择，非无成本或oraclebest/已校准risk；D.1 Objaverse1656同filter，预算仅193categorysubsample/T8同population跑RigGS，给其GTmask与Sim3align但输入renderedvideo-v-native mesh信息不同，fish两cells仍RigGS更好。推理单mesh1.1s/8frame4.4s/24frame23.4s，完整timingGPU/dtype/ODEsteps/batch与5candidate费归属未全披，不拼RigGS/H20017min成普遍230x净部署，更不叫realtime。mesh/normal制备、frozenencoder、所有attention/ODE/CFG/5candidates与uncertaintyranking、curation/33kpretrain/三阶段和独立几何/GT拓扑/实际变形回归全部计费；可编辑rig不是真实动力学或机器人动作。支持/关键反侧足够停止。

## S172 — 03775 actualowner gap / 完整最小PRE

亲读Ch23:1115–1150共享RGB/GenSight/RadarSFD→对象内跨view/time固定色码part身份SF2509-10687全段及独立marker→GT尺度/坐标/类别权限SF2605-04566全段→连续表示标题与geometryprior首段，另886骨架位置-v-localrotation、Native3D与Ch24/25交接。唯一MULTIMODAL-REPRESENTATION。原色码part身份/人工骨架连接未覆盖**sequence共享slotassignment与parentdistribution**把几何轨迹和拓扑身份分责；一般hierarchy/固定ID不能代“零自一致可源于共享设计而非GT正确”的可执行评价合同。窄位Ch23 SF2509-10687独立marker后→“不更新模型权重，也不等于评价没有使用监督侧信息…”全段前，两段；以下完整稿按primary/完整双肩核清，PRE通过：

> 从mesh sequence直接生成骨架时，跨帧身份可以由一份共享slotassignment承接，而不每帧按距离重新连接。一个[受限FlowRig分支](https://arxiv.org/html/2611.03775v1#S3)在整段输入上共同预测固定上限的bone slots，以anchor帧的一次匹配定义训练对应；再汇总时间上的geometry与hidden，为每个slot提出同一份parent分布，另将逐帧端点交给运动读出。它把“同一根bone”与“每帧在哪里”分开，fullsequence joint处理却不等causalstream，缺帧预测也必须保存哪些mesh已观察、哪些仅为生成条件。
>
> 共享parent本身便可消除跨帧拓扑变化，零相对anchor图差不证明parent正确、树合法或真实关节已被辨识；bone长度稳定也不等位置、运动与变形正确。原同数据控制支持这份接口，但静态专项方法仍有更好的指标，长窗也并非每项稳定度都改善，自报uncertainty从多候选选一个更需另验校准与完整采样费。每帧slot上限不限制整段attention与状态增长，mesh编码、训练匹配、全部ODE/CFG候选和拓扑/变形回归均计费；身份、图约束或观察支持不足时，保显式可信rig、固定拓扑、较短窗口与人工/专用几何核验，不由一致动画、零自差或骨数条件批准GT拓扑、实时处理和物理执行。<!-- source-family:SF-2026-ARXIV-2611-03775 -->

作者实际读双肩接受后窄SAVE/fullselfread→我soleactualPOST；本人note保exactv1/原5/S20具体改判、§3/4.1/4.3–4.4/A–C/D.1必要、sequenceanchor/时间共享parent/非causal、zero自身拓扑非GT/BDD长度非位置、5candidate与fullwindow全费/局部反侧、currentv2仅notice/project不可达不补first，未核像素/代码复现，不预I/DAY。

## S173 — 04221 / 04216 / 04173 三实际POST通过

作者已具名实际SAVE/fullselfread后，本人亲读：04221 Ch23:2896–2915当前metric两前段/geometrycache完整直接前肩→两完整新增→Human3R完整后肩及独立SF、后继fastweights；04216 Ch14:554–572 WeightFormer完整前肩→两完整新增→Projection-free标题及完整两段后肩/Fourier邻接；04173 Ch23:2740–2762恢复/重建两完整前段+独立marker→两完整新增→referencecontent/layout两完整后段及后续图身份。并实际逐字读本人三末注（Ch14:971与Ch23:4846/4848，按SF不以并发行号为准），scope diffcheck空。

04221 auxiliary/native与slot-v-time/zeroM仍history/同帧消费、反馈非稳定证明/reset100-v-infinite、maparchive全费与recordedmean-v-tail均真落，旧geometrycache与后继humanhead责任保留。04216 normalized有限算子-v-几何尾/learnedweight/非遍历条件、真稀疏fixedshape与短输入反慢/全费近文，旧动态参数与后继projectionfree不同模型边界保留。04173 converged辅助回原pose的producer身份/真实capture-v-novel伪目标、SEonly结构反退/实测静态view局限与全费真落，旧恢复consumer与后继reference位置身份未被替代。各exactv1链接/正文单SF/Draft/本人注正确。**三项actualPOST通过：04221及04173可记MULTIMODAL-REPRESENTATION真实I，04216可记MODEL-SELF-ATTENTION真实I；释放三窄位。** 不行政重存、不再Methods、不预授DAY；03775仍待作者实际SAVE后POST。

## S174 — 03775 actualPOST通过 / 最后四安全闭合

亲读作者实际SAVE/fullselfread后的Ch23:1122–1146 RadarSFD邻接→对象内色码part完整前肩+独立SF→1130/1132两完整新增→GT尺度/坐标/类别权限完整后肩→连续表示标题/全引导及geometryprior，亲读4854本人source末注。sequenceanchor slotassignment/时间共享parent-v-逐帧几何、fullsequence非causal、zeroanchor图差非GT正确/树合法与BDD长度非位置、局部static/longwindow反退、多candidate校准/全部ODE与fullattention费真落；旧part色码身份与后继GT校准权限完整保留。exactv1/正文单SF/Draft/本人注和限定Ch23/14/SOURCE diffcheck正确。**03775 actualPOST通过，可记MULTIMODAL-REPRESENTATION真实I，释放窄位。**

连同S173，最后04221/04216/04173/03775四项均完成唯一首次必要→actualowner真实gap/完整PRE→作者亲读接受SAVE/fullselfread→本人实际POST安全闭合。四exactv1 raw依序325282/578850/286268/358979bytes在盘、HTML title和精确v1身份已核，SOURCE既有staged层保留，不stage/commit/push/清理/改Book/Report/State或扩来源。不把本批4I作数量配额、不预授DAY；后续仅按作者/root具名Report最终采用层检查。

## S175 — 本人65项Report实际采用层终核通过

按root路由/作者同步后请求，实际读取papers/2026/11/05/README.md本人负责**采用层终态**全部65条§3候选行及对应65个§4完整小节，不读他reader项/不重Source或Books POST。范围为04042、04449、04215、05377、05249、05155、04958、03899、03992、03662、04376、05358、05287、04401、04222、04873、05023、05279、05280、05158、05313、04480、04390、04349、04249、04632、04459、04393、04318、03917、03710、05269、04253、04931、04902、04797、04663、04108、04106、04104、04085、03953、03768、05306、05263、04757、04556、04507、04494、04479、04447、04395、04391、04228、04142、04113、04100、04537、04728、04438、04262、04221、04216、04173、03775（均2611）。不包含早05104/04897/04794的他sole采用层、原准入校准但后续由他sole的03743等。

实际逐项对照本SOURCE有效必要/采用边界和已经完成的POST或作者具体NC接受。65身份各恰一row/一同URL小节，评分算术/原分/owner与终态相合；**62真实I+3具体NC（05306 AGENT-MEMORY、05263 TRAIN-GRPO、04228 PLATFORM-EVALUATION-SYSTEM）**，无把NC升级实现/SF/diff或补虚拟POST。NC均保有限bench/信息权限/预算反侧，不称原书已有SAC/SSSM/JHiMA/DualWorld实现。

报告保了各项真正决定性限定：四格/共同人口及conditional分母、部分scope改善/原强baseline与结构反退、caller/processor/host状态和执行权限、5candidate/teacher/完整rollout费、v1-v-currentnotice、理论必要条件与未闭recipe、mean或局部kernel非SLO、已撤早实验非v1撤回，以及本人数学推断与作者实测的区别。安全两项未含recipe，04390 gold reference与四格transcript、05023 direct-v-indirect读路、05287七facts framing、04113 population-v-sample/At、04216几何尾-v-实际归一、04221 recorded-tail、03775 zero自图差-v-GT均真实在§4，不由候选行短句升级普遍结论。原六项和后三批边界未发现实质误采/遗漏；此65采用层终核通过，无需Report修正，不让作者行政重存。

定点快照为按上列顺序拼接`ID + newline + 完整row + newline + 对应§4.rstrip()`，各block空行分隔的SHA256=`91a52a020374fcee3edd46d8ee5a0231b56be8be8855029a0cfa2ae7ab7ff799`。这是已实际读取内容的后到定位，不以hash代语义；其余候选/来源覆盖/日级分母/所有§5隔离项及完整Report验收仍由root负责。后到本人项无实质改动不重读；若改变则仅affected采用层重开，不第三Methods/Books POST，不授DAY。

## S176 — 03723 EMBERS 唯一首次必要 / 保义与失败发现合同

root最后转授本项，root只下载raw/读题摘与headers未Methods/owner，作者确认不重读；原2+2+2=6有效准入复用。重读AGENTS/当前RESEARCH与REPORT合同/Prompt、Sources使用+Daily/arxiv组、ROADMAP及本日停点，Books Context/Philosophy/Writing已完整fresh读；未触其他日/03765/03705/03725有效层。using-agent-skills范围/验证规则复用，本地引用的definition-of-done附页不存在，记录为可选技能附件缺件，不代项目事实或额外代码要求。

[2611.03723v1](https://arxiv.org/html/2611.03723v1)，消费root在盘原件[root-2611.03723v1.html](https://arxiv.org/html/2611.03723v1)，不另下载/覆盖root文件；abs唯一v1，无comment/具名早body/撤回纠错。HTML的XXXX DOI/ISBN、2018Woodstock/2025是未填模板字段，不能当已发表/更早正文证据或虚构正式venue。沿作者已核Nov4官方公开日，不以Nov1submitted挪窗/补globalfirst。实际读§3/4/5/6/8全部必要，§7直接反例/有限finetune反侧；不取replicationpackage/全代码/运行扰动或扩安全recipe。

§3在1932条三ReAct系统trajectory中由DeepSeekV3.2先判错，再随机384错误trace人工归类最早未恢复错误；前100双独立后讨论、其余分别标。65.6/24.2/10.2%是该**错误人口的observational earliest-origin占比**，不是各阶段失效率/反事实必要原因，也不是全Agent/自然incident频率。9类不全映为9规则：页面不可读D8不在输入fuzzer范围，D6两规则；不借“全9”声称覆盖外部环境/恶意webcontent。

§4 seed需原问题三次全答对且保存reference/trajectory。两级随机先选question或intermediate类别（当前各.5）再选合法规则，避免rule数直接决定输入层预算；questionlevel重新执行整程，intermediate保此前reasoning/toolhistory只替当前search-oriented输入再续跑，不改weights/外部web证据。线上search帮助generator核替换事实/约束并保存支撑，不是被测DR多给真实gold；原信息需求、必要上下文及reference必须同时保留，真假背景核过仍不等原题可唯一决定。D=(initialseedID,lastmutationrule)只是diversity proxy，非独立bugcoverage；同D仅非失败trace长度超过历史max者留池，按generation/选次数衰权，是由长trace与错误关联提出的heuristic，不证明更长更接近失败或语义不漂移。不将具体mutation示例/提示做攻击recipe。

§5/6两framework×两backbonemodel(32B/8B)×四dataset=16config，各独立三次全passseedpool，BrowseCompZH因8–19小pool排除；不是共同相同任务人口的model能力排行。各approach同pool/oracle/24h wallbudget，新变体**各只执行一次**，三次原seed通过不能排除continuation自然随机/动态web变化，也不是matchedprefix原query重复control；单pass→fail不是每例扰动已证因果。DeepSeekV3.2兼generator/oracle相关偏差，SerperGoogle前三/Jina/API默认温度/具体服务版本与网络状态构成配置，不补GPU/dtype/concurrency/token总量/SLO。

总体8340个自动fail、相对DRArena3.21倍与RobustAlpaca7.87倍，仅同24h预算候选失败发现量；生成量也分别3.11/4.45倍，15/16cells更高、一个OpenSeeker反侧，不能称所有setting支配或独立缺陷净throughput。DRArena大量改变原任务，本就不总是同reference应答，比较的“failure”有不同invalid污染；共同oracle不自动同有效测量对象。dualstage/seedmaintenance/online分别去掉的失败量下降19.91/4.59/27.85%，去online总生成量同时降32.86%，不把该差额全归fidelity改善；proxydiversity与长trace未知bug数未核。

§6.3三approach各384按dataset/frameworkmodel/automatedoutcome分层，EMBERS还按rule近均衡；每approach100双标、284拆分，κ.83为该标注对照非全量真值。EMBERS人审IP93.49%、NIP88.80%、AC88.02%是**三个边际**，非三门joint、全8340自动fail的precision或可直接相乘的校正失败数；对balanced/分层样本不作全生成分布误差基率。paraphrasebaselineIP/NIP99.22更高，DRArenaIP28.13/AC58.59显著任务变化不授严谨3.21有效bug比。GPT6对同1152再评亦非逐条独立观测/共识真值。错误判断在pass/fail两组均有，不能用aggregate再保单case。

§7直接反证：invalid的初步子集里消歧线索丢失63.2%、额外输出需求31.6%、不合规则5.1%，该子集计数未闭不当总体率；事实可能都真仍不足确定原答案，新增算术要求也改变oracle，必须隔离invalid或独立建立新任务/reference，不能硬沿旧gold计robustnessfail。OpenSeekergeneratedtrace做LoRA+KTO后FRAMES/中文Consistent@3增5.95/9.13pp，仅原题三次正确、未进一步mutation测试，不是已证抗扰提升；额外data/训练与judge费不吞并。

完整4109候选×4config×3原seed执行、全部fuzzer生成/线上factsearch/DR搜索读取/续跑、保存trace与reference/动态web快照、人工1152与异judge、所有消融/训练/heldout重复均计费。24h同wall不等同tokens/API账单/GPU/语义有效病例数，独立多完整fuzzer-runseed/不确定区间/部署净费Not Disclosed。支持与关键反侧足够停止；原6分标准必要完成，不因已覆盖而改分/缩池。

## S177 — 03723 actualowner 具体NC / 等作者亲读接受

唯一PLATFORM-EVALUATION-SYSTEM（Ch66），并非因是DR应用/已有主题而关闭。实际亲读Ch66开篇claim→evidence→decision合同、928–973完整EvalIdentity/保义置换+重复噪声底线/固定prefix两continuation（SF2610-32196及完整前后段）、2985–3005生成过程人口/Bloom/SANE全部生成关系三层核验及预算/独立逐case审校、5463–5499 ToolRobustness按阶段注入/typedtrace、cleanpass条件人口与gold/scorer/未覆盖失败面，及65/67开篇交接。不是只搜关键词或凭章节名NC。

此次可采长期判断已由具体正文共同承载：（1）按declared输入/工具阶段注入且保goldfields/故障模型，cleanpass条件人口不代自然失败率；（2）同保存prefix恢复、固定history/workspace/controller/tool/budget，另原条件continuation对照，不由独立run差额判因果；（3）SANE先核recipe/实际文本/预期关系三层成立才计违规，保持原任务/期望不是generator自称保义；（4）same-ordering重复调用测普通噪声，Bloom/SANE明确诱发人口、独立oracle/人审、生成/执行/校准全部预算，非部署风险或真实bugcoverage。这些正是EMBERS证据要求保留的信息需求/necessarycontext、生成数量-v-有效failure和stage定位合同。

仍有实际论文增量：按stage类别再选规则、以(initialseed,last-rule)代理与trace长度frontier维护seed，以及web核mutation事实的具体组合/有限同wall验证。它们保Daily可复查机制与反证；在本原证支持域，不需要新增一条长期知识链或修正上述正文，也未建立独特因果coverage/fidelity保证。**拟Books决定为已有覆盖：PLATFORM-EVALUATION-SYSTEM，原6分标准完成；不称原章已有EMBERS/其9规则或seed算法实现。** 不写Book/SF/note，不制造PRE稿/diff或虚拟POST。作者须实际读上述承载段接受具体NC后安全生效，再同步Report该唯一row/§4由本人实际终核；如不同意具体覆盖，明确缺失命题再定点讨论，不等root第三Gate。

## S178 — 03723 具体NC实际接受

作者具名确认已实际读S176/S177及Ch66完整EvalIdentity/保义置换与same-ordering噪声、保存prefix续跑、Bloom/SANE三层核验/独立逐case/全费、ToolRobustness按stage/gold/scorer/cleanpass人口；截断段另补完整读，接受具体已有覆盖PLATFORM-EVALUATION-SYSTEM、原6分标准完成。新增Books为零，不追加SF/note、不造虚拟POST；独立必要及真实actualowner→作者实际承载段接受链已安全生效，正式Report该row/§4仍待实际保存后本人终核，不授DAY。

## S179 — 03723 正式Report实际终核通过

实际亲读作者保存的papers/2026/11/05/README.md本项唯一§3完整row与唯一同URL§4完整小节。公开日Nov4、原2+2+2=6/标准完成/PLATFORM-EVALUATION-SYSTEM具体已有覆盖与S176–178相合；两级selection/seedfrontier具体增量保留，三次seed-v-一次mutant/动态web随机、同24h自动fail非独立bugs或净TCO、IP/NIP/AC边际非jointprecision、invalid消歧/新需求和原题Consistent@3非抗mutation反侧及全费均实际在文。不冒原章已实现EMBERS，不加Bookdiff/SF/note/虚拟POST，无实质误采需修；本项安全闭合。`完整row + newline + §4.rstrip()`的SHA256=`26a03a85524aaf7a73268d0b3ca6c4191d0546185f9507682ad29fcde350cb86`只定位已亲读快照，不代语义。限定SOURCE diffcheck空，root raw380329bytes/title/exactv1已核；原65 S175未改不重。本人本日采用负责现为66项（62真实I/4具体NC），不借此验收全Report或日级总数、不预授DAY。

## S180 — Nov05有限采用理由纠偏检查（仅本人5–6分项）

用户要求按原合同纠偏、只闭环11-05；执行时虽已Nov06，仍仅Nov04自然日原材料与Nov05报告，不开Nov06、历史cursor或新发现。重读AGENTS/RESEARCH与REPORT合同/Prompt及Sources使用/arxiv边界，复用未变Books上下文/ROADMAP与本人66项有效证据。本轮不是第三必要/66次POST，也不把过去实际过度深读改写成当时都必要；旧“gap成立”措辞本身不能批准继续扩读附件。5–6标准审阅足够时即停，只有具体长期命题/冲突/反证才支持相应采用或受影响加深，不因评分/已读很多/缺论文名而自动I。

实际有限检查范围：从本人66项中取当前评分5–6的58项，逐项读既存actualowner/PRE理由并与已读关键机制/反侧复用核对，另实际定位当前Report对应row确认处置。58项为05377、05249、05155、04958、03899、03992、03662、04376、05358、05287、04401、04222、04873、05023、05279、05280、05158、05313、04480、04349、04249、04632、04459、03917、03710、05269、04253、04931、04902、04797、04663、04108、04106、04104、04085、03953、03768、05263、04757、04556、04507、04494、04479、04395、04391、04228、04142、04113、04100、04537、04728、04438、04262、04221、04216、04173、03775、03723（均2611）；其中55I/3具体NC。其余本人8项不在本次5–6理由检查范围，其他reader/全日未检查。

判断不是“每篇recipe尚缺所以补”：保留项实际改变可复用的状态/消费/目标或特定反证，例如03899已在原S23撤掉“章内未讲延后wait”的假gap，仅留跨kernel PDL与tenant消费合同；05023已在S35撤掉首次progressive cache理由，仅留sparse-long/dense-local的direct/indirect读取；05279保clean/noisy同模态共参的直接collapse反证，不把双参数原理再发明；04395保全正确label+clean测试仍漏可靠注释依赖的反证；04106保consumer变换改变合成统计有效性的受控反侧。其余也各有原具名对象或反证，并非仅因新paper/模型规模或章节缺某实现名称。

对最易重复的两项加做**局部owner理由核对**，不是全文/全POST：05280当前Ch66:1086–1095完整XTC两段/marker与本两段；XTC原已分理解/生成共同事实及匹配coverage，保留的窄差额是所有模型共同正确且check对齐条件下的realization反证，并区分GT/Self-history访问条件，不以77/66具体计数或dataset本身为入书理由。04104当前Ch49:2355–2372 KForge两完整段、本两段与KernelFoundry两完整段；旧文已有原生profile→建议/新后端验收与code-static elite archive，保留的差额是可迁性能状态—动作—结果—约束及支持/反证claim的维护对象，非再宣讲独立verifier/局部speedup不乘graph。两项具体增量仍可承载，未据成熟原则重复或缺本paper而发现需删除/降格整合的确证。

05263/04228/03723三项继续具体已有覆盖，保原证据、分数与标准审阅，不以本文实现尚缺而重开写书；05306原7分NC不在本次范围且未动。**本次58项有限理由检查未发现需交writer修复的具体不当整合，故不改Book/Report、不制造为了纠偏而删的比例或diff。** 此结论只覆盖已列理由与上述两处实际局部核对，不认证旧全部深读必要，不代表全日语义验收或所有原论文成立。无新全文/附录/代码/原件请求/复现/发现，不改分或删池，不stage/commit/push。无本次受影响Book/Report写入，因此无需再跑58/66项POST；若root或作者指出具体内容冲突，只定点重开该命题。
