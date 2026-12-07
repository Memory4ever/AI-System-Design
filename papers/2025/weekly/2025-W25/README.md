# Weekly Research — 2025-W25

**规范：** V3
**窗口：** 2025-06-15 ～ 2025-06-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:57:11+08:00

## 1. 结论

T-PPO 将仍需续写的窗口与末端奖励分开，让 actor 在轨迹还未结束时更新，并让 critic 等到完整响应后估值。两种训练边界已写入 Ch32。SGLang 的 GB200 部署显示，大 NVLink 域会改变两批重叠吞吐的价值。这个结果受 DeepSeek 671B、饱和 decode 和跨硬件对照限制。该框架当周的 post1 工件另改了恢复请求的容量预留与接纳顺序。

七份已验收 Daily 共 174 条原始候选记录、173 个家族，CloudMatrix384 的确切修订同族保留。新增 24 个家族，深入 7 项、标准 17 项。Books 整合 1 项、已有覆盖 11 项、仅报告 12 项。[Daily 与原始证据](./_sources/DAILY_REUSE.md) [旧稿原件](./_sources/LEGACY_2040758.txt)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-ANTHROPIC | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-GOOGLE-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-META-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-QWEN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-DEEPSEEK | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-MOONSHOT | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 06-16, 06-17 依原 §5 的具体外部保留。 |
| SRC-TENCENT-HUNYUAN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 全源 Stop，仅按用户明确恢复的范围重开。 |
| SRC-ZAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 06-16, 06-18, 06-19, 06-20, 06-21 依原 §5 的具体外部保留。 |
| SRC-BYTEDANCE-SEED | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 06-20, 06-21 依原 §5 的具体外部保留。 |
| SRC-BAIDU-ERNIE | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 06-19, 06-20, 06-21 依原 §5 的具体外部保留。 |
| SRC-XIAOMI-MIMO | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-MINIMAX | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 06-15, 06-18 依原 §5 的具体外部保留。 |
| SRC-ARXIV | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 按旧稿 ID、Daily 具名日期差额定点核 [精确 v1 与 New/Replacement](./_sources/PAPER_DELTA.md)。 | 受阻 | 窗口中 06-16 依原 §5 的具体外部保留。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/)实际相邻 06-11 Compute→07-03 AI for Citizens。[版本日志](https://docs.mistral.ai/resources/release-notes)另有 06-10 Magistral→06-20 Small 3.2 模型→06-23 Small 3.2 API。 | 已检查 | 版本日志扩展了新闻列表，公开模型和 API 事件不合并日期。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-AI2 | [Research 第 73～81 条](https://allenai.org/research?o=72)的 06-13 ACE → 06-24 OMEGA 跨窗；以前的 06-03 CBS 不移入本窗。[Papers](https://allenai.org/papers) 无具日历史顺序。 | 受阻 | 文章邻接已核，研究论文历史整段待具日入口。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 与 [Blog](https://bfl.ai/blog)的 Kontext 05-29 及 06-26 dev 公开卡相邻。 | 已检查 | 首方可见技术切片未见本窗独立公开。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) W24 的普通请求 429，保持该入口停止范围。[Knowledge Insulation](https://www.pi.website/research/knowledge_insulation)沿 W22 已核 05-28 技术原件。 | 受阻 | 缺实际六月份目录，需带本窗的直接官方档或具日作者原件；这次没有重新请求受限端点。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog)技术条目 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds，相关访谈 2024-09-20 → 2025-10-28。 | 已检查 | 技术与访谈可见段均跨窗，日期切片限本站。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-SSI | [Updates](https://ssi.inc/updates)全三条，2024-09-04 至 2025-07-03 为相邻边界。 | 已检查 | 当前公开目录无本窗技术条目。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)载入最早可核 08-09，当前 [News](https://reflection.ai/news) 首屏后于目标期。 | 受阻 | 可见段未到 06-15～21，须有当期可追溯原件或目录。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)可证公开成立始于 2026-03-10。 | 不适用 | 目标周不适用。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)末项 09-10，[News](https://thinkingmachines.ai/news/)末项 10-01。 | 受阻 | 缺夏前具日可见历史；普通请求一度 503，已核公开页面仅给上述可见切片。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)相邻 05-20 PCCL→06-23 SYNTHETIC-2。 | 已检查 | 06-23 按原地归 W26，当前可见两条之间无本窗技术条目。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-12 Text-to-LoRA→06-17 ALE-Bench（双语一事件）→06-23 Learning Teachers of Test Time Scaling。 | 已检查 | 定点比较 ALE 论文、作者博文、当前数据和代码记录，详见下面。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)与 W24 查得 2026-05-13～14 公开机构，首批研究 2026-06。 | 不适用 | 目标周不适用。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates)公开末项 2025-12-01；[Publications](https://www.mindlab.im/publications)最早 2026-05-12。 | 不适用 | 目标周早于已核机构公开范围。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-SAND-AI | [Research](https://sand.ai/research/)当前条目由 2025-04-21 至 2026-06-10；[MAGI-1 公开 Releases](https://github.com/SandAI-org/MAGI-1/releases)0 条；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2)5 条，其中 05-28 1.0.2→07-30 1.0.3 相邻。 | 已检查 | 无本窗具名版本差额，发布列表不代表所有主分支提交。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs)可见日期末项 09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases)末项 2026-06-06。 | 受阻 | 需到本窗的技术目录或具日原件。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-METR | [Research](https://metr.org/research/)相邻 06-05 Reward Hacking→06-27 DeepSeek/Qwen evaluation；[Updates](https://metr.org/blog/)核到 06-27 与 03-15，Notes 可见最早 08-22。 | 已检查 | 限原站历史公布段，06-05 已由 W23 审阅。 [定位](./_sources/WEEKLY_ORG.md) |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条。06-05 [v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) → 08-07 [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0)。 分发 06-05 [2.7.1](https://pypi.org/pypi/torch/2.7.1/json) → 08-06 [2.8.0](https://pypi.org/pypi/torch/2.8.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 条。05-23 [core_v0.12.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.1) → 06-28 [core_v0.13.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc0)。 分发 05-23 [0.12.1](https://pypi.org/pypi/megatron-core/0.12.1/json) → 06-28 [0.13.0rc0](https://pypi.org/pypi/megatron-core/0.13.0rc0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。06-10 [v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1) → 07-08 [v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2)。 分发 06-10 [0.17.1](https://pypi.org/pypi/deepspeed/0.17.1/json) → 07-08 [0.17.2](https://pypi.org/pypi/deepspeed/0.17.2/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。06-07 [v0.4.0](https://github.com/verl-project/verl/releases/tag/v0.4.0) → 06-27 [v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1)。 分发 06-09 [0.4.0](https://pypi.org/pypi/verl/0.4.0/json) → 06-27 [0.4.1](https://pypi.org/pypi/verl/0.4.1/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条。06-11 [v0.9.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1) → 07-04 [v0.9.2rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc1)。 分发 06-11 [0.9.1](https://pypi.org/pypi/vllm/0.9.1/json) → 07-08 [0.9.2](https://pypi.org/pypi/vllm/0.9.2/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条；[第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。06-12 [v0.4.7](https://github.com/sgl-project/sglang/releases/tag/v0.4.7) → 06-25 [v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8)。 分发 06-10 [0.4.7](https://pypi.org/pypi/sglang/0.4.7/json) → 06-17 [0.4.7.post1](https://pypi.org/pypi/sglang/0.4.7.post1/json) → 06-24 [0.4.8](https://pypi.org/pypi/sglang/0.4.8/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。07-31 [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0)。 分发 05-30 [3.3.1](https://pypi.org/pypi/triton/3.3.1/json) → 07-31 [3.4.0](https://pypi.org/pypi/triton/3.4.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条。06-07 [v0.2.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6.post1) → 07-01 [v0.2.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7)。 分发 06-07 [0.2.6](https://pypi.org/pypi/flashinfer-python/0.2.6/json) → 07-01 [0.2.7](https://pypi.org/pypi/flashinfer-python/0.2.7/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。10-07 [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1)。 分发 06-04 [2.27.3](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.3/json) → 06-26 [2.27.5](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.5/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-HF-TRANSFORMERS | [第 8 页](https://github.com/huggingface/transformers/releases?page=8) 10 条。06-11 [v4.52.4-VJEPA-2-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-VJEPA-2-preview) → 06-25 [v4.52.4-Kyutai-STT-preview](https://github.com/huggingface/transformers/releases/tag/v4.52.4-Kyutai-STT-preview)。 分发 05-30 [4.52.4](https://pypi.org/pypi/transformers/4.52.4/json) → 06-27 [4.53.0](https://pypi.org/pypi/transformers/4.53.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条；[第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。05-27 [v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) → 09-15 [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条；[第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。06-13 [ray-2.47.0](https://github.com/ray-project/ray/releases/tag/ray-2.47.0) → 06-19 [ray-2.47.1](https://github.com/ray-project/ray/releases/tag/ray-2.47.1) → 07-19 [ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0)。 分发 06-12 [2.47.0](https://pypi.org/pypi/ray/2.47.0/json) → 06-18 [2.47.1](https://pypi.org/pypi/ray/2.47.1/json) → 07-19 [2.48.0](https://pypi.org/pypi/ray/2.48.0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。03-26 [2025-03-26](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26) → 06-19 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) → 11-15 [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TENSORRT-LLM | [第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 条。06-11 [v0.21.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc1) → 06-18 [v0.21.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc2) → 06-19 [v0.20.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0) → 06-25 [v1.0.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc0)。 分发 06-11 [0.21.0rc1](https://pypi.org/pypi/tensorrt-llm/0.21.0rc1/json) → 06-18 [0.21.0rc2](https://pypi.org/pypi/tensorrt-llm/0.21.0rc2/json) → 06-19 [0.20.0](https://pypi.org/pypi/tensorrt-llm/0.20.0/json) → 06-25 [1.0.0rc0](https://pypi.org/pypi/tensorrt-llm/1.0.0rc0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。06-06 [v0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0) → 07-02 [v0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-OPENREVIEW | [06-17、18、19 日 Daily](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)触发的早稿与勘误线索。 | 受阻 | 仅指定原件限制，精确身份及重开见 §5。 |
| SRC-JAX | 06-17 文档公告与 06-18 分发，加上 [06-21/22 日 Daily](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)已扫主线提交。 | 已检查 | 仅限两日具名分布式／编译证据和 JAX 0.6.2 兼容范围。 |
| SRC-LLAMA-CPP | [06-21 日](../../06/21/README.md) 与 [06-22 日](../../06/22/README.md)的具名主分支合并。 | 已检查 | 沿原触发与上游测试证据。 |
| 表外：[CVPR 2025](https://cvpr.thecvf.com/Conferences/2025) | 沿 [06-16 Daily 的 06-15 会议切片](../../06/16/README.md#2-来源覆盖)。 | 已检查 | 展示日、录像通知与论文首公开区分。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi-Dev-72B 技术页](https://moonshotai.github.io/Kimi-Dev/) | 2025-06-16 | 针对普通代码修复，把补丁与单测作为独立候选，并用整套测试的二值结果训练编辑。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：有限候选预算内的作者训练与结果，缺控制自对弈收益的独立对照 |
| [SGLang GB200 NVL72 部署](https://lmsys.org/blog/2025-06-16-gb200-part-1/) | 2025-06-16 | 更大的 NVLink 域改变 P/D + EP 的计算和传输重叠条件。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 · 完整部署账](../../../../books/part-05-inference-system/55-pd-disaggregation.md#局部加速必须通过完整部署账本) |
| [Ego-R1](https://arxiv.org/html/2506.13654v1) | 2025-06-17 | 把时间索引的粗定位和精查交给不同观察工具，再以同基座的 SFT／RL 对照验证长视频工具控制。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 时间、空间与 provenance](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [SGLang 0.4.7.post1](https://pypi.org/pypi/sglang/0.4.7.post1/json) | 2025-06-17 | 使被撤回 Decode 请求先取得恢复和预留 token 的空间，再接纳新请求，校验 P/D 两侧 TP 的倍数关系。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 · Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |
| [AgentSynth](https://arxiv.org/html/2506.14205v1) | 2025-06-18 | 在生成阶段逐子任务取得可执行轨迹，测试阶段只向代理提供组合任务以量跨步执行失败。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 合成任务的可执行约束](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [Essential-Web v1.0](https://arxiv.org/html/2506.14111v1) | 2025-06-18 | 把文档主题、形式、复杂度与质量物化成可复查的下游筛选条件，并与同配方续训的质量分开核验。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · Quality filtering](../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) |
| [GMT](https://arxiv.org/html/2506.14770v1) | 2025-06-18 | 统一跟踪用特权 teacher 的运动分区专家与按难度再采样，分开比较训练和实机观察。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：该机器人和姿势分布的有限可迁移性 |
| [Guaranteed Guess](https://arxiv.org/html/2506.14606v1) | 2025-06-18 | 将编译目标的候选生成和原／目标可执行差分验收分开，用两个任务人口暴露验证覆盖边界。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：一组 ISA 和有限测试的验证覆盖，保报错和未覆盖控制态 |
| [ImmerseGen](https://arxiv.org/html/2506.14315v1) | 2025-06-18 | 按可达距离在地形、远景代理、近景网格之间分配几何与纹理预算。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：佩戴式渲染和受限视点的几何预算 |
| [Ray 2.47.1](https://pypi.org/pypi/ray/2.47.1/json) | 2025-06-18 | Mac 启动修订从 dashboard agent 注入已解析 IP，避免 profiler 在初始化时另取地址。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：Ray 指定版配置和启动兼容的修订 |
| [Reasoning with Exploration](https://arxiv.org/html/2506.14758v1) | 2025-06-18 | 用裁剪并停止梯度的逐 token 熵项调整 advantage，分开探索与答案核验。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 策略稀有度改变 Advantage 权重](../../../../books/part-04-training-system/33-grpo.md#策略稀有度改变-advantage-权重不替代正确性) |
| [TensorRT-LLM 0.21.0rc2／0.20.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc2) | 2025-06-18 | RC2 的 draft overlap、DeepEP 和 MLA 变更与 0.20.0 稳定交付的 backend／ABI 默认契约分开验证。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 计算图要保留状态速率与资源生命周期](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [Xolver](https://arxiv.org/html/2506.14234v1) | 2025-06-18 | 在同一个推理框架中比较外部范例、自检索、无检索，以及 agent 数与迭代深度。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：不把辅助 LLM 裁定或测试经验重用升级为可迁移机制 |
| [ChartIR](https://arxiv.org/html/2506.14837v1) | 2025-06-19 | 将原图属性和重绘差异作两类中间监督，以视觉差额修正可执行图表代码。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一图表生成环境的局部双阶段对照 |
| [Embodied Web Agents](https://arxiv.org/html/2506.15677v1) | 2025-06-19 | 将仿真物理观察和可用网页证据设为共同任务条件，用相同场景定位跨域失配。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：课程环境内的认知故障与可观测条件 |
| [GenRecal](https://arxiv.org/html/2506.15681v1) | 2025-06-19 | 以额外的 Recalibrator 连接 teacher 与 student 的视觉／文本表示，再将其训练与最终 student 消费分开。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 · 跨 Tokenizer 的概率接口](../../../../books/part-04-training-system/29-sft.md#跨-tokenizer-蒸馏需要共享概率接口而不只是共享文本) |
| [PictSure](https://arxiv.org/html/2506.14842v1) | 2025-06-19 | 分开视觉 encoder 的训练目标与图像 ICL 消费，和冻结／后段适配的局部反例。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限图像少样本分类人口的表示归因 |
| [PrefBERT](https://arxiv.org/html/2506.15068v1) | 2025-06-19 | 在一致的生成任务里比较独立小型语义 reward、词面 metric 与人工偏好，核长度偏差。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Measurement 与 Reward Interface](../../../../books/part-04-training-system/33-grpo.md#measurement-也是-reward-interface-的一部分) |
| [ProtoReasoning](https://arxiv.org/pdf/2506.15211v1) | 2025-06-19 | 先生成可执行的中间表示，再按求解、动作位置与目标条件分别验证合成样本。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 合成数据的 Specification Compilation](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [RE-IMAGINE](https://arxiv.org/html/2506.15455v1) | 2025-06-19 | 用可执行 IR 分离保逻辑结构的变化和因果干预，并检查自然语言重写带来的无效样本。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 表示可执行、消费者可用与原观测保真](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表示可执行消费者可用与原观测保真是三份义务) |
| [Sekai](https://arxiv.org/html/2506.15675v1) | 2025-06-19 | 分开现实视频推定相机轨迹和游戏引擎真轨迹，分别给世界探索生成模型制备训练素材。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：标注覆盖与作者游戏／真实环境数据混合划分 |
| [SwarmAgentic](https://arxiv.org/html/2506.15672v1) | 2025-06-19 | 把代理角色与协作结构放进同一个有限搜索，作用只经目标任务和消融确认。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：正常旅行规划和创作的单组参数、judge 和预算边界 |
| [Truncated PPO](https://arxiv.org/html/2506.15050v1) | 2025-06-19 | 让 policy 消费未完成 rollout 的本轮部分 token，critic 仍按完整轨迹训练，分清两种时间边界。 3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PPO` [Ch32 · 时间单位、终止边界与代理目标](../../../../books/part-04-training-system/32-ppo.md#时间单位终止边界与代理目标) |
| [Mistral Small 3.2](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506) | 2025-06-20 | 把模型公开工件的工具调用模板绑定 tokenizer 与 parser 版本，再看内部重复率差异。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：该工件兼容合同和内部结果，未披露训练侧因果 |

## 4. 证据与知识整合

M1、Gemini 2.5、Hailuo 02、CloudMatrix384 v1／v2、MCP 2025-06-18 等沿用 [Daily 的独立裁定](./_sources/DAILY_REUSE.md)。具体新增材料如下。

### [Kimi-Dev-72B 技术页](https://moonshotai.github.io/Kimi-Dev/)

06-16 23:53:05 北京时间的 GitHub Pages 成功部署对应固定 `fde7bfe`。§Duo 以同一定位／编辑框架分别产补丁和单测，§RL 将容器内整个测试套的结果记二值。§Test-time self-play 采用每 issue 各至多 40 个补丁与测试，60.4% 是作者整套 SWE-bench Verified 结果。该设置同时改数据、训练和样本预算，观察量不单独归因于自对弈；测试可见域以外的缺陷仍未被验证。 [固定技术页与日归属](./_sources/WEEKLY_ORG.md#kimi-dev-技术页恢复与权重可见时间)

### [SGLang GB200 NVL72 部署](https://lmsys.org/blog/2025-06-16-gb200-part-1/)

在 14 节点（12 decode、2 prefill）的 DeepSeek 671B 部署里，大 NVLink 域允许关闭 two-batch overlap。Batch 消融按输入／输出 2,000／100。原 H100 结果直接复用，其中一条模拟 MTP，且容量、拓扑、kernel 和实际 batch 一起改变。作者只把 decode 压到饱和，还未覆盖小 batch、prefill 或尾延时。P/D 仍需准备可用的 KV 与分池容量。 [原配置与实验](./_sources/WEEKLY_PROJECTS.md#sglang-06-16-部署报告与-06-17-post1)

### [Ego-R1](https://arxiv.org/html/2506.13654v1)

§§3.2–5 先从分段标签或文字检索时间范围，再由视频理解工具读取对应区间，一次决策消费一类工具。§6 Tables 2–3 中同基座比较 SFT-only、RL-only 和二者，4.4K QA 和 25K traces 承担不同监督。长时数据的人工 QA 以及具体工具共变会影响作用，观看数日录像与跨会话持久记忆仍是不同能力。

### [SGLang 0.4.7.post1](https://pypi.org/pypi/sglang/0.4.7.post1/json)

旧 wheel 与 post1 wheel 逐字节对比，`resume_retracted_reqs` 检查 request slot、输入输出长度和预留，再载回 CPU KV，剩余待恢复项压住新接纳。不同 P/D TP 时校验一侧能整除另一侧。没有实际发动长队列、迁移或吞吐对照，不把静态条件当硬件兼容表。 [两个工件和路径](./_sources/WEEKLY_PROJECTS.md#sglang-06-16-部署报告与-06-17-post1)

### [AgentSynth](https://arxiv.org/html/2506.14205v1)

§§3–5 先让不同角色提议和完成普通 GUI 子任务，再将其状态链拼成目标；执行器在演示中拥有构造时才能看到的子任务拆分。Figure 4 的 o4-mini 在 1 到 6 级由 18% 降到 4%，属于人口变化的基准结果。随机人审、机器判定和侧效果各自有限，无法从合成路径推出真实任务、流程授权或所有模型相同失效。

### [Essential-Web v1.0](https://arxiv.org/html/2506.14111v1)

§3 保存 12 轴及按域的切片，§4.1–4.3 用两种 2.3B base 各训练 320B 后按域比较 80B anneal，General Base 和 Code Base 不能混为同一控制；13-gram 去污染只对列出的 eval 和类型。§§5–6 的 label agreement 不是类别真值，推理全池与标注维护有前置成本。证据复用 Ch27 的版本、选择分布和固定 token 配额对照，不把 24T token 当训练量、许可或同域普适收益。

### [GMT](https://arxiv.org/html/2506.14770v1)

§3 的 mixture 用 robot 状态和目标动作产生路由，teacher 可读部署时不可得状态。§4.2–4.3 Tables 2–3 的 ExBody2、adaptive sampling 与专家消融量模拟 privileged policy，实机结果是另一人口。保不同动作难度、接触与观测接口，不把跟踪指标泛化成控制安全或其他动力学。

### [Guaranteed Guess](https://arxiv.org/html/2506.14606v1)

§§3–5、§7 的 x86 至 ARM/RISC-V 都先生成候选，再比较测试用例上的行为。HumanEval 与 BringupBench 的正确率相差较大，报告的高指令覆盖不等同不同缓存、异常、并发或内存模型下语义完全等价。Rosetta 2 的附带本地对照不能推广到任意二进制或生产能耗。

### [ImmerseGen](https://arxiv.org/html/2506.14315v1)

§§3–4.2 采用纹理与几何各自的近／远场生成约束，消融替换场景代理来读视觉质量和局部布局。作者的可动视点、实例资产和多感官效果不足以检验物理交互或长路径重访。06-19 Replacement 的 v2 正文、公式、表格和图注未显示实质修订。 [版本对照](./_sources/PAPER_DELTA.md#修订与日期取舍)

### [Ray 2.47.1](https://pypi.org/pypi/ray/2.47.1/json)

06-18 wheel 与次日 release 是同一家族。#53807 改初始化依赖，测试显式构造 GPU 可用性和 dynolog 存在性；原发布记 Mac 启动修复。未运行本地或跨平台验证，Linux 分布式调度没有对应的新主张。 [版本与原差分](./_sources/WEEKLY_PROJECTS.md#ray-2471-和其余触发)

### [Reasoning with Exploration](https://arxiv.org/html/2506.14758v1)

§3.2、Figs 4、6–7 比较直接熵正则与 advantage 调制；符号和幅度取决于基准优势、熵与截断，熵高不意味着真实推理分叉。§6 Table 3 在作者固定配置比较两种熵策略， AIME24 的 pass@256 上升而平均准确率从 16.0 降至 12.6，输出变长。保平均质量、覆盖和 token 预算的不同结论，不从大 K 结果认定实际算力更低。

### [TensorRT-LLM 0.21.0rc2／0.20.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc2)

06-18 RC2 新 #4802、#4792、#4869、#4879 各自绑定 draft、collective、KV reuse 或最大长度。06-19 稳定 0.20.0 的 API Changes 说明 overlap 改默认、旧 GptSession/V1 移除，PyTorch backend 的 request stats/logprobs 与 TRT executor 的调度职责不同。该版本更换 ABI 和依赖身份。RC、稳定分支和工件不能互相提供验证。 [两条上游及窗口限定](./_sources/WEEKLY_PROJECTS.md#tensorrt-llm-06-18-rc-与-06-19-稳定包)

### [Xolver](https://arxiv.org/html/2506.14234v1)

§§2.2／4 Figs 3–5 固定部分框架后，外部检索、自检索与无检索在受测数学／编程条件上有不同结果；agent 数乘迭代数匹配只控制调用规模，judge 与各轮 token 时间成本并未等量。在线写回版本按题序更新另列，五次 shuffle 不能证明跨题污染不存在，保留冻结检索条件和对照语义。

### [ChartIR](https://arxiv.org/html/2506.14837v1)

§3 与 §§4.2–4.3 分开训练描述、首轮生成和视觉差分修订，在 Plot2Code/ChartMimic 比较固定基座内的阶段消融和另列的 GPT-4o 对照。基线表称 Qwen2-VL，§4.1 另明确指定调优用 Qwen2.5-VL。可渲染、图像视觉特征相似与原数据/任务语义不能互相授信，已固定的绘图库上提升不走出同环境。

### [Embodied Web Agents](https://arxiv.org/html/2506.15677v1)

§§3–5 的环境把状态、动作和网页查询分开。Tables 3–4 与 Fig.5 的受控视图变更及错误分类显示单域准确并不能替两域联合；geolocation 对照同时改了探索与网页两个输入，只能量联合条件。人类基准、仿真评价和文本／图像设定限制真实环境行动。

### [GenRecal](https://arxiv.org/html/2506.15681v1)

§§3–4 Figs 3–4、Tables 3–4 分开 regularization 有无和同 tokenizer 条件下的传统蒸馏／SFT 对照。Teacher logits 在两种 tokenizer 下不可逐项直接相等，额外模块、训练阶段和成本需要分验；二维嵌入诊断不证明全表示等价。仅采用指定 teacher／student 配对内的增量。

### [PictSure](https://arxiv.org/html/2506.14842v1)

§§3–6 依次比较卷积／ViT、预训练 encoder 与留冻或延迟微调。固定下游支持样本时改变 embedding 会改变 OOD 结果，部分非自然图像切片是负向对照。模型架构、训练目标、数据支持同时可能变，不能从平均排名推出所有视觉任务应在文字／像素之间选择同一方案。

### [PrefBERT](https://arxiv.org/html/2506.15068v1)

§§3.3、5、6 的 GRPO reward 改用独立偏好模型，150 prompts、七模型与四名作者标注员的匿名评分只覆盖三数据集。作者观察某些模型较长而 LLM judge 打分偏高；语义评分和生成事实正确性有不同目标。不给开放文本 task 的 reward 盖可验证真值或跨域独立性。

### [ProtoReasoning](https://arxiv.org/pdf/2506.15211v1)

v1 PDF §§2.2–2.4/3 用 SWI-Prolog 的 JSON 结果做逻辑标签，PDDL 用 VAL 并在需要最优成本时依赖求解器。计划补全与重排有不同参考条件。固定底座下还改变取样难度和数据配比，任务由同证明器构造，不能推出抽象原型是所有真实任务泛化的因果来源。

### [RE-IMAGINE](https://arxiv.org/html/2506.15455v1)

§§2–5 对原题、改值／无关信息、变换机制和 counterfactual 分开验证。GSM8K 需先执行参考程序确认与 gold 匹配，Fig.2 标人工抽检无效比例；§6 控制推理步数后仍见退化。退化包含重写或长度变化，不能单独证明训练记忆、真实因果能力或原来每题均可复现。

### [Sekai](https://arxiv.org/html/2506.15675v1)

§§3.3–3.5 与 §5 图表区分可估轨迹的现实片段、游戏真值和基于 time-window 筛除的倒转或不连续。部分真实片段无可靠轨迹；YUME 在具名子集上的视频和位姿对照不能认证物体常驻、行动后果或未观测视角。规模总量不替代可用标注分母。

### [SwarmAgentic](https://arxiv.org/html/2506.15672v1)

§§4–6 将执行失败反馈用于下一轮角色与连接更新，保留候选群体、个体与全局历史最优。Table 5 对 creative writing 的组件移除有下降，扩大粒子或迭代仍追加模型调用；TravelPlanner 的初值、绝对分和基线不能化为任意项目的相对提升。只采用普通任务的比较，分数不能授自动部署或行动权限。

### [Truncated PPO](https://arxiv.org/html/2506.15050v1)

§3.1 Eq.6 用截短 TD 残差和，并用边界相邻 value 近似。§3.2 Figs 2–3 只让本轮且筛选后响应位置进 actor，critic 则消费终态已知且完整生成的 response。Qwen2.5-32B、8K 窗／24K 回答上限及 AIME24 的对照是固定实验，近边界 value 与旧前缀不能证明全目标无偏。把两种入账边界补进 Ch32，保留原 GAE 与 Ch33 持久 trajectory 的分责。

### [Mistral Small 3.2](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)

06-20 模型公开，06-23 API 是另一事件。作者卡给 Mistral tokenizer/parser 的用法和明确模板；代码里的 V11 分别编码工具名、可选 call ID、参数。内部无限输出率 2.11%→1.29%，不是严格减半；模型与模板同时变，没有等权重切模板对照。接口示例未认证任意 schema 或工具授权。 [版本和作者实现](./_sources/WEEKLY_ORG.md#mistral-small-32-的具体兼容边界)

## 5. 缺口与下一步

以下为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。仅在取得对应原件、日期证据或授权时定点重开。

- 腾讯混元全部来源与 [具名 Google／OpenReview 原件](../../06/19/README.md#5-缺口与下一步)维持 Stop。指定恢复权限是重开条件。旧稿中的混元同家族不查询，不以旧评分处置。
- [MiniMax M1-80k](../../06/16/README.md#5-缺口与下一步) 06-15 两个上传节点缺公开可见时刻；[Kimi-Dev 权重](../../06/18/README.md#5-缺口与下一步)在 06-16～17 之间缺对应精确树的首个公开可下载时间。源仓公开状态切换或可信、精确版本的同期公开读取记录为恢复材料。已核技术原文日期不依赖这两个制品时间。
- [原 Daily 的九个 arXiv 具名日期包络](../../06/17/README.md#5-缺口与下一步)、FIMA-Q 早稿以及 [ByteSampler 同源投稿](../../06/19/README.md#5-缺口与下一步)保留实际未解项。只以具体版本的当期 New 行或带日期作者正文重开归属。S4C 的条件证明与 CoT v4、POET v3 的印刷冲突仍按各自精确页处理。
- [CRITICTOOL](https://arxiv.org/abs/2506.13977v1)作者项目说 06-11 原论文可读，精确 DOI 和日程把 arXiv 放在 06-12～18，缺相应官方发布记录或同期明确日期的一手原文。网站索引收录日无法决定首次公开。原有线索留在 [PAPER_DELTA](./_sources/PAPER_DELTA.md) 的交接。
- Ai2 Papers、Physical Intelligence、Reflection、Thinking Machines、EverMind 的历史技术切片及原 Daily 中缺日期的 Z.ai／Seed／ERNIE 等条目，待可核目标日段或有身份的正式公开原文。每个实际范围与可用入口见 §2 和来源附件。

窗外交接只处理实际归属。星期四美东假日对应北京 06-20 没有新增常规批次，[06-23 官方 New](https://web.archive.org/web/20250623130853id_/https://arxiv.org/list/cs/new) 的 13 个具名身份交 W26。06-24 的 OmniReflect、LMR-BENCH 日期路径与 Mistral Small 3.2 的 06-23 API 也在相应周处理。详见 [PAPER_DELTA](./_sources/PAPER_DELTA.md)。

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/weekly_org`。
结论：通过

核对七份 Daily 的实际日界、174 原行／173 家族的复用、日级入口和周级发布边界，逐项复核 24 个新增家族的日期、证据和 Books 决定。针对修订与代表排除，复核了 MiniMax 两份 v1 正文、ImmerseGen 版本差、CRITICTOOL 时间界、ALE-Bench 重复、Dailies 已采用的 MCP/M1 和 Juneteenth 后公告。抽查了领域项与未证明迁移的候选，不扩成全目录重审。

核了 SGLang 14 节点配置和对照限制，区分 post1 精确 wheel 中恢复策略、Ray 的 Mac 启动回归与 TensorRT 两条版本线；Mistral 模型公开日期、V11 工件和 API 首日独立。精确源对照后修正熵策略比较的配置措辞、ChartIR 的基线表与调优设置，明确 Kimi-Dev 原厂一般代码验证与独立资料的范围。§5 仅保留具体外部条件。

Ch32 写后独立检查原 T-PPO Eq.6、Figs 2–3、实际插入段及前后语义，actor 的筛选窗口和 critic 完整回报分开。既有原索引对象 e17ed3aedbc1d3ad50027948e12f10d6f3013d0e 保持一致。V3 报告校验、Markdown 内链与锚点、工作树及暂存区差异的空白检查通过。
