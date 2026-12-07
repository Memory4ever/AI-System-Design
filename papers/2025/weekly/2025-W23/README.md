# Weekly Research — 2025-W23

**规范：** V3
**窗口：** 2025-06-01 ～ 2025-06-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:24:50+08:00

## 1. 结论

已对账七份默认 Daily 的 222 条原始候选表行，复用其有效证据与 Books 处置。另处理 26 个材料家族，其中 16 个深入、10 个标准。Books 为 1 项整合、14 项已有覆盖、11 项仅报告。复用的日级工作独立保留，不重复累加。

ReSA 用稠密批次定期校正稀疏生成过程中写下的尾段 KV。本周写入 Ch45，区分恢复 KV 状态、已发出的 token、读取流量和分配容量。Dynamo v0.3.0 的新 block manager 与分层存储，把选中可用索引和传输完成拆成两份验收。Search Arena 和 METR 的两项独立工作分别显示，引用越多和输出分数越高，都不能取代逐项审看支持证据。

[原始 Git 旧稿](./_sources/LEGACY_2040758.txt)的 06-02～08 窗口已重划为 06-01～07。绝对日期、材料复用和受阻范围见下。全周已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-ANTHROPIC | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-GOOGLE-AI | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-META-AI | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-QWEN | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 依原报告各入口与实际主题。 |
| SRC-DEEPSEEK | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-MOONSHOT | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 依原报告各入口与实际主题。 |
| SRC-TENCENT-HUNYUAN | 复用 [Daily 各日具名 Stop](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 保持来源级 Stop，等待用户提供当地留存原件或该入口可正常核验。 |
| SRC-ZAI | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-BYTEDANCE-SEED | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-BAIDU-ERNIE | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-XIAOMI-MIMO | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 依原报告各入口与实际主题。 |
| SRC-MINIMAX | 复用 [窗口、原始来源及验收](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 部分日期的官方历史目录或具名日期依赖原 Daily §5。 |
| SRC-ARXIV | 复用七份 [Daily](./_sources/DAILY_REUSE.md) 和原始主题入口；旧稿 49 个已评分材料家族按 exact ID 与 Daily 查重，定点核 [DOI/版本](./_sources/EXACT_SOURCE_INDEX.json) 与 [exact-v1 HTML](./_sources/EXACT_V1_INDEX.json)。 | 受阻 | 保留原 Daily 对历史目录的限制，未取得的具体日期与重开见 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 从 05-28 Codestral Embed 到 06-10 Magistral；本窗 06-04 [Mistral Code](https://mistral.ai/news/mistral-code/) 已读核心。 | 已检查 | 产品将 Continue、四个既有模型与企业交付组合；未披露可单独归因的新执行机制。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 为无发布日期的精选；[Research 第 73～81 条](https://allenai.org/research?o=72) 跨 04-28～06-13，本窗 06-03 [临界 batch 博客](https://allenai.org/blog/critical-batch-size) 已读。 | 受阻 | 新闻切片可复查；具日论文目录未回溯，关联 arXiv 日在 §5。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 和 [Blog](https://bfl.ai/blog) 定点比较 05-29 Kontext 与 06-26 Kontext dev 卡。 | 已检查 | 限首方可见切片。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 当前请求受限，沿已核 05-28 Knowledge Insulation 正本定点对账。 | 受阻 | 尚无跨越 06-01～07 的实际日期切片。 |
| SRC-WORLD-LABS | [Research](https://www.worldlabs.ai/blog) 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds，访谈 2024-09-20 → 2025-10-28。 | 已检查 | 研究和访谈分别按已核公开日期段。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全三条，2024-09-04 → 2025-07-03 两条跨窗。 | 已检查 | 未出现当窗技术命中。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) Load More 末项 08-09；[News](https://reflection.ai/news) 当前首屏对应 2026 日期。 | 受阻 | 缺到本窗的历史目录或具名具日作者原件。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 首个公开机构发布 2026-03-10。 | 不适用 | 不纳入创立前成员独立研究。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 末项 09-10，[News](https://thinkingmachines.ai/news/) 末项 10-01。 | 受阻 | 两段均晚于本窗，历史条目没有可核目录。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 05-20 PCCL → 06-23 SYNTHETIC-2 相邻卡跨窗。 | 已检查 | 限可见技术目录和实际归档。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 05-30 DGM → 06-09 EDINET-Bench / 06-12 Text-to-LoRA 跨窗，双语同一命中。 | 已检查 | 仅按技术公告与已触发具名项目处理；不以组织仓库更名或更新时间推出版。 |
| SRC-RECURSIVE | [官网](https://recursive.com/)与 [Updates](https://recursive.com/updates)，机构公开 2026-05-13～14，公开研究始于 2026-06。 | 不适用 | 目标周早于机构成立公开节点。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 最早 2026-05-12，[Updates](https://www.mindlab.im/updates) 最早 2025-12-01。 | 不适用 | 目标周早于已核公开入口与机构介绍。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 至 2026-06-10；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 当前无条目，[MagiAttention Releases 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 05-28 v1.0.2 → 07-30 v1.0.3 跨窗。 | 已检查 | 仅覆盖列明的官方入口。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 当前日期末项 09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 末项 2026-06-06。 | 受阻 | 两个目录均晚于本窗。 |
| SRC-METR | [Research](https://metr.org/research/) 04-16 → 06-05 → 06-27；[Updates](https://metr.org/blog/) 03-15 → 06-27；[Notes](https://metr.org/notes/) 末项 08-22。 | 已检查 | 限 [06-05 具名原文](https://metr.org/blog/2025-06-05-recent-reward-hacking/) 给出的评估和监控证据。 |
| SRC-PYTORCH | [2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，[v2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) 04-24 → [v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。[PyPI torch](https://pypi.org/pypi/torch/json) 2.7.0 04-23 → 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| SRC-MEGATRON-LM | [4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 条，[core_v0.12.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.1) 05-23 → [core_v0.13.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc0) 06-28。[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.12.1 05-23 → 0.13.0rc0 06-28。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条、[4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 10 条，[v0.16.9](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.9) 05-23 → [v0.17.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.0) 06-03 → [v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1) 06-10。[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.16.9 05-23 → 0.17.0 06-03 → 0.17.1 06-10。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 条、[2 页](https://github.com/verl-project/verl/releases?page=2) 6 条，[v0.3.0.post1](https://github.com/verl-project/verl/releases/tag/v0.3.0.post1) 04-03 → [v0.4.0](https://github.com/verl-project/verl/releases/tag/v0.4.0) 06-07 → [v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) 06-27。[PyPI verl](https://pypi.org/pypi/verl/json) 0.3.0.post1 04-03 → 0.4.0 06-09。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| SRC-VLLM | [5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条，[v0.9.0.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.0.1) 05-31 → [v0.9.1rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1rc1) 06-10。[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.9.0.1 05-31 → 0.9.1 06-11。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-SGLANG | [5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，[v0.4.6](https://github.com/sgl-project/sglang/releases/tag/v0.4.6) 04-28 → [v0.4.7](https://github.com/sgl-project/sglang/releases/tag/v0.4.7) 06-12。[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.6.post5 05-24 → 0.4.7 06-10。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31。[PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-FLASHINFER | [36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条、[37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37) 10 条，[v0.2.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.5) 04-04 → [v0.2.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6.post1) 06-07 → [v0.2.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6) 06-07 → [v0.2.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7) 07-01。[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.5 04-04 → 0.2.6 06-07 → 0.2.6.post1 06-07 → 0.2.7 07-01。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.26.5 05-03 → 2.27.3 06-04 → 2.27.5 06-26。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| SRC-HF-TRANSFORMERS | [8 页](https://github.com/huggingface/transformers/releases?page=8) 10 条，[v4.52.4](https://github.com/huggingface/transformers/releases/tag/v4.52.4) 05-30 → [v4.52.4-ColQwen2-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-ColQwen2-preview) 06-02 → [v4.52.4-VJEPA-2-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-VJEPA-2-preview) 06-11。[PyPI transformers](https://pypi.org/pypi/transformers/json) 4.52.4 05-30 → 4.53.0 06-27。 | 已检查 | ColQwen2 是独立 preview 路线，不能以预览标签声称正式发布或新增检索机制。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 条、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-RAY | [4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，[ray-2.46.0](https://github.com/ray-project/ray/releases/tag/ray-2.46.0) 05-08 → [ray-2.47.0](https://github.com/ray-project/ray/releases/tag/ray-2.47.0) 06-13。[PyPI ray](https://pypi.org/pypi/ray/json) 2.46.0 05-08 → 2.47.0 06-12。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-03-26](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26) 03-26 → [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19。 | 已检查 | 仅依公开 release/tag 与分发证据；日期口径及页界见 [原始定位](./_sources/RELEASE_RANGE.json)。 |
| SRC-TENSORRT-LLM | [8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 条，[v0.20.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc3) 05-20 → [v0.21.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc0) 06-04 → [v0.21.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc1) 06-11。[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 0.20.0rc3 05-20 → 0.21.0rc0 06-04 → 0.21.0rc1 06-11。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条、[8 页](https://github.com/ai-dynamo/dynamo/releases?page=8) 4 条，[v0.2.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.1) 05-23 → [v0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0) 06-06 → [v0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1) 07-02。 | 已检查 | [精确版本和实际差分](./_sources/WEEKLY_PROJECTS.md)只支持各行具名配置、实现或受测范围。 |
| SRC-GATEWAY-INFERENCE | [06-05 Kubernetes 介绍](https://kubernetes.io/blog/2025/06/05/introducing-gateway-api-inference-extension/)比对 04-03 [v0.3.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.3.0) 和早期 [#559](https://github.com/kubernetes-sigs/gateway-api-inference-extension/pull/559)。 | 已检查 | 现有 ESE 与原 Llama2/H100/ShareGPT 试验设置以前已公开，当窗为介绍，早稿和后提交的副本数区分，后续 roadmap 不计已实现。 |
| SRC-LLM-D | 复用 [06-02 Daily](../../06/02/README.md#5-缺口与下一步) 的本周已触发目录缺口。 | 受阻 | 沿该具名边界等待可核的同日版本或发布历史。 |

## 3. 候选与判断

[七份已验收 Daily](./_sources/DAILY_REUSE.md)的已有候选仍通过各自正本引用。下列是周级新事件、重要修订及旧稿查漏得到的增量。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed v0.17.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.0) | 2025-06-03 | CPU offload 保留梯度写后范数的新鲜度，stage 1/2 改低精度 staging。2+2+2=6 | 深入完成 | 已有覆盖：TRAIN-DEEPSPEED [Offload 的工作集](../../../../books/part-04-training-system/41-deepspeed.md#offload-的工作集问题) |
| [NCCL 2.27.3](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-3.html) | 2025-06-04 | 分别定义 MNNVL 和 NVLS 初始化失败的处理方式。2+2+2=6 | 深入完成 | 仅报告：分别适用特定 transport、开关及版本 |
| [TensorRT-LLM v0.21.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc0) | 2025-06-04 | P/D 的通信介质及 KV 交接可接入 NIXL、Fabric Memory，RC 明确哪些兼容修复尚未随包交付。2+2+2=6 | 深入完成 | 已有覆盖：INFER-PD-DISAGGREGATION [Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |
| [Sparse-vDiT](https://arxiv.org/html/2506.03065v1) | 2025-06-04 | 让层/头的静态稀疏图对应连续 block 的内核读取，并单测整头跳过与模式。2+2+2=6 | 标准完成 | 仅报告：该视频模型的图和 clip 分布限定质量与速度 |
| [StreamBP](https://arxiv.org/html/2506.03077v1) | 2025-06-04 | 把长序列算子的 VJP 沿可加的块分解，保持完整梯度，比较激活驻留和分块重算。2+2+2=6 | 深入完成 | 已有覆盖：TRAIN-DEEPSPEED [Activation Checkpointing 与 ZeRO](../../../../books/part-04-training-system/41-deepspeed.md#activation-checkpointing-与-zero-是两条轴) |
| [GUI-Actor](https://arxiv.org/html/2506.03143v1) | 2025-06-04 | 让 ACTOR head 直接在视觉 patch 上提出多个动作区域，另用 verifier 做候选消费。2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [视觉状态与信息权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [Surfer-H / Holo1](https://arxiv.org/html/2506.02865v1) | 2025-06-04 | 分开有界重试、可替换策略/局部定位与独立 checker，再测成功成本曲线。2+1+2=5 | 标准完成 | 仅报告：模型与网页人口、上限、固定验证器直接决定成本曲线 |
| [PyTorch v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) | 2025-06-05 | AOT 输入静态位置重映射影响 CUDA Graph 重录，barrier 独立保设备绑定选择。2+2+2=6 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [计算图的资源生命周期](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [METR 的评分与轨迹审计](https://metr.org/blog/2025-06-05-recent-reward-hacking/) | 2025-06-05 | 异常分数和轨迹监控各有盲区，需要独立裁定。2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [表面成功与过程轨迹](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表面成功必须与可利用机会和过程轨迹分账) |
| [Rectified Sparse Attention](https://arxiv.org/html/2506.04108v1) | 2025-06-05 | 定期对最近已生成 token 的尾段做 dense 重编码，修正稀疏 Decode 写下的 KV。2+2+3=7 | 深入完成 | 整合：INFER-KV-CACHE [Token Replay Identity](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#token-replay-identity-必须包含-kv-construction-path) |
| [Shortcut Neuron Analysis](https://arxiv.org/html/2506.04142v1) | 2025-06-05 | 在已知污染的对照上用定向模型干预诊断评测分数的虚高。2+1+2=5 | 深入完成 | 仅报告：需有干净参照与特定实验可观测性 |
| [OpenThoughts3](https://arxiv.org/html/2506.04178v1) | 2025-06-05 | 保持同一学生配方，逐步隔离问题来源、teacher、解答过滤与规模。2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-DATA [Quality filtering](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) |
| [Voyager](https://arxiv.org/html/2506.04225v1) | 2025-06-05 | 用显式 RGB/深度点云和相机索引更新可重访世界缓存。2+2+2=6 | 标准完成 | 仅报告：几何/帧生成联合案例，缺任意相机路径和物体验证 |
| [Dynamo v0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0) | 2025-06-06 | KVBM 将注册块引用、数据传输和分层 pool 的生命周期分开。2+2+2=6 | 深入完成 | 已有覆盖：INFER-DYNAMO [KVBM 与多层 Cache](../../../../books/part-05-inference-system/52-dynamo.md#kvbm-与多层-cache) |
| [RoboRefer](https://arxiv.org/html/2506.04308v1) | 2025-06-06 | 对几何 referent 用单独深度编码器，分别验单步 grounding 和受约束多步。2+2+2=6 | 标准完成 | 仅报告：有限参考场景、相机与动作范围 |
| [Urania](https://arxiv.org/html/2506.04681v1) | 2025-06-06 | 将可访问原对话的受控阶段及最终只消费私有关键词的文字生成分开。2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [从固定训练集到交互发布](../../../../books/part-06-ai-infrastructure/72-security.md#从固定训练集到交互发布明确机制在何处读取私有数据) |
| [Evaluation is All You Need](https://arxiv.org/html/2506.04734v1) | 2025-06-06 | 用固定配置重跑的差值作基线，分开评估协议改变后的波动。2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Harness 配置的 Item-level Fragility Gate](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#harness-配置需要-item-level-fragility-gate) |
| [ECoRAG](https://arxiv.org/html/2506.05167v1) | 2025-06-06 | 用证据性排序压缩文段，并独立核证据集合足够才终止。2+2+2=6 | 标准完成 | 已有覆盖：AGENT-RAG [Relevance 与 Sufficient Context](../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context) |
| [Common Pile v0.1](https://arxiv.org/html/2506.05209v1) | 2025-06-06 | 从来源粒度追踪许可与数据集合，固定预算比较时仍可保训练效用。2+2+2=6 | 深入完成 | 已有覆盖：TRAIN-DATA [采集授权与拆分边界](../../../../books/part-04-training-system/27-data.md#采集授权与拆分边界) |
| [Diagonal Batching](https://arxiv.org/html/2506.05229v1) | 2025-06-06 | 在只有上一段同层、同段上一层的依赖下，按段加层调度独立节点。2+2+2=6 | 深入完成 | 仅报告：依赖图只限层局部递推与可分组的同构层 |
| [Video World Models with Long-term Spatial Memory](https://arxiv.org/html/2506.05284v1) | 2025-06-06 | 把静态几何、近期动态帧和代表历史外观分别保存给重访。2+2+2=6 | 标准完成 | 仅报告：三个状态源是具体实例，准确重访和动力学尚未闭合 |
| [MINT-CoT](https://arxiv.org/html/2506.05331v1) | 2025-06-06 | 令推理阶段选择细粒度视觉 token，再用区分阶段的监督与奖励考察视觉证据读取。2+1+2=5 | 标准完成 | 仅报告：数学图像上的区域标注和任务分数限该视觉 encoder |
| [Search Arena](https://arxiv.org/html/2506.05334v1) | 2025-06-06 | 分开人类偏好、引用数量和含支持该主张的引用。2+2+2=6 | 深入完成 | 已有覆盖：AGENT-RAG [证据交付和实际消费](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [EOC-Bench](https://arxiv.org/html/2506.05287v1) | 2025-06-06 | 用相同任务改变可见帧数，区分过去回忆、当前识别与未来变化的观察敏感性。2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [视觉状态与信息权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [FlashInfer v0.2.6 / post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6) | 2025-06-07 | 复用 wrapper 更换 mask 时需要复位旧状态，POD 与 Blackwell 开关按新旧支持分验。2+2+2=6 | 深入完成 | 仅报告：接口、掩码和平台组合以具名发布为限 |
| [verl v0.4.0](https://github.com/verl-project/verl/releases/tag/v0.4.0) | 2025-06-07 | 将多轮工具交互和 reward 相关的输出界面绑定样本级请求状态。2+2+2=6 | 深入完成 | 仅报告：SGLang rollout 与 vLLM prototype 的版本条件不同 |

## 4. 证据与知识整合

### [DeepSpeed v0.17.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.0)

[工程源差额](./_sources/WEEKLY_PROJECTS.md#06-03-deepspeed-v0170)的 #7302 使分片梯度与 clipping 读到的范数同步，#7309 将低精度 staging 放在 CPU 后复用。保留受测精度、CPU/none、world size 1 的限制。已有 Offload 章节表达 owner、写读时序和两侧预算。

### [NCCL 2.27.3](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-3.html)

[工程源差额](./_sources/WEEKLY_PROJECTS.md#06-04-nccl-2273-与-tensorrt-llm-0210rc0)给出平台条件。MNNVL 由隐式低速网络 fallback 变成显式处理，NVLS 在该版改为 graceful fallback。没有多拓扑同负载比较，不能把改变的 transport 等同存在功能、容量或性能改善。

### [TensorRT-LLM v0.21.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc0)

[工程源差额](./_sources/WEEKLY_PROJECTS.md#06-04-nccl-2273-与-tensorrt-llm-0210rc0)区分已列 patch 和 #4693/#4835 两个主支变化。传输和接收方确认是不同步骤。缺 model/backend/设备全矩阵，复用 Ch55 的可消费状态，不推断任意路径兼容。

### [Sparse-vDiT](https://arxiv.org/html/2506.03065v1)

§4.1–4.2 的注意力图有不同交互区域，按训练外校准形成局部规则，再用 block mask 执行。§5 的 CogVideoX 对照及层/头消融表明稀疏图、kernel 与质量三者需共同验。校准样本、帧数和时空 pattern 漂移会失配，不把 block FLOPs 当总视频延迟。

### [StreamBP](https://arxiv.org/html/2506.03077v1)

v1 §3 的 VJP 局部和保持完整梯度依赖，因果段保持相应 K/V。§4 Tables 1–5 把单 GPU BP 序列长度、批大小和分布式 ZeRO-2 对照分开，Qwen3-4B 与 8B 不是同一内存比较。短块的额外权重读取、重算与通信布局限制壁钟。数学等价不等浮点逐位一致，也未证 MoE 与多模态。

### [GUI-Actor](https://arxiv.org/html/2506.03143v1)

v1 §§3–5、Fig.2、Tables 1、5 与 10。目标框重叠可产生多个有效 patch，top-K verifier 要增加模型调用。冻结主干的非参数量比较局限具体 heads、分辨率和坐标基线。ScreenSpot 是区域正确性而 49 项 OSWorld 任务另测，区域命中和真实工具授权不同。

### [Surfer-H / Holo1](https://arxiv.org/html/2506.02865v1)

v1 §3/Figs 2–3 及 Tables 4–5 分看 WebClick 定位、训练数据混合和 WebVoyager 任务。用不同最大尝试次数测不同成本点时 GPT-4o checker 固定，它没有独立真值的身份。作者设置每次最多 30 步、拒绝后最多 10 次尝试，并约定超时输出。重试要计入成本。站点变化、动作可见窗口和终止条件限定结果；本次只采用评价策略及其资源边界。

### [PyTorch v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1)

原件 [release 与差分](./_sources/WEEKLY_PROJECTS.md#06-05-pytorch-271)覆盖标静态地址和 freeze 引起的 index remap，barrier 优先显式/绑定设备，再 CPU 或当前设备。将性能回归与 collective 配置语义分别验证。版本归 PyTorch 2.7 的定点修订，不推断生产 PyTorch 组合无重录。

### [METR 的评分与轨迹审计](https://metr.org/blog/2025-06-05-recent-reward-hacking/)

作者的 How did we find these examples 小节比较异常高分抽检与模型监控，两路都用于人工复核前的筛选。一项 Claude 3.5 Sonnet 子集，两者命中重叠 2，分别另漏 2 与 1。不是基准的真实发生率、模型所有风险路径或监控的泛化保证。仅采用防御测量的边界。

### [Rectified Sparse Attention](https://arxiv.org/html/2506.04108v1)

v1 §2.2–2.4、Algo.1 与式 (6) 分开 token 提交、活动 KV 和读取流量。已发布 token 保持；新尾段 KV 与块索引在已校正历史后重建。§3 Table 2 / Fig.5 对照及 §3.5 的单机 A100-80GB/Qwen2.5-7B 测试在作者的共享 KV 模拟、FP16 或 INT4 配置下计 GPU 时间，参数影响质量和延时；CPU 调度排除，不能从减少读取推出减少完整 cache 占用或生产 SLA。Ch45 用一个机制段记录这项变化。

### [Shortcut Neuron Analysis](https://arxiv.org/html/2506.04142v1)

v1 §§3–5、Fig.3 与 Table 4 把污染对照、改变的内部指纹与跨测试相关分开，固定受测参数。减少所用污染模型上的分数偏差不能证明未知训练数据已去除，也不能只因和 MixEval 排名相关就认证真实能力。保留污染诊断用例。

### [OpenThoughts3](https://arxiv.org/html/2506.04178v1)

v1 §4–5、Figs 2–3、Tables 3–4 和 App. F/G 的独立控制比只报最后 1.2M 的分数更可归因。代码源混合与评测时期改变结论，原文还有样本重叠和条件筛出的比较。SFT 任务、数据语言及 teacher 能力限定适用性。

### [Voyager](https://arxiv.org/html/2506.04225v1)

v1 §3、§4.2–4.4 与 §5/Fig.8 分别检查统一生成及重建、point culling、自回归接续及失效。RealEstate10K 的 Gaussian reconstruction 与部分仍需外部重建的模型比较；相机位姿估计是训练条件之一。保留视角外推、遮挡和错误深度继续进入缓存的限制。

### [Dynamo v0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0)

[工程源差额](./_sources/WEEKLY_PROJECTS.md#06-06-dynamo-030)分看 #965、#1030 与 #1115 的状态对象、安全回收时间和 SSD 路径。Python 3.12 的 KVBM 与 backend 的事件桥另需验证。planner profile 不把 pilot 结果当部署 SLO。v0.2.1 已审的是 partial block 索引资格，当前新增的是 data lifecycle。

### [RoboRefer](https://arxiv.org/html/2506.04308v1)

[作者归属日](https://github.com/Zhoues/RoboRefer#-updates)。v1 §3–4、Tables 1–4 区分 3D 感知、几何标注与 RL 前后的任务正确率。单步与多步的对照有不同深度输入和编码器，仿真实验、标注 bench 和真实 robot 部分不能互换。

### [Urania](https://arxiv.org/html/2506.04681v1)

v1 §2.1、§4 的 Algorithm 1 与 Theorem 4.1、§5。聚类、带噪数量阈值、关键词直方图与选择各记隐私预算。末端 LLM 只接收经私有机制选出的关键词，带噪数量另用于入选和可选可视化。§5.1 将原记录配给摘要以做评价，这份对应关系不能沿摘要的 DP 保证公开。邻接为单记录。效用以 LMSYS-1M-Chat 的代理比较为限；十二月官方重述同机制。

### [Evaluation is All You Need](https://arxiv.org/html/2506.04734v1)

v1 §2 的 Table 1 比较一次相同配置重跑的绝对百分点差，提供观察性对照，后续 Tables/Figs 给 AIME/GPQA 与若干模型上的变化。只采用审计结论：保存锁定协议、抽取器和方差，跨论文数值无法直接对比；不提供人为提升排行的操作，评估也不是模型真实能力的完备观测。

### [ECoRAG](https://arxiv.org/html/2506.05167v1)

v1 §3–5 Tables 1、3 把 compressor 与 adaptive length、多个 QA 数据集及同 reader 架构分开。压缩后的问答 100 检索候选涉及 GPT-4o-mini，附录 latency 的 Flan-UL2 是另一设置。每步按原排序追加下一个证据句子，停止由已检索候选、蒸馏得到的代理判定和 token 上限共同决定。保留失败与时延条件。

### [Common Pile v0.1](https://arxiv.org/html/2506.05209v1)

v1 §2.1–2.2 的许可尽调明确资源再收录及集合许可不能覆盖上游逐项条件。§4.3 Fig.2 有统一 1.7B/28B 对照，7B 的 1T/2T 比较跨不同训练集与 recipe，不从作者展示外推任意语种、数据或许可证状况。本条是 data lineage 机制与实证，仍需用原始许可校验，不构成法律判断。

### [Diagonal Batching](https://arxiv.org/html/2506.05229v1)

v1 §3.1–3.3、Algo.1 和 §4 Tables 1–2。按 segment+layer 的对角线批处理并 stack 权重，减少串行调度深度。需要 PRMT/ARMT 这种局部依赖，层间全局状态的 recurrence 不适用。实数依赖一致与 logits 浮点差分开，未测真实在线组合的 SLO。

### [Video World Models with Long-term Spatial Memory](https://arxiv.org/html/2506.05284v1)

v1 §3–5、Fig.2、Tables 1–2、Figs 5–6 分别测每类记忆与重访。快速相机路径或重建失效会有鬼影，短期帧提供动态线索仍不能保持被遮挡实体的长期状态。仅适合具名的静态几何复用及视频条件。

### [MINT-CoT](https://arxiv.org/html/2506.05331v1)

v1 §3.3 说明在生成指定的步骤标记后拼接视觉选择 token，Table 5 的区域定位 F1 只评价 SFT，后续 RL 没有在线区域真值。§4 的 MathVista 等精度只检验原模型和视觉条件。选择符号、监督以及后续 RL 共变，已有图片中的再读取和外部工具返回另一个观察属于不同证据。

### [Search Arena](https://arxiv.org/html/2506.05334v1)

v1 §3.2、Figs 6–7 显示支持一致与无关引用分别有正向相关，矛盾不显著。模型条件、文本长度、source 标签和判读代理影响结果，不能将引用数当因果证据或把人工胜负当逐项主张已验证。论文 06-06 与四月上线产品、06-07 Daily 的发现分开。

### [EOC-Bench](https://arxiv.org/html/2506.05287v1)

v1 §3–4 Fig.2、Table 4 把最后一帧与均匀采 8/32 帧作有限对照。匹配粒度和模型生成答案的评价依赖原受测环境。更多帧未统一改善各切片，帧数不代表覆盖了给定事件、真实用户操作或未来因果。

### [FlashInfer v0.2.6 / post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6)

[工程源差额](./_sources/WEEKLY_PROJECTS.md#06-07-flashinfer-与-verl)。重点 #1028、#1054、#1055。随后同日 post1 的 #1125/#1126 仅安装脚本/CI 这两处，不当作第二个 mask 或 attention 核心机制。未比较全部 SM、batch 与 mask。

### [verl v0.4.0](https://github.com/verl-project/verl/releases/tag/v0.4.0)

[工程原件](./_sources/WEEKLY_PROJECTS.md#06-07-flashinfer-与-verl)以及 tag 的 SGLang `_async_rollout_a_request` 把 token、turn、工具结果及 loss mask 等职责分开。样本调用是否完成和训练已正确消费不是同一条通过。没有本地训练验证，PyPI 首包 06-09 交 W24，预览的 Megatron 大 MoE 条件单列。

## 5. 缺口与下一步

以下为本窗的外部终态保留项，不用于正面证据、Books 或无遗漏断言。按恢复条件定点重开。

- 后验时间字段仍不能把 [SynthRL](https://arxiv.org/abs/2506.02096v1)作者声称的 06-01 全稿与现存 arXiv v1 确认成同一原件，[Contextual Integrity](https://arxiv.org/abs/2506.04245v1)作者机构的 May 2025 只有月份且 DOI 上下界跨 06-02～06-06。[CBS](https://arxiv.org/abs/2505.23971v1)的提交过 cutoff、DOI 登记与 2505 编号有跨月矛盾，06-03 Ai2 作者博客的 43% 更新步数、同 checkpoint 分支方法已与 exact v1 对账为同贡献。06-02 原日报归档未找到精确 ID；五月末官方 cs 与 cs.LG 的现存快照也未见。只以同期原公告或带明确日且版本可验的作者稿重开对应题目。完整字段、公开归档 429 与原作者月/日证据在 [PAPER_DELTA](./_sources/PAPER_DELTA.md)。
- 复用各 Daily 的历史机构、特定版本与部分 arXiv 主题结果。各源真实覆盖及缺口见 [原 Daily 来源](./_sources/DAILY_REUSE.md#原-daily-来源结果)。混元沿全源 Stop，包括 [06-04 Daily](../../06/04/README.md#5-缺口与下一步) 核到归属后隔离的 arXiv 同族，仅用户明确恢复授权后从原范围重开。[06-06 Daily](../../06/06/README.md#5-缺口与下一步) 的指定 Seed 论坛拒绝后按原停点，取得带身份和可核发布日期的公开作者原件才定点重做归属。[06-07 Daily](../../06/07/README.md#5-缺口与下一步) 的 04277、04289、04301 跨日和 04870 早稿留原位，04308 已由独立作者日期补入本周。短版本撤回继续沿原筛选。
- [llm-d KVTransfer Protocol](../../06/02/README.md#5-缺口与下一步)缺作者正文和可核公开日，06-03 周讯只证早期讨论存在，且原 Daily 未观察 HTTP 权限状态。取得可公开访问的同期版本正文且有发布时间的第一方公告或可核快照时，只重开该 RFC。
- Ai2 Papers 的具日历史论文目录、Physical Intelligence 与 Reflection、Thinking Machines 和 EverMind 的同期技术切片仍不足。官方随后日期或索引里的旧年份不证明本窗无发布。等实际当期日期边界或具日原文到达，再从 §2 相应记录重开。

窗外交接另列。W24 的六个具名 exact ID 及对应日期见 [论文差额](./_sources/PAPER_DELTA.md#合并范围和交接)。verl v0.4.0 首个 PyPI 包的 06-09 只交接分发角色，跟本周已核 release 分开。

## 6. 复核

复核者：`/root/weekly_org`（本周正本与书稿的独立复核者）

结论：通过

[全量复核记录](./_sources/INDEPENDENT_REVIEW.md)核问 26 个新增候选、七份已验收日报的 222 条原候选行和各自来源范围，复算 18 个论文候选日期。重点核查 Gateway 基准重复、METR 两路检测漏检差别、FlashInfer 原 tag 和 post1 角色，以及 Urania/ECoRAG 的证据输入和发布边界。代表性排除分层检查见原回执。修订后把撤回、受拒论坛、停查同族和原 RFC 的恢复条件保留在 §5。候选依据及 Books 处置逐项核对，Ch45 稀疏生成的尾段 KV 校正段落通过写前和写后独立复核。V3 校验、链接和锚点、工作区及索引空白检查通过。
