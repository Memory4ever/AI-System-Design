# Daily Research — 2026-12-16

**规范：** V3
**窗口：** 2026-12-15 ～ 2026-12-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T09:29:11+08:00

## 1. 结论

本窗处理 58 个唯一材料家族，其中 7 项是既有家族的重要修订，不重复评分。32 项定点深入、26 项标准审阅；未复现实验。4 项长期判断写入 3 章，16 项已有章节承载，其余保留在日报。两项作者整篇撤回已从旧日报的正面采用链撤下，另有一项仅撤回预取结论；没有改动保留候选的日期。

最值得保留的是三个设计边界：低比特内核热跑必须与真实的权重复用条件区分；Agent 等工具期间的 host KV 要知道谁还可能用，而不只看最后访问；块去噪和循环层计算都比一 token 更细，但谁提交状态、谁调度和谁回收内存不能合并。终态来源限制见 §5，不将它们当作零命中或无遗漏保证。

## 2. 来源覆盖

北京时间 12 月 15 日对应 UTC `[2026-12-14T16:00:00Z, 2026-12-15T16:00:00Z)`；这个换算用于解读 UTC 时间戳，筛选以北京时间公开日期为准。只处理日频来源及实际触发的按需入口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)、[官方 RSS](https://openai.com/news/rss.xml)前 25 项覆盖 12-15T18Z 至 12-04，引出 5 个窗内发布线索；[Codex 发行](https://api.github.com/repos/openai/codex/releases?per_page=30) 与确版对照跨窗。 | 已检查 | RSS 非严格日期序；核了单条。Skydive `12-14T18Z` 落窗，0.178.0 稳定版 `12-15T22:13:51Z` 窗外。联合披露与 Anthropic 只计一件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)可见 12-08→11 月，[News](https://www.anthropic.com/news) 12-15 两项→12-10→12-05；[Claude Code](https://api.github.com/repos/anthropics/claude-code/releases?per_page=12)中 v2.1.347 `12-14T19:55:28Z` 窗内，v2.1.348 `12-15T20:07:02Z` 窗外。 | 已检查 | 研究政策提案不作工程证据；后续经济索引是 Dataset 背景。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)与 News 当期发布至 11 月；[Google Research 年度回顾](https://research.google/blog/asking-bold-questions-accelerating-breakthroughs/)是已知工作总结；[Google Publications](https://research.google/pubs/)首屏只可用年份。核两项新模型博客原始发布时间。 | 受阻 | 日级论文目录不能收口。Lyria 4 `12-15T18Z`、Decision 2 `21Z` 均属北京时间 12-16。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)前段 12-14 Code Proof→12-11 PSIVal→12-08 Ember，Code Proof 原站 `12-14T00Z`；查 [FAIR 论文目录](https://ai.meta.com/research/publications/)。 | 受阻 | 可见研究发布跨窗，FAIR 当前没有按日关闭的编年；联合披露随原作者家族，不重复计。 |
| SRC-QWEN | [官方 Research](https://qwen.ai/research)动态目录外壳；[模型 changelog](https://docs.qwencloud.com/changelog/models)12-15 第三方模型分发→12-09→12-08；[Code 最近 30 项](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=30)至 12-07。 | 受阻 | CLI 窗内 v0.30.1/.2 已查；0.30.0 在窗前、0.30.3 在窗后。SDK 同包不重复，模型研究目录未得到日级实体。 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/en/news/)与[官方 API 更新](https://api-docs.deepseek.com/zh-cn/updates/)；V4.1-Flash-1214 官方标 12-14，对照下一条 11-13；公开研究卡为较早记录。 | 已检查 | 只论已公布的两条入口，不把聚合媒体在 12-15 转述当首发。 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog)最新可见 2025-11、[Kimi 研究](https://www.kimi.com/en/blog/) 10-24→07-16；[Kimi Code 最近 30 项](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=30)至 12-09，窗内两个稳定包、九个 canary。 | 已检查 | 报送技术差额不是每 tag 一份候选；包上传不证明所有 CDN 渠道已部署。 |
| SRC-TENCENT-HUNYUAN | 沿用[既有暂停](../_sources/daily-20261204/DISCOVERY.md)；未访问官方或替代入口。 | 受阻 | 不作零命中。解除后定点核「全部」和具名原文。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)中文站拿到目录 11-22→08-26→08-14，[官方发布说明](https://docs.z.ai/release-notes/new-released)08-26→08-18。 | 已检查 | 当日转载的使用条件无原厂新模型版本佐证。 |
| SRC-BYTEDANCE-SEED | [中文](https://seed.bytedance.com/zh/public_papers)、[英文论文目录](https://seed.bytedance.com/en/public_papers)与[官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)只读日期排序第 1 页；英文可见 11-14→09-25，中文切片到 04-22；博客英中可见发布上沿 12-14，VeOmni 最近 v0.1.15 12-09。 | 已检查 | 日期已越早边，不读取旧后页；单条更新时间不认发布。 |
| SRC-BAIDU-ERNIE | [中英技术博客](https://ernie.baidu.com/blog/zh/)可见 11-11→11-09→11-05，[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 上沿 2025-06-30；另读[研究页](https://ernie.baidu.com/zh/research/)。 | 受阻 | 研究动态页未返回有效目录，只有博客/发行可按日期判断。 |
| SRC-XIAOMI-MIMO | [论文／博客](https://mimo.xiaomi.com/)的论文卡 06-29→03-13；具名 [tool repetition](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)在 09-27；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)从 v0.1.18 11-27 到更早。 | 受阻 | 具名与版本项可判断，尚无足以关闭本日期的官方研究编年。 |
| SRC-MINIMAX | [英中博客](https://www.minimax.io/blog)非置顶近段 12-07→12-05→12-04；[技术日志](https://code.minimax.io/docs/techblog)11 月→10 月；[OpenAgentCore 官方发行](https://github.com/MiniMax-AI/OpenAgentCore/releases)从 beta.1 核到 .7.0，前后各跨窗。 | 已检查 | 八次窗内发行是一家族，.6.0/.7.0 窗外，未用第三方 M4 listing 证明模型公布。 |
| SRC-ARXIV | [公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)、[分类原榜与主题收口](../_sources/daily-20261216/ARXIV.md)。12 个 `new?show=2000` 和 RSS 均对齐 Tue 15 Dec 的 New、Cross、Replacement；按主题提取，跨类别按 ID/精确版本归并。 | 已检查 | 目录计数非研究分母。因相关更早具名会议信号未决的条目隔离在 §5，不由 arXiv 批次宣称全球首发。 |
| SRC-OPENREVIEW | 按需，仅定点看 ReGen／JEPAGeneralist 是否有更早公开全文；[NeurIPS 会程](https://neurips.cc/Conferences/2026/Dates)、[2026 论坛](https://openreview.net/group?id=NeurIPS.cc%2F2026%2FConference)及正式原件入口。不重扫往届和所有评审。 | 受阻 | 较早海报说明与核心吻合，但没有可确认日期的全文，不把海报日或本窗 arXiv 标签当其首公开证明。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Skydive](https://openai.com/index/meet-skydive/) | 2026-12-15 | 连续视听输入改变观察时钟；同步动作／输出治理需跟上执行而不是事后处置；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 的观察与执行边界](../../../../books/part-07-agent/84-agent-platform.md) |
| [Codex 0.179.0-alpha.2／.3 及 0.178.0 同窗预览](https://github.com/openai/codex/releases/tag/rust-v0.179.0-alpha.3) | 2026-12-15 | 区分连接重挂、可写线程与已受理执行；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 恢复](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint) |
| [Claude Code v2.1.347](https://github.com/anthropics/claude-code/releases/tag/v2.1.347) | 2026-12-15 | 在工具拒绝、跨账户或组织续接和人工接管时保留并验证用户决定的身份与范围；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 执行治理](../../../../books/part-07-agent/84-agent-platform.md)、`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md) |
| [Anthropic、OpenAI 与 Meta 联合防滥用披露](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) | 2026-12-15 | 单请求拒绝不能推出相关会话组合未产生越界效果；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 分层治理](../../../../books/part-07-agent/84-agent-platform.md)，仅保留事件级证据 |
| [Qwen Code v0.30.1／v0.30.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.2) | 2026-12-15 | 审批能力发现与服务准入对齐；验收拒绝理由由实际送达的续跑消耗，而不是由候选 turn 结束消耗；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 输入准入与运行状态](../../../../books/part-07-agent/84-agent-platform.md#交互界面投影的是状态不产生完成权) |
| [Kimi Code CLI 2.10.1、Desktop 1.7.1 与同窗预览](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.1) | 2026-12-15 | 本地执行保有自己的输出对象；编辑器投影由已确认 owner 消费，压缩预算不直接加载全部大尾部；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 产物与显示状态](../../../../books/part-07-agent/84-agent-platform.md#intermediate-artifact-是工作流状态不是日志附件)、`AGENT-CONTEXT` [Ch75 保真与预算](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制) |
| [MiniMax OpenAgentCore v0.2.0／v0.3.0／v0.5.x](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.2.0) | 2026-12-15 | 会话活性故障不等于能恢复工作区；区分有身份的保留现场、明确降级的空工作区与工作区授权；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 恢复](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint) |
| [LegoMPS: Transparent Multi-Tenant GPU Sharing with CUDA-Error Isolation and Elastic Resource Reallocation v1](https://arxiv.org/html/2612.19616v1) | 2026-12-15 | 把租户缓冲的所有权与可替换执行域拆开，减轻固定划分和故障域绑定；2+3+2=7 | 深入完成 | 仅报告：`PLATFORM-MULTI-TENANT` 的特定 GPU/驱动实验边界，未证明通用隔离 |
| [KVStripe: Load-Balanced Execution of Decode Attention in LLM Serving v1](https://arxiv.org/html/2612.20395v1) | 2026-12-15 | 将活跃请求的长历史按区间均衡，但同时计局部归约与布局兑现；2+2+2=6 | 标准完成 | 仅报告：Ch44 的具体 worker/trace 实例，不替代一般 decode 合同 |
| [Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training v1](https://arxiv.org/html/2612.19411v1) | 2026-12-15 | 把 RL 更新成本按 attempted rollout、discard、奖励与训练拆账，空转下降不保证更新更快；2+2+2=6 | 标准完成 | 仅报告：`PLATFORM-COST` 的受限计量反例 |
| [Knowing When to Stop: Risk-Controlled Internal Stopping for Vision-Language-Action Policies v1](https://arxiv.org/html/2612.19947v1) | 2026-12-15 | 首次命中与退出后保持是两个评价对象，重跑能测到瞬时误收和过早停止；3+2+2=7 | 深入完成 | 仅报告：Ch26 的特定 MuJoCo 成功合同对照，不将模拟保持窗口变成物理保证 |
| [Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark v1](https://arxiv.org/html/2612.22551v1) | 2026-12-15 | 独立验收原始证据留存和回答表现，边缘提示能拯救回答但不补回唯一中段证据；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 保真合同](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制) |
| [Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models v1](https://arxiv.org/html/2612.22322v1) | 2026-12-15 | 同数据的 imitation 需要作为 planning 基线，跨轨迹避免只重放示范邻近点；3+2+2=7 | 深入完成 | 仅报告：Ch25 的受限规划器与交互预算对照 |
| [Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control v1](https://arxiv.org/html/2612.20225v1) | 2026-12-15 | 固定世界模型的参数，学习稀疏 mask 时把可转移表示与昂贵 finetune 拆开比较；2+2+2=6 | 标准完成 | 仅报告：Ch25 的局部原型、受控任务和训练成本 |
| [Screenshots Are Not State v3](https://arxiv.org/html/2611.39728v3) | 2026-12-15 | 实质修订取代部分 v2 评价，检测不确定效果而非按 timeout 推断未提交；重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 超时与对账](../../../../books/part-07-agent/81-workflow.md#retryidempotency-与-compensation) |
| [Capacity-Law Serving v2](https://arxiv.org/html/2612.15529v2) | 2026-12-15 | 更正存储计量与复跑条件，撤销 v1 预取结论；重要修订，不重复评分 | 深入完成 | 仅报告：限制 Ch54 可使用的单机量化证据 |
| [Dissecting NVIDIA Blackwell v1](https://arxiv.org/html/2612.19167v1) | 2026-12-15 | 热单算子计时没有真实权重重用距离，频率也可改变实测 L2 带宽；3+2+3=8 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 低比特实测条件](../../../../books/part-05-inference-system/54-gpu-memory.md#低比特收益还取决于同一-sm-内的-compute-balance) |
| [Interlace v1](https://arxiv.org/html/2612.20381v1) | 2026-12-15 | 调用者结束是 host KV 的退役信号而不是立即 free，收益还受 restore 路径与设备余量限制；2+3+3=8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Agent KV 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ChronoServe v1](https://arxiv.org/html/2612.21600v1) | 2026-12-15 | block transition 由 GPU 在已租页上提交，host 不在每个 block 卡住整批；2+3+2=7 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 执行粒度与状态写入](../../../../books/part-05-inference-system/46-continuous-batching.md#从机制演进到系统设计) |
| [LoopServe v1](https://arxiv.org/html/2612.20507v1) | 2026-12-15 | 在 token 内给 loop step 设唯一状态写入者，将 exit、跨深度波次和二维 KV 租用共同决定；2+3+2=7 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 执行粒度与状态写入](../../../../books/part-05-inference-system/46-continuous-batching.md#从机制演进到系统设计) |
| [IterSim v1](https://arxiv.org/html/2612.21875v1) | 2026-12-15 | 通过单真实 GPU 模拟局部 kernel/collective 交互，远端到达与缓存测量按配置失效；2+2+2=6 | 标准完成 | 仅报告：Ch36 的受测训练模拟与校准方法，不代生产集群复核 |
| [NexTron v1 的新增验证](https://arxiv.org/html/2612.20313v1) | 2026-12-15 | 区分 host 主存驻留与每层执行工作集；新证据是大模型和长上下文的边界，不把旧架构重发当新机制；2+2+2=6 | 标准完成 | 仅报告：Ch39 的厂商原件，不给可互换集群速度保证 |
| [PORTAL v1](https://arxiv.org/html/2612.19499v1) | 2026-12-15 | 将模型可见的历史选择与实际 KV 回收拆开，并为保留 trie 留空间预算；2+3+3=8 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 物理回收／可见性](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#token-replay-identity-必须包含-kv-construction-path) |
| [TRIDENT 的服务边界 v1](https://arxiv.org/html/2612.19754v1) | 2026-12-15 | free-running length 改变资源账，强制同轨迹的 step 层速度不能预测端到端；3+2+2=7 | 深入完成 | 仅报告：Ch48 的单机受测自投机反例 |
| [Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models v1](https://arxiv.org/html/2612.21548v1) | 2026-12-15 | 冻结全注意力层并在适配时缩窄其可见历史，隔离递归状态究竟形成了什么；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 混合路径的训练竞争](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [Where Does the Entropy Go? An Entropy Ledger for Reinforcement Learning with Verifiable Rewards v1](https://arxiv.org/html/2612.19194v1) | 2026-12-15 | 在固定旧访问状态重评分，再改变实际访问状态，把策略熵变化分成两个账；3+2+3=8 | 深入完成 | 仅报告：Ch33 已有 token 流的治理边界；有用的新观测分解，调节门仍局限于作者实验 |
| [Test-Time Training for Pretrained LLMs: An Empirical Study of Limited Fast-Weight Utilization v1](https://arxiv.org/html/2612.20740v1) | 2026-12-15 | 区分预训练后附加适配带来的变化与请求内 fast weights 更新的实际因果效应；3+2+2=7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 请求内状态与训练](../../../../books/part-02-model/22-long-context.md#训练期知识与请求内状态的不同更新时标) |
| [Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse v1](https://arxiv.org/html/2612.20324v1) | 2026-12-15 | 固定行为策略并缓存教师评分时，以锚定和有界比例控制短期复用，不把离策略一律当免费；2+2+3=7 | 深入完成 | 仅报告：Ch29 的两种蒸馏工作点，不能推广为 RL 复用通则 |
| [Consensus Without Verification: When Does Multi-Agent Debate Outperform Majority Voting? v1](https://arxiv.org/html/2612.20577v1) | 2026-12-15 | 讨论后的净变化应拆成修正了多少初始错答、又损伤了多少初始正确结果，与等费用独立投票比较；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 合议与独立证据](../../../../books/part-07-agent/82-multi-agent.md#verification-与-aggregation) |
| [Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory v1](https://arxiv.org/html/2612.21492v1) | 2026-12-15 | 删除状态的验收要区别记录消失与声明范围内仍可从相关记录再推导；3+2+2=7 | 深入完成 | 仅报告：Ch77 的受限合规验证，不能作为彻底遗忘证明 |
| [Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling v1](https://arxiv.org/html/2612.20844v1) | 2026-12-15 | 逻辑减分只有满足物理页回收条件才变成驻留下降，活跃集的最坏边界独立存在；2+2+2=6 | 标准完成 | 仅报告：Ch22 的受测选择性遗忘与页条件，不授任意回忆能力 |
| [Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment v1](https://arxiv.org/html/2612.22941v1) | 2026-12-15 | 同一个 robot 基座分开快速动作与较昂贵的推理路径，测速必须区分单步、闭环与物理部署；2+2+2=6 | 标准完成 | 仅报告：Ch26 的作者实现工作点 |
| [SEE-Attn v1](https://arxiv.org/pdf/2612.22110v1) | 2026-12-15 | 视频生成同时保短域精确空间／时间交互与全局近似读，检验实际后端是否要专用 kernel；2+2+2=6 | 标准完成 | 仅报告：Ch24 的具体硬件、视频形状与训练联合工作点 |
| [EvolveWM v1](https://arxiv.org/html/2612.20739v1) | 2026-12-15 | 把不可见世界的绝对时钟和当前渲染观测分开，增加什么可核状态而非只加视觉分数；2+2+2=6 | 标准完成 | 仅报告：Ch25 已有因果关系，留原型范围 |
| [RESCUE v1](https://arxiv.org/html/2612.22000v1) | 2026-12-15 | 从失败轨迹中独立验证可复用的部分行为作为另一路监督，不改原奖励的含义；2+2+2=6 | 标准完成 | 仅报告：Ch33 的局部代码训练工作点 |
| [What Should Agents Disclose v1](https://arxiv.org/html/2612.21786v1) | 2026-12-15 | 协作披露粒度使完成率和行动成本发生不同变化，只算成功组会掩盖另一路径；2+2+2=6 | 标准完成 | 仅报告：Ch82 的窄协商模拟 |
| [SpecSched v1](https://arxiv.org/html/2612.19820v1) | 2026-12-15 | 投机收益须按跨调用工作流 critical path 记，不按单请求 kernel 更快而统一优先；2+2+2=6 | 标准完成 | 仅报告：Ch56 的限定依赖图回放 |
| [TierSim v1](https://arxiv.org/html/2612.22271v1) | 2026-12-15 | 共享队列里 native fusion 和变动 KV 状态必须共同模拟，不把孤立阶段耗时相加；2+2+2=6 | 标准完成 | 仅报告：Ch56 的已校准模拟范围 |
| [BOLT-KV v1](https://arxiv.org/html/2612.22447v1) | 2026-12-15 | 物理提交大小和不同 stream 可分解 KV 恢复与活跃解码的干扰，不是只给总字节；2+2+2=6 | 标准完成 | 仅报告：Ch45 的特定运行时测量 |
| [StreamPart v1](https://arxiv.org/html/2612.22465v1) | 2026-12-15 | 流式 diffusion 分开第一段输出和稳定播放的路径成本，而非只分 DiT；2+2+2=6 | 标准完成 | 仅报告：Ch24 的受限工作负载映射 |
| [BigRabbit v1](https://arxiv.org/html/2612.22935v1) | 2026-12-15 | 并发过大可能挤占低比特 expert 的驻留，使批量吞吐达到峰值后回落；2+2+2=6 | 标准完成 | 仅报告：Ch54 的 host/显存工作集受限对照 |
| [ScaleShift v1](https://arxiv.org/html/2612.20134v1) | 2026-12-15 | 将量化比例变换经双线性点积移位，避免把整份 KV 展成更高精度中间态；2+2+2=6 | 标准完成 | 仅报告：Ch45 的 B200 低比特 kernel 工作点 |
| [Page Parcels v1](https://arxiv.org/html/2612.21497v1) | 2026-12-15 | 共享指数的物理收纳需把恢复/metadata 和现有页步幅作为独立接口验收；2+2+2=6 | 标准完成 | 仅报告：Ch54 的压缩字节和模拟证据 |
| [BASIL v1](https://arxiv.org/html/2612.19859v1) | 2026-12-15 | 不同硬件的草稿并行能力决定 non-AR 分支是否合适，分开核候选生成与目标验收；2+2+2=6 | 标准完成 | 仅报告：Ch48 的器件和量化受限实例 |
| [MORE-MoE v1](https://arxiv.org/html/2612.20491v1) | 2026-12-15 | 低成本路由预测器须分开预测召回与真正额外跨机预取，不能把候选更宽视为必然收益；2+2+2=6 | 标准完成 | 仅报告：Ch21 的单模型单网络配置试验 |
| [Cached-context energy v1](https://arxiv.org/html/2612.20495v1) | 2026-12-15 | 缓存折扣不等 decode 不再读历史，能耗需分增量 prefill 与重读旧上下文；3+2+2=7 | 深入完成 | 仅报告：Ch70 单模型 GPU 能耗分账，现有章节保留设备/系统成本区分 |
| [AgentTax v1](https://arxiv.org/html/2612.22614v1) | 2026-12-15 | Agent 的任务提交和文件轮询改变平台控制面负担；GPU 小时不能代替这些操作账；2+2+2=6 | 标准完成 | 仅报告：Ch63 的集群观测，而非新调度器机制已验 |
| [FP4 Expert Scales v1](https://arxiv.org/html/2612.19178v1) | 2026-12-15 | 低精度大模型中的 scale metadata 也能成为容量瓶颈，与 startup scratch 和真正可分 KV 池分开；2+2+2=6 | 标准完成 | 仅报告：Ch54 的特定可逆元数据与容量试验 |
| [Coda v1](https://arxiv.org/html/2612.22688v1) | 2026-12-15 | 草稿可用有损上下文，目标核验仍需全量 KV，外存导入形状与核验并发是另一条账；2+2+2=6 | 标准完成 | 仅报告：Ch45 的预热历史与存储介质条件 |
| [Phoenix: Cooperative CPU-GPU Scheduling with Automatic Deadline Discovery for Reliable Physical AI Pipelines v1](https://arxiv.org/html/2612.19468v1) | 2026-12-15 | 从任务输出节奏推测可用 slack，再联合约束 CPU 和 GPU，不能用固定优先级处理状态较快变化的 pipeline；2+2+2=6 | 标准完成 | 仅报告：Ch26 的模拟控制与服务协作工作点 |
| [MiniCPM-o 手机上的端侧验证 v1](https://arxiv.org/html/2612.21977v1) | 2026-12-15 | 移动端音频流水线要分别验第一波形截止、持续输出节拍与 CPU/NPU 并行入流；2+2+2=6 | 标准完成 | 仅报告：Ch24 的小样本时延与实现边界 |
| [KTransformers-FineTune v2](https://arxiv.org/html/2612.13730v2) | 2026-12-15 | 增加 CPU 布局与调度的归因对照，主存卸载本身不是加速；重要修订，不重复评分 | 深入完成 | 仅报告：Ch30 的受限训练工作点 |
| [LongStraw v4](https://arxiv.org/html/2607.14952v4) | 2026-12-15 | 长前缀被 detach 时保末尾直接梯度与完整前缀反传是不同合同，回捕须绑更新版本；重要修订，不重复评分 | 深入完成 | 仅报告：Ch36 的扩展实证，既有架构不改 |
| [WakeKV v2](https://arxiv.org/html/2610.02713v2) | 2026-12-15 | 把裁剪的逻辑行转换成 GQA group 可回收的字节，并保留无重叠时对照缺失；重要修订，不重复评分 | 深入完成 | 仅报告：Ch45 的测量边界修正 |
| [PASTE v4](https://arxiv.org/html/2603.18897v4) | 2026-12-15 | 预测执行的结果要经私有 workspace 验收，GPU 恢复优先级与实际已发生 effect 分开；重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 权限与执行](../../../../books/part-07-agent/78-tool-calling.md) |
| [ExactLoop v2](https://arxiv.org/html/2611.05150v2) | 2026-12-15 | 撤回无支持的预设标准和实现开放承诺，不把受测精确核与近似变体混写；重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 的精确执行分支](../../../../books/part-05-inference-system/50-vllm.md) |
| [Hardware Hallucinations v1](https://arxiv.org/html/2612.19170v1) | 2026-12-15 | 编译与单测不能证明硬件声明正确；把高风险事实验证放在错误继续传播前；2+2+2=6 | 标准完成 | 仅报告：Ch54 的硬件事实契约和有限代码代理对照 |
| [vHarness v1](https://arxiv.org/html/2612.20556v1) | 2026-12-15 | 将每会话唯一控制提交与异步 host 执行拆开，要求形式化证明明确其依赖的宿主责任；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 执行所有权与恢复](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint) |

## 4. 证据与知识整合

### [OpenAI Skydive](https://openai.com/index/meet-skydive/)

[RSS](https://openai.com/news/rss.xml)给 `12-14T18:00Z`，页面标 12-14；按北京时间归 12-15。[系统卡 Skydive 附录 §10.4.2](https://deploymentsafety.openai.com/gpt-6-1-terra/introducing-skydive)说明连续桌面流与动作可并行，但同步监测仍位于动作／输出之前；一层轻筛与有条件升级不可视为同一成本或同一评价。发布文的 observe→click 与 OSWorld 2.1 比较的是 GPT‑6.1 Terra 的两个成套 harness/tier，替换了感知、运行时和软件，不隔离单环节。端到端延迟/质量不能从反应时推出，两层评价也未联合证明上线 P99 或无误判。Ch84 已区分观测时钟、动作时钟、用户接管与异步任务生命周期；不把产品发布写成权限扩大或普适安全。

### [Codex 0.179.0-alpha.2／.3 及 0.178.0 同窗预览](https://github.com/openai/codex/releases/tag/rust-v0.179.0-alpha.3)

[预览分支差额](https://github.com/openai/codex/compare/rust-v0.179.0-alpha.2...rust-v0.179.0-alpha.3)是分叉 tag 而非同一线性祖先，按新侧实质提交核查。[#68030](https://github.com/openai/codex/pull/68030)把实时历史的恢复需要暴露给客户端：不确定的断连需要重载才能接收新输入，但已受理的 turn 可能仍在推进；连接从未建立的握手失败不应触发同样的恢复。回归仅验证这两个状态，不声称实时工具重跑或所有重连仍保现场。升到深入只针对恢复接口正确性；`0.178.0` 稳定版与 `.179.0-alpha.4` 的 GitHub 公布时间在北京 12-16，不能借稳定版介绍补本窗功能。

### [Claude Code v2.1.347](https://github.com/anthropics/claude-code/releases/tag/v2.1.347)

`12-14T19:55:28Z` 落窗；只深化用户决定丢失的纠错与公开权限契约。厂商列出的修复涵盖终端拒绝、subagent steering、gateway 回执与运行中的人工决定；账户/组织切换恢复有额外审核且是按平台逐步推出。[Permissions](https://code.claude.com/docs/en/permissions) 与 [MCP tasks](https://code.claude.com/docs/en/mcp#mcp-tasks-for-server-authors) 只限定当前可见行为和指定的异步表面。自托管、临时会话或禁用分支不能泛化，精确私有实现和部署覆盖未披露。不导入漏洞再现，也不改生态无关更改。

### [Anthropic、OpenAI 与 Meta 联合防滥用披露](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)

Anthropic 页面 JSON-LD 与 OG 标同一公开日期；[OpenAI 作者说明](https://disrupting-deceptive-war-recruitment-russia.openai.chatgpt.site/)与 Meta 的证据按一件事去重。作者回顾包含请求级拒绝与更晚的账户级调查；两者的可观察状态不同，局部拒绝不足以判断同一活动是否结束。公开文本仅支撑他们实施了相应调查、限制及协作，不披露可复现探测器、不支持防护覆盖率或任意数据采集授权。

### [Qwen Code v0.30.1／v0.30.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.2)

[v0.30.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.1) 与 v0.30.2 的发布分别为 `12-15T05:10:06Z`、`14:28:08Z`。前者的 [#20341](https://github.com/QwenLM/qwen-code/pull/20341) 让创建/查询/变化从共同 profile policy 判定；已在运行的有效模式仍可显示，不等于可以新选或变更到它。v0.30.2 [#20597](https://github.com/QwenLM/qwen-code/pull/20597) 的真实差额是验收拒绝反馈仍欠着：抢占轮没发出携带理由的请求，理由可交给下一续跑；只有宿主标记送达后才消费。作者在两个 ACP 路径的假模型对照测试，既有未送达又有送达只消费一次的反侧。跨重启不保证，因为这份续交状态仍在内存；也不证明模型按反馈修改。Ch84 已分开 queue/claim/持久写入/model consumption。本次是确版案例，不另扩展章节。

### [Kimi Code CLI 2.10.1、Desktop 1.7.1 与同窗预览](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.10.1)

CLI 与 [Desktop](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.7.1) 共享 [#6178](https://github.com/MoonshotAI/kimi-code/pull/6178) 的本地路径：子进程直接写 task log，前台以字节偏移读取，脱离显示后按需取有界区间；relay 的旧限制换成周期检测的文件上限，日志消费不再要父进程代转。不证明持久文件等于进程继续、原子完成或无磁盘压力。稳定 CLI 的 [#6234](https://github.com/MoonshotAI/kimi-code/pull/6234) 对尚未知 turn ID 的编辑器请求缓存后发事件，确认后按归属刷新，拒绝也要处理已排队事件；E2E 对照检查 terminal 附着，不证明工具本身有序完成。窗内的 [2.11.0 canary](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.11.0-canary.20261215020250-ec0fc2a) 发布了已于前日合入的 [#6310](https://github.com/MoonshotAI/kimi-code/pull/6310)：摘要输入、工作历史换出范围分别决定；尾部 tool 结果以短占位保持配对，仍无足够输出预算时缩旧历史，而非原样重复。测试只证明受测切点、预算与摘要重试；不能假定占位保留全部证据，也不把 canary 认作稳定版。现有 Ch84 已分开产物、进行中任务和可展示状态，Ch75 已分开归档、模型视图和预算。

### [MiniMax OpenAgentCore v0.2.0／v0.3.0／v0.5.x](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.2.0)

v0.2.0 [确版 dispatcher](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.2.0/internal/dispatcher/dispatcher.go#L442-L452) 和[替身测试](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.2.0/internal/dispatcher/dispatcher_test.go#L491-L517)区分原 home/volume 连续与异 home 清原绑定、显式报告丢失后重建；不能把 heartbeat 误判为旧写者已失效。[v0.3.0 适配器](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.3.0/internal/sandbox/e2b.go#L327-L389)可在同 volume 走恢复或另建，回收旧 worker 不表示任意进程保持。[v0.5.1 access 文档](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.5.1/docs/access.md)区别受限 console 与持 key 的授权 API，不证明全局禁写。beta.1 是窗前；后续同家族，不宣实跑远程恢复。

### [LegoMPS: Transparent Multi-Tenant GPU Sharing with CUDA-Error Isolation and Elastic Resource Reallocation v1](https://arxiv.org/html/2612.19616v1)

§4–§6、§9.4 表 7、§10：独立资源身份配合预热执行档位，迁移须排空相关工作而非搬整份缓冲；持续等待、同步和执行域数量仍有代价。隔离压力测试不是任意失败证明：A100 注入包含两项未被阻止的案例，不能拿限定 live workload 的成功替代。未复现，不传递实施攻击或绕过的细节。

### [KVStripe: Load-Balanced Execution of Decode Attention in LLM Serving v1](https://arxiv.org/html/2612.20395v1)

§IV–VI：每步建立区间表，层内通过现行页地址表解释，而非按最长请求静态占用整组。合并 fan-in、局部 softmax 状态及输出布局是独立成本；固定四组与在线选择在 C550 的相关回放中接近。H20／910C／C550 的匹配回放使用指定 TTFT/TPOT 目标，均匀长度 C550 的收益近乎消失，某一 MLA 设置的原生 BF16 仍最快；不从混合长度 GQA 推到 MLA、TTFT 主导或单请求。

### [Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training v1](https://arxiv.org/html/2612.19411v1)

§3–§5、图 1/4/5：Qwen3 0.6B/1.7B 单 A100 40GB、4B 两张，MATH→MATH-500，前 50 个窗口交叉 PPO/GRPO/DAPO 与不同调度。有调度降低请求空闲却拉长更新；按一个规模拟合的 time/FLOP 直接外推失准。部分 sweep 单运行、部分共享节点，不给通用算法排序，不将早期更新或代理统一成任务质量与部署成本结论。

### [Knowing When to Stop: Risk-Controlled Internal Stopping for Vision-Language-Action Policies v1](https://arxiv.org/html/2612.19947v1)

§3–§4、§7.3：沿同一 predicate 比较 first-hit oracle 终止和固定 30 步保持，保守一头 detector 停止策略仍有误伤；更长 60 步 hold 在易反弹任务退化。能支持终止合同应写观察期和是否覆盖保持，不能把任务混合层 LTT 控制当单轨迹安全。执行和 label 受模拟器定义限制，本日报保留对照，不改动真实控制器的契约。

### [Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark v1](https://arxiv.org/html/2612.22551v1)

§3.5、§4、§5.1–5.3：17 个受限案例含 8 个单来源长日志，使用重复与盲审但两个批次配置/日期混杂。反复出现的 ID 可由两端保留，唯一构建记录可能消失，结构筛选会漏字段值，摘要亦可能产生原来没有的 ID。具名字符串与语义 judge 各可能错判，未运行完整的继续任务。Ch75 已要求等长度条件分别核原始 handle、内容支持和下游消费，不让回答通过替代证据留存；新样本留报告。

### [Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models v1](https://arxiv.org/html/2612.22322v1)

§3–§5 表 1–2：冻结 encoder，以时序距离和 imitation prior 进入 planner，加入约 0.91M 环境交互以重拟合 rollout。近似匹配重新规划用时不等匹配环境交互。PushT 跨轨迹对照改善而三种 Cube 设置仍输给 imitation；TwoRoom 长路径的表示分支未消除预测乐观。结论不是规划必优或向通用 world model 外推。

### [Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control v1](https://arxiv.org/html/2612.20225v1)

§3、§5.2–5.3 表 2、§7：冻结 RoboJEPA，只对 MLP up projection 拟合二值 mask；随机删除/幅值启发式对照失败。4B simulated reach 的配对结果不等任意接触任务收益；pick/place 为固定 gripper 时序，稀疏产物小不降低训练峰值，FP32 mask 路径比 LoRA 更费训练内存。不能推断揭示普适因果 circuit。

### [Screenshots Are Not State v3](https://arxiv.org/html/2611.39728v3)

v3 §3、§5、§6.6 表 9–10／附录 E。与[既有 v2 记录](../04/README.md#4-证据与知识整合)分开；新文移除部分先前评测并重跑相同输入/故障的分支。有限桌面实验中，定界 settle/readback、owner fence 和不明确时升级，不能把空读或 timeout 当作没有提交。表 9 的 live Beta 启发式未触发重试，表 10 的低提交率条件则触发两次；两者都不是论文在模拟中评价的自适应概率界。保留协议的受限代价与测量条件，不传播攻击方法或把 v2 已移除数据作当前依据。

### [Capacity-Law Serving v2](https://arxiv.org/html/2612.15529v2)

v2 §8 及版本说明明确撤回 v1 的预取实验，不再用此前 [12-12 证据](../12/README.md#4-证据与知识整合) 中 lag-2 分支关闭或未关闭某条差距的说法。量化 checkpoint 应区分 132.4 GiB 与约 142.2 GB；fio 的块使用 MiB。层内专家并集的必要条件仍可读，但基于固定的 teacher-forced traces，最紧层/窗口不能被平均覆盖率替代；本机 CPU/NVMe、页缓存和构建条件不授模型部署吞吐或类别无关性能。

### [Dissecting NVIDIA Blackwell v1](https://arxiv.org/html/2612.19167v1)

§5–§7、图 4、附录 D.2：B200、Llama-3.1-8B、TP1，分别量热单组权重、多层权重序列 replay、vLLM 内 profiler 的 NVFP4/BF16 投影 GEMM。对照可以检验热运行放大的收益和独立 flush 扣减为何不能模拟真实工作集，不等整个 Decode 请求；批量及不同形状另见原表，不把局部数值当作 SLO。GB200/B300/GB300 的频率与主机条件不同，不能从个别 trend 外推。Ch54 只纳入三级测量边界和同工作点频率／带宽约束。

### [Interlace v1](https://arxiv.org/html/2612.20381v1)

§III–IV、§VI-C 表 II 及 §VI-D/E：调用者发 generation end，host 在快照已发布且无 owner/live copy 后退休；不复制所有后来增长。C550 的 BF16 Qwen3-8B，有较紧的设备／host KV 预算；保留同版 LMCache 路径的对照用于区分生命周期信号，factorial 另表明仅保留并不修复慢恢复；宽设备 H20 的原生 APC 已能跟住此负载。不能归因到所有同名 cache 或全部 Agent 时延；退出信号丢失也可能长期占用。Ch45 写入生命周期身份、恢复容量与带宽三者关系。

### [ChronoServe v1](https://arxiv.org/html/2612.21600v1)

§4.2–4.4、§6.1/6.5/6.7：设备状态表隔离仍在去噪的 slot，已有租用页允许安全的 block 边界内转移；host 仍处理成员、回收和超出设备路径的规则。作者 A800 TP4、六种 block-diffusion 模型和限定 prompt/denoise 输入上的消融才区分 host 混批、设备状态与全部外部 baseline；不能转写为 AR 的同名迭代，也不能外推 grammar/停止规则或未知 GPU。

### [LoopServe v1](https://arxiv.org/html/2612.20507v1)

§4、§6.1–6.4：保留 token scheduler 的外层合同，加 host 主控和 device 分桶执行；同位置在不同 loop depth 的 KV 不能互换。分开选退出、调度或地址绑定的消融会退回；受测单 H100、四 LoopLM、匹配条件/GSM8K和 ShareGPT 的容量结果不支持大规模 TP 的端到端行为，单请求 greedy 的一致也不证明 batch 任意任务正确。

### [IterSim v1](https://arxiv.org/html/2612.21875v1)

§4–§6、§8.2–8.6、§9：把实际执行的局部交互与远端时间模型分开；需要实现变更时定点重新测，接近链路或容量边界得在集群验证。35 个训练配置映射到 32–256 H200；微小通信块若未校准 NIC 排队会产生单算子误差，容量接近上限也会丢准，集群回归只验证受测 tuning case。不是 RL rollout 模拟。

### [NexTron v1 的新增验证](https://arxiv.org/html/2612.20313v1)

[官网 10-15 说明](https://physionlabs.ai/blog/nextron)已披露分层驻留、预取重叠和 CPU 更新，本窗只处理 v1 §§3–9 新报告的受限边界；候选日期指新增原始报告，不重定旧公告。1M、2.8T Kimi 的度量是特定 H100 / context-parallel 训练步演示；弱扩张曲线另属 35B-A4B。packed attention、tokens/step 和精度可能不匹配，初始损失重跑不证明长期收敛。

### [PORTAL v1](https://arxiv.org/html/2612.19499v1)

§3–§5、§6.1 图10–15：prompt 身份保持不变，视图控制后续注意力还能看哪些 token；根据被遮蔽比例及物理页混合情况独立决定回收，不把隐藏等于已 free。受测 H100 TP4/固定 host 内存、full 和混合模型的历史 replay 中，只保前缀而不回收会在高并发下锁住空间而反退。已按旧条件形成的状态、对裁剪文本重算及 recurrent 支路不自动等价；已有 Ch45 基本边界，无须重写。

### [TRIDENT 的服务边界 v1](https://arxiv.org/html/2612.19754v1)

§4.2 表3、§4.3、§5.1 表6：Clover 混合 block MoE、318 固定 holdout；单 H200 的 Stock 与 2G 各五次冷启动，仅重复量墙钟；单卡 3G 与双卡拆分各一次，不作等重复的比较。Free-run 的实际路径影响墙钟；强制同一步得到的算子增益不兑现同量总体收益。BF16 batch 放置不同可漂移，固定拆分和单卡不能互签语义／外部基准等价。

### [Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models v1](https://arxiv.org/html/2612.21548v1)

§4–§6 表 2–4。Qwen3.5-4B/9B 的 capped-vs-full 适配和 donor state transplant 分别控制注意调用与状态来源；更多同会话事实会削弱状态召回，长上下文均分改善也不能保证状态承载发生改变，部分子任务存在相反方向。未迁移到同质量吞吐基线。Ch22 已有两个方向的训练竞争/路径冻结诊断；反向 Qwen 结果作为证据，不另加同机制。

### [Where Does the Entropy Go? An Entropy Ledger for Reinforcement Learning with Verifiable Rewards v1](https://arxiv.org/html/2612.19194v1)

§2–§5、图1、表10／附录 B：用新策略重评旧 rollout 固定访问状态，再换新 rollout 计 state-selection 差额；早期合计变动可由后者主导，不能把运行日志均值变化全解释为相同前缀策略变得随机。Qwen2.5-Math-1.5B 多 seed 消融中仅调某项出现爆炸、门控稳定，但 7B 只有单 seed，pass@64 未单调优于所有基线；温度和 sampler/master 精度限制解释，不给通用调参规则。

### [Test-Time Training for Pretrained LLMs: An Empirical Study of Limited Fast-Weight Utilization v1](https://arxiv.org/html/2612.20740v1)

§3–§5、表1/4/5、图3：固定适配 checkpoint 做 TTT On/Off，另与独立 continuation pretraining 对照；同一 checkpoint 即使关闭请求内更新，部分收益仍在，故不可全归因于临时写入。Qwen3-4B 和 Llama-3.1-8B 是既有 MLP 改造条件，不证明原生可写记忆从不工作；目标和输入排列不同也要另测。

### [Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse v1](https://arxiv.org/html/2612.20324v1)

§3–§6 表2/3、图3：两个 1.7B student 的数学测试匹配 learner passes，以复用收窄采样/评分大头；不锚定多次消费或把策略用于 RLVR，有明确退化。墙钟收益取决于复用前端占比，教师分数持久化要和 behavior policy 绑版，不能声称数据新鲜度或等价梯度。

### [Consensus Without Verification: When Does Multi-Agent Debate Outperform Majority Voting? v1](https://arxiv.org/html/2612.20577v1)

§3–§5 表3：加入等计算预算的独立多数对照，分析七种 instruct 和七种 reasoning 模型在六套评价中的修正/损伤。强模型的独立投票可不输讨论，受测 instruct 条件为明确反侧。离线 QA 的可判标签不代替现实任务独立验收；不把 token 或额外轮次当独立证据。

### [Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory v1](https://arxiv.org/html/2612.21492v1)

§6–§7 表3：在授权、自有的记忆系统中检查检索非返回、存储删除与保留上下文里的可再推导性；模拟、live archive 和图后端审计是不同证据条件。合成事实谱系、受测文本判分和残余推断概率不证明参数、备份、任意数据或攻击者范围。仅保留防御性验收原则，不记录绕过方法。

### [Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling v1](https://arxiv.org/html/2612.20844v1)

§3.2–3.3、§4.2–4.3、附录 B.3：按 key 选择性的抑制与阶段性训练模式合用；自然退役需所有头过所设阈值，固定池容量不足另有水位驱逐。逻辑活跃页随工作集，不能从某组长序列的零增量斜率推出任意持续事实都能留存。冻结适配、随机流与合成覆盖测试也不是无限逐字 recall。

### [Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment v1](https://arxiv.org/html/2612.22941v1)

§5.3–5.6 图14、表8/10：LIBERO 双相机／RTX5090D 低比特单步计时，与 live rollout 或三相机实机不同；不能把快路径的模型延迟覆盖成全系统实时。联合调整 token、并行、量化与通信后得到的栈速率不能独归量化或映射到所有实机。

### [SEE-Attn v1](https://arxiv.org/pdf/2612.22110v1)

PDF §3–§4、表1–2、附录 §12–13：线性全局分支和空间／时域局部窗口落在普通算子；A100／Ascend 910B3、1344×768、按设置及表1记 124／345 帧（文中另一处长序列为 325），结果须同时绑定蒸馏步数。与 50-step dense 的比较混入 4-step 蒸馏；4-step 同阶对照差距小、部分显存不占优，不能批准通用稀疏部署。

### [EvolveWM v1](https://arxiv.org/html/2612.20739v1)

§3–§4、表1–4 和附录：在冻结视频生成基座上，render proxy 与文字描述不是同一控制信号；同基座 caption-only 的隐藏状态成功未改善，跨基座视觉比较不是单因素消融。100 个受限短任务、重复判分依赖指定模型和视觉呈现，像素看似真实也可能仍读错计量或形状；没有验证开放世界状态持久化。

### [RESCUE v1](https://arxiv.org/html/2612.22000v1)

§3–§6 表2–4、§7：SWE 受限人群、仓库隔离的多 seed 验证；可用的标准解证人、验证成本和额外 SFT 是收益的一部分。gold-free 分支不是没有 teacher，等费用时与 Subtask-SFT 的差异仍有不确定；不能把局部通过认成整体完成。

### [What Should Agents Disclose v1](https://arxiv.org/html/2612.21786v1)

§3–§5 表2/附录11：合成协商固定流程，粗粒度负担与可行性 disclosure 改变约束下结果和通信费用；跳过未完成会扭曲跨策略比较。七种受测模型中五种具完整对照网格，这不是隐私保证或可推广的真实组织最优协议。

### [SpecSched v1](https://arxiv.org/html/2612.19820v1)

§4–§9：各工作流重要性、依赖和设备工作点参与调度；两套低比特模型与设备分开比较，不能混作同模型跨平台因果。hindsight DP 只是分析上界，不能作为线上调度策略。

### [TierSim v1](https://arxiv.org/html/2612.22271v1)

§2.4/§3/§5、表1/2/4：A800 TP4 的 Qwen3-30B-A3B、H100 的 Llama2-13B 和有限 Poisson／固定长度档，使用实际 launch 映射和随步演进的 KV 状态。受测配置的 median TTFT/TBT 不证明陌生 backend 或尾部误差，部分基线近似实现。

### [BOLT-KV v1](https://arxiv.org/html/2612.22447v1)

§3–§5 表2–5：H100 NVL 的 SGLang/vLLM 两套实现，默认 Qwen3-8B BF16。按多次进程启动独立观察尾部，缩小传输提交平滑 inter-token 延迟但恢复 completion 仍付代价。比较 CC 与非 CC 条件同时有驱动/虚拟化差别；不据此认证系统安全或外推 Blackwell。

### [StreamPart v1](https://arxiv.org/html/2612.22465v1)

§4–§6 图7：以 1.3B/14B、2～8 A100/H100 NVLink 单节点预测稳定阶段并预建 startup 配置表；减少首段等待要支付 CPU 枚举与复用限制。无稳定 shape 或实际开始 SLO 时，原静态分割仍合理。

### [BigRabbit v1](https://arxiv.org/html/2612.22935v1)

§4–§8 图3/7：专家与请求状态共享一池，按观测调步长，而非假定 batch 单调收益。多种 GGUF 单机和 953 请求工作流回放中，论文的基线与本方法均需匹配量化、长 prompt 与输出分布；不能泛化到任意到达或足量 HBM。

### [ScaleShift v1](https://arxiv.org/html/2612.20134v1)

§3–§5 图9–11：单 B200 TRTLLM-Gen 形状扫描中 attention、whole step 与任务工作负载的收益明显不同；热 prefix 和特定模型/量化下的性能不是所有任务的精度与加速保证。

### [Page Parcels v1](https://arxiv.org/html/2612.21497v1)

§3–§6 表5–7：权重与增长中的 KV 一并测 checkpoint/tensor 字节；HBM3/DDR5 两层流量来自模拟，硬件只校准部分代理；压缩布局不是原页大小自然兼容，也未跑完整编码引擎。

### [BASIL v1](https://arxiv.org/html/2612.19859v1)

§III、§V：Qwen3-4B 的 FPGA／Orin 对照并不统一全部权重、激活和 KV 精度，训练草稿、内存布局和软件栈亦不同；不从结果推一般 FPGA 与 GPU 的优劣。

### [MORE-MoE v1](https://arxiv.org/html/2612.20491v1)

§III–IV 表5：主要用一支 BF16 Qwen3.6-35B-A3B、各角色 3090、固定网络和 Alpaca greedy B1 128 输出；扩大专家备选可能重复传输。低规格部署为作者预测而非实跑，不把高 route recall 变成真实 SLO。

### [Cached-context energy v1](https://arxiv.org/html/2612.20495v1)

§3–§6 表1：2×H100、vLLM、Qwen3-30B-A3B、BF16 KV，受控 16K–240K、约 1.3K 新输入/256 输出；以 NVML 采样扣空闲能耗区分增量 prefill 和 decode。短事件的采样粒度不足、单模型单会话限制推广；不把实测单档斜率当普适系数、整机成本或 API 定价。

### [AgentTax v1](https://arxiv.org/html/2612.22614v1)

§2、§4、§6：八 login node、26 天、单一集群 eBPF/Slurm 跟踪，按进程来源归类控制面与存储操作，量到大幅不同但依赖本地用户和工具使用构成。没有实证替代调度协议，也不推出所有 Agent 必然带同倍率。

### [FP4 Expert Scales v1](https://arxiv.org/html/2612.19178v1)

§2–§6：固定 RTX PRO6000、W4A4 与 FP8 KV 路径；小块解码避免整层展开，后面的池扩容含 startup buffer 释放，不能全归 codec；新 raw 对照中冷 prompt TTFT 反退，不承诺跨工作负载收益。

### [Coda v1](https://arxiv.org/html/2612.22688v1)

§3–§4 图12–16/19：逻辑小页归并到有对齐的物理段，同时混调 draft/verify；H100 NVL 与 GH200 的卸载与 warm-prefix replay 要分开比较。特定长历史路径的总体吞吐不能分摊给单个组件；精确性由目标核验合同提出，草稿本身不保证。

### [Phoenix: Cooperative CPU-GPU Scheduling with Automatic Deadline Discovery for Reliable Physical AI Pipelines v1](https://arxiv.org/html/2612.19468v1)

§4–§5 表1：pi0.5 在五个 LIBERO-Spatial 任务、R9700 与后台 SLAM/FAISS 干扰下验；利用离线暂停注入界定 task-relative delay，在线保护关键 pipeline 同时会挤压 best effort。仿真和暂停口径不证明真机碰撞界、deadline 或通用 throttle。

### [MiniCPM-o 手机上的端侧验证 v1](https://arxiv.org/html/2612.21977v1)

核心方法与 Snapdragon 8 Elite 验证：等平均 RTF 并不证明每个首段及时；路径以协议感知的更少 forward 配合 CPU/NPU 并行。首波形尾部来自极少样本，不能认证普遍亚秒或任意移动设备行为。

### [KTransformers-FineTune v2](https://arxiv.org/html/2612.13730v2)

v2 §5.2–§6 图9/10：随同追加了 CPU 原始路径和融合调优，朴素路径明确反退；把支持的工作点、同比基准与主存条件分开，作者的吞吐是训练而非生成，不迁往所有全量训练或硬件。

### [LongStraw v4](https://arxiv.org/html/2607.14952v4)

v4 §3.2、§4.2、§5.2–5.5 表1/2：短尾可恢复第一答案的直接 adapter 梯度，不代完整前缀梯度。1M 单 H200，2M/4M 分别不同 CP；缓存几乎稳定不代表峰值恒定。在线 2M 是特定 GLM-5.2 更新存在的证据，不证明任意 GRPO 与原无 detach 路径等价。

### [WakeKV v2](https://arxiv.org/html/2610.02713v2)

v2 附录 C–D 表4–7 加物理字节模型与 matched-budget 核查；至少一种 Qwen NIAH 对照范围无重叠，头漂移变更的原因仍不确定，额外 A100 表也不替代 A30 实验基准或外部复现。

### [PASTE v4](https://arxiv.org/html/2603.18897v4)

v4 §4.2/4.3、§6.6–6.11：确版本把可接纳的 workspace 结果与实际执行状态边界、GPU 回队策略和五套匹配 harness 的 replay 分开。patterns 来自拆开 traces，不共享任务与时限的问题预测；观测的局部收益不重复使用旧版数值，也不证明任意外部 effect 可撤销或工具授权继承。

### [ExactLoop v2](https://arxiv.org/html/2611.05150v2)

修订版报告实验数值未变，但收回未经支持的预定标准和代码开放承诺；门槛跨越只见某小子集，并非完整近似 variant。Ch50 原段不使用预注册或已发布代码声明，不需反转已有边界。

### [Hardware Hallucinations v1](https://arxiv.org/html/2612.19170v1)

§4–§6 表 2/3/6：RTX 4090 KernelBench 和跨 ISA QiMeng-LibBench 的受测 Claude Code 共用 scaffolding，将经核硬件事实在工具返回时反馈。延后回馈的同方法对照保留了时点差异，仍不证明全部性能因果；发现与评价样本分开，提取召回不足一半，高风险子集也有未定判决，跨设备冻结规则会退步。编译通过不能代硬件事实，早期事实验证也不能代测真实设备及实际正确性。

### [vHarness v1](https://arxiv.org/html/2612.20556v1)

§3–§5、§7：每会话串行提交核心区分已受理、在途、撤销和持久提交，不把宿主 IO 串行化；形式化性质针对结果配对、授权收口与 handoff，组合结论依赖 13 条 adapter 约束。TypeScript shim 未整体形式化，工具链、ABI 及 host/OS 仍在信任边界。作者的 10-turn 受控 replay 及可选 fsync 测量不是任意插件或生产安全证明。Ch84 已区分执行租约、结算和展示，此处保留工程形式化例证。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、不进入 Books、不支撑无遗漏断言）：

- Google Publications／DeepMind、Meta FAIR、Qwen 模型研究目录、ERNIE 动态研究、MiMo 未找到能判一天的完整官方编年；它们的已公开公告、发行和具名材料已分开检查。重开条件：取得只覆盖 12-15 的可枚举官方条目、可信同日快照，或明确署名且有公开时间的原件，只复核其中对应来源。
- [ReGen](https://neurips.cc/virtual/2026/poster/152784) 与 [JEPAGeneralist](https://neurips.cc/virtual/2026/poster/154367)：[会议目录](https://neurips.cc/Downloads/2026)证明作品身份，较早会议材料展示相同核心，但未核到限定其正文最早公开日的完整版本。重开条件：有日期的会议确版或作者版本，以及与 arXiv 的同一性或新增证据；不重扫全会、不先入选。
- 腾讯混元沿用暂停。重开条件：用户解除暂停后，只核本窗官方「全部」及具名原件；不启用替代入口。

已经处理的撤回和更正：`2611.16219`、`2612.16465` 整篇撤回，从 [11-14](../../11/14/README.md#5-缺口与下一步)、[12-12](../12/README.md#5-缺口与下一步) 正面链路移除；`2611.31099` 和 `2607.09080` 未入本窗；`2612.15529` 只撤预取对照，在其原证据块就地标出。所有仍有效事件日期不动。机构窗外发布不移动归属；代表性范围排除、收口和标题导航见 [arXiv 记录](../_sources/daily-20261216/ARXIV.md)。

## 6. 复核

复核者：`/root/dec16_systems`（机构原件与模型首批准入）、`/root/dec16_org`（模型证据与 Ch45/54）、`/root/dec16_readback`（系统证据、原榜、实际写入与旧证据更正）；`/root/dec16_models` 单独复核 Ch46 写前边界。

结论：通过

按分片核对 58 个拟入选家族的日期、准入、精确证据或本窗修订、Books 决定；重叠审阅不加到家族数。独立复核核 12 张 arXiv 原榜的三段和主题切片，并分层抽样一般仿真、通用编译、应用 RAG、较早正式稿、无实质更新及作者撤回。不把抽样解释为全量目录题摘审阅。复核补入两篇具明确机制的硬件事实核验与 harness 验证材料，修正 v3 桌面状态评估的两种 Beta 试验分母、KV 自然退役和容量驱逐的区别、以及 TRIDENT 的跑次，未把模拟、受限对照或私有实现声称为现场复现。

实际逐段读回 Ch45、Ch46、Ch54 的四个机制增量及相邻论证，核 11-14、12-12 的两项整篇撤回和部分预取更正。三份 V3 结构校验、42 项窗口测试、本轮文件的空白和 Markdown 本地链接检查通过；工作树保留原有修改。语义结论依赖上面的独立复核，不因结构检查而扩大。
