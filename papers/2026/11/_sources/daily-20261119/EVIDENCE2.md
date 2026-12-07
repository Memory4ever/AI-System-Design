# 第二批必要证据（作者，待独立复核）

## 2611.22746 LaFlash — 标准必要已读

exact-v1 §4/5.1–5.4/6/7.1–7.5/8实际必要。CDA以state amplification缩activeconcurrency、留dormantKV，非容量一律扩batch；200msP90TPOT限由分析估计、P50footprint分配非真实尾SLO保证。Request-exclusive blocks保持write locality，session分组均衡active/context、slowpage均摊而fastpage吸收不平衡；HBMbuffer/短活低reuse不下沉、groupFIFO/后续writes适应状态，不消除旧placement与滞后。

两trace-driven simulators（Python logical与HBFSim扩展）、AIConfigurator compute/TP/EP/DP成本，非GPU实装QLC-HBF测量。3platform/model配对A100/QwenCoder、4H100/MiniMaxM2.7、8H200/GLM5.1，4HBF替HBMstack容量/BW假设强，QLC4/6/14/14us由数据/专利缩page与Graycode投影并3.5×planes，非现货介质。Qwen缺真实FreeInference时用SWEtrace+外推humanpattern，dormancy>10min逐出。Recompute/EMA千倍“hardware cost”为解析latency估算不真实time/energy。

Mapping对照sameQLC/CDA可支持相应配置取舍，但fullstack7×等混容量/policy/mapping，不归单机制；longdecode/短chat收益较小。QLC endurance1000PE与FCR/WARM三年→三天retention假定10×延寿，10.9years推算非寿命保证；readretry/retention degradation仍futuredevice问题。45nm400MHzRTL行为阵列控制校准/Genus综合+CACTI不是实片，94%footprint靠HV尺寸估算且慢code更多planes可能不fit。§7.5 prose11.2KBmetadata与Table6 host28.3+7.5KB不一致，均不采用为精确开销；支持机制有限不追全表解释。所有驻留/写回、group/table/FTL、CRC/refresh/介质维护与独立质量/系统回归仍付费，未核代码或复现。

## 2611.22483 Manufacturing Differential Sparsity — 标准必要已读

exact-v1 §4/5/6.1–6.4实际必要。Referenceforest child/root Gaussian coupling保每candidate marginal，但联合相关、elitediversity/探索仍变，不能说CEM分布/质量完全不变；固定强coupling目标距离退1.218×，adaptive在后期variance小才开，小到大groups折中roots与diversity。Meananchor对独立population合理，forest改变sampling创造更近parent，非仅利用天然时序相似。

Exact只指staticinputscale INT8linear的code differences与INT32 addback；跨GELU/LayerNorm/softmax/residual先重建再requant/re-difference，INT8相对bf16仍量化损失。Parent-first schedule保referenceoutput/inputs ready、split重row减少tail；mean/rootstore、largeDINOmean80MiB不fit时rootswhole/独立group均计费。Term-serial9bitdiff/4lanes/28bitaccum与共享weightlookahead不能授任意shape无overflow/无限parallelism。

LeWM四task与JEPA/DINO PushT、permodeltasktuning→heldout选择有限成功率CI，Reacher/JEPA/DINO有负差，不用未显著叫等价。ASIC cycle simulator1GHz、TSMC28nm synthesis/PrimeTime switching、64MiBSRAM/25.6GBpsLPDDR同nodeclockmemory/equalarea对照，非实芯/robotdeadline。Equalmultiplier大倍率与equalarea1.28–1.80×分开；Deltoris TwoRoom/Reacher bitcounts从别task估算非独立测，raw/meananchor可比dense慢。JetsonThor实测FP8/all300batch/CUDAgraphs、idlepower扣除，与ASIC模拟INT8不同数值/技术，不授等质量硬件因果；DINO Thor快2.3×明确保。只采用plannercoupling与parentidentity/硬件状态预算共同设计，不授通用规划无损/具身安全，未核全proof/代码或复现。

## 2611.22086 HyCoInfer — 标准必要已读

