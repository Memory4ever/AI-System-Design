# W15 周源与明确触发的补查停点

这是作者阶段的来源记录，不是首批准入或复核回执。日报一律见 [复用](DAILY_REUSE.md)，不重扫。发行时间与静态候选见 [RELEASES](RELEASES.md)。

## 每周机构源

| ID | 实际检查与当前结果 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的 03-17 Mistral Small 3.1→[04-09 RAG judge](https://mistral.ai/news/llm-as-rag-judge/)→05-07 Medium 3；[官方 release notes](https://docs.mistral.ai/resources/release-notes) 04-16 Classifier Factory 已窗外。04-09 网页原字段 `2025-04-09T12:00:00.000Z`。文中 Trio 明确来自 TruLens，代码提供结构化 judge 的使用示例，而不是独立可复核的机制或比较；没有随题集标注报告对照或新的失效证据，初筛排除。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)、[Research](https://allenai.org/research?o=81) 的旧切片有请求超时；定点核 [OLMoTrace 作者公布](https://allenai.org/blog/olmotrace)、[论文入口](https://allenai.org/papers/olmotrace)和同版 [v1](https://arxiv.org/html/2504.07096v1)。作者经 Business Wire 发出的 [同文发行稿](https://finance.yahoo.com/news/ai2-provides-first-ever-look-130000718.html) syndication 的 `datetime` 为 `2025-04-09T13:00:00Z`（BJT 04-09 21:00），至少证 04-09 已有实际 Playground 公开披露；不可据作者网站现在重定向的 arXiv v2 回填。定点项已首批准入，证据见 [exact v1 审阅](EVIDENCE.md#ai2-olmotrace)，不消除目录缺口。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) / [Blog](https://bfl.ai/blog) 现有 2025 技术条目扫描及 05-29 的最近可定位一侧；仅有可见当代迁移后的目录，覆盖未完全恢复，不写零。 |
| SRC-PHYSICAL-INTELLIGENCE | [Research](https://www.pi.website/research) 直接请求 429，改读可正常访问的 [公司研究首页](https://www.pi.website/) 与 [π0.5 原文](https://www.pi.website/blog/pi05)，02-26 Hi Robot→04-22 π0.5 定界；不绕过失败的同一请求，不称全站无遗漏。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 的可见历史 2024-12-02→2025-09-16，未发现本窗研究条目。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) / [主页](https://ssi.inc/) 的公司更新从 2024-09-04 跨到 2025-07-03，非技术稿不立项。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) / [News](https://reflection.ai/news) 实读现行入口，未恢复 2025-04 夹窗官方条目，不能从当代首页推断。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 与 [主页](https://amilabs.xyz/) 的公开项目 2026 年启动，历史窗不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 本目录可见最早 2025-09-10；不将公司启动或后来技术稿加入当窗。 |
| SRC-PRIME-INTELLECT | [Blog 正文目录](https://www.primeintellect.ai/blog) 定界 02-28 融资说明→[04-15 INTELLECT-2](https://www.primeintellect.ai/blog/intellect-2)→04-28 分布式推理；04-15 是启动，05-11 才是模型 release。可见技术索引无本窗项目，不借后文声明补入。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 2025-04-04 古文系统→2025-05-12 CTM；[03-12 原文的 04-07 更新](https://sakana.ai/ai-scientist-first-publication/)确实披露独立 technical report/开源事件。不是 03-12 实验论文首次消息，也不需等 arXiv 定日：按 ROADMAP 的 AI for Science 范围暂缓隔离，不采用领域实验与自动化流程。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 的公开项目起于 2026 年，历史窗不适用。 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 未恢复当期历史目录，现行列项不足以证明不存在。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1) 的最早公开具名制品线索 04-21；[MagiAttention v1.0.0](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.0) 也单独核到 04-21 的 `released this` 和「首个开放版本」，不是用 MAGI-1 权重日期代证。 |
| SRC-EVERMIND | [EverCore / 主页](https://evermind.ai/) 可见材料晚于本窗，未恢复含当期边界的官方目录。 |
| SRC-METR | [Research](https://metr.org/research/)、[Blog](https://metr.org/blog/) 与 [time-horizon 更新](https://metr.org/time-horizons/)：Claude 3.7 04-04→o3/o4-mini 04-16。只用名称、日期与非操作性评价，技术发布切片无本窗具名项目。 |

## 每周项目源

| ID | 实际检查与当前结果 |
| --- | --- |
| SRC-PYTORCH | [release p1](https://github.com/pytorch/pytorch/releases?page=1) 只达 2025-10；[p2](https://github.com/pytorch/pytorch/releases?page=2) 一次超时。PyPI 全版本时间带 `03-20～04-22` 未见正式 torch 文件，另核 [v2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) / [v2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) 固定近邻，范围不含 nightly。 |
| SRC-MEGATRON-LM | [p5](https://github.com/NVIDIA/Megatron-LM/releases?page=5) v0.11.0 (03-14)→v0.12.0rc2 (04-09)→v0.12.0rc3 (04-15)，两份 RC 正式 release 对象和 PyPI 都有独立时钟。另提 RC 配置/实现差额，见 [确版](RELEASES.md)。 |
| SRC-DEEPSPEED | [p4](https://github.com/deepspeedai/DeepSpeed/releases?page=4) v0.16.5 (03-27)→v0.16.6 (04-17)；后者 PyPI 04-16，不影响窗外。 |
| SRC-VERL | [p2](https://github.com/verl-project/verl/releases?page=2) v0.3.0.post1 (04-02)→v0.4.0 (06-06)；PyPI 切片至 04-22 亦无新正式版。 |
| SRC-VLLM | releases p6/p7 超时，核 [v0.8.2](https://github.com/vllm-project/vllm/releases/tag/v0.8.2)、[v0.8.3](https://github.com/vllm-project/vllm/releases/tag/v0.8.3)、[v0.8.4](https://github.com/vllm-project/vllm/releases/tag/v0.8.4) 的具名版本与 PyPI 正式发版切片（03-25 UTC→04-06→04-15）；已审 0.8.3 不重报。 |
| SRC-SGLANG | p4/p5 超时；正查 post3、post4、0.4.5 与近侧 0.4.5.post1，精确 GitHub/PyPI 数据列 [确版](RELEASES.md)。 |
| SRC-TRITON-LANGUAGE | [v3.3.0 页](https://github.com/triton-lang/triton/releases/tag/v3.3.0)、PyPI 文件及 [项目 RELEASE 表](https://github.com/triton-lang/triton/blob/main/RELEASE.md) 的 3.2.0→3.3.0→3.3.1；正式 wheel 有候选，固定 code tag 与表中日标签不替代 BJT。 |
| SRC-FLASHINFER | [p37](https://github.com/flashinfer-ai/flashinfer/releases?page=37) v0.2.5 (04-04 UTC)→v0.2.6 (06-06)；PyPI 切片无本窗稳定新包。 |
| SRC-NCCL | GitHub 先前两基础 tag、PyPI 双 post1 与 NVIDIA 包索引；差异不自动等于新 release 机制，详 [确版](RELEASES.md)。 |
| SRC-HF-TRANSFORMERS | 具名 GitHub、PyPI 正式版 `4.50.3→4.51.0→.1→.2→.3`；GitHub 动态 p9/p10/p11 超时，见确版。 |
| SRC-KSERVE | p2/p3 初探超时，回查 [0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) Release `03-31T11:17:55Z`→[0.15.1](https://github.com/kserve/kserve/releases/tag/v0.15.1) Release `05-15T15:23:01Z`；PyPI 稳定版同近邻，5 月介绍文章不是 3 月公开钟。 |
| SRC-RAY | p3/p4 初探超时；回查 [2.44.1](https://github.com/ray-project/ray/releases/tag/ray-2.44.1) `03-27T17:13:14Z`→[2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0) `04-29T21:21:07Z`；后者 commit 卡为 04-25，不代替公布。另核 PyPI 到 04-22 无窗内正式包。 |
| SRC-MCP | [规范 releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)：2025-03-26→2025-06-18；Python SDK PyPI 查 1.6.0 03-27，至 04-22 无新正式版，不混其日历。 |

## 已触发与未触发

- 已触发 `SRC-A2A`、`SRC-OPENREVIEW`、`SRC-LLAMA-CPP`、`SRC-TENSORRT-LLM`、`SRC-DEEPEP`、`SRC-GATEWAY-INFERENCE`。A2A 复用当日实际首版树；OpenReview 仅具名稿且按原压力不重试、不绕过。`llama.cpp` 复用 [#12767 日报合入及后续文本支持记录](../../../04/_sources/daily-20250407/SOURCES.md#按需与表外具名停点)，不将 API merge 当发行日。Gateway Inference 复用 [04-10 对 04-02 协议与 Cloud Next 当日集成的对读](../../../04/_sources/daily-20250410/SOURCES.md)，不把集成预览当新协议。独立 DeepEP SHA 缺口与本周 SGLang release 分开。TensorRT-LLM 见确版开发盘与稳定依赖修改，不花式寻找不可用的构建。
- 当前周源与已验收日报没有另一个 MLPerf 轮次、HELM 规则、LM Eval Harness 复现机制、MLSys、USENIX、JAX、TorchTitan、Kubeflow、llm-d、Kueue、DeepGEMM 的已知当窗特定触发；不因此说这些入口没有任何提交。JAX 额外确认 [0.6.0 PyPI](https://pypi.org/pypi/jax/0.6.0/json) 04-17，不启动另周。

## 机构初筛与同核心识别

**OLMoTrace，建议 2+2+2=6。** 作者的 04-09 公布已提供实际系统与同核心技术稿；arXiv v1 的提交是 `04-09T17:59:35Z`，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2504.07096) `findable` `registered=04-10T02:00:07Z`，和当天公告最早界按北京时间是 **04-10**，不是 04-09 新闻稿的时钟。两个来源归同一家族，不能为当日博客、次日 arXiv、后来 ACL demo 各计一次。具名查七份日报及附件，未找到该 ID/题名的当前审阅。v1 §3/4 定点供校准：可扩展的 suffix 索引给出逐字匹配及来源相关性，区分可追溯检索和真实训练因果；不由词串命中当事实核验或无命中当未见训练语料。正式证据、时延/硬件分母和 Books 去处仍待校准后开展。
