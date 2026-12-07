# 2025-W22 周级工程来源

北京时间 2025-05-25～05-31。使用 2026-12-02 的正常公开 GitHub release 页面与 PyPI 版本文件，按 `published_at`／HTML `relative-time` 或文件 `upload_time_iso_8601` 转北京时间。GitHub REST 六项精确 tag 统一返回 403 rate limit 后停止 API；原发布网页、已取得的 `relative-time` 字段、PR 和固定 tag 源码继续分开核验。合并、tag、release、上传镜像从不互代。

| 来源 | 真实停止位置与结果 | 限制 |
| --- | --- | --- |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项，04-24 v2.7.0→06-05 v2.7.1；[PyPI](https://pypi.org/pypi/torch/json) 文件边界也跨周。 | 当前可列公开 release。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 项，05-23 core_v0.12.1→06-28 core_v0.13.0rc0；[PyPI](https://pypi.org/pypi/megatron-core/json) 同界。 | Sand 的旧版 fork 接入另作宿主工件。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3)／[第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4)各 10 项，05-23 v0.16.9→06-03 v0.17.0；[PyPI](https://pypi.org/pypi/deepspeed/json) 同界。 | 当前可列过去版本。 |
| SRC-VERL | [首页](https://github.com/verl-project/verl/releases) 10 项、[第 2 页](https://github.com/verl-project/verl/releases?page=2) 6 项至末，04-03 v0.3.0.post1→06-07 v0.4.0；[PyPI](https://pypi.org/pypi/verl/json) 0.4.0 06-09 上传。 | 不以发行包日代 GitHub release 日。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项，05-15 v0.9.0→05-31 v0.9.0.1→06-10 v0.9.1rc1；[PyPI](https://pypi.org/pypi/vllm/json) 0.9.0 wheel 05-28、0.9.0.1 05-31。 | 一族两个本窗事件。0.9.0 的精确 tag/资产与分发为 05-28，0.9.0.1 修订为 05-31。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 项，04-28 0.4.6→06-12 0.4.7；[PyPI](https://pypi.org/pypi/sglang/json) 05-24 0.4.6.post5→06-10 0.4.7 跨窗。 | 不将 05-24 的 post5 回拨。 |
| SRC-TRITON-LANGUAGE | [GitHub 首页](https://github.com/triton-lang/triton/releases) 8 项至 07-31 v3.4.0，次页 0；[PyPI](https://pypi.org/pypi/triton/json) 05-30 3.3.1 wheel 与 [tag 对照](https://github.com/triton-lang/triton/compare/v3.3.0...v3.3.1) 同版。 | 原 SM120 PR 窗前，此周为可安装工件。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36)／[第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)各 10 项，04-04 0.2.5→06-07 0.2.6.post1；[PyPI](https://pypi.org/pypi/flashinfer-python/json) 06-07 0.2.6。 | 仅所核公开包/版本。 |
| SRC-NCCL | [GitHub 第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项最早 10-07 v2.28.3-1；沿 [官方 2.26.5 发布说明](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html) 与 [NVIDIA 包](https://pypi.org/pypi/nvidia-nccl-cu12/json) 05-03 2.26.5→06-04 2.27.3。 | 只授正式分发和原发布说明所涵盖区间。 |
| SRC-HF-TRANSFORMERS | [第 8 页](https://github.com/huggingface/transformers/releases?page=8)／[第 9 页](https://github.com/huggingface/transformers/releases?page=9)各 10 项，05-22 v4.52.3→05-30 v4.52.4→06-02 ColQwen2 preview；[PyPI](https://pypi.org/pypi/transformers/json) 同日稳定包。 | 仅下述实际兼容/正确性差额。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 项，05-15 v0.15.1→05-27 v0.15.2；接[第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 项中的 09-15 v0.16.0rc0。 | 05-27 项为 patch，不能用同日博客改 v0.15.0 归属。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 项，05-08 2.46.0→06-13 2.47.0；[PyPI](https://pypi.org/pypi/ray/json) 2.47.0 首文件为 06-12。 | 两日期均窗外，工件与 release 分开。 |
| SRC-MCP | [首页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 9 项、第二页空，03-26→06-19 两个正式规范 release；Mistral Agent API 对 SDK 的提及触发定点核验。 | 本窗 SDK 集成不是规范发布、也不授实际工具权限。 |
| SRC-TENSORRT-LLM | [第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 项，05-20 v0.20.0rc3→06-04 v0.21.0rc0；[PyPI](https://pypi.org/pypi/tensorrt-llm/json) 同界。05-25 具名公开合并沿 Daily。 | 没把普通 PR 当版本或重扫。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 8 页](https://github.com/ai-dynamo/dynamo/releases?page=8) 4 项至 05-23 v0.2.1，[第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项到 06-06 v0.3.0。 | 只核原旧稿的具名官方发布线索。 |
| SRC-SAND-AI | [MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 项，05-13 v1.0.1→05-28 v1.0.2→07-30 v1.0.3；MAGI-1 的通知与快照见[机构来源](WEEKLY_ORG.md)。 | 已核下面接入契约，其余属独立 bugfix。 |

## 版本证据

### [KServe v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) · 05-27

2 + 2 + 2 = 6，深入。原发布 `2025-05-27T07:11:20Z`。从 [#4316](https://github.com/kserve/kserve/pull/4316/files) 的 values/configmap 核 `enableModelcar: false→true`，另给 `uidModelcar` 取值，默认将路径绑定到 sidecar/权限兼容。该开关的缺省变更会触发新的镜像和权限调度依赖，不保证每个已有模型都由 ModelCar 启动。[#4471](https://github.com/kserve/kserve/pull/4471/files) 在 InferenceGraph reconcile 先读取 Knative ConfigMap 的 `allow-zero-initial-scale`，再生成期望服务；具名用例检查缺失、非法和为零的 annotation。该顺序纠正配置消费，不授生产冷启动改进。[#4468](https://github.com/kserve/kserve/pull/4468) 仅记供应链修复版本，不复述漏洞机制。原厂 [0.15 系列晚到介绍](https://kserve.github.io/archive/0.15/blog/articles/2025-05-27-KServe-0.15-release/) 不是 `v0.15.0` 的 03-31 发布事件；v0.15.2 也不引入后续 `LLMInferenceService` 默认语义。`PLATFORM-KSERVE` [Ch61](../../../../../books/part-06-ai-infrastructure/61-kserve.md) 既有声明控制、拉取/初始化与数据平面分责，作为版本验证案例。

### [MagiAttention v1.0.2](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.2) · 05-28

2 + 2 + 2 = 6，标准。原发布 09:30:38Z。以作者链接的 Megatron 0.11.0 fork 的[集成与训练说明](https://github.com/SandAI-org/Megatron-LM-MagiAttention/tree/magi_attention/magiattention_example)为角色，主发布的 `Major Features` 出链可定位实物。`get_batch` 把序列维分发交给 `dispatch_along_cp_rank`，按 packed `cu_seqlens` 重建有效注意范围，再把 context-parallel loss scaling 传回 trainer；二者共同解释单内核相同也不保证模型语义。Llama3-1B 从头训练的作者对照消耗特定 tokens/并行 recipe，收敛曲线不认证逐位等价或任意 GPU 跨机增益。索引边界和范围 op 的重复重编译两处只作为同版修复事实。`TRAIN-MEGATRON` [Ch40](../../../../../books/part-04-training-system/40-megatron.md) 已区分序列分发、有效 token/梯度分母和后端 layout 身份。

### [Triton 3.3.1](https://pypi.org/project/triton/3.3.1/) · 05-30 北京工件日

2 + 2 + 1 = 5，深入准确性。首 wheel `05-29T23:39:36.085878Z`。GitHub Releases 页无该条；[3.3.0→3.3.1 比较](https://github.com/triton-lang/triton/compare/v3.3.0...v3.3.1)、[原 release 分支 cherry-pick #6771](https://github.com/triton-lang/triton/pull/6771/files) 和 [exact tag `AccelerateMatmul.cpp`](https://raw.githubusercontent.com/triton-lang/triton/v3.3.1/lib/Dialect/TritonGPU/Transforms/AccelerateMatmul.cpp) 的 `getMMAVersionSafe` 等价核证。对原来落到 unsupported assert 的 SM120 档改用兼容 MMA 路径选择，原 PR 先于 window。是否可过编译和使用最优 tensorcore 指令分别验收；不泛化到全部形状和 GPU。仅报告该版本支持身份。

### [Transformers v4.52.4](https://github.com/huggingface/transformers/releases/tag/v4.52.4) · 05-30

2 + 2 + 2 = 6，深入。GitHub `09:18:50Z`／PyPI `09:17:14.477006Z`。[#38385](https://github.com/huggingface/transformers/pull/38385) 修正视觉语言模型 state_dict 回原格式；[#38374](https://github.com/huggingface/transformers/pull/38374) 以实际 video 帧数分组后恢复原输入次序；[#38290](https://github.com/huggingface/transformers/pull/38290) 更正 OPT attention scaling。三项分别涉及权重映射、批内样本顺序和数值缩放，应各有独立回归。Torch<2.3 guard 与 Qwen VL vocab config 是额外兼容差项。无设备/并发/SLO 收益，`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 的运行身份已有覆盖，版本回归例仅留报告。

### [vLLM v0.9.0 / v0.9.0.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.0) · 05-28／05-31

2 + 2 + 2 = 6，深入。05-28 可安装版沿 [W20 的精确日期交接](../../2025-W20/_sources/WEEKLY_PROJECTS.md#vllm-090-的时间冲突)：v0.9.0 页面标 05-15，但当前 tag 提交、GitHub 资产和 PyPI 首 wheel 均落北京 05-28。发布 [#16859](https://github.com/vllm-project/vllm/pull/16859) 将 PyTorch 升至 2.7，默认 CUDA 12.8、另供 12.6，并移除 12.4。[#17929](https://github.com/vllm-project/vllm/pull/17929)／[#18741](https://github.com/vllm-project/vllm/pull/18741) 说明 V1 默认 seed 与 worker 是否独立进程影响调用方随机状态；该设置不保证不同执行环境的逐位复现。防御边界只取 [#17045](https://github.com/vllm-project/vllm/pull/17045) 的 cache salt 与 [#17378](https://github.com/vllm-project/vllm/pull/17378) 的图像哈希修正，未验证全部共享域、组件或部署。NIXL 主分支合入已由 W20 审阅，本周只记可安装快照。

05-31 的独立修订使用 [v0.9.0.1 release](https://github.com/vllm-project/vllm/releases/tag/v0.9.0.1)。GitHub `05-30T16:11:16Z`，首 PyPI `05-30T20:16:47.698060Z`，二者北京均 05-31。[#18807 files](https://github.com/vllm-project/vllm/pull/18807/files) 在 V0/V1 MLA common 把 slicing 移到 prefix/suffix merge 之后；`merge_attn_states.cu` 检查输入与输出 head 的步幅，固定 FA2 消费合同。发布说明面向 DeepSeek 家族的 Ampere 及更早路径，PR 的局部对照只有 A100、DeepSeek-V2-Lite-Chat 和 GSM8K，精度/并发/SLO 不授通用结论。`INFER-VLLM` [Ch50 · 稳定架构边界](../../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) 已区分 backend dispatch 和边界状态，保为具名版本修复。
