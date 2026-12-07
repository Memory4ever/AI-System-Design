# 2025-02-20 Daily — 来源与初筛

- 窗口：北京时间 2025-02-19 00:00 至当日结束；记录执行于 2026-12-02T15:27:37+08:00 至 15:44:27+08:00。独立从原件构建；没有读取旧 Weekly 反推，也未扫描每周源、arXiv Catchup 或其他日期宽榜。
- 排除边界：用户暂停混元全源及关联/不可隔离项、特定 OpenReview `FDruZlKWUb` 及关联/不可隔离项；未访问、搜索或使用该入口/镜像、暂停身份在拟采用前隔离。科学应用按 ROADMAP 暂缓。安全只保防御观测与失败边界，不读或复刻攻击路径，不报告步骤、样例、载荷或绕过结果。

## 每日来源边界

日源外部检索均在 `2025-02-19` 周邻界，以标题和候选正文日期为回查而非当窗依据。模型/训练/推理、Agent 评价和多模态分别取主题；搜索结果只看与目标来源有关的有限返回页，未按搜索命中宣布回搜穷尽。

| 来源 | 入口、实际停止点和证据作用 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 和官方 `/index/` 搜索：`SWE-Lancer February 18 2025`、`February 19 2025 before:2025-02-21 after:2025-02-17 research model`。停在[技术公告](https://openai.com/index/swe-lancer/)本身（其顶部明确后续数据变更在 07 月）；[2502.12115v1](https://arxiv.org/abs/2502.12115v1) 提交 02-17T18:41:16Z，历史公告日程最早北京 02-18 09:00，[DOI registered](https://api.datacite.org/dois/10.48550/arXiv.2502.12115) 为 `2025-02-18T04:57:53.000Z`，同一公开日。该近邻事件不是 02-19。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) / News 查询 `February 19 2025 model agent` 和 `before:2025-02-21 after:2025-02-17 Claude`，正文邻界 [Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index) 与 [Claude 3.7 02-24](https://www.anthropic.com/news/claude-3-7-sonnet)；检索出现后报的 02-18–25 会话采集期，不是报告公示日。未见限窗发布。 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 与 [Blog p8](https://deepmind.google/blog/page/8/)；发布 02-12、02-20 邻界；Google Research 搜索 `Feb 19 2025`、`before:2025-02-21 after:2025-02-17` 的 model/Agent 结果定位到 [AI co-scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)，题面明确为科学发现方向，只记录范围关闭。未循其科学/生物原件。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) `/blog` 限窗模型/训练/视觉，邻点 [02-07 artifacts](https://ai.meta.com/blog/machine-intelligence-research-new-models)；Meta 的 NaturalReasoning 由原公告 `2502.13124` 入，按同家族。未去 02-07 其他分支。 |
| SRC-QWEN | [Publication](https://qwenlm.github.io/publication/) 和官方 Blog 的 `Qwen2.5 VL/1M/Max` 定点；[VL Blog](https://qwenlm.github.io/blog/qwen2.5-vl/) 01-26，[1M Blog](https://qwenlm.github.io/blog/qwen2.5-1m/) 01-27。`2502.13923v1` 提交 02-19T18:00:14Z（EST 13:00），最早 02-20 09:00 北京，[registered](https://api.datacite.org/dois/10.48550/arXiv.2502.13923) 02-20T02:57:04Z；技术报告公告不迁入本窗。 |
| SRC-DEEPSEEK | [作者入口](https://www.deepseek.com/) 与 [DeepSeek-V3 仓库](https://github.com/deepseek-ai/DeepSeek-V3)，限窗 `Native Sparse Attention`/`DeepSeek-V3 update`/`Open Source Week`；旧 NSA 首发不重审，精确本窗 `2412.19437v2` 新证据由公告 Replacement 与主文局部差分认定。没有本窗 DeepEP 等机制发布触发。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 日期定位到 [MoBA 02-19](https://platform.kimi.com/blog/posts/moba)；按 [GitHub 初始报告全文](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/MoBA_Tech_Report.pdf)、早期当时使用者 issue 与 arXiv 精确报告定点比较，见下节。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问任何入口、搜索、镜像或按名称替代搜索；关联未知如无法隔离，排除采用。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research) 初始「全部」末条 2025-12-09，公开页面脚本的加载逻辑用 `?page=`，实际请求 2/3/4/5/6，按可见卡片最早 2025-12-07，未再推进。 [英文入口](https://www.zhipuai.cn/en/research)、[作者仓库 GLM-4](https://github.com/zai-org/GLM-4) 和 `site:zhipuai.cn/zh/research 2025-02-19`、`site:github.com/zai-org GLM Feb 2025` 限窗；Wayback CDX 原页面 URL/2025/状态 200 的查询无响应项。都没有可验证的 02-19 当日官方条目列表，不能记零，留原件缺口。 |
| SRC-BYTEDANCE-SEED | [论文/博客公用 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true)，`x-tt-locale: US`，`publish_year=2025&count=20&order_desc=true`。论文 `article_type=1`：token 60 返回 15 条、下一 token 80；末条 ID 219 `1740412800000`（UTC 02-24、北京时间 02-25）；token 80 首条 ID 202 `1739721600000`（UTC 02-16、北京时间 02-17），13 条后 `has_more=false`。博客 `article_type=2`：token 20 的相邻 ID 2455/2439 的字段日为 UTC 02-24/02-11、北京 02-25/02-12；后续 token 40 仅更早 4 条，`has_more=false`。精确组织 [ByteDance-Seed](https://github.com/ByteDance-Seed) 限 02-19 定点复检；只据可见目录说夹窗内无条，不把目录当 arXiv 首公开。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[作者 ERNIE](https://github.com/PaddlePaddle/ERNIE) 和官方站限日期的 `ERNIE train MoE technical report`，邻界 [Baidu Q1 披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)（4.5 与 X1 为 03 月）；[6 月开源博客](https://ernie.baidu.com/blog/posts/ernie4.5/) 更晚。未见 02-19 技术原件；产品日期不代替论文日期。 |
| SRC-XIAOMI-MIMO | [MiMo 作者仓库](https://github.com/XiaomiMiMo/MiMo) README 的 04 月初期发布和跟进，模型入口此窗尚不存在，不适用。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)/[1 月官方开源](https://www.minimax.io/news/minimax-01-series-2)/[作者仓库](https://github.com/MiniMax-AI/MiniMax-01)，日期+技术主题检索停在该邻项及窗外后续，未把普通产品文案或更晚 Agent 上线算当窗。 |
| SRC-ARXIV | 下节。 |
| 按需 | 当窗没有相关正式会议新批次或系统协议/库的重要发布触发。需要的论文正文回精确 arXiv / 作者。没有打开被暂停 OpenReview 项、站内搜索或镜像。 |

## arXiv 公告切片

[官方 CS 历史快照](https://web.archive.org/web/20250220000657id_/https://arxiv.org/list/cs/new) 标头 `Showing new listings for Wednesday, 19 February 2025`，页内分组 `New submissions (showing 546 of 546 entries)`、`Cross submissions (showing 48 of 48 entries)`、`Replacement submissions (showing 395 of 395 entries)`，到最终 item989。快照 SHA-256：`7e0000b8f06cdffce1c8ddabbf93b46d00a93a38bad7ec385f38617380a48796`。存档抓取时间是 02-20T00:06:57Z，不是公告时刻。三组数仅为这份未筛宽页位置和完整性，不能作为主题命中数或新论文家族数。

本窗的浏览按学科与主题相交：`cs.CL/LG/AI` 基础模型、路由/深度、训练/推理、工具使用和模型评价；`cs.DC/AR/PL/OS/PF` 模型通信、硬件、内存、算子和调度；`cs.CV/RO` 多模态表示、生成、Video/World/VLA；`cs.IR/MA` RAG、Agent 协作与状态。采用标题同义组 `LLM|language/foundation model|Transformer|MoE|attention|KV|GPU|quantiz|reasoning|diffusion|world/action model|vision-language|agent|robot policy|retrieval-augmented`，对高度机制化词如 `KV cache|speculative decoding|collective|post-training|tokenizer|prefill|vision-language-action` 补读完整题摘；题摘负责判断，不用正则作准入。按这些主题再巡视本页候选标题、防御/纠错信号及相邻项目词，New/Cross 去重，旧 Replacement 仅看当前事件和变化线索。明确范围外标题可直接终止。没有展开全部 CS、逐篇读宽页、扫普通提交替换或为每个未入选论文无限追日期。

本窗定位的 34 个新候选在 New，DeepSeek-V3 在 Replacement item830。候选全部打开当前 official abstract/submission history 或以原榜标题及精确 v1/DOI 复核；没把接受、camera-ready、后来 v2 更新、URL 缺参数或 arXiv `Submitted on` 当这个窗的发布证据。未发现候选指认 v1 已撤回；有以后补充体验的只采用精确当时版本。关键日程和发号使用[适用的 2025-01-06 官方版本](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及[当前官方说明](https://info.arxiv.org/help/availability.html)：周二 20:00 EST 即周三 01:00Z / 北京 09:00 起的当窗公告。对允许更早最早界的个别迟发（如 `2502.12170`），本次采用其直接 New 分组身份；不会单靠早提交+02-19 登记截断跨日区间。登记只是证实发布不晚于该日的一组独立佐证，原字段不是实际公开时间。

以 `https://api.datacite.org/dois/10.48550/arXiv.2502.<suffix>` 逐项复查，均是 `.data.relationships.client.data.id=arxiv.content`、`.attributes.state=findable`，下表只压缩去掉共同的 `2025-02-19T` 和 `.000Z`。归属仍以官方公告日期为准。

| arXiv 后缀 | `registered` UTC | arXiv 后缀 | `registered` UTC | arXiv 后缀 | `registered` UTC |
| --- | --- | --- | --- | --- | --- |
| 12170 | 03:01:03 | 12216 | 03:02:09 | 12224 | 03:02:20 |
| 12257 | 03:03:08 | 12292 | 03:03:58 | 12325 | 03:04:45 |
| 12340 | 03:05:07 | 12342 | 03:05:10 | 12344 | 03:05:13 |
| 12346 | 03:05:16 | 12371 | 03:05:53 | 12414 | 03:06:55 |
| 12444 | 03:07:38 | 12455 | 03:07:54 | 12464 | 03:08:07 |
| 12466 | 03:08:10 | 12508 | 03:09:11 | 12521 | 03:09:30 |
| 12574 | 03:10:48 | 12632 | 03:12:13 | 12635 | 03:12:17 |
| 12665 | 03:13:01 | 12724 | 03:14:28 | 12896 | 03:18:44 |
| 12947 | 03:19:58 | 12961 | 03:20:18 | 12970 | 03:20:32 |
| 13069 | 03:23:05 | 13092 | 03:23:38 | 13124 | 03:24:24 |
| 13129 | 03:24:31 | 13130 | 03:24:33 | 13141 | 03:24:48 |
| 13145 | 03:24:54 | — | — | — | — |

## 日期、修订和分层关闭

- MoBA：初始 `28458cc7909e1f15f4a66e7112b9123a63002e7d` 的 README 链接 `MoBA_Tech_Report.pdf` 并说明 trainable block sparse、无独立门控参数及可复用 full attention 路径；其 commit 时间不是公开日。外部 [issue #1](https://github.com/MoonshotAI/MoBA/issues/1) 的 GitHub API `created_at=2025-02-18T13:19:49Z`，对应的公开用户已执行其实现，[精确初始代码第 37 行](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/moba/moba_efficient.py#L37) 与用例证据相同。报告和 README 与该运行文件在同一初始树，均有原件。原 PDF SHA-256 `e8d25b89ccb0dacd21bd1c509a0fae96ed957a7e4bb8d8d490f7cdc03413735c`；arXiv v1 PDF SHA-256 `9ea3247701683eff6d901052367a6d6ebcffcb5a78bed239923d9e696bc9d121`，均 15 页，同核 §2.2–2.3 / Eq. 2–6、Alg.1 和 §3 对照，不称逐字相同。[DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.13189) `registered=2025-02-20T02:39:25.000Z`，该 v1 最早/最晚均北京 02-20。02-19 中文 Blog 的机制、混合训练与 Fig.2 效率描述能由早期报告支持；没有同质量生产证据或新机制独立入选。早稿线索已交对应 02-19 日报所有者，不从该日报反推本日。
- DeepSeek-V3：公告 item830 Replacement；exact [v1](https://arxiv.org/html/2412.19437v1) vs [v2](https://arxiv.org/html/2412.19437v2#S3.SS5.SSS2.Px1) 的可见主文差分聚焦 §3.5.2 内外层累加。其他可见差分为拼写 `under-utilized` 和表格 `91.`→`91.6`，没有新 MoE 通信处置。真正精度修订本日入选，不为老家族重新打分。
- LLaDA：公告 item911 Replacement；exact [v1](https://arxiv.org/html/2502.09992v1) / [v2](https://arxiv.org/html/2502.09992v2) 主文相较，§1/§2.2/§4/§5 补引文、数学归属和未来工作说明；未见改变 masked 训练目标、反向生成步骤或关键实测/已采用边界的变化。不重开旧家族，也不因常规 Replacement 增加分母。
- Sailor2 `2502.12982`：[2024-12-02 作者项目正文](https://sea-sailor.github.io/blog/sailor2/)已有 Qwen2.5 block expansion、分段持续预训练、低资源语言与评估取舍。当前公开文稿是同族后到披露；只检查标题/题摘与原发布对应，未把全部新增各语种分数当系统机制或迁移首发。
- S²R `2502.12853`：题摘阶段只作为拟入选线索；精确论文页身份识别出现腾讯域作者归属，现有信息不能与暂停范围安全隔离。立即撤回准入，不继续核该材料、引用或给出机制/内容；不能据域名断定项目身份。

分层代表记录（这些是实际浏览的题摘/事件，不是全宽榜样本。安全行只记身份与可审层级，不生成攻击能力）：

| 来源层和身份 | 不入选的具体理由 |
| --- | --- |
| New `2502.12158`, `2502.13107`, `2502.12669` | 心衰病历抽取、材料/钙钛矿应用，不改变通用模型或系统机制；科学应用边界关闭。 |
| New `2502.12280`, `2502.13127` | 前者将已有工具框架接 HPC 执行，未提出新的资源契约或调度，目标是科学模拟；后者用同类 CoT/SFT 和检索流水线支持单领域长 QA，未分离一般长窗架构或训练机制。 |
| New `2502.12176`, `2502.12289`, `2502.12598` | 分别为联邦模型挑战、过程轨迹评价分类、外部知识扩展路径归纳，目录/分类有参考价值但未给独立能改选择的对照或执行机制。 |
| New `2502.12359`, `2502.12470`, `2502.12851` | LanP 用被遮物体题检查有帮助的先验，但未从遮挡证据难度分离先验强弱；不同风格的 System 1/2 SFT 首先改变提示/数据分布，未单独支持可泛化的在线路由；MeMo 的受试层展示记忆能力，未用等价前提验证模型学习或长期系统边界。 |
| New `2502.12442`, `2502.12962`, `2502.12784` | HopRAG 的伪查询邻接、多跳遍历及重排先作为既有 graph-RAG 部件组合，未定点见新增读写语义/预算边界；InfiniRetri 的长窗检索在有限下游/needle 设置下，不能仅由长度上限获得“无限”保证，本次未发现足量对照能分离窗口/注意力重提取设计；SparkAttention 的 Volta tensor-core tile 和 fusion 移植，未见会改变跨硬件机制选择的实证。 |
| New `2502.12202`, `2502.12575`, `2502.12630`, `2502.12893`, `2502.13053` | 限定已公开目的与防御相关信号，操作路径和复现材料不采用；按现有已核主张未据它们写防御机制、成功保证或 Books 采用。后见会议版本不倒灌。 |
| New `2502.12659`, `2502.12904` | 摘要与当前版本页有安全评估信号，但只留下独立限定：指定模型/有限诱导集上的风险读数不是防御控制对照，不迁移安全认证或运行方式。 |
| New `2502.12531` | 无人机具体控制与实操范围不采用；未继续原件中的操作设计。 |
| Cross `2502.12638`, `2502.13117` | 分子生成暂缓；统计编程工具表现限定在任务场景与榜单，没有新通用执行机制。只作为明确关闭的跨类位置，不把 New/Cross 叠计。 |
| Replacement `2502.09992`, 新公告 `2502.12982` | 前者仅书目/归属和展望，不重开；后者以最早作者原件作归并，见上。 |

## 准入校准与续验位置

独立复核者 `/root` 先分四批读完整题摘和代表性排除：首批结构/推理系统/控制与版本定位；第二批微调、评估、检索与 Agent；第三批防御与 DeepSeek 实质修订；第四批动态 FFN 备选、CIM 与两层理论、符号 planner。已按反馈收窄一轮：MoBA 从拟入选移至跨日去重，S²R 由身份隔离删除，Tactic 只作近似 mass，A²ATS 按实际 CPU/GPU 交接，InfoQuest 和交互代码任务分不同语义，噪声条件反例保留理论假设，所有攻击或实操内容不采用。独立者已看到作者的 Ch28/Ch67 依据；独立终验结果仅留日报 §6，由其签收。
