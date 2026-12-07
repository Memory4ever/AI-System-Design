# 2024-02-21 Daily：A 组独立证据及 Books 投影

复核者：非作者接力会话（Nash 为实际投影作者）。北京时间 02-20；从 [实际 §3–4](../../21/README.md#3-候选与判断) 逐一对齐 [原榜](https://web.archive.org/web/20240220051515id_/https://arxiv.org/list/cs/new) 的 22 个 New，原 HTML SHA-256 `ce22123f47c02a762df6819792a24f8d1ed6a4cbec0558afc7219d4f23612a1a`。本批 18 标准、4 深入；不代全日，也不写报告或 Books。

| New 确版 | 独立核对及 Books 边界 |
| --- | --- |
| N26 [RPO v1](https://arxiv.org/html/2402.10958v1#S3.E11) | §§3–4、Table 1：同 `Z(x)` 是附加假设；E11 实为负 cosine，若按相似度读与文字反向。GPT-4 对参考 Mistral-7B/HH 的 72.26/68.36/78.52，非人评。保仅报告，不采用公式为实现。 |
| N27 [Persona Drift v1](https://arxiv.org/html/2402.10962v1#S6) | Fig. 3 的 200 自聊人口与 §6/Fig. 6 的 20 有序组合是两组；后者以近似 MMLU 退步评权衡，不配平实际运行代价。术语可把“200 个角色组合”收紧为“随机角色对配置的 200 段自聊”，不认真人、身份或唯一机理。仅报告。 |
| N28 [GLoRe v1](https://arxiv.org/html/2402.10963v1#S5) | T1 的 13B GSM8K 前缀 0.73/0.81，T2 末答 0.85/0.80；Fig. 5 正确初稿可被修坏，Fig. 6 复排不等同 token。只取普通数学；仅报告。 |
| N73 [纯微调编辑 v1](https://arxiv.org/html/2402.11078v1#S3.T2) | 对应 **§3/Table 2** GPT-J 10K CounterFact locality 38.0→72.0，MEMIT 73.7 为文献值；§5 是生成副作用等后续分析。建议把 §4 的引用从含混的“§5/Tables 2–5”拆开绑定。Ch29 的目标/近邻/自由生成分验已覆盖。 |
| N92 [连续编辑 v1](https://arxiv.org/html/2402.11122v1#S4.T1) | Tables 1–2：20 轮 MEMIT 通用宏值 32.7→20.3；GRACE 保持该宏值不推出释义泛化或无遗忘。Ch29 同段已有当前、历史、未编辑与一般任务分责。 |
| N98 [Speculative Streaming v1](https://arxiv.org/html/2402.11131v1#S4) | §3.2/§4, T1/2, Fig. 5、App. B：已提交路径才能保主流 KV；OPT-1.3B SqlContext CR 3.57/墙钟 2.39×，EM 亦变；大树后段反退，温度实验不证明原 checkpoint 通用等价。Ch48 已有训练后 target 与验证/提交分责。 |
| N112 [PANDA v1](https://arxiv.org/html/2402.11161v1#S4.T3) | §2.2 的 1,688 个 FLAN-T5-XL 输出与 102 EM 假阴性不是 Table 3 的域外样本；NarrativeQA 的 44.76/19.11→87.52/87.72 是换评委，同答不应用来认证模型真实排名。仅报告。 |
| N127 [LaCo v1](https://arxiv.org/html/2402.11187v1#S3.T1) | **待改 §4**：Baichuan2-7B 的 Table 1 明列 LaCo **24.2%/23 层**、LLM-Pruner **24.2%/32 层**；不要写“邻近但不等剪枝率”。同表标称参数裁剪率，相异结构，非等 FLOPs/时延；T2 41.79/38.78 与 Reasoning 51.26/52.59 正确。Ch49 已有层裁剪的代理选择和真实执行分验。 |
| N164 [MoRAL v1](https://arxiv.org/html/2402.11260v1#S6.T1) | §4/§6：冻结 FFN、8 选 2，0.58/0.43、0.63/0.69 是 **arXiv 语料的合成 QA Table 1**。日报宜明记这个人口，不让“普通暂留 QA”看似 HotpotQA Table 2；后者 TinyLlama Filter 0.43/0.38、Faith 0.67/0.68，方向相同但不是同读数。不取语料专域内容。Ch30 已覆盖共享、专家池路由、兼容和留存代价。 |
| N182 [人/模型评委偏好 v1](https://arxiv.org/html/2402.11296v1#S3.T2) | §3.1–3.5/4.1、T2 的 1,418 是有显式约束提示的分析人口；模型评委换序也不使属性人工标注、因果或跨人群成立。仅普通合规聚合，保仅报告。 |
| N212 [AgentOptimizer v1](https://arxiv.org/html/2402.11359v1#S3.T3) | 良性代数 T3 30.0%、36.3%（合并消融）、38.8%，Fig. 2 有训练/测试分歧；不单归回退或早停。Ch78 的工具资产版本、真实测试与发布分责可承载，不取执行/工具生成操作。 |
| N232 [POVID v1](https://arxiv.org/html/2402.11411v1#S4.T3) | Eq. 5/§4.1、T3：模型 7B、一个 A100-80G、3+1 epoch；39.6/50.4/31.8 是 CHAIRs，受损单项 POPE 85.19<85.90，消融非全等预算，未证捷径消除。仅报告。 |
| N249 [Momentor v1](https://arxiv.org/html/2402.11435v1#S5.T5) | Fig. 2、Tables 3/5：R@0.7 12.4/8.1、mIoU 去 CI/NTP 29.3→27.6/25.4；IoU 严阈不等短段人口，时间粒度不越采样/标注。仅报告。 |
| N250 [Perils v1](https://arxiv.org/html/2402.11436v1#S4.T1) | §4.2/T1、§§4.3–5，人工每轮每模型 50、单标注者；8.06→14.6 是 bias，不是 BLEURT 或真实进步。换参照可见性的反馈器非同信息对照。Ch31 L1022 已保同源来源偏差和独立效标，不写不同任务的定值。 |
| N268 [何时检索 v1](https://arxiv.org/html/2402.11457v1#S7.T5) | T4/5，ChatGPT/NQ dense 0.506、Explain 0.550@17.8%，Explain 自身不检索 0.530；提示变化非门控净增益。Ch76 L2206 已分闭卷正确性和实际证据净效用。 |
| N287 [SimPlan v1](https://arxiv.org/html/2402.11489v1#S5.T5) | §§2–5/Fig. 2、T5：去显式更新的三项 0/0/0.64，相对 0.56/1/0.86；已知域、复杂场景和搜索预算是先决条件。Ch79 L92 后已拆合法枚举、真实状态和执行证据；只取良性符号任务。 |
| N300 [FlexLoRA v1](https://arxiv.org/html/2402.11505v1#S4.T2) | §3.2、T2/App. G/I：同坐标先聚合完整更新，再截端 rank；58.07/56.85 属异构 Uniform、FedAvg 两支，不是所有聚合器。Ch30 已写 dense 重建/截秩/通信和客户端回归分账。 |
| N327 [LongAgent v1](https://arxiv.org/html/2402.11550v1#S4.F6) | §§2.4、4/Figs. 5–7，18.9% 是论文对不同长度的作者汇总，不是固定百分点；只见本地片段、冲突重读和拒答有成本，非原生 128K。仅报告。 |
| N338 [Visual ICL v1](https://arxiv.org/html/2402.11574v1#S3.T1) | T1 与 Figs. 4–6，CIFAR10 0.75/0.68/0.84；100 候选/1,000 测试，示范替换不等同 token/图像信息量或因果。仅普通分类，保仅报告。 |
| N346 [零阶基准 v1](https://arxiv.org/html/2402.11592v1#S4.T4) | T2+T4：OPT-13B 全量是不同卡数的 29/161 GB、1.8/2.7 s，OPT-1.3B LoRA 又是另一比较；forward-mode 不是零阶/同精度。Ch28 L762 已写峰值与额外前向、质量和一阶回退分账。 |
| N457 [SPACE v1](https://arxiv.org/html/2402.11809v1#S4.T3) | §§3–4/T3/App. A.4：另训 SAR-SFT/AR 速率对照，batch 16 的 27.2/33.9/19.5，slot 更宽反慢。随机测试的有限指标非分布证明；目标身份、首拒绝/接受前缀的提交资格并不改。Ch48 已有 proposal、验证和提交界。 |
| N593 [SlimPLM v1](https://arxiv.org/html/2402.12052v1#S3.T1) | T1 NQ 支持选例；TriviaQA 92.25→92.00 明确只用 Table 1 的 Direct/最终 pipeline 对照，**不混** Table 3 的 Llama2-7B 代理行 92.75。T4 71.91 是小模型输出开销估算列，非全账/墙钟。仅报告。 |

本组未发现实际书写需要；N127 是须回查的精确对照错误，N164 人口、N73 定位和 N27 分母措辞按上表收窄。其余证据在所列标准/深入及采用边界内支持现有判断。没有做运行复现、来源全审或日级签收。
