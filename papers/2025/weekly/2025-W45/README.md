# Weekly Research — 2025-W45

**规范：** V3
**窗口：** 2025-11-02 ～ 2025-11-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:49:08+08:00

## 1. 结论

ZeRO-3 在本地参数分片实际已是 FP32 且无 optimizer offload 或交换时，可避免第二份 master 权重，已补入 Ch41。分布式取消要在 stream 建立前建立传播链。SGLang 图像视频去噪将 stage 编排和并行维度交给不同角色。PAD 的高接受阈值在 AIME24 降低准确率，KVTC 的跨阶段压缩也仍要恢复为 decode 可读的 KV。

七份已验收 Daily 的补充窗完整覆盖 11-02～08，沿原处置复用 581 条原表行。[Git 旧稿](./_sources/LEGACY_2040758.txt)只作具名查漏。本周有 39 项候选证据，深入 31、标准 8，其中 6 项重要修订不重复评分。Books 整合 1 项、已有覆盖 37 项、仅报告 1 项。全周独立复核通过。

## 2. 来源覆盖

[七个自然日复用](./_sources/DAILY_REUSE.md) · [机构原件](./_sources/WEEKLY_ORG.md) · [精确工程](./_sources/WEEKLY_PROJECTS.md) · [具名补查](./_sources/PAPER_DELTA.md) · [原始请求索引](./_sources/EXACT_SOURCE_INDEX.json)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ANTHROPIC | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-GOOGLE-AI | 各 Daily 的 Google Blog/DeepMind 与保留主题过滤的 Publications 可用段，沿各日原页末。11-05 BJT Suncatcher、11-06 DS-STAR 分别沿原事件。 | 受阻 | 历史 Publications 缺段与指定 OpenReview 身份沿原停止。 |
| SRC-META-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-QWEN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-DEEPSEEK | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MOONSHOT | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-TENCENT-HUNYUAN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 混元全源及已经识别的同身份材料保留原停点，需用户明确恢复授权。 |
| SRC-ZAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MINIMAX | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ARXIV | 七份 Daily 的主题和证据照原采用，补取 11-03～07 的官方 CS 日榜及 11-08 重复的周五榜，[定点清单](./_sources/PAPER_DELTA.md)保存原条目。 | 受阻 | New 与 Cross、Replacement 分开，未确认早稿、其他主分组与许可停项仍按具体材料保留。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可见 10-24 Studio → 11-19 KI für Deutschland。 | 已检查 | 仅为所见官方技术段的两侧，不延伸到后出 Mistral 3。 |
| SRC-AI2 | [Research o=54](https://allenai.org/research?o=54) 实际日期序列 10-22 → 11-04 OlmoEarth 两则 → 11-18。仅按原文区分地球观测基座及地球应用，沿 ROADMAP 暂缓该领域；[Papers](https://allenai.org/papers) 另查。 | 受阻 | Papers 缺同窗原历史段。可复查首方特定论文到达才重开。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 Kontext → 11-25 FLUX.2，另看 [Blog](https://bfl.ai/blog) 的公开产品渠道。 | 受阻 | 现可用 Blog 历史范围不足以代表本窗，需带日期的具名工件。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 原历史 429 沿停，前侧 Knowledge Insulation 只能正证自身。 | 受阻 | 需要合法可读 11-02～08 官方技术正文或目录，不沿当前主页作阴性覆盖。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 10-16 RTFM → 11-10 Manifesto → 11-12 Marble。 | 已检查 | RTFM 已归 W42，Marble 公开扩展属 W46，不混为同日。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 → 2026-07-26。 | 已检查 | 所见官方档无本窗具名研究。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 和 [Newsroom](https://reflection.ai/newsroom) 只见较新分页与 08-09 技术文。 | 受阻 | 同窗带日技术原档或具名工件缺失。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 的公开节点 2026-03-10。 | 不适用 | 早于机构已证发布入口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 的 10-27 Tinker LoRA 较晚一段。另查 [News](https://thinkingmachines.ai/news/)。 | 已检查 | 具名文章按原日期，不将发布方计算环境更新当此窗新训练技术。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 可见 10-27 Environments program 与后出的训练活动，停在对应邻接段。 | 已检查 | 已有环境和 evaluation artifact 路径保留，限可见目录。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 10-30 招聘 → 11-05 PD-NCA → 11-17；[作者技术页](https://pub.sakana.ai/pdnca/) 原公开标 10-31。 | 已检查 | 11-05 是介绍已公开模拟研究。数学/训练作用按原 10-31 W44，未把模拟变成生物实验。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构在 2026-05 对外。 | 不适用 | 目标窗早于正式入口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早 2025-12-01，[Publications](https://www.mindlab.im/publications) 后续。 | 不适用 | 早于可见公开来源。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) MAGI-1 和 [MagiAttention release](https://github.com/SandAI-org/MagiAttention/releases) v1.0.4 10-13 → v1.0.5 11-19。 | 已检查 | 当窗未见公开相邻发行，不能推广到所有开发提交。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 所见 09-30 LoCoMo → 11-18 及之后。 | 已检查 | 历史可见片限定，早材料留 W40。 |
| SRC-METR | [Research](https://metr.org/research/) 10-14 MALT → 11-19，按 [Updates](https://metr.org/updates/)、[Notes](https://metr.org/notes/) 相邻段分开查。 | 已检查 | 沿原文可见 scope 去重，不从新导航推覆盖所有内测。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条 [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16 → [v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13；[PyPI torch](https://pypi.org/pypi/torch/json) 2.9.0 10-15 → 2.9.1 11-12。 | 已检查 | 2.9.0 在 W42，按已发布正本。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条 [core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18；[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.16.0rc0.dev104934 11-01 → 0.16.0rc0.dev116551 11-10，窗内实际 64 个 dev 工件版本，精确表见附件。 | 已检查 | 当窗 0.16.0rc0.dev 的多渠道工件，保真实发行元数据，不从流水构建号推长期机制。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条、[第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条 [v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1) 10-24 → [v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) 11-06 → [v0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) 12-09；[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.18.1 10-24 → 0.18.2 11-06 → 0.18.3 12-09。 | 已检查 | 0.18.2 11-06，exact 十份补丁。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条 [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15 → [v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14；[PyPI verl](https://pypi.org/pypi/verl/json) 0.6.0 10-16 → 0.6.1 11-14。 | 已检查 | 按原发布及首包区间。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条 [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03 → [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) 11-19；[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.11.0 10-04 → 0.11.1 11-19。 | 已检查 | 0.11 稳定包在两侧，Dynamo 消费方版本不代本项目发布。 |
| SRC-SGLANG | [第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条 [v0.5.4](https://github.com/sgl-project/sglang/releases/tag/v0.5.4) 10-26 → [v0.5.5](https://github.com/sgl-project/sglang/releases/tag/v0.5.5) 11-07 → [gateway-v0.2.3](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.3) 11-17；[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.4.post2 11-01 → 0.5.4.post3 11-05 → 0.5.5 11-07 → 0.5.5.post1 11-11。 | 已检查 | 正式 .5.5 与 .5.4.post3 单列，11-07 Diffusion 重点由官方正文与 exact code。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条 [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21 → [v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13；[PyPI triton](https://pypi.org/pypi/triton/json) 3.5.0 10-14 → 3.5.1 11-12。 | 已检查 | 3.5.0 发行在前窗，按已发布正本。 |
| SRC-FLASHINFER | [第 32 页](https://github.com/flashinfer-ai/flashinfer/releases?page=32) 10 条、[第 31 页](https://github.com/flashinfer-ai/flashinfer/releases?page=31) 10 条 [v0.5.0rc3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0rc3) 11-01 → [nightly-v0.5.0-20251102](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.0-20251102) 11-02 → [v0.5.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0) 11-02 → [nightly-v0.5.0-20251103](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.0-20251103) 11-03 → [nightly-v0.5.0-20251104](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.0-20251104) 11-04 → [v0.5.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.1) 11-04 → [nightly-v0.5.1-20251105](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.1-20251105) 11-05 → [nightly-v0.5.1-20251106](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.1-20251106) 11-06 → [v0.5.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.2) 11-07 → [nightly-v0.5.2-20251107](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251107) 11-07 → [nightly-v0.5.2-20251108](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251108) 11-08 → [nightly-v0.5.2-20251109](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251109) 11-09；[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.5.0rc3 11-01 → 0.5.0 11-02 → 0.5.1 11-04 → 0.5.2 11-07 → 0.5.3 11-21。 | 已检查 | .5.0/.1/.2 三次 GA 与 nightly 边界分开。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条 [v2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) 10-18 → [v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11；[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.7 10-22 → 2.28.9 11-18。 | 已检查 | 已验 2.28.7 接口不重复，核当期 channels。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条 [v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) 10-14 → [v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) 11-25；[PyPI transformers](https://pypi.org/pypi/transformers/json) 4.57.1 10-14 → 4.57.2 11-25。 | 已检查 | 稳定、候选与夜间分发均沿实际发布种类。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条 [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) 10-20 → [v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03 → [v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) 03-07。 | 已检查 | v0.16.0 11-03 单列；不把早 RC 的累积 summary 当新流程。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条 [ray-2.51.1](https://github.com/ray-project/ray/releases/tag/ray-2.51.1) 11-01 → [ray-2.52.0](https://github.com/ray-project/ray/releases/tag/ray-2.52.0) 11-22；[PyPI ray](https://pypi.org/pypi/ray/json) 2.51.1 11-01 → 2.52.0 11-22。 | 已检查 | 沿 GitHub release 和 PyPI。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 原协议版本窗边，只在明确新变更触发。 |
| SRC-TENSORRT-LLM | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条 [v1.2.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc1) 10-22 → [v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2) 11-07 → [v1.2.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc3) 11-21；[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc1 10-22 → 1.2.0rc2 11-07 → 1.2.0rc3 11-21。 | 已检查 | 1.2.0rc2 11-07 package 和 release 同日。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条 [v0.6.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.0) 10-28 → [v0.6.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.1) 11-07 → [v0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0) 11-27。 | 已检查 | 0.6.1 11-07 与 0.6.0 基线逐项分开。 |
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
| SRC-DEEPGEMM | 沿 SGLang、FlashInfer 和 TensorRT-LLM 的实际消费后端触发，见精确差分。 | 已检查 | 下游接口不证明独立新版发布。 |
| SRC-A2A | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.5.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0) | 2025-11-02 | 统一 trtllm-gen／XQA 分页 KV 接口时，保持 NHD、HND 各自的 stride、尺度和后端资格。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#kernel-怎样保持语义) |
| [KServe v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) | 2025-11-03 | 在 LLMInferenceService init 的 CA 注入中保留显式环境字段，分别核对证书 ConfigMap、路径和实际挂载。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-KSERVE-TOPOLOGY` [Ch53](../../../../books/part-05-inference-system/53-kserve-llm.md#组件与-ownership) |
| [ThinkMorph](https://arxiv.org/html/2510.27492v1) | 2025-11-03 | 将视觉中间操作作为可消费的推理状态，比较文本、视觉与交替三种推理路径；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量) |
| [IntAttn-Edit](https://arxiv.org/html/2510.27400v1) | 2025-11-03 | 把两类层对事实召回的影响作为编辑分配诊断，再同时更新 MLP 与 Attention；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [FlowMesh technical report](https://arxiv.org/html/2510.26913v1) | 2025-11-03 | 将跨 DAG 完全相同算子可复用与仅可同批执行的算子按不同身份判定；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-FOUNDATIONS` [Ch57](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md) |
| [FlashInfer v0.5.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.1) | 2025-11-04 | 补回长序列 decode 测试并修改能力装饰器的缺省值，明确能力网格及评测路径。重要修订，不重复评分。 | 深入完成 | 仅报告：这是受限发行与测试资格记录。 |
| [PlotCraft](https://arxiv.org/html/2511.00010v1) | 2025-11-04 | 评价图表显式覆盖交互修订，将指令遵从、图形质量和代码可执行性分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Policy Learning from Demonstrations with Residual RL](https://arxiv.org/html/2511.00091v1) | 2025-11-04 | 用易学的残差策略收集基座失败附近的成功经验，再让基座学习，并与示范覆盖分开考察；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Pivot-Aware Speculative Decoding](https://arxiv.org/html/2511.00351v1) | 2025-11-04 | 让标准 verifier 原会拒绝的草稿在被判非关键时直接通过，显式用任务效用换掉逐分布等价；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [LLM-guided equality saturation](https://arxiv.org/html/2511.00403v1) | 2025-11-04 | 把大模型用作改写搜索引导，等价性仍由既定 rewrite checker 和规则承担；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [KVTC](https://arxiv.org/html/2511.01815v1) | 2025-11-04 | 用校准后 PCA 和逐分量配 bit 压缩跨阶段 KV，解码仍消费已经重建的状态；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [IMO-Bench](https://arxiv.org/html/2511.01846v1) | 2025-11-04 | 分别评价数学终答、开放证明和评分者，并对局部分数与自动评审作参照；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SGLang v0.5.4.post3](https://pypi.org/project/sglang/0.5.4.post3/) | 2025-11-05 | 流和 LoRA 路径需要分别核 CPU 端提交、设备流身份与适配器能力。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#异步加载把-adapter-readiness-变成调度前置条件) |
| [EdgeReasoning](https://arxiv.org/html/2511.01866v1) | 2025-11-05 | 以边缘实机测 reasoning prefill／decode 与预算化模型，评价速度、尾时限和质量不再共用平均负载；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Tool Zero](https://arxiv.org/html/2511.01934v1) | 2025-11-05 | 把通用工具调用奖励和严格结果奖励分时调节，测和 SFT 起点不同的泛化；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Frugal Reasoning](https://arxiv.org/html/2511.01937v1) | 2025-11-05 | 保留较易题作为短输出条件，分离训练长度限制和测试预算变化；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [One-Shot Dynamic Threshold](https://arxiv.org/html/2511.02077v1) | 2025-11-05 | 用单样本校准生成期间的置信形态，以 step/block 阈值替代通用常数；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Contrast-Consistent Search](https://arxiv.org/html/2511.02089v1) | 2025-11-05 | 把无监督真假 probe 的对偶约束与线性几何的解构造对应，检查正负样本方向选择；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Input-Guided Block Pruning](https://arxiv.org/html/2511.02213v1) | 2025-11-05 | 固定全局层 mask 不能服务所有输入，让每条请求携带输入相关的深度选择；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [FIOC world model](https://arxiv.org/html/2511.02225v1) | 2025-11-05 | 把对象的相对静态内容和受动作改变的动态变量分开，用预测和交互对照检验消费者可读性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [AMER multi-query retrieval](https://arxiv.org/html/2511.02770v1) | 2025-11-05 | 由同一 query 自回归预测多个向量读取不同目标，再显式聚合；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [GRACE teacher selection](https://arxiv.org/html/2511.02833v1) | 2025-11-05 | 把教师输出分布与给定学生的匹配作为 teacher selector，而非只选教师榜分；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [CGES](https://arxiv.org/html/2511.02603v1) | 2025-11-05 | 把置信聚合与是否继续采样结合，以后验阈值分配每题预算；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [DeepSpeed v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) | 2025-11-06 | 参数 shard 实际已是设备 FP32 且无 offload 或 swap 时，optimizer master 可以共享原存储；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略) |
| [Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/html/2511.02886v1) | 2025-11-06 | 在固定 ARC 任务定义下分离训练好递归模型和按任务临时适配及其时间预算；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [Decoupled Entropy Minimization](https://arxiv.org/html/2511.03256v1) | 2025-11-06 | 把 entropy objective 的推开低置信项和抬升赢家梯度分解，观察两部分可能反向；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Adaptable Hindsight Experience Replay](https://arxiv.org/html/2511.03405v1) | 2025-11-06 | 将失败搜索路径中的已获信息按备选搜索问题复用，学习与搜索分开评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md) |
| [Self-Redraft](https://arxiv.org/html/2511.02854v1) | 2025-11-06 | 明确让模型在改进现有解或重写之间选择，拆开生成反馈和候选评估的失效；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [SGLang Diffusion／v0.5.5](https://www.lmsys.org/blog/2025-11-07-sglang-diffusion/) | 2025-11-07 | 用有序 pipeline stage 承载常规图像视频去噪，切开 core 序列并行、CFG 分支和可见结果交付；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#从-language-program-到异构多模态执行图) |
| [FlashInfer v0.5.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.2) | 2025-11-07 | 区分 swizzled FP4 的纯 padding 与真实数据写入，并将 XQA 的 KV scale 固定成该接口期望的标量。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) |
| [Dynamo v0.6.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.1) | 2025-11-07 | 客户端在 stream 建立前建立可取消的子请求，并在重试前检查停止；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) |
| [TensorRT-LLM v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2) | 2025-11-07 | 在 AutoDeploy 复用带 topology／dtype 的 AllReduce 工作对象，并区分低精度 MoE collective 的后端选择。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [OptiMA](https://arxiv.org/html/2511.03761v1) | 2025-11-07 | 为多代理动作组合声明事务与依赖，再按资源和冲突排序可行执行计划；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Multimodal reasoning across scenes](https://arxiv.org/html/2511.03768v1) | 2025-11-07 | 并排多图的正确识别和跨场景比较是不同能力，以分离对照观察越界解释；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Experience Synthesis](https://arxiv.org/html/2511.03773v1) | 2025-11-07 | 生成额外训练轨迹时同时给状态转移、奖励和理由，分开核合成器和下游代理收益；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [STARS](https://arxiv.org/html/2511.03827v1) | 2025-11-07 | 用 segment 作为拒绝采样单位结合 base 和偏好分数，比较整答与逐 token 控制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [DartQuant](https://arxiv.org/html/2511.04063v1) | 2025-11-07 | 按校准集旋转后分布重估离群程度，再决定量化形状预算；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Q3R](https://arxiv.org/html/2511.04485v1) | 2025-11-07 | 以可重加权二次上界逼近训练中 rank 惩罚，再在固定目标秩截断对照；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Tortoise and Hare Guidance](https://arxiv.org/pdf/2511.04117v1?download=1) | 2025-11-07 | 把 CFG 的条件噪声估计与额外引导项分成两种网格，只在较粗网格刷新引导；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |

## 4. 证据与知识整合

以下为本窗有可验证证据的新增命题。原日榜及早稿、撤回和精确版本见 [具名补查](./_sources/PAPER_DELTA.md)。

### [FlashInfer v0.5.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.0)

[rc3→GA](https://github.com/flashinfer-ai/flashinfer/compare/v0.5.0rc3...v0.5.0.patch) 两份差异。[#2001](https://github.com/flashinfer-ai/flashinfer/pull/2001) 的 Python dispatch、原生 stride 参数与 `test_xqa_batch_decode.py` 将 NHD/HND 的页轴、输出与 workspace 明确交接；现有测试跳过 XQA 的 FP8 query 和某些 q_len>1。另一个补丁只把部分 CUTLASS fused MoE 调用的非门控 activation 变为可选。后端、layout、dtype、长度和硬件需一起验，当前未跑 CUDA；Ch47 已给独立布局与页语义约束，较早三份 RC 只保 [W44](../2025-W44/README.md) 的原事件。

### [KServe v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0)

[rc1→GA](https://github.com/kserve/kserve/compare/v0.16.0-rc1...v0.16.0.patch) 的 16 项中，[#4777](https://github.com/kserve/kserve/pull/4777) 把是否已有两项 CA 环境键和实际 ConfigMap/路径选择分开，默认按 namespace，再读显式 AWS 变量。已存在的一般 CA 环境键不会重新追加，但 volume 和 mount 仍由该函数 append，原有任意环境值未必等于实际 projection。只支持本注入路径的字段保留，不能保证整个 Pod 重复 reconcile 的幂等、TLS handshake 或旧版本自动迁移。控制器渲染、init 容器实际证书文件和 S3 信任验收分别进行，Ch53 已有职责分层。旧 RC 的队列元数据、PVC 与 CA 概览不重复。

### [ThinkMorph](https://arxiv.org/html/2510.27492v1)

[原日榜 New #318](https://web.archive.org/web/20251103073000id_/https://arxiv.org/list/cs/new#item318)。精确 v1 §§2–5/Table 2–4。训练轨迹把重排、空间导航等中间视觉操作和文本共同组织；受控图任务对照里视觉补标作用随题型变化，作者另观察纯文本模式在某些 OOD 题仍足够。Bagel 个别任务改用 no-think，跨模型表不得解读成同算力机制净收益。生成和消费中间图增加成本，OOD 合成案例不证明任意视觉思维或内部过程忠实。

### [IntAttn-Edit](https://arxiv.org/html/2510.27400v1)

[原日榜 New #282](https://web.archive.org/web/20251103073000id_/https://arxiv.org/list/cs/new#item282)。精确 v1 §§4.1–4.2、5.2–5.3/Figs.1–4、Tables 1–2。对最后 subject token 的恢复影响比较后，以 `alpha` 在 MLP 和 Attention 编辑分配；ZsRE/WikiData 与 Qwen2.5、Mistral 是限定对照。局部激活 patch 不能唯一定位事实真实存储，编辑准确也需测试 paraphrase、外部事实和多 batch 干扰。保 Chapter 中 MLP 和残差读出联合解释，局部不同分配只改变受测编辑选择。

### [FlowMesh technical report](https://arxiv.org/html/2510.26913v1)

[原日榜 New #39](https://web.archive.org/web/20251103073000id_/https://arxiv.org/list/cs/new#item39)。精确 v1 §§3、3.1–3.3、5.1–5.3 和 Fig.5，把版本、参数规范化和输入 lineage 进入完整 hash，另以执行签名表示后端与参数兼容可并批资格。输入内容寻址定义 artifact 身份；跨任务引用、读取授权、外部副作用可重放和状态重试都需另验。作者在 6 个异构 GPU worker、Agent/后训练合成工作流上比静态和 round-robin，调度、去重、装载一起变化，成本差限受测价格和热状态。作者页标 10-30 只给简述，明确的方法及对照本周取自 11-03 原榜的精确论文。

### [FlashInfer v0.5.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.1)

[v0.5.0→v0.5.1](https://github.com/flashinfer-ai/flashinfer/compare/v0.5.0...v0.5.1.patch) 三项，读修改的长序列测试与 compute capability 装饰器，原测试集合与实际支持的形状不等价。延长序列再次可进入测试资格，缺省能力配置也有独立变化；未在各卡与输入上运行，作为版本对照，不改变通用分页或调度机制。

### [PlotCraft](https://arxiv.org/html/2511.00010v1)

[原日榜 New #6](https://web.archive.org/web/20251104073909id_/https://arxiv.org/list/cs/new#item6)。精确 v1 §§3.1–3.4/5.2–5.4、Tables 2–4。样本含单轮和多轮图形精修，多位开发者的参考代码只是可行实现。和人审的 Cohen kappa 随维度变化，不能拿图面整体分为逐条件正确背书。合成训练集、执行环境和裁判选项一起记录，跨题型和真实图表可信度需独立验。

### [Policy Learning from Demonstrations with Residual RL](https://arxiv.org/html/2511.00091v1)

[原日榜 New #73](https://web.archive.org/web/20251104073909id_/https://arxiv.org/list/cs/new#item73)。精确 v1 §3、§4/Figs.2–3 与实机范围。残差 RL 加到原 VLA 的执行动作上，借可验证奖励收集成功路径后给原策略 SFT。LIBERO 按可见训练任务比例与数据混合对照，实机抓放／插接是固定机器人和任务。收集、残差更新、回训、复位和监护都计费，受控成功不改变安全控制或证明所有未见任务。

### [Pivot-Aware Speculative Decoding](https://arxiv.org/html/2511.00351v1)

[原日榜 New #210](https://web.archive.org/web/20251104073909id_/https://arxiv.org/list/cs/new#item210)。精确 v1 §§3.1–3.3/4、Appendix A.1、Table 1。关键 token 以接 target rollout 后的终局效用降判断，实际由 target 特征分类器近似，漏掉关键 token 就不能借理想检测假设授理论保证。Qwen3-8B/0.6B thinking、32K、草稿长度10、八次 completions 的 AIME24 清楚显示阈值升到 0.7 时 acceptance 上升而准确率从 73 到 57（表内标准差分别公布），并非无损。需算分类器和补采成本，分布或输出质量要严格保真时仍用标准 SD。Ch48 已区分 exact 与近似 verifier 的不同承诺。

### [LLM-guided equality saturation](https://arxiv.org/html/2511.00403v1)

[原日榜 New #236](https://web.archive.org/web/20251104073909id_/https://arxiv.org/list/cs/new#item236)。精确 v1 的 equality saturation 模型、执行策略和评估章节。保可验 e-graph rewriting、外部引导质量和真实运行优化三份账；规则语义正确性的前提不能由合法 rewrite 替代，少走搜索项也不能证明目标成本最优。论文在设定 benchmark 比较运行时与图计数，LLM 查询费用、规则覆盖和后端具体语义仍需纳入。Ch49 已讨论编译器先确定可用等价条件再比较物理执行。

### [KVTC](https://arxiv.org/html/2511.01815v1)

[原日榜 New #911](https://web.archive.org/web/20251104073909id_/https://arxiv.org/list/cs/new#item911)。精确 v1 §§3.1–3.4 Eq.2–5、§4 Tables 2–5 与附录。分别 K/V 去位置旋转，跨层/头取样拟合 PCA，再用 DP 分配量化位数，存储传输后可按层逆投影；后端 decode 并非直接读码流。DEFLATE 独立无损但 PCA 截断与量化有损，sink 和不同分布需校准。H100/BF16/Mistral NeMo 12B 的 Table 5 只比较该简单实现与重算，不能从字节降幅推 TTFT。Ch45 已覆盖跨阶段存储、物理压缩与真实读取资格。

### [IMO-Bench](https://arxiv.org/html/2511.01846v1)

[原日榜 New #926](https://web.archive.org/web/20251104073909id_/https://arxiv.org/list/cs/new#item926)。精确 v1 §§2–5、Tables 4–6、Figs.4–5。受控题目改写保答案资格，证明需 expert rubric，GradingBench 又单测 grader。作者部分模型只有单次生成，另有模型使用不同预算，不能直接给模型排名因果。ICC/相关或人工一致只能支持受测群组，无公开训练语料真值便不保证零污染。

### [SGLang v0.5.4.post3](https://pypi.org/project/sglang/0.5.4.post3/)

[post2→post3](https://github.com/sgl-project/sglang/compare/v0.5.4.post2...v0.5.4.post3.patch) 88 个 patch。定点检查调用处从 Python 把 stream 取出传入到 C++ 包装取当前 CUDA stream，以及 [#12165](https://github.com/sgl-project/sglang/pull/12165) 在 Qwen3-VL 具体可适配层的分布。原始 CUDA stream 的调用时点、能否异步及跨进程生效须单测，Qwen3-VL 适配程式也不能证明所有多模态层可替换。该工件与后出的 .5.5 可共享改动；本表不以共用补丁证明 .5.5 独有行为。

### [EdgeReasoning](https://arxiv.org/html/2511.01866v1)

[原日榜 New #7](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item7)。精确 v1 的设备条件、输入和输出长度对照、Fig.6 预算化输出以及局限。各实测只用 Jetson AGX Orin 64GB。Table I 其他 Orin 型号只是规格背景，多种模型、量化与长度分别改变实际约束。将输出 cap 强制截断与受训模型自控分别比较，短时响应可带准确损失。依作者设备/硬件/负载解释，不从短 decode 或理想预算推可靠机器人延迟或通用边缘 SLO。

### [Tool Zero](https://arxiv.org/html/2511.01934v1)

[原日榜 New #41](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item41)。精确 v1 §§3.1、4.1–4.3、5.1–5.3/Figs.3–5、Tables 3–5。强化学习从已有 foundation 权重启动，先用较宽松的通用函数资格反馈，再提高严格匹配；多轮合成样本同时改变训练支持。BFCL 与其他函数 benchmark 是限定协议，各 ablation 的回报变动不证明新工具的真实操作能力。只采用良性结构化调用训练和评价角色，不执行。Ch33 已覆 reward、组样本及动作正确性分责。

### [Frugal Reasoning](https://arxiv.org/html/2511.01937v1)

[原日榜 New #44](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item44)。精确 v1 §§3–5/Figs.1–3/Tables 1–2。用经验成功分布过滤难度和覆盖，训练先受较短 context 约束，后调任务分布和上限。作者同时改变采样与训练阶段，不能把所有压缩归给易题一个因素。看每个预算点的 Pass@1 和长度归一指标，跨套题结果有分歧。需算总训练采样、被截断轨迹和推理尾部成本。

### [One-Shot Dynamic Threshold](https://arxiv.org/html/2511.02077v1)

[原日榜 New #83](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item83)。精确 v1 §§2–4、Table 1、Figs.1–5。只在受测 Fast-dLLM 模型按 GPQA/GSM8K/HumanEval 重新测 fixed 与 step/block 校准，对不同任务细粒度的 Pareto 不一致，HumanEval 激进参数会掉质量。单样本置信轨迹接近仅在 benchmark 内观察，校准费用、OOD 和不同长度须分开验，不能证明任意请求无需再调或信心等答案真值。

### [Contrast-Consistent Search](https://arxiv.org/html/2511.02089v1)

[原日榜 New #89](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item89)。精确 v1 的 contrastive eigenproblem 推导、方向和对照实验。未经真值标注的二元配对存在符号歧义，满足 consistency 的方向也不是模型相信命题的因果证据。比较程序求解和任务分布、提取层及对比样本构造，保方向选择、数据标签和探针评价三份成本。Ch66 现有知识已要求诊断 probe 和真实构念对齐。

### [Input-Guided Block Pruning](https://arxiv.org/html/2511.02213v1)

[原日榜 New #147](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item147)。精确 v1 §§3–5/Figs.1–2 与去层控制。相近 perplexity 的 mask 在下游任务表现可分开，input-conditioned predictor 由训练标注选分支，不能由运行前可算就免 profiling。batch 形状分叉、缓存/计算路径、训练和失效回退都要计。少执行层不承诺效率与任意任务质量，Ch17 已覆盖可变执行深度和状态布局。

### [FIOC world model](https://arxiv.org/html/2511.02225v1)

[原日榜 New #153](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item153)。精确 v1 §§3/5、Table 1 与 Fig.5。Fetch/Kitchen/Libero 的 LPIPS 度量预测像素特征。Fig.5 的静动态状态 probe 和交互结构对照来自 SpritesWorld。下游 RL 另依具体环境。重建/预测 proxy 不能批准真实可达性和物理一致性，动作外推、外观泄漏和训练采样均需单验。

### [AMER multi-query retrieval](https://arxiv.org/html/2511.02770v1)

[原日榜 New #394](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item394)。精确 v1 的多查询预测、训练及评价，聚合多个 ranked list 再看实际覆盖。训练负例、候选数量和检索深度变化会影响对照，多查询不是独立真值，重复证据仍需去重。核向量推理、索引 fanout 和 rerank 全部费用，Ch76 既有多源检索与证据选择。

### [GRACE teacher selection](https://arxiv.org/html/2511.02833v1)

[原日榜 New #426](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item426)。精确 v1 的 GRACE 对同学生计算 gradient cross-validation，Fig.1 及蒸馏表。15 个教师、LLaMA-1B/3B、GSM8K/MATH 的测试把教师自身得分、学生 loss 和分布 proxy 对比。相关排名来自受测学生与训练算力，不证明换学生或任务仍是最优；样本生成、拟合与完整训练费用都计。Ch29 已有教师与学生容量、可学数据及蒸馏监督对齐的论点。

### [CGES](https://arxiv.org/html/2511.02603v1)

[原日榜 New #327](https://web.archive.org/web/20251105073445id_/https://arxiv.org/list/cs/new#item327)。精确 v1 Algorithm 1–2、Table 1、Fig.3 对比固定次数 self-consistency。理论依赖理想校准以及有关样本条件；实际置信估计噪声、作答相关性和阈值扫参会改变停止点。单问少调用不能推到服务收益，仍需算评分、并发批、最长输出、坏例和回退预算。受测五题集有不同 operating point。

### [DeepSpeed v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2)

[v0.18.1→v0.18.2](https://github.com/deepspeedai/DeepSpeed/compare/v0.18.1...v0.18.2.patch) 共十项。[#7651](https://github.com/deepspeedai/DeepSpeed/pull/7651) 的 `_create_fp32_partitions` 在原分片实际 dtype 为 FP32 且非 optimizer offload、非 swap 时直接沿用设备上的本地 flat 张量；低精度和 offload 的分支保有复制，原 poststep 的 copy 调用在同一存储上无需转移第二份。配套图是启动期 case profile，未签全步峰值或吞吐。另核 #7645 的 overflow return、#7660 边缘 reduction dtype 及 #7659 的 0-D slicing，处理的是独立正确性路径。Ch41 已整合 storage identity 与恢复占用的窄段。

### [Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/html/2511.02886v1)

[原日榜 New #23](https://web.archive.org/web/20251106073255id_/https://arxiv.org/list/cs/new#item23)。精确 v1 方法、ARC 分组结果与限制。基础 TRM 层数、数据增强和按任务支持集优化均会改变结果，test-time adaptation 不是增加内部 recurrence 同样计算，额外每题梯度与选择时延须计。闭合任务示例与任务形变不构成线上可用监督，不跨大语言模型或未见推理任务。

### [Decoupled Entropy Minimization](https://arxiv.org/html/2511.03256v1)

[原日榜 New #196](https://web.archive.org/web/20251106073255id_/https://arxiv.org/list/cs/new#item196)。精确 v1 §§3–4 的梯度分解与 Tent 的受控消融。一项鼓励高置信选择，另一项在已有预测差距时提供不同梯度，组合削弱高置信样本的更新可能是有用正则也可能阻碍适配。不能将受测分布上的改进认定为真实标签正确或通用自训练收敛，温度/阈值、类偏和评估必须保留。

### [Adaptable Hindsight Experience Replay](https://arxiv.org/html/2511.03405v1)

[原日榜 New #253](https://web.archive.org/web/20251106073255id_/https://arxiv.org/list/cs/new#item253)。精确 v1 的 AHER 方法、AlphaZero 比较及评价。hindsight 轨迹通过可计算目标重新解释，重新标记代表改变奖励或任务的可见条件，实际搜索 budget 与训练数据资格不能合并；只适用于作者可复位模拟及匹配对照，开放任务须另核真实反馈、分布和复用成本。

### [Self-Redraft](https://arxiv.org/html/2511.02854v1)

[原日榜 New #9](https://web.archive.org/web/20251106073255id_/https://arxiv.org/list/cs/new#item9)。精确 v1 的执行外生成方法、LiveCodeBench 实验与两种 bottleneck 分析。对固定迭代预算比 Self-Refine 和使用外部执行反馈的强方法，局部改进伴低质量反馈、自选错误保留。固定迭代不等同 token 或时间成本，真实编译测试依旧是独立验证。仅采用一般代码推理，未执行或扩大到外部目标。

### [SGLang Diffusion／v0.5.5](https://www.lmsys.org/blog/2025-11-07-sglang-diffusion/)

作者 Architecture、Distributed Parallelism 段与 [v0.5.5 release](https://github.com/sgl-project/sglang/releases/tag/v0.5.5)、[0.5.4→0.5.5 exact](https://github.com/sgl-project/sglang/compare/v0.5.4...v0.5.5.patch) 的 Wan／Flux／Qwen-Image 路径。代码中 `ComposedPipelineBase` 把多个 stage 按序消费请求，模型组件、状态与输出协议由各 stage 持有。USP 把 Ulysses-SP 和 Ring Attention 用在 core transformer；CFG 各条件分支及其他模块的 TP 是独立的切分维度。沿用普通生成的模型路径，原 H100/H200 图只代表厂商选定实际负载。不能按安装和 stage 存在审批质量、任意尺寸、所有模型或稳定吞吐。另 [#12368](https://github.com/sgl-project/sglang/pull/12368) 是 PP+DP attention 的 LLM Prefill 条件，与 Diffusion 并不共享其正确性证明。Ch51 已有 control/data/compute 与 commit 角色，采用本窗 release 及原技术说明为一族。

### [FlashInfer v0.5.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.2)

[v0.5.1→v0.5.2](https://github.com/flashinfer-ai/flashinfer/compare/v0.5.1...v0.5.2.patch) 16 项。#2025 在 swizzle 分支为全 padding row 只写 scale padding，真实量化行仍保 padding columns 和真实 output 的布局；#2033 将 paged decode 的 XQA `kv_scale` 改走标量接口。路由修复与输入 topkPacked 条件属于其他分支。小 batch swizzle 是 patch 的目标，不据此签任意 shape、kernel 并发或吞吐；已覆盖交接给其他算子时对尺度、页布局与消费者资格的核验。

### [Dynamo v0.6.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.1)

[0.6.0→0.6.1](https://github.com/ai-dynamo/dynamo/compare/v0.6.0...v0.6.1.patch) 203 项，[#3635](https://github.com/ai-dynamo/dynamo/pull/3635) 中 Rust 包装在等待 stream 之前以原 ID 建子 context 并联到父；父已 stop 或 kill 时对子请求发 stop，migration 在下一次 attempt 前考虑取消。Python 测试分别观察既已停止与 generate 后 await 前停止的 server 状态和空 stream，运行时注释仍将部分后端处理交给服务端。未验证设备释放或任意后端都中止。另 [#3510](https://github.com/ai-dynamo/dynamo/pull/3510) 的 GPU→disk 配置标 Experimental，选择绕过 host cache 层不证明所有 IO 均是 GDS 或更快。Ch42 已覆等待/确认为止的取消竞争，Ch52 的 metadata、物理状态与存储层按已有职责复用。

### [TensorRT-LLM v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2)

[rc1→rc2](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.2.0rc1...v1.2.0rc2) 与 [#8803](https://github.com/NVIDIA/TensorRT-LLM/pull/8803) 精确 patch。SUM wrapper 以前每次新建并强制 NCCL，此次按 rank、world_size、dtype 复用对象并用 AUTO；服务旨在消除 CUDA graph warmup 中重复 workspace 分配的挂起源，未证动态进程组重组、缓存失效或一般 backend 均稳定。[#8675](https://github.com/NVIDIA/TensorRT-LLM/pull/8675) 的 CUTLASS/TRTLLMGen 低精度 alltoall 必须满足各自的 quant/layout 与启用条件。[#8501](https://github.com/NVIDIA/TensorRT-LLM/pull/8501) 只是 attention DP 的 FP8 blockwise grouped GEMM 路径。作者指出本 RC 需显式锁定 1.2.0rc2，通用预发行安装在当时会引入 onnx 依赖冲突；不外推为 GA 兼容／普遍提速。Ch49 已有图状态与 workspace 寿命约束。

### [OptiMA](https://arxiv.org/html/2511.03761v1)

[原日榜 New #25](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item25)。精确 v1 的事务建模、调度约束及 Table 2 合成实例。事务属性是调度模型假设；构造小批长短矩阵测求解器，无法证明实际外部工具副作用可回滚或事务语义自动可执行。冲突身份、并发错误、重试与时间来源须独验。Ch82 已有协调、治理和执行提交分界，保良性合成调度。

### [Multimodal reasoning across scenes](https://arxiv.org/html/2511.03768v1)

[原日榜 New #27](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item27)。精确 v1 §§3.1–3.2 的真实/合成图对及复杂任务的合成子集。共同对象集合用 exact match，单图二元识别是不同对照；同一套模板的错误不直接识别所有视觉幻觉的起因。评分、图组变化和单图对照须匹配，Ch66 已要求构念、验证对象和人口分开。

### [Experience Synthesis](https://arxiv.org/html/2511.03773v1)

[原日榜 New #29](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item29)。精确 v1 方法中的轨迹理由标注、experience model 目标、环境训练及评估。理由由模型写入，属于派生解释，不是下一状态或奖励真值。显式模拟转移和采用合成经验的效果分别依原环境与计算预算，保幻觉轨迹、额外采样、合法动作和真实回归边界。

### [STARS](https://arxiv.org/html/2511.03827v1)

[原日榜 New #44](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item44)。精确 v1 方法、测评分布及 ablation。只有目标 score 和采样假设吻合时才能按拒绝选择解释目标，代理偏好不能替真实任务或基础分布。长度分段、过采样、拒绝后重新生成以及每段验证都付费，未验任务上保原采样及明确质量标准。

### [DartQuant](https://arxiv.org/html/2511.04063v1)

[原日榜 New #140](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item140)。精确 v1 §§3–5/Table 1 等，随机旋转、端到端拟合和局部分布目标的对照。PPL 和九通用问答下的误差支持给定模型/精度范围，不能单看旋转目标推出数据外性能、更短实际时延或适配不同硬件。量化校准、旋转及运行时核兼容分别验收，现有 Ch54 已分开物理布局、精度及工作集。

### [Q3R](https://arxiv.org/html/2511.04485v1)

[原日榜 New #321](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item321)。精确 v1 §4.1/Eqs.1–2 与 §5.1 Table 1，小 `epsilon` 的平滑 log-det 及当前权重处二次 majorizer 分开。目标秩通过更新平滑量引导，未保证实际矩阵必为该秩，截断及微调结果也不等训练可用同等 rank 的 LoRA。ViT-Tiny CIFAR-10 以及论文其他小设置才支持文中局部相对结果，分解频率、额外训练／推理和最终硬件核要分开。

### [Tortoise and Hare Guidance](https://arxiv.org/pdf/2511.04117v1?download=1)

[原日榜 New #174](https://web.archive.org/web/20251107142545id_/https://arxiv.org/list/cs/new#item174)。精确 v1 8,145,251 bytes，分段 206 核 Content-Range 和 PDF EOF，SHA256 2ad5f41f577ff2897b4018920b9c6656456dceebd1d7f228a35086d56276779d。§§3.1–3.4/Eq.4–7、Algorithms 1–2、§4/Tables 1–3。条件噪声项仍在细网格求值，附加 guidance 的状态贡献用较粗网格和区间内 solver 外推，受误差代理和校准样本限定。SD 1.5/SD 3.5 Large/AudioLDM2 同 NFE 的 CFG-Cache 对照与原全步数基线分开，各质量指标有取舍。同 NFE 时，SD 3.5 Large/Euler 的 FID/CMMD 仍可落后于 CFG-Cache。NFE 少不证明任意硬件端到端提速或精确同分布。Ch24 已有条件 score、schedule、局部外推和数值费用的独立验收。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。只有对应原件到达后才定点重开。

- [Daily §5](./_sources/DAILY_REUSE.md#原-daily-来源结果)所需资料沿各具体身份停止。腾讯混元整体、已识别同身份、已确定停下的 OpenReview 不继续获取。需对应合法的原材料或用户明确解除原停止。
- [机构有限范围](./_sources/WEEKLY_ORG.md)的 Ai2 Papers、BFL/Reflection 历史技术、Physical Intelligence 429 需要当时带日原件或定点历史目录，现有前后发布仅支持各自。
- TetraJet-v2 有 [11-03 New #330](https://web.archive.org/web/20251103073000id_/https://arxiv.org/list/cs/new#item330)，作者 README 的 2025-10 先发缺当期同核心原件。只有带日早稿或作者确认日期含义才定点重开，不用新版 kernel 或旧通讯代替。
窗外交 W46 的 World Labs 11-10 Manifesto 与 11-12 Marble。Dynamo、NCCL、Triton、PyTorch 后续版本分别按实际日期和发布角色处理。

## 6. 复核

复核者：`/root/weekly_org`，独立于正文和书稿作者 `/root`。`/root/week_acceptance` 独立校准工程首批并复核 Books 实际写入。
结论：通过

首批六个工程家族由 /root/week_acceptance 独立校准。该复核者已从磁盘复查 Ch41 实际段落、相邻内容及原索引对象 cfee7282b920564427369fdc0cb07e83dae829b2。


核七份直接日证及 581 个原表行、原 11-03～07 日榜与 11-08 捕获的重复，复核本周 39 个候选的日期、证据、Books 处置。EdgeReasoning 明确只测 Jetson AGX Orin 64GB，FIOC 的 SpritesWorld probe 与其它数据独立，Q3R 的方法/结果节号、Common-O 的真实/合成样本、THG 的精确 PDF 及同 NFE 质量反侧均按原件校正。分层抽检早披露、同族、撤回、许可限制、安全及应用范围，包括 FlowMesh、K2 Thinking、2511.03293、2511.03725、2511.00833 与 OlmoEarth。工程沿精确基线和确定发布范围，未据缺失或局部页面给全量证明。Ch41 的 FP32 alias 写前与写后记录合格，索引对象保持。V3、95 个相对链接、工作区和索引差异检查通过。
