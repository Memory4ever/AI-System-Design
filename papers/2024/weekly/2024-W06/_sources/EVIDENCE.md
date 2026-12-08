# W06 作者确版审阅与 Books PRE

## Ray Data 2.9.2 分片 EOF

**日期与去重。** [官方 Release tag](https://github.com/ray-project/ray/releases/tag/ray-2.9.2) 与[共享官方 API 回执](../../_sources/RELEASES_B.md#2024-02)的公开时刻为 `2024-02-06T01:23:15Z`（北京 02-06 09:23:15），[PyPI 首件](../../_sources/PYPI.md#2024-w06)为 `2024-02-05T22:50:44.223800Z`（北京 02-06 06:50:44）。两种时钟分别保留，合计一个版本家族。七份已验收 Daily 及原笔记未见同版或 `streaming_split`、#42601/#42755 已处理，见[首批准入](FIRST_PASS.md#ray-292-首批拟准入)。`3+2+2=7`：终止谓词改变；影响共享输出的独立消费者；分片结束与全局排空的区别可迁移。主线已独立校准准入，不代最终审阅。

| 已实读原件 | 支持的机制 | 直接反侧 |
| --- | --- | --- |
| [2.9.1 `get_output_blocking` L274–296](https://github.com/ray-project/ray/blob/ray-2.9.1/python/ray/data/_internal/execution/streaming_executor_state.py#L274-L296) | 先转抛异常；旧正常结束条件是 `_finished and len(self.outqueue) == 0`，带 split 的消费却只取本 split 的 `RefBundle` | 生产结束、A 已读尽、B 尚有缓冲时，A 无可读项却不满足旧 EOF；全队列为空仍是无 split 读取的合适边界 |
| [2.9.2 `OpBufferQueue` L109–196](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor_state.py#L109-L196) 与 [#42755 原差分](https://github.com/ray-project/ray/pull/42755.diff) | 仍是一个共享 deque；append/pop 分别增加/减少字节、块数与有 split ID 的束数量；按 split 的 `has_next` 在 lock 下查计数；无 split 查队列长度 | 有分片计数不等于改为独立队列、索引化 pop 或消除线性扫描，也不是独立限额或所有减压条件 |
| [2.9.2 `get_output_blocking` L307–326](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor_state.py#L307-L326)、[执行器 L139–151](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor.py#L139-L151) / [L210–219](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor.py#L210-L219) | 先报已有异常，后判 `_finished and not outqueue.has_next(output_split_idx)`；否则 Pop 指定 split，未取到则继续等待。消费者传 split，执行器结束才标记；异常传入终态 | 执行未结束且 A 暂空仍非 EOF；执行结束且 A 还有束先消费；执行结束且仅 B 剩余，A 可 EOF。此处不改变生产停止、丢弃数据、全局资源释放、训练 barrier 或背压公平的策略，也不承诺故障活性 |
| [确版 `test_streaming_split_independent_finish`](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/tests/test_streaming_integration.py#L275-L320) | 上游具名回归的验证意图是迭代器独立结束 | 静态查阅，未执行测试、未复现故障或验证性能 |

**同版限证，不另立项。** [#42740 原差分](https://github.com/ray-project/ray/pull/42740.diff) 与 [确版 `proxy.py` L1214–1228](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/serve/_private/proxy.py#L1214-L1228) 证旧 Starlette middleware 配置由 `options` 取值，新分支读 `args`/`kwargs`，确版 [`setup.py` L268–273](https://github.com/ray-project/ray/blob/ray-2.9.2/python/setup.py#L268-L273) 有 `fastapi <= 0.108.0`；这是代理依赖的配置兼容，不证明任意 FastAPI/Starlette 组合、Serve 生命周期或安全行为。发布页 test-only 条目不另立机制，不执行测试。02-10 的 llama.cpp Metal 对象池已由 [02-11 Daily](../../../02/11/README.md#6-复核)验收。FlashInfer v0.0.1 北京 02-01 和 v0.0.2 北京 02-16、SGLang v0.1.11 北京 02-03 及 Ai2 OLMo 两张 02-01 官卡均窗外；保留各自时钟，不挪日。

## Books PRE

- **唯一 owner：** `TRAIN-DATA` [Ch27 §Streaming 与随机性](../../../../../books/part-04-training-system/27-data.md#streaming-与随机性)。实读该节 TensorSocket 段及后一段外存读取：TensorSocket 的活跃消费者 ACK 控制的是同一份批次的生产者引用释放，不回答多份划分的 EOF；[同章 §输入流水](../../../../../books/part-04-training-system/27-data.md#输入流水的吞吐与顺序是不同合同) 的 Ray Data 2.55.0 段把队列外引用纳入反压字节，也没定义 EOF。Ch36 已有有限 sampler 和训练 rank 同步讨论，不拥有 loader 分流读取合同；Ch42 是 Serve，不移植。
- **原 PRE 建议落位：** Ch27 TensorSocket 段后、现有外存“分块首先是读取与驻留策略”段前，增一段；`Review notes` 增一条，保原论证与版本。下面保留写前提案，实际书稿与状态见后节。

> 数据流水在输出端分成各自读取的 shard 时，生产停止、单个迭代器读尽和全局引用回收是三件事。共享 FIFO 只有一个逻辑消费者时，生产结束并排空整队即可结束；有多个独立分片时，某个分片到 EOF 只要求上游已结束、该分片再无待交付数据，并优先暴露已捕获的执行异常。Ray Data 2.9.2 在共享队列上增加按 split 的引用束计数，使用它判定该迭代器是否还能读取；队列里属于其他分片的束不会阻止本分片 EOF。上游还在产出时，暂时空也必须等待；这不许可丢弃其他分片、不替代回收或训练同步，也不保证故障后的活性。无独立分片、或者调用者明确要等全体排空时，仍保原整体条件。

> Review notes：Ray 2.9.1→2.9.2，`streaming_executor_state.py` 的 `get_output_blocking` 与 `OpBufferQueue`；只证生产结束后按 split 判断 EOF，非资源回收、容错活性或 Serve；静态对读，未运行。见 [2024-W06 Weekly](../README.md)。

上面末注的相对链接在 Ch27 中应写为 `../../papers/2024/weekly/2024-W06/README.md`。

## 书稿写入与 POST 交接

主线独立 PRE 已批准并明确授权两个落点。作者在 [Ch27 Streaming](../../../../../books/part-04-training-system/27-data.md#streaming-与随机性) TensorSocket 与外存原段之间新增一个段落（L2065），在 [Review notes](../../../../../books/part-04-training-system/27-data.md#review-notes)新增一条出处（L2197），标记 `SF-2024-RAY-2-9-2-STREAMING-SPLIT`。已按实际文件回读新段和两个原段，末注以 Ch27 为基准链接回本周 README。去掉两处插入后，Ch27 的 Git blob 哈希与写前工作树文件一致，原有改动逐字保留。

**独立 POST 通过（2026-12-08，主协调者，非 Ch27 写入者）。** 实际读 Ch27 L2065 新段、两侧 TensorSocket/外存原段、L2197 末注及 [2.9.2 确版条件](https://github.com/ray-project/ray/blob/ray-2.9.2/python/ray/data/_internal/execution/streaming_executor_state.py#L307-L326)。确认停止、分片读尽与回收三义分开，异常优先、生产未结束时暂空不判 EOF，仍保全体排空条件；没有主张故障活性或改变训练同步。仅收本章实际写后，非共享 Release A 或全周终验。
