# Daily Research — 2026-11-29

**规范：** V3
**窗口：** 2026-11-28 ～ 2026-11-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-29T12:24:49+08:00

## 1. 结论

核验 4 个具名发布家族，含 1 项重要修订，不给同一 canary 差额重复评分。4 项仅对会话恢复、流状态兼容或评测正确性等改变的部分加深，不遍历整版。arXiv 12 个目标分类明确无当期公告。最值得带回设计的是：**连接耗尽、供应方生成完成和业务任务完成是三件事**；托管恢复也应续接原动作，而不是把重连等同于重跑。前者已补入 Ch84，其他保留为范围明确的版本证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)近端 11-24，逐项区分其带日期条目与[更新记录](https://developers.openai.com/api/docs/changelog)。 | 已检查 | 未见本窗可核技术新事件；预约和未定日期的产品页不替代发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)编年 11-25 Rust→11-23 到起点前停。 | 已检查 | 所见本窗无模型或工程文章。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)与 [Google Research 11 月编年](https://research.google/blog/2026/11/)研究上沿 11-23、11-25， [Pubs](https://research.google/pubs/)仅有年级切片。 | 受阻 | 不以博客替代论文目录，不访问用户停查的特定材料。 |
| SRC-META-AI | [Research 最新条目](https://research.meta.ai/)上沿 11-09，直接请求[旧出版入口](https://ai.meta.com/research/publications/)仍不提供可读正文。 | 受阻 | FAIR 出版片不可枚举，不记零。 |
| SRC-QWEN | [中文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)和[英文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)官方研究数据各 41 条，上沿 11-16，下一项 09-20；[Code releases](https://github.com/QwenLM/qwen-code/releases)从 0.29.0 包装到前一稳定版。 | 已检查 | v0.29.0 及同源多客户端、SDK 归并；v0.28.7 的前日证据不重审。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/)列表实取 11-28，所见具日期研究上沿仍为 06-24。 | 已检查 | 不将运营状态和模型推测作机制证据。 |
| SRC-MOONSHOT | [Kimi Blog](https://www.kimi.com/en/blog/)可见 K3.1、K3、PerceptionBench；[平台博客](https://platform.kimi.com/blog)具日期上沿 2025-11-07；[Kimi Code releases](https://github.com/MoonshotAI/kimi-code/releases)仅点核当窗 Desktop `a6ac07d` 及前界和后界。 | 已检查 | CLI/Desktop 同工件不重计；不证明预发行已进入正式渠道。 |
| SRC-TENCENT-HUNYUAN | 按用户停查要求未访问本组或替代入口。 | 受阻 | 不作零命中或覆盖断言。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research)上沿 GLM5.4 11-22，下一篇 08-26；[官方发行说明](https://docs.z.ai/release-notes/new-released)可见时间上沿 08-26。 | 已检查 | 可见日级目录无目标日、无确定新机制。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)上沿 11-14→11-08；[研究栏目](https://seed.bytedance.com/en/research)Seedream 5.5 回查 11-09，[VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases)首条 0.1.14 是 11-26。 | 已检查 | 不重收 11-27 日报同一版本。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/) 11-11→11-09；[ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)稳定版 4.5 属 2025。 | 已检查 | 未见本窗具日期新研究或版本。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)所见研究条目和 [MiMo-Code Releases](https://github.com/XiaomiMiMo/MiMo-Code/releases)，最新稳定 v0.1.18 北京时间 11-27，未见本窗后续 tag。 | 已检查 | 代码发行不用于补造无时间的研究卡日期。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)上沿 H3 家族 11-26，[中文 Blog](https://www.minimaxi.com/blog)本窗有 11-28 软件保护评估，下一项 H3 11-24；[Agent Tech Blog](https://code.minimax.io/docs/techblog)上沿 11-17。 | 已检查 | 只读具名内部评估的公开主张及边界，排除理由见[来源记录](../_sources/daily-20261129/DISCOVERY.md)。 |
| SRC-ARXIV | [目标日 12 个官方分类](../_sources/daily-20261129/DISCOVERY.md)：均明确目标日期、零条目与无更新，已核停止。 | 已检查 | 不推导其他作者渠道或排期待公告件为零。 |
| 表外：[Pydantic AI](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) | 11-28 发布线索，核 tag、[PyPI 文件](https://pypi.org/project/pydantic-ai/2.77.0/#files)、精确流、压缩与兼容变更；不连读整版。 | 已检查 | 2.76.0 的历史归档修复不是本次新增。 |
| 表外：[openset-llm](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.4) | 复核 v0.3.4 发行日和 [#139](https://github.com/opensetlabs/openset-llm/pull/139) 测量重启行为。 | 已检查 | 新包装非推理实现变更，不重收前日 AVX2/LoRA。 |
| 补检：[日期与项目查询](https://www.google.com/search?q=2026-11-28+LLM+inference+agent+release+research) | 只读首批日期线索、查原件，[实际查询和排除](../_sources/daily-20261129/DISCOVERY.md)。 | 已检查 | 非全网覆盖，不跑周级来源组。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.29.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0) | 2026-11-28 | Broker 更换后核验原结果与恢复资格；受控新路径由事件生产方接手交付而非依赖消费连接。2 + 2 + 2 = 6 | 深入完成 | 仅报告：区分旧代接管与同 Turn 恢复，本版控制面变体仍受特性开关及验证边界限制。 |
| [Kimi Code Desktop 1.6.0 canary a6ac07d](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.6.0-canary.20261128032404-a6ac07d) | 2026-11-28 | 重要修订：从已有 session journal 读回冻结工具基线，而不是按当前环境重算；接续[前一 canary 的原日记录](../28/README.md)。不重复评分。 | 深入完成 | 仅报告：特定版本兼容及弃用工具仍受执行门控制，不改写授权规则。 |
| [Pydantic AI v2.77.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) | 2026-11-28 | 流读完不等于供应方已完成；显式请求压缩，摘要失败按策略跳过或回退。2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84 交互投影的完成证据](../../../../books/part-07-agent/84-agent-platform.md#交互界面投影的是状态不产生完成权)，限断流和供应者终态的分责。 |
| [openset-llm v0.3.4](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.4) | 2026-11-28 | 评测失败恢复时，旧 launcher 退出不代表其占资源的整个被测实例退出。2 + 1 + 2 = 5 | 深入完成 | 仅报告：能检验受测 arm 隔离的限定回归，未证既有模型测速偏差或新推理能力。 |

## 4. 证据与知识整合

### [Qwen Code v0.29.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.0)

稳定 release 的 `published_at=2026-11-28T10:00:05Z`；[#18455](https://github.com/QwenLM/qwen-code/pull/18455)、[#18463](https://github.com/QwenLM/qwen-code/pull/18463)、[#18453](https://github.com/QwenLM/qwen-code/pull/18453)是更早公开的合并，不以稳定版改动它们的首发。与前日报主动交还 writer 不同，这里是同一次 Turn 尚未结束。冷 Broker 可以在原 worker 仍执行时接管，看见旧执行快照或短暂断连不能当成失败并重做。受影响路径继续向原 worker 对账；只有 Harness 将结果写入原日志并核原 prompt、checkpoint、activation 后才撤掉恢复阻断。作者路径核对模拟 Broker 更换后原有 Turn 最终收敛及单次受测动作，不证明原 worker 丢失也能继续或所有外部工具 exactly-once。

同一发布的 [#18557](https://github.com/QwenLM/qwen-code/pull/18557) 是互补分支：兼容 Harness、Session Store 和默认关闭的设置齐备时，首次接纳在同一事务移交 dispatch lease，后续按已提交事件推进。显式结束标记区分已停驻和恢复受阻，Turn 终态仍另据对应事件；取消则收回移交。作者列出 H2 和局部 TS 测试，明确未跑设计中的整套多进程/故障/负载验证。这个版本不能替代默认流路径或 Ch84 既有的权威状态与对账条件；不引入另一个知识 owner，也不声称已验证线上交付。

### [Kimi Code Desktop 1.6.0 canary a6ac07d](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.6.0-canary.20261128032404-a6ac07d)

桌面预发行 API `published_at=2026-11-28T03:32:26Z`；[固定提交对照](https://github.com/MoonshotAI/kimi-code/compare/5304618...a6ac07d) 的 `.changeset/restore-loop-tool-baseline.md`、journal、toolSelect 和配套测试明确变化：没有显式 `initialTools` 覆盖时，已记录的启动工具基线按会话记录恢复，不以当前连接重新筛选，继承的 subagent 基线也不再重复持久化；旧记录缺基线才退回按初始目录及策略重建。相邻的 [#5658](https://github.com/MoonshotAI/kimi-code/pull/5658) 另对 live 和 resume 发送的工具结果添加回归，不把该提交当发行日。受测首轮比较工具名，不单独证明所有 schema 字节相同；恢复的是模型可见工作状态而非实时授权，已禁用能力仍不能执行。保留预发行取舍，不授跨环境恢复、MCP 连接完全就绪或通用缓存命中。

### [Pydantic AI v2.77.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0)

GitHub `2026-11-27T23:32:31Z`、PyPI wheel `2026-11-28T00:01:23.305578Z` 均属北京时间 11-28。对应 [#14086](https://github.com/pydantic/pydantic-ai/pull/14086) 方法和 mocked transport 配对：三类受影响 adapter 在供应方终止事件未到时，最后仍能出现一个 `incomplete` 快照；流迭代停止与结果完成已不能通过同一个标志判断。这里采用状态与消费语义，不将其解释为当场自动重放或抛错；下一次 Anthropic 请求的线程续接确实可能改变，OpenAI Chat Completions 等其他适配器也不获此保证。Ch84 采用“终态由对应协议证明，展示方不能替上游签字”，不仅是枚举更名。

本版的 [#11454](https://github.com/pydantic/pydantic-ai/pull/11454) 还将压缩提成显式请求、开闭事件和模型能力判断，而非在消费方猜历史何时变化。[#12655](https://github.com/pydantic/pydantic-ai/pull/12655) 的摘要器自动触发分支，对指定异常撤销本次摘要并保留输入历史；配置的 `FallbackCompaction` 则可尝试下一种实现，包括截断。直接压缩可继续抛错，预算超限和程序错误不被无差别吞掉，失败请求仍计费。作者记录测试与 mock 不替真实 provider 能力验收。昨天的“归档读口与短历史分开”负责保存的对象，本次压缩状态/失败形状按具体发布保留，不再重写 Ch75。其余发布兼容项不拿来给流修复加分。

### [openset-llm v0.3.4](https://github.com/opensetlabs/openset-llm/releases/tag/v0.3.4)

正式发布时间 `2026-11-27T20:06:33Z` 属北京时间 11-28。新安装包/镜像不改变 engine、模型或速度；只核 [#139](https://github.com/opensetlabs/openset-llm/pull/139) 的误测条件。原基准若请求失败后重启该 arm，已退出的 launcher 可能留存旧 HTTP 子进程；修订在启动替代实例之前清理旧组，并不为每个短暂请求失败都重启。作者用真实本地进程、HTTP 失败及替代实例验证正反分支，不用模型做吞吐对照。它支持把反例纳入端侧测量验收，不支持上一版速度数字已偏、现版更快或任意部署无资源串扰；不再重写已知进程生命周期与评测环境隔离原则。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能、安全保证。仅在下列条件满足后定点重开。**

- Google Papers 年级目录与 Meta FAIR 旧目录都不能恢复 11-28 可核日切片；待官方可按日控制的列表或有可靠日期的具名作者稿，只补相关切片。特定 Google/OpenReview 家族仍按用户停查，不用镜像替代。
- 腾讯混元只有用户明确解除停查，才核官方「全部」目录和 11-28 具名原件；无替代入口。

窗外：DeepSpeed 0.20.2 与 Qwen 这条截止后的 nightly 归 11-29 的公开日，不进入本日报或以 11-28 为末日的 Weekly；arXiv 延期按实际公告确认。

## 6. 复核

复核者：`/root/nov29_audit`

结论：通过

独立复核重开 12 个官方目标日公告，逐项核 4 个候选的发行日、精确实现、受影响合同和 Books 处置。抽检同工件包装、日期越界、无技术增量与内部评估，未重扫所有历史目录。修正了 Qwen 的停驻/恢复阻断标记、Pydantic 摘要失败回退和线程边界，以及 Kimi 预发行的工具基线与执行权限分责。独立读回 Ch84 的新增段及连接、展示和任务状态两侧论证，无删除旧内容。

V3 结构校验与 `git diff --check` 通过；没有运行上游测试。定时运行未增加跨模型复核。
