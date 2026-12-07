# 本日 Books 窄位提案（状态以后到实际SAVE/POST为准）

已读 ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE、本轮LEARNING_STATE、目标实际正文及邻接。以下均为明确机制差额，不以主题相似冒作已有覆盖。

## 36520 → INFER-KV-CACHE / Ch45

位置：`books/part-05-inference-system/45-why-kv-cache-speeds-up.md`，现有 `SF-2026-ARXIV-2602-16284` Attention Matching mass/values段之后、`固定原Keys并拟合mass/values以后，还可把…`的2610.25933段之前。左段解释bias拟合但未给标准kernel消费者；右段改变key选择，不承载bias移除接口。

拟插入完整两段：

拟合了静态 logit bias 的缓存，还面临消费者接口：标准 Attention kernel 和 paged KV block 通常只接收 K/V，没有每条目的 bias 输入。若每个保留 key 的偏置为 `beta_j`，可沿每个 head 的一个共享方向移动为 `k'_j=k_j+sqrt(d) beta_j u`，使原偏置变成 `beta_j(q·u)`。用上下文 query 的均值与协方差拟合 `u`、令平均投影为1，就能保持 head dimension 与 query 路径不变；这是一条有条件的近似编译，不是对任意未来 query 的精确仿射等价。固定 values 且偏置在[-3,3]时，输出差异受 `1.5 D_V |q·u-1|` 限定，`D_V` 是可读 values 的最大间距；之后重拟合 values 不能直接继承这条固定-value界。<!-- source-family:SF-2026-ARXIV-2610-36520 -->

