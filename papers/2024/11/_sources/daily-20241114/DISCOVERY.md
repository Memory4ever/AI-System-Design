# 2024-11-14 Daily — 原始筛查与日期判定

执行于 `2026-12-02`（北京时间），窗口 `2024-11-13 ～ 2024-11-13`。不读取旧日报、Weekly、Catchup 或全月摘要来替代今天的公开原件。

## 列表与停止条件

- [历史官方 cs 聚合榜原件](https://web.archive.org/web/20241113024644id_/https://arxiv.org/list/cs/new)：Wayback 目标 `20241113024644`，HTTP 200，原响应 Date `Wed, 13 Nov 2024 02:46:44 GMT`，HTML 页眉 `Showing new listings for Wednesday, 13 November 2024`。对应北京时间同一自然日。不是以 UTC 提交日当公开日。
- 三个区段标记显示 `344 of 344`、`35 of 35`、`270 of 270`，解析数相符，达到最后一条 Replacement，并读到 `</html>`。传输字节与两处 Content-Length 同为 1,923,900，SHA-256 `547a11365059887ea78cf8b437bd476b09b55fdce6e5694346a25cdb3af39b1e`；不需分段续抓。
- 在原榜 Subjects 同时匹配 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，同一 ID 不因在多类重复计。过滤后的 266 new、24 cross、214 replacement 只是宽线索；新榜前两区共 290 个唯一 ID，不能当项目候选。
- 有界主题：Transformer/attention/position/logits/context、pretrain/finetuning/memory/gradient/preference/optimization，inference/serving/scheduling/TP/quantization、RAG/retrieval/knowledge graph/Agent，multimodal/fusion/diffusion/flow/world model/embodied/robotics 以及对主线有实验意义的缩放、学习与表示。用标题与摘要中的同义线索补查，没有内容匹配的传统视觉、通用分布式算法及领域任务不进候选队列。普通替换先以标题、Comments 和纠错/撤回/兼容信号选取，必要时才定点比较精确版本；未宣称遍历 270 份变更全文。
- 报告 §3–4 的链接固定精确 arXiv 版本；本文件只记录准入与改判，不另抄证据/评分。新论文以本日公告固定 arXiv 事件，而不是以 `Submitted` 字段定日；在 arXiv Comments、作者/会议出现可辨早稿、修订或撤回信号时定点查对应源。不能从“无具体早发线索”推出互联网无更早镜像。
- 当前官方 abs 页的 version trail/可见异常记号用于查撤回及更正。不以较新的最终版替代 2024-11-13 名单所示版本。没有进行论文实验复现。

## 机构日期补检

- OpenAI [官方新闻 RSS](https://openai.com/news/rss.xml) 日期解析：窗口条目及其声明的 GMT `Wed, 13 Nov 2024 00:00:00 GMT` 是 [Estée Lauder](https://openai.com/index/estee-lauder/)。可支持该客户采用现成产品的新闻，不支持新模型架构或 agent 调度。Research/News Research 模型与系统关键词另查 11/12–14，不能用无独立技术命中代替全量历史目录。
- Anthropic API 的 [11/01](https://platform.claude.com/docs/en/release-notes/overview#november-1-2024) 与 [11/13](https://platform.claude.com/docs/en/release-notes/overview#november-13-2024) 兼容性对照如报告；Research/Alignment 月目录的 Rapid Response 与原榜 `2411.07494` 同一 ID，若以历史首发计只一次。另一无日号的官网文章 [Three Sketches](https://alignment.anthropic.com/2024/safety-cases/) 已有 [11/05 UTC 原件快照](https://web.archive.org/web/20241105231033id_/https://alignment.anthropic.com/2024/safety-cases/)，所以不将 11 月目录命中归入 11/13。
- Google Research [电离层制图](https://research.google/blog/mapping-the-ionosphere-with-the-power-of-android/) 是应用观测/科学任务，[体育赛事串谋算法](https://research.google/blog/can-algorithms-make-sports-tournament-cheating-obsolete/) 不是大模型或其系统机制；Gemini [`gemini-exp-1114`](https://ai.google.dev/gemini-api/docs/changelog#11-14-24) 官方日期 11/14，均不计候选。只暂停用户指定的 OpenReview ID，未查其替代。DeepMind 模型发布与 Google Research 论文入口的已查主题切片不等完整日录。
- Meta 官方 [AI at Meta Blog](https://ai.meta.com/blog/?page=10)、[10/18 FAIR](https://ai.meta.com/blog/fair-news-segment-anything-2-1-meta-spirit-lm-layer-skip-salsa-lingua/) 与 [12/12 FAIR](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/) 用作相邻历史边界；没有把 2024-11-19 的科学应用或过时/最新产品页面算入窗。
- Qwen [Blog RSS](https://qwenlm.github.io/blog/index.xml) 的 11/12 00:00:02 +0800 与 11/15 00:00:03 +0800 之间无项。Moonshot [平台 Blog](https://platform.kimi.com/blog) 所链 2024 Changelog 在 11/04 与 12/02 之间没有条目；按 `Kimi/long context/model/Agent` 对 GitHub 作者入口定点，没把目录更新时间当 2024 正文首发。
- DeepSeek [Janus README News](https://github.com/deepseek-ai/Janus#news) 日期 `2024.11.13` 并链接论文、权重和演示。按一个家族记录论文 (arXiv `2411.07975`) 与官方模型发布。Z.ai 主站 Research、GLM 历史发布入口和 THUDM 只取 `2024-11-13 GLM model/architecture/tool/Agent` 日期定点，不外推缺失历史。
- Seed 官方目录请求：`GET https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true`，请求头 `x-tt-locale: US`；交换 `article_type=1`（论文）/`2`（博客），两个类型均核 `page_token=0,20`。按 `ArticleMeta.PublishDate` 毫秒值转换，论文第一页返回 19 条在 12/18–10/02，第二页 18 条在 10/01–05/01；第一个止点已越窗，实际又核第二页没有倒回窗内。博客第一页只返回 2 条（12/11、10/10），token 20 的 `sub_article_list` 为空且 `has_more=false`。总数是服务端口径，不把全部目录当当日命中。相邻论文为 11/19 DSTC、11/12 LSH-MoE；按官网日期都不在本窗，不从机构目录日期推断其 arXiv 首发。
- 百度 [千帆原始更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 仅取实际 `h2 id="2024年11月"` 到下一 h2；11/13 一行 Go SDK 支持既有推理服务 V2 调用。11/12 发布的限时计费活动虽写 11/13 开始，仍是商业条目，不算 11/13 研究。
- 小米首代 [官方仓库 API](https://api.github.com/repos/XiaomiMiMo/MiMo) `created_at=2025-04-26T09:31:17Z`；公开的 MiMo 研究发布晚于目标窗。MiniMax 检查 [Research](https://www.minimax.io/blog)、中文技术域、[官方组织](https://github.com/MiniMax-AI) 的文章切片与较早 [2024-08-31 Video-01](https://www.minimax.io/news/Video-01)，结论只涵盖查到的原始入口范围。混元未发起请求。

## 具名排除与准入修正

代表范围外（标题明确者到标题，标题/摘要可能相关者读题摘）：

| 条目 | 排除理由 |
| --- | --- |
| `2411.07244` Teaching Data Analytics with Generative AI | 把现成 GPT 用于课程与作业；无模型/系统证据。 |
| `2411.07264` Multi-Document Financial Question Answering using LLMs | 原题摘和 §3 对照确实分语义标记与三元组，且小提取器从大模型蒸馏；样本是 18 份 10-K、111 问，胜负随评价项分裂，并未隔离结构化三元组、领域索引、chunk 或评价器带来的跨应用条件。 |
| `2411.07311` GPU-Accelerated Inverse Lithography | 光刻领域流程的 GPU 加速，没给模型系统增量。 |
| `2411.07320` Richer Output for Richer Countries | 旅游推荐/故事域中呈现地理差异，未研究模型机制或引入可分离的评测控制。 |
| `2411.07375` Instance Performance Difference | 配对仿真/实拍的受测对象检测场景有局部意义；不采月壤检测场景指标为 VLA 或基础模型机制。 |
| `2411.07407` AutoFeedback | 教育反馈两步生成/验证；没有把验证策略、工具、资源或失效独立于题型检验。 |
| `2411.07474` Controlled Evaluation of Syntactic Knowledge in Multilingual Language Models | 巴斯克语、印地语和斯瓦希里语的任务切片，不从单个时态或结构差异推出语言模型通用设计。 |
| `2411.07591` Approximate Factorization in RL | 一般 MDP 假设下的样本复杂度与风场任务，不连接当前 LLM 目标/运行或环境表示的机理。 |
| `2411.07690` World Models: The Safety Perspective | 综述与开放问题，无新增可复查的设计反证或预算/可靠性证据。 |
| `2411.07700` Test Where Decisions Matter | 已知 MDP 的安全测试强调有限状态的重要度，属于一般 RL 验证；不迁移其安全保证或复现相关敏感应用。 |
| `2411.07715` Training Data for Large Language Model | 现状、数据来源和流程综述，不改变具体数据选择机制或边界。 |
| `2411.07765` Novel View Synthesis with Pixel-Space Diffusion Models | 对单视图合成的数据/模型对比主要围绕视觉任务；不据此断言时序 world state 或规划证据。 |
| `2411.07940` Automatic dataset shift identification | 临床视觉分布识别应用，未以这些专用病理图像模型推断大模型平台行为。 |
| `2411.08019` Language Models as Causal Effect Generators | 实证主要以给定因果图的领域反事实合成评价外部估计器；不把构造干预或科学任务当作辨识基础模型真实内部因果。 |
| `2411.07268`、`2411.07449`、`2411.07518`、`2411.07536`、`2411.07559`、`2411.07843` | 安全界限：操作性攻击、绕过或隐私推断细节不深读、不转写、不复现或采用。本窗允许的 RedCode/Rapid Response 只保留防御性评测层，见日报。 |

首轮边界读过原件、按具体主张改判的记录（编号精确到原稿）：

| 材料 | 改判证据和理由 |
| --- | --- |
| `2411.07336v1` SetLexSem Challenge: Using Set Operations to Evaluate the Lexical and Semantic Robustness of Language Models | 以词项替换重复测同一集合操作，波动本身不把措辞、题目人口和推理机制分离。保留 §3–4 的局部合成题事实，不当作一般推理 failure。 |
| `2411.07446v1` Efficient and Accurate Prompt Optimization: the Benefit of Memory in Exemplar-Guided Reflection | 历史反思与 exemplar 检索均被加入同一优化流程；Tables 4–6、Fig.3 的较少步数未给足同总调用成本与独立增量，不能改变现有 prompt optimizer 取舍。 |
| `2411.07457v1` DecoPrompt : Decoding Prompts Reduces Hallucinations when Large Language Models Meet False Premises | §4–5 把熵代理与一次 prompt 改写组合，针对假前提题只见局部包收益；换评估器和额外调用后未定界，不改生成器的可靠性判断。 |
| `2411.07466v1` IdentifyMe: A Challenging Long-Context Mention Resolution Benchmark | §2–3 的难 mention 筛法和嵌套代词误差是同一 MCQ 任务的样本切片；没分清是上下文机制还是选择/提示口径造成，非新增长上下文边界。 |
| `2411.07501v1` LAUREL: Learned Augmented Residual Layer | [ICML 2024 Workshop 原作者同核正文](https://openreview.net/pdf?id=honBJOVRn5) 已公开早于本窗；arXiv v1 仍是同一 residual 两条构造，不把重新归档计新论文。 |
| `2411.07533v1` Large Language Models as Neurolinguistic Subjects: Identifying Internal Representations for Form and Meaning | §3–5 的最小对 probe 和生成侧对比观察到读出差异，但没有独立反证将 probe 捷径、语言语料难度与模型机制分开。 |
| `2411.07584v1` Grounded Video Caption Generation | §3–6 的跨帧检测框绑定及新数据集提高该任务指标，自动标签和评估都围绕同类可见实体，非状态或语言指代机制的新边界。 |
| `2411.07627v1` Leveraging Previous Steps: A Training-free Fast Solver for Flow Diffusion | §4/§5.3 追加历史/修正项能改善同 NFE 下若干图像分数，但仅细化已有多步/校正器设计，不足以改稳定性或总执行时延判断。 |
| `2411.07664v1` Evaluating the Generation of Spatial Relations in Text and Image Generative Models | §3–6 文本模型经过结构化画图，和像素生成不共享输出权限或比较基线；对比排序不足以隔离空间能力，judge 对照局限于该提示人口。 |
| `2411.07795v1` InvisMark: Invisible and Robust Watermarking for AI-generated Image Provenance | §2–3 特定神经水印在受测编辑下的位准确率和失真，未给独立跨管线可验证来源的新增条件；保留局部数字的边界，不采用绕过细节。 |
| `2411.07820v1` Query Optimization for Parametric Knowledge Refinement in Retrieval-Augmented Large Language Models | §3–4 的预问答再改写/小模型蒸馏只给管线局部分数和训练配方，不能验证是真正发现缺失证据还是改写本身；已有查询改写判断无需变动。 |
| `2411.07826v1` Efficient Federated Finetuning of Tiny Transformers with Resource-Constrained Devices | §3.1/§4 的异构 Tiny 设备预算和方案有局部优势，但预算及模型限定在模拟资源与少数任务；不足以改变专章的负载约束和可执行粒度。 |
| `2411.07854v1` Tucano: Advancing Neural Text Generation for Portuguese | §3–6 的葡语资源与训练进度曲线只支持该语料和评价人口的趋势，不能隔离 tokenize/含量/基准方差；原判断‘扩量须独立评价’未被修正。 |
| `2411.07858v1` Verbosity ≠ Veracity: Demystify Verbosity Compensation Behavior of Large Language Models | §3–5 观察多模型冗长可压缩，但判定、答案正确性和模型级联共同变；不将 judge 分片变成服务 gating 或可靠性结论。 |
| `2411.07870v1` Trustful LLMs: Customizing and Grounding Text Generation with Knowledge Bases and Dual Decoders | §3–4 的三元组修正和双 decoder 更改多个生成条件，只给有限任务端点；不修正来源、生成与后验核验已有边界。 |
| `2411.07990v1` Derivational Morphology Reveals Analogical Generalization in Large Language Models | 单个 GPT-J/英语形容词名物化提供类比比特定规则模型拟合更好；外部认知预测没有隔离可互换的内部实现，暂不作为主线因果证据。 |
| `2411.08017v1` Wavelet Latent Diffusion (Wala): Billion-Parameter 3D Generative Model with Compact Wavelet Encodings | §3–4 针对 3D 形状采用 wavelet latent 的特定 codec/规模，维数比与模型速度不能跨 codec 对照，也未产生新的表示资格判断。 |
| `2411.08027v1` LLMPhy: Complex Physical Reasoning Using Large Language Models and World Models | §3–4 只在 TraySim、预置物理引擎和有限已知参数上将已有黑盒优化、代码生成与 simulator 串联；改进未验证参数迁移、长期世界状态或真实低层闭环。 |
| `2411.08033v1` GaussianAnything: Interactive Point Cloud Latent Diffusion for 3D Generation | §4–5 用 point-structured VAE 与级联 flow 对固定3D资产生成有局部效果；缺能隔离点结构、训练输入或分级生成各自的跨方案证据，不据应用强写长期知识。 |

## 有信号的替换对照

- **纳入**：`2410.10563v2`、`2411.00774v2`、`2411.05059v2`、`2310.06770v3`。逐项在主报告给当前与必要旧版本、受影响位置和限度。
- **未单列**：[Context Parallelism v1](https://arxiv.org/html/2411.01783v1) → [v2](https://arxiv.org/html/2411.01783v2) 主要重排图、引用和说明，pass-Q/KV 的约 5% 切换、CP vs TP 和百万 context 数字早已在 v1；不重复作为研究结论。[SKVQ v2](https://arxiv.org/html/2405.06219v2) → [v3](https://arxiv.org/html/2405.06219v3) 主方法及初始 token filter 已存在，新增的文字组织和实作说明未单列为机制事件。
- **未单列**：[SWE-agent v2](https://arxiv.org/html/2405.15793v2) → [v3](https://arxiv.org/html/2405.15793v3) 主要补已有 context/错误模板和案例，不新增 status/执行权限机制；[MicroScopiQ v1](https://arxiv.org/html/2411.05282v1) → [v2](https://arxiv.org/html/2411.05282v2) 增 Related Work 引用，原量化/硬件主线未变；[Imperfect World Models v1](https://arxiv.org/html/2410.02742v1) → [v2](https://arxiv.org/html/2410.02742v2) 可见主文段落无机制/评价改变。[SubgraphRAG 原 v1](https://arxiv.org/html/2410.20724v1) → [v2](https://arxiv.org/html/2410.20724v2) 的 Table 6 去掉两个可由余项复算的并列列（命中/未命中互补及一列可由各分项余数求得），同分母下保留的比例未改；没有足以重审方法的测量值纠正或协议切换。只将这些改版信号作为有界主题线索。

## 早公开去重

在候选显示有公开会议稿/匿名预印本的线索时，定点用 [OpenReview 官方检索接口](https://api2.openreview.net/notes/search) 核对根稿而不是回复的 `odate`/readers，再核同核心 PDF。日期范围跨窗与仅投稿 `cdate` 不视为公开。下表不是新候选，arXiv 仍是可核日榜事件，但没有本日的新机制/评价差分可重列。

| arXiv 事件 | OpenReview 根稿及早期正文 | 官方公开字段（UTC） | 同核心判定 |
| --- | --- | --- | --- |
| `2411.07404v1` | [Igm9bbkzHC](https://openreview.net/forum?id=Igm9bbkzHC) · [历史正文](https://openreview.net/pdf/f755a30e9967dff2ba7abcf5e7142fe28081848a.pdf) | `odate=1728008565725` / 2024-10-04T02:22:45.725Z（everyone） | 双意图上下文题、单层 1-D 方向干预及跨同家族迁移已在匿名原稿 |
| `2411.07538v1` | [XswQeLjJo5](https://openreview.net/forum?id=XswQeLjJo5) · [历史正文](https://openreview.net/pdf/da64c77c6c712cec136413462723c76530878131.pdf) | `odate=1730873991929` / 2024-11-06T06:19:51.929Z（everyone） | 同一单层初始化与 Softmax / Gaussian 的 GD 收敛反侧 |
| `2411.07618v1` | [LidZXoqZ2Q](https://openreview.net/forum?id=LidZXoqZ2Q) · [历史正文](https://openreview.net/pdf/9d1a9f334065bc7ac71d98e18d5191608fa3d3bf.pdf) | `odate=1728008565725` / 2024-10-04T02:22:45.725Z（everyone） | 同一 SAE 稀疏 feature-level preference、离线参考与开销动机 |
| `2411.07837v1` | [xSSo8kCA9G](https://openreview.net/forum?id=xSSo8kCA9G) · [历史正文](https://openreview.net/pdf/e33f89b3c0b5271ab9b9a694f589fe2910d1b483.pdf) | `odate=1728008565725` / 2024-10-04T02:22:45.725Z（everyone） | 同一 Adam 低维状态、剩余方向 SGD/signSGD、GaLore/BAdam 和内存预算比较 |
| `2411.07873v1` | [FNFxd2mV2U](https://openreview.net/forum?id=FNFxd2mV2U) · [历史正文](https://openreview.net/pdf/7530fbd57fe9bd283c3a3e3d282c2c06734b7ec3.pdf) | `odate=1728528876000` / 2024-10-10T02:54:36.000Z（everyone） | 同一 GenRAVEN 规则学习中 AR 补全与 diffusion 无条件结构一致性的对照 |
| `2411.07760v1` | [Uxm7DxPwrZ](https://openreview.net/forum?id=Uxm7DxPwrZ) · [历史正文](https://openreview.net/pdf/9e68dd3cf7eccd44b33181d643ec86e5629a9d0d.pdf) | `odate=1728008565725` / 2024-10-04T02:22:45.725Z（everyone） | 现目录标题变化不改旧匿名正文的离散状态 tokenizer、轨迹拼接与低层 goal-conditioned controller；本窗 arXiv 不是第一份同核公开正文 |
| `2411.07722v1` | [tBZK9BI2GZ](https://openreview.net/forum?id=tBZK9BI2GZ) · [历史正文](https://openreview.net/pdf/08af6e3bbee2dba7d63f9faef1d3963bebb02a2c.pdf) | `odate=1728008565725` / 2024-10-04T02:22:45.725Z（everyone） | 同一认知/感知配对冲突任务及跨任务一致性微调 |
| `2411.07784v1` | [t8k90FgiOV](https://openreview.net/forum?id=t8k90FgiOV) · [历史正文](https://openreview.net/pdf/3277e87fd98265f181e74ed49bc964a1c203d4f0.pdf) | `odate=1730973355552` / 2024-11-07T09:55:55.552Z（everyone） | 同一高阶 interaction asymmetry 原理、解耦/重组及受限 Transformer VAE 证据 |
| `2411.07979v1` | [p37NlKi9vl](https://openreview.net/forum?id=p37NlKi9vl) · [历史正文](https://openreview.net/pdf/86472b35b8afcaf820a9cce70de715247435a5a4.pdf) | `odate=1730873900259` / 2024-11-06T06:18:20.259Z（everyone） | 同一 exact Gauss-Newton 可逆构造及 minibatch 过拟合/泛化反证 |

LAuReL 另有 [2024-10-05 最早所见同题会务页面快照](https://web.archive.org/web/20241005154709id_/https://openreview.net/forum?id=honBJOVRn5)；未把 11/13 的 arXiv 镜像当首次论文。Warmstarting 的会务公开字段在 11/19，TP 的会务公开字段和 Apple 研究页也在窗后；只按各自正文早晚判断。

同日公开与同家族去重：RedCode `mAG68wdggA`（`odate=1731500242926`）和 Semi-Truths `eFPxCNmI7i`（`odate=1731500229532`）的 OpenReview 根稿公开日也落在北京时间 11/13，与 arXiv 不重复；不按根稿内部创建/提交日期移动。Learning Dynamics（`LdzblHFSmP`）、TTT（`asgBo3FNdg`）、DVAE（`OCD9mxjRyd`）对应检索的后公开根稿不改变目标日。一般正式期刊标注晚于窗口时，不跨刊搜索所有复制品。
