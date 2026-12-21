# Daily Research — 2026-12-20

**规范：** V3
**窗口：** 2026-12-19 ～ 2026-12-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-20T10:57:28+08:00

## 1. 结论

模型和运行器的版本切换，本质上是接口与状态边界的变更。Gemini Helium 的默认多模态取证路径随请求模式而变；Claude Code 的远端技能可用性不等于工具调用已授权；OpenAgentCore 的新默认引擎不替已有会话换引擎，退役也不删除历史记录。没有把这些确版事实当成新模型架构或普遍性能结论。

6 个材料家族：1 项按 5 分标准审阅，5 项因运行正确性、权限或重要修订定点深入。其中 3 项已有内容承载，3 项仅报告，Books 无新增。本窗没有常规 arXiv 公告；机构目录保留项见 §5，不用于无遗漏判断。

## 2. 来源覆盖

只处理北京时间 12-19。精确事件证据如有 UTC 时间，边界为 `[12-18 16:00Z, 12-19 16:00Z)`；没有按抓取时刻或页面部署时间移归属。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[新闻 RSS](https://openai.com/news/rss.xml)近端至 12-18 11:30Z 的人工监督研究；[Codex 发行](https://github.com/openai/codex/releases)与 npm 核两侧边界，alpha.7／.8 落窗。 | 已检查 | 日报 12-19 已处理前窗监督研究，未重计。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)最近两项 12-17→12-15；[News 全部条目](https://www.anthropic.com/news)12-18→12-17，[Claude Code](https://github.com/anthropics/claude-code/releases)与 npm 核确版。.353 落窗；[研发保护政策](https://www.anthropic.com/news/expanding-safeguards-ai-research)的发布与后改分别在前、后窗。 | 已检查 | 不把政策当实现或安全效果。 |
| SRC-GOOGLE-AI | [Google Research RSS](https://research.google/blog/rss/)本窗至 12-18 22:05Z、19:40Z、16:53:57Z，[12 月目录](https://research.google/blog/2026/12/)核相邻项；Helium 公告与 API 查证；[DeepMind Publications](https://deepmind.google/research/publications/)有日期的第一页首项至 12-04；[Google Pubs](https://research.google/pubs/)只有年份筛选。 | 受阻 | 新闻和 DeepMind 当期的可见出版目录已核；Google Research 年份列表没有可验证的本窗编年停点。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)12-18 Glimmer→12-17 Voice→12-16 Video；[FAIR 发表目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)近端 Corpus→11-12；[muse-inference](https://github.com/meta-models/muse-inference/releases)和 PyPI 核 RC4→RC7。 | 已检查 | Glimmer 公告属前窗，RC5/6 是本窗有差额的同族工件。 |
| SRC-QWEN | [Research](https://qwen.ai/research)动态清单不可读；页面声明的[英文 RSS](https://qwen.ai/research/rss)和[中文 RSS](https://qwen.ai/research/rss?language=zh-CN)各 30 项、近期日期一致，最新 Qwen-SVG 12-09T16Z→11-16 Qwen4-Max；[Qwen Code](https://github.com/QwenLM/qwen-code/releases)相邻 CLI／SDK／Desktop 批次从 12-19 22:01Z 起在窗后。 | 已检查 | 按官方日序 RSS 与具名工件切片收口，未把动态接口空响应当零命中。 |
| SRC-DEEPSEEK | [Research News](https://www.deepseek.com/en/news/)顶部 06-24→02-25；[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)至 12-14，核 [DeepEP](https://github.com/deepseek-ai/DeepEP/releases)及 [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM/releases)的具名 release。 | 已检查 | 所查日频切片无本窗实质发布。 |
| SRC-MOONSHOT | [Kimi Research](https://www.kimi.com/en/blog/)10-24→07-16、[平台博客](https://platform.kimi.com/blog)2025-11-07、[新项目列表](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=desc&per_page=6)首项 11-09；[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)分发记录核最近 Desktop canary 首发。 | 已检查 | 本窗 GitHub 工件可核，未将构建时间当公开时间或声称 CDN 已分发。 |
| SRC-TENCENT-HUNYUAN | [继承已授权暂停](../_sources/daily-20261204/DISCOVERY.md)；本次无请求。 | 受阻 | 仅在用户解除暂停后补实际缺窗。 |
| SRC-ZAI | [研究列表](https://www.zhipuai.cn/zh/research/)首段 11-22→08-26→08-14，[官方 release notes](https://docs.z.ai/release-notes/new-released)至 08-26，ZCode v4 至 11-23。 | 已检查 | 入口可用范围内无本窗相关研究发布。 |
| SRC-BYTEDANCE-SEED | [论文最新列表](https://seed.bytedance.com/en/public_papers)11-14→11-08、同页至 9 月下旬；[研究](https://seed.bytedance.com/en/research)12-14 Seed3D→11-30 Audio、具名 VeOmni v0.1.15 12-09。 | 已检查 | 可见近期材料均早于本窗。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)当前导航；以[研究全部列表](https://ernie.baidu.com/zh/research/)11-11→11-09→11-05及 [ERNIE](https://github.com/PaddlePaddle/ERNIE/releases)最新稳定发行 2025-06-30补证。 | 已检查 | 限官方已查切片。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)论文近端 06-29→03-13；博客 #01–08 及 More 折叠的 #09–15 都在原 HTML，止于 MiMo Humanities and Social Sciences Capability Assessment。[首文](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)09-27，[#09](https://mimo.xiaomi.com/mimo-v2-5-pro)04-27、[#10](https://mimo.xiaomi.com/mimo-v2-5)04-22，[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)稳定至 11-27。 | 已检查 | 限公开清单及具名工程入口，不宣称站外或未列原文无遗漏。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)与[中文博客](https://www.minimax.cn/blog)非置顶 M4 12-16→12-07，[Code 技术博客](https://code.minimax.io/docs/techblog)至 11-05，OpenAgentCore API 确版对齐 .21.1～.26。 | 已检查 | .22～.25 同族，前后相邻不重计。 |
| SRC-ARXIV | [公告排程](https://info.arxiv.org/help/availability.html#announcement-schedule)、[假日通知](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)、[cs.CL 原榜](https://arxiv.org/list/cs.CL/new?show=2000)和 12 类官方 RSS（[例：cs.CL](https://rss.arxiv.org/rss/cs.CL)）。前一榜 New／Cross／Replacement 为 89／53／50，尾项与 [12-19 日报记录](../_sources/daily-20261219/ARXIV.md)一致；当窗各 RSS 当日频道均无条目。 | 已检查 | 北京 12-19 无常规公告，也未在这些入口发现例外，不把提交日或频道时钟当发布日期。 |
| SRC-MCP | 按需：只核 [Skills 扩展](https://modelcontextprotocol.io/extensions/skills/overview)与 [SEP-2640](https://modelcontextprotocol.io/seps/2640-skills-extension)，作 Claude Code 的协议背景。 | 已检查 | 较早协议提案不计入本日候选、不扫周频发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Codex rust-v0.180.0-alpha.7／.8](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.8) | 2026-12-19 | 活跃执行实例而非用户可见 turn ID 决定谁可消费有主队列、结束恢复的轮次；同家族重要修订，不重复评分 | 深入完成 | 仅报告：Ch84／Ch81；当前 alpha 并发修复是既有执行者租约的局部例证。 |
| [Claude Code v2.1.353](https://github.com/anthropics/claude-code/releases/tag/v2.1.353) | 2026-12-19 | 区分远端技能的可发现、可加载与运行中的效果权限；已有停止意图不能被后台回报改写；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 技能准入](../../../../books/part-07-agent/84-agent-platform.md#skill-lifecycle-需要-admission-与-runtime-两个-gate)、`AGENT-WORKFLOW` [Ch81 恢复合同](../../../../books/part-07-agent/81-workflow.md#resume-的语义必须比有-checkpoint更具体) |
| [Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 2026-12-19 | 同一个模型名、同样省略媒体参数，同步及后台请求仍可能用不同取证路径；API 迁移须固定路由与输入表示；2+2+1=5 | 标准完成 | 仅报告：Ch23／Ch66；具体模型接口及默认值不改长期取舍，未公开新架构。 |
| [muse-inference 0.1.0rc5／rc6](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc6) | 2026-12-19 | 模型名的默认映射、后端所含制品和下载快照一致性是三项合同；Glimmer 家族重要修订，不重复评分 | 深入完成 | 仅报告：Ch49／Ch59；确认工件与后端的确版选择，不为一次 RC 改通用设计。 |
| [Kimi Code Desktop 1.8.0-canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.0-canary.20261219032543-6d61b0f) | 2026-12-19 | 界面标题／最近提示取已消费主轮输入，而不是待接纳、撤回或被 hook 拒绝的输入；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 交互界面投影](../../../../books/part-07-agent/84-agent-platform.md#交互界面投影的是状态不产生完成权)。 |
| [OpenAgentCore v0.22–v0.25](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.25.0) | 2026-12-19 | 默认引擎、会话已绑定的引擎与历史事件可读性分开；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 Release、Canary 与 Rollback](../../../../books/part-07-agent/84-agent-platform.md#releasecanary-与-rollback) |

## 4. 证据与知识整合

### [Codex rust-v0.180.0-alpha.7／.8](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.8)

[发行比较](https://api.github.com/repos/openai/codex/compare/rust-v0.180.0-alpha.7...rust-v0.180.0-alpha.8)；GitHub 公开 12-18 17:34Z／22:17Z，[npm](https://registry.npmjs.org/@openai%2Fcodex)在 17:43Z／22:25Z 跟随，按确版不重复计包。[恢复任务修复](https://github.com/openai/codex/pull/69151)将可见 turn ID 与实际执行实例分开；[队列归属修复](https://github.com/openai/codex/pull/69198)令预留输入在成为运行任务输入时随实例交接，旧任务不应消费替换后的输入或替对方结束。附带的运行时测试针对旧实例／新队列交错，不证明跨进程租约、生产兼容性或工具效果恰好一次。前窗稳定版的授权修复仍是独立事件，本日只审新预览差额。作者测试未复跑，既有 Ch81／Ch84 不改。

较早的 alpha.7 还在[预算改动](https://github.com/openai/codex/commit/0fc835be7b8dc3d381674ac11816ffc5c6010f17)中把实验性 token 预算默认值绑定到本轮实际选择的模型，覆盖子 Agent 分支的作者测试；这修正预算配置的身份，不证明模型实际消耗、跨模型能力或省钱量。与恢复任务的执行归属不同，但同为本窗预览的具体版本差额。

### [Claude Code v2.1.353](https://github.com/anthropics/claude-code/releases/tag/v2.1.353)

[发行时钟](https://api.github.com/repos/anthropics/claude-code/releases/tags/v2.1.353) `12-18T20:34:55Z`；[npm](https://registry.npmjs.org/@anthropic-ai%2Fclaude-code)的同版包 `17:37:34.129Z`；均落本窗，只计一项。早期 [v2.1.332](https://github.com/anthropics/claude-code/releases/tag/v2.1.332) 已有测试版，不能把正式开放当发明。[MCP 文档](https://code.claude.com/docs/en/mcp#use-skills-from-mcp-servers)区分技能加载规则、工具调用规则和部分连接器才做的扫描；所述组织、登录和会话类型限制意味着 GA 不等于所有会话都开启。版本说明另区分只供应用调用的工具与模型可见工具；所记后台事件误唤醒已停止任务的修复限定 Bedrock、Vertex、Foundry 或遥测关闭，不泛化为全进程取消或回滚保证。因实际授权与停止语义变化定点深入，仅确认该版本的产品合同及修复声明，不外推协议普遍行为、安全认证或执行恰好一次。`earlier_results` 是非交互输出中以前轮次答案的呈现，不是执行回执，也不意味着 `claude -p` 已支持 MCP 技能。Ch84 与 Ch81 已分别承载这两个责任边界，无改书。

### [Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

官方发布页 `datePublished=2026-12-18T16:00:00+00:00`，正好在北京时间 12-19 左界，后续修改不另计。[API changelog](https://aistudio.google.com/docs/changelog#12-18-2026)和[迁移说明](https://aistudio.google.com/docs/whats-new-gemini-helium#auto-video-processing)分别给出：支持的 SDK 在同步视频请求省略 `processing` 时按长度由服务端在静态和 Agent 路径间选；后台请求省略时仍用静态。PDF 默认送渲染页图，显式取内嵌文本另计费；页图不意味着文字对模型不可见。对照应固定请求模式、证据层和推理档，不能只对齐模型名；无状态重放若沿用 Agent 视频路径还须按接口保留处理记录。[模型卡](https://deepmind.google/models/model-cards/gemini-helium/)说明由 Hydrogen 改编，没有披露足以把成本差额归因到某种 kernel／硬件或架构改造的新机制。不引用条件不全的宣传倍率，不改 Books。

### [muse-inference 0.1.0rc5／rc6](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc6)

[RC5](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc5) `12-18T22:17:32Z`、[RC6](https://github.com/meta-models/muse-inference/releases/tag/v0.1.0rc6) `12-19T00:47:09Z`；[PyPI 工件](https://pypi.org/project/muse-inference/)与 GitHub 为同一确版发布，RC7 在窗后。[此前模型卡](../19/README.md#4-证据与知识整合)不重复。RC5 把默认下载指向 1.5，Apple silicon 与 CUDA 的默认包为文本，ROCm 默认还包含匹配的视觉 encoder 和 draft 组件；显式旧模型仍可选。RC6 的新下载按同一仓库快照检查文件，已落盘下载的更新有独立步骤；RC6 未发行 ROCm wheel，不把 README 仍记载的源代码路径当实际发包。固定文件快照解决取件一致性，不代证版本新鲜度、信任根、模型数值正确或该后端真正可执行。只留版本事实，不写 Books。

### [Kimi Code Desktop 1.8.0-canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.0-canary.20261219032543-6d61b0f)

GitHub 发行 `12-19T04:01:06Z`，不是标签所带构建时刻；只核 GitHub 发布，不声称 CDN 已部署。同族[前窗预览](../18/README.md#4-证据与知识整合)不重复计。[确版差额](https://github.com/MoonshotAI/kimi-code/compare/de6c33abfcffe091e94046c5ea673990e67427a2...6d61b0f3e6826b2b5d8289c4092d0477bb9ebee1)和 [#6522](https://github.com/MoonshotAI/kimi-code/pull/6522)使主 Agent 的已消费事件派生最近提示／标题的同步可读投影，持久元数据延后写；排队后撤回、hook 拒绝和非主 Agent 输入不接管它。代价是派生状态的异步落盘和撤销时的投影一致性。作者测试覆盖指定交错，不证明历史读取、冷崩溃恢复或整个会话 exactly-once。归为 Ch84 “界面投影不产生完成权”的受限实例，已有覆盖。

同包另纳入[此前已公开的 #6591](https://github.com/MoonshotAI/kimi-code/pull/6591)：浏览器控制由宿主核对发起的主 turn 和仍有效的操作生命周期，不把 renderer 的 busy 显示当授权；用户接管保护仍由主进程所有。这里只核本窗 canary 采用，PR 不是本窗首次公开。已披露的跨端测试中仍有一项较宽后台恢复检查失败，不外推全平台恢复保证。

### [OpenAgentCore v0.22–v0.25](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.25.0)

[发布 API](https://api.github.com/repos/MiniMax-AI/OpenAgentCore/releases?per_page=20)从 12-18T18:02:57Z 到 12-19T07:22:44Z 确认四个同家族发布；不重计[前日 v0.21.1](../19/README.md#4-证据与知识整合)，v0.26.0 为后窗。[v0.22](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.22.0)只给新会话换默认 `mcode`，[v0.23](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.23.0)增加 MCP／子任务受理，[v0.24](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.24.0)退役 `builtin` 后保留可读事件，但绑定旧引擎的会话下一轮失败，不静默换引擎。[v0.25](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.25.0)的模型兜底以当前轮为单位，下一轮再试首选模型；模型故障不等外部动作可重放。退役释放旧运行器的维护包袱，也可能中止历史会话；这组 release 不证明无缝迁移、任意后端适配或恢复时无重复效果。Ch84 已有工件绑定与升级边界，不为本次退役新增书稿段落。

## 5. 缺口与下一步

- 本窗终态保留项：Google [Research Publications](https://research.google/pubs/)是年级列表，限定域补查未恢复日级编年。混元保留用户暂停，不走替代入口。这两项不用于正面证据、不进入 Books、不支持无遗漏判断。取得 Google 官方日级快照、带日期的公开归档或可断定本窗新增的确版原文，或用户明确解除混元暂停时，只重开 §2 对应行和受影响家族。
- 排除校准：Google 间接索引的年度综述不作论文首发；[Model Specializer](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/) blog 在本窗，不重复计[前日报已定点核的论文与非实质修订](../19/README.md#2-来源覆盖)，未新增可采用对照。AI for Science 和不属当前项目的研究不扩扫；普通界面和营销版本不纳入。没有把 arXiv 上一次已审公告重列到本日。

## 6. 复核

复核者：`daily20_audit`

结论：通过

独立核对 6 项的确版、日期、具体机制与 Books 处置，并抽检前次 arXiv 的分段尾项、当窗 RSS、具名机构边界、跨窗或范围外排除。补回 Qwen 的两份有日期官方 RSS、MiMo 折叠的 #09–15，收窄 Claude 停止修复与 Glimmer RC 后端表述。没有重抓全部日频机构、运行发行或复现实验；本次无 Books 写入。按 V3 校验及窗口测试验收，机械检查不代替本节独立读核。
