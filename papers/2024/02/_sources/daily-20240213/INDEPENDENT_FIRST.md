# 2024-02-13 Daily：首批独立校准和证据核对

复核者：主协调者（非本日作者）。在北京时间 2024-02-12 单窗内核[作者首批](ADMISSION_HANDOFF.md)。本批为四篇新作、两项重要修订和三项已触发合入，不签整日；原榜、其它主题和作者正文仍按日报 §5 处理。

| 材料 | 独立决定和实际证据 |
| --- | --- |
| [LTE v1](https://arxiv.org/html/2402.06126v1#S4) | 准入。§4 先把普通 FFN 划成聚类子份，保留原 activation，再以软加权训练 router、稀疏/阈值分离使后续固定阈值真正作离散选择；不是从头训练任意 MoE。Table 1 LLaMA-7B 的 ROUGE-L 容许差与 WikiText-103 PPL 容许差不相同，含 router 的 FLOPs 不是端到端收益；没有验证 dispatcher 实际带宽与负载均衡。区别于替换 ReLU，先核 Ch16 的计算/训练归属和 Ch21 已有路由，不以泛化样例作为新增依据。 |
| [RoCo v1](https://arxiv.org/html/2402.06262v1#S4.SS3) | 准入。§4.3/Fig. 4 用窗口与历史标准差构造不同可淘汰域，再在域内用按观察次数归一化的平均注意力排序；保护此前波动项不能预测将来必然读取。Fig. 4 是 Llama2-7B-Chat、CNN/Daily Mail、prefill 一次、0.5 压缩，不代表 decode；其它节的固定预算与任务不能合为同条件。追加每 head 二阶累计量、mask 及读取差异有代价；只在既有机制尚缺“可淘汰域”和“低分”分开的约束时考虑 Ch45 写入。 |
| [V-STaR v1](https://arxiv.org/html/2402.06457v1#S4) | 准入。生成器只把有正确结果的采样作为新示范；verifier 消费同题好坏双份、按 DPO 训练并在推理对多候选排序。Fig. 7 同一 DPO 模型的 Verifier@64 变高而 Pass@1 下滑，不能把验证器变成更好的生成器。GSM8K/MBPP 和 MATH/HumanEval 的训练/迁移、样本数和目标指标分开。结果校验不能证明每步，需计候选采样与验证费用。 |
| [长文校准 v1](https://arxiv.org/html/2402.06544v1#S4) | 准入。§§4–6 与 Table 1 检验部分正确的分布，Wasserstein/相关和两个阈值的覆盖—精度不是同一证据。较低准确度模型在个别数据的自一致性相关可更高；ASQA 的指标不一致，不能凭单排序定置信发布。多次生成、judge 误差和高成本是适用条件；先与 Ch66 的独立风险/覆盖分母作 owner 对照。 |
| [Sorted LLaMA v2](https://arxiv.org/html/2309.08968v2#S4.SS3) | 重要修订。对读 v1 的嵌套训练与 v2 附加的 §4.2–4.3，同稿新增两条输出路径，其中逐层置信退出并非 target 确认。Table 2 的 12 层 draft 在 PandaLM 94.07→80.86 ms/token、TriviaQA 91.27→110.50；反向结果成立于分别受限的输出长度和拒绝率，不能把浅层和完整目标的混合 KV 说成已实现免费恢复。原表对 Ch44/48 的 owner 无新约束，已有覆盖。 |
| [SliceGPT v2](https://arxiv.org/html/2401.15024v2#S4) | 重要修订。分别取 v1/v2 Table 1 及 A.3：OPT 512/2048、Llama2 1024/4096 变为统一 1024/2048，Llama2-70B 同标称 25% 由 4.35 到 4.60，dense 3.11 到 3.32。不能归因于一个超参；FP32 附表另改校准量。A.6 吞吐依不同 batch/GPU，不能把异配置同图当因果。Ch49 已分换基、删除维度、校准和验证，维持已有覆盖。 |
| [#5423 精确合入](https://github.com/ggml-org/llama.cpp/commit/2891c8aa9af17f4ff636ff3868bc34ff72b56e25.patch) | 准入且兼容性深入。Converter 产出的非因果 flag、专用 BERT 图和序列 mask 是连起来的；平均池化消费整份 batch，不能推断每条请求各自聚合，后续批量功能不得填进此版本。没有模型/数据的线上质量结论。 |
| [#5434 精确合入](https://github.com/ggml-org/llama.cpp/commit/3bdc4cd0f595a6096cca4a64aa75ffa8a3503465.patch) | 准入。右侧列数控制多列实例及 MMVQ 界，上游是否量化、DP4A 最低设备能力、慢 F16 路径还分别改变 dispatch 条件；不能把一条 DP4A 门当整个 API 的所有设备要求。用静态代码表明选核约束，不报脱离设备/shape 的推理倍率。 |
| [#5452 精确合入](https://github.com/ggml-org/llama.cpp/commit/3b169441dfe8e420f88d1592708cc2a871daadb9.patch) | 准入为下游重要修订，不重复计上游。reserve 决定布局及分配预算，allocation/multi-buffer 失败有单独分支；GGUF 内存对齐的常量只属于该资产，并非 GPU 页面大小。实例证明 allocator 掌权范围有变，不证 GPU 端到端加速或可复用所有图。 |

边界抽核：两篇代表排除中，2402.06196 是综述，2402.06264 所述交互展品是特定应用，不能从现有模型组合或导览表现提通用系统结论。原榜时钟不迁后日 PIVOT 正文，也不以历史部署创建当成功可达。其余替换稿、完整来源和未处置的 Books 差额留作者推进。
