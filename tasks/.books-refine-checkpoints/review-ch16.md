# Ch16 独立语义实读收据

## 范围与结论

本轮仅 own `MODEL-FFN`：[Ch16 Feed Forward / MLP](../../books/part-02-model/16-feed-forward-mlp.md) 与本收据。未读取作者或前序审阅收据来形成判断，未恢复 Research；未修改其他章节、共享 State、todo、plan 或 index。

已完整实读本章 1–583 行：从章首问题、两层 FFN、扩维与逐位置例子、activation/SwiGLU、参数/FLOPs/GEMM，到非线性参数化、容量/训练路径、稀疏执行、知识关联/干预/编辑、MoE、运行时权重与工程边界，以及自检、小结和全部 Review notes。相邻接缝定点读 Ch15 451–485 行（主文收束）及 Ch17 1–125 行（Residual/Norm 与 layer 接口）。先完整读取当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 仅用于确认当前 Books 复核授权，不继承过去研究验收结论。

本章主链能够顺读：上下文路由之后仍需逐位置容量 → up/activation/down 的 shape 与局部展开 → gated 乘法及同预算代价 → GEMM 与 phase 工作点 → 参数化、训练、稀疏和知识干预的不同合同 → Ch17 接手可堆叠 layer。研究段落多数已解释改变的算子/状态、成本、失败条件及原 dense/gated 路径的保留条件，不只是论文结论加免责声明；没有据新颖性重写或删减这些有效论证。

## 必要窄修

1. §只有 Attention 会缺少什么：补清“给定 attention weights 时对 Value 线性”与“Self-Attention 整体已对输入非线性”的区别，避免将 FFN 的必要性误讲成 Attention 缺少一切非线性。依据为已有 Ch14 的 Q/K、softmax、Value 公式，不增研究结论。
2. §GLU 与 SwiGLU：将 `SwiGLU(X) = ...` 明确标为中间响应 `A = ...`，与同节 `Y=A W_down`、`[B,T,d_ff]` / `[B,T,d_model]` 区分一致；运算未改变。
3. §静态内容与动态上下文分责：就近定义表成本 `V*d_ff*L` 中的词表大小 V 与采用该表的层数 L，避免未声明符号。
4. §从候选提名到实际干预：将论文实现取向的 down-projection“列”改为输出向量，并按本章 `W_down [d_ff,d_model]` 的约定明确为行 `W_down[j,:]`，与 reader/writer 推导统一。

这些均为现有模型公式和本章接口的澄清，不更改历史论文实验、版本、数字或事实判断，未开展旧论文/版本全面重审。

## 写后验证与保全边界

已实际读回每个修改单元及直接两侧，连读章首至两层展开、完整 gate 公式、STEM 两段、reader/writer 至提名段，以及本章收尾与相邻章节交接。限定 `git diff --check -- books/part-02-model/16-feed-forward-mlp.md` 通过。相对于本轮快照仅四处局部、五行替换；完整 diff 已读。

静态检查：48 条 fence 构成 24 个完整代码块；其中唯一差异是 SwiGLU 中间结果变量重命名，其余代码块逐字保留。全部标题、HTML 注释/source markers、Review notes 与快照逐字一致；62 个 Markdown 链接的原 URL 均未改动，本章没有本地 Markdown 目标。链接检查不冒称联网逐一验证外部源站可达。尝试 Node 检查时环境无 node，随后以只读 Python 检查完成上述内容。

基线：`/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-02-model/16-feed-forward-mlp.md`，SHA-256 `29e5eb9ec67d85282885eb676197dcae4be70201b0657f0e163eae4c447568e8`；开工时本章与该快照字节核同。当前章 SHA-256 `6599fcef8a86afe23d7e7fbbcd15d92fc2f9ebd9e4997d7bfe8a049bb04d92ac`。

保全证明只覆盖本轮快照之后：首轮完整原稿已失，不能据此宣布相对首轮原稿全无损，也不把目录、数量或 fence 检查当作语义保全证明。运行前既有 staged/unstaged 改动均保留，未 stage、commit、push。本文所称完成仅指 Ch16 的本轮独立语义实读与上述窄修，不授全书通过或实验复现。
