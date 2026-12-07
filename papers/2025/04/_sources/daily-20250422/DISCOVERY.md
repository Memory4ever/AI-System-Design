# 2025-04-22 Daily：首批准入交接

作者 Harvey。唯一北京时间窗口 2025-04-21（UTC `[2025-04-20T16:00:00Z, 2025-04-21T16:00:00Z)`）。这是新的作者日期；从原件独立重建，不复用邻日的候选或判断。不使用 Catchup，不访问暂停的混元。

## 官方原榜及主题切片

- [04-21 01:59:56Z CS 官方原榜回放](https://web.archive.org/web/20250421015956id_/https://arxiv.org/list/cs/new) 从原始缓存 `/private/tmp/aisd-0421.wcS9Iw/monday-cs.html` 实读 1,705,280 B，SHA-256 `1b6af3cede17692f17522b117f93d830c8b24d7d86438770cdc7b27e7f866be4`，页头 `Showing new listings for Monday, 21 April 2025`；New 332、Cross 33、Replacement 208，合计 573 原始条目。北京 04-21 09:59:56 确认在窗内；其前 00:37:43Z 回放仍为 Friday 18。只以公告定归属，不拿提交时间替代。
- 先对 New/Cross 检索数据配比、训练执行、RL/蒸馏、评价与反证、推理/缓存、生成多模态及 Agent，不把宽榜逐项变成审阅队列。[04-21 14:41:02Z](https://web.archive.org/web/20250421144102id_/https://arxiv.org/list/cs/new) 是目标窗后段不同 digest，实取 1,705,088 B，SHA-256 `06a88a2b9da83702e70d20ba35b5cc04d0c4a23a39a7d440b1184552d17067f4`，仍为 Monday 21；573 个条目的序号、ID、版本链接和规范化正文均与第一份一致，差异不计新材料。[04-22 02:48:12Z 实档](https://web.archive.org/web/20250422024812id_/https://arxiv.org/list/cs/new) 已是 Tuesday 22，4,144,225 B、SHA-256 `7386d5cf4cbe042305aa1131db51250e2a91ad361fbb66646f4add9d63cd0a84`，不读成当窗公告。另定点检重要 Replacement，不全量重读既有材料。

## 六项首批拟入选

| 定位与精确原件 | 准入校准的具体命题 |
| --- | --- |
| [#33](https://web.archive.org/web/20250421015956id_/https://arxiv.org/list/cs/new#item33) [DIDS v1](https://arxiv.org/html/2504.13227v1) | 分域不止按来源：按代理梯度形成域并用 Fisher 对输出扰动估计域配比，需核代理有效性、分域成本与比较条件。 |
| [#39](https://web.archive.org/web/20250421015956id_/https://arxiv.org/list/cs/new#item39) [NNTile v1](https://arxiv.org/html/2504.13236v1) | 由 StarPU 为 tile 任务决定 CPU/GPU 放置及数据调度；区分单机容量可行性、快慢与跨节点结论。 |
| [#252](https://web.archive.org/web/20250421015956id_/https://arxiv.org/list/cs/new#item252) [UQ 长度偏差反证 v1](https://arxiv.org/html/2504.13677v1) | 把正确性判定器的长度误差和不确定性打分自己的长度依赖拆开；按同任务反侧核，不把 LLM judge 当真值。 |
| [#322](https://web.archive.org/web/20250421015956id_/https://arxiv.org/list/cs/new#item322) [PODS v1](https://arxiv.org/html/2504.13818v1) | 产生较多 rollout 后只选奖励方差更高的子集进更新，是改变更新人口与成本，不省掉已生成 rollout。 |
| [#331](https://web.archive.org/web/20250421015956id_/https://arxiv.org/list/cs/new#item331) [Does Reinforcement Learning Really Incentivize Reasoning Capacity… v1](https://arxiv.org/html/2504.13837v1) | 以多次采样的 pass@k 反证单次命中率不能代替在有限预算下的解题覆盖，不从有限样本推出 RL 永远不获得新能力。 |
| [Anthropic Values in the Wild](https://www.anthropic.com/research/values-wild) 与[公告资产同期预印回放](https://web.archive.org/web/20250421162648id_/https://assets.anthropic.com/m/18d20cca3cde3503/original/Values-in-the-Wild-Paper.pdf) | 官方卡名与正文同一份工作；Research 历史实档的 `publishedOn=2025-04-21T11:50:00.000Z` 即北京 19:50（当前正文日级序列化同为 04-21）。审核自然对话中提取、聚类并验证规范判断的测量方法；当前直链已换 COLM 版，作者证据使用早期预印。 |

五个 arXiv HTML 与 Anthropic PDF 实取原件临时目录 `/private/tmp/aisd-0422.cwBf03/`。送非作者先核身份、窗口、以上准入问题，不是正式证据或整日签收。

## 代表排除及后续切片

- [#32 扩散图像编辑综述](https://arxiv.org/abs/2504.13226v1) 按任务、方法、数据集和指标归类；实际题摘没有新机制或具名推翻既有评价，记为普通排除。
- #15 `2504.13203` 是具名安全边界：标题和摘要即涉及可用于构造/适应攻防绕过的研究，不复述或转写其攻击流程，不采用为技术正面证据。仅记录这类范围限制，不因拒绝操作性内容推断有效性。
- [Google Research 04-21 量子模拟](https://research.google/blog/a-new-hybrid-platform-for-quantum-simulation-of-magnetism/) 对应科学物理模拟，不属于本轮 AI systems 主线，不沿着量子论文目录扩大；[Anthropic News 的另一篇风险文章](https://www.anthropic.com/news/our-approach-to-understanding-and-addressing-ai-harms) 在 04-22 新闻回放以同一 `our-approach-to-understanding-and-addressing-ai-harms` slug 给 `publishedOn=2025-04-21T18:46:00.000Z`，即北京 04-22 02:46，不与 Values 合并，不对其另日归属作改动。
- 第二批送审为 [#83 Cost-of-Pass](https://arxiv.org/html/2504.13359v1)、[#88 ThoughtTerminator](https://arxiv.org/html/2504.13367v1)、[#146 SURE](https://arxiv.org/html/2504.13465v1)；[#217](https://arxiv.org/html/2504.13603v1) 与 [#326](https://arxiv.org/html/2504.13825v1) 已实读必要内容后关闭。[作者证据](EVIDENCE.md) 保存可复核的对照与归因，不以分数代替准入。后续为其余主题和具名 Replacement，不搬宽榜作为队列。

## 重要修订第一批

按基础模型／多模态、评估、编排、缓存与数据口径比对 Replacement 定点；只将影响结论者送审。[#400 ICL v3、#441 ShadowKV v2、#545 SkyReels-V2 v2 的逐版证据](EVIDENCE.md#具名重要修订原榜-400441545) 已落盘拟分别作为重要修订，不重复首发打分；#517 Mirage 文字与表同、#523 MCP 只加案例/附录而不改变对照，作为具名关闭。#545 邻后 Tuesday 的再次出现不能覆盖 Monday 的实际版次。未全量扫 replacement。

## 本批作者处置

- #176 CoT-RAG、#207 RAG Without the Lag、#237 UDP 均实读必要证据入选，系统与评价边界、成本和 Books 处置见[第三批证据](EVIDENCE.md#第三批新材料)。
- [#324 GPU TRMM/TRSM](https://arxiv.org/html/2504.13821v1) 精确 v1 完整题摘显示是通用三角线代、用已有递归切块借 GEMM，未给本项目模型/训练/推理 consumer 或新的模型 kernel 约束，作系统范围排除，不从厂商库对照推本项目加速。
- #405 Comparative Trap v4、#515 Judging Bias v2 差分有新增反侧和对照，按重要修订；#478 A-MEM v5 所核正文和量化表不变，关闭。三项均有[固定原件与差额](EVIDENCE.md#具名修订第二批)。

## 作者送审分组与停点

以下是作者交接，不是独立回执。12 新与 5 个版本事件已有必要原文、证据、Books 理由及[实际日报 §3–4](../../22/README.md#3-候选与判断)。只送仍未签的 10 项标准新材料与 5 项重要修订，不重开已签的 #252 UQ、#331 RLVR 或 Ch66 UQ POST。各组可独立签收；之后由作者按实际回执定点投影，不以分项意见或 V3 替整日终验。

| 交接 | 具名材料 | 审阅范围与投影 |
| --- | --- | --- |
| A：首批余 4 | #33 DIDS、#39 NNTile、#322 PODS、Anthropic Values in the Wild | [EVIDENCE 首批](EVIDENCE.md#dids-v1)四项的精确对照、规模/成本边界、仅报告理由；Values 单核 Research 卡 UTC 时标、最早恢复的近窗预印与现 COLM 版的区隔。 |
| B：第二批 3 | #83 Cost-of-Pass、#88 ThoughtTerminator、#146 SURE | [EVIDENCE 第二批](EVIDENCE.md#cost-of-pass-v1)只读必要方法和原表：事后 oracle、硬终止的质量反侧、相关性非校准；核 §3/4 仅报告投影。 |
| C：第三批 3 | #176 CoT-RAG、#207 RAG Without the Lag、#237 UDP | [EVIDENCE 第三批](EVIDENCE.md#第三批新材料)：决策树与伪程序、开发期重索引分母、模拟用户及额外轮数；不转写操控方案或生产保证。 |
| R1：修订 3 | #400 ICL v3、#441 ShadowKV v2、#545 SkyReels-V2 v2 | [第一组版本差分](EVIDENCE.md#具名重要修订原榜-400441545)，仅核新增对照、decode K 复用与标注身份，不重评旧机制。#545 早档没有 HTML 版本键；用实际早榜、官方提交序列、Tuesday 后档分开 v2/v3。 |
| R2：修订 2 | #405 Comparative Trap v4、#515 Judging Bias v2 | [第二组版本差分](EVIDENCE.md#具名修订第二批)，对照新增人群、评委方式、扰动基线和反侧，只作评测有效性分析，不整理可执行诱导或绕过操作。 |
| S：来源与排除 | #15（只核安全边界）、#217 具名反侧、#517／#523／#478 的关闭差分；按理由抽 #32／#326 综述、#324 系统范围、Google Research 量子模拟，兼核 Anthropic News 窗外 | 用本页具名位置和 [SOURCES](SOURCES.md)实际查询、停止、日期与定点复开；可抽样校核其余明确排除，不把本榜 573 条当逐篇待办。未另要求恢复已停混元或重跑失败端点。 |

可直接复核的本机原件：早榜 `/private/tmp/aisd-0421.wcS9Iw/monday-cs.html`，同目录的 `anthropic-research-after.html`、`anthropic-news-after.html`、`openai-index.html`；其余主要在 `/private/tmp/aisd-0422.cwBf03/`，含 `cs-second.html`、`cs-next.html`、`sky-abs.html`、`values-preprint.pdf`。新 arXiv 原件名是 `13227.html`、`13236.html`、`13818.html`、`13359.html`、`13367.html`、`13465.html`、`2504.13534v1.html`、`2504.13587v1.html`、`2504.13643v1.html`；修订按完整 ID 与版次命名，源链接见 EVIDENCE。源窗固定为北京 04-21，不使用缓存取得时间作材料发布日。

作者侧没有待审阅候选或待写 Books；外部目录限制并不阻塞上述证据组交审，余下是非作者分项、来源及整日验收，以及按实际回执必要的同步。本页不改候选原归属，不动共享书稿或 State。
