# 2025-W34 每周工程来源

北京 2025-08-17 ～ 2025-08-23。[发布、上传及分页实际边界](./RELEASE_RANGE.json)与[SGlang wheel 比对](./SGLANG_WHEEL_PROVENANCE.json)。GitHub 日期不是 PyPI 内容第一次可访问的证明。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 项、[2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项；[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 发行工件边界。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项；[core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.12.3 08-13 → 0.14.0rc6 08-18 → 0.15.0rc0 08-25。 | 已检查 | [精确 0.14.0rc6](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc6) 08-18，和 PyPI 首包同日。rc5→rc6 比对单独留证。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项；[v0.17.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.4) 08-01 → [v0.17.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.5) 08-21 → [v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.4 08-01 → 0.17.5 08-21 → 0.17.6 09-20。 | 已检查 | 08-21 v0.17.5 已正式发出。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项；[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 范围为正式框架 release、原包及相邻边界。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项、[5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项；[v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) 07-25 → [v0.10.1rc1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1rc1) 08-18 → [v0.10.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1) 08-18 → [v0.10.1.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1.1) 08-21 → [v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) 09-13。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.0 07-25 → 0.10.1 08-19 → 0.10.1.1 08-21 → 0.10.2 09-14。 | 已检查 | 0.10.1 RC/GA、PyPI 与 08-21 修复分开发出。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项；[v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01 → [v0.5.1](https://github.com/sgl-project/sglang/releases/tag/v0.5.1) 08-24。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.0rc2 08-15 → 0.5.1 08-23 → 0.5.1.post1 08-24。 | 已检查 | 0.5.1 本窗 PyPI 可用，官方 GH 公告北京 08-24，六处代码字节比对另见。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项；[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | 不以 TensorRT / Triton server 等同 Triton 编译器。 |
| SRC-FLASHINFER | [35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 项；[v0.2.11.post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11.post3) 08-14 → [v0.2.12](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.12) 08-19 → [v0.2.13](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.13) 08-21 → [v0.2.14](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14) 08-23 → [v0.2.14.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.14.post1) 08-25。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.11.post2 08-14 → 0.2.12 08-19 → 0.2.13 08-21 → 0.2.14 08-24。 | 已检查 | 三个连续版本按 GH 与 PyPI 渠道分别记，含撤回变更。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项；[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.7 08-05 → 2.28.3 09-06。 | 已检查 | GitHub 缺本段，原包给实际相邻日边界。 |
| SRC-HF-TRANSFORMERS | [7 页](https://github.com/huggingface/transformers/releases?page=7) 10 项；[v4.55.2](https://github.com/huggingface/transformers/releases/tag/v4.55.2) 08-14 → [v4.55.3](https://github.com/huggingface/transformers/releases/tag/v4.55.3) 08-21 → [v4.55.4](https://github.com/huggingface/transformers/releases/tag/v4.55.4) 08-22 → [v4.56.0](https://github.com/huggingface/transformers/releases/tag/v4.56.0) 08-30。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.55.2 08-14 → 4.55.3 08-21 → 4.55.4 08-22 → 4.56.0 08-30。 | 已检查 | 4.55.3 与 4.55.4 的 cache、MXFP4 维护不同。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 项；[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 取有界 release 相邻段，不代表未公开提交。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项；[ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19 → [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.48.0 07-19 → 2.49.0 08-27。 | 已检查 | 窗内无正式版本，所列相邻工件给停点。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项；[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 不拿提案或未来正式规范倒填。 |
| SRC-TENSORRT-LLM | [7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 项；[v1.1.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc0) 08-16 → [v1.1.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc1) 08-22 → [v1.1.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc2) 08-31。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0rc0 08-15 → 1.1.0rc1 08-22 → 1.1.0rc2 08-30。 | 已检查 | 明确 RC 的 sampler_type 和测试范围。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项；[v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) 08-12 → [v0.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.1) 08-28。 | 已检查 | 可见跨窗正式发布，无当窗额外机制。 |
| 表外：[NVIDIA ADLR](https://research.nvidia.com/labs/adlr/NVIDIA-Nemotron-Nano-2/) | 08-18 作者模型发布明确模型和数据工件，和 08-21 arXiv v1 分开。 | 已检查 | 08-18 角色为模型公开，08-21 后所见正文限 exact v1。 |
| 表外：[Microsoft POML](https://github.com/microsoft/poml/releases) | 保存 v0.0.7→08-20 论文→08-25 v0.0.8 的事件角色。 | 已检查 | POML 正文的用户研究是论文事件，预览功能按相应版本给证。 |
| SRC-DEEPGEMM | SGLang 发布说明的 #8679 masked grouped GEMM JIT 编译维护、#8618 预热模式，以及 vLLM #22194 对旧版本的弃用提示。定点查框架代码与版本声明。 | 已检查 | 与发行包自身功能分开。未发现单独证实的上游具名发版。 |
| SRC-MLCOMMONS | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-STANFORD-CRFM | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-LM-EVAL-HARNESS | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-MLSYS | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-USENIX | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-JAX | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-LLAMA-CPP | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-TORCHTITAN | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-KUBEFLOW | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-LLM-D | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-GATEWAY-INFERENCE | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-KUEUE | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-DEEPEP | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-A2A | 当前 Weekly 候选与发版没有额外触发。 | 未触发 | 原 Daily 如有触发仍沿各日。 |
| SRC-OPENREVIEW | 沿 [日报具体触发与处置](./DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 只恢复已识别的原件，指定停止项沿用户指令。 |

vLLM 0.10.1.1 的安全修复只核升级状态，不抄修复前触发方法。FlashInfer 0.2.12 保留 #1496 撤回，后续实际能力限 0.2.13 与 0.2.14 精确发行。深审主张及 owner 见 [正本 §4](../README.md#4-证据与知识整合)。

[rc2→0.5.1 精确差分](https://github.com/sgl-project/sglang/compare/v0.5.0rc2...v0.5.1.patch) 共 184 份，其中第 33 项 Prefill PP 层范围、第 118 项 MNNVL 辅助元数据通道是新变化。#8595/#8488 已在 0.4.10.post1，作为早期源码定位，不能用相同代码的新版工件首次采纳旧机制。
