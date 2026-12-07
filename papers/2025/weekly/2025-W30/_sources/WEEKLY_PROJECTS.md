# 2025-W30 每周工程来源

北京时间 2025-07-20 ～ 2025-07-26。[GitHub 发布与 PyPI 上传的日期、分页和真实停点](./RELEASE_RANGE.json)。发布时间对应可取得的工件，具体代码看相应 exact tag 或变更，不把所有历史 PR 当待查队列。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-PYTORCH | [2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项；[v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | 发行工件边界。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项、[4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 项；[core_v0.13.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc3) 07-17 → [core_v0.13.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc4) 07-22 → [core_v0.14.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc2) 07-21 → [core_v0.13.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0) 07-26 → [core_v0.14.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3) 07-28。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.13.0rc3 07-17 → 0.14.0rc2 07-21 → 0.13.0rc4 07-22 → 0.13.0 07-26 → 0.14.0rc3 07-28。 | 已检查 | 0.14.0rc2 是另一条预览流，07-28 rc3 不在窗。见实际 rc1→rc2 / rc3→GA 补丁。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项；[v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) 07-08 → [v0.17.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3) 07-29。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.2 07-08 → 0.17.3 07-29。 | 已检查 | 07-29 正式版本归 W31。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项；[v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) 06-27 → [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.4.1 06-27 → 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 0.5.0 GitHub、包与 beta/prototype 分开。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项、[5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项；[v0.9.2](https://github.com/vllm-project/vllm/releases/tag/v0.9.2) 07-08 → [v0.10.0rc1](https://github.com/vllm-project/vllm/releases/tag/v0.10.0rc1) 07-20 → [v0.10.0rc2](https://github.com/vllm-project/vllm/releases/tag/v0.10.0rc2) 07-24 → [v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) 07-25 → [v0.10.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1) 08-18。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.9.2 07-08 → 0.10.0 07-25 → 0.10.1 08-19。 | 已检查 | RC 标签与正式发行分开，精确 patch 支持采用内容。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项；[v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) 06-25 → [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.9.post2 07-12 → 0.4.9.post3 07-23 → 0.4.9.post4 07-26 → 0.4.9.post5 07-28。 | 已检查 | 两个 post 只有 PyPI 发布日，比较同名 tag；再下一版 07-28。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项；[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31。 | 已检查 | 不以 TensorRT / Triton server 等同 Triton 编译器。 |
| SRC-FLASHINFER | [36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 项；[v0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8) 07-15 → [v0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1) 07-23 → [v0.2.9rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc2) 07-27。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.8rc1 07-09 → 0.2.8 07-22 → 0.2.9rc1 07-24 → 0.2.9rc2 07-27。 | 已检查 | 0.2.8 07-22 包渠道与 07-15 tag 分开；0.2.9rc2 07-27 属 W31。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项；[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.6 07-16 → 2.27.7 08-05。 | 已检查 | GitHub 缺本段，原包给实际相邻日边界。 |
| SRC-HF-TRANSFORMERS | [7 页](https://github.com/huggingface/transformers/releases?page=7) 10 项、[8 页](https://github.com/huggingface/transformers/releases?page=8) 10 项；[v4.53.2-modernbert-decoder-preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-modernbert-decoder-preview) 07-16 → [v4.53.2-Ernie-4.5-preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-Ernie-4.5-preview) 07-23 → [v4.53.3](https://github.com/huggingface/transformers/releases/tag/v4.53.3) 07-22 → [v4.54.0](https://github.com/huggingface/transformers/releases/tag/v4.54.0) 07-26 → [4.54.1](https://github.com/huggingface/transformers/releases/tag/4.54.1) 07-29。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.53.2 07-11 → 4.53.3 07-22 → 4.54.0 07-26 → 4.54.1 07-29。 | 已检查 | 07-22 维护包、07-23 ERNIE tag preview、07-26 稳定版分角色。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 项；[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 取有界 release 相邻段，不代表未公开提交。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项；[ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19 → [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.48.0 07-19 → 2.49.0 08-27。 | 已检查 | 旧稿 Ray Q3 只给工期和目标，不当上线。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项；[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 不拿提案或未来正式规范倒填。 |
| SRC-TENSORRT-LLM | [7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 项；[v1.0.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3) 07-16 → [v1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4) 07-22 → [v1.0.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc5) 08-04。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.0.0rc3 07-16 → 1.0.0rc4 07-22 → 0.21.0 08-04。 | 已检查 | 两模型受限；仅对应代码与 RC 工件。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项；[v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18 → [v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) 08-12。 | 已检查 | 07-18 与 08-12 发布夹住窗口。 |
| 表外：[LMSYS / SGLang 团队](https://www.lmsys.org/blog/2025-07-25-spec-forge/) | 07-25 SpecForge 公告、具名草稿与目标的训练/部署接口。 | 已检查 | 作者工作点，未做 GPU 复现。 |
| SRC-DEEPEP | TensorRT-LLM rc4 的 [#6037](https://github.com/NVIDIA/TensorRT-LLM/pull/6037) 定点触发，从调用方码核 `c381dadf`→[eb3f0726](https://github.com/deepseek-ai/DeepEP/commit/eb3f072664251c05074c3ecc3c3f5dad179c29a9) 及 `global_expert_id_offset` 参数。 | 已检查 | 调用兼容与上游独立发布分开，见工程处置。 |
| SRC-MLCOMMONS | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-STANFORD-CRFM | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-LM-EVAL-HARNESS | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-MLSYS | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-USENIX | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-JAX | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-LLAMA-CPP | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-TORCHTITAN | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-KUBEFLOW | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-LLM-D | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-GATEWAY-INFERENCE | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-KUEUE | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-A2A | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-DEEPGEMM | FlashInfer rc1 [#1266](https://github.com/flashinfer-ai/flashinfer/pull/1266) 明确加入 masked 路径/benchmark，核下游 `batch_deepgemm_fp8_nt_groupwise`、Blackwell benchmark 与发布相同的依赖范围。 | 已检查 | 不由调用者工件推出 DeepGEMM 自己在本窗发了新版本。 |
| SRC-OPENREVIEW | 沿 07-21～25 Daily 的具名限制，07-27 Daily 未触发。 | 受阻 | 只需缺日期和正文的具名原证；已确认停止的指定材料继续停查。 |

## 发布与机制分账

- Megatron 0.14.0rc2 与 0.13.0 GA 并行，旧成员 Mamba CP 不重打分。0.14.0rc2 可见预发布代码，不因此声称稳定交付。
- 4.53.3 维护版、ERNIE Dense/MoE 的 4.53.2 基底 preview 与纳入 4.54.0 是不同角色。ERNIE 原模型首次沿 Daily，预览不重复计。
- Ray Q3 规划只提供意图，正式 2.48.0 是 07-19。NVIDIA Dynamo 无窗内发行，0.3.2 07-18 与 0.4.0 08-12 分属两侧。
- DeepEP 和 DeepGEMM 的局部使用随消费框架 RC 保存，不把调用 diff 等同上游首次公开工件。
- 其余逐项实际证据与 Books 见 [主报告 §4](../README.md#4-证据与知识整合)。
