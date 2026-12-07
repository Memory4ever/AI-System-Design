# 2025-07-22 Daily 独立日级核准

复核者：主会话（非日报原作者，未写 Ch24 或 Ch36）。范围仅 2025-07-21 BJT。此前 15 项证据及两处实际书稿回读不重做，见[候选证据](INDEPENDENT_EVIDENCE_20261123.md)、[首批和 #556](INDEPENDENT_ENTRY_20261123.md)、[Books 写后](BOOKS_POST_20261123.md)。本次针对补出的四项、来源、具名排除及分层反侧。

| 尾批 | 独立回读及结论 |
| --- | --- |
| [KiC v1](https://arxiv.org/html/2507.13666v1) | §III–IV，Table I 的 TruthfulQA API 账 $1.71→$1.15、准确率 69.77→63.89%，同表 MMLU Sociology 非同幅反退；Table III 只比较弱回答代表，不能替整条级联。接受成本需包含十次采样，不能以自动判分认证答案真值。证据通过；[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从经验-confidence-threshold-到有条件的-risk-contract)已有接受、升级、可靠度及完整成本分账，不冒称该经验阈值有风险保证。 |
| [THEATER v1](https://arxiv.org/html/2507.13758v1) | §§2.2、3.2/3.4，只核成对 judge 的防御度量。可核事实与人偏标签不是同真值，受测相对表现可反转；不把模型训练差或效果反馈解释成因果，不采用风险操作。证据通过；[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-的来源与支持关系必须先被审查)已分参考、准确率和格式偏差。 |
| [DiViD v1](https://arxiv.org/html/2507.13934v1#S4.SS2) | §3–4、Table 1：28.4% 联合正确不取代 94.1%/29.4% 的边际两轴；70.9% 是有限探针平均泄漏，不是零或因果独立。控制集有限、多设计变化共存，忽略去噪代价不成立。证据通过；Ch24 的全局/局部条件与因果边界未被改变，保反例于报告。 |
| [Generalist Forecasting v1](https://arxiv.org/html/2507.13942v1#S4) | §§3–6、Fig. 3/Table 2：ScanNet 深度逐例表现可能接近，两个训练/读出组合的深度 FD 948.14 与 222.92 仍远；后者在点轨迹则不总领先，分布聚合不是给每份历史的校准。证据通过；Ch25 区分被动预测和动作后果，仅报告。 |

## 来源、身份和分层抽检

- [原榜及本日来源查询](INDEPENDENT_COVERAGE_20261123.md)：655 个精确位置复算通过；新发现四项已实际回填 §3–4。校准前读过的题名路由不计证据；算本日 16 首次论文事件、1 个模型发布、2 个评价修订，共 19 家族，实际 Books 2 整合、2 已有覆盖、15 仅报告。作者源码/机制与事实不足的候选限定没有混用。
- 日频项逐行对读 [SOURCES](SOURCES.md)、[来源收尾](SOURCE_TERMINAL.md)与当日 §2。正式历史缺片和明确停查按具体原因处理，普通可见流仍按限定覆盖。Seed 论文和 Blog 的正常最小分页可见数据已再次复取（含 GR-3 的边界）；#127 的作者同核 PDF 比对复用且不成熟据为全部 Seed 覆盖。分别确认 Qwen 当日作者宣布与发布模型、Kimi/DeepSeek/MiMo 有界来源，Meta/Google/Anthropic等缺片不能由别的入口签成零。访问拒绝与正常验证未绕过。
- New 具名先后：Apple [原方 07-17 更新](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates)自行宣布同题报告当天已发布；EdgeVLA [IROS 2024 日程](https://mobile-manipulation.net/events/moma-iros24/)支撑旧题而非 2025 新机制；ClearVQA [ACL 原页](https://aclanthology.org/2025.acl-long.182/)只见 07 月，[06-05 早期作者树](https://github.com/jian0805/ClearVQA/tree/5c40d92eb7b2296dd5d3574447a57cacb02a8ce5)实际有 README、资产、评价与提示目录，不是明确同期论文正文或可证明的新比较，识别作具名首公开保留项。#245 只回读重叠声明和安全评价资格，不把 overlap 当撤回，未核可单独采用的防御证据、不进入 Books。#335 的 IEEE 发表先后仍按原件外缺收束。#62/#198/#584 只核身份和防御证据资格，不读风险操作。
- 抽样层：首批 `#42/#46`、后批 `#238` 加 `#132`（图结构等预算差未分离）、`#188`（移植短稿非模型可比内存对照）；Cross `#371/#400`（不同领域，不误认同名 scheduler）；Replacement `#483/#506/#550` 定点回读数、制品与版本差别，另复核 `#505/#558/#624` 精确相邻版的作者差异记录及当前版身份，`#583` 官方 v2 定位观点并非对照证据。不把抽样扩称全部 New、Cross 或 Replacement 均逐项原证审阅。

**结论：通过。** 尾批无新增写入，正文两项书稿已有覆盖须链接到相应小节；Seed 已恢复的可见原目录与仍不可证的 GR-3 早稿分开。确保当日 §5 将真实外部缺口和具名日期线索隔离，不用于正面证据、Books 或无遗漏断言；候选日期不改。执行 V3 与 diff 检查后可终结本日报。
