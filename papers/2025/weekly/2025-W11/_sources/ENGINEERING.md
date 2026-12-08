# W11：工程确版证据、反侧与 Books 交接

作者审阅，未安装 wheel、未运行 GPU / 分布式、未独立签收。公开时点见 [START](START.md)；采用的是当窗发布制品/说明，不因既有 PR 已合并就重复称机制首发。

## FlashInfer 0.2.3：两个独立的行为变化

- **#912 抽样接口。** [PR 的 breaking changes](https://github.com/flashinfer-ai/flashinfer/pull/912)、[0.2.2.post1 `sampling.py`](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.2.post1/flashinfer/sampling.py) 与 [0.2.3 `sampling.py`](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.3/flashinfer/sampling.py#L415-L636) 交叉。旧 top-p/top-k/联合路径可以从预制的 uniform tensor 读随机数，返回样本和每行 `success`；旧 serving 调用方可查该 flag 决定排序回退。新版对应 API 接受可选 `torch.Generator`，走内核随机流，返回 token IDs 而非旧二元组。不能照字面概括“库中所有方法只返回 tensor”：chain speculative 在该 tag 明确回 token IDs、接受数、发出数三项。PR 在 03-08 已合并，不把合并日进本窗；当前证据是 03-11 首个当周正式制品的 API 迁移。算法的双 pivot 逐轮收紧是对搜索过程的解释，不证明旧/新随机样本逐位相同、任意 NaN 输入正确、全 C++/TVM 签名兼容或 CUDA Graph 能在所有配置捕获。
- **#869 Hopper prefill。** [精确 patch](https://github.com/flashinfer-ai/flashinfer/pull/869.diff) 的 `hopper/quantization/{mainloop_load,kernel_traits,epilogue}.cuh` 路径有 SM90 TMA 和 head-dim / tile 条件；`attention_updater.cuh` 的输出归一使用 `pv_scale/sum`，默认 `pv_scale=1` 不把普通分支也改成 FP8。per-head 称被采用的量化粒度，不含 block-scale、通用 KV 量化或所有后端。单独核精度与部署有无适用 kernel；#928 正式公告的 CUDA 符号路径是另一兼容修正，不外推任意架构/工具链。不把 kernel 计时与采样迁移组合成端到端收益。
- **Books 判断：** Ch49 的 build/dispatch/metadata 已解释后端形状/精度；`MODEL-SAMPLING` Ch20 的概率规则不等 RNG ownership。建议仅在采样实现/复现相邻处加一处例子：见下文。

## SGLang 0.4.4：FlashInfer MLA 的 NextN 元数据路径

