# 2023-12-27 Daily：Qwen #606 非作者证据复核

复核者：Codex 01a25b22-0d3a-7032-a3dc-dc7be61cbeec（本日非作者）。来源窗 BJT 12-26；[首批准入](CALIBRATION.md)已完成，本次不重做，不代机构覆盖和 §6。

- **事件身份。** [PR #606 时间线](https://github.com/QwenLM/Qwen/pull/606) 原始记录 11-09 09:20:16Z 打开、12-26 07:25:45Z 合入；[合入 SHA](https://github.com/QwenLM/Qwen/commit/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4)为本窗主支接受该变更，不是当日首次公开、独立 release 或全项目部署。
- **差分与范围。** 对照精确合入文件与[第一父提交](https://raw.githubusercontent.com/QwenLM/Qwen/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4%5E1/openai_api.py)：父版没有该门，合入版只改变参考服务 `openai_api.py`。在[启动分支](https://github.com/QwenLM/Qwen/blob/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4/openai_api.py#L529-L542)仅显式启用设置才安装中间件；[校验分支](https://github.com/QwenLM/Qwen/blob/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4/openai_api.py#L27-L45)是共享凭据检查，未经检查通过的请求得 401。不是默认开启，不是生产身份提供方或用户/租户授权；原件不能批准协议合规、传输保密、高强度凭据管理、跨实例策略或其他部署方式。未启动服务，不给运行或安全保证，不做攻击复现。
- **Books 写前判断。** [PLATFORM-GATEWAY / Ch62 认证、授权与模型身份](../../../../../books/part-06-ai-infrastructure/62-gateway.md#认证授权与模型身份)已经给出 principal→tenant→model/version→quota/data/backend 的验证链，并区分身份和访问权。本例只新增该版本 demo 的可选检查，无更一般机制或对章节的反证。建议仅报告；不发 Books 修改请求。正文可保留「边界受配置控制」，不得将 Basic Auth 名称当作生产安全认证。

证据可交作者落本日报。千帆 12-26 已有文档命中与机构历史范围仍由该日覆盖/作者处理，未签 §6。