[静态偏置折叠的受限对照](https://arxiv.org/html/2610.36520v1#S3)支持等 head 预算下以普通 K/V 接口注入未改源码的 vLLM，但 published per-head 预算仍有 ragged-head 内存管理问题，论文未实际服务这份布局；在该预算下，折叠也没有建立相对直接删除 bias 的 KL 优势。远 query 的投影漂移、激进压缩和 value refit 都可能放大误差，Llama 的 LongHealth 5%设置还出现明确退步。协方差估计、线性求解、重拟合与原 Prefill 都计费，随机权重的容量/速度试验不支持答案质量，最大可装 batch 的吞吐变化也不是等并发 SLO 收益。接口、query支持或质量失配时，保留 bias-aware kernel、较大缓存或 FullKV，不把可运行的普通缓存当无损压缩。

Review note拟在既有Review notes内增加：`SF-2026-ARXIV-2610-36520`；exact-v1 §3/5–6/9/A.3/A.11，2+2+2=6；采用静态bias折key的受限消费者接口与漂移/ragged-layout边界；无代码核验/复现/生产保证。

## 37645 → MODEL-LONG-CONTEXT / Ch22

位置：`books/part-02-model/22-long-context.md`，`## 将历史压入状态：先定义读写，再讨论容量`的开篇“固定维状态…被覆盖的细节”段之后、`固定容量是否可学，还可先给student…`的2606.21562段之前。现有正文深入固定state写入、二阶momentum和高阶feature，但未解释多个segment state的分布感知读出；二阶momentum不是key分布矩。

拟插入完整两段：

固定总状态之外，还可为每段历史各保留一份 recurrent state，让 query 分别读取后再聚合。它保留比单状态更多的可寻址容量，却把问题转成“该信任哪个 segment”：只用位置或 segment 内 key 的平均对齐，无法分辨平均值相同、但少数 key 与 query 强烈匹配的两段。一条分布感知分支为每段另存低维 projected keys 的均值 `mu` 与完整二阶外积均值 `M`，用 `mu^T q'` 和 `q'^T M q'-(mu^T q')²` 计算对齐的均值与方差，再将两份分别归一化的路由权重门控混合。这里的二阶矩描述段内 key 分布，不是更新方向的 momentum，也不等于精确恢复 full softmax。<!-- source-family:SF-2026-ARXIV-2610-37645 -->

[有限多状态对照](https://arxiv.org/html/2610.37645v1#S3)支持这项读出分工，但 `L` 个状态的容量为 `O(L(d²+d_r²))`，Prefill为 `O(TL(d²+d_r²))`；当段长固定、`L`随历史增长时，它不再是固定内存或总体线性时间。独立 routing projection、完整二阶统计、额外参数与两阶段 mid-training 都需付费，复用原 key/query 的消融还会退化。Gated DeltaNet1.3B与Mamba2-780M的16K结果没有证明任意规模、无训练迁移或服务吞吐；状态数量、统计维度或任务质量不合适时，固定状态、mean-only路由、显式 Attention 与 hybrid继续共存，不以更好的局部检索授无限精确记忆。

Review note拟在既有Review notes内增加：`SF-2026-ARXIV-2610-37645`；exact-v1 §3/4.1/4.3–4.4/Table1–4，2+1+2=5；额外深入已采用路由接口，训练2B+60M；HTML附录损坏但未采用其recipe，未核实现/复现/服务性能。

## 37609 → TRAIN-GRPO / Ch33

位置：`books/part-04-training-system/33-grpo.md`现316附近，`SF-2026-ARXIV-2606-19750`层级bandit整段之后、`保留难题之外，还可改变它本轮的回答条件…`的2606.18216段之前。已有19750明确历史信号共享/方差非能力效用，但只按初始policy表示建任务树；未承载concrete环境关系与跨环境抽象operation的双图分工，也未给coverage/exploitation直接反侧。拟稿只补这项接口，不重复GRPO/importance一般论述。

完整拟稿：

当任务附着在可执行工具环境上时，采样单位还应包含工具、初始状态、转移与verifier，而不只是prompt文本。可将同环境的任务语义/工具结构与跨环境去除业务标识后的operation结构分成两类关系，让已有rollout的历史统计经邻居收缩估计传播，再与本任务history融合，提出下一批的组内reward方差代理。代理不是未测任务的真实reward；静态图、特征、history时钟与eligibility过滤也都属于课程状态。Coverage先约束环境/任务的既有曝光，exploitation再优先选择有差分的任务，两者共用环境quota和去冗余批构造，不能用最大方差代替环境覆盖，也不能以覆盖最多保证学习信号。<!-- source-family:SF-2026-ARXIV-2610-37609 -->

[固定环境池的受限对照](https://arxiv.org/html/2610.37609v1#S2)中，coverage-only与exploitation-only均比混合调度差，支持上述分责，不证明每类图关系对每个任务都必要。2550任务/51环境、固定verifier和benchmark用户模拟器限定了结论；100次七步初始化分支只核采样代理，不能认证最终泛化或无漂移。前置LLM结构提取、相似度制备、全部rollout/判分、在线调度和训练均计费；所报4B/H100在线选择约占step2.3%不含完整前置费用，40步的分数不等端到端三倍加速。环境结构或history代理失准、曝光收窄或全费不合适时，保留随机覆盖、普通GRPO与独立任务回归，不由有差分和更广环境自签训练最优。

Review note拟置于既有Review notes内：`SF-2026-ARXIV-2610-37609`，2+2+2=6，exact-v1 §2.1–2.4/3.1/3.3.2/3.4；采用双关系历史传播与coverage–variance分责，有限pool/前置费/用户模拟器/七步代理边界，未核实现/复现；root必要层已通过，待actualowner/PRE与写后复核。

## 37432 → MODEL-LONG-CONTEXT / Ch22（单owner，不三章重复）

位置：`books/part-02-model/22-long-context.md`，`### Hybrid Attention 还需要按层分配精确访问预算`内，`<!-- semantic-body-binding:SF-2026-ARXIV-2606-15378 -->`之后、下一段`把所有层统一替换成 recurrent 或 linear state…`之前。左侧已有layer固定比例/职责分化，右侧是layerwise替换敏感性；未给同一checkpoint逐request选择不同完整布局。只在本owner补request-level架构选择及其必要执行条件；缓存生命周期和batching不另抄成Ch45/46新章节。

完整拟稿：

上述固定布局之外，还可以为每个 block 配对 Attention 与 SSM，让同一模型按 request 的上下文选择完整布局。为避免 Decode 中改路后发现所需历史状态根本没有构建，一条分支只在 Prefill 汇聚输入、逐 block 选择一个 branch，并把选择固定到本次生成结束；训练用两路 soft mixture、推理改为 hard routing，因此需要共同训练与回归，不能当任意旧 checkpoint 的免费开关。它改变的是每个请求的精确访问预算，不是逐 token 随时切换的无损动态结构。<!-- source-family:SF-2026-ARXIV-2610-37432 -->

[受限 request-adaptive hybrid 对照](https://arxiv.org/html/2610.37432v1#S4)还揭示执行条件：shared FFN/norm 可保留整批处理，仅分开两路计算再合并，但 compaction、merge、profile 与异构 state 都有费用；GreenContext 的 SM 分区也不等普通 CUDA streams 自动隔离。相同文本 prefix 且此前各 block 的 branch history 一致，只保证当前 block 的输入 hidden 可复用；要复用本 block 产出的 KV/SSM state，还须本 block 的选择也一致。首次分歧时，应从该 block 的输入重算本 block 及后继，具体缓存责任仍由[第45章](../part-05-inference-system/45-why-kv-cache-speeds-up.md)承接。单H100、强共享article-prefix及指定batch的收益不批准未知arrival或tail-SLO，也不证明后续任务变化时原Prefill决定仍最佳。路由质量、复用支持或净费用不合时，保留已验固定hybrid与Full Attention；下面的逐层校准仍是另一种合理布局选择。

Review note：`SF-2026-ARXIV-2610-37432`，2+2+2=6，exact-v1 §4–6/8.1/8.3–8.4；采用request固定route与执行历史兼容条件，保soft/hard训练转换、SM分区/状态费及shared-prefix局部负载边界；abs Morph/body Flex命名不一致不造改名；root必要层已过，owner/PRE/POST待完成；未核代码/复现。

## 37230 → INFER-SCHEDULING / Ch56

位置：`books/part-05-inference-system/56-inference-scheduling.md`，同质副本`P×B`及热点窗口段的`SF-2026-ARXIV-2603-15202`之后、`### 全局 Routing 需要延迟模型，不是只广播 Queue Length`之前。已有cache/load代理和Coda logicalready/可行性，但未将工具近返回、node-specific cache-age值与joint session-node placement分为估值/优化/执行三接口。

完整拟稿：

### 工具返回让 Admission 与 Placement 成为联合快照问题

Agent 等待工具时可以释放GPU，返回后却要重新竞争容量；只按token数排队，或先选session再找node，都可能放弃有价值的prefix复用。一个替代分支先冻结候选、各node余量与资格，分别估计node-specific旧cache credit、短时间内的tool-return readiness与token footprint，再联合选择session–node assignments。估值可以按三元组的字典序比较，但“cache优先、readiness次之、token数最后”是一项明确策略选择，不是最低延迟或公平性的自然定律。Cache age折扣只降低旧观测的信用，不改变engine实际有效性；预测到期也不等工具完成，过期预测只给予有界probe机会。<!-- source-family:SF-2026-ARXIV-2610-37230 -->

[有限tool-aware调度对照](https://arxiv.org/html/2610.37230v1#S3)用向上取整的成本、向下取整的容量求解多node DP，只对该冻结离散问题exact，可能排掉原连续可行方案。异步搜索超预算回启发式，执行前再校验live-state资格和容量；这些都不认证全局online最优或无饥饿。所测SWE/Terminal工具负载有latency反退，history margin也不是单call覆盖保证；记录的planner work/run未计exhausted searches与fallback，不能当完整CPU开销。观测采集、预测、搜索/回退、重验与KV恢复全计费；工具时长漂移、状态过期或容量/净收益不可靠时，保留observed-completion、保守admission和已验cache/load启发式，而不是让ready分数绕过endpoint决定。

Review note：`SF-2026-ARXIV-2610-37230`，2+2+2=6，exact-v1 §3/4/AppA/B/I；采用lex-value/frozen-DP/live-revalidate分责，不授全局online最优、margin校准或完整planner开销；root必要层已过，owner/PRE/POST待完成；未核代码/复现。

## 37176 → AGENT-RAG / Ch76

位置：`books/part-07-agent/76-rag.md`，`SF-2025-ARXIV-2509-12384`独立marker之后、`阶段并行还会改变索引的算法状态…`的2510.02774之前。左段已有vectorDB三阶段资源分账，右段是GPU改构图；均未解释不改logicalgraph的adjacency lossless codec与在线解码布局。

完整拟稿：

向量压缩后，ANN graph 的邻接ID与offset可能反而成为索引驻留的主要部分；只继续降低vector bits，不会消除这份容量。若保持logical graph不变，可先离线重排node IDs以缩短同一邻接表内的ID gaps，再按邻接表边界独立编码，在线只解码当前展开的邻居。byte-aligned SIMD codec以略多bits换更快随机访问，offset另用支持随机访问的单调编码；vectors与graph共同重排，最后输出结果时才经inverse map返回原ID，不能只换edge编号。<!-- source-family:SF-2026-ARXIV-2610-37176 -->

[低degree HNSW的受限对照](https://arxiv.org/html/2610.37176v1#S3)中，较小的逐bit codec仍可明显拖慢query，短邻接表也难摊销reference-chain元数据与追链。lossless只相对既有邻接与ID映射，不把ANN变exact或认证答案相关性；更少edge bytes也不等整库、P99或全RAG同比获益。离线permutation、inverse map/offset、解码buffer和重新发布索引均计费，原文未验证动态增删/持续重排一致性；图更新频繁、布局难共迁或解码不能摊销时，保留原邻接、vector量化与已发布索引，不由一次CPU局部容量—均延迟结果批准生产SLO。

Review note：`SF-2026-ARXIV-2610-37176`，2+2+2=6，exact-v1 §3.1–3.2/4–5，采用adjacency-list-aligned lossless codec与ID/vector共同重排；保offline费、codec负面、index/ANN/semantic分责与生产观察边界；root必要层已过，owner/PRE/POST待完成；未核代码/复现。

## 37200 → INFER-TENSORRT-LLM / Ch49

实际owner：Ch49现232–238“融合决策与数据搬运可以分层表达”先scalar/tile IR分离再跨reduction repair；现270以后讨论launch/graph/persistent。现有IR和资源合同不承载vendor opaque LTO组件仅靠manifest联合放置并生成跨组件transfer的接口，因此不是仅增加一个编译器名字。精确位：该小节第一段“延后layout不等于省略tensor lifetime或数值验收”之后、下一段“跨reduction的融合还可能先改写依赖”之前。

完整两段：

如果计算组件只有可链接的预编译 LTO device object，不必为了融合重新取得每个组件的源码：可以让组件同时公开可调用入口和 manifest，声明资源、生命周期、同步协议以及产出 tensor 的类型与布局。链接器先检查 producer/consumer 的事实是否相容，再共同安排 shared memory、barrier、warps 与 tensor memory，并生成必要的数据搬运；LTO负责消除连接 stub。这样将“实现组件”和“连接组件”分开，但资源求解只在组件既定schedule内放置，不会替它重排内部计算。<!-- source-family:SF-2026-ARXIV-2610-37200 -->

[受限合同链接对照](https://arxiv.org/html/2610.37200v1#S4)的transfer限同CTA支持的类型与布局，不自动合成跨GPU collective；声明之间一致，也不证明opaque代码遵守声明，资源后验检查失败仍应拒绝产物。相同source与连接代码的monolithic control支持较小组合开销，却不认证任意fusion免费；所测attention替换在短context仍可更慢，upstream缺陷也须在双方同修。Manifest/typed facts维护、联合placement、transfer与LTO、post-register验证及完整数值回归都计费，架构和CUDA major改变还需重建。合同、资源或净收益失配时，保留独立已验kernel、原monolithic实现和显式搬运，不由可链接批准任意组件安全或服务SLO。

本人注：SF-2026-ARXIV-2610-37200，2+2+3=7，exact-v1 §3/4.1–4.5/5.1–5.2/5.5/7；只组件声明/联合放置/单CTA transfer与代码可信边界，same-source与短context反侧；root R15必要已过，PRE/SAVE/POST待核，未核实现/复现。

## 36434 → PLATFORM-EVALUATION-SYSTEM / Ch66

实际owner：Ch66现5084–5096“Agent与Kernel都要按真实Contract评测”已有终态/sideeffect、完整kernel规范及framework integration；5371–5382已有hidden-shape/fixture和时钟隔离。这些承载外部evaluator主权，但未给同模型下单shape→整覆盖改变goal-only/workflow相对排序的具体控制轴，不将其另写Ch81重复。精确位：现5094“Kernel评测则必须超越数值tolerance…”整段之后、下一段LogiSafetyGen之前。

完整两段：

比较通用goal-only Agent与专家workflow，还要把模型能力和任务覆盖范围分别控制：同一模型只优化一个shape，与同一预算组织一组shape的共享实现，是不同任务。可先固定模型、硬件、最终harness和搜索预算，在单点与完整覆盖两种scope下各做对照，才判断领域规则或工作流组织是否值得。Agent自制check只用于开发，最终correctness与性能由外部原harness重验；补齐被漏掉的输出（如attention的LSE）可能让原先的“通过”失效。<!-- source-family:SF-2026-ARXIV-2610-36434 -->

[受限同模型反证](https://arxiv.org/html/2610.36434v1#S4.SS4)中，Fable5.1的workflow相对goal-only在single-shape略差、full-coverage却较好，说明scope会改变设计选择，不证明普遍无需专家规则或workflow永远更强；goal-only仍有工具substrate、任务说明与数值oracle先验，公开workflow复现也不是原团队的全部内部过程。两者的领域先验和覆盖组织尚未单独因果分离。生成、profile/重试、人工harness修核与最终回归均计费，kernelspan不等开发全费；控制不齐、fixture资格不足或净收益消失时，保留简单goal-only基线、已验workflow和独立重测，不从一张最快kernel榜批准整个研发流程。

本人注：SF-2026-ARXIV-2610-36434，3+1+2=6设计反证深入，exact-v1 §3.1–3.2/4.1/4.4–4.5/6；same-model×scope与external-harness，保24h/B200/不同专家预算与lse反侧；root R15必要过，PRE/SAVE/POST待核，未核代码/复现。保持原三维，前版提案误写2+2+2已更正，并非新reach证据。

## 37033 → INFER-GPU-MEMORY / Ch54（有限电路接口，不采用proposed封装）

实际owner：Ch54现128–136的2606.05511 DRAM row/capacity和2510.02099 ReRAM LUT读出数值边界，Ch49现248–257 CIM映射/带宽讨论；都没有一份SRAM MAC datapath在确定性相似度构造与有状态随机求解之间切换、按符号/幅值bitplane分责的机制。差额不是把既有QUBO用于RAG，原QUBO目标不入Books；拟仅解释实测macro的数值保护/噪声控制与状态刷新接口。唯一owner Ch54，精确位：2606.05511两段后、下一段“沿用第49章的子集和查表执行”之前。

完整两段：

近存datapath也可以在确定性运算和随机搜索之间分时复用，而不为检索另造一条纯solver通路：先用同一MAC构造相似度项，再迭代读取所存系数计算局部能量。若以低电压伪读取错误提供扰动，符号位与幅值位不能获得同一错误许可；一条受限SRAM实现保护sign plane，只在部分magnitude planes启用噪声，并逐步减少启用的planes作为数字“降温”。恢复名义系数还须保持当前搜索state，不能把刷新coefficients当成重启solution。<!-- source-family:SF-2026-ARXIV-2610-37033 -->

[实测小macro与模型化扩展](https://arxiv.org/pdf/2610.37033v1)支持上述分工，但0→1与1→0错误不对称，plane数量不是理想物理温度，局部找到小QUBO最优也不认证任意候选集。28nm macro实测、测量参数驱动的大问题行为模型与proposed HBM/HBF封装必须分开；macro-normalized能耗不等整包，pipeline估算还同时改变retrieval费用，不能把全部降耗只归solver。候选/embedding与系数制备、host控制、refresh、全部搬运和LLM消费都计费。误差、搜索质量或完整预算失配时，保留确定性数字MAC、成熟CPU/GPU求解和原memory路径，不从局部物理随机性批准全RAG能效或生产SLO。

本人注：SF-2026-ARXIV-2610-37033，2+1+2=5采用接口深入，exact-v1 PDF必要pp1–11/实看p10F8/9；只共享construct/solve与bitplane噪声/refresh-state差额；root R15有限必要过，PRE/SAVE/POST待核，无代码/复现/全封装实测。

## 36339 → TRAIN-DISTRIBUTED-TRAINING / Ch36

实际owner：Ch36现258–283 SHARP/CollNet和EPIC/位宽分责已讲网络执行归约，但没有AG和RS的方向不对称使两种通信互相重叠才降低每rank链路bound的条件。现341–367是通信/计算共享资源、FlashOverlap内部slice次序；未承载这项通信–通信互补。唯一owner通用collective机制Ch36，推理MoE只是有限证据，不另在Ch21/52重复推导。拟精确位：EPIC2605.18683整段之后、下一段“低精度payload也不意味着树内每条链路…”之前。

完整两段：

网络卸载还可能改变两种collective能否互相重叠，而不只减少一次归约的端点工作。若AllGather由switch multicast完成，每rank发得少、收得多；ReduceScatter由switch先归并非root贡献后交root本地相加，则发得多、收得少。令 `N` 为ranks数，`S` 为完整gather/RS输出buffer的字节量（含padding），而非每rank自有payload。全双工、line-rate且大消息主导时，单独一种的带宽下界可与ring相同，但同时运行两者能互补链路方向：每方向由ring的 `2(N−1)S/N` 降到 `S`。这要求持续维持两者在途，N=2也没有该收益，不是任意网络上“网内一定更快”。<!-- source-family:SF-2026-ARXIV-2610-36339 -->

[受限MoE prefill原型](https://arxiv.org/html/2610.36339v1#S3)以band流水重叠AG/FFN/RS，统一分片边界与单调epoch，空band仍推进counter并参加barrier；否则更细流水也会读未写数据或死锁。AG/RS会复制未被expert使用的tokens，低top-k或大EP下仍应比较稀疏all-to-all。四EP accelerators加第五switch emulator、OLMoE fp16与指定RoCE带宽的结果，不是实测交换机或Decode/SLO证书；TTFT与其倒数推导的throughput也不是两个独立收益。Padding/buffers、root本地归约、barrier、角色资源、profile/kernel variants及额外网络设备均计费；硬件接口、数值、方向重叠或净收益失配时，保留endpoint ring、稀疏all-to-all与较粗流水，不由emulator批准生产fabric。

本人注：SF-2026-ARXIV-2610-36339，2+2+2=6采用接口深入，exact-v1 §2.2/3.1–3.5/4/5.1–5.3；方向互补/统一band+epoch，保line-rate/余量/模拟switch、cosine非bitwise与全费；必要/owner/PRE/SAVE/POST待核，未核代码/复现。

## 37657 → PLATFORM-SECURITY / Ch72

实际owner已读Ch72现1070–1102完整：从文本到控制权链、传感器、28988 attention只作locator与旧规则fallback。并无训练每head/layer的querychannel×keychannel相对bias来约束读取这条替代分支，不能把其当已有sensor实例。精确位：2610.28988整段之后、下一段“旧的静态规则在强格式…”之前；保留旧locator与独立授权链。

完整两段：

读取路径也可以接受受限训练，而不只在读完后用attention作告警：由可信接口先给token赋trusted、untrusted或template通道，再为每layer/head学习query通道到key通道的gate，将 `log(sigmoid(g))` 加进softmax前的logits。它调节不同来源的相对读取量，让部分head少读不可信指令、其他head仍处理其内容；base参数冻结也不等模型行为完全不变。带显式attention sink的模型还须给sink单独的key通道，一起验收归一化；训后内容与sink gate不同，全同来源输入仍可改变输出。<!-- source-family:SF-2026-ARXIV-2610-37657 -->

[受限dense-attention防护](https://arxiv.org/html/2610.37657v1#S3)提高所测攻击预算下的鲁棒性，却不负责来源标签和真实用户授权，也不适用于没有pairwise logits的linear attention。固定高预算白盒攻击仍可大量成功，AgentDyn等良性效用还可退化；抑制发送也不等识别注入，probe相关性不授因果意图。Gate训练、数据/模板、sink/kernel适配、LR搜索与良性/自适应攻击回归都计费，少参数不等免费部署。来源可能被错标、任务合法需要外部指令或效用/预算不合时，保留原模型、已验隔离与独立policy/action审批，不让更低ASR代签端到端安全。

本人注：SF-2026-ARXIV-2610-37657，2+2+2=6安全深入；exact-v1 §3/4.1–4.3/5/6/D/F核心/J1–4，保sink、budget/ASR口径与效用反侧/全费；当前v2无具体notice，未倒灌。必要/owner/PRE/SAVE/POST待核，无实现核验/复现/安全保证。

## 37364 → MULTIMODAL-REPRESENTATION / Ch23

实际owner已读Ch23 1372–1402、1491–1508：已有Early fusion序列预算、MoST模态routed/shared容量与shared-selfattention元数据；不承载额外text lookup PLE在非文本soft tokens上的输入缺口。此差额是同一multimodal输入表征向各层供给的接口，不重写通用FFN/Transformer公式。精确位：Shared self-attention开篇“没有这些元数据…非语义邻居”之后、下一段“共享图还要区分允许读取与哪些头…”之前。

完整两段：

同一输入sequence进入共享主干，还可以在每层保留一条直接读取原输入的残差支路，而不只依赖逐层演化的hidden。若这条支路另按text token ID查一张表，连续image/audio soft tokens就没有同一种查表输入；一个替代分支直接复用主embedding与各modality encoder投影后的统一输入，为每层独立投影、归一化，再由该层hidden的GELU gate调制并投回主宽度。这里的gate不是校准置信或模态授权，它只是控制残差贡献；删除额外text表也不意味着删除原embedding或免去modality encoder。<!-- source-family:SF-2026-ARXIV-2610-37364 -->

[受限多模态embedding消融](https://arxiv.org/html/2610.37364v1#S3.SS1)在中间训练recipe支持projection-only相对lookup的局部取舍，但小均分差没有显著性证据，不能推任意主干或所有输入都更优。按层投影/归一化、完整encoder与主干、蒸馏/contrastive及embedding回归都计费；curriculum表同时改变训练目标组合，不能将整份模型收益只归这条支路。输入接口、质量或净预算不合时，保留原text PLE、独立encoder/projector或普通共享主干，不从统一shape批准语义已一致或更低Serving成本。

本人注：SF-2026-ARXIV-2610-37364，2+1+2=5采用PLE接口深入，exact-v1 §2.1/2.2/3.1T2及curriculum反侧；Oct28新technicalreport不重计Oct06modelrelease。root已准入及核心核，完整owner/PRE/SAVE/POST待核，未核源码/复现/全模型Pareto。

## 37553 → TRAIN-GRPO / Ch33

实际读125–143含32572噪声teacher、RESTRAIN逐label/冻结权重与后续外部draft/变体。已知多数共错不是真值、固定prompt权重关闭在线feedback，但未解释跨题共享参数使局部锐化与共同行为模式竞速；加入本命题不是再重复reward不等accuracy。精确位：2510.02172独立marker后、下一段“外部轨迹也可以只改变训练prompt的条件分布…”之前。

完整两段：

即使逐题的多数自强化都能使答案分布变尖，共享参数仍可能把不同题拉向同一个答案。一个可解分支将每题logit写为自身状态加共享方向，在均匀抽题、小步平均动力学下，每题只得到约 `1/N` 的更新份额，共享方向却聚合全体题的偏移；不确定题对共同扰动的响应可以暂时放大。最终是否翻转答案，取决于局部锐化先离开不稳定区，还是共享偏移先累计足够大，不是看某步entropy低或自评reward高就能判断。这个dataset-size效应依赖该耦合与采样模型，不是“增加数据必然有害”。<!-- source-family:SF-2026-ARXIV-2610-37553 -->

[小Transformer与可解模型的直接反侧](https://arxiv.org/html/2610.37553v1#S6)还表明，维持跨题答案的边缘平衡，只抑制一种uniform共享模式；其他与任务无关的模式仍可能使答案平衡而accuracy跌到chance。初始kernel的风险排序也低估实际塌缩，不能把fixed-kernel或toy阈值搬成预训练LM的稳定许可；antisymmetric双forward只是在匹配任务对称性下的示范。全部采样、跨题gradient/kernel诊断、额外读出与最终外部正确性回归均计费，未测的confidence curriculum不当已验修复。共享模式、真实标签或收益未核时，保可信outcome监督、较保守更新或无更新推理，不以边缘entropy/共识稳定代替逐题能力保持。

本人注：SF-2026-ARXIV-2610-37553，3+1+2=6设计反证深入，exact-v1 §3/4.1–4.6/6/7/A2/A3/A6/A7/B1–2；保smallstep/fixedkernel/meanfield、initialG0反例与uniform-only remedy/全费。root R22必要通过，actualowner/PRE/SAVE/POST待核，未核代码/复现或pretrainedLM。

## 37386 → INFER-TENSORRT-LLM / Ch49

实际读现803–831共同addressable sparse路径、2602.14452 activation×columnnorm+quantile阈值、共享representation与2606.00567 column测量完整两侧。旧正文已有阈值不固定support、校准/runtime分责，但没有将每token read budget从score中分开，也没有复用sketch激活/低rank恢复skippedchannels。root R21首必要完整复用，作者仅核拟采用§5.1–5.3原文（非第二全Methods）。精确位：2602.14452整段后、下一段“共享representation不意味着共享实现”之前。

完整三段：

评分函数、保留规则与实际读取预算还应分开：固定score阈值只固定准入分数，不固定每token通过多少channels；若要固定本轮读取份额，可以在相同score上取top-k，再在相同实际reads下验质量，而不先假定离线校准必需或有益。MoE还应先按原router确定experts，再将channel估计activation、router weight与down-column norm共同换成output尺度，在已路由集合中全局分预算；这不同于重新路由experts，也不意味着相同reads就保相同答案。<!-- source-family:SF-2026-ARXIV-2610-37386 -->

估计全部channels也会先读一份权重。一条weight-only分支用旋转后的ternary gate/up sketch筛选，只对保留项读取完整weights；对未选项不直接置零，而复用已算sketch activation，经全层down columns的低rank子空间与各column投影系数恢复近似输出。更少精确读取换来sketch与recovery常驻，weight-only部署仍有开发数据选block/screen/rank的成本；不同精度screen的质量与辅助内存也各有优劣，ternary不是普遍最佳。

[受限读量与执行对照](https://arxiv.org/html/2610.37386v1#S4)支持这个分工，但matched-realized-read并非所有阈值都差或top-k无损；恢复仍有近似误差。原dense/shared模块和full-model Prefill不随routed-expert份额缩小，Gemma baseline补同样dense-MLP重叠后收益也变小；排Prefill的Decode计时与batch曲线插值不是完整请求SLO。Sketch/recovery制备与驻留、top-k/索引、实际读入、完整模型质量和执行回归都计费；长context、大batch、质量或净预算不合时，保较多精确channels、成熟量化/已验selector或dense路径，不由少量expert reads批准通用容量或生产吞吐。

本人注：SF-2026-ARXIV-2610-37386，3+2+2=7设计反证深入；首必要root R21 §2–7/B/C/G直接消融/J实际独核复用，作者只核拟采§5与actualowner；保equalreads/开发费/recovery与speed反侧。actualowner/PRE/SAVE/POST待核，未核代码/复现。
