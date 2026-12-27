# 本日系统/检索必要证据（作者）

## 2610.37442v1 CRISP — 作者有限标准必要，待独立核

**2026-11-04日期复查重开，禁止当前采用：** currentabs明确相关ACM DOI10.1145/3795866.3844472；据此具名线索取得publisher Crossref原件ACM_37442.json，同精确标题/publisher ACM，published-online及published均2026-10-26（date-only），created Oct21 16:01:31Z。v1正文页首也绑定同DOI及MobiCom26 Oct26–30，但conference会期本身不是首公开证明。ACM官方doi页web读取真实403，不伪装看过其正文或无发布。此online publication信号早于BJT Oct28，不能再仅以主LGOct28new1412当全球首公开。作者已暂停POST/I并通知root独核；两段只本人pending写入，不应记本日正式整合，待确认窗外后精确撤回并保真实归属日恢复线索，不修改其他日期。此前必要机制独核仍有效，不因日期重开重做全部Methods。

root已实际独核同题/DOI的具名Oct26 publisher公开信号及ACM正文访问403；无法据元数据证明proceedings和arXiv两稿同义，也无可核本窗新增事件。因此本日确定当窗池不采用，本项单一日期/版本外部保留；2026-11-04已只撤作者刚写、尚未POST的Ch49两段和本人note，原14452/37386及sharedrepresentation全保，限定diffcheck通过，无I。全文/必要记录/ACM原件全保，移除文字可从原source和本节拟采用域复查，不删原来源。恢复条件：取得精确proceedings正文、作者对应稿或可区分本窗新增机制的官方新报告事件；只定点此项，不重跑Oct26或移动其他日报。

