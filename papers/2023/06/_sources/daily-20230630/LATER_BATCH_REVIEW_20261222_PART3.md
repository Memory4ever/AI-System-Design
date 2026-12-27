# 2023-06-30 Daily：后批准入独立校准（第三切片）

复核日期：2026-12-22（北京时间）。复核者：06-28 作者，非 06-30 作者。从先前独立实取的 [06-29 当期综合榜](https://web.archive.org/web/20230629004734id_/https://arxiv.org/list/cs/new)核到 New #154 `2306.16007` 与 #294 `2306.16410`；独读确版完整题摘和下列决定准入的切片。归属按榜单公告，不拿提交时间当公开时刻，也不据此宣称全球首发。

| 对象 | 独立准入 |
| --- | --- |
| #154 [Prompting Large Language Models for Zero-Shot Domain Adaptation in Speech Recognition，2306.16007v1 §§3/5、Tables 3–4](https://arxiv.org/html/2306.16007v1) | **准入。** 最多只能重排 HuBERT-CTC 的 16 个已生成候选，与让声学表示经门控交叉注意力进入 LLaMA 解码、影响实际搜索，是两份接口。Tables 3–4 既报 WER，也报实体与 OOV recall；TedLium-2 的实体／OOV 最佳读数分别为深融合 0.65/0.56、重排 0.51/0.45。不是严格等训练或计算预算：重排不用重训 ASR，深融合要做源域联合训练，论文还分 LLaMA 末层冻结／微调；zero-shot 仅指目标域不微调，不等无训练。实体抽取和词表定义仍是评价口径。 |
| #294 [Towards Language Models That Can See: Computer Vision Through the LENS of Natural Language，2306.16410v1 §§3–4、Tables 3/5](https://arxiv.org/html/2306.16410v1) | **准入到可消融的文本中间接口，不是“冻结 LLM 看到了图”。** CLIP 产对象和属性，BLIP 产多条描述，冻结 LLM 只读整理后的文字。对象识别的标签／属性消融与 VQA 2.0 minival 的描述条数消融分开：后一配置下 1/20/50 条分别是 52.5/59.1/60.4，增加描述的边际改善缩小，不能作普适最优条数或证明完整视觉信息。前端错误、遗漏、上下文与多次生成成本仍在；不把减少训练要求当低推理成本。 |

连同[第一切片](LATER_BATCH_REVIEW_20261222_PART1.md)和[第二切片](LATER_BATCH_REVIEW_20261222_PART2.md)，累计校准后批 arXiv 8/15，及一项 Google 邀请。余下 #40/#97/#171/#180/#235/#239/#272、代表性后批排除与 Replace 未在本切片判断。未重复 Meta 或 Seed，未评分、未改父作者日报或 Books，未签日级 §6。
