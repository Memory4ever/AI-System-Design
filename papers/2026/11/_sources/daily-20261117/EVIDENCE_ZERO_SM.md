# 2611.18075v1 — Zero-SM NCCL

Zero-SM NCCL: A Systematic Guide to Designing and Deploying SM-Free GPU Communication；exact https://arxiv.org/html/2611.18075v1 / RAW_html_18075.gz，Mon16资格既有。2+2+2=6：kernelcollective占SM与compute争用但streamordering简单→CE/CPUproxy+streammemory完成无SMdata movement，代价转host/固定延迟→释放SM不能推净速，须把readiness/completion与图replay状态/通信竞争共同验收。

实际完整题摘/III–VI、IVB独立补回首轮输出截断段，全部必要design/scope/TI–II/主要结果解释；未核code/artifact/运行。支持纯搬运AG/alltoall/gather/scatter与put/wait，不支持AllReduce/RS arithmetic，NVLSreduce只是future。无SM指不发SMkernel，不是无HBM/NIC/CPU/CE争用/不需同步。

同streamready后才让proxy启动，RDMAcompletion依plugin保证payload先于remote signal；本地done/sourcebuffer可复用与远端wait/实际consumer另分责。序号防旧迭代signal误放；graphreplayexpected值固定不能照搬，使用graphprivate set/reset/ackflag额外操作，不能被重叠capture共享错位。对称注册buffer/window与lifetime仍前提；producer未完成不能因descriptor已queued发包。未验证故障恢复/seqwrap/任意graphconcurrency全正确。

Scaleup CEcopy+stagedsignal，streamwrite不能直接写peer，sameGPUselfcopy默认SM须切CE，localcopy吞吐可能劣；multicast包括self降低effectivepeak，大message可转unicast。AGreadybarrier/data/completebarrier不能只保remotearrival。hierarchical按rail/chunk收即scatter但最终outgoingcomplete+localbarrier仍等，pipelinedrail/tuner明确未released，不称NCCL2.32.3现成全部能力。

GB200NVL72 18nodes72GPU一NVLink域，与B200NVL8每8GPUdomain不同，跨node不必scaleout。400GbpsNIC，NVLink5 900GB/s/dir，driver580.178/167；基于NCCL2.32.3+未发布features。4GiBbulkAG714–746GB/s、128–512MiB后胜sym，1KiBCE25–29us慢SM12–18；busbw跨node换算可超nodeNICpayloadrate非突破链路上限。

Micro10trials/SD不等训练confidence；MSCCL++禁止fallbackNCCL与某72GPU大小无validresult，不能泛所有实现失败。Overlap replay来自productionshapes而非production端到端，QwenMXFP8/LlamaFP8全chain、4runs×8rank×30trial配对；3.9% residualmemory争用仍在，选高占用GEMM强调压力，不能将33→4%直接等training提升29%。

E2E12FSDP/7PP recipes分别测不合并；32/64GPU,15–405Bshapes，405B B200仅96layer/GB126，DeepSeek16expertproxy而非原全部专家，MXFP8/fulliterationgraph需逐recipe身份。三pairedblock同nodeallocation rotatedorder+warmup，mean/SD不外推CI/长训质量；全arms统一allocator shim避免GB hostunmap artifact，不能拿未shim生产环境直接套。FSDP onlyAGchange，其它reduction仍SM，PP改rendezvous为onesided不仅SM资源变化。

FSDP最大3.5%vlegacy，vs更强fewCTAsymmetric混合，hostbound/Qwen235B可输；B200issue77–86us vs5–7us、GB26–41vs11–17，不能称无CPUcost。fusion不覆盖fast rail导致退步。multicast被最拥塞destination牵制，TP偏载可unicast更好/alltoall均匀压力可multicast好；不以单messagebusbandwidth选全部路径。

PP最大14.9%主要移除sendrecv rendezvous，深PP/largebubble有空间，shallowPP2 B200Qwen32B−3.9%，deepinterleave322transfers固定hostcost抵消。recv预分slotring按warmupdepth，sender还普通buffer→registeredstagingcopy，不能说无copy或无限enqueue。$/15Ttoken节约是云价与固定recipe线性估算非真实完整deployment账，2800GPUhours仅所报measurement成本不证明长期收敛无影响。

5V其它RL/KV/异构vendor应用未测，不继承B200实际收益；CE数量/highfanout/CPUproxy核心/图额外signaling与注册/调参和全训练费用保。Books具体owner待读，不预NC或整合。

## Ch36具体差额/PRE

实际owner读取overlap共享资源完整链、consumerGPU CE+SMreduce、TCCL与memory/session完成三段交接。已有CE分工与completion不冒缺失；新为纯搬运把同步也移出SM后stream→CPUproxy/RDMA→stream消费前沿，以及graphreplay固定wait值不能沿host序号协议。这是可解释的runtime接口差额，不把最大BW/一般少SM写成新原则。拟consumerGPU CE/SMreduce完整段及marker之后、残差改依赖段之前一段+note。

> 对纯数据搬运，还可把同步一并移出 SM：节点内用 copy engine，跨域由 CPU proxy 驱动 RDMA，再用 stream-ordered memory wait/write 连接源数据 ready、传输完成与后续 GPU 消费。[受限 zero-SM 实现](https://arxiv.org/html/2611.18075v1#S3)依赖对称注册窗口及后端的 payload-before-signal 顺序，不让 descriptor 已入队替源张量就绪；规约仍需另找算术执行者。普通 stream 的递增序号也不能原样交给重复 replay 的 CUDA Graph，因为捕获的固定等待值可能被上次信号满足，图内须另保本次 set/reset 与确认状态。这样释放 SM，却增加 host issue、proxy 核心、固定信号延迟和 CE/HBM 竞争；大搬运且 GPU-bound 才可能摊薄，深 pipeline 的额外收益还可能来自移除 rendezvous，而非只来自空出的 SM。图/窗口生命周期、并发流量或净 step 收益不合时，保原对称内存 kernel、两侧握手与显式等待，不由 zero-SM 名称批准无争用、任意图 replay 正确或统一加速。<!-- source-family:SF-2026-ARXIV-2611-18075 -->

本人note拟：`SF-2026-ARXIV-2611-18075` — Daily2026-11-17；exact-v1III–VI/TI–II必要，2+2+2=6，stream→proxy/RDMA→consumer与graphreplay信号生命周期差额深入。保puremovement非reduction、pluginpayload顺序/注册、hostbound小消息反退、pairedblocks/代理模型/shim、PP rendezvous-vSM与估算成本；不授所有NCCL2.32.3特性已发布、reduce零SM或全图容错保证。未核artifact/代码或复现；PRE/SAVE/fullselfread/same sole POST依本日实际记录。
