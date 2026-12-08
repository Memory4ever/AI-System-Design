# 2025-W05 发现与复用记录

- 本周只处理北京时间 2025-01-26 至 2025-02-01，UTC 区间为 `[2025-01-25T16:00:00Z, 2025-02-01T16:00:00Z)`。2025-02-02 是汇编日，不是来源日。
- 2026-12-08 CST 检查。授权仅写本周目录；Books、索引和学习状态不由本周作者修改。首批准入通过后已写正文；此处是可复核的发现记录，不是最终复核签名。
- 未访问用户暂停的腾讯混元及替代入口；不访问日报明确排除的具名家族；未用 arXiv Catchup。

## 日级归并与日期原件

逐份对照实际标题、窗口、状态及 §6，七份均显示独立复核通过。证据和 Books 判断留在原验收记录，不把当日候选表搬入 Weekly。

| 来源日（北京时间） | Daily 和独立记录 | 发现停点 |
| --- | --- | --- |
| 01-26 | [01-27 Daily](../../../01/27/README.md#6-复核) | [原件](../../../01/_sources/daily-20250127/DISCOVERY.md)：周日普通公告空档；作者发布另判。 |
| 01-27 | [01-28 Daily](../../../01/28/README.md#6-复核) | [原件](../../../01/_sources/daily-20250128/DISCOVERY.md)：官方日榜三段主题停止位置和同核心核验。 |
| 01-28 | [01-29 Daily](../../../01/29/README.md#6-复核) | [原件](../../../01/_sources/daily-20250129/DISCOVERY.md)：官方日榜，精确早稿及修订；StagFormer 日期跨窗线索。 |
| 01-29 | [01-30 Daily](../../../01/30/README.md#6-复核) | [原件](../../../01/_sources/daily-20250130/DISCOVERY.md)：官方日榜、同核心早稿和写后复核。 |
| 01-30 | [01-31 Daily](../../../01/31/README.md#6-复核) | [发现](../../../01/_sources/daily-20250131/DISCOVERY.md)与[证据](../../../01/_sources/daily-20250131/EVIDENCE.md)：官方原榜、Tülu v3、SANA 1.5 具名纠错。 |
| 01-31 | [02-01 Daily](../../../02/01/README.md#6-复核) | [原件](../../../02/_sources/daily-20250201/DISCOVERY.md)：官方原榜、精确版本，o3-mini 卡片与 API 分开。 |
| 02-01 | [02-02 Daily](../../../02/02/README.md#6-复核) | [原件](../../../02/_sources/daily-20250202/screening.md)：周六普通公告空档，o3-mini API 同期原件。 |

`git show 2040758:papers/2025/weekly/2025-W05/README.md` 旧稿覆盖 01-27 至 02-02；不继承 55 件 census、旧评分或验收标签。只用旧稿的发布链接和具名日期线索对照：

- 旧稿开尾错位。01-26 Qwen2.5-VL 已由 01-27 Daily 判断；01-27 Janus-Pro 代码/权重不替代 [01-29 Daily 的 01-28 技术正文事件](../../../01/29/README.md#4-证据与知识整合)。OpenAI deep research 原页所署 02-02 已在窗外，并非本周 02-01 的 o3-mini API。
- Streaming DiLoCo 的 01-30 是旧稿抓到的 v1 提交日；[02-01 Daily](../../../02/01/README.md#4-证据与知识整合)有 01-31 公开、证据和 Ch36 落实。SANA 1.5 则反过来，应以 01-30 可下载的作者仓技术报告为准，而非次日 arXiv 公示，详见 [01-31 Daily 的具名复核](../../../01/31/README.md#6-复核)。
- [Ai2 Tülu 3 405B](https://allenai.org/blog/tulu-3-405b)与 [2411.15124v3 的 01-30 Replacement](../../../01/_sources/daily-20250131/DISCOVERY.md)是同一机制证据；不重列。 [Prime Intellect TOPLOC](https://www.primeintellect.ai/blog/toploc)与 [01-29 Daily](../../../01/29/README.md#4-证据与知识整合)的 `2501.16007v1` 同家族同事件；只采用防御侧比较，不能作安全证明。
- GitHub release 的 UTC 字段优先于界面日期。PyTorch 2.6 与 Transformers 4.48.2 保留原引用但重核公开日；技术判断不沿用旧分数。旧稿中的攻击研究不在本周展开，不保留攻击流程或操作细节。

## 首批校准送审

主执行者回传首批准入通过：保留 vLLM V1 Alpha 的独立 EngineCore、token budget、TP worker local state/diff 与 Persistent Batch，不能用表示能力替代实现范围；PyTorch 分开 AOT C shim 与 checkpoint 安全默认，不授跨 CUDA/架构/libstdc++ 通用兼容；Transformers 只认 HybridCache 行为校正并必须看 PaliGemma2 反例。README 按上述边界成稿，未签整体复核。

| 身份 | 原始增量 / 排除理由 | 当前日期口径 |
| --- | --- | --- |
| [vLLM V1 Alpha](https://vllm.ai/blog/2025-01-27-v1-alpha-release) 与 [v0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0) | 拟准入。统一 token 调度与 worker 持久状态的增量同步，让引擎核心隔离不必以每轮完整广播换取；文档和发行入口同件。 | 官方发布 01-27；同窗包上传 `2025-01-27T17:00:35.835634Z` 是另一供给渠道，不以它替代首件。 |
| [PyTorch 2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0)与[同版本官方发布说明](https://pytorch.org/blog/pytorch2-6/) | 拟准入，限稳定 AOTInductor C shim 与默认加载限制。普通特性、版本支持和 packaging 条目不自动获得同一强度。 | GitHub release HTML 首个 `relative-time` 为 `2025-01-29T17:18:54Z`，早于 [GA 帖](https://dev-discuss.pytorch.org/t/pytorch-2-6-0-general-availability/2762)、晚于 [PyPI 首件](https://pypi.org/pypi/torch/2.6.0/json) `2025-01-29T16:17:26.260989Z`；可定时的正式发行均为北京时间 01-30。保留 Blog 原署 01-29，不为其补造时分。 |
| [Transformers v4.48.2](https://github.com/huggingface/transformers/releases/tag/v4.48.2) / [#35681](https://github.com/huggingface/transformers/pull/35681) | 切开：Python 3.9 兼容符号恢复不成候选；HybridCache release 修复的 KV/可见性坐标有正确性影响，需针对精确改动和后续回归审阅。 | [包首件](https://pypi.org/pypi/transformers/4.48.2/json) `2025-01-30T19:52:24.789219Z`，北京时间 01-31；PR 较早公开不等于稳定补丁已发布。 |
| [Mistral Small 3](https://mistral.ai/news/mistral-small-3/) | 拟排除。可公开复核权重、较浅 24B 使用范围和作者评测；没有等预算、等质量的深度隔离对照，不能按整模比较归因架构或外推 SLO。 | 原始页面 01-30，与官方型号日期一致。 |
| [OpenAI deep research](https://openai.com/index/introducing-deep-research/) | 旧稿尾日线索，窗外隔离。 | 官方约定日期 02-02，绝不挪入 02-01。 |

## 每周来源与停止位置

版本目录以官方 release、具名项目说明和签名 tag 为机制依据；[PyPI JSON](https://docs.pypi.org/api/json/)仅作维护者分发时间线索。GitHub 页面用 release 的首个 `relative-time[datetime]`，不能把比较列表的提交时刻当发版时刻。下面的“检查”只涵盖所列入口和主线切片，不是逐提交扫描。

| ID | 入口与实际停止位置 | 结果 / 缺口 |
| --- | --- | --- |
| SRC-MISTRAL | [News 归档](https://mistral.ai/fr/news/?category=Product)跨 01-13 Codestral 到 02-06 Le Chat，[发布日志](https://docs.mistral.ai/fr/resources/release-notes)核 01-28 结构化输出 API 与 01-30 Small 3。 | Small 3 如上；API 扩可用型号，未披露新增 constrained decoding 机制或可靠性反证。 |
| SRC-AI2 | [Papers 历史页](https://allenai.org/papers?o=111)只作身份，按日取 [Research 历史页](https://allenai.org/research?o=81) 01-21 ScholarQA 至 02-11 OLMoE iOS。01-30 Tülu 405B 正文与 01-31 Daily v3 去重，OLMo 2 技报是本周前材料。 | 已检查；Research 为选录，不把 Papers 的年份当日级日期，也不声称机构全覆盖。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)可见列表止于 2025-05-29 Kontext；终端读[公开 Blog HTML](https://bfl.ai/blog)内嵌 `publishedAt`，32 个不同日期值，最早 2024-08-01，窗边 2025-01-16 与 05-29；另查[站点 XML](https://bfl.ai/sitemap.xml)全部 31 条 `/blog/` 路径，含[01-16 Fine-tuning API](https://bfl.ai/blog/25-01-16-finetuning)。 | 已检查当前可公开日期目录及窄查，未检出本窗技术件；现站目录不认证已下架历史内容。 |
| SRC-PHYSICAL-INTELLIGENCE | [官网研究时间线](https://www.pi.website/) 01-16 FAST 至 02-04 π0/FAST 开源，中间无记录。 | 已检查指定列表中的 VLA、闭环与 action tokenization；不跨窗认领 FAST 两次事件。 |
| SRC-WORLD-LABS | [Research & Insights / News](https://www.worldlabs.ai/blog) 2024-12-02 Generating Worlds 至 2025-09-16 新一代 3D 世界；News 核跨窗相邻段。 | 已检查公开技术目录，无当窗条目。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)可读列表从 2024-09-04 到 2025-07-03 相邻。 | 已检查该公开研究更新切片，无当窗技术件。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)首屏 9/13、[Newsroom](https://reflection.ai/newsroom)与机构名称日期窄查。 | 现可见技术发布为后出，未恢复窗内历史新闻分页；不能以主页首屏断言当时没有组织。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)官方启动原件标 2026-03-10。 | 不适用：此公开项目窗口晚于目标。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)到 2025-09-10 第一篇可见技术内容，[News](https://thinkingmachines.ai/news/)所见到 10-01 Tinker。 | 所登记的 Connectionism 来源是后出的刊物；不以其代替创始人更早的个人论文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 01-21 distributed training 至 02-06 SYNTHETIC-1。窗内 01-28 TOPLOC 作者稿。 | 已检查；与 01-29 Daily 精确版本去重，不将局部检测结果视为强保证。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 01-15 Transformer² 至 02-25 TAID 英文技术总结；窗内 [01-30 TinySwallow](https://sakana.ai/taid-jp/) §TAID 与权重/部署发布。 | 同核心蒸馏早稿已由 [01-30 Daily](../../../01/30/README.md#5-缺口与下一步)定点确认为窗外。新的工件事件披露日语 1.5B 模型和定点设备演示，但没有由其他相同配方或分配控制出的新系统边界。保留原始排除，不当独立机制或额外家族。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)可见近期故事，与首页项目说明定位。 | 当前列表无目标期，缺能判组织/入口历史范围的原始记录；不把无法恢复误写为不存在。 |
| SRC-MIND-LAB | [机构入口跳转](https://macaron.im/mindlab)到 [Publications](https://www.mindlab.im/publications)，目录 2026-05-12 至 10-16。 | 不适用：本次登记的公开论文切片后出；不据此判断其他发布载体。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1#-latest-news)和 [MagiAttention](https://github.com/SandAI-org/MagiAttention#latest-news-)项目历史，均到 2025-04 首次公开。 | 登记工件本窗不适用，不外推公司成立日。 |
| SRC-EVERMIND | [首页 EverCore 论文入口](https://evermind.ai/)与[日期列表](https://evermind.ai/blogs)尾部 2025-11；[EverMemOS 原稿](https://arxiv.org/abs/2601.02163)在 2026-01。 | 登记的研究切片后出；不适用。 |
| SRC-METR | [Research](https://metr.org/research/)及 [Updates](https://metr.org/blog/)；后者相邻 01-17 和 02-08。定点检查 [独立 o3/o4-mini 评估](https://evaluations.metr.org/openai-o3-report/)是 04-16，不能拿来补 o3-mini 原卡。 | 已检查所列测量/评估范围，未采当窗独立证据。 |
| SRC-PYTORCH | [2.6.0 release 核心条目](https://github.com/pytorch/pytorch/releases/tag/v2.6.0)及[发布 Blog](https://pytorch.org/blog/pytorch2-6/)；PyPI 2.5.1、2.6.0、2.7.0 跨界验证。 | 窗内 2.6.0 拟准入，具体分支如上。 |
| SRC-MEGATRON-LM | [0.9.0 tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.9.0)及 [0.10.0 tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.10.0)均显示后补 tag 时间；[Megatron Core 分发历史](https://pypi.org/project/megatron-core/#history)实际夹界 2024-10-24 至 2025-02-17。 | 已查稳定分发版本切片，不用后补 tag 回填首发布，不宣称未标记提交无改动。 |
| SRC-DEEPSPEED | [v0.16.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3)、[v0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4)和[分发记录](https://pypi.org/pypi/deepspeed/json)，上传原时区 01-21、02-20。 | 正式相邻版本夹窗，无本窗 release 候选。 |
| SRC-VERL | [仓库 release](https://github.com/verl-project/verl/releases)与 [PyPI 项目 JSON](https://pypi.org/pypi/verl/json)，`0.1` 2024-12-11 UTC 至 `0.2` 2025-02-15 UTC 相邻发行。 | 已查分发及项目入口；版本夹界不能抹掉早期源码的未标记更改。 |
| SRC-VLLM | [v0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0) `2025-01-27T05:50:13Z`、[v0.7.1](https://github.com/vllm-project/vllm/releases/tag/v0.7.1) `2025-02-01T18:02:54Z`（北京 02-02）。 | 只收 0.7.0 中的 V1 Alpha 事件；release 同列的 post-training API 不拿来证明初版 V1 已支持这些组合。 |
| SRC-SGLANG | [0.4.2 前后 103 项的官方 patch](https://github.com/sgl-project/sglang/compare/v0.4.1.post7...v0.4.2.patch)，[post1 前后 21 项](https://github.com/sgl-project/sglang/compare/v0.4.2...v0.4.2.post1.patch)，先读 subject 再定位 EAGLE、DP attention、KV 计数相关段；[分发页](https://pypi.org/project/sglang/#history)前后夹于 0.4.1.post7 与 0.4.2.post2。 | 01-27、01-31 两个发行事件，包首件 UTC `01-27T13:42:29.574817Z`、`01-31T12:36:20.240946Z`。不把未读的普通项升为待审队列。 |
| SRC-TRITON-LANGUAGE | [3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0)与[分发日期](https://pypi.org/pypi/triton/json)：3.2.0 01-22 UTC 至 3.3.0 04-09 UTC，无中间发布。 | 查的是 kernel language，不把 NVIDIA Triton 推理服务器的 25.01 当作条目。 |
| SRC-FLASHINFER | [v0.2.0.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2)精确发布页，前 `0.2.0.post1`、后 `0.2.1` 由[包历史](https://pypi.org/pypi/flashinfer-python/json)夹界；release `2025-01-31T19:49:18Z`，北京时间 02-01。 | 分开核可定制 SM90 prefill、SWA 迭代上限和分块计划一致性；package rename 不作为机制。 |
| SRC-NCCL | [2.25.1-1 源码 tag](https://github.com/NVIDIA/nccl/releases/tag/v2.25.1-1)显示 01-27，含 Blackwell/NVLink graph search 与 NVTX；[厂商支持说明](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-25-1.html)核 12.2/12.4/12.8；[包记录](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.25.1 01-24 UTC 已可取，下一版 2.26.2 03-13。 | 记具名版本与源码发布渠道，不把 01-27 tag 当 2.25.1 二进制首发；未披露足以重建不同拓扑下的选择阈值/对照。Tülu 的 broadcast 另复用日报。 |
| SRC-HF-TRANSFORMERS | [v4.48.2](https://github.com/huggingface/transformers/releases/tag/v4.48.2)正式发布 `2025-01-30T19:52:27Z`、[分发记录](https://pypi.org/pypi/transformers/json)由 v4.48.1 至 v4.48.3 夹界。 | 同窗 v4.48.2 的受影响正确性定点复核，不把不相干版本改动合并计分。 |
| SRC-KSERVE | [v0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0) `2025-01-27T21:59:47Z`，北京时间 01-28；[包历史](https://pypi.org/project/kserve/#history)夹界 0.14.1 和 0.15.0rc1。核 LocalModelNode、node agent、重下载和 Gateway raw HTTPRoute，余常规项不逐 PR。 | 预发布不是稳定版，控制面、权重数据面和 traffic readiness 分开。 |
| SRC-RAY | [Ray 2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0)至[2.42.0](https://github.com/ray-project/ray/releases/tag/ray-2.42.0)，后者首个发行时间 `2025-02-05T00:42:29Z`，不是该页的 01-27 提交时间。 | 两个正式发行间无本窗候选。 |
| SRC-MCP | [协议 release 列表](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)上 2024-11-05 与 2025-03-26 协议间无 1 月 release。 | 检查协议修订，不扫所有 SDK 或工具服务。 |

## 按需入口与具名缺口

| 入口 | 触发、检查和边界 |
| --- | --- |
| SRC-MLCOMMONS | 01-29 [MLCommons 主讲的 Client/Storage 活动](https://techfieldday.com/appearance/ml-commons-presents-at-ai-field-day-6/)触发。对照 [Client release](https://github.com/mlcommons/mlperf_client/releases)最后两项 v0.5（2024-12-10 UTC，首公开）、v0.6（04-28），以及 [Inference v5.0 回合](https://docs.mlcommons.org/inference/index_gh/)的 02-28 截止、[结果](https://mlcommons.org/2025/04/mlperf-inference-v5-0-results/)在 4 月。演示未提供当窗新规则或比较，不能把大会演讲当新 suite 发布。 |
| SRC-STANFORD-CRFM | [CRFM](https://crfm.stanford.edu/)与 [HELM](https://crfm.stanford.edu/helm/)只定点识别当窗评估协议；当前榜显示 o3-mini 型号日期不等同榜单首次发布时间，未发现需启动的当窗协议事件。 |
| SRC-LM-EVAL-HARNESS | TinySwallow 正文引用 LAMBADA 评价工具，定点确认 [v0.4.7](https://github.com/EleutherAI/lm-evaluation-harness/releases/tag/v0.4.7)与[包历史](https://pypi.org/pypi/lm-eval/json)的 v0.4.7 至 v0.4.8（12-17、03-05 UTC，窗外）。没有因使用 harness 就推断报告的跨模型对照可比。 |
| SRC-MLSYS | [2025 会议](https://mlsys.org/Conferences/2025)和 [Proceedings 卷 7](https://proceedings.mlsys.org/)检查正式批次；五月会议页面与目前可见的卷不能构造 1 月公开日，未触发会议扫库。 |
| SRC-OPENREVIEW | 复用 [01-28、01-29、01-30 Daily](#日级归并与日期原件)里的论坛及早稿原件，额外只查 StagFormer 精确标题和别名；[ICLR 日历](https://iclr.cc/Conferences/2025/CallForPapers)最终决定 01-22，不能替某一根帖给公开日。 |
| SRC-USENIX | [FAST '25 规则](https://www.usenix.org/conference/fast25/call-for-papers)的 01-28 是交稿、01-31 以后可能对注册人开放，公众 02-25；[程序](https://www.usenix.org/conference/fast25/technical-sessions)核正式公开批次，未访问登录材料，不把交稿或可能开放当本窗公开。 |
| SRC-JAX | [JAX v0.5.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.0)及[包记录](https://pypi.org/pypi/jax/json) 01-17 至 02-24 UTC 夹窗，无额外版本触发。 |
| SRC-TENSORRT-LLM | 由 0.17.0 版本线索判断确已触发。[PyPI 原字段](https://pypi.org/pypi/tensorrt-llm/0.17.0/json)唯一件为 816 字节 `tensorrt_llm-0.17.0.tar.gz`，`2025-01-30T22:18:42.749744Z`；只读 tar 内 `pyproject.toml` 确认 `wheel_stub.buildapi`、`stub_only = true`，不执行包。[NVIDIA 索引](https://pypi.nvidia.com/tensorrt-llm/)返回同族 0.17.0.dev2024121700 和 0.17.0.post1，没返回原始 0.17.0 的正式 wheel。[GitHub 正式 release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.17.0) `2025-02-07T05:59:24Z`；[兼容矩阵](https://docs.nvidia.com/deeplearning/triton-inference-server/archives/triton-inference-server-2540/user-guide/docs/introduction/compatibility.html)只将 25.01 容器与版本关联，不能定日。暂不据占位包与月份标签认定 Blackwell、NVFP4 或 PyTorch 路径本窗可取；需同期已公开的精确 wheel/容器 digest 与推送时间或同版变更原文。 |
| SRC-LLAMA-CPP | 由 DeepSeek R1 端侧路线上 [#11474 的作者测速纠错](https://github.com/ggml-org/llama.cpp/issues/11474)触发；核作者回贴及其同一日志中的 prompt eval / eval，另核 [MLA 支持的维护者说明](https://github.com/ggml-org/llama.cpp/discussions/12656)不把三月未合分支倒写入本周。不扫每个自动 build。 |
| SRC-TORCHTITAN | [发布列表](https://github.com/pytorch/torchtitan/releases)与 2.6 官方说明仅用于是否有关联的新 reference runtime 事件；未检出当窗 trigger，不遍历普通提交。 |
| SRC-KUBEFLOW | 因 KServe 集成边界定点核 [Training Operator v1.9.0](https://github.com/kubeflow/trainer/releases/tag/v1.9.0)及[训练包](https://pypi.org/pypi/kubeflow-training/json) 01-21 至 03-24 UTC；不等同 KServe 的 inference controller。 |
| SRC-LLM-D | [项目入口](https://github.com/llm-d/llm-d)只核与本周 KServe/Gateway 相关的发布线索；本次没有具名的 llm-d 同期公开事件，不把后来的控制面概念前置。 |
| SRC-GATEWAY-INFERENCE | KServe Raw Deployment 引出定点检查，KServe [#3952 精确变更](https://github.com/kserve/kserve/pull/3952.diff)是普通 Gateway API，不能写成 Inference Extension。后者 [v0.1.0 公告](https://github.com/kubernetes-sigs/gateway-api-inference-extension/discussions/296)为 02-06，不能证明本周已有稳定推理路由。 |
| SRC-KUEUE | [v0.10.1](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.10.1)（01-20）和 [v0.10.2](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.10.2)（02-25）核相关工作负载准入触发，不扫 PR。 |
| SRC-DEEPEP、SRC-DEEPGEMM | [DeepEP](https://github.com/deepseek-ai/DeepEP)、[DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)具名仓用于排除把后出的专用通信/计算库借给本周 SGLang 或 NCCL；没有本周版本证据，不据此否定更早 DeepSeek 模型使用的其他实现。 |
| SRC-A2A | [协议项目](https://github.com/a2aproject/A2A)只查是否存在与 MCP 同期的 release 线索，本窗未触发，不以之后的协议断言本窗已具备协作语义。 |

- **StagFormer**：日报 New #482 已证 arXiv 01-28 公告；[同核心 ICLR 匿名稿](https://openreview.net/pdf/60ecfc1e9a442a4b3208ef478624fffea1214859.pdf)页眉和别名检索只证稿件连通，不证根帖何时对外；[COLM 官方论文页](https://proceedings.colm.cc/paper_files/paper/2025/hash/d218ec74edbfc494fa7d7a253951c603-Abstract-Conference.html)是后刊。具名 forum 遇原站验证停止，不绕过。仍须可公开核验的匿名稿 root forum/首版 revision 的可见日期或同核心作者发布，可能落在周窗之前；重开 [日报原停点](../../../01/_sources/daily-20250129/DISCOVERY.md#首公开同家族与边界)。
- **o3-mini 原始 System Card**：核当前官网与同时期具名报道，只见 1 月 31 日 US 日期、“早于上线”而无定时的第三方描述，以及截止后最早可验证快照。原件对象修改至公开捕获的界在本周内，但跨 01-31 与 02-01 两日；§3 必须是确定单日。接受带时区、绑定 Jan 31 原版的作者公开公告、可信的截止前成功公开快照，或明确在界后才发布的原件。不拿 Feb 10 修订、API 上线时间或第三方 Beta 代替；重开 [两日日报边界](../../../02/02/README.md#5-缺口与下一步)；不引入涉风险测试细节。
- **旧稿窗尾 arXiv 线索**： [02-04 Daily](../../../02/04/README.md#3-候选与判断)已经把 s1 和 Reward-Guided Speculative Decoding 定到 02-03；[02-05 Daily](../../../02/05/README.md#3-候选与判断)把 ChunkKV 定到 02-04。Constitutional Classifiers 同样不沿用旧稿 01-31 提交日；[02-04 Daily 的日期保留项](../../../02/04/README.md#5-缺口与下一步)没有首公开正证可把它领回 W05。只核身份和错置，不领另一周。
- **日级机构目录**：七份 Daily §2/§5 所列的官方滚动索引、存档停止位置和指定切片是实查底稿（见上表）。本周只用出现具体信号的已知事件（Janus-Pro、SANA 1.5、o3-mini 与 Qwen 发布）作反向核对，不因已恢复若干源的具名内容改称“完整历史目录”。缺某一日的机构目录时，只接受可定日的同期官方索引/RSS 或单件原始发布，并定点重开那一日那一源。暂停源不是缺材料，不发恢复请求。
- **其余发布纠错/安全信号**：KServe RC 的依赖安全更新（发行记录 #4113）与工件路径校验（#4205）不进入研究候选；仅记为特定发行的维护变化，不取利用方法或绕过细节，也不授整版安全保证。Transformers 的兼容/未修项仍单列，不用 HybridCache 的修复代替其余行为的验证。
