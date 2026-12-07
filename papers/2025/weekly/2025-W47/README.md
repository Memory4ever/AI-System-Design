# Weekly Research — 2025-W47

**规范：** V3
**窗口：** 2025-11-16 ～ 2025-11-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:50:48+08:00

## 1. 结论

机器人训练要保留谁做了哪一个动作，推理恢复也要知道哪块状态实际还在。RECAP 的逐动作优势条件写入 Ch26，AnchorTP 的进程/设备失败分责写入 Ch56。Olmo 3 的分阶段工件与 METR 的固定样本测量说明，同一模型家族的训练记录、发布和外部测量必须分开核。

复用七份独立日级归档的 621 原表行。对 190 已知日期身份定位原公告与角色，另查周级机构和工程。本周 75 个家族完成作者审阅，46 标准、29 深入，其中 11 个既有家族的重要修订。Books 两处独立 PRE 和实际 POST 已通过。整周独立验收通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-ANTHROPIC | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 只对各日所见范围。 |
| SRC-GOOGLE-AI | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-META-AI | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-QWEN | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 只对各日所见范围。 |
| SRC-DEEPSEEK | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-MOONSHOT | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 只对各日所见范围。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止，沿原日记录整个来源不再抓取。 | 不适用 | 全部 Hunyuan 项维持停止。 |
| SRC-ZAI | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 只对各日所见范围。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 只对各日所见范围。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-MINIMAX | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 未恢复的历史片或具体争议以原 §5 为准。 |
| SRC-ARXIV | [复用七份 Daily 原行](./_sources/DAILY_REUSE.md#原-daily-来源结果)。[190 个已知身份的日期/席位](./_sources/PAPER_DELTA.md) 均定位。 | 受阻 | 具名首发冲突及不等价的 OpenReview、撤回项保留界限。 |
| SRC-MISTRAL | [官方 News](https://mistral.ai/news/) 当窗见 11-19 德国合作，历史归档沿前后月份共同约束。 | 已检查 | 合作公告无训练运行时方法或可实证新增。 |
| SRC-AI2 | [Olmo 3](https://allenai.org/blog/olmo3) 11-20 直达与作者工件可用；[Papers](https://allenai.org/papers) 正式目录无本周连续历史切片。 | 受阻 | 仅采用已证模型阶段材料，Papers 子段需有日期原始目录或具名原稿。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见 FLUX.1 Kontext 和后续模型，当前 Blog/滚动页未给完整本周历史。 | 受阻 | 需本周有日期的官方 Research/Blog 片或具名作者公告。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 内 11-17 π*0.6，[正文](https://www.pi.website/blog/pistar06) 与 arXiv 精确首稿绑定。 | 已检查 | 浏览入口可核具名当窗，命令行另遇 429；早作者技术报告与后来修订各自处理。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 当窗邻接 Nov12 Marble 与后续 December，当前可见入口止该历史段。 | 已检查 | 保留产品公开与技术机制证据的区别。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 和官方主页可见前 July2025 与后 2026 更新。 | 已检查 | 只覆盖留存公开条目。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 未提供跨窗的 2025 年日期段。 | 受阻 | 需官方历史片或具名稿件，零候选不推断无发布。 |
| SRC-AMI-LABS | [公开 Updates](https://amilabs.xyz/updates) 可核公开发布启动在 2026。 | 不适用 | 当窗不是这项入口的可见公开研究年代。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) Tinker 10-27 到 12 月公开研究，另前侧 11-07 News。 | 已检查 | 当前可见官方日期段无当窗新增机制。 |
| SRC-PRIME-INTELLECT | [研究 Blog](https://www.primeintellect.ai/blog) 10-27 open environments → 11-26 INTELLECT-3。 | 已检查 | 11-26 模型方法属后窗，本窗不延伸。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 月段和 GitHub 发布边界。定点 [Series B](https://sakana.ai/series-b/) 与 [招聘回顾](https://sakana.ai/swe-interview-2025/)。 | 已检查 | 融资及招聘记录无模型、优化或运行时新证据。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可核成立后的公开研究在后续年代。 | 不适用 | 没有当窗对应公共来源。 |
| SRC-MIND-LAB | [官方 Publications](https://macaron.im/mindlab) 所列公开研究为后续年代。 | 不适用 | 不将当下话题回填 2025 研究。 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 当窗前后边界；[MagiAttention 1.0.5](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.5) 精确 17 个 patch。 | 已检查 | 分布 attention sink 与组通信原型分开验收。 |
| SRC-EVERMIND | [官方目录](https://evermind.ai/blogs) 内 11-18 Beyond RAG 与 11-24 EverMemReRank。 | 已检查 | 文章直达只得外壳。仅依目录可辨认摄入、检索/QA 产品主张，无约束和对照，不评分。 |
| SRC-METR | [Research](https://metr.org/blog/) 历史相邻报告与 [11-19 Codex Max](https://metr.org/evaluations/gpt-5-1-codex-max-report/)。 | 已检查 | 仅安全的独立测量聚合，提供方版本视为已有产品身份。 |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条。[v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13 → [v2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0) 01-22。 [首包索引](https://pypi.org/pypi/torch/json) 2.9.1 11-12 → 2.10.0 01-22。 | 已检查 | 发布页和首次文件均在相邻边界，本窗无新正式状态。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条。[core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18。 [首包索引](https://pypi.org/pypi/megatron-core/json) 0.16.0rc0.dev120455 11-15 → 0.16.0rc0.dev103577 11-16 → 0.16.0rc0.dev132022 11-22 → 0.16.0rc0.dev101484 11-23。 中间 70 工件可定位发行索引。 | 已检查 | 本窗发行索引 70 个 rc0.dev 工件，正式 tag 无。版本计数不作稳定机制或第 70 个新设计。 |
| SRC-DEEPSPEED | [2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条、[3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条。[v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) 11-06 → [v0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) 12-09。 [首包索引](https://pypi.org/pypi/deepspeed/json) 0.18.2 11-06 → 0.18.3 12-09。 | 已检查 | 正式版本与包都只见窗外邻接。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 条。[v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14 → [v0.7.0](https://github.com/verl-project/verl/releases/tag/v0.7.0) 01-05。 [首包索引](https://pypi.org/pypi/verl/json) 0.6.1 11-14 → 0.7.0 01-05。 | 已检查 | 0.6.1 与 0.7.0 的邻接边界，本窗未见独立版本。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条。[v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03 → [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) 11-19 → [v0.11.2](https://github.com/vllm-project/vllm/releases/tag/v0.11.2) 11-20 → [v0.12.0](https://github.com/vllm-project/vllm/releases/tag/v0.12.0) 12-03。 [首包索引](https://pypi.org/pypi/vllm/json) 0.11.0 10-04 → 0.11.1 11-19 → 0.11.2 11-20 → 0.12.0 12-03。 | 已检查 | 0.11.1 与 .2 同一已存工程家族，另实际 RFC 定向实得 4，#28912 仅提案。 |
| SRC-SGLANG | [3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条、[4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条。[v0.5.5](https://github.com/sgl-project/sglang/releases/tag/v0.5.5) 11-07 → [gateway-v0.1.6](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.1.6) 11-17 → [gateway-v0.1.7](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.1.7) 11-17 → [gateway-v0.1.8](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.1.8) 11-17 → [gateway-v0.1.9](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.1.9) 11-17 → [gateway-v0.2.0](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.0) 11-17 → [gateway-v0.2.1](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.1) 11-17 → [gateway-v0.2.2](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.2) 11-17 → [gateway-v0.2.3](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.3) 11-17 → [v0.5.6](https://github.com/sgl-project/sglang/releases/tag/v0.5.6) 12-03。 [首包索引](https://pypi.org/pypi/sglang/json) 0.5.5.post2 11-12 → 0.5.5.post3 11-17 → 0.5.6 12-03。 | 已检查 | 核心 post3 11-17 先有 PyPI。8 个 Gateway 批录 label 不代新的包时间或首次实现。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条。[v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13 → [v3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0) 01-22。 [首包索引](https://pypi.org/pypi/triton/json) 3.5.1 11-12 → 3.6.0 01-21。 | 已检查 | 相邻正式发行无本周发布。与 Triton kernel 方法论文分开。 |
| SRC-FLASHINFER | [29 页](https://github.com/flashinfer-ai/flashinfer/releases?page=29) 10 条、[30 页](https://github.com/flashinfer-ai/flashinfer/releases?page=30) 10 条。[nightly-v0.5.2-20251115](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251115) 11-15 → [nightly-v0.5.2-20251116](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251116) 11-16 → [nightly-v0.5.2-20251117](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251117) 11-17 → [nightly-v0.5.2-20251118](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251118) 11-18 → [nightly-v0.5.2-20251121](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251121) 11-21 → [v0.5.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.3) 11-21 → [nightly-v0.5.2-20251122](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251122) 11-22 → [nightly-v0.5.2-20251123](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251123) 11-23。 [首包索引](https://pypi.org/pypi/flashinfer-python/json) 0.5.2 11-07 → 0.5.3 11-21 → 0.6.0rc1 12-18。 | 已检查 | 五个 nightly 首证与 stable diff 区分。0.5.3 真实 46 patch。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条。[v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11 → [v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1) 12-24。 [首包索引](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.7 10-22 → 2.28.9 11-18 → 2.29.2 01-07。 | 已检查 | 2.28.9 11-18 CUDA12 轮子是已有 tag 的分发角色。 |
| SRC-HF-TRANSFORMERS | [6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条。[v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) 10-14 → [v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) 11-25。 [首包索引](https://pypi.org/pypi/transformers/json) 4.57.1 10-14 → 4.57.2 11-25。 | 已检查 | 相邻正式版本和包无当窗发布。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 条。[v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03 → [v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) 03-07。 | 已检查 | 用相邻正式 tag 核范围，本窗无发行差额。 |
| SRC-RAY | [2 页](https://github.com/ray-project/ray/releases?page=2) 10 条、[3 页](https://github.com/ray-project/ray/releases?page=3) 10 条。[ray-2.51.1](https://github.com/ray-project/ray/releases/tag/ray-2.51.1) 11-01 → [ray-2.52.0](https://github.com/ray-project/ray/releases/tag/ray-2.52.0) 11-22 → [ray-2.52.1](https://github.com/ray-project/ray/releases/tag/ray-2.52.1) 11-28。 [首包索引](https://pypi.org/pypi/ray/json) 2.51.1 11-01 → 2.52.0 11-22 → 2.52.1 11-28。 | 已检查 | 2.52.0 首发与首包在 11-22 BJT，374 差分。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条。[2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15 → [2025-11-25](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25) 11-26。 | 已检查 | 2025-11-25 spec 晚于本窗；当窗 SEP 合并定向实得 4，#1852/#1863 草案差额见正本。 |
| SRC-TENSORRT-LLM | [5 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=5) 10 条、[6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条。[v1.2.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc2) 11-07 → [v1.2.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc3) 11-21 → [v1.2.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc5) 12-01。 [首包索引](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc2 11-07 → 1.2.0rc3 11-21 → 1.2.0rc4 11-25。 | 已检查 | 11-21 rc3，214 精确差分；相邻修订保 RC 身份。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条。[v0.6.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.1) 11-07 → [v0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0) 11-27。 | 已检查 | 受推理解耦和请求生命周期触发，运行时正式发布止前后边界。 |
| SRC-OPENREVIEW | 核已知 exact arXiv 日期。论坛端沿 [11-22 §5](../../11/22/README.md#5-缺口与下一步) 与对应日内有限查询。 | 受阻 | 指定 Google OpenReview 项停止；SceneDesigner 和 TokenSqueeze 的先公开归属分开保留。 |
| SRC-DEEPGEMM | TensorRT-LLM RC3 与 MagiAttention native 路径触发。[官方 release 入口](https://github.com/deepseek-ai/DeepGEMM/releases)。 | 已检查 | 依赖和局部合法 shapes。未见对独立运行时迁移的本窗证据。 |
| SRC-DEEPEP | [官方实现](https://github.com/deepseek-ai/DeepEP) 由 MagiAttention #145/#163 引用触发。 | 已检查 | 只按所用组内通信分支，未重扫历史。 |
| 补检：[arXiv 当日公告回放](https://archive.org/wayback/available) | [已知具名日期及范围差额](./_sources/PAPER_DELTA.md)，官方页的内页实际标题、分区和座号。 | 已检查 | 不是二次全量初筛，也不是无遗漏断言。 |
| SRC-MLCOMMONS | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-STANFORD-CRFM | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-LM-EVAL-HARNESS | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-MLSYS | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-USENIX | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-JAX | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-LLAMA-CPP | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-TORCHTITAN | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-KUBEFLOW | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-LLM-D | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-GATEWAY-INFERENCE | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-KUEUE | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |
| SRC-A2A | 按本周发布、日材料及候选检查依赖关系。 | 未触发 | 未形成独立需要追查的具名差额。 |

[机构定点](./_sources/WEEKLY_ORG.md) · [发行边界](./_sources/WEEKLY_PROJECTS.md) · [日级复用](./_sources/DAILY_REUSE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Cycle Detection in Agentic Applications](https://arxiv.org/html/2511.10650v1) | 2025-11-17 | 重复调用可能改变实参，也可能是失去进展。结合调用栈与内容表示估计循环。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。可观测状态、重试预算、终态和外部状态分别验证。 |
| [Temporal Constraint Processing in LLMs](https://arxiv.org/html/2511.10654v1) | 2025-11-17 | 看似遵循时间门可能只是读熟悉格式。用同约束不同书写形式和动作偏置对照。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [Preference Orchestrator](https://arxiv.org/html/2511.10656v1) | 2025-11-17 | 全请求共用固定多目标 reward 权重会把不同意图合并。改用从 prompt 提议目标权重的适配器。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 prompt 分类与偏好路由，有效性依奖励模型及训练分布。 |
| [Bayesian Evaluation of LLM Behavior](https://arxiv.org/html/2511.10661v1) | 2025-11-17 | 一次采样不能区分 prompt 难度和输出随机性。用每 prompt 后验，再比较随机重采与自适应采样。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [STaDS](https://arxiv.org/html/2511.10667v1) | 2025-11-17 | 即使标签预测正确，模型说出的决策因子仍可能不支撑该预测。把能力、可读性与特征影响分别测。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [Pre-Attention Expert Prediction](https://arxiv.org/html/2511.10676v1) | 2025-11-17 | 等待本层路由完成后才拉 expert 使访存串行。由同层 attention 前状态提前提议 expert 并保真路由。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)。路由预测只供调入与形状准备，实际 expert 派发受原选择约束。 |
| [Multi-Turn Answer Instability](https://arxiv.org/html/2511.10688v1) | 2025-11-17 | 多轮追问不是独立采样。测正确到错误、错误到正确的转移，并保题面重述对照。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [Multimodal Telephone Game](https://arxiv.org/html/2511.10690v1) | 2025-11-17 | 从单轮图文还原只看到一次误差。交替生成可观察概念逐轮合并或消失。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [Where does an LLM begin computing an instruction?](https://arxiv.org/html/2511.10694v1) | 2025-11-17 | 回答变了不代表已定位到指令计算起点。定点交换残差 slice 并比较多层输出翻转。 2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [π-Attention](https://arxiv.org/html/2511.10696v1) | 2025-11-17 | 局部环邻域成本低但深层覆盖需多跳。周期跳跃补全可达范围并与本地分支门控混合。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)。周期性稀疏只在预定的可见性、序长和内核形状下成立。 |
| [Co-EPG](https://arxiv.org/html/2511.10705v1) | 2025-11-17 | GUI planning 达标可能掩盖动作 grounding 错误。训练各自接收分开的新监督，可迭代重用成功轨迹。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。可观测状态、重试预算、终态和外部状态分别验证。 |
| [MergeBarrier](https://arxiv.org/html/2511.10712v1) | 2025-11-17 | 同源参数插值便利合法复用，也让发行者无法直接区分不可接受的合并。验证特定参数等价变换的授权和兼容边界。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。外来文本和模型输入不可自动取得下游调用或披露权限。 |
| [PISanitizer](https://arxiv.org/html/2511.10720v1) | 2025-11-17 | 仅在边界分类无法保证长材料输入安全。防御侧先筛受信域，再量化处理后原任务是否还可完成。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。外来文本和模型输入不可自动取得下游调用或披露权限。 |
| [Semantic Robustness in Guard Models](https://arxiv.org/html/2511.10665v1) | 2025-11-17 | 把防护分类的语义一致与原任务安全准确率分两道检验。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。外来文本和模型输入不可自动取得下游调用或披露权限。 |
| [Code-Switch Speech Translation](https://arxiv.org/html/2511.10670v1) | 2025-11-17 | 语音翻译可以给语内混用建立不同的表示对齐条件。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [Grounded Visual Factualization](https://arxiv.org/html/2511.10671v1) | 2025-11-17 | 把视觉属性的事实信号和应纠正错误的监督显式写进训练。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [Continual Learning for Text-to-SQL](https://arxiv.org/html/2511.10674v1) | 2025-11-17 | 已成功纠正的 SQL 轨迹可抽取查询示例、领域知识、分步和数据库事实的不同记忆。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)。记忆写入、索引内容、任务反馈资格和复用的状态分别验收。 |
| [Label Distribution Divergence for Demonstration Selection](https://arxiv.org/html/2511.10675v1) | 2025-11-17 | 示例候选用标签分布变化辅助筛选，检验同一大型答题模型消费例子的变化。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。采样分布、纠错信号与尚无代表性的数据分别校准。 |
| [Episodic Memory for Character AI](https://arxiv.org/pdf/2511.10652v1) | 2025-11-17 | 静态角色档案与对话中写入的历史检索分库存，并以近期消息提供短期上下文。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)。记忆写入、索引内容、任务反馈资格和复用的状态分别验收。 |
| [π*0.6 / RECAP](https://www.pi.website/blog/pistar06) | 2025-11-17 | 先把动作来源和执行结果解开，再用逐动作优势条件消费混合轨迹。 3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fleet-学习必须把部署干预与再部署组成版本循环)。补逐动作优势标签、专家实际纠正身份及执行端边界。 |
| [SGLang 0.5.5.post3](https://github.com/sgl-project/sglang/releases/tag/v0.5.5.post3) | 2025-11-17 | P/D decode 拆开已提交 KV、复用 prefix 引用与真正在途的 offload。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)。P/D 下 cache 句柄、复制与调度可观察事件有独立生命周期。 |
| [Active Knowledge Distillation on a Budget](https://arxiv.org/html/2511.11574v1) | 2025-11-18 | 每条语料都付教师 token 开销。基于学生不确定度选标，并保随机分量降低近视。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)。采样分布、纠错信号与尚无代表性的数据分别校准。 |
| [Positional vs Symbolic Attention](https://arxiv.org/html/2511.11579v1) | 2025-11-18 | 仅依据热图难区分 head 依赖位置还是符号。固定一项、扰动另一项给出类型条件与频率对照。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md)。位置外推实验与内容关联的因果边界分开。 |
| [The Anatomy of a Triton Attention Kernel](https://arxiv.org/html/2511.11581v1) | 2025-11-18 | 分页结构与 kernel 循环绑定掩码和 layout。可移植实现须比较分块 softmax 以及 server 生成 metadata 的总费用。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)。内核输入资格、分块归并与物理 KV 页持有是独立语义。 |
| [TimeStampEval](https://arxiv.org/html/2511.11594v1) | 2025-11-18 | 松散片段匹配会把恰差一句误识别成完全错或全对。分别核 boundary、格式、资源预算与检索辅助。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [Mind the Gap on AI Accelerators](https://arxiv.org/html/2511.11601v1) | 2025-11-18 | 同 framework 支持不能证明 backend 会接同一算子和精度。按设备、运行阶段与错误类别拆回归。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)。显存精度、其他运行时工作集与数据移动成本共同核算。 |
| [AnchorTP](https://arxiv.org/html/2511.11617v1) | 2025-11-18 | worker 退出后重启整个 TP 组会丢失仍活设备的有效状态。独立持有设备内存并按版本化区间重排。 3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#不规则-tp-恢复还要重新平衡-head-与-kv)。增加尚存 GPU backing 的 worker 恢复状态，区别设备失效后重放。 |
| [AIvailable](https://arxiv.org/html/2511.11621v1) | 2025-11-18 | 单卡部署无法消化实际混合旧 GPU。按模型请求规格和节点职责组合异构运行环境。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)。接纳、已占用资源与控制面调度边界要独立重验。 |
| [Energy Footprint of SLMs on Edges](https://arxiv.org/html/2511.11624v1) | 2025-11-18 | 平均功耗和 tokens/s 无法单独说明单请求能量。按设备与任务分开记录实际批次和用能口径。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)。显存精度、其他运行时工作集与数据移动成本共同核算。 |
| [EcoSpa](https://arxiv.org/html/2511.11641v1) | 2025-11-18 | 相连矩阵各自剪去一行会留下无法消费的维度。对相乘矩阵的行列对共同做重要性与稀疏计划。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。训练阶段、数据/运行状态和评估变化保持不同身份。 |
| [GroupRank](https://arxiv.org/html/2511.11653v1) | 2025-11-18 | Pointwise 无组内参照，listwise 大列表又超预算。局部组共同比较后校准跨组得分。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)。排序组、查询和检索结果来源保持可验证。 |
| [SpecQuant](https://arxiv.org/html/2511.11663v1) | 2025-11-18 | 超低位下大值直接截断会使原值域特性改变。用值域分布与运行时截断调整表示与 kernel。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)。显存精度、其他运行时工作集与数据移动成本共同核算。 |
| [OSGym](https://arxiv.org/html/2511.11672v1) | 2025-11-18 | 可重复 agent 评估要固定 OS 快照而非只记录 prompt。分开环境实例生命周期和轨迹采集。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)。执行环境、状态边界与流控分别验收。 |
| [Structure-Agnostic Co-Tuning](https://arxiv.org/html/2511.11678v1) | 2025-11-18 | 跨端大小模型参数形状不同，直接互换更新未必成立。用预测/蒸馏目标共同训练，在窄域接入。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)。教师候选、监督粒度和部署目标需要对齐。 |
| [Stratified Knowledge-Density Super-Network](https://arxiv.org/html/2511.11683v1) | 2025-11-18 | 多个模型宽度部署可共用训练状态，但直接截取会丢掉混在不同通道的能力。对齐子网后训练明确共享权重约束。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。训练阶段、数据/运行状态和评估变化保持不同身份。 |
| [Hierarchical Schedule Optimization](https://arxiv.org/html/2511.11688v1) | 2025-11-18 | 低 NFE 下均匀时间步未必是好起点。先寻找离散初始化，再局部改点位而保持稳定的间距。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样规则变化要结合质量、条件与每步成本。 |
| [Doubly Debiased Test-Time Prompt Tuning](https://arxiv.org/html/2511.11690v1) | 2025-11-18 | 压低预测熵会让 VLM 更自信也可能更错。用邻域检索和一致性条件修正测试时更新。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [MathVLM via Rendered Text](https://arxiv.org/html/2511.11704v1) | 2025-11-18 | 把文字渲染成像素增加一路信号，也可能只提供题面格式线索。分开图像保真和文字提示的贡献。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [Target-Balanced Score Distillation](https://arxiv.org/html/2511.11710v1) | 2025-11-18 | 统一的负提示可同时压住纹理与形状信息。受控地分配 SDS 目标间相对权重。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样规则变化要结合质量、条件与每步成本。 |
| [Harli](https://arxiv.org/html/2511.11729v1) | 2025-11-18 | 利用推理间隙做微调会把同一 HBM、填充与解码贡献放进竞争。联合 allocator、独跑/同跑延迟预测和调度。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)。接纳、已占用资源与控制面调度边界要独立重验。 |
| [Speculative Decoding in Decentralized Inference](https://arxiv.org/html/2511.11733v1) | 2025-11-18 | 远端传输等待可能让本地 draft 有空闲窗口。固定计算/通信轮次后比较可接纳推测长度。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)。验证决定正本 token，草稿的收益依接受率和调度。 |
| [ExpertAD](https://arxiv.org/html/2511.11740v1) | 2025-11-18 | 长尾动作共同训练会让不同动作特征抢同一容量。分配专用专家前分别核通用和少数动作支持。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。感知与动作可被选择性推理，低层执行责任仍独立。 |
| [Curiosity-Driven Quantized MoE](https://arxiv.org/html/2511.11743v1) | 2025-11-18 | 更细的音频路由不一定给该模型分组额外有效信号。分开测试量化和专家额外开销。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测语言模型上的量化路由训练配方，未改变共同精度—稀疏性验收。 |
| [Persona-Induced Bias in Multi-Agent Interactions](https://arxiv.org/html/2511.11789v1) | 2025-11-18 | 单 Agent 的 persona 偏向不足以预测多个角色之间怎样传播。对照单赋值和双方赋值的同任务行为。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [MiroThinker](https://arxiv.org/html/2511.11793v1) | 2025-11-18 | 增加推理 tokens 与增加环境交互是不同资源。分开工具接口、轨迹压缩和模型阶段。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)。摘要、工具交互及后续输入保留各自预算和可定位证据。 |
| [Entropy Calibration of Language Models](https://arxiv.org/html/2511.11966v1) | 2025-11-18 | 模型熵和参考文本分布的熵偏差与稀有尾部相关。把校准和输出多样性并验。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。训练阶段、数据/运行状态和评估变化保持不同身份。 |
| [TIMERIPPLE](https://arxiv.org/html/2511.12035v1) | 2025-11-18 | 视频 latent 各时间步都重算时会重复消费高度相关区域。根据相关性与时空位置决定哪类更新能等。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。采样规则变化要结合质量、条件与每步成本。 |
| [Group-Aware Reinforcement Learning for Output Diversity](https://arxiv.org/html/2511.12596v1) | 2025-11-18 | 只奖励单回答正确时，候选集合多样性可退。给分组分布提供目标以改变覆盖。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)。组内优势与目标得分是不同信号，需控制采样预算。 |
| [PID-Controlled Langevin Dynamics](https://arxiv.org/html/2511.12603v1) | 2025-11-18 | 固定采样控制在迭代不同阶段可能过冲。观察误差后选择带 P/I/D 历史的步进方案。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定有可用 score 的采样配置及局部数值证据，未形成继续替换的通用采样控制。 |
| [Server-Light Split Inference](https://arxiv.org/html/2511.11608v1) | 2025-11-18 | 可在已有层间切分上指定中间表示的压缩预算，再分别看通信、恢复损失和执行路径。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)。显存精度、其他运行时工作集与数据移动成本共同核算。 |
| [vLLM Context Pipeline Parallelism RFC](https://github.com/vllm-project/vllm/issues/28912) | 2025-11-18 | 变长 prefill 的分块预算按现有上下文计算开销，另将微批次身份与 request ID 分开。 2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)。接纳、已占用资源与控制面调度边界要独立重验。 |
| [Inside VOLT](https://arxiv.org/html/2511.13751v1) | 2025-11-19 | 仅增加 GPU backend 不能保证编译器理解 divergent thread 会合。让中间层显式表示并把硬件约束留到后端。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。实际 precision/compiler 和 runtime 版本约束逐沿执行链核证。 |
| [nanochat with DiLoCo](https://arxiv.org/html/2511.13761v1) | 2025-11-19 | 减少跨节点通信不能由稳定训练曲线代签模型能力。比较 DDP、全 DiLoCo 与转入的 hybrid。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)。局部优化步、通信频率、样本预算与网络时间分别对照。 |
| [Guaranteed DGEMM Accuracy with Tensor Cores](https://arxiv.org/html/2511.13778v1) | 2025-11-19 | 低位 Tensor Core 片积快，却可能打破完整双精度预算。依据有效指数跨度决定切片并守溢出检查。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。实际 precision/compiler 和 runtime 版本约束逐沿执行链核证。 |
| [FlakyGuard](https://arxiv.org/html/2511.14002v1) | 2025-11-19 | 重试成功不能辨认哪处代码修复了非确定失败。以动态调用轨迹缩小正式修复上下文。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。可观测状态、重试预算、终态和外部状态分别验证。 |
| [vLLM 0.11.1 / 0.11.2](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) | 2025-11-19 | 先核 batch-visibility、调度资源和 Torch/CUDA 边界，随后补四个相容性和调度补丁。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md)。调度可见性、抢占和 KV 归属各自随平台条件核对。 |
| [METR 独立评估 Codex-Max](https://metr.org/evaluations/gpt-5-1-codex-max-report/) | 2025-11-19 | 同一模型家族的新测量需要独立确认代理、任务长度和成功率口径。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [MagiAttention 1.0.5](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.5) | 2025-11-19 | 分布并行合并部分注意力时让可学习 sink 只进最终分母一次，并另测组内 dispatch/reduction。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)。内核输入资格、分块归并与物理 KV 页持有是独立语义。 |
| [OTCR](https://arxiv.org/html/2511.14766v1) | 2025-11-20 | 跨模态特征强相关会将重复载荷输给同一消费者。用带最优传输约束的瓶颈选择有限信号。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [Finetuning for Form Interaction](https://arxiv.org/html/2511.15168v1) | 2025-11-20 | 生成正确格式的测试代码也可能把表单字段映错。按字段和失败原因检查实际交互。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。可观测状态、重试预算、终态和外部状态分别验证。 |
| [DeepThinkVLA](https://arxiv.org/html/2511.15669v1) | 2025-11-20 | 语言推理和连续动作不必同形。共享上游策略，继续用独立 action decoder 与训练目标。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。感知与动作可被选择性推理，低层执行责任仍独立。 |
| [Olmo 3](https://allenai.org/blog/olmo3) | 2025-11-20 | 把同家族的预训练、阶段数据、可对照中间 checkpoint 和 SFT/DPO/RLVR 分开交付。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。训练阶段、数据/运行状态和评估变化保持不同身份。 |
| [How Modality Shapes ARC Reasoning](https://arxiv.org/html/2511.15717v1) | 2025-11-21 | 任务集均分会把表示读错与规则求解错混掉。切换输入模态核感知再看同规则执行。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [Chain of Summaries](https://arxiv.org/html/2511.15719v1) | 2025-11-21 | 一次摘要可能隐藏该留的支持。用后续询问挑缺段，并保每轮原证据资格。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)。摘要、工具交互及后续输入保留各自预算和可定位证据。 |
| [Rethinking Kernel Program Repair / RGym](https://arxiv.org/html/2511.15757v1) | 2025-11-21 | 重复编译、单测、数值比较与 wall time 是不同的修复验收。比较多阶段修复开销。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。实际 precision/compiler 和 runtime 版本约束逐沿执行链核证。 |
| [TB or Not TB](https://arxiv.org/html/2511.15767v1) | 2025-11-21 | 硬件测试 stimulus 的语法通过不能认证覆盖。以覆盖反馈构造 DPO 相对目标。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [3D Test-Time Scaling](https://arxiv.org/html/2511.15738v1) | 2025-11-21 | 用同评估预算描述单次上下文深度、并行答案数和迭代反馈轮数，再看何种错误在多数投票中扩大。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)。对照必须绑定受测主体、任务、采样协议及验收信号。 |
| [TF-CoVR v2](https://arxiv.org/html/2506.05274v2) | 2025-11-21 | 旧任务本周提前说明多相关目标的检索口径，并改列部分基线结果和域偏置。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。输入模态、对齐对象、目标信号和任务结果各自核验。 |
| [AgentSwift v2](https://arxiv.org/html/2506.06017v2) | 2025-11-21 | 旧工作流搜索本周新增不同任务和时间预算的反证，限定能迁移或将开销摊掉的条件。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。可观测状态、重试预算、终态和外部状态分别验证。 |
| [Cognitive Tools v2](https://arxiv.org/html/2506.12115v2) | 2025-11-21 | 补同模型 CoT 等对照和计算开销，原有可调用认知操作不重新计分。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)。可观测状态、重试预算、终态和外部状态分别验证。 |
| [RiskMM v2](https://arxiv.org/html/2508.07686v2) | 2025-11-21 | 在旧多主体协作规划中增加独立基线和通信噪声条件，明确部分失效而非全局安全。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。感知与动作可被选择性推理，低层执行责任仍独立。 |
| [TensorRT-LLM v1.2.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc3) | 2025-11-21 | 按候选配置调 draft 长度时，异步失败请求的取消和资源回收仍各有状态。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。实际 precision/compiler 和 runtime 版本约束逐沿执行链核证。 |
| [FlashInfer 0.5.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.3) | 2025-11-21 | 自动 Attention backend 先按架构与张量约束过滤，再作 heuristic 选择。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)。内核输入资格、分块归并与物理 KV 页持有是独立语义。 |
| [MCP 11 月规范草案的恢复与兼容修订](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/1852) | 2025-11-21 | 用同一恢复方式接续不同来源的流，并保开启 form elicitation 的旧客户端语义。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md)。连接和会话任务状态、版本兼容及能力协商是独立边界。 |
| [Ray 2.52.0](https://github.com/ray-project/ray/releases/tag/ray-2.52.0) | 2025-11-22 | 消费压力不仅由 downstream 等长队列判断，也能按活动任务数做并发预算。 重要修订，不重复评分。 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)。执行环境、状态边界与流控分别验收。 |

## 4. 证据与知识整合

只采用精确版本与原证据范围。实验数字是原作的指定条件，无本地运行证据。已保留的日级作者和独立复核不再按周重复计分。

### [Cycle Detection in Agentic Applications](https://arxiv.org/html/2511.10650v1)

[2025-11-17 New #2](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item2)。v1 §2、T2 和 §3.2。结构法和语义法各有漏报/误报，混合分支在作者标注的单 LangGraph 工作流中改善局部 F1；57 个循环阳性和不平衡标签使部署阈值须重验。事后判分不等实时停止权，重试与真实进度仍由运行时核验。

### [Temporal Constraint Processing in LLMs](https://arxiv.org/html/2511.10654v1)

[2025-11-17 New #6](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item6)。v1 §§3–4 尽量固定约束、换异常格式及强制反面答案。T2/3 的 2.8–8B 特定模型里模板变化显著且规模非单调；补训数据与任务为局部。可校订 eval 设计，不授所有 AR 架构的时间理解不可能，也不授生产定时行为。

### [Preference Orchestrator](https://arxiv.org/html/2511.10656v1)

[2025-11-17 New #8](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item8)。v1 §§4.1–4.3、§5 的有条件渐近结果与 §6 对照。train-time 与采样时目标权重建议均需把 reward 标度归一，评价器偏差、目标冲突和未见任务仍各自受限。MT-Bench 非全胜，不迁为稳定真实偏好接口。

### [Bayesian Evaluation of LLM Behavior](https://arxiv.org/html/2511.10661v1)

[2025-11-17 New #13](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item13)。v1 §§3–6 批式/顺序分别建模 pairwise preference 和 benign refusal。Greedy 的固定结果无法揭示同一 prompt 随机 variance；自适应 allocator 的停止规则依 prior、损失定义及模型版本，不能从假设推出全体安全率。

### [STaDS](https://arxiv.org/html/2511.10667v1)

[2025-11-17 New #16](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item16)。v1 §§3–4、§6.2–6.3 与 Fig4/5。遮蔽单特征或组并比较自陈排名与实际输出变化，受特征相关性和题表固定规则限制，LAO 不是真因果检查；高 PenAcc 也不代监管里对可解释性的验证。

### [Pre-Attention Expert Prediction](https://arxiv.org/html/2511.10676v1)

[2025-11-17 New #24](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item24)。v1 §§3–5 与 Fig1/8。两线性预测和 ranking-aware loss 利用 attention 前的同层表示，旨在把加载置于 attention 窗口，不用下一层内部作为提前输入。部署仍由实际 expert gate 校验，误预测会浪费 I/O 或发生 on-demand miss。V100 等 profile、同任务 exact 标价和停止点分账，不由 hit-rate 推预取端到端净收益。

### [Multi-Turn Answer Instability](https://arxiv.org/html/2511.10688v1)

[2025-11-17 New #30](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item30)。v1 §§3–5 上下文延续、无上下文及重述实验。部分模型从正确转错、变化率有异质性。一阶 Markov 只描述受测政策的局部近似，不能从静态最终稳态认定记忆机制或自动禁止合理修正。

### [Multimodal Telephone Game](https://arxiv.org/html/2511.10690v1)

[2025-11-17 New #32](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item32)。v1 §§3–4 的循环、概念共现和全保留样本截断，有限轮数使稳定共现不是无穷时间判断。受控 caption/generation 对照把语言和视觉两支合并，不能把相似度直接归训练数据因果或具备一套隐藏语义词典。

### [Where does an LLM begin computing an instruction?](https://arxiv.org/html/2511.10694v1)

[2025-11-17 New #36](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item36)、[2025-11-20 Replacement #696](https://web.archive.org/web/20251120120542id_/https://arxiv.org/list/cs/new#item696)。精确 v1 §§3.1–4 Fig2/4 在 minimal contrast 和小固定任务上，早晚位置的 swap 改变输出。只给干预位置、被使用表示及读出条件，不能寻找自然任务里的普遍起点。20日 Replacement 按修订收据复核。

### [π-Attention](https://arxiv.org/html/2511.10696v1)

[2025-11-17 New #38](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item38)。v1 §3 的可达图与 ring-local/skip gather 执行、§4 的 8×A100 BF16 工作负载。可达性来自固定 stride、块和足够层数；跨段 gather 要独立计带宽，不能把模型规模和执行参数当成原 RingAttention 因果对照。Ch22 已有远近状态与稀疏语义。

### [Co-EPG](https://arxiv.org/html/2511.10705v1)

[2025-11-17 New #43](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item43)。v1 §§4.1–4.3、§5.3–5.6及T4。规划候选由可控 GUI/grounding generator 提供奖励，再用成功轨迹改变定位次序，内容置信是标签代理，闭环改善可能依共同数据预算。只取授权界面的局部练习，不转成开放代理权限或安全证明。

### [MergeBarrier](https://arxiv.org/html/2511.10712v1)

[2025-11-17 New #47](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item47)、[2025-11-21 Replacement #675](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item675)。v1 §§3–4 有限同源 checkpoint 与模型融合对照。保护参数附近的线性连接，数据/输出/许可三者仍需独立验核，防御效果依被测合并规则及模型组合，不能扩为任意攻击或发布安全保证。21日后版分责见收据。

### [PISanitizer](https://arxiv.org/html/2511.10720v1)

[2025-11-17 New #52](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item52)。只读 v1 §§4–6 中防御输入、效用对照和误删边界。长输入注入的模型内分数仍是代理，标准/短上下文/良性指令实验不可互代。未保留任何攻击样本、绕过步骤或复现材料。Ch72 已分能力探针与 host 的可信工具授权。

### [Semantic Robustness in Guard Models](https://arxiv.org/html/2511.10665v1)

[2025-11-17 New #15](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item15)。§§3.1–3.2 以同语义改写集测标签翻转、用集合概率聚合作一致性目标；§§4.1–4.2 T2及后续训练比较以同一组的分箱结果观察阈值敏感性。保留语义等价标签可靠性、输出校准和误拒/漏放回归；稳定错判仍可能一致。只采用防御评价和训练范围，无绕过案例或生成流程。

### [Code-Switch Speech Translation](https://arxiv.org/html/2511.10670v1)

[2025-11-17 New #19](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item19)。原文语义空间对齐方法及 Table 1 比较单/分语言 projector，Tables 2–3 分同类语音、单语及合并评价。西英及测试语群、语言分段标注、语音编码器和衡量指标均限制可用性，不把 BLEU/COMET 局部差异等同真实交流容错。

### [Grounded Visual Factualization](https://arxiv.org/html/2511.10671v1)

[2025-11-17 New #20](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item20)。§§3.2–3.4 以存在、计数、OCR 等类别写训练 anchor 和反事实纠正信号，独立加入事实损失。§§4.4–4.7 有常规生成、消融与错误分布，受选任务、构造标签和输入视觉检测限制，不能把提示中事实信号当线上外生证据。

### [Continual Learning for Text-to-SQL](https://arxiv.org/html/2511.10674v1)

[2025-11-17 New #22](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item22)。§§3.1–3.2、Fig.2 区分轨迹提炼层和 HPA 模拟反馈。§§4.1–4.4、Tables 1–2 分在线和离线问题相同或不同，看执行准确率、记忆保留及失败分析。少量样本与代理反馈的运行不能推出真实标注者、跨数据库、持久访问权或所有 SQL 正确性。只保安全的记忆层与验收范围。

### [Label Distribution Divergence for Demonstration Selection](https://arxiv.org/html/2511.10675v1)

[2025-11-17 New #23](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item23)。正文 §3 选例和 7 项文本分类比较，Tables 2–3 区分大模型消费与辅助小模型切换。标签空间必须已知，示例预算、模型家族和任务分布限制收益，所得是本选例方案的经验，不替代开放式代理证据选择。

### [Episodic Memory for Character AI](https://arxiv.org/pdf/2511.10652v1)

[2025-11-17 New #4](https://web.archive.org/web/20251117071651id_/https://arxiv.org/list/cs/new#item4)。精确 v1 PDF §§3.2、5.2–5.4 的两次检索与三分式记忆；33 条有对照问题与 60 条 RAGAs 问题分别计，表 2 分 static、episodic、完整 metadata 和 RAG。单一 Van Gogh 作者任务，只有 LLM judge、RAGAs 与计时，未核持久可靠性、真人体验或原档案事实。非生物认知模型研究。

### [π*0.6 / RECAP](https://www.pi.website/blog/pistar06)

作者 Nov17 公告先于 [11-19 New #517](https://web.archive.org/web/20251119073418id_/https://arxiv.org/list/cs/new#item517) 与 11-20 v2。精确 [v1 §§IV-B、V-B、VI 与 Figs.7–8](https://arxiv.org/html/2511.14759v1) 的 Eq.2/3 用 critic 估单动作、按任务阈值出条件，专家实际纠正动作单独标正，普通动作即使同条轨迹也按估计。训练随机去掉条件以学无条件分支。对指定良性折衣和装配等任务，成功率与单位时间成功数不等价，现有硬件/记录/真机时长有约束。只扩展数据消费逻辑，执行守门、回退和人工干预保持独立。

### [SGLang 0.5.5.post3](https://github.com/sgl-project/sglang/releases/tag/v0.5.5.post3)

[精确 post2→post3](https://github.com/sgl-project/sglang/compare/v0.5.5.post2...v0.5.5.post3.patch) 156 patches。#12774 用 req.pop_committed_kv_cache 明确提交边界，再减保护 prefix 的计量；异步复制与请求对象状态释放各有时机。配置拒绝 Spec v2 同时启用 decode KV offload。LoRA target 下 speculative decode 与 FP4 MHA 皆限实际所列路径，未运行轮子与跨硬件回归。

### [Active Knowledge Distillation on a Budget](https://arxiv.org/html/2511.11574v1)

[2025-11-18 New #3](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item3)。v1 §3 的 randomized uncertainty 和 staged teacher labeling，§4 的分类对照。该策略改变被采样人群，要核罕见类召回、标签噪声、总 teacher 费用与多类预算。真实标签覆盖不由置信区间代签，属于受测分类方案。

### [Positional vs Symbolic Attention](https://arxiv.org/html/2511.11579v1)

[2025-11-18 New #8](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item8)。v1 §3.1–3.3 的 logits 依赖定义/排斥定理与 §§4–5 的合成 canonical tasks/频带；排斥用该构造、归一和定域，不能一概说模型 head 只干其一。改变 RoPE 频率和可用数据会同时改变评价，已有 Ch13 保位置约束和频带作用。

### [The Anatomy of a Triton Attention Kernel](https://arxiv.org/html/2511.11581v1)

[2025-11-18 New #9](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item9)。v1 §§4.3–4.7、§5 autotuning 和 §6 scheduler/integration，Prefill+GQA tile、split 规约和静态 launch 各改一个费用。不同 GPU/批型分建工作点，不能把 Triton DSL、CUDA/HIP 覆盖与全部部署性能当同一事实。

### [TimeStampEval](https://arxiv.org/html/2511.11594v1)

[2025-11-18 New #20](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item20)。v1 §§4–5 的句边界错误、最短 snippets、JSON 任务及 filter 前后对照。Gemini/OpenAI 各模型几种格式优势不同，fuzzy string filter 是候选生成，不替 exact time 区间。对题库受控结果只说明评价构造。

### [Mind the Gap on AI Accelerators](https://arxiv.org/html/2511.11601v1)

[2025-11-18 New #27](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item27)。v1 setup 和 §4–5 的 PyTorch/NVIDIA、Apple 与 Ascend 组合报告真实错误差额，注意部分索引随机输入本身可越界。半精度支撑、算子支持、静默回退和最终可用各有观测，不泛化所有型号或把配置覆盖当实际运行。

### [AnchorTP](https://arxiv.org/html/2511.11617v1)

[2025-11-18 New #41](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item41)。v1 §§III-A–C/IV，Algo1/Eq1/Figs2–5。长驻 daemon 持有存活 GPU 权重和 KV 的 IPC/版本 backing，目标 TP 以字节区间交集选择 no-op、P2P 或 reload，再预分配、按拓扑调度，缺 KV 选择性回放或丢弃。reload-minimal 以固定目标、同节点 peer reachability 和 reload 单价高于 P2P 为前提，生存内存不是失卡状态或请求完全保序。作者 nano-vLLM 受控 TFS/TTP 只证明所测形状，不代生产恢复。

### [AIvailable](https://arxiv.org/html/2511.11621v1)

[2025-11-18 New #43](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item43)。v1 §§3–5 与 Tables1–2 的原型支持对应部署路由和接口，不授任意跨驱动/精度兼容。原型节点有限，真实可用容量与网络 model graph dependency 仍应独立验收，不以启动包装替净吞吐或 SLO。

### [Energy Footprint of SLMs on Edges](https://arxiv.org/html/2511.11624v1)

[2025-11-18 New #46](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item46)。v1 §§V-A–F 与结果按本地 SLM、边缘设备、量化与 MMLU/HellaSwag/Winogrande 的 workload 划分。测量要保监控周期、输出和系统边界，不能把设备 TDP 或单功率转成同质量吞吐；本文章结论限实测组合。

### [EcoSpa](https://arxiv.org/html/2511.11641v1)

[2025-11-18 New #60](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item60)。v1 §§3.1–3.2、Fig2及T1/T2，从头训练与 LLaMA2-7B 微调两臂分别测试。允许成对移除前项输出和后项输入，计算及状态减少依结构路径真实执行；固定语料、参数率与 PPL 各核。已处理旧日精确争议不由此覆盖。

### [GroupRank](https://arxiv.org/html/2511.11653v1)

[2025-11-18 New #69](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item69)。v1 §§III-A/IV-B/V-A–C，组间排序用分布信号并以同一任务的分组生成/训练。跨组结果依候选分割及对读，控制再排序与全检索成本，不从 benchmark 单点宣布全库最优。

### [SpecQuant](https://arxiv.org/html/2511.11663v1)

[2025-11-18 New #76](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item76)。v1 方法与 T1–3，outlier 及变换后的小权重分别处理，实测 PPL、prefill 和显存不同。频域分量删除、附加权重重排、反量化和复用条件都要计费，特定精度硬件无法迁成通用净速。

### [OSGym](https://arxiv.org/html/2511.11672v1)

[2025-11-18 New #84](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item84)。v1 §§3.1–3.5/4.1–4.2 的去中心 OS 状态、硬件编排和数据入口。只取已授权非攻击桌面任务的隔离/重置验证，episode 被恢复不认证外部系统副作用或过度泛化。吞吐绑定实例规格和任务时长。

### [Structure-Agnostic Co-Tuning](https://arxiv.org/html/2511.11678v1)

[2025-11-18 New #89](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item89)。v1 §§4.1–4.4、§5.2–5.4 分配 proxy 和域适配策略。结构无关是训练信号接口条件，仍需对齐输入、模型能力和隐私。耗费同迭代交换、教师生成与本地训练，不能由较少通讯字节宣称总体胜出。

### [Stratified Knowledge-Density Super-Network](https://arxiv.org/html/2511.11683v1)

[2025-11-18 New #93](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item93)。v1 的 WPAC/PIAD 机制与 T1 的 ImageNet-1K 不同参数子网。可逆变换负责集中表达，多个小模型的独立对照仍需相等成本与训练人口。证据限 ViT 分类，不能直接部署 LLM。

### [Hierarchical Schedule Optimization](https://arxiv.org/html/2511.11688v1)

[2025-11-18 New #98](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item98)。v1 §§4.1–4.4 midpoint proxy、spacing penalty 和 §5 的 adaptive/robustness 测试。代理误差不等整体输出质量，训练/搜索和每启动成本都计；不由每次少 solver 步推出全任务和量化下净收益。

### [Doubly Debiased Test-Time Prompt Tuning](https://arxiv.org/html/2511.11690v1)

[2025-11-18 New #100](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item100)。v1 双路方法与 T2/3 的同分布/跨数据集对照。测试样本及检索库身份、优化次数、增强质量和旧类回归须独立。只采可检验视语调整，未知来源不授因果。

### [MathVLM via Rendered Text](https://arxiv.org/html/2511.11704v1)

[2025-11-18 New #112](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item112)。v1 §§3.2–3.4、§4.2 和 §5 的 encoders、渲染、fuse/path 消融。结果依 renderer、文本模板和合成训练人口。视觉训练替代对照不证明所有符号推导受益。

### [Target-Balanced Score Distillation](https://arxiv.org/html/2511.11710v1)

[2025-11-18 New #117](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item117)。v1 §§3.2–4、§5.2–5.4 在 text-to-3D / 图像评估分开纹理、shape 与独立评分。模型先验、相机与生成预算决定选择，单一偏好不认证真实几何或图像质量无退化。

### [Harli](https://arxiv.org/html/2511.11729v1)

[2025-11-18 New #133](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item133)、[2025-11-20 Replacement #702](https://web.archive.org/web/20251120120542id_/https://arxiv.org/list/cs/new#item702)。v1 §§4.1–4.4、§§5–6 与 §7 对照。显存余量与预计 deadline 要同数据路径判断，给训练步动态配资源却须不能借所有 slack。20日同族 Replacement 单列。预测偏差、不同真实 QoS 及切回成本不由同机作者数据保证。

### [Speculative Decoding in Decentralized Inference](https://arxiv.org/html/2511.11733v1)

[2025-11-18 New #136](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item136)。v1 §§2–3、T1–2 给同配置时的接受率、交互成本和 workload。机制成立依网络 latency 与目标 verify 成本，更多 draft/token 并不保证每次几何收益。Ch48 保 draft 与 verifier 共同前缀。

### [ExpertAD](https://arxiv.org/html/2511.11740v1)

[2025-11-18 New #143](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item143)。v1 方法与 T1–3 的盘内规划及稀有场景干预对照。只采用通用多任务感知和路由接口，不外推道路安全、闭环无碰撞或通用出行。

### [Curiosity-Driven Quantized MoE](https://arxiv.org/html/2511.11743v1)

[2025-11-18 New #145](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item145)、[2025-11-20 Replacement #703](https://web.archive.org/web/20251120120542id_/https://arxiv.org/list/cs/new#item703)。v1 §§3.2–3.3/5.2–5.5对照模型准确与时延。低比特与路由同时变化，局部专家增加成本而收益不足的反侧可见，不能搬到任意语言模型或宣称不同人口统计因果。20日 Replacement 另核。

### [Persona-Induced Bias in Multi-Agent Interactions](https://arxiv.org/html/2511.11789v1)

[2025-11-18 New #170](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item170)。v1 §§3–6 的双 Agent 及延伸任务受控协议，回复与交互角色要固定。不同 persona 出现的结果只能归受测模型、标签和输出分类，不映射真实人群，不代人际决策评估。

### [MiroThinker](https://arxiv.org/html/2511.11793v1)

[2025-11-18 New #172](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item172)、[2025-11-19 Replacement #899](https://web.archive.org/web/20251119073418id_/https://arxiv.org/list/cs/new#item899)。v1 §§3–5 及 §6 的训练配方、工具控制与交互规模变化。训练数据、模型合并及 query 预算共同改变，不把整体 leaderboard 归因于单独 interaction scaling。[11-19 v2](https://arxiv.org/html/2511.11793v2) 同族，§5.3 Fig.4 新增训练奖励和 GAIA 验证走势，同时明示训练环境与最后评估环境不同。交互对照图变 Fig.5，不额外计家族。

### [Entropy Calibration of Language Models](https://arxiv.org/html/2511.11966v1)

[2025-11-18 New #252](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item252)。v1 §4.1–4.3、§5.2–5.3 的合成/基座观察与幂律条件。参考不可完备、有限数据与温度调整会共同改变 tail 质量。已有 Ch28 分训练分布、校准和实际消费者，不把降温当免费恢复真熵。

### [TIMERIPPLE](https://arxiv.org/html/2511.12035v1)

[2025-11-18 New #292](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item292)。v1 §3.2–3.3 和 §§4.2–4.4 的相似性、估计与微分消融。相似度阈值、运动强度配置影响保真；端到端需另计块状态和 GPU 缓存，不用单阶段加速替扩散采样效果。

### [Group-Aware Reinforcement Learning for Output Diversity](https://arxiv.org/html/2511.12596v1)

[2025-11-18 New #592](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item592)。v1 §5.1–5.2 及 §6.1/6.5 的 uniform sampling 目标与 coherence 对照。训练 group、reward 和 dedup 规则都改变分母。相同题的有用路径更多不证明采样无偏、真实创造力或通用提升。

### [PID-Controlled Langevin Dynamics](https://arxiv.org/html/2511.12603v1)

[2025-11-18 New #597](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item597)。v1 §§3.1–3.3 和 §4 的图像/受限解采样。稳定条件和估计误差依被测映射；额外读取、求导或缓存历史有运行成本。局部步数没有余量外推任意生成质量或保证采样精确。

### [Server-Light Split Inference](https://arxiv.org/html/2511.11608v1)

[2025-11-18 New #33](https://web.archive.org/web/20251118073211id_/https://arxiv.org/list/cs/new#item33)。原文 §§3–4 按层激活稀疏选择与分配精度，用传输预算约束稀疏中间特征，Tables 1–3 分别测试视觉、AR 语言和多模态生成。Llama-2 条件下的传输延时不等不同网络的整次生成吞吐；单步激活恢复方法、跨端切分、模型与容量都需复核。已有 Ch54 按生命周期计内存和移动成本的分责可承载。

### [vLLM Context Pipeline Parallelism RFC](https://github.com/vllm-project/vllm/issues/28912)

原 RFC 11-18 创建，Vanilla PP、CPP Phases 1/2、Tests 指定先分请求、再支持单请求多 chunk 共 InputBatch。后者会影响按 req_id 记状态；作者初比中 request-level PP 的 TTFT 可变差。依异步调度/通信，FLOPs 预算不等实测时间，最终未证明可用的 SLO 或 release。通用 pipeline 空泡、预算和粒度由既有 owner 承载。

### [Inside VOLT](https://arxiv.org/html/2511.13751v1)

[2025-11-19 New #20](https://web.archive.org/web/20251119073418id_/https://arxiv.org/list/cs/new#item20)。v1 §§4.2–4.4、§5.1–5.4 的编译 IR 和开放 GPU ISA 扩展、主机内存 API 案例。分开功能覆盖、分歧管理和真实硬件测量。有限 kernel/微基准不是所有 GPU 或训练推理净速。

### [nanochat with DiLoCo](https://arxiv.org/html/2511.13761v1)

[2025-11-19 New #30](https://web.archive.org/web/20251119073418id_/https://arxiv.org/list/cs/new#item30)。v1 §3、T1、§4.2–4.3。训练条件下降低同步频率，验证损失和 CORE 任务出现不同折损，hybrid 折中未消除差异。数据顺序/本地更新时步与移交调参不能合并为一般 WAN 扩展结论。

### [Guaranteed DGEMM Accuracy with Tensor Cores](https://arxiv.org/html/2511.13778v1)

[2025-11-19 New #44](https://web.archive.org/web/20251119073418id_/https://arxiv.org/list/cs/new#item44)。v1 §§3–6 的 slice 表示及误差/指数界，§5.2–5.4 的截取和 GPU 选择。保证依位宽、舍入和积累条件；混合精度策略需计乘积重组及 very-wide range 回退，算子对照非 LLM 集群 net performance。

### [FlakyGuard](https://arxiv.org/html/2511.14002v1)

[2025-11-19 New #139](https://web.archive.org/web/20251119073418id_/https://arxiv.org/list/cs/new#item139)。v1 §§III-A–D/IV-A–G 的路径、test 拆解/patch 移植和部署评估。只取授权且正常 flaky 测试修复，受限日志与有限模型对比不能授权自动改生产或保证根因全复现。保回归与重试权，版本日期由 Nov19 New 直接限定。

### [vLLM 0.11.1 / 0.11.2](https://github.com/vllm-project/vllm/releases/tag/v0.11.1)

主版本精读取 #27660/#27856/#28787，无逐项重考累计记录。批次不变性是具体 torch.compile 路径，末段 chunked prefill 和抢占需配对；PyTorch 2.9/CUDA 12.9 是构建角色。[11-20 .2 精确 4 patch](https://github.com/vllm-project/vllm/compare/v0.11.1...v0.11.2.patch)：SM100 CUTLASS 宏 #28938、Ray 多节点地址 #28873、spec TP 配置断言 #29036、FlashAttn MLA async scheduling #28990。故同家族记具体增量，不推广到全部后端。

### [METR 独立评估 Codex-Max](https://metr.org/evaluations/gpt-5-1-codex-max-report/)

评估任务和预期长度来自固定 agent/scaffold 样本，显示 50% 约 2h42 (75–350 min)、80% 约 30 min (9–80 min)。估计受任务选择、基于人类时长拟合、上限预算、模型可用 API 和评审约束；50%/80% 是每个时长条件下的不同成功概率，不是同一模型必然可以自主运行的时间或工程生产率。只用公开聚合，不收攻击任务、轨迹、工具路径或放大能力方法。官方产品新闻复用原日报身份。

### [MagiAttention 1.0.5](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.5)

[1.0.4→1.0.5](https://github.com/SandAI-org/MagiAttention/compare/v1.0.4...v1.0.5.patch) 共 17。#164 optional learnable sink 与已归并 logsumexp 结合，梯度也随该分母，不能给每分片重复加 sink。#145/#163 的本地组通信实验基于 DeepEP，grouped dispatch/reduce 和去显式 concat/cast 受布局、设备和后端前置条件约束，不证明 RC/生产冗余或延迟。

### [OTCR](https://arxiv.org/html/2511.14766v1)

[2025-11-20 New #5](https://web.archive.org/web/20251120120542id_/https://arxiv.org/list/cs/new#item5)。v1 §§3.2–3.4 和 §4.2–4.4 的 sinkhorn/瓶颈与模态消融。估计依 cost、边际与 representation 假设，信息压缩、实际 GPU 费用、缺模态鲁棒性分别核。官方 Nov20 New 解除跨月日期缺口，保任务范围。

### [Finetuning for Form Interaction](https://arxiv.org/html/2511.15168v1)

[2025-11-20 New #170](https://web.archive.org/web/20251120120542id_/https://arxiv.org/list/cs/new#item170)、[2025-11-21 Replacement #704](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item704)。v1 §§III–V 与字段分层对照。被测 Selenium 场景是授权表单功能测试，画面元素目标、正确输入、提交权限、最终副作用分别核。11-21 Replacement 只判断有无实质/兼容变化。

### [DeepThinkVLA](https://arxiv.org/html/2511.15669v1)

[2025-11-20 New #388](https://web.archive.org/web/20251120120542id_/https://arxiv.org/list/cs/new#item388)。v1 §§3.2–3.3、§4.2/4.3 任务与分阶段对照。保视觉和动作消费角色、不把训练奖励或受控少数具身任务当通用运动规划/生产保证。

### [Olmo 3](https://allenai.org/blog/olmo3)

[Ai2 公开工件合集](https://huggingface.co/collections/allenai/olmo-3) 和发布页明确 base、midtraining、long-context 与后训练从属。同名 7B、32B、Instruct/Think、7B RL Zero 是不同训练入口，不能混比较。作者吞吐/数据能力段也同时改变软件、token 和 recipe；不能单因果到某阶段。后续 arXiv 为独立时间角色，不回填此次首发没有的证据。

### [How Modality Shapes ARC Reasoning](https://arxiv.org/html/2511.15717v1)

[2025-11-21 New #8](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item8)。v1 §§4.1–4.2、§§5–6 的 ARC 操作、模型可见性与误差归因。多模态对照仍有投到不同 token 密度/视觉预处理的混杂，基于明确 grid 规则的结果不能认证世界理解。

### [Chain of Summaries](https://arxiv.org/html/2511.15719v1)

[2025-11-21 New #10](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item10)。v1 §§3–5 迭代问答和摘要预算。追问依限定任务、模型以及摘要长度，模型评分/词重叠与源文证据充分性分开；遗漏可在后续继续积累。

### [Rethinking Kernel Program Repair / RGym](https://arxiv.org/html/2511.15757v1)

[2025-11-21 New #31](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item31)。v1 §§3.1–3.3/§5.1/5.3，受控 kernel 功能/正确性修复；对编译失败、测试通过与数值容差分别计例。成本依测试覆盖与配置，不提供漏洞利用或安全证明，不由通过样本签发语言/硬件全面支持。

### [TB or Not TB](https://arxiv.org/html/2511.15767v1)

[2025-11-21 New #36](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item36)。v1 §III-B–C 固定 CID12/CVDP 和覆盖窗口，在受控 Verilog testbench 中把可运行与覆盖率分开。Coverage 仍是已定义约束的工具读数，不代逻辑等价、正式验证或真实芯片行为。

### [3D Test-Time Scaling](https://arxiv.org/html/2511.15738v1)

[2025-11-21 New #21](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item21)、[2025-11-24 Replacement #636](https://web.archive.org/web/20251124073251id_/https://arxiv.org/list/cs/new#item636)。精确 v1 §§3.1、4.2，Figs.2/4 控固定轴并量度 thinking budget / accuracy；同一竞赛题小集合，多轮的错误判定可向后传播，投票也可使共错占优势。LLM Judge 和人工评审分开，§4.3.3 排除不能调用提交 API 的一题，不能推断同成本或更长时通用赢。仅取良性数学与抽象评价，11-24 Replacement 交后周。

### [TF-CoVR v2](https://arxiv.org/html/2506.05274v2)

[2025-11-21 Replacement #572](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item572)。对照 [v1](https://arxiv.org/html/2506.05274v1) 与 v2 Fig.2、实验评价段和现有 CoVR 对照表；v2 增加 automatic triplet 图、多目标 mAP@K 的明确定义，部分基线数据改变，仍是 180K 训练和 473 测试查询的同一体育素材设计。保留旧身份，域内预训练与动作/视频采样边界不能作开放视频检索性能。

### [AgentSwift v2](https://arxiv.org/html/2506.06017v2)

[2025-11-21 Replacement #575](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item575)。对照 [v1](https://arxiv.org/html/2506.06017v1) 与 v2 表、Fig.3/4/5 和 Appendix 追加 wall-clock、五个其余搜索任务及少样本适配。结构/节点配置分层与不确定性驱动 MCTS 是已有机制；新增目标切换后只验有限模型、30 个适配例、日志与运行预算。仅取良性工具任务和总体效率，不扩大到自动进攻或真实权限。

### [Cognitive Tools v2](https://arxiv.org/html/2506.12115v2)

[2025-11-21 Replacement #585](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item585)。对照 [v1](https://arxiv.org/html/2506.12115v1) 与 v2 Table 3、Appendix A.1/A.4、§B.3。加入多种显式 CoT 对照、工具调用协议伪码和受测成本；工具提示仍人工固定，数学任务、特定评审和 token/模型预算限制归因，不能据此判通用思维改进或让工具自动获资格。无生物结论。

### [RiskMM v2](https://arxiv.org/html/2508.07686v2)

[2025-11-21 Replacement #606](https://web.archive.org/web/20251121073745id_/https://arxiv.org/list/cs/new#item606)。对照 [v1](https://arxiv.org/html/2508.07686v1) 与 v2 Methods/Experimental Analysis。Table I 增列 CooperRisk 等端到端比较语境，加入 V2X 噪声强度下的退化边界说明，保持风险图对规划融合的原职责。实验证据只属论文运算及受测交通环境，未证明零碰撞、对所有通信故障或可部署安全。

### [TensorRT-LLM v1.2.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc3)

[rc2→rc3](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.2.0rc2...v1.2.0rc3.patch) 精确 214。#8194 的 Stage 1 在配置提示条件下选 draft 长度；#9155 为失败请求资源状态的取消路径，不是远端 KV 实际释放的实测。#8910 限定 EAGLE FP8 target+BF16 draft 与 chunked prefill；#8750 针对具体 clear-path connector。此材料仅为 RC 机制及约束。

### [FlashInfer 0.5.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.5.3)

[0.5.2→0.5.3](https://github.com/flashinfer-ai/flashinfer/compare/v0.5.2...v0.5.3.patch) 46 patches。suitable_auto_backends 按 dtype/布局/架构输出可选候选，后端实际启动还要过本地条件。#2053 XQA MLA 和 #2081 FP8 输出是指定内核延伸，非所有输出模式。与相邻 nightly 只记一次精确差分，无系统最优吞吐的证据。

### [MCP 11 月规范草案的恢复与兼容修订](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/1852)

[#1852 的实际 patch](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/1852.patch) 11-21 BJT 合入草案，是否继续读由客户端决定，用带事件 ID 的 GET 接续 GET/POST 发起的已断开流；事件 ID 需保 stream 分域。11-22 BJT [#1863 patch](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/1863.patch) 保 form 请求可省 mode、接收端按 form 解码。仅采用 draft 文本与 schema；换流、请求和已做副作用分开，恢复未承诺 exactly-once、会话授权或 SDK 都实现。11-25 正式规范交 W48，不用草案先证成熟普及。

### [Ray 2.52.0](https://github.com/ray-project/ray/releases/tag/ray-2.52.0)

[2.51.1→2.52.0](https://github.com/ray-project/ray/compare/ray-2.51.1...ray-2.52.0.patch) 374。#58163 调并发上限 backpressure，调度条件在活动 tasks、流处理与输入对象控制间保存相对边界。#58333 明确 pub/sub 的可选 token 身份认证，只作防御性授权分工，认证也不能判下游对象操作权限。主包停止支持 Python 3.9 是分发/兼容条件，非每个构建脚本同时删掉。版本无横向部署吞吐复现。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。指定原件到达后才定点重开。

-七份 [Daily](./_sources/DAILY_REUSE.md) 的安全停止、日级来源状态和未决争议维持各自边界。腾讯混元来源和用户指定的 Google OpenReview 项继续停止。其它同族 arXiv 日证不能代替精确论坛首公开材料。
- Ai2 Papers、BFL 历史研究段与 Reflection 上下文缺确定性覆盖，仅在 [相应来源](./_sources/WEEKLY_ORG.md) 恢复日期可信的官方截段或可绑定原工件时定点重开。当前已核确日的其他目录/释放物不受这个缺口影响。
- [SceneDesigner](https://arxiv.org/abs/2511.16666v1) 11-21 arXiv New 和项目较早页面时间冲突。只以同机制论坛的可信公开日、已有作者版本或 11-21 独立实质改动恢复。TokenSqueeze 的可读 arXiv 日证亦不替代可能改变归属的具名论坛日期。其余范围限定见 [具名表](./_sources/PAPER_DELTA.md)。
W48 接力。FastMMoE 2511.17885 归 11-25 的 arXiv 原日公告，原 [11-23 Daily](../../11/23/README.md#5-缺口与下一步) 只给日期界。11-24 的 Sketch-Guided Video 精确 New #360、Test-Time 3D Scaling Replacement #636 等若见不同机制，要先和本窗精确正文对照，不能用发现日替代。11-24 EverMemReRank 单独声明，11-25 MCP 规范、11-26 INTELLECT-3 和之后首发各按真实日期处理。

## 6. 复核

复核者：`/root`，独立于正文和书稿作者 `/root/weekly_projects`。
结论：通过

Ch26 RECAP 已独立核精确 v1 §§IV-B/V-B、实际前后完整邻段、只新增一段及原索引对象 1e045976602573fd82ebbd0c2cef61dc44054735。Ch56 AnchorTP 已独立核 §§III-A/C、Eq.1、§VII、实际前后完整邻段、只新增一段及原索引对象 7e4a2e05d961f4615dac9aef1ba0c1eb3a7745a5。两项 PRE 与 POST 通过，未改变原索引。


核七份实际自然日和 621 条原表行、190 个日榜具名身份、75 个逐项证据和 Books 处置。逐项核新研究、软件首包、正式版本、早披露、重要修订及外部评估各自的证据角色。直接检查 RECAP 原 v1 的动作条件、AnchorTP Eq.1 的开销假设、MagiAttention 部分归并、vLLM 的配套测试和回归、METR 估计区间与 Olmo 3 原工件角色。对 11-21 Replacements、FlashInfer、MCP 草案与后周正式版、SGLang Gateway tag 与早首包以及防御评价按角色审阅。按重复、日期、范围、安全及辅助发现抽检排除项，论坛停止和无法固定同正文关系保持精确限制。V3、831 个相对链接、工作区与暂存区的格式差异检查均通过。
