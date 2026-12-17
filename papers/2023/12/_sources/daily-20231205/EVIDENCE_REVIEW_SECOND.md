# 2023-12-05 首批后五项独立复核

复核方：主对话（非日报作者）。承接[首批准入](CALIBRATION.md)和[前四项](EVIDENCE_REVIEW_FIRST.md)，保持原日期，不以本回执替换源覆盖、触发或最终 §6。

- [CoLLiE v1 §§3.1、4/Figs.3–4/T1](https://arxiv.org/html/2312.00407v1#S4)：TP/PP 依赖架构适配与分层，不能仅勾配置。A100/NVLink 与 RTX3090/PCIe 的实现和并行选择不可合并归因；两种 56.9 均值对 GSM8K（LoRA 60.5 / AdaLomo 59.7）和 AlpacaFarm（69.6 / 73.4）排序不同。不把配置比较变成普适倍率；Ch41 实际配置审查已经有状态、通信拓扑、资源与目标验证，已有覆盖。
- [Merlin v1 §§3.2–3.3、4.5/T5](https://arxiv.org/html/2312.00589v1#S4.SS5)：轨迹预训练和由轨迹提示问答分开。相同 ITP/FPT/ITD 条件加入 FIT 时 AO 同为 51.4，开发集未来问题 61.2→64.4；其他格的缺值不是零。没有受控动作输入的环境转移验证；Ch25 已将观测外推、行动条件与真实回传分开。已有覆盖。
- [SPOT v1 §§3、4/T1–4](https://arxiv.org/html/2312.00648v1#S4)：改变解码 patch 顺序是避免固定次序的局部路由捷径，伪掩码自训练与测试时九种排列集成是三个设计选项。COCO T1(e→f) 只比较已 self-training 且无 ENS 的 50+50 epoch 行，三 seed，所述 decoder mBO 与 FG-ARI 实际相符。测试补算另付预算，不能外推表征支持 persistent identity 或行动。仅报告。
- [GIFT v1 §§3.2–3.3、4/T1–2](https://arxiv.org/pdf/2312.00700v1#page=4)：精确 PDF 核生成器以冻结的投影权重作为输入，产 residual，并不读取请求激活。T1 的 ImageNet-21k ViT-B/16 对照所述 Dim=48 72.1 正确；Dim 是 hyper-Transformer 特征维，不是 LoRA rank。其它预训、分项和更新预算不同，不为 LLM 的适配/部署做背书。仅报告。
- [SeaLLMs v1 §2.2/T1、§4.3/T2](https://arxiv.org/pdf/2312.00738v1#page=4)：精确 PDF 核扩词表 16,512、泰语 4.29→1.57 同分母。它说明词片预算改变可能降低该语种同义内容的长度膨胀，不隔离扩词表后的训练、翻译质量或实测吞吐；Ch11 既有「多语言中的隐藏不公平」实际论证按语言切分、通量与能力分验，已有覆盖。

未实跑或复现，不要求打开无关后版。无共享书稿写入。
