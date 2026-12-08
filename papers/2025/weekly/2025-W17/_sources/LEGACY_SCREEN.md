# W17 旧稿具名线索定点筛选

只补 [原具名待筛条目](LEGACY_DELTA.md#doi-日期和边界)，先在七日 Daily 和其过程回执按 ID、题名定点查重。不重扫任何原榜；已从同期原榜提取的 ID 只用于核它在 New/ Cross/Replacement 的位置，不据榜面宣称一批历史作品完整。

## 直接定位的六件与跨窗核查

以下为具名位置与技术筛选范围；这些 ID 的采用边界见[周报 §4](../README.md#4-证据与知识整合)。表中四份窗内原榜 SHA 与对应 [04-23](../../../04/_sources/daily-20250423/DISCOVERY.md)、[04-24](../../../04/_sources/daily-20250424/DISCOVERY.md)、[04-25](../../../04/_sources/daily-20250425/DISCOVERY.md)、[04-26](../../../04/_sources/daily-20250426/DISCOVERY.md) 已留档的旧页一致。

| 北京 arXiv 公告 | 具名位置 | 原榜 SHA-256 |
| --- | --- | --- |
| [04-22 Tuesday](https://web.archive.org/web/20250422051319id_/https://arxiv.org/list/cs/new#item805) | Quicksviewer #805 `2504.15270` | `7386d5cf4cbe042305aa1131db51250e2a91ad361fbb66646f4add9d63cd0a84` |
| [04-23 Wednesday](https://web.archive.org/web/20250423094601id_/https://arxiv.org/list/cs/new#item361) | ReDi #361 `2504.16064`、MR.Video #372 `2504.16082` | `1a2b15e7656fc6f538f1a81d379a60620fc01f9097905412ec62be567f122b66` |
| [04-24 Thursday](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new#item336) | DeGLA #336 `2504.16801` | `df4251378a0142fc780361f5ecc0f7e1390650725a1075b336b63b13bf8d269c` |
| [04-25 Friday](https://web.archive.org/web/20250425050241id_/https://arxiv.org/list/cs/new#item180) | TimeChat-Online #180 `2504.17343`、Token-Shuffle #376 `2504.17789` | `22a1fb6dbd0f8bf55dad255f4f543fcccf43b178d61e75d2f27a94ec0ee98298` |
| [04-28 Monday](https://web.archive.org/web/20250428050542id_/https://arxiv.org/list/cs/new#item17) | `2504.17816` #17、`2504.17821` #21；04-24/25 原榜均未见两 ID | `d6a7eae671245e307c2bd1afd8772774e11854627907d01c88e2bedf8653051f` |

后两项原先只能由提交和 DOI 夹成 04-24～28；实际 arXiv 公告出窗，不在本周候选，也不替查其是否有同期可定日的更早作者制品。`2504.18415`、`.18225`、`.18070`、`.18373`、`.18039` 的 arXiv 钟点同样出窗；BitNet v2 已有 [04-29 日报](../../../04/29/README.md) 的固定版。继承原日期和处置，不移动任何候选。

## 分层未入选与边界

| 原件 | 只作筛选的依据与处置 |
| --- | --- |
| [Step1X-Edit v1](https://arxiv.org/html/2504.17761v1) | §3 的 Token Refiner 和既有 FLUX-Fill 式条件拼接、新数据链和评分同时改变；§4 的模型/榜单对比不能分离其贡献，也不能反推闭源架构。保为产品设计对照，不形成可单独采用的机制。 |
| [DreamO v1](https://arxiv.org/html/2504.16915v1) | §4.3/Figs. 10–11 有路由约束及训练阶段的形态差异，但主证据是参考图示例，数据与提示限制不同，尚不足以确定跨条件统一方案在哪个预算下替换原路径。保持条件融合与真实身份、结果验收分责。 |
| [ViSMaP v1](https://arxiv.org/html/2504.15921v1) | §4.4/Tables 4–5 能分看生成伪摘要、优化提示和目标训练；目标无人工长标注并非源视频无监督。提示回路受生成/评审模型和选出的迭代数影响；比较支持特定任务文本相似度，不证明由原片核实的内容、无误删或稳定成本。保为伪标签用例，不新增通用媒体验收机制。 |
| [DiMeR v1](https://arxiv.org/html/2504.17670v1) / [3DV-TON v1](https://arxiv.org/html/2504.17414v1) | 前者 §4.4/Table 3 是 GSO 上 normal vs RGB 的表示消融、不是任意 3D 获益；后者 §4.5/Table 4 是具体服装/姿态下局部制品的感知指标，额外 3D 制备并非免费。对现有几何条件、外观、物理状态分验没有超出应用的新增选择。 |
| [Dynamic Camera Poses v1](https://arxiv.org/html/2504.17788v1) | 真实视频收集、动态掩码、特征追踪及 SfM 复合流程支持标注资产的用途，不把生成的估计值当真实绝对位姿。未据整条组合就批准一个新通用位置/地图合同；CameraBench 与 Uni3C 各自已有正证，不互换。 |
| [DianJin-R1 v1](https://arxiv.org/abs/2504.15716v1)、[IberBench v1](https://arxiv.org/html/2504.16921v1)、[IPBench v1](https://arxiv.org/abs/2504.15524v1) | 金融模型复用结构化 SFT/GRPO，不新增训练机制；语言面板的增量主要是数据人口，§3 的私存不解决源数据既有公开造成的污染；IP 是领域任务和覆盖面，不以榜单推通用评估机制。排除不依赖更细发布时间。 |
| [Trillion 7B v1](https://arxiv.org/html/2504.15431v1) / [EasyEdit2 v1](https://arxiv.org/html/2504.15133v1) | Trillion §2 有放开混语 packing 文档边界的 XLDA；§6–7 没有固定数据/预算/packing 后仅开关可见性的反证，Ch27 已有直接例，整模比较不归给该 mask。EasyEdit2 §§3.2–3.3 的已有干预工具组合没有新的执行或放行对照，不纳入攻防。 |
| [FlowReasoner v1](https://arxiv.org/html/2504.15257v1#S5) | 限无害评估：§5/Tables 1–2 整体对裸模型的差距不能归给 RL；同尺寸控制的差距更小，且总推理预算未配平。不采自动工作流，正文指标不足以改变设计采用。 |
| [Vidi v1](https://arxiv.org/html/2504.15681v1) / [MMLA v1](https://arxiv.org/html/2504.16427v1) | Vidi §6.2、§7.2/T3 确认定位口径但比较方音频、帧数和上传压缩不同，不能隔离时间编码；题名的 editing 不当初版交付。MMLA §3.3、§5.2/附录 C 扩增分类评价人口，不是同一模型的模态开关；各语料一致性不同，只保数据覆盖事实。 |

## 具名追加的独立准入回执

2026-12-08 北京时间，以下复核者在本轮合并正文之前分别进行了只读确版核验。分开记录最小可采项与反侧，不代最后实际正文、章节或整周签收。

- **Carver，六项。** Quicksviewer 只采等后端/FPQ 的可变时间边界，保最长时段反退；ReDi 共同采样而非只对齐及 sFID/precision 反侧；MR.Video 的 6 个视频、98 题普通问答，实体统一与区间召回不互代；DeGLA 的局部/全局读出取舍及比原 CLIP 低；TimeChat-Online 的相等 82.5% 删减比例和短视频失败；Token-Shuffle 的 512²、窗口 2 训练 loss 不是 2048² 的质量或速度。六项按标准审阅。
- **Erdos，四项。** Italian Vocabulary Adaptation 只采新行方法，同新词表和 LAPT 原词表各作不同对照；UniME 的筛选发生率不是真值误标率；I-Con 固定 DINO 聚类分别看 ViT-S/L 的扩散反转；Kuwain 的末层冻结和插层位置对照不能用混语训练数据差代替。
- **Raman，七项。** OTC 限受测工具类型和次数/正确率分账；Tina 只取同设置的秩对照；Greedy Agents 采用 Fig. 5 与正文相同口径，不采引言异数；DRAGON 不采方向不一致的伪码；Paper2Code 只用三类覆盖率评估，静态分不算完整重跑；CRUST-Bench 仅防御性类型/行为检查；PHYBench 的两个统计对象与换算不一致分别处理。FlowReasoner 为关键排除，已落上表。
- **Mencius，五项。** VisuLogic 不把多推理与额外参考解等同；Describe Anything 区分语言侧输入长度和视觉侧融合开销；RefVNLI 保两项 AUC 和顺序反侧；APC 仅对估计几何作显式参照变换，双 RTX 3090 是推理配置；CAPTURe 保可见基线、oracle 与预测三路及模型反退。Vidi、MMLA 的多模态评价边界已落上表。

这 22 项作为追加候选均有周报 §3–4 正文，不重复七日已有事件。无须扩大到旧稿的全部版本；已定位的低分、主题排除及窗外项不作为正面证据。

终验读回补记：上述是当时准入回执，未倒填。DRAGON 的通用最大化伪码没有反转接受方向，仅等分情况下与严格提升措辞不同；实验里 FAD 的最小化另看附录 F。Raman、Erdos、Mencius 的实际稿回执及窄修见[独立复核](INDEPENDENT.md#增量实稿回执)。
