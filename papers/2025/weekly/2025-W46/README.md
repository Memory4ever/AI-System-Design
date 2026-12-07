# Weekly Research — 2025-W46

**规范：** V3
**窗口：** 2025-11-09 ～ 2025-11-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:38:59+08:00

## 1. 结论

本周七份已独立验收的 Daily 覆盖北京时间 11-09～15，直接沿用其 665 个候选键及原 Books 处置。旧稿日期整体偏后一天，原唯一具名 JAX-Privacy 已由 11-13 Daily 审阅和独立处置。同期日榜恢复了部分旧跨日项，本文另外确认 30 个采用家族，25 项深入、5 项标准。

SGLang 两个 post 采用一个家族。Post1 的批内 embedding 缓存按请求切片修正命中身份，已写入 [Ch51](../../../../books/part-05-inference-system/51-sglang.md)。Post2 的 capture 扩展单独记录。PyTorch、Triton、NCCL 和 verl 的局部变更各有版本或测试约束。Marble 的可编辑、可导出交付，以及 MCP RC 的远程任务状态，分别与产品愿景、后续正式协议区分。除一次 Books 整合外，25 项由现有章节承载，4 项仅报告局部实证。各来源仍有下文的历史可见性或原件边界。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-13, 11-14, 11-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-11, 11-14, 11-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-10, 11-11, 11-12, 11-13 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，已识别同身份材料亦止。 | 受阻 | 须用户明确恢复。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-10, 11-11, 11-12, 11-13, 11-14, 11-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-10, 11-11, 11-12, 11-13, 11-14, 11-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-09, 11-10, 11-11, 11-13, 11-14, 11-15 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | [七个实际 Daily](./_sources/DAILY_REUSE.md) 及 [cs/new 原公告](./_sources/PAPER_DELTA.md)，限已见旧稿差额及各日已有具名日期保留项。 | 已检查 | 11-11/12 取同期独立备份复原；具名停止、未证早稿与日期外部项仍隔离。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 所见 10-24 Mistral AI Studio → 11-19 KI für Deutschland。 | 已检查 | 仅签新闻公开目录；11-19 后窗。 |
| SRC-AI2 | [Research o=52](https://allenai.org/research?o=52) 和 [o=56](https://allenai.org/research?o=56) 实际各看至九条。10-22 olmOCR2 → 11-04 OlmoEarth → 11-18 DR Tulu → 11-20 Olmo3。 | 受阻 | 目标期 Papers 完整原目录仍无已核历史切片；研究页面不替论文全集，科学应用关闭，11-18/20 归后窗。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四研究卡的 05-29 FLUX.1 Kontext → 11-25 FLUX.2 夹窗。 | 已检查 | 限原站可见研究卡。 |
| SRC-PHYSICAL-INTELLIGENCE | 沿[原直接 429](../2025-W41/_sources/WEEKLY_ORG.md)，本周无已识别新的可确认机制且不重发该已知限流入口。 | 受阻 | 需本窗带日期的官方发布可读原件或目标期官方历史切片。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-16 Beta → 10-16 RTFM → 11-10 空间智能观点 → 11-12 Marble GA，另读 GA 与 Beta 原正文。 | 已检查 | 11-10 授观点日期；实现、导出边界及未披露项见 Marble 条。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 团队信息后直至 2026-07-26 合作。 | 已检查 | 只签公开可见目录。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 当前卡片止于 Beam 等 2026，旧初创同期发布的页面时间冲突沿历史记录。 | 受阻 | 需当期官方技术历史切片或具名可定日事件；融资/愿景不作技术证据。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 当时窗外，正式启动的原日期为 2026-03-10。 | 已检查 | 限公开可见目录，未见本窗技术原件。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 10-27 On-Policy Distillation 后到 2026；[News](https://thinkingmachines.ai/news/) 11-07 社区申请 → 12-12 Tinker GA。 | 已检查 | 11-07 组织项目在 W45，12-12 正式发布属后窗。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 10-27 Environments Program → 11-26 INTELLECT-3。 | 已检查 | 只签可见研究档。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 11-05 Petri Dish NCA → 11-17 融资 → 11-19 人物报道。 | 已检查 | 只签本窗夹在已核原发布日期之间。 |
| SRC-RECURSIVE | [原首页](https://www.recursive.com/) 重定向到官方域站点，当前发布窗口止于 2026。 | 已检查 | 限原公开可见菜单、发布及版权层。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 列出 12-01 启动、12-02、12-03 与随后发布。 | 已检查 | 当期若另有技术正文需原公开日，不能用后期回顾推定。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 现有 09-30 LoCoMo 与 11-18 EverMemModel / 11-24 EverMemReRank，间隔不等目录完备。 | 受阻 | 需当期带日发布原件或完整目标期目录，11-18/24 属后窗。 |
| SRC-METR | [Research](https://metr.org/research/) 10-14 MALT → 11-19 Codex-Max 评估；[Blog](https://metr.org/blog/) 10-28 评述 → 12-09 Safety Policies。 | 已检查 | 两原渠道分开，11-19 后窗，未重读安全材料细节。 |
| SRC-SAND-AI | [第 1 页](https://github.com/SandAI-org/MagiAttention/releases?page=1) 10 条、[第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 条，[v1.0.4](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.4) 10-13 → [v1.0.5](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.5) 11-19。 | 已检查 | MagiAttention 版本实际夹窗；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 公共列表无版本条目，不用项目当前状态授当时事件。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条，[v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16 → [v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13 → [v2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0) 01-22。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.9.0 10-15 → 2.9.1 11-12 → 2.10.0 01-22。 | 已检查 | 11-12 wheel / 11-13 GitHub；2.9.0→2.9.1 32 项 patch，#166925 编译边界和 #166181 collective 布局分开。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条，[core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.16.0rc0.dev104247 11-08 → 0.16.0rc0.dev116551 11-10 → 0.16.0rc0.dev127461 11-15 → 0.16.0rc0.dev103577 11-16；窗内 59 次初始制品。 | 已检查 | 窗内 PyPI 59 个 0.16.0rc0 dev 工件。未见本窗新稳定版本或具名差额，因此不据不同构建号建立家族。 |
| SRC-DEEPSPEED | [第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条、[第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) 11-06 → [v0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) 12-09。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.18.2 11-06 → 0.18.3 12-09。 | 已检查 | 0.18.2 在 W45；保持来源与 Ch41 已采用 delta，未把它作为本周新事件。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15 → [v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14 → [v0.7.0](https://github.com/verl-project/verl/releases/tag/v0.7.0) 01-05。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.6.0 10-16 → 0.6.1 11-14 → 0.7.0 01-05。 | 已检查 | 0.6.1 11-14 同日正式 release 与 wheel；tag 比较 129 patches。#4070、#4097 各走自身证据。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条，[v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03 → [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) 11-19。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.11.0 10-04 → 0.11.1 11-19。 | 已检查 | 夹窗版本、RC 和制品分别记，未看到本窗稳定版本，具名原 Daily 已采用事件沿原记录。 |
| SRC-SGLANG | [第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条，[v0.5.5](https://github.com/sgl-project/sglang/releases/tag/v0.5.5) 11-07 → [gateway-v0.2.3](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.3) 11-17。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.5 11-07 → 0.5.5.post1 11-11 → 0.5.5.post2 11-12 → 0.5.5.post3 11-17。 | 已检查 | 本窗 PyPI 两个 post，GitHub 正式 GA 在 11-07；精确差分 110/74 patches，原版本不重计。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21 → [v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13 → [v3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0) 01-22。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.5.0 10-14 → 3.5.1 11-12 → 3.6.0 01-21。 | 已检查 | 11-12 wheel/11-13 tag，5 patches，仅 #8045 给 GB300 对应 lowering 差分。 |
| SRC-FLASHINFER | [第 30 页](https://github.com/flashinfer-ai/flashinfer/releases?page=30) 10 条、[第 31 页](https://github.com/flashinfer-ai/flashinfer/releases?page=31) 10 条，[nightly-v0.5.2-20251108](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251108) 11-08 → [nightly-v0.5.2-20251109](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251109) 11-09 → [nightly-v0.5.2-20251110](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251110) 11-10 → [nightly-v0.5.2-20251111](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251111) 11-11 → [nightly-v0.5.2-20251112](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251112) 11-12 → [nightly-v0.5.2-20251113](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251113) 11-13 → [nightly-v0.5.2-20251114](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251114) 11-14 → [nightly-v0.5.2-20251115](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251115) 11-15 → [nightly-v0.5.2-20251116](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251116) 11-16。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.5.2 11-07 → 0.5.3 11-21。 | 已检查 | 本窗七个 nightly 同 v0.5.2 编号，正式 GA 在 W45。无独立已读版本事实表明本窗新增另一机制；仅签 tag和制品范围。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) 10-18 → [v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11 → [v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1) 12-24。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.7 10-22 → 2.28.9 11-18。 | 已检查 | 标签 11-11；CUDA12 同版 wheel 11-18 后窗。可见原文界定 CPU proxy 与 GIN coop 角色，非同类收益。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条，[v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) 10-14 → [v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) 11-25。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.57.1 10-14 → 4.57.2 11-25。 | 已检查 | 正式版和 wheel 的可见夹窗；按当前官方发布列表核，无本窗另据此触发的机制。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条，[v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03 → [v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) 03-07。 | 已检查 | 沿 W45 v0.16 引出的证书与容器投影，夹窗内无新公开版本记录。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条，[ray-2.51.1](https://github.com/ray-project/ray/releases/tag/ray-2.51.1) 11-01 → [ray-2.52.0](https://github.com/ray-project/ray/releases/tag/ray-2.52.0) 11-22。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.51.1 11-01 → 2.52.0 11-22。 | 已检查 | 只据公开 release 两侧和 PyPI，窗口内不以旧 tag 更新日期创建新候选。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15 → [2025-11-25](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25) 11-26。 | 已检查 | 11-15 RC，标签文档位置为 draft，11-25 GA 后窗。现行 draft 网页日期不回填。 |
| 表外：[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM/releases) | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条，[v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2) 11-07 → [v1.2.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc3) 11-21。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc2 11-07 → 1.2.0rc3 11-21。 | 已检查 | 以具名版本与夹窗边界判定；未采用无来源的机制。 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.6.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.1) 11-07 → [v0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0) 11-27。 | 已检查 | 以具名版本与夹窗边界判定；未采用无来源的机制。 |
| SRC-OPENREVIEW | 复用 [Daily](./_sources/DAILY_REUSE.md) 及 [论文差额](./_sources/PAPER_DELTA.md) 具名公开日期和原有停止。 | 受阻 | 已识别 ChallengeRequired、相关整份材料以及 Google FDruZlKWUb 保 Stop。不重试或替代访问。 |
| 表外：[JAX-Privacy](https://research.google/blog/differentially-private-machine-learning-at-scale-with-jax-privacy/) | 11-12 原文与原版本资料对照 [11-13 Daily](../../11/13/README.md)，其容器示例及原审阅角色已记录。 | 已检查 | 已有同期独立处置，不重复采用。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Stateful KV Cache Management for LLMs: Balancing Space, Time, Accuracy, and Positional Fidelity](https://arxiv.org/html/2511.04686v1) | 2025-11-10 | 接近训练上下文上限时把缓存尺寸和保留位置分开验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)，位置索引一致性与可见性。 |
| [Adaptive Testing for LLM Evaluation: A Psychometric Alternative to Static Benchmarks](https://arxiv.org/html/2511.04689v1) | 2025-11-10 | 按题目信息为当前模型选择试题并保存题库校准人口；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，难度刻度与 cohort-relative 分数。 |
| [Reasoning Up the Instruction Ladder for Controllable Language Models](https://arxiv.org/html/2511.04694v1) | 2025-11-10 | 分辨请求与上位约束一致及冲突时的服从行为；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)，Proposal 与 Primitive Effect Authority。 |
| [First is Not Really Better Than Last: Evaluating Layer Choice and Aggregation Strategies in Language Model Data Influence Estimation](https://arxiv.org/html/2511.04715v1) | 2025-11-10 | 比较逐层带符号梯度贡献与跨层聚合的取消失真；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，层级 attribution 须保留路径和总分。 |
| [Attention and Compression is all you need for Controllably Efficient Language Models](https://arxiv.org/html/2511.05313v1) | 2025-11-10 | 训练前缀分块压缩与当前块精细 attention，部署可调压缩率；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，Derived cache 的精细与压缩表示以及质量回退。 |
| [PreResQ-R1: Towards Fine-Grained Rank-and-Score Reinforcement Learning for Visual Quality Assessment via Preference-Response Disentangled Policy Optimization](https://arxiv.org/html/2511.05393v1) | 2025-11-10 | 把同一输入多响应的一致性与跨输入的偏好顺序分层优化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，比较人口、Baseline 与尺度各自进入目标。 |
| [SWE-Compass: Towards Unified Evaluation of Agentic Coding Abilities for Large Language Models](https://arxiv.org/html/2511.05459v1) | 2025-11-10 | 按代码任务类别选择判定器并分层比较错误与运行预算；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，构念、Reference artifact 和 workload 分层。 |
| [A Metamorphic Testing Perspective on Knowledge Distillation for Language Models of Code: Does the Student Deeply Mimic the Teacher?](https://arxiv.org/html/2511.05476v1) | 2025-11-10 | 代码模型蒸馏验收保留相同输入的 teacher/student 行为差异；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，测量路径、构念与对照身份。 |
| [On Flow Matching KL Divergence](https://arxiv.org/html/2511.05480v1) | 2025-11-10 | 沿连续流分开速度拟合误差和密度路径的 score 正则条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Diffusion / Flow Matching 的训练量到采样目标路径条件。 |
| [Visual Spatial Tuning](https://arxiv.org/html/2511.05491v1) | 2025-11-10 | 分阶段训练可观察空间关系，再独立验证动作接口迁移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，视觉状态到动作与实机证据分层。 |
| [Temporal Sparse Autoencoders: Leveraging the Sequential Nature of Language for Interpretability](https://arxiv.org/html/2511.05541v1) | 2025-11-11 | 对 SAE 特征增加慢变与局部信号分层并做时间一致性检验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，attribution 构念与可观测对照。 |
| [Lookahead Unmasking Elicits Accurate Decoding in Diffusion Language Models](https://arxiv.org/html/2511.05563v1) | 2025-11-11 | 用额外路径前瞻比较 diffusion 局部置信度与可持续的后续一致性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Constrained Decoding 对未来可完成性的证据与预算。 |
| [CoPRIS: Efficient and Stable Reinforcement Learning via Concurrency-Controlled Partial Rollout with Importance Sampling](https://arxiv.org/html/2511.05589v1) | 2025-11-11 | 把并发槽维持与换策略续生成的行为概率记录绑定；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，Partial Rollout 和 Cross-Policy Rollout 的概率坐标。 |
| [From Prompts to Power: Measuring the Energy Footprint of LLM Inference](https://arxiv.org/html/2511.05597v1) | 2025-11-11 | 按 prompt、生成和部署形态比较 GPU 能耗，同等目标下考虑 amortization；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)，Generation Energy 与成功目标分母。 |
| [Lite VLA: Efficient Vision-Language-Action Control on CPU-Bound Edge Robots](https://arxiv.org/html/2511.05642v1) | 2025-11-11 | 端侧量化、模型前向频率和 ROS 控制循环分别记账；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，Quantization、Placement 与 Frequency 的闭环预算。 |
| [NCCL 2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) | 2025-11-11 | 区分 CPU progress 的描述符链表回收与 CUDA GIN 单执行者交接；2 + 2 + 2 = 6 | 深入完成 | 仅报告：通信组与主机进度角色属于具名材料的实证范围，未改变长期机制。 |
| [SGLang 0.5.5.post1 / post2](https://pypi.org/project/sglang/0.5.5.post1/) | 2025-11-11 | 多模态缓存键改用请求切片，另核下一补丁增加的局部 capture 边界；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)，Cache Tree 的 Identity 与实际 embedding 生产范围。 |
| [Motif 2 12.7B technical report](https://arxiv.org/html/2511.07464v1) | 2025-11-12 | 由 owner 收齐完整梯度矩阵并执行 Newton–Schulz，再把 update 返回原分片；2 + 2 + 2 = 6 | 深入完成 | 仅报告：指定训练栈原型范围属于具名材料的实证范围，未改变长期机制。 |
| [Beyond Correctness: Confidence-Aware Reward Modeling for Enhancing Large Language Model Reasoning](https://arxiv.org/html/2511.07483v1) | 2025-11-12 | 在标签正确的输出中尝试区分稳定回答与猜测；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，优化 proxy 和校准需要保留种子与人口。 |
| [World Labs Marble GA](https://www.worldlabs.ai/blog/marble-world-model) | 2025-11-12 | 从可导航场景 beta 补到多输入、可编辑表示和不同导出载体；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，环境载体的显式重建和可执行假设。 |
| [GMTRouter: Personalized LLM Router over Multi-turn User Interactions](https://arxiv.org/html/2511.08590v1) | 2025-11-13 | 以人、模型、问题、答案四类节点隔离个人约束和群体路由先验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md)，学习路由限定候选和效用。 |
| [OKBench: Democratizing LLM Evaluation with Fully Automated, On-Demand, Open Knowledge Benchmarking](https://arxiv.org/html/2511.08598v1) | 2025-11-13 | 按新闻时点构建题目，把 oracle context 与检索到的候选分开评分；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Dynamic Benchmark 及共同 Live State。 |
| [Learn More, Forget Less: A Gradient-Aware Data Selection Approach for LLM](https://arxiv.org/html/2511.08620v1) | 2025-11-13 | 把目标训练梯度作为选取适配数据的条件并测遗忘侧；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，逐样本梯度与聚合观测坐标。 |
| [Time-to-Move: Training-Free Motion Controlled Video Generation via Dual-Clock Denoising](https://arxiv.org/html/2511.08633v1) | 2025-11-13 | 对显式运动区域和其余区域分别选择图生视频去噪起点；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，空间条件下对不同生成区域标识状态和约束。 |
| [PyTorch 2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) | 2025-11-13 | 若 trace 禁止分图，异常须先于 speculative restart 上抛；2 + 2 + 2 = 6 | 深入完成 | 仅报告：编译版本的契约回归属于具名材料的实证范围，未改变长期机制。 |
| [Triton 3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) | 2025-11-13 | 让 Tensor Memory wait 的 SM103 lowering 回到原显式 PTX；2 + 2 + 1 = 5 | 标准完成 | 仅报告：编译器版本与目标架构条件属于具名材料的实证范围，未改变长期机制。 |
| [SynthTools: A Framework for Scaling Synthetic Tools for Agent Development](https://arxiv.org/html/2511.09572v1) | 2025-11-14 | 把合成工具支持面、模拟响应和真实工具效果分开验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，Tool Result 与独立 Outcome Contract。 |
| [MMaDA-Parallel: Multimodal Large Diffusion Language Models for Thinking-Aware Editing and Generation](https://arxiv.org/html/2511.09611v1) | 2025-11-14 | 同一 mask predictor 中并行生成文本和视觉 token，奖励分支单独验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Masked Diffusion 的跨模态状态、调度和目标条件。 |
| [verl 0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) | 2025-11-14 | 分开当前/已采样 policy 和截断后 batch 权重归一的人口；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，比较人口、Baseline、尺度和 Cross-Policy Rollout。 |
| [MCP 2025-11-25 RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) | 2025-11-15 | 区分 task capability、可轮询远端状态、期限和最终结果；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md)，调用能力到委派远端任务。 |

## 4. 证据与知识整合

### [Stateful KV Cache Management for LLMs: Balancing Space, Time, Accuracy, and Positional Fidelity](https://arxiv.org/html/2511.04686v1)

§4.1–4.2、§5.1–5.4 对单一 Llama 3 8B 与脚本多轮任务比较上限、淘汰层和策略。AttentionTop 99% 保留仍出现重复或失真，较粗的连续保留在部分例子更稳。原比较同时改变留下的信息和位置形态，只能提示诊断；不能由它分离 RoPE 与内容丢失的因果贡献，也不能把 8192 当 GPU 容量或全部模型预算。

### [Adaptive Testing for LLM Evaluation: A Psychometric Alternative to Static Benchmarks](https://arxiv.org/html/2511.04689v1)

§3.2–3.4、§4.1–4.5、§5.2 先拟合题目区分度/难度/猜测率，再按估计能力选择信息高的题。HellaSwag 的 42 题版本对全题库估计为 0.154 MAE，单位是潜在能力得分。负区分度反映原校准群体的异常结构，不能由参数自动判标签有误；开放式题或换模型群须另校准，题库建设成本与单次施测分别算。

### [Reasoning Up the Instruction Ladder for Controllable Language Models](https://arxiv.org/html/2511.04694v1)

§3–6/Tables 1–3 以可校验约束混合一致和冲突样本，研究公开受控任务的层级服从；部分分布外结果改善，消融区分推理训练和冲突样本。采纳测试设计及防御证据。模型生成与授权执行属于不同控制点，原训练指标不能保证未测试配置、调用和副作用。

### [First is Not Really Better Than Last: Evaluating Layer Choice and Aggregation Strategies in Language Model Data Influence Estimation](https://arxiv.org/html/2511.04715v1)

§3.1–3.3/§5.1–5.4 Tables 1–3 在多种 LLM 和影响估计时比较层组、梯度抵销与排序聚合。Mistral 与较小模型的优选层不能直接迁移，秩聚合相对均值的改善依赖评估组合；过滤后胜率是代理结果，不能从梯度估算反推单个样本的真实因果份额。

### [Attention and Compression is all you need for Controllably Efficient Language Models](https://arxiv.org/html/2511.05313v1)

§2–2.1、§4/Tables 2–5、Fig.3 将历史压缩向量与当前块 token 置于一个 reader 路径，可按训练支持的块大小调整。论文报告 1.4–3.2 倍生成速度区间对应测量设置，真实检索任务和 RULER 另列，压缩粒度会损失细节。此收益包括不同上下文尺寸与 kernel 条件；不能套到通用 KV 重用或全服务。

### [PreResQ-R1: Towards Fine-Grained Rank-and-Score Reinforcement Learning for Visual Quality Assessment via Preference-Response Disentangled Policy Optimization](https://arxiv.org/html/2511.05393v1)

§3.3 的 response-based ranking reward 和 preference-based ranking-score reward 处理不同分组。§4.3–4.4 在视觉质量任务及指定数据集上对比分支。绝对分数和配对顺序都是人类知觉代理，相关/排序指标改善只支持该样本分布；域和主观人群变化仍需对照。

### [SWE-Compass: Towards Unified Evaluation of Agentic Coding Abilities for Large Language Models](https://arxiv.org/html/2511.05459v1)

§3.2–3.4 对八类任务、八类场景、十种语言分别给可运行验收；§4.2 Tables 2–4 的模型/工具编排和各场景难度相互依赖，失败抽样使用模型裁判。采用公开授权测试集的任务与判定器区分；分类结果不等于生产任务通过率，也不能从局部相关推因果。

### [A Metamorphic Testing Perspective on Knowledge Distillation for Language Models of Code: Does the Student Deeply Mimic the Teacher?](https://arxiv.org/html/2511.05476v1)

§4.1–4.3 逐例比较分类预测、概率分布、高置信保持及校准，发现聚合准确率相近也能掩盖差异。§5 的构念与任务边界限制结论于所用代码理解模型和蒸馏器；同意教师只测保真，标签与人工证据才支持正确性。采用防御性模型验证结果。

### [On Flow Matching KL Divergence](https://arxiv.org/html/2511.05480v1)

§3 Lemma 3.1/Theorem 3.1 需同一初始分布、真实路径下的平方速度拟合损失≤ε²、数据 score 及其导数有界和两个速度场正则；积分速度误差和 score 差得有方向的 KL(p₁∥q₁) 上界 A₁ε+A₂ε²。§5 为 toy 正/反样例，不能把小训练 loss 单独当作任意学习器、离散 sampler 或反向 KL 的保证。

### [Visual Spatial Tuning](https://arxiv.org/html/2511.05491v1)

§2–3 区分空间感知、推理和视觉动作微调；§4.3/Table 5 的通用视频对照未给同样增益，§4.4 的动作验证另设任务。资源中部分标签用深度模型、归纳参考图合成；视觉推理分数无法代替动作坐标校准、闭环时延或实机验证。

### [Temporal Sparse Autoencoders: Leveraging the Sequential Nature of Language for Interpretability](https://arxiv.org/html/2511.05541v1)

§3.1–3.2 明确高低层潜变量及模型激活可逆映射是生成假设；§4.2–4.4、§4.6 用探针、稀疏/重构和时间一致性分别比较。语义探针和聚类不识别唯一的内部因果特征，慢变结构也会吸收稳定题型与数据来源差异。

### [Lookahead Unmasking Elicits Accurate Decoding in Diffusion Language Models](https://arxiv.org/html/2511.05563v1)

§3.1–3.3/Fig.2 用短程多路径与不确定度排序，§4.2–4.4 比较路径/前瞻预算；平均负熵在该评测中好于最大概率，仍可偏好错误路径。局部错误部分由裁判标注；在 LLaDA 等指定基座及工作量下解释结果，保留同算力、模式坍缩和解码速度检查。

### [CoPRIS: Efficient and Stable Reinforcement Learning via Concurrency-Controlled Partial Rollout with Importance Sampling](https://arxiv.org/html/2511.05589v1)

§3.2、§4/Fig.2、§5.2–5.4 正文将暂未完结的轨迹延续到下一阶段，保持发射并发，拼接各段实际采样 log prob 供 IS。伪 on-policy 对照用当前策略概率替代已发概率；分布修正、额外状态和并发吞吐分别测。消融限该模型和环境；高权重方差、版本混合和恢复边界仍需验证。

### [From Prompts to Power: Measuring the Energy Footprint of LLM Inference](https://arxiv.org/html/2511.05597v1)

§III–V/Figs.1–3、10 比较输入/输出长度、批量与 GPU 用量，用 155 模型、21 GPU 配置形成经验模型并尝试留出模型验证。仅 GPU，云 VM 未计全部系统部件，低批或小模型与大模型多 GPU 的能耗排序会逆转；不能从 tokens 单独推机房用电或普适节能。

### [Lite VLA: Efficient Vision-Language-Action Control on CPU-Bound Edge Robots](https://arxiv.org/html/2511.05642v1)

§3、§4.2–4.4、§5 的 Raspberry Pi 原型将 NF4 主干与 FP32 动作 head 配合，片上温度与内存带宽仍限制频率和精细输出。ROS 接口频率不同于新视觉动作生成的频率；短任务展示不能证明一般响应、动态场景可靠或物理安全。

### [NCCL 2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1)

v2.28.7-1→v2.28.9-1 三条 patch，proxy 用 acquire exchange 取空闲链、release compare-exchange 发布已处理链，GIN 的 put/putValue/signal 在 cooperative sync 后让 thread 0 用单线程 coop 类型调用。发布说明称前者缓解规模化 hang；弱 CAS 同 expected 的偶发退出风险只能由静态代码提出，实际活性和 CPU 支持仍需独立验证。CUDA12 的 2.28.9 wheel 落在 W47。

### [SGLang 0.5.5.post1 / post2](https://pypi.org/project/sglang/0.5.5.post1/)

PyPI post1 11-11、[post2](https://pypi.org/project/sglang/0.5.5.post2/) 11-12；沿 11-07 base 0.5.5，两个具名差分 110/74 patch。post1 内 #10775 建静态 embedding cache，#12984 把整批哈希改成有序请求切片，命中值和生产输入一致；断言覆盖不能外推跨模型/处理器或生产保密。post2 patch 09/74 增 AWQ/GPTQ piecewise CUDA graph，另有 #12817 生效设备索引，不合并归咎于缓存。只演进 Ch51 键的生产范围，异常时按请求重算；未执行 GPU。

### [Motif 2 12.7B technical report](https://arxiv.org/html/2511.07464v1)

§4.2/Table 3 的 H200 BF16 融合是独立测量。§4.3/Algorithm 1 把完整梯度矩阵按 rank 分工，收集与回送都是 all-to-all，混合切分和流水是相对已公开 Essential 路线的实现差额。矩阵 packing 不均、跨两次通信的拓扑与内存峰值需两侧对照；不外推混合并行速度，具体报告范围内关闭。

### [Beyond Correctness: Confidence-Aware Reward Modeling for Enhancing Large Language Model Reasoning](https://arxiv.org/html/2511.07483v1)

§3.2–3.3 先分正确性和多次采样答案一致性两个二元标签，仅用正确且高一致性作正样本，对照三类负样本；§4.2–4.5 分开 Best-of-N、JudgeBench 与在线 RL。可帮助分析低置信正确，但信心代理和真值各有噪声；跨难度、拒答、语言效应及 RL 收敛不能由原约束的分数推出。

### [World Labs Marble GA](https://www.worldlabs.ai/blog/marble-world-model)

11-12 原文的输入、编辑、Chisel 实验布局和导出条目逐项对照 09-16 beta。图像、视频、布局可作为条件，用户可局部改写、扩张、组合。Gaussian splat、碰撞代理 mesh、视觉 textured mesh、视频对应不同消费端；新版交付证据支持场景操作面，官网演示没有碰撞精度、持续动力学或物理约束验证。11-10 宣言只用于区分愿景，未采用为性能证据。

### [GMTRouter: Personalized LLM Router over Multi-turn User Interactions](https://arxiv.org/html/2511.08590v1)

§3.1–3.3 把已观察互动编码为异构图，通过归纳消息聚合做评分；§4.1/§5.1/Appendix B 的真实 Arena 切片选 11 个最活跃用户和 16 模型，其他题集构造模拟用户效用。先验可作为局部比较，不能在新用户低交互、模型可用性漂移时当真实偏好或任务成功。

### [OKBench: Democratizing LLM Evaluation with Fully Automated, On-Demand, Open Knowledge Benchmarking](https://arxiv.org/html/2511.08598v1)

§3.1–3.4 Tables 2–4 对带日新闻、筛题和人工验证给独立计数；§5.1–5.3 区分无上下文、oracle 和真实检索。命中文档、文档足够支持和回答正确是三件事，闭卷差距及带上下文改善不证明真实世界时序一致或每条新闻独立真值。

### [Learn More, Forget Less: A Gradient-Aware Data Selection Approach for LLM](https://arxiv.org/html/2511.08620v1)

§4.1–4.2、§5.5–5.6 比较按梯度选择样本与随机及对照，对目标域和原有能力同时报告。实验主模型 1.8B–14B，原领域数据具有特定结构，选择成本与全训练 budget 不合并；相关梯度强度不足以证明跨数据族最优。

### [Time-to-Move: Training-Free Motion Controlled Video Generation via Dual-Clock Denoising](https://arxiv.org/html/2511.08633v1)

§3.1–3.3/Figs.2–3 以输入帧、运动信号及掩码拆两个 noise clocks；低噪过约束和高噪运动失真构成对照。§4/Table1 的对象与镜头运动分别评估；两时钟需按基座调节，掩码不准时可能编入错误边界，生成一致性不证明可执行动力学。

### [PyTorch 2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1)

PyPI 首 wheel 11-12，GitHub 发布 11-13。v2.9.0→v2.9.1 的 #166925（上游 #166586）在 one_graph、强制错误或 resume prologue 时及时抛 Unsupported，单测三次 trace 动作后见显式 break，frame_count=0。这里的 speculative checkpoint 是编译状态，反向正确性应另测。#166181 单独对相等尺寸 NCCL gather 输入连续化；原 strided reduce-scatter 测试被撤回，此 diff 不支持所有 layout/backend。Triton pin 另按 Triton 计算。

### [Triton 3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1)

v3.5.0→v3.5.1 五个 patch，#8045 在 NVIDIA lowering 把 tcgen05 wait 的 load/store 改回 inline assembler，FileCheck 检查生成指令，发布说明将回归限定到 GB300/SM103。PyPI 首制品 11-12、GitHub 发布 11-13，PyTorch 2.9.1 pin 支持配对版本事实，不证明其它 GPU 已修或已跑。AOT、JIT 的入口无需由 lowering 单独推导。

### [SynthTools: A Framework for Scaling Synthetic Tools for Agent Development](https://arxiv.org/html/2511.09572v1)

§3–6/Tables 2–4 区分规格生成、对照实工具返回的有限样本、人工审阅和模型裁判。模拟器能用作隔离的验收或训练环境，返回合理不证明外部实际执行；未涵盖真实服务的权限、故障、重复调用或事务副作用，不能继承部署信任。

### [MMaDA-Parallel: Multimodal Large Diffusion Language Models for Thinking-Aware Editing and Generation](https://arxiv.org/html/2511.09611v1)

§3.1/Table 1 看到先生成推理文本在部分合成任务反退。§3.2–3.3/Figs.3–4 以离散交错序列、双向 attention 和共享掩码预测替代固定先后顺序，ParaRL 分两侧观察。§4/Appendix J 保留基座语料和小样本编辑/生成约束；不是五月基座 MMaDA 复发，也不证明推理普遍有益。

### [verl 0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1)

0.6.0→0.6.1/tag 的 #4070 及后续重构路径将实际 rollout logprob 绑定 typed correction；只在配置开启、均值>1e-8 时归一（默认关）。Token 把有效 token 槽合并取均值；Sequence 先按 mask 在行内汇出每轨迹水平，再按全部序列行平均。与 decoupled 的当前/缓存旧基线分开，缺输入与全 padding 需单验，截断后的再缩放不是无偏保证。#4097 更新 finalize callback 注册，未拿不同 backend 等价作证。

### [MCP 2025-11-25 RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)

GitHub 11-15 发布的 RC tagged draft tasks/changelog 加入 experimental Task，文档日期字段 11-25 是拟定协议版本。接收方可覆写 TTL，过期移除任务及结果；可选通知不能代替轮询。tasks/result 终态返回原请求结果或可解释的错误，input_required 是有待补材料的状态。采用协议事实及带副作用工具的可靠性边界；正式 11-25 版归 W48，不能从状态机推远端 exactly-once。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。指定原件到达后才定点重开。

- 七个 Daily 有实际独立窗。[11-10～14 原始日榜及旧稿对账](./_sources/PAPER_DELTA.md)恢复旧跨日队列的部分 v1 公告；11-15 捕获仍返回 11-14 组，11-17 官网 New 的 17 项交 W47。表外先行会议与正式稿关系按具体材料处置，不能用该 arXiv 公告推出更早渠道的首次公开时间。
- 仍有跨日、未明确版本和原匿名稿公开关系的终态保留，见[论文差额及实际停点](./_sources/PAPER_DELTA.md#本窗隔离与重开条件)。需原同身份带日全文、出版方的原日榜或独立可读的正式公开记录；仅重开所对应材料。原 Daily 独立关闭的候选不重开。
- [来源矩阵](./_sources/DAILY_REUSE.md)给出 OpenAI、Google、Meta、Qwen、Z.ai、MiMo、MiniMax 的具体日期、入口和停止。现有具名事件不能代历史 Publication/Research 目录完整性。Ai2 Papers、Physical Intelligence 429、Reflection 历史技术页及 EverMind 历史目录另见[机构回执](./_sources/WEEKLY_ORG.md)。需带日历史切片或具名原文；这部分不能支撑无遗漏。工程来源停止与工件区分保留在[工程回执](./_sources/WEEKLY_PROJECTS.md)。
- 腾讯混元沿[全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)。已识别 ChallengeRequired 的材料、Google OpenReview `FDruZlKWUb` 与用户另指名的 2511.08399、2511.08409 同样停止。只保身份和定位，需用户明确恢复且原件重新可用才重开。未用相关材料支持本窗判断。

## 6. 复核

复核者：`/root`，独立于报告及 Ch51 作者 `/root/week_acceptance`。
结论：通过

`/root` 独立校准了首批工程、机构与论文的准入、证据边界、同族处理和防御性范围；审阅后由作者逐行补齐原件及 Books 判断。该审阅者直接读了 SGLang 原 #12984 和 Ch51 相邻内容，写前通过。写后独立复读实际 Ch51 差分，原清理与回收段保留，新段只增有序请求切片核验，索引对象 `2a99dc9b70bbd491040640db87afbc5a8952b333` 保持。未运行模型或 GPU。


核本周 665 个复用键、七个实际自然日、恢复的五份日榜与相邻捕获、全部 30 项的源、证据和具体 Books 处置。逐项区分窗内软件差分、旧稿、同族后续版本和窗口外重开。复读 PyTorch tracing 的回退前置条件、Triton 实际 lowering、NCCL CPU 链表的原子操作、verl token/轨迹的分母和 MCP RC 的 tagged 正本。按重复、窗口角色、理论反证、行业产品、日期未闭和安全来源抽检，包括 JAX-Privacy、Marble beta／GA、CoPRIS、Flow Matching KL、11-17 New 与既有 Stop；不把主题局部的限域抽检当宽名单无遗漏或运行合格的证明。V3、42 项窗口测试、214 个相对链接和工作区／索引差异检查通过。
