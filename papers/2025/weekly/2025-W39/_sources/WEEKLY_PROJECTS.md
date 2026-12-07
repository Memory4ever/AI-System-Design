# 2025-W39 每周工程与触发范围

北京 2025-09-21 ～ 2025-09-27。[公开版本与包页边界](./RELEASE_RANGE.json) · [必要原件身份](./EXACT_DATES_AND_REQUESTS.json.gz)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 项、[2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项。[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 只扫描正式版本和可得包边界。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项。[core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.15.0rc4 09-15 → 0.15.0rc5 09-22 → 0.15.0rc6 09-29。 [exact tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0rc5) 与 [原 wheel](https://pypi.org/pypi/megatron-core/0.15.0rc5/json) 定点互证。 | 已检查 | 0.15.0rc5 的 PyPI 和 tag 独立角色，对读 !3805/!3855 的必要文件。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项。[v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20 → [v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0) 10-08。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.6 09-20 → 0.18.0 10-08。 | 已检查 | 按公开版本上下界。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项。[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 按正式 release 和首包。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项。[v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) 09-13 → [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.2 09-14 → 0.11.0 10-04。 | 已检查 | v0.10.2 沿 W37，v0.11.0 归下一周。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项。[v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) 09-12 → [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) 10-07。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.3rc0 09-15 → 0.5.3rc2 10-06。 | 已检查 | 0.5.2 的早期工件不由此窗引用而记新分。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项。[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | Triton 编译器，不由同名 Server release 认定。 |
| SRC-FLASHINFER | [34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 项、[35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 项。[v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) 09-05 → [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008) 10-08。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.4.0rc1 09-19 → 0.4.0rc2 09-23 → 0.4.0rc3 09-25 → 0.3.1.post1 09-26 → 0.3.0.post1 09-26 → 0.4.0rc4 10-03。 | 已检查 | rc2/rc3 和 0.3.0/1.post1 实际工件，各自相邻精确补丁。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项。[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.3 09-06 → 2.28.7 10-22。 [NVIDIA 发布说明串](https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html) 内含 2.27.7 与上下版本，无本窗独立新文首日。 | 已检查 | GitHub 早段不可见，使用 NVIDIA release notes 及 PyPI 相邻版作为实现工件边界。 |
| SRC-HF-TRANSFORMERS | [6 页](https://github.com/huggingface/transformers/releases?page=6) 10 项。[v4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2) 09-17 → [v4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0) 10-04。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.56.2 09-19 → 4.57.0 10-04。 | 已检查 | 可见官网和包发行的相邻时间段。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项。[v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15 → [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) 10-20。 | 已检查 | 读取相邻项目发行。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项。[ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) 09-20 → [ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0) 10-11。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.49.2 09-20 → 2.50.0 10-11。 | 已检查 | 仅官方 release 与正式工件。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项。[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 以正式协议发布日期作范围。旧稿 MCPMark 正式公告不在此窗。 |
| SRC-TENSORRT-LLM | [6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 项。[v1.1.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc5) 09-18 → [v1.0.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0) 09-24 → [v1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) 09-30。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0rc5 09-17 → 1.0.0 09-24 → 1.2.0rc0 09-30。 | 已检查 | 1.0.0 GA 和较早 1.1.0rc 是平行角色，按 1.0rc6→GA exact 175 项。保正式 known issue 边界。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项。[v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19 → [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) 10-14。 | 已检查 | 正式 release 的相邻日期。 |
| SRC-DEEPEP | [DeepEP release 官方列表](https://github.com/deepseek-ai/DeepEP/releases) 仅一页 v1.2.1（09-16）。按 TensorRT-LLM 1.0 分支接入说明及现有算法组件追踪。 | 已检查 | 包装 release 没有独立上游算法或生产兼容性证据。 |
| 表外：[ShinkaEvolve](https://sakana.ai/shinka-evolve/) | 作者 HTML、精确 v1 §§3–5 的普通目标、及 09-26 Daily 具名时区排除对读。 | 已检查 | 不纳采 Agent 攻击、漏洞或外部真实执行路径。 |
| 表外：[Seedream 技术报告](https://arxiv.org/pdf/2509.20427v1?download=1) | v1 HTML 404，普通 PDF 请求头和实下载长度不足后，完整读取 32,648,874 bytes 的精确 PDF。 | 已检查 | 只增加公开 PE draft 的实际设计，不把作者无 PE 的计时移给启用 PE 路径。 |
| 补检：[官方公告历史回放](https://archive.org/wayback/available) | 09-22～30 只看具名 cs/new，实际 09-26 507 New /47 Cross /387 Replacement。 | 检索受限 | 其他日的无正文指针不能用作覆盖。实际有效 DataCite 联合日期和 Daily 定点结果保留在差额表。 |
| SRC-MLCOMMONS | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-STANFORD-CRFM | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-LM-EVAL-HARNESS | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-MLSYS | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-USENIX | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-JAX | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-LLAMA-CPP | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-TORCHTITAN | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-KUBEFLOW | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-LLM-D | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-GATEWAY-INFERENCE | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-KUEUE | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-DEEPGEMM | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-A2A | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-OPENREVIEW | [原日报触发](./DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 用户指定 Google 项及其它既有原件访问限制按原记录。 |

FlashInfer 0.4.0rc0/rc1 在 [W38](../../2025-W38/_sources/WEEKLY_PROJECTS.md) 已有边界。0.3.0、0.3.1 的 post1 同时改变下载锁的删除行为，分别保版本与文件角色。TensorRT-LLM 当前 1.1.0rc5 比回 1.0 正式版不能用于生产替换推断。
