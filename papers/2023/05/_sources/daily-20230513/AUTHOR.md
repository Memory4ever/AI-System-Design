# 2023-05-13 Daily 首批接力（北京 2023-05-12）

- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230512010000&to=20230512155959&filter=statuscode:200&fl=timestamp,original&limit=12)，实际读回 [20230512010327](https://web.archive.org/web/20230512010327id_/https://arxiv.org/list/cs/new)，HTTP 200；另两次相同字节数回放为 `20230512013237`、`20230512020939`。标题三段 `Fri, 12 May 23`，New 277、Cross 32、Replace 195，到 item504；是全 CS 公告条目，非候选或逐项详审。按语言/训练、推理/并行/量化、多模态、Agent 和检索主题筛保留证据。
- [DataCite 当窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-05-11T16%3A00%3A00Z+TO+2023-05-12T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 3 页、672 全学科登记项，取得 `2026-12-25T09:18:36.702270+08:00`。辅助按标题/分类对照，不把注册记录直接当发布时刻或 Replace 清单。
- [Google Research 日期 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-05-11T16:00:00Z&published-max=2023-05-12T16:00:00Z&max-results=50) XML 零条；[OpenAI 官方 RSS](https://openai.com/news/rss.xml) 带原时区筛零，不把两个 feed 当整个组织首发合集。针对历史发布边界继续核对。
- Meta Lattice 旧 AI 站回抓曾只有部分传输，现用 [英文正文](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/) 实读完整机制说明，并从[官方葡语同稿](https://about.fb.com/br/news/2023/05/novos-avancos-de-inteligencia-artificial-impulsionam-o-desempenho-e-a-eficiencia-do-sistema-de-anuncios-da-meta/) HTML 核到两处同值日期原字段 `2023-05-11T21:01:41Z`（05-12 北京 05:01:41）。正文涉及横跨域/目标/排序阶段的共同训练及上下游分层资源共享；所披露早期广告质量结果是整套变更，缺同模型容量/数据/目标拆分和可比计算成本。不把广告指标推广到基础模型，也不声称实际首发分钟或全机构目录覆盖。

## 首批拟入选，待非作者校准

| 精确版本 | 读完题摘后的拟用命题 | 作者建议评分与 owner |
| --- | --- | --- |
| [InstructBLIP](https://arxiv.org/abs/2305.06500v1) | 视觉特征先经问题无关压缩会丢掉与当前指令有关的信号；把 instruction 引入 Q-Former 后，比较同底座抽取的变化与 13 个 held-out 集，不能把 26 集都说成未见。 | 2+3+2=7，`MULTIMODAL-REPRESENTATION`。LAVIS 官方 README 仅写 May 2023 实现发布，不从月份补出较早的精确公开日或独立 artifact 归属。 |
| [FLARE](https://arxiv.org/abs/2305.06983v1) | 生成到中段才知道证据缺口；先起草下一句/按低置信触发，用它提出查询再重写，不把草稿查回的结果当正确性证明。与定频/一次检索对照。 | 2+3+2=7，`AGENT-RAG` Ch76；待核定向预测 query 和门控何时已经被现有检索充分性与长期生成小节具体覆盖。 |
| [GPU-initiated Fine-grained Overlap of Collective Communication with Computation](https://arxiv.org/abs/2305.06942v1) | 独立 kernel 之间无空隙时，用单 kernel 的局部完成信号及时发送，重叠依赖 collective 而非缓存延期；核 embedding + All-to-All 真实 GPU 架构、网络和模拟分开，DLRM 结果不能移植成 LLM 训练提升。 | 2+3+2=7，`TRAIN-DISTRIBUTED-TRAINING`（并行计算与 collective），non-author PRE 待正文。 |
| [INGENIOUS](https://arxiv.org/abs/2305.06677v1) | 训练预算不够时，不从全语料一律随机截断；核代表性/多样性目标选数据，以及与等训练算力随机样本、选择开销和迁移分数的区别。 | 2+2+2=6，`TRAIN-DATA` Ch27。只审常规语言模型样本选择，不扩到生物或医学。 |
| [Evaluating Open-Domain QA in the Era of LLMs](https://arxiv.org/abs/2305.06984v1) | 词面 exact match 对长答案且别名召回不足的模型选择偏置；同输出用人评、regex 和自动评分分辨语义等价与额外幻觉。 | 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| [EfficientViT](https://arxiv.org/abs/2305.07027v1) | MHA 的 reshape/逐元素读写可能才是端侧瓶颈；减少 memory-bound attention 次数，并用串联分组改变头输入冗余，核速度和精度/硬件对照。 | 2+2+2=6，`MODEL-MULTI-HEAD-ATTENTION`；不要与后来同名线性注意力模型混家族。 |
| [Multimodal Contextualized Plan Prediction for Embodied Task Completion](https://arxiv.org/abs/2305.06485v1) | 高层 plan 可减少模型直接写低层动作，但执行器误差会阻止收益；用 oracle plan 隔离计划生成与实现差距，限 TEACh。 | 2+2+2=6，`AGENT-PLANNING` 或实际控制链 owner，真实部署不外推。 |
| [Self-Chained Image-Language Model for Video Localization and Question Answering](https://arxiv.org/abs/2305.06988v1) | 均匀采帧不一定包含答题证据；先问句条件定位关键帧，反向用答案模块作弱监督，不等同于人工事件定位。 | 2+2+2=6，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [AfriQA](https://arxiv.org/abs/2305.06897v1) | 当同语种资料覆盖不足，跨语言检索不是给高资源入口加冗余；必须分别测翻译、检索、读理解下限和带来的资源差异。 | 2+1+2=5，`AGENT-RAG` Ch76。 |
| [Musketeer](https://arxiv.org/abs/2305.07019v1) | 在完全共享参数下，用 task explanation prompt 标任务以抑制干扰；需比共享模型、单任务和不同 prompt 的匹配训练设置。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [RO-ViT](https://arxiv.org/abs/2305.07011v1) | 全图预训位置表示与检测 ROI 用法不一致；预训时改变位置表 crop/resize，核和 focal loss 及候选 proposal 的因素是否区分。 | 2+1+2=5，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [Patch-wise Mixed-Precision Quantization of Vision Transformer](https://arxiv.org/abs/2305.06559v1) | 位宽不只按层，也可能按同图中 patch 对误差的敏感度分配；硬件实际异位宽执行未见前只确认质量/搜索成本和代价。 | 2+1+2=5，`INFER-TENSORRT-LLM` Ch49，局部视觉取舍。 |

代表性排除或边界：`2305.06569` 与 `2305.07001` 标题/主题是推荐系统 item identity/指令化应用，没有现成基础模型训练或通用检索取舍的对照；`2305.06575` 定点读完整题摘，CoD 的链式多语词典控制对低资源译词有可能是独立 prompting 机制（不是简单任务改标签），等待确定等输入/查询预算对照，不因 13x 概述入表；`2305.06530` 的八语种模型对照是否能提供独立的群体/指标边界，还须核原始 evaluation，不与 AfriQA 相同研究当同一事件。双用途安全、医学应用和保护机制相关条目不读机制详情。

## 继续位置

保存了各候选 v1 链接与日期公告原件。下一步：校准并读足核心对照；查仅有重要变化信号的 Replace（例如 Progressive-Hint Prompting、InternGPT、LayerNorm）；按当天源记录做机构静态缺口并补 05-13 正文。未有 Books 写权限或独立验收。

## 独立校准补充与确版正文

- **Anthropic 100K API**：先读 [官方正文](https://www.anthropic.com/news/100k-context-windows) 对已有 API 客户的 9K→100K 能力声明，再由 [官方 oEmbed](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FAnthropicAI%2Fstatus%2F1656700154190389248&omit_script=true) 确认 [作者发布帖](https://x.com/AnthropicAI/status/1656700154190389248)正文和身份；ID 的生成时钟转北京时间 05-12 00:37:51。同作者 [beta 定价澄清](https://x.com/AnthropicAI/status/1656743460769259521)亦经 oEmbed，05-12 03:29:56，标准 API 价仅限彼时 beta。以明确可定日的官方公告事件归入本稿：不把当前官网 UTC 午夜字段解释作首发时刻，也不重复收为独立论文或重要修订。公告只给单个 72K prompt 的改句识别（22s），未披露等协议检索对照、注意力实现、硬件、并发或 SLO。2+2+1=5，但以具体 API 容量改变可用上界，按发布事件深审其受影响范围；`MODEL-LONG-CONTEXT` Ch22 [Token 数不等于 Effective Context](../../../../../books/part-02-model/22-long-context.md#token-数不等于-effective-context)已实质覆盖容量/可用读取，不写 Books 或历史价到正文。
- **InstructBLIP v1**：[§2.3 / 表 2](https://arxiv.org/pdf/2305.06500v1#page=7)。冻结视觉 encoder 与语言模型，让 Q-Former 既见指令再抽取固定数视觉特征；不是 decoder 补提示或凭较大序列。作者区分 13 held-in 与 13 held-out 数据集，去掉指令感知的同一 FlanT5XL 比较 GQA 48.4→45.9、VizWiz 32.7→25.1，Vicuna-7B 的 iVQA 52.2→36.8。不同任务量尺、较窄消融与新任务平均不可并用；并没有测生产成本或无损提取。Ch23 [Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)已在视觉读出中用问题与可学 query 共同选择压缩载荷，家庭相同的条件化取舍无需改名重写。
- **FLARE v1**：[§3–5 / 表 3–5](https://arxiv.org/pdf/2305.06983v1#page=10)。从尚未提交的下一句生成草案，经低置信触发检索（另一实现显式生成检索指令），mask 后改写当前句；与使用上一句查相对，2WikiMultihopQA 同方向基础对照 EM 39.0→48.8、ASQA-hint EM 42.5→45.9，其他列变化不同。mask 阈值在 2Wiki 上不单调，研究用指定 API/retriever 与几个评估分布，不能用 token 置信度当缺证充分条件，也未对等总调用、质量/墙钟/SLO 宣布通用收益。Ch76 [Evidence Gap 小节](../../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)已有 gap/证据和停止权限分工；待 PRE 的最小差异只在「前瞻草稿而非上一已写句作为查询提案」，不重复写多轮启停。
- **GPU-initiated Fine-grained Overlap v1**：[§3/4 与图 10–15](https://arxiv.org/pdf/2305.06942v1#page=8)。把 DLRM embedding pooling 提早按 slice 交给 GPU 发起的运送，基于同 slice 局部 producer-ready，而不是在完整 kernel 返回后才把已完成的 payload 交 NCCL 类路径；远端可见性仍须另对齐。作者实机是 2×MI210 跨 2 节点（20 GB/s IB）RCCL 对照，融合段平均缩短 31%（至 58%）；4×MI210 xGMI 同节点融合还改变了中间写入，平均约 25%；约 10% 的整体效果来自 128 节点 ASTRA-Sim、只重叠前向 All-to-All，不能和实测交换。更细 slice 可能压低链路利用率、摊不薄消息，更多寄存器令实作 occupancy 低 12.5%，提高 occupancy 也不单调。Ch36 [Kernel 内 remote memory](../../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory)已分 control/传输/完成、逐 chunk 编排和可见性；本实机证据是 DLRM 的有限实例，不据此改写 LLM 或后向 collective 条件。
- **INGENIOUS v1**：[§3–4 / 表 1–2](https://arxiv.org/pdf/2305.06677v1#page=6)。先在完整数据 warmup，再分区用当前 encoder 表示做子模代表性选样，跨时重选有 embedding 和选择成本。BERT 的 250K 步报告 GLUE 81.60 / CoLA 54.61；同 250K 的 early-stop 为 81.27 / 50.93，随机子集 80.64 / 51.2，完整 1M 是 82.76 / 55.98。20 次是微调对照，不等于 20 次独立预训练；不把等步差距叫等总 FLOPs 或同质量墙钟。仅报告这个局部选择面。
- **Open-Domain QA 评估 v1**：[§3–5 / 表 1 / 图 3](https://arxiv.org/pdf/2305.06984v1#page=5)。随机 301 道 NQ-OPEN，同一批 InstructGPT few-shot 回答 EM 33.9、BEM 59.5、InstructGPT 自动裁判 67.8、人评 75.8；EMDR2 人评 73.1 的排序相对词面 EM 反转。词面漏掉自然改述与非穷尽金答案；亦有看似答案正确却不能由供给证据归属的例。不给自动裁判无限判分权限，不用不同模型的输入段数合并成成本排名。
- **EfficientViT v1**：[§3.1–3.3 / 表 6](https://arxiv.org/pdf/2305.07027v1#page=7)。先用实际 profile 看 Swin/DeiT reshape/transpose 等访存占比，少量 MHSA 夹在 FFN 中，将分组头按级联传递。ImageNet-1K 的 M4 表 6 控制把 CGA 替为 MHSA，准确率降 1.1 个百分点、ONNX 吞吐降 5.9%；硬件是特定 V100 / Xeon，吞吐和手机端延迟不能混。只保头数据布局和算子比例的视觉设计例，不当语言模型迁移。
- **Embodied plan prediction v1**：[§3–5 / 表 1–2](https://arxiv.org/pdf/2305.06485v1#page=7)。把图像、对话与动作历史给计划器，再分别用 direct 与 assisted 执行，oracle plan 行给同 executor 下计划误差的参照。Oracle 仍非 100% 成功；其余的导航/对象交互与停机失败不是计划 token 能自动消除的。TEACh EDH 已见/未见任务和两种执法不同，不把较低编辑距离当真实控制可靠性。
- **SeViLA v1**：[§3/4 表 1–4](https://arxiv.org/pdf/2305.06988v1#page=9)。相同类型 BLIP-2 parent，Localizer 从 32 帧提 4 帧、Answerer 用这些帧答题，又以答对时的帧为弱伪标签反训；均匀 4 帧为实际对照，re-refine 相对仅定位在 STAR 和 TVQA 的增量不同，和含额外 speech 或 dense 1fps 的跑法不是同预算。能答题不等事件真实定位或全部时序证据。
- **AfriQA v1**：[§3–5 / 图 1、表 4–7](https://arxiv.org/pdf/2305.06897v1#page=9)。10 个非洲语种检索问题，以英文或法语 Wikipedia 取证，分开译文、召回、gold passage 给定后的抽取（AfroXLMR）和生成（mT5）。人工翻译检索及 gold passage 都是条件 upper-probe，而不是部署能力；谷歌翻译缺若干语种、同语测试不齐，不对所有语言笼统平均。仅报告对 e2e 与分段失效的定点诊断。
- **Musketeer v1**：[§3 / 表 3](https://arxiv.org/pdf/2305.07019v1#page=7)。完全共享参数、OFA 初始化；同一 Subset caption 训练与同模型多个 prompt 形式比较，在原任务/尺度下分出结构化解释 token 的贡献，但平均不认证无任务干扰，数据扩增、任务采样与独立 specialist 也非一一对照。仅报告。
- **RO-ViT v1**：[§3 与表 5](https://arxiv.org/pdf/2305.07011v1#page=7)。图文训练在位置表做 crop+resize，而不是等到检测才裁特征；LVIS 受测 ViT-B/16、对比 batch 4096 的单因子 CPE 对应 APr 23.8 vs 21.4，特征 crop 20.6，模型尺度/改焦点损失及 region proposals 的整包结果不归到位置。仅报告没有真值新位置、数据许可或其它检测集上的保证。
- **Patch-wise Quantization v1**：[§III/IV、表 I–II](https://arxiv.org/pdf/2305.06559v1#page=5)。PTQ 搜 2–8 bit，按 patch 梯度近似敏感度与 attention 合并相邻量化等级；DeiT-S 在保持受测平均位宽的去组件对照支持质量取舍。A6000/EPYC 的快是选择度量成本相对 Hessian，不是应用异构精度 kernel 的端到端速度。既未做 runtime 变化也不推服务器吞吐，仅报告。

## FLARE Ch76 窄幅 PRE 请求（只提交，不写）

适合接在 [Evidence Gap](../../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动) 的“控制器只提出检索动作”后，保持既有 gate：

> 长回答的检索线索也可以来自还没提交的下一句，而不是已写好的上一句：先起草一个短片段，用低置信词或显式检索请求提出下一步查什么，查到可用原文后再重写同一片段。草案只拥有查询提案，不拥有事实或提交权限。[FLARE v1 §3–5](https://arxiv.org/pdf/2305.06983v1#page=10)的前瞻/回看对照仅支持受测问答；置信阈值会错过熟练生成的错误，也会为稀有词多查，需计入检索、草拟、丢弃重写与原文核验。回退固定证据、按段检索或暂不回答，不让草稿验证自己。

## 其他题摘与 Replace 定点关闭

- [CoD v1](https://arxiv.org/pdf/2305.06575v1) 完整摘要与 §2–4 实际核对：同任务与同版 GPT-3.5 下，对比空字典、双语词典和使用相同可用词条但拆开为独立提示的多语词典，拆链退步可单独支持组织方式有价值。语种需能建立词条先验，FLORES-200 从英语到塞尔维亚语西里尔文字的 3.08→42.63 ChrF++ 不是平均或端到端，未独立匹配 prompt token 与准备费用。拟 2+1+2=5 `AGENT-PROMPT`、仅报告，不批准模型词义普适迁移。
- [How Good are Commercial Large Language Models on African Languages? v1](https://arxiv.org/pdf/2305.06530v1) 读完整题摘及 §3–4；两任务各自重要，但英语 prompt 固定、MT 每语种随机 100 对，商业零/少样本与专用有监督 baseline 的输入和训练预算不同，结果定位尚缺面向人群的质量验收，不支持哪种提示/训练改变能稳定改转移。这里排除的是缺决策对照的初步 API 横比，不等语种价值不足，不把它和有 gold-passage 分解的 AfriQA 合并。
- Cross 栏 32 项按同样登记分类和主题浏览，指定模型、训练、推理及多模态/检索边缘命中没有另立发布。例中科学/医疗视觉主题只作范围排除，不读取机制。
- #316 [Compressed Decoder v4](https://arxiv.org/abs/2101.00542v4) 对 v3，去版本行的全文抽取词序无差异，不重收。
- #376 [Epistemic Neural Networks v2](https://arxiv.org/abs/2211.01568v2) 对 v1，合成神经环境、BERT GLUE、优先级与均匀采样的主要设计/图 5 在 v1 已有，重排了教程/附录位置。v1 已有同一代码库入口，不从 v2 文字推当天开放实现。
- #395 [HyPe v2](https://arxiv.org/abs/2212.08853v2) 对 v1，表 1–3 的小样本、较大 GLUE 和 low-resource 方法对照与主干实际相同；文字位置、链接与格式改变不授新可采用机制。
- #446 [Progressive-Hint Prompting v3](https://arxiv.org/abs/2304.09797v3) 对 v2，greedy 的主表、初始 hint 质量比较与 P1/P2 增减已经存在；v3 表 4 重排并限制解读，低质量提示仍会误导，没有从哪个案例变化得到普适的新投票或再提示规则。
- #467 [LayerNorm Expressivity v2](https://arxiv.org/abs/2305.02582v2) 对 v1，Theorem 1 的 convex-hull 假设、toy 模型参数和样本设置均已在 v1；改写附录与论证摆放不把已有理论重算为当窗贡献。
- #481 [SRTK v2](https://arxiv.org/abs/2305.04101v2) 对 v1 确实从未来计划改为报告 DBpedia 已支持，不过 [SRTK PyPI 0.0.5 元数据](https://pypi.org/pypi/srtk/0.0.5/json) 的同版包摘要明确列出已支持且 wheel/sdist 在 `2023-05-08T14:56:40.049399Z` / `14:56:42.199006Z` 已发布。仓库对应 [0.0.5 变更](https://github.com/happen2me/subgraph-retrieval-toolkit/commit/36d712dbfe2517de22af1e636f603bac70b790bc)，仅代码提交不作公开时点，但包版本是可用的前窗公开界。v2 仍只在 Wikidata/Freebase 做核心评价，兼容事实不是本窗新 release，示意新例不增加端到端证书。
- #491 [InternGPT v3](https://arxiv.org/abs/2305.05662v3) 对 v2，既有 cursor 语义、工具组合和视觉互动方案没有实质变化；iChat/iGPT 名称、关联工作与示例排版变化不当新机制，也不验证同期另有产品协议。
