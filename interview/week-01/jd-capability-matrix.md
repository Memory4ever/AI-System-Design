# Week 1：AI Infra 岗位能力矩阵

整理日期：2026-12-07。唯一 JD 样本集：[2026-08-04 的原始 30 条存档](https://github.com/Memory4ever/AI-System-Design/blob/20407589620098ebaf209b5737a0510084907a63/interview/week-01/day-01-jd-collection.md)。AI Platform、LLM Serving / Inference、Distributed Training 各 10 条。编号 P / I / T 沿用存档；原表逐条链接到官方 JD。一个编号可支撑多种能力，不重复计为新样本。

**读表口径：**共同底座是多个方向共用的能力，岗位专项按主要负责的系统归类。Senior / Staff 栏是基于职责范围的面试解读，不是雇主的定级规则，也不是个人能力评估。样本不代表职位仍开放。

| 类别 | 要掌握的能力 | Senior 信号：能独立交付什么 | Staff 信号：能让哪些决策变得更好 | 原 JD 编号 |
| --- | --- | --- | --- | --- |
| 共同底座：性能与容量 | 从 workload 出发，用压测、profiling 和预算区分计算、显存、通信和排队 | 用受控对照定位瓶颈，说明收益在哪些负载下成立 | 建立团队共用的容量模型和验证方法，据此排序优化优先级 | P06、I01、I07、T02、T05 |
| 共同底座：可靠性与排障 | 用指标、日志、trace 定位故障，设计发布、恢复和回滚 | 复现故障、解释根因并验证修复 | 定义跨组件、跨团队的责任边界，降低同类故障复发 | P03、P04、I06、I10、T01、T03、T09 |
| AI Platform：模型生命周期 | 串起数据、训练、模型资产、评测与发布；将流程做成可复用的 API 和工作流 | 让一次模型变更从训练到上线可追踪、可回滚 | 定义多团队可接入的资产和发布契约，减少重复建设 | P01、P08、P09、P10 |
| AI Platform：GPU 资源与控制面 | Kubernetes 调度、资源管理、节点健康、多租户隔离 | 稳定部署工作负载，处理资源争用和故障 | 决定调度、治理和平台边界，让不同负载能共享资源且不相互拖垮 | P02、P04、P05、P07 |
| LLM Serving：单引擎性能 | 拆解 Prefill、Decode、KV Cache、batching、scheduler 和算子开销 | 从请求 trace 定位瓶颈，用对照证明改动收益 | 从模型、runtime 到硬件选对优化层，并说明适用范围 | I01、I02、I05、I08、I09、I10 |
| LLM Serving：容量与部署拓扑 | 从真实流量和 SLO 推容量，比较副本、并行、PD 分离与 KV 传输成本 | 给目标流量选部署方案，用尾延迟和达标率验收 | 制定不同负载的选型标准，权衡 SLO、成本和故障影响 | I03、I04、I06、I07、I10 |
| Distributed Training：扩展效率 | 将模型形状、并行切分、显存、collective、拓扑和 kernel 连起来 | 分解 step time，解释加卡为何没加速，并用数据验证 | 决定应改并行切分、编译器还是硬件配置，兼顾收敛时间和资源成本 | T02、T04、T05、T06、T07、T08、T10 |
| Distributed Training：训练状态与恢复 | 明确数据、optimizer、checkpoint、rollout 等状态的归属与恢复语义 | 注入故障，证明恢复后训练语义正确，而不只是任务能重启 | 定义训练资产与恢复契约，让框架、平台和训练团队共同遵守 | T01、T03、T09、T10 |

## 下一步：映射个人证据

先看 Serving，再用 Platform 补一条。每条候选材料写清「JD 编号 → 能力 → 我负责的决定 → 对照与验收 → 证据路径 / 未验证项」。[多 LoRA 白板 Mock](./2026-12-07-multi-lora-system-design-mock.md) 是练习证据，不替代线上压测、trace 或上线记录。个人 Top 10 差距和第 1 周验收仍待结合实证完成。

[返回面试 Checklist](../CHECKLIST.md)
