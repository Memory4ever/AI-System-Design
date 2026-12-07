# 08-20 · 后批准入独立回执

复核者：主协调者（非作者）。对照当日原榜/作者榜位、精确 v1 题摘及需要作边界判定的原件，以下不代作者证据、Books 或整日。

| 榜位 | 独立处置 |
| --- | --- |
| [#79 Audio Flamingo Sound-CoT v1](https://arxiv.org/html/2508.11818v1#S3) | 准入 5。只取相近干扰项的感知评价和训练/评估分离；补等数据量对照及 150/7,227/300 分母，不能拿公开底座或新样本量作因果。 |
| [#151 SFT Data Mixing v1](https://arxiv.org/abs/2508.11953v1) | 准入 6。少小配方拟合跨域有效样本与选大配方是两层；至少核网格/单域/留出迁移，不能把 .66% 写成任务提升。 |
| [#337 Diffusion Search v1](https://arxiv.org/abs/2508.12361v1) | 准入 6。搜索时间内改变粒子预算和打分可信区分开；验证实际 NFE、奖励调用、质量和多样性，限定良性图像。 |
| [#447 Wireless HLM v1](https://arxiv.org/html/2508.12590v1#S4) | 准入 5，仅报告方向。测试区实际见 100 Alpaca prompts、同机三 3090、模拟 1 MHz 上行及平均信道，Fig.3 有 U/I/U+I 与全核验端；选择不上传的位置由小模型提交，本质不是保持目标分布的 exact 验证。只核 Table I 明示的两组权衡，不把相似度当任务正确或无线实网结果。 |
| [#498 ToolACE-MT v1](https://arxiv.org/abs/2508.12685v1) | 准入 6。只取离线数据骨架、质量和全费用分账，避免取工具操作或执行材料；同验证器或实验预算未配平就不推因果。 |
| [#551 Rubric Anchors v1](https://arxiv.org/html/2508.12790v1#S4) | 保有关而待证。正文有跨模型与下游能力分项，HTML 的 Appendix C 只有标题；要取作者 PDF 的实际同基座/数据的 rubric 消融或等价对照，才判断结构化反馈相对既有 GRPO/RLHF 的差额。不是不可继续或因引用量排除。 |
| [#579 DanceMoE v1](https://arxiv.org/abs/2508.12851v1) | 准入 6。按负载决定异构容量内放置及重新配置，分通信、搬迁负债和服务时间，摘要百分比不作任何同负载保证。 |
| [#628 Compact Attention v1](https://arxiv.org/abs/2508.12969v1) | 准入 6。头空间模式、帧距窗口与 tile 布局对照，不能把 attention 微基准外推完整视频，不混 #501 的跨步复用。 |
| [#651 PC-Sampler v1](https://arxiv.org/abs/2508.13021v1) | 准入 6。全局位置次序与局部 confidence 再校准分离；核等预算、关闭组件与长程反侧，与 MDPO 更换训练和重开位置不同。 |

Replacement [2504.04823 v1](https://arxiv.org/html/2504.04823v1)→[v2 Table 5](https://arxiv.org/html/2504.04823v2#A2.SS1) 重要修订准入，只收新增 Qwen3-8B 人口，不重复评分。75.8→62.8/61.3 是三位 weight-only 两个量化器的百分点对照；四位 KV QuaRot 均值 75.8 不等分项一样。两版所测任务与模型不能互换，也不从此批准按位数普适放行。

对读 [CAOTE v4](https://arxiv.org/html/2504.14051v4) 和 [v5](https://arxiv.org/html/2504.14051v5) 对应 joint-eviction，闭式项已在 v4；不重收。[PhoenixOS v3](https://arxiv.org/html/2405.12079v3#S8) 表中模型称谓与邻近正文仍不齐，不能将称谓纠正重算成 70B 训练或新运行机制。[Full-Duplex v3](https://arxiv.org/html/2503.04721v3) 对英语/人评的澄清不等新增独立人评实验。其它已有作者版本差分留给日级核对，不由本回执前签。
