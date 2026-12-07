# 2024-02-21 Daily：末组十二项独立证据与 Books 复核

复核者：本对话主协调者，非作者。复用[原榜和当窗准入](INDEPENDENT_ADMISSION_REMAINING.md)，逐条复核 §3/4 作者判断及精确 v1 的机制、对照、限制。只验收这十二项及下列定点修正，不代另外十八项或整日结论。

| 项目 | 实读依据与处置 |
| --- | --- |
| N471 [RetPO](https://arxiv.org/html/2402.11827v1#S4.T2) | Table 2 为在同 TopiOCQA 逐步移除组件和 teacher/蒸馏对照；MRR 变化不归单个控制，也不等最终回答。仅报告。 |
| N507 [Revisiting KD](https://arxiv.org/html/2402.11890v1#S2.T2) | §2 先拆目标类的质量与非目标类的相对概率；Table 2 OPT-125M 的教师、监督 KD 与 +ATKD 分别核对，Fig. 5 对照限特定学习状态。保更强教师的反例、非普适退化，不重复写同类蒸馏门槛。 |
| N519 [Learning to Edit](https://arxiv.org/html/2402.11905v1#S5.T3) | Table 3 去 in-scope 影响 S/P、去 out-of-scope 影响 locality；实际修改来自检索而非逐知识训练更新。只报告普通聚合，不采用不当编辑或操作场景。 |
| N520 [DLMA](https://arxiv.org/html/2402.11907v1#S5.T4) | Table 4 的人工评比与其他 judge 列分开；原与自产是不同人口，不能推同一测试集的提升或安全能力。仅取只读防御聚合。 |
| N540 [CoCo-Agent](https://arxiv.org/html/2402.11941v1#S5.T5) | Table 5 连续前三臂零历史，General 58.40/61.00/68.70；之后的历史输入不能做单变量分解或线上授权验收。仅报告离线口径。 |
| N558 [PrivateLoRA](https://arxiv.org/html/2402.11989v1#S4.T1) | 同非人物数据表的 FID 和 AUC 方向不同；不把固定诊断、训练稳定项转作差分隐私或未测条件的安全承诺。仅保防御聚合及不可外推范围。 |
| N592 [Model Tailor](https://arxiv.org/pdf/2402.12048v1#page=7) | 确版 Table 3 表头按旧任务、目标、平均及 H-score 分读，旧任务 58.26→60.18 与目标 71.58→75.40 不混成一项。局部补偿依赖近似曲率；无旧训练集时只是保持代理，并未认证真实存储或稀疏执行加速。仅报告。 |
| N653 [BIDER](https://arxiv.org/html/2402.12174v1#S5.T3) | Table 1/3 的 NQ token 与 EM 和 Table 6 的 0.10/1.08/1.18 秒分项均能对上；压缩后质量不一定增，不能外推生产尾部或证据完整性。 |
| N677 [AnyGPT](https://arxiv.org/html/2402.12226v1#S3.T1) | 表 1 各模态的 unit 与 RVQ 支持不同；共享生成序列不意味同一个 tokenizer、质量标尺或 kbit/s。只保一般接口示例。 |
| N679 [FFN Keys vs Values](https://arxiv.org/html/2402.12233v1#S1.T1) | Table 1 的 GPT-J specificity 与 Table 2 的 Llama2-7B 任务均值属于不同干预和人口，保反向任务与局部编辑边界，不当知识地址或整网因果。 |
| N705 [WorldCoder](https://arxiv.org/html/2402.12275v1#S3) | §2 的可查询转移及乐观目标接规划器；Fig. 5 仅良性游戏样本/成本，难关仍有失败、对照不能拼成部署。只有受控离线局部，不采执行工件。 |
| N708 [Adaptive Skeleton Graph Decoding](https://arxiv.org/html/2402.12280v1#S4.SS6) | Figure 10 的 Miqu-70B 两档同 AR 基线，带投机的 2.60× 不拆给图规划模块，易节点免验证不满足 token 层 exact target 验收。仅留作者实验及费用。 |

定点重查 A 组修订：LaCo 正文现在明确同 24.2%、分别保留 23 与 32 层；MoRAL 明指 Table 1 为 arXiv 语料合成 QA，不借 HotpotQA；Persona Drift 的两组分母分别为 200 段自聊/20 个有序组合。R1300 母稿 Table 2 的 GPU-hour 组不含 MODPO；本窗更正 `1→M` 是模型训练数量的不同口径，不推出实际耗时，保原首发日。
