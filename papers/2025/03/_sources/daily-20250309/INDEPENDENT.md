# 2025-03-09 Daily：独立复核

复核者：本轮主协调（非报告作者）。北京时间窗口 2025-03-08。此处仅记录已实际完成的部分，不构成整日报验收。

## 首批准入、版本和证据

- **Gemini Embedding 实验 API：准入、标准证据、已有覆盖通过。** 实读 [Google 工程发布](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/) 和 [Gemini API 日志 03-07 项](https://aistudio.google.com/docs/changelog#03-07-2025)，一致识别实验 API；另直接读取[署名作者的发布原始字段](https://cdn.syndication.twimg.com/tweet-result?id=1898081742767919384&token=0)，正文称正在逐步放出，`created_at` 为 `2025-03-07T18:42:06.000Z`，转北京自然日为 03-08。只归这条具名发布事件，不猜博文时区、具体区域何时可调用，或将后续报告当作当天论文。复核[作者报告 v1 §3.2、§5.1–5.2](https://arxiv.org/html/2503.07891v1)，模型截短涉及指定训练的前缀维度，不是任意维度等质量；132 是 MTEB Multilingual 任务数，68.32 是 task mean，不替逐维召回、混索引或线上预算签字。比较 [Ch76 现有 Matryoshka 与读出验收](../../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)，已有低维成本和条件召回分验。认可 2+2+2=6 与不写书。
- **MPAW：准入方向通过，初版证据受限，暂缓入 Books。** [可公开检索的官方论坛索引正文](https://openreview.net/forum?id=zMtCKA4APY)实际列 Published 08 Mar 2025、Last Modified 23 Apr 2025，摘要确认多偏好组合和解码接口，具备标准审阅资格。活动论坛触发验证后停止，不绕过。[可直接访问的论文现件 §3.1–3.2、Alg.1、§4 Table 1](https://openreview.net/attachment?id=zMtCKA4APY&name=pdf)支持将组合权重加在序列代理的分数或已对齐 logits 上，两路权限不同；试验是同 Qwen2 家族的 logits 对照，表中等权代码 45.49 低于原模型 46.31，独立训练基线又更高，最高数学对应的代码未测。不同词表的序列重排不是表 1 实证，不批准 Pareto、代码全面提高或免额外系统成本。拿不到首个公开正文或可审计同核心版本关系，现件的数字不得冒充当日初版；认可先保留精确缺口，不把它写进 Ch20。

## 日期及代表排除

- **START v1/v2：维持日期排除。** 独立读取 [DataCite 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.04625)为 `arxiv.content`、`findable`，登记上界 `2025-03-07T03:14:36.000Z`；配合[适用的官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)和精确提交，v1 落北京时间 03-07。v2 晚于纽约周五 cutoff，未见例外公告，不从周六北京时间提交归窗。未因日期排除否定工具训练的技术内容。
## 扩展样本与日级独立复核

- 独立检查 [SSI-FM 原始目录](https://sites.google.com/berkeley.edu/selfimprovingfoundationmodels/accepted-papers)全页标题及具名早稿。录用目录无逐篇时间，不是公告榜。核 [HEAL v1 §3.2](https://arxiv.org/html/2412.04661v1)、[RMBoost v1 §4.1](https://arxiv.org/html/2407.16008v1)已有聚类分级损失及按预设偏好条件生成配对的核心，各 DOI 的 `registered` 实取 2024-12-09T02:37:47Z 和 2024-07-24T01:43:47Z，均不能作为本日新稿。[Verifier-Guided Search v1](https://arxiv.org/abs/2502.00271v1)完整题摘已明确误排/剪枝反证，不因后来会议再计。另对 [REFUTE](https://arxiv.org/abs/2502.19414v1)、[Great Models Think Alike](https://arxiv.org/abs/2502.04313v1) 和 [AgentBreeder](https://arxiv.org/abs/2502.00757v1) 检查具名同核线索；独立精确 DOI 登记分别是 02-27、02-07、02-04，官方会务标题指向同一研究家族。缺本窗实质增量证据，不重复评分或引入实验。后两项只作安全评估界限检查，不保留攻击操作。
- [OpenRAG v1](https://arxiv.org/abs/2503.08398v1) 明确改变相关性评分所服务的消费者；精确提交 03-11 13:04:05Z 与 DOI 登记 03-12 02:33:42Z 只确定 arXiv 事件不属于本窗。既有会议线索仍缺正式公开日，不继续请求受限接口。[Think, Prune, Train v1](https://arxiv.org/abs/2504.18116v1) 和 SICA 后出同族正文不证明 workshop 首发。Diversity Collapse 的可检索官方现稿摘要保留 Pass@1 与 Pass@k 的反侧，直播论坛/附件重放触发验证后停止；稿件身份和现在能读取不等于是 03-08 已公开。Backtracking、SICA、Think/Prune/Train、Diversity Collapse、OpenRAG 需可核日期与精确正文才能重开，不能按后出摘要入 Books。
- 机构边界核 [OpenAI 官方历史 index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)的 03-10→02-27 跨窗，[DeepMind 精选页](https://deepmind.google/research/publications/page/3/) 的 KiVA→TIPS，[Seed 历史站](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)的 Babel Tower / Seedream 两条内嵌日期，及 [Kimi 目录](https://platform.kimi.com/blog)、当期 arXiv 公告日程和保存页头相互对照。只采各可验证列表与代表定点，不把目录空段替代其它历史索引。Google Research、FAIR、智谱、文心、MiniMax 缺口仍须明确；混元按用户授权停查。独立抽查包括日期排除、早稿重复、产品/合作不构成机制和具名评估反侧，不作其余普通标题全量复核。

**结论：通过实际核查范围。** 两家族逐项有处置：Gemini 标准完成、Ch76 已有覆盖；MPAW 公告日和现件约束已核，所缺首公开正文是外部终态保留项，暂不据其当前附件采用当日技术或写 Ch20。没有 Books 改动。机构缺口与上述具名事件必须在 §5 独立列明，不用于正面证据、Books 或无遗漏断言，不因外部缺口要求重跑全部来源。待日报作者同步终稿和 V3 校验后才改状态。
