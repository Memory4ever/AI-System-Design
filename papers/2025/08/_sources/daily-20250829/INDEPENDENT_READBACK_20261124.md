# 08-29 · 独立证据与来源读回

复核者：Linnaeus（本次独立 Codex），非作者 Averroes 或 Mencius，不代理既有 Gibbs 或只读 CLI 身份。只核 [08-29 磁盘正文](../../29/README.md) 与 2025-08-28 BJT 窗口。分批记录实际结论。Books 纳入合同；不接受旧稿「本次仅报告／未纳入本次」作为实际处置，也不据节点标签代签采用。未改正文或共用文件。

## A 批：身份、准入复用与首批修订读回

**身份通过；首批准入复用。** 独立解析[本日原榜](arxiv-cs-20250828.html)，2,247,334 B、SHA-256 `764aa5f040bc4a89f46b137806edd1f93a1920650eb6e78427f0d5b0b2b875c9`，页头 Thursday, 28 August 2025；742 个连续榜位和唯一 ID。原榜 426 New / 44 Cross / 272 Replacement，核得 §3 全部 17 项按原序对应 #14/#75/#169/#194/#197/#223/#257/#301/#382/#155/#376/#25/#67/#208/#314/#339/#64，全部属 New；不把提交时间、档案捕获时刻或正式出版日期改成事件日。前九项的版本、准入主张和评分未变，复用 [Gibbs 首批](INDEPENDENT_ENTRY_20261123.md)；后八项以 B 批的本次直接核对为准，不使用作者转录的外部 CLI 附件作为本次独立完成。

**首批证据：9 项通过本层，其中 6 项实读回修订、3 项复用未变的先前证据。** 逐项比对 [首批意见](INDEPENDENT_FIRST_EVIDENCE_20261124.md)与磁盘 §4，检查时 README SHA-256 为 `6d4df66e5412e04d9b06c6846412f1d2658368f7777ccc2401da90640a47dcfb`。六项都没有把尚未核的 Books 或生产推断写成已验证事实。

| 项目 | 实际复核结论与证据边界 |
| --- | --- |
| #75 [HAP v1 PDF](https://arxiv.org/pdf/2508.19373v1#page=7) | 通过局部读回。§IV-C3 与 Fig. 8 图注分别支持 8×A100 2048→128、约 1.29× 和 8×V100 2048→64、约 1.57×，并非同输出条件。摘要与正文交换了 A100/A6000 峰值归属，作者未采用；256→2048 的 TP 反侧、ILP 联合布局和换权重代价仍在。PDF 图注可读，回放截图未返回，不声称重新量测图上柱值。 |
| #169 [Functional Consistency v1](https://arxiv.org/html/2508.19558v1#S4) | 通过局部读回。Table 6 四行独立加总 6,203/2,432（约 2.55:1），正文 3:1，作者不补猜。Table 7 的 BGE-M3 固定阈值 F1 与 §4.3–4.4 的 bge-en-icl 下游分析分开，未把原代码家族隔离或程序等价当已证。 |
| #194 [Context-faithful Experts v1](https://arxiv.org/html/2508.19594v1#S3) | 通过局部读回。Fig. 3 图注和 §3.3 确系在调路由后等数遮蔽原专家和候选专家；§4 是另一个微调问题。Table 3 OLMoE NQ-Swap EM 为 CEFT 90.5、FFT 88.3、ESFT 91.4，不可泛化为逐项占优或固定的专家职责。 |
| #223 [Vision-SR1 v1](https://arxiv.org/html/2508.19652v1#S3) | 通过局部读回。Tables 2–3 按 57.4 的同数据 Vision-R1 与 57.7 的去奖励臂分开；Table 4 的全部样本分母和 7B MM-Vet 7.0→8.0 反侧、Table 5 的 7B 纯文数学降而 3B 升均保留。第二遍的答案充分性不认证描述忠于图像。 |
| #301 [Memory-R1 v1](https://arxiv.org/html/2508.19828v1#S4) | 通过局部读回，限良性聚合。Table 3 固定维护器的 52.87 不用联合 62.74 替换；Table 4 的 Judge 60.14→62.74 不受 F1/B1 互换影响。只由评价支持受测选读，不签线上写入权限或状态正确性。 |
| #382 [Demonstration Selection v1](https://arxiv.org/html/2508.19999v1#S5) | 通过局部读回。先近似模型输出再算子集损失并聚合；Table 3 表注明确 19.7× 为 FLOPs，Table 4 为 DeepSeek-7B 各法各选 k 的三种子 F1，SST-2 的 GradRE 91.6 未胜 GradFS 94.2。不把小近似误差当排序或线上墙时。 |
| #14/#197/#257 | 核心命题不变，复用先前 Evidence：MultiPL-MoE 不签共享训练数据即同激活费用；RLTR 限良性聚合与 925 条人评对应，不签自动执行；Spotlight 保持完整 K/V 与候选读取区分、单卡内核与八卡端到端 decode 分开。不声称此次重测或重审全篇。 |

