# 2024-02-10 Daily：十二项 New 的独立确版证据复核

复核者：本对话主协调者，非日报作者。只核北京 2024-02-09 窗内候选，复用[归窗及准入](INDEPENDENT_NEW_ADMISSION.md)与当日原榜位置。本轮逐项对照作者 §3–4 与确版必要机制、评价和限制，不重新打开相邻日，不等于全榜或整日验收。

| 对象 | 证据与 Books 处置 |
| --- | --- |
| N27 [ApiQ v1](https://arxiv.org/html/2402.05147v1#S4) | §4 联合量化与低秩起点在传播后的输入上校准，表 2 的 2-bit Llama-2-7B 收益与 4-bit PPL 反向已核，表 6 的 6h 是量化阶段，不能顶替微调与服务账。已有章节负责参数化、量化与部署分界，此结果不提供通用位宽规则；通过仅报告。 |
| N118 [Learning Complexity Data Pruning v1](https://arxiv.org/html/2402.05356v1#S5.T3) | §3 从同模型多个深度聚置信，同窗表 1 图像评分时间与表 3 的 UltraChat 不同硬件/任务口径；同一 Qwen-1.8B 上 10% easy/10% Random/full 的 PPL 为 4.94/5.07/5.41，训练 epoch 对齐不等计算量对齐。通过仅报告，不改变 Ch27 的选择器默认。 |
| N122 [Noise Contrastive Alignment v1](https://arxiv.org/html/2402.05369v1#S4.T2) | §§3–5 对内相对归一和每回复拟合的目标有别；表 2 同 Zephyr-7b-sft 和四候选下的两组 GPT-4 代理分数及 MMLU 保留。官方 Zephyr-beta 与两种 reward 监督不能当受控因果基线；§5 非真实人群或固定 reward 的表现。通过报告限定的目标比较，不另写算法默认。 |
| N159 [IR-QLoRA v1](https://arxiv.org/html/2402.05445v1#S4.T4) | §3.2–3.3 统计校准与旁路的职责不同，表 4 的 4-bit 组合均值及 Other 子项反向，表 5 的 2.34/2.39 字段和 15.33/15.40 h 均已核；前者非 GPU 峰值、后者不是推理。通过仅报告。 |
| N241 [RepQuant v1](https://arxiv.org/html/2402.05628v1#S4.T7) | III-C 的跨算子重参数化与精度损失边界实际核过，表 VII 的 32.61/52.38/51.93 和表 VIII 的相同 51.93 不混成低比特无损；效率勾并非时延，优化秒数不是部署。通过仅报告。 |
| N45 [Temperature and MCQA v1](https://arxiv.org/html/2402.05201v1#S3.SS1) | §2.4/§3.1 的大卷 GPT-3.5、0–1 及 CoT p=0.406，与跨模型小卷分开；检验不显著不证明等效，更不跨题型/采样栈。通过仅报告或复用既有采样评估边界。 |
| N120 [Divide-and-Conquer Prompting v1](https://arxiv.org/html/2402.05359v1#S4) | §4 的指针编码、固定提示、固定深度、界限宽度和对数精度共同约束定理；外部反复调用提供另一种计算模型。§5.1 是两 API 模型的 200 对五位数测试；不等调用次数和时间，不把复杂度或受控乘法结果做普适性承诺。通过仅报告。 |
| N141 [LEAP v1](https://arxiv.org/html/2402.05403v1#S3.T1) | §3 的由示例归纳规则与最终判答分开；表 1 真实按模型、任务和 high/low-level 条件查过，包括 Gemini Pro HotpotQA 回落。不由相同示例数推出预算配平，不另整合。 |
| N184 [NoisyICL v1](https://arxiv.org/html/2402.05515v1#S1.T1) | 表 1 的 GPT-J 测试均值及 SST2 反例、验证集选强度、随机重复已分开；平均准确与 ECE 不担保单任务或部署。只报告扰动与选择的条件性，不新增默认做法。 |
| N301 [Algorithmic Learning Limits v1](https://arxiv.org/html/2402.05785v1#S4.T2) | 同分布合成 PEN，子任务熟练、联合训练样本开销和纯 PEN 控制分开；§5 不是对所有 Transformer 的理论。通过报告可核的反例，不把历史单实验升格。 |
| N312 [Reverse Curriculum RL v1](https://arxiv.org/html/2402.05808v1#S3.T2) | §3 的前缀与回报不等逐 token 正确标签；表 2 GSM8K 的 41.55/44.67/47.69/50.49 和 [表 4](https://arxiv.org/html/2402.05808v1#S5.T4) 的 44.6 独立对上。阶段数、额外示范、生成长度和最佳 checkpoint 不等计算预算。通过仅报告。 |
| N319 [Rethinking LLM Editing v1](https://arxiv.org/html/2402.05827v1#S3.T1) | Llama-7B/CounterFact 的直问与普通改写逐列核过；不同编辑载体、改写生成人员与回退率不因同一模型等价。只收常规事实改写评估，不收实施或可能被滥用的其他试验。 |

以上证据不新增 Books 写入，无写后动作。仍需另核其它 New、工程/来源与整日报状态。建议作者把 N312 的「表 4」绑定到实际 `#S5.T4`，不影响表 2 的链接或任何日期。
