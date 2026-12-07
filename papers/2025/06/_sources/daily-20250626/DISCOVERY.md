# 2025-06-26 Daily：公告和来源找回

窗口只含北京时间 2025-06-25；未加载 Weekly 的候选或结论。首轮执行 2026-11-23 16:24–16:29 +08:00。

## arXiv 日期原件和停止边界

原命令请求 `https://web.archive.org/web/20250625130000id_/http://arxiv.org/list/cs/new`，HTTP 200 跟至[官方 HTML 回放 `20250625131101`](https://web.archive.org/web/20250625131101id_/https://arxiv.org/list/cs/new)，抓取时刻 `2025-06-25 13:11:01Z = 21:11:01+08:00`，页首标题 `Showing new listings for Wednesday, 25 June 2025`。原件 2,316,065 字节，SHA256 `894c0f7eac060dee4f3bd50751c3f7d6dd6a01ce26b67213a25943c92888f20a`；同一页 [1]–[775] 完结，三段 New 435 / Cross 67 / Replacement 273。快照只证明当时已可见，不把抓取时刻写成发布时间。

- [前一捕获 `20250625005439`](https://web.archive.org/web/20250625005439id_/https://arxiv.org/list/cs/new)同样在北京时间 06-25 可见，但标题是 Tuesday, 24 June、856 / 79 / 492。其第一批 `2506.17223` / `.17224` / `.17226` 的精确 findable DataCite `registered` 是 `2025-06-24T02:18:35.000Z` / `02:18:36.000Z` / `02:18:39.000Z`；不是当前日的新事件。[对照 DOI](https://api.datacite.org/dois/10.48550/arXiv.2506.17223)。
- 当前原件第一批 [`.18916`](https://api.datacite.org/dois/10.48550/arXiv.2506.18916)、[`.18919`](https://api.datacite.org/dois/10.48550/arXiv.2506.18919)、[`.18920`](https://api.datacite.org/dois/10.48550/arXiv.2506.18920)的登记方 `arxiv.content`、`findable`，`registered` 分别 `2025-06-25T01:39:36.000Z` / `01:39:40.000Z` / `01:39:41.000Z`，该字段不等于时刻锚点以外的实际公告时间。与[当时适用的 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及当天原公告同见；日榜标题、提交字段、DOI 登记与网页存档时间是不同口径。
- [后一捕获 `20250626005537`](https://web.archive.org/web/20250626005537id_/https://arxiv.org/list/cs/new)仍显示同一个 Wednesday 标题，结构 434 / 68 / 273，2,316,679 字节，SHA256 `b5cec60f3c22552cd0a25a812fe7610ef72aac1dc6b30d0d1c3d1e91e8495561`。该镜像不是下一天新事件；分栏漂移继续定点复核。

以下词组以相关分类分类号是否出现在主或交叉分类作入口，匹配题名只召回；再读完整题摘和当前官方纠错状态。其他题名有界补检，不将 775 变成逐遍筛选队列：

1. `cs.CL` / `cs.LG` / `cs.DC` / `cs.AI`：tokenization、MoE/iterative routing、long context、attention/KV、test-time/chain-of-thought、预训练/后训练/强化训练、reward/model evaluation。
2. `cs.CV` / `cs.RO` 及交叉主类：VLA、world model/latent dynamics、video generation、diffusion language、视觉语言推理/表示/预训练。
3. `cs.DC` / `cs.AR` / `cs.PL` / `cs.OS` / `cs.PF` 及相关交叉：distributed/parallel training、GPU/communication/kernel、量化、KV、speculative/efficient decoding、执行计划/serving。
4. `cs.IR` / `cs.MA` / `cs.AI` / `cs.CL` / `cs.LG`：RAG、retrieval、tool call、agent trajectory/planning/evaluation/memory、multi-agent collaboration。

初次各词组题名命中 26/18/10/13，可交叉重复且未等于审阅数。补检再看 reward hacking、distributed verification、cache、压缩和评测标题的明确近邻。下表记实际判断，不对没有读到的正文签字。

| 公告顺序 / 身份 | 首批判断依据 | 结果 |
| --- | --- | --- |
| New #2 [2506.18919v1](https://arxiv.org/abs/2506.18919v1) MemeMind | 读完整题摘；双语图文有害 meme 的 CoT 标注和本任务检测框架，不支持一般跨模态安全判断/评价盲区。 | 排除，独立校准通过。 |
| New #20 [2506.18945v1](https://arxiv.org/abs/2506.18945v1) CoE | 从并行 top-k 改成同一层用中间状态重新选择专家的串行轮次；可改变同预算下架构比较，非 GPU 网络节费。 | 准入，独立校准通过。 |
| New #36 [2506.19004v1](https://arxiv.org/abs/2506.19004v1) Broken Tokens | 同串同词表更换切分，局部表现改变，base 与 instruct 的输出稳定性不同；影响评估输入合同，而非可替换整个词表。 | 准入，独立校准通过。 |
| New #46 [2506.19037v1](https://arxiv.org/abs/2506.19037v1) Plan for Speed | 从独立置信度选择换成位置串并行分组，改变计算预算和质量之间的比较；不换 denoiser。 | 准入，独立校准通过。 |
| Replacement #691 [2506.11558v2](https://arxiv.org/abs/2506.11558v2) DaMO | 原日榜与现存 [Submission history](https://arxiv.org/abs/2506.11558) 均有撤回信号；v2 提交 06-24 11:59:30Z、日榜落窗，作者称有实质错误和结果不全；v3/v4 是另窗。 | 独立核 v2 是实际撤回版本；既有日报仅引 v1，v1 原页标示「较新版本撤回」。未发现 Books 以 v2 作依据。不评分、不准入、不用撤回对象支持正结论。 |

首批 3 入选与 #2 独立校准由 `/root` 实读精确题摘完成，日期纠正也已核对；不是日级通过。

## 主题后批和替换件

按同源 HTML 的 `dt/dd` 分割取公告顺序、arXiv ID、分类、当时题目/摘要/评论；HTML 链接的版本与官方 `Submission history` 联合，不把 PDF 片段含版本标记当新发现。用两份快照排序比较全体 **ID/标题/HTML 版本/分栏**，唯一差异是 `2506.19464` 在 06-25 原档 New、后来显示 Cross；775 个材料身份没有新增或删除。该文是医学影像特定模型风险，属暂缓领域、不采用或复现其中攻防流程；变化只记元数据。未把全量 ID 对比当逐篇题摘评审。

本次明确读完整公告题摘或核具名条目：`2506.18919/.18945/.18946/.18959/.19004/.19037/.19067/.19109/.19187/.19209/.19235/.19248/.19257/.19303/.19385/.19399/.19465/.19466/.19498/.19500/.19502/.19505/.19579/.19599/.19692/.19697/.19733/.19743/.19767/.19785/.19830/.19833/.19835/.19842/.19846/.19848/.19850/.19852`。各主题题名命中置于同一池去重，首批和正文之外代表性取舍如下；日期不影响的排除不另追每篇首公开。

| 顺序 / 类型 | 排除或有界判断 |
| --- | --- |
| #21 DiffRIS、#119 RecLLM-R1、#264 MATE、#379 NEAR²、#421 MAM | 分别是遥感分割、推荐业务 GRPO、无障碍格式路由、商品检索、医学诊断角色组织。摘要的新增结果在局部应用上成立与否不改本项目主线机制；不以多模态/CoT/多 Agent 关键词准入。 |
| #29 [From Web Search towards Agentic Deep Research](https://arxiv.org/html/2506.18959v1) | 从完整摘要定点到缩放图与描述；混用既有实验的插值平面是设想，不是控制比较新证据。对外不把愿景当一般规律。 |
| #56 MEDEA、#154 Tactile-Vision model、#301 Fake or Real | 前者主要是超低功耗异构平台的发作检测 workload；中者 35 物体属性估计局部融合；后者比较桌面真实/打印对象的描述质量，未隔离可泛化的 VLA 控制机制。 |
| #201 CID-GraphRAG、#242 KunLunBaizeRAG、#311 ECCoT | 意图流/语义两路径只在客服任务评价；组合检索、路由、课程和 RL、指标共同变化未支持单一可复用边界；主题和句向量代理筛分不等验证真实因果。KunLun 定点读 §2 的训练与奖励取舍，只以其具体组合事实关闭，不把多跳 RAG 关系本身当作准入。 |
| #209 VeilProbe | 仅以完整摘要核入围：已知正负样本/文本读数的黑盒 membership probe 不承载成员真值或普适泄露保证；没有看到强度/数据时序变化下可承接的数据合规决策。本报告不采用检测步骤、性能或安全承诺。 |
| #359 轻量 SVD replay、#400 SimBelief | 前者通用增量分类记忆对照、未与 LLM/基础模型或 Agent memory 机制建立直接证据；后者是连续动作 MuJoCo/panda-gym 的既有 ICLR 2025 元 RL 根，摘要只支持特定任务辨识，不把晚入 arXiv 视同新跨模型 world-state 机制。 |
| #420 Bind-Your-Avatar | 以同屏双角色说话音画同步为目标评估，摘要把几何先验和 mask refinement 一并改变；不能把单视频场景的质量排名泛化作通用生成模型绑定接口。 |
| Repl. #672 [MCP-Zero v4](https://arxiv.org/html/2506.01056v4) | v3→v4 定点机械/语义对照：引言和摘要写法，§4 dataset schema 段移入新增 Fig.4、后图重编号；工具路由接口及主评价读数不变。不是 MCP 协议规则变化，不重复处理已有 v1 事件。 |
| Repl. #708 [TrainVerify v2](https://arxiv.org/pdf/2506.15961v2) | 两版 21 页提取全文差异仅单位拼写 `Northeast`→`Northeastern`；方法、图等价与运行边界未改，不影响已有 Ch36，评分/Books 不重复。 |
| Repl. #712 [Long-Context Generalization with Sparse Attention v2](https://arxiv.org/html/2506.16640v2) | v1→v2 题名同，局部 §3.3 术语澄清、§4.1–2 增长/位置偏置说明、Limitations 单独标题及引用；稀疏归一化和位置偏置相互作用是已有实验，受测 Table 1 不变，不新增生产读量保证。 |
| Repl. #612 [Meta-Reasoner v3](https://arxiv.org/abs/2502.19918v3) | 精确 v3 官方评论说明纠正 v2 所含不适当内容；未提出具名的方法、配置、评价结论变化。按用户范围留为行政纠正记录，未解读前版或纠正载荷，不采用、不评分。 |

本窗另需作为日级复核样本的防御相关实例包括 #73 早期检测（只采误报/漏报比较及其局部限制）、#127 MSR-Align（只采防御监督范围和测量边界）、#209 VeilProbe 不采用及 `.19464` 医学影像排除。未采用或复现任何攻防测试载荷。JoyAgents-R1 #430 只读 [精确 v1](https://arxiv.org/abs/2506.19846v1)；现存聚合页标题 HiMA-Ecom 是 2026 年修订，不用于本窗证据。

## 每日机构与定点补检实际范围

- **OpenAI**：[2025-07-01 Research 主页](https://web.archive.org/web/20250701212322id_/https://openai.com/research/)及[2025-07-02 Research Index](https://web.archive.org/web/20250702152123id_/https://openai.com/research/index/)经 gzip 正常解码；Index 可见首批最新研究 [6 月 18 日 Emergent Misalignment](https://openai.com/index/emergent-misalignment/)、[5 月 23 日 Operator addendum](https://openai.com/index/o3-o4-mini-system-card-addendum-operator-o3/)和旧模型发布，外加同官方域、日期邻接的模型/系统定点检索。止于归档首屏及具名原件日期，不把帮助中心更新/宕机当研究。
- **Anthropic**：[2025-06-25 03:20:59Z Research 原页](https://web.archive.org/web/20250625032059id_/https://www.anthropic.com/research)中有 `publishedOn` 06-16、06-18、06-20，后者为 [Agentic Misalignment](https://www.anthropic.com/research/agentic-misalignment)；06-24 的 `_updatedAt` 是目录更新字段。回放仅覆盖上午快照，辅以官方域 06-24～26 的模型/Agent/可靠性题名与具名原文，不把快照未列项直接记全日零命中。
- **Google**：[DeepMind Publications p2](https://deepmind.google/research/publications/page/2/)有 06-20、06-23、06-26 邻接，核 [On-Device Robotics](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/)的作者页面 `2025-06-24`；Google Research 页为当前筛选索引，仅补 06-24～26 的模型/训练/推理/多模态定点。表外同域 [Gemini CLI](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-cli-open-source-ai-agent/) `datePublished 2025-06-25T13:00:00+00:00` = 当日北京时间 21:00，与 [台湾译文 06-26](https://blog.google/intl/zh-tw/products/cloud/gemini-cli-your-open-source-ai-agent/)各自独立；读埋点/工具核心发布说明，产品接入、配置和预览额度不构成新的工具授权、运行时状态或 MCP 协议证据。未据此扫这些项目的普通提交。
- **Meta**：[2025-06-25 03:54:24Z Research 原页](https://web.archive.org/web/20250625035424id_/https://ai.meta.com/research/)可解码，可读 Code Llama/V-JEPA/META Llama 3 当时推荐，不是按日完整目录。官方域模型、训练、生成检索近界 [06-27 Seamless Interaction](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics)，未拿关键词无命中当日级完整档案。
- **Qwen**：[旧站 /page/2](https://qwenlm.github.io/page/2/)从 07-22 到 04-29，覆盖 06-27/06-26/06-05 相邻发布。**DeepSeek**：[公开研究与新闻目录](https://deepseek.com/en/news/)和[模型更新记录](https://api-docs.deepseek.com/updates/)查到 08-21 → 05-28 区间。**Moonshot**：[平台日期列表](https://platform.kimi.com/blog) 07-11 → 05-06， [Kimi-Researcher](https://moonshotai.github.io/Kimi-Researcher/)精确日期 06-20。均只指已查日期栏及官方域主题切片。
- **智谱**：[Research](https://www.zhipuai.cn/zh/research)目前为较新披露，日期查询回放最近 2026-06-28；另核 [GLM-4 更新段](https://github.com/zai-org/GLM-4#project-updates)，04-14 基座至 07-02 视觉推理，无足够的历史研究目录全窗。**小米**：Wayback 对 [MiMo](https://mimo.xiaomi.com/)目标日最近回 2025-12-17；[MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL)可见早期模型与 `2508` 权重/检查点说明，未能从当前官网和作者项目证明完整日段。**MiniMax**：[研究 Blog](https://www.minimax.io/blog)目标日最近回放 2026-06-01；[06-19 Agent 公告](https://www.minimax.io/news/minimax-agent)明确 M1 前两天已发布，[07-14 技术研讨](https://www.minimax.io/news/minimax-m1-technical-seminar-2)窗外及 [M1 作者项目](https://github.com/MiniMax-AI/MiniMax-M1)只对具名版本。
- **Seed**：`20250817203449id_` 返回 162246 字节、SHA256 `5f2411dde8311f06ce73baac9d9fdae53b7f9406da0a0c087a082257cd88a6c4`；论文目录首屏从 08-13 至 05-31，06-26 Active Reward Modeling 紧接 06-20 Polybasic Speculative Decoding，日期窗口已穿过，下一页早于末行未再打开。独立的 [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation)相邻是 05-19、06-25、06-28；Seed1.6 的[原始图](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymcbm2sp1.png)HTTP 200、6798×3416、SHA256 `06270113c8c46062c331e27f24ecb54ab5e1d714f026dd0aa42fbc4b1b24caf3`，视觉核对三模式。对应机制已有 05-20 原论文，只收本次发布的工作点，不把型号字符串前移。
- **百度**：[06-30 09:24Z 中文 Blog 抓取](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)解码后首页仅 06-30 开源稿；临近[PDF 技报](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)原页日期 06-29，当前[研究目录](https://ernie.baidu.com/research)也只回到 06-30。已查到目前可见边界，不能回推 06-25 完整旧索引。
- **按需/补检**：受控查苗头仅 Gemini CLI 原始发布、其时戳与译文，以及官方域 JAX/PyTorch、vLLM 等定点日期查询；无确切窗内的注册按需项目重大 release/RFC/协议或会议批次触发。论文引用的历史软件版本、研讨或标签不算工程变更事件。腾讯混元及用户停查的 OpenReview 原件没有获取正文、替代页或复核；不因此作否定覆盖判断。
