# 学习与实践

先按[可用工时选档](STUDY_PLAN.md#如何分配实验时间)，从 [20 周日历](STUDY_PLAN.md#执行日历)找执行周 W 的首项交付，再进入学习模块 T 或面试模块 I。学习看章节掌握，Lab 看实验结果，面试看限时作答与追问。同一份材料可共用，工时只记一次。

| 要做什么 | 从哪里开始 |
| --- | --- |
| 查一章要学到哪一步 | [首轮优先级与逐章目标](CHAPTER_MATRIX.md#首轮优先级) · [学习清单](CHECKLIST.md) · [当前等级与欠账](progress.yaml) |
| 设计和验证实验 | [实验前置检查](../labs/README.md#实验前置检查) · [17 个 Lab](../labs/README.md) · [模型、训练与推理实验设计](plan.md) · [实验操作清单](todo.md) |
| 准备面试 | [六项训练与评分](../interview/README.md#面试模块) · [Mock 场次](STUDY_PLAN.md#面试练习与场次) · [双语简历](../interview/README.md#双语简历与项目证据) · [岗位证据](../interview/capability-coverage.md) · [分岗投递条件](../interview/CHECKLIST.md#投递条件) |
| 留下证据 | [章节证据卡](templates/CHAPTER_EVIDENCE.md) · [实验报告](../labs/_templates/EXPERIMENT_REPORT.md) · [周复盘模板](templates/WEEKLY_REVIEW.md) |
| 双周校准 | [判断能否按期完成](STUDY_PLAN.md#双周复盘) · [记录实际速度与预计日期](templates/WEEKLY_REVIEW.md#双周复盘) · [替换延期任务](STUDY_PLAN.md#中断与恢复) |
| 接续上次复盘 | [W01 结转项](reviews/2026-12-24-w01-weekly-review.md#knowledge-debt-and-next-steps) · [证据审计](reviews/2026-12-24-w01-evidence-audit.md) · [Ch4 闭卷复盘](reviews/2026-12-24-ch4-training-review.md) |

## 实验怎么接续

已有 [00A 同机回执](../labs/00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)。从 [01a](todo.md#1-学习信号与参考模型) 开始，先做 [90 分钟实操](plan.md#第一节实操)，完成 01A 后在 02A 保存 Decoder 参考，供 03A 和 07A 复用。按[实验索引](../labs/README.md#lab-索引)查前置和交付物，按[实验合同](../labs/LAB_CONTRACT.md#判定规则)判断证据。

A 验机制，可以交给下游。核心实验的 B 另验真实执行、故障与恢复。08B 必须实跑一条分支，其余按需要扩展。每周分别记录 Lab 阶段、章节等级和面试要求，任何一项通过都不能替其他项签字。

## 章节验收

按[阶段门禁](STUDY_PLAN.md#阶段门禁)分开记录首轮学习、完整计划和分岗投递。章节达到 L2 可计入首轮覆盖。未达长期目标继续保留差距，周目标通过不自动改写章节等级。

等级逐级累积。先写问题、假设和预测，再做推导、源码核查或对照实验，记录观察与预测的差异、结论变化和证据路径。复用同一份证据时，逐章说明它支持的判断。

| Level | 能力 | 通过证据 |
| --- | --- | --- |
| L0 / Unassessed | 尚未验收 | 允许已有经验，但不推定掌握 |
| L1 What | 知道对象、输入输出和知识树位置 | 闭卷 3 分钟解释，不依赖术语堆砌 |
| L2 Why | 能从问题、朴素方案和失败推导现代设计 | 回答 Why、trade-off、旧方案共存边界和相邻章节连接 |
| L3 Derive | 能推导核心公式、shape、状态机或资源预算 | 独立完成一个数值例子，并在验证前写下 prediction |
| L4 Source | 能把机制映射到 primary source 或源码 hot path | 保存版本、入口、关键状态/控制流和不能外推的边界 |
| L5 Experiment | 能用受控实验验证机制和失败边界 | 对应机制至少 E2，实测型目标另需对应设备、运行条件和恢复证据 |
| L6 Design / Debug | 能在未知场景中设计、诊断和优化 | 完成定量预算、故障假设、观测方案、替代设计，并通过 fresh-context challenge |

L1、L2 可用闭卷问答和概念图。L3 保留独立推导，L4 绑定版本。L5 需对齐矩阵要求，A 的结果仅支持已验证的机制，工程结论引用对应的 B。L6 由未参与原练习的复核者提出新条件并检查修正。

只有验收后才更新 [progress.yaml](progress.yaml) 的 `current_level`。既有项目、书稿和对话也需提供可定位的证据。未评估记 `unassessed`，进行中记 `in_progress`，达到逐章长期目标且累积证据齐全记 `passed`。缺少前置条件时标为 `blocked` 并写明原因，版本变化需要复验时标为 `refresh_due`。在 `knowledge_debt` 记录仍待推导或验证的部分。

## 专题与归档

- 专题可独立推进。[OPF 后训练与 PII 网关](topics/OPF_POST_TRAINING.md) · [个人 AI 能力产品](topics/PERSONAL_AI_CAPABILITY.md) · [Agents SDK 实操](openai-agents-sdk/README.md) · [RL 技术分享](rl-tech-sharing/README.md)
- 书稿验收与个人学习进度分开记录。[精修与理论补全](archive/books-plan.md) · [逐章验收](archive/books-review.md) · [早期精修](archive/books-refine-20261204.md) · [对话归档审计](archive/chatgpt-archive-audit.md)
