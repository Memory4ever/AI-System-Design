# 模型、训练与多模态原始来源 — 2026-12-09

北京时间 12 月 10 日检查；读取 arXiv 官方 Wednesday, 9 December 2026 的 New / Cross / Replacement。北京时间归属用[公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)、同一期 RSS 与数篇精确记录互校，不引作者提交时间或 RSS 名义午夜作实际公开时刻。

## 检索与止点

| 官方入口 | 本期 New / Cross / Replacement 终点 | 主题 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 80 / 53 / 55 完整 | 表示、Attention、上下文、推理、蒸馏、评估 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 146 / 139 / 173 完整 | 结构、MoE、预训练、RLVR、直接相关的学习理论 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 126 / 189 / 159 完整 | 模型推理、Agent 计划与可验证结果 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 191 / 30 / 118 完整 | 多模态表示、扩散、流式视频与世界模型 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 97 / 27 / 41 完整 | 动作条件模型、VLA、闭环及失效评估 |

先以 `attention/mixer/state-space/long-context/latent reasoning/tokeniz*/MoE/routing`、`pretrain/post-training/rollout/RLVR/on-policy/distill/preference/credit`、`diffusion/visual ground*/video generation/world model/VLA/vision-language-action` 取主题线索，再对 `causal/counterfactual/memory/representation/generaliz*/compute/initializ*/stabili*` 补近邻和新命名（例如 Bicameral、Same Text, Different Bindings 和 What Memory Do World Models Need）。读相关或含混条目的完整题摘；版本说明定点检索撤回、纠错、新对照、实验或证明。跨分类及机构同稿去重；原始页数不等于逐项人工队列，不使用 Catchup。

## 撤回与修订排除

- [2601.16515v3](https://arxiv.org/abs/2601.16515v3)：本期正式作者撤回；移出 [1 月 27 日日报](../../../01/27/README.md)的补充候选与采用证据，未发现书稿依赖。
- [2604.11839v3](https://arxiv.org/abs/2604.11839v3)：作者称中心结果有误或不能回证，正式撤回；仅匹配历史留存快照，没有当前报告候选或 Books。[2609.31755v4](https://arxiv.org/abs/2609.31755v4) 仍撤回，前次已隔离，不重复处理。
- [2611.23049v4](https://arxiv.org/html/2611.23049v4) §2.3 补事后样本功效灵敏度，没有新实验或改变 [v3 已处理](../../03/README.md)的 leading-space 纠错；不重复列候选。测试停止未按功效预先定样本。
- [12810](https://arxiv.org/abs/2612.12810) 是推荐信息流的一次评分和业务分配；[12179](https://arxiv.org/abs/2612.12179) 是 EEG 跨被试增强；[12855](https://arxiv.org/abs/2612.12855) 只有表格回归随机 warmup，未给面向大模型训练的新成立条件；[11736](https://arxiv.org/abs/2612.11736) 主要是临床／表格纵向更新和 toy simulator，多阶段正则没有改变动作条件世界模型的机制；[13667](https://arxiv.org/abs/2612.13667) 是单语料上已有的可探测性与实际使用差异。

[12919v1](https://arxiv.org/html/2612.12919v1) 在校准后保留为有限反证：[主表](../../10/README.md#3-候选与判断)只采用同一冻结模型的定位和恢复对照，排除 hindsight oracle 作为线上收益，以及单轮聚合结果超出 native 波动的断言；不是整项排除。
