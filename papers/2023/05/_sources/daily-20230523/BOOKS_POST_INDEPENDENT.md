# 2023-05-23：三处 Books 独立写后复核

复核者：主协调，非书稿写入者。读回实际段落和两侧论证，通过以下三处；不代整日验收。

- [AGENT-TOOL-CALLING](../../../../../books/part-07-agent/78-tool-calling.md#参数化-tool-只优化稳定目录执行权仍留在显式-contract)：Toolken 输出头只负责选择已登记工具，参数仍经工具示例形成，外部执行权仍由显式契约管理；对比相邻 DualTune 的分工，不混同专用参数 adapter 或授权。
- [INFER-TENSORRT-LLM](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份)：实际文本把依赖组结构裁剪放在模型交付边界，指出质量恢复与 kernel 核验另计；以不改变持久状态身份过渡到 beam search 运行时，未称 TensorRT-LLM 内建或生产服务收益。
- [TRAIN-SFT](../../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么)：从示范格式与所学行为，过渡到有限 T5/NatInst 任务中的标签空间随机猜、留出集与实际准确率；保持训练时错配与 ICL 错配两种干预独立，再转回 chat template 和服务分布。

三处源家族标记唯一、精确来源可追溯，实际采用与 [PRE](BOOKS_PRE_INDEPENDENT.md)一致。
