# 2023-03-11 Daily：Casual Conversations v2 独立准入

复核者：03-23 至 03-31 日报作者；不是 03-11 作者。本回执只覆盖原榜 New #6，不代表第二批其余六条或整日已复核。

结论：建议准入 2023-03-10 北京日的确版论文披露；不重收数据集发布，不据此签任何模型的公平结果。

- 实取[同期 arXiv 原榜](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)，正文 `announced Fri, 10 Mar 23`，New #6 为 `2303.04838`，实际 SHA-256 `67717989d2f8d49f9f06d8bfedf23cf0c6433eca48548a07f83c3851ecf77ecb`。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2303.04838)为 `arxiv.content` / `findable`、`registered=2023-03-10T01:49:28.000Z`。回放时钟不作截止/归属；[Meta 新闻发布原件](https://about.fb.com/wp-json/wp/v2/posts?slug=more-inclusive-dataset-to-measure-fairness-in-ai&_fields=link,date_gmt,modified_gmt,title,content)的 `date_gmt=2023-03-09T14:30:14` 即北京前一日 22:30:14；`modified_gmt=2023-03-14T13:18:43` 不能改首发。新闻已说有 11 类、7 国及同样的 26,467 条视频/5,567 人，这些不是当窗论文的新增。
- [确版 v1 §3](https://arxiv.org/html/2303.04838v1#S3)新增足以改变评价配置的细则：7 类自报字段可选，4 类外部标注不等本人自报；若干人工标注有离散置信标签但这不是校准概率；Fig. 4 中 Fitzpatrick 与 Monk 相关但分布不同，不将两尺度互当真值。两种记录协议分开（非脚本 354 小时、脚本 320 小时）；录制多为室内及较年轻参与者，国家人数不平衡。[v1 Appendix A.1](https://arxiv.org/html/2303.04838v1#A1.SS1)区分受试者与重复视频的标注单元，Fig. 10 支持每人上传数量非恒定；建议按参与者划分并计算分组不确定性、分开可选字段缺失和低置信，不以片段数当独立参与者分母。这是评价人口与标注视角的设计增量，不是公开语料规模的新公布。
- 可进入标准审阅，建议 2 + 1 + 2 = 5。Books 候选判断为 `PLATFORM-EVALUATION-SYSTEM` 已有覆盖：[Ch66 人口与行为维度](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)正文已分自报视角、同一人重复数据的组内相关及分项 Unknown。不要称论文测得模型公平改进、同意等于无隐私风险、或各国分组都具代表性。只读论文本身的标注协议和汇总图文字，不访问媒体、个体记录或代码；本回执不代作者 §4、Books 写后或整日 §6。
