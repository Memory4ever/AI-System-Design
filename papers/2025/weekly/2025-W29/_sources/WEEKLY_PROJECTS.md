# W29 版本与工程实证

窗口北京时间 2025-07-13～19。[覆盖时间、分页与官方原字段](RELEASE_RANGE.json)区分 GitHub release、PyPI 包和主分支合并。仅在实质改变机制、正确性或兼容契约时入选；保留事实可用但无候选的止点。

## FlashInfer 0.2.8

[正式 v0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8)发布 07-15T06:52:25Z。前一可见 [v0.2.8rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8rc1) 07-09，下一 [v0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1) 07-23。核 [RC→GA 精确补丁](https://github.com/flashinfer-ai/flashinfer/compare/v0.2.8rc1...v0.2.8.patch) 11 份，累计 release notes 中在 W28 已核的 #1206／#1198 只复用。第 7 份 [#1249](https://github.com/flashinfer-ai/flashinfer/pull/1249)给较早受支持架构软件转换后备，不消除 FP4 表示或其它硬件限制。第 3 份 [#1213](https://github.com/flashinfer-ai/flashinfer/pull/1213)提供 MNNVL 归约；第 11 份 [#1255](https://github.com/flashinfer-ai/flashinfer/pull/1255)沿同一通信缓冲区发归约后发 RMSNorm，并保留分组、同步 flags 和 PDL 路径。源码是两次调用；此处的设备、数值及拓扑兼容均需单验。

## NCCL 2.27.6

[PyPI 2.27.6 JSON](https://pypi.org/pypi/nvidia-nccl-cu12/2.27.6/json)最早 aarch64 wheel 07-15T18:24:26.712842Z，即 BJT 07-16。CUDA 12 包可用与 GitHub 源码发布是不同角色。[NVIDIA 2.27.6 说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2277/release-notes/rel_2-27-6.html)在后来文档更新期保留技术语义，[维护者 #1793](https://github.com/NVIDIA/nccl/discussions/1793)的 07-28 公告是另一窗事件。P2C 由 PXN/C2C 扩到发送、接收，满足支持和配置才优先，仍为默认关闭的初步功能。网络插件兼任 tuner 的卸载与 Destroy/Abort 恢复调用前 device 是两个独立生命周期修补。CUDA 12.2/12.4/12.9 是文档列出的厂商测试范围，硬件分组、线程 stack、拓扑及实机 linked modules 的容量仍须各自验收。

## TensorRT-LLM 1.0.0rc3

[release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3) 07-16T08:25:01Z，[PyPI](https://pypi.org/pypi/tensorrt-llm/1.0.0rc3/json)同日的 upload 字段是 07-16T03:23:01.746554Z，首件列 tar.gz，不从日记误称同时间 wheel。与上周 [rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc2)及下周 [rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4)分开。源码 [#5204](https://github.com/NVIDIA/TensorRT-LLM/pull/5204)引入 `USER_PROVIDED` 和相应配置、drafter/resource manager、PyExecutor 路径及单元测试；自由提供 draft 不授输出效果或算法等价。原 [#5815](https://github.com/NVIDIA/TensorRT-LLM/pull/5815)关闭复用后作者不再见对应 reset/broken pipe，仍记排查部分丢请求，保留这个反例。Daily [EXAONE #5696 上游记录](../../../07/16/README.md#2-来源覆盖)为 07-14 已合 PR，并在 07-15 同模型通知出现，此处只核后续具体 RC 已交付的机制。

## Dynamo 0.3.2

[release](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18T05:21:10Z。原 [#1636](https://github.com/ai-dynamo/dynamo/pull/1636)加入可到期的 approximate KV index，将路由已见匹配读成估计。[#1731](https://github.com/ai-dynamo/dynamo/pull/1731)另以 per-worker SequenceHash→活动请求集合推 active blocks，即使没有 load metrics 也可用。它关心占用而非命中，二者的状态更新时间和失效各自记录。[#1420](https://github.com/ai-dynamo/dynamo/pull/1420)的 planner 以目标、观察和负载预测管理 P/D worker 数量；控制周期与请求逐次路由分别评估。发布没有把 TTL 匹配、实际缓存内容、可用容量、重调度时的 freshness 和实际 SLO 合在一个因果对照。

## Ray 2.48.0

GitHub [release](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-18T22:27:25Z、[PyPI](https://pypi.org/pypi/ray/2.48.0/json)第一件 22:32:08.358295Z，均归 BJT 07-19。作者 [#54376](https://github.com/ray-project/ray/pull/54376)将资源预算相关 can_submit_new_tasks 和 max_task_output_bytes_to_read 抽成 policy，并增 task_output_backpressure_time。输入入场和消费输出的阻塞条件能分别校验。[#53983](https://github.com/ray-project/ray/pull/53983)另改 ActorPool 扩容视角，原行为积累满所有 in-flight 槽才扩大。观测限制为 Ray Data execution，新增组织化接口不直接证明吞吐提高。Ray Train 的 collective 接口等来自同版另一子组件。

## 两个 Megatron Core RC

[0.14.0rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc1) BJT 07-14 / [本包](https://pypi.org/pypi/megatron-core/0.14.0rc1/json)，[0.13.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc3) 07-17 / [本包](https://pypi.org/pypi/megatron-core/0.13.0rc3/json)。两个 GitHub 原 release 空变更说明，但固定 tag 的 [0.14 package_info](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.14.0rc1/megatron/core/package_info.py)和 [0.13 package_info](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.13.0rc3/megatron/core/package_info.py)版本字段与发布吻合。并列版本不是先后线性升级。这两个版都在 PyPI 给 cp310／cp311 的 x86-64、ARM Linux 与源分发，Requires-Dist 逐项相同，Python 下限为 3.10。当前检查不凭 tag/包名评价训练机制。

选择两版 CP311 x86-64 wheel，逐包核官方 SHA-256。0.13.0rc3 为 `3bb3a03cdc9a96c41f40d871023e2434efceb82c255e86883668ad9ed6a9a96d`，0.14.0rc1 为 `75051b4afa18a8cf49b18e7249563e1389b79195d33cca2e0c9e685bc3f69eeb`。核心 Python 源文件 291／292 份，21 份有差。0.14.0rc1 新增 [HyperCommGrid](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.14.0rc1/megatron/core/hyper_comm_grid.py)，用 world size 与 rank offset 约束网格，创建按逆维度排序的规范 key，重复创建拒绝而非默用上一组选项。从打包存在不能推出默认训练入口已使用新类。[0.14.0rc1 固定 parallel_state](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.14.0rc1/megatron/core/parallel_state.py) 的 `get_expert_data_parallel_world_size` 在已初始化时对默认布尔形参求 `.size()`。[0.13.0rc3 原件](https://raw.githubusercontent.com/NVIDIA/Megatron-LM/core_v0.13.0rc3/megatron/core/parallel_state.py)对返回的进程组取大小。保留这个静态兼容性差异，未用它说明其他 tag、默认运行配置或多机结果。

## 其他周源及触发

- Transformers [4.53.2 ModernBERT Decoder preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-modernbert-decoder-preview) 07-16 对齐 Ettin 同家族的模型消费，并另列对应基线稳定 4.53.2（07-11）、4.53.3（07-22）。精确预览增加 causal decoder 的实现路径及 AutoModelForCausalLM 示例，不能当成稳定 PyPI 常规版，也不重复论文机制评分。
- llama.cpp 仅沿 [07-15 Daily](../../../07/15/README.md#2-来源覆盖)具名实现。ICML 至 PMLR／原公开记录只按 [各 Daily 定点触发](DAILY_REUSE.md#原-daily-覆盖与停点)，不合并为会议时整批首公开。
- PyTorch、DeepSpeed、verl、vLLM、SGLang、Triton Language、KServe、MCP 等本窗未入选情形各见 [去前后新版本的有界分页](RELEASE_RANGE.json)。区间内没有 release 事件时沿缓存真实停止位置，不把主线未审提交和发布条目等同。

## SGLang 07-17 MTP 与 overlap

[07-17 Eigen AI／LMSYS 原文](https://www.lmsys.org/blog/2025-07-17-mtp/#performance-evaluation)是独立台架结果。其 [SGLang #7998](https://github.com/sgl-project/sglang/issues/7998)页面显示 Jul 13 开立，当前 body 给不同运行、条件和计数，作为可复查配置路径。Issue 初稿的公开时间／正文版本不用于给台架测量提前归日。两个实例都使用 DeepSeek V3/H200，长上下文、两并发／rank 的一侧明确分离 overlap、MTP 择一和空对照。大集群短请求的 14.2% 远低于小集群对空对照的约 60%，工作负载与硬件一起变化，无法单独归因规模。正文的 “fully integrated” 列表提到 Two Batch Overlap，实验表却没有联合格，Future Work 明示暂不兼容，采用后者边界。接受长度影响节省轮数，仍需支付 draft/verify 计算和 EP、P/D 状态成本，不把作者宣称逐输出相同当作任意采样、输入、kernel 的验证。
