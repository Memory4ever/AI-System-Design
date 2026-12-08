# 2024-W14 窗口与首批准入

当前对话承接本周作者，独占 `papers/2024/weekly/2024-W14/`。周日 04-07 汇编；北京来源窗 **2024-03-31～04-06**，UTC `[2024-03-30T16:00:00Z, 2024-04-06T16:00:00Z)`。Books 纳入 owner 判断，但本批不写共享章节、索引或 Learning State。只复用已有 Daily，不使用 Catchup，不重开明确暂停的混元或 OpenReview 具名对象。作者不签 §6，不 stage/commit/push。

## 七份 Daily 的实际复用

逐份核路径、V3 标题、单日窗口、完成与独立 §6 通过，复用其 §2～6 与相应原件；现有材料不重新入周 §3。日级来源范围及触发另见[共享 W14 日窗](../../_sources/DAILY_REUSE.md#2024-w14)和[具名触发索引](../../_sources/DAILY_TRIGGERS.md)。

| Daily §6 | 北京来源自然日 | 个别证据与边界 |
| --- | --- | --- |
| [04-01](../../../04/01/README.md#6-复核) | 03-31 | 周末实际榜边界及 Gecko/ReALM 后一日正对照；Apple 出版目录与 arXiv 公告不混，Moonshot README 补一链接不作机制。 |
| [04-02](../../../04/02/README.md#6-复核) | 04-01 | AttentionStore 本地驻留与搬回成本；ReALM 与 MMStar 的 Ch75/66 已独立写后；Jamba 只收本次技报实验；MLPerf 原轮次 03-27。 |
| [04-03](../../../04/03/README.md#6-复核) | 04-02 | PruMerge v3 区分空间补 token 与旧聚类、保报告点纠正；DeFT OpenReview 定日为 03-05，v0.9.0 TensorRT-LLM PyPI/GitHub 均窗外；暂停对象仍不访问。 |
| [04-04](../../../04/04/README.md#6-复核) | 04-03 | Ch16/27/56 实写已独立回读；Stable Audio 只复用有限厂商披露，不能由时长归因。 |
| [04-05](../../../04/05/README.md#6-复核) | 04-04 | Command R+ 多步工具消息合同已审，不推工具执行、权限或通用成功；同卡不重列。 |
| [04-06](../../../04/06/README.md#6-复核) | 04-05 | 上游触发只定界 llamafile 0.7 为 03-31，在该日日窗外，未将它作为独立机制候选；周窗内需择其真实差额。 |
| [04-07](../../../04/07/README.md#6-复核) | 04-06 | llama.cpp #6495 SSE 流式统计已深入、Ch43/69 已有覆盖；首 SSE 非 Prefill kernel 时间，旧值不混用。 |

## 送独立校准

| 家族 / 实际公开事件 | 作者实读与拟采用边界 | 拟评分 / 最低与增补深度 |
| --- | --- | --- |
| [vLLM v0.4.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.4.0.post1)；GitHub `2024-04-02T20:01:54Z` → 北京 **04-03**；[PyPI](../../_sources/PYPI.md#2024-w14) `04-03T17:18:29.685114Z` → **04-04** | [确版 scheduler L514–535/L630–641](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/vllm/core/scheduler.py#L630-L641)将未来未知 token 的 KV slots 纳入 decode 预约，prefill 返回 0；[v2 block manager L137–179](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/vllm/core/block_manager_v2.py#L137-L179)以预计触块量与 free blocks 比，随后分配；v1 明确拒绝非零，默认 0。预约不是 draft、验收、提交或 speculative decoding 已能运行。兼容纠错同一版本子事件：[确版 build.sh L17–21](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/.github/workflows/scripts/build.sh#L17-L21)及 [#3801](https://github.com/vllm-project/vllm/pull/3801.diff)给发布 wheel 指定 7.0/7.5 等 arch，原 CMake 已列两架构；[#3803](https://github.com/vllm-project/vllm/pull/3803.diff)仅改版本字符串。确版 FlashAttention 在 capability <8 仍回退 XFormers，未检二进制或实跑，不推所有 kernel/精度可用。 | `3+2+2=7` 深入；同时查 `Ch48/50` 的既有 KV 预约/提交与发布制品边界 |
| [Transformers v4.39.3](https://github.com/huggingface/transformers/releases/tag/v4.39.3)；GitHub `2024-04-02T09:36:10Z`、[PyPI](../../_sources/PYPI.md#2024-w14) `09:36:00.871869Z` 均北京 **04-02** | [#29976 差分](https://github.com/huggingface/transformers/pull/29976.diff)和 [v4.39.3 generation/utils.py L2985–2992](https://github.com/huggingface/transformers/blob/v4.39.3/src/transformers/generation/utils.py#L2985-L2992)对读 4.39.2：beam search、beam sample、group/constrained beam 在 `inputs_embeds` 存在时用 embedding 序列长度初始化 `cache_position`，默认仍沿 token IDs，修的是位置不变量而非 beam 目标或新算法，也不是任意模型都放开输入 API。[#29965](https://github.com/huggingface/transformers/pull/29965.diff)则在 Cohere/Gemma/Llama 静态 KV 检查前先安全取得 `self_attn`，允许包装结构没有它时落非静态路径；不推 AWQ 新格式、所有融合模型或安全机制。 | `3+1+2=6`，纠错定点深入；后查 `Ch42/45` 位置状态与 `Ch49` wrapper 兼容，不另计家族 |
| [NCCL 2.21.5](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-21-5.html) **仅按 04-03 分发事件**，CUDA 12 / 11 PyPI `15:32:57.427233Z` / `15:33:12.879896Z`，见[时间账](../../_sources/PYPI.md#2024-w14)；不称 GitHub 04-03 或技术首发 | 厂商 Notes 独立列一 GPU/节点的 IB SHARP 用户缓冲注册和另一项 multi-node NVLink 工作。[确版 init.cc L1192–1206](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/init.cc#L1192-L1206) 任节点多 rank 即禁 CollNet 注册；[enqueue.cc L683–711](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L711)限定 CollNetDirect/Chain、排除特定 reduction 包装、双侧登记成功才取注册类型，本地登记和持久 plan 的 graph 登记不同；[前版同结构](https://github.com/NVIDIA/nccl/blob/v2.20.3-1/src/enqueue.cc#L627-L685)已有 CollNet Direct 节点内 P2P/IPC，并非已有这条跨节点注册分支。不给 NVLS、任意拓扑、无拷贝或净加速承诺。 | `2+2+2=6` 标准，额外读门槛和失败分支；查 `TRAIN-DISTRIBUTED-TRAINING` Ch36 SHARP/CollNet owner |
| [llamafile 0.7](https://github.com/Mozilla-Ocho/llamafile/releases/tag/0.7) Release `2024-03-31T04:21:51Z` → 北京 **03-31**；与 [04-06 Daily](../../../04/06/README.md#2-来源覆盖)一致，不拿 04-25 回顾代本版 | [确版 `sgemm.cpp` L68–125](https://github.com/Mozilla-Ocho/llamafile/blob/0.7/llamafile/sgemm.cpp#L68-L125)对 CPU 矩阵乘用 ISA 能力、dtype 组合、K 对齐与部分 NEON 的 `n>1` 门控制；不满足可返回 false，[实际调用者 `ggml.c` L11225–11245/L11275–11312](https://github.com/Mozilla-Ocho/llamafile/blob/0.7/llama.cpp/ggml.c#L11225-L11312)尝试输入/转换后的实现，代码分别转 `UseGgmlGemm1/2`，最终仍有原 dot-product 路径，不是全量替换。它解的是 prompt 矩阵乘路径资格，不把某 ISA 的 prefill 数字迁到单 token decode 或整机；[tinyBLAS L87–95](https://github.com/Mozilla-Ocho/llamafile/blob/0.7/llamafile/tinyblas.cu#L87-L95)的 GPU 补偿累加是不同实现/数值子点，不用作者措辞推 cuBLAS 位级相等。不读公告附带安全问题实现。 | `2+1+2=5` 标准；按具体前版和工作量作反侧，`Ch43/49` 只留真正 runtime/编译 owner |

候选只是 W14 可见首批，不将同期版本条数当候选额，也不把作者静态读件代独立校准、运行测试或最终 Books 判断。

## 可并行的确版反侧

- vLLM post1 [确版 `arg_utils.py` L202–212](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/vllm/engine/arg_utils.py#L202-L212)称 lookahead 是给正确性测试的实验 config；v2 allocator 也非默认。没有 lookahead 就保旧逐步扩配；有 lookahead 时预算包含可能不执行的位置。只证明这个调度前置条件。发布清单的 [#3768](https://github.com/vllm-project/vllm/pull/3768.diff)另把 TTFT 样本从“有 content 键”收窄到“content 非空/真值”的 delta，不改请求执行。和 [llama.cpp #6495](../../../04/07/README.md#4-证据与知识整合)的“首 SSE”并列可解释指标边界，不混接数值或另立版本家族。
- NCCL 2.20.3 的 [确版 connect.cc L382–395](https://github.com/NVIDIA/nccl/blob/v2.20.3-1/src/graph/connect.cc#L382-L395)证 `crossNic` 且节点数/通道数都为偶数时，交换奇数节点的相邻通道 ring 端点及邻居；不等于多任意 NIC 的动态流量优化。历史 [2.20.3 独立档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2203/release-notes/rel_2-20-3.html)已有该说明，顶栏标 02-12 文档更新；不把该日当确切 Release，但也不由 04-03 二进制分发重报技术首发。后续只用作同族拓扑边界或老机制履历，不占 2.21.5 注册事件分数。

## 实际 Books 对照（待校准，不写书）

- **vLLM：** `INFER-SPECULATIVE-DECODING` [Ch48 容量规划](../../../../../books/part-05-inference-system/48-speculative-decoding.md#memory-limited-speculation-要联合规划树与驻留状态)正文把分配/裁剪权给调度，验证权留 target；后段明确写了候选可写预留 blocks，拒绝尾部回滚。`INFER-VLLM` [Ch50 异步](../../../../../books/part-05-inference-system/50-vllm.md#异步执行提前准备不提前提交)又把准备与推进已提交状态拆开。拟「已有覆盖」：本版的 prefill=0、v2-only、默认 0、发布架构脚本与 benchmark 口径以确版历史实例留报告，不为现有约束另立并行机制。
- **Transformers：** `INFER-KV-CACHE` [Ch45 每次读取前的状态不变量](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#每次读取前必须满足的状态不变量)已要求 request position / cached length 以及 dtype/layout/kernel、RoPE/position 配套。拟「已有覆盖」：beam 纠错是先确认真实序列长度而非空 token view；AWQ wrapper 的 guard 不改变原理、量化配置或位置原则，兼容回归只用确版来说明，不写新量化 owner。
- **NCCL：** `TRAIN-DISTRIBUTED-TRAINING` [Ch36 SHARP 与 CollNet](../../../../../books/part-04-training-system/36-distributed-training.md#当网络开始执行-reductionsharp-与-collnet)确有 fabric/算法/插件、CollNetChain/Direct、进程组语义与 fallback。尚未找到这处实际正文有“算法可选≠本次双侧用户 buffer 取得注册路径”，同章 GIN 多段内存注册也不是 CollNet。若保留为长期差额，拟在现有 Chain/Direct 段后、operation/algorithm 段前加一个窄例；先核局部/graph 注册失败确版路径，不宣称全局高速或另造 transport owner。无授权不写。
- **llamafile：** `INFER-TENSORRT-LLM` [Ch49 GEMM 分派与支持维度](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#cublas-不是一个固定-gemm-kernel)已解释 shape/layout/dtype/版本与 compute capability 决定可用实现，不把 API 当固定 kernel；`INFER-PREFILL` [Ch43 TTFT](../../../../../books/part-05-inference-system/43-prefill.md#ttft-不等于-prefill-kernel-time)已区分 kernel、排队、采样和交付。拟「仅报告」：作为 CPU ISA、K 对齐和 GGML 回退的早期实现实例，不把此 release 的 SIMD 包装或作者倍数升级为不同长期设计规则。

## 代表排除与下一步

- [vLLM 0.4.0](https://github.com/vllm-project/vllm/releases/tag/v0.4.0) `2024-03-30T01:54:27Z` 是北京 03-30 Release；PyPI 首件 `03-31T03:46:25.590476Z` 是本窗另一个分发事实，不凭该时钟重报自动 prefix caching 首次官发。使用基础版作 post1 对照，不代领上一周。
- MLPerf Inference v4.0 旧轮次由 [04-02 §2](../../../04/02/README.md#2-来源覆盖)定在 03-27；Jamba 新消融、ReALM 和 Command R+ 已在本周 Daily 处理，不重打分。TensorRT-LLM v0.9.0 的 04-11 PyPI 与 04-16 GitHub 均不落窗，底层 TensorRT EA 不是同一版本。llama.cpp #6495 也不作为未处理候选。
- Triton 2.3.0 有 04-05 的[确版 PyPI 工件和新增 cp312 ABI](https://pypi.org/project/triton/2.3.0/)，[2.2.0 对照](https://pypi.org/project/triton/2.2.0/)未列 cp312。官方 [RELEASE.md](https://github.com/triton-lang/triton/blob/main/RELEASE.md)写的是 PyPI 日，不是旧 GitHub Release；`v2.3.0` 静态路径 404，公开 `release/2.3.x` 是系列分支，不能替 2.3.0 发布工件。ABI 可用性本身目前不改变 lowering、性能或支持矩阵；后续只在取得能绑定 2.3.0 工件的具体实现差额时入审，不写作无事件。
- NCCL 2.20.3 的可证本周事实是 CUDA 12 PyPI 04-03 分发；[厂商旧档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-20-3.html)确有单本地 NIC 下 alternating rings 与网络 send/recv 注册，不将这些机制写成 04-03 首发，也不与 2.21.5 的 CollNet 注册合并为一个机制。是否需要作为本窗实质分发事件另审，待比更早厂商档／制品及 owner；旧 Release API 不重试受限入口。
- [GitHub A](../../_sources/RELEASES_A.md#限流与恢复)是共享来源缺口，留分页原件、具名切片和原 API 恢复条件；不以包空窗判相应正式发布无。其余先从[机构真实账](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release B 二季度起点](../../_sources/RELEASES_B.md#2024-04)与本窗原 Daily 的 §5 归并，继续定点查确版反侧和 Books owner；未校准的本表四项不写为最终审阅通过。
