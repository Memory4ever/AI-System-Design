# 2023-06-14 Daily 作者发现与首批校准

唯一工作日 06-14；北京 2023-06-13 自然日，即 UTC 06-12 16:00 含至 06-13 16:00 不含。当前对话负责本日报与本目录，非作者独核另分配。只按当日原件重建。

## arXiv 实际停点

- [CS 当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230613&to=20230613&filter=statuscode%3A200&output=json)有 87 条 HTTP 200 捕获。实际取得 [00:59:33Z](https://web.archive.org/web/20230613005933id_/https://arxiv.org/list/cs/new) ([原始 HTML 压缩件](./ARXIV_CS_NEW_20230613005933.html.gz)) 与 [15:50:05Z](https://web.archive.org/web/20230613155005id_/https://arxiv.org/list/cs/new)，逐段榜号/ID 完全一致。三段均为 Tue, 13 Jun 23：New #1–543、Cross #544–622、Replace #623–1022，1,022 个唯一 ID。只以同期公告归日，不把提交、捕获或最终修改改称公开时间。
- 专类 CDX 于 06-13 UTC 查询原始 `arxiv.org/list/<类>/new` 的 HTTP 200：清单的 CL、LG、AI、DC、CV、RO、AR、PL、OS、PF、IR、MA 精确键均空。回用可见同期 CS 宽榜的首/副类及三段题录，并按语义补查；不把专类归档空返回当未发公告。
- 四组宽榜查询回到全页终点：架构/训练（state space、ViT、MoE、distill、prune、alignment、instruction/fine/pre-train 等），运行/推理（GPU、accelerator、kernel/compile、parallel、schedule、quantize、offload），多模态（latent dynamics、world model、cross-modal、VLA/visuomotor、diffusion），检索与 Agent（LLM、in-context、open-domain、divide-and-conquer、tool use、task planning）。同一 ID 保留一个入口；二次查漏具体发现 New #511、#515、#541 和 Replace #693、#829。不把全部关键词命中或 1,022 项视作全文队列。
- 已具名的 New 全部得到作者处置：#150/#218/#249/#252/#255/#279/#370/#371/#414/#439/#444/#460/#515/#541 已入正文证据；#145、#195、#281、#387、#453、#511 为不入选，见下列边界。其余宽榜命中不自动开全文队列。
- Cross #544–622 的主题复筛未见需做主类独立归日的正面候选。#554 [`2306.06138v1`](https://arxiv.org/abs/2306.06138v1) 是专域科学；#579 [`2306.06461v1`](https://arxiv.org/abs/2306.06461v1) 是特定声音事件竞赛验证；#587 [`2306.06581v1`](https://arxiv.org/abs/2306.06581v1) 是通用数值最优传输并无目标大模型对照；#603 [`2306.06954v1`](https://arxiv.org/abs/2306.06954v1) 的跨骨架对照仍限 ASR 任务的频率前端 WER，而本切片未见基础模型训练、生成或工程接口改变。以上保 Cross 公告路由与题录范围，不倒推主类实际首发。定点题名查漏 #568/#573/#613 分别为专用 PDE、物理反馈、通用连续优化，不派原件；安全范围外仅题录隔离，技术不采用。

### New 排除边界与安全停点

| 原榜 / 确版 | 作者处置 |
| --- | --- |
| #145 [`2306.06410v1`](https://arxiv.org/abs/2306.06410v1) | 现存 ASR 预训练的领域与输入模态适配，确版摘要的 WER 均是该类任务，未见基础模型普适支持/对照，不进 §3；不扩方向。 |
| #195 `2306.06521v1`、#453 `2306.07077v1` | 同期榜完整摘要支持专域科学应用边界：一项领域语言理解的探索，一项模拟领域的动态生成；未显示基础模型/动作条件决策证据。范围排除，不打开专域全文。 |
| #281 `2306.06691v1` | 确版 PDF 首段表明实际用途在本次良性材料范围外，停止，不采用机制或实验。 |
| #387 [`2306.06923v1`](https://arxiv.org/html/2306.06923v1#S4) | §III/IV 是 CIFAR-10 六卷积两全连接模型与 ISAAC 型仿真硬件的设计查询；并非为大模型本身设计 kernel 或 accelerator，Agent 搜索切片也未给超出外部 evaluator 基线的长期责任差额。 |
| #511 [`2306.07207v1`](https://arxiv.org/html/2306.07207v1#S3.SS1) | §3.1 确有池化接投影的设计，§4.2 只有定性 Fig.2–4，§5 保留缺音频、中文与幻觉限制；本版未实证比较池化对时间读取的作用，不以宣称后续开源或演示批准能力。 |

### Replace 已核与续点

父子版本页的时间只是提交；下列版本候选先由同日 Replace 原榜绑定，再与 arXiv 的历史版本/主文题名核对，不把 PDF 表头的提交日改作发布日。

| 当期榜号 / 版本 | 读到的差额 / 续点 |
| --- | --- |
| #742 [`2210.06313v1`](https://arxiv.org/html/2210.06313v1) → [v2](https://arxiv.org/html/2210.06313v2) | v2 提交 06-09 21:53:43Z；v1 已有 TPUv4 Fig.7 和 L1，v2 新 B.3/C.1；已按新证据入 §3/4。 |
| #853 [`2303.06865v1`](https://arxiv.org/html/2303.06865v1) → [v2](https://arxiv.org/html/2303.06865v2) | v2 提交 06-12 07:48:53Z；新 A.4/Table 24/25 已入 §3/4，不把旧 offload 和 policy 重算。 |
| #970 [`2306.02561v1`](https://arxiv.org/html/2306.02561v1) → [v2](https://arxiv.org/html/2306.02561v2) | v2 提交 06-10 01:07:38Z；旧主文 §3–5 保留，新 App.C 的重排验证已入 §3/4。 |
| #972 [`2306.02858v2`](https://arxiv.org/html/2306.02858v2) → [v3](https://arxiv.org/html/2306.02858v3) | v3 提交 06-12 02:28:57Z；可见主文段落对读只见引文/链接等编辑，无新的机制、训练数据或受控对照。§1 与 §2.2.2 对音频训练的冲突父子共有，不作为 v3 新事实；此次不入候选。 |
| #693 [`2205.10034v1`](https://arxiv.org/html/2205.10034v1) → [v2](https://arxiv.org/html/2205.10034v2) | 题名绑定 SE-MoE；正文可比 90 个带 ID 的段/式/表正规化后无变化，训练 §2、推理 §3 和 §5 的实际内容不重算。当前 v3 不用；本次排除元数据/编辑修订。 |
| #829 [`2302.07612v1`](https://arxiv.org/html/2302.07612v1) → [v2](https://arxiv.org/html/2302.07612v2) | v2 提交 06-11 10:01:07Z，新增 §4/App.B/C/E 对照，已入正文；保有父版路径搜索作为旧内容。 |
| #879 [`2304.06939v1`](https://arxiv.org/html/2304.06939v1) → [v2](https://arxiv.org/html/2304.06939v2) | v2 提交 06-09 21:49:58Z；重抽 Table 3 和新增 §4/Fig.5/App.C 两类来源阐释已入正文，旧训练对照不重算。 |
| #959 [`2306.00986v2`](https://arxiv.org/html/2306.00986v2) → [v3](https://arxiv.org/html/2306.00986v3) | v3 提交 06-11 23:36:38Z；普通物件的 §2/3/5 主文不变，App.A/B 对读差异是空间索引及符号一致化，式中比较对象、成本和证据未变；不入候选。 |
| #1001 [`2306.04757v1`](https://arxiv.org/pdf/2306.04757v1) → [v2](https://arxiv.org/pdf/2306.04757v2) | v2 提交 06-11 01:47:26Z；官网下载 PDF 为 128/129 页，普通 §4–6 的主题结构与 Table 5/6 关键对照核相同，当前不见普通评估实质修订。由非作者可只抽核普通设置；安全范围外不使用。 |
| #703 [`2206.04615v2`](https://arxiv.org/html/2206.04615v2#S2.SS2) → [v3](https://arxiv.org/html/2206.04615v3#S2.SS2) | v3 提交 06-12 17:51:15Z；普通 §2.2 父子均为 24 个 JSON 任务，v3 增说明选子集时按关键词覆盖及任务类型挑选，并加交叉引用；不是重选或重跑成绩。未采任何受限任务内容；该普通编辑差额不入候选。 |

## 第一批准入与排除校准

[Dalton 回执](./FIRST_BATCH_REVIEW.md)已完成三项准入与两个排除的校准，只接入正文 §6 首批范围，不签整体来源、Books POST 或整日。[后续待独核批次](./NEXT_BATCH_HANDOFF.md)不重复首批。以下保留原校准入口：

| 目标 | 窄独核 |
| --- | --- |
| New #36 `2306.06189v1` | 同期榜及确版 §3 / §6.1 表 9：训练内消融与训练后去除分开；Table 1 A100 batch 128 不用附录 TensorRT 或部署结果代签。 |
| New #489 `2306.07174v1` | §2.1–2.3、§3.1–3.2 Table 2/3：写者冻结、逐 token query 检索块再展开，65k 库/1k 局部、训练和检索额外费用；核 Books 差额，不授无限历史。 |
| SRC-META-AI I-JEPA release | [14:52:31Z 作者旧页](https://web.archive.org/web/20230613145231id_/https://ai.facebook.com/blog/yann-lecun-ai-model-i-jepa/)已述代码/权重发布；[当前官方仓](https://github.com/facebookresearch/ijepa#pretrained-models)只证明现有配置与 checkpoint，和 1 月 `2301.08243v1` 同家族但不同事件，不重算首发或实验。 |
| New #53 [SAM Survey `2306.06211v1`](https://arxiv.org/abs/2306.06211v1) | 原榜及作者确版完整摘要：整理既有 SAM 用途、组合和后续研究，不给改变设计的原创机制或新对照；贡献不足排除。 |
| New #96 [Arabic Multimodal Sentiment Dataset `2306.06322v1`](https://arxiv.org/abs/2306.06322v1) | 原榜完整摘要：新阿语情感集和既有 Transformer/词对齐工具的领域应用，未见改变基础模型多模态机制的一手对照；范围/贡献排除。 |

## LongMem Books 写前交接

唯一 owner：`MODEL-LONG-CONTEXT`，[Ch22 State continuity](../../../../../books/part-02-model/22-long-context.md#state-continuity历史可访问与计算连续性不是同一问题)。主协调持 Ch22 写权，拟以 [Dalton 非作者回执](./FIRST_BATCH_REVIEW.md#longmemch22-写前位置与拟文边界)的逐字窄段为准，实际 POST 另验；以下仅保留首批原作者提案，不是待执行稿。位置在开头的递归状态段之后、在线 latent context 构造之外及之前，不改 FoT。差额仅固定历史 K/V 的编码坐标、另训逐 token 读者及块寻址/原 token 消费，不是 Agent 事实存储或 Serving cache 合同。

> 在本地窗口之外保留历史时，也可以回读旧的注意力键值，而不把检索文本重新拼回输入。[LongMem v1](https://arxiv.org/html/2306.07174v1#S2)让冻结主干写入指定层的历史 K/V，另训侧网络按当前 token 查询块的平均 key，再展开所选块的原 token K/V，与本地注意力分开计算并按头融合。冻结写者避免的是适配期间旧键与新键由不同参数版本产生，不保证检索相关、历史有效或更换主干后库可复用。原对照限 1k 本地窗口和 65k 记忆工作点；侧网络、适配、索引与查询均有成本，模型容量不同也不能把困惑度差额全归冻结。更换编码版本须另验或重建；检索、容量或独立回归不合格时，保留可回放的显式窗口与原文检索，不让历史 K/V 取得来源或发布资格。

## IFactor Books 写前交接

唯一 owner：`MULTIMODAL-WORLD-MODELS`，[Ch25 Latent dynamics](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-dynamics)。拟置于该小节 RSSM 段后、Imagined rollout 前。现文已区分真实观测校正、想象 prior 与观测/回报监督；差额只在两个正交筛选条件以及世界模型与 policy 的消费者不同，不是 Ch26 动作执行层。非作者 PRE 与主协调实际批准前不写 Ch25。拟文：

> 即使状态能继续推进，也不必把所有能预测的分量交给策略。先区分某分量是否受上一步动作直接影响，再看它是否与未来累计回报相关；一步改不了的量仍可能影响回报，一步能改的量也可能与当前目标无关。[IFactor v1](https://arxiv.org/html/2306.06561v1#S3)在受控任务里让模型共同学习这四类潜状态，只让策略读取两类与回报相关的状态。可辨识是作者在时滞结构、联合观察映射可逆和 Jacobian 支撑条件下对块作出的结论，不唯一确定块内坐标，也不把互信息估计或模拟得分当真实系统的分解证明。时间采样粒度、奖励或观察变更时重验状态支持与旧任务；联合建模、估计器、策略再训和独立 rollout 均要计费。状态或预算不足时保留较完整的潜状态与可核的观测，另验动作结果，不用较小的策略输入批准真实控制与安全。

## 机构首轮实取和恢复

- OpenAI 有效 RSS `pubDate` 为 UTC 07:00，正值 PDT 午夜；同日最早 [17:10:39Z 旧页](https://web.archive.org/web/20230613171039id_/https://openai.com/blog/function-calling-and-other-api-updates)原正文可读，但已在北京窗外。[官号原公告](https://x.com/OpenAI/status/1668668732347129856)直读不可用，通过固定帖号的文本镜像核作者、原链接与 `created_at=Tue Jun 13 17:16:42 +0000 2023`，编号时间另复算 17:16:42.814Z；都不倒推 API 上线时刻。本窗排除已见公告；仅找到可定于 16:00Z 前的作者发布/可用原件才重开，不移动到别的日报。
- Anthropic 具名政策文的公开字段为 06-13，核心是 NTIA 反馈与规范建议；Research 精确 CDX 06-12～14 为空，待 Research/News 邻接。Google Research 月档可读，Publications 精确键 06-12～14 无回放，需另查具名作者原件。Meta 06-13 08:50:26Z FAIR 网关为可读但非完备的机构目录；独立的 14:52:31Z I-JEPA 旧页已入首批。
- Seed 官站 bundle 的本版公开调用对 `article_type=1` 明确使用 `x-tt-locale: US`；[API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=0&order_desc=true) 的 US offset 0 为 10 / next=10，offset 10 为 1 / has_more=false；共有 11。用 `ArticleMeta.PublishDate` 取窗内唯一 `1686585600000`（北京 06-13 00:00），目录指 `2306.02982`；只保题录与日期，不读受限技术。CN offset 0 为空，US/CN 的 type 0 和 2 均为空；记录为当前目录口径，非当时历史博客完备性。
- Qwen、DeepSeek、Moonshot、Z.ai、百度、小米、MiniMax 的首轮 GitHub commits API 均为 403 限流。以下一轮实际转查原站与网页作者发布；不把限流写成零命中或不适用。腾讯照旧暂停。
- 网页回退实取状态已并正文 §2，API 首轮结论不再代表整个来源。DeepMind 已用 [6 月 12 日官文](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems/) 与 [6 月 14 日官文](https://deepmind.google/blog/google-cloud-driving-digital-transformation/) 锚邻接，不证明窗内不存在夹项。Meta 的 [08:50:26Z Gateway](https://web.archive.org/web/20230613085026id_/https://ai.facebook.com/research/)不是具日出版清单。
- 机构补查分开官网/档案边界。目标 UTC 日的 CDX 精确 HTTP 200 键：`ai.facebook.com/blog/`、`ai.facebook.com/research/publications/`、`www.anthropic.com/news`、DeepMind 三种历史/现代 blog URL、`research.google/pubs/`、Moonshot/DeepSeek 官网主页、Seed 英文 Research、MiniMax News、百度 Research 均返回空数组。当前官方刊表、具名作者材料、月级记录与当时缺回放分别列 §2；不以档案无捕获否定发布日期。
