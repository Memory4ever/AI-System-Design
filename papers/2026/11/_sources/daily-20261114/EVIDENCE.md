# Nov13 BJT 候选必要证据

本文件保留首批的实际必要阅读笔记。下列标题中的“待独核”是保存笔记时的阶段标记，已由 [R3、R6、R13–R16、R19](./REVIEW.md) 的实际复核取代；当前候选、采用命题和 Books 处置以[当日正文 §3–4](../../14/README.md#3-候选与判断)为准。原有书稿 Ch39、Ch54 的实际 POST 在 R9，后续 Ch81 和 Ch56 分别见 R52、R54；后续精确证据复用 R21、R25、R29–R49，不另建投影账本。

## 2611.15126 Host KV — 标准必要层，待独核

评分2+2+2=6。v1，官方Fri Nov13列表公开；submission Nov11 07:12:45 UTC不作为公开日。实际读HTML v1 §3/3.3与§4.1–4.5/§5：必要问题是host收益及其反侧，未读无关附录代码，不声称复现。

机制：planner-only LRU host目录，restore覆盖大于device local coverage时整prefix恢复；restore/prefill/store占同engine，host entry仅完成时可见；模型每role FIFO/最多4 running/单busy，与F6=6 workflows/4 requests每role的cap联合模拟，占用率是输出而非预设。
评价：ATOM+三张卡，Qwen3-8B BF16 TP2 planner+0.6B executor，SDK/compiler/optimum0.10.2、vllm-rbln0.10.2.post2；synthetic fixed-input chain/fork/mixed/burst DAG，不验证agent语义。chain prefix512×64、各32token；fork prefix2048×128、planner32/64、executor128×2，开环arrivals，SLO30s/120s。cohort及client fix分别报告而不合并；calibration701，common702/703，confirmation712/713。
§4.2表2单run overload：B0两个条件SLO22.8→100%、9.4→99.8%；F6自身也改善，所以不能把cap收益全归host。§4.3表3 F6→F6+host fork P50约-20%、P99+17.5/+15.6%；all24绝对latency forecast在15% tolerance，但三次policy contrast错号，绝对误差及格不证明policy ranking。§4.4表4固定judge与新seed端点，仅chain≥11.8%、fork≥18.2% load gain，mixed/burst seed-sensitive未确立。
反侧§4.5：便宜store isolated -38%，serving P99仅-3.1%而预测约-11%；tail等待主要是其他prefill，gap request-seconds不是可移除critical path，host-minus-baseline差额仍未归因。不能将同步store定性为已证实中心成因。输出token序列也变化但isolated restore bitwise exact，作者未归因；host匿名内存peak约85GiB、36GiB pool启动即驻留；energy仅三卡gross board，不含CPU/DRAM。
可采用范围：host restore/recompute依赖执行调度而非容量独自决定，支持此vendor固定stack的局部反证。Books尚未比较，不预写已有覆盖或仅报告。

## 2611.15842 Expert eviction — 标准必要层，待独核

评分2+1+2=5，v1，Nov13官方分组。实际读§1/2/3.1/3.2/3.3/4与直接限制，未以摘要替方法；首轮整文工具截断后的中部用定点sections重读。
冻结OLMoE-1B-7B的reuse router，16层中8层offload，每层64个BF16专家12.6MB各自pinned CPU、GPU cache32；16 heldout teacher-forced序列≤384token、batch1；warm fill copies不计。L40S真实blocking copy约0.51ms，LRU保路由，dwell/static/learned限制路由故必须比较NLL。模型ms/token=c+ρτ只在阻塞copy harness成立，overlap系统应趋max(c,ρτ)。原learned checkpoint不可得，用作者重实现而非复核其已公开head。
表1：LRU38.3tok/s/9.6copy-token/ΔNLL0；dwell16 42.2/4.5/+0.067，static44/3.4/+0.110；没有quality-free的set固定加速。Belady offline trace count4.6，比LRU2.1×少copy但42.5tok/s是公式估计不是实测。每token同时8专家，因此不自动满足单请求Belady最优性；下界与实际15087对14587仅限定3.5%以内。
16未来token oracle恢复96% gap不等deployable predictor：past-count27%，router features32%（4 heldout）且all16 learned/handmade约25–27%。副shard/其他GPU及部分MMLU仅aggregate无raw，不能声称所有硬件原始日志或统计显著；此小固定teacher-forcing范围不外推free-generation或production。可采用命题是switch rate非traffic，保路由eviction有oracle headroom而causal预测未闭。Books待比较。

## 2611.15271 MoE layout — 标准必要层，待独核

评分2+2+2=6；v1 Nov13官方分组，读§3/4/5.1–5.6/6/7。小模型25M–117M、20M FineWeb-Edu tokens、global32×512、1221step、warmup后constant LR。CPU Azure E16s_v3 fp32多gloo进程；fp16单T4至多4进程并非多GPU NCCL。80run：固定seed/data/hparam，9DP/EP布局、新seed、1ULP/threads、dense同active-size control、per-machine rule与resume两时点。最初gradient相对误差<1e-4且同布局bitwise，支持算术布局干预而非随机调度bug。
§5.1 final KL约0.28=seed0.8，92% routing不同，但loss4.576–4.610在新seed4.582–4.626范围；这不能说模型identical，也不能说大模型质量不受布局影响。§5.3最初16step flip margin AUC0.97–1，后期约0.6；near-tie解释初始敏感路径不是全程所有flip。per-machine rule直接影响选择，不能全归roundoff。§5.5 fp32 dense只有0.12seed、fp16约0.58 vsMoE0.81。§5.6 resume10% KL0.12–0.13、84%0.007，但仅两个constant-LR时点，不据此提出普遍safe-switch threshold。
§7明确scale预算远小于production、无TP/PP/NCCL/bf16/FP8，expert-count/size sweep单seed，capacity1.25有drop，不能外推dropless；per-machine balancing在其他大scale可能伤质量。可采用质量/identity/reproducibility三层分离与router near-tie局部证据，Books待比较。

## 2611.16467 SS-HSDP — 标准必要层，待独核

评分2+2+2=6，v1 Nov13官方列表；已读§3.1–3.3/4.1–4.3/5.1–5.2/6.3、Appendix A execution conditions与B.1 workload/software（为数字条件所需定点，不全文附录）。runtime P'与update P的Tw/Tg显式，data tree只有root持allocation、views零拷贝；shard chain保逻辑位置信息但本身不创造共享storage。完整matrix更新unit缺本地fragment时只P2P必要中间量，不要求全main weights/optimizer聚集。
Zero copy需边界/ownership对齐，scale relayout仍必要；first gradient write必须完整覆盖（含zero贡献），后续accumulate，不然stale或丢grad。copy-engine/RMA把transfer与SM reduction分离，不是reduce-scatter完全不用SM；BF16 partial stochastic rounding只对有限范围有无偏条件。专用路径无CUDA Graph replay语义；共享parameter forward必须先注册，SUM normalization显式、gradient缺失不自动skip。
性能：32/64/128GPU八卡一node、固定per-GPU workload，synthetic inputs、GA4/full activation recompute；internalMoE33.8B/8L与dense19.2B/24L 72186token MBS1、Qwen3-30B 48L和MiMo73.5B12L 24576 MBS4。PyTorch2.14+cu132/CUDA13.2/NCCL2.30.7/DeepGEMM2.6.1b2、MegatronCore0.18.2，veScale为作者复现。timing两warmup后6step median；MFU分母BF16peak且modelFLOPs排recompute，不把21.7%解释百分点。SS/Megatron保留quantized weights而FSDP2/veScale按需量化，是机制组合而非只隔离layout。128GPU最大相对MFU+21.7%来自MiMo，Qwen3 FP8/BF16吞吐差<1%，不能宣所有workload FP8收益；Muon paired overhead2.5–4.1%只此配置。公开artifact多数仍future preparation，无代码复现/生产ready声明。Books待比较。
主scaling实验GPU型号Not Disclosed（§6.2另一个BF16 sweep明确8×8 B200，不回填成主实验硬件）；training无serving concurrency/SLO，属于Not Applicable。
补读§6.2负侧小节及B.3：ZeroSM相对SM-based SS-HSDP最小workload吞吐-33.5%、最大+8.8%；此64B200/BF16独立sweep仅固定shard64，15配置每个一次run取warm5后10step median，非10次独立repeat。ZeroSM BF16梯度/FP32 inter-node vs SM FP32梯度，arena/reduction/accumulation也不同，不把差额全部归offload transport或SM占用。

## 2611.14904 SubGPU — 标准必要层，待独核

评分2+2+2=6；v1 Nov13官方列表。读§3.1/4.3/5.1/5.2/5.3.1–5.3.2/7。图cuts必须predecessor-closed，ordered contiguous segments分到不交叠SM pools；同时搜stage数、boundary reuse、SM allocations与microbatch，不把某张示意图当最优配置。
模型机会：GPT-OSS120B decode context/KV32768，32B200 attentionTP8DP4/MoEEP32设定，finite-grid heuristic search不是全局最优proof；不同前沿点可改变sharding/batch/microbatch/stage，2.2×per-user与1.9×per-GPU是matched axis模拟前沿不是同配置端到端实测。
硬件只一B200 emulates per-rank，TRTLLM1.3.0rc22.post1，global batch2048，virtual communication以3us+payload/900GBs建模endpoint工作，不能声称真实32GPU fabric。原生kernel+Green Contexts两stage macro跨滑窗/full-attention层，四replay；36layer iteration降低10.33%，DRAM71.8→83.6%而SM active85.9→71.7%，说明SM利用率更高不是必要目标。分stage单kernel residence反而更久，不把overlap收益等同每kernel变快。
必要边界：batch小无流水填充，compute-bound已充分利用无机会；microbatch可损L2 residency和weight reuse，模拟未充分包括launch/sync/transition/failure成本。precision未在本次必要段披露：Not Disclosed；无用户serving SLO/accuracy验收，不将layer replay作production推理加速。Books待比较。
补读§5.2.1–5.2.2/5.3.3：前沿明确“不意在预测measured execution”。准确timing是20warmups后三轮×100无instrument graph replay，14.970→13.424ms；四replay是Nsight200kHz利用率采样，不能混成timing重复数。

## 2611.16180 Cairn — 标准必要层，待独核

评分2+2+2=6；v1 Nov13列表。读§3.3/4.1–4.3/6.1–6.3/6.7/7。将跨server相同artifact与model-agnostic setup分开：前者model+GPU/engine/compiler/lib/options fingerprint immutable SWMR pool，writer flush+completion才publish、reader invalidate，无跨host硬cache coherence；后者已初始化CUDA warm-container只消耗一次，不切换model复用；replacement从未初始化CUDA的zygote fork，后再各自initCUDA，失败fallback spawn。CUDA Graph capture过程绑定，仍每process做，不声称共享captured graphs。
两server是同host VM emulation，各RTX A6000 48GB/8cores/64GB，96GB shared pool读取22.4–22.7GBs vs pinned25.3GBs，磁盘image NVMe4.9GBs。ServerlessLLM port至vLLM0.20/Ray actor spawn；六模型1B–14B，cold start固定16prompt/greedy8tokens，清VM/host pagecache及local compile cache、重启store但另server已publish pool，因此4.1–5.2×只暖共享pool/本地冷，不是集群第一次见model。单start11–21s，baseline57–85s。Qwen7B warm24%/pool53%/合78%，体现组合非weight传输唯一成因。
代价：idle warm+zygote2.9GB host（PSS1.8）、264MiB CUDA context、单CPU2.5%；初始write-through load长22–23%。§4.1 fallback不阻deployment不等从不会更慢，首次publish开销需保留。本文没有真实CXL多host/fabric实验，也无代码复现；§7源码承诺publication后发布。此必要结论不采用未读§6.5 stream64%摘要数字，Books待比较。

## 2611.16219 GC-MoE SM120 — 标准必要层，待独核

**历史快照，不可援引：** [v2](https://arxiv.org/abs/2611.16219v2)已整篇撤回，以下分数、证据和拟采用全部作废。

评分2+2+2=6；v1 Nov13列表。读§3/4.1–4.2/4.3的swap与scale小节、4.5 batched-pull、5.1–5.3、6.1–6.5/limitations，支持采用主命题不声称所有rewrite/optimizations已实现核验。
SM120把FP4weights置register A、FP8activation B做warp MMA，scale packed-word byte immediate直接选；data/scale同arrival barrier，no tmem/twoCTA/cluster multicast路线不能直迁SM90。三role为dispatch/compute/finalize，两Green contexts default dispatch6SM；programmatic edge只让consumer入场，per-expert ready才是真data依赖。grid residency按实际threads/dynamicSMEM验，不合拒graph以免gridwide rendezvous死锁。epoch equality+doublebuffer与尾rendezvous假设same-order calls，不能解读无同步。relay copiers占computeCTA并可在HBM-bound负载侵蚀收益。
8RTXPRO5000 72GB PCIe，GC0.6/FlashInfer0.7.3/ptxas13.2.78；GLM5.2 H6144/I2048/E256/k8，DSV4.1 H5120/I2304/E384/k6；同prequantized FP8E4M3/MXFP4与routes，capacity256/rank，SwiGLU clamp10；10warm windows/30timed×100replays，maxrank的per-rankmedian。仅MoE operator microbench，无整model quality/tokenSLO。18point mean speedup对DSL1.522、Cake1.387；GLM batch256对Cake仅1.017（约18us）因HBM权重stream饱和；fusedshared mean1.388且大batch优势缩。effective bandwidth/FLOPS由latency派生非独立测量。
94case/752rank checks通过：routed vsBF16 cosine最低0.976/0.977是量化误差，crossoperator0.99999976不能改名BF16无损；shared残差另核。几何hand-derived非全局搜索、occupancy rewrites绑定ptxas行为，换compiler须重验；单node PCIe/一个sharedexpert，multi-node未测。代码和GPU未执行，收益不当生产兼容证据。Books待比较。

## 2611.16248 MegaOps — 标准必要层，待独核

评分2+2+2=6；v1 Nov13列表。实际读§2.1、2.2接口主体（未逐行采用helper示例）、2.3/3.1–3.3/4/5.1/5.2/5.5/5.6；截断2.3已定点完整重读。
同步对象是独立于kernelCTA tiling的data tile，producer累加semaphore，consumer达到映射target后读；当前仅支持一个input/output同步对象，需暴露kernel-tile坐标，irregular extents/targets由用户函数给出，不是任何黑盒kernel零改动。AsyncStream roundrobin多stream，wait-kernel让先launch者先拿资源的策略依赖所观察CUDA CTA scheduling，不能从该原文宣跨未来GPU形式无死锁。N并发kernel cap+延迟release，symmetric pool exact-size/earliest-free与相同GC次序/peer进展标注，防任一peer尚读被回收；user annotation是前提。
graph-level调prefetch/CTAremap/SMEM padding/stages/stream数而非逐kernel最优；SMEM padding调admission可牺牲同驻，迭代单参数预定集合只profile前几同构层，不是全局最优。实现Triton/TritonDistributed+PyTorch symmetric memory，依赖CUDA Graph。
评价：CUDA13.1/PyTorch2.11，单A10040SXM/L40/H10080与4A100/8H100(NVLS)，denseLlama/Qwen0.6B–70B；short128prompt64out，long1024/1024，offline singlebatch、各5runs median。vLLM kernel不同所以保no-overlap同system隔离；H100短decode对vLLM平均1.27但overlap增量1.21；长singleGPU对VDCores遇KV index crash不能作优势ratio。对specializedThunderKittens某配置仅0.89；multi8H100decode1.11、prefill1.18对vLLM，AR-vAGRS按batch选择也参与变化，BS1AGRS仅0.72–0.90AR，非一方案统胜。缺graph tune某case>10%退步。无online arrival/concurrency/SLO/质量统计验收，precision在本次必要段Not Disclosed，不把operator/predefined offline图净速当服务保证。Books待比较。

## 2611.14848 Tideway — 标准必要层，待独核

评分2+2+2=6；v1 Nov13列表，读§4.1–4.4及lazyduplicate/selectivewriteback小节、5.2–5.3、6setup/baselines/workloads/6.1–6.2/6.4/7直接限制。
RAM/VRAM unified directory区分duplicate与last-copy，promote后RAMcopy先标可回收、free→duplicate→eligibleLRU，hot少量可双驻；VRAM-only victim只有RAM free/replaceable才D2H保留，不为此挤走另一RAM-only。Prefill anchor保RAM reusable、streamingwindow吸收SSDscan，decode释放anchors并收回staging/workspace；slots复用release/ready事件分开。Piecewisegraph隔离CPU读router/查directory/IO边界，attentionprefix/router/expert三段固定地址，sparseattention保持eager（pad候选width可改行为）；warmup snapshot/restore KV，不让capture污染live state。H2D/slotIDs/expertsgraph同stream依序，host入队不等copyready。
单RTX5090 32GB/32coreAMD/251GiBRAM/8TB SN850X，PCIe5 H2D57.6/D2H57.3/bi102.1GBs、SSD6.8GBs，driver580.126/CUDA13/PyTorch2.11/Triton3.6；Gemma4-26BA4B/Qwen3.6-35BA3B BF16、DSV4Flash0731nativeFP4，RAM16–128GiB。270static configs4K–128Kinput/128–2Koutput及8TraceLabcoding session回放。FreeToken v0.1.2经作者扩SSD、llamacpp67a17c1，SSD-LLaMA/FlashMoE为机制重实现非原checkpoint代码。相同model/RAM，未披独立repeat/uncertainty：ND。
staticE2E最快baseline平均1.97×、TraceLab1.20–3.14×；TTFT均2.40×与decode1.61×只此单PC回放，不承诺concurrent用户SLO。stepwise ablation先memory1.23、再async/pipeline1.36、再graphs1.36，总2.28不是单独memory收益；graphs不改善TTFT。persistentbuffers/table<3%VRAM、warmcapture几秒、SSD只读（victimwriteback到RAM），KV预留后才expert slots，联合KV/experts与多请求admission仍未来工作。未核代码或GPU复现。Books待比较。

## 2611.17206 PACER — 标准必要层，待独核

评分2+2+2=6；v1 Nov13列表。读§4.1/4.2/4.2.1–4.2.2/5.1–5.3/6.2 firmware结果，首轮工具截断4.2.2及setup后定点重读；未采用6.1硬件实验数字。
短kernel与1–2ms firmwareDVFS错配，跨GPU不同clock状态可抖。DPE hardwarecounter回归面向高切换activity及microsecond响应是另一机制，不与firmwarePACER混成同一部署收益。PACER按batched-token buckets离线profile topK覆盖>50%runtime，取各kernel有效clock p90的max作cap、majoritymemoryclock作state；在线epoch tokens EWMA α0.3查表，不是学习到全局最优。固定cap不能压compute-intensive sprint太低，模型/shape/kernel组成变更需重profile。
单node8MI300X experimental system、rocm/vllm latest(ROCm7/PyTorch2.9a0/Ubuntu22.04.5)，singleGPU BF16 offline与TP8 FP8 online分开。在线500LongBench fixed-seed prompts、Poisson0.1/0.2/0.3QPS、prefill-decode分离仅prefill指标；405B avg8894prompt、DSV3.2 4528、Mistral128B11112；SLO按idlemean×2为4.62/2.08/2.08s。vLLM精确commit/onlineoutput预算/独立repeat与不确定性未披，ND。
§6.2 dense405B medianTTFT改善9–12%，0.3QPS SLO72.6→78.2即+5.6百分点非6%通用倍率。Mistral median4–5%但P99可不变/退（长request diminishingreturns/排队）；DSV3.2 MoE碎kernel cap接近default、median最多1.2%，不能宣所有MoE电力优化无价值。offlineTTFT表不等上线吞吐/energy收益，DPE与PACER未自行实现或GPU复现。Books待比较。

## 2611.17097 Optical Broadcast Memory — 作者标准必要已备，尚未独核

评分2+2+2=6；v1 Nov13分组。读III/IV/V/VII与IX-A/B/C及operating-point/placement/workload/power/sensitivity小节；第一次截断VII与Cluster/Systems后定点完整重读；没有光纤/ASIC/集群实现或复现。
开放line替ring每pass从weightserver重读，放弃recirculation省read的潜益，解除全模型必须塞loop的长度约束。hierarchical tap让每signal经过P+n而非Pn个tap/amp，ASE噪声/OSNR与所需3R仍是硬约束，不是无限无损broadcast。只读weights经receiveCPO送activation-stationary compute；KV/partials/activation仍本地或同chassis HBM，不是删除全HBM。无buffer stream必须每weightsegment compute跟得上stream，global平均有余力不能救已错过的dense段；slack按共享broadcast最loaded unit的总KV context预算而非最长request。
纯分析80k H100-compute-class、10k×8chassis、128GBHBM3e3.35TBs、denseFP8 1979TOPS假定GEMMeff0.85，3.2TBs optical/accelerator、NVLink400GBs+8us、collective仅1/16exposed均model条件，不是真H100修改卡。405B/GQA、Maverick、DSV4Pro FP8/MXFP4；LMSYS拟合lognormal总context median664/sigma1.2clip32768，outputmedian200/sigma1为作者假设；2000decode steps×2seed只placement模拟。
各system选择自身throughput knee(3%内最小R≤2048)，非同batch或用户SLO；equalKV与full128GB两比较分开。equalKV下splitportMoE DPA+EP的DSV4Pro1.57×吞吐/0.58×energy，而dense405B约0.96×/0.90×；wholemodelstream可只有0.25–0.47×吞吐且energy更差，不能照摘要写全面优于HBM。基线扩192GB时原DSV优势消失到0.96×；placement/skew与GEMMeff敏感，energy每token由假定static/dynamic/laser/DRAM/refresh成本模型构成，非功率实测。Books尚未比较，不能预NC/I/Only或将模型correctness作硬件可靠性保证。
