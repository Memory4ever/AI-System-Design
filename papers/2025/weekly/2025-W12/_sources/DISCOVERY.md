# 2025-W12 来源、去重与准入

- 北京时间来源窗 2025-03-16 至 2025-03-22（含首尾），UTC `[2025-03-15T16:00:00Z, 2025-03-22T16:00:00Z)`；03-23 是汇编日。仅 W12 作者可写目录；不创建 Daily，不动 Books、索引与 Learning State。
- 当期用户授权明确延续暂停：未访问腾讯混元或替代源，不用 arXiv Catchup，不将日级访问限制改称已覆盖。不扫描暂停的 AI for Science。对可能伴随攻击、武器或双用生物途径的内容不作操作性筛选摘录，只保留必要非操作性处置。
- `git show 2040758:papers/2025/weekly/2025-W12/README.md` 只读作身份线索。旧窗 03-17～03-23，不继承其 110 个统计、候选归属、旧评分、正文可用性或验收标签。重点反查五个旧版原件请求、Dynamo、SGLang、METR、三个具名版本。统一按精确当窗事件，而非提交日期、旧作者声明、后出最新版或包上传决定。

## 日级复用与停点

七份均逐份核对路径、标题、来源日前一日为单日窗口、状态完成、§6 独立非作者通过。下表链接直达来源记录和独立证据；不将七份 §3 相加或重列。

| 来源日 | Daily / 来源 / 独立复核 | 有界停点 |
| --- | --- | --- |
| 03-16 | [03-17 Daily](../../../03/17/README.md) · [来源及证据](../../../03/_sources/daily-20250317/DISCOVERY.md) · [独立](../../../03/_sources/daily-20250317/INDEPENDENT.md) | 普通 arXiv 空档；ERNIE 4.5/X1 当日发布和千帆接口已筛除为缺实质机制，4.5 后期技术报告不借入；智谱、百度、MiniMax 历史目录缺口不抹掉。 |
| 03-17 | [03-18 Daily](../../../03/18/README.md) · [来源](../../../03/_sources/daily-20250318/DISCOVERY.md) · [证据](../../../03/_sources/daily-20250318/EVIDENCE.md) · [独立与三处 POST](../../../03/_sources/daily-20250318/INDEPENDENT.md) | Causal Abstractions 的 OpenReview 更早同核版本、EPO v2 全零处理、CSD 日期冲突各保独立重开条件；Google/Meta 夹窗切片、Seed FlexWorld 固定稿和仓发布缺口仍局部。 |
| 03-18 | [03-19 Daily](../../../03/19/README.md) · [来源与具名日期](../../../03/_sources/daily-20250319/DISCOVERY.md) · [独立与 POST](../../../03/_sources/daily-20250319/INDEPENDENT.md) | Google Pubs 无完整日边界；DeepSeek 429 不重试；DAPO 早公开线索与 CAKE 限制不靠旧周稿裁决；FlexWorld 在这份 Daily 的实际原件与判断可用。 |
| 03-19 | [03-20 Daily](../../../03/20/README.md) · [来源](../../../03/_sources/daily-20250320/DISCOVERY.md) · [证据](../../../03/_sources/daily-20250320/EVIDENCE.md) · [独立与 POST](../../../03/_sources/daily-20250320/INDEPENDENT.md) | vLLM v0.8.0 已审并写入 Ch50；DAPO 复用在先正文判断；Frontier Red Team 只保已定命题与日期冲突隔离。[日源限制](../../../03/_sources/daily-20250320/SOURCE_LIMITS.md)不改状态。 |
| 03-20 | [03-21 Daily](../../../03/21/README.md) · [来源](../../../03/_sources/daily-20250321/DISCOVERY.md) · [证据](../../../03/_sources/daily-20250321/EVIDENCE_2.md) · [独立与 POST](../../../03/_sources/daily-20250321/INDEPENDENT.md) | Seed 216 的链接版本不固定，TokenSim 不将后来 artifact 计当窗；OpenReview 验证限制不重试。未见对 vLLM v0.8.1 发行差额的已审证据。 |
| 03-21 | [03-22 Daily](../../../03/22/README.md) · [来源](../../../03/_sources/daily-20250322/SOURCES.md) · [证据](../../../03/_sources/daily-20250322/EVIDENCE.md) · [独立与 POST](../../../03/_sources/daily-20250322/INDEPENDENT.md) | 具名 workshop 早期同版日期、Think Tool、具名 Repo/Ops 限制仍按原记录；不重扫机构、论坛或仓 PR；Ray、MCP SDK 和 Transformers 正式版本机制未在日级入选。 |
| 03-22 | [03-23 Daily](../../../03/23/README.md) · [来源](../../../03/_sources/daily-20250323/SOURCES.md) · [发现及证据](../../../03/_sources/daily-20250323/DISCOVERY.md) · [独立](../../../03/_sources/daily-20250323/INDEPENDENT.md) | vLLM v0.8.1 只核身份、因发行日在前一来源日未深审，不是重复审阅；TensorRT-LLM 只核当日已见的 03/22 说明；SeedVR 稿卡及其旧家族见当日去重。普通 arXiv 空档。 |

