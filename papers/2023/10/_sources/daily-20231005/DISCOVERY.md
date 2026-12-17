# 2023-10-05 Daily：10-04（北京时间）首批发现与日期核验

检查批次：2026-12-12T11:25:06～11:28:47+08:00。这里只记录实际查过的来源和具名判断，不把宽表变成队列。

## arXiv 与机构题录

检查 [cs.CL 2023-10 官方月表](https://arxiv.org/list/cs.CL/2023-10?show=2000) 确认具名匹配，但首页题头只给月份，并无当日 New/Cross/Replacement 边界。DataCite 初探查询 `doi:10.48550/arxiv.2310.* AND registered:[2023-10-04T00:00:00Z TO 2023-10-04T23:59:59Z]`，`page[size]=10` 的第 1 页报告 850 条、85 页；纯注册日的全集跨学科、并非当日公告，不以之作覆盖或候选数，后续按主题和类别收窄。

精确 DOI 回包 `relationships.client.data.id=arxiv.content`、`attributes.state=findable`；以下时间字段均保持 UTC 字面值。两条唯一 v1 都在周一 14:00 后、周二 14:00 前（纽约 EDT），据 [arXiv 公告与发号规则](https://info.arxiv.org/help/availability.html) 正常最早槽为 10-04 00:00Z；[DataCite 登记字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 与发号规则共同给出最晚界，区间完整落在北京时间 10-04。字段不改写成实际精确公告时刻。`Updated` 只保作原件索引，不独立决定公开日。

| 身份 | 唯一 v1 Submitted | v1 Updated | DOI registered | 题摘筛选 |
| --- | --- | --- | --- | --- |
| [2310.01798v1](https://arxiv.org/abs/2310.01798v1) · [原始 DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01798) | 2023-10-03T04:56:12Z | 2023-10-04T00:15:56Z | 2023-10-04T01:26:51.000Z | 原来会把改写/多轮收益归为内生纠错 → 同一设计分离真值停止与无标签纠错 → 重新审查无外部反馈时是否选 retry、修订或 verifier。 |
| [2310.01714v1](https://arxiv.org/abs/2310.01714v1) · [原始 DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01714) | 2023-10-03T00:57:26Z | 2023-10-04T00:12:04Z | 2023-10-04T01:24:51.000Z | 常规 CoT 要固定手写或外部检索样例 → 逐题生成示例或相关知识 → 值得检验何种难度/模型时可换掉外部示例获取。 |

[DeepMind Self-Correct](https://deepmind.google/research/publications/48252/) 与 [DeepMind Analogical](https://deepmind.google/research/publications/51283/) 的现题录日期均为 10-03，出版入口指向 arXiv，不提供独立带日期的早期全文、也不重复计为本窗新事件。定点查两条精确题名的早稿 / 2023 年 9 月 / October author release，找到同家族题录、派生索引和后续 ICLR 正式稿。直接论坛/API2 按 ID 路径拦截后，复核者与作者分别通过 OpenReview 官方题名搜索 [Self-Correct](https://api2.openreview.net/notes/search?term=Large%20Language%20Models%20Cannot%20Self-Correct%20Reasoning%20Yet&content=title&limit=20) 和 [Analogical](https://api2.openreview.net/notes/search?term=Large%20Language%20Models%20as%20Analogical%20Reasoners&content=title&limit=20) 回读原字段：论坛 ID 分别为 `IkmD3fKBPQ`、`AgDICX1h50`，`cdate=tcdate` 分别为 `1695237393930`、`1695347250549`，`readers=["everyone"]`，两条 `odate=1697213872796`，即 2023-10-13 16:17:52.796Z / 北京 10-14 00:17:52.796。[OpenReview 定义](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public) 指定 `odate` 才是论坛公开字段；创建更早不表示已公开。两个当前 arXiv 题录均有后续版本，未显示撤回/纠错提示；保留 v1，不把后续日期、结果或正式稿倒灌。

## 当日索引与限定主题查询

在 [Wayback Availability API](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs.CL%2Frecent&timestamp=20231008) 以 `timestamp=20231008` 请求下表各类的 `arxiv.org/list/<cat>/recent`，以 `https://web.archive.org/web/<捕获时刻>id_/https://arxiv.org/list/<cat>/recent` 重放原站 HTML，响应为 gzip 时使用 `curl --compressed`。当日真实栏题为 `Wed, 4 Oct 2023`；日期索引中的 skip 不是恢复的材料身份，不把上一天、下一天的标题混入本窗。

| 分类 | 回放捕获与停止点 |
| --- | --- |
| cs.CL | [20231009144220](https://web.archive.org/web/20231009144220id_/https://arxiv.org/list/cs.CL/recent)：10-04 skip 126、10-03 skip 199（导航相差 73）；自身正文截止 10-09 首 25 / 32。对应 `pastweek?skip=126&show=25` 与 `show=73` 可用性查询为空；`recent?show=2000` 的最近捕获是 2026，非同周。 |
| cs.AI | [20231010010948](https://web.archive.org/web/20231010010948id_/https://arxiv.org/list/cs.AI/recent)：首次 HTTP 200，10-04 skip 229、10-03 skip 368；正文截止页面自标 10-09 首 25 / 62，后一次回放 TLS 失败。 |
| cs.LG | [20231009053548](https://web.archive.org/web/20231009053548id_/https://arxiv.org/list/cs.LG/recent)：10-04 skip 440、10-03 skip 609；正文仅 10-09 首 25 / 119。 |
| cs.CV | [20231007141510](https://web.archive.org/web/20231007141510id_/https://arxiv.org/list/cs.CV/recent)：首次 HTTP 200，10-04 skip 148、10-03 skip 227；正文仅 10-06 首 25 / 73，后一次回放 TLS 失败。 |
| cs.DC | [20231007141916](https://web.archive.org/web/20231007141916id_/https://arxiv.org/list/cs.DC/recent)：10-04 `item21–25` 读到首 5 / 14；ID 为 `2310.02183, .02065, .01976, .01914, .01882`。 |
| cs.AR | [20231007142207](https://web.archive.org/web/20231007142207id_/https://arxiv.org/list/cs.AR/recent)：10-04 `item5–8` 全段，New `2310.02045, .01893`，Cross `2310.01630, .01431`。 |
| cs.RO | [20231007143132](https://web.archive.org/web/20231007143132id_/https://arxiv.org/list/cs.RO/recent)：10-04 skip 61、10-03 skip 101；页面正文截止 10-06 首 25 / 29。 |
| cs.OS | [20231007142909](https://web.archive.org/web/20231007142909id_/https://arxiv.org/list/cs.OS/recent)：本回放读到 10-05 后下一栏 10-03，没有 10-04 New/Cross 条目。不能从 recent 断言无 Replacement。 |
| cs.MA | [20231007142611](https://web.archive.org/web/20231007142611id_/https://arxiv.org/list/cs.MA/recent)：10-04 `item15–23` 全段，首三条 New `2310.01945, .01682, .01439`；六条 Cross `2310.02170, .02168, .02124, .02121, .01866, .01614`。其中 .01439 有文字重合提示，后续只核受影响的在范围条目，不借其他条目推论。 |
| cs.PL, cs.PF, cs.IR | 可用性 API 分别返回 [20231007143057](https://web.archive.org/web/20231007143057id_/https://arxiv.org/list/cs.PL/recent)、[20231007143022](https://web.archive.org/web/20231007143022id_/https://arxiv.org/list/cs.PF/recent)、[20231007142318](https://web.archive.org/web/20231007142318id_/https://arxiv.org/list/cs.IR/recent)，本次原件回放 TLS 失败，未取得正文。 |

新 ID 查漏：[DataCite 单页查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2310.%2A%20AND%20registered%3A%5B2023-10-03T16%3A00%3A00Z%20TO%202023-10-04T15%3A59%3A59Z%5D&page%5Bsize%5D=1000&fields%5Bdois%5D=titles%2Csubjects%2Cdates%2Cregistered%2Cstate)，正对北京时间一天的登记时段；`meta.total=850`，实际单页 850 条 `findable`，ID 下沿 `2310.01416` 上沿 `2310.02265`，登记均集中 10-04 01:17:45Z～01:38:00Z。登记簇只作发现，不代替公告，更不覆盖 Replacement。按上表 12 类 `subjectScheme=arXiv` 取标题中的 language/foundation model、Transformer、ICL/prompting、self-supervised、multimodal/vision-language、diffusion/generative、embodied/world model、GPU/accelerator、parallel/distributed training/inference、cache/quantization、MoE、scaling/forgetting 等词族作主题初探，搜索词不决定入选。还需对系统、Agent、生成与表示专题及非典型命名做有界补检。已点读下一批七个 v1 完整题摘，以下是具名恢复切片，未作二批准入结论。

| 题摘线索 | Submitted / Updated / registered 原值（均 UTC） | 定点续跑 |
| --- | --- | --- |
| [2310.01558v1](https://arxiv.org/abs/2310.01558v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01558) | 10-02 18:52:35 / 10-04 00:03:44 / 10-04 01:21:10.000 | RAG 无关证据混入与 NLI 过滤误删，对比把相关/无关混合写入训练；组合日期为 10-04。 |
| [2310.01801v1](https://arxiv.org/abs/2310.01801v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01801) | 10-03 05:17:08 / 10-04 00:16:22 / 10-04 01:26:55.000 | FastGen 按 attention head profile 自适应淘汰 KV，待区分 v1 论文与后来实现、质量/内存/效率对照；组合日期为 10-04。 |
| [2310.01889v1](https://arxiv.org/abs/2310.01889v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01889) | 10-03 08:44:50 / 10-04 00:20:12 / 10-04 01:29:00.000 | Ring Attention v1 分块与环形 K/V 阶段重叠；组合日期为 10-04。Ch22 已有该机制的正文和原论文引用，证据审阅后核成本边界而非直接写书。 |
| [2310.02226v1](https://arxiv.org/abs/2310.02226v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.02226) | 10-03 17:32:41 / 10-04 00:35:37 / 10-04 01:37:04.000 | Pause Tokens 区分预训练、微调及只在推理追加 token；组合日期为 10-04。后续 v2 不替 v1。 |
| [2310.02255v1](https://arxiv.org/abs/2310.02255v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.02255) | 10-03 17:57:24 / 10-04 00:36:51 / 10-04 01:37:46.000 | MathVista 有 OCR/描述不能解释的视觉切片线索；组合日期为 10-04，仍须定点核项目页早稿、v1 是否已做对照。 |
| [2310.01427v1](https://arxiv.org/abs/2310.01427v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01427) | 09-28 05:19:06 / 10-04 00:00:14 / 10-04 01:17:59.000 | 用注意力排序缓解位置近因偏差。最早槽比 10-04 早，区间跨日；不能借 Updated 或相邻流水定窗，需同日公告实际含 ID 或同版带日期原件。 |
| [2310.01432v1](https://arxiv.org/abs/2310.01432v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01432) | 09-29 14:38:58 / 10-04 00:00:19 / 10-04 01:18:07.000 | PORTIA 跨段对齐再合并比较，值得区分偏好一致与人审有效性。最早槽更早，区间跨日；所缺日期原件同上。 |

本表七条 DOI 均为 `arxiv.content / findable`。前五条共同最早界为 10-04 00:00Z，最晚为对应登记，均完整落在北京时间 10-04；这不免除具体早稿核验。最后两条保留具名可继续恢复，不记入已确认候选。New/Cross 与 Replacement 分开；已归属旧家族只有本窗实质变更才可单独审阅，不能借月表替代历史变更原件。

## 机构首批样本

- [Anthropic Societal Impacts](https://www.anthropic.com/research/team/societal-impacts) 在 06-29 与 10-17 之间列出本窗 [Challenges in evaluating AI systems](https://www.anthropic.com/research/evaluating-ai-systems)，原页标示 Published Oct 4, 2023，页末作者引用标日相同，使用官方日期。引言、BBQ 与 HELM 技术说明足以提出拟准入：偏差聚合分数及标准化模板的验收须分别控制是否真正作答和输入格式，不纳入红队操作内容。原机构自述，不保证可复现量化效果。
- 代表性排除：[OpenAI Cookbook 的 W&B 集成说明](https://developers.openai.com/cookbook/examples/third_party/gpt_finetuning_with_wandb)，原页标 10-04。核心是把既有 fine-tuning 运行、模型及数据同步到可视化面板；没有改变训练目标、检查点语义或实验等价判断的新增机制/对照，且目前标记为 archived，不能当独立 OpenAI 新研究。
- [同日 OpenAI 厂商状态页](https://status.openai.com/incidents/01JMYB67AKAF2PYHR1EFARNZ7D) 是产品事件而非本日报研究材料；只披露分阶段处置与恢复，未披露可转用的根因、系统纠错、接口或机制差额，不因暂时服务抖动入选。
- Google 日源定点补检：[Assistant with Bard](https://blog.google/products-and-platforms/products/assistant/google-assistant-bard-generative-ai/) 官方标 10-04、只披露产品入口和拟支持交互，未披露跨应用权限、执行或可比评测机制，不作候选；[球面 CNN](https://research.google/blog/scalable-spherical-cnns-for-scientific-applications/) 同日，原文目标是球面科学数据的旋转等变/样本效率，目前未见直接大模型训练、多模态基础模型或系统主线增量，按范围排除。

本文件尚不代表机构或 arXiv 的全日覆盖。下一步是确认七条之后受影响的主题与必要日期原件、从已有回放中查 New/Cross 并以有界历史原件补重点 Replacement、完成机构日源日期边界、提交后批独立准入。不要逐条重筛登记簇。
