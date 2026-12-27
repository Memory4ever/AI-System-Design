# 2023-05-25 Daily：六个 New、Cross #577 与四项修订独立复核

**复核者：Sagan（未写本日报）。结论：11 项归属、准入与仅报告处置可保留；Lovelace 明确下列读数后，本票可纳入 §6，不代整日验收。** 读回[作者实际 §3–4](../../25/README.md#3-候选与判断)及必要的确版机制、比较和局限。只核 `#36/127/157/217/429/485/577/744/763/804/823`，不重审前 26 项、此前核过的 Cross 或前九个 Replace，不签全来源、不动 Books。

## 给 Lovelace：正文收窄

- **#429 Label Words，§3 候选表及 §4 证据段：** 浅层和深层的 `44.03/6.30`、`99.61/99.52` 都是 §2.2/Table 1 的标签词路径屏蔽干预，后两个不是注意力相关性。将现句改为「在前五层与后五层施加同类屏蔽，读数相对同模型未干预输出；Word Loyalty 是前五候选词集合的 Jaccard 相似度（表以百分尺度列出）。§2.3 才另测目标位置对标签词的注意力分布与最终预测的关系。」保留原预测一致率不等任务准确率、不能从后者推出完整因果中介。
- **#127 Instruct-Align，非阻断精度：** 与其继续转述作者「约 5%」，可直接写 Table 4 两项平均读数：zero-shot `41.90/36.59`，`r=1000` `47.98/42.34`，即 `+6.08/+5.75` 个百分点；`r=10000` `41.17/34.20`。0 回放在 NusaWrites 仍高于零样本，保「会伤某些旧语言或多任务切片」，不写各组都退。

## 归窗证据

两份[01:02:26Z](https://web.archive.org/web/20230524010226id_/https://arxiv.org/list/cs/new)和[15:47:09Z](https://web.archive.org/web/20230524154709id_/http://arxiv.org/list/cs/new)原榜缓存均实见 `announced Wed, 24 May 23`，所分配的 11 个位置与 ID 一致。仅复核对应条目。#577 是 `eess.AS` Cross；另读[唯一 v1 提交](https://arxiv.org/abs/2305.13905v1) `2023-05-23T10:28:41Z` 和[同期官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，普通周二 20:00 EDT 公告最早 `2023-05-24T00:00:00Z`。本次重取该[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.13905)得 `arxiv.content/findable`、`registered=2023-05-24T01:14:24.000Z`；联合上下界同为北京 05-24，不把登记或提交作为实际公告时刻，也不证明站外首发。

## 原件读回

| 原榜及确版 | 本次核实的证据、反侧与边界 |
| --- | --- |
| #36 [clembench v1](https://arxiv.org/pdf/2305.13455v1) | §§3–5/Fig. 9/Table 1：纯 Wordle 的 GPT-4 自对局 `100.0/4.56` 是完成率/完成局质量；drawing 自对局 GPT-4 `80.0/92.09`、GPT-3.5 `97.5/65.41`。规则中止不等任务失败计入同一分母；混合角色另表，不给配对因果效应。标准 5。 |
| #127 [Instruct-Align v1](https://arxiv.org/pdf/2305.13627v1) | §§3–5/Table 4/Fig. 2：平行文本构造对齐任务，旧指令回放与新数据交错；BLOOMZ-560M 的 NusaWrites/NusaX 实测，平均反侧及取数如上。抽样代表性只是作者猜测，无一般回放预算结论。标准 6。 |
| #157 [MixAlign v1](https://arxiv.org/pdf/2305.13669v1) | §§3–4/Fig. 2、Figs. 4–5/Table 1：先自动映射问题与库内属性，若候选仍有歧义才寻求澄清；187 个样本的人工核验中，Text-Davinci-003 取精确 gold grounding，答值覆盖 `95.71%`、幻觉 `1.61%`，后者排除拒答。属性值覆盖/越界代理、人工子核与端到端问答不是同一评价；oracle 用户能看 gold。标准 6。 |
| #217 [CoAT v1](https://arxiv.org/pdf/2305.13775v1) | §§3–5/Table 1：MT5-Large 依次用 TeaBReaC、AdversarialQA，相同训练设定下取随机/仅共享概念/TK-CoAT，RTE `15.2/49.2/53.4`、WSC `53.2/52.0/53.2`。测试每条提示三个示例，每个任务×模型择最佳 PromptSource 模板；不按同预算横比 T0 等系统。标准 6。 |
| #429 [Label Words v1](https://arxiv.org/pdf/2305.14160v1) | §§2.2–2.3/Table 1：四普通分类任务平均，GPT2-XL、GPT-J 的原数字成立；后五层同样是干预，§2.3 相关性是另证；§3 的提示压缩无需重归因。标准 6。 |
| #485 [Active Learning for ICL v1](https://arxiv.org/pdf/2305.14264v1) | §§4–6/Figs. 3、5–7：GPT/OPT、15 分类与 9 多选、每提示 16 示例。分类汇总相似优于随机、随机优于不确定性；Fig. 7 GPT-NeoX 20B 的高不确定集合胜低不确定集合，是同模型两端切片，不是胜相似或随机。Fig. 5 换随机标签只在其子样本范围判断，RTE 例外；逐题相似选择另假定能取得池中任意命中项标签。标准 6。 |
| #577 [EfficientSpeech v1](https://arxiv.org/pdf/2305.13905v1) | §§3–4/Tables 3–5：树莓派 4 Model B BCM2711 1.5GHz、128 个测试样本；EfficientSpeech/FastSpeech2 mel `104.3/5.2`，二者用同小型 HiFiGANv2 后波形 `1.7/1.3`，皆为语音秒数除生成秒数。15 听者的 CMOS 相对 FastSpeech2 `−0.14`，单独报告；未取音频或核声纹，不推 SLO 或别的设备。标准 6。 |
| #744 [Active Prompting v2](https://arxiv.org/pdf/2302.12246v2) → [v3](https://arxiv.org/pdf/2302.12246v3) | v2 §4/Table 2 已有 code-/text-davinci-002；v3 增 text-davinci-003 同模型 CoT/Active-Prompt (D) 的 `61.7/65.6` GSM8K、`70.2/71.2` Letter(4)、`71.8/73.9` 表内 AVG。未把不同底座或带自一致性采样的行冒充匹配对照；人工解释与采样成本未配平。 |
| #763 [Literary Translation v2](https://arxiv.org/pdf/2304.03245v2) → [v3](https://arxiv.org/pdf/2304.03245v3) | v2 已有人评和自动分数的统计分析，旧 Table 15 是 BLEURT 的事后检验；v3 Appendix E/Table 15 实加人评成对选择的 ACC/Kendall τ。COMET 全样本表 `67.41%/.348`、正文 `64.04%/.341`；高置信两处一致为 `72.78%/.456`。不裁决冲突或拼分母，不替代人评。 |
| #804 [Video 4096 v1](https://arxiv.org/pdf/2305.09758v1) → [v2](https://arxiv.org/pdf/2305.09758v2) | v1 Table 2 的故事到分类器是零样本比较；v2 §4 明说 Vicuna 与 GPT-3.5 生成故事均用于有标签的 RoBERTa 训练，Table 2 汇报新增监督行。只取普通主题 top-1 `71.3` 对 GPT-3.5 故事 + FLAN-T5-XXL 零样本 `60.5`；不声称故事生成器与监督均配平，不采用其余用途或示例。 |
| #823 [Text-to-SQL v1](https://arxiv.org/pdf/2305.11853v1) → [v2](https://arxiv.org/pdf/2305.11853v2) | §5/Table 1 同样的列样例表示行，零样本 Codex 未归一/归一执行准确率由 `75.2/75.1` 改为 `75.0/75.7`，归一平均输入 token `827→831`；ChatGPT 为 `73.7/73.4→73.3/73.6`。Table 2 的跨域示例另有版本变值，不当作第二次零样本验证。仅核良性汇总指标，未运行 SQL 或核访问权限。 |

四项 Replace 的新版差额成立，维持深入审阅且不重评分；七个 v1 维持标准审阅。正文、Books 与共享游标未改。
