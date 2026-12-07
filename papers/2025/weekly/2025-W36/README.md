# Weekly Research — 2025-W36

**规范：** V3
**窗口：** 2025-08-31 ～ 2025-09-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:52:53+08:00

## 1. 结论

异步 HiCache 回收需分清预取是否已启动、释放节点引用的顺序以及已完成的 host 子区间。SGLang 两次相邻 RC 对此有实际变更，已落实到 Ch51。NCCL 2.28.3 将主机 collective、试验设备 ABI 和 CE 路径的资格拆开。训练证据显示，精度、优化器与策略对照都需绑定底座、预算和失败人口。提示敏感性还须同时检查回答与评分器。

七份已验收 Daily 实际覆盖 08-31～09-06，沿各自明确授权的七个完整自然日补充窗口。252 个原表行形成 251 个精确键，沿原日决定重用。与当前窗不同的 [Git 旧稿](./_sources/LEGACY_2040758.txt)只供具名差额。周级共审阅 42 个家族，深入 14 项、标准 28 项，6 个重要修订不重复计分。Books 整合 1 项，已有覆盖 39 项，仅报告 2 项。独立复核已通过，外部限制见 §5。

## 2. 来源覆盖

[日证复用](./_sources/DAILY_REUSE.md) · [每周机构](./_sources/WEEKLY_ORG.md) · [按版本核工程](./_sources/WEEKLY_PROJECTS.md) · [具名论文](./_sources/PAPER_DELTA.md)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-ANTHROPIC | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-GOOGLE-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-META-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-QWEN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-DEEPSEEK | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-MOONSHOT | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-TENCENT-HUNYUAN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 混元全源及已经识别的同身份材料保留原停点，需用户明确恢复授权。 |
| SRC-ZAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MINIMAX | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ARXIV | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)，通过原 New 的 09-01／03／04／05 回放、精确 v1 和少数 Replacement [定点旧稿与交接](./_sources/PAPER_DELTA.md)。 | 受阻 | 原日未恢复的分页与具名事件仍沿对应 §5。09-03 Replacement 只见前 683/732 项，不能声明全部查完。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可见 08-01 行业应用 → 09-02 [Memory](https://mistral.ai/news/memory/) 与 [Le Chat/MCP](https://mistral.ai/news/le-chat-mcp-connectors-memories/) → 09-09 机构合作。 | 已检查 | 同日一族。只核 beta 产品暴露的看见、编辑、去除和接口范围。无可复核的记忆召回算法、安全隔离或端到端对照。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 无可定日历史切片；[Research](https://allenai.org/research?o=54) 第 55～63 项，08-28 OLMoASR → 09-16 Fluid。 | 受阻 | 新闻日期邻接可核；Papers 需当期论文索引或具名首方原件。 |
| SRC-BLACK-FOREST-LABS | [Blog](https://bfl.ai/blog) 当前已加载的带日条目，08-22 [OpenArt/Kontext](https://bfl.ai/blog/openart-with-flux1-kontext) → 09-25 [Adobe/Kontext](https://bfl.ai/blog/flux1-kontext-now-in-adobe-photoshop)。 | 已检查 | 08-06 Burda 文章中 09-02 是客户预定/产品交付线索，文章不是当日新模型。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog)当期历史范围不可得，早期请求 429，沿此前可定日原机制。 | 受阻 | 需 08-31～09-06 的正本历史切片或具名原器件，无正文不作阴性判断。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds。 | 已检查 | 仅可见研究列表，09-16 归 W38。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 可读三项，2025-07-03 → 2026-07-26。 | 已检查 | 所见相邻消息不含当窗技术事件。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 可见末端 08-09，未得到之后的 2025 年 9 月窗口。 | 受阻 | 需当时官方档或具名技术正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 机构公开于 2026-03-10。 | 不适用 | 目标窗早于机构正式公开。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 现可见最早 09-10 Defeating Nondeterminism，新闻源保独立时段。 | 受阻 | 09-10 归 W37，需覆盖 08-31～09-06 的具日官方早档或技术稿。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 开源环境计划。 | 已检查 | 公开博客相邻事件在窗外。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 08-25 Model Fusion → 09-17 AI CUDA Engineer 后续。 | 已检查 | 09-17 是修订，归 W38。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构公开在 2026-05，研究发布始于 2026-06。 | 不适用 | 早于已证公开入口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 的早端 2025-12-01，研究论文入口晚于此。 | 不适用 | 早于已证官方公开运营。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) MAGI-1 04-21；[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 07-30 v1.0.3 → 10-13 v1.0.4。 | 已检查 | 限研究入口和已发版本。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 的可见历史末端 09-30，EverOS release 晚到 2026-06。 | 受阻 | 需要同期首方历史列表或 08-31～09-06 具名正文。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 → 10-14；[Updates](https://metr.org/blog/) 08-12 → 10-23；[Notes](https://metr.org/notes/) 08-22 → 10-06。 | 已检查 | 三个不同刊流仅按实际相邻切片，无当窗正式发现。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2)、[第 1 页](https://github.com/pytorch/pytorch/releases?page=1) [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16；[PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) [core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03；[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.15.0rc0 08-25 → 0.15.0rc1 09-01 → 0.15.0rc2 09-03 → 0.15.0rc3 09-08。 | 已检查 | rc1/rc2 正式包已核哈希和 Python 差异，GitHub compare 404 不当作无版本。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) [v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) 08-21 → [v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20；[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.5 08-21 → 0.17.6 09-20。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15；[PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) [v0.10.1.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1.1) 08-21 → [v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) 09-13；[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.1.1 08-21 → 0.10.2 09-14。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) [v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1) 08-24 → [v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) 09-12；[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.1.post3 08-28 → 0.5.2rc0 09-01 → 0.5.2rc1 09-02 → 0.5.2rc2 09-05 → 0.5.2 09-12。 | 已检查 | 0.5.2rc0/1/2 三个精确差分分别 77／19／48 份。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21；[PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-FLASHINFER | [第 35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35)、[第 34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) [v0.2.14.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14.post1) 08-25 → [v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) 09-05 → [v0.3.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.0) 09-01 → [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008) 10-08；[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.3.0rc1 08-29 → 0.3.0 09-01 → 0.3.1 09-05 → 0.4.0rc0 09-18。 | 已检查 | 精确 post1→0.3.0 37 与 0.3.0→.1 19 份，rc1 已属 W35。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07；[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.7 08-05 → 2.28.3 09-06 → 2.28.7 10-22。 | 已检查 | [2.28.3 exact release notes](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2283/release-notes/rel_2-28-3.html)给版本技术与已知问题，CUDA 12 工件 09-06。 |
| SRC-HF-TRANSFORMERS | [第 7 页](https://github.com/huggingface/transformers/releases?page=7)、[第 6 页](https://github.com/huggingface/transformers/releases?page=6) [v4.56.0](https://github.com/huggingface/transformers/releases/tag/v4.56.0) 08-30 → [v4.56.0-Embedding-Gemma-preview](https://github.com/huggingface/transformers/releases/tag/v4.56.0-Embedding-Gemma-preview) 09-04 → [v4.56.1](https://github.com/huggingface/transformers/releases/tag/v4.56.1) 09-05 → [v4.56.1-Vault-Gemma-preview](https://github.com/huggingface/transformers/releases/tag/v4.56.1-Vault-Gemma-preview) 09-12；[PyPI transformers](https://pypi.org/pypi/transformers/json) 4.56.0 08-30 → 4.56.1 09-05 → 4.56.2 09-19。 | 已检查 | 09-04 EmbeddingGemma preview 与 09-05 稳定 v4.56.1 的七补丁分开。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3)、[第 2 页](https://github.com/kserve/kserve/releases?page=2) [v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27 → [ray-2.49.1](https://github.com/ray-project/ray/releases/tag/ray-2.49.1) 09-03 → [ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) 09-20；[PyPI ray](https://pypi.org/pypi/ray/json) 2.49.0 08-27 → 2.49.1 09-03 → 2.49.2 09-20。 | 已检查 | 2.49.1 发行与五个精确差分。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 限精确发行与相邻工件，不替代运行证据。 |
| SRC-TENSORRT-LLM | [第 7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7)、[第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) [v1.1.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc1) 08-22 → [v1.1.0rc2.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2.post1) 09-06 → [v1.1.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc3) 09-04 → [v1.1.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2) 08-31 → [v1.1.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc4) 09-10；[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0rc2 08-30 → 1.1.0rc3 09-04 → 1.1.0rc4 09-10。 | 已检查 | rc2 已有 08-30 首包和 08-31 GH，rc3 与 rc2.post1 是不同支线。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) [v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) 08-28 → [v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19。 | 已检查 | 08-28 0.4.1 与后续发行分开。 |
| 表外：[Kubernetes DRA](https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/) | 09-01 DRA 由维护组解释 1.34 新旧 gates；以 08-27 exact release 的 GA 及各 alpha 来源对照。 | 已检查 | 未新增版本状态。Alpha 容量和绑定条件不能附会成 GA。 |
| SRC-MLCOMMONS | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-STANFORD-CRFM | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-LM-EVAL-HARNESS | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-MLSYS | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-OPENREVIEW | 沿各 Daily 的精确论坛身份；已停止家族继续停止。 | 受阻 | 仅在有效权限和具名当期原件到达时定点处理。 |
| SRC-USENIX | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-JAX | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-LLAMA-CPP | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-TORCHTITAN | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-KUBEFLOW | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-LLM-D | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-GATEWAY-INFERENCE | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-KUEUE | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-DEEPEP | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |
| SRC-DEEPGEMM | TensorRT-LLM rc2.post1 #7355 的 SM100 限定支持为下游调用触发；沿精确比较检查。 | 已检查 | 不以消费层 patch 倒推上游新发布。 |
| SRC-A2A | 本周周级增量未发现该方向的额外定点事件。 | 未触发 | 既有日级触发按各日报复用。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TensorRT-LLM 1.1.0 候选版三支差额](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2) | 2025-08-31 | 跨分块 Mamba 状态、低精 KV 元数据和排队门槛需各验。候选版家族重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责) |
| [SGLang 0.5.2rc0 到 rc2](https://pypi.org/project/sglang/0.5.2rc0/) | 2025-09-01 | 沿 W35 HiCache 的同族重要修订，预取回收另需检查启动标记、引用和部分完成量。不重复评分，含 09-02 rc1 与 09-05 rc2。 | 深入完成 | 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#持久布局与恢复粒度) |
| [FlashInfer 0.3.0 与 0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.0) | 2025-09-01 | 尾补丁修正 FP4 块布局与特殊 attention 运行入参。两版同族重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责) |
| [Megatron Core 0.15.0rc1/rc2](https://pypi.org/project/megatron-core/0.15.0rc1/) | 2025-09-01 | 同族重要修订，候选版把动态推理容量和 VPP/EP overlap 的运行条件下沉到实际消费者。不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md) |
| [ELV-Halluc](https://arxiv.org/html/2508.21496v1) | 2025-09-01 | 同视频内外事实的配对揭示多事件聚合与回复形式之间的诊断差。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [EO-1／EmbodiedOneVision](https://arxiv.org/html/2508.21112v1) | 2025-09-01 | 视觉、语言及动作前缀的交错示范与两种训练目标共同承载动作接口。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [R-4B](https://arxiv.org/html/2508.21113v1) | 2025-09-01 | 双模数据先赋予思考/直答路径，策略训练再比较同题两种模式的得失。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Model–Task Alignment Drives Distinct RL Outcomes](https://arxiv.org/html/2508.21188v1) | 2025-09-01 | 高 base pass@k 会遮住稀疏样本和退化奖励的失败人口。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Ray 2.49.1](https://github.com/ray-project/ray/releases/tag/ray-2.49.1) | 2025-09-03 | GPU 监控读数修正与 Data 回补限定在当前补丁路径。重要修订，不重复评分。 | 深入完成 | 仅报告：具体版本回归与受影响配置 |
| [InfoSeek](https://arxiv.org/html/2509.00375v1) | 2025-09-03 | 将研究树变成叶约束及答案检验，在综合题合成中保留可判定来源。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Metis FP4 training](https://arxiv.org/html/2509.00404v1) | 2025-09-03 | 量化误差与主方向分布耦合，用低秩片段保留高精敏感方向，再检验残部。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md) |
| [Camlang](https://arxiv.org/html/2509.00425v1) | 2025-09-03 | 受控小语言让语法泛化与现实语料知识的混杂成为显式变量。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MobiAgent](https://arxiv.org/html/2509.00531v1) | 2025-09-03 | 按 GUI 状态绑定复用轨迹并设置失效回退，动作匹配要校验再消费。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [SQL-of-Thought](https://arxiv.org/html/2509.00581v1) | 2025-09-03 | 把 SQL 生成的语法、schema grounding 和逻辑纠错分开归因。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [Gated Associative Memory](https://arxiv.org/html/2509.00605v1) | 2025-09-03 | 融合因果卷积、固定学习的原型库及门控，将局部历史和每 token 原型匹配分开。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [LLaVA-Critic-R1](https://arxiv.org/html/2509.00676v1) | 2025-09-03 | 评价者训练可能迁移为生成能力，但应把自评选择与基础策略进步分开。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [SATQuest](https://arxiv.org/html/2509.00930v1) | 2025-09-03 | 给逻辑任务用可辨解算器和已验证标签，可分出格式失败、解错与度量差。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [FlashAdventure](https://arxiv.org/html/2509.01052v1) | 2025-09-03 | 普通冒险游戏的长程进展、最终通关与代理裁判可分开检验。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [VerlTool](https://arxiv.org/html/2509.01055v1) | 2025-09-03 | 工具回传区不属于策略生成；在 rollout、观测和梯度消费者之间保掩码与版本身份。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [POINTS-Reader](https://arxiv.org/html/2509.01215v1) | 2025-09-03 | 先从统一标注格式 warm-up，再用规则筛选模型自生成的训练数据。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Point-PQAE](https://arxiv.org/html/2509.01250v1) | 2025-09-03 | 解耦可见点云视图和位置 query，跨视图重建抑制同视图复制。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Reasoning Vectors](https://arxiv.org/html/2509.01363v1) | 2025-09-03 | 从具备相同参数坐标的 SFT 和 RL 检查点提取差值，测试对同族底座的有条件迁移。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Benchmarking Optimizers for LLM Pretraining](https://arxiv.org/html/2509.01440v1) | 2025-09-03 | 同 token、不同训练跨度、batch 和实钟会更改最优 optimizer 的判定。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Kwai Keye-VL 1.5](https://arxiv.org/html/2509.01563v1) | 2025-09-03 | 慢快视觉流分配帧、空间分辨率和 token 预算，需要分别验收。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [ViSTA-SLAM](https://arxiv.org/html/2509.01584v1) | 2025-09-03 | 让同一对视图的两向关联向后端提供约束，关联和全局几何验收分开。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Learning from a Panel of Peers](https://arxiv.org/html/2509.01610v1) | 2025-09-03 | 通过同行采样和聚合形成 preference，可将模型一致性与偏好标签质量分验。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [OpenVision 2](https://arxiv.org/html/2509.01644v1) | 2025-09-03 | caption-only 预训移除对比 text encoder，消费同一 visual encoder 的训练费和视觉/语言质量可重新权衡。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Flaw or Artifact? Prompt Sensitivity](https://arxiv.org/html/2509.01790v1) | 2025-09-03 | 固定输出并替换评价器，可定位部分提示敏感性来自评分管线。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [MOSAIC](https://arxiv.org/html/2509.01977v1) | 2025-09-03 | 借用对象级对应点作受控多参考对齐，另验表示串扰。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [VARIN](https://arxiv.org/html/2509.01984v1) | 2025-09-03 | 在 next-scale 离散空间保留可编辑的反演路径，须和逐尺度复原质量分开验。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [GenCompositor](https://arxiv.org/html/2509.02460v1) | 2025-09-03 | 分别在背景保留与前景生成中消费跟踪和条件输入，构成局部合成的控制合同。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Manipulation as in Simulation](https://arxiv.org/html/2509.02530v1) | 2025-09-03 | 从模拟传感器样本与真实测深误差单独校验几何位置，再交给动作消费者。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [UI-TARS-2](https://arxiv.org/html/2509.02544v1) | 2025-09-03 | 多轮强化学习将环境状态、轨迹筛选和 GUI 观测写入闭环，权限仍由消费者确认。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Planning with Reasoning using Vision Language World Model](https://arxiv.org/html/2509.02722v1) | 2025-09-04 | 预测显式可读的视觉语义状态，候选推理规划与 critic 的真假分开验。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Loong](https://arxiv.org/html/2509.03059v1) | 2025-09-04 | 从可判定种子派生更长组合题，并要求每个派生目标满足验证条件。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [PROF](https://arxiv.org/html/2509.03403v1) | 2025-09-04 | 过程与最终答案奖励冲突时可过滤组内轨迹，保留筛后人口和漏检成本。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Transformers 4.56.1](https://github.com/huggingface/transformers/releases/tag/v4.56.1) | 2025-09-05 | 模型精度与 pipeline dtype 回归独立检查。重要修订，不重复评分。 | 深入完成 | 仅报告：具体版本回归与受影响配置 |
| [Benchmark-Based Evaluation Robustness](https://arxiv.org/html/2509.04013v1) | 2025-09-05 | 逐题成对语义改写检验排序脆弱性，和固定回答换 judge 是两项实验。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [From Editor to Dense Geometry Estimator](https://arxiv.org/html/2509.04338v1) | 2025-09-05 | 以编辑器的输入保持训练替代生成器，另评由相对几何到度量的限制。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Transition Models](https://arxiv.org/html/2509.04394v1) | 2025-09-05 | 重新定义跨时间状态传递对象，分别检查 NFE、训练 derivative 阶段和系统质量。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Few-step Flow: Marginal-Data Transport Distillation](https://arxiv.org/html/2509.04406v1) | 2025-09-05 | 教师速度与边际数据分布的传递给低步数 3D 生成独立目标。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [NCCL 2.28.3](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2283/release-notes/rel_2-28-3.html) | 2025-09-06 | 新增主机 API 和试验设备 API，CE 路径把内存窗口、拓扑与 CTA 资格变成下游约束。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) |

## 4. 证据与知识整合

[日证复用](./_sources/DAILY_REUSE.md)与[具名日期、版本和排除](./_sources/PAPER_DELTA.md)保存原材料身份。以下为当窗实质增量。

### [TensorRT-LLM 1.1.0 候选版三支差额](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2)

08-31 [正式 rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2) 与 08-30 PyPI stub 分开。rc1→rc2 精确 146 份，#6334 的 Nemotron-H chunked prefill 区分逻辑 chunk 和输入已在前 chunk 保留的初状态；09-04 [rc2→rc3](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.1.0rc2...v1.1.0rc3.patch) 45 份，#6244 改 NVFP4 KV 存储、scale metadata 和 attention 消费资格。09-06 [rc2→rc2.post1](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.1.0rc2...v1.1.0rc2.post1.patch) 的 22 份另是支线，#7287 使用新的等待条件与步预算，默认值不能泛化；#7355 只给所示 SM100 DeepGEMM 调用。按 Ch49 留接口/数值/state 生命周期，未验证真实首 wheel 日期、吞吐或混合负载。

### [SGLang 0.5.2rc0 到 rc2](https://pypi.org/project/sglang/0.5.2rc0/)

[post3→rc0](https://github.com/sgl-project/sglang/compare/v0.5.1.post3...v0.5.2rc0.patch)、[rc0→rc1](https://github.com/sgl-project/sglang/compare/v0.5.2rc0...v0.5.2rc1.patch)、[rc1→rc2](https://github.com/sgl-project/sglang/compare/v0.5.2rc1...v0.5.2rc2.patch) 实见 77／19／48 份。rc1 #9874 接上 scheduler 等待取消与 cache 回收；rc1 有先移 tracking 的路径。rc2 #9927 先查 host_indices，仅已启动分支终止实际操作，按需等 TP，先放节点引用再删 tracking，完成子区间按 completed_tokens 入释放队列，另更新占用量。区分未启动、已完成部分和队列兑现。仅应用到精确 release 代码，非崩溃恢复、重复取消或延迟完成保证。Ch51 L114 对比 LSM 有两侧，独立 PRE/POST 已通过。

### [FlashInfer 0.3.0 与 0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.0)

[post1→0.3.0](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.14.post1...v0.3.0.patch) 37 中前 33 沿 W35 RC。实际后四项包括 8×4 scale factor 的 FP4 quant 修正、TRTLLM-gen 路径的 speculative decode、AOT 资源界和版本提交。[.3.0→.3.1](https://github.com/flashinfer-ai/flashinfer/compare/v0.3.0...v0.3.1.patch) 19 项，#1635 向 TRTLLM-gen attention 传 workspace，BatchAttention merge 按 head/dim 修正输出索引并加测试；SM103/110/120/121 初始支持按各内核，不能导出通用兼容或墙钟。Ch49 已区分 kernel 入参、数值与状态计划。

### [Megatron Core 0.15.0rc1/rc2](https://pypi.org/project/megatron-core/0.15.0rc1/)

[rc1](https://pypi.org/pypi/megatron-core/0.15.0rc1/json) 与 [rc2](https://pypi.org/pypi/megatron-core/0.15.0rc2/json) 实解同 ABI x86 CP311 wheel。rc1 的 dynamic_context 区分临时无配额与超过最大请求序列，dynamic_engine 只把 transient 排队，其余抛出；TokenOverflowError 为既有测试仍 transient，不能概括所有 oversize。schedules 的 interleaved 路由仅在开启 overlap_moe_expert_parallel_comm 且非 forward-only 调用 combined_1f1b，GPTModel 检查保留，和 rc0 捕获身份不同。rc1→rc2 该 wheel树只 package_info.py 有 Python 差异。Ch40 的 pipeline、runtime 状态与通信资格已有覆盖；工件对读不替代部署重试、故障和收益验收。

### [ELV-Halluc](https://arxiv.org/html/2508.21496v1)

精确 v1 Figs2–5、Tables2–4。in-video/out-video 正确率差（SAH）是成对操纵的代理，长度、事件数、标注来源与模型家族并行变化；不能当净长度效应。Gemini 用于草标，偏差未完全排除。Table4 DPO 8.3→6.0 只对应该人口的偏差指标，不授普遍幻觉率下降。Ch66 已分完整对象、数据共享来源和指标分母。v2 可见文本仅版本戳。

### [EO-1／EmbodiedOneVision](https://arxiv.org/html/2508.21112v1)

v1 §2.2、§3.2、§4.2–4.5。同一表示先按场景、指令与动作片段组织，文本沿自回归，动作沿 flow matching。作者比基准与多形体实验；跨任务配方、数据体量和硬件并非全匹配，局部效果不能只归于交错顺序，也不给安全执行资格。已有 Ch26 分共享表示、执行频率与物理状态。v2 文字比对只显示 arXiv 戳，报 09-01 New，不据未定日当前项目页倒移。

### [R-4B](https://arxiv.org/html/2508.21113v1)

v1 §§2–3 与 §4.1–4.4，双模 SFT 与 BPO 分开。组内强制两种 rollout 给到对照，不能把后续触发率当在线难度真值；作者分模 token 预算与同模型对照是必要证据，不用跨底座 SOTA 签发部署成本。Ch33 已区分同组采样、baseline 和任务预算。v2 可见文本只版本戳。

### [Model–Task Alignment Drives Distinct RL Outcomes](https://arxiv.org/html/2508.21188v1)

精确 v1 §§2–6，数学／逻辑等同模型分层的 pass@k 是对齐代理。偏置奖励、单样本或仅负样本方式在初始解较可及出现接近 full RL 的局部结果，在低可及人口明显变弱。pass@k 依采样和底座，不能从支持度证明无污染或因果确定。Ch33 已收候选支持、奖励可辨别和负组信用。v2 可见技术文字相同，改题名。

### [Ray 2.49.1](https://github.com/ray-project/ray/releases/tag/ray-2.49.1)

[2.49.0→2.49.1](https://github.com/ray-project/ray/compare/ray-2.49.0...ray-2.49.1.patch) 五份，#56006 修 GPU metrics 并覆盖类型/缺值边界，#56058 回补 Data 的另一类运行问题，禁用某测试由 #56037 单列。未改 W35 Serve 路由协议；不由监控读数修正宣称容错、吞吐或实际资源回收。保版本回归票据。

### [InfoSeek](https://arxiv.org/html/2509.00375v1)

v1 §§2–3 与 §§4–5、Tables2/4/5。构建 anchor → parent blurring → leaf reasoning，过滤答案/约束冲突；检验器失败及依赖模型/API 的合成费用算进。浏览工具预算和标注来源不完全一致，没有全部端到端同条件效益。Ch27 已分数据生成、验收、选择影响和真实任务消费。

### [Metis FP4 training](https://arxiv.org/html/2509.00404v1)

v1 §2–5 及 Tables3–5。谱分解与随机嵌入、分量学习率、双范围正则和前反向边界逐组处理；表中 direct MXFP4 失败，去反向分解的 loss 7.50，不能用无消融的单一到达点解释精度。额外矩阵、embedding、重分解和误差成本计入，算力估算非真实墙钟，不把 09-30 v2 倒填。Ch41 已分精度、范围、更新、稳定及训练费用。

### [Camlang](https://arxiv.org/html/2509.00425v1)

v1 §§3–5 的规则变化、调查题和推理过程分别评价；构造设计降低词表先验，限制了语法与现实语言的覆盖，模型仍能借助提示结构和先验。§5 的一位人类参与者给出 Camlang 87.23％、English 91.49％，与模型预算不对称，不能代表人群，保语法诊断证据，Ch66 已分构念及评价人口。

### [MobiAgent](https://arxiv.org/html/2509.00531v1)

v1 §§2–6、§4 的 AgentRR 和 ActTree。通用 [AgentRR v1](https://arxiv.org/abs/2505.17716v1) 已早公开，采用此处移动端 ActTree、Tracer 和 Latent Memory 匹配阶段及验证路径，从历史或当前位置继续，screenshot 和动作序列匹配并非应用状态真值；作者实机通过率与录回命中开销按当前 apps、任务和方法。只读受权 GUI 的可靠性与评估边界。Ch81 已保身份、可复用状态和动作提交。

### [SQL-of-Thought](https://arxiv.org/html/2509.00581v1)

v1 §§3–4。围绕公开只读问答数据以错误类别给定点重写，执行返回有效结果仍可能错语义；基架、额外代理与执行轮数计费，按 Spider 条件保窄证据。Ch80 已区分失败识别、可观测 feedback 和最终验证。没有生产 SQL / 动作权限结论。

### [Gated Associative Memory](https://arxiv.org/html/2509.00605v1)

v1 §3 及 Tables1–3。§3.3 Eq1–3 是每个 token 对固定学习原型 M 做 softmax 查回，直接读取历史的是局部因果卷积。融合后可跨层传播邻域信息，线性长度复杂度在原型数、内部宽度、卷积宽度固定时成立。WikiText-2、TinyStories 小模型和单块 scaling 与全模型部署分开。门控缺失是相同配置消融，尚不能证明跨长上下文检索无损。Ch22 已分局部窗口、有限状态与显式历史。

### [LLaVA-Critic-R1](https://arxiv.org/html/2509.00676v1)

v1 §§2–4 的 从原 SFT 数据剥离教师理由、保配对偏好标签直接 RL及 critic baseline、self-critic 测试时预算。消融支持受测同一视觉底座下部分策略改善，生成与候选评分共享的模型/人口并非独立真值；多样本大量额外成本与单次生成效果分账。Ch31 已区分 reward 信号、policy 及独立验收。

### [SATQuest](https://arxiv.org/html/2509.00930v1)

v1 §§2–4，保合成逻辑题的可判定验证、任务难度和输入/输出表示；实验区分 vanilla 与 GRPO，表中的评价温度、采样、模型身份与不同 verifier 导向不能忽略。可验证并不使人类自然语言形式等价，也不单独决定泛化。Ch66 的程序 evaluator/format/正确性已覆盖。

### [FlashAdventure](https://arxiv.org/html/2509.01052v1)

v1 §§3–5，人类游戏轨迹和目标节点构成范围，结果按不同进度层读，不把 CUA-as-judge 充作通关真值。不同游戏/引导/时间预算，作者中途评估误差和实际连续运行恢复不等价。Ch66 已分顺序进展、局部指标与外部真值。

### [VerlTool](https://arxiv.org/html/2509.01055v1)

v1 §3–4。异步工具回传放入状态，observations mask 跳过非模型生成位；工具类型、环境、返回和评价不能拼成同一收益。只采普通数学和良性工具接口，略过任意外部或安全类任务。Ch84 已分 environment contract、执行者权限与输出验证，无生产隔离主张。

### [POINTS-Reader](https://arxiv.org/html/2509.01215v1)

v1 §§2–3、Tables1–4。页图构造、长宽比、跨域匀配和规则阈值均改变有效人口。质量过滤的局部收益与数量未完全单调的结果提示不能仅堆合成样本；转写与文档布局错误分别计。Ch27 已保目标分布、拒收和可验证合成数据。

### [Point-PQAE](https://arxiv.org/html/2509.01250v1)

v1 §§3–4 与 Table4。保持目标视图位置和内容监督，检查位置 query、遮罩和解码作用；局部 ScanObjectNN、ModelNet40 与分割任务不共用同一协议，提升限该三维对象表示与运行条件。Ch23 已分表征几何、任务读出与输入支持。

### [Reasoning Vectors](https://arxiv.org/html/2509.01363v1)

v1 §3–4、Tables1–3。差向量的缩放与相反方向对照仅绑定相同架构和原始对齐；初始模型、训练量、不同参数大小及失配结果必须保留，不由推理分数断言独立因果组件。现 Ch29 的权重差、参数坐标和任务回归已经覆盖。

### [Benchmarking Optimizers for LLM Pretraining](https://arxiv.org/html/2509.01440v1)

v1 §§3–5 与 Appendix D.3。124M、210M、583M、720M 和 MoE 分开。AdEMAMix 的局部稳健与 Sophia 在小 batch 或更长训练发散均保留，baseline 调整 decay 后会改变比较。实钟 55 次每 100 iter 的记录限受测硬件/实现；相同 token 非相同费，也没有对所有方法等量超参预算或全规模表现。Ch28 已要求有效 batch、优化器内部状态和质量门槛独立。

### [Kwai Keye-VL 1.5](https://arxiv.org/html/2509.01563v1)

v1 §§2–5。动态帧与视频语义在 SlowFast 分支各自路由，输入上下文、多阶段数据和后训练同时变化；按作者视频与图像条件，不把同图计数当泛化因果。v2 Replacement #667 的技术正文/图注文本一致，贡献者列表变动。Ch23 已分视觉表示与时序内容预算。

### [ViSTA-SLAM](https://arxiv.org/html/2509.01584v1)

v1 §2 两视图损失及 §3 的轨迹、密集重建和推理速度评价，反映相机估计和重建质量各有误差。以受测基准和模型分辨率为边界，不取真实行动、定位可靠或精度安全。Ch23 的同场景双视几何、假设和指标已覆盖。

### [Learning from a Panel of Peers](https://arxiv.org/html/2509.01610v1)

v1 §§3–5 的 reward 组、候选生成、迭代训练和各臂评价。多模型同意未独立证明偏好真值，教师重叠和筛选同时改变数据人口；作者结果说明局部选择可能有收益，未认证分布外安全或减少人评。Ch31 已将 reward 权威、judge 与人类验收分责。

### [OpenVision 2](https://arxiv.org/html/2509.01644v1)

v1 §§2–3、Tables1–4。对比 OpenVision 与 caption-only 分支，TPU v4-512 实测耗时、v4-64 每芯片 footprint 分别绑定规模与架构；通用 benchmark 也含不涨分项，caption 数据和 decoder 成本显式。该比较不使视觉单模真值由 caption 直接承包。Ch23 覆盖生成与对比监督、目标与消费者。

### [Flaw or Artifact? Prompt Sensitivity](https://arxiv.org/html/2509.01790v1)

v1 §§2–5、Tables3–4。重覆使用同一组响应换 heuristic、LLM 和有限人评；部分 heuristic 与 judge 接近，只有指定模型、任务、同义提示和规则。人评三人，Table3 合计完全一致仅 73％、GPQA-Diamond 为 52％，子集和输出结构均有限，既不消除模型真实敏感性也不赋给 judge 真值。Ch66 已分评分器、提取器、prompt 人口和真实能力。

### [MOSAIC](https://arxiv.org/html/2509.01977v1)

v1 §§3–5 的图、数据与局部消融，语义对应点和对齐/解纠缠项共同约束多参考分工；实际评估取公开类条件及受限匹配，不能预测身份认证或通用跨域转移。Ch24 已有多路条件及生成受控预算。

### [VARIN](https://arxiv.org/html/2509.01984v1)

v1 §3–5 的 pseudo-inverse argmax，在条件变化时仍允许编辑的候选集合，不宣称通常 argmax 一一对应。重建与编辑须分别在模型/CFG/噪声预算下对比，不能从 base 案例外推。Ch24 已把反演与编辑条件分开。v2 机构字段及戳变更无新增机制。

### [GenCompositor](https://arxiv.org/html/2509.02460v1)

v1 §§3–5 与可见 branch ablations。保背景特征、条件分支与前景合成的结构；原组数据、边界伪影、遮挡和跨镜头变换限制质量归因，未证明任意 RGB 合成或三维物理。Ch24 已分条件控制和生成状态。

### [Manipulation as in Simulation](https://arxiv.org/html/2509.02530v1)

v1 §§3–5，比较相机深度噪声、单视点输入和受测模拟／实机任务。相机、材质、标定及训练数据同时限定效果，只用几何状态和受限 sim-to-real 假设。几何评价不认证真实控制安全，Ch26 已分感知更新、计划和执行。

### [UI-TARS-2](https://arxiv.org/html/2509.02544v1)

v1 §§2.3–2.6 与 §3 Tables1–3，保良性 GUI 的训练 flywheel 和任务完整进度。GUI 数据、任务初态和环境回传共同影响作者结果，模型插值未独立证明一致泛化，公开模型输出与获准执行分开。未读/采用危险任务方法。Ch81 已有工作流状态与动作授权，v2 为窗外作者表调整。

### [Planning with Reasoning using Vision Language World Model](https://arxiv.org/html/2509.02722v1)

v1 §§2–3 的 world model 和 planning、VPA/RoboVQA及 critic 对照。预测场景和规划可解释性来自特定输入、任务文字和采样，不能将符号状态当真实物理执行或感知真值。Ch25 已将世界状态、条件转移、下游行为隔离。v2 可见角色/引用和编号变化。

### [Loong](https://arxiv.org/html/2509.03059v1)

v1 §§2–3 的 LoongBench／LoongEnv 分开，人工种子、模块重复和 verifier 路径产生可测试结构。由 verifier 过滤不意味着自然题同分布，长 CoT、验证花费和额外训练预算分别评价。仅用良性逻辑任务。Ch27 的数据合成、规则验收和偏差已有覆盖。

### [PROF](https://arxiv.org/html/2509.03403v1)

v1 §3.2 和 Tables2–4。Process Consistency Filter 逐步判据与结果正确性分开，错误路径仍可能答对；过滤方式与额外 judge 通道需要预算和归因。可见数学 benchmark 基线、平均采样和受限误检保留，不把步骤判据提升为证明。Ch33 已有过程信号、组集合和成本。

### [Transformers 4.56.1](https://github.com/huggingface/transformers/releases/tag/v4.56.1)

[4.56.0→4.56.1](https://github.com/huggingface/transformers/compare/v4.56.0...v4.56.1.patch) 七份。#40609 Llama4 MoE accuracy 回归、#40638 明示 dtype 优先与历史 torch_dtype alias，两个位置都显式才报互斥，#40696 GLM4.5V 视觉配置的 fallback。09-04 EmbeddingGemma preview 是旁支和另一个客户工件。保特定模型/Torch 路径兼容与未验证运行，未改长期接口分析。

### [Benchmark-Based Evaluation Robustness](https://arxiv.org/html/2509.04013v1)

v1 §§3–5，明确 paraphrase 和原题之间应保持真值与格式，模型家族、改写者和 scoring 各限定。不把组均值变化当所有题同方向，也没有全量人证改写语义严格等价。Ch66 已区分题目扰动、评价器替换及配置层相容性。

### [From Editor to Dense Geometry Estimator](https://arxiv.org/html/2509.04338v1)

v1 §§3–4，编辑器与生成器初始化对照、确定性 departure、对数标注量化共同作用。受测深度/法向标准的仿真与实景训练量不同，强鲁棒性依尺度和相机条件。已有 Ch23 的可消费几何、真值尺度和传感条件。

### [Transition Models](https://arxiv.org/html/2509.04394v1)

v1 §3.1–3.4 与 Tables1–4。用跨任意 t,s 的 state transition 目标替代只监督局部速度；前向/差分训练实现的费用、数据和稳定性另验。A100 BF16 batch256 derivative 微基准与 ImageNet 及 text-to-image 质量不可合并，1 NFE、CFG 以及后处理含义按表。Ch24 已分传递目标、实际步和单步成本。

### [Few-step Flow: Marginal-Data Transport Distillation](https://arxiv.org/html/2509.04406v1)

v1 §4.1–4.4、§5。推导在特定教师和速度假设下结合匹配与蒸馏，作者低步数质量留在具体对象与渲染协议；教师构建和优化、不同模态 decoder 及完整 3D 输出成本另账。Ch24 的轨迹、蒸馏和表示边界已覆盖。

### [NCCL 2.28.3](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2283/release-notes/rel_2-28-3.html)

09-04 release note 字段与 09-06 CUDA12 wheel 分开，GitHub 标签后出。experimental Device API 未保证 ABI、换 NCCL 需重编且此版 CMake 不支持。AlltoAll/Gather/Scatter 的 CE 路径限于支持的单 (MN)NVL domain、对称内存注册、zero CTA，其他路径另验；Blackwell 默认 CTA 32→16 行为可能下降，per communicator net plugin v11 与 P2P 默认值另属接口。Ch36 已区分主机 collective、device 编排、内存与拓扑适配，不从发行说明推算性能。


## 5. 缺口与下一步

以下是本窗终态保留项，不支持正面证据、Books 或无遗漏断言。只在指定原件到达后定点重开。

- [Daily §5 原停点](./_sources/DAILY_REUSE.md#原-daily-来源结果)所指历史页、必要原件及争议仍属各精确身份。混元整源与指定 OpenReview 论坛仍按用户停止。其余分开接收同窗的带日首方正文、正确历史档案或版本证据。
- [机构范围](./_sources/WEEKLY_ORG.md)：Ai2 Papers 与 News 分开。PI 按原 429 停止，Thinking Machines、Reflection、EverMind 的当代目录未恢复相合历史段。需对应窗的可读首方存档或具名一手事件。
- [09-03 原榜](./_sources/PAPER_DELTA.md)的 Replacement 只保实际前 683/732，本次按具体旧稿、日期冲突和修订定点，剩余原件只在具体事件被指到时恢复。具体窗外事件如 2025-09-08 的 arXiv New 已交相邻周。
- TensorRT-LLM 08-31 GitHub release 证明 rc2 源实现可读，08-30 只有 PyPI stub。若要确定 NVIDIA 包早一日的资格，需原厂当时的精确 wheel upload 字段或绑定工件的同期发布。

## 6. 复核

复核者：`/root/weekly_org`，独立于正文作者 `/root`。
结论：通过

- 核对 42 个周级家族的精确版本、支持对象、反证与 Books 处置，校准首批并抽核 CarDD、医疗检索、可插拔研究编排与 Agent RL 综述等排除。核 09-01、09-03 实际 New 标题、Replacement 范围、SGLang 启动与释放顺序、Megatron wheel 实际消费者、TensorRT-LLM 主与回补支线及 NCCL 支持条件。
- 按独立复核修正 GAM 为固定已学习原型查回，LLaVA-Critic-R1 对原标注数据做配对转换，直接用于强化学习，明确 MobiAgent 只收移动实证、两类提示协议各自不同，以及 OpenVision 2 的耗时与每芯片内存设备。共同引用的 Robix 证据沿 [09-02 Daily 的 Newton §19 独核](../../09/02/README.md#6-复核)及原 PDF，对已过的同族内容没有再评分。
- Ch51 对异步预取与资源回收做一处整合，独立实际写前与写后见到同一现场和两侧衔接，索引原值 `2a99dc9b70bbd491040640db87afbc5a8952b333` 保留。V3、Markdown 相对链接/锚点及工作区和索引的差异检查通过。
