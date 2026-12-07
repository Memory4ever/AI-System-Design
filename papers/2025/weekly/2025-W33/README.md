# Weekly Research — 2025-W33

**规范：** V3
**窗口：** 2025-08-10 ～ 2025-08-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:08:08+08:00

## 1. 结论

七份已验 Daily 各覆盖一个北京时间自然日，合计 08-10～16。复用原候选表 132 行、131 个唯一键（122 个 arXiv 家族和 9 个其他身份，含关闭与版本记录），原评分、证据与 Books 结果不重复。GLM-4.5 的正式技术稿、GLM-4.5V 发布和 FastDeploy 2.0 派发语义均已覆盖。

本周逐项审阅 25 个家族及其新增或修订事件，21 项深入、4 项标准；Books 1 项整合、20 项已有覆盖、4 项仅报告。Dynamo 新版本将 KV 局部性与进度阶段的工作量估算分开，已写 Ch52。METR 的人工可合并性检查显示，测试通过、真实解决和由此推算的时长口径需要各自验收。交互视频、具身分割与 TTS API 的厂商数据仅覆盖各自输入和观察层。旧档 [原件](./_sources/LEGACY_2040758.txt) 保留定位线索，具名版本、窗外路由和材料限制见 §5。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-13, 08-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-13, 08-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-10, 08-11, 08-12, 08-13, 08-14, 08-15, 08-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-13, 08-14, 08-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-14 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-TENCENT-HUNYUAN | 沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)。历史目录或明确识别的同身份材料保留停止。 | 受阻 | 仅在用户明确恢复授权后定点继续。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-10, 08-11, 08-12, 08-13, 08-14, 08-15, 08-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-14, 08-15, 08-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-14, 08-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 08-10, 08-11, 08-12, 08-13, 08-14, 08-15, 08-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | [七份 Daily 的来源矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)复用；[具名公告和精确版本](./_sources/PAPER_DELTA.md#arxiv-原始公告停止位置)定点核 08-12／13／14／15 New 922／415／441／458 条，另有 08-18 原件隔离晚公告。 | 受阻 | 正选的公告均核；部分原类历史日期切片未恢复，M3-Agent 与 D2F 首公开仍隔离，见 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 07-30 Codestral → 08-01 行业部署案例 → 08-21 生命周期完整材料，沿 W30/W31 具名交接核日期。 | 已检查 | 本窗见不到新的可采训练、推理或部署机制；原生命周期公告与 08-21 技术交付各分账。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 的日级旧论文页仍缺；[Research 61～69](https://allenai.org/research?o=60) 08-12 [MolmoAct](https://allenai.org/blog/molmoact) → 08-18 MoNaCo → 08-19 信号噪声。 | 受阻 | 08-12 模型、技术稿、数据与代码为同家族，逐项核联合证据；需当期完整 Papers 日期切片。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 实看四项，05-29 Kontext→11-25；另沿 W31 07-31 Krea 工件/技术说明。 | 已检查 | 已验 Krea 分开，不因当前面板无本窗断言所有途径无事件。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 目标请求 429，保实际停点；以前 05-28 Knowledge Insulation 正控不能覆盖 08-10～16。 | 受阻 | 需同窗可读官方稿或具体日期目录。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 可见 Research 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds。 | 已检查 | 限可见技术窗口，其他新闻与访谈为不同切片。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三条，2025-07-03 非技术更新 → 2026-07-26。 | 已检查 | 官方列表所见范围。 |
| SRC-REFLECTION-AI | 沿 W31 [Blog](https://reflection.ai/blog) 所见末项 08-09，[News](https://reflection.ai/news) 历史目录停点相同。 | 受阻 | 未独立恢复本窗完整历史，只有可定日历史目录或具名技术稿才局部重开。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见正式机构公开始于 2026-03-10。 | 不适用 | 目标窗早于机构公开。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 当前末项 09-10，[News](https://thinkingmachines.ai/news/) 末项 10-01。 | 受阻 | 缺本窗技术历史目录或具名首方原文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-10 [SYNTHETIC-2 traces](https://www.primeintellect.ai/blog/synthetic-2-release) → 08-27 Environments Hub 相邻。 | 已检查 | 当窗无可见单独技术事件。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-29 Applied Team 访谈 → 08-14 [Open House 回顾](https://sakana.ai/open-house-2025/) → 08-25 模型融合；读取活动原文。 | 已检查 | 08-07 活动、08-14 回顾只提供团队和案例背景，未出现可采用的系统架构或评价新证据。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构公开见 2026-05；公开研究始于 2026-06。 | 不适用 | 早于机构公开。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 首端 2026-05-12；[Updates](https://www.mindlab.im/updates) 首端 2025-12-01，比照当期机构介绍。 | 不适用 | 早于已证机构入口节点。 |
| SRC-SAND-AI | [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 目前无版表；[MagiAttention 版本页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 核 07-30 版本及邻接实际范围，同行只查公开版。 | 已检查 | 当窗未见独立同主题版本事件。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 现可见日期止 09-30；EverOS Releases 止 2026-06-06。 | 受阻 | 需当期平台切片或可定日的正式原文。 |
| SRC-METR | [Research](https://metr.org/research/) 08-07 GPT-5 → 08-08 CoT → 08-13 [Algorithmic vs Holistic](https://metr.org/blog/2025-08-12-research-update-towards-reconciling-slowdown-with-time-horizons/) → 08-20 pilot；核 08-13 明示修图及评价方法。 | 已检查 | 08-13 正本区分代码通过测试与可合并，原图错误 CI 不采用。只沿实际目录和具名稿，近窗他项不复审。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条、[第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条，[core_v0.14.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc4) 08-04 → [core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [core_v0.14.0rc5](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc5) 08-11 → [core_v0.12.3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.3) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.14.0rc4 08-04 → 0.14.0rc5 08-11 → 0.12.3 08-13 → 0.13.1 08-13 → 0.14.0rc6 08-18。 | 已检查 | 三个分支用对应前版到本版 compare；0.14.0rc5 存档键变更，0.13.1 是测试固定化，0.12.3 收紧旧 YAML 解析。各支单记。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.4) 08-01 → [v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) 08-21。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.4 08-01 → 0.17.5 08-21。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条、[第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条，[v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) 07-25 → [v0.10.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1) 08-18。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.0 07-25 → 0.10.1 08-19。 | 已检查 | 当窗无稳定版；08-15 BJT RFC #22932（页面日期 08-14） 只处理公开接口范围和 semver 提案。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条，[v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01 → [v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1) 08-24。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.0rc0 08-09 → 0.5.0rc1 08-14 → 0.5.0rc2 08-15 → 0.5.1 08-23。 | 已检查 | PyPI 两个 RC 有实际包；按 rc0 → rc1（139 commits）、rc1 → rc2（32 commits）定点查，限定兼容、修复及机制。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-FLASHINFER | [第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 条、[第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条，[v0.2.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11) 08-09 → [v0.2.11.post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post3) 08-14 → [v0.2.11.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post2) 08-14 → [v0.2.11.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post1) 08-11 → [v0.2.12](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.12) 08-19。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.10 08-06 → 0.2.11 08-11 → 0.2.11.post1 08-11 → 0.2.11.post2 08-14 → 0.2.11.post3 08-14 → 0.2.12 08-19。 | 已检查 | 基包 08-09 GitHub 属 W32，08-11 PyPI 是同版包；三个 post 的源码与发布分别保留，定点核 loading 锁、专家 offset 与 PDL。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.7 08-05 → 2.28.3 09-06。 | 已检查 | GitHub 当前近窗历史不全，PyPI CUDA 12 工件实跨日期；只评价对应渠道。 |
| SRC-HF-TRANSFORMERS | [第 7 页](https://github.com/huggingface/transformers/releases?page=7) 10 条，[v4.55.0](https://github.com/huggingface/transformers/releases/tag/v4.55.0) 08-06 → [v4.55.2](https://github.com/huggingface/transformers/releases/tag/v4.55.2) 08-14 → [v4.55.1](https://github.com/huggingface/transformers/releases/tag/v4.55.1) 08-13 → [4.55.0-GLM-4.5V-preview](https://github.com/huggingface/transformers/releases/tag/4.55.0-GLM-4.5V-preview) 08-11 → [v4.55.3](https://github.com/huggingface/transformers/releases/tag/v4.55.3) 08-21。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.55.0 08-06 → 4.55.1 08-13 → 4.55.2 08-14 → 4.55.3 08-21。 | 已检查 | 08-11 GLM 预览属该模型同族，08-13 4.55.1/08-14 4.55.2 的补丁及实际用于 FA2 的变化单独核验。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条、[第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条，[ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19 → [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.48.0 07-19 → 2.49.0 08-27。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-TENSORRT-LLM | [第 7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 条，[v1.0.0rc6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc6) 08-07 → [v1.1.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc0) 08-16 → [v1.1.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc1) 08-22。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.0.0rc6 08-07 → 1.1.0rc0 08-15 → 1.1.0rc1 08-22。 | 已检查 | RC PyPI 08-15，正式 Release 公告 08-16；核 sampler 默认、KV 事件 attention DP rank 以及一致性修复。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18 → [v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) 08-12 → [v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) 08-28。 | 已检查 | 0.3.2 → 0.4.0 的实际 release；定点检查 #1895、#1869、#1963。 |
| SRC-OPENREVIEW | 复用 08-12 日报 Pg0PAvbhGv Rank1 和其他具名入口实际停点，仅有效 arXiv 层去重。按原停止保留 Google 指定材料。 | 受阻 | 论坛验证后未获公开 note 日期，需能影响归属的现有官方原件。 |
| SRC-LLAMA-CPP | [08-11 Daily](../../08/11/README.md#2-来源覆盖)、[08-12 Daily](../../08/12/README.md#2-来源覆盖) 已实核 b6123 与后续具名事件。 | 已检查 | 复用版本、证据和范围；不把宿主数值或跨 GPU 性能当实际发生。 |
| 表外：[首方 GitHub ASearcher](https://github.com/inclusionAI/ASearcher) | 只核 08-09/11 不可变 PDF、精确 arXiv v1/v2、早期发布与 PDF 文件史。 | 已检查 | 旧机制/实验文本保留早归属，图注/参考变化不足重计。 |
| 表外：[Skywork Matrix-Game](https://github.com/SkyworkAI/Matrix-Game) | 08-12 公告与固定 README，08-18 作者同机制展页、08-19 exact v1 只复核具名技术证据。 | 受阻 | 08-12 已证发布及权重层；未取得完整固定初版 PDF 用于全文比较，保原日期、把表格归直接可读证据。 |
| 表外：[Alibaba-DAMO RynnEC](https://huggingface.co/blog/Alibaba-DAMO-Academy/rynnec) | 08-14 作者原文、08-21 exact v1；只查该同族技术材料及跨周差额。 | 已检查 | 较晚论文的发布日期与早作者正文分开。 |
| 表外：[Inworld Realtime TTS](https://inworld.ai/blog/introducing-inworld-tts) | 08-15 API 公告与前窗 W31 论文及工程文。 | 受阻 | 08-15 公开事件，正文标 10-17 修改，需固定早版才签全部初始脚注与语言状态。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NVIDIA Megatron Core 0.14.0rc5 与维护版本](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc5) | 2025-08-11 | 专家 checkpoint 的单独 shard 键需携带全局 expert identity，维护支兼容及输入安全分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#distributed-checkpoint-是并行组合的反向映射) |
| [FlashInfer 0.2.11 的三个 post](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post1) | 2025-08-11 | 同族重要修订：JIT 从编译扩锁到载入，MoE 局部 expert 区间与 PDL 参数分别纠正，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#保活器件映射与写入权限也是执行状态) |
| [NVIDIA Dynamo 0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) | 2025-08-12 | 路由器对已接纳/候选请求分估 prompt 计算与 KV 占用，并以首个输出切换计数；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md#kv-aware-routing) |
| [MolmoAct: An Action Reasoning Model that reasons in 3D space](https://allenai.org/blog/molmoact) | 2025-08-12 | 把深度、视觉轨迹与执行序列绑定不同输出角色，可扰动中间表示查控制是否消费；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口) |
| [Can LLMs Detect Their Confabulations? Estimating Reliability in Uncertainty-Aware Language Models](https://arxiv.org/html/2508.08139v1) | 2025-08-12 | 误导内容可让错误答案更自信，隐态 probe 需独立错标及无上下文对照；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从运行证据到逐项声明先证明支持再估计置信) |
| [Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning](https://arxiv.org/html/2508.08221v1) | 2025-08-12 | 归一化、clipping、token 归约和超长 mask 的增益随起点和任务难度变；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#更新约束正则归约与-clipping-是不同设计轴) |
| [Multi-head Transformers Provably Learn Symbolic Multi-step Reasoning via Gradient Descent](https://arxiv.org/html/2508.08222v1) | 2025-08-12 | 树路径中先反向生成 scratchpad，再由多头读出正向链，证明依赖固定训练族和嵌入假设；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#将历史压入递归状态后写入规则成为核心约束) |
| [VGGSounder: Audio-Visual Evaluations for Foundation Models](https://arxiv.org/html/2508.08237v1) | 2025-08-12 | 将多声源、单标签偏差及每类可听/可见分开，原 VGGSound 的跨模态对齐假设需重新测；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要) |
| [Matrix-Game 2.0：开源交互式视频模型](https://github.com/SkyworkAI/Matrix-Game/blob/cde966d358d38de9d1f7d2150342c4970213d40e/Matrix-Game-2/README.md) | 2025-08-12 | 逐帧输入经过因果少步生成，控制响应与长时间外观一致性分开测；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · 因果少步 Rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从双向视频补全到可交互的因果少步-rollout) |
| [Research Update: Algorithmic vs. Holistic Evaluation](https://metr.org/blog/2025-08-12-research-update-towards-reconciling-slowdown-with-time-horizons/) | 2025-08-13 | 同一输出先用原 PR 测试、再独立审可合并，区分核心功能、测试覆盖、文档和可维护性；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数) |
| [P/D-Device: Disaggregated Large Language Model between Cloud and Devices](https://arxiv.org/html/2508.09035v1) | 2025-08-13 | 只交付部分生成与压缩 prompt，端侧独立追赶本地状态，首包与显示节拍分账；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |
| [OpenCUA: Open Foundations for Computer-Use Agents](https://arxiv.org/html/2508.09123v1) | 2025-08-13 | 轨迹采集时把真实动作与动作前的可读状态关联，保跨 OS 数据和分步预算证据；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#offline-world-是可验证的数据工厂不是-live-workflow-的替身) |
| [SMA: Who Said That? Auditing Membership Leakage in Semi-Black-box RAG Controlling](https://arxiv.org/html/2508.09105v1) | 2025-08-13 | 检索可见性会改变成员风险的观测分母，审计应验泄露与可见覆盖；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#membership-signal-必须先通过可识别性审计) |
| [Complex Logical Instruction Generation](https://arxiv.org/html/2508.09125v1) | 2025-08-13 | 由确定程序造自然语言任务，最终输出与执行状态分别核，避免只对最后一值验收；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数) |
| [BrowseMaster: Towards Scalable Web Browsing via Tool-Augmented Programmatic Agent Pair](https://arxiv.org/html/2508.09129v1) | 2025-08-13 | 把规划、执行和单 query 可恢复程序态分开，跨 query 隔离必须独立验证；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#notebook-的-reference-run-必须从干净状态开始) |
| [Transformers 4.55.1 与 FA2 修复版 4.55.2](https://github.com/huggingface/transformers/releases/tag/v4.55.2) | 2025-08-14 | 同族重要修订：FA2 generation 发生导入回归，修复补齐依赖，不重复评分 | 深入完成 | 仅报告：具名版本的依赖和设备兼容修复 |
| [SGLang 0.5.0rc1 与 rc2](https://pypi.org/project/sglang/0.5.0rc1/) | 2025-08-14 | 同族重要修订：rc0 后分别维护单 worker 熔断与重试、流式占用和标识树计数，不重复评分 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) |
| [Shadow in the Cache: Unveiling and Mitigating Privacy Risks of KV-cache in LLM Inference](https://arxiv.org/html/2508.09442v1) | 2025-08-14 | 转移的 KV 本身也暴露内容风险，需同时验租户权限、可信执行与防护效果；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#privacy-boundary-必须覆盖全部-observable-channels) |
| [Neural Bandit Based Optimal LLM Selection for a Pipeline of Tasks](https://arxiv.org/html/2508.09958v1) | 2025-08-14 | 按子任务分配模型但用最终准确度与组合成本做反馈，局部评分不足以认证全链；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#多轮-routing-是带剩余预算的序列决策) |
| [RynnEC：面向具身感知的区域输入与分割输出](https://huggingface.co/blog/Alibaba-DAMO-Academy/rynnec) | 2025-08-14 | 把跨帧对象身份、语言引用与可检查的分割输出接在同一 VLM 上，3D 监督留在训练侧；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 训练期 3D 教师](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#privileged-3d-teacher-可以留在训练期不能冒充运行时观测) |
| [vLLM 1.0 的接口 RFC](https://github.com/vllm-project/vllm/issues/22932) | 2025-08-15 | 项目明确拟冻结 Scheduler、KVConnector、ModelRunner、Model 以及用户调用的公开边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拟议兼容界面与 semver，需正式交付 |
| [TensorRT-LLM 1.1.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc0) | 2025-08-15 | 默认 sampler 改变调用资格，带 attention DP rank 的 KV 事件保留来源身份；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [mSCoRe: a Multilingual and Scalable Benchmark for Skill-based Commonsense Reasoning](https://arxiv.org/html/2508.10137v1) | 2025-08-15 | 以已标常识原子技能组合情境并分语言或难度评价，节点评价与完整结论分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则) |
| [Memorisation and forgetting in a learning Hopfield neural network: bifurcation mechanisms, attractors and basins](https://arxiv.org/html/2508.10765v1) | 2025-08-15 | 学习改变向量场时，形成与丢失记忆均可由吸引子/盆地变化诊断；2 + 1 + 2 = 5 | 深入完成 | 仅报告：连续 Hopfield 模型的动力学证据 |
| [Inworld Realtime TTS 1 API](https://inworld.ai/blog/introducing-inworld-tts) | 2025-08-15 | 同族重要修订与交付，区分 API 支持等级及有/无网络的首个可播块，不重复评分 | 深入完成 | 仅报告：同族新增接口交付口径，W31 已保模型与服务器评测认知 |

## 4. 证据与知识整合

### [NVIDIA Megatron Core 0.14.0rc5 与维护版本](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc5)

[rc4→rc5 patch](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.14.0rc4...core_v0.14.0rc5.patch) 的 !3320 在启用 singleton_local_shards 时把全局专家编号写入每专家 checkpoint key，沿用默认分片时仍携带 expert 轴偏移。看 grouped MLP、传入 metadata 和本地保存测试范围。08-13 两维护支不可混：0.13.1 !3781 仅单测 mock 空分配确定化，0.12.3 !3795 的 YAML 读入口切换 safe_load，只支持该解析边界。Ch40 已把逻辑身份、物理布局及跨拓扑恢复分开，未运行恢复或批准任意 YAML。

### [FlashInfer 0.2.11 的三个 post](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post1)

base 在 08-09 已有 GH tag，08-11 同版 PyPI 不重复。post1 含 #1459 恢复 trtllm-gen attention zero-init；08-14 post2 的 [#1467](https://github.com/flashinfer-ai/flashinfer/pull/1467.diff) 用同 per-spec 文件锁覆盖 JIT build+load，AOT 直接载入，避免依赖库被并发编译移走。[#1469](https://github.com/flashinfer-ai/flashinfer/pull/1469.diff) 校验 local_experts+offset ≤ 总数。08-14 post3 只核 [#1484](https://github.com/flashinfer-ai/flashinfer/pull/1484.diff) 显式传 PDL。已有复用须依赖合格工件和运行身份，不保证任意跨宿主锁或加速。

### [NVIDIA Dynamo 0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0)

[PR #1895](https://github.com/ai-dynamo/dynamo/pull/1895.diff) 的 potential_blocks_and_tokens、add_request、response stream 首次 push 与 free：选择前对每 worker 加本请求预计未命中 prompt 和预计数量，首个输出改计一个 decode-active token，后续在跨块时才推进 KV accounting。不是物理队列实测；#1869 另以标志从实时 KV events 选近似请求/定时器视图（默认仍用 events），#1963 移除 router 热路径锁另记。实际 Ch52 一段写后通过，迟到/重复/取消未跑，缺权威状态时需可验证回退。

### [MolmoAct: An Action Reasoning Model that reasons in 3D space](https://allenai.org/blog/molmoact)

08-12 作者发布联 [exact v1](https://arxiv.org/html/2508.07917v1) §§2.3、3.1、4.1–4.4/Fig1、T1–2。RGB 条件先生成离散 depth tokens，再视觉 trace，最后动作 tokens；可用图上草图引导后续，动作仍需控制可行。预训练、定域中训及 LoRA 微调分开，LIBERO、SimplerEnv 与真机选定工作从相应控制/成功口径读；教师产生的 depth、projection 与轨迹未分离证明普遍可靠，未授实时、未知硬件或物理安全。Ch26 已保取证、轨迹消费与控制权证据。

### [Can LLMs Detect Their Confabulations? Estimating Reliability in Uncertainty-Aware Language Models](https://arxiv.org/html/2508.08139v1)

exact v1 §§3–5、Fig3–4/Tables1–2。Fanar1-9B、Qwen2.5-7B、Gemma3-12B 在开放 QA 上比较正确/误导/不加上下文；不确定性与正确性排名可背离。probe 从后层显著 token 抽特征，需标签和内部可读性；无上下文 probe AUROC 与误导上下文反侧对应不同实验，不能拼作外部证据或部署风险校准。Ch66 保持支持证据与置信评分各自验收。

### [Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning](https://arxiv.org/html/2508.08221v1)

exact v1 §§3–5/Fig4–16。对 Qwen3 4B/8B 的 Base/Aligned、三档训练集各 5k、数学评价及 8k/16k/20k 输出约束。较高 clip 对齐模型可阻熵下降，base clip rate 本已很小；逐 token 归约与超长过滤有分组和阈值反侧，20k 较少过滤不等质量同门。Lite PPO 是试验组合而非全因子因果或通用 recipe；对照和失败分层支持 Ch33 的不同更新轴。

### [Multi-head Transformers Provably Learn Symbolic Multi-step Reasoning via Gradient Descent](https://arxiv.org/html/2508.08222v1)

exact v1 §§1.1、2–4/Assumptions 1–4/Theorems 1–4、§5。存在性构造要求独立节点表示，训练命题另用均匀 perfect binary tree 分布和特定初始化/嵌入假设。反向轨迹提供中间状态后才生成正向链，有额外自回归步；构造、梯度动态和有限数值实验不推任意图、深层 LLM 普遍推理算法或真实 CoT 必忠实。已有状态组织与可读范围论证。

### [VGGSounder: Audio-Visual Evaluations for Foundation Models](https://arxiv.org/html/2508.08237v1)

exact v1 §§3–5/Fig2–3/Tables2–3/Appendix B–D。原 15,446 个 10 秒视频的单标签发布不覆盖共现，作者诊断约 48.43% 样本有模态不匹配；多标签携带 audio/video 支持，按输入模态和 label modality 分报。417 专家样本和建议标签管线仍有 recall 边界；embedding top1 与生成模型质检器、Hit/F1/subset 各不同，不能拼排名。窗内 v2 正文文字仅版本日期，后发 v3 不倒填。

### [Matrix-Game 2.0：开源交互式视频模型](https://github.com/SkyworkAI/Matrix-Game/blob/cde966d358d38de9d1f7d2150342c4970213d40e/Matrix-Game-2/README.md)

[作者当期公告](https://www.globenewswire.com/news-release/2025/08/11/3131160/0/en/Matrix-Game-2-0-Released-The-First-Open-Source-Interactive-World-Model-for-Real-Time-Long-Sequence-Generation.html) 08-11 14:05 纽约即 08-12 02:05 BJT，固定 README 提供键盘／鼠标控制和可下载权重；当时链接的大 PDF 未完成逐页比较。用 [08-18 固定作者页](https://github.com/matrix-game-v2/matrix-game-v2.github.io/blob/8410d099fc569feb0cf5b9fd6770c75b677dc585/index.html) 和 [08-19 exact v1](https://arxiv.org/html/2508.13009v1#S4) §§3–5、6.1 限定同机制：离散键盘和连续视角分别注入 DiT，少步因果学生用自身生成上下文，近期 latent 与动作状态有界保留。作者页与论文同表对照的键盘分数为 0.73→0.91，场景一致性为 0.84→0.80，两个指标不宜互代。25 FPS 属原配置的生成吞吐，交互 P95、窗口外状态、动作执行和物理忠实度另验。Ch25 已覆盖双向教师、少步因果学生、滚动上下文和真实观察回退边界。

### [Research Update: Algorithmic vs. Holistic Evaluation](https://metr.org/blog/2025-08-12-research-update-towards-reconciling-slowdown-with-time-horizons/)

首方 08-13 日期字段和 Changelog。18 个原任务来自两成熟 repo（15/3），Claude 3.7 Sonnet 的 Inspect ReAct 基准用原作者测试；15 个 PR 有独立人工抽查，自动通过与可合并非同人口，修整 42/26 分钟是研究者估计且后者只在通过子集。原图错误 CI 已删，读 Sankey 和人工分类、敏感性限制；用与 W28 同样任务来源但此处是不同实验，不能把自动代理结果或估计时间拼入 RCT，也不外推全平台。

### [P/D-Device: Disaggregated Large Language Model between Cloud and Devices](https://arxiv.org/html/2508.09035v1)

exact v1 §§3.1–3.4、4.1–4.4/Figs5/7/9/10。cloud 用初期 token 和 prompt-refine mask 辅助，先回首包并限制服务端解码，设备重做本地 prefill、校正接续并调显示速度。传输的是文本/压缩输入；显示 TPOT 和 kernel TPOT 不同，且无共享 KV 证据。手机/平板、Ascend/Kirin、授权 Wi-Fi 下文档问答及摘要；首包附加流量、兼容和质量反侧受工作量限制，未授 LTE、隐私或跨部署通用 SLO。

### [OpenCUA: Open Foundations for Computer-Use Agents](https://arxiv.org/html/2508.09123v1)

exact v1 §§2.1–2.3、3、4–5、App C.3/T3/9。原始输入事件经 action reduction，状态取行动前 keyframe，环境与数据采集隐私各自约束；人轨迹配合反思合成和多 OS 混合，固定 15/50/100 steps 的 OSWorld-Verified 结果不可串成等预算。环境轻微变化仍失败，模型/训练混合不支持单因果。08-15 Daily 的 v2 Table9 仅把平台收到尚待核验的上传量改为 24,095，不倒推真正训练样本量。

### [SMA: Who Said That? Auditing Membership Leakage in Semi-Black-box RAG Controlling](https://arxiv.org/html/2508.09105v1)

exact v1 评测段、Table III/IV 及 Limitations，仅保隐私风险。作者的半黑盒假设提供候选与输出可见性，分解检索覆盖及受试 AUC/FPR；跨模型、检索条件变化与误报使推断无法替成员真值或证明成员绝不会泄露。Ch72 已用 matched population 验证成员信号，本文边界不足授权操作或采用任何复现方法。

### [Complex Logical Instruction Generation](https://arxiv.org/html/2508.09125v1)

exact v1 §§2–5、T1/Fig3–4。AST 复杂度帮助筛选种子与测试，生成指令和可核输出后做人工确认；426 题、独立 state tracker 与最终回答，只有共同满足才计通过。模型类别、thinking 路由与预算各有影响，复杂度权重手设、样本较窄，状态可读不证实模型内在执行轨迹。

### [BrowseMaster: Towards Scalable Web Browsing via Tool-Augmented Programmatic Agent Pair](https://arxiv.org/html/2508.09129v1)

exact v1 §§2–4.3/T1–2，计划和执行由不同版本 DeepSeek-R1，执行记忆允许同 query 持续绑定对象，不在其他 query 复用。两种 BrowseComp 各采 200，GAIA 103 条文本例，64k completion ceiling、工具 API 等有限配置；多个组件共同变化难单归因，额外执行/索引费独立。安全只保环境隔离和使用约束，未认证网站访问权限或容器生产可靠性。

### [Transformers 4.55.1 与 FA2 修复版 4.55.2](https://github.com/huggingface/transformers/releases/tag/v4.55.2)

08-13 4.55.1 官方将 #40002 cherry-pick，遗漏 #40029 所需 import，发布记录称慢测未捕获。08-14 [精确补丁](https://github.com/huggingface/transformers/compare/v4.55.1...v4.55.2.patch)恢复 generation/utils.py 引用，verify target 是 FA2 generation。PyPI 4.55.1 现仍显示 yanked=false，不把维护者意向当最后状态。08-11 GLM-4.5V 预览连回 Daily 同家族，另 #39993 CPU device_map 默认 dequantize 是不同的 fallback，未实跑环境。

### [SGLang 0.5.0rc1 与 rc2](https://pypi.org/project/sglang/0.5.0rc1/)

08-09 rc0 先发。[rc0→rc1](https://github.com/sgl-project/sglang/compare/v0.5.0rc0...v0.5.0rc1.patch) 共 139 提交，精读 #8941/#8997 的 worker 断路状态/退避、#8978 的同 identity entry 原子化与 #8982 PD 启动注册；[rc1→rc2](https://github.com/sgl-project/sglang/compare/v0.5.0rc1...v0.5.0rc2.patch) 32 提交、08-15 分发，定点核 #9161 对 GPT-OSS 特定 attention backend 修复。只能据此核状态边界，未授半开流量硬上限、跨阶段精确一次、重试无副作用或全部后端稳定。

### [Shadow in the Cache: Unveiling and Mitigating Privacy Risks of KV-cache in LLM Inference](https://arxiv.org/html/2508.09442v1)

exact v1 隐私边界、KV-Cloak 防护描述/Tables II–IV、附录 I，只采用守方结论。作者的状态保护变换和可信消费者仅在选定模型与任务核有限开销；各阶段的可见性、变换身份和还原权限仍需要验误差、旁路和实际驻留。与 Daily SafeKV 的共享资格各守不同边界，未从实验推加密保证或未测环境隐私。

### [Neural Bandit Based Optimal LLM Selection for a Pipeline of Tasks](https://arxiv.org/html/2508.09958v1)

exact v1 §§3–5 及附录 D，只采用通用架构和非医疗设置。组合 action 的选择由上下文、系统目标及最后阶段回报驱动，子任务间传出的质量/长度影响随后的成本。Neural bandit 优于特定静态/随机分支的结果受模型池、预测延迟和反馈人口限制；代价不是固定上下游模型的实测 SLO，也不能由该分数推出开放环境最优。

### [RynnEC：面向具身感知的区域输入与分割输出](https://huggingface.co/blog/Alibaba-DAMO-Academy/rynnec)

08-14 首方正文的 Data Pipeline、Architecture & Training、Experiment Results 与 [08-21 exact v1](https://arxiv.org/html/2508.14160v1) §§3–4、Fig.4、Table 2 同核心。利用跨帧 ID 的目标 mask 制作属性问答和指代任务，以重建后平面对齐的 3D 几何生成空间监督；部署 RGB clip 与区域条件进入 VLM，输出文本或经 SAM2 初始化 decoder 解码 mask。阶段先对齐区域与文本，再训对象及空间理解，末阶段混合旧任务训练指代分割。按对象属性、指代分割、ego/world 空间差开评，依赖重建尺度、跟踪一致性及室内对象分布；统一模型或对象分数不足以推真实 policy 增益，分割测度独立。Ch26 已把 3D teacher 与在线观察、区域表示与动作消费及独立控制分开；本次保局部训练交付与评测证据。

### [vLLM 1.0 的接口 RFC](https://github.com/vllm-project/vllm/issues/22932)

官方 issue datePublished=2025-08-14T18:56:25Z，BJT 08-15；网页用发布者时区显示 08-14。原 Proposed Change 列可插拔公开接口、私有内部件、AsyncLLM/LLM、CLI 配置与指标，评论中的要求各保提议地位。维护计划无需硬件和指标字段；未有 API 已冻结、语义版本履约或运行实现交付。

### [TensorRT-LLM 1.1.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc0)

08-15 PyPI 首包与 08-16 正式 GitHub RC 分账。[#6216](https://github.com/NVIDIA/TensorRT-LLM/pull/6216.diff) 改 PyTorch 执行器默认 sampler 配置，旧路径和兼容例测试保留；[#6563](https://github.com/NVIDIA/TensorRT-LLM/pull/6563.diff) 在 attention DP 配置满足时给 KV events 标记 rank 并由 rank0 周期收集，#6628 另为请求状态修复。RC 的事件位置、排序和完成权仍需实测，不以上传证明任意 sampler 同序列或端到端性能。

### [mSCoRe: a Multilingual and Scalable Benchmark for Skill-based Commonsense Reasoning](https://arxiv.org/html/2508.10137v1)

exact v1 §§3–5/Tables1–2/模型反侧。有限多语 seed 到加长上下文/推步后仍需人工核标签，深度、常识内容和语言本地化均可能共变。若只多生成步并不总带来相应正确率，不能从原子技能标签推普遍思维机制或跨文化真值；保既有分层和 evaluator 身份。

### [Memorisation and forgetting in a learning Hopfield neural network: bifurcation mechanisms, attractors and basins](https://arxiv.org/html/2508.10765v1)

exact v1 §§II、IV–V.3 与 Fig4–5。小网络中跟踪训练参数轨迹及吸引子分岔，强条件下解释为何某些记忆从可回收变成不再稳定；大网络主要是局部检测及数值证据，盆地变化需要另验证，不把旧模型类比成 Transformer 训练推论。比只量单次回忆失败更具诊断性，未从类比修改现有 owner。

### [Inworld Realtime TTS 1 API](https://inworld.ai/blog/introducing-inworld-tts)

官网结构化发布时间 08-15、现文标 10-17 修改，保日期和当前正文边界。与 [W31 TTS-1 论文](../2025-W31/README.md#tts-1-技术稿) 的声学实现分开；首方当前正文明确 TTS 1 API 与较大的实验性 1-Max，脚注 [1] 按生产可用 6 种／实验 5 种语言标注，不能视为全语言同等级。脚注 [3] 的 2 秒首块中位数排除网络；[4] 的厂商比较是在 US-west 客户端含往返网络、约 10 秒生成量下测首个 2 秒可播块。与 W31 Fig.10 的内部 P90 分层，且 [2] 的 WER 与说话人相似度只覆盖四说话人及生成文本，不由价格或任何一个 latency 推在线 SLA。来源现行页面未给 10-17 逐项改动内容，保限厂商声明与测量设计。

## 5. 缺口与下一步

以下是本窗终态保留项，已与采用范围隔离，不支持正面证据、Books 或无遗漏断言。仅在取得对应原件或授权后定点重开。原始日级范围见 [Daily 复用](./_sources/DAILY_REUSE.md)，周级实际请求见 [机构](./_sources/WEEKLY_ORG.md)、[工程](./_sources/WEEKLY_PROJECTS.md) 和 [论文差额](./_sources/PAPER_DELTA.md)。

- **首公开。** [Seed M3-Agent](https://seed.bytedance.com/en/public_papers/seeing-listening-remembering-and-reasoning-a-multimodal-agent-with-long-term-memory) 有 08-13 目录标注和 08-14 New #314；尚无同期可读同核心正文或可定日官方直接记录，沿 [08-14／08-15 Daily](../../08/15/README.md#5-缺口与下一步) 隔离，需原文、固定当日链接或等效首方确认。[D2F #40](../../08/_sources/daily-20250815/SOURCES.md#d2f-论文与早代码定点) 的 arXiv 技术内容可核，需要 08-08 固定 README、release 或当时完整稿判断是否有正式独立差额；迟到训练代码不代原件。
- **制品与修订。** [08-15](../../08/15/README.md#5-缺口与下一步) 的 LLMC+ 仍需当期同 kernel，Gemma 需可读同 SHA config，FastDeploy 需非受限来源的确切 `2.0.0` immutable 发布/镜像说明；已采用的上层派发证据仍止于公告。[08-16](../../08/16/README.md#5-缺口与下一步) 的 VeOmni 两个固定变更、ERNIE #1141 和 NF4 固定 patch 各需原件。OpenAI 08-13 更新只保实际更新事实，需可读上一版及当前逐段比较才判影响，见 [卡片定点](../../08/_sources/daily-20250814/SOURCES_AND_TAIL.md#两条具名时间冲突)。GLM-4.5V 08-10 上传只有可定日且公开匿名可读的早工件才会改变提前归属；已验 08-11 发行和 08-15 v4 不变。
- **当期证据层。** [Matrix-Game 2.0 早稿](../../08/_sources/daily-20250820/SOURCE_RECOVERY.md#实际触发的定点原件)也需当前可正常取得的 08-12 固定完整 PDF 才关闭早晚表格逐项相同性。Inworld 需要 08-15 固定文章或同期官方 API／计量说明才认定当前脚注的初始内容，原已确认技术族与其公开交付分账。
- **目录停点。** [08-14 独立记录](../../08/_sources/daily-20250814/REVIEW_HUME.md#08-14-机构外缺独立停止条件)、[08-15 逐源边界](../../08/_sources/daily-20250815/SOURCES.md#日频子流的实际边界)、[08-17 停点](../../08/_sources/daily-20250817/SOURCES.md#机构目录的实际停止点)覆盖 Google Research/DeepMind 学术页、Anthropic Research、Meta FAIR、Z.ai Research、MiniMax 技术流、百度旧专栏、小米旧 Blog 和日表所列各局部缺口。Ai2 Papers 需当窗日期切片；Physical Intelligence Blog 429 后止；Reflection、Thinking Machines、EverMind 需可读当窗官方目录或具名技术原件；不从当前网站、其他子流、受限请求或贴近日期页面推缺失内容。arXiv 原类限各 Daily 的可见切片，未恢复者只在精确当窗原类档或影响主线的具名新证到来时重开。
- **定点停止。** 腾讯混元沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，含发现的同身份 SGLang 适配条目，须用户明确恢复。[OpenReview Rank1](../../08/12/README.md#5-缺口与下一步)限原论坛挑战后的可见版本，不从 arXiv 邻版推论坛公开日；仅正常获得原论坛或足以改变归属的官方定日出版/同稿记录时局部重开。Google 同族 Stop 继续遵循原日停点。

窗外路由。旧稿尾部 08-18～19 的项目走 [W34](../2025-W34/_sources/ARCHIVE_DELTA.md)，含 .10991、.10995、.11291、.11360、.11551、.11553、.11575、.11733。RynnEC 与 Matrix-Game 的较晚 arXiv 只核印证与实质差额。08-21 ADEME 目录上线归 W34，可读文档回指七月披露；未恢复独立盘查全文。

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/week_acceptance`。
结论：通过

核七份 Daily 的日窗与 132 行/131 键，核实际周级入口、分页／定点停止、具名旧稿差额、25 个候选家族的日期、证据、反侧和 Books 处置。工程核 Megatron 的专家身份与维护支分离、FlashInfer JIT build+load 锁与显式 PDL、Transformers 修复依赖、SGLang exact rc 范围及 TensorRT-LLM wheel/tag 两日角色。vLLM RFC 按精确 UTC→北京 08-15，保留拟议接口身份。Ch52 的 #1895 首输出估算切换经写前与写后核验，既有 locality 与下一小节衔接及索引对象 7d037a0f4e7c8d40588de76e98b24bc2fd2d1f04 保留。

核 METR 日期元数据、原图错误修复及手工审判人口，OpenCUA v1 和 v2 的表 9 修订、VGGSounder v1/v2 文本、RynnEC 早稿来源、Matrix-Game 08-12 出品与 08-18/19 度量及 Inworld 当前文本/历史日期。对日期资格、领域材料、早稿、纯防御、安全修补及旧合作材料分层，独核 2508.08204 官方撤回、ASearcher 后版差额、邻周项目。普通排除按样本检查，未将其视为逐篇重读。V3 报告、43 个到期来源、25 候选/证据对应、42 个窗口测试、Markdown 本地链接与工作树和暂存差异空白检查通过。
