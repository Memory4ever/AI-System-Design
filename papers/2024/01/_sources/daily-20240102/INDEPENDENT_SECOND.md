# 2024-01-02 首批准入独立校准（其余七篇与 PixArt 修订）

复核者：Aquinas（非本日报作者）。交 Lagrange：本记录仅覆盖以下七项及 PixArt，不重核[首八项和三项初排](INDEPENDENT_FIRST.md)，不签日级来源、证据或 Books 闭环，不改当日报告投影。

## 日期与准入

公开窗口为北京时间 2024-01-01。独立取回 [02:06:43Z 的原榜](https://web.archive.org/web/20240101020643id_/https://arxiv.org/list/cs/new)，692,761 字节、SHA-256 `2f42ae0110765424dcc4c50c351c5a5c73eb75929b2f19ed14cd60ec18a7cb08`，与实读的原榜夹窗一致。对七项均读精确 v1 完整题摘，原榜具体身份如下。这里确认的是 arXiv 公开事件，非对全球首公开的无条件断言。无 Catchup，不扩成全榜逐项审阅。

| 精确版本与榜位 | 校准决定及后续边界 |
| --- | --- |
| [Truth Forest v1](https://arxiv.org/abs/2312.17484v1) · New #102 | 准入，2 + 1 + 2 = 5。相对单探针/单位置干预，正交多方向与多位置干预是可比较的设计增量。标准审阅要分开探针识别与生成真值，拆消融、干预预算及通用任务退化；TruthfulQA 局部结果不认证开放域事实性，也不采用 v2 结果回填。 |
| [DP-LoRA v1](https://arxiv.org/abs/2312.17493v1) · New #108 | 准入，2 + 2 + 2 = 6。联邦的通信与记录级隐私不是一项约束。§4.3–4.4、§5.5 对 rank、隐私约束和任务效用给了可核边界；参数量是通信代理，不是实测链路流量/时延。隐私承诺定点深审：邻接对象、逐步预算组合、采样假设和服务器可见性，不把逐步保证或无原始数据上传外推成全流程/客户端级保证。 |
| [AvalonPlay / CodeAct v1](https://arxiv.org/html/2312.17515v1) · New #115 | 准入，1 + 2 + 2 = 5，命题收窄到不完全信息下，按领导者组织历史证据和显式规则推断怎样影响搭档选择。§3.2 与 §4.4/Table 2–3 有可核对照；Table 3 是 GPT-4 self-play，主持人安排交流，未分离记忆与代码推断的独立贡献，不证明跨人类、新协议或普适协作。可保留有无交流的反侧结果，不把方法组合描述成普适突破。 |
| [DimEval v1](https://arxiv.org/abs/2312.17532v1) · New #126 | 准入，2 + 1 + 2 = 5。量纲与数值分开测，七任务覆盖不同层的量纲识别，诊断增量不是只扩一张排行榜。标准审阅要核单位换算/量纲一致性与纯数值运算的控制、知识库注入与提示/信息量的混杂、误差分母；不能把作者任务上的改善说成一般数学推理改进。 |
| [Universal NLI Classifiers v1](https://arxiv.org/html/2312.17543v1#S3.SS4) · New #131 | 贡献门槛有条件通过，建议 1 + 2 + 2 = 5；先去重，不作为已定当窗首公开。原文 §3.4–3.5 对 28 个留一数据集、正负迁移和类别数带来的额外前向有明确可比较边界；旧模型卡已有同一留一实验与汇总，见下。只保留能与早期模型卡区分的论文增量，或按同事件去重。不能以 9.4% 当成生成模型对比、推理实测或单个上线模型未见过全部任务。 |
| [Sparse Cross-Encoders v1](https://arxiv.org/html/2312.17649v1) · New #164 | 准入，2 + 2 + 2 = 6。把 query→document 与 document→query 的必要性、局部窗大小和 kernel 实现拆开研究，直接改变重排器选型。复核 effectiveness 对照及 Table 2：短 passage 与长 document 用不同基线；短序列和未换专用 kernel 可能转负，不由稀疏边数或局部测时推 serving 加速。 |
| [Jatmo v1](https://arxiv.org/abs/2312.17673v1) · New #177 | 准入，2 + 2 + 2 = 6，安全约束变化只做防御侧定点深审。面向固定任务，把通用指令服从与任务能力拆开，审查六任务聚合、效用对照和无法泛化的边界；不把非通用基座当安全边界，不推导安全保证或复现攻击。 |

**NLI 的具体去重证据。** 作者 [large 模型 2023-11-29 README commit](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v1.1-all-33/raw/229ec224a62ff3af3244690078d0e459449fc868/README.md)已写同一模型、28 次逐数据集留一、balanced accuracy 和 64.1/73.4/85.2 的三组均值，论文链接仍空。该精确对象有[第三方 12-04 PR 及作者 12-19 合并记录](https://huggingface.co/api/models/MoritzLaurer/deberta-v3-large-zeroshot-v1.1-all-33/discussions/1)，以及[本窗 01-01 04:30:32Z 卡正文存档](https://web.archive.org/web/20240101043032id_/https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v1.1-all-33)，实见相同实验口径和均值。早期提交不是精确公开时间，窗内快照也不能倒推出早期逐字可见；但这些足以要求去重，不能把模型、留一设计或这些分数当论文首发的新增。作者只需定点比较 v1 特有的负迁移解释与限制等是否足以改变判断；无实质剩余增量就按同家族旧贡献关闭，有则仅收窄到新论文命题。

## PixArt-α：重要修订，建议保留仅报告

- 原榜 Replace #277 对应 [v3 版史](https://arxiv.org/abs/2310.00426v3)；v3 提交 12-29 16:42:08 UTC，不等公告时间。实核 [v2 PDF](https://arxiv.org/pdf/2310.00426v2) 与 [v3 PDF](https://arxiv.org/pdf/2310.00426v3) 的 SHA-256，分别为 `a673917480d0bb97733ce058ac2734cf78e6ee7b4ffdfcc65d6270ffc3d5fbf9`、`068eb793dd4ddc90e5bfd9a8a8af87789ca036d63d87415f12a86e67e5be4b31`。PDF §4.1/Table 2 和 v3 致谢支持 COCO zero-shot FID-30K `10.65 → 7.32` 是纠错，不是新机制的实测收益；Imagen 7.27 和 RAPHAEL 6.61 更低。
- 两版 A.5/Table 4 五段 V100 GPU-days 都为 88/672/416/320/160，合计 1656。v2 §4.1 脚注写 1485 V100 → 675 A100，与 v2 自己表 4 合计冲突；v3 脚注改成 1656 / 2.2 ≈ 753，并列另一假设 1656 / 5 ≈ 332。**这是汇总口径修正，不是两次同条件的耗时变化。** arXiv `/abs` v3 元数据摘要仍为 675；以精确版 PDF p.1、p.7–8 为准，PDF 摘要已经是 753。PDF 还修正两段步数和部分 batch，不由维持相同 GPU-days 断言实际训练配置或重跑。
- v2 已说明 VAE/T5 **特征提取**离线，不纳入 Table 4。v3 A.5 新明示 VAE/T5 预训练与 LLaVA 标签成本同样在所报范围之外，并给原文的 64 V100 × 约 25h VAE 试训及 64 V100 × 约 24h SAM 标注。两个数字不是完整上游历史费用。横向 FID、图像分母和硬件折算口径不统一，不得把单团队 denoiser 预算写成端到端成本或新通用倍率。Ch24 [现有成本论证](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)已经要求按阶段计全部设备时间并避免把局部计算指标当整体成本；本次修订不改变该原则。建议在 §4 补一句 v2 内部不一致及 v3 元数据差异，保留重要修订、不重复评分、仅报告。
