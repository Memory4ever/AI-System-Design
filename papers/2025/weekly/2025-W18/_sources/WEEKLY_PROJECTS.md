# 2025-W18 工程来源与证据

检查时间：2026-12-02 09:36～09:42（北京时间）。窗口为 2025-04-27～05-03。GitHub Releases 用正文 `released this` 的 `datetime`，PyPI 用项目 `releases` 内最早文件 `upload_time_iso_8601`，均转北京时间。Ray 旧稿的 04-29 是 UTC 日期。Ray Releases REST 查询返回 `403`，`X-RateLimit-Remaining: 0`；改用公开 Release 列表页和具名版本原件，未继续请求 REST。下面的分页是用于定位窗内公开 release 的实际日期切片，范围限项目主线的发布和发布说明触发的关键实现。

## 到期工程来源

| 来源 | 实际入口、停止范围及结论 | 限制 |
| --- | --- | --- |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，窗边相邻 `v2.7.1` 06-05、`v2.7.0` 04-24；窗内零 Release。第 3 页 10 条全部更早，首项 2024-03-28，止。 | GitHub Release 事件。 |
| SRC-MEGATRON-LM | [Releases 第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 和[第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5) 各 10 条，前页最早 `core_v0.12.0` 05-07，后页最新 `v0.12.0rc3` 04-16；窗内零 Release。 | Git tag 和发布条目分开。 |
| SRC-DEEPSPEED | [Releases 第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 和[第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 各 10 条；第 4 页跨窗，邻接 `v0.16.8` 05-20、`v0.16.7` 04-18；窗内零 Release。 | GitHub Release 事件。 |
| SRC-VERL | [Releases 第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条、第 2 页 6 条到末项，邻接 `v0.4.0` 06-07、`v0.3.0.post1` 04-03；窗内零 Release。 | 不借后来的版本接口追认窗内公开。 |
| SRC-VLLM | [Releases 第 5 页](https://github.com/vllm-project/vllm/releases?page=5)、[第 6 页](https://github.com/vllm-project/vllm/releases?page=6)、第 7 页各 10 条；第 5 页最早 05-15，第 6 页含 `v0.8.5` 和 `v0.8.5.post1`，最近窗前为 `v0.8.4` 04-14，第 7 页全早于本窗。 | 两个发布事件并为同一发布家族，旧 PR 日期另记。 |
| SRC-SGLANG | [Releases 第 4 页](https://github.com/sgl-project/sglang/releases?page=4)、[第 5 页](https://github.com/sgl-project/sglang/releases?page=5)、第 6 页各 10 条；第 5 页窗内为 `v0.4.6`，邻接 `v0.4.7` 06-12、`v0.4.5` 04-07。维护者在 [#6279](https://github.com/sgl-project/sglang/issues/6279) 说明 Release 页只维护主要版本，故补 [PyPI JSON](https://pypi.org/pypi/sglang/json) 目录实际 161 个含文件版本，邻接 `0.4.5.post3` 04-22 到 `0.4.6.post3` 05-10，窗内另有 `post1`、`post2`。 | 两个 post 是同一家族的独立 artifact 事件，见下方定点 diff。 |
| SRC-TRITON-LANGUAGE | [GitHub Releases](https://github.com/triton-lang/triton/releases) 首页八条最早 `v3.4.0` 07-31，第 2 页没有条目。项目 [PyPI 发布史](https://pypi.org/project/triton/#history) 跨窗 `3.3.0` 04-09、`3.3.1` 05-29，无窗内发布。 | 只核编译器语言；PyPI 日期是官方 artifact 日期。 |
| SRC-FLASHINFER | [Releases 第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36)、[第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)、第 38 页各 10 条；第 37 页最近窗边 `v0.2.6` 06-07、`v0.2.5` 04-04。项目 [PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 123 个含文件版本给出相同邻接，无窗内独立发布。 | vLLM V1 中的 FlashInfer backend 接入归 vLLM 发布事件。 |
| SRC-NCCL | [GitHub Releases 第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 九条到末项 `v2.28.3-1`，第 3 页无条目，日期未到本窗；转查 [NVIDIA Release Notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html) 2.26.2、2.26.5、2.27.3 和 [官方分发包 JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json) 35 个含文件版本，邻界 04-08 的 2.26.2.post1、06-04 的 2.27.3。窗内 `2.26.5`。 | 05-03 是 NVIDIA wheel 上传对应北京时间，不由代码 tag 推公开日期。 |
| SRC-HF-TRANSFORMERS | [Releases 第 8 页](https://github.com/huggingface/transformers/releases?page=8)、[第 9 页](https://github.com/huggingface/transformers/releases?page=9)、第 10 页各 10 条；第 9 页窗边为 04-24 Qwen2.5-Omni preview、05-08 多个 preview，第 10 页最新为 04-22。唯一窗内为 [Llama Guard 4 preview](https://github.com/huggingface/transformers/releases/tag/v4.51.3-LlamaGuard-preview)，`2025-04-30T08:43:37Z`。 | 官方明确为基于 main 的非 semver tag，按模型家族的配套 artifact 记录。 |
| SRC-KSERVE | [Releases 第 2 页](https://github.com/kserve/kserve/releases?page=2)、[第 3 页](https://github.com/kserve/kserve/releases?page=3) 各 10 条，后者窗边 `v0.15.1` 05-15、`v0.15.0` 03-31；无窗内 Release。 | 只限可见发布条目。 |
| SRC-RAY | [Releases 第 3 页](https://github.com/ray-project/ray/releases?page=3)、[第 4 页](https://github.com/ray-project/ray/releases?page=4)、第 5 页各 10 条；第 4 页唯一窗内 `ray-2.45.0`，邻接 `ray-2.46.0` 05-08、`ray-2.44.1` 03-28。 | 发布与较早 PR 分开。 |
| SRC-MCP | [规范 Releases 列表](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9 条，窗边规范 `2025-06-18` 的发布时间为 06-19 BJT，`2025-03-26` 为 03-26；第 2 页无条目。窗内零规范 Release。 | 规范日期字段和 GitHub 发布元数据分开，范围为规范库。 |

## 确认的按需或表外入口

- `SRC-TENSORRT-LLM`：Dynamo `v0.2.0` 发布明确限定 TRT-LLM backend 示例。TensorRT-LLM [Releases 第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 到[第 9 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=9)，各 10 条，邻接 `v0.20.0rc0` 04-23、`v0.19.0` 05-09，唯一窗内 [v0.20.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc1)。这是独立引擎预览，与 Dynamo 集成可运行资格分开。
- `SRC-DEEPGEMM`、`SRC-DEEPEP`：SGLang `v0.4.6` 中明确出现依赖选择和低时延端兼容信号。读 [DeepGEMM 默认策略](https://github.com/sgl-project/sglang/pull/5580) 和 [DeepEP 低时延适配补丁](https://github.com/sgl-project/sglang/pull/5068.diff)。上游 [DeepGEMM Releases 首 10 条](https://github.com/deepseek-ai/DeepGEMM/releases) 最早 2025-09-29、第 2 页无条目；[DeepEP 首、末项](https://github.com/deepseek-ai/DeepEP/releases) `v1.2.1` 为 2025-09-16。窗内采用事实是 SGLang 的绑定或默认值，未找到独立上游 GitHub Release。
- `SRC-JAX`：旧 W18 [归档](./LEGACY_2040758.txt) 工程主线提及。核 [Releases 第 3 页](https://github.com/jax-ml/jax/releases?page=3) 10 条与 [PyPI JSON](https://pypi.org/pypi/jax/json) 199 个含文件版本，窗边 0.6.0 04-17、0.6.1 05-22，窗内无版。源是定点补检，未扩普通提交。
- `SRC-KUEUE`：为 Ray 候选排查同周是否存在同类 workload admission 变更。[Releases 第 11 页](https://github.com/kubernetes-sigs/kueue/releases?page=11) 10 条，邻接 04-25 `v0.11.4`/`v0.10.5`、05-27 `v0.10.6`；第 12 页全早于本窗。没有窗内 Release。
- 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases?page=8)。旧 W18 工程主线提及，作为推理运行时补检。[第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条到 06-06；第 8 页 4 条到 03-18，邻接 `v0.1.1` 04-17、`v0.2.1` 05-23；窗内 `v0.2.0`。

## 通过初筛的工程家族

下列分数为本证据记录作者的建议，归并与独立复核由周报负责。发布前已公开的 PR 仅作机制依据；发布与修补各自保留日期。

### [vLLM v0.8.5 与 v0.8.5.post1](https://github.com/vllm-project/vllm/releases/tag/v0.8.5)

版本发布于 `2025-04-28T21:13:09Z`，北京时间 04-29。建议 `2+2+3=7`。V1 原有的本地 scheduler/worker 所有权进入外部 KV 路径后，必须区分可命中、已为外部状态预留、可参与注意力三个时点。读取 [tag 的 Connector Base](https://github.com/vllm-project/vllm/blob/v0.8.5/vllm/distributed/kv_transfer/kv_connector/v1/base.py) 和 [LMCache 实现 PR](https://github.com/vllm-project/vllm/pull/16625)。Scheduler 只确定远端匹配 token 数、allocate 后更新 connector 状态并构建 step metadata；worker 在 forward 绑定该 metadata，提前加载、在具体层等待可读、在 forward 退出前等保存完成以防 paged KV 被覆盖。`#15960` 公开于 04-03 BJT、并入 04-18 BJT，LMCache `#16625` 公开于 04-15、并入 04-26 BJT，本周是公开版本边界。接口标为实验性，源码约束不证明远端命中一定划算，也没有统一硬件、并发或 SLO 比较。

[v0.8.5.post1](https://github.com/vllm-project/vllm/releases/tag/v0.8.5.post1) 发布 `2025-05-02T18:03:41Z`，北京时间 05-03，不重复评分。其 [#17574](https://github.com/vllm-project/vllm/pull/17574) 05-02 公开、05-03 BJT 合并。V1 FlashAttention 3 的 AOT 调度 metadata 要跟实际层使用的窗口一致。补丁 `flash_attn.py` 的 metadata builder 获取各层配置；只有一种时传其窗口，混合层时关闭该 AOT 路径。这个回退保留层本身的 attention 语义，无一般吞吐或其他 backend 结论。[#17567](https://github.com/vllm-project/vllm/pull/17567.diff) 在 scheduler 把缓存的请求结构放回池前排除本轮已完成请求，并增加五请求的生命周期回归；它说明复用池自身也消费完成状态，不代表任意负载下的内存或泄漏保证。

Books 建议为 `INFER-VLLM` [Ch50 §KV Cache 从 HBM 分配器演化为分层数据面](../../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面) 覆盖 scheduler/runner 的外部 KV 就绪与回收契约。AOT 窗口冲突宜作为具体纠错示例；[Ch47 §Kernel 怎样保持语义](../../../../../books/part-05-inference-system/47-pagedattention.md#kernel-怎样保持语义)已有 block 表不改变 attention 语义，是否补 AOT 跨层同窗前提由周报复核决定。

### [SGLang v0.4.6 发布族](https://github.com/sgl-project/sglang/releases/tag/v0.4.6)

GitHub Release `2025-04-27T21:47:10Z`，北京时间 04-28。建议 `2+2+2=6`，对 page 传输 ABI 及版本更正定点深入。[#5561](https://github.com/sgl-project/sglang/pull/5561.diff) 已于 04-20 公开和合并，发布新能力落本窗。`prefill.py` 将 KV token 个数向上折算为 page 个数，`decode.py` 以 extend allocator 分配 page（page size 为 1 保留旧支），再把两个角色的索引转成 page 索引；`utils.py` 的换算前提是末页以外的页满，`memory_pool.py` 把每条传输字节长度由一个 token 槽扩成一页。源或目标缺少同意的页布局时，不能只替换发送端；接受同构布局下的具体支持范围，未验证任意异构组合、最后一页边界的运行轨迹或端到端成本。

[PyPI](https://pypi.org/pypi/sglang/json) `0.4.6.post1` 在 `2025-04-28T19:57:32.786660Z` 首上传，04-29 BJT；`post2` 在 `2025-05-01T05:05:03.012400Z` 首上传。[post1 定点 diff](https://github.com/sgl-project/sglang/compare/v0.4.6...v0.4.6.post1.diff) 的 P/D warmup 创建 fake transfer sender/receiver，启动探测与真正链路验收需分开。同期增加 Qwen3 reasoning parser，作为 Qwen3 运行端证据并账。[post2 定点 diff](https://github.com/sgl-project/sglang/compare/v0.4.6.post1...v0.4.6.post2.diff) 给 `tp_worker.py`、model runner 和 scheduler 加 PP rank/group、proxy tensor 交接及前后 stage 路径；这是额外的执行兼容维度，不能把 v0.4.6 的发布预告或 post1 artifact 当作已经部署现场验证。两份 diff 分别扫描了文件清单（85/123 个路径），并定点读上述调度、P/D、parser 和依赖改动；未据此逐项评价全部文件。

Books 建议 `INFER-PD-DISAGGREGATION` [Ch55 §降低 Handoff 成本](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) 已覆盖精确逻辑身份、源/目标布局和真正可消费的边界；fake warmup 的验证权限可以作为这组发布的报告限制。Ch51 [§一个 Release 可能同时改变三种不同 Ownership](../../../../../books/part-05-inference-system/51-sglang.md#一个-release-可能同时改变三种不同-ownership) 管跨层归属，Qwen3 parser 证据归同模型发布。SGLang 启用 DeepGEMM 的 [#5580](https://github.com/sgl-project/sglang/pull/5580) 是 FP8 blockwise GEMM 的默认策略、硬件和操作条件，DeepEP [#5068](https://github.com/sgl-project/sglang/pull/5068.diff) 是低时延分发与 CUDA Graph 等配置的适配，保留该 release 的依赖边界，未观察到它们引入独立的新上游家族。

### [Ray 2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0)

发布 `2025-04-29T21:21:07Z`，北京时间 04-30。建议 `2+2+2=6`，对 autoscaler correctness 定点深入。[#51122](https://github.com/ray-project/ray/pull/51122.diff) 的 `terminate_nodes_to_enforce_config_constraints` 在判断 idle termination 前将 pending placement groups 转为普通资源需求或 strict-spread 需求，合并显式 resource requests；按当前静态节点资源作估计时，能满足相应 demand 的节点被加入禁止缩容集合。实现只以估计算法守住候选节点，没有承诺 gang 已放置。合成回归使用两份 CPU bundle、初始一台 worker，把该节点标成超过 idle threshold，断言它不会被移除。没有真实 GPU 浪涌、租户公平、云配额或 workload 完成时间结果。PR `createdTime=2025-03-06T08:23:38Z`、`mergedTime=2025-03-20T16:38:30Z`，版本发布是本窗事件。

同版 [#52202](https://github.com/ray-project/ray/pull/52202.diff) 处理 bundle prepare/creation 与节点死亡交错，模拟用例只证明所覆盖状态变换和未放置 bundle 重新排程。[#50624](https://github.com/ray-project/ray/pull/50624.diff) 在 compiled graph 的 GPU communicator 接口提供 ReduceScatter/AllGather，与 scale-down 修复处在不同执行层。Ray Data release 中 sort/shuffle 的速度数字不进入结论，发布摘要未给足比较负载与机器条件。Books `PLATFORM-GPU-SCHEDULER` [Ch63 §Gang、Queue 与 Fairness](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gangqueue-与-fairness) 已有 gang 共同准入和回收语义，现行 [§Fragmentation](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生) 的恢复拓扑不直接覆盖 pending demand 对 idle termination 的反作用；若要采用这一具体差额，在 Ch63 当前 gang 段比较，不能把单产品回归写成所有 autoscaler 的规则。

### [NVIDIA NCCL 2.26.5](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html)

NVIDIA CUDA Installer Team [PyPI 2.26.5](https://pypi.org/project/nvidia-nccl-cu12/2.26.5/) 文件首上传 `2025-05-02T23:32:43.197366Z`，北京时间 05-03。源码对应 [v2.26.5-1](https://github.com/NVIDIA/nccl/tree/v2.26.5-1)。建议 `2+2+2=6`，按版本纠错深入。NVIDIA `Fixed Issues` 说明，满足 driver 条件可尝试 cuMem host allocation，实际能否工作还取决于 NUMA 等容器环境。[Tag 的 `ncclCuMemHostEnable`](https://github.com/NVIDIA/nccl/blob/v2.26.5-1/src/misc/cudawrap.cc#L51-L103) 依据 CUDA 版本和配置决定启用资格，然后按 host NUMA 和 allocation granularity 尝试 `cuMemCreate`。分配调用失败时关闭 cuMem host 分支并采用 `/dev/shm`，而配置和探测成功也只覆盖该试分配。官方同列 CUDA Graph capture overhead、RoCE ECE 交换、超过 80 ranks 的 MNNVL all-to-all-like hang workaround 和多域非同构的 GDR 初始化修复。说明指向各自的失败条件，不能用 2.26.5 版本号推所有容器、设备和集群通信都通过。更改依赖实际 host、driver 和 transport，未运行自己的性能或故障测试。Books `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) 负责 collective 语义与传输实现的区分。host allocation 健康探测细节适合作为版本化部署限制，是否有独立长期差额由书稿审阅决定。

### [NVIDIA Dynamo v0.2.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.2.0)

发布 `2025-05-01T00:33:28Z`，北京时间 05-01。建议 `2+2+2=6`。从静态角色池进入负载驱动的实验 Planner 时，先分出 prefill 待处理队列与 decode/aggregate 的 KV 占用，按阈值及控制周期调整，每周期最多改一个 worker。新增 worker 先经 discovery。缩减 prefill 与 decode 的排空入口不同，后者在文档中先撤销 endpoint lease、停止新路由，再完成当前请求。[Tag 的 Planner 说明](https://github.com/ai-dynamo/dynamo/blob/v0.2.0/docs/planner.md) 限定为负载阈值控制并给出扩容缓冲期。其矩阵与末段对 Kubernetes Planner backend 的描述不一致，实际 [Planner 入口](https://github.com/ai-dynamo/dynamo/blob/v0.2.0/examples/llm/components/planner.py#L33-L60) 使用 `LocalConnector`，所以只采用这条入口的机制。Release Notes 在 `Known Issues` 明说内部实例显示 multi-node 70B 有退化、公开云 guide 尚在核验、TRT-LLM 示例在该版不可运行。`INFER-DYNAMO` [Ch52 §Planner 是反馈控制](../../../../../books/part-05-inference-system/52-dynamo.md#planner-是反馈控制) 已有不同负载信号、pending/ready 与 drain 的分账。初期阈值仅支持局部机制，无生产 SLO 或故障恢复实测。

### [TensorRT-LLM v0.20.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc1)

预发布 `2025-04-29T08:54:01Z`，北京时间 04-29。建议 `2+2+2=6`。原先的通用 MoE 通信路径以 all-to-all 作为结果契约；[预览 PR #3504](https://github.com/NVIDIA/TensorRT-LLM/pull/3504.diff) 把一条 MNNVL 专用路径导入 PyTorch execution flow。`_mnnvl_utils.py` 先计算 token 的目标专家 rank、发送和接收计数及映射，用跨 rank 可寻址 workspace 做变长 dispatch，再用逆向索引汇回。`_torch/modules/fused_moe.py` 限定开启 attention DP、多 rank、MNNVL 探测、EP rank 数大于 top-k；架构/NVLink 检查在源码自称只是 proxy。支持 2D 发送张量和共享 workspace mapping 也受限制。源有条件单测，未展示任意拓扑、多配置生产基准。同版 PyTorch LoRA、return logits 是适配面，不外推 fast path 正确性。Books `INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已有同 MNNVL 后续版本关于通信路由、有效计数与接收缓冲区的分账，源码足以说明这一预览分支出现，不能把后续移除 host 同步的修复倒投本版。

## 代表性排除及去重

- Transformers 的 LlamaGuard 非 semver preview 增加模型入口；正文给出图片/文本接入以及 model card，没有作为稳定框架发布的新 scheduler、cache 或 ABI 契约。独立候选由 Meta 的实际模型公开材料判断；库适配作为同家族佐证。
- 本窗发行中 Qwen3-2504 兼容点归入模型家族：vLLM 04-29 的 dense/MoE 与依赖窗口、SGLang 04-29 PyPI `post1` 的 parser。无需由相同模型兼容性再计两次独立的技术候选；引擎各自继续保有其 KV、P/D 状态变化。
- `vLLM v0.8.4`、`Transformers v4.51.3` 和 `SGLang v0.4.5` 的发布均在窗外。SGLang `0.4.6.post3` 首 PyPI 文件为 05-10 BJT，留待其实际周窗；当前发布史与包索引都保留这些边界。
