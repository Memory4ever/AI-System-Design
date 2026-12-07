# W29：日窗复用、周频原字段与写后回读

## 冻结旧档

旧全文 `20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W29/README.md`，旧窗口 2026-07-13～2026-07-19 ISO；以 `git show` 或 `git cat-file blob d7b96a42de4816cfa4957451fca28773b13044b7` 可读原字节。本轮独立复算 **1,364 行**，SHA-256 `62699baf329ac507d4ee9507c5740fff45e1f66a0071ec214141dee28ce025c0`；两段旧 Candidate Scoring 的实际数据行分别 3 和 35、合计 **38**（不计末表重复或正文评分标题）。旧身份、日期、原分及有效证据随整个 Git 对象冻结，不复制旧快照内容，不让旧 Gate 或 38 分母成为 V3 当前验收。

## 七个日窗

逐份核了正文 V3、实际补充窗、完成状态及 §6 独立通过。只使用各日已验证的 §2 入口、§3 去重/贡献、§4 审阅及 §5 已知限制；旧小时窗与候选日期保持原状。

| 北京自然日 | 已验日报来源、限制与复核 |
| --- | --- |
| 07-12 | [07-13 §2](../../../07/13/README.md#2-来源覆盖)、[§5](../../../07/13/README.md#5-缺口与下一步)、[§6](../../../07/13/README.md#6-复核)；Google Pubs、Meta Research、MiniMax 旧 Agent 与混元停止分别保留。 |
| 07-13 | [07-14 §2](../../../07/14/README.md#2-来源覆盖)、[§5](../../../07/14/README.md#5-缺口与下一步)、[§6](../../../07/14/README.md#6-复核)；Google/Meta 历史片、arXiv 早稿与精确日界仍按原处置。 |
| 07-14 | [07-15 §2](../../../07/15/README.md#2-来源覆盖)、[§5](../../../07/15/README.md#5-缺口与下一步)、[§6](../../../07/15/README.md#6-复核)；Google/Meta/MiniMax 历史、OpenReview 具名早稿及日期边界按原停。 |
| 07-15 | [07-16 §2](../../../07/16/README.md#2-来源覆盖)、[§5](../../../07/16/README.md#5-缺口与下一步)、[§6](../../../07/16/README.md#6-复核)；机构历史片、FTSS 中心争议，以及 17 个具名日界；不重开已处置日级材料。 |
| 07-16 | [07-17 §2](../../../07/17/README.md#2-来源覆盖)、[§5](../../../07/17/README.md#5-缺口与下一步)、[§6](../../../07/17/README.md#6-复核)；K3/PerceptionBench 具名原件已验，不把 07-27 稿倒填；具名早稿及 12 个跨日边界留原日。 |
| 07-17 | [07-18 §2](../../../07/18/README.md#2-来源覆盖)、[§5](../../../07/18/README.md#5-缺口与下一步)、[§6](../../../07/18/README.md#6-复核)；Google Pubs、MiniMax、混元及 34 个具名公告区间跨日。 |
| 07-18 | [07-19 §2](../../../07/19/README.md#2-来源覆盖)、[§5](../../../07/19/README.md#5-缺口与下一步)、[§6](../../../07/19/README.md#6-复核)；DeepMind/Google 两 RSS 可见日片、Meta Blog 不能代独立论文目录；混元、MiniMax 旧片仍隔离。 |

## 归属和证据差额

- 旧档的 Multi-Agent LLMs Fail to Explore Each Other（`2607.11250v1`）已有 [07-15 日报 §3/4](../../../07/15/README.md#4-证据与知识整合) exact-v1 标准审阅（局部协作策略，只报告）；Generative Compilation（`2607.13921v1`）已有 [07-16 日报 §4](../../../07/16/README.md#4-证据与知识整合) exact-v1 pp.7–8, 22–26，形式保证仅 Boolean、已有 Ch78。LongStraw（`2607.14952v1`）用 [07-18 日报 §4](../../../07/18/README.md#4-证据与知识整合) 的补窗结论为本次引用边界：只取执行包络，不采用完整 GRPO 梯度/加速主张；[07-17 日报旧小时窗](../../../07/17/README.md#4-证据与知识整合)有同家族，不多计。不重发原文请求，不改旧周字段。
- 旧档 Capability-Oriented Benchmark for AI Scientists（`2607.11079`）在当前阶段边界外，只保旧身份，不由 AI Evaluation owner 重引。旧安全家族的证据路径不扩展至攻击过程、复现或自主 offensive 操作。
- [07-17 日报](../../../07/17/README.md#4-证据与知识整合)已经核对当期 K3 和 PerceptionBench 官方发布。只沿其已验正式声明，不把 07-27 技术报告变成早期可用，也不以后读发现日移动任何候选。
- 旧档 v5.14.1 和 Ray 2.56.1 只是 Record Only，非 38 条中的评分行；本轮只补确切的兼容/率先引入的挂起或数值错误界，不替旧文改日期。Ray own UTC date 07-17 与本轮 BJT 07-18 是两种口径。

## 周频原字段与停止段

检查于 2026-11-22 BJT。带钟点的发行采用 `released this` 后自己的 `relative-time datetime`；本窗 UTC 范围 `2026-07-11T16:00:00Z`（含）至 `2026-07-18T16:00:00Z`（不含）。日期卡只按发布者标记，11 月回抓日期不当公开时间；任何相邻公告只作边界。

| 官方可复查入口 | 实际比较的原字段或读止 |
| --- | --- |
| [PyTorch p1](https://github.com/pytorch/pytorch/releases) | v2.13.0 `2026-07-08T17:39:58Z` → v2.14.0 `2026-09-02T17:40:10Z`。 |
| [Megatron p1](https://github.com/NVIDIA/Megatron-LM/releases)、[p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) | core_v0.18.0 `2026-06-23T00:16:28Z` → core_v0.18.2 `2026-07-21T10:57:10Z`；只核正式发行连接，未请求已拒 #4556。 |
| [DeepSpeed p1](https://github.com/deepspeedai/DeepSpeed/releases) | 0.19.2 `2026-06-16T20:52:17Z` → 0.19.3 `2026-07-23T01:08:19Z`。 |
| [verl p1](https://github.com/verl-project/verl/releases) | v0.8.0 `2026-06-01T11:24:51Z` → v0.9.0 `2026-08-14T07:55:09Z`。 |
| [vLLM p1](https://github.com/vllm-project/vllm/releases)、[p2](https://github.com/vllm-project/vllm/releases?page=2) | 0.24.0 `2026-06-29T19:41:59Z` → **0.25.0 `2026-07-11T20:06:44Z`** → **0.25.1 `2026-07-14T08:51:20Z`** → 0.26.0 `2026-07-27T01:06:58Z`，第一个本窗版本是 BJT 07-12，不按 UTC 当 07-11。 |
| [SGLang p1](https://github.com/sgl-project/sglang/releases) | 0.5.15 `2026-07-10T22:58:33Z` → **0.5.15.post1 `2026-07-14T08:43:33Z`** → 0.5.16 `2026-07-25T00:13:18Z`；路由在正文做 release / 后续 PR 分责。 |
| [Triton p1](https://github.com/triton-lang/triton/releases) | 3.7.1 `2026-06-18T14:38:51Z` → 3.8.0 `2026-08-28T18:25:56Z`。 |
| [FlashInfer v0.6.15](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15)、[Releases p7](https://github.com/flashinfer-ai/flashinfer/releases?page=7)／[p8](https://github.com/flashinfer-ai/flashinfer/releases?page=8)、[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) | 0.6.14 `2026-07-02T00:14:14Z` → **0.6.15 `2026-07-17T01:13:11Z`** → 0.6.15.post1 `2026-07-21T01:47:14Z`；PyPI 首个同名文件上传 `2026-07-17T01:22:41...` 是不同事件。窗口内 07-11T20:06Z 后实际 nightly 日期 07-12、14、16、17、18；只核可见变更归并到正式渠道，不将每个 nightly 当额外版本候选。 |
| [NCCL p1](https://github.com/NVIDIA/nccl/releases) | NCCL 2.30.7 `2026-06-04T22:33:08Z` → 2.31.2 `2026-08-11T00:24:08Z`；nccl4py 0.3.1 `2026-06-11T18:45:48Z` → 0.4.1 `2026-08-11T23:00:19Z`。 |
| [Transformers p2](https://github.com/huggingface/transformers/releases?page=2) | 5.13.1 `2026-07-11T09:15:36Z` → **5.14.0 `2026-07-15T19:02:19Z`** → **5.14.1 `2026-07-16T09:41:36Z`** → 5.15.0 `2026-08-10T10:28:13Z`；前后两个本窗 release 均 BJT 07-16，按该系列一行，非重新合并旧评分行。 |
| [KServe p1](https://github.com/kserve/kserve/releases) | 0.19.0 `2026-06-14T03:09:11Z` → 支线 **0.18.1 `2026-07-15T02:18:38Z`** → **0.20.0-rc0 `2026-07-16T21:15:07Z`** → 0.20.0-rc1 `2026-08-03T23:59:49Z`。 |
| [Ray p1](https://github.com/ray-project/ray/releases) | ray-2.56.0 `2026-06-29T20:32:55Z` → **ray-2.56.1 `2026-07-17T23:19:47Z`** → ray-2.57.0 `2026-08-11T01:15:44Z`；不是 tag 签名时间。 |
| [EverOS](https://github.com/EverMind-AI/EverOS/releases) | v1.1.1 `2026-07-07T10:33:58Z` → v1.1.2 `2026-07-20T22:27:18Z`、v1.1.3 `2026-07-20T22:27:19Z`。 |
| [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) | v1.1.1 `2026-05-21T04:11:06Z` → v1.1.2 `2026-09-15T09:47:27Z`。组织页面的 last updated/commit 不作正式公开版本日期。 |
| [MCP Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) | 07-28-RC `2026-05-29T12:51:22Z` → 07-28 GA `2026-07-28T16:47:49Z`；两者均窗外。原先的 SDK beta 不是本周规范变更。 |
| [TensorRT-LLM p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) | rc20 `2026-06-30T01:11:27Z` → **rc21 `2026-07-15T22:46:20Z`** → rc22 `2026-07-22T22:41:15Z`；Edge 0.9.0 07-03 与 0.9.1 07-23 均非本窗 core 事件。 |
| [JAX p1](https://github.com/jax-ml/jax/releases) | jax-v0.10.2 `2026-06-17T23:39:56Z` → **jax-v0.11.0 `2026-07-16T19:53:29Z`** → jax-v0.11.1 `2026-08-17T20:45:31Z`。 |
| [prime-rl p1](https://github.com/PrimeIntellect-ai/prime-rl/releases) | v0.6.0 `2026-06-23T01:01:31Z` → **v0.7.0 `2026-07-14T01:22:41Z`** → v0.8.0 `2026-08-07T17:21:02Z`。 |
| [Inkling 创作者](https://thinkingmachines.ai/news/introducing-inkling/) 与 [SGLang/Miles 联合](https://www.lmsys.org/blog/2026-07-15-inkling-day0-support/) | 创作者与联合正文显示 07-15；创作者当前页 `datePublished=2026-07-15T00:00:00+00:00` 是机器日期字段，未声称真实公开时刻，`dateModified` 为 11 月不移动发布身份。发布表中分别记披露、实现资格和晚些的 framework release。非正典 HF URL 的 401 停止，不用其证明 checkpoint。 |

正文内的机构页面顺序、夹窗边界和排除结论构成正式来源说明；本表不扩大到普通 PR/重复 nightly。以下几点便于独立分层抽查：

- [Ai2 Shippy](https://allenai.org/blog/shippy-deep-dive) 07-13 是实际工程经验：确定性工具、隔离和线下 eval 改善回归面，但当前可见说明不是新随机化对照、可复用执行语义或长期知识缺口。用来检验“有关 Agent ≠ 自动入选”。
- [Sakana 07-16 合作](https://sakana.ai/nvidia-open-model-innovation/) 无此次正式交付的新机制；[07-13 硬件 NCA](https://sakana.ai/smart-cellular-bricks/) 的同构局部更新、形状分类与实物演示值得其领域关注，但不是学得的环境预测、视觉语言行动闭环或通用基础模型训练；不从 physical 关键词塞 Ch25/26。博客时刻是带 `+09:00` 的日期卡午夜，不认定是实际发布瞬间；两相邻日期无关本窗边缘。
- [EverMind LangGraph guide](https://evermind.ai/blogs/how-to-add-long-term-memory-to-my-langgraph-agent-with-everos-memory-integration) 目录与当前正文都显示 07-14。所讲是把既有记忆 client 读写嵌入 LangGraph 运行图，闭环示例不新增记忆表示、选择、压缩、长期效果的对照；当前 guide 不作当日兼容证据。实际 EverOS 邻发版见上，不查询递归树 API。
- [Mind Lab 两条卡](https://macaron.im/mindlab) 实际作者路径为 `/updates/efficient-llm-agents-with-repl-harnesses-executable-composition-and-validated-reuse` 和 `/updates/ui4a-a-component-native-harness-for-generative-ui`，查询均为 404，不是无命中，也不从标题推断经过对照。只待对应历史公开原件；无其他文档名/当前模型稿替用。
- KServe v0.18.1 [cherry-pick #5811](https://github.com/kserve/kserve/pull/5811) 不是普通 Helm 版式修改：原说明明确指出，查到资源即跳过渲染会使升级删除本 release 的 ClusterStorageContainer CRD；改按 release ownership 决定是否跳过。独立于新主线推理路由，见正文。
- KServe release 明列 Starlette 依赖安全维护与 TLS 接线；仅核保护条件及 package 版本范围，不访问漏洞 PoC、攻击参数或复现指导。常规依赖更新不另立候选。
- 已有全源/精确停止继续生效：腾讯混元、Physical Intelligence、Reflection Newsroom、已拒 OpenReview/HF、MCP 精确 commit APIs、MLSys /virtual、TRT #13815、Megatron #4556、EverOS/NCCL recursive tree、Recursive exact API；未访问、转交、换路径或变相替代。

## Books 写后读回

周报作者非章节写入者。对实际磁盘 [Ch21 对照段](../../../../../books/part-02-model/21-moe.md#选择支持集与输出贡献权重分别控制) 阅读 L682–713，`SF-2026-TML-INKLING-SHARED-EXPERT-SINK` 唯一标记在写入段后；按 [作者稿 Architecture](https://thinkingmachines.ai/news/introducing-inkling/#architecture) 及 [联合稿 shared-sink RL 小节](https://www.lmsys.org/blog/2026-07-15-inkling-day0-support/#routing-replay-for-the-shared-sink-moe) 中显式 sigmoid 正分数与共同归一式，未照搬联合稿前一段含糊的 `normalize(log σ(...))` 简写。保持其他分数与名单固定时，提高 shared 正分数压低 routed 总权重；不等于不执行 shared 或减少已选专家，落盘段未引 kernel/吞吐、质量或泛化。两侧 AdaMoE 的独立 scale 与后段探索支持集并未被覆盖掉。章节 `git diff --check` 无输出。此次仅是这一章的非写入者读回，不是整周 §6。

同样读回实际磁盘 [Ch55 Handoff 状态机](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) L68–94，`SF-2026-SGLANG-0-5-15-POST1-PD-INDEX-SEED` 唯一标记在 L88。核 [#30839 patch](https://github.com/sgl-project/sglang/pull/30839.patch) 05/14 部分无效在 `build_eagle_disagg_draft_input` 不构造该批种子，而 `draft_forward` 缺种子才回到首步本地计算；13/14 明确即使仅 D 开启 spec 两边也要同 wire schema。07/14 清楚删除初稿 E2E，当前只采用实现与具名 wire/unit 条件，不借删掉的测试证明可用性。实际段没有修改前边 KV、远端写 ACK 和通用跨 worker correctness 条件，也未夺取末端 target verify；后段的内存注册生命周期仍独立。`git diff --check` 本章无输出。此为第二处实际写入的非写入者回执，不代整周。
