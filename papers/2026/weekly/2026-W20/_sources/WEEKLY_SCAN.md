# W20 周频来源：原始字段、筛选与停止点

检查北京时间 2026-11-22；目标是 05-10～05-16 七个自然日。复用先前已有的官方 HTML/项目 JSON 响应、重取本周精确事件和必要受影响代码，未继承别周的筛选结果。发行优先读具体 tag 的 `released this` 及其 `relative-time datetime`，与签名、提交、PyPI 首个上传分别记录。官方活动提交史、普通 PR 或无日期出版目录不是本周发行队列。

## 机构目录、命中与排除

| 来源 | 实际索引切片、依据与停止点 |
| --- | --- |
| Mistral | [News](https://mistral.ai/news/) 可见 04-27 Workflows → 05-22 Vibe、Studio MCP。都在窗外；05-22 对 Medium 3.5 的说明不能倒填到本周。 |
| Ai2 | [Papers](https://allenai.org/papers) 是精选出版目录；[Latest o=18](https://allenai.org/research?o=18) 跨界 05-08 EMO → 05-13 AIMIP → 05-19 OlmoEarth。AIMIP 官方核心是气候模型基准与长期变暖外推，按当前科学应用暂缓范围排除；未遍历论文目录，历史 Papers 日期切片不足。 |
| Black Forest Labs | [Research](https://bfl.ai/research) 03-03 Self-Supervised Flow 到 09-22 FLUX 3 Action，当前刊登的四条带日文章无本周命中；不代替其它可变栏目和历史发布。 |
| Physical Intelligence | 用户明确停止，整源不请求、不重试、不改道、不委派；没有本窗覆盖断言。 |
| World Labs | [Research & Insights](https://www.worldlabs.ai/blog) 04-14 Spark streaming 3DGS → 06-03 world-model taxonomy；案例索引的 Magnific 标为 May 2026 且是使用现有 Marble 的工作流，不含新表示、生成机制或可比对照，不为排除项推造日期。 |
| SSI | [Updates](https://ssi.inc/updates) 可见使命／品牌内容，没有带日历史列表；不由此称本周无新研究。 |
| Reflection AI | 只查独立 [Blog](https://reflection.ai/blog)，2025-08-09 使命 → 2026-10-05 Beam 之间无目标目录卡；Newsroom 用户明确停止，未重试、替代、委派或读取其旧缓存。 |
| AMI Labs | [Updates](https://amilabs.xyz/updates) 可见 03-10 launch；单次融资／使命说明不能证明五月窗历史技术目录存在或零项。 |
| Thinking Machines | [Connectionism](https://thinkingmachines.ai/blog/) 2025-10-27 → 05-11 Interaction Models → 07-10。05-11 原文 DOI `10.64434/tml.20260511`，重点 `Our approach / The interaction model / Benchmarks`；作者指向的 [SGLang #19171](https://github.com/sgl-project/sglang/pull/19171) 支持 upstream 工作的身份，不替作者 serving 配置与发行日期。 |
| Prime Intellect | [Blog](https://www.primeintellect.ai/blog) 05-07 Lab／Ramp → 05-12 renderer → 05-14 nanoGPT → 05-18 General Agent，两原文均为本周新研究。METR 的 04-21 NanoGPT note 和 Prime 8 月大批测试不并入。 |
| Sakana AI | [Blog](https://sakana.ai/blog/) 05-09 Sparser/Faster/Lighter Transformer 前界、05-11 [工程成员访谈](https://sakana.ai/defense-swe-interview-2026/) 后续无当窗机制发布；后者是岗位与组织访谈，不提供可比较的模型训练、推理或 Agent 机制，亦不进入军用技术细节。官方组织公开的近邻资料不按 push 日期定公开，也不为 05-09 的项目自动扫描全 PR。 |
| Recursive | [Updates](https://recursive.com/updates) 的 05-13 公司／融资报道及 05-14 公司访谈（Recent Stories 卡），不等于训练算法或 kernel 实验的首公开。当前技术稿 [First Steps Toward Automated AI Research](https://recursive.com/updates/first-steps-toward-automated-ai-research) 的目录日期 06-11，留真实窗外；未用媒体报道补写机制。 |
| Mind Lab | [Updates](https://www.mindlab.im/updates) 04-30 Macaron-A2UI → 05-29 MinT Cookbook 跨窗；[MinT 技术报告](https://arxiv.org/abs/2605.13779v1) 的身份与原必要审阅以旧档 `Full Source Review / MinT` 冻结，不以 05-29 cookbook 替代旧稿技术证据，也不为直接去重而重扫 arXiv。 |
| Sand.ai | [官方组织](https://github.com/SandAI-org)、[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无公开 Releases；[MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) 02-28 v1.1.0 → 05-21 v1.1.1，目前边界内无正式 tag 命中；不扩为全组织提交／仓库事件都没有。 |
| EverMind | [EverMind Blog](https://evermind.ai/blogs) 现有 carousel、部分日期混排的技术/教程卡，只按日期筛本窗；[EverOS Releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 最早公开正式 tag v1.0.0 `06-06T05:50:36Z`，不存在五月已证的软件发布。两入口不能推出更早草稿未存在。 |
| METR | [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/) 与具名 [self-report](https://metr.org/blog/2026-05-11-ai-usage-survey/)；Research 最近相关 05-08 task substitution → 05-11 survey → 05-19 风险报告；Notes 从 04-21 NanoGPT 到 05-19，二者分栏。05-08 理论不是 05-11 的调查观测，05-19 不作为本周结果。 |

## 软件发行相邻边界

以下所有短 UTC 日时皆属 2026 年；用 BJT 日切旧窗口。为防止误把补丁中的任意标题当贡献，正文只采确证的影响面；不从测试计划、模型上新或 tag 存在推运行/性能成功。

| 来源 | 实际分页、精确 tag／artifact 和结论 |
| --- | --- |
| PyTorch | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.11.0 `03-23T18:38:28Z` → [v2.12.0](https://github.com/pytorch/pytorch/releases/tag/v2.12.0) `05-13T17:38:06Z`（05-14 BJT）→ v2.12.1 `06-18T00:41:17Z`。精读 Backwards Incompatible Changes 及 [#175330](https://github.com/pytorch/pytorch/pull/175330)、[#175699](https://github.com/pytorch/pytorch/pull/175699)；版本中大量新 dtype、后端、普通测试修订不作逐项审阅。 |
| Megatron-LM | [p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 26.04-alpha.rc2 `05-07T07:07:42Z` → Core v0.17.1 `05-28T20:31:44Z`（05-29 BJT）；不把不同版本线改成相同 tag。 |
| DeepSpeed | [p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) v0.19.0 `05-06T21:47:04Z` → [p1](https://github.com/deepspeedai/DeepSpeed/releases) v0.19.1 `05-27T13:19:47Z`；无本窗公开 release，非全 commit 否定。 |
| verl | [p1](https://github.com/verl-project/verl/releases) v0.7.1 `03-16T03:18:38Z` → v0.8.0 `06-01T11:24:51Z`。 |
| vLLM | [p2](https://github.com/vllm-project/vllm/releases?page=2): v0.20.1 `05-04T10:36:26Z` → v0.20.2 `05-10T07:37:57Z` → v0.21.0 `05-15T08:44:26Z` → v0.22.0 `05-29T10:28:13Z`。[PyPI](https://pypi.org/pypi/vllm/json) 0.20.2 首文件 `05-10T07:38:37.747796Z`，0.21.0 `05-15T00:08:22.496902Z`。0.20.2 源已有专档 [W19 原件指针](../../2026-W19/_sources/REUSE.md) 的原系列审阅，只纠正当前自然窗，保其原身份、不重分。tag 0.21.0 审 NIXL 反向复用/传输版本边界，不重审 367 个 commits。 |
| SGLang | [p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.11 `05-05T21:28:56Z` → [v0.5.12](https://github.com/sgl-project/sglang/releases/tag/v0.5.12) `05-16T18:23:23Z`（05-17 BJT）。[该包首个上传](https://pypi.org/pypi/sglang/0.5.12/json) `05-16T18:20:02.903122Z` 也于 05-17；分发与 release 均非本窗。 |
| Triton kernel language | [p1](https://github.com/triton-lang/triton/releases) v3.7.0 `05-07T22:19:06Z`（05-08 BJT）→ v3.7.1 `06-18T14:38:51Z`，不是 Triton Inference Server。 |
| FlashInfer | 0.6.11 稳定 tag `05-09T09:05:45Z` 在窗前。本周 GitHub [.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.11.post1) `05-13T01:12:36Z`、[.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.11.post2) `05-14T04:37:48Z`、[.post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.11.post3) `05-15T20:33:39Z`；[项目 PyPI](https://pypi.org/pypi/flashinfer-python/json) 对应首文件 `05-13T01:31:28.985786Z`、`05-14T04:57:30.250802Z`、`05-15T20:53:29.314257Z`，最后一项两入口皆为 05-16 BJT。读取 release 明链的三个 adjacent compare，.post1/3 核精确实现提交；.post2 记录切片所见 build/CI/add/revert 等不单独另立机制。 |
| NCCL | [p2](https://github.com/NVIDIA/nccl/releases?page=2) v2.30.4-1 `04-22T23:52:44Z` → [p1](https://github.com/NVIDIA/nccl/releases) v2.30.7-1 `06-04T22:33:08Z`；04-24 的独立 nccl4py 绑定并非本窗。 |
| Transformers | [p3](https://github.com/huggingface/transformers/releases?page=3): v5.8.0 `05-05T16:52:21Z` → [v5.8.1](https://github.com/huggingface/transformers/releases/tag/v5.8.1) `05-13T03:21:23Z`、[PyPI](https://pypi.org/pypi/transformers/json) `05-13T03:21:52.876933Z` → v5.9.0 `05-20T14:12:54Z`。5.8.1 `cc832f9` 与旧档原章节精确同件；DeepSeek V4 integration/CSA mask、continuous batching fatal-error 和 weight converter regex 均是其具名修正，不另计训练模型机制。不触达受限 HF Papers #42894。 |
| KServe | [p2](https://github.com/kserve/kserve/releases?page=2) v0.18.0 `04-29T18:14:59Z` → [p1](https://github.com/kserve/kserve/releases) v0.17.1 `05-21T15:30:23Z`，展示次序按发行而非版本大小；本窗无公开发行，不由此扩大查 llm-d/Kubeflow。 |
| Ray | [p2](https://github.com/ray-project/ray/releases?page=2) ray-2.55.1 `04-22T20:24:41Z` → [p1](https://github.com/ray-project/ray/releases) ray-2.56.0 `06-29T20:32:55Z`。 |
| MCP | [Protocol Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2025-11-25 `2025-11-25T21:17:42Z` → 2026-07-28-RC `05-29T12:51:22Z`；[SEP 索引](https://modelcontextprotocol.io/seps) 当前状态不会倒填五月；本窗提案修订见下。 |

## 实际触发与复核切片

- MCP：沿公开 SEP 发生的兼容性纠错做代理外审。公开 GitHub issues search `repo:modelcontextprotocol/modelcontextprotocol is:pr created:2026-05-09..2026-05-16 SEP in:title`、`per_page=35`（多取 UTC 前界后按 BJT 截窗），HTTP 200、`total_count=3`、`incomplete_results=false`；完整三条 #2716、#2725、#2730，非所有 PR 或 Discussion。#2716 `05-12T17:28:28Z` 开草案，给 unsupported version 专用可判别错误，随后 `05-20T17:38:45Z` 关闭（05-21 BJT），不记为本周稳定规范。#2725 `05-15T00:39:24Z` 开、`05-15T18:55:09Z` 关闭，属于现存 MRTR 的区分字段澄清和例子修正，不把当时 draft 当稳定 wire contract；缺失字段属于后兼容分支，不编码为新增常态。#2730 `05-15T19:06:29Z`（05-16 BJT）开；精确文件改的是 SEP-2260 Final 状态等文档，说明现有测试 harness 无法主动测 standalone sampling 违规，不据状态推 conformance；原规则不作为技术首发重计。W18 #2672/#2669/#2668/#2652/#2650 exact commit-history 的 403 quota 停止继续生效，没访问、重试、镜像或委派。
- TensorRT-LLM 是旧周报具名比较触发。[v1.3.0rc14](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc14) `05-07T05:55:19Z` → [v1.3.0rc15](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc15) `05-21T14:27:58Z`，另见 p2 的 rc16；未见目标窗 RC/稳定发行。Kubernetes 和 NVIDIA 旧稿各已冻结其精确官方博客/文档/版本，不从新的命名扩开云平台/仓库漫扫。
- OpenReview 由 [05-16 Daily §5](../../../05/16/README.md#5-缺口与下一步) 的具名 14553 早稿日期与 14779 已排除证据触发，只复用现有停止点及原件，不重请求任何受限 exact OpenReview 或扩大会议批次。其余没有实际新一届主题发布或本周机制材料需要，未遍历按需源；旧档 HF 推荐流和通用索引亦不是本周扫描来源。

版本兼容、声明正确性及正式发布按原件而非标签进入初筛；Sakana 访谈、Recursive 公司新闻、Ai2 气候基准、SGLang 的时区排除、MCP Final 非首发与 5.8.1 重复分别覆盖不同关闭原因。需要独立复核者分别核这类排除样本与所有候选，而非接受这里的过程作为验收。
