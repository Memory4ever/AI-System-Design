# Daily Research — 2024-07-22

**规范：** V3
**窗口：** 2024-07-21 ～ 2024-07-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:33:50+08:00

## 1. 结论

在已经核实的来源中，未发现北京时间 7 月 21 日首次公开或实质更新、且达到本项目贡献门槛的材料。arXiv 当窗无新常规批次；ICML 7 月 21 日开幕，不能将 7 月 8 日已出版的论文集重计为当日发布。两场活动的具名技术材料仍有公开日期缺口；四个机构的历史目录未完整恢复。因此结论是已核材料没有入选，不是当日没有研究发布。

候选 0 个，证据审阅完成 0 个；Books 无整合、无“已有覆盖”判断，无修改。独立复核已通过；外部保留项仍未通过对应覆盖判定。

## 2. 来源覆盖

每日来源依注册表次序列出。原件、搜索边界和逐项排除理由见[发现记录](../_sources/daily-20240722/DISCOVERY.md)；未扫描 Weekly 组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)，技术条目 07-18 GPT-4o mini 至北京时间 07-24 17:00 Rule-Based Rewards；按官方域名补检 07-21 模型/训练。 | 已检查 | 无当窗线索。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[Newsroom](https://www.anthropic.com/news?subjects=alignment) 07-17→08-01 段，补检模型、解释性、Agent、评估；[Circuits 月更原文](https://www.anthropic.com/research/circuits-updates-july-2024)为 07-31。 | 已检查 | Vienna 具名演讲另列，不等于机构发布。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/) 07-16→07-30 段、[Google Research](https://research.google/pubs/)当窗主题和[7 月 Blog](https://research.google/blog/2024/07/) 07-18→07-22；07-21 标签的 [*Levels of AGI*](https://arxiv.org/abs/2311.02462)并无当窗新版本。 | 已检查 | Google IDE Expo 与 Vienna 具名活动另列。 |
| SRC-META-AI | [Publications 第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14) 07-17→07-22 段及当窗模型/FAIR；[核物理案例](https://ai.meta.com/research/publications/from-neurons-to-neutrons-a-case-study-in-mechanistic-interpretability/)按范围排除，[Llama 3.1 作者发布](https://ai.meta.com/blog/meta-llama-3-1/)为 07-23。 | 已检查 | 无当窗可入选的新机制。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 06-07→08-08；[Qwen2 报告版本史](https://arxiv.org/abs/2407.10671)与 [v1 登记](https://api.datacite.org/dois/10.48550/arXiv.2407.10671)排除当窗首公开；当窗模型、MoE/训练补检。 | 已检查 | 无当窗线索。 |
| SRC-DEEPSEEK | [官方 Changelog](https://api-docs.deepseek.com/updates/#date-2024-07-24) 06-28→07-24、[Coder V2 仓库](https://github.com/deepseek-ai/DeepSeek-Coder-V2)及同域窄检模型、MoE 和推理。 | 已检查 | 无当窗原件；API 日志仅代表其所列事件。 |
| SRC-MOONSHOT | [Kimi 官方历史日志](https://platform.kimi.com/blog/posts/changelog) 07-10→07-31、[MoonshotAI](https://github.com/MoonshotAI)及 [Mooncake 版本史](https://arxiv.org/abs/2407.00079)，查缓存、长上下文、Agent。 | 已检查 | 现 Blog 卡片并非完整旧档，已查切片无当窗原件。 |
| SRC-TENCENT-HUNYUAN | 应用户要求暂停整个来源及不可分离关联路径，未访问。 | 受阻 | 用户授权边界，不能视为已覆盖或零命中；不自行重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)首查、[发布说明](https://docs.z.ai/release-notes/new-released)、当窗 CDX；[GLM-4 版本](https://arxiv.org/abs/2406.12793)与 [CodeGeeX4 产物历史](https://huggingface.co/zai-org/codegeex4-all-9b/commits/main)具名补查。 | 受阻 | 已查具名材料没有当窗事件；缺该日历史 Research 目录或具名原件（§5）。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[GitHub](https://github.com/ByteDance-Seed)，按 `publish_year=2024` 跟[官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true)论文与 Blog 的美/中文分页到各自结束标记。论文 07-10→07-29 的可见材料无当窗条目。 | 受阻 | 英文论文可见 47/52；Blog 英/中文各只返回 2 条，非完整历史目录，不可给不可见记录定日（§5）。 |
| SRC-BAIDU-ERNIE | [旧 Blog](https://ernie.baidu.com/blog/zh/)转新站，[现 Research](https://ernie.baidu.com/zh/research/)与当窗 CDX 无旧页；[千帆日志 7 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年7月) 07-18→07-23 及 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)具名补查。 | 受阻 | 缺当窗技术 Blog 原件或历史索引，不能由产品日志代替（§5）。 |
| SRC-XIAOMI-MIMO | [官方 Paper / Blog](https://mimo.xiaomi.com/)、[官方仓库](https://github.com/XiaomiMiMo)和[首代报告](https://arxiv.org/abs/2505.07608v1)指向 2025 年起的 MiMo 公开材料。 | 不适用 | MiMo 来源在本历史窗口尚未开始。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog) Blog 与 [GitHub](https://github.com/MiniMax-AI)、[Agent Blog](https://agent.minimax.io/docs/techblog)现行入口和当窗 CDX；定点核 [abab6.5](https://www.minimax.io/news/abab65-series) 04-17、[Video-01](https://www.minimax.io/news/video-01) 08-31。 | 受阻 | 现目录不覆盖 2024-07-21，官方具名发布不是缺失技术目录的替代（§5）。 |
| SRC-ARXIV | [当窗最后 CS 回放](https://web.archive.org/web/20240721155955id_/https://arxiv.org/list/cs/new)、[历史公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)和[UTC 窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-20T16%3A00%3A00Z%20TO%202024-07-21T15%3A59%3A59Z%5D&page%5Bsize%5D=1)，覆盖规定 12 个 CS 分类的批次核验。 | 已检查 | 无新常规批次；登记为 0 是旁证，不证明其他源或独立修订缺席。 |
| 表外：[ICML / PMLR](https://proceedings.mlr.press/v235/) | 实际触发：核对 v235 [出版方卷说明](https://github.com/mlresearch/v235#readme)、[开幕与会议日期](https://icml.cc/Conferences/2024)；[当日 Expo](https://icml.cc/Expo/Conferences/2024/Expo)只查具名 Google Graph/LLM 总览和 IDE 演示。 | 受阻 | 卷为 07-08、Graph/LLM 为已有研究总览；IDE 独立技术内容的当窗公开证据未恢复（§5）。 |
| 表外：[FAR.AI Vienna Alignment Workshop](https://www.far.ai/events/vienna-aw-24) | 实际触发：07-21 活动及[主办方 09-09 复盘](https://www.far.ai/blog/vienna-alignment-workshop-2024)，按具名记录核 RLHF、评估及人类监督。 | 受阻 | 演讲当日举行，现有录像为之后发布；所查当窗对外公开原件或日期未证实（§5）。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无可确认当窗且满足贡献门槛的候选。未重计旧稿、目录日期、会议开幕和手头只有会后证据的演讲。

## 4. 证据与知识整合

无入选项，无 Books 改动。日期排除和用户要求暂缓的范围只留在[发现记录](../_sources/daily-20240722/DISCOVERY.md)，不作为模型、系统或评估结论。

## 5. 缺口与下一步

本窗终态保留项：以下外部缺口已隔离，不计覆盖通过，不支持候选、Books 或无遗漏断言；无剩余可执行的本窗待办。

- **[Z.ai Research](https://www.zhipuai.cn/zh/research)**：缺 2024-07-21 历史研究目录及当日模型/系统条目首公开原件。现目录、当窗 CDX 和 GLM-4/CodeGeeX4 的具名替代均不能给未知条目定日；获得官方历史目录、同日存档或带原始公开日期的当日作者报告后只重开 SRC-ZAI。
- **[ByteDance Seed](https://seed.bytedance.com/en/public_papers)**：论文/Blog 的 `total` 与实际返回不符，缺不可见条目的身份和日期；换 locale、页大小、读至停止及官方项目补检未恢复。获得当日官方列表留档或带首次公开日期的具名作者论文、博客原件后，只重开 Seed 当日范围；不逐条追索全部 2024 年缺页。
- **[ERNIE](https://ernie.baidu.com/blog/zh/)**：旧 Blog 改址、当窗 CDX 无回放。现行技术目录及千帆文档只覆盖各自可见条目。获得该日旧 Blog 目录、官方技术报告或可靠的同期原件快照后，只重开 SRC-BAIDU-ERNIE 的当日模型/系统条目。
- **[MiniMax](https://www.minimaxi.com/blog)**：中文旧 Blog 的当窗 CDX 无回放；当前站与可恢复发布只能核对可见项目，不知道有无当日技术条目。获得当日官方 Blog/报告/代码发布历史原件及日期后，只重开 SRC-MINIMAX 的当日模型/系统范围。
- **[ICML Expo：AI for software development at Google](https://icml.cc/Expo/Conferences/2024/talkpanel/35243)**：官方议程描述 IDE 对话 demo，现 session 无录像嵌入且当窗回放未恢复。缺在北京时间 07-21 公开且能区分于已有工作的实质技术内容；仅接受同期公开录像/讲义或同日作者技术页面，重开这一个 session，不重扫 ICML。
- **[FAR.AI Vienna](https://www.far.ai/events/vienna-aw-24)**：Gopalan RLHF、Bridgers 评估、Leike 监督及 Tamkin Agent 具名线索只有会议日期与后续录像/论文，现网页的卡片日期亦不能代替可见时点。只在获得这些演讲当窗对公众开放的主办方直播记录、同期讲义/网页或可验证时间的作者原件后重开对应一项；不拿 09 月录像或 10 月论文倒投结论。

用户暂停的整个混元来源、不可分离路径、指定 OpenReview 条目及 AI for Science 不属于上述待恢复材料；仅用户明确解除对应暂停后才重开。

## 6. 复核

复核者：主协调智能体（非本日报作者）

结论：通过

首批准入校准核了 *Levels of AGI* 的目录日期与论文版本史、Meta 目录日期与 Llama 3.1 原件、PMLR 与会议日期分离。独立写后复核重核了这些日期排除，另核 07-21 当窗 Wayback CDX 的旧 arXiv 批次与 DataCite 0 条 v1 登记、ICML 实际 Expo 和 FAR.AI 07-21 举行与 09 月发布的区别；会后材料不能确认两处具名技术内容当日已公开，更不支持性能主张。复核确认 Seed 的分页/语言版保留项与 Z.ai、ERNIE、MiniMax 的旧档缺口均单独隔离，不作零命中。无拟入选和 Books 改动；未复查整份宽列表、Weekly 组或用户暂停范围。`validate_research.py --report` 与 `git diff --check` 通过，机器校验不替代语义复核。
