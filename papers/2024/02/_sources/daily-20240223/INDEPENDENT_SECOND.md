# 2024-02-23 Daily：第二批三项及两处 Books 写前复核

复核者：主协调者（非日报作者）。来源窗北京 2024-02-22。只核新增三个家族及首批两条采用差额，不替代全日其它原榜、替换稿和机构范围。

- [N42 首层预计算](https://arxiv.org/html/2402.13388v1)：准入 2+1+2=5。按词 ID 可预存只依赖 embedding 的首层未旋转 Q/K/V，RoPE 在读出后才按当前位点施加。并行 FFN 直接消费 embedding 可构成另一表；串行 FFN 消费 attention 新值，不能沿用。§3 表按 Pythia/Mistral/假设中并行 Mixtral 的形状估计原权重和额外表，不是 wall-time。省算依赖驻留、查表带宽及词表规模。有限首层案例仅报告。
- [N322 高效 Transformer 的等任务计算](https://arxiv.org/html/2402.13934v1#S4.SS2)：准入 2+2+3=7。Theorem 4.2 是构造上界，限定 log-precision、指定 sparse/linear、block 为目标序列长度平方根数量级、常数深度；为同族 DP 构造加宽时总计算仍可到标准注意力的二次上界。Theorem 4.4 的下界再限 regular DP、输出长度与输入同阶，证明是信息瓶颈，不是 GPU 时间下界；受限算术过程在后节仍有可获益分支。与 Ch22 的容量/任务有界论证相符，不担保任意显式 KV、线性/混合状态等价。
- [R656 BABILong v2](https://arxiv.org/html/2402.10790v2)：重要修订，不重复计分。对读 [v1](https://arxiv.org/html/2402.10790v1) 和 v2 Table 1，QA3 同为 three supporting facts，但数据每题最少混入 facts 由 2 改为 4、max 320 不变。更新标题、摘要与 Fig. 1 的 11M 不能当独立 11M 实验；附录 A 仍说 10M 时仅取首 100 项，整集用于至 1M。只更正口径；如取得相同 seed、生成配置及 11M 的原始运行再重开，不增加 Books 性能或容量保证。

## 可采用的两个独立差额

- **Ch48**：现 [Verification 与 Exactness](../../../../../books/part-05-inference-system/48-speculative-decoding.md#verification-可以稀疏化但-exactness-不能稀疏化)有历史 KV 读及次级近似 verifier，动态树部分主要选执行前的候选预算；[ProPD v1 §4/Fig. 5、§5/Table 2](https://arxiv.org/html/2402.13485v1#S4)另显示同一次 target 验证在中间层已产生状态后，可让后段只验证未剪分支，保留完整目标的最终提交与缺路径时逐步回退。剪枝不是近似提交；只采用 greedy 原实验约束，不从结果推随机采样、缓存近并列或任意后端等价。切片 mask/调度、被误剪带来的通过长度变短，决定是否比原验证划算。批准一短段，勿与 LayerSkip 的浅层起草和动态候选树前置剪枝混写。
- **Ch13**：[LongRoPE v1 §§3.2–3.4、Tables 9–11](https://arxiv.org/html/2402.13753v1#S3)中非均匀按频率维的缩放与初始位置保护是两种自由度；先以位置表适配长训 checkpoint，再在冻结权重时搜索更长映射，短任务还可重找独立短窗表。并非任意更长窗改变一个频率就无损；只保存 checkpoint、目标窗、频率表及切换策略的版本关系，限制短/长任务独立回归。Table 11 的初始位置保护在最长设置收益不明显，正文不将其写成固定配方。插入现有 [位置频率与依赖距离](../../../../../books/part-02-model/13-position-encoding.md)的论证，不在 Ch22 重复容量，2048k 不作可靠任务证明。
