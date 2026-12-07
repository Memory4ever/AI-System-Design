# Daily Research — 2026-12-07

**规范：** V3
**窗口：** 2026-12-06 ～ 2026-12-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-07T09:20:50+08:00

## 1. 结论

本窗保留 3 个不同的工具系统发布家族，2 项因特定正确性变化定点深入，1 项标准审阅。两条新机制进入 Books：调度端丢失接收确认，可在严格身份和租约条件下接回原执行（Ch81）；把坏参数转成可传输的占位对象时，解析错误也必须跨日志和恢复保留（Ch78）。评审阶段的提示词前缀分责已有 Ch75 覆盖，不另改书。arXiv 本窗无常规公告批次，不解释为其他机构零发布。

## 2. 来源覆盖

北京时间 12-07 实查。窄主题候选、跨日排除和触发停止位置见[原始筛选记录](../_sources/daily-20261207/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)、[RSS](https://openai.com/news/rss.xml)首 15 项从联合声明 12-05 UTC 至 11-30 UTC；[API 更新](https://developers.openai.com/api/docs/changelog)上沿 12-04；[Codex Releases API](https://api.github.com/repos/openai/codex/releases?per_page=12)首 12 个，12-07T00:00→12-05T12:14 UTC。 | 已检查 | 7 个本窗 Codex alpha 的发行说明只有版本，无已核实独立机制差额；联合声明首公开已在北京 12-05。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)从 12-04 Pacing→12-03；[News](https://www.anthropic.com/news)与具名联合声明；[Claude Code API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=12) v2.1.337→11-17 BJT。 | 已检查 | 联合声明的修改字段和转发不重计；最新 Claude Code 发行落北京 12-05。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)、[DeepMind Publications](https://deepmind.google/research/publications/)与[Google Research Blog](https://research.google/blog/2026/) December 4→2、[AI Studio](https://aistudio.google.com/docs/changelog) 12-04→12-02。 | 受阻 | 可见编年未定位当日发布；[Google Pubs](https://research.google/pubs/)不能枚举完整日切片，已有具名停查仍保持。 |
| SRC-META-AI | [研究主页](https://research.meta.ai/)新条 11-09 Ember → 11-06 Specialized Models → 10 月；[FAIR 旧目录](https://ai.meta.com/research/publications/)未能提供带日期列表。 | 受阻 | 未定位具名本窗更新，不据此称 FAIR 全部论文零命中。 |
| SRC-QWEN | [原博客](https://qwenlm.github.io/)和[动态 Research](https://qwen.ai/research)、[官方模型更新](https://docs.qwencloud.com/changelog/models)；[Qwen Code API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=12)检查 12-06 四工件至 12-02 UTC。 | 受阻 | 代码交付证据足，四工件只占一家族；模型分发或媒体不改 Qwen4-Max 首发。动态研究列表无法证明本窗研究目录完整。 |
| SRC-DEEPSEEK | [News/Research](https://deepseek.com/en/news/)新闻上沿 09-10、论文上沿 06-24，[API 更新](https://api-docs.deepseek.com/updates/)及 [Harness API](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=12)到 10-28 UTC。 | 已检查 | Harness alpha.4 落北京 12-05；政策 PDF 同哈希归档不晚于 12-03，不是本窗首发，也无本窗撤回证据。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[研究 Blog](https://www.kimi.com/en/blog/)最新可见 10-24→07-16；[发行 API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=12) 12-06→12-03 UTC、[固定比较](https://api.github.com/repos/MoonshotAI/kimi-code/compare/3f47582...c2dcfe7)。 | 已检查 | 一个桌面 canary；只核具名调用行为，不用 75 个提交数冒充 75 项贡献；不是正式桌面渠道。 |
| SRC-TENCENT-HUNYUAN | 按[既有用户暂停](../_sources/daily-20261204/DISCOVERY.md)不查官网、仓库或替代入口。 | 受阻 | 未查不是零命中。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research)11-22→08-26，[API 发布说明](https://docs.z.ai/release-notes/new-released)上沿 08-26；[ZCode API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=12) 11-23→09-24。 | 已检查 | 可见无本窗新机制，部署分发不当首次模型发布。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)各入口降序首批。US 论文上沿 11-14，US/CN 博客上沿 11-30；[VeOmni 首 12 发行](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=12)头部 11-26。 | 已检查 | 页首已越过窗口，未把无 locale 的空列表当零证据，不扫泛领域研究。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)可见 11-11 Flash Preview→11-05，[官方发行 API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=12)唯一返回 2025-06-30 的 ERNIE 4.5。 | 已检查 | 无本窗具名事件。 |
| SRC-XIAOMI-MIMO | [主页 Paper/Blog](https://mimo.xiaomi.com/)可见论文卡与[具名技术博客](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)，[MiMo-Code API](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=12)11-27→09-23。 | 受阻 | 可见发布日期无本窗发布，无日期的其他研究卡无法证明完整时间片。 |
| SRC-MINIMAX | [Research 英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)可见 FLE 12-05→M4/Forge 12-04；[原工程发行](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=12)上沿 10-31；以[发布包元数据](https://registry.npmjs.org/@minimax-ai%2fcode)及[作者随包日志](https://unpkg.com/@minimax-ai/code@0.8.4/CHANGELOG.md)核 CLI 0.8.4。 | 已检查 | 旧仓 tag 不能代替 npm 分发；M4/FLE 等旧文的转载不入选。 |
| SRC-ARXIV | [官方日程](https://info.arxiv.org/help/availability.html#announcement-schedule)、[CS New](https://arxiv.org/list/cs/new)和 12 个注册类别 `new` 首批，见[核对记录](../_sources/daily-20261207/DISCOVERY.md#arxiv-公告)。 | 已检查 | 实测最新仍标 Fri 12-04，下一常规批次为北京时间 12-07 09:00，属于下一报告窗口。 |
| SRC-OPENREVIEW | 因 NeurIPS Expo 与已可见 program 定点核[主办日历](https://neurips.cc/Conferences/2026/Dates)、[Proceedings](https://proceedings.neurips.cc/)和 [当期 OpenReview](https://openreview.net/group?id=NeurIPS.cc%2F2026%2FConference)。 | 受阻 | program 有内容但未能证明哪一批首次公开于本窗；notes 403，不把会期或提交系统公开切换写成已核批次日期。 |
| 表外：[CVE 项目](https://www.cve.org/CVERecord?id=CVE-2026-145672) | 定点核当日 CNA 时间和其引用维护方原通告元数据，不扩扫公告或测试资料。 | 已检查 | 当日登记旧披露，不是新安全修复；不转述操作型细节。 |

本日未扫描周频来源。仅用有日期线索的正式材料复查，不把第三方报道当原件。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.29.5](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5) | 2026-12-06 | 对失踪的接收确认，符合原请求及当前 writer 归属的首个普通事件可同时补接收记录与执行权交接；2+2+2=6 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 的恢复与对账](../../../../books/part-07-agent/81-workflow.md#retryidempotency-与-compensation)。 |
| [Kimi Code Desktop 1.7.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261206032536-c2dcfe7) | 2026-12-06 | 规范化占位和解析拒绝一并落盘，保住“合法空参”和“坏输入占位”的区别，再让模型在原轮收到失败结果；2+2+2=6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78 的失败反馈](../../../../books/part-07-agent/78-tool-calling.md#失败反馈是-retry-state不是普通文本)。 |
| [MiniMax Code 0.8.4](https://unpkg.com/@minimax-ai/code@0.8.4/CHANGELOG.md) | 2026-12-06 | 主动 advisor 的中途与交付前共用稳定规则，阶段提示放到可变后缀；1+2+2=5 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 Context Identity 与 Cache](../../../../books/part-07-agent/75-context.md#context-identity-与-cache)已分开稳定前缀、时变信息和真实命中验收。 |

## 4. 证据与知识整合

### [Qwen Code v0.29.5](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5)

正式 CLI 的 `published_at=2026-12-06T15:11:43Z`，同日 nightly、桌面和 SDK 不另计。定点深入的是 [#19233](https://github.com/QwenLM/qwen-code/pull/19233) 的正确性变化：旧路径丢 202 后，没有记录接收事件代次，后续正常事件也被拒收，执行端可以结算而控制面却停留在待接收。[正式版对应设计](https://github.com/QwenLM/qwen-code/blob/a0e171c6590aee49c8f4301c77daabe8f466e959/docs/design/2026-12-05-managed-harness-ingest-admission-adoption.md#4-adoption-rule)及实现对照表明，只有当前已认证的同一实例以原请求的起始代次和水位发送普通事件、原 Turn 已有发送尝试且没有已落盘的接收代次或恢复阻断、没有仍生效的 dispatcher 租约，才可用该事件补接收记录，并在同一 store 事务交接租约。并发重派先获得有效租约或推送携带结束标记时不走此分支；没有可信证据时不能据超时猜结果。代价是持久身份与事务仲裁。作者在 H2 及本地 MySQL 聚焦用例用 mocked Harness，不能从中推出真实负载下的端到端保证或外部动作恰一次。Ch81 的旧段讲如何对账外部动作，本次补的是更早的接收与派发所有权。该版 REPL 状态仅主会话选用的活运行时持续，调用仍按既有注册与授权；扩展的信任声明也须控制面审批。两者不另列机制家族，不外推给所有运行模式。

### [Kimi Code Desktop 1.7.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.0-canary.20261206032536-c2dcfe7)

12-06T03:42:27Z 的精确 canary `c2dcfe7` 包含 [#5970](https://github.com/MoonshotAI/kimi-code/pull/5970)；前一 canary 不含其合入提交，CDN 未据此称已发布。旧路径的隐式重试不保证下一步看到拒绝原因；处理确认无法解析或编码后不是对象的输入时，新版用可传输的空对象占位和独立解析错误标记共同保全，不让占位获得工具执行资格。[固定版执行器](https://github.com/MoonshotAI/kimi-code/blob/c2dcfe7280189f02561ee1f488958d3681ec792c/packages/core/src/tool/tool-executor.ts#L325-L355)在前置执行钩子前阻断这条解析失败分支，journal 和恢复折叠保留标记；可解析对象的 validating/prepare 与严格 schema 校验仍是另一条路径。失败的结果钩子不等工具被执行。作者对照是 TUI 加假模型和测试夹具，不承诺任意真实 provider 或模型都能同轮修好。Ch78 补的是“合法表示与输入资格不同”的持久边界，不取代原有重试和副作用对账。

### [MiniMax Code 0.8.4](https://unpkg.com/@minimax-ai/code@0.8.4/CHANGELOG.md)

[npm 版本记录](https://registry.npmjs.org/@minimax-ai%2fcode) `time["0.8.4"]=2026-12-06T04:09:46.166Z`；分发包自己的 Changelog §0.8.4，而非另一桌面产品的日志。proactive 模式两种评审原都需要知道当前阶段，本版让它们沿用同一系统提示，并把当前阶段说明放在 transcript 之后；不必仅为阶段变化改写请求前部。它支持可缓存条件，不表示两个 transcript 的全部 token 实际相同、不保证跨模型／后端命中，也没有延迟、计费或评审质量的对照。Ch75 已解释稳定前缀与时变条件何时应当分开，以及需要如何另测命中；不保留菜单、设置入口或假提示修复作为 Books 内容。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- 腾讯混元保持既有暂停；只在用户明确解除后恢复对应自然日官方「全部」和触发原件，不用其它入口绕过。
- Google Research、FAIR、Qwen 与 MiMo：已核可读官方入口，不完整的是当日可枚举的具日期段；只用本窗官方快照或具名、带日期且与核心主张绑定的原件补核。
- NeurIPS program 与 OpenReview 组均不足以确认首公开日，notes 403。待具名论文的可复查发布时刻、同版正文或官方公告落入本窗，再查该确切家族；先不把 Expo 当集中论文首发。

窗外线索（不阻塞本窗）：[DeepSeek Harness alpha.4](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.3-alpha.4)的 GitHub 与 npm 均落北京 12-05，包含实验性会话恢复及工具错误边界等实际增量。若定点补查，目标为 [12-06 Daily](../06/README.md)的 12-05 窗，先按精确版重做准入；本次未移动、评分或改写先前日报。DeepSeek 政策同哈希文件的 [12-03 归档](https://web.archive.org/web/20261203151014id_/https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)只证明已在窗前取得，不给出更精确的首发日。

## 6. 复核

复核者：独立智能体 `/root/dec07_review`

结论：通过

独立复核 3/3 候选的精确版、北京时间、去重、审阅深度与 Books 决定；核两个受影响的正确性差额及实际写入和前后文，均没有把诊断和许可写成外部效果保证。对比 Ch75 已有前缀论证，不为产品实例改书。复核全部 14 个日频覆盖行及两个定点入口；复查联合声明、Harness alpha.4、DeepSeek 政策、Qwen4-Max、M4、LiteLLM 六个代表性排除家族和两个会议样本。核齐 12 个 arXiv 类别公告边界，不宣称扫描全会场或宽目录。根据复核补上了 DeepSeek 同版归档的日期上界，区分 Kimi 不可解析输入与可解析对象的 schema 分支，并收窄 Qwen 的发送资格表述。

V3 校验、本地链接与锚点、42 项日期窗口回归和 `git diff --check` 通过。未复现厂商测试；定时运行只做合同要求的独立复核，未加跨模型。星期一没有到期 Weekly；Learning State 无未暂停历史 Report 游标，未续跑历史。
