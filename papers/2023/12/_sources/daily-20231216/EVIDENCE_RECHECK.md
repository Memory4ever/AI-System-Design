# 2023-12-16 Daily：非作者首批证据与终查停点

- 独立复核人：12-16 日报非作者复核对话。窗口为北京时间 `2023-12-15 00:00 ≤ t < 2023-12-16 00:00`；[首批准入](CALIBRATION.md)已核 arXiv 两次原榜字段一致及 DOI 阳性对照，本轮不重做。两项 Books 的实际写后另见 [BOOKS_POST](BOOKS_POST.md)，不重复主对话 PRE。以下不是整日 §6，不改作者稿。

## 先修口径

- TinyGSM [v1](https://arxiv.org/pdf/2312.09241v1) Table 1、§4 Fig. 4：1.3B 单生成 68.2，独立 1.3B verifier 在 48 候选中选一的 81.5；“器件分开的”应改“生成器与验证器角色分开”，没有独立硬件对照。§4 还报告 verifier 的单 checkpoint → 多 checkpoint 训练数据对照 78.9 → 81.5，不能把单生成到选优的差认作孤立组件因果。SVAMP 的同 1.3B verifier、350M/1.3B 生成器 79.0/75.6 以及 §5 的近重检验局限属实，维持仅报告。
- PolyGRAD §4 同步收紧“边际动作匹配”：精确 [v1](https://arxiv.org/pdf/2312.08533v1) §5.1/Fig. 3 是在生成样本上汇总 `a − μ(s)` 相对策略均值的残差；方差过低失配，不是未条件化边际或联合分布验证。
- `SRC-OPENREVIEW` 当前 §2 只列 12-15/16 CST workshop，覆盖边界不完整：本窗等价于 New Orleans `12-14 10:00 ≤ t < 12-15 10:00 CST`。 [主会原件](https://media.neurips.cc/Conferences/NeurIPS2023/NeurIPS2023-Press_Release.pdf)显示 12-14 Oral 6A/6B 15:20–16:20、Poster 6 17:00–19:00 均在窗。[DPO](https://arxiv.org/abs/2305.18290v1)主会有同名核心旧稿；[Emergent Abilities Mirage](https://arxiv.org/abs/2304.15004v1)亦非这次报告首公开。12-15 开场只取 10:00 前；[FMDM 官方议程](https://sites.google.com/view/fmdm-neurips23/schedule)含 08:15–09:20 Poster I 和 09:30 Generative Agents（[四月同题原稿](https://arxiv.org/abs/2304.03442v1)），10:00 主题演讲在右界外。恢复点：主会后段其他相关题名和周五晨间 poster/workshop 的现有可查条目，不按展示时间冒充稿件首次公开。

## 其他七项：原件与反侧

| 原件 | 独立核对及处置 |
| --- | --- |
| [Zebra v1](https://arxiv.org/pdf/2312.08618v1) | §2 短比较组为 117M/345M、窗口 1024、训练长度 1K/4K/16K；同窗口时没有可推导的大省算。§5.2/T9 保留全局层的二次项；7B 后续阶段不能替前段对照。Ch22 的可寻址历史与 Local/Global 小节已有层型成本、关系需求与退路，旧覆盖成立。 |
| [CogAgent v1](https://arxiv.org/pdf/2312.08914v1) | §2 将高分辨率特征放在 cross-attention，低分辨率仍是主语言输入。T5 的 A800 batch 8 为训练时间；T3 的候选数是 Top-10/50，Android 是下一步，而非整任务；架构消融训练迭代少于主实验。维持仅报告。 |
| [Math-Shepherd v1](https://arxiv.org/pdf/2312.08935v1) | §3 的 HE/SE 分别是是否至少一次成功、成功频率，§5.2 人核 160 GSM8K steps；T1 93.3/47.0 和 92.5/48.1 来自不同选优策略，§6 明确本版本没有用该 reward 再微调 generator。Ch31 已有给定 verifier/续写器的成功测度、有限样本和非步骤真值之分，已有覆盖。 |
| [Holodeck v1](https://arxiv.org/pdf/2312.09067v1) | §4.3/T1 同对象改布局，MRR 为 .706/.645/.364，厨房反侧 .654 < .655；§5/T2 的 100 场景 50M steps 和十个设计师模拟场景验证，不能作真实导航或动力学。维持仅报告。 |
| [Mitigating Outlier Activations v1](https://arxiv.org/pdf/2312.09211v1) | T1–2 的 BERT-base 设置与五种子；SQuAD1.1 EM 69.8/74.9/79.6，SST-2 未处理 91.8 与处理 91.5 是反侧。INT8 片可表达不等运行实测，维持仅报告。 |
| [Successor Heads v1](https://arxiv.org/pdf/2312.09230v1) | §3 确为 Pythia-1.4B L12H0，mod-10 大于方向测试月份 53%、20–29 数字 89%，小于方向弱；读出、干预和自然文本多职责分开。Ch5 机制证据梯级已有该区分，不增平行解释。 |
| [Local Conditional Controlling v1](https://arxiv.org/pdf/2312.08768v1) | T1 同 COCO Canny 的 21.38/23.65 FID 与 .795/.800 文本 CLIP 各自对照；T2 Attend-Condition FID 未报，且 T2 的消融基线不能与 T1 的 CLIP 直接拼接。跨域对象的尺寸/位置限制保留，免训练不等免采样，维持仅报告。 |

## 日级恢复点

当前独立证据只覆盖已写首批及以上窗口问题。按[后到主题](ADMISSION_HANDOFF.md#后到主题新稿增量与代表排除)审新入选（包括 Vista-LLaMA 的 Seed 目录日与实际 arXiv 公告的分账），具名 Replace 父子差额仍待处理。作者 §2/§5 的机构可执行补检、NeurIPS 实际覆盖、Books 处置链接仍未闭合；不写 §6、不设完成。作者完成该批后按变化差额复核，不重做未变化项。
