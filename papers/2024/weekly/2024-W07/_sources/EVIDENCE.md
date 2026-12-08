# W07 新增事件的确版证据和采用判断

七日已验收内容见 [DAILY_REUSE](DAILY_REUSE.md)。先有 [独立首批准入](FIRST_PASS.md)，再作下列作者确版对照；没有实跑过历史 GPU、训练、计量或请求测试。

## DeepSpeed v0.13.2

- 以 [官方发行](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.2) UTC 02-12 17:19:27Z → 北京 02-13 为本周事件，同日包首件 17:20:29.466347Z。较早合并的 #5008 作为发行内容证据，不写成首次公开；[W03](../../2024-W03/README.md#deepspeed-v0130)已经讲的是叶子整组抓取参数，不重复它的判断或分数。
- [#5008](https://github.com/deepspeedai/DeepSpeed/pull/5008.diff) 与正式 [参数标记](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.2/deepspeed/runtime/zero/parameter_offload.py#L386-L395)把显式 leaf 的参数归到其父处理单元。[Stage3 L1111–1196](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.2/deepspeed/runtime/zero/stage3.py#L1111-L1196)不再给这些参数逐个挂普通 `grad_acc` hook；改在 forward pre-hook 给需梯度的输入登记 hook，等输入梯度回传至计数为零，遍历这组参数，给缺失项填零并逐个调用已有 `reduce_ready_partitions_and_remove_grads`。这让同组 rank 的归约不只由本地活跃专家决定。归约提交时点后移，更多未归约梯度可能同时驻留；调用循环不是保证只有一次通信，也不证明任意动态图、重复进入和 rank 顺序都正确。
- [#5074](https://github.com/deepspeedai/DeepSpeed/pull/5074.diff)已包含在正式版：有需梯度输出却没有任何需梯度输入才报错；不能把 #5008 初稿的版本表述当发布验收。测试读了按 rank 激活、需梯度输入与显式错误用例，无 GPU 实测或叶子任意形式保证。
- **Books 整合：** `TRAIN-DEEPSPEED` [Ch41](../../../../../books/part-04-training-system/41-deepspeed.md#zero-算法为什么还需要-runtime) 原有 group 参数取用、组级等待和跨线程并发三种边界，本次只补显式 leaf 的反向归约参与序列。即使取参正确，不同 rank 的本地激活专家不同，仍须分开验证相容的父路径、梯度归约序列和峰值。实际写入及独立回读见下。

### Ch41 逐字 PRE

作者逐字提案先送主协调；其后主协调独立 PRE 通过机制：需梯度的登记输入完成后逐参调 reduce，确版遇到有需梯度输出却无可挂钩输入显式报错。该时点尚无共享写权，未写书。拟文只在「设定了工作集，还要规定并发消费者到达时谁负责把它取齐」之后、`External Parameter Access 为什么危险` 之前插入；末注只在 `SF-2026-DEEPSPEED-0-18-6` 后。保留此处原顺序。

> 取齐参数之后，还要决定何时提交反向梯度。若同一数据并行组的 rank 在一个已显式标记的 ZeRO-3 leaf 内选到不同专家，只靠各参数收到本地梯度时的钩子，可能让各 rank 提交不同的归约序列。[DeepSpeed v0.13.2](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.2/deepspeed/runtime/zero/stage3.py#L1135-L1197)等该 leaf 已登记的需梯度输入都收到反向回调，再逐参数调用既有归约路径；此时本 rank 的 `param.grad` 若为 `None`，就以零参与，不抹掉其它 rank 的贡献。有需梯度输出却没有需梯度输入时，该版显式报错。延后提交可能增加未归约梯度的瞬时驻留；验收应分开比对跨 rank 的归约顺序、单步梯度和峰值。这不是把整组压成一次 collective，也不保证任意动态图安全。`<!-- source-family:SF-2024-DEEPSPEED-5008 -->`

> `SF-2024-DEEPSPEED-5008` — [v0.13.2 确版 Stage3](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.2/deepspeed/runtime/zero/stage3.py#L1135-L1197)、[#5008](https://github.com/deepspeedai/DeepSpeed/pull/5008.diff)、[#5074](https://github.com/deepspeedai/DeepSpeed/pull/5074.diff)。只采显式 ZeRO-3 leaf 的反向归约参与及无可挂钩输入的报错条件；不改取参、缩放或次级分片结论。读了回归源码，未运行。

### Ch41 写入与独立 POST

主协调完成 W04 写入后明确释放写权，W07 作者才按 PRE 写入 [Ch41 正文](../../../../../books/part-04-training-system/41-deepspeed.md#zero-算法为什么还需要-runtime)（实际 L121）和 [Review note](../../../../../books/part-04-training-system/41-deepspeed.md#review-notes)（实际 L397），标识 `SF-2024-DEEPSPEED-5008`。作者回读，两处与 PRE 一致；去掉新增后全章与写前逐字节相同，W04 缩放、配置小节与 W10 次级分片位置未动。

主协调非写入者独立 POST **通过**：实读两处与相邻段、[确版 Stage3 L1135–1197](https://github.com/deepspeedai/DeepSpeed/blob/v0.13.2/deepspeed/runtime/zero/stage3.py#L1135-L1197) 的实际 hook 路径。确认取参与归约分开、须显式标记且各 rank 的父路径相容，缺少本地梯度以零参与、逐参提交不等于整组一次 collective；本次不涉及 W04 缩放或 W10 分片。历史回归未运行。此回执仅验 Ch41 写后，不是整周终验。

## vLLM v0.3.1

- [官方发行](https://github.com/vllm-project/vllm/releases/tag/v0.3.1) UTC 02-16 23:06:09Z → 北京 02-17，包首件 02-17 01:15:05.054714Z 仍是同一北京自然日。此前 [v0.3.0](https://github.com/vllm-project/vllm/releases/tag/v0.3.0) 已有 prefix caching，不再给家族计分。
- [v0.3.0 L123–150](https://github.com/vllm-project/vllm/blob/v0.3.0/vllm/worker/model_runner.py#L123-L150) 在 prefix 已 computed 时实际运行后缀，却按全长构造 LoRA mapping。[v0.3.1 L142–168](https://github.com/vllm-project/vllm/blob/v0.3.1/vllm/worker/model_runner.py#L142-L168) 同一前向分支按 `prompt_len - prefix_len` 写每 token 索引，开启 prompt logprobs 时也按后缀，否则保持 1。这是执行视图校正，不表示 cached tokens 的 logprob 可重建，更不授权跨 adapter 或模型复用已算 KV。实际 [Ch50 的 KV identity 与 Dynamic LoRA](../../../../../books/part-05-inference-system/50-vllm.md#可复用-kv-首先是一份语义契约) 已要求 prefix、因果历史与 adapter 身份兼容，本版本的索引修补仅是附属静态例证。
- 同版延伸的 [#2811](https://github.com/vllm-project/vllm/pull/2811.diff)／[#2855](https://github.com/vllm-project/vllm/pull/2855.diff) 仅记发布环境：实际 [L834–841](https://github.com/vllm-project/vllm/blob/v0.3.1/vllm/worker/model_runner.py#L834-L841) 检查 CuPy 已初始化且 custom all-reduce 未启用才能进入这条 all-reduce 上下文；非 AMD 的 worker 选择与 graph/stream 的路线不是 LoRA 变更。release 称修内存泄漏，不能从静态路径得出所有后端修复或量化收益。#2808 的默认选择及其余兼容项不作为第二个家族。

## SGLang v0.1.12

[GitHub 官方 Release](https://github.com/sgl-project/sglang/releases/tag/v0.1.12) HTML 原 `relative-time datetime=2024-02-11T14:49:18Z`，即北京时间 02-11 22:49:18；PyPI 首件 `2024-02-11T14:45:55.273711Z` 分开记。 [#174](https://github.com/sgl-project/sglang/pull/174.diff) 与该 tag 的 [Req L23–31](https://github.com/sgl-project/sglang/blob/v0.1.12/python/sglang/srt/managers/router/infer_batch.py#L23-L31)、[L66–100](https://github.com/sgl-project/sglang/blob/v0.1.12/python/sglang/srt/managers/router/infer_batch.py#L66-L100) 已确证原始输入计数另存；jump-forward 重新编码后已推进的生成并入 `input_ids` 并清空临时 `output_ids`，所以 [L544–550](https://github.com/sgl-project/sglang/blob/v0.1.12/python/sglang/srt/managers/router/model_rpc.py#L544-L550) 以初始长度做 prompt，累积输入与当前输出总长扣除初始长度做 completion。计的是该 runtime 可见 token 视图，不等核调用次数、用户账单、固定字符一一对应或 re-tokenization 前后的逐 token identity。另记 [02-05 官文](https://www.lmsys.org/blog/2024-02-05-compressed-fsm/)已发表压缩 FSM，并非 02-11 新机制。实际 [Ch51](../../../../../books/part-05-inference-system/51-sglang.md) 已分字符路径、重编码和 KV 对齐，[Ch70](../../../../../books/part-06-ai-infrastructure/70-cost.md#推理成本) 已分计量字段和真实工作量；本版历史修复不迁移计费规则。与本周只审计量的校准一致，不混入其他 logprob、backend 或兼容性公告。

边界反证：[入口 L237–275](https://github.com/sgl-project/sglang/blob/v0.1.12/python/sglang/srt/managers/router/model_rpc.py#L237-L275) 创建 `Req` 并固定计数之后，才做图像 padding 和长提示截断。因此只给普通、未改 prompt 长度的 jump-forward 修复签静态计量边界，不从该公式推出图像、多模态或长输入的通用计量正确。

## FlashInfer 发行时序和独立准入

[官方 Release 页面](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.2)实际 HTML `published_at=2024-02-16T11:38:42Z`，现页面条目具名列 #69（C++ API only）以及 #111 current stream。Git tag 的对象和提交不混：`refs/tags/v0.0.2` 对象 `4cbfcae9` 剥到 `1b758740a525876bd931ecc66fc56b2919f67aa3`，即 [CI revert #124](https://github.com/flashinfer-ai/flashinfer/commit/1b758740a525876bd931ecc66fc56b2919f67aa3.patch)，提交者时间为北京时间 02-18 08:13:05。release bump `c68d7ea` 亦晚于 Release 对象时钟，不回填这些字节的首可得时间。

本周较早的 [`d4146fb`](https://github.com/flashinfer-ai/flashinfer/commit/d4146fbfb00efa6302c8251f3b869ea4e4835e5e) 为 02-16 11:24:03Z，`version.txt=0.0.2`；`a389ed4`（北京 02-02，#69）和 `6c6c44a`（北京 02-08，#111）是其祖先。实测 git diff 从该预发行快照到现 tag 对 `decode.cuh`、`prefill.cuh`、`page.cuh`、`batch_decode.cu`、`batch_prefill.cu` 无变化。固定[掩码前精确位置](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/include/flashinfer/decode.cuh#L549)、[批次 prefill Q 位置](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/include/flashinfer/prefill.cuh#L1077)、[K 按请求偏移](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/include/flashinfer/page.cuh#L92)、[PyTorch 批 decode 绑定](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/python/csrc/batch_decode.cu#L151-L170)可复查。已送回独立方。只拟审本周 Release 声明对两条此前公开差额的产品交付，不造精确初版包、不把 Python 的 current stream 改动写成 Python 支持传入位置。

主协调后补独立准入：实读 raw decode L546–553、page L90–101、Torch bind L150–177，核 Q 回退 `seq_len - 1`、Q/K 位置参数与 current stream 分属两个边界、绑定 Q 实参仍 null；2+1+2=5，仅收 02-16 正式具名交付，不采包首公开或全绑定结论。作者证据另核 K [L619–627](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/include/flashinfer/decode.cuh#L619-L627) 只在请求的偏移存在时叠加它；PyTorch [paged prefill](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/python/csrc/batch_prefill.cu#L92-L120) 和 [ragged prefill](https://github.com/flashinfer-ai/flashinfer/blob/d4146fbfb00efa6302c8251f3b869ea4e4835e5e/python/csrc/batch_prefill.cu#L199-L223) 所核入口使用当前 CUDA stream，未传自定义 Q 位置，ragged 的 K 偏移也为 null。不推跨流同步、图捕获正确性或性能。[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) 已区分位置与 KV 复用身份，本版参数/绑定不需要再写 Books。
