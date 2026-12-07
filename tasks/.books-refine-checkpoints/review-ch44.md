# Ch44 第二轮独立语义复核

## 独立范围与读界

- Owner：`INFER-DECODE`，目标 `books/part-05-inference-system/44-decode.md`。换章完整重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State 仅读顶部 1–9 的 Books 授权，不继承前章或旧收据结论。
- 机制正文实际从 1 连续读至 365，分段 1–139、140–225、226–365，输出无截断。真正 Review notes 在 366，未打开其内容或旧 review/作者收据。无正文未读停点。
- 邻接仅实读 Ch43 491–526 的 Prefill→Decode 交接、Ch45 1–46 的 KV 正确性/容量入口，不授相邻章节完整通过。
- 只写本章及本收据，未写 Research、共享 State/todo、其他章节；未 stage、commit、push，未再派 agent。

## 实质判断与最小修补

主体递进连贯：AR factorization 先说明未知 token 的真实依赖；单步 shape 与输入 token/KV 的半步差，接入固定日期 nano-vLLM 的 position/context/block/slot metadata；再用残留 KV 读取和权重复用推导单请求及 batching 的成本。MoE、depth/session、约束输出和局部传感器分别保留新状态、执行 authority、质量与 fallback 边界。TPOT 与 iteration cadence 区分了实际执行、资格等待及交付开销；工程观测和端侧测量不把孤立 kernel 收益等同用户尾延迟。收尾回到 token/KV/stream effect 的一致提交，并交由 Ch45 展开持久状态。

具体发现一处矛盾，已只改 189 一段：原文说持久 session 提前 advance history 后，query 关键路径不再与累计 context 成正比；但本章 109–117 已说明 KV 缓存仍保留完整历史 Attention 的线性读取项。修后保留后台 advance、短 query、版本/权限/恢复和重放 fallback，明确移出关键路径的是历史 Prefill，不是新 query 与历史 K/V 的交互。先定义 query 长度 `|q|`，再给固定头维下历史交互项 `O(|q|*T_r)`；后续输出 token 仍读历史 KV，不能只凭持久会话推出 context-independent latency。

### 定点 primary 依据

[Attention Once Is All You Need exact-v1 §3.2、式 3–6](https://arxiv.org/html/2605.13784v1#S3.SS2)已实际读取：其缓存历史的 query Attention 仍写为 `Q_query K_ctx^T` 后乘 `V_ctx`，并明确提到 `O(m*n)`，随后将 effective query cost 称作 `O(m)`。持久缓存与异步 ingestion 本身没有在该计算中消去历史维度；本次收窄这一渐近延迟断言，而非否定提前 ingestion 的有条件实际收益。未将原型结果转述为独立性能证明，也未扩成全章旧论文审计。

只读小计数核对：3 个 query positions 对 5/10 个历史 keys 分别产生 15/30 个历史 score entries。它仅展示未消去的 query×history 维度，不是硬件延迟线性性或实现复杂度 benchmark。

## 快照、完整差额读回与保全

- 写前完整私有快照：`/private/tmp/ch44-review-HVpE49/44-before.md`。
- Before SHA-256：`341c0c23148c9af65f3ac55d95587df08e6e2cea1e83c7384f7a6d2b37cd5941`。
- After SHA-256：`9ba20e5fb555bfb9305e2d4f07f323af9b9afc80a624e1c70c83f021469ff8dd`。
- 已实际完整阅读最终 `diff -u`（仅一行替换）；先实读原/现 173–200，补明符号后再实际双侧读原/现 178–193。连续前后机制、原型限制及下一节预计算分支均接续自然，不以脚本代替语义验收。
- 全章前后均 416 行，仅 189 行 bytes 不同，其余全部逐行 byte-identical；366 起 Review notes 全尾 byte-identical。没有删除旧机制、代码块、来源、实验限制或证据尾。
- 全 HTML marker 26、source-family marker 11、HTTP(S) URL 18、围栏行 18 的序列全部原样；本章无相对 Markdown 链接待检查。
- Scoped 工作树与 cached `git diff --check` 通过；index blob 与 before 完整快照逐字节相同。原有 staged `M ` 保留，本次一行改动留在 unstaged（现 `MM`），未操作 index。

Ch44 全机制正文独立复核完成。仅修 session 延迟断言，不背书全部源文推导、当前 nano-vLLM main 或实际集群 SLO。Ownership 释放，等待 root 实际验收与分配。
