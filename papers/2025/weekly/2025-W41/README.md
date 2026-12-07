# Weekly Research — 2025-W41

**规范：** V3
**窗口：** 2025-10-05 ～ 2025-10-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:23:12+08:00

## 1. 结论

七份独立验收的 Daily 实际补充窗覆盖北京时间 10-05～11，沿用原候选表 703 行（692 个 arXiv ID 和 11 个其他键）及各日 Books。旧稿的边界误把周一至下周日当一周，又以部分提交日代公告。原始日榜恢复了相邻日期、漏项和后窗交接。CWM、Lumina-DiMOO 和 Function Tokens 的主要证据已有更早采用或有限处置。

本次有 47 个当窗新增审阅家族，35 项深入、12 项标准。1 项整合至 [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#stage-3-parameter-lifecycle)，46 项定位到书稿中已有的明确取舍。DeepSpeed 修正了逻辑参数形状和通信尺寸的交接。FlashInfer 对输入、输出各自算 stride，Megatron 把 writer 故障状态交给整个参与组。这三处的发布事实均与原有 RC 或组件行为区分开。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 10-05 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-GOOGLE-AI | [Daily 来源矩阵](./_sources/DAILY_REUSE.md)及 10-06 原策略和 DeepMind 公共防守披露定点读核；Gemini Computer Use 复用 10-08 Daily。 | 受阻 | publication 目标页历史覆盖仍不由这些正文替代；仅定点补齐已具名材料。 |
| SRC-META-AI | [Daily 来源矩阵](./_sources/DAILY_REUSE.md)及 [CWM](https://ai.meta.com/research/publications/cwm-an-open-weights-llm-for-research-on-code-generation-with-world-models/) 与 10-06 arXiv 身份、日期定点相对。 | 受阻 | CWM 已由 09-25 Daily 审主要证据。历史目标 publication 其他切片权限不变。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 10-08, 10-09, 10-10 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，已识别同身份材料亦止。 | 受阻 | 须用户明确恢复。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 10-05, 10-06, 10-07, 10-08, 10-09, 10-10, 10-11 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 10-08, 10-09, 10-10 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 10-05, 10-06, 10-07, 10-08, 10-09, 10-10, 10-11 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 10-05, 10-06, 10-07, 10-08, 10-09, 10-10, 10-11 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | [七个 Daily 日期切片](./_sources/DAILY_REUSE.md)及 [cs/new 原始公告](./_sources/PAPER_DELTA.md)独立对账；限现有论文方向与具名历史差额。 | 已检查 | 未发现需凭提交日猜补的既有窗内候选；只有特定早稿关系或必要原件限制保 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可定日条目 09-09 融资 → 10-24 AI Studio，中间所见仅营销/栏目，无另据此采用。 | 已检查 | 只签新闻档当前可见夹窗。 |
| SRC-AI2 | [Research offset 56](https://allenai.org/research?o=56) 和 [offset 60](https://allenai.org/research?o=60) 各九条。10-01 DataVoyager → 10-08 [Asta 数据说明](https://allenai.org/blog/asta-citations) → 10-16 SamudrACE。Asta 对领域科学文献引用的计数不作为系统证据。 | 受阻 | Papers 目标日期完整原目录仍沿原限制，科学用途条目无本项目新机制。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 实际四研究卡，05-29 FLUX.1 Kontext → 11-25 FLUX.2 跨本窗。 | 已检查 | 只签到该明确范围。 |
| SRC-PHYSICAL-INTELLIGENCE | [官网](https://www.pi.website/) 当次普通直接请求 429 后即止。 | 受阻 | 前次 Blog 原入口也止 429；需目标窗官方技术目录或带日期的具名原件。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-16 Bigger and Better Worlds → 10-16 RTFM；研究与观点栏目分别检查。 | 已检查 | 10-16 属 W42。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 和 [主页](https://ssi.inc/) 实查。2025-07-03 组织消息后下个可定日 2026-07-26。 | 已检查 | 只签公开可见目录。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[News](https://reflection.ai/news) 与[融资/方向原文](https://reflection.ai/blog/building-frontier-open-intelligencence)均有返回。旧公司新闻曾把 10-09 作介绍事件，现同主题原文显示 08-09；内容只支持融资/目标，无已公开训练 artifact。 | 受阻 | 缺目标期官方技术历史切片或可核事件原件；融资的标注冲突对技术候选无影响。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 与 [主页](https://amilabs.xyz/) 一并核，正式启动最早可定日 2026-03-10。 | 已检查 | 仅登记当时未披露当窗公开技术材料的目录范围。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 的 09-29 → 10-27 On-Policy Distillation，并核 [News](https://thinkingmachines.ai/news/) 10-01 Tinker → 10-29 产品更新。 | 已检查 | 10-01 Tinker 的正式产品与 Reinforce-Ada 当周论文分开；早 Notes 不重复。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 Scaling Environments Program。 | 已检查 | 只签该可见研究列表。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 09-25 ShinkaEvolve → 10-03 信托研究合作两语页 → 10-16 ShinkaEvolve in Action。 | 已检查 | 10-16 属 W42，10-03 组织合作无新技术条件。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 主页实际重定向官方不带 www，所见为 2026 公司发布，公开目录/版权层止于 2026。 | 已检查 | 仅适用官方可见入口，无本窗具名技术信号。 |
| SRC-MIND-LAB | [Mind Lab](https://macaron.im/mindlab) 跳到当前研究入口，另核 [发起研究组织的公告](https://macaron.im/mindlab/research/building-ai-that-learns-from-real-experience) 2025-12-01。 | 已检查 | 后期训练文档的 2025 研发回顾没有本周公开材料日。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 当前可见 09-30 LoCoMo → 11-18/24 的 2025 旧文段；EverCore 当前目录供识别。 | 受阻 | 旧栏目缺完整当窗目录，需带日原件或具名可核历史切片。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 预测 pilot → 10-14 MALT，[Blog](https://metr.org/blog/) 08-12 科学沟通 → 10-23 gpt-oss review。 | 已检查 | 分别限实际两个发布渠道。 |
| SRC-SAND-AI | [第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 条，[v1.0.3](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.3) 07-30 → [v1.0.4](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.4) 10-13。 | 已检查 | MagiAttention 1.0.4 10-13 交 W42；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无版本列表条目。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条、[第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 2.9 的 GitHub 和 wheel 各在 10-16、10-15。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条，[25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03 → [core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.15.0rc6 09-29 → 0.15.0rc7 10-06 → 0.14.0 10-08 → 0.16.0rc0.dev104455 10-30。 | 已检查 | 0.14 rc7→GA 实际 31 patch；单独核 0.15 rc6→rc7 的 46 patch 和同错误传播机制去重。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20 → [v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0) 10-08 → [v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1) 10-24。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.6 09-20 → 0.18.0 10-08 → 0.18.1 10-24。 | 已检查 | 实际 #7489/#7613/#7585/#7599/#7559，compiled gather、存读、搬运非同一结论。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 0.6 的 GitHub 与 PyPI 分属 10-15、10-16，窗外。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条，[v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03 → [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) 11-19。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.11.0 10-04 → 0.11.1 11-19。 | 已检查 | 0.11.0 10-03 GitHub／10-04 wheel，归 W40，旧周标题未改变。 |
| SRC-SGLANG | [第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条、[第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条，[v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) 09-12 → [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) 10-07 → [v0.5.4](https://github.com/sgl-project/sglang/releases/tag/v0.5.4) 10-26。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.3rc0 09-15 → 0.5.3rc2 10-06 → 0.5.3 10-06 → 0.5.3.post1 10-10 → 0.5.3.post2 10-16。 | 已检查 | rc2→GA 一项仅升级标签；GA→post1 78 patch，定点 #11231。09-22 确定性、09-29 DeepSeek 探索按原材料。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | 3.5.0 的 wheel 10-14、GitHub 10-21。 |
| SRC-FLASHINFER | [第 34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 条、[第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 条，[v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) 09-05 → [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008) 10-08 → [nightly-v0.3.1-20251007](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.3.1-20251007) 10-08 → [nightly-v0.4.0-20251009](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251009) 10-09 → [v0.4.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.4.0) 10-09 → [nightly-v0.4.0-20251010](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251010) 10-10 → [nightly-v0.4.0-20251011](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251011) 10-11 → [nightly-v0.4.0-20251012](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251012) 10-12。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.4.0rc4 10-03 → 0.4.0 10-09 → 0.4.1 10-14。 | 已检查 | rc4→GA 21 patch，#1865 真实差额；定点固定 split 和滑窗沿早 RC；夜版不作为独立重复。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07 → [v2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) 10-18。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.3 09-06 → 2.28.7 10-22。 | 已检查 | GitHub 10-07 `2.28.3-1` 版本说明，CUDA12 同版初工件 09-06。实验 Device API、copy engine 及单 NVLink domain 已有前窗证据，标签可见性不重复计机制。下一版 GitHub 10-18、PyPI 首工件 10-22 BJT。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条，[v4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0) 10-04 → [v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) 10-14。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.57.0 10-04 → 4.57.1 10-14。 | 已检查 | 4.57.0 10-04，4.57.1 10-14；零新增只限这条官方发行目录。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条，[v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15 → [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) 10-20。 | 已检查 | 0.16 rc0 与 rc1 夹窗，未发现本窗独立正式发布。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条，[ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) 09-20 → [ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0) 10-11 → [ray-2.50.1](https://github.com/ray-project/ray/releases/tag/ray-2.50.1) 10-19。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.49.2 09-20 → 2.50.0 10-11 → 2.50.1 10-18。 | 已检查 | 2.50.0 的 RDT alpha、shuffle 执行策略和 Serve 异步接口各验；只采用报告的实际 patch 和说明。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 06-18 规范和 11-25 RC 的发布事件夹窗；任务无新增具名提案触发。 |
| 表外：[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM/releases) | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条，[v1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) 09-30 → [v1.2.0rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0.post1) 10-14。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc0 09-30 → 1.2.0rc1 10-22。 | 已检查 | 限两个已核版本日期之间；未采用无来源的变更。 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19 → [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) 10-14。 | 已检查 | 限两个已核版本日期之间；未采用无来源的变更。 |
| SRC-OPENREVIEW | 复用 [Daily](./_sources/DAILY_REUSE.md) 已核具名旧稿。 | 受阻 | 仅保留当期精确原匿名稿/公开日端点的资格限制。Google `FDruZlKWUb` 独立 Stop 继续。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DiffuSpec](https://arxiv.org/html/2510.02358v1) | 2025-10-06 | 用扩散并行草拟，再在未完成 token lattice 选择因果候选并调草案长度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 草稿与 verifier 的可提交资格、接受长度和真实费。 |
| [ChunkLLM](https://arxiv.org/html/2510.02361v1) | 2025-10-06 | 训练适配器标注语义 chunk 和查询相关性，以文本 block 选择工作集并计迁移费；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 读取、保留与淘汰的可见性，访问稀疏与实际驻留分开。 |
| [AutoContext instance-level learning](https://arxiv.org/html/2510.02369v1) | 2025-10-06 | 把未知属性和当前实例的未执行 TODO 分开，允许从已知状态回放恢复探索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) Context 压缩需保执行状态与完整回退。 |
| [Parametric vs in-context knowledge training dynamics](https://arxiv.org/html/2510.02370v1) | 2025-10-06 | 训练语料中的冲突与频率偏斜分别影响模型如何处理参数记忆和上下文证据；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) 训练数据来源、监督结构及中后训练变化独立核。 |
| [BrowserArena evaluation](https://arxiv.org/html/2510.02418v1) | 2025-10-06 | 用真实页面任务的成对人审和步骤标签补 agent 终局评价，并检查自动裁判偏好；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 评分器人口、标签一致性及过程与终局的分责。 |
| [Dynamic expert clustering and structured compression](https://arxiv.org/html/2510.02345v1) | 2025-10-06 | 周期改 expert 分组，以共享矩阵和 residual 保留组内差异，再经分层路由选择；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) Expert 路由改变驻留、通信和功能边界。 |
| [Google SAIF 2.0 and CodeMender](https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools/) | 2025-10-06 | 将控制人、权限范围、行为可观测性及安全代码修复的独立批准设成防守门；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 信任边界、最小权限及逐步审批和审计。 |
| [Front-Loading Reasoning](https://arxiv.org/html/2510.03264v1) | 2025-10-07 | 等量预训练内把部分通用文本换成推理语料，区分预训练时点、SFT 规模及数据质量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) mid-training能力生产链、分阶段监督与门槛。 |
| [CoDA 1.7B diffusion coder](https://arxiv.org/html/2510.03270v1) | 2025-10-07 | 同一模型在 code mid-training、指令后训练后用扩散步数换质量，保留 AR 对照与 infilling 分支；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) Block Diffusion 的更新机会、延迟和质量边界。 |
| [Watch & Learn](https://arxiv.org/html/2510.04673v1) | 2025-10-07 | 成对屏幕帧逆推操作标签，把教程制成可消费的 ICL 与 SFT 两路；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) Action 接口的观察→动作识别、代理与闭环结果分开。 |
| [Hybrid Language Models architectures](https://arxiv.org/html/2510.04800v1) | 2025-10-07 | 拆开跨层编排与块内融合，检查少量全局 Attention 和递归状态对不同长度的贡献；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) Hybrid 与迁移的有状态分工及目标距离验收。 |
| [Tiny Recursion Model 技术报告](https://arxiv.org/html/2510.04871v1) | 2025-10-07 | 分离递归潜状态与答案，末一完整循环建图，并用是否已答对监督停止；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#单时钟与双时间尺度的递归) 的共享参数、运行轮次与反向信用。 |
| [Reinforce-Ada v1](https://arxiv.org/html/2510.04996v1) | 2025-10-07 | 在采样轮次预算内按 prompt 分轮收集，再固定实际梯度组并单独考察 baseline；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 零差分组补采、组准入与尺度独立。 |
| [StaMo state and motion](https://arxiv.org/html/2510.05057v1) | 2025-10-07 | 让状态重建与相邻状态差共同充当动作消费者的潜表示，分开图像、动作和闭环；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) Dynamics 表示的压缩、动作可读以及干预指标。 |
| [PARS pairwise serving schedule](https://arxiv.org/html/2510.03243v1) | 2025-10-07 | 输出长度绝对预测难以稳定时，学习相对排序用于短请求优先，并设超时晋升；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 调度短期优先级、尾部饥饿及 fallback。 |
| [Hierarchical Preference Learning for Agents](https://arxiv.org/html/2510.03253v1) | 2025-10-07 | 把完整轨迹偏好和本地动作组偏好分阶供训练，避免只对单步或最终回报优化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) 偏好单位、覆盖与不同反馈粒度。 |
| [Distributed Training with Decoupled Momentum](https://arxiv.org/html/2510.03371v1) | 2025-10-07 | 分开内环累积的动量和节点同步的稀疏选择，核层间学习状态与通信账；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 减少通信频率和改变训练状态的代价应分开。 |
| [LEGOMem procedural allocation](https://arxiv.org/html/2510.04851v1) | 2025-10-07 | 同一工作流的协调者与执行者分别消费全局或子任务的程序记忆；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) 派生 Memory 的结构、消费角色、适用边界。 |
| [HyperVLA](https://arxiv.org/html/2510.04898v1) | 2025-10-07 | 从任务上下文生成小策略参数后复用，分开条件适配周期与每次动作前向成本；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) Action representation 与 Latency and control frequency 的条件/时钟。 |
| [Staircase Streaming](https://arxiv.org/html/2510.05059v1) | 2025-10-07 | 聚合器先消费多路首块，后续块与生成重叠，首包、最终质量及段间停顿分开验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 返回首 token 后持续执行与整个输出节奏。 |
| [StructPrune](https://arxiv.org/html/2510.03246v1) | 2025-10-07 | 按跨层目标协调结构化剪枝，但将设备上的当前子问题和全局状态分开核费；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 驻留、工作集和迁移等物理内存身份。 |
| [Distillation data audit](https://arxiv.org/html/2510.04850v1) | 2025-10-07 | 在已知蒸馏成员的对照上核查概率偏差的审计资格，以及普通会员检测器失配；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 数据 provenance、检测器证据及构念资格。 |
| [The effect of example delimiters](https://arxiv.org/html/2510.05152v1) | 2025-10-08 | 把 30 种单字符示例分隔纳入 ICL 评估身份，保留模型变大及 naive SFT 的负结果；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 完整评估对象包含 prompt 模板、位置、适配与真实人口。 |
| [VeriGuard defense](https://arxiv.org/html/2510.05156v1) | 2025-10-08 | 防护规则的形式化证明、运行时从证据映射到实参以及允许/阻断后的效用分别验收；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) Policy-as-Data 与外围信任边界，准入与真实执行分开。 |
| [Context Denoising Training](https://arxiv.org/html/2510.05862v1) | 2025-10-08 | 训练时对目标条件的关键 token 找证据并强调，区分训练辅助与上线可观察信号；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 有效利用、读取竞争与任务依赖的跨长短上下文身份。 |
| [OptPipe](https://arxiv.org/html/2510.05186v1) | 2025-10-08 | 受显存约束的 activation 搬移、通信和 pipeline 次序共同进 MILP，执行计划可缓存但须绑定负载；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) Pipeline 的泡沫、激活生命周期、离线排程和工作负载资格。 |
| [DeepSpeed v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0) | 2025-10-08 | 模型使用真实参数形状而 collective 需要等长分片；版本同时修正保存与异步 offload 的独立身份；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md) Stage 3 Parameter Lifecycle，真实参数形状与传输尺寸分开。 |
| [Megatron Core 0.14.0 GA](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) | 2025-10-08 | 异步 checkpoint 的局部 writer 失败必须跟所有参与 rank 的最终状态共同发布；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 异步保存最终异常与跨 rank 完成状态及已提交世代。 |
| [BuilderBench](https://arxiv.org/html/2510.06288v1) | 2025-10-09 | 把无任务目标探索和冻结任务评测分开，检查无监督探索账与挑战复杂度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 测量分布、监督开放状态、参考目标与线上成功分开。 |
| [VeriEquivBench](https://arxiv.org/html/2510.06296v1) | 2025-10-09 | 双向核实现与 formal spec，再用语义层核用户目标，显式找出弱规格；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 执行、规格、实现与用户意图的四个评估层。 |
| [MobilePicasso 4K editing](https://arxiv.org/html/2510.06295v1) | 2025-10-09 | 将全局编辑、受限超分与 VAE tile 交接解耦，评估重叠预算和 seam 质量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 图像生成的分段代价与空间信息在阶段间传递。 |
| [FlashInfer v0.4.0 GA](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.4.0) | 2025-10-09 | 对持久 paged kernel 将非连续 Q view 的读索引与连续 O 的写索引分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md) Kernel 怎样保持语义及分页坐标交给其它算子时的布局资格。 |
| [BaRP preference-conditioned routing](https://arxiv.org/html/2510.07429v1) | 2025-10-10 | 仅观测被选模型得分时把质量与封顶费用组合成偏好条件决策，并把探索与服务分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md) 网关路由选择、预算与模型目录依赖。 |
| [OpenRubrics](https://arxiv.org/html/2510.07743v1) | 2025-10-10 | 联合训练可解释 rubric 生成和基于 rubrics 的奖励模型，区分可用判断与代理评审；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 奖励对象、读出训练与独立于 reward 的评价。 |
| [A2Search ambiguous QA](https://arxiv.org/html/2510.07958v1) | 2025-10-10 | 用搜集替代答案和证据验证扩展单 gold，奖励按集合命中及漏项分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 构念、参照及信息通道和 Scorer 资格。 |
| [Training-Free GRPO](https://arxiv.org/html/2510.08191v1) | 2025-10-10 | 组内相对结果驱动经验总结并写入提示，在上下文而非参数内更新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) 从原始轨迹提炼可撤回经验、隔离跨任务消费。 |
| [DeepMiner beyond turn limits](https://arxiv.org/html/2510.08276v1) | 2025-10-10 | 受限工具响应窗口配合训练切片，区分整轨反馈与子序列监督资格；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) Context Compression 的工具副作用状态、引用与恢复。 |
| [First Try Matters](https://arxiv.org/html/2510.08308v1) | 2025-10-10 | 在首候选答案后区分重申、纠正与使对变错，分别核观察和实际早停；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md) 反思干预净值、继续生成或停止的条件。 |
| [DeepPrune](https://arxiv.org/html/2510.08483v1) | 2025-10-10 | 按未完成轨迹预测最终答案等价的分簇，分开保覆盖与剪枝节费；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) Parallel Sampling 中 coverage/selection 与 selector 净开销。 |
| [RLKV reasoning heads](https://arxiv.org/html/2510.08525v1) | 2025-10-10 | 将检索 head 和对完整 KV 的推理敏感 head 分开，通过局部门控试验保留选择；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 缓存压缩的关键状态、混合 exact/approx 与验收。 |
| [Agent Learning via Early Experience](https://arxiv.org/html/2510.08558v1) | 2025-10-10 | 从专家状态收单步替代动作的真实下一观察作监督，区分世界预测与解释性反思；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) Action 的观察状态、预测条件、可验证后果与实际消费者。 |
| [NaViL native MLLM](https://arxiv.org/html/2510.08565v1) | 2025-10-10 | 分别伸缩 LLM 与视觉 encoder，并在受控任务内定义视觉边际收益阈值；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) Fusion 与消费者适配的模态分配及数据训练边界。 |
| [OBCache](https://arxiv.org/html/2510.07651v1) | 2025-10-10 | 把 KV eviction 当 attention 输出局部扰动，K/V 的作用不同再约束评分/保留；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) Cache 淘汰目标、访问统计与消费者质量。 |
| [ToolExpander](https://arxiv.org/html/2510.07737v1) | 2025-10-10 | 对固定 rollout 仍无可用信号的工具题，用少量示例和自生成示例分别扩训练支持；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 零差分组的补采、复用与动作监督身份。 |
| [Local MAP sampling](https://arxiv.org/html/2510.07343v1) | 2025-10-10 | 区分从后验抽样与特定测量下按局部 MAP 重建，保比较目标和费用；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 生成控制中测量约束、迭代更新与输出资格。 |
| [SGLang 0.5.3.post1](https://pypi.org/project/sglang/0.5.3.post1/) | 2025-10-10 | EAGLE bigram key、实际 KV 位置与尾 token 回收分开，避免无 owner 的未匹配位置；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) Cache Tree 统一 identity、分开多种物理状态及释放角色。 |
| [Ray v2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0) | 2025-10-11 | 传对象引用可保留源 tensor 直到消费；分清 mutable 引用、Object Store 拷贝及通信入组条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) 带身份/owner 的 point-to-point 与仍可变缓冲区的读取资格。 |

## 4. 证据与知识整合

### [DiffuSpec](https://arxiv.org/html/2510.02358v1)

§§4.1–4.4、5.1–5.3/Table 1–2/Fig.6 将 Dream-7B 草拟和 AR verifier 分开，lattice 搜索只是提案策略，终采约束仍由原 verifier 决定；attribution 用 CPS/ADL 对照及草拟、搜索和验证分别计时。不同 target 的训练型方法只作背景，Spec-Bench 固定质量点、硬件和 autoregressive 基线外无法使用作者的耗时倍率；源端需要分别核单请求、并行和失败替回。

### [ChunkLLM](https://arxiv.org/html/2510.02361v1)

§§2.1–2.3、3.2–3.3/Figs. 1–2、4–6/Tables 1–4 比较 chunk segmentation、QK 选择与局部缓存工作集，LongBench、NIAH、PG19 和短文任务分开。选中的 KV 比例不代表全部持久 KV 体积，语义分块、边界预测、CPU/GPU 传输及未保片段的长尾召回均付费，不能单看固定 64k 检索给真实服务承诺。

### [AutoContext instance-level learning](https://arxiv.org/html/2510.02369v1)

§§4.1–4.3/Figs.2–3、§5/Tables 1–4 与附录环境步数比较，Unknown 是待观察字段，TODO Forest 存假设、选中的状态根与动作/任务结果。TextWorld/ALFWorld/Crafter 重放和预算可控；生产环境副作用、快照资格、外部状态漂移须独立验，摘要不能补没观测字段。提取与回放均计成本。10-07 Replacement #1739 的 v2 只换 arXiv 戳和摘要一段，方法、评价表与附录正文的抽取文本一致。

### [Parametric vs in-context knowledge training dynamics](https://arxiv.org/html/2510.02370v1)

§§2–5/Figs.3–7 用合成实体、冲突与未知例拆参数答/上下文答/同题冲突三个测试。人为语料不一致使部分模型更常转向参数答案，Zipf 曝光能保若干未见实体使用上下文，单纯偏斜仍未建立可靠参数偏好。Pythia 观察不从合成对照继承因果；上线来源权威、事实真实性和噪声成本另验。

### [BrowserArena evaluation](https://arxiv.org/html/2510.02418v1)

仅核 §§4.1–4.4/Figs.1–3 及 §5.1 的一般测量，109 user-submitted task 的回合与补招人审、VLM 成对一致率不是同一个人口。按选择进入的页面、任务、模型工具/版本、等级不确定性和 evaluator 分类解释，累计步骤标签不能替整体任务成功；不采用受保护交互的绕过操作。真人翻看及多次裁判费用独立。10-08 Replacement #890 的 v2 只换 arXiv 戳并合并摘要末两句，方法和评价的抽取文本一致。

### [Dynamic expert clustering and structured compression](https://arxiv.org/html/2510.02345v1)

§§3.1–3.5、4.1–4.3/Tables 1–3 比专家参数/激活相似性触发分组、共享与低秩残差以及共享后两阶段 gate。GLUE、WikiText-103 与内部负载/吞吐只是该训练、模型、路由和部署对照，分组稳定要算 optimizer 状态替换、重组通信和新的热点，以及一致质量下的吞吐。逻辑压缩不证所有 expert 可互换或跨拓扑提速，保原路由/分组。

### [Google SAIF 2.0 and CodeMender](https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools/)

官方策略页 `2025-10-06T13:00:00Z` 即 BJT 21:00，与 [DeepMind 防守案例](https://deepmind.google/discover/blog/introducing-codemender-an-ai-agent-for-code-security/) 合并为一个技术事件，只采保护性原则和最后人工批准、回归/安全审核的分工。风险图及奖励计划属于治理，厂商列举的已提交补丁数不是修复 recall、误修率或代理独立有效性。按真实变更与授权范围核验测试、审计、回退和维护者时间，不采自动发现技术、攻击或漏洞复现。

### [Front-Loading Reasoning](https://arxiv.org/html/2510.03264v1)

§§2.1–2.3、4–5/Tables 1–6 先按同 1T 预算核基座差别，再核统一 SFT 与专门 SFT 的不同对照。取消早期推理配比的模型在其设置下未被双倍 SFT 追上。与此并存的是加倍混合质量 SFT 几乎没提高均分、数学反退，优质补料是另一分支。这里改变的是内容配比及阶段，不等规模、数据家族、污染风险已完全控制；额外清洗/配比和训练成本都按侧分别计。新分布须重新做阶段对照。

### [CoDA 1.7B diffusion coder](https://arxiv.org/html/2510.03270v1)

§§4.2–4.5、5/Table 4/Fig. 3 区分 TPU 训练、Humaneval/MBPP(+)-pass@1 模型对照与在同一 CoDA checkpoint 改 32–768 步的曲线；不能把步数当生成 token 或跨加速硬件有效吞吐。大模型反优的单项、不同 AR/DLM 批处理口径和置信选择成本均保留。只按作者的代码负载与阈值选择采样配置。

### [Watch & Learn](https://arxiv.org/html/2510.04673v1)

§§3.1–3.3、4.1–4.2/Fig. 2/Table 1–3，先核训练的状态转移来源及在留出 Mind2Web 的逆标注，再读同教程轨迹用于 OSWorld-Verified 的 ICL 与 SFT 对照。每秒采样转成前后帧，剪切、隐含动作及多次操作可使转移反推不可辨；离线 action 一致度与环境任务成功各自报告。视频检索、标注模型、持有凭据与执行验证按管线计费，不以观察归因批准桌面普遍自动执行。

### [Hybrid Language Models architectures](https://arxiv.org/html/2510.04800v1)

§§3.1–3.2、4.2–4.6/Table 5 与 ratio/order 对照只纳入设计实验。固定主要的 1B/60B-token 网格，跨层是不同层分别承担递归或历史读取，块内是同一层加入两条计算并融合。更大的 Transformer 分支在该控制中提高质量但牺牲效率，过多混合比例与位置变化仍需单独评估。4.4 的计算/模型预测与长上下文指标并读，规模结论止于 §5 限制；不据小型网格写任意模型的层配方。

### [Tiny Recursion Model 技术报告](https://arxiv.org/html/2510.04871v1)

[10-07 原榜 New #914](https://web.archive.org/web/20251007141818id_/https://arxiv.org/list/cs/new#item914)。[作者页](https://alexiajm.github.io/2025/09/29/tiny_recursive_models.html)当前标 09-29，已有 y/z 递归、约 7M 及 ARC-AGI 舍入结果。精确 v1 §§4.1、4.3、4.6 和 Tables 1、3 增加训练图与消融：先无梯度推进 T−1 个循环，最后一轮的 n 次潜状态更新与一次答案更新完整反传，跨深监督段仍 detach。共享模块以是否输入 x 区分两种更新。停止头以当前答案是否完全正确作训练标签，移除原 Q-learning 继续目标所需的第二次前向，未知答案上的校准仍需另验。Sudoku-Extreme 有相近有效深度比较，但配置和全部计算并未匹配，较深展开也出现回退或 OOM。Ch17 已分别解释参数共享深度、前向与反向信用及停止的资格。这里只补 W41 的精确方法和消融。

### [Reinforce-Ada v1](https://arxiv.org/html/2510.04996v1)

§§2.1–2.3 Eq.6–8、3.1–3.2/Fig. 3–4/Table 1 核从主动池退出和固定训练组是两次决策，困难组得到更多采样机会，不等效把梯度组增大。全采样池均值与下采样梯度组角色不同，作者在其实验的 baseline 中去掉奖励标准差，不能和动态采样效果合并成同一因果声称；额外采样、同步及候选替换的费用须实测，Table 2 的 8×H100 单步对照确有额外成本。v2 10-10 是提交，原榜 10-13 Replacement #935 属 W42，见附件。

### [StaMo state and motion](https://arxiv.org/html/2510.05057v1)

§§3.1–3.4、4.2–4.5 读两 token 图像压缩和前后潜状态之差，再比 world modeling、动作线性探测、VLA co-training、实机各自证据。基座 OpenVLA 和视频来源变化各自影响，差分携带动作线索并不证明相同变化只有一种控制成因；VLA 的账还包含 encoder、decoder 和额外视频，对真实时限与安全须实际闭环。

### [PARS pairwise serving schedule](https://arxiv.org/html/2510.03243v1)

§III-A/B、§IV-A/D/E/Fig.2/Tables II、IV–V，以受测基座的多次跑样和相对排名监督替迟滞难测的精确生成长度，default 2 minute 老化防无限推迟。排序误差、预测器成本和输出长度随模型解码规则变不是可忽略项；Kendall τ 与受测 scheduler latency 另列，其他模型/并发到来需再验尾等待，不以短任务变快保证所有组 SLO。

### [Hierarchical Preference Learning for Agents](https://arxiv.org/html/2510.03253v1)

§§3.2–3.4、4.2–4.4、Tables 1–2/Figs.4–5，SFT 起点后以逐层调动作组长与对比难度驱动 Group-DPO。两个 Qwen 模型与三个 benchmark 中局部动作与轨迹目标格不同；不同粒度来源有重叠，不能把更好的组合归为某一个目标或真实长期因果。对比 pair 获取、生成和课程搜索另计。

### [Distributed Training with Decoupled Momentum](https://arxiv.org/html/2510.03371v1)

§2.1、§§3.1–3.2/Figs.1–2/Tables1–2，跟 DDP、两种 DiLoCo 间隔比训练初期变慢、后程 loss 及通信字节，2/4 节点和小 GPT-Neo-X/ResNet 限比较。top-k 改大小也改误差/收敛，不能从 GB 差推出等目标训练时间；聚合、压缩、动量恢复和失败通信都需量，未授权无损和规模普适性。

### [LEGOMem procedural allocation](https://arxiv.org/html/2510.04851v1)

§§3.1–3.3、§4/Tables 1–3/Fig.4 比动态检索、QueryRewrite 与 placement、含或不含解释的记忆。测得不同团队/任务层与 placement 受益不同，不能把步骤少直接当完成质量或生产费下降。存库、权限和回退记录按角色与版本绑定，自动写入过期经验须保原始可审路径。

### [HyperVLA](https://arxiv.org/html/2510.04898v1)

§§3.1–3.3、§4/Tables 1–4 比共享视觉 encoder 与 HN 生成小动作网络；Table 3 的 L4 单步测量，参数生成、换任务和重复使用长短需另计。SIMPLER zero-shot 和 fine-tuned LIBERO 是不同人口，非完整真实控制时延、安全或所有泛化保证。保完整 VLA 或重生成的实际开销与退路。

### [Staircase Streaming](https://arxiv.org/html/2510.05059v1)

§§2.1–2.3、§3/Table 1/Figs.2–3 检查首小块、后续块与 prefix-cache 替代设计。MAD 的 ArenaHard 在 50.8→45.9，有真实质量代价；MoA 变化不同。作者用 1×H100 聚合器测 TTFT/TPS，提案端 Together API 并跳过首块最慢两路；缓存分支与可见输出身份、首包、整体 tokens、段间停顿、弃选费用分开验，不能泛推供应端所有过载。

### [StructPrune](https://arxiv.org/html/2510.03246v1)

§§3.1–3.5、4.1–4.3/Tables 1–4、附录 B/C。全局耦合由局部重建和层级重要性预算传播，按层处理把设备驻留限制到当前工作集。标题复杂度以观察到的层数／宽度关系理解，非任意 shape 或含全 CPU/IO 状态的界；连续松弛与按阈值取离散 mask、固定 sparsity 质量各自验证。OPT 与 LLaMA-2 启发式的峰值读数没有说明训练与部署普遍吞吐。

### [Distillation data audit](https://arxiv.org/html/2510.04850v1)

仅采用评估污染审计边界。§§3–4/Figs.2–3、§5/Tables 1–2、Figs.4–5 比传统置信方式与蒸馏模型的受控成员/非成员，AUC 和极低误报目标分开。模型身份、生成对齐和成员标签明确时才支持这一 population，不能用于证明任意外部私有训练集含某条数据；短前缀、访问权限与还需独立真实记录分别是限制。

### [The effect of example delimiters](https://arxiv.org/html/2510.05152v1)

§§3–6/Figs. 2–6、Tables 2–3、Appendix D。固定若干模型/任务重新拼示例，多个家族呈明显分数波动，放大 Llama 并未消除；随机变化分隔符的直接 SFT 未稳定解决，说明分隔格式有部分改善。词典查找上的注意力探针只有局部解释力，跨题任务正文、模板或分词改变须独立验。评估保每一条件的 prompt 版本、token 与群组统计，不把最佳字符当全局默认。

### [VeriGuard defense](https://arxiv.org/html/2510.05156v1)

仅采用防护证据。§§3.1–3.3、4.2、5.1–5.3 明确证明范围由形式状态与规则前后置条件决定，运行时实参可由模型映射得到；如果输入状态或身份错了，证明本身不能批准真实请求。作者比较逐步拦截/终止下合法效用及违规观测，须按受测 policy 与状态覆盖解释；不以其计数承诺任意部署、无误拒或整个流程端到端安全。自动映射不可靠时采用受验证的确定性接口/保守阻断，并核误拒、日志和验证成本。

### [Context Denoising Training](https://arxiv.org/html/2510.05862v1)

§§3.1–4.2/Figs. 3–6、§§5–6/Tables 1–2 读目标输出相关 integrated gradients 和较便宜定位，再用 denoised context 做训练强调。区分合成任务有真值的定位、LongBench-E 同训练源可对照的分组与其余横向结果。目标答案提供的监督在上线不能作为 gate，噪声水平、标签及标注/归因代价限训练配置，注意力图非全模型因果证明。

### [OptPipe](https://arxiv.org/html/2510.05186v1)

§§3.1–3.3、4.1–4.3、§5/Table1/Figs.5–6 读调度变量、最大驻留/资源约束、offline cached schedule 与 online 路径。求解 300s 或 1000s time limit 取当时可行解，OOM/分钟级搜索和负载反变化是实际约束；不能据有限负载秒数宣布全局最优或 Training 到收敛净收益。峰值、CPU offload 带宽和版本漂移须独立量。

### [DeepSpeed v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0)

[#7489](https://github.com/deepspeedai/DeepSpeed/pull/7489) 及 [tag `z3.cpp`](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.0/csrc/compile/z3.cpp#L66-L163) 最终按真实形状计算补齐接收区，NCCL 等长发送本地 contiguous 分片，完成后截取真实参数。注册只交换由形状推得的等长尺寸，仍需核实际 payload 与 rank 次序；测试是 2 rank/padded 路径代码，未运行。另 [#7613](https://github.com/deepspeedai/DeepSpeed/pull/7613) 的 optimizer NVMe 文件保存和读取加各 rank 子目录，按节点本地/共享 storage 选 rank，解决该名称竞用，完整 commit 与 resume 仍需别验。[#7585](https://github.com/deepspeedai/DeepSpeed/pull/7585) 和 [#7599](https://github.com/deepspeedai/DeepSpeed/pull/7599) 区分 universal optimizer subgroup 转码与 world size 加载，两项须用目标拓扑对账；[#7559](https://github.com/deepspeedai/DeepSpeed/pull/7559) SuperOffload 异步 CPU-Adam 结果必须等相关状态完成，后续版本的 param-group 修订不可回投。通信、padding、I/O、CPU 与失败回退分账。

### [Megatron Core 0.14.0 GA](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0)

[0.14.0rc7→GA](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.14.0rc7...core_v0.14.0) 31 个 patch，定点 !3837（11/31）把异常/缺 worker 结果包装后交汇总，协调者把故障标志 broadcast 给同组 rank，不仅在协调者抛异常；详细异常仍留协调者。补 rank2/worker2 mocked OSError，非节点失联保证或全拓扑原子提交。另 !4029/!4030 的 overlap 属不同 gate，不将整个 release 条目都算首发。并行分支 [0.15.0rc6→rc7](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.15.0rc6...core_v0.15.0rc7) 46 个 patch，轮子 10-06；其 !3819 也交同一错误传播，不重计。!3888 将静态推理请求 ID 接口从数字字符串改整数，仅迁移事实。

### [BuilderBench](https://arxiv.org/html/2510.06288v1)

§§4–7/Figs.6–7/任务附录比较构造积木、接触和稳定性的模拟约束。12 个低复杂度任务的 MEGA/SFL 对照使用无目标探索，而直接在测试目标上训练是上界分支，不计同条件泛化；一般 LLM 的接口与物理执行又不同。环境调用数、动作状态恢复和人造 task population 须公开，不从仿真分推出真实操作安全。

### [VeriEquivBench](https://arxiv.org/html/2510.06296v1)

§§2–3、§5/Figs.1、3–6、Tables 2–4 和附录区分 Dafny 可完成证明、相同正式规格中实现决定输出空间、把规格转回自然语言后与意图比较。给定前置条件下的 counterexample 揭示弱后置条件，形式相容无法批准编译路径、推荐模型或自然语言的真实充分性；超时/unproved 与反例、标签迭代及验证成本分开，保持项目已有证据层次。

### [MobilePicasso 4K editing](https://arxiv.org/html/2510.06295v1)

§§3.1–3.4/Figs.2–4、§§4–5/Tables 1–4。将全局编辑与高分辨率局部处理分路径，比较 tile 相邻 padding 与重叠对边界和费用影响。4K 无 tiling 的设备基线 OOM，报告其替代测量不能做同机净收益；MagicBrush 与高像素纹理/边界和人评人群不同。按设备、阶段、中间产物实际驻留和上下文宽度记录，不能从固定图像推任意长视频或无 seam。

### [FlashInfer v0.4.0 GA](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.4.0)

PyPI rc4 10-03 到 10-09 GA 的[精确比较](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc4...v0.4.0)有 21 个 patch；[#1865](https://github.com/flashinfer-ai/flashinfer/pull/1865) 明确原 write-through 使用 Q stride 写 O，换成 O 的 num heads 与 `HEAD_DIM_VO` 算 stride，新增 split QKV 的非连续 Q 对照。读写 shape 相容仍需各自 stride，不推所有 kernel 路径/布局；未运行 CUDA。#1661 滑窗外 tile 与 merge barrier、#1675 FA2 和 tensor-core decode 固定 split、#1680 参数入口属于较早 RC 家族（见 [W38](../2025-W38/README.md#4-证据与知识整合)），本次 GA 不重新计。nightly 同版本名仅按实际工件日期。

### [BaRP preference-conditioned routing](https://arxiv.org/html/2510.07429v1)

§§2.1–2.4 Eq.1–7/Alg.1、§§3–4。用完整既有 benchmark 日志模拟只看被选 arm 的训练，服务侧再固定 greedy。RouterBench 与两个 QA 人口 OOD 不等在线客户/价格冲击，费用经截帽，强模型未试的逐样本反事实未知，单臂探索的差体验与评分开销应计。定点结果不授生产迭代收敛、任意价格漂移或真实偏好识别。

### [OpenRubrics](https://arxiv.org/html/2510.07743v1)

仅采用一般任务。§§4.1–4.3、5.1–5.3、5.5 比 rubric 生成/过滤、逐条检查与聚合，以及离线 policy 训练对照。逐条判断可读有助发现缺项但共同模型偏差不等独立参考，合成标准的覆盖与验证不能由下游单分证明；生成、列项评分和额外上下文都计费。没有足够证据为任意部署出结论。

### [A2Search ambiguous QA](https://arxiv.org/html/2510.07958v1)

§§3.1–3.2、4–5/集合 P/R 与 Appendix D/E 检查同源搜索、多个裁判验证和语义聚类，再核人工抽查只对选中标注有效。模型搜到、裁判认为支持、真实回答完备是三个口径；自动扩充不能当开放世界 oracle。集合评分对多猜/漏答有差别，搜索、过滤、裁判和生成的预算均入账，跨语料须重做证据覆盖。

### [Training-Free GRPO](https://arxiv.org/html/2510.08191v1)

§§2–4、Tables 1–5 先区分分组相对结果与语言总结操作，后对固定权重模型的 AIME 与 WebWalkerQA，以及跨域/成本观测。受检经验内容和采集 rollout、总结、提示负载都计费，跨域退化须按任务重新验收；权重未更新不等于无训练数据或免费，也不能从框架名推与 GRPO 梯度等价。

### [DeepMiner beyond turn limits](https://arxiv.org/html/2510.08276v1)

§§3.1–3.3/Fig. 3、4.1–4.4 读只移除旧工具回复（保留占位与其他消息）及训练最长工具轨迹切多个窗口，再核同轨最终回报分派序列。适用本文搜索任务的任务设置，某条旧证据被移除后成功难以归因，重取的尾成本与完整状态退路须并计；不把减少上下文当任意中断恢复或证明所有子窗口信用有效。

### [First Try Matters](https://arxiv.org/html/2510.08308v1)

§§2.1–2.2/Figs. 2–5 的候选由 LLM 抽取并有人审抽样，对八模型五组数学题，确认型超过九成与晚程开销呈共存，少数纠错或误改仍重要。§§3–4 区分训练对照里的修正轨迹和真正接管输出的停止实验；不能把第一候选和最终答案事后一致直接当运行时知道正确。停止需算模型与任务换分布时的错停和额外解析费用。

### [DeepPrune](https://arxiv.org/html/2510.08483v1)

§§3.2、4.1–4.2、5/Tables 1–3、Appendix B/E 把答案等价标签与前缀是否能判断分开，浅语义近似和训练 judge 存在误并，最大簇也不保证是正确簇。online 样本多模型/三套 benchmark 的 accuracy 与 Token Consumption 独立，Table 3 阈值过低的覆盖/准确率退化是实际反侧。仍须算 judge 费用、批次调度和尾时延，不把作者 token 降幅当部署吞吐或可靠早停保证。

### [RLKV reasoning heads](https://arxiv.org/html/2510.08525v1)

§§3.1–3.3、4.2–4.5/Figs.5–7/Table 1、Appendix A.4。在两个 reasoning checkpoint 的 mixed attention 中比较保完整 KV 或局部缓存，强化信号依据任务表现学 gate。作者对已排序 head 压缩测出不同退化形态，高 sparsity 重复和降分、不同模型敏感度差保留；这些干预只支持受测层、head、模型、任务及 compression 规则，不推唯一普适 reasoning 机制。真实内存/吞吐还须绑定输入输出长、kernel layout、选择成本和负载。

### [Agent Learning via Early Experience](https://arxiv.org/html/2510.08558v1)

§§4.1–4.3、5.1–5.4/Tables 1–3/Fig.3、§6.2–6.3。分支由已知专家状态开始，先执行收次态。IWM 学状态转移再回模仿，SR 使用作者模型比较专家与替换动作的解释，不把生成解释当环境标签。八环境内及 OOD 结果幅度不同，后接真 RL 只匹配三个备好接口的环境；环境访问、状态还原、采集和 judge 费用计，不推广全轨无奖自学或安全执行。

### [NaViL native MLLM](https://arxiv.org/html/2510.08565v1)

§§3.1–3.3/Figs. 2–7、§4。用共同 meta-architecture/目标、给定数据和主干尺寸拆启动 checkpoint、modality expert、参数预算下深宽与双侧规模。视觉 encoder 单边放大并非处处有效，按 1% 相对 75M validation loss 选择饱和点依赖阈值和人口，不能拿拟合规律授权通用比例。§4 最终模型还改变阶段、可训参数及数据，部署须计入视觉 token、主干计算、分辨率和端到端任务回归。

### [OBCache](https://arxiv.org/html/2510.07651v1)

§§3.2–3.5/Fig.1–2、§4/Tables1–3 和附录读局部层输出平方差，二阶近似省下完整逐 token oracle，K/V 耦合、真实分布和早 token 偏向仍有限。动态 decode 与 prefill 只在受测 Llama/Qwen/预算和 LongBench/NIAH/PG19 下比较。统计评分需要真实更新费与缓存身份，不报告理论全局最优或无损。

### [ToolExpander](https://arxiv.org/html/2510.07737v1)

§§3–5/Tables 1–8。训练时借 few-shot 产生相对反馈，另一分支让模型提炼自己的前置示例，分别测 BFCL/API-Bank/ACEBench。弱模型 GRPO collapse 是明确反侧；初始化、样本重加权/重新抽样及各路径有效调用人口须分账。题内借示例的探索不授任意工具执行或跨任务真实能力，预算应含失败试样和评分。

### [Local MAP sampling](https://arxiv.org/html/2510.07343v1)

仅看通用图像恢复。§§3.1–3.2、4.1–4.3、§5/Figs.2–4/Table 1；把局部优化的采样路径与后验抽样和全局 MAP 分开，用二维例子及去模糊、修复比较任务范围。求解额外步数、已知算子与噪声、线性前提与非线性近似独立；图像指标不能证明真实后验、任意测量可反演或科学应用。

### [SGLang 0.5.3.post1](https://pypi.org/project/sglang/0.5.3.post1/)

PyPI rc2/GA 同为 10-06，GitHub GA 10-07，[rc2→GA](https://github.com/sgl-project/sglang/compare/v0.5.3rc2...v0.5.3)原一条版本与文档、Docker 版号 diff，无新增实现，[GA→post1](https://github.com/sgl-project/sglang/compare/v0.5.3...v0.5.3.post1)才有 78 patch。定点 [#11231](https://github.com/sgl-project/sglang/pull/11231) 中 n-token 到 n−1 bigram keys，更新 chunked prefix 的旧长并防 unmatched KV 跨完成/未完成的两条回收路径被遗漏，测试覆盖两个资源池与 EAGLE 命中；这不能签缓存命中率、所有页面变体或真实内存压力。在该版本另观察 gRPC streaming 改动与 CI 回归，不能因 router 启动就授相同首包和取消语义。10-16 post2 另属 W42。

### [Ray v2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0)

[v2.50.0 RDT 文档](https://docs.ray.io/en/releases-2.50.0/ray-core/direct-transport.html)和 [#54459](https://github.com/ray-project/ray/pull/54459)：NIXL transport 支持消费 CPU／NVIDIA tensor，要求参与方装 NIXL，和 Gloo/NCCL 预建 collective group 分支不同；它可被 `ray.get()` 消费，actor 对源 tensor 原地修改仍可能被消费者观察。alpha 限定 actor/torch 等，未立普遍跨进程不可变对象、失败自动透明回落或零 copy/吞吐保证。[#55510](https://github.com/ray-project/ray/pull/55510) 的 Ray Data 默认 shuffle 从 sort 转 hash 与 [#57575](https://github.com/ray-project/ray/pull/57575) 重试修正是另外的数据执行分支。RDT 时点不能替 Data 延迟或 Serve alpha broker/重复消费验收。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。指定材料到达才定点重开。

- 七个实际日窗无缺日。[旧稿差额、原始日期和筛除](./_sources/PAPER_DELTA.md)已逐家族处理；[原始请求索引](./_sources/EXACT_SOURCE_INDEX.json)保留范围和身份。13 个原榜 10-13 New 的旧稿错位及 Reinforce-Ada v2 Replacement #935 交 W42。正文的局部实验、压力、作者版本与未决问题只支持列出条件，禁止回填新版本的结果或用别家族正面证据解旧矛盾。
- Google 目标期 Publications、Meta Research/Publication、Qwen 两个历史目录、Z.ai Research、MiMo 无日期博客和 MiniMax 三入口保持各日原有效停止。Seed US papers 可见 85/94，US blog 40/45、中文 blog 41/49 的不同集合不互替。OpenAI 10-05 可见 RSS 及当前 Research 只到相邻主题/目录的实点。分别需目标期可核原发布或目录切片，仅重开相关项。既有 [原始 Daily 链](./_sources/DAILY_REUSE.md)列清各次停止位置。
- [机构回执](./_sources/WEEKLY_ORG.md)的 Ai2 Papers、Physical Intelligence 429、Reflection 历史技术日期及 EverMind 当期目录差额各需对应带日原件。可见边界和发布角色经过有限检查，不用于把历史缺段认成空周。[工程回执](./_sources/WEEKLY_PROJECTS.md)保留版本差分及前后边界。
- 具名匿名稿、旧 artifact 日期及 version 关系沿 [论文回执](./_sources/PAPER_DELTA.md)。原新榜解决与原 arXiv 版本相关的时间，不恢复旧匿名稿或按需扩大检索。尚缺构成独立采用的首稿/新证据时，需有历史 note 公共日期、同期完整作者稿或与当前差异的具名声明。`05175` 的撤回边界与 `08158` 的旧实验纠错仍需可核作者版本或同配置更正及原数据。对应损失、权限和替代选择不因主文日期确认而采用。
- 腾讯混元沿[已记录全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，已识别同身份材料同样停止。Google OpenReview `FDruZlKWUb` 的独立 Stop 继续；仅用户明确恢复才重开。

## 6. 复核

复核者：`/root`，独立于作者 `/root/week_acceptance`；TRM 增量由 `/root/weekly_org` 独立复核。
结论：通过

`/root` 已独立校准首批论文的审阅范围和反侧，以及周级版本/特殊安防范围。Ch41 的窄位写前核对通过。作者只写 `Stage 3 Parameter Lifecycle` 相邻段，读回两侧、核实际差分与索引；`/root` 实际写后复核通过。未执行模型或 GPU 基准。


整周核对来源表、七个 Daily 补充窗口与 703 个复用键，核 47 家族的精确事件、证据结论和实际 owner，直接以官方原档 New 对照论文归属，并确认 10-13/14 相邻榜只交实际后周。检查有限旧稿归并与匿名论坛的证据角色，维持不可读旧稿的精确证据边界。按日期纠错、撤稿、早期技术披露、有限主题贡献和安全范围抽检排除项，包括 CWM、2510.05175、2510.03267、2510.05205、2510.08377 及本周 GA 与旧 RC 重复。未全面复查未触发目录和初始宽列表。TRM 作者页、精确 v1 训练图与 Ch17 已有正文由第二复核者读回。V3、相对链接、42 项窗口测试及工作区／索引差异检查通过。
