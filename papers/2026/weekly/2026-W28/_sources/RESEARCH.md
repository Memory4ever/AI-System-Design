# W28 可复查记录

## 冻结旧档

旧全文位于 `20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W28/README.md`（ISO 周 `2026-07-06～2026-07-12`）。`git cat-file -p 9eba4353eafe01330fe31d87d06283d143da1d35` 可读回 **975 行／72,258 字节**；SHA-256 `73417a6464f280c31f701121da92518899e8f66be02e5f454c27bfeda552aec6`。原 30 个已评分家族／30 条处置、27 个历史全文审阅和 3 个当时未验证的身份均保持原样；旧 Gate、评分体系、章节号和日期口径不是本轮验收。新窗增加 07-05、少 07-12，不将旧记录在两周间搬移。查询旧主线工程事件仅用作去重，不把其中的双用、安全或 AI for Science 附件重新展开。

旧三项中，AgentLens `2607.06624` 与 UP `2607.06987` 已在 [07-09 Daily §4](../../../07/09/README.md#4-证据与知识整合)有精确 v1 证据和独立通过，复用其判断但保原日期字段，不提升为本周新项；`2607.08758` [官方题摘](https://arxiv.org/abs/2607.08758)现可读，原题的科学发现谱系／生成评价属暂缓 AI for Science，不为不改变处置的公开日或旧全文另外发请求。旧 PyTorch 日期为 GitHub UTC 原口径；下面列 BJT 对照，不替换旧记录。

## 七个日窗

下列均通过七份报告的 V3 状态、自然日补充窗及 §6 非作者记录复用。复用 §2 的实际入口和边界、§3～4 的原候选/证据/Books 判断与 §5 的具名保留；没有重跑日频来源。报告用的是新增周级家族数，没有把七个 Daily 本来重合的旧小时窗、候选数和各子命题直接相加。

| 北京自然日 | 已验日报与具名限制入口 |
| --- | --- |
| 07-05 | [07-06 §2](../../../07/06/README.md#2-来源覆盖)、[§5](../../../07/06/README.md#5-缺口与下一步)、[§6](../../../07/06/README.md#6-复核)：Google 和 Meta 日级研究历史；MiMo blog1 无身份日期；腾讯混元既有停止；MiniMax Agent 旧目录。 |
| 07-06 | [07-07 §2](../../../07/07/README.md#2-来源覆盖)、[§5](../../../07/07/README.md#5-缺口与下一步)、[§6](../../../07/07/README.md#6-复核)：arXiv 07-06 日公告及 84 个具名日期边界、EdgeBench `2607.05155`；Google／Meta、MiniMax 和腾讯混元限制。 |
| 07-07 | [07-08 §2](../../../07/08/README.md#2-来源覆盖)、[§5](../../../07/08/README.md#5-缺口与下一步)、[§6](../../../07/08/README.md#6-复核)：`2607.04969` 原早稿、EdgeBench 与既有具名反证；Google／Meta、MiniMax 和腾讯混元限制。 |
| 07-08 | [07-09 §2](../../../07/09/README.md#2-来源覆盖)、[§5](../../../07/09/README.md#5-缺口与下一步)、[§6](../../../07/09/README.md#6-复核)：21 条跨日潜身份、具名中心断言和子保证；Google／Meta、MiniMax 和腾讯混元限制。 |
| 07-09 | [07-10 §2](../../../07/10/README.md#2-来源覆盖)、[§5](../../../07/10/README.md#5-缺口与下一步)、[§6](../../../07/10/README.md#6-复核)：OpenAI 精确目录尾层挑战、TSALM `2607.06973`、SC-Flow 同核心早稿、数篇跨日和中心争议；Google／Meta、MiniMax 和腾讯混元限制。 |
| 07-10 | [07-11 §2](../../../07/11/README.md#2-来源覆盖)、[§5](../../../07/11/README.md#5-缺口与下一步)、[§6](../../../07/11/README.md#6-复核)：`2607.07880` 早稿／实质修订、arXiv 跨日和修订历史切片、十个中心争议；Google／Meta、MiniMax 和腾讯混元限制。 |
| 07-11 | [07-12 §2](../../../07/12/README.md#2-来源覆盖)、[§5](../../../07/12/README.md#5-缺口与下一步)、[§6](../../../07/12/README.md#6-复核)：Qwen 迁站 2026 版本目录、Google／Meta 日切片、MiniMax 旧 Agent 目录及腾讯混元限制。 |

## 发行原字段与停止点

2026-11-22 BJT 检查。GitHub 日期取 release 的 `released this` 所在 `relative-time datetime`，本窗对应 `2026-07-04T16:00:00Z`（含）至 `2026-07-11T16:00:00Z`（不含）；UTC 原值、PyPI 首上传、PR／commit、博客题头和网页生成日期不混用。利用已取的公开 release 列表按本窗解析；新开精确原件仅限下列具名差额。

| 入口和停止点 | 原字段与判断 |
| --- | --- |
| [PyTorch p1](https://github.com/pytorch/pytorch/releases) | [2.13.0](https://github.com/pytorch/pytorch/releases/tag/v2.13.0) `07-08T17:39:58Z`→BJT 07-09，旧同发行家族只复用；前 `v2.12.1` `06-18T00:41:17Z`；不把大版支持清单或 Prototype 当新事实重评。 |
| [Megatron Core p1](https://github.com/NVIDIA/Megatron-LM/releases)／[p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) | `core_v0.18.2` `07-21T10:57:10Z`→`core_v0.18.0` `06-23T00:16:28Z`；无窗内同列正式卡，不重开已停止的 PR。 |
| [DeepSpeed p1](https://github.com/deepspeedai/DeepSpeed/releases) | `v0.19.3` `07-23T01:08:19Z`→`v0.19.2` `06-16T20:52:17Z`；远边界即停止。 |
| [verl p1](https://github.com/verl-project/verl/releases) | `v0.9.0` `08-14T07:55:09Z`→`v0.8.0` `06-01T11:24:51Z`。 |
| [vLLM p2](https://github.com/vllm-project/vllm/releases?page=2) | `v0.25.1` `07-14T08:51:20Z`→`v0.25.0` `07-11T20:06:44Z`（BJT **07-12**）→`v0.24.0` `06-29T19:41:59Z`（BJT 06-30）。Transformers 补丁引用消费者不授此发行版当窗日期。 |
| [SGLang p1](https://github.com/sgl-project/sglang/releases)／[p2](https://github.com/sgl-project/sglang/releases?page=2) | [v0.5.15](https://github.com/sgl-project/sglang/releases/tag/v0.5.15) `07-10T22:58:33Z`→BJT **07-11**；`v0.5.15.post1` `07-14T08:43:33Z` 与 `v0.5.14` `06-26T22:57:30Z` 夹窗。另核 [#30842](https://github.com/sgl-project/sglang/pull/30842) 合并 `1978df6` 的原 relative-time `07-11T06:48:54Z`，目标分支 `npu/regression_0715`；它与 07-14 的主线、发行分支和 post1 是不同状态，不做其他 PR 宽扫。 |
| [Triton language p1](https://github.com/triton-lang/triton/releases) | `v3.8.0` `08-28T18:25:56Z`→`v3.7.1` `06-18T14:38:51Z`，不与同名推理服务器混同。 |
| FlashInfer 邻界：[v0.6.14](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.14)、[v0.6.15](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15)、[PyPI 发布数据](https://pypi.org/pypi/flashinfer-python/json) | `07-02T00:14:14Z`→`07-17T01:13:11Z`。按 `info/version` 与 `releases` 的版本族另核发行附件：七月首次上传为 `0.6.14` `07-02T00:22:48.413267Z`、`0.6.15` `07-17T01:22:41.878468Z` 及窗外 `0.6.15.post1`／预发。SGLang 当窗接入不是 FlashInfer 另一个 release。 |
| [NCCL p1](https://github.com/NVIDIA/nccl/releases) | Core `v2.31.2-1` `08-11T00:24:08Z`→`v2.30.7-1` `06-04T22:33:08Z`；wrapper `nccl4py-v0.4.1` `08-11T23:00:19Z`→`nccl4py-v0.3.1` `06-11T18:45:48Z`；EP `06-08T22:54:11Z`。只核表中三个公开系列，不触达停止的递归树 API。 |
| [Transformers p2](https://github.com/huggingface/transformers/releases?page=2)／[p3](https://github.com/huggingface/transformers/releases?page=3) | [v5.13.1](https://github.com/huggingface/transformers/releases/tag/v5.13.1) `07-11T09:15:36Z`；前 `v5.13.0` `07-03T16:06:27Z`（BJT 07-04），后 `v5.14.0` `07-15T19:02:19Z`。发行列 `#47245` 可读、`#47174` 单次 HTTP 429；后者立即停止，不从另端点补相同请求。 |
| [KServe p1](https://github.com/kserve/kserve/releases) | `v0.18.1` `07-15T02:18:38Z`、`v0.20.0-rc0` `07-16T21:15:07Z`→`v0.19.0` `06-14T03:09:11Z`，按发布字段不按 tag 数值。 |
| [Ray p1](https://github.com/ray-project/ray/releases) | `ray-2.56.1` `07-17T23:19:47Z`→`ray-2.56.0` `06-29T20:32:55Z`。 |
| [MCP 规范发布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)及[官方 Blog](https://blog.modelcontextprotocol.io/) | 规范 `2026-07-28-RC` `05-29T12:51:22Z`、稳定 tag `07-28T16:47:49Z`；Blog 06-29 多 SDK beta→07-27 Ruby→07-28 规范，均窗外。verifiers 的集成不是 MCP 规范变更。不打开既有已停精确 API。 |
| [EverOS p3](https://github.com/EverMind-AI/EverOS/releases?page=3) | [v1.1.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.1) `07-07T10:33:58Z`；`v1.1.2`／`v1.1.3` `07-20T22:27:18Z`／`19Z`→`v1.1.0` `06-24T15:20:18Z`。正式发行与当前主页上其他版本的成绩分账。 |
| [verifiers 0.2.0](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.2.0)、[PyPI provenance](https://pypi.org/project/verifiers/0.2.0/#provenance) | GitHub `07-10T20:28:00Z`→BJT **07-11**，`6c64ce6a3a01e8edde7c3c0e8e5315fb236e9faa`，PyPI 同发布 commit、界面标 07-10（不替代时区字段）。当前 Prime [博客](https://www.primeintellect.ai/blog/verifiers-v1)署 07-12；W27 旧表里的 07-08 是目录观察，不预填首发。prime-rl 下游 `v0.7.0` tag 自身 07-14 UTC，说明对该包的依赖但不改包发布日期。 |
| [TensorRT-LLM p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) | 因 SGLang release 明示 `flashinfer_trtllm_routed` 依赖路径定点夹 `v1.3.0rc20` `06-30T01:11:27Z`→`v1.3.0rc21` `07-15T22:46:20Z`，不把下游 runner 视为上游发行，不触达既有停止的 PR。 |

## 主题筛选和跨周核对

| 原件／身份 | 处置依据与停止点 |
| --- | --- |
| [Mistral Studio：Prompts 与 Skills](https://mistral.ai/news/manage-prompts-and-skills-in-studio/) | 07-09，三段核心分别披露可变环境标签、不可改版本和运行 lineage。是已有发布/注册合同的产品落地，未披露外部 MCP 依赖漂移或回放语义的实质新实验，不能由页面承诺认定 tracing 就能复现，排除。 |
| [Thinking Machines：The Future Worth Building Is Human](https://thinkingmachines.ai/blog/the-future-worth-building-is-human/) | 07-10，主张从独立任务成功率补人机协作，但未给新测量协议或实现；明确回链 05-11 已公布的 interaction models，不把愿景重复计作机制发布。 |
| [Sakana Picbreeder](https://sakana.ai/picbreeder-ai/)、[Translate](https://sakana.ai/blog/)、[Sheaf](https://sakana.ai/blog/) | 07-10 文章与 [2605.23908](https://arxiv.org/abs/2605.23908) VLM/人类档案比较同件；新宣传页无明示新正式实验/实质修订。07-06 翻译/修改/问答应用不是模型/编排差额。07-05 Sheaf 博客是 W27 已定点对照的相同作者早稿，本窗不重新给首公开，正式版见下。组织仓库只对具名项目辅助身份，不以默认排序的普通 commits 授发布日期。 |
| [EverMind 07-08](https://evermind.ai/blogs/ai-that-remembers-everything-i-tell-it-unlocking-the-power-of-persistent-ai-memory-software-for-professionals)、[07-10](https://evermind.ai/blogs/why-does-my-ai-agent-forget-things-how-to-fix-agent-amnesia-with-ai-memory-management) | 官网 [Blog](https://evermind.ai/blogs) 从 07-14 LangGraph 至 07-03 导读之间的两篇文章为消费功能与记忆方法说明，没有新评估协议或可定位实现，发行 v1.1.1 独立收。 |
| [Prime 融资卡](https://www.primeintellect.ai/blog)、[Algorithms layer](https://www.primeintellect.ai/blog/algorithms-layer) | 现目录 07-12 verifiers 文章→07-08 融资→07-06 算法→06-22 1T 性能；融资无独立技术证据。算法正文题头同为 JUL 6TH, 2026；[07-14 的 v0.7.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.7.0)同机制但较晚发行，精确关联 `#2746` 普通页面本次读取超时，不据此建立更早日期或已验补丁。现 06-22 卡标题是 1T 性能，不是算法正文；不回改 W27 的旧观察。 |
| [ICML 日期](https://icml.cc/Conferences/2026/Dates)、[PMLR v306](https://proceedings.mlr.press/v306/) | 正会 07-07～09、workshops 07-10～11（会场 Asia/Seoul）。限定代理协作与优化的具名 Sheaf-ADMM（pp.108690–108706）和 Bridging Spherical Black-Box Optimizers（pp.411–434），PMLR 作为独立出版事件明确是 **09-29**；与 W27 已看到的作者早稿同件，未见本窗独立实质复刊。另复用 [07-10 Daily 的 TSALM 限制](../../../07/10/README.md#5-缺口与下一步)及 [07-08 Daily 的 Train Smarter 早稿](../../../07/08/README.md#5-缺口与下一步)。ICML virtual papers 仅 JS 壳，随后限定查询返回 robots 停止，不重请求、不用标题目录代实际 session 日期或正文。 |
| [USENIX OSDI ’26 Technical Sessions](https://www.usenix.org/conference/osdi26/technical-sessions) | 邻窗领域有 KV cache 等系统议程，但完整 proceedings 只向全体从 **07-13 PDT** 开放；会前注册者可见不等公众日期。ATC 2026 入口转 2025 终届；不扩本窗到 OSDI 各篇。 |
| [METR Notes 07-08](https://metr.org/notes/2026-07-08-anthropic-researcher-uplift/) | 以同一组织的历史代码量与两种生产函数做敏感性分析，和可观测任务成功率或严格随机试验不同。限定估算的可解释性边界，不展开原文所回链的双用/攻防材料。 |

## Ch33 非写入者读回

2026-11-22，`/root/w28_recover` 实际读回由 `/root` 写入的 [Ch33 Loss Reduction](../../../../../books/part-04-training-system/33-grpo.md#loss-reduction-也在重写-credit-权重)（`SF-2026-PRIME-RL-ALGORITHMS-LAYER`）。核 [07-06 官方稿](https://www.primeintellect.ai/blog/algorithms-layer) “The algorithms layer”／“The right algorithm depends on the environment” 与 [v0.7.0 原 tag](https://github.com/PrimeIntellect-ai/prime-rl/blob/v0.7.0/docs/algorithms.md#loss-components) Per-Env Algorithms、Loss Components：按环境选择算法，每种分量按自己的非零 weight 成员计全局 token，同 token 可有多重成员，权重作用到分子，plain GRPO 保单分量快路。实写仅给出说明与验收要求，未延伸至 trainer/optimizer 保证，未声称运行。上接 EqLen 的同目标支持域，下接 Adam 与 clipping 时本步梯度和实际更新分责，再交 [Ch41 runtime 全局归约](../../../../../books/part-04-training-system/41-deepspeed.md#batch-invariant-必须显式推导)。两肩和语义通过；该结论不是整周复核。
