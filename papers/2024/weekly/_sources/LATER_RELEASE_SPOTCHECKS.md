# 后续周的四个具名版本差额

这些条目来自已取得 [Release B 时间索引](RELEASES_B.md#全年-github-release-时钟索引)的正式对象。这里只读底下的精确路径和反侧，不是全年候选清单、一次完整的周扫描或独立验收。各周仍须核原日报去重、正式对象与镜像/包时钟、其他到期来源，以及 Books owner。

## W32：Transformers v4.44.0

[08-07 正式发布](https://github.com/huggingface/transformers/releases/tag/v4.44.0)提出 Offloaded KV、静态缓存 export 和可编译 generate，三者不互证。[确版 cache_utils.py L469–535](https://github.com/huggingface/transformers/blob/v4.44.0/src/transformers/cache_utils.py#L469-L535)把本层仍需返回的 K/V、前层移到 CPU、后层搬回原设备分层，另建 CUDA prefetch stream；读本层前仍有同步，beam reorder 并不是搬运时自动免费完成，而是延迟消费索引。只保层粒度 KV 放置与消费时钟，不能把局部编译耗时改善当 runtime 吞吐、或把 CPU offload 当显存和端到端双赢。W02 的 Triton 调试与 W08 的 StaticCache 不重列；需核 Ch45/54 实际现有 offload。

## W42：KServe v0.14.0

[10-16 正式版](https://github.com/kserve/kserve/releases/tag/v0.14.0)列 ClusterLocalModel CR、节点容量相关状态与控制器，另有多节点 API，不应把这些作为一个无条件分布式推理能力。已定点读取 [#3955 diff](https://github.com/kserve/kserve/pull/3955.diff)，在 CRD 枚举与类型中增加 `NodeDownloadPending`；这个状态字面不能单独证明 controller 会判定下载完成或正确路由。下一步先对 [RC0](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0)／[RC1](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc1) 的状态、实际下载/缓存 controller 与类型消费做确版对照；若原机制已在早一 RC 对外交付，则只收稳定版实质差额，或仅记日期。安全条目只保防御范围，不展开风险实现。

## W43：Transformers v4.46.0

[10-24 正式发布](https://github.com/huggingface/transformers/releases/tag/v4.46.0)的 [确版 modeling_utils.py L2080–2172](https://github.com/huggingface/transformers/blob/v4.46.0/src/transformers/modeling_utils.py#L2080-L2172)有默认开启的 `mean_resizing`；词表扩增时，除输入向量外，输出头未绑定权重的分支也显式传入这个选择。[#33325](https://github.com/huggingface/transformers/pull/33325)属初始化契约线索而非现有 token 的语义训练或 KL 保证。标准审阅前精确核 L2272–2299 的分流、协方差可用性/均值回退、旧向量复制/权重绑定，比较 Ch11/12 实际 owner；实现中已有兜底不推出任何模型都得用这个默认。

## W49：Ray 2.40.0

[12-04 正式版](https://github.com/ray-project/ray/releases/tag/ray-2.40.0)把取消前尚未分配副本的边界列作 Serve 纠错。实读 [#48496 diff](https://github.com/ray-project/ray/pull/48496.diff)，同步 future 和异步等待的已取消分支将底层异常转换为绑定 request ID 的 `RequestCancelledError`，测试契约也改为该异常。只保“取消来源对调用者可辨识”的证据，不推 cancellation 到达 GPU、已释放槽位或业务副作用撤回。随后核调用链、确版两种分配时序规范与 Ch42/62 owner；不要同 LongPoll 批合并误写成容量优化。
