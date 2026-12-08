# W17 固定版证据与独立校准

窗口为 2025-04-20～26 北京时间。[首批](FIRST_PASS.md)五项均已由主线独立校准准入和最低深度；下文注明独立实读与作者续读的分界。源码与发布材料是静态证据；未执行 Torch 分布式、Kubernetes 滚更、CUDA kernel、模型生成或 SGLang wheel。

## PyTorch 2.7.0

独立实查 [compiler API L399–428](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/compiler/__init__.py#L399-L428) 与 [`_cache.py` L21–105](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/compiler/_cache.py#L21-L105)。两入口保存和装入的是已记录的 compiler artifact，不是运行进程快照。源码列 INDUCTOR、AUTOTUNE、AOT_AUTOGRAD、PGO；条目结构含类型、key、bytes，`CacheInfo` 返回被登记的 key，不是某次目标计算已经成功命中。代码版本、keys 和通常的使用端 guards 仍限制可用，不能把 Dynamo/所有设备缓存、模型权重、优化器、分布式 group、KV 或 CP 运行状态归进归档。导出后冷启动可能少走部分准备阶段，但本次无实机端到端测量，不授冷启动收益。

[Release tracked regression](https://github.com/pytorch/pytorch/releases/tag/v2.7.0#tracked-regressions)报告部分 535/CUDA 12.2 驱动的 NCCL 或 Symmetric Memory 初始化失败，只按所述受影响的组合记录。Native CP 是 prototype，官方 [2.7 发布文](https://pytorch.org/blog/pytorch-2-7/)列支持的 SDPA 类型，不由它推出同一 artifact 可以搬分片或迁移分布式状态。首件 PyPI 为 cp313t Linux x86_64（BJT 04-23），GitHub Release BJT 04-24；不说其余 wheel 同时齐备。

## Kubernetes 1.33 DRA

独立实查 [v1.33.0 ResourceSlice 架构 L41–57](https://github.com/kubernetes/kubernetes/blob/v1.33.0/staging/src/k8s.io/api/resource/v1beta2/types.go#L41-L57)。设备 identity 是 driver/pool/设备名，不是具体 ResourceSlice；pool 更新应按最高 generation，分片未齐时，不在需要完整视图的分配场景继续假定 pool 完整。聚合 count 是检查条件，不是读取快照原子性。扩展保留单独 gate/lifecycle，本次只采用 [官博 structured params](https://kubernetes.io/blog/2025/04/23/kubernetes-v1-33-release/#structured-parameter-support) 已写明的 beta v1beta2、滚更不删除重建 ResourceSlice 和非滚更注销后的 30 秒清理宽限。广告对象留存不等 ResourceClaim、设备 prepare 状态或工作负载实现原子恢复。4 月 23 官博日签、4 月 24 BJT GitHub 发布分开。

## MAGI-1

独立实读 [固定 HF 63e3f1b 原 README](https://huggingface.co/sand-ai/MAGI-1/resolve/63e3f1bfd027c6e8e66ff42ec7450d93d0f5a2b9/README.md)。作者回补更强原件：04-21 13:09:16Z 的 [主线修复 PR #3](https://github.com/SandAI-org/MAGI-1/pull/3) 及同 [`dd77c19` README](https://github.com/SandAI-org/MAGI-1/blob/dd77c19ad2bd4e6ed69b83cfd40f983bda313c7f/README.md#L20-L55)（同日 Git 时间和公开 PR，配 April 21 发布声明）。固定文本已有作者 PDF URL、24 帧内共同去噪、块间因果及早于前块结束开始后块的设计。HF API 对 63e3f1b 显示 UTC 04-26T17:35:10Z（BJT 04-27），它是同一路径后补，不拿来独立证明 04-21 PDF 字节或全部权重可下载。该版本 README 中列有 24B 模型工件；4.5B 正式权重宣布日期为 04-30，不回填。五月 [2505.13211v1](https://arxiv.org/abs/2505.13211v1) 是另一发布事件；一月 [2501.12389v1](https://arxiv.org/abs/2501.12389v1) 是另一研究家族。

固定 [`video_generate.py`](https://github.com/SandAI-org/MAGI-1/blob/dd77c19ad2bd4e6ed69b83cfd40f983bda313c7f/inference/pipeline/video_generate.py) 的 `generate_sequences`、`get_timestep`、`generate_denoise_status_and_sequences` 按 window/stage 构造不同 chunk 共用的一轮输入，同时为它们设不同噪声时间；积分后的完成分支才发 clean chunk 给消费侧（约 L697–742）。因此在静态实现中可区分跨块重叠与已提交帧，不把 README 的“up to four”当任意配置、实测时延或同时四个 CUDA kernel。可选历史范围、显存/去噪步和 codec 均另有成本，不授无限长度、恒内存、无漂移、物理 world-state 正确。

## MagiAttention v1.0.0

独立实查作者博客 [Comp Load-Balance L87–99](https://sandai-org.github.io/MagiAttention/blog/#comp-load-balance)。作者补 [v1.0.0 Release](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.0) UTC 04-21T01:51:24Z，tag 指向 `0bdc141a`；[固定 solver](https://github.com/SandAI-org/MagiAttention/blob/v1.0.0/magi_attention/meta/solver/dispatch_solver.py#L760-L835) 有 `MinHeapDispatchAlg`，根据 workload 从轻桶分配并更新 heap；[固定 metadata](https://github.com/SandAI-org/MagiAttention/blob/v1.0.0/magi_attention/meta/_calc_dispatch_meta.py) 组织分派输入，读受限 mask 而不是仅用序列长度。博客的等 chunk 个数使非 attention 的 token 负载较平，mask area 把 attention 的工作量另估；受约束的贪心不保证最优，mask area 也不等 CTA、通信、带宽或实际墙钟。当前代码和后续增加的 overlapping masks、通讯优化不倒填为 v1.0.0，未测性能。

## SGLang 两个 post

三只 wheel 的精确上传和 SHA-256 在 [首批](FIRST_PASS.md)。作者与独立方都使用 PyPI exact ZIP。post2 的 `sglang/srt/constrained/xgrammar_backend.py` L61–71、112–124在已有 token 许可掩码上，按设备和 CUDA 路径可用性分派，补 Triton bitmask application，非新增 grammar、工具协议或默认对所有设备启用。post3 的 `sglang/srt/disaggregation/nixl/conn.py` 中 `register_buffer_to_engine`、`update_transfer_status/is_done` 使 NIXL 后端自行注册与汇合进度；`utils.py` 将 sender/receiver/manager/bootstrap 对应同一后端，`server_args.py` choices 增加 `nixl`，默认 `mooncake`。不是改变 PD 路由，不能从注册、完成标记或新增路径推断网络互通、所有失败态或性能。post2/3 共享一个家族但保留 04-21、04-22 两事件；v0.4.6 不在本窗。

## TensorRT-LLM 0.20.0rc0

作者实读 [#3610 差分](https://github.com/NVIDIA/TensorRT-LLM/pull/3610.patch) 的官方 PR 文件及[确版源码 L472–554](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.20.0rc0/tensorrt_llm/_torch/modules/attention.py#L472-L554)，主线另用公开 patch 和确版 raw 补核，不代终验。确版先查 `mha.support_fused_rope()`；为 false 时保留 `compressed_kv`，只旋转 `q` 的 PE 分量及 `k_pe`，在原有 context/generation 分支调用各自后端前处理，且要求 `position_ids`。`support_fused_qkv()` 是另一个判据，不能由 RoPE 路径推导。不限同版本 backend 的普遍矩阵，也不签混形正确性、普通 TensorRT 编译图、执行速度或端到端时长。本次只报告 RC 的实现分工，不修改 Ch49。GitHub Release 与 PyPI 首件分别为北京 04-23 与 04-24。
