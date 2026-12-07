# Ch42 第二轮独立实质语义复核

- Owner：`INFER-REQUEST-LIFECYCLE`；仅写 Ch42 与本收据，不触及共享进度、其他章节或 Research 队列。
- 已完整读取：`AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；当前 Books 授权以 `LEARNING_STATE` 顶部为准。未读取其他章审阅收据或继承通过结论。
- 工作假设：这是静态书稿语义复核，不是 runtime/benchmark 复现；已有研究仍暂停。使用 documentation-and-adrs 的“解释为什么、维护成立边界”原则，不新建架构决策或扩写来源研究。
- 完整私有快照：`/private/tmp/sem-ch42-20261117-puycxp/ch42-baseline.md`，在任何本章写入前保存并与工作文件逐 SHA 核同。
- Baseline SHA256：`76f9f2848ea8378c297ca7dbe8f60546d271fc81ffe47d14bb61910c8437fbf8`（464 行）。
- Final SHA256：`2388cba92a652848de5c82914ed7af8fa253bdfcdd17804d9ea9ee1eb3269dd7`（466 行）。

## 实际读界与独立判断

正文按 baseline `1–180`、`181–340`、`341–400` 连续实读至真正 `## Review notes` 之前；第三次有界读取还覆盖章末证据，以核保全，不以旧审阅结论代替论证。相邻仅读 Ch41 章末及 Ch43 开篇。

本章以 artifact identity → request state → API/admission → Prefill/Decode → schedule/run/commit → 指标时间界为主线，之后把同一状态契约扩展到 host overlap、streaming fusion、restore 与 session speculation。逐段核其前置、因果、工程代价和回退边界：共享 backbone 将权重、mask/head 与 cache identity 分责；retry 区分 call/attempt/execution；frontend GPU tokenization 保留 ID 等价、短输入 CPU 及搬运代价；异步 host path 说明 buffer/epoch/cancellation 提交风险；fusion 对照 cascade；restore 明确 whole-state、frontier/durable commit 与冷重建；session speculative/surrogate 保留身份、失效和 target fallback。未发现需要删除既有机制或拆迁 owner 的具体问题。

实质修订两类边界，共四个局部编辑区：

1. Baseline L107 将 RELEASED 泛写为 block 不可继续被引用，与共享 prefix 和 cache-manager 保留相冲突。改成解除本请求引用/调度资格，保留其他请求及 cache ownership；完成段同步改为引用解除与安全回收，不否定原有异步 GPU completion 约束。
2. Baseline L135 将“产生下个 token”后才追加 KV，且未说明这些 KV 属于哪个 token。改为当前输入的逐层 KV 随 forward 计算，输出 logits 再 sampling；用 `[a,b,c] → y1 → y2` 说明已生成和已缓存进度不同，停止 token 不必再多执行一个普通 decode forward。案例与后续 Ch43～45 的责任保持分离。

## 定点 primary 核验

- [vLLM Automatic Prefix Caching](https://docs.vllm.ai/en/stable/design/prefix_caching/#free)：Data Structure、Free、Eviction 及 Example；当前请求 ref count、free queue 中可仍缓存、另有请求使用时不可 free，支持 RELEASED 的 ownership 修正。未外推具体跨 runtime allocator policy。
- [Transformers How caching works](https://huggingface.co/docs/transformers/main/cache_explanation#cache-storage-implementation)：当前输入 K/V 更新及示例 generation loop；本轮输出被设成下轮输入，支持输入、cache progress 与 sampled token 的区分。仅使用普通 causal AR 路径，不对 speculative/editable generation 作同等假设。
- 初始旧 `automatic_prefix_caching/` design URL 重定向到 contributing，已经导航到实际 `prefix_caching/` 页面后核实，没有把重定向页当证据。

## 保存后验证

- 完整 baseline→final diff 已实际读取；四个改区连同双侧邻段（final L93–169）已实际读回，确认 lifecycle → Decode → Streaming → nano-vLLM 的过渡仍自然。
- 仅 3 条原行替换和 2 条新行插入；所有其他行保留。原有效 lifecycle、指标公式、代码与图示、论文机制、成立条件、失败模式、来源证据未删。
- 首个 `## Review notes` 后 7528 bytes 逐字相同；21 个 HTML marker 顺序/内容不变；24 条 fence delimiter 不变且配对；35 个旧 URL 出现次数全部保留；新增两条 official 链接。本章不存在缺失本地 Markdown 目标。
- `git diff --check -- books/part-05-inference-system/42-what-happens-during-inference.md` 通过；本收据另做无索引空白检查。没有 stage、commit、push、破坏性 Git 操作或 Research 恢复。
- 结论只覆盖本章当前书稿的独立语义审读和两处修正；不声称所有历史 primary 已重新全文审阅，也不把格式检查当 runtime 验证。

Ch42 ownership 已释放，等待 root 分配；未自行开启下一章。
