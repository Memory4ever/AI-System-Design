# Ch50 第二轮独立语义复核

- 日期：2026-11-17；知识 owner：`INFER-VLLM`；只写本章与本收据。
- 换章后完整重读 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，读取 `docs/LEARNING_STATE.md` 顶部 1–8 行 Books 授权。从本章重建论证，不继承前章判断、不读旧作者/审阅收据或旧 Review notes，不读 todo，不恢复 Research，不派新 agent。
- 必要邻接重新实读：Ch49 `49-tensorrt-llm.md` 3801–3835 正文末尾、Ch51 `51-sglang.md` 1–70 开篇。前者交出 kernel/plan 执行合同，后者再引入请求之间的程序结构与 prefix 关系；不授邻章通过。

## 连续实读范围与判断

原章从第 1 行连续完整实读到第 397 行真正机制正文末尾，准确停在第 398 行 `## Review notes` 前。实际有界批次：1–134、135–248、249–338、339–397，均无截断。修改后正文为 1–400，notes 从 401 开始；新增/修改处已实际读回。原 notes 398–455（现 401–458）未作语义阅读，仅字节比较保全。

本章以 loader 不足以完成在线 serving 切入，用 scheduler、block owner、worker 和 frontend 组织同一请求，再把 V1 的 token-work 统一与 Prefill/Decode 的物理差异分开。nano-vLLM 的历史教学边界、V0→V1 控制对象变化没有被混作当前实现。6→8→10 的请求例子区分预留、已计算位置和 sampled token 自身尚未形成 KV，前后推理一致。

复用与 adapter 段先固定 causal conditioning 与有效权重，未把重新旋转 Key 当成重建上下文；不同 compiler/repair 只作为受限分支，不默认归入 vLLM 产品。分层 KV、CPU/GPU partial Attention 和 sparse working set 继续分清位置、selector、归一统计与完成事件，异步 PP 保留 schedule epoch、row、输入 buffer/graph 和取消传播的依赖。恢复执行状态、sleeping engine 与多 backend 又分别保留兼容、隔离、驻留成本和实测 dispatch，最后回到 backpressure/请求状态合同。有效机制与限制均保留，不为改动重排分支。

## 具体问题与最小修补

原第 40 行流程把“采样和流式返回”同时归给 Output processor，和本章采用的 V1 组件边界不符。采样是由 logits 产生 token IDs；输出处理消费已有 token IDs，做反分词、停止字符串检查、组装和发送结果。把两者合并会误导读者对 GPU/model-runner 工作与 frontend/output 工作的定位。

仅把原这一行拆成 model runner/sampler 与 output processor 两项，并在图后补一段有版本定位的解释和 primary 链接。Scheduler/KV/worker 主循环、所有后续研究分支、代码围栏和原来源均不变。

定点 primary，仅核官方 `v0.19.0` 的两份代码，不扩为所有版本或所有后端的采样实现：

- [GPUModelRunner `_sample`](https://github.com/vllm-project/vllm/blob/v0.19.0/vllm/v1/worker/gpu_model_runner.py#L3319) 读取 logits 与 sampling metadata 并调用 sampler；同时定点检查 `sample_tokens` 路径。
- [OutputProcessor `process_outputs`](https://github.com/vllm-project/vllm/blob/v0.19.0/vllm/v1/engine/output_processor.py#L572) 接收 EngineCoreOutputs，读取已有 token IDs、更新 detokenizer/stop 状态并生成 RequestOutput。

先用 primary 网页定点检查上述方法，再直接读取同 tag raw source，用实际文件行号复核锚点；网页渲染行号与原文件行号不同，已将新增链接校正为实际 3319/572，未把渲染行号当代码定位。没有通读全部旧论文或宣称测得运行时性能。

## 快照、实际双侧读回与保全

- 写前私有完整快照：`/private/tmp/books-ch50-independent-i6d033/50-before.md`，37244 bytes / 455 行，先与当时目标 SHA 核同。
- baseline SHA256：`d79ba52d21ac69624a9af53c0119120d9856bd250150e556ab0547f5eb97d699`。
- final SHA256：`995a0fc93ebfa9561bbb0f3302cab2318ae682e757ca2a5929d031abe1c906cd`；37781 bytes / 458 行（+537 bytes、+3 行）。
- 实际完整读取快照→当前 `diff -u` 两侧；差额仅原 40 行变为两行与其后新增解释段。保存后实际读回 18–82，校正锚点后再读 30–57 并重读完整 diff。
- 差额逆替换逐字节重构 baseline 成功，除上述明确修改外全部旧字节保全。
- 8 个 HTML comments/markers 顺序/字节完全相同；原 URL 23 次全部保留，新增两条 versioned primary 链接（共 25）；fence markers 26→26。
- 旧 notes 尾部 6437 bytes 完全相同，边界只由 398 平移至 401。正文 1 个相对 Markdown 链接目标存在。
- `git diff --check -- books/part-05-inference-system/50-vllm.md` exit 0；保存收据后再对章+收据联合检查并实际读回收据。
- 进入时章节已有 staged `M `；仅用私有快照隔离本轮差额，不改 index、共享 State/todo、其他章，不 stage/commit/push。

结论：Ch50 Review notes 前全机制正文的第二轮独立连续语义复核完成，修正一处 sampling/output-processing owner 混淆；不授旧 notes、所有旧论文、邻章或全书通过。
