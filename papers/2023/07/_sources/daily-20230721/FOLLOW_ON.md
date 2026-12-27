# 2023-07-21 Daily：后批准入与具名修订定点审阅

作者记录，窗口仍为北京时间 2023-07-20。以下不重复首批五项。首轮后批确认了五个[当期 CS 原榜](https://web.archive.org/web/20230720004757id_/https://arxiv.org/list/cs/new)确版的证据；加二级榜/主榜补线后，[后批独立回执](FOLLOW_ON_INDEPENDENT.md)验证了九个原拟命题与三份修订。#64 后由具名早源纠正准入，实际并入八项。不以该公告宣称全网首发。

## 首轮后批五项与早源纠正

| 榜位／确版 | 作者准入、必要证据与限制 |
| --- | --- |
| New #64 [Towards A Unified Agent with Foundation Models v1](https://arxiv.org/pdf/2307.09668v1#page=5) | **五月早源，排除本窗重复。** [工作坊接收页](https://reincarnating-rl.github.io/accepted-papers/#31)与 [ICLR oral 原页](https://iclr.cc/virtual/2023/13180) 对到同题名、作者和 OpenReview `JK_B1tB6p-`；[工作坊日程](https://reincarnating-rl.github.io/schedule/)明确活动为 2023-05-04。这是五月口头报告的日期级正证，不把日程当 PDF 初次上线的精确时刻。协调者实读[五月工作坊稿](https://openreview.net/pdf?id=JK_B1tB6p-#page=1) §§5.1–5.2/Figs. 4–7，同先前核过的七月确版命题：语言子目标提供额外监督、在模拟堆叠中筛选旧轨迹。作者本次复得官方目录、口头摘要及日程；旧 PDF 直取遇验证，版本对应复用协调者的实际两稿读回，不声称两版全文相同。七月未识别出这条命题的可采增量；没有进入候选表，也不写其他日期或 Books。 |
| New #82 [CValues v1](https://arxiv.org/pdf/2307.09705v1#page=7) | **拟准入 2+2+2=6，限防御性评价口径。** 将中文安全/责任分层，并行保人工审核和自动多选；§4.2/Table 4 的 `Acc*` 剔除失败/拒答，`Acc` 保留全分母，如 Chinese-Alpaca-Plus-13B 两层平均 89.5/78.8，不能混用、不能与开放题人工分数等同。Table 3 的人工责任评分不是全模型矩阵；不使用题目、攻击提示或复现路径。Books 先仅报告：特定人口、任务、模型和拒答制度，不是上线安全认证。 |
| New #121 [Text2Layer v1](https://arxiv.org/pdf/2307.09781v1#page=8) | **拟准入 2+2+2=6。** §III 让前景、背景与透明度共享潜空间/解码关联，训练有合成图监督，不只在扁平图生成后再分割。256 档 Table I LL2I-E FID 保留合成图监督为 10.51、去掉这项监督为 13.84；同两配置 Table II 的人工 mask IoU **0.799 对 0.851**，方向反了。不能写成「层质量和合成质量同时普遍提高」，也不拼 512 或预训练数据不同的对照。Books 暂缓：待非作者确认可写命题后，定点比较 Ch24 现有可组合生成/多条件输出，未提出写入。 |
| New #256 [Gradient Sparsification For Masked Fine-Tuning of Transformers v1](https://arxiv.org/pdf/2307.10098v1#page=4) | **拟准入 2+1+2=5。** §III/ Fig. 1 区分逐 batch 随机梯度掩码和逐 epoch/层的重采样；这改变训练噪声与更新路径，不默认跳过稠密反传。Table I 同作者 XLM-R Large 的 XNLI 均值 79.25→79.97（GradDrop），但同表外部翻译训练行 82.6，数据不等；不同 XGLUE 任务最优变体不同。Books 先仅报告：没有可核的 kernel、吞吐或普适稳定性结论。 |
| New #272 [FABRIC v1](https://arxiv.org/pdf/2307.10159v1#page=7) | **拟准入 2+2+2=6。** §3 在固定扩散模型的去噪自注意路径读取上一轮图像反馈，可跨轮更新，不等于更新模型参数。§§5.1–5.2/Figs. 3–4 按偏好模型和目标相似度模拟反馈，并对照各自基础配置；其中 HPS LoRA 初始化自身经历训练，所以「训练自由」仅指 FABRIC 的运行时反馈机制。Fig. 4 与 §6 记录多样性反侧，模型较难越过初始条件分布；不是受控真实用户实验、版权/身份验证或任意用户偏好保证。Books 暂缓：待对照 Ch24 生成条件的生命周期与当前已写闭环处理。 |

## 已定点核的三项 Replace

三项在 07-20 当期榜标 Replace，arXiv submission history 中对应 v2 分别为 07-19 06:02:38Z、12:25:35Z、05:56:42Z；这是版本识别辅助，不用提交时钟当公开时刻。均据 v1/v2 PDF 差分，不拉默认现版；只判本次修订，不重新评分旧机制。

| 榜位 | 读回差别与作者判断 |
| --- | --- |
| Replace #464 [H2O v1](https://arxiv.org/pdf/2306.14048v1) → [v2](https://arxiv.org/pdf/2306.14048v2) | **不作本窗新机制或新实验候选，请独立回读归因。** v2 的 Appendix B.1 增加与 SpAtten 的具体比较，明确后者也使用累计 attention 分数；H2O 的区分是按 head/layer 各自决策以及保留近期 token，不是首次提出以累计注意力识别重要 token。所核核心策略与主实验证据没有看到新增对照；如旧文字把累计分数本身归为 H2O 首创，只更正归因，不再收录机制或搬移旧日期。 |
| Replace #473 [LongNet v1](https://arxiv.org/pdf/2307.02486v1) → [v2](https://arxiv.org/pdf/2307.02486v2) | **排除本次修订。** v2 增共同机构、润色摘要和段落（把依赖写得更明确），Figs. 5–7 和段大小/膨胀率解释换浮动位置。定点核 §2 dilated attention、§3.1/3.2 的 runtime/PPL 对照与 Table 2，未见同实验的新增配置、数值纠错或新算法。PDF 大块文字移位不按新增结果计。 |
| Replace #504 [RetNet v1](https://arxiv.org/pdf/2307.08621v1) → [v2](https://arxiv.org/pdf/2307.08621v2) | **排除本次修订。** v2 对原有 swish gate 增引用、另整理书目；所核 §2 的并行/递归/分块循环式与 §3 的实验表未改变，未把 v3/v4 后续变化借给 v2。 |

高风险定点复用：**#121 的 FID/IoU 反向；#82 的全分母与排除拒答之别；#272 的模拟反馈、LoRA 初始条件与多样性反侧；#464 的 SpAtten 归因。** #64 的额外监督和轨迹重用是五月早证据，不作为本窗正面材料。

## 二级榜和主榜漏检补读

- `CDX` 查询使用同一 UTC 半开窗、`statuscode:200`、`timestamp,original,digest`。[eess 晚榜 15:58:16Z](https://web.archive.org/web/20230720155816id_/https://arxiv.org/list/eess/new) 由 195 条当窗 CDX 记录取末端，三组均标 Thu, 20 Jul 23，New 25 / Cross 25 / Replace 18，末项 #68，SHA-256 `053eaee81b2fbbe0a09f290fbd3a0bab7271616a1dbe91ae822bb0dae0a73ca8`。[stat 晚榜 15:59:17Z](https://web.archive.org/web/20230720155917id_/https://arxiv.org/list/stat/new) 由 197 条 CDX 记录取末端，同日 New 23 / Cross 14 / Replace 42，末项 #79，SHA-256 `59ceff6a6b839405d38de35763346ed4452b513343ce2033b794356ca395d060`。CDX 数是捕获记录，非不同摘要数。
- 用论文 ID 同 CS 518 槽去重；eess 余 10、stat 余 45 是表外 ID，不是新增入选数。只投声音表征/识别和能用于模型评价的概率校准/指标，未读领域医学、声学攻击、无线通信、传统统计任务等无关技术内容。对暗含通用机制的下列具名条目读完整题摘和必要确版切片。主榜另回查合成推理评价、参数更新与长文实验的主题。

| 榜位／确版 | 本次作者证据切片（待非作者回读） |
| --- | --- |
| CS New #58 [HAT-CL v1](https://arxiv.org/pdf/2307.09653v1#page=5) | **拟准入，2+1+2=5，限 mask 初始化反侧。** §4.1 将高斯 mask 初始化改为统一初值并同时换 cosine scale；Table 1 在五个输入、只有三个有效的玩具任务中，100 次重复的平均批数为 338.50/25.00，判据是 mask 反映特征用处。两处改动未独立隔离，非墙钟、不是基础模型扩展结果；不以名字或玩具诊断作生产遗忘证据。Books 仅报告。 |
| CS New #211 [Generating Mathematical Derivations with Large Language Models v1](https://arxiv.org/pdf/2307.09998v1#page=7) | **拟准入，2+2+2=6，限评价设计。** Tables 3–5 区分固定题集、变量重命名和等式结构扰动，分别报告绝对分数与相对原集的变化；在受测合成推导中，较高静态分/绝对分与变量扰动敏感可并存。§§7–8 的人工错误类别（无关步骤、跳步等）说明重叠类指标看不到细差；不把文本指标当数学证明验证或从不同 GPT/T5 预算归因。Books 仅报告：指定合成推导协议的破坏性对照，不泛化到开放数学。 |
| eess New #14 [Correspondence Transformer Encoder v1](https://arxiv.org/pdf/2307.09871v1#page=4) | **拟准入，2+2+2=6。** §3 让教师与学生消费同词不同音频实例，不把每条语音当独立自目标；词对来源仍是关键接口，§4.2.1 的转写分组上界与 Table 3 的无监督词发现分开。Table 3 Xitsonga AP：CTE-small 31.1、base 46.7，MCVAE 44.4；不是 WER，不能把体量或分组质量差全归蒸馏。Books 仅报告：零资源声学词匹配的工作点，非通用 ASR。 |
| stat New #8 [Non-parametric inference on calibration of predicted risks v1](https://arxiv.org/pdf/2307.09713v1#page=7) | **拟准入，2+1+2=5，只用于一般评价推断。** 作者将按预测风险累积的失配拆为终点均值偏差与去终点后的 bridge 漂移，二者在零假设的渐近极限独立，才组合 p 值。不需要任意分箱，不等不需要独立评价人口或有限样本检查；Figs. 1–3 的模拟分开检验零假设与功效，不把不拒绝当校准正确。拒绝以论文临床案例推出医疗判断，也不把二元概率假设转给依赖的 token/多轮输出。Books 仅报告：本窗小切片不是 ECE 的普遍替换。 |

代表性负项：CS #12 [Model Fusing v1](https://arxiv.org/abs/2307.09532v1) 摘要只提出对现有 BERT/Longformer 的长文分类试用，未说跨任务成本/失败证据或通用外推新机制，不因 512 token 关键词入选；CS #236 [VL Tracking v1](https://arxiv.org/abs/2307.10046v1) 摘要贡献绑定已有三类目标跟踪器及专用标签数据，暂不从工程性能扩展为多模态基础模型通用证据，若后续出现可转移的消融，只重开该点。统计二级榜与医学主题的区分是本次模型评价的可转移条件，不以作者所在学科排除。

补充发现边界：[DataCite 登记查询](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=1000&page%5Bnumber%5D=1&query=registered%3A%5B2023-07-19T16%3A00%3A00.000Z%20TO%202023-07-20T15%3A59%3A59.999Z%5D)实取 `total=693,totalPages=1,page=1`，CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主题并集 231 个 ID，其中 230 个在三榜，唯一额外 [2307.10016v1](https://arxiv.org/abs/2307.10016v1) 已读全摘：地理推文与收入图的社会语言仿真，不对基础模型或相关系统提出机制；按范围排除，不另推首发时刻。登记查询不是公告、所有 Replace、全球首发或全网覆盖的证据。
