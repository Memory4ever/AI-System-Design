# W36：确版证据与独立复核交接

## 日级复用

北京时间 09-01～07，09-08 汇编。逐份核实 V3、前一自然日窗口、状态完成和非作者结论通过：[09-02](../../../09/02/README.md#6-复核)、[09-03](../../../09/03/README.md#6-复核)、[09-04](../../../09/04/README.md#6-复核)、[09-05](../../../09/05/README.md#6-复核)、[09-06](../../../09/06/README.md#6-复核)、[09-07](../../../09/07/README.md#6-复核)、[09-08](../../../09/08/README.md#6-复核)。各日 §2/5 的当期目录和具名止点原样继承。

- OpenReview 只复用日报 09-03 MoRe 已查、09-06 COLM New #36 论坛验证停点，09-04/07 未触发；不重访问停止身份。09-05 llama.cpp 只用于核 TinyAgent 引用的 4-bit 分组格式；b3631 是 08-26 版本，不算 W36 新发布或试验确版。
- 表外原处置包括 09-02 ViewCrafter 首次制品和 MiniMind、09-03 RISSOLE 的 BMVC 出版、09-05 Ai2 OLMoE 和 Yi-Coder 同期稿、09-06 Yi-Coder 工件差额和 Interspeech、09-07 LAM/KDD 早稿、09-08 Groq/KAG。都沿同日原判断，不重新领这些工件。OLMoE 09-03 的产品 release 记录不改 [09-04 论文/官博已验候选](../../../09/05/README.md#4-证据与知识整合)，SSI 09-04 融资不作技术候选。KAG 仍需已公开的当期 PPT/视频或可定日同源正文；不再试验证页。

## 窗内发行

恢复 A 精确三项同为北京时间 09-05：[PyTorch 2.4.1](https://github.com/pytorch/pytorch/releases/tag/v2.4.1) `2024-09-04T19:59:29Z`、[vLLM 0.6.0](https://github.com/vllm-project/vllm/releases/tag/v0.6.0) `2024-09-04T23:35:42Z`、[DeepSpeed 0.15.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.1) `2024-09-05T01:30:51Z`。B 本窗正式对象为零；KServe 0.14.0rc0 [正式](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0)为 08-27，北京 09-01 只是本次公共 PyPI 的 RC 分发，不以同名新日期重报。表外 SGLang 0.2.15/0.3.0 是 09-02、09-04 的分发，后者与 [作者官博](https://www.lmsys.org/blog/2024-09-04-sglang-v0-3/)同日；A 的 GitHub Release 名录未列这两个对象，不抹掉包或官博。

## 核心候选反侧

- **PyTorch。** [#133452](https://github.com/pytorch/pytorch/pull/133452.diff)确版 Inductor 把 schema 标记为写入的参数排除在指定 FX stride 的约束重排之外；否则写到为布局物化的临时张量后，后续原引用可能仍是旧值。只针对该条 custom-op 布局约束分支，不说忽略所有布局约束或所有 mutation 都正确。补丁附 CPU 回归源码，未运行。旧 Docker 工件改 pip/miniforge 和静态 ABI 符号修正各自只是发行/兼容边界，不泛化 ABI 保证；MPS/ROCm 修正不推所有算子。
- **vLLM。** 前版 v0.5.5 `llm_engine.py` 未见该 output queue 和 async callback；[v0.6.0 确版 L1490–1610](https://github.com/vllm-project/vllm/blob/v0.6.0/vllm/engine/llm_engine.py#L1490-L1610)把结果排队，异步路径先以已采样 token 推进 engine 状态，后处理在 callback 消费；退回同步时先清积压，结束时也排空。调度复用到多步用尽才再排日程，是另一件事，不假设开启异步就自动多步。[确版配置 L353–383](https://github.com/vllm-project/vllm/blob/v0.6.0/vllm/config.py#L353-L383)有 PP、设备、eager、任务等条件。报告只收合格路径的状态与主机后处理分责，不用 release 的复合吞吐数字。FlashInfer FP8 KV、两个 cache 功能可共开、模型新增不当同一路的 benchmark；不把旧测试配置写成稳定 SLO。
- **DeepSpeed。** [#6485](https://github.com/deepspeedai/DeepSpeed/pull/6485.diff)对照 [v0.15.1 BF16 optimizer L286–314](https://github.com/deepspeedai/DeepSpeed/blob/v0.15.1/deepspeed/runtime/bf16_optimizer.py#L286-L314)：真实 step 前把累积梯度转到匹配 master partition 的 dtype（同 dtype 则直接使用），交给 optimizer，非 FP32 累积下 step 后解除临时 `.grad` 绑定。不把高精度 master、累积 dtype 和 moment 精度混为一项。#5352 是 MiCS/ZeRO 参数组选项同义弃用，兼容旧名且双给仍报错，不创造新组；#6388 是 `zero.Init` 生命周期修复，不能替 #6485 证明优化器质量。安全条目只留发布范围，不取实现。
- **SGLang。** 对三份官方 wheel 校验 SHA：0.2.14.post2 `a6e397aea2a18c9245909d4e56652bf43857cfad670137f67bfe6b36bc032624`、0.2.15 `4290c6ab1c22f75404a5620b9e7cf350fda480c49bf274cfa977420a6f6f8f1c`、0.3.0 `1f7ee60fc5d4bf32371efaf4e16e3f5e868a35c885197ac327778e184758df8d`。窗前 0.2.14.post2 已有 MLA 权重拆分/BF16 BMM 与 compile 分支；本窗 0.2.15 加按 FP8 权重 dtype 选择两处 FlashInfer BMM、在加载后拆分/重排权重，并推进 capture 提交 sample/result 的边界。0.3.0 的 `deepseek_v2.py` 与 0.2.15 逐字相同；比较 `cuda_graph_runner.py` 则 0.3.0 多两个模块 `is_torch_compile` 状态赋值。不以整个 0.3.0 的 author benchmark 证明是这两个变化的收益。[确版 L429–490](https://github.com/sgl-project/sglang/blob/v0.3.0/python/sglang/srt/models/deepseek_v2.py#L429-L490)和[加载 L732–745](https://github.com/sgl-project/sglang/blob/v0.3.0/python/sglang/srt/models/deepseek_v2.py#L732-L745)分开 FP8 BMM 与 KV cache dtype。作者 H100、ShareGPT、模型尺度和 TP 配置受限，示例还禁用 Radix；不推 MLA 机制首发或任意组合支持。

## Books 对照与接收点

- [Ch49 Layout Plan](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#layout-plan-必须跨算子优化并单独验证-cost-model)有 layout 选择与测量，拟补一处 correctness 反例：如果 mutation 要经同一储存被后续别名消费者看见，layout pass 不得悄悄把原写变成仅写临时副本。用该版只对受影响的可写参数放宽布局约束作证；先做独立准入和 PRE，不写书。
- Ch42/Ch50 已区分采样状态推进、反分词和可见输出，vLLM 仅留历史版本例；[Ch41 precision](../../../../../books/part-04-training-system/41-deepspeed.md)已有累积与 master dtype 分责，0.15.1 暂拟仅报告。SGLang 在 Ch19/Ch45 的低秩表示与读写、Ch51 的运行路径已有抽象归属，拟只保确版 FP8 分支和分发反侧，不写“0.3 首创 MLA”。
- 非作者已定点核 PyTorch #133452 的 schema 写入与回归、DeepSpeed #6485 的实际 step 和非 FP32 解除绑定、vLLM engine L1510/L1548/L1579/L1587/L1608 与 config L354–432、SGLang v0.3.0 exact 两处 FP8 分支和 BF16 回退及加载重排。后三项只留报告版本实例、不改书。
- Ch49 的准确 PRE 已通过：只写入 Layout Plan 首段和 Elk 之间，另加一条 Review note（`SF-2024-PYTORCH-133452`）。作者实际重读原全局 plan 与成本段、窄段、Elk 段和 Review note。W17 的 functionalization 明示返回 clone，是不同机制，未动。交非作者 POST；不签整周，未运行历史回归。
