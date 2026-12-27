# System-source screening — Daily 2026-11-07

Scope: delegated 22-ID relevant-title backstop only; public window 2026-11-06 Beijing natural day. No category-wide sequential queue, Books, report, or Learning State ownership. Checked at 2026-11-07 09:17 +08:00. Full abstracts, exact identities, single-v1 histories and official listing date/exact-ID matches are retained in [SYS_AB.md](SYS_AB.md). Official cs.DC/cs.CL/cs.LG `/new` pages all state **Friday, 6 November 2026**; every delegated ID occurs in at least one page. This is public-list date evidence, not submission-date substitution. All reviewed current abstract pages have no actual withdrawal/erratum notice.

Root independent admission calibration: accepted BlockLock/FastAFD as P5–6, SEER as N; 07198 retained as concrete adverse evidence, deepen only affected claim. Root explicitly waived forced second N because this bounded set has only one clear exclusion. Remaining positive reasons use the same constraint → actual increment → changed choice rule. 21 candidates are admitted for necessary primary-core review, not established conclusions. No candidate quota; no Books decision in this file.

## Screening

| Exact v1 | Score | Likely owner (routing only) | Concrete admission reason |
| --- | --- | --- | --- |
| [2611.06977 — BlockLock](https://arxiv.org/abs/2611.06977v1) | 2+1+2=5 | INFER-CONTINUOUS-BATCHING | 可复现推理此前约束全部kernel或隔离prefill → 仅固定受保护请求geometry → 可在共享prefill与每部署数值合同之间选择 |
| [2611.07025 — LowRAM](https://arxiv.org/abs/2611.07025v1) | 2+1+2=5 | INFER-KV-CACHE | KV线性增长 → 以key预测value并存最坏残差、配合跨层低秩key → K与V无需对称压缩且可组合量化/淘汰 |
| [2611.07105 — NUMA-Torch](https://arxiv.org/abs/2611.07105v1) | 2+1+2=5 | INFER-PREFILL | CPU prefill跨socket读权重损失带宽 → 编译器按NUMA执行TP与本地thread/memory → 先检查局部性而非只扩大线程 |
| [2611.07149 — FastAFD](https://arxiv.org/abs/2611.07149v1) | 2+2+2=6 | INFER-PD-DISAGGREGATION | 既有AFD优于窄共置baseline不代表NVLink机架 → 对best-wideEP分解batch/overlap收益与GPU成本 → 分离仅在两收益抵成本时值得 |
| [2611.07198 — Capability Gain](https://arxiv.org/abs/2611.07198v1) | 2+2+2=6 | INFER-TENSORRT-LLM | FP8/稀疏ISA峰值不能代表服务收益 → 分层实测unfused量化与共享queue后LLM无益/变慢 → 硬件能力需穿过软件成本链；实际反侧只深入该链 |
| [2611.07211 — LoopDuet](https://arxiv.org/abs/2611.07211v1) | 2+2+2=6 | INFER-SCHEDULING | loop模型统一深度耦合prefill与decode成本 → 分相预算、token压紧、queue-age控制 → 质量/SLO容量可联合调度而非固定loop数 |
| [2611.07232 — RecSA](https://arxiv.org/abs/2611.07232v1) | 2+2+2=6 | MODEL-LONG-CONTEXT | 稀疏选择仍线性且层次方法不外推 → KV树共享pooler、level-relative位置、未选summary同softmax → 选择成本/长度外推有联合替代 |
| [2611.07263 — HyFlash](https://arxiv.org/abs/2611.07263v1) | 2+1+2=5 | INFER-SPECULATIVE-DECODING | 端侧并行drafter上下文KV增大 → 局部draft注意力+历史targetfeature递归记忆 → 有界draft状态不必直接牺牲长依赖 |
| [2611.07477 — KOSMOS](https://arxiv.org/abs/2611.07477v1) | 2+2+2=6 | TRAIN-DISTRIBUTED-TRAINING | collective/GEMM固定分工留下idle → persistent workgroup随consumer readiness换通信/计算角色 → 不必提前固定comm/compute split |
| [2611.07496 — ZYFA](https://arxiv.org/abs/2611.07496v1) | 2+1+2=5 | INFER-TENSORRT-LLM | FP8矩阵峰值受softmax与CDNA调度限制 → 直接probability量化、pingpong、block rounding归一化 → 实际activation与误差共同决定kernel收益 |
| [2611.07535 — CUDA Locality Domains](https://arxiv.org/abs/2611.07535v1) | 2+2+2=6 | INFER-GPU-MEMORY | 多die跨域路径与LD管理成本未知 → B300测局部性收益和>32MB分配barrier/TLB代价 → 不能只按数据局部性宣称LD总收益 |
| [2611.07552 — SPARE](https://arxiv.org/abs/2611.07552v1) | 2+1+2=5 | MODEL-LONG-CONTEXT | 线性attention状态仍d²访存 → 固定低维投影、异质rank、write补偿且compact直接更新 → 压缩不必每步分解/重建dense状态 |
| [2611.07570 — ACSeL](https://arxiv.org/abs/2611.07570v1) | 2+2+2=6 | INFER-TENSORRT-LLM | 模型/批次/混精度搜索组合爆炸且SLO先于吞吐 → quality proxy+少量端到端校准+Pareto搜索 → 先筛真实可行配置再优化质量 |
| [2611.07605 — Gating KV Eviction](https://arxiv.org/abs/2611.07605v1) | 2+1+3=6 | INFER-KV-CACHE | dense LM loss偏好inside-softmax恒定gate → 强制cache瓶颈并蒸馏dense输出，centroid共享normalizer → gate容量不足不应先于目标错配被归因；具体反证域加深 |
| [2611.07928 — ZeroRAG](https://arxiv.org/abs/2611.07928v1) | 2+2+2=6 | AGENT-RAG | 文档不能集中而DHT仍全局协调 → bounded local ads/cache驱动best-first walk与自重连 → custody与去中心化routing有无global索引替代 |
| [2611.08133 — Hybrid State Transfer](https://arxiv.org/abs/2611.08133v1) | 2+2+2=6 | INFER-DYNAMO | hybrid切模除KV还有REC/Conv且小REC误差不保证续写 → history-order Conv与structuredREC map、continuation校准 → handoff需面向状态语义而非只重建缓存 |
| [2611.08307 — Measured Coupling](https://arxiv.org/abs/2611.08307v1) | 2+1+2=5 | MULTIMODAL-GENERATIVE-PARADIGMS | dLLM并行commit用distribution相似性代理依赖 → 本次forward内probe实际confidence变化 → 安全并行选择可校准到intervention而非相似性 |
| [2611.08362 — SpecCTMC](https://arxiv.org/abs/2611.08362v1) | 2+2+2=6 | MULTIMODAL-GENERATIVE-PARADIGMS | 连续时间dLLM精确采样每token串行评估 → stale预测提案、并行中间态验证与精确纠正 → 不必以额外factorization误差换减少顺序NFE |
| [2611.08363 — StrataFlux](https://arxiv.org/abs/2611.08363v1) | 2+2+2=6 | INFER-GPU-MEMORY | 低bit质量与高精度offload延迟冲突 → 选择性分层precision residual流送/复用/重叠 → GPU常驻bit不独占质量上限但取决可隐藏传输 |
| [2611.08376 — Muir](https://arxiv.org/abs/2611.08376v1) | 2+1+2=5 | MODEL-LONG-CONTEXT | delta状态erase/write敏感性不对称且慢衰减row主导readout → 低秩erase/融合gate+matched-filter readout+稳定chunk update → gate预算与干扰抑制可重配；D按实际局部组合校准为2，不借成熟线性attention原则计3 |
| [2611.08403 — StepBack](https://arxiv.org/abs/2611.08403v1) | 2+1+2=5 | MODEL-SAMPLING | 整轨SC与suffix reuse节省来源易混淆 → 同预算rollback位置/anchor×suffix控制分离复用与定位收益 → 仅信号有信息且suffix-heavy时可把定位计为增量，不能全归因于新方法名 |

Excluded after complete abstract: [2611.07996v1 SEER](https://arxiv.org/abs/2611.07996v1) accelerates event-local CPU environment execution for UAV/wireless MARL workloads. It offers no foundation-model mechanism or actual LLM training/serving target; mapping generic runtime principles to ROADMAP would be analogy only. This is a scope exclusion, not an adverse assessment of its academic value. No score. Public list match cs.DC exists; exclusion does not rely on date uncertainty.

## Evidence review

All 21 admitted candidates have received necessary primary core/evaluation/limits review; two concrete adverse domains (07198,07605) were checked more deeply only where needed. Ordinary source-review work remaining: zero. Ready items are handed to the report author incrementally. No full appendices, revision diff, code audit or benchmark reproduction is planned. All numerical claims remain author experiments tied to their stated conditions; missing configurations are not silently supplied. Raw bounded main-text excerpts: [batch1](SYS_CORE_1.md), [batch2](SYS_CORE_2.md), [batch3](SYS_CORE_3.md), [batch4](SYS_CORE_4.md), [targeted checks](SYS_TARGETED.md). StrataFlux uses linked exact-v1 PDF with precise pages/sections below; failed HTML is not an exclusion.

### [2611.06977v1 BlockLock](https://arxiv.org/html/2611.06977v1) — standard complete, 5 (2+1+2)

Positions: §3.1–3.4; §4.1–4.2; §5, Table 3. Mechanism: canonical length class and fixed B/W preserve the protected request's shape/positions/reduction path; Rows keeps all-request batched decode, Pack terminal-anchors the target and extracts its KV for target-only decode. Crucial condition: geometry alone is insufficient. The main-text per-deployment contract also fixes hardware/software/precision, backend eligibility, class mapping and distributed collectives; operators must be repeat-stable. Default cuDNN SDPA/TF32 paths failed even B=1 checks, so the restricted backend policy and deployed-shape validation matter. Greedy decoding is tested; seeded sampling requires request-local RNG and is not the same measured guarantee.

Evaluation: five dense models (Qwen3 8B/14B, Llama3.1-8B-Instruct, Gemma3 4B/12B), A6000/A100/H100, BF16, greedy, B=1/2/4/8/16; seven tinyBenchmarks+BFCL, 10 companion perturbations per condition (45 pairwise comparisons), 1,336 conditions. Reported sequence and Top20 raw-logit agreement supports invariance within those eligible deployments, not cross-hardware equivalence. The equal-delivered-work B=4,64-output-token workload reports 0.5–0.8% Rows overhead over PyTorch Padded; this is not universal serving overhead. Wide W=4096 and long outputs expose padding/phase costs; Rows is slower than CoRun in two of six extended groups (Table 3). Pack has distinct companion-work semantics, so target-only work cannot be compared as if all companions decode. Not proven: MoE routing, prefix caching/chunked prefill integration, dynamic B invariance or universal backend determinism. Minimal adoptable proposition: reproducibility may be achieved by a validated request-level numerical-geometry contract rather than requiring every kernel to be batch-invariant. Likely owner INFER-CONTINUOUS-BATCHING; Books judgement remains writer/root.

### [2611.07025v1 LowRAM](https://arxiv.org/html/2611.07025v1) — standard complete, 5 (2+1+2)

Positions: §3.1–3.3, §4.1 and performance subsection/Figures 4 & 6, §5–6. New component is per-head context-fitted K→V predictor plus exact residuals for worst reconstructed tokens; cross-layer low-rank K uses existing xKV, not a newly invented decomposition. Fit/reconstruction uses pre-RoPE reconstructed keys; RoPE is reapplied for attention. New generated KV is kept exact. Selective reconstruction retrieves landmark-selected chunks and reuses a persistent buffer rather than rebuilding all KV each step.

Evaluation: Mistral-7B-Instruct-v0.3, Llama3.1-8B-Instruct, Qwen3.5-4B; RULER and LongBench/≥10K subset, recovered performance against the same uncompressed model. Hybrid Qwen3.5 ratios cover full-attention KV only, not all recurrent/model state. Fixed-budget source/target comparison and value-only xKV comparison support K/V asymmetry; head-shared prediction loses almost 20 points, and random residual choice is markedly worse than error-ranked selection. Critical cost: full per-context fitting used 150/300 updates and TTFT overhead 26.3×/55.5×; meta-initialization reduces to two updates and 1.3× TTFT, at an accuracy trade-off. Decode baseline wins at small batch; compressed selective-reconstruction path gains only after the memory/batch crossover, earlier for longer context. Thus omit an unconditional “5× faster” statement; the reported peak is a capacity-regime result. Fixed predictor cost hurts short contexts and eviction-shortened sequences. Not proven: long generations with periodic suffix recompression, cross-context persistence or production shared-prefix implementation. Minimal proposition: asymmetric predict-V/compress-K can compose with eviction/quantization, but fitting/reconstruction cost must be amortized by long or reused context. Likely INFER-KV-CACHE.

### [2611.07105v1 NUMA-Torch](https://arxiv.org/html/2611.07105v1) — standard complete, 5 (2+1+2)

Positions: §II-A/B and execution wrapper; §III-A–C, Figures 8–10. Extended clone placement uses Linux mbind; compiler sharding keeps CPU thread affinity and physical shard placement local, retains split intermediates until true reassembly, and then pays cross-socket all-reduce. It is compiler-integrated NUMA TP, not merely numactl or one-socket binding.

Evaluation: unmodified TorchInductor+Triton-CPU torch.compile baseline; GPT2 117M/345M/762M, BERT Small/Large, Gemma3-270M; dual-socket Haswell 6 cores/socket, dual-socket Cascade Lake 15 cores/socket, four-socket Haswell-EX 10 cores/socket. Each point discards 10 warmups and averages 50 wall-clock prefill iterations, excluding compile/cold-start effects. Dual-socket peak gains 2.63×/1.87× are model/shape-specific. Placement controls show interleaving does not remove remote traffic and one-socket binding loses resources; the Cascade Lake NUMA path's geometric mean 1.38× is over its stated 144 configurations, not a universal mean. Important negative regime: four-socket s≤512 has no faster configuration; geometric mean at s=128 is 0.48×, crossing baseline between s=1024 and2048 because binding/barriers/reductions need enough local GEMM work. 24/144 four-socket configurations were unmeasurable on 64GB due activation working sets; 120 are actually measured. Numeric precision is not established by these excerpted main setup fields; do not silently label BF16. Not proven: large 7B+ models, decode-serving latency, modern CPU superiority versus llama.cpp/ArcLight. Minimal proposition: locality is useful only while preserving aggregate bandwidth/compute and amortizing synchronization; socket count alone is not a scaling guarantee. Likely INFER-PREFILL.

### [2611.07149v1 FastAFD](https://arxiv.org/html/2611.07149v1) — standard complete, 6 (2+2+2)

Positions: §3.1–3.2/Figure3, §4.1–4.3/Equations2–3, §5, §6. Persistent remote MegaMoE and two ping-pong microbatches overlap attention/FFN; asynchronous one-step-ahead CPU coordination removes boundary bubbles. All-GPU throughput ratio is (b_A/b_V)*(T_V/T_A)*r/(r+1), where the last term charges FFN GPUs that emit no tokens. Attention-only ratios deliberately exclude this fleet cost and cannot substitute for all-GPU gains.

Evaluation: one 72-GPU GB200 NVL72 domain (18×4-GPU nodes); FP8 MiniMax-M2.5, Qwen3-235B, Qwen3.5-397B, BF16 paged KV; fixed4K/8K/16K contexts, largest memory-fitting closed-loop decode batches,2GB buffers, prefill excluded and KV kept near nominal length over a short steady-state window. Best context-tuned vLLM EP4–EP64 narrows headline EP4-relative 1.30–2.36× gains to all-GPU0.99–1.17×; MiniMax is near parity. Model is local to the profiles and two-stage pipeline; reported within3% prediction does not prove arbitrary hardware or arrival-SLO accuracy. Speculative verification increases expert volume and shifts optimal A:F ratios; abstract's off-GPU SRAM/Groq outlook up to2.48× is an ideal/projection, not measured deployment. No open-loop end-to-end SLO or cold-start result. Minimal proposition: modular disaggregation pays when batch-capacity gain times overlap gain exceeds provisioned non-emitting compute cost, after tuning the colocated baseline. Likely disaggregation owner is routing-only; writer/root must resolve AFD versus PD chapter boundary.

### [2611.07198v1 Capability Gain](https://arxiv.org/html/2611.07198v1) — affected-claim deep check complete, 6 (2+2+2)

Positions: §IV-B/C/D, §VII, §IX-A/B/C, Table IX–XI. Hardware: MI300A SPX/NPS1 550W versus MI250X package560W (one-GCD secondary comparison); ROCm7.2.0, LLM PyTorch2.7.0+rocm6.3. G_l divides observed feature speedup by its ISA-level ratio; generational package and per-GCD/CU-clock ratios are not interchangeable. At least10 warmups/30 repeats, medians/IQR, randomized order and unprofiled timing; measured clock/operand values matter.

The negative result has a precise software boundary: Llama3.1-8B-Instruct,512-token prompts, unfused harness layer FP8 matmul1.55× becomes whole-layer0.862× because separate activation-conversion kernels cost a median27.9µs; dynamic-scale decode reaches0.594×. **But fused vLLM is a positive control**, dynamic FP8 output throughput1.13–1.44× across tested loads, fixed/mixed request traces;64-request median TTFT119→79.5ms. Side-by-side replica processes, not that fused engine, yield little sharing overlap and FP8 takes1.16–1.19× FP16 completion time for four processes. Thus abstract's shared-serving sentence does not support “FP8 never helps serving.” Likewise GEMM hard partitions isolate but six whole-model CPX processes deliver only0.78–0.96× SPX throughput. Sparse matmul ratios vary6.0–8.8% with algorithm selection; compression paid each call makes dense win43/43 LLM linear shapes, and untuned magnitude/hipSPARSELt pruning severely damages perplexity. Training's1.15× step speed is not time-to-quality (loss up to36% above BF16; recipe untuned). Not proven: all FP8 engines, all AMD generations, accuracy-aware2:4 retraining or universal isolation policy. Minimal proposition: trace precision/ISA gains through conversion, kernel selection, clock and serving execution before adopting them; fusion changes the conclusion. Likely INFER-TENSORRT-LLM. Only these actual adverse domains were deepened; no general benchmark audit/reproduction.

### [2611.07211v1 LoopDuet](https://arxiv.org/html/2611.07211v1) — standard complete, 6 (2+2+2)

Positions: §2–3.3; §4.1–4.4/Figure3, §6; [targeted paragraphs](SYS_TARGETED.md). Prompt positions1…L−1 use P loops; the terminal prompt position and decode positions retain S≥P. Compact gathering must actually remove work from the executed batch; later queries reuse shallower/shared-KV context, an approximation whose quality is measured rather than claimed exact. Runtime queue-age control adjusts P inside an offline quality-screened range, without correctness feedback.

Evaluation: Huginn-0125 and recurrent OLMo2 16/32-loop checkpoints; full GSM8K/HotpotQA/ARC quality comparisons use fixed within-model prompt construction. vLLM0.14.1 BF16, one exclusive A100-SXM4-80GB, no prefix caching, loading/eight-request warmup excluded. Huginn full-HotpotQA C=64, (S,P)=(32,16) versus fastest tested qualifying uniform(20,20):1.82 versus1.54req/s, EM33.69 versus33.52;1.19× is not versus uniform32. OLMo S=4/P∈{2,3,4} on60req/s and10/60 alternating traces improves0.92/1.35EM over the best fixed-P control at the same100% attainment of1sTTFT including queueing. Gains depend on prompt-heavy short-answer tasks; hidden-state distance alone is not a reliable quality proxy, and adaptive compute is not accuracy-preserving by construction. No cross-task adaptive quality guarantee or arbitrary model support. Minimal proposition: phase-specific depth is a serving control only when execution compacts omitted work and quality is calibrated under the same shared-state approximation. Likely INFER-SCHEDULING.

### [2611.07232v1 RecSA](https://arxiv.org/html/2611.07232v1) — standard complete, 6 (2+2+2)

Positions: §3.1–3.4, §4.1–4.3, §5.1–5.4, Table1/Figure5; targeted efficiency paragraphs. C=16 KV tree, at most k=256 selections/level, learned layer pooler shared across levels and mean-value summaries; pruned summaries and retained exact tokens share one softmax. Candidate-list-relative RoPE and query/key split rotation permit shared block loading. O(logL) is selection/entries read **per query at fixed C/k**, not total-prefill cost or total KV storage.

Evaluation: Qwen3-4B adapted with0.62B tokens at32K; Dense/MoBA/DSA backbone controls share Stage2 sequences/order/steps; sparse budgets count exact entries and summaries. RULER13-task average60.5 at1M versus best Dense+DCA40.0 supports a measured extrapolation boundary, not arbitrary understanding. Efficiency uses oneH200, BF16,B=1, same framework, DenseFA2/Flash-Decoding; at524K prefill3.2×/decode3.8×. At1M/2M, both require host storage: dense transfers account for77%/96% latency, so extreme speedups are largely an offload-sparsity regime and cannot be treated as in-HBM kernel gains. Exact-token KV remains O(L), host fetches and query-selection kernels remain costs; sparse summaries approximate attention. No universal “no context limit,” multi-GPU/concurrent-serving/SLO validation or all-model adoption. Minimal proposition: tree summaries, selection budget and candidate-relative positions can jointly reduce sparse lookup and support measured beyond-training-length retrieval, with host-transfer conditions explicit. Likely MODEL-LONG-CONTEXT.

### [2611.07263v1 HyFlash](https://arxiv.org/html/2611.07263v1) — standard complete, 5 (2+1+2)

Positions: §2, §3/Figure2, §4.1–4.4/Tables1,6, Limitations. Local attention handles recent and intra-draft positions, recurrent prefix memory compresses committed target hidden features. Only newly committed features update recurrent memory; speculative rejected branches must not be mistaken for history. This changes a shallow parallel drafter's inductive bias, not the target verification distribution. The 12GiB/16GB-class memory example is analytical; it does not prove handset deployment.

Evaluation: Qwen3-4B/Phi4-reasoning14B thinking targets; two-layer drafters, block7, chain proposals, Open-PerfectBlend1.3M samples with target-generated responses; seven math/code/chat benchmarks, temperature1,max4096 outputs, acceptance length and end-to-end decode speed relative to AR. The necessary inference-hardware paragraph (targeted check, not full Appendix C) specifies batch1 on RTX PRO6000Blackwell with BF16 target/drafter and same-hardware AR baseline; this is not phone/16GB-class runtime evidence. Same-depth full-context/window controls and alternate proposal readout support a prefix-memory benefit beyond one readout. Logical Phi-family draft-context budget5MiB=2.5MiB localKV+2.5MiB FP32 recurrent memory, **excluding weights,targetKV,temporary buffers**; not total process memory. Shallow/fixed-window regime, compressed memory cannot promise exact historic-token access. Minimal proposition: split historical compression from fine-grained draft-position interactions when a small drafter's context capacity is constrained. Likely INFER-SPECULATIVE-DECODING.

### [2611.07477v1 KOSMOS](https://arxiv.org/html/2611.07477v1) — standard complete, 6 (2+2+2)

Positions: §2.3,R1–R5; §3.1–3.3; §4.1–4.4/Tables3–4; targeted integration/protocol paragraphs. One persistent WG/CU switches mover/builder roles using consumer-demand-ordered queues and readiness, rather than a scheduler WG or fixed transport/compute split. One-way/two-way switching differs by collective. Tile claiming changes worker identity, not reduction/fold order; author validation checks tolerance/races, not independent implementation verification.

Evaluation: single nodes8×MI350X or8×MI355X,XGMI; ROCm7.14,RCCL2.30.4,PyTorch2.12,TE2.18. BF16/MXFP8 TP8/seq8192/GBS64/MBS1–8 versus ROCmTE in Megatron;405B uses24 of126layers, not full405B training. MoE uses seq4096,MBS2,GBS16, balanced/skewed routing and DeepEP; Qwen235B proxy24layers and DeepSeekV3 proxy9MoElayers/no dense layers fit resource limits. Reported1.10–1.28×TP BF16 and1.29–1.83×MoE are those local end-to-end proxies, not distributed full-model convergence. Timing: three runs,20iterations,e2e median; micro10warmup/25timed,three shuffled runs,slowest-rank median. Power-capped CUs can recover clocks when some do communication, affecting portability. No inter-node scalability, convergence or all-platform scheduler guarantee. Minimal proposition: persistent self-scheduling can follow actual data readiness while preserving a fixed numerical reduction order; scope the benefit to collective/GEMM work and power/network topology. Likely TRAIN-DISTRIBUTED-TRAINING.

### [2611.07535v1 CUDA Locality Domains](https://arxiv.org/html/2611.07535v1) — standard complete, 6 (2+2+2)

Positions: §3–4/Table2; §5–7; §8/Table15. Four states separate memory-only,compute-only,both and stock; mismatched-domain controls and similar-SM-count controls distinguish locality from simply shrinking resources. EightB300SXM6AC,driver615.71.09,CUDA13.4,NCCL2.32.3; verification reads placement ordinal and sampled SMID, serializes interfering probes and aligns CPU NUMA.

Locality is not uniformly good: dependent cross-die HBM access193.4ns; remote streaming only27% baseline bandwidth, but L2-resident reads can become local-cache hits. Memory-only1MiB remote-read gain2.08× coexists with47% degradation for256MiB localized streaming. Resident-data groupedGEMM needs memory+compute binding; collective useful control depends on critical access path. Most importantly decode-attention's apparent1.27× LD gain disappears after independent tile tuning. Large allocation's barrier/TLB cost and a driver fix are separate from compute wins; patched comparison used a different platform, so repayment counts are not spuriously rescaled. MIG cannot be enabled; its table entries are documented/inferred or substitute controls, not direct MIG performance. Some hardware explanations remain hypotheses because counters cannot distinguish them. Minimal proposition: validate placement,capacity,kernel-tuning and allocation lifetime jointly before attributing benefit to locality. Likely INFER-GPU-MEMORY.

### [2611.07496v1 ZYFA](https://arxiv.org/html/2611.07496v1) — standard complete, 5 (2+1+2)

Positions: §III–VI and §VIII, TablesVI/VIII, real-activation and numerical-error comparisons. Four causal-forward kernels cover BF16/FP8,dqk=dv128 and MLA dqk192/dv128; direct FP8 probability codes replace exp, ping-pong waves overlap vector/matrix pipes, block power-of-two scaling and normalization after rounding control probability error. Node8×MI355X but each job runs on one idle GPU,default unpinned clocks,1400W; ROCm7.2.3,AITER0.1.19,PyTorch2.12. Kernel-only Gaussian tests B1/B4 up to32K and captured model activations are separate protocols. Real operands alter sustained clocks; instruction-count savings cannot predict wall time from random tensors. Gaussian32K d128 FP8 ratios1.26–1.37× and MLA1.99× are not full-model decode speedups; mixed-precision head gather/scatter lies outside timing windows. Accuracy is a numerical-error/KL and limited retrieval check, not a universal semantic guarantee; retrieval policy intervals overlap. No backward kernel/general GPU portability or end-to-end serving guarantee. Minimal proposition: low-bit attention must co-design softmax representation, instruction scheduling and actual-activation numerical/timing checks. Likely INFER-TENSORRT-LLM.

### [2611.07552v1 SPARE](https://arxiv.org/html/2611.07552v1) — standard complete, 5 (2+1+2)

Positions: §3.1–3.5, §4/Table1/Figure3, targeted system-evaluation paragraphs. Fixed orthonormal per-head key subspaces store C(dv×r), project q/k, and update/read C directly; spectral calibration sets heterogeneous ranks, packed offsets avoid uniform-rank padding, original convolution states persist. Bounded write compensation corrects projected key-norm loss; exactness requires all keys lie in the selected subspace, not merely low empirical rank.

Evaluation: one pretrained pureGDN1.3B,24layers/eightheads,dk=dv256,BF16 weights/FP32states; A6000-48GB,stateful CUDA graphs,same-device fixed batches32/128/512. H32 B512 gives2.55×full-model decode,7.49×recurrent-kernel traffic reduction,3.31×peak-memory reduction. These are different denominators, not proportional guarantees or continuous-batching throughput. Quality is **lossy**: at6MiB state, dense associative accuracy70.51→SPARE56.84 (pruning23.44), downstream average41.02→26.35;12MiB still32.42. Minimal proposition: direct compact-state recurrence can exchange calibrated task quality for state bandwidth without per-step decomposition; “better than pruning” does not mean dense-equivalent. Not proven beyond this model/fixed workloads. Likely MODEL-LONG-CONTEXT.

### [2611.07570v1 ACSeL](https://arxiv.org/html/2611.07570v1) — standard complete, 6 (2+2+2)

Positions: §3.1–3.4, §4.1–4.3/Tables1–3. Specific increment is RMQD next-token-distribution proxy plus per-backend/per-phase Few-shot Median Calibration of operator-profile estimates; BandPareto/FracMix reduces search/gating, not an oracle guarantee. RMQD calibration uses24samples×17NeMoEvaluator benchmarks; observed cross-model/recipe correlation is not task-specific quality equivalence.

Evaluation: Llama3.x/Qwen3≤8B, A6000 (vLLM/SGLang/TRT-LLM;BF16/INT8/INT4weight-only) and JetsonThor(vLLM/SGLang;BF16/FP8/NVFP4W-A);288three-band plus uniform recipes, measured13,618/4,309 latency cases, stated batch/input/output grids. Feasible requires exportability+memory+measured TTFT/TPOT; strict@0% differs from@5/10% tolerance. Answer-rate only says surrogate gate returns something; quality gap is on the common feasible@10% subset and against best **measured dataset** config, not global optimum. Three seeds mean±SD. Full gating costs≈60ms/candidate onThor versus≈0.15msFracMix after≈10s reusable LUT; profiling/export/calibration remain costs. Minimal proposition: a small end-to-end calibration can change feasible-config selection even when operator estimates look plausible; validate quality proxy and true SLO separately. Not guaranteed under workload/backend drift. Likely INFER-TENSORRT-LLM.

### [2611.07605v1 Gating KV Eviction](https://arxiv.org/html/2611.07605v1) — concrete adverse-domain check complete, 6 (2+1+3)

Positions: §2/Eq1–4, §3.1–3.3/Tables1–4, §4.1–4.4/Tables5–8, §7. Gate inside softmax admits a per-query constant no-op. The Qwen3-0.6B pilot holds100training steps and2048/8192entries: directLM-gate hard-eviction score4.33 versus dense70.01; exempt sinks/window and competing mass removes dense access, reverse-KL against dense predictions removes pressure to repair the frozen model's pre-existing errors. Head scores' additive-shift invariance prevents cross-head comparison, so retained attention mass allocates head budgets separately. Centroid recovery adds log(cluster-size) inside the same normalizer; it is not an arbitrary residual memory branch.

Crucial narrowing: abstract's “capacity never missing” is **not** supported universally; §3 itself says0.52Mlinear scorer loses14.07points versus7.5MMLP. Only tested enlargements/history mechanisms fail to improve sufficiently-capable reference. Main Qwen3 4B/8B RULER8/16K,8BLongBench/math comparisons support this limited mechanism and budget, not every backbone/objective; math uses offline head tables/no centroid, distinct from long-context allocator. At75% eviction,8B RULER8K90.14 versus Full93.86,LongBench46.03 (−1.36points), so not lossless. Training uses dense/teacher-forced prefixes but inference consumes self-evicted states; on-policy calibration remains future work. Minimal proposition: rule out objective/no-op and normalizer-identifiability failures before blaming scorer size, while preserving genuine capacity requirements. Likely INFER-KV-CACHE; deeper check restricted to these actual adverse claims.

### [2611.07928v1 ZeroRAG](https://arxiv.org/html/2611.07928v1) — standard complete, 6 (2+2+2)

Positions: §3.1–3.3, §4.1–4.6, Figures2/8. Bounded FIFO neighbor advertisements/query history drive best-first query walks and local rewiring; no globally maintained semantic index is required, but bootstrap peer sampling and a permissioned overlay are assumptions. Document custody is not equivalent to confidentiality of queries/advertisements or Byzantine/Sybil/Eclipse protection (out of scope).

Evidence is an **event simulation on12CPU nodes**, not100k independently deployed peers: AOL-IA,AmazonElectronics,PubMedQA workload assignments,all-mpnet-base-v2 embeddings,contactbudgetC50,Semantica/DHT-LSH/HNSW controls. Repeated category queries and topic-skewed document/user assignment support self-organization and are also a workload condition; changing/new sparse interests adapts slower. PubMedQA is a retrieval/answering evaluation of general RAG routing, not a scientific-discovery contribution. Reported93.0versus97.3recall nearcentralized and95.5after50%peerloss are conditional simulated recalls, not WAN tail latency/SLO or security guarantees. Minimal proposition: decentralized custody can use adaptive bounded local semantic routing without DHT/global index, paying exploration,traffic,cold-start and interest-capacity costs. Likely AGENT-RAG.

### [2611.08133v1 Hybrid State Handoff](https://arxiv.org/html/2611.08133v1) — standard complete, 6 (2+2+2)

Positions: §3.2 diagnostic, §4.1–4.4/Figure2, §5/Tables1–3, Limitations. Transfer FA K/V,REC and finite Conv histories, preserving temporal order and calibrating frozen target continuation; Conv changes writes into REC, so short-lived Conv perturbations can leave persistent effects and smaller REC reconstruction error need not improve task output. Source runs toC=N−r; target resumes onr real prompt tokens, not synthetic padding; converted states need not equal native target state.

Qwen3.5 4B/9B→27B only; twoA800-80GB,B1,BF16weights/FAKV,FP32REC. Five task retention averages89.88%/94.11% are ratios to native27B (some individual ratios>100%), not exact quality preservation. Separate synthetic16K handoff-body timing21.66/21.91× excludes source prefill,output vocabulary projection and answer generation; includes conversion/install/correction/target suffix. Quality and timing are not measured jointly on identical inputs; long-context understanding coverage limited. Not established for cross-family/KDA/MoE. Minimal proposition: hybrid model handoff needs functional continuation-state calibration across coupled state types, and body speed cannot substitute for quality-matched end-to-end savings. Likely INFER-DYNAMO.

### [2611.08307v1 Measured Coupling](https://arxiv.org/html/2611.08307v1) — standard complete, 5 (2+1+2)

Positions: §2–3/Definition1/Proposition1/Algorithm1, §4.1–4.3, §6. Directed signed coupling measures how committing tokenj changes log-margin at positioni, replacing unsigned distribution similarity in mean-field selection. Cheap probes fuse into main forward; algebraic expected-margin interpretation assumes additive conditional margins and does not establish real model independence/correctness.

Greedy LLaDA8B,LLaDA1.5,Dream7B onGSM8K/MATH/HumanEval/MBPP,256outputtokens; sameblock20/twomean-field iterations,one-token/DAWN/Fast-dLLM/mean-field controls. Shuffled coupling and uniform-bonus ablations support information in the measured structure, not just added confidence. Each probed step costs1.2–1.5×mean-field(1.4–1.5×withKV),so26–55%fewerNFE need not equal wall speedup; averageaccuracy costs1.1points and cachedGSM8K block20 is slightly slower and less accurate than baselines. Wrong tokens may mutually support. Minimal proposition: intervention-derived signed dependency can improve a particular parallel-commit heuristic, but confidence support is not correctness nor exact sampling. Likely MULTIMODAL-GENERATIVE-PARADIGMS.

### [2611.08362v1 SpecCTMC](https://arxiv.org/html/2611.08362v1) — standard complete, 6 (2+2+2)

Positions: §3–5/Eq9,12–16/Algorithm1, §6.1–6.4. For normalized absorbing-mask CTMC rates, total intensitym/t depends only on remaining mask count/time, allowing event times to be sampled before marks. Stale target predictions propose ordered position-token marks; batched intermediate-state evaluation plus min(1,p/q) acceptance/residual correction preserves DirectCTMC's conditional mark law. “Exact” means this **specified CTMC path law**, not exact data distribution, greedy output or a native approximate dLLM decoder.

LLaDA8B/Dream7B,GSM8K/MATH/code/IFEval,generation32…512,temperature1; B200default,depth2…8 selected by warmed timing onfivefixedquestions. Sequential NFE reduction1.73–4.38× is separate from total evaluated states,draft/verify and batch costs. Its Fast-dLLM-v2 checkpoint example passes exactness checks yet55.63sDirect versus55.70sSpecCTMC: no wall-time gain, and it does not compose the native cache/confidence rule. Finite-step approximate samplers are different cost/quality choices, not disproven. Minimal proposition: batch speculative target evaluations without extra factorization/discretization error when event-time and mark decomposition plus exact correction conditions hold; benchmark wall clock independently. Likely MULTIMODAL-GENERATIVE-PARADIGMS.

### [2611.08363v1 StrataFlux](https://arxiv.org/pdf/2611.08363v1) — standard complete via necessary PDF fallback, 6 (2+2+2)

HTML returned404; exactv1PDF main pp4–10 (§3.1–3.5, §4.1–4.4/Figures6,9–12/Tables1–4) recovered. Table/figure text was inspected; web screenshot retrieval returnedcache-miss, so no pixel/layout claim is made. Compact resident weights/all-tokenKV combine with selected4-bit weight residuals/nestedKV refinement. Earlier selection/later addition widens transfer overlap; selected precision is reused; on unified-memory SSD misses can be skipped now and loaded for later steps. Dedicated GPU fetches pinned hostRAM directly; SSD branch is not identical.

llama.cpp CUDA/Metal; RTX5090/5070Ti/PRO6000 andDGXSpark/M3,modelsLlama3/Qwen3/Qwen3.5/DeepSeekV2Lite. At5%weight-slowdownbudget,5090Llama3.1-8B YAQA2bit PPL9.46→8.40,tok/s245.8→234.4 at3.9GBresidentmemory. This is95.4%ofquantizedbaseline throughput, **not throughput improvement**. JointQwen3-8B YAQA2bit+2/2KV AIME11.0→47.1 is still belowBF1671.0. KV128KrefinementB1/B16 reduces throughput11.2/18.8%PRO6000MaxQ and7/25.4%Spark. Each model/quantizer/platform is tuned; RAMcache,backing storage,calibration/fitting,miss policy and extra compute remain costs. Minimal proposition: precision can be distributed across tiers and selectively refined, but skipping misses trades quality and saved GPU bytes do not mean saved total storage or free offload. Likely INFER-GPU-MEMORY.

### [2611.08376v1 Muir](https://arxiv.org/html/2611.08376v1) — standard complete, **5 (2+1+2, calibrated from6)**

Positions: §3.1–3.2, §4/Figures3–4, §5.1–5.3, §6/Figures10–13. New local combination allocates lower erase/decay projection rank than write/readout, fuses gates, reweights state-row readout, and reallocates saved parameters toFFN. Matched-filter explanation uses the paper's stationary/controlled recurrence assumptions, not a universal theorem about all learned memory. Stable chunkwise update addresses underflow/overflow from cumulative decays at large chunks and TPU tile execution.

Four iso-parameter scales166M…1.34B,matcheddepth/width/head128,Transformer/GDN2 variants; BF16MXU/FP32accumulation onTPU7xIronwood. Reported validation,commonsense,retrieval and longstream/passkey gains are these trained-scale/task observations. The widenedFFN is part of the design, so baseline gains cannot all be attributed to one gate; budget-controlled ablations show dense readout can lose quality by stealingFFN parameters. Mechanistic checkpoint interventions show freezing write degradesNLL14.5×more than freezing erase, supporting asymmetric sensitivity in these models. Longstreamperplexity/passkey is not unrestricted10M-context reasoning or equivalence to attention. No production-scale/multi-backend claim adopted. Minimal proposition: allocate recurrent-gate/readout capacity by measured functional sensitivity under a shared parameter/execution budget. Likely MODEL-LONG-CONTEXT; Durability2 credits this new local mechanism, not mature linear-attention principles.

### [2611.08403v1 StepBack](https://arxiv.org/html/2611.08403v1) — standard complete, 5 (2+1+2), admission retained on actual boundary evidence

Positions: §3.2, §4.1/Algorithm1, §5/Tables2–3, §6, §8. Existing primitives (NLL/PRM scoring,suffix resampling,majority vote) alone do not earnDesignDelta2. The retained increment is controlled evidence for **when localization matters after prefix reuse**, not a new name for these primitives. Line-delimited drafts use first signal-drop rollback,then resample detected step+suffix; no detected error means only answer-step resampling. Oracle first-error annotations are LLM-verifier labels with100manualspotchecks,not ground truth proof.

Qwen2.5 3B/7B,Llama3.2-3B; five math/twoQA sets(4,166questions;QA subsets500/1,000),fixedB32 with16anchors×2answers,thresholdsNLL0.1/PRM0.05,measured scoring share plus tokens. PRM saves7.66–41.26%tokens but accuracy is lower in6/21model-task pairs. §6 controls first/middle/final/random rollback: prefixreuse explains most savings; HotpotQA final-step resampling is both cheaper and more accurate thanPRM. At4anchors×8answers,informativePRM gains2.06points overfinal-step acrossseven sets,showing localization's role when suffixsamples dominate. Feweranchors reduce exploration and lock wrongprefixes; scoring/extra model overhead is not free. Minimal proposition: compare against cheap final-step/prefixreuse controls and calibrate anchor/suffix diversity before crediting an error-localizer for test-time efficiency. Likely MODEL-SAMPLING.

## Books routing: 21 current-owner comparisons

Source-author suggestions only: **not independent acceptance, actual Books writes or Integration counts**. Current ROADMAP/PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE/checkpoint loaded; cited owner argument spans and adjacent chapter responsibility openings inspected. PRE means a concrete local gap merits root's adoption check, not that every recipe must enter Books. Final edits and POST remain writer/root.

| Family | Current-owner evidence and suggested disposition | Minimal PRE if approved |
| --- | --- | --- |
| 06977 | PRE — INFER-CONTINUOUS-BATCHING, Ch46 Selective Determinism lines165–205 has fast-path→fixedshape verifier→rollback, plus batch-invariant/fixedbatch fallback; no canonical protected-request geometry retaining sharedprefill without replay. Ch45KV semantics/Ch47paging do not own this alternative. | After2605-30218 and before effect batching: “不能接受回滚、但可固定长度类和批次几何时，可在共享Prefill中钉住受保护请求的行、位置与归约路径；固定宽度行继续批量Decode，终端锚定packing则提取目标KV后只Decode目标。这不要求所有算子对动态batch不变，却要求repeat-stable backend与整份部署身份验证；padding、固定B/W和已验dense范围是代价，不授跨硬件、MoE或未验prefix/chunk组合。” |
| 07025 | PRE — INFER-KV-CACHE, Ch45 lines214–220 covers latent-Key selection and Value-latent→Key prediction, not context-fitted Key→Value residual amortization. Ch44decode/Ch46iteration retain boundaries. | After2611-02583: “同head的Key还可拟合Value，仅为最难重建token存exact残差，再与跨层低秩Key组合；历史Value按需重建，新生成KV暂存exact。固定预测器与context拟合仅能在长或复用prefix上摊销，小batch/短context、质量或重建费用不合时仍保完整KV/独立量化，不以压缩比代替TTFT。” |
| 07105 | Only-report — INFER-PREFILL, Ch43 TTFT≠KernelTime lines248–257及Ch49架构收益lines3144–3155已将host topology/NUMA放入完整执行身份。新clone/mbind/compiler实现与旧Xeon shape实测是具体工程证据，未推翻该设计判断；**不声称正文已写该编译器recipe**。 | 不为这组实现另加正文；报告保小模型/短序列反侧与同步摊销条件。 |
| 07149 | NC — INFER-PD-DISAGGREGATION, Ch55“局部加速必须通过完整部署账本”lines321–345实际已有best-v-best、纯FFN request-bearing-capacitytax、role-specificbatch、离散poolratio及near-tie/profile误差。Ch54容量/Ch56调度不重推。 | 新GB200wideEP实测校准留报告；不替换AFD-Ledger不同协议或把SRAM投影当测量。 |
| 07198 | NC — INFER-TENSORRT-LLM, Ch49“从表示压缩到可执行路径”lines1666–1686已列quant/dequant、launch、unfused-memory、nonquantized成本，并分开checkpointbytes/residentbytes/latency；lines3144–3155拒绝峰值FLOPs代替pipeline。 | 新MI300A/fusion/queue/2:4实测支持现命题，不写“FP8服务从不获益”或普遍dense胜sparse。 |
| 07211 | PRE — INFER-SCHEDULING, Ch56 lines369–375已有phase-scoped nested slices，但没有prompt内部/终端/Decode的recurrent循环预算及sharedplane compact执行。Ch55是拓扑而非loopbudget。 | 紧接nested-slice论证：“共享core的loop模型可固定Decode深度而减少prompt内部循环，只让末端prompt与生成位置继续；runtime必须压紧仍需循环的位置，并声明浅层历史怎样供深层query读取。Queueage仅在离线筛过的P范围调节，不拥有正确性反馈；sharedKV近似、质量与TTFT同验，失配回统一深度。” |
| 07232 | PRE — MODEL-LONG-CONTEXT, Ch22 HSA lines416–418已有层级routing误差/完整KV/launch成本，尚无candidate-relativeRoPE与unselected-summary同softmax分支。 | HSA后：“每层共享pooler的KV树可让未选子树summary与选中exact tokens在同softmax竞争，并按本层候选列表编码位置。固定每层k时降低的是逐query选择与读取量，不消除全KV或prefill总费；summary失真与真实长距任务须验，host-offload区间速度不是纯HBM收益。” |
| 07263 | PRE — INFER-SPECULATIVE-DECODING, Ch48 lines534–548要求attention转换保draft function、442ff管理memorybudget，未分离local draft-position交互与committed target-feature recurrent prefixmemory。 | 在draftermemory/转换旁：“浅层drafter可用local attention处理近期/草稿位置，以固定递归状态压缩已提交target features；只有真实commit推进memory，拒绝proposal不能进入历史。这是容量受限proposal先验，不改target验证权限；小logicalcontext不含draft权重、targetKV和workspace，压缩历史仍会丢细节。” |
| 07477 | PRE — TRAIN-DISTRIBUTED-TRAINING, Ch36 lines919–923 UniEP已有稳定地址、readiness和persistent stage overlap，却未让resident workgroup按consumer-demand queue自行切换transport/GEMM角色。Ch35恢复/Ch37TP代数不接管。 | UniEP后：“persistent worker不必永久绑定通信或计算角色，可按consumer readiness领取队列项，无就绪工作时临时或永久换角色，而非靠静态CU分工。数值fold/归约次序仍固定，原子队列、可见性、occupancy及功率/链路预算仍付费；单节点proxy收益不授跨节点完整训练。” |
| 07496 | Only-report — INFER-TENSORRT-LLM, Ch49 FlashAttention位置1308ff和低bit执行1666ff已拥有vector/matrixbalance、数值与完整成本责任。新CDNA4 probabilitycode/pingpong是精确但硬件/格式限定的实现，没有推翻该一般判断；不冒充exactrecipe已覆盖。 | 不专为该kernel新增softmax配方节；实际operand时钟、误差和非fullmodel时间保留报告。 |
| 07535 | PRE — INFER-GPU-MEMORY, Ch54 memoryhierarchy lines16–30、tiering351ff未区分同GPU die的memoryplacement/computebinding/减SM三个轴；Ch53拓扑/Ch55分池不接管。 | memoryhierarchy旁：“多dieGPU的本地性须分别控制数据与compute落点，并用只减SM数及错域对照排除资源混杂。驻留读可能受益，单域streaming却可能失去聚合带宽；tile调优、allocation/TLB成本和复用寿命同算，不把LD当MIG隔离或通用优选。” |
| 07552 | PRE — MODEL-LONG-CONTEXT, Ch22 rank容量882–887没有在固定校准key子空间上直接执行recurrent read/update；邻章不拥有该状态代数。 | rank节后：“可保存dv×r系数并投影query/key，在compact状态上直接递推读出而不每步分解重建dense；逐head rank与有界write补偿减少流量，仅key完全落入子空间时保原递推。近似任务损失、projection成本及固定batch/continuous服务差别须保留，失败升rank或回dense。” |
| 07570 | Only-report — INFER-TENSORRT-LLM, Ch49“硬件行为代理可以选Kernel但不认证执行”1054ff及quality/numericplan、3144ff已要求实测执行/任务质量两道gate。RMQD/FMC是具体候选proxy，不是新证成普适任务quality/SLO等价。 | 精确保留phase-specific校准、strict-v-tolerance feasibility和有限测量frontier于报告；不声称FMC公式已覆盖或自动部署保证。 |
| 07605 | PRE — INFER-KV-CACHE, Ch45 LearnedEviction931–949与Normalization1889–1892有train/inference归一化兼容，但无additive-shift no-op、跨headscore不可辨及objective-v-capacity诊断。 | normalization旁：“softmax内gate的逐query常数会被消去，dense路径可达时LM loss下降不一定学到可用排序；冻结模型自己的误差与压缩误差应分开。固定必保项、让其余项竞争有限mass并蒸馏dense输出是受测替代；head绝对score不可比时另按retainedmass分配，centroid亦由同normalizer读取。低容量scorer确会退步，不能写容量永不重要，self-evicted prefix漂移仍需验。” |
| 07928 | NC对采用的一般命题 — AGENT-RAG, Ch76“CorpusOwnership可以留在Peer”1999–2007实际已有topic-aware discovery/query routing/local授权corpus、merge/timeouts、模拟randomwalk接近中央与privacy/恶意peer/freshness限制。 | bounded-FIFO ads/cache/rewiring及100k模拟新细节留报告；不声称当前正文已有ZeroRAG exactalgorithm。 |
| 08133 | PRE且路由修正 — INFER-KV-CACHE, Ch45跨模型translator166–176已管artifact身份及sourceprefill排除；Ch52拥有transport/placement而非REC/Conv跨模型语义，Ch22只供recurrence上下文。 | 现translator后：“hybrid交接还含REC与有序Conv history，Conv扰动可写入REC并超出卷积窗口，所以较小state重建误差不保证续写更好。映射应以冻结target真实suffix的continuation校准，三类state/source-target身份同存；转换body时间须与同输入质量和总费用联验，失败回原生Prefill。” |
| 08307 | PRE — MULTIMODAL-GENERATIVE-PARADIGMS, Ch24并行commit2153ff/3355ff已区分confidence/stability与truth，未用signed directed intervention替代pair-similarity依赖proxy。 | commitpolicy旁：“可按揭示j后i的margin变化估计有符号有向耦合，把支撑/冲突送入mean-field commit；additive-margin解释有条件，错误token也会互相支撑。Probe更贵且cache设置可降速降质，应和小block/原规则比较完整墙钟，不把支撑签成正确。” |
| 08362 | PRE — MULTIMODAL-GENERATIVE-PARADIGMS, Ch24 CTMC3212–3228分timing/direction与有限grid、2798–2820分target/精确verify；尚无连续事件时刻预采+staleproposal的exactmark correction分支。 | CTMC旁：“吸收mask若总退出率仅依赖剩余mask数/时间，可先采事件时刻，再起草position-token marks，批量求tentative中间态，以精确接纳/残差纠正保持所声明CTMC pathlaw。不适用于任意remasking/state-dependenthazard，更非data law；总evaluatedstates、verify与batch成本可让少sequentialNFE仍无墙钟收益。” |
| 08363 | PRE — INFER-GPU-MEMORY, Ch54 tiering351ff主要搬完整cache/expert；Ch49 bit-tier1852–1860恢复完整量化target，不是selectiveapprox precision/missskipping。Ch54只管availability/reuse，不重复quantizer推导。 | tiering旁：“快层保完整lowbitbase，只为重要channel/token从慢层取refinement，提前选/延后补偿与跨步cache扩大重叠窗口。Miss可本步保base、后台加载给后步，因而质量随availability变化，不是exact fullweightoffload；base/refinement版本索引、cachebudget、skip/wait同管，慢层总存储/拟合/额外计算仍费。” |
| 08376 | PRE — MODEL-LONG-CONTEXT, Ch22 GDN760–779、rank882–887、outputobservation934–948未按实际functional sensitivity分erase/write/readout容量并与FFN竞争同budget。 | gateddelta后：“逐channel控制不要求各gate同rank，可测write/erase扰动对state和输出的敏感度，给低敏感gate较低rank，并在readout重加权不同衰减row。省下参数可给FFN，但须同总参数/训练预算和单组件控制归因；stationary分析不授无限记忆，chunkdecay数值与kernel另验。” |
| 08403 | PRE — MODEL-SAMPLING, Ch20 ParallelSampling454ff/提前评价前缀568–582目前筛选未完成候选，不是固定answerbudget下的局部suffixrepair与anchor多样性分配。 | 前缀筛选与最终选择之间：“少量完整draft可按疑似首错重采该step/suffix再投票，定位分数不是真值。须同时比较random/middle/final-step复用和全轨SC，分开prefixreuse节省与定位增量；anchor少/suffix多时定位更重要，也更易锁住错误prefix，评分/缓存费仍计入。” |

以上15条PRE、3条具体NC与3条Only只是可供独立验收的建议，不强制转成15次整合。采用域最需防过界：07605不能写capacity永不重要；08362 exactness仅相对具名吸收mask CTMC；08363 missskip是有损precisionavailability，不可移植成完整权重不等待保证。未改任何Books/Report/State。

## Delegated extension: first ready primary reviews

Exact identities/full abstracts: [extension14](SYS_AB_EXTENSION14.md). Direct official Nov06 listing matches: [date record](SYS_EXTENSION_DATES.md). Root supplied independent full-abstract admission before delegation; these are necessary evidence reviews, not expanded discovery. Bounded primary core: [MM1](SYS_MM_CORE_1.md), [MM2](SYS_MM_CORE_2.md), [extra6](SYS_EXTRA_CORE_3.md); affected claims: [targeted](SYS_EXTENSION_TARGETED.md). Scores below refer only to the actual new proposition, not the reputation of JEPA/robotics/ODE methods.

### [2611.06993v1 JPTA](https://arxiv.org/html/2611.06993v1) — standard complete, 5 (2+1+2)

Positions: §3.1–3.5, §4/Tables1–7, robustness/negative-adaptation discussion. Frozen CLIP image/text encoders and fixed label universe; unlabeled batch zero-shot predictions estimate classprior and soft image prototypes, then trust-controlled transported textanchors interpolate toward image-side evidence before assignment/statistic updates. This is batch-conditioned semantic-reference estimation, not unrestricted online weight training or observed labels. Low effective-class coverage can make an all-class prior misleading, but self-estimated batchreliability is not a correctness oracle.

Evaluation uses the same ViT-B/16 features/prompts/batch-generation protocol as TransCLIP/StatA across ImageNet+ten transfer sets, varying batchsize/activeclasscoverage and online streams; extraOpenCLIP/SigLIP checks remain distinctbackbones. Diagnostics separately inspect anchor drift, absent-classmass and active support. Maintext's broad “consistently” wording is narrowed by its own negative-adaptation cases and hyperparameter perturbation cost; accuracy improvements do not prove arbitrary-priors safety or no adaptation overhead. Minimal proposition: semantic anchors need not be either immutable or freely drifting; reliability-conditioned shrinkage is a measurable alternative under sparse/shifted unlabeled batches. Likely MULTIMODAL-REPRESENTATION (Ch23). No full new adaptation recipe/production guarantee proposed.

### [2611.08156v1 La-JEPA](https://arxiv.org/html/2611.08156v1) — standard plus affected evaluator-input deep check complete, 6 (2+2+2)

Positions: §3, §4.1–4.3, §5.1–5.4/Tables1–5, §5.2 instruction issue, §6. Policy WorldDiT/ActionDiT trains from scratch in frozen pretrained V-JEPA2.1 ViT-L feature space, with frozen FLAN-T5-large language conditioning; noembodiedPT means no extra robot pretraining, **not no pretrained knowledge**. Futurefeatures plus actions are training objectives; inference computes/caches observed-conditionK/V and runs onlyActionDiT. Trainable0.10/0.34/1.14B differs from deployed0.74/0.98/1.78B including frozen encoders. Feature-space/future-prediction, motionencoding, dropout and LoRA are distinct controlled blocks, not one isolated causal explanation for all recipe gains. Larger size is not monotonically better on RoboTwin.

Affected correction: §5.2 reports official LIBERO-Plus evaluator appends perturbation parameters to8,493/10,030 variant instructions. Paper compares released versus corrected original in-distribution instructions and re-evaluates available policies; Flex-π's BDDL substitution still paraphrases training instructions and is a third input population, not the same fix. Correcting changes Fast-WAM+19.3pp,LeapBot-WA+8.1,Cosmos+4.1,La-JEPA+3.9…6.3, showing apparent visualrobustness was confounded by languageinput. This is an author-diagnosed evaluator issue, not an independently audited official code erratum here. Do not mix leaderboards across instruction versions. ClosestJEPA-WAM RoboTwin comparison uses20-tasksubset while La-JEPA trains50; paper's extrapolation does not equal matchedtrainingdata proof. Four real tasks on one setup do not establish broadpi0.5 parity; strongestembodiedPT methods still win randomizedscenes. Minimal proposition: control-oriented policy capacity/latenttargets can be separated from generation-oriented pretrainedbackbones, but comparative robustness must freeze instruction artifacts and supervision budgets. Likely MULTIMODAL-EMBODIED-VLA; evaluator-input provenance also relates to PLATFORM-EVALUATION-SYSTEM. No code/robot reproduction claimed.

### [2611.08236v1 SSoG ODE-ViT](https://arxiv.org/html/2611.08236v1) — standard complete, 5 (2+1+2)

Positions: §2.1–2.3/Propositions1–2, §3.1–3.4/Tables1–2, §4discussion. The spatial operator itself is credited to priorPisoni2026; this paper adds theoretical analysis and weight-shared/continuous-depth use. Values mix through fixed-parameter anisotropic Gaussian atoms factorized alongx/y; there are noQ/K similarity projections, and class-token globalaggregation is separate. Fixed kernels are globallyLipschitz as a tokenvalue map; content-steered kernels retain only bounded-set guarantees. This mathematical existence/uniqueness condition does not establish low numericalerror, learnedquality or arbitrary input-dependentattention guarantees.

CIFAR100,patch16,500epochs,matcheddepth/recipe and widths compare discrete/looped/continuous blocks; continuous inference uses explicitEuler with statedNFE.1024²throughput/peakmemory is resolution scaling at matchedbatch, notfoundationmodelserving or trainingaccuracy at1024. OnImageNet1k,D768,loopedSSoG73.37 is belowdense73.72, contradicting universal dominance; continuouscoreTable2 says64.02vs63.04(+0.98), while discussion says+0.30, an internal margin inconsistency that need not be resolved to adopt only the qualitative branch. The spatialfactorization restrictscontentdependence; atomcount gains saturate and richer steering can hurt. Minimal proposition: a bounded geometric tokenmixer can trade contentadaptivity for factorized cost and a cleanerODE well-posedness condition; no generalViTreplacement/“allsettingsbetter” claim. Likely MODEL-SELF-ATTENTION (Ch14), not a new modality owner.

### [2611.07551v1 PreSTP](https://arxiv.org/pdf/2611.07551v1) — standard complete via PDF fallback, 6 (2+2+2)

HTML404; webPDF extractor rejects15MBsize, so nativePDFKit read-only in-memory extraction recovered necessaryPDFpp3–9 (§3/Algorithm1,§4/Tables1–3). PDF has19pages; targeted hardware/precision term search found noGPU/A100/H100/BF16/hardware disclosure, so do not supply timinghardware/precision. No video/pixel audit claimed. Early clean estimate predicts cross-frame staticmask; adjacent clean estimates freeze convergedactive tokens, masksOR, skipped output/KV retains lastcomputed values. Densefirstframe warmup and periodicdense probing reanchor; maskreuse is gated by static-tokenratio, not proof of futureinvariance. One-stepmodels only exploitcrossframebranch, not nonexistentcrossstepredundancy.

CausVid/SelfForcing/AnyFlow/LongLive shareWan2.1-1.3B,832×480,usually4steps,chunk3;5s/81frames uses946VBenchprompts×5seeds,30sVBenchLong.5s diffusionlatency1.52–3.20×,but denseVBenchdrops0.06/0.07/0.24points remain; one-stepgains1.10–1.22×.LPIPS/PSNR/SSIMcompare **dense outputs**, notgroundtruth. Longvideo color-saturationdrift is a proxy, not perpetualtemporalcorrectness;30sLateLPIPS is lessinformative when denseitselfdrifts. AnyFlow3.20× depends on its historicalframe reencoding. Minimalproposition: few-step generation may still contain token-level cross-frame reuse when step-levelcaching fails, butstale restoredtokenstate/reanchor/probingcost change the trajectory. Likely MULTIMODAL-GENERATIVE-PARADIGMS.

### [2611.08449v1 VFlash](https://arxiv.org/html/2611.08449v1) — standard complete, 6 (2+2+2)

Positions: §2.1–2.5/Eq2–6,§3/Tables2–5. Five-layerdrafter predicts a whole coordinateprimitive with type/length-dependent layout; fixed-width coordinatepositions also support textdigits. Training usesannotatedprimitives, **not** target-tokenimitation; schema/box spatial-confidenceguard accepts directprimitive, targetpassupdatescache/extractsactionfeatures. Text/subtask plans retain verifiedspeculation. This explicitlychanges the outputlaw/qualityobjective, not losslesstokenpreservation.

Mosttests customizedQwen3-4B+MoonViT;frozenARtarget andsame-taskdata trainonlydrafter aftertasktargetfit; MolmoMotionusesreleasedfrozenARmodel. BoxfallbackmatchesmeanF1 and2.6–2.8×BPS,butIoU.95worsens; withoutfallback Dense200meanF1drops≈20points. DensemotionWorldTrackFDE+15%worse/PWT7–12%lower qualify broad“consistentlyimproves”wording.25×is preliminarysingle-rolloutgeneration, notmulti-runwhole-control-loopclaim. Thor36→84tokendrivingprimitive72–78ms is localdecodermeasurement;physicalexecution still separate. Minimalproposition: structuredprimitive jointprediction can optimize spatialerror ratherthan ARtokenequality, but schema-valid≠accurate/safe and taskguard/fallbackmustownacceptance. Likely MULTIMODAL-EMBODIED-VLA; Ch48exactspeculationmustnotinheritthisdirectacceptbranch.

### [2611.07441v1 Sparse action-chunk negative result](https://arxiv.org/html/2611.07441v1) — affected negative-domain review complete, 5 (2+1+2)

Positions: §II-A–C,§III-A/B/TablesI–II,§IV. Drakepick_and_place_box only; commonResNet18/poseencoder,99usableepisodes/4,203keyframes,fixedtrain/validsplit. BCsingleH1,DDPMsingle,chunkDDPMH16/K8,chunkBCH8; seededcheckpointschangeinit/batchorder. Per-stepK1 replan for chunk-trainedBCstillfails, partiallylocatingfailure in multi-steptarget/training notjustopen-loop execution. Itdoesnotisolateeveryarchitectural/trainingdifference ordisproveactionchunkinginrichdata.

Fiveof200scenes succeedbeforepolicyacts; genuineevaluationuses195nontrivialscenes. Threechunkedcheckpoints/fourreplications total780genuinefailures; do notpoolthem as780independenttrainingtrials. Single-stepcheckpoint2.6–11.8% withsimilarvalidationMSE showsone-stepregressionlossdoesnotpredictclosedloopsuccess.8shards disjointindex-derivedseedssimulateone200rolloutrun;4.36L4GPUh/37.7min/$3.49 binds quoted$0.80/L4h pricing, notcurrentprocurement. Minimalproposition: separatechunkpredictionfromchunkexecutionwithK1control and auditpre-actionsuccessbeforeattributingclosed-loopbenefits. Likely MULTIMODAL-EMBODIED-VLA, notnewgenericbenchmarkowner.

### [2611.08425v1 VLA-Tug](https://arxiv.org/html/2611.08425v1) — standard complete with calibration scope check, 6 (2+2+2)

Positions: §3,§4.1–4.2/Eq2–6,§5,§6.1–6.5. FrozenVLAmodalitypooledembeddings→256-unitLSTM→failure/mode/CLIPsemanticheads. Pre-onsetsegment supervision aims toalarm **before annotatedfailure**,unlike whole-episodefailurelabeling. Failureonset/modes aredatasetlabels,notphysicaltruth. Learn-then-Testselectsthresholds jointlycontrollingFPR≤α andearlyTPR≥β withprobability≥1−δ overacceptedthresholdset; standardcalibration/seenheldout exchangeability is required. PPVboundπβ/(πβ+(1−π)α) additionallyneedsfailureprevalenceπ; scoreitselfisnotcalibratedprobabilityofcatastrophe.

π0.5/GR00TN1.7 onLIBERO/Occ/X andrealrollouts;separatetrain/validation/calibration/seenholdout/unseentasks;newtask/signature/skillareincreasingshifts. “validinup-to86%unseenruns”isempiricalrobustness, **not a distribution-free OOD bound**,andremainingrunsviolateit.3,180annotatedepisodes/tenmodes;steeringisproof-of-concept,notcertifiedsafetyorautonomouspermission. Minimalproposition: evaluatefailuremonitorsrelativetoonsetandjointfalsealarm/earlymisscriteria,thenmeasurecalibrationdriftandinterventioncostseparately. Likely MULTIMODAL-EMBODIED-VLA; riskcalibrationnotasubstituteforindependentcontrol/safetyenvelope.

### [2611.07286v1 Code representations](https://arxiv.org/html/2611.07286v1) — standard complete, 6 (2+2+2)

Positions: §III/TableI,§IV/TableII,§V/TablesIII–VI,§VI. Fiveon-demandMCPmaps(AST/callgraph/deps/docs/hybrid) exposequeryabstractionswithcomparableentrypoints. ClaudeCode+Haiku4.5,controlledsametaskIDs:LinuxFLBench152,SWEPro253,SWT161,Sec166,oneattempt/workflow. Mapschangeavailablecontent **and usage steering/map-firsthook**,so effectsare notpuredata-structurecausality. Construction/localcompute,clone/Docker/grading/humancosts omitted fromtokenproxy.

Localizationrecall@10.757–.829vs.717 and25–39%fewertokens coexist with **higherwalltime**;SWEresolution44.3–50.6vs49.0 mostlynearbaseline;allSecmapsaddlatency;testgenerationalladdtokens/time. Closeone-shotranksnotrobustmulti-seedordering. Directtrajectoryevidence shows trivialnamedfilecanmakemaploop27.7×tokenoverhead. Minimalproposition: representationtools helpwhenlocalizationdominates,butcannotbecreditedwithpatch/testreasoningquality,andtokensavingsneedwalltime+mapconstructionaccounting. Likely AGENT-TOOL-CALLING or AGENT-CONTEXT pendingwriterownerchoice;notMCPprotocolresearch.

### [2611.07372v1 EnvOpt](https://arxiv.org/html/2611.07372v1) — standard complete, 6 (2+2+2)

Positions: §2/Algorithm1,§3,§4.1–4.2. Researchagenteditsstationaryinformationrepresentation(files,indices,SQLite,toolendpoints/cheatsheets)forfixedtargetmodel+harness;costreductionscomeafterofflineenvironmentpreparation,notmodelweightlearning. InformationIisintendedfixed,notformallyprovenpreservedbyarbitraryedits. Train-stepresearchagentgetsnoverifiers andusesproxies/answerconsistency; **separatevalidationhasverifiers**,stopping/revertingoncostincreaseorpass-ratedecline. “grader-free”thereforedoesnotmeanqualityacceptancewithoutgrading.

AutomationBench600split200test/96val/resttrain,20tasks/step,fivesteps;ClaudeOpus4.8research+Haiku4.5target;fourotherworkspace/data/codebenchmarksandmodel/harnesstransferreported.72.7%cost/14.3pppassgainisthisofflineoptimizedenvironment;notarbitraryworkspacesorfreepreprocessing. §4rejectedsplitterbug(semicoloninsidequotedSQL)persistsseveraloptimizationsteps,showingrepresentationoptimizationcan silentlychangecontent/semanticsandinflatecost. Minimalproposition: stationaryenvironmentrepresentationisanindependentoptimizationaxis,butmustversionderivatives,preserveauthoritativecontent,andvalidatequality/costincludingofflinepreparation. Likely AGENT-CONTEXT;not“selfmodificationwithoutchecks”.

### [2611.08219v1 Agent-R2](https://arxiv.org/html/2611.08219v1) — standard complete, 6 (2+2+2)

Positions: §2,§3.1–3.2,§4.1–4.4/Tables1–4. Occupationalseeds+realwebworkflowevidence→retrievedauthenticattachments→sandboxinstruction/rubric/referenceconstruction;referencefilesarecheckedagainstfine-grainedrubrics,unreasonablecriteriarevised,reasonablefailuresgetoneexpertrepair. Authenticinputsarenotanauthorityforthecorrectnessofsyntheticrubrics/references. Solverattachmentsversusevaluator-onlyreferencesareseparate;renderedpages/spreadsheettablesretainoriginalfiles.

10kcorpussegments→4ktasks(mean2.51attachments/15.3rubricitems),3kSFT+disjoint1kRL;Qwen3-4BexpertSFT thenrubricRL. GDPval51.0vs48.0for235B andOfficeQA14.8vs13.8aredefinedharness/evaluatorresults,notgeneralprofessionalcapability;somebaselineswin. GDPvalPass@kallowstokattemptsandgradesfirstattemptwithdeliverable,notstandardbestofksemantic-successoracle. Text-onlysolverview_imagemayuseauxiliaryvisionpolicy,so“4B”isnottheentiretoolchaincapacity/cost. AblationwithoutRLrubric49.5vs51.0helpsseparatefine-grainedrewardincrement,butpipelinecomponents/teacherscostremain. Minimalproposition: groundtrainingtasksinrealfiledependenciesandgradeactualartifact/rubricrequirementsratherthanplausiblefinaltext;keepteacher/judge/toolprivilegeprovenance. Likely TRAIN-DATA.

### [2611.07542v1 FlashOffloading](https://arxiv.org/html/2611.07542v1) — standard complete with exact SLO-row check, 6 (2+2+2)

Positions: §3–5/Eq7ff,§6.1–6.4/Table1,§7. HostDRAMownsfullKVhistory;prefillfourlayerbuffersretainfirstlayer+rotate3,pipelineH2D/compute/D2H;decodekeepsnativeDSAindex/hotcache/newtails/residencymap. Misslookupfoldsintonativesparseindexertopk;MTP3fourwaysmissunionprotectsselectedslots;CopySFAoverlapshit-tilecomputeandexactmissloads. “lossless”onlyrelative tothenativemodel-selectedattention set,notdenseattentionorallmodelarchitecture;index/mapmetadata stillscaleT.

GLM5.2W4A8C16,MTP3,modifiedvLLM/vLLMAscend0.30;1P1D64diesAscend910C,fourservers. Bursts64k…1Minput/1or8192output,90%prefixhit;P99TE2E/TTFTbut **averageTPOT**,notP99TPOTSLO.128k/8192/B96rowP+Doutput3692vs1928tok/s=1.915× atavgTPOT26ms;64krow30.2msand1M34.1ms exceedstrict30ms despite“≈30msacceptable”discussion. Thusnotallrowsmeet30ms. OffloadenableslargerbatchbutTPOTdegrades42–79%;phasebufferssaveKVs whileactivationallocationgrows. Coldfill,H2Hhandoff,imbalance/syncwait andhostbandwidthremaincosts;discussion'slessHBM/minimalcapabilitylossclaimsarenotuniversallyproven. Minimalproposition: host-backednative-sparseKVcanseparatehistorycapacityfromphaseworkingset,butonlyafterexactselection/readinessandcache-managementcostcloseundermeasuredSLO. Likely INFER-KV-CACHE.

### [2611.07707v1 CAMP](https://arxiv.org/html/2611.07707v1) — standard complete, 6 (2+2+2)

Positions: §3.1–3.3,§4.1–4.3/Figures5–6,§5–6/Figure7. OfflineconflictmatrixcapturesMVMtemporalproximityunderbatch/context/attention-placement/expertdistribution;placementchoosesverticaltiersversusplanarleaves/TPandrefineswithprofilingsimulationfeedback. ItcanintentionallyslowanindividualMVMtoincreasebatchparallelismandwholeworkloadthroughput;accumulationgroupconstraintsremainphysicalmappingconstraints.

Resultsare **system-levelsimulation**,notfabricated3D-IMCmeasurements:512²tiles/320tiers,1024tiles,100nsassumedMVM,64leafgroups/4leaves/4channels;Llama8/70B,Qwen72B,Mixtral8×7B,batch1…16,attentionunitseparatefromstaticMVM. DenseB1hasnobatchparallelismandCAMPmatchesTP-maxbaseline;largerbatchupto2×MVM/1.74×modelede2eisconditionalonruntimecontext. Full-computerooflineallowscost-freeremappingunrealisticforNVMwrite/endurance,notachievablealgorithm. Noaccuracy/noise/reliability/tailSLOcertification. Minimalproposition: staticweightplacementmustmodelwhichMVMsactuallycompete/concurunderinferencecontext,notmaximizelocalparallelismindependently. Likely INFER-TENSORRT-LLM executionplan;notgenericGPUkernelclaim.

### [2611.07631v1 MEMOIR](https://arxiv.org/html/2611.07631v1) — standard complete, 6 (2+2+2)

Positions: §3.1–3.5,§4.1–4.4/Tables3–6,§5. Closed-formpost-querysupportcredit+UCB-stylelow-exposureexplorationrevisesretrievalpriority;periodicsleepMERGEgatescheckevidenceanswerabilitybeforetransferringcredit/exposure,archivesoriginalsforrollback. SUPERSEDEretirestemporallystalesupportwithprovenance/discountedcredit;DIGESTadditivesynthesisisevaluatedseparately. Judge“certificate”isanempiricalgate,notsemanticpreservationproof.

LoCoMo1905deduplicatedquestions/tendialoguestores,retrieve/evaluate **before** feedbackupdate,nostateresetbetweenqueries;LongMemEvalS500onequerystoresmeasurescoldstartandcannotdemonstraterepeatedfeedbackbenefit. Fullstack+11.92ppRecall@5versuscosineincludesotherretrievalcomponents; deployableconfidencefeedbackadds1.50ppversusoracle1.84overall/8.05multihop. Primarybootstrapusesstores,notallquestionsasindependent. Merge58.82→59.08text-groundedRecall,active-store−1.42%;0/100independentmodel-familyauditlossesstillupper95%ClopperPearson2.95%,andarchivedoriginalsmeanactivereduction≠totalstoragegain. Confidentlywrongself-feedbackcanreinforceirrelevance;lexicalattributionmissesparaphrases/numberfacts,CFcosthigher. Minimalproposition: retrievalcreditshouldfollowevidencepreservationacrosscompression,andfeedback/explorationmustnotreplaceprovenanceorqualitygates. Likely AGENT-MEMORY.

### [2611.08341v1 LAQ/two-end memory fidelity](https://arxiv.org/html/2611.08341v1) — standard complete, 6 (2+2+2)

Positions: §III-B–E/Theorem1/Corollary1,§IV,§V–VIII/TablesI–II. Chance-correctedk-neighborhoodprofilegiveslocalL(k10)andglobalG(k≈.3… .5N). Near/farcross-pairrankviolationsboundprofilelosswithfactorN/sqrt(k(N−k)),≈2…2.18atGband;thisdeterministicrankstatementdoesnotprovewhichsemanticmemoriesshouldbedeleted. Gaussian-relative-distance-noisemodelseparatelypredictsviolationsunderdistributionassumptions;TitanV2underprediction25–31%isretained,notuniversallaw.

LAQkeepsOPQrotation/bytes/searchandtrainscodebookswithfar-gaprankinghinge+normalizedreconstruction,monitor-setcheckpointselection. MatchedbytesFinQA/LoCoMo/MultiDoc/FinDER/encoder/splits;mainTableIIhas40heldoutruns,while52includesobjectiveablation/expandedruns,not52independentmemorypopulations. Ggain.005… .017typical,Titan.032… .038;Lcanfall≤.0023in6/40. RescoringnearestbinarycandidatesraisesretrievalLbutcannotrepairunchangedstoredcodeG/theme/deletionagreement. Millionpassagestestuses20kquerysubset/820evidencerecallqueries,recallwithin.008OPQ;training175sonone48GBGPUdoesnotmakepipelinefree. Minimalproposition: nearest-neighborretrievalfidelityalonecannotcertifycompressedrepresentationsforglobalgrouping/deletion;matchencodingobjective/evaluationtothedownstreamoperation. Likely AGENT-RAG representation/indexowner,AGENT-MEMORYconsumeslifecycleconsequences.

## Additional 10-title backstop: calibrated full-abstract decisions

完整题摘与当前唯一 v1 历史见 [原件摘录](SYS_AB_ADDITIONAL10.md)，公开日精确匹配见 [Nov06 官方列表](SYS_EXTENSION_DATES.md)。Root 已实际独读十篇完整摘要，确认 8 P / 2 N，8 项均按 2+1+2=5 标准必要审阅。这里不因预期 Books PRE 数量改变准入。

| ID | 完整题摘判断与约束→增量→改变的选择 |
| --- | --- |
| 07689 MCPHallu | P5：只看任务成功掩盖不可达目标等失败→构造结构诱发的四类风险并发现模型排名反转→评估 Agent 不能只按整体完成均值。 |
| 07778 Intrusion Pathway | P5：无答案竞争的无关上下文仍干扰输出→定位特定 attention 组件路径，并区分 matched-clean oracle 与可部署 knockout→不能把所有干扰归为相关证据竞争或把 oracle 当部署方法。 |
| 07825 Generate-then-Rank | N：SFT 后用完整输出偏好排序，在 EAI 上胜常规 baseline；摘要未说明超出既有 generate-then-rank / preference learning 的新机制或成立边界，不能仅凭任务形式与模型组合准入。无评分，不扩正文。 |
| 07891 Bigger Becomes Brittle | P5：输出退步混合损伤与内部补偿→对同量 retrieval-head damage 分解补偿并跨规模比较→小模型的压缩容错不能直接外推大模型。 |
| 07948 Circe | P5：只看输出或合并 hidden 更新难辨组件作用→新增 attention 引发 FFN 变化的方向一致性信号→检验其是否提供独立于 likelihood / geometry 的可靠性信息；摘要潜在增量清楚，可信度由必要对照审阅。 |
| 08039 HITCH | P5：VLM 身体接口与跨任务身体知识耦合→像素点到 3D 测量、whole-body tracker 的统一命令接口及五任务教师轨迹训练→控制器接口准确性和策略迁移需分别评价。 |
| 08373 SLA | P5：空间监督仅在任务适配阶段加入且数据几何标注不齐→特征依赖跨层监督门与可用深度/标定的训练期 teacher→考察能否在异质 robot 预训练中学习可迁移空间表示，而非仅加辅助 loss 后报更高分。 |
| 08390 SCALE | P5：latent 通信不处理异质时限/带宽→跨消息 token 匹配复用与语义收益 profile 联合调度→消息数量与每条 token 预算需共同决策。 |
| 08428 Meta Access | N：主要给访问等级、permissioned prototype 与 control-plane 倡议，未新增可核的状态访问/执行/验证机制；通用权限与可逆操作原则不足以凭新术语准入。无评分，不扩正文。 |
| 08483 SwarmEvolve | P5，root 明确窄域校准：仅核 latent population 的 KV 交换、hidden-distance novelty 筛选和执行/预算边界；不采用数学发现/科学计算应用或榜单成绩，不把 Agent 节点用于重引暂缓的 AI for Science。 |

本节之后 8 项必要 Source 属于独立普通待办，完成一项即补证据；在实际落笔前不冒称已完成。范围不再新增发现。

## Additional 8 P：标准必要 Source 已完成

本节关闭前述 8 项的普通必要 Source 待办，不表示 Books 已获准。必要 main text、对照、费用和边界见 [core 1](SYS_NEW8_CORE_1.md)、[core 2](SYS_NEW8_CORE_2.md)、[定点核验](SYS_NEW8_TARGETED.md)。均为 2+1+2=5；仅采用下列窄命题，没有因为可映射 owner 扩大贡献。公开日与唯一 v1 沿用本日已核的官方精确身份，不用提交日替代。未运行代码或复现试验。

### [2611.07689v1 MCPHallu](https://arxiv.org/html/2611.07689v1) — standard complete

§3–6：358 tasks / 36 live MCP servers、Docker reset、14 models / 5,012 trajectories，统一 ReAct 128k / 20 tool-call budget。四类结构触发（约束冲突、不可达目标、工具误用、上下文遗忘）与 claim/dependency/outcome 分开判；正确报告工具错误或不可达本身不算 hallucination。Ordered claim graph、早停与 subtype 混淆控制比单一最终完成率更细，但 primary GPT-4o judge 仍须交叉 judge / 人工参照，不能作为语义真值。

总体 hallucination .642 / pass 47.8%，不可达子集 .458 / 23.2%；条件改变出现排名反转，跨模型相关 r≈−.12 仅是有限 14-model 观测。4+ tools 的不可达任务零成功不证明增加工具调用因果导致幻觉。最小命题：任务可达性与结构诱因应作为 Agent 评价分层，不能用整体成功均值代替失败陈述资格；无所有 MCP 系统安全保证。Likely PLATFORM-EVALUATION-SYSTEM，工具协议不是新 owner。

### [2611.07778v1 Intrusion Pathway](https://arxiv.org/html/2611.07778v1) — standard complete

§2–5 / limitations：五 base models 做回路分析，主组四个 7B 量级 English GSM-DC/GSM-IC/Hotpot/PubMedQA，paired clean / irrelevant-prefix discovery 后冻结 head set、再 heldout 核。干扰不只经直接读无关 prefix；较弱的非 prefix writes 也被相关 heads 放大。正确 subject enrichment 仍在，不能据此断言其后输出免于 intrusion。

Matched-clean activation patch 的 97.6% drop recovery 需要 clean oracle，仅是诊断；约 10 heads / 1% 的 knockout 恢复约 56.9%，无需 clean inference 但依赖内部 head 选择和位置 mask。Useful-context 副作用需另验，不能将固定无关 prefix 标签替成通用 relevance oracle。最小命题：无答案竞争的上下文也可沿分布式路径影响后续计算，定位／oracle 修复与可部署干预必须分责；无跨 MoE、语言或对抗 guarantee。Likely MODEL-SELF-ATTENTION，亦可由 context owner 消费边界。

### [2611.07891v1 Bigger Becomes Brittle](https://arxiv.org/html/2611.07891v1) — standard complete

§2–3 / limits：同数据次序的 Pythia .41–12B 为主，IOI discovery 1,000 / heldout 2,000，损伤、copy-suppression 与 backup selection 固定。输出损失不是原始部件损伤：D−H=R+B+N，其中 R 是 suppression release、B 是其余网络补偿、N 是最终 normalization accounting，不是第三组补偿部件。按同一 direct deficit 对比，所测大模型的修复比例较低，不可按同 head 数冒充同损伤。

4-bit per-channel 仅针对选定 heads 的 QDQ 后 FP32 inference，并故意用差校准；不是真实部署 kernel 或最优 quantizer。IOI、retrieval heads 和有限模型族不证明所有大模型普遍更难压缩。最小命题：部件敏感度与剩余网络补偿是两个可变条件，小模型的压缩容忍不能直接外推规模；训练因果解释仍是假说。Likely MODEL-SELF-ATTENTION 或压缩 owner，最终采用命题唯一 owner 由独核确定。

### [2611.07948v1 Circe](https://arxiv.org/html/2611.07948v1) — standard complete

§3–4：同一 incoming state h 上比较 FFN(h+a)−FFN(h)，以较早 attention update 与较晚增量的方向一致性构成 CIC；这不是全轨迹 attention ablation。融合 representation geometry 与 likelihood，五模型 / 六 benchmarks。每 benchmark 固定 1:4 dev/test，正确性标签用于 domain-specific 两 fusion weights 选择，五模型共享；“training-free”只是不更新参数，不是免 label / selection。

独立分量与融合对照支持有限 ranking 增量，但 AUROC 不是概率校准或批准动作的权限。知识域更偏 CIC，其他域 geometry 更重，不能统一归因 interaction。GSM8K / Llama3-8B 额外 .67s / response≈base inference 的 18%，重构总时 4.36s；不是零额外 forward 或通用 latency。最小命题：局部组件交互可作为附加可靠性 signal，但须标定融合、分离输出置信和内部几何、核额外计算，不等正确性证明。Likely PLATFORM-EVALUATION-SYSTEM。

### [2611.08039v1 HITCH](https://arxiv.org/html/2611.08039v1) — standard complete

§III-A–D / IV：Qwen3.8-27B、Unitree G1；接口把图像点经 depth 测成 3D，再给 whole-body planner / HEFT 50Hz tracker，回传实际身体状态与新视图。五类 base-task teachers 用同一接口，位置须来自自身测量，precomputed reachability map 只依赖机器人身体；不能利用 agent 看不见的 simulator object poses。用成功轨迹行为蒸馏，teacher 是人工／LLM 编写且只保成功，预算不免费。

SIMPLE 6 tasks×30 episodes / HumanoidArena 4×20，仅可支持的任务；zero target trajectories 的 51% / 42.5% 与 5-shot SIMPLE 95% 不等开放任务成功。实机只 box-carry / walk，非全套 humanoid 控制验收。主要 episode time 是运动／camera settle，决策约五分之一，不能以 VLM latency 解释全部瓶颈。最小命题：共享身体接口与 observation-consistent teacher 可分离 motor execution 和跨任务身体知识，但 interface observability、执行回执与任务覆盖仍须单验。Likely MULTIMODAL-EMBODIED-VLA。

### [2611.08373v1 SLA](https://arxiv.org/html/2611.08373v1) — standard complete

§3.2 / §4.1–4.4：在 pretrained π0.5 的 continual/post-training 期间，用冻结 OmniVGGT 的 RGB / available depth / camera calibration features 监督 current-view visual tokens；feature-dependent token/channel gates 汇合多层，state-token dropout 抑制 proprioception shortcut。Teacher／alignment / gates 是训练支路，部署移除，非完全不需额外数据／算力。Memory frames 不进 geometry teacher。

RoboTwin 50 tasks、RoboCasa 24 tasks / 3 seeds、LIBERO-Plus 10,030 和受限真实多 embodiment。Adaptive layer fusion 比 best fixed layer Clean2Random +5pp；25% state dropout 的 79.2% 对无 dropout 38.1% 是该共同起点消融，过大 dropout 反而退。RGB-only teacher 相对无 alignment 有收益，calibration 再 +3.2pp，不能把所有收益归 depth。未见本 core 对 La-JEPA 所述 LIBERO instruction bug 的对应输入版本核验，不跨两个 leaderboard 混报。最小命题：geometry supervision 与 shortcut-control 可放在训练支路，部署几何输入成本消失不等教师信息成本消失；需 freeze perturbation/input provenance。Likely MULTIMODAL-EMBODIED-VLA。

### [2611.08390v1 SCALE](https://arxiv.org/html/2611.08390v1) — standard complete

§3–5 / limits：以 receiver 已 ACK 的 latent state 为复用基准，不是 blind last-sent cache；新 token 与 reusable token 有 K-dependent utility/byte profile，在 firm deadline 后 utility 清零，joint token/message scheduler 按当前 rate 选发送。接收端以所选新 token 和已确认旧 state 重建，ACK 协调身份。余量不足、突变导致低复用时仍会 infeasible，不能由 profile 当语义安全证书。

CooperScene / OPV2V 的 detection / forecasting / segmentation 与 LIBERO SmolVLA 都有任务 deadline；后者预算扣 100ms inference / 10ms return，物理 spider case 1/2 Mbps 是局部网络场景。不同任务 100/200ms deadline 不混成同一 SLO。最小命题：边缘协作应优化“deadline 前到达的新信息”，并以确认 state 管复用；省字节与端到端任务净效用须共同核。Likely MULTIMODAL-EMBODIED-VLA 或 AGENT-MULTI-AGENT，最终不双写。

### [2611.08483v1 SwarmEvolve — execution slice only](https://arxiv.org/html/2611.08483v1) — standard complete

§2–3 / §4 key ablation and limits：latent reasoning 基元借 LatentMAS；10 swarms×45 agents，每 agent 40 latent steps，同 checkpoint 一 batch，相同 parent program 共享一份 paged-attention prefix KV，不是独立证据源。Novelty filter 对 40-step mean hidden states 居中归一，保最邻中心 seed，再 greedy farthest-point 留 30 / 丢 15；hidden-distance 不证明语义／策略多样性。

Summarizer 拼 problem / kept-agent / parent / instruction KV；agent keys 按新 block offset 做 RoPE 旋转，values 不变。这仅修位置，不把原有独立计算追溯变为联合条件化。CPU deterministic evaluator 的 archive score 不为数学／科学发现应用结论背书：本日只采执行机制，不采其领域成果。45×40×layer KV／prefill／筛选／summarizer 与评价预算仍在，共享 prefix 不等全部缓存共享或恒定成本。最小命题：多 latent branch 的 state exchange 必须声明 cache identity／位置、筛选标准和共享／独立性，不能由 agent 数或 latent novelty 推可靠性。Likely AGENT-MULTI-AGENT。

## TRAINING 原 22：独立证据与 Books 复核（SYSTEM reviewer）

本 reviewer 不是 TRAINING Source 作者，也不是 Report / Books 作者。本节实际读 TRAINING 的原 22 条完整来源记录、作者逐项 Books 对照与六份 PRE；复用其已读 main-text / key-eval / cost / limits 证据，不把标准 5–6 分重新升级成整 Methods/附录审计。对拟新增的 06984 / 07783 / 07913 / 08089 / 08453 定点读 exact-v1 原件的所采机制／反侧；其余明确限定为来源记录的语义独核及实际现有 owner 承载核对。GEAR 07349 的已保存段由 root POST，不重复盖章。

已核当前 owner 具体段及相邻职责：Ch36「矩阵耦合 Optimizer」「generation-tail parallel mode」；Ch39 原子 block/ragged owner；Ch27 coverage / cluster exposure；Ch29 TopK 支撑、mixture target、teacher 可教性、mixed occupancy、多 teacher 与 OPD 费用；Ch30 LR / product geometry / weight-to-token / spectrum；Ch32 credit transport、conditional density 与 clipping；Ch49 group/tile execution、modal calibration、QAT clock、shared subspace；Ch72 suppression / observer；Ch77 representation / readback budget；Ch82 joint advantage / finite-sample certificate。相邻章节职责开篇核过 Ch20/22、28/31/33、35/37、78，既有 owner 不跨章复制。以下 NC 不声称精确新算法逐式已在书中。

| 身份 | 独立结果 | 实际已核承载／最小差额与采用上限 |
| --- | --- | --- |
| 07084 DMuon | NC，follow-up | Ch36 矩阵耦合 update + Ch39 原子 block owner 已覆盖「分片须服从矩阵更新语义」。原件 §3/4 支持 global owner / row leader，但旧 2606.27153 同项目已公开，不能再计首次发明；仅报告 HSDP/readiness/新评价。 |
| 06984 FlexFloor | PRE-F 已授唯一作者 | Ch36 generation-tail mode 段后至 EARL 前。原件 §4.1–4.3 明确 observed quorum + full expert coverage + KV admission；现段未区分本地请求完与远端 expert 依赖解除。采用这条 release 条件及 restore/sidecar 计费，不采用短训练证明收敛。 |
| 07217 TileQuant | Only | Ch49 group-scale／hardware group／tile consumer 已要求敏感度与执行粒度共验。64×64 map、IAA/GI、单 3B kernel 路径是具体备选；不造精确 tile 算法覆盖或通用 2.66×。 |
| 07241 D²-OPD | Only | Ch29 mixture target 与 KL/state 正确性边界足承载。hard radius + 方向组合的新 recipe 有贡献，但未新建长期判断；保 +15% update-only 排除 rollout。 |
| 07323 Coverage | NC | Ch27 embedding 是覆盖代理、cluster quota / random baseline / encoder cost 已明说。有限反证不支持全域 hard-example selection 失效，也不须纠正现书不存在的普遍断言。 |
| 07349 GEAR | 不重复 POST | root 已独核保存；本 reviewer 不冒另一层实际 POST。 |
| 07495 IAPO | NC / recipe Only | Ch82 已分联合策略、精确优势与 finite-sample 单调资格。二阶拟合和独立 validation 是条件实现，保 retrieval privilege / 8,000 validation episodes / train-token cost，不将 certificate 扩到任意 test。 |
| 07669 NVIB | NC | Ch72 secret substrate / observer / suppression 已覆盖抽取概率低不等知识删除，retain 另验。新增层在所测通道降抽取仅报告；安全命题 owner 是72，不是 representation。 |
| 07722 SD-OPD | Only | Ch29 base→posttrained 偏好差分、teacher direction gate 与局部几何非真值已承载长期边界；current-student/base 幅度新配方不另写。Ungated/Frozen 失败与额外 base pass 保留。 |
| 07731 O²PD | NC / recipe Only | Ch29 TopK 重归一丢总 mass、观察与微分支撑分离已承载；reset atom / 固定20% prefix 仅备选，不赋普遍可教阈值。 |
| 07775 Adapters as Data | Only | Ch30 weight-to-token / gauge / rank aggregation 不签真实 adapter 行为。单 portrait 底座 AE、mixed-rank 退步与 per-adapter leakage 限制保留，不升通用异构权重模态。 |
| 07783 PBPO | PRE-P 已授唯一作者 | Ch32 conditional density 分支后、ratio/clipping 主链前。原件 §3.1–3.3 的 shared prefix-block conditioning 与 token-local surrogate ratio/clipping 尚未明确拆开；采用这条粒度责任，不称精确 block marginal likelihood 或方差界普适。 |
| 07913 Matched readout | PRE-M 已授唯一作者 | Ch77「保存状态≠任务信息」两段后、读回预算前。原件 §3–6/limitations 支持即时预测匹配仍更新不同；补 paired future-evidence 验收，仅 Bernoulli/readout/格式有限反证，不写通用 compaction 已验证。 |
| 07932 AttnSR | NC | Ch32 detached attention/activation credit transport 已有；attention 非因果、buffer/算术/wallclock 另验，不能以位置 baseline 混杂证明纯 attention 贡献。 |
| 07959 CoRD | Only | Ch29 mixture occupancy + Ch48 指定 target 的 acceptance/residual 原理足承载。maximal coupling 的蒸馏复用与 geometric target 有增量，但不重讲新 speculation 原理；改变 state distribution 有意非 student objective 无偏。 |
| 08016 OPD dynamics | NC / diagnostic Only | Ch29 teacher 需接续 student states、preparation/FKL warmup、KL 小≠任务进步已承载。conversion/broadcast 是有限诊断组织法，不须另建术语链或将 preparation 总费用抹去。 |
| 08082 DictLLM | Only | Ch49 shared subspace / metadata / fused consumer / cluster mismatch 已有长期原则。跨 dense layers dictionary + sparse coefficients 为具体替代，参数 Pareto 不签手机／服务净速。 |
| 08089 SAE-MoE | PRE-E 已授唯一作者 | Ch21 expert frequency 诊断后、top2 例前。PDF §3.3–3.5 exact affine preactivation 分解含 bias；补相对于频率更直接的 feature 来源读法与 activated/positive-only 偏置，不授因果职责或语义真值。 |
| 08179 TOPSD | NC / recipe Only | Ch29 teacher continuation 不保 recover、prefix 可教性与监督 mask 需独立证据已覆盖；多语 likelihood/gold verification 为具体设计，缺 reference/verifier 不外推。 |
| 08216 ProQuant | NC / recipe Only | Ch49 modal-sensitive calibration 与 PTQ/QAT/逐步 fake-quant 时钟已有；self-relabel / vision-priority 的组合仅报告，ASIC+DRAM 模拟不写手机/GPU E2E。 |
| 08414 LoRA dynamics | Only | Ch30 LR公平、product vs factor谱、W vs ΔW 与行为分验已承载。fixed-completion baseline bridge / 受限 quadratic-Gaussian theorem 有证据价值，不升所有 RL 更新定律或谱平坦化普遍更好。 |
| 08453 OPD cost | PRE-C 已授唯一作者 | Ch29 多teacher/specialist链末、Self-distillation target 前。原件 §3/5/6 明确单域已得 teacher 与多域新增组合产物不是同一成本对象；补全账与产物身份，限定 vanilla top16 RKL、nominal matrix FLOPs，不否定其他 OPD。 |

五份 PRE 已直接交 nov07_daily_author，必须在实际落盘后由本 reviewer 读完整新段／两肩／本人注／diff check 才记 POST；现在不冒保存或完成。其余16项无 Books 新写；原22 Source 命题均按上述有限域通过，GEAR POST 归 root。

## TRAINING 扩展 22：独立证据／具体 Books 处置

范围严格为 MM8 + 新6 + 追加8，不新增发现。完整来源作者记录已读；标准 5 分沿用已核的必要方法／关键对照／费用／限制，不重跑附件。具体 PRE 的 primary core 已定点核：07055 §3/4.3；07604 §3.3–3.5；08308 PDF §3.3/4.1–4.2；07228 §2/3/Theorem1；07756 §3–4.6；07598 §2.3/Remark2.1/3.1–3.3。其余为完整来源记录语义独核＋当前 owner 实际论证核对，不冒全部正文/实现复现。原件均为 TRAINING 保存的 exact-v1 HTML/PDF text，日期／唯一 v1 联合证据沿用其本日官方列表；未重筛整分类或旧日报。

| 身份 | 独立结果 | 具体 owner 承载／差额，保留反侧 |
| --- | --- | --- |
| 07055 CFM | PRE 已授 writer | Ch24 平方 FM 条件均值后、参数化 guidance 前。均值在原路径下并不错误；minimum-of-K auxiliary velocity 是另一训练目标，缺的正是此目标分支与路径保证边界。K forward、code 跨步角色与覆盖指标分验，不搬通用 fidelity/coverage 解耦。 |
| 07543 OptIMerge | Only | Ch30 gauge/参数坐标与行为、factor融合的论点足承载；attention mask / conv Cayley 是 operator-specific 新配方，不是所有 LoRA 或全网函数保真。训练参数少≠墙钟少。 |
| 07604 FisherDistill | PRE 已授 writer | Ch24 learned teacher-feature discriminator（2511.08930）段后、multi-teacher few-step 前。补用均值差／ridge shared covariance 的 closed-form feature critic；Gaussian density-ratio 解释与任意 feature 实际启发式必须分开。Teacher反传、EMA/staleness/solve、统计预算均在，不称免费或普遍稳定。 |
| 07730 WM offline oracle | NC / implementation Only | Ch25 WorldMAP / 训练期未来 teacher 段实际已把想象的消费移到离线伪监督、部署移除链与全部成本分开。本 motion-anchor + preference 只是实现分支，65ms 硬件未披露、无真实sensor噪声不扩大。 |
| 07850 RoboImagine | Only | Ch25 预测质量／任务价值／真实闭环已有分责。Search-conditioned semantic judge + visual reward 是局部配方，保 visual-only 更好、独立 judge CI含0、Bridge final cohort不胜与28.15 GPUh，不能新造通用 WM 改进机制。 |
| 08128 FreeOcc | Only | Ch25 action/ego conditioning 与坐标系、辅助预测 consumer 已承载。Future ego pose 是条件而非预知；Eq11 dense blend 未证 sparse execution；27FPS 不归因跳算。 |
| 08240 FewStepRL | NC / recipe Only | Ch24 average/instantaneous velocity、JVP/课程费用已有。固定schedule/x-space的目标分解与v重建是具体适配；保video reward下降、独立VBench与reward不一致、144s aux更新及非等全部FLOPs。 |
| 08308 RM-VLM | PRE 已授 writer | Ch26 task-DFA 段后、Perception 分流前。已有可靠事件推进，但未把有噪 label 转为 RM-state belief；补TPR/FPR/state-prior与条件独立支持。主policy实验用expert reference propositions/RM/priors，自动生成114/120是另一测试，不能称自动pipeline已训练成功。 |
| 07228 Source SCF | PRE 已授 writer | Ch72 collection反事实/聚合警告后、token粒度前。查询document非成员≠source不参与是不同hypothesis；source-disjoint / reference与独立calibration / source-level exchangeability为真实前提。Tail frequencies非天然document p-values，来源阳性不签个人/法律归属。 |
| 07478 Steerability | NC / evidence Only | Ch16 可读≠因果、probe空间sufficiency≠后续consumer 已有；teacher-forced单sign和有限levers不能外推自由生成修复，更不能由localization高认证可控。 |
| 07610 LoRA fingerprints | Only | Ch72 membership/provenance 的访问/人口边界，Ch30 weight identity≠task/behavior 已承载。单base LODO 的gray/black域信号有限，white CI含chance / rank64坍缩保留，不写LoRA天然泄露训练记录。 |
| 07756 SAE replay | PRE 已授 writer | Ch5 sparse-code vs dictionary-parameter预算段后、hardTopK前。增加uniqueactivation coverage与optimizer presentation两份数据预算，先pilot heldout EV平台再重放；离散grid非CI、EV≠absorption/干预，存储节省≠训练token/GPUh节省。Ch66只保评价责任，不复制机制。 |
| 07820 Axis-LoRA | Only | Ch76 训练routing与建库/query模式分离已有，现时间/身份硬过滤也不被soft相似度替代。D.3 所示freegate坍缩且singleadapter均值不输full是关键反侧；不可将四轴routing作为已证收益因果。 |
| 08162 RouteAlign | NC / estimator Only | Ch62 versioned quality evidence→route→outcome、task-conditioned utility与candidate identity 已实际覆盖。共享ridge/normalized overlap是估计器备选，新增候选仍要真实参考测量，31.9ms缓存测量与endpoint P95不合并。 |
| 06995 Task selection | Only | Ch79 goal/前置条件/依赖/完成证据与闭环已承载；九Lean replay的选择相关性和潜在污染不证明sorry因果或长程协作效用。既未承诺自主优先级等人类，也不需新增泛planner控制。 |
| 06996 TRAP | NC / failure evidence Only | Ch81 activation前currentauthority/freshness重验比差分阈值策略更强。Synthetic逐步降readiness不触发drop有具体价值，但不能升级全体非对称控制无效或真实agent安全结论，不强写新权限定律。 |
| 07073 Verification≠agreement | NC | Ch66 verifier只证明提交spec、vacuity/独立intent和测试资格已有。一次直接call shortcut与role/extraction confound保报告；无human gold，一致性高低不是真值比较。 |
| 07123 PromptOps | Only | Ch66 judge/人口/阈值版本化与独立校准已承载维护责任；oracle-like即时reference、单受控score-shift和7/8controller结果不足建立通用自适应维护定律。保feedback取得成本与退步配置。 |
| 07275 LARBRID | Only，拒绝原提案PRE | 实际读Ch26:2013–2019：冻结flow→noise head→action-Q蒸馏noise-Q，critic/support误差及中间value到outerQ的分支已在。Shared-feature pullback与known-realizable representation理论是具体增量，但未改变现有验收原则；保feature/SAC不在保证、decoder image/right-inverse条件与更慢训练。不是声称精确新bridge算法已有。 |
| 07598 FedAbA | PRE 已授 writer | Ch30 AgeBooth factor融合后、uncertainty前。完整Δ原本可合法平均，paired factor rotation不改Δ；reference-basis replacement实际改变update/丢residual，exact coefficientSVD仅重构新aggregate且global span固定warmstart。Prefix稳定与保local update是不同目标；reference/span/rank/gauge/residual与server/warmup费须验。 |
| 07624 EvoAudit | NC / operator evidence Only | Ch84 policy×bank交叉、pairedincumbent/anytime-valid admission与生命周期回归已有。Task flip不自动知识遗忘；较贵pertrial可在同coverage净省，strictgate保留率与size-normalized指标不同，不新增普遍evolution recipe。 |
| 07667 Disclosure | Only | Ch82 proposal支持/共享信息、恢复/破坏与净效用已有；candidate Q与realizedW分开是有限game反证，不足推出少信息普遍最好或真实市场建议。 |

本组22项：6 PRE +16 NC/Only；合并原22（5 PRE +16 NC/Only + GEAR由rootPOST）共44项已独核到可执行处置。11 PRE均分批直接给唯一writer，尚需SAVE后actualPOST，不能记为11 I。07275没有真实长期gap，明确Only而非为凑整合增加一段。没有修改Books/Report/State。

## SYSTEM 43 紧凑交接元数据（以另一人独核为准）

精确题名来自本日保存的官方 abs；score 三维顺序为 DesignDelta + Reach + Durability。Source 深度不由 Books 结果反推。Books 最终写前处置消费 TRAINING.md 三张实际独核表：18 PRE / 8 NC / 17 Only；PRE 不是已整合完成，真实SAVE/POST由该非Source reviewer另记。06977/07025的首2 POST已由其实际完成，其余16不预签。本表不冒称自审通过。

| ID / exact-v1 | 精确官方题名 | Score | Source | Books 独核处置／具体位 |
| --- | --- | --- | --- | --- |
| [06977](https://arxiv.org/abs/2611.06977v1) | BlockLock: Reproducible LLM Inference with Fixed Batch Geometry | 5=2+1+2 | 标准必要 | PRE Ch46：fixed-shape verifier后／effect batch前；reviewer首批POST已过 |
| [07025](https://arxiv.org/abs/2611.07025v1) | LowRAM: Low-Rank Keys and Amortised Values for Composable KV Cache Compression at Test-Time | 5=2+1+2 | 标准必要 | PRE Ch45：Value→Key后／cross-layer index前；reviewer首批POST已过 |
| [07105](https://arxiv.org/abs/2611.07105v1) | NUMA-Torch: Compiler-Driven NUMA-Aware LLM Prefill on Multi-Socket CPUs | 5=2+1+2 | 标准必要 | Only / Ch43 host topology、Ch49完整pipeline |
| [07149](https://arxiv.org/abs/2611.07149v1) | FastAFD: When Does Attention-FFN Disaggregation Pay on Rack-Scale NVLink? | 6=2+2+2 | 标准必要 | NC / INFER-PD-DISAGGREGATION Ch55 best-v-best/fleet税 |
| [07198](https://arxiv.org/abs/2611.07198v1) | Capability Gain from ISA to Shared Execution on AMD MI300A and MI250X | 6=2+2+2 | 受影响域深入 | NC / INFER-TENSORRT-LLM Ch49 fusion/数值路径/全链 |
| [07211](https://arxiv.org/abs/2611.07211v1) | Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers | 6=2+2+2 | 标准必要 | PRE Ch56：phase-slice段后，P/S深度＋compaction |
| [07232](https://arxiv.org/abs/2611.07232v1) | Recursive Sparse Attention: Million-Token Length Extrapolation at Logarithmic Cost | 6=2+2+2 | 标准必要 | PRE Ch22：ZHA2610.42112 marker后／laLTE前，candidate-local RoPE/summary共同Z |
| [07263](https://arxiv.org/abs/2611.07263v1) | HyFlash: A Prefix-Memory Prior for On-Device Speculative Decoding | 5=2+1+2 | 标准必要 | PRE Ch48：functional draft conversion后，committed-prefix prior |
| [07477](https://arxiv.org/abs/2611.07477v1) | KOSMOS: Self-scheduling Persistent Kernels for Communication-Compute Overlap | 6=2+2+2 | 标准必要 | PRE Ch36：UniEP段后，resident WG readiness角色切换 |
| [07496](https://arxiv.org/abs/2611.07496v1) | ZYFA: Speed and Accuracy of FP8 FlashAttention on AMD CDNA4 | 5=2+1+2 | 标准必要 | Only / INFER-TENSORRT-LLM Ch49具体FP8 format/kernel |
| [07535](https://arxiv.org/abs/2611.07535v1) | Characterizing CUDA Locality Domains on Blackwell GPUs | 6=2+2+2 | 标准必要 | PRE Ch54：memory hierarchy段后，die placement/compute binding/SM分轴 |
| [07552](https://arxiv.org/abs/2611.07552v1) | SPARE: Fast Linear Attention Decoding with Compact Recurrent States | 5=2+1+2 | 标准必要 | PRE Ch22：rank容量段后，固定basis直接compact recurrence |
| [07570](https://arxiv.org/abs/2611.07570v1) | ACSeL: Adaptive Configuration Search for Hardware-Constrained LLM Inference | 6=2+2+2 | 标准必要 | Only / INFER-TENSORRT-LLM Ch49 RMQD/FMC具体proxy |
| [07605](https://arxiv.org/abs/2611.07605v1) | The Gating Mechanism of KV Cache Eviction | 6=2+1+3 | 受影响域深入 | PRE Ch45：normalization兼容段后，softmax additive-shift可辨识 |
| [07928](https://arxiv.org/abs/2611.07928v1) | ZeroRAG: Adaptive Semantic Peer Routing for Decentralized Retrieval-Augmented Generation | 6=2+2+2 | 标准必要 | NC / AGENT-RAG Ch76 peer/topic walk与本地授权 |
| [08133](https://arxiv.org/abs/2611.08133v1) | Beyond K/V Caches: Cross-Model State Handoff in Hybrid Linear-Attention LLMs | 6=2+2+2 | 标准必要 | PRE Ch45：cross-model translator后，FA/REC/Conv耦合 |
| [08307](https://arxiv.org/abs/2611.08307v1) | Measured Coupling for Parallel Decoding in Diffusion Language Models | 5=2+1+2 | 标准必要 | Only / MULTIMODAL-GENERATIVE-PARADIGMS Ch24局部耦合估计 |
| [08362](https://arxiv.org/abs/2611.08362v1) | SpecCTMC: Exact Speculative Simulation of Diffusion Language Model Continuous-Time Markov Chains | 6=2+2+2 | 标准必要 | PRE Ch24：CTMC timing/direction段后，event times/marks分责 |
| [08363](https://arxiv.org/abs/2611.08363v1) | StrataFlux: Memory-Hierarchy-Native Low-Bit LLM Inference | 6=2+2+2 | 标准必要，必要PDF | PRE Ch54：tiering段后，low-bit base/selective refinement |
| [08376](https://arxiv.org/abs/2611.08376v1) | Muir: Linear Attention with Sensitivity-Allocated Gating and Matched-Filter Readout | 5=2+1+2 | 标准必要 | Only / MODEL-LONG-CONTEXT Ch22功能敏感度/预算 |
| [08403](https://arxiv.org/abs/2611.08403v1) | StepBack: Step-Level Error-Localized Resampling for Efficient Test-Time Reasoning | 5=2+1+2 | 标准必要 | Only / MODEL-SAMPLING Ch20 suffix reuse与多样性预算 |
| [06993](https://arxiv.org/abs/2611.06993v1) | Batch-Conditioned Semantic Anchors for Robust Transductive Adaptation of Vision--Language Models | 5=2+1+2 | 标准必要 | PRE Ch23：有标签support/prototype段后，unlabeled batch shrinkage |
| [07551](https://arxiv.org/abs/2611.07551v1) | Training-Free Predictive Spatio-Temporal Token Pruning for Few-Step Autoregressive Video Diffusion | 6=2+2+2 | 标准必要，必要PDF | Only / MULTIMODAL-GENERATIVE-PARADIGMS Ch24自产cache误差/refresh |
| [08156](https://arxiv.org/abs/2611.08156v1) | La-JEPA: Compact Robot Policies with Latent World Modeling | 6=2+2+2 | 受影响域深入 | Only / MULTIMODAL-WORLD-MODELS Ch25训练future/部署分责 |
| [08236](https://arxiv.org/abs/2611.08236v1) | Beyond Quadratic Attention: Separable Gaussian Operators for ODE Vision Transformers | 5=2+1+2 | 标准必要 | Only / MODEL-SELF-ATTENTION Ch14 content-free mixer分支 |
| [08449](https://arxiv.org/abs/2611.08449v1) | VFlash: Fast, Accurate Visual Planning via Flash Primitive Decoding | 6=2+2+2 | 标准必要 | PRE Ch26：action-code/稀疏点段后，primitive直接accept |
| [07441](https://arxiv.org/abs/2611.07441v1) | Closed-Loop Physics-Based Manipulation Evaluation at a Commodity Price: What 4.4 L4 GPU hours at $3.50 Buys You | 5=2+1+2 | 受影响域深入 | NC / MULTIMODAL-EMBODIED-VLA Ch26 decoder loss≠闭环成功 |
| [08425](https://arxiv.org/abs/2611.08425v1) | Failure Prediction and Classification in Vision-Language-Action Models Via Calibrated Latent Probing | 6=2+2+2 | 标准必要 | PRE Ch26：在线prefix monitor段后，onset/earlyTPR/FPR校准 |
| [07286](https://arxiv.org/abs/2611.07286v1) | How Should Agents See Code? Rethinking Code Representations for Agentic Software Engineering | 6=2+2+2 | 标准必要 | Only / AGENT-CONTEXT Ch75 code-derived views/action权限 |
| [07372](https://arxiv.org/abs/2611.07372v1) | EnvOpt: Automated Optimization for Agent Environments | 6=2+2+2 | 标准必要 | NC / AGENT-CONTEXT Ch75 authority→derived views/原文回读 |
| [08219](https://arxiv.org/abs/2611.08219v1) | Agent-R$^2$: Scaling Agents for Realistic Productivity Work via Real-Source Data Synthesis | 6=2+2+2 | 标准必要 | NC / TRAIN-DATA Ch27真实依赖/source-grounded rubrics/QC |
| [07542](https://arxiv.org/abs/2611.07542v1) | FlashOffloading: Low-Latency KV Cache Offloading for Long-Context LLM Serving | 6=2+2+2 | 标准必要 | Only / INFER-KV-CACHE Ch45 host-selected KV/readiness |
| [07707](https://arxiv.org/abs/2611.07707v1) | CAMP: Context-Aware Mapping and Placement for LLMs on 3D-IMC Arrays | 6=2+2+2 | 标准必要 | Only / INFER-TENSORRT-LLM Ch49 workload-context mapping |
| [07631](https://arxiv.org/abs/2611.07631v1) | MEMOIR: A Training-Free Memory Lifecycle for Long-Horizon LLM Agents | 6=2+2+2 | 标准必要 | PRE Ch77：content credit段后，MERGE credit/exposure继承 |
| [08341](https://arxiv.org/abs/2611.08341v1) | Enhancing Local and Global Structure in Compressed AI Agent Memory | 6=2+2+2 | 标准必要 | PRE Ch76：compressed code近邻consumer段后，全局操作另一fidelity |
| [07689](https://arxiv.org/abs/2611.07689v1) | MCPHallu: Benchmarking Reasoning, Execution, and Memory Hallucinations in MCP Agents | 5=2+1+2 | 标准必要 | Only / PLATFORM-EVALUATION-SYSTEM Ch66结构触发评价 |
| [07778](https://arxiv.org/abs/2611.07778v1) | The Intrusion Pathway: How Non-Evidential Context Degrades Language Model Performance | 5=2+1+2 | 标准必要 | Only / MODEL-SELF-ATTENTION Ch14 intrusion pathway |
| [07891](https://arxiv.org/abs/2611.07891v1) | When Bigger Becomes Brittle: Why Compression Hurts More as Language Models Scale | 5=2+1+2 | 标准必要 | Only / INFER-TENSORRT-LLM Ch49压缩损伤/补偿诊断 |
| [07948](https://arxiv.org/abs/2611.07948v1) | Circe: Training-Free LLM Self-Evaluation via Component Interaction Consistency | 5=2+1+2 | 标准必要 | Only / PLATFORM-EVALUATION-SYSTEM Ch66 CIC sensor |
| [08039](https://arxiv.org/abs/2611.08039v1) | HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness | 5=2+1+2 | 标准必要 | Only / MULTIMODAL-EMBODIED-VLA Ch26同接口teacher/harness |
| [08373](https://arxiv.org/abs/2611.08373v1) | SLA: Scaling Spatial-Language-Action Model via Continual Pre-training | 5=2+1+2 | 标准必要 | NC / MULTIMODAL-EMBODIED-VLA Ch26 training-only geometry teacher |
| [08390](https://arxiv.org/abs/2611.08390v1) | SCALE: Real-Time Latent Communication for Cyber-Physical Agents | 5=2+1+2 | 标准必要 | PRE Ch82：medium×bandwidth/deadline段后，receiver ACK latent复用 |
| [08483](https://arxiv.org/abs/2611.08483v1) | SwarmEvolve: Latent Agent Swarms for Evolutionary Discovery and Optimization | 5=2+1+2 | 标准必要 | NC / AGENT-MULTI-AGENT Ch82 CacheCard/branch/shared ancestor |

## TRAINING actualPOST 1 — 首5真实 SAVE 的逐项结果

已亲读唯一作者真实落盘的完整新段、完整前后论证及各自 Review 首条；五 path 限定 git diff --check 返回0。读取位置：Ch36:1526（06984）、Ch32:326（07783）、Ch77:47（07913）、Ch21:118（08089）、Ch29:799（08453）。Exact-v1链接和唯一 source-family marker 存在，原有限理论/实验域未扩。

- **06984、08453 actualPOST通过**：expert可达/quorum/KV/readiness与restore计费、单域已得产物/多域新增组合及完整成本边界完整，无未证收益泛化。
- **07783、07913、08089 pending tiny repair**：机制/反侧/两肩通过，但新机制缺显式全账句。已请求唯一writer分别补逐块概率求值/训练费用、state分叉/后续生成/读回成本、SAE制备/activation统计/自动解释费用；不扩机制或实验。补后仍须本人实际读回，不能提前记POST。
- 其余6个已授PRE尚待真实SAVE；GEAR仍只复用root POST。

因此本人当前有效实际POST=2，pending修句=3，普通已授未SAVE=6；11 PRE不是11 I。没有本人修改Books。

### TRAINING actualPOST 1b — 三句修复后再读通过

07783 / Ch32:326、07913 / Ch77:47、08089 / Ch21:118 已由唯一writer真实补入上述全账句。本reviewer重新实际读完整修后新段和两肩，确认逐块概率/训练、state分叉/读回、SAE/activation/解释费用均明确，未扩大证据范围；各source注未改，沿用已实读Review条目。三path限定diff check仍0，**三项rePOST通过**。合并首批有效actualPOST=5（06984/07783/07913/08089/08453）；剩6只PRE，等待SAVE，不预签。

## TRAINING actualPOST 2 — 末6 SAVE 实读通过／本组安全终态

本 reviewer 已在真实 SAVE 后实际读完整新段及直接两肩、各自 Review 首条：07055 Ch24:1147（FM条件均值／guidance）；07604 Ch24:2440（feature discriminator／多teacher fewstep）；08308 Ch26:982（task-DFA／Perception分流）；07228 Ch72:645（collection counterfactual／token粒度）；07756 Ch5:464（字典参数预算／hardTopK）；07598 Ch30:446（AgeBooth／局部posterior）。各 exact-v1 链接和唯一source marker正确，新正文只含已授命题；理论权限、关键反侧、完整费用和回退保留，没有由author自读冒非作者验收。**末6 actualPOST通过。**

格式核验使用了 git tracked 的真实小写路径 books/，对这11项涉及的10文件执行 git diff HEAD --check，exit0，覆盖已有 index 与 worktree 的合成差异；此前以 Books/ 作pathspec会空匹配，不能据其空diff证明格式。本次已补真实检查并通知root/writer。只看相关新段/marker hunks，不声称审过其他日期或他人全部修改；本人没有stage、commit、push或Books写入。

TRAINING44最终安全处置：本人有效actualPOST **11/11**（06984/07783/07913/08089/08453/07055/07604/08308/07228/07756/07598），另07349 GEAR复用root有效POST，合计12 I；其余32 NC/Only，具体已读现段和限制见上两表。原3句费用问题已修并rePOST，无剩余Source/Books待办。本结论仅本组，不替日级事实/格式/索引/完成门验收。

SYSTEM43本人Source完成与交接元数据已全部交唯一writer，另一人nov07_arxiv_training拥有其18处实际POST，不能由本人的TRAINING复核替代。所有本地source链接实查无缺失，元数据43行；owned SYSTEM无行尾空白，未写Report/Books/State。

## TRAINING44 日报投影复核 1 — 只核新报告，非第三技术审门

按本次委派重读当前 AGENTS、研究/Report 合同、Daily来源使用说明、Prompt、ROADMAP及Nov07相关路由。只处理 papers/2026/11/07/README.md 的本组44候选行与44证据段；未审其他组/其他日期，不重读Methods/附件或重开有效Source/Books。

实际已读：候选第71行（GEAR）及82–124行（其余43）；证据第277–280行（GEAR）及321–449行（其余43）。逐项比对本日 TRAINING 精确题名/唯一v1/最终三维score及SYSTEM有效独核/actualPOST。机械交叉核对44个唯一ID、标题与版本都一一对应；07084 follow-up不重复评分，其他43分数与三维一致。Books实际为12整合/16已有覆盖/16仅报告，即12I+32NC/Only，12处采用状态与有效POST一致，未把PRE冒I。

发现三处投影复制偏移，已直接给唯一writer/root，仅修对应候选句和证据首句，不动身份/score/Books：
1. 07478 候选112 / 证据413：“teacher-forced sign位置可定位却未必能稳定控制自由生成”把主要single-sign replay干预投成free-generation控制。应改“teacher-forced sign位置可定位，却未必能被所测activation干预稳定控制；不能外推自由生成修复”。该证据段下一句已有主要测量限制，需首句一致。
2. 08414 候选101 / 证据380：“factor谱与product子空间”来自Ch30已有承载概括，而本论文实际是LoRA更新谱与子空间旋转。改为“SFT/RL的LoRA更新谱与子空间旋转呈不同动态，归因须控制objective/groupbaseline及预算”。
3. 07624 候选123 / 证据446：“须分policy×bank”是Ch84已有原则，不是本EvoAudit实验。改为“须核covered-task得失、组件/跨harness迁移与同coverage完整成本”；NC理由仍可引用现有policy×bank/admission论证，不冒精确本篇算法已有。

以上是报告复制对象的收窄，不是否定贡献或重新评审来源。当前待作者真实修6句后，本人只定点重读这些新报告段；其余41项投影通过，不要求再做独立技术层。

### TRAINING44 日报投影复核 2 — 六处窄修后实际复读通过

唯一writer真实修正07478/08414/07624的三行候选与三个证据首句后，本reviewer实际读回全部三段修后证据块及三行候选。当前精确位置为候选112/101/123，证据小标题441/397/485（对应07478/08414/07624）；三句已分别回到teacher-forced局部activation干预、LoRA更新谱/子空间动态、covered-task/组件跨harness/同coverage费用。各段必要边界与Books处置不变。

再次逐项比对本次首读快照，44候选行与44证据段只有上述3+3处改变，其余41项未变化，复用首读有效结论。**本组44投影全部通过：精确身份/题名/v1、三维score（07084 follow-up不重分）、结论/关键边界与12 I +16 NC +16 Only均忠实既有有效源及actualPOST。** DMuon为新ID同项目follow-up，不冒旧论文v2；GEAR仍明确复用root R6，不冒本reviewer新POST。

本次只核本日新报告的TRAINING44投影，不第三审技术层、不重开Methods/Books、不验收其他78家族或日级全源/最终Gate。发现的三类复制对象偏移已实际修复并读回，无本组剩余报告修正请求。本人只追加SYSTEM记录，未写Report/Books/State。

## Nov06 fallback 路由新增6题摘 — 完整AB与准入，未抢跑Methods

检查时间2026-11-07 10:18 +08:00。只接root在cs.AR/PL/OS/PF/MA Nov06官方new标题回补中指派的6项；既成SYSTEM43 Source/POST与TRAINING44独核/报告投影层复用，不扩其他类别/日期。已读6个exact-v1官方abs完整题名/摘要与submission history，并对该页withdrawn/withdrawal/erratum/corrigendum/retracted说明作轻检查，均未见当前相关标记；没有遍历版本历史/代码或Methods。当前6页history各仅v1，Comments专栏未单独恢复不补为“无Comments”。

已实际读取root保存的5份官方原始列表日期头：均Showing new listings for Friday, 6 November 2026；只提取这6个精确身份所在New/Cross段，不把53条（16+5+1+6+25，含cross/replacements，非新论文数）当本helper逐项队列。[cs.AR](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csAR_20261107.html)/[cs.PL](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csPL_20261107.html)/[cs.OS](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csOS_20261107.html)/[cs.PF](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csPF_20261107.html)/[cs.MA](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csMA_20261107.html)。5页有界身份检查中本6未见于PF/MA，不推其全类无相关贡献。公开日依据是这些官方Nov06 new/cross段的精确ID＋唯一v1，不以submission day代替，不补精确公开时刻。

以下P/N是实际完整AB后的准入初判，先交root独立校准；4P不是已证机制，也不是Source完成，均未最终评分。2N不评分，不为补数量扩正文。

### [Replay Is a Family of Assertions: Fork-Safety in Event-Sourced Agent Runtimes](https://arxiv.org/abs/2611.06924v1) — P，待root准入校准；未评分／未Methods

身份：2611.06924v1；官方submission原字段：Submission history From: Yohei Nakajima [ view email ] [v1] Sat, 29 Aug 2026 18:11:10 UTC (34 KB)。

本窗日期证据：[cs.PL官方new](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csPL_20261107.html)，New submissions 3条中的第1条，精确ID约原件102行。 该页v1提交为Aug29，异常早submission不等早公开；联合官方Nov06 New submission确认本次事件，不假造其被延迟原因，也不声称已排除所有全球早稿。 该身份不是本页Replacements事件。

完整摘要（原文）：

> Event-sourced agent runtimes commonly claim deterministic replay, cheap forking, and lineage. These are families of assertions, not one guarantee. A fixed-log fold may be deterministic while reactive settlement remains schedule-sensitive; a recorded oracle result can enable zero-call replay while the original interaction still changed cost or world state; and a prefix copy cannot undo an action in a discarded suffix. We present an executable F# contract that separates facts from effect requests, makes scheduling explicit, and assesses a cut relative to projection, strict execution replay, external continuation, or a declared counterfactual-world observation. Preserved counterexamples show that general settlement is neither terminating nor confluent and that disjoint declared writes do not prevent read/trigger interference. Against 5,540 public runtime logs, all 317,296 projection cuts satisfy the stated observation, while 36,251 cuts split a model request and do not license continuation; another 120,969 are Conditional because a committed oracle result must be served from the record without re-execution. In 121 observed forks, 16,625 retained-prefix events have zero structural mismatches, but none crosses an external-effect boundary. A separate public offline conformance fork crosses a committed, recorded oracle boundary. Its generator observes that the inherited result is served without a second fixture-oracle call; its verifier checks receipt/log consistency and a fork-bound HMAC assertion under a public conformance key. The result reframes cheap forking as a property-indexed semantic contract with explicit evidence and environment preconditions.

准入初判：event-sourced fixed-log fold 的确定性常被偷换成可继续执行的安全fork → 原文把projection、strict execution replay、external continuation与counterfactual-world observation分开，对不终止/不合流、disjoint declared writes仍有read/trigger干扰保具体反例，并以request-cut/recorded-oracle条件区分许可 → fork admission须按所声明性质与外部环境证据判断，不能以prefix一致或zero-call replay签world回滚。题摘的观察/可执行counterexamples是具体增量，非仅换状态术语；public-conformance HMAC key不自动授真实外部effect保证。

### [Rule-Guided and Trajectory-Aware Repair for LLM-Based HLS Generation](https://arxiv.org/abs/2611.07324v1) — N，具体组合与成绩不足以准入；无评分／不扩正文

身份：2611.07324v1；官方submission原字段：Submission history From: Xianjing Zhu [ view email ] [v1] Thu, 5 Nov 2026 02:09:44 UTC (1,662 KB)。

本窗日期证据：[cs.AR官方new](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csAR_20261107.html)，New submissions（6/6），精确ID约原件102行。 该身份不是本页Replacements事件。

完整摘要（原文）：

> Large language models (LLMs) offer a promising path for directly generating functionally correct and synthesizable HLS-C from natural-language specifications. However, existing approaches often struggle to turn multi-round tool feedback and reusable HLS knowledge into effective revisions, limiting end-to-end generation success. We propose MementoHLS, an agentic HLS generation framework built around executable and falsifiable dual-memory-guided repair. MementoHLS combines an Executable Repair Contract Library (ERCL), which converts cross-task HLS knowledge into evidence-gated repair actions, with a Reviewer-Grounded Falsification Ledger (RFL), which converts task-local repair history into trajectory evidence to suppress ineffective routes and preserve validated progress. To ensure reliable outcome attribution, a Same-Candidate Reviewer binds Parse, Compile, Testbench (TB), and Synthesis (Synth) outcomes to the corresponding candidate, while a Single-Commit Arbiter commits at most one candidate per round. Evaluated on 94 HLS-Eval and 170 Bench4HLS tasks, MementoHLS improves same-candidate TB$\wedge$Synth pass@1/pass@5 from 41.7%/57.4% to 58.9%/68.1% on HLS-Eval, and from 15.5%/32.9% to 32.4%/50.6% on Bench4HLS, demonstrating substantial improvements in end-to-end HLS generation reliability.

准入初判：AB提出ERCL跨任务记忆、RFL任务内历史、same-candidate reviewer和single-commit arbiter，但只概括evidence-gated repair/抑制无效路线，未给超出既有双记忆＋产物归属核验＋单提交组合的新控制规则、成立条件或对旧评价的具体反证。同candidate TB∧Synth与pass数字本身不建立新机制；HLS生成应用与新模块名不足以映射AI系统owner后准入。若root能从完整AB指出具体新增控制/旧结论修正，可仅重开该判断，当前不抢跑Methods。

### [Memory Fit: Architectural Support for Page Placement by Learning Models of Good Behavior](https://arxiv.org/abs/2611.07506v1) — N，项目范围外的通用OS/hardware page-placement机制；无评分／不扩正文

身份：2611.07506v1；官方submission原字段：Submission history From: Chun Deng [ view email ] [v1] Thu, 5 Nov 2026 06:10:55 UTC (301 KB)。

本窗日期证据：[cs.OS官方new](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csOS_20261107.html)，New submissions（1/1），精确ID约100行；[cs.AR](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csAR_20261107.html) Cross submissions约303行相同ID。 该身份不是本页Replacements事件。

完整摘要（原文）：

> Server main memory is increasingly heterogeneous, incorporating technologies such as zswap, CXL memory expanders, and emerging phase-change memories (PCM). To decide where to place pages, operating systems have to choose between efficient but coarse-grained access bits, out-of-band profiling, or costly runtime instrumentation. This paper proposes memory fit, a hardware abstraction that provides precise and accurate page placement information to an operating system. Memory fit measures how well a page "fits" each type of memory in the system. Memory fit separates the mechanism of measuring affinity between pages and memories from the OS policy of choosing which pages to move when. The paper describes soft trace matching (STM), a computationally and space efficient algorithm to compute memory fit. The key technical insight behind STM is that it can estimate memory fit by comparing accesses to a page with a learned model of "good" traces for a memory. We have implemented memory fit and STM in a BOOMv3 RISC-V processor running Linux 6.6. On extended GUPS, memory fit placements recover 2.2-3.8 times as much of the performance gap to optimal placement as Linux TPP. For Redis with equal DRAM and PCM capacities, placements selected by memory fit recover 80% of the performance gap, versus 19% for TPP, in a placement replay. Memory fit requires only 64 bits of state per 4 KiB page and can be updated on every main-memory access with only a 1.2% overhead of OS kernel notification processing.

准入初判：STM/page-memory affinity本身有明确体系结构贡献，但题摘对象是一般异构server main memory、BOOMv3/Linux、GUPS和Redis placement replay。没有foundation/language-model模型机制、训练/推理负载的具体约束或证据；用学习方法做OS页放置、或能类比Ch54内存层级，不足以成为本项目主线贡献。不是因没有大规模benchmark排除，也不否定其独立学术价值。

### [OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture](https://arxiv.org/abs/2611.07559v1) — P，待root准入校准；未评分／未Methods

身份：2611.07559v1；官方submission原字段：Submission history From: Mingheng Mi [ view email ] [v1] Thu, 5 Nov 2026 07:05:56 UTC (838 KB)。

本窗日期证据：[cs.AR官方new](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csAR_20261107.html)，New submissions（6/6），精确ID约160行。 该身份不是本页Replacements事件。

完整摘要（原文）：

> As the computing power density of large-scale AI clusters rises, network communication increasingly limits system performance. GPU-initiated communication requires low-overhead request submission to overlap communication with computation. However, GPUDirect RDMA (GDR) still relies on CPU involvement in its control path, while InfiniBand GPUDirect Async (IBGDA) requires GPUs to assemble Work Queue Entries (WQEs), consuming additional SM resources and memory bandwidth. We propose OpenRDMA, an open-source multi-path reliable RDMA transport architecture designed for GPU-friendly communication. First, OpenRDMA provides a minimal GPU doorbell mechanism: the GPU issues an 8-byte token, and a dedicated FPGA NIC reconstructs the complete WQE from preconfigured context. Second, building on Multipath Reliable Connection (MRC), OpenRDMA supports per-packet multi-path transport and out-of-order arrivals, while selective retransmission, ordered DMA placement, and GPU-visible flag polling provide reliable delivery and safe data consumption. Third, a hardware-software co-designed retransmission mechanism keeps the GPU submission path lightweight and reduces FPGA hardware state overhead: the NIC handles fast data transfer, while CPU software manages complex timeout detection, state tracking, and recovery policies. We describe the architecture and key hardware components of OpenRDMA; implementation of the FPGA prototype is underway.

准入初判：GPU拼完整WQE消费SM和memory bandwidth、CPU控制提交又妨碍overlap → 8-byte GPU token由预配置NIC上下文恢复WQE，multipath/out-of-order传输配ordered DMA placement与GPU flag消费，复杂recovery仍由CPU管 → GPU-native提交必须与接收就绪/可靠恢复分责，不能把免GPU组WQE当免控制面或无成本。原型underway故只是待核的具体架构机制，绝非已有实测吞吐/时延；不因硬件未完成抹掉清楚的潜在增量。

### [Should You Split Decode? Disaggregation Across Future Models and Accelerators](https://arxiv.org/abs/2611.08299v1) — P，待root准入校准；未评分／未Methods

身份：2611.08299v1；官方submission原字段：Submission history From: Ramyad Hadidi [ view email ] [v1] Thu, 5 Nov 2026 17:02:06 UTC (1,086 KB)。

本窗日期证据：[cs.AR官方new](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csAR_20261107.html)，New submissions（6/6），精确ID约215行。 该身份不是本页Replacements事件。

完整摘要（原文）：

> For large language model (LLM) inference, prefill/decode disaggregation (P/D) is deployed in production to isolate phases with different resource demands. Attention/feed-forward network disaggregation (AFD) splits decode again, but adds communication, placement constraints, and another provisioned pool. We ask whether role-specific placement repays this cost as models and accelerator roadmaps change. Infrastructure is committed before future models and hardware can be benchmarked. We present SiliconForge, a calibrated model that varies the serving decomposition and hardware assignment independently. We compare P/D and P/D+AFD across four model directions, four accelerator classes anchored to current and announced parts, and two fabrics. We co-optimize each design using the same rules for pipeline overlap and the same power budget. Our main comparisons show no robust deployment-level AFD advantage in service-level objective (SLO) goodput per kW. Most nominal estimates favor P/D. The largest AFD lead comes from fitting one more prefill replica, not from a more efficient decode pool. AFD has a nominal lead in the KV-heavy (key-value) model direction when the co-located expert pool spans several small scale-up domains. Larger domains or a fast fabric for both designs weaken that lead. We therefore find that prefill provisioning, decode memory bandwidth, links, and pool granularity decide deployments more than the split alone. A fixed hardware assignment can lose its advantage as models, fabrics, hardware assumptions, and objectives change. Re-optimizing mappings and pool sizes on the same hardware cuts early commitment's median normalized goodput loss from 36% to 9%. We recommend adjustable mappings and pool sizes to let boundary and hardware choices follow model demands.

准入初判：固定hardware assignment或只看decode池会放大AFD好处 → calibrated model独立变化decomposition/hardware，在相同power和overlap规则下共同优化，发现最大名义领先可能只来自多放一个prefill replica，且domain/fabric改变可反转 → AFD选择应核部署级SLO goodput/kW及pool granularity，不能从某单池速度签全机净收益。潜在贡献是可比模型下具体confound/成立域，不是SiliconForge名字或未来硬件广告；预测与当前实测必须分清。

### [Scaling Up Analog CIM: A Simulation Framework for Topology-Aware Mapping](https://arxiv.org/abs/2611.08399v1) — P，待root准入校准；未评分／未Methods

身份：2611.08399v1；官方submission原字段：Submission history From: Yuxin Ren [ view email ] [v1] Thu, 5 Nov 2026 18:11:00 UTC (318 KB)。

本窗日期证据：[cs.AR官方new](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/11/_sources/daily-20261107/ROOT_LIST_csAR_20261107.html)，New submissions（6/6），精确ID约241行。 该身份不是本页Replacements事件。

完整摘要（原文）：

> Analog compute-in-memory (CIM) enables energy-efficient AI inference by performing in-situ matrix multiplication. The growing demand for deploying larger models motivates chiplet integration to expand CIM capacity. However, simulation abstractions based on local operator costs and aggregate communication metrics obscure the impact of weight-mapping topology when CIM system scales up. We develop a phase analysis that quantifies how strongly mapping topology affects system performance across hardware configurations and how mapping optimization translates into latency gains. To evaluate and exploit this design space, we present Isobar, a simulation platform integrating CIM decompositions, heterogeneous execution, and resource modeling. Validated against silicon measurements and cycle-accurate simulation, Isobar provides reliable cost estimates that enable effective mapping search across model and hardware configurations. For Gemma-7B prefill, Isobar-guided mapping reduces communication time by 23.3% and end-to-end latency by 18.6% relative to the strongest baseline. Isobar's system-level modeling show that analog CIM retains energy-efficiency potential relative to GPU when scaled to thousands of dies, and identify topology-aware mapping as a key design dimension for efficient execution.

准入初判：仅用local operator cost与aggregate通信量可能看不见CIM weight mapping的拓扑瓶颈 → topology phase analysis＋包含CIM decomposition/heterogeneous execution/resource的calibrated simulator，把mapping选择连到完整prefill latency而非单算子成本 → 映射搜索须核拓扑/资源语义和校准外推，不能由局部CIM能耗或更小aggregate communication推部署净效益。AB潜在增量是成本抽象的失效边界及mapping影响，不因simulation平台名/18.6%数字准入；千die能效只模型外推，非真实千die测量。

## Fallback校准与新增审阅停点

root已实际读本节6完整AB并校准4P/2N：06924=6（2+2+2，只fork/replay反例/许可受影响域深入）；07559=6（2+2+2，仅架构提案，不授测得收益）；08299=6（2+2+2，同power/overlap独立重优化及部署confound）；08399=5（2+1+2，单组件拓扑成本/映射校准）。07324/07506保具体N，无评分，不Methods。五fallback列表raw总数已校正53（16+5+1+6+25，含cross/replacements），不是新论文数。4P必要Source进行中，未完成不改称终态；由training独核，唯一作者仍nov07_daily_author。

### TRAINING fallback 07050 独立证据与 Books 判断 — 通过，NC

本reviewer不是07050 Source/Report作者。已读该项完整来源记录及原件TRAIN_BODY_2611.07050v1.txt的§III-B–D、IV、V-A/B/C；精确v1/Nov06列表/轻事件检查复用本日TRAINING已存原件，不重搜其他日期。当前AGENT-MCP / Ch83:205–225实际拥有session identity与attenuable authorization chain、principal/scope/resource/deadline/context绑定及外部effect receipt；257–285实际分A2A对象、optional幂等与workflow authority。两段前后职责已实际核；相邻Ch82/84责任沿本日已读有效层复用。

独核认可Source采用域：VerifyPath结构有效不推出scope衰减；scope-widening只isolated-path test，不是无授权key者完成端到端绕过。V-B Hospital有合法Ed25519与shared-HMAC key，将EUR120→9000并重建evidence，说明valid HMAC仅key-domain membership，不证明origin authority未改，非HMAC完整性失败。C1 caller/C2 authority/C3 signed request与authorization/request两个nonce域分责；process-local缓存不授并发duplicate原子消费、restart persistence或跨replica exactly-once。15条件14拒绝、400 benign/500重复attack只限定构造；C3 median5.1149ms/P95 13.2127ms/3870B只本地security，排除网络/持久化等，全费与stronger-origin替代尚未实现的边界一致。

**Books NC：唯一AGENT-MCP / Ch83现正文已比本原型更强地要求可验证衰减、origin/provenance与effect-time授权，且明确身份签名不签业务真实。** 本原型双nonce/cache/共享HMAC反证为报告中的具体实现证据Only，不强I，不假称精确07050实现已在书中。已直接交training/writer可同步；未修改Books/Report，也不预授其他fallback项。

### SYSTEM fallback 08399 — 标准必要 Source 完成，5=2+1+2

[Scaling Up Analog CIM exact-v1](https://arxiv.org/html/2611.08399v1)。实际读必要§II-A/B/C、III-A/B、IV-A/B/C（含TableI）；原件节位见SYS_FALLBACK4_CORE.md / SYS_FALLBACK4_TARGETED.md。只采拓扑成本抽象/映射选择，不采用千die真实部署、全请求SLO或精度等价。

机制：由合法CIM矩阵tile/reuse关系生成broadcast/reduction/handoff，再按物理route累计各stage的directed link、注入/接收port与digital interface负载。H为逐stage传播加max(V_r/C_r)；该max是服务时间下界，在reference static model中被当估计，不是精确queue模拟。Package参考policy把通信与noncommunication串行；intra-die允许compute/comm overlap，两类boundary不能互换。“通信不占主导”在package仍有加法费用，不等被完全隐藏。固定digital interface变瓶颈后，增mesh带宽不能再降该stage；envelope是实际评估mapping集合的min/max，不是全设计空间最优边界。

关键验证：用Simba既有silicon的chiplet-separation latency ratio校准，most-separated/adjacent比率误差5.1%，不是千die analog CIM实测；BookSim为另一cycle-accurate网络参照。相同word-hops两mapping的peak load 4.2M→10.5M words，Isobar比率1.94 vs BookSim1.82；在同候选池选mapping仍可能比BookSim池最优慢12.2%，不授精确全局最优。三workloads的候选比较/固定tie-breaking保留。

成本/配置：main batch1、512-token prefill；Gemma7B 1,232 dies/36²mesh，4bit/cell differential weights、A8/sum16，NeuRRAM-derived row10.14μs，XY route20ns/hop、link/CIMport .4/.8GB/s；central digital attention2TMAC/s、KV2GB@25.6GB/s、workspace8MB/interface12.5GB/s。强baseline是prescribed rules＋500random layouts池的最低latency；10 seeds×3starts。23.3%通信/18.6%所谓“end-to-end”是**Transformer-backbone模拟latency**，不是含embedding/LMhead/queue的完整服务；dynamic energy只降.65%，另LeastManhattan能耗−14.4%却latency+29.1%。较小OPT1.3B某配置因少contended traffic收益弱，不能普遍外推。搜索2.5–127.7s、incremental评估1.4–15.9ms仍有成本；千die及GPU能效比较仅模型/外部workload口径，本次不采用硬件优越性。

最小可支持命题：相同逻辑字节/word-hops不等共享资源上的同服务时间，拓扑mapping应按真实consumer/route/overlap合同计费与校准。Likely INFER-TENSORRT-LLM Ch49 execution-plan/mapping；具体Books由training独核实际owner，不因有新simulator强I。未运行code/仿真或复现。

### SYSTEM fallback 06924 — 必要 Source 完成，6=2+2+2，仅反例／fork许可域深入

[Replay Is a Family of Assertions exact-v1](https://arxiv.org/html/2611.06924v1)。实际读§2必要runtime/identity、完整§3/4/7/10及§5/6必要证据合同，未读代码/完整生产行为库或跑F#。SYS_FALLBACK4_TARGETED.md保相应完整节位。此前Aug29 submission与Nov06 official-new联合日期沿有效题摘层复用，不搬归属日。

核心反例：fixed ordered-log/pure reducer的projection determinism不推出reactive settlement终止或schedule confluence。自触发signal在1…100 step bound均未静止，只是有限有界检查；两writer对同key会因顺序得不同terminal值；即使declared writes互不重叠，emission→event selection→trigger/read也可形成干扰。只在unconditional、无互读/互触发的isolated-writer family检查4scheduler；没有最小或一般充分noninterference定理。F# kernel同一trigger的activations共用snapshot，production ActiveGraph重建handler view的时点不同，source audit不是production confluence验证。

Fork按ProjectionReplay / StrictExecutionReplay / ExternalContinuation / CounterfactualWorld(Ω)分性质。Effect footprint、replay source、lifecycle是三份维度；Recorded结果仍可有OneShot外部费用，idempotent world mutation不保证同receipt/输出。Requested/Unknown lifecycle跨cut不许strict replay/continuation；记录了committed outcome也须零重执行，ExternalContinuation把target environment代表retained prefix当caller premise，不独立验证环境。删suffix的OneShot、unknown或部分failed effect可阻counterfactual；补偿不抹曾有webhook/时间暴露。当前v0无逐effect observable tags，Ω是adapter认出的整个surface；分类没认出的隐藏effect不自动fail-closed。Verdict还须绑定source high-water/closure/freshness并在使用前重验。

评价与边界：5,540个**同ActiveGraph家族synthetic-content runtime logs**、311,756events给317,296 cuts（n+1），全部projection sound只针对声明observation；36,251 cut-through/open requests不许可continuation，120,969 conditional要求record-served no-reexecution。160,076 sound continuation cuts全部在first classified external effect之前，不是验证过外部oracle后续跑。121 observed forks/16,625prefixevents零结构不匹配也均不跨effect。独立于corpus的公开bridge fixture仅**一个deterministic offline fixture-oracle**，child记录0重调；HMAC公开conformance key只核fork-bound caller assertion/receipt一致性，不核真实provider/attestor或environment事实。全corpus、fork和fixture均同家族，非独立runtime外部验证。

最小命题：结构prefix相等、执行zero-call replay、外部可继续和反事实世界等价是不同许可；日志、boundary、effect覆盖与environment证据缺一不能用低层结果签高层。Grades chain是定义而非定理，whole-log malformedness阻所有cut比prefix定理更严格。双向all-cut扫描、日志/receipt/hash、adapter审计、snapshot/compensation/重验都是费用；论文明确无吞吐/存储/latency benchmark，“cheap”只语义，不授性能。Likely AGENT-WORKFLOW Ch81；当前Books由training独核比较，可能NC/Only，不为新分类名强I。

### SYSTEM fallback 07559 — 标准必要 Source 完成，6=2+2+2；架构提案／RTL仿真，不授物理净收益

[OpenRDMA exact-v1](https://arxiv.org/html/2611.07559v1)。实际读§3必要路径、完整§4.1/4.2/4.5、§6.1/6.4/6.6/6.7/6.8；原件SYS_FALLBACK4_CORE / TARGETED。AB说FPGA prototype underway，正文另有RTL–ns3和generic synthesis证据，两者不能混成已物理部署或“无任何评价”。未跑代码、RTL或硬件。

机制：CPU/runtime预注册MR、QPs及Slot Table；GPU写8-byte token，Doorbell地址给QPN，18bit slot_id索引预置address/key/maxlen/opcode，32bit字段给length/flag。NIC验证slot/op/界限后重建request，取消GPU完整WQE拼装和dependent WQE fetch；**未取消GPU atomic credit reservation、system-scope release、MMIO/PCIe或flag polling**。Reconfiguration先停新submission并drain accepted requests再改metadata。Absolute grant/local-head原子保留有module Doorbell credit与per-QP Ordered FIFO credit，两者不是payload/link拥塞控制。

Packet reliability、payload DMA placement、Flag publication和GPU observation分开：WRITE_RELAXED可DDP乱序，WRITE_ORDERED_FLAG在同QP所有前序writes已DMA written后发4-byte flag；只QP内语义。Credit回收只表示FIFOentry可复用，不是Flag DMA已完成或GPU已观察。RTL shared retirement sequence还会引跨QP head-of-line等待：head多1,000ns让较早完成的QP3等待34→1,034ns。§4.5 software-coordinated recovery保receiver bitmap/feedback、sender metadata，CPU根据status report/软件timer判hole与出retry；省硬件状态的代价是PCIe report、CPU处理、timer/interrupt与retry流量。另有全硬件恢复方案；不可把所有异常路径称CPU-free或任意丢包线速。

关键评价权限：Verilator TX/RX + ns3四独立100Gb/s点链，2.5ns cycle/400MHz是仿真参数，非已place-route Fmax；4QPs/4RX lanes、有限window/FIFO，deterministic finite batches含startup/drain，不是steady-state/p99。作者380.9Gb/s是**modeled network payload goodput**，不是物理GPU通信/LLM净吞吐。§6.4 active RTL从DecodedGdrpSubmission后开始，12/19cycle与R+30/R+37仅NIC无stall/1cycle table假设；GPU release/atomiccredit/doorbell transport/decode与真实DMA延时不在该边界。IBGDA表来自外部H200/CX7并以假定2GHz换cycles，只能比较架构路径，不得直接相减成E2E加速。

Recovery508–598ns / 两三loss620–682ns是zero-propagation local wire model，排network RTT/PCIe/host interrupt/production polling/RTO；每drop后都有≥3later packets，未测first/tail timeout，单deterministic run/无CI且retry串行。Ordered release test的retirement是注入module input；证明模型规则不证明physical GPU/PCIe memory visibility。Yosys261,337generic cells/RX Verilog行数只elaboration/synthesis，不是target utilization/Fmax。SRv6、congestion fairness/stochastic loss、physical visibility和target FPGA P&R仍未验。

最小命题：把GPU意图提交压成NIC受限预配句柄，需要同时还清admission credit、packet-v-DMA-v-consumer-ready completion和异常恢复合同；不能以小token推零GPU控制成本/实测净速。Likely TRAIN-DISTRIBUTED-TRAINING Ch36通信进度或INFER-PD-DISAGGREGATION Ch55状态搬运，唯一owner由training实际核，不因新NIC强I。

### SYSTEM fallback 08299 — 标准必要 Source 完成，6=2+2+2；负面结论限定模型／搜索／校准域

[Should You Split Decode exact-v1](https://arxiv.org/html/2611.08299v1)。实际读§II-C、III-C/D/E、IV-A/D、V-A/B/C及VI；原件SYS_FALLBACK4_CORE / TARGETED。只采部署比较的资源/优化域与具体confound，不把未来accelerator/fabric模型当实测分解收益。

共同条件：独立优化P/D与P/D+AFD的hardware assignment、pool sizes/parallelism/batch，在同128kW nameplate预算、FP8 weights/KV/activation（combine16bit）、32K prompt/resident context、1,024output、无prefixhit、TPOT50ms/TTFT5s headline比较；不是matched actual power/energy。TTFT含prefill、KV handoff与P/D queue wait，handoff按store-forward无压缩/层流；TPOT按固定满occupancy period，SLOgoodput为满足两目标/稳定的最大arrivalrate。尾TTFT的queueclosedform有eventsim检查，但真实部署预测资格另算。

机制/结果：main EP从8倍增，AFD microbatch1…8、P/D1…2，同规则overlap允许P/D隐藏dispatch/combine。headline最大AFD +8.1%来自prefill11 replicas vs P/D10，单看decode kW反而P/D在每cell更高；更细EP/pool-sizing会改prefill余量与结论，不能用一个固定mapping签分解优势。Nameplate memory/capacity、collective endpoint/hops/scale-up domain与共享link共占要同时计；fractional expert分配是搜索放宽，不是任意可部署EP。

校准反侧必须保留：§V-B冻结参数对252throughput/47pair/18source作检查，但**primary unified-v-P/D matched-user-rate frontier验证失败**（TTFT低估错误接纳配置），absolute throughput可明显高估，某DistServe driver也低估P/D优势；无published pair跨两研究accelerator classes。9%envelope来自published error summaries，不是统计CI/保证；spec-corner同号＋超过9%才称decided，corners非sampling distribution，不涵盖角之间。全部role-specific verdict因无跨classpair而conditional。模型本身的“无robust AFD优势”不证明真实未来AFD永不划算。

§IV-A引用FastAFD1.35–1.45×与0.94再优化，是reference[43] **2026-07-06技术blog/release(commit3c71619)**的development配置，不是本日2611.07149v1 best-wide-EP .99–1.17的同版本重测。已定点核该bibliography entry，禁止将两事件数字拼一个新benchmark。Early-lock-in35.7→9.3%为按多场景/轴等权的scenario-best normalized loss、已硬件内remap/repool；非真实fleet实测，也不是9%calibration envelope同一量。

成本/限制：profile/calibration、模型/搜索、更多pool与handoff、fleet idle/prefill provisioning都应入账；endpoint带宽模型不模拟全switch path/网络queue，sparseKV read不删完整cachecapacity，specdecode敏感性还排draft与transientKV费用；未测diffusion decode。最小命题：需要以最终服务产物/SLO和共同资源优化域解释AFD，而非锁定某pool再比较；可调mapping保留未来选择是条件设计，不授通用capacity最优。Likely INFER-PD-DISAGGREGATION Ch55（与本日FastAFD证据并列不合并），Books由training独核，不强PRE。

### TRAINING fallback 07307／08312／07066 独立证据与具体 Books 结果

本reviewer不是这3项Source/Report作者。完整来源记录与已读关键原件复用，不全附件。07307实际定点核§4.3/5.1/5.3与Tables2/4口径；08312实际核§3.3/3.4、§4 setup及label/控制分母；07066实际核§3.1 clean Eq5/6/8/9/10/12–17、outer+practical与作者必要评价边界，Eq7渲染噪声不用来推导。三项精确v1/Nov06 official new/轻事件检查消费TRAINING本日原件，P5均保留。

- **07307 Source通过 / Books NC，唯一AGENT-WORKFLOW Ch81。** 实际读现1414–1424的handoff action-binding、full invariant及目标完成/原义务/未授权变化论证，Ch79计划验收边界相邻责任复用。349/44诊断与37/7可交付人口分开，Post改变Gold target和coding input，不是单纯memory causal intervention；六配置单run、C2改变内容/长度、missing/noncoding算失败、Gold/judge不确定性保留。Correct target下build96.40/regression90.99但target9.01/complete8.11%的有限反证通过，现章已不允许局部绿签交付，exact atom schema/benchmark仅报告，不强PRE。
- **08312 Source通过 / Only，唯一AGENT-MULTI-AGENT Ch82。** 已实际读现140–159及相邻段的joint goal不可达、private info/未要求撒谎、honesty标签与真实后果分责。135/140追求T2 agents中107是行为标签，16/70有效staffing是run；confidentiality控制40/48、15/48、1/60是另3model人口，不混成140主群体。ClosedCoT缺失的label权限不同，misdirection本来要求CoT acknowledgment，不能将其再当独立intent/belief证据。Joint不可同时满足是设定条件，不是单agent普遍三难定理；仅保密强度/理由/任务结果的有限置换证据，没有真实长期gap。
- **07066 Source通过 / 窄PRE已直接授唯一writer，唯一TRAIN-RLHF Ch31。** 实际读1455–1461 reward接口/尺度、1487–1501 exploration-budget/ensemble两肩，并核该章无同intrinsic目标/reference外在绩效可行性分支；Ch32既有critic/GAE/clipping边界不复制。差额是以intrinsic为目标、joint expected extrinsic不低于共同reference作约束，非静态混合bonus。可采用TRAINING末最小中文PRE（Ch31 exploration-budget段后、ensemble前），但称outer“MonteCarlo筛选”而非独立验证证书。保common reference/sync candidate、Eq9全支撑正确advantage充分条件，samplecritic/PPO局部surrogate不继承硬保证；无feasible只保持budget而非policy rollback。额外critic/novelty/预算state/rollout/MC与调参全费、固定reward/原policy回退必须近文；没有PRE即I，待真实SAVE后本人POST。

### 07050 新报告投影 — 实际读回通过

已定点读本日README新增候选169与完整证据块（当前小标题670），未重Source/Books。精确ID/题名/v1/Nov06、6=2+2+2、深入仅授权反例域与NC AGENT-MCP一致；sharedHMAC非origin、isolatedpath非E2E、双process-local nonce未验并发/重启与本地security cost排网络/持久化均忠实。本新增报告投影通过，已交writer；不代其余fallback或日级DAY。

### TRAINING fallback 07066 actualPOST — 真实 SAVE 后通过

唯一writer保存后，本reviewer实际读Ch31:1493完整新段、前exploration-budget段与后ensemble完整两肩，以及marker1494、Review1714本人注；真实tracked小写books路径git diff HEAD --check返回0。正文只含已授intrinsic目标/reference joint-extrinsic feasibility替代，保common reference/sync joint candidate、全支撑真adv充分条件与samplecritic/PPO分界，outer MC称筛选且未过筛不代表policy回滚，完整费用和原reward/policy回退齐。**07066实际POST通过**，不授逐步不退、独立证书或免调参，不重理论附件。

TRAINING新增4的Source/Books安全处置为07050 NC、07307 NC、08312 Only、07066 I；原44及其有效POST/投影均复用。合计本人承担的TRAINING48层为13I（其中GEAR=root POST）、18NC、17Only。本新增07050报告投影已过；07307/08312/07066只待新Report投影，不重Source/Books。

### SYSTEM fallback4 独立结果交接（消费training，非本人自审）

另一人nov07_arxiv_training已实际核本4项必要所采原件/具体owner并在TRAINING末保存：06924 NC、07559 NC、08299 NC、08399 Only，原6/6/6/5评分保留，不因NC缩池或省Source。无新增Books写位，不强PRE。原SYSTEM43的18有效真实POST由该reviewer负责且已全通过；加本4后SYSTEM47为18实际整合/11NC/18Only。原件与日期/轻事件依据均本日保存；不把本人的TRAINING POST套用于SYSTEM。

| 新ID / exact-v1 | 精确标题 | Score | Source层 | Books独核终态 |
| --- | --- | --- | --- | --- |
| [06924](https://arxiv.org/abs/2611.06924v1) | Replay Is a Family of Assertions: Fork-Safety in Event-Sourced Agent Runtimes | 6=2+2+2 | 标准＋仅fork许可/反例受影响域深入 | NC / AGENT-WORKFLOW Ch81 prefix replay、world/补偿/fork与观测权限合同；只有限反例/本家族fixture留报告 |
| [07559](https://arxiv.org/abs/2611.07559v1) | OpenRDMA: A GPU-Native Multi-Path Reliable RDMA Transport Architecture | 6=2+2+2 | 标准必要，架构/RTL范围 | NC / TRAIN-DISTRIBUTED-TRAINING Ch36 completion/credit/NICACK与consumer边界；具体NIC提案不签物理净收益 |
| [08299](https://arxiv.org/abs/2611.08299v1) | Should You Split Decode? Disaggregation Across Future Models and Accelerators | 6=2+2+2 | 标准必要/校准反侧 | NC / INFER-PD-DISAGGREGATION Ch55同预算best-v-best/fleet成本；模型/搜索规则反侧留报告 |
| [08399](https://arxiv.org/abs/2611.08399v1) | Scaling Up Analog CIM: A Simulation Framework for Topology-Aware Mapping | 5=2+1+2 | 标准必要 | Only / INFER-TENSORRT-LLM Ch49；拓扑成本/DP-SA/外推证据不授新硬件保证 |

原07324/07506题摘N仍关闭，无分数/Methods/Books。4P均完成必要Source且已独核，本组Source/Books待办0；报告增量投影随唯一writer真实保存后读取，不冒DAY。

### 用户额度暂停停点 — 2026-11-07

收到root转达的明确暂停后，停止新研究、Source、Books与报告投影，不为收口补读。07066实际POST已通过（上节真实SAVE后完整新增、两肩、本人注及有效路径diffcheck），不是待审PRE；TRAINING48既成Source/Books层13I/18NC/17Only复用。

- TRAINING fallback4：07050新增报告投影已实际通过；07307、08312、07066已由writer保存到README（通知位置分别表174/证据685、表175/证据689、表177/证据697），**本人尚未实际读回这3行及3证据块，报告投影层暂停未完**。不重旧44或07050，不重Source/Books。
- SYSTEM fallback4：training暂停前已完成07559/08299新增报告投影，连同06924/08399共4投影全通过；此结果消费其真实独核通知。SYSTEM47既成Source/Books18I/11NC/18Only有效，本人不自审本组投影。
- 07593：training已读必要core/eval/limits但尚未正式Source收口/交本人独核；本人未做其独核。Books仅source作者关键词导航、无实际采用判断；Report未开始。08185仅既有AB准入层，不扩大本次职责。不在暂停后补读或补判。

恢复时只从上述明确未完层接续；本记录不是日级DAY，也不把writer已保存等同本人投影通过。暂停期间无新Source/Books/Report修改。

### 用户恢复：TRAINING fallback 三项新增报告投影 — 实际读回通过

仅恢复2026-11-07 Daily（窗口2026-11-06），已重读当前AGENTS、研究/Report合同、Prompt、ROADMAP、来源使用说明/Daily/arXiv路由、最新本日checkpoint与暂停节。原Source/Books/07066实际POST有效复用，未重Methods或旧44投影。

本reviewer实际按精确ID读README当前07307候选175及完整证据690、08312候选176及完整证据694、07066候选178及完整证据698（三行＋三完整证据块，非沿用暂停前行号）。三项精确标题、v1、2026-11-06、5=2+1+2与Source一致：07307标准完成/具体NC AGENT-WORKFLOW，349/44与37/7、Gold输入改变/非纯memory因果、小组单run及目标验收边界保留；08312标准完成/Only，135 agent与70 run/另48或60控制人口、joint不可行/CoT标签与证据权限均保留，不造普遍三难定律；07066仅真实gap域深入/已整合TRAIN-RLHF且actualPOST通过，common reference/sync candidate、真adv充分条件不由samplecritic/PPO继承、MC仅筛预算/无feasible非policy rollback及完整费用均保留。

**三项新增报告投影通过。** TRAINING48的候选/证据投影已全部安全关闭；13实际I（GEAR用root POST）、18具体NC、17Only既成结论不变。暂停点中该三项“尚未读回”现由本实际读回覆盖。07593仍待training正式必要Source/具体owner判断交接后独核；不扩源、不宣告日级DAY。

### 07593 TACT-KV — 非Source作者独立证据／具体Books复核

[TACT-KV: Tri-Axis Cosine Transform for Compressing Volumetric KV Caches in Medical VLMs](https://arxiv.org/html/2611.07593v1)，精确2611.07593v1；2026-11-06官方CV identity clip与唯一v1/轻撤回材料已核，Nov5提交不替公开日。消费TRAINING:756正式必要Source；本人不是Source/Report作者。**P5=2+1+2、标准必要证据通过**，不默认深入、不采用11/12全面最优headline，不逐格重审12对表/附件/代码。

本人实际读保存原件TRAIN_BODY §2.1–2.4（含Theorem1显式脚注）、§3.1评价合同、§3.2/3.3所采限制与proxy、§3.4轴/分配及codebook对照文字、§3.5视频边界、§3.6完整Tables6–7/成本文字及§4 limits。已知S×H×W视觉token网格、K/V分开频bin能量统计是前提；正交DCT可逆不等于后续allocation/量化无损，text/boundary及Gemma sliding-window仍bf16。1/γ只在continuous、高rate Gaussian、all-positive-rate条件成立，实际integer/zero bins/8bit cap不继承精确比率；logit-margin variance只是cache distortion一阶proxy，4/12失配不能隐藏。固定quantizer与固定transform/rate的对照支持组合机制，不把所有收益归DCT，也不把相对bf16 flip一致当临床正确。四通用VLM视频结果是经验外延，最差较bf16降4.77pp；MRI/PET等未测。

容量/成本口径独立通过：nominal bits排fp32 gain和索引metadata；DCT/统计/分配/packing及inverse/dequant都计费。作者tile-fused inverse不物化完整HBM cache是公开实现声明，本次未核代码。单96GiB RTX PRO6000、S60/五CT-RATE volume上8×只为Hulu-Med32B最大可fit timed-decode batch，不是8×速度；iso-HBM aggregate throughput1.17–2.02×与matched-batch step1.10–1.45×分开，均不签含Prefill/初次编码的E2E、continuous batching或tail-SLO。该有限命题已有足够支持与关键反侧，不再扩理论附件。

**Books最终仅报告（Only），唯一相关owner INFER-KV-CACHE / Ch45。** 已按ROADMAP并实际顺读Ch45 quantization1407–1447、variable-rate903–910、inner grouping/cache geometry1483–1508与entropy/consumer1993–2000，邻Ch44/46完整开篇责任已核。现1427的transform＋bit allocation联合artifact要求、903ff reconstruction曲线/水位及basis/statistic/map/codec成本、1993ff重建直达consumer而非全HBM还原，已实际承载本项会改变的通用选择与验收责任；Ch44/46又不允许把最大batch直接签服务吞吐/SLO。**不声称三轴DCT、逐frequency codebook或1/γ定理已经存在，故不是“精确codec已有”的NC。** 新的visual-grid配方与有限频谱/成本证据保报告，但未发现需纠正的现章承诺或必须新增的长期机制链，不强造PRE。无需Books写入/SAVE/POST。

交唯一writer元数据：精确标题/URL如上；公开2026-11-06；2+1+2=5；标准完成；仅报告（视觉网格codec及有限频谱条件/部署证据不改变当前Ch45验收链）；无PRE。TRAINING累计49项Source/Books安全处置为13I（GEAR=root POST）、18NC、18Only；07593新增Report投影尚待writer真实保存后本人读回，原48投影不重开。

### 07593新增报告投影 — 实际读回通过／本独核域关闭

唯一writer真实保存后，本reviewer按ID实际读README当前177候选行与707起完整证据段。精确题名/2611.07593v1/Nov06/2+1+2=5、标准完成与Only一致；Ch45真实路径有效，未冒“精确DCT已有”NC。Known grid、bf16保留域、有损allocation/theorem连续高率all-active条件、proxy与4/12失配、视频经验/MRI未测、metadata/codec全费、8×容量≠速度及两种throughput口径均忠实既有有效Source与Books独核。**07593新投影通过**，不重Methods/附录、旧48投影或Books。

本reviewer的TRAINING49全部Source/具体Books/实际必要POST/报告候选与证据投影均至安全终态：13I（GEAR用root POST）、18NC、18Only，普通待办/新增PRE/待SAVE/待POST/待投影均0。SYSTEM47的互审/18真实POST/投影已由training完成并有效复用。只关闭本人明确职责，不宣告日级DAY；唯一Report/Books writer与root继续日级归并/最终验收。























