# 2025-W26 每周机构入口

北京时间 06-22～28。检查官方日期目录及定点原件，保最近可见停点。Daily 的 Google、Anthropic、Seed 等事件单列。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可见 06-11 Mistral Compute→07-03 AI for Citizens；官方文档 06-20 条后至 07 月 | 已检查 | 目录范围内无当窗候选 |
| SRC-AI2 | [Papers](https://allenai.org/papers)，定点 [Research 偏移 72](https://allenai.org/research?o=72)，核 [SciArena](https://allenai.org/blog/sciarena) | 受阻 | 目录卡 06-24，原公告 07-01，该科学文献应用关闭。官方 Papers 的当年日期范围尚不能复原，需同期目录或具名原件 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见 05-29 Kontext，[Blog](https://bfl.ai/blog) 现行筛选未显示目标条；定点核 06-26 版本公告、模型卡和论文 v1／v2 | 已检查 | 权重有访问 gate，未下载。作者公开范围为版本证据 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 直取 429，sitemap 同样。Web 可见官方目录，辅以限定时窗的作者搜索 | 受阻 | 现行页无法给完整当周切片，该周无新增结论，需当时官方目录或具名原件 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 的 Research 日期段 2024-12-02→2025-09-16 | 已检查 | 可见历史边界没有新机制 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 历史可见条目，区分非技术的人事消息与研究 | 已检查 | 无具名机制 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 的公开可见末端与 06-22～28 | 受阻 | 当前目录无法复原历史分页，仅需同时段候选原件 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 属后续成立机构的资料 | 不适用 | 此入口晚于时窗 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 可见技术文最早 09-10 | 受阻 | 无可核当窗技术列表，待实际原件定点恢复 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 05-20 PCCL→06-23 SYNTHETIC-2→07-10 同名数据集 | 已检查 | 分开两个同族事件，论证权限限具名原件 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-17 ALE-Bench→06-23 RLT→07-01 AB-MCTS；读 RLT 原论文首公告与当时 GitHub 的六个提交 | 已检查 | 06-11 论文不重复计，本窗为实际工具与复现工件 |
| SRC-RECURSIVE | [Stories](https://www.recursive.com/) 公开所见为后发机构记录 | 不适用 | 入口晚于时窗 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 与 [Updates](https://www.mindlab.im/updates) 核可见目录起点并查目标周限定主题 | 受阻 | 晚期目录不能复原该周历史 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 的 04-21 MAGI-1／MagiAttention，查两个 GitHub release 列表及 MagiAttention 精确 tag | 已检查 | v1.0.2 annotated tag UTC 05-28T08:34:30，发布列表亦 05-28。README 的 June 月份标签不改归属 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 可读最早一侧 2025-09-30 | 受阻 | 目标窗历史原档欠缺，后发 EverCore 不倒填 |
| SRC-METR | [Research](https://metr.org/research/) 06-05→06-27→07-10；[Updates](https://metr.org/blog/) 另有 06-27 透明度稿，定点核两份 | 已检查 | 采用公开聚合与判定条件，透明度初稿不足以支持部署机制 |

## 机构候选

| 精确事件 | 北京日期 | 贡献与证据边界 | 评分与 Books |
| --- | --- | --- | --- |
| [Prime SYNTHETIC-2](https://www.primeintellect.ai/blog/synthetic-2) | 2025-06-23 | 异构流水推理的 forward 激活逐段传，终段采样 token 回首段，异步 microbatch 用于填流水空隙。公开题目与验证任务类型。TOPLOC v2 作者描述抽样校验与失败分段复核，整组成功无法单独认证各节点诚实。难度 pass@k 绑定代理和 verifier，规则结果与偏好用例分证。07-10 才是正式四百万 trace 公开。 [后续事件](https://www.primeintellect.ai/blog/synthetic-2-release) | 2 + 2 + 2 = 6，标准。Ch56 低带宽分段成本和 Ch27 数据条件已有覆盖。 |
| [Sakana RLT 材料开放](https://sakana.ai/rlt/) | 2025-06-23 | 论文 exact v1 已于 06-11 公告，并在 Daily 06-12 验收。作者公告链接实现，截至公告的可见 GitHub 树提供 teacher logprob/KL reward、GRPO 训练器与评估依赖。仓库创建和 Git 提交自身不等公开时间。未复训或验证权重。 [当时树](https://github.com/SakanaAI/RLT/tree/86a3f5c78ff2) · [已有 Daily](../../../06/12/README.md#reinforcement-learning-teachers-of-test-time-scaling) | 既有家族 artifact 的复现入口，深入且不重复评分。仅报告。 |
| [FLUX.1 Kontext dev 权重](https://bfl.ai/blog/flux-1-kontext-dev) | 2025-06-26 | W22 既有 05-29 pro／实验 max API 与 dev private beta。本窗原厂开放 dev 权重，并宣布 Blackwell TensorRT BF16／FP8／FP4 工件。模型卡的授权确认 gate 仍可见。精确 v1 在同期官方 New 06-23 #48。它与 W22 先行 PDF 的 reference-latent 机制相同。v1／v2 HTML 所核科学正文和评价不变，论文到达不重复采用。NVIDIA 07-02 量化技术稿窗外。 [前次发布](../../2025-W22/README.md#flux1-kontext) · [作者模型卡](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev) · [v2](https://arxiv.org/html/2506.15742v2) | 既有家族的重要部署修订，深入且不重复评分。仅报告工件可得性。 |
| [METR DeepSeek and Qwen evaluation](https://metr.org/evaluations/deepseek-qwen-report/) | 2025-06-27 | 六模型名义共用 Triframe，实际脚手架细节、温度及 2M／8M token 上界不同。HCAST/RE-Bench 131 tasks × 8／模型，监控复看后的无效尝试按 0。整体 50% horizon 纳入 SWAA，token-budget Figure 6 不含 SWAA。有限 elicitation 和 API 稳定度限制模型对比。只采防御性聚合。 | 2 + 2 + 2 = 6，防御边界深入。Ch66 的时长、有效性和评测分布已有覆盖。 |

[METR 透明度初稿](https://metr.org/blog/2025-06-27-risk-transparency/) 讨论披露结构，未验证实际披露制度或新运行机制。初筛关闭。
