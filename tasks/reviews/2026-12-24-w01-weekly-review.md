# W01 Review — 学习合同与知识树 / 岗位与能力基线

- 原窗口：2026-12-07～12-13；补做与复核截至 2026-12-24。
- 本次复盘已完成，学习 Gate 与面试 Gate 均为 partial / 未通过。日历已进入 W03，不代表 W01/W02 章节已全部达标。

## Time

- Planned: 18–22h（合计；10–12h 共享学习/Lab，5–6h 面试专属，3–4h 复验缓冲）。
- Actual: 未记录。本人 2026-12-24 确认记不清；不从聊天时间跨度推算有效学习工时。
- 预测偏差：时间偏差不可计算；进度偏差已观察到 W01 补做跨到 W03，PII 工作训练占用时间（本人陈述）。原预算是否可持续尚无足够证据，不改 2027-03-28 目标。
- 修正：从下一次实际学习开始记录每次投入分钟数、任务 ID、证据；共用产物只计一次。不要求补写无法回忆的工时。

## Planned Outcomes and Evidence

| 项目 | 结果 | 证据 |
| --- | --- | --- |
| JD、能力矩阵、面试差距 | 已整理 | [个人矩阵](../../interview/week-01/personal-capability-matrix.md) |
| 多 LoRA 白板 Mock | 已完成练习；非生产实测 | [Mock](../../interview/week-01/2026-12-07-multi-lora-system-design-mock.md) |
| Ch1～3 闭卷主题图 | 已记录有辅导的问答和图；等级未全部达标 | [主题图](../../interview/week-01/2026-12-10-ch1-3-topic-map.svg)、[progress](../progress.yaml) |
| Lab 00 实验合同与复现 | 本轮 E2 通过；同机复现，不声称跨机 | [验收回执](../../labs/00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md) |
| Top K | 口述设计通过；未证明独立编码/限时 Mock | [复盘](../../interview/week-01/2026-12-24-top-k-design-review.md) |
| Ch4 原 W2 前置 | 原理复习通过；L2，目标 L5 | [复盘](2026-12-24-ch4-training-review.md) |
| Lab01 原 W2 前置 | 设计已完成；正式实验未运行 | [前置合同](../../labs/01-learning-from-data/PREFLIGHT-2026-12-24.md) |
| 双语练习、Top10 欠账审计 | 已记录；英文梯度解释待补强 | [证据审计](2026-12-24-w01-evidence-audit.md) |

## Chapter Gates

| Node | Current | Target | Result |
| --- | --- | --- | --- |
| WORLDVIEW-WHY-AI-SYSTEM | L2 | L3 | partial：需独立状态流、数值预算与事前预测 |
| WORLDVIEW-AI-HISTORY | L1 | L2 | partial：独立说明三处旧方案共存边界 |
| WORLDVIEW-KNOWLEDGE-TREE | L1 | L3 | partial：独立定位节点、处理归属冲突并推导 |
| WORLDVIEW-WHY-MODELS-LEARN（前置） | L2 | L5（T02） | 口述通过；独立推导及实验仍待完成 |

## Experiment

- Lab00：固定输入、seed、对照与顺序；A/B 两种顺序下分别 A 12/12 和 B 9/12 按时且正确；B 仅预设超时项失败。
- 迟到组与超时组：正确响应均值降低但正确响应率也降低，按时正确率不变。先报告分母、完成正确性及超时，再报告成功响应延迟。缺跨机复现按本人本轮决定接受同机证据，不能推广为默认门槛。
- Lab01：前置手算与 synthetic split 设计完成，真实 PyTorch parity 不在本次验收范围。

## Compression

- 五条原则：业务完整交付优先；指标必须定义分母；受控比较后再归因；固定真实输入与模型状态而非仅 seed；梯度正确性、优化速度和泛化能力分别验证。
- 三类取舍：共享 vs 独立模型部署；heap/bucket/QuickSelect；规则/模型结合（工作案例只用于理解机制）。
- 两类失败：漏记超时使均值虚好；错误梯度或捷径特征使训练 loss 虚好。
- 一条公式：SGD θ_new = θ_old − η∇L；更新前梯度与更新后权重均要对照。
- 一个决策：先保可复现、可证伪的最低限度 Lab，证据不足不升级等级。

## Knowledge Debt and Next Steps

完整十项及既有模块映射见 [审计](2026-12-24-w01-evidence-audit.md)，不新增平行计划。
- W02 继续：Lab01 CPU autograd / failure modes / 泛化对照；原 T02/T03、I02 按依赖执行。
- 接续 W03：Attention/KV 白板不依赖 GPU，正式 Lab02/03 等 Lab01 验收与 checkpoint 交接。
- W01 结转：Ch1–3 独立闭卷补验；Coding baseline 独立限时与评分由本人自练补证；英文梯度说明补强。将其作为已有 Gate 欠账，避免重复计数。
- GPU：环境盘点线索有，但目标 GPU 上实际 profiler/带宽未验证。不阻塞 CPU Lab。

## Weekly Gate

- [x] 已保存可定位证据与不足；更新 progress.yaml。
- [x] 已区分设计、手算、实验与生产证据。
- [x] 已明确结转动作并记录工时未计。
- [ ] **Tasks Gate：未通过（partial）。** Lab00 通过，Ch1～3 尚未达到全部目标等级。保留原 Tasks Gate 未勾。
- [ ] **Interview Gate：未通过（partial）。** JD 矩阵与系统设计基线有记录；Coding 基线独立限时/失分主题与个人责任证据尚需补足。保留原 Interview Gate 未勾。

提醒事项的「分别确认 Gate；未验收写未通过」是记录动作；勾选这项仅表示复核完毕，不代表上述 Gate 通过。W01 移交为有明确未通过项的复盘收尾，W02 不提前勾选。
