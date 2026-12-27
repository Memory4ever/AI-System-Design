# 2023-02-07 Daily：同期公告与首批校准停点

作者发现记录。首批独立校准见 [ADMISSION_COORDINATOR](ADMISSION_COORDINATOR.md)，尾批定点复开和追加实物终审见 [FINAL_INDEPENDENT](FINAL_INDEPENDENT.md)。目标北京时间 2023-02-06，UTC `[2023-02-05T16:00:00Z, 2023-02-06T16:00:00Z)`。

- 精确 [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20230206&to=20230207&output=json&filter=statuscode%3A200&fl=timestamp,original,digest)重试后返回 02-06 20:22:02Z 和次日捕获两条；[Availability 原接口](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230206040000)备援找到同一捕获。实际 [02-06 20:22:02Z 原页](https://web.archive.org/web/20230206202202id_/https://arxiv.org/list/cs/new)页头为 `Submissions received from Thu 2 Feb 23 to Fri 3 Feb 23, announced Mon, 6 Feb 23`，回放时刻在北京次日，不是公告时刻。单页 New 1–240 / Cross 241–277 / Replace 278–423，共 423 唯一 ID，原件 `/tmp/asd-daily-20230207/cs-20230206202202.html`，SHA-256 `4b1cafb60a3d524aa7a0f2e2ba5c2e3adec84e575b5ca1390175d08507b0d1b9`。
- 只按 cs.CL/LG/DC/AI 与相关 CV/RO/AR/PL/OS/PF/IR/MA 的语言/视觉语言、扩散、训练/量化、系统与 Agent/评测标题同义式收窄，并在入选前定点读下列题摘。未将全榜逐个排除或通读，不开明显超范围的全文。补检 DataCite、各到期机构与具有实质信号的 Replace 待续；腾讯混元用户暂停、未访问。

| 窗内原件 | 作者准入建议 |
| --- | --- |
| New #12 [Mixed Precision PTQ v1](https://arxiv.org/abs/2302.01382v1) | 候选：不同张量的精度可分配，比较三种敏感度代理与两种搜索方式。须固定准确率门限、实际后端和总体搜索／部署费用，不由低位权重推真实提速或将作者最高值变通用保证。 |
| New #83 [Intermediate Layer Distillation v1](https://arxiv.org/abs/2302.01530v1) | 候选：层层对齐不是天然更好；校准中间表征监督过拟合与后层监督、辅助任务的一致性正则，检查同 BERT 及预算的消融。 |
| New #99 [DEPS v1](https://arxiv.org/abs/2302.01560v1) | 候选：只读游戏中的解释反馈与用可学习完成距离重排并列子目标，要求对照同初始条件与失败反馈。不能由 Minecraft 得到真实世界执行能力或权限。 |
| New #225 [AdaptDiffuser v1](https://arxiv.org/abs/2302.01877v1) | 候选：有限的普通模拟任务中，对扩散生成的候选轨迹先评分筛选再返回训练，而不把自生成样本直接当可靠标签。只核非操作性学习机制与模拟评估，不读或复用实际物理控制部署细节，不把扩增说成取得真实新交互。 |

分层排除样本：New #20 [2302.01394v1](https://arxiv.org/abs/2302.01394v1) 完整题摘为扩散教程，未提出新机制或比较；#146 [2302.01676v1](https://arxiv.org/abs/2302.01676v1) 是交易价格预测的领域应用，未提供基础模型机制反证；#194 [2302.01806v1](https://arxiv.org/abs/2302.01806v1) 是特定语料的改写／抽取扩增和有限任务分类器选择，暂未见区别于所用通用方法的本主线可迁移增量。只查到题摘，未深入这些领域或材料。

日期排除样本：New #113 [2302.01582v1](https://arxiv.org/abs/2302.01582v1) 的 [ACL 2022-12 件](https://aclanthology.org/2022.blackboxnlp-1.21/)确为同作者、同题及同一保持文字并改变视觉先验的控制对照；本窗只证 arXiv 登榜，不重收首公开。#83 的 [正式 EACL 论文](https://aclanthology.org/2023.findings-eacl.12/)是 2023 年 5 月，不能用该出版月覆盖当前 arXiv 事件。

官方来源续查：[OpenAI RSS](https://openai.com/news/rss.xml)原件 1492 条，独立按各项 pubDate 转北京 02-06 切片为 0；[Google Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-05T16%3A00%3A00Z&published-max=2023-02-06T16%3A00%3A00Z&max-results=50)从 feed self 链回读参数正确、无下一页、无条目；[Meta Newsroom 日窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-05T16%3A00%3A00Z&before=2023-02-06T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)为 JSON 空数组。不能用这些切片推三家全部历史研究。DataCite 主题查询首次超时，并非零条；应定点复取题名子组或候选确切 DOI。

Seed 的四份原目录按北京本窗毫秒 `[1675612800000,1675699200000)` 都没有匹配，11 条的美国英文论文目录无续页，另三路也无下一页。这只支持四个当前目录切片，不替代当年发布或其他机构。

FAIR [02-06 09:06Z 首页](https://web.archive.org/web/20230206090610id_/https://research.facebook.com/publications/)与[11:52Z 分页](https://web.archive.org/web/20230206115215id_/https://research.facebook.com/publications/page/1/?s)均有原件，数据显示同十卡，不当两页覆盖。唯一标签 02-06 的文本图像质量项，[出版商原记录](https://library.imaging.org/ei/articles/35/8/IQSP-310)明示 2023-01 在线发表；特定显示文本可读性评价也不改模型主线。Google [原始 Pubs 数据件](https://web.archive.org/web/20230206211312id_/https://research.google/static/data/publications-dd98916a39a4ebf9a98874b445a9ed5935dc5b608962bec1365b9cbca1efe522.json)15,015 条仅含 `year`，没有月日字段，未扩扫年度论文。精确 DataCite 已取 #12/#83/#99/#225 的四个 DOI，均 arxiv.content/findable，登记 UTC 01:40:32/01:44:15/01:45:00/01:52:59；是身份辅助，不能替代原榜。

具名 Replace 收口：#369 [Post-Selection Confidence Bounds v2](https://arxiv.org/pdf/2210.13206v2#page=11)与[本窗 v3](https://arxiv.org/pdf/2210.13206v3#page=11)直接渲染页 11，旧 Fig. 6 的准确率/AUC 两部分改为 Fig. 6/7；例如特征 B 的 100 样本准确率 MABT 0.961 及 100 样本 AUC MABT 0.963 均同值，源前缀 `b,j` 重排统一 resample 下标不改校准步骤或取最大值的校正。未见需重报的模型选择、覆盖口径或结果反转。#404 [Causal Deep Generative Models v2](https://arxiv.org/html/2301.12351v2)仍是原综述，定点比对 v1/v2 的范围、已有讨论、拼写和附注，未增加独立验证，不把后来 v3/v4 带回本窗。不读无关/受限Replace。

定点复开：最初的宽主题用词漏掉普通场景文字特征、分层句向量、多尺度空洞块和核化相对位置的具名变体。非作者定点复核 [New #88/#130/#190/#239](FINAL_INDEPENDENT.md#定点复开与准入) 确认四项准入，作者已核原版并补进 [报告 §4](../../07/README.md#4-证据与知识整合)，不重扫无关题录。#417 [LQAE v2](https://arxiv.org/html/2302.00902v2)的文字改写不改变已有的 [02-04 v1](../../04/README.md) 机制与证据；#368 [DAG v4](https://arxiv.org/html/2210.13148v4)的局部正文与代码说明变化不改变 v3 的邻接限制和基线。二者按同一原榜事件记录，未移候选日期。
