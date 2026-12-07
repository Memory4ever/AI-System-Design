# 2024-02-21 Daily：llama.cpp 工程候选独立准入

复核者：主对话（非 02-21 作者），2026-12-03 北京时间。复读作者留存的官方 PR 页面（`asd0221-llama-pr-5594/5593/5502.html`）及对应真实 patch。各 PR 页面实际合入时刻与[主线切片](DISCOVERY.md#实际触发llamacpp-主线合并)一致，以下只用公开合入事件，不用提交对象建立首公开。全部限定历史静态实现，未执行或验证运行时测试；不代正式证据、共享 Books 或日级验收。

| 事件 | 可继续审阅与限制 |
| --- | --- |
| [#5594](https://github.com/ggml-org/llama.cpp/pull/5594)，02-20 07:48:19Z | 入，接口纠错深入，核 `examples/server/server.cpp` 与同次 README。旧版 ready、无空槽默认 HTTP 503；新版默认 HTTP 200 但携带无空槽，`fail_on_no_slot` 明确请求可恢复 503。加载/失败各自报告；不是服务突然有容量、探针配置已经改变或 admission 成功。 |
| [#5593](https://github.com/ggml-org/llama.cpp/pull/5593)，02-20 14:58:27Z | 入，格式合同纠错深入。旧默认 ChatML 与两个本地 formatter 替换成 shared apply；未传模板走模型元数据，再沿实现核缺失／未识别的处理，不能从参数接受推任意 Jinja 语义。多条中间 patch 有后续更正，正式引文用最终合并差分；`messages` 相同也须核实际序列。 |
| [#5502](https://github.com/ggml-org/llama.cpp/pull/5502)，02-20 07:01:25Z | 入，仅实现资格边界。既有量化 matvec 包装被抽成共用提交参数，受影响路径明确拒绝若干已有格式，包括变更中加入的 `IQ1_S`；不能把 refactor 写成新量化算法、支援所有 gguf、自动回退已验证或吞吐提高。不得把 `supports_op` 的拒绝与另一 dispatch 的断言解读成同保障。 |

其余主线条目继续按实际工作负载分层而不是以 submit/merge 个数当产品版本，特别是关闭默认的源码打包开关不作任何测得 kernel 改善。此回执仅覆盖表内工程准入，后续证据须比确版和现有 Chapters。