exact-v1 §III/IV/V-A–G实际核心。CloudGPU losslesspassthrough与edge一次RVQ迁移边界分开；per-endpointqueue/BW、unique transferID+prompthash、layer-ready等待完整batch，donecount不让partialcache消费。GPU mainthread提交kernels、encodestream+backgroundD2H/serialize/network不等无限隐藏；idleFPGA仅计算prefix，GPU仍完整prefill、只传suffix，双方ready取max，新增重复prefixcompute计费且繁忙关闭。

PDpartition以profilethroughput粗平衡，requestdispatch charproxy/normalizedload/capacity+SLOfeedback阈值，并非硬admission时限保证。RVQ可截嵌套depth、每layercodebook/10bitindices+FP32scales/shape共同解释，不因indexbpw低就同payload；reconstructedKV随后正常decode但仍lossy，fixeddepth qualityoffline table非逐请求质量保障。

Llama3.1-8B-Instruct、2–4V100PCIe32GB与一U280/FlightLLM（其kernel量化模型）、vLLM connector，100/500/1000Mbps为rate shaping非真实WANlatency/loss/故障。4workloadsTTFT不同门+统一100msTPOT，goodput按request非tokens；collab多一FPGA，相对cloudonly非同resources纯调度。QualityARC/HellaSwag/MMLU/Wino另域与实际summarization/longdoc端到端不互授，8–16stages表面2.5–5indexbits排scale。六pairedCNNprefixrun只小setup，不授其他model/FPGA/大pool；acceleratorpower估energy排host/network/codebooktraining，unresponsiveGPUretry是机制说明非faultmeasurement。未核代码/复现或productionSLO。

## 2611.21677 Chimera — 标准必要已读

exact-v1 §III-A–E/IV/V实际核心。Buildtime mode mask/lanecount/channel/floorplan与runtime command切operator不同；HBM master只SLR0、remote lane经ProxyPorts维持HBM clock，以SLL/relay换全die资源，不是任意多die免费带宽。每lane独pseudochannel，read-onlyexpert从四tier入HBM再SEND，nextlayer专家提前预测miss仍阻对应SEND，不以预测直接改真实router或授质量无损。配置联合实测memoryrates、每SLR LUT/FF/BRAM/CLB/SLL预算；预算来自旧prototype P&R、仅筛候选，最高估31lane仍routefail、30lane成功是设计反侧，不给预算充分可布线/全局最优保证。

U280/TAPA/VitisVivado2023.1、8LLM10designs、A8、最多4Kcontext，实际WikiTextdecode3roundmedian/差<1%；有限PPL/MMLU相近非逐输入等价。3090/A100 vLLM batch1/sameweightbit但不同算子/量化/hostoffload路径，GPUcard NVML与FPGA rails均非全host/tier能耗。Context512/256out与八长度分别，FlightLLM contextND、Edge128thtoken、LUT-LLM RTL单block无LMhead，不合并为同条件净速。代理端口反侧、samelane/不同SLR配套和extraresource/metadataprofile/P&R/hosttransfer全部计费；尚无prefill、并发/服务SLO或其他board证明，未核全实现/实板复现。

## 2611.22171 Readie — 标准必要，PDF补实验缺层

exact-v1 HTML §3/4/5实际核心；§6只有六claims且引用空，不能视为实际实验。正常`RAW_pdf_22171.gz`14页后仅p7–10 §6.1–6.7必要恢复。Historicalimportclosures量依赖、memory/restoretime、residualimports，选小snapshot集合而非每code独占大image。Closure限定候选、greedy facility location非全空间/全局最优，restoretime线性fit/依赖后additive测量为近似。Freshinterpreter测sys.modules/import/RssAnon、pagecache清；同rootfs gVisor、ASTimport识别/动态依赖仍可residual，TTL同session共享globals不等跨tenant可复用语义。Monkeypatch等importsideeffect需排出snapshot，免使未import的request受影响。

PDF真实setup：Ubuntu2×48coreEPYC7552/1TB RAM，每sandbox8core/8GB；规划15299/validation1821/test表1559，性能图实际1535，未擅补24差额原因。Same15GB storage的per-request8GBLRU+7GBpackages、remote miss20ms/100MB/s，对Readie33snap10GB+5GBpackages全local，是完整存储/分发配套非纯optimizer收益；无storage约束per-request279GB的init0.23h vsReadie20GB0.22h，不能叫单snapshot总更快。OOD832人工生成未知requests基线可先知生成snapshot是optimistichypothetical；restorelocality/缓存条件保留。

