# Ch43 第二轮独立语义复核

日期2026-11-17，owner `INFER-PREFILL`。root换章完整重读AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State仅顶部Books授权；邻接实际读Ch42正文379–399与Ch44开篇1–55。不继承前章或旧收据的通过结论，不恢复研究队列。

## 连续实读与判断

全部机制正文1–526实际连续读完，批次1–150、151–265、266–385、386–526均未截断；527是真正Review notes。旧来源尾只机械保全，未冒充全量来源再审。

本章已把已知输入的causal并行推到逐层KV和首token边界，再从shape、复杂度与TTFT区分计算量/调度/首token交付。`y1`已采样不等其KV已建立，4-token两chunk的3+7=10可见pair例子解释了chunking不删除数学工作。权重移动、packing、数据放置在近似分支之前；输入缩短、map复用、support选择、跨层共享、跳层/预测KV、永久裁剪各自明确改变对象，不混用精确执行合同。

Sparse mass的局部界 `2 M_v ε` 仅用于真实dense mass与有界value，proxy与后层误差被分开。Union是否保各query mask、selector因果域、低精度与shape、跨层index失效及可观测fallback均有机制解释，不把“可以回退”当运行时真值oracle。视觉剪枝保完整encoder成本与位置/来源映射，最后质量验收与精确执行数值验收分开，收尾自然交给未知输出token的Decode。

未发现本轮必须修复的具体前置/推导/接缝问题，因此不强造正文diff。既有实现与论文没有新变化断言，未为本次语义复核扩成全量在线重审或性能复现。

## 保全与检查

- 只读快照 `/private/tmp/books-ch43-independent-30EEAd/43-before.md`，在任何编辑之前保存；本章本轮未编辑。
- baseline/final SHA256同为 `91e588a9a6e4acca545f5cb1c366832d54a92cf727f45a23fd263bf0b6bea12d`，70837 bytes、628行，全文逐字节相同。
- 全部39个comments/markers、43个URL、30个围栏行及13864 bytes Notes尾原样。所有相对本地链接目标存在。
- scoped `git diff --check` 通过；仅新增本收据，不stage/commit/push，不修改原暂存状态。

结论仅覆盖本章全机制正文独立语义阅读及本轮保全，不授邻章、所有旧论文或首轮缺失原稿通过。
