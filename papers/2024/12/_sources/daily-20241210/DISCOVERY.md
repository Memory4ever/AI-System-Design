# 2024-12-10 Daily｜发现、归属与停点

窗口为北京时间 2024-12-09 00:00 至 24:00；检查始于 2026-12-02 21:30:36 +0800。目标是原始发布或有技术增量的修订，不把搜到的关联内容当成当日论文数。[报告](../../10/README.md)保存逐项证据及处置。没有调用 arXiv Catchup，没有扫描每周组，没有用旧 Weekly 推销候选。

## arXiv 原件、主题查询与停止

- [Wayback 抓到的官方 /list/cs/new 原始 HTML](https://web.archive.org/web/20241209025530id_/https://arxiv.org/list/cs/new)，捕获戳 `20241209025530`。原始缓存 `/private/tmp/asd-archive-novdec.u87AVK/20241209025530.{html,headers}`。页标题 `Showing new listings for Monday, 9 December 2024`；总数 683，New 376（#1–376），Cross 41（#377–417），Replacement 266（#418–683）。定位所有 # 区间终点，没有漏页，也不把 683 算当天不重复研究。
- 对 12 类做主题交叉：cs.CL/LG/AI 按 language/foundation、Transformer、training、alignment、reasoning、CoT、检索/工具；cs.CV/RO 按 VLM、image/video generation、multimodal、vision-language-action、world models、3D/连续控制与因果评价；cs.DC/AR/PL/OS/PF 按 batching、KV/prefill、GPU/GPU-SSD、LLM serving、distributed/parallel/quantization、accelerators、kernel/compiler/runtime；cs.IR/MA 按 RAG、route、memory、retrieval、tool calls、multi-agent 与评价。实现上以每行交叉分类 `cs.(CL|LG|DC|AI|CV|RO|AR|PL|OS|PF|IR|MA)` 和标题及摘要前段主题同义词检索；另看相关标题的全称、缩写与章节主线的具体交叉点，补查弱召回的 search、target/semantic/vision、推理系统接受长度/通信及近邻修订。不按任何关键词直接准入；读可能有贡献者的完整题摘，再定点读方法、对照及限制。
- 宽列表不逐项题摘或全文审。先按 arXiv ID × 事件去重。官方 `Showing new listings` 和条目位置决定这次 arXiv 公告；版本、提交时间和可更早见的作者/正式档只用于限定身份与去重。New v1 的正面证据连到精确 HTML；修订只审当前精确版本中有影响的段落，和上一版比较用于确认差额，不搬旧方法或旧数字。用户暂停的机构/不可分材料、具名记录、科学应用不扩扫；安全排除与评价只记非操作性原因、证据权限。
- 首批校准（不同于报告作者的上游复核者）：Sora，#22、#32、#62、#81、#102、#106、#153、#238 可审；#31 科学应用、#148 综述、#190（待定点诊断）、#335（看是否实际有模型机制）为排除锚点。文字记录不替代报告 §6 的独立终审。
- 进入证据段的 New 位次：#16, #22, #32, #37, #42, #62, #63, #68, #79, #81, #92, #97, #102, #103, #106, #110, #117, #134, #136, #153, #154, #164, #176, #182, #220, #228, #232, #238, #250, #288, #292, #304, #309, #321, #331, #340, #347, #351, #361, #364, #370, #372。各家族、分数、边界及 Books 处置见报告。Cross 未出现额外符合条件的项目家族；检查停在 #417（下一段 Replacement #418）。

### 排除、并表与版本信号

| 位次和身份 | 实际窗口、贡献或必要对照 |
| --- | --- |
| #1 [2412.04473v1](https://arxiv.org/abs/2412.04473v1), #9 [2412.04485v1](https://arxiv.org/abs/2412.04485v1) | 通用 Transformer 在网络包检测的应用、已有 LLM 在 RTL 应用；题摘未给可以改变基础模型设计/部署的通用证据。安全内容不追复现。 |
| #31 [2412.04526v1](https://arxiv.org/abs/2412.04526v1) | 蛋白熔温预测属项目暂缓范围，按题摘主题停止，不经表示章节引入。 |
| #67 [2412.04623v1](https://arxiv.org/abs/2412.04623v1) | 生成先验在 amodal mask/遮挡补全的领域任务有效；不是动作一致的持久状态或验证长程 dynamics。 |
| #112 [2412.04718v1](https://arxiv.org/pdf/2412.04718v1) | 题摘声称训练效率，定点方法和实验只给 adaptive 训练/SQuAD/GLUE 结果，没有为可比到达同 quality 的耗时、训练参数规模或新操作系统路由提供足够设计证据。 |
| #128 [2412.04747v1](https://arxiv.org/html/2412.04747v1) | 学位论文按其组章定点看；Hector 章偏关系图模型，汇总现有系统，未把整个综述作为独立新机制。 |
| #144 [2412.04776v1](https://arxiv.org/abs/2412.04776v1)、#349 [2412.05232v1](https://arxiv.org/abs/2412.05232v1)、#527 [2408.08926](https://arxiv.org/abs/2408.08926)、#562 [2410.01294](https://arxiv.org/abs/2410.01294)、#594 [2411.01084](https://arxiv.org/abs/2411.01084) | 范围包括生成或复制可操作的后门、规避或攻防任务。由题名/风险信号隔离，没有使用实现、运行脚本、攻击步骤、结果配方或安全许诺。 |
| #148 [2412.04782v1](https://arxiv.org/abs/2412.04782v1) | 可持续性综述汇总环境/经济议题，不提供可比部署用量实验以改变核算方式。 |
| #186 [2412.04857v1](https://arxiv.org/html/2412.04857v1) | 数学合成数据设计通过贡献初判，但两次题名定点查出 [OpenReview CIcMZGLyZW](https://openreview.net/forum?id=CIcMZGLyZW)，公开读者 `everyone`，`odate=1730873924067`（2024-11-06 14:18:44.067 +0800），原附件 `/pdf/f8c52bbfb2b6029419e776355a1714eb3cb86d80.pdf`。同作者、完整摘要与 arXiv 的 formal mutation、求解器、LLM 改写/试验同核心；[正式会议 §2–4/6](https://proceedings.neurips.cc/paper_files/paper/2024/file/29d319f7c1513c9ecd81d3a6e9632a6e-Paper-Conference.pdf) 识别同族。OpenReview 当前 PDF 抓取受验证页限制，未逐字认证旧版；本次新载体没有具体修订信号，按更早公开归 11-07，不重复评分。 |
| #190 [2412.04862v1](https://arxiv.org/html/2412.04862v1) | 定点查 admin note 与 §2/§3：重叠提示是文本重复，不是撤回。型号配置、上下文开关和榜单未隔离 architecture/训练量/长上下文策略的变化，不因授权/规格和成绩作为新机制。 |
| #194 [2412.04871v1](https://arxiv.org/html/2412.04871v1)、#208 [2412.04903v1](https://arxiv.org/html/2412.04903v1) | 蒸馏改写上平台与 critic+DPO+SFT 的配方可用，但与成熟分工相比未给足够正交控制，不能把整套服务或组合结果说成新的基础机制。 |
| #248 [2412.04984v1](https://arxiv.org/abs/2412.04984v1) | [Apollo 原始发表页](https://www.apolloresearch.ai/science/frontier-models-are-capable-of-incontext-scheming)及[当时原件](https://www.apolloresearch.ai/s/in_context_scheming_reasoning_paper.pdf)已有 12-05 日期，同核心评价不因 12-09 入 arXiv 再计；只核目的、身份与日期。 |
| #335 [2412.05196v1](https://arxiv.org/html/2412.05196v1) | 12-09 arXiv 公告，[DeepMind 12-06 条目](https://deepmind.google/research/publications/120972/)仅机构题摘；定点方法/实验确认是已建确定环境、给定策略/可学 rerooter 的 Levin 搜索重加权，证明/实验的设计对象是搜索步数及 decomposition，不直接证模型训练、LLM 规划或 Agent 接口。保留该具体排除，不因机构拉入。 |
| #354 [2412.05243v1](https://arxiv.org/html/2412.05243v1) | 方法用已知布局绑定拼图文案，§3–4 对照展示指定文档类别训练数据有益；近似成熟的自动合成标注，未拆清真实/合成分布和组合机制带来的可迁移证据，不与 MAmmoTH-VL 的受控重写/filter 混计。 |
| #355 [2412.05244v1](https://arxiv.org/abs/2412.05244v1) | [OpenReview D9liZ0D8z8](https://openreview.net/forum?id=D9liZ0D8z8) `everyone`、`odate=1728008565725`（2024-10-04 10:22:45.725 +0800），原附件 `/pdf/1d23f406b8038960cc74d4703c924b7c362bb19f.pdf` 的题摘和当前正文同 WaveToken、分尺度系数、阈值量化、预测和 42 数据评测。arXiv 首载不是正文首公开；无独立修订信号，仅回真窗，不按当前后续 PMLR 日期重计。 |
| #369 [2412.05271v1](https://arxiv.org/html/2412.05271v1) | [作者 InternVL2.5 2024-12-05 技术博客](https://internvl.github.io/blog/2024-12-05-InternVL-2.5/)披露核心架构/配方/scale、权重与原报告入口。定点核 arXiv §3–6 的已述机制与追加语言对照，未发现足以独立改变设计的可归因增量；不再计模型发布。 |
| #371 [2412.05275v1](https://arxiv.org/html/2412.05275v1)、#376 [2412.05280v1](https://arxiv.org/html/2412.05280v1) | 前者以扩散注意力做给定视频的局部动作迁移，§4 对照是编辑一致外观；后者点条件生成及 4D view rendering 的验证是限定驾驶画面，不是策略行动后可验证的状态反馈。未延伸为统一世界模型机制。 |
| #381 [2412.04514v1](https://arxiv.org/abs/2412.04514v1)、#398 [2412.04912v1](https://arxiv.org/abs/2412.04912v1)、#403 [2412.05035v1](https://arxiv.org/abs/2412.05035v1) | Cross 中的并行 Voronoi 属通用几何，另外两项目标为图像压缩感知/语义，未证所采用的内容压缩能改变基础生成、融合或模型执行合同。 |
| #473 [2404.19248v2](https://arxiv.org/html/2404.19248v2) | 专核 quantization transition-rate 的修订信号。v1 已有 transition-rate 调度与图像实验；v2 的 DeiT/检测、比较扩展作为 CV 工作点，未改这条机制，也不推 LLM native low-bit 可用性。 |
| #494 [2406.07057v2](https://arxiv.org/html/2406.07057v2)、#495 [2406.08391v2](https://arxiv.org/html/2406.08391v2) | 相邻版定点核主体任务、评价和修订说明：附录题图/资料表或 camera-ready/致谢扩写并非可采用的新失败分布；不复述隐私或不安全测试方法。 |
| #513 [2407.04346v3](https://arxiv.org/html/2407.04346v3) | 移动 GUI 的 v2→v3 对照修正表、增示例与界面实现说明；没有改变对真实执行权限、可靠性或外推的结论，不因多样例重计。 |
| #539 [2408.14471v2](https://arxiv.org/pdf/2408.14471v2) | 榜未给 HTML 版本，按 [官方版本史](https://arxiv.org/abs/2408.14471) 确认 v2，定点对比 v1/v2 的 52 页 PDF 方法、compute 条件及主要发现。术语、表述和 camera-ready 细化不改变数据流顺序、记忆增强 FLOPs 或持续预训练的设计判断。 |
| #571 [2410.08261v3](https://arxiv.org/html/2410.08261v3) | 当窗为 v3，不是 v2；定点比较两版方法、图表、采样步数和 CFG，正文段落、图题和表文字不变。v2 相对 v1 附加的图像对照不是本窗新修订。 |
| #593 [2411.00769v3](https://arxiv.org/html/2411.00769v3) | [12-03 官方榜](https://web.archive.org/web/20241203042901id_/https://arxiv.org/list/cs/new) 已列前次修订 v2；v3 对 v2 的附 D.1/T7 数据/设计、D.4/T10–11 生成时延与评估表不变，相关正文也不变。v2 增量是窗外线索，不能把不完整 2×2 对照或静态生成延迟搬作 v3 的闭环性能。 |
| #608 [2411.15124v2](https://arxiv.org/html/2411.15124v2)、#610 [2411.16740v3](https://arxiv.org/html/2411.16740v3)、#612 [2411.18055v2](https://arxiv.org/html/2411.18055v2) | 比对明确技术信号：Tülu 3 未发现上述核心方法的增补；Haystacks 写 correct version，但 v2/v3 正文与评价表未显示假设改变；FAMES 核 clipping 段标题和表未见方法变化。以实际增量而非标签处置。 |
| #625 [2412.01770v2](https://arxiv.org/html/2412.01770v2)、#626 [2412.02030v2](https://arxiv.org/html/2412.02030v2)、#636 [2412.03205v2](https://arxiv.org/html/2412.03205v2)、#638 [2412.03517v2](https://arxiv.org/html/2412.03517v2)、#641 [2412.03704v2](https://arxiv.org/html/2412.03704v2)、#647 [2412.04315v2](https://arxiv.org/html/2412.04315v2) | 分别检查 scaling 实验、单步生成、题集/污染、几何合成、VisVM 搜索对照、capacity-density 测量的相邻版方法、表和图标题；未见本窗增加可采用的设计/评价。Densing Law 的首图展示修订不重计理论。 |
| 其余明确范围外条目 | 传统控制/推荐、CV 特定应用、量子、领域预测、医学材料等只需窄筛路由，不建立逐项审阅队列。 |

## 机构查证与停点

- OpenAI 官方 RSS 中 12-09 北京 08:00 system card、18:00 product release；同窗艺术工作流三篇与一篇普通 product/team guide 不提供新系统证据；12-05 Pro/o1 为窗前就近记录。系统卡新证据按风险控制/provenance 与测量范围单独审，不混二月首次技术报告。
- Anthropic Research 与日期附近新闻（12-03 Trainium2/蒸馏至 12-12 elections）及 `site:anthropic.com` 目标日主题补检无具名当日机制；Google Research 当月第 1 页 12-10→12-04 的 12-09 是量子纠错，DeepMind Publications 页 3 的近窗 12-04 到 12-10，其中研究平台 12-06 LTS 是题摘线索，arXiv #335 已关闭。Machine Unlearning 机构条目原标 12-10 不并入。
- Meta FAIR 网页入口首次工具读取失败，直接 `curl -fsSL --compressed` 恢复 [页 11](https://ai.meta.com/global_search/?page=11)，实际 12-12 BLT→12-11 Croissant→12-10 Flow Matching Guide→12-09 Discrete Flow Matching→11-20 FlashAttention-3；[Discrete Flow Matching 早稿](https://arxiv.org/abs/2407.15595v2)已有公开正文，机构收录不重计。[Meta PR 236](https://github.com/meta-llama/llama-models/pull/236) 2024-12-06 16:24:09Z 和[发布者原发的 X 公共元数据](https://cdn.syndication.twimg.com/tweet-result?id=1865071436630778109&lang=en&token=1) 16:30:56Z 均为北京时间 12-07，模型卡民用日期标签不覆盖具名事件；仅限定可核事件。
- Qwen RSS 发布日期本来为 +0800，从 QwQ 11-28 查到 QVQ 12-25；DeepSeek API 09-05 至 12-10 V2.5；Kimi changelog 12-02 至 2025-01-13，另核组织页和主题日期，现行目录无可归窗具名事件。腾讯暂停整源，不启动浏览或替代入口。
- Z.ai 首查官方 Research 再及技术公告与发布日志，MiniMax 查 EN/中文/Agent；现行可达目录加 `site:zhipuai.cn / docs.z.ai / minimax.io / minimaxi.com / minimax.cn` 的日期 + model/LLM/inference/agent 定点补查仍无法恢复所需历史证据。此处仅隔离 §5 缺口，不说今天没有任何发布。
- Seed 的官方英文 `get_article_list_v2?article_type=1/2&publish_year=2024&count=20&page_token=0&order_desc=true`（`x-tt-locale: US`），用 `ArticleMeta.PublishDate` 毫秒转换北京时间：论文页 19 条，近项 12-19（274/241）到 12-08（231 MaskBit）、12-03（149）；博客页 12-12（2450）到 10-11，p20 空。MaskBit v2 仅提交日 (2024-12-08T19:55Z) 不是公告日；下一北京时间 12-10 的当日榜可查，不算本窗。
- ERNIE 官方博客加千帆日志 2024 年 12 月段一直看到 12-10→12-09→12-05。12-09 行仅列 SDK 可查询支持批推理模型和数据管理 API，不是新的执行路径；MiMo 官方首开源 2025-04，本源不适用；MiniMax 历史档受阻。
- 表外 xAI [原文](https://x.ai/news/grok-image-generation-release)只披露交错图文预测的自回归 MoE 与逐步铺开；缺路由/codec、可比较实验或可复用的机制边界，不因品牌宣称及未定时区媒体标签追加正面材料。Apollo、NeurIPS 与 OpenReview 只有上表具名定点归并，未读取其余源。OpenReview API 用 `notes/search?term=<精确题名>&content=title&limit=6` 核上述两个具名记录；不处理用户暂停材料。
