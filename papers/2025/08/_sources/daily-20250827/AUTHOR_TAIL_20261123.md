# 08-27 · 作者后批与机构定点

唯一窗口 2025-08-26 BJT。沿[已持久化官方公告](arxiv-cs-20250826-official.html)和[首批准入回执](INDEPENDENT_ENTRY_20261123.md)续跑，不改变先前题摘或归属。已放行的 9 篇和 1 条重要修订现落[实际 §3/4](../../27/README.md#3-候选与判断)，这些作者结论待独立 Evidence/Books 读回。其余如下，不占现有 10 条的分母。

## 首轮题名后批

在同一 New/Cross 中新增长上下文硬件、测试时计算、模型内记忆、训练并行/重算、适配秩与量化的相关词形；补读下列 5 个精确 v1 题摘，不把词形筛选当全榜或全主题。以下三个提议均未发现已收录的同 ID；若有实际早件只定位机制及公开身份。

| 项目 | 作者窄提议与必要证据 |
| --- | --- |
| New #51 [H2EAL v1](https://arxiv.org/html/2508.16653v1) | 研判 6。不同 attention head 的静态/动态稀疏与近存 bank 分配、通信调度联立，不因纯仿真而排除。§V-A 的 22 nm、32 GB 四层为周期模拟配置；8-bit 模型的质量切片与硬件能耗估计不能合算成量产性能。下一处看 §§III–IV、§V 的单因素边界、baseline HB 负载配平、流量/带宽与热约束是否实际进入模拟；暂不取摘要倍率。 |
| New #105 [Beyond Memorization v1](https://arxiv.org/html/2508.16745v1) | 研判 6。良性元胞自动机把新规则泛化、下一状态与多步精确匹配分开；训练与测试规则不交叠。§3.1/Fig. 2 的 4 层 GPTNeox 约 .95→.40→低于 .25 是各 look-ahead 分别训练，不是一次 rollout 误差曲线。下一处对照 §3.2–3.3 的参数、额外迭代和反馈条件，保第四步失败，不写成语言推理普适深度。 |
| New #407 [DropLoRA v1](https://arxiv.org/html/2508.17337v1) | 研判 5。两低秩因子中间遮蔽秩坐标，需区分选用子空间、实际可训练参数、训练算子和合并后推理；只保良性对照。Table 1 自测同 LLaMA3-8B、同 56.62M 参数平均 86.78→87.61，可核但不授同墙钟。相邻 DoRA 表格的 881.27 是无效百分数，不采用；定点查 PDF 对照、§3 掩码时点、相同秩/有效秩和已实测费用，不靠夸大的单格准入。 |
| New #62 [Trust but Verify v1](https://arxiv.org/abs/2508.16665v1) | 暂不入。是训练、过程/结果与用法归类的综述；摘要未给可归因的实验证据来改变 verifier 设计，不拿综述本身覆盖新的控制结论。 |
| New #793 [Generative Retrieval v1](https://arxiv.org/abs/2508.18132v1) | 暂不入。题摘证据落在商品语料中的生成检索加重排及目录排序指标，未呈现候选生成/重排费用对齐、跨轮状态或新语义检索接口的可迁移设计；若具名证据指明同计算条件下反例，则只重开该比较。 |

## 机构新增与止点

- **Google / DeepMind，正式预览开放提议。** [Gemini App 原帖](https://blog.google/products-and-platforms/products/gemini/updated-image-editing-model/)正文元数据 `datePublished=2025-08-26T14:00:00+00:00`（22:00 BJT）；[Developers 08-26 发布稿](https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/)与 [API 变更日志](https://aistudio.google.com/docs/changelog#08-26-2025)同日明确预览型号正式可用，示例标识 `gemini-2.5-flash-image-preview`。App 时刻不赋给 API。作者自己提到更早预览，不以当天定全球首次公开；[现行模型卡目录](https://deepmind.google/models/model-cards/)标 09-26 更新，不能回填当时架构或结果。提议仅取可验证的产品/接口变化：良性场景的多图条件、局部多轮编辑调用、App 可见标记与开发方所述 SynthID 的角色分开，不能签画质或真实可靠性，也不收身份仿制。先作 5 分发布提议、不重评早期预览、不据榜单称新机制；机构历史学术档仍未覆盖。
- **Meta / FAIR。** [现行 Research 概览](https://ai.meta.com/research/)和 [Engineering AI Research p2](https://engineering.fb.com/category/ai-research/page/2/)已查。8/26 的[通知排名插图](https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram/attachment/instagram-diversity-aware-ranking-framework/)不是 [9/02 正文](https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram/)，且仅为通知推荐多样性。不能由附件发现倒推正文当日发布；历史 FAIR 日期流仍待。
- **Anthropic。** 已读 [窗内原件](anthropic-research-20250826120055.html)（[回放](https://web.archive.org/web/20250826120055id_/https://www.anthropic.com/research)，08-26 20:00:55 BJT）及 [窗后邻接原件](anthropic-research-20250827030525.html)（[回放](https://web.archive.org/web/20250827030525id_/https://www.anthropic.com/research)，08-27 11:05:25 BJT）。两份各有 72/73 个不同 `publishedOn`，窗内最新为 08-15T16:52:42.888Z，邻接新增教育使用研究标 08-27T00:09Z（08-27 BJT），不是本日。只签这两个目录切片，Chrome 试点仍不搬日。
- **OpenAI。** [官方 Research Index 档案定位](https://archive.org/wayback/available?url=https%3A%2F%2Fopenai.com%2Fresearch%2Findex%2F&timestamp=20250826155959)在窗首和窗尾均回 08-31T10:22:21Z，Research 概览的窗尾最近亦到 08-31T00:39:05Z；不据错侧定位证明当日目录。具名 08-26 防御性说明已保留，不把它或后档代同一 Research 流。
- **Z.ai。** [Research 首面](https://www.zhipuai.cn/zh/research)最老所见 2025-12-09，需要继续正常可用日期页；[当前 release notes](https://docs.z.ai/release-notes/new-released)命中的是 2026-08-26，不代目标日。未把错年或无命中当零发布。
- **Seed。** 官方 [Foundation Blog 分类](https://seed.bytedance.com/en/blog_list/foundation)所见 2025-12-18→08-21 Seed-OSS→07-31， [AI Infra 分类](https://seed.bytedance.com/en/blog_list/ai-infra)首条为 08-14 VeOmni。两个实际切片未见当日挂表；[Seed-OSS 官博](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)的 08-21 不移。论文与其它相关技术 Blog 的目标日列表仍待，不签全源。
- **MiniMax。** 英文 News 正常接口 [p5](https://www.minimax.io/api/news?page=5&locale=en) 末两条的 `publishDate` 为 09-17T16:00Z→08-21T16:00Z（BJT 09-18→08-22），[p6](https://www.minimax.io/api/news?page=6&locale=en)始于同日 08-22 后到 08-11；仅签实际 News 段。当前[英文 Research](https://www.minimax.io/blog)、[中文技术博客](https://www.minimax.cn/blog)和 [Agent Tech 当前重定向](https://agent.minimax.io/docs/techblog)不能恢复当日技术目录。可执行的是有界历史原档定位，不拿 News 代流。

本段未扩大到 Catchup、混元、攻击或临床/生物操作。新的作者提议及前述 Evidence 分开给独立者；其它机构历史入口、进一步主题切片和 #1198 有无实际版差仍是可执行项。

## 2026-11-24 续跑与分批交接

**交接就绪，不等于已复核。** 当前无 `send_input`；作者中途通知了首批和第二批。此处给实际非作者的磁盘输入，不写虚构的复核者、回执或已收到状态。

| 批次 | 非作者可以立即核的实际输入 |
| --- | --- |
| A：已有准入，10 个家族 | [原独立回执](INDEPENDENT_ENTRY_20261123.md)与[日报 §4](../../27/README.md#4-证据与知识整合)。复用准入，只签证据/Books 决定及实际读回。优先重新核 DashboardQA v1 Table 4 表头及邻文 40.80%（旧准入记录与作者稿不一致）、FSA 同算子/模型级边界、DPI-PAC 量词。#1192/#1270 两条正式撤回需实际签排除，只读状态，不需载荷。 |
| B：5 个新增判断 | [日报 §3–4](../../27/README.md#3-候选与判断)里的 #51、#105、#407、Gemini 预览、DeepSeek V3.1 修订；前三个查 6/6/5 标准域与 LoRA 表中无效单格，另两项查正式预览与既有制品修订、不验未披露机制或生产结果。DeepSeek 用两份固定 diff 和官方历史时间核对。 |
| C：10 个新增判断 | [日报 §3–4](../../27/README.md#3-候选与判断)里的 #5、#46、#93、#126、#441、#534、#820、#865、Wan 发布、Seed-OSS 修订。前八个只核固定 v1 的标准对照、反侧和 Books 处置，Wan 核发布事件，Seed 核三份固定 diff。另可分层抽检原榜 #62、#793 的非准入和 #1198 引文修订。 |
| D：9 个新增判断 | [日报 §3–4](../../27/README.md#3-候选与判断)里的 #33/#38/#352/#463/#511/#540/#675/#811/#864。定点核良性 Agent/RAG/World Model/视觉 token 标准域。重点核 #463 的采样费用、#511 同一模型投票与通信的互有输赢、#864 的 POPE 与总耗时。另抽查 #111，区分已发布工具与当日论文的新设计贡献。 |

### 本次主题检查与版本止点

在同一份本地原榜 New/Cross 题名做补检，停止在 #947；限定 grouped GEMM/低精度与部署配置、服务公平/批处理、训练同步和适配、多模态表示/世界模型、检索与 Agent 评价词组。题名用于找线索，不计为 947 份题摘。先后读 C 批八个固定 v1 完整题摘，D 批九个与 #111 的固定 v1 完整题摘；前批 5 个具名题摘的三个候选也已落正文。#62（verification 综述无新可识别对照）、#793（商品检索重排，未见可迁移系统边界）维持排除；#111 [GAICo v1](https://arxiv.org/abs/2508.16753v1) 的题摘明确是已有评价量表的统一接口，使用旅游助手做流程示例，并自述 PyPI 自 06 月已发布；无同条件新量尺、有效性反例或可验证的本窗接口变更，不把下载数当贡献。没有逐个读完所有关键词命中；#895 属暂停源，不取其材料。独立者若发现具体遗漏或同理由误判，只重开受影响集合。

- **Replacement #1198**：[v2 PDF](https://arxiv.org/pdf/2505.18397v2) 与 [v3 PDF](https://arxiv.org/pdf/2505.18397v3) 取回并抽取文本对照。动态任务分配正文临近引文从 [27] 改 [29]、部分并列引文拆并，参考文献 [2] 更新正式会议书目信息；更新不改变受影响的机制、实验方案或结果，不另列候选。看过具体引文，不因写了 typo 一律排除；不遍历安全实验或域外附录。
- **表外 Wan**：[作者正式公告](https://github.com/Wan-Video/Wan2.2#-latest-news)记 08-26，[制品日志](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B/commits/main)有当天 `82f1693ddaa6b502081e11f803161586fece58ce`（09:25:32Z）等卡更新，且首批上传早一天，不把上传日等同正式公告。`2508.18621v1` 不在本日榜；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2508.18621) `registered=2025-08-27T01:41:07.000Z` 亦不作 08-26 首发证据。只采用当日项目发布事件与其良性机制对照，不补写任何其他日期；论文作证据不再立一行。
- **InternVL3.5**：[同日作者发布](https://internvl.github.io/blog/2025-08-26-InternVL-3.5/)和原榜 #865 合一家族。作者公告说 Flash 权重后发；固定 v1 的吞吐数据是技术报告测试，不写成当天 Flash 可下载。

### 机构补核与可接受的恢复材料

档案定位统一以 `20250826110000` UTC 查询 [Wayback Availability](https://archive.org/wayback/available)，先核 `closest.timestamp`，再试有意义的具名回放。HTTP 200 只是传输结果；下表没有取得能覆盖窗的可读目录时不当作零发布。不是要求遍历站史。

| 入口 | 实际范围、发现与定点停止 |
| --- | --- |
| OpenAI | Research Index 复用既有 08-31 定位；别名 `/news/research/` 最近回 `20250829020942`（08-29），未恢复 08-26 的有效目录。定点原始站点索引仍确认 08-26 的防御性说明，不扩大取案例。恢复件应为当日 Research 日期索引、或具名目标原文及其官方日期，不能用错年的 API 更新补洞。 |
| Google / DeepMind | 读 [API 变更日志的 08-18、08-26、09-09](https://aistudio.google.com/docs/changelog#08-26-2025)及 [Developers 发布稿](https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/)；Blog/Pubs 域日期定点搜索命中已记录同核量表，DeepMind Blog 档定位到 `20251104150409`，Pubs 档定位超时。等待可读的本窗学术发布切片；API 日志只签预览，不代理论文目录。 |
| Meta | `/research/` 回 `20250825021619`、`/blog/` 回 `20250823225254`，均在窗前；回放探测首次传输 200、正文重取 TLS 失败，没有读到有效窗内目录。结合工程第 2 页与附件否定具名错日，仍需当日 FAIR 技术目录或可核日期的具名材料。 |
| Qwen | 新站 `/blog` 档定位到 `20250908225552`，回放未提取可读日期目录；旧 Blog 夹窗复用。`Qwen/Qwen-Image-Edit` 官方 Hub commits API 查 `[2025-08-25T16:00Z, 2025-08-26T16:00Z)` 无匹配，只签该制品切片。Wan 为独立官方项目，表外具名，不拿来填 Qwen 整源历史覆盖。 |
| DeepSeek | `/en/` 最近回 `20250821080301`，窗前；保留 API 日期切片。Chat/ Base 官方 Hub commits API 同窗分别有 `9e6c48c3fa6bb3e1cf684675dc02e813ca45d20f`（08:14:11Z）和 `d3d4eafdc470de44bbf6f0a74f852eb522357be8`（08:15:20Z），固定 `.diff` 均实读，只改 README 与 `config.json`。作为同一修订入表；Research 历史日期流仍需当日目录或具名来源。 |
| Z.ai | 首面无可用目标日页，历史定位到 `20260628180638`；精确目标日检索错年材料不取。`zai-org/GLM-4.5`、`zai-org/GLM-4.5V` 同一个 Hub API UTC 窗无匹配，GLM-4.5V 官方卡日期 08-11；不是 Z.ai Research 当日零命中。恢复当日官方目录或具名技术报告。 |
| Seed | Foundation/Infra 的已核日期段继续有效；[论文目录当前页](https://seed.bytedance.com/en/public_papers)未暴露可核的 2025 日期段，档案定位超时。同一 Hub 窗三份 Seed-OSS 制品各一条：Instruct `497f1dca` 02:33:00Z，Base `866afe24` 02:33:44Z，无合成数据 Base `0788e425` 02:33:26Z；完整 diff 见日报。ARC-AGI-V2 及模板是修订，不改 08-20 release / 08-21 Blog。目录仍需可读当日论文及相关技术 Blog 切片。 |
| MiniMax | News p5/6 夹窗证据复用。Research 英/中与 Agent Tech 分别定位到 `20260601015052`、`20260603043913`、`20260727104816`，均远离目标日；站点定点查询未获新的原始证据。等待当日 Research/Agent Tech 可读档或具名技术原件，不再把 News 代技术目录。 |

只允许本日材料。正式候选的旧日期未动；不请求混元及其定点论文，不查 Catchup，不写 Books、索引或 State。
