# 2025-08-12 Daily 原始来源与筛选记录

唯一事件日 2025-08-11 BJT，UTC 窗口为 [2025-08-10 16:00, 2025-08-11 16:00)。检查执行于 2026-11-22（+08）。从当日独立恢复，八月索引仅确认尚无本日停点；其他日期只在具名事件上核去重。先行样本与校准见 [CALIBRATION](CALIBRATION.md)。

## 日频来源

定点发现范围为模型架构/训练、推理运行与评估、多模态/具身、Agent/RAG。日期检索以官方域名、具名产品或论文为键；搜索用 `after:2025-08-09 before:2025-08-14` 和 `August 11 2025` 辅助找到前后正控，回到原件才判公开日。不扫每周组；组织 GitHub 补检仅用 `created:2025-08-10..2025-08-12` 的机构新仓页作线索，空结果不能否定旧仓更新。

| 来源 | 原件、停止点与限制 |
| --- | --- |
| SRC-OPENAI | [Research Index 08-09 20:51:36 UTC 实际回放](https://web.archive.org/web/20250809205136/https://openai.com/research/index/)及[当前目录](https://openai.com/research/index/)；具名核 [08-07 GPT-5 System Card](https://openai.com/index/gpt-5-system-card/)和[防御训练正文首发 08-07](https://openai.com/index/gpt-5-safe-completions/)，不以随后 PDF 页日期覆盖首发。[08-11 ChatGPT Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)发布的是既有 connector 可搜索范围和套餐推广变化，未交付新的检索/隔离机制；不收。API changelog 八月段为 08-07 GPT-5 与 08-20 Conversations 等，非本日新增。没有近于窗末的可用 Research 历史分页，覆盖限可恢复页面和官方补检。 |
| SRC-ANTHROPIC | [08-12 22:05:14 UTC Research 回放](https://web.archive.org/web/20250812220514/https://www.anthropic.com/research)和[官方 Research](https://www.anthropic.com/research)，停在近窗可见标题/发布时间；补核 [Claude Opus 4.1（08-05）](https://www.anthropic.com/news/claude-opus-4-1)与 [Claude Sonnet 4 1M context（08-12）](https://www.anthropic.com/news/1m-context)。没有把后来的 09-17 事故文章里提到的八月现象当 08-11 公告。 |
| SRC-GOOGLE-AI | DeepMind [News 页 6](https://deepmind.google/blog/page/6/)及 [Publications 页 2](https://deepmind.google/research/publications/page/2/)跨过本窗，具名案例 [Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) 08-05；Google [Research Blog 2025-08 月表](https://research.google/blog/2025/08/)相邻 08-07 和 08-12，不落本窗。[Google pubs](https://research.google/pubs/)和 [DeepMind Research](https://deepmind.google/research/)的窗口附近 Availability 查询未给目标快照，现 pubs 分页不是 2025-08-11 的日期切片；有日期的论文入口才可重开 Google Research 论文缺片。 |
| SRC-META-AI | [08-11 05:55:09 UTC Blog](https://web.archive.org/web/20250811055509/https://ai.meta.com/blog/)与 [08-13 19:36:48 UTC Research](https://web.archive.org/web/20250813193648/https://ai.meta.com/research/)均取得页面，结合[官方 DINOv3 公告](https://ai.meta.com/blog/dinov3-self-supervised-vision-model/) 08-14 排除窗外发布。Research 首页不是可穷尽的逐日论文表。 |
| SRC-QWEN | [08-13 10:14:36 UTC 官方旧 Blog 回放](https://web.archive.org/web/20250813101436/https://qwenlm.github.io/blog/)，首屏最新近窗记录 [Qwen-Image](https://qwenlm.github.io/blog/qwen-image/)为 08-04，下一页更旧未展开；当前同站 [Qwen-Image-Edit](https://qwenlm.github.io/blog/qwen-image-edit/)为 08-19，非本窗。 |
| SRC-DEEPSEEK | [API News](https://api-docs.deepseek.com/news/)与[官网](https://www.deepseek.com/en/news/)，抓事件日期至 [DeepSeek-V3.1 08-21](https://www.deepseek.com/en/news/deepseek-v3-1/)和 [R1-0528 05-28](https://api-docs.deepseek.com/news/news250528)，当日没有具名原始发布命中；只限正式记录，不作项目全提交核查。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)相邻期为 08-01 K2 高速版和 08-22 K2 提速；[MoonshotAI 组织](https://github.com/MoonshotAI)的指定日期新仓补检返回零。无进一步候选依赖。 |
| SRC-TENCENT-HUNYUAN | 用户停查，未请求官方站、GitHub、镜像、缓存、第三方搜索替查；不报零，不恢复。 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-V 公告](https://github.com/zai-org/GLM-V/blob/main/README_zh.md)及 BF16 [提交记录](https://huggingface.co/api/models/zai-org/GLM-4.5V/commits/main)；和 [上日具名保留项](../../11/README.md#5-缺口与下一步)核对，仅 08-11 正式发布采信，不宣称 08-10 制品从未可见；2507.01006v3 的提交本身已在 08-13 UTC，非当日。另有 GLM-4.5 文本技术报告 arXiv v1，家族和 4.5V 发布不同。Research 当期完整历史分页仍未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications 08-17 20:34:49 UTC 实际回放](https://web.archive.org/web/20250817203449/https://seed.bytedance.com/en/public_papers)、[Model Portfolio](https://seed.bytedance.com/en/seed_model_portfolio)及组织新仓补检。初轮日期目录缺片已用[英文文章列表](#seed-英文论文和博客日切)补足该站的两个 08-11 子流；不是对所有 Seed 作者论文的穷举。Seed Diffusion Preview 07-31 与 [Seed-OSS 制品 08-20](https://github.com/ByteDance-Seed/seed-oss/blob/master/MODEL_CARD.md)窗外。 |
| SRC-BAIDU-ERNIE | [官方旧 Blog 06-30 09:24:52 UTC 回放](https://web.archive.org/web/20250630092452/https://ernie.baidu.com/blog/zh/)太早，不用以判当日；[现 Research 有日期列表](https://ernie.baidu.com/zh/research/)与[官方仓](https://github.com/PaddlePaddle/ERNIE)核 06-30 ERNIE 4.5 开源与 [08-14 FastDeploy 2.0](https://ernie.baidu.com/blog/zh/posts/fastdeploy2.0/)相邻边界。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/)、[MiMo-VL 官方 2508 更新](https://github.com/XiaomiMiMo/MiMo-VL/blob/main/README.md)及 [RL 制品版本记录](https://huggingface.co/api/models/XiaomiMiMo/MiMo-VL-7B-RL-2508/commits/main)。月份后缀不是日期，产品线具名查到已有较早 2508 制品；不把旧版本被传播当本窗发布。组织日期新仓无命中。 |
| SRC-MINIMAX | [英 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与组织定点新仓检索。近窗作者原件 [Speech 2.5](https://www.minimax.io/news/minimax-speech-25) 08-07，[Hailuo 首尾帧](https://www.minimax.io/news/minimax-hailuo-02-start-end-frames-feature-is-now-live) 08-28。当前选录并非当期全量日期表，需 08-11 官方 News/Blog 日期目录或具名原件。 |

### Seed 英文论文和博客日切

直接读取英文 `/en/public_papers` 页面时，首屏是当前列表，不是 2025 切片；`/en/blog` 页面未返回可读日期行，未因页面无行而判零。按主会话提供的官方入口，读取同站前端使用的 `GET /api/get_article_list_v2`：`locale=en&publish_year=2025&count=20&order_desc=true`，`x-tt-locale: US`，论文 `article_type=1`、博客 `article_type=2`，分别查 `page_token=0,20`。记录 `sub_article_list[].ArticleMeta.PublishDate`、英文题名和 `TitleKey`，两子流各页返回非空且按该字段降序。首页各返回 18 条（服务报总量论文 94、博客 45），下一页分别返回 20 / 18 条，均已跨到六月；不按返回行数自行生成 offset，也未向更旧页展开。这里是英语官方站当前可恢复的发布日期目录，不是历史逐字快照。

正控：[POLARIS 官方 Blog 正文](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)写 `2025-07-15`；API `1752508800000` UTC 显示 `07-14 16:00`，BJT 为 `07-15`。用它和下列相邻正文验证日期粒度：08-11 窗口为 `[1754841600000,1754928000000)`，不把字段编码成午夜解释为精确公开时刻。

| 官方子流 | 日期前后正控与停止点 | 本窗处置 |
| --- | --- | --- |
| [Publications](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0) | 首页降序相邻为 [M3-Agent 08-13](https://seed.bytedance.com/en/public_papers/seeing-listening-remembering-and-reasoning-a-multimodal-agent-with-long-term-memory) `1755014400000` 和 [Seed Diffusion 正文 08-04](https://seed.bytedance.com/en/public_papers/seed-diffusion-a-large-scale-diffusion-language-model-with-high-speed-inference) `1754236800000`；第 2 页首条 06-20。 | 无 08-11 目录条目，不移动两篇的已证日期，不从目录否定独立 arXiv 或未选录论文。 |
| [Blog](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0) | 首页降序相邻为 [VeOmni 官方博文 08-14](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training) `1755100800000` 和 [RoboCup 正文 08-01](https://seed.bytedance.com/en/blog/bytedance-seed-helps-tsinghua-win-robocup-championship) `1753977600000`；第 2 页首条 06-18。 | 无 08-11 官方英文目录条目；VeOmni 博文与其 arXiv 论文为不同事件，均不借该博文移入本窗。 |

## arXiv 历史批次与主题边界

按 [2025-01-06 版官方公告/发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，8 月使用 EDT；周日 20:00 ET 为周一 08:00 BJT。无目标时段节假日例外。官方列表由 Wayback Availability 的实际时间定位后回放，不用 Catchup，也不把日期检索当作公告。

| 官方回放（UTC） | 实见列表与停止位置 |
| --- | --- |
| [08-11 00:03:09](https://web.archive.org/web/20250811000309/https://arxiv.org/list/cs/new) | 08-08 Friday，464 new / 53 cross / 323 replacement；仅作为前批正控。不可因为 UTC 刚过零点就当 08-11 日榜。 |
| [08-11 12:03:03](https://web.archive.org/web/20250811120303/https://arxiv.org/list/cs/new) | 08-11 Monday，417 new / 36 cross / 298 replacement 全部在一屏；按事件段解析 751 条。以该完整窗内批次为主锚。 |
| [08-12 00:03:13](https://web.archive.org/web/20250812000313/https://arxiv.org/list/cs/new) | 相同 08-11 列表、事件段、ID 顺序，确认窗末后仍可读目标批，不把快照时间当新公开日。 |
| [08-12 14:33:50](https://web.archive.org/web/20250812143350/https://arxiv.org/list/cs.DC/new) | 08-12 Tuesday，16 new / 10 cross / 7 replacement；仅作分类后侧正控。cs.CL 和 cs.LG 可用性定位落到更早日期，没有拿错日分类替代当期 CS 全榜。 |

筛选只在主线 12 类 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 有界挖掘：工程（KV cache、prefill/decode、serving、GPU/kernel、量化、序列/流水并行）、模型和训练（LLM/Transformer、MoE、distillation、reward/optimization、long context）、多模态（生成、world model、affordance、对齐）和 Agent/RAG（tool use、multi-hop、检索与评估）。精确三组标题探针经 ID 去重首轮 34 条（24 new / 1 cross / 9 replacement）；随后用 `memory scheduler / workload / retrieval / alignment / routing / quantization` 及 `vision-language / agentic / visual reasoning / image editing / diffusion` 等同义词补漏，取回这些题目中可能改变主线设计或有纠错信号的条目，不把 751 条榜单升级为逐篇队列。replacement 只核具名、明确纠错/撤回或可能改变结论的当窗版本，相关时才取它紧邻前一版之必要域。

日期正控：new 段 [KnapFormer v1](https://arxiv.org/abs/2508.06001v1) 提交是 08-08 04:06:08 UTC；CS cross 段 [2508.06133v1](https://arxiv.org/abs/2508.06133v1) 属 math.OC，不能直接假定跨列就是全球首公开。其周五 cut-off 前 v1 的最早公告界为 08-11 00:00 UTC；[精确 DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2508.06133) 为 arxiv.content / findable，registered = 2025-08-11T01:40:20.000Z，两界同属 08-11 BJT；结合实际 cross 段定位该日。主类 eess.AS 的 [NanoCodec v1](https://arxiv.org/abs/2508.05835v1) 提交 08-07 20:20:32 UTC（已过周四 14:00 EDT），最早界也是 08-11 00:00 UTC；[精确 DOI 的 arxiv.content/findable 登记](https://api.datacite.org/dois/10.48550/arXiv.2508.05835) 08-11 01:33:02 UTC，联合界同属目标日；[后续 ISCA 书目](https://www.isca-archive.org/interspeech_2025/casanova25_interspeech.html)不能代替逐日发布。文本 [GLM-4.5 v1](https://arxiv.org/abs/2508.06471v1) 亦在 new 段；作者 07-28 博文/制品与完整技术报告不是同一事件，[08-11 卡片更新记录](https://huggingface.co/zai-org/GLM-4.5-FP8/commits/ca7adcbd7cff34ca022e212812a8783bfbe104ac)也明确补正文链接，不以当前博客后补链接把论文自动归 07-28。

## 按需触发及表外定点

- **SRC-LLAMA-CPP**：当日部署反馈和运行时改动触发窄查；公开 Release 页面取发布时间字段，不用 tag/commit time 代替。b6124（09:52:11 UTC）到 b6134（15:25:43 UTC，b6133 为 15:30:41 UTC）有七个公开包；[b6135](https://github.com/ggml-org/llama.cpp/releases/tag/b6135) 08-12 03:01:30 UTC 窗外。b6125–b6127、b6130 未提供可读 release 页面（HTTP 404）；不据此否定开发提交。GitHub API 遇公开限流，改用官方 Release HTML 和对应官方 patch；不读取无关 release 正文。
- **llama.cpp 具名恢复**：Hume 的 #15226/#15238 Files 失败保持原记录；本轮未重复发请求。[证据交接](EVIDENCE.md#llamacpp-本地原件交接)中的两份官方 patch、Release HTML 已由 [Hume 独立复核](REVIEW_HUME.md#llamacpp-两份本地补丁有限静态证据通过)，只闭合指定片段的有限静态证据及其发布时间和合入锚。不重拉 b6132 或其他版本，其余只保已证的发布事实，不推实现或运行表现。
- **表外 CCL 2025**：定点核 [2025.ccl-1.75](https://aclanthology.org/2025.ccl-1.75/) 与 [旧作者稿 2404.11502](https://arxiv.org/abs/2404.11502)，同机制与任务族；会议卷为 August，会议日期范围 08-11–14 不是正文首公开日。未发现可定位到本日的实质新版，排除正式收录重计，不扩扫会议。
- **OpenReview 只查实际触发**：对本窗替换带 CoLM/CoRL 字样的具体稿辨认原版本/收录关系，包括 [Rank1 出版版](https://openreview.net/pdf?id=Pg0PAvbhGv)与 [LaDi-WM 出版版](https://openreview.net/pdf/108f28899d6c07ddf99f761dd641e1e1fef57a02.pdf)等。未识别出须以 08-11 独立公开批次计的事件；不扫会议全提交。其余按需项目无具体证据依赖或具名本窗发布触发，未启动。

## 排除与恢复

[独立校准](CALIBRATION.md#主会话独立校准)确认 2508.06297 的摘要背景把增长写作指数、正文 §1 则为线性，并非原文提出新纠错；2508.05669 的 TEDS 差额局限于小样本财报，不证明通用结构盲区。两项均维持排除。OpenAI connector 只是已有产品功能范围变更；Meta DINOv3、Anthropic 1M、FastDeploy 2.0 各落真实邻日。Qwen、Kimi、DeepSeek 的具名条目也按原日，不移到本日。

### 22 条行政撤回

按 [08-11 官方 CS 回放](https://web.archive.org/web/20250811120303id_/https://arxiv.org/list/cs/new)的 Replacement 声明复算，归档 SHA-256 为 `65878937167d60f6a023d8b43c3daa3e27485884d763a1c92a6d8e037c6015b0`。751 个连续总榜位置中，有 22 项附同一 arXiv admin note，原因为作者身份有争议且不可验证：528、529、530、532、534、538、539、540、541、542、543、544、547、551、554、555、559、560、561、562、564、565。全组均为资格排除，不列候选、不评分、不进入 Books；仍包含在公告原始 298 Replacement 中，不读正文、旧稿或攻击内容。不以行政撤回推论文内容危险或归因给作者个人。

第 #543 [2502.00246v2](https://arxiv.org/abs/2502.00246v2) 是独立复核的精确版样本，不代其余 21 条的逐篇版本打开；其余条目均以同日原榜的逐位置 admin note 支持该资格处置。与[独立回执](REVIEW_HUME.md#原类时点和具名分层)一致。

### New #417 定点补漏

[同一官方原档](https://web.archive.org/web/20250811120303id_/https://arxiv.org/list/cs/new)最后一条 New 是 [LightSwitch 精确 v1](https://arxiv.org/abs/2508.06494v1)，该版元数据为 08-08 提交、官方公告归 08-11 BJT；[ICCV 书目](https://openaccess.thecvf.com/content/ICCV2025/html/Litman_LightSwitch_Multi-view_Relighting_with_Material-guided_Diffusion_ICCV_2025_paper.html)仅确认正式出版身份，[作者项目页](https://yehonathanlitman.github.io/light_switch/)回链同一 arXiv，未给可定更早正文公开日，均不用作本次公告日期。按 [Hume 具名初筛](REVIEW_HUME.md#追加日榜分层抽检2026-11-23-1323-0800)定点补受影响机制，不重读全榜。正式候选只增加这一家族，原榜数不变。

| 代表性材料 | 本日处置依据 |
| --- | --- |
| [2508.05668v1](https://arxiv.org/abs/2508.05668v1)、[2508.06401v1](https://arxiv.org/abs/2508.06401v1) | Deep Search Agent 和 RAG 的归纳综述；完整题摘未提供分离机制的新对照、反证或排序改变，不收。 |
| [2508.05652v1](https://arxiv.org/abs/2508.05652v1)、[2508.05664v1](https://arxiv.org/abs/2508.05664v1)、[2508.05728v1](https://arxiv.org/abs/2508.05728v1) | 户外路线、电力客服、宇宙学求解器辅导分别为任务适配；RAG/执行组合没有体现通用机制增量，第三项也属暂缓科学应用。 |
| [2508.06339v1](https://arxiv.org/abs/2508.06339v1) | 复核 §§3–4：跨硬件的 QR 奇异值算子比较本身有效，但实验是通用 SVD，未改这里追踪的 LoRA 更新链或 LLM 执行计划；题摘引用 LoRA 不是本日系统贡献证据。 |
| [2502.18418v2](https://arxiv.org/abs/2502.18418v2)、[2504.07912v2](https://arxiv.org/abs/2504.07912v2)、[2505.11528v2](https://arxiv.org/abs/2505.11528v2) | 当窗版本摘要中可归因机制与邻版一致，新增 CoLM/CoRL 收录标记不单独准入。以官方 forum/PDF 定点交叉，不由接受标签称全新发布。 |
| [2503.01996v2](https://arxiv.org/abs/2503.01996v2)、[2504.10143v5](https://arxiv.org/abs/2504.10143v5)、[2508.04682v2](https://arxiv.org/abs/2508.04682v2) | 检查当窗精确版与紧邻版的摘要及公开版本说明，没有查到纠错或实质贡献变化的信号；不以当前版本或不变摘要推逐字相同。若有具体新增表/主张才重开对应位置。 |
| [2508.00806v2](https://arxiv.org/abs/2508.00806v2) | 摘要重写触发定点比对。新摘要所列层特化压缩、activation recompute/retain 的 MILP 与策略随训练动态更新及 1.01–1.37× 区间 v1 摘要已有；核 v2 §§3–4 与变更说明，未识别有确切当日新机制。不给重复分，也不宣称两版全文相同。 |
| [2508.05674v1](https://arxiv.org/abs/2508.05674v1)、[2508.06059v1](https://arxiv.org/abs/2508.06059v1)、[2508.06296v1](https://arxiv.org/abs/2508.06296v1) | 直接面向攻击 Agent 优化、攻击工作流或自动诱导的内容不进入操作审阅。第三项有验收预算相关线索，保留为独立审阅的防御风险记录，未取得与本日可安全采用的、分离攻击工作流的正面评测证据，不采 ASR 或排名。 |

安全材料仅作非操作性风险/防御或修复结论。不提供攻击样本、训练诱导配方、利用条件或复现路径。
