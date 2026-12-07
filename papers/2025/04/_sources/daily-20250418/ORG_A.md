# 2025-04-18 机构来源切片 A

作者：Feynman。窗口为北京时间 2025-04-17，UTC `[2025-04-16T16:00:00Z, 2025-04-17T16:00:00Z)`。只核 OpenAI、Anthropic、Google 的约定入口及具名原件；本文不移动候选日期、不代表独立验收。

## SRC-OPENAI：三份同族正文与独立 CLI 工件

- [官方 News RSS](https://openai.com/news/rss.xml) 实读 1,440 条，按 UTC 检本窗，以及 04-15 至 04-20 的具名边界。三份正文条目都给 `2025-04-16T10:00:00Z`（北京 04-16 18:00，窗外），没有另外的当窗 RSS 项。[04-18 23:01:01Z Research Index 历史实页](https://web.archive.org/web/20250418230101id_/https://openai.com/research/index/) 238,273 B，九张真实卡；前三张正是三份同族材料，接下三张是框架更新、GPT-4.1、BrowseComp，不能用目录次序决定三份正文各自最早可读时间。
- [官方发布直播](https://www.youtube.com/watch?v=sq8GBPUb3rk)实际开始 `04-16T16:50:16Z`（北京 04-17 00:50:16）；[官方社区主帖](https://community.openai.com/t/1230164.json) 14:27Z 的创建只证预告，不等三篇正文。取前窗的同实体原件，仅用于归属而不继承覆盖：三份实际回放首个已核时点如下。RSS、直播、页面回放分别描述不同事件；回放证明不晚于该时已见，不能排除更早可读。未取得同工件能够约束初次部署的边界证据，三份正文暂不列入本日确定候选，也不改原归属。

| 同一发布族的不同工件 | 已核实际回放（UTC → 北京） | 实质内容与采用边界 |
| --- | --- | --- |
| [o3 / o4-mini 产品技术发布](https://openai.com/index/introducing-o3-and-o4-mini/) | [04-16 17:08:40Z](https://web.archive.org/web/20250416170840id_/https://openai.com/index/introducing-o3-and-o4-mini/) → 04-17 01:08:40 | 结合并选择多种工具、视觉与推理训练的供方披露，不由榜分反推训练实现；后加的 o3-pro 不算同日。 |
| [Thinking with images](https://openai.com/index/thinking-with-images/) | [04-16 17:36:01Z](https://web.archive.org/web/20250416173601id_/https://openai.com/index/thinking-with-images/) → 04-17 01:36:01 | 已公开的视觉变换／重复观察是 test-time 机制线索；示例和高 reasoning-effort 榜分不隔离视觉工具收益，不能代产品全文或系统卡。 |
| [o3 / o4-mini System Card](https://openai.com/index/o3-o4-mini-system-card/) | [04-17 04:52:21Z](https://web.archive.org/web/20250417045221id_/https://openai.com/index/o3-o4-mini-system-card/) → 04-17 12:52:21 | 同家族的防守评价和 Preparedness v2 公告边界；不把官网概要、后续 addendum 或直播时间当同版卡首发，也不外推整体安全。 |

**Codex CLI 首包：本窗 artifact，建议独立校准 2+2+2=6；防护仅对静态必要域深入，不另计三份正文。** [官方 npm](https://registry.npmjs.org/@openai%2fcodex) `time["0.1.4160940"]=2025-04-16T17:04:25.456Z`（北京 04-17 01:04:25.456）。[实际 tarball](https://registry.npmjs.org/@openai/codex/-/codex-0.1.4160940.tgz) 2,966,462 B，SHA-1 `4fc8250b3950cea2011687b25e769158dbb80878`、SHA-512 integrity 均与 registry 相符；包内 manifest 写 `0.1.04160940`，registry 版本号保留原值。归档只列 `package.json`、`dist/cli.js`、`dist/cli.js.map`；以 map 的 `sourcesContent` 与 registry `gitHead=ae7b518c53cfb29cea518e5506a61dcec80edcee` 对字节，下面所用 agent loop、审批、执行处理、macOS Seatbelt 和 raw 执行模块均匹配。未安装或运行归档、命令、测试或攻击。

- **工具接口与反馈。** [固定 agent-loop](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/utils/agent/agent-loop.ts#L505)给 Responses 流声明单个 `shell` function、结构化 command/workdir/timeout、关闭并行调用；以 call ID 关联 [本地结果与下一轮输入](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/utils/agent/agent-loop.ts#L308)。文件编辑有宿主自己的 patch 处理与审批，不是另一个对模型声明的同级工具。接口形状和模型建议都不授执行权限。
- **防护判据。** [固定审批策略](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/lib/approvals.ts#L45)区分只读判断、对限定可写根的 patch 检查、请求人工确认与执行隔离决策。[宿主处理器](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/utils/agent/handle-exec-command.ts#L74)才执行这些决策；静态可见一条 [macOS Seatbelt 路径](https://github.com/openai/codex/blob/ae7b518c53cfb29cea518e5506a61dcec80edcee/codex-cli/src/utils/agent/sandbox/macos-seatbelt.ts#L17)有默认拒绝和限域写入规则。审批策略名称并非操作系统隔离回执，不将此版本的有界路径说成每次调用或跨平台全覆盖；不授防逃逸、抗注入、生产安全或性能结论。
- **为什么建议准入。** 这不是终端 UI 或模型联发：首个可校验的真实工件把同一工具接口下的模型提案、宿主写入范围与真正执行隔离分开，评审部署需分别核准三者，不能用“可自动批准”或工具 schema 推出隔离。拟对照 `AGENT-TOOL-CALLING` [Ch78 执行许可与证据](../../../../../books/part-07-agent/78-tool-calling.md#L753)；已有通用边界，初判只作版本化实现证据、不提 Books 写入。待非作者复算 tarball/源码映射和两类关口，候选仅此一件。

**停止位置：** 已查实际 RSS、九卡历史 Index、直播与三个具名页面和首个 npm 工件，不扫当前 Codex 或其他包版本。三正文只在取得同工件同期正式链接／带时标原件、能判首次对外可读时重开；不拿后侧回放证明早侧未公开。

## SRC-ANTHROPIC：三种目录的实际夹窗

- [Research 04-12 07:34:55Z](https://web.archive.org/web/20250412073455id_/https://www.anthropic.com/research) / [04-19 01:10:54Z](https://web.archive.org/web/20250419011054id_/https://www.anthropic.com/research) 实页 370,069 / 370,139 B，Publications 前界两侧同为 Education Report（04-08 15:00Z）、其后 Reasoning Models（04-03 14:32Z）；实际卡无当窗项。
- [News 04-20 00:28:20Z](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news) 实页 588,123 B，最近技术/产品卡为 [Claude Research](https://www.anthropic.com/news/research) `publishedOn=04-15T16:35:00.000Z`（北京 04-16 00:35），前为 Max Plan 04-09 17:00Z；抓取时刻不是发布。Research 工具/权限配置属于前窗，不从后抓的索引重列。
- [Engineering 04-07 23:10:33Z](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering) / [04-25 15:15:10Z](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 实页 250,792 / 247,933 B；`publishedOn` 中 03-20 think-tool 与下张 04-18 Claude Code best practices 夹窗。[官方原文](https://www.anthropic.com/research/claude-code-best-practices)也给日级 04-18，不移入本窗。**停止：** 三路上述实际切片均已查，无新候选；不外推其他发布渠道或捕获之间不可见条目。

## SRC-GOOGLE-AI：Blog、DeepMind 与 Publications 分开

- [Research 四月 Blog](https://research.google/blog/2025/04/) 的 04-17 [单细胞研究卡](https://research.google/blog/teaching-machines-the-language-of-biology-scaling-large-language-models-for-next-generation-single-cell-analysis/)原件确标日级 04-17，按本项目暂缓 AI for Science 的范围排除。相邻卡是 04-08 的地理推理和 [04-18 的 InstructPipe](https://research.google/blog/instructpipe-generating-visual-blocks-pipelines-with-human-instructions-and-llms/)，后者同题 Publications 卡在 04-02 切片已可见，不能按次日 Blog 或重列倒推本日新报。
- [DeepMind Blog p7](https://deepmind.google/blog/page/7/) 近窗卡为 Veo 2、Gemini 2.5 Flash 和 Music AI Sandbox；Veo 2 官方正文 `04-15T17:00Z` 归北京 04-16，后侧 [Music AI Sandbox](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/) 为 04-24。[Flash 官方产品原页](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-flash-preview/)原始 JSON-LD `datePublished=2025-04-17T19:00:00+00:00`，即北京 **04-18 03:00**，本窗次日。[同族开发者原文](https://developers.googleblog.com/en/start-building-with-gemini-25-flash/)的 `datePublished` 仅 04-17，无小时；是同一 preview 和 thinking budget 的技术说明，不另定发布、不用模型名日期或 04-09 的预告冲抵较精确的正式发布时标。[DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)实页 04-08 TxGemma / 04-22 社会技术条目夹窗；仅限可见日期卡。本分支无当窗新增建议。
- **Google Research Publications 仍为外部保留。** 直接解析 [04-02 16:52:04Z](https://web.archive.org/web/20250402165204id_/https://research.google/pubs/)（249,835 B）与 [04-20 19:09:01Z](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/)（266,532 B）：各 15 张带详情链接的 `[data-hot-swap="pub-list"]` 真实卡，重合仅 3 个；各另有 `#filter-results.mock-results` 86 个空 `li`、0 链接，不计。一例在后切片新见的 [TokenFormer](https://arxiv.org/abs/2410.23168v1)已有 2024 同核正文；[Linear Elastic Caching](https://vldb.org/cidrdb/papers/2025/p22-kumar.pdf)是较早 CIDR 论文，也不新列。两首屏非逐日排序，不能以卡片新出现、会议年或占位数判断本窗公开。**停止：** Blog 和 DeepMind 限上述实际切片；Research Publications 等本窗可定日的原始目录或同族正式原件才定点重开，不记零。