以上仅 A 批，不签尾批、全量来源、Books 或整日。后续只重开作者对上述采用命题的实质改动。

## B 批：尾批准入独立重核与 §4 证据

按原榜提取并读完下列 8 条 New 及 #605/#632 两条 Replacement 的完整题摘，直接打开精确版本、对照实际正文，不启动外部代理或变更模型。8 项准入均通过；7 项限定在已写正文的证据通过，另 1 项 CASC 只确认争议及隔离理由。下表对照 Books 标头已修、LFD 已更新的 README：SHA-256 `0ccda880c0c6545ff4a2ee601cd946aaa99820327ac38bae873ebfb00fa0aafc`。先前误报的 RGB 不是此版结论。

| 榜位与准入 | 独立原件与正文判断 |
| --- | --- |
| #155 [Blockwise SFT v1](https://arxiv.org/html/2508.19529v1)，6（2+2+2） | §3.3–3.4/§4.2 的 active-block 损失与前后缀条件对应推理可见性，不只换遮蔽率。Table 1 明确 Equal-FLOPS 一组的 76.0/34.2 对 70.8/32.6；另一 Equal-Tokens 需多跑 Blockwise epochs。LLaDA-8B-Instruct，LoRA、单 A100 80GB/BF16，错块与前后缀消融不保普遍训练时长。证据通过。 |
| #376 [Prophet v1](https://arxiv.org/html/2508.19982v1)，5（2+1+2） | §4 Eq. 4–5/Algorithm 1：观察正确答案与停止策略分开；分段阈值比的是**答案区域**的平均 top-2 logit 差，通过才用当前 logits 填全部剩余 mask。Table 1 Dream MMLU 67.6→66.1，不等质；论文倍率主要是去噪步数，不是配平的端到端墙时。证据限定通过；再写机制时应把答案区域输入显式记出，不将打分人口写成所有 mask。 |
| #25 [CORE v1](https://arxiv.org/html/2508.19282v1)，6（2+2+2） | §2.2.3/§3 Tables 1–2：固定 Qwen2.5-14B Reader 的答题结果给压缩器反馈，有 8×H20 全参 RL 与 SFT warm-start。NQ top-10 同 Reader 的原文/压缩证据为 1,425/52 token，EM 38.67→41.88；表注明 token 不含 few-shot 示例，五次重复是论文实验设置，不签五次独立训练。迁移对照不证明任意 Reader 无损。证据通过。 |
| #67 [LongReasonArena v1](https://arxiv.org/html/2508.19363v1)，5（2+1+2） | §3.2/Table 1 是参考实现动态执行行数，不是数学最短解或模型内部计算；Table 2 Level 3 精确为 QwQ 10.7%、DeepSeek-R1 7.5%。Fig. 5 的错误回答更长观察限 QwQ 与 Distill-Qwen-32B 等画出的样本，不能并给全 12 模型；API 与 8×A100/vLLM 配置不能当等预算。现稿只作局部双轴评价，证据通过。 |
| #208 [LFD v1](https://arxiv.org/html/2508.19614v1#S4)，5（2+1+2） | 旧稿错将 0.4237→0.4528 记为 RGB。原 HTML Table 1 的 `HotpotQA` 跨三列、附录 Table 5 都证实这是 HotpotQA Total；已读回新稿采用 **NQ** 的 GD(0) 0.5745→LFD 0.5949，正确。§4.1 输入含 gold 文档，流量不是测检索；Table 3 的 52.25/49.66 ms 与 203.15/201.00 MB 分别支持相对 DoLA 约 1.05×/1.01×，不等于相对 GD(0) 零费。证据通过修订稿。 |
| #314 [Youtu-GraphRAG v1](https://arxiv.org/html/2508.19855v1#S4)，6（2+2+2） | 限良性 schema 与评价。§3.1/3.3 的复用、§4.1–3 的 Open/Reject 和匿名集是不同控制；Table 3 去 schema 的 AnonyRAG-CHS 35.61 对完整 42.88 支持局部对照，不能独立消除替名混杂。Fig. 5 和 §4.4.1 的 32 线程只指建图/社区，不当查询净费；不取自动执行或风险材料。证据通过。 |
| #339 [Outcome Reward Models v1](https://arxiv.org/html/2508.19903v1#S4)，6（2+2+2） | 限良性演绎评价。§3.2/§4.2、Figs. 2–4：先固定 reasoner 的同一 N 样本人口，再比较 ORM 和多数票；JustLogic 常规 ORM 接近至少一个正解的 oracle，ProverQA 的错误分布反侧更强。App. C FOLIO 加大普通样本并不是同生成分布的因果识别。采用作者观察，不读成过程证明或线上 oracle；[正式 EMNLP 原件](https://aclanthology.org/2025.emnlp-main.1326/)的 11 月出版不构成窗前正控。证据通过。 |
| #64 [CASC v1](https://arxiv.org/html/2508.19357v1#S4)，5（1+2+2），窄入 | §IV-C/Table II 真实给出固定 Llama-3-70B 的抽取／抽取加一致性检查臂，不因领域题库否定这个可分离设计问题。§IV-A 给常规定义，但同题、同归一、同逐题分母未说明；Table II 每行 EM>F1，不能擅自调换。Table IV 405/1280 只算 Reader 入参，不含 CAS 生成。确认争议隔离，**不通过正面收益 Evidence**；只在独立勘误、逐题聚合或同长度冲突对照到位时重开。 |

