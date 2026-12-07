# W18 · 周源筛选、版本字段与停止边界

检查时间见正文。使用官方目录原始快照（W02/W11 的网页响应及 W17 已抓的 PyPI 项目 JSON 和 vLLM 第二页），以及本次目标时段的精确原件；不用别周筛选判断。以下保留可复查的入口、切片和原字段，未按全站、全部历史或全部 PR 扩张。机构海报和资讯可供身份核对，不能代原论文、实验或产品首发。

## 机构日期与排除

| 周源 | 实际入口、日期/停止点与身份判断 |
| --- | --- |
| Mistral | [News](https://mistral.ai/news/)：03-31 Spaces → 04-27 Workflows → 05-22 Vibe。04-27 durable execution 公测是旧 W18 原候选，保原文并不重复审。Medium 3.5 的[变更日志](https://docs.mistral.ai/resources/changelogs)与[模型页](https://docs.mistral.ai/models/mistral-medium-3-5-26-04)显示 04-28，[合规清单](https://legal.mistral.ai/ai-governance/models/mistral-medium-3/)显示 04-29；两日期都在周窗，精确首发日无须为已关闭项猜定。现有 adjustable reasoning 和开放权重/接口供给并未给出可支撑新训练/推理机制的控制或迁移边界；[05-22 原公告](https://mistral.ai/news/vibe-remote-agents-mistral-medium-3-5/)的 remote session、harness、结果不能倒填。 |
| Ai2 | [Papers](https://allenai.org/papers)精选出版不分逐日首公开。[Latest o=18](https://allenai.org/research?o=18)实际相邻 04-23 OlmPool → 04-30 [AstaBench 新一轮](https://allenai.org/blog/astabench-update-spring-2026) → 05-05 [MolmoAct 2](https://allenai.org/blog/molmoact2)：日期在卡标题之前，不借前一条；后者已经由[窗外 05-05 Daily](../../../05/05/README.md#molmoact2-action-reasoning-models-for-real-world-deployment)处理。[04-29 Molmo 回顾](https://allenai.org/blog/molmo-learns-to-point-and-act)回指 [Latest o=27](https://allenai.org/research?o=27)中的 03-18 MolmoPoint、03-24 MolmoWeb；共享 Molmo 2 backbone 的回顾无独立机制。AstaBench 这次以科学研究任务的新排名与渠道采用为主，按暂缓范围排除，不把 scorer 更新和成本解释作为通用 Agent 能力证据；尤其 reviewer 更换导致端到端子集跨版本不可直接比较。 |
| BFL | [Research](https://bfl.ai/research)精选出版：03-03 Self-Supervised Flow → 09-22 FLUX 3 Action 跨窗。只授本栏目带日条目，不能代 Blog、删改或无日期出版。 |
| World Labs | [Research & Insights](https://www.worldlabs.ai/blog)：04-14 Streaming 3DGS → 06-03 下一批带日卡，窗内无独立目录卡；不外推全部研发或仓库。 |
| SSI | [Updates](https://ssi.inc/updates)落到 SSI 品牌/使命页；可见正文无带日历史发布列表和周窗停止点，不以使命说明证明零研究。 |
| Reflection | 只读独立 [Blog](https://reflection.ai/blog)可见列表：2025-08-09 Building Frontier Open Intelligence → 2026-10-05 Beam 跨窗。Newsroom 停止，不使用以前抓取的 Newsroom 快照，不请求、替代或转交。 |
| AMI | [Updates](https://amilabs.xyz/updates)正文可见 03-10 Official launch；现有目录不能限定 04-26～05-02，非不适用。 |
| Thinking Machines | [Connectionism](https://thinkingmachines.ai/blog/)早端 05-11；[News](https://thinkingmachines.ai/news/)显示 03 月 → 05-19，不能代缺的技术 Blog 日期层。 |
| Prime Intellect | [Blog](https://www.primeintellect.ai/blog) 04-20 Zapier case → 05-07 Lab 与 Ramp 跨窗；未用普通提交或窗外平台机制填入。 |
| Sakana AI | [Blog](https://sakana.ai/blog/) 04-24 Fugu Beta → 04-26 Trinity → 04-27 [Conductor](https://sakana.ai/learning-to-orchestrate/) → 04-29 [KAME](https://sakana.ai/kame-icassp-2026/) → 04-30 SMBC → 05-09 研究。Trinity `2512.04695` / Conductor `2512.04388` / KAME `2510.02327` 的原文身份均早于本周。KAME 运行库无独立 tag release；[运行库](https://github.com/SakanaAI/kame)公开可见提交史中 04-24 是 initial public import 的提交字段（不冒充事后公开时刻），04-25 有 ASR/文档修改，04-27 只换 README 指向；04-29 博客无新增机制或可比开放实现变化，04-30 SMBC 为使用既有多 Agent 的合作公布。 |
| Recursive | [Recent Stories](https://www.recursive.com/)可见早端 05-13/14，不能由当前首屏推机构在窗未存在。 |
| Mind Lab | [Updates](https://www.mindlab.im/updates) 04-23 MinT GLM → 04-30 [Macaron-A2UI 原正文](https://www.mindlab.im/updates/macaron-a2ui-generative-ui-personal-agent) → 05-29 Cookbook；旧域迁移，在官方目录指向的新 URL 取得 HTTP 200，正文 `article:published_time=2026-04-30`、可见 `04.30.2026` 一致。仅支持这一 author-update 的机制与实验口径；晚出的 [2605.24830v1 已验 05-27 Daily](../../../05/27/README.md#260524830-macaron-a2ui-a-model-for-generative-ui-in-personal-agents) 含不同构型及分数，是另一次发布，不移动既有日归属。 |
| Sand.ai | [SandAI 官方组织](https://github.com/SandAI-org)、[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)空公开发行、[MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases)有 02-28 v1.1.0 → 05-21 v1.1.1 跨窗，不用空发行层认定组织全历史没有研究或提交。 |
| EverMind | [官网 Blog](https://evermind.ai/blogs)的 04-17 April 内容 → 04-27 一簇 memory 教程 → 之后归档，非全 org。实际日期卡中检读 [AI Assistant Long-Term Memory](https://evermind.ai/blogs/ai-assistant-long-term-memory-enhancing-persistent-context-and-productivity)的基本概念和产品建议；其余流向知识库/个性化/记忆架构接入指南，目录标题和完整引言没有新证据或机制；EverOS [已发布正式 tag](https://github.com/EverMind-AI/EverOS/releases?page=3)可见最早 v1.0.0 06-06，不从 04-27 指南反推当时包版本。 |
| METR | [Research](https://metr.org/research/) 04-10 MirrorCode → 05-08 Task Substitution；[Notes](https://metr.org/notes/) 04-21 NanoGPT speedrun → 05-19；仅此公开归档。相同机构 `/blog/` 可见内容不能代独立评测原件。 |
| Physical Intelligence | 整源按用户停止。没有新请求、重试、镜像、站内替代或委派；无本窗覆盖结论。 |

## 发行：tag 自己的时间，不用签名时间

GitHub 日期取该 tag 自己 `released this` 的 `relative-time datetime`，保留 UTC 原字段后转 UTC+08。出版索引/首文件上传、签名、commit、PR opened 是独立事件。表只留本窗前后边界、必要触发或受影响路径，不把同家族事件反复评分。

| 源 | 实际分页、原始边界及筛选 |
| --- | --- |
| PyTorch | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.11.0 `03-23T18:38:28Z` → v2.12.0 `05-13T17:38:06Z` 跨窗，无主线中间稳定版。旧档的 AutoSP/LightSeek 定点属于论文及官方工程文，不把发布阴性覆盖到 Blog 全站。 |
| Megatron-LM | [p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 26.04-alpha.rc1 `04-23T08:22:11Z` → rc2 `05-07T07:07:42Z`；Core v0.17.0 更早，非本窗。 |
| DeepSpeed | [p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) v0.18.9 `03-30T16:42:21Z` → v0.19.0 `05-06T21:47:04Z`，范围限发行。 |
| verl | [p1](https://github.com/verl-project/verl/releases) v0.7.1 `03-16T03:18:38Z` → v0.8.0 `06-01T11:24:51Z`，不以 vendor integration 改原 verl 发行日期。 |
| vLLM | [p3](https://github.com/vllm-project/vllm/releases?page=3) v0.19.1 `04-18T05:44:42Z` → [p2](https://github.com/vllm-project/vllm/releases?page=2) v0.20.0 `04-27T21:20:28Z` (04-28 BJT) → v0.20.1 `05-04T10:36:26Z`。 [PyPI 项目 JSON](https://pypi.org/pypi/vllm/json)首次文件 0.20.0 `04-27T11:07:22.058843Z`、0.20.1 `05-03T08:24:43.794614Z`；04-27 分发与 04-28 GitHub 不能互相替代。0.20.0 已在原评分并审阅。 |
| SGLang | [p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.10.post1 `04-09T03:21:07Z` → v0.5.11 `05-05T21:28:56Z`；[PyPI](https://pypi.org/pypi/sglang/json) v0.5.11 首文件 `05-05T08:23:46.097691Z`；不按提交补发，不混 Gateway 独立产品。 |
| Triton | [Triton kernel language p1](https://github.com/triton-lang/triton/releases) v3.6.0 `01-21T23:27:22Z` → v3.7.0 `05-07T22:19:06Z`；非同名 Inference Server。 |
| FlashInfer | [v0.6.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.9) `04-24T14:09:20Z` → [v0.6.10rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.10rc1) `04-30T11:04:16Z` → [v0.6.10](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.10) `05-04T23:07:47Z`（BJT 05-05）。[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json)三个首文件分别 `04-24T14:20:55.163332Z`、`04-30T11:14:02.359497Z`、`05-04T23:23:21.580100Z`；这段没有额外 `.post` 包。RC 发行 notes 从旧 RC 比较；[稳定版差额](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.9...v0.6.10rc1)为 diverged，不把整个 compare 列表当净差额。正文只从固定 tag 取受影响核和调用。旧 [W14 post2](../../2026-W14/README.md#flashinfer-067post1--post2) 中 #2844 的 K/V scale strides 不重计。 |
| NCCL | [p2](https://github.com/NVIDIA/nccl/releases?page=2) v2.30.4-1 `04-22T23:52:44Z` → [p1](https://github.com/NVIDIA/nccl/releases) v2.30.7-1 `06-04T22:33:08Z`；p1 的 nccl4py 0.2.0 `04-24T21:33:08Z` 即 04-25 BJT、非本窗，区分独立绑定。 |
| Transformers | [p4](https://github.com/huggingface/transformers/releases?page=4) v5.6.2 `04-23T18:36:03Z` → v5.7.0 `04-28T18:32:50Z`（04-29 BJT）→ [p3](https://github.com/huggingface/transformers/releases?page=3) v5.8.0 `05-05T16:52:21Z`；5.7.0 同事件已在旧稿，旧 5.0 RC 的受限 #42894 不重请求或替代。 |
| KServe | [p2](https://github.com/kserve/kserve/releases?page=2) v0.18.0-rc1 `04-22T16:31:46Z` → 稳定 `04-29T18:14:59Z`（04-30 BJT）；沿旧档稳定版原证，不重复把 promotion 或 W17 RC 写成新机制。 |
| Ray | [p2](https://github.com/ray-project/ray/releases?page=2) ray-2.55.1 `04-22T20:24:41Z`（04-23 BJT）→ [p1](https://github.com/ray-project/ray/releases) ray-2.56.0 `06-29T20:32:55Z`；无窗内正式发行。 |
| MCP | [Protocol Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2025-11-25 `2025-11-25T21:17:42Z` → 2026-07-28-RC `2026-05-29T12:51:22Z` 跨窗；五月公告/七月正式版本不是四月首发。另核窄 SEP 查询与精确稿，见下。 |

## 实际触发与部分必要原件

- TensorRT-LLM：旧 Infra 下有明列的有界发行缺段；[rc12](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc12) `04-17T15:49:42Z` → [rc13](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc13) `04-29T05:47:54Z` → [rc14](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc14) `05-07T05:55:19Z`。仅深入 release Highlights 的 [#13029](https://github.com/NVIDIA/TensorRT-LLM/pull/13029) 及 tag 的内部 claim/onboard、实际回归，不把其它模型扩展或测试/CI 改动当成同一机制；不从 #13029 04-14 opened/04-18 merge 时刻反推 release 日。较晚的[厂商修补范围公告](https://github.com/NVIDIA/product-security/blob/main/2026/5840/5840.md)只支持 affected/fixed 对照，不作为本窗首发或安全充分性，不引漏洞操作。
- MCP：官方 [SEP 索引](https://modelcontextprotocol.io/seps)和[GitHub 标题窄查询](https://github.com/modelcontextprotocol/modelcontextprotocol/pulls?q=is%3Apr+created%3A2026-04-25..2026-05-02+SEP+in%3Atitle)。实际 GitHub search issues 参数 `repo:modelcontextprotocol/modelcontextprotocol is:pr created:2026-04-25..2026-05-02 SEP in:title`、`per_page=35`；HTTP 200、`total_count=7`、`incomplete_results=false`；多看 UTC 的 04-25 边界再按 BJT 去掉窗外，非全 PR。#2650 章程链接到早前 #2640，不是新协议；#2652 草案类型跟进早前 #2127，没新规范／算法；#2656 依赖升级不涉协议，安全信号只限依赖维护不採复现。在继续定点获取 #2672/#2669/#2668/#2652/#2650 初始 PR commits 时五个请求同时于 09:31:48Z 返回 HTTP 403、`x-ratelimit-remaining=0`，立即停止，不重试或替代。#2663 原 PR、初稿及窗内末稿的提交证据在该限制之前已成功取回。见正文 §5。
- [OpenReview](https://openreview.net/) 实际触发只来自已验 Daily 具名早稿与旧 W18 Edit-R1/ReVSI 等已有的身份/首公开证据，按对应日 §5 与冻结对象直接复用，未再跑普通会议全文索引，明确停止的 exact ID 不发送。Sakana 的三张会议博客已由作者指向的早年 arXiv ID 定点去重，不因会议新播报而尝试访问受限论坛。
- [MLSys](https://proceedings.mlsys.org/) 不把旧 AutoSP 作者原稿或已经有边界记录的日内具名日期请求扩大为新一届全量批次；按[05-01 日报 §5](../../../05/01/README.md#5-缺口与下一步)实际具名端点和限制处理。KServe stable 只复用旧发布/CRD/控制面实际证据；没从稳定版头条推另一个新的 llm-d 或 Gateway 子项目发布。
