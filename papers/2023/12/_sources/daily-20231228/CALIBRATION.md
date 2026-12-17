# 2023-12-28 Daily：独立首批准入校准

复核者：`01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非本日作者）。
核查时间：2026-12-09T22:35:14+08:00。
结论：13 项具名拟入选可按下列窄命题推进；**补区分 SOLAR 的技术报告增量、关闭一条早发安全材料、修正 Seed 查询头与覆盖范围**。不是最终签收。

## 日期与发现范围

- 12-28 对应 12-27 BJT，UTC [12-26 16:00, 12-27 16:00)。[同期文件](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 的 12-27 EST 假日影响次一 BJT 日，而 12-26 EST 周二名义公告落本窗；不从假日倒推出逐项事件。
- 实取 [05:02:28Z](https://web.archive.org/web/20231227050228id_/https://arxiv.org/list/cs/new) 与 [15:47:51Z](https://web.archive.org/web/20231227154751id_/https://arxiv.org/list/cs/new)，SHA-256 均为 `edc0c1820e92fe19cb3edd7daeeb5d2572f930faa7bc651a6fe7fdbe08236d99`。Wed 27 三段实际序号 1–549 / 550–615 / 616–1023，549 + 66 + 408 = 1023；只作为该期 CS 榜边界。独立复跑 [DataCite](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-26T16%3A00%3A00Z%20TO%202023-12-27T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) 两页 1000/243、1243 唯一 DOI、所有 `registered` 为 03 UTC 小时；登记人口不是公告人口。
- 12 类和主题约束可用，按下方样本校准；未查全部机构、主题停止点、各修订差分或 Books。大池不自动意味着逐条审阅。千帆原日志本月段 12-28 后直接 12-26，此切片没有 12-27；不能外推至 ERNIE Research。

## 准入与代表排除

读了同期新稿段上述 13 项完整题摘并检查精确 arXiv ID。按下列界限保留：

| 榜位 | 经校准的贡献问题 |
| --- | --- |
| #20、#260、#371 | 阶段性算子敏感度、剪枝后结构/监督重配、无文本视频共享时序权重分别改变不同选择；阶段/整线计时和标注人口不混用。 |
| #106、#142 | 空间数据流相对时分复用的片外数据代价，以及剪枝后少参数恢复相对全量重训的预算。FPGA 的 BERT 对旧 FPGA、GPT-2 prefill 对 DFX、decode 对 A100 三种口径必须分别保留。PERP 的稀疏恢复质量不直接等于稀疏部署可提速。 |
| #184、#426 | 副语言作为自回归的中间输出/条件，区别单独情绪分类；按模态而非缺失组合设计 prompt，区别训练和推理缺失人口。#184 只保 Switchboard-1 情感标签下的局部证据，不把一句 speaking style 宣称跨域。 |
| #225、#263 | 单轮、对话级的评估对象与聚合不可互换；让被处理变量进入生成单位的 prompt 可能改变代理总体，而非只改变 treatment。两篇均属评价判断增量，不把虚拟人结论外推真人。 |
| #256、#344 | LLaRA v1 的两个目标是 embedding 重建当前输入和预测下一句，不是原文已验证“优于等预算普通对比适配”；ICD 用受控错误倾向分支而非把第二模型当事实裁判。 |
| #295、#480 | SAP 只审防御和 split 信任模型，不从经验结果推形式隐私；RAHF 只审读出与干预的分责以及行为评价局限，不从调整表征推出稳定、多价值、生产可控。 |

代表排除 #27、#144（教程/综述）、#45（比较框架可读，但题摘证据未确立可归因的系统差额）、#378（天气预报主任务属暂停方向）维持；不是因为没有 Books owner 或题名不相关。

- **#415 (`2312.15867`) 可关闭首次公开。** 同题同作者的 [Springer 会议正文](https://link.springer.com/chapter/10.1007/978-3-031-44693-1_41) 显示 First Online 2023-10-08，章节页 524–536；本窗是更晚 arXiv 上架。不引用方法、复现或规避细节。若有具体后到防御边界或修订信号才重开，不因安全标签默认重新计分。
- **#111 SOLAR 的技术报告差额有实物，建议补作独立报告事件。** [12-14 Upstage 原公告](https://www.upstage.ai/news/solar-10-7b-emerges-as-worlds-top-pre-trained-llm) 与 [同期模型卡](https://huggingface.co/upstage/SOLAR-10.7B-v1.0/raw/7fcda3e/README.md) 已有扩深、Mistral 权重初始化和继续预训练；不重列模型首次发布。[精确 v1 §2、图 1 及 §4.3](https://arxiv.org/html/2312.15166v1) 给出 32 层如何变 48 层与接合位置的工程理由，并另有 SFT/DPO/合并对照及反退。只承认原报告的新增解释/证据，不称已用匹配训练预算消融证明所有深度拼接优于扩大宽度或 MoE。
- **Seed 可恢复部分实际条目，但缺口仍在。** 采用 [官方端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 的 `x-tt-locale: US` 请求头，而不是 `language=en` 查询参数：独立实得 total 12、`sub_article_list` 11、has_more false，逐项看 `ArticleMeta.PublishDate`、英文题名与外链，最新条是 12-12 BJT Vista-LLaMA，未见本窗条目。缺失的 1 条、CN 或博客不能由此记零。作者可保留原响应，限定重开为缺失原记录。

修订候选 #764/#944/#983/#1008 未经本次签收；仅凭替换段不能断言重要性，下一次只核具名差分。当前报告与 Books 仍不得置完成。