§6.5 Agent Haiku5.5单trajectory/task后replay code，DA419/DS408/Infi257与provided16/12/5包环境；9.1×init/1.3×E2E只该code-replay对照，不是live Agent重新决策质量等价。§6.6 domain“20×”是costmodel而非所有实测。MILP100点1h未解没有最优groundtruth，kmedoids比greedy在planning最多7%改进、validation9%以内为有限比较。预分析、profile、规划/建snap、存储与miss fetch/restore、剩余imports/真实执行都付费，未核实现/复现或任意package安全。

## 2611.22296 SpecSearch — 标准必要已读

exact-v1 §IV/V/VI-A–D/VII实际必要。Memory/roofline模型筛可行候选，GPU-specific overhead先初始化；fullcalibration对实机测量查表动态选择draftlength、AR/SD与precision，非预测式全局最优。Qwen3-4B+DFlash单配套、4GPU5090/MI300X/H100/L40、12workloads/3seeds/360calibrationruns每GPU，15.7GiB budget为限制模拟非实际device物理容量。更多可用KV/batch与短draft/AR切换解释配套吞吐，不外推所有target/drafter或production arrivals/SLO。

学习器rank8LoRA Qwen3-4B+8choicehead仅staticpolicies；§IV-C写2train/1val/1test而§VI-C fourfold剩3train口径不同，不自行统一split。HeldGPU H100 mean5.95%与个别moderatebatch更大gap，不能称所有GPU找到最优；calibrateddynamicpolicy不能传给staticpredictor。MagicDec static/no-refill/BF16KV对vLLM continuous/paged/不同precision是整套系统对照，不纯mechanism。FP8target表AR也慢不独归verification；FP8KV/target有lossyquality义务，形式质量容限不等已有跨任务无损实测。未核全部appendix/代码/复现，采用仅硬件/并发/输出长度与配套成本联合选型的有限接口及反侧。

## 2611.23228 Spool — 标准必要已读

exact-v1 §3.1–3.4与5.1–5.5实际读。固定每层输入后GDN/SSM transition affine，缓存block的(A,B)按chronological非交换composition，从fixed-prefix anchor重建retainedwindow；segmenttree降低reconstruction次数，但append也需更新O(logW)ancestor并做矩阵composition，不是常数免费。BF16存(A-I)residual避免nearidentity对角舍入消失，不等整个网络精确重跑：retained coefficients由原先带过期history的前层features产生，仅移除直接recordedtransitions，不消除所有语义影响。KL约.04在所测1024expiredframes基本flat是实验观察，非任意长度/模型统一误差界。

Tailfill只把liveKV成对填expiredholes、更新token→slotmapping，position/mask仍按tokenidentity；dense page可释放但partial尾页仍占。RoPErebase必须所有cachedkeys含prefix与新query共同坐标shift+对应旋转且mask/values不变；slot换位与position改写不同，multi-axis各subspace也须一致，实数等价非数值bitexact。未读全proof/代码或复现。

在线A10040GB/GH200/B200/B300按model选不同device，5个主要VLM×4benchmark首5小时；onequestionbusy时dropquestions但framesbuffer不丢，online quality含少漏问题的latency收益，非纯表示能力提升。Offline全benchmark（35B/122B仅5小时）移除实时压力，均分接近不是equivalence/noninferiority证明。Componentablation0.8B/9B/NemotronA10040GB，segmenttree比naive多2.25–4.37GiB、降低frameingest4.7–14.8%，KVfill部分回收；非总memory减小。保TTFT与完整answer/time/资源费用分账，未证明全模型遗忘旧history、无损、任意无限在线稳定或productionSLO。

## 2611.22238 Context Has a Price — 7分成本/质量反侧必要域深入

exact-v1 §2/3/4/5/6/8及Limitations、R patch-scoring直接限制已读。输入分uncached/cached与output三stream按参考price vector计价，非真实API invoice/全部sandbox费用。Own-cache按同run上一prompt tokenLCP的理想化计数，不含provider eviction/expiration/write charges；旧未留tokenIDs runs用min(serverhits,previouslength)近似。并发condition相同prefix交叉热cache使serverhits不再是condition自身属性，实测去除污染可显著放大证据包成本premium；必须独立run/cache或归属hit而非沿serverbill直接归因。

