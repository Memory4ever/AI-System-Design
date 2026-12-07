# 2025-02-28 Daily 原始筛选与复查线索

窗口：北京时间 2025-02-27 全日。执行检查：2026-12-02T16:40:37+08:00。仅当窗每日源及实际触发的定点材料；不从 Weekly、相邻日候选反推。早稿日期、同家族增量及 Books 锚点才跨日定位。

## arXiv 榜与停止位置

- [官方 cs/new 原件](https://web.archive.org/web/20250228000325id_/https://arxiv.org/list/cs/new) 从首项至 846 项终止，无下一页；页标 Thursday, 27 February 2025。去 Wayback 包装的当次响应 SHA-256 为 `faa75c6ef08838f45df5e044c8cfcf04af03f0d691f1537a170e6ecb1e65fbc4`。New 1–464、Cross 465–526、Replacement 527–846。计数是原榜分段，不是被人工评审或有贡献的数。按 [官方日程及公告发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 对应北京时间 02-27；快照的 UTC 采集时刻不作为公布时刻。
- 先按榜内 `Subjects` 确切分类集合查 `cs.CL cs.LG cs.DC cs.AI cs.CV cs.RO cs.AR cs.PL cs.OS cs.PF cs.IR cs.MA`，保留 primary/cross 的身份。在这些类别中，以候选题名词群和正文摘要组合做有界搜索；特别回看较生僻或通用标题，避免只靠 LLM 字面：训练（pre-training、optim、sharpness、data mixing、distill、alignment、reward、MoE、LoRA），推理（generat/decode、continuous execution、KV/cache、quantize、sampling、attention、GPU/kernel/accelerator、parallel/resource），多模态/具身（VLA、latent diffusion、speech/video、world/model-based planning、robot policy），平台/Agent（retrieval/ANN/RAG、benchmark、tool/generalize、GUI、plan、debate/consensus、gate、router、feedback）。Novel titles 补漏得到 schema 输出、收敛表示、形式语言等线索。通用编译/视觉、普通推荐与领域科学不扩成全篇队列。跨列和机构发现按 ID/标题归并。
- 初筛依据为可能相关项的完整题摘，或官方发布核心正文；版本比较先用历史榜中 `/html/<id>vN` 而非现行默认版本，优先对照受影响章节与必要前版，排除新版本变化假象。安全方向只记录非操作层的排除或独立可用防御命题；相关来源暂停和不可隔离材料不查原件。最终用 exact-v1 或当窗 exact-vN 实读位置见报告 §4。未做代码攻防复现、full paper sweep、基准实机验证或版本全史重扫。

### 版本与代表性排除

| 线索 | 当窗判断或停点 |
| --- | --- |
| [MixLLM](https://arxiv.org/abs/2502.18482v1) 与 [Alexa+ 技术页](https://www.aboutamazon.com/news/devices/new-alexa-tech-generative-artificial-intelligence) | 前者正文可对照质量/成本预测、延迟约束与反馈，后者已见早直播而没有发布选择/状态机制，不因应用共享主题而一并入选。 |
| [LLM-Based Topic Labeling](https://arxiv.org/abs/2502.18469v1)、[LLM Code Efficiency](https://arxiv.org/abs/2502.18489v1) | 在具体业务/代码任务包装已有方法，未识别可迁移的系统机制或设计反证。 |
| [LLM Real-time Finance Grounding](https://arxiv.org/abs/2502.18471v1)、[medical classification](https://arxiv.org/abs/2502.18506v1) | 以金融数据、病种筛查作为应用内容；不是新基础训练或通用推理系统。 |
| [Comparative ChatGPT/DeepSeek coding study](https://arxiv.org/abs/2502.18467v1)、[General Reasoning](https://arxiv.org/abs/2502.19402v1) | 前者比较指定模型但无新的可解释证据；后者提出从头 RL、合成课程和短窗口为后续方向，现有任务转移结果不能核这些方案。和有受控只变协议的 [debate v1](https://arxiv.org/abs/2502.19130v1) 区分。 |
| [JIRIAF](https://arxiv.org/abs/2502.18596v1)、[edge-cloud scheduling](https://arxiv.org/abs/2502.18773v1) | 通用 HPC Virtual Kubelet 和特定边缘调度，未对大模型训练/服务的目标与状态提出实质新约束。Perlmutter 同批纳入是因可被复查的 GPU counter 分母与空间/时间混杂，不把任一 HPC GPU 论文自动准入。 |
| [LLM steering](https://arxiv.org/abs/2502.18644v1)、[CLLoRA](https://arxiv.org/abs/2502.18910v1) | 受测教辅风格单目标的优化与特定联邦配额下长度/质量比较；未采用为通用表示几何或可迁移 LoRA 策略。 |
| [RAG parameter optimization](https://arxiv.org/abs/2502.18635v1)、[Low-Confidence Gold](https://arxiv.org/abs/2502.18978v1) | 前者的常规多目标 BO 在金融/医疗任务找工作点，未见新调度/预算语义；后者的小样本具体筛选配方，不泛化为低置信数据一定更好。 |
| [Agent-centric information access](https://arxiv.org/abs/2502.19298v1)、[Personalized preference analysis](https://arxiv.org/abs/2502.19158v1) | 方向框架/当前产品样本，未让待采用的检索状态、权限或训练设计产生可核变更。 |
| [LongEval](https://arxiv.org/abs/2502.19103v1)、[Multi-entity QA](https://arxiv.org/abs/2502.18993v1)、[REALM-Bench](https://arxiv.org/abs/2502.18836v1) | 任务拆分、评价 rubrics 与题库有意义；本次没采用标注/组题为跨系统机制。对照入选的 ANPMI（无题干先验）、SchemaBench（独立的 shape/escaping 失败）与 REFUTE（正向求解/反向证伪分测）有明确混杂修正。 |
| [Sparsing Law v2](https://arxiv.org/html/2411.02335v2)、[Movie Gen v2](https://arxiv.org/html/2410.13720v2)、[HASS v3](https://arxiv.org/html/2408.15766v3) | 分别在 v2 §6、v2 §6.4.2、v3 附 A.8 找到新增受控证据，保留这些版本而非重计旧方法。 |
| [Knowledge in Superposition v3](https://arxiv.org/html/2408.07413v3)、[MIR-Bench v3](https://arxiv.org/html/2502.09933v3)、[COSMOS v2](https://arxiv.org/html/2502.17410v2)、[Autoregressive Image Generation v2](https://arxiv.org/html/2502.16965v2)、[How Far are LLMs from Real Search? v2](https://arxiv.org/html/2502.18387v2) | 以当窗精确 HTML 和紧邻版本的核心方法、结论性对照复核，未见改变当窗采用命题的差异；不能把现行较晚版本或作者书目注释代替历史正文。 |
| [AttentionPredictor v2](https://arxiv.org/html/2502.04077v2)、[Systematic Outliers v2](https://arxiv.org/html/2502.06415v2)、[LUME v2](https://arxiv.org/html/2502.15097v2) | 受影响段来自恢复率文字、资助致谢或 benchmark 构建文字修整，未改主要评价结论。LUME 主站当下为 v3，但当窗榜明链 v2。 |
| [ELICIT v2](https://arxiv.org/html/2410.09343v2)、[Training-Free Activation Sparsity v3](https://arxiv.org/html/2408.14690v3) | 抽查已存在的能力库/迁移、原端到端单 batch 的补叙，未获独立的新生产约束。 |
| [LLMs as Microservice Trace Generators v2](https://arxiv.org/html/2502.17439v2) | 测生成/拟合普通微服务 trace 的证据不等大模型 serving trace、KV/调度机制或容量基准；只保留范围判定。 |
| 含不可隔离攻击流程、安全测试操作，或已暂停来源的信号 | 不扩展为构建、复现、评测实施或可执行配方；仍保留独立安全审计边界的 [G-effect](https://arxiv.org/html/2502.19301v1) 作为报告证据。 |

## 机构与触发入口

- OpenAI：[发布文](https://openai.com/index/introducing-gpt-4-5/) 与 [模型发布说明](https://help.openai.com/en/articles/9624314-model-release-notes) 表记 2025-02-27；同家族[系统卡](https://openai.com/index/gpt-4-5-system-card/)仅用于核发布及评价边界。现行发布文明确是旧公告；历史结果与当前服务供应分开。按日期级公布依据，不填猜测时刻。
- Anthropic：[Research](https://www.anthropic.com/research) / [News](https://www.anthropic.com/news) 及 [Wayback availability](https://archive.org/wayback/available?url=www.anthropic.com/research&timestamp=20250227130000)，定位 20250227115137 的近窗 Research，没有可读且完整的晚间连续切片，不当零命中。
- Google：[DeepMind Blog 第 8 页](https://deepmind.google/blog/page/8/) 的 2 月切片、[Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 03-05 KiVA→02-27 [HCI for AGI](https://deepmind.google/research/publications/106025/)→02-26 非平稳 Bandit。HCI 完整摘要为研究愿景，未提交新系统实现与比较；Google Research 的现行 Publications 和近窗目录不足以绝对覆盖。暂停的单一材料家族不访问。
- Meta：[FAIR Research](https://ai.meta.com/research/) / [Blog 第 6 页](https://ai.meta.com/blog/?page=6)，定点在 02-28 足球 scouting 案例附近停止；范围只模型训练和架构且不是历史日更索引。Movie Gen 在 arXiv Replacement 精确收 v2，不重复作机构首次。
- Qwen：[官方 RSS](https://qwenlm.github.io/blog/index.xml) 中明确的 02-25 02:00:04 +0800 和 03-06 00:00:04 +0800 两端足以夹住历史模型公告流切片；不是关于合著稿的保证。
- DeepSeek：[V3 技术报告](https://arxiv.org/abs/2412.19437)、[官方 Day 4 树](https://github.com/deepseek-ai/open-infra-index/blob/bf880385d0a6aca2b68ee7d59862c9b5b1369ef0/README.md#day-4---optimized-parallelism-strategies) 与 [带日期的公开 commit 列表](https://github.com/deepseek-ai/open-infra-index/commits/main/?since=2025-02-26&until=2025-02-28)。发布期树中 Day 4 三个 repo 的受检 SHA 及证据位置在报告；仅把这些树当 artifact 新证，不以 Git author time 单独证明全球首次上网。不合并 Day 3 或 Day 5，也不将后来的生产 Serving 结论前移。
- Moonshot：[官方 Blog](https://platform.kimi.com/blog) 自 03-03 Muon 项下至 02-19 MoBA，[官方 GitHub](https://github.com/MoonshotAI) 仅定点 Moonlight/MoBA。可见区间不证明当窗平台全覆盖。
- 智谱：[中文 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released)，按模型、架构、训练推理与 Agent 停在尚未回达本窗的现有索引；不能从当前卡片推导 2025-02 的零技术发布。百度：[技术博客](https://ernie.baidu.com/blog/zh/) / [文心研究](https://ernie.baidu.com/zh/research/)，当前文心条目同样没有当窗逐日技术目录。
- [MiMo](https://mimo.xiaomi.com/) 与 [首代官方公开 repo](https://github.com/XiaomiMiMo/MiMo) 不早于 2025-04；[MiniMax Image-01](https://www.minimax.io/news/image-01) 官方标 02-28，现行[站点 Blog](https://www.minimax.io/blog) / [中文](https://www.minimaxi.com/blog) / [Agent 技术](https://agent.minimax.io/docs/techblog) 未恢复本窗连续切片。腾讯混元全源及明确关联或不可隔离材料按用户暂停，不检索、不访问镜像。
- Amazon 只作[Alexa+ 技术说明](https://www.aboutamazon.com/news/devices/new-alexa-tech-generative-artificial-intelligence)、[既有直播](https://www.aboutamazon.com/news/devices/amazon-2025-devices-alexa-event-live-updates)与[SDK 原文](https://developer.amazon.com/en-US/blogs/alexa/alexa-skills-kit/2025/02/new-alexa-announce-blog)定点比对。技术页 `article:published_time=2025-02-26T16:46:17.233Z`→北京 02-27 00:46:17.233。直播已有 Bedrock、Nova/Anthropic、按任务选模型、expert 与串服务；开发者公告只是三个接入方式、早期访问和示例，缺签名/状态、选择器和性能依据，不提升为可复用机制。
- Hi Robot 合并 [2025-02-26 作者日期页](https://www.pi.website/research/hirobot)、[作者原贴](https://x.com/physical_int/status/1894829058883731962) 与 [平台原始公开字段](https://cdn.syndication.twimg.com/tweet-result?id=1894829058883731962&lang=en&token=1)，作者原贴 `created_at=2025-02-26T19:17:06.000Z` → 北京 02-27 03:17:06；同窗官方 arXiv New #464 及 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2502.19417) 登记 `2025-02-27T03:15:45.000Z`。只采用同一材料家族，不从页面地方日期复制成北京 02-26，也不将两个索引事件算两项。

### Seed 目录著录与正文归属

查 Seed [Research](https://seed.bytedance.com/en/research) 页发布的 [论文 type1 p60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true) 15 条，`next=80`，官方查询 header `x-tt-locale: US`。p60 顺序上 ID232 `1740672000000`（02-28）→ ID194、120 `1740585600000`（02-27）→ ID227 `1740499200000`（02-26），明确夹住当窗；[p80](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true) 末页首条已到 02-17。技术 [Blog type2 p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=20&order_desc=true) 18 条，从 ID2430 03-03 到 ID2455 02-25 已跨窗口，故不继续新一页。

- ID194 [SuperGPQA](https://seed.bytedance.com/en/public_papers/supergpqa-scaling-llm-evaluation-across-285-graduate-disciplines)；核 [官方 02-21 原列表](https://web.archive.org/web/20250222000517id_/https://arxiv.org/list/cs/new) 已见 ID 2502.14739，正文已早公开。此处只判定本窗不是该家族首次，不重跑旧日。
- ID120 [COMET](https://seed.bytedance.com/en/public_papers/comet-fine-grained-computation-communication-overlapping-for-mixture-of-experts)：官网标 02-27 但正文链接到 arXiv，属于目录线索。原件 `v1 Thu, 27 Feb 2025 06:36:45 UTC` 在当日 14:00 EST 截止前，最早可能是美东当晚 20:00 = 02-28T01:00:00Z；[DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2502.19811) `registered 2025-02-28T03:01:28.000Z`。这是区间，不是精确 arXiv 公布时分。对 [MLSys 正式稿](https://openreview.net/pdf/ccd25e02b7cad74fad8a896270a71a7da60c6147.pdf)和 [OpenReview venue](https://openreview.net/venue?id=MLSys.org)只根稿/日期定点，不扩扫会议；正式稿不能补目标窗公开权限。精确材料需求见报告 §5，仅一次。

## 记录边界

以上日期与机制是作者侧检查，不代替非作者独立终验。没有把训练/推理的本文样本称为复现实验或生产证书；保留项只按报告 §5 约定的材料重开，不多发同一请求。
