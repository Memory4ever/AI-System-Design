# W05 校准与 Books 交接

下文保留作者的写前判断；正式处置和独立验收见[周报 §6](../README.md#6-复核)。日期依据、源检查范围及日级原始记录见 [DISCOVERY](DISCOVERY.md)。

## 实际候选与代表排除

| 家族 / 当窗事件 | 拟采用的最小命题 | 拟评分与状态 |
| --- | --- | --- |
| [vLLM V1 Alpha / v0.7.0](https://vllm.ai/blog/2025-01-27-v1-alpha-release)，01-27 | 将多阶段请求统一为每轮 token 数分配；EngineCore 分离 CPU 服务路径，TP worker 持久化本地输入只接增量，原 V0 的 colocated worker0 不再是最低 IPC 成本的唯一做法。 | 3 + 3 + 2 = 8，深入证据见下；首批准入通过。 |
| [PyTorch 2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0)，正式发行 01-30 | AOT 编译产物借稳定 C shim 把兼容承诺从任意 LibTorch C++ 实现收窄到实际调用的符号；checkpoint 加载默认保守会改变历史对象 checkpoint 的加载契约。 | 3 + 2 + 2 = 7，深入证据见下；首批准入通过。 |
| [Transformers v4.48.2](https://github.com/huggingface/transformers/releases/tag/v4.48.2)，01-31 | 静态容量、滑窗中真正可读的 key 和 backend 的 mask 坐标不能互换；修复新增的位置信息也必须跨模型 wrapper 保持一致。 | 2 + 2 + 2 = 6，具体正确性反例触发深入；首批准入通过。 |
| [SGLang 0.4.2](https://pypi.org/pypi/sglang/0.4.2/json)，01-27；[post1](https://pypi.org/pypi/sglang/0.4.2.post1/json)，01-31 | 同组 token 一致性只能在共享同一 attention request 的 TP 子组内强制；另将 early hierarchical-cache 保护计数认成同家族后续适配，不认成 HiCache 全路径首发。 | 2 + 2 + 2 = 6，正确性分支深入；待独立。 |
| [FlashInfer v0.2.0.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2)，02-01 | 思考最大 split batch 时，搜索模型必须用与实际任务构造相同的空输入计数；不能由物理上的占位工作逆推出有效 KV 存在。 | 2 + 1 + 2 = 5，真实容量/计数失配，针对性深入；待独立。 |
| [KServe v0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0)，01-28 | 节点的本地模型字节需要持续观察和重建；有了 cluster-level cache 请求或曾成功的下载 Job，不能继续替节点签 ready。 | 2 + 2 + 2 = 6，待独立；另核准入对象是首次面向该预发布供给渠道，非这组代码首次公开。 |
| [llama.cpp #11474 的纠错](https://github.com/ggml-org/llama.cpp/issues/11474#issuecomment-2620680641)，01-29（UTC 04:08:24） | 一项被广泛比较的低比特部署数字混用了 prompt ingestion 和生成速率；必须把容量可装入、单流 TPOT 和 traffic goodput 分开验收。 | 3 + 1 + 2 = 6，纠错触发深入；待独立。 |

代表排除保留：Mistral Small 3（发布可核，未隔离架构或服务归因，见 [DISCOVERY](DISCOVERY.md#首批校准送审)）；Transformers Python 3.9 回补（与具名 mask 纠错分拆）；同日 TinySwallow 权重和设备演示（已有蒸馏机制的具名开放工件，没有新增可迁移质量/资源归因）；NCCL 2.25.1 后补源码 tag（同版本早已分发，不能将兼容矩阵当作大拓扑性能证据）；MLPerf Client 01-29 演示（版本与工作负载未变）。风险研究仅保既有 Daily 的非操作性防御边界，不采攻击复现、对抗、双用生物或暴力细节。

## 证据与 owner 核对

- **vLLM Alpha**：公告 §1、2、4、5 以及 [v0.7.0 Highlights](https://github.com/vllm-project/vllm/releases/tag/v0.7.0#highlights)支持主张；作者 §Performance 的 ShareGPT Llama-3.1-8B / 3.3-70B 与 Qwen2-VL VisionArena 对比是整套 V1 对 V0（V0 未开 multi-step），不是独立实验分离进程、调度、缓存或 kernel 效果。V1 仅 Ampere+ NVIDIA，LoRA、PP、推测、logprobs 等在 Alpha 缺席；调度对象能表达不等 feature 已实现，不报普遍倍数。[`INFER-VLLM` Ch50](../../../../../books/part-05-inference-system/50-vllm.md#v0-到-v1统一的是控制对象不是阶段物理特征)实际已有 V0 合理性、统一 token work、Engine Core/worker state 与增量 persistent batch，且已列 stale/lost diff 和仍需保 V0；拟“已有覆盖”。
- **PyTorch 2.6.0**：[release Blog 的 Beta 段](https://pytorch.org/blog/pytorch2-6/#beta-aotinductor-abi-compatible-mode-code-generation)与 [v2.6.0 固定头文件](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/csrc/inductor/aoti_torch/c/shim.h)的 `model.so -> C shim -> libtorch.so`、不跨接口传异常、opaque handle 与版本化符号，足以支持缩小 ABI 表面，不外推 GPU/CUDA、custom op 或任意跨主版本的兼容。wheel 的 CXX11_ABI / manylinux 是另一层，不靠 shim 遮蔽。 [2.6 Serialization 说明](https://docs.pytorch.org/docs/2.6/notes/serialization.html#torch-load-with-weights-only-true)明确默认仅在调用者不传 `pickle_module` 时改为限定加载；不是 artifact 无害证明。[`TRAIN-CHECKPOINT` Ch35](../../../../../books/part-04-training-system/35-checkpoint.md#安全与-provenance)已说明不可信对象不任意反序列化和首选受约束 tensor/state 格式；该分支“已有覆盖”。编译产物分支的明确 C ABI 老化边界在 Ch49 未找到等价段，逐字建议如下。
- **Transformers 4.48.2**：[精确 PR diff](https://github.com/huggingface/transformers/pull/35681.diff)对 Gemma2/Cohere2 的 causal mask 和 last cache position；FA2 读取 2D 已处理 token mask，裁到当前 KV 对应尾段，其他 backend 用 max cache length 的 4D mask，取按当前位置计算的窗口区间，而非盲取右端。必要的位置信息走显式参数。[#36029](https://github.com/huggingface/transformers/issues/36029)实际报告 PaliGemma2 wrapper 不识该参数，[#36044](https://github.com/huggingface/transformers/pull/36044)窗后合入修复与测试，不混成本窗成果。[`INFER-KV-CACHE` Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)的“物理余量不能自动成为逻辑上下文”已明确 mask 按有效 prefix 和原位置更新；拟作为该原则的版本级反例，判已有覆盖，不授所有组合通过。
- **SGLang 0.4.2**：[小 diff](https://github.com/sgl-project/sglang/pull/3062.diff)把同 token all-reduce 的 group 从全 TP 改为 DP attention 启用时的 attention TP group。协调组必须等于该批同一逻辑 token 的副本域，而非“全 TP 永远共享同请求”；没有更换 reduction 语义或新增完整 DP attention。[post1 patch](https://github.com/sgl-project/sglang/compare/v0.4.2...v0.4.2.post1.patch) #3171 把 protected pages 计入 sanity check，加入默认关闭的 gate；不授完整层级缓存功能和任意负荷吞吐。近邻 [`INFER-SGLANG` Ch51](../../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义)已经区分 cache identity、引用和驻留；DP sampler 修复仅在具体版本有证，逐字建议只写拓扑通用边界，不写版本迁移手册。
- **FlashInfer 0.2.0.post2**：[发布变更](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2#whats-changed)和 [#728 diff](https://github.com/flashinfer-ai/flashinfer/pull/728.diff)只把试算 split 的计数长度下界改为 1；真实序列为 0 时并不允许读取伪造元素。该修复 01-09 合主干、02-01 才随 post2 发布；不借 release 把主干日期改掉。不把正例扩大到 SWA/SM90 自定义或 decode kernel；这些 release 项未给同条件终端成本对照。不含实机或通用速度主张。拟在 [`INFER-SCHEDULING` Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md)的异质行 split/merge 段补明确的预算计数反例，待协调。
- **KServe 0.15.0-rc0**：[#3978](https://github.com/kserve/kserve/pull/3978)明确三步和节点掉盘/故障压力；[#4089](https://github.com/kserve/kserve/pull/4089)与 RC 列表 #4095 指定节点 agent 和缺件重拉。早期 PR 在窗前，证的是本窗 RC 的发布配置。没有 runtime smoke test、完整故障回放或磁盘预算证据；不外推成 Ready 全路径。[`PLATFORM-KSERVE` Ch61 Readiness](../../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活)已有 node artifact cache 是独立 owner、探针与 actual read 分开、恢复要按组件语义；RC 的 reconcile 是工程例。若独立确认“持续 reconcile 得到节点实际可读状态”已由该段和后续 observed 章节承载，则不另加书。
- **llama.cpp 纠错**：见 [#11474 作者回贴](https://github.com/ggml-org/llama.cpp/issues/11474)。同一 2x H100 的低比特 R1 运行中，作者指出原宣传把 prompt processing 读数作 decode；日志分母分别是 220 个 prompt tokens 和 2,538 次生成评估。只采更正的指标身份；batch/concurrency、SLO、受控精度质量协议均未给，不以示例上限作同 GPU 普遍对照。[`INFER-DECODE` Ch44](../../../../../books/part-05-inference-system/44-decode.md)已有端侧依赖 backend/形状、不能用单平均 TPOT 的实测合同；保留为版本测量纠错，拟“已有覆盖”。

## Books 逐字建议（未写入）

**`INFER-TENSORRT-LLM` Ch49**：建议置于[冷启动的执行计划要包含加载和解包](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#冷启动的执行计划要包含加载和解包)与下一节之间，仅作为 AOT 的对比案例：

> 编译产物能被装载，还取决于它调用的二进制接口是否仍然存在。[PyTorch 2.6 的 AOTInductor ABI-compatible mode](https://pytorch.org/blog/pytorch2-6/#beta-aotinductor-abi-compatible-mode-code-generation)把生成模型对 LibTorch 的调用限制到小型 C shim，用不透明句柄和显式错误码避免把 C++ 对象布局或异常跨过边界；已有符号要保持签名，有变化时新增版本化入口。这缩小了可兼容的运行库表面，不代表相同产物在不同 CUDA、设备架构、自定义算子或其他目标平台必然可用。发布时仍要绑定实际消费的运行库和目标设备，并用目标环境的加载与输出回归验收；边界不合时，保留匹配运行库或为新目标重编译。

**`INFER-SGLANG` Ch51**：在 [调度路径讨论](../../../../../books/part-05-inference-system/51-sglang.md)中 TP/DP 组合与 worker 分责处，仅当没有同义论点时加一句：

> 分组拓扑改变后，采样结果的同步域必须与同一请求的复制域相同。[SGLang 0.4.2 的修正](https://github.com/sgl-project/sglang/pull/3062.diff)在启用 DP attention 时使用 attention TP 子组，而不是整个模型 TP group。否则，原本用于消除同一 token 副本分歧的同步可能把不同请求批次放进同一个 collective；验收须分别覆盖普通 TP 和分开的 attention 子组，不由 collective 成功返回推断序列语义仍一致。

**`INFER-SCHEDULING` Ch56**：在异质行 split/软归并的自然段之后、下一种布局分支之前，建议插入：

> 拆分搜索和任务生成必须共用计数规则。[FlashInfer 0.2.0.post2 的修正](https://github.com/flashinfer-ai/flashinfer/pull/728.diff)中，空 KV 行在任务构造仍占一个分块位置；如果搜索把长度零直接算成零块，就会低估实际展开的 batch。搜索计数可以按一个占位块计算，但读地址仍受真实逻辑长度约束。要用含空行和极端长短混批的对照核对估计块数、实际任务数和 workspace，不能把占位规则误作可读的 KV。

最终落点：Erdos 写入 Ch49、Ch51，Carver 写入 Ch56；主执行者独立读回实际正文。其余必须外部材料已按 [具名缺口](DISCOVERY.md#按需入口与具名缺口)隔离。结构校验使用 `python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W05/README.md`，不代替 §6。
