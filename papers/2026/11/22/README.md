# Daily Research — 2026-11-22

**规范：** V3
**窗口：** 2026-11-21 ～ 2026-11-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T11:02:29+08:00

## 1. 结论

本窗核到三项工程差额。VeOmni 把专家激活传入不同执行后端：保留数学语义与精度的退路才是兼容，悄悄取消 QAT/FP8 则不是。Qwen Code 将接单与实际结算分开，同一会话的重试也要认清是哪次执行的结果；闲置托管会话则按持久状态而非进程内缓存决定能否恢复。MiMo-Code 的案例提醒我们，Agent 界面卡住不一定是模型慢：共享进程中，列表查询和序列化大字段也会拖住正在进行的会话。

本次 3 个新增候选家族，2 项针对正确性或兼容变化深入审阅，1 项完成标准审阅。三项均仅报告，未修改 Books；另有 1 项既审事件补得更精确的日期证据，不重评。arXiv 目标日的 12 个官方分类页均为零；独立论文目录及平台限制见 §5，不能外推为全来源零遗漏。

## 2. 来源覆盖

窗口为 `2026-11-20T16:00:00Z ≤ t < 2026-11-21T16:00:00Z`，只作日期归属换算。实际扫描限模型与多模态、后训练、GPU 执行和 Agent 生命周期相关的近窗公开事件；GitHub `pushed_at` 只作导航，`published_at` 与 `merged_at` 分别证明 release 公告和默认分支合入，不等于论文首公开。表中未列周频组；按需只定点打开已触发的 ATLAS 原件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)、[Safety & Alignment](https://openai.com/safety-alignment/)、[News RSS](https://openai.com/news/rss.xml)；RSS 核最新研究条及 11-20 GMT 相邻条。防护披露同 GUID 的 `pubDate` 为 `Fri, 20 Nov 2026 10:00:00 GMT`，北京 11-20；另有客户案例与药化评估，不计入本窗。 | 已检查 | 无；不以转载、社媒转发推迟正文日期。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) Most recent 首项 11-17、次项 11-16，查到 11-13；[News](https://www.anthropic.com/news?subjects=announcements) 查近窗 11-20 IPO closing 为公司公告，不是研究贡献。 | 已检查 | 无。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)→[News](https://deepmind.google/blog/) 第一页的 11 月模型/研究卡片，追原活动页至最晚 Neon、Genie 4 均 11-18；[选编 Publications](https://deepmind.google/research/publications/) 上沿 10-27。[Research 十一月 Blog](https://research.google/blog/2026/11/)由 Duplex 到 11-19 量子游戏；以 [Research RSS](https://research.google/blog/rss/) 定点确证 Duplex 北京日期，复用已审事件。[Google Research Pubs](https://research.google/pubs/)首屏 1–15、语言模型/Agent/硬件迁移补检，定点追 ATLAS。 | 受阻 | Blog 和 DeepMind 已作相关近窗检查；独立 Pubs 不提供可信的日切片，ATLAS 原件与日期见 §5。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)的 What’s New 上沿 10-12；[研究博客 MSL](https://research.meta.ai/)上沿 11-09 Ember、次为 11-06；[FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)仅首屏与目标日期/模型主题定点补检，日期混排且含非 FAIR 条目。 | 受阻 | 研究/博客未见本窗相关稿；独立 Publications 没有可核的当日视图。 |
| SRC-QWEN | [旧站](https://qwenlm.github.io/)迁移公告指向新站；[英](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)/[中](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)各 41 条，两版最新 Qwen4-Max 均为 `2026-11-16T10:00:00+08:00`。[源码组织](https://api.github.com/orgs/QwenLM/repos?sort=pushed&direction=desc&per_page=12)首 12 仓；[Qwen Code releases](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=20)按发布时间重排，跨过窗口两端，归窗为 v0.28.3、preview、nightly（一家族）。[Qwen-Live-Harness](https://github.com/QwenLM/Qwen-Live-Harness/releases)是 9 月已有仓，release 停于 09-21，目标窗默认支提交查询为空。 | 已检查 | 无；不把仓库 push 或下个北京时间日期才发布的 nightly 纳入。 |
| SRC-DEEPSEEK | [动态/研究](https://www.deepseek.com/news/)上沿分别 09-10、06-24；[API Change Log](https://api-docs.deepseek.com/updates/)上沿 11-13；[代码组织](https://api.github.com/orgs/deepseek-ai/repos?sort=pushed&direction=desc&per_page=12)首 12 仓，按推送降序最晚 chat-demo 为 11-20 08:48 UTC，次为 DeepEP 11-20 02:11 UTC。 | 已检查 | 无。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)上沿 2025-11-07；[研究目录](https://www.kimi.com/blog/)上沿 K3.1 Pro（2026-10-24）。[组织](https://api.github.com/orgs/MoonshotAI/repos?sort=pushed&direction=desc&per_page=12)首 12 仓，从 kimi-code 下一项回到 11-18；[releases 第 1 页](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=20)按发布时间重排，[第 2 页](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=20&page=2)上沿退至 11-13，归窗仅一个 Desktop canary。 | 已检查 | Canary 对应 [83e4dde](https://github.com/MoonshotAI/kimi-code/commit/83e4dde93453dd22e89da03d2c96d84999e7d0c2) 的变更仅为审阅流程说明，release 仅记录构建与 CDN 仍待手动发，不是新机制或正式客户端上线。 |
| SRC-TENCENT-HUNYUAN | 复用[已记录的平台 Stop](../_sources/daily-20261121/OFFICIAL.md)：官方 Research、“全部”分区、组织与 T1 等受限路径本次不访问、不重试、不换入口或工具。 | 受阻 | 不能判定本窗的混元官方目录命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与[发布说明](https://docs.z.ai/release-notes/new-released)查上沿到 08-26、下一项各为 08-14/08-18；[zai-org](https://api.github.com/orgs/zai-org/repos?sort=pushed&direction=desc&per_page=12)首 12 仓上沿 zcode-plugins 11-20 07:58 UTC，次项 ZCode 11-16，均早于窗口。 | 已检查 | 无。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)上沿 11-09，[论文目录](https://seed.bytedance.com/en/public_papers)按日期第一页上沿 10-25；[组织](https://api.github.com/orgs/ByteDance-Seed/repos?sort=pushed&direction=desc&per_page=12)首 12 仓只有 VeOmni 当窗，下一仓 11-20 08:30 UTC；VeOmni 首 5 个 release 上沿 09-30，默认支窗口查询只回 #1480 的合入。 | 已检查 | 无；不把合入记作新 tag。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)头三项为 11-11、11-09、11-05；[ERNIE releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=5)完读唯一旧发布 `ernie-4.5`。 | 已检查 | 无。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/) Papers 上沿 06-29，Blog 上沿文章 [Tool-Call Repetition](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)为 09-27；[组织](https://api.github.com/orgs/XiaomiMiMo/repos?sort=pushed&direction=desc&per_page=12)首 12 仓仅 MiMo-Code 推送在窗，查 release 四项最新 11-13，默认支窗口查询仅 #2859。 | 已检查 | 无；不把合入冒充安装包发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)研究目录最晚显示 11-20，英文日期字段 `2026-11-20T06:41:45.466Z` 早于窗；只核日期与目录身份，不打开该篇安全题材正文。Agent Tech Blog 指向 [Code Research](https://code.minimax.io/docs/techblog)，上沿 11-17；[组织](https://api.github.com/orgs/MiniMax-AI/repos?sort=pushed&direction=desc&per_page=12)首 12 仓最新 11-20 12:04 UTC，OpenAgentCore release 上沿 11-07。 | 已检查 | 无；窗口外的安全题名不作能力或安全证据。 |
| SRC-ARXIV | [官方公告节奏](https://info.arxiv.org/help/availability.html)：周日至周四 20:00 美东发公告；周五标题批次如 [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-20) 对应北京时间周五，不在本窗。逐页实核 [CL](https://arxiv.org/catchup/cs.CL/2026-11-21)、[LG](https://arxiv.org/catchup/cs.LG/2026-11-21)、[DC](https://arxiv.org/catchup/cs.DC/2026-11-21)、[AI](https://arxiv.org/catchup/cs.AI/2026-11-21)、[CV](https://arxiv.org/catchup/cs.CV/2026-11-21)、[RO](https://arxiv.org/catchup/cs.RO/2026-11-21)、[AR](https://arxiv.org/catchup/cs.AR/2026-11-21)、[PL](https://arxiv.org/catchup/cs.PL/2026-11-21)、[OS](https://arxiv.org/catchup/cs.OS/2026-11-21)、[PF](https://arxiv.org/catchup/cs.PF/2026-11-21)、[IR](https://arxiv.org/catchup/cs.IR/2026-11-21)、[MA](https://arxiv.org/catchup/cs.MA/2026-11-21)。十二页各返回 `Total of 0 entries for Sat, 21 Nov 2026`，无分页；因此无本日官方批次可作主题筛选，不用 submitted-date 查询把未公告入池。 | 已检查 | 无；不外推到其他预印本入口或独立发布。 |
| SRC-OPENREVIEW | 只从 Google 的 [ATLAS](https://research.google/pubs/atlas-automated-tco-oriented-llm-migration-with-agentic-systems/) 详情追唯一原件 ID `belb8ACgYV`；首次有界 API/forum 检查都明确返回平台 challenge，随即停止，未请求 PDF、未转其他路径。 | 受阻 | 无可用的作者正文及足以判落窗的公开日期；同一缺口见 §5。 |
| 表外：[Hugging Face 作者发布](https://huggingface.co/blog/harness-adapters-at-scale) | 用 `harness adapter`、`AsyncGRPOTrainer` 在窗口边界恢复到作者文章及两个同家族变更。[主文](https://huggingface.co/blog/harness-adapters-at-scale)的 `datePublished=2026-11-20T00:00:00.774Z`，窗外；窗内 [LoRA 卡](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted/commit/7d42b11)仅 README 一行，[GGUF](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF/commits/main) `19980ce` 加已有 pi 模型的合并 Q8_0 产物，不包含新增对照或模型机制。 | 已检查 | 无；不把研究正文、模型卡更新与同模型部署格式作三篇候选。 |
| 补检：[主题与日期索引](https://www.google.com/search?q=after%3A2026-11-20+before%3A2026-11-23+LLM+inference+training+agent+model+research) | 只取目标日期相邻索引首批可见结果，分 LLM/推理/后训练、模型/多模态、Agent 与可靠性，及机构/具名候选精确查；线索回作者页或官方 RSS，停止于已知的时间边界与归属。 | 已检查 | 不保证索引召回；周频材料未拓扫，第三方时间与摘要不是采用依据。 |

去重补证：[Google Duplex 架构披露](https://research.google/blog/how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini/)页面显示 11-20；[官方 RSS](https://research.google/blog/rss/)同 GUID 的 `pubDate` 是 `Fri, 20 Nov 2026 23:30:30 +0000`，换算北京时间 11-21 07:30:30。这是本窗事件的时区校正，不是再发布或产品首发；复用[已有效审阅](../21/README.md#how-google-duplex-evolved-to-also-call-businesses-for-you-in-gemini)，本报告不重复列项、评分或采用。正文披露的范围是统一多模态语义/规划，同时保留声学和轮次节奏辅助；无隔离的收益对照，不能推广到其他语音 Agent 的 SLA。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [VeOmni #1480：routed experts 的激活与 EP 执行](https://github.com/ByteDance-Seed/VeOmni/pull/1480) | 2026-11-21 | 同精度融合后端可退到参考实现；若回退会取消量化语义则拒绝，并修正 EP 中全局 expert id 与本地分片的错配；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Qwen Code v0.28.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3) | 2026-11-21 | 稳定版交付按 attempt 关联的权威结算，并在既有挂起机制上加入可选的 MCP parking；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限本次版本增量，既有挂起与流占用不重评 |
| [MiMo-Code #2859：会话列表的 brief 视图](https://github.com/XiaomiMiMo/MiMo-Code/pull/2859) | 2026-11-21 | 会话列表不需物化 prompt 等大字段；可选数据库投影保留原完整视图，让列表与并行会话状态读不再承受相同成本；2 + 2 + 1 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [VeOmni #1480：routed experts 的激活与 EP 执行](https://github.com/ByteDance-Seed/VeOmni/pull/1480)

**精确事件。** [PR 记录](https://api.github.com/repos/ByteDance-Seed/VeOmni/pulls/1480) `merged_at=2026-11-21T05:04:40Z`，[合入 `12acd6e3`](https://github.com/ByteDance-Seed/VeOmni/commit/12acd6e326f375e1c9d5b81e3cdc1f75f7ea41f9)；PR 更早公开，不把此次合入当算法首发。对照 PR 的 *Why the fallback existed*、*One expert-parallel path*、*Test / Not verified here* 与合入的 `ops/activation.py`、`moe_experts/standard/{eager,deepgemm,qat}.py`、`distributed/moe/moe_layer.py`：以前非 SiLU 容易退到绕开融合族的逐 expert 路径；现在按模型配置解析激活，EP 公用调度目标，不再让 eager 的 EP 分片被全局 expert id 索引。普通 BF16 路径不支持该激活时可委派 eager，但把 QAT 或 DeepGEMM FP8 不支持的激活改为全精度会改义，所以显式拒绝；DeepGEMM FP8 仍是 SiLU-only。激活反向用明确的 ATen 操作；有限白名单对照说明所测 BF16/FP32 梯度与参考匹配，异名近似（如 `gelu_new`）不能因同叫 GELU 就当作同一数值操作。

**限制与 Books。** 作者为 `eager/fused_triton/fused_quack`、split/merged、SiLU/GELU 添加 EP 与非 EP 的数值对照用例，另有 fallback/拒绝检查和静态断言；不能把新增测试矩阵等同于已在所有加速器运行。作者记录 ops 1161 pass / 727 skip，model 1513 pass / 3 fail（作者称旧基线同样失败）；GPU、SM90+TileLang、昇腾与 MLU 多条路径未在该环境验证。本次未跑任务质量、测耗时或复现。归属 `TRAIN-DISTRIBUTED-TRAINING`，[Ch36 的 Token Dispatch Contract](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)已分清前端布局与 EP 映射；新增实证集中在此仓的激活家族矩阵和数值兼容，保留为局部工程例，不写成任意 MoE 训练后端的新机制。

### [Qwen Code v0.28.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.3)

**精确事件。** [官方 release 列表](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=20)命中稳定版 `published_at=2026-11-21T01:45:48Z`；v0.28.1-preview.1、v0.28.0-nightly.20261120.19b31401f5 分别在 `11-20T19:20:36Z`、`11-20T22:34:18Z`，同北京日期同一家族；下一 nightly 是 11-21 22:28 UTC，窗外。11-20 的[原 nightly](../20/README.md#qwen-code-v0280-nightly20261118d9ac287c9f)已收 #17690 挂起门与 #17662 流占用；以下引用二者是为了界定新增的 attempt 结算与可选 parking，不再把已有机制视为首次实现或重新打分。当前追加 exact-tag API 受频率限制，不改变此前官方精确身份记录。

- **结算。** [#17709](https://github.com/QwenLM/qwen-code/pull/17709) 与 [#17794](https://github.com/QwenLM/qwen-code/pull/17794) 把 transport 已接收与提交/取消/审批/问答的权威效果分离。Provider 的 prompt/request 身份关联具体 attempt；迟到或未获关联的事件不能结算一个新尝试，旧审批失效不能从 transport 返回成功复活。作者报告 39 个引擎 + 16 个控制器测试（含假 provider 的迟到、乱序、重复、错误批准与在途事件）；只是这条实现链的用例，不是每个界面都切换到该控制器、也不证明线上跨故障 exactly-once。
- **挂起与恢复。** [#17690](https://github.com/QwenLM/qwen-code/pull/17690) 只在无待处理输入且工作已退出时进入闲置挂起；先关准入、收齐持有者、封 writer，再用封存 head 与已释放的 activation 状态决定恢复资格，冷开还受并发上限；不从缓存缺席推知安全或就绪。[#17749](https://github.com/QwenLM/qwen-code/pull/17749) 的 MCP parking 默认关闭，仍保留原 drain 行为；开启后只在适合的内部 storage 保留连接和租约，唤醒时先验活，外部独占 storage 不 parking。作者有状态机/本地测试，Java 新回收测试未本地运行；全栈与故障环境不能凭设计或本地结果代替。
- **同版边界。** [#17662](https://github.com/QwenLM/qwen-code/pull/17662) 的共享占用覆盖指定长连，但没有握手级预留，不能把软拒绝当绝对连接上界，其他 WebSocket 表面并不都纳入。[#17742](https://github.com/QwenLM/qwen-code/pull/17742)、[#17775](https://github.com/QwenLM/qwen-code/pull/17775) 按注册身份隔离持久投递，升级时旧账本可能留有未交接数据；这属于防御性所有权边界，不推断通用传输保证。

**Books。** `AGENT-PLATFORM` [Ch84 的界面只投影状态](../../../../books/part-07-agent/84-agent-platform.md#交互界面投影的是状态不产生完成权)与[恢复不等于读取 checkpoint](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint)已经分别解释接收与效果、writer/挂起门和持久冷开资格；本次保留稳定版证实这些工程边界的发行事实及局部取舍，不另写通用机制或认为每条可选路径均已有生产验证。

### [MiMo-Code #2859：会话列表的 brief 视图](https://github.com/XiaomiMiMo/MiMo-Code/pull/2859)

**精确事件。** [合入 `2c76c13c`](https://github.com/XiaomiMiMo/MiMo-Code/commit/2c76c13c85ef41fe206f9a54d1d0e9da97319cfb)，PR 合入时间 `2026-11-21T13:03:23Z`；没有同日正式 release。PR 的 *What does this PR do?*、*How did you verify your code works?* 与 `packages/cli/src/session/session.ts` 的 `briefColumns/listGlobal` 显示：默认 `full`、单会话读取与 SDK 返回类型不改；`view=brief` 在 SQL 选择列层跳过 `prompt`、`permission`、`revert` 与 `summary.diffs`，也不运行每行 prompt 解析，而非只在完成全查询后删响应字段。旧引擎忽略选项仍可能发送 full，客户端不能只看自己发了 brief 就保证大小或字段隔离。

**边界与 Books。** 原文一套 4.3 GB SQLite、1,228 个根会话的同库比较，查询约 90→8 ms，响应 32.3→0.57 MB；开发版焦点恢复且正在流式回复时，列表请求 2,349→108 ms，并行 `session/status` 探针最差观测 1,425→63 ms。After 来自早期默认启用相同投影的修订。硬件、重复运行/延迟分布未披露，LLM 型号、精度、输入输出 token 与 batch 不是此次查询对照的实验轴，不可外推到生成吞吐或线上 SLO。作者的测试还核了默认字段兼容、非法选项和带大字段的 fixture；报告的并行跑测试时偶发超时未归因于该改动。本次未复跑。`AGENT-PLATFORM` 是归属；这个案例支持一个产品内共进程路径的读模型选择，并非新执行或恢复机制，因此仅报告。

## 5. 缺口与下一步

无可执行待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；定点重开条件如下。

- `SRC-TENCENT-HUNYUAN`：[既有 Stop 存证](../_sources/daily-20261121/OFFICIAL.md)。没有本窗官方“全部”目录或可靠原件，不访问、不重试、也不经其它入口或工具替代；只有平台限制明确解除且原目录可用时才定点重开。
- [Google Research Pubs](https://research.google/pubs/) / [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)：现有年度/混排目录不是 11-21 可核清单。可接受带日期的官方切片，或有确切日期的具名原版/修订；只重开受影响目录与条目。另需注意 [Depth-CoT](https://research.google/pubs/depth-cot-tradeoffs-in-transformers-a-look-at-path-following/) 可在[本月早期已存目录](../_sources/daily-20261102/google_pubs_2026.raw)看到题摘，未把目录重新出现当本窗事件。
- [ATLAS: Automated TCO-Oriented LLM Migration with Agentic Systems](https://research.google/pubs/atlas-automated-tco-oriented-llm-migration-with-agentic-systems/)：官方元数据 `citation_publication_date=2026`；摘要将硬件选择、编译/运行验证纳入迁移闭环，但不足以判定实际新增机制、首公开和性能。[OpenReview `belb8ACgYV`](https://openreview.net/forum?id=belb8ACgYV) 初次定点需要平台验证（API `403 ChallengeRequiredError`、页面 `Verifying your browser`），未重试、未转 PDF 或寻找规避路径。接受有权访问后同一记录的首公开/版本日期与正文，或由作者明确同一版本且有可信公开日期的正式原件；只重开本家族。

窗外事项不阻塞本窗：Google Duplex 的时区校正已在 §2 留证供跨日合并去重；不修改原日报或把旧结论搬入新候选表。

## 6. 复核

复核者：root（非作者）。

结论：通过

实际核三项原主档的公开事件字段、机制与限制：VeOmni #1480 的 EP/激活、精度兼容与未验后端；Qwen 稳定版回执与 attempt 结算的责任、可选 parking、上次已采基础机制；MiMo 数据库投影、默认兼容和测量工作点。补明 Qwen 与 11-20 原候选的复用边界，未挪原候选或写书。独核代表性排除 OpenAI 官方 RSS 旧日条、HF 作者原稿与后部署格式；核 arXiv CL/DC/CV 三个零公告代表页及其余实查记录。实际受限的 ATLAS 精确原件、动态目录和规定不复访的入口均不给正面采用。报告 V3、相对链接和范围差异校验通过，未自行复现实验。
