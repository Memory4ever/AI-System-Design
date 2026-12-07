# 2024-02-21 Daily：llama.cpp 独立工程证据

复核者：本对话主协调者，非日报作者。复用[公开合入时点与准入](INDEPENDENT_ENGINEERING_ADMISSION.md)；本次对正式 §3–4 与 PR 的实际文件差分/后续修正。只检验当时静态实现，不作运行、性能、此后一切版本的断言。

| 事件 | 核对结果 |
| --- | --- |
| [#5594](https://github.com/ggml-org/llama.cpp/commit/c0a8c6db371cb3e4379900867b948879f5842201) | `READY` 满槽时响应体仍报 0，默认从 503 变为 200，`fail_on_no_slot` 参数显式切回 503，加载中/加载失败另计。没有给下一请求预留槽位或证明真实路由。Ch61 已分开注册、健康、路由和代表请求，具体历史切换只留报告。 |
| [#5593](https://github.com/ggml-org/llama.cpp/commit/9c405c9f9a7cfd23511fd6b2de05dc72481119b4) | `oai.hpp` 接共享 `format_chat`，server 参数缺省从 chatml 字符串变为空，后端读 `tokenizer.chat_template`。两次 formatter 修正后，元数据读取失败的 ChatML 缺省、存在但不识别的负返回值和启动参数检查是不同分支。按原片段只支持消化契约，不猜 API 最终错误码。Ch11 已管模板来源、角色边界与 token 级回归；不新增书稿。 |
| [#5502](https://github.com/ggml-org/llama.cpp/commit/b9111bd209c7b11b0592450a6ed2e0ca545b2c84) | matvec 共用包装仍留类型专属计算；最终差分中的 dispatch 断言和后端 `supports_op` 返回值各自明确。不能由 GGUF 类型推出一定能跑，不从静态代码声称自动 fallback 和加速。Ch49 已分格式、实际 kernel 和运行验收；不新增书稿。 |

三条正式正文均通过，尚不代该日新增论文或整日报复核。