[#4218 真实 diff](https://github.com/sgl-project/sglang/pull/4218.diff) 在 `flashinfer_mla_backend.py` 给 draft-extend 和 target-verify 保留不同 metadata 路径。verify 选择自己的 `BatchMLAPagedAttentionWrapper` 和 CUDA Graph 的预分配 `qo_indptr`、`kv_indptr`、`kv_indices`、`kv_lens`；replay 复用按 batch 选的 wrapper 而仍须更新实际索引。常规 decode 从请求映射造 paged 索引；spec 模式可从 `spec_info` 消费已生成的索引。[#4237 测试更正](https://github.com/sgl-project/sglang/pull/4237.diff) 只把 `test_mla_flashinfer.py` 的 NextN 测试 `--speculative-num-steps` 从 4 改到 3，并不是一份新的广覆盖回归；未运行模型/分布/比特或 chunk 与 prefix 的组合。W08 的 #3643 只解决 prefix cache 与 paged MLA 接合，不重列。#3987 有回退 #4008，后有 #4012 修订，三者不作此候选的性能证据。Ch48 已分开 proposal/verify 和接受提交、Ch51 已分开 cache identity 和物理 layout：本例作为后端实证，不改书。

## Megatron Core 0.11.0：正式制品入口，非 DDP 机制首发

- 从 PyPI 的 [stable JSON](https://pypi.org/pypi/megatron-core/0.11.0/json) 与 [RC JSON](https://pypi.org/pypi/megatron-core/0.11.0rc0/json) 各实际取 CPython 3.11 wheel，按公布 SHA-256 校验，解压仅检查两个 Python 文件，未安装。stable 比对件为 manylinux `aarch64`（03-14 21:15:32.653302Z，`60e6f8ee91db56e4dc2d4ad65a6ccf7e105d6c26631b184eabd970a81aeee92a`）；RC0 为 manylinux `x86_64`（02-20 09:56:04.462532Z，`c06688791c21ec02162b52ca66b2e15706cceab01ad191bd93310662461c42f4`）。正式 package 最早上传比取样 wheel 早约四秒，均在北京时间 03-15。
- stable/RC0/[stable tag](https://github.com/NVIDIA/Megatron-LM/tree/core_v0.11.0/megatron/core/distributed) 在 `distributed_data_parallel.py` 和 `param_and_grad_buffer.py` 逐字节一致，SHA-256 分别为 `dcb32b01d510fb8e524b103848fbd7a1d2cf5920e3b480ac62911ff4f10fb3d4` 和 `b1634dfa5668451c7eeb24602ccc3852c182498d5a68755f1bce28237369be4e`。因此只采用 0.11.0 **正式号和新的可安装入口**，不能称 03-15 才出现归约逻辑；不从两个 Python 文件推出整套二进制、ABI 或硬件行为一致。
- 精确分支：0.10 有 pre-scale 和 `AVG`，不是 0.11 才开始。如果不走 per-token loss、只有一个 distributed optimizer instance，`AVG` 路按实际归约组 G 校验 `scale/|G| = 1/|DP_with_CP|`；多实例走另一断言，对应实例内 reduce-scatter、实例间 all-reduce。`SUM` 分支要靠前乘归一，逐 token loss 不沿用这条断言。`param_and_grad_buffer.py` 确实先对 bucket 数据乘 scale，再选择 `ReduceOp.SUM/AVG`，不能用 expert 维度名自行替换实际 group。新版 changelog 仍记录 dense+MoE 的 PP rank 无专家参数会挂住的限制，且 TP/PP 的 MTP 未交付。Ch40 已规定通信组、DP 语义和样本数不能推混，W08 已提双 generator；此处只报告两个 wheel 的反证，不再要求改同一段。

## MCP 1.4.0/1.4.1：transport 与消息容器分开升级

[#179](https://github.com/modelcontextprotocol/python-sdk/pull/179)、[#282](https://github.com/modelcontextprotocol/python-sdk/pull/282)、[1.4.0→1.4.1](https://github.com/modelcontextprotocol/python-sdk/compare/v1.4.0...v1.4.1.patch)。1.4.0 的实验/可选 WebSocket 客户端协商 `mcp` 子协议、读写两个 memory streams；`MessageFrame` 重构改变 SDK 内部适配接口。1.4.1 回退到 `JSONRPCMessage` / 异常的内部读取模式，在 `src/mcp/client/websocket.py` 仍保留同一客户端传输；不能把内部回退说成 wire 协议翻转、授权变动、已提交业务取消或旧只读回调有新权限。1.3.0 的 callbacks 已在 W08。Ch83 已明确传输、协商和业务授权分层，保 exact SDK adapter 迁移记录，不新增另一份历史版本表。

## NCCL 2.26.2：同设备多 communicator 的顺序合同

采用 [exact release notes 的 key features](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2262/release-notes/rel_2-26-2.html#key-features-and-enhancements) L121–129：`NCCL_LAUNCH_ORDER_IMPLICIT=1` 才用 host program order 约束同 device 的多 communicator 操作；`NCCL_LAUNCH_RACE_FATAL` 是另一机制，默认对同 device 并发 host 提交检测，并非 order 默认开启。`trafficClass` 解决为 communicator 选择流量级别，IB/RoCE 已有业务配置优先，不影响 collective 正确性。仍应在各 rank 维持相容的提交顺序与参与者，局部顺序不做跨 rank 重排修复，也不能由有序推出重叠、活性或吞吐。Graph profiler 支持、PAT、RAS 和 abort 修复是其他事项。Ch36 拥有训练通信合同，建议加一处启动顺序反例（下文）。

## Ai2 OLMo 2 32B：可定位制品与异步写入的总成本

[Ai2 发布正文](https://allenai.org/blog/olmo2-32B) 的 Mid-training、Post-training、Asynchronous checkpointing improvements 与 Artifacts：7B 做三个 50B 重排，13B 和 32B 都走三路 100B（同样数据、不同顺序）加一路 300B 的四 checkpoint 平均。首发的是 [32B base](https://huggingface.co/allenai/OLMo-2-0325-32B)、[SFT](https://huggingface.co/allenai/OLMo-2-0325-32B-SFT)、[DPO](https://huggingface.co/allenai/OLMo-2-0325-32B-DPO)、[Instruct](https://huggingface.co/allenai/OLMo-2-0325-32B-Instruct) 与文章列出的中间 RL 制品，不把方案当首创。1024 进程同时上传对象存储拖慢集群管理网络，作者同时降低频率和限上传速率，作者的约 30% 是该作业整体观察，不能归因给单一变量，也不能和 PyTorch 变更、LL128 或即时 MFU 数字相加；降低频率还改变最后一个持久点和重放区间。主执行者对照原文 L150–151 和 [Ch35](../../../../../books/part-04-training-system/35-checkpoint.md) 的异步保存 L359–386、保存频率 L433–450：通用的争用、持久性和频率取舍已覆盖，作为报告实例，不写 Ch35。

## Books 写前与实写

1. **`MODEL-SAMPLING` Ch20**，[Random seed 与确定性边界](../../../../../books/part-02-model/20-sampling.md#random-seed-与确定性边界)，EOS 段之前。独立窄 PRE 已过；W08 作者交接后已实写。作者读过实际正文以及固定 seed 的原边界与 EOS 后继，限定 diff 无其他 hunk，待独立 POST。不纳 speculative chain 的返回形式，不称 batch-independent/replay 等价，不测速度。
2. **`TRAIN-DISTRIBUTED-TRAINING` Ch36**，[并行策略怎样消费通信原语](../../../../../books/part-04-training-system/36-distributed-training.md#并行策略怎样消费通信原语)，1 GB 例子后、FlowMoE 前。独立窄 PRE 已过；主线确认即时所有权后写入正文一段及 [Review notes](../../../../../books/part-04-training-system/36-distributed-training.md#review-notes) 短注一条。作者回读两处及邻接，限定 diff 保留既有 RankGuard、W04 trainer 改动。仅采本地 launch 默认关闭与独立竞发检测默认开启，不写跨 rank 防护、通信重叠或 QoS 收益，待独立 POST。

Ch35 已有覆盖，不改；Ch40 不与 W08 双 generator 交叉写。未运行 CUDA 或分布式测试。

## 独立写后复核

主协调在磁盘回读新增和前后段：Ch20 的旧/新 `top_{k,p}_sampling_from_probs` 签名区分 uniform 张量与可选 Generator，受影响 API 的结果与重放/随机流/旧失败回退分别验收；chain speculative 的复合返回未被覆写。Ch36 的实际段位于消息规模与多任务重叠案例之间，并核对应 Review note；2.26.2 同设备排序默认关、竞发诊断默认开，跨 rank 参与者与次序仍必须相容，不由 QoS、排序或检测断言重叠。两处静态写后通过，Ch35 保留报告案例，无需实际书稿新增。未运行 GPU 或分布式复现。
