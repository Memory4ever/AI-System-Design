# 2024-01-02 第二批证据与重大修订独立复核

复核者：Aquinas（非作者）。范围是[实际日报 §§3–4](../../02/README.md#3-候选与判断)、[第二批准入回执](INDEPENDENT_SECOND.md)的七项及 PixArt、[Replace 精确差分](REPLACEMENTS.md)的具名入选和排除。按北京时间 2024-01-01，复读 [02:06:43Z 原榜](https://web.archive.org/web/20240101020643id_/https://arxiv.org/list/cs/new)；精确 PDF/HTML 和下列证据位置为准，不采用后续终稿，不签整日和来源全覆盖。

## 第二批七项

| 家族 | 实读证据与 Books 决定 |
| --- | --- |
| [Truth Forest v1](https://arxiv.org/pdf/2312.17484v1) | §3.2–3.4 和 Tables 2–3 支持多位置特征和正交探针的局部干预；Llama 2 的 True 40.8→74.5 与 True×Info 37.5→56.0 不等同。LLaMA-7B 消融 29.6→36.7/49.7/50.2 不能唯一归给正交性。采用边界及仅报告通过；Ch66 的内部 sensor 不承担独立事实证明。 |
| [DP-LoRA v1](https://arxiv.org/pdf/2312.17493v1) | §4.2–4.4/Alg.1 对读确认 adapter 通信与本地训练隐私设计不同；概要权重措辞与算法梯度处理不能合成已证协议。Table 2 的五节点、50 轮上限及 batch 8 不提供逐轮隐私核算或链路实测。仅报告通过，Ch30 参数/传输机制不据此追加隐私保证。 |
| [AvalonPlay / CodeAct v1](https://arxiv.org/pdf/2312.17515v1) | §3、Tables 2–3 确认 GPT-4 自弈每设置 30 局、150 个局内任务，0.830 vs 0.707 是队伍选择准确率；去交流使该指标提高却使胜率下降。组合未分离历史与规则贡献，不采用人类/跨协议外推。仅报告通过，不取代 Agent 的协作与验收约束。 |
| [DimEval v1](https://arxiv.org/pdf/2312.17532v1) | Table II/Fig.5 核七个量纲诊断，Table IX 核 43.55/50.67 是两个全配置的求解率，底模型、外部量纲信息和训练方法非单变量。Ch66 评价对象和能力分层足以解释，保仅报告。 |
| [Universal NLI v1](https://arxiv.org/html/2312.17543v1#S3.SS5) | 核早期 [large 模型卡](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v1.1-all-33/raw/229ec224a62ff3af3244690078d0e459449fc868/README.md)已有留一均值和按任务结果；[论文附录 A](https://arxiv.org/html/2312.17543v1#A1)把低规模模型的 neutral 类下偏明确写成假说，非新增独立配平反证；逐类别推理开销也未提供部署配平测量。确认旧实验去重，不新增家族/Books，不从提交时间推精确首公开。 |
| [Sparse Cross-Encoders v1](https://arxiv.org/html/2312.17649v1) | §3.4–3.5 有全局 CLS 和 document→query，不是双塔；Table 1 的 0.02 界只适用于相应切片。Table 2 短段 364/368 μs、换掉 kernel 404 μs，长文 8/14 ms，且两种长度的参照不同。A100 40GB 明载为微调环境，不能补全 serving 计量。Ch76 交互与索引边界不变，仅报告通过。 |
| [Jatmo v1](https://arxiv.org/pdf/2312.17673v1) | §4–5 及 Table 2 只核固定任务防御和聚合效果：六项效用三项表列持平、其余低 1–2%，自动评价不等于部署安全，有限试验结果也非皆零。不提取输入构造、攻击步骤或复现；Ch72 的身份、权限与执行边界独立于模型行为，仅报告通过。 |

## 八项实际入选 Replace

| 版本 | 独立证据和裁定 |
| --- | --- |
| PixArt-α v2→v3 (#277) | 重算两份原件 SHA 与首批相同；Table 2 的 10.65→7.32 是 FID 纠错，且并非同列最优。A.5/Table 4 合计 1,656 两版相同；脚注 1,485→1,656 及 675→753 是分子修正和硬件假设，abs 仍留旧摘要。新增上游排除项或试验数字并非完整成本。Ch24 实际已有成本分账；重要修订，仅报告，通过。 |
| SOLAR v1→v2 (#326) | **需要校正文案。** [v1 §3 Pretraining](https://arxiv.org/pdf/2312.15166v1#page=3)已经明说拼接后低于基座，再继续训练恢复；不是 v2 首证。v2 实增的是明确按硬件/目标规模选 `s=48` 从而得 `m=8`，以及 Limitations 未知最优值、继续训练费用限制比较。可按这些新的采用条件保留重要修订、不重评分；两版无配平的中间态或不同裁剪消融。实查 Ch28 `TRAIN-PRETRAINING` 已覆盖增长初始化、继续训练与最终独立深度的成本，不动 Books。 |
| RAG Survey v1→v2 (#318) | v1 的无指标限定 ARES 低于 RAGAS 已删，v2 Table 2 新整理评价维度和工具而非新试验。[ARES v1 §5.1/Table 1](https://arxiv.org/html/2311.09476v1#S5.SS1)数值正确；比较的是带已知标签的模拟系统排名，且不覆盖这组任务的 answer faithfulness。请将正文定位从 §3 修为 §5.1。Ch66 已区分评价对象、分母和阶段归因，仅报告。 |
| Factoscope v1→v2 (#329) | §3.4 的 hinge 与取邻数式从混用 similarity 转为按距离的训练损失与 `argmin`；v2 仍有 similarity 残句，采用公式而非假定文字已全修或实现改过。Table 2–3 不作重跑，留关系反侧。Ch66 独立真值约束不变，仅报告，通过。 |
| LLM-based Smart Reply v2→v3 (#256) | **需补关键混杂。** v2 的八人叙述与 3+6 性别计数冲突；v3 §3.2/Table 1 分清 3 pilot/15 full，Fig.3 可复核配对差；但 v3 §3 明说无辅助恒在先、有辅助恒在后，未随机对换。5.58 个百分点和 `p=0.025` 是固定顺序的组内观察，不能区分助手、练习或顺序效应。保留重要修订及仅报告；不批准自动发送或写 Books。 |
| Good Guesser v1→v2 (#259) | v1 附录已有灰度，v2 §6.3/Fig.9 新增低质、草图；识别与生成读出及原始工作点不同。只保留该限定测试，不作来源地真值或输入隐私保证，符合 Ch66；仅报告，通过。 |
| DiffusionVG v1→v2 (#288) | v1 已有 refinement；v2 Table 1 的 TACoS 同 C3D、R@1@0.5 为 1/5 步 37.05/38.02，只是步骤/质量取舍，非新采样器或墙钟。Ch24 已区分迭代工作量与真实延时，仅报告，通过。 |
| Multi-Agent Behavior Retrieval v1→v2 (#306) | v1 §V.H 有采集/训练；v2 Figs.6–7 对照了三个真机查询示范及仿真增强、仅目标示范，改变了训练样本量，真机没有成功率人口或次数。仿真表不能代真机对照，Ch26 多来源对齐不被改变，仅报告，通过。 |

## 十二项明确排除

- 六项文本核查：Can It Edit 的五处单位拼写、Length Extrapolation 的人名和通讯标记、Cooperative Reasoning 的作者移除与单位变化、MM-TTS 的现成例句一个词、Experiential Co-Learning 的几处拼写、LLMBI 的致谢/链接与编号。前两项核两版原 PDF，Cooperative Reasoning 应明确称作者名单变化而非普通拼写；未见这些改动改变方法或指标。
- Graph Neural Prompting：v2 新添链接；[作者仓旧树](https://github.com/meettyj/GNP/tree/ea43868)实际只有等待开源的 README，[实现仓代码提交](https://github.com/amazon-science/GNP/commit/1d30fec)为 2025-02-04 UTC，不能把链接文字计作本窗制品；原训练与读出主张不变。LLM4Drive 补的是既有工作的分类/引用与案例描述，不是新配平闭环或规划代价。PanGu-Draw 的两精确 HTML 解析得 97 个非空正文段、表或图注逐项相同，不代图像二进制等价。
- Compositional Abilities 的相同固定概率、独立且不可遗忘的 toy 模型已有 [NeurIPS 2023 论文 pp. 7–8](https://proceedings.neurips.cc/paper_files/paper/2023/file/9d0f188c7947eacb0c07f709576824f6-Paper-Conference.pdf#page=7)，不是 v3 的首次证据。两个攻击研究只复核原榜身份和安全隔离（#254、#282），不审阅或记录攻击构造，不作任何防御证明。

交接：第二批准入、去重和 Books 不写判断复核完；Replace 保持八项入选、十二项排除，SOLAR、Smart Reply 和 ARES 原文定位按上文校正后可计入日级复核。PixArt 正文末尾的「SOLAR 待核」是过时交叉说明，也可删去「待核」。只写此回执，未改报告 §3–6、作者记录、Books、Learning State 或索引；其余候选和来源不在本次复核范围。
