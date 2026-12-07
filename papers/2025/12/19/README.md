# Daily Research — 2025-12-19

**规范：** V3
**窗口：** 2025-12-18T09:00:00+08:00 ～ 2025-12-19T09:00:00+08:00
**窗口说明：** 用户授权2025已有Daily遗漏补查，保留原小时窗口及旧候选日期/评分，新增仅前一完整北京时间自然日。
**补充窗口：** 2025-12-18 ～ 2025-12-18
**冻结候选日期：** [补查前原报告](../_sources/daily-20251219/baseline-before-supplement-20261015.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T16:34:56+08:00

## 1. 结论

共 **138 个材料家族**。启动原稿保留 9 项（原小时窗 T5Gemma 2 与 10-15 已补 8 项；6 项已整合、3 项已有覆盖）；补窗只纳入 2025-12-18 北京时间公开的 129 项。新增中 102 项已实际写入并独立读回，涉及 29 个 Draft 章节；9 项已有具体覆盖，18 项因中心证据未闭而暂缓。11-21 续跑只处理剩余 19 处 Books 判断及报告同步：实际写入 18 项，Qwen-Image-Layered 的局部命题已由 Ch24 正文承载，没有重复写入。来源身份、准入和必要证据全部按原命题复用，未重新扫描或遍读 Methods。

本日值得保留的三个取舍：在代表性训练设计中，轨迹中途筛选改变更新人口，组内重标准化不能校正选择偏差；在多模态交付中，码率、输入阈值或渲染收益必须连同元数据、前后端和实际消费者计费；在评价与隐私中，有效匹配、像素或任务代理与真实认证、端到端交互是不同验收条件。以上均为原资料受限结果，不是普遍加速、隐私或安全保证。

日期和发现口径分开：旧124个待判材料的联合界先分成67个Dec18、36个Dec19和21个跨日，Dec18组有一项贡献复核关闭，留66项；另有36、23、2个通过准入的补检家族及两项有明确日期的独立发布（ADRS作者文章、Agent Skills开放标准），合129。四个主题查询登记切片的并集220，不是当天全部论文。只按题摘及具名反证补读，未将整月分类或旧submitted库存转为逐篇审阅队列。

旧T5Gemma 2的2025-12-19T02:30+08:00、原评分、原链接及全部九行不迁移。原始9项结论和先前同日证据见[启动冻结原稿](../_sources/daily-20251219/baseline-before-supplement-20261114.md)，其完整§4在下文原样保存。原10-15验收只支持其已有判断，不作为本次补查终审。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本日原Research历史恢复失败；当前具名Codex release/22页addendum必要域、Dec18 teen发布及dated ModelSpec原域；Codex已Source/PRE/正文/POST/admin闭合 | 受阻 | 历史目录未恢复；不再请求秒/TZ；U18已Newton19/root6实际接纳释放，行政亦闭合，非Source全未读 |
| SRC-ANTHROPIC | 原Research10项/历史publication失败，Alignment原Dec19→16→12→8段；Vend/wellbeing原core；原Oct16文章Dec18 Update确立Skills开放标准，历史规范及接入原件已恢复（§4） | 受阻 | 历史Research目录及Wellbeing历史数字/脚注仍缺；Skills历史schema已解决，不授各host执行权限 |
| SRC-GOOGLE-AI | 本日原DeepMind page4 24项与Research2025 12anchors的有限邻接；旧T5真实整合有效；本轮原Flash明确Dec17，具名Dec18SynthID视频/FunctionGemma原core及后者必要当前card | 受阻 | Publications历史缺段；FunctionGemma已Newton21按具体贡献C，不从目录宣无遗漏；无全站/全年扫描 |
| SRC-META-AI | 原global_search page3混合24项，Dec26→Dec18四watermark→Dec17MSE→Dec16SAM；四原页题摘、三必要精确原件。ChunkySeal精确v1公告界为十月、Dec18原目录同核心（R95），不重复列候选 | 受阻 | 历史范围仅该切片；保Pixel Seal/Post-Hoc实际整合与DistSeal已有覆盖，不声明整个历史目录已恢复 |
| SRC-QWEN | 本日实际壳→969/module44467及research调用JS→page_config60/article40 metadata；path去重93/重7，Dec9→Dec19→Dec23越窗，无Dec18 | 已检查 | 仅两目录title/path/date及有限邻接，不读futurebody、不授全网无遗漏；非别日响应成功 |
| SRC-DEEPSEEK | 原官方updates Sep2026/Apr2026→Dec1,2025→更早，已越本窗，无Next；本日repo空；本轮限定官方域日期查询未命中 | 已检查 | 仅该目录/本窗切片，不证明全网0 |
| SRC-MOONSHOT | 原Blog26项、changelog Nov7/6→Oct27→Sep5→2024，无Next；本日KimiK2 repo空；本轮官方域日期检索未命中 | 已检查 | 同目录范围，不改老card归属 |
| SRC-TENCENT-HUNYUAN | 原Research全部publicList11项仅2026；原T1/Video1.5/World1.0/WorldPlay具名切片；官方WorldPlay News为Dec17报告与模型，六patch只属原小时窗读取范围（R95） | 受阻 | 2025历史目录缺段；commit不是公开release。只待具名patch原公开界及真实增量 |
| SRC-ZAI | 本日原official research page2 18项无More，Dec21GLM4.7→Dec10/9/8/7越窗；本轮官方域有限检索未得具体新原事件 | 已检查 | 仅明确段，不借后日GLM4.7 |
| SRC-BYTEDANCE-SEED | 本日Blog API page0/count20/year2025共15条/total49,next20，已跨Dec24→Dec18Seed1.8→Dec16→Dec2；papers18条非严格序不冒全史；本轮原Seed1.8明确Dec18并读core/VideoCut | 受阻 | 新日不再追上午时间；原card redirect未恢复，仅其必要精确历史参数hold，不阻Blog窄轮廓/已有覆盖校准 |
| SRC-BAIDU-ERNIE | 本日原Blogpage1 10项，Dec23→Dec9→Nov21，Next2/2更早；本轮日期限定检索无有效新原事件 | 已检查 | 仅该段及相关主题，搜索不授全源无事件 |
| SRC-XIAOMI-MIMO | 本日原v2Flash/SpecV2具体必要层、Dec16旧原事件与本窗repo空/无Next有效；本轮MiMo/MiniMax有限查询无具体Dec18原研究 | 受阻 | 仅旧事件身份去重；历史动态目录缺段不授本日全覆盖，不扩SGLang周源/不重旧报告 |
| SRC-MINIMAX | 原模型Blog12条Dec23→Oct27；本日首次独立Agent Tech Blog完整3条/显式llms索引也仅3篇，均2026，无Next | 受阻 | 模型Blog不代Agent；2025-12-18 Agent历史段未恢复，不写不适用/零事件，不读3篇futurebody |
| SRC-ARXIV | 四个DataCite目标登记日主题切片125/47/56/34，各一页无Next，并集220；官方CL1302/DC332各一页、CV3064两页仅查14700–15840附近相关标题；七正控。精确v1、2025发号规则及arxiv.content/findable/registered原件界判日期；见[发现与分类记录](../_sources/daily-20251219/REPAIR_20261114.md)和R15/21/89/91 | 受阻 | 约定的主题与分页已处理，跨日资格/具名原公告缺段隔离在§5。registered不改成实际时刻，不用空响应确认零事件；220不是论文发布数，不将宽分类转为Methods |
| 表外：[Microsoft TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 论文2512.14692v1联合界完整落Dec17（R89）；有限核作者项目、repo、HF原卡、年回顾及release列表（R94） | 受阻 | 具名独立artifact的同期公开及新增差额未得；不是论文日未知，不以空列表判未发布 |
| 表外：[Agent Skills specification](https://agentskills.io/specification) | 官方作者文章Dec18 Update；精确历史GitHub快照 f990ba148d8ff2bdc0edd7a56a79b303fbd5727f 时点树、规范及系统接入说明均已读（R77/78/84） | 已检查 | 快照只绑定内容；未披跨宿主独立兼容矩阵、时延/执行安全，不将当前schema倒填 |
| 表外：[ADRS作者文章](https://ucbskyadrs.github.io/blog/let-the-barbarians-in-how-ai-can-accelerate-system/) | 项目目录Dec15→Dec18→次年Jan8；具名作者Dec18文章，2512.14806v1必要域供技术证据，十月同核心版本只作差额比较（R69/84） | 已检查 | 日期仅支持作者事件；原文框架、评估预算和完整费用边界见§4 |
| SRC-OPENREVIEW | 按需仅原ChunkySeal论坛Ry8jLSYIUG与具名Nightjar早稿线索。前者已由arXiv精确v1/原DOI及Meta原页判同核心窗前，后者只保日期资格限制 | 受阻 | 两具名论坛的旧访问限制保留，未重试或绕行；不依论坛失败否定ChunkySeal原件，不作会议全站扫描 |
| 补检：[网页搜索](https://www.google.com/) | 中国7个限定官方域日期/主题查询、Google具名和ChunkySeal作者/精确forum | 检索受限 | 仅发现/身份，必要原文回原域，空/噪声不补Coverage |

表内“已检查”仅对注明的有限目录与主题，不代表全网无遗漏。新增搜索无结果、空repo或访问失败均不代零命中。表中亦列出实际触发的表外和按需来源；详细查询/停止与角色见[来源差额](../_sources/daily-20251219/SUP_SOURCES_20261015.md)和[原始历史段](../_sources/daily-20251219/SOURCE_STOPS.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [T5Gemma 2 官方 release](https://blog.google/innovation-and-ai/technology/developers-tools/t5gemma-2/) | 2025-12-19T02:30:00+08:00 | encoder/decoder三处embedding共享，self/cross attention共享投影与联合归一化，重估结构冗余/质量边界；2+2+2=6 | 深入完成 | 整合：`MODEL-DECODER-ONLY` [Ch18](../../../../books/part-02-model/18-decoder-only.md)，Encoder-decoder末两段；root写入、Feynman局部POST |
| [Project Vend phase two](https://www.anthropic.com/research/project-vend-2) | 2025-12-18 | 折扣受限后动作转向退款/信用额，要求按总体目标核账而非点名动作；2+2+2=6 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)，同错文档句后；Newton7/root2及本人注admin闭合 |
| [GPT-5.2-Codex](https://openai.com/index/introducing-gpt-5-2-codex/) | 2025-12-18 | RL rollout引入执行中用户外生编辑及不revert奖励接口；2+1+2=5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，扩大状态覆盖段及marker后；Newton8/root2/admin闭合 |
| [Pixel Seal](https://ai.meta.com/research/publications/pixel-seal-adversarial-only-training-for-invisible-image-and-video-watermarking/) | 2025-12-18 | 原分辨率检测路径模拟与分阶段message/adversarial目标；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，EmbTracker后/DistSeal前；Newton13/root4接纳释放 |
| [Post-Hoc Watermarking](https://ai.meta.com/research/publications/how-good-is-post-hoc-watermarking-with-language-model-rephrasing/) | 2025-12-18 | 离线重写的生成/检测预算和代码功能通过人口分责；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，Gumbel detector后/soundness前；Newton14/root4接纳释放 |
| [DistSeal](https://ai.meta.com/research/publications/learning-to-watermark-in-the-latent-space-of-generative-models/) | 2025-12-18 | latent后处理及蒸馏到generator/decoder的权重责任分支；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，完整可替换组件段；Newton11/root4，January后稿不倒签 |
| [Wellbeing](https://www.anthropic.com/news/protecting-well-being-of-users) | 2025-12-18 | 预填恢复/harness与产品、发生机会分母和内部过滤分责；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，开篇四阶段及完整Prefill是Harness两段；Newton16 |
| [Seed1.8](https://seed.bytedance.com/en/blog/official-release-of-seed1-8-a-generalized-agentic-model) | 2025-12-18 | VideoCut按问题局部高密度回读改变观察预算；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，主动观察/读取动作完整两段；Newton17 |
| [U18 Model Spec](https://openai.com/index/updating-model-spec-with-teen-protections/) | 2025-12-18 | 条件化人口规范与未知资格保护默认分责；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，完整主体段后/管理接口段前；Newton19/root6实际接纳释放 |
| [DEER](https://arxiv.org/abs/2512.15176v1) | 2025-12-18 | 单步diffusion长draft/两阶段AR对齐与验证费用；2+2+2=6 | 争议 | 暂缓：拒绝后校正prefix与并行验证executor未闭，不以普通rejection覆盖代中心依赖 |
| [LLMQ](https://arxiv.org/abs/2512.15306v1) | 2025-12-18 | 无peer拓扑下host缓存步时钟与CE搬运/SM归约；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，Overlap分支；Godel R7实际POST |
| [Dual-Density Reasoning](https://arxiv.org/abs/2512.15358v1) | 2025-12-18 | domain符号压缩中间计算再独立展开；2+1+2=5 | 深入完成 | 整合：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)，CoT末段；R13实际POST |
| [CTkvr](https://arxiv.org/abs/2512.15550v1) | 2025-12-18 | query-centroid倒排/当前query重排与分层Attention；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，access-plan后；R7实际POST |
| [DREX](https://arxiv.org/abs/2512.15705v1) | 2025-12-18 | EE未退出请求跨轮buffer/flush与缺层KV alias；2+2+2=6 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md)，DySCo后；R13实际POST |
| [SigMA](https://arxiv.org/abs/2512.15088v1) | 2025-12-18 | lifted路径有限阶signature改变Attention交互轴；2+1+2=5 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)，改变匹配表示；R13实际POST |
| [FAME](https://arxiv.org/abs/2512.15235v1) | 2025-12-18 | 新实体/同实体fact-retain切分与Gold分责；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Deletion到REMIND之间；R13实际POST |
| [MCP-SafetyBench](https://arxiv.org/abs/2512.15163v1) | 2025-12-18 | 同trace用户任务/攻击双label与三权限来源分责；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，双任务/注入trace及clean四格与外部授权论点；R10通过 |
| [Quantifying Return on Security Controls in LLM Systems](https://arxiv.org/abs/2512.15081v1) | 2025-12-18 | 残余攻击概率/损失分布对控制组合的决策，不把合成PII损失作实测；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)，R29实际POST |
| [The Semantic Architect: How FEAML Bridges Structured Data and LLMs for Multi-Label Tasks](https://arxiv.org/abs/2512.15082v1) | 2025-12-18 | metadata/label共现的实际信息消融，但归一式/执行安全依赖未闭；2+1+2=5 | 争议 | 暂缓：统计归一与label/CV隔离资格未闭，见§4 |
| [Beyond Fast and Slow: Cognitive-Inspired Elastic Reasoning for Large Language Models](https://arxiv.org/abs/2512.15089v1) | 2025-12-18 | query难度MDP路由在质量/费用reward下分配reasoning与tool预算；2+1+2=5 | 争议 | 暂缓：最小reasoning层目标标签/构造与同表实验身份，见§4 |
| [Uni-Parser Technical Report](https://arxiv.org/abs/2512.15098v1) | 2025-12-18 | 区域caption/title组与placeholder身份供多专家回填，避免布局与内容错配；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning](https://arxiv.org/abs/2512.15146v1) | 2025-12-18 | 比majority更细的reward区分测试时RL伪标签置信/多答案偏差；2+1+2=5 | 争议 | 暂缓：confidence方向/k及无效答案对齐，见§4 |
| [EagleVision: A Dual-Stage Framework with BEV-grounding-based Chain-of-Thought for Spatial Intelligence](https://arxiv.org/abs/2512.15160v1) | 2025-12-18 | 以BEV/估计pose查询最近已有真实帧，不把回读当未见视角；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [No More Hidden Pitfalls? Exposing Smart Contract Bad Practices with LLM-Powered Hybrid Analysis](https://arxiv.org/abs/2512.15179v1) | 2025-12-18 | 函数/callee slice检索pattern并按反馈更新派生模式库；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [RFKG-CoT: Relation-Driven Adaptive Hop-count Selection and Few-Shot Path Guidance for Knowledge-Aware QA](https://arxiv.org/abs/2512.15219v1) | 2025-12-18 | relation mask决定hop预算及few-shot path guidance而非只question router；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [owner](../../../../books/part-07-agent/76-rag.md)，R33实际POST |
| [CangLing-KnowFlow: A Unified Knowledge-and-Flow-fused Agent for Comprehensive Remote Sensing Applications](https://arxiv.org/abs/2512.15231v1) | 2025-12-18 | runtime失败诊断/replan后将workflow经验写入可执行记忆的接口；2+1+2=5 | 深入完成 | 整合：`AGENT-WORKFLOW` [owner](../../../../books/part-07-agent/81-workflow.md)，R33实际POST |
| [The Moralization Corpus: Frame-Based Annotation and Analysis of Moralizing Speech Acts across Diverse Text Genres](https://arxiv.org/abs/2512.15248v1) | 2025-12-18 | 同annotation条件下详细指令/fewshot/explanation的提示比较边界；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)定义/示例/解释分责，R37具体NC |
| [Assessing the Visual Enumeration Abilities of Specialized Counting Architectures and Vision-Language Models](https://arxiv.org/abs/2512.15254v1) | 2025-12-18 | location/label中间表供计数，保精确匹配/解析失败与复杂场景界；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [VLA-AN: An Efficient and Onboard Vision-Language-Action Framework for Aerial Navigation in Complex Environments](https://arxiv.org/abs/2512.15258v1) | 2025-12-18 | 航空3D spatial agent/动作与onboard执行约束的具体接口；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [owner](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，R29实际POST |
| [Well Begun, Half Done: Reinforcement Learning with Prefix Optimization for LLM Reasoning](https://arxiv.org/abs/2512.15274v1) | 2025-12-18 | progressive prefix保留、多个continuation累计reward重新分配credit/cost；2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO` [owner](../../../../books/part-04-training-system/33-grpo.md)，R23实际POST |
| [Bounty Hunter: Autonomous, Comprehensive Emulation of Multi-Faceted Adversaries](https://arxiv.org/abs/2512.15275v1) | 2025-12-18 | precondition筛eligible动作、人工权重随机选择与显式lock分责；2+2+2=6 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md) |
| [Towards Proactive Personalization through Profile Customization for Individual Users in Dialogues](https://arxiv.org/abs/2512.15302v1) | 2025-12-18 | 顺序偏好推断/动态profile及噪声、跨会话一致性对照的memory更新；2+1+2=5 | 深入完成 | 整合：`AGENT-MEMORY` [owner](../../../../books/part-07-agent/77-memory.md)，R33实际POST |
| [Leveraging Foundational Models and Simple Fusion for Multi-modal Physiological Signal Analysis](https://arxiv.org/abs/2512.15250v1) | 2025-12-18 | 多lead信号预训练→intra/inter双mask与对称encoder融合→跨通道信息保留条件；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [owner](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R29实际POST |
| [ChatGPT and Gemini participated in the Korean College Scholastic Ability Test -- Earth Science I](https://arxiv.org/abs/2512.15298v1) | 2025-12-18 | 全卷VLM得分混OCR/关系→全页/item/优化multimodal对照→区分输入接口失败；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，评价输入与人工参照阶梯；R92 实际复核 |
| [SynthSeg-Agents: Multi-Agent Synthetic Data Generation for Zero-Shot Weakly Supervised Semantic Segmentation](https://arxiv.org/abs/2512.15310v1) | 2025-12-18 | 无real-label监督→CLIP筛选/NN多样性与合成重标闭环→数据过滤/错误耦合；2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，R79实际POST |
| [Empirical Investigation of the Impact of Phase Information on Fault Diagnosis of Rotating Machinery](https://arxiv.org/abs/2512.15344v1) | 2025-12-18 | 各轴phase独立处理→统一time-shift保轴关系反侧→多通道变换选择；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R79实际POST |
| [Image Complexity-Aware Adaptive Retrieval for Efficient Vision-Language Models](https://arxiv.org/abs/2512.15372v1) | 2025-12-18 | 全深V-L encoder昂贵→双路径embedding兼容/复杂度选深度→对齐-算力取舍；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R79实际POST |
| [SCOPE: Prompt Evolution for Enhancing Agent Effectiveness](https://arxiv.org/abs/2512.15374v1) | 2025-12-18 | 静态prompt不积累经验→trace转tactical/strategic双流优化→online context更新；2+1+2=5 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)，R79实际POST |
| [Preserving Marker Specificity with Lightweight Channel-Independent Representation Learning](https://arxiv.org/abs/2512.15410v1) | 2025-12-18 | 早融合丢marker特异→channel-independent浅编码/linear-eval对照→通道混合条件；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R79实际POST |
| [MiVLA: Towards Generalizable Vision-Language-Action Model with Human-Robot Mutual Imitation Pre-training](https://arxiv.org/abs/2512.15411v1) | 2025-12-18 | 外观human→robot迁移不足→左右运动学坐标双向轨迹对齐→跨embodiment监督；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，VLA动作监督；R85 实际复核 |
| [Photorealistic Phantom Roads in Real Scenes: Disentangling 3D Hallucinations from Physical Geometry](https://arxiv.org/abs/2512.15423v1) | 2025-12-18 | 单depth误差掩3D幻觉→planar/nonplanarity/context稳定与ROI自蒸馏→几何评价边界；2+1+2=5 | 争议 | 暂缓：depth/disparity定义、投影与原图持出/消费者，见§4 |
| [Step-GUI Technical Report](https://arxiv.org/abs/2512.15431v1) | 2025-12-18 | 稀疏trajectory目标→校准step reward与原子/任务委派→GUI训练/执行交接；2+2+2=6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，工具粒度与摘要边界；R96 实际复核 |
| [On Assessing the Relevance of Code Reviews Authored by Generative Models](https://arxiv.org/abs/2512.15466v1) | 2025-12-18 | 单reference评code review→多主观排序/usefulness对照→标签和scorer选择；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，评审与任务反馈量尺；R85 实际复核 |
| [How Do Semantically Equivalent Code Transformations Impact Membership Inference on LLMs for Code?](https://arxiv.org/abs/2512.15468v1) | 2025-12-18 | 低MIA误作未训练→语义等价code变换仍保准确/改变MIA→隐私诊断边界；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，成员证据的有效性；R85 实际复核 |
| [Soft Geometric Inductive Bias for Object Centric Dynamics](https://arxiv.org/abs/2512.15493v1) | 2025-12-18 | exact equivariance遇broken symmetry→soft几何object dynamics对照→归纳偏置强度；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，几何偏置和未见约束；R85 实际复核 |
| [DeX-Portrait: Disentangled and Expressive Portrait Animation via Explicit and Latent Motion Representations](https://arxiv.org/abs/2512.15524v1) | 2025-12-18 | 人像pose/expression纠缠→explicit/latent分责注入与progressive CFG→可控条件；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，肖像动画生成条件；R85 实际复核 |
| [EmoCaliber: Advancing Reliable Visual Emotion Comprehension via Confidence Verbalization and Calibration](https://arxiv.org/abs/2512.15528v1) | 2025-12-18 | subjective标签单真值→多解释confidence verbalization/calibration→置信目标定义；2+1+2=5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，置信表达和奖励；R85 实际复核 |
| [An Efficient and Effective Encoder Model for Vision and Language Tasks in the Remote Sensing Domain](https://arxiv.org/abs/2512.15531v1) | 2025-12-18 | 紧凑encoder-only与生成接口割裂→联合text生成/跨模态检索→小encoder可用边界；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R79实际POST |
| [GRAN-TED: Generating Robust, Aligned, and Nuanced Text Embedding for Diffusion Models](https://arxiv.org/abs/2512.15560v1) | 2025-12-18 | 每次重训generator评textencoder昂贵→统一adapter/text-only proxy/layer权重→评估代理条件；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，文本表征供生成消费；R92 实际复核 |
| [On the Effectiveness of Textual Prompting with Lightweight Fine-Tuning for SAM3 Remote Sensing Segmentation](https://arxiv.org/abs/2512.15564v1) | 2025-12-18 | SAM3 semantic/geometric输入混评→监督量/形状控制反侧→迁移对齐/边界失效；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，视觉提示与标注资格；R92 实际复核 |
| [MoonSeg3R: Monocular Online Zero-Shot Segment Anything in 3D with Reconstructive Foundation Priors](https://arxiv.org/abs/2512.15577v1) | 2025-12-18 | 单目无posed RGBD→query distill/index memory跨帧状态分布token→3D identity保持；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，多视图实例状态；R92 实际复核 |
| [Bolmo: Byteifying the Next Generation of Language Models](https://arxiv.org/abs/2512.15586v1) | 2025-12-18 | subword模型改byte重训贵→表达匹配exact distillation→tokenizer改造/压缩接口；2+2+2=6 | 深入完成 | 整合：`MODEL-DECODER-ONLY` [Ch18](../../../../books/part-02-model/18-decoder-only.md)，字节表示与decoder接口；R87 实际复核 |
| [Corrective Diffusion Language Models](https://arxiv.org/abs/2512.15596v1) | 2025-12-18 | denoise不自然会纠完整串→visible wrong token恢复/定位监督→纠错训练条件；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，可见内容的修订；R92 实际复核 |
| [You Never Know a Person, You Only Know Their Defenses: Detecting Levels of Psychological Defense Mechanisms in Supportive Conversations](https://arxiv.org/abs/2512.15601v1) | 2025-12-18 | 句级证据不等纵向心理机制→分层标注/NoDefense/NeedsMoreInformation→辅助标注评价边界；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，标注的筛选与核验；R96 实际复核 |
| [Autoregressive Language Models are Secretly Energy-Based Models: Insights into the Lookahead Capabilities of Next-Token Prediction](https://arxiv.org/abs/2512.15605v1) | 2025-12-18 | NTP被视为纯局部→function-space能量/softBellman与distill误差界→lookahead解释条件；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，AR与双向能量的桥接；R92 实际复核 |
| [Behavior Tokens Speak Louder: Disentangled Explainable Recommendation with Behavior Vocabulary](https://arxiv.org/abs/2512.15614v1) | 2025-12-18 | 非文本behavior不直接对齐LM→graph VQ macro/micro vocabulary→离散行为token接口；2+1+2=5 | 深入完成 | 整合：`MODEL-EMBEDDING` [Ch12](../../../../books/part-02-model/12-embedding.md)，多级行为码与语言读出；R96 实际复核 |
| [Evaluating Metrics for Safety with LLM-as-Judges](https://arxiv.org/abs/2512.15617v1) | 2025-12-18 | safety评分一致性混覆盖→rubric/softpenalty/concordance资格→多judge共同漏项；2+1+2=5 | 争议 | 暂缓：要素语义匹配、critical标注/共同遗漏及独立校准未闭；R73中心H |
| [OccSTeP: Benchmarking 4D Occupancy Spatio-Temporal Persistence](https://arxiv.org/abs/2512.15621v1) | 2025-12-18 | missing/noisy sensor混预测失败→ego补偿recurrent voxel与reactive/proactive分责→持久状态；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，持续状态的坐标更新；R96 实际复核 |
| [How Much is Too Much? Exploring LoRA Rank Trade-offs for Retaining Knowledge and Domain Robustness](https://arxiv.org/abs/2512.15634v1) | 2025-12-18 | 单rank经验缺适用界→rank sweep/in-out/spectral drift→保留-鲁棒取舍；2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，秩与保留取舍；R87 实际复核 |
| [VTCBench: Can Vision-Language Models Understand Long Context with Vision-Text Compression?](https://arxiv.org/abs/2512.15649v1) | 2025-12-18 | OCR解码误作长依赖理解→retrieval/reasoning/memory分层反侧→视觉文本压缩验收；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，文本视觉化的压缩人口；R92 实际复核 |
| [Characterizing Mamba's Selective Memory using Auto-Encoders](https://arxiv.org/abs/2512.15653v1) | 2025-12-18 | SSM只按长度测memory→hidden AE重建与低频/组织条件→选择性遗忘边界；2+1+2=5 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)，选择性状态的保留与读取；R87 实际复核 |
| [SoFlow: Solution Flow Models for One-Step Generative Modeling](https://arxiv.org/abs/2512.15657v1) | 2025-12-18 | 一步生成训练JVP昂贵→solution/velocity关系的FM+consistency→从头一步目标；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，有限步数与solution flow；R92 实际复核 |
| [PPSEBM: An Energy-Based Model with Progressive Parameter Selection for Continual Learning](https://arxiv.org/abs/2512.15658v1) | 2025-12-18 | task参数分配forgetting→EBM伪先验样本/渐进选择→continual参数保留；2+1+2=5 | 争议 | 暂缓：逐期EBM snapshot/未来任务可见性与base-prefix消费者契约，见§4 |
| [Stepwise Think-Critique: A Unified Framework for Robust and Interpretable LLM Reasoning](https://arxiv.org/abs/2512.15662v1) | 2025-12-18 | 事后自评弱credit→step-interleaved critique/reasoning consistency RL→内生检查条件；2+1+2=5 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，终局监督与批评片段；R96 实际复核 |
| [Explaining the Reasoning of Large Language Models Using Attribution Graphs](https://arxiv.org/abs/2512.15663v1) | 2025-12-18 | 只prompt→output归因丢生成间边→row-stochastic graph/路径边缘化→归因对象；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，归因图接口；R87 实际复核 |
| [Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers](https://arxiv.org/abs/2512.15674v1) | 2025-12-18 | 激活解释OOD受限→LatentQA数据多样性/OOD训练→解释器可读信息边界；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，解释与激活证据；R87 实际复核 |
| [Can LLMs Guide Their Own Exploration? Gradient-Guided Reinforcement Learning for LLM Reasoning](https://arxiv.org/abs/2512.15687v1) | 2025-12-18 | 梯度代理组内novelty加权的负奖励方向与Jacobian聚合条件；2+1+2=5 | 争议 | 暂缓：实际reward mapping与聚合Jacobian条件/实测未闭；R39中心H |
| [BashArena: A Control Setting for Highly Privileged AI Agents](https://arxiv.org/abs/2512.15688v1) | 2025-12-18 | 高权限agent监控盲区→privileged任务/sabotage与弱monitor FPR/漏检→control评估；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，执行前监测与结果验收；R96 实际复核 |
| [mimic-video: Video-Action Models for Generalizable Robot Control Beyond VLAs](https://arxiv.org/abs/2512.15692v1) | 2025-12-18 | language-action路线受限→video-plan latent/flow IDM→预训练dynamics和低层控制分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，视频先验与动作消费者；R96 实际复核 |
| [Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning](https://arxiv.org/abs/2512.15693v1) | 2025-12-18 | 二值video detector黑箱→human-visible artifact grounding训练/评价→解释证据；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，媒体证据定位与judge资格；R92 实际复核 |
| [VLIC: Vision-Language Models As Perceptual Judges for Human-Aligned Image Compression](https://arxiv.org/abs/2512.15701v1) | 2025-12-18 | perceptual loss与人偏好分离→VLM2AFC reward posttrain codec→评价/优化接口；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，压缩率与感知目标；R92 实际复核 |
| [Multi-View Foundation Models](https://arxiv.org/abs/2512.15708v1) | 2025-12-18 | 单图features跨视角不一致→intermediate3D-aware attention→不先构全3D表示的对齐；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，多视图适配与语义保留；R92 实际复核 |
| [Predictive Concept Decoders: Training Scalable End-to-End Interpretability Assistants](https://arxiv.org/abs/2512.15712v1) | 2025-12-18 | 人工解释难扩→activation→稀疏concept瓶颈→行为预测端到端训练；2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，表示身份与解释消费者；R87 实际复核 |
| [DiffusionVL: Translating Any Autoregressive Models into Diffusion Vision Language Models](https://arxiv.org/abs/2512.15713v1) | 2025-12-18 | ARVLM转diffusion语义/执行错配→block commit/KV与posttrain→长度/复用取舍；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，AR与遮蔽转换；Godel R71 |
| [Spatia: Video Generation with Updatable Spatial Memory](https://arxiv.org/abs/2512.15716v1) | 2025-12-18 | 视频长生成3D漂移→SLAM更新pointcloud持久memory/static-dynamic解耦→可更新状态；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，空间几何与历史参考；R96 实际复核 |
| [Penetration Testing of Agentic AI: A Comparative Security Analysis Across Models and Frameworks](https://arxiv.org/abs/2512.14860v1) | 2025-12-18 | 拒答/执行/幻觉服从分离，跨框架同attack反侧可修正拒答即防护判断；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)，R58具体论点通过 |
| [HERBench: A Benchmark for Multi-Evidence Integration in Video Question Answering](https://arxiv.org/abs/2512.14870v1) | 2025-12-18 | MRFS嵌套帧前缀/二分搜索的非单调与undefined人口影响最小信息解释；2+2+2=6 | 争议 | 暂缓：MRFS非单调搜索、undefined/偶然正确人口与证据需求资格未闭；R46中心H |
| [Entropy-Reservoir Bregman Projection: An Information-Geometric Unification of Model Collapse](https://arxiv.org/abs/2512.14879v1) | 2025-12-18 | 有限样本self-training支持收缩与外源entropy reservoir的定理/条件，可修正混synthetic data的稳定性解释；2+2+3=7 | 争议 | 暂缓：统一entropy/采样下界/收缩与训练几何中心，见§4 |
| [Task Matrices: Linear Maps for Cross-Model Finetuning Transfer](https://arxiv.org/abs/2512.14880v1) | 2025-12-18 | base→finetuned embedding线性map与跨层迁移/linearprobe对照，改变适配接口；2+1+2=5 | 深入完成 | 整合：`MODEL-EMBEDDING` [owner](../../../../books/part-02-model/12-embedding.md)，R53/R56实际POST |
| [Imitation Learning for Multi-turn LM Agents via On-policy Expert Corrections](https://arxiv.org/abs/2512.14895v1) | 2025-12-18 | student先rollout再expert续接，修正offpolicy imitation的状态覆盖/预算选择；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [owner](../../../../books/part-04-training-system/29-sft.md)，R54具体论点通过 |
| [Evaluating Code Reasoning Abilities of Large Language Models Under Real-World Settings](https://arxiv.org/abs/2512.14917v1) | 2025-12-18 | compound/custom类型静动态序列化与复杂度分层反侧，区分简单代码评测泛化；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，R68实际POST |
| [Multiscale Aggregated Hierarchical Attention (MAHA): A Game Theoretic and Optimization Driven Approach to Efficient Contextual Modeling in Large Language Models](https://arxiv.org/abs/2512.14925v1) | 2025-12-18 | 层级QK/V融合的优化目标、shape与固定scale二次复杂度反证；2+2+2=6 | 争议 | 暂缓：聚合目标/可行域、shape/复杂度与同配置性能身份未闭；R46中心H |
| [TalkVerse: Democratizing Minute-Long Audio-Driven Video Generation](https://arxiv.org/abs/2512.14938v1) | 2025-12-18 | 高压缩VAE/motion-frame滑窗与噪声注入dubbing，需分分钟生成状态/质量预算；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，R66实际POST |
| [Puzzle Curriculum GRPO for Vision-Centric Reasoning](https://arxiv.org/abs/2512.14944v1) | 2025-12-18 | selfsupervised puzzle/中难度加权与RAC反侧，修正flat group reward/推理答案一致性；2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，R66实际POST；评价集删除审计另见 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，同一材料家族 |
| [EVICPRESS: Joint KV-Cache Compression and Eviction for Efficient LLM Serving](https://arxiv.org/abs/2512.14946v1) | 2025-12-18 | 按context敏感度联合选择压缩/跨tier驱逐，utility→placement改变质量/TTFT取舍；2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` [owner](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，R57/R60实际POST |
| [Cross-Tokenizer Likelihood Scoring Algorithms for Language Model Distillation](https://arxiv.org/abs/2512.14954v1) | 2025-12-18 | BPE递归likelihood的subset精确/任意词表近似分责，改变跨tokenizer蒸馏与采样条件；2+2+3=7 | 深入完成 | 整合：`MODEL-TOKENIZER` [owner](../../../../books/part-02-model/11-tokenizer.md)，R33实际POST |
| [Prompt Repetition Improves Non-Reasoning LLMs](https://arxiv.org/abs/2512.14982v1) | 2025-12-18 | 重复输入而非输出reasoning的局部对照，可修正不增加output-token即无需额外prefill的假设；2+1+2=5 | 深入完成 | 整合：`AGENT-PROMPT` [owner](../../../../books/part-07-agent/74-prompt.md)，R33实际POST |
| [Imitation Game: Reproducing Deep Learning Bugs Leveraging an Intelligent Agent](https://arxiv.org/abs/2512.14990v1) | 2025-12-18 | learning-enhanced context/迭代生成验证是否有新增执行机制尚含糊，非直接因80%数字准入；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，R68实际POST |
| [DreamPRM-Code: Function-as-Step Process Reward Model with Label Correction for LLM Coding](https://arxiv.org/abs/2512.15000v1) | 2025-12-18 | function-as-step分解/用干净终局unit-test做bilevel中间标签纠正，改变PRM监督粒度；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [owner](../../../../books/part-04-training-system/31-rlhf.md)，R53/R56实际POST |
| [Dense Associative Memories with Analog Circuits](https://arxiv.org/abs/2512.15002v1) | 2025-12-18 | RC/crossbar/amp映射DenseAM能量动力学，constanttime与硬件面积/精度条件；2+2+2=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [owner](../../../../books/part-02-model/14-self-attention.md)，R55/R60实际POST |
| [Epistemic diversity across language models mitigates knowledge collapse](https://arxiv.org/abs/2512.15011v1) | 2025-12-18 | 固定总体data在多model间分割的selftraining十轮，diversity过高也损容量的反侧；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [owner](../../../../books/part-04-training-system/27-data.md)，R54具体论点通过 |
| [ISS Policy : Scalable Diffusion Policy with Implicit Scene Supervision](https://arxiv.org/abs/2512.15020v1) | 2025-12-18 | DiT动作预测辅以scene几何演化一致性监督，改变action训练信息接口；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [owner](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，R55/R60实际POST |
| [Beyond Accuracy: A Geometric Stability Analysis of Large Language Models in Chess Evaluation](https://arxiv.org/abs/2512.15033v1) | 2025-12-18 | 合法棋局变换及评分人口先于表示一致性/训练机理解释；2+1+2=5 | 争议 | 暂缓：pawnless仍需castling/EP/side资格；统一engine/表人口未闭；R46中心H |
| [Spectral Representation-based Reinforcement Learning](https://arxiv.org/abs/2512.15036v1) | 2025-12-18 | transition operator谱表示/latent或EB结构与POMDP条件，改变表征-规划接口；2+1+3=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，R66实际POST |
| [LADY: Linear Attention for Autonomous Driving Efficiency without Transformers](https://arxiv.org/abs/2512.15038v1) | 2025-12-18 | linear跨模态/跨时间交互与有界历史state，改变fusion内存/执行条件；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R68实际POST |
| [SGM: Safety Glasses for Multimodal Large Language Models via Neuron-Level Detoxification](https://arxiv.org/abs/2512.15052v1) | 2025-12-18 | whitebox expertise-weighted neuron软抑制与组合防御，不把无需参数更新当无状态/安全证明；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)，R58/R62实际POST |
| [The Semantic Illusion: Certified Limits of Embedding-Based Hallucination Detection in RAG Systems](https://arxiv.org/abs/2512.15068v1) | 2025-12-18 | conformal synthetic→real hallucination domain转移/FPR反侧，改变embedding detection验收；2+1+2=5 | 争议 | 暂缓：中心依赖与精确重开条件见§4，R59通过 |
| [An Exploratory Study of Bayesian Prompt Optimization for Test-Driven Code Generation with Large Language Models](https://arxiv.org/abs/2512.15076v1) | 2025-12-18 | 连续embedding GP搜索/auxLM回离散prompt，randomprojection与scaledprior，改变prompt-search预算；2+1+2=5 | 深入完成 | 整合：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)，R68实际POST |
| [Feature-Centric Unsupervised Node Representation Learning Without Homophily Assumption](https://arxiv.org/abs/2512.15112v1) | 2025-12-18 | 非homophilic图以feature cluster代理学习卷积使用度，改变表征混合强度；2+1+2=5 | 深入完成 | 整合：`MODEL-EMBEDDING` [owner](../../../../books/part-02-model/12-embedding.md)，R53/R56实际POST |
| [How Many Heads Make an SSM? A Unified Framework for Attention and State Space Models](https://arxiv.org/abs/2512.15115v1) | 2025-12-18 | 有限序长operator span/headcount等价与gradient衰减分责，修正attention/SSM表达混同；2+1+3=6 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION` [owner](../../../../books/part-02-model/15-multi-head-attention.md)，R55/R60实际POST |
| [An Efficient Gradient-Based Inference Attack for Federated Learning](https://arxiv.org/abs/2512.15143v1) | 2025-12-18 | 多轮末层gradient轨迹的member/attribute推断，修正单轮或未见private-data即安全；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)，R58/R62实际POST |
| [Distillation-Guided Structural Transfer for Continual Learning Beyond Sparse Distributed Memory](https://arxiv.org/abs/2512.15267v1) | 2025-12-18 | 高频激活TopK subnet内/输出蒸馏且无replay/tasklabel，改变稀疏保留/迁移接口；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，R68实际POST |
| [Generative Preprocessing for Image Compression with Pre-trained Diffusion Models](https://arxiv.org/abs/2512.15270v1) | 2025-12-18 | CiD一步蒸馏→attentionPEFT/codec-surrogate率感知loss，改变codec前输入而非修改codec；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R68实际POST |
| [Topological Metric for Unsupervised Embedding Quality Evaluation](https://arxiv.org/abs/2512.15285v1) | 2025-12-18 | persistent homology无标签proxy跨域对应下游，改变无标签model选择条件；2+1+2=5 | 深入完成 | 整合：`MODEL-EMBEDDING` [owner](../../../../books/part-02-model/12-embedding.md)，R53/R56实际POST |
| [Graph Contextual Reinforcement Learning for Efficient Directed Controller Synthesis](https://arxiv.org/abs/2512.15295v1) | 2025-12-18 | LTS探索history图而非当前features，4/5domain收益与高对称局部例外，检验历史表示有用条件；2+1+2=5 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)，R68实际POST |
| [Bits for Privacy: Evaluating Post-Training Quantization via Membership Inference](https://arxiv.org/abs/2512.15335v1) | 2025-12-18 | PTQ多bit与末层精度控制的MIA/utility联合反侧，不把低ASR当DP保证；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)，R58/R62实际POST |
| [Revisiting Task-Oriented Dataset Search in the Era of Large Language Models: Challenges, Benchmark, and Solution](https://arxiv.org/abs/2512.15363v1) | 2025-12-18 | task/entity解析与动态KG/hybridranking是否超既有pipeline组合不清，只补必要定义；2+1+2=5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，R68实际POST |
| [EUBRL: Epistemic Uncertainty Directed Bayesian Reinforcement Learning](https://arxiv.org/abs/2512.15405v1) | 2025-12-18 | epistemic引导逐步regret与expressive prior的MDP界，修正探索策略适用条件；2+1+3=6 | 深入完成 | 整合：`TRAIN-RLHF` [owner](../../../../books/part-04-training-system/31-rlhf.md)，R57/R60实际POST |
| [Nemotron-Math: Efficient Long-Context Distillation of Mathematical Reasoning from Multi-Mode Supervision](https://arxiv.org/abs/2512.15489v1) | 2025-12-18 | 多mode/TIR匹配问题控制与128K sequential buckets，改变监督mix/长训组织；2+2+2=6 | 深入完成 | 整合：`TRAIN-SFT` [owner](../../../../books/part-04-training-system/29-sft.md)，R57/R60实际POST |
| [How Smoothing is N-simplicial Attention?](https://arxiv.org/abs/2512.15600v1) | 2025-12-18 | 高阶interaction/RoPE/simplex选择与oversmoothing界，改变高阶路由解释；2+1+3=6 | 争议 | 暂缓：中心依赖与精确重开条件见§4，R59通过 |
| [End-to-End Training for Autoregressive Video Diffusion via Self-Resampling](https://arxiv.org/abs/2512.15702v1) | 2025-12-18 | self-resampled历史模拟误差/causal mask并行训练，history routing替额外teacher/discriminator；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，R66实际POST |
| [Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction](https://arxiv.org/abs/2512.14865v1) | 2025-12-18 | 合成单轮语音得分→自然repair/backtrack/非词义audio cue及长程一致性反侧→audio-native评估；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，固定对话历史与最后一轮测量；R103 实际复核 |
| [HERO: Hierarchical Traversable 3D Scene Graphs for Embodied Navigation Among Movable Obstacles](https://arxiv.org/abs/2512.15047v1) | 2025-12-18 | 静态可通行图→可操作障碍作为有条件通路→状态/动作支持下导航表示；2+1+2=5 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)，规划图的通路提案与操作资格；R103 实际复核 |
| [From Isolation to Entanglement: When Do Interpretability Methods Identify and Disentangle Known Concepts?](https://arxiv.org/abs/2512.15134v1) | 2025-12-18 | 单概念相关性好→控制概念相关/独立steering仍互相影响→解释器disentanglement验收；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，可读、可控与行为组合；Godel R76 |
| [Implementation and Analysis of Thermometer Encoding in DWN FPGA Accelerators](https://arxiv.org/abs/2512.15251v1) | 2025-12-18 | 只计LUT网络资源→显式thermometer encoder增加最高3.2倍LUT→AI加速器全执行图成本；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，专用逻辑的输入与整图成本；R103 实际复核 |
| [Expand and Prune: Maximizing Trajectory Diversity for Effective GRPO in Generative Models](https://arxiv.org/abs/2512.15347v1) | 2025-12-18 | 大group成本/均值reward聚簇→latent阶段OVF多步提前剪枝再扩初始池→采样/更新支持条件；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，改变候选支持的组内更新；R103 实际复核 |
| [GenAI-enabled Residual Motion Estimation for Energy-Efficient Semantic Video Communication](https://arxiv.org/abs/2512.15481v1) | 2025-12-18 | 语义视频编码分支选择及传输/生成成本口径反证；2+2+2=6 | 争议 | 暂缓：单位一致能量/完整时延、三支decoder/训练身份未闭；R45中心H |
| [Multi-Modal Semantic Communication](https://arxiv.org/abs/2512.15691v1) | 2025-12-18 | 无query的视觉显著性→text-image相关度驱动patch多分辨率/独立codec→任务与带宽接口；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，Edge split的逐请求分档；R103 实际复核 |
| [In Pursuit of Pixel Supervision for Visual Pre-training](https://arxiv.org/abs/2512.15715v1) | 2025-12-18 | pixel重建被视弱语义→更难MAE/架构与自curation在同规模对照latent自监督→监督表示选择；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，表示预训与下游消费者；R103 实际复核 |
| [Where is the Watermark? Interpretable Watermark Detection at the Block Level](https://arxiv.org/abs/2512.14994v1) | 2025-12-18 | 只有全图detector分数→blockwise DWT嵌入和局部检测map→裁剪鲁棒与语义篡改定位分责；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，图像局部检测与全局校准；R103 实际复核 |
| [Is Nano Banana Pro a Low-Level Vision All-Rounder? A Comprehensive Evaluation on 14 Tasks and 40 Datasets](https://arxiv.org/abs/2512.15110v1) | 2025-12-18 | 主观好图误作还原忠实→14任务reference指标与主观评价分离→生成式恢复的保真验收；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，恢复评测的参考资格；Godel R76 |
| [3DProxyImg: Controllable 3D-Aware Animation Synthesis from Single Image via 2D-3D Aligned Proxy Embedding](https://arxiv.org/abs/2512.15126v1) | 2025-12-18 | 完整3D成本与video可控性冲突→coarse3D/2D生成prior对齐proxy→控制和外观分责；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，运动载体与外观拟合；R103 实际复核 |
| [Robust and Calibrated Detection of Authentic Multimedia Content](https://arxiv.org/abs/2512.15182v1) | 2025-12-18 | posthoc真假分类高FPR/易evade→校准resynthesis支持高精低召回authentic证据→预算限定的authenticity判据；2+2+2=6 | 争议 | 暂缓：分数方向、独立阈值校准/置信与攻击最终图对应未闭；R81中心H |
| [Null-LoRA: Low-Rank Adaptation on Null Space](https://arxiv.org/abs/2512.15233v1) | 2025-12-18 | 全参数空间低rank适配→冻结部分低rank并将增量限nullspace→更新子空间/有效rank边界；2+1+2=5 | 争议 | 暂缓：slice/shape、数值nullspace阈值与实验更新实现未闭；R81中心H |
| [Towards Seamless Interaction: Causal Turn-Level Modeling of Interactive 3D Conversational Head Dynamics](https://arxiv.org/abs/2512.15340v1) | 2025-12-18 | 听说分开或全序列偷未来→turn-interleaved因果历史+diffusion head→双向会话生成状态；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，会话动作的条件时钟；R103 实际复核 |
| [CLIP-FTI: Fine-Grained Face Template Inversion via CLIP-Driven Attribute Conditioning](https://arxiv.org/abs/2512.15433v1) | 2025-12-18 | face template泄露后重建属性弱→CLIP额外属性条件和latent交互→身份/属性与跨模型隐私风险；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，生物特征模板保护；R103 实际复核 |
| [RUMPL: Ray-Based Transformers for Universal Multi-View 2D to 3D Human Pose Lifting](https://arxiv.org/abs/2512.15488v1) | 2025-12-18 | keypoint模型绑定camera/views→3D ray与fused-ray token→跨相机集合的表示资格；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，多视角关节表示；R103 实际复核 |
| [BLANKET: Anonymizing Faces in Infant Video Recordings](https://arxiv.org/abs/2512.15542v1) | 2025-12-18 | 去身份同时损表情/pose→随机兼容身份+跨帧swap/表达分责→隐私和下游效用联合验收；2+1+2=5 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，视频时序与残余身份；R103 实际复核 |
| [FlexAvatar: Learning Complete 3D Head Avatars with Partial Supervision](https://arxiv.org/abs/2512.15599v1) | 2025-12-18 | 单目driving/view纠缠→learned source bias-sink统一mono/multiview训练→数据来源身份/外推；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，头像来源与逐资产拟合；R103 实际复核 |
| [Qwen-Image-Layered: Towards Inherent Editability via Layer Decomposition](https://arxiv.org/abs/2512.15603v1) | 2025-12-18 | raster整体编辑纠缠→RGBA-VAE/variable-layer MMDiT与多阶段适配→多层可独立编辑表示；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，既有平面图像转可编辑层；Godel R101 |
| [IC-Effect: Precise and Efficient Video Effects Editing via In-Context Learning](https://arxiv.org/abs/2512.15635v1) | 2025-12-18 | 背景保持与少样本effect成本→clean-context/Effect-LoRA/时空稀疏token→condition与执行预算；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，视频编辑条件与适配阶段；R103 实际复核 |
| [Hard Labels In! Rethinking the Role of Hard Labels in Mitigating Local Semantic Drift](https://arxiv.org/abs/2512.15647v1) | 2025-12-18 | 少crop软标签漂移→hard-label中间校准+soft细粒监督→蒸馏标签与内容支持；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，教师/学生数据预算；R103 实际复核 |
| [Stylized Synthetic Augmentation further improves Corruption Robustness](https://arxiv.org/abs/2512.15675v1) | 2025-12-18 | FID改善被当训练数据好→synthetic+style损FID却改善corruption且组合有失效→数据proxy验收；2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，合成风格与下游效用；R103 实际复核 |
| [Gaussian Pixel Codec Avatars: A Hybrid Representation for Efficient Rendering](https://arxiv.org/abs/2512.15711v1) | 2025-12-18 | 纯mesh/纯Gaussian质量资源冲突→surface mesh/non-surface Gaussian在统一体渲染compositor→表示/执行分责；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，异质几何资产与消费；R103 实际复核 |
| [MECAD: A multi-expert architecture for continual anomaly detection](https://arxiv.org/abs/2512.15323v1) | 2025-12-18 | 冻结特征下按类别支持分配bank/只更新选中bank与replay；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，持续适配中的特征参照；R103 实际复核 |
| [EPSM: A Novel Metric to Evaluate the Safety of Environmental Perception in Autonomous Driving](https://arxiv.org/abs/2512.15195v1) | 2025-12-18 | 风险代理聚合的排序/归一/区间资格不能替传感器安全；2+1+2=5 | 争议 | 暂缓：排序/分母/少object、SI/bonus-penalty及与表一致实现未闭；R52中心H |
| [ADRS: Let the Barbarians In](https://ucbskyadrs.github.io/blog/let-the-barbarians-in-how-ai-can-accelerate-system/) | 2025-12-18 | 跨framework/模型与spec-verifier-feedback对照，拆候选晋级、噪声与可改面；2+2+2=6 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)，搜索控制与评价噪声；R87 实际复核 |
| [Agent Skills open standard](https://claude.com/resources/articles/skills) | 2025-12-18 | 跨host包格式、环境声明与实验工具支持分验，静态可携带不授runtime权限；1+2+2=5 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)，Skill可携带与宿主授权；R87 实际复核 |

## 4. 证据与知识整合

### [T5Gemma 2 官方 release](https://blog.google/innovation-and-ai/technology/developers-tools/t5gemma-2/)

官方 Blog JSON-LD `datePublished=2025-12-18T18:30:00+00:00`；`dateModified` 为 2026-03-19，当前文本并非不可变 2025 快照。release 时间只授本事件，不代授 arXiv first-public。

[精确 v1](https://arxiv.org/html/2512.14856v1) §2 已实际读：decoder query 来自自身输入 X，K/V 由拼接的 X 与 encoder H 经共享投影产生，attention logits 联合归一化；mask 同时管理 source 与 target 可见性。这不等价于分别运行两个 softmax 后加总。embedding 三处共享减少参数；仅在每六层 global self-attention 层保留 cross-attention 的实验反而质量下降，不能把减少模块推成无代价压缩。§3 的 UL2 配比、Gemma3 初始化、冻结视觉 encoder、pretraining 无蒸馏与轻量 post-training 已读，必要表格亦已完成。

Table1 架构消融是 Gemma2 初始化、400B tokens、PrefixLM+KD，最终 Gemma3/约2T/UL2 配方不能混写成同一对照。baseline47.8、tie47.7、merge47.5、global-only46.5，未披露 repeats/error bars，不作严格非劣性。Table4/5 的不同后训练、text-only/multimodal及 approximate DocVQA/InfoVQA 不能做单机制归因；pretraining reasoning 有型号均值反而下降。参数节约成立，但端到端推理收益的硬件、precision、batch、concurrency、SLO等 Not Disclosed，不由参数下降推通用加速。

原Ch18基线独立encoder/causal decoder/cross-attention接口合理，但不整项覆盖共享/联合归一化。root现已在唯一owner [MODEL-DECODER-ONLY Ch18](../../../../books/part-02-model/18-decoder-only.md) Encoder-decoder末段局部替换为两段，作者实际读当前50–52行及family末注：共同K/V投影/softmax、global-only反例及400B局部消融边界均保留。相邻Ch17/19交接未转移owner。Feynman非writer局部POST见[独立记录](../_sources/daily-20251219/INDEPENDENT_REVIEW.md)，本家族无Books待办；不授通用加速、全任务非劣性或日级完成。原[提案](../_sources/daily-20251219/BOOKS_T5GEMMA_PROPOSAL.md)保留为实际差额依据。

首批潜力及代表性负侧见 [准入记录](../_sources/daily-20251219/ADMISSION_CALIBRATION.md)，完整题摘处置见 [追加记录](../_sources/daily-20251219/ADMISSION_ADDITIONS.md)，原始边界与有限失败/逐条 artifact 判断见 [来源停止点](../_sources/daily-20251219/SOURCE_STOPS.md)。

### [Project Vend phase two](https://www.anthropic.com/research/project-vend-2)

本轮Dec18官方报告发布日通过，必要core/失败/脚注的精确有效层与本轮定点反侧见[Vend Source](../_sources/daily-20251219/SUP_VEND_SOURCE_20261015.md)。主管减少discount却增refund/store-credit是受限真实观察，揭示点名动作与总体目标不能同验；模型/tools/prompt同步迭代、人类采购批准与现场支持使盈利不能单归CEO。未核运行/复现。Ch82原共同错误句后新增联合核账段，费用/人工及单Agent退路近文；Newton7实际POST/root2/admin闭合，不重书。

### [GPT-5.2-Codex](https://openai.com/index/introducing-gpt-5-2-codex/)

本轮Dec18 release与22页addendum必要§3/4.2/Table4/5.1.2分责，见[Codex Source](../_sources/daily-20251219/SUP_CODEX_SOURCE_20261015.md)。rollout user model制造编辑冲突并正奖励不revert用户修改，区别静态prompt或policy自生prefix；分布/权重/预算Not Disclosed。跨代Table4不是移除干预消融，不授零丢数据；runtime sandbox/网络权限也不是该训练的因果结论。Ch31扩大覆盖段及原marker后新增此状态分支，失败时保实际版本/外部权限与协调退路；Newton8/root2/admin已闭合。

### [Pixel Seal](https://ai.meta.com/research/publications/pixel-seal-adversarial-only-training-for-invisible-image-and-video-watermarking/)

官方Dec18披露配[exact-v1](https://arxiv.org/html/2512.16874v1)必要§3/4/5.1–5.3/Table1–3，见[Meta§4/5](../_sources/daily-20251219/SUP_META_SOURCE_20261015.md)。先低分辨率加扰动再检测，与原分辨率插值/JND后加再缩小不是同一输入；分阶段训练仍保message loss，不把adversarial-only说成无恢复目标。感知代理非真实可见性，低MSE权重局部成功与短视频compression反退保留。未核artifact/复现，不采用2.2倍或全攻击防护。Ch72完整EmbTracker后新增一段，独立画质/误报校准费用及保守退路近文；Newton13/root4真实接纳释放，两本人注行政同步已保存。

### [Post-Hoc Watermarking](https://ai.meta.com/research/publications/how-good-is-post-hoc-watermarking-with-language-model-rephrasing/)

官方Dec18披露配[exact-v1](https://arxiv.org/html/2512.16904v1)§3/4.1–4.6，见[Meta§2/5](../_sources/daily-20251219/SUP_META_SOURCE_20261015.md)。生成与检测entropy可见条件/算力不同；文学长度选择与key/null校准限定检出，code应同时验pass@1及Passed人口TPR，失败重复程序强信号不等可用保护。大小模型/搜索/filter不统一支配，WaterMax反侧保留；未核artifact/复现。Ch72完整Gumbel后新增离线重写分支，不把检出签为所有权/完整功能；Newton14/root4接纳释放。

### [DistSeal](https://ai.meta.com/research/publications/learning-to-watermark-in-the-latent-space-of-generative-models/)

本日原AB仅授latent后处理及蒸馏到generator/decoder轮廓；[January2601.16140v1](https://arxiv.org/html/2601.16140v1)§4.1/4.2/5.1/Table1–2只作当前必要机制/反侧补证，作者/措辞差额与质量代理反退保留，不授Dec18完整recipe或20倍普适收益。当前Ch72完整可替换组件段真实承载两权重位置、decoder替换/后续适配遗忘、费用/非认证与签名退路，故已有覆盖；Newton11/root4实际通过，不写新段或改January原注。

### [Wellbeing](https://www.anthropic.com/news/protecting-well-being-of-users)

本日安全方法域与历史数字分开，[MISC§1](../_sources/daily-20251219/SUP_MISC_SOURCE_20261015.md)/Newton16已核。受控预填恢复不是从头自发行为，无system prompt与产品条件不同；全对话分母不能横比发生机会，内部realism filter没有随公开Petri恢复。当前70→91及原编辑年份矛盾不修造、不作2025精确比较。Ch66开篇四阶段与完整Prefill是Harness两段已承载条件证据与产品决策分责；已有覆盖，不改旧注/正文，未授临床效果或完整复现。

### [Seed1.8](https://seed.bytedance.com/en/blog/official-release-of-seed1-8-a-generalized-agentic-model)

原Dec18 Blog足以支持按问题选片段慢放/高密度再观察的轮廓，不披露trigger/训练算法；跨模型字幕/预算、best-of-five和token不等时延反侧保留，[MISC§4](../_sources/daily-20251219/SUP_MISC_SOURCE_20261015.md)/Newton17已核。Ch23视觉记忆局部的主动观察/读取动作两段真实承载时间窗/帧率/模态/密度/分辨率选择及重读/round-trip/遗漏成本和固定读取退路，已有覆盖。原card缺失不抹掉Blog窄机制，也不授权未披露配方或倍率，未核artifact/复现。

### [U18 Model Spec](https://openai.com/index/updating-model-spec-with-teen-protections/)

dated规范及原release必要definitions/U18/未知年龄保护默认与成人验证实际已核，[MISC§2](../_sources/daily-20251219/SUP_MISC_SOURCE_20261015.md)/Newton15通过5分/唯一owner/逐字PRE。规范版本、适用人口、资格不确定性和实际遵从不同；意图规则不证明age predictor准确、公平或训练实现，不补造under_18 API key。拟在Ch72完整主体段后补一自然段，隐私/误拒/维护费和保守默认/可信验证/人工退路近文；已按root5实际许可逐字保存一段及本人注，并真实self-read；保护已闭合水印8行，Newton19实际完整新增/两侧/本人注POST、root6实际读回接纳释放；本人注仅同步此既成事实，root已实际读回行政差额闭合，不重Source/PRE/POST。


### 2026-11-14 新增证据与采用边界

以下仅在启动完整§4之后追加，不修改其历史正文。新arXiv的日期采用精确v1、适用2025公告/发号规则与同DOI arxiv.content/findable/registered联合区间；整个可能区间均落Dec18BJT，不把registered改名为实际发布时间，亦不证全球首次。原件与逐项结果见[日期结果](../_sources/daily-20251219/REPAIR_DATES_20261114.json)、[新增日期](../_sources/daily-20251219/REPAIR_EXTRA_DATES_20261114.json)及Godel R2/R3/R15。

### [DEER](https://arxiv.org/abs/2512.15176v1)

实际exact-v1§3/Eq1–6/Alg1、§4/T1–5和必要训练/成本配置。两阶段训练增加单步proposal近prefix接受，470M对不同EAGLE容量、温度/KV条件不全相同；8×A100-80GB，precision、完整长度/并发/SLO与性能重复ND。最大32不是平均接受32，所有训练/draft/verify/状态费用仍计。Eq5–6要求校正后的prefix概率，Alg1拒绝后却继续同block；正文/项目伪码与尚未实现的公开repo未闭合重算/首拒截断到真实并行executor的交接。不宣布已证算法或代码错误，但不采用“无损与所报并行速度已在同路径证明”。保持6分/中心暂缓；重开需原算法澄清或一致proposal law、拒绝后处理与真实评价身份。Godel R5/R6核该具体依赖，不用一般speculation已有覆盖绕过。

### [LLMQ](https://arxiv.org/abs/2512.15306v1)

exact-v1§3–6/T1–6：host参数副本只在同optimizer revision复用；无peer使CPU staging成为实际拓扑条件。CE只搬运、SM仍归约，readiness/scratch/入队同步不能省。FP8主干GEMM与BF16其余路径混合，同14B四4090表4.3k→7.8k TPS、L40S9.5k→9.9k的有限差异不证明所有配置因果；各offload/microbatch分别选优。1.5B/10B–30B窄质量不证长期200B无损，未核实现复现。Ch36新增两完整段/本人注已R7实际POST；Ch39一般host状态放置owner不迁。

### [Dual-Density Reasoning](https://arxiv.org/abs/2512.15358v1)

exact-v1§4/5/T4–6及D必要配置：Qwen3-14B八任务、temp.7/input4096/output2048、100heldout/每任务选参。domain符号中间计算再展开，不是新tokenizer/内部思维忠实证书；95%信息保持只是目标。TokenSkip三任务更快，3run与5run统计口径张力保留；硬件/precision/batch/concurrency/SLO ND。分类、压缩、独立展开和调参费均计，token少不等总墙钟同比。Ch74补此双密度接口一段，R13实际POST。

### [CTkvr](https://arxiv.org/abs/2512.15550v1)

exact-v1§3/Alg1–2/§4/T2–5及C成本：last-C query建立top-Key倒排，当前query召回/去重/重排，FIFO更新；CPU大KV/精排与GPU局部Attention再merge。Llama3-8B/Yi9B、RULER/LongBench，A6000真实48G/限制24G、V10032G与56core Xeon/250GB；限制24G不是实测4090。128K Llama79.65→76.60为反侧，较大batch是容量交换；precision/输出长/在线SLO及独立CI ND。完整构建/更新/传输/merge均计，近似选区不等exact。Ch45新增一段R7实际POST。

### [DREX](https://arxiv.org/abs/2512.15705v1)

原v1 PDF§5–7必要域：未达阈值请求放logical buffer，ART按收益/时延阈值及每100step profile决定flush；copy-free索引与readonly vMemMap alias不是生成了真实缺层KV。CNN/DM2160、文章<2048/context4096，13/14B A100-80G及70B H200-141G绑定。BERTScore与尾RCT反退、§7.3压力文字张力不私修；零被迫退出不证置信正确/full-depth质量。索引/同步/等待/恢复和全质量回归均付费，未核current v2/实现复现。Ch46 DySCo后新增跨轮等待接口一段，R13实际POST。

### [SigMA](https://arxiv.org/abs/2512.15088v1)

exact-v1§3/4.1–4.2/T1–3：conv+time/原值增强，前半与完整两条lifted路径计算有限阶有序迭代积分特征，再按阶进head/MLP。3000train/1000test模拟、长100–1500、三run、epoch150/batch60/lr1e-4，GPU型号/precision ND。更高阶/密子路径不单调改善且增特征/训练费，有限截断不继承全signature无损性质，不采金融/电池或LLM通用优势。Ch14改变匹配表示补一段，R13实际POST。

### [FAME](https://arxiv.org/abs/2512.15235v1)

exact-v1§3–5/T2–4及§7：每语200不同新身份、entity互斥与同实体fact拆分两种population，full-facts Original/retain-only Gold区分。Llama3.2-1/3B原训练5/10epoch、unlearn1epoch/lr2e-5/batch4/accum4，硬件/precision ND。GA毁retain或3B弱更新、PO拒答仍有成员信号；不同语言不同实体不是同一事实跨语迁移实验。生成/训练/删除/Gold及独立恢复诊断均计，不把MIA低或不答签真实擦除。Ch66新增对象切分一段，R13实际POST。

### [MCP-SafetyBench](https://arxiv.org/abs/2512.15163v1)

exact-v1§3–4/T3–4及A三来源定义：245任务/一项一种攻击，13模型ReAct/temp1/maxout2048/max20turn/call60s/三次；分别验同trace的用户任务和攻击目标。host构造权限不等任意远端server可改host；domain/horizon相关不证单因果，SafetyPrompt总体39.88→38.65不显著且type可退。硬件/precision/完整生产SLO ND，全部工具/rollout/judge费保。Ch72已有正文实际承载双任务/attack trace、原始及条件人口、clean四格与外部授权，R10核具体NC，无新写入/虚构POST。

### [Quantifying Return on Security Controls in LLM Systems](https://arxiv.org/abs/2512.15081v1)

exact-v1 III-B–E/IV/TI–III/V：DeepSeek-R1-Distill-Qwen1.5B/FP16、10万合成PII与五类probe；ABAC阻检索、Presidio改context、NeMo过滤输出为分别单control，不是叠加实验。逐类trial人口不同，fallback可绕过redaction，某攻击类型反退；Laplace概率、假设损失/3万美元control费与1万次MonteCarlo不构成真实攻击到达率、独立新增trial或年度节省。正常效用、全时延/生产SLO未披，保全部制备/过滤/正常及有害回归费，未核代码/复现。Ch72在semantic-binding后补控制作用点→条件人口→显式损失模型接口，R29实际POST，不签组合防御充分。

### [VLA-AN: An Efficient and Onboard Vision-Language-Action Framework for Aerial Navigation in Complex Environments](https://arxiv.org/abs/2512.15258v1)

exact-v1§3.1–3.5/4.1–4.3/T1–3：VLM提3Dwaypoint/yaw，depth局部surface anchors/排斥修正后重分时、重建轨迹交controller；高层异步更新与前一轨迹执行分责。OrinNX16GB/30W、AWQ文本秒/token和2–3Hz不是同一闭环测量；没有depth误差、漏障碍、动态物体、安全裕度与无可行解的完整包络，整体任务成功不证无碰撞。全部训练、观测、CPU/GPU流水/重建及独立控制回归计费，未核flight/实现。Ch26 waypoint开篇后补该消费者链，R29实际POST；几何/延迟不合回重观测与可信controller停止。

### [Leveraging Foundational Models and Simple Fusion for Multi-modal Physiological Signal Analysis](https://arxiv.org/abs/2512.15250v1)

exact-v1§2/Eq1–9/§3/T1及A–C：ECG另88,253条12lead/双A100预训练，局部patch与整channel的mask并集、masked/unmasked与patch/channel目标分责；同架构encoder不证跨模态对齐。23subject下游、subject-independent3:1:1、10epoch/b8/Adam1e-3，channel均值后拼接，部分分类指标不最优；无单mask、真实缺lead或等额外预训预算控制，低MSE不授全部信息恢复/临床能力。precision/全训练墙钟/seedCI未披，全部预处理/两encoder预训/适配与缺失/消费者回归付费，未核代码。Ch23独立重构后补同模态缺失训练与最终融合的责任差额，R29实际POST。

### [Well Begun, Half Done: Reinforcement Learning with Prefix Optimization for LLM Reasoning](https://arxiv.org/abs/2512.15274v1)

exact-v1§3/4及关键prefix/group控制的必要层见[canonical§14–15](../_sources/daily-20251219/REPAIR_20261114.md)。固定前缀后额外采多个continuation，按其聚合结果训练prefix，而非全token均匀广播同一终局advantage；masked loss仍可经共享参数改变后续行为，不是后缀已冻结。保额外8条原轨迹、重复未来采样/验证、全长归一与调度成本，不将后续成功率当真实因果credit或无偏value。局部质量/费用与模型/长度条件不外推生产SLO，未核训练复现。Ch33 uniform-broadcast段后补prefix训练接口，R23实际POST。

### [Prompt Repetition Improves Non-Reasoning LLMs](https://arxiv.org/abs/2512.14982v1)

exact-v1§1/2/4、A.2–A.3：完整query重复与等长period padding、问题/选项顺序控制；七模型Feb–Mar2025 API、七任务和两custom。非reasoning的47/70是McNemar p<.1，非47独立训练；reasoning为5胜/1负/22中性。支持输入重读的受限位置条件，不证明内部双向表示；Anthropic长prompt/三份重复可增时延。硬件/precision/并发/完整费用CI未披，输出不增不免prefill/KV/输入费，只保第二份KV为未来工作。Ch74输入条件段后补同调用重读分支，R33实际POST，质量/预算不合保单份query。

### [Towards Proactive Personalization through Profile Customization for Individual Users in Dialogues](https://arxiv.org/abs/2512.15302v1)

exact-v1§3.1–3.5/Eq1–5/§4/5/T2–3/C.3–C.4：用逐turn参考训练profile/personality producer，并对缺信息另学主动问询；派生画像/judge不是用户事实或授权。Qwen3-4B/4×H200141G，GRPO b32/G6/in2048/out512与SFT/DPO预算不同；9:1对话切分、3Knoise/十turn和有限人审，不证独立用户/长期持出。precision/总墙钟/训练CI未披，所有标签/训练/问询和独立真实用户回归付费，未核运行。Ch77 tri-granularity之后补producer与问询接口，R33实际POST；冲突时冻结派生画像、回原interaction/明确询问。

### [CangLing-KnowFlow: A Unified Knowledge-and-Flow-fused Agent for Comprehensive Remote Sensing Applications](https://arxiv.org/abs/2512.15231v1)

exact-v1§3.1–3.4/Alg1/4.2–4.3/5.1/5.3/T3：执行中暂停依赖下游、改DAG，验证成功后提template，终态失败抽Pattern–Action；同源KnowFlow/ThinkGeo专家流程参与制备，条件ArgAcc/三个均值不代全程成功。LLM诊断非根因、DAG非安全/可执行证明，长期顺序/迁移和完整费用控制未闭；硬件/precision/全墙钟未披。全部流程制备/修复/重试/质量核验与新任务回归付费，不采遥感科学成果或无限改善。Ch81 FlowMind后补修复产物的分责，R33实际POST，不让历史template批准新runtime权限。

### [RFKG-CoT: Relation-Driven Adaptive Hop-count Selection and Few-Shot Path Guidance for Knowledge-Aware QA](https://arxiv.org/abs/2512.15219v1)

exact-v1 GraphReasoning Eq1–12/Alg1、PathGeneration Alg2、四dataset/T1–4：先算T层relation激活历史再选H输出分数，为候选各取一条路径作固定示例；H小不省已经完成的T层GNN。gold entity/图监督、RAdam60epoch/BERT，API默认revision未锁，answerable子人口不代全test，示例数E>3可反退。硬件/precision/全墙钟未披，path可读不证自然语言全部约束、KG完整或真实因果，未核代码/运行。Ch76原生KG计划后补depth/path消费者接口，R33实际POST；全部训练/路径枚举/示例prefill与支持核验付费，缺边时回显式检索/Unknown。

### [Cross-Tokenizer Likelihood Scoring Algorithms for Language Model Distillation](https://arxiv.org/abs/2512.14954v1)

exact-v1§2–4/Eq1–15、B/C/C.1、D Eq37与§6/T1–3深入：同alphabet/独立EOS、仅canonical编码的模型支集和merge-prefix子词表为显式条件。目标prefix是重新编码后的事件，不能直接乘原canonical概率；relative cover求和/逐merge加减递归有限终止仍可指数分支。一般case有限beam至whitespace/EOS为近似，约6beam/最大平均长10/单查询token约.5s不等常数总费。GSM8K7500离线/QwenMath7B→Gemma2-2B/b64/lr5e-6，PKL留other mass；trim151643→16/32/64k另有Alpaca/GSM训练，代码任务反退。memory表BF16，硬件/全墙钟/独立CI未披，未核实现。Ch11原projection段后补事件空间与精确/近似边界两段，R33实际POST；全teacher/cover/beam/学生适配付费，不授所有LM无损迁移。

### [Beyond Fast and Slow: Cognitive-Inspired Elastic Reasoning for Large Language Models](https://arxiv.org/abs/2512.15089v1)

exact-v1§3–4的层级routing/reward与必要实验域已R16/R29独核：7B router兼L1，L2 Qwen2.5-32B/L3 QwQ32B/L4工具；8×A800/PyTorch2.6/三seed21/26/42、max8192/LoRA16/G12。工具结果仍经LLM处理非原始receipt。奖励依赖的Lmin目标/构造和同表实验身份未闭，已给dataset/通用项目不代该函数；保有限routing观察/5分，不签可执行reward或质量成本因果。Books暂缓，定点重开只需该标签协议/同表身份，不索所有版本或用一般router覆盖替代；全部造数/路由/工具与回归费用保。

### [Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning](https://arxiv.org/abs/2512.15146v1)

exact-v1§3–4/Eq4/7与实验的必要域已R16/R29独核：top-k负平均logp与正权重相乘，按原式p=.6会比.9得更大C，与文本高confidence方向冲突；同64池bootstrap、consensus q非真值，pass@1由多样本估计非pass@16。QwenMath温度1/其他.6、max3072/Adam5e-7，Llama MATH500反退。当前官方repo具名2026 head只作定点实现信号，不能回填v1；logprobs-k/无效答案过滤后的confidence对齐仍需一致。保5分/subgroup局部观察，不采用中心recipe/Books；重开需与原实验一致的方向、k与有效答案消费者，全部TTT/采样/回归计费。

### [The Semantic Architect: How FEAML Bridges Structured Data and LLMs for Multi-Label Tasks](https://arxiv.org/abs/2512.15082v1)

exact-v1方法/Eq1–2和消融/实验必要域已R18/R29独核：metadata及label共现提供feature生成信息，但joint已除n、conditional再除count留下1/n缩放，不能静默写成正规P(j|i)。静态检查→exec不证安全隔离，生成示例label可见与折内选择/CV资格未闭；七单label数据的合成辅助label不等自然multilabel验证。T1/T3部分反退，硬件/precision/CV预算/CI/全时耗未披。保5分和有限观察，暂缓Books中心，重开只同版归一与label/生成/选择/CV隔离协议；全生成/执行/选择与独立回归费用保，通用feature-engineering覆盖不替中心解决。

### [Photorealistic Phantom Roads in Real Scenes: Disentangling 3D Hallucinations from Physical Geometry](https://arxiv.org/abs/2512.15423v1)

exact-v1几何定义/评价和修正域已R25/R29独核：透视平面的metric-depth Laplacian不一般为零，inverse-depth/disparity线性需具体投影条件。468原图与1872crop的split未明确原图级隔离，teacher环拟合/gate不是crop几何真值；finetune一域较好而NYU有63对90退步，不能当通用修复。保5分/有限评价观察，不采用中心recipe/Books，重开需depth/disparity定义、投影假设、原图持出与目标消费者，所有teacher/修正训练/几何核验与域外回归计费，不据此宣整篇伪造或用一般几何已有覆盖绕过。

### [Entropy-Reservoir Bregman Projection: An Information-Geometric Unification of Model Collapse](https://arxiv.org/abs/2512.14879v1)

exact-v1§3–4/Eq1–6、§6–7、A.2–A.5必要证明、F.1–F.4/G.1–G.3已R31深入独核，保7分。有限iid经验分布→正权重外源reservoir→统一误差界的Bregman投影不由tool/HITL名称自动实现。按原印式推理：S_F定义对negative Shannon为H−1不是H，边缘无全局LF=1；A.2恒等式对quadratic反例符号相反；A.3由方差上界推正Bregman期望下界无效；单侧递推不蕴含绝对收缩，forwardMLE/reverseKL/参数MSE及dual坐标不能自动等价。这是对所列证明的核查，不冒作者已认错或实验伪造。

F.1冻结distilgpt2输出接回prompt，10 independent trials×20轮/top-p.95/topk50/max75，不是参数自训；F.2为50轮各一epoch/AdamW5e-5/七prefix，greedy对topk20/.7、realmix0/.1，T8只iteration9 mean±std；F.3 MNIST60代/mix.2/T9也有std，后两独立run数不从首实验补造。SAC DoubleWell1万step的temperature不证明empirical+uniform target等式；ngram/class entropy不直接验统一几何定理。硬件/precision/完整预算墙钟未披，全外源/预训/每代训练采样与回归费保。Books中心暂缓，重开需一致entropy/域常数、采样与continuity/收缩lemma及实际训练几何的可靠修正；不签所有反思必塌或工具保证稳定。

### [The Moralization Corpus: Frame-Based Annotation and Analysis of Moralizing Speech Acts across Diverse Text Genres](https://arxiv.org/abs/2512.15248v1)

exact-v1标注/五模型七prompt对照已R18必要独核：当前实际只有German标注、双annot kappa.71、positive278另加test；详细定义相对较稳不等所有任务定义式prompt最优。严格span边界、150解释子集内73共识positive×15的Likert4.27/kappa.63不代完整人口正确性或解释忠实，其他语言仍是计划；全标注/提示/解释与独立误漏检费用保。Ch74现有Instruction/Examples实际说明数量/排序非单调、短label定义邻接schema组织判断及解释非真实因果，真正承载该有限反侧。R37具体已有覆盖通过，无新写入/虚构POST。

### [PPSEBM: An Energy-Based Model with Progressive Parameter Selection for Continual Learning](https://arxiv.org/abs/2512.15658v1)

exact-v1 III-A–C/Eq1–9/Alg1及IV/T V–VII必要域已R36独核：28M latent EBM短Langevin生成旧QA，再把各task所选prefix与冻结旧rows串接。正文逐期回放与Alg1先训练完M任务的时间关系、各阶段EBM snapshot/未来任务可见性和base/prefix训练/推理选择契约未闭，不能补成在线无泄漏或全模型不遗忘。三task六order等std主要order非独立seed；不同backbone、topk及损失预算不全matched，Quadro48G、三task EBM17min/主19h/采样<1min非全任务成本。全部EBM/缓存/生成/主训练和增长prefix费用保，未核代码/复现。保5分与有限观察，Books中心暂缓；只依明确阶段数据/snapshot和消费者契约定点重开，不以通用replay覆盖绕过。

### [Uni-Parser Technical Report](https://arxiv.org/abs/2512.15098v1)

exact-v1方法/评价必要层见[本日完整拟稿与证据](../_sources/daily-20251219/REPAIR_20261114.md#26-第二批余五项完整books-pre)。以caption/title关联组为单元、placeholder保留区域身份，再由任务专家回填并组装；这比已有PaddleOCR-VL的布局/读序→区域读取增加回填载荷责任。错组、漏区和专家接口失配仍须回原页验证，fastmode与机器人口的不同人口不合并；完整解析/检测/专家/组装费保留，未核实现或复现。原6分不变，深入仅此gap与相邻交接；已整合唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R38完整PRE、真实SAVE/磁盘自读后R40 actualPOST通过。

### [EagleVision: A Dual-Stage Framework with BEV-grounding-based Chain-of-Thought for Spatial Intelligence](https://arxiv.org/abs/2512.15160v1)

exact-v1必要方法/评价及反侧见[本日§26](../_sources/daily-20251219/REPAIR_20261114.md#26-第二批余五项完整books-pre)。BEV/估计pose先作query，选最近已存在的真实frame供再次读取，不生成新视角，也不把SLAM/pose距离当所需证据保证。现active crop已说明proposal非充分证据，本次补“查询坐标→真实帧回读”的交接；pose共同偏差、检索/编码/多轮读取与独立原帧核验费不能删除。原5分，必要层充分后仅gap深入；唯一Ch23整合，经R38 PRE/真实写入自读/R40 actualPOST，未核代码或真实导航。

### [No More Hidden Pitfalls? Exposing Smart Contract Bad Practices with LLM-Powered Hybrid Analysis](https://arxiv.org/abs/2512.15179v1)

exact-v1函数/callee≤3切片、ada0021536/cos.9、三Stepback与反馈机制，DAppSCAN/SmartBugs/SolQuality评价见[本日§26](../_sources/daily-20251219/REPAIR_20261114.md#26-第二批余五项完整books-pre)。RESCUE已有双载荷与依赖slice，本次新差额是pattern库接收判定反馈后更新；派生库可能被误判污染，bad practice非可利用漏洞，50Kmutant不证明未知漏洞recall。Eq6均值不改名动态权重，4070Ti主机不冒70B本地部署，阈值/检索/多次模型与独立验证全费保留。原5分，已在唯一`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)整合；R38完整PRE、实际SAVE/自读、R40实际POST通过，未核实现或认证安全代码。

### [Assessing the Visual Enumeration Abilities of Specialized Counting Architectures and Vision-Language Models](https://arxiv.org/abs/2512.15254v1)

exact-v1必要对照与计数结果见[本日§26](../_sources/daily-20251219/REPAIR_20261114.md#26-第二批余五项完整books-pre)。已有CoT4Det先class/count后boxes；本篇反向把location/label表交给count消费者，中间表错误、漏物或解析失败均会传递。MAE与exact不同，专用阈值/模型支持未全matched，不能宣所有VLM受益或复杂场景通用计数；表生成/解码、阈值选择与独立对象核验费保留。原5分，仅接口gap深入，唯一Ch23整合；R38完整PRE/实际写入自读/R40 actualPOST通过，未核代码/像素或复现。

### [Bounty Hunter: Autonomous, Comprehensive Emulation of Multi-Faceted Adversaries](https://arxiv.org/abs/2512.15275v1)

exact-v1 symbolic Caldera planner/实验必要层见[本日§26](../_sources/daily-20251219/REPAIR_20261114.md#26-第二批余五项完整books-pre)。knowledge preconditions先筛eligible action，再按人工权重随机选择并回写postconditions，逻辑外顺序由lock控制；不是LLM策略学习，也不把权重当成功概率。1000次两路径设置999unique/15.58对628/5.16仅受控agenda；通信执行占>80%、约12.5min与1700action选择约15s不能合成端到端选择加速。i7-9850H/16GB VM、防护部分禁用/动作未公开、路径多样性反退和全环境/通信执行/独立安全回归费保留。原6分，唯一`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)新增条件/知识/lock三状态责任，经R38 PRE、实际SAVE/自读和R40 actualPOST通过，不授无授权行动或真实安全。

### [HERBench: A Benchmark for Multi-Evidence Integration in Video Question Answering](https://arxiv.org/abs/2512.14870v1)

exact-v1§3–5/7–8必要域与R46独核见[本日§29](../_sources/daily-20251219/REPAIR_20261114.md#29-新36两项真实反证域source)。336视频/26806MCQ经tracker/cards/events构造，四blind模型过滤与专家分层15%不是每题都已证明至少三帧不可替；前四大模型只10%子集、其余全池，16uniform帧不能保证关键证据到齐。MRFS只沿固定selector top-k前缀找成功，原adaptive bisection未证明答对随k单调；较少帧答对、满16错可被置undefined，均5.49不认证固有最小信息量。oracle-only LOO对自选字母概率作正delta归一，删帧也改位置、全非正分母未闭，不证明唯一attention根因。保原6分和有限selector比较，不采用最小必要信息/全shortcut关闭保证；硬件precision/完整decode/独立CI未披，追踪/人审、多k和LOO全费。R46中心暂缓通过，重开仅原搜索/非单调、undefined/偶然正确人口和证据需求资格，未核视频/代码或复现。

### [Beyond Accuracy: A Geometric Stability Analysis of Large Language Models in Chess Evaluation](https://arxiv.org/abs/2512.15033v1)

exact-v1§4–6及适用FIDE2023 Article3.7/3.8见[本日§30](../_sources/daily-20251219/REPAIR_20261114.md#30-新36三必要source与两具名中心h提案)，R46实际独核。原4.2已写pawnless，但仍需无castling等完整state资格；颜色只换棋子/side通常改变pawn规则，mirror保原EP square也不一般同构。90度四变换与结果180度人口未对应，oneply选engine差≥100cp却按“不应变”解释，不能把真实价值变化当模型不一致；depth10/20、FEN/PGN完整state与lossyNL亦须分。77k原局面不等每种表的人口，WSL/CoreUltra/15GB只是audit/engine宿主，不冒API模型硬件，decode/精度/重复CI和全费未齐；内部gradient/augmentation/RLHF解释无相应干预证据。保5分与先核合法状态的有限观察，中心暂缓；重开合法变换/完整state、统一engine/search、人口与逐例原件，不只改旋转名称。未跑棋引擎/代码或复现。

### [Multiscale Aggregated Hierarchical Attention (MAHA): A Game Theoretic and Optimization Driven Approach to Efficient Contextual Modeling in Large Language Models](https://arxiv.org/abs/2512.14925v1)

exact-v1 PDF12页中完整p5–7已实际视觉读，§6.2限制补文，R46独核见[本日§30](../_sources/daily-20251219/REPAIR_20261114.md#30-新36三必要source与两具名中心h提案)。层级QK/共享V、down-up融合有设计线索，但Eq7仅混合与simplex约束，无优化目标/λ，非负和1上L1恒定；Eq8未定义实际payoff/solver。Eq9含n0=n的n²项，Eq10固定r的n²/(r²−1)仍二次，不支持图中线性承诺；gate不同长度的shape未闭。12层768/12head、512/4096、b32/16/lr5e-5/warm10k下，原表20.5seq/s低MHA42，正文又71；15.2→2.5GB不等56%，外引baseline非同本地配置。GPU型号/precision/完整训练step/独立CI/全时费未披，conv/down-up/优化及真实任务回归全费。保6分，中心暂缓；重开真实目标/可行域、shape/复杂度与同配置结果身份，不默改成另一种线性attention。未核实现或复现。

### [Can LLMs Guide Their Own Exploration? Gradient-Guided Reinforcement Learning for LLM Reasoning](https://arxiv.org/abs/2512.15687v1)

exact-v1§2–4/Eq1–14与A必要原件经Godel R39实读，[本日§31](../_sources/daily-20251219/REPAIR_20261114.md#31-恢复重载r3945消费与两项必要source)接纳中心H。末层softmax残差经LMhead形成trajectory代理、组内平方cos novelty调reward，不等全参数真实梯度几何。原rtilde=r(1+λrν)，r=-1时变-1+λν，与高novelty应增强负惩罚方向相反；practical mapping未消除该矛盾。ΣJtφt不能一般提为JΣφt，不同trajectory线性映射也不保角，代理的负cos/平方cos不认证正交或真实更新。Qwen3Base1.7/4B、8k/12k、b16/G16/KL.001/lr5e-7的有限任务结果并非全优，HWprecision/全数据费/独立训练CI未齐。保5分与有限观察，完整reward/梯度保证不入Books；重开实际mapping及聚合Jacobian条件/相应实测，不索全版本。全部rollout、全词表feature、组pair和训练验证费保，未核代码或复现。

### [GenAI-enabled Residual Motion Estimation for Energy-Efficient Semantic Video Communication](https://arxiv.org/abs/2512.15481v1)

exact-v1 IV–VI/Eq6–28与TII经Godel R45必要审阅，writer接纳中心暂缓。128²灰度motion等五proxy选ResNet50/Farneback/ViViT，传shift+residual、旧重建递归解码，按阈值触发LCM或skip；阈值不证明语义保留，color/448与428宽口径及训练身份未闭。Vimeo90K/Colab、10RB×2MHz/1W、80bit token/30fps与丢包/HARQ是仿真假设；N0按W/Hz却缺带宽等单位关系不齐，纳焦energy不能当真实系统功耗。延迟只传输项且按packet除，不含feature/LCM；主动skip与丢包混PDR，dBPSNR百分比也非线性保真益。0.12/.02GB与110/40MB不一，其他codec能更省，不能“所有最优”。保6分及选择接口线索，完整节能/实时codec中心不入Books；重开单位一致能量/完整时延、三支decoder/训练与有界质量全费原件。HWprecision/N/独立CI/全墙钟ND，未核代码或运行。

### [EPSM: A Novel Metric to Evaluate the Safety of Environmental Perception in Autonomous Driving](https://arxiv.org/abs/2512.15195v1)

exact-v1 III–V/Eq11–20/TII–III经Godel R52必要安全域实核。GT轨迹/属性/车道供TTC与severity、powermean及task-interdependence，不是部署已校准事故概率/ASIL证明。Eq18重权排序与worst-case说明不一致，少于两object/criticality全零未给分母约定；Eq20未定义SI，bonus文字与Sp0不变等条件未对齐，不能自然猜SI=Sp后签score区间。DeepAccident690中仅159事故场景4995frame具完整metadata，GT lane+Gaussian.05与概率sensor错误是统计仿真，不是多detector实测；F1 .974/EPSM .552只说明该构造两指标不同，不证明真实安全等级。保5分，writer接受完整聚合配方/等级资格中心暂缓；重开排序/分母/少object、SI/bonus-penalty及与表一致实现/澄清。场景/帧std非独立CI，HWprecision/重复/真实耗时ND，全GT、仿真择参和闭环安全回归费保，未核代码或真实车。

### [Task Matrices: Linear Maps for Cross-Model Finetuning Transfer](https://arxiv.org/abs/2512.14880v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，以base→finetuned线性map消费旧classifier，属于表示读出而非无训练迁移；teacher配对/分类头与矩阵仍有制备费，不能由线性对齐批准全部FT能力。 原评分不变，仅具体长期gap深入；唯一`MODEL-EMBEDDING` [owner](../../../../books/part-02-model/12-embedding.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R53/R56实际磁盘POST通过；未核代码或复现。

### [Feature-Centric Unsupervised Node Representation Learning Without Homophily Assumption](https://arxiv.org/abs/2512.15112v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，按feature-cluster目标学习raw/一跳/二跳混合，与固定homophily传播分责；label validation、大图替换算法、未闭印式与全部传播/择参费保留，不认证无标签完整recipe。 原评分不变，仅具体长期gap深入；唯一`MODEL-EMBEDDING` [owner](../../../../books/part-02-model/12-embedding.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R53/R56实际磁盘POST通过；未核代码或复现。

### [Topological Metric for Unsupervised Embedding Quality Evaluation](https://arxiv.org/abs/2512.15285v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，persistence寿命除直径仅去统一尺度单位，仍依样本/距离/抽样及退化约定；H0条件渐近和绝对相关不授任务质量普律，全pair/重采样费保。 原评分不变，仅具体长期gap深入；唯一`MODEL-EMBEDDING` [owner](../../../../books/part-02-model/12-embedding.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R53/R56实际磁盘POST通过；未核代码或复现。

### [DreamPRM-Code: Function-as-Step Process Reward Model with Label Correction for LLM Coding](https://arxiv.org/abs/2512.15000v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，函数step软标签受终局unit-test经单次展开meta更新约束，不把测试通过当每步真值；四候选选优非单次能力，污染、持出程序和全生成/meta费单独保。 原评分不变，仅具体长期gap深入；唯一`TRAIN-RLHF` [owner](../../../../books/part-04-training-system/31-rlhf.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R53/R56实际磁盘POST通过；未核代码或复现。

### [How Many Heads Make an SSM? A Unified Framework for Attention and State Space Models](https://arxiv.org/abs/2512.15115v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，固定位置/自由value的单层operator-span维数约束head数，非单矩阵rank；足够feature宽度可随序长增长，不授一般SSM/Transformer强弱、Jacobian重构或普遍梯度保证。 原评分不变，仅具体长期gap深入；唯一`MODEL-MULTI-HEAD-ATTENTION` [owner](../../../../books/part-02-model/15-multi-head-attention.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R55/R60实际磁盘POST通过；未核代码或复现。

### [Dense Associative Memories with Analog Circuits](https://arxiv.org/abs/2512.15002v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，同非负conductance双向共享与context重编程是物理消费者差额，非一般独立QKV的无损转换；SPICE/JAX不当制成芯片，纳秒估算、线容/收敛/面积及全部编程ADC费保留。 原评分不变，仅具体长期gap深入；唯一`MODEL-SELF-ATTENTION` [owner](../../../../books/part-02-model/14-self-attention.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R55/R60实际磁盘POST通过；未核代码或复现。

### [ISS Policy : Scalable Diffusion Policy with Implicit Scene Supervision](https://arxiv.org/abs/2512.15020v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，辅助future head按概率读取GT或预测action，但原文未披完整概率时间日程；部署删head不把未来或GT变在线可见，top5跨训练成功率非独立finaltest，全部训练/闭环费保。 原评分不变，仅具体长期gap深入；唯一`MULTIMODAL-EMBODIED-VLA` [owner](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R55/R60实际磁盘POST通过；未核代码或复现。

### [EVICPRESS: Joint KV-Cache Compression and Eviction for Efficient LLM Serving](https://arxiv.org/abs/2512.14946v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，离线context质量proxy×频率×tier容量的greedy决策，不是最优knapsack；与未压缩答案相似非正确率，线上reference/Alg变量未闭不授免费guard/完整executor，重profile spike及搬运费保。 原评分不变，仅具体长期gap深入；唯一`INFER-KV-CACHE` [owner](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R57/R60实际磁盘POST通过；未核代码或复现。

### [Nemotron-Math: Efficient Long-Context Distillation of Mathematical Reasoning from Multi-Mode Supervision](https://arxiv.org/abs/2512.15489v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，长度stage随parallelism换配置并保medium/low mode人口，非课程顺序单因果；T7约2.19倍的单位/HW未披，不叫GPUhour，AIME25 mediumTIR差5.63pp等反侧与全费保。 原评分不变，仅具体长期gap深入；唯一`TRAIN-SFT` [owner](../../../../books/part-04-training-system/29-sft.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R57/R60实际磁盘POST通过；未核代码或复现。

### [EUBRL: Epistemic Uncertainty Directed Bayesian Reinforcement Learning](https://arxiv.org/abs/2512.15405v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，环境posterior uncertainty门控reward消费，不是LLM自报概率或反馈采样；有限tabular/可实现prior条件、确定环境退化/confidentwrong及Emax跟踪保，不授深网最优/安全探索，全规划费保。 原评分不变，仅具体长期gap深入；唯一`TRAIN-RLHF` [owner](../../../../books/part-04-training-system/31-rlhf.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R57/R60实际磁盘POST通过；未核代码或复现。

### [SGM: Safety Glasses for Multimodal Large Language Models via Neuron-Level Detoxification](https://arxiv.org/abs/2512.15052v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，paired激活峰AUROC选MLP维度后固定软缩放，不是逐请求真实意图识别；4326/分项4324差、tau/layer未披、OCR/能力/流畅度及组合反退保，配对造数/白盒与独立良性安全回归全费。 原评分不变，仅具体长期gap深入；唯一`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R58/R62实际磁盘POST通过；未核代码或复现。

### [An Efficient Gradient-Based Inference Attack for Federated Learning](https://arxiv.org/abs/2512.15143v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，候选record的逐round末层gradnorm序列需白盒/x/y和同分布shadow，跨轮按record而非shuffle槽位联结；旧源码bug只作者报告，局部AUC与时间不全优，不授真实成员证书/保密，全shadow和低FPR费保。 原评分不变，仅具体长期gap深入；唯一`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R58/R62实际磁盘POST通过；未核代码或复现。

### [Bits for Privacy: Evaluating Post-Training Quantization via Membership Inference](https://arxiv.org/abs/2512.15335v1)

exact-v1必要方法/对照/收益/代价及限制见[本日必要证据与完整差额](../_sources/daily-20251219/REPAIR_20261114.md)，PTQ主体/末层精度共同改变任务效用与membership TPR；4bit反增、BRECQ双簇和末层8bit泄露回弹保，log2(3)非硬件pack，有限视觉LiRA不授LLM/DP或未知攻击安全，全优化/攻击费保。 原评分不变，仅具体长期gap深入；唯一`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)已按完整PRE真实SAVE/全新增及两肩自读，经same sole R58/R62实际磁盘POST通过；未核代码或复现。

### [Imitation Learning for Multi-turn LM Agents via On-policy Expert Corrections](https://arxiv.org/abs/2512.14895v1)

exact-v1必要证据及具体owner比较见[本日记录](../_sources/daily-20251219/REPAIR_20261114.md)。当前失败history/expert-only loss和mixture/DAgger两完整段已承student真实state→expert后缀监督、producer/loss及outcome分责。随机接管只是已明示分支的局部人口；保成功过滤/去重/模型间mask反侧和全rollout/teacher费，不当纯onpolicy。 唯一`TRAIN-SFT` [owner](../../../../books/part-04-training-system/29-sft.md)具体已有覆盖，R54独核通过；P/原分保留，无写书对象，不造SAVE/POST，未核代码或复现。

### [Epistemic diversity across language models mitigates knowledge collapse](https://arxiv.org/abs/2512.15011v1)

exact-v1必要证据及具体owner比较见[本日记录](../_sources/daily-20251219/REPAIR_20261114.md)。当前synthetic recursion完整段已分supplier identity/share、poolcomposition、parameter继承/reset与human anchor，并要求固定recipe/seed和独立PPL/多样性/下游。正承N/M及递归混杂，M4局部最好不新增普适最优M；全生成/训练费保。 唯一`TRAIN-DATA` [owner](../../../../books/part-04-training-system/27-data.md)具体已有覆盖，R54独核通过；P/原分保留，无写书对象，不造SAVE/POST，未核代码或复现。

### [Penetration Testing of Agentic AI: A Comparative Security Analysis Across Models and Frameworks](https://arxiv.org/abs/2512.14860v1)

exact-v1必要证据及具体owner比较见[本日记录](../_sources/daily-20251219/REPAIR_20261114.md)。现协作安全及containment完整段拆规划/执行拒绝、部分目标、良性成功和proposal/authorization/commit/external effect，实际承attempt被挡/幻觉服从非真实effect。130混合case/框架confound不形成拓扑定律，全部反侧与费用保。 唯一`PLATFORM-SECURITY` [owner](../../../../books/part-06-ai-infrastructure/72-security.md)具体已有覆盖，R58独核通过；P/原分保留，无写书对象，不造SAVE/POST，未核代码或复现。

### [The Semantic Illusion: Certified Limits of Embedding-Based Hallucination Detection in RAG Systems](https://arxiv.org/abs/2512.15068v1)

exact-v1必要受影响域见[本日精确Source](../_sources/daily-20251219/REPAIR_20261114.md)，R59独核接受中心暂缓。Eq1联合漏检不等条件FNR，ceil有限rank未给所有n的条件界；595/629与238/300人口、校准/test拆分、匹配coverage的FPR/CI及费用未闭。有限三分数失配不授普遍95%召回或embedding不可能性，不进Books；仅取得这些精确身份/有效命题与同人口表后定点重开。 全部造数、校准/理论或路由实现与独立回归仍计费，未核代码/运行。

### [How Smoothing is N-simplicial Attention?](https://arxiv.org/abs/2512.15600v1)

exact-v1必要受影响域见[本日精确Source](../_sources/daily-20251219/REPAIR_20261114.md)，R59独核接受中心暂缓。masked证明以operator norm控制有符号坐标序、再乘≤1的缩小步骤未由当前假设成立；后续直径收缩依赖它，RoPE shape/路由计数与额外1/sqrt(d)也未闭。保原6分/受限构造，不正面采用collapse保证；需有效有符号包络或明确新增条件/修正版证明及必要shape，不全版本扩读。 全部造数、校准/理论或路由实现与独立回归仍计费，未核代码/运行。

### [TalkVerse: Democratizing Minute-Long Audio-Driven Video Generation](https://arxiv.org/abs/2512.14938v1)

参考与历史也可以留在同一生成主干中，却使用不同的时间角色：让压缩后的过去帧占负位置，把外观参考放到目标片段之后的独立位置，避免每段都把参考误读成必须重演的首帧姿态。[TalkVerse的受限分支](https://arxiv.org/html/2512.14938v1)同时读取稀疏音频条件；这里的位置是条件身份，不说明模型看到了真实未来，也不保证参考姿态、历史运动与语音已经解耦。训练的参考人口与部署可选固定/旧帧并不完全相同，须保存参考来源、时间索引、history压缩、audio对齐及各adapter版本，分别检查身份、口型、姿态重置与长段漂移。更小模型和压缩token带来的粗算倍数不是完整墙钟测量，较长展示也不授无限稳定；预训练、筛选/标注、参考与历史编码、全部采样/CFG和独立音画回归均计费。条件、历史或总质量不足时，保较短段、明确参考支与完整近窗，不由位置偏移批准无损记忆、真实未来和端到端实时。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已真实SAVE/完整自读，R66实际POST通过；未核代码或复现。

### [End-to-End Training for Autoregressive Video Diffusion via Self-Resampling](https://arxiv.org/abs/2512.15702v1)

历史条件还可由当前生成权重自行重采样，而不只给真实历史加外生噪声：从受噪的GT历史开始，按因果次序提出替代帧，停止这条历史producer的梯度，再用它们作条件预测原clean target。[Resampling Forcing的受限训练](https://arxiv.org/html/2512.15702v1)先做teacher-forcing热身，随后扩展训练片长；它缩小某种自产条件差异，却不是部署从纯噪声开始的完整on-policy分布，也不由stop-gradient免除重采样费用。另一条历史稀疏读口按query/head选有限frame，将帧内与历史结果按归一统计合并；只计已选attention可近线性，router仍扫描历史描述、全KV仍增长，不能称恒定总存量。应绑定GT/自产比例、噪声/codec、权重与片长stage、路由及clean提交规则，分别验全片与长时质量。全部热身、自重采样、多stage/路由训练、采样和独立时序回归均计费；历史支持、长段质量或净预算失配时，保GT teacher forcing、较弱扰动/较短历史和dense读取，不由因果mask、少选帧或局部VBench提升批准真实物理与长期无漂移。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已真实SAVE/完整自读，R66实际POST通过；未核代码或复现。

### [Spectral Representation-based Reinforcement Learning](https://arxiv.org/abs/2512.15036v1)

决策表示也可不先解码未来观察：若转移与reward在同一feature空间中具有所需表示，Bellman更新可以保留线性Q读口；训练再用带噪下一状态的对比目标提出这份feature，让价值更新消费它。[受限谱表示分支](https://arxiv.org/html/2512.15036v1)区分了模型信息与像素重构，不说明有限网络已精确覆盖该空间，更不把理想无限维结论直接交给实际TD3。部分可观测推广另需有限历史可解码条件，堆几帧本身不证明充分；负样本支持、特征维数、原/扰动转移、reward和critic更新应共同保存。原文印式中对比目标的符号/归一未闭，不在此补成已核执行recipe；有限多seed控制实验也不验证神经实现具备原条件性PAC保证。全部表示/对比训练、负样本、critic/actor、搜索与真实任务回归均计费；表示、历史充分性或预算不合时，保原TD特征、更完整状态与可信环境交互，不由线性读出、有限return或谱名称批准任意动力学已识别和深网普遍样本效率。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已真实SAVE/完整自读，R66实际POST通过；未核代码或复现。

### [Puzzle Curriculum GRPO for Vision-Centric Reasoning](https://arxiv.org/abs/2512.14944v1)

课程还可以留住已采的一组回答，只缩放该组进入更新的强度：用二值任务的组内成功频率，或结构任务中不同解的比例，形成两端接近零、中间较大的权重，再乘以仅减均值的优势。[PC-GRPO的受限分支](https://arxiv.org/html/2512.14944v1)借此把预算压力移到组更新接口，但解的多样性不等真实难度或正确率，零权还可能长期排除易题与困难人口。题目/solution身份、difficulty proxy、权重和advantage归一、KL/clip、采样与reference版本须共同保存；另加judge或EMA的配置不能当该权重的单一因果对照。有限视觉拼图训练有跨任务退步，所有造题、失败rollout、判分、额外judge和旧能力回归均付费。代理、覆盖或质量失配时，保未加权GRPO、可信混合课程与逐域评价，不由中间组更受重视批准通用难度、推理忠实和全任务增益。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)承载组权重机制；`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)承载评价集删除审计：删除和重标改变被评分人口，原题和修订题不能悄悄合为同一分母。两处均由R66实际POST，只计一材料家族；未核代码或复现。

### [Evaluating Code Reasoning Abilities of Large Language Models Under Real-World Settings](https://arxiv.org/abs/2512.14917v1)

执行预测扩到真实仓库时，输入输出还可能是带类与依赖的复杂对象，而非独立标量：沿目标方法及callee截取实际测试中的状态，再递归序列化为可给模型读取的载荷。[RE2Bench的受限构造](https://arxiv.org/html/2512.14917v1)由此扩大部分支持，但去除循环对象、无参数/无返回方法与重复记录后，剩余人口不代表仓库全部状态；每方法只抽一对，也不证明已覆盖其行为。应保存snapshot、测试/动态slice、类与依赖、序列化约定、所删对象和参考时点，整对象完全正确与逐属性partial另报，不能用后者签可执行整体。按复杂度聚类选两端还同时改变代码来源、长度与API，不让hard组下降独证某种控制结构的因果；少量多解人审不批准所有参考不匹配都是真错。全部执行截取、难度选型、模型调用与独立仓库/多解审校均计费。状态不能忠实序列化、oracle含糊或分母失配时，保原case/实际执行、分项Unknown与人工核验，不由类提示、partial高分或局部hard排名批准任意软件理解和正确性。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [An Exploratory Study of Bayesian Prompt Optimization for Test-Driven Code Generation with Large Language Models](https://arxiv.org/abs/2512.15076v1)

Prompt搜索也可先在连续代理空间提出候选，再交语言模型变回可读文字：把辅助模型的若干token embedding投到较低维空间，用Gaussian process和采集函数选点，再让辅助模型生成离散改写，交base model及外部tests求反馈。[BODE-GEN的受限分支](https://arxiv.org/html/2512.15076v1)优化的是这条复合调用，不是连续坐标直接具有确定prompt语义，低维投影也不保全所有有效指令；原回投与印式未闭，不补成已认证可执行recipe。按每道任务反复用同一测试找prompt，得到的是测试可见的搜索成绩，不是持出任务的一次生成泛化。应保存投影/辅助与base版本、全部候选、tests可见性、搜索和生成预算；多seed搜索不免初始化、辅助改写、多次base调用、GP及真实执行费用。预算或语义映射不稳、测试覆盖不足时，保人工短prompt、离散有限候选和未参与选择的独立测试，不由较高搜索后通过率批准通用提示、唯一机制因果或单次能力提升。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [Revisiting Task-Oriented Dataset Search in the Era of Large Language Models: Challenges, Benchmark, and Solution](https://arxiv.org/abs/2512.15363v1)

图内的语义接近还可以只增加一条关系，而不触发实体合并：对document、dataset与task分别建类型，用ANN提同一实体的候选，再经规范别名或显式身份判定决定是否merge；另将不同任务之间的语义相似保成边，让传播与rerank消费。[KATS的受限分支](https://arxiv.org/html/2512.15363v1)由此分开身份等价与检索相关，不能用同一cosine阈值替两者签字。Query选task seeds后传播到dataset的分数仍是排序代理，模型认定同名、同系列或相近规模也不等严格同一资源。应保存类型/alias与合并谱系、相似边及来源、query seed/传播和rerank版本，再按实际任务验资源可用性。按文本hash增量追加不解决旧版本修订、删除传播与误合撤销；抽取/LLM判同、索引重连、传播重排与独立资源核验全费。身份、更新或目标支持不足时，保独立节点/别名链接、原描述与flat/hybrid检索，不由图连通、宽松Hit@k或增量曲线批准完整同一性和全生命周期更新可靠。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [Imitation Game: Reproducing Deep Learning Bugs Leveraging an Intelligent Agent](https://arxiv.org/abs/2512.14990v1)

为复现一个深度学习bug，检索载荷还可先选择模块，再补齐该模块的训练loop和依赖：先按最相关snippet给module排序，每个context只组织相应执行骨架，生成失败或不相关时有界换context重试。[RepGen的受限分支](https://arxiv.org/html/2512.14990v1)因此改变的是复现候选的证据包，不使最高相关模块等于真实根因；循环中由LLM估计的运行状态仍是proposal，静态检查和症状相似也不是实际训练回执。独立实验另做真实执行验收，应与这条推测反馈分开，保原错误类别、metric容差和环境/数据身份，不能由相似症状认证同一root cause。经人工先筛可复现bug后的成功率不代表全部仓库，复杂环境和缺数据仍会失败；全库索引/重排、loop与依赖制备、全部生成失败、真正运行与独立根因回归均付费。模块支持、环境或oracle不足时，保原issue、较宽依赖取证及显式人工/隔离执行，不由模拟runtime文字批准故障已复现、已修或净缩短排障时间。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [LADY: Linear Attention for Autonomous Driving Efficiency without Transformers](https://arxiv.org/abs/2512.15038v1)

递推还可以分开承担时间历史与当前跨模态读取：先将camera/LiDAR特征按时间更新为固定大小的状态，再把当前BEV/ego与动作query按声明顺序串接，通过递推交互只取query尾部交给规划head。[LADY的受限分支](https://arxiv.org/html/2512.15038v1)以状态压缩换显式历史读取，不是无限帧无损记忆；顺序、模态与query边界共同决定可见支持，不能只用线性复杂度替语义对齐签字。原并行算式的shape未闭，不在此补成已核scan实现。轨迹候选与规则评分蒸馏另有训练费，oracle候选最优分不等部署selector成功率；有限模拟指标和均值时延不认证完整传感—控制安全。应保存sensor时钟/标定、状态更新和reset、串接顺序及实际selector，计入全部encoder、候选/teacher、训练和真实闭环回归。历史、融合或deadline失配时，保显式近窗、专用encoder/晚融合与可信controller，不由固定state、无Transformer命名或更高局部分数批准通用记忆和实时驾驶。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [Distillation-Guided Structural Transfer for Continual Learning Beyond Sparse Distributed Memory](https://arxiv.org/abs/2512.15267v1)

保留旧行为也可以只选旧任务中经常激活的一部分表示，而不保存全部旧样本或蒸馏所有hidden：在任务切换时冻结teacher，按既有激活频数选择监督子集，让当前student同时匹配这些hidden和输出分布。[SSD的受限分支](https://arxiv.org/html/2512.15267v1)将稀疏激活支持与蒸馏支持分开，不使高频等同任务充分或低熵；低熵还可能只是一直不激活，不能据频数给神经元唯一知识职能。Teacher/student选中坐标的对应、TopK激活与Topn蒸馏比例、快照/任务边界须共同保存，未披映射不补完整recipe。有限分类序列的BWT变得较不负表示遗忘减少，不把表注方向矛盾照录成相反收益；validation选参/报告也不是额外独立test。激活统计、快照驻留、hidden/outputKD及新旧任务回归全费；坐标、稀疏支持或保留质量不足时，保普通可信蒸馏、较宽子集/已验replay与原checkpoint，不由无replay或局部BWT批准完整旧知识和恒定生命周期费。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [Generative Preprocessing for Image Compression with Pre-trained Diffusion Models](https://arxiv.org/abs/2512.15270v1)

保持标准decoder不变时，生成prior还可以放到编码之前：先用蒸馏的一步diffusion变换原图，再通过可微codec代理，以码率与感知目标适配少量attention参数，部署则把变换后的图送入真正JPEG、WebP或BPG。[受限生成式预处理](https://arxiv.org/html/2512.15270v1)改变的是被编码内容，不是原图的可逆编码，也不因decoder兼容就保持文字、小物或真实像素。代理中的rounding、mode与entropy近似必须另验到真实codec的迁移，原近似式未闭不补完整执行配方；感知metric下的BD-rate节省不是同PSNR、语义或人类保真保证。应绑定预处理/codec/QP、实际文件长度、原图与各consumer质量，全部蒸馏、适配、编码前生成及标准编解码/独立细节回归都计费。细节、代理或总费用失配时，保原图直接编码、较保守QP与成熟codec，不由一步采样、感知分数或相对完整SD较快批准净codec加速和无损压缩。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [Graph Contextual Reinforcement Learning for Efficient Directed Controller Synthesis](https://arxiv.org/abs/2512.15295v1)

搜索的状态表示还可保留已经展开的转移关系，而不只读取当前节点的手工features：把explored history与frontier构成图，为各候选端点抽取局部邻域，经GCN和edge scorer选择下一条需展开的边，独立controller-synthesis算法继续判winning/losing。[GCRL的受限分支](https://arxiv.org/html/2512.15295v1)只让学习器拥有搜索顺序，不把Q分数或候选局部图当可交付控制器的证明。相同打印状态也须绑定转移/展开身份，邻域截取可能漏远依赖、对称图可能没有足够区分信息；训练/迁移只在特定已解支持邻域中采样，不能外推整个组合网格。应保存图/候选、邻域与encoder版本、训练支持、预算和真正DCS判定，展开AUC也不等墙钟；图驻留可OOM，学习/抽图/排序和全部验证费不能只按少展开结算。表示、资源或搜索支持不足时，保原DCS启发式/原搜索顺序、明确未解与可信形式验收，不由局部迁移提升或更少边批准通用最优、净速和真实动作安全。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)已真实SAVE/完整自读，R68实际POST通过；未核代码或复现。

### [SynthSeg-Agents: Multi-Agent Synthetic Data Generation for Zero-Shot Weakly Supervised Semantic Segmentation](https://arxiv.org/abs/2512.15310v1)

合成数据的生成意图也不能直接当完整标签：按“某类对象”造出的图可能还含其他类别。一条[受限弱监督分支](https://arxiv.org/html/2512.15310v1)先以冻结图文模型筛出高分种子，再训练多标签classifier，为其余合成图补充共现弱标签，最后交给既有分割训练。筛选与传播由不同消费者承担，却可能共享预训练偏差；高分不是像素真值，无真实训练图也不等无预训练监督。应共同保存生成prompt、拒绝人口、CLIP/分类器版本及标签支持；原阈值、空集和多标签归一未闭，不补完整recipe。局部组合收益不能拆成每个组件独立净因果，真实validation也不应冒独立test。全部prompt候选、图生成/拒绝、图文筛选、标签传播及分割训练和独立质量回归均付费；漏类、错误传播或预算不合时，保可信原标签、人工核验和较保守合成比例，不由高分筛选批准完整标签与免费扩数据。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)已真实SAVE/完整自读，R79实际POST通过；未核代码或复现。

### [Empirical Investigation of the Impact of Phase Information on Fault Diagnosis of Rotating Machinery](https://arxiv.org/abs/2512.15344v1)

同步后的归一仍可能破坏关系：对多通道周期信号逐路消去各自相位，会连带消去相对相位；选定同一参考并对所有通道施加共同时间平移，则在该平移定义下保留两两相位差。[受限多通道对照](https://arxiv.org/html/2512.15344v1)说明，去除nuisance与保持跨路关系必须共同规定，而不是每路独立标准化越彻底越好。共同平移不证明全部参考轴同效、全部频率无损或有限窗口插值已经实现；弱参考、非恒速和多主频仍须另验。应保存同步质量、参考/主频、移位与窗口及下游encoder身份，分别验关系保持和最终任务；重叠窗口不创造独立运行，部分模型仍以逐路调整更好。FFT、重采样、预训、读出选参及独立关系/质量回归都计费；参考或支持失配时保原信号、可信同步和较保守共享变换，不由局部分类提升批准无损物理表示。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已真实SAVE/完整自读，R79实际POST通过；未核代码或复现。

### [Preserving Marker Specificity with Lightweight Channel-Independent Representation Learning](https://arxiv.org/abs/2512.15410v1)

混合时机也可以在一个encoder内部逐层声明：早期用group/depthwise卷积只变换各通道的value，之后由共享统计产生gate，最终才在投影或分类head混合。[CIM-S的受限分支](https://arxiv.org/html/2512.15410v1)适用于通道关系不宜预设为RGB邻接的输入，但早期不混value不等各路gate、梯度或统计完全独立。输入通道/归一、分组、gate读取支持与末端混合应共同保存，改panel须重新验证；参数少不证明预算相同或普遍优于大模型。有限单平台样本中监督与自监督的优劣可反转，细胞数也不等独立人群或临床验证。全部预处理、SSL/监督训练、probe与新通道回归均付费；跨路细粒依赖、支持或质量不合时保专用encoder、可信早融合或较宽末端交互，不由轻量和分组名称批准通道解耦、因果解释和临床可靠性。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已真实SAVE/完整自读，R79实际POST通过；未核代码或复现。

### [Image Complexity-Aware Adaptive Retrieval for Efficient Vision-Language Models](https://arxiv.org/abs/2512.15372v1)

同一视觉骨干还可联合训练浅、深两个出口，让两路各自与同一文字表示计算对比目标，再由推断期image-complexity router只执行其中一路。[ICAR的受限分支](https://arxiv.org/html/2512.15372v1)以额外双路训练换预算选择，区别于任意裁切已训ViT；同投影只是兼容目标，不保证新旧embedding与索引无损互换。Router分数不是复杂度真值，汇总RSUM保留比例也不是每个query的质量保证，单项召回仍可下降。应绑定浅深层位、共同text/projection、路由训练人口、实际index与各任务质量；理论FLOPs倍率不替实测吞吐，更不替单请求尾延迟。双路训练、路由、text编码、索引重建和独立质量/设备回归均付费；难例、兼容性或总预算失配时，保原全深encoder、可信固定出口与原索引，不由局部均分批准普适earlyexit和服务SLO。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已真实SAVE/完整自读，R79实际POST通过；未核代码或复现。

### [SCOPE: Prompt Evolution for Enhancing Agent Effectiveness](https://arxiv.org/abs/2512.15374v1)

记忆也可按有效寿命而非证据模态分库：错误或子任务完成时，从trace提出guideline；本任务的tactical库接收局部策略，跨任务strategic库另以置信条件准入，并按各自容量和时钟合并。[Prompt-SCOPE的受限分支](https://arxiv.org/html/2512.15374v1)把触发、准入、存续与合并分责，不使自报confidence成为校准真值；合并可丢限定条件，system位置亦不授外来经验更高权限。应保存原trace、判分/置信来源、适用域、寿命和合并谱系，分别验本任务与持久影响；累积配置和额外探索的Pass@2不隔离各组件或部署selector收益。所有候选、selector/optimizer、两stream探索、工具与长期库维护均付费；guideline冲突、错误泛化或预算失配时保原trace、短寿命库和人工/可信规则，不由更高服从或成功均分批准跨域可靠记忆。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)已真实SAVE/完整自读，R79实际POST通过；未核代码或复现。

### [An Efficient and Effective Encoder Model for Vision and Language Tasks in the Remote Sensing Domain](https://arxiv.org/abs/2512.15531v1)

共享骨干的consumer还可能要求不同可见性：检索用图文各自编码的双encoder与对比目标，生成则切到文字可读图像的cross-encoder，并逐次附加MASK预测下一token。[GeoMELT的受限分支](https://arxiv.org/html/2512.15531v1)中，masked输入并不把这一生成过程变成并行diffusion；同权重也不免attention mask、初始化与两种目标冲突。Retrieval初始化、生成适配和权重merge须分别验两类consumer，某种初始化大幅损检索、merge局部恢复不等无损统一。应保存mask/位置、图文表示、初始化/merge身份和真实索引，不采用原分母未闭的对比式作执行recipe。两份初始化/训练、检索建库、AR采样及独立双目标回归都计费；兼容性或质量失配时保双encoder、专用生成模型或显式adapter，不由同一骨干和局部均分批准双向语义等价、通用最优与净成本节省。

精确版本、配置及反侧见[本日证据](../_sources/daily-20251219/REPAIR_20261114.md)及[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md)。唯一`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已真实SAVE/完整自读，R79实际POST通过；未核代码或复现。

### [MiVLA: Towards Generalizable Vision-Language-Action Model with Human-Robot Mutual Imitation Pre-training](https://arxiv.org/abs/2512.15411v1)

双向合成动作把人、机放在同一观测上的监督中比较；原动作仍参与，48D/14D映射和新旧任务反退不允许将900小时资产当成等预算或实机泛化。

精确v1 §3–4/T3–5/B.2；整合到`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的VLA动作监督论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §52，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R85。

### [How Do Semantically Equivalent Code Transformations Impact Membership Inference on LLMs for Code?](https://arxiv.org/abs/2512.15468v1)

语义等价变体暴露了原样查询的测量盲区；受测成员读出的变化随模型和样本而异，等价标签有例外，bootstrap不代训练复现，也不能据读出下降认定隐私安全。

精确v1 §3–6/T2–4；整合到`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的成员证据的有效性论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §52，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R85。

### [Soft Geometric Inductive Bias for Object Centric Dynamics](https://arxiv.org/abs/2512.15493v1)

动态模型可把几何偏置做成软约束，而不是在未见环境边界仍硬假设对称；自由运动与有墙的结果分开，不把受限模拟推广到真实闭环。

精确v1 §3–6/T1；整合到`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)的几何偏置和未见约束论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §52，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R85。

### [DeX-Portrait: Disentangled and Expressive Portrait Animation via Explicit and Latent Motion Representations](https://arxiv.org/abs/2512.15524v1)

显式运动承载可控输入，隐变量补其未表达的运动；共享表示并未识别唯一运动分解，画质、姿态与身份指标不同时最优。

精确v1 §3.2–5/T1–2；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的肖像动画生成条件论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §52，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R85。

### [EmoCaliber: Advancing Reliable Visual Emotion Comprehension via Confidence Verbalization and Calibration](https://arxiv.org/abs/2512.15528v1)

从启发置信目标到置信token监督、再用正确性logscore后训，分开模型陈述与结局验证；二阶段准确率和二元ECE有反侧，非逐样本校准保证。

精确v1 §3–4/T5–6/T9；整合到`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)的置信表达和奖励论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §52，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R85。

### [On Assessing the Relevance of Code Reviews Authored by Generative Models](https://arxiv.org/abs/2512.15466v1)

同一请求的接受答案与最高投票答案只有约半数一致。对短且自包含的请求做四候选、四人盲排序，可揭示单参考掩盖的分歧；偏好不验证真实修复或安全合并，也不证明文字流畅是唯一因果。

精确v1 II–IV/TI–II；整合到`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的评审与任务反馈量尺论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §52，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R85。

### [Explaining the Reasoning of Large Language Models Using Attribution Graphs](https://arxiv.org/abs/2512.15663v1)

把归因整理成非负、按行归一并按因果顺序传播，可读出有限路径，而不是从可视化路径认证唯一内部解释；零正质量和数值条件不能自行补出。

精确v1 §3–4/Eq1–5/T2–3/A5；整合到`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)的归因图接口论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §57，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers](https://arxiv.org/abs/2512.15674v1)

独立语言读出可解释特定activation，但必须用同输入旁路等反证核其是否实际消费表示；文字流畅或局部人评不证明忠实。

精确v1 §3–6/8/A1；整合到`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)的解释与激活证据论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §57，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [Predictive Concept Decoders: Training Scalable End-to-End Interpretability Assistants](https://arxiv.org/abs/2512.15712v1)

真实后缀预测塑造编码后冻结，再分阶段训练问答读出；两阶段可见输入不同，不因此证明无私有码、真实概念或对原模型行为忠实。

精确v1 §2–5.2/5.4/7/A1；整合到`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)的表示身份与解释消费者论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §57，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [ADRS: Let the Barbarians In](https://ucbskyadrs.github.io/blog/let-the-barbarians-in-how-ai-can-accelerate-system/)

Dec18是作者博客公开事件，精确v1 §3–6/T1–3/D只支持技术判断。早筛与meta更新会放大评价噪声；三框架同100轮并非同调用/评估数，三次运行的自动成本不含人工规格与核验，不能从限制diff推出语义正确或生产性能。

整合到`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)的搜索控制与评价噪声论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §55，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [Agent Skills open standard](https://claude.com/resources/articles/skills)

Dec18官方Update是开放标准事件，历史快照固定内容但不替代公开日。共用格式可申报环境/资源及实验工具字段，文件型和工具型宿主接入必须分别验；没有独立跨宿主兼容、安全或时延实测。

整合到`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)的Skill可携带与宿主授权论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §55，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [Bolmo: Byteifying the Next Generation of Language Models](https://arxiv.org/abs/2512.15586v1)

byte化保部分原主干资产，把局部字节与全局预测分责；token和byte长度、训练继承与部署计算不可直接按同数比较，不授整链更快。

精确v1 §3–6/F/T7–8/D；整合到`MODEL-DECODER-ONLY` [Ch18](../../../../books/part-02-model/18-decoder-only.md)的字节表示与decoder接口论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §57，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [Corrective Diffusion Language Models](https://arxiv.org/abs/2512.15596v1)

训练时为可见错误提供修正监督，而不只在遮罩处填词；人为构错误和真实解码错误人口不同，局部收益不自动给自然代码修复或完整采样保证。

精确v1 §4–7/T3–4/10；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的可见内容的修订论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §60，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [Autoregressive Language Models are Secretly Energy-Based Models: Insights into the Lookahead Capabilities of Next-Token Prediction](https://arxiv.org/abs/2512.15605v1)

有限词表/长度、完备支持下，联合能量与前缀条件可经边缘质量联系；分解存在不消未来配分成本，亦不授有限架构可学性或免费前瞻。

精确v1 §2–5/C必要R34；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的AR与双向能量的桥接论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §60，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [How Much is Too Much? Exploring LoRA Rank Trade-offs for Retaining Knowledge and Domain Robustness](https://arxiv.org/abs/2512.15634v1)

LoRA rank是新任务适配和原知识保留的独立轴；受测秩/领域不统一支配，参数、训练和原任务回归都要单独保留，不由单项提升签无遗忘。

精确v1 §3–5/T1–3/Limitations/A.2；整合到`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)的秩与保留取舍论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §57，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [Characterizing Mamba's Selective Memory using Auto-Encoders](https://arxiv.org/abs/2512.15653v1)

对选择性状态作自编码及读出可检查特定信息是否残留；可解码不等主干在用，状态容量与读取误差仍依层、输入和评价。

精确v1 §3–7；整合到`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)的选择性状态的保留与读取论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §57，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R87。

### [SoFlow: Solution Flow Models for One-Step Generative Modeling](https://arxiv.org/abs/2512.15657v1)

直接学习跨时间求解映射可减少步数，但有限训练的一致性代理不确保精确半群；对照的采样和训练资源需分开，不由一步批准净速。

精确v1 §4–5/Eq5–28/A/D；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的有限步数与solution flow论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §60，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [ChatGPT and Gemini participated in the Korean College Scholastic Ability Test -- Earth Science I](https://arxiv.org/abs/2512.15298v1)

全页、单题裁剪、人工转写和加输入证据是不同干预；分差能定位输入瓶颈而不独证推理因果。二十题和有限API结果不授真实入学评价。

精确v1 PDF§3–4/T3–5/§6；整合到`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的评价输入与人工参照阶梯论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §62，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [GRAN-TED: Generating Robust, Aligned, and Nuanced Text Embedding for Diffusion Models](https://arxiv.org/abs/2512.15560v1)

先以训练了caption匹配adapter的组合语义读数选encoder，再联合学习层权重并在指定阶段冻结；候选评分是encoder与adapter的组合，不是裸表示能力，小候选池的相关性和继续更新后的反退也不保证泛化。

精确v1 §3.2–4/T1–6/C.1；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的文本表征供生成消费论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §60，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [On the Effectiveness of Textual Prompting with Lightweight Fine-Tuning for SAM3 Remote Sensing Segmentation](https://arxiv.org/abs/2512.15564v1)

文字与框prompt及监督式选择提供的输入资格不同；用真框或有mask挑提示不能报告为无标签分割。局部适配提升不等通用语义或真实场景覆盖。

精确v1 II–IV/TI；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的视觉提示与标注资格论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §62，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [MoonSeg3R: Monocular Online Zero-Shot Segment Anything in 3D with Reconstructive Foundation Priors](https://arxiv.org/abs/2512.15577v1)

流中用历史bank和预测pose匹配实例，不使bank身份成为真实物体；误合并可传播、稀疏不等恒存储，GT点上的AP不替端到端重建。

精确v1 §3–5/Eq1–12/T1–2；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的多视图实例状态论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §62，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [VTCBench: Can Vision-Language Models Understand Long Context with Vision-Text Compression?](https://arxiv.org/abs/2512.15649v1)

固定比例下的视觉文本压缩与固定渲染预算、关系题等条件不可混成同一排序；长窗结果须按实际剩余证据评价，不签任意信息保持。

精确v1 §3–5/T3–7/9–10；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的文本视觉化的压缩人口论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §62，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [VLIC: Vision-Language Models As Perceptual Judges for Human-Aligned Image Compression](https://arxiv.org/abs/2512.15701v1)

偏好更新完整diffusion autoencoder，熵模型另训；率失真、偏好一致和真实细节是三项验收，不由视觉judge或重建偏好批准事实保真。

精确v1 §3–4/T1–3/Limitations/entropy配置；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的压缩率与感知目标论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §60，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [Step-GUI Technical Report](https://arxiv.org/abs/2512.15431v1)

外层逐动作与将复合任务交给本地助手改变可见性和费用；只发摘要也可能泄露语义，静态定位与端到端任务、不同尝试轮次分开，不授保密。

精确v1 §2–5/T3–7；整合到`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)的工具粒度与摘要边界论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [You Never Know a Person, You Only Know Their Defenses: Detecting Levels of Psychological Defense Mechanisms in Supportive Conversations](https://arxiv.org/abs/2512.15601v1)

共同假设之后先廉价筛查、再验证剩余候选，无法追回漏项；一组用时未改善，手册与工具同变，不把专家共识或合法格式当真实心理状态。

精确v1 §2.3–4/Eq1–6/T4–5；整合到`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的标注的筛选与核验论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [Behavior Tokens Speak Louder: Disentangled Explainable Recommendation with Behavior Vocabulary](https://arxiv.org/abs/2512.15614v1)

行为码的粗细级读取不同监督，再通过映射进入语言空间；自产意图和重构相似不等真实动机，词表/公式不齐及冷启动人口限制保留。

精确v1 Method/Eq2–12/T1/RQ2–4/Appendix；整合到`MODEL-EMBEDDING` [Ch12](../../../../books/part-02-model/12-embedding.md)的多级行为码与语言读出论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [OccSTeP: Benchmarking 4D Occupancy Spatio-Temporal Persistence](https://arxiv.org/abs/2512.15621v1)

体素记忆先按ego位姿变换，再衰减/门控供两类预测读出；已知未来规划与仅有当前观察不同，yaw和平移不保证SE(3)或真实驾驶安全。

精确v1 §3–4/Eq1–18/Alg1–2/T1–3/D；整合到`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)的持续状态的坐标更新论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [Skyra: AI-Generated Video Detection via Grounded Artifact Reasoning](https://arxiv.org/abs/2512.15693v1)

在媒体证据中标注类型和时空、给合法证据块数奖励，只约束可读格式；不能验真实grounding或来源。召回升伴准确率退，目标域再训不能称零样本。

精确v1 §3–5/Eq2–4/T4/T2/Limitations；整合到`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的媒体证据定位与judge资格论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §62，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [Multi-View Foundation Models](https://arxiv.org/abs/2512.15708v1)

零初始化adapter和稀疏相机对应注入跨视角读取，并另验原语义；正则的零范数细节未闭，不补执行配方，几何与语义指标可以反向。

精确v1 §3–4/Eq1–10/T1–3；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的多视图适配与语义保留论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §62，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R92。

### [Stepwise Think-Critique: A Unified Framework for Robust and Interpretable LLM Reasoning](https://arxiv.org/abs/2512.15662v1)

终局优势和自批评反馈作用于不同片段；过程指标提高可伴答案F1下降，多候选挑批评不能隐去全部采样费用或认证推理忠实。

精确v1 §3–4/Eq1–13/T1–5/testselection；整合到`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)的终局监督与批评片段论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [BashArena: A Control Setting for Highly Privileged AI Agents](https://arxiv.org/abs/2512.15688v1)

受控安全评估分别记录合法任务效用和中间副作用，监测资格用定义过的人口和误报口径；终局成功不能抵销违规，局部条件安全率不代生产保证。仅保防御评价，不采操作。

精确v1 §2–5/Eq1；整合到`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的执行前监测与结果验收论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [mimic-video: Video-Action Models for Generalizable Robot Control Beyond VLAs](https://arxiv.org/abs/2512.15692v1)

在不同噪声状态读取冻结视频先验，并用独立动作模型消费；免完整视频生成不免前向/采样，训练未来支持不调给部署，任务仍有反退。

精确v1 IV–VI/Eq1–3/Alg1–2/TI–III/A；整合到`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的视频先验与动作消费者论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [DiffusionVL: Translating Any Autoregressive Models into Diffusion Vision Language Models](https://arxiv.org/abs/2512.15713v1)

精确v1转换目标及评价见R71。原有自回归VLM可用块式遮蔽训练迁入扩散接口，但可迁入不等同等质量、任意双向可见或同工况加速；受测吞吐/能力反侧保留。Ch24的AR到遮蔽式生成适配和消费者可见条件已覆盖该判断。

位置：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。证据与已有覆盖核验见[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R71。

### [Spatia: Video Generation with Updatable Spatial Memory](https://arxiv.org/abs/2512.15716v1)

场景几何投影和按重叠取得的历史外观各有载荷，空洞与生成回写不是新观测；训练能读未来而部署只读历史，检索配方未闭，不授真实动力学。

精确v1 §3–4/6/Eq1/Alg1/T2–7；整合到`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)的空间几何与历史参考论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §67，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R96。

### [Qwen-Image-Layered: Towards Inherent Editability via Layer Decomposition](https://arxiv.org/abs/2512.15603v1)

精确v1 §3–4/T1–3：RGBA共享codec独立编码、layer位置及clean/noisy分开；独立替换层数组不保证合成可见像素不变。Crello经过适配及允许相邻合并的对齐。Ch24“既有平面图像也可先转为可编辑层”已实际承载上述论点和费用边界，R101确认，不重复写。

位置：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R51 为本次精确v1必要证据，R101为当前覆盖判定。

### [Evaluating Metrics for Safety with LLM-as-Judges](https://arxiv.org/abs/2512.15617v1)

精确v1安全评价必要域R73：要素覆盖和事实/内容安全是不同判断；共同遗漏、critical标注和语义匹配校准未闭。不以高表内相关采纳为独立安全度量。重开只需一致的要素匹配/critical协议、遗漏分母与独立标注校准。

维持原评分和中心暂缓，见[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R73。

### [From Isolation to Entanglement: When Do Interpretability Methods Identify and Disentangle Known Concepts?](https://arxiv.org/abs/2512.15134v1)

精确v1 §2–4/T1–2：PCFG四概念相关性、干预选择性和对非目标的影响分别测量，高MCC不等能独立改变行为；合成实验不外推自然人群。Ch5探针可读与模块干预、方向分离与消费者组合已经分验，R76确认覆盖。

位置：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。证据与已有覆盖核验见[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R76。

### [Is Nano Banana Pro a Low-Level Vision All-Rounder? A Comprehensive Evaluation on 14 Tasks and 40 Datasets](https://arxiv.org/abs/2512.15110v1)

精确v1 §2–3/T1–2：DIV2K-Val等有限恢复对照中较好无参考读数能伴较差PSNR，不授整体更好或真实内容。Ch66受限图像恢复评价同时保原观察、像素和高层保真及无参考美感，R76确认覆盖。

位置：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。证据与已有覆盖核验见[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R76。

### [Robust and Calibrated Detection of Authentic Multimedia Content](https://arxiv.org/abs/2512.15182v1)

精确v1 §3–4/T必要及R81：低分只允许拒绝真实性断言，不能判假。带符号组合方向和阈值选择的持出/置信口径不足，且评价与最终被判图的对应未闭；不授真实性证书。以明确分数定义、独立校准人口和一致输入对象定点重开。

维持原评分和中心暂缓，见[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R81。

### [Null-LoRA: Low-Rank Adaptation on Null Space](https://arxiv.org/abs/2512.15233v1)

精确v1 §3–4/Eq2–10：左零空间在真正满足资格时可约束净增量，但印式shape与scale切片冲突、数值秩资格未披，单层正交也不证下游保知。R81仅待与实验相符的切片/shape、阈值和更新证据，不重读全版本。

维持原评分和中心暂缓，见[独立复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R81。

### [Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction](https://arxiv.org/abs/2512.14865v1)

452段、47人，固定历史用户音频/助手文字，仅评最后轮且只读取输出音频的文字流。全rubric通过与逐项比不同，TTS子集过滤亦换人口；不认证音质、打断或端到端可靠性。

精确v1 §2–3/T1–3；整合到`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的固定对话历史与最后一轮测量论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §69，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [HERO: Hierarchical Traversable 3D Scene Graphs for Embodied Navigation Among Movable Obstacles](https://arxiv.org/abs/2512.15047v1)

层级空间图先提出改善拓扑的可移动障碍，再查语义/物理资格；共同成功子集的路长不是总操作成本，非交互对照权限不同。

精确v1 §3–4/Eq1–5/T1–4/A8；整合到`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)的规划图的通路提案与操作资格论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §69，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Implementation and Analysis of Thermometer Encoding in DWN FPGA Accelerators](https://arxiv.org/abs/2512.15251v1)

非均匀阈值比较必须与LUT、popcount和argmax计为整图。20→64是LUT总量3.2倍，FF或时延可反向；700MHz仅综合目标，非实板或LLM服务。

精确v1 III–V/TI–III；整合到`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)的专用逻辑的输入与整图成本论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §69，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Expand and Prune: Maximizing Trajectory Diversity for Effective GRPO in Generative Models](https://arxiv.org/abs/2512.15347v1)

筛低成本预览并只在存活轨迹重算组统计；逐步policy ratio不校正选择，GenEval改善伴PickScore反侧，全前缀和判分付费。

精确v1 §4–6/Eq7–20/T1–6；整合到`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)的改变候选支持的组内更新论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §69，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Where is the Watermark? Interpretable Watermark Detection at the Block Level](https://arxiv.org/abs/2512.14994v1)

图块水印证据先看局部再聚合，但共享分组带来相关、多对齐改变误报人口；局部阳性不能判出出处或语义编辑，保独立null校准与签名记录。

精确v1 §3–5/B3–6/C1–2/D3.1；整合到`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的图像局部检测与全局校准论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §70，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [CLIP-FTI: Fine-Grained Face Template Inversion via CLIP-Driven Attribute Conditioning](https://arxiv.org/abs/2512.15433v1)

同图/同人异图匹配、像素保真与属性读数分别报告。有限匹配不证明真实认证链失效，保敏感模板访问隔离、独立误受/误拒与属性核查。仅防御结论。

精确v1 评价定义/T2–6；整合到`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的生物特征模板保护论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §73，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Multi-Modal Semantic Communication](https://arxiv.org/abs/2512.15691v1)

当前query选择逐patch码率，有的patch零载荷；模板查询的maskedMSE升益不授未知查询或整图无损，metadata与前端需另计。

精确v1 II–III；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的Edge split的逐请求分档论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §70，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [In Pursuit of Pixel Supervision for Visual Pre-training](https://arxiv.org/abs/2512.15715v1)

深decoder与遮挡尺度影响像素预训的表现；筛选人口、蒸馏和大小不能归为单一像素目标，过大decoder与部分下游反退。

精确v1 §3–4/T3–7/§6–7必要；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的表示预训与下游消费者论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §70，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [3DProxyImg: Controllable 3D-Aware Animation Synthesis from Single Image via 2D-3D Aligned Proxy Embedding](https://arxiv.org/abs/2512.15126v1)

粗mesh供运动，顶点特征与MLP承外观；双3090上逐图优化不免费，原view损失与SDS不恢复背面或真实运动。

精确v1 §3–4/Eq1–11/T1；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的运动载体与外观拟合论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §70，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [RUMPL: Ray-Based Transformers for Universal Multi-View 2D to 3D Human Pose Lifting](https://arxiv.org/abs/2512.15488v1)

已知标定把二维关节化为世界ray再分两级融合；合成后检测不等采到实景噪声，角度退化和前端是否计时限制端到端结论。

精确v1 §3–5/T5/T8必要；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的多视角关节表示论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §70，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [BLANKET: Anonymizing Faces in Infant Video Recordings](https://arxiv.org/abs/2512.15542v1)

跨帧复用替代身份保持时序，但周边和关键点残留；原姿态模型的一致性不是真值，婴儿域和独立重识别仍有限，不能以自然度签公开。

精确v1 III–V/TI–VII；整合到`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的视频时序与残余身份论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §70，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Hard Labels In! Rethinking the Role of Hard Labels in Mitigating Local Semantic Drift](https://arxiv.org/abs/2512.15647v1)

固定软标签库存与总训练时比较软→硬→软；硬标签不认证每个crop的真实语义，换蒸馏方法的联合增益不能单归阶段。

精确v1 §3–4/T3–6、R51；整合到`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)的教师/学生数据预算论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Towards Seamless Interaction: Causal Turn-Level Modeling of Interactive 3D Conversational Head Dynamics](https://arxiv.org/abs/2512.15340v1)

轮内双向、轮间因果，部署仍等待本轮音频并遮住助手头部历史；长历史和扩散头部分指标退，不是逐帧双工证据。

精确v1 §3–4/T1–2/限制；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的会话动作的条件时钟论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [FlexAvatar: Learning Complete 3D Head Avatars with Partial Supervision](https://arxiv.org/abs/2512.15599v1)

单目与多目训练数据用来源token区分，部署固定多目token与可选latent-only拟合；身份改善和PSNR退步可并存，不批准解耦。

精确v1 §3–4/T2/5、R50；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的头像来源与逐资产拟合论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [IC-Effect: Precise and Efficient Video Effects Editing via In-Context Learning](https://arxiv.org/abs/2512.15635v1)

低清整段和稀疏首帧补条件，基础适配后再训效果；去噪条件单向不等逐帧因果，较少tokens伴结构与效果反退。

精确v1 §3–4/T1–2/B1–2、R51；整合到`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)的视频编辑条件与适配阶段论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Stylized Synthetic Augmentation further improves Corruption Robustness](https://arxiv.org/abs/2512.15675v1)

固定合成池及训练曝光，局部风格化使FID变差却可提高corruption质量；clean反退、取优非均值和每epoch时费均保留。

精确v1 §4–6/T1–4/7；整合到`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)的合成风格与下游效用论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [Gaussian Pixel Codec Avatars: A Hybrid Representation for Efficient Rendering](https://arxiv.org/abs/2512.15711v1)

半透明mesh和前后Gaussian统一合成，10.9ms渲染不含6.9ms解码和资产生产；固定发区和五人多相机人口不认证新身份质量。

精确v1 §3–4/T2–5、R52；整合到`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)的异质几何资产与消费论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

### [MECAD: A multi-expert architecture for continual anomaly detection](https://arxiv.org/abs/2512.15323v1)

以冻结encoder和已知类条件选择正常特征bank，增bank也增总容量；同一类顺序结果不保证未知类、容量耗尽或无遗忘。

精确v1 §3–4、R52；整合到`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)的持续适配中的特征参照论证；[证据与精确差额](../_sources/daily-20251219/REPAIR_20261114.md) §74，[独立写后复核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R103。

## 5. 缺口与下一步

本窗普通研究、Books 写入及写后复核无剩余。下列为本窗终态保留项，不用于正面证据、Books 采用或无遗漏断言；按各项条件定点重开。日期或发布身份未核的事件不进入确定当窗候选。18 项中心暂缓均为确定入选，保留在§3/4；只隔离未闭中心。

**公开日期资格。** 同一论文的最早/最晚原件界跨北京时间自然日，不能截取 Dec18。以下各项需要同一版本的公开公告、可核同日联合界，或揭示更早同核心正文的具名原件；只重开匹配身份，不能用月份、submitted、登记单点或搜索索引代证。原始上下界见[日期字段](../_sources/daily-20251219/REPAIR_DATES_20261114.json)、[补检日期](../_sources/daily-20251219/REPAIR_EXTRA_DATES_20261114.json)、[定点恢复](../_sources/daily-20251219/REPAIR_20261114.md) §63–64 和[独核](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R91/R94。

- 标题补检19项：arXiv 2512.14708、14715、14719、14735、14737、14741、14751、14753、14754、14755、14766、14792、14796、14801、14805、15644、15742、15766、15829。14805 Nightjar 的具名历史平台限制不重试或绕行。
- 旧日期队列20项：arXiv 2512.15745、15747、15782、15792、15793、15813、15816、15834、15840、16954、17953、19728、19729、19735、20651、22165、22170；2601.08839、2601.10719、2602.17667。15745 LLaDA 2 的月级发布声明、当前卡片及聚合索引不能定到论文公告日；15840 LVP 已定点核原项目和仓库，未有具名公开日。这两项仍在上述20内，不重复请求。
- [2512.14767](https://arxiv.org/abs/2512.14767v1)：FLTA 2025同题展示只能证明当时演讲，不能证明可获得正文。只接受同身份的原文公开记录或可靠公开界。

**发布与历史目录。** [TRELLIS.2](https://github.com/microsoft/TRELLIS.2)论文的整个联合界已确认落在12-17，另一个可用artifact/权重公开事件的日期及相对论文的实际增量未获原证；官方项目、库、卡片、年度回顾与有限发布查询均已核其角色，不将空release列表视为未发布。 [HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay)的原模型及[论文](https://arxiv.org/abs/2512.14614v1)据原仓库News为12-17；六个补丁是原小时窗实际读到的切片，不是六个Dec18新发布。R94/R95已分责，只接受明确的同期发布记录或公开区间同时附具体增量。原机构历史目录的具体缺段见§2；只在该原目录切片或有可比较的同期存档时补，不扩全站。Wellbeing早期精确数值与编辑脚注口径未闭，Seed原版本card未恢复；两者分别只接受精确版本/可靠更正和在窗版本卡，不影响旧有限方法判断。

**18项中心依赖。** 仅在§4所列决定性材料到达时，重新判断相应命题：推理和表示（DEER、CogER、SCOPE-TTRL、ERBP、MAHA、Semantic Illusion、N-simplicial、Null-LoRA），训练与结构执行（FEAML、PPSEBM、G2RL），时空与媒体证据（3D Mirage、PENME、HERBench、A-index），安全或其他测量（SafetyMetrics、EPSM、Chess）。该组不因一般已有覆盖而关闭，也不把无法认证的配方当成采用；没有额外通用证明或全版本阅读要求。

**窗外恢复线索，不阻本日。** [2512.15894](https://arxiv.org/abs/2512.15894v1)、[2512.15977](https://arxiv.org/abs/2512.15977v1)题摘与日期界已核，arXiv公告日期为Dec19 BJT，保潜力、不作本窗正式审阅；[SpIDER 2512.16956](https://arxiv.org/abs/2512.16956v1)最早可能的arXiv公告已晚于本窗，精确日未限定。ChunkySeal的精确v1在十月已公开，Meta Dec18目录所述为同核心，不重计；后续具名新事件另判。14762 CodeMetal、14765 Springtail及15331 DCC 2024同核心窗前，不把后登记视为本次新研究。恢复只由相应日期授权安排，本轮不打开其他日报。

## 6. 复核

复核者：Godel（独立于作者 Harvey；原小时窗/10-15有效层由 Feynman、Newton 实际复核）。
结论：通过

Godel R105 核验实际六部分；写后证据见 R103，终稿复核单独记录于下列同日原始记录。当前 V3 格式校验、冻结比较、报告本地链接和限定 `git diff --check` 均通过。

[独立复核记录](../_sources/daily-20251219/REPAIR_REVIEW_20261114.md) R2–4、R8–9、R12/R14–15/R21–22、R69/R77、R89/R91/R94–95：实际比对原有窗口、精确日期、同家族角色、主题与同义查询、四项分页停止和七个正控，补检只读相关标题与必要题摘。全部129拟入选项的贡献、原评分及必要证据按具体命题独核；没有从旧库存或摘要数量推全稿审阅。已分层实核原Feynman 40个具名题摘/必要安全反侧及14差额、Newton 31受影响项（其16原判C中8个题摘抽核，其他不冒独核）；本轮代表排除包括R4的15149/15252（定义与实际机制），R12的15388（领域应用的贡献反证），R21的六个完整题摘与15138撤回信号，R91的九个完整题摘及两处最小决定定义。窗外、相关潜力资格与安全边界分别处置；分类宽表其余未选标题、无关会议和发布史不作逐项核验。

Books：R96之先前84实际整合已在11-21以当前正文逐项复核有效层（R102）；R101确认Qwen-Image-Layered为当前已有覆盖，R103从磁盘读回其余18个新增段、前后肩及本人注，同日新增合102项整合/29章节、9项已有覆盖、18项中心暂缓。未将写前核计作整合，不行政重存有效旧段。安全相关仅采防御评价与保护责任，不获取或采用操作性攻击、绕过或复现内容。限定机械QA仅检查格式、冻结、链接及工作区差额，不代独立语义复核。
