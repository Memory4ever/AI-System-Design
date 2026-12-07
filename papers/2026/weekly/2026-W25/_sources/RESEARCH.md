# W25 来源与复用依据

2026-11-22 检查。周窗为北京时间 2026-06-14～06-20；GitHub 日期对照从 06-13 16:00 UTC（含）到 06-20 16:00 UTC（不含）。限项目主题、当期发布和必要精确版本；不处理七日 Daily 的新发现扫描，也未更改任何 Daily。可复查入口和覆盖边界见[正文 §2](../README.md#2-来源覆盖)。

## 冻结原件

原 ISO 窗 **2026-06-15～06-21** 的原报告未迁动：commit `20407589620098ebaf209b5737a0510084907a63`，原路径 `papers/2026/weekly/2026-W25/README.md`，Git blob `81a37cee266e97e24411c944f6dd5026f6d489a6`。原件 `wc -l` 为 **967 行**，Candidate Scoring **35 行**，SHA-256 `4de5f382bae3057925434072a510b18977a978186f9999d50c78df4cc7a935cc`。`git cat-file -p 81a37cee266e97e24411c944f6dd5026f6d489a6` 可取得原字节（含原日期、六维分、证据、书稿处置、旧受阻与追加线索）。旧 35 行不是本轮 V3 新增分母；不拿 legacy Gate 证明本轮来源或语义验收。

旧报告由下周展示页倒查的条目不因展示日期进入本轮自然窗；已验日记录中的 TokenPilot、Looped World Models、Zone of Proximal Policy Optimization、JetFlow、GateMem 等同身份不另给分。旧档的 06-21 留原位置。旧记录中 AI for Science 与双用途生物内容只做不可变历史封存，不打开相关原件、转述内容或改变暂缓范围。

## 七个自然日

范围来自七份已验 Daily 顶部“补充窗口”，其旧小时窗另保。正面证据只引复用层，各日报 §5、§6 仍分别是终态保留与独立复核权威。以下列出定位锚，不改各具名日期保留项、冲突及重开条件。

| 自然日 | 日级原件与具名停点 |
| --- | --- |
| 06-14 | [06-15 Daily](../../../06/15/README.md)、[§5](../../../06/15/README.md#5-缺口与下一步)：Google Publications、Meta Research、Moonshot 具名目录；旧冻结 14000/14130/14249 的合法 06-15 日界另见原段，不将旧日期搬入此次补窗。 |
| 06-15 | [06-16 Daily](../../../06/16/README.md)、[§5](../../../06/16/README.md#5-缺口与下一步)：三目录；13 个跨日身份见[日级原件](../../../06/_sources/daily-20260616/SUP_SOURCE_CHECK_20261026.md)，14533/14269/13872 的证明、分母或适用性争议分别定点重开。 |
| 06-16 | [06-17 Daily](../../../06/17/README.md)、[§5](../../../06/17/README.md#5-缺口与下一步)：三目录，14782、14747、14831、14752、14721、14723 日期身份，及 14883/14997/16541/16883/15897 中心争议。 |
| 06-17 | [06-18 Daily](../../../06/18/README.md)、[§5](../../../06/18/README.md#5-缺口与下一步)：三目录，17057/17118/17120 跨窗，17296/17524/17536/17649 中心争议及其它命题分别隔离。旧 17682 正文和状态已在本日报恢复；Fetch 的旧小时窗时刻未知不取消北京 06-18 自然日的官方日期。 |
| 06-18 | [06-19 Daily](../../../06/19/README.md)、[§5](../../../06/19/README.md#5-缺口与下一步)：18273/18286/18307/18304/18323 公告界跨日，19268 几何主张争议；Google Agent 安全稿的官方 RSS 与可见发布日期有具体冲突，需同身份首发原件，不因两个日期都在 W25 就任选。18558 在此只保早稿纠正、撤用与[原证](../../../06/_sources/daily-20260619/SUPPLEMENT_20261029.md#18558v1-molmomotion--第一必要与完整稿)，06-17 作者稿支持本周口径。 |
| 06-19 | [06-20 Daily](../../../06/20/README.md)、[§5](../../../06/20/README.md#5-缺口与下一步)：三目录，30 个具名日期身份、17 项中心争议，分别沿用该日报可复查原界/原证；不连带否定独立成立机制，也不重启 06-23。 |
| 06-20 | [06-21 Daily](../../../06/21/README.md)、[§5](../../../06/21/README.md#5-缺口与下一步)：三目录及 MiniMax Agent 历史段；Seed 有限五 topic 已恢复。06-23 联合公告/安全修订与 Kairos 06-22 仓库是窗外线索，不因旧报告延到 06-21 扩入。 |

## 精确版本与日期

把发行各卡的 `released this` 中所属 `relative-time` 的 UTC 值转成北京时间；只用包／commit 元数据回答各自的问题。周频目录检查以当前读到的官方列表、同台工作的授权原始响应和实际邻段为证据，不沿用别周的语义结论。对关键发行读了独立 tag 原页面；必要增量随表定点核证，而非号段 / 标签全扫描。

| 事件或字段 | 日期、原件与边界 |
| --- | --- |
| [KServe v0.19.0](https://github.com/kserve/kserve/releases/tag/v0.19.0) | `2026-06-14T03:09:11Z` → 北京 06-14。同一事件见先前冻档不等当前两个窗均入选。计划 [#5430](https://github.com/kserve/kserve/issues/5430) 或稳定支持表不替 release 证据。 |
| [vLLM v0.23.0](https://github.com/vllm-project/vllm/releases/tag/v0.23.0) | `2026-06-15T05:27:20Z` → 北京 06-15。旧档同事件；只点读 Highlights 中 MRv2、对象存储次层、HMA、per-request hook，以及 release 所声明的 Transformers 同期支持边界；不逐个审查 408 个提交。 |
| [EverOS v1.0.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.0.1) | `2026-06-16T13:50:05Z` → 北京 06-16。只核 Security 的防御检查与 writer 边界；同 tag 文档与 roadmap 没改变技术机制，v1.0.0 不重审。 |
| Transformers [v5.10.3](https://github.com/huggingface/transformers/releases/tag/v5.10.3)／[v5.12.1](https://github.com/huggingface/transformers/releases/tag/v5.12.1) | `2026-06-15T17:29:39Z`、`17:29:59Z` → 均北京 06-16。官方 [PyPI 5.10.4](https://pypi.org/pypi/transformers/5.10.4/json) wheel `2026-06-15T17:28:26.210334Z`，sdist `17:28:29.306137Z`；5.10.3 tag 名不等可安装包号。无 v5.10.4 独立公开 release 卡；不把包事件复制成分。 |
| [DeepSpeed v0.19.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.2) | `2026-06-16T20:52:17Z` → 北京 06-17。[tag 文档](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.2/docs/code-docs/source/training.rst) 的 Coalesced Gradient Reduction 和 [#7992](https://github.com/deepspeedai/DeepSpeed/pull/7992) 只限定该版本的支持路径和作者小样本；不把 PR 合入、rc 或 pip 打包时刻互换。 |
| [MolmoMotion](https://allenai.org/blog/molmo-motion) | Ai2 当期作者稿标记 June 17、称当日发布；[Latest](https://allenai.org/research?o=18) 的 06-25 → 06-17 → 06-12 顺序与其同；[精确 arXiv v1](https://arxiv.org/html/2606.18558v1) 支持技术同一性，不用提交时间覆盖作者公开日期。已复用此前日级必要证据，定点对读 §2/Appendix B.3 的查询帧与每点起始位置，不重跑论文发现。 |
| [FlashInfer v0.6.13rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13rc2) | `2026-06-17T22:48:26Z` → 北京 06-18。官方 [compare](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.13rc1...v0.6.13rc2) 显示 3 commits（实现 #3532、#3504 和 version bump）；文件列表未渲染，不冒称审完 compare diff。必要机制与作者回归来自上游这两个 PR 的说明，非整个版本复现。 |
| [PyTorch v2.12.1](https://github.com/pytorch/pytorch/releases/tag/v2.12.1)／[Triton v3.7.1](https://github.com/triton-lang/triton/releases/tag/v3.7.1) | `2026-06-18T00:41:17Z`、`14:38:51Z` → 北京 06-18。从 PyTorch release 与 [#186814](https://github.com/pytorch/pytorch/pull/186814) 核实际依赖，从 Triton release 和 [#9610](https://github.com/triton-lang/triton/pull/9610) 核必要 correctness 边；不倒推两个 tag 显示顺序等于制品依赖顺序，亦不逐个追故障复现。 |
| [JAX v0.10.2](https://github.com/jax-ml/jax/releases/tag/jax-v0.10.2) | `2026-06-17T23:39:56Z` → 北京 06-18。核了新 helper 与 tracing 概括；缺具体改变并行、训练或编译正确性合同的证据。明确排除贡献，不为未采用信号建缺口。 |
| [MLPerf Training v6.0](https://mlcommons.org/2026/06/mlperf-training-v6-0-results/)／[NVIDIA MoE fusion](https://developer.nvidia.com/blog/boosting-moe-training-throughput-with-advanced-fusion-kernels/) | 官方发布日期 06-16 与 06-15，同旧档。review 范围分别为新增两 workload、[参考实现](https://github.com/mlcommons/training)、[规则和计时](https://github.com/mlcommons/training_policies/blob/master/training_rules.adoc)、[结果配置](https://github.com/mlcommons/training_results_v6.0)，以及 NVIDIA 图 2/3、分组动态形状、融合与 SM 余量。另一 NVIDIA 成绩稿只作受测方叙述，不算额外正式 suite。 |
| MemGUI-Agent [`2606.19926v1`](https://arxiv.org/abs/2606.19926v1) | 冻结前身原稿称未得正文和 06-18。现在 v1 HTML 可读；精确 DOI 联合界北京 `[06-19 08:00, 06-19 09:59:45]` 来自唯一 v1 提交及 `arxiv.content/findable registered`，核声明末尾注册字段而不是 `created`。正文和日期恢复分别见本周 §4，不改变原分、不新增报告全主题补扫任务。 |
| XPerf [`2608.20370v1`](https://arxiv.org/abs/2608.20370v1) | [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2608.20370) `registered=2026-08-24T01:37:48.000Z`；v1 banner 的 Jun 19 是 submitted，窗口内没有独立的作者公开证据，已验八月日稿同件。日期纠错不推翻其八月采用，也不重跑六月或八月来源。 |

## 筛选边界与实际读回

- W26 发现的具名早稿线索：[CoffeeBench v1](https://arxiv.org/html/2606.16613v1) 的可核公开界落在北京 06-16（[W26 日期原字段](../../2026-W26/_sources/RESEARCH.md#有信号的分流排除和停止)）。§3、表 2 只查一类受测角色、固定其余五个代理和三次重复；用同一个被测模型压缩其历史，不能分离压缩与交互策略，也不能外推到换角色或不同伙伴。固定角色的单场景对照不足以改变 Ch66/82 的一般评价合同；不立候选、不改旧时窗，06-26 项目页亦不重计。
- [Sakana Marlin 06-15](https://sakana.ai/marlin-release/)：正式商用稿公开介绍从任务澄清到交付，但技术细节指向先前 [April beta](https://sakana.ai/marlin-beta/)，对比只有用户反馈与例子、新稳定性无匹配评价或机制增量；不入选。BFL 06-17 [Envato 案例](https://bfl.ai/blog/how-envato-built-its-creative-ai-engine-on-flux) 与次日政策文字不足以作为生成方法的设计或反证；EverMind 06-15～18 的基础概念、产品介绍与集成文档只做目录筛选，release 的防御变化另算。
- Prime 的旧改期目录不当首发；当前稿头 06-22 及 [prime-rl v0.6.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.6.0) own `2026-06-23T01:01:31Z` 同在下窗。Recursive 部分既有时间矛盾留 W24 精确记录，不再追该 API；本周读主页/目录已存快照，不声称完整历史。World Labs 未将 07-28 R2S2R 或 06-03 分类搬到 06-14～20。
- 两项 Books 已实际写入并由本周作者作为**非书稿写入者**逐段读回：Ch41 `SF-2026-DEEPSPEED-0-19-2-COALESCED-GRAD-REDUCTION` 在 token 分母例和 Stage 3 生命周期之间，限定原显式更新边界未改变，确认暂存窗口的容量与 fallback；Ch25 `SF-2026-ARXIV-2606-18558` 在原 `2510.12777` 点运动 GMM 与后继有限分叉之间，核最终查询帧术语、每点起始 anchor、计算成本以及渲染/控制的证据分层。两处均查实际写盘及两肩，不据 PRE 或口头通知签收。本报告独立复核仍只由非报告作者记录 §6。

## 停止边界

以下是本窗终态保留项或既有其他窗的访问停止记录。它们不支持正面证据、Books、无遗漏或任何性能／安全保证；在可依法使用的当期对应原件到达、或访问限制明确解除时，只重开表中对应记录及其原引用判断，不扩大来源、委派重试或绕行。

| 停止对象 | 需要的对应原件或恢复条件 |
| --- | --- |
| 腾讯混元全入口（含首查 Research、组织 GitHub、T1 辅助入口），Physical Intelligence，Reflection Newsroom | 精确本周官方历史切片或已明确恢复的可用发布原件；独立 Reflection Blog 的公开部分不替 Newsroom。 |
| 先前准确受限的 OpenReview 条目及 HF `#42894` | 只接受与原限制记录相同身份的合法带日期作者原件，不能把其他索引记录当正文或替代请求。 |
| W18 MCP `#2672/#2669/#2668/#2652/#2650` 的 commit-history API（403） | 只接相应原始版本历史；不重开 API，不把本周可读发行卡当这些旧原件。 |
| W21 MLSys `/virtual/2026`（robots） | 仅在官方当期原件合法可用或访问获准时，按原期次和主题恢复。 |
| W22 TensorRT-LLM `#13815`／Megatron `#4556` 的 exact API（403） | 对应变化的同 identity、带时间和版本的原始记录；不重新请求或转换路径。 |
| W23 EverOS/NCCL 递归 tree API | 仅等同目标版本可用的授权原树；本周走正常公开 release 合同，不以 release 逐字替原树。 |
| W24 Recursive First Steps 的具名仓库 API（403） | 只等精确 dated 同核心作者稿或合法可用的原公开记录，不顺仓库分支、缓存搜索或其它接口。 |
