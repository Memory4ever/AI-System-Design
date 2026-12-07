# 2024-01-30 Daily：首批之后的十二项独立证据复核

复核者：主协调者（非日报作者）。来源窗北京时间 2024-01-29。两项拟入 Books 的精确证据和 owner 另见[写前回执](INDEPENDENT_BOOKS_PRE.md)。本件核其余十二个原有候选，不将 Books 写前当写后或整日验收。

| 家族 | 精确证据与采用范围 |
| --- | --- |
| [DeepSeek-Coder v2](https://arxiv.org/html/2401.14196v2#S3.SS1.SSS2) | 与 v1 对读 §3.1.2：示例 prefix 前标记由误写的 hole 改成 start，end 和中间 hole 同一协议，另见 §4.1.3 链接与表格单位整理。影响读者重建输入，不提供权重重训、FIM 数据比变化或指标更新证据。仅报告修订。 |
| [EAGLE v1](https://arxiv.org/html/2401.15077v1#S5.SS3.SSS2) | Fig. 10 是 Vicuna 7B、MT-Bench、相同特征+token 的 shifted/unshifted 组；有一个非精确特征的格子支持受限反侧，feature-only 改了输入结构，不是冻结投影的纯差分。§5.2/表型号冲突的速度数据不采，用旧项目公开机制与本日新增实验分别归属。Ch48 已有定义与验证，维持已有覆盖。 |
| [MResT v1](https://arxiv.org/html/2401.14502v1#S5) | Table 3 的 5/20 Hz 单分辨率与多分辨率对照，动态仿真成功率相差明显，而 coarse 组基本持平；Fig. 5 是反馈滞后的个案。真实设备表和另计算的最大 controller Hz 不是此组质量估计；既不推控制安全，也不混成在线 Serving 时延。仅报告。 |
| [Do Not (Always) Look Right v1](https://arxiv.org/html/2401.14556v1#S5) | Table 2 的 micro F1 是已完整输入的序列标注设置；选择上/下层是否见右侧依验证组，另图是受控从头训练的小模型，不能拿一个人群解释 7B 同权重行为。双向信息受任务合法可见性约束，不用作生成路径改 mask 的依据。仅报告。 |
| [CAQA v1](https://arxiv.org/html/2401.14640v1#S4) | 图结构先给推导拓扑和部分支持标签，Tables 2–6 测合成任务内分层，ALCE-Manual 对照另有类别映射；附录说明有些原评审输出被归进 irrelevant。相同总体分数不能证明两类错误被等同处理；也不等真实发布权限或来源时钟。仅报告。 |
| [Under the Surface v1](https://arxiv.org/html/2401.14698v1#S6.T8) | Table 4 分制备和后续训练；Table 8 比相同 reader 架构消费人工或合成偏好后的交叉人口表现。人工标签者分歧、teacher 重加权与下游偏差是三个阶段，个例和固定语料不能代表部署或公平保证。只取研究的分账原则。 |
| [MPTQ-ViT v1](https://arxiv.org/html/2401.14895v1#S4) | Tables 1–2 的 Softmax/LayerNorm 浮点保留与 Table 3 的全量化不同；Table 4 的 COCO 同样保留这两项浮点，不能用其 AP 代签全整数路径。量化范围组合和敏感度不等 kernel 实际吞吐，未借分类表估算线上性能。仅报告。 |
| [ProxyQA v1](https://arxiv.org/html/2401.15042v1#S5) | 不给生成者看人编的布尔代理问题；评审拿输出找所需内容，Tables 1–2 区分评审选择、任务难度与生成长度；Table 3 的 self-agreement、个体一致、群体多数并非同一真值。代理可证有限信息覆盖，不能当全篇事实和写作评价。仅报告。 |
| [AI audit access v1](https://arxiv.org/html/2401.14446v1#S4) | §§2/4–6 及附录 C 只核审计授权与见证能力。白盒与系统外文档各指不同证据、可做更严格问题但不足以保证审计严密；黑盒仍能验证有限的行为，不能凭 I/O 推训练来源或内部责任。不采攻击、侵入或重现材料。仅报告。 |
| [CoWorld v3](https://arxiv.org/html/2305.15260v3#S4) | 对读 v2 与 v3 新多源部分，Table 2 手选源 4241 与多源 4094，Table 5 的具体训练时间是另单任务人口，未控所有源成本。不能从平均改善判真实控制安全，不重发母版的源/目标表示校正。仅报告。 |
| [LLM-R v2](https://arxiv.org/html/2307.07164v2#S4) | 对读 v1/v2 主表，v2 确有 E5/SBERT 只检索对照及去候选真值的 63.8（全配少 1.9 聚合点）；原例检索蒸馏属于母机制，在线不给真值只说明测试协议。总均值、随机重复和任务分数不能混为独立证据，示例选择也不认证事实来源。仅报告。 |
| [ECoFLaP v2](https://arxiv.org/html/2310.02998v2#S4.T2) | v1 BLIP-2 经逐层预算与局部方法是母机制，v2 新表采用 CLIP 0.4、11 个任务；局部预算加 Wanda 45.3 低于 Wanda 47.2，两者的零值未测实际稀疏路径。不能由压缩率推显存或硬件时延。仅报告。 |

需同步到最终日报：EAGLE 这一行写清只审本窗新增实验，不能暗示本窗首发原机制；MPTQ-ViT 的 COCO Table 4 仍不是全模块量化。其它日报处置保持。另有来源和候选终态范围待查，不把本件当整日签收。
