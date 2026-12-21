# 2023-10-17 主题补检：Carver 非作者回执

检查于 2026-12-19。范围仅为[实际日报 §3–5](../../17/README.md#3-候选与判断)最后三条与[五个早稿排除](DISCOVERY.md#主题漏筛补检)，不是 §6 整日签字。不动候选日期、作者稿、原来源账或 Books。

## 日期与入选身份

独立解析 [Mon 16 同期快照](https://web.archive.org/web/20231016145501id_/https://arxiv.org/list/cs/new)实际本地原件 `/private/tmp/asd1017-independent-archive`，SHA-256 `d6f4a1b87dad8798672465ac7ca954629e764d4e0a4f80e84e774233a1f53634`，566 条均为唯一榜 ID；#19 `2310.08669`、#61 `2310.08754`、#207 `2310.09044` 均为 New，三条 v1 日期保留北京 2023-10-16，不用 PDF 的提交页眉作公告。

- #19 [arXiv 版本史](https://arxiv.org/abs/2310.08669)的 v2 为 11 月，题名定点搜索未找出窗前公开正文，不用后版内容倒填。#61 [版本史](https://arxiv.org/abs/2310.08754)的 v2 提交 10-16 22:34:31Z，已晚于快照和北京窗口；[NAACL 后版](https://aclanthology.org/2024.findings-naacl.247/)不是原榜确版。
- #207 [作者纪事](https://syncdoth.github.io/news/)记 10-07 录用而链接后来的 [2023 年 12 月 ACL 定稿](https://aclanthology.org/2023.emnlp-main.867/)，并非 10-07 已刊全文。[USPTO 公报](https://patentsgazette.uspto.gov/week46/OG/html/1552-3/US12801851-20261117.html)另证 10-06 provisional 的优先权日期，不是公开日，列出的申请公开为 2025-04-10。可与来源账的 OpenReview 12-02 BJT 公开标记相容；这些都不推翻 Monday New。题名检索不等证明全球无更早稿。

## 实际稿逐条

- **#19 [Visual Navigation v1](https://arxiv.org/html/2310.08669v1#S4)，窄证据通过。** 核 §3.2–3.3 与 §4.2–4.3/Tables 2–3：`0.0910 / 0.4610 / 0.6790` 分别为连续 15 次多模态 observation、history collector＋直接输出、history collector＋动作分布的 Success，不能泛化为等成本 LLM 尺度或校准不确定性的对照。碰撞训练标签消融的 Collision Count `39.7755→27.7615`、Success `0.6510→0.6790`，条件是室内 HM3D-Semantics validation 的 20 场景、约 2k episodes、至多 500 actions；不把表列数扩称单位距离/部署碰撞率，不把训练标签当运行期安全门。建议把“15 帧”写成“15 次观测（图像、位姿相关输入及先前动作）”，把“平均碰撞数”写成“表列 Collision Count”以免引入未定义分母。[Ch26 闭环主干](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)已有提议和控制验收的接口，保仅报告，不写书，不讨论 real-world 操作。
- **#61 [Tokenizer Choice v1](https://arxiv.org/html/2310.08754v1#S5.SS1)，一处实质数字口径待改。** §3.3 说 up to 52B，§5.1 的实验设置写 52.6B；正文不要把“最多 52B”当严格上界。可写“每个约 2.6B decoder、约 52B token（§5.1 为 52.6B）”；24 为实验自训 tokenizer，另有两条 GPT-2 tokenizer 基线。Table 1 的 50k BPE `.76/.62` 与 §5.2 谨慎归因正确；Tables 2–3 的反侧可用西语 BPE-HF 42.28、SP 41.96，英语单语 32k/100k 46.34/45.88。§5.3/Fig.3 与 Appendix D Table 10 的 GFLOPs/word 估算不等速度，近似同 token 预算亦非等原文词数；不泛化到未测试的语言或语系。相比 [Ch11 fertility 与语言切片](../../../../../books/part-02-model/11-tokenizer.md#fertility-是-language--domain-的成本与可达性合同)，已有覆盖通过。
- **#207 [KCTS v1](https://arxiv.org/html/2310.09044v1#S6)，主表通过，独立性句须改。** WoW 未见主题、给定金标知识的 Table 1：同冻结 FT5-XL 上 KCTS/KWD 共享 RIPA 类型的指引，UniEval groundedness `91.78/87.86`，naturalness `62.32/70.27`；CNN/DM Table 3 的 UniEval consistency `96.03/96.64`。CNN/DM 相关任务有 Flan 训练暴露，勿与 WoW 的测试协议合并。§5.4 的适配器训练属于另训分类器；App.C 所述 top-k 50、MCTS 50 simulations 与 Limitations 的额外前向是预算模型，不是等总算力比较。把“评价模型、供给材料和搜索预算独立”改为“评价模型、供给材料和搜索预算要分开记录，未建立独立性或等总算力”：Table 1 的 `f` 是内部代理，UniEval 是另一自动量尺，WoW 人评 Table 4 不含 KWD，不能补作两者人评胜负。[Ch76 的证据交付/消费/评价分离](../../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口)持有应用问题；Ch20 只管前缀搜索与预算，保持已有覆盖、处置不移书。

## 三处实际修稿复点

Carver 非改稿人复读[当前日报三段](../../17/README.md#tokenizer-choice-for-llm-training-v1)，局部通过：[Tokenizer v1 §5.1](https://arxiv.org/html/2310.08754v1#S5.SS1) 的 52.6B 已写成实验设置数值，不再写“最多 52B”；[Visual Navigation v1 §4](https://arxiv.org/html/2310.08669v1#S4) 的 15 次观察含图像、位姿相关输入和先前动作，Table 3 的 Collision Count 不再补未定义分母；[KCTS v1 §6.1](https://arxiv.org/html/2310.09044v1#S6.SS1) 把评价、供给和搜索预算分账，不称统计独立或等算力，且明确 WoW 人评 Table 4 未含 KWD。仅验这三处改动，不替外部原件和整日验收落款。

## 五条早稿排除

独立读[历史 API 导出](https://github.com/ranpox/iclr2024-openreview-submissions/releases/download/v0.1/raw_paperlist.json)对应的本地原件（`/private/tmp/asd1017-independent-early-or.json`）；五条 `id=forum`、`readers=["everyone"]`、`odate=1697213872796` = `2023-10-13T16:17:52.796Z`（北京 10-14 00:17:52.796）。对照当期 New 身份及四个良性条目的现有 v1 摘要：[#53](https://arxiv.org/abs/2310.08744v1) 的 78% head 重叠与 49.6→93.7 对照， [#136](https://arxiv.org/abs/2310.08891v1) 的共同学习稠密表示和索引树及摘要两项对照，[#249](https://arxiv.org/abs/2310.09163v1) 的 exit gate 与中间预测模块联训，[#303](https://arxiv.org/abs/2310.09291v1) 的图像描述→语言改写→检索及四类基准，早公开摘要均已载明；[#236 的 OpenReview 记录](https://openreview.net/forum?id=vxmvbzw76R)仅核题名/公开日期，不检查或记录攻防做法。维持这五条在本日不计首发；不声称两版全文相同，只有出现具名实质差额和可核历史确版才重开对应项。不扩扫或承接 §5 的其他未完成来源。
