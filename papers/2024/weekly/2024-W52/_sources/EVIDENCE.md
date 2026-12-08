# 2024-W52：确版、两时钟与代表性排除

北京窗 2024-12-22～12-28，Daily 12-23～12-29 已逐份核实际日界和 §6；假日原榜与具名触发按原记录，不重抓。以下 UTC 取[正式 A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[正式 B](../../_sources/RELEASES_B.md#2024-12)与[分发](../../_sources/PYPI.md#2024-w52)三个独立口径。

| BJT | 事件 | GitHub published_at UTC／ID | PyPI 首件 UTC |
| --- | --- | --- | --- |
| 12-23 | [FlashInfer v0.2.0.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post1) | 12-23T00:49:27Z／192036685 | 本周共享分发无该对象 |
| 12-24 | [MCP Python v1.2.0rc1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0rc1) | 12-23T16:45:22Z／192134805 | 12-23T16:46:43.712599Z |
| 12-25 | [KServe v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) | 12-25T04:23:53Z／192281006 | 12-25T04:24:19.762718Z |
| 12-26 | [SGLang v0.4.1](https://github.com/sgl-project/sglang/releases/tag/v0.4.1) | 12-25T23:27:01Z／192321537 | 12-25T23:15:15.422860Z |
| 12-27 | [vLLM v0.6.6](https://github.com/vllm-project/vllm/releases/tag/v0.6.6) | 12-27T00:12:05Z／192424384 | 12-27T00:47:10.274775Z |
| 12-27 | [vLLM v0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1) | 12-27T06:24:26Z／192444604 | 12-27T07:09:03.642586Z |
| 12-28 | [SGLang 0.4.1.post1](https://pypi.org/pypi/sglang/0.4.1.post1/json) | A 本窗无该正式对象 | 12-27T16:11:33.290433Z |

## SGLang 确版及反侧

- 三枚官方 PyPI py3-none-any wheel 只在内存解包，不安装执行：[0.4.0.post2](https://pypi.org/pypi/sglang/0.4.0.post2/json) SHA-256 `67c13c603e35e81c93899cf5eeed2f2eee62950449ebf1e3d5f712b437c74e0c`；[0.4.1](https://pypi.org/pypi/sglang/0.4.1/json) `eec41a21d0d0abd492fba5f970dcd009a9d319d8e444b0e0b7aaec8d524f4fe2`；[0.4.1.post1](https://pypi.org/pypi/sglang/0.4.1.post1/json) `84addac9ef78b1df32dc23b6fa943af68bc54a5245763a8ddb8635be7934cf9d`，均等于登记摘要。
- 三枚 wheel 与 [v0.4.1 tag 同一文件](https://raw.githubusercontent.com/sgl-project/sglang/v0.4.1/python/sglang/srt/managers/schedule_policy.py)在 `schedule_policy.py` L41–49 都有两独立默认 32；L96/104 的真实/虚拟匹配判据一致，L120 只有 LPM 消费降权集合，L144–171 DFS 不传、不读该集合，递归后直接追加本节点请求。与 [#2442](https://github.com/sgl-project/sglang/pull/2442.diff) 的 DFS 过滤并尾附不同；不能用 PR 替发行工件。0.4.1→post1 后段另有一处 `_prefill_one_req` 入参从 prefix 长度变 0，不据局部实参推 DFS 变化。
- post1 `sampling_params.py` L114–126 做三种语法输入互斥，`constrained/xgrammar_backend.py` L128–139 切到 `compile_grammar` 并处理 RuntimeError；只是固有消费路由，不将错误降级或外部 OpenAI endpoint 都写成受到约束。

## 代表性排除

- DeepSeek-V3 [首发](../../../12/27/README.md#4-证据与知识整合)、[转换纠错及 vLLM 原生兼容](../../../12/28/README.md#4-证据与知识整合)均已有独立日报。post1 只补其它量化 MoE 的实际契约回归；不重报 V3 模型公开或基于权重仓 README 推运行覆盖。
- MCP Python v1.2.0rc1 [FastMCP server](https://github.com/modelcontextprotocol/python-sdk/blob/v1.2.0rc1/src/mcp/server/fastmcp/server.py#L130-L167)把列表/执行入口委派给既有服务器与 ToolManager，L208–224 接受函数注册；[工具适配器 L55–71](https://github.com/modelcontextprotocol/python-sdk/blob/v1.2.0rc1/src/mcp/server/fastmcp/tools/base.py#L55-L71)由 Python 函数参数生成 JSON schema，交本地 wrapper 消费。这是原 FastMCP 的 SDK 集成和本地参数映射，有代码差额但不新增 wire revision、能力协商或执行权限契约，本窗不作为独立系统候选。
- FlashInfer post1 的 build matrix 是构建范围，不将支持矩阵当任意 GPU 成功；只核新增 SM90 分派。[W51 原报告](../../2024-W51/README.md#4-证据与知识整合)已处理 AOT/JIT 和 graph 基础，不重列。
- KServe 0.14.1 的 LocalModel CR 更名与后续 0.15 正式多节点实现是两个边界，不把更名另立家族，也不把多节点实现倒写 12-25。
