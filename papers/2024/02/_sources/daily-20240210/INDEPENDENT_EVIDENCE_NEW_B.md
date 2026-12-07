# 2024-02-10 Daily：独立对读 Cross、Replace 与其余 New

复核者：本对话主协调者，非日报作者。北京 2024-02-09，复用[补批准入](INDEPENDENT_SUPPLEMENT.md)和[主题校准](INDEPENDENT_NEW_ADMISSION.md)，实际对照作者 §3–4 与确版。新机制、版本间变化及同版对照分开，不扩大到其它摘要或相邻日期。

## 两项 Cross、五项 Replace

| 对象 | 可采用证据及限制 |
| --- | --- |
| C382 [NFA v1](https://arxiv.org/html/2402.05271v1#S2.SS3) | 去初值的 NFA 与层级 PTK 加权的梯度结构分开；图 3 是四种子受控反转，图 5 是合成高初始尺度下按层限制更新的对照。精确起点结论不延续整个训练；不换通用 optimizer，报告通过。 |
| C414 [In-Context AR v1](https://arxiv.org/html/2402.05787v1#S4) | §§3–5 的增广与非增广构造不是同一命题，权重固定、位置和内层解的可表达性分开。[图 5](https://arxiv.org/html/2402.05787v1#S6.F5.fig1)与[图 6](https://arxiv.org/html/2402.05787v1#S6.F6.fig1)分别观察深度与 head 数，不等 OOD 泛化。报告通过。 |
| R480 [NeuralMatrix v2](https://arxiv.org/html/2305.14405v2#S3.SS2) → [v3](https://arxiv.org/html/2305.14405v3#S3.SS2) | 旧稿已有分段/矩阵映射和额外参数表（旧标 FP16），新稿弹性两轴分段和表 2 对照是采用边界。v3 表标 FP32 的 114/49.2 KB 不能当作新节省，亦不比 1 GHz/200 MHz 的跨版吞吐。按此限定报告。 |
| R539 [Lag-Llama v2](https://arxiv.org/html/2310.08278v2#S5.T1) → [v3](https://arxiv.org/html/2310.08278v3#S5.T1) | v2 两未见集、v3 七未见集明确分开；6.714→2.786 是 v3 零样本/微调的平均排名，不是绝对 CRPS 或前后版本进步；较少历史仍是目标域微调。通过仅报告。 |
| R570 [Headless-AD v1](https://arxiv.org/html/2312.13327v1) → [v2](https://arxiv.org/html/2312.13327v2#S4) | 普通模拟的提示条件、行为多样性与导航效果不同；替代目标同时改决策读口，不是纯损失对照。A7.T1 的 27/19 训练加评估小时不是配平的训练或在线收益。通过仅报告。 |
| R583 [RoSA v4](https://arxiv.org/html/2401.04679v4#S5) → [v5](https://arxiv.org/html/2401.04679v5#S5.T2) | v5 量化底座各适配策略新表、FP32 算子测试分开；表 2 的 QRoSA* 择优、11.1 GB 和 SQL 88.3 不能推一组全赢；图 6 的抽取 mask 微基准不代表端到端。通过仅报告。 |
| R596 [UALA v1](https://arxiv.org/html/2401.14016v1#S4.T2) → [v2](https://arxiv.org/html/2401.14016v2#S4.T2) | 两版表 2 的同列修正方向有异，HotpotQA 36.4/1302→38.4/925，StrategyQA 66.4/492→66.1/572；不是已证的重跑、等资源改善或机制变化。通过仅报告。 |

## 十一项剩余 New

| 对象 | 证据和 Books 边界 |
| --- | --- |
| N42 [InCoRo v1](https://arxiv.org/html/2402.05188v1#S3.T3) | 仅普通任务合计。表 1 两设备静态 20/92.6 和 16/78.3，表 3 第一设备动态总计 83.2/82.4/50.4 的不同去除项；不混方案与环境。仅报告，不采动作参数或安全承诺。 |
| N164 [UADF v1](https://arxiv.org/html/2402.05457v1#S5.T1) | 文本纠正与原声证据并读；ATIS/WSJ 纯 GER 与两种融合不同，表 2 最弱 ASR 控制的静态 1.51 与 UADF 1.52 提供反向结果。不把同 WER、速度、置信度或迁移当一件事。仅报告。 |
| N169 [QA-ViT v1](https://arxiv.org/html/2402.05472v1#S5.T3) | 表 3 Base 70.0/44.7、早 67.9/41.7、晚 72.0/48.7 等列可复核。问题是视觉后段的输入，条件化前的计算复用不同于后段测过缓存。仅报告。 |
| N290 [SpiRit-LM v1](https://arxiv.org/html/2402.05755v1#S3.T5) | 100k step 消融中的 Base 72.7/88.6 与去交织对照、语音/文字指标和 Text Only 的 MMLU 分开；只收该窗原论文抽象机制，不附后来权重及身份相关细节。仅报告。 |
| N330 [MC-ViT v1](https://arxiv.org/html/2402.05861v1#S4.F5) | 图 4 同 64 帧训练的预算曲线与图 5 各种归并规则分开；128 个历史表示、16 倍压缩和随机保留的替代不可混成单点收益。不是 LLM KV 无损管理。仅报告。 |
| N346 [CREMA v1](https://arxiv.org/html/2402.05889v1#S4.T5) | 表 5 分开两套准确率及只测 NeXT-QA 的 GFLOPs；V-only 71.6、自门控 73.0/1.46K、Concat 73.5/6.14K，派生模态和实际读取仍花钱。仅报告。 |
| N348 [Mamba-ND v1](https://arxiv.org/html/2402.05892v1#S5.T4) | 表 4 Alt-Directional/1D 控制及表 2 不等规模/资源确实不同；不能把逐轴展平和局部邻域当相同，或由顺序 scan 复杂度推出最优训练。仅报告。 |
| N363 [Interactive Agent Foundation Model v1](https://arxiv.org/html/2402.05929v1#S6.T1) | 表 1 的 CALVIN 链长和 Language Table 环境不能借效果；175h 指全部多源预训练。只留普通任务聚合，不采训练/动作配置、其它领域或上机保证。仅报告。 |
| N186 [RLNet v1](https://arxiv.org/html/2402.05521v1#S3.T1) | 限表 1 的干净图、自然损坏和非线性计数；50k 与 557k 不是实际通信体积或安全等级；同 50k 的表现仍依赖模型/任务。不采其它测试列及流程；通过限定报告。 |
| N268 [MATRIX v1](https://arxiv.org/html/2402.05699v1#S5.F6) | 仅匿名偏好聚合和普通通用基准对照，100 道题、35 个参与者、1,750 份判断不是一样的分母；表 4 的同 30B 6.99/6.99 不能证明通用能力无损。只报告经限制的人评方法，不采用生成流程或示例。 |
| N368 [SPHINX-X v1](https://arxiv.org/html/2402.05935v1#S3.SS2) | 只收 §3.2/图 3 的当窗论文：完全 padding 的跳过与部分信息保留的边界明确；模型族不同视觉塔/数据/训练策略不提供隔离墙钟。已知较早模型文件不改日期，也不作为当窗论文证据。仅报告。 |

以上候选无新增 Books 写入，独立确认的 Ch25/34 三段另见[写后验收](INDEPENDENT_BOOKS_POST.md)。尚不代替来源、排除与 §6 验收。
