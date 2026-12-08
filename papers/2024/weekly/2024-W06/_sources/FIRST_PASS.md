# 2024-W06 窗口与首批准入

本对话承接 W02 作者交接之后的 W06。只领 `papers/2024/weekly/2024-W06/`，北京来源窗 **2024-02-04～02-10**，UTC `[2024-02-03T16:00:00Z, 2024-02-10T16:00:00Z)`，周日 02-11 汇编。Books 纳入本次 owner 判断，不改共享章节、目录、索引或 Learning State。作者不签 §6，不 stage/commit/push。

## 日报窗口与实际复用

逐份复算路径、标题、窗口、完成状态和 §6 通过，复用现有正文 §2–6 及其具名来源/独立回执。日级全表路线另见 [共享 W06 索引](../../_sources/DAILY_REUSE.md#2024-w06)；不拉回七天来源、不重列已审事件、不修改原公开归属。混元仍暂停，不用 arXiv Catchup。

| Daily（从本日 §6 定位独立回执） | 北京实际来源日 | 可复用的具体边界 |
| --- | --- | --- |
| [02-05](../../../02/05/README.md#6-复核) | 02-04 | 周日实见旧 02-02 榜；Qwen1.5 的交付和 llama.cpp 校准/Vulkan 已分别处置，导入不等统计合并。 |
| [02-06](../../../02/06/README.md#6-复核) | 02-05 | 使用原榜与独立分批证据；TravelPlanner 的具名 OpenReview 恢复条件留本日，不重试验证。 |
| [02-07](../../../02/07/README.md#6-复核) | 02-06 | Ch25/45 已核写后；Uni-RLHF 早稿和 Zyphra 全文日期不由机构/会务载体补齐。 |
| [02-08](../../../02/08/README.md#6-复核) | 02-07 | ZeroPP 和 DistiLLM 分别复用 Ch38/31 已核写后；只保具名 OpenReview 版本缺口。 |
| [02-09](../../../02/09/README.md#6-复核) | 02-08 | Hydragen 与 TP-Aware 已核写后；Hedgehog 精确修订缺口、Gemini 可用性与技报不同事件、llama.cpp 两个已核 PR 均按日处置。 |
| [02-10](../../../02/10/README.md#6-复核) | 02-09 | Ch25 两处状态与偏好目标的实际写后各见本日记录；具名 2023 旧稿比较不扩大到整个会务档。 |
| [02-11](../../../02/11/README.md#6-复核) | 02-10 | 周六仍是旧 CS 榜；Metal 对象池以及 CPU/Vulkan 作用边界已经读补丁，无历史构建或重审。 |

## Ray 2.9.2 首批拟准入

- **双时钟**： [共享 PyPI](../../_sources/PYPI.md#2024-w06) 已核 `2024-02-05T22:50:44.223800Z`（北京 02-06）；[共享 Release 索引](../../_sources/RELEASES_B.md#2024-02) 和[官方 Release](https://github.com/ray-project/ray/releases/tag/ray-2.9.2) 的 `published_at=2024-02-06T01:23:15Z`（亦北京 02-06）。只作同家族版本事件，未重拉全年度包索引。定点查七份 README 与对应 `_sources` 的 `ray-2.9.2`、`streaming_split`、#42601/#42755，未发现同一事件已处置。
- **主张与实读**：官方 notes 在 Ray Data 列 [#42601](https://github.com/ray-project/ray/pull/42601)/[#42755](https://github.com/ray-project/ray/pull/42755) 修订。实际对读 [2.9.1 固定源码 L274–296](https://github.com/ray-project/ray/blob/ray-2.9.1/python/ray/data/_internal/execution/streaming_executor_state.py#L274-L296)、[2.9.2 队列及分片记账](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor_state.py#L109-L196)、[2.9.2 阻塞消费条件](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor_state.py#L307-L330)与 [#42755 差分](https://github.com/ray-project/ray/pull/42755.diff)。旧 `get_output_blocking` 在执行结束后仍等整体输出队列为空；新分支以请求 split 的 `has_next` 判耗尽，并用按分片记账的缓冲队列取其束，允许对该 split 发出结束而不等别人取完。仍以 executor 已结束为条件；空队列或某个 split 暂时无数据并不是提前 EOF。拟 `3+2+2=7` 深入，采 bounded stream end/progress 条件，不复现死锁，不推任意背压公平、跨故障活性、端到端速度或整个 Ray Serve 的正确性。
- **代表限证**：[Serve #42740](https://github.com/ray-project/ray/pull/42740.diff)确有 FastAPI 约束、测试依赖和 Starlette middleware 配置读取形态差异，不能只按“dependency bump”排；只作为同一修订的代理兼容性候选子点，待确版发布实现复核，单独不开家族。发布页的 test-only out-of-disk 和 Hugging Face 项不能单独推出新机制。02-10 的 llama.cpp Metal 对象池已由 [02-11 日报](../../../02/11/README.md#6-复核)具体验收，不再列入。

**校准与下步。** 独立准入确认 Ray 2.9.2 为 `3+2+2=7`，采用先异常、运行结束且仅请求 split 无剩余时才 EOF 的窄命题，不推故障活性或 Serve。作者完成[确版深审、旧条件反侧、Serve 兼容定点与 Ch27 PRE](EVIDENCE.md)。周频机构与工程盘点只复用 [INSTITUTIONS](../../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[RELEASES_A](../../_sources/RELEASES_A.md)、[RELEASES_B](../../_sources/RELEASES_B.md)的实际边界；尚未闭合的日级精确版本缺口按各日 §5 保持隔离，不扩大普通触发。
