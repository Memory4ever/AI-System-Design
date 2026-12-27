# 2023-02-25 Daily：当窗原始来源与首批准入

仅北京时间 2023-02-24，UTC `[02-23 16:00, 02-24 16:00)`；分区作者不移动邻日。原始缓存 `/tmp/asd-0225.3unekhno`。

## 发现与停止点

- [全 CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230223160000&to=20230224155959&output=json&filter=statuscode%3A200)与 cs.CL 均 HTTP 200 空。01:10、09:10Z Availability 返回实际 [Mon 20 Feb 原榜](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)；15:40Z 则返回 [Mon 27 Feb 原榜](https://web.archive.org/web/20230227231226/https://arxiv.org/list/cs/new)，重放实取页内 Thu 23→Fri 24 收件/Mon 27 Feb 公告，New #1–206、Cross #207–248、Replace #249–422。没有 Fri 24 Feb 日头的原件，不能借用任一邻窗，更不使用 Catchup。没有本窗 New/Cross/Replace 完整性。
- [定窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-02-23T16%3A00%3A00Z+TO+2023-02-24T15%3A59%3A59Z%5D&page%5Bsize%5D=200&page%5Bnumber%5D=1)报告 total=701；常规 200 条页第 3 页超时，改用 [相同窗的字段投影](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-02-23T16%3A00%3A00Z+TO+2023-02-24T15%3A59%3A59Z%5D&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cregistered%2Cstate&page%5Bsize%5D=650&page%5Bnumber%5D=1)，两页实际 650/51，唯一 701。列表只在普通语言生成、模型评价、多模态融合与生成、长上下文和系统计算边界检索相关题名；未打开界外风险题摘。下表 v1 均实读题摘、核 exact DOI 为 `arxiv.content/findable`，使用 02-24 01:00Z 最早界及单篇登记界，整个区间落北京 02-24；不将登记字段作逐篇实际公告。
- OpenAI News RSS 原件 1,492 条，确窗内一条 [Planning for AGI and beyond](https://openai.com/index/planning-for-agi-and-beyond/) 02-24 08:00Z。是发布/治理原则，没有新的具体机制、运行验收协议或确版实验，且页面含更新提示，不把后文合并为当日工程事实。
- Google Atom 两条：Health 回顾范围外；[Pre-training generalist agents using offline RL](https://research.google/blog/pre-training-generalist-agents-using-offline-reinforcement-learning/)发布 02-23 13:21 PST（北京 02-24 05:21），是普通 Atari 离线预训练的研究解读，回指 [2211.15144v1](https://arxiv.org/abs/2211.15144v1) 已有的多任务 Q-learning、规模比较及上下游迁移。本窗博客没有新训练协议证明；不能把后续 v2（04-17 提交）或 ICLR 年份并进当日；数字归因须保两份实际设置。[Pubs 02-22](https://web.archive.org/web/20230222165349/https://research.google/pubs/) 与 [DeepMind 02-16](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog) 均为公开来源的窗外邻点；不能代替日目录。
- Meta Newsroom 窗口空，FAIR 精确索引空、实际 Availability 最近 [02-22 11:40:43Z](https://web.archive.org/web/20230222114043/https://research.facebook.com/publications/)不在窗。Anthropic 精确 CDX 空、03-09 近邻不在窗。GLM-130B 具名 [7f173ab](https://github.com/THUDM/GLM-130B/commit/7f173abe970a5be8318ab78810cf65cb362b7f3e) 的实际 commit JSON 只删 README 致谢 31 行，无模型、许可、对外接口或性能差；仅据此关闭这个家族的仓事件，不代表全研究源。ERNIE develop 窗口接口空，限分支；几个历史项目目录仍未取到，Hunyuan 按用户暂停未访问。
- LLaMA 不计候选。官方研究页的 [最早实读同题回放](https://web.archive.org/web/20230224160919id_/https://research.facebook.com/publications/llama-open-and-efficient-foundation-language-models/)是 16:09:19Z，北京 02-25；不由该上界推断此窗之前未公开。协调方已隔离仓创建、过界后的 `PublicEvent` 与 16:00Z 前的 WatchEvent（不认证已公开同版根稿），本日不采用未经定时的发布/论文命题，不把窗口问题解决为改日期。

## 首批拟入选

所有登记均为 UTC 02-24；以下仅普通非操作性机制与证据。

| 确版原件 | v1 提交 → 登记界 | 要核的新增选择或反侧 |
| --- | --- | --- |
| [Active-Prompt v1](https://arxiv.org/abs/2302.12246v1) | 02-23 18:58:59 → 02:01:11 | 示例不再任意选：以多次采样产生的不确定性分配人标思路预算；核标注与抽样成本、静态对照、相关度和模型间转移，不能从一致性推真实性。 |
| [Multimodal Information Decomposition v1](https://arxiv.org/abs/2302.12247v1) | 02-23 18:59:05 → 02:01:13 | 让冗余、独有和协同成为可比较的量，而非只看融合后分数；核合成真值及普通多模态任务的估计条件、不能凭幅值建立因果或普遍模态选择。 |
| [DiffusioNeRF v1](https://arxiv.org/abs/2302.12231v1) | 02-23 18:52:28 → 02:00:50 | 在有限视角的优化中加入 RGBD 联合先验而不是只比较最终照片，引导几何与颜色；核普通静态视图的先验域、渲染反传成本和不同评价指标，不认证真实几何。 |
| [InfoSeek v1](https://arxiv.org/abs/2302.11713v1) | 02-23 00:33:54 → 01:48:30 | 分开从视觉定位实体与取得实体事实的瓶颈；不是只多建 VQA 数据，需看已知/未知实体拆分、显式检索与背诵、人工/自动评价的差异。 |
| [VoxFormer v1](https://arxiv.org/abs/2302.12251v1) | 02-23 18:59:36 → 02:01:20 | 用可见占据体素开始，而非让二维像素直接监督遮挡空间，再从可见状态补全语义；核深度错误及掩码稠化边界，不推到真实行动或传感安全。 |
| [Language Model Crossover v1](https://arxiv.org/abs/2302.12170v1) | 02-23 17:12:34 → 01:59:21 | 有合适父样本时用 ICL 执行普通文本/表达式的结构变异，区分产生候选与外部适应度筛选；只评价普通文本/表达式的合格率、评价预算和反侧，不读或采用代码执行实验。 |
| [Generalization Ability of Retrieval-Enhanced Transformers v1](https://arxiv.org/abs/2302.12128v1) | 02-23 16:11:04 → 01:58:21 | 将训练/检索数据库的词面重合与实际可迁移知识分账；读 RETRO 受控重合实验、未重合上下文、检索增益不能直接认证泛化的反例。 |
| [Side Adapter Network v1](https://arxiv.org/abs/2302.12242v1) | 02-23 18:58:28 → 02:01:05 | 侧路分开掩码 proposal 与回写给冻结 CLIP 的 attention bias，使区域几何与读出类别不过度绑定；核额外特征存活、同精度基线和非零开销。 |
| [Teacher Intervention v1](https://arxiv.org/abs/2302.11812v1) | 02-23 06:48:24 → 01:50:52 | 让教师在训练期替换层间误差信号，再逐段退掉引导，使量化模型遇到自身累计误差；核位宽、有限模型任务及训练成本，不能推出推理也可访问教师。 |

代表性排除：传统单物体 tracking 综述是目录/比较，没有本项目需要的通用长时记忆机制；治理公告、无实现差的致谢修改、Google 旧论文的博客解释分别按实际证据关闭，不互替来源。暂列日首批，待非作者校准；登记分页已补齐，实际历史名单与部分研究目录仍须按本窗恢复，无 Books 写入。

具名版本准备：缓存已取八份 exact v1 HTML（11713、11812、12128、12231、12242、12246、12247、12251）；12170 保 exact v1 题摘，之后只定点看普通文本与表达式对照。InfoSeek 确版 §4.1/4.2 已分别设 without-KB/with-KB，§5.1/5.2 分别给结果，预测路径不是后续稿才引入；不混入 v2 以后或 EMNLP 成稿的数字。v1 项目链接（含 `open-vison-language` 原拼写）、作者公开仓所用 `open-vision-language` 对应网页以及 Active-Prompt 作者 repo 的具名早期 CDX 至窗尾均实返空；不给更早的公开证据，也不以当前仓 README 定首发。未提前完成标准审阅或 Books 判断。
