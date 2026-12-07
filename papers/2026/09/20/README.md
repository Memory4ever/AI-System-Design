# Daily Research — 2026-09-20

**规范：** V3
**窗口：** 2026-09-19T09:00:00+08:00 ～ 2026-09-20T09:00:00+08:00
**窗口说明：** 按用户授权保留原窗口、原候选日期及原有效证据，只补前一北京时间完整自然日的漏项，不重跑整日。
**补充窗口：** 2026-09-19 ～ 2026-09-19
**冻结候选日期：** [补查前原档案](../_sources/daily-20260920/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:10:00+08:00

## 1. 结论

09-19 自然日的 arXiv 官方十二类无新公告批；四项补查增量来自工程原件：Qwen Code 让工作流恢复不再把无 journal 当成首次运行，稳定版另把停止某个工作区和确认资源释放分开；Kimi Code 纠正切到小窗口后摘要请求先超窗的问题；MiMo-Code 明确同会话子 Agent 的恢复资格与失败终态；MiniMax Code 披露历史提交与交付回执的运行机制。四个新家族不改原有两项 UniRL；本次不改 Books，增量已通过独立终审。

原滚动窗仍保留 5 个已处分家族（2 个 UniRL 深审及 Books 写回、3 个 MiMo 工程改动关闭）；旧两项分别写回第 51 章的引擎配置契约、第 36 章的权重发布与部分失败边界。现表合计 6 个候选家族，其中 4 项为自然日补查独有，三份 Qwen 制品只计一个家族。原稿、[screening ledger](../_sources/daily-20260920/screening-ledger.md)、[closure locators](../_sources/daily-20260920/closure-locators.md)、[evidence notes](../_sources/daily-20260920/evidence-notes.md) 和 [Books queue](../_sources/daily-20260920/books-queue.md) 保留；新增原件和停止点见[补查记录](../_sources/daily-20260920/SUPPLEMENT_20261121.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原 Research 检查；[官方 RSS](https://openai.com/news/rss.xml)补到 09-19 前后日期，1,421 条索引目标日无条目 | 已检查 | 无 |
| SRC-ANTHROPIC | 官方 Research 与本日定点检索，09-17 条目和 09-23 后续属生物建模范围且不在本日 | 已检查 | 无具名新增 |
| SRC-GOOGLE-AI | DeepMind Research/Google Research 原目录，并以两官方 RSS 核目标日；仅物流实例生成命中 | 已检查 | 范围外，未入选 |
| SRC-META-AI | Research Overview 可见，Publications 入口返回不可用；日期定点检索无可核日级目录 | 受阻 | 不确认 09-19 目录零事件 |
| SRC-QWEN | 模型站相邻夹点 09-18／09-20；精确制品按前夜版→预览→夜版→稳定版停止 | 已检查 | 1 个发行家族，不重复计算 |
| SRC-DEEPSEEK | 公开 Research/News 与 V4.1-Flash 原公告附近版本定点检查 | 已检查 | 未见具名当窗增量 |
| SRC-MOONSHOT | 官方平台 Blog 与发行原件；Kimi 2.0.2 GitHub 早于 npm，两入口合一 | 已检查 | 1 个发行家族 |
| SRC-TENCENT-HUNYUAN | 原 UniRL 两个已深审核主干事件复用；动态 Research 按平台停止，不复访或改道 | 受阻 | 动态目录补窗覆盖不作断言，原 UniRL 证据不受影响 |
| SRC-ZAI | Research 日期排序首条 08-26 及 release notes 可见日期切片 | 已检查 | 未见具名当窗增量 |
| SRC-BYTEDANCE-SEED | Seed Research、VeOmni 定点与 Public Papers 首屏到 09-01；两条 09-19 目录记录指向 09-22 arXiv 公告已有家族 | 已检查 | 无独立早公开原件 |
| SRC-BAIDU-ERNIE | Blog 入口跳产品主页；定点仓库未恢复目标日前段条目 | 受阻 | 不以仓库代替历史 Blog |
| SRC-XIAOMI-MIMO | 原三项关闭保留；MiMo-Code Atom 越过目标日开始，补到主干 `50cd7139` | 已检查 | 1 个新增家族；不把定点仓库切片作网站全量保证 |
| SRC-MINIMAX | 中英文 Blog、Agent Tech Blog 09-19 正文／09-22 Testbed 夹点与具名 GitHub、npm 制品对照 | 已检查 | 1 个官方技术披露家族，非软件首次交付 |
| SRC-ARXIV | 原滚动窗 Friday batch 在 09-19 08:00 早于窗起点；补窗 09-19 十二类 Catchup 有 09-18 正常分组作对照 | 已检查 | 09-19 无 New/Cross/Replacement 公告批；不代表无人提交 |

停止点与 denominator 边界见 [screening ledger](../_sources/daily-20260920/screening-ledger.md)。官方仓库不是按 commit 数量扩池；但合同已列明的官方项目入口中出现 correctness、interface contract 或 runtime architecture 变化时，必须逐事件完成贡献判断，不能整类推迟到 Weekly。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [`fix(sglang): surface dropped rollout arguments (#392)`](https://github.com/Tencent-Hunyuan/UniRL/commit/07ac948a5d70a1a08777920fd191390fc0556ac2) | 2026-09-20T01:27:56+08:00 | framework→engine 配置适配不能静默丢弃目标版本未知键；新增显式差集、默认告警与可选 fail-closed；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)（已落实） |
| [`feat(vLLM): support direct vLLM TP rollout engine and vLLM native IPC weight sync (#480)`](https://github.com/Tencent-Hunyuan/UniRL/commit/a77575acaaf3ed54386b866747dda2a22d5b6b0c) | 2026-09-20T02:03:00+08:00 | 在 FSDP producer 与 vLLM TP receiver 布局不兼容时发布 canonical full tensors，由 receiver-native loader 完成 TP slicing/fusion；加入 manifest、receipt、版本与 poison/fail-stop；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)（已落实） |
| [Qwen Code 0.24.1 发行家族](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.1) | 2026-09-19 | 预览纠正无 journal 时假恢复；稳定版把用户授权停止、会话收尾和目标 ACP 子进程释放分别验证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：工作流和资源章已承载日志、身份与终态分责，本次记录发行约束和已测路径 |
| [Kimi Code 2.0.2](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai/kimi-code@2.0.2) | 2026-09-19 | 切到较小模型后，在首次摘要前按当前有效窗口估算并预缩历史，避免直接提交明显过长的摘要请求；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)已写更严格的完整报文窗口条件及溢出回退 |
| [MiMo-Code：cascade subagent resume and honest failure terminals](https://github.com/XiaomiMiMo/MiMo-Code/commit/50cd713989f47225cfc717868b245e1de32b35b7) | 2026-09-19 | 区分可重新受理的空闲子 Agent、仍 live/pending 的 actor 与缺状态失败；级联受理不等于任务完成；2 + 2 + 2 = 6 | 深入完成 | 仅报告：保留同会话实现边界，不扩张到分布式恢复或新增 Books 机制 |
| [MiniMax Code Is Open Source: Inside the Harness Behind a Coding Agent](https://code.minimax.io/docs/techblog/minimax-code-harness) | 2026-09-19 | 工具返回不是恢复权威；持久 mutation、回读 revision、必要投影和 ACK 分开，并限制重复提交的复用范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者原件为现有日志/回执论证提供具体实现实例，不是外部事务或安全保证 |

MiMo-Code 三个关闭 family 不进入候选表、不评分；精确版本、核心说明与语义关闭理由见 [closure locators](../_sources/daily-20260920/closure-locators.md)。

## 4. 证据与知识整合

### [`fix(sglang): surface dropped rollout arguments (#392)`](https://github.com/Tencent-Hunyuan/UniRL/commit/07ac948a5d70a1a08777920fd191390fc0556ac2)

精确 commit 的说明、实现 diff 与文档共同显示：UniRL 先从 runtime 的 live `ServerArgs` 得到允许字段，再把 intent 中既不属于 live schema、也不属于 UniRL 自有 metadata 的键识别为 dropped keys；默认记录 warning，设置 `UNIRL_SGLANG_STRICT_SERVER_ARGS=1` 时启动失败。它修正了 recipe typo 或 SGLang version skew 可被过滤后继续运行、从而让配置“看似生效”的保护行为。长期增量不是某个环境变量，而是跨 framework/engine 配置边界的版本化验证：必须区分 framework-only 键和目标 engine 未识别键，并按风险选择告警或 fail closed。

证据只证明该 commit 的 SGLang adapter 行为与随附 recipe/documentation 变更；没有独立生产事故率、跨 engine 实验或性能 benchmark。第 51 章已吸收这条 interface-contract failure mode，同时保留低风险兼容告警与严格启动拒绝的共存边界。

### [`feat(vLLM): support direct vLLM TP rollout engine and vLLM native IPC weight sync (#480)`](https://github.com/Tencent-Hunyuan/UniRL/commit/a77575acaaf3ed54386b866747dda2a22d5b6b0c)

合并 PR、精确 commit 与核心 diff 显示：producer 以 lazy canonical full-tensor stream 暴露 FSDP state，vLLM 0.27 的 native loader 拥有 TP slicing、模型特定 fusion 与 layerwise load；协议把 publication/version、physical CUDA device identity、manifest、TP receipt 与 rank consensus 绑定到一次发布。由于 receiver 是逐层原地更新，partial failure 后旧/新权重可能混合，runtime 被 poison 并 fail-stop，不回退 legacy transport 继续服务。

作者披露的可运行范围是 Qwen3-30B-A3B、single-node FSDP4 + vLLM TP4、BF16、无量化、PP1/EP1、full fine-tuning；PR 记录 compile/lint/config/protocol checks 与一次 two-rollout FSDP4/TP4 run，但 final post-squash TP4 rerun 仍待 GPU。证据不支持多节点、量化、PP/EP、LoRA、任意 vLLM 版本或原子 rollback。第 36 章已吸收异构布局交接的 owner 划分，以及非原子加载失败后的 fail-stop 边界；不能把一次受限运行写成生产就绪。

更长的实现定位与证据边界见 [evidence notes](../_sources/daily-20260920/evidence-notes.md)。

### [Qwen Code 0.24.1 发行家族](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.1)

北京 09-19 00:55 的预览引入 [#12097](https://github.com/QwenLM/qwen-code/pull/12097/files) 与 [#12159](https://github.com/QwenLM/qwen-code/commit/0417f0d2c7451e1149638ff64b9a09583a445d7b)：缺失/不可读 journal 明确拒绝恢复；存在的旧空 journal 不等于缺失，启动记录和版本来源核验把真正的中断与全新执行分开。checkpoint 暴露 interrupted，不能证明已执行操作可重放。05:59 夜版相对预览只新增已有预算的 UI 显示及构建，预览已移除的兼容事件不再计；16:18 稳定版才新增 [#12008](https://github.com/QwenLM/qwen-code/pull/12008) 的主动停止，核对预览所选会话/运行时身份后才执行，用确认的会话收尾与该子进程已释放来判断成功。部分关闭和观察超时不等资源已释放，SDK 不自动重提。测试限作者的 macOS/Node 环境和具名场景，不外推外部副作用或 SLO。Ch81 的 durable replay 和 Ch84 资源边界说明所需稳定原则；本文保留具体实现与版本条件。

### [Kimi Code 2.0.2](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai/kimi-code@2.0.2)

GitHub 20:09:15 比 npm 20:16:26 早。[#3911](https://github.com/MoonshotAI/kimi-code/pull/3911/files) 面向切换到较小模型后摘要首请求就超窗：按新有效窗口扣输出预留、系统/工具开销及摘要指令，已能放下时保留全历史，估算不足仍容许报错后缩减；窗口未知或近端单条本身过大也无强保证。作者 mock 回归覆盖这几个分支，未测真实 provider 的语义保真、前缀命中或净成本。Ch75 已以 #4456 后续纠错说明完整压缩请求的预算检查与安全裁剪阈值不是一件事；该版补作早期工程证据。

### [MiMo-Code：cascade subagent resume and honest failure terminals](https://github.com/XiaomiMiMo/MiMo-Code/commit/50cd713989f47225cfc717868b245e1de32b35b7)

官方 main Atom 与该精确 commit 一致落在北京 04:21（原滚动窗起点前）。`prompt.ts` 的级联路径只尝试同 session 非 main、空闲且有可恢复状态的 actor，live/pending 不抢占；缺 fork context 走显式失败，取消和入场超时也不会伪造成子任务完成。route 与正反例测试只支持该受限恢复路径，不给跨进程、外部事务或全部子任务完成保证。仅报告这次正确性边界，不再重复 Ch84/82 的资格与交付分责。

### [MiniMax Code Is Open Source: Inside the Harness Behind a Coding Agent](https://code.minimax.io/docs/techblog/minimax-code-harness)

09-19 技术文章 §2–4 与早一日已经可取的 0.4.12 npm 制品分开：采作者公开的设计说明，而非新软件包或桌面源码首次发布。核心是提交者先取语义快照，再持久提交并在同一会话操作序列回读，等待必要投影才 ACK；仅在操作身份与内容指纹一致时复用本进程有界记录。通知、读到子任务结果以及父 turn 成功落盘后的消费确认也并非一次原子事务。作者示例不是独立性能或安全评价；Ch84/81 已分别拥有事件权威和未知副作用的处理，只在报告留可核对的实例。

精确日期、发布对照、排除与语义边界详见[补查记录](../_sources/daily-20260920/SUPPLEMENT_20261121.md)。

## 5. 缺口与下一步

四项补查通过独立终审，无普通待办。本窗终态保留项不用于正面证据、Books 或无遗漏断言。Meta Publications 与百度历史 Blog 切片仍检索受限；混元动态 Research 是既有平台停止项，不重试、不改道，原两个 UniRL 的官方证据和书稿继续有效。定点重开条件：明确恢复访问授权且能取得同窗官方材料，或取得具名、带版本或公开日期的原件时，只重开受影响项。

终态保留项：PR #480 的 final post-squash TP4 GPU rerun 尚未完成，且现有证据不覆盖多节点、量化、PP/EP、LoRA、其他模型/TP degree 或其他 vLLM 版本。该缺口不支持任何正面性能、生产就绪、Books 扩张或“这些环境也无遗漏”的断言；只有官方补充相应 exact-version validation/artifact 时才定点重开这一 Source Family。

## 6. 复核

原报告的独立终审与 Books 写后记录见[逐字基线](../_sources/daily-20260920/baseline-before-supplement-20261121.md#6-复核)，只适用于原有效结论。

复核者：独立复核（非作者）
结论：通过

复核 09-19 周末公告无新批、实际日频来源和四项工程原件。Qwen 三制品用 GitHub 首公开时钟，不把重复分发或状态展示各列一家族；Kimi 2.0.2 精确发行已核，MiMo 子任务资格与终态不泛化，MiniMax 采用 09-19 官方目录的文章日期而非前一日 npm 上架。核对原两项 UniRL 和逐项证据、Ch75/Ch81/Ch84 的具体已有覆盖，无 Books 改动。格式、相对链接与限定差分通过；未恢复的目录不能代签覆盖完整性。
