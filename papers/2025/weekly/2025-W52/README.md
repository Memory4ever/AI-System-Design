# Weekly Research — 2025-W52

**规范：** V3
**窗口：** 2025-12-21 ～ 2025-12-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:56:17+08:00

## 1. 结论

NCCL 的扩容接口将旧组就绪、新成员注册和应用训练状态恢复分责，已补入 Ch36。SpecBundle 把草稿和 target 版本绑定，不能用单个接受率代替服务验收。TensorRT 的 pipeline 调度决策由第一 stage 分享，本地 KV 不足仍需要各自等待。Gateway 增加 worker 资源标识和新版指标，应用迁移需分别核对。

七份实际自然日复用 255 条原表行。[Git 旧稿](./_sources/LEGACY_2040758.txt)仅用于具名差额。周级有 21 个采用家族，其中深入 14、标准 7，3 项同族重要更新不重复评分。Books 整合 1 项，已有覆盖 17 项，仅报告 3 项。独立复核通过，含后续补入的白皮书定量对照。

## 2. 来源覆盖

[七个自然日复用](./_sources/DAILY_REUSE.md) · [机构原件](./_sources/WEEKLY_ORG.md) · [精确工程](./_sources/WEEKLY_PROJECTS.md) · [具名补查](./_sources/PAPER_DELTA.md)

