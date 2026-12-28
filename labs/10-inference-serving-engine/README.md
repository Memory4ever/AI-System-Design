# Lab 10 — Inference Serving Engine

**释放一个执行槽，是否真能让更多请求按时完成？** 静态批在长度相近、到达稀疏时易管理。长短混合时，补位可减少空槽，分页能缓和连续分配压力，投机则有机会减少串行轮数。三种机制需要分别验证。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `INFER-REQUEST-LIFECYCLE` / `INFER-PREFILL` / `INFER-DECODE` | Ch42～44 | 单请求语义 prerequisite |
| `INFER-CONTINUOUS-BATCHING` / `INFER-PAGED-ATTENTION` | Ch46～47 | Iteration 与 memory owner |
| `INFER-SPECULATIVE-DECODING` | Ch48 | Proposal/verify/commit owner |
| `INFER-TENSORRT-LLM` / `INFER-VLLM` | Ch49～50 | Execution plan / engine integration |
| `INFER-GPU-MEMORY` | Ch54 | Capacity envelope |

## Prerequisites

取得 [Lab 03A](../03-autoregressive-runtime/README.md) 的单请求参考、KV 与采样接口即可开工。B 与 Lab 03B 共用单 GPU 引擎、请求清单与轨迹，独立判断调度或分页效果。

## A 机制验证

调度器分配执行机会，分配器维护 KV 页，验证器决定可提交的 token。先手算两槽中 A、B 各余 1、5 轮，队首 C 需 2 轮时，静态批和动态补位下 C 各在哪一轮完成。

1. 用两槽、三条长短请求回放串行、静态批与逐轮补位，固定分配方式。逐轮核对成员、排队、可见 token 和结束原因。
2. 固定调度，只改变连续或分页分配。记录页映射、尾页空隙与引用计数。共享尾页后单边写入，故意跳过写时复制，确认能检出污染。恢复后抢占、取消并重试，核对页面回收且无重复交付。
3. 在小词表上穷举全收、首拒、中拒和提前 EOS。greedy 对齐目标独跑序列，随机采样核对接受概率与拒绝后的残差分布。逐步检查草稿、目标各自的有效前缀和下次输入。

## 引擎先导

先在真实 GPU 引擎上用同一到达清单跑一对短窗，基线和候选只改一个调度或分页参数。核实开关生效，检查客户端计时、请求完成和输出语义。换用兼容模型时两臂共用新模型和独立参考，单列结果。

另开 profiler 重放，按运行 ID 和窗口区分计时与采样。选一条请求，在采样记录中从请求 ID 追到所在批次、GPU 事件和返回结果。分别记录每窗起止时间、准备与分析工时，再按[正式测量方案](../../tasks/plan.md#先冻结可比条件)估算重复、采样和恢复开销。先导窗不抵正式八窗。

## B 工程验证

1. 锁定真实引擎和版本，从 API 沿源码追踪一个请求直到调度、KV 管理、worker 和流式返回。选一个调度参数做对照，也可只变页配置，核实开关实际生效。
2. 按[共享测量方案](../../tasks/plan.md#先冻结可比条件)，长短均匀与长请求偏重两种组合各测低负载和压力档。每档基线与候选使用相同到达清单、权重、精度、采样、预热和 SLO。每轮八窗与 03B 共用，两臂各留排队、批成员、KV、GPU 利用率和 profiler 证据。
3. 单独注入突发或取消，跟踪拒绝、抢占与资源回收，恢复低负载后检查新请求。分组核算按时正确交付和最长等待，判断策略是否值得保留。

分组报告 TTFT、TPOT、E2E、尾延迟、请求与 token 吞吐、合格吞吐和饥饿。失败与超时保留在到达分母，重试按逻辑请求去重，全部尝试计成本。另报页占用、抢占和重算。

## Acceptance Criteria

按[实验合同](../LAB_CONTRACT.md)分别验收。

- [ ] **A** 三种调度同语义，分页负控能发现污染或泄漏，投机接受与拒绝均通过目标分布和回滚检查。
- [ ] **B** 用单变量实测、故障与恢复证据解释吞吐、尾延迟和公平性的共同变化，给出取舍及不确定性。无需预设吞吐提升或尾部恶化。

**选做**　实测投机解码时固定调度和目标模型，仅改变草稿长度。报告草拟、验证、回滚与每个实际提交 token 的总成本。适配器混流与 MoE 另开对照。

## Next Lab Handoff

10A 交给 [Lab 11](../11-distributed-inference/README.md) 请求与 KV 身份、调度事件和回放入口。10B 给 Lab 11、13 客户端事件、引擎配置、实测 SLO 与恢复轨迹。

**引擎专项**　vLLM 请求轨迹可供 [T22](../../tasks/CHECKLIST.md#t22-inference-runtime-l6-track) 诊断。[T19](../../tasks/CHECKLIST.md#t19-gpu-与-cuda-l6-track) 需另核 TensorRT-LLM 构建制品、实际执行路径与形状对照。只做一条引擎路径不能同时验收两项。

**[Serving 专项](../../tasks/todo.md#serving-投递补证)**　G01 另接同窗业务入口样本。10B 轨迹可供 G06 练习诊断。解释 G02 混流差额时须取混流两臂自身的 profiler 记录，按运行、窗口、请求与批次关联，不能借用调度或分页对照的设备事件。
