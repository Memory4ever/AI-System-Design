# AI Infra 岗位能力与验收

G01～G10 按[个人矩阵](week-01/personal-capability-matrix.md)排序，M01～M08 对应[岗位矩阵](week-01/jd-capability-matrix.md)的八个能力域。从[统一日历](../tasks/STUDY_PLAN.md#执行日历)选[面试模块](README.md)，复用 T 模块的[实验材料](../labs/README.md)。Serving 的取样、对照、复测与容量测算见[专项补证](../tasks/todo.md#serving-投递补证)。

| 差距与能力域 | 面试模块 | 可引用的材料 | 现场追问 |
| --- | --- | --- | --- |
| G01 · 业务 SLO（M01、M06） | I01、I07、I13 | 同窗真实入口到完整交付的脱敏记录，按逻辑请求去重。[03B](../labs/03-autoregressive-runtime/README.md#b-工程验证) 只核对模型侧口径 | 没到模型的请求怎么算？解释部分输出、超时、失败、重试和合法分流，区分业务达标率与模型侧 goodput。 |
| G02 · 多 LoRA 归因（M05） | I08 设计、I09 读请求 | 全 A 与混流两组实测，同一批目标 A 逐请求配对，保留失败、批形状和命中记录 | 有差异时，多花的时间落在哪段？能排除工作量变化吗？漏掉失败样本会怎样？ |
| G03 · 容量与部署（M06） | I10、I13 | [11A](../labs/11-distributed-inference/README.md#a-机制验证) 路由回放，等 GPU 预算下「共享／固定分配」×「均匀／偏斜」四格测算 | 流量偏斜时哪些副本还能服务目标适配器？分适配器推算容量、切换与回滚阈值，标清估算及实测范围。 |
| G04 · 个人责任与影响（M01–M06） | I01、I14–I16 | 脱敏决策记录、采用方反馈 | 哪项决定由你推动？为何放弃备选？谁复用，如何验证？区分本人确认的贡献与团队成果。 |
| G05 · 故障恢复（M02、M04） | I06、I13–I14 | 事故记录或 T16 [13B](../labs/13-evidence-governance/README.md#b-工程验证) 回退演练 | 组件健康就能恢复流量吗？指出排除另一根因的证据、实际请求或资源的复验结果和防复发措施。 |
| G06 · Profiler（M01、M05） | I02、I09 | [10B](../labs/10-inference-serving-engine/README.md#b-工程验证) 可练读图。Serving 用 G02 两组各自的 profiler 与受控复测，按 run、采样窗和请求所在批次关联 | 怎样区分 host 等待、调度和设备执行？哪个复测结果能推翻判断？没有设备事件时保留哪些结论？ |
| G07 · 数据与模型版本（M03） | I11、I14 | T07 [07A](../labs/07-training-lifecycle/README.md#a-机制验证) 制品、T14 [12A](../labs/12-ai-platform-control-plane/README.md#a-机制验证) 版本记录 | 训练重试后，同名制品能直接上线吗？从制品追到训练 run、变换与数据快照，指出如何发现静默替换。 |
| G08 · 多租户控制面（M04） | I11–I13 | T14–T15 [12B](../labs/12-ai-platform-control-plane/README.md#b-工程验证) 争用记录 | 一个租户过载时保护谁？谁管配额、准入、路由和回退？用什么指标核实对其他租户的影响和资源归还情况？ |
| G09 · 训练扩展（M07） | I04–I05 | T10 [09B](../labs/09-distributed-training/README.md#b-工程验证) 单机多卡对照 | 全局 batch 固定，怎样由步时复算扩展效率？结合显存和同步等待指出哪些通信阻塞训练，不外推多节点。 |
| G10 · 断点恢复（M08） | I06、I14 | T09 [07B](../labs/07-training-lifecycle/README.md#b-工程验证) 续训、T10 [09B](../labs/09-distributed-training/README.md#b-工程验证) 分片恢复 | 重启后下一批样本变了，能接受吗？核查已消费游标、优化器、调度器与各 rank 随机状态，按预定容差比对连续训练轨迹，说明未覆盖的故障。 |

## 复盘与验收

在[周复盘](../tasks/templates/WEEKLY_REVIEW.md#面试专项)按 G 编号更新面试状态、证据范围、失分点和下次复测安排。[面试清单](CHECKLIST.md)只勾对应模块，岗位与职级见[投递条件](CHECKLIST.md#投递条件)。

面试通过只说明能回答追问。[多 LoRA 白板 Mock](week-01/2026-12-07-multi-lora-system-design-mock.md)的数字仅供推演。区分合成演练、估算与实测，缺原始记录写不可复算，缺设备写待验证。生产收益与跨团队采用需有实际佐证。
