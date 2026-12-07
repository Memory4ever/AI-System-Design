# W31：窗口、原档和定点证据

## 冻结旧档

旧原档为 `20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W31/README.md`，原声明窗口 **2026-07-27～2026-08-02（Monday～Sunday）**，现行 V3 周窗是 **07-26～08-01**。Git 对象读回：blob `49c82b6c43e2f64ab72527bae6c4aeb9acbfc96a`，407 行，SHA-256 `a6e7bd4a526fbd26fa4ca5ef1abd665d30f798d0d50ca1b26d9f676d9d16fb5e`。以 score 栏实际匹配 `/30`，行 52–56、62–78、131–134 为 **26 个表格评分行**；行 82、104 另各重述 ResKV/SLIM 的原分（28 处评分记录，非 28 独立家族）。旧完整评分、证据、当时窗口和最终 ledger 保留在对象，不抄成另一份旧报告，不换算或继承旧 Gate：

~~~sh
git cat-file -p 49c82b6c43e2f64ab72527bae6c4aeb9acbfc96a
~~~

| 冻结旧身份 | 当前窗口对账 |
| --- | --- |
| ScientistOne、Kimi K3、Anthropic cryptanalysis、Qwen-UI-Agent、OpenAI task-crossover | ScientistOne 见[具名分流](#旧事件与具名纠错)；Kimi K3 保 [07-17 首发](../../../07/17/README.md#3-候选与判断)及 [07-28 技术报告](../../../07/28/README.md#4-证据与知识整合)不同层。Anthropic 与 OpenAI 沿 [07-29](../../../07/29/README.md#2-来源覆盖)和 [07-28](../../../07/28/README.md#2-来源覆盖)的已验范围排除，不以旧分强制重入。Qwen-UI-Agent 保旧官稿/家族证据和实验性质，未在本次确认另有需处理的版本。 |
| SemPIC、OSReward、InferScale、RARG、CodeNib、RL for Code Optimization | [07-31](../../../07/31/README.md#4-证据与知识整合)、[07-30](../../../07/30/README.md#4-证据与知识整合)、[07-29](../../../07/29/README.md#4-证据与知识整合)中同精确身份复用；RARG 为 `2607.24223v1`，代码优化 `2607.25970v1`。有效 Books 处置按当前 Daily 而不是旧章号。 |
| MemSecBench、MANTA、Lossy Verification、WIDE、Computer-use benchmark audit、Filesystem-Based Memory | 复用 [07-30](../../../07/30/README.md#4-证据与知识整合)、[07-31](../../../07/31/README.md#4-证据与知识整合)、[08-01](../../../08/01/README.md#4-证据与知识整合)；MANTA 七月 31 日证据不推广任意拓扑自改，MemSecBench 复用防御/修复评估边界，不复现。 |
| Shieldstral、SpecBox、Local CUA inference-time scaling | 保旧稿受限评价身份；[SpecBox 已验 Daily](../../../07/28/README.md#4-证据与知识整合)可直接复用。Shieldstral 只保旧档的政策类别与操作点约束，不推广安全保证；Local CUA 保旧实验边界，不从局部结果追加可部署推断。本窗未识别新的具名证据改判。 |
| ResKV、SLIM | 两项 exact-v1 机制原证与 [08-03 已验 Daily](../../../08/03/README.md#4-证据与知识整合)保留；旧稿日期归因仅核具名公告界，不改已有日期，详下。 |
| MCP stable、vLLM v0.26.0、Dynamo Kimi K3 dev snapshot、llama.cpp daily builds | MCP 仅补 final 兼容性；vLLM 核现有公开发行与书稿；Dynamo snapshot、continuous build 都只保原版本事实。08-02 另有可核 llama.cpp 具名事件，不回写旧候选。 |

## 七个日窗

读实际补充窗口字段、§2 原件、§5 缺口和 §6 复核。七份 Daily 均完成且有非作者“通过”。原小时窗和原候选不按周窗搬移；引用复用的是各自然日已有证据及当日有效处置，不汇总七份候选行作本周新候选数。日频 14 个来源不另抓。

| 北京自然日 | 已验 Daily（来源／停点／复核） |
| --- | --- |
| 07-26 | [07-27 §2](../../../07/27/README.md#2-来源覆盖)、[§5](../../../07/27/README.md#5-缺口与下一步)、[§6](../../../07/27/README.md#6-复核)：历史周日 arXiv 可见片与公告缺口分开，混元和旧 MiniMax 分流；原小时窗的 07-27 行原样保留。 |
| 07-27 | [07-28 §2](../../../07/28/README.md#2-来源覆盖)、[§5](../../../07/28/README.md#5-缺口与下一步)、[§6](../../../07/28/README.md#6-复核)：Google Pubs、旧 MiniMax、混元、arXiv 跨日与早稿资格；crossover 是领域任务比重的边界记录。 |
| 07-28 | [07-29 §2](../../../07/29/README.md#2-来源覆盖)、[§5](../../../07/29/README.md#5-缺口与下一步)、[§6](../../../07/29/README.md#6-复核)：Anthropic 精确发布认领已闭，Meta 目标目录已恢复；保 Google Pubs/MiniMax/混元及具名日期限制。 |
| 07-29 | [07-30 §2](../../../07/30/README.md#2-来源覆盖)、[§5](../../../07/30/README.md#5-缺口与下一步)、[§6](../../../07/30/README.md#6-复核)：Google Pubs 日片、MiniMax 旧 Agent、混元及 arXiv 具名联合界，旧候选都不搬。 |
| 07-30 | [07-31 §2](../../../07/31/README.md#2-来源覆盖)、[§5](../../../07/31/README.md#5-缺口与下一步)、[§6](../../../07/31/README.md#6-复核)：DeepMind Robotics 实际原件、Google Blog ScienceOne 同早稿的分流有效；Google Pubs 与旧 MiniMax/混元单列。 |
| 07-31 | [08-01 §2](../../../08/01/README.md#2-来源覆盖)、[§5](../../../08/01/README.md#5-缺口与下一步)、[§6](../../../08/01/README.md#6-复核)：Google Pubs、Meta Publications、旧 MiniMax、混元及精确事件日期/中心争议；保 DeepSeek 接口事件/Seed 范围过滤。 |
| 08-01 | [08-02 §2](../../../08/02/README.md#2-来源覆盖)、[§5](../../../08/02/README.md#5-缺口与下一步)、[§6](../../../08/02/README.md#6-复核)：Google Pubs、Meta 历史动态片和 MiniMax/混元；已验 MLX、Zenodo、ACL、FlagTree、Nemotron 仅原日具名范围。 |

## 旧事件与具名纠错

- [ResKV exact-v1](https://arxiv.org/abs/2607.29591v1) 唯一提交 `2026-07-31T16:16:45Z`，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2607.29591) `arxiv.content / findable / registered=2026-08-03T02:02:45.000Z`；[SLIM exact-v1](https://arxiv.org/abs/2607.29575v1) 唯一提交 `2026-07-31T16:02:31Z`，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2607.29575) 对应 `arxiv.content / findable / registered=2026-08-03T02:02:23.000Z`。按 [arXiv 公告/发号规则](https://info.arxiv.org/help/availability.html#announcement-schedule)，两份在周五 14:00 EDT（18:00 UTC）前提交，对应最早公告周日 20:00 EDT，即 08-03 00:00 UTC。最终 DOI 与公告一并分配，registered 作为最晚上界；整体落北京 08-03（08:00～10:02:45／10:02:23），无直接精确实际公告时刻或全球首公开结论。旧稿“07-31 first public”是提交字段误用；原评分仍冻结，复用 [08-03 已验身份与实际审阅](../../../08/03/README.md#4-证据与知识整合)，无新增早稿信号不重读 Methods。两份 Books 主张由 Ch45 exact-main/approximate-residual、Ch56 校准域与调度平台继续拥有。
- [vLLM v0.26.0](https://github.com/vllm-project/vllm/releases/tag/v0.26.0)：release `2026-07-27T01:06:58Z`，非前周 07-25；Highlights、KV offloading 复核了 tier-owned events、object-store workload identity、DP-replica-aware tiering 和分层指标。[Ch50 当前正文](../../../../../books/part-05-inference-system/50-vllm.md)明确 tier identity / ownership / lifecycle / evidence 及从慢层命中到 host 就绪再到 GPU 送达的不同阶段。支持该版发布事实，不从支持列表或公开性能 headline 推生产净收益；旧项不重评。
- [Google Research 07-30 ScienceOne](https://research.google/blog/science-one-framework-a-verifiable-autonomous-research-framework-via-chain-of-evidence/) 的权威身份、和 May `2605.26340v1` 的同核心，以及具名数字为何不是新技术事件，均沿[07-31 已验分流](../../../07/_sources/daily-20260731/SUPPLEMENT_20261115.md)。不追加科学应用研究，不倒写 May，不抹已存证据或已有 Books。
- [07-28 Anthropic 公告](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)身份和月份以 [07-29 已验 Daily](../../../07/29/README.md#2-来源覆盖)为准；个例观察不分离 model/harness/budget 或独立评估，非本项目通用机制。本次不重复审攻击正文、不访问关联附件或复现。OpenAI task-crossover 亦仅复用已验范围排除。
- SGLang v0.5.16 与相邻 0.5.17 的 release 分处 07-25 和 08-08；0.5.16 的实际兼容修补由 [W30](../../2026-W30/README.md#4-证据与知识整合)保留。旧 HiKV、Ground Truth First、Native Multimodal 的已验归属沿 [07-27 Daily](../../../07/27/README.md#3-候选与判断)，不根据旧周宣称重排或评分。
- [llama.cpp 已验合入对账](../../../08/_sources/daily-20260803/SUPPLEMENT_20261121.md#p1--llamacpp-deepseek-v4-speculative-与-dspark-gguf)：#25784 与 #26452 是 08-02 北京合入事件，不是 07-31 模型/card 或创建日期；证明限 target/draft 兼容与工件角色。本周只承认其来源触发和真实窗外日期；旧 continuous builds 仍只记版本事实，不逐 build 找候选。

## 周级筛选与停点

只读取 07-26～08-01 相邻公开卡或实际终止段、具名关联的确切版本或作者核心，事前排除宽列表作为逐项队列；[报告 §2](../README.md#2-来源覆盖)有全部 29 个周频的入口和停止位置。使用已取得的排序目录与发行列表核日界（GitHub §released this 的 UTC 字段，不用签名/asset/build 时刻替代）；关键判断和原字段保留在正文或本文件，不以临时目录为日后必要依赖。部分页面有正式文档与博客两层，两者不互代。没有重新触达腾讯混元、Physical Intelligence、Reflection Newsroom、旧 OpenReview/HF #42894、W18 MCP exact APIs、W21 MLSys virtual、W22 #13815／#4556 APIs、W23 EverOS/NCCL recursive tree、W24 Recursive exact API、W28 #47174／ICML virtual。FlashInfer Files 超时、TRT 单 commit cache miss 已停止对该请求尝试，不换路取这些差额。

| 主题抽样 | 实际检查与分流 |
| --- | --- |
| 领域应用与启动政策 | [Ai2 OlmoEarth](https://allenai.org/blog/olmoearth-infrastructure) `Why satellite inference is challenging / orchestrating / provider interaction` 有日期化公开正文；Data locality、provider fallback 和任务观察是适用地理切片的系统实践，没有在本报告改变基础模型 serving 的机制/对照。本周不以地学领域采用拓范围。[SSI](https://ssi.inc/updates) 07-26 合作不发布训练机制。[TML Open Weights](https://thinkingmachines.ai/blog/a-safe-path-to-open-weights/) 的分阶段放权是发布立场；无新对照支持总体风险下降或危险能力可通用去耦，不升级为机制候选。只取防御边界。 |
| 生成和模型技术 | [Sakana Blog](https://sakana.ai/dream-cubed/) 和[技术页](https://pub.sakana.ai/dream-cubed/)同 [04-29 已验 exact-v1](../../../04/29/README.md#4-证据与知识整合)的 voxel 数据、连续/离散 diffusion 与编辑证据；论文 v1 已宣布 artifact，未见本周有单独可定日的新 artifact 资格，不再计分。访谈和 CTF 榜单不提供系统设计的匹配对照，不审攻击报告。[Inkling-Small](https://thinkingmachines.ai/news/inkling-small/)与 [Model Card](https://thinkingmachines.ai/model-card/inkling-small/) 的不同数据、旧大模型蒸馏和后续 RL 同变；effort sweep 的 output TFLOPs 是 active 参数乘生成 token 的代理，不是全系统墙钟/成本，也不能归因于一项机制贡献，保作为新模型版本事实。 |
| 评估变更与反侧 | [HarnessBank 07-30 Blog](https://evermind.ai/blogs/self-evolving-agents-have-a-measurement-problem)与同家族 [v2](https://arxiv.org/html/2607.13683v2) §4.6/4.7 在真实受控版本差额上准入；不从博客措辞“没有 LLM 评分”忽略 v2 §4.1 的原任务 verifier 有 judge-based 评估。METR 使用现页保留的 07-28 问题，不倒用 09-05 语言或具体事故修订。 |
| 训练版与服务版边界 | [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl/releases) 用 07-14 v0.7.0 至 v0.8.0（08-07 17:21 UTC／北京 08-08）夹窗；[verifiers v0.2.1](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.2.1) 07-20 20:35 UTC／北京 07-21，不把普通联动算周事件。KServe rc1 的 signing `2026-07-29 06:58:27 UTC` 和 release `2026-08-03T23:59:49Z` 不混；[TRT-LLM rc23](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc23)是另一 Core 发行层，不从 release 混精加载列表泛推稳定。 |
| 规约、安全与工件 | EverOS v1.2.1 核的是同次发行的 typed availability 与官方发布修复范围；不把后续 tag 的修复或本地运行结果倒填。MCP final 兼容校验只审受影响的规范段，早 RC/W27 beta、旧 transport 的保留使用不重新评分。Other release notes 所列更晚 FlashInfer post 更正仅作边界，不以兼容提示当冻结版实现。 |

## Books 写后读回

2026-11-22，root 是实际写入者，`/root/w31_recover` 是两章的实际非写入者（不是周报独立终审者）。独立读取两处工作树文本、前后双肩及以下必要原件，两个 POST 均通过：

- [Ch83 稳定规范小节](../../../../../books/part-07-agent/83-mcp.md#update-2026-07-29--从连接会话到显式请求契约)中断流重发之后、subscriptions 与旧会话兼容之前，唯一标记 `SF-2026-MCP-2026-07-28-MRTR`。对照 [final MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr) Core Types、Supported Requests、Client Requirements 1–4 与 [Changelog 8](https://modelcontextprotocol.io/specification/2026-07-28/changelog)：三种请求、可不继续、新请求 ID、只有被请求才附输入、已有 opaque state 不解析原样回传、旧缺 resultType 按 complete 均写到；没有把 continuation 当访问授权、幂等承诺或业务态。无 SDK 运行矩阵。
- [Ch48 推测解码](../../../../../books/part-05-inference-system/48-speculative-decoding.md)中 workload 真语义段与词表剪枝的两侧间，唯一标记 `SF-2026-TRTLLM-SPEC-ACCEPTANCE-POPULATION`。对照 [rc23 release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc23) 命中 [#16571](https://github.com/NVIDIA/TensorRT-LLM/pull/16571)及原作者 Description/Test Coverage，正文仅纳统计人口排除、真实设备费用不扣除和指标结果不代质量/吞吐；没有纳入具体速度、广泛兼容或实现复现。
