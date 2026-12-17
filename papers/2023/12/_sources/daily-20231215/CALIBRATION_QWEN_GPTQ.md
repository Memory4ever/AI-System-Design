# 2023-12-15：Qwen #804 窄独立准入

复核者：12-06～09 作者，非 12-15 作者。只校准 [机构补检](SOURCE_FOLLOWUP.md#可归窗部署契约交接)中的 Qwen 部署文档事件，不代当日 §6 或复查既有 Books。

- **日期通过。** 独立实取 [GitHub PR API](https://api.github.com/repos/QwenLM/Qwen/pulls/804)得 `created_at=2023-12-14T08:59:02Z`、`merged_at=2023-12-14T09:15:46Z`，分别为 12-14 BJT 16:59:02 与 17:15:46，均落 `[12-13 16:00Z, 12-14 16:00Z)`。`base=07602f7`、`head=b7eb73d`、`merge=5aa84bd`，只计一次公开文档合入，不用提交时间作发布或据此追认 fork 首发。
- **仅历史部署契约，准入。** [父版 README](https://raw.githubusercontent.com/QwenLM/Qwen/07602f71668f341235df64cb43f300f139e77838/README.md)已有 Qwen-7B-Chat-Int4、AutoGPTQ 背景、vLLM 和 FastChat，旧安装例只列普通 vLLM。新[精确补丁](https://github.com/QwenLM/Qwen/commit/b7eb73d6ec4dca4dd1433033ef731b1eb88bd053.patch)只动英中日 README，区分普通安装与作者指向的 `vllm-gptq` fork 路径，提供 `Qwen-7B-Chat-Int4` / `float16` 模型构造及单卡、TP 4 的 FastChat 调用，INT8 留未来。应按当期说明把量化权重格式、运行后端、计算 dtype 与 TP 分开：`float16` 参数不是把 INT4 权重改成 FP16，更不能把示例当运行结果。父版已有 7B INT4，不能重计量化方法或权重的首次公开。
- **处置。** 同意窄 `2+1+2=5`、Ch50 仅报告。未校验 fork 确切实现、依赖组合、运行或性能；文档的上游不支持是其当时声明，无版本矩阵，不能延伸到全部 vLLM GPTQ、全部 Qwen 制品或本窗上线 INT8。仅供作者定点入文；不写 Books，不签整日。
