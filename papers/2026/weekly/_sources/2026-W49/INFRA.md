# 2026-W49 · 工程来源回执与证据

北京时间窗口：2026-11-29 ～ 2026-12-05；访问：2026-12-06。主路径为项目官方 Releases，首屏 REST `GET /repos/{org}/{repo}/releases?per_page=30`，读 `published_at`，以 +08:00 的自然日归属；旧于周窗的明确发布为停止位置。API 是发布索引，不等于扫完源码、RFC 或所有 PR；只进发布说明或具名 PR 核验会改变判断的内容。版本发布与 PR 首次公开／合并是不同事件，不将旧 PR 当成周内首次公开。

## 每周工程来源

| 来源 | 官方入口及停止点（北京时间） | 结果／边界 |
| --- | --- | --- |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases)，最新 v2.15.0（10-29） | 已检查；无窗内发布。 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases)，最新 core_v0.20.1（11-20） | 已检查；无窗内发布。 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases)，v0.20.2（11-29）；上一条 v0.20.1（11-25） | 已检查；保留 v0.20.2 的混合并行 checkpoint 与 collective 正确性。 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases)，v0.10.0（12-03），首屏跨过周窗下界 | 已检查；保留 v0.10.0 的分片同步和发布／切换职责。 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases)，最新 v0.34.0（11-17） | 已检查；无窗内 release；[Qwen4 联合工程说明](https://blog.vllm.ai/2026/12/04/qwen4-35b-a3b)是 12-04 同家族实现旁证，复用 12-05 Daily，不另计 vLLM release 或模型。 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases)，v1.0.0（12-05），首屏跨过周窗下界 | 已检查；保留 v1.0.0 的混合缓存 publish cadence。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases)，最新 v3.9.0（10-28），首屏 8 条 | 已检查；不是 Triton Inference Server。 |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases)，v0.7.7rc1（12-03）、v0.7.6.post1（12-04）；v0.7.6（11-25） | 已检查；RC 的 Hopper epilogue 正确性修复已在旧正式版，不计新事件；post-release 查差分保留 AOT/JIT 选择约束。 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases)，nccl4py-v0.7.0（12-03）；core v2.32.7-1（11-24） | 已检查；保留 Python API 的限定异步完成语义，不称 NCCL core 新 release。 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases)，v5.25.0（12-02）、v5.25.1（12-03）、v5.26.0（12-04）；v5.24.1（11-25） | 已检查；相关递归 cache 修复按同家族连续 release 归并，不逐版重复打分。 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases)，最新 v0.22.0-rc0（11-28） | 已检查；无窗内发布。 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases)，ray-2.61.0（12-05），可见窗前 ray-2.57.2（11-25） | 已检查；保留认证默认变化，限官方防御语义；普通修复不逐项追踪。 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)，最新正式发布 2026-07-28（07-29） | 已检查；无窗内协议发行，不将主分支未确认提案视为正式规范。 |

## 具名按需触发

- `SRC-KUEUE`：从 [v0.21.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.0)（11-30）跟到 CapacityBuffer；同日 v0.20.9、v0.19.16 是旁支维护，不与新 API 混记。release 首屏 12 条跨下界。
- `SRC-TENSORRT-LLM`：从 [v1.4.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc5)（12-02）核公开部署约束；首屏 12 条跨下界。默认 KV manager 在超缓存的 chunked prefill 条件下存在已披露的可用性风险；不能当作稳定或所有版本行为。保留依赖前置容量测试的机制判断，不展开故障复现。
- `SRC-LLAMA-CPP`：从 [v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)（12-04）核正式版的 core/cache replay 与 scope；配置／模型支持项与滚动 `b*` build 不独立计分，没有逐个追读滚动 build。可提取“共享滑窗页必须对所有使用者退出可见范围才可复用、重复验证不能作为恢复推进的保证”两条版本旁证，不以异步工具功能作为候选；不把新增 Qwen4 支持重复记成模型发布。
- 未见具名触发：`SRC-JAX`、`SRC-TORCHTITAN`、`SRC-KUBEFLOW`、`SRC-LLM-D`、`SRC-GATEWAY-INFERENCE`、`SRC-DEEPEP`、`SRC-DEEPGEMM`、`SRC-A2A`。不继续翻 PR 或历史列表。评测或 venue 触发由对应分组归并。

## 周内候选与可核证范围

| 材料家族／发布日期 | 贡献与评分 | 审阅与建议 |
| --- | --- | --- |
| [DeepSpeed v0.20.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.2) · 11-29 | 混合专家分片和张量并行的训练状态须有稳定恢复布局；空贡献与 collective 成员资格分开。2+2+2=6 | 标准（兼带定点纠正正确性）；`TRAIN-DEEPSPEED`／`TRAIN-ZERO`，仅报告这一版本工程事实，不重写 ZeRO 原理。 |
| [verl v0.10.0](https://github.com/verl-project/verl/releases/tag/v0.10.0) · 12-03 | 目的端声明消费分片，版本完整加载才可切换；固定 rank 0 汇聚和接收全量不再是必要步骤。3+3+2=8 | 深入；优先 `TRAIN-CHECKPOINT` Ch35 核对“传输完成”和“消费授权”的具体缺口，不将一般异步持久化段落重复记为新机制；Ch33 只消费真实 policy 身份。 |
| [SGLang v1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) · 12-05 | 混合模型将每 chunk 发布递归状态改为依分叉／请求尾发布；KV 和快照有不同恢复几何。2+3+2=7 | 深入；`INFER-SGLANG` Ch51「持久布局与恢复粒度」已有稀疏 checkpoint、恢复整数边界、重放和密集回退；这是特定 release 的具象配置，未证明普遍新结论。 |
| [FlashInfer v0.7.6.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.6.post1) · 12-04 | 运行环境可用的通用 AOT artifact 不应在冷启动时被更特化的 JIT 自动挤掉；兼容、成本和安装状态共同决策。2+1+2=5 | 标准；仅报告 H100 SXM 80GB 上该 fused MoE loading contract，`INFER-TENSORRT-LLM` Ch49 已讨论冷启动全计划，不宣称性能保证。 |
| [NCCL4Py v0.7.0](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.7.0) · 12-03 | GIN 的等待超时与底层 operation 完成分开；缓冲、信号与连接不因一次 wait 返回而取得回收资格。2+2+2=6 | 标准；`INFER-PD-DISAGGREGATION` 可定位到状态搬运的完成约束；实验性 DSL 版本事实，不无条件纳入书稿。 |
| [Transformers v5.25.x 家族](https://github.com/huggingface/transformers/releases/tag/v5.25.0) · 12-02 起 | assisted generation 的验证回滚不能假定递归状态像 prefix KV 一样可裁切；要使已保存 cache 可继续生成。2+2+2=6 | 标准；`INFER-SPECULATIVE-DECODING` Ch48 已有受限 `recurrent` 逐位置保留状态的机制与成本判断，`INFER-SGLANG` Ch51 有 checkpoint 恢复与重放；已有覆盖。 |
| [Ray 2.61.0](https://github.com/ray-project/ray/releases/tag/ray-2.61.0) · 12-05 | cluster 与 Prometheus endpoints 的默认认证改变升级时的运行边界。2+2+1=5 | 发布／安全约束定点审阅；`PLATFORM-SECURITY`／`PLATFORM-MONITORING`，仅报告确切版本与上线前检查；不宣称 tenant 隔离或端到端安全。 |
| [Kueue v0.21.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.21.0) · 11-30 | 队列配额允许与 autoscaler 容量可兑现不等价；alpha 把“等供给”和“放行 Pod 调度”划成两步。2+2+2=6 | 标准；`PLATFORM-TRAINING-OPERATOR` Ch60 正文已有 admission、进程 readiness 与 world 形成分离；额外版本实现仅报告、未证明任意云容量可兑现。 |
| [TensorRT-LLM v1.4.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc5) · 12-02 | 即使 chunked prefill 可分计算，不能把它当作请求状态适配内存容量的证明；RC 的 known issues 划出版本风险。2+2+1=5 | 受影响的发布约束定点审阅；`INFER-TENSORRT-LLM`／`INFER-KV-CACHE`，仅报告，不作生产基线或外推至其它版本。 |
| [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1) · 12-04 | 同一物理 SWA cell 可被多个逻辑序列持有，是否退出可见区须对每个持有者判断。2+2+2=6 | 标准；`INFER-PAGED-ATTENTION`，已有物理复用不能覆盖活跃分支的适用边界；只把它作为版本实例，模型新增列表不计新机制。 |

### 证据边界

- DeepSpeed 当周是 version event。[AutoEP + AutoTP 的 Universal Checkpointing](https://github.com/deepspeedai/DeepSpeed/pull/8848)于 11-26 北京时间已合并，支持的是对应 ZeRO-3 folding 路径，并非任意 topology 或恢复一致性自动成立。[空本地梯度的规约参与](https://github.com/deepspeedai/DeepSpeed/pull/8918)早于周窗，说明局部空贡献应与 collective participation 分开，不证明所有 collective bug 已修。
- verl 当周是 release event。[v0.10.0 固定设计说明](https://github.com/verl-project/verl/blob/v0.10.0/docs/advance/sharded_nixl_weight_sync.md)及 [#8395](https://github.com/verl-project/verl/pull/8395)说明旧方案容易表达完整权重，然而每级 gather/集中发送与全量收件超出后端 TP/PP/EP 实际需要。新路径由训练分片拥有者发送，rollout 由 layout 声明自己能消费的切片，先写 staging 缓冲，再校验和加载；中途失败可能混世代，manager 拒绝恢复生成，须完整重试并等待在途写结束。该阻断只在经 manager 恢复的路径上成立，不能宣称所有副本入口都 fail-closed。独立的 [#8542](https://github.com/verl-project/verl/pull/8542)仅在拥有 immutable trainer snapshot 的 backend 才可早返；published 与 rollout committed 是两张完成票，不能把这个能力强加给所有 backend，或把传输 hash 当作训练数值一致性。持续并发、SLO 和端到端训练收益无可外推；不抄官方阶段加速数字。小稠密模型可保集中同步；LoRA、量化 rollout/QAT、动态 expert ownership 不在这条已披露路径上。PR #8395 11-27、#8542 11-05 已合并，不作为周内首次公开事件。
- SGLang [#49886](https://github.com/sgl-project/sglang/pull/49886)11-13 已合并；本周仅是 `v1.0.0` 版本默认契约。Level 2（默认）在分叉和请求结束发布，PD Prefill 完成 prompt 也是边界；带 sliding window 的分支仍须按 chunk 管理，以免提前释放需要的行。请求尾延续多时稀疏发布释放 state slots、减少向 host/SSD 复制；同时更多共享前缀并发分支或跨内部边界恢复时可能多做 Prefill，不能把 PR 的单负载优化外推。重点对照 Ch51 已有正文，不要求另建章节。
- FlashInfer v0.7.7rc1 列出 [#6160](https://github.com/flashinfer-ai/flashinfer/pull/6160)，但[旧正式版的同一实现文件](https://github.com/flashinfer-ai/flashinfer/blob/v0.7.6/include/flashinfer/attention/hopper/epilogue.cuh)已只保留消费方同步而去掉多余 barrier 到达，故不能按周内新正确性修复收录。反之，post1 的[官方差分](https://github.com/flashinfer-ai/flashinfer/compare/v0.7.6...v0.7.6.post1.diff)表明：已预装 H100 专用 artifact 时优先使用，只有通用 artifact 时沿用，二者都不在且具备工具链时才进入专用 JIT。它会放弃可能更快的专用路径来降低首用编译风险；不证明某负载更快。
- NCCL4Py `Compatibility Notes` 阐明需要匹配 v2.32.7 host library 与 device IR，Python 封装不自动校验后者，且 EFA GDA 不支持该异步 flush 组合。它不是跨设备验证。
- Transformers v5.25.0 `Generation`/`Cache` 与 [v5.25.1](https://github.com/huggingface/transformers/releases/tag/v5.25.1)指出 recurrent rollback/restart；[#51518](https://github.com/huggingface/transformers/pull/51518)于 12-01 北京时间公开，12-02 合并；v5.26.0 的通用 kernel integration 与补丁不代表这条行为再次首发，也未证明任意模型／cache 后端兼容。
- Ray 以正式发布页 `Every cluster` 和 `Prometheus and metrics` 对应上线验收，检查 metrics scraper 是否配对凭据及认证覆盖面；不提供绕过或复现步骤。Kueue [#17781](https://github.com/kubernetes-sigs/kueue/pull/17781)的官方 API 已可读，11-23 合并；v0.21.0 发布的 alpha gate 需要 alpha APIs 和实际能反馈容量的 autoscaler。Kueue 采信“容量满足”后才让队列向前，Pod 的 scheduling gate 另等各 PodSet buffer 释放，Pod Ready/训练成功另测。
- llama.cpp [#32309](https://github.com/ggml-org/llama.cpp/pull/32309)是 11-15 公开 PR、周内合并并出货。它将单持有者的 SWA 可见性判断改为所有持有者沿自己的位置边界都已掩蔽；未开启 SWA 的 cache 不走该分支。CPU cache 回归不证明模型输出和速度；共享窗还在使用时保留原物理 slot。
- 不入选：项目公告未透露执行机制、通用模型支持列表、普通封装修复、升级依赖或单硬件/单形状 kernel 宣传，连不上受影响设计则只收在上述覆盖。工程候选据官方 release/RFC/具名 PR，只承诺对应版本与版本限定命题；未做 GPU 或生产复现。工程表不替代 Weekly §6 独立复核。
