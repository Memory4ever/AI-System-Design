# 2024-W25 首批准入与停点

作者侧记录，不是独立校准或来源终态。北京时间 2024-06-16～06-22，06-23 汇编。直接核对 [06-17～06-23 七份 Daily](../../_sources/DAILY_REUSE.md#2024-w25) 的路径、标题、前一日 00:00–23:59 窗口、完成状态和 §6 通过，7/7；只按下述具名材料定位，未重抓日源。

## 送首批独立校准

| 材料、实际事件 | 初筛 | 原件中的边界和 Books 判定 |
| --- | --- | --- |
| FlashInfer [0.0.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.5)，06-20 `08:42:08Z`；同周 [0.0.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.6)，原始 `06-21T18:47:29Z` → BJT 06-22 | 2+2+2=6，标准，一族 | [#286](https://github.com/flashinfer-ai/flashinfer/pull/286.diff) 使 single/paged decode 有独立的 `DTypeQ`、`DTypeKV`，K/V 仍共用后一类、共享内存也按 KV dtype 配；不外推任意组合，不用它改写 W10 同输入 dtype 的 FP8 路。另查 [#310](https://github.com/flashinfer-ai/flashinfer/pull/310.diff) 的 prefill/append handler，以 query tile 与 KV chunk 联合估算 grid，在确版的 split 分支才配临时状态；不是把 prompt 切成多轮调度或宣布 split 一定更快。0.0.6 另见下方未启用的反例。split 合并语义已有 [INFER-PAGED-ATTENTION · Ch47](../../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子)；dtype 仅报告具名装配范围，不写。 |
| [NCCL 2.22.3 厂商档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-22-3.html)，[cu12 首件](https://pypi.org/pypi/nvidia-nccl-cu12/2.22.3/json) BJT 06-19 | 2+2+2=6，标准候选；日期是发行包，不是 GitHub 正式发布 | 确版发布注记列出延迟建立 collective 连接、init profiling 和 cost API；延迟建立说明 init 与首次实际命中的连接成本应分开计、未用算法避免不必要驻留，不证明任意拓扑节省或首 collective 延迟下降。注记另列支持把指定销毁/终止 API 放进 group，不与 lazy setup 合并成一项能力。定位 [TRAIN-DISTRIBUTED-TRAINING · Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#先分清五个通信层次)，拟报告：尚无确版运行对照，不把推导写成测量或通用 ABI。GitHub 老 Release `published_at` 另挂起。 |
| [Ray 2.30.0](https://github.com/ray-project/ray/releases/tag/ray-2.30.0)，`06-20T23:08:13Z` → BJT 06-21；[PyPI](https://pypi.org/pypi/ray/2.30.0/json) `06-20T22:56:54.598914Z`，同日 | 2+2+2=6，标准候选 | [#45761](https://github.com/ray-project/ray/pull/45761.diff) 不是单纯日志命名：proxy 自建内部 ID，请求上下文另保对外 ID；ASGI 接收队列通常以内部 ID 登记、读取、清理。只采用对外相关标识与内部状态键解耦；不称端到端 exactly-once、业务幂等或全 runtime 隔离，也不扩展到请求复现。报告保留，后续按 [PLATFORM-LOGGING · Ch68](../../../../../books/part-06-ai-infrastructure/68-logging.md) 比对已有跨层关联与实际资源生命周期的边界，不写。 |

## 暂不入选与恢复

- FlashInfer [0.0.6 原页](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.6) 正文仅列 #322 的小 query 1×4 warp layout，明确划掉并注体积过大未启用；没有可作为当窗既交付机制的证据，不单列候选。上表早停已由这次原页定点补核关闭。现阶段只保 0.0.5 的两条具名机制；Ray 的控制面观察不与请求队列 ID 混作恢复、取消或性能证据。
- NCCL [固定 src/init.cc L1153–1179](https://github.com/NVIDIA/nccl/blob/v2.22.3-1/src/init.cc#L1153-L1179) 实见 `cuMemSupport && ncclParamRuntimeConnect()`；符合时仍做通道/NVLS 等必要准备，不符合走 eager Ring/Tree 连接。[enqueue.cc L503–514](https://github.com/NVIDIA/nccl/blob/v2.22.3-1/src/enqueue.cc#L503-L514) 在已选算法尚无初始化标记时才要求连接。补足厂商条目边界，不代表所有连接都懒建，不从 tag 文件推发现/发布时钟。
- [恢复后的唯一 A 对象](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) DeepSpeed 0.14.4 在 `2024-06-21T17:33:01Z`（BJT 06-22，ID 161715802），[PyPI](../../_sources/PYPI.md#2024-w25) 同日另一钟。[#5664](https://github.com/deepspeedai/DeepSpeed/pull/5664.diff) 的 sequence all-to-all 回排轴已定点实读，新增为作者拟入项，见 [正文 §4](../README.md#4-证据与知识整合)。NCCL 的 `v2.22.3-1` 在 API 恢复后定点 404，等同版同期时钟，不重试此查询。机构资料限 [2024 官方目录](../../_sources/INSTITUTIONS.md)；按需只继承 [06-19 Daily 的 llama.cpp 触发](../../../06/19/README.md#2-来源覆盖)，不扩扫。首批与范围仍待独立校准。
