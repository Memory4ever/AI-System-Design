# 2024-W08 定点证据与排除

## 窗口和 GitHub 回执

材料窗为 02-18～02-24 BJT，UTC 半开区间 `[2024-02-17T16:00:00Z, 2024-02-24T16:00:00Z)`；02-25 汇编。日级入口为 [DAILY_REUSE W08](../../_sources/DAILY_REUSE.md#2024-w08)。逐份实核 02-19～02-25 的标题、单日窗、完成及 §6 通过；回看相应 §2–4，不重扫日源。

[RELEASES_A 首轮分页](../../_sources/RELEASES_A.md#全年分页覆盖与停止位置)的原命令只打印页计数、最值、Link 和 `jannear`（1 月附近及后续两条）；首轮回执不能重建全年名单。[正常窗口恢复](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)后，协调方经同一官方公开入口实取 9 页，提取 85 个窗内正式 Release 对象。W08 仅下表前三条（Release ID 依序为 `143050145`、`143208965`、`143451988`），与首轮已保存的 `published_at` 完全一致。SGLang 的 v0.1.12（02-11）与 v0.1.13（03-11）夹定本窗正式对象为 0；这不是裸 tag 或其他渠道的零覆盖结论。W08 未为此次更新另发 GitHub REST 请求。

| 事件 | GitHub `published_at` UTC | PyPI 首件 UTC | 北京归属 |
| --- | --- | --- | --- |
| [vLLM v0.3.2](https://github.com/vllm-project/vllm/releases/tag/v0.3.2) | 2024-02-21T19:50:54Z | 2024-02-21T21:13:34.157271Z | 02-22 |
| [PyTorch v2.2.1](https://github.com/pytorch/pytorch/releases/tag/v2.2.1) | 2024-02-22T21:15:00Z | 2024-02-22T19:14:18.188848Z | 02-23 |
| [DeepSpeed v0.13.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.3) | 2024-02-23T22:58:03Z | 2024-02-23T22:59:36.596468Z | 02-24 |
| [Transformers v4.38.0](https://github.com/huggingface/transformers/releases/tag/v4.38.0) | 2024-02-21T13:40:42Z | 2024-02-21T13:39:58.756661Z | 02-21 |
| [Transformers v4.38.1](https://github.com/huggingface/transformers/releases/tag/v4.38.1) | 2024-02-22T00:24:34Z | 2024-02-22T00:24:30.578953Z | 02-22 |
| [Ray 2.9.3](https://github.com/ray-project/ray/releases/tag/ray-2.9.3) | 2024-02-22T19:57:55Z | 2024-02-22T19:42:56.687493Z | 02-23 |

后三条 GitHub 时钟来自 [RELEASES_B 2 月原件索引](../../_sources/RELEASES_B.md#2024-02)，全表 PyPI 时钟来自 [PyPI W08](../../_sources/PYPI.md#2024-w08)。两时钟不合并为一个时间，也不把首包可下载日当作 PR 首公开时间或运行验证。

## 定点筛选

- Gemma 模型首发与实现适配不重计：实读 [02-22 Daily 的同家族记录](../../../02/22/README.md#gemma-首发技术报告) 和 [02-25 的 GGUF 元数据修订](../../../02/25/README.md#llamacpp-5690gemma-gguf)。Transformers 的静态缓存是通用 generation/runtime 差额；v4.38.1 的 eager 路径修正作为限定，不挪作新的 Gemma 模型架构。vLLM 同版的 Gemma 支持及升级依赖只是另一个实现入口。
- vLLM v0.3.2 的 OLMo 注册、请求指标和日志选项不代表新模型机制、调度算法或系统吞吐。v0.3.0 已列实验多 LoRA；v0.3.2 把适配器暴露为服务模型名称，不把这个接口改动当作首次多 LoRA 执行。Transformers v4.38.0 的 AQLM 接入不据注册声明推出准确率、加速或通用低比特资格；HfQuantizer 的装载扩展点保留工程入口，不据它另立量化机制家族。
- Ray 2.9.3 release 另列 placement group 泄漏及 protobuf 兼容，不能并作 Serve 的 ready 信号。DeepSpeed 0.13.3 的定点 BF16 路径不同于 ZeRO-3 广播图追踪修补 [#5113](https://github.com/deepspeedai/DeepSpeed/pull/5113)，也不把 NPU 兼容、CI 和个别模型修补写成新机制。PyTorch 2.2.1 的 Apple Silicon OpenMP packaging 不证明更广编译或模型层机制。
- [FlashInfer v0.0.2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.2) 02-16、v0.0.3 03-08 夹界；KServe v0.12.0-rc1 01-27、正式 v0.12.0 02-26 夹界。均非本窗事件。Megatron Core 0.5.0 的已见 PyPI 02-26 与 GitHub 03-23 分离，均不倒移。只记查看所及的 release/包，不外推全部分支活动。
