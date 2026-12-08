# 2024-W18：日级复用与首批证据

北京时间 2024-04-28～2024-05-04；05-05 周日汇编。独立作者只有 W18 路径，其他周按各自窗口逐期开，不重扫任何 Daily、包/机构全年切片或暂停源。

## 日级复用

| 来源窗 | 实际日稿 §2–6 和发现/回执 | 采用与触发边界 |
| --- | --- | --- |
| 04-28 | [04-29](../../../04/29/README.md#6-复核)、[发现](../../../04/_sources/daily-20240429/DISCOVERY.md) | arXiv 周日旧榜；Candle 固定 GGUF 量化路径/拆出的 F16 GEMM 有界对照。定点 TensorRT-LLM #1510、llama.cpp #6955 只是具名现象，不把次日修复并入本日。 |
| 04-29 | [04-30](../../../04/30/README.md#6-复核)、[发现](../../../04/_sources/daily-20240430/DISCOVERY.md) | 603 榜位按主题；Ollama 上下文参数消费、Candle 当日 F16 修复、QAT 原始训练坐标反证与 Ch49 写后复用。NVIDIA Llama 3 教程只用已有 v0.9.0，按实际 TensorRT-LLM 触发记录。 |
| 04-30 | [05-01](../../../05/01/README.md#6-复核)、[发现](../../../05/_sources/daily-20240501/DISCOVERY.md) | 原榜止 #1174，Scaffold-BPE Ch11 写后、KCache Value 链路、Kangaroo 目标提交复用；AWS/分支切片限具名，Kimi 旧技术说明不足不推工具接口。 |
| 05-01 | [05-02](../../../05/02/README.md#6-复核)、[来源证据](../../../05/_sources/daily-20240502/SOURCE_EVIDENCE.md) | 664 个原榜位；多 token 预测及 Ch28、Inria 当期作者原件与 Ch25 POST、CacheGen 修订复用。MLSys Lancet 只核会议出版角色及日期，不重计 arXiv。 |
| 05-02 | [05-03](../../../05/03/README.md#6-复核)、[来源证据](../../../05/_sources/daily-20240503/SOURCE_EVIDENCE.md) | #542；PPO 共享表示/Ch32 已验；Clover 的局部收益与目标验证分开。OpenReview 未触发；复用当天已证工程分支与公开合入时点。 |
| 05-03 | [05-04](../../../05/04/README.md#6-复核)、[来源证据](../../../05/_sources/daily-20240504/SOURCE_EVIDENCE.md) | #710；DiffusionPipe/Ch38 的 PRE/实际 POST 沿独立验收。MLSys 只定点同族；OpenReview 议程标识不触发；LoRA Land 403、NeMo 0.3.0 404 按日报保留。 |
| 05-04 | [05-05](../../../05/05/README.md#6-复核)、[来源证据](../../../05/_sources/daily-20240505/SOURCE_EVIDENCE.md) | 周末两端均展示 05-03 旧榜，登记/OAI 仅为正控的有限证明；Llama Cookbook #483 只补主支采用点，已证 05-02 PR 不再成新机制。无候选、无 Books。 |

各日实际 §2、§5 及获得的原件按上表定点。两份标为未触发的 OpenReview 不是已经访问；已停止身份不尝试恢复。保留 LoRA Land 已知报告事实而不授未见博客的版本、NeMo 只等原 release/制品；不移动原有候选时钟。不取风险研究的操作细节。

## 首批校准与代表排除

- **FlashInfer v0.0.4，独立校准 2+1+1=4，排除。** [B 源正式发行](../../_sources/RELEASES_B.md) 给 release ID `153774607`、`2024-05-02T07:52:09Z`，BJT 05-02。release 正文内 05-01 是另一日期标签，不替代实际发布字段。用 [#179](https://github.com/flashinfer-ai/flashinfer/pull/179.diff)、[#180](https://github.com/flashinfer-ai/flashinfer/pull/180.diff)锁定 [v0.0.4 mma.cuh L21–35](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.4/include/flashinfer/mma.cuh#L21-L35)、[乘法 L143–232](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.4/include/flashinfer/mma.cuh#L143-L232)、[行和 L403–444](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.4/include/flashinfer/mma.cuh#L403-L444)。读取同 tag 源码包中 `include/csrc/tests` 下相关 .cuh/.cu/.h/.py，精确查 `rowsum_f8f8f32` 与 `mma_sync.*f8.*f32` 只得到定义。E5M2 row-sum 的 k16 与同期规格还有静态反侧；不签编译或运行结论。仅取得固定 tag 的合法消费者或当期编译证据才复评分，不以旧 FP8 KV #156 或后来上线的 FP8 线路代替。
- **Ray 2.20.0，独立校准 2+2+2=6，按受影响的状态生命周期深入。** [B 源正式发行](../../_sources/RELEASES_B.md) 为 `2024-05-01T21:58:22Z`，包首件 `2024-05-01T20:47:00.381770Z`，同 BJT 05-02。正式 release 列明 handle 侧采样开关的内存问题；[#44877](https://github.com/ray-project/ray/pull/44877.diff)与[确版 router L267–303](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/router.py#L267-L303)区分写侧回收、读侧 window-average 与当前计数 fallback。[L149–165](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/router.py#L149-L165)仅把已离运行列表且无在途请求的副本移出计数表。PR 的 `test_memory_cleared` 用 0.01 秒测试配置，确认 r3 停止采样后最终清掉、r1 仍有在途所以保留；`test_prune_keys_and_compact_data` 另检旧样本和旧 key。两者是历史回归源码，未运行。调用由[记录任务](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/router.py#L174-L218)推进，不由读者重新访问或控制器计算伸缩量触发。
- **旧 PyTorch/vLLM 正式对象定点排除。** [PyTorch 2.3.0](https://github.com/pytorch/pytorch/releases/tag/v2.3.0) GitHub HTML 标 `2024-04-24T16:12:17Z` → 北京 04-25；PyPI 是 UTC `04-24T15:43:59.579025Z` → 北京 04-24，两者均 W17。FlashInfer 兼容 2.3 不把 PyTorch 发行搬入本周。[vLLM 0.4.1](https://github.com/vllm-project/vllm/releases/tag/v0.4.1) 为 `04-24T02:28:08Z`（W17），[0.4.2](https://github.com/vllm-project/vllm/releases/tag/v0.4.2) 为 `05-05T04:31:08Z`（W19），和包钟分别一致至周归属。此处不排除尚待官方 A 清单的其他对象。
- **日级与其他代表不重报。** TensorRT-LLM 技术文的可核 04-29 仅为部署教程，不重报 v0.9.0。llama.cpp #6955 没有固定入口和采样对照，05-04 Llama Cookbook #483 已由相邻 Daily 分清公开与主支采用。FlashInfer 版本的 PyTorch 2.3 支持/GQA 名单不单立新机制；Ray release 中教程、依赖和普通模型支持不因同包收取。

**首批补证。** NVIDIA [CUDA 12.4.0／PTX ISA 8.4 的 warp-level mma](https://docs.nvidia.com/cuda/archive/12.4.0/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma)分列 BF16/FP16 可用的 k16，及 E4M3/E5M2 与 F32 累加的 k32。源码 E5M2 row-sum 的 k16 不在该版所列语法中；局部规格反侧与没有消费者是两种不同证据，不等编译失败复现。Ray [TimeStampedValue L113–117](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/metrics_utils.py#L113-L117)排除值对比较的影响；[实际清扫 L139–166](https://github.com/ray-project/ray/blob/ray-2.20.0/python/ray/serve/_private/metrics_utils.py#L139-L166)先按最新点严格早于阈值删 key，再以右侧插入点截取严格晚于截止的样本，等号清空后的 key 不担保同一次被删。两条均供非作者校准，不签 W18。

## A 源恢复与本窗处置

复用[正常恢复后的官方清单](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)，不再拉分页。实际 9 页、85 个唯一正式对象，逐条将原 `published_at` 复算成 UTC+8；按北京日期 04-28～05-04 和 `2024-W18` 两种过滤得到同一结果：0 个。PyTorch 2.3.0（ID `152456612`）、DeepSpeed 0.14.2（`152495918`）、vLLM 0.4.1（`152510500`）是窗前具名边界；vLLM 0.4.2（`154286641`，UTC 05-05 04:31:08）是窗后边界，即使与汇编同日也不进入 W18。Megatron 和 SGLang 由 README §2 的邻接对象夹窗，verl 尚未到最早公开 Release。Triton 另有裸 tag／包发布的边界；正式列表为零不解决它，也不覆盖其它发行渠道。

B 的窗内对象仍只有 Ray 2.20.0（`153697103`）与 FlashInfer v0.0.4（`153774607`），独立校准后分别入池和排除。对七份日报及对应附录以版本和 `#44877` 定点去重，未找到这两个正式对象或本次修补的已验收同事件；同一包的分发时钟不另起家族。没有移动旧候选日期，也没有新增日报或重试暂停入口。

## Ray Books PRE 提案

[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling)已覆盖负载输入与动作的时标、HeteroScale 撤销路由到实际释放的生命周期；后者不是按副本保存的指标历史。Ch52 接管 pending/ready/drain 的运行状态，Ch61 判断控制器消费什么负载信号，Ch69 的 trace 留存是证据后端，不是这里的 handle 本地工作集。拟只在 Ch56 的 HeteroScale 段后、`目标权重也属于慢时标控制状态` 前新增一段，待独立 PRE 与写入协调：

> 副本不再接流量，不等于它的指标历史会自动释放。按查询做窗口裁剪对仍活跃的副本简单，但退场后若再无读者，旧记录可能留下。[Ray Serve 2.20.0 的 handle 侧采样修补](https://github.com/ray-project/ray/pull/44877)在写入周期按回看窗回收过期样本和不再刷新的 key；仍有在途请求的副本可以继续采样。用副本反复增减的测试分别核对退场记录、仍有在途请求的记录和清理工作量，不把周期清扫当成硬内存上限，也不据此推断扩缩容策略或指标含义改变。

主协调独立 PRE 已对照确版 `metrics_utils.py` L139–166、`router.py` L274–289 和现有邻段，并授权该单独书稿段及证据注。作者已按上段写入 Ch56 的 HeteroScale 段后、下一标题前，标签为 `SF-2024-RAY-44877`；实际回读前后两段与 Review notes，原 HeteroScale、目标权重及相邻注均保留。当前交主协调做非作者 POST，不自签整周。
