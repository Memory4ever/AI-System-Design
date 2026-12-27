# 2023-07-18：首批准入和定点版本独立复核

复核者：本轮主协调（非作者）。依据[本窗 CS 保存体](https://web.archive.org/web/20230717004326id_/https://arxiv.org/list/cs/new)重新取原文，确认为北京时间 2023-07-17 当期，238 New／32 Cross／130 Replace。有序 ID 以 LF 连接且无尾 LF，SHA-256 为 `7570736166a1c7a441ae60d33a316d48f013202e92aef0b164f70752cdd3c6f3`；只复算原榜和下列具名判断，不代 eess/stat 及整体来源验收。

| 榜针与确版 | 复核结果 |
| --- | --- |
| [New #43 P-Former v1](https://arxiv.org/pdf/2307.07063v1#page=8) | **入，6 分。** §3.1/3.3 和 Fig. 2–3 用冻结语言 decoder 建立文本到软提示的训练目标，令视觉桥对齐，并继续消费配对图文。Table 4 用同一 OPT-2.7B，VQAv2 46.8→52.6 对应两阶段权重一并开启，对任一阶段逐个开启另有行。Table 5 的 4M FLAN 试验不能与 129M 基线说成同预算，换语言 decoder 的师信号需重训。P-Former 不在这个部署路径里运行，但不是无预训练成本；候选 owner Ch23。 |
| [New #80 LLM-R v1](https://arxiv.org/html/2307.07164v1#S4.SS1) | **入，6 分。** §4 用生成目标答案的条件似然标定单个示例的相对有用性，再训练奖励排序并将分布蒸馏到检索器，不把在线相似度当答案真值。实际 Table 2 在 §6.1：一轮均值 65.7、无奖励模型 64.9，但 paraphrase 66.5 低于无奖励的 70.2；Table 3 是四个 held-out 任务，不是任意新模型或新提示收益。保留离线打分费用及示例预算；候选 owner Ch74。 |
| [New #158 PiTL v1](https://arxiv.org/pdf/2307.07341v1#page=4) | **入，5 分。** §2 以类别标签为弱配对来源，不需求额外对象检测器仍需要现成类别标签，不能给每张图的人工作证。Table 2 各行 backbone 初始化及弱/真图文人口不是都等价。Table 3 比较不同类别描述，组合 R@1 得分所用的特定初始化、数据和评估条件不能当成本等价或图像实例级真值；候选 owner Ch27。 |
| [#16 Bengali 分类](https://arxiv.org/abs/2307.06979v1)、[#253 分散控制](https://arxiv.org/abs/2307.07150v1) | 分别为用现成模型做领域分类，以及有限时域信息共享策略；不以任务语种或 Agent 字样决定范围，暂不入。 |
| [Replace #386 SPP v1](https://arxiv.org/pdf/2307.05300v1) → [v2](https://arxiv.org/pdf/2307.05300v2) | 独立比较两个 PDF 同一落点，除版本戳外，可提取正文差仅把 Codenames 的 Table 5 回引改成 Table 3，数值和分析未变。不再采用旧机制，也不声称 PDF 文件逐字节一致。 |

日期缺口只定点补核：Apple [当年会议说明](https://machinelearning.apple.com/updates/apple-at-icml-2023)明确本项为收录稿，但作者能提供的日期为活动介绍 07-24，非 ICML Workshop PDF 初公开。[2023-07-15 03:58Z 的主办方实存页](https://web.archive.org/web/20230715035818id_/https://fl-icml2023.github.io/) 已链接 accepted papers，目标题名和 OpenReview ID 不在该份保存体正文，链接不证明当时具体 PDF 已可取；[现行会议程序](https://fl-icml2023.github.io/)实际为夏威夷 07-28，晚于窗。对 Apple 论文页与 workshop PDF 精确地址查至本窗末未见 200 快照，不再请求已受限的 OpenReview metadata。#221 日期按原回执仍只留待能证明该具体 PDF 可访问的材料，不作零覆盖证据。

以上只签六项狭义准入/排除和 Apple 日期链的核对，不代 §6、实际 Books 或未展开的后续主题。