[日证复用](./_sources/DAILY_REUSE.md) · [周级机构](./_sources/WEEKLY_ORG.md) · [精确工程](./_sources/WEEKLY_PROJECTS.md) · [具名差额](./_sources/PAPER_DELTA.md) · [原始请求索引](./_sources/EXACT_SOURCE_INDEX.json)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ANTHROPIC | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-GOOGLE-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-META-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-QWEN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-DEEPSEEK | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-MOONSHOT | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-TENCENT-HUNYUAN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 混元全源及已经识别的同身份材料保留原停点，需用户明确恢复授权。 |
| SRC-ZAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MINIMAX | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ARXIV | 复用七份 Daily 的原主题窗口，并定点恢复 12-22～25 的 [官方原日榜](./_sources/PAPER_DELTA.md) 和 26/27 同一份 25 日快照。 | 受阻 | 早正文、具体受限材料或主类日证仍按具名材料分开，不把 New／Cross／Replacement 合算。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的 12-17 OCR 3 到 2026-01-21 vLLM 工程文，另见 12-09 Devstral 2。 | 已检查 | 限官方技术栏目和邻接段。 |
| SRC-AI2 | [Research o=45](https://allenai.org/research?o=45) 八九篇历史邻接 12-11/12/15 → 01-21，另读 [o=42](https://allenai.org/research?o=42)；[Papers](https://allenai.org/papers) 独立角色。 | 受阻 | Papers 同窗历史原片或可核具名技术正文仍缺。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 11-25 FLUX.2 表示研究，下一可见技术文章为后续发布；另读 [Blog](https://bfl.ai/blog)。 | 受阻 | 当前 Blog 不能完整恢复历史窗口，需带日期具名原件。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 原历史入口 429 停，11-17 pi-star0.6 只来自具名作者原件。 | 受阻 | 12-21～27 的同窗原目录或具名正文缺。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 11-12 Marble → 2026-01-21 World API。 | 已检查 | 公开产品角色沿先前独立日期。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 → 2026-07-26。 | 已检查 | 所见两端限官方公开目录。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 和 [Newsroom](https://reflection.ai/newsroom) 当前发布序列，历史原训练正文的现有目录截断。 | 受阻 | 需当窗带日期的官方技术档或具名工件。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 的最早可证公开节点 2026-03-10。 | 不适用 | 目标窗早于正式披露入口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 10-27 On-Policy Distillation → 2026-05，另核 [News](https://thinkingmachines.ai/news/) 的产品渠道。 | 已检查 | 只记所见历史切片，不将服务功能视为新训练论点。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 可见 11-26 INTELLECT-3 → 2026 年任务与 harness 工作。 | 已检查 | 沿当前公开列表相邻段。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 11-19 访谈 → [12-23 JST AHC058](https://sakana.ai/ahc-2025/) → 2026-01-05 英文介绍。 | 已检查 | JST 官网机器字段到北京时间 12-22，按固定普通算法任务，只评问题、生成验证分工和成本。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 最早有证研究公开于 2026。 | 不适用 | 目标窗早于正式入口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 12-03 → [12-21 世界模型文本环境稿](https://www.mindlab.im/updates/how-world-models-unlock-scalable-agentic-rl) → 2026-01-01 MinT；[Publications](https://www.mindlab.im/publications) 区分论文渠道。 | 已检查 | 早稿、发布代码与 12-23 arXiv 皆已有 Daily，分别复用。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 和 [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases)，对照此前的 1.0.5 和下一个可见版本。 | 已检查 | 限在实际官方版本材料段。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 11-18/24/26 的原技术邻接与后出的产品历史。 | 受阻 | 目标期旧应用文章的完整截段未恢复；可核具名研究可定点重开。 |
| SRC-METR | [Research](https://metr.org/research/) 与 [Updates](https://metr.org/updates/)、[Notes](https://metr.org/notes/) 各看 12 月相邻段。 | 已检查 | 事件是实际可见范围，只用评估者直接证据。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条 [v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13 → [v2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0) 01-22；[PyPI torch](https://pypi.org/pypi/torch/json) 2.9.1 11-12 → 2.10.0 01-22。 | 已检查 | 目标周期没有新稳定包，按最近 tag 和源码包切片。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条、[第 2 页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 条 [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18 → [core_v0.15.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.2) 01-08；[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.15.0 12-18 → 0.15.1 01-08，窗内实际 0 个 dev 工件版本，精确表见附件。 | 已检查 | 0.15.0 GA 前窗，之后开发包按实际 artifact，不从流水号推机制。 |
| SRC-DEEPSPEED | [第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条 [v0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) 12-09 → [v0.18.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.4) 01-08；[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.18.3 12-09 → 0.18.4 01-08。 | 已检查 | 精确 release 和首包分别查询。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条 [v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14 → [v0.7.0](https://github.com/verl-project/verl/releases/tag/v0.7.0) 01-05；[PyPI verl](https://pypi.org/pypi/verl/json) 0.6.1 11-14 → 0.7.0 01-05。 | 已检查 | 按原发布及首包区间。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条 [v0.13.0](https://github.com/vllm-project/vllm/releases/tag/v0.13.0) 12-19 → [v0.14.0](https://github.com/vllm-project/vllm/releases/tag/v0.14.0) 01-20；[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.13.0 12-19 → 0.14.0 01-20。 | 已检查 | 前后版本依原发版日；消费后端变更不代 vLLM 独立发布。 |
| SRC-SGLANG | [第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条 [gateway-v0.2.4](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.4) 12-10 → [gateway-v0.3.0](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.0) 12-25 → [v0.5.7](https://github.com/sgl-project/sglang/releases/tag/v0.5.7) 01-01；[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.6.post2 12-12 → 0.5.7 01-01。 | 已检查 | 12-25 Gateway v0.3.0 与 SGLang 主包、12-23 SpecForge 配套发布分别核。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条 [v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13 → [v3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0) 01-22；[PyPI triton](https://pypi.org/pypi/triton/json) 3.5.1 11-12 → 3.6.0 01-21。 | 已检查 | 沿前后精确版本，不把下游 pin 当新发版。 |
| SRC-FLASHINFER | [第 26 页](https://github.com/flashinfer-ai/flashinfer/releases?page=26) 10 条、[第 27 页](https://github.com/flashinfer-ai/flashinfer/releases?page=27) 10 条 [v0.6.0rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.0rc2) 12-20 → [nightly-v0.5.3-20251221](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251221) 12-21 → [nightly-v0.5.3-20251222](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251222) 12-22 → [nightly-v0.5.3-20251223](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251223) 12-23 → [nightly-v0.5.3-20251224](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251224) 12-24 → [nightly-v0.5.3-20251225](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251225) 12-25 → [nightly-v0.5.3-20251226](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251226) 12-26 → [nightly-v0.5.3-20251227](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251227) 12-27 → [nightly-v0.5.3-20251228](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251228) 12-28；[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.6.0rc2 12-20 → 0.6.0 01-08。 | 已检查 | 七个 nightly 在本窗；12-20 到 12-27 的 exact 12 patch；稳定分支各自去重。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条 [v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11 → [v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1) 12-24 → [v2.29.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.3-1) 02-03；[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.9 11-18 → 2.29.2 01-07。 | 已检查 | 12-24 NCCL 2.29.2 发布新增 grow 等接口；CUDA 分发日期另列。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条 [v5.0.0rc0](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc0) 12-02 → [v5.0.0rc2](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc2) 01-08；[PyPI transformers](https://pypi.org/pypi/transformers/json) 5.0.0rc1 12-12 → 5.0.0rc2 01-08。 | 已检查 | 稳定、候选与夜间分发均沿实际发布种类。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条 [v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03 → [v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) 03-07。 | 已检查 | 两个正式相邻渠道跨窗，不把早 RC 的累计变更重新采用。 |
| SRC-RAY | [第 2 页](https://github.com/ray-project/ray/releases?page=2) 10 条 [ray-2.53.0](https://github.com/ray-project/ray/releases/tag/ray-2.53.0) 12-20 → [ray-2.54.0](https://github.com/ray-project/ray/releases/tag/ray-2.54.0) 02-19；[PyPI ray](https://pypi.org/pypi/ray/json) 2.51.2 11-29 → 2.53.0 12-21 → 2.54.0 02-18。 | 已检查 | 12-20 GH ray-2.53.0 属 W51、12-21 首 PyPI 属此窗的分发，未观察独立机制。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条 [2025-11-25](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25) 11-26 → [2026-07-28-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28-RC) 05-29。 | 已检查 | 11 月正式版、后续版本各守原协议时间，未把开发文档当当周正式发布。 |
| SRC-TENSORRT-LLM | [第 5 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=5) 10 条 [v1.1.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0) 12-19 → [v1.2.0rc6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc6) 12-23 → [v1.2.0rc6.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc6.post1) 01-08；[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0 12-19 → 1.2.0rc6 12-23 → 1.2.0rc7 01-08。 | 已检查 | 1.2.0rc6 12-23 package 与 release 同日，对照同候选分支 rc5。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 6 页](https://github.com/ai-dynamo/dynamo/releases?page=6) 10 条 [v0.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.1) 12-16 → [v0.8.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.8.0) 01-16。 | 已检查 | 0.7.1 与 0.8.0 的公开稳定 release 居两侧，未将提交当新 release。 |
| SRC-MLCOMMONS | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-STANFORD-CRFM | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-LM-EVAL-HARNESS | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-MLSYS | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-OPENREVIEW | 沿对应 Daily 的具名早稿/论坛原件。 | 受阻 | 此前停项保持，等待同窗合法所需原件。 |
| SRC-USENIX | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-JAX | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-LLAMA-CPP | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-TORCHTITAN | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-KUBEFLOW | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-LLM-D | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-GATEWAY-INFERENCE | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-KUEUE | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-DEEPEP | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-DEEPGEMM | 沿两项精确版本核消费层，仅检查已触发的 kernel 后端角色。 | 已检查 | 未以 FlashInfer 和 TensorRT-LLM 的 CUTLASS 分支支撑 DeepGEMM 独立变更。 |
| SRC-A2A | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| 表外：[SpecForge](https://github.com/sgl-project/SpecForge) | [12-23 技术说明](https://www.lmsys.org/blog/2025-12-23-spec-bundle-phase-1/)与作者 [SpecBundle 工件](https://huggingface.co/collections/lmsys/specbundle)。 | 已检查 | 两个历史文档深链接 404，GitHub 历史 API 限制保留。只采公开正文和实际可读配套模型，不反推所有 tag 或 runtime。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ALE-Agent on AHC058](https://sakana.ai/ahc-2025/) | 2025-12-22 | 在单一固定规则普通优化任务，区分并行生成、运行验证和候选选择的实际成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：原结果只覆盖其特定评测和设计条件。 |
| [Dion2](https://arxiv.org/html/2512.16928v1) | 2025-12-22 | 在 Muon 的矩阵正交化前只去处理选中的子空间，分开缩小矩阵、误差反馈与分布式搬运；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [PAACE](https://arxiv.org/html/2512.16970v1) | 2025-12-22 | 用当前计划与未完成子目标约束上下文压缩，另核压缩后任务推进是否一致；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) |
| [LongShOTBench](https://arxiv.org/html/2512.16978v1) | 2025-12-22 | 按视频、语音与环境声的必要信息构造任务，并把分级诊断同终答分数分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SpecBundle／SpecForge v0.2](https://www.lmsys.org/blog/2025-12-23-spec-bundle-phase-1/) | 2025-12-23 | 把 EAGLE-3 草稿作为绑定 target 的发布工件，并统一以实际 target 后端生成训练所需数据；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [TensorRT-LLM 1.2.0rc6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc6) | 2025-12-23 | Pipeline ranks 消费首阶段的同一调度结果，但仍逐 rank 等待本地资源；同族重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [NCCL v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1) | 2025-12-24 | 扩容明确要求协调 rank 发一次性 UID，保留旧 rank 身份并在新组就绪后退场旧组；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [SGLang Model Gateway v0.3.0](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.0) | 2025-12-25 | Gateway 引入独立 worker UUID 与分层指标名称，地址由寻址用途转为属性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md) |
| [MegaRAG](https://arxiv.org/html/2512.20626v1) | 2025-12-25 | 在长文档建跨页多模态图，以选择的子图帮助消费上下文；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [MicroProbe](https://arxiv.org/html/2512.20630v1) | 2025-12-25 | 先挑有限探针再测可靠性，把人工构造的覆盖、组合指标和不确定性计算分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：原结果只覆盖其特定评测和设计条件。 |
| [Spurious Forgetting diagnostics](https://arxiv.org/html/2512.20634v1) | 2025-12-25 | 区分任务对齐失配与更深表示变化，用干预探测而非仅凭过去任务掉分；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Gate-Norm Attention Pruning](https://arxiv.org/html/2512.20636v1) | 2025-12-25 | 直接从权重近似 QK 耦合筛可省的 attention 支路，并将残差／MLP 留做可比控制；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Competency Gaps](https://arxiv.org/html/2512.20638v1) | 2025-12-25 | 从稀疏特征构造分组诊断，分别识别题库欠覆盖和模型的低胜任子面；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Mixture of Attention Schemes](https://arxiv.org/html/2512.20650v1) | 2025-12-25 | 按 token 给 MHA、GQA、MQA 候选加权，明确模型质量和能否省物理 KV 各自的条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Eidoku](https://arxiv.org/html/2512.20664v1) | 2025-12-25 | 用受限推理图的违反代价在可能高置信的候选中做二次校验，检验独立拒绝性能；2 + 2 + 2 = 6 | 深入完成 | 仅报告：原结果只覆盖其特定评测和设计条件。 |
| [Dominating vs Dominated](https://arxiv.org/html/2512.20666v1) | 2025-12-25 | 将多概念生成里的一个概念压倒另一概念单列为可测失效，分开看数据支持与核的动态线索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [FOTON](https://arxiv.org/html/2512.20668v1) | 2025-12-25 | 对前向误差信号的传递使用正交结构约束，比较深层局部梯度代理与 BP；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Vision-Language Reward objectives](https://arxiv.org/html/2512.20675v1) | 2025-12-25 | 在共同数据和架构上比较视觉奖励目标，分开完结的标注和轨迹进展的排名；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [PHOTON](https://arxiv.org/html/2512.20687v1) | 2025-12-25 | 由粗粒度 latent 条件重建较细序列，在工作集与语言质量之间做阶段比较；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Nemotron 3 家族白皮书](https://arxiv.org/html/2512.20856v1) | 2025-12-25 | 在近匹配 active / total 参数与训练预算下公开低维专家的定量对照；同族重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#先改变通信坐标再扩大稀疏容量) |
| [FlashInfer 12-21～27 Nightly](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251227) | 2025-12-27 | 指定后端允许独立的非连续 query stride，另补输入为空时 collective 仍能完成的资格；同族重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#kernel-怎样保持语义) |

## 4. 证据与知识整合

当窗新增及实质修订如下。已有日证、公开日与具名来源限制见 [原件对照](./_sources/PAPER_DELTA.md)。

### [ALE-Agent on AHC058](https://sakana.ai/ahc-2025/)

日文机器字段 2025-12-23T00:00:00+09:00 对应北京时间 12-22 23:00。原文记录多个模型并行提出和验证候选、比赛时长及投入。[AtCoder 同场榜](https://atcoder.jp/contests/ahc058/standings)要求登录。名次仅为 Sakana 当场自报，本周采用的方案与开销边界无需该名次支持。只有一次具体启发式题、给定规则与预算，欠匹配用量的选择算法消融，不推广普遍代码可靠性、真实工业优化或净人力收益。后续英文稿按同场已知事件。

### [Dion2](https://arxiv.org/html/2512.16928v1)

[原榜 New #4](https://web.archive.org/web/20251222041051id_/https://arxiv.org/list/cs/new#item4)。v1 §§2–4/Figs.1–3 和 Table 1。不把进入 Newton–Schulz 的矩阵变小当作所有参数或 optimizer 都更小。比较 300M/20B FineWeb 与作者较大配方的缩减、列选择与更新质量及计算边界，实际 gathered gradient、误差反馈和并行通信另计。[11-21 项目议题](https://github.com/microsoft/dion/issues/16)担任早机制线索。12-22 精确稿采用完整训练对照和附加边界，未宣称方法此日全球首次。

### [PAACE](https://arxiv.org/html/2512.16970v1)

[原榜 New #21](https://web.archive.org/web/20251222041051id_/https://arxiv.org/list/cs/new#item21)。v1 §§3–4、Tables 1–2。教师及演化评估把任务成功率、语义代理和压缩比加权，剪除、重写和摘要未做独立算子消融。AppWorld、OfficeBench 限给定任务环境。保有副作用的实际历史、当期许可和计划版本，模型相似评分不具形式等价保证；只采用良性模拟，不触发外部工具。

### [LongShOTBench](https://arxiv.org/html/2512.16978v1)

[原榜 New #24](https://web.archive.org/web/20251222041051id_/https://arxiv.org/list/cs/new#item24)。v1 §§3.4–3.5、Figs.1–2 与 Tables 3–4 的视频/语音/声音 annotation、开放式问题和分级评分。同一个候选的遮挡及缺模态会改变可答性，模型的后续工具处理与原始内容参考资格分开。保长视频、预算和人工复核支出，不以弃用某通道或模型单数声称跨所有视频的信息充足。

### [SpecBundle／SpecForge v0.2](https://www.lmsys.org/blog/2025-12-23-spec-bundle-phase-1/)

原 12-23 技术文的 Multi-backend Support、Performance、Roadmap 与 [发布 collection](https://huggingface.co/collections/lmsys/specbundle)。接口明确当前 SGLang、HF Transformers target backend 及 generate_eagle3_data 责任，online/offline 采用共同训练入口而数据搬运仍不同。Phase 1 的 instruct 每份 draft 依 model revision、特征形态、tokenizer、规格和数据再生成约束。原比较同时变训练数据规模、生成分布和 toolchain，不能将 acceptance 或厂商最快倍数解析为独立因果或任意工作负载收益。长上下文、reasoning/VLM 与 MTP 属 roadmap。Ch48 已覆 artifact identity、保真 verifier 与验证成本，不因阶段落地重复写。现行两个作者文档深链接 404 时不推源码 tag，模型 collection 为真实可读工件观察。

### [TensorRT-LLM 1.2.0rc6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc6)

发布/PyPI 12-23，同支 rc5 别于前一周稳定 1.1。[#9659](https://github.com/NVIDIA/TensorRT-LLM/pull/9659) 以第一 PP stage 决定，沿相邻 rank 传播可序列化调度；各 rank 仍重试本地 KV 不足，部分情况下等待传输完成并释放槽。没有共享所有 rank 设备状态，仍可能有 pipeline bubble，尤其 held cache 不能提前回收。另 [#9885](https://github.com/NVIDIA/TensorRT-LLM/pull/9885) 的单模型 EAGLE3 sampling 走独立适配，[#9835](https://github.com/NVIDIA/TensorRT-LLM/pull/9835) 的 AutoTuner tactic 恢复按序列化缓存资格；不将两个开关凑成保障或全图测速。已签的是精确具名 patch 范围，未运行平台。

### [NCCL v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1)

官方 [归档 API](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2292/user-guide/docs/api/comms.html#ncclcommgrow)、精确 [header](https://github.com/NVIDIA/nccl/blob/v2.29.2-1/src/nccl.h.in) 与 [init](https://github.com/NVIDIA/nccl/blob/v2.29.2-1/src/init.cc)。可用父组先等待无未完成 work；旧各 rank 原编号保留而加入者提供增长 ID 与新增位置，协调者也传 ID；成功后旧组应销毁，UID 不继续用。治理状态、训练分片和 epoch 不由通信库迁移。新 host put/wait 在 CUDA 12.5+ 支持 NVL CopyEngine 或网络 CPU progress，窗口注册、可观测完成和路径资格与 grow 分开；不能用 zero-SM 说无搬运或无 CPU 成本。Ch36 写入 grow 与恢复应用责任，早先 2.28.7 revoke 并存。

### [SGLang Model Gateway v0.3.0](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.0)

精确 [#15540](https://github.com/sgl-project/sglang/pull/15540) 的 worker 管理资源 URI/解析 UID、[#15106](https://github.com/sgl-project/sglang/pull/15106) 的六层指标与命名，以及 12-25 原 tag 的 migration。地址仍用于网络连通，工具和告警依赖的是各自标识和观察面。归并部署不证明因缓存、负载和 retry 条件变化仍保相同统计量，动态注册、接驳和真实故障另验。HTTP/gRPC 路由和 Kubernetes discovery 在支持模式出现，未配置和其它环境不继承。只公开迁移与性能范围，未推外部网络操作。

### [MegaRAG](https://arxiv.org/html/2512.20626v1)

[原榜 New #7](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item7)。v1 §§3.1–3.3、§4、Tables 1–2。MLLM 的页解释抽取实体和关系，得到的图作为检索索引；它不是原始图文证据，也不将遗漏实体修回。UltraDomain 和多模态样本的 win rate 依评判设置。抽取全部 pages、图查询、回读原件和裁判成本独立计，Ch76 既有图索引与来源。

### [MicroProbe](https://arxiv.org/html/2512.20630v1)

[原榜 New #11](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item11)。v1 §§3、5–6/Tables 1–2。100 strategic probes 和受测模型分组说明小探针集可用于局部诊断，同一组合指标的验证不等代表整个部署人口。指标学习、挑样和验证可能共用构念。保置信区间所需的抽样假设，并记录未见任务、模型与条件；本报告只采设定人口的正反测法。

### [Spurious Forgetting diagnostics](https://arxiv.org/html/2512.20634v1)

[原榜 New #15](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item15)。v1 §§3–5/Tables 1–2、Fig.1–2。作者用设定的浅层对齐与冻结干预构造随序训练配对，局部重对齐后能回升的结果用于诊断。冻结比例、训练阶段控制和数据域是受限条件，恢复一项读出不能证明实现了通用知识保存。Ch28 已有训练阶段、可用读出与真实遗忘分验。

### [Gate-Norm Attention Pruning](https://arxiv.org/html/2512.20636v1)

[原榜 New #17](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item17)。v1 §§2–5/Figs.1–2/Tables 1–2 核 weight-only 度量和不同剪法。在作者 checkpoint 分别看 WikiText、零样本和剪除级别。QK 度量不能说明模型完全不使用该层，较长序列与真实 GPU 工作量也不由简单算子数替代。Ch14 的 mask/权重结构和实际读者资格已有承载。

### [Competency Gaps](https://arxiv.org/html/2512.20638v1)

[原榜 New #19](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item19)。v1 §§3–4、Figs.1–2/Tables 1–2。SAE 词典与题目由同样的表示条件获得，是否出现某特征与真实构念是否被测试属于不同问题。例子有读出和映射依赖，少见不等没考，也不授因果缺陷。需外部题库、人工分类和模型家族复测。

### [Mixture of Attention Schemes](https://arxiv.org/html/2512.20650v1)

[原榜 New #26](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item26)。v1 §§3–4、Eq.5、Table 1。四层 d=384 模型在 WikiText-2 训练 500 次迭代。soft mixer 验证 loss 2.3074 略优于 static mixture 的 2.3093，普通 MHA 更低为 2.2940，且作者单次训练迭代约 500ms 对 mixer 1680ms。作者实现并行执行三个分支，top-1 路由留作未来。真实 K/V 驻留要看分配与更新，不能把路由权重低当物理释放。未跑服务 kernel，保既有 MHA/GQA/MQA 确定形状的简单基线。

### [Eidoku](https://arxiv.org/html/2512.20664v1)

[原榜 New #35](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item35)。v1 §§3–5 提出 Mahalanobis 距离、累计代价与阈值，实际 RGD §§8.2、附录 A.3–A.4 在诱导的小图上判断节点连接。cosine 仅用于构造干扰项，实际 verifier 未使用整套拟议校准。故只采局部结构反证，CSP 拟定结构不足以自动确认自然语言语义、完备前提或低误拒。仅保该分布的对照与限制，未推出独立可信生产 gate。

### [Dominating vs Dominated](https://arxiv.org/html/2512.20666v1)

[原榜 New #36](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item36)。v1 §§3–5/Figs.1–2。DominanceBench 的提示、标签、seed 与模型配方决定对照；训练例构成和 attention 追踪各提示可能来源，不能仅据可视化确定全部原因或推出修正无损。Ch24 已有条件竞争、生成质量和采样约束。

### [FOTON](https://arxiv.org/html/2512.20668v1)

[原榜 New #37](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item37)。v1 §§2–4、Fig.1–2、Tables 1–2。按 PEPITA 及正交 BP、正交化与误差信号的不同角色，集团方向的一致度是局部统计。MNIST/CIFAR 的 fully connected 网络及五次 runs 限外推，正交维护的代价、精确梯度的必要条件和更大架构稳定性不应省略。

### [Vision-Language Reward objectives](https://arxiv.org/html/2512.20675v1)

[原榜 New #42](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item42)。v1 §§2–4/Tables 1–2/Figs.1–2。随机对的 GT reward ordering 与专家 rollout 中的 step 进展是两种评价，同覆盖任务用多视角测遮挡变化。部分目标对另一个量尺未同步提高。奖励和实际成功条件不等，保模型输入、动作作用域、真实环境验证和多视角成本。

### [PHOTON](https://arxiv.org/html/2512.20687v1)

[原榜 New #45](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item45)。v1 §§2.1–2.3、§3.1/Table 1/Figs.1–3。底向上编码按 chunk、顶向下消费较粗状态并训练 reconstruction/next-block 表示，仍在段内做 autoregressive。prefill 与 decode 的 throughput-per-memory 各算，实际有不同任务和模型规模失配。错层/细节失真与算子效率必须另验；这里只依据 v1 的层级重建、递归一致性训练目标与实际推理流程。

### [Nemotron 3 家族白皮书](https://arxiv.org/html/2512.20856v1)

[原榜 New #108](https://web.archive.org/web/20251225073442id_/https://arxiv.org/list/cs/new#item108)。[12-15 原技术博客](https://developer.nvidia.com/blog/inside-nvidia-nemotron-3-techniques-tools-and-data-that-make-it-efficient-and-accurate/)已介绍 Super/Ultra 的窄维专家、MTP 和 NVFP4 计划。12-25 精确 v1 §2.2 Fig.3、Table 1 另有可核的对照协议：标准路由的 4096 维、128 选 6 换成 routed expert 的 1024 维、512 选 22，gate 和 shared path 保持全宽；两侧约 8B active／73B total，同训 1T token、同作者所述超参。MMLU-Pro 48.30→52.87。这个结果衡量组合配置的质量，实际传输、投影成本、拓扑和 wall-clock 没有用该表验证，权重读量或端到端成本不能直接照维度倍数换算。只记可核 v1 的定量证据角色，W51 的原公开和 Nano 工件不重计，当前官网 PDF 不作历史字节证明。Ch21 已有低维 dispatch 与全宽 gate/shared path 的共存边界，书稿不需新增。

### [FlashInfer 12-21～27 Nightly](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251227)

[12-20→12-27 exact](https://github.com/flashinfer-ai/flashinfer/compare/nightly-v0.5.3-20251220...nightly-v0.5.3-20251227.patch) 12 项。[#2254](https://github.com/flashinfer-ai/flashinfer/pull/2254) 将 trtllm-gen attention 读取的 query stride 传给 TMA descriptor，XQA 未在本次实现。[#2247](https://github.com/flashinfer-ai/flashinfer/pull/2247) 移植 TRT #9822 零本地 token 合法送入 all-to-all，不能因此跳过全组或变更 collective 参与顺序。#2261 隔离 SM120/121 blockwise FP8 N 不对齐的专有形状。三个命题均按固定编译、架构与数据布局验；nightly 不能代 GA。

## 5. 缺口与下一步

以下为本窗终态保留项。受限或缺失的部分不用于正面证据、Books、无遗漏结论或性能与安全保证，精确重开条件见 [具名差额](./_sources/PAPER_DELTA.md)。

- 腾讯混元整体、已识别的同论文身份，以及各 Daily 已停止的 OpenReview 验证页保留原停止条件。用户明确恢复对应身份且原始材料可读时，只重开对应项。身份见具名差额和逐日记录。
- [机构档](./_sources/WEEKLY_ORG.md)的 Ai2 Papers、Physical Intelligence、BFL Blog、Reflection 与 EverMind 部分历史页只接受当窗可信截段或具名公开工件。SpecForge 当年精确源码标签、两处旧 docs 链接及全条件基准证据不足，保留原公告和实际仓库支持范围。
- [AtCoder 赛事榜](https://atcoder.jp/contests/ahc058/standings)返回登录页。只在可公开读取同场官方榜时定点复查名次。
- [论文差额中的保留项](./_sources/PAPER_DELTA.md#已区分的早稿与外部保留)仅恢复确切早原稿/版本的日期、正文或独立差额。已有日证、跨日与新版本分开；缺可用原件的不作零命中或基线通过。
- 窗外：12-28 起由已通过独立验收的 [2026-W01](../../../2026/weekly/2026-W01/README.md) 覆盖。旧周报写到 12-28 的窗口不沿用。

## 6. 复核

复核者：`/root/week_acceptance`，白皮书新增差额 `/root/weekly_projects`

结论：通过

复核覆盖七份对应 Daily、60 个来源登记项、20 项候选证据与 Books 处置、具名早稿和重要修订，以及 Ch36 实际新增。已修正 21309 的翻译归属、MoAS 的 MHA 反侧、Eidoku 实施范围，并读取 20629/20662 精确 v1 后关闭采用。首批 Build 与 Ch36 实际 PASS 后复读段落前后和 Git 索引对象。其余普通排除按来源和理由抽查，当前历史目录及验证停点按 §5 保留。V3 校验、42 项窗口测试、局部引用及工作树、缓存区 diff 校验通过。新增第 21 项由另一位非作者独立复核。原榜 #108、v1 §2.2 的条件和表 1、12-15 博客与早期模型卡各自限定证据权限，Ch21 已有覆盖，先前 20 项不重复审。完整检查见[独立回执](./_sources/WEEKLY_ACCEPTANCE.md)。
