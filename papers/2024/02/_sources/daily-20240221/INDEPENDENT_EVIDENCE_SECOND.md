# 2024-02-21 Daily：第二批独立证据复核与窄写前决定

复核者：主对话，非 02-21 报告作者。2026-12-03，北京时间。沿用[当窗确版准入](INDEPENDENT_SECOND_ADMISSION.md)，对 [§3–4](../../21/README.md#3-候选与判断)和受影响原件做核对；下方两处须先修再关。不是其他补充来源、正式写后或整日验收。

| 材料 | 原件、采用和反侧 | 处置 |
| --- | --- | --- |
| N340 Extensible Embedding | [v1 §§2、3.4/Tables 2–3](https://arxiv.org/html/2402.11577v1#S3.SS4)：跨块采样后的表示由冻结 reader 消费；32K 的 online/offline 为 21.59/15.79 GB 与 1.57/.12 s，单 A800-80G、100 次预测末 512 token 的 forward，表不包括预制摊销，非逐步生成。多文档组有改善但 MF 36.80→33.90；不叫普遍保真或任意压缩率。 | Ch22 窄写前通过，只补静态已知原文与未知流式输入的两种 producer、可复用的表示身份和提前计算的全成本，不重写 chunk handoff。 |
| C812 Language-Codec | [v1 PDF §§3–4, Fig. 1/Tables 1–2](https://arxiv.org/pdf/2402.12208v1)：3.0 kbps 四级的 UTMOS 3.5443/3.5632，普通 WER 4.3→4.2 或 3.1 持平核实。**须修：Fig. 1/§3.2 的 encoder 仍用 Encodec 结构，换的是 decoder upsampling，并另有量化与训练数据条件**；不要说两侧结构都变化。只审普通音频指标与信号编码，排除身份和操作内容。 | 已有 Ch23 口径；改句后回查正文。 |
| C813 Bayesian PEFT | [确版 PDF §III–IV, Eq. 7–11/Tables I–III](https://arxiv.org/pdf/2402.12220v1)：20,000 旧 Pile 样本估计曲率、另 2,000 评价旧切片；Table III 里的 2,000 是另一个曲率样本数实验，不要和前者混。单 RTX3090、各方法任务各选 λ，比较相同完整权重位移而不是低秩因子。小 OPT 的 MNLI 值及 1.3B EWC/KFAC 的方向核实。论文 Eq. 9–10 在文中 `W` shape 约定下的转置方向未充分自洽，不采用为可运行公式。 | Ch30 窄写前通过，仅补同增量坐标下各向同性/对角/层内成对统计近似的选择成本；不搬入视觉部分或宣称精确 Hessian/无遗忘。 |
| N747 Sequoia | [v1 Fig. 5/Tables 3–4](https://arxiv.org/html/2402.12374v1#S3.T3)分清树结构、验证法和硬件选型；A100 行 2.37×/4.41 与 256 nodes 1.72×/5.30 确认。分布等价依赖 proposal 与残差更新，不是逐 token replay。v1 已有后修的 L40 数值不引用，也不把表移为在线 SLO。 | 已有 Ch48 机制；只留局部案例。 |
| ScreenAI v2 | [v1 Table 4](https://arxiv.org/html/2402.04615v1#S4.T4) 与 [v2 Table 4](https://arxiv.org/html/2402.04615v2#S4.T4)：无 OCR SA 74.1→81.9，Short 94.6/94.8 不变，Complex 64.3/70.5→42.4/43.5。随数据/标注协议报告的差分不是同人口模型增退，Short 公开资源不能替另两项身份。 | 已有 Ch66 的评测资产与 rubric 版本。 |
| RoCo v2 | [v1 Table 8](https://arxiv.org/html/2402.06262v1#A1.T8)与[v2 Table 6](https://arxiv.org/html/2402.06262v2#S5.T6)数字一致、模型归属不同；不能猜实际身份或当新对照。v2 [Table 9](https://arxiv.org/html/2402.06262v2#A1.T9) 才有 Zephyr-7B 块 1/8/16 的相应数值。速度列限被测 prefill、无绝对测时；受限缓存不能泛指任意工作负载。 | 已有 Ch45 的状态退路；留实际新增和标签矛盾。 |
| OWL v2 | [v1 Table 3](https://arxiv.org/html/2310.05175v1#S4.T3) 的 OPT/SparseGPT 反侧真实。[v2 App. B/Tables 10–12](https://arxiv.org/html/2310.05175v2#A2.T10) 的 4:8 几近持平、3:8 局部改善，80% 结构化虽改善但仍大幅退化；混合 3/4-bit 的随机对照与固定 4-bit 不是同位宽预算。 | 已有 Ch49 的质量与执行资格分开；不推实际内核速度。 |
| INTERS v2 | [v2 App. C/Table 6](https://arxiv.org/html/2401.06532v2#A2.T6)实测三种 rank 协议，Touché-2020 与 NFCorpus 的排序会反转；MRR 与 NDCG 两个口径，包含不同配对数、滑窗可见信息与额外调用，不能无条件平均推荐。 | 仅报告具名协议反例；v1 任务池不重记。 |
| MoE-LLaVA v3 | [v2/v3 Table 5](https://arxiv.org/html/2401.15947v3#S4.T5)新 dense (d) 仅控制 (b)/(d) 阶段身份，GQA/POPE 轻降、LLaVA-W 升，说明不能把两阶段收益都归 MoE。不是同硬件 FLOP、通信或延迟的对照。 | 仅报告有限反侧。 |
| CRAG v2 | [v2 Table 3](https://arxiv.org/html/2401.15884v2#S5.T3)更正一列 Self-CRAG w/o selection，填入 24.9；对照列 57.9 不变。PopQA 与 App. B 的格式失败样本分开，缺 token 与网页段落控制，不推断改值原因或专业场景。 | 已有 Ch76 的检索证据、实际消费及评测分账。 |
| EASYTOOL v2 | [v2 Table 5](https://arxiv.org/html/2401.06201v2#S5.T5)新增开放候选检索，标为 `+ EasyTool` 的行整体改好但 I3 @1 81.7→80.1。不是 I1 的人工加入 gold 选择，也不能用不同描述、接口与模型标注混成单因素或执行许可。 | 仅报告，三种评价分开。 |

## 两处写前通过的窄位置

- **Ch22 `MODEL-LONG-CONTEXT`**：仅接[原文到 summary 的交接](../../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)，说明文档提前可得时可先制备版本化的跨块表示、再按 reader 预算选密度；临时对话历史只有到边界后才能交接，不复用未来信息、不能丢未完成块。明确全量保存向量与只缓存样本点的存储/制备开销不同、是否可摊销有访问重复条件；质量退回原文回读，留 MF 反侧不写宣传时延。不是 BGE Landmark 的检索路由。
- **Ch30 `TRAIN-LORA`**：接[完整权重增量的对角 Fisher](../../../../../books/part-04-training-system/30-lora.md#continual-lora-需要把-program-memory-与共享权重分开)，对比独立权重代价与层内相关代价，不重复“正则位置是完整增量”。只讲旧人口与初始权重坐标绑定、Kronecker 为近似及估计/驻留/训练成本；定量速度和作者不闭合的转置公式不入书。新旧能力单独验，数据或预算不合就保较简单正则、独立 adapter 或原 checkpoint。

其余候选不授共享 Books 写入。上述两窄处由同一日期作者一次写入，落盘后必须逐处复核实际章节，首批已完成的 Ch11/14 不重开。
