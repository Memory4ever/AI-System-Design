# Daily Research — 2026-09-13

**规范：** V3

**窗口：** 2026-09-12T09:00:00+08:00 ～ 2026-09-13T09:00:00+08:00

**窗口说明：** 按 2026-11-21 恢复授权，原滚动窗、既有候选与有效证据不动；仅补查前一北京时间自然日的漏源与新增事件。

**补充窗口：** 2026-09-12 ～ 2026-09-12

**冻结候选日期：** [补查前原报告](../_sources/daily-20260913/baseline-before-supplement-20260913.md)

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-11-21T22:15:45+08:00

## 1. 结论

补查新增 **1 个候选家族、标准证据审阅 1 项、Books 已有覆盖 1 项，未改书**。Qwen Code 夜间预发行锁定了同机外部程序接入会话消息的独立实现：从「内部实现自己说能互通」变为可用两种实现验证契约，但消息回执仍不是接收方处理、授权或业务提交证明。证据只限该 GitHub 版本的源码和项目测试；同版本号的独立 npm SDK 当时没有这个入口。

原滚动窗在补查前没有入选候选，旧证据和复核保留。补充窗以官方公告验证 arXiv 无新批次；这不等于所有其他来源无事件。OpenAI Cognition 是当日零点命中但已处置的客户案例；Anthropic 领导者的监督方案是本日公开，但未提供可验证的实施或评估机制。混元、Meta 历史档案及部分日期口径等限制见 §5；本次补查已通过独立终审。

## 2. 来源覆盖

