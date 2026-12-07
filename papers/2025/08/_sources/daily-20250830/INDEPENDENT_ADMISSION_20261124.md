# 08-30 · 前稿复读与新增五项独立准入

复核者：Pascal（非作者）。复核日期：2026-11-24 BJT。只审 2025-08-29 BJT 的实际稿和作者[补集](TAIL_CALIBRATION.md#有界主题复查容易被第一轮漏掉的题摘)。下文证据由 Pascal 本轮独立读回；Avicenna 的 [11-23 首批](INDEPENDENT_ENTRY_20261123.md)及[尾批](INDEPENDENT_TAIL_20261123.md)仍按原署名和原范围复用，不代本批准入。

## 前 16 项修正读回

[日报](../../30/README.md) §3/4 前 16 项的原件证据已分别保存于 Pascal 的[前六项回执](INDEPENDENT_EVIDENCE_20261124.md)和[尾批十项回执](INDEPENDENT_TAIL_EVIDENCE_20261124.md)。本次只针对改动和上次阻点读回，不重复做全部标准审阅。

- **三项原纠正已通过正文读回。** Predictable Serving §4 不确定 `p4d.24xlarge`/80 GB 冲突和 Table 2 的实际卡，仍保台架读数；Incremental Learning 写明完整谱基底初始 Gram 可逆与满行秩；MCP-Bench 正确改成名称在可用集合、schema 分母、全部调用的执行成功定义，并移除例题表作为指标来源。原有两项 Books「已有覆盖」与其余「仅报告」处置不变。
- **尾批读回未签全部最终通过。** 此次基线仍把 Beacon 是否读取校准激活系于 E.C.；原件 §2、Table 1 明确 no E.C. 也用 `X`，with E.C. 另用量化路径激活。OptiMUS 同 0.3 框架数字无误，实际 Table 2 仍应把 `#S4.SS4` 换为 `#S5.T2`。两处归作者处理；不改报告。

## 优先五项：准入和事件归并

五项均实对[同一当窗官方 CS 榜回放](https://web.archive.org/web/20250829113836id_/https://arxiv.org/list/cs/new)的 New 榜位、完整题摘及具名精确版本。当窗榜可证 arXiv 公告，不能代更早官网或制品事件的公开字段；本表不签新增候选的完整标准/深入审阅。

| 本窗原件 | Pascal 的独立判断和下一步 |
| --- | --- |
| #421 [Embedding 容量上界 v1](https://arxiv.org/html/2508.21038v1) | **准入，7（3+2+2）。** 训练或索引调优通常假定相关集合在现有表示内可实现；§3 把固定文档单向量、点积得分下的精确逐查询二元相关性写为逐行严格分离，给出所需维数的 sign-rank 界（逐查询阈值带来的 1 维差）；这是选择候选表示的能力约束，而不只是模型分低。§4 在目标相关矩阵上直接优化自由向量，成功是构造证据，有限优化失败并非该实例不可实现的数学证明；§5 的 LIMIT 密集相关设计和真实文本模型结果是另外的压力对照，不把拟合曲线、传统检索或任何多向量方法当作普遍解。深入阶段分别核定理假设、严格排序/tie、真实文本对照及 d/k/索引成本；暂把检索选择路由至 `AGENT-RAG` Ch76，Ch12 只承接表示语义，不提前签 Books 采用。 |
| #285 [rStar2-Agent v1](https://arxiv.org/abs/2508.20722v1) | **准入，7（2+2+3），只限良性数学。** 精确 v1 §2.2.3 把 answer-only reward 与进入更新的轨迹人口分开：同题候选中的成功子集优选，失败子集均匀下采样以保多样性，绝非每条失败轨迹都保留；不把中间过滤写成新增的奖励真值。§5 Fig. 9 的同框架无筛选臂与外部 DAPO 分开，固定更新规模或平均回复较短都不等于等原始生成/验证费。深入时核原始与入选人数、全对/全错组、难度阶段、AIME 分母与失败多样性，不能把较短回复宣称为端到端省费、已消除 reward hacking 或通用执行能力。仅路由 `TRAIN-GRPO` Ch33；不取执行环境、工具案例或操作配置。 |
| #126 [AWorld v1](https://arxiv.org/html/2508.20404v1) | **窄准入，6（2+2+2），只取离线良性 rollout 的系统抽象。** §3.3/Table 2 证明报告可把一次周期的 rollout 生成与训练壁钟分列，两个训练栏不变、生成栏来自分布式与单机串行的比较，不是等资源或训练 kernel 加速。该表没有独立的良性离线子集分母，聚合倍率不得作为该子集的性能证据；下一步仅在可分离的良性请求/状态/排队和资源口径上核验，若无则只报告分账边界或隔离定量主张。不读取或复造执行路径。该作者仓同家族，[PyPI `aworld` 0.1.0](https://pypi.org/project/aworld/0.1.0/)明载 04-16 发布且主页指同仓，[作者仓](https://github.com/inclusionAI/AWorld)另列早期评估记录并引用本 arXiv ID；这些是旧制品/评估线索，不是本技术报告同一正文。当前只认报告 v1 的当窗公告，不认框架初发，不加一个本日制品。路由 `AGENT-PLATFORM` Ch84 的训练体验产物接口，未签 Books。 |
| #213 [MERIT arXiv v1](https://arxiv.org/html/2508.20577v1) | **作为已有 ICML 技术披露的同核公告关闭，不评分、不增候选。** [ICML 官方具名海报](https://icml.cc/virtual/2025/poster/45497)原 HTML JSON-LD 的 `datePublished=2025-05-08`、`dateModified=2026-04-15` 属该海报记录；官方题摘已载同作者、max-norm/element-wise trust ratio、GPT-2 Medium 在 48B tokens 下 6K/480 的同一结果。另逐页比 [PMLR 会议版 PDF](https://proceedings.mlr.press/v267/luo25u.html) 和 [arXiv v1 PDF](https://arxiv.org/pdf/2508.20577v1)：均 20 页，规范化后第 2–20 页提取文本一致，首处差别在首页链接尾斜杠；方法、Llama 补测及表项并非本窗新增。**纠正作者补集中 PMLR 的时间口径**：[卷 267](https://proceedings.mlr.press/v267/)列 07-13–19 是会议期，[官方出版回执](https://github.com/mlresearch/v267#readme)明载卷于 10-06 出版；不靠卷的出版日期证明早于 arXiv，也不把海报日期补成精确 PDF 公开日。OpenReview 论坛验证页/API 403，没有声称读取其真实公开时标。 |
| #348 [OLMoASR arXiv v1](https://arxiv.org/html/2508.20869v1) | **贡献准入 6（2+2+2），一家族；首公开排序待定。** [Ai2 原文章](https://allenai.org/blog/olmoasr)标 `August 28, 2025`，直接链接 [Ai2 GitHub 技术报告 PDF](https://github.com/allenai/OLMoASR/blob/main/tech_report/olmoasr_tech_report.pdf)，和 arXiv v1 同作者、Pool/Mix、模型与 WER 配对；两 PDF 都是 17 页，去 arXiv 页眉、空白及软连字符后每页提取文本均相同（字节不相同，未核图像素）。因此两份是同一报告的镜像，不作为两次首次公开；文章自身仍是配套披露，制品不是论文。原榜确证 arXiv 公告落 08-29 BJT；Ai2 的日期级标签不补时区，PDF 历史页面缓存未命中、路径 API 403，不能断定 GitHub PDF 先于/晚于窗口或声称 08-29 是全球第一次正文公开。若日报候选列要求首公开落窗，先放归属缺口，保留已证 arXiv 公告，不迁移日期；可接受的定点重开材料是带公开时标的 Ai2 正文链接或固定可访问历史快照，须能界定同一 PDF 早界。技术增量是区分英语语音的筛选质量、训练可见小时和未见域 WER；标准证据核固定底座/总可见数据、短/长反侧、未见域口径，不能用匹配单一 Whisper 项证明通用超越或流式部署。路由 `TRAIN-DATA` Ch27 的数据质量条件与 Ch23 语音表示交接。 |

补集 §「有界主题复查」写 23 条，表内实际列 **24 个不同榜位**；本次优先五项单独记，不从这个差异倒推作者已读题摘数量，也不把所有 740 条作为审阅队列。其余具名题摘另分批校准。未写作者稿、Books、索引或 State；未用 Catchup、未访问暂停源、不签整日。