实际[BODY_37442v1.html](https://arxiv.org/html/2610.37442v1) §3.1–3.4/4.2–4.3/5.1–5.5/A1–A5必要。§3按calibration activation×gate乘积幅度排neurons，同permute gate/up列与down行，fullwidth只是代数相同、truncate有损；highest-score-k不是全局taskloss最优。Offline按已路由expert combination频率tier分full/full、dominantfull/auxhalf、dominantonly，dominant由mask各expert的PPL∆定，不是routerprob最大。只当前layer router返回后排knownwork，不能凭后层预测预取未知路由；同layer聚合完才下一layer。宽先计算/窄先后续I/O允许部分overlap，示例fullcomp.8ms<halfIO3.8ms明确不能全隐藏，batch其它readywork只是可能条件。

§5 Mixtral8x7B top2与DeepSeekMoE16B top6；4090/24GB+64GBhost PCIe4x16、JetsonAGXOrin32GB UMA，刻意限制expertcache10%–50%导致offload；不是自然OOM工作点或全部model驻留同费。ShareGPTinput128–2048、输出长/batch/seed和完整precision对照未明确披露，不从动机Table1的4bit推所有评测同dtype。ISO expertmemory10%–40%支持局部width取舍，A5 75%IO下asymmetricPPL4.02 vsboth75%4.18，非所有质量严格匹配。Cold条件accuracy retention94.7%（10%events），不能由全平均97.4%宣无损；跨domain metadata可掉2.7pp，refresh回.5pp附近只是3域所测。Energy按平台telemetry/generationtokens，非一律整host或生产tail。FIFOvswidth3.4/5.5.3支持有限后routing顺序收益，不授任意topology或greedy全局最优。

必须保原件内部口径未闭：§3.3两expert/pair lookup与C(n,2)，没有给top6组合的完整扩展；§3.3.4典型.6/.3/.1+halfwidth算平均读量降13%，§5.5.2另称tierIO降58%，不拼成同budget结论。§4说2048C4校准，A4.1说1024，前者约1h/后者48min；各表不同组合占比也不自修。拟只采用top2已路由pair、同排列prefix宽度与partialoverlap机制，不照完整DeepSeek64/top6 recipe/精确总收益。A4 one-time48min/metadata<2MB/schedule48.1us等为作者口径含时段，非免费或已复现实测；源码只willmadeavailable，未核代码/复现。支持与直接反侧足够，停止无关references。

日期窗口Oct28；所有正文精确v1原件在本目录。标准/深入指作者已读必要内容，不自动表示独立或Books完成。

### 37432 / 37230 / 37176 日期、去重与当前说明核对

三项当前官方abs及全部history已读：37432唯一v1为2026-10-27 15:43:30UTC，37230唯一v1为13:38:44UTC；cs.DC官方Oct28段分别[145]/[146]且无cross-list标记，确认该日new。37176 v1为Oct27 13:02:53UTC，cs.IR官方Oct28段[144]无cross-list；当前v2为Nov02 09:52:12UTC，Comments只写7pages/5figures/CIKM2026 accepted/code/reproducibility，不含撤回、纠错或安全警告，不由版本数字虚构实质变更。采用精确v1，未倒记v2。arXiv当前相关ACM DOI 10.1145/3799682.3840116实际触发定点核：ACM网页工具不可读，出版者Crossref原件ACM_37176.json同精确标题，published-online/published均为2026-11-06、created为Nov03；不构成更早公开正文线索，也不据Crossref声称当前已正式发表。没有具体更早正文线索时不无限追查。对papers/2026/10各README只查三项精确ID，无既有匹配；未读其他日报内容。

首公开口径为官方Oct28主类new联合唯一v1身份，非将Oct27提交日改名公开日。三项实际Books PRE已由root通过，37432按当前block input/output区别修后通过；实际SAVE/POST另按后到事实。

37200 / 36434 / 37033 / 37358同法定点核：各当前abs唯一v1及提交Oct27 13:20:13 / 00:30:00 / 11:10:26 / 14:55:58 UTC；主类Oct28new分别cs.DC[147]/[150]、cs.AR[73]、cs.IR[139]，均非cross-list。当前Comments仅36434列20pages/5figures，另三无纠错、撤回、勘误或修订说明，无更早正文线索；精确四ID在papers/2026/10各README无匹配。37358的必要与具体NC已获root R11通过，日期待root独核；另三完整PRE通过，实际SAVE待后到。JustGoal保持原3+1+2=6，初版提案误写维度已修，不因总分相同静默改reach。

## 2610.37432v1 — 标准必要完成，采用接口须独立复核

原件[BODY_37432v1.html](https://arxiv.org/html/2610.37432v1)；当前abs称Morph，精确v1正文内部称Flex，标题/ID一致但命名不一致，不补造改名事件或已核代码身份。采用机制不依赖品牌命名。

§4.1–4.2：prefill聚合全部token的hidden，每block request-level top1选Attention/SSM后固定整个decode；训练soft weighted双branch，inference hard route，不能说无训练token-level动态切换。配对预训两branch，结构pruning对齐宽度、KL重要度选source layers；冻结共享embedding/FFN/norm，仅调branch和gates，cost regularization只是layercost surrogate。

§5.1–5.2：shared FFN/norm保packedbatch，仅在branch分开compact，最后merge；load-aware cost predictor每model–GPU profiling，GreenContext16SM粒度分128/132SM，两CUDAstream/event同步，不是CUDAstream天然隔离或免费调度。§6.1–6.2：outer radix按text prefix，inner radix按leading layer-choice history；首次分歧前inputhidden才可复用，从分歧block及后续重算，保alternative paths；保存inputhidden/terminalSSM、需要时恢复Attention KV。按layer-cache预计复算价值/字节与earlydepth优先淘汰，不是相同text即cache等价。

§8.1：单H100SXM80G/Xeon8458P，ShareGPT90K中10K样本fine-tune1000steps/4096len/batch64/BF16，λ.2。六任务ARC-E/C、PIQA、TruthfulQA、CNN/DM、PubMed，质量各backbone比较不能当同模型算子唯一因果；TFLOPs省略norm/activation/softmax，不是wallclock。§8.3同checkpoint各engine、4.4/14.5/61B（61B FP8），sharedarticle-prefix混合负载，batch4.4B8–64、其余4–32；up3.87x限该强复用/批量矩阵，不支持在线arrival/SLO或未知prefix分布。§8.4 w/o batching/context/coord对照支持分工；prefixhit43.4vs18.7%是有效命中口径，非通用生产命中率。outputlen/SLO与独立运行不确定性未披露，不补。未来task条件变化时prefillgate不能重选，cache分支膨胀/重算/训练与profiling有费；未核代码或复现。

## 2610.37230v1 — 标准必要完成，采用接口须独立复核

原件[BODY_37230v1.html](https://arxiv.org/html/2610.37230v1)。§3.1–3.5：先冻结候选/node/capacity/eligibility快照，再给session-node三元lexicographic value `(decayed cachecredit, binaryready, tokenfootprint)`，不是三者任意加权或公平/SLO最优。age decay半衰10s为调度参数，不等trace描述拟合时常数。Toolreadiness用已完成优先，合法定时hint优先history，history均值加有限样本margin、global/default5s；1s horizon/30s刷新，overdue只临时probe，不永久ready。AppA明确margin不是单call校准coverage。

§3.5/Eq7及AppB算法：capacity cost向上、capacity向下取整，DP只对frozen discretized value问题exact，可能排掉原连续可行解；cache-equivalentnode聚合是planner维度压缩，不搬物理KV。异步worker超预算回BFD，应用前live-state重新验capacity/eligibility，exactplan不等线上实时最优。规划obs不改变engine实际cachevalidity/eviction。

§4.1–4.4：DeepSeekV4Flash两node×4H100、Qwen3-32B四node×2H100、GLM4.7一node×8H100/TP，SWE-Lite/MiniSWE、QwenSWEverified、DeepSeekTerminalBench2/ClaudeCode；任务latency含tools，meanTTFT/TPS，非统一P99SLO。12组合headline各指标分别挑bestcompeting基线，不能拼成单setting三全胜；Qwenverified128workers latency比ThunderAgent高2.5%。同32worker ablation DP/BFD与readiness/cache分责支持局部净收益；35可恢复snapshot中DP6改善/29打平，非所有决策都有优化增益。32worker10,967tool预测MAE.410s，非任意tool校准。precision、完整输入输出len/质量和successvariance未披露，不补。AppI第三段明确exhausted searches与fallback execution未计时，所报work/run <0.12%不是完整CPU/planner overhead或端到端调度税。AppB fallback与revalidation、AppA margin边界已定点读；不要求遍历无关附录。

## 2610.37358v1 — 设计反证深入必要完成，拟具体已有覆盖

原件[BODY_37358v1.html](https://arxiv.org/html/2610.37358v1)。§3–4：每题只搜所属QASPER文章、paragraph/heading/caption单位，Keep=allMiniLM dense top30+crossencoder top10，Hybrid=BM25/dense RRF(k60)+同reranker/top10；图表正文未必可见，captionhit不是数值证据。Baseline六feature的ridge估`Delta=HitHybrid−HitKeep`，不看gold做部署特征；article-group CV挑threshold.031，unitized penalty.02不是时间/费用。

§5/6：train split240文章dev、60文章heldout188题/169evidence可评；预测先冻结，随后答案探索已看过heldout，非第二未触test。MLX Qwen3-4B-Instruct2507-4bit，12K证据characters/256outputtoken；两fixedarm289uniqueprompts，共376records，adaptive复用所选arm输出不是第三独立sample。同家族LLMjudge+仅局部assistantreview，无独立humanvalidation。10K articleclusterbootstrap只量文章人口条件不确定性，不量judgeerror。

§6.1–8：adaptive46/188触发、realize4rescue/1harm，always5rescue/2harm，二者78.70% Hit10。utilityCI adaptive−keep[-.0114,.0385]、vsalways[-.0021,.0328]含0。correction181pairedscore均值1.127vs1.127，differenceCI[-.029,.024]；faithfulness仅128共同非abstain且略低，无“已证明answer无收益”的结论。142少hybridcall不等75%总时延，1814.409s是aggregategenerationcost非policyE2E。拟采用命题仅：retrieval hit/触发调用份额不自行认证answer correctness/faithfulness/净效用，应共同审计label/denominator与全费。

实际owner比较：AGENT-RAG，Ch76 `文档结构、查询改写与答案核验必须分层消融`（现136–142）已分retrieval/reader responsibility；`Retrieval Router 选择的是检索系统，而不只是文档`（1267–1287）明确实际finalaction、latency/failure-slice与downstreamanswer联合验收，heldout增益消失不升级routingauthority；`Iterative Retrieval 的 Stop Policy 要看 Marginal Utility`（1356–1362）明确utility而非表面quality、错误stop与多检索成本及校准fallback。三者完整承载本篇经证据收窄的长期命题，本篇frozenridge实例/单位penalty不构成需要新增的通用机制。拟已有覆盖、NoChange，不加Books diff；须root独立必要+具体owner复核。

## 2610.37176v1 — 标准必要完成，采用接口须独立复核

原件[BODY_37176v1.html](https://arxiv.org/html/2610.37176v1)。§3.1–3.2：低degreeHNSW邻接很短、listoverlap上界低，reference-chain额外跳转/元数据难摊销；选择offlineEGB IDpermutation（相对KaMinPar熵差<1%但原Rust集成方便），inversemap bitpack，sortedgap邻接StreamVByte/offsetEliasFano。Adjacencylist对齐入口，stackchunk解码，图与vectors一起重排使hotpath不翻ID，仅最终result回originalID。邻接codec lossless不等ANN搜索exact或semantic retrieval无损。

§4：Rust/kANNolo，同logicalHNSW/M32、不同efConstruction按dataset；SIFT、MSMARCO densePQ+rerank、CoCondenser sparse、privateeBay product各自固定targetAccuracy10=90/94/98%，比较达标最快configuration。XeonSilver4314@2.4GHz，32physicalthreads；bits/edge明确含所有level邻接、offset、optionalinversemap，非整库或全RAGmemory。EGB offline permutation占build3.5–30%，不是免费更新；Zeta更小但某workload27%/14%慢，SVByte略多bits换latency，SIFT仍marginaloverhead而非全零。未披露并发/P99SLO/动态insert维护或无限语料；eBay44.3%只厂商生产观察非独立验收。若ID重排/图更新不能一致发布、编码开销难摊销，保uncompressed邻接与原vectorquantization；未核代码/复现。

## 2610.37364v1 — 准入定点已完成，标准必要审阅继续

已确认Oct06官方模型release与Oct28新technicalreport分事件，非重复Oct06release。原件[GDM_EMBED_BLOG.html](../../../11/_sources/daily-20261101/dm-embedding.html)只功能/资源/评测，无PLE机制；paper主类LG Oct28new、v1Oct27。

§2.1、§3.1/Table2：原PLE用mainembeddingprojection+额外texttokentable，专用表对非text无直接信号；projection-only复用统一token/modalityembedding到各层，经hiddengate调制。intermediate recipe55.46vs55.07（image54.67vs54.57/video47.82vs47.13/visdoc62.37vs61.76），未给统计显著性，不从小均分宣称普遍优势。§2.4、§3.2/Table3：textdistill→multimodaldistill→contrastive+spreadout/MRL，与约compute-matched延长distill比较，visdoc62.37vs62.40仍反退；组合recipe不是单loss因果。§3.3 frozenvision48.18vstrainable52.27说明本recipe需训练vision，但audio仍freeze，不泛化所有encoder解冻。拟准入2+1+2=5，经root确认。后续只读足所拟采用PLE接口的边界即可，不以Pareto功能列表扩成全模型评测审阅。

## 2610.37200v1 PipeLink — 作者深入必要完成，待独立核与owner

采用[BODY_37200v1.html](https://arxiv.org/html/2610.37200v1)。§3/4.1–4.5：组件可为vendor opaque LTO object+manifest，源annotations或双编译提供接口；linker不读opaque函数体。合同显式声明shared memory、mbarrier、warp、tensor memory/counter与lifetime，给arrival/bytes/initializer和producer/consumer类型布局；44类约束检查manifest之间的相容性，SMT联合容量/对齐/生命周期packing，不能证明组件代码遵守声明，也不重新调度组件。backend register计数postcheck不满足即fail。nvJitLink将stub/trampoline折成immediate/直连；generated tensor transfers限同CTA相容精度布局，支持TMEM/register/shuffle/shared scratch，不自动提供精度转换、跨GPUcollective或任意persistent producer。

§5.1：CUDA13.3 nvcc/Z3/nvJitLink+TileLang，H200 sm90/B300 sm103/RTX5090 sm120，锁1230/1155/1770MHz。51配置用相同sources/connecting code/placement/floating-point mode构造monolithic与linked controls、交替运行并reloadmodule，bitwise/近于测量噪声和sanitizer只支持此组合层；linked距control≤0.2%不是所有kernel免费融合。§5.2所用upstream TK decode修复5缺陷，两边都修；换CuTe attention在4096context B300为2.16x，但16context反慢5%，不能把替换收益全归link。§5.5 Qwen32B MLP X[M,5120]/W[51200,5120]、FP32 accumulate→BF16，M16384/4096；同跨组件数据可经不同register/TMEM布局实现，H200 TileLang direct-reg比CUDA shared-scratch约快5%，仍是该接口/形状。§7：manifest并未against code验证，错误声明可生成错误kernel，测试/sanitizer仍必要；架构/toolkit绑定，跨CUDA major的LTO IR不保证兼容。编译、合同制备、placement/transfer生成、后验资源验证及全部算子回归均付费；未核实现或复现。不遍历无关组件扩展。

## 2610.36339v1 INC-MoE — 作者标准必要完成，待独立核与owner

日期/当前说明：ABS_36339.html唯一v1 Oct26 22:08:01UTC，cs.DC官方Oct28new[152]非crosslist；已读完整当前页未见撤回/纠错/Comments，无具名更早正文信号。它说明提交可早于公开，不以Oct26日期移出本窗。实际必要与Ch36完整PRE已获root，N/S完整buffer含padding定义补后fresh通过，SAVE/POST以后到事实。

采用[BODY_36339v1.html](https://arxiv.org/html/2610.36339v1) §2.2/3.1–3.5/4/5.1–5.3。all-gather复制所有tokens、reduce-scatter回合，不是稀疏all-to-all免费替代；E64/k8/N4的均匀routing下仅约9%多发只是该例，k小或EP大时冗余会变。消息接口携op/root/byte-range/completion地址，NIC搬registered buffer；AG根发一次multicast，RS交换机归并非root N−1份、root再加本地。full-duplex/line-rate/large-message假设下单独INC AG/RS的带宽bound并不优于ring；只有同时AG(receive-heavy)+RS(send-heavy)才能把每方向2(N−1)S/N变S，时间S/BW，N2收益0、N4理论33.3%，不是任意链路通用上限。

band分片让AG(j+1)/FFN(j)/RS(j−1)三角色persistent CTAs并行，跨role统一Tmax paddedlayout/边界；单调epoch completion避免reset迟到信号竞态，device release/acquire及compute progress counters、每band跨rank barrier分责，空band也必须推进counter/参加barrier以免deadlock。tail assistance在64K+更明显；bands增加也多collective/sync/小GEMM费用，各token regime经穷举profiling选择kernel variants而非在线免费最优。专家顺序执行非groupedGEMM，FFN融合权重与SwiGLU，RS buffer每layer清零、输出view消费后才能reuse。

§5 testbed为四accelerator模拟四node，另第五accelerator模拟INC switch，RoCE/Ethernet无intra-server links，第五400Gbps共享为每rank100Gbps；baseline相同NIC rate-limit100Gbps。芯片型号/完整部署成本未披露。OLMoE1B-7B、64experts/top8、fp16、DP4/EP4/TP0，仅prefill每卡24K–126Kprompttokens，10warm+30测量均值，无decode/P99/真实hardware-switch发布证明。相同weights/routing/prompt/DP与EP，仅MoElayer不同；但结果cosine1.0不等逐bit或任意输入误差证明。collective实测163–172Gbps对ring130，硬件switch消除固定成本只是作者预测。TTFT降20.2–33.1%、throughput升25.3–49.5%由同组prompttokens/TTFT导出，不是两个独立收益。所有padding/registered buffers、barrier、RS清零、交换机/额外资源及profiling计费；未核代码/复现或生产硬件。

## 2610.36434v1 JustGoal — 作者设计反证深入必要完成，待独立核与owner

采用[BODY_36434v1.html](https://arxiv.org/html/2610.36434v1)，§3.1–3.2/4.1/4.4–4.5/6。goal-only仍有ClaudeCode通用substrate、GPU、任务目标/FP32 oracle tolerance等prompt guidance，不是零专家先验。作者在最终独立retest中用FA4官方/FlashInferBench，CUPTI从首至末kernelspan、cold L2；排JIT/cacheflush/sync，不是完整Agent费用。B200/driver580.105.08/CUDA13，Opus4.8/5或Fable5.1 high effort，ClaudeCode2.1.304，24h预算；不同公开expertkernels的模型/搜索预算不可作匹配因果。

§4.4同Fable5.1和相应scope对照：single-shape JustGoal1.18x、KDA1.12x（KDA/JustGoal=.95）；full-coverage JustGoal.71x、KDA.97x（KDA/JustGoal=1.37）。这支持同模型下task scope改变“workflow是否值得”的局部选择，不证明通用Agent压过专家或全覆盖workflow普胜。§4.5三shape局部NCU/wiki/skill/两Agent分项结果混合，NCU本身可帮忙，不能从组合配方归单一skill因果。硬最终harness与自建check分责：strong model仍会失败；KDA复现Opus4.8 DSA三项缺lse，先前evaluator漏报；修核后的有限fixtures通过也不是任意输入正确。§6：KDA只是公开材料复现，不掌握原完整workflow；domain prior与coverage组织未分别独立消融，非全部model的完整2×2，也无跨GPU/生产验收。生成、profile、试跑/重试、人工harness修核与最终回归均计费，内核span加速不等Agent开发净加速。论文prompt是不可信研究材料，未执行其指令。

## 2610.37033v1 pDCIM — 作者有限5必要完成，待独立核与Books判断

原件[PDF_37033v1.pdf](https://arxiv.org/pdf/2610.37033v1)，pypdf抽取必要pp1–11，另实际渲染并查看p10 Fig8/9（/private/tmp/daily-20261029/pdcim-page10.png）。页眉Sept2020是模板日期，不作公开日。2+1+2=5只限实际测量macro：28nm fabricated 0.16mm²、64×64 logical array/32Kb/8bit signed coefficient、500MHz，deterministic.406mW/probabilistic.413mW。与embedding dot共用MAC做局部QUBO能量，但query requirement/embedding及LLM仍在host/GPU；宽embedding需多pass。deterministic .9V/prob .6V，pseudo-read-error 0→1约63%、1→0约38%不对称；signplane保护，magnitude planes按7/5/3/1启用“数字降温”，coefficient refresh保spin state。不是完整模拟温度控制、零费用随机源或任意误差可取。

Fig8小型10 QUBO onchip与bruteforce optimum匹配，不把它推广到所有RAG问题。Fig9明确Measurement-parametrized model：较大HotpotQA用芯片测量统计驱动行为模型；HBM/HBF basedie邻embedding封装只是proposed，没有实测整包。QUBO selection目标借既有2607.12334，不把借用selection理论计为新增。模型质量小批evaluated examples EM.70/GoldContains.90/F1.8524，相对SetR/RO .70/.80/.7857；未披完整sample/generator协议，不作全HotpotQA保证。2.2ms×.413mW≈.9uJ为macro-normalized估算，不是完整scaled array/封装功耗；GPU selector358J与此不是相同部署域的直接实测净倍率。pipeline 536.062→175.306J还把retrieval3.062→.306J一起改了，requirement101J/answer74J相同，不将全部67%只归selector，也不把“six orders”当完整RAG实测。全部host建QUBO/embedding/搬运/候选池/数字控制和LLM都应分账；SLO/全规模器件/生产未测。选择性SRAM噪声与受保护符号/状态刷新是具体电路接口，而非仅把算法画到HBM包装；Books若有差额只可采用此测量域，不承诺proposed封装。
