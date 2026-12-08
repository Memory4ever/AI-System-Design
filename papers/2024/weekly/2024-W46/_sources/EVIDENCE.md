# 2024-W46：来源回执与代表性排除

窗口 2024-11-10～2024-11-16 BJT，七份实际 Daily 窗口、完成和 §6 逐份对应。GitHub 和 PyPI 是两个时钟，不用其中之一断言另一个。时钟均来自原入口，不从 PR 日、tag 目标 commit 或依赖发表日期倒推。

## 可复用时钟

### GitHub B 实见对象

| 北京日期 | 对象 | 官方 published_at UTC | Release ID |
| --- | --- | --- | --- |
| 2024-11-11 / 2024-W46 | MCP TypeScript SDK [0.4.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.4.0) | `2024-11-11T15:52:13Z` | 184709707 |
| 2024-11-14 / 2024-W46 | Ray [ray-2.39.0](https://github.com/ray-project/ray/releases/tag/ray-2.39.0) | `2024-11-13T19:50:19Z` | 184976906 |
| 2024-11-15 / 2024-W46 | MCP TypeScript SDK [0.5.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.5.0) | `2024-11-15T13:44:54Z` | 185635426 |

### PyPI 首件

| 北京日期 | 精确 PyPI 版本 | 首件 UTC | Yanked |
| --- | --- | --- | --- |
| 2024-11-13 | [ray 2.39.0](https://pypi.org/pypi/ray/2.39.0/json) | `2024-11-12T21:31:10.506308Z` | 否 |
| 2024-11-14 | [sglang 0.3.5.post1](https://pypi.org/pypi/sglang/0.3.5.post1/json) | `2024-11-13T18:27:38.293668Z` | 否 |
| 2024-11-15 | [vllm 0.6.4](https://pypi.org/pypi/vllm/0.6.4/json) | `2024-11-15T07:49:05.081144Z` | 否 |
| 2024-11-15 | [sglang 0.3.5.post2](https://pypi.org/pypi/sglang/0.3.5.post2/json) | `2024-11-15T14:54:26.936234Z` | 否 |
| 2024-11-16 | [vllm 0.6.4.post1](https://pypi.org/pypi/vllm/0.6.4.post1/json) | `2024-11-15T18:43:28.287308Z` | 否 |

[vLLM 0.6.4](https://github.com/vllm-project/vllm/releases/tag/v0.6.4)的发布 HTML `relative-time=2024-11-15T07:32:45Z`；[post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.4.post1)为 `2024-11-15T17:50:06Z`，北京分别 11-15／11-16。Ray 2.39.0 的 PyPI 已在 11-13 BJT 上传，GitHub 正式对象是 11-14 BJT；同家族不把两个时钟当两个贡献。

## 代表性排除

- Ray Serve 2.39.0 的显式取消异常与 pending 修补是另一条服务路径；错误类型不能证明端到端取消和资源清理，本轮只定位不作 aDAG 的机制证据。
- vLLM 0.6.4 不是 V1 稳定 release；post1 的 import/文档、out-of-tree config 入口不重复计算主家族。
- MCP TypeScript SDK 0.4.0/0.5.0 两个版本对象不等协议内容修订，也不证明真实用户权限安全。

## SGLang 两枚 post 的确版路由

- [0.3.5](https://pypi.org/pypi/sglang/0.3.5/json) SHA-256 `5cdaa48e3a6b44a825cb6cab3dc7c9967898a6f9a9fb68f0df7341d8deeb59cc`；[post1](https://pypi.org/pypi/sglang/0.3.5.post1/json) `44dbf8794e07837f4b02ef39bbd038eaefa7e27a3ae7d02ca5f9ffd93666b88e`；[post2](https://pypi.org/pypi/sglang/0.3.5.post2/json) `c5bb8bf4c5718f7097a30900d389e3a817360a6862508f8cd506654ca9aba106`，与官方 JSON 相符，静态解包未执行。Python 文件含增删共 45/17 个差异；只对读约束和调度路径。
- 基版 `bnf_cache.py` L21–59 已有 XGrammar 的 matcher 和旧 compiler context。post1 `xgrammar_backend.py` L97–109 新后端消费接口，`scheduler.py` L488–506、L1143–1165 以 cache/future 和 grammar queue 分开后端准备与主等待队列。
- post2 `xgrammar_backend.py` L23–32 捕导入失败，L106–120 构造时可延后、实际编译重抛；L123–137 在 JSON compile RuntimeError 或未支持 regex 时返回 `None`。`scheduler.py` L1150–1169 给正常返回计数，不以非空 grammar 作进入 waiting queue 的 guard；`sampling_batch_info.py` L145–148 没有 grammar 不填该行 mask。只记静态失败语义，未运行或构造对抗请求。

## MCP SDK 两件分责

- [0.3.2](https://github.com/modelcontextprotocol/typescript-sdk/blob/0.3.2/src/types.ts#L1054-L1065)→[0.4.0 #41](https://github.com/modelcontextprotocol/typescript-sdk/pull/41.diff)移除服务器结果联合类型的兼容成员，不删历史客户端使用的兼容 schema；仅为同家族前置事件，不单列。
- [0.5.0 #51](https://github.com/modelcontextprotocol/typescript-sdk/pull/51.diff)分别进入 request/notification/handler 注册；请求能力校验有 strict 选项，不能当执行许可。固定 tag 的 `shared/protocol.ts` L122–126、L227–247 支持对收到取消的 request signal 与结果抑制；L401–415 发端的通知方法名和 `types.ts` L164–179 schema 不同，未运行互操作或承诺副作用回滚。
