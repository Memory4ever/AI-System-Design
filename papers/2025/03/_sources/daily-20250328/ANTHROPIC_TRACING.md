# 2025-03-28：Anthropic Tracing 联合发布正式证据

## 身份与边界

[作者导读](https://www.anthropic.com/research/tracing-thoughts-language-model)的 [News 同 slug 记录](SOURCES.md#anthropic-tracing-日期恢复)为 `2025-03-27T09:16:00.000Z`（北京 03-27 17:16）。独立准入确认 `3+2+2=7`。导读同发两份 03-27 原稿，一项联合发布、两个互补主张；不将导读、论文和视频拆作多个家族。以下只核方法和无害案例，不采用其他案例。

## 方法：提出路径假设，不把图当原模型

- [The Local Replacement Model](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#00building-local-replacement)：跨层 transcoder（CLT）从各层残差流读取稀疏特征，并用这些特征近似同层和后续层的 MLP 输出。不冻结 attention 的普通 replacement 在作者选定的预训练式提示上，18 层模型所测最大 CLT 的 next-token top-1 只和原模型吻合约 50%；样本限原模型答对且置信度低于 80% 的目标 token，不是通用准确率。局部版本则冻结给定提示的 attention pattern 和归一化分母，并加回逐位置/层的原 MLP 重构残差；它在未扰动的同一提示对齐原 activation/logits，这是构造结果，不是独立机制验证，也不解释 QK 怎样得到 attention pattern。
- [Evaluating Mechanistic Faithfulness](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-model-faithfulness)和[验证附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-faithfulness)：20 个提示上的 feature-to-feature 图影响与消融后目标特征相对变化绝对值，作者报平均 Spearman `0.72`；口径是指定层窗的受约束消融，不是任意图边的原模型因果准确率。比较替代与底层模型的扰动反应时，底层比较也固定 attention；下一层较贴近，多层后误差累积，尤其不能从方向相近推出幅度准确。作者另指出有些直接效果在固定 attention 的设置下接近由构造保证，真正需要验证的是后续传播。
- [Graph Pruning](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-pruning) 的同一缩写示例中，阈值 `0.95→0.8` 时节点 `236→55`，作者完整度指标 `0.87→0.70`。这是单提示的可读性/覆盖折衷，指标基于图内归因、并非原模型因果覆盖率。CLT 另需训练与激活采集，裁图、人工解释和原模型干预仍付费；小图、原提示对齐、局部扰动各回答不同问题。

## 案例：Haiku 押韵的局部因果证据

[Planning in Poems](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-poems) 在选定的 Claude 3.5 Haiku 对句里，候选韵脚特征已在第二行开始前的换行位置活跃。位置对照及干预后的末词概率、过渡词和整行抽样支持它在该例影响后文，而非仅在句末才相关。[整行干预小样本](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-planned-structure) 另在随机抽取的 25 首测试诗中使用两个选定词特征，作者报 70% 以被干预的目标词结束；这是特定干预的命中率，不是无干预时的规划频率。与单例重采样每个实验 500 次的口径分开。[Limitations](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#limitations) 说明主案例是方法奏效的选例；长提示、较长推理链、误差节点占主导等情况下方法可能不给有用解释。不能从这批读数推整图完备、特征唯一、更广泛的规划机制或模型安全性。

## Books：已有覆盖

`WORLDVIEW-REPRESENTATION` [Ch5「解释模型也有自己的 Faithfulness Budget」](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget) 已实际区分 replacement model 与原模型、误差节点和未解释的 attention/QK、裁图与命名的代价、在原模型上做干预，以及选例只能证实局部可检验假设。此次读到的量化反侧与押韵对照给这些条件提供例证，不新增需要另写的长期判断。未运行复现，正式证据及 Books 比差待非作者副读；未申请书稿写位。
