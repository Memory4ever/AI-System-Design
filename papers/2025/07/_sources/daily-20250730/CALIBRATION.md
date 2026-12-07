# 2025-07-30 首批准入校准

窗口只取 2025-07-29 BJT，UTC [07-28 16:00, 07-29 16:00)。本文件是 Gibbs 作者送审，不是独立回执；请主会话实际读下列精确 v1 题摘与代表性排除，校准贡献门、评分深度和日期事件。不写共享 Books。

[官方 CS 公告历史原件](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new)页头 Tuesday, 29 July 2025；解析 New 773、Cross 71、Replacement 566，与各段声明相同。# 为原历史锚号，不是搜索排名。公告日定界按[当时适用的官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)，不把 v1 提交字段或快照抓取时刻写成公开时刻。详见[来源记录](SOURCE.md#arxiv-当日公告)。

## 精确 v1 送审

下表是已实际读完整题摘的首批，不是固定候选配额。评分为拟分；重要修订、纠错、长期差额另按合同加深。

| 精确原件／公告号 | 拟分／owner | 约束与拟保留的新增 | 独立校准焦点 |
| --- | --- | --- | --- |
| [UloRL](https://arxiv.org/abs/2507.19766v1)／[#148](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item148) | 2+2+2=6／`TRAIN-GRPO Ch33` | 超长 rollout 的尾部拖慢同步；按段推进生成，另对已掌握正优势 token 做动态 mask。 | 拆吞吐归因与训练目标；查分段边界、队列尾负载、长度分布、实际费用与数学任务反侧。 |
| [Flora](https://arxiv.org/abs/2507.19786v1)／[#156](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item156) | 2+1+2=5／`TRAIN-DATA Ch27` | 按类别组装短指令构成长上下文，再让模型在长模板下生成回答；组装阶段不调用模型不等整条造数链无模型。 | 查各阶段成本、同长度/同数据对照、原短任务回归；不将任意可拼接当任意长度能力。 |
| [HCAttention](https://arxiv.org/abs/2507.19823v1)／[#175](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item175) | 2+2+3=7／`INFER-KV-CACHE Ch45` | GPU/CPU 异构注意力把 Key 量化、Value offload 与动态淘汰结合，极端内存预算下有一条不同于全驻 GPU 的路径。 | 深核 K/V 路径、实际 CPU 访问和传输、LongBench 与 4M 可运行例的分母区别，非同一句质量保证。 |
| [CaliDrop](https://arxiv.org/abs/2507.19906v1)／[#223](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item223) | 2+2+2=6／`INFER-KV-CACHE Ch45` | 利用邻近 query 的相似性对将丢条目作前瞻式校准，介入淘汰后的误差而非只改 top-k 名单。 | 核被丢信息的实际读口、准确率/容量是不是同预算、邻接假设的反侧；不等精确还原。 |
| [Post-Completion Learning](https://arxiv.org/abs/2507.20252v1)／[#411](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item411) | 2+2+2=6／`TRAIN-RLHF Ch31` | 训练在完成边界后附加自评与奖励预测，推理仍在完成点停止；机制可分训练监督与部署预算。 | 核输出结束标识、实际训练监督与 reward 规则权限、对照总费用；不把自评当独立真值。 |
| [Length Representations](https://arxiv.org/abs/2507.20398v1)／[#477](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item477) | 2+1+2=5／`MODEL-MULTI-HEAD-ATTENTION Ch15` | 从提示长度条件到注意力隐藏单元的长度表征，再以干预改变输出长度，而非纯探针相关。 | 核干预定位、人群/模型、信息保留如何量化；不采普遍解耦、固定长度执行或正确性承诺。 |
| [SmallThinker](https://arxiv.org/abs/2507.20984v1)／[#741](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item741) | 2+2+3=7／`MODEL-MOE Ch21` | 把专家路由前移到 attention 之前，让实际引擎尝试以 attention 计算覆盖慢存储专家读取；稀疏 FFN 和 KV 改动另分。 | 重点查原作者两个模型制品是否早于 v1、v2 说明是否改主张，同 CPU/RAM/磁盘及 Q4_0 的净读费和质量；速度不归给整套中任一开关。 |

## 代表性排除与日期对照

- [Efficient Attention Survey 2507.19595v1](https://arxiv.org/abs/2507.19595v1)／[#70](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new#item70)：完整题摘组织线性、稀疏、混合模型及部署考量，未提出该文独立实测反例或机制；普通综述排除，不因主题命中而纳入。后版不作本窗事件。
- [Google Research 07-29 RLM 博文](https://research.google/blog/simulating-large-systems-with-regression-language-models/)保留官网显示日；明确链接[同核心 2506.21718](https://arxiv.org/abs/2506.21718v1)，论文 v1 提交是 06-26，且同 v1 已链接同一代码库。原文主线 Borg、结构化文本回归和预测分布一致；拟不把当日博文当新论文，不把论文提交当首次公开。库是否在当日独立公开/实质变化仍只定点核具名代码原件。 后到精确 [GitHub 当窗提交](https://github.com/google-deepmind/regress-lm/commit/ef6a6d7377db1b7308cc002197f733ccb5c1cd44)只增用法、改类名和测试；首个 PyPI 包在窗外。保为日期和差额反例。
- [Qwen BF16 历史](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/commits/main)/[FP8 历史](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507-FP8/commits/main)显示 07-28 权重上传与 07-29 文档/配置更新。旧上传可在仓库公开前，亦不能凭新 README 判新训练或新权重事件；先保公开日期和实质变化两个独立问题，不计本批 7 项。 后到[作者发布表](https://github.com/QwenLM/Qwen3/blob/main/README.md)标正式发布 07-30，窗外；早期仓库记录不能自行补成 07-29 首次对外公开。
- 范围/安全：标题明确的医学、科学领域应用不进题摘/附件；风险线索不取有害构造、攻击复现或危险生物/武器操作。后批用同一准入门另记；无混元、Catchup 或周频。
