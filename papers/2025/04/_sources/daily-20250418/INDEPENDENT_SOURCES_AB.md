# 2025-04-18 非作者具名回执：机构切片、FramePack 与 FLIP

复核者：Codex（本日非作者）。仅核 [ORG_A](ORG_A.md) 及两项具名准入；北京时间 2025-04-17 对应 UTC `[2025-04-16T16:00:00Z, 2025-04-17T16:00:00Z)`。未生成作者证据，不代签正式候选审阅、Books、其它来源或整日。

## OpenAI：首包准入，三篇原文日期分别保留

- **Codex CLI 首包：通过准入，2+2+2=6，静态防护定点复核通过。** 独立按[官方 npm registry](https://registry.npmjs.org/@openai%2fcodex) 排时间：可见最早版本 `0.1.4160940` 发布于 `2025-04-16T17:04:25.456Z`，即北京时间 **04-17 01:04:25.456**。同一 [tarball](https://registry.npmjs.org/@openai/codex/-/codex-0.1.4160940.tgz) 2,966,462 B；独立重算 SHA-1 为 `4fc8250b3950cea2011687b25e769158dbb80878`，SHA-512 SRI 同样匹配。包内 manifest 是 `0.1.04160940`，不是另一件发布。tar 仅三项，source map 的 agent loop、审批、宿主处理、Seatbelt 和 raw 执行源码与 registry 的 `gitHead=ae7b518c53cfb29cea518e5506a61dcec80edcee` 对应定点原件逐字节相同。
- [固定 agent loop](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/utils/agent/agent-loop.ts#L505)区分模型的单工具结构化提案、按 call ID 回传结果与宿主自己的补丁处理。[固定审批](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/lib/approvals.ts#L45)及[宿主执行处理](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/utils/agent/handle-exec-command.ts#L74)把策略批准、限定写入范围和执行隔离分责；macOS 有默认拒绝、限域写入的 Seatbelt 路径。批准结果不是 OS 隔离证明；该版本有一条静态隔离路径不等所有调用或平台均被隔离。未运行包或安全实验，不授运行时安全保证。只以首包作为可版本化实现证据；`AGENT-TOOL-CALLING` [Ch78 §安全执行需要 Preventive Gate 与 Evidential Gate](../../../../../books/part-07-agent/78-tool-calling.md#L751)已分提案、授权、效果与独立回执，无书稿拟写。
- **目录与同时证据。** 重新请求并解析[官方 RSS](https://openai.com/news/rss.xml) 1,440 项，本窗 0 项，三份同族各记 `04-16 10:00Z`（北京时间 04-16 18:00）。[Research Index 04-18 回放](https://web.archive.org/web/20250418230101id_/https://openai.com/research/index/)实页 238,273 B，9 张正文卡，前三即这三篇；卡片不证明首次可读。[官方直播](https://www.youtube.com/watch?v=sq8GBPUb3rk)实际 `startTimestamp=04-16T16:50:16Z`，北京时间 04-17 00:50:16。[社区首帖](https://community.openai.com/t/1230164.json) 14:27Z 创建、17:33Z 编辑，现存首帖不载三篇正文；后帖 17:13/17:17Z 可见具名链接，其中前一帖有后编辑。这些不是同工件的首次部署证明。

| 正文 | 实体与实际回放界 | 本窗判断 |
| --- | --- | --- |
| o3 / o4-mini 产品文 | [实际回放](https://web.archive.org/web/20250416170840id_/https://openai.com/index/introducing-o3-and-o4-mini/)独立确认标题、canonical 与 HTTP 200 Memento：04-16 17:08:40Z → 北京 04-17 01:08:40 | 已证不晚于此时可读；RSS 与回放夹着窗首，不能用直播或 npm 时点替代正文。 |
| Thinking with images | [实际回放](https://web.archive.org/web/20250416173601id_/https://openai.com/index/thinking-with-images/)同样确认独立正文和 04-16 17:36:01Z → 北京 04-17 01:36:01 | 单独的视觉推理说明；不借产品文替代更早原件。 |
| o3 / o4-mini System Card | [实际回放](https://web.archive.org/web/20250417045221id_/https://openai.com/index/o3-o4-mini-system-card/)同样确认正文和 04-17 04:52:21Z → 北京 04-17 12:52:21 | 只证明该系统卡页已见，不承接后续增补的时间，也不认证较早同版卡已可读。 |

三份正文在已核时点之间不能各自约束首次公开归属，暂不列本窗确定候选、不计作零证据。只有可给该工件补定初次可读侧界的同期正式链接、带时标原件或实质修订记录才定点重开。不要以发布族的任一工件替另外两篇补时间。

## Anthropic 与 Google：实际范围和缺口

- **Anthropic：本切片通过。** Research 04-12/04-19 两件真实历史页（370,069/370,139 B），独立解析 Publications 顶部同为 04-08 15:00Z Education Report、随后 04-03 14:32Z Reasoning Models。04-20 News 实页的 Claude Research 实际 `publishedOn=04-15T16:35Z`（北京 04-16 00:35），其前 Max Plan 04-09 17:00Z。Engineering 的 04-07/04-25 两档可见 03-20 Think tool → 04-18 Claude Code guide；[历史正文实页](https://web.archive.org/web/20250420034405id_/https://www.anthropic.com/engineering/claude-code-best-practices)的原 `publishedOn` 只有日级 04-18。当前 URL 已改跳现行文档，不能拿 live 页面证明历史日期。只签三个目录和具名原件的可见范围，不能填补快照间或其它渠道。
- **Google Research Blog / DeepMind：本切片通过。** [Google Research 四月 Blog](https://research.google/blog/2025/04/)与[单细胞文章原件](https://research.google/blog/teaching-machines-the-language-of-biology-scaling-large-language-models-for-next-generation-single-cell-analysis/)同标 04-17；只作 AI for Science 范围排除，不取方法。次日 InstructPipe Blog 是另一入口，[04-02 Publications 实档](https://web.archive.org/web/20250402165204id_/https://research.google/pubs/)已含[同一工作卡](https://research.google/pubs/instructpipe-building-visual-programming-pipelines-with-human-instructions/)，不按 04-18 Blog 回填本窗。独立看到 [DeepMind Blog p7](https://deepmind.google/blog/page/7/)的 Veo 2 / Flash / Music 三卡；Veo 原件为 04-15 17:00Z（北京 04-16 01:00），[Music 原件](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)为 04-24。[Flash 产品原页](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-flash-preview/) JSON-LD 给 04-17 19:00Z（北京 04-18 03:00），[开发者文](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/)只有 04-17 日级字段，同一 preview，不由它倒推出 API 更早已发布。DeepMind Publications p3 实页可见 04-08 TxGemma 与 04-22 社会技术条目，限该页。
- **Google Research Publications 仍受阻，不记零。** 04-02/04-20 两档分别 249,835/266,532 B；从各自 `data-hot-swap=pub-list` 独立取到 15 个带详情链接的真卡，只重合 3 个；各自另有 86 个无链接占位。支持存在不同真实首屏，不支持逐日排序、全部覆盖或窗内新增。仅等本窗可日定的官方目录，或具名同族有日期的正式原件再重开；DeepMind Publications 的页界不替这条缺口。

## FramePack：本窗作者 PDF，准入 3+3+2=8

[作者站点原 PDF 回放](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf)本次独立直取 HTTP 200、`application/pdf`，响应 `Memento-Datetime=Thu, 17 Apr 2025 09:59:20 GMT`（北京时间 **04-17 17:59:20**）；400,579 B，SHA-256 `e9a1d17075a71cfce89e20476ff9a57e88ebf5cbe47799fa109575c1312a6385`。同时实读作者项目历史页链接 `pack.pdf`。与[精确 arXiv v1 PDF](https://arxiv.org/pdf/2504.12626v1)的题名和两名作者一致，独立用 PDFKit 逐页抽取（两份实为 13 页），去不同的 arXiv 页首水印并归一空白，6,718／6,718 个词元逐一相同。04-19 的同族只定点核这一关系；不给后公告重新计数。快照是同一正文已经公开的实证和时间上界，不把 PDF 生成时间或提交水印当精确首发钟点。

**准入通过，3+3+2=8，交作者做深入正式证据。** 完整题摘的具体差额是以压缩历史帧替代随长度原样增长的 transformer 条件，把固定条件长度和抗漂移采样作为可分别验收的设计；改变训练视频批处理与推理时间一致性的可行性边界，接 `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24。准入不是实测确认：固定条件长度不等全链固定显存/延迟，不据题摘认领训练提速、漂移消失或 Books 整合。

## FLIP #347：可按唯一已证的 arXiv 公告日准入

实定位[官方 CS 当日原榜回放](https://web.archive.org/web/20250417133247id_/https://arxiv.org/list/cs/new)，页头 Thursday, 17 April 2025，New #347 确为 Andreas Plesner、Turlan Kuzhagaliyev、Roger Wattenhofer 的 [2504.12256v1](https://arxiv.org/abs/2504.12256v1)。已通读精确题摘，只校准视觉序列评价的表示失效：同一受测任务的表现会随输入表征改变，不能把原始图输入得分全归为推理能力；也没有等信息、等调用或等成本的证据来证明某种表征普遍更好。**2+1+2=5，标准准入；**只评视觉表示、指标构念与预算混杂，不评价真人核验的可操作性，不收集或提供任何实施材料。

[ETH 官方机构库](https://www.research-collection.ethz.ch/entities/publication/f6dcb764-f200-4f99-901d-63996ac145c2)同作者、同 arXiv ID／v1，但日期仅 `2025-04`。[会方](https://open-foundation-model.github.io/)的投稿、通知和 camera-ready 截止都不是公开原件；04-28 是 workshop 日期，不证明更早或更晚首次上网。两者没有一条带日期的更早可读同稿，故以原榜的 **北京时间 04-17 arXiv v1 公告**纳入，不称全球首发。已知具名 OpenReview 403 不重试；如以后有可信的更早同稿公开实证，只重开此家族归属。与旧批保留结论的具体差别：没有正面早稿证据的月级目录和会期不是日期冲突，不应阻塞已确证的 arXiv 公告归档。

**具名包结论：** 上述复核范围通过；三篇 OpenAI 首公开归属与 Google Research Publications 缺口照实隔离，其它范围及 DAY 未审未签。

## ORG_B：Meta、Seed 与其余国内来源

- **Meta FAIR：实页与具名身份通过，首次可读边界仍保留。** 独立解包 [04-17 16:39:13Z 的精确 slug 原档](https://web.archive.org/web/20250417163913id_/https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)，标题、canonical、187,060 B、SHA-256 `0e1dc1940450f1af933537a97e6316c00ef207010c994ab536a99ef72df75836` 与 [ORG_B](ORG_B.md#meta-fair合发公告和子项分开)一致；正文明确列五件，显示无时区 `April 17, 2025`。独立解析 [AI at Meta 同五件传播页](https://www.linkedin.com/posts/aiatmeta_from-object-localization-to-3d-spatial-activity-7318673372731559936-BDNi)的 JSON-LD，`2025-04-17T16:35:06.414Z`（北京次日 00:35:06.414）位于 **VideoObject.datePublished**，不是官网文章字段，也不当作 LinkedIn 帖子自身的确切创建时间。两个右界之后的见证说明不宜仅凭无时区标签归窗；它们不证明官网此前不存在。
- 从合发原件回读 [PE](https://ai.meta.com/research/publications/perception-encoder-the-best-visual-embeddings-are-not-at-the-output-of-the-network/) 与 [PLM](https://ai.meta.com/research/publications/perceptionlm-open-access-data-and-models-for-detailed-visual-understanding/) 的独立作者摘要与论文入口，区分中间层视觉表征与视频数据/训练工件；两个详情页只给无时区日级 04-17。[Locate 3D 详情](https://ai.meta.com/research/publications/locate-3d-real-world-object-localization-via-self-supervised-learning-in-3d/)同为 04-17，不能由不同日级卡倒推出当时 PDF 时钟。[BLT 模型卡](https://huggingface.co/facebook/blt-7b)明确指向旧论文 2412.09871，能看卡不等于取到权重，文件有访问条件，未申请或尝试绕过。[Coral README](https://github.com/facebookresearch/collaborative-reasoner/blob/main/README.md#updates)只有 04-17 初版日级声明，不能以社媒视频或合发时间补钟点。保持各自工件不入本窗确定候选；只按具名可定日原件、实际权重发布或冲突证据重开，不宣称 FAIR 全档无漏。
- **Seed：实际目录通过，UI-TARS-1.5 贡献排除通过。** 独立复算指定的年度原 JSON：论文 tokens 0/20/40 为 18/20/19，第 40 页 04-22 Prompting Depth Anything→04-15 Seedream 3.0；博客 tokens 0/20 为 15/18，第 20 页本窗有且只有一条非空英文题名 UI-TARS-1.5，近邻 04-16 Seedream，后侧 04-22 条的英文题名为空。用 `ArticleMeta.PublishDate` 转北京，不用 `UpdateTime` 或提交冒充发布。实读 [ORG_B 所引 Seed 原文](ORG_B.md#seed实际目录及-ui-tars-15)与[固定 418fc436 模型卡](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B/blob/418fc436232f34f44e3c14410a318a2aaffd044d/README.md)；HF 日志映射两次写入为 04-16 09:40:51Z（初始）及 13:21:51Z（418fc436），不证明当时外部可读。04-17 是官发事件，不否认产品更新；grounding、完成任务及步数/成本是不同账，延长交互上限或宣传分数不证明新 RL 机制或等预算改进。初代论文不能替 1.5 给算法证据；当前不收新算法、不批准执行权限，不运行。仅在同版机制或权重发布有硬差额时重开。
- **Qwen / DeepSeek / Moonshot：限已见切片。** 实际 Qwen p2 末卡 Qwen3、p3 首卡 QVQ-Max 夹窗；官网重定向提示不抹掉可见卡。DeepSeek API 变更日志 03-24→05-28；Moonshot 平台日志 04-07→05-06。它们不覆盖仓/模型/论文；从既存原响应确认 DeepSeek-V3、DeepGEMM、Mooncake 等具名仓是 GitHub API 限流，不再请求，不记零。只由适用时段具名发布或官方历史原件重开。
- **Z.ai / ERNIE / MiniMax：历史缺口保留。** Z.ai 当前研究目录及 GLM-4 README 的 04-14 版本确见，不等本窗老目录。百度旧博客落到产品页，3 月 16 日和 4 月 25 日官文只约束这两件，ERNIE 具名仓原请求限流。MiniMax 英中现目录、英文 Speech-02 04-02 与 [MCP 官文 04-14](https://www.minimax.io/news/minimax-mcp)可分清；MiniMax-01 原响应限流，Agent 现目录不能还原此日。上述不代整库；只以同窗官方档/发布或具名入口可读而重开。
- **MiMo / 混元。** [首代 Base 元数据](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base) `createdAt=04-29T23:41:27Z`（北京 04-30 07:41:27），[小米 Q1 披露 p.3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)只给首代 4 月。不能据月份或单仓创建时间写“整个首代模型线在 04-17 尚未发布”的确定结论；宜写“所核 Base 工件在窗后，官方首代披露仅月级，未证本窗正式发布”，也不外推其它小米研究。混元保持用户暂停，未接触。

## FramePack 正式证据回读；FLIP 待正式稿

- **FramePack：8 分正式证据通过，Ch24 窄差额成立。** 只核 [NEW_EVIDENCE 中 FramePack 段](NEW_EVIDENCE.md#framepack表外但在窗的同核主稿)和同核 [§3.1 Eqs. (1)–(3)](https://arxiv.org/html/2504.12626v1#S3.SS1)。数学预算是单段新内容 `S L_f` 之外的历史几何和；有限历史严格低于 `L_f lambda/(lambda-1)`，不是整数实现自动保证。Tail 三选项为删除、每尾帧保最小 latent 单元、或全尾池化；若实现给每个尾帧独立非零 token，历史 token 数仍至少线性增长。Tail 是低优先级，不总是最早帧。Patch 和 RoPE 对齐另计开销。
- [§3.3、§4.2–4.4、Table 1](https://arxiv.org/html/2504.12626v1#S4.T1)：同 HunyuanVideo、固定九帧新段、基本压缩配置相配时，vanilla 与反向采样的 Dynamic 有 92.97%→88.76% 的反退、ELO 1080→1225；不是所有量尺齐升，也不把端点/非因果采样收益归给压缩。端点可以先自产，不必是外部真实未来；严格因果直播不能假定已经有端点。8×A100-80G、13B、480p 披露的是 batch 64 的小规模训练可行性，H100 集群做正式训练与消融；作者侧车写“小规模训练吞吐配置”宜换成“**小规模配置下报告的训练 batch 容量**”，不是吞吐测量。单段上界不授全视频恒定计算、恒定显存或消除漂移。
- [Ch24 实际 L468/L470](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L468)两肩分别已有近/中/远历史与真实部署消费自产历史，欠的是“可求和下降 + 整数尾部必须处置”这条判据，不再另讲一遍分档历史。已读 [完整拟段](BOOKS_PRE_FRAMEPACK.md)；建议将两个“更远帧”收窄为“落到最小粒度以下的低优先级历史帧（不一定最旧）”。这是正式证据和 Books 差额回执，不代精确 PRE 或实际 POST。
- **FLIP：** 目前本日能见到的仍是 DISCOVERY 拟准入，未见作者正式证据段；此前独立确定的 arXiv 日与表示失效边界不变。现有独立 5 分与作者拟 6 分仅 Reach 相差 1：在未说明独立跨组件证据前保 `2+1+2=5`，两者都属标准；不因这一分改变日期或是否准入。不作正式书稿或日级签收。

**本次增补结论：** ORG_B 的已查切片与有限停止位置通过，保留上述时间口径纠正和真实缺口；FramePack 正式证据通过，FLIP 未见正式作者稿，未复核另人负责的其余 New。只签本增补，未签 DAY。

## FramePack：修后完整拟段 PRE 通过

**实际逐字 PRE：通过。** 仅批准已更新的 [BOOKS_PRE_FRAMEPACK.md 第 7 行](BOOKS_PRE_FRAMEPACK.md)，含“低优先级历史帧”与首帧仍为 anchor 的反例。不批准旧文，不准同时改两肩。拟稿文件 SHA-256 `6d27dd2c60e15f2f42ff551d8f0ce73485dfce74fa1c7b578795dd2b10f24614`；获准单段正文连同 marker（不含 `> ` 或行末换行）的 SHA-256 `f8e31cac16a069e88b0e88639388cfdbda5e48a1999325273b979ed9220c599b`。

- **原件分责。** 重核同核 v1 [§3.1 Eqs. (1)–(3)、Tail options 与 RoPE alignment](https://arxiv.org/html/2504.12626v1#S3.SS1)及[§3.2 Fig. 1(d/e)](https://arxiv.org/html/2504.12626v1#S3.SS2)。`lambda=2` 且有限优先级序列时，理想历史和严格小于 `2L`，当前生成分段另计。原文最小单元例是 latent pixel；拟文的逐帧至少一个 token 是明确条件，不声称作者的整数实现必然如此。各尾帧若独占非零位置必然随保留帧数至少线性增长；源文保留删除、增长、池化三个选择，合并/丢弃以牺牲逐帧历史换有界输入。第一帧可满精度保留，反证尾部不由帧龄唯一决定；多尺度位置对齐及避免误差传播不是预算上界本身的保证。该上界仅指每段读取的条件长度，不给历史驻留、额外 patchify/重编码、全序列生成/解码或墙时保证。
- **实盘两肩。** [Ch24 L468](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L468)完整上肩讨论噪声窗、历史分档、anchor 与失去旧细节；[L470](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L470)完整下肩接自产历史、训练扰动、额外成本及回退。现文未含几何预算与最小单位尾部反例，顺读无重复或冲突。实盘全章 SHA-256 `ae23367d0b9b9e3518ecb61078965e6979cc92294fea58cbc94ba1387799c9dd`，不同于拟稿头的旧全章哈希；两肩仍唯一、直接相邻，中间仅一空行，去终止换行后的 SHA-256 分别为 `b2a1ef55fab901e29b46622c2272e7d6f7f2595cd0c31a7f8f05f3aaae6251f9`、`21344c156f24ab395d6c1bcd4ff0de33f1bec02678d17c3b6c11efd713de3d7c`，marker 未出现。对这个实际插点确认 PRE；未给其它全章变动签字，也未归因。
- **写后交接。** 作者仅在两肩之间落这一个段落、附单一 `SF-2025-ARXIV-2504-12626` marker。按当前整章基线模拟插入一段及其后空行的 SHA-256 为 `09231f3ded4b6448202b93cdb3a40699759dd2ae27da4f360c9e20042ff8e5b3`，不是实际写后哈希。实际落盘后回报文件哈希、行号和两肩；由非写稿人独立 POST，届时核完整新段、唯一 marker、两肩和除去新增段后的基线。插点或两肩有漂移先重核，不用旧全章哈希覆盖现文。

## FLIP：正式离线评价证据通过

实际读到 [NEW_EVIDENCE 中 #347](NEW_EVIDENCE.md#表征对齐与生成)，此前“未见正式稿”已更新。只复核[精确 v1 Tables 4–6](https://arxiv.org/html/2504.12256v1#S3.T5)的表示及评价边界。Table 4 明确是短训练/验证集合（595 个样本），不是全数据；Table 5 是直接视觉输入的受限对照，Table 6 是一般试验的另一路表征比较，覆盖并非完整交叉。固定下游推理器时读数确会随表示而变，且额外表征不是一律改善。三表不能合并为同一分母、相同信息或等调用/等预算的消融；不给表示变化本身作因果归因，更不从任务分数推出通用视觉推理或现实身份及权限。未读或记录操作、样例或实现。

**正式证据通过，Books 仅报告。** [Ch23 L2458–2462](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2458)实际已分配置、可读证据、答案与预算，本文离线反例不新增章节约束。作者行开头写 6 分，独立校准仍是 `2+1+2=5`：新增证据是单项离线评价中的表示敏感性，未验证跨系统层的部署后果；同属标准审阅，不影响准入和处置。请作者投影时同步 5 分，或另给 Reach 的具体证据再核。不签 DAY。

## FramePack：Ch24 实际写后 POST 通过

复核者：Codex（本日非作者、非写稿人）。**实际 POST：通过。** 读回 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 L470](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L470) 完整实写段及 [L468 上肩](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L468)、[L472 下肩](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L472)。左侧先讲历史分档与旧细节损失，新增段只补理想几何预算与实际尾项，右侧仍承担训练适应自产历史和成本回退。实际段保每段条件、当前段另计、首帧 anchor 可高优先级和不授全视频恒定成本；没有把理想上界写成任意整数实现或漂移保证。

- 实写正文与获准的修后拟段逐字相同（拟稿全文件 SHA-256 `6d27dd2c60e15f2f42ff551d8f0ce73485dfce74fa1c7b578795dd2b10f24614`；实写单段不含换行 `f8e31cac16a069e88b0e88639388cfdbda5e48a1999325273b979ed9220c599b`）。`SF-2025-ARXIV-2504-12626` marker 全章唯一，位于 L470。
- 实写全章独立重算 SHA-256 `09231f3ded4b6448202b93cdb3a40699759dd2ae27da4f360c9e20042ff8e5b3`；完整上、下肩分别为 `b2a1ef55fab901e29b46622c2272e7d6f7f2595cd0c31a7f8f05f3aaae6251f9`、`21344c156f24ab395d6c1bcd4ff0de33f1bec02678d17c3b6c11efd713de3d7c`，与 PRE 一致。仅在内存剔除 L470 和随后空行，逆向 SHA-256 `ae23367d0b9b9e3518ecb61078965e6979cc92294fea58cbc94ba1387799c9dd` 等于 PRE 的实际书稿基线；针对 Ch24 的 `git diff --check` 通过。

可投影为本项已整合，只释放本段，不签 04-18 整日；本复核未改 Books。
