# W47 作者确版证据与独立准入申请

主协调先独立对读 Tülu 3 官稿与 exact v1 Table 22 的 8B 和 70B 良性任务结果，通过标准审阅；随后对读 router L105/L155、HF #34645、TS protocol.ts L394–454 和 Python #56，准入其余四项。确认 TS 发送仍用裸 `cancelled`，只采用本地清理与尝试通知。作者随后落正式正文；不把此处局部校准当 §6。

## SGLang 代理前缀路由

[v0.3.6](https://github.com/sgl-project/sglang/releases/tag/v0.3.6)北京 11-22。[确版 Rust L97–191](https://github.com/sgl-project/sglang/blob/v0.3.6/rust/src/router.rs#L97-L191)的 ApproxTree 分支按代理树前缀 token 数除输入 token 数，严格过门才取亲和，否则取最小计数。计数发送前增加；[L198–236](https://github.com/sgl-project/sglang/blob/v0.3.6/rust/src/router.rs#L198-L236)在非流式拿到响应、读响应体前才减，本函数流式和早期失败无对应减少。不是 worker 实测在途工作量或 KV residency。另一项[确版参数](https://github.com/sgl-project/sglang/blob/v0.3.6/python/sglang/srt/server_args.py#L124-L207)中 overlap 默认并非任意组合均启用：DP attention、mixed chunked prefill 会覆盖关闭。与 [W23 的本地等待队列](../../2024-W23/README.md#4-证据与知识整合)及 [W45 的 grammar 状态](../../2024-W45/README.md#4-证据与知识整合)分别处在不同工作量/数据层。本次 2+2+2=6 标准，未测缓存命中或 SLO。

## Transformers 末微批同步

[v4.46.3](https://github.com/huggingface/transformers/releases/tag/v4.46.3)北京 11-19；[#34645](https://github.com/huggingface/transformers/pull/34645.diff)把 `no_sync` 放回非末微批，末微批不用它。测试是有多加速器的 FSDP BERT/GLUE、累积 2；没有运行，不从条件修订推出所有 backend 或 loss 分母变化。建议同族正确性修订、受影响深入、不重分；Ch36 主线已有累积同步条件，勿复制整段。

## MCP 版本与协议边界

- **TS 0.6.0 请求寿命（北京 11-17）。** [#60](https://github.com/modelcontextprotocol/typescript-sdk/pull/60.diff)与[确版 protocol.ts](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.6.0/src/shared/protocol.ts#L394-L454)在单次 options 取 timeout，默认 60 秒，超时清 response/progress handler、尝试发裸 `cancelled`。清本地关联不是 wire 互操作、远端确认、事务回滚或权限改变。[W46 原记录](../../2024-W46/README.md#4-证据与知识整合)已有能力 guard/取消命名反侧；本次仅新增 deadline，按同家族重要修订、不重复评分。Ch83 已分请求寿命与外部 effect。
- **Python v0.9.1 返回值（北京 11-20）。** [#56 旧/新](https://github.com/modelcontextprotocol/python-sdk/pull/56.diff)不再把原始 str 包成 text、重新构造 ImageContent 和 EmbeddedResource；[确版 handler L252–276](https://github.com/modelcontextprotocol/python-sdk/blob/v0.9.1/src/mcp/server/__init__.py#L252-L276)将 `list(results)` 交给 [CallToolResult L686–690](https://github.com/modelcontextprotocol/python-sdk/blob/v0.9.1/src/mcp/types.py#L686-L690)，其 content 仍是三个结构体的 union。若构建/校验失败，handler 回 `isError=True` 文本，不把旧字符串便利转换当继续支持、不把结构透传当绕过校验或工具实际成功。建议同家族兼容性修订、受影响深入、不重复评分；只收 SDK 处理，不抬成协议新版本。
- TS 0.6.1 Windows 启动与 TS 0.7.0 stderr pipe 是其它正式对象，不把它们当 timeout、Python 返回或安全协议变更。[W46 TS 0.4.0/0.5.0](../../2024-W46/README.md#4-证据与知识整合)的 server-result 类型收窄与能力检查均不重算；Python 是服务 handler 的转换/校验，不是 TS 请求端的编程角色。tag 的 `LATEST_PROTOCOL_VERSION` 标注不证明规范于该日公开；11-25 的公开公告另窗。

## Ai2 Tülu 3 良性任务对照

材料按 [11-21 Ai2 官稿](https://allenai.org/blog/tulu-3-technical)的技术首披露入 W47 申请；[arXiv exact v1](https://arxiv.org/abs/2411.15124v1)显示投稿 UTC 11-22 18:44:04，换 BJT 11-23 只是投稿。[11-26 已验 Daily 的查重记录](../../../11/_sources/daily-20241126/SOURCES.md)确认后到 arXiv 告知已有同核官发，不用它另立同一周候选。以[确版 §6/Table 21、22](https://arxiv.org/html/2411.15124v1#S6)只读数学和指令遵循：已完成 DPO 后再以可验证结果作 reward；8B 的 GSM8K 84.3→87.6、IFEval strict 81.1→82.4，70B GSM8K 93.5→93.5 不增；Figure 19 也说目标训练奖励与跨任务均值不必同向。8B 的最终 checkpoint 按 MATH/IFEval 选择，不能说无选择偏差、回答过程正确或所有任务外推，也不把 70B 的不同预算混作单变量对照。不打开风险任务细节，不取后到 405B。建议 2+2+2=6 标准，以已有 reward/validator 主线为对照，不预授书稿。

Pixtral Large、BFL 与 METR 的确认范围和外部停止保留 [FIRST_PASS](FIRST_PASS.md)；未做历史测试或整周复核。