添加固定retrieval证据包减少搜索但每轮重复输入付费，相关性control不是长度control可代，localization提升与bugresolution不同。删除旧observation使后续suffix一次失去cache，未来每轮只省被删token的discountedprice；固定actions的break-even只记直接账，真实agent re-fetch/延长run可能吃掉收益。Rollingmask/summarization在便宜cache与无discount计价下可翻转排序，model/scaffold也影响；同价结果不可推广所有API。Mini/SWE scaffold、Loc/SWEVerified、Qwen为主的local7models/关thinking/stepcap不同人口，taskpairedbootstrap非全run独立。Preregistered仅作者内部记录，非公共独立注册。

关键质量反侧：local/official均评分tracked working-tree diff，可能漏staged；related audit漏1–4%、submitted与working-tree约四分之一不同，未按complete base-relative重算。故几pp质量/noninferiority与samepatch官方harness一致性都需限定，不能认定完整agent patch质量保持；成本token流结论不受该评分遗漏直接推翻。Gold selfcheck失败/缺report按对应pairedsubset，不混local/official分母。Cost不含完整wallclock/硬件能耗，fixedaction replay“直接/行为”是accounting split非纯因果，剩余request估计未授最优controller；必要新证据是价格/缓存归属与行为人口共同限定context管理收益，未核代码或复现。

## 2611.22019 CPTC — 标准必要PDF已读

HTML404后正常`RAW_pdf_22019.gz`38页；只读PDF p4–6 (§2hardware要求/§3.1–3.3)、p9–14 (§4.1–4.3/5.1–5.3/6)，未默认全proof/全部appendix。两个16bit乘积取top bits求和产生非均匀近triangular索引，以少量tail条目表示少概率远尾；127逻辑codepoints镜像为64byte E2M5table，只在对称histogram/table条件下fold，非所有distribution都免费对称。非对称可令一个系数0改table，通用scalar可表示命题不等给定target无损。State跨K-bit code sliding、tail-biting两遍Viterbi成本O(T2^L)并有backtrace，表还需offline Lloyd生成；write-once/readmany摊销而非随意在线重写免费。

iid三seed及Gaussian理论MSE/effectivebits不等所有模型任务质量。Llama3.1Instruct8/70B在同YAQA只换codebook/noFT，KL/PPL三RHTseeds（70B HYB部分one seed）、zero-shot仅seed0；KL改善不等显著taskaccuracy改善，acc大致同noise，Qwen混合模型只preliminary。合成correlatedGaussian双operand matmul-aware table非真实层部署quality，KV/QAT/activation仍futurework。

Trainium4 decode作者称timingclosed/RTL对goldenformal、nativepercycleparity，非本地硅实测；encoder明确cycle-level pre-silicon模拟。Tableload/config与stationaryweightload共同消费packedlayout，block不跨tile、整word与partition约束仍在。GPU/CPU是linear layers decode+matmul/batch1，非全请求；L40S CPTC速度0.98×INT4、H100 L16只有0.62×（L10table0.79×），CPU K4约INT4但部分更低rate未更快。2400×encoder优势拆32×更浅等quality search和75×fusedengineering，后者不属codebook独占。保硬件支持/格式/质量与完整费用分账，不授普适更快、现货nativeunit复现或生产SLO。

## 2611.22947 Kernel Reality Check — 7分比较/反侧采用域深入

exact-v1 §4/5/6/7及C成本/D失败域实际读。同harness/hostmodel/dtype/batch，warmup后CUDA同步wallclock、peakallocated、100run平均；A100 ViT≤304M/GPT2≤774M，FlashAttention2.3.6、FLA chunked/recurrent Triton比naive与旧FA1的基线变化真实重要，但不授最新所有硬件/多B模型排序。Naive无KVcache的对照不能解释cached autoregressive throughput；recurrent state仍有prefill/generation memory优势，drop-in与从头训练GLA/BASED/hybrid不同命题，不推翻后者。

质量是DeiT/DINOv2 pretrained转换distillation，YFCC15M非原DINO corpus；method-specific stable recipes与调参仍不同，差距不是纯attention表达能力反证。DeiT-S三seed只支持该人口，非所有scale重复；“99%softmax accuracy”是相对top1比例非逐输入99%一致。LARA++以proposal mean替随机采样、按querysimilarity贪心k-center而非连续chunk；C=N/k选择使cluster成本二次，不是普遍线性。两阶段layerwise替换/全模型adapt、更多landmarks质量较好但细粒度ADE20K/小模型/16landmarks明显反退；只vision、无causalLM/verylong实测。

