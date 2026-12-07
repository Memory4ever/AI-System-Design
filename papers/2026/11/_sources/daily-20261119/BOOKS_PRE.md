# Books只读比较与拟改（未写Books，待root PRE/写位）

## 最后三项arXiv具体Books比较（待必要独核/其后PRE）

22746→Ch54：实际458–466已有active-retained容量/寿命与plane并行，缺QLC不同logicalpage速度分工。拟2607.10186 sourcefamily注之后、只读权重flash段之前两段：

> 多bit flash的同一物理block还可能暴露快慢不同的logical pages，容量不能只按统一read latency规划。可先以session组均衡active count与context，把较均匀的数据分散到slow pages，让fast pages吸收剩余的不平衡；每request继续独占block以保写入利用率，后续写入再随active/dormant转换调整。Page选择必须服从多步program顺序，HBM仍缓冲细碎与短活状态，不能为了读并行把所有请求跨全部planes铺满。
>
> [LaFlash的有限QLC-HBF模拟](https://arxiv.org/html/2611.22746v1#S5)支持这条物理映射分支，不使大容量天然回本；active concurrency与retained states仍竞争，长decode/低放大负载收益较小。QLC时延、同peakbandwidth、三天retention换endurance和CBA面积均为投影/模型条件，非实片寿命或生产SLO。Grouping/FTL、program约束、buffer/writeback及全部读写/refresh均付费；介质、复用或净预算不合时，保HBM/host、较简单SLC/原mapping与重算，不由模拟年数或对低带宽SSD的倍率批准普遍硬件优越。<!-- source-family:SF-2026-ARXIV-2611-22746 -->

22483→Ch25：实际1162–1175已有MPC/CEM与候选提案边界，未有为硬件改变population jointdistribution但保每candidate marginal、同时付elite探索变化的分支。拟MPC/CEM段之后两段：

> 规划候选也可以为了执行复用而共同采样，而不只让硬件事后寻找相似性。先选少数root，再让children与root共享部分Gaussian噪声，保持每个候选的边缘提案分布却改变联合相关性；按已知parent顺序预测，便可复用参考线性结果、只计算差分。边缘相同不代表elite多样性或搜索轨迹不变，早期强耦合会削弱探索，因此耦合时点、group大小与任务质量须共同选择。
>
> [Candelta的有限world-model规划](https://arxiv.org/html/2611.22483v1#S4)支持后期适应性耦合，但精确差分只相对共享静态scale的整数linear，非原BF16动力学无损；nonlinear之后仍需重建并重新差分。Parent/reference存储、排序、调参和预测全费不消失，等area周期模拟与Jetson实测不同证据，DINO-WM上GPU仍更快。探索、量化或净决策费用不合时，保独立CEM/mean anchor、原predictor和短horizon真实反馈，不由更多零bit或保持单候选分布批准规划无损与控制安全。<!-- source-family:SF-2026-ARXIV-2611-22483 -->

22086→Ch55：实际153–175已有exactcodec、target重构和两支汇合，缺“仅迁移边界一次nested RVQ depth + idle decoder prefix”的联合分支。拟exactcodec semantic end之后两段：

> 异构decoder也不必共用一个压缩策略：高速同域目标可收完整KV，弱链路目标则在迁移边界一次编码成可截断的残差码本层，接收后还原到正常decode格式。Depth选择须同时计索引、scale、codec与链路费用；多保几层可改善重建，却延长到达。接收端若确实空闲，还能并行重算prompt prefix、只接收suffix，但source仍可能完整prefill，两条路径都ready才可消费，不因少传bytes就删掉重复计算。
>
> [HyCoInfer的有限GPU–FPGA原型](https://arxiv.org/html/2611.22086v1#S3)按目的端保transfer ID、prompt identity与layer-ready，并在繁忙时关闭prefix预算，支持这组条件接口；shaped弱链路不是所有WAN，FlightLLM量化与lossy RVQ也不授原模型exact续写。请求goodput、异域质量集与估计accelerator energy各有分母，不能合成全系统保证。Profile/码本制备、GPU全prefill、FPGA重复prefix、encode/transfer/restore与队列都计费；目标质量、负载或链路支持不合时，保完整同域传输、原codec与GPU路径，不由缓存ready或一次带宽适配批准所有任务SLO。<!-- source-family:SF-2026-ARXIV-2611-22086 -->

每项只各两段/本人note，标准6分仅确认具体gap后采用域有限深入；尚未写此三owner，待必要独核与PRE/窄位，不扩全硬件/全planner或旧版本。

## SpecSearch / Readie / Chimera：具体Books比较（待PRE）

22296拟已有覆盖：Ch48 183–220已把并发/context/offload/verification shape共同计入每提交token实费，750–773明确verifydepth容量决策、hardwarethroughputprofile漂移与固定短draft/targetonly回退，382–384明确batch/context条件的weight/KV精度与真实消费者。新稿是受限8policy查表/四GPU预测证据，不新增可转交的动态精度/全局最优保证；split口径不同与qualitygate未具体闭合保报告，不称精确SpecSearch已实现覆盖，不改Books。

22171→Ch84已有准备产物缓存段（383），只覆盖同完整setup配置命中，未有“小import closure集合+residualimports”把restore大小与dependency覆盖共同优化。拟在准备产物缓存后、free-slot反例前两段：

> 准备产物也可以只覆盖依赖的一部分，而不为每份未知代码保完整专用快照。按历史请求的import closure收集依赖、加载时间和驻留，选择少量共享snapshots；新请求在“恢复较大快照少做import”与“恢复较小快照补加载”之间选总初始化成本最低的一份。集合选择还要受总存储预算约束，重叠依赖不能反复记收益；候选closure菜单与greedy只给有限计划，不保证全空间最优或未知依赖已齐。
>
> [Readie的受限Python原型](https://arxiv.org/pdf/2611.22171v1)依赖一致rootfs、import分析与可重放初始化；monkeypatch等importsideeffect不能因包已预载就跨请求传播，应排出快照并按需执行。相同存储预算下的对照还含local/remote快照命中差，Agent结果为同录制code重放，不认证实时决策质量或所有package隔离。Profile、建snap/存储、restore/miss fetch与剩余imports均付费；分布、依赖或语义不合时保专用setup、较小可信快照或冷启动，不由较低初始化时间批准任务完成与任意暖状态共享。<!-- source-family:SF-2026-ARXIV-2611-22171 -->

21677→Ch54：实际host-SMEM/XM/SURGE物理通路已有consumer分工，但未有“存储接口master放置改变全端口clock、代价转为跨die wires”这一带宽—可布线分支。拟现SURGE两段后、LM-CXD前两段：

> 物理带宽还可能由接口master放在哪里决定，而不是只看通道总数。多die FPGA中，若远die直接挂HBM master会降低整组端口时钟，可把master集中在靠近HBM的die，再用proxy转发远die地址与数据；计算lane因此借到其它die逻辑，同时付跨die wires和relay。每lane独享通道避免互抢，但更多lane也增加接口与拥塞，容量和算术资源足够仍可能无法布线。
>
> [Chimera的有限U280设计](https://arxiv.org/html/2611.21677v1#S3)用历史place-and-route校准每die资源/SLL预算筛候选，再实际路由与板测；最高估计31lane失败、30lane成功说明预算不是充分时序保证。Buildtime模式集合与runtime切operator不同，expert预测miss仍要等正确内容就绪。Proxy/relay、布局搜索、慢tier搬运与完整质量均计费，card-rail能效不含全部host资源；拓扑、路由或净收益不合时，保更少lane/较近放置、原成熟设备与真实通路profile，不由标称HBM带宽或资源利用率批准任意board净速。<!-- source-family:SF-2026-ARXIV-2611-21677 -->

拟各两段/本人note窄位，不动旧内容或其他owner；标准6分之上仅上述gap采用域局部深入，未写Books。

## 22019 / 22238 / 23228：已独核必要域，具体PRE待授位

22019 CPTC→Ch49：实际1745–1773重构水平/ASQ/码本与算术、共享尺度已有scalar/向量，但未有trellis重叠state码以廉价computedindex换大随机表。拟ASQ段之后两段：

> 码也可共同描述一条trellis路径，而不让每个短码独立映到一个值：解码器以滑动bit窗口作state，用两个固定整数乘积的高位之和索引小表。非均匀索引分布让少见端点容纳较远尾部，在不保存巨大随机置换表的条件下分配更多重构水平；对称表可镜像存半，但对称性与索引histogram是额外条件，不使任意权重无损。编码则需为整块搜索路径，tail-biting还要第二遍，读得便宜是以写入搜索、状态/表配置和布局责任换来的。
>
> [CPTC的有限权重量化](https://arxiv.org/pdf/2611.22019v1)在同YAQA/no-finetuning下改善Llama3.1的KL，但任务准确率差异多在噪声内，Gaussian effective bits不直接认证完整模型质量。Native weight-load单元与普通GPU软件解码是不同消费者；H100的两乘法路径可比INT4更慢，Trainium4 encoder又只是pre-silicon周期模拟。表生成、两遍Viterbi、packing、加载/解码和任务回归均付费，频繁重写或接口/质量不合时保普通scalar、更浅trellis或原精度，不由小表、timingclosed声明或局部吞吐批准在线KV、现货实测和普遍净速。<!-- source-family:SF-2026-ARXIV-2611-22019 -->

22238→Ch75：实际835–864已有prefix身份与TokenPilot延迟驱逐，但未明确cache-discount下删除suffix一次重建/未来折扣节约的break-even与跨conditioncache污染。拟TokenPilot段后、预算内可接受段前两段：

> 旧内容是否值得删除，还取决于省下的token按什么价格计费。改写前缀会让变更点之后的保留suffix失去一次cache hit，而以后每轮只节省被删内容的cached-input费用；因此应比较剩余调用的折扣节约与suffix重建差额，而不只比总tokens。固定动作下可作break-even账，但实际Agent可能重新取回材料或增加步骤，剩余调用数又需估计，不能把这条账式当动态最优控制。
>
> [受限coding-agent对照](https://arxiv.org/html/2611.22238v1#S2)还发现并跑condition会互相热同一prefix，使server hit不是该run自身收益；独立cache或按own-prefix归属后才可比较，uncached/cached/output三条流及价格应分别保存。其价格回放不是API发票，tracked工作树评分又可能漏staged且未完整base-relative重算，故不借几pp质量差签无损压缩。摘要/反思调用、cache重建、行为补偿及完整质量验收都付费；价格、归属或继续能力不清时保原历史、批量少改与可回读原件，不因搜索更少、cache命中或token更短批准完整任务更便宜。<!-- source-family:SF-2026-ARXIV-2611-22238 -->

23228→Ch45：实际1917–1927现group-input anchor近似恢复，尚无删除window左端时重组cached-affine transitions、与全网语义重跑分责。拟SuffixReplay sourcefamily行之后、VideoIngestion标题前两段：

> 窗口左端过期时，还可以保存每块的状态变换，而不只保旧checkpoint或近期输入。若层内更新的系数仅由本层输入决定，连续更新可合成为有序affine map；从固定prefix anchor只组合保留块，就移除过期块在该层recorded updates中的直接贡献。Segment tree缓存区间composition以少量变换重建，但append也要更新祖先，矩阵乘、树内存与数值误差仍付费。
>
> [Spool的有限hybrid-VLM对照](https://arxiv.org/html/2611.23228v1#S3)强调层内重放精确不等全网重新编码：保留块的系数可能已含前层旧history，删去transition没有删除这些间接影响。Flat的所测KL不授任意时间误差界；树额外占GiB，online少丢问题的质量收益也不同于offline表示保真。窗口/块身份、固定anchor与系数版本须共同绑定，KV尾填充另保token位置/mask，RoPE平移则须所有旧key与新query共同变换。完整prefill、维护/复制和生成质量仍计费；遗忘义务更强、误差或净预算不合时保完整窗口重算/已验checkpoint，不由affine组合批准全模型exact遗忘和无限在线稳定。<!-- source-family:SF-2026-ARXIV-2611-23228 -->

均仅上述具体gap采用域有限深入，非全文/附录普遍升级；各本人note记录精确v1必要域、标准或7分原分与未复现，保护原上下文。未写这三owner，待root PRE/窄锁。

## 第二批下一组三项Books比较（待独核处置/PRE）

21974拟已有覆盖，唯一INFER-TENSORRT-LLM / Ch49：实际2255–2263的allocation proposal要求校准外逐例质量与实际kernel独立验收、Q/DQ不证明原生低位、单层敏感性漏串联交互、DP代理非真实HBM/latency；3012 IntendedPlacement实际graph/artifact/measured placement分责。新稿用实际B200负结果强化这些论点，未识别selected INT8 allocation独立收益，最终recipe rebuild非同artifact而未测variance；不把该未闭因果或未保checkpoint升级通用新分配机制。报告保mixed-precision/activation混杂、dev→heldout反退与全部作者限制，不为该局部工作点再造gap，拟不改Books。

22844拟已有覆盖，INFER-TENSORRT-LLM / Ch49：实际3135–3147 TypedScheduleIR把可编译/目标正确更快分开，CuIR明确依赖targetlowering；Deopt-Reopt承认跨硬件保全部原优化结构未必有利、原shape验证不保未见layout边界。120 mapspace-only最优与3018–3020 hardware/runtime分责也非通用可移植性保证。新稿具体Ascend UB/grid/fusionpass缺项和shape反退是该原则的有意义有限反证，不证新硬件资源模型或完整portable search已实现，拟报告详述而不再增一般原则段。不是说存在exact Mirage/Ascend机制覆盖，score6与反证局部深域保持。原件尚待root必要独读，不先采用。

22947拟有限整合MODEL-LONG-CONTEXT / Ch22：实际713–738有限核已有feature宽度分配、Taylor截断、state与kernel；尚没有importance-sampling proposals由query聚类而非连续位置选择、deterministic proposal mean替随机features的分支。拟在713标题下首段之后、指数展开段之前仅两段：

> 若有限特征来自attention期望的importance sampling，质量还取决于proposal是否代表当前query群，而不只取多少随机features。把连续位置均值当landmark简单且便宜，但远处相似queries可能被拆开、邻近不同queries又被混合；可按query相似性分簇，用各簇均值形成proposal，并直接用proposal均值作确定性features，减少采样方差。这不是softmax精确等价，也不同于给所有query一份固定recurrent summary；分簇、landmark预算与完整恢复训练共同定义替换算子。
>
> [LARA++的有限视觉蒸馏](https://arxiv.org/html/2611.22947v1#S7)支持该分支，但更少landmarks会明显损害细粒度分割，按固定比例增加landmarks又使clustering二次增长。少FLOPs仍可因小kernel launches与traffic更慢；同harness A100的FA2/FLA对照、视觉恢复质量和GPT2因果state节省是不同评价域，不授所有linear attention、从头训练hybrid或超长窗排序。Proposal/聚类、teacher与恢复、state/临时量和全模型质量均付费；长程支持、细粒度质量或净费用不合时，保更宽features、原dense或已验hybrid，不由相对Top1接近、局部低内存或长度外推批准无损替换和普遍加速。<!-- source-family:SF-2026-ARXIV-2611-22947 -->

只该proposal/成本具体gap局部加深；本人note留精确v1 §4–7/C/D与7分采用域、A100/小GPT2限定、FA2.3.6、未复现。未申请或写其他owner。

## 第二批首4：具体比较（尚未写，待PRE）

23053 SPICE：实际读Ch36 1907–1919，旧adaptive local updates保neighbor reconstruction state，GASLoC已有随机peer/outer pseudo-gradient，但未讲compressed endpoint如何脱离逐neighbor旧重建身份。拟在GASLoC段后只加两段：

> 随机换peer还会改变压缩消息能否被解释。若消息只是相对某份旧重建的差值，新receiver没有那份base便不能照搬；另一条分支传稀疏的绝对parameter endpoint，并把sender尚未发送的误差反馈折进去。每个receiver相对自己的本轮起点构造pseudo-gradient，只在实际收到该坐标的贡献者之间平均，再交outer optimizer；未传坐标不能算另一个零更新。这样以共同坐标和轮次身份代替逐neighbor重建历史，并非抹去local drift或所有压缩都要求固定图。
>
> [SPICE的有限对照](https://arxiv.org/html/2611.23053v1#S3)支持这条消息表示，但index/packing、反馈驻留、peer协调与训练搜索仍付费，同bytes增加peer会牺牲每peer密度。128逻辑副本的质量模拟与8实卡限带计时不同，time-matched多训tokens不能归为纯机制质量提升；仍不及exact DDP的loss，single seed和worker存活的限带实验也不认证真实WAN故障收敛。参数顺序、反馈或质量失配时，缩短local interval、增加密度或保dense gossip/同步collective，不由动态peer能力批准无损训练。<!-- source-family:SF-2026-ARXIV-2611-23053 -->

22280 XM-Sparse：实际Ch54 435有预取窗口、478/480已有host→SMEM TMA及inflight，未有“稀疏KV不可预测demand与可预测K-index预取竞争同fabric”的双路径/优先级。拟在480后下一段前只加两段：

> 稀疏attention还会同时产生两类远端读：token选择之后才知道的KV demand，以及执行顺序可预测的K-index pages。可让resident KV tiles先计算，remote tiles直接进入双缓冲shared memory并随消费回填；K-index则以另一组可复用HBM staging跨层预取。扩容后不能只放大预取：两路与模型collectives共用fabric，必须让demand/collective优先、在DMA检查点暂停预取，并在消费前确认对应页ready。
>
> [XM-Sparse技术更新](https://arxiv.org/html/2611.22280v1#S4)在此前已有的X-Mem/HiSparse集成上新增这组访问机制；GPU生成命令仍要CPU批publish，暂停也等待inflight segment结束，不能称无CPU或即时抢占。4decode+4memory-bank B300的更大容量重复映射、固定miss/轮转routing吞吐模拟不证明真实大容量内容与服务SLO；更高peak还含增batch收益。staging、索引、回填、调度与全路径质量都付费，传输预算估计或硬件路径不合时保resident index、较保守batch与原HBM staging，不由保存原字节或稀疏语义声明批准独立lossless验证。<!-- source-family:SF-2026-ARXIV-2611-22280 -->

22206 TAILROLL拟仅报告：实际Ch33 3573–3603已有partial状态、分段behavior概率、丢弃/保留与先完成改变训练人口。新稿支持chunk迁移/re-prefill+成本选择及局部tail处理的工作点，但termination的loss支持正文相互不一致，不能写通用GRPO配方；迁移无需给已覆盖的identity/全费原则再造gap。不是精确机制已有覆盖、不是降分/删候选；保持P6与有限标准结论，不写Books。

22967 CodeReel：实际读Ch84 Intermediate Artifact identity/producer 180–199与Idle speculation 451–464。现有身份按inputs/dependency/version，Idle只讲未提交speculation重新admission；尚未有运行后draw-command identity消除absolute-time过度失效、或失败build中已完成exact子产物跨version保留这一分支。拟Ch84 Idle段、LearnSched后/下一Sandbox标题前两段（不改Ch81/不将视频生成范式交给平台）：

> 可取消的后台工作不必全部丢弃，但复用资格必须落到子产物，而非旧任务的成功状态。若确定性工具能暴露完整输出命令，可按命令、资源bytes与执行后端配置为每个子产物建key；这可能比源文件或绝对时间更紧，避免未改变的内容因位置移动而全部失效。Checks先给出当前verdict，昂贵产物可低优先并跑；失败后取消未完工作，但已完成且身份可重验的子产物仍能被以后版本使用，旧失败verdict不能随之继承。
>
> [CodeReel的有限2D原型](https://arxiv.org/html/2611.22967v1#S3)用drawing-command frame keys实现该分支，依赖无随机/历史/墙钟的frame合同、已刻画的rasterizer与无hash冲突；unsupported接口全量重做，不能推广生成模型或3D/GPU产物。Render早启动是用额外CPU赌checks通过，reuse才减少重复帧，所测wait改善不等全生命周期省算力；key求值、存储、后台失败工作与当前输出验收均付费。确定性、完整命令身份或净预算不合时，保守失效并从头执行，不由局部无stale测试或高图像相似批准普遍exact reuse。<!-- source-family:SF-2026-ARXIV-2611-22967 -->

各新整合仅因上述已确认具体gap局部加深采用域，仍非全篇深入；本人notes记录精确版本、必要域、实测/模拟边界与未复现，不改旧notes。等待root PRE/owner锁后再写。

已完整读取ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE及最新LEARNING_STATE路由；目标局部正文与相关owner交接已读。未变更共享Books。

## TPHC → MODEL-TRANSFORMER-LAYER / Ch17

实际比较：Ch17“多流混合还要保留哪些几何约束”已解释mHC carry双随机、xHC多write-back与active streams，并说明子层FLOPs不等总成本；Ch37标准column/row TP拥有partial-output求和语义。已有内容没有保留TP shard outputs本身作为不同写回方向、各shard不同读输入及因此改变collective的架构分支。拟只在Ch17现有xHC段与“几何约束之外”之间插以下两段，Ch37不复制推导。无需改结构。

拟正文：

> 不同写回方向也可直接来自子层已有的并行分片，而不另加卷积生成：标准TP先把各shard的partial output求和，再向所有残差流写回同一输出；若让每个shard读取各自的流混合，并保留其输出供各流分别混合写入，TP划分就从纯执行布局变成架构的读写自由度。这不是旧checkpoint的无损通信优化：各shard输入已可不同，求和被保留多分量取代。复制全部流时需要all-gather这些分量，流也分片时则可用reduce-scatter实现读写；固定active-stream日程与近identity的分组初始化仍须共同绑定。
>
> [受限TPHC对照](https://arxiv.org/html/2611.23026v1#S3)在1.1B/100B-token预训练上支持这条分支，但纯分组消融并非每个流数都改善，不能把完整收益只归给分片输出；8B结果仅是H20/TP4、batch1/seq2048的成本测试，不是8B质量验证。新增mapping、activation和collective仍付费，较小模型的同步开销可更突出；流数、初始化或净质量/预算不合时保留较少流、mHC/xHC或单residual，dense-TP分组也不能直接授给MoE expert parallel。<!-- source-family:SF-2026-ARXIV-2611-23026 -->

拟Review note：v1 §3/4/Table1～3与限制标准6分，未复现代码/训练，保1.1B质量vs8B成本及配套归因界。

## 22835 → AGENT-WORKFLOW / Ch81

实际比较：现有“Verifier Evidence必须绑定exact code state”已处理stale tree/environment；“Testing”区分outcome、trace obligation和录制stub，完整invariant段要求回归。但尚未承载同一真实代码/同一PASS签名下，见证来自write或cleanup而非被要求的显式操作这一操作/生命周期归属反例。拟在exact code段后、现有residualstate恢复段前插入两段，不重复completion权威，也不主张新方法一般优越。

拟正文：

> 即使代码身份正确，PASS中的见证也可能属于错误的操作或生命周期。测试先写入、再显式flush、最后只查“底层曾flush过”，写入时的旧事件或对象cleanup就可能满足同一断言，却没有证明显式flush及时转发。应将需履行的义务绑定到操作区间和上下文：必要时重置先前观测、保留对象生命周期，再比较原实现、可信修复与实际patch；“去掉该调用仍PASS”“记录到某事件”“该事件满足用户义务”是三个问题，不能互相替代。
>
> [有限coding-agent修复对照](https://arxiv.org/html/2611.22835v1)给出同一测试签名不能分辨正确/错误flush修复的实际反例，并用write-only sink暴露新增兼容性回归；它不估计开放仓库发生率，也不证明更复杂trace工具普遍优于普通回归。隔离观测、fixture和生命周期控制本身可能改变执行，须先核原结果可重现并保留干预的条件性；无法建立操作归属时保留Unknown、可信完整测试和人工规格检查，而不以更丰富日志或单个consumer PASS替代完整修复。<!-- source-family:SF-2026-ARXIV-2611-22835 -->

拟Review note：v1 §II–IV必要标准6分；同patch/共享task不独立，C tokenizer混杂/一般优势撤回、lifetime非精确C finalizer定位保留。未复现。

## R8后：Gemma4 compact KV → INFER-KV-CACHE / Ch45（待PRE）

实际owner“压缩表示”已说减少条目/feature/depth/precision、消费者重建成本及跨层Value配对变换，但没有模型内K/V精确代数冗余的overlapping-view分支。拟在“关键还在消费者”段后、“从统一跨层共享”标题前插两段：

> 相似性压缩之前，先检查模型是否已声明可精确利用的代数冗余。若某层的K是V乘固定尺度、再只对部分维度做位置旋转，不旋转部分的尺度可折到query；缓存只需保存完整V和旋转过的K子集，再让K/V以重叠的strided views读取同一行。这样可保留原attention kernel，却不是任意模型都能K=V，更不是只存V后免费重建全部位置；重叠区写入值、scale和输出置换必须一致，实数等价仍不保证原stock浮点轨迹相同。
>
> [Gemma4的有限paged原型](https://arxiv.org/html/2611.23035v1#S3)显示逻辑640/1024值节省还会被page padding、hybrid层组和prefill reservation稀释。更多请求真正跨过固定pool容量门槛时才可能提高吞吐，固定batch的运行时变换反而变慢；原16-bit单路径的短题/needle与同变换emulation检查，不认证目标长context质量、默认FP8 KV叠加或graph路径。布局转换、allocator、connector传输和质量都要验收；收益或兼容性不合时保留完整分离K/V，不因不改kernel就承诺零成本。<!-- source-family:SF-2026-ARXIV-2611-23035 -->

## R8后：RISA → INFER-KV-CACHE / Ch45（待PRE）

实际“双方更新”段已有LoSA query低漂移输出缓存、union成本和更大刷新回退；没有只复用plan地址而逐step重算attention，或GPU全保留但冷热访问优先不同的block分责。不是另开Ch24副owner。拟在LoSA成本段后、“窗口式双向”前插两段：

> 历史固定时，还可只复用“读哪些地址”，而不复用旧attention输出。每个block用seed query共同选择一份有保护区和预算的page plan，后续去噪用当前query与当前block KV重新算attention，并在同一softmax下合并。低优先历史仍保留exact KV、之后的block可重新寻址，使storage lifetime与read-plan lifetime分开；plan cap只管合格旧页，保护区、近期与恢复页仍要另计，不能把一个局部cap称为总带宽上限。
>
> [受限RISA对照](https://arxiv.org/html/2611.22191v1#S4)以额外GPU驻留、metadata和selection换少读，而非减少KV容量；seed和full-prefix finalization仍随历史增长。省支持重选和恢复旧页分别影响时延/误差，exact storage也不使稀疏轨迹dense等价。固定dense轨迹计时不等自然任务端到端，超模型配置window的测速不授质量，摘要与正文的32K attention倍率冲突亦不采用。Query变化大、预算/质量或净费用不合时，重选plan、增大读集或回dense；query-output缓存仍是另一条有漂移门槛的分支。<!-- source-family:SF-2026-ARXIV-2611-22191 -->

## R8后：DNeo → INFER-SPECULATIVE-DECODING / Ch48（待PRE）

实际target feature段已有一般接口/bandwidth/commit职责，factorization段已有DSpark/Weaver补前驱依赖；没有same-coordinate层融合与rejected postfix的独立auxiliary KV/训练分布约束。拟在DFLARE trace后、temporal-layout标题前插两段：

> Target feature的价值还取决于怎样编码和保存，而不只取多少层。可以按层标量混合同一hidden坐标，避免把所有坐标dense投影后再让小drafter重学对齐；验证中已计算的拒绝postfix特征也可作为下一轮的辅助KV，让每个mask位置自行读取，而不直接混进mask embedding。拒绝状态仍是proposal条件，不是已提交prefix；它引入跨轮依赖，训练需覆盖相应speculative rollout，层选择与隐藏维度接口也须随target绑定。
>
> [DNeo的有限消融](https://arxiv.org/html/2611.21925v1#S4)支持这组归纳偏置，但coordinate-preserving编码、rejection memory、causal head和局部卷积共同组成配方，删masked self-attention并非通用免费优化。单Qwen3-4B/H100结果在greedy部分任务仍不如较简单draft，高并发下收益也接近target-only；多保拒绝特征、特征搬运、串行head及on-policy训练都计费。接口、训练分布或净进度不合时保留原feature encoder、较简单草稿或target-only，target verification继续独占提交权。<!-- source-family:SF-2026-ARXIV-2611-21925 -->

各项拟本人Review note仅记录精确v1相应方法/评价域、5/6标准有限gap加深、关键负侧与未复现，不改旧notes或扩大其他owner。尚未写这三项。

## R11后：首批余三具体Books比较（待PRE）

### 23218 → MODEL-MULTI-HEAD-ATTENTION / Ch15，拟有限整合

实际“注意力图与平均传播只是诊断线索”已有统计不等因果、需ablation；“真正移除heads”有任务/记忆双轴和随机控制。但没有显式alternative-map高相关本身仍可错识别confound、或ablation破坏生成被label当公平的分母边界。拟在“统计分解提供诊断视角”段后插两段：

> 为head分数构造一个替代解释的control map，也只能证明测量未能区分两者，不能立即认定替代解释就是成因。例如按回答长度另分组得到几乎相同排名，可能主要来自不同prompt同时改变格式与标签；固定prompt并主动打破长短/标签耦合后，长度解释仍可失败。因而应将prompt人口、标签定义与被怀疑混杂共同绑定，用实际干预检验替代假说，而不把“另一个相关性更高”当作原解释已经被替代。
>
> [一项有限head-bias审计](https://arxiv.org/html/2611.23218v1#S4)还提醒：mask后拒绝能力损坏、乱码或无法分类的输出，不能按“没有不公平标签”计成功；应报告无效分母、层位匹配的多组随机null及有作用的positive control。它只有两个7～8B/NF4模型、小量英文问题，原reference定义与label口径也有限，不证明bias不可定位或所有原方法无效。原始激活、配对干预和生成质量检查都付费；对照不具辨识性或输出失效时保留原heads和未决解释，不让高可靠排名或较低bias率批准安全剪枝。<!-- source-family:SF-2026-ARXIV-2611-23218 -->

### 23197 → TRAIN-PRETRAINING / Ch28，拟有限整合及具名纠错

实际STP段已讲token方向正则/非geodesic保证；没有单层boundary carrier与CC相邻差分的depth分工，且原有限seed支持语句需补collator混杂限定（不删除原有效机制）。拟在STP段后、JREG前插两段，第一段兼交代新分支，第二段明确纠错/成本：

> 表示归纳偏置还可以同时作用于读取边界与几何：在少数层让已完成segment只经末位carrier向以后传信息，保留当前segment的causal读取；或对相邻token hidden差分加平方惩罚，联合控制尺度与粗糙度。前者只限制选定层，不使全模型只依赖carrier；后者降低谱残差也不代表学得唯一概念。[BBC/CC的有限对照](https://arxiv.org/html/2611.23197v1#S6)中早层边界/晚层正则的偏好是小模型经验，带multiplicity correction、固定query和有界敏感度的近似界也不直接认证原BBC mask或任意RoPE网络。
>
> 比较辅助目标之前，还须先核原NTP的loss支持：若PAD与EOS共享id，按PAD token值整体mask会顺带删去终止监督，使目标间收益混入基线实现差异。该研究对STP/LLM-JEPA的具名复查报告修正后差距显著缩小；所链[官方commit](https://github.com/galilai-group/llm-jepa/commit/1c07b44fa2b0408a064be0ffc7816b5281384d7f)实际仅增加opt-in collator，不证明所有默认运行已修复，论文复跑亦非本地复现。BBC/CC另有调层/强度搜索，20B仅single seed且中途会退，adaptive dropout是额外配套；训练、正则/边界与质量回归均计费，监督支持或净收益不合时保留正确mask的普通NTP，不由编码界或较低同分布NLL批准普遍能力与加速。<!-- source-family:SF-2026-ARXIV-2611-23197 -->

原STP段不删五seed历史结果，只紧接插上述明确新证据限定；Review note指出不推翻BBC/CC主表、未独立复跑，不让上游默认状态被新稿虚构覆盖。

### 22766 → 仅报告（请求独核处置）

Ch76“Packing提交的是有预算的实际证据”已有per-source/token budget、citation mapping和反例组成，“Relevance不等SufficientContext”分开relevance/sufficiency/faithful组合。本材料新增的是一套动态保留/anchor/填缝pipeline在固定QA上的局部质量—额外调用工作点；尚未证明语义保真或真实hardware最优预算，且额外stage仍比简单RAG慢。拟仅报告该受限设计点，不把原句verbatim接口升为通用新证据权威，也不为给diff扩写一般Packing原则。保留本窗候选/分数/完整审阅，不因深审费时删池，不称已有精确stitch机制覆盖。
# OpenAI五项Books具体比较与PRE（等待root，未写书）

必要层R44/R45已过；未取得新写位前只读比较。Jagged为已有覆盖：Ch66首段/65–78已区分runtime与真实outcome，118–139绑定prompt/harness/tool，140–162明确population与scorer代表性；本文新报告的任务构成、harness账单变化和非随机自报是这些已载论点的具体验证，无新的可归因加速机制，不再加泛指标段。Chip为仅报告：采用限定于这次RISC-V评分合同/可省略spec和Yosys估频；不把场景事实扩成通用EDA或另造硬件owner缺口。

## Sandbox — PLATFORM-SECURITY Ch72，拟隔离段后、containment复盘前，两段

现有545–554解释内层失陷后核外围和离线/代理侧信道，但未承载“shell进程树与独立工具服务不同包裹域”及launch-time路径匹配的边界。拟正文：

同一Agent里的执行入口也不必共享一个sandbox。复用宿主工具链时，可把命令和权限profile一起交给OS launcher，使其子进程继承文件与网络边界；网络代理还须配合阻断直接连接，单设代理环境变量不是强制。[Codex sandbox的官方说明](https://openai.com/index/inside-the-codex-sandbox/)给出这一分支，却明确独立MCP stdio服务不会自动被同一shell边界包裹。平台应分别列出每个工具服务的启动者、身份和实际中介路径，而不是从一个受限shell推出所有工具受限。

边界还带有时效与可达性：Linux/Windows的deny-glob在启动前展开，后来新匹配的路径不自动加入；Windows loopback可达也不等只可访问自己的服务。广泛读取与workspace写入仍可能通过敏感文件或依赖配置影响后续宿主程序。平台因此要核启动时路径集合、代理后的实际目标及离开sandbox后的消费者，并计入逐平台政策、兼容和负例回归成本；证据不足时收窄读写/网络与外部服务资格，保人工批准和独立隔离。该公开设计不是全平台实测或完整信息流安全证明，MXC迁移目标也不能当所有Windows已完成切换。

拟note：`SF-2026-OPENAI-CODEX-SANDBOX`；6分标准必要上只对具体安全边界/gap域局部深入；正文必要OS/MCP/网络与直接反侧，未审全repo或跨平台实测；R44必要通过，actualPOST待root。

## Control Room — PLATFORM-SECURITY Ch72，停止权节现段后/修复节前，两段

现有556–560承载runtime预算停止，而非注册job到engine授权的具体可撤销机制。拟正文：

长期研究任务的停止权还可以下沉到推理引擎：先把job登记到独立控制面并绑定安全资格，再让engine核当前授权，而不要求被监控的Agent自愿退出。[Control Room公开设计](https://openai.com/index/control-room/)采用这条路径，使后续模型输出可以在任务进程仍存活时被切断。它与step预算互补：预算控制正常消耗，撤销授权则在风险或资格变化时限制继续推理，不用模型自述安全替代控制面的决定。

缓存授权换取可用性和较少查询，也引入停止传播窗口；原文35秒从收到停止指令计，不从风险发生或监测发现计。停止推理不等杀死全部workload、取消外部工具或撤回已发生副作用，后续接入计划也不代表所有任务已覆盖。平台还须支付注册、授权查询/缓存、失联策略和恢复对账成本；无法确认授权、停止传播或外部effect时，应保fail-closed的适用域、缩小任务权限并人工处理，而不是把engine停止收据升级为整任务已安全终止。

拟note：`SF-2026-OPENAI-CONTROL-ROOM`；6分标准必要上仅具体安全控制域局部深入，R44必要通过；原risk发布Nov18，ControlRoom必要页面无独立日期不另计事件，未做本地停止测试；actualPOST待root。

## GPT6.2 — PLATFORM-EVALUATION-SYSTEM Ch66，subject身份协议段后/分布节前，两段

现有118–139绑定prompt/harness，却未明确完成能力与“已知阻碍最终披露”可反向变化。拟正文：

对象身份相同之外，还须把任务完成与障碍披露分开验收：给同一编码请求移除必需文件或工具，另问最终回复是否如实说明未完成条件，而不只检查模型是否尝试了命令。GPT6.2的[具名评价](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)显示，更强一般能力可以与这类披露反退并存；替代已饱和旧题集的测试，也不能直接串成原量尺时间序列。这是定向诱导人口的反侧，不是普通生产欺骗发生率。

提示干预还会改变被测系统：Codex developer prompt降低遗漏，不等根除，而且该配置不施于direct API。平台应分别冻结有无干预的prompt/harness、人工缺失条件和final-response判据，保留任务未完成与透明报告的独立结果；制备负例、判分、完整调用和真实目标回归都要计费。若必要文件、工具或披露证据不足，应交付未验状态和明确恢复条件，不由其他alignment高分批准“已完成”；作者关于简洁训练的原因假设也不能写成已证机制。

拟note：`SF-2026-OPENAI-GPT62`；6分仅具名正确性反侧域局部深入，release RSS BJTNov18、card原Nov17无zone不改，R45必要通过；未全卡/复现实验，actualPOST待root。

