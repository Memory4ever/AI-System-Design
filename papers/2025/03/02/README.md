# Daily Research — 2025-03-02

**规范：** V3
**窗口：** 2025-03-01 ～ 2025-03-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:21:44+08:00

## 1. 结论

同期公告时刻表与归档 CS 原榜相互印证：本窗没有 arXiv 例行公告。确认并深入审阅 1 个候选：DeepSeek V3/R1 线上推理系统，披露了 Prefill、Decode 发端负载和专家接收端的不同目标。Ch56 吸收了收发负载不对称的反例和诊断方法，已通过独立写后复核。TC-MoE 的首公开归属另列，不计候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 第 15–17 页和 News RSS](../_sources/daily-20250302/SOURCES_A.md#来源和实际停止点)，Research 邻界 03-10／02-27，RSS 邻界 03-04／02-28 | 已检查 | 无窗内候选；RSS 不代替 Research |
| SRC-ANTHROPIC | [Research、Engineering、Alignment 与 News 实际续页](../_sources/daily-20250302/SOURCES_A.md#来源和实际停止点)，[独立月档具名补查](../_sources/daily-20250302/SOURCES_A.md#补查anthropic-alignment-science-blog)核作者字段 02-27、02-12 | 已检查 | 两篇均在窗前；没有用时区不详推断窗内事件 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页和官网 Blog 边界](../_sources/daily-20250302/SOURCES_A.md#来源和实际停止点)；Google Research 2/3 月 Blog、[2025 年主题论文页](../_sources/daily-20250302/SOURCES_A.md#补查google-research-论文目录)，language model 与 agent 均至第 3 页末 | 受阻 | DeepMind/Blog 已定界；Google Research Publications 无历史日级目录，主题样本无确认候选，不等于无遗漏 |
| SRC-META-AI | [官方 Publications 搜索第 9/10 页与 Blog 第 5/6 页](../_sources/daily-20250302/SOURCES_A.md#来源和实际停止点)，公告 03-13／02-28；另查推荐混排 | 已检查 | 旧直达目录正文不可读，已用官方替代入口定界，不宣称全站完整 |
| SRC-QWEN | [Blog 读到第 3 页末](../_sources/daily-20250302/SOURCES_A.md#来源和实际停止点)，北京时间边界 03-06／02-25 | 已检查 | 无窗内条目 |
| SRC-DEEPSEEK | [官方开放周索引、固定 Git 正文和带日期作者公告](../_sources/daily-20250302/ARXIV_DEEPSEEK.md#deepseekday-6-固定正文与实际窗) | 已检查 | Day 6 为当窗披露；Day 4 profile 不是新发布 |
| SRC-MOONSHOT | [Kimi Blog 03-03／02-19 边界及 Moonlight 权重、具名仓库](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点) | 已检查 | 无窗内候选；博客、模型和代码日期各自判断 |
| SRC-TENCENT-HUNYUAN | 既有用户停查；未访问，也未采用替代入口 | 受阻 | 用户解停后定点重开 |
| SRC-ZAI | [Research 第 2 页末、发布说明及相关开源仓库](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点)；当窗 CogVideo 两条均是 README 变更 | 受阻 | 旧 Research 目标日编目缺失；点查不能代替连续旧目录 |
| SRC-BYTEDANCE-SEED | [论文 2025 年目录第 4/5 页、英中博客边界与具名仓库](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点)；当窗目录唯一线索 [TC-MoE](../_sources/daily-20250302/SOURCES_B.md#tc-moe日期闸门) | 受阻 | 日期为机构目录字段；更早同核心稿的公开时间未恢复，未入确定候选 |
| SRC-BAIDU-ERNIE | [现研究站 18 卡、PaddlePaddle/ERNIE 发布与日期页及历史具名公告](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点)，近界旁证 03-16／02-18 | 受阻 | 旧博客未取得连续日档；仓库空日期页不是整个机构零命中 |
| SRC-XIAOMI-MIMO | [现论文末页、公司季度披露与初代仓库](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点)，这条公开研究线始于目标窗后 | 不适用 | 不将仓库提交当首公开日期 |
| SRC-MINIMAX | [英中目录、Agent Tech、News 分页与官方相邻公告](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点)，Image-01 02-28／Director 03-03 | 受阻 | 旧站未取回连续日期页；不能由两篇产品公告证明旧档无遗漏 |
| SRC-ARXIV | [同期规则、窗内多点历史榜与相邻公告](../_sources/daily-20250302/ARXIV_DEEPSEEK.md#arxiv窗口无例行公告) | 已检查 | 3 月 1 日没有例行公告；不以提交或快照抓取日归档；不否定来源之外的作者发布 |
| SRC-OPENREVIEW | 只为 [TC-MoE 同核心早稿及论坛](../_sources/daily-20250302/SOURCES_B.md#tc-moe日期闸门) 按需触发；正式 PDF/匿名附件可读，论坛与公共版本 API 遇验证 | 受阻 | 缺公开读者权限的同核心版本日期，不转为整会扫描或改用提交时间 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek Day 6：V3/R1 推理系统](https://github.com/deepseek-ai/open-infra-index/blob/3122a25220273cb0806f591e52c4171bd869d8ad/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) | 2025-03-01 | 披露不同阶段的 DP 请求分配与跨节点 EP 的不同负载目标；2+3+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 稀疏模型的收发负载](../../../../books/part-05-inference-system/56-inference-scheduling.md#稀疏模型请求队列背后的-expert-working-set) |

## 4. 证据与知识整合

### [DeepSeek Day 6：V3/R1 推理系统](https://github.com/deepseek-ai/open-infra-index/blob/3122a25220273cb0806f591e52c4171bd869d8ad/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)

[固定正文及公开日原件](../_sources/daily-20250302/ARXIV_DEEPSEEK.md#deepseekday-6-固定正文与实际窗)把生产系统负载拆为三项：Prefill 的核心 Attention 与输入派发、Decode 的 KV 工作与活跃请求、EP 接收侧最重 rank。旧 [V3 技术报告 v1 §3.4](https://arxiv.org/html/2412.19437v1#S3.SS4)已描述 P/D 分离、专家冗余和通信重叠；本次不重收这些机制。Day 6 的生产 Decode 是 EP144，旧版 profile 是人工均衡路由下的 EP128 描述，不能拼成测量对照或拿来证明某个 balancer 单独有效。

同篇 24 小时披露（北京时间 02-27 12:00 至 02-28 12:00）合并 V3/R1 与 Web、App、API，H800 每节点 8 卡，MatMul/dispatch 用 FP8，core MLA/combine 用 BF16。56.3% 是磁盘 KV 命中的**输入 token 比例**；Prefill 的节点输入速率含命中，不能与 Decode 的节点输出速率相加。并发、SLO、完整长度分布与匹配基线未披露。545% 用假设标价与 GPU 租赁费计算，不代表实际利润或完整成本。本次采用的是阶段与收发方向分账，不采用部署规格或性能倍数为通用结论。

书稿在[稀疏模型的调度对象](../../../../books/part-05-inference-system/56-inference-scheduling.md#稀疏模型请求队列背后的-expert-working-set)原有请求去向与专家副本分工处加入反例和观测条件：两个 rank 各发出 8 个派发条目，仍可集中为一侧收到 16 个；派发条目不等于网卡字节。只用这一例解释诊断和控制职责，具体性能仍由可比服务窗口验证。

## 5. 缺口与下一步

没有未处理的可执行工作。下列为本窗终态保留项，不以它们证明覆盖无遗漏。

- **本窗外部保留项，不用于正面证据、Books 或无遗漏断言：** [TC-MoE](../_sources/daily-20250302/SOURCES_B.md#tc-moe日期闸门)缺能绑定同一核心正文的、带公开读者权限的 OpenReview 履历、同期官方公开快照或作者正式发布；只定点重开该事件。匿名与正式稿方法和主要对照没有确认到独立的重要修订；不改其他日期。公开 artifact 的 07-25 负分支纠错另属窗外，不回填。
- [Google Research Publications](../_sources/daily-20250302/SOURCES_A.md#补查google-research-论文目录)只有年和主题目录；[智谱、百度、MiniMax](../_sources/daily-20250302/SOURCES_B.md#已核来源停止点)缺可回溯至本窗的旧目录。它们各自只在可复取的官方历史日档或绑定具名原件的同期公告出现时定点重开，不以相邻旁证背书全站。混元须用户解停才重开。

## 6. 复核

复核者：Leibniz（非作者，日级独立复核）。
结论：通过

[整日独立复核](../_sources/daily-20250302/INDEPENDENT.md#签收范围)覆盖全部到期来源及实际触发的 OpenReview、唯一候选的日期与证据，以及 [Ch56 实际写入](../_sources/daily-20250302/INDEPENDENT.md#ch56-写后复核)。[分层抽样](../_sources/daily-20250302/INDEPENDENT.md#整日验收分层抽样)记录了 A 组 12 项、B 组 10 项代表样本，另核 TC-MoE 的归属和窗外纠错，以及 arXiv/DeepSeek 首批日期与去重样本；不视为全站逐项重读。V3 结构、一致性、相对引用及 Git 空白检查通过，机器校验不代替语义复核。§5 的外部保留项维持隔离。
