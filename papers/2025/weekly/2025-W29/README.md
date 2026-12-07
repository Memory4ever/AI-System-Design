# Weekly Research — 2025-W29

**规范：** V3
**窗口：** 2025-07-13 ～ 2025-07-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:12:47+08:00

## 1. 结论

评估报告只有整榜均值时，可以在给定斜率的条件下求能力曲线中点。要同时估计斜率与中点，需要题级或跨足够多任务时长的分组数据。METR 的 LiveCodeBench 对照显示，借用外域斜率会抬高较强模型的估计并加陡趋势。Ch66 补入这项可识别性与多选题猜测下限的关系。Voxtral 的模型／API 与后发技术稿分别说明了运行路由和音频压缩的任务取舍。FlashInfer、Megatron 和 TensorRT-LLM 的版本差分各自约束 collective 兼容、通信组和连接生命周期。

七份 Daily 的 138 条候选表行归为 137 个家族。Kimi K2 Instruct 的两次固定模板提交分别保留日期。周级范围审阅 25 个家族，深入 11 项、标准 14 项。FlashInfer 正式版是既有家族的重要修订，不重复计分。Books 整合 1 项、已有覆盖 16 项、仅报告 8 项。25 项已通过独立复核。[Daily 及原始证据](./_sources/DAILY_REUSE.md) [旧稿原件](./_sources/LEGACY_2040758.txt)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-17 依原 §5 的具体外部保留。 |
| SRC-ANTHROPIC | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-16, 07-19 依原 §5 的具体外部保留。 |
| SRC-GOOGLE-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-13, 07-15, 07-16, 07-17, 07-18, 07-19 依原 §5 的具体外部保留。 |
| SRC-META-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-13, 07-14, 07-16, 07-17, 07-19 依原 §5 的具体外部保留。 |
| SRC-QWEN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-DEEPSEEK | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-16 依原 §5 的具体外部保留。 |
| SRC-MOONSHOT | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-16 依原 §5 的具体外部保留。 |
| SRC-TENCENT-HUNYUAN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 全源 Stop，仅按用户明确恢复的范围重开。 |
| SRC-ZAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-13, 07-14, 07-15, 07-16, 07-17, 07-18, 07-19 依原 §5 的具体外部保留。 |
| SRC-BYTEDANCE-SEED | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-15, 07-16, 07-18, 07-19 依原 §5 的具体外部保留。 |
| SRC-BAIDU-ERNIE | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-19 依原 §5 的具体外部保留。 |
| SRC-XIAOMI-MIMO | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-19 依原 §5 的具体外部保留。 |
| SRC-MINIMAX | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 07-13, 07-15, 07-16, 07-17, 07-18, 07-19 依原 §5 的具体外部保留。 |
| SRC-ARXIV | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 按旧稿 ID、Daily 具名日期差额定点核 [精确 v1 与 New/Replacement](./_sources/PAPER_DELTA.md)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 07-10 Devstral → 07-15 Voxtral → 07-17 Le Chat → 07-22 企业标准；核官方 release 与 FAQ。 | 已检查 | Voxtral 公告与 07-18 技术稿同族。Le Chat 的 Deep Research 标 Preview，Projects／语音／图像伙伴功能没有新的评估控制或状态协议，现有阅读限相关产品条目。 |
| SRC-AI2 | [Research 偏移 63](https://allenai.org/research?o=63)第 64～72 项，目标附近 07-09 FlexOlmo → 07-18 [AutoDS](https://allenai.org/blog/autods) → 07-22 Contextualized Evaluations；[Papers](https://allenai.org/papers)无本窗具日分页。 | 受阻 | 07-18 只核发布原文，链接早稿是 2507.00310，开放式科学发现属于 ROADMAP 暂不开展的方向。保留 Papers 历史段待可核的具日入口。 |
| SRC-BLACK-FOREST-LABS | [Blog](https://bfl.ai/blog)作者字段中 06-26 Kontext [dev](https://bfl.ai/blog/flux-1-kontext-dev)→07-31 [Krea dev](https://bfl.ai/blog/flux-1-krea-dev)相邻；[Research](https://bfl.ai/research)四张技术卡实际边界 05-29→11-25。 | 已检查 | Mistral 07-17 使用伙伴图像编辑的产品布置没有单独的模型发布证据。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog)在 W28 普通请求 429；沿原窗口止点和 [05-28 原件](https://www.pi.website/research/knowledge_insulation)。 | 受阻 | 该限制入口继续停止，待 07-13～19 的可读官方档或具日首方原文。 |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog)技术在 2024-12-02→2025-09-16，访谈另按 2024-09-20→2025-10-28 的原列表。 | 已检查 | 仅作者目录的实际可见段。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)三个记录：2024-09-04→2025-07-03→2026-07-26。 | 已检查 | 07-03 组织信息在本周前，具名页面没有期间技术发布。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)已见末项 08-09；[News](https://reflection.ai/news)当前首屏无法向前定位本周。 | 受阻 | 待 07-13～19 的历史目录或具日首方正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)已证公开机构始于 2026-03-10。 | 不适用 | 目标窗口在已核成立之前。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)末项 09-10，[News](https://thinkingmachines.ai/news/)末项 10-01。 | 受阻 | 待本窗具日首方目录或具体原文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)边界 07-10 [SYNTHETIC-2 数据](https://www.primeintellect.ai/blog/synthetic-2-release) → 08-27 Environments Hub。 | 已检查 | 07-10 已归 W28，范围限可见正文目录。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)相邻 07-01 [AB-MCTS 日英](https://sakana.ai/ab-mcts/) → 07-29 Applied Team。 | 已检查 | 同族语言去重，可见相关原列表跨窗。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)沿已核 2026-05 机构公开，首批研究 2026-06。 | 不适用 | 晚于研究窗口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates)目前见末项 2025-12-01，[Publications](https://www.mindlab.im/publications)早项 2026-05-12。 | 不适用 | 当前机构首个已公告公开节点晚于本窗。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/)从 04-21 MAGI-1；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)0 项；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2)5 项，相邻 05-28 v1.0.2→07-30 v1.0.3。 | 已检查 | 限原研究卡和上述有发布版本，普通主干差分不扫。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs)末项 2025-09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases)末项 2026-06-06。 | 受阻 | 尚缺 07-13～19 带日期的技术切片或具名原文。 |
| SRC-METR | [Research](https://metr.org/research/) 07-10 开发者生产率 → 07-14 [跨域时长](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/) → 08-07 GPT-5；[Updates](https://metr.org/blog/)可见相邻 06-27→08-12，另读 Notes 边界。 | 已检查 | 本周采用跨域时长方法和限制，07-10 原评估已归 W28，后续的在线系列更新时间不作为原文日期。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条。06-05 [v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) → 08-07 [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0)。 分发 06-05 [2.7.1](https://pypi.org/pypi/torch/2.7.1/json) → 08-06 [2.8.0](https://pypi.org/pypi/torch/2.8.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 条；[第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。07-09 [core_v0.12.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.2) → 07-14 [core_v0.14.0rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc1) → 07-17 [core_v0.13.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc3) → 07-21 [core_v0.14.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc2)。 分发 07-09 [0.12.2](https://pypi.org/pypi/megatron-core/0.12.2/json) → 07-14 [0.14.0rc1](https://pypi.org/pypi/megatron-core/0.14.0rc1/json) → 07-17 [0.13.0rc3](https://pypi.org/pypi/megatron-core/0.13.0rc3/json) → 07-21 [0.14.0rc2](https://pypi.org/pypi/megatron-core/0.14.0rc2/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。07-08 [v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) → 07-29 [v0.17.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3)。 分发 07-08 [0.17.2](https://pypi.org/pypi/deepspeed/0.17.2/json) → 07-29 [0.17.3](https://pypi.org/pypi/deepspeed/0.17.3/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。06-27 [v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) → 07-24 [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0)。 分发 06-27 [0.4.1](https://pypi.org/pypi/verl/0.4.1/json) → 07-24 [0.5.0](https://pypi.org/pypi/verl/0.5.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条。07-08 [v0.9.2](https://github.com/vllm-project/vllm/releases/tag/v0.9.2) → 07-20 [v0.10.0rc1](https://github.com/vllm-project/vllm/releases/tag/v0.10.0rc1)。 分发 07-08 [0.9.2](https://pypi.org/pypi/vllm/0.9.2/json) → 07-25 [0.10.0](https://pypi.org/pypi/vllm/0.10.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。06-25 [v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) → 08-01 [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10)。 分发 07-12 [0.4.9.post2](https://pypi.org/pypi/sglang/0.4.9.post2/json) → 07-23 [0.4.9.post3](https://pypi.org/pypi/sglang/0.4.9.post3/json)。 另查 07-17 [原 MTP 部署](./_sources/WEEKLY_PROJECTS.md#sglang-07-17-mtp-与-overlap)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。07-31 [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0)。 分发 05-30 [3.3.1](https://pypi.org/pypi/triton/3.3.1/json) → 07-31 [3.4.0](https://pypi.org/pypi/triton/3.4.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条。07-09 [v0.2.8rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8rc1) → 07-15 [v0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8) → 07-23 [v0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1)。 分发 07-09 [0.2.8rc1](https://pypi.org/pypi/flashinfer-python/0.2.8rc1/json) → 07-22 [0.2.8](https://pypi.org/pypi/flashinfer-python/0.2.8/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。10-07 [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1)。 分发 06-26 [2.27.5](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.5/json) → 07-16 [2.27.6](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.6/json) → 08-05 [2.27.7](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.7/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-HF-TRANSFORMERS | [第 8 页](https://github.com/huggingface/transformers/releases?page=8) 10 条。07-11 [v4.53.2](https://github.com/huggingface/transformers/releases/tag/v4.53.2) → 07-16 [v4.53.2-modernbert-decoder-preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-modernbert-decoder-preview) → 07-22 [v4.53.3](https://github.com/huggingface/transformers/releases/tag/v4.53.3)。 分发 07-11 [4.53.2](https://pypi.org/pypi/transformers/4.53.2/json) → 07-22 [4.53.3](https://pypi.org/pypi/transformers/4.53.3/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条；[第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。05-27 [v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) → 09-15 [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。06-19 [ray-2.47.1](https://github.com/ray-project/ray/releases/tag/ray-2.47.1) → 07-19 [ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) → 08-27 [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0)。 分发 06-18 [2.47.1](https://pypi.org/pypi/ray/2.47.1/json) → 07-19 [2.48.0](https://pypi.org/pypi/ray/2.48.0/json) → 08-27 [2.49.0](https://pypi.org/pypi/ray/2.49.0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。06-19 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) → 11-15 [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TENSORRT-LLM | [第 7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 条。07-08 [v1.0.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc2) → 07-16 [v1.0.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3) → 07-22 [v1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4)。 分发 07-08 [1.0.0rc2](https://pypi.org/pypi/tensorrt-llm/1.0.0rc2/json) → 07-16 [1.0.0rc3](https://pypi.org/pypi/tensorrt-llm/1.0.0rc3/json) → 07-22 [1.0.0rc4](https://pypi.org/pypi/tensorrt-llm/1.0.0rc4/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。07-02 [v0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1) → 07-18 [v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) → 08-12 [v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-OPENREVIEW | 复用 [07-15～20 Daily 具名触发](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)的 ICML 原稿和会议日期比较。 | 受阻 | ICML 部分论坛被拒或公开日程不明；仅按 §5 的身份和原件重开。 |
| SRC-LLAMA-CPP | 沿 [07-15 Daily](../../07/15/README.md#2-来源覆盖)当日有名字的主干实现。 | 已检查 | 已验证当日来源停止点。 |
| 表外：[LG AI Research](https://www.lgresearch.ai/blog/view?seq=576) | 复用 07-15 模型卡和 [07-16 PDF](./_sources/PAPER_DELTA.md#事件与版本校正)。 | 已检查 | 保模型、技术报告和 day-0 后端支持分责。 |
| 表外：[UK AISI](https://www.aisi.gov.uk/research/chain-of-thought-monitorability-a-new-and-fragile-opportunity-for-ai-safety) | 沿 [07-17 Daily](../../07/17/README.md#2-来源覆盖)具名监控论文的有界同源回放。 | 已检查 | 只复用防御测量，作者的原始日期不签全部机构先后关系。 |
| 表外：[ICML 2025](https://icml.cc/Conferences/2025) | 沿七份 Daily 有限的展示项与 [PMLR 267](https://proceedings.mlr.press/v267/)。 | 已检查 | 会期和公开正文分开；具体论坛原件缺口见上。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [METR 跨领域时长估计](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/) | 2025-07-14 | 从观测粒度决定可同时拟合斜率和中点，还是只能借斜率求一个条件估计。 3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 不确定性与覆盖假设](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) |
| [Megatron Core 0.14.0rc1／0.13.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc1) | 2025-07-14 | 核两条 RC 交付中通信组创建边界与 expert data-parallel group 的静态兼容性。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40 · Process Group](../../../../books/part-04-training-system/40-megatron.md#process-group-是执行语义) |
| [CodeJudgeBench](https://arxiv.org/html/2507.10535v1) | 2025-07-15 | 用可执行结果分别核对模型对代码生成、普通修复和单测的成对裁判。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 可执行证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据) |
| [ECP 高分辨率视觉读取](https://arxiv.org/html/2507.10202v1) | 2025-07-15 | 先粗定位，再把选中的高分辨率区域和原图一起交给视觉模型，以有限裁剪预算保留局部信息。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：当前 GUI 定位与视觉问答任务的裁剪协议 |
| [FlashInfer 0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8) | 2025-07-15 | 重要修订，不重复评分。正式版加入可回退的 FP4 collective 路径与多个通信算子，单独确认归约缓冲区何时可读。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 依赖与通信缓冲区](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从手写-host-collective-到可验证的-device-initiated-kernel) |
| [Hyma](https://arxiv.org/html/2507.10015v1) | 2025-07-15 | 用模型对和层身份预测拼接参数，在同一候选库中缩小枚举配对的训练工作。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 消费者适配](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么) |
| [LoRA-MCL](https://arxiv.org/html/2507.10419v1) | 2025-07-15 | 让多份低秩分支分别拟合不同延续模式，同时区分训练赢家与推理可用的候选选择。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 · Rank 与分配预算](../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算) |
| [Mixture-of-Recursions](https://arxiv.org/html/2507.10524v1) | 2025-07-15 | 在共享参数下同时决定每个 token 的循环深度和后续 Attention 能读的 KV 状态。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 · 停止器信息边界](../../../../books/part-02-model/17-transformer-layer.md#停止器需要训练与部署两份信息边界) |
| [REST 多题压力评价](https://arxiv.org/html/2507.10541v1) | 2025-07-15 | 把同一批题循环组成多题输入，保每题在各位置出现的次数，测单响应内的预算竞争。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 压力与上下文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#prompt压力与上下文是可干预的输入条件) |
| [Voxtral 模型与 API](https://mistral.ai/news/voxtral/) | 2025-07-15 | 分别定义音频理解与转写运行路由，并用同族后续技术稿核音频序列的压缩与任务迁移。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 输入压缩与输出时钟](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入压缩率不等于输出时钟) |
| [NCCL 2.27.6](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.6/json) | 2025-07-16 | 以该 wheel 的网络路径选择和资源恢复行为区分设备能力、当前配置与启用前提。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：NCCL 指定 build 的 P2C 预览和通信清理条件 |
| [Seq vs Seq／Ettin](https://arxiv.org/html/2507.11412v1) | 2025-07-16 | 以配对训练控制模型形状和数据，区分编码目标、注意力可见性和消费者用途。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-DECODER-ONLY` [Ch18 · 输入条件与输出读出](../../../../books/part-02-model/18-decoder-only.md#输入条件与输出读出统一接口并不排除专门分工) |
| [TensorRT-LLM 1.0.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3) | 2025-07-16 | 为用户 draft 提供明确资源与配置方式，P/D 收窄已关闭连接复用失败的传播。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 生命周期](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [Arithmetic Probes](https://arxiv.org/html/2507.12379v1) | 2025-07-17 | 同位读模型将报的答案和算式的正确答案，量两种内部信号偏离时的错误识别。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名算术模型、模板和探针可移植性 |
| [GitChameleon](https://arxiv.org/html/2507.12367v1) | 2025-07-17 | 把依赖版本、运行环境和隐藏测试作为同一普通代码兼容性问题的证据。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 输入身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#输入身份要记录可见信息的来源与时钟) |
| [PhysX 物理属性 3D](https://arxiv.org/html/2507.12465v1) | 2025-07-17 | 联合生成结构和物理属性，并对各属性另设验收而非只比外观。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：带属性文件的资产生成和受测场景 |
| [RiemannLoRA](https://arxiv.org/html/2507.12142v1) | 2025-07-17 | 对固定秩的有效权重增量直接定义优化与局部初始化，再分辨二者对结果的贡献。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 rank、步长重新选择和初始化对照 |
| [SENTINEL](https://arxiv.org/html/2507.12455v1) | 2025-07-17 | 在句级尽早定位物体错误信号，配合生成前缀状态形成上下文可比较的训练样对。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 视觉写入与语言读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取) |
| [SGLang MTP 与 P/D、EP 集成](https://www.lmsys.org/blog/2025-07-17-mtp/) | 2025-07-17 | 在两种 H200 P/D＋EP 配置验证 MTP 的独立收益，明确它与 overlap 在原实验分别使用。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 · 验证预算](../../../../books/part-05-inference-system/48-speculative-decoding.md#验证预算还要支付驻留搬运与执行成本) |
| [SWE-Perf](https://arxiv.org/html/2507.12415v1) | 2025-07-17 | 将可应用、受测正确性和重复运行的性能按不同阶段计量，并将定位条件分开。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 可执行证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据) |
| [Dynamo 0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) | 2025-07-18 | 从独立的缓存估计与预测 active-block 占用信号控制路由候选，区分未知与状态退化。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52 · KV-aware Routing](../../../../books/part-05-inference-system/52-dynamo.md#kv-aware-routing) |
| [TAIL](https://arxiv.org/html/2507.13332v1) | 2025-07-18 | 把外部可索引状态和逐步转移分开监督，测试已知符号任务的长度外推。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：具有原子状态和可验证转移的任务设置 |
| [Teach Old SAEs New Domain Tricks](https://arxiv.org/html/2507.12990v1) | 2025-07-18 | 冻结通用 SAE，将未重建激活作为额外分支的训练目标。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：既有 SAE 与新域残差表示的指定对照，未确证语义分解 |
| [π³ 多视几何](https://arxiv.org/html/2507.13347v1) | 2025-07-18 | 在多视重建中将单参考图的特权去掉，比较输入置换、尺度／姿态验收与鲁棒性。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 多视几何切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多视图几何与跨-depiction-输入要分别验收) |
| [Ray 2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) | 2025-07-19 | 在 streaming executor 分离启动新任务与读取输出的背压，等待时长可测。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：该版本 Ray Data streaming 和 ActorPool 条件 |

## 4. 证据与知识整合

复用 [Daily 的证据与 Books 结果](./_sources/DAILY_REUSE.md)，包括 07-15 原榜 Masked dLLM v2 的范围纠错、Kimi K2 Instruct 的两个固定提交以及 ChatGPT agent 的当期时间。只对周级新增材料逐项展开。

### [METR 跨领域时长估计](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/)

Methodology 用同样的二参数曲线读足够丰富的分组或按题结果，总分 fallback 外置 METR-HRS 的 β≈0.6。猜测下限 c 改变多选中点的原始成功率。LiveCodeBench 的原斜率更高，使用共同 β 会放大较高总分对应的视野和趋势。九个 benchmark 的人类用时估计与题长支持不同，VideoQA 的观看时间也不能作为同义难度。Ch66 原先管观测范围和拟合敏感性，本次增加斜率可识别性的前置条件。[来源细节](./_sources/WEEKLY_ORG.md#metr-跨域估计)

### [Megatron Core 0.14.0rc1／0.13.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc1)

07-14 0.14.0rc1 与 07-17 0.13.0rc3 的 x86-64 CP311 wheels 逐条比源码。0.14 的 HyperCommGrid 对命名维度构造 ProcessGroup，拒绝复用已有 key 的 create，避免把未核的新选项沿用。另一处 0.14 rc1 按固定 tag 把 .size() 错用于默认布尔参数，已初始化路径有静态错误；0.13 rc3 对返回 group 调用 size()。两分支各自出包，静态对照未运行 NCCL，也未验默认路径采用新组。[工件与差分](./_sources/WEEKLY_PROJECTS.md#两个-megatron-core-rc)

### [CodeJudgeBench](https://arxiv.org/html/2507.10535v1)

§§3–5 把 LiveCodeBench 生成和修复的通过／失败成对交给 judge。测试生成的标签来自数据原有的参考输入、输出，选择保留造成分歧的样例。作者分任务和难度并比候选顺序；结果说明合格生成模型仍可能给错 judge 结果。测试与 pair 形成规则决定观测人口，不能从有限通过推完整规格。

### [ECP 高分辨率视觉读取](https://arxiv.org/html/2507.10202v1)

§§3–5 用初步响应引导从原图裁剪，再在全局图像和局部区域上推断。作者对照含随机区域、原分辨率变化和 ScreenSpot-Pro 的输入差异；目标不在候选窗、多个区域有歧义或串联调用超预算时，粗定位的失误进入下一阶段。屏幕定位得分不能认证点击或后续动作正确。

### [FlashInfer 0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8)

[RC→正式 11 补丁](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.8rc1...v0.2.8.patch)给出本窗增量。#1249 允许较早受支持架构在 TRT-LLM fused collective 使用 FP4 软件转换。#1213 加入 MNNVL 归约，#1255 的包装入口先发归约再启动 RMSNorm，后者读通信缓冲区，仍需要依赖和同步；接口融合不等于单 kernel。原测试按具名 MNNVL 配置，未验证任意拓扑或整体服务吞吐。#1206、#1198 在 [W28 RC](../2025-W28/README.md#4-证据与知识整合)已有证据，只复用。[版本证据](./_sources/WEEKLY_PROJECTS.md#flashinfer-028)

### [Hyma](https://arxiv.org/html/2507.10015v1)

§3.2–3.3 Hypernetwork 以训练过的 pairing embedding 与层 embedding 产生 connector，输出按目标大小裁切，每步只加载一批模型组合。§4.1–4.4 比 grid search、AutoPair、单模态 Top-1 与 BestGuess；单塔更强可搭出较弱配对，代价从逐对训练迁移至共享网络和候选验证。覆盖有限模型库、拼接层和图像／音频任务，没有开放集合 connector 泛化或零开销实证。

### [LoRA-MCL](https://arxiv.org/html/2507.10419v1)

§§3.2–3.4 Eq.2–5 用已知目标的似然决定训练赢家，放松项让非赢家也得到更新信号，避免分支塌缩；训练与推理都要承担当次实际激活分支的计算。§§4–5 用多候选覆盖及对照观察生成差别，选中的最优 continuation 有参考信号时只是上界。未证明在未知目标下会选中这条分支或使单样本全面改善。

### [Mixture-of-Recursions](https://arxiv.org/html/2507.10524v1)

§2.2 Fig.2 明确深度逐步选 token 或起步定完整深度，以及逐深度只缓存 active tokens 与后段共享第一轮完整 KV 的两种路径。§§3–4 和附录 Table 12 在有限配置下检验梯度、吞吐和共享损失，混合 inactive 共享／active 重写未给新增收益。专家选择的配额只与理想平衡的 token-choice 在期望计算量对齐，保存实际活跃 token、KV 可见和 kernel 调度差额。

### [REST 多题压力评价](https://arxiv.org/html/2507.10541v1)

§3.1 循环相邻拼接，题目在每个位置各出现一次；§3.2 的规则提取和 LLM 提取是分数的另一依赖。§4 对不同族配置 32K/8K 输出 cap，部分小样本做八次采样。多题成绩降低包含同一输出预算、长前缀、相邻题与提取失配，不能单独归于记忆或新的算法能力。

### [Voxtral 模型与 API](https://mistral.ai/news/voxtral/)

07-15 Mini/Small 的音频理解 API 与独立的 Mini Transcribe 路由由官方发布给定。07-18 [v1 §2/5.1–5.3](https://arxiv.org/html/2507.13264v1#S5)补充 30 秒 chunk 的独立编码、保留 padding、50→12.5 Hz 的 adapter。很低帧率的法语 WER 反退及两种训练任务比例的反例给局部权衡。API 路径、权重、精确评测 family 分开，不重复评分；未有端到端成本、声学向工具行动的权限或跨语种同收益的证据。[工件与论文日期](./_sources/WEEKLY_ORG.md#voxtral-工件与技术稿)

### [NCCL 2.27.6](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.6/json)

07-16 公开 CUDA 12 包，官方说明与维护者公告较晚。版本说明记 P2C 扩到 send/receive、条件满足后优先常规 PXN，但初步支持默认关闭；另更正 network+tuner 插件卸载和 communicator Destroy/Abort 后 current device。CUDA／RDMA 型号和设备拓扑不能由文档列表置换为生产实测。[包版本与公告](./_sources/WEEKLY_PROJECTS.md#nccl-2276)

### [Seq vs Seq／Ettin](https://arxiv.org/html/2507.11412v1)

§3.2/Table 1 同尺寸同架构配置，bidirectional MLM 与 causal CLM 相伴变化。§4/Fig.1 检查检索、分类和生成，部分更接近分类的生成题带来反例，跨目标继续训练另外计入适配预算。[同日 Transformers preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-modernbert-decoder-preview)给 ModernBERT Decoder 的 AutoModel 和因果生成接口；它是预览分发，既不另给一个实验样本，也不能把注意力和 objective 的联动结果单归某一个因素。

### [TensorRT-LLM 1.0.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3)

#5204 引入 UserProvidedConfig 和对应 drafter/resource manager，属具体 PyExecutor 的候选接口。#5815 在 P/D 连接复用遇未决失败时停复用，作者仍观察剩余丢请求。RC 的 PyPI 分发与 GitHub 发布同族，07-15 EXAONE 支持通知、07-14 主线合并和此 RC 接口各自保留。[实现差分](./_sources/WEEKLY_PROJECTS.md#tensorrt-llm-100rc3)

### [Arithmetic Probes](https://arxiv.org/html/2507.12379v1)

§§4.1–4.4 比预测 token、正确算术结果、二值错误探针与迁移，§5 Table 2 单独计算真阳性纠错与误报后的正确保留。探针已经用外部真值标签，重问自身增加预算且不能保证纠正。跨模板与不同位数变化不证明开放推理的因果错误定位。

### [GitChameleon](https://arxiv.org/html/2507.12367v1)

§§2–4 用十余种 Python 库历史版本夹具和对应测试，分别观测 API 命中及执行通过。Table 3 CLI/IDE 助手在含问题与缺问题条件不同，命中相关性有限。测试可见范围、依赖 pin 与外部测试驱动同案记录，不能仅以代码是否提到正确函数判断兼容性。

### [PhysX 物理属性 3D](https://arxiv.org/html/2507.12465v1)

§§3–5 的 Physical 3D VAE 与扩散模型按结构及物料、尺度、运动关联分项保存；Table 2 用作者资产切分各项评分。标签和用途可在模拟器分别读取，实验缺现实接触、部件耐用及控制误差的同条件证明。生成视觉一致性和实际可操作性保留不同结论。

### [RiemannLoRA](https://arxiv.org/html/2507.12142v1)

§§3–4 在固定低秩矩阵流形计算切向梯度并回到约束面，局部初始化 LOI 另作为条件。§5.1.1 Table 2 的 Adam 类均值与只用 LoRA-LOI 持平，SGD 类条件不同。初始化、简化的 Adam 形式与张量操作开销都要计入，V100 及具名精调任务不足以推出所有 rank、优化器或底座下更好。

### [SENTINEL](https://arxiv.org/html/2507.12455v1)

§3 中同一前缀生成候选，再用可判别物体的信号产生句级 preferred/rejected 对。§§4.2–4.3 的去组件和 decode-based 对照保留不同训练成本，外部判分、对象标签和句界也改变监督。只能采用受测视觉物体名错误范围，不能推广事实判断或任意停机门。

### [SGLang MTP 与 P/D、EP 集成](https://www.lmsys.org/blog/2025-07-17-mtp/)

作者 07-17 小型表在 16 H200、2 并发／rank 和 64K/4K 长度下对照无 MTP/无 overlap 51.0、仅 overlap 60.4、仅 3／4 token MTP 81.5／82.0 tok/s/rank。大型 128 H200、4P＋12D、2K/100 和 128 并发／rank 对无／无报告 +14.2%。前文把 overlap 列集成项，小型对照无联合实验格，Future Work 明示当时实现仍不支持联用。按各自配置记收益及确定性边界。[实验与反例](./_sources/WEEKLY_PROJECTS.md#sglang-07-17-mtp-与-overlap)

### [SWE-Perf](https://arxiv.org/html/2507.12415v1)

§§3–5 对一般仓库性能补丁，在具名容器和目标函数单测上重测原代码，分别记 Apply、Correctness 和 Performance。Oracle 给目标信息、Realistic 条件较少，不能直接比为同一任务。有限测试和重复下的局部快速运行未认证完整仓库、生产 tail 或资源变化。

### [Dynamo 0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2)

#1636 ApproxKvIndexer 用时间衰减的请求观测近似缓存驻留；#1731 的 SequenceHash→请求集合是 active block 预测，可在没有 engine load 指标时工作。#1420 是另层按 SLO 分配 P/D capacity 的 planner。TTL、工作负载迁移和取消时都可能错估，未由 release 建立实时物理 residency 或 SLA 达成。[精确上游](./_sources/WEEKLY_PROJECTS.md#dynamo-032)

### [TAIL](https://arxiv.org/html/2507.13332v1)

§§4–5 将控制状态、线性转移及 memory fetcher 分为不同环节。去除模块会破坏长序列表现，状态和轨迹标签来自已知任务生成器。有限测例和固定训练长度不能证明自然语言任务获得通用长链推理或不再需要错误检测。

### [Teach Old SAEs New Domain Tricks](https://arxiv.org/html/2507.12990v1)

§3.1–3.2 保留原重建，再将学得的稀疏残差加回。§4.2 Table 1 表示重建及回写后语言模型损失改善，通用域和多域结果另列。新增分支训练、活跃特征和回写改变总预算，不能从损失低推导唯一语义特征。v1 提交 07-17，官方 07-18 New #239 固定公告日。[W28 所记 OpenReview 早稿](../2025-W28/README.md#5-缺口与下一步)的精确公开日期和对应版本仍无可用原件，本节只采用 arXiv v1。

### [π³ 多视几何](https://arxiv.org/html/2507.13347v1)

§§3.1–3.3 用置换等变架构、尺度无关局部几何和相对姿势约束处理输入集合。§§4.5–4.7 的鲁棒性和消融在可比较位姿与点图口径下量化。不同 reference、场景覆盖、预测尺度与真值对齐影响分数，未产生现实控制证据。

### [Ray 2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0)

#54376 将 `can_submit_new_tasks` 与 `max_task_output_bytes_to_read` 从资源管理器移到 ResourceBudgetBackpressurePolicy，且单独导出等待指标。#53983 调整 ActorPool 触发扩容所依据的占用口径。发布日同族有 GitHub 与 wheel，另一组件的 process/collective 功能没有给同一吞吐回归。[精确版本](./_sources/WEEKLY_PROJECTS.md#ray-2480)

## 5. 缺口与下一步

以下是本窗终态保留项，已与采用范围隔离，不支持正面证据、Books 或无遗漏断言。仅在获得对应原件或授权后定点重开。

- 腾讯混元全源及既有具名 ATLAS 原件保持授权停止，只有用户明确恢复，或本人提供授权材料后才作定点复核。七份原 Daily 逐来源状态及实际停点见 [覆盖矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。
- 07-13～19 的 Google 学术列表、Meta 历史 Research、Seed 公布缺片、Z.ai／ERNIE／Mimo／MiniMax 研究档依原 Daily 的具日和实际可见路径。一行已有技术原件只支持其具名事件。恢复材料是对应自然日可读官方档或带公开日的机构正文。PI、Reflection、Thinking Machines、EverMind 与 Ai2 Papers 的周级目录保留见 [机构清单](./_sources/WEEKLY_ORG.md)。
- [ICML Formulacode 具名论坛及其他原稿日期](../../07/20/README.md#5-缺口与下一步)只在能显示当期公开可读的官方 note、版本历史或具日作者同核心原文重开。会期、未公开 note 或当前能点开的内容无法定先公开。
- [OpenAI IMO](../../07/20/README.md#5-缺口与下一步)的评估公告已验收。要采用具体证明版本的可见日期，需要同期开启的官方记录或当期可审内容；不扩到未公开权重和推理细节。同理保留 [ChatGPT agent 公告标签和实际发布](../../07/18/README.md#5-缺口与下一步)的具体先后记录。
- [07-14 Daily](../../07/15/README.md#5-缺口与下一步)的字节采样 Eq.(5) 及 ReMix v3 MATH500 图文仍有范围冲突；[2507.07586v2](../../07/16/README.md#250707586-v2-聚合范围纠错)已由 07-15 New 的 Replacement #1352 和 Daily 复核更正聚合口径，推导争议要原作者勘误。精确等式、论文或原始实验记录到达才只重开对应主张。

窗外材料交相应报告。07-21 官方 New 五个具名身份已交 W30。NCCL 2.27.6 首个 CUDA 12 PyPI 工件在本周，07-28 官方公告和 08-05 文档更新各有角色。[具体交接](./_sources/PAPER_DELTA.md#事件与版本校正)

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/weekly_org`。
结论：通过

核七份已验收 Daily 的实际自然日、138 行的家族合并、周级正式来源和有界查询，并独立复核 §3～4 的 25 项日期、准入、精确证据、反证及 Books 处置。复核后将 FlashInfer 正式版的累计说明与精确 11 份增量补丁分开，保留 W28 两条 mask／空 KV 修复的位置。核 SGLang 原文小型对照的四格数据及 Future Work，将 overlap 联用声明保留为作者文内冲突。Megatron 双版本发行、已初始化 group 的布尔参数路径、NCCL 首个 PyPI 工件与后续公告日期分别核对。Ch66 通过写前与实际写后复核，确认 METR 假定斜率与试题分组边界；原索引对象 bb7182b5e83dcb002377ca47dc4de6175721fa2c 保留。

另按机构、不同论文主题、文章用途与旧稿日期分层抽核 AutoDS、RedOne、EmbRACE、VLA 综述、AnyCap、IRL 综述及 07-21 五个交接。复核 exact 2507.07586v2 的聚合修订、具名防御项及已登记停止的来源；普通排除没有逐篇重作全文审阅。V3、Markdown 内链及锚点、工作树和暂存差异的空白检查通过。
