# W47 作者分窗、确版和独立准入入口

北京时间 2024-11-17 ～ 11-23，11-24 周日汇编。[七份 Daily](../../_sources/DAILY_REUSE.md#2024-w47)已逐份核真实前一日窗口、完成与 §6；四个 OpenReview 实际触发只读取原处置，不新增访问。未打开具攻击、双用生物或暴力用途的正文及流程。

| 具名事件 | 已见确版增量与反侧 |
| --- | --- |
| [SGLang v0.3.6](https://github.com/sgl-project/sglang/releases/tag/v0.3.6)，北京 11-22，正式 UTC 11:36:16Z，首包 UTC 11:27:56.950157Z | [确版 Rust L97–181](https://github.com/sgl-project/sglang/blob/v0.3.6/rust/src/router.rs#L97-L181)只在 approximate-tree 路径另做 token IDs，按代理树最长前缀比例过阈值才选亲和，否则取最少在途计数；不是从 worker 查实际 KV，也不能拿代理命中率当 TTFT。另见 [参数确版](https://github.com/sgl-project/sglang/blob/v0.3.6/python/sglang/srt/server_args.py#L120-L127)：overlap 的默认打开和路由是两个差额，DP attention、mixed chunked prefill 可改回关闭，不能用官稿比例推普遍收益。拟标准或深入取决于实际证据，比较 Ch51 与路由 owner，不重复 W23 的等待队列调度。 |
| [Transformers v4.46.3](https://github.com/huggingface/transformers/releases/tag/v4.46.3)，北京 11-19 | [#34645](https://github.com/huggingface/transformers/pull/34645.diff)把 `self.accelerator.no_sync` 错放在末微批的判断改成非末微批才进入，末微批使用 nullcontext。新增带多加速器的 FSDP BERT/GLUE、累积步数 2 测例，未运行。不改 loss 分母，不从测试启动推出跨所有 backend 的收敛等价。拟同族正确性修订深入，比较 Ch36 的归约边界，无共享写入。 |
| [MCP TS SDK 0.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.6.0)，北京 11-17 | [#60](https://github.com/modelcontextprotocol/typescript-sdk/pull/60.diff)及[确版 protocol.ts](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.6.0/src/shared/protocol.ts#L394-L454)转为单请求 options timeout，未设置用 60000ms，超时时清本地 response/progress handler 并通知取消。只是请求生命周期，不由通知结果断言远端事务回滚；拟标准核实和 Ch83 的已有区分。 |
| [MCP Python SDK v0.9.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v0.9.1)，北京 11-20 | [#56](https://github.com/modelcontextprotocol/python-sdk/pull/56.diff)不再把字符串或内容对象重组为服务器内部生成的列表，改为 `CallToolResult(content=list(results), isError=False)`。首个输入受支持类型和生成/校验后果仍应核其确版类型定义；不把返回体契约并入 TS timeout。TS 0.6.1 Windows 启动和 0.7.0 stderr pipe 都是另外的版本事件，不以 bump 单独证明新机制。 |

前面三件已提交局部准入，未接到独立回执；Python 项仍是作者追加定位。共享 [A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)本周只有 SGLang v0.3.6；[B](../../_sources/RELEASES_B.md#2024-11)和 [PyPI](../../_sources/PYPI.md#2024-w47)的其它渠道独立定界。

机构筛选：[Ai2 Tülu 3 11-21 官稿](https://allenai.org/blog/tulu-3-technical)已实际见 SFT、DPO、可验证奖励与公开数据/评价等区分；仍须锁定精确 v1 的北京时间原公告与良性任务对照，才决定应在周稿单列的差额，不重复后续 405B，不使用风险流程。[Mistral Pixtral Large 11-18](https://mistral.ai/news/pixtral-large/)仅凭尺寸、视觉场景与榜单不通过机制准入，目前无可采系统对照。BFL FLUX.1 Tools 归属待各正式时钟对齐，沿共享机构账的 401/403 停点，不重试；METR 只保公开的良性聚合预算证据范围，不打开任务细节。
