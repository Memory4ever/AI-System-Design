# 2023-12-30 Daily：两项接口变更独立证据

复核者：主对话（非当日报正文作者）。仅核以下两个已校准候选；不签 §6，不替 arXiv 或其他来源覆盖。北京时间来源窗为 12-29 全天。

## ChatGLM3 demo：接收字段不等于兑现完整语义

- 通过项目原始 [#669](https://api.github.com/repos/zai-org/ChatGLM3/pulls/669) 和 [#670](https://api.github.com/repos/zai-org/ChatGLM3/pulls/670) 复算：分别在 07:23:06Z / 07:34:49Z 打开，07:24:09Z / 07:35:00Z 合入同一主支。此处以已合入 demo 的两个增量为同一事件家族，不另计后者文档。
- [固定 #669 文件差分](https://api.github.com/repos/zai-org/ChatGLM3/commits/26fd71412dbb9630268cb2f95080b1ea4b28b812)：服务端 request model 声明可选 `tools`，模型组织输入时消费该列表，输出仍沿其 `function_call` 解析分支；客户端出现 `tool_choice="auto"` 不证明服务端处理 `tool_choice`。同一 diff 有流式与非流式逻辑，不因此推出完整流式 tool delta 协议。[#670 差分](https://api.github.com/repos/zai-org/ChatGLM3/commits/6428a0754be6b6b5444675ea7128e136caa04e87) 只改 `openai_api.py` 开头说明。未实跑、无基准、端到端执行和安全性无证据；换协议需要校验字段消费和独立执行权限，不能只核 SDK 能发请求。
- Books 不写：[Ch78 从生成文本到环境转移](../../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)已有 proposal、admission、execution 和 observation 分离；[Tool Contract](../../../../../books/part-07-agent/78-tool-calling.md#tool-contract)已有 schema 与业务权限分开。现有机制不因这一窄的历史兼容示例而改变。跨协议字段/流式差额由 [Ch62 协议兼容](../../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容)承载。保日报而非新增书稿；不授生产兼容性。

## 千帆：公开的请求契约与未给出的实现分开

- 独立取回[官方更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)的 HTML。按 `2023年12月` 表的 12 月 29 日 `API相关` 行，分别链接 ERNIE 3.5、4.0，均称新增指定响应内容格式的请求参数。相邻 12-28 的 embedding 接口与 2024 年 1 月的重复字段记录不是同一窗；当日移动端测试不构成该参数的因果对照。
- 只采用公告的入参支持和模型范围，不用后移文档填充首日支持值，不从字段名推演 grammar-constrained decoding、严格 schema、拒绝行为或后端授权；原行没有运行时控制实验、耗时或兼容性数据。需要这些结论时须获本窗接口定义或可核历史响应记录，无法取得不替代公告本身。
- Books 不写：[Ch62 协议兼容](../../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容) 已区分保持格式与保持语义、不可降级字段和保留底层原生分支。新增历史字段没有提出独立机制或反例。
