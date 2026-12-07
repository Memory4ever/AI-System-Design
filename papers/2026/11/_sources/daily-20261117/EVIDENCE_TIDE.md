# 2611.17924v1 — TIDE standard necessary evidence

TIDE: Reclaiming Lost Performance in On-Policy Reinforcement Learning，exact https://arxiv.org/html/2611.17924v1 / RAW_html_17924.gz；Mon16资格既有。2+2+2=6：同步colocated RL把rollout/training间设barrier合理保障新鲜策略→将barrier移到optimizer更新、动态迁移/回收GPU并据trainer starvation反馈调阈值→保on-policy不必保阶段全局串行，但不能只回收尾部而忽略模型并行粒度、KV与训练尾负载。

实际完整题摘与§3–8/Alg1/T1–3/AppA必要案例；无代码运行/复现。§3 utilization-optimal是单GPU最大decode batch测量加实际training/weightsync，假定training已峰值；不是所有调度/通信/硬件上界，77–97%不等真实GPU算力占用。

§4已完成GRPO group先计算advantage再流入trainer，累积梯度且延后optimizer与gradient clipping等非线性wholebatch操作，仍等全batch；不丢长样本/不跨策略版本。浮点累积顺序与随机decode可能不同，论文未给逐梯度/学习轨迹等价验证，不冒bitwise或最终质量已证等价。TP训练整replica才可回收，FSDP有最小容纳state与reshard成本，不能任意单卡无成本缩放。

阈值B依据上一step是否trainer starvation加减固定ΔB，初值/步长默认8且可配置，不是真零参数/全online oracle。KV veto用源/目标占用和阻止过早migration，是当前step安全闸，不保证后续新增token不满。LeastLoaded destination迁移已生成tokens而非KV，目标需恢复prefill，不把逻辑request迁移称零copy cache迁移；每组affinity有prefix benefit，但不同step分布可突变。

TrainRouter初始64rollouts、尾部最多剩余1/4减少晚长样本不均，同时小批固定router费；不将经验参数当通用最优。TIDE-Megatron基Slime/SGLang，TIDE-FSDP基SkyRL/vLLM/FSDP2，后者额外CPU optimizer offload+packing；FSDP加rank需等待microbatch、CPU pinned gradient gather/rekey/weights重新拉与NCCL重建，整体2–3%overhead，非全GPU重配置。

§6 Text2SQL Qwen2.5Coder7B35steps/1–5轮每次cap3000，DAPOMath R1DistillLlama8B20steps/cap32000；8H200141GB NVLink、4H10080GB NVSwitch、4L40S48GB PCIe，single node。H200 Megatron TP2/DP，受限显存FSDP；precision/独立seed/CI/最终task质量在采用必要正文NotDisclosed。收益为各自colocated基线step time比1.16–1.36，非同绝对runtime跨硬件胜负。

RollPacker仅repurpose算法移植以比较，非原系统全实现；TLT offline draft消除了在线训练费但speedup分母是自身verl无spec，而非TIDE Slime/SkyRL，同图倍数不能证明TIDE绝对更快所有SD系统。反侧SD acceptance/额外prefill/内存影响可保为所评配置，非SD普遍无用。

T3累计消融新rollouts不同于E2E；H200 KV veto576.9劣无veto572.5，FSDP migration1052.4劣无migration1025.5而veto1002.9改善，不能全组件都正增益。FSDP本已含binpacking负载均衡，N/A不是未用。Text2SQL部分step无收益/负收益；4L40S短step暴露重配置费。6.4阈值policy对oracle只是ServingStudio trace replay simulation，不是各阈值全实机反复测。

AppA一例746→595s、idle20.8→3.2%，不代20step总体；训练尾仍剩idle。更大multi-node/NVL72、异步/分离池和SD组合均future，不授已验证扩展。具体Books采用命题/owner待对照，不预NC或整合。

## Ch31具体差额与窄PRE

实际读取Ch31系统成本从Actor/ref/RM/value清单到AsyncFlow字段ready/权重激活完整段、numerical identity及typedgraph/publish两段，并读既有跨pipeline SM复用/同pipeline尾部迁移两完整段与freshness交接。既有正文已承载尾迁移/KV重算与数据ready不等权重生效；不重复这些贡献。尚缺同一冻结policy本轮内部，completed-group训练可先开始而optimizer和非线性wholebatch操作必须等待最终梯度的具体前沿；它能解释为何on-policy不必等阶段全串行。拟插AsyncFlow完整段及其source marker之后、classifier-only成本段之前一段。

> 同一轮内也可保持生成策略冻结，却先用已完成的整组样本计算优势并累积训练梯度；需要等待全批的前沿可以放在 optimizer 更新及 gradient clipping 等非线性整批操作之前，而不必放在全部训练计算之前。[一条受限同步重叠实现](https://arxiv.org/html/2611.17924v1#S4)再把尾部请求合并、释放设备给训练，但回收必须满足完整模型并行组、训练状态容量与重配置条件；上一轮训练饥饿反馈只能调下一轮阈值，当前轮仍要检查接收端 KV 容量。迁移生成 tokens 后的重算、CPU 状态搬运及训练尾负载均计费，单节点吞吐收益不证明浮点梯度、学习轨迹或最终质量逐项等价；容量、版本或质量不能闭合时，保原同步全阶段执行，不用较高利用率取消全批更新前沿。<!-- source-family:SF-2026-ARXIV-2611-17924 -->

本人note拟：`SF-2026-ARXIV-2611-17924` — Daily2026-11-17；exact-v1 §3–8/Alg1/T1–3/AppA标准6与同轮冻结policy/整组advantage/梯度累积-v整批非线性更新前沿差额局部深入。保TP/FSDP回收粒度、B上一轮反馈/KV闸、token重算与CPU重配、TLT自身分母/仿真policy/消融新rollouts及退步；不授逐梯度/最终质量等价或多节点已测。未复现；实际PRE/SAVE/selfread/same sole POST以本日记录为准。
