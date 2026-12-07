# 2025-03-28：末三项具名修订的作者证据

仅处理官方 03-27 CS 原榜 Replacement #460/#465/#471。已实读相邻原件和下面的差额、反侧及 Books 对照；三项按[独立回执](INDEPENDENT.md#末三项具名修订独立准入及必要证据)进入日报且仅报告，#471 的作者措辞已按意见修正，待定点回读。不认作全球首次公开，不重评原论文，不重开宽榜。

## #460 SGDRC v3

[Missile v2](https://arxiv.org/html/2407.13996v2#S5.SS3) 已用 shadow page table 按 VRAM channel 隔离，且已有计算调度和端到端测评；不能把这些旧机制都归给 v3。[SGDRC v3 §7.2/Fig.14](https://arxiv.org/html/2407.13996v3#S7.SS2) 新的窄处是按是否共驻，给被识别的 memory-bound 张量选择全通道或隔离布局；跨 kernel 的中间量须接上原 producer 的布局。§9.1 Fig.16 显示不复用中间张量时显存近翻倍，复用后下降，不能省略额外驻留、离线 profile 和重新布局成本，也没有给任意硬件的隔离能力。

[v3 §9.2–9.3/Fig.17](https://arxiv.org/html/2407.13996v3#S9.SS2) 是单机 Tesla P40 / RTX A2000、作者所用 LS/BE DNN 与车用请求 trace 回放，无 dynamic batching。作者定义 LS SLO 为并发服务数乘各自隔离 p99；静态 SGDRC 也作为基线，部分原始吞吐低于多流、但多流的 LS tail 与 goodput 较差。新结果只表示这套工作点的资源隔离折衷，不能与 v2 的 PCIe 结果拼成同一机制的收益；不授 MIG、跨租户安全边界、在线 LLM 服务或普遍 p99。**重要修订拟仅报告。** [Ch54「HBM Partition 是可版本化的 Runtime State」](../../../../../books/part-05-inference-system/54-gpu-memory.md#hbm-partition-是可版本化的-runtime-state) 已区分重分区提议、实际状态和静态退路；此定点保 DNN 的双布局开销，不申请 book 写入。

## #465 MagicDec v4

[v3 §3–5](https://arxiv.org/html/2408.11049v3) 已有长上下文草稿 KV 压缩、草稿预算和使用 StreamingLLM 的静态压缩评估。[v4 §4.4/Fig.5](https://arxiv.org/html/2408.11049v4#S4.SS4) 新增 Llama-3.1-8B self-speculation 的三项 RULER、32K context 的实测接受率，配入成本模型比较固定 SnapKV 与按 query 搜索的 PQCache。常用词抽取/问答时接受率接近，静态免掉重复选择，估计更优；多 passkey 任务中动态选择因接受率改善可取更长草稿，批量继续增长又会被 KV search cost 吞没。图上的 speedup 是代入实测接受率的**理论预测**，不能当同负载的实测端到端速率，更不等于压缩 target KV。

[v4 App A.3 Tables 4–5](https://arxiv.org/html/2408.11049v4#A1.SS3) 的自有后端和 MLC-LLM 相互旁证趋势，后者 verification time 含一步 draft decode，不可直接做统一延迟比。需要把选择、额外状态访问、起草与验证统一纳入资源账。**重要修订拟仅报告。** [Ch48「从 Accepted Progress 到真实成本」](../../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 已给按提交量计费的回本判据；有限任务的阈值换后端、batch 或长度就不能复用，不申请 book 写入。

## #471 Relevance Judgments v2

[v1 §5–7](https://arxiv.org/html/2409.15133v1#S6) 已讨论模型生成 qrels 的局限，也已给出判断者因额外人标或池化拥有被测系统缺少的信息这一例外。[v2 §§5–7](https://arxiv.org/html/2409.15133v2#S6) 新增的是形式化：Theorem 1 的理想排序仅对固定、不完整的 qrels，以及偏好将其中已标相关文档排在前面的指标最优；不适用于任意实值指标，也不等于生成标签的 judge 自己运行就能达到该理想排序。v2 还明确反对在未知预训练数据内容时假定其中含有相关性判断。未来系统找到池外相关文档或已有同样标签，仍不能把固定 qrels 当真实能力上界。

v2 的理由来自文献与构造论证，**没有新跑的模型横评或普遍保证**。标签采集、pooling 审查和独立人评均有成本；作为辅助核标或训练的弱标签，与作为独立真值不是一件事。**重要修订拟仅报告。** [Ch66「Reference 的来源与支持关系必须先被审查」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-的来源与支持关系必须先被审查) 已分 reference 资格和同源循环；这条 IR 例外作为评估边界保存，不申请 book 写入。
