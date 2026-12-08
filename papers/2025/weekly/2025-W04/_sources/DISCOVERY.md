# 2025-W04 来源与首批准入校准

检查开始：2026-12-08，北京时间。周日汇编日 2025-01-26，来源窗为北京时间 2025-01-19～2025-01-25（UTC `2025-01-18T16:00:00Z` 至 `2025-01-25T16:00:00Z`，右端不含）。本页保留首轮查询、首批准入与初始止点；后续的独立校准、精确版本及日期恢复见 [EVIDENCE](./EVIDENCE.md)，当前处置以 [V3 正文](../README.md) 为准。

## Daily 复用

逐份核对了 V3 标题、实际窗口、`完成`、`§6` 的复核身份和结论；增量使用最后的书面处置，不继承较早的未决标签。候选、证据和 Books 采用边界留在相应 Daily 的 §3～4 及其附件。复用不将七份候选数相加，也不将已处理事件重新列为本周候选。

| 报告日及验收 | 该份实际覆盖（BJT） | 原始记录 |
| --- | --- | --- |
| [01-20](../../../01/20/README.md#6-复核)，通过 | 01-19 | [发现](../../../01/_sources/daily-20250120/DISCOVERY.md)；开放机构旧档与缺名的 arXiv 日档保留，不从休刊或空登记推出无公开。 |
| [01-21](../../../01/21/README.md#6-复核)，通过 | 01-20 | [发现及日榜差分](../../../01/_sources/daily-20250121/DISCOVERY.md)；保留 R1、Kimi 在先作者稿和补证四家族。 |
| [01-22](../../../01/22/README.md#6-复核)，通过 | 01-21 | [发现](../../../01/_sources/daily-20250122/DISCOVERY.md)；Qwen 全批均衡与 UI-TARS 的作者事件，不把同家族 arXiv 归档后二次计数。 |
| [01-23](../../../01/23/README.md#6-复核)，通过（含 Zep 差分） | 01-22 | [发现和差分](../../../01/_sources/daily-20250123/DISCOVERY.md)、[证据](../../../01/_sources/daily-20250123/EVIDENCE.md)；保留 Zep 发布期作者 PDF，不用 01-27 arXiv 日期重赋。 |
| [01-24](../../../01/24/README.md#6-复核)，通过 | 01-23 | [发现](../../../01/_sources/daily-20250124/DISCOVERY.md)、[证据](../../../01/_sources/daily-20250124/EVIDENCE.md)；旧稿日期不同的例子包括 R1、Kimi、Operator 及 OpenReview 根帖。 |
| [01-25](../../../01/25/README.md#6-复核)，通过 | 01-24 | [发现](../../../01/_sources/daily-20250125/DISCOVERY.md)；Operator/Computer-Using Agent 是该日报已验收事件；没有因官页日签再放回 01-23。 |
| [01-26](../../../01/26/README.md#6-复核)，通过 | 01-25 | [发现](../../../01/_sources/daily-20250126/DISCOVERY.md)；不把未恢复的机构老档记为零命中。 |

继承授权排除：`SRC-TENCENT-HUNYUAN` 整源，及 Daily 指定不访问的 Google/OpenReview 家族。在本周未访问、不使用替代入口，不据此判断技术或日期；非材料恢复任务。未用 arXiv Catchup。Daily §§2、5 载有其他机构所缺的具体日档；本轮仅接具名线索，不重扫日组。

## 首批发出校准

| 处置 | 身份与原件 | 实际判断 |
| --- | --- | --- |
| 拟准入，待校准 | [INTELLECT-MATH](https://www.primeintellect.ai/blog/intellect-math)，官方标 2025-01-21 | 原方案由基础策略直接进入在线 RL，低质量 rollouts 可能耗掉更新前预算；作者用验答的合成推理轨迹初始化再 RL，值得核验达同一任务准确率的后续训练代价与输出长度变化。检查 SFT/造数是否计入、对照是否等预算，跨地域训练段只是展望。没有在七份日报候选中找到该材料。 |
| 拟准入，待校准 | [Transformers v4.48.1](https://github.com/huggingface/transformers/releases/tag/v4.48.1)，`2e752ea`、`2025-01-20T16:36:05Z` → BJT 01-21；[#35651](https://github.com/huggingface/transformers/pull/35651) | 只纳入梯度累积纠错。Trainer 与模型/自定义 loss 的归一化责任不清会改变一次更新，PR 说明仅在模型不接收 loss kwargs 且无自定义 loss 时走 fallback。PR 对照中人为关闭分支标记，不能因此说所有接收 kwargs 的模型都消费了 token count；核发版 diff 和评论反例，按纠错例外审阅，不把同版 Phi/Moonshine 修复算机制。 |
| 排除（窗外） | [Codestral 25.01](https://mistral.ai/news/codestral-2501/) | 官方文章为 01-13；模型和部署定位相关，但不能挪入本周。 |
| 排除（发布流程本身） | [Triton v3.2.0 标签](https://github.com/triton-lang/triton/releases/tag/v3.2.0)，`9641643` | 标签核心说明仅涉及 PyPI promotion，不能从该文本推出编译机制，也不能把 3.2.0 的全部版本差异当作噪声关闭。实质版本差异另续查。 |

## 每周源实际止点

下列“切片”只表示已打开并核对的范围，不等于全站或全部历史 RFC 已审。日期级原字段保留来源口径；有明确 UTC 字段时使用北京时间换算。整理顺序沿注册表。

| 来源 | 已查入口与止点 | 发现及未完边界 |
| --- | --- | --- |
| SRC-MISTRAL | [News 研究切片](https://mistral.ai/news/?category=Research) 的 01-13 Codestral、01-16 产品条目与 01-30 Small 3；[发布说明](https://docs.mistral.ai/resources/release-notes/2025-01-13-codestral-2501-release) | 具名邻项窗外；不遍历全部机构材料。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)、[历史 Research 切片](https://allenai.org/research?o=81) 的 01-21 ScholarQA 至 01-30 Tülu 405B；[1 月 Newsletter](https://allenai.org/newsletters/2025-01-newsletter) | [ScholarQA](https://allenai.org/blog/ai2-scholarqa) 有当窗证据优先的组织设计与官方所报长延时/偏题反侧；所链代码及语料规模有 03-05 更新，勿回填。[EMNLP 2024 ArxivDIGESTables](https://aclanthology.org/2024.emnlp-main.538/) 已公开 schema/value 拆分与基准，排除为本周新机制；仅比较新发布的 RAG 问答流程。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见最早机制条目 FLUX.1 Kontext 2025-05-29；[官方早期发布](https://bfl.ai/blog/24-08-01-bfl)、[1/16 Fine-tuning API](https://bfl.ai/blog/25-01-16-finetuning) | 01-16 窗外；Research 当前目录覆盖不到目标周，尚不能断言早期完整公开。 |
| SRC-PHYSICAL-INTELLIGENCE | [Research 主页](https://www.pi.website/) 从 01-16 FAST 到 02-04 开放 π0/π0-FAST | 这两个独立事件都在窗外，不把预训练、权重和论文发布日期混用。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 到研究条目 2024-12-02 Generating Worlds，下一条相关为 2025-09-16 Bigger Worlds | 可见历史切片无窗内主题条目。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全部三条日期记录，从 2024-09-04 到 2025-07-03、2026-07-26 | 没有当窗材料；融资和组织更新不是机制。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 无 2025 条目；[News](https://reflection.ai/news) 跳转 Newsroom | 当前 Blog 不能证明目标周；需核早期官方 Asimov/Funding 发布边界或明确标历史覆盖限制。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 明载首次官方发布 2026-03-10 | 该公开发布源历史窗不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可见研究首端为 2025-09-10；[News](https://thinkingmachines.ai/news/) | 注册的 Connectionism 在目标周无可见条目；机构公开成立依据待补或注明不作成立时间推断。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 01-06、01-21、01-28，起止两条窗外 | 01-21 INTELLECT-MATH 已发校准；01-06 的科学用途不纳入该研究主线，01-28 TOPLOC 不移入。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 历史日期段，止于 01-15 与 01-30 两个锚 | 可见发布历史无窗内主题项；未独立扫全部 GitHub commit。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 可见首端 2026-05 媒体/2026-06 官方 GPU/模型研究 | 可见入口没有目标周记录；媒体日期不代正式成立证明。 |
| SRC-MIND-LAB | [原入口](https://macaron.im/mindlab) 跳新研究目录；[官方研究组介绍](https://macaron.im/mindlab/research/building-ai-that-learns-from-real-experience) 2025-12-01 | 该研究组公开源的启动在窗后。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1)、[MagiAttention](https://github.com/SandAI-org/MagiAttention) 指到 2025-04 可见 release | 不与 Jan 论文 `2501.12389` 仅凭 MAGI 名称合并，也不由四月 artifact 回推一月实现；该论文按具名旧稿线索检查。 |
| SRC-EVERMIND | [主页](https://evermind.ai/) 指 EverCore、EverOS；[EverOS 变更记录](https://github.com/EverMind-AI/EverOS/blob/main/CHANGELOG.md) 是后期实现 | 未拿到可定位目标窗的原始目录/发布史；不把其他组织 EverMemOS 文件自带版本日签认作本源公开日。 |
| SRC-METR | [Research](https://metr.org/research/) 查 01-31 Claude/o1 评估锚点及之前条目；[Updates](https://metr.org/blog/) 区分新闻 | 01-31 是公开日而非模型实际测试日，窗外。 |
| SRC-PYTORCH | [2.6 final RC 公告](https://dev-discuss.pytorch.org/t/pytorch-release-2-6-0-final-rc-is-available/2748) 与 [2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) | 01-17 19:37 UTC 是 BJT 01-18；正式发布 01-29 17:18 UTC 是 BJT 01-30。不可从配套 Triton 发布倒推 PyTorch 当周已转稳定版。 |
| SRC-MEGATRON-LM | [repo/release](https://github.com/NVIDIA/Megatron-LM/releases)，点查 [0.9.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.9.0)、[0.10.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.10.0) 与 [0.11.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.11.0) | 这三条早期精确标签的可见标签时间均为 2025-05-07；不能以其约束更早的包/开发记录。全量 PyPI JSON 超时，需定点早期包版本/相应发布或 RFC。 |
| SRC-DEEPSPEED | [v0.16.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3) `2025-01-21T22:30:14Z` → BJT 01-22；[精确 diff 范围](https://github.com/deepspeedai/DeepSpeed/compare/v0.16.2...v0.16.3) | 发布核心变更已读。以 ZeRO-3 leaf 的合并取参/release 同步 [#6694](https://github.com/deepspeedai/DeepSpeed/pull/6694) 为拟准入：同步在循环内会把设备工作堵住，需查实际依赖是否保留；另查 [#6803](https://github.com/deepspeedai/DeepSpeed/pull/6803) ZeRO-2 编译 graph break 等是否有独立实质增量。同版普通移植不因标签整体纳入。PR 页面抓取未成功，差分尚未闭合。 |
| SRC-VERL | [仓与发布](https://github.com/verl-project/verl/releases)；PyPI `verl` 日期序列最早近窗为 0.2 / 2025-02-15 UTC | GitHub `v0.1.0`、`v0.2.0` 精确 release 路由未恢复；包发布不能代仓的早期公开，需定位当年版本/训练数据流原件。 |
| SRC-VLLM | [v0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1) 2024-12-27、[v0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0) 01-27，PyPI `vllm` 的前后顺序相符 | 0.7.0 的 V1 和训练侧 sleep/wake 不移入本周；R1 引出的具名运行机制另核是否有当窗 RFC，不以模型可加载代新机制。 |
| SRC-SGLANG | [v0.4.1](https://github.com/sgl-project/sglang/releases/tag/v0.4.1) `2024-12-25T23:27:01Z`、[v0.4.2](https://github.com/sgl-project/sglang/releases/tag/v0.4.2) 01-27 标签、[原 MLA/DP Attention 说明](https://www.lmsys.org/blog/2024-12-04-sglang-v0-4/) | R1 能接已存在 MLA/DP 路径与新运行机制不是同一命题；包全量接口超时，不据此关完整中间发行切片。 |
| SRC-TRITON-LANGUAGE | [3.2.0 标签](https://github.com/triton-lang/triton/releases/tag/v3.2.0)、[发布史](https://github.com/triton-lang/triton/blob/main/RELEASE.md)、[PyPI](https://pypi.org/project/triton/3.2.0/) 首上传 `2025-01-22T19:12:21.872012Z` → BJT 01-23 | [3.1.0..3.2.0](https://github.com/triton-lang/triton/compare/v3.1.0...v3.2.0) 页面显示 553 commits/473 files，不能渲染正文；待有界核 3.2 分支 release 取舍/编译及执行语义，不将整个文件集逐个转成队列。 |
| SRC-FLASHINFER | [v0.2.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0) 2024-12-17；`flashinfer-python` 0.2.0.post1 01-09，0.2.0.post2 01-31 UTC；[后者标签](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2) | 已有 kernel 机制不随 R1 兼容重新首发；到期切片不凭相邻两个包额外断言没有发布 PR。 |
| SRC-NCCL | [PyPI NVIDIA 包](https://pypi.org/project/nvidia-nccl-cu12/2.25.1/) 最早文件 `2025-01-24T01:21:27.263910Z` → BJT 01-24；[官方说明](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-25-1.html)；[GitHub 标签](https://github.com/NVIDIA/nccl/releases/tag/v2.25.1-1) 01-27 窗外 | 区分 wheel/标签。官方文档仅明确 Blackwell 支持、NVTX 增强；不能拿新架构名称推出 collective 拓扑机制。需继续判定可核 tag/package 差异和 profiling 增量，不将窗外标签的一句 RAS 注记反向归给 wheel。 |
| SRC-HF-TRANSFORMERS | [v4.48.1](https://github.com/huggingface/transformers/releases/tag/v4.48.1)、[v4.48.2](https://github.com/huggingface/transformers/releases/tag/v4.48.2)；前者精确日期与纠错见首批段 | 4.48.1 普通兼容部分排除；4.48.2 是邻接核界，`2025-01-30T19:52:27Z` → BJT 01-31，窗外。 |
| SRC-KSERVE | [v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) 2024-12-25 到 [v0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0) `2025-01-27T21:59:47Z`（BJT 01-28）；[InferenceService 停用提案 #4207](https://github.com/kserve/kserve/issues/4207) 1/24 | 提案真实发生，草案不能当已发布控制面语义；需区分指定 annotation 的新契约、旧路由/删除替代与版本收录。 |
| SRC-RAY | [ray-2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0) `2025-01-23T10:02:16Z` → BJT 01-23，Ray Data/Train/Serve/Core/Clusters 段 | 暂选「draining 节点不可再进调度候选」[#49517](https://github.com/ray-project/ray/pull/49517)、「multi-return 依赖缺失」[#49118](https://github.com/ray-project/ray/pull/49118) 与 compiled graph 可读边界如 [#48963](https://github.com/ray-project/ray/pull/48963) 做具名筛选，非整版全部采用。PR 页面取回未成功，继续版本文件/测试核证。Serve 只预告 sync 方法默认变化，不能写成 v2.41 已替换默认。 |
| SRC-MCP | [Spec Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 自 2024-11-05 tag 到正式 2025-03-26 修订，校核原 tag `2025-01-17T20:37:02Z` 即 BJT 01-18 | 原规范早于目标周；Python SDK PyPI 1.2.0 01-03，1.2.1 01-27，与协议版本分开，无证据将下一版授权/传输变化提前。 |

## 按需触发及当窗确认

- `SRC-OPENREVIEW`：复用 [01-24 报告 §2、§5](../../../01/24/README.md) 与 [01-25 报告](../../../01/25/README.md) 的具名根帖证据；[ICLR 会历](https://iclr.cc/Conferences/2025/Dates) 的 01-22 AoE 通知折算到北京时间 01-23，不等于整会公开首发。禁查家族不打开，不重查全会。
- `SRC-JAX`：旧稿明确给出 [0.5.0](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-0-jan-17-2025)。PRNG 默认切换确实影响可重现性，但 PyPI `2025-01-17T17:40:30.655985Z` 是北京时间 01-18，仍在窗外；下一 0.5.1 为 02-24。
- `SRC-TENSORRT-LLM`：R1/运行时发布线索触发，读 [版本说明](https://nvidia.github.io/TensorRT-LLM/release-notes.html) 与 [v0.17.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.17.0)。0.16.0 包 2024-12-24，0.17.0 包上传最早 `2025-01-30T22:18:42.749744Z`，GitHub 显示 `2025-02-07T05:59:24Z`；不能提前引述其 Blackwell/PyTorch workflow 作为当周提供。
- `SRC-LLAMA-CPP`：[R1-Distill-Qwen-GGUF #11324](https://github.com/ggml-org/llama.cpp/issues/11324) 01-21 触发；现有证据是 tokenizer 兼容报告和维护者答复，不证明完整 R1 的 MLA 加速。只追与新执行/量化机制有关的精确版本或 PR，不扫每天自动构建标签。
- `SRC-MLSYS` / `SRC-USENIX` / `SRC-MLCOMMONS`：打开 [MLSys 2025](https://proceedings.mlsys.org/paper_files/paper/2025)、[NSDI 25](https://www.usenix.org/conference/nsdi25)、[FAST 25](https://www.usenix.org/conference/fast25)、[Inference Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)。未证实本周有与当前候选相关的正式发布批次，不能把活动日历当作论文首发；约定再定点核实际批次/评测轮次信号。`SRC-LM-EVAL-HARNESS` PyPI 包检查见 0.4.7 在 2024-12-17 UTC，未见本窗版本；这只作入口线索。其余按需源没有已识别触发，除非具名源出现，不建立常规全站扫描。

## 旧稿隔离及具名 arXiv 差分

`git show 2040758:papers/2025/weekly/2025-W04/README.md` 的 `Coverage Window` 是 01-20～01-26；其 54 项数量、六维评分、Evidence Gate、旧章节号和 Books Deferred 全部不继承。旧稿的日期行多取提交日，逐家族只做有界差分。例：Qwen2.5-VL、Qwen2.5-1M、Baichuan-Omni-1.5、ARWKV、YuE 不因旧稿列入就挪进来；若有真实更早正式正文再单点重开。Hunyuan3D 等禁查范围不恢复。旧 Hallucinations in Drug Discovery 不属于本项目范围，无需读科学应用或操作细节。

- 已复用：DeepSeek-R1 与 Kimi k1.5 使用 [01-21 原作者稿证据](../../../01/21/README.md#4-证据与知识整合)，后发 arXiv 不另计；全批 MoE 负载平衡、UI-TARS 使用 [01-22 日报](../../../01/22/README.md#4-证据与知识整合)，Agent-R/Mobile-Agent-E 使用 [01-23 日报](../../../01/23/README.md#4-证据与知识整合)，VideoLLaMA 3/TPO/Pairwise RM 使用 [01-24 日报](../../../01/24/README.md#4-证据与知识整合)，Sigma、VideoReward、Temporal Preference Optimization 使用 [01-25 日报](../../../01/25/README.md#4-证据与知识整合)。Chain of Agents 的 2025 机构解说不改变 `2406.02818` 家族正文的先公开身份。
- [2025-01-22 官方 `cs/new` 同日快照](https://web.archive.org/web/20250122115131id_/https://arxiv.org/list/cs/new) HTML 行 134 显示日期；`New submissions` 行 152、`Cross submissions` 行 25064、`Replacement submissions` 行 28149。下表六个具名 ID 都在 152–25064 之间的 New 栏；其他旧稿 ID `2501.11223/11900/12206/12224/12390` 也分别在行 10904/18595/22398/22645/24950 落入 New，不从日期判断直接推导贡献。未重扫主题列表。新拟入选项再检查范围/贡献、在先作者稿和版本信号。
- [2025-01-24 官方 `cs.AI/new` 同日快照](https://web.archive.org/web/20250124104105id_/http://arxiv.org/list/cs.AI/new) HTML 行 134 显示日期；`New submissions` 行 152、`Cross submissions` 行 347、`Replacement submissions` 行 3047。`2501.13926/13928` 和 `2501.13124/13554` 在 Cross，而 `2501.11223` 在 Replacement，不将其视为新稿直接证据；`2501.13826` 未命中不等于没公告。对 13926/13928 的 v1，周四 14:00 ET 前提交给出公告最早界 01-24 01:00 UTC，DOI 最晚界亦在 BJT 01-24，可用组合约束缩至同一日；不把 `registered` 当官方公告时刻。
- 旧稿把部分星期五才提交的 v1 写成已经在同日公告，不能复用该日期。例如 `2501.14417` DeepFlow 的 [v1 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.14417) `Submitted=2025-01-24T11:34:13Z`、`registered=2025-01-27T02:40:31.000Z`；`2501.14342` CoRAG 分别为 `2025-01-24T09:12:52Z` 与 `2025-01-27T02:38:39.000Z`。按[当年日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，星期五 cutoff 前提交，最早公告是星期日 20:00 ET（北京时间 01-27）；两者最晚界也在 BJT 01-27。若有当窗其他作者发布另行判定，不新领下一周。HLE 则确有 [Scale 当窗作者公告](https://scale.com/blog/humanitys-last-exam-results)，不能因 arXiv 后发而漏查；只考虑公私验收集和评价测量边界，不处理题库或危险领域内容。仍需核发布期正文和公开日期、已有 Ch66 是否承载。

以下 DOI 均逐一核 `relationships.client.data.id=arxiv.content`、`state=findable`；`Submitted` 与 `registered` 原字段为 UTC。表中正面技术判断尚未独立核验。

| 精确 v1 | Submitted（UTC） | registered（UTC） | 官方快照行号/止点 |
| --- | --- | --- | --- |
| [Condor 2501.12273](https://arxiv.org/abs/2501.12273v1) | 01-21 16:44:12 | [01-22 05:19:33.000](https://api.datacite.org/dois/10.48550/arxiv.2501.12273) | cs/new 23265；生成语料树及反思是否相对已有合成 SFT 改变选择，待筛。 |
| [XComposer2.5-Reward 2501.12368](https://arxiv.org/abs/2501.12368v1) | 01-21 18:47:32 | [01-22 05:21:58.000](https://api.datacite.org/dois/10.48550/arxiv.2501.12368) | cs/new 24477；跨 RL/测试期选择/数据清洗的复用是否经独立评价，待筛。 |
| [Video Depth Anything 2501.12375](https://arxiv.org/abs/2501.12375v1) | 01-21 18:53:30 | [01-22 05:22:09.000](https://api.datacite.org/dois/10.48550/arxiv.2501.12375) | cs/new 24646；v2 另有同日提交信号，核是否实质修订。不以长视频任务自动入选。 |
| [MMVU 2501.12380](https://arxiv.org/abs/2501.12380v1) | 01-21 18:56:18 | [01-22 05:22:17.000](https://api.datacite.org/dois/10.48550/arxiv.2501.12380) | cs/new 24698；只考察是否有一般的视觉证据测量盲点，排除科学领域题集与任何题目细节。 |
| [CUT3R 2501.12387](https://arxiv.org/abs/2501.12387v1) | 01-21 18:59:23 | [01-22 05:22:27.000](https://api.datacite.org/dois/10.48550/arxiv.2501.12387) | cs/new 24866；拟准入理由是从显式保留全图或固定批离线优化，转为按到达观测更新同一场景状态，需复核长程一致性与只读查询边界；不写成可行动的世界模拟。 |
| [Taming Teacher Forcing 2501.12389](https://arxiv.org/abs/2501.12389v1) | 01-21 18:59:31 | [01-22 05:22:30.000](https://api.datacite.org/dois/10.48550/arxiv.2501.12389) | cs/new 24921；拟核 complete teacher forcing 对生成时可用的完整历史帧条件、按帧提交与训练目标的影响；不和 4 月 Sand.ai 发布自动合并。 |
| [Image Generation with CoT 2501.13926](https://arxiv.org/abs/2501.13926v1) | 01-23 18:59:43 | [01-24 02:57:51.000](https://api.datacite.org/dois/10.48550/arxiv.2501.13926) | cs.AI/new 2959；题摘和早稿待核。 |
| [Fast3R 2501.13928](https://arxiv.org/abs/2501.13928v1) | 01-23 18:59:55 | [01-24 02:57:54.000](https://api.datacite.org/dois/10.48550/arxiv.2501.13928) | cs.AI/new 3016；待筛联合视图批处理对容量、延时、校准的独立增量。 |
| [Video-MMMU 2501.13826](https://arxiv.org/abs/2501.13826v1) | 01-23 16:51:47 | [01-24 02:55:23.000](https://api.datacite.org/dois/10.48550/arxiv.2501.13826) | cs.AI/new 未命中；尚需精确 v1 原字段与组合条件复算；评价学习变化而非静态看视频的命题待筛。 |

## 当前续跑入口

首批准入已由非作者校准；此前的书稿对照问题、包差分、具名新榜及修订对照均转入 [EVIDENCE](./EVIDENCE.md)。`已验收 Daily` 的原始贡献排除不因旧稿曾给高分而重开；日期线索数量不等于候选。当前目录遗缺、共享 Books PRE 与独立复核入口见 [正文 §5](../README.md#5-缺口与下一步)，不再维护另一张待办表。
