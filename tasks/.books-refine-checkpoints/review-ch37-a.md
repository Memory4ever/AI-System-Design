# Ch37 第二轮独立语义复核

- 日期：2026-11-17；知识 owner：`TRAIN-TENSOR-PARALLEL`。
- 新章节独立上下文：重新完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，并读取 `docs/LEARNING_STATE.md` 顶部 1–8 行授权。不继承上一章论证或首轮收据结论，不读旧 review/作者收据/todo，不恢复 Research。
- 邻接只读 Ch36 `36-distributed-training.md` 2318–2357 正文收尾与 Ch38 `38-pipeline-parallel.md` 1–70 开篇。前者把单层容量留给 TP 的代数证明，后者再沿深度分 stage，接缝与本章 owner 一致；不授邻章通过。
- 本次只新增本收据，无正文修改；不改共享 State/todo、其他章或 Git index，不 stage/commit/push。

## 实读边界与独立语义判断

从第 1 行连续完整实读至第 369 行机制正文末尾，准确停在第 370 行 `## Review notes` 之前。实际有界批次为 1–137、138–261、262–369，无输出截断。370–390 行 notes 未作语义阅读，仅作全文件字节保全检查。

本章以“随机切权重文件不定义算子”引出输入、输出与下一 consumer 的 layout，列切分的 feature slices 与行切分的 partial sums 分别对应拼接与求和，再用 shape 和数值例子把二者落实。Bias 只加一次、非线性不得任意穿越求和、gated MLP 同索引分片，均位于需要这些前提的位置。

后续用同一布局推导 column 的 `dW_i=X^T G_i` 与求和 `dX`、row 的局部 `dW_i/dX_i`，并明确 replicated logical gradient 不重复计数；由此接到每卡 GEMM/参数近似 1/p、未缩小的 residual/buffer 与高频 collective，容量和吞吐不被混同。Attention 的 head/GQA 限制、TP degree、SP/CP 边界没有静默泛化到任意 checkpoint。

后半继续从 consumer 的最小数学需求而非论文名称组织：RMS 的每向量全局平方和、不具备独立 state 的算子不能盲切、低秩层边界与 Norm 同步、不规则 tiles 的事件依赖，最终回到 layout conversion、forward/backward/optimizer 验证和浮点归约树。SSM inference 的证据没有被扩为训练正确性，通信量下降也没有被写成净速度或质量必升。Ch36→单层代数→Ch38 深度分片的递进可自然顺读。

已手工核对矩阵分解、反向维度、bias/非线性和 RMS 充分统计量的推理；只读算术复算印出的 `X=[1,2]`、`W=[[1,3],[2,4]]` 得 `[5,11]`，row partials 相加一致；非线性反例两侧确为 1 与 3。算术/格式脚本不作为语义验收的替代。

未发现本轮必须修复的具体推导、前置或接缝问题，因此不为制造差额改写有效正文。本轮也不重审全部既有论文，未产生需定点 primary 核验的新技术结论。

## 快照与保全证据

- 写前私有全章快照：`/private/tmp/books-ch37-independent-UGw1cp/37-before.md`。
- 快照与当前章 SHA256 均为 `519c409691c9db91673c4ed9a099abe0dbd7dcf038de4365248a123821365c0e`，27721 bytes，390 行。
- 实际执行快照→当前章完整 `diff -u`：exit 0，输出为空；全章逐字节比较为 true。正文零差额不是基于旧收据的通过判断。
- 因全章字节相同，全部 13 个 HTML comments/markers、9 次 URL、32 个 fence markers 均保全，370 行起 notes 尾部 3358 bytes 也完全未变。正文没有相对 Markdown 链接。
- `git diff --check -- books/part-04-training-system/37-tensor-parallel.md` exit 0；收据保存后再对章与收据联合检查并实际读回本收据。
- 进入时章节为已有 staged `M `；本轮保留其原样，不改 index，不把此前 staged 内容算成本轮修改。

结论：本章 1–369 行机制正文的本轮独立连续语义复核完成，无必要正文改动；不宣称旧 notes、全部旧论文、邻章或全书已通过。
