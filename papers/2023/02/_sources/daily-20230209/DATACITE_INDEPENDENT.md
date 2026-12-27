# 2023-02-09 Daily：无原榜情况下的首版恢复和独立准入

复核者：本对话协调者，非当日报告作者。不代证据审阅、Books 或整日复核。此前窄主题页和缺原榜不是零候选。[DataCite 原始联查](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-02-07T16%3A00%3A00Z%20TO%202023-02-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000)完整 HTTP 200，共 660，`meta.total=660`、`totalPages=1`，`links.next=null`。登记方、exact DOI、`findable`、`registered` 与确版 v1 提交记录分别复核，只按 ROADMAP 的 LM 数据/训练、生成、评价等主题定位；不逐项读 660 个摘要或正文，不代原公告 Cross/Replace，也不改既有日期。

按历史 EST，以下有实际 v1 提交在周一 02-06 19:00Z cutoff 之后、周二 02-07 19:00Z 之前，名义最早公告 02-08 01:00Z；各精确同 DOI 登记提供最晚界。整个联合区间都落于北京 02-08；该推断仅支持 arXiv 事件，公开优先权仍按具名早稿判断。

| exact v1 | 提交 UTC | registered UTC（02-08） | 独立准入与限制 |
| --- | --- | --- | --- |
| [DSIR](https://arxiv.org/abs/2302.03169v1) | 02-06 23:57:56 | [01:51:15](https://api.datacite.org/dois/10.48550/arXiv.2302.03169) | 准入：目标样本到代理特征上的重要性权重和实际选取分离；v1 与后版的相关系数和样本规模不可互补。核固定 budget 与目标支持，并比较 Ch27。NeurIPS 正式版晚于本窗，不替用原稿。 |
| [Experts vs Instruction](https://arxiv.org/abs/2302.03202v1) | 02-07 02:24:30 | [01:52:05](https://api.datacite.org/dois/10.48550/arXiv.2302.03202) | 准入：分开单任务专家、任务负迁移与合并/路由，测试选择和总成本需单付；不是证明 MoE 或多任务越少越好。正式 ICML 原版后于当窗。 |
| [Continual Pre-training](https://arxiv.org/abs/2302.03241v1) | 02-07 03:57:55 | [01:53:02](https://api.datacite.org/dois/10.48550/arXiv.2302.03241) | 不以 v1 事件作新核心：有 [ICLR 2023 主会同文](https://openreview.net/pdf?id=m_GDIItaI3o)，soft mask 与表示对比均已披露；[当年规则](https://iclr.cc/Conferences/2023/CallForPapers)结合 [01-21 通知日程](https://iclr.cc/Conferences/2023/Dates)构成早公开的明确冲突线索。缺公开版本历史时不造具体日，若出现当窗新对照再定点重开；浏览验证不绕。 |
| [PLACES](https://arxiv.org/abs/2302.03269v1) | 02-07 05:48:16 | [01:53:40](https://api.datacite.org/dois/10.48550/arXiv.2302.03269) | 准入：种子示范合成的对话直接人评与经 SFT 后交互人评是两个验收对象，需分开放置、所比人写数据及支持边界。Amazon 题录只给年，[ACL Anthology](https://aclanthology.org/2023.findings-eacl.63/)正式发表晚；不拿后来仓库来说明当期数据许可或发布。 |
| [Translation Quality](https://arxiv.org/abs/2302.03491v1) | 02-07 14:35:35 | [01:58:56](https://api.datacite.org/dois/10.48550/arXiv.2302.03491) | 准入：合成 teacher 标签供低资源指标学习不能代独立人评；核真实评价设计、目标语已见与否及偏差，适用为具体评价数据补齐，不重写一般蒸馏。 |
| [Conversation Regression](https://arxiv.org/abs/2302.03154v1) | 02-06 23:25:35 | [01:50:53](https://api.datacite.org/dois/10.48550/arXiv.2302.03154) | 暂不作为本窗首发：发现 [Berkeley 原技术报告](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2023/EECS-2023-16.html)同题同作者同机制、仅署本地 02-07，无法辨先后和北京归属。只需可界定初版目录或确版发布日；若确有新内容才另核，不把查找日作归属。 |
| [CALaMo](https://arxiv.org/abs/2302.03589v1)、[零样本文义](https://arxiv.org/abs/2302.03353v1) | 02-07 16:56:48／09:55:07 | 02:01:23／01:55:39 | 读完整题摘后排除，不作证据：前者构式语言评价框架给两个可能场景，未提供改变一般训练/上线评价的所需验证；后者是将词义分类转为现有文本蕴含并依赖领域词库的局部任务，不证明通用语义/推断机制。 |

APAM 使用其原值：提交 02-06 18:40:04Z 在前一 cutoff 内，最早名义公告落北京 02-07，仅有 02-08 `registered` 的可能区间跨日，不由补检调整或强纳。非局部扩散数学、特定超分和生理测量任务按原查到的范围排除；涉及攻击、密码、生物等内容不打开或委派。后续对上述四个通过项做确版证据与 Books，首发不明项只留具名恢复条件。原榜缺口不继承为空，也不阻塞独立证据。
