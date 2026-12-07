# Ch19 独立语义复核

范围：`MODEL-KV-CACHE`，仅 `books/part-02-model/19-kv-cache.md` 与本收据。已完整读取本章当前正文与末尾 notes；只读 Ch18 的生成循环交接（492–532）及 Ch20 开篇至温度例子，不修改相邻章。加载当前 AGENTS、完整 ROADMAP/PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE；LEARNING_STATE 只使用顶部 Books 授权，不继承前序作者、todo 或验收收据的判断。

## 实读结论与最小修正

基础链按“完整重算 → 因果前缀不变量 → 当前 Query 读历史及自身 KV → 逐层 cache → 容量与位置 → Prefill/Decode → 复杂度与剩余成本 → 研究状态合同”检查。修复前部把生成 `x_(t+1)` 与计算 `q_(t+1)` 混写的问题：当前位置 `t` 的前向选择 `x_(t+1)`，下一次输入该 token 才计算它的 Q/K/V，并产生选择 `x_(t+2)` 的 logits。与原文已存在的 prompt/y1/y2 半步时序和自身可见性说明逐段读回一致。

补出前缀不变量的逐层递推理由，明确模型函数相同不签浮点逐 bit 一致；保留原参数/adapter、位置、读取规则和执行路径约束。说明完整重算在参考实现、短序列验证或不保留持久 cache 时的合理性，不把旧方案写成错误。

补 Query `[B,H_q,1,d_h]` 与旧 cache 长 `T`/本步支持长 `T+1` 的衔接，区分 GQA 的 Query heads 与 KV heads。容量公式限定同构 full-Attention 各层，异构层逐层计量；原等长/变长请求、192/384 bytes 例子、逻辑元素/物理字节/信息量边界均保留。

研究区逐段检查 depth-wise sharing、donor 生产历史、loop plane 近似与调度、DepthGraft 训练梯度、value/positional key 重构、M2LA、联合分解、HLA、MELT、跨模型 fuser、KVpatch 诊断、流式位置/可见性。必要补入 latent、looped stack、donor/seed、plane 和草稿验证的概念前置；保留每条分支已有的机制、训练/读取成本、质量反侧与回退边界，不以共享参数或较小 cache 推断无损。草稿接受算法仍交给 Ch48，分页/placement/生命周期仍交给 Part V。

新补时序/shape 的定点依据：[Transformers 官方 How caching works](https://huggingface.co/docs/transformers/cache_explanation)，当前输入 Query、past/current K/V 和生成循环；loop/plane 与验证块定义核 [2610.34436v2 §2/4](https://arxiv.org/html/2610.34436v2)；seed 是 prologue 后初始表示，核 [2610.33360v1 §2.1](https://arxiv.org/html/2610.33360v1)。这里只核新增解释所需原件，不声称重新审阅全部旧论文、版本、实验证据或实现。

## 保全与验证边界

以本轮快照 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/19-kv-cache.md` 为可恢复基线（初始 SHA `8aab6addc7154fc3a1a5bb0ccf956de0c3d4e3e232d92f1b37e80025b23c1e23`）。相对此基线只改六个旧段落，均为重算适用边界、输入/输出时序或研究术语前置，并增加相应推导；不删除原有机制。旧19个代码/公式围栏块均原样存在，11个 source-family marker 全保留，所有旧 URL 全保留；旧 Review notes 在移除唯一新增官方来源条目后逐字等同基线。

已实际读回修改段落及其前后接缝；复读容量到执行/复杂度完整单元、研究区后半至交接、自检与小结。限定 `git diff --check` 通过；围栏成对；本章无本地 Markdown 目标链接，旧外部 URL 保全。快照 diff 为预期差异（`diff` 返回1只表示有差异），Git index 中已有其他修改不作为本轮无损或完成证据。未运行模型、backend 或 benchmark，不授任何 runtime/性能验收。

最终本章382行，SHA256 `1e0b7b1dd9f5331b09b32f6349da1133b88e3ad87885e82f729a274fa1c15975`。上一轮完整原稿缺失，因此只确认相对本轮可读快照的内容保全，不宣称首轮全量无损。未改共享 State/todo/plan、其他章节或报告；未 stage/commit/push。
