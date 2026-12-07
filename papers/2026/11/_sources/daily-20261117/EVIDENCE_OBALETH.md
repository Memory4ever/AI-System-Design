# 2611.18145v1 — communication dependency IR and transport lowering

Compiling Specialized GPU-Initiated Networking；精确题名另实际核本日official Atom RAW_arxiv_topic.gz中18145 entry，不采HTML错误title“1Introduction”。

exact https://arxiv.org/html/2611.18145v1 / RAW_html_18145.gz，Mon16身份/准入既有。2+2+2=6：device-library局部调用看不到compute产生/复用关系→token依赖+QueueIR把提交/发布/完成分开编译、受transport能力约束重排→依赖可见范围与复用声明可改变NICordering/issuecost。实际§4–6完整/Alglisting/T2–3、A/T4/A1–2/T5–6、C/D必要短文字；未A3全doorbell细节/E全表/实现或复现。

Endpoint是独立opstream/transportqueue，跨endpoint无序；aftertoken仅同endpoint建立order，未指定链mutuallyunordered。senderwait仅source可覆写不receiver保证；receiverwaitsignal≥epoch仅先行payload可见。strongsignal携transfer依赖，standaloneweak不替payloadfence。保证本身是作者接口声明，未形式验证全部runtime/weakmemory；不补可执行完整RDMArecipe。

Tier1编译单调用/Tier2看到compute+communication和静态shape/predicate；tritonout-of-treeplugin TTIRoptim后/TTGIR前，编译cachekey含transport/plan。QueueIR backendagnostic schedule但capability决定pass，非N×M-free通用语义自动正确。框架pattern另声明consumer reads/livebound/count/reuse，对opaquecompute不能编译器凭空推断。

Batchsameendpoint/noblockingboundary一reservation+doorbell；coalescing独立链延后宣布，publicationordering把所有payload排前仅orderedqueue合法。mlx5remoteatomic/fencedwrite强信号，EFAunordered无atomics先retirepayload再signal额外RTT；peer copybarrier+systemrelease另路径。singleissuer仅endpointindex对actualgridinjective，A2必须runtimeassertgrid，不能任意删atomics。

Completiondistance声明不是观察推断；选interval受reuse/queuedepth/transport偏好共同限，kpower2最大16；epochelision只≥epoch语义且后信号cover先payload，可能晚k−1，不适等peerkernel。predicatedwait可能queuefull等永不poll，singleissuerreclamation主动消费CQE；offdefaultdoorbelldeferral NICbound反慢。Producerbarrier要正确追踪stores，inlineonlyconstant小payload/scalarstores；这些是受限pass非任意异步融合。

Frameworkvalidcount排padding、uniformlivebound跨rank才多variant，无uniform只max；storageplanning消费域缩小，deadcomm只无consumer；fanoutprofile仅B200CX7，unknown/decode1lane。更少buffer/pack不证明消费者schema/全部kernel相同，需adapter事实与actualmemory验收。

实验H1004/nodeNVLink/200GbIB CPUforwarddoorbell，B2008/node400GbGPUdirect，MI355X8/node2nodes400GbRoCE partial；CUDA12.6/13.0，Triton3.8，NCCL2.31.2/2.32.3，NVSHMEM3.4.5而新版H100更慢，DeepEP2.5。micro5interleaved≥1000iter/200warmup/median，flagpayload计时后验不是形式全raceproof；in-kernelglobaltimer与hostCUDAevent不同。低latency/smallmessage强，大≥1MiBdeviceAPIswithin4%；纯stream1CTA NVSHMEM更快，Tier1genericregister255而非所有方案都低。

Passwaterfall与removeone双向控制有限，coalescing关闭也disableordering，不能分解唯一独立因果份额；EFA实现无完整eval，AMDpreliminary不授全backend性能。

Qwen235BA22B BF16 EP16/16B200，samevLLMexpertkernels/CUDAgraph/dualbatch，128GSM8K/rate1/2/4naturalEOS；answer5.66/6.50/8.10vsDeepEP7.31/8.29/9.29，TTFTp95376/312/311ms却劣192/218/201，correct123/124/120vs124/120/122非等效或无损认证。先独立FP32reference验证不替实际全部任务qualityCI。请求率未saturate，不最优deployment，2TP8replica longreport吞吐2.4×。30BFP8单node不同配置不合并倍率。fuseddispatch实慢.78–.93BF16/.44–.82FP8；64tokensDeepEP可1.7×更快。收16GiB/45%KV相对未planning，不是45%胜DeepEP（within5%）；Ling1T3steps packet/GPUtime非整请求结论。

JITcompile/profiling/bootstrap/endpointregions、CPUhelper/queues、pack/reduce/最终状态消费与全模型质量费未被micro倍率免除。未核图像素/代码或productioncompatibility，硬件SLO/全负载准确率NotDisclosed。Books具体owner待比较，不预I/NC。

## Ch49具体差额/窄PRE（待root共享写位）

实际Ch36 579–633 device接口/strong-vlocal完成/Purlin分层及交接，Ch49 616–632完整device编译/ASCENDEVOLVE/SyclKittens/ParallelKittens已读。通信语义Ch36已有，不重复创造sender-vreceiver知识；编译器由tokenchain/endpoint与reuse声明决定transport合法发布重排/延迟完成的差额，归Ch49执行plan owner。拟SyclKittens2610.04277完整段后/“多GPU融合还要联合选择…”前单段，Ch49仍root保留，未授位不SAVE。

> 通信代码生成还可以把依赖与复用事实交给专门IR，而不只搜索不同的put/wait排布：用token表明同一endpoint上的先后关系，将源buffer可覆写的sender completion与远端payload可见的publication分开，再把复用距离和目标transport能力带入提交计划。[一条受限通信编译分支](https://arxiv.org/html/2611.18145v1#S5)据此合并相互无序的链、在有序队列上把payload放到多个发布信号之前，并只在源复用和队列容量允许的间隔等待完成；无序transport则可能必须先完成payload再发信号，不能照搬同一重排。单issuer也要由实际grid到endpoint的单射及运行时边界支持，框架声明的consumer读取范围与reuse不是编译器自动发现的真值。编译产物应绑定这些事实、transport和shape版本，声明或平台语义未闭时保留原提交/等待与成熟库。JIT、队列、host辅助、所有数据布局与数值/端到端回归均付费；小decode消息的局部优势伴随大消息收敛、融合kernel反慢和首token尾延迟退步，不能用更少doorbell或寄存器批准全服务净速与同步正确。<!-- source-family:SF-2026-ARXIV-2611-18145 -->

本人note拟：`SF-2026-ARXIV-2611-18145` — Daily2026-11-17；Compiling Specialized GPU-Initiated Networking exact-v1§4–6/A/T4/A1–2/T5–6/C/D必要，2+2+2=6。只token依赖/endpoint与声明reuse→transport受限发布/完成编译差额深入，不重复Ch36语义。保ordered-vEFA/issuergrid/capacity/声明可信域、小payload-v大payload与TTFTp95/fused反侧及JIT/host/全费用；未核artifact/形式全正确或复现。Ch49共享窄位需root协调，PRE/SAVE/fullselfread/同solePOST仅后到真实层，不预I。
