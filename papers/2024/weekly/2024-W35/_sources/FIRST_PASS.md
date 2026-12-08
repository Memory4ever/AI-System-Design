# W35 作者确版增量和准入

北京时间 2024-08-25 ～ 08-31；09-01 周日汇编。[七份 Daily](../../_sources/DAILY_REUSE.md#2024-w35)已逐份核对前一日窗口、完成及 §6，不原样重列。保留 [08-29 MLCommons](../../../08/29/README.md#4-证据与知识整合) 和 [08-30 TensorRT-LLM](../../../08/30/README.md#4-证据与知识整合) 实际触发与既有 Books 决定：MLPerf 套件场景、长度和质量门不能换算；TensorRT-LLM 0.12.0 的确版兼容不当历史实跑。

[Release A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)本窗无正式对象，限七个指定项目的可见历史对象；[Release B](../../_sources/RELEASES_B.md#2024-08)和 [PyPI](../../_sources/PYPI.md#2024-w35)实际不为空。三个 SGLang 版本只有已列包分发与固定 tag，不虚构 GitHub Release 日期。

| 入口 | 已查原件与首批边界 |
| --- | --- |
| [FlashInfer v0.1.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.6)，北京 08-27 | [确版 cascade.py L373–441](https://github.com/flashinfer-ai/flashinfer/blob/v0.1.6/python/flashinfer/cascade.py#L373-L441)：每层独立页描述和计划，`run` 以同一分页 KV 容器求各层输出和 LSE 再合并；只有末层用传给 `plan` 的 causal 标志，其余为 false。不能把同池描述当无限共享或任意 mask 等价，也不引用厂商吞吐。拟标准核调用契约、与 Ch45/47 已有分责的差异。 |
| [KServe v0.14.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0)，正式 RC 对象北京 08-27；包首件北京 09-01，属 W36 | [#3275 diff](https://github.com/kserve/kserve/pull/3275.diff)和[确版 model_server.py L277–293](https://github.com/kserve/kserve/blob/v0.14.0-rc0/python/kserve/kserve/model_server.py#L277-L293)只登记 `model.ready`，传非空列表且无模型就绪才抛错，空列表不是同一分支，存在一个 ready 也不证明全量。拟按同家族正确性变化深入；Ch61 已分端口、进程、模型可接流量，未把 RC 推成生产态。 |
| Ray 2.35.0，北京 08-28 | [正式版本](https://github.com/ray-project/ray/releases/tag/ray-2.35.0)与包同日；已定位 dashboard 资源指标分组和 Ray Train hardware stats，不能将呈现口径当调度变化，Serve 相关需找到不同于小修的实际改变才推进。 |

作者已发送前两件独立核对请求，未收到准入。本周后续可独立继续：SGLang 确定是[基础包 tag](https://github.com/sgl-project/sglang/tree/c5fe11a8e175d48b00b32aafd7412953180314e4)、[post1](https://github.com/sgl-project/sglang/tree/f25f4dfde5af9a81be52c1ba6d99cc2ac5cca179)、[post2](https://github.com/sgl-project/sglang/tree/13ac95b8946ff0bc62527567931bdf647cc43c5e)。[前边差分](https://github.com/sgl-project/sglang/compare/v0.2.14...v0.2.14.post1)定位 #1222 批取消与 #1242 sampler CUDA Graph 回退；[后边差分](https://github.com/sgl-project/sglang/compare/v0.2.14.post1...v0.2.14.post2)有 #1252 Qwen2 MoE 权重加载。尚未把包、tag 或具名 PR 直接定为已审机制，依实际消费入口、已验 Daily 去重再定。
