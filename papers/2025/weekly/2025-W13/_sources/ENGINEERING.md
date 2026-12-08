# W13 工程原件与作者判断

日期及入口停止点见 [WEEKLY_SOURCES](WEEKLY_SOURCES.md)。本文件是静态原件核验；未安装 wheel，未执行 GPU 核、compatibility suite 或网络测试，不以源码通过替代运行证据。

## vLLM 0.8.2

- Release 固定代码：`25f560a`。[#15250 差分](https://github.com/vllm-project/vllm/pull/15250.diff) 将 V1 主循环的稳定协议挂在 scheduler interface，执行器消费 `SchedulerOutput`；实现与调度策略分开，不是新优先级、外部 ABI 或性能结论。Ch50 §V1 案例已经把统一 token budget 与 worker 执行下沉分开。
- [v0.8.2 FlashAttention 实现](https://github.com/vllm-project/vllm/blob/v0.8.2/vllm/v1/attention/backends/flash_attn.py) 拒绝不支持的量化 KV 路径；[同 tag helper](https://github.com/vllm-project/vllm/blob/v0.8.2/vllm/vllm_flash_attn/fa_utils.py#L51-L54) 条件为 FA3 且 CUDA capability major 9。独立核 KV layout/dtype 与 Q/K/V descale；硬件型号或模型架构单独不是资格。Ch45 的数据／scale 和 Ch50 的可用 KV 身份负责长期约束，具体版本组合是本报事实。
- [#15063](https://github.com/vllm-project/vllm/pull/15063) 的 main 合入时间晚于 Release 页，但 **v0.8.2 固定 tag** 的 [`rejection_sampler.py`](https://github.com/vllm-project/vllm/blob/v0.8.2/vllm/v1/sample/rejection_sampler.py#L250-L284) 实际已有 target logits 的 `apply_top_k_top_p` 后再算概率，本报因此认源码发布有该路径，不用主线时间推定。设备组合、其他 sampling constraint 与加速比均不承诺。

## SGLang 0.4.4.post2 / post3

证据是 PyPI 文件 URL 对应到哈希校验的 `py3-none-any.whl`。post1 `ffe24ccb838116decea912a1362e7cbfada55cdd3e64e667eb8d26a5818140af`；post2 `ab2f84ab9d7308f5aaf52fa420ba0dbe8bb146933617a07563a86e82e704f026`；post3 `29f57321a0a8eab410bf7bd71212d403c01e623f3ed62820a8d16f6305c2c4b6`。两个 post tag 分别对应 `1099f6c`、`19e96e5`，分发时间用 PyPI。

- post1→post2 [固定树比较](https://github.com/sgl-project/sglang/compare/v0.4.4.post1...v0.4.4.post2)：wheel `sglang/srt/disaggregation/prefill.py` 的 `PrefillBootstrapQueue.pop_bootstrapped`、`decode.py` 的 `DecodePreallocQueue.pop_preallocated`、`DecodeTransferQueue.pop_transferred` 拆出两个容量/就绪关：Decode 先分配 request/token 转接与目的 KV 位置，确认接收成功才构造 prebuilt 请求；Prefill bootstrap 成功后才进入其计算等待队列。默认 mode 未启用；排队和保留槽位都花容量，跨宿主成功、重试、GPU 兼容性、普适 SLO 和更晚的公告均不由它证成。Ch55 §交接状态 已区分写好、传到、可消费及取消回收，不再重复介绍。
- post2→post3 [固定树比较](https://github.com/sgl-project/sglang/compare/v0.4.4.post2...v0.4.4.post3)：wheel `lora/lora_manager.py` 把 `lora_ranks`／`scalings` 按权重槽写入 batch metadata。Triton A/B kernel 读取所属槽，B 按槽 scale；FlashInfer 的同 rank／scale 检查和公共 scaling 读数保留。不是所有 backend 都支持混合、同样功能也不等同样资源用量。Ch50 §Dynamic LoRA 与 Ch30 的 inference adapter 形状约束已有部署语义；这个 post 作为具体历史兼容边界，不另给机制所有权。

## FlashInfer 0.2.4

[v0.2.4 tag 的 pod.py](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.4/flashinfer/pod.py) 与 [#858](https://github.com/flashinfer-ai/flashinfer/pull/858)：`PODWithPagedKVCacheWrapper.plan` 接纳 decode 输入口径（分页索引、尾页长等），`run` 接收一侧单 prefill 的 Q/K/V 与另一侧 batched decode 的 Q 和 paged KV cache；保留各自输出与布局，不独裁 request 的次序、跨主机 KV 交接或两个角色启停。AOT wheel 在 [#956](https://github.com/flashinfer-ai/flashinfer/pull/956) 明确暂移除 POD，另有 [#971](https://github.com/flashinfer-ai/flashinfer/pull/971) JIT 修补。区分 Release、分发、实际可用路径；不报性能/兼容性保证。不能用这个 kernel 替代调度层 chunk budget；见 [Ch56 PRE](BOOKS_PRE.md#ch56--infer-scheduling)。

## MCP 规范与 Python SDK

[旧版 Transport](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports#http-with-sse) 需要单独 SSE+POST 两地址；[03-26 Transport](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#streamable-http) 统一到一个 MCP endpoint，POST 请求可得 JSON 或 SSE，客户端须认两种，GET 可开无先行 POST 的 SSE，也可能 405。断连不是取消；取消是协议通知，可选恢复是另一义务，不承诺持久化或副作用去重。另对读 [Lifecycle](https://modelcontextprotocol.io/specification/2025-03-26/basic/lifecycle#version-negotiation) 连通不等协商一致，[Authorization](https://modelcontextprotocol.io/specification/2025-03-26/basic/authorization#protocol-requirements) 是 HTTP 的可选规范能力，不等业务授权。旧 client/server 需分别核支持，不从当前版本倒读。

SDK 1.6.0 的 [#325 精确差分](https://github.com/modelcontextprotocol/python-sdk/pull/325.diff) 将接收的共享路径与必须消费 stream 的 server 分开，client 可设置 handler，不使没有 consumer 的默认路径依赖同一队列。这里的 failure mode 是进展与所有权，非漏洞复现；没有把全缓冲扩大成修复或检测。该实现不证明 Streamable HTTP，后者官方明写首次支持在 [1.8.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.8.0)。见 [Ch83 PRE](BOOKS_PRE.md#ch83--agent-mcp)。

## Transformers 4.50.1–4.50.3

- [#36864 差分](https://github.com/huggingface/transformers/pull/36864.diff)：Gemma 3 pan-and-scan 的原图和可变 crop 数按输入图像归并，`num_crops` 让 image processor 的 patch 展开和文本占位对应；同批不同张数/长宽比，以及慢、快 processor 的组织方式需分别看。它改变样本与衍生图的绑定，不证明视觉编码质量或所有 processors 通用。
- [#37080 差分](https://github.com/huggingface/transformers/pull/37080.diff) 中 generation 输出裁剪，不再用最后迭代的 `cur_len`，而由返回序列的有效 `beam_indices`（未写为 -1）求最长真实生成长度，加上 `decoder_prompt_len` 裁 token 矩阵；beam traces 另裁同一生成长。不同完成时间的样本不会都变成同一真实长度，依然可有 padding。这不是改束搜索排序/概率。原 PR 的模型回归仅作定位，本次未运行。

## DeepSpeed 0.16.5 与 Ray 2.44.1 的不同处置

DeepSpeed [#7045](https://github.com/deepspeedai/DeepSpeed/pull/7045.diff) 只给已存在的识别分支添 DeepSeek V3 RMSNorm、YaRN rotary embedding 类名，不能从新白名单得出训练图或通信不同。另保**编译观测与实际训练状态分账**：[ #7081](https://github.com/deepspeedai/DeepSpeed/pull/7081.diff) 只在非编译时开关 NVTX range；[#6999](https://github.com/deepspeedai/DeepSpeed/pull/6999.diff) 的忽略 logger 要求 Torch ≥2.6 与 opt-in，非默认删除全部日志；[#7062](https://github.com/deepspeedai/DeepSpeed/pull/7062.diff) 把按模块生成的 ZeRO backward wrapper 从热 hook 移到安装时，保重复 forward 所需的 prefetch reference counter；[#7105](https://github.com/deepspeedai/DeepSpeed/pull/7105.diff) 将局部取参集合由 frozenset 改 set。不同修正各自成立，不推任意训练图可全捕获、参数状态变更、性能或日志完整。固定 [v0.16.5 parameter_offload.py](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.5/deepspeed/runtime/zero/parameter_offload.py) 与 [nvtx.py](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.5/deepspeed/utils/nvtx.py) 给出对应定位。

Ray [2.44.1](https://github.com/ray-project/ray/releases/tag/ray-2.44.1) 官方明确是 SDist 发版、相对 2.44.0 无行为变化。因此 DeepSpeed 不是把整版合成一个新训练机制，Ray 则无本窗行为差额可采用。

## Ai2 Paper Finder

[03-26 原文](https://allenai.org/blog/paper-finder) 描述先由多路 dense/query reformulation/引文等产生候选，较昂贵的 judge 针对各分项，batched bandit 决定下一批优先从哪个源抽取，而不是静态配额或索引内部名次继承。Fast mode 还减少 reformulation 与再迭代，是另一个开关。LitSearch 对比更换了候选池，且未公开独立 bandit 消融；所以只采用预算分配的系统设计，不采用 recall、通用快多少或搜索穷尽保证。Ch76 的检索、重排和 reader 预算所有权不被替代；应用分配未有足够证据改变其长期论证。
