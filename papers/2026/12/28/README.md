# Daily Research — 2026-12-28

**规范：** V3
**窗口：** 2026-12-27 ～ 2026-12-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-28T09:25:47+08:00

## 1. 结论

**答复正确，自动回报仍可能失败。** 在 MiniMax Code 的一次独立复测中，协调者追问后通过工具拿到了子任务的答案。另两次固定响应的回放都没有追问，只改变后台查询返回值的格式，自动唤醒的结果就不同。第 82 章据此补入两条返回路径的分离测试。第 25 章补入另一组对照。要测量推杯子的效果，得让推与停从同一份仿真状态出发。创作者在其中一条轨迹里改过场景，就改变了比较条件。

14 个每日来源均已处理。原始结果混有目录卡、跨版本说明、代码和社区反馈，不合计为当日论文数。[初筛记录](../_sources/daily-20261228/DISCOVERY.md)列出 8 条具名排除线索及日期与去重依据。确认入窗的 8 个唯一候选家族均已完成深入审阅，2 项整合，6 项仅报告。Google Research 论文目录的日级覆盖与 WorldClaw 2.0 独立论文各有一项外部限制。代码结论来自静态差异和测试规格，未在本地执行这些项目，复测结果按原作者归属。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 最新 9 卡 12-23 至 12-10，[RSS](https://openai.com/news/rss.xml)单份 1,492 个发布日期，最晚北京 12-23。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 最近 24/230 项 12-23 至 11-06，[Engineering](https://www.anthropic.com/engineering) 24/30 项起于 11-25，[News](https://www.anthropic.com/news) 24/297 项起于 12-21。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 论文](https://deepmind.google/research/publications/)首批 30 项 12-04 至 03-22，[博客 RSS](https://deepmind.google/blog/rss.xml) 100 项中 12-27 公告后即 12-22。[Google Research 博客](https://research.google/blog/)首批 12 条及 [RSS](https://research.google/blog/rss/) 100 条最近 12-23。[论文目录](https://research.google/pubs/) 1–15/11,932 只标年份，另核站点图与两篇原页。 | 受阻 | 限 Research 论文目录的日级覆盖，见 §5。DeepMind 公告有独立日期。 |
| SRC-META-AI | [研究](https://ai.meta.com/research/)转 [Publications 第 1 页](https://ai.meta.com/results/?content_types%5B0%5D=publication)和[第 2 页](https://ai.meta.com/results/?page=2&content_types%5B0%5D=publication)，日期连续段 12-18 至 10-14 至 09-07，另有旧卡。复查首项原文和 Blog 首页。 | 已检查 | 无 |
| SRC-QWEN | [研究索引](https://qwen.ai/research)全部首批及[中](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)、[英](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)各 42 项按 extra.date 至 12-10、11-16。[组织](https://github.com/QwenLM)近端 [Code](https://github.com/QwenLM/qwen-code/releases)首 10 个标签跨 12-28 至 12-24，[CUA](https://github.com/QwenLM/open-computer-use/releases)至 12-17。 | 已检查 | 无 |
| SRC-DEEPSEEK | [研究动态](https://www.deepseek.com/news/)上沿 09-10、04-24，[API 日志](https://api-docs.deepseek.com/updates/) 12-25、12-14。[Harness](https://github.com/deepseek-ai/deepseek-harness/releases)核 rc.1 至 alpha.2，前两条同属北京 27 日。 | 已检查 | 无 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)至 2025-11-07，[新日志](https://platform.kimi.com/docs/changelog)至 2026-11，[研究](https://www.kimi.com/blog/) 12-22 至 10-24。[组织](https://github.com/MoonshotAI)与 [Kimi Code 发行](https://github.com/MoonshotAI/kimi-code/releases)第一页跨至 12-23，窗内 3 个标签。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | [Research 全部](https://hunyuan.tencent.com/research?page=1)浏览器核 17 项至 02-03，最新 12-17。[组织](https://github.com/Tencent-Hunyuan)首批跨至 12-23，核 [T1](https://github.com/Tencent/llm.hunyuan.T1) 与 WorldClaw #8、#9、#11。 | 受阻 | 项目稿可审，News 所称 2.0 论文链接仍指旧稿，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)全部 15 条至查看更多，最新 11-22。[发布说明](https://docs.z.ai/release-notes/new-released) 8 组最新 08-26，[组织](https://github.com/zai-org)仓库至 12-25，另核 5 条反馈与修订线索。 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [模型](https://seed.bytedance.com/en/blog_list/models)与[研究](https://seed.bytedance.com/en/blog_list/research)各 12 项，上沿 12-14、07-07。[论文](https://seed.bytedance.com/en/public_papers)第 1/14 页 20/266 项 11-14 至 09-25。[组织](https://github.com/ByteDance-Seed)核 Seed-Coder 与 VeOmni。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [全部研究](https://ernie.baidu.com/zh/research/)精选 11-11，常规 18 条 11-09 至 2025-06-30。[ERNIE](https://github.com/PaddlePaddle/ERNIE)主干前 12 笔上沿 11-26，发行仅 2025-06-30。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/zh) Paper 8 条、Blog 含 More 共 15 项，具名核 09-27、09-22、06-10。[组织](https://github.com/XiaomiMiMo)活动至 12-23，核 [MiMo-Code 发行](https://github.com/XiaomiMiMo/MiMo-Code/releases)至 11-27 和本窗主干合入。 | 已检查 | 无 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog) 23、[中](https://www.minimax.cn/blog) 26 张日期卡至页尾，最近 12-22。[Agent 博客](https://code.minimax.io/docs/techblog) 10 组 11-17 至 09-19。[组织](https://github.com/MiniMax-AI)活动 3 页越窗，核 #757 原案与当窗复测。 | 已检查 | 无 |
| SRC-ARXIV | [公告日程](https://info.arxiv.org/help/availability.html)与 [12 分类查询](../_sources/daily-20261228/DISCOVERY.md)交叉核对。各类 recent 上沿、新增、跨列及修订的 new 日头均为 12-25，无 12-27 公告批次。API 补检超时，未用提交日判定。 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax Code #757 独立复测](https://github.com/MiniMax-AI/minimax-code/issues/757#issuecomment-8101225588) | 2026-12-27 | 同步工具返回可遮蔽自动回报失败，验收要隔离追问路径。2+2+2=6 | 深入完成 | 整合：AGENT-MULTI-AGENT [Ch82 协作状态](../../../../books/part-07-agent/82-multi-agent.md) |
| [WorldClaw 2.0: Agentic Generation of Interactive 3D Worlds](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pull/9) | 2026-12-27 | 从编辑资产延伸到修改脚本后重跑物理模拟，需要分清创作轮与控制步。2+2+2=6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25 可编辑场景](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Qwen Code v0.32.0-nightly.20261226.5f94f7f4](https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0-nightly.20261226.5f94f7f4) | 2026-12-27 | 重要修订，不重复评分。首次认领失败、写入遭拒和已交给 Hook 的回复需要不同恢复证据。 | 深入完成 | 仅报告：特定预发行的日志与访问规则 |
| [Qwen CUA Driver v0.33.2](https://github.com/QwenLM/open-computer-use/releases/tag/cua-driver-rs-v0.33.2) | 2026-12-27 | Windows 回退观察可取得本次操作绑定，不能据此跨快照重用元素身份。2+1+2=5 | 深入完成 | 仅报告：当前驱动回退的有效范围 |
| [DeepSeek Harness v0.4.0-alpha.3 与 rc.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.3) | 2026-12-27 | 重要修订，不重复评分。摘要同路由也可能因推理档位漂移改变请求。 | 深入完成 | 仅报告：适配器参数与编译期迁移 |
| [Kimi Code 2.11.1、Desktop 1.8.1 与 1.9.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.1) | 2026-12-27 | 重要修订，不重复评分。模型切换时重算委派提示，恢复会话时另核调用方工具来源。 | 深入完成 | 仅报告：发行分支和旧会话兼容性 |
| [MiMo-Code #2938 主干采纳](https://github.com/XiaomiMiMo/MiMo-Code/pull/2938) | 2026-12-27 | 工具列表不能代表持久记忆的读写能力或新委派的实际许可。2+2+2=6 | 深入完成 | 仅报告：主干默认值和执行分支，未证明已发版 |
| [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) | 2026-12-27 | 服务开始推出专项防护，合规任务也需单独评估误拒。1+2+1=4 | 深入完成 | 仅报告：推出范围有限，未给出误拒测量 |

## 4. 证据与知识整合

对正确性反例、发布与兼容性变化按研究合同加深审阅。WorldClaw 另核原版和书稿，因为它改变了如何设计动作对照。以下时间带 Z 时保留 UTC 原字段，候选表统一写北京日期。

### [MiniMax Code #757 独立复测](https://github.com/MiniMax-AI/minimax-code/issues/757#issuecomment-8101225588)

**一个本来要测自动唤醒的测试，为什么加一句追问就可能假通过？** [原报](https://github.com/MiniMax-AI/minimax-code/issues/757)的作者在 12-26T14:27:25Z 报告了停滞。另一位用户 bluegodg 在 12-26T19:19:53Z 给出两组新证据，新增的是能掩盖故障的通道和有控制的复测。这个判断修正了只看终答的验收方式。

- Ubuntu、Bunny TUI 0.8.5、`83d6ef8` 的四次真实模型运行中，复测者报告八次子任务轮结束均伴随警告。其中一例有两次 `task.round_ended`，没有 `task.reported`。协调者显式调用 `assignment_send` 仍取得第二轮文本并给出所需回复。该例说明同步路径可以成功，八个警告不能换算为八次漏投递。
- 另两次隔离回放使用固定模型响应、单个委派、无后续消息。只在内存中把后台查询的返回值从 `[]` 包成 `{items: []}`。前者报错且未见唤醒，后者出现回报记录、带 `task_report` 的协调者新请求和任务关闭。两条路径各一次，不估计故障率，也未验证修复分支。

[兼容层](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime-v2/src/compat/v1/runtime.ts#L890-L911)已从查询结果中取出数组，[状态服务](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime-v2/src/service/assignment/orchestration/status.service.ts#L173-L192)又解构 `items` 再调用 `some`。这解释了为什么没有后台任务也会失败。限于接入该兼容实现且实际检查后台工作的分支。[轮结束](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime-v2/src/service/assignment/orchestration/report.service.ts#L508-L546)可以先记账，随后[回报判定](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime-v2/src/service/assignment/orchestration/report.service.ts#L725-L765)在入批之前失败。[显式发送](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/agent-tools/src/desktop/local-assignment-tools.ts#L613-L655)则可经[基础适配器](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime/src/runtime/mavis-tool-adapters.ts#L219-L277)直接等待文本。

反过来，单独缺少 `task.reported` 也不能断定协调者未收到。忙碌时可延发，[提交](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime-v2/src/service/assignment/orchestration/report.service.ts#L889-L943)取得 turnId 后才[写确认](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/local-runtime-v2/src/service/assignment/orchestration/report.service.ts#L990-L1039)，该写入本身也会失败。故需同时核对任务身份、[唤醒原因](https://github.com/MiniMax-AI/minimax-code/blob/83d6ef829e74471eef2ab0adfac9fad361c71967/packages/harness/src/agent-host/preparation/turn-wake-reasons.ts#L230-L239)与实际输入。Ch82「Coordination State」已区分入队、收悉和处理，这次在 Async-RBench 段后补入双路径对照和确认时序。没有从外部复测推导恰好一次投递保证。

### [WorldClaw 2.0: Agentic Generation of Interactive 3D Worlds](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pull/9)

[公开 PR 的元数据](https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pulls/9)为 12-27T15:56:38Z，含[唯一提交](https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pulls/9/commits) `cd13e98`。项目稿于北京 27 日已可读，合入 web 是 28 日 00:02:54。不能从 PR 创建时间反推 Pages 部署。以下仅用[当时公开的 §03 Method](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/blob/cd13e98db3319ead29e20c13c3e5495c5e7cfb5d/site-v2/index.html#L382-L408)。

[1.0 原稿](https://arxiv.org/html/2608.05248v1) §2、§5 已支持可编辑网格、布局、渲染检查和局部改写，同时受制于生成代码、尺度和反复细化的成本。2.0 将角色需要做什么、在哪里做、依赖什么物体写进共享脚本。第 *k* 轮依据上版世界和新要求改写脚本，环境与角色一起更新。物理推进另需质量、碰撞形状、关节和控制量。第 *t* 步由 MuJoCo 推进位置和速度，Blender 在原网格上回放。

区别决定能做哪种比较。改写剧本、挪动物体再重跑适合创作，但归因动作效果须保持场景、初态、物理参数与后续控制规则一致。第 25 章原有资产生成段已经说明外观不能辨识摩擦，本次在其后用同一只杯子说明怎样消除初始间距这个混杂因素。该对照是书稿提出的检验。官网示例没有给出配对的接触误差、相同预算下的成功率或实机验证，不能据演示声称生成模型学得动力学。

### [Qwen Code v0.32.0-nightly.20261226.5f94f7f4](https://github.com/QwenLM/qwen-code/releases/tag/v0.32.0-nightly.20261226.5f94f7f4)

[前次稳版](../27/README.md)审的是扩展租约和调用授权。本次发行时间 12-26T22:01:31Z，[稳定版至 nightly 的差异](https://github.com/QwenLM/qwen-code/compare/v0.32.0...v0.32.0-nightly.20261226.5f94f7f4.diff)以 `b00550a` 为终点。按恢复时已经发生过什么区分三种情况。

| 观察到的状态 | 可以采取的行动 | 必须排除的情况 |
| --- | --- | --- |
| 首轮无人认领，以失败结束 | [#22654](https://github.com/QwenLM/qwen-code/pull/22654) 的 SessionRecoveryService 与 JDBC 查询检查全历史。无提交尝试、无 Harness 事件代次，且绑定和日志仍可证明是初始态时，保留失败记录，允许用户新发一轮。 | 较早轮可能已提交、日志已有执行输入或工作树准备失败都不能凭最后一条失败记录放行。没有自动重放原请求。 |
| 写入者已遭明确拒绝 | [#22495](https://github.com/QwenLM/qwen-code/pull/22495) 的 `recheckBlockedTurn` 可从持久日志重开。无进展时仅给一次换写入者的机会，后续须有已提交的消息、工具或 Hook 结果。取消另走接管。 | 该分支还检查 Hook 忙碌和 MCP 组合，无 Hook 的 MCP 会话不直接走此重建。反复被拒仍可阻塞。过期授权重取期间 [#22570](https://github.com/QwenLM/qwen-code/pull/22570) 合并并发获取，保留旧代次标识，失败恢复过期值，不延长其权限。 |
| 生成回复中断 | [#22546](https://github.com/QwenLM/qwen-code/pull/22546) 的 `hosted-model-recovery.ts` 与 `session-open.ts` 读取已保存的请求、输出和 Hook 记录，符合条件才允许重新请求。 | 尝试开始后已创建 Hook 或结果未决，旧回复可能已被消费，恢复不能改走缓存工具结果绕开限制。 |

测试覆盖首次超时、早先提交标记、工作树失败、停写重开、Hook 已启动等分支。[#22655](https://github.com/QwenLM/qwen-code/pull/22655) 只在无日志、无活动轮且整次预留闲置过期时清理认领需求。它不授权清空仍在排队的活动轮。[#22521](https://github.com/QwenLM/qwen-code/pull/22521) 针对 H2 历史页在首次读时一并打开相关表，防止混读旧进度与新正文。批量查询另有边界，[#22618](https://github.com/QwenLM/qwen-code/pull/22618) 逐目标鉴权、分页和返回错误，不给出跨会话一致快照。

另核 [#22576](https://github.com/QwenLM/qwen-code/pull/22576) 的模型路由与模拟请求。非回环 HTTP 的例外只限用户设置显式授权的精确地址和被选定的 Inbox 问答或决策，绑定通道与端点。工作区设置、默认选择、Supervisor 与会话执行不能继承。撤销与歧义有拒绝测试，不能据此认定链路保密。上述判据依赖本版存储和客户端，保留在报告中，不改 Ch81 的恢复原则，也不声称 CI、容错和性能均已验证。

### [Qwen CUA Driver v0.33.2](https://github.com/QwenLM/open-computer-use/releases/tag/cua-driver-rs-v0.33.2)

[驱动版本差异](https://github.com/QwenLM/open-computer-use/compare/cua-driver-rs-v0.33.1...cua-driver-rs-v0.33.2.diff)与 [#17](https://github.com/QwenLM/open-computer-use/pull/17) 对应 `8c618ff`，12-27T10:19:08Z 的预发行。Windows 的窗口存在，UI Automation 仍可能读不到可操作节点。`platform-windows/src/uia/mod.rs` 在完整根缓存失败后尝试轻量属性。根仍不可用时可用最多 3 秒的协作预算尝试 MSAA。若两种 UIA 遍历都无可操作元素，则只用剩余预算与 3 秒的较小值，且要求回退结果有可操作元素。这些检查无法强行中断已经阻塞的系统调用。

`tools/impl_.rs` 的 GetWindowStateTool 新增非空 MSAA 快照保留当前绑定的条件，纯观察模式除外。跨修订的 RuntimeId 稳定性仍排除 MSAA。macOS 的 `ax/tree.rs` 处理无名布局层和展示动作过滤，另有原始深度与节点上限。[验证记录](https://github.com/QwenLM/open-computer-use/blob/8c618ff6fcdf62b1244395e4284b3dd96303d72b/docs/histories/2026-12-27-release-0.33.2-preparation.md)只支持其列出的本地与交叉编译检查，未覆盖目标 Windows 弹窗和真实 Electron 窗口。Ch78 的 GUI 段已要求按当前观察解析操作目标，此处只保留该驱动的回退约束。

### [DeepSeek Harness v0.4.0-alpha.3 与 rc.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.3)

[alpha.2 原记录](../27/README.md)讨论何时压缩。这次要问的是，复用同一段消息和工具列表，摘要请求为何仍可能改变前缀条件？alpha.3 发布于 12-26T16:13:57Z。[前后差异](https://github.com/deepseek-ai/deepseek-harness/compare/dsh-v0.4.0-alpha.2...dsh-v0.4.0-alpha.3.diff)显示原先已有消息回放，新加的是[推理档位选择](https://github.com/deepseek-ai/deepseek-harness/blob/aea4633933c8dbe57e6f1dec92d368e28f117ce4/packages/compaction/compaction-basic/src/summarizer.ts#L177-L237)。最新会话请求头里的 provider 和 model 须同时匹配摘要路由，目标能力还得列出原档位，才会显式传入。

[测试规格](https://github.com/deepseek-ai/deepseek-harness/blob/aea4633933c8dbe57e6f1dec92d368e28f117ce4/packages/compaction/compaction-basic/tests/compaction-basic.spec.ts#L3244-L3320)用脚本适配器比较同路由 max 覆盖默认 high、异路由不传与无档位回落 high。[运行时](https://github.com/deepseek-ai/deepseek-harness/blob/aea4633933c8dbe57e6f1dec92d368e28f117ce4/packages/llm/llm/src/index.ts#L915-L946)可填默认值，[序列化](https://github.com/deepseek-ai/deepseek-harness/blob/aea4633933c8dbe57e6f1dec92d368e28f117ce4/packages/llm/llm-deepseek/src/serialize.ts#L147-L156)对 off 才关闭 thinking。省略和关闭有不同含义。[非头部压缩、换路由或截短工具结果](https://github.com/deepseek-ai/deepseek-harness/blob/aea4633933c8dbe57e6f1dec92d368e28f117ce4/packages/compaction/compaction-basic/README.md#L267)限制可比范围。发行说明将此前的问题关联到提示缓存，但上述规格只检查客户端参数，无法识别服务端缓存键或测得命中收益。

[迁移指南](https://github.com/deepseek-ai/deepseek-harness/blob/aea4633933c8dbe57e6f1dec92d368e28f117ce4/docs/upgrade-guide/v0.4.0-alpha.3/llm-type-map-declarations/guide.zh.md#L12-L34)把 MessageSourceMap 模块增强统一到 `@deepseek-ai/dsh-llm/types`，避免混用入口丢失声明，不改运行时日志格式。[rc.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-rc.1) 在 16:14:27Z 发布，说明汇总自旧版 rc.5 的改动。[相邻完整差异](https://github.com/deepseek-ai/deepseek-harness/compare/dsh-v0.4.0-alpha.3...dsh-v0.4.0-rc.1.diff)中 473 份清单只改版本，另 4 份为欢迎语和配套验证，不再增加压缩机制。仅保留这版兼容性事实，不向 Ch45 或 Ch75 添加通用命中规则。

### [Kimi Code 2.11.1、Desktop 1.8.1 与 1.9.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.1)

[前次记录的稳定版](../24/README.md)涉及 MCP 分页，本次要分清随请求变化的提示与已保存的会话配置。CLI 与 [Desktop](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.1) 分别于 12-27T08:00:05Z、08:06:04Z 发布，同指 `bb7aaad`。[#7334](https://github.com/MoonshotAI/kimi-code/pull/7334) 与[稳定版差异](https://github.com/MoonshotAI/kimi-code/compare/%40moonshot-ai%2Fkimi-code%402.11.0...%40moonshot-ai%2Fkimi-code%402.11.1.diff)显示，主 Agent 从静态模板移出一段委派提示。[请求期解析器](https://github.com/MoonshotAI/kimi-code/blob/bb7aaadbc5bc666ec0753274acc8097ed8203462/packages/agent-core-v2/src/agent/loop/subagentRestrictionPolicy.ts)在存在 profile 且实际模型名精确匹配 `k3.1-pro` 或 `k3.1-pro-highspeed` 时，分别检查系统提示和 Agent 工具描述的插入位置及重复文本。切换模型再切回有请求前缀断言，这不验证模型遵从或执行端权限。

[评审的反例](https://github.com/MoonshotAI/kimi-code/pull/7334#discussion_r5064637219)是从旧会话恢复。[profileAdapter](https://github.com/MoonshotAI/kimi-code/blob/bb7aaadbc5bc666ec0753274acc8097ed8203462/packages/agent-core-v2/src/agent/loop/profileAdapter.ts#L233-L236)可以恢复旧 profile，[loopService](https://github.com/MoonshotAI/kimi-code/blob/bb7aaadbc5bc666ec0753274acc8097ed8203462/packages/agent-core-v2/src/agent/loop/loopService.ts#L692-L700)选用的工具描述也可能来自旧状态。非匹配分支原样返回，故不能承诺自动清掉旧文案，也没有所有恢复路径均受影响的实测。

同日 02:42:48Z 的 [Desktop canary](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.9.0-canary.20261227022320-5196b4b)另核[相邻源树差异](https://github.com/MoonshotAI/kimi-code/compare/be117e0...5196b4b.diff)。在 `sessionLifecycleService.ts` 与 `sessionMcpService.ts` 中，恢复打开的会话时不提供列表会保留调用方服务器，显式传空数组会清空调用方这一来源。测试从 old、kept 换到 kept、new 再到空，未承诺清空其他来源。截断工具卡改为显示失败也不能证明外部动作已撤销。`provider/kimi/errors.ts` 仅把命中特定上下文长度文案的认证类 401 分到上下文溢出，其他 401 仍有认证失败对照。这里只说明该源码树，不推断桌面包启用了全部 CLI 路径或已分发给用户。Ch78、83 的授权与连接职责未变。

### [MiMo-Code #2938 主干采纳](https://github.com/XiaomiMiMo/MiMo-Code/pull/2938)

[PR 元数据](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/pulls/2938)显示 12-24 已创建，12-27T02:29:12Z [合入 main](https://github.com/XiaomiMiMo/MiMo-Code/commit/ab58b8649af506895906ec22740ef079f9f0d5bd)。事件是项目采纳这组兼容性改变。[相对第一父的差异](https://github.com/XiaomiMiMo/MiMo-Code/compare/0be6ddd91514c906440b2c6503d3009f909efa39...ab58b8649af506895906ec22740ef079f9f0d5bd.diff)中，文件工具的 snake_case 参数和编辑默认精确匹配原已存在。调用方实际要改的是路径处理，例如 `src/tool/write.ts` 此前会把相对路径补全，现在直接拒绝。

- [总开关](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/flag/flag.ts#L264-L273)默认关闭，`MIMOCODE_ENABLE_MEMORY` 取 1 或 true 才开启。[四组测试](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/test/tool/memory-opt-in.test.ts#L17-L42)区分缺省、单开工具、显式启用和关工具。单开搜索工具无效，总开关开启后，即使关闭搜索工具也仍可能写入或建检查点。[写入许可](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/memory/write-gate.ts#L33-L35)另看 disable_write。禁写不等于禁止搜索。[压缩回退](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/session/prompt.ts#L5789-L5827)还区分写入者失败与已有检查点却插入失败，不能把所有失败都当作自动摘要成功。
- [工具注册](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/tool/registry.ts#L328-L421)将 Task 改为必须显式开启，Actor 默认开放但仍受允许列表和子代理角色限制。普通模型路径中，用户结构化点名可带来例外。[执行端](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/tool/actor.ts#L341-L358)面对未点名目标时，自主派发已关则拒绝，否则仍查权限。[内部派发](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/session/prompt.ts#L2629)另有分支。[内置说明](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/src/skill/builtin/.bundle/mimocode-docs/reference/config.md)第 37、154 行与实现口径不齐，按实现和[执行断言](https://github.com/XiaomiMiMo/MiMo-Code/blob/ab58b8649af506895906ec22740ef079f9f0d5bd/packages/cli/test/tool/actor.test.ts#L444-L499)限定结论。

这些差异影响从旧配置升级的调用方。未证实发布包采用这些默认值，不能推断所有文件写入都已被阻断。Ch77 的持久化决策和 Ch78 的调用时核权可以继续分别解释，产品开关留在报告。

### [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)

12-27 的公告正文与 [RSS](https://deepmind.google/blog/rss.xml) 一致，页面的 datePublished、dateModified 均为 2026-12-27T14:50:31.082052+00:00。因服务安全约束变化深入核查。政策段描述计划进一步明确用途限制，推出段说明当时已开始向 Carbon 和 Neon 推出专项防护。两个动词对应不同进度，不据此宣称全部账户已启用或新政策文本已正式生效。

防御性迁移、教学和验证仍在公告支持范围。文末承认合规请求可能被误拒，未给分母、前后对照、部署比例或执行层。平台侧可分别记录模型、政策版本和部署阶段，单列允许任务的误拒。这个建议沿用 Ch72 的适用范围与策略评估原则。没有把厂商预期写成效果结论或安全保证。

## 5. 缺口与下一步

本窗终态保留项仅限下列两处，不用于正面证据、Books、无遗漏断言或性能与安全保证。其余有独立原件的事件按 §4 所列范围成立。

- [Google Research Publications](https://research.google/pubs/) 的 12-27 日级切片不可恢复。年份排序、未生效的过滤与[两篇目录样本](../_sources/daily-20261228/DISCOVERY.md)均不能确定当天有哪些首发或修订。取得官方日级索引、带日期的作者公告或对应精确原文后，只重开 SRC-GOOGLE-AI 的该日论文筛选。
- [WorldClaw 的论文链接说明](https://github.com/Tencent-Hunyuan/Hunyuan3D-WorldClaw/pull/11)明确临时链接仍指向 [1.0](https://arxiv.org/abs/2608.05248)。目前无法用 2.0 独立论文核验方法细节和实验。取得带版本与首公开日期的 2.0 正文后，先核归属，再定点重开该家族的新增证据。若后来才公开，归入相应日期。项目稿的公开和方法描述已单独核实。

## 6. 复核

复核者：独立审阅代理 review（未参与报告撰写）
结论：通过

独立核对全部 14 个每日来源的入口、顺序、主题和停止位置，包括 arXiv 12 类的 24 个 recent/new 日头。首批准入校准后复核全部 8 个候选家族的日期、同族事件、证据、反例及 Books 决定，写后顺读 Ch25 和 Ch82 的改动与前后文。校正了项目稿公开与部署、合入与发行、单次真实运行与固定响应回放的区别，并将驱动绑定限定到当前快照。

逐项核对初筛记录的 8 条具名排除线索，含 GLM-OCR 两个队列故障、两项使用反馈、GLM-V 格式答复、Seed-Coder 两笔链接变动和 VeOmni 测试。另按来源、主题与日期抽查 DeepSeek 图片检索、混元 T1、Helium、Meta Curse of Corpus、ERNIE Evolve 共 5 个窗外样本。未逐项复查宽目录、普通 PR、无关代码，也未重跑厂商或社区实验。

V3 报告校验、Markdown 表格和链接检查、修改范围及 `git diff --check` 通过。9 处本地引用均可解析，151 个去重外部地址在采集或复查时可达。访问成功只证明链接可达，§5 的证据限制仍然成立。
