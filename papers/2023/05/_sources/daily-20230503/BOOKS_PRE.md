# 2023-05-03：Self-Notes Books 提议

仅提议，未获写权，不在作者分工内修改 Ch8。本次另审过的 [GPT-2 比较电路／因果评测](EVIDENCE_AUTHOR.md)不另求写入。

- Owner：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 的 Context 与 Working Memory](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度)。现有段解释末尾文字 CoT 可作为供后续读取的临时状态，也警告内容出现不等被消费；未在此段单列额外计算 token 的**位置**对照。
- 差异：[Self-Notes v1 Fig.5 与 Table 6](https://arxiv.org/pdf/2305.00833v1#page=8)把等数量空 token 放在读完整个输入后 vs 放在预定中途位置；同一位置再比较有/无语义的 notes。从而分别问“数量够不够”“何时计算”“后来用到了内容吗”。所选中途位置含任务结构先验，finetune 也可能因位置改变而不同；作者不测同墙钟、开放文本或大模型，不能断言一切 CoT 都要前插，也不免费扩大上下文。与固定分隔或末尾 CoT 并存，保留全 token、截断和下游验收。请主协调排独立 PRE 决定是否真的补这个窄诊断，不重复写现有工作记忆概念。
