# Weekly Research — 2025-W50

**规范：** V3
**窗口：** 2025-12-07 ～ 2025-12-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:05:34+08:00

## 1. 结论

优化器状态的精度与执行计算精度各自决定，视频指点和跟踪也需要明确时间与对象身份。Ch41 补具体 ZeRO 的 BF16 master、optimizer 和 offload 条件，Ch23 补空间池化后保持时标与训练轨迹 ID 的输入/输出边界。网关、推理核心和 RC 进一步给出独立发布角色与参数资格。

七份已独立验收的 Daily 复用 631 原表行，对应 631 个去重身份键。周内新增及重要修订共 32 家族完成作者审阅，9 标准、23 深入，7 家族为已知材料的重要修订。两处书稿各有独立复核记录；整周独立复核正在进行。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 已检查 | 仅签原 Daily 可见范围。 |
| SRC-ANTHROPIC | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 已检查 | 仅签原 Daily 可见范围。 |
| SRC-GOOGLE-AI | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-META-AI | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-QWEN | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-DEEPSEEK | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-MOONSHOT | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 已检查 | 仅签原 Daily 可见范围。 |
| SRC-TENCENT-HUNYUAN | 用户明确整个来源停止，只引用旧记录的处置。 | 受阻 | 停止后未对该来源新请求，仅用户明确解除后可定点重开。 |
| SRC-ZAI | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 已检查 | 仅签原 Daily 可见范围。 |
| SRC-BAIDU-ERNIE | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 已检查 | 仅签原 Daily 可见范围。 |
| SRC-XIAOMI-MIMO | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-MINIMAX | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 | 受阻 | 未恢复的历史片段和资格争议各按原 §5。 |
| SRC-ARXIV | [七份 Daily 来源原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)，已具名变化按同一原始入口收窄。 [82 个已知条目精确位置](./_sources/PAPER_DELTA.md)，开启 12-08/09 替代快照，W49 交接 3 个。 | 受阻 | 源公告与跨平台首发资格不同；不把旧早稿/撤回/挑战当作已审。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 12-02 Mistral3 → [12-09 Devstral2 与 Vibe](https://mistral.ai/news/devstral-2-vibe-cli/) → 12-17 OCR3；本次读两个模型卡及初包。 | 已检查 | 只采用型号、部署和受限接口，解开模型与执行权限。 |
| SRC-AI2 | [Research o=45](https://allenai.org/research?o=45) 从 11-20 Olmo3 到 12-11 Molmo2、12-12 NeuroDiscoveryBench、12-15 Bolmo。 | 受阻 | 正式 [Papers](https://allenai.org/papers) 缺实时历史片。Molmo2 具名原文/数据可用；神经科学应用关闭，Bolmo 后周。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) FLUX.2 11-25 → 2026-03-03 官方研究邻接；另核 [Blog](https://bfl.ai/blog) 未恢复本段。 | 受阻 | 仅确知窗前 FLUX.2，需带日 Blog 或历史研究片。 |
| SRC-PHYSICAL-INTELLIGENCE | [官方 Blog](https://www.pi.website/blog) 同入口 curl 429，无本窗等价原始历史片。 | 受阻 | 只待可读带日原发布或归档，不推当周零研究。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 可见 11-12 Marble → 2026-03-03 相邻研究。 | 已检查 | Marble 有效技术角色已在 11 月；只签公开可见区间。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 → 2026-07-26 公开邻接。 | 已检查 | 当前留存研究公开范围。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 和 [News](https://reflection.ai/news) 缺跨当周的 2025 片。 | 受阻 | 需有时间和机制的原 dated 发布或当期目录。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 具名启动 2026-03-10，目标周早于当前公开项目。 | 不适用 | 不把后发世界模型机制迁到当窗。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 10-27 → 后期；[News](https://thinkingmachines.ai/news/) 11-07 → [12-12 Tinker GA](https://thinkingmachines.ai/news/tinker-general-availability/)。 | 已检查 | 区分服务公开、可指定的 sampler weights 及后端版能力。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 11-26 INTELLECT-3 → 2026-01-01 RLM。 | 已检查 | 两个边界直接跨当周，已知 INTELLECT-3 不重新评分。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 11-17/19 公司与招聘内容 → 12-23 ShinkaEvolve；[GitHub](https://github.com/SakanaAI) 具名交接无本窗独立技术稿。 | 已检查 | 仅官方可见夹窗。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 当前显示可核公开年代均后于本窗。 | 不适用 | 实际 2026 来源，不能回填。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 可见 12-01 启动、12-02 LoRA RL、12-03 memory → 12-21 world-model。 | 已检查 | 首三项前窗，后项交 W52。 |
| SRC-SAND-AI | [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 1.0.5 Nov19 → 1.1.0 次年 02-28，[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 暂无可见新标签。 | 已检查 | 版本止记录页及其邻边。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 11-18/24/26 旧卡 → 后期内容，未找到 12-07～13 的可靠覆盖。 | 受阻 | 待当期原目录跨度或具名 dated 内容，避免支出于外壳。 |
| SRC-METR | [Updates](https://metr.org/blog/) 12-09 Common Elements 政策综述；[Research](https://metr.org/research/) 11-19 Codex-Max → 后期已见。 | 已检查 | 12-09 仅文档更新、比较与范围，不授实测独立保证。 |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。[v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13 → [v2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0) 01-22。 [首包索引](https://pypi.org/pypi/torch/json) 2.9.1 11-12 → 2.10.0 01-22。 | 已检查 | 版本与首包止可见前后界，本窗无正式新项。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。[core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18。 [首包索引](https://pypi.org/pypi/megatron-core/json) 0.16.0rc0.dev124680 12-05 → 0.15.0 12-18。 | 已检查 | 目标窗无正式 tag 或新 PyPI 版本。 |
| SRC-DEEPSPEED | [2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条、[3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。[v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) 11-06 → [v0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) 12-09 → [v0.18.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.4) 01-08。 [首包索引](https://pypi.org/pypi/deepspeed/json) 0.18.2 11-06 → 0.18.3 12-09 → 0.18.4 01-08。 | 已检查 | 12-09 0.18.3 同日发行和首包，22 差分，见正本。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。[v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14 → [v0.7.0](https://github.com/verl-project/verl/releases/tag/v0.7.0) 01-05。 [首包索引](https://pypi.org/pypi/verl/json) 0.6.1 11-14 → 0.7.0 01-05。 | 已检查 | 包与 GH 止日期邻接，本窗无新增 release。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。[v0.12.0](https://github.com/vllm-project/vllm/releases/tag/v0.12.0) 12-03 → [v0.13.0](https://github.com/vllm-project/vllm/releases/tag/v0.13.0) 12-19。 [首包索引](https://pypi.org/pypi/vllm/json) 0.12.0 12-03 → 0.13.0 12-19。 | 已检查 | 12-03 v0.12.0 前窗，12-19 v0.13.0 后窗；实际日期 RFC 一页 4，正本采用两个具体差额。 |
| SRC-SGLANG | [3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条。[v0.5.6](https://github.com/sgl-project/sglang/releases/tag/v0.5.6) 12-03 → [gateway-v0.2.4](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.4) 12-10 → [gateway-v0.3.0](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.3.0) 12-25。 [首包索引](https://pypi.org/pypi/sglang/json) 0.5.6 12-03 → 0.5.6.post1 12-09 → 0.5.6.post2 12-12 → 0.5.7 01-01。 | 已检查 | 0.5.6 两个 post 包与独立网关 0.2.4 生命周期，分 core 与网关路径。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。[v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13 → [v3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0) 01-22。 [首包索引](https://pypi.org/pypi/triton/json) 3.5.1 11-12 → 3.6.0 01-21。 | 已检查 | 正式包与源发布两邻界，当前无独立发行。 |
| SRC-FLASHINFER | [27 页](https://github.com/flashinfer-ai/flashinfer/releases?page=27) 10 条、[28 页](https://github.com/flashinfer-ai/flashinfer/releases?page=28) 10 条。[nightly-v0.5.2-20251206](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251206) 12-06 → [nightly-v0.5.2-20251207](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251207) 12-07 → [nightly-v0.5.2-20251208](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251208) 12-08 → [nightly-v0.5.2-20251209](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251209) 12-09 → [nightly-v0.5.2-20251210](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251210) 12-10 → [nightly-v0.5.2-20251211](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251211) 12-11 → [nightly-v0.5.3-20251212](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251212) 12-12 → [nightly-v0.5.3-20251213](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251213) 12-13 → [nightly-v0.5.3-20251214](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251214) 12-14。 [首包索引](https://pypi.org/pypi/flashinfer-python/json) 0.5.3 11-21 → 0.6.0rc1 12-18。 | 已检查 | 七个 nightly，12-06→13 真实 18 差分。区别 0.5.2/0.5.3 标签前缀与正式发行。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。[v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11 → [v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1) 12-24。 [首包索引](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.9 11-18 → 2.29.2 01-07。 | 已检查 | 稳定 tag、CUDA12 包两边界间无当窗。 |
| SRC-HF-TRANSFORMERS | [6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条。[v5.0.0rc0](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc0) 12-02 → [v5.0.0rc2](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc2) 01-08。 [首包索引](https://pypi.org/pypi/transformers/json) 5.0.0rc0 12-02 → 5.0.0rc1 12-12 → 5.0.0rc2 01-08。 | 已检查 | 5.0.0rc1 首包 12-12 BJT，2026-01-08 release notes 仅后证。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。[v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03 → [v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) 03-07。 | 已检查 | 前后发行边界内未见当周新版本。 |
| SRC-RAY | [2 页](https://github.com/ray-project/ray/releases?page=2) 10 条。[ray-2.51.2](https://github.com/ray-project/ray/releases/tag/ray-2.51.2) 11-29 → [ray-2.53.0](https://github.com/ray-project/ray/releases/tag/ray-2.53.0) 12-20。 [首包索引](https://pypi.org/pypi/ray/json) 2.51.2 11-29 → 2.53.0 12-21。 | 已检查 | 前后版本/首包日期交接，本窗无新正式发行。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。[2025-11-25](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25) 11-26 → [2026-07-28-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28-RC) 05-29。 | 已检查 | 11-25 规范已由 W48 独立；定点检查本周窄政策提交。 |
| SRC-TENSORRT-LLM | [5 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=5) 10 条。[v1.2.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc5) 12-01 → [v1.1.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0) 12-19。 [首包索引](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc4 11-25 → 1.2.0rc5 12-10 → 1.1.0 12-19。 | 已检查 | rc5 GH 12-01 前窗；首 PyPI 12-10 证明新分发渠道，同代码差分不重评。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [6 页](https://github.com/ai-dynamo/dynamo/releases?page=6) 10 条。[v0.7.0.post1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0.post1) 12-06 → [v0.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.1) 12-16。 | 已检查 | 由具体 disagg 版本交接触发；本窗前一 0.7.0.post1 12-06，后续发行在窗外。 |
| SRC-OPENREVIEW | 见 [PAPER_DELTA](./_sources/PAPER_DELTA.md) 日期修复和具体早稿关系；旧挑战记录按目标材料复用。 | 受阻 | 保有明确早稿信号的论坛/历史 reader 日期，指定挑战停止且不绕过。 |
| SRC-DEEPEP | 沿 SGLang #9660 等的通信依赖检查 [上游项目](https://github.com/deepseek-ai/DeepEP)。 | 已检查 | 只沿调用方式与配置，未作独立发布闭口。 |
| 补检：[原始 arXiv 日公告](https://archive.org/wayback/available) | [日期复原与原 New/Cross/Replacement](./_sources/PAPER_DELTA.md)。 | 已检查 | 只对已有具名差额，宽表不转成新候选队列。 |
| SRC-MLCOMMONS | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-STANFORD-CRFM | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-LM-EVAL-HARNESS | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-MLSYS | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-USENIX | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-JAX | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-LLAMA-CPP | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-TORCHTITAN | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-KUBEFLOW | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-LLM-D | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-GATEWAY-INFERENCE | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-KUEUE | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-DEEPGEMM | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |
| SRC-A2A | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未见独立具名增量。 |

[机构定点](./_sources/WEEKLY_ORG.md) · [工程版本](./_sources/WEEKLY_PROJECTS.md) · [Daily 复用](./_sources/DAILY_REUSE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AREA3D](https://arxiv.org/html/2512.05131v1) | 2025-12-08 | 用可回读 3D 重建置信和语义观测建议决定采集下一视角。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。可消费观测、潜在轨迹和真实世界转移分别核证。 |
| [InvarDiff](https://arxiv.org/html/2512.05134v1) | 2025-12-08 | 把空间尺寸变化下的相对特征不变性用在确定性扩散缓存，并逐阶段校准复用。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样、复用、输出质量及预算随输入和目标条件分别验收。 |
| [ChromouVQA](https://arxiv.org/html/2512.05137v1) | 2025-12-08 | 把视觉推理失败分出颜色混淆和一般答题能力，在控制的前背景对照中量度。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。测量主体、评价人口、任务协议与通过条件各有可追溯身份。 |
| [Semore](https://arxiv.org/html/2512.05172v1) | 2025-12-08 | 从观察中提取与动作相关的语义运动状态，使低层策略消费有约束的中间表示。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。动作条件、观察到的状态与底层控制的安全边界分别查。 |
| [Video Models Start to Solve Visual Tasks](https://arxiv.org/html/2512.05969v1) | 2025-12-09 | 把视觉结构题先交给视频生成器，再分别观察可见答案和轨迹能否被人工或模型读出。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。测量主体、评价人口、任务协议与通过条件各有可追溯身份。 |
| [Adaptive Dataset Quantization](https://arxiv.org/html/2512.05987v1) | 2025-12-09 | 以样本内特征精度分配减少传输和存储，而不是通过移除样本改变训练覆盖。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。原样本人口、表示变换、选择预算和下游训练分开追踪。 |
| [VG3T](https://arxiv.org/html/2512.05988v1) | 2025-12-09 | 用显式几何特征引导多视图融合，得到稀疏 3D Gaussian 表示并聚合为体素语义占据。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。可消费观测、潜在轨迹和真实世界转移分别核证。 |
| [EmoDiffTalk](https://arxiv.org/html/2512.05991v1) | 2025-12-09 | 将可编辑表情信号和人物几何身份分开，指定中间可控制表情条件。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样、复用、输出质量及预算随输入和目标条件分别验收。 |
| [DreamFoley](https://arxiv.org/html/2512.06022v1) | 2025-12-09 | 由同一视听生成器消费时间对齐的视频条件，在数据端区分视觉事件和声音来源证据。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。分开表征的可见输入、时空编址、跨模态对齐和下游的评价。 |
| [EgoEdit](https://arxiv.org/html/2512.06065v1) | 2025-12-09 | 把第一人称视频的按指令编辑直接约束为 streaming，并量度数据与时序取舍。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样、复用、输出质量及预算随输入和目标条件分别验收。 |
| [Going All-In on LLM Accuracy](https://arxiv.org/pdf/2512.05998v1) | 2025-12-09 | 要求给每个预测声明模拟风险预算，可以看到模型暴露的置信排序和端内算术违例。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：仅有虚拟预算、网页客户端与小规模任务内的校准现象。 |
| [Devstral 2 与 Mistral Vibe CLI](https://mistral.ai/news/devstral-2-vibe-cli/) | 2025-12-09 | 开放模型权重与操作代理各有可交付物及执行权限。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)。模型工件、安全入口、工具授权及运行日志归各自组件。 |
| [DeepSpeed 0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) | 2025-12-09 | 从既有分片/计算 dtype 区分中再暴露 master 与 optimizer 持久状态的显式选择。 重要修订，不重复评分。 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略)。新增算子、collective、master/optimizer 精度身份与实际运行资格。 |
| [SGLang 0.5.6.post1 和 post2](https://pypi.org/project/sglang/0.5.6.post1/) | 2025-12-09 | 复用 SSM 状态需要真实模型资格和不同资源预算，解耦 decode offload 也需同样检查所选 backend。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)。配置支持、缓存状态类别和运行调度需各自验证。 |
| [SGLang Model Gateway 0.2.4](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.4) | 2025-12-10 | 候选 worker 的 cache 命中与负载是不同信号，传输路径和扩展的上下文/资源限制也须独立检查。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md)。路由准入、目标信号、授权与可见性分别由网关和运行时提供。 |
| [vLLM Multi-Process Benchmark RFC](https://github.com/vllm-project/vllm/issues/30383) | 2025-12-10 | 揭示同一人工固定的流式服务会被压测客户端的事件循环和并发上限误测。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-client-也是-measurement-instrument)。本章已分开负载发生器与服务端饱和、队列和实际延迟。 |
| [vLLM QeRL 在线量化与权重重载 RFC](https://github.com/vllm-project/vllm/issues/30359) | 2025-12-10 | 低精度 rollout 重载应分别保 checkpoint、模型态和内核格式，并量度中间缓冲的存活。 重要修订，不重复评分。 | 深入完成 | 仅报告：初期运行提案与旧 QeRL 方法分开，缺确证切换和峰值，当前不改书。 |
| [LUMOS](https://arxiv.org/html/2512.08957v1) | 2025-12-11 | 把用户事件的观察与监督窗口分开，明确同一预训练序列面向哪些任务消费。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。原样本人口、表示变换、选择预算和下游训练分开追踪。 |
| [PS-LoRA](https://arxiv.org/html/2512.08960v1) | 2025-12-11 | 连续适配可把历史敏感方向和本任务更新投影分开，减少直接干扰。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)。适配子空间、连续任务干扰和独立旧任务验证已由本章讨论。 |
| [CluCERT](https://arxiv.org/html/2512.08967v1) | 2025-12-11 | 文本稳健性证书必须绑定随机平滑的输入域和选用语义去噪，而不能拿普通准确率替代。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。受威胁条件、报告中可见信号和真正授权在独立边界验收。 |
| [VECTOR / MECoT](https://arxiv.org/html/2512.08979v1) | 2025-12-11 | 视频先验常可蒙对顺序，时间评价需把看见多个事件及正反顺序区分。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。测量主体、评价人口、任务协议与通过条件各有可追溯身份。 |
| [Multi-Image Vision Agents](https://arxiv.org/html/2512.08980v1) | 2025-12-11 | 多图复查的工具输出须绑定图片身份和任务轨迹，才能在训练里可靠消费。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。调用资格、工具结果、状态更新与最终验收沿执行链逐一绑定。 |
| [Verifier-Threshold for Image Scaling](https://arxiv.org/html/2512.08985v1) | 2025-12-11 | 在当前去噪步要求越过更严格的奖励提升阈值或达到单步上限才推进，把固定 NFE 的部分预算从尾段挪给早段候选试探。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样、复用、输出质量及预算随输入和目标条件分别验收。 |
| [Deterministic World Models for Verification](https://arxiv.org/html/2512.08991v1) | 2025-12-11 | 把真实闭环的可达集证明与视觉状态 surrogate 的有限校准拆开。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。可消费观测、潜在轨迹和真实世界转移分别核证。 |
| [LUVC](https://arxiv.org/html/2512.09010v1) | 2025-12-11 | 视觉 token 可通过谱信息和空间合并压缩，而质量/成本仍分模型及输入长度验收。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。分开表征的可见输入、时空编址、跨模态对齐和下游的评价。 |
| [Luxical](https://arxiv.org/html/2512.09015v1) | 2025-12-11 | 把稀疏词项与 dense embedding 的代价分开，通过低算力投影支撑数据筛选。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。原样本人口、表示变换、选择预算和下游训练分开追踪。 |
| [ORCA](https://arxiv.org/html/2512.09066v1) | 2025-12-11 | 开式音频答案的多合理解释不宜强制二值，可保不确定或部分正确等级。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。测量主体、评价人口、任务协议与通过条件各有可追溯身份。 |
| [Molmo 2](https://allenai.org/blog/molmo2) | 2025-12-11 | 把图片的空间指点扩成受采样时间线约束的指点、计数和跨帧身份。 2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#轨迹参考系与空间问答的读口)。把帧内点、时标和跨帧对象 ID 绑定到训练监督及实际输入观测。 |
| [BAMBO](https://arxiv.org/html/2512.09972v1) | 2025-12-12 | 合并工作点可按 block 搜索候选，并在相同预算里看可选 Pareto 点而不自动选一张表第一。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。目标与优化或参数组合在独立试验预算下核。 |
| [Tinker GA sampler-weight 路径](https://thinkingmachines.ai/news/tinker-general-availability/) | 2025-12-12 | 同一个训练工作流可用显式权重版本把采样结果绑定到特定中间快照。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md)。保存、版本标识与实际可读取的模型状态各自验证。 |
| [Transformers 5.0.0rc1](https://pypi.org/project/transformers/5.0.0rc1/) | 2025-12-12 | 加载 dtype、转换/卸载状态和保存 part 大小在 RC 中改变预期，部署前需分别验收。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md)。保存、版本标识与实际可读取的模型状态各自验证。 |
| [FlashInfer nightly 12-07 至 12-13](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251213) | 2025-12-13 | 旋转量化的新支持也必须按 head shape 和原 plan 分支逐项验证。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)。内核的合法输入、layout 和量化路径不能由一般 Attention 规格代签。 |

## 4. 证据与知识整合

下文只使用所列精确原件与实验口径。Daily 已核材料留原选题、Books 与独立复核。

### [AREA3D](https://arxiv.org/html/2512.05131v1)

[2025-12-08 New #5](https://web.archive.org/web/20251208023234id_/https://arxiv.org/list/cs/new#item5)。§§3.2–3.4 把 feed-forward 3D 局部置信地图转成可读语义候选，VLM 在候选和已见历史中给高层目标，随后由实际视角/路径获取反馈。T1/消融只覆盖其场景与预算，空间完整性、诚实置信和可达轨迹需独立验证。

### [InvarDiff](https://arxiv.org/html/2512.05134v1)

[2025-12-08 New #8](https://web.archive.org/web/20251208023234id_/https://arxiv.org/list/cs/new#item8)。§§3.2–3.4 不变性度量和双阶段校准，§4 比较不同 scale 的 DiT 工作负载与质量。所量 feature drift 只约束观测切片，校准、估计误差、重算期和模型 scheduler 决定是否省时，未推出不同分辨率可直接共用任何缓存。

### [ChromouVQA](https://arxiv.org/html/2512.05137v1)

[2025-12-08 New #11](https://web.archive.org/web/20251208023234id_/https://arxiv.org/list/cs/new#item11)。§3 背景/目标 chromatic separation 与对象形状控制，§§4–5 的对比训练和独立任务评价。人造模板和色域、纹理与前景任务并未独立代表真实杂乱场景，修正后的模型仍需普通视觉对照。

### [Semore](https://arxiv.org/html/2512.05172v1)

[2025-12-08 New #23](https://web.archive.org/web/20251208023234id_/https://arxiv.org/list/cs/new#item23)。原方法和模拟行为实验比较原视觉/文本表示与经 VLM 指导的 motion features。VLM 语义依任务、运动匹配和示例分布，需要与环境真实状态、低层控制和回退分开，有限任务提升不支持物理执行可靠性。

### [Video Models Start to Solve Visual Tasks](https://arxiv.org/html/2512.05969v1)

[2025-12-09 New #1](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item1)。§§3.1–3.2、4–5 严格分初帧画法、任务抽样、视频采样、人工/AI 输出验收。选择轻重难度和采样次数改变得分，简单棋盘与迷宫只用于良性视觉评测；生成动画中的规则符合、终止及回读正确性各自核，不推通用推理或规划。当前项目名和 2026 结果不回填。

### [Adaptive Dataset Quantization](https://arxiv.org/html/2512.05987v1)

[2025-12-09 New #5](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item5)。§§3–4 的逐样本分位/bit policy、线性量化，§5 比较固定精度与 pruning 备选；模型与数据素材、量化/还原代价、失真和实际下游精度是一组条件。与 AAAI 同名异作者方法不合并。

### [VG3T](https://arxiv.org/html/2512.05988v1)

[2025-12-09 New #6](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item6)。原文 II–IV 的输入视图、几何引导和 Gaussian 参数到体素占据的聚合。§IV-B–D 评估 nuScenes 3D 语义占据的 mIoU、IoU 与光线相关 RayIoU。该评测未覆盖新视角合成、场景尺度标定或真实世界后继预测，拍摄覆盖、相机先验与训练条件仍须保留。12-09 官方 New #6 证明 v1 公告，作者 README 12-28 表示后来 repo 宣告，不能后者改前者。

### [EmoDiffTalk](https://arxiv.org/html/2512.05991v1)

[2025-12-09 New #9](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item9)、[2025-12-12 Replacement #694](https://web.archive.org/web/20251212072509id_/https://arxiv.org/list/cs/new#item694)。§3.1–3.4 将 canonical Gaussian rig、AU-prompt diffusion 和 text→AU 转换接起来。评估只支持受测视图、对象与情绪控制，不能把同一人物的合成身份当真实证据；只取良性合成，12-12 v2 同家族。

### [DreamFoley](https://arxiv.org/html/2512.06022v1)

[2025-12-09 New #24](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item24)。§§3.2、4、5。模型部件、训练数据标准化/质量估计和对应片段的视音频同步评价彼此作用不同，闭集评测/人工主观判断各有口径。未证明所有声音都可靠因果归到同帧或泛化到长期生成。

### [EgoEdit](https://arxiv.org/html/2512.06065v1)

[2025-12-09 New #41](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item41)。§3 数据构造与困难子类，§§4.2–4.3 的流式采样与蒸馏、§5 受测比较个人视角和编辑。接受首段、后续帧和整体一致性的验证成本，不把有限 FPS 当无上界实时或正确动作反馈；2026 会议不迁首次已知 v1。

### [Going All-In on LLM Accuracy](https://arxiv.org/pdf/2512.05998v1)

[2025-12-09 New #13](https://web.archive.org/web/20251209113225id_/https://arxiv.org/list/cs/new#item13)。精确 v1 PDF §§2.5/2.7、3.2 表2、3.4–5、4.3。先验 OSF 12-01 只作计划。对照每组 9 次运行，整体准确率约 +2.4 pp，预注册统计 p=.089，真效应不能确定；预算表达与置信的排序是条件信号，人工网页运行、清洁数学/逻辑题、人造币与约束偶尔违反，不据此判断真实金融、通用校准或奖励提升。

### [Devstral 2 与 Mistral Vibe CLI](https://mistral.ai/news/devstral-2-vibe-cli/)

作者发布 §§Devstral 2、Vibe CLI、Deployment 与 [123B 卡](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512)、[24B 卡](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)。两版 256K、许可和建议部署身份不同；[Vibe 1.0.0](https://pypi.org/project/mistral-vibe/1.0.0/) 12-09 另有独立包。项目语境、可见交互和执行许可是 CLI 角色。只取良性开发；作者的 SWE-bench Verified 大小/模型成绩依工具/预算，跨系统成本、长期自治、权限边界没有共同实验。

### [DeepSpeed 0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3)

[0.18.2→0.18.3](https://github.com/deepspeedai/DeepSpeed/compare/v0.18.2...v0.18.3.patch) 22。#7700 扩到实际 ZeRO 1/2/3 gated 配置，bf16 优化器状态依 bf16 master；ZeRO3 bf16 master+FP32 optimizer 需 offload + CPUAdam，autocast 组合放宽但保量化 gate。#7665 加常见 PyTorch backward 用法及实际实现钩子、#7667 compiled-autograd 入口各有 backward 兼容限制，#7707 在载入时标识 hpZ secondary 副本须重取。仅源码与官方单测对象，未执行 loss/恢复实测。

### [SGLang 0.5.6.post1 和 post2](https://pypi.org/project/sglang/0.5.6.post1/)

[0.5.6→post1](https://github.com/sgl-project/sglang/compare/v0.5.6...v0.5.6.post1.patch) 189 越过 #13584，把 Mamba2 纳入同 SSM RadixCache 身份及不同可回收计量，启用仍有参数 guard，#9660 只涵盖所选 MoE 单批 overlap 路径。 [post1→post2](https://github.com/sgl-project/sglang/compare/v0.5.6.post1...v0.5.6.post2.patch) 124，12-12 [post2 包](https://pypi.org/project/sglang/0.5.6.post2/)；#14489 在 decode 单独 offload 一样核 HiCache kernel/FlashAttention3 组合，#13334 用持有者树键定点移除并检查身份，不承诺全流耗时。未将共享提交的网关新机制数加两遍。

### [SGLang Model Gateway 0.2.4](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.4)

[精确比较](https://github.com/sgl-project/sglang/compare/gateway-v0.2.3...gateway-v0.2.4.patch) 786 全仓 patch，发行注记 Gateway 98 commits。按网关路径选 #14650 选择最小 load 而非 tenant 体量、#14758 树查找和求均衡层、#13897/#14671 HTTP/gRPC tracing 与请求传播。WASM 只采用扩展需保权限、时限、内存和 I/O 约束的防御性结论，不转述绕过途径。 [首包](https://pypi.org/project/sglang-router/0.2.4/) 12-10 09:00 BJT，非 786 项均属网关。未复现实机或安全笼认证。

### [vLLM Multi-Process Benchmark RFC](https://github.com/vllm-project/vllm/issues/30383)

原 RFC Motivation 的 synthetic TTFT/TPOT 金标、受控客户端强度与长回复情况，当前提出 coordinator 统一核发请求额度、多个 worker 分离 stream 消费和观测聚合。客户端设定 RPS 不等服务器真实到达率，测量受 CPU、连接、时钟与掉请求计数；仅作合成局部反例与提案，不能据宣称含所有后端的正式实现或统一门槛。

### [vLLM QeRL 在线量化与权重重载 RFC](https://github.com/vllm-project/vllm/issues/30359)

同 [旧 QeRL 训练证据](../../10/15/README.md) 去重。RFC 发于 12-09 21:24Z（12-10 BJT）；只取具体当窗评论 12-10 UTC 对三种格式、12-12 BJT 对按层暂存与转换即释放的确认。复用 CUDA graph 要保其引用的原目的缓冲，逐层转换不证明新旧模型对请求原子切换。当前 issue 的后图与 LayerwiseLoader 方案变更按后续角色排除，不能从 RFC 给稳定 API、精度保持或峰值实测。

### [LUMOS](https://arxiv.org/html/2512.08957v1)

[2025-12-11 New #23](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item23)。§§3.1–3.5 的 event sequence、时间窗口、训练目标及 infra，§4 用户行为任务的冻结/适配比较。只采 time-split、可见性及混合目标分责，不转述敏感用户标识或把业务指标当通用理解。

### [PS-LoRA](https://arxiv.org/html/2512.08960v1)

[2025-12-11 New #25](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item25)。§§3.2–3.3 的参数位移和符号变化诊断与投影，请用同任务顺序、适配规模和独立回测判断。§4 的 Standard & Long、TRACE、视觉等结果仅对受测条件；精度下降与参数位移相关，不证明符号规则本身普适或零遗忘。

### [CluCERT](https://arxiv.org/html/2512.08967v1)

[2025-12-11 New #28](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item28)。§§3.2–3.3 定义 certificate，§4 按集分辨设计，§5 分测可证覆盖与任务正确率。所证扰动范围、语义保持、簇归属和 confidence 不代整体系统策略。只保防御评价和保证边界，无规避或操作脚本。

### [VECTOR / MECoT](https://arxiv.org/html/2512.08979v1)

[2025-12-11 New #35](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item35)。§§3.1–3.3 对 prior bias、VECTOR 与指标，§4 用多事件训练；§5 另列顺序评价和原任务变化。问题写法、视频信息密度及伪先验反事实限定性能，不证明在新视频/长历史中保留真实全序。

### [Multi-Image Vision Agents](https://arxiv.org/html/2512.08980v1)

[2025-12-11 New #36](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item36)。§§3.1–3.3 的多输入动作路径、MIFG-QA 与奖励，§4.1/对照用图片窗口和既定工具。只采良性 vision tooling；crop 观测不是原图权限、预处理漏图/工作量需另计，整体 RL 提升不单独归一个工具。

### [Verifier-Threshold for Image Scaling](https://arxiv.org/html/2512.08985v1)

[2025-12-11 New #41](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item41)、[2025-12-15 Replacement #609](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item609)。§§2.1–3.2 的 FlowRBF 遇到任一提升便进入下一步，观察到较多 NFE 堆在尾段；新规则在当前步继续试探至达到充分提升或单步上限。在同总 NFE 与同 verifier 下比较，原证覆盖所用生成任务和预算。verifier 分布、阈值与图像类型限制获益，平均分和推理预算不可脱开；12-15 v2 交后窗。

### [Deterministic World Models for Verification](https://arxiv.org/html/2512.08991v1)

[2025-12-11 New #45](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item45)。§§3–4 定义闭环、可达性和 deterministic world model loss，后续验证将有限误差校准和可达计算分层。只有假设覆盖、视觉映射、状态条件与范围可追溯才采用局部保证，不能证明生产机器人和安全控制。

### [LUVC](https://arxiv.org/html/2512.09010v1)

[2025-12-11 New #52](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item52)。§§3.2–3.3 的 orthogonal iterative merge 和 spectrum pruning，§4 对文字/长视频，不同架构上不能共用默认预算。作者称近无损是给定任务/配置的实验观察，不是无损编码、任意帧或所有部署性能。

### [Luxical](https://arxiv.org/html/2512.09015v1)

[2025-12-11 New #56](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item56)、[2025-12-12 Replacement #720](https://web.archive.org/web/20251212072509id_/https://arxiv.org/list/cs/new#item720)。§§3.1–3.4 的 lexical–dense 降维与训练，§4 评价包含固定模型和 corpus 工作负载。不同长度、索引成本、稀有词及真实类别比例会改变效果；12-12 v2 已比对，没有改变此处采用的词汇—稠密投影或主要受测命题；摘要索引速度只覆盖该阶段。

### [ORCA](https://arxiv.org/html/2512.09066v1)

[2025-12-11 New #64](https://web.archive.org/web/20251211073335id_/https://arxiv.org/list/cs/new#item64)。§§3.1–3.3 的 annotator 反馈、迭代与不同人群差异，§5 拆基准和评价比。人工分歧不是错误标签，校准结论依受测音频任务与 annotator，不替任一输入权限或总体质量。

### [Molmo 2](https://allenai.org/blog/molmo2)

采用作者原始 12-11 段 §§From image pointing、How we trained、new datasets。每 clip 最多 128 帧、≤2 fps，空间 patch 池化并和时间信息及文字交错，视觉 token 可跨帧互看。VideoPoint 与 VideoTrack 区分监督；作者报告受所用数据、backbone、样本和评测协议约束，漏采或突然穿越遮挡需独立核。权重和样本项目首发时已给，后添的完整训练代码与正式 arXiv 非本窗验证。

### [BAMBO](https://arxiv.org/html/2512.09972v1)

[2025-12-12 New #22](https://web.archive.org/web/20251212072509id_/https://arxiv.org/list/cs/new#item22)、[2025-12-15 Replacement #617](https://web.archive.org/web/20251215071352id_/https://arxiv.org/list/cs/new#item617)。§§3.1–3.4 的 block 粒度、warm-start 和多目标反馈，§§4.1–4.3、5.1–5.4 的实验仅采用相容模型、目标和搜索预算的已见取舍。共享架构、权重 lineage、评估成本决定搜索可行性，尚无通用目标提升。12-15 v2 属 W51。

### [Tinker GA sampler-weight 路径](https://thinkingmachines.ai/news/tinker-general-availability/)

[10-01 服务首发](https://thinkingmachines.ai/news/announcing-tinker/) 已有训练和采样 client，12-12 公开 GA 的新可核角色是用特定 sampler_weights 路径调用 OpenAI-compatible Completions。图文输入按明确 chunk 及 Qwen3-VL，Kimi K2 Thinking 是模型目录增量。API 公开不证明原子一致性、分布式 ckpt 容错或跨任意 SDK 互换；只取注明的状态输出及消费身份。

### [Transformers 5.0.0rc1](https://pypi.org/project/transformers/5.0.0rc1/)

[rc0→rc1](https://github.com/huggingface/transformers/compare/v5.0.0rc0...v5.0.0rc1.patch) 精确 134。#42805 将 from_pretrained dtype 默认改 auto，#42734 保存默认 50GB 并删 non-safe serialization，#42626/#42632 分 ZeRO3 conversion 已初始化标志和 offload 装载。首包 12-11 17:21Z 为 12-12 BJT，[GitHub 摘要](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc1) 2026-01-08 仅后证，不移首包归属。未认证旧 checkpoint 都能转换或 FP8/XPU 等后端普遍可用。

### [FlashInfer nightly 12-07 至 12-13](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.3-20251213)

[12-06→13](https://github.com/flashinfer-ai/flashinfer/compare/nightly-v0.5.2-20251206...nightly-v0.5.3-20251213.patch) 18，[12-12→13](https://github.com/flashinfer-ai/flashinfer/compare/nightly-v0.5.3-20251212...nightly-v0.5.3-20251213.patch) 5。#2109 对非旧 fast path 走更一般的 RopeQuantize 入口但仍有 dtype 和布局前置；PR 说明部分测试受 Python headers，未提供普遍速度。#2118 MNNVL all-reduce 重构限具体 backend，#2165 FP4 MoE dtype 检查非额外通用精度。正式上游版本与 nightly 分开。

## 5. 缺口与下一步

下列本窗终态保留的受限部分不用于正面证据、Books、无遗漏结论或性能与安全保证。

- 腾讯混元整个来源及同身份、指定 Google OpenReview `FDruZlKWUb`、Lock-LLM `2945d0bd46c7af5453c1bd617b810d6c740a0d24` 与已识别的同类验证页保持停止。用户明确恢复对应身份且原入口可读后只重开对应项。恢复的 12-08/09 原 New 日期只支持对应的版本和渠道。
- [日级差额](./_sources/PAPER_DELTA.md) 中 VideoVLA、VAT、PrefGen、SiTe、SPACE、AutoSeg3D、ANN Deletion、Privacy-Enhanced ViT、早稿相同的 QA Reliability / Contrastive Region Masking 及 private data valuation 等已有精确 arXiv 公告，仍存在有实际依据的原论坛、官方早稿或历史读者条件。其状态沿 12-10 Daily §5 原件，仅当原公开日期绑定具体正文或出现实质新版本才重开。恢复时仍按上一条原入口和授权条件。
- [周级机构](./_sources/WEEKLY_ORG.md) 的 Ai2 Papers、BFL Blog、PI、EverMind、Reflection 各缺目标窗官方可用片。已有确日原件只按实际正文及角色使用，不外推全目录。其它日级同源限制按逐日原 §5。
- W51 定点交接。12-19 vLLM 后续发行；12-15 Bolmo、TritorX、异构 GPU 调度、Dora、SDialog 及两项同族 arXiv Replacement；12-16 MixtureKit 等按真实 New 日期，保不同早正文范围。12-17 Mistral OCR3 技术博客及 12-18 API 公告分角色，均属下一窗。

## 6. 复核

复核者：`/root/week_acceptance`。Ch41 与 Ch23 的写前和实际写后复核由 `/root` 完成。

结论：通过

独立复核七份实际自然日的 631 个原表条目，60 个注册来源、82 个具名 arXiv 身份的 90 个原榜锚点，32 对候选及其证据，已核 22 个候选的精确论文工件。明确排除较早同族、已撤回和必要日期或访问资格不足的材料，分层抽查其余普通排除样本。对 VG3T 修正为 3D 体素占据评价，对 Verifier-Threshold 修正为固定 NFE 下去噪步预算重分配。其余三处证据指针及已核修订的归属已更新。Ch41 的 #7700 与 Ch23 的 Molmo 2 均实际核段落前后及精确原件，索引对象分别为 `cfee7282b920564427369fdc0cb07e83dae829b2` 和 `e4509d1b1f6c4387e9abc4db0abbfb3afba7362c`。窗内外和保留条件见 §5。V3、42 项窗口测试、局部引用与两份 Git diff 检查通过。[独立回执](./_sources/WEEKLY_ACCEPTANCE.md)
