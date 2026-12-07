# W02 · 原窗口边界与补查原件

11-22 本轮只处理 01-04～01-10 BJT。精确旧稿 `[2040758]` 的 5 条和原结论保留，不把旧日期或原稿的归属联动当本轮证据；本表只记实际复核范围及差额。

下方两个表保留 14:4x～14:5x 的采集与交接停点；涉及“待查”的最终区分见[续核处置与恢复条件](#续核处置与恢复条件)，不作为当前未完成队列。

| 旧档身份 | 原日期及可再现的当前边界 |
| --- | --- |
| [NVIDIA CES 资产组合发布](https://blogs.nvidia.com/blog/open-models-data-tools-accelerate-ai/) | 旧档 01-05；有效证据仅组合发布事实，不重新看成一个新模型证据，也不按子制品数量重新计分。 |
| [kNN-MoE](https://arxiv.org/abs/2601.02144v1) | 旧档 01-05；[01-07 Daily §3](../../../01/07/README.md#3-候选与判断) 的同一身份证据把 v1 实际 BJT 公开边界限于 01-06。两处原日期均保留，周级不重列和评分。 |
| [Crystal-KV](https://arxiv.org/abs/2601.16986v1) | 旧档 01-05；Submitted `2026-01-05T07:42:58Z`；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2601.16986) 的 `arxiv.content` 登记 `registered=2026-01-27T03:39:25Z`、`state=findable`、Available 仅月。按官方历史公告允许最早 Jan06 BJT，区间仍跨至 Jan27，不能以 v1 Updated 或旧日期认定当前周；仅在同正文的具名日公告或作者当时日期出现后重开。 |
| [MoEBlaze](https://arxiv.org/abs/2601.05296v1) | 旧档 01-08；[01-10 Daily §5](../../../01/10/README.md#5-缺口与下一步) 已核边界 Jan09～Jan12，仍跨本周周末。[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2601.05296) 同一 v1 登记为 `2026-01-12T02:17:59Z`；不是公告时刻。旧证保留，不为本轮评分/采用，只待同身份官方具名公告或可定一日的作者公开证据。 |
| [AIConfigurator](https://arxiv.org/abs/2601.06288v1) | 旧档 01-09；Submitted `2026-01-09T20:03:57Z`（美东周五 15:03，晚于 14:00），官方规则最早下个周一 20:00 美东（北京时间 Jan13 09:00），[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2601.06288) `state=findable` 且正式登记 `2026-01-13T03:36:04Z`（北京时间 Jan13 11:36:04），同一 Jan13 BJT 界。这不是证明论文在全球最早出现的具体时刻，亦非工具项目首次发布的日期；不搬旧条目、不把当窗一次工具活动当新论文事件。 |

上表日期合取采用同一[官方公告规则](https://info.arxiv.org/help/availability.html)和[登记字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。01-06 恢复的两项身份复用[已核原始日期记录](../../_sources/W01_LEGACY_DELTA_20261122.md)，不重复索取数据，不写原日报。

## 已核周频入口与停止点

以下都是本轮实际返回的官方页面／字段；页面数据仅用于源列所标的查阅范围，不授任意历史入口无遗漏。机构版面混排时不假设有序；明确被停的源与外部限制分开。

| 源／入口 | 实际读到的日期、明确结论或续跑位置 |
| --- | --- |
| [Mistral News](https://mistral.ai/news/) | Jan21 技术文 → Dec17 2025（OCR 3），附近没有本窗具名研究，不读历史非技术卡。 |
| [Ai2 Papers](https://allenai.org/papers) / [Latest](https://allenai.org/research) | 官方 Papers 首屏只给年份；Latest 已到真实的 `Next ?o=9`。需沿官方日期分页至 1 月相邻切片；不由首屏推零。 |
| [BFL Research](https://bfl.ai/research) / [Blog](https://bfl.ai/blog) | Research 2026-03→2025-11，Blog 页内原日期字段 01-15→12-01；没有可见周内新技术发布。 |
| [World Labs](https://worldlabs.ai/blog) | Research/Insights 卡 01-21 World API→11-12 Marble；访谈栏 02-18 后已入旧年；只核实际卡。 |
| [SSI Updates](https://ssi.inc/updates) | 稀疏可见更新列表，2026 年夏季卡至 2025/2024；不将愿景转写成已发机制。 |
| [Reflection Blog](https://reflection.ai/blog) / [Newsroom](https://reflection.ai/newsroom) | Blog 工程候选的相邻日期是 2026-10-05→2025-08-09；Newsroom 可见切片至 2026 年中、含外链和运营新闻；尚未取得进一步 January 新闻切片，不外推全站零事件。 |
| [AMI Updates](https://amilabs.xyz/updates) | 官方可见启动卡 2026-03-10，晚于本窗；组织公开入口窗口内不适用，不推断个人研究。 |
| [TML Connectionism](https://thinkingmachines.ai/blog/) / [News](https://thinkingmachines.ai/news/) | Connectionism 邻接 2026-05→2025-10；News 的 2026-03→2025-12-12 越窗；两类入口分账。 |
| [Prime Blog](https://www.primeintellect.ai/blog) | 02-10 IR/RL 基建前后卡 → 01-01 RLM → 11-26，未将 01-01 报告再录进本窗。 |
| [Sakana Blog](https://sakana.ai/blog/) | 01-12 → 01-08 Core War → 01-05 AHC058 → 12-23 原报道。01-05 [英译原件](https://sakana.ai/ahc058/) 与其内双向互链的 12-23 日文同一比赛、同代理、同日志/制品，非独立机制。01-08 只查主题和公开事件，未完成非操作性准入判断；暂不将游戏对抗战术或实现作为证据。 |
| [Recursive Updates](https://recursive.com/updates) | 可见研究发布在 06-11，May 为机构公开节点；不读更晚无关正文。 |
| [Mind Lab Updates](https://www.mindlab.im/updates) | 01-24 Streaming Memory → 01-01 MinT → 12-21，01-28 Router Replay 已在窗后；现有 LoRA 不重记。 |
| [Sand.ai MAGI-1](https://github.com/SandAI-org/MAGI-1/releases?page=1) / [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases?page=1) | MAGI-1 页明确无 Releases；MagiAttention 10 项的最旧为 2025-11-19，早于本窗；未把普通提交当发布。 |
| [EverMind Blog](https://evermind.ai/blogs) / [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases?page=3) | 可见作者研究有 01-05 的 [EverOS 文章](https://evermind.ai/blogs/everos-sota-results-across-four-memory-benchmarks-and-what-it-means-for-llm-agents)，链接 exact `2601.02163v1`；团队 Blog/论文同家族。Releases 第 3 页 6 项明确止于 2026-06-06 v1.0.0；不据正式 release 判 Jan 论文或开发库存。 |
| [METR Research](https://metr.org/research/) / [Notes](https://metr.org/notes/) / [Updates](https://metr.org/blog/) | Research 01-22 → 2025-11-19 附近可见切片；Notes 可见日期至 01-22；Updates 02-17 → 2025-12-09。Notes 若有更早可读档仍需定点核截止，不拿 Research 代 Notes；没有读取无关领域材料。 |

## 发布日期与本轮仍待审材料

日期取官方 GitHub release section 中第一段 `relative-time`（`released this`）并转北京时间；不拿提交时间。2026-11-22 14:4x～14:5x BJT 实际取回下列有界列表和若干正件，原 HTTP 200 `.body/.headers` 可在 `/tmp/w02-research.V2qqht` 复对，后续也可按精确页重读公开字段。标“待”属于普通待办，不能据此收为最终证据。

| 源／入口 | 实际发布日期边界和结果 |
| --- | --- |
| [PyTorch](https://github.com/pytorch/pytorch/releases?page=1) | 10 项（2026-10-29→2025-10-16），本周无 release；相邻稳定版 Jan22、原 v2.9.x。 |
| [Megatron-LM](https://github.com/NVIDIA/Megatron-LM/releases?page=2) | 第 2 页止于 Jan08 的两项 Core v0.15.1 (`2026-01-07T18:23:32Z`) / v0.15.2 (`2026-01-08T15:42:04Z`)，[第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 第一个 Dec18。精确发布页为最低元数据或极少正文；只待该对版本的精确 changelog/邻接比较，不扩普通提交。 |
| [DeepSpeed](https://github.com/deepspeedai/DeepSpeed/releases?page=2) | 第 1／2 页各 10，窗内 v0.18.4（Jan08 `2026-01-07T22:58:26Z`）。只已完成具名 #7724 纠正，其他附近声明未审代码/训练性能，不将 release 所有 PR 当必做。 |
| [verl](https://github.com/verl-project/verl/releases?page=1) | 10 项从 Sep20 到 2025-06-07，唯一窗内 v0.7.0（Jan05 `2026-01-05T10:17:48Z`）；核心 L151–184 的 nested TensorDict dispatch、去 SPMD rollout、bucket/pipeline 权重同步是真变更线索，待按 v0.6.x 边界择一项深入，非逐 PR。 |
| [vLLM](https://github.com/vllm-project/vllm/releases?page=4) | 第 3 页 10 项结束 Jan25；第 4 页 10 项相邻 Jan20 v0.14.0→Dec19 2025 v0.13.0；仅本 release 入口无本窗事件。 |
| [SGLang](https://github.com/sgl-project/sglang/releases?page=3) | 第 2 页 10 项最早 Jan24；第 3 页首项 gateway-v0.3.1 Jan09 `2026-01-09T06:18:26Z`，下一 Jan01 v0.5.7；同 repo 不混 gateway 和 engine。待精确读 #15933/#16093 radix 配置／更新时间边界（发布微基准不单独准入）；非生产吞吐或安全结论。 |
| [Triton language](https://github.com/triton-lang/triton/releases?page=1) | 8 项全页，从 Oct28→2025-07-31；Jan22 v3.6.0 在窗口外，不混推理服务器。 |
| [FlashInfer](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0) / [PyPI 0.6.0](https://pypi.org/project/flashinfer-python/0.6.0/) | GitHub 发布 Jan08 `2026-01-08T02:50:35Z`，PyPI wheel `02:57:01.703355Z`，同周也不重算。精确发布 L149–166 的 AutoTuner LRU 捕获配置泄漏修复、seed/offset CUDA Graph 等是真候选线索；待择核心验证，待核 repo 夜构相邻页，不把包上传时刻当源码时间。 |
| [NCCL](https://github.com/NVIDIA/nccl/releases?page=2) | 第 2 页 8 项，跨 Apr23→2025-10-07，Jan 最近窗前 v2.29.2-1 Dec24；不把普通 tag 当 release。 |
| [Transformers](https://github.com/huggingface/transformers/releases?page=5) | 第 5 页 10 项最近边界 Jan13 后、Jan08 rc1 `10:15:16Z` / rc2 `10:33:33Z`；第 6 页最晚 Dec02。两个 RC 同家族；rc2 已明确 AutoTokenizer 优先 backend 的切换和模型权重加载变更。主 PR #42894 返回 429 后停止不绕行；只待用已读发布正文判能否收窄，仅有 release 声明不证明最终 tag 的完整支持。 |
| [KServe](https://github.com/kserve/kserve/releases?page=2) | 两页各 10，第二页 Apr30→2025-05-27，公开时段跨窗没有本窗 release；不读旧别名和 asset 日期。 |
| [Ray](https://github.com/ray-project/ray/releases?page=2) | 两页各 10，第二页 Apr23→2025-10-29，最近窗前 ray-2.53.0 为 Dec20；不读子仓和主支旧提交。 |
| [MCP Specification](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) | 9 项，2026-07-29→2024-11-06；无本窗 protocol release，不外推所有 SDK 或草案。 |

## 续核处置与恢复条件

2026-11-22 后续检查仅处理具名事件及三个目录邻接，不重扫日源、仓库或论文库存。以下发布日是已给出的 GitHub release 字段转换结果，与 PR 开发日期分开。未改动旧档或 Daily。最后一次写回前置证据检查 15:58 BJT。

| 对象 | 精确入口、停点与处置 |
| --- | --- |
| Ai2 | [Latest 第 6 页 `?o=45`](https://allenai.org/research?o=45) 的 46–54 条由 W01 具名原始记录复用并独立回核；沿官方 Next 的 9/18/27/36/45 偏移取日期，2026-01-21 HiRO-ACE 紧接 2025-12-15 Bolmo，跨本窗即停。[原过程](../../2026-W01/_sources/WEEKLY_CHECKS.md)。[Papers](https://allenai.org/papers) 为精选且只给年级，不能赋日期；等待当窗日级官方索引或具名全文与公开日期，不再扩大 Papers 库存。 |
| Reflection | [Blog](https://reflection.ai/blog) 相邻工程卡 2026-10-05→2025-08-09；[Newsroom](https://reflection.ai/newsroom) 原静态 HTML 及可读正文首屏 9 项，止 2026-05-18；页面原数据 `total:14, pageSize:9`、可见 Load more。实际未取得余 5 项（浏览器会话被停止，未点击、不另尝试）。两层分账，不把首屏假装跨窗；只接受可核官方 January 日期切片或具名原始发布。 |
| METR | [Notes](https://metr.org/notes/) 的 2026-01-22 后紧接 2025-10-06、08-22，再到页脚，无需较早正文。Research 01-22→11-19（2025）、Updates 02-17→12-09（2025）各自越窗。不从 Notes 代证正式 Research，也不采窗外内容。 |
| Sakana 非候选 2 项 | [01-05 AHC058 英译](https://sakana.ai/ahc058/) 与 12-23 日文同比赛、同代理和日志，按原作者双向互链去重。博客 [01-08 Core War](https://sakana.ai/blog/) 日期卡的非操作性主张限于在封闭模拟赛事里用 LLM 进行迭代的演示，未提供足够的通用大模型训练、系统或受控迁移证据；在范围层关闭，仅以官方日期卡和结果类别为据，不读策略、实现、可运行制品或复现。 |
| Megatron Core | [0.15.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.1) 和 [0.15.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.2) 的精确页只证同系列标记、发布身份和日期；0.15.2 锚 `45b404c`。读取 .0→.1、.1→.2 官方比较页未获有效返回；缺变更的官方 changelog 或可读精确比较及受影响路径，不以 .1/.2 猜机制、编造变更或用普通提交补版本。只在这两个版本的具名变更原件可取时重开。 |
| verl | [0.7.0](https://github.com/verl-project/verl/releases/tag/v0.7.0) 的 Model Engine 含 v0.7 使用 nested TensorDict 替代旧 padded DataProto 的对照；[官方发布文](https://verl.readthedocs.io/en/latest/blog/v0.7.html) 给 TrainingWorker 接口和传输理由。只作为 v0.7 已披露的接口，不从发布文 Last updated 字段推首次公开，也未声称 0.6.x 任一分支从未包含开发实现。权重同步、实验性 router replay、模型列表及 rollout server 默认未用于支持该项收益。 |
| SGLang | [gateway 0.3.1](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.1) 与 Jan01 engine 分开。[#15933](https://github.com/sgl-project/sglang/pull/15933) 的作者说明分别列出分配优化、返回匹配长度与 partial match 路由正确性纠正；[#16093](https://github.com/sgl-project/sglang/pull/16093) 的作者说明把叶节点 LRU 与去掉祖先更新相连。两者同一 release 家族；只采用具体路由元数据结论，不采微基准倍率、安全结论或部署再现。 |
| FlashInfer | [v0.6.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0) 的 Jan08 正式发布与 [PyPI v0.6.0](https://pypi.org/project/flashinfer-python/0.6.0/) 同家族；[#2140](https://github.com/flashinfer-ai/flashinfer/pull/2140) 在 2025-11-25 已合并，周内事件是该版本已纳入纠正，不称周内发明或首发修复。仅审 AutoTuner 配置泄漏解释和 [#2132](https://github.com/flashinfer-ai/flashinfer/pull/2132) RNG 参数接口边界；没有把相邻 nightly 视为已检、也不扫描 PR 全量历史。 |
| Transformers | [rc1](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc1) 明写 `from_pretrained` dtype 默认 `auto`、保存默认分片 50 GB、动态加载的 CPU offload 和部分量化/PEFT 修补。[rc2](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc2) 公布尽可能使用 `TokenizersBackend` 的选择和权重加载更新。两者同日同系列，是版本迁移事实；不能推出 tokenizer 语义兼容、任意模型/量化后端支持或最终 5.0 保证。主要 tokenizer 纠错的 #42894 已 429，不重试、不换路径；只有公开原件或正常限制明确解除才重开。版本默认与已公开范围不单列长期机制候选。 |

### 已具名的 arXiv 日期恢复

原 01-07 Daily [确切日期停点](../../../01/_sources/daily-20260107/supplement-20261007.md#日期核实停点与精确恢复材料)列出 9 个 exact v1。本周先复用 `01280`、`01500` 两个，之后 `/root` 按原身份定点取回下列五个官方 DOI，而不是重扫 Daily。五项均核同一 DOI 由 `arxiv.content` 登记、`state=findable`；依据[官方公告日程及发号规则](https://info.arxiv.org/help/availability.html)，各 v1 提交记录的最早界为 2026-01-06 01:00Z，下列最终登记是最晚界，两个端点及整个区间都在 2026-01-06 BJT。登记字段不是实际公开时刻，也不排除有证据的更早不同渠道。

| exact v1 / 同身份官方 DOI | earliest (UTC) | registered (UTC) |
| --- | --- | --- |
| [01624](https://arxiv.org/abs/2601.01624v1) / [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2601.01624) | 01-06 01:00:00 | 01-06 03:38:08 |
| [01299](https://arxiv.org/abs/2601.01299v1) / [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2601.01299) | 01-06 01:00:00 | 01-06 03:30:04 |
| [01584](https://arxiv.org/abs/2601.01584v1) / [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2601.01584) | 01-06 01:00:00 | 01-06 03:37:08 |
| [01712](https://arxiv.org/abs/2601.01712v1) / [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2601.01712) | 01-06 01:00:00 | 01-06 03:40:15 |
| [01046](https://arxiv.org/abs/2601.01046v1) / [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2601.01046) | 01-06 01:00:00 | 01-06 03:23:56 |

`06100`、`06103` 复算日期仍只到 01-06～01-13，跨周；另 [01-09 Daily 原停点](../../../01/09/README.md#5-缺口与下一步)的 `2601.04301v1` 是 01-08～01-09，皆在周窗但不足以填合同要求的单一公开自然日。三个 ID 只接收可定一日的公告、同正文作者发布或足够收窄现有边界的登记原件，单独定点恢复；不扩大到论文库。当前五个已消化日期的证据／范围判断是周级差额，不回写原 Daily 日期或冻结候选。

恢复日期不代表准入：[2601.01584v1](https://arxiv.org/abs/2601.01584v1) 的非操作性防御筛选仅核题摘所区分的构建者意图与外部影响、以及该证据为文本代理任务评分而非真实权限内/外动作。这个证据层不足以支持可采用的行为控制或安全保证，不计候选、不进 Books；未扩展到具体方法、参数或复现。

### 当前版本信号

- [`2601.01280v2`](https://arxiv.org/html/2601.01280v2)：v2 提交日 Jan07 UTC；独立轻检 stagewise 摘要与表 7 的核心对照，未见触及拟采用的表示／索引／检索分责，不计独立修订事件或改原日。
- [`2601.02163v2`](https://arxiv.org/html/2601.02163v2)：v2 提交日 Jan09 UTC；作者版本说明加图，篇幅和表数无额外删改信号；独立检查 §4 的固定骨干对照与 PersonaMem 局限在 v1 已有，本次命题未变化。01-05 只来自作者文章，不写作 arXiv 公告日。
- [`2601.01500v2`](https://arxiv.org/abs/2601.01500v2)：提交于 Feb18，非本周版本；本轮所述节点／die 的对照保持 exact v1。
- 作者审阅时 [`2601.01624`](https://arxiv.org/abs/2601.01624) 只列 v1（2026-01-04 18:04:23Z），[`2601.01712`](https://arxiv.org/abs/2601.01712) 只列 v1（2026-01-05 01:34:06Z）。此处记录官方版本栏以约束引用，不将提交/版本号当公告时间。
