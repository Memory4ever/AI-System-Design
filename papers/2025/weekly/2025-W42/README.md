# Weekly Research — 2025-W42

**规范：** V3
**窗口：** 2025-10-12 ～ 2025-10-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:12:10+08:00

## 1. 结论

NCCL 2.28.7 的 communicator revoke 将停止通信和资源释放分成两步，已落实到 Ch36。PyTorch 2.9 的稳定 shim 和上层 API、verl 权重交换和训练策略校正、Dynamo 的路由记录和物理 KV，分别需要独立验收。RTFM 的位姿索引只缩小每次生成读取的历史范围。

七份已验收 Daily 实际覆盖 10-12～10-18，沿各自明确授权的七个完整自然日补充窗口。393 个原表行形成 393 个精确键，沿原日决定重用。与当前窗不同的 [Git 旧稿](./_sources/LEGACY_2040758.txt)只供具名差额。周级共审阅 23 个家族，深入 15 项、标准 8 项，12 个重要修订不重复计分。Books 整合 1 项，已有覆盖 19 项，仅报告 3 项。独立复核已通过，外部限制见 §5。

## 2. 来源覆盖

[七个自然日复用](./_sources/DAILY_REUSE.md) · [机构原件](./_sources/WEEKLY_ORG.md) · [精确工程](./_sources/WEEKLY_PROJECTS.md) · [具名补查](./_sources/PAPER_DELTA.md)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ANTHROPIC | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-GOOGLE-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-META-AI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-QWEN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-DEEPSEEK | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-MOONSHOT | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-TENCENT-HUNYUAN | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 混元全源及已经识别的同身份材料保留原停点，需用户明确恢复授权。 |
| SRC-ZAI | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BYTEDANCE-SEED | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-BAIDU-ERNIE | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 已检查 | 覆盖限每份报告对应的实际范围。 |
| SRC-XIAOMI-MIMO | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MINIMAX | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-ARXIV | [复用七份 Daily 的原始执行范围](./_sources/DAILY_REUSE.md#原-daily-来源结果)。 | 受阻 | 需当期原始入口或具名带日原件，定点沿原 Daily 的 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可见 09-09 机构融资 → 10-24 Studio。 | 已检查 | 相邻技术发布区间，无本窗具名新技术。 |
| SRC-AI2 | [Research](https://allenai.org/research?o=45)、[相邻页](https://allenai.org/research?o=36) 与 [Papers](https://allenai.org/papers) 分开。可见 10-01 DataVoyager 与 10-24 Knowledge Cutoffs 邻接边界。 | 受阻 | Papers 需本窗可定位历史切片或具名首方原件，当前 News 不代论文日期。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) Kontext 05-29 → FLUX.2 11-25；[Blog](https://bfl.ai/blog) Adobe/Kontext 09-25 属早侧已证。 | 受阻 | 可用首方 Blog 历史切片不足以关闭当窗，需明确日期的同窗档或具名发布。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 早期读取 429 继续停，此前已证 [Knowledge Insulation](https://www.pi.website/research/knowledge_insulation) 仅作早侧角色。 | 受阻 | 取得正常可读的 10-12～18 某具名正文或当期归档后定点处理。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 09-16 Marble 限量 → 10-16 [RTFM](https://worldlabs.ai/blog/rtfm) → 11 月后续开放。 | 已检查 | 当期原文、空间参考帧与交互渲染。不同于上次 Marble 导出。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 机构消息到 2026-07-26 项目合作。 | 已检查 | 可见带日历史段，无本窗技术原件。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom) 可见近期与 08-09 [作者原文](https://reflection.ai/blog/building-frontier-open-intelligencence)。 | 受阻 | 需覆盖 10-12～18 当时官方日期切片或已知一手技术材料。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 所见 2026-03-10 对外启动。 | 不适用 | 本窗早于对外发布入口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-29 LoRA → 10-27 Tinker 已见技术篇；[News](https://thinkingmachines.ai/news/) 的 10-01 服务公告另证。 | 已检查 | 早期 Tinker 与后续技术文按各自窗口消费。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 Environments Program。 | 已检查 | 两侧范围只认当前具名带日官网。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 10-03 行业合作 → 10-16（当地日）的 [ShinkaEvolve 续篇](https://sakana.ai/icfp-2025/) → 10-30；正文原时区时间核归北京 10-15。 | 已检查 | 同家族具体比赛案例，采用良性工作流和受限结果。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可核首发布 2026-05。 | 不适用 | 早于对外项目。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 最早核到 2025-12-01，[Publications](https://www.mindlab.im/publications) 在其后。 | 不适用 | 已证发布流始于此窗后。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) MAGI-1，另查 GitHub MAGI-1 与 [MagiAttention release 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) v1.0.3→v1.0.4。 | 已检查 | MAGI-1 发布页无公开 release 行。v1.0.4 为精确 October 记录，README 九月句只当更早渠道线索。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 可读 09-30 LoCoMo 与 11-18/24/26 的后续公告。 | 已检查 | 限当前可见历史技术目录，09-30 归 W40。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 Pilot study → 10-14 [MALT](https://metr.org/blog/2025-10-14-malt-dataset-of-natural-and-prompted-behaviors/)，[Updates](https://metr.org/updates/) 与 [Notes](https://metr.org/notes/) 各自查近段。 | 已检查 | 只采用防御评价、良性控制与自然／提示数据的有效性差；不收危险样本或构造。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条、[第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条 [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16 → [v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13；[PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15 → 2.9.1 11-12。 | 已检查 | 10-15 PyPI 首包，10-16 北京 GitHub 和同日 Blog，核原 UTC 和 scope。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条 [core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18；[PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.14.0 10-08 → 0.16.0rc0.dev104455 10-30。 | 已检查 | 10-08 GA 两渠道在上一窗；无新版本角色。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条 [v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0) 10-08 → [v0.18.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.1) 10-24；[PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.18.0 10-08 → 0.18.1 10-24。 | 已检查 | 0.18.0 与 0.18.1 位于两侧。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条 [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15 → [v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14；[PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16 → 0.6.1 11-14。 | 已检查 | 0.6.0 正式 tag 10-15、Python wheel 10-16。精确增量及关键 PR 定点。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条 [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03 → [v0.11.1](https://github.com/vllm-project/vllm/releases/tag/v0.11.1) 11-19；[PyPI vllm](https://pypi.org/pypi/vllm/json) 0.11.0 10-04 → 0.11.1 11-19。 | 已检查 | 0.11.0 在前窗，0.11.1 后；下游迭代不算上游新发布。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条、[第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条 [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) 10-07 → [v0.5.4](https://github.com/sgl-project/sglang/releases/tag/v0.5.4) 10-26；[PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.3.post1 10-10 → 0.5.3.post2 10-16 → 0.5.3.post3 10-17 → 0.5.4 10-24。 | 已检查 | 正式 0.5.3 后在本窗有 post2/3 首包，两个 exact 比较 171／15。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条 [v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21；[PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14 → 3.5.1 11-12。 | 已检查 | 3.5.0 首 PyPI 10-14，正式 GH 日志 10-21。 |
| SRC-FLASHINFER | [第 34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 条、[第 33 页](https://github.com/flashinfer-ai/flashinfer/releases?page=33) 10 条 [nightly-v0.4.0-20251011](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251011) 10-11 → [nightly-v0.4.0-20251012](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251012) 10-12 → [nightly-v0.4.0-20251013](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251013) 10-13 → [nightly-v0.4.0-20251014](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251014) 10-14 → [v0.4.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.4.1) 10-14 → [nightly-v0.4.1-20251015](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251015) 10-15 → [nightly-v0.4.1-20251016](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251016) 10-16 → [nightly-v0.4.1-20251017](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251017) 10-17 → [nightly-v0.4.1-20251018](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251018) 10-18 → [nightly-v0.4.1-20251019](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.1-20251019) 10-19；[PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.4.0 10-09 → 0.4.1 10-14 → 0.5.0rc1 10-30。 | 已检查 | 0.4.1 首包及稳定 release/随后 nightlies 区分，精确 22。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条 [v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07 → [v2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) 10-18 → [v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11；[PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.3 09-06 → 2.28.7 10-22。 | 已检查 | 2.28.7-1 GitHub 为 10-18，CUDA12 PyPI 分发在下一窗。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条 [v4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0) 10-04 → [v4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) 10-14 → [v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) 11-25；[PyPI transformers](https://pypi.org/pypi/transformers/json) 4.57.0 10-04 → 4.57.1 10-14 → 4.57.2 11-25。 | 已检查 | 4.57.1 exact 六份差分。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条 [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15 → [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) 10-20。 | 已检查 | 0.16.0-rc0 和 rc1 各为窗口两边。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条 [ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0) 10-11 → [ray-2.50.1](https://github.com/ray-project/ray/releases/tag/ray-2.50.1) 10-19；[PyPI ray](https://pypi.org/pypi/ray/json) 2.50.0 10-11 → 2.50.1 10-18 → 2.51.0 10-29。 | 已检查 | 2.50.1 首 PyPI 10-18，GitHub 次窗。exact 3 份。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条 [2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 协议两侧发行，未用消费方版本代表新协议。 |
| SRC-TENSORRT-LLM | [第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条 [v1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) 09-30 → [v1.2.0rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0.post1) 10-14 → [v1.2.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc1) 10-22；[PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc0 09-30 → 1.2.0rc1 10-22。 | 已检查 | 10-14 rc0.post1 为独立后缀版，距 rc0 exact 51 份。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条 [v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19 → [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) 10-14 → [v0.6.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.6.0) 10-28。 | 已检查 | 10-14 0.5.1 相对 0.5.0 共 238 份，定点 KV lifecycle 与取消路径。 |
| SRC-MLCOMMONS | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-STANFORD-CRFM | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-LM-EVAL-HARNESS | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-MLSYS | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-OPENREVIEW | 沿对应 Daily 的具名早稿/论坛原件。 | 受阻 | 此前停项保持，等待同窗合法所需原件。 |
| SRC-USENIX | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-JAX | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-LLAMA-CPP | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-TORCHTITAN | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-KUBEFLOW | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-LLM-D | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-GATEWAY-INFERENCE | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-KUEUE | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-DEEPEP | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |
| SRC-DEEPGEMM | 沿 SGLang 和 TensorRT-LLM 精确版本的后端调用触发。 | 已检查 | 下游接口不证明独立新版发布。 |
| SRC-A2A | 本周新增材料没有额外定点触发，沿既有日级范围。 | 未触发 | 未重跑对应日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MagiAttention 1.0.4](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.4) | 2025-10-13 | 同族重要修订，允许在同一分发布局上重建另一 mask 的运行 key，JIT 与实际负载另验。不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Puffin：Thinking with Camera](https://arxiv.org/html/2510.08673v1) | 2025-10-13 | 并训相机关系理解和有条件的视角生成，回归真值与可生成外观需要分别评价。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [BigCodeArena](https://arxiv.org/html/2510.08697v1) | 2025-10-13 | 让受控运行结果参与人工判断，再测评分受可运行环境、人群和任务类型的影响。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Speculative Jacobi-Denoising](https://arxiv.org/html/2510.08994v1) | 2025-10-13 | 并行预测干净 token，接受前缀后仅继续将未接受 embedding 去噪，消费两种状态。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Multimodal Prompt Optimizer](https://arxiv.org/html/2510.09201v1) | 2025-10-13 | 一起调整文本和媒体，将跨模态一致性设计与候选选择分别验收。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md) |
| [KORMo](https://arxiv.org/html/2510.09426v1) | 2025-10-13 | 双语 tokenizer 对合成与网页混合的压缩反应不同，需分别从模型目标与语言覆盖验收。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Mitigating Overthinking through Reasoning Shaping](https://arxiv.org/html/2510.09535v1) | 2025-10-13 | 把冗余代理从总 token 数换成长度分簇内相对段数，短簇可以有更高权重。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Dyna-Mind](https://arxiv.org/html/2510.09577v1) | 2025-10-13 | 用真实受控交互记录拟合模拟，再让模拟与策略交替消费反馈，须防自生成误差闭环。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Mind-Paced Speaking](https://arxiv.org/html/2510.09592v1) | 2025-10-13 | 规划流与发音流并行，先声反馈与完整答复的正确性需要分开验。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Reinforce-Ada v2](https://arxiv.org/html/2510.04996v2) | 2025-10-13 | 重要修订，不重复评分。式 3 去掉每条回答的长度归一，同一组 token 的相对梯度权重可变。 | 深入完成 | 仅报告：精确版本差及当前证据支持范围 |
| [Triton 3.5.0](https://pypi.org/project/triton/3.5.0/) | 2025-10-14 | 优化异步数据搬运时需要同时固定 pipeline stage 和后端实现条件。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Transformers 4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1) | 2025-10-14 | 重要修订，不重复评分。量化 checkpoint 与 FSDP 初始化路径需一致，不沿申报参数猜实际运行。 | 深入完成 | 仅报告：精确版本差及当前证据支持范围 |
| [FlashInfer 0.4.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.4.1) | 2025-10-14 | 重要修订，不重复评分。cuDNN graph 结构可由 alpha 是否出现来标识，同时分开数值绑定与工件完整性。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Dynamo 0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) | 2025-10-14 | 重要修订，不重复评分。显式区分路由分配、Prefill 完成标记和 request 释放，物理 KV 另验。 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [TensorRT-LLM 1.2.0rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0.post1) | 2025-10-14 | 候选回补版对 hybrid 状态、图捕获和 cache 容量解析有实际限制。重要修订，不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [METR MALT](https://metr.org/blog/2025-10-14-malt-dataset-of-natural-and-prompted-behaviors/) | 2025-10-14 | 把良性复核、自然观察和人造样本分开，监测效果不能由混合 AUROC 代上线误报。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ShinkaEvolve 后续工作流](https://sakana.ai/icfp-2025/) | 2025-10-15 | 同族重要修订，通过限时竞赛的人工制备与候选辅助给出具体消费角色。不重复评分。 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [verl 0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) | 2025-10-15 | 将训练模型操作、rollout 后端和权重同步适配拆开。重要修订，不重复评分；token/sequence IS 在各自粒度检查。 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [PyTorch 2.9](https://pypi.org/project/torch/2.9.0/) | 2025-10-15 | 稳定 shim 与上层包装的成熟度分开，symmetric memory 改了通信发起与可见性合同。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) |
| [SGLang 0.5.3.post2/3](https://pypi.org/project/sglang/0.5.3.post2/) | 2025-10-16 | 重要修订，不重复评分。L3 缓存的命名输入与 P/D 的附加状态各有所有权约定。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) |
| [World Labs RTFM](https://worldlabs.ai/blog/rtfm) | 2025-10-16 | 以目标相机位姿选历史帧构成索引上下文，与显式几何或持续动力学分开。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#persistent-state身份空间与可修订记录) |
| [Ray 2.50.1](https://pypi.org/project/ray/2.50.1/) | 2025-10-18 | 同族重要修订，按序 actor 的过期取消与保有队列锁的阶段分开。不重复评分。 | 深入完成 | 仅报告：精确版本差及当前证据支持范围 |
| [NCCL 2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1) | 2025-10-18 | 同族重要修订，不重复评分。新增停止 communicator 与回收资源分离，试验设备发起网络与兼容条件独立。 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#collective-tail-迫使网络拥有显式故障路径) |

## 4. 证据与知识整合

[日证复用](./_sources/DAILY_REUSE.md)与[具名日期、版本和排除](./_sources/PAPER_DELTA.md)保存原材料身份。以下为当窗实质增量。

### [MagiAttention 1.0.4](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.4)

GitHub release 10-13 UTC09:02:39。当前 README 的 2025/09 条目保留为旧渠道线索，未据其反推精确工件首次日期。[v1.0.3→1.0.4](https://github.com/SandAI-org/MagiAttention/compare/v1.0.3...v1.0.4.patch) 29 项。验证 make_flex_key_for_new_mask_after_dispatch 共享现有 layout 和 group，却按新区间重建运行时索引。同一 dispatch 承担的实际计算量可随 mask 变化，不能保证任意新 mask 的均衡或完整 kernel 支持。编译用兼容型 FFA，AOT 与 JIT 成本分开。Ch36 已保 layout/collective、异构负载与消费约束。

### [Puffin：Thinking with Camera](https://arxiv.org/html/2510.08673v1)

官方 New #72。精确 v1 §§3–5 Figure2、Tables1–4。语言自回归输出 roll、pitch、FoV 等数值，扩散路径另消费 dense camera map 和连接器。两条路径都受共享的视觉和指令材料约束。不同数据、输出格式、角度单位和 author instruction 对照的有效性限定。目标视角顺从不等绝对几何、未见外观真值或动作结果。Ch25 已分 camera 约束、产生和重建任务。

### [BigCodeArena](https://arxiv.org/html/2510.08697v1)

官方 New #74。精确 v1 §§2–5 Figure3、Table2。原总体、相同执行环境和相同语言的比较分别保留，人工投票三组总体排序一致，个别顺位变化。有关是否把运行输出提供给对照模型的比较在 §5.1 Table2，适用自动 reward model。InternVL3-78B 的准确率从 57.3％ 到 46.8％，也有提高的配置。运行得出输出并不证明测试全部正确，投票人群与 environment selection 可能影响排序。只留普通代码与受控验证的边界，不采用攻击样本或越权运行。Ch66 的任务协议、环境归属与评分层已有覆盖。

### [Speculative Jacobi-Denoising](https://arxiv.org/html/2510.08994v1)

官方 New #246。v1 §§4.1–4.3 Eq1–4、§5 Figures2–5、Tables1–3。固定滑窗内以有噪 embedding 预测干净类别，接受前缀转为已提交，余位用实际调度迭代。训练归一化与输入协议改变，验收绑定 MSCOCO 人口、窗口、迭代和受测生成器，原模型、无损性和线上服务开销未独立证明。Ch48 已将 proposal、验证、提交和吞吐分开。

### [Multimodal Prompt Optimizer](https://arxiv.org/html/2510.09201v1)

官方 New #364。v1 §3.2–3.3、§4.2 Tables1–4。围绕失败集变换媒体示例与文本指令，使用父节点 posterior 初始化 Bayesian UCB，按不同预算选择候选。只取良性图像/视频任务，排除分子及潜在双用应用。优化样本、图像文本同步、额外生成与评分每轮消耗不能从局部准确率忽略，终选提示不认证通用语义关系。Ch74 已分提示状态、评估、上线版本及外部选择费用。

### [KORMo](https://arxiv.org/html/2510.09426v1)

官方 New #481。精确 v1 §§2–3、Tables2–5/Figs1–2。1B proxy 中 normalization、document masking、NTP/MTP 与双语项目分开，词表试验固定 tokenizer 方法后改语言数据比例。每语种 token 压缩不等语义覆盖或大模型确定收益，10B 最终表还共同改变训练配方。Ch27 已有混合数据、语种权重和训练消费。正式 arXiv 日期不认证未定日仓库或更早权重。

### [Mitigating Overthinking through Reasoning Shaping](https://arxiv.org/html/2510.09535v1)

官方 New #532。精确 v1 §§3.1–3.3、§4 Table2/Fig3、Limitations。组内按段惩罚和全局长度对照分别测精度、response tokens 及不同模型强弱。关键词、熵及分段长度是代理分组，不能标定某段本身是否冗余，长段有时伴正确且不同基座反应不一。更少输出 token 不证明推理更正确或总成本必降。Ch33 已分 token 信用、外部验真与节流效益。

### [Dyna-Mind](https://arxiv.org/html/2510.09577v1)

官方 New #551。v1 §§3.2–3.3 Figure3、§4 Tables1–3。规划中 simulated state 与真实环境反馈是两级数据，训练通过交替阶段改变策略及 world model。受测文本游戏与授权移动 sandbox 的局部表现和 Sim Score 各具 evaluator，不能代真物理交互、权限或一般任务准确。采样次数、工具/模型预算以及转移失配需单验。Ch81 已分预测、动作授权和独立回传。

### [Mind-Paced Speaking](https://arxiv.org/html/2510.09592v1)

官方 New #558。v1 §3 Figures1–2、§4 Tables1–3。发声端从逐段送达的 formulation context 消费部分 thought，先想、先说或直接回复保持不同工作点。评价中的额外响应前 tokens 不等端到端语音 TTFA，须计音频编解码、同一参数的两条运行流占用、语音连续性和晚到计划的误差。受限 Spoken-MQA/URO 队列不能推广语音服务。Ch24 已分时间推进、分段细化和播放提交。

### [Reinforce-Ada v2](https://arxiv.org/html/2510.04996v2)

10-13 原 Replacement #935。逐句比较 [v1](https://arxiv.org/html/2510.04996v1) 和 v2 §2.3 Eq3，v1 每条回答先除其长度，v2 直接求和并只除 batch 项数。两个版本相邻文字都仍称取全部有效 token 平均，公式与叙述未闭。若每 token 的累计贡献相同，长短回答的总相对权重变了。候选采样和均值 baseline 描述未见等量变化，实验表没有相应归因对照，不确认实际训练脚本是否切换或某式勘误。只报告修订，不把旧分数授给新目标。要采用训练差异需作者固定实现、配置与匹配长度分布的重跑。

### [Triton 3.5.0](https://pypi.org/project/triton/3.5.0/)

首 wheel 10-13 16:37:49Z 为北京 10-14；后出的 [v3.5.0 release notes](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 为 10-21。精确 [#7577](https://github.com/triton-lang/triton/pull/7577.patch) 限制某些 num_stages=3 的 async_wait 合并，[#7314](https://github.com/triton-lang/triton/pull/7314.patch) 移动 cp.async lowering 顺序，后端路线独立。版本说明新增平台支持不等所有 wheel 架构路径可用。Ch49 有局部实现到正确同步的依赖图，不用源码变化宣称速度或平台全验。

### [Transformers 4.57.1](https://github.com/huggingface/transformers/releases/tag/v4.57.1)

[4.57.0→4.57.1](https://github.com/huggingface/transformers/compare/v4.57.0...v4.57.1.patch) 六份。第三份处理 bitsandbytes 预量化 checkpoint 在 FSDP 加载时的具体路径，第四份另有 FSDP tests，第五份处理 Python 3.9 trainer；offload_state_dict kwarg 与 optax 依赖另分。既有 checkpoint、硬件、代码和优化器组合需实际验证，版本回归保留在报告。

### [FlashInfer 0.4.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.4.1)

[0.4.0→0.4.1](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0...v0.4.1.patch) 22 项。#1887 将设备和 alpha 存在性纳入 graph cache，相应实际值运行时绑定；旧 W39 锁路径寿命不等本次先写临时工件再替换的可见性（#1852/#1918）。#1761 校验每家族清单所列下载 bytes，另有版本化目录，哈希本身不证明发布者身份。#1829 是特定 TRTLLM-gen FP8 路径。全链并发/故障、设备矩阵和性能未验。Ch49 已区分执行计划、动态入参及编译工件。

### [Dynamo 0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1)

[v0.5.0→0.5.1](https://github.com/ai-dynamo/dynamo/compare/v0.5.0...v0.5.1.patch) 238 项。#3024 以同 context ID 的 New、MarkPrefill、MarkFree 分别处理寻址、完成与释放，返回 ack 是 router 记录，不等目标 worker 已持久化或接管。#3155 Prefill 侧路由、#3004 unary cancel、#2997 KVBM 配置不明提前返回各有作用域。W38 事件持久化是正交旧件。Ch52 已区分 route 状态、可读 KV 和请求 owner，未复现实机迁移、exactly once 或速度。

### [TensorRT-LLM 1.2.0rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0.post1)

[rc0→rc0.post1](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.2.0rc0...v1.2.0rc0.post1.patch) 51 项，#7892 为 Qwen3-Next 模型支持，#8064 限相应实现，#8047 是 Qwen2.5-VL 的图修复，另有 #7588 的 cache size 解析。对照中有中途 rc1 升版本，最终是 post1 标签，不能当 rc1 已发。模型执行、KV 容量和捕获按 Ch49 的独立条件验收，未运行。

### [METR MALT](https://metr.org/blog/2025-10-14-malt-dataset-of-natural-and-prompted-behaviors/)

具名原文 Summary、Monitoring evaluation、Limitations。正式发布的手工复核良性组有 1,014 份，预估良性 8,229 份且非均经人工，原估约 6％标注错误不能代真实部署基率。自然样本少且欠多样，大量人工构造有分布位移。报告只用防御性抽样、人工标签和评估边界，不采用危险交互或构造操作。Ch66 已按实际评价人口、label 权限、误报与未知档分层。

### [ShinkaEvolve 后续工作流](https://sakana.ai/icfp-2025/)

作者页面原日 10-16 日本 00:00，北京 10-15 23:00。只取限定比赛正常优化任务中的人工初稿、评估循环与再人工验收。三百余次良性评估、约 60 美元和两种任务空间须分别记。此处专家选择、固定竞赛时间和裁判协议并非随机对照，不从该案例给一般自动算法能力、净成本或软件授权。Ch81 已保人审、执行反馈和发布。

### [verl 0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0)

正式 tag 10-15，首 wheel 10-16。[0.5.0→0.6.0](https://github.com/verl-project/verl/compare/v0.5.0...v0.6.0.patch) 393 项。#3090 分 SGLang 进程与 trainer，#3456 原生 server mode 不移走 vLLM trainer 内 model runner，#3285 的 engine-neutral 权重消费接口与实际采用时钟需各验。#2953 先加入 token TIS，#3694 改为含逐 token／整序列及其他变体的配置，截断、veto、训练策略与 rollout 元数据不能统称无偏。Ch33 已有异步信用、行为采样和参数版本，框架部署仍要测版本和稳定性。

### [PyTorch 2.9](https://pypi.org/project/torch/2.9.0/)

PyPI 10-15 15:45:59Z 北京 23:45；[GitHub](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) UTC17:12、[Blog](https://pytorch.org/blog/pytorch-2-9/) 原 11:55:52 −07:00 均属北京 10-16。Stable C shim 与 torch::stable::Tensor 上层 convenience API-unstable 分开，代码 stable library 只给支持的入参桥。实验 Symmetric Memory 按 group、peer、allocator 与完成状态核验。torch.compile 的局部 error_on_graph_break 选择与 fullgraph 资格独立。Intel GPU FlexAttention 与 x86 CPU flash decoding 分设备；文档后改、发行与实际运行不混。Ch36 已有对称内存、注册、同步与故障边界。

### [SGLang 0.5.3.post2/3](https://pypi.org/project/sglang/0.5.3.post2/)

[post1→post2](https://github.com/sgl-project/sglang/compare/v0.5.3.post1...v0.5.3.post2.patch) 171 份，#9045 支持把已匹配前缀标识带给 L3，#9256 是特定 Mooncake storage 前缀标签，命名不能认证所有租户隔离。10-17 [post2→post3](https://github.com/sgl-project/sglang/compare/v0.5.3.post2...v0.5.3.post3.patch) 15 项，#10912 在 P/D 保普通 KV、Mamba/滑窗等状态的类型、布局和索引；不能把一条 transport 的实现套到所有混合模型。已有 Ch51 缓存 identity 与物理生命周期，实际机器兼容和恢复未运行。

### [World Labs RTFM](https://worldlabs.ai/blog/rtfm)

10-16 作者研究预览，Scalability 和 Posed Frames as Spatial Memory 说明自回归 diffusion transformer 的 learned renderer。先按待生成视角找附近带位姿帧，成为该次 attention 上下文。每次读子集不证明整个历史存储有界，示例也不给动态或物理一致。单 H100 是作者预览配置，分辨率/实际帧率分布、并发、精度均未披露，不将图例读作可复现 benchmark。Ch25 已区分位姿索引、短时窗口、长期生成记录与误差传播。

### [Ray 2.50.1](https://pypi.org/project/ray/2.50.1/)

首 PyPI 10-18，GitHub release 属 10-19。精确 [2.50.0→2.50.1](https://github.com/ray-project/ray/compare/ray-2.50.0...ray-2.50.1.patch) 3 项，#57746→#57768 是 queue 锁与 stale 请求取消回调相关死锁修复，实际 diff 包含 in/out-of-order 和受限请求/响应失败回归。其余为类型文档、版本。源码和首包日期均可定，但未复现也未核首包所有平台同实现。保版本边界。

### [NCCL 2.28.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.7-1)

[版本 release notes](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2287/release-notes/rel_2-28-7.html) 与 10-18 源 tag / 次周 CUDA12 PyPI 工件分开。原 [ncclCommRevoke](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2287/user-guide/docs/api/comms.html#ncclcommrevoke) 可异步停止在途提交，不释放 communicator。确认完成后允许 destroy、split 或 shrink，旧 communicator 禁新 collective 与再次 finalize，禁 splitShare / shrinkShare 资源继承。留未完成 tensor 语义、跨 rank 状态重建与实际训练恢复另验。GIN 和 Device API 处于实验阶段，ABI 与换版编译另验。修复项具体是内置 symmetric kernels 对粒度低于 8 字节的小消息或多个聚合操作的潜在数据错误。Ch36 的集合故障路径落实一段。


## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。只有指定原件到达才定点重开。

- [Daily §5 原停点](./_sources/DAILY_REUSE.md#原-daily-来源结果)所指历史页、必要原件及争议仍属各精确身份。混元整源与指定 OpenReview 论坛仍按用户停止。其余分开接收同窗的带日首方正文、正确历史档案或版本证据。
- [机构范围](./_sources/WEEKLY_ORG.md)。Ai2 Papers、BFL 及 Reflection 等历史目录需要目标窗可读首方档。PI 的既有 429 保持停止，已知前后资料不能代本窗档。
- Reinforce-Ada v2 的式 3 改动已说明，尚缺能区分实际版本目标的固定训练实现、配置和匹配长度分布的对照。不能用不变的实验表推该实现已切换。MagiAttention 的 README 只到月份，若要提前精确工件首日，需 09 月首方具名载荷或当时归档。
- [日报具名项](./_sources/DAILY_REUSE.md)仍需要原窗口各缺失档。W41 提交的具名 New／Replacement 按本窗归属采用，其余不扩扫。窗外为 KServe 10-20、Triton 10-21 日志、NCCL CUDA12 首包等，按证据角色交 W43。


## 6. 复核

复核者：`/root/weekly_org`（独立整周），`/root/weekly_projects`（首批准入和 Ch36 PRE／POST）。正文及 Ch36 修改作者为 `/root`。
结论：通过

23 个周级家族逐项核对公开日期、精确材料、反侧与 Books 处置。用 10-13 官方原档核对八个新论文、五个已有 Daily 项、Reinforce-Ada #935 Replacement。明确式 3 与两版有效 token 均值文字的差异和恢复条件。复核修正 Puffin 的自回归数值输出、BigCodeArena 自动与人工条件、MPO 的构造及搜索、Mind-Paced 的同参数运行流和 GRSP 的分簇代理。分层抽核历史入口、安全边界、跨窗分发、先后稿及重复项。保 PyTorch、Triton、NCCL、Ray 发行与首包的不同日期，SGLang #9045 opt-in、Dynamo ack 及原安全公开边界。

按 NCCL 2.28.7 的确切 API、tag 源码和本仓相邻原段核 Ch36 一处实际写入。保原索引对象 `76918289ed2c663b33dadd083e9b39e02bdd8ceb`。V3、81 个本地链接和锚点及工作区和索引差异检查通过。