具名排除直接重核：#605 [v2](https://arxiv.org/html/2506.01622v2)→[v3](https://arxiv.org/html/2506.01622v3)的标题改变未改变 Assumption 1、有界提取及单步反例；#632 [v3](https://arxiv.org/html/2507.14811v3)→[v4](https://arxiv.org/html/2507.14811v4)的 SegLinear/DualScale 和 MJHQ-30K 同骨干对照已在前版。两者只对读受影响域，不签全版本逐字一致。#10 只核为 MIDI 时间量化范围外；#419 只核榜位与标题层风险隔离，不请求攻击正文、工件或复现。

后续实际读回：作者已在 §4 Prophet 补上答案区域与全部剩余 mask 的分责，同时指出早显观察只取最终输出包含正确答案的样本。固定 v1 §3.2 与 Algorithm 1 均直接支持；不将条件早显率当全任务早退出率。

## C 批：来源与排除分层抽核

查 [实际来源停点](SOURCE_RECOVERY.md) 与 [标题路由记录](CALIBRATION.md#标题路由与最小补查)，逐行比对 §2：14 个每日来源齐，另列具名 EMNLP。主题范围按模型/多模态、训练、推理/系统和 Agent 分层，原榜停止于 #742；其宽榜命中是查漏入口，不是待逐一关闭的队列。作者只列关键词主题和互有重叠的计数，未列可逐字重跑的词表，因此不独立复签各关键词命中数。尾批 8 条拟入与 2 条重要修订信号已在 B 直接核；从原榜另读代表排除 #147（推荐范围）和 #176（奖励主题相关但证据仅新闻分类/构造漂移）两份完整题摘，分别确认命名不能把推荐专家转为生成模型路由、分类结果不能转为生成策略的公平性增益。加 B 的 #10 和 #419 共 6 个具名排除/隔离样本，其中 #419 仅标题层。没有逐篇复核其余宽名单，也没有从样本数推全量通过。

| 分层样本 | 直接核到的边界 |
| --- | --- |
| Seed：有分页的两个正常官方入口 | 独立请求 [官网接口](https://seed.bytedance.com/api/get_article_list_v2)，`locale=en`、`publish_year=2025`、`count=20`、倒序、`x-tt-locale: US`。论文 type 1 按 0/20/40/60/80 得 18/20/19/15/13，Blog type 2 按 0/20/40 得 18/18/4；尾页均 `has_more=false`，服务总数 94/45。按返回的 `ArticleMeta.PublishDate` 毫秒值转 BJT，两流 85/40 条无 08-28；最近的可见夹窗分别 08-13→09-01、08-21→09-09。不用 `UpdateTime` 或总数差推未见条目的内容。 |
| Qwen/Kimi/MiMo：可见目录与制品 | [旧 Qwen Blog](https://qwenlm.github.io/blog/)实见 08-19 与 09-23 相邻且页首提示转新站；只同意旧 Blog 界，非新站历史覆盖。[Kimi Blog](https://platform.kimi.com/blog)实见 08-22→09-05；[MiMo Paper](https://mimo.xiaomi.com/)实见 06-04→09-19。[Kimi-K2](https://github.com/MoonshotAI/Kimi-K2/releases)／[MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL/releases)的当前正式列表为空，不等历史上无工件。 |
| Anthropic/ERNIE：原件与只读限制 | 实读 Anthropic [08-28 Terms](https://www.anthropic.com/news/updates-to-our-consumer-terms)与[08-27 教育研究](https://www.anthropic.com/research/anthropic-education-report-how-educators-use-claude)，不将消费政策升级写成新研究或 API 机制。日窗档字节与 PHP 两个发布时间仍沿作者已存依据，本次 REST 取精确标签为 403。[FastDeploy 两个正式标签](https://github.com/PaddlePaddle/FastDeploy/releases/tag/v2.1.1)及 [v2.2.0](https://github.com/PaddlePaddle/FastDeploy/releases/tag/v2.2.0)的网页可读，REST 精确标签同样 403，未独立重签作者的秒级日期或完整历史分页。 |
| Google/Meta/DeepSeek：有响应、但历史目录不完整 | 按附件参数重发三个精确 CDX 查询，`20250820..20250905`、`statuscode:200`、`limit=20`：Google Pubs 四个时标 `20250820084958/20250829044059/20250901123652/20250901171225`，Meta FAIR 与 DeepSeek 英文 News 均 `[]`，不作零条发布依据。读 [Gemini Live 08-20 正文](https://blog.google/products-and-platforms/products/gemini/gemini-live-updates-august-2025/)，08-28 指 Pixel 10 上架安排，不是新正文。读 [Sensible Agent 09-18 官方博文](https://research.google/blog/sensible-agent-a-framework-for-unobtrusive-interaction-with-proactive-ar-agents/)，未获得本窗较早正文日期。[DeepSeek API 日志](https://api-docs.deepseek.com/updates/)相邻技术条为 08-21／09-22，不补成 Research 目录。 |
| OpenAI：分开正文、公开宣布和 API 可用性 | [官方正文](https://openai.com/index/introducing-gpt-realtime/)标 08-28；[历史 API 日志](https://developers.openai.com/api/docs/changelog?mw_entry=2026-08-26-4788b40d7e7f18b2)2025 年 8 月的 28 日项确是 `v1/realtime` GA，均没有可转换到 BJT 的时区。额外直接查[社区宣布帖 API](https://community.openai.com/t/1355039.json)，主题 `created_at=2025-08-28T17:57:38.172Z`，即 08-29 01:57:38.172 BJT；只定帖子，不能反推正文/灰度放行。与作者已有捕获上界相容，不补成本窗候选。 |
| Z.ai/MiniMax：具名发行与缺页 | [GLM-V 正确官仓](https://github.com/zai-org/GLM-V#project-updates)明确 GLM-4.5V 08-11，窗外；[GLM-4.5](https://github.com/zai-org/GLM-4.5/releases)和 [MiniMax-M1](https://github.com/MiniMax-AI/MiniMax-M1/releases)当前 Releases 明为空。MiniMax 当前三条技术入口打开不等找到 2025-08-28 历史切片，News 不代理；保留 Z.ai/MiniMax 目录恢复条件，不复跑全站或冒签索引历史。 |
| EMNLP：只作具名较早版本排查 | 查 [#194](https://aclanthology.org/2025.emnlp-main.1114/)、[#382](https://aclanthology.org/2025.emnlp-main.832/)及 [#339](https://aclanthology.org/2025.emnlp-main.1326/)出版方条目，同题、作者与 2025-11 正式论文信息不推早于本窗，未扫会议。 |

结论：通过上述抽核范围与隔离理由，不签机构全站覆盖或未采样的原档内容。仍以 [作者记录的精确重开条件](SOURCE_RECOVERY.md#2026-11-24-有界恢复结果)限定真实外部缺口。混元零请求，无 Catchup。

## D 批：实际 Books 处置与拟写边界

已回读现稿 `Books：纳入本次`、§3 的 17 条逐项处置和 §4 的两处拟写方案，以下不是旧「仅报告」范围代签。只读当前实际章文，不改书。

- **6 项已有覆盖，核到所指稳定判断。** #194 的 [Ch21](../../../../../books/part-02-model/21-moe.md#L1023)把路由画像提出的参数更新域、冻结边界和保留能力分开，邻段也保留 router 改变后支持集重验；不声称已写 Router Lens 实验。#197 的 [Ch79](../../../../../books/part-07-agent/79-planning.md#L819)把 plan 生产、consumer 遵从、过程反馈与独立结局验收分开，不代签 RLTR 评分器。#301 的 [Ch77](../../../../../books/part-07-agent/77-memory.md#L2117)真有固定 reader 的写入、取读与使用干预矩阵；答题 Judge 不替写入真值。#155 的 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3775)及相邻段分离 train/deploy 块宽、可见性、监督位置和 commit，覆盖其稳定要求，不声称两种模型目标完全相同。#25 的 [Ch76](../../../../../books/part-07-agent/76-rag.md#L1505)确有限定下游效用只能绑定目标 Reader/任务与评分人口，换 Reader 要另验；不说章节已经给了具体 compressor GRPO recipe。#67 的 [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L837)把参考推理结构、个案条件、真实生成 token 与终答正确率分账，不等已收录该榜的执行行数统计。
- **8 项仅报告，通过处置理由。** #14 混有容量与双路变化；#169 合成/数据分割不足以支持通用功能检索；#223 问答充分性不是真实视觉证据；#382 代理 FLOPs 不给普适排序或墙时；#376 答案区域与任务阈值/墙时未闭；#208 只能说明 gold 在场的 Reader 读出和受测费用；#314 匿名化、联合模块与查询费用未分离；#339 受演绎人口、候选覆盖和错误源制约。接受留作有界反例或实现实例，不是因为评分低而跳过 Books 判断。
- **CASC 暂缓理由通过，不采用。** [Ch76](../../../../../books/part-07-agent/76-rag.md#L1647)已有证据集合冲突与 provenance 的稳定边界；固定 Reader 的分臂不足以解开 EM/F1 聚合、等长度冲突子集与 CAS 净费。现稿分别给勘误/逐题聚合和等长度冲突对照的重开条件，未写虚构收益。
- **HAP：Ch56 差额成立，写后未签。** [Ch56 指定段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L1138)现为随并发在 decode step 内切换，带 byte-identical 地址和 epoch；核[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L18)相邻实际论点是分池/KV 交接，因此当前同机阶段边界的联合布局、专家迁移成本及低比特权重反侧应留 Ch56。拟文需把预测最优和实测净收益分开，保同机、固定 Attention/KV、静态 TP 回退、低比特路径不继承 byte-identical；不得重用互相冲突的峰值。指定插入点没有实际 HAP 段落，当前只同意 owner、落点与差额，不是实稿 PRE 或 POST。
- **Spotlight：Ch45 差额成立，写后未签。** [Ch45 的少读/少存分责](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L583)已存在；[拟写位置](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1776)目前是 host 页组织与 bulk 搬运。GPU 内 query top-k 边界监督与二值候选选择→实际 K/V gather 是另一条读取实现，不改变缓存淘汰或注意力可见性语义。拟文需保同候选预算下仍不完美、哈希训练/索引常驻及 gather 费用，并把单卡微基准与八卡短解码分开；净收益不合时回 dense。指定位置没有实际 Spotlight 段落，不代签写入。

**当前整日不通过。** A/B 可用于已审正文的证据与准入；C 只签分层抽核。D 真正打开了 Books 处置，已核其理由及两处章节差额；下一步由各章节 owner 协调实际稿，交精确拟文和必要原件，写后读回实际正文与引用再签。CASC 保持隔离，不需为凑完成采用；目录缺件按 C 的条件定点恢复。

## E 批：两处 Books 实际写后复核

复核者 Linnaeus（非日报作者、非两段写手），2026-11-24 BJT。直接读回磁盘上的新段及邻段、正文内链接对应的固定 v1 原件；不以原外部 CLI 附件为独立证据，不补签。以下仅签这两个实际落段，未修改 Books 或日报。

| 实际改动与唯一 owner | 写后复核 |
| --- | --- |
| `SF-2025-ARXIV-2508-19373` · `INFER-SCHEDULING`，[Ch56 · MoE 并行形态](../../../../../books/part-05-inference-system/56-inference-scheduling.md#moe-并行形态从部署配置演进为运行时状态)，正文 L1142、家族标记 L1144 | **通过。** 前一段是 Decode 并发变化下的布局切换，带地址与 epoch 合同；新段明示换的是同机 Prefill→Decode 的阶段触发。共用 Attention 布局、保留 KV 所在分片不等于保证物理地址不变；Expert 重分片通信或 CPU 备份上传、反量化计费，低比特路径不继承前段逐字节一致。正文在联合选择处引 [HAP v1 §III](https://arxiv.org/html/2508.19373v1#S3)：§III-C 的共用布局约束、§III-D/Table I 的权重换入与压缩、§IV-C2/Fig. 6 的短输入长输出反侧均能还原文中边界。没有借峰值支持服务保证；成本模型最优和实测净收益分开，保留静态 TP 回退。接到失败恢复段不替换其责任，[Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L18)仍只拥有物理分池与跨池 KV 交接。 |
| `SF-2025-ARXIV-2508-19740` · `INFER-KV-CACHE`，[Ch45 · 稀疏读集与物理 I/O](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#把稀疏读集变成可摊销的物理-io)，正文 L1782、家族标记 L1784 | **通过。** 前两段是 host 页组织和 bulk 搬运；新段用“原始 KV 仍驻留 GPU”切换前提，讲索引、选行和原始 K/V gather，不把二值码当作 KV 压缩、不把稀疏读当释放缓存。正文的 [Spotlight v1 §3.3](https://arxiv.org/html/2508.19740v1#S3.SS3)命中边界排序；同查询目标 top-k 的内外排序不重构绝对分数或集合内次序，§3.1–3.2 支持近似选行、原始 K/V 算分。§4.2/Fig. 6 的单 A100 索引微基准与八 A100、8-token Decode 对照分开，二者不替服务验收。章文保留同候选预算下的召回、输出质量、总费用和扩大读集/完整读取回退；接下来的 Agent Idle Window 仍管状态驻留，不与 GPU 选行混写。此处 owner 是物理 KV 读路径，不是长上下文可见性或缓存淘汰策略。 |

以 ROADMAP 的 Stable Node 路径对照并在 Books 全树检索版本号、家族标记和具名标题：各家族只出现于表中各自一处正文链接和紧随其后的同章标记。通过两处 Books 写后检查。下一步是作者在日报 §3 同步实际 `整合` 与落点、在 §5–6 同步停点和回执；其后才重读并裁定整日。本批不签整日，不改变 CASC 或历史目录缺件的隔离。

## F/DAY：日级读回与剩项

复核者：Linnaeus（非日报作者、非书稿写手）。结论：**未通过，限以下正文证据范围尚待修正**。[本次磁盘版](../../29/README.md) SHA-256 `40647eabb770207127f33b427e6101a5c0ea5696f0669a28db67741b310359be`，与上次指出剩项时一致。V3 结构与一致性校验通过，不代语义验收。

- **阻点 #67，日报 §4 LongReasonArena。** “错误样本常生成更长”紧接 12 模型总评和 QwQ/完整 DeepSeek-R1 的正确率，未限定观察人口。[固定 v1 §4.5/Fig. 5](https://arxiv.org/html/2508.19363v1#S4.SS5)只画 QwQ 和 DeepSeek-R1-Distill-Qwen-32B；[Table 2](https://arxiv.org/html/2508.19363v1#S4)的 Level 3 正确率则是 QwQ 10.7%、完整 DeepSeek-R1 7.5%。将两项证据分句并给出 Fig. 5 的实际模型即可，不需重审其他结果。
- **同次建议 #376，日报 §4 Prophet。** [固定 v1 §3.2](https://arxiv.org/html/2508.19982v1#S3.SS2)只纳入最终输出含参考答案的样本；“最终答对样本”宜改为该原始筛选口径。现稿已说明这不是全量可退出率，算法的答案区域与剩余 mask 分责无须重审。
- **其余验收范围不重开。** 14 个日频来源和 17 条 v1 New 候选对 17 个证据段均已核，8 项仅报告、6 项已有覆盖、2 项整合逐项对应，另 1 项 CASC 暂缓。§3 已同步 Ch56/Ch45 的整合落点与 E 批写后结论。CASC 不作正面证据或进入 Books；来源缺档、无法定日及授权停查各依 §5/C 批隔离。没有发现需重开日频扫描或 Books 的剩项；待作者修订上述文本后，只读回变更与当前 §5–6 停点再裁定。未补签外部 CLI。

### F/DAY 最终结论：通过

Linnaeus 定点读回[修订后的日报 §4](../../29/README.md#4-证据与知识整合)，README SHA-256 `15abf88f838af17df40a7e93a8795e5b6869575bc7f29f0f247cf84f6a0729aa`。#67 已将 Table 2 的 QwQ 10.7%、完整 DeepSeek-R1 7.5% 与 Fig. 5 的 QwQ、DeepSeek-R1-Distill-Qwen-32B 长度观察分开，且排除向完整 R1 或其他模型外推；#376 已改为只统计最终输出含参考答案的样本，不当全任务可退出率。两项均与此前直读的固定 v1 证据相符，F 批剩项清零。当前稿 V3 结构与一致性校验通过。

据已核 A–E 与以上定点读回，**2025-08-29 Daily（窗口 2025-08-28 BJT）日级独立复核通过**，未重跑其他条目。CASC 未获正面 Evidence；历史缺档、日期不能确定及授权停查仍按原条件隔离，不签全量覆盖。日报状态与 §6 由作者同步，本回执不改日报、Books 或外部 CLI 记录。
