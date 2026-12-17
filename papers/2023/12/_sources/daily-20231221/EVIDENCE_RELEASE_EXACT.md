# 2023-12-21：独立工程发布核对

只复核三项具名发布，不代本日报道或 §6。窗口是 BJT 2023-12-20。

| 材料 | 独立复验与处置 |
| --- | --- |
| Anthropic Messages beta SDK | [0.8.0 Registry](https://pypi.org/pypi/anthropic/0.8.0/json) wheel 的 `upload_time_iso_8601=2023-12-19T16:30:51.541686Z`，当窗。实取 wheel 的 SHA-256 `4cd394b22d16013a8846bbea3ff6cbf83cfa6260af01b7142256204c6a8545da`，直接读取 `resources/beta/messages.py` 中 `/v1/messages`、有序 `messages`、`max_tokens`、默认 beta header；实取[0.7.8](https://pypi.org/pypi/anthropic/0.7.8/json) 同批对照只见 `completions.py`。新包仍有旧请求接口；[原作者](https://www.anthropic.com/news/expanded-legal-protections-api-improvements#messages-api-beta)把 function calling 列为以后提供，header 日期也不是首发时钟。该事件是具体 SDK 制品，`2+1+2=5` 仅报告；Ch46/Agent 输入接口已经区分消息协议和工具运行，未安装包、不证任意账户可调用。 |
| 千帆 `prompt_token` | [官方 2023 年 12 月对应表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实读：12-20 上线 `function` 与 `system` 输入纳入 token 计费；其他两条属于同个已有模型的调优 API/SDK 说明，11-30 同表已有该模型预置服务及基础模型入口。当前 §4 保最小输入计费边界、不估单价、缓存或字段序列化；保 Ch70 已覆盖，实际落稿通过。 |
| TensorRT-LLM v0.7.0 | [官方 release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0)绑定版本；实取 [build.py](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/llama/build.py) 的 `lora_config.is_valid` 改取 `vocab_size`，[generation.py](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/tensorrt_llm/runtime/generation.py) 的运行时 UID `-1` 进入截断 rank 分支；没有重建 engine 的工作，也不能推出输出和原始模型一致。先前 v0.6.1 已有 GPT 路线，不能重计通用 LoRA 首发。作者 §4 已将结构与 runtime 开关分开，实际落稿通过，不改 Ch49；未在 GPU 运行。 |
