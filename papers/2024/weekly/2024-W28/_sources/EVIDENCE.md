# 2024-W28：来源回执与代表性排除

窗口 2024-07-07～2024-07-13 BJT，七份实际 Daily 窗口、完成和 §6 逐份对应。GitHub 和 PyPI 是两个时钟，不用其中之一断言另一个。时钟均来自原入口，不从 PR 日、tag 目标 commit 或依赖发表日期倒推。

## 可复用时钟

### GitHub B 实见对象

| 北京日期 | 对象 | 官方 published_at UTC | Release ID |
| --- | --- | --- | --- |
| 2024-07-11 / 2024-W28 | Ray [ray-2.32.0](https://github.com/ray-project/ray/releases/tag/ray-2.32.0) | `2024-07-10T16:40:35Z` | 164789427 |
| 2024-07-12 / 2024-W28 | Transformers [v4.42.4](https://github.com/huggingface/transformers/releases/tag/v4.42.4) | `2024-07-11T17:09:38Z` | 165047757 |
| 2024-07-12 / 2024-W28 | FlashInfer [v0.0.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.9) | `2024-07-12T05:54:48Z` | 165130823 |

### PyPI 首件

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-07-09 | [sglang 0.1.19](https://pypi.org/pypi/sglang/0.1.19/json) | `2024-07-09T09:25:39.843641Z` | 否 |
| 2024-07-11 | [ray 2.32.0](https://pypi.org/pypi/ray/2.32.0/json) | `2024-07-10T16:45:11.439524Z` | 否 |
| 2024-07-12 | [transformers 4.42.4](https://pypi.org/pypi/transformers/4.42.4/json) | `2024-07-11T17:09:33.960772Z` | 否 |

## SGLang 0.1.19 确版差分

三枚 PyPI 官方 wheel 只在内存解包静态比对；逐字节 SHA-256 均与发行 JSON 匹配：

| 工件 | SHA-256 |
| --- | --- |
| [0.1.18](https://files.pythonhosted.org/packages/33/ac/c30b2d88f35f2eba3dc317d746b4c82dccca0b0d71c0b586e9e793531d7c/sglang-0.1.18-py3-none-any.whl)（窗前） | `ed819ad04caed4b93554dcc5fcf9e2f0f23f87890b030bd8cca6dd823148dcfc` |
| [0.1.19](https://files.pythonhosted.org/packages/47/3f/eac746dc22f55b12053b955eb980ea04835a39d34b200ad33c6084fad87d/sglang-0.1.19-py3-none-any.whl)（07-09） | `dcb16ce8ad1da0da88f151ada0814e7f5c31a4fbf6c14d6e22e3546bf39e103b` |
| [0.1.20](https://files.pythonhosted.org/packages/49/84/ec722177e850e91d311bffb5f761b7e5d2f26ff1269bb55871cac7a335c6/sglang-0.1.20-py3-none-any.whl)（窗后） | `c2c85b2ee55cd6431c4142e4ff4732d45ab03e077e0c143c2ce52ffb09ef37dd` |

- 0.1.19 `sglang/api.py` L70–73、119–122、153–156 暴露四个可选字段，`sglang/backend/runtime_endpoint.py` L127–130、174–177 有同步/流式传递，仅过滤 `None`；0.1.18 两侧均无这条透传，0.1.20 相同入口仍存。
- 否定「首次支持 logprobs」：0.1.18 的 `srt/managers/io_struct.py` L27–33、54–57 和 `tokenizer_manager.py` L327–345 已支持请求/条件返回；0.1.19 的后者 L329–346 守 `return_logprob` 与正 top-k。无需由轮数或版本名推机制，未执行 wheel 或量化任何开销。
- 0.1.18 `srt/layers/radix_attention.py` L107–125 已有两路 LSE 及合成，0.1.19 L99–119 仍可见，归 [W27 原处](../../2024-W27/README.md#4-证据与知识整合)，不另加家族。0.1.20 的 `model_runner.py` L224–238 新 capture/replay 路径仅作右侧版本区分，不补进 07-09。

## 代表性排除

- OpenDiLoCo 机构说明、同一方法与已验 arXiv 不重列。
- Gemma 2 v4.42.4 只处理该运行路径的奇偶层窗口和缓存协同，不重报 Gemma 2 模型。
- FlashInfer 空 KV 输出边界不意味着空 row 的 LSE 或全链跨后端完全一致；早一版 prefill/append 补丁不搬窗。
