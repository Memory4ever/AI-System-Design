# 2024-W34：来源回执与代表性排除

窗口 2024-08-18～2024-08-24 BJT，七份实际 Daily 窗口、完成和 §6 逐份对应。GitHub 和 PyPI 是两个时钟，不用其中之一断言另一个。时钟均来自原入口，不从 PR 日、tag 目标 commit 或依赖发表日期倒推。

## 可复用时钟

### GitHub B 实见对象

| 北京日期 | 对象 | 官方 published_at UTC | Release ID |
| --- | --- | --- | --- |
| 2024-08-21 / 2024-W34 | Transformers [v4.44.1](https://github.com/huggingface/transformers/releases/tag/v4.44.1) | `2024-08-20T17:51:51Z` | 171078571 |
| 2024-08-23 / 2024-W34 | Transformers [v4.44.2](https://github.com/huggingface/transformers/releases/tag/v4.44.2) | `2024-08-22T16:56:32Z` | 171519087 |

### PyPI 首件

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-08-21 | [transformers 4.44.1](https://pypi.org/pypi/transformers/4.44.1/json) | `2024-08-20T17:51:45.066993Z` | 否 |
| 2024-08-23 | [transformers 4.44.2](https://pypi.org/pypi/transformers/4.44.2/json) | `2024-08-22T16:56:29.207126Z` | 否 |
| 2024-08-23 | [deepspeed 0.15.0](https://pypi.org/pypi/deepspeed/0.15.0/json) | `2024-08-22T22:48:05.491687Z` | 否 |
| 2024-08-24 | [vllm 0.5.5](https://pypi.org/pypi/vllm/0.5.5/json) | `2024-08-23T19:28:39.295449Z` | 否 |

[DeepSpeed 0.15.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.15.0)的 release HTML `relative-time=2024-08-22T22:46:51Z`；[vLLM 0.5.5](https://github.com/vllm-project/vllm/releases/tag/v0.5.5)为 `2024-08-23T18:37:46Z`；北京时间分别 08-23／08-24。仅具名正证。

## 代表性排除

- 4.44.2 的 #32894 在 Jamba HybridMambaAttentionDynamicCache 补基类初始化，是本版本构造器纠错，不重报 Jamba 模型或整个静态缓存机制。
- vLLM 发布文案归给特定启用条件的采样收益，不转成普遍 TPOT、吞吐或随机一致性。
- Vivaria 官目录写 08-20，链接到仍会更新的产品文档；只有原期固定版本的通用评估接口或日志合同可重开，不引用自主操作任务。

## Mixtral tokenizer 固定行为

- 官方 [08-21 修订 988690d](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/988690dfcb44977ec67e8b7f7fb663087b4808c5) UTC `2024-08-21T08:40:25Z)，直接父版 [0cb34c4](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/0cb34c4e8b821c03614475934f839447d46da342)；不拿 W27 更早旧件冒充父版。
- [父版 tokenizer.json](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/resolve/0cb34c4e8b821c03614475934f839447d46da342/tokenizer.json) SHA-256 `e553af6fff7d7ad76e830608b218c5c0b0822998d5a1a96099a74cd3c1cb1a49`；[新版 tokenizer.json](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/resolve/988690dfcb44977ec67e8b7f7fb663087b4808c5/tokenizer.json) `11c08db21487c885d8c792180f0be237f6a261b89a46f128a6a80a3aa4bd1720`。解析 JSON，model 层仅 `vocab` 变化；两份 `tokenizer_config.json` 均未提供新 chat template，差分为 `add_prefix_space`、`added_tokens_decoder`、`additional_special_tokens`。
- 使用本次临时环境里的 `tokenizers==0.21.4`，以 `Tokenizer.from_str` 直接加载两份 JSON，`encode(..., add_special_tokens=False)`；`hello world` 由 `[7080, 29477, 2294]` 变 `[6312, 28709, 1526]`，`A\tB` 由 `[1098, 780, 29528]` 变 `[330, 12, 28760]`。只支持同输入的 ID 映射差异，没跑 fast wrapper、原生 tokenizer.model、模板或模型。
