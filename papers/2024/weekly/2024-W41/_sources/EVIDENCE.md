# W41 作者确版证据与独立准入申请

## DeepSpeed ZeRO-3 手动状态迁移

[正式 v0.15.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.2)为北京 10-10。[#6011](https://github.com/deepspeedai/DeepSpeed/pull/6011.diff)及 [engine L3689–3724](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/engine.py#L3689-L3724)限定 ZeRO-3、未配置常驻参数 offload，并拒 NVMe；[Stage3](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.2/deepspeed/runtime/zero/stage3.py#L2787-L2928)检查精确 FusedAdam 类。按类别及已搬出集合处理状态；连续梯度缓冲只记录 meta 布局后重建，不等 CPU 保存有效梯度；non-blocking reload 仍有末尾同步。不是常驻工作集调度或 checkpoint，不能推任意 optimizer 已支持或实际回收字节。建议 3+2+2=7 深入；Ch41 是否确需加入“手动阶段切换”与稳态 offload 的对照，先看证据及 PRE，不写共享书。

## Transformers DynamicCache 回退

北京 10-08 [v4.45.2](https://github.com/huggingface/transformers/releases/tag/v4.45.2) [#33861](https://github.com/huggingface/transformers/pull/33861.diff)。[确版构造](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L365-L370)不因传旧 layer-count 参数就预建每层空位置，保弃用入口；[更新/长度](https://github.com/huggingface/transformers/blob/v4.45.2/src/transformers/cache_utils.py#L421-L450)在跳层时才明确产生中间空位，未写层长为 0。不是 StaticCache 的固定地址或更小的所有内存，也不改变 history 逻辑位置。建议同族兼容性重要修订，深入，不重分；Ch45 的逻辑就绪与实际 cache 内容已有覆盖。

## SGLang 混批约束状态

10-11 是 [0.3.3.post1 包](https://pypi.org/project/sglang/0.3.3.post1/)首件，不是正式 GitHub Release。[#1634 原差分](https://github.com/sgl-project/sglang/pull/1634.diff)在当前混批筛完后，`get_model_worker_batch` 的 `has_regex` 为假时只设 `sampling_info.regex_fsms = None`；不同时改写旧 state list、也不重置其它请求 FSM。[确版构造](https://github.com/sgl-project/sglang/blob/v0.3.3.post1/python/sglang/srt/managers/schedule_batch.py#L769-L815)与[后续 vocab mask 消费](https://github.com/sgl-project/sglang/blob/v0.3.3.post1/python/sglang/srt/sampling/sampling_batch_info.py#L118-L139)说明为何当前全无 grammar 时不应继续消费旧 FSM。测试把无 JSON schema 与有 schema 请求交错，只对后者验基本 JSON 和字段，不证明无约束路径文本分布、跨引擎等价或任意 grammar 正确。建议同族正确性重要修订、深入、不重分，不改 Ch51。

[#1635](https://github.com/sgl-project/sglang/pull/1635.diff)在[确版 controller](https://github.com/sgl-project/sglang/blob/v0.3.3.post1/python/sglang/srt/managers/data_parallel_controller.py#L73-L135)恢复由 DP rank 启动 TP group 并轮询发给 worker，不扩成全局实时压力或动态迁移；与 [W23](../../2024-W23/README.md#4-证据与知识整合)的静态 DP 职责同主线，不重复评分。#1607 与 #1579 已定位设备参数、批图像接入，不以版本标题推普遍运行能力。

## 机构与日级去重

[Ministral 8B 官方模型档](https://docs.mistral.ai/models/ministral-8b-24-1)列 10-09 产品日；[Ministraux 官博](https://mistral.ai/news/ministraux/)的 10-16 正文不能反投 10-09 的 8B 技术差额或模型可用路径。[Prime 10-11 开训](https://www.primeintellect.ai/blog/intellect-1)的站内/跨站分责已被 [10-12 Daily](../../../10/12/README.md#4-证据与知识整合)验收；11-29 的运行与交付是后来另一个原件。未运行历史测试，无独立准入签署。
