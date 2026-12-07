# W32 工程发行、包体与实现

北京时间 2025-08-03～09。[仓库分页、上传日期与停止点](RELEASE_RANGE.json)与 [直接原件回执](EXACT_SOURCE_INDEX.json)分清 release、wheel 和主干合并。两项目实际选取 wheel 和 SHA 见 [固定工件](EXACT_WHEELS.json)。

## SGLang 两条分发

[0.4.10.post2 PyPI](https://pypi.org/pypi/sglang/0.4.10.post2/json)最早 wheel 是 08-03T10:43:53Z。相对 0.4.10.post1 Python 文件 +10/−6/63。Scheduler 在普通缓存路径读取 experimental flag，lazy import C++ RadixCache，仍有 HiRadix/Python。原选项和新 C++ 类同时能接收 HiCache 配置，不证明相同 key 或生命期。08-09 [0.5.0rc0](https://pypi.org/pypi/sglang/0.5.0rc0/json)最早 wheel 08-08T16:16:44Z，相对 post2 +21/−0/79。GPT-OSS 的 server_args.py 依 SM100、MXFP4、EP 资格选择 FlashInfer MoE 或受限 Triton。独立 dual_chunk_flash_attn 明确不同时支持 mixed chunk、CUDA Graph、RadixCache。证据限包内静态可达性。GitHub 可见 v0.4.10 08-01→v0.5.1 08-24，与两件 wheel 角色分开。

## Megatron Core 0.14.0rc4

[rc4 上游](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc4)与 [PyPI 固定包](https://pypi.org/pypi/megatron-core/0.14.0rc4/json)为 08-04，[rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3)为 07-28。核 cp311 x86-64 wheel 的核心 Python 差异 +2/−0/29。新增 [combined_1f1b](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.14.0rc4/megatron/core/pipeline_parallel/combined_1f1b.py)和 model chunk plan。[schedules.py](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.14.0rc4/megatron/core/pipeline_parallel/schedules.py)无 PP 入口只在开启专家通信 overlap 且有 backward 时进入 combined path。首 forward、尾 backward 各单独，重叠发生在中间；激活 checkpoint microbatch 与特定分支不共用，只有相应 GPTModel 接口受支持。没有实际训练结果。

## TensorRT-LLM 稳定与候选版

[0.21.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0)和 [rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc5)为 08-04，[rc6](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc6)为 08-07，PyPI 三条最早均为 tar.gz。stable 有 Fabric KV transfer、两模型 EAGLE3 disaggregated path，[#5975](https://github.com/NVIDIA/TensorRT-LLM/pull/5975)更正未释放资源槽。rc5 [#5717](https://github.com/NVIDIA/TensorRT-LLM/pull/5717)给 trtllm-serve 改默认 PyTorch backend，[#6481](https://github.com/NVIDIA/TensorRT-LLM/pull/6481)不重复乘已累计层数，再以最大序列长度截窗。rc6 [#6379](https://github.com/NVIDIA/TensorRT-LLM/pull/6379)用 Hopper SWA non-cyclic kernel 配 cache reuse/speculation，作者明示 StreamingLLM/attention sinks 兼容受影响、相应测试 waived。版本说明和重点 PR 没有为全集硬件、后端或 SLO 提供实测。

## FlashInfer 连续交付

[0.2.9 rc2→GA 官方 patch](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.9rc2...v0.2.9.patch)实际 39 项，重点取第 1 项 blockwise FP8 GEMM 接口、第 2 项 decode FP4 输出及第 11 项 persistent soft cap。0.2.9rc1 #1254 K/V scale、rc2 的 #1290/#1267 已由前周复核，累计 release 列不重计。[0.2.10](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.10)的 [#1389](https://github.com/flashinfer-ai/flashinfer/pull/1389)给 GPT-OSS 添加 Blackwell MoE MXFP4 和 Attention Sink。08-09 [0.2.11](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.11)给 AoT 裁剪、库依赖和 [#1413](https://github.com/flashinfer-ai/flashinfer/pull/1413)的 pos encoding 入参类型调整（最终 patch 在内部统一为 int，调用侧做枚举转值）。记录内 .9/.10 先见 sdist，.11 首件公开角色为 GitHub release。

## NCCL 2.27.7

[CUDA12 wheel](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.7/json)最早上传 08-04T20:26:00.639726Z，北京时间 08-05。[NVIDIA 说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2277/release-notes/rel_2-27-7.html)修正部分 pre-Blackwell 配置误加载 FP8 symmetric multicast kernel 后的初始化；CUDA13 支持属于另一 build 的兼容条件。07-28 的 2.27.6 公告及 08-05 文档更新不改 W29 CUDA12 工件的归属。保 MNNVL 线程栈已知条件，未做设备/工作负载实测。

## PyTorch 2.8

[PyPI](https://pypi.org/pypi/torch/2.8.0/json)第一件 08-06T14:53:10.919891Z，[GitHub v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0)为北京次日。[2.8 blog](https://pytorch.org/blog/pytorch-2-8/)的 Inductor Graph Partitions 与层次编译均为 API-Unstable。前者隔离 CPU/copy/不可捕获的 custom op，后者将重复区域的编译身份另行复用。原 [#152661](https://github.com/pytorch/pytorch/pull/152661)的 mark_dynamic 专门化异常及 CUDA 12.8/12.9 builds 的 Maxwell/Pascal 变化作为版本相关兼容条件。首次 macOS wheel 的时间不证 GPU build 的硬件功能。

## Transformers 4.55.0

[正式 release](https://github.com/huggingface/transformers/releases/tag/v4.55.0)和 [PyPI](https://pypi.org/pypi/transformers/4.55.0/json)均归北京时间 08-06。原 release 明列 gpt-oss、Kernels/attention sinks 和 MegaBlocks。[W31 已验 4.54.1](../../2025-W31/README.md#transformers-4541)中的 [#39732](https://github.com/huggingface/transformers/pull/39732)的缓存设备承载和 [#39693](https://github.com/huggingface/transformers/pull/39693)多维 device mesh／保存行为。示例表明入口与配置，运行库、模型权重和实际执行设备要配对验证。

本窗增量以 [v4.55.0 固定 GPT-OSS 模型](https://github.com/huggingface/transformers/blob/v4.55.0/src/transformers/models/gpt_oss/modeling_gpt_oss.py)的 sink logits、层级 sliding window 与 backend 调用为准。已在 4.54.1 的 #39732／#39693 沿 W31 复用。

