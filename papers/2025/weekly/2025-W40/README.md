# Weekly Research — 2025-W40

**规范：** V3
**窗口：** 2025-09-28 ～ 2025-10-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:08:49+08:00

## 1. 结论

LoRA 在受控训练中出现更高秩仍不能填补的大 batch loss 差距，Ch30 纳入按有效 batch 与更新预算复验的做法。RLP 对自行采样的 thought 按下一 token 的预测增益评分，组内中心化消去共同的 EMA 项，只更新 thought 的策略梯度。Ch28 补入原始预测分数、组内信用和训练目标的区别。vLLM 0.11.0 退出 V0，并同时披露异步调度的正确性风险。多份扩散生成研究分别调整重算支持、块状态与音视频采样的同步，不能互换这些抽象或合并成一个速度指标。

七份 Daily 的 366 个候选表行对应 365 个原始材料身份。同身份的已验日级证据和 Books 范围直接复用。周级独立新增命题或版本事件为 43 个家族，深入完成 9 项、标准完成 34 项。Books 整合 2 项、已有覆盖 37 项、仅报告 4 项。整周独立复核待汇总。[Daily 来源和复核](./_sources/DAILY_REUSE.md) [旧稿原件](./_sources/LEGACY_2040758.txt)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 10-02, 10-03, 10-04 依原 §5 的具体外部保留。 |
| SRC-ANTHROPIC | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-GOOGLE-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-28, 09-29, 09-30, 10-02, 10-03, 10-04 依原 §5 的具体外部保留。 |
| SRC-META-AI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-28, 09-29, 09-30, 10-01, 10-02, 10-03, 10-04 依原 §5 的具体外部保留。 |
| SRC-QWEN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-30, 10-01, 10-02, 10-04 依原 §5 的具体外部保留。 |
| SRC-DEEPSEEK | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-MOONSHOT | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 全源 Stop，仅按用户明确恢复的范围重开。 |
| SRC-ZAI | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-28, 09-29, 09-30, 10-01, 10-02, 10-03, 10-04 依原 §5 的具体外部保留。 |
| SRC-BYTEDANCE-SEED | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-29, 10-02 依原 §5 的具体外部保留。 |
| SRC-BAIDU-ERNIE | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 已检查 | 范围限对应日的实际主题及停止位置。 |
| SRC-XIAOMI-MIMO | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-29, 09-30, 10-03, 10-04 依原 §5 的具体外部保留。 |
| SRC-MINIMAX | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 | 受阻 | 窗口中 09-28, 09-29, 09-30, 10-01, 10-02, 10-03, 10-04 依原 §5 的具体外部保留。 |
| SRC-ARXIV | 沿 [七份 Daily 的原入口和日期矩阵](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)。 按旧稿 ID、Daily 具名日期差额定点核 [精确 v1 与 New/Replacement](./_sources/PAPER_DELTA.md)。 | 受阻 | 日级原件按实际覆盖复用，10-01～03 New 日榜与锁定的同 DOI 联合界只用于具名差额。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-09 融资 → 10-24；[发布日志](https://docs.mistral.ai/resources/release-notes) 09-17 Magistral 1.2 → 12-02 Mistral Large 3。 | 已检查 | 可见段无适用的当周技术更新。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 历史列表不足，另读 [Research 第 54 偏移](https://allenai.org/research?o=54) 从 09-16 Fluid 到 10-01 DataVoyager、10-08 Asta 引文。 | 受阻 | 10-01 原发布限科学数据产品。12-08 加写公开可用及其他政策，不回填当周。Papers 尚缺发布历史切片或当周具名论文。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 与 11-25 邻接；[Blog](https://bfl.ai/blog) 的日期字段包含 09-25 Adobe 集成和后续 10 月条目。 | 已检查 | 09-25 属 W39，按本窗可见技术范围停止。 |
| SRC-PHYSICAL-INTELLIGENCE | [原机构 Blog](https://www.pi.website/blog) 早期 429 的实际停止沿 [W38 记录](../2025-W38/_sources/WEEKLY_ORG.md)，未发新请求。 | 受阻 | 等获准可读的 09-28～10-04 原目录或具名有日的原文。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-16 Marble → 10-16 RTFM。 | 已检查 | 两端属于前后窗。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 → 2026-07-26。 | 已检查 | 原目录无当窗技术事件。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[News](https://reflection.ai/news) 可见目录停点晚于本窗，已知作者 08-09 正文不覆盖本周。 | 受阻 | 待可读的当周历史官方档或带日具体正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 已知公开启动日期 2026-03-10。 | 不适用 | 本窗在公开启动之前。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-26 Manifolds → 09-29 LoRA → 10-27 On-Policy Distillation；[News](https://thinkingmachines.ai/news/) 另有 10-01 Tinker。 | 已检查 | 研究对照和训练服务接口分别算家族，beta 不作为 GA。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 Environments Program；具名查 [RL Compositionality](https://github.com/PRIME-RL/RL-Compositionality) 对应论文。 | 已检查 | 窗内作者工件按精确论文命题，不能把现存 README 当新增运营。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 09-25 ShinkaEvolve、10-03 大和证券合作的英日公告 → 10-16 ShinkaEvolve 案例。 | 已检查 | 10-03 合作公告没公开训练或验收机制，关闭。09-25 项先在 W39。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构首次已证公开 2026-05。 | 不适用 | 早于实际公开启动。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早已证 2025-12-01，[Publications](https://www.mindlab.im/publications) 起点更晚。 | 不适用 | 当周早于已有成立公开证据。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 和 [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 已见原列表；[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) v1.0.3 07-30 → v1.0.4 10-13。 | 已检查 | 无当周分发的重要变化，停于已发布版本。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 09-30 [LoCoMo 说明](https://evermind.ai/blogs/everos-hits-sota-performance-on-locomo)，细读原评分口径与页面后来更新。 | 已检查 | 只保 09-30 原作者的相对评价口径。92.3%/图 92.36 为 GPT-4.1-mini、LLM judge；各表行评测设置不相同，94.61 及 best-of-three 属后续 doc。未见可复核新增记忆机制。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 → 10-14、[Blog](https://metr.org/blog/) 08-12 → 10-23、[Notes](https://metr.org/notes/) 08-22 → 10-06。 | 已检查 | 三条历史目录可见边界内无目标事件；10-06 后窗。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条；[第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。08-07 [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) → 10-16 [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0)。 分发 08-06 [2.8.0](https://pypi.org/pypi/torch/2.8.0/json) → 10-15 [2.9.0](https://pypi.org/pypi/torch/2.9.0/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。08-13 [core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) → 10-03 [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) → 10-08 [core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0)。 分发 09-22 [0.15.0rc5](https://pypi.org/pypi/megatron-core/0.15.0rc5/json) → 09-29 [0.15.0rc6](https://pypi.org/pypi/megatron-core/0.15.0rc6/json) → 10-06 [0.15.0rc7](https://pypi.org/pypi/megatron-core/0.15.0rc7/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。09-20 [v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) → 10-08 [v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0)。 分发 09-20 [0.17.6](https://pypi.org/pypi/deepspeed/0.17.6/json) → 10-08 [0.18.0](https://pypi.org/pypi/deepspeed/0.18.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。07-24 [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) → 10-15 [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0)。 分发 07-24 [0.5.0](https://pypi.org/pypi/verl/0.5.0/json) → 10-16 [0.6.0](https://pypi.org/pypi/verl/0.6.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。09-13 [v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) → 10-03 [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) → 11-19 [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1)。 分发 09-14 [0.10.2](https://pypi.org/pypi/vllm/0.10.2/json) → 10-04 [0.11.0](https://pypi.org/pypi/vllm/0.11.0/json) → 11-19 [0.11.1](https://pypi.org/pypi/vllm/0.11.1/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。09-12 [v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) → 10-07 [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3)。 分发 09-15 [0.5.3rc0](https://pypi.org/pypi/sglang/0.5.3rc0/json) → 10-06 [0.5.3rc2](https://pypi.org/pypi/sglang/0.5.3rc2/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。07-31 [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) → 10-21 [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0)。 分发 07-31 [3.4.0](https://pypi.org/pypi/triton/3.4.0/json) → 10-14 [3.5.0](https://pypi.org/pypi/triton/3.5.0/json)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-FLASHINFER | [第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 条；[第 34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 条。09-05 [v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) → 10-08 [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008)。 分发 09-26 [0.3.1.post1](https://pypi.org/pypi/flashinfer-python/0.3.1.post1/json) → 10-03 [0.4.0rc4](https://pypi.org/pypi/flashinfer-python/0.4.0rc4/json) → 10-09 [0.4.0](https://pypi.org/pypi/flashinfer-python/0.4.0/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。10-07 [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1)。 分发 09-06 [2.28.3](https://pypi.org/pypi/nvidia-nccl-cu12/2.28.3/json) → 10-22 [2.28.7](https://pypi.org/pypi/nvidia-nccl-cu12/2.28.7/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条。09-17 [v4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2) → 10-04 [v4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0) → 10-14 [v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1)。 分发 09-19 [4.56.2](https://pypi.org/pypi/transformers/4.56.2/json) → 10-04 [4.57.0](https://pypi.org/pypi/transformers/4.57.0/json) → 10-14 [4.57.1](https://pypi.org/pypi/transformers/4.57.1/json)。 | 已检查 | 重点版本与实际差分见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。09-15 [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) → 10-20 [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。09-20 [ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) → 10-11 [ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0)。 分发 09-20 [2.49.2](https://pypi.org/pypi/ray/2.49.2/json) → 10-11 [2.50.0](https://pypi.org/pypi/ray/2.50.0/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。06-19 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) → 11-15 [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| SRC-TENSORRT-LLM | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条。09-24 [v1.0.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0) → 09-30 [v1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) → 10-14 [v1.2.0rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0.post1)。 分发 09-24 [1.0.0](https://pypi.org/pypi/tensorrt-llm/1.0.0/json) → 09-30 [1.2.0rc0](https://pypi.org/pypi/tensorrt-llm/1.2.0rc0/json) → 10-22 [1.2.0rc1](https://pypi.org/pypi/tensorrt-llm/1.2.0rc1/json)。 | 已检查 | 发布、包体与合并各有日期，具名证据见 [工程原件](./_sources/WEEKLY_PROJECTS.md)。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。09-19 [v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) → 10-14 [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1)。 | 已检查 | 日期、版本和页面止点见 [官方时间字段](./_sources/RELEASE_RANGE.json)。 |
| SRC-OPENREVIEW | 仅沿 [08-08、09 Daily 的论坛/出版触发](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点)定点核原对象。 | 受阻 | 保每日实际缺失字段和早稿角色；只处理具名身份。 |
| 补检：[Internet Archive](https://archive.org/wayback/available) | 10-01/02/03 及窗外 10-06 四份官方 cs/new 历史正文，具名 New 与 Replacement 见 [日期来源](./_sources/PAPER_DELTA.md)。 | 已检查 | 09-29/30 现存 availability 本身不给正文；只用精确 DOI 解决指定日期。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 旧稿具体差额四十份同 DOI 与 v1 元数据，见 [原字段](./_sources/EXACT_DATACITE.json.gz)。 | 已检查 | 按同日包线填入；不把登记时点当全球首公开。 |
| 表外：[NVIDIA ADLR](https://research.nvidia.com/labs/adlr/RLP/) | 读取有日期 09-30 的 RLP 原发布和 10-03 精确 v1，角色不同同家族。 | 已检查 | 只对声明的 baseline 与作者操作核。 |
| 表外：[MinerU](https://opendatalab.github.io/MinerU/zh/reference/changelog/) | 只核 09-19 权重、09-26 技术稿与 09-29 arXiv 的 date role。 | 已检查 | 09-29 发现同核心正文重发；未验证新的独立改动。 |
| 表外：[EvalSys MCPMark](https://github.com/eval-sys/mcpmark/releases/tag/v1.2.0) | 只查 v1.2.0 09-20 先工件和 09-30 论文榜。 | 已检查 | 评价口径随场景，限良性具名证据。 |
| 表外：[ACP官方规范](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[SafeSearch原作者项目](https://github.com/jianshuod/SafeSearch) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[GTO原作者项目](https://github.com/hsj576/GTO) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[LLaVA-OneVision原作者项目](https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[EOSER/ASS/CJ-GRPO原代码](https://github.com/yjyddq/EOSER-ASS-RL) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[具名作者代码日期出口](https://github.com/shijxcs/meft) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[EasySteer](https://github.com/ZJU-REAL/EasySteer) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[FireRedTTS2](https://github.com/FireRedTeam/FireRedTTS2) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 补检：[Web主题搜索](https://www.google.com/) | 沿 [原 09-28 日窗](./_sources/DAILY_REUSE.md#2025-09-28), [原 10-02 日窗](./_sources/DAILY_REUSE.md#2025-10-02) 的具名询证、实际入口及止点。 | 检索受限 | 原日判断仅限所链材料。 |
| 表外：[PMLR](https://proceedings.mlr.press/v305/bendikas25a.html) | 沿 [原 09-30 日窗](./_sources/DAILY_REUSE.md#2025-09-30) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[OpenAI Status](https://status.openai.com/incidents/01K6KAAN7WXN69E8JET8PYB0D5/write-up) | 沿 [原 10-02 日窗](./_sources/DAILY_REUSE.md#2025-10-02) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[同身份作者与出版页](https://avinkumarut.github.io/publications/) | 沿 [原 10-02 日窗](./_sources/DAILY_REUSE.md#2025-10-02) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[CEUR](https://ceur-ws.org/Vol-4094/) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[ACL Anthology](https://aclanthology.org/2025.starsem-1.24/) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[IEEE / Crossref](https://ieeexplore.ieee.org/) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[Springer AIR](https://link.springer.com/article/10.1007/s10462-026-11657-9) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[AIMLSystems / VALE](https://www.aimlsystems.org/2025/accepted-posters/) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 补检：[Hugging Face作者制品](https://huggingface.co/datasets/LGAI-DILab/ReTabAD) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[IEEE ICASSP](https://doi.org/10.1109/icassp55912.2026.11462157) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[ACM CIKM](https://doi.org/10.1145/3746252.3761583) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[EZKL](https://docs.ezkl.xyz/) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[Zenodo](https://zenodo.org/doi/10.5281/zenodo.17240351) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[IEEE QoMEX](https://doi.org/10.1109/QoMEX65720.2025.11219984) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[IEEE ASAP](https://doi.org/10.1109/ASAP65064.2025.00043) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |
| 表外：[Cornell eCommons](https://ecommons.cornell.edu/entities/publication/88a5f379-30b9-4993-9b0d-6560adfa5af5) | 沿 [原 10-03 日窗](./_sources/DAILY_REUSE.md#2025-10-03) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[OpenAI Academy FOIA](https://academy.openai.com/public/resources/managing-foia-requests-with-custom-gpts-2025-10-04) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[TeLLMe旧官方v1](https://arxiv.org/abs/2504.16266v1) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[AIES出版方](https://ojs.aaai.org/index.php/AIES/article/view/36605) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[IndiCASA作者news](https://tensorteen.github.io/news/) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[ASRU官方议程](https://2025.ieeeasru.org/program/technical-program-schedule/) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[U-LAG作者页](https://anujithm.github.io/) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[Frames作者出版行](https://hadiasghari.com/publications.html) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 已检查 | 原日判断仅限所链材料。 |
| 表外：[UCSC eScholarship](https://escholarship.org/uc/item/16p9s8g2) | 沿 [原 10-04 日窗](./_sources/DAILY_REUSE.md#2025-10-04) 的具名询证、实际入口及止点。 | 受阻 | 原日判断仅限所链材料。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EPO](https://arxiv.org/html/2509.22576v1) | 2025-09-29 | 在多轮任务把熵塌缩与扩张分阶段检查，熵项平滑不替结果奖励。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md) |
| [LoRA Without Regret](https://thinkingmachines.ai/blog/lora/) | 2025-09-29 | 有效 batch 扩张可能造成无法靠提高 rank 消除的差距，容量与优化条件需要分开验收。 3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间) |
| [Quantile Advantage Estimation](https://arxiv.org/html/2509.22611v1) | 2025-09-29 | 在同一 prompt 内改用组内二元奖励的经验分位基线，重分正负更新以缓和过高熵阶段。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [StableToken](https://arxiv.org/html/2509.22220v1) | 2025-09-29 | 多分支对有噪/干净视图共同约束离散语义，可区分 token 漂移、识别和下游稳健性。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Constrained distillation](https://arxiv.org/html/2509.22921v1) | 2025-09-30 | 把教师 KL 约束显式纳入策略状态，目标回报与贴近教师分开管理。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [DataMind generalist data analysis](https://arxiv.org/html/2509.25084v1) | 2025-09-30 | 结构化文件的查询、执行和答案独立验收，训练合成的工具轨迹可观察。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [GRPO-MA](https://arxiv.org/html/2509.24494v1) | 2025-09-30 | 同 thought 分多 answer，把共享前缀信用和各答案的信用分成两个可估统计量。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Joint sample/token pruning for SFT](https://arxiv.org/html/2509.23873v1) | 2025-09-30 | 在同预算内同时控制去掉的样本和训练 token，把 mask 选择与吞吐归因分开。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Multiplayer Nash Preference Optimization](https://arxiv.org/html/2509.23102v1) | 2025-09-30 | 对一组历史策略定义平均偏好与可检验博弈 gap，逐轮对手群的变化成为状态。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [NVIDIA RLP](https://research.nvidia.com/labs/adlr/RLP/) | 2025-09-30 | 预训练引入以预测下一 token 的增益作 dense reward，将探索动作与原本的语言建模目标接在同一输入流。 2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#从固定-objective-到-feedback-guided-self-supervised-update) |
| [RL 的组合技能受控检验](https://arxiv.org/html/2509.25123v1) | 2025-09-30 | 按原子技能与组合难度分层，区分 reranking 与学会新的组合规则。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [ROVER](https://arxiv.org/html/2509.24981v1) | 2025-09-30 | 用固定随机策略的价值对候选排序，再权衡择优与答案多样性。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md) |
| [SANA-Video](https://arxiv.org/html/2509.24695v1) | 2025-09-30 | 按生成块更新因果线性注意力摘要，局部 Mix-FFN 的历史缓冲各自保留。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [SLA sparse-linear attention](https://arxiv.org/html/2509.24006v1) | 2025-09-30 | 让高权重块走稀疏 softmax，分布在多处的剩余信号走可微低秩路径并重新微调。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Semantic-space exploration in RLVR](https://arxiv.org/html/2509.23808v1) | 2025-09-30 | 对比 token 熵与表征 effective rank，再用两类轨迹聚合调节奖励。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Sequential Diffusion Language Models](https://arxiv.org/html/2509.24007v1) | 2025-09-30 | 将组内并行的扩散采样与组内/组间可见性、单调提交时钟带回同一训练掩码。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Socratic-Zero](https://arxiv.org/html/2509.24726v1) | 2025-09-30 | 先验证生成问题与求解反馈条件，再比较 solver/proposer 的交替学习。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [SparseD](https://arxiv.org/html/2509.24014v1) | 2025-09-30 | 先用早期全注意力构造重要性，再在后续扩散步复用稀疏支持，遮蔽变化仍按任务验收。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Specialization after Generalization](https://arxiv.org/html/2509.24510v1) | 2025-09-30 | 用控制过的邻域表示检查局部测试时学习何时优于全局拟合。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [TensorRT-LLM 1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) | 2025-09-30 | 双模型推测的 overlap、context-parallel KV 转发与 tuner cache 分属调度、状态和验证。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Tool-Light](https://arxiv.org/html/2509.23285v1) | 2025-09-30 | 按工具步骤和文本位置的熵门选择分枝，再分别保留监督构造与自生偏好学习。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [VideoScore2](https://arxiv.org/html/2509.22799v1) | 2025-09-30 | 将可见缺陷、提示对齐、视频视觉质量拆开，检查点分数与成对偏好用不同验收。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [d²Cache](https://arxiv.org/html/2509.23094v1) | 2025-09-30 | 离散扩散同一序列的重算位置分两阶段提议，已固定 token 的 KV 仍需按影响范围检查。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AgentDebug](https://arxiv.org/html/2509.25370v1) | 2025-10-01 | 以可标注最早关键错误连接观察、模块归因和随后反馈，避免仅按终态评价。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Attention as a Compass](https://arxiv.org/html/2509.26628v1) | 2025-10-01 | 用受测步骤的重要性信号安排 tree branching，和过程监督、异步采样资格分开。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Dragon Hatchling（BDH）](https://arxiv.org/html/2509.26507v1) | 2025-10-01 | 显式区分局部边状态、固定权重和可张量化线性状态表示，稀疏激活的统计解释另验。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Knapsack RL](https://arxiv.org/html/2509.25849v1) | 2025-10-01 | 给同预算内不同题分配 rollout，按至少同时出现正负样本的机会估值。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [MixtureVitae](https://arxiv.org/html/2509.25531v1) | 2025-10-01 | 把来源许可标签、清理和拒收条件变成可追溯的数据构造属性，比较相近训练量的质量差。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [More Thought, Less Accuracy?](https://arxiv.org/html/2509.25848v1) | 2025-10-01 | 拆早期决定、完整推理和图像重新提供三组，发现更多生成有时丢失视觉线索。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Muon tail associative memory](https://arxiv.org/html/2509.26030v1) | 2025-10-01 | 从关联记忆的参数更新谱解释长尾类别的学习差，边界是声明任务与梯度几何。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Regression Language Models for Code](https://arxiv.org/html/2509.26476v1) | 2025-10-01 | 把程序作为组合输入预测独立数值测量，用标签尺度和执行环境重验预测。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测代码表征与数值预测接口 |
| [Tinker private beta 与 Cookbook](https://thinkingmachines.ai/news/announcing-tinker/) | 2025-10-01 | 受邀使用低层训练和采样接口，用户控制算法/数据，基础设施承担资源调度与恢复。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：beta 接入与训练服务职责 |
| [Vision-Zero](https://arxiv.org/html/2509.25541v1) | 2025-10-01 | 交替 self-play 与 verifier RL，使题目难度与响应资格不完全受同模型平衡限制。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [dParallel](https://arxiv.org/html/2509.26488v1) | 2025-10-01 | 保持逐步扩散轨迹的目标，给原先逐步才敢提交的位置学习同时提高置信。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AlphaRL：RL 参数动态的可预测性](https://arxiv.org/html/2510.00553v1) | 2025-10-02 | 从早期系列 checkpoint 提议更新方向，在量尺和真实继续训练之间验收加速。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) |
| [GEM](https://arxiv.org/html/2510.01051v1) | 2025-10-02 | 环境把 step、dense 回报、终止和 autoreset 做为明确合同，RL 算法必须消费相同角色。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [TOUCAN](https://arxiv.org/html/2510.01179v1) | 2025-10-02 | 用实际工具接口约束任务合成、轨迹筛选和结果校验，分别记录规模与选入数据。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [FlashInfer 0.4.0rc4](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc3...v0.4.0rc4.patch) | 2025-10-03 | 回归修复延伸到 Persistent reduce 和特定 FP4/安装场景，硬件与作用路径应单列。 2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Megatron-LM 25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) | 2025-10-03 | NVFP4 block 与 tensorwise FP8 recipe 开始消费已有 dot-product attention 精度开关。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：alpha 的依赖和初始化兼容性 |
| [Ovi](https://arxiv.org/html/2510.01284v1) | 2025-10-03 | 音频与视频的独立 latent backbone 通过双向交叉注意力和时间坐标缩放联合对齐。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Scaling Agents for Computer Use](https://arxiv.org/html/2510.02250v1) | 2025-10-03 | 用行为叙述选择多条 benign GUI 轨迹，比较动作级证据与静态截图评审。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [vLLM 0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) | 2025-10-03 | V0 完全退出，V1 默认图模式与 CPU KV 迁移边界改变，发布者披露 async scheduling 正确性限制。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md) |
| [Transformers 4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0) | 2025-10-04 | 连续批处理进入库的稳定接口，移除的生成策略另需要调用方迁移。 2 + 2 + 1 = 5 | 深入完成 | 仅报告：库版本生成接口和迁移范围 |

## 4. 证据与知识整合

复用 [Daily 的证据与 Books 结果](./_sources/DAILY_REUSE.md)，包括 DeepSeek-V3.2-Exp/DSA、Sora 2、SparseServe 与 Self-Forcing++ 各自按原身份和版本的实际证据。新增的周级事项如下。

### [EPO](https://arxiv.org/html/2509.22576v1)

§4.1–4.2 的 regularization／平滑与 §5 的 PPO、GRPO 基线分别可追。Table1 有改善也有退步，游戏过程与 rollout 策略选择依原人口，受测熵统计不能认证所有长轨迹更稳；历史参数、重复前向和真实任务验收需独立。Ch32 已分探索、有效样本和训练反馈。

### [LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)

官方 Methods 对各条件 sweep LR，Fig3 在 OpenThoughts3 10,000 子集上比较 LoRA 和 FullFT，batch 32 的差距随训练缩小，较大 batch 的差距仍在所测更高 rank 下存在。BA 参数化是解释候选。另有 Llama-3.1-8B 近参数量的 attention-only r256 对 MLP-only r128、Qwen3 MoE 与固定数学反馈对照；这些相对结果不变成统一 LoRA rank、学习率倍数或 RL 容量上限。Ch30 L200 的唯一增量已通过独立 POST。

### [Quantile Advantage Estimation](https://arxiv.org/html/2509.22611v1)

§3–5、Fig1/4/6 同时观察 clip、概率分布和训练结果；与 DAPO 的 entropy spike 并非所有组和算子都有同源影响。理论 two-regime 和受测数学 RL 中的可控性依该基线及组成功率条件，采样/迭代预算与目标质量需落到同一训练配置核。Ch33 已分组内优势的尺度、稀疏回报和熵选择。

### [StableToken](https://arxiv.org/html/2509.22220v1)

§3–4 以主要干净、少数扰动的共享输入训练 consensus，再测不同扰动档 UED、下游 ASR 和音质。Table1 的 UED 限指定噪声/码本，低 token 编辑距离不推出各任务语义等价；对照与消融的训练人口和业务下游保持分开。Ch23 已分共享表征、噪声控制与独立消费者。

### [Constrained distillation](https://arxiv.org/html/2509.22921v1)

预设阈值约束 student/teacher divergence，基础任务回报有自己的角色。正文形式化状态增强与切换目标，Table1 的 GSM8K/Qwen2.5-1B 是受限验证，reasoning win rate、解答正确率和约束通过率需分别读。阈值满足未授训练分布外旧能力保持。Ch31 已保反馈、KL reference 与测量位置。

### [DataMind generalist data analysis](https://arxiv.org/html/2509.25084v1)

只取非科学场景中 §3–5 的表格求值、任务脚本与结果验证，数据样本、工具观察和最终结果分责。作者 Table1 的 DataMind 训练与外部基线的调用条件不齐，同等模型增益依受测脚手架与以代码作证的任务；代码生成并不自动使结果正确。Ch81 已有多步执行 artifact、测试和 effect 权限。

### [GRPO-MA](https://arxiv.org/html/2509.24494v1)

§4.1 Fig1/Eq3 每 thought 的同一任务奖励取平均再跨 thought 标准化，answer 则在全部 K×M 标准化。§4.2 的方差比较取决于独立和相关条件，§5 各模态实验含共享生成量和任务代价；不是多出一套独立奖励源，也不授所有任务低方差/更快。Ch33 已保共享前缀和下游分枝的信用/费用。

### [Joint sample/token pruning for SFT](https://arxiv.org/html/2509.23873v1)

§3–4.4 的选择/Q-Tuning 将样本级贡献与单条中 token pruning 合入训练，消融分别检查各删法及组合。减少受训位置是否减少实际张量、保持 prompt/context 的影响另验，不从选中比例算无条件吞吐。Ch29 已区分监督支持、分母和计算节省。

### [Multiplayer Nash Preference Optimization](https://arxiv.org/html/2509.23102v1)

§3 Eqs8–15 的 KL 正则对称游戏及混合近期策略在声明 support 与偏好假设下成立，前述 Nash 的性质和实训中的动态权重分开。Table1 是若干算法退化条件，不代表同数据泛胜；历史 checkpoint 驻留/采样、opponent 权重和 judge 误差都要验。Ch34 已覆盖非传递偏好和参考策略预算。

### [NVIDIA RLP](https://research.nvidia.com/labs/adlr/RLP/)

作者 09-30 原文与 [10-03 New #60 的 exact v1](https://arxiv.org/html/2510.01265v1) 同一机制。§2.1–2.4/Fig1/Eq7/Alg1 采样 thought，作观测 token 对数概率差。组内同一 no-think EMA 评分在中心化后消去，两个分数都停梯度，梯度只更新 thought token，此阶段没有普通 NTP loss；奖励不构成独立推理真值。§3/Table1 的 Qwen3-1.7B 加算等量 CPT 与共同后训练，比较取决于声明 FLOPs 和任务切片；不由同训练 token 推净节省。Ch28 新增原始增益、组内信用和实际学习目标的区分，已独立读回。

### [RL 的组合技能受控检验](https://arxiv.org/html/2509.25123v1)

§3–4 的受控字符串变换固定任务生成，Fig2/4/5 保难度与原子技能。简单题随 pass@k 加样略趋，组合同分布高难仍在训练之后出现差距；先无相关原子技能时 Countdown 迁移较弱。原样本/预算未揭示所有任务新的普遍能力，Ch33 已用样本支持和子任务可验证程度解释聚合指标。

### [ROVER](https://arxiv.org/html/2509.24981v1)

§3 明确随机续写估计与更新中的行为策略各自角色，支持高值候选并避免仅剩贪心模式。§4 的 Countdown/数学中要同时读 pass@1 和较大 k、每类采样以及表中不占优结果，不能推配方独立优于所有 RL。Ch32 已有 behavior/target 和探索支出分责。

### [SANA-Video](https://arxiv.org/html/2509.24695v1)

§3.3、Fig4/T1 的块内双向与块间因果可共存，固定 feature shape 下的长期 KV 汇总和局部卷积历史不随块数增加。§3.4 的视频 autoencoder 与 §4 速度/显存同时影响合计，不能从 constant 统计推无损检索、物理状态真实性或普遍服务速度。Ch24 现有块因果、可递推压缩状态和 commit 后返工取舍。

### [SLA sparse-linear attention](https://arxiv.org/html/2509.24006v1)

§3–5/Fig3–4 分析注意力强项与分散尾项，混合支路的计算及输出混合需适配现有层与 kernel。§6/T1 的 95% 是指定视频模型和分块的稀疏参数，不等全运算减少同比分量，微调、核实现和质量切片共同入账。Ch14 已分稀疏支持、近似归一化与独立计算代价。

### [Semantic-space exploration in RLVR](https://arxiv.org/html/2509.23808v1)

§3–6 表征指标受选层、样本集合与步段影响，Fig1 区分 token 统计与 hidden state ER；§6.3 分别去探索项或保留高回报项。其受测数学任务观察和消融支持分开消费两量，ER 未提供唯一语义多样性或 OOD 指标。Ch33 已按表征/输出分层验收探索及信用。

### [Sequential Diffusion Language Models](https://arxiv.org/html/2509.24007v1)

§3.2–3.4/Fig2 精确区分从噪声恢复与按序可见 token 的训练项；把重排后的联合输入画为三类 mask，推理再利用对应的顺序与并行解码。§4.3–4.4 的延迟/准确率依块大小、计划步数与模型，无法从架构推出所有长度或不改变目标分布。Ch24 已分训练条件、当前块近似与已提交历史。

### [Socratic-Zero](https://arxiv.org/html/2509.24726v1)

§3–4.4 的 teacher 反馈、求解与出题是相互作用的数据循环，原初始 SFT 和师模型消融影响生成支持；'data-free' 限人工新增标注的口径，不表示无 teacher/source 或从随机权重开始。保数学任务的约束、反馈费用和仅受测题型。Ch27 已分合成、验收、独立验证和人口反馈。

### [SparseD](https://arxiv.org/html/2509.24014v1)

§3.2–3.3/Fig2–3 固定支持来自早期步的 attention 分析；早切/去分量和 Table2 的敏感性表明调度成本与召回需要同验。Fig4/5 为单 RULER 样本延迟，不当生产吞吐。Ch24 的扩散步重算、筛选成本与回退已有相邻论点。

### [Specialization after Generalization](https://arxiv.org/html/2509.24510v1)

§3–5 的原/重建/概念坐标、局部邻域与随机 locality 对照分别解释 TTT，不混模型规模和数据规模。Table2 用不同学习人口，邻接度和表示误差会误导测试时选择，追加近邻、训练与回退全计费。Ch28 已分表示学习、局部适配与参数内化，原假设不当通用定理。

### [TensorRT-LLM 1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0)

本窗 RC 的实际 changelog 从 v1.1.0rc5 起。#7001 与 [#7651](https://github.com/NVIDIA/TensorRT-LLM/pull/7651) 明示 target/drafter 的角色及 overlap 路径，#7624 限 generation side CP 的异机 KV，#7738 提供 AutoTuner profiling cache 序列化/反序列化。归并原 cherry-pick 与分支差分，配置不同就需另验正确性、tactic 资格及实测收益。Ch49 中执行部署图、跨执行方 KV 状态和 tactic 缓存各已有章节。

### [Tool-Light](https://arxiv.org/html/2509.23285v1)

§4 Fig2–3 分支路径先生成多候选，再作 SFT 及多轮 self-evolved DPO；只采用读者可复核的普通数学/计算工具。Table2 的采样比例、迭代与正/负样本变化限制单机制归因。信息熵是选择代理，不授任意工具安全、可调用性或推理内容正确。Ch34 已区分候选来源、偏好标签和采样预算。

### [VideoScore2](https://arxiv.org/html/2509.22799v1)

§3–4.6 把视频描述、结构化评分和人评对接，Relaxed、exact point-score 及 pairwise 的分母不同，表格中的人机对齐随域变化。生成器、prompt population、标注和给出解释都会影响表现；可读文字保持为辅助审查。Ch66 已区分测量构念、evaluator 接口和独立人评。

### [d²Cache](https://arxiv.org/html/2509.23094v1)

§4.1 以 masked token 置信与局部已知位置密度挑重算位置，§4.2 从其余 token 以 attention rollout 找高影响点，其他 KV 用近似复用。Table1 与 §5.3 区分新增选择策略、模型、生成步和质量；双向条件继续变化，低漂移不保证缓存等价。Ch24 有按置信与演化状态重算的独立消费接口。

### [AgentDebug](https://arxiv.org/html/2509.25370v1)

§2–4/T1 以及 ALFWorld 和 WebShop 的 benign 样本把全对率和单步率分报。作者的关键错误标签、候选评判、提示与干预同时参与；对全部 24.3%／45.0% 的报数只限原人口，不授 causal root truth、实时权限或未知工作流可靠性。Ch81 已分步骤证据、诊断和可验证动作。

### [Attention as a Compass](https://arxiv.org/html/2509.26628v1)

§3.1–3.3/Fig3–5 的干预对比与 tree 选点支持有限预算策略，注意力高只提示某类步骤的相关，扰动不能唯一定位因果信用。§4/T1 的数学任务采样量、过程评分和 off-policy 距离应独立。Ch33 已分采样树、奖励信用及反馈时点。

### [Dragon Hatchling（BDH）](https://arxiv.org/html/2509.26507v1)

§2 局部图重加权和 §3 tensor-friendly 改写共享计算模型相关假设，§4–6 的容量/可解释性测量依模型族、数据和实验区间。稀疏/monosemantic 的图示不给真实神经机制或无损长上下文证书。Ch22 已分固定参数、递归工作集和可寻址历史。

### [Knapsack RL](https://arxiv.org/html/2509.25849v1)

§3–4 由当前成功率估计同组全对/全错导致的无更新，动态选择分配形状，不使错误概率或独立抽样假设成立。§5/T2 固定模型数学比较时仍算估计、重新碰到样本和评价预算；分布变动后旧分配需要校正。Ch33 已分有效组、可估答对率与训练采样。

### [MixtureVitae](https://arxiv.org/html/2509.25531v1)

§2 Fig1–2 分仓记录作者定义的许可及来源风险，再独立去重/质量/合成筛查。§3 Tab1 的 1.7B 任务与 token 量受数据构成影响，不能把质量差单因归为许可，也不从来源标签授法律证明。Ch27 已有原料 provenance、过滤和下游污染/质量分别验收。

### [More Thought, Less Accuracy?](https://arxiv.org/html/2509.25848v1)

§2–4 的早决／全程比较和视觉信息补救给到当前够不够看的反例，提示、再前向、训练改变同时有代价。VAPO 的 §4/T1 只证明某些基线、数学/视觉切片下的折中，不能把“模型遗忘”提升为神经机制。Ch23 已把视觉证据可见、读取和文本推理分责。

### [Muon tail associative memory](https://arxiv.org/html/2509.26030v1)

§2–4 的线性关联、长尾分布和多步收敛各有具体假设，head 与 tail 学习差需分开，160M NanoGPT 观察只是另一配置的旁证。没有由奇异值再平衡解任意语料的学习率、显存和墙钟，Ch28 既有更新几何与可消耗预算约束。

### [Regression Language Models for Code](https://arxiv.org/html/2509.26476v1)

§3–5 把现有预训练模型接 regression head，标签是程序/模型执行的时间、内存或其他指标。高层程序、IR、NAS 人口和环境标签各自受限，实际编译运行可推翻预测；不作任何漏洞推断或运行可替代证据。现有书稿已有 profiler/execution 各自真值，保回归实例。

### [Tinker private beta 与 Cookbook](https://thinkingmachines.ai/news/announcing-tinker/)

10-01 原告给出 forward_backward 和 sample，分布式训练资源、容错和基座共享由服务管理，Cookbook 公开配套实现。现有训练客户的案例不是同配置性能实验。其 GPU 分配、细粒度优化流程和恢复保证没有在这次公告中展开，12-12 GA 与图像输入另属后续。

### [Vision-Zero](https://arxiv.org/html/2509.25541v1)

精确 v1 §§3.1–3.2 Figures2–3 区分逻辑错误和感知错误，按截断推理长度反复测答，并观察示例中对视觉 token 的注意量。§4.2 与 Tables1–3 比较视觉锚点训练、提示和多次重新补图。推理继续对逻辑和视觉切片影响方向不同，注意力强度及原图再输入不能证明内部忘记的因果机制。重复输入、奖励标注和下游限制分别计费。Ch23 已区分视觉输入支持、读出和验收。

### [dParallel](https://arxiv.org/html/2509.26488v1)

§4.1–4.2/Fig2–3 的 Certainty-Forcing self-distillation 使用原轨迹教师逐步确定位置，训练与并行解码阈值共同决定位序和速度。Table1 的 256 序列与 block-remasking 限制其结论；置信度的原相关不保证新的并行采样对任意模型保真。Ch24 已分提交资格、并行和重采样预算。

### [AlphaRL：RL 参数动态的可预测性](https://arxiv.org/html/2510.00553v1)

§2–4 的 rank-1/Top 1% 更新贡献与预测打点分别验证，Fig3–6 和 Table1 是特定模型、子空间估计、任务上比较，不能写成普遍秩规律。§6 强调 RL 稳定性，需算拆解、额外评估与失败恢复。Ch35 已让验证门、来源权重和恢复检查状态单独承担决策。

### [GEM](https://arxiv.org/html/2510.01051v1)

§2.1–2.4/Fig2，异步 vector 化会让快慢任务先后复位，必须持有终止 observation 与下一 episode 内容。§3–4.3 的折扣、奖励/训练和数学工具对照限 toy 条件；换训练预算或 scorer 不能合成单一 throughput/胜率证据。Ch84 已分 environment state、agent policy 和结果回执。

### [TOUCAN](https://arxiv.org/html/2510.01179v1)

§3 Fig1–2 的时序接口及 §4 BFCL 的普通调用子集，保服务器版本、返回和任务分布；多模型出题和筛选改变有效人口，真实 MCP 服务器和工具可调用不等外部权限/任务完结。只采用良性数据验收，不使用面向可攻击环境的过程。Ch27 已保生成数据的验证及多重来源。

### [FlashInfer 0.4.0rc4](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc3...v0.4.0rc4.patch)

同日 PyPI 上传与 rc3→rc4 47 项代码做版本配对。补丁 1 包含 sink attention 变更及测试，第 38 项 #1826 在 Persistent reduce 的实际循环加 warp 同步，W38 #1661 有相邻但不同调用点。#1817 限 SM120 FP4 MoE，#1782 修 AOT 在无 nvcc 的包路径。Ch49 已有共享状态及 kernel 数值联验，实际性能由配置/负载证据决定。

### [Megatron-LM 25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1)

签名发布对应 [d339190](https://github.com/NVIDIA/Megatron-LM/commit/d33919011c7010e026d7c260d9d3016852cedcd2)。实际改动把 fp8_dot_product_attention 转传给 NVFP4BlockScaling 与 Float8CurrentScaling，代码门分别为 Transformer Engine 2.7.0.dev0 与 2.2.0.dev0 起。09-29 的 megatron-core rc6 只是 09-27 tag 的轮子分发，不把其中其它 27 项灌进 alpha 精度结论。

### [Ovi](https://arxiv.org/html/2510.01284v1)

Oct3 官方 New #74。§4 Figs1–2、§5 Ablations 把不同码率的轴通过缩放 RoPE 接到 paired cross-attention，音频的预训与视频初始化存在变化。原版短到约 5 秒，其 paired/非语音指标与少量注意力热图无法推出任意长同步；后续 10 秒版不回填。Ch24 已分模态独立噪声、对齐和最终采样。

### [Scaling Agents for Computer Use](https://arxiv.org/html/2510.02250v1)

§3/4、Figures3–4/T1–2 比较 OSWorld 361 任务、50/100 steps、同模型多样本或模型混合。叙述消费截图和输入行动，不拥有最终任务真值；受裁决上下文和每次抽样预算限制，成功率差不能全由 N 或框架分项归因。只用普通已授权客户端任务，Ch66 已分候选生成、验收器和选择预算。

### [vLLM 0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0)

发布原文移除 V0 engines、runner/executor 和旧注意力路径，#25444 默认 FULL_AND_PIECEWISE，但保只适用 PIECEWISE 的模型资格，#24251 等引入 LRU CPU offload 组件。官方明确 .10.2/.11.0 的异步调度在含 preemption 的部分情况下会产生错误输出，升级或启用需独立正确性检查。10-04 PyPI 是同版包，Ch50 已分 scheduler、物理 KV、backend 和版本失配。

### [Transformers 4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0)

原 release 的 Continuous batching 段区分将批处理用于评估、rollout 或作为服务，例子走 paged SDPA，支持 full 和 sliding-window 时还依 backend 与模型。#40495/#40518 分别移除 group/constrained beam search 旧策略，具体 Qwen3-Next/GDN 实现是本版本适配。10-04 官网和同日 PyPI 单记版本，不将用户换库后可操作性外推成所有生成/性能可比。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。只有具名新原件到达时定点重开。

- Daily §5 涉及的日级旧小时窗口、历史机构入口不完整、待同题/撤回原件及中心争议，按 [七个窗口及原入口](./_sources/DAILY_REUSE.md#原-daily-覆盖与停点) 继承各自状态。新增的日榜证据只解决有实际匹配的角色，例如 RLP 的 New；同栏其他未核 ID 不从该正例获批。Tencent Hunyuan 用户全源 Stop 继续有效。
- Physical Intelligence Blog 的此前限制入口继续停止；Reflection 和 Ai2 Papers 的当期历史段无可读原件。只在匹配 09-28～10-04 的可读官方原档或具名带日技术稿抵达时恢复对应入口。保留对可读 Research/News 段的有界实际判断。
- EverMind 09-30 自报 LoCoMo 的版本/判分口径不同，后续文档的分数不当同期证据。如果有冻结的 09-30 补充脚本、真实当时数据和相同判断器比较，再定点恢复这个作用域。MCPMark 09-20 旧工件与 09-30 研究正文的重复及非同人口比较按 [论文差额](./_sources/PAPER_DELTA.md#范围去重和纸证处置) 处理。
- 旧周稿 Self-Forcing++ 全文缺口已经由现行 10-04 Daily 的 exact v1 证据与独立审阅解决，复用原结论，不重发请求。`2512.02556` 正式版技术报告仅为后续周线索，不覆盖 DeepSeek-V3.2-Exp 的当周发布角色。

## 6. 复核

复核者：`/root`，独立于正文及 Ch28／Ch30 的作者 `/root/weekly_org`。
结论：通过

核实七份 Daily 的实际窗口、366 条原结果与 365 个键、周级发布入口和限制。复核 43 个周级家族的精确日期、采用命题、反侧及 Books 处置。用 10-01／02／03 官方档区分 Ovi、RLP 等的 arXiv 日，和作者更早完整技术报告、产品／工件分开。检查 FlashInfer 相邻 RC、vLLM 修改执行默认与厂方 preemption 警示、TRT 多 model/CP 路径、Transformers 生成接口。按可核通用技术、领域或安全退出、外部日期例外和同族分发抽检排除。纠正 More Thought, Less Accuracy? 的证据段为视觉错误切片、视觉锚点和补图对照。

按 LoRA 原 Fig3 继续验 batch 与 rank 的不同作用，按 RLP v1 Eq7/Algorithm1 核同组 EMA 项消去且只更新 thought。两处 Books 完成非作者 PRE 及实际 POST，逐段相邻差分核实。两处原索引对象 `14e46c374ca4a500e46f440b3a54eb265c662c33` 与 `2837561e770a267c49b6b16a90b32468d7e941cb` 保留。V3、140 处本地链接／锚点及工作区和索引差异检查通过。
