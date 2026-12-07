# Weekly Research — 2025-W31

**规范：** V3
**窗口：** 2025-07-27 ～ 2025-08-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:56:11+08:00

## 1. 结论

七份已验收 Daily 覆盖北京时间 07-27～08-02，复用 177 条原候选表行及 177 个家族键，沿用原证据、Books 与原日限制。周级审阅 14 个家族，深入 9 项、标准 5 项，均定位到已有具体论证。FlashInfer、Megatron、DeepSpeed、Transformers、SGLang 是既有家族的重要修订，不重复评分。14 项已通过独立复核。

分层 Cache 有独立的长度和设备兼容要求。MagiAttention 的掩码和通信确定性依赖具体配置。GMPO 与前周 GSPO 的部分概率比形式相同，差异在 clipping 单位。FLUX.1 Krea 提供了定向偏好后训练的工件和对照边界。

## 2. 来源覆盖

[七份 Daily 的窗口与原始状态](./_sources/DAILY_REUSE.md) · [机构周查](./_sources/WEEKLY_ORG.md) · [工程版本](./_sources/WEEKLY_PROJECTS.md) · [具名论文日期](./_sources/PAPER_DELTA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ANTHROPIC | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-GOOGLE-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-META-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-QWEN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-DEEPSEEK | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MOONSHOT | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-TENCENT-HUNYUAN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 混元全源及已经识别的同身份材料保留原停点，需用户明确恢复授权。 |
| SRC-ZAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MINIMAX | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ARXIV | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 07-22 生命周期评估 → 07-30 [Codestral 25.08](https://mistral.ai/news/codestral-25-08/) → 08-01 行业案例。核 [版本原日志](https://docs.mistral.ai/resources/release-note/2025-07-30-codestral-2508-release)。 | 已检查 | FIM 及 128k 既有，原文未给足独立机制、匹配工作负载或企业费用的可复现增量。卫星行业微调依领域应用定点关闭。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 未取得可定历史论文页；[Research 第 64～72 条](https://allenai.org/research?o=63) 07-22 Contextualized Evaluations → 08-12 MolmoAct。 | 受阻 | 新闻切片有效；旧 Papers 需可持续回查的日期切片或具名原文。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 和 [07-31 原公告](https://bfl.ai/blog/flux-1-krea-dev)，核 [联合作者技术稿](https://www.krea.ai/blog/flux-krea-open-source-release) 和原模型卡。 | 已检查 | 06-26 Kontext dev 与 07-31 生成模型的不同工件、任务和出处。可见目录不用于全面缺席判断。 |
| SRC-PHYSICAL-INTELLIGENCE | [博客](https://www.pi.website/blog) 目标历史直接请求 429，沿已核 05-28 Knowledge Insulation 正控；保实际列表停点。 | 受阻 | 需要本窗官方历史片或具名有日正文。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 可见 Research 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds。 | 已检查 | 限可见技术窗口，其他新闻与访谈为不同切片。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三条，2025-07-03 非技术更新 → 2026-07-26。 | 已检查 | 官方列表所见范围。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 结束在 08-09；[News](https://reflection.ai/news) 当前未到 07-27～08-02。 | 受阻 | 需更早官方目录或具名可定日原件。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见正式机构公开始于 2026-03-10。 | 不适用 | 目标窗早于机构公开。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 当前末项 09-10，[News](https://thinkingmachines.ai/news/) 末项 10-01。 | 受阻 | 缺本窗技术历史目录或具名首方原文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-10 [SYNTHETIC-2 traces](https://www.primeintellect.ai/blog/synthetic-2-release) → 08-27 Environments Hub 相邻。 | 已检查 | 当窗无可见单独技术事件。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-01 AB-MCTS 英日版本 → 07-29 Applied Team 成员访谈 → 08-14 Open House。 | 已检查 | 访谈和活动不提供新架构、对照或版本工件。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构公开见 2026-05；公开研究始于 2026-06。 | 不适用 | 早于机构公开。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 首端 2026-05-12；[Updates](https://www.mindlab.im/updates) 首端 2025-12-01，比照当期机构介绍。 | 不适用 | 早于已证机构入口节点。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 的 04-21 MAGI-1；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 可见无条目；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 05-28 1.0.2 → 07-30 1.0.3 → 09 月后继。 | 已检查 | 核 exact 1.0.2→1.0.3 差额，限定重叠 mask、mesh 与确定性路径。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 现可见日期止 09-30；EverOS Releases 止 2026-06-06。 | 受阻 | 需当期平台切片或可定日的正式原文。 |
| SRC-METR | [Research](https://metr.org/research/) 07-14 [域间 time horizon](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/) → 08-07 GPT-5；Updates 相邻 06-27→08-12，Notes 可见末项 08-22。 | 已检查 | 仅原列表可见范围，W29 方法、W32 GPT-5 按其原日。 |
| SRC-PYTORCH | [2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项，[v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。[PyPI torch](https://pypi.org/pypi/torch/json) 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项，[core_v0.13.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0) 07-26 → [core_v0.14.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3) 07-28 → [core_v0.14.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc4) 08-04。[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.13.0 07-26 → 0.14.0rc3 07-28 → 0.14.0rc4 08-04。 | 已检查 | 07-28 rc3 exact compare 21 补丁，其中多 microbatch size CUDA graph 机制和受限依赖测试另见 §4。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项，[v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) 07-08 → [v0.17.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3) 07-29 → [v0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.4) 08-01 → [v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) 08-21。[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.2 07-08 → 0.17.3 07-29 → 0.17.4 08-01 → 0.17.5 08-21。 | 已检查 | 0.17.3 Stage3 bucket bookkeeping 与 0.17.4 tiled logits loss 为两版的兼容变化。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项，[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。[PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项、[5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项，[v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) 07-25 → [v0.10.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1) 08-18。[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.0 07-25 → 0.10.1 08-19。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项，[v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) 06-25 → [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01 → [v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1) 08-24。[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.9.post4 07-26 → 0.4.9.post5 07-28 → 0.4.9.post6 07-29 → 0.4.10 07-31 → 0.4.10.post1 08-01 → 0.4.10.post2 08-03。 | 已检查 | 分开核 post4→post6 的 73 项、post6→0.4.10 的 36 项、0.4.10→post1 的 27 项。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。[PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | 3.4.0 分别核 warp specialization、布局与硬件依赖，不推不同 backend 的共同状态。 |
| SRC-FLASHINFER | [36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 项，[v0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1) 07-23 → [v0.2.9rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc2) 07-27 → [v0.2.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9) 08-05。[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.9rc1 07-24 → 0.2.9rc2 07-27 → 0.2.9 08-05。 | 已检查 | rc1→rc2 精确 14 份补丁，核 FA2 位移正确性、POD 重发与 MNNVL。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.6 07-16 → 2.27.7 08-05。 | 已检查 | [07-28 官方公告 #1793](https://github.com/NVIDIA/nccl/discussions/1793)解释 [W29 已审 CUDA 12 工件](../2025-W29/README.md#nccl-2276)。P2C、插件卸载及 device restore 都在同一版本范围，未发现新工件增量。 |
| SRC-HF-TRANSFORMERS | [7 页](https://github.com/huggingface/transformers/releases?page=7) 10 项，[v4.54.0](https://github.com/huggingface/transformers/releases/tag/v4.54.0) 07-26 → [4.54.1](https://github.com/huggingface/transformers/releases/tag/4.54.1) 07-29 → [v4.55.0](https://github.com/huggingface/transformers/releases/tag/v4.55.0) 08-06。[PyPI transformers](https://pypi.org/pypi/transformers/json) 4.54.0 07-26 → 4.54.1 07-29 → 4.55.0 08-06。 | 已检查 | 4.54.1 release 标签无 v 前缀，关联 4.54.0 后回归、层缓存和设备放置。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 项，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项，[ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19 → [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27。[PyPI ray](https://pypi.org/pypi/ray/json) 2.48.0 07-19 → 2.49.0 08-27。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 范围为明确的发布与版本工件。 |
| SRC-TENSORRT-LLM | [7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 项，[v1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4) 07-22 → [v1.0.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc5) 08-04。[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.0.0rc4 07-22 → 0.21.0 08-04。 | 已检查 | 范围为明确的发布与版本工件。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项，[v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18 → [v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) 08-12。 | 已检查 | 范围为明确的发布与版本工件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer 0.2.9rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc2) | 2025-07-27 | 重要修订，不重复评分。补 FA2 自定义掩码的长输入偏移与 POD 重复 launch。 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 · 状态与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [Megatron Core 0.14.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3) | 2025-07-28 | 重要修订，不重复评分。CUDA Graph 要按实际捕获的 microbatch size 决定执行资格。 | 深入完成 | 已有覆盖：TRAIN-MEGATRON [Ch40 · Megatron](../../../../books/part-04-training-system/40-megatron.md) |
| [DeepSpeed 0.17.3 与 0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3) | 2025-07-29 | 重要修订，不重复评分。限定 ZeRO bucket 清理与分片 logits 的梯度提交时机。 | 深入完成 | 已有覆盖：TRAIN-DEEPSPEED [Ch41 · ZeRO](../../../../books/part-04-training-system/41-deepspeed.md) |
| [Transformers 4.54.1](https://github.com/huggingface/transformers/releases/tag/4.54.1) | 2025-07-29 | 重要修订，不重复评分。分层 Cache 的长度、设备、继承与 TP 保存各有修复。 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45 · 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) |
| [GMPO](https://arxiv.org/html/2507.20673v1) | 2025-07-29 | 先对逐 token 比例按优势符号 clipping 再几何聚合，与序列级 clipping 的 GSPO 区分。2+2+3=7 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33 · 优化单位](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [Multilingual Self-Taught Faithfulness Evaluators](https://arxiv.org/html/2507.20752v1) | 2025-07-29 | 改变多语种忠实性判别器的训练语言与构造误差，比较迁移和原模型差异。2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [TTS-1 技术稿](https://arxiv.org/html/2507.21138v1) | 2025-07-30 | 将声码器、SpeechLM 的文字/音频消费和分长短输入的延迟拆开。2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 · 表示与接口](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Compressed History States](https://arxiv.org/html/2507.21369v1) | 2025-07-30 | 学习固定长度的历史表示，保留与当前网页状态不同的消费路径。2+2+2=6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW [Ch81 · 执行](../../../../books/part-07-agent/81-workflow.md) |
| [Persona Vectors（防御评估）](https://arxiv.org/html/2507.21509v1) | 2025-07-30 | 分别测行为信号、真实输出和预防干预的能力代价。2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72 · 运行期保护](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [AutoTIR](https://arxiv.org/html/2507.21836v1) | 2025-07-30 | 分开奖励工具有效性与最终答案，在普通问题上检查何时值得调用。2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-GRPO [Ch33 · 优化单位](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [MagiAttention v1.0.3](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.3) | 2025-07-30 | 四类区间掩码支持重叠，确定性由 kernel 与通信各自控制。3+2+2=7 | 深入完成 | 已有覆盖：MODEL-SELF-ATTENTION [Ch14 · 掩码](../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在) |
| [SGLang v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) | 2025-07-31 | 重要修订，不重复评分。拆清 HTTP 路由运行时、DP 策略及分层 KV 存储工件。 | 深入完成 | 已有覆盖：INFER-SGLANG [Ch51 · SGLang](../../../../books/part-05-inference-system/51-sglang.md) |
| [Triton 3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) | 2025-07-31 | 让自动 warp 分工、布局 lowering 与 TMA 后端能力有可核入口。3+2+2=7 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 · 状态与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [FLUX.1 Krea dev](https://www.krea.ai/blog/flux-krea-open-source-release) | 2025-07-31 | 公开 guidance-distilled 底座上的人工/合成 SFT 与定向偏好训练，部署接口组合可核。2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 生成状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |

## 4. 证据与知识整合

### [FlashInfer 0.2.9rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc2)

[rc1→rc2](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.9rc1...v0.2.9rc2.patch)的 14 份实际补丁中，#1290 在乘 `kv_len` 前把 `qo_idx` 扩为 64 位，修 FA2 自定义掩码偏移，也调整 sparse workspace。#1267 删除 POD 分支外重复的 kernel launch，另外将 PDL 传入后置合并路径。累计 release notes 不能给 #1303、#1279 新归属。精确代码支持局部正确性边界，设备、workspace、长 shape 和图执行仍需分别验收。

### [Megatron Core 0.14.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3)

[rc2→rc3](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.14.0rc2...core_v0.14.0rc3.patch)21 个补丁。!3402 给不同 batch size 管捕获及可复用对象，预览依赖、capture 和 replay 条件另验。!3628 FP8 padding 与 !3488 FSDP build 是不同变更，依赖升级也不授任意 TP/PP 或形状兼容。

### [DeepSpeed 0.17.3 与 0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3)

07-29 [#7418](https://github.com/deepspeedai/DeepSpeed/pull/7418)在 Stage3 分区梯度后同时清空 bucket 列表和元素数。08-01 [0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.4) 的 [#7437](https://github.com/deepspeedai/DeepSpeed/pull/7437)按 token shard 计算 logits/loss，只有最终 shard 才把相关参数标作 ZeRO IPG 梯度就绪。[#7459](https://github.com/deepspeedai/DeepSpeed/pull/7459)修可选 mask 的参数组合。输入形状和 mean/sum 有原接口约束，不能从受测 DeepSpeed autograd 和数值容差推 DDP/FSDP 可互换或 BF16 逐位相等。

### [Transformers 4.54.1](https://github.com/huggingface/transformers/releases/tag/4.54.1)

前一周 4.54.0 拆层 cache。本版 [#39737](https://github.com/huggingface/transformers/pull/39737)修 hybrid cache 长度，[#39732](https://github.com/huggingface/transformers/pull/39732)把设备放置绑定实际使用层，[#39728](https://github.com/huggingface/transformers/pull/39728)修 Mamba。[#39693](https://github.com/huggingface/transformers/pull/39693)是单独的多维 mesh 和 TP 保存。只采用代码路径，目标设备和 layer/cache 组合仍需运行验证。

### [GMPO](https://arxiv.org/html/2507.20673v1)

§3 Eq.3–4/Alg.1：不截断时，固定组内 advantage 下与 GSPO 共用长度归一化的几何比形式；GMPO 逐 token 限住相应一侧的 log-ratio，GSPO 对聚合值操作。逐样本正值可由 AM–GM 比较，带符号期望的绝对值并不等于绝对值期望，不能从该式授普适方差或收敛保证。Tables 3–4/Fig.3 的固定配方 token 与 sequence 近似，且 token 组 MATH500 82.0 低于 GRPO 83.4。不同模型/阈值仍须配平。

### [Multilingual Self-Taught Faithfulness Evaluators](https://arxiv.org/html/2507.20752v1)

§3 将文档到句子的忠实性判断与两种定向扰动构造区分。§§5.1–5.4 Tables 1–3 逐语言比较 balanced accuracy、起点模型和训练分支。训练标签和判断器共有误差，保真实独立对照；单语强弱和训练语言选择会影响多语覆盖，不能宣称通用事实性。

### [TTS-1 技术稿](https://arxiv.org/html/2507.21138v1)

§§2.1–2.2 Fig.1、3.5–3.7、4.1/4.2、5.1–5.3。分离音频表示、声学生成和解码开销，按原输入长度与内部听感人口解释。07-30 New 是论文角色；其 Fig.10 使用厂商的首个 2 秒语音块 P90，比较 vLLM 和 B200 上的 MAX 组合路径。同族 [08-01 工程文章](https://inworld.ai/blog/how-we-made-state-of-the-art-speech-synthesis-scalable-with-modular)进一步描述 GPU 内静音检测、采样内存和解码路径，但并行优化与在用栈同时变化，不能把差额单归 kernel、推广到客户端首音频或宣称价格因果。正式 [08-15 API 公告](https://inworld.ai/blog/introducing-inworld-tts)另归 W33。

### [Compressed History States](https://arxiv.org/html/2507.21369v1)

§2 Fig.2 用固定查询与 history fusion 压缩过去状态，当前输入走另一条路径。§3 Tables1–3 比 MindAct、剪枝与 LLM 压缩。具名 WebLINX 结果 每条 demonstration 的 6.21s 低于剪枝 8.42s，但无历史 3.47s 且每样本 GPU 显存更小；比不同历史人口时动作质量也变。仅作普通网页任务证据，状态保真、效用和行动权限分验。

### [Persona Vectors（防御评估）](https://arxiv.org/html/2507.21509v1)

§§3.3、4.2、5、6 分开检测、缓解异常表现、核查代价与独立输出。激活投影仅为有条件诊断，未认证任意代理。只采用防御测量和保护结论，不采用诱导有害行为的操作。08-01 作者博客与论文同核心，见 [08-02 Daily](../../08/02/README.md#2-来源覆盖) 的日期和重复裁定。

### [AutoTIR](https://arxiv.org/html/2507.21836v1)

Methodology 与 Experiments Tables1–4/Figs2–4。多个常规工具和不调用各为条件，action reward 与 output reward 分开。模型族相近不保证训练等价，调用次数不自动证明决策、结果、权限或生产成本。只采用普通数学与知识场景的受限比较。

### [MagiAttention v1.0.3](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.3)

[精确比较](https://github.com/SandAI-org/MagiAttention/compare/v1.0.2...v1.0.3.patch)共 45 补丁。#57 扩 Q/K 区间掩码，#49 与 #91 分别实现 FFA 和 range_reduce 路径，#90 修特定挂起；本版会拒绝 auto-range-merge 与 deterministic 同开。cp group 或 1D/2D mesh 影响层级通信，相应划分与 padding 仍计入。不能从确定性开关推任意区间、排列或整个多机执行的逐位保证。

### [SGLang v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10)

07-31 首 wheel，08-01 GitHub 说明。[post6→0.4.10](https://github.com/sgl-project/sglang/compare/v0.4.9.post6...v0.4.10.patch)的 36 补丁中，第 15 项 DP-aware、第 20 项 actix→axum #8479、第 19/29 项 HiCache 的新存储和 Mooncake L3、第 35 项 Hybrid EP/TP 分责。接口不共同证明缓存可消费、故障切换和性能，采用必须分别按实际协议、部署版本及拓扑验收。

07-28 的 [post4→post6](https://github.com/sgl-project/sglang/compare/v0.4.9.post4...v0.4.9.post6.patch) 第 34/73 项 #8213 尝试将 adapter 注册、请求引用计数与后端卸载分步。在 [post5 精确 registry](https://github.com/sgl-project/sglang/blob/v0.4.9.post5/python/sglang/srt/lora/lora_registry.py) 中，注销名称时也删除 ID 的计数器，而 `wait_for_unload` 只等待仍存在的计数器，随后完成的请求从计数器表按 ID 释放也失去对应项。相同 registry 字节直至 0.4.10.post1 仍存在。代码支持这处生命周期缺口，不能签发热卸载安全，未运行服务复现。07-29 post6 #8482 用实际 draft/target 层数配置内存池，并在该 MTP 组合拒绝非完整层的 PP。08-01 [post1](https://github.com/sgl-project/sglang/compare/v0.4.10...v0.4.10.post1.patch) 第 24/27 项 #8636 以 `token_count // page_size` 索引逐页 hash 列表，修预取/匹配的元素单位；第 25 项另调整 page-first I/O 接口。这些是不同状态责任，按同一家族审阅。

### [Triton 3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0)

GitHub 发布 UTC 07-30 20:47 即北京 07-31，PyPI 同日。[#6289](https://github.com/triton-lang/triton/pull/6289)核 staged/partitioned warp specialization，[#6982](https://github.com/triton-lang/triton/pull/6982)更改 convert_layout 的通用 swizzling，[#6580](https://github.com/triton-lang/triton/pull/6580)增加 descriptor TMA reduce store。TMA/WMMA/WGMMA 的设备、IR、path 适用性不同，不从兼容标签批准任意目标或 kernel 的速度。

### [FLUX.1 Krea dev](https://www.krea.ai/blog/flux-krea-open-source-release)

[联合公告](https://bfl.ai/blog/flux-1-krea-dev)和原技术稿：12B raw 已 guidance-distilled，SFT 混合人工样本与 Krea1 合成，并定制 CFG 分布训练，继而用内部偏好 TPO/RLHF。只说明数据/目标/审美评分角色和兼容接口，不能析因、代表全球审美或保证多样性。Kontext 是此前独立编辑模型/工件。

## 5. 缺口与下一步

以下是本窗终态保留项，已与采用范围隔离，不支持正面证据、Books 或无遗漏断言。仅在得到对应材料或授权后定点重开。

- **历史官方窗口与访问授权。** 沿[七份已验收 Daily 的原始入口及矩阵](./_sources/DAILY_REUSE.md#原-daily-来源结果)及各日报 §5 的精确日期和材料范围。须历史可读的当期官方列表或同身份具日首方正文。混元全源与指定停止的 Google OpenReview 记录保持停查，需明确授权及原件身份。
- **日榜及早稿资格。** 07-29～31 具名 v1 已恢复官方 New。08-01 原回放 429，PRGB、CoT-SAE 与原 Daily §5 的其它 20 个日期待证身份仍按各自原收据隔离；需精确官方公告，或带公开证据及版本的同核心完整早稿。[具名材料与出处](./_sources/PAPER_DELTA.md#排除与本窗保留)
- **周级来源缺片。** [Ai2 Papers、Physical Intelligence、Reflection、Thinking Machines、EverMind](./_sources/WEEKLY_ORG.md)缺 07-27～08-02 可定日的历史技术切片，或该时段可审阅的具名官方正文。已得同期原件维持其证明范围。
- **直接反证与限制。** [08-02 Daily §5](../../08/02/README.md#5-缺口与下一步)的中心争议与 08-01 Daily 具名保留不扩写成新结果。SGLang post5 的热卸载缺口仅获源码证据，生产安全需后续精确修订及并发、延迟完成、取消路径的独立回归。

窗外按其归属继续。08-04～05 纸本交 W32，08-11 GLM-4.5 技术稿与 08-15 TTS API 交 W33，均不重新计入本周。[具名交接](./_sources/PAPER_DELTA.md#后续归属)

## 6. 复核

复核者：`/root/weekly_projects`，独立于作者 `/root`。
结论：通过

核七份原 Daily 实际窗口与 177 个可复用家族键，周级出口的日期、范围和实际停点，及 14 个周级家族的选入、精确证据、必要限制和 Books 具体 owner。对 FlashInfer 递增 14 份真实补丁、Megatron !3402 预览范围、DeepSpeed 分块梯度 ready、层缓存修复及 SGLang 计数器处置分别复核。相同 registry 在 post5 和 post1 的字节已独立核验。GMPO 逐 token 与 GSPO 序列 clipping 分开，Krea 贡献限具名权重及偏好数据，MagiAttention 确定性与范围合并不可同配，Triton 三条源码变更各从实际设备和 IR 条件解释。独立核语音、历史压缩、多语忠实性和普通工具证据，安全研究仅采用防御结论。14 项在具体章节均有现有承载内容，本窗无须新增 Books。

排除与保留按论文领域、综述、同族版本、撤回、机构历史缺片分层核查。独立比较 Kimi 两个 32 页固定 PDF 及规范化文本，核 G-Core 官方撤回、FRED 财务专域、自演进与 Graph-Augmented 综述、08-01 日期资格和范围。试验单位已明确为每条 demonstration 或每样本。未对普通排除尾部重复全文扫查。V3、Markdown 内链和锚点、工作树与原暂存差异的空白检查通过。
