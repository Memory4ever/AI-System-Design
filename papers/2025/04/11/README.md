# Daily Research — 2025-04-11

**规范：** V3
**窗口：** 2025-04-10 ～ 2025-04-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:18:55+08:00

## 1. 结论

已恢复 04-10 CS 官方原榜并完成整日独立验收。十四项正式证据均通过（含一项不重复评分的重要修订），五项正式代表排除已签并另抽核机构边界。Books 处置为三项整合、十项已有覆盖、一项仅报告；Ch54、Ch36、Ch25 各整合一段，均通过独立写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [BrowseComp、04-13 Research Index 九卡及官方 News RSS](../_sources/daily-20250411/SOURCES.md#已取得的机构原件) | 已检查 | RSS 与历史 Research 均只见 BrowseComp 当窗，PaperBench 04-02 窗外；限这两个切片 |
| SRC-ANTHROPIC | [Research、News 实档、Max Plan 原文](../_sources/daily-20250411/SOURCES.md#已取得的机构原件)及[两份 Engineering 实际夹窗](../_sources/daily-20250411/INDEPENDENT.md#04-11-整日非作者签收) | 已检查 | News 当窗为订阅变更，Engineering 主列表无本窗卡；限实际目录 |
| SRC-GOOGLE-AI | [Research 四月 Blog、04-20 Publications 实档首屏、DeepMind Publications/Blog、Cloud Next 具名交叉](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 受阻 | 已核切片内 Vertex 集成/首日回顾贡献排除；Publications 卡仅给年，未取得历史日级分页 |
| SRC-META-AI | [Publications p9、Blog p5、04-15 Research 根页实档与 FAIR 触觉原件](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 受阻 | 现存两类分页夹窗，根页 DIGIT 具名原文为 2024-10-31；其余 FAIR 历史日级流未恢复 |
| SRC-QWEN | [Qwen 英文 Blog 相邻分页](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 已检查 | 04-29/03-28 夹窗，范围只限这段目录 |
| SRC-DEEPSEEK | [API Change Log、04-11 官网实档与研究动态页](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 已检查 | 当期首页置顶旧 V3-0324，API 夹 03-24/05-28；限这些切片，动态页无近窗实档，不外推其它技术渠道 |
| SRC-MOONSHOT | [Kimi Blog、当窗仓/PDF 公开实档与固定权重树](../_sources/daily-20250411/SOURCES.md#kimi-vl-公开日期与固定首稿) | 已检查 | Blog 04-07/05-06 夹窗；Kimi-VL 固定初稿已审；独立 MoonViT 当窗仅初始骨架，不外推其它渠道 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 不作零命中判断，须用户恢复授权 |
| SRC-ZAI | [官方 Research / 正式发布说明及 GLM-4-32B-0414 原件](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 受阻 | 04-14 具名发布窗外；当期 Research 与站根 exact 无实档，保历史目录缺片 |
| SRC-BYTEDANCE-SEED | [论文与技术 JSON 实数组、Seed-Thinking 固定初稿](../_sources/daily-20250411/SOURCES.md#已取得的机构原件) | 已检查 | 论文 token40 唯一当窗卡为 Seed-Thinking，技术 token0 以 03-12/04-14 夹窗，限两类目录 |
| SRC-BAIDU-ERNIE | [现技术博客、03-16 原首发/04-25 Turbo/06-30 开源](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 受阻 | 三个具名发布均窗外；近窗技术 Blog 与研究原页缺档 |
| SRC-XIAOMI-MIMO | [官站、初代仓、HF 元数据与报告](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 已检查 | 仅所查初代模型及报告已有窗外下界，不等逐站历史 |
| SRC-MINIMAX | [中英文技术 Blog、04-13 英文官网六卡及官方原件](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 受阻 | 六卡均窗外；已核英文官网切片，Agent Tech Blog、中文站缺近窗实档 |
| SRC-ARXIV | [04-10 CS 官方原榜与首轮主题](../_sources/daily-20250411/DISCOVERY.md#原榜和窗口)，[有界主题查漏和停止范围](../_sources/daily-20250411/DISCOVERY.md#有界主题查漏与第二批交接)，[具名 Replacement](../_sources/daily-20250411/DISCOVERY.md#具名-replacement-停点) | 已检查 | 已执行约定主题补检及三条 Replacement 对照，五条 New 准入与 #250/#438/#478 排除已签；不指全榜逐项或日级终验 |
| SRC-A2A | Cloud Next 触发：[本日集成稿/首日回顾与协议原件](../_sources/daily-20250411/SOURCES.md#补查的机构目录) | 已检查 | 协议首发归北京 04-09，本日当窗集成稿未改合同，不重复 |

## 3. 候选与判断

下表首批七项、[Kimi-VL 与 MoC-System v3](../_sources/daily-20250411/INDEPENDENT.md#kimi-vl-与-moc-system-正式证据)及[补检五项](../_sources/daily-20250411/INDEPENDENT.md#补检五项正式证据和-ch25-写前复核)均有独立正式证据回执。[Ch54/Ch36](../_sources/daily-20250411/INDEPENDENT.md#ch54-和-ch36-实际写后复核)与 [Ch25](../_sources/daily-20250411/INDEPENDENT.md#ch25-实际写后复核)均已通过独立 POST。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [异步 KV 预取 v1](https://arxiv.org/abs/2504.06319v1) | 2025-04-10 | 将后续读 KV 搬到计算期的带宽空档并暂存 L2；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 容量与带宽](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)补 L2 消费前竞争逐出 |
| [Unifying AR and Diffusion v1](https://arxiv.org/abs/2504.06416v1) | 2025-04-10 | 逐位置噪声日程与独立改写权限决定缓存资格；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache、rollback 与 exactness](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness)已有 settled 读边界和已填不等于 K/V 不变 |
| [SPIRe v1](https://arxiv.org/abs/2504.06419v1) | 2025-04-10 | 受限草稿 KV、分层反馈和实测接受进度进入吞吐模型；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 Drafter](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)已有接受量与实际 draft/verify 成本分账 |
| [SVIP v1](https://arxiv.org/abs/2504.06606v1) | 2025-04-10 | 把视觉程序状态与感知交叉校验变成不同强度的分步 RM 监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 局部信号分工既有覆盖，本例三路标签不能证明所有程序监督或成本隔离 |
| [A Sober Look at LM Reasoning v1](https://arxiv.org/abs/2504.07086v1) | 2025-04-10 | 用固定 checkpoint 的实现/协议变化和统一框架重评区分训练收益与估计波动；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 合同与重评](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分合法合同变化与-scorer-实现错误)已有重新生成、重评分和配对不确定性 |
| [BrowseComp](https://openai.com/index/browsecomp/) | 2025-04-10 | 让检索困难而验证成本低，改变持久浏览基准的评价人口及测试预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 参照与困难筛选](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dynamic-reference-必须与-agent-共享同一-live-state)已有筛选改变任务人口、验证与在线来源分工 |
| [Seed-Thinking-v1.5](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning) | 2025-04-10 | 首稿把同步长尾退出与版本化续跑分开，算法和可比评价另计；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Rollout](../../../../books/part-04-training-system/36-distributed-training.md#rollout-与-update-pool-的边界可以移动但-policy-identity-不能漂移)补最新策略完成份额这一可选同步退出条件；Ch32 算法已有覆盖 |
| [Kimi-VL 固定初稿](https://raw.githubusercontent.com/MoonshotAI/Kimi-VL/e4df4e7cff586fe7a4eccdecff477f950fb3b3e0/Kimi-VL.pdf) | 2025-04-10 | 变长视觉编码保二维位置，连接器缩短语言侧视觉序列而不省全量视觉编码；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 细节读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#让后续消费者承担细节读取)已有空间重组、全视觉编码与语言位置分账 |
| [MoC-System v3](https://arxiv.org/abs/2408.04307v3) | 2025-04-10 | 相对 [v2 原记录](https://arxiv.org/abs/2408.04307v2)新增中途故障微调实测与规模仿真，重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 有界近似恢复](../../../../books/part-04-training-system/35-checkpoint.md#精确恢复之外有界近似恢复是一项显式选择)与异步 pause/IO 已分账 |
| [Premise Verification v1](https://arxiv.org/abs/2504.06438v1) | 2025-04-10 | 区分原问题、逻辑式检索与独立前提判断，裸 RAG 可能降检测 F1；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Query Robustness Gate](../../../../books/part-07-agent/76-rag.md#query-本身也要经过-robustness-gate) |
| [NeedleInATable v1](https://arxiv.org/abs/2504.06560v1) | 2025-04-10 | 同一模型的坐标定位与语义查找不能合报，显式分表拓扑及序列化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 结构任务评估](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签) |
| [RAGME v1](https://arxiv.org/abs/2504.06672v1) | 2025-04-10 | 外部检索视频可分别作用于初态与去噪条件；动作动态与主体一致性可反向；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 采样初态与外部检索条件](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#写入协议正确以后仍要面对自产历史误差) |
| [KG-LLM-Bench v1](https://arxiv.org/abs/2504.07087v1) | 2025-04-10 | 固定给定子图时，命名、组织、语法与输入费用影响量尺；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 结构任务评估](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#结构任务直接验收集合关系和状态不以流畅解释代签)的图序列化配对 |
| [Neural Motion Simulator v1](https://arxiv.org/abs/2504.07095v1) | 2025-04-10 | 区分特定优化器的任务窗口需求与预测器的可用窗口，保未达到反例；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 转移准确率不等于规划可用性](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#转移准确率不等于规划可用性)新增任务需求窗和模型可用窗分测 |

## 4. 证据与知识整合

### [异步 KV 预取 v1](https://arxiv.org/abs/2504.06319v1)

[精确 v1 Alg. 1 与 Table 3/Figs. 3–5](../_sources/daily-20250411/EVIDENCE.md#异步-kv-预取-v1把下一块读藏进当前块计算)：本轮算 QK 时下一 K block 到共享 L2。H20/FP16/batch 64/输出 4K 的 XFormers 内核对照按 Table 3 具名列读（紧随原段两款 Qwen 顺序不齐）：Qwen2.5-7B `232.03→107.71 µs`，Qwen2.5-14B `272.19→143.94 µs`。另一个输出 2048 的单 H20 试验，7B 吞吐对 FA3 反慢 2–5%。L2 逐出与带宽争用须计，不能外推尾 SLO。

Ch54 只整合预取到实际消费间的 L2 留存和竞争，不写入吞吐保证；[实际段和独立 POST](../_sources/daily-20250411/INDEPENDENT.md#ch54-和-ch36-实际写后复核)已签。

### [Unifying AR and Diffusion v1](https://arxiv.org/abs/2504.06416v1)

[§§3–4 与 Table 11](../_sources/daily-20250411/EVIDENCE.md#ar-与扩散-v1逐位置时钟修正权限与缓存资格)：逐位置进度给出 settled/active/远区；因果历史不可读 active，揭露的 active 仍可修正。A100 80GB 同步数 8 样本的 Block `79→38 s` 是加 KV cache，缓存 MDLM `36 s`，不比等质量 AR 或 FlashAttention。

### [SPIRe v1](https://arxiv.org/abs/2504.06419v1)

[§§2–4](../_sources/daily-20250411/EVIDENCE.md#spire-v1接受进度不能代每轮成本)：512 context 的每轮进度实测 `3.401` 低于 MagicDec `3.891`，batch64 的 `2.78×/2.05×` 是两者相对 AR 的成本模型输出，非实测 TPS。稀疏消融和 70B 外推沿用进度，保 draft 训练与实际取放费用。

### [SVIP v1](https://arxiv.org/abs/2504.06606v1)

[§§3–5](../_sources/daily-20250411/EVIDENCE.md#svip-v1程序标签强度随证据类型而变)：程序运行、逻辑测试和独立感知分别标步骤，再由 MLLM 转写。固定扩展 `N=4` 是每步候选，不是四条独立全轨迹；Table 5 去程序同时换分解和判分者，不能拆成程序执行的单项因果。

### [A Sober Look at LM Reasoning v1](https://arxiv.org/abs/2504.07086v1)

[§§3–4、Table 3](../_sources/daily-20250411/EVIDENCE.md#sober-look-v1锁定产物后仍须重评测量合同)：同 checkpoint 的采样/环境波动与 LightEval 跨模型重评分看。在 Qwen2.5 Math-1.5B Oat-Zero 相对基底的 Math500 `51.7→73.5%` 是对“RL 全部无效”的反侧，不能把模型各自调参和不同预算说成严格的训练因果。

### [BrowseComp](https://openai.com/index/browsecomp/)

[作者 PDF 与官文](../_sources/daily-20250411/EVIDENCE.md#browsecomp难找易核与不代表开放任务)：基准 1,266 题，人核 1,255，367 可找、其中 317 与参考一致。Deep Research 有同型训练，单次浏览 effort、64 次重复采样和开放任务的搜索/长答证据成本不能合报。

### [Seed-Thinking-v1.5](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning)

[固定首稿 §§4–6](../_sources/daily-20250411/EVIDENCE.md#seed-thinking-初稿版本化续跑与-rl-算法评价分账)：完成份额 `α` 定义最新版本的 on-policy 人口，未完轨迹分给快照续跑；不能从引言 `3×` 分离它的效应或证明校正无偏。AIME avg@32 与 Codeforces avg@8/pass@8 分开；SimpleQA 相对 R1 反退，限步算法对照不代旗舰等 compute。

Ch36 只整合可选同步退出条件，不声称报告披露了固定退出事件、精确状态迁移或 off-policy 校正；[实际段和独立 POST](../_sources/daily-20250411/INDEPENDENT.md#ch54-和-ch36-实际写后复核)已签。

### [Kimi-VL 固定初稿](https://raw.githubusercontent.com/MoonshotAI/Kimi-VL/e4df4e7cff586fe7a4eccdecff477f950fb3b3e0/Kimi-VL.pdf)

[首稿与固定模型实现](../_sources/daily-20250411/EVIDENCE.md#kimi-vl-固定初稿视觉编码与语言-token-预算分开)：预处理按 patch 预算缩放再补齐，2×2 重组只把语言端内容位置降为四分之一，视觉端仍完整编码该网格；2.8B active 只述 decoder。4K 截图 ScreenSpot-Pro 的 34.5 不证明原像素全进入或等预算胜出，LongVideoBench-val 有反侧，MMLongBench-Doc 表与正文不齐；128K 不是长段无退化。

### [MoC-System v3](https://arxiv.org/abs/2408.04307v3)

[v2→v3 精确差额](../_sources/daily-20250411/EVIDENCE.md#moc-system-v3只报新增失败实测和模型边界)：OLMoE/Alpaca 微调中途单次注入中断，完整保存与每次保存 1/8 专家的七题均值 `64.09/64.06`，RTE `66.06/65.58`。不是逐步或持久恢复等价；规模、带宽与快照重叠结果是独立的模拟，既有两级 PEC、三缓冲不重报。Ch35 已有覆盖，不写 Books。

### [Premise Verification v1](https://arxiv.org/abs/2504.06438v1)

[v1 §§3–4、Tables 1–2](../_sources/daily-20250411/BATCH2.md#79-premise-verification-v1)：艺术域 KG-FPQ，Direct Claim / 原问 Embedding RAG 的 F1 是 59.70/48.78，逻辑式在两阶段才回到 73.97；用前提分类给原问题加提醒不等于查证所有事实。检测 F1、是非题回答和服务费用分账，Ch76 已覆盖。

### [NeedleInATable v1](https://arxiv.org/abs/2504.06560v1)

[v1 §§3–6、Tables 1–3](../_sources/daily-20250411/BATCH2.md#130-needleinatable-v1)：Table 1 的 Llama3.1-8B-Instruct 在坐标与语义组均值 6.16/65.74，Qwen2.5-7B 的 1M 变体在两组相对普通款反向变化。保表拓扑、格式、位置与不同题组；不将标称窗口或训练表异常数字写成通用增益。Ch66 已覆盖。

### [RAGME v1](https://arxiv.org/abs/2504.06672v1)

[v1 §§3–4、Tables 1–2](../_sources/daily-20250411/BATCH2.md#190-ragme-v1)：参考视频可提供 VAE 初态，或另外以时序编码后的 K/V 条件注入。VBench ZeroScope→RagMe 动态 .367→.692 但主体一致性 .962→.911，测试只限作者短片和配置；两路成本、真实运动及主体身份单列。Ch24 已覆盖。

### [KG-LLM-Bench v1](https://arxiv.org/abs/2504.07087v1)

[v1 §6–7、Tables 3/5](../_sources/daily-20250411/BATCH2.md#360-kg-llm-bench-v1)：固定边表的假名变换使 Claude .460→.504、Gemini .406→.358；不是统一增益。给定图的组织、提示、输入 token 和 exact match 分开看，不是检索得分。Ch66 已覆盖。

### [Neural Motion Simulator v1](https://arxiv.org/abs/2504.07095v1)

[v1 §3.5、Table 7 与附 B–D](../_sources/daily-20250411/BATCH2.md#365-neural-motion-simulator-v1)：为确认 Ch25 的长期知识缺口，仅对窗口定义、动作与物理步口径、失败案例做定点深入审阅，不改 6 分。Table 7 按「模型达到的窗口 / 受试 TQC 估计所需窗口」读：Reacher-Easy、Reacher-Hard 各 30/30，Cheetah 60/500，Acrobot 60/800。右值是受试 TQC 的需求估计，不是跨算法最短窗；附 C 的等 MSE 读数不拼入。Ch25 只整合参考环境扫时限与模型可用窗分测的诊断，不承诺实机或跨算法表现；[实际 POST](../_sources/daily-20250411/INDEPENDENT.md#ch25-实际写后复核)已通过。

## 5. 缺口与下一步

本窗终态保留项 不用于正面证据、Books 或无遗漏断言；按条件定点重开。

- Google Publications 逐稿日期、Meta FAIR 日级流、智谱/百度研究页、MiniMax Agent Tech Blog/中文历史切片尚未取得；按[实际停点](../_sources/daily-20250411/SOURCES.md#日级来源停点)，只在拿到可夹窗日级原件或带日期的具名实质原件时重开对应部分，不作全站无遗漏断言。
- FuseMoE 旧作者仓 API 限流不换路；已有两个精确版本没有可采新机制，若后得确切当窗固定新实现才打开代码事件。混元未访问，仅用户恢复授权时重开。

## 6. 复核

复核者：主线程 Codex（非作者）。

结论：通过

[整日独立回执](../_sources/daily-20250411/INDEPENDENT.md#04-11-整日非作者签收)覆盖日期、14 项全部证据和 Books、三个实际写后、约定来源与代表性排除；复用分批核对而不对宽榜无差别复审。V3 通过仅作格式与一致性校验。
