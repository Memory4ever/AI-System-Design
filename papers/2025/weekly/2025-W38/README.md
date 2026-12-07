# Weekly Research — 2025-W38

**规范：** V3
**窗口：** 2025-09-14 ～ 2025-09-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:51:09+08:00

## 1. 结论

RevDEQ 把前向有限迭代的计算图和为了内存选择的反向方案分开。它反算逐轮状态，省掉跨轮激活保存，却新增重算和靠近松弛系数 1 时的误差。Ch17 纳入这一替代分支。Sakana 把早期 CUDA kernel 平均加速的汇总值从 3.13× 修正为 1.49×，说明候选与验收执行器各自的职责。KServe 首个 0.16 RC、Dynamo 0.5.0 及 TensorRT-LLM 的邻接 RC 分别给出部署、路由恢复和数值后端的实际支持变化。

七份 Daily 的 440 条正式材料表行对应 440 个原身份，其既有证据和 Books 判定按原范围复用。周级新增 14 个家族，深入完成 10 项、标准完成 3 项、争议 1 项。Books 整合 1 项、已有覆盖 9 项、仅报告 3 项、暂缓 1 项。外部保留项和重开条件见 §5。[Daily 来源和复核](./_sources/DAILY_REUSE.md) [旧稿原件](./_sources/LEGACY_2040758.txt)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-ANTHROPIC | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-GOOGLE-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-14, 09-15, 09-16, 09-17, 09-18, 09-19 依原 §5 的具体外部保留。 |
| SRC-META-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-16, 09-17, 09-18, 09-20 依原 §5 的具体外部保留。 |
| SRC-QWEN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-DEEPSEEK | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-MOONSHOT | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 全源 Stop，仅按用户明确恢复的范围重开。 |
| SRC-ZAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-14, 09-15, 09-16, 09-17, 09-18, 09-19, 09-20 依原 §5 的具体外部保留。 |
| SRC-BYTEDANCE-SEED | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-15, 09-17, 09-19 依原 §5 的具体外部保留。 |
| SRC-BAIDU-ERNIE | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-XIAOMI-MIMO | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-14, 09-16, 09-17, 09-18, 09-19 依原 §5 的具体外部保留。 |
| SRC-MINIMAX | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-14, 09-16, 09-18 依原 §5 的具体外部保留。 |
| SRC-ARXIV | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 按旧稿 ID、Daily 具名日期差额定点核 [精确 v1 与 New/Replacement](./_sources/PAPER_DELTA.md)。 | 受阻 | 日级原件按实际覆盖复用；历史 09-18/19 公告正文未恢复，Famas/TENET/CAMPUS 等精确日期隔离。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-02 MCP/Le Chat、09-09 融资至 10-24。另看 [发布日志](https://docs.mistral.ai/resources/release-notes) 08-27、09-17 至 12-02，取 09-17 Magistral 1.2 原说明与同版工件。 | 已检查 | 09-17 changelog 与 09-18 产品与法务日期按不同角色，同家族一次评分。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 与 Latest 可见切片 [第 54 偏移](https://allenai.org/research?o=54)，08-28 OlmoASR → 09-16 Fluid → 10-01 DataVoyager。 | 已检查 | 09-16 博客及 arXiv 已定日，论坛公开史保留并沿 Daily 独核；不把博客复叙当全新研究。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 已见 05-29 FLUX.1 Kontext → 11-25 FLUX.2 表示对比；[Blog](https://bfl.ai/blog) 本窗由 08-22/09-25 的公开字段夹界。 | 已检查 | 可见段没有当窗相关独立工件，止于两官方目录。 |
| SRC-PHYSICAL-INTELLIGENCE | [原 Blog](https://www.pi.website/blog) 沿 [W36 有界止点](../2025-W36/_sources/WEEKLY_ORG.md)，早期 429 后停止，不新发同入口请求；较早 [Knowledge Insulation](https://www.pi.website/research/knowledge_insulation) 只说明历史已知材料。 | 受阻 | 等获准可读的 09-14～20 官方历史切片或当窗具名带日原件。 |
| SRC-WORLD-LABS | [官方 Research & Insights](https://www.worldlabs.ai/blog) 可见 09-16 [Marble](https://worldlabs.ai/blog/bigger-better-worlds) 及 10-16 RTFM，定点看 beta、导出与消费者。 | 已检查 | 只授有限 access 和渲染资产，未授物理或商用验证；后续开放不回填日期。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 可见 2025-07-03 机构消息 → 2026-07-26 合作消息。 | 已检查 | 该原序未见本窗带日技术正文。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 当前页面晚于窗口；[News](https://reflection.ai/news) 所见切片同样不能定位当周，已知 [08-09 作者文](https://reflection.ai/blog/building-frontier-open-intelligencence) 早于窗口。 | 受阻 | 缺本周官方历史目录或具名技术材料，阴性结论不采用。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 机构公开节点 2026-03-10，沿此前可见公开材料。 | 不适用 | 机构公开晚于本窗。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-10 Nondeterminism → 09-26 Modular Manifolds → 09-29 LoRA。 | 已检查 | 09-10 原发布归前窗，未重复。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 所见 08-27 Environments Hub → 10-27 Environments Program，止于这条日期段。 | 已检查 | 08-27 是前窗首公开，10-27 后窗。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 08-25（当地日）→ [robust-kbench 更新](https://sakana.ai/ai-cuda-engineer-update/) 原 09-17 日本时间 00:00（北京 09-16 23:00）→ 09-25（当地日），取具名技术修订、[v1](https://arxiv.org/html/2509.14279v1) 及公开工件链接。 | 已检查 | 只授守方更正与评价责任，工作复现与基准外支持未核。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 已证 2026-05 机构公开节点。 | 不适用 | 本周早于已知正式正本。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 首个可证公开里程碑 2025-12-01，[Publications](https://www.mindlab.im/publications) 可见起点 2026-05-12。 | 不适用 | 本周早于已证公开运营。 |
| SRC-SAND-AI | [Sand.ai 研究](https://sand.ai/research) 当前可见 04-21 技术公告；[MAGI-1 releases](https://github.com/SandAI-org/MAGI-1/releases) 读到目录末，[MagiAttention releases](https://github.com/SandAI-org/MagiAttention/releases) v1.0.3（07-30）到 v1.0.4（10-13）夹界。 | 已检查 | 有界发布序无当周支持变化，不推断整个 commit 历史。 |
| SRC-EVERMIND | [主入口](https://evermind.ai/) 可见历史下界 09-30，十一月后活动不回填。 | 受阻 | 公开前状态未有直接证明，缺当期可读正式历史目录或带日具名原件。 |
| SRC-METR | [Research](https://metr.org/) 08-20 Pilot Study → 10-14 MALT，[updates](https://metr.org/updates/) 和 [notes](https://metr.org/notes/) 分入口核邻近段。 | 已检查 | 只对已读研究目录和目标主题作有界判断。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条；[第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。08-07 [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) → 10-16 [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0)。 分发 08-06 [2.8.0](https://pypi.org/pypi/torch/2.8.0/json) → 10-15 [2.9.0](https://pypi.org/pypi/torch/2.9.0/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。08-13 [core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) → 10-03 [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1)。 分发 09-08 [0.15.0rc3](https://pypi.org/pypi/megatron-core/0.15.0rc3/json) → 09-15 [0.15.0rc4](https://pypi.org/pypi/megatron-core/0.15.0rc4/json) → 09-22 [0.15.0rc5](https://pypi.org/pypi/megatron-core/0.15.0rc5/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。08-21 [v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) → 09-20 [v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) → 10-08 [v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0)。 分发 08-21 [0.17.5](https://pypi.org/pypi/deepspeed/0.17.5/json) → 09-20 [0.17.6](https://pypi.org/pypi/deepspeed/0.17.6/json) → 10-08 [0.18.0](https://pypi.org/pypi/deepspeed/0.18.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。07-24 [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) → 10-15 [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0)。 分发 07-24 [0.5.0](https://pypi.org/pypi/verl/0.5.0/json) → 10-16 [0.6.0](https://pypi.org/pypi/verl/0.6.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。09-13 [v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) → 10-03 [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0)。 分发 08-21 [0.10.1.1](https://pypi.org/pypi/vllm/0.10.1.1/json) → 09-14 [0.10.2](https://pypi.org/pypi/vllm/0.10.2/json) → 10-04 [0.11.0](https://pypi.org/pypi/vllm/0.11.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。09-12 [v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) → 10-07 [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3)。 分发 09-12 [0.5.2](https://pypi.org/pypi/sglang/0.5.2/json) → 09-15 [0.5.3rc0](https://pypi.org/pypi/sglang/0.5.3rc0/json) → 10-06 [0.5.3rc2](https://pypi.org/pypi/sglang/0.5.3rc2/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。07-31 [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) → 10-21 [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0)。 分发 07-31 [3.4.0](https://pypi.org/pypi/triton/3.4.0/json) → 10-14 [3.5.0](https://pypi.org/pypi/triton/3.5.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-FLASHINFER | [第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 条；[第 34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 条。09-05 [v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) → 10-08 [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008)。 分发 09-05 [0.3.1](https://pypi.org/pypi/flashinfer-python/0.3.1/json) → 09-18 [0.4.0rc0](https://pypi.org/pypi/flashinfer-python/0.4.0rc0/json) → 09-19 [0.4.0rc1](https://pypi.org/pypi/flashinfer-python/0.4.0rc1/json) → 09-23 [0.4.0rc2](https://pypi.org/pypi/flashinfer-python/0.4.0rc2/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。10-07 [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1)。 分发 09-06 [2.28.3](https://pypi.org/pypi/nvidia-nccl-cu12/2.28.3/json) → 10-22 [2.28.7](https://pypi.org/pypi/nvidia-nccl-cu12/2.28.7/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条。09-12 [v4.56.1-Vault-Gemma-preview](https://github.com/huggingface/transformers/releases/tag/v4.56.1-Vault-Gemma-preview) → 09-17 [v4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2) → 10-04 [v4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0)。 分发 09-05 [4.56.1](https://pypi.org/pypi/transformers/4.56.1/json) → 09-19 [4.56.2](https://pypi.org/pypi/transformers/4.56.2/json) → 10-04 [4.57.0](https://pypi.org/pypi/transformers/4.57.0/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条；[第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。05-27 [v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) → 09-15 [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) → 10-20 [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。09-03 [ray-2.49.1](https://github.com/ray-project/ray/releases/tag/ray-2.49.1) → 09-20 [ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) → 10-11 [ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0)。 分发 09-03 [2.49.1](https://pypi.org/pypi/ray/2.49.1/json) → 09-20 [2.49.2](https://pypi.org/pypi/ray/2.49.2/json) → 10-11 [2.50.0](https://pypi.org/pypi/ray/2.50.0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。06-19 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) → 11-15 [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TENSORRT-LLM | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条。09-10 [v1.1.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc4) → 09-15 [v1.1.0rc2.post2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2.post2) → 09-18 [v1.1.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc5) → 09-24 [v1.0.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0)。 分发 09-10 [1.1.0rc4](https://pypi.org/pypi/tensorrt-llm/1.1.0rc4/json) → 09-17 [1.1.0rc5](https://pypi.org/pypi/tensorrt-llm/1.1.0rc5/json) → 09-24 [1.0.0](https://pypi.org/pypi/tensorrt-llm/1.0.0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。08-28 [v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) → 09-19 [v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) → 10-14 [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-OPENREVIEW | 仅沿 [09-16、09-18 日窗的论坛与出版触发](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)定点核原对象。 | 受阻 | Fluid、ToMA 的历史 note 可见字段仍缺；未扩大为整个会议。 |
| 补检：[Internet Archive](https://archive.org/wayback/available) | 只核 09-15–19 及 09-22 的 cs/new 保存日期和实际日头，09-15 读到 New/Cross/Replacement 364/37/231。 | 检索受限 | 其余 4 次超时、09-19 429 后停止，保留历史公告缺口。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 定点核旧稿不重合记录和两同族，56 份 precision v1 的 joint date，见 [原注册层](./_sources/EXACT_DATACITE.json.gz)。 | 已检查 | 只在同日包线时填日期，保跨日及其他早稿信号。 |
| 表外：[PMLR ToMA](https://proceedings.mlr.press/v267/lu25v.html) | [原 09-14 日窗](./_sources/DAILY_REUSE.md#09-14-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[Wiley BIGNet](https://onlinelibrary.wiley.com/doi/abs/10.1111/mice.70073) | [原 09-14 日窗](./_sources/DAILY_REUSE.md#09-14-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[Nav-R1作者项目](https://aigeeksgroup.github.io/Nav-R1/) | [原 09-14 日窗](./_sources/DAILY_REUSE.md#09-14-具名日级触发) 的具名入口及实际停止。 | 受阻 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 补检：[Hugging Face](https://huggingface.co/papers/date/2025-09-17) | [原 09-16 日窗](./_sources/DAILY_REUSE.md#09-16-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[Tongyi作者Blog](https://tongyi-agent.github.io/blog/) | [原 09-16 日窗](./_sources/DAILY_REUSE.md#09-16-具名日级触发) 的具名入口及实际停止。 | 受阻 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 补检：[Hugging Face](https://huggingface.co/papers/date/2025-09-18) | [原 09-17 日窗](./_sources/DAILY_REUSE.md#09-17-具名日级触发)、[原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[Apollo](https://www.apolloresearch.ai/science/stress-testing-deliberative-alignment-for-anti-scheming-training) | [原 09-17 日窗](./_sources/DAILY_REUSE.md#09-17-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[ACL / PMLR / CVF](https://aclanthology.org/) | [原 09-17 日窗](./_sources/DAILY_REUSE.md#09-17-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[CEUR / ACM](https://ceur-ws.org/) | [原 09-17 日窗](./_sources/DAILY_REUSE.md#09-17-具名日级触发) 的具名入口及实际停止。 | 受阻 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 补检：[HF Papers原Sep19恢复](https://huggingface.co/papers/date/2025-09-19) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[MiMo-Audio官方artifact](https://github.com/XiaomiMiMo/MiMo-Audio) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 受阻 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[具名作者项目与仓库](https://humanaigc.github.io/wan-animate/) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 受阻 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[SAIL-VL2作者公告](https://github.com/BytedanceDouyinContent/SAIL-VL2) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[GenExam作者公告](https://github.com/OpenGVLab/GenExam) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[具名新项目原日渠道](https://map-anything.github.io/) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 受阻 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[StaR状态数据集](https://huggingface.co/datasets/ZrW00/StaR_state_control_benchmark) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[CVF/ACL具名原论文页](https://openaccess.thecvf.com/content/CVPR2025W/eLVM/html/Xu_DEFT-VTON_Efficient_Virtual_Try-On_with_Consistent_Generalised_H-Transform_CVPRW_2025_paper.html) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[Canary/Parakeet作者release卡](https://huggingface.co/nvidia/canary-1b-v2) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[MiniCPM-V原作者changelog](https://github.com/OpenBMB/MiniCPM-V/blob/main/docs/changelog_en.md) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[arXiv Advanced日期字段](https://arxiv.org/search/advanced) | [原 09-18 日窗](./_sources/DAILY_REUSE.md#09-18-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 补检：[HF Papers](https://huggingface.co/papers/date/2025-09-20) | [原 09-19 日窗](./_sources/DAILY_REUSE.md#09-19-具名日级触发) 的具名入口及实际停止。 | 检索受限 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[medRxiv PING](https://api.biorxiv.org/details/medrxiv/10.1101/2025.09.17.25336018) | [原 09-20 日窗](./_sources/DAILY_REUSE.md#09-20-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |
| 表外：[eScholarship AIPsycho出版身份](https://escholarship.org/uc/item/39k8f46q) | [原 09-20 日窗](./_sources/DAILY_REUSE.md#09-20-具名日级触发) 的具名入口及实际停止。 | 已检查 | 依据所链原日表的角色、访问及结论，无其他扫描。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [KServe 0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) | 2025-09-15 | LLM CRD、config 与工作负载/路由/调度协调器进入候选发布，部署合同由独立控制面维护。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KSERVE-TOPOLOGY` [Ch53](../../../../books/part-05-inference-system/53-kserve-llm.md) |
| [SGLang 0.5.3rc0](https://github.com/sgl-project/sglang/releases/tag/v0.5.3rc0) | 2025-09-15 | 独立 scheduler gRPC 接口、host 直接分页布局与 Mamba 复用初值各自有可验证的版本边界。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) |
| [World Labs Marble 有限 beta](https://worldlabs.ai/blog/bigger-better-worlds) | 2025-09-16 | 限量 beta 让用户取得可持久导出的空间资产与第三方渲染接口。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Magistral Medium/Small 1.2](https://docs.mistral.ai/resources/release-notes/2025-09-17-magistral-1-2-multimodal-reasoning-release) | 2025-09-17 | 版本化多模态输入和 thinking chunk 改变部署消费者的 ABI，格式与权重工件各有支持范围。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：具体模型/格式接入边界 |
| [PeCL token-level 记忆与隐私假设](https://arxiv.org/html/2509.12958v1) | 2025-09-17 | 逐 token 的数据依赖扰动连接持续学习，但公开证明未闭合选择本身和端到端预算。 2 + 2 + 2 = 6 | 争议 | 暂缓：需精确隐私邻接与选择、组合界 |
| [Reversible Deep Equilibrium Models](https://arxiv.org/html/2509.12917v1) | 2025-09-17 | 双状态可逆更新把有限执行图的逐轮梯度和跨轮激活保存分开。 2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#单时钟与双时间尺度的递归) |
| [Sakana robust-kbench 纠正](https://sakana.ai/ai-cuda-engineer-update/) | 2025-09-16 | 先固定可信 correctness/timing 合同再比较加速，作者下修早期汇总证据。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Transformers 4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2) | 2025-09-17 | 处理器多进程分发、模型位置索引及配置类型各有局部回归边界。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：框架回归与版本支持矩阵 |
| [TensorRT-LLM 1.1 RC 执行边界](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc5) | 2025-09-18 | 同 RC 家族两条分支新增精度可选路径并修正负载/硬件的运行资格。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Ask-to-Clarify](https://arxiv.org/html/2509.15061v1) | 2025-09-19 | 视觉语言澄清与动作专家分训，部署按对话、复核与动作资格路由。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Beyond the high score：Prosocial ability profiles](https://arxiv.org/html/2509.14485v1) | 2025-09-19 | 从比赛总分拆按情景施压的能力和无需求基线，显露同排名下异质性能及估计盲区。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [FlashInfer 0.4.0rc0/rc1](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc0...v0.4.0rc1) | 2025-09-19 | RC 差分加 two-shot collective overlap，并把具体设备上不可验的 case 移出测试支持。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：RC 的实现和测试范围 |
| [NVIDIA Dynamo 0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) | 2025-09-19 | 事件持久化与索引快照进入主发行，恢复可见状态与物理 KV 数据仍需分别验收。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [DeepSpeed 0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) | 2025-09-20 | ZeRO1/2 获得受限运行中训练状态 offload/reload，DeepCompile 梯度访问与 ZeRO3 一致性各是其他分支。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md) |

## 4. 证据与知识整合

复用 [Daily 的证据与 Books 结果](./_sources/DAILY_REUSE.md)，包括 Adaptive Token Merging 精确扩展稿、SAIL-VL2、GenExam、StaR 工件、MiniCPM 4.5 与其有效的论文审阅。新增的周级事项如下。

### [KServe 0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0)

release #4522 新增 LLMInferenceService/Config 类型，#4557 只是初始 controller scaffold。#4614/#4616/#4617 分 scheduler、workload、HTTPRoute 的 reconciliation，#4630/31 新 validator。#4677 仅作相应补丁处理。已给出真实 RC 合同层变化，未运行图、生产流量或集群资格。Ch53 明确 LLMInferenceService 将 intent 编译为服务拓扑，后端和路由能力仍各自验收。

### [SGLang 0.5.3rc0](https://github.com/sgl-project/sglang/releases/tag/v0.5.3rc0)

09-15 tag 86a32bb 与 PyPI，真实 [v0.5.2→0.5.3rc0 的 96 项补丁](https://github.com/sgl-project/sglang/compare/v0.5.2...v0.5.3rc0.patch) 中，#10283 gRPC 请求管理接受 tokenized 输入，manager 不持有 tokenizer；#10031 新增 page_first_direct，选择该 host 布局时强制 direct I/O；#10400 为 Mamba draft 的中间状态、conv window 和请求索引改用零初始化。改了发布版可选择的布局/边界，不能从 buffer 初始化断言已有请求作废、恢复稳定或迁移总性能。Ch51 已分开 tokenizer/scheduler 与不同 KV/state 生命周期。

### [World Labs Marble 有限 beta](https://worldlabs.ai/blog/bigger-better-worlds)

作者 09-16 公告确认当天开放有限访问 beta，可导出 3D Gaussian splats 交给既有 Spark.js 等下游消费者。正文的外景和视点案例表明资产可导航/二次组合，在本窗采用的是产品访问及静态场景数据交换，不从公告推断新的合成机制、受控物理状态或一般动作条件转移。Ch25 开篇将可浏览渲染、接触物理与可动作模拟的验收分开，导出未改变该分工。

### [Magistral Medium/Small 1.2](https://docs.mistral.ai/resources/release-notes/2025-09-17-magistral-1-2-multimodal-reasoning-release)

09-17 changelog 公开 2509 API 身份与 128k 上下文，09-18 的产品页和 Small 生命周期各自另记。[Small 作者卡](https://huggingface.co/mistralai/Magistral-Small-2509) 说明新 vision encoder、专用思考 token、40k 后质量可能降；[作者 GGUF 变体](https://huggingface.co/mistralai/Magistral-Small-2509-GGUF) 不附视觉 encoder。长上下文 cap 不能充当每长度的效果证明，Small 的工件也不能代 Medium 权重许可；本窗没有新训练方法或独立的视觉 benchmark。

### [PeCL token-level 记忆与隐私假设](https://arxiv.org/html/2509.12958v1)

Method 引入依据输入配置的局部保护，引用 Gaussian 机制却未闭合相邻输入上的选择分布与跨轮累计预算。实验 T1–2 的保留/迁移表现不能授隐私保证。保留公开的实验范围，待作者给等价的完整选择机制、统一邻接预算和跨轮组合说明再采用。

### [Reversible Deep Equilibrium Models](https://arxiv.org/html/2509.12917v1)

§2.3 与 §3 Eq5/6、Algorithm1 足以恢复有限计算图，Theorem3.1 另在固定输入、0<k<1 的收缩条件和 `0<β<2/(1+k)` 给收敛充分条件。β≠1 才能反算，近 1 会放大浮点误差；少保存的是跨轮工作集，仍需重算。§4.1 T1 169M 的 Wikitext-103 是 8 次对 DEQ-Transformer 的 30 次，ppl 20.7 对 24.2，不等墙钟；§5.2 明说仍可能比显式模型慢。Ch17 在 HRM 的信用跨度和截断实验之间写入一段，由独立复核读回。

### [Sakana robust-kbench 纠正](https://sakana.ai/ai-cuda-engineer-update/)

作者文章原日戳为 09-17 00:00 日本时间，即北京 09-16 23:00。原文称早期评估资格不成立，报告平均 3.13× 更正为 1.49×，并公布 [robust-kbench](https://github.com/SakanaAI/robust-kbench)；[精确 v1](https://arxiv.org/html/2509.14279v1) §3–4 给出原任务 population 的重审和守方正确性/计时边界。修正前后评估人口不完全同一，不能把差归为某个单机制或不同模型、设备的普遍速度。Ch66「Kernel Benchmark 必须先闭合 Correctness Identity」已有 evaluator 与候选分权、同 EvalSpec 资格与物理校验。

### [Transformers 4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2)

09-17 GitHub release，09-19 同版 PyPI。相邻 tag 的 [五项补丁](https://github.com/huggingface/transformers/compare/v4.56.1...v4.56.2.patch) 中四项改变行为、一项只升版本。#40786 让 feature/image/video processor 逐文件解析旧新配置名，#40819 映射 JetMoE 的 head_dim 和 kv_channels，#40824 修 get_decoder 的 base model 返回及同类对象递归，#40766 避开 Emu3 词表内整数 dtype 的错误转换。范围限这几个配置、测试和加载路径，未验证整个多进程或位置编码支持面。

### [TensorRT-LLM 1.1 RC 执行边界](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc5)

09-15 [rc2.post2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2.post2) 的 #7581、#7423、#7598 分别涉及 FP8 Context MLA、WideEP block-wise FP8 和 combine 选择。09-17 rc5 包、09-18 正式 release，#6843 加多模态 chunked Prefill，#7477 加具体 FP8 MLA Prefill 路径；#7616 因精度问题禁特定 Qwen3 DeepGEMM 子层，#7615 是 SM89 非连续输入的具体修正。发布路径各自有明确设备/布局约束，Ch49 既有模型到 kernel admission 和数值回退取舍。

### [Ask-to-Clarify](https://arxiv.org/html/2509.15061v1)

§III Fig2/3：先用模拟对话调整 VLM 语言部分，后冻结 VLM、由示范训练 diffusion expert。推理先澄清、回填指令并用当前观测核目标，然后才接动作或拒绝。§IV Table I 基线已得正确指令，不能当相同输入分数；xArm7 的桌面任务只支持有限闭环。Ch26「从动作建议到有状态的安全提交」已有候选歧义、澄清/动作权限分离，保特定路径证据。

### [Beyond the high score：Prosocial ability profiles](https://arxiv.org/html/2509.14485v1)

§3.2–3.3 Eq3–7、Fig2/3 与 §4 在 Melting Pot 的场景需求标注上拟合分级模型，联合能力乘积是明示的不可补偿结构，不能从预测精度证明真实能力以该形式合成。少数标签稀疏或重叠，各 assessor 对若干 submission 均弱，Fig3 仅报告拟合足够的人口。Ch66「Benchmark 相关性应分解共同构念与生态噪声」已有构念、题目支持和模型群体边界。

### [FlashInfer 0.4.0rc0/rc1](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc0...v0.4.0rc1)

09-18 rc0、09-19 rc1 以 PyPI 工件定日。从 GA 到 rc0 的 [45 项补丁](https://github.com/flashinfer-ai/flashinfer/compare/v0.3.1...v0.4.0rc0.patch) 里，#1661 分开滑窗外的 tile 计算和 merge barrier 修正，#1675 的 fixed split size 受 FA2 和 tensor-core decode 限制，CUDA Graph 可选择关 split-KV。其后 9 项的 #1695 加 CuTe DSL GEMM+two-shot AllReduce，原始对照代码采用 SM100 multimem，矩阵尺寸及组大小有约束；#1710/#1715 是特定 SM120/121 和非 SM90 XQA 的用例跳过。运行支持和端到端性能须用单独证据。

### [NVIDIA Dynamo 0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0)

官方 release UTC 09-18 22:47:28 即北京 09-19。#2756/#2740/#2800 把可靠传递、index snapshot/restore 和 warm restart 拼接；#2158/#2500 明示取消贯穿请求和 Python context，#2590/#2698 是连接/关闭的另两项处理。Ch52 State/Events Path 和 failure 已区分索引、实际 KV 与请求 owner。版本变化未证明故障恰一次、无中断或先前端到端请求可继续。

### [DeepSpeed 0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6)

release #7421 配套 PR 的 unit-test 参数包括 stage1/2 和 BF16 Adam，审阅中也显出搬走张量不等实际归还所有 allocator 字节；工程边界是支持状态、存放设备、内存与 reload 后数值。#7525 的 ZeRO3 mismatch detection 与 #7548 的 Z1/2 gradient buffer access 分开。Ch39「Offload 把状态放到更慢层级」已有具体 state owner 与传输代价。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。相合原件到达后定点重开。

- arXiv 单日材料受限。Famas `2509.13782v1`、TENET `2509.13765v1`、CAMPUS `2509.13790v1` 的现有联合界为 09-18～19，周内有界但不足以填写精确公开日。匹配 ID 的 New 日榜或带日首方全文可逐项解锁。09-18 的历史 archive 回包超时，09-19 HTTP 429 后停止。`2509.15248v1` 的有效联合界跨到下一周，需要同样的精确声明。可见偏移、原列表和范围处置见 [论文差额](./_sources/PAPER_DELTA.md#版次日期冲突和排除)。
- Fluid `2509.11106v1` 08-26 修改及早期 forum 信号沿 09-17 Daily，已有 09-16 Ai2 Blog/同日 arXiv，但 forum 初始公开字段与原版正文未得。只在能恢复首公开历史权限与带日精确原件，或具体的新修订工件时恢复；日报另有 ToMA/PoPE 等具名日期冲突，逐项按 [原入口](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点) 处理。
- PeCL `2509.12958v1` 维持端到端隐私命题争议，需精确邻接/选择机制和组合证明，不授隐私保证或 Books。
- Physical Intelligence 历史 Blog 继续停止。Reflection、EverMind 的当前目录无法提供 09-14～20 的可读历史切片。现有证据只够报告上述已核日期和范围，取得相合官方历史归档或具名同期正文才恢复。Tencent Hunyuan 全源依用户 Stop。
- Meta、Seed、Qwen、Z.ai、Baidu、MiniMax 等日级历史档、媒体/出版原件与中心争议按原日具体对象及停止位置继承，详 [来源和各日 §5](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。当前缺失的正面事实不进候选、Books 或无遗漏断言。

窗外线索：09-22 `CoopQ`、`VLAC`、`BaseReward`、`MANZANO`、`RPG` 等，09-23 另有 `FESTA`、`seqBench`、`SWE-bench Pro` 等 27 个精确角色，详 [日期索引](./_sources/EXACT_SOURCE_INDEX.json)。定点交下一周和相应已存 Daily。

## 6. 复核

复核者：`/root`，独立于正文和 Ch17 作者 `/root/weekly_org`。
结论：通过

核对七份日证实际周界、440 个原身份与停点，逐项复核 14 个周级家族的公开事件、精确依据、反证与 Books 处置。抽检研究范围、无独立机制、重复论文、早稿争议和安全排除。Sakana 正文的日本时间元数据落实到北京 09-16，采用的是评估纠正及可信裁决范围。PeCL 的中心证明缺口与良性对照分离，未进入 Books。Famas、TENET、CAMPUS 的跨日区间不当确日，Fluid 的 arXiv 与早期论坛身份保持分责。精确 release 确认 SGLang 三项适配、两个 FlashInfer 比较、4 个 Transformers 行为变化、TensorRT-LLM 两支与 Dynamo 恢复组件的实际边界。RC、版本号、基准及发行工件各自有效。

按 RevDEQ v1 Eq5–6 与 Theorem3.1 核对实际 Ch17 只新增一段、HRM 与截断信号两侧衔接及重算/浮点边界。非作者 PRE 与实际 POST 均通过，索引 `3ae20dfe2bc30890ad0350304bed214dea686f4d` 保持运行前状态。V3、Markdown 链接／锚点及工作区和索引的差异检查通过。
