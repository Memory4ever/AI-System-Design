# 2024-03-21 Daily：发现、归属与排除

窗口仅 2024-03-20 北京时间；恢复执行 2026-12-03 08:25–08:43 +08:00（覆盖与审阅可并行），未使用 Catchup。独立准入先核首组、两项量化、领域组合及操作性内容排除，再按变体改变哪项设计判断筛选其他主题；非候选不需要逐篇全文。

## 官方 arXiv 公告

- [CS 原始列表整页](https://web.archive.org/web/20240321000227id_/https://arxiv.org/list/cs/new)，捕获 UTC 2024-03-21 00:02:27；页头 **announced Wed, 20 Mar 24**，三块同日，分别 457/35/312 行，SHA-256 `cc76af3cc439b36deb3c422c9d9ac0a5fca216141f6ed473a2ece6b5aa1d142c`。捕获时间不是发布日期；只用官方日期标签，按 arXiv ID 合并交叉项；这些是宽表原始行数，不是项目命中数。不以替换当首发，也不把版本上传时刻当公告日。
- 实际查询与停止：New/Cross 的 cs.CL/LG/AI/DC、CV/RO、AR/PL/OS/PF、IR/MA，模型/学习 `language model|LLM|tokeniz|foundation model|transformer|training|optimization|quantization|few-shot|in-context|pre-training|alignment`；训练/推理 `GPU|kernel|optimizer|memory|distillation|serving|inference|sparsity|cache|batch|compression`；数据/Agent `evaluation|hallucination|agent|reasoning|tool|retrieval|context|data curation`；多模态 `vision-language|speech language|multimodal|video generation|diffusion|world model|policy|manipulation`。主题同义命中和相关 分类前后标题补检止于 N457、X492、R804，未把整 CS 表作为待审队列；完整题摘只用于可能相关条目。Replacement 同主题有疑问时先取历史版本节点，只读机制、相关表和限制的差分。
- 三项 Books 日期取官方新稿 N185 Jetfire、N448 Dated Data、N457 LLMLingua-2，[12422](https://arxiv.org/abs/2403.12422)、[12958](https://arxiv.org/abs/2403.12958)、[12968](https://arxiv.org/abs/2403.12968) 的 v1 上传记录分别 03-19 04:09:11、17:57:58、17:59:56 UTC；没有拿上传时间代公告。[LLMLingua v0.2.1](https://github.com/microsoft/LLMLingua/releases/tag/v0.2.1) 同日实现发布、Microsoft Research 的技术简报在 [04-17](https://www.microsoft.com/en-us/research/project/llmlingua/microsoft-research-blog/)，非早于当窗的论文线索。Jetfire ICML、Dated Data COLM 的正式收录不替代历史 v1。
- 机构与 arXiv 同家族：AnimateDiff-Lightning `2403.12706` 的 [HF commit API](https://huggingface.co/api/models/ByteDance/AnimateDiff-Lightning/commits/main) 记录 `4b274fa422aed5e70c0a4f1680cd34e8aa6544b9` “Add report” 2024-03-19T13:41:29Z；[该 commit 的作者 PDF](https://huggingface.co/ByteDance/AnimateDiff-Lightning/resolve/4b274fa422aed5e70c0a4f1680cd34e8aa6544b9/animatediff_lightning_report.pdf) 与 [arXiv v1 PDF](https://arxiv.org/pdf/2403.12706v1) 11 页全页正文提取一致（字节不同），不重列。可确认公开的 [HF 模型页捕获](https://web.archive.org/web/20240320152639id_/https://huggingface.co/ByteDance/AnimateDiff-Lightning) UTC 03-20 15:26:39（北京时间 03-20 23:26:39），同期也有 arXiv 当窗官方公告。03-19 commit 记录不证明当时匿名可见；日后找到当天公开页面才重开首公开裁决，当前不用它改动较早归属。
- Meta [Blog](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 与 [Research](https://ai.meta.com/research/publications/scenescript-reconstructing-scenes-with-an-autoregressive-structured-language-model/) 都直接署 03-20；前者发布系统、感知到结构命令方法和模拟训练，后者挂同题作者稿；按未给时分的官方日期纳入发布事件。精确论文 `2403.13064v1` 属[下一份 arXiv 公告](https://web.archive.org/web/20240321050236id_/https://arxiv.org/list/cs/new)，只为同家族证据，不把 arXiv 事件挪到 03-20。

## 具名排除与替换切片

| 材料身份 | 阶段和具体处置 |
| --- | --- |
| `2403.12052` copyright benchmark；`2403.12094` cryptic crossword；`2403.12316` OpenEval；`2403.12601` LHMKE | 对照题摘后排：为既定任务扩评价人口或题型，未指出能在本项目下据以更改评价协议的已核特定设计反例；LHMKE 确有主观题 judge 验证，但题摘只支持中文考试人口与题型更丰富，不等开放任务 judge 校准。 |
| `2403.12090` pathology；`2403.12570` medical anomaly；`2403.12297` clinical extraction；`2403.12582` AlphaFin；`2403.12924` policy；`2403.12936` legal extraction；`2403.12566` Waimai | 领域用例或榜单：AlphaFin 的数据构成和 Stock-Chain RAG 对金融任务，不建立通用检索机制或范围反证；其余清晰病例、推荐/领域抽取不进入。 |
| `2403.12063` consistency inverse solvers；`2403.12320` forward-only likelihood-ratio；`2403.12511` forward-mode Frank–Wolfe | 读关心的目标与实验口径。第一个的理论区分只落实在给定测量算子的逆恢复/图像操作，未改动生成模型控制合同（本日另收直接研究通用 guidance 的 12404）。第二个报告针对小型网络的 LR 梯度估计及专用流水，并未示范 Transformer 可转移的训练契约；第三个证明受限优化问题中显式加噪的估计与凸解收敛，对照为数值例而非大模型系统。 |
| `2403.12171`、`2403.12445`、`2403.12693`；R `2310.11409`；R `2306.15006`、`2403.09673` | 排除攻防材料中可操作的滥用方法、自动进攻流程及具双用途的基因组或蛋白主题；不扩展配置、流程、实验或实现。只保有独立防御/evaluation 价值且可分隔的命题。`2403.12196` 读题摘的防御检测结果，但对高恶意占比离线样本上的序列打分组合，未建立可改变通用 Agent/服务决策的运营阈值或新控制机制。 |
| `2403.12244` zero-shot hallucination；`2403.12393` Dr3；`2403.12744` I³C；`2403.12805` contextual value；`2403.12862` epistemology | 题摘/必要定点：前者的 task/source 特定 entailment proxy 在不同评价可见性下的绝对指标不等生成可靠性新合同；Dr3 与 I³C 依赖固定任务的多次提示并筛选偏题/无关条件，未新增通用反馈或状态机制；价值输出聚合未显示可验证权限/控制；哲学分类的三类行为不足作模型内部知识拓扑结论。 |
| `2403.12273` multimodal robot interface；`2403.12368` characteristic agents；`2403.12761` BTGenBot；`2403.12835` AnySkill；`2403.12861` D-Cubed | 前两项为已有识别/LLM/VLM 编排和人设基准；BTGenBot 是任务专用树生成及验证流程，无新的执行合同。AnySkill 的固定 atomic skill + CLIP 代理在指定模拟人形互动内，D-Cubed 的 latent trajectory 以任务代价在既有候选轨迹采样中评价，最终主要是领域操作任务；不将一般视觉控制遍历为队列。实际新增可复用知识仍以 12309 的观察时延状态和 Vid2Robot 的示范/状态分离进入。 |
| `2403.12563` 自限显存下长文本分类；`2403.12568` TrustZone DNN；`2403.12918` low-resource weight mix；`2403.12952` TPS；`2403.12964` DualAdapter | 题摘的范围边界：分别为单类文本分类服务和传统 DNN 宿主接口、文本分类小样本权重插值、单样本类别 prototype 适配、少样本识别双路径；未给出适用于当前生成模型训练/推理的运行约束。 |
| `2403.12801` RelationVLM；`2403.12809` FA faithfulness；`2403.12915` PDM | 多阶段 relation 数据是受测任务专门组合；跨 tokenizer 归因差异不足把 tokenizer 与预训练/微调人口分离；2K PDM 自编码器/UNet/正则化组合未隔离新的总体规模规律。本日保留有直接失效诊断的 FouriScale。 |

替换条目定点核：以下为与已变化正文区分的代表边界，不以标题或版本号否定所有修订。

| 家族 | 精确版本及判定 |
| --- | --- |
| DistServe | [v1](https://arxiv.org/html/2401.09670v1)→[v2](https://arxiv.org/html/2401.09670v2) 同 §3–6 架构、TTFT/TPOT 和 goodput 评估口径；对读 placement/工作负载与基线的修改未引入另一项 P/D 决策。后来 v3 不代本日。 |
| Language Modeling Is Compression | [v1](https://arxiv.org/html/2309.10668v1)→[v2](https://arxiv.org/html/2309.10668v2) 新增 arithmetic coding、data manipulation/tokenizer 细节及定性生成例；§2/§3 主论证与规模/压缩协议已在 v1，样本画面不是另一项压缩设计或速率成本对照。 |
| EasyEdit、Active Learning Dedup | [EasyEdit v1](https://arxiv.org/html/2308.07269v1)→[v2](https://arxiv.org/html/2308.07269v2) 补框架组装与评估维度，但共同核心对照仍为同 Llama-2 编辑，扩清单不独立认证编辑副作用。 [去重 v1](https://arxiv.org/html/2308.00721v1)→[v2](https://arxiv.org/html/2308.00721v2) 扩领域属性/实验，实际是具领域属性的实体重复匹配，不是大模型训练样本去重或时效。 |
| JORA、CLIP Meta-Prompting、受保护微调 | [JORA v1](https://arxiv.org/html/2403.11366v1)→[v2](https://arxiv.org/html/2403.11366v2) 对读 §3–4 的 JAX/LoRA 计算时间和并行方案，无需重列同事件；[Meta-Prompting v1](https://arxiv.org/html/2403.11755v1)→[v2](https://arxiv.org/html/2403.11755v2) §3–4 同受测视觉分类 prompts/消融，未见新独立的评价结论；[Secure fine-tuning v1](https://arxiv.org/html/2403.10801v1)→[v2](https://arxiv.org/html/2403.10801v2) 比较防御表、威胁设定和运行开销，没有新增适用承诺；不重列攻击条件或过程。 |

## 机构和触发入口回执

| 入口 | 实际停止点 |
| --- | --- |
| [OpenAI RSS](https://openai.com/news/rss.xml) | 回读 03-18 Salesforce、Superhuman、Holiday Extras 与 03-21 07:00 GMT JetBrains 之间，同日无窗内相关技术正文。 |
| [Anthropic Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news) | 目录可恢复范围与官方域的 March 19–21 Claude 3/Vertex、可靠性、训练和 Agent 定点主题；找到标 03-19 的 Vertex 商业条款但非技术机制，不把索引范围宣称完整日报。 |
| [DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[Publications p5](https://deepmind.google/research/publications/page/5/)、[Google Research March](https://research.google/blog/2024/03/) | p9 March 段读到 SIMA、TacticAI；论文 p5 03-19 DiPaCo 与 03-21 Frontier Models 夹住目标日，并按 Google 作者署名复核当日公告（ChartPaLI、Vid2Robot）。Research Blog 的 03-20 两项分别临床筛查和洪水预报，非本项目；ScreenAI 的条目署 03-19，未搬日。 |
| [Meta Blog p8](https://ai.meta.com/blog/?page=8)、[FAIR](https://ai.meta.com/research/) | V-JEPA 02-15 至 OpenEQA 04-11 同页夹住目标日期；03-20 SceneScript 博文与 Research 正文合并家族。 |
| [Qwen Blog p8](https://qwenlm.github.io/blog/page/8/) | Qwen1.5 Feb 04 到 Qwen1.5-MoE Mar 28；该段无 03-20 文章，未遍历现行模型。 |
| [DeepSeek](https://www.deepseek.com/)、[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) | 以 LLM/MoE/V2 的官方稿及有日期项目 README 抽取 2024-03 模型切片，邻接事件不当窗；官网不是历史每日完整导出。 |
| [Kimi Blog](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI) | Blog 现存时间切片和 Kimi/长上下文/Moonshot 模型的窗内定点发现；2024 可见博客不向前覆盖 3 月，不能对旧平台全量作零命中断言。 |
| 腾讯混元 | 按上位接力指令暂停；未访问。 |
| [智谱 Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org) | 现存 Research 可见载荷＋GLM/ChatGLM/多模态/Agent 的特定时段检索，没有可引用的 3 月当日技术正文；现存目录不等全历史清单。 |
| [Seed Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers) | 实际可见历史 API type1 offsets 0/20/40 各 19/18/10 条（47/52，末页无续 token）；type2 各 2/0/0（2/31，offset20/40 无续 token）。在当日主题反查官方 ByteDance 项目恢复 AnimateDiff-Lightning；不可声称该目录的其他条目全部核完。 |
| [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) | 可见博客 2026，配项目与 arXiv 定点恢复 ERNIE 架构/训练推理；未恢复含 03-20 的历史目录日切片。 |
| [XiaomiMiMo](https://github.com/XiaomiMiMo) | [MiMo-7B](https://github.com/XiaomiMiMo/MiMo) 初始模型 2025 后，不在窗。 |
| [MiniMax 英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[MiniMax-AI](https://github.com/MiniMax-AI) | 中英可见文章最早分别 2025-10、2025-01；结合 MiniMax/ABAB 主题的项目和论文时窗反查；未恢复 2024-03 的完整研究日切片。 |
| ICLR/OpenReview（真实触发） | `of2rhALq8l` AffineQuant、`NLPzL6HWNl` FFA-LoRA，论坛挑战及 notes API 403、两篇 ICLR exact 会议稿可读。其关键机制已在同题会议稿（AffineQuant §3–4、FFA-LoRA §3–5）；可能较早 OpenReview 正文的匿名公开日期及精确附件差分不拿会议稿身份替代，隔离于 §5。未访问任何被暂停论坛。 |
| 表外官方证据 | Microsoft Research 的 LLMLingua、TnT 系列项目与 release；针对 Seed 的 ByteDance 署名精确 artifact。只作身份与同家族发布日期/机制核验，不改每日来源组。 |
