# 2024-12-31 Daily｜来源与日界账本

窗口：北京时间 2024-12-30；执行于 2026-12-02 北京时间。机构实际检查入口及停止范围见[日报 §2](../../31/README.md#2-来源覆盖)。未运行 Catchup、Weekly 或当前日报；腾讯混元整源、不可分旁路材料、用户指定 OpenReview 单项和 AI for Science 不在本次检查。

## arXiv：假日公告与有界重建

- [2024 官方公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)给出美国东部 `12-24 14:00`（含）至 `12-27 14:00`（不含）收到且接受的材料于 `12-29 20:00 EST` 公告，即 `12-30 01:00 UTC` / 北京时间 `12-30 09:00`。结合[2025-01-06 官方公告及发号规则存档](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与[DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，对该提交批次的具名正文，取公告的最早可能日界；若对应可查的 arXiv 登记时间不早于此且仍在北京时间同日，则允许限定公告日期，**不把登记写成实际公示时间**。对更早提交或正文首公开有别源证据的情形不套用。
- 查询登记方 `arxiv.content`、`registered:[2024-12-29T16:00:00Z TO 2024-12-30T15:59:59.999Z]`：[游标初页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-12-29T16%3A00%3A00Z+TO+2024-12-30T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bcursor%5D=1&fields%5Bdois%5D=doi%2Cstate%2Cregistered%2Cversion%2Csubjects%2Cdescriptions%2Cdates%2Ctitles)、[初页返回的下一游标](https://api.datacite.org/dois?client-id=arxiv.content&fields%5Bdois%5D=doi%2Cstate%2Cregistered%2Cversion%2Csubjects%2Cdescriptions%2Cdates%2Ctitles&page%5Bcursor%5D=MTczNTUyOTc0NjAwMCwxMC40ODU1MC9hcnhpdi4yNDEyLjE5NjEw&page%5Bsize%5D=1000&query=registered%3A%5B2024-12-29T16%3A00%3A00Z+TO+2024-12-30T15%3A59%3A59.999Z%5D)。实际返回 1000 + 193、1193 个去重 DOI、末页无 `links.next`。这是全学科登记原始计数，不是当日新稿计数。按 `subjects[].subjectScheme=arXiv` 取清单 12 个分类交集再按 DOI 去重得 443；其中 428 个的 v1 提交字段处于该公告批次的必要截止条件，15 个更早提交，不能默认同窗。
- 在该日期候选集合上，按清单的架构、训练/预训练/优化、上下文、token/草稿/量化、GPU/运行时、Agent/工具/规划/检索、VLM/生成/世界模型/控制、评价与可靠性等主题和同义词筛标题并检查相关或含糊完整题摘。遇到分类外的锚点只定点恢复。范围和贡献分开；全学科登记和 12 类标签交集均不是“每项已读”。复核抽样可从下方具名排除项与实选证据开始。
- [官方 CS 月列表](https://arxiv.org/list/cs/2024-12?skip=0&show=25)只有月标题及分页，不能替代日公告；[原 CS 日榜档案索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241229&to=20241231&filter=statuscode%3A200&output=json)只有 12-29 UTC 且最晚 `14:11:06Z`，早于目标批次。对照 `cs.CL/new`、`cs.LG/new`、`cs.AI/new`、`cs.CV/new`、`cs.DC/new`、`export.arxiv.org/list/cs/new` 和 `arxiv.org/rss/cs` 的邻接日期索引，另核 12-30～次年 01-04 UTC 的 `cs/recent`、`cs/pastweek`、`export.arxiv.org/list/cs/recent`、`cs.CL/recent`、`cs.DC/recent`（索引 HTTP 200 空数组），未恢复目标批次的原 New / Cross / Replacement 列表。没有用月列表、当前摘要或 DOI 代称“无重要修订”；补原榜后只补受影响的主题、修订和早提交日界。

### 具名 arXiv 证据字段

下表每行链接都是精确 DOI 记录，状态均为 `findable`；核对 arXiv 该 ID v1 的提交历史和相应作者稿。日期以下列原始 UTC 字段加上述下界判定，不把 v2+ （含同日提交但后续才公告的 InfAlign v2）倒填为 v1；批量元数据里的题摘可能是后版，Dovetail 的当窗证据以精确 v1 为准。下列日期证据也覆盖几项后被更早正文排除或暂留的家族，并非候选清单。

| DOI 后缀 | v1 Submitted (UTC) | registered (UTC) |
| --- | --- | --- |
| [2412.18675](https://api.datacite.org/dois/10.48550/arxiv.2412.18675) | 12-24T20:28:07Z | 12-30T03:12:19Z |
| [2412.18695](https://api.datacite.org/dois/10.48550/arxiv.2412.18695) | 12-24T22:51:29Z | 12-30T03:12:48Z |
| [2412.18702](https://api.datacite.org/dois/10.48550/arxiv.2412.18702) | 12-24T23:22:04Z | 12-30T03:12:59Z |
| [2412.18811](https://api.datacite.org/dois/10.48550/arxiv.2412.18811) | 12-25T07:42:22Z | 12-30T03:15:45Z |
| [2412.18910](https://api.datacite.org/dois/10.48550/arxiv.2412.18910) | 12-25T13:57:33Z | 12-30T03:18:14Z |
| [2412.18911](https://api.datacite.org/dois/10.48550/arxiv.2412.18911) | 12-25T14:00:14Z | 12-30T03:18:15Z |
| [2412.18914](https://api.datacite.org/dois/10.48550/arxiv.2412.18914) | 12-25T14:14:31Z | 12-30T03:18:20Z |
| [2412.18934](https://api.datacite.org/dois/10.48550/arxiv.2412.18934) | 12-25T15:45:18Z | 12-30T03:18:49Z |
| [2412.19087](https://api.datacite.org/dois/10.48550/arxiv.2412.19087) | 12-26T06:57:04Z | 12-30T03:22:41Z |
| [2412.19178](https://api.datacite.org/dois/10.48550/arxiv.2412.19178) | 12-26T11:32:00Z | 12-30T03:24:59Z |
| [2412.19255](https://api.datacite.org/dois/10.48550/arxiv.2412.19255) | 12-26T15:45:45Z | 12-30T03:26:55Z |
| [2412.19291](https://api.datacite.org/dois/10.48550/arxiv.2412.19291) | 12-26T17:34:26Z | 12-30T03:27:49Z |
| [2412.19326](https://api.datacite.org/dois/10.48550/arxiv.2412.19326) | 12-26T18:56:05Z | 12-30T03:28:41Z |
| [2412.19361](https://api.datacite.org/dois/10.48550/arxiv.2412.19361) | 12-26T22:04:23Z | 12-30T03:29:33Z |
| [2412.19436](https://api.datacite.org/dois/10.48550/arxiv.2412.19436) | 12-27T04:02:46Z | 12-30T03:31:25Z |
| [2412.19444](https://api.datacite.org/dois/10.48550/arxiv.2412.19444) | 12-27T04:22:02Z | 12-30T03:31:39Z |
| [2412.19450](https://api.datacite.org/dois/10.48550/arxiv.2412.19450) | 12-27T04:37:39Z | 12-30T03:31:48Z |
| [2412.19496](https://api.datacite.org/dois/10.48550/arxiv.2412.19496) | 12-27T07:33:39Z | 12-30T03:32:59Z |
| [2412.19505](https://api.datacite.org/dois/10.48550/arxiv.2412.19505) | 12-27T07:44:07Z | 12-30T03:33:12Z |
| [2412.19509](https://api.datacite.org/dois/10.48550/arxiv.2412.19509) | 12-27T07:55:36Z | 12-30T03:33:19Z |
| [2412.19512](https://api.datacite.org/dois/10.48550/arxiv.2412.19512) | 12-27T08:03:22Z | 12-30T03:33:23Z |
| [2412.19513](https://api.datacite.org/dois/10.48550/arxiv.2412.19513) | 12-27T08:09:11Z | 12-30T03:33:24Z |
| [2412.19616](https://api.datacite.org/dois/10.48550/arxiv.2412.19616) | 12-27T12:23:39Z | 12-30T03:35:55Z |
| [2412.19707](https://api.datacite.org/dois/10.48550/arxiv.2412.19707) | 12-27T16:02:34Z | 12-30T03:38:15Z |
| [2412.19723](https://api.datacite.org/dois/10.48550/arxiv.2412.19723) | 12-27T16:21:58Z | 12-30T03:38:39Z |
| [2412.19726](https://api.datacite.org/dois/10.48550/arxiv.2412.19726) | 12-27T16:30:12Z | 12-30T03:38:43Z |
| [2412.19792](https://api.datacite.org/dois/10.48550/arxiv.2412.19792) | 12-27T18:45:36Z | 12-30T03:40:22Z |

### 贡献筛选、重复与待定日期

| 家族 | 处理依据 |
| --- | --- |
| [DeepSeek-V3 2412.19437v1](https://arxiv.org/abs/2412.19437v1) | DOI 登记 `2024-12-30T03:31:27Z` 只约束 arXiv 公告；作者已在 [12-27 日报的前一自然日 12-26](../../27/README.md)公开具有同核心的报告。该家族当天另有[作者模型卡差异](https://huggingface.co/deepseek-ai/DeepSeek-V3/commit/4c1f24cc10a2a1894304c7ab52edd9710c047571)只增引文、[GitHub 文档差异](https://github.com/deepseek-ai/DeepSeek-V3/commit/94410f8d5875a3b8694e8bae43ade84c4ba58946)补多机入口及原 [SGLang v0.4 DP Attention 文档](https://lmsys.org/blog/2024-12-04-sglang-v0-4/#data-parallelism-attention-for-deepseek-models)、说明 MTP 仍在开发。维护者已在 [12-26 的原 issue 讨论](https://github.com/sgl-project/sglang/issues/2591)给过多机示例入口；README 差异不改代码，因此仅记源级支持边界，不作新修订候选或运行保证。 |
| [DeepMind CompWoB](https://deepmind.google/research/publications/46840/) | 官方出版选列标 12-31，日期不在本窗；相同核心 [2023 作者预印本](https://arxiv.org/abs/2311.18751)已公开，后续刊载不是新的核心贡献。 |
| [RTime 2412.19178](https://arxiv.org/html/2412.19178v1) | 反转视频和配对描述、三种评测与负样本微调的已知核心见更早的 [ACM MM 2024 作者正文](https://doi.org/10.1145/3664647.3680731)、[会议前稿](https://openreview.net/pdf?id=QPbeKwJNMb)及[作者 artifact](https://github.com/qyr0403/Reversed-in-Time)；本窗不再收首次公开。 |
| [Thought Rollback 2412.19707](https://arxiv.org/html/2412.19707v1) | 同作者同标题的 [2024-07 ICML 正文](https://proceedings.mlr.press/v235/chen24y.html)已包含回退、错误经验与实验主张；当窗 arXiv 挂载不证明实质性修订。 |
| [AdaGrad++ / Adam++ 2412.19444](https://arxiv.org/html/2412.19444v1) | 与 [ICLR 2025 公开索引中的前稿](https://openreview.net/pdf?id=CuupjjjT3U#page=1)同标题同核心算法；forum / 原 API 不给可复查日界或完整对照片段，不能仅按 arXiv 记为新稿。只在获得可验版本与公开日期后重开。 |
| [KV Cache Survey 2412.19442](https://arxiv.org/abs/2412.19442)／[Long Video Generation Survey 2412.18688](https://arxiv.org/abs/2412.18688) | 题摘为现有压缩/加速或视频范式的综述；没有新增控制实验或明确修正已采用事实。 |
| [LLM-Assisted VSS 2412.18819](https://arxiv.org/abs/2412.18819) | 作者从[更早 Grab 工程正文](https://engineering.grab.com/llm-assisted-vector-similarity-search)移载；固定向量召回后用 LLM 排序属现有管道，样例不是新的检索误差或费用边界。 |
| [Feature Alignment Distillation 2412.19449](https://arxiv.org/abs/2412.19449) | 教师/学生 feature、attention、输出三损失的组合；题摘没有可区分这些现有机制的消融或新增条件，不以模糊 GPT-4 对照证明架构、效率或质量。 |
| [NADER 2412.19206](https://arxiv.org/abs/2412.19206)／[Agents on the Bench 2412.18697](https://arxiv.org/abs/2412.18697) | 前者面向视觉 NAS，教师评估/历史反馈的应用不等 LLM runtime 或训练机制本身；后者把既有多 Agent 分工用于司法评估，没有一般协作失效/恢复条件。 |
| [Goal State Generation 2412.18877](https://arxiv.org/abs/2412.18877)／[MLLM-SUL 2412.19406](https://arxiv.org/abs/2412.19406) | 前者杯架约束下是目标位姿数据及重叠修正，不能外推闭环执行或一般 VLA；后者为交通场景理解适配，未建立机制或资源边界。 |
| [HuatuoGPT-o1 2412.18925](https://arxiv.org/abs/2412.18925)／[Biology-Instructions 2412.19191](https://arxiv.org/abs/2412.19191) | 仅以宽检题名界定暂停范围，未打开或采用内容；不经 Data/Eval owner 旁路。 |
| [2412.18621](https://arxiv.org/abs/2412.18621)／[2412.18639](https://arxiv.org/abs/2412.18639) | 两个官网均有管理方文本重合提示，分别指向 `2406.10952` 和 `2412.18023`；重合是需核增量的信号，不自动等同“重复/撤回”。早提交的日界也未确定；本窗不把它们视作可采的新安全机制。 |
| [2412.18613](https://arxiv.org/abs/2412.18613)／[2412.18624](https://arxiv.org/abs/2412.18624)／[2412.18626](https://arxiv.org/abs/2412.18626)／[2412.18644](https://arxiv.org/abs/2412.18644)／[2412.18645](https://arxiv.org/abs/2412.18645) | 分别为视觉反例、grokking 理论、字母计数、DynaGRAG、条件多样性度量 Scendi。DOI 均在目标日 findable，但 v1 提交早于本次圣诞池，公告最早界可能更早。登记顺序、非窗口日的论文引用和第三方以提交日标日期都不能修复日界；见日报 §5。 |
| [千帆 12-30 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 列出私有资源池购买/释放和自定义服务创建/扩缩容 API，`protocolVersion` 与 `deploymentConfig` 是当时用户合同字段；记录没披露调度器、模型训练或实际成本/隔离结果，不从字段补造新机制。 |
| [CogAgent-9B](https://www.zhipuai.cn/zh/news/76) | 官网页标 `2024/12/30 10:44`（中国站日期，不新增秒或声明精确公开时区）；[作者卡提交史](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)能看到 12-20 创建、12-24 “publish”、12-25 “finish”，但 Git 提交不能证明权重仓当时已经公开。另有[12-28 CLI 的公开回修](../../29/README.md#4-证据与知识整合)和[12-29 文档](../../30/README.md#4-证据与知识整合)，不改本日为新版具名技术披露事件的判断。精确比较[冻结模型卡](https://huggingface.co/zai-org/cogagent-9b-20241220/blob/0de2cad8d51f2621a15f9d6ba3eb2944a41f0292/README.md)与[2023 原论文](https://arxiv.org/abs/2312.08914v1)，不让当前 Hugging Face 自动部署提示倒填 2024 支持。 |
| [CypherBench 作者工程入口](https://github.com/megagonlabs/cypherbench) | 工程日志有较早试用，12-27 美国日写演示图；这与论文的 schema/任务及 provenance 指标不等。按 12-30 论文公告收，公共 artifact 单独计时，不把早 Git 日期直接当正文发布日期。 |
