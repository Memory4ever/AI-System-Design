# 2023-12-02 Daily：非作者首批准入校准

复核者：12-26～12-31 日期作者（不是 12-02 作者）。执行：2026-12-09，Asia/Shanghai。
结论：首批 15 项可按下述限定进入证据审阅。不是 Report §6 最终签收；不确认候选已穷尽、证据已完成或 Books 已落实。

## 窗口与覆盖

- 窗口为 2023-12-01 BJT；UTC 左闭右开区间为 11-30 16:00 至 12-01 16:00。独立取回同期有效的 [2023-08-03 arXiv 官方提交](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，替代作者发现记录对后来的 12-19 版本的依赖。11-30 ET 不在其假日表，周四名义公告槽换算为本窗 09:00 BJT。归属证据用实榜，而不是日程、数据登记或提交日。
- 复取 [UTC 05:16:11](https://web.archive.org/web/20231201051611id_/https://arxiv.org/list/cs/new) 为 HTTP 200、1,394,971 bytes，与作者 SHA-256 一致。另取同窗 [15:10:53](https://web.archive.org/web/20231201151053id_/https://arxiv.org/list/cs/new)、[15:29:11](https://web.archive.org/web/20231201152911id_/https://arxiv.org/list/cs/new)，均 HTTP 200；对比 05:16 与 15:29 的序号和 ID，顺序一致。三段标题均为 Fri, 1 Dec 23：新稿 1–385，交叉列 386–453，修订 454–696；页面显示 1–696。它覆盖的是同一 CS 公告基本集合，不据此声称已筛完 696 条、全部 arXiv 分类或全部机构源，也不把列表日期用作精确公告时刻。
- [DataCite 具名对照 2311.18556](https://api.datacite.org/dois/10.48550/arxiv.2311.18556) HTTP 200，DOI 对应 [arXiv v1](https://arxiv.org/abs/2311.18556v1)，`client=arxiv.content`、`state=findable`、`registered=2023-12-01T02:43:58.000Z`；唯一 v1 `Submitted=2023-11-30T13:48:03Z` 属周四 14:00 ET 截止之前，名义最早界为 UTC 12-01 01:00。组合全落 12-01 BJT，但该项是范围外数学论文，也不在本次 CS 榜覆盖断言内；只证实登记查询的阳性样本，不能替代实榜或证明召回率。
- 当前标题查漏是初步、有限的主题入口；作者仍须记录实际分类切片、语义补检停止点、各每日来源及实际触发项。修订段出现不证明重要修订；v1 公告日也不自动排除更早的作者正文。

## 15 项首批准入

逐项核对原榜完整题摘与新稿段。数字为同日新稿序号；以下仅校准贡献命题。

| 序号与材料 | 校准结果与后续审阅边界 |
| --- | --- |
| 312 Splitwise | 准入。分开供应两阶段和跨机状态传输形成实际取舍；结果需绑硬件、互连和 SLO，不能只引用吞吐。 |
| 375 DMD | 准入。双分布 score 差与配对回归是两种信号；不要把“只拟合单点必然限制画质”写成本文证明，训练成本与一次步推理分报。 |
| 338 CompWoB | 准入。基础、组合及变序任务测不同能力；仅比较受控网页基准聚合结果，不外推给生产环境。 |
| 45 VLM ICL | 准入。分离图像/文本演示作用并做双模态检索；视觉作用弱只限已测模型、数据和提示设定。 |
| 139 COSMA | 准入。联合优化目标是减少非必要 off-chip 访问；不给出 LLM 或 GPU 实测收益，也不把 ILP 最优与大图启发式互换。 |
| 144 DiffuSSM | 准入。不做全局压缩的 SSM backbone 是替代设计；留意作者比较的训练 FLOPs、图像质量和序列粒度，不能换成墙钟结论。 |
| 102 HiPA | 准入。高频定向低秩适配值得审；“只补高频”不能作为所有感知质量的解释，需核对相同步数及基座。 |
| 94 ROBBIE | 准入。比较多指标、多人口轴和多个缓解方法，问题是测量协议是否改变工程决策；仅审防御性聚合证据。 |
| 238 Anserini/Lucene | 准入。单 Java/CPU 栈消除集成组件；dense 与 sparse 仍需不同索引机制，不能据摘要推断同一索引或普适生产 SLO。 |
| 318 CritiqueLLM | 准入。有/无参照、系统/样本级不能混算；筛选不采用“可替代 GPT-4”的结论。 |
| 340 TaskBench | 准入。图约束构题和分解指标提供定位能力；离线标注匹配不等于真实工作流或工具执行完成。 |
| 356 X-InstructBLIP | 准入。分开训练投影与跨模态判别评估形成可检验命题；审查单模态捷径，不从题摘宣布排除了它。 |
| 369 ElasticDiffusion | 准入。局部估计与全局参考是尺寸外推机制；应核额外推理成本，不能从题摘断定其方向/大小。 |
| 379 ART·V | 准入。逐帧条件生成、masked diffusion 和首帧锚定要分开看；可持续采样不等于无限时间一致。 |
| 15 CG-VLM | 准入。原文为池化 patch 与文本 token 平均相似度，不是有标注的显式 patch-token grounding；优先查同数据、同算力下的对照。 |

## 代表排除与例外

- 检查新稿 [24] MIEM、[65] TurkishBERTweet、[257] Search Still Matters、[358] BioCLIP 四个样本。前两项分别是业务检索结果/域适配配方，题摘不足以给出可迁移因果证据；第三项是观点；第四项的机制及评价围绕生物分类，按本轮范围排除。MIEM 别写成“没有系统问题”：摘要有存储和映射开销背景；只有在发现作者对这些成本提供新机制或可比证据时才定点重开。
- [180] [2311.18350](https://arxiv.org/abs/2311.18350) 不能归入普通排除抽检。原榜有 admin text-overlap 信号并指向 2311.00144。须由作者定点核对当前官方撤回/版本状态和较早同族关系，然后仅判断高层防御边界；不提取攻击构建、复现或规避细节。不把 overlap 本身等同于撤回、抄袭结论或已处置。
- [Google Translatotron 3](https://research.google/blog/unsupervised-speech-to-speech-translation-from-monolingual-data/) 为窗内作者博客，关键机制与 [更早作者稿](https://arxiv.org/abs/2305.17547) 相同。将其作为窗内解读事件，不重列为新论文；本次仅核核心机制，不宣称已逐项比对博客中的全部额外材料。[OpenAI Red Teaming Network](https://openai.com/index/red-teaming-network/) 主文为 09-19；12-01 编辑说明仅记申请截止，不新增防御机制或评测结果。
- 除上述样本外，不签收其余排除、修订候选、其他机构查漏或最终覆盖。后续把本回执并入复核依据，只补查新增和受改判影响的材料；Books 实际写入仍需独立写后核对。

## 第二批：Ego-Exo4D 单项非作者校准

- 独立重取 [Meta 11-30T20:31:04Z 文章快照](https://web.archive.org/web/20231130203104id_/https://ai.meta.com/blog/ego-exo4d-video-learning-perception/)，其中确实已有团队站 PDF 链；快照本身在 BJT 12-01，不能证明前窗时点。[同期 CS 实榜](https://web.archive.org/web/20231201050649id_/https://arxiv.org/list/cs/new#item145) New #145 为 2311.18259，[登记原记录](https://api.datacite.org/dois/10.48550/arxiv.2311.18259) 是 `arxiv.content/findable`，登记 12-01T02:36:43Z，只旁证本窗 arXiv v1。
- 再取[团队站 PDF 12-02T05:30:18Z 快照](https://web.archive.org/web/20231202053018id_/https://ego-exo4d-data.org/paper/ego-exo4d.pdf)和 [arXiv v1 PDF](https://arxiv.org/pdf/2311.18259v1)，分别 17/75 页，SHA-256 与作者发现记录一致；独立 PDFKit 逐页文本比照仅首页及第 4 页不同（第 4 页等长、排序后词项相同），第 18 页是补充材料封面。这是两份实际制品的差分，不是对站外更早同版补充的否定。
- 准入限于 [arXiv v1 §13.A.1](https://arxiv.org/html/2311.18259v1#S13.SS1.SSS1) 的可复查评估增量。正文 §5 已立任务，不能重计。附录把双视角均可见时的掩码准确度，与所有有查询掩码帧的目标视角可见性 balanced accuracy 分开；后者把遮挡和出画计入不可见，不是分别分类。Table 8 分别报 ego→exo 与 exo→ego，配套 584/90/138 takes 切片、空间逐帧与带历史的时空基线。可审的是评估口径及方向难度的实证差异；基线架构、训练方案不相同，不把表格差额单独归因于时序性或当作生产保证。标注还跳过小于 150 像素等案例，不外推任意小物体。
- 建议仅作为本窗可证的 arXiv v1 附录评估事件；不重计数据集／正文首次公开和已有任务，不宣称附录在所有渠道的绝对首发。如有早于本窗的同协议同表格原件，定点改判。此回执只校准这一项，不签 §6。
