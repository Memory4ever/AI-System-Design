# W40 工程发布与精确差分

[正式日期与邻接列表](./RELEASE_RANGE.json) 独立保存 GitHub release 与各 PyPI 上传。当前核对限定在 W40 分发或正式 release 的技术角色。[原件索引](./ORIGINAL_REQUESTS.json)

| 工件家族 | 原版证据 | 审阅范围 |
| --- | --- | --- |
| vLLM 0.11.0 | 10-03 [GitHub 发布](https://github.com/vllm-project/vllm/releases/tag/v0.11.0)，10-04 [PyPI 分发](https://pypi.org/pypi/vllm/0.11.0/json)。 | Engine V0 的移除组、#25444 FULL_AND_PIECEWISE 图默认模式、CPU KV offload 的 LRU 连接组 #19848/#20075/#21448/#22595/#24251；release 标注 .10.2/.11.0 的 async scheduling 在 preemption 等情况下有输出错误。这里只采用版本正确性、资源与配置限制，未进行运行复现。 |
| TensorRT-LLM 1.2.0rc0 | 09-30 [GitHub](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) 及同日包，实际 releases 的差分基线是 v1.1.0rc5，不是日序前一个 1.0.0 GA。 | #7001 和 #7651 把双模型推测与 overlap 调度接入实际草稿/target 交接，后者判断 overlap/scheduler 角色和验证。#7624 仅生成侧 CP 的异机 KV transfer，#7738 是 AutoTuner profiling cache 的序列化接口，仍需按设备和配置重新验收。#7898/#7712 是 W38 分支的 backport 吸收，不当二次首次。 |
| Transformers 4.57.0 | 10-04 [GitHub](https://github.com/huggingface/transformers/releases/tag/v4.57.0) 与 [PyPI](https://pypi.org/pypi/transformers/4.57.0/json) 同窗。 | `Continuous batching` 节把连续批处理作为稳定接口供 `generate_batch` 和 serve，full/sliding-window 按具体注意力 backend 验收。`Breaking changes` 列 #40495/#40518 移出两个 beam-search 路径。模型适配 #40771/#40807/#40842 与原模型首公开分开，发布清单不构成兼容穷举。 |
| FlashInfer 0.4.0rc4 | 10-03 [工件上传](https://pypi.org/pypi/flashinfer-python/0.4.0rc4/json)，从 [rc3→rc4 实际差分](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc3...v0.4.0rc4.patch) 取 47 个提交中的支持和正确性。 | 第 1 份修 sink attention 测试及回归，#1826 是 Persistent reduce 的 warp 内 data hazard，和 W38 #1661 相邻但不是同一个调用点。#1782 只修 AOT wheel 在无 nvcc 的路径，#1817 修 SM120 FP4 MoE，后续 CUDA/架构内核矩阵各验。 |
| Megatron-LM 25.09-alpha.rc1 | 10-03 [正式 release](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1)，指向 [d339190 精确补丁](https://github.com/NVIDIA/Megatron-LM/commit/d33919011c7010e026d7c260d9d3016852cedcd2)。 | Transformer Engine 2.7.0.dev0 边界下 NVFP4 block 与 2.2.0.dev0 边界下 tensorwise FP8 的 recipe 都读取 `fp8_dot_product_attention`。保传参和分路证据，未认证精度、遍及各种 recipe 或硬件。 |
| megatron-core 0.15.0rc6 | 前窗 09-27 [tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0rc6)，09-29 [PyPI 工件](https://pypi.org/pypi/megatron-core/0.15.0rc6/json)。 | [27 项精确 rc5→rc6](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.15.0rc5...core_v0.15.0rc6.patch) 确有 MLP bias、Hybrid KD 和 collective 等变化；按更早标签处理代码，09-29 只登记可分发工件，不能把 25.09-alpha 标签与 0.15 包用作同一分支排序。 |

其他每周工程来源按实际分页和邻接条目读取，未以单次搜索结果代替窗内版本。NCCL 2.28.3 的比照沿 09-06 CUDA12 文件及原 release note，10-07 GitHub public release 不进本窗。按需入选的研究工件逐项见本报告。

