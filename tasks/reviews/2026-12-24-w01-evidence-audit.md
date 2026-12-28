# W01 证据审计与 Top 10 知识欠账

日期：2026-12-24。只审计证据与列缺口，不调整原 Plan，不自动升级章节。知识欠账和本人的职业能力不是同义词；有些事项是缺乏可复核证据而非缺少实际经验。

## 已核验的既有证据

- [多 LoRA 白板 Mock](../../interview/week-01/2026-12-07-multi-lora-system-design-mock.md)：能够设计 SLO、分辨首次调度等待并比较共享/独立部署。数字属于题设，非生产实测。
- 私有 Obsidian「LoRA推理对照压测」：已有单 adapter 与多路同时/分时的历史汇总。复核显示原始请求未收齐、到达模式有冲突、验收阈值与白板场景不同；不把汇总排名或 TPS 当作生产达标证明。内部报告与业务信息不复制到项目仓库。
- [Lab 00 验收](../../labs/00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)：同机干净环境、多 seed、交换顺序、失败注入与反例已通过本轮验收，E2；没有跨机器复现或断点续跑证据。
- [Ch4 复盘](2026-12-24-ch4-training-review.md) 与 [Lab 01 前置](../../labs/01-learning-from-data/PREFLIGHT-2026-12-24.md)：具备口述与手算参考，未跑 autograd 和正式泛化实验。
- [Top K 复盘](../../interview/week-01/2026-12-24-top-k-design-review.md)：设计复习通过，不替代独立限时 Coding。
- [个人 JD 能力矩阵](../../interview/week-01/personal-capability-matrix.md)：用于岗位差距对齐；不能把历史对话当作全部生产证据。PII 项目中的训练/划分是本人陈述，工作项目依旧独立于学习排期。

## Top 10 知识欠账（按推理系统职业主线优先）

| # | 主题 / 对应知识节点 | 已有证据与待补缺口 | 原计划内补强验收 |
| --- | --- | --- | --- |
| 1 | SLO、完整交付与 goodput（Ch42/46/56） | 白板与 Lab00 已懂分母；真实报告不足以复算完整响应达标率 | 同窗口、逐请求完成/超时/部分输出、入口与模型分母、成功延迟分开；Lab10/11 |
| 2 | GPU profiling 与 Roofline（Ch14/16/43/44/54） | 能指出 GPU utilization 不等于效率，缺可复读的硬件 trace 和瓶颈证据 | I02 访存/计算对照，再用 nsys/ncu 区分等待、内核、带宽；T19 |
| 3 | 多 adapter、调度与容量取舍（Ch30/46/50/56） | 历史报告和设计已有；缺控制到达轨迹、实际 cache hit、同 adapter 分段证据 | 等预算、等 trace、混跑比例与部署分别对照，写逐路 SLO/回滚；Lab10/11 |
| 4 | Attention、KV/混合状态预算（Ch14/15/19/45/54） | 已讨论缓存和模型，缺从 shape、精度到 bytes 和容量的闭卷推导 | W03 Attention/MHA/GQA/MQA，Lab02/03 full recompute vs cache parity |
| 5 | 投机解码有效收益（Ch48） | 有深度、接受长度讨论；未验证更深树的 verified tokens、完整响应 goodput 与成本 | 固定目标模型和 cap 等约束，比较 depth×cap、acceptance 与端到端；Lab10 |
| 6 | 梯度、objective 与泛化（Ch4/5） | 口述、手算与反事实方案已有；尚未实现正确性 oracle 和分布偏移验证 | Lab01 autograd、rule/linear/MLP、至少三类故障及 train 好 test 差反例 |
| 7 | 数据版本与评测隔离（Ch27/59） | 已理解验证集职责和 seed 不保证样本身份；工作数据独立性未审计 | Lab07/13：可回放合成 manifest、split 成员、训练 run 和模型版本；工作 PII 不另纳入 plan |
| 8 | 分布式训练与通信（Ch36–41） | 有 TP/NCCL 讨论，缺真实多卡 scaling 与故障边界 | Lab09/I04–I05，固定 global batch、测显存、step time、collective；GPU 可用后执行 |
| 9 | Checkpoint 恢复及任务状态（Ch35/训练生命周期） | Lab00 只能证明识别中断及独立重跑，不证明续跑正确性 | Lab07/I06：模型、optimizer、scheduler、RNG、data cursor，与不中断轨迹比较 |
| 10 | 平台可靠性与复用（Ch57–65） | 有部署及排障实践陈述，缺可归属的恢复、权限与多租户复用验收 | Lab12/13：一次可回放的故障/隔离/审计闭环，记录本人决策与证据；Agent Runtime 相关能力后续按原 Lab14/15 |

## 双语复盘记录

中文：本人说明错误梯度可能仍降低 loss，并指出 overfitting、distribution shift、生产上下文长度和模式差别。英文独立表达了 overfitting / distribution shift 与更长上下文的影响；通过辅导改进为完整英文表述。英文独立解释 gradient correctness 与 loss 下降的区别仍是表达补强点。本次双语练习完成，不计全英文 Mock、章节级别升级或任何独立实现验收。

## 后续

以上是已列出的知识欠账，并非额外新增计划。后续原任务按证据关闭。Ch1/Ch3 L3、Ch2 L2 仍需在 progress.yaml 单独核验；不以日志存在自动升级。