## 首批送审

首批已在对话发给主线，独立校准结果另记。当前只记录作者准入/排除，不冒用独立身份。范围是本周首次处理的发布差额，日期取各 GitHub 正式 release HTML 发布字段，不取 tag 指向提交时间；实际包上传（见下节）仅为发掘和侧证。

| 事件 | 发布字段（UTC → 北京自然日） | 拟采用 / 代表排除 |
| --- | --- | --- |
| [vLLM v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0) | `2025-03-18T17:52:20Z` → 03-19 | 主线 V1 默认与逐请求评分缓存读取资格已由 03-20 Daily 独审、Ch50 写后通过；重复不入 §3。 |
| [vLLM v0.8.1](https://github.com/vllm-project/vllm/releases/tag/v0.8.1) / [#15114](https://github.com/vllm-project/vllm/pull/15114) | `2025-03-19T17:40:43Z` → 03-20 | 拟准入：嵌套张量未下钻导致多模态预处理缓存的容量记账失真；独立于 KV 读旁路。逐一比对 release 的正确性信号，不把整个补丁升成一个泛化机制。 |
| [Ray 2.44.0](https://github.com/ray-project/ray/releases/tag/ray-2.44.0) / [#50778](https://github.com/ray-project/ray/pull/50778.diff) | `2025-03-21T05:15:10Z` → 03-21 | Beta 标签、`<50 us` 宣传不是新证据；精确差分已定位张量重建目标从旧路径默认行为改为可指定的设备契约，另审类型、读写和 CPU/NCCL 边界。 |
| [MCP Python SDK v1.5.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.5.0) | `2025-03-21T11:44:43Z` → 03-21 | 排除“协议升级”推断：[#312](https://github.com/modelcontextprotocol/python-sdk/pull/312.diff) 是挂载已有 SSE ASGI 应用；`cwd`/stderr 是子进程封装；[#327](https://github.com/modelcontextprotocol/python-sdk/pull/327.diff) 的 stdio 环境合并另核，不把 SDK 版本当协议版本。release 尾部链接显示旧版本区间，不将它用于定版。 |
| [Transformers v4.50.0](https://github.com/huggingface/transformers/releases/tag/v4.50.0) / [#35996](https://github.com/huggingface/transformers/pull/35996.diff) | `2025-03-21T13:40:28Z` → 03-21 | 拟准入：TP 初始化分片从整模加载之后进入模块加载路径，不能宣称任意架构或聚合内存无峰值。另查 [#35029](https://github.com/huggingface/transformers/pull/35029.diff) 确定跨词表采样实际分支和适用边界；模型并入月版、量化注册 decorator 与普通修复不自动入选。 |

## 每周主源：实际入口与停止位置

对 GitHub 发行页检查真实的 `relative-time` 发布字段；只有提交字段/只有 tag 时如实降为辅助，不偷换成官方发行时刻。官方发行 API 本次 403，未重试；直接公开 release/tag HTML 和维护者发布原件是独立入口。PyPI JSON 只检查 02-25～04-13 UTC 首件以辨近窗版本，再定点官方原件。

| ID | 检查到哪里 | 结果及限制 |
| --- | --- | --- |
| SRC-MISTRAL | [News 历史切片](https://mistral.ai/news/?search=AI+models) 03-06 OCR → 03-17 Small 3.1 → 04-09 RAG Judge；打开 [03-17 作者原件](https://mistral.ai/news/mistral-small-3-1/)、[型号年表](https://legal.mistral.ai/ai-governance/models/mistral-small-3/) | 同窗 Small 3.1；单独判模型发布材料，不借 Transformers 月版做同一模型首次归属。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)核历史身份页；[Research 历史页](https://allenai.org/research?o=81)夹窗相邻 03-13／03-26；[03 月 Newsletter](https://allenai.org/newsletters/2025-03-newsletter)核 OLMoE iOS 为更早已经官宣 | 已检查上述主线公开选录；Papers 年份或 Newsletter 月份不定日，不承诺机构全刊。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)技术列表至 05-29 Kontext；[Blog](https://bfl.ai/blog)及公开站点 03-16～03-22 日期窄查，复开 [01-16 Fine-tuning](https://bfl.ai/blog/25-01-16-finetuning)／[05-29 Kontext](https://bfl.ai/blog/flux-1-kontext)夹近边 | 未检出本窗实质研究；当前索引看不到已移除历史项。 |
| SRC-PHYSICAL-INTELLIGENCE | [官方研究年表](https://www.pi.website/)底部 02-26 Listen and Think Harder → 04-22 π0.5 | VLA/闭环所查切片无当窗条目。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog)从 2024-12-02 Generating Worlds 至 2025-09-16，核 Research 和 News；略过无关采访 | 列表无同窗技术件。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2024-09-04 → 2025-07-03 | 官方可读更新夹窗，无技术件；不代全组织成果。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom)及 03 月具名公开检索，确认当前站展示后出的技术稿 | 限当前列表和窄查；未恢复可夹日的当期网站全文，不能断言没有早期技术发布。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)可读的官方启动 2026-03-10 | 该来源本窗尚未启动，不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)底部可见开篇技术文 2025-09-10 | 登记的技术刊物后出，不适用；不代创始成员更早的个人论文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-28 公告 → 04-15 INTELLECT-2，核近窗作者站窄查 | 目录未检出同窗训练/rollout 技术件。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)查 TAID 之后的 3 月段，定点官方域内日期检索 | 近窗公司消息和其他领域事件不进入项目机制；不采暴力、攻击场景内容。 |
| SRC-RECURSIVE | [主页](https://www.recursive.com/)及 [Updates](https://recursive.com/updates)当前 Recent Stories | 未见可夹日的当期技术目录；不能由目前最早条目推断整窗历史。 |
| SRC-MIND-LAB | [入口](https://macaron.im/mindlab)跳转 [Publications](https://www.mindlab.im/publications)，读到目录尾 | 目前可见论文晚于本窗；只在可定日的同期作者原件到达时扩覆盖，不断言未知早期目录。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1 README](https://github.com/SandAI-org/MAGI-1)首个公开权重/代码记 04-21、[MagiAttention README](https://github.com/SandAI-org/MagiAttention)首发记录 04 月 | 这两个登记工件在本窗尚未公开；不据此排除团队成员此前的论文。 |
| SRC-EVERMIND | [EverMind 当期登记入口](https://evermind.ai/)当前论文入口及具名日期检查 | 当前可见范围没有近窗原页；未见可确证组织起点的当期目录，不能当作完整排除。 |
| SRC-METR | [Research](https://metr.org/)定点至 [03-19 原始发布](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)和 [精确 v1](https://arxiv.org/pdf/2503.14499v1)；原页现有 TH1.1/TH1.0 选项明确分开 | 当窗独立事件；不拿动态更新榜或风险类附录当此版证据。 |
| SRC-PYTORCH | [2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) UTC 01-29T17:18:54Z → [2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) UTC 04-23T16:16:06Z；定点 [GTC 索引](https://pytorch.org/blog/pytorch-at-gtc/)与 [SGLang 公告](https://pytorch.org/blog/sglang-joins-pytorch/) | 无同窗 PyTorch 稳定版；03-19 SGLang 加入是生态事实；不以会议目录推断功能可用。 |
| SRC-MEGATRON-LM | [0.11.0 tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.11.0)／[0.12.0-rc2 tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.0rc2) HTML 仅见后来的提交展示，0.11.0 包首件 UTC 03-14T21:15:28.878496Z；[正式 0.12.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.0) 05-06 | 可定位工件不在窗，现有稳定发布记录未见本窗；不能从并非发布字段的 tag 日期推完备。 |
| SRC-DEEPSPEED | [0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4) 02-20 → [0.16.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.5) UTC 03-27T21:47:06Z / 北京 03-28 | 夹窗稳定版无当窗件；不把普通提交升成 release。 |
| SRC-VERL | [0.2](https://github.com/verl-project/verl/releases/tag/v0.2) 02-15 与 [release 入口](https://github.com/verl-project/verl/releases)；[分发 0.3.0.post0](https://pypi.org/pypi/verl/0.3.0.post0/json)首件 03-30 | 本次工具读旧入口未得 0.3.0 独立正文，分发时间为线索；若有近窗具体训练数据流变化，需定版维护者原件。 |
| SRC-VLLM | [v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)→[v0.8.1](https://github.com/vllm-project/vllm/releases/tag/v0.8.1)→[v0.8.2](https://github.com/vllm-project/vllm/releases/tag/v0.8.2)；逐 tag 分开 | 两个窗内正式版，前者复用 Daily，后者查本周尚未处理差额。 |
| SRC-SGLANG | [v0.4.4.post1](https://github.com/sgl-project/sglang/releases/tag/v0.4.4.post1)→[v0.4.4.post2](https://github.com/sgl-project/sglang/releases/tag/v0.4.4.post2)，标签页各见对应提交、包首件 03-14/03-27；[03-19 PyTorch 原公告](https://pytorch.org/blog/sglang-joins-pytorch/) | 未定位同窗发行；加入生态未披露一个可由该事件归因的新机制。 |
| SRC-TRITON-LANGUAGE | [v3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0)／[v3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0) tag 与官方 [RELEASE.md](https://github.com/triton-lang/triton/blob/v3.3.0/RELEASE.md)，包记录夹边 01-22／04-09 | 检查 kernel language，不混 NVIDIA Triton Inference Server；未定位同窗发行。 |
| SRC-FLASHINFER | [v0.2.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.3) 03-11 → [v0.2.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.4) 03-29 | 两次正式 release 夹窗，未定位同窗工件。 |
| SRC-NCCL | [2.26.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.2-1) UTC `2025-03-12T20:46:21Z`，北京 03-13；[分发旁证](https://pypi.org/pypi/nvidia-nccl-cu12/json) 04-08 post1 为后出 | 不把 Ray transport 端点语义当作 NCCL 库的新 release。 |
| SRC-HF-TRANSFORMERS | [v4.50.0](https://github.com/huggingface/transformers/releases/tag/v4.50.0)及相关模型 tag 路由、[v4.50.1](https://github.com/huggingface/transformers/releases/tag/v4.50.1)为后版 | 主线仅认具名机制/纠错；定版分支优先于最新版文档。 |
| SRC-KSERVE | [0.15.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc1) UTC 03-07T16:01:32Z / 北京 03-08 → [正式 0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) 03-31 | 夹窗之内没定位到正式发行；不以候选版开始日期代稳定功能。 |
| SRC-RAY | [2.43.0](https://github.com/ray-project/ray/releases/tag/ray-2.43.0)→[2.44.0](https://github.com/ray-project/ray/releases/tag/ray-2.44.0)→[2.44.1](https://github.com/ray-project/ray/releases/tag/ray-2.44.1) | 当前窗 2.44.0，定点核 Compiled Graph、Ray Serve 的部署调用边界，不把独立组件发行日合并。 |
| SRC-MCP | [协议 release 列表](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)紧邻 2024-11-05 和 2025-03-26；[Python SDK v1.5.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.5.0)为独立事件 | 仅 SDK 同窗；Streamable HTTP 规范不能倒写。 |

## 按需与表外

| ID | 实际触发与边界 |
| --- | --- |
| SRC-JAX | 旧稿带具名 release，实际打开 [v0.5.3](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.3) `2025-03-19T18:20:32Z` / 北京 03-20。支持用户对负下标假设加约束、另有不放回采样；无可采的大模型规模/性能归因；记为局部编译选项，不列周候选。 |
| SRC-TENSORRT-LLM | 复用 [03-23 Daily 定点](../../../03/_sources/daily-20250323/DISCOVERY.md#具名线索和代表排除)，另以 [v0.18.0 正式版](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.18.0) 04-02、其正式版明确不含早期 dev 特性、[3 月 nightly 分发线索](https://pypi.org/pypi/tensorrt-llm/0.19.0.dev2025031800/json)与 Dynamo tag 的 backend 支持范围分档。还缺与 near-window wheel/digest 对应的作者新机制或兼容说明；不把预告、占位或包日期当正证。 |
| SRC-KUEUE | 由推理、训练平台发布差额窄查，定位 [v0.11.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.0) `2025-03-20T10:33:24Z`、[#4171](https://github.com/kubernetes-sigs/kueue/pull/4171.diff) 和 [#4418](https://github.com/kubernetes-sigs/kueue/pull/4418.diff)：核拓扑内抢占是否同时检查实际域余量，不用总 GPU 配额代替放置可行性。 |
| SRC-GATEWAY-INFERENCE / SRC-LLM-D | 因 Dynamo、KServe 的部署边界核 [Gateway 发行入口](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases)、[llm-d 项目](https://github.com/llm-d/llm-d)，未见本批具名工作所需的当窗同机制公告；不拿后来的 K8s 路由实现印证 Dynamo v0.1.0。 |
| SRC-DEEPEP / SRC-DEEPGEMM | 因 GTC、vLLM V1 的 MoE 支持定点开 [DeepEP](https://github.com/deepseek-ai/DeepEP)、[DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)具名线索，不从后期 repo README推本周已经集成，未定位需要新增审阅的当周 owner 事件。 |
| SRC-A2A | 因 MCP SDK 协议身份定点核 [A2A 正式发布](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)是 04-09，以窗外隔离。 |
| SRC-OPENREVIEW | 复用 03-18、03-19、03-21、03-22 的具名早稿/日期/访问限制；[ICLR 2025 日历](https://iclr.cc/Conferences/2025/CallForPapers)不是单一根帖公开时标。未对已限制的论坛再重试，不扫描全会议投稿。 |
| SRC-MLSYS / SRC-USENIX | [MLSys 2025](https://mlsys.org/Conferences/2025)与 [NSDI 25 正式程序](https://www.usenix.org/conference/nsdi25/technical-sessions)只核发布批次是否触发；本周无已定点需重开的对应会件，不扩目录。 |
| SRC-MLCOMMONS / SRC-STANFORD-CRFM / SRC-LM-EVAL-HARNESS | GTC／METR 评估线索仅核 [MLPerf Inference v5.0 官方结果](https://mlcommons.org/2025/04/mlperf-inference-v5-0-results/)窗后、[HELM](https://crfm.stanford.edu/helm/) 未定位本窗协议变更、[LM Eval Harness v0.4.8](https://github.com/EleutherAI/lm-evaluation-harness/releases/tag/v0.4.8)窗前；不因某个 benchmark 同名而继承可比性。 |
| SRC-LLAMA-CPP / SRC-TORCHTITAN / SRC-KUBEFLOW | 当前无需要正式检查的具名当窗 release、会议或实现触发。不扫日常构建、常规 commits 或测试 PR。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v0.1.0) | GitHub 首发字段 `2025-03-18T03:37:26Z` / 北京 03-18；另读同期 [NVIDIA 技术文](https://developer.nvidia.com/blog/?p=95274)与[初始 tag](https://github.com/ai-dynamo/dynamo/tree/v0.1.0)，不是 1.x 文档或未发布 Planner。 |

## 访问边界

既有日级机构缺口、具名稿件与 Books 的原判断以实际 §5/§6 原件为复用边界，不重定日期。允许的重开是 `机构 + 对应日期 + 可定日官方目录/同核原件`，或具体同版修订反证，而不是重抓四到七份 Daily。后列周源的覆盖同样仅为所查入口与主题；不存在用空响应证明零候选的逻辑。MCP SDK、Ray、Transformers 的包上传日期没有被用于代替发行原件。

## 旧稿具名补查与日期恢复

只恢复五个具名旧稿及 METR，不重取每日分类全榜。公告下界使用当期 [arXiv 日程和发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，3 月纽约为 EDT，17/18/19/20 日提交截止 18:00Z；当日 20:00 EDT 的公告下界是次日 00:00Z。DataCite exact DOI 查询实读 `relationships.client.data.id=arxiv.content`、`state=findable`、`registered`；表内登记作为最晚界，不当作实际公告时刻。未用 `created`。校对精确标题和 v1 唯一身份，以下各自可能区间两端都落同一北京日报来源日。

| 家族 | v1 提交 UTC | 同版公告下界 UTC / [DataCite](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 上界 UTC | 北京日及原件处置 |
| --- | --- | --- | --- |
| [RSD](https://arxiv.org/abs/2503.13358v1) | 03-17 16:44:08 | 03-18 00:00 / [03-18 04:06:51.000](https://api.datacite.org/dois/10.48550/arXiv.2503.13358) | 03-18；[v1 HTML](https://arxiv.org/html/2503.13358v1)已渲染本稿 §§3–4、附录 F，不再挂旧 PDF 阻塞。 |
| [METR](https://arxiv.org/abs/2503.14499v1) | 03-18 17:59:31 | 03-19 00:00 / [03-19 02:31:14.000](https://api.datacite.org/dois/10.48550/arXiv.2503.14499) | 03-19；同日厂商（作者组织）发布与报告同家族，不计两件。 |
| [TULIP](https://arxiv.org/abs/2503.15485v1) | 03-19 17:58:57 | 03-20 00:00 / [03-20 02:17:00.000](https://api.datacite.org/dois/10.48550/arXiv.2503.15485) | 03-20；[v1 HTML](https://arxiv.org/html/2503.15485v1) §§3–4、Table 5 可读，不需要借用 v2。 |
| [VideoRFSplat](https://arxiv.org/abs/2503.15855v1) | 03-20 05:26:09 | 03-21 00:00 / [03-21 02:02:37.000](https://api.datacite.org/dois/10.48550/arXiv.2503.15855) | 03-21；[v1 HTML](https://arxiv.org/html/2503.15855v1)是对应原文而不是旧稿所见 author response；不用后出的出版稿补边界。 |
| [TokenBridge](https://arxiv.org/abs/2503.16430v1) | 03-20 17:59:59 | 03-21 00:00 / [03-21 02:16:29.000](https://api.datacite.org/dois/10.48550/arXiv.2503.16430) | 03-21；[v1 HTML](https://arxiv.org/html/2503.16430v1)方法、对照与限制可读。v2 在 03-22 提交、落周末队列，不倒挂进本窗或重复评分。 |
| [Judge Anything](https://arxiv.org/abs/2503.17489v1) | 03-21 18:59:20（已过 Fri 14:00 EDT） | 03-25 00:00 / [03-25 03:05:26.000](https://api.datacite.org/dois/10.48550/arXiv.2503.17489) | arXiv 为 03-25，窗外；项目页/仓目前未确证本窗更早同核正文。旧稿的 03-21 是提交标签，不沿用，也不另领日期。 |

其他具名交叉查漏：旧稿 Google private prediction 的 [2407.12108](https://arxiv.org/abs/2407.12108v1) 已是 2024 原始机制，后来机构文章的转载/讲解不构成同一机制的 W12 首发；[03-17 Daily 的 Google 读片](../../../03/_sources/daily-20250317/DISCOVERY.md#机构来源实际切片)和 [03-23 Google/FAIR 边界](../../../03/_sources/daily-20250323/SOURCES.md#局部可读和外部边界)仍保持实际历史局限。NVIDIA GR00T N1、NeMo 训练/Curator 不是 Dynamo 的另一个名字，分别复用 03-19／03-20 日报，不重复收录。Mistral Small 3.1 的视觉能力、128k 与模型总体比较已经核厂商原说明，未有隔离视觉分支、上下文扩张和训练变化的有用对照，不从产品更新立一个机制候选；HF 同模型并入月版亦不重复。
