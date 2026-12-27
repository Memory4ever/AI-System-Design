# Daily Research — 2026-12-27

**规范：** V3
**窗口：** 2026-12-26 ～ 2026-12-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-27T11:18:34+08:00

## 1. 结论

Agent 恢复时，哪些东西还能沿用？Qwen Code 的扩展代际租约不保证脚本内容不变；DeepSeek Harness 让同一轮中已完成的步骤进入子任务，但不交出正在执行的整批调用。两者都要求明确恢复的边界，不能把恢复会话当成恢复了原来的一切。

两个既有家族的重要发行修订均已深入审阅，仅报告。变化影响这些版本的迁移与回归测试，未改变通用设计判断。arXiv 没有本日公告批次；不能据此推断其他渠道没有新稿。外部限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)近端 12-23→22；[Codex](https://github.com/openai/codex/releases.atom) .24→.22，[alpha.23 差异](https://github.com/openai/codex/compare/rust-v0.181.0-alpha.22...rust-v0.181.0-alpha.23.diff)改用注入的指标接口、隔离测试响应，不改变检索决策或工具权限 | 已检查 | 无 |
| SRC-ANTHROPIC | [研究](https://www.anthropic.com/research) 12-23→22、[新闻](https://www.anthropic.com/news) 12-21、[Claude Code](https://github.com/anthropics/claude-code/releases.atom) .358→357；数学库页 12-26 为更新字段，不重记 12-23 文章，也不扩入科学应用 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 论文](https://deepmind.google/research/publications/) 12-04→11-29；[博客](https://deepmind.google/blog/rss.xml) 12-22、[Research RSS](https://research.google/blog/rss/) 12-23；[论文库](https://research.google/pubs/?year=2026)请求 year=2026 仍混有 2027 出版项，首屏 1–15/11932；另做定日域补检 | 受阻 | 论文库未定位日级索引 |
| SRC-META-AI | [论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication) 12-18→11-12；[Muse](https://github.com/meta-models/muse-inference/releases.atom) rc7→rc6 均早于本窗 | 已检查 | 无 |
| SRC-QWEN | [中](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)、[英](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)各 42 项按 extra.date 至最近 12-10；[发行](https://github.com/QwenLM/qwen-code/releases.atom)从次日 nightly 到 0.31.1，CLI、Desktop、SDK 同版不重复。另核 [Bun 预览](https://github.com/QwenLM/qwen-code/releases/tag/bun-aot-preview-v0.31.1) 12-25 16:06Z，自更新隔离在预览通道，打包变化不证明服务端收益 | 已检查 | 无 |
| SRC-DEEPSEEK | [研究](https://www.deepseek.com/en/news/) News 卡 09-10→04-24，[API 更新](https://api-docs.deepseek.com/zh-cn/updates/) 12-25 图片检索→12-14；[发行](https://github.com/deepseek-ai/deepseek-harness/releases.atom) rc.1 到 alpha.1。alpha.3、rc.1 正式标签页均在 12-26 16:00Z 后，归北京次日 | 已检查 | 无 |
| SRC-MOONSHOT | [研究](https://www.kimi.com/en/blog/) 12-22→10-24；[发行](https://github.com/MoonshotAI/kimi-code/releases.atom)跨次日到 12-24，[桌面 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.9.0-canary.20261225211823-be117e0) 12-25 21:49Z 需手动发布 CDN，[指向提交](https://github.com/MoonshotAI/kimi-code/commit/be117e0.patch)调整插件视图测试等待，不能证明部署或权限变化 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 核查[暂停记录](../_sources/daily-20261204/DISCOVERY.md)前曾请求一次公开入口，返回页面外壳；未加载动态目录、未用替代站，未采用 | 受阻 | 保持暂停 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research) 11-22→08-26、[ZCode](https://github.com/zai-org/ZCode/releases.atom) 11-23；[插件](https://github.com/zai-org/zcode-plugins/commits/main.atom)近端 12-25 10:53Z 仍在窗外 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers) 11-14→11-08；[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2026&page_token=0&count=20&order_desc=true) 2026 年 17 项、无后页，最新 12-14 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [研究](https://ernie.baidu.com/zh/research/) 11-11→11-09→11-05；[发行](https://github.com/PaddlePaddle/ERNIE/releases.atom)止于 ERNIE 4.5 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)论文及博客卡 01–15、[作者制品](https://huggingface.co/api/models?author=XiaomiMiMo&sort=createdAt&direction=-1&limit=20)近端 09-27、[Code](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom) 11-27→11-13；无具名本窗新事件 | 已检查 | 制品创建日不作论文公开日 |
| SRC-MINIMAX | [研究](https://www.minimax.io/blog)置顶外 12-22→16→07；[MFlashKV](https://github.com/MiniMax-AI/MFlashKV/commits/main.atom)近端 12-24→15，不用页面修改日重记 | 已检查 | 无 |
| SRC-ARXIV | [公告规则](https://info.arxiv.org/help/availability.html)及[节日安排](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)确认美东周五 12-25 无公告。逐查 [cs.CL](https://arxiv.org/list/cs.CL/new)、[cs.LG](https://arxiv.org/list/cs.LG/new)、[cs.DC](https://arxiv.org/list/cs.DC/new)、[cs.AI](https://arxiv.org/list/cs.AI/new)、[cs.CV](https://arxiv.org/list/cs.CV/new)、[cs.RO](https://arxiv.org/list/cs.RO/new)、[cs.AR](https://arxiv.org/list/cs.AR/new)、[cs.PL](https://arxiv.org/list/cs.PL/new)、[cs.OS](https://arxiv.org/list/cs.OS/new)、[cs.PF](https://arxiv.org/list/cs.PF/new)、[cs.IR](https://arxiv.org/list/cs.IR/new)、[cs.MA](https://arxiv.org/list/cs.MA/new) 的 new 首部均为 12-25 榜，非北京 12-26 批次 | 已检查 | 无 |

没有当日 arXiv 新投、交叉或修订公告页可供主题检索，到日期标题停止，不把旧榜或提交日当作新公开。未发现需另查的会议或按需协议发布。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.32.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0) | 2026-12-26 | 重要修订，不重复评分；拆开扩展租约、文件身份与实际调用授权 | 深入完成 | 仅报告：版本迁移，不改变 Ch78、81 的执行与恢复原则 |
| [DeepSeek Harness dsh-v0.4.0-alpha.2](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.2) | 2026-12-26 | 重要修订，不重复评分；分离压缩时机、实际输出预算与委派历史切点 | 深入完成 | 仅报告：特定运行时策略，不推荐通用阈值 |

## 4. 证据与知识整合

### [Qwen Code v0.32.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0)

发行页 07:10:05Z。与[前次 nightly](../26/README.md) 的一次性调用 hook 分开。[确版协议 Managed extension generations](https://raw.githubusercontent.com/QwenLM/qwen-code/v0.32.0/docs/developers/qwen-serve-protocol.md#L4913-L4946) 与 [#22323](https://github.com/QwenLM/qwen-code/pull/22323.diff) 表明，受信本地会话仍可指定扩展代际，但旧的可选 Skill 文件快照已撤销。直接从安装路径运行能解析同包相对依赖；代价是加载说明后、等待批准时脚本仍可能变化。要求旧快照的请求在准入前被拒，客户端若依赖不可变文件不能简单删字段继续。代际不可取得与内容不可冻结不是同一个错误。

同一问题也出现在调用时。[#22373](https://github.com/QwenLM/qwen-code/pull/22373.diff) 的替换输入要重过校验和拒绝规则，失败不执行任一版本；[#22374](https://github.com/QwenLM/qwen-code/pull/22374.diff) 未初始化时仍先看 hook，不能取得审批则拒绝。[并发](https://github.com/QwenLM/qwen-code/pull/17343.diff)与[嵌套调用](https://github.com/QwenLM/qwen-code/pull/22457.diff)分别保留待答项和归属通道；[远程查询](https://github.com/QwenLM/qwen-code/pull/14360.diff)与[命令分类](https://github.com/QwenLM/qwen-code/pull/22280.diff)是收紧只读判定的实例，不证明解析器完备。[CI 代理](https://github.com/QwenLM/qwen-code/pull/22265.diff)有配置前提，不据发行摘要推断所有环境均隔离凭据。

[Worker 恢复](https://github.com/QwenLM/qwen-code/pull/22252.diff)区分确知未启动与结果未知；旧 MCP 连接丢失不能把批准搬到重连后的新调用。[派发取消](https://github.com/QwenLM/qwen-code/pull/22366.diff)与[执行中取消](https://github.com/QwenLM/qwen-code/pull/22409.diff)测试覆盖等待恢复和取消竞态，不是外部回滚证明。[传输收据](https://github.com/QwenLM/qwen-code/pull/22231.diff)也不授权删除源。以上据协议与相应变更、测试断言，未运行测试；属于执行时重验及未知结果先对账的具体实现，不把版本字段写成一般机制。

### [DeepSeek Harness dsh-v0.4.0-alpha.2](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.2)

发行页 07:14:45Z。[上一版](../24/README.md)的工具注册不是本次增量。按[相邻标签差异](https://github.com/deepseek-ai/deepseek-harness/compare/dsh-v0.4.0-alpha.1...dsh-v0.4.0-alpha.2.diff)中 compaction-basic 的 config、resolveCompactSpec 和 spec 测试，窗口 W、触发比例 r、空余量 H 给出主动水位 `floor(min(W×r, W−H))`，不再在此扣除整次最大输出。短回复较多时能晚些替换历史；但实际回复仍须放进剩余空间，触顶可能再压缩重试。没有独立摘要模型时还要给摘要留最低输出。普通压力路径先用未预剪的工具结果生成摘要，溢出恢复仍可截短，不能读成摘要保真或总费用必降。

同一差异的 subagent-fork-step、ptc-remove-execution-mode 迁移说明限定了状态范围。步骤内 fork 继承本轮已完成步骤，不含当前步骤的新输入、输出与同批工具；步骤外按委派时点，排队输入不交给子任务处理。统一 scoped-repl 后能否跨调用保留状态还取决于 stateOwner。Ch75 已区分实际输出预留与主动裁剪；此处没有跨负载最优阈值或子任务完整继承的依据，不将版本默认值写进书稿。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言。Google Research 的年份筛选未确认生效，限定域名、日期及模型训练/推理/Agent 的补检不能给出本日完整论文边界；有日级官方列表或具名有日期原件时只重开相应项。混元仅用户明确解除暂停后重开该日官方「全部」列表，不从空壳推断零发布。

## 6. 复核

复核者：independent27（非作者）

结论：通过

按校准意见区分了旧租约与新快照限制，并补核宿主改参、嵌套审批和恢复竞态。成稿核对 14 行范围、12 个榜头与假期说明、两家族的日期、证据、仅报告处置及授权和恢复反例。抽检 Codex、Kimi、Anthropic、Qwen 配套包及 Bun 五组，修正了 DeepSeek 新闻与 API 日期、Google 年份筛选口径。未重扫旧榜及无关修复，未执行上游测试。V3 结构校验通过。
