# 2023-12-16 独立首批准入校准

复核者：相邻日期作者（负责 12-11～12-15，未参与本日稿件）。2026-12-09 22:15 +08:00。
结论：首批九项可按下列边界推进；建议将 `2312.08768` 加入候选。不是 §6 签收、整日 Coverage 验收、证据审阅或 Books 写入许可。

## 窗口与覆盖

- 报告日 12-16 的来源窗仅北京时间 12-15，即 UTC [2023-12-14T16:00:00Z, 2023-12-15T16:00:00Z)。独立重取 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231215&to=20231215&filter=statuscode:200&output=json)、[06:03:16Z 原榜](https://web.archive.org/web/20231215060316id_/https://arxiv.org/list/cs/new)及[右界前 15:47:21Z 原榜](https://web.archive.org/web/20231215154721id_/https://arxiv.org/list/cs/new)。两榜实际 HTTP 200、各 1,424,086 bytes，SHA-256 均 `494207d6dcdb1e1c61b1119c9c5390b12346df6ff9481f8b74a43cd20864a048`。三栏同标 Fri, 15 Dec 23，实际 403 New / 52 Cross / 253 Replacements；合计 708 条，不同栏目可能不是不同家族。原页范围 1–708，无后页；仅校准作者的首批主题切片，没有逐项审查 708 条，不能上提为全源已覆盖。语言/训练、长上下文、低精度、多模态和世界建模的主题约束合理；Cross/Replace、其余项目主题、机构和已触发来源仍需作者分别闭合。
- 独立取回 [DataCite 12-15 查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-15%20TO%202023-12-15%5D&page%5Bsize%5D=1000)，HTTP 200，`total=883,totalPages=1`、实返 883。该查询是 UTC 日层的阳性旁证，不与 BJT 窗或 CS 目录等同。逐项取回下表精确 v1，九项 New 位置与登记秒数均吻合，同 DOI 记录均为 `arxiv.content`、`findable`。按[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，最早提交是 12-13 21:46:09Z（美东周三 16:46:09，已过 14:00）；最晚 12-14 18:58:28Z（周四 13:58:28）。九篇的最早公告界均为 12-15 01:00Z，最晚登记界在 02:23:52–02:41:52Z，全部落同一北京自然日，且有真实原榜作独立确认。不把登记或提交写成实际公告秒数，也不由此推出全球首发。

## 逐项准入

| 首批精确原件 | v1 提交 UTC → 12-15 UTC 登记 | 独立校准意见 |
| --- | --- | --- |
| N60 [PolyGRAD](https://arxiv.org/abs/2312.08533v1) | 12-13 21:46:09 → 02:23:52 | 深入 7 合理；整轨迹联合去噪和策略动作分布梯度有方法增量。不要把非自回归整轨迹生成解释成一次网络求值；核去噪步数、rollout 长度与误差/成本，以及最终策略收益是否绑定同一协议。 |
| N82 [ZeroQuant(4+2)](https://arxiv.org/abs/2312.08583v1) | 12-14 01:06:37 → 02:25:02 | 深入 7 合理；在新生成类任务上改变低比特选择，并给出 FP6 布局。将跨任务质量比较与实际硬件执行比较分开核，不能只凭代码生成或摘要工作点推出通用 FP6 胜 INT4。 |
| N101 [Zebra](https://arxiv.org/abs/2312.08618v1) | 12-14 02:45:31 → 02:25:54 | 准入。持久价值 3 应锚定分组层安排在长短任务和训练阶段的实证边界，不能从已有局部/全局注意力思路借分；可按作者 7 深读此命题，残留全局平方项。 |
| N253 [CogAgent](https://arxiv.org/abs/2312.08914v1) | 12-14 13:20:57 → 02:33:17 | 标准 6；小元素解析与高/低分辨表示的路径值得核验，不能外推 GUI 执行可靠性。[团队发布记录](https://github.com/zai-org/CogVLM/blob/main/README.md#release)明确分开早期 CogVLM 与 12-15 的 CogAgent；作者在 `SRC-ZAI` 补同家族发布佐证，不重复计数，不把后续 Web UI/数据发布合入当日。 |
| N261 [Math-Shepherd](https://arxiv.org/abs/2312.08935v1) | 12-14 13:41:54 → 02:33:50 | 深入 7；自动过程监督改变人工注释成本，但应核 teacher、标注 rollout、验证器和推理候选预算的分离，不把过程评分一概解释为训练期 RL。 |
| N328 [Holodeck](https://arxiv.org/abs/2312.09067v1) | 12-14 16:04:14 → 02:37:20 | 标准 6；语言关系约束到几何落位的接口值得核验。[作者项目页](https://yueyang.ai/holodeck/)未给更早正文日期。若采用的是具身训练场景作为数据/评测环境，倾向 `MULTIMODAL-EMBODIED-VLA`；仅生成可互动场景不符合 Ch25 的转移模型命题。 |
| N380 [低精度微调 outlier](https://arxiv.org/abs/2312.09211v1) | 12-14 18:41:32 → 02:41:05 | 标准 6；8-bit 整数分别表示异常值并允许 tiling，命题是低精度微调的误差/执行取舍，优先训练 owner 而非 Ch49 工件部署。v2 有窗内提交记录，但不是窗内公开证据；新论文仍用 v1。 |
| N385 [Successor Heads](https://arxiv.org/abs/2312.09230v1) | 12-14 18:55:47 → 02:41:35 | 标准 5；跨测得模型并以干预编辑行为，超出相关可视化。限制在所测头、序数集合与干预，不主张一般算术算法。 |
| N392 [TinyGSM](https://arxiv.org/abs/2312.09241v1) | 12-14 18:58:28 → 02:41:52 | 标准 6；接受数据与小生成器/验证器的具体工作点，分离数据构造、训练模型、测试候选预算与 teacher 对照；“清洗后”需正文证据，不凭摘要断定过滤能单独解释收益。 |

## 代表项与改判

- 维持排除 [Dietary Assessment N88](https://arxiv.org/abs/2312.08592v1)：读完整摘要；现有 GPT-4V 在食品识别/份量估计任务的场景、提示和比例参照，未新增可迁移的基础模型训练、融合、评价或执行机制；不为这一处置另作日期请求。
- 建议准入 [Local Conditional Controlling N181](https://arxiv.org/abs/2312.08768v1)，标准审阅暂 2 + 1 + 2 = 5，owner `MULTIMODAL-GENERATIVE-PARADIGMS`。全局条件的既有做法直接局部化时有控制区压制其他区域的可分辨失败模式；v1 新增免训练的去噪期 latent / cross-attention 更新与 feature mask，值得核受控区忠实度、非控制区文本跟随和图像质量间的取舍。不是因用了扩散就收。v1 12-14 09:31:33Z，arxiv.content 同 DOI findable、登记 12-15 02:29:39Z，与上述公告界及 N181 原榜相符。正文核对不能混入 2024 v3。
- [StyleDrop 作者博客](https://research.google/blog/styledrop-text-to-image-generation-in-any-style/)可见日 12-15，但 adapter、迭代反馈以及组合主体/风格在 [六月 v1 §§3.2–3.4、4.3–4.4](https://arxiv.org/html/2306.00983v1)已具同核心正文。博客作为介绍不重计；如作者发现可核的独立制品/实质更改，只 reopen 该事件。

抽检范围：首批 9/9 拟入选，交接的 3/3 代表项（含一项改判）；另核两份原榜、整页边界和当日登记对照。没有复核未列为首批的全部题摘、修订或机构材料。后续提交尚未校准的新项、实质改判及最终证据；本次未变化的题摘/归属不重复校准。
