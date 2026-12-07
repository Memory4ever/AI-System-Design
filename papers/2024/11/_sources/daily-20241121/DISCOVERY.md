# 2024-11-21 Daily：发现、日期与准入记录

窗口是北京时间 **2024-11-20**，不是 arXiv 提交日、会务收录日期或运行的 2026 年。检查于 2026-12-02 19:25–19:36（UTC+08:00）进行。下述列表只用于本日报，未使用 Catchup、旧 Weekly 或邻日报作为候选来源。

## arXiv 原始公告与主题切片

- [历史原页](https://web.archive.org/web/20241120024731id_/https://arxiv.org/list/cs/new) 抓取响应 HTTP 200，`x-archive-orig-date: Wed, 20 Nov 2024 02:47:38 GMT`，`memento-datetime: Wed, 20 Nov 2024 02:47:31 GMT`，1,967,147 字节，SHA-256 `a5e632dbef887cfd96daffe4fb126be1bb34e6bb5622b461b5334aaec1b3bdb0`。标题 `Showing new listings for Wednesday, 20 November 2024`；历史适用的[官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)为美东 20:00，11 月标准时换成翌日北京时间 09:00。该页在 11-20 02:47 UTC 已可见；日程与快照一同把公告归于 11-20 北京日，不还原更细的单篇真实公开秒。
- 单页 664 行是宽榜：New #1–345（`2411.11852`–`2411.12740`）、Cross #346–408（末 `2411.12730`）、Replacement #409–664（末 `2411.11748`），每段均 showing all，无续页。范围是 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，读取同分类身份一次。
- 在 title 上检查 language model/LLM、multimodal、token、Transformer、attention、inference/GPU、speculative、pretrain/fine-tune、reward/reasoning、RAG、distribution/latent/diffusion、foundation/world models、policy/agent/prompt、expert/quantization/serving/scheduling 等表达；用摘要查 speculative decoding、continuous batching、MoE、distributed training、KV cache、disaggregation、VLA、TP/PP 等容易漏题名的机制，另浏览同窗相关标题补查 latent policy、部署、长视频与数据选择。读可能相关完整题摘，不把 664 行或宽词命中作为候选队列；整类相关但未显示项目增量的主题不扩池。
- 主体条目按公告 `#itemN`、ID 和 exact v1 绑定；并查当前原始页的版本、评论及显式更正/撤回信号。后版不替代本日版本。无新首公开证据的项目可跟踪有限新事件，但不因换站或会议题注加候选。

| 公告行／ID | 题摘判断与停点 |
| --- | --- |
| #19 `2411.11909`；#27 `2411.11919`；#31 `2411.11925`；#33 `2411.11927`；#36 `2411.11932` | 分别考察移除示例文字捷径、跨模态扰动的检测盲点、连续空间验证、共享前缀的多视角对齐、失忆与可唤回提示分辨；各以 exact v1 入选。 |
| #197 `2411.12355`；#255 `2411.12523`；#278 `2411.12591`；#322 `2411.12692`；#333 `2411.12713`；#344 `2411.12736` | 分别考察按 query 分配视频细节、去冗余与覆盖权衡、文字先验规划与图像证据分责、跳过前的 ReLU 支持预测、每 token 选择正负视觉条件、API-only 指令搜索；各以 exact v1 入选。 |
| #1 `2411.11852`；#3 `2411.11856` | LUTMUL 的公开题摘只在图像分类 FPGA 数据流评价，未给项目大模型关心的算子形状或端到端工作负载证据；Verilog 用现成工具反馈评价领域代码生成，没有大模型 kernel 编译路径、调度或训练实现的新增对照。 |
| #2 `2411.11853`；#13 `2411.11895`；#198 `2411.12357` | 前者改变财务角色仿真条件，结论绑金融规范与单剧情、没有跨场景 guard 验证；中项是现成 RAG 的 IS 试点和治理建议，未改变检索或执行；后者分层组织 LLM 软件设计经验，案例没有新执行语义、失效或成本对照。 |
| #10 `2411.11892` | IDE 交互 replay 的取消/拒绝统计能提示浪费；题摘与方法的配置研究没有把“用户拒绝”与“取消传播到模型实际停止”的服务端状态分开证明，不将这一领域样本升级为取消机制或节能因果证据。 |
| #35 `2411.11930` | AtomThink §3 将已有 PRM、步级 SFT、搜索和动作标签组合到视觉数学；§4 的领先不能隔离离散步骤接口相对同预算已有步骤搜索的增量。保留为视觉数学数据/配方线索，不采用宣称的机制解释。 |
| #37 `2411.11933`；#144 `2411.12240`；#174 `2411.12304` | METEOR 在领域任务上组合蒸馏、迭代和反馈；Indic tokenizer 比较提供语种人群的序列长度排序，未隔离新的 tokenizer 设计约束；Mortal Agents 提出推想但无可核训练/行动机制或证据。 |
| #51 `2411.12000`；#83 `2411.12078`等 | AI for Science 暂缓；不通过 Data、RAG、Agent 或评估重引入，也不整理可操作风险内容。 |
| #90 `2411.12103`；#327 `2411.12701` | 安全相关排除信号：未将个别安全评测或触发样例制作成可操作复现材料；只留审查身份和结论权限限制。旧测试下降不单独证明信息删除，生成解释不能担任后门因果证明；不从现有窄展示写通用攻防机制或保证。 |
| #411 `2202.09481v2`、#431 `2307.11019v3`、#463 `2402.15000v3`、#499 `2405.19262v3`、#508 `2406.05085v2`、#509 `2406.05981v4`、#529 `2408.02205v3` | Replacement，按原栏题摘、版本评论和主题查漏；没有读取到当窗新增的机制、已明确的稳健性反侧或兼容性变化，不推断全版本逐字相同。ShiftAddLLM v3/v4 的量化与重参数同核心，当前栏为 NeurIPS 录用题注，不重计。 |
| #576 `2410.14148v3`、#581 `2410.19572v4`、#599 `2411.07635v3`、#604 `2411.09209v2`、#612 `2411.10557v2` | FiSAO / RALA / JoyVASA / MLAN 比较指示版本与在前题摘，未见关键机制变化；ChunkRAG 无变更理由足以触发机制重审。不能由“有 PDF”或 replacement 直接记作新研究。 |
| #603 `2411.09003v2`、#625 `2411.11496v2` | 必查安全修订信号。前者作者注明补增模型图；v1 两种模型 v2 十种、同一方法和同类作者判分，不把样本扩面升级为新的防护、安全或跨模型保证。后者 v1/v2 同一核心题摘和公开范围，未见纠错或改变安全适用条件的说明；不收录可操作细节。 |

## OpenReview 定点首公开

按 exact title 从 [公开 notes 搜索](https://api2.openreview.net/notes/search)读前 6 条左右，按精确题名、根 note、`readers: [everyone]`、`odate` 和可见同核心稿确认。结果总数不是命中数。空 `odate`、DBLP 导入、后续 venue 或提交时间均不用于证明更早。以下复核只作当窗去重和贡献边界，不开展会议全站扫描；暂停材料未读取。

| arXiv 命中 | 早公开根 note 和日期字段 | 同核心边界 |
| --- | --- | --- |
| #49 `2411.11984` | [ouRX6A8RQJ](https://openreview.net/forum?id=ouRX6A8RQJ), `1728008565725` | 步级信息增益与 toy/GSM8K 核心已在更早稿中。 |
| #93 `2411.12118` | [rUC7tHecSQ](https://openreview.net/forum?id=rUC7tHecSQ), `1728008565725` | 检索任务、最小层数与隐式课程已公开；此处不认作新发现。 |
| #124 `2411.12188` | [fvNn2rgj4Y](https://openreview.net/forum?id=fvNn2rgj4Y), `1728008565725`，现标撤回 | 只证更早出现相同常速前向分布日程与相同测试族；撤回会议版本不入选、不评分、不作为技术证据；不是说 arXiv 版本已撤回。 |
| #203 `2411.12364` | [zjeHLSiNv1](https://openreview.net/forum?id=zjeHLSiNv1), `1728008565725` | UltraMem、MoE 对照、2000 万 slots 已有。当前摘要首句 scaling 措辞不同，不把不一致的增长关系当新实证。 |
| #205 `2411.12372` | [lnuXaRpwvw](https://openreview.net/forum?id=lnuXaRpwvw), `1731500244976` | V1/V2、质检信号及至 1.6B 的数据消融为同核；既不是数据首次 release，也非相关消融首次公开。 |
| #212 `2411.12405` | [64tbpZHRLO](https://openreview.net/forum?id=64tbpZHRLO), `1731703203893` | 方向性 persona steerability、基线偏置和响应的行为量尺同核心。 |
| #246 `2411.12498` | [vAtloKH4lA](https://openreview.net/forum?id=vAtloKH4lA), `1728528874181` | ALT / FLD² 逻辑语料与 reasoning 测试已公开。 |
| #270 `2411.12580` | [1hQKHHUsMx](https://openreview.net/forum?id=1hQKHHUsMx), `1728008565725` | 7B/35B、2.5B token 子集、影响函数比较事实和程序性证据同核。 |
| #292 `2411.12633` | [je3GZissZc](https://openreview.net/forum?id=je3GZissZc), `1728008565725`；[cD4Qop8N8X](https://openreview.net/forum?id=cD4Qop8N8X), `1731230724189` | 图扩散、仿真伪示范、一两个示范下的 in-context policy 已公开。 |

## 机构记录与边界

- **OpenAI：**官方 [RSS](https://openai.com/news/rss.xml) 读取 11-19 至 11-21 相邻项；Grab `Wed, 20 Nov 2024 17:00:00 GMT` 已是北京 11-21，且为既有视觉 fine-tuning 的客户用例；red teaming 的下一项为 `Thu, 21 Nov 2024 10:30:00 GMT`，不在本窗。[GPT-4o ChatGPT release note](https://help.openai.com/en/articles/9624314-model-release-notes#november-20-2024) 只有产品质量说明，无训练、架构或归因对照；日期有无时区不影响排除。Research 入口做日期和主线定点补检。
- **Anthropic：**定点检查 [Research 当期存档](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research) 与 [Claude Platform release notes 2024-11-13、20、21 相邻段](https://platform.claude.com/docs/en/release-notes/overview#november-20-2024)。[评测统计文章](https://www.anthropic.com/research/statistical-approach-to-model-evals) 页面标签 Nov 19，旧目录的 `publishedOn:2024-11-19T16:11:00.000Z` 转北京时间 11-20。CLT、cluster SE、减少题内方差、配对差与 power 是 [2411.00640 exact v1](https://arxiv.org/html/2411.00640v1) §2–5 的同核说明；约三倍 SE 有原文 Table 4 的 DROP 3.05×，Inspect 已在 v1 引用，不把博客插图或者工具指路作为新实验。该论文精确 DOI 的 [arxiv.content findable 登记](https://api.datacite.org/dois/10.48550/arXiv.2411.00640) 为 11-04 02:56:14 UTC，只需证主体早于本窗。官方 11-20 API 事件另有机制增量：Messages API 从单 token/minute 限制换成 input 和 output 各自的 token/minute 限制；11-21 Admin API 不计。现行 rate-limit 页不倒填为历史阈值与计量细节。
- **Google：**[Google Research Publications](https://research.google/pubs/) 与 [DeepMind News/Research](https://deepmind.google/blog/) 作限日期/主题定位；可分支线 [Scaling wearable foundation models](https://research.google/blog/scaling-wearable-foundation-models/) 11-20 是 10 月已有 [2410.13638 v1](https://arxiv.org/abs/2410.13638v1) 的官方解说，规模、受试人群与技术主线同核。暂停的具名 Google/OpenReview 材料及不可分内容不查询、无替代。
- **Meta：**[Publications p11](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=11) / [p12](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12) 向后跨过 11-20；[FlashAttention-3 目录](https://ai.meta.com/research/publications/flashattention-3-fast-and-accurate-attention-with-asynchrony-and-low-precision/) 同核的 `2407.08608`，精确 DOI 登记 `2024-07-12T01:57:36Z`。Llama Guard Vision 的 [2411.10414 exact v1](https://arxiv.org/abs/2411.10414v1) 精确 DOI 登记 `2024-11-18T02:49:36Z`，早于 11-20 目录。Llama Guard INT4 目录 11-20 只陈述[已发布的模型卡对应版本](https://huggingface.co/meta-llama/Llama-Guard-3-1B-INT4)的端侧摘要，模型发布与门槛不由目录重置；[2411.17713](https://arxiv.org/abs/2411.17713v1) 的期后 DOI 登记 `2024-11-28T02:53:07Z`，不将后到完整论文数据倒写入目录。11-20 stakeholder chatbot 为 Llama 产品案例。
- **Qwen：**[官方 RSS](https://qwenlm.github.io/blog/index.xml) 11 月相邻条目为 11-12 Coder、11-15 1M、11-28 QwQ，字段 `+0800`；11-15 和 11-28 已跨目标窗，没有当窗条目。
- **DeepSeek：**[R1-Lite-Preview 中文原告知](https://api-docs.deepseek.com/zh-cn/news/news1120/) 11-20 是网页体验版，页面公开可见推理过程与作者自报任务结果，API、开源当时仍为后续计划。没有训练法、部署执行或对照协议足以改变机制判断，作为发布背景记录，不用后来的 R1 论文替代。
- **Kimi：**[官方 changelog](https://platform.kimi.com/blog/posts/changelog) 读 2024 年段，11 月只有 4 日，结合 [MoonshotAI 研究入口](https://github.com/MoonshotAI) 与目标日期/长上下文和 Agent 机制查漏；没有本窗技术原文线索，非全网无遗漏证明。
- **Z.ai：**[官方 Research](https://www.zhipuai.cn/zh/research)、[release notes](https://docs.z.ai/release-notes/new-released)、[GitHub 组织](https://github.com/zai-org) 与 11-20 限日 GLM/架构/推理/Agent 查询。当前公开目录没有可完整复原的 2024-11-20 页游标；能取的是索引落点和更早 GLM-4-Plus 原文，不据此宣称 2024 站史完整。
- **Seed：**[英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，请求头 `x-tt-locale: US`，p0 实 19 条已跨日（p20 实 18 仅核边界）；type=2 p0 实两条、p20 空且 `has_more:false`。ArticleID 166 `PublishDate:1732032000000`（UTC 11-19 16:00，BJT 11-20 00:00 的日期键；不作事件实际秒），[独立可读英文 Article](https://seed.bytedance.com/en/public_papers/dstc-direct-preference-learning-with-only-self-generated-tests-and-code-to-improve-code-lms) 明示 2024-11-20，有完整作者贡献说明。同核 `2411.13611` v1 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2411.13611) 记录 `Submitted 2024-11-20T02:03:16Z`、`registered 2024-11-22T02:49:18Z`，不是本日 arXiv 公告。日期按 Seed 官方贡献公开，方法按精确 arXiv v1，合并在一个家庭。
- **Baidu：**[ERNIE 官网](https://ernie.baidu.com/blog/zh/)、[代码入口](https://github.com/PaddlePaddle/ERNIE) 的历史补检使用 [千帆更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 11 月段。11-20 是 SDK 新增两个已有模型精调删除操作的调用，不证训练状态语义、权限或算法改变。11-21 Agent 服务/训练调度不在窗。
- **MiMo：**[小米 MiMo 首个模型项目](https://github.com/XiaomiMiMo/MiMo) 的首发条目为 2025 年 4 月，不适用于此窗的 MiMo 来源；不外推到小米其他团队。
- **MiniMax：**打开中英 Research/Blog、[MiniMax-AI](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)，用 2024-11-20 日期和 Hailuo/video、attention、Agent 做限界定位；[2024-08-31 Video-01 说明](https://www.minimax.io/news/3-billion-interactions)、[2025-01-15 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 是窗外边界，不把没有复原的 2024 当日原始技术目录当成已证明空。
- **排除边界：**腾讯混元整源、不可分内容及暂停的 Google/OpenReview 具名材料没有发起查询。固定每日组外仅触发 OpenReview 具名身份/早公开，不扫其他按需源；Anthropic API 仍属本机构的技术变更。

首批校准：独立复核者以 exact v1/11-20 变更回看 CSpD、SparseInfer、Anthropic，并抽查 RAG 试点、分层架构、FlashAttention-3 目录。保留三项拟入选；不将连续 lossless、对 SwiGLU 的泛化、提供方内部调度或目录日期升级为证据。最终日级复核另见日报 §6。
