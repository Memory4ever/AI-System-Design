# 2025-W50 版本与按需入口

北京时间 12-07～13，包括相邻证明。[版本停止与首包](./RELEASE_RANGE.json) · [请求原件](./EXACT_SOURCE_INDEX.json.gz)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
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
| SRC-OPENREVIEW | 见 [PAPER_DELTA](./PAPER_DELTA.md) 日期修复和具体早稿关系；旧挑战记录按目标材料复用。 | 受阻 | 保有明确早稿信号的论坛/历史 reader 日期，指定挑战停止且不绕过。 |
| SRC-DEEPEP | 沿 SGLang #9660 等的通信依赖检查 [上游项目](https://github.com/deepseek-ai/DeepEP)。 | 已检查 | 只沿调用方式与配置，未作独立发布闭口。 |
| 补检：[原始 arXiv 日公告](https://archive.org/wayback/available) | [日期复原与原 New/Cross/Replacement](./PAPER_DELTA.md)。 | 已检查 | 只对已有具名差额，宽表不转成新候选队列。 |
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

## 同族的不同发布角色

- TensorRT-LLM rc5 [12-01 原 release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc5) 与 [12-10 PyPI](https://pypi.org/project/tensorrt-llm/1.2.0rc5/) 同版本，W49 已核 rc4→rc5 的 250 个实际补丁和代表性状态机制。本次只限定分发日期，不把包身份当代码字节、默认兼容或功能变化。
- Transformers 5.0.0rc1 精确首文件 12-11T17:21Z，属于 12-12 北京，2026-01-08 才增加当前 notes。SGLang 各 post 以 PyPI 可核实际初包，网关 0.2.4 单独 package/source。
- DeepSpeed、FlashInfer 保留旧稳定和新角色，raw 差分只需读影响运行合约的部分。其余 CI/版式/重命名未当作新知识。
- [vLLM 日期 RFC](https://github.com/vllm-project/vllm/issues?q=is%3Aissue+created%3A2025-12-07..2025-12-13+RFC) 一页 4 项，实际忽略页上推荐的 2026 工单。#30383 的合成已知 server 延迟反证与 #30359 的当窗原讨论具独立机制；#30360 仅 FP8 常数归档、核已链的现有修补，不把 Python 常数整理当新量化算法。#30256 把 SLA 名称映为队列、并批与抢占，无同负载反证或已采纳运行方案，留提案、无单独证据采用。
- [MCP 日期合并 SEP](https://github.com/modelcontextprotocol/modelcontextprotocol/pulls?q=is%3Apr+merged%3A2025-12-07..2025-12-13+SEP) 一页 1 项 [#1944](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/1944.patch) 只变工作组维护角色，无协议或实现差额。
