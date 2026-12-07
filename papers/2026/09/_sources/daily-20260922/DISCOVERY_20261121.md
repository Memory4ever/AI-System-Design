# 2026-09-22 Daily：增量查漏初始发现

仅补 09-21 北京自然日；原滚动窗、候选、评分、链接和有效证据保留。

- [09-21 官方 arXiv Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-21) New/Cross/Replacement 原始分组：CL 65/22/51、LG 83/67/88、AI 49/76/89、CV 74/24/43、DC 11/6/6、RO 99/15/51、AR 4/2/8、PL 1/0/6、OS 0/0/0、PF 3/3/1、IR 5/3/9、MA 4/3/3；这是定位面，不是候选分母。
- 题摘优先定位 [NemotronLabs `2609.21967`](https://arxiv.org/abs/2609.21967) 的并行交互与 tool orchestration 是否真有新控制契约、[SpecQuant `2609.21704`](https://arxiv.org/abs/2609.21704) 多父路径是否有独立状态机制；[ `2609.21448`](https://arxiv.org/abs/2609.21448) 仅在存在明确分阶段控制增量时保留。均须查首公开、撤回与原家族；不要按命中扩大。
- [OpenAI RSS](https://openai.com/news/rss.xml) 目标日 5 项涉及政策、客户与培训，尚未发现模型或工程机制；[DeepMind RSS](https://deepmind.google/blog/rss.xml) 和 [Google Research RSS](https://research.google/blog/rss/) 无目标日命中。
- [Qwen Code npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 披露 `0.24.2-nightly.20260920.eceaede18e`（北京时间 06:05:37）和 `0.24.3`（22:36:03）；[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)无目标日命中。查最早公开原件而非仅看 npm 时刻。
- [夜版 GitHub](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.2-nightly.20260920.eceaede18e) UTC 09-20 21:55:24（北京 09-21 05:55:24）、[正式版 GitHub](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.3) UTC 09-21 14:17:28（北京 22:17:28），均先于同版 npm，只定位版本真实差额。
- 其他日频仍按本日实际覆盖；不扫每周源。混元动态 Research 保留外部限制，不复访或换入口。

## 补窗实际核验与停点

2026-11-21 23:08–23:10（北京时间）执行。仅 09-21 BJT 自然日；原滚动窗及 60 行见[补查前原报告](baseline-before-supplement-20261121.md)。复用原机构入口能够支持的日期/停止点，未当作本轮重新全站检查；未触碰混元、每周源或其他日报。原始快照的相对链接以原报告目录为基准。

- **arXiv**：复取 `https://arxiv.org/catchup?subject=cs.<分类>&date=2026-09-21`，十二类 New/Cross/Replacement `showing n of n` 计数与上列一致；PL 无 Cross 段、OS 页面明示当日无更新。按正文贡献线索定点读 `21448v1`（世界模型动作/状态输入边界）、`21967v1`（语音工具独立状态）、`21704v1`（量化与投机验证是否有新机制），检视当前官方事件页的撤回/修订信号；跨分类 `21967` 只核一次。具名历史缺口另在十二类定位 `12748`，只在 MA Replacement 命中。Mon21 标签与公告时区使用[已有官方 ID 集合和钟表对齐](arxiv-recovery-20260927.md#1-公告标签对齐先证明后纠偏)，对应 09-21 北京日；不是提交日。没有把宽目录条目计为新增候选或逐项深审分母。
- **OpenAI**：官方 News RSS 共 1421 个带 `pubDate` 的条目，整体 BJT 时间跨度 2015-12-11～2026-11-20；解析字段而非网站标题日期，目标日五项：V7 08:00、Academy 15:00、标准 18:00、Higgsfield 与数学顾问各 20:00。后三类已按原正文/范围处理，学院为培训；V7 是原 09:00 起点前新补核项，第三方评估 09-22 08:00 只属原滚动窗。DeepMind 和 Google Research 官方 RSS 各 100 条，范围自 2025-12-16 与 2025-12-12 至 2026-11-19 与 2026-11-21，无目标日 `pubDate`；论文目录限制未变。
- **Qwen/Kimi**：直接解析官方 npm `time`，过滤 UTC `[09-20T16:00,09-21T16:00)`。Qwen 两项分别为 `2026-09-20T22:05:37.725Z`、`2026-09-21T14:36:03.483Z`；GitHub release 页 `<… datetime>` 为 `2026-09-20T21:55:24Z`、`2026-09-21T14:17:28Z`，均早于对应分发。夜版只含 [PR #12338](https://github.com/QwenLM/qwen-code/pull/12338)，PR 时间元素是 `2026-09-20T10:16:16Z`，早于补窗；GitHub API 此次请求 403，不影响公开页面时间证据。Kimi Code npm 的目标日无项，前后为 `2.0.2` 09-19T12:16:26.024Z 与 `2.1.0` 09-23T12:39:56.279Z；原 Kimi CLI 1.51.0 是另一事件（09-22 BJT），不移动。

### 首批及具名边界处置

| 事件 | 决策及依据 |
| --- | --- |
| [RMI `2609.21448v1`](https://arxiv.org/html/2609.21448v1) | cs.RO New 归 09-21 BJT；跨日只核对应身份，原相邻日报旧题录命中但没有同家族候选。正向校准后以 `2+1+2=5` 标准审阅：不是固液任务或常规抬升 gate 本身入选，而是 Table II/IV 同一运行条件分层显示动作收益与完整状态收益同时不稳定。§IV–VI、S4 的具体对照及限制见[日报证据](../../22/README.md#4-证据与知识整合)；已有 Ch25 具体覆盖，无 Books 修改。 |
| [NemotronLabs VoiceChat `2609.21967v1`](https://arxiv.org/html/2609.21967v1) | §2.2、§6、Appendix B 核专用函数流及工具执行阶段：语音仍可进入感知/转写路径，但该阶段不条件化生成，不能插话，不把并行通道或工具选择分数当端到端可打断能力。[NVIDIA 较早的固定版 card](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B/blob/fb0f94eaf4d03ddc430f39565229393fa1b50c26/README.md) 的 Description、Release Date 和 Known Limitations 已披露同一独立流、等待应答和不可打断；不按论文新挂出重计模型机制，不把不同工具评价的分数拼成新结论。 |
| [SpecQuant `2609.21704v1`](https://arxiv.org/html/2609.21704v1) | 稿首直接标明 [IEEE 正式 DOI](https://doi.org/10.1109/ICPC2T68221.2026.11646348)；[Crossref 原字段](https://api.crossref.org/works/10.1109/ICPC2T68221.2026.11646348) `published-print=[[2026,3]]`，`created=2026-08-19T19:07:38Z` 只作登记线索；三种精度、复杂度路由与量化 draft/父路径验证是同题已发表机制，未见本次新增状态/验证保证。不补造三月日或把 September arXiv 当首发。 |
| [Qwen Code 夜版](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.2-nightly.20260920.eceaede18e)／[正式版](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.3) | 同源静态 AudioWorklet 取代弃用主线程采集 API，共用 PCM、epoch、背压和下游协议，保主线程回退；PR 披露 Chromium 局部技术验证，不代表真实通话或可感知改进，且核心说明早于补窗，关闭。正式版复用[旧必要证据](evidence-notes.md#qwen-code-v0243--候选前关闭)，不因 npm 分发重计。 |
| [OpenAI V7](https://openai.com/index/v7/) | 核实际正文：实体/图关系/引文与文档 RAG 回退是既有机制组合；客户自报换模型、成本及按难度查询结果没有可审的样本与评判协议，也没有能隔离具体机制的比较。关闭，不据此认定普遍收益。 |
| [The Mechanics of a Swarm `2609.12748v2`](https://arxiv.org/pdf/2609.12748v2) | [MA Mon21 Catchup](https://arxiv.org/catchup?subject=cs.MA&date=2026-09-21) Replacement 段 `showing 3 of 3`、条目 `(replaced)`、精确 `v2` 链、PDF 身份行及摘要/§5.7/§6：解决旧日期保留，不用 Fri18 submission 作公开日。PDF 内部修订叙述含稿件自己的版本称谓，公开事件以 arXiv 版本标签为准。具名重要纠错只影响传播因果解释；请求到交付/消费缺证，且不能识别效用。Ch84 `SF-2026-ARXIV-2609-12748` 既有书稿只采用层级区分；无撤稿、无新家族、无 Books 修改。 |

非作者 root 确认上述拟准入、负项与定点日期纠错口径；完整补窗终审留待日报 §6。原滚动窗未变的证据与复核可复用，不用 V3 机械检查替语义终审。