C表受测DINOv2-L batch8 FLOPs少却launch3→344、DRAM traffic proxy168→2109MB，proxy非实际带宽counter或整机能量。更多smallgather/argmax/scatter增加成本；clustering占43%–60%isolatedforward，不能由低FLOPs宣称净速。64K+图虚线为超16K或OOM外推，不认证实测长窗。最终只采用baseline实现/phase、质量恢复配方与完整成本三轴必须分验，以及有限importance-sampling proposal设计，未核代码/复现/任意模型质量或服务SLO。

## 2611.21974 Beyond Bitwidth — 7分具名域深入已读

exact-v1 §3/4/5/7实际读；采用域是mixed precision归因/实际部署资格，非全部代码或benchmark复现。Qwen3-8B36层共144fused qkv/o/gate_up/down，模块内拆QW4/KVW8使loader shape assertion，故搜索边界是runtime fused module而非抽象任意权重。B200/vLLM0.29/PyTorch2.11/Transformers5.16、原生Humming INT2/3与Marlin INT4/8逐module核weighttype/activationpolicy，不凭kernel名证明packed精度。weight-loading allocated delta排KV/runtimeactivation，不是peakHBM；strict5.98GiB为研究要求，不是行业线。

D80保护24modules+INT8head dev最强、final反退；D81独立diagnostic1998/selection5052/final5168，finalgate4798、report-only370不同人口。BF16逐module恢复排名只是proxy，不等实际INT8保护、收益非加性；language/reasoning排名不同。A81 NVFP4A16body+46INT8modules+INT8head在作者final全部study gates过且相对W4A4优势缩小（selection3.4pp→final1.4pp），但同时改activationprecision，缺同body/no-W8及random46 quality控制，不能归selectedallocation因果。实际W4A16+head的loading headroom可由smoke证明，不授其未测质量。Korean-heavy calibration的diagnostic改善未迁移，heldoutreasoning退；INT2所有测grid generation looping不证明INT2普遍不可能。

32shortprompts/batch1/forced256out的TPOT与TTFT不同取舍，无concurrency/longKV/peakmemory或energy。单model/GPU、边界通过很窄，pairediteminterval非重复build稳定性；SEL/FINAL同recipe/calibration/code却SHA不同，checkpoint未保，未测rebuild质量variance。冻结规则/hash只能证明作者流程说明，不授bitwise复现；无公开checkpoint/no product release，不把更高quality当普适更优加速。所有校准、选择/复建/加载、训练与质量检查计费。

## 2611.22844 Graph superoptimization transfer — 标准与设计反证局部已读

exact-v1 §2.3/3/4.1–4.3/5.1–5.5/6实际读。Ascend910B3/64GB每kernel1000iterations，torch.allclose tolerance检查（本笔记不转录经math删除的数值）；formal verifier只在encoded operator-equivalence rules内验candidate graph，不证明所有浮点/后端实现。MatMul/softmax用现有手写Triton参考，RMSNorm+MatMul/gatedMLP用DeepSeek生成参考，后者非专家最优同强度baseline。形状变大MatMul可慢127.6%/186%、FNN慢51.5%/151.8%，fused全部提升不抵消反侧；不是图越复杂就越差。

根因分析为受限证据：CUDA-oriented tensor partition缺UB模型、grid64多于40AICores但matchinggrid仍慢；Triton backend缺CUDA resolve_tb_fusion等价pass与specializedonline-softmax，sameIR不能继承samekernelstructure。部分候选后续compiler失败，search/verificationCPU成本也不neutral，未提供完整LLM服务/搜索摊销收益。具体采用仅“图可移植/形式candidate合法不等搜索空间与lowering优化可移植”，非Triton不支持Ascend或自动图优化无效。未核代码/复现。

具名会议早信号：header与官方`https://oasis-ai.flagos.io/2026` program为Nov1 exacttitle/author，search返回14:10–14:25；当前直接原件`RAW_22844_conference.gz`为正常JS shell，web open无readable正文，已取所链mainJS无精确title/slide/body。会议/接受不等公开正文，未取得更早核心，不冒称全球首次；按当前官方Nov18论文公告处理v1，不遍历会议/历史版本。程序身份信号与论文公开日期分账。

