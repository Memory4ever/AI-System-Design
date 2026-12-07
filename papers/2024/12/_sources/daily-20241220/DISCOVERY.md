# Daily 2024-12-20 原始发现记录

- 时段：北京时间 2024-12-19 全天；按首次公开正文或当窗明确实质性版本事件归档。检查：2026-12-02（Asia/Shanghai）。
- 结论、精确候选与审阅落点以[当天正文](../../20/README.md)为准；这里保留入口切片和代表性排除。跨来源按 arXiv ID／机构发布事件去重。
- 用户暂停腾讯混元及不可分材料、指定 OpenReview 单项，不打开、不检索替代；AI for Science 不开展。安全性争议仅讨论允许的防护/评估边界，操作性风险不进入证据库。

## 原榜、边界和实际停止点

用 [12-19 的原始 arXiv Computer Science 列表](https://web.archive.org/web/20241219025708id_/https://arxiv.org/list/cs/new)。Wayback 原档内标题为 `Showing new listings for Thursday, 19 December 2024`，捕获 `2024-12-19T02:57:08Z`，正落在北京时间 12-19；New 432/432、Cross 46/46、Replacement 324/324，同页全显示，不另翻页。总 802 为原始榜规模，不是当窗独立论文数、主题筛选数或审阅量。用原榜中当期 HTML 链接固定替换版本，`abs` 公告与 arXiv 提交记录不混用，当前新增的 v2/vN 不倒填首稿。当日发现需判定的异版本仅对照直接受影响段落；先检查正文身份和撤回/纠错标记，不穷尽可想象的首发渠道。

对榜内标题与 subjects 分组，不逐篇打开整榜。先用以下术语及同义词浏览对应分类的标题，去重后人工判定含糊条目的完整题摘；补看标题含蓄但有潜在机制的 PMM、Beyond Accuracy、EvoWiki、LIFT、RAcQUEt、Hansel、GLIDER 和 AKiRa，至 New/Cross 的相关主题结束；Replacement 只继续检查具体设计、纠错或边界线索。

| 切片 | 分类/实际使用的锚词 | 代表性止点/去重 |
| --- | --- | --- |
| 模型、后训练与长上下文 | cs.CL/LG/AI，large language / foundation / encoder、pretrain、instruction tuning、preference、sparse、distill、long context、tokenization、SSM、reasoning | Hint Marginalization→Expansion Span→SCOPE/ModernBERT→EPA→Hansel；抽查本窗动态事实与归纳失败不只靠题面名称 |
| 推理系统、编译、调度和硬件 | cs.DC/AR/PL/OS/PF（并看语言/视觉交叉），cache / KV、inference、latency、GPU、kernel、parallel、scheduling、runtime、compression | 已看到 OoO CPU/PolyBench、USEFUSE、SCOPE；以 task／模型负载判断是否保留，非通用硬件正则命中全入队 |
| Agent、检索和评价 | cs.AI/IR/MA/CL，agent、tool、plan、retrieval、reasoning、benchmark、evaluate、RAG | VGCure/指代、EscapeBench、RAG-RewardBench、GLIDER、TheAgentCompany 等按具体边界保留；传统 planner、推荐和应用默认不因此成立 |
| 多模态、生成、World Model 和 VLA | cs.CV/RO/AI，multimodal、diffusion/flow、autoregressive/image/video、vision-language、world model、robot/manipulation、embodied/action | FastVLM→DFIT-OccWorld/VLA→末尾 MetaMorph/NOVA/E-CAR/Thinking in Space/UH-1；只按当日主线和贡献核，不打开科学应用路线 |

## 原始机构切片与日期

| 源 | 入口/日期/停止依据 | 日内筛选理由 |
| --- | --- | --- |
| OpenAI | [Research](https://openai.com/research/)，[RSS](https://openai.com/news/rss.xml)邻近原始记录为 `Tue, 17 Dec 2024 00:00:00 GMT` o1/new tools 与 `Fri, 20 Dec 2024 10:00:00 GMT` Deliberative alignment；[节目](https://openai.com/12-days/) Day9–11、[Day10 原视频](https://www.youtube.com/watch?v=LWa6OHeNK3s) player microformat `startTimestamp=2024-12-18T17:50:21+00:00`。 | Day10 是北京 12-19，无技术架构或服务对照。公开帮助页是后续更新状态，不能用于 2024 当日的配额证据。 |
| Anthropic | [Research](https://www.anthropic.com/research) 12-18/19 邻段；[2024-12-19T00:40:53Z 新闻快照](https://web.archive.org/web/20241219004053/https://www.anthropic.com/news/alignment-faking)链接[原作者 PDF](https://assets.anthropic.com/m/983c85a201a962f/original/Alignment-Faking-in-Large-Language-Models-full-paper.pdf)，后续 [arXiv 同稿](https://arxiv.org/abs/2412.14093v1)不能代替原首稿。 | 同期记录 `publishedOn=2024-12-18T14:16:00.000Z` 即 BJT 12-18，`_updatedAt=2024-12-18T22:38:18Z` 与后续视频是不同事件。已确认 [Building effective agents 12-19 18:31Z 快照](https://web.archive.org/web/20241219183148id_/https://www.anthropic.com/research/building-effective-agents) 字段 `publishedOn=2024-12-19T21:14:00.000Z` 即 BJT 12-20；不混入本窗。 |
| Google/DeepMind | [DeepMind 新闻页 p8](https://deepmind.google/blog/page/8/)、[Google Research 12 月](https://research.google/blog/2024/12/)由年回顾至 12-20 Transformer 图算法条目，限模型/系统主题；[官方 Gemini API release notes](https://ai.google.dev/gemini-api/docs/changelog#12-19-2024)邻近 12-11→12-19→2025-01-21。 | Flash Thinking public preview 对应 [Jeff Dean](https://x.com/JeffDean/status/1869789813232341267)/[Logan Kilpatrick](https://x.com/OfficialLoganK/status/1869789824619819396)和[Noam Shazeer](https://x.com/NoamShazeer/status/1869789881637200228)同期原始链接；以可见 status ID 复算 17:00:05、17:00:07、17:00:21 UTC，三者均为北京 12-20，不将 API 站内 civil date 当 BJT。合作[原公告](https://apptronik.com/news-collection/apptronik-partners-with-google-deepmind-robotics)没有新控制机制或受测条件，不为其追时区。 |
| Meta / FAIR | [官方 Publication p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10)直接可见 12-17 FLAME、12-18 UniBench 与 2025-01-02，按 12-19 日榜补读 MetaMorph v1 作者/机构。 | 可见索引空段不等没有官方作者论文；MetaMorph 仅计一个。 |
| Qwen | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 核原始时区 QwQ `2024-11-28 00:00:03 +0800` 到 QVQ `2024-12-25 00:00:03 +0800`。 | 期间可见公开档无新事件，不称其所有内部项目没有活动。 |
| DeepSeek | [API 档](https://api-docs.deepseek.com/updates/) [V2.5-1210](https://www.deepseek.com/news/v2-5-final/) 到 [V3](https://api-docs.deepseek.com/news/news1226)，模型、训练或推理说明。 | 无公开落窗技术稿；不将 V3 倒填为研制日。 |
| Moonshot/Kimi | [平台档](https://platform.kimi.com/blog/posts/changelog) 2024-12-02→2025-01-13；[官方仓库组织](https://github.com/MoonshotAI)限窗口的上下文、Agent 与训练范畴。 | 可见窗口无独立发布；随后资料不当时证。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)“全部”页可见末项 2025-12-09，[发布日志](https://docs.z.ai/release-notes/new-released)为较新条目，定点 [GLM-Edge](https://github.com/zai-org/GLM-Edge) 和 [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice)未补完整日片。 | 精确历史目录不可得；不可用整个入口的今日空结果断言无遗漏。 |
| ByteDance Seed | [2024 papers page 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 阅读 12-19 头两条至 12-08，page 20 已降到 10-02；[博客 page 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 两条 12-12/10-11，page 20 空。 | `ArticleMeta.PublishDate=1734537600000` 是首页两稿 12-19 的栏目字段；[PAR 登记](https://api.datacite.org/dois/10.48550/arXiv.2412.15119) `registered=2024-12-20T03:17:41.000Z`，[FlowAR 登记](https://api.datacite.org/dois/10.48550/arXiv.2412.15205) `2024-12-20T03:19:52.000Z`，两篇均在[次日官方榜](https://web.archive.org/web/20241220030524id_/https://arxiv.org/list/cs/new)。RoboVLMs 从当天作者 affiliations/原稿补回，不靠当前目录发布时间。 |
| 百度文心 | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)以及[千帆更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)四条 12-19，比较上一条 12-13 SDK。 | 平台导航不改变语义；DPO 模型兼容与评估任务 V2 接口属于同日平台更新，技术细节不足以修改 Books。 |
| 小米 MiMo | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)。 | MiMo 品牌公开研究始于 2025 年 4 月；仅对该清单项不适用。 |
| MiniMax | [英语](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[仓库组织](https://github.com/MiniMax-AI)及[Agent Tech Blog](https://agent.minimax.io/docs/techblog)定点查 2024-12-19/video/LLM/agent。 | 日级历史原件缺；当代目录与较晚技术文章不能补判。 |
| 按需边界 | [NeurIPS 2024 日程](https://neurips.cc/Conferences/2024/Dates)到 12-15 温哥华结束；无定点触发的当天新论文批次。 | 不扫周源，不开暂停单项；当前 arXiv 入榜、后续收录和会议审稿是不同事件。 |

## 准入及分层排除样本

首批准入观察：FastVLM、Expansion Span、SCOPE、ModernBERT、AntiLeak-Bench、EPA、RoboVLMs/MetaMorph/NOVA 各会改变一项设计选择；CPU profiling、部署综述/GUI survey、领域适配与 Day10 是不同排除原因。完整候选以正文明细为准；不是独立终审。

| 材料 | 观察/拒绝理由 |
| --- | --- |
| [Perf Debugging Through Microarchitectural Sensitivity](https://arxiv.org/abs/2412.13207v1)、[USEFUSE](https://arxiv.org/abs/2412.13724v1) | 前者是 OoO CPU PolyBench/二进制敏感度工具；后者针对融合 DNN 说明有趣硬件折中，但所证视觉算子/加速器不能回填成 transformer 数据面机制。 |
| [Deploying Foundation Model Powered Agent Services](https://arxiv.org/abs/2412.13437v1)、[GUI Agents](https://arxiv.org/abs/2412.13501v1) | 题摘面向部署或 GUI，但为架构与文献综述，不新增可复查机制或稳定反例。 |
| [In-Context Learning Distillation](https://arxiv.org/abs/2412.13243v1)、[Hybrid Data-Free KD](https://arxiv.org/abs/2412.13525v1) | 一则 OPT→小 OPT 的 NLI few-shot 蒸馏验证，没有跨上下文和任务限制新证；后者标准图像分类教师蒸馏，不是本窗 foundation model 的机制。 |
| [Japanese legal retrieval](https://arxiv.org/abs/2412.13205v1)、[Persian Llama adaptation](https://arxiv.org/abs/2412.13375v1)、[Amazon visual search](https://arxiv.org/abs/2412.13364v1)、[CRM](https://arxiv.org/abs/2412.13844v1) | 领域检索、继续预训练/扩词表场景和推荐目标展示各自局部方案；相较有受控预算或新评价切片的候选，主要新增场景、数据或应用指标，未建立主线设计反例。 |
| [DateLogicQA](https://arxiv.org/abs/2412.13377v1)、[Mind Your Theory](https://arxiv.org/abs/2412.13631v1)、[G-VEval](https://arxiv.org/abs/2412.13647v1) | 190 条日期格式例与变化代理现象不能定位可复用机制；ToM 信念层次观点将来需实证；视觉 caption GPT-4o judge 的设置/分数并未增加本窗此类判别器的可验证信号职责。 |
| [CodeBERT compression](https://arxiv.org/abs/2412.13737v1)、[ON KD explanation](https://arxiv.org/abs/2412.13943v1) | 前者是既有小 encoder 压缩及固定代码任务的资源对照，无新的机制身份；后者是教师/学生图像归因可视化，不能证明长期语言架构或训练因果。 |
| [MetaRuleGPT](https://arxiv.org/abs/2412.13536v1)、[Video language time](https://arxiv.org/abs/2412.13845v1)、[ChinaTravel](https://arxiv.org/abs/2412.13682v1) | 狭域技能范围与数据、模板关系使数值不能区分更广泛的能力；交通推荐/路线数据不按地点扩池。 |
| [Matryoshka](https://arxiv.org/abs/2412.13203v1) | 新并行策略目标是量子化学计算，不纳入 AI for Science 暂缓的等价应用扩张。 |
| 操作性风险标题或用户暂停材料 | 仅在范围/安全门关闭，不开放论文行动路径、载荷、测试样例或可操作配方，不进入 Books。 |

### 替换区定点

- 深入的六项比较 `2406.09325 v1→v2`、`2407.11780 v1→v2`、`2410.08584 v1→v2`、`2411.04434 v1→v2`、`2412.10117 v1→v2`、`2412.13102 v1→v2`，对应正文逐条。以原榜链接固定事件，不按标题或大幅排版改稿直接判断重要。
- [MagicPIG v4](https://arxiv.org/html/2410.16179v4)将 reasoning 项补列在 Appendix D 导读并解释两 hash table 命中的既有要求；和 [v3](https://arxiv.org/html/2410.16179v3) 对读确认 D.3/对应数字已在 v3，不能因目录变化当新增推理结果。
- 已定点关闭：[ZipAR v2](https://arxiv.org/html/2412.04062v2)正文方法和比较没有变，只摘要文字；[Transformers Can Navigate Mazes v2](https://arxiv.org/html/2412.05117v2)被对看的方法/结果段未变；[EXIT v2](https://arxiv.org/html/2412.12559v2)、[Concept Encoding v2](https://arxiv.org/html/2412.12276v2)、[Query-Guided Activation Refilling](https://arxiv.org/abs/2412.12486v2)对比正文结构及提取正文，无新技术结果，未用日榜版本次数当候选。
- [DyCoke v2](https://arxiv.org/html/2411.15024v2#S3.SS2)补写低相似刷新和既有双池的操作顺序；上一精确版本已经给相似度触发与双池回填，芯片／任务表无本次新结论。[GeLoRA v3](https://arxiv.org/html/2412.09250v3)只引言/上下文变动落入筛选；[TRIM v3](https://arxiv.org/html/2412.07682v3)补材料/术语说明，既有推断评价未新增协议和结果。
- [Distillation Distribution Alignment v2](https://arxiv.org/html/2409.12545v2)、[Wonderful Matrices v2](https://arxiv.org/abs/2412.11834v2)、[SepLLM v2](https://arxiv.org/html/2412.12094v2)比较关键方法/对照；SepLLM 既有 PG19 streaming 结果与 Appendix C 训练优化口径未产生可立独立新机制的精确差额；代码公开评论不能代替版本兼容性变化证据。
- [Uncertainty-Aware Hybrid Inference v2](https://arxiv.org/html/2412.12687v2)补写相对 Rand-HLM 的报法和说明，原有阈值、相似度代理、表一及吞吐判断不重新评分。[Stable Reasoning v2](https://arxiv.org/html/2412.13147v2)G-Pass@k 的阈值说明和取例补文不另立新评价机制。

### 实际触发：ReDrafter 部署说明

[NVIDIA 原文](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-now-supports-recurrent-drafting-for-optimizing-llm-inference/)页面 `datePublished` 为 `2024-12-18T17:31:01Z`，归北京 12-19；[Apple 同次说明](https://machinelearning.apple.com/research/redrafter-nvidia-tensorrt-llm)为共同证据，不计成第二条。正文补述验证/采样/起草的引擎边界及带在途批处理的分支处理；[2024-10-08 原发布记录](https://github.com/NVIDIA/TensorRT-LLM/discussions/2298)已明确写有 ReDrafter beam search 对齐和原生 draft-target 支持。此次未发现另一个可定日的实现、发布契约或可独立采用的评估增量；没有将旧实现重新算成当日首次支持，也不采用未绑定公开模型、完整 workload 和 SLO 的厂商速度数字。既有机制区分仍见 Ch48/49，不单独改书。