原窗口覆盖见[冻结原报告](../_sources/daily-20260913/baseline-before-supplement-20260913.md#2-来源覆盖)。下表是补充窗；“已检查”仅覆盖列明的入口和停止点。[查询、原始字段和筛选记录](../_sources/daily-20260913/SUPPLEMENT_20261121.md)保留边界核对、反样本及被拒理由。未发现具体按需触发事件，不运行每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,421 条日期字段按原时区换算；只命中零点公开的 [Cognition](https://openai.com/index/cognition-devin-testing-with-astra)，同一事件已关闭 | 已检查 | 限 RSS 可见档案 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 检查日期边界；另定点复核 [Amodei 原文](https://darioamodei.com/post/we-must-pace-the-frontier) 的当日政策声明并关闭候选 | 已检查 | 无已发布的实施合同或评估交付，不能支持安全判断 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)与[Google Research Publications](https://research.google/pubs/)定向基础模型与系统；两份 RSS 各 100 项无当日事件，TimesFM-3 官方稿 08-31 | 已检查 | RSS 不代表论文目录，部分目录不能日级穷举 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)当前可读；补核链接下的 Publications、Blog 可见卡片及日级站点检索 | 受阻 | 无可枚举的当日出版档案，不能证明零事件 |
| SRC-QWEN | [研究目录](https://qwenlm.github.io/)迁移后的公开条目和官方模型列表；以 [CLI npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)、[SDK npm](https://registry.npmjs.org/@qwen-code%2Fsdk) 和相邻 GitHub release 对准本日 1 个 release 家族 | 已检查 | Qwen News 的历史日级可查性有限；独立 SDK 版本不能从 nightly 源码版本号推断 |
| SRC-DEEPSEEK | 官网与[更新日志](https://api-docs.deepseek.com/zh-cn/updates/)的 9 月切片；V4.1 Flash 官方 09-10，09-14 API 路由是另一个日期 | 已检查 | 限官网公告与更新日志 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[官方更新](https://www.kimi.com/code/docs/kimi-code/whats-new.html)从 09-11 模型接入至 09-14 CLI；[npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)无本日新制品，定点 GitHub release 的停止页见记录 | 已检查 | 按可识别项目/制品定点，不声称覆盖全部仓库提交 |
| SRC-TENCENT-HUNYUAN | 原档案保留此前 08-28 的可见记录；本次按停止指示未复访混元动态入口，也未查替代路径 | 受阻 | 外部保留项；不把此前状态用作本日证明 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 `GLM-5`、`GLM-V`、`ZCode` 定点发布；Research 可见最新 08-26、ZCode 最早 release 09-24 | 已检查 | 限列明的目录和 release，不把社区活动当研究发布 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)倒序跨 09-19/09-01；VeOmni release 跨 09-30/09-09，Triton-distributed 可见发行为 2025 | 已检查 | 限相关研究/技术卡片及列明 release |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和 Research 可见动态跨 11-05/05-09；[ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)仅 2025-06 一项 | 已检查 | 限官方可见档案 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)的 Paper 日期最晚 06-29；MiMo-Code tags 跨 09-22/09-02，定点模型 release 未见当日项 | 受阻 | Blog 若干卡片无稳定日级字段，无充分证据将其归于本日或排除 |
| SRC-MINIMAX | [中英文 Research/Blog](https://www.minimax.io/blog)及[日期化 Agent Tech Blog](https://code.minimax.io/docs/techblog)最早可见 09-19；`minimax-code`/`OpenAgentCore` release 查至第 3 页无更多记录 | 已检查 | 当前公开目录可见停止点不代表历史全档 |
| SRC-ARXIV | [官方 09-12 Catchup](https://arxiv.org/catchup/cs.CL/2026-09-12) 的 12 个登记分类均返回目标日且无公告分组；09-11 同接口阳性对照三组皆有 | 已检查 | 仅官方公告；不按提交日搬移或复读上一批次 |

## 3. 候选与判断

原表空，无历史候选日期、评分或 URL 发生修改。下表只计补充窗新发布事件；同仓库此前的不同版本与本次 CLI/npm 同版本不叠计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code nightly `v0.23.3-nightly.20260911.aaa6a32aae`](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3-nightly.20260911.aaa6a32aae) | 2026-09-12 | 为先前只能靠内部实现或第三方手写的同机协议提供独立源码实现、双向兼容检查和有界消息回执；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-MULTI-AGENT` [Ch82 · Message 不是 State](../../../../books/part-07-agent/82-multi-agent.md#message-不是-state) |

## 4. 证据与知识整合

### [Qwen Code nightly `v0.23.3-nightly.20260911.aaa6a32aae`](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3-nightly.20260911.aaa6a32aae)

GitHub 实际发表时间 `2026-09-11T22:05:55Z` 是北京时间 09-12 06:05；同提交的 CLI npm artifact 06:20 才上线。本条是**发行事件**，不把此前已公开的 [#11560](https://github.com/QwenLM/qwen-code/pull/11560) 机制宣布为本日首披露。精确 tag 的 [SDK manifest](https://github.com/QwenLM/qwen-code/blob/881b35c3dd426822dbfcf01e569897edc4da8815/packages/sdk-typescript/package.json) 含 `./peer` 入口，但此前 npm `@qwen-code/sdk@0.1.12` 的 manifest 没有，不视为独立 SDK 已发行或已安装验证。

旧设计以同一 CLI 实现验证自己，足以服务自有会话，但无法证明书面协议足够让外部程序互通。[精确版设计 §Problem、Design、Verification](https://github.com/QwenLM/qwen-code/blob/881b35c3dd426822dbfcf01e569897edc4da8815/docs/design/2026-09-10-peer-endpoint-sdk.md#design) 引入独立 Node 侧实现，不把内部 core 包成 SDK；注册/发现、inbox、消息对账在两个实现间分别过一遍。[Conformance tests](https://github.com/QwenLM/qwen-code/blob/881b35c3dd426822dbfcf01e569897edc4da8815/packages/sdk-typescript/test/unit/peer/conformance.test.ts#L140) 用真实 core 模块和 SDK 在同一测试进程做双向发现、发送和回执核对，作者 PR 附局部测试结果；未独立运行测试，无吞吐、延迟或生产故障数据。所得是具名的接口互操作证据，不是运行 SLO 或安全保证。

[协议 §5](https://github.com/QwenLM/qwen-code/blob/881b35c3dd426822dbfcf01e569897edc4da8815/docs/users/features/cross-session-protocol.md#5-the-delivery-status-frame) 中，CLI 侧 `delivered` 指进入模型队列，不证明已读；[SDK 入口](https://github.com/QwenLM/qwen-code/blob/881b35c3dd426822dbfcf01e569897edc4da8815/packages/sdk-typescript/src/peer/endpoint.ts#L778-L800) 在调用消费方前回执，有处理器才接受，[测试](https://github.com/QwenLM/qwen-code/blob/881b35c3dd426822dbfcf01e569897edc4da8815/packages/sdk-typescript/test/unit/peer/endpoint.test.ts#L417-L432) 还明确处理器抛错时仍可收到 `delivered`。这区分「接入/接收成功」和「业务消费完成」；有限消息缓存、同用户同机的 Unix socket 及外部消费方自担处理策略都限制适用范围，不提供跨重启的 exactly-once、不代替授权，不是远程 A2A。

Books 已有覆盖：Ch82 现有发布例已经把消息接收、验证和权威状态提交拆开，异步小节还区分入队、真正到达输入及后续副作用验收；[Ch83 的远端任务对象映射](../../../../books/part-07-agent/83-mcp.md#从调用能力到委派远端任务)只作解释边界，不让本地 IPC 冒充远端任务合同。新实物验证该局部实例，不改现有知识主张，也不把具体传输配置写进 Books。

原证据继续有效：Habitat 已由 [09-12 日报](../12/README.md) 审阅并整合到 `PLATFORM-FOUNDATIONS`，不在本日重复；Cognition 仍为客户演示而非评价机制，09-11 Friday batch 也保持当时归属。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件如下：

- 腾讯混元保留停止边界。仅在外部直接提供附正式时间的当日原件（或其官方 release/RFC）且得到重开授权后，定点核该事件；本次不复访、不换路径。
- Meta [Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)、小米 [MiMo Paper / Blog](https://mimo.xiaomi.com/) 的日级历史不能完整恢复；需要能唯一确定身份和 09-12 归属的官方原件/API 日期或当日索引，再重开相应行，不能据现有列表归零。
- Qwen News 和 Google 论文目录的访问、日期局限不影响已核实事件的处置；新的本日具名官方发布日期、原始论文或 release 才触发定点复核。Anthropic 承诺若后来形成可核的访问合同、执行记录或评估协议，应按新公开事件归档，不能回填本日为已实施。

窗外提示：下一 Qwen nightly 名称有 `20260912`，但实际 GitHub 与 npm 发布均是北京时间 09-13，留给 09-14 日报按其窗口查证，不阻塞此日。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

核查 14 个日频入口及其停止边界；官方日期页实显周末无新增批次。独立核 Qwen GitHub `09-11T22:05:55Z`、文档的双向有限验证、独立 npm SDK `0.1.12` 确无 `./peer`，也核到下一夜版在北京时间 09-13；本条只采具名发行的源码接口差额，未称业务消费或 SDK 已上线。对照 Ch82 实际正文已覆盖消息回执与权威提交，不改 Books。政策承诺、客户演示和 Google 再发布保持排除，外部限制有定点重开证据。原报告精确快照及旧处置保留，格式、链接和限定差分通过。 [冻结原报告 §6](../_sources/daily-20260913/baseline-before-supplement-20260913.md#6-复核) 保留旧窗复核，不代替本次验收。