本日arXiv第二16项已R9准入；本笔记只写真正读过的必要层，不把下载/AB当正文审阅。全部未实跑论文代码。

## 2611.22967 CodeReel — 标准必要已读

exact-v1 §3.1–3.3/4.1–4.6/6，及直接约束key soundness的S2 Determinism/normalization实际读。新增不是一般memoization，而是renderer配置内、按drawing commands+状态/资源bytes构造shift-invariant frame identity；normalization只在已刻画rasterizer等价域合并，hash collision-free与frame无random/time/history依赖是条件。Unsupported interfaces无key全render；readback/非2D全draw，3D不reuse，非生成视频缓存。Chromium canvas历史通过每capture前resize清，Remotion禁subpixel历史；有限双render检查不是任意程序确定性证明。

Checks/verdict优先，render按recent5-build passrate带开发prior选择idle-priority并跑；失败回答时取消当前render但保已核frame，think-time后台render可由下build打断。新版本只按自己的key准入旧frame，不继承旧失败build verdict；不是发布任意speculation或回滚外部effect。Exact reuse释放CPU，blocking schedule可能多付CPU，二者收益分开。

1080p30fps/CPU软件rasterization，4/8/32cores、每core2GB；70topic timed test每session/system一次，topic2000bootstrap非独立多seed重复。Rebuild warm pipeline相比Sequential还共享resident browser/voice等，不拿57.9%全归本机制。32core相对Rebuild wait0.64、reuse-only0.94，verdict-first-onlywait0.69但CPU1.12；8core reuse-only0.86更明显。1,023,902frames/355pairs无stale只验该人口，32time-shift edits4films为局部紧致性；similarity高SSIM仍漏edit。Real-agent Claude26pairs/16topics、untouched14pairs与Codex12pairs/6topics不同人口；LLM blind faults CI含0不是质量等价检验。Film与scratch逐frame一致只认证已交付输出条件，不认证用户目标正确、3D/GPU render或生产服务SLO。未核代码/复现。

## 2611.22206 TAILROLL — 标准必要已读

exact-v1 §V-B/C/D、VI-A、VII-G/H实际必要读取。Chunk边界检查weight-update/termination/migration，request registry换目标后以prompt+全部已生成tokens re-prefill重建KV，不传远端KV；source按正常completion释放。双poll freeness/late-tail override、一次迁移/near-budget取消、目标headroom reservation与re-prefill成本门槛协同；不是只换dispatch策略，也不为一般asynchrony消除engine内bubble。迁移保生成序列是作者机制说明，未独立复跑确定性。

910C两16NPU节点、bf16 Qwen3-14B/32B、默认4个TP2 rollout engines与8FSDP训练rank、vLLM prefix caching；工作负载分别是replayed length distributions、人工尾部、CodeAgent trace与native AMC12，不把multimodal长度回放说成视觉模型能力。基线同build且monitor开、各机制off；startup engine-speed probe剔首两step后comparison，AMC12 full8K arm略过作者skew阈值保留，不能都叫完全匹配。Rollout-time/bubble改善与完整training-quality不同，native AMC12的termination40step/one seed不认证一般无偏GRPO。

§V-D明确“partial retained”“loss masked past last token”，§VII-G/H却说partial output masked/excluded fromtraining loss；保留原文冲突，不能自行合成统一loss recipe或把terminated trajectory当然当有效完整样本。只采用有限migration/control与termination tradeoff：2%/5%cap在作者AMC12受限人口改善time/reward，10%cap反而time比baseline高9.3%（703.7vs643.9s）且reward0.758，原因未隔离。300step live reward全配套0.761vs0.763非termination单独贡献。re-prefill额外tokens约5.2%/9.7%、poll CPU与wallclock分开，chunk微测0.2%不含全部费用；startup2.3s未计，terminated-but-masked token已生成仍付费。未核全代码/其他版本，不把未统一的loss支持用于Books正面配方。

## 2611.22280 XM-Sparse — 标准必要已读

