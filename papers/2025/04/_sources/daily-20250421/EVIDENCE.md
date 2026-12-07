# 2025-04-21 Daily：Kimi-VL 生成配置修订

## Kimi-VL 默认生成配置

同一[早稿家族](../../11/README.md#3-候选与判断)，不是两份新模型。官方 HF 提交公开时钟和固定 JSON 可复核。下表 UTC 均为 04-20，换算北京时间仍为 04-20；未将较晚 README、服务端预设或模型权重倒填。

| 资产 | 当日首次配置 | 同日显式开启采样与最终配置 |
| --- | --- | --- |
| Thinking | [`c95c453`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/c95c45308c711a9a7617e1f48b74c68df346c2a2/generation_config.json) `01:27:05Z`，只有 `temperature=0.6` | [`ceb7ae6`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/ceb7ae6cdf199c2274ef37adee5b629f9a652917) `06:28:36Z` 开启；[`16681d8`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/16681d8ac24e505088698e4e34ea494dd6e24400/generation_config.json) `12:30:41Z` 保留 `do_sample=true, temperature=0.6` |
| Instruct | [`b6e11f3`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/b6e11f3a8d61d943e937fbc08551a2fa0c8bee2e/generation_config.json) `01:24:09Z`，只有 `temperature=0.2` | [`0157cd8`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/commit/0157cd86c86ae1151c465f028e6580d99466dba2) `06:31:15Z` 开启；[`b0b86ff`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/commit/b0b86ff5487fc5b15f6882cb45056918187212aa) `06:37:56Z` 调回 0.2；[`7a3c132`](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/7a3c132a7b0f1f1677f5a72f258bd3afded7d357/generation_config.json) `12:28:03Z` 的固定 JSON 保留 `do_sample=true, temperature=0.2` |

双方最终提交的差文件只有 `generation_config.json`；两个最终文件同时显式列出 BOS/PAD/EOS。实取 JSON SHA-256：Thinking `35ad1985a08535077a2c1dbe678ff7c41d84f3e671864a310403a2967c663d85`；Instruct `da26dd1916774784790db2b83336bad62d0917356743478ba6eb0c425c53eac5`。这是资产默认解码行为变化，不是 checkpoint 或 tokenizer 的模型能力修订。本稿没有声称两个资产的默认 EOS 在这一刻必然变化，需要具体 model config、调用方和停止口径另验。

**必要实现及反侧。** [Thinking 窗内早版配置](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/5b6731b3d267b64cef49b7f616294c102601f974/config.json) 标 `transformers_version=4.50.3`；[同 SHA README 调用](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/5b6731b3d267b64cef49b7f616294c102601f974/README.md) 调 `model.generate`，显式约束 `max_new_tokens`，未设 `do_sample/temperature`。固定 [Kimi-VL 模型类](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/16681d8ac24e505088698e4e34ea494dd6e24400/modeling_kimi_vl.py#L2441) 使用 `GenerationMixin`，未重写 `generate`。[Transformers v4.50.3 装载](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/modeling_utils.py#L4482) 取仓内生成配置，缺文件回落到模型配置；[配置默认值与分派](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/generation/configuration_utils.py#L402) 中 `do_sample=False`，普通单束无对比搜索参数时走 greedy。仅有 temperature 不打开 sampling，最终 `true` 才切至采样路径；[调用参数优先](https://github.com/huggingface/transformers/blob/v4.50.3/src/transformers/generation/utils.py#L1555) 可让显式 `do_sample=False` 保持原策略。两种温度不能解释两个模型的评测差；还须冻结 runtime、完整解码/停止配置、提示、长度与随机设置。

**证据停止与 Books。** 这是固定资产和上游静态代码的对照，不运行 remote model code，不测输出，不把默认策略变更当质量、成本或生产性能收益，不推定其他 serving runtime 沿用 HF 默认。具体影响取决于调用接口是否消费此文件；同权重文字差异可能来自取样策略，所以报告保版本事实。[`MODEL-SAMPLING` Ch20](../../../../../books/part-02-model/20-sampling.md#参数组合的顺序很重要) 已要求固定完整 decoding config 并比较不同处理顺序；本次仅报告，无 Books 写入。
