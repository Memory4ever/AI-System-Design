# 2026-09-07 Daily 增量来源与作者证据

北京时间补窗 2026-09-06 整日（对应 UTC `2026-09-05T16:00:00Z` 至 `2026-09-06T16:00:00Z`，左闭右开）。2026-11-21 21:37–21:47 +08 定点检查。已归档的原滚动窗、43 行候选和证据不动；09-07 早批仍只在原窗。只查每日来源与 Qwen Code 实际触发的版本入口。

## 原始来源与停止点

| 来源 | 入口与停止依据 | 补窗处置 |
| --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,421 项的当日字段 UTC `08:00:00`、`09:00:00`；[Research acceleration](https://openai.com/index/research-acceleration-view-inside-openai/) 与 [An Alien Mind](https://openai.com/index/an-alien-mind/) 正文署 Sep 6 | BJT 16:00、17:00，原候选前两行同 URL／事件，均复用；不把内部活动观测或风险讨论扩成新架构机制 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 原始日期字段从 09-09 跨到 09-04，亦有 08-31；只核该窗相邻边界 | 本入口无当天研究项 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 与 [Google Research RSS](https://research.google/blog/rss/) 各 100 项，本地日过滤；09-03 原字段能被解析。原研究目录未注明日期的两项已在 09-04 观察，不为它们补造 Sep06 日期 | 两个 RSS 无当日条目；不以 RSS 否定无日期出版物存在 |
| SRC-META-AI | [Publication 第 2 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=2) 读到 Sep07、Sep06 和 Jun04；Sep06 [Text-Audiobox 卡片](https://ai.meta.com/research/publications/alignment-free-text-audiobox-for-voice-dubbing-and-full-duplex-dialogue-synthesis/) 与 [arXiv v1](https://arxiv.org/abs/2609.03992v1) 标题、作者与同一扩散模型任务匹配；[Sep04 eess.AS 公告](https://arxiv.org/catchup?subject=eess.AS&date=2026-09-04) 仅定位该 ID | 机构重列不新增技术事件，不对卡片上架时刻作额外推定 |
| SRC-QWEN | 英中 [官方研究 API](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) `extra.date` 分别 39 个不同日期，最近窗界 Sep18 → Sep03 10:00+08；[npm 包登记](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 的三件工件另核下节 | 模型目录无当日项；Qwen Code 保留一个家族及下述两个同日制品中的真实新增，跨渠道／继承不重计 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/zh-cn/updates/) 的日期标题由 09-10 到 08-21、08-13 | 无当日新增事件 |
| SRC-MOONSHOT | [官方博客](https://platform.kimi.com/blog) 可见列表跨回 2025；[Kimi CLI Releases](https://github.com/MoonshotAI/kimi-cli/releases) 可见 09-21 与 09-01；[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 按 `time` 限定北京时间 09-06，无制品。原滚动窗 43 仓库检查仍保留，不重扫整组织；本次组织发行 API 403，不拿空白结果当零 | 上述可读入口无确认的新事件；完整组织 release 目录的补窗覆盖不能由这些入口推出 |
| SRC-TENCENT-HUNYUAN | 按平台停止要求，不再打开动态 Research，不走镜像、API 或替代渠道；原九行截图为旧证据 | 历史覆盖缺口保留；不记为零条目 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 时间排序 08-26 → 08-14 → 06-16；[发布说明](https://docs.z.ai/release-notes/new-released) 可定位 10-10 与 08-26 | 可读目标入口无当日项 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research) 可见 08-05 后 07-31；[Publications](https://seed.bytedance.com/en/public_papers) 当年目录 09-19 → 09-01 → 08-31 | 无当日条目；未将站头无日期精选卡当本窗发布 |
| SRC-BAIDU-ERNIE | [官方研究/博客入口](https://ernie.baidu.com/blog/zh/) 可见日期卡 05-09，原检查已有其后旧日期列表；本次首页非完整可排序历史归档 | 未见当日事件，不认证未展示的目录 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) 当前 Research 日期卡可核 06-29；[MiMo Code Release](https://github.com/XiaomiMiMo/MiMo-Code/releases) 可定位更早与更晚版本，定点 [v0.1.14](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.14) 已归 09-03，不移入本窗 | 未见当日事件；没有覆盖全产品的可排序历史归档 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英](https://www.minimax.io/blog) 主目录已取日期字段 10-19 与 08-13、07-31；[Code 技术目录](https://code.minimax.io/docs/techblog.md) 日期项从 09-22 到 09-19，末尾无当日项 | 可见目录无当日项，未将 09-19 后的产品案例倒填 |
| SRC-ARXIV | [官方 catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-06) 用 `date=2026-09-06` 逐一替换 `subject=cs.CL,LG,AI,CV,DC,RO,AR,PL,OS,PF,IR,MA`（均带 `cs.` 前缀）；12 个原件标题均为 `Sun, 06 Sep 2026` 且都没有 New/Cross-lists/Replacements；[09-04 cs.CL 日页](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-04) 三类分组为阳性对照 | 这 12 个指定公告目录没有当天批次，不等于外部首发为零；09-07 早批不进入补窗 |

## Qwen Code：发布身份与增量

| npm 精确版本 | 该渠道 UTC 时间 → 北京 | 最早可确认的源发行事件和处置 |
| --- | --- | --- |
| `0.23.1-preview.0` | `09-05T16:12:18.515Z` → `09-06 00:12:18.515` | [GitHub 发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1-preview.0) `09-05T15:56:57Z` → `09-05 23:56:57`；npm 为同标签后渠道。与 09-06 日报作者对齐，租约、IPC 策略/拒绝与过期、日志防护已经继承，不能再称 09-06 新增 |
| `0.23.0-nightly.20260905.0c945a6136` | `09-06T02:03:01.978Z` → `09-06 10:03:01.978` | [GitHub 发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.0-nightly.20260905.0c945a6136) `09-06T01:54:36Z` → `09-06 09:54:36`；版本名的 09-05 不是发布日。对 [preview.0 到 nightly 比较](https://github.com/QwenLM/qwen-code/compare/v0.23.1-preview.0...v0.23.0-nightly.20260905.0c945a6136) 只核真正边界：[#10315](https://github.com/QwenLM/qwen-code/pull/10315) 将排队 follow-up 的投递从当前页签组件移到常驻 Agent provider，非终态 idle 才投递、终态丢弃。组件对照只支持不聚焦页签也可投递；不声称持久投递。该修复随晚间预览继承，不再计数 |
| `0.23.1-preview.1` | `09-06T13:31:33.383Z` → `09-06 21:31:33.383` | [GitHub 发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.1-preview.1) `09-06T13:18:54Z` → `09-06 21:18:54`；registry `gitHead` 与 source tag `82c762f183dfaa7ea4d3f6bb21a5d3969e5d50b6` 一致。[nightly 到 preview.1 比较](https://github.com/QwenLM/qwen-code/compare/v0.23.0-nightly.20260905.0c945a6136...v0.23.1-preview.1) 确认以下机制是该版本相对当日上午制品新增，不用全量变更文档反推贡献 |

准入：旧工具结果未明确交接继续操作的运行身份，而消费者暂离又不必然表示终态已消费 → 在真实发行版中，运行句柄与结果分开，同一在内存注册表可有界补发通知 → 设计需要显式声明哪份运行可定位与哪一层允许恢复。`2 + 2 + 2 = 6`。只将发布接口、故障语义与授权变化定点深入；常规渲染、CI 调参、仅改测试退出，未逐个旧版本审阅。

- [#11089](https://github.com/QwenLM/qwen-code/pull/11089) 的 Linux 单元测试及[固定版本 workflow 测试](https://github.com/QwenLM/qwen-code/blob/82c762f183dfaa7ea4d3f6bb21a5d3969e5d50b6/packages/core/src/tools/workflow/workflow.test.ts#L1736) 区分返回值与带 run ID 的恢复元数据。内联脚本仅尽力写入项目运行时目录，不是不可变快照；失败不妨碍当前运行，但不应许诺按路径恢复。journal 按子调用的 prompt/options 识别已记录结果，不能从匹配推出整个脚本、后处理或外部副作用语义等价。脚本/日志增加磁盘、留存及作用域管理；读产物与修改脚本仍是不同权限，不等于授权重跑。
- [#11132](https://github.com/QwenLM/qwen-code/pull/11132) 和[固定版本同实例回归](https://github.com/QwenLM/qwen-code/blob/82c762f183dfaa7ea4d3f6bb21a5d3969e5d50b6/packages/core/src/services/backgroundShellRegistry.test.ts#L737) 将无回调时的完成／失败／取消保为尚未通知，原 registry 重绑定时按留存终态补发；32 条终态上限、shutdown 取消不补发，不覆盖 Config 替换或 daemon 重启。它是单实例通知，不证明消费者持久确认、任务重做安全或 exactly-once。作者报告 64 项定向测试；本次静态核验未运行。
- 防御性边界：[ #11084](https://github.com/QwenLM/qwen-code/pull/11084) 仅接受宿主确认且绑定当前历史锚的回答作为分类输入，普通工具产物仍不可信，旧锚丢失后不复用；[固定版本证据测试](https://github.com/QwenLM/qwen-code/blob/82c762f183dfaa7ea4d3f6bb21a5d3969e5d50b6/packages/core/src/permissions/trusted-user-answers.test.ts#L32) 覆盖保留用户原答、拒绝格式不合法答复等局部条件。分类是信号、当前硬规则和执行授权仍独立。另 [#10952](https://github.com/QwenLM/qwen-code/pull/10952) 是特定消息渠道的接纳与 turn 完成解耦／按会话排序，[#10962](https://github.com/QwenLM/qwen-code/pull/10962) 是浏览器用户授权产生的单会话目录能力，[#10080](https://github.com/QwenLM/qwen-code/pull/10080) 区分传输侧 schema 兼容与本地参数检查。只核这些真实的范围变化，不把任一功能扩成跨平台隔离或安全保证，不给操作复现。

对照以作者单元／组件 fixtures 为主，无可比生产负载；模型、硬件、精度、上下文长、并行度、SLO 均不适用作本日性能证据。源码定位与作者回归条件不是安装、端到端运行或普遍稳定性证明。

Books：只读 `AGENT-WORKFLOW` Ch81「Durable Execution 与 Replay」与「Retry、Idempotency 与 Compensation」，已经要求绑定调用及结果身份、区分回放与重新执行；`AGENT-PLATFORM` Ch84 typed Session 规定以 terminal evidence 释放，权威日志与待交互通知分离；`PLATFORM-SECURITY` Ch72「历史行为不是下一步 Action 的授权」已把证据与当下授权分开。该版本说明具体落点但未推翻既有论点，无写入或 PRE。