exact-v1 §4.1–4.4/5.1–5.3实际分界读取。融合kernel把resident tiles排前，TMA取remote selected KV到双shared buffers，与dequant/attention重叠；refill保原quantized bytes/scales，消费者在ready/完成后读取，不是仅提高外部容量。另将complete K-index pages offload至pool，双staging跨层预取；partial page仍驻留，入batch检查HBM与按前一decode step时长/实测copy bandwidth估出的transfer budget。GPU生成逐transfer DMA命令，CPU仍poll pinned counter并批publish/ring doorbell，非完全去CPU。Semaphore只在command checkpoint暂停，inflight segment继续，非即时抢占；KV retrieval与MoE collectives优先。

2Xeon/2TB DRAM、8B300各268GiB，4decode+4memory-bank，后四实际约1TB；更大容量由重复映射同物理内存模拟，非24TB独立真实内容。DeepSeekV3.2/GLM5.3、FP8weights、attentionDP4/expertEP4、16K–1M LongBenchv2输入/128输出、hotbuffer4K/TopK2048、resident60GiB。Realtrace matched-batch meanTBT与peak-throughput选不同batch分开；peak受固定15%miss与round-robin expert-routing模拟限制，非真实生产SLO。GLM128K的1437.9→1849.3 tokens/s/GPU同时batch109→209，不能写同batch纯kernel加速。小batch/高miss/更小hotbuffer消融只支持相应配置；不授prefill、尾延迟、独立质量或无损实测。

具名早稿定点：`RAW_xm_early_blog.gz`（REQUEST对应，抓取Nov19 22:44+08）完整官方核心为Oct19。它保留HiSparse selection/cache-management/prefetch，K-index仍HBM，fetch misses先入HBM；synthetic prefixes/fixed20%miss/prefetch disabled，4+4B300及24TB modeled capacity。故memory-tier集成与该早稿吞吐不冒本窗首次；本次拟保留的是fusion直接shared-memory消费、K-index offload/staging及GPUcommand/CPUbatchpublication/priority-checkpoint这组明确新增机制。论文声明preserve sparse semantics不等独立lossless质量验证，未复现实现或实机性能。

## 2611.23053 SPICE — 标准必要已读

独核对照补充：结果single seed，不授统计稳定或真实WAN/worker-failure收敛保证。

v1 §3/4.1～4.4及Tables2/3/Fig3～6。只传sender displacement不能在不同receiver起点重现parameter gossip；SPICE传sparse absolute endpoint，把选中坐标的error feedback折入endpoint，各receiver相对自己round-start模型形成pseudo-gradient，再按coordinate实际贡献者平均（未传不算0），用outer Nesterov。该表示不需要每个新peer持旧reconstruction state，故能变peer；parameter ordering、shard layout、chunk索引仍须一致。完整密度/零残差回denseGASLoC，不能把所有compression方法说成无法动态拓扑。chunk4096、索引12bit每pair3byte仍要付index/pack/unpack。

quality是local-update/message simulator可到128副本，不是128GPU跨地训练；134M/551M/OLMoE1B7B、FineWeb2.70B/11.01B/26.05B、Llama2 tokenizer/seq2048/global1024seq，method各调peakLR/outerLR/momentum，训练搜索不是等费。Table2 SPICE依旧不及exact DDP loss，较其他decentralized扩副本退化较小，不授无质量损失。CHOCO完整graph较昂贵，fixed sparsegraph可匹配payload但mixing不同，这不是唯一公平通信拓扑对照；固定globalbatch扩副本会减localbatch，peercount也随增，不能独归sparsity。

实测时间另用TorchTitan/单机8RTX A6000+Linux namespace/veth/tc netem/NCCL socket禁SHM/IB；1/2/5/10Gbps cap是每副本aggregate send/recv，不加WAN latency/故障。equal wallclock时SPICE多训step更多tokens后loss较低，不是equal token quality。island实验3/3/2，A↔B各directpair带宽只5～10min降至500/100Mbps，workers/control仍活，非worker crash/真实断网。windowed deadline只收完整贡献、自身fallback，86% healthy吞吐不证明该缺peer/stale人口长期收敛或质量；更大peer覆盖受共享bottleneck限制。吞吐是training aggregate、无servingSLO。最小采用是endpoint/error-feedback身份与变peer邻域的耦合、同bytes时peers/density取舍，保DDP精确集体与denseGASLoC为正常替代。
