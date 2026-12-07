# 2024-01-06 Daily 首批发现

来源窗 BJT 2024-01-05，UTC `[2024-01-04T16:00Z, 2024-01-05T16:00Z)`。2026-12-03 13:24–13:26 +08:00 执行，作者发现待校准。未用 Catchup 或恢复暂停的混元。

[05:02:43Z 官方原榜](https://web.archive.org/web/20240105050243id_/https://arxiv.org/list/cs/new) HTTP 200，767404 bytes，SHA-256 `21df367e5cba67a16bdcfcac84d00155c96c74711463fc241cb35f4046cbd937`。三栏正文统一为 Fri, 5 Jan 24，New 206、Cross 27、Replace 168（401 唯一）；[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20240105&to=20240105&output=json&filter=statuscode:200)只定位，不凭抓取时刻宣布实际公告时刻。三栏标题扫描到末项，过滤注册的 12 分类及交叉的预训练/后训练、生成/表示、推理、工具、评估、长文本词族。只用相关标题和其完整摘要进入正式初筛，不把 401 个身份作为全文队列。以下不含未经复核的确定候选/评分。

| 首批原文 | 原约束 → 增量 → 待核选择 |
| --- | --- |
| [Instruct-Imagen](https://arxiv.org/abs/2401.01952v1) | 独立图像任务的条件格式不一 → 多模态 instruction 统一引用，再以检索增强和多任务两阶段适配 → 核跨任务组合收益与各阶段训练的可分性。 |
| [FMGS](https://arxiv.org/abs/2401.01970v1) | 图像语义 embedding 非跨视角统一状态 → 将二维教师特征蒸馏入三维 Gaussian 和哈希表示 → 分别验语义一致性、几何重建和明确计时范围。 |
| [LLMs as Programmers](https://arxiv.org/abs/2401.01974v1) | 程序化视觉问答依赖人工 ICL 样例 → 时空抽象与少量标注生成样例 → 不把标题的 zero-shot 理解成无标注/无工具；仅正常视觉工具。 |
| [Summarization Position Bias](https://arxiv.org/abs/2401.01989v1) | 开头偏置指标漏其他位置不均 → 在四数据集比较传统 summarizer 与 LLM 的位置偏好 → 核文档内容分布和放置本身的效应是否可隔离。 |
| [ConPreDiff](https://arxiv.org/abs/2401.02015v1) | 独立点去噪监督欠邻域语义 → 训练期用 context decoder 预测多 stride 邻域，推理移除 → 训练成本与采样图分开核，不能把同推理图当免费训练。 |
| [Diffusion Initializations](https://arxiv.org/abs/2401.02097v1) | 训练噪声末态可能不是采样所用的独立噪声 → 改采样初值并补训练中的近似分布条件 → 视数据分布和属性控制核分布失配，不推通用修复。 |
| [DCR-Consistency](https://arxiv.org/abs/2401.02132v1) | 两段文本的整体相似度掩盖矛盾句 → 句到段比较再用理由修改 → 核一致性、事实正确与评估成本分别是否变化。 |
| [Spoken Dialogue Robustness](https://arxiv.org/abs/2401.02297v1) | 文本测试省略 ASR 输入噪声 → 从实测 ASR 归纳错误再模拟，另用人工评价 → 核合成扰动与真实转写的差异，不直接等同线上语音鲁棒。 |
| [MacCap](https://arxiv.org/abs/2401.02347v1) | 整图 CLIP 特征比表述涉及的局部区域更宽 → 聚合 subregion 并模拟视觉–文字表征差 → 核文本训练不等没用图像先验或推理 region。 |
| [ChartAssistant](https://arxiv.org/abs/2401.02384v1) | 图表理解混有感知解析和问答错误 → 先 chart-to-table，再多任务指令训练 → 需看是否有可比阶段消融，以及图种/布局外推。 |
| [TinyLlama](https://arxiv.org/abs/2401.02385v1) | 小模型算力预算限制研究可见性 → 给出开放长练小模型及配方 → 核具体节算和模型结果是否可归因；技术报告与早 release/模型 card 的公开事件分开。 |
| [CALM](https://arxiv.org/abs/2401.02412v1) | 单模型微调要改全局权重或远程调用 → 冻结底座和专家，通过 cross-attention 读另一模型内部表示 → 两套模型成本、暴露接口和旧能力回归分开核。 |
| [Cas-DM](https://arxiv.org/abs/2401.02414v1) | 噪声预测域难直接消费针对干净图的感知度量 → 双模块分别预测噪声和干净图 → 需验新增模块计算与质量收益能否归因度量而不是额外容量。 |
| [ProText](https://arxiv.org/abs/2401.02418v1) | 视觉标签式 prompt tuning 依赖图像，而每类 prompt 生成不能复用 → 文本监督训练可迁移 prompt → 按任务区分只用文字的适配和底座已有的图像/文本预训练。 |

代表排除：`2401.02038` 摘要仅归纳训练、压缩、并行、部署，未给新的选择条件；`2401.02330` 小基座替换可继续核是否有同预算消融，未以少参数直接确认延迟增益；`2401.02126` 待证刚性/非刚性融合机制与既有控制接口的实际差异；`2401.01911` 攻击路径不处理，`2401.02124` 双用及 AI for Science 不深入，均不采用。其他同类科学应用不进入筛选。

Replace 定点待核 `2305.17423`、`2307.06942`、`2311.04589`、`2312.11671`、`2312.12728`、`2312.17432`，按版本史和正面/反证变化决定，不能按标题“lossless”当证实。厂商日级原件和按需触发尚待补查，不将首批当覆盖完成。

## 续跑：具名修订与工程来源

2026-12-03 北京时间约 18:33–18:37。取回首批 14 份精确 v1 的原始 HTML，均有正文；候选与标准/深入审阅等待准入校准，不因取得正文自动计完成。同一官榜的 New 身份顺序为 #14/#20/#22/#28/#41/#82/#96/#161/#179/#191/#192/#202/#203/#206。

| Replace / 确版 | 本窗差异与作者侧处置 |
| --- | --- |
| R286 FISEdit [v2](https://arxiv.org/html/2305.17423v2)→[v3](https://arxiv.org/html/2305.17423v3) | 暂不重新准入。平均编辑面积小于 30% 与低分辨率稀疏性减弱不是此版性能反证新增。T2 从单元标单位改为列单位，A100 PCIe 30% 标为 108 ms、缓存 4192/987 MB、传输 232/67 ms，数值在 v2 已见；15%/5% 的缓存及传输反向也已有，不能重报为 v3 新权衡。 |
| R303 InternVid [v1](https://arxiv.org/html/2307.06942v1)→[v2](https://arxiv.org/html/2307.06942v2) | 拟收重要修订，不重复评分。v2 T4 新添 K400/SomethingSomethingV2 全微调，T8 新增视频文字生成的多维评价；App. F T11 增同为 InternVid-FLT-10M 的 VideoChat 对作者 caption 来源对照，MSR-VTT zero-shot T2V R@1 33.9/38.6、K400 top-1 54.68/58.52。旧 v1 T3 已有零样本动作识别、旧 T5 已有检索对照，数据规模和既有生成基线不另计。新对照支持 caption 构造可能影响下游结果，未隔离生成预算、每条 caption 长度或部署效用；还须读实验/附录并核语料差异。 |
| R339 TEAL [v2](https://arxiv.org/html/2311.04589v2)→[v3](https://arxiv.org/html/2311.04589v3) | 暂不重新准入。统一离散化/嵌入路径与 61 个结构化表行一致；改写引言中的对比，不是新增模态或新的跨模态接口证据。 |
| R363 Realistic Autonomous Tasks [v1](https://arxiv.org/html/2312.11671v1)→[v2](https://arxiv.org/html/2312.11671v2) | 暂不重新准入。只在评价协议和汇总表边界比较；S2.2、S4 的分节保留，31 个结构化表行无新读数；v2 明示有关于早期披露版本的备注。没有因此收回或复述已删改的操作信息，不采用演示、实现、复现或扩展能力的结论。若发现独立实验分母改变，只核对应评价改动。 |
| R365 Lookahead [v1](https://arxiv.org/html/2312.12728v1)→[v2](https://arxiv.org/html/2312.12728v2) | 暂不重新准入。确版主实验 §5 的 54 个表行无新增，主要段落归一比较未见算法变动，不从标题的“lossless”或后窗 v3 倒推此窗新增保证。 |
| R380 Video Understanding Survey [v1](https://arxiv.org/html/2312.17432v1)→[v2](https://arxiv.org/html/2312.17432v2) | 暂不重新准入。框架与任务分类更新，表多为引用重排；不是提供新的原始实验或可划定边界的控制对照。 |

原榜 Replace 286/303/339/363/365/380 均核版史。相应确版提交于 01-04 UTC，依据 01-05 原榜定当窗，不以提交时刻改日期。工程日期切片均按 UTC 半开窗换算，评审时仍需区分提交者时间和公开合入状态。

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)实解析 1441 个有效日期，01-05 北京日零，邻接是 01-04 Whoop 和 01-08 Journalism；[Qwen 官方 RSS](https://qwenlm.github.io/blog/index.xml)44 个日期，当窗零，邻接 2022-12-28 OFASys 和 2024-01-23 Qwen。结论只限定可见 RSS。DeepSeek-LLM `main` 与 ERNIE `develop` 的日期列表均空且无下一页，不代机构历史。
- [llama.cpp 官方主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-04&until=2024-01-06)首尾 16 个提交、无下一页，BJT 日内 4 条。[#4714](https://github.com/ggml-org/llama.cpp/commit/012cf349aec8ffb47c9def5dc018240fa3721e8b.patch)最终响应从以已发进度作序列截止，改为取全部缓存的 token 概率；关键是非流式与流式响应的消费合同，不是改变采样。[#4761](https://github.com/ggml-org/llama.cpp/commit/c1d7cb28d3fed97fbc95fc3c43f0c5e2113e546c.patch)不能按标题解释成一律不 yield：实际等待端在 `last < 0` 或当前结点为 `GGML_OP_MUL_MAT` 时才 yield，并移除 `n_tasks=1` 的旧分支。维持同一数学运算，变的是线程等待的开销与条件；无此补丁的等负载测量，不称已加速或 CPU/GPU 配置通用。两项拟入深查，尚核公开合入和相邻旧约定。[#4756](https://github.com/ggml-org/llama.cpp/commit/b3a7c20b5c035250257d2b62851c379b159c899a.patch)仅清未用 include；[#4783](https://github.com/ggml-org/llama.cpp/commit/3681f22443d917e7328456b69c276d6927dafeec.patch)新增 shell 翻译示例，未改模型/解码/请求执行。
- [ChatGLM3 官方主线](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-04&until=2024-01-06)实际 11 条跨窗、窗内 7 条，多条属于同一合入。[#694](https://github.com/zai-org/ChatGLM3/commit/0fc669b17b32f72db185e9708fdca934d6b0b2eb.patch)是示例编排与仅返回 HTTP 200 的进程探针，不是用于推理的模型就绪、质量或平台治理实现；其中 `fix response` 仅补 import，不能按消息写成聊天响应语义变化。[#701](https://github.com/zai-org/ChatGLM3/commit/91598f4656b94c3e335b2566052ae8d7b8e0fc1c.patch)改 LangChain demo 的工具描述转换与适配，未改变模型能力或给出普适工具可靠性证据；不记录执行细节。两项按示例范围暂排，待非作者核决定。

恢复点：非作者先核首批准入及上述重要修订，作者继续日级厂商入口、#4714/#4761 的合入时间与明确日期的端侧执行触发，以及主题补检。无 Weekly、无混元、无 Catchup；尚未验收本日。

## 续跑：机构入口与有信号的余主题

2026-12-03 北京时间 18:51–18:52，仅查询 01-05 北京日及公开邻档；不将邻档或当前目录当日级覆盖。首批 14 项和三项新增的[独立证据](INDEPENDENT_EVIDENCE.md)、[修订/合入](INDEPENDENT_REVISIONS_RELEASES.md)已投影，后续不复做。

- Wayback 公共 availability 定点结果：Anthropic [Research 01-19Z](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)98,272 bytes 可见最靠近 01-14，[News 01-17Z](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)202,505 bytes 可读索引；[Google Pubs 01-06Z](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/)175,470 bytes 可读页面但不能枚举本日；[Google 一月博客](https://research.google/blog/2024/01/)可见最早 01-08，未列 01-05，不代 Pubs 或 DeepMind。DeepMind 出版目录根地址的近档为 03-07；[Meta FAIR 01-02Z](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)246,589 bytes 只得精选入口。
- [DeepSeek 01-13Z](https://web.archive.org/web/20240113134135id_/https://www.deepseek.com/)2,840 bytes 为站点外壳、无技术记事；[Kimi 12-28Z](https://web.archive.org/web/20231228091019id_/https://kimi.moonshot.cn/)3,219 bytes 只是产品页。智谱 Research、文心技术博客、MiniMax 中文博客的最近可定位快照分别在 2026-06、2025-06、2026-06，不把晚档的内容回填本窗。[MiniMax 中文最后页](https://www.minimaxi.com/api/news?page=9&locale=zh)末页五项、`hasMore=false`，最早 2024-10-23。
- [Seed 年目录](https://seed.bytedance.com/en/public_papers)原 JSON 复算实返论文 US 19/18/10（声明 52）、CN 0/0/0，技术博客 US 2/0、CN 2/0/0；按毫秒字段转北京时间，实返实体不含 01-05，最早论文近邻 01-19 ID 28。缺未返实体的身份及可归日正文，不作全源零命中判断。

原榜主题补检以实际标题与相关完整摘要为起点，而非直接扩大精读池。以下还有可执行工作，非终态项：

| 榜位 | 当前证据与尚待判断 |
| --- | --- |
| N75 [BPipe 复核 v1](https://arxiv.org/html/2401.02088v1#S3.T3) | 拟准入深入的设计反证。32×A100 80GiB、Megatron-LM、`TP=4, PP=8, global batch=128`、sequence parallel、mixed precision/Adam。在 `attention recompute` 下 GPT-3 96B 的 MFU 34.0%→45.8%（`b=1→2`），改 FlashAttention 2 后 52.0%→51.7%（同样 `b=1→2`）；LLaMA 65B 的 FlashAttention 2 由无 BPipe `b=2` 的 49.2% 到有 BPipe `b=4` 的 44.0%。这些是受容量约束的候选配置，不是固定 micro-batch 的单一处理效应。§4 的性能估计和同期 BPipe 权威原文需核；Ch38 已有 activation 驻留/重算/远端容量，但原实现降低 activation 的变化是否已作为重核负载的独立条件，待非作者核写前差额。 |
| N167 [BA-SAM v1](https://arxiv.org/html/2401.02317v1#S5.SS3) | 拟限一般视觉准入：保持 patch 粒度，分开从 token 数带来的注意分数变化和位置/距离 bias；核 COCO/普通目标验证与 T4 的组件消融，不能用医疗切片或把图像 patch 直接替模型语义长上下文。 |
| N60 [AEL-GLS v1](https://arxiv.org/html/2401.02051v1#S4) | 拟核算法搜索预算和已选解算器上的求解预算能否独立计量，旧 AEL 框架不重复；只取普通 TSP 的同迭代/实测时间及破例，不扩展为通用自主能力。 |
| N68 [ICE-GRT v1](https://arxiv.org/html/2401.02072v1#S5.SS2) | 只核普通问答的奖励尺度、KL 与 advantage 等受控比较是否能拆开；不用行业审核或操作例，也不把若干基准之和视作普遍无遗忘保证。 |
| N128 [DIALIGHT v1](https://arxiv.org/html/2401.02208v1#S4)、N173 [表格语境 v1](https://arxiv.org/abs/2401.02333v1) | 前者核逐句与整段分评是否有对照支撑而非多一个仪表板；后者 HTML 无正文，定点取精确 PDF 只核表头值绑定、摘要改变和检索精度是否分得开。N55 是对象重识别上传图像顺序的专用应用，非大模型推理执行；N152 是对非退化代数的表示能力扩展，不能单独论证 Transformer 学习或分布泛化，暂排。 |
| Replace | R276 `2303.15403v2`，R277 `2303.17599v3`，R299 `2307.05300v3`，R355 `2312.06661v2`，R360 `2312.10302v3`，R377 `2312.15707v3` 已读取版史，需跟父版对照实验、接口或反证是否变化，不能把差异用文件长度替代。其它攻防或领域科研线索只作分类，不取操作或双用细节。 |

## 六组重要修订线索的确版比较

仍以 01-05 官方公告的 Replace 栏确定归属。以下是受影响部分核验；母事件不迁日、不重复评分。段落与表格比较只支持所核范围，变化后回读局部正文。

| 榜位与确版 | 当窗判断 |
| --- | --- |
| R276 [InjectFusion v1](https://arxiv.org/html/2303.15403v1#S3.SS3) → [v2](https://arxiv.org/html/2303.15403v2#S3.SS3) | v1 已有 skip/瓶颈失配、插值与对 latent 的校准，v2 更名并澄清式 (8)–(12) 沿编辑中状态使用波浪号，不把同一近似当新算法。v2 [App. C](https://arxiv.org/html/2303.15403v2#A3)新给另两条同族编辑路径借用校准的受限定性对照，[App. J](https://arxiv.org/html/2303.15403v2#A10)用 CLIP 相似度定义属性分组代理，不是逐项真人属性评判或概率可辨识语义。缩到“替换局部表示会改变其它路径的相容性，近似校准只能按冻结架构和任务验证”，不取身份样例或普遍结论；新图未配平成本或提供通用机制差额，报告 §4 仅留公式读法及不同路径定性证据，不写 Books。 |
| R277 [vid2vid-zero v2](https://arxiv.org/html/2303.17599v2#S4) → [v3](https://arxiv.org/html/2303.17599v3#S4.SS5) | 反演、跨帧注意、空间约束与主要量化图均来自旧版；v3 新增 IV-E/Fig. 8 的普通物体定制输入案例，使用另行适配过的画像生成器，不能把含前置适配的整条链称无训练，也未给独立定量或等成本质量验证。不把少量应用图当当窗新机制或足够对照。本次不排除其应用价值，只不纳重要修订。 |
| R299 [SPP v2](https://arxiv.org/html/2307.05300v2#S3) → [v3](https://arxiv.org/html/2307.05300v3#S2.T2) | 两版同一角色扮演核心和三任务已有 SPP 主分数；新增 Self-Refine 迭代的受控反侧及一窄任务的 GPT-4 重测，属于重要评价差额。成本不同，非同预算比较，详见日报。 |
| R355 [UpFusion v1](https://arxiv.org/html/2312.06661v1) → [v2](https://arxiv.org/html/2312.06661v2) | 所核 28 表行、17 图表标题相同；正文变化仅相关工作增加一条引用，不把旧位姿自由重建机制再收录。 |
| R360 [One-Shot Learning/Data Prospector v2](https://arxiv.org/html/2312.10302v2) → [v3](https://arxiv.org/html/2312.10302v3) | 32 个正文段落、28 表行、9 图表标题归一后相同；无可指认的新评价人口或运行机制。 |
| R377 [Diffusion Rectification v2](https://arxiv.org/html/2312.15707v2) → [v3](https://arxiv.org/html/2312.15707v3) | 两版已有 Fig. 2 的 hypernetwork 约束、Fig. 6 训练策略消融及 Fig. 7 扩展案例；实验 14 表行不变。四处受影响段和一图说明有改写，未见新控制或归因，不采用为机制或实验改善。 |

## 独立覆盖回查后的具名处置

- N173 [Beyond Extraction 确切 v1](https://arxiv.org/pdf/2401.02333v1#page=5)：PDF 已取得，不是外部缺证停点。§§2–3 的三档为普通 PDF、同时改变抽取与字段拼接、再附重写。T1 的同 170 表格题得 48.2/54.1/61.1%，但不分 110 复杂与 60 简单，非表格人口也变；最终总分 65/66 冲突，第二档按 170:30 加权约 59.0 而表为 59.4。缺实际评分和检索/消费的分层，不把整流程涨点当可归因的设计边界。按独立回执退出正向准入；Ch76 已有原文和表字段证据分账，无需写。
- N182 [MM-Grounding-DINO](https://arxiv.org/html/2401.02361v1)保留 01-05 公告与 [v3.3.0 发布](https://github.com/open-mmlab/mmdetection/releases/tag/v3.3.0)是不同事件。公开标签链接的 12-26 固定实现资料已有主要模型、训练配置、COCO/LVIS/ODinW/DOD 和 concat/parallel；本窗 release 的介绍与所核报告 §3.2/App. B 主要解释这些既有结果，未将标签噪声与比例独立配平，也未给能支持新增设计选择的新工件证据。保留表外按需检查，不如实质新实验计分，不搬家族日期。
- N98/N31/R341 的受限命题与处置见日报 §3/4；N146 遵从[同家族 2023 原文](https://aclanthology.org/2023.ijcnlp-srw.8/)去重。R310、R384 无新防御/系统测量。不要把此类排除当作正文不可得或无遗漏的证据。
