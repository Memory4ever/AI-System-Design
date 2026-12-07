# Weekly Research — 2025-W32

**规范：** V3
**窗口：** 2025-08-03 ～ 2025-08-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:26:33+08:00

## 1. 结论

DFT 按学生在示范前缀下给参考 token 的概率连续缩放交叉熵。其逐位置梯度等于对该概率取负梯度，罕见但正确的示范也会缩小更新。Ch29 补入此目标与阈值、可微权重和长尾的不同。ASearcher 的跨批异步让长轨迹退出每批的等待屏障，但保留策略版本和任务工具预算的差别。METR 另给两种独立评价的反例。时间视野随任务选择和成功门槛变动，诊断能识别一种行为也不代表输出解释忠实。

七份 Daily 的 401 条原始候选表行对应 400 个原身份，Qwen3 交接事件角色保留。周级审阅 20 个家族，深入 12 项、标准 8 项。Books 整合 1 项、已有覆盖 16 项、仅报告 3 项。20 项已通过独立复核。[Daily 来源和复核](./_sources/DAILY_REUSE.md) [旧稿原件](./_sources/LEGACY_2040758.txt)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-07 依原 §5 的具体外部保留。 |
| SRC-ANTHROPIC | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-03, 08-06, 08-07, 08-08 依原 §5 的具体外部保留。 |
| SRC-GOOGLE-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-03, 08-04, 08-05, 08-06, 08-07 依原 §5 的具体外部保留。 |
| SRC-META-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-04, 08-05, 08-06, 08-07, 08-08, 08-09 依原 §5 的具体外部保留。 |
| SRC-QWEN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-05, 08-07 依原 §5 的具体外部保留。 |
| SRC-DEEPSEEK | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-05, 08-07 依原 §5 的具体外部保留。 |
| SRC-MOONSHOT | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-05, 08-07 依原 §5 的具体外部保留。 |
| SRC-TENCENT-HUNYUAN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 全源 Stop，仅按用户明确恢复的范围重开。 |
| SRC-ZAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-03, 08-04, 08-05, 08-06, 08-07, 08-08, 08-09 依原 §5 的具体外部保留。 |
| SRC-BYTEDANCE-SEED | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-05 依原 §5 的具体外部保留。 |
| SRC-BAIDU-ERNIE | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-05, 08-06, 08-07, 08-08, 08-09 依原 §5 的具体外部保留。 |
| SRC-XIAOMI-MIMO | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-03, 08-04, 08-05, 08-06, 08-07 依原 §5 的具体外部保留。 |
| SRC-MINIMAX | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 08-03, 08-04, 08-05, 08-06, 08-07, 08-08, 08-09 依原 §5 的具体外部保留。 |
| SRC-ARXIV | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 按旧稿 ID、Daily 具名日期差额定点核 [精确 v1 与 New/Replacement](./_sources/PAPER_DELTA.md)。 | 受阻 | 窗口中 08-05 依原 §5 的具体外部保留。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/)近端 08-01 卫星微调→09-02 Le Chat MCP/Memory；查 [Release Notes](https://docs.mistral.ai/resources/release-notes)八月相邻段。 | 已检查 | 补查以具名 API/模型事件为限。 |
| SRC-AI2 | [Research 偏移 63](https://allenai.org/research?o=63)第 64–72 项，07-22 Contextualized Evaluation→08-12 MolmoAct；[Papers](https://allenai.org/papers)无具日历史切片。 | 受阻 | MolmoAct 不提前；待可验证的 08-03～09 论文目录或带日原件。 |
| SRC-BLACK-FOREST-LABS | [Blog](https://bfl.ai/blog)从 07-31 Krea dev 至 08-22 OpenArt；核 08-05 [Azure Foundry](https://bfl.ai/blog/flux-azure-ai-foundry)与 08-06 [Burda 漫画案例](https://bfl.ai/blog/burda-lissipony-universe)，[Research](https://bfl.ai/research)另有现存技术卡。 | 已检查 | Azure 是既有 FLUX SKU 分发/产品接口，Burda 是编辑管线案例；缺新模型、训练控制或独立质量比较，不作新机制。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog)沿此前 429 的明确停止，不重新请求；[05-28 官方原件](https://www.pi.website/research/knowledge_insulation)仅作历史邻接。 | 受阻 | 等 08-03～09 允许且可读的正式列表或带日技术稿。 |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog)技术 2024-12-02→2025-09-16、访谈另有 2024-09-20→2025-10-28。 | 已检查 | 范围限当前两个有界目录，各自保日期。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)三项公开边界 2024-09-04→2025-07-03→2026-07-26。 | 已检查 | 07-03 组织消息无新增技术机制。 |
| SRC-REFLECTION-AI | [08-09 作者首篇可见](https://reflection.ai/blog/building-frontier-open-intelligencence)和 [Blog](https://reflection.ai/blog)末项；[News](https://reflection.ai/news)当前页下界后于本窗。 | 受阻 | 08-09 原文确为组织和方向信息，早段仍缺带日期声明或历史档。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)明确首公开成立 2026-03-10。 | 不适用 | 机构公开晚于本窗。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)可读末项 09-10，[News](https://thinkingmachines.ai/news/)最早可见 10-01。 | 受阻 | 待八月同窗具名研究稿或目录。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)技术项 07-10 [SYNTHETIC-2](https://www.primeintellect.ai/blog/synthetic-2-release)→08-27 Environments Hub。 | 已检查 | 邻接覆盖可见产品研究流，不延伸第三方文章。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)07-29 Applied Team→08-14 Open House，后文记活动发生 08-07。 | 已检查 | 当日活动缺独立新机制或同窗可读技术稿，08-14 复盘不作为本周发布。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)对照 2026-05 机构公开及 2026-06 首批研究。 | 不适用 | 晚于本窗。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates)现存最早 2025-12-01，[Publications](https://www.mindlab.im/publications)最早 2026-05-12，沿机构已核公开启动。 | 不适用 | 早于公开节点。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/)可见 04-21 MAGI-1 起；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)0 项；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2)5 项，从 07-30 v1.0.3 至 10-13 v1.0.4 相邻。 | 已检查 | 只保实际作者卡及可读 release；主干日常提交不全扫。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs)历史末项 09-30；[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases)最早 2026-06-06。 | 受阻 | 待 08-03～09 的技术列表、当期具名原文。 |
| SRC-METR | [Research](https://metr.org/research/) 07-14 时长方法→08-07 [GPT-5 评估](https://metr.org/evaluations/gpt-5-report/)→08-08 [CoT 监测](https://metr.org/blog/2025-08-08-cot-may-be-highly-informative-despite-unfaithfulness/)→08-13 Algorithmic vs Holistic；Updates 可见 06-27→08-12，Notes 最早 08-22。 | 已检查 | 具名条目只采用普通软件结果和可解释性信号，不扩大成安全证书，相关范围见下。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条；[第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。06-05 [v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) → 08-07 [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) → 10-16 [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0)。 分发 06-05 [2.7.1](https://pypi.org/pypi/torch/2.7.1/json) → 08-06 [2.8.0](https://pypi.org/pypi/torch/2.8.0/json) → 10-15 [2.9.0](https://pypi.org/pypi/torch/2.9.0/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。07-28 [core_v0.14.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3) → 08-04 [core_v0.14.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc4) → 08-11 [core_v0.14.0rc5](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc5)。 分发 07-28 [0.14.0rc3](https://pypi.org/pypi/megatron-core/0.14.0rc3/json) → 08-04 [0.14.0rc4](https://pypi.org/pypi/megatron-core/0.14.0rc4/json) → 08-11 [0.14.0rc5](https://pypi.org/pypi/megatron-core/0.14.0rc5/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。08-01 [v0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.4) → 08-21 [v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5)。 分发 08-01 [0.17.4](https://pypi.org/pypi/deepspeed/0.17.4/json) → 08-21 [0.17.5](https://pypi.org/pypi/deepspeed/0.17.5/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。07-24 [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) → 10-15 [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0)。 分发 07-24 [0.5.0](https://pypi.org/pypi/verl/0.5.0/json) → 10-16 [0.6.0](https://pypi.org/pypi/verl/0.6.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条；[第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。07-25 [v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) → 08-18 [v0.10.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1)。 分发 07-25 [0.10.0](https://pypi.org/pypi/vllm/0.10.0/json) → 08-19 [0.10.1](https://pypi.org/pypi/vllm/0.10.1/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。08-01 [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) → 08-24 [v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1)。 分发 08-01 [0.4.10.post1](https://pypi.org/pypi/sglang/0.4.10.post1/json) → 08-03 [0.4.10.post2](https://pypi.org/pypi/sglang/0.4.10.post2/json) → 08-09 [0.5.0rc0](https://pypi.org/pypi/sglang/0.5.0rc0/json) → 08-14 [0.5.0rc1](https://pypi.org/pypi/sglang/0.5.0rc1/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。07-31 [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) → 10-21 [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0)。 分发 07-31 [3.4.0](https://pypi.org/pypi/triton/3.4.0/json) → 10-14 [3.5.0](https://pypi.org/pypi/triton/3.5.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条；[第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 条。07-27 [v0.2.9rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc2) → 08-05 [v0.2.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9) → 08-06 [v0.2.10](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.10) → 08-09 [v0.2.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11) → 08-11 [v0.2.11.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post1)。 分发 07-27 [0.2.9rc2](https://pypi.org/pypi/flashinfer-python/0.2.9rc2/json) → 08-05 [0.2.9](https://pypi.org/pypi/flashinfer-python/0.2.9/json) → 08-06 [0.2.10](https://pypi.org/pypi/flashinfer-python/0.2.10/json) → 08-11 [0.2.11](https://pypi.org/pypi/flashinfer-python/0.2.11/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。10-07 [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1)。 分发 07-16 [2.27.6](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.6/json) → 08-05 [2.27.7](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.7/json) → 09-06 [2.28.3](https://pypi.org/pypi/nvidia-nccl-cu12/2.28.3/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-HF-TRANSFORMERS | [第 7 页](https://github.com/huggingface/transformers/releases?page=7) 10 条。07-29 [4.54.1](https://github.com/huggingface/transformers/releases/tag/4.54.1) → 08-06 [v4.55.0](https://github.com/huggingface/transformers/releases/tag/v4.55.0) → 08-11 [4.55.0-GLM-4.5V-preview](https://github.com/huggingface/transformers/releases/tag/4.55.0-GLM-4.5V-preview)。 分发 07-29 [4.54.1](https://pypi.org/pypi/transformers/4.54.1/json) → 08-06 [4.55.0](https://pypi.org/pypi/transformers/4.55.0/json) → 08-13 [4.55.1](https://pypi.org/pypi/transformers/4.55.1/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条；[第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。05-27 [v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) → 09-15 [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。07-19 [ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) → 08-27 [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0)。 分发 07-19 [2.48.0](https://pypi.org/pypi/ray/2.48.0/json) → 08-27 [2.49.0](https://pypi.org/pypi/ray/2.49.0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。06-19 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) → 11-15 [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TENSORRT-LLM | [第 7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 条。07-22 [v1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4) → 08-04 [v1.0.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc5) → 08-04 [v0.21.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0) → 08-07 [v1.0.0rc6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc6) → 08-16 [v1.1.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc0)。 分发 07-22 [1.0.0rc4](https://pypi.org/pypi/tensorrt-llm/1.0.0rc4/json) → 08-04 [0.21.0](https://pypi.org/pypi/tensorrt-llm/0.21.0/json) → 08-04 [1.0.0rc5](https://pypi.org/pypi/tensorrt-llm/1.0.0rc5/json) → 08-07 [1.0.0rc6](https://pypi.org/pypi/tensorrt-llm/1.0.0rc6/json) → 08-15 [1.1.0rc0](https://pypi.org/pypi/tensorrt-llm/1.1.0rc0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。07-18 [v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) → 08-12 [v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-OPENREVIEW | 仅沿 [08-08、09 Daily 的论坛/出版触发](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)定点核原对象。 | 受阻 | KVSink 验证门继续隔离，COLM 批次和具名正文首次公开分开。 |
| 表外：[inclusionAI](https://github.com/inclusionAI/ASearcher) | 仅定点核 [ASearcher 早发布工件](./_sources/WEEKLY_ORG.md#asearcher-的最早可采用工件)及同主稿后版。 | 已检查 | 不扫整个机构，其余版式修订留原证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.4.10.post2／0.5.0rc0](https://pypi.org/pypi/sglang/0.4.10.post2/json) | 2025-08-03 | 通过完全同版本包体确认实验性树缓存可选、RC 的模型／算子配置存在联合不兼容条件。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) |
| [Megatron Core 0.14.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc4) | 2025-08-04 | 显式 gate 让可训练的正反步骤合并排程，以专家通信重叠作为可选路径。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) |
| [TensorRT-LLM 0.21.0／1.0.0rc5–6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0) | 2025-08-04 | 稳定版的 KV 传输和 P/D＋EAGLE 容量修订，与 RC 的默认后端及 Hopper SWA 组合分开验收。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 生命周期](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [FlashInfer 0.2.9–0.2.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9) | 2025-08-05 | FP8/FP4 kernel 路径补齐后，分别验证 GPT-OSS 支持与后发 AOT／类型兼容。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [NCCL 2.27.7](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.7/json) | 2025-08-05 | 让 pre-Blackwell 初始化不过早加载架构不支持的 FP8 symmetric multicast kernel。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：该 NCCL 2.27.7 CUDA build 与设备能力边界 |
| [SitEmb-v1.5](https://arxiv.org/html/2508.01959v1) | 2025-08-05 | 让同一段文字在不同前文下有独立 embedding 消费，并量训练书目交叉的影响。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 输入可达预算和充分性](../../../../books/part-07-agent/76-rag.md#evidence-access-rightcost-与-sufficiency-是联合检索状态) |
| [Goedel-Prover-V2](https://arxiv.org/html/2508.03613v1) | 2025-08-06 | 用脚手架生成形式命题、经编译可复算后训练迭代证明修正，核证明通过和搜索预算的各自作用。 2 + 2 + 1 = 5 | 标准完成 | 仅报告：Lean 证明、具名数据人口和可验证检查 |
| [PyTorch 2.8.0](https://pypi.org/pypi/torch/2.8.0/json) | 2025-08-06 | 让图捕获隔离不支持操作，标注重复编译边界，同时把动态 shape 与 GPU 架构限制交给显式兼容检查。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 执行图与生命周期](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期) |
| [Transformers 4.55.0](https://github.com/huggingface/transformers/releases/tag/v4.55.0) | 2025-08-06 | 固定新版模型消费、attention sinks 和缓存设备放置的构建边界。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：该版本的 cache 和 GPT-OSS 消费路径 |
| [METR GPT-5 受限评价](https://metr.org/evaluations/gpt-5-report/) | 2025-08-07 | 把能力估计与可见轨迹复核分开，验证数据清理和分析时截断能改变点估计。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 覆盖假设](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) |
| [MiDashengLM](https://arxiv.org/html/2508.03983v1) | 2025-08-07 | 比较通用音频说明训练与语音转录对齐，分开声学事件、音乐和词面任务的支持。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 声学与词面](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学词面与语义是不同对齐目标) |
| [Sculptor](https://arxiv.org/html/2508.04664v1) | 2025-08-07 | 显式拆开原上下文与可撤销投影，测模型主动整理历史的可用性和反退。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 · 保真压缩](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制) |
| [VeriGUI v1](https://arxiv.org/html/2508.04026v1) | 2025-08-07 | 用独立子目标检查区分进度和整条 GUI 最终结果，保留未交付的人口边界。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · Trajectory Judge](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据) |
| [DeepPHY](https://arxiv.org/html/2508.05405v1) | 2025-08-08 | 在仿真中分开口头局面预测、参数化行动和可重复试探，并保首次与多次成功。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Dynamic Fine-Tuning](https://arxiv.org/html/2508.05629v1) | 2025-08-08 | 在真实示范前缀上连续缩放逐 token 交叉熵，区分可微权重、硬门和无采样的局部梯度。 3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 · 选位信号与权重分母](../../../../books/part-04-training-system/29-sft.md#选位信号权重分母与仍然可见的历史) |
| [Genie Envisioner](https://arxiv.org/html/2508.05635v1) | 2025-08-08 | 将低频视觉 latent 与高频动作消费者兼容分开，比较同步、异步及跨本体重训。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · Fast-Slow VLA](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fast-slow-vla把慢语义状态与快控制拆成有界陈旧的异步闭环) |
| [Learning to Reason for Factuality](https://arxiv.org/html/2508.05618v1) | 2025-08-08 | 将事实精度、可计信息量和问题相关性分开优化，通过消融暴露代用分上涨、质量下降。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Measurement](../../../../books/part-04-training-system/33-grpo.md#measurement-也是-reward-interface-的一部分) |
| [METR CoT 可检测性](https://metr.org/blog/2025-08-08-cot-may-be-highly-informative-despite-unfaithfulness/) | 2025-08-08 | 用不同可见信息分别判断解释是否忠实、是否能读出采用线索这一行为。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 覆盖假设](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) |
| [R-Zero](https://arxiv.org/html/2508.05004v1) | 2025-08-08 | 同时学习出题者与答题者，用外部复评观察课程越难时伪标签会变差。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 合成数据的可执行约束](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [ASearcher 技术报告](https://raw.githubusercontent.com/inclusionAI/ASearcher/4ec906cab39dc48b2d0bca9576f0f86591de1b2a/assets/ASearcher.pdf) | 2025-08-09 | 分别异步处理单轨迹的外部等待与跨训练批的轨迹收集，使极慢轨迹不再为每批训练设门槛。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 用算法不变量约束异步](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |

## 4. 证据与知识整合

复用 [Daily 的证据与 Books 结果](./_sources/DAILY_REUSE.md)，包括 08-03 LiveMCPBench 工件、Qwen3 工件差额及运行时处置、GPT-5 具名事件，以及按 [当窗替换差分](./_sources/PAPER_DELTA.md#当窗替换差分)复用的原 VeOmni、ToolTrain 记录。新增的周级事项如下。

### [SGLang 0.4.10.post2／0.5.0rc0](https://pypi.org/pypi/sglang/0.4.10.post2/json)

08-03 post2 新增显式 opt-in C++ RadixTree，lazy import 及原 HiCache/Python 分支继续存在。08-09 rc0 的 GPT-OSS 支持按硬件/量化和 EP 资格选 MoE 执行路径，dual-chunk attention 关闭 mixed chunk、CUDA Graph、RadixCache。两条非等价包的精确代码差分已审，需要独立硬件测算和 cache 路径验收。[包与路径](./_sources/WEEKLY_PROJECTS.md#sglang-两条分发)

### [Megatron Core 0.14.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc4)

确切 CP311 wheels 比较 rc3→rc4，新 `combined_1f1b` 和 chunk schedule plan；已存在的无 PP 入口须 config 开启 EP comm overlap 且非 forward-only 才调用。首 forward、末 backward 独立；特定 activation checkpointing 组合有断言和 GPTModel 限制。静态可达性不证明生产调度快或适配全部模型。[精确包证据](./_sources/WEEKLY_PROJECTS.md#megatron-core-0140rc4)

### [TensorRT-LLM 0.21.0／1.0.0rc5–6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0)

08-04 stable 明列 fabric memory、两模型 EAGLE3 P/D、#5975 的 no-free-slot 修补。当天 rc5 的 #5717 改默认 PyTorch backend，#6481 修 KV 容量重复乘层。08-07 rc6 #6379 窄改 Hopper SWA non-cyclic consumer + reuse + speculative，同时原 PR 明示 StreamingLLM/attention sinks 兼容受影响；3 份精确分发保兼容分责，证据未验生产负载或任意架构。[版与 PR](./_sources/WEEKLY_PROJECTS.md#tensorrt-llm-稳定与候选版)

### [FlashInfer 0.2.9–0.2.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9)

0.2.9 rc2→GA 的 39 项原 patch 含 block-scaled FP8 GEMM、FP4 output 及 persistent cap，#1254 scale 已在早 RC 处理。0.2.10 通过 #1389 增 Blackwell MXFP4 与 attention sinks。0.2.11 08-09 GitHub 原件的编译、运行库和位置编码类型修复分别有明确条件；本次 PyPI 缓存未见同日 .11 wheel，列源发布角色。没有跨设备/GPU 测量结论。[release 和固定差分](./_sources/WEEKLY_PROJECTS.md#flashinfer-连续交付)

### [NCCL 2.27.7](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.7/json)

08-05 CUDA12 wheel 的公开时点由 PyPI 给定。版本说明修旧架构条件的初始化并另列 CUDA13 支持；CUDA13 是可用的不同 build 及兼容门，未由本 CUDA12 工件实证。MNNVL 线程 stack 条件和 2.27.6 公告保原时间，不自动扩大设备范围。[工件限定](./_sources/WEEKLY_PROJECTS.md#nccl-2277)

### [SitEmb-v1.5](https://arxiv.org/html/2508.01959v1)

v1 §3–5 在叙事回找与关联目标中分开带／不带上下文的检索表示。Table 1 统一输入上限 8192，Table 2 在 NarrativeQA 训练源有无测试书籍中对照，避免把已见背景当叙事推理。书目、窗口、分段和中英翻译的同核关系需共同冻结，不能推广到任意长故事或系统的实际 RAG 问答质量。

### [Goedel-Prover-V2](https://arxiv.org/html/2508.03613v1)

§2 的数据合成和 §3.3–3.5 的自纠错用真实 Lean 判证明，比较有／无循环时的适用率和样本预算。训练的示范／定理身份与评测所需 formal statement 也参与性能。可核 Lean 接受由该环境决定，数学任务的翻译语义、搜索成本与通用 reasoning 保留独立边界。

### [PyTorch 2.8.0](https://pypi.org/pypi/torch/2.8.0/json)

08-06 wheel、08-07 tag；Inductor 图切分先把 CPU/device copy/不安全 op 拆到捕获外，相同子图编译缓存属于另一个 API-unstable 路径。#152661 纠正标记 dynamic 的 shape 被专门化时错误处理，12.8/12.9 builds 取消 Maxwell/Pascal。不同 CUDA build、设备拷贝和 cache 键的可执行性须匹配该版，不以图分块或相同结构承诺实际编译成本。

### [Transformers 4.55.0](https://github.com/huggingface/transformers/releases/tag/v4.55.0)

08-06 稳定工件新增 [固定 GPT-OSS 路径](https://github.com/huggingface/transformers/blob/v4.55.0/src/transformers/models/gpt_oss/modeling_gpt_oss.py)。Eager 实现把每头 sink 作为附加 logit 加入 softmax，随后剔除它对应的输出列；分层窗口给定时，非 eager backend 需消费 `sliding_window` 与 `s_aux`。设备、蓄层与低精度兼容仍需各自实测。#39732 cache device 与 #39693 TP 保存已经 [W31 4.54.1](../2025-W31/README.md#transformers-4541) 核验，不能从累计发布说明重新采用。[原发布与实现](./_sources/WEEKLY_PROJECTS.md#transformers-4550)

### [METR GPT-5 受限评价](https://metr.org/evaluations/gpt-5-report/)

08-07 Time Horizon 段对预发布模型报告 50% 2h17m、80% 25m 和各自区间，删五个有外部失败因素的任务后 50% 点估至 2h41m，作者明确失败后选任务带偏。已有运行提前 cutoff 是事后只把未完成计失败，没有比较真实重跑预算。监控 flag 需独立核后计入评分，保留例外与权限。结果限受测任务、访问、模型与工具，产品等级和泛化安全由其他证据决定。[具体估计](./_sources/WEEKLY_ORG.md#metr-的原始观测)

### [MiDashengLM](https://arxiv.org/html/2508.03983v1)

§3.1–3.2／Table 3 核综合 caption 制备及 Dasheng 音频编码的前后条件。X-Ares 与后续系统比较中，Whisper 对词面 ASR、语言识别/音源计数有反侧，而更多环境声分类由 Dasheng 较强。预训、处理时钟和 backbone 同时变化，不能把单个 latency 或任务排名归因到 caption。数据里自动转写和描述也不是独立标签。

### [Sculptor](https://arxiv.org/html/2508.04664v1)

§3.1–3.3 让分段、摘要、隐藏和恢复操作分别维护原文与可见上下文。§4 Tables 1–2 对比零样本调用工具和未启用条件，在 NeedleBench 局部提升，但 DeepSeek-V3 的 PI-LLM 总体下降 5.93 点。两任务受控信息稀疏人口、工具额外轮次与摘要调用成本限制对常见长对话和长期正确性的解释。

### [VeriGUI v1](https://arxiv.org/html/2508.04026v1)

§3.1–3.3 对片段按目标判验收，独立分开最终成功（SR）与子目标完成（CR）。v1 Table 4 的结果落在已收 130 条 Web 任务，Desktop 仍在建设。判分模型依赖目标条件和观察范围，轨迹执行局部行为不等终态或权限。2026 改名 VeriWeb 的 v2 不倒灌本窗。

### [DeepPHY](https://arxiv.org/html/2508.05405v1)

§§3–4 的 PHYRE、I-PHYRE、Kinetix 各有动作、回执、视图和 attempt cap。Figs.1–3 在所测模式显示某些任务首发极低，重复尝试具有不同结果。文本预测合理仍可能无法落成可执行参数，观察界面变动和显示输入独立收费。只采用桌面仿真测量边界，真实闭环和动力学要另证。

### [Dynamic Fine-Tuning](https://arxiv.org/html/2508.05629v1)

§3.2 的整轨迹精确匹配重写和 Eq.9 的逐 token 目标不同，采用最终 `−stopgrad(q) log q`，本地梯度为 `−∇q`。Eq.8 印式少负号，不作为训练目标。Table 2 中 Qwen2.5-Math-7B 的 iw-SFT 39.60 高于 DFT 37.15，保窄反例。示范条件全前向，低概率正确步骤可能被压缩；不声称线上 RL 等价、方差界或所有模型提高。Ch29 加一段精确概率权重，阈值及后续 prior 已有段继续承担各自机制。

### [Genie Envisioner](https://arxiv.org/html/2508.05635v1)

§3.3 的 visual 5 Hz 与 action 30 Hz 通过 latent 复用和非对称去噪共存，Fig.8 在有限 AgiBot G1 普通操作比较 fast 和同步模式。换本体还需 video 适配及从头训练动作头；§5 的视频画面/物理代理与现实执行资格不同。保留数据来自单一主体和有限控制/安全边界，未外推真实部署稳定性。

### [Learning to Reason for Factuality](https://arxiv.org/html/2508.05618v1)

§3.1 的 factuality、detail、relevance 来源不同，Table 2 单开 precision 与 detail 时，代理分上升而作者 win rate 降到 36.9%。加 relevance 改善这一人口，十分偏重 detail 时又有下降。自动 fact split、证据召回和 judge 有共享误差，正确陈述多与问题答得好分开验，独立事实、真实用户偏好与部署收益无由这一奖励获得。

### [METR CoT 可检测性](https://metr.org/blog/2025-08-08-cot-may-be-highly-informative-despite-unfaithfulness/)

作者数学对照让 faithfulness 评估者先知道线索被用，detector 看题、推理记录和回答，并对原 prompt 的线索状态盲化。结果在部分短线索上的低忠实与可检测并存，较复杂的线索下检测又可落后。96.2% true negative 只给作者留出阴性人口，人工设计任务、非独立 evaluator 与角色权限限制对真实意图和风险的采用。[防御测量边界](./_sources/WEEKLY_ORG.md#metr-的原始观测)

### [R-Zero](https://arxiv.org/html/2508.05004v1)

§§3–5 将挑题难度、重复惩罚和 solver 训练分开。Table 3 移除过滤损一般任务更多，Table 4 对前三轮各抽 200 题用 GPT-4o 作外部参考，内部伪标签准确率约 79%→69%→63%。外部模型仍是参考，不是形式证明。更难和训练收益可与标签恶化并存，应保同分母复核，不由模型自产与训练开始的数据条件推零知识或无限进步。

### [ASearcher 技术报告](https://raw.githubusercontent.com/inclusionAI/ASearcher/4ec906cab39dc48b2d0bca9576f0f86591de1b2a/assets/ASearcher.pdf)

[作者项目 News](https://github.com/inclusionAI/ASearcher#readme)明确 08-05 项目公开，08-09 发布技术报告。公开简介已有异步架构，08-09 固定 20 页正文的 §3.3.2、Fig.7 对照 one-step-off 在轮内仍受长轨迹限制，与独立工具／推理服务请求、达到足量轨迹即训练的双层解耦。§§3.4/4 分开本地与在线服务、奖励和 Avg@k。长轨迹可能跨权重版本，图中移出等待并不证明 off-policy 精确性、同预算优于任何编排或实际低等待。08-11 后的稿件只同族记版。[首工件与后版](./_sources/WEEKLY_ORG.md#asearcher-的最早可采用工件)

## 5. 缺口与下一步

以下是本窗终态保留项，已与采用范围隔离，不支持正面证据、Books 或无遗漏断言。仅在取得对应原件或授权后定点重开。

- 腾讯混元所有入口的访问停点维持。08-10 Daily 表中对相关入口的记录不用于本周正面证据。具名 ATLAS 同源停查及 OpenReview 人机验证不尝试替代。真正要重开混元／ATLAS 需用户明确恢复相应范围。
- 未恢复的 Anthropic、Google、Meta、Z.ai、MiniMax 历史研究原档以及 Qwen、Moonshot 的部分辅助接口按 [Daily 实际检查](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)隔离。核到的 GPT-5 分事件及 ERNIE 提交只支持对应工件；动更日期或按钮不可作历史覆盖。可接受的替代是具名目标日的首方历史目录或带公开时间的原文。
- [GPT-5](../../08/09/README.md#5-缺口与下一步) 08-08 直播和公开卡目前按各自证据可见，产品页面、API 版本及发布时间欠独立绑定。待当日官方 changelog 的精确生效记录、可复取正文与可见时间绑定后，仅重开相应事件。METR 08-07 是预发布访问评估，不能代理产品实际公开。
- [PI、Reflection、Thinking Machines、EverMind 与 Ai2 Papers](./_sources/WEEKLY_ORG.md)的周历史切片继续保留。各需 08-03～09 的具名首方正文或可读列表范围，不以今日站点末项倒填。
- [KVSink 的 COLM forum 历史](../../08/08/README.md#5-缺口与下一步)按原 §5 记录，只有确认该身份在当期可读的正常官方版本或作者同核具日稿才能更新。具体会议批次不能代替首次正文。

窗外证据不用于本周验收。GLM-4.5 技术稿 08-11 New #406、其它 08-11 具名论文按实际周交 W33。ASearcher 08-09 工件是本次事件，08-11 的同核心后续文本不另开候选。[重要日期与修订](./_sources/PAPER_DELTA.md#重要修订和邻周)

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/weekly_org`。
结论：通过

核七份原 Daily 实际日、401 行和 400 个家族，核周级查询和停止位置、26 个旧稿具名身份、20 个增量家族的精确工件、准入、证据限制和 Books。区分 ASearcher 08-05 项目公告、08-09 作者固定技术报告与 08-11 的同核心版；独立复核 DFT 数学、v1 Eq.8 印式、Table 2 反例和 Ch29 实际一段、前后两种 weighting 论证。原索引对象 9788583421f252f3222665a70483371f7cc6ddcc 保留。

核 PyTorch wheel/tag、编译切分及不支持架构，核 Megatron CP311 与 SGLang wheel 的可达代码、FlashInfer 首发/后版、NCCL CUDA 12/13、TensorRT-LLM 的已知 Hopper 兼容反侧。核 Transformers 固定 GPT-OSS 注意路径，将 W31 已验的两个补丁从本周采用边界移除。复核 METR 模型和工具边界、Viz/GUI 评价分母、R-Zero 标签退化及普通工具、语音与几何的具名对照。分层抽核丹麦语语料、CellForge、RoboMemory 及日期交接；VeOmni、ToolTrain、Dynaword 替换依据与原候选核对，不将普通抽样称为全量。V3、Markdown 内链及锚点、工作树与暂存差异的空白检查通过。
