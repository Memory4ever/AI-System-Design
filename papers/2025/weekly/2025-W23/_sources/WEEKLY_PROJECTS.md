# 2025-W23 周级工程原始证据

目标窗为北京时间 2025-06-01～06-07。[Release 与分发时间](RELEASE_RANGE.json)原始字段保留 UTC、相邻版本、公开页、实际条数和内容哈希。[受影响原件](IMPLEMENTATION_REQUESTS.json)收录指定差分及实际返回大小和哈希。发布日期和具体实现分别验证。下文的上游测试是差分内容证据，本仓本次没有运行这些项目的训练或推理。

## 06-03 DeepSpeed v0.17.0

[确切 release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.0)与 [PyPI sdist](https://pypi.org/pypi/deepspeed/0.17.0/json)均落 06-03。[#7302](https://github.com/deepspeedai/DeepSpeed/pull/7302/files)修改 ZeRO stage 3 的 `set_local_grad_for_param`。配置 optimizer offload 时，调用者替换缓存梯度的同时更新该参数的范数记录，再写物化后的梯度分片。附带的 `test_zero_grad_clip.py` 对 fp16/bf16、CPU/none、指定 clip 值做单进程断言，涵盖梯度写后范数和更新流程。陈旧范数会让下一次裁切看到前一次的数据。该原件不决定跨世界大小的误差。另核 [#7309](https://github.com/deepspeedai/DeepSpeed/pull/7309/files)，ZeRO stage 1/2 CPU offload 从 GPU 上先物化 fp32 再做 copy 改为重用 CPU bit16 buffer，CPU pin 取决于配置，再向当前设备复制。观察语义包含 GPU 瞬时内存与 CPU staging 两个成本。没有公开吞吐/峰值的实测矩阵。

[#7257](https://github.com/deepspeedai/DeepSpeed/pull/7257/files)检查 AutoTP replacement layer bias 的 gather，新增带 bias 路径对照；该修订影响具体替换层的权重和 bias shape，不能拿其他 linear block 的权重回归代替。HF Ulysses 接入见 [#7268](https://github.com/deepspeedai/DeepSpeed/pull/7268/files)，通信方案已有，宿主依赖/attention 和数据分配已变化；没有独立证据证明任意 HF attention 路径可直接迁移。

## 06-04 NCCL 2.27.3 与 TensorRT-LLM 0.21.0rc0

[2.27.3 官方 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-27-3.html)与 [NVIDIA 首个 Python 分发时刻](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.3/json)分属官方说明和可得工件。MNNVL 初始化失败不再静默切换到可能慢很多的 transport，需处理 IMEX 配置或显式关闭 MNNVL。不同能力的 NVLS 初始化失败引入 graceful fallback，显式启用参数保留原错误行为。两条不同的初始化分支不能互推。CUDA 12.9+ 的隐式 launch order 是另一变化。保持版本条件，先验环境、transport 选择和性能分别验证；没有拓扑级快照判断实际机器是否从高带宽路径降级。

[Torch/原生双后端的 0.21.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.21.0rc0)细分 NIXL、fabric memory transport 和 chunked attention 的代码交付。发布页分别列出 [NIXL 集成 #3934](https://github.com/NVIDIA/TensorRT-LLM/pull/3934)、[Fabric Memory #4717](https://github.com/NVIDIA/TensorRT-LLM/pull/4717)与 [attention DP 取消 #4648](https://github.com/NVIDIA/TensorRT-LLM/pull/4648)。[#4125](https://github.com/NVIDIA/TensorRT-LLM/pull/4125/files) 的 C++ Transceiver 将 NIXL 和 UCX/MPI 分支并列，独立状态对象维护传输并注册远端消费需要的 descriptor。#4648 清除不属于本 rank 的取消记录，不能视为所有 worker 提交排序的证书。原文还明确主分支已完成的 [#4693](https://github.com/NVIDIA/TensorRT-LLM/pull/4693) generation-phase `attention_chunk_size` 修复及 [#4835](https://github.com/NVIDIA/TensorRT-LLM/pull/4835) benchmark 序列化修复均没有进入该 RC，不能拿主分支声称此包已通过。只核候选受影响路径，端到端性能需固定两个后端各自模型支持、运行配置与设备。

## 06-05 PyTorch 2.7.1

[精确上游发布](https://github.com/pytorch/pytorch/releases/tag/v2.7.1)与 [wheel](https://pypi.org/pypi/torch/2.7.1/json)均落 06-05。Inductor [#152287](https://github.com/pytorch/pytorch/pull/152287/files)在 trace 的 `fw_metadata.static_input_indices` 计算新位置，freeze 时用被移走的输入数量重映射静态索引。CUDA 图测试同时对 `mark_static_address` 以及 freeze 后索引做回归。即使用户指定了静态地址，compile 仍需要把后续变换中的物理位置传给执行图；这类修补只解除适用的错误重录条件。

[#149144](https://github.com/pytorch/pytorch/pull/149144/files)让默认 barrier 用进程组绑定设备，CPU 路径用 CPU，无显式设置按当前设备并提示；测试仅证具名设备路径，不为任意 rank 配置兜底。仓库记录这两个失效把“是谁绑定设备/地址”讲具体，保留 torch.compile 与 collective 的不同 ownership。FlexAttention [#151959](https://github.com/pytorch/pytorch/pull/151959/files)单列其当前修补；版本说明无法证明其他 compile 兼容或 GPU 壁钟趋势。

## 06-06 Dynamo 0.3.0

[0.3.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.0)声明 KVBM 只支持 Python 3.12。[#965](https://github.com/ai-dynamo/dynamo/pull/965/files)在实现层引入 block manager/pool/registry，结合 [#1030](https://github.com/ai-dynamo/dynamo/pull/1030/files)让 offload request 持有注册块引用，通过 transfer 路径把 data-lifetime 与 pool 状态更新分开。[#1115](https://github.com/ai-dynamo/dynamo/pull/1115/files)新增 SSD 存储层；这增加一层移动和恢复开销，不能由快层命中推算慢层带宽。v0.2.1 的 partial event 修正继续约束 router 是否可命中，管理器本身不证明其他 worker 已搬完或路由指标是新的。独立 [#1114](https://github.com/ai-dynamo/dynamo/pull/1114/files)以作者固定的单机 GPU profile 支撑 planner 的显式容量估计，不应把 prefill/decode 操作量的预测当部署 SLO。具体 CPU/SSD 路径、P/D backend、放置和已注册状态均需分别确认。

## 06-07 FlashInfer 与 verl

[FlashInfer 0.2.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6)与 [post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6.post1)为同一日，先后 PyPI 分时见 [发布范围](RELEASE_RANGE.json)。[0.2.6 #1028](https://github.com/flashinfer-ai/flashinfer/pull/1028)处理同 wrapper 在切换 custom mask 到 causal / noncausal 时的状态复位，[#1054](https://github.com/flashinfer-ai/flashinfer/pull/1054)在查询 occupancy 返回零时改变块上限估计及 KV chunk 分法，[#1055](https://github.com/flashinfer-ai/flashinfer/pull/1055)在 Blackwell CUTLASS MLA 该路径把 split 数从自动选取改为 1。重点看有状态 wrapper 参数每次生效与平台开关，这些差分绑定具体 wrapper 和内核选择，未形成任意 mask、并发、SM 组合矩阵。post1 [#1125](https://github.com/flashinfer-ai/flashinfer/pull/1125/files)调整 setuptools/packaging 与包资源，未修改 attention 内核。

[verl v0.4.0 release](https://github.com/verl-project/verl/releases/tag/v0.4.0)同日[作者完整说明 #1903](https://github.com/verl-project/verl/discussions/1903)。在 SGLang 用 sample 级别 rollout 承载多轮工具，Search-R1 为具名已有 recipe。对 vLLM AsyncLLM 另有 prototype，Megatron MoE 官方提供 preview 和具名输出组合。相较批级训练数据处理，该发布改变 tool response 与轨迹生命周期的边界，工具返回和 restart 检查仍需在受支持接口上验。官方预计或示例均不据以声明固定大小训练的性能或所有工具 schema 通过。[PyPI 0.4.0](https://pypi.org/pypi/verl/0.4.0/json)首 wheel 为 06-09，单独交接 W24。

## Gateway API Inference Extension

[06-05 Kubernetes Blog](https://kubernetes.io/blog/2025/06/05/introducing-gateway-api-inference-extension/)说明当时的 InferenceModel 面向业务模型与策略，InferencePool 面向平台端点，HTTPRoute 选择 Pool 后向 ESE 请求相关 queue、memory 与 adapters 的 endpoint 决策。作为既有接口介绍，需核能否给旧方案补独立实测：作者是 10 个 Llama2 replicas、H100 80GB、vLLM V1、LPG ShareGPT、对比一般 Service 的实测。吞吐同级，尾迟差异主要在本测试 400～500 QPS 之后，未公开实际副本布局、并发上限及长短分布足以一般复现。远端 prefix cache 与更复杂的扩缩容在原文是 roadmap，还需按对应版本验证。
