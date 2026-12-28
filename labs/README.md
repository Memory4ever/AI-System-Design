# AI System 实验路线

**先做一条能从头重放的链。** 从 [Lab 00 回执](00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)复用实验记录方式，完成 [01 的梯度与泛化](01-learning-from-data/README.md)和 [02 的 Decoder](02-token-to-transformer/README.md)。同一份权重、输入与参考输出供两条线复用。

- **推理**　02 → 03A → 10A → 11。先逐 token 判对错，再追请求在批处理、分页和跨进程传输中的状态。03B 与 10B 共用一次真实引擎压测，分别判定阶段瓶颈和调度取舍。
- **训练**　02 → 07A → 08 或 09。先确认快照能加载，再分开验证训练信号与并行执行。两条线在 12–13 汇合，14–15 验证 Agent 的信息与行动，16 做集成复验。

## Lab 索引

按[实验合同](LAB_CONTRACT.md#完成门禁)，**基础和专题只做 A 机制验证，核心做 A 和 B 工程验证**。前置列标明开始 A 所需的产物，集成验收另列。L6 和岗位专项只验对应能力，缺证时保留已通过的 Lab 阶段。章节以 [ROADMAP](../ROADMAP.md) 为准，时间见[统一日历](../tasks/STUDY_PLAN.md#执行日历)，记录用[实验报告模板](_templates/EXPERIMENT_REPORT.md)。

| Lab | 类型 | 章节 | 前置 | 必做与交付物 | 复用 |
| --- | --- | --- | --- | --- | --- |
| [00 实验合同](00-experiment-contract/README.md) | 基础 | Ch3、66–69 | — | 复用同机干净复跑与超时反例 | 01、13 |
| [01 从数据学习](01-learning-from-data/README.md) | 基础 | Ch4–5、27–28 | 00A | 一次梯度对齐与错误归约，一组配对分布变化 | 02、07 |
| [02 Token 到 Transformer](02-token-to-transformer/README.md) | 基础 | Ch11–18 | 01A | 一条 Decoder 链，交付可加载权重与全序列参考 | 03、04、05、07 |
| [03 自回归运行时](03-autoregressive-runtime/README.md) | 核心 | Ch19–20、22、42–45 | 02A | A 对齐 KV、采样和停止状态。B 实测阶段耗时与容量压力 | 05、10 |
| [04 条件计算](04-conditional-capacity/README.md) | 专题 | Ch16、21、36–37、49 | 02A | 固定专家路由，验分发、热点与溢出 | 09、10 |
| [05 多模态表示与生成](05-multimodal-representation-generation/README.md) | 专题 | Ch14、18、23–24 | 02A、03A | 同一网格对齐文本与观测，对比两种生成轨迹 | 06 |
| [06 世界模型与具身闭环](06-world-model-embodied-loop/README.md) | 专题 | Ch23、25–26 | 05A | 回放动作、真值、纠偏与安全降级 | 14、15 |
| [07 训练生命周期](07-training-lifecycle/README.md) | 核心 | Ch27–29、35、59 | 01A、02A | A 交付训练快照与推理制品。B 中断、恢复与损坏拒载 | 08、09、12 |
| [08 后训练分支](08-post-training-branches/README.md) | 核心 | Ch29–34、66 | 07A | A 对照 SFT、LoRA 与独立判分。B 实跑一条偏好或 RL 分支 | 09、13 |
| [09 分布式训练](09-distributed-training/README.md) | 核心 | Ch35–41 | 07A | A 对齐 DP、TP。B 单卡对多卡，追踪通信和故障恢复 | 12 |
| [10 推理引擎](10-inference-serving-engine/README.md) | 核心 | Ch42–44、46–50、54 | 03A | A 回放批处理、分页、投机提交。B 真实引擎单变量对照 | 11、12、13 |
| [11 分布式推理](11-distributed-inference/README.md) | 核心 | Ch51–53、55–56、62 | 10A | A 回放路由决策。B 双进程传输、故障恢复与 PD 预算 | 12、13 |
| [12 平台控制面](12-ai-platform-control-plane/README.md) | 核心 | Ch57–65 | 07A、09A、10A、11A | A 核对版本和幂等。B 验证实际路由、资源争用与重启 | 13 |
| [13 证据与治理](13-evidence-governance/README.md) | 核心 | Ch66–73 | 00A、12A | A 验证分组门槛。B 在 12B 的服务上做灰度与回滚 | 14、15 |
| [14 Agent 信息状态](14-agent-information-state/README.md) | 专题 | Ch72、74–77 | 13A | 同一小语料验证信息来源、更新、租户与删除 | 15 |
| [15 Agent 行动与工作流](15-agent-action-workflow/README.md) | 专题 | Ch66、72、78–84 | 13A、14A | 一项可逆操作验证授权、幂等、恢复与委派成本 | 16 |
| [16 端到端集成](16-capstone-ai-lifecycle/README.md) | 集成 | Ch27、35、42、56、59、61、66、73、81、84 | 00–15 完成 | 从干净环境重放数据 → 训练 → 服务 → Agent → 反馈与回退 | 回到对应实验 |

## 实验前置检查

只查本次要用的路径。预检结果和命令记在原实验记录里。先导样本不并入正式统计，完成预检也不能勾选 [A、B 或集成验收](LAB_CONTRACT.md#完成门禁)。

- [ ] **最小实现**　若只有说明或预案，先用一个固定输入跑通基线，故意改错一处让断言失败，恢复后重放。保存命令、输出和下游能加载的样例。把实现、排错、分析计入主动工时，卡住时在[周复盘](../tasks/templates/WEEKLY_REVIEW.md)写明首个断点和剩余工作。
- [ ] **训练与设备**　用 [07A 的制品](07-training-lifecycle/README.md#next-lab-handoff)核对参考输出。09B 在同机至少两张 GPU 上试跑一次小消息通信，确认每个 rank 的设备和结果。第二种实际互联路径只影响 [T20 拓扑对照](09-distributed-training/README.md#t20-专项验证)。
- [ ] **Serving 专项**　按[投递补证](../tasks/todo.md#serving-投递补证)核对 G01 授权入口样本能否关联回执。G02 需两份不同、兼容同一底座的适配器，分别发请求核对实际加载和路由的版本。缺样本或适配器时单列岗位缺口，继续可做的引擎实验。
- [ ] **引擎与平台**　压测前做[一对短窗](10-inference-serving-engine/README.md#引擎先导)，平台实验前做[双版本预检](12-ai-platform-control-plane/README.md#双版本预检)。若要复用两边的结果，先核对制品、请求和执行配置。

## 已有实验材料

- **00** [CPU 验收回执](00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)记录了同机干净环境复跑、故障和反例。跨机器复现尚未验证。
- **01** [数据切分与单步梯度设计](01-learning-from-data/PREFLIGHT-2026-12-24.md)可用于启动实验，仍需运行 autograd 和泛化对照。
- **02** [GDN 与 GDN-2 参考实验](02-token-to-transformer/runs/2026-09-03-gdn-gdn2/reports/2026-09-03-reference.md)仅验证 CPU 上的前向状态转移。
- **08** [Qwen3.5-4B MLX LoRA 报告](08-post-training-branches/runs/2026-08-20-qwen35-4b-lora/report.md)记录了 30 步冒烟实验。仓库中的 `adapter/adapters.safetensors` 为 **0 字节**，重新加载前需按[制品清单](08-post-training-branches/runs/2026-08-20-qwen35-4b-lora/adapter/MANIFEST.md)找回并核对原权重。
- **08** [L20 后训练实验套件](08-post-training-branches/l20-rl-suite/README.md)已有配置与本地评分器测试。30 条同分布样本复用验证题，须与 36 条分布外样本分报。训练仍处于 E0，尚无 L20 实测结果。

## 五条横轴复盘

用同一批证据追踪成本和状态如何变化，区分实现依赖与原理复用。

- **Compute**　01 → 02 → 04 → 08 → 09 → 10
- **Memory**　03 → 06 → 07 → 09 → 10 → 11 → 14
- **Communication**　04 → 09 → 11 → 15
- **Scheduling**　07 → 09 → 10 → 11 → 12 → 15
- **State**　00 → 03 → 06 → 07 → 10 → 12 → 14 → 15 → 16
