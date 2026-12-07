# Daily Research — 2025-12-29

**规范：** V3
**窗口：** 2025-12-28T09:00:00+08:00 ～ 2025-12-29T09:00:00+08:00
**窗口说明：** 用户授权只补遗漏，保留原小时窗、原候选及有效证据；新增仅按前一完整北京时间自然日。
**补充窗口：** 2025-12-28 ～ 2025-12-28
**冻结候选日期：** [补查前原报告](../_sources/daily-20251229/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T17:55:47+08:00

## 1. 结论

旧小时窗检查 14 个每日来源，多模态提交查询 41 条且到尾；语言和 Agent 两组原入口超时，有界官方域和分类邻接补检。旧题摘判断覆盖 29 个身份（28 个潜在贡献、1 个范围排除），另定点复用一个相关身份。它们未经日期确认时没有当作当天候选。

本轮按北京时间 12 月 28 日补查，30 条具名线索的 arXiv 公告均可限定在 12 月 30 日，不移已有记录。WeDLM 作者初次发布为 29 日，非本窗。新增 1 个 DARE 训练实现修复家族，按受影响域深入核对，补清逐步去噪的轨迹记录为何漏一条转换就可能改变训练概率。在 [Ch33](../../../../books/part-04-training-system/33-grpo.md#diffusion-policy-的-credit-需要覆盖整条去噪轨迹)实际融入一处反例；本轮不宣称已运行、训练更稳或更快。详见[日期恢复与固定原件](../_sources/daily-20251229/SCAN.md)。

## 2. 来源覆盖

[本日原始记录](../_sources/daily-20251229/SCAN.md)保存查询、停止点、原始邻接和边界依据。下列目录段按本窗独立重读，不从前日报结论批量赋完成。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)原始2026首屏/403与12/28官方限定查询 | 受阻 | 本窗历史分页安全隔离，搜索空不证明零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)十项2026/See More同页；另重读原始Alignment Blog Dec19 Bloom/Oracles→Dec16→Dec12→Dec8→November，比较12/2809至12/2909 | 受阻 | Alignment历史切片已检查撤销该部分隔离；Research主目录缺口保留，不互相替代 |
| SRC-GOOGLE-AI | [DeepMind Blog正确page4](https://deepmind.google/blog/page/4/)原始24条Feb26至Nov25，December模型/研究字段最新Gemma Scope2 Dec19T12Z；[Research Blog2025](https://research.google/blog/2025/)Dec18→15→Nov12，比较12/2809至12/2909 | 受阻 | 两Blog历史段已检查撤销该部分隔离；publications首公开仍缺，?page=4无效不复用 |
| SRC-META-AI | [历史 publication page3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)1/02→12/26 AdvGame→12/18/16，page4 及 Blog2 邻接；复核同一论文原件 | 已检查 | 目录非全局排序；AdvGame 论文公告限北京时间25日，26日为同论文书目页，均不属本窗 |
| SRC-QWEN | [Blog](https://qwen.ai/blog)迁移、动态空、公开组件有限恢复及12/28官方替代 | 受阻 | 本窗历史目录隔离，旧2511不改归本窗 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates)原始12/01 V3.2→2026-04-24 V4，比较12/28至29 | 已检查 | 只更新目录段，不宣称全部研究零事件 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)26项至11/07；官方CLI changelog Dec24 0.68→Dec29 0.69五项实际核心说明与精确tag局部核准见SCAN | 已检查 | 0.69已贡献前关闭，不为不影响处置的日期继续请求，不移成本窗候选 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)公开all API11/11全2026，最早02/03；12/28官方替代 | 受阻 | 当前目录不保存本窗历史，有限替代后隔离 |
| SRC-ZAI | [Research第二页](https://www.zhipuai.cn/zh/research?page=2)累计18条无更多，Dec21 GLM4.7→Dec10/09/08/07；[release](https://docs.z.ai/release-notes/new-released)Dec22→Jan14，比较12/2809至12/2909 | 已检查 | 修正Research漏页，发布/论文日期仍分开 |
| SRC-BYTEDANCE-SEED | [论文/Blog原始API](https://seed.bytedance.com/en/public_papers)type1实际18,total94,next20，两置顶12/15、12/02后10/21至6/25；type2采用root本次HTTP200实际18,total45,next20，五置顶12/24→18→16→02→11/27及后段至6/25；独立比较12/2809至12/2909 | 已检查 | 不沿用Nash15/49旧数、不把混合置顶当全局排序；两类型分开，目录日编码不授精确上线/arXiv公告 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)原始两页，1/08→12/23→12/09段重比本窗 | 已检查 | 只该目录；不把旧ranking计新研究 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)Paper八项1/08→10/21；Blog15项日期空/有限路由恢复及12/28替代 | 受阻 | Paper段可查，Blog本窗历史隔离 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)12/13项1/27或28→12/23→10/27；[Agent](https://agent.minimax.io/docs/techblog.md)仅2026-05-13 | 已检查 | 重比12/28至29；Agent原始当前目录不保证2025完整 |
| SRC-ARXIV | 原 advanced submitted 12/27～29：语言、Agent 超时，多模态 41 条到尾；[cs.CL 月列表](https://arxiv.org/list/cs.CL/2025-12?show=2000&skip=0)编号 788～805 有界相关标题补检；本轮用[当期公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)、30 个精确 DOI 及当日登记负控核范围 | 已检查 | 常规新稿批次不落北京时间 28 日；原两组超时保留作发现限制，非例行或独立公开另证 |
| 表外：[DARE 作者仓库](https://github.com/yjyddq/DARE) | 只查作者 12-28 告知的 actor 修复与对应生成、回放消费的固定提交；历史 git 对照及 [本日 SCAN](../_sources/daily-20251229/SCAN.md)记差额 | 已检查 | 未执行训练、不采 2026 结果或无关算法改动 |

## 3. 候选与判断

新增一条作者发布，确证窗外的论文公告只留日期依据，不挪原候选或改其贡献判断。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DARE 逐步回放的轨迹记录修复](https://github.com/yjyddq/DARE/commit/03a4c8dc371622a7c81b4051936f40874f434247) | 2025-12-28 | 去噪块首转换可在循环外发生；固定状态和动作掩码成对，才能在相同条件比较更新概率；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 去噪轨迹论证](../../../../books/part-04-training-system/33-grpo.md#diffusion-policy-的-credit-需要覆盖整条去噪轨迹)，已通过实际写后复核 |

## 4. 证据与知识整合

以下保留原小时窗里的证据和判断；本轮差额在原块之后。

[ADMISSION](../_sources/daily-20251229/ADMISSION.md)逐项记录机制/反证与负侧理由。例如[WeDLM](https://arxiv.org/abs/2512.22737)的物理prefix/逻辑位置重排、[CoT度量反证](https://arxiv.org/abs/2512.23032)的budget及causal mediation、[VLA-Arena](https://arxiv.org/abs/2512.22539)的难度/干扰轴都有具体potential，不能降为“已有覆盖”。完整题摘不是精确正文/评价证据，当前不采用收益、安全、理论普遍性或Books命题。

29新增题摘现28 potential、1范围关闭（23161线性多任务回归缺当前主线关系）。MoVLR/MUSON原摘要关闭过早，按root纠错定点读exact v1，分别保留reward跨terrain/morphology转移与统一VLM消融、long-tail评价及CoT监督一致性反证。日期仍hold，不评分/不采用性能/安全，不称正文全审。无Books已有覆盖断言，恢复必要日期后再对实际owner及相邻段落。

本轮日期差额：现有 30 个旧身份的 arXiv 公告不属于补充窗口，原题摘处置的技术理由不变。WeDLM 在作者发布日与论文公告日分别处理事实，不混同代码、权重及技术正文。Meta 26 日书目指向 25 日已公开的论文，亦非今日材料。

### [DARE 逐步回放的轨迹记录修复](https://github.com/yjyddq/DARE/commit/03a4c8dc371622a7c81b4051936f40874f434247)

作者当天说明与[固定修复](https://github.com/yjyddq/DARE/commit/4521b4788a46afd950b372a8890daea6162ff2c0)支持的是一个生成/训练接口纠错：逐步记录模式本来就存全局初态，但每块先在后续循环外改变一批位置。旧实现只在后续循环记，如果漏了第一次变换，即使末态与记录数组长度看起来合理，学习侧仍可能把后一条掩码配到错误的前态。新分支记录块首写回后的状态和新揭示位置；训练端按第 i 帧求 logits、第 i+1 帧作标签，并按第 i 个掩码消费。合并步是另一定义；该版本的 Fast CJ-GRPO wrapper 未显式选择逐步模式，不能称默认路径启用或已经验证这项修复。

同批 [BGPO 更新](https://github.com/yjyddq/DARE/commit/d45020356a679afd3954cb6dfb6d3f84d946c54e)也改正对外 `log_prob` 的含义，区分掩码估计的序列代理与按采样轮交换的旧损失；旧策略更新本已使用逐轮 ELBO 口径，不能把此次变化说成完整目标才由 token 交叉熵改成序列估计。trainer 的概率比较仅在对应分支且拿到两种读数时记录差异，不是校正或运行验收。用固定源码作前后对照，未做 GPU 运行或收益测量，额外状态存储/重算要计费；不能从接口修复推得真实联合概率、无偏梯度或端到端效率。

Ch33 原有论证分清合并步骤与抽取步骤的代价；本轮只补充一条更前置的检查：逐步记录先保证相邻状态和相同动作掩码；终态文本相同不能代替轨迹完整性。实际段落与 Review notes 已保存，见[本日固定证据与草案](../_sources/daily-20251229/SCAN.md#12-月-28-日作者发布补检dare-逐步回放修复)。同一独立复核者已从磁盘核对改动、相邻论证和末注。

## 5. 缺口与下一步

恢复差额已同步：Seed type1/type2分别比较本窗；DeepMind正确Blog page4（最新December年度回顾12/23为既有事件回顾）及GoogleResearch2025 Blog、AnthropicAlignment已读邻接不再隔离。仍隔离的Google部分仅publications必要首公开，Anthropic部分仅Research主目录；不将Blog检查扩大为全源通过。采用root最新原始type2 18/45，而非旧15/49。

**终态保留项：** 机构历史日分页、MiMo Blog 仍是具体缺段，已按有限替代结果隔离；语言/Agent 历史主题入口超时保留为发现限制，常规 arXiv 批次及已查明公告不再列为待恢复。只有找到能覆盖本窗的机构历史分页、具名更早作者正文或非例行公告时，才定点重开受影响项。保留项不支持正面证据、Books 或无遗漏断言。

Christmas实际若Dec28 20EST公布，换算Dec29北京09恰为本窗不含右端，应属12/30，绝不由排期赋给具体ID。Kimi0.69已按精确tag与受影响factory的局部差额贡献前关闭，见[原始判断](../_sources/daily-20251230/KIMI_069.md)，撤销不影响处置的日期请求，不提前归本窗、不扩January。

## 6. 复核

复核者：Kepler（本轮唯一独立复核者 `01a1fdb5-e466-7b92-bbcc-019db8fb9719`）。

结论：通过

[本轮独立复核记录](../_sources/daily-20251229/REPAIR_REVIEW_20261121.md)核对原窗口与旧证据冻结、新材料日期和来源限度、DARE 必要实现证据、Books 写后复核和当前六节的一致性。[旧稿非作者复核](../_sources/daily-20251229/ROOT_ADMISSION_REVIEW.md)仅保留当时 14 源停点、11 项题摘及具名必要正文的已验范围，不代替本轮复核。
