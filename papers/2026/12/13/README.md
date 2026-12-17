# Daily Research — 2026-12-13

**规范：** V3
**窗口：** 2026-12-12 ～ 2026-12-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-13T10:43:00+08:00

## 1. 结论

本窗确认 6 个发布家族，5 项因具体 API、兼容性或运行合同变化定点深入，1 项标准审阅。Astra 的新 API 把一次模型推理预算扩展到多个工具往返，但模型预算、工具权限和外部动作是否完成是三件事；同一模型名进入不同云 provider 的 Codex 目录也不等于能力相同。Claude Code 改变遥测和本地执行边界，Qwen Code 把制品归属落到具体 turn，DeepSeek Harness 移动了共享进程的释放责任，Kimi Desktop 预发行抑制重复上传。2 项已有覆盖、4 项仅报告，无 Books 改动。只采用精确原厂约定，不引用未绑定部署条件的分数或性能。

## 2. 来源覆盖

北京时间 12-12 对应 UTC `[2026-12-11T16:00:00Z, 2026-12-12T16:00:00Z)`。未查每周来源，不从网站更新时间、Git commit 或 arXiv 提交日反推出版日。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)定位 Astra 发布；RSS `12-11T19:00:00Z` 落窗。另核 [Codex 原厂发行](https://developers.openai.com/codex/changelog)与相邻 GitHub release。 | 已检查 | API、CLI 与原厂未披露的底层机制分开；不把产品分数当独立结果。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)从本月 10 日至 9 日；[Apps RSS](https://claude.com/changelog/rss.xml)从状态度量 `12-11 16:26Z` 到 Dispatch `12:00Z`；平台更新邻界在窗前。检查 Claude Code .346→.345。 | 已检查 | Apps 状态度量的同一原文已有评审，不重复入表，时间来源差异见 §5。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml)最近 Dec11 14:59Z 在窗前；[Google Blog RSS](https://blog.google/rss/)窗内两件为 [Nano Banana 应用回顾](https://blog.google/products-and-platforms/products/gemini/nano-banana-trends-2026/)与医疗回顾，均无系统增量；[Research Blog 年页](https://research.google/blog/2026/)从 12-11 至 12-08。 | 受阻 | [Pubs](https://research.google/pubs/)与 DeepMind 精选出版不提供可核日序；只有本窗带日具名原件或实际目录补齐后重开。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)可见 9 条从 PSIVal 12-11 至 Ember 12-08/11-09，前者已在前一日报处理；[FAIR Publications](https://ai.meta.com/research/publications/)未恢复有效编年。 | 受阻 | 当前精选不是全部日级研究；保留 FAIR 的目录缺口。 |
| SRC-QWEN | [Research](https://qwen.ai/research)与[目录 API](https://qwen.ai/api/v2/article/retrieval?key=research.research-list)未返回研究实体；[模型发布说明](https://docs.qwencloud.com/changelog/models)上沿 12-09；[Qwen Code](https://github.com/QwenLM/qwen-code/releases)核人员可取得的同族 CLI/Desktop/SDK。 | 受阻 | 代码族已独立采证；模型研究目录空响应不是零。 |
| SRC-DEEPSEEK | [News](https://deepseek.com/en/news/)及[官方 API 变更](https://api-docs.deepseek.com/updates/)最新变更 11-13；[Harness Releases](https://github.com/deepseek-ai/deepseek-harness/releases)从 rc.1 至窗前 alpha.1，按精确 compare 取差额。 | 已检查 | 仅发布和原件证明的范围，未验安装运行。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)上沿 2025-11-07，[研究 Blog](https://www.kimi.com/en/blog/)从 10-24 至 07-31；[Kimi Code 官方 API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=30)核实际发布时钟并定位相邻 canary；kimi-cli 最新 09-22。 | 已检查 | 只确认确版发布资产，不以 tag 或手工 CDN 提示认稳定部署。 |
| SRC-TENCENT-HUNYUAN | 依[既有暂停](../_sources/daily-20261204/DISCOVERY.md)不访原目录或替代入口。 | 受阻 | 解除后只恢复当日官方「全部」与必要原件，不作零命中断言。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)从 11-22 GLM-5.4 至 08-26；[官方发布](https://docs.z.ai/release-notes/new-released)上沿 08-26；[ZCode](https://github.com/zai-org/ZCode/releases) v4.0.0 为 11-23。 | 已检查 | 所见未达窗内，不用普通提交扩大。 |
| SRC-BYTEDANCE-SEED | [官方论文与博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)从 2026 倒序 cursor 0 查 US/CN 两语言论文与博客：US 论文见 19/139，11-14→09-28；US/CN 博客 15/22、13/28，均从 11-30 向前跨窗；VeOmni 上沿 v0.1.15 12-09。 | 受阻 | CN 论文有总数 139 与下一 cursor 20，却无正文数组；需要当日列表实体或具名确版，不能判空。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)上沿 11-11 Flash Preview→11-09 Evolve；[ERNIE 发行](https://github.com/PaddlePaddle/ERNIE/releases)只有 2025-06-30 ERNIE 4.5。 | 已检查 | 所见无新机制发布。 |
| SRC-XIAOMI-MIMO | [研究入口](https://mimo.xiaomi.com/)可见论文至 06-29 MOPD，博客 V2.6、重复工具、Code；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)最新 v0.1.18 11-27 至 11-13，官方域日期定查未找窗内原件。 | 受阻 | 可见具名版本已查，无编年博客不保证完整；需当日作者材料或可枚举日级目录。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)从 MFlashKV 12-07 至 12-05/04，[Agent Blog](https://agent.minimax.io/docs/techblog)11-05→10-29，[Code](https://github.com/MiniMax-AI/minimax-code/releases) 0.8.5 12-07 → 10-31；OpenAgentCore、CLI 最近可见均早于窗口。 | 已检查 | 不把站点置顶和普通提交当本窗更新。 |
| SRC-ARXIV | [官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)、[CL](https://arxiv.org/list/cs.CL/new)、[LG](https://arxiv.org/list/cs.LG/new)、[DC](https://arxiv.org/list/cs.DC/new)与 [AI](https://arxiv.org/list/cs.AI/new)原榜及 recent，近端可辨批次为 12-11；对 12 个主题分类 RSS 做窄查，刷新时间不当公告时钟。正样本 [2612.15599](https://api.datacite.org/dois/10.48550/arXiv.2612.15599)及 [2612.15546](https://api.datacite.org/dois/10.48550/arXiv.2612.15546)在周五已登记。 | 已检查 | 无本窗常规公告证据；RSS 陈列的已列稿和可能异常事件分开，不断言其它渠道或应急事件为零。 |
| SRC-LLAMA-CPP | [官方发布前 15 条](https://api.github.com/repos/ggml-org/llama.cpp/releases?per_page=15)最高新 b13171 为 `12-11T06:49:18Z`，在窗外；正式稳定版本 v1.1.1 更早。 | 已检查 | 只查具名发布入口，不扩至一般 PR。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-6.3 Astra 发布](https://openai.com/index/introducing-gpt-6-3-astra/) | 2026-12-12 | 将固定推理力度与围绕一次任务跨工具调用的时间预算分开，另外明确视频引用如何按需取证；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 连续时间状态](../../../../books/part-07-agent/81-workflow.md#continuous-time-agent-需要可中断可恢复的-workflow-state) 与 [Ch23 长视频读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频的按需读取与跨区域比较)。 |
| [Codex CLI 0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3) | 2026-12-12 | 同一模型名称的目录与可选择的请求模式由 provider 分别约束，不能移植默认模型的能力集合；2+2+1=5 | 深入完成 | 仅报告：`PLATFORM-GATEWAY` [Ch62 模型身份](../../../../books/part-06-ai-infrastructure/62-gateway.md#认证授权与模型身份)已有分层设计，本次限制是发行事实。 |
| [Claude Code v2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346) | 2026-12-12 | 明确诊断可见数据、失败信号与 Linux 本地辅助进程的来源，改变公开运行合同；2+2+1=5 | 深入完成 | 已有覆盖：`PLATFORM-TRACE` [Ch69 安全与成本](../../../../books/part-06-ai-infrastructure/69-trace.md#安全与成本)已经把敏感数据与运行遥测分开；另见 Ch72/81，未改书。 |
| [Qwen Code v0.29.10](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.10) | 2026-12-12 | 同一 session artifact 可归属多个 turn，以 revision 和保留的 attribution 区分引用、内容变化与操作的事件；2+2+2=6 | 深入完成 | 仅报告：`AGENT-PLATFORM` [Ch84 Observability 与 Replay](../../../../books/part-07-agent/84-agent-platform.md#observability-与-replay)已有制品、生产者与效果分责，留确版执行分支。 |
| [DeepSeek Harness dsh-v0.3.0-rc.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.1) | 2026-12-12 | Windows 共享 helper 不能由任意一个 Host 离开触发销毁；最后一个有效持有者退出才结束共享进程；2+2+2=6 | 深入完成 | 仅报告：`AGENT-PLATFORM` [Ch84 Resume](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint)已有 owner/实例代次与释放范围，本次是受限本地实现。 |
| [Kimi Desktop canary 2c23a7c](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1-canary.20261212062741-2c23a7c) | 2026-12-12 | 上传失败并进入替代路径时，不能在每次 Prompt 增长后把历史图像重新当作首次上传；2+2+2=6 | 标准完成 | 仅报告：Ch75 的有限工程证据，现有回退/输入预算逻辑不变。 |

## 4. 证据与知识整合

### [GPT-6.3 Astra 发布](https://openai.com/index/introducing-gpt-6-3-astra/)

[官方 RSS](https://openai.com/news/rss.xml)的 `2026-12-11T19:00:00Z` 为北京 12-12；同链日期级系统卡不独立计一次首发。此次深入针对 API 的新控制语义。[Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline)是 Responses API 的 beta：固定力度与该模式互斥，文档只列一种 24 小时参数，排队和工具等待要算入期限，已经开始的步骤可能越过截止，不能把这项期限当强制停止的物理上界。继续、工具回执及压缩不默认刷新期限；新 turn 或明确配置更新有不同语义。到期状态不证明业务完成或未发生副作用，也不替应用续授权、结算真实回执、恢复 checkpoint。Ch81 已用可取消状态与持久化执行区分这些责任；本次保留产品口径，不增加通用规则。

同版[模型文档](https://developers.openai.com/api/docs/models/gpt-6.3-astra)分别列音频输入和 [Video understanding 工具](https://developers.openai.com/api/docs/guides/tools-video-understanding)：视频引用后可以请求局部时间段及帧率，服务端代读或由调用方供给片段。可读取文件不等视听全时域已进入模型，也不能用少量示例保证短事件召回、净成本或线上吞吐。Ch23 已区分时间窗、采样密度、模态与实际读回证据。不采用发布页的无匹配配置性能比较，不传播安全评测中的操作性内容，没运行实测。

### [Codex CLI 0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3)

[官方 REST release](https://api.github.com/repos/openai/codex/releases/tags/rust-v0.177.3) `published_at=2026-12-11T23:26:08Z` 为北京 12-12；[同一发行族 0.177.4](https://api.github.com/repos/openai/codex/releases/tags/rust-v0.177.4) `2026-12-12T21:59:07Z` 在下一北京日，不借它补今天。change [#67276](https://github.com/openai/codex/pull/67276)分开 bundled catalog 默认选中与 Bedrock、Vertex AI 的可选能力：在两个云 provider 目录不提供 Persistent 选项，Vertex AI 不提供 Fast 选项；原始目录的音频能力不能自动转授到两个云目录。只证明 CLI 精确发行的 catalog/配置行为，不保证区域账户可用、API 后端支持或策略控制已实际运行。以发布合同变化为限定深入理由；Ch62 已要求按 provider、能力和部署身份决定准入，不改书。

### [Claude Code v2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)

[官方 release API](https://api.github.com/repos/anthropics/claude-code/releases/tags/v2.1.346) `2026-12-11T19:54:56Z` 为北京 12-12，并非 [npm stable channel](https://registry.npmjs.org/-/package/@anthropic-ai%2fclaude-code/dist-tags) 当时指向的版本。精确 [tag CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/v2.1.346/CHANGELOG.md)区分默认关闭的终端／SDK 自定义系统提示词采集、失败 span 状态／错误类型，以及 Linux 辅助程序走系统版本的默认路径；按发行约定，打印模式下生成不了技能或自定义命令提示也会返回失败退出码。这些都是诊断 schema、本地可信来源和终态消费的版本边界，不证明采集字段在所有客户端一致或隔离有效。Ch69 已要求敏感内容非默认、trace schema 翻译与独立审计；Ch72/81 已分开执行身份、运行意图与实际结果。不把产品选项写成长期通则，未实跑。

### [Qwen Code v0.29.10](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.10)

[发行 API](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.29.10) `2026-12-12T05:17:57Z` 为北京 12-12；同日 Desktop/TS SDK 分发是同一发布族，不将其他旧 PR 当当窗首次公开。对外查阅契约变化由 [#19872 原 PR](https://github.com/QwenLM/qwen-code/pull/19872)定位：制品保留最新 `turnId`、单调 revision 和当前版本有限的 attribution；相同内容由后续轮次登记只是同 revision 的引用，不获得历史文件内容。入站证据确定生产者，SSE 的事件操作轮次不是该制品最新归属。REST、ACP RPC 和 TS SDK 可按保留轮过滤，但管理端和 WebShell 未在所核范围。作者报告的是定向测试，不证明所有运行入口或恢复行为。Ch84 已区分证据 replay、制品身份与重新执行，不重复扩写。

### [DeepSeek Harness dsh-v0.3.0-rc.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.1)

[发行 API](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases/tags/dsh-v0.3.0-rc.1) `2026-12-12T12:06:13Z` 为北京 12-12。该 RC 的发布说明包含早期更改，[alpha.1 到 rc.1 的精确 compare](https://github.com/deepseek-ai/deepseek-harness/compare/dsh-v0.3.0-alpha.1...dsh-v0.3.0-rc.1)才限定本次可用差额。Windows 共享 helper 可在 Host 退出后继续占用旧安装目录；[确切改动](https://github.com/deepseek-ai/deepseek-harness/commit/75dacaaed4d1feb8d514718b48e44ff0e1c0039f)把清理从安装器的临时判断移到系统托管的共享生命周期，最后一个有效持有者退出才由内核结束该 helper，原生 Windows 与 WSL 的持有路径不同。原作者文档中的最终安装升级手测表仍未运行，不能说现场升级或其它平台已验证。只收约束与生命周期差额，不把候选版或撤下的实验 UI 按正式稳定能力写入 Books。

### [Kimi Desktop canary 2c23a7c](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1-canary.20261212062741-2c23a7c)

GitHub `published_at=2026-12-12T06:47:29Z`，同次有确切平台资产。相对前一 Desktop canary 的[固定比较](https://api.github.com/repos/MoonshotAI/kimi-code/compare/482a458...2c23a7c)确含 [#6289](https://github.com/MoonshotAI/kimi-code/pull/6289)，但 PR 的公开合并本身在上一北京日；本窗只计预发行制品的新增可用性。首次修订并非引入新缓存，而是扩大已有的按图像及端点/账户身份记录失败分支，排除中止及认证错误。减少的是历史图像再次尝试向上传端点提交，不是 inline 传输开销；局部 marker 不作跨会话、重启或正确区分暂态失效的保证。作者用重复图像和仿真错误展示差异，并非等生产负载吞吐、视频或 CDN 交付验证。Ch75 已要求单独验回退状态、保留预算和真实输入，不另写书。

## 5. 缺口与下一步

- 合并 Daily 原始覆盖与独立回执。前一已验收日的 [Claude 应用状态度量](../12/README.md)已使用同一官方原文；本次重取 Apps RSS 给 `12-11T16:26:48Z`（北京 12-12），与既有日期级标签口径有差异。不重复计为今日候选、不擅改既有记录；仅在可区分正文/CMS 更新与确切首公开的原件到达时定点重开归属。
- 本窗终态保留项：Google Research/DeepMind、Meta FAIR、Qwen、MiMo 的日级目录及 Seed 中文论文缺实体均按 §2 隔离；取得本日可枚举官方列表、页面实际响应或具有本窗日期的具名原件再定点重开。混元仅在解除暂停后恢复当日「全部」和必要正文。外部缺档、日频抽检与具名归属不确定均不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：独立智能体 `d1213_announce`；`d1213_trigger` 对 Astra / Codex 原件及 Ch81 / Ch23 / Ch62 另作非作者复核。

结论：通过

独立分别核六个发行家族的当窗时钟、准确版本和证据边界：Astra 的实际 deadline 与外部生命周期、Codex 的发布分支而非仅 main、Claude Code 的 npm stable 指向、Qwen 的 turn 元数据与历史内容、DeepSeek 未运行的升级矩阵及 Kimi 的实际安装包与前置 PR 分开。各项只采用本窗证据能够支持的运行约定或有界机制，未复现实验。分层核收件与排除：12 arXiv 分类 RSS 中两类有条目、十类不含条目、AI 通道间有访问差异；已对两个可见非空集与窗前原榜按 ID 比较，时间刷新未产生新公告。覆盖与筛选作者另核各机构目录停止线，区分应用回顾、重复状态披露、旧版本发行与必要的目录缺口；终态保留项不据此算已覆盖。V3 结构校验与窗口回归另行执行，不代语义检查。
