# 2025-04-02 Daily：原始公告与首批准入

本次只查北京时间 2025-04-01（UTC `[2025-03-31T16:00:00Z, 2025-04-01T16:00:00Z)`）。未用 Catchup，混元沿用用户停查，未请求。仅写本日 README 和本目录，不承接其他日报结果。

## 官方当日入口

- 复得 [arXiv cs/new 官方原页归档](https://web.archive.org/web/20250401055524id_/https://arxiv.org/list/cs/new)，捕获时钟 2025-04-01 05:55:24 UTC / 北京 13:55:24。原页标题为 Tuesday, 1 April 2025，New 795、Cross 87、Replacement 542，共 1,424 个榜位，实际收到末项及闭合 HTML。字节数 `4219912`，SHA-256 `27b3758682751c4dca58f303c1bdb4ba2c9447aa9cfe04d676f0e72850cd468f`；榜位不等于候选数。
- [同期官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：纽约周一 03-31 20:00 为 EDT，等于 UTC 04-01 00:00 / 北京 08:00。当日原页与日程共同支持榜内真实公告归属，不从 v1 提交、ID 年月或抓取时钟推全球首发。登记 API 大页首请求超时，未使用部分 JSON 的计数或结论；目前原榜是主证据。
- 首批实际读 New 前段相关完整题摘。随后按模型机制、低精度与执行、训练/并行、多模态与 World Model、评估/Agent/RAG 及纠错安全信号定位三段；不把 1,424 个榜位作为待关闭队列。Replacement 只读可能影响旧结论的精确差分。

## 首批准入交接

| 榜位及原始版本 | 独立校准要点 |
| --- | --- |
| New #37 [ShieldAgent v1](https://arxiv.org/abs/2503.22738v1) | 拟入选：从文本回复筛查改为针对行动轨迹和可核政策规则的验证；重点核规则覆盖、证据获取、未决判定与误报代价，只采防守证据。 |
| New #71 [DiTFastAttnV2 v1](https://arxiv.org/abs/2503.22796v1) | 拟入选：MMDiT 联合序列的注意力压缩按 head 与图文区域选择，结合复用和融合内核；核压缩搜索及内核各自的成本，不把 attention FLOPs 当端到端收益。 |
| New #97 [Quamba2 v1](https://arxiv.org/abs/2503.22879v1) | 拟入选：选择性 SSM 量化可用离线通道重排及按状态组量化约束递推输入，替换统一精度或逐算子孤立策略；核排列不变性是否仅指重排、不同精度路径的负载和精度反侧。 |
| New #119 [Factored Agents v1](https://arxiv.org/abs/2503.22931v1) | 拟入选：把按上下文做计划与记住静态工具格式/返回形式分给不同模型；核接口的动态 schema、额外模型调用以及错误类型，不能用工具格式有效代签执行。 |
| New #208 [MoLE v1](https://arxiv.org/abs/2503.23100v1) | 拟入选：先共享低维投影，再保留专家变换；核从头训练与已有 MoE 的转换是两条命题、充分条件和预估算量不能混成实测通信。 |
| New #299 [Cocktail v1](https://arxiv.org/abs/2503.23294v1) | 拟入选：KV 混精由 token 粒度换成按查询相关性分块选位宽，随后按位宽分组重排计算；核位置语义、重排及整请求时延，不采用摘要结果直推生产。 |
| New #24 [Hail Nowcasting v1](https://arxiv.org/abs/2503.22724v1) | 代表范围排除：研究的是用雷达回波外推改善领域冰雹临近预报，本项目本阶段不采领域应用，未出现可独立复用的通用生成/服务命题。 |
| New #44 [Medical Queries v1](https://arxiv.org/abs/2503.22746v1) | 代表相关性排除：已读完整题摘，临床选择题的信息删减和措辞扰动说明局部诊断敏感性；尚无在匹配任务下可迁移的校准、分流或新系统机制。请抽检“局部结果”是否漏掉有可转移的评价反证。 |

供协调者先核榜位、日期、完整题摘、拟采用命题及排除口径。尚不签证据或 Books；作者继续每日机构与榜内主题发现，独立校准到位后同步证据判断。

## 主题补检和停止点

同一官方原榜的 `title + list-subjects` 做定位；主题匹配不是贡献准入，下面的数量是检索分段命中，可跨组重复。对模糊标题和潜在主线命题实际读原题摘，不以命中数估候选数。自原榜 New `#1–795`、Cross `#796–882`、Replacement `#883–1424` 内定位，各组在原页末停止，未递归进月榜或其他日。另对 Cross 单独浏览相关标题，以及针对已发现的冷门表述/具名关联补查精确原件。

| 分类组 | 用于发现的标题同义词 | 命中 New / Cross / Replacement |
| --- | --- | --- |
| `cs.CL`, `cs.LG` | language/foundation model, autoregressive, reasoning, transformer, mixture of experts, state space, quantization, post-training | 73 / 5 / 40 |
| `cs.DC`, `cs.AR`, `cs.PL`, `cs.OS`, `cs.PF` | GPU, inference/serving, acceleration, kernel, parallel, offload, scheduling, memory, compilation, performance, fault tolerance | 16 / 0 / 6 |
| `cs.CV`, `cs.RO` | multimodal, vision-language, diffusion, video generation, world model, VLA, embodied, spatiotemporal, on-device | 47 / 0 / 43 |
| `cs.AI`, `cs.IR`, `cs.MA` | agent, retrieval/RAG, tool use, guardrail, safety, verification, evaluation, alignment, oversight | 56 / 0 / 23 |

Cross `#828` 来自 eess.AS，从 AV Reasoning 标题补进；不因未命中视觉字面正则丢掉。补查 RAG 融合/可训练检索、端侧语音、VLA、状态转换和稀疏服务反例得到 [作者逐项证据](SECOND.md)。读取相关 Replacement 只在会改变旧证据的差分范围，结果见 [REVISIONS](REVISIONS.md)。辅助只定点用 [HF 04-01 日期入口](https://huggingface.co/papers/date/2025-04-01) 导航，不用其排序/当前版本定日。机构和触发来源另在 [SOURCES](SOURCES.md)。

新增代表排除，供独立按来源/理由抽检：

- New #377 [Onboarding Buddy](https://arxiv.org/abs/2503.23421v1)：在一个项目将 RAG/CoT/IDE 集成用于入职，评价 8 人主观帮助，未建立调度或验证的新条件；不因题目含 Agent 扩池。
- New #625 [The Rubric is All You Need](https://arxiv.org/html/2503.23989v1#S5.SS1)：确有 GPT-4o-mini、Claude 3.7 的 OOP CRE 对照，不能说没比较另一模型；§7 的总体讨论主要指 GPT-4o。题目专用 rubric 在 DSA 改善，在 OOP 同一 EME 的 Spearman .902 未超过通用规则 .909。两套课程和有限模型未改变跨任务裁判选择，仍为贡献排除。
- New #726 [GPU-centric Communication Schemes](https://arxiv.org/abs/2503.24230v1)：已读完整题摘。GPU-aware 数据路径与 GPU-centric 控制路径是有用的已知分类，原文汇总已有方案和挑战，没有新系统原件或具有新人群的直接对照，因无贡献差额排除而不是因系统主题不在范围。
- New #600 [Model Hemorrhage](https://arxiv.org/html/2503.23924v1#S6)：Perspective 中确有实测，50% structured pruning 的 WikiText2-PPL 随方法和有无微调分叉。70% sparsity 与 4-bit 的跨方法对照未对齐实际存储、kernel 或同硬件预算，不能用统称建立统一阈值；仍为贡献排除，不说没有实验。
- DeepMind [Snowplow 分类与作者原件](https://deepmind.google/research/publications/127036/) 和 Seed [电解液力场](https://seed.bytedance.com/public_papers/a-predictive-machine-learning-force-field-framework-for-liquid-electrolyte-development) 分别是通用 OS 测试和暂缓 AI for Science；不是因为来源不可信。撤回重复、具名安全信号和 ORZ 归属另见 [REVISIONS](REVISIONS.md)。各数不是全榜排除数量。
