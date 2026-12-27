# 2023-07-13：终批独立复核

复核者：本轮主协调对话，非本日研究与实际书稿作者。不重复已通过的 [11 项首批](FIRST_BATCH_INDEPENDENT.md)、[3 项第二批](FOLLOWUP_INDEPENDENT.md)及 [Books 实际写后](BOOKS_INDEPENDENT_REVIEW.md)，只核准备纳入的余八项、 source 停止点和有信号排除，固定北京时间 2023-07-12。

- 从[正式存档](https://web.archive.org/web/20230712122906id_/https://arxiv.org/list/cs/new)的既有保存体重算 473 个唯一有序 ID，得到 `898fca200095536c5fca565db8520c7ee37ec3d979cd28b216d4d52b7b892875`。读八个当期锚位和原件，#15/#19/#213/#220/#228/#240 为 New，#438/#453 为 Replace。未以当前最新版或提交字段重标日期。
- 复核日报 §2 的每日来源行齐全。Anthropic 窗前 Claude 2 与已回放目录、Seed 实际 SSR/API 校准加最后 token、Z.ai 和 ERNIE 的网页结构数据与被限流的 API 已区分。Google 旧 Publication 壳没有假报 0；Meta 只签已回放一组，不签全 FAIR。机构历史缺档及暂停源以已有判定和恢复条件为边界；未扫每周源或宽档全篇。抽检覆盖网站重复、New/Cross 范围、Replace 数值和外部时间边界，不代表 473 项全文。

| 入选证据 | 非作者复核结果 |
| --- | --- |
| #15 [CREPE v1](https://arxiv.org/pdf/2307.04838v1#page=16) | 固定关系任务及给定对象框读出；Table 1 明确 14.33/19.48/31.95 的 mR@20 不同条件。新学习提示分支并不隔离伪标签和候选变化的全部贡献，无全图保证。 |
| #19 [Articulated 3D Heads v1](https://arxiv.org/pdf/2307.04859v1#page=9) | Table 1 的 83.2/10.4 与去顺序的 73.6/11.2 为 Color/Geo CLIP-R，二者反向；升采样独立逐视图可闪烁，不能推真实几何。仅报告。 |
| #213 [Competitive-level explanations v1](https://arxiv.org/pdf/2307.05337v1#page=7) | Table 4 baseline 1.8 对按步骤给已知解解释 13.3 的是 solve@1；42.4 与 47.9 分别为 solve@10、public@10，不是无外部信息的同预算增益。 |
| #220 [Unmasking the giant v1](https://arxiv.org/pdf/2307.05360v1#page=11) | 65.25/26.38 是当前完整题按 2021-09 公开界分层。旧题可能存在泄漏且两人口有混杂，不能猜训练使用史。限制到常规编程任务测试。 |
| #228 [Learning from Scores v1](https://arxiv.org/pdf/2307.05405v1#page=4) | 作者复用整回合分数来造排序样本，而不是学习者直接取真奖励；PEBBLE 50-step 片段，评分回合 300-step。Fig.3 保 HalfCheetah 无明显额外改进，Fig.5 人类小样本不授等人力。 |
| #240 [Metropolis Constrained Diffusion v1](https://arxiv.org/pdf/2307.05439v1#page=7) | 只核 §§3.1–3.2、§5.1 合成任务。Theorem 2 需光滑有界条件，不能移到有角盒的有限步保证；Table 2 的 7.42/10.80 和 10.15/0.90 小时只用于采样/成本比较，不采用科学应用。 |
| #438 [NeuLR v2](https://arxiv.org/pdf/2306.09841v2#page=11) | v1 只有 NeuLR 发布预告；原 GitHub 两棵公开树确实先有三类数据，后多评估附录，保身份不是同日首次发布数据。v2 Table 4 四个所录单元及溯因反侧相符，不混模型、题型与 prompt。 |
| #453 [RecallM v2](https://arxiv.org/pdf/2307.02738v2#page=5) | v1 已有时变图及两个 QA 榜；v2 §V.A 是近更新时间判定、次序、远期记忆盲评新项。无专门的时间索引对照，长程仍退，不用它认定通用向量检索优劣。 |

排除抽查：#48 只留规格验证的非操作性判断，不采用网络变更或自动流程；#312 确版 §5 对照主要是标量/向量场与气象，不强纳本书。#57 通过 [Zenodo](https://zenodo.org/records/7978245)早期记录实见该实验包只含空 `computed_results/` 位，不能由审阅受阻倒推新论文参数结果的首公开日。#425 [v1](https://arxiv.org/pdf/2305.15066v1) / [v2](https://arxiv.org/pdf/2305.15066v2)实核前后 Table 1 的第三列名称与相同展示数，验证不把它当新增边存在实测；恢复仍需原任务映射。#434 [v1](https://arxiv.org/pdf/2306.06210v1) / [v2](https://arxiv.org/pdf/2306.06210v2)的论证正文对比无增量，复用原作者嵌入图流回证；不签矢量底层全部相同。ACL 07-09 依照作者保存的公开导入时间、XML 与确版，未按会期重计。

结论：余八个确版及列明的范围、日期和排除停止点通过。未取得的必要原件继续按报告 §5 限制，不用于正面证据、Books 或无遗漏断言。
