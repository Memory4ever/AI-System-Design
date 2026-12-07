# 07-30 Daily：非作者首批准入

复核者：主会话。仅 07-29 BJT，实际复算[官方 CS 公告回放](https://web.archive.org/web/20250729120336id_/https://arxiv.org/list/cs/new)的页头、SHA-256 `8ae6f47cdb38536517fe1773f001fcdcbf36f671d52b9cfe0d5a2580d738828b`、773 New／71 Cross／566 Replacement 和 1,410 个唯一 ID。只读下表及代表排除的完整公告题摘，不把其余 1,402 条送入逐篇阅读；未查可选周频、未请求混元或用 Catchup。

| 精确原件 | 非作者结论和下一步 |
| --- | --- |
| New #148 [UloRL](https://arxiv.org/abs/2507.19766v1) | 6，通过。分段生成缓解慢长样本和正优势 token 动态 mask 是不同作用点，不把 128K 质量变化归给 rollout scheduler。核实际回收与续接边界、截断策略、完整费用和全部对照。 |
| New #156 [Flora](https://arxiv.org/abs/2507.19786v1) | 5，通过。无模型的是按类别组装短指令，完整生成回答仍要模型；作者两个模型和长短任务的条件要保留，构造长度不证明真实语料支持或无能力损失。 |
| New #175 [HCAttention](https://arxiv.org/abs/2507.19823v1) | 7，通过。K 量化和 V 保留/迁移/取回分责，值得深入实际近似 attention 和设备路径、长上下文质量与真正可运行内存的区别。不得把 4M 演示等同 4M 的准确检索、异构速度或普遍显存账。 |
| New #223 [CaliDrop](https://arxiv.org/abs/2507.19906v1) | 6，通过。邻近 query 的相似代理可用来补偿将驱逐的对象，而不是只排序谁该淘汰。逐项核代理失准、基线与开销、可得状态和容量分母；不作为被丢 token 的逐项精确读回。 |
| New #411 [Post-Completion Learning](https://arxiv.org/abs/2507.20252v1) | 6，通过。训练后缀与推理停止边界分开，作者对齐的是有规则的 reward supervision，是否另多一条训练任务、输入/标签制作和真实证据边界是审阅重点；不把自评分数当独立结果。 |
| New #477 [Length Representations](https://arxiv.org/abs/2507.20398v1) | 5，通过。题摘有真正干预，不只是可读 probe；局部隐藏单元调长短与全域不损信息/模型真的能做固定长度受控生成是不同命题。 |
| New #741 [SmallThinker v1](https://arxiv.org/abs/2507.20984v1) | 技术提议 7，通过首批准入校准，但首公开归属告警仍须单独定点处理后才在日报列新事件。作者模型卡和 [GGUF 固定树](https://huggingface.co/Tiiny/SmallThinker-4BA0.6B-Instruct-GGUF/commits/c529f7a78a757d73a3d363b4d9b50c98557692a3)可定位窗前提交，提交不证明公开；[下游集成 issue](https://github.com/kvcache-ai/ktransformers/issues/1461)页面实际创建时间 07-28T19:43:44Z 即 07-29 03:43:44 BJT，窗内已讨论产品集成，不是窗前同核心正文，也不单独证明首公开时分。v1 首列在本窗，v2 另日。先区分早公开制品/说明与本窗论文独立披露，再核硬件、质量和预取盈亏。 |

#70 [Efficient Attention Survey](https://arxiv.org/abs/2507.19595v1)完整题摘实读后维持普通排除：线性/稀疏/混合模型是综述对象，不是该文独立新机制或因果对照。此回执只签首批准入，不签后版、Books、日频入口或整日。
