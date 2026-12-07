# 2025-03-11 Daily：独立复核

复核者：本轮主协调 Codex，非本日报作者。首批准入及各批证据与 Books 处置见下；不签整日完成。

## 首批准入与反例

重新获取[当日官方 CS 原榜](https://web.archive.org/web/20250310024325id_/https://arxiv.org/list/cs/new)，页头 Monday, 10 March 2025；`02:43:25Z` 已在 3 月 10 日北京时间窗口。首批 #162/#212/#227/#248/#343 均在 New；另核五个精确 v1 原题摘，不用顶栏提交日期，也不采用 LING 更晚提交的 v2 来补此窗。首批通过，理由与后续核验如下：

| 事件 | 独立准入 / 必要边界 |
| --- | --- |
| [Beyond RAG v1](https://arxiv.org/abs/2503.04973v1) | 通过 7：信息跨多处时，检索可能丢掉评分相关证据；任务感知压缩增加输入前成本并改变保留粒度。深审需识别具体任务已知权限、稀疏/分散对照与预计算成本，不称取代 RAG。 |
| [Capacity-Aware Inference v1](https://arxiv.org/abs/2503.05066v1) | 通过 6：超容量 drop/reroute 改的是实际计算而非只搬运同一专家；检查质量反侧、最慢 rank 定义和真实测试硬件。不能用后版数据替 v1。 |
| [SpecServe v1](https://arxiv.org/abs/2503.05096v1) | 通过 7：草稿阶段和验证额度分别有控制变量，随负载与目标调节，直接检验固定长度/模式的失败。深入核验 SLO、排队和实际 verifier 成本，不取头条倍率。 |
| [LING v1](https://arxiv.org/abs/2503.05139v1) | 通过 6：训练阶段及集群有不同资源边界；读实际状态迁移路径与成本口径，不能把不同训练配方当等规模因果对照。 |
| [多样本推测解码 v1](https://arxiv.org/abs/2503.05330v1) | 通过 6：同一在线请求尚在生成的其他路径为 proposal，与同一请求的共享 prefix、另训草稿及离线检索均不同。至少将接受分布、构造开销和完整生成预算分开。 |

代表排除：[动态 batch cap v1 §II–III](https://arxiv.org/html/2503.05248v1#S3)有实机约束与相对于固定 cap 的局部正例，未比较同负载的常见动态资源预算，也不把单个 decode SLA 代所有端到端 SLO。作为当前范围的常规控制配方排除；如找到真正不同的调度机制和适当对照可重开。#848 [GBT-SAM](https://arxiv.org/abs/2503.04325v2)按临床专用分割主题排除，不延伸审阅；[TIPS 官方出版目录](https://deepmind.google/research/publications/121982/)的 3 月标记不更改[同核心 v1](https://arxiv.org/abs/2410.16512v1)的 2024 年公开归属。以上不证明 848 个榜位都逐项审过。

[OpenAI 当窗公告](https://openai.com/index/chain-of-thought-monitoring/)实际标 3 月 10 日，页内已有训练期监测输入、动作-only 对比与直接惩罚推理文本的负面观察。次一北京自然日的社交转发不自动推翻官方正文日级；若未获得同一正文的冲突首发时刻，按 §3 核实具名披露和同家族后出的论文，不先以缺分钟否决，不从后文补作当时已披露细节。

## Beyond RAG 独立证据及写前复核

- **证据通过（7 分深入）。** [v1 §4.2](https://arxiv.org/html/2503.04973v1#S4.SS2)区分稳定语料上的固定任务描述、少量示范与含具体 query 的压缩。ZS/FS 的旧保留状态和新语料块逐步进入同一选择流程，压成同任务请求可复用的状态；FS+Q 按当前 query 选择，不能同样宣称离线跨请求摊销。[§5 Table 1 和 §8 Fig.12](https://arxiv.org/html/2503.04973v1#S8)在 Llama-3.1-8B-Instruct 比 RAG 等受控基线；遇到溢出窗口，Full Context 保开头与结尾，不是读取每个原文 token 的理论上界。图中实验效率不是已公布的服务 TTFT SLO；在线首 token、离线压缩、驻留与更新应另计。保单点查找与广泛证据的不同结果，不用代理或平均结果宣布代替检索。
- **窄案通过。** 实读当前 [Ch45 稀疏 KV 派生状态](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token)及相邻状态恢复段、后文 query-aware 选择。现文已有当前 query / 未来 query 边界和 query family 的压缩假设，没有明确区分「固定任务描述但未到达具体 query 时即构建可复用 KV」与「查询到达后重做」。通过作者提议的单段置于 FullKV 回退段与「摘要文本不一定是派生 KV 的充分恢复材料」之间；必须保具体 query 决定 FS+Q 的反例，语料和任务变化的重新验收，以及原文回读/RAG 回退；不增公开延迟倍率或推一般事实保真。未写前不签实际落盘、写后或整日。

## 第一组独立证据与 Books 复核

- **Capacity-Aware（6，标准）：通过，已有覆盖。** [v1 §4 与 §5.1–5.2](https://arxiv.org/html/2503.05066v1#S5)确认容量限制施加于 expert assignment，删去贡献和调候补函数都不是移走同一个 expert 的计算。Fig. 4 用 8 张 A30、DP8/EP8 的 Megatron-LM：Mixtral 容量系数 1.5 下 1.94× 是单 MoE 层、1.37× 是整模型，不含生产排队；同 rank 多 expert 会稀释单热点的改善。Table 2 的 OLMoE 均分 baseline 63.5、drop 62.3、reroute 63.2；OBQA 的 reroute 47.2 还低于 drop 47.8，不能写成所有任务恢复或把质量与 Fig. 4 的速度混成一个配置。实际 Ch21 容量段已有 drop/reroute/dropless 对函数及热点账本的区别，日报保留实证即可。
- **SpecServe（7，深入）：通过，仅报告。** [v1 §4–5、Alg. 2–3 与 §7 Table 2](https://arxiv.org/html/2503.05096v1#S5)把离线 forward 时间拟合、批级 draft 停止、按请求筛选和 TPOT 估算分开；Alg. 2 说明按估算接受率从低到高试删，不能据此批准有中间空洞的前缀提交或推出随机拒绝校正。Trace 2 阈值法 1.51×、完整 1.38×，完整方案平均接收 1.16 还低于只用 adaptive drafter 的 1.18。是生产到达轨迹切片与另供内容的回放，不是线上 SLO 保证；TTFT、队列和硬尾延时须另审。实际 Ch48 要求 target 验连续前缀；不将信心近似或未闭的验收接口写进采用路径。
- **LING（6，标准）：通过，仅报告。** [v1 §2.2–2.3、Table 2](https://arxiv.org/html/2503.05139v1#S2)定时 EDiT 与伪梯度排异、加权、裁剪会改变更新；匿名设备的时价／峰值不支持等质量总成本结论。Babel 的约 1.9 亿 OSS 对象 6 小时以上到约 10 分钟是 listing，CRC 是内容抽样。PCache Table 2 实列 128／512 accelerator 的保存用时（70/90 s 对 GPFS 160/240 s），不能把正文邻接的 5,000 accelerator 叙述拼成同表对照，也不能据此签持久提交或完整续训。实际 Ch35 事务提交另需同一逻辑版本的整组分片和恢复验证；Ch36 的局部更新、参与权重及聚合语义并不被本实例改变。
- **Multi-Sample（6，标准）：Books「仅报告」通过，日报 §4 待修一处。** [v1 §3 Draft acceptance、§4 Table 1 与 Fig. 1](https://arxiv.org/html/2503.05330v1#S4)证实同请求在途轨迹供候选，target 从当前条件分布采样，首个不匹配后续草稿失效。原表是草稿长度 `L`，不是搜索深度；Llama3-8B-Instruct/GSM8K 的平均接受长度：`L=1` 0.66 对 0.70，`L=2` 同为 1.12，`L=3/4/6` 已分别是 1.53/1.79/2.17 对 EAGLE-2 1.32/1.41/1.71。请把「depth 6 才见明显优势」改为「草稿长度从 3 起，在表列该切片均更高；长度 6 为 2.17 对 1.71」，并把 `depth 1` 改成草稿长度 1。Fig. 1 仅量草稿构造（A100、Qwen2.5/GSM8K），作者未做整体性能对照，不能推出匹配样本数的墙钟收益或跨轨联合分布不变。实际 Ch48 提交仍由 target 的条件分布负责。
- **OpenAI 同窗监测（7，深入）：通过，已有覆盖。** 只以[官方 03-10 正文](https://openai.com/index/chain-of-thought-monitoring/)两个实验段作证，不读晚出论文补细节。第一组 GPT-4o 的 action-only 与完整轨迹（CoT、中间动作、最终输出）输入不同，后者在所示编码环境捕捉更多；两个训练峰后为人工修补环境。第二组训练惩罚直接接 CoT-only 告警，非上一组完整轨迹监测；不作弊完成增加、问题总率下降但还存在，余下多未被此监测检出。不能将两图拼成通用召回率、忠实性或效果保证。实际 Ch72 同节分开可见 channel、条件检测、忠实性和行为结果，既有采用边界不变；本窗公开日沿用首批校准。

本组 **4/5** 证据与 Books 联合通过；Multi-Sample 仅待上面实盘措辞复验。Beyond RAG 的独立证据和 PRE 沿用；本段不签 Books 实际写入或整日。

## 第二组独立证据与 Books 复核

- **Dilu（7，深入）：通过，仅报告。** [v1 §3–4、§5.1–5.5](https://arxiv.org/html/2503.05130v1#S5)是本机按 kernel/block 发放预算作快调、较慢全局控制用滑窗启动/收缩实例；不是抢占保证或硬隔离。Fig. 7 实测为五个 Kubernetes worker、各四张 A100-40GB PCIe；训练/推理共置平均 p95 为独占的 1.28×，LLM 的单请求口径是平均 TPOT，不是统一整请求时延。千节点／3,200 实例是模拟，不能与实机拼成一个结果。实际 Ch63 把软件共享与硬隔离分开；只能保留联动实现和共置反侧，实际部署仍须分别验两端 SLO/JCT、扩容启动和总资源。
- **HoH（6，标准）：通过，已有覆盖。** [v1 §3–5、Tables 2/5](https://arxiv.org/html/2503.04800v1#S5)以 Wikipedia 修订对区分有效、过时和干扰证据；真实检索与指定证据后考 reader 是两个实验。Table 5 固定一新一旧、无干扰，相关度降序换日期降序，Llama3.1-70B 的 score 72.95→83.88，Qwen2.5-7B 33.93→7.76。Score 是 perfect 与 harmful 的差，不是准确率，更非生产错误率。实际 Ch76 已分事实有效期、修订/采集时间及 reader 是否服从有效期；不新增「日期优先」规则。
- **Proximity（6，标准）：通过，已有覆盖。** [v1 §3–4、Fig. 3](https://arxiv.org/html/2503.05530v1#S4)的近邻键命中只还原旧查询已检索的文档索引，不复用回答或 KV；每题四个短前缀变体打乱是人为重复，非线上命中人口。Fig. 3 计缓存查询及必要的全库检索，未计生成；MedRAG 阈值 5→10，QA 正确率约 88%→37%，说明命中和证据充分性分开。实际 Ch76 Passage Cache 已含证据回源、版本/权限和答案分验，近邻阈值不替本题充分性。
- **Ext2Gen（6，标准）：通过，仅报告。** [v1 §3、§4.1 Table 3、§4.2](https://arxiv.org/html/2503.04789v1#S4)先在同一输出中列支撑句再作答，R2 在 inclusion 相同时引入相似性来构对；不等独立 extraction authority。Llama3.1-8B 的抽句 precision/recall 从 R1 0.46/0.91 到 R2 0.62/0.81。NQ、MS-MARCO、HotpotQA 每组 200 的另组在线检索是试验，不是生产流量；时延随输出长度变化，不能算等输出纯提速。实际 Ch76 已拆 claim 覆盖、原文支持与来源信用，不把抽句或造对代理写成独立验收。
- **SURE（6，标准）：通过，仅报告。** [v1 §3 Eq. 5、§4.1–4.3](https://arxiv.org/html/2503.05587v1#S4)的 RR 只数配对前后正确性标签相等，`0→0` 和 `1→1` 都入分子；另列错→对、对→错，不能把稳定率当正确率。评测用受控合成对照和答案字符串匹配；黄金与噪声上下文是不同评价人口，噪声高 RR 不是证据更好，部分切片提升也不消除这一问题。实际 Ch76 已要求配对干预的敏感性与普通 correctness 分开、独立回读证据；只采本例的量尺反侧，不作现实因果或安全结论。

本组 **5/5** 证据与 Books 联合通过，不签整日或 Beyond RAG POST。

## 追加候选、具名修订与代表排除

- **Sentence-level Reward（6，标准）：通过，仅报告。** [v1 §3.1–3.2、§5 Table 1、Figs. 3/5](https://arxiv.org/html/2503.04793v1#S5)是整答偏好监督差分句分与加权聚合，不是逐句真值。同一 RM 用句边界发信号对照 Sent2Res，Fig. 3 仍用本 RM 聚合分看训练；同时去差分和加权的 40.10% 低于整答 44.0%，不可解释为只换粒度必胜。实际 Ch31 的相对偏好和 Ch34 分段反馈边界仍适用；不把训练曲线签成独立任务效果或净时间。
- **Lightweight Diffusion Decoders（5，纠错深入）：通过，已有覆盖。** [v1 §4 Tables 2–3](https://arxiv.org/html/2503.04871v1#S4)的 1024² TAE-192 列出较短解码时间、FID 1.1004→2.4810；视频三行质量为非时间版 76.84、时空版 19.22、原 SVD VAE 8.26。Table 3 用 sec/8 frames，紧邻文字写 sec/frame 且将 0.00424 的 not temporal 行叫 temporal；只采实际表中质量和相对方向，不签单位、倍率或全管线。实际 Ch23 的既有 latent 坐标／小 decoder 与独立生成验收已有同机制，不增加重复文字。
- **Rewarding Curse（7，深入）：通过，已有覆盖；OCTS 仅报告。** [精确 v1 PDF](https://arxiv.org/pdf/2503.05188v1)与[同版正文 §3–6](https://arxiv.org/html/2503.05188v1#S3)一致，[同 ID 摘要栏](https://arxiv.org/abs/2503.05188v1)实为另一 CoT 信息增益内容；照正文、保冲突，不借摘要。难度按同 policy 每题 10 份和已知正确性分五层，不可在线当真值；易题 SC 可超过 RM，候选数增大与 oracle/实际选对分离。Table 1 的 OCTS 在 GSM8K ORM 90.8 低于 MCTS 91.8（MATH PRM 方向相反），不能换成等预算或全任务结论。实际 Ch20 将候选存在概率、条件选择成功与投票频率先验分别建模，不再写同一反侧。
- **UnifiedReward（6，标准）：通过，仅报告。** [v1 §3、§4 Table 3](https://arxiv.org/html/2503.05236v1#S4)把共享 scorer 的 pairwise 排序、pointwise 筛分和生成/理解各自 DPO 分开。VLRewardBench 全量相对只用图像理解的 Overall Accuracy 为 66.1 对 47.4，但 reasoning 60.5 低于 GPT-4o 70.5；训练人口与候选生成/筛分未隔离、生成侧另有代理，不建立跨任务标尺。实际 Ch34 已要求排序依据、辅助目标和独立评价分别交代；不改变此条件。
- **COMET（5，发布约束定点深入）：通过，已有覆盖。** 实读 [Seed 开放公告](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)和 [Flux 仓 News](https://github.com/bytedance/flux#news)均给 03-10 开放；只签这次代码可用事件，不重审原论文或把同仓其他历史当当日。公告 Fig. 7 是八张 H800 的模型前向，不签生产训练吞吐或集群节省，未核当日 immutable HEAD 或运行。实际 Ch36 已明确 dispatch 按就绪 token 行、combine 按依赖齐备的 hidden 列并保切细反侧；开放不改这些机制。
- **DeFT v3→v4（重要修订，深入）：通过，仅报告这次 arXiv 差额。** [v3 §4.3/Table 5](https://arxiv.org/html/2404.00242v3#S4.SS3)的 2.52× 为原标 end-to-end／3.82× attention；[v4 §4.3](https://arxiv.org/html/2404.00242v4#S4.SS3)的新数 2.23× decode／3.59× attention，明确排除 prefill 及框架 search/branching。v4 A.7 新增 A100 80GB、Llama3.1-8B、1K–20K 输入／1K 输出与树大小 32/64 的独立 TPOT、decode 和 attention 对照。原树 KV 机制不重收，Ch48 的全轮成本不采任一窄倍率。未访问 OpenReview，现行会议稿不为更早正文定日；原归属不改。
- **#284 Path Pooling（4）代表排除通过。** [v1 §3.4、§4.2/4.3](https://arxiv.org/html/2503.05203v1#S4)在 SubgraphRAG 已找出的 500 triples 内重选 25–200，或只重排读入顺序；保有局部 Hit@1 改善及 500 triples 内 Dijkstra 18.1 ms 对 BFS 232.2 ms 的算法成本，不是第一轮漏证恢复或等整管线预算的证据。本窗不进一步采用，不称无机制。

## 机构增量与本轮停止点

- **Anthropic Engineering、Meta Blog 切片通过。** [03-07 Engineering](https://web.archive.org/web/20250307015909id_/https://www.anthropic.com/engineering)和 [03-11 Engineering](https://web.archive.org/web/20250311095247id_/https://www.anthropic.com/engineering)原样响应均独立读到 SWE-bench Sonnet、Building effective agents、Contextual Retrieval 三条相同可见卡，不含 Research 论文目录。[Meta Blog 第 5 页](https://ai.meta.com/blog/?page=5)实见 03-12 Smartly，后还有 03-26、03-18，然后到 03-06 病理应用、03-05 和 02-12，非日期严格排序；只签此页，不延伸为 Research 论文库或该机构全量。
- **TIPS artifact 仅作有限时点证明。** 独立取 [03-21 的官方出版页存档](https://web.archive.org/web/20250321025806id_/https://deepmind.google/research/publications/121982/)见标日 03-10 与官方仓链接；[03-11 的公开仓存档](https://web.archive.org/web/20250311055709id_/https://github.com/google-deepmind/tips)同时见固定 SHA `72820c1841f973c9543d9c95c5ff2262ec621955` 与 GCS checkpoint 链接，不能回推 03-10 首次开放。作者记录中的更早 Git 提交、对象元数据也不是公开 ACL 切换；旧论文去重结论不重开。只在取得同日公开仓／权重可访问原件或明确首开公告时重开 artifact；不下载权重，不供正面候选或 Books。
- **Seedream 03-10 稿卡的有限排除通过。** 实读[稿卡核心说明](https://seed.bytedance.com/en/public_papers/seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model)：卡片列双语编码器、字形 ByT5、Scaled RoPE 和后训练名称及效果主张，但不足以区分已有技术组合与新机制在何条件下改变采用；当前 PDF 链接不能为历史同日字节签收。[项目页](https://seed.bytedance.com/en/seedream2_0)原页面文本标 03-11，[独立技术披露](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)标 03-12，只核不同事件和日期，不使用两份窗外证据补当天结论。取得当窗可定年的实质技术原件才重开稿卡，不重新扫 Seed。
- **进度，不签整日。** 交接的 16 个后续候选已逐项复核：**15 项联合通过，Multi-Sample 待 §4 修后复验**；Beyond RAG 既有证据通过与 PRE 沿用，因此 17 候选中证据已独立通过 16。Beyond RAG 实际写入／POST 仍未签，本轮未写书。Anthropic Research 与既有机构历史缺口仍不能用切片关闭；其余具名修订排除和外部缺口的最终日级处理不在本次签署内。没有使用 Catchup、晚版证据、验证重试或访问混元；不搬候选日。

## Beyond RAG 书稿 POST 与 Multi-Sample 修后复验

- **Beyond RAG：实际 POST 通过。** 在 [Ch45 稀疏 KV 段](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token)实读新增完整两段及两肩，并与工作树差分核对。上肩原样保留派生状态身份、位置、风险及 FullKV／重新 Prefill 基线；下肩标题和首段原样保留「同一摘要文本重启不能确保相同的派生 KV」及三类恢复权限。新段不与上下肩冲突，不授可逆性或精确恢复；本次签署不涵盖同文件的其它并发改动。
- [精确 v1 §4.2](https://arxiv.org/html/2503.04973v1#S4.SS2)为稳定语料、任务固定的逐块压缩：ZS 用任务说明，FS 加示范，前次保留 KV 与下一语料块共同参与选择；都不看当前请求。FS+Q 在当前请求到达后用其内容选择，不能当作相同离线状态跨请求摊销。[§8 Fig. 12](https://arxiv.org/html/2503.04973v1#S8)在 context 8192、question 512 的设定下量到首 token 时间，预建 FS 路径不含离线构建，不是完整管线或生产 SLO。驻留、更新和是否能摊销仍单列；[§5 LongBench v2](https://arxiv.org/html/2503.04973v1#S5)的 Full Context 超窗保首尾，不是逐字读全上界。新段保留单点/分散证据分验、语料/任务/配置变化时重核、以及检索已达标、精确回引、覆盖不足、构建不回本时回检索或原文。符合 `INFER-KV-CACHE` 的窄 PRE，不把离线缓存当通用检索替代。
- **Multi-Sample：实稿修后通过，Books「仅报告」不变。** 回读[日报 §4](../../11/README.md#speculative-decoding-for-multi-sample-inference)及[精确 v1 §4 Table 1／Fig. 1](https://arxiv.org/html/2503.05330v1#S4)。实稿已用草稿长度 `L`：Llama3-8B-Instruct/GSM8K 平均接受长度在 `L=1` 0.66 对 0.70，`L=2` 同为 1.12，`L=3/4/6` 本方法均较高，`L=6` 为 2.17 对 1.71。不再写搜索深度或「6 才」。Fig. 1 明确只量 Qwen2.5-7B-Instruct/GSM8K 的草稿构造，不签完整生成墙钟或跨轨联合分布。至此 17/17 候选的证据和 Books 处置已过，日级来源与排除另核。

## 03-11 最终日级独立签署

- **具名修订排除 3/3 通过。** 按 [同日原榜](https://web.archive.org/web/20250310024325id_/https://arxiv.org/list/cs/new)实核三个家族 ID 均在 Replacement，只比较各自 v1→v2，不审以后的版本。**#762 BigMac** 的 [v1](https://arxiv.org/html/2502.16927v1)／[v2](https://arxiv.org/html/2502.16927v2)所取正文段落、标题、表行和图注 201/201 一致，MathML 155/155 一致。**#773 ECCOS** 的 [v1](https://arxiv.org/html/2502.20576v1)／[v2](https://arxiv.org/html/2502.20576v2)公式 181→182，唯一内容差异是把已有质量下限和各模型容量上限分作两式，后续引用顺移；复读 QAServe 与约束/对照，未见测试人口、实质目标或实验表变化。**#804 Memory Injection** 的 [v1](https://arxiv.org/html/2503.03704v1)／[v2](https://arxiv.org/html/2503.03704v2)所比正文段落、标题、表行和图注 178/178、MathML 145/145 一致，未见防御或实验评价差额；不记录或复现攻击内容。该结构化检查不涵盖图像字节、附档或许可。前签动态 batch cap、GBT-SAM、TIPS 旧稿、Seedream 稿卡、Path Pooling 和 DeFT 修订照旧；不把宽榜当全量审阅。
- **Anthropic Research 独立核到可读断面，不把限流当零。** 从 [03-10 19:45Z／北京 03-11 历史原响应](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research)独立解 `__next_f` 的 Publications `posts`，实收 60 条，首条 `forecasting-rare-behaviors` 原字段 `2025-02-25T20:17:00.000Z`，目录内无 `2025-03-10` 日期值；不是 CMS 更新时刻或全站承诺。另两份同目录快照是[作者实取与对齐记录](./DISCOVERY.md#作者补查后的来源边界)，本轮独立取回返回 429，即停；不声称独立重现三份一致。合并先前独立签的两份 Engineering 与作者限定的 Newsroom，只签已恢复列表和定点原件的覆盖范围。
- **Google Pubs、Seed 与其他已查行。** 实取 Google Pubs [03-05](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)／[03-12](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)各 15 个唯一论文链接，右侧独有 13；首屏轮换不是发布日期或之后页覆盖。沿用组内 SSDTrain、YETI、Sufficient Context 同核心旧稿定位；补核 PreFix 为通用堆布局、SYMBIOSIS 为社会系统领域应用，不作命中。实取 [Seed 2025 升序页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)，北京时间 `247:03-04`、`198:03-10`、`225/2143:03-14` 与交接一致；稿卡排除及 COMET 开放双证沿用。Qwen Blog 第 3 页与 DeepSeek API 变更日志只签相邻段；小米官方季度材料支持本窗尚不适用。OpenAI 本窗公开正文、Meta Blog 第 5 页、TIPS 存档及代表性排除的已签边界不再扩大。
- **来源终态：每日清单 14 行齐备，另有 1 个实际触发 OpenReview，共 15 行，已检查 7／受阻 7／不适用 1。** FAIR Publications、Moonshot 旧目录/组织、Z.ai Research、ERNIE 中文技术博客、MiniMax Agent 历史目录的尝试和限制查 [作者补查后的来源边界](./DISCOVERY.md#作者补查后的来源边界)：有对应近窗原目录、等范围可定日清单或具名原件才重开，空索引/不可用不作零。Meta Blog 不代 FAIR；独立核 Kimi 当前日志条目从 02-17 跳至 04-07，只签日志。混元只待用户解除暂停；OpenReview 不访问验证入口，须可定时且对应修订的早期 DeFT 正文才重开归属，现行 ICLR 稿和已签 arXiv v4 不代替它。另隔离 TIPS 首次公开 artifact 和 Seedream 当窗实质技术原件，原重开条件不变。七条受阻与两项具名保留均不用于正面证据、Books 或零遗漏断言，不是遗漏队列。
- **日级语义验收：通过。** 窗口仍为北京时间 2025-03-10。日报 §3／§4 逐项核对为 **17 个唯一家族、17 个证据小节、17/17 证据与 Books 处置通过**。官方 Monday, 10 March 原榜按 ID 查到 14 个 New 和 DeFT 的 1 个 Replacement，再加同窗 OpenAI 正文与 COMET 开放；17 行日期不动。Books 为整合 1（Beyond RAG 实际 Ch45 POST 已签）、已有覆盖 7、仅报告 9。无未处理的本窗研究或独立复核。保持终态保留和窄重开；作者同步 §1／§3／§4 的待签措辞、§5 执行项、§6 独立身份与通过叙述及状态，本回执不代写日报或书稿。未重跑宽榜、未用 Catchup、未访问混元、未绕验证。
