# 2026-11-20 Daily 原始来源与筛选记录

本窗仅 2026-11-19（北京时间）；作者 `nov20_author`。首次现场读取 2026-11-20 09:02–09:10 +08。覆盖、候选审阅与复核分别取证；14 条到期来源、56 项证据与处置的日级判定见 [R32](REVIEW.md#r32-日级语义验收仅待作者终稿保存及实际写后)，以下保留实际工作经过及原始分层。

## 官方机构来源：首轮实际覆盖

- OpenAI：[Research 首页](https://openai.com/research/)专题最新 GPT‑6.2 链接 11-17；[Research Index](https://openai.com/research/index/) All 卡片 #1–2 是 11-18（*Research acceleration: The jagged frontier*、*Advancing chip design with OpenAI models*），以下 #3–4 为 11-17 release/system card，时间已经早于目标日；只读最新片段。查同窗系统实现的 [Engineering](https://openai.com/news/engineering/) #1 11-19 Performance Factory，#2 11-18 sandbox 即越过边界；已读 [Performance Factory](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)核心至 *What’s next*。帮助中心正式 release-notes 正文 Live Dictation 在 **11-18** 标题下（搜索片段误归 11-19，且仅披露实时转写行为，未披露推理实现）；不重列。
- Anthropic：[Research](https://www.anthropic.com/research) ARTICLES → Most recent 可见头项 11-17 *Claude solves two open problems in the physics of black holes*（日期在窗外，且 AI for Science 暂缓），下一项 11-16 Frontier Red Team，继续到 11-13 无倒序反例；定点查 `site:anthropic.com ("Nov 19, 2026" OR "November 19, 2026") Anthropic research`，官方 [IPO 定价](https://www.anthropic.com/news/anthropic-prices-initial-public-offering)落款 11-18，11-19 是预计交易日而不是公开日；行业/公司新闻不进入研究筛选。
- Google：[DeepMind 新闻](https://deepmind.google/blog/)第 1 页 November 月份切片；开上沿直接官方原文，*Gemini 4 Neon*、*Project Genie update featuring Genie 4* 均 11-18，*Gemini 4 Hydrogen* 11-12（11-16 更新）、*Gemini 4 Carbon is now available* 11-10。*AlphaGenome 2* 与公开天气数据列表项明确属于暂缓的 AI for Science，不打开可能双用的技术原文。列表在 October 标题处停止。Google Pubs 页有年份筛选且动态加载，不把默认列表当日过滤结果。
- Meta：[AI Research](https://ai.meta.com/research/)公开解析有标题、零行正文；不得由此认定无研究。其余经正常官方可用入口另记。
- Qwen：[旧博客](https://qwenlm.github.io/)页头明确迁移到 qwen.ai；[QwenLM 仓库](https://api.github.com/orgs/QwenLM/repos?sort=pushed&direction=desc&per_page=12)头两项 qwen-code 11-20T01:00:05Z、Qwen-Live-Harness 11-18T13:42:07Z，push 字段不代表 release；只追加定点。
- DeepSeek：[首页](https://www.deepseek.com/) Research 首部 V4.1、V4、V3.2；上沿标示 V4.1-Flash-1017，需核正式公布日与“更多”的技术研究上沿。
- Moonshot：[平台博客](https://platform.kimi.com/blog)可见由产品发布记录到旧 API 指南（26 卡）；[GitHub](https://github.com/MoonshotAI)上沿最新 kimi-code 更新 11-19。正式 [Releases Atom/API 条目](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=10)已读 CLI [2.7.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.7.0)（published_at 2026-11-19T11:16:28Z）和 [Desktop 1.4.0](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.4.0)（11:29:44Z）。暂不重复计 canary 或 UI 项，变更原件与旧结论差额待续。
- Hunyuan：已有明确平台 Stop，本轮没有访问、没有换端/换路径或重试。这里只登记受限，不报告零命中。
- Z.ai：[Research 上沿](https://www.zhipuai.cn/zh/research)最新 08-26，下一 08-14，[New Released](https://docs.z.ai/release-notes/new-released)开头最新 08-26，下一 08-18；[zai-org by push](https://api.github.com/orgs/zai-org/repos?sort=pushed&direction=desc&per_page=12)头项 zcode-plugins 11-17T16:00:47Z（北京时间 11-18），下一 ZCode 11-16。
- Seed：[新论文目录](https://seed.bytedance.com/en/public_papers)的 10-25 Recycler、10-15 等排在上沿，[Research](https://seed.bytedance.com/en/research)列表上沿亦 10-25 Recycler；[仓库 by push](https://api.github.com/orgs/ByteDance-Seed/repos?sort=pushed&direction=desc&per_page=12)头两项 11-19 为 VeOmni、Triton-distributed，之后 11-06；定点核 release 或 RFC，勿将普通提交升格。
- ERNIE：[Latest Updates](https://ernie.baidu.com/blog/zh/)模板可见头项 ERNIE 5.5 Flash Preview 11-11、ERNIE Evolve 11-09；[ERNIE Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=8)仅 ernie-4.5（2025-06-30T01:15:24Z）。
- MiMo：[官网](https://mimo.xiaomi.com/) Paper 面板可见技术报告日期 06-29；[仓库 by push](https://api.github.com/orgs/XiaomiMiMo/repos?sort=pushed&direction=desc&per_page=12)头项 MiMo-Code 11-18T14:27:46Z（北京时间 11-18），下一 ASR 10-29；检查发布上沿后关闭。
- MiniMax：[英文](https://www.minimax.io/blog)上沿 H3-Image 11-11；[中文](https://www.minimax.cn/blog)同家族 11-10；[Agent Tech Blog](https://code.minimax.io/docs/techblog)最新可见日期栏 11-05；[GitHub by push](https://api.github.com/orgs/MiniMax-AI/repos?sort=pushed&direction=desc&per_page=12)OpenAgentCore、MiniApps 11-19、Verifier 11-18，定点看是否为正式机制发布。

## arXiv：先主题查询，再官方公开批次有界补检

当窗主要提交桶用 11-17 19:00 到 11-18 19:00 UTC 仅发现，不自动确定公开日。语义分组覆盖训练与模型、推理和 kernel/编译、Agent 与检索、多模态与 World Model；标题术语只发现，具体候选读完整摘要。在 [Thu Nov19 官方新列](https://arxiv.org/list/cs.CL/new)可见标题 42 个新条目；[官方 pastweek](https://arxiv.org/list/cs.CL/pastweek?show=2000)带新/替换等共 72 条，可复查同日切片，不能把整类转成待逐条完成的队列。抽查发布日期边界时对照 [arXiv 日程](https://info.arxiv.org/help/availability.html) 20:00 EST 和精确版本证据；月目录不等公布时间，API `published` 值是提交时间。其余类有界题名扫描见下。

- Q1：[官方 Atom 查询](https://export.arxiv.org/api/query?search_query=%28cat%3Acs.CL+OR+cat%3Acs.LG%29+AND+%28ti%3A%22hybrid+attention%22+OR+ti%3A%22mixture+of+experts%22+OR+ti%3A%22long+context%22+OR+ti%3A%22language+model+pretraining%22+OR+ti%3A%22post-training%22+OR+ti%3A%22policy+optimization%22+OR+ti%3A%22knowledge+distillation%22+OR+ti%3A%22training+data%22+OR+ti%3A%22sampling%22+OR+ti%3A%22continual+pre-training%22%29+AND+submittedDate%3A%5B202611171900+TO+202611181900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)，`start=0,max_results=100`，totalResults=10，完整首屏停止。
- Q2：[官方 Atom 查询](https://export.arxiv.org/api/query?search_query=%28cat%3Acs.DC+OR+cat%3Acs.AR+OR+cat%3Acs.PL+OR+cat%3Acs.OS+OR+cat%3Acs.PF%29+AND+%28ti%3A%22LLM%22+OR+ti%3A%22Transformer%22+OR+ti%3A%22GPU%22+OR+ti%3A%22KV+cache%22+OR+ti%3A%22speculative+decoding%22+OR+ti%3A%22serving%22+OR+ti%3A%22distributed+training%22+OR+ti%3A%22large+language+model%22%29+AND+submittedDate%3A%5B202611171900+TO+202611181900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)，`start=0,max_results=100`，totalResults=12，完整首屏停止。
- Q3：[官方 Atom 查询](https://export.arxiv.org/api/query?search_query=%28cat%3Acs.AI+OR+cat%3Acs.IR+OR+cat%3Acs.MA%29+AND+%28ti%3A%22agent+harness%22+OR+ti%3A%22tool+use%22+OR+ti%3A%22tool+call%22+OR+ti%3A%22multi-agent%22+OR+ti%3A%22agent+memory%22+OR+ti%3A%22agentic+evaluation%22+OR+ti%3A%22agent+workflow%22+OR+ti%3A%22reasoning+effort%22+OR+ti%3A%22retrieval+augmented+generation%22%29+AND+submittedDate%3A%5B202611171900+TO+202611181900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)，`start=0,max_results=100`，totalResults=10，完整首屏停止。
- Q4：[官方 Atom 查询](https://export.arxiv.org/api/query?search_query=%28cat%3Acs.CV+OR+cat%3Acs.RO%29+AND+%28ti%3A%22vision+language+action%22+OR+ti%3A%22world+model%22+OR+ti%3A%22video+diffusion%22+OR+ti%3A%22multimodal+foundation%22+OR+ti%3A%22autoregressive+image%22+OR+ti%3A%22robot+foundation%22+OR+ti%3A%22vision-language-action%22+OR+ti%3A%22audio+visual%22%29+AND+submittedDate%3A%5B202611171900+TO+202611181900%5D&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending)，`start=0,max_results=100`，totalResults=26，完整首屏停止。

四组一共 58 次查询命中，跨组去重 57 个 arXiv 身份；**不是入选数量**，含范围外、未触发重要修订与题名不符者，不作为全文队列。

### 具名首批准入

- [2611.24809v1](https://arxiv.org/abs/2611.24809v1)完整摘要、submission history；明确见官方 cs.CL Thu19 新列。18 Nov 17:45:51 UTC 为周三 12:45:51 EST（早于 14:00），按 20:00 EST 日程最早对应 11-19 09:00 +08；[正式 DataCite 单 DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.24809)身份与标题相同、关系 client `arxiv.content`、`state=findable`，`registered=2026-11-19T05:36:00.000Z` 即 11-19 13:36 +08，并非实时时间或第三方首次发布。同日包络，无看见具体早稿信号；5 分标准审阅。作者含 ByteDance Seed，就相同论文在 arXiv 唯一计数，不从官方项目目录缺录推断漏扫全部资料。
- Q1 代表性标题排除：2611.23801 改进的是受限主动线性回归的 leverage 探索，没有项目主线关系；2611.23474 是人道援助道德选择应用，标题里的 MoE 非基础模型架构贡献。Q2 代表性标题排除：2611.24444 是变分量子电路模拟，2611.24264 是 GPU 图划分非大模型系统机制。Q4 2611.23953 是细胞周期领域研究，AI for Science 暂缓。未核这些排除项的首公开日期，深挖不会改变范围决定。

到期组有界收束后，未在已查主题发现须打开独立按需组的具名信号；Qwen 的变更及 OpenAI 生产材料来自每日现有来源，Cap-and-Track 亦为当窗 arXiv 家族，不额外复制来源或家族。未扩大到每周组、直接漏洞开发、AI for Science 或全类目录。

## 09:15–09:21 补查：边界与来源精确停止点

- Meta：同工具正常打开 [Meta AI Research](https://research.meta.ai/) Latest 可见 18 条，头部 11-09 / 11-06 / 10-28，Featured 10-12，不入目标日；这只覆盖 MSL 切片，注册 FAIR 目录仍不能正常抽取。定点日期检索补中 [Meta Newsroom](https://about.fb.com/news/) 11-19 的反诈骗公众教育剧集（公司活动，无模型机制），不泛化 MSL 结果到 FAIR/SAM/DINO。
- Google：[Research Blog](https://research.google/blog/)当窗头项 *A game you cannot win unless you have a quantum computer*（量子领域，范围外），下至 11-13 结束；日期搜索 Google Pubs 未得具名模型/系统当窗证据，仍不能从年份过滤推出日级边界。
- DeepSeek：[研究与动态](https://www.deepseek.com/news/)动态上沿为 09-10 V4.1 Flash 正式发布，下一 04-24 V4；研究索引上沿为 06-24 V4 技术稿、下一 02-25 DualPath。首页横幅 V4.1-Flash-1017 并非本窗日期依据。
- Qwen：[官方目录](https://qwen.ai/research)正常来源解析只有页面壳，需继续确认可用官方渲染目录。核心代码源定点 [Releases](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=15)，第 1 项 [v0.28.0-nightly.20261118.d9ac287c9f](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.0-nightly.20261118.d9ac287c9f)（非稳定，2026-11-18T22:29:34Z → 11-19 +08），下一 11-17T18:36:36Z → 11-18，15 个近期条目止于 11-12。变更说明逐行读，版本号、普通修补、界面更新不准入。只作为发布事件审查新共享 transport 占用及 idle suspension 两个合同，[#17662](https://github.com/QwenLM/qwen-code/pull/17662) merge 11-18T10:24:01Z，[#17690](https://github.com/QwenLM/qwen-code/pull/17690) merge 11-18T16:33:56Z，不能把 merge 叫 release。GitHub commit API 的精确 tag HEAD `d9ac287c9fd5fe46382aa28d6222f0c7d058f51f`，两次 compare 皆 `ahead,behind_by=0,merge_base=该 PR merge SHA`，仅证明这两域进入 prerelease，不证明启用或部署。
- Moonshot：CLI 2.7.0 与 Desktop 1.4.0 [tag commit](https://api.github.com/repos/MoonshotAI/kimi-code/commits/kimi-code-desktop%401.4.0)皆 `a5e355e2718a2ebf70d8229fa5a05fe35d5f98a1`，作为一个家族的两个发布事件，不将两组 notes 事实合成一个交付面。#4891/#4910/#4979 的同精确核心在 [11-18 canary 当日证据](../daily-20261119/MOONSHOT_EVIDENCE.md)已读，不重复。#4866 引用在正式 release 之外已见同一 0ea324c 的 [11-13 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.7.0-canary.20261113055733-391d9e7)；不能把历史修复计成今天首次出现。#5079 的独立合仓证据仅说明 workspace 源码/同 pipeline、独立产物和签名更新身份边界，UI 表现及安全不从合仓推导。
- Seed：分别读取 [VeOmni Releases API](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=8)上沿 v0.1.13 09-30、[Triton-distributed](https://api.github.com/repos/ByteDance-Seed/Triton-distributed/releases?per_page=8)上沿 v0.0.2-rc 2025-09-12。本窗 pushes 不是 release 或明示 RFC；不逐读普通提交。
- MiMo：[MiMo-Code Releases](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=8)四项、上沿 v0.1.17 11-13 08:02:45Z；官网 Paper 上沿较早，不从旧日期制造本窗事件。
- MiniMax：[OpenAgentCore Releases](https://api.github.com/repos/MiniMax-AI/OpenAgentCore/releases?per_page=8)上沿 v0.0.14 11-07 10:32:03Z；[MiniMax-Code-MiniApps Releases](https://api.github.com/repos/MiniMax-AI/MiniMax-Code-MiniApps/releases?per_page=8)有效空列表只证无该仓 release，不证整个机构无本窗更新。

### 三处后续覆盖去歧

- Google：[11 月技术博客](https://research.google/blog/2026/11/)上沿 11-19 量子游戏例（范围外），下一 11-13，至此止。[Pubs](https://research.google/pubs/)相关 NLP 切片无日级日期字段；上沿具名 PLD 对照官方 [arXiv 2602.21103](https://arxiv.org/abs/2602.21103) 与 7 月 ACL，Agent Gym 同 [2608.15591](https://arxiv.org/abs/2608.15591)，均已有早期公开。11-18 至 11-20 精确日期主题补查无可进一步定位对象，不作 Pubs 全日负断言。日级目录缺口单独保留，等可读官方目录或新具名原始记录复开。
- Meta：主入口零行、正常 [MSL](https://research.meta.ai/) 切片不等 FAIR、另一公共 research 出版入口跳到登录；窄查官方站点 11-19 与 FAIR/SAM/DINO 名称，无可归入的具名正文，TorchMultimodal release 空、Newsroom 公众教育都不能作研究候选。以可读目标日 FAIR 发布目录或日期明确的相关官方原件作为精确复开点，不继续泛搜，不声称目录无结果。Meta 作者的 Cap-and-Track 文件由官方 arXiv 入口发现，仍按同事件家族只计一次。
- Moonshot：读取两项 [CLI](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.7.0)/[Desktop](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.4.0)完整发行记录与 [#5079 合仓原件](https://github.com/MoonshotAI/kimi-code/pull/5079)。稳定交付的可证事实是同一 HEAD 下分别发布，不把 tag/合仓当作 Desktop 与 CLI 同一产品或签名、更新、E2E 兼容性已验证；原核心接口由同提交 canary 已覆盖，稳定本身不改变设计判定。登记为一个既有家族的正式版本事实，**不作为新评分候选**；有独立兼容迁移证据或另一个 changed domain 事件才重开，不逐读普通依赖变动。

## arXiv 有界标题补检与继续批次

2026-11-20 09:17–09:18 +08，官方 pastweek 查询在 `Thu, 19 Nov 2026 (showing n of n)` 标题开始，下一时间标题停止（未读其他日内容）：[cs.CL](https://arxiv.org/list/cs.CL/pastweek?show=2000) 72 项、[cs.LG](https://arxiv.org/list/cs.LG/pastweek?show=2000) 218 项、[cs.DC](https://arxiv.org/list/cs.DC/pastweek?show=2000) 21 项、[cs.AI](https://arxiv.org/list/cs.AI/pastweek?show=2000) 230 项、[cs.CV](https://arxiv.org/list/cs.CV/pastweek?show=2000) 223 项、[cs.RO](https://arxiv.org/list/cs.RO/pastweek?show=2000) 104 项、[cs.AR](https://arxiv.org/list/cs.AR/pastweek?show=2000) 20 项、[cs.PL](https://arxiv.org/list/cs.PL/pastweek?show=2000) 8 项、[cs.OS](https://arxiv.org/list/cs.OS/pastweek?show=2000) 9 项、[cs.PF](https://arxiv.org/list/cs.PF/pastweek?show=2000) 5 项、[cs.IR](https://arxiv.org/list/cs.IR/pastweek?show=2000) 13 项、[cs.MA](https://arxiv.org/list/cs.MA/pastweek?show=2000) 18 项。对上述入口仅按各自相关切片标题发现：CL/LG 模型训练、架构/长上下文/稀疏与推理，DC/AR/PL/OS/PF LLM Runtime/Kernel/并行，AI/IR/MA Agent/RAG/记忆与工具，CV/RO world model/生成式模型/VLA；不把所有 n 个原始条目视作候选或逐项待读，重复移除。新命名机制的有界补读包括 `Cap-and-Track`（serving capacity）、`MoE-Context`（长上下文过滤）、` SCAFFOLD`（Agent skill 证据交接）、`PhysResponse`（受控干预评价）；这些要读完整题摘后才可记准入。不将题名扫描作安全或兼容性证据。

### 两批完整题摘已读（B2/B3）

下表每行原始 title/abstract/history 已读；登记列来源为 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.23835)模式 `10.48550/arXiv.<id>`，逐条实查唯一 v1 相同身份、client=arxiv.content、state=findable、version=1。提交都位于同一公告窗口（Tue 14:00–Wed 14:00 EST），取 11-19 09:00 +08 下界，表中上界全在同一 BJT 日期。没有据此断言全球最早日期，任何前公开线索另核。表是阶段筛选账，未核证据的不得计作完整审阅。

| exact-v1 | v1 submission（非公开日） | DOI registered（非实际公告时刻） | 评分与可检增量 |
| --- | --- | --- | --- |
| [24301v1](https://arxiv.org/abs/2611.24301v1) | Wed, 18 Nov 2026 12:11:43 UTC | 2026-11-19T05:23:06.000Z | 6：LoopCache；置信更新/循环长前缀读取/正确循环重算分责 |
| [24071v1](https://arxiv.org/abs/2611.24071v1) | Wed, 18 Nov 2026 09:03:03 UTC | 2026-11-19T05:17:18.000Z | 6：保留上下文归因；相关性反驳只按位置衰减，热/冷成本及定价替代 |
| [23835v1](https://arxiv.org/abs/2611.23835v1) | Wed, 18 Nov 2026 04:40:10 UTC | 2026-11-19T05:11:22.000Z | 6：NarrowSpec；独立 residual width 与线性输出适配器合并 |
| [23558v1](https://arxiv.org/abs/2611.23558v1) | Tue, 17 Nov 2026 22:07:16 UTC | 2026-11-19T05:04:26.000Z | 7：Duru；根任务相对理想 PS 的 slowdown 驱动路由与运行时，容量看绝对 slowdown |
| [23512v1](https://arxiv.org/abs/2611.23512v1) | Tue, 17 Nov 2026 21:04:38 UTC | 2026-11-19T05:03:18.000Z | 6：DexAttention；GPU 粗粒度规划与 persistent kernel 细依赖拆开 |
| [24119v1](https://arxiv.org/abs/2611.24119v1) | Wed, 18 Nov 2026 09:36:28 UTC | 2026-11-19T05:18:31.000Z | 6：eFAIR；按 entitlement 与独占 throughput 归一后联动电力/派发/DVFS |
| [24085v1](https://arxiv.org/abs/2611.24085v1) | Wed, 18 Nov 2026 09:11:43 UTC | 2026-11-19T05:17:40.000Z | 6：LEDGE；异构事件图含非均匀 TP/PP 与链路共享竞争 |
| [23848v1](https://arxiv.org/abs/2611.23848v1) | Wed, 18 Nov 2026 04:52:50 UTC | 2026-11-19T05:11:42.000Z | 6：KIWI；设备发起，CPU 可编程 transport 代理，不把 CPU 作为黑盒回退 |
| [23878v1](https://arxiv.org/abs/2611.23878v1) | Wed, 18 Nov 2026 05:30:36 UTC | 2026-11-19T05:12:27.000Z | 6：HETEROVLM；静态数据流 + 可抢占工作单位和 DDR 状态 |
| [24458v1](https://arxiv.org/abs/2611.24458v1) | Wed, 18 Nov 2026 14:02:39 UTC | 2026-11-19T05:27:04.000Z | 6：GPCPlace；SM 隔离仍有 GPC→L2 port 干扰，packing/spreading 各有反侧 |
| [24269v1](https://arxiv.org/abs/2611.24269v1) | Wed, 18 Nov 2026 11:49:54 UTC | 2026-11-19T05:22:18.000Z | 5：CoEvoBench；编译通过并不检验接口语义迁移，按 build-compatible 分层 |
| [24924v1](https://arxiv.org/abs/2611.24924v1) | Wed, 18 Nov 2026 18:52:13 UTC | 2026-11-19T05:38:55.000Z | 6：AHE-Beta；用户回合要求转成 issue，明确验证后决定合并 |
| [24788v1](https://arxiv.org/abs/2611.24788v1) | Wed, 18 Nov 2026 17:35:47 UTC | 2026-11-19T05:35:29.000Z | 5 待核：IPS；池内验证/资源门与最终干净重建；直接 Agent 相关性待独核 |
| [24422v1](https://arxiv.org/abs/2611.24422v1) | Wed, 18 Nov 2026 13:43:16 UTC | 2026-11-19T05:26:10.000Z | 5：RAA；保留/检索后根据相关性调整记忆感知分辨率 |
| [23751v1](https://arxiv.org/abs/2611.23751v1) | Wed, 18 Nov 2026 03:05:41 UTC | 2026-11-19T05:09:17.000Z | 6：AnyS1；可枚举决策共享小模型与校准拒绝，不同 workflow 无须各自 hook |

### Q4 语义匹配批次（B4，先完整题摘）

23 份精确 v1 的 title/abstract/history 实读；相同 DataCite 校验，时间均在 Tue–Wed cutoff 内（24940 为 18:59:38 UTC，仍早于 19:00）；表中 DOI 上界全部在北京时间 11-19。各行目前是准入或待消歧判断，**不是证据层结论**。未触发逐篇读所有视觉/机器人论文；Q4 的 2611.23953 为暂缓的细胞周期研究，2611.24244 是特定无线覆盖 UAV 任务；不纳入本项目的模型系统贡献审阅。身份 2611.23714 明确涉及针对现实具身模型的攻击，不处理攻击开发、复现或执行细节，不作正面证据。

| exact-v1 | v1 submission（非公开日） | DOI registered（非实际公告时刻） | 拟准入点 |
| --- | --- | --- | --- |
| [2611.24940v1](https://arxiv.org/abs/2611.24940v1) | Wed, 18 Nov 2026 18:59:38 UTC | 2026-11-19T05:39:19.000Z | 6：在原 VLM 视觉 token 空间联合未来/动作；避免像素生成或外部编码解耦 |
| [2611.24925v1](https://arxiv.org/abs/2611.24925v1) | Wed, 18 Nov 2026 18:52:28 UTC | 2026-11-19T05:38:56.000Z | 6：用相机级几何渲染的预期躯体运动隔离环境动力学；独核收窄到所测 embodiments 而非跨系统层级 |
| [2611.24840v1](https://arxiv.org/abs/2611.24840v1) | Wed, 18 Nov 2026 18:06:20 UTC | 2026-11-19T05:36:47.000Z | 7：固定 action intervention + 无 action 对照检查 mIoU 与条件依赖的差别 |
| [2611.24836v1](https://arxiv.org/abs/2611.24836v1) | Wed, 18 Nov 2026 18:03:14 UTC | 2026-11-19T05:36:41.000Z | 6：人类无 action 标签→latent dynamics，机器人 decoder 单独落地 |
| [2611.24778v1](https://arxiv.org/abs/2611.24778v1) | Wed, 18 Nov 2026 17:24:00 UTC | 2026-11-19T05:35:14.000Z | 8：同扰动下反事实不可从事实预测独识别；短时局部机制与反例 |
| [2611.24731v1](https://arxiv.org/abs/2611.24731v1) | Wed, 18 Nov 2026 16:47:46 UTC | 2026-11-19T05:34:02.000Z | 6：用一致评价把手部条件控制与物体状态持续性分开 |
| [2611.24512v1](https://arxiv.org/abs/2611.24512v1) | Wed, 18 Nov 2026 14:34:06 UTC | 2026-11-19T05:28:27.000Z | 8：独立 siblings 采样修正单未来奖励的频率失真，限定结果单元 |
| [2611.24479v1](https://arxiv.org/abs/2611.24479v1) | Wed, 18 Nov 2026 14:17:16 UTC | 2026-11-19T05:27:36.000Z | 6：单 query 选 clusters 与倒排 dense tasks，沿用上一步参考 offset |
| [2611.24470v1](https://arxiv.org/abs/2611.24470v1) | Wed, 18 Nov 2026 14:08:01 UTC | 2026-11-19T05:27:23.000Z | 5：CEM 搜索只据当前规划轨迹的相对信号择续算；seed 与漏掉成功反侧 |
| [2611.24457v1](https://arxiv.org/abs/2611.24457v1) | Wed, 18 Nov 2026 14:02:31 UTC | 2026-11-19T05:27:03.000Z | 5：motion 多假设与刚性 sub-voxel shape 分工，减轻重复体素投影变形 |
| [2611.24408v1](https://arxiv.org/abs/2611.24408v1) | Wed, 18 Nov 2026 13:37:51 UTC | 2026-11-19T05:25:49.000Z | 7：固定后续待评运动的场景/动作参考，防从被评结果拟合并消去错误 |
| [2611.24360v1](https://arxiv.org/abs/2611.24360v1) | Wed, 18 Nov 2026 12:54:16 UTC | 2026-11-19T05:24:35.000Z | 6：以手臂运动学和静态世界分开恢复相机及底座参考系 |
| [2611.24256v1](https://arxiv.org/abs/2611.24256v1) | Wed, 18 Nov 2026 11:32:53 UTC | 2026-11-19T05:21:57.000Z | 6：保持规则 GPU blocks 的重分组，按 anchor query 校准压缩块注意质量 |
| [2611.24229v1](https://arxiv.org/abs/2611.24229v1) | Wed, 18 Nov 2026 11:05:38 UTC | 2026-11-19T05:21:17.000Z | 6：局部共享 rollout probes，用补 probe 处理支持域之外的候选 |
| [2611.24222v1](https://arxiv.org/abs/2611.24222v1) | Wed, 18 Nov 2026 10:58:48 UTC | 2026-11-19T05:21:06.000Z | 7：训练指导项目标偏置的反证，受限 OT 校正令真实目标不受额外推力 |
| [2611.24193v1](https://arxiv.org/abs/2611.24193v1) | Wed, 18 Nov 2026 10:29:16 UTC | 2026-11-19T05:20:22.000Z | 7：持久 revision state 与生成提案分离，对固定视点/提交区域给工程界 |
| [2611.24187v1](https://arxiv.org/abs/2611.24187v1) | Wed, 18 Nov 2026 10:26:26 UTC | 2026-11-19T05:20:13.000Z | 5：有离散预算约束的多步观测选择与精确符号检查 |
| [2611.24171v1](https://arxiv.org/abs/2611.24171v1) | Wed, 18 Nov 2026 10:14:22 UTC | 2026-11-19T05:19:49.000Z | 6：从可行候选为空转向外部修正，保独立模拟筛选 |
| [2611.24074v1](https://arxiv.org/abs/2611.24074v1) | Wed, 18 Nov 2026 09:03:59 UTC | 2026-11-19T05:17:23.000Z | 6：固定控制器改变实际动作语义，在模拟完成动作而非参考轨迹上监督 |
| [2611.24062v1](https://arxiv.org/abs/2611.24062v1) | Wed, 18 Nov 2026 08:55:54 UTC | 2026-11-19T05:17:05.000Z | 7：语言只条件化选择，固定观测与动作下动力学保持不变 |
| [2611.23843v1](https://arxiv.org/abs/2611.23843v1) | Wed, 18 Nov 2026 04:49:41 UTC | 2026-11-19T05:11:34.000Z | 排除：§3 定点核后仍是空间标签监督的 primitive 进度阈值、检查语言形式与保历史重规划组合；[Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)已分责阶段阈值、进度与物理验收，本稿未交新决策约束 |
| [2611.23685v1](https://arxiv.org/abs/2611.23685v1) | Wed, 18 Nov 2026 01:17:45 UTC | 2026-11-19T05:07:38.000Z | 7：潜空间/动作分格的同格冲突下界，拒绝无危险与拒绝安全分账 |
| [2611.23620v1](https://arxiv.org/abs/2611.23620v1) | Tue, 17 Nov 2026 23:23:42 UTC | 2026-11-19T05:05:59.000Z | 7：将模型预测残差投影到可解释的动作偏移方向，检验和校准分责 |

补充 Qwen 目录实际回读：公开 [en-US](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)/[zh-CN](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN) JSON 的 `data.articles` 各有 41 份带 `extra.date`，两者本月唯一分别为同一 Qwen4-Max 英中稿 `6343e379-cf85-4bc9-b13c-98350d483a75` / `027343c9-325f-4a59-9815-02dbe6147014`，均 2026-11-16T10:00:00+08:00；该目录不报告窗内项，GitHub prerelease 另计。

### B5：四组主题与当窗官方标题补检的最后具名批

每项实际读完整 exact-v1 题摘及提交时间、核同 DOI 由 `arxiv.content` v1 登记且 `findable`。同一 11-19 公告时间下界与注册上界裁在同一北京时间自然日。SCR/PQRS 等不因多目录重复计；Meta 作者的 Cap-and-Track 采用同一 arXiv 原件，MSL/FAIR 目录缺口不代替原件。

| exact-v1 | v1 submission UTC（11-17/18） | DOI registered UTC（11-19） | 判断 |
| --- | --- | --- | --- |
| [2611.24891v1](https://arxiv.org/abs/2611.24891v1) | 18 18:34:10 | 05:38:05 | 8：就地容量拒绝/持久队列间的双闭环，保严格优先级牺牲 |
| [2611.24379v1](https://arxiv.org/abs/2611.24379v1) | 18 13:08:14 | 05:25:04 | 5：固定单 cache mask/可召回与选块、常驻存储分账 |
| [2611.23990v1](https://arxiv.org/abs/2611.23990v1) | 18 07:33:15 | 05:15:17 | 排除：精确 PDF §IV 核证据适用与权限区别、三态与方向性，要求相关前提完整但没给可执行规则或强基线实证；不将建议框架当新增运行合同 |
| [2611.24419v1](https://arxiv.org/abs/2611.24419v1) | 18 13:42:16 | 05:26:05 | 6：受控参数反演和独立成对事件切换，不是联合物理辨识 |
| [2611.24000v1](https://arxiv.org/abs/2611.24000v1) | 18 07:48:46 | 05:15:32 | 6：表示有 role 不等 key decision 被约束，研究 signed aggregation |
| [2611.23601v1](https://arxiv.org/abs/2611.23601v1) | 17 22:55:12 | 05:05:31 | 6：时间切片与可靠文本先验/验证行为可分解 |
| [2611.23673v1](https://arxiv.org/abs/2611.23673v1) | 18 00:56:10 | 05:07:20 | 5：成功顾问轨迹仅作同任务的训练视图，独立重新执行；只审安全通用切片 |
| [2611.23570v1](https://arxiv.org/abs/2611.23570v1) | 17 22:16:11 | 05:04:44 | 7：发前省略的解析答案风险和净时延分账 |
| [2611.23509v1](https://arxiv.org/abs/2611.23509v1) | 17 21:01:08 | 05:03:14 | 6：保父代实际执行样例用于组合，而非只看聚合 fitness |
| [2611.23483v1](https://arxiv.org/abs/2611.23483v1) | 17 20:34:56 | 05:02:34 | 6：猜证据视野再核，别把已猜答案直接当验证 |
| [2611.23388v1](https://arxiv.org/abs/2611.23388v1) | 17 19:00:09 | 05:00:11 | 7：量化排序代理与参考隔离，长生成的独立对照 |
| [2611.24697v1](https://arxiv.org/abs/2611.24697v1) | 18 16:25:14 | 05:33:11 | 6：任务可解区域前后的两个 credit 与逆向/在线 curriculum |
| [2611.23564v1](https://arxiv.org/abs/2611.23564v1) | 17 22:12:54 | 05:04:35 | 6：跨步骤保留 latent 状态供后续证据修正，不只传概率 |
| [2611.24380v1](https://arxiv.org/abs/2611.24380v1) | 18 13:09:28 | 05:25:05 | 6：同一 DiT 不同时点按兼容梯度改 teacher 监督层 |
| [2611.24076v1](https://arxiv.org/abs/2611.24076v1) | 18 09:05:36 | 05:17:26 | 6：两项任务中 connector 前后分别定位与闭环选中/完成检验 |
| [2611.23961v1](https://arxiv.org/abs/2611.23961v1) | 18 06:51:53 | 05:14:32 | 6：视觉与力在同 3D 基座坐标定义输入，验证局部接触任务 |
| [2611.23926v1](https://arxiv.org/abs/2611.23926v1) | 18 06:17:14 | 05:13:39 | 排除：phase-conditioned target、进度检查/回滚/重观察在 Ch26 已具分责，未见新验收或执行边界 |
| [2611.24849v1](https://arxiv.org/abs/2611.24849v1) | 18 18:09:16 | 05:37:01 | 6：按检索主题一次生成可读程序，与 NIST 审阅、逐文 LLM 比较 |

窄覆盖停止：四组主题查询均首屏完整；官方补检止于各目标日下一日期标题且只扩上述主题和近邻。B4/B5 具名的误导性方法、旧正式发布、等级变更及各类范围外项按原因留证；其余低相关标题和纯普通版本不读正文，不以此声称该学科或整个来源无遗漏。发现证据恢复的 [2611.24193v1](https://arxiv.org/abs/2611.24193v1) 官方 HTML 只到 §2，web PDF 限 21 MB、终端 PDF 超时；[官方精确 TeX 源档](https://arxiv.org/src/2611.24193v1)已成功实读 §3 方法、§4 实验、§5 限制、运行时附录，需要的证据已恢复，非终态外部缺口。候选与 Books 审阅仍见报告与独核账本，不因扫描止步而提前宣告完成。
