# 2024-W22：来源回执与代表性排除

窗口 2024-05-26～2024-06-01 BJT，七份实际 Daily 窗口、完成和 §6 逐份对应。GitHub 和 PyPI 是两个时钟，不用其中之一断言另一个。时钟均来自原入口，不从 PR 日、tag 目标 commit 或依赖发表日期倒推。

## 可复用时钟

### GitHub B 实见对象

| 北京日期 | 对象 | 官方 published_at UTC | Release ID |
| --- | --- | --- | --- |
| 2024-05-31 / 2024-W22 | Transformers [v4.41.2](https://github.com/huggingface/transformers/releases/tag/v4.41.2) | `2024-05-30T17:59:26Z` | 158220013 |

### PyPI 首件

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-05-28 | [triton 2.3.1](https://pypi.org/pypi/triton/2.3.1/json) | `2024-05-27T21:44:18.740873Z` | 否 |
| 2024-05-31 | [transformers 4.41.2](https://pypi.org/pypi/transformers/4.41.2/json) | `2024-05-30T17:59:20.944587Z` | 否 |
| 2024-06-01 | [vllm 0.4.3](https://pypi.org/pypi/vllm/0.4.3/json) | `2024-06-01T04:29:44.284977Z` | 否 |

[vLLM v0.4.3](https://github.com/vllm-project/vllm/releases/tag/v0.4.3)公开页 `released this` 的 `relative-time=2024-06-01T00:25:13Z`（BJT 06-01），也是[已恢复 A 正式清单](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)内本窗唯一对象（ID 158429210）。[Codestral](https://mistral.ai/news/codestral/)官文署日 05-29，仅分配此次公告/接口事件。

## Transformers 确版与说明反证

- [#31004 官方静态差分](https://github.com/huggingface/transformers/pull/31004.diff)在 `modeling_utils.py` L3393 加 `not local_files_only`。[v4.41.1](https://raw.githubusercontent.com/huggingface/transformers/v4.41.1/src/transformers/modeling_utils.py)与 [v4.41.2](https://raw.githubusercontent.com/huggingface/transformers/v4.41.2/src/transformers/modeling_utils.py) 的实际 L3393、L3415–3436 确认交付这一窄变化，但 `else` 内仍可调用格式诊断；[v4.41.2 hub.py L595/L629](https://github.com/huggingface/transformers/blob/v4.41.2/src/transformers/utils/hub.py#L595-L629)保留 HEAD 路径。
- [#31010 官方差分](https://github.com/huggingface/transformers/pull/31010.diff)在 05-28 合入 main（`2024-05-28T09:56:05Z`，[合入提交](https://github.com/huggingface/transformers/commit/936ab7bae5e040ec58994cb722dd587b9ab26581)），以 `not local_files_only and not is_offline_mode()` 包住自动转换和在线格式诊断，还加 `test_offline` 与 `test_local_files_only`。前者在隔离缓存先验缺件，再用独立下载显式预热后验成功；[v4.41.2 tag 测试文件](https://raw.githubusercontent.com/huggingface/transformers/v4.41.2/tests/test_modeling_utils.py)没有该 `TestOffline`。PR 测试不等于本次执行。
- [4.41.2 官方 wheel](https://files.pythonhosted.org/packages/d9/b7/98f821d70102e2d38483bbb7013a689d2d646daa4495377bc910374ad727/transformers-4.41.2-py3-none-any.whl)逐字节 SHA-256 `05555d20e43f808de1ef211ab64803cdb513170cef70d29a888b589caebefc67` 与 [PyPI JSON](https://pypi.org/pypi/transformers/4.41.2/json)相符；解包未安装，`transformers/modeling_utils.py` L3392 确有 #31010 双 guard，L3420 为自动转换线程名。05-31 的 wheel 实际交付此范围，同名发布 tag 只含窄 guard；不以 notes 替任一工件，也不按 PR/包重复计算。

## 代表性排除

- vLLM 的 cross-attention KV 和 PP 相关组件不等于完整 encoder-decoder 或任意 PP 拓扑可用。
- Triton 首包不能替 GitHub 时钟；05-23 Mistral tool_call_id 是窗前。
- Transformers 不以同名 tag 和 wheel 推定同代码，也不按两个 PR 拆家族；仅保留确实影响本地消费的整组纠错。
