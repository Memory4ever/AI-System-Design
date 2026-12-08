# 2024-W19：作者起点与正式发布初筛

2026-12-08T13:45:56+08:00 接手本周作者目录，源窗北京时间 2024-05-05～05-11，05-12 周日汇编。Books 纳入本次；无独立 PRE 与共享章写入协调前不写。作者不签 §6。A 的正式对象在同入口恢复，补核见下；不拿包、tag 或合入时间替代。

## 七日复用

核实际路径、标题、窗口、状态完成和 §6 通过：[05-06](../../../05/06/README.md)对应来源 05-05，依次为 [05-07](../../../05/07/README.md)、[05-08](../../../05/08/README.md)、[05-09](../../../05/09/README.md)、[05-10](../../../05/10/README.md)、[05-11](../../../05/11/README.md)、[05-12](../../../05/12/README.md)对应到 05-11。复用 [公共逐日投影](../../_sources/DAILY_REUSE.md#2024-w19) 与各日证据。仅按下列版本、项目名和 PR 定点找同一发布事件：05-12 日报中的千帆导入兼容 `Transformers 4.40.2` 是服务端消费者事件，不等于 Transformers 确版代码审阅。其余初步命中为其他论文/同名项目，不复报或据此宣称零。

按需仅续已知边界：05-07、05-11 日报的 ICLR/ExeDec/具名论文与 2024 MLSys/Vidur 实际对照；会议日期不代 PDF 最早可读日，暂停身份和验证页不重试。混元按既有暂停；不重抓每日源，不用 Catchup。

## B 源与包时钟

共同依据：[官方 Release B 原时钟](../../_sources/RELEASES_B.md#2024-05)、[PyPI 首件](../../_sources/PYPI.md#2024-w19)、[机构索引](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)。此处为候选校准，不是覆盖闭环。

| 处置 | 事件与时钟 | 实读入口、判断与关键边界 |
| --- | --- | --- |
| 拟入，2+2+2=6，标准 | [KServe 0.13.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.13.0-rc0)，`2024-05-07T10:11:58Z`；首包 `10:12:23.706044Z`，同 BJT 05-07。 | [#3558.diff](https://github.com/kserve/kserve/pull/3558.diff) 使 HF server 的配置/权重用 `model_revision`、tokenizer loader 单独用 `tokenizer_revision`，测试将二者指向同一 commit，不证明任意交叉组合可用或已原子校验。[#3475.diff](https://github.com/kserve/kserve/pull/3475.diff) 的 v1 predict 将 `AsyncIterator` 用 `StreamingResponse` 返回；是服务出参分支，不默认 SSE、不证明取消/背压或任意 runtime 同步演进。两条同 RC；不偷借后续 RC1/stable 端点、超时或兼容性。Books 定点对照 `PLATFORM-KSERVE` 的制品身份与运行契约。 |
| 拟入，3+2+2=7，深入 | [Ray 2.21.0](https://github.com/ray-project/ray/releases/tag/ray-2.21.0)，`2024-05-08T20:34:48Z`；首包 `20:29:44.911705Z`，同 BJT 05-09。 | [#45118.diff](https://github.com/ray-project/ray/pull/45118.diff) 区分恢复 deployment 目标与恢复存活 replica；`recover_target_state_from_checkpoint` 给 autoscaling register 传已恢复 `target_num_replicas`，不是让它从 actor 数猜。回归用固定 2 副本和 autoscaling `min=max=2`，不验证动态负载下收敛、所有 actor 有效或无中断。随后只核 `INFER-SCHEDULING`/平台 controller 现有 owner 和 #45063/#45006 相关运行边界，不把控制循环可调写成 autoscale 已恢复。 |
| 拟入，2+1+2=5，标准；正确性分支定点读 | [Transformers 4.40.2](https://github.com/huggingface/transformers/releases/tag/v4.40.2)，`2024-05-06T16:09:45Z`；首包 `16:07:56.121833Z`，同 BJT 05-07。 | [#30259.diff](https://github.com/huggingface/transformers/pull/30259.diff) 有 FX tracing 的 tensor constructor 包装/恢复和 Llama、Cohere、Gemma、Olmo 的有限 causal/padding mask 路径；[#30610.diff](https://github.com/huggingface/transformers/pull/30610.diff) 把相应修复带到 DBRX。不是新 attention 机制，也不据“Neuron fix”外推所有算子、导出格式或硬件已经兼容。05-11 的千帆导入只作已审下游旁证，不另计。只核确版分支和已有静态图约束。 |

代表排除：RC 名称/依赖变化、CI、单个 API 示例不能替代码增量；Ray 测试的 2 副本不作为服务容量。KServe 同页安全补丁标题不展开，不从 Patch 声明建立通用防护或攻击证据。完整逐源止点、证据和 Books 比较仍待作者收束；首批先交独立准入校准。

## A 恢复后新候选：vLLM v0.4.2

同入口 [恢复收据](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) 从 9 页、85 个年度窗内对象取得 W19 唯一命中 [v0.4.2](https://github.com/vllm-project/vllm/releases/tag/v0.4.2)：`2024-05-05T04:31:08Z`，ID `154286641`；[PyPI](https://pypi.org/pypi/vllm/0.4.2/json) 首件 `2024-05-05T07:14:31.077582Z`，两钟都为 BJT 05-05。同名包不新计家族；七份已验 Daily 只按发布、项目名和具名功能定点查，未找到同一 v0.4.2 发布已被独立处理。

**2+2+2=6，标准，独立准入通过。** 采用以下新交付和反侧，不把所有 release 项目升格：

- [#4353](https://github.com/vllm-project/vllm/pull/4353.diff) 新接 FlashInfer 作为可选 attention backend，但确版 [forward](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/attention/backends/flashinfer.py#L164-L219) 让 paged decode 走 FlashInfer wrapper，普通 prefill 仍调 FlashAttention；prefix caching 明确未实现，prefill/decode 同批会拒绝，[初始化](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/attention/backends/flashinfer.py#L144-L162) 明确拒绝 sliding window。实读可选实现不等模型兼容名单或性能测试，也不重报 FlashInfer 自己的内核发布。
- [#3524](https://github.com/vllm-project/vllm/pull/3524.diff) 新增可选 `fully_sharded_loras`。确版 [列并行路径](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/lora/fully_sharded_layers.py#L53-L71) 汇集低秩中间量再算本地输出，[行并行路径](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/lora/fully_sharded_layers.py#L230-L245) 仍有 all-reduce 和下游归约约束。不称不通信、所有 adapter 均支持或已有吞吐改善；不重列 S-LoRA 的论文机制。
- **反侧：** [v0.4.1 CLI](https://github.com/vllm-project/vllm/blob/v0.4.1/vllm/engine/arg_utils.py#L415-L420) 已有 opt-in chunked prefill；[v0.4.2 调度实现](https://github.com/vllm-project/vllm/blob/v0.4.2/vllm/core/scheduler.py#L805-L854) 与 [#4580 正式邀请测试](https://github.com/vllm-project/vllm/pull/4580.diff) 只能说明该版实验路径和预算顺序，不能宣称初创、默认启用、与本版 FlashInfer 后端可组合或 ITL/TTFT 普遍受益。本轮不把 ngram/logprobs、其它量化支持和依赖升级当作额外材料家族。

### 独立准入

主协调者非作者实读 v0.4.2 FlashInfer 拒绝分支与 worker wrapper，以及 LoRA sharded L54–71、L230–245，通过 2+2+2=6 标准。同一正式发布下两个子差额，不多计家族；保 FlashAttention 普通 prefill 与 FlashInfer paged decode 的反侧、不支持 sliding window/混批/prefix caching，及 LoRA 列 gather／行 reduce、其输出片段仍须下游归约。Books 同意仅报告：[Ch50](../../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么)已有引擎职责，版本路径不足以作一般规则。这不是周级终验。
