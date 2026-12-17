# 2023-12-08 Daily：智谱两组演示制品独立准入

复核者：Pascal（非本日作者）。仅核 [12-07 BJT 窗内两组具名差分](FOLLOWUP_INSTITUTIONS.md#智谱两组追加窄准入)，不重跑历史机构目录，不签 §6。

## ChatGLM3 #552：准入为 composite_demo 预算接口修订

- [官方 PR](https://github.com/zai-org/ChatGLM3/pull/552) 页面结构真实 `mergedTime=2023-12-07T03:35:14Z`（11:35:14 BJT）；[实际合并差分](https://github.com/zai-org/ChatGLM3/commit/ee96b0768c313801480353f334bb22cc83f1c505.diff) 与 [对应 client.py](https://raw.githubusercontent.com/zai-org/ChatGLM3/ee96b0768c313801480353f334bb22cc83f1c505/composite_demo/client.py) 同证将固定总长改成传 `max_new_tokens`，并在当前输入 token 数加请求输出预算 **大于等于** `seq_length` 时前置拒绝。勿写等于也放行；只计实取 `input_ids` 的长度，缓存分支里的 `past_length` 另用于位置/掩码，不进入这个求和，故不是完整缓存上下文护栏或端到端运行证据。差分另有一个界面的预算关键字写法和正常复数不同，不宜声称所有演示分支的预算已实证统一。
- 去重：[前窗 #547 的实差](https://github.com/zai-org/ChatGLM3/pull/547.diff)已明确 OpenAI API 的输出 token 语义与 HF 总长不同，且上一日 [#526/#547](../daily-20231207/FOLLOWUP.md#机构恢复尝试) 保的是流式交接和工具边界。此日增量只在 composite_demo 前置度量与传参的制品修订，不是首次发明输出预算，也不重复前窗的工具编排机制。建议仅报告，不采用执行或安全结论，不改 Books。

## CogVLM：准入为 SAT 低比特入口恢复及调用变化

- [10 月官方 PR #19](https://github.com/zai-org/CogVLM/pull/19) 真实合并于 2023-10-12 02:52:45Z；[其 diff](https://github.com/zai-org/CogVLM/pull/19.diff) 同时从原 README、CLI 和 Web 移除 4/8-bit 选项及 CPU 加载后调用 SAT 量化的路径，并明称当时不支持。12 月 [紧邻父版 CLI](https://raw.githubusercontent.com/zai-org/CogVLM/8bd8be9c32951996dfa7ff434384bf8c12fa1679/cli_demo.py) 与 [Web](https://raw.githubusercontent.com/zai-org/CogVLM/8bd8be9c32951996dfa7ff434384bf8c12fa1679/web_demo.py) 中也没有该选项。较早曾暴露代码，不证明 10 月有效；也排除称 12 月为概念、选项或量化路径第一次出现。
- [12-07 作者公告与 CLI 差分](https://github.com/zai-org/CogVLM/commit/7e282454b567ddeefb06d62e8de4b3e9d1e3c623) 恢复开关：选量化时先在 CPU 加载、调用既有 SAT 量化、之后有 CUDA 才搬；10 月移除的是对 transformer 子对象的调用，这版传整模型对象，**不能证明实际量化覆盖了全部层**。[Web 中间差分](https://github.com/zai-org/CogVLM/commit/665e1a2bd4d0e3371d12b45c98b7bc463768322c.diff)改变参数交接/流式，[Web 量化差分](https://github.com/zai-org/CogVLM/commit/83e12134ab686140a1c9a32c3c4f6092c67b98e9.diff)把同一选择接入，合并为一个制品事件。日期采用作者公告日，提交时钟只排版本。建议仅报告已恢复的可选加载路径，不重收模型，不采用公告的 11 GB 作为实测容量或最小门槛；本次未运行也未核 kernel 的实际子模块、权重、精度和时延。
