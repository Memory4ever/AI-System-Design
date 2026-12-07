# 2024-01-16 Daily：Books 实际写后复核

复核者：主对话，非以下 Books 写入者。2026-12-03，北京时间。重读 [写前回执](INDEPENDENT_BOOKS_PRE.md)、下列四处实文及其前后段，并与确版证据比对。四处均通过；未执行实现、没有复现实验，不代日级 §6。

| 采用对象 | 实际章节与前后衔接 | 不采用或回退 |
| --- | --- | --- |
| APAR | [Ch56 Iteration Scheduling](../../../../../books/part-05-inference-system/56-inference-scheduling.md#iteration-scheduling)，实际在 token budget 与跨轮进度之间，现有 Prefill/Decode/verification 仍是原 ready work，新增的是同请求声明了依赖的段。比对 [v1 §§2.2–2.4](https://arxiv.org/html/2401.06761v1#S2)，确有祖先读域、已就绪段与可回收的独占状态，不是一般 decoder 或草稿验证。 | 书稿未采用窄基准的数字和量级；[Table 1](https://arxiv.org/html/2401.06761v1#S3.T1) 排除 Coding/Extraction/Math，生成质量另测。状态、用户首收、段长尾不混，互有依赖时保依赖顺序/串行。 |
| Minuet + DCNv4 | [Ch54 目标层级流量](../../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)，预取例之后接索引与线程映射，下一段仍收束到容量、流量和关键路径一致核算。[Minuet 索引](https://arxiv.org/html/2401.06145v1#S5.SS1)与 [DCNv4 Table 10](https://arxiv.org/html/2401.06197v1#S4.T10)分别承担两种边界；后者固定 A100 80GB、FP32、batch 64、56×56×128、4 组，模块与 kernel 时间未混。 | 未把算子写成一条框架谱系；不从局部时延推 LLM 服务吞吐。若排序制备不能摊销或线程合并损失并行度，保直接查表或原映射。 |
| AboutMe | [Ch27 Quality filtering](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)，实际接保留率与来源分布，后续仍读监督质量与内容过滤。对照 [v1 §§2.1、3–4](https://arxiv.org/html/2401.06408v1#S4)，同站自述和被筛内容页是两种统计单位；同主题交叉是解释过滤差异的有限接口。 | 没有身份推断操作、训练公平保证或历史阈值。来源代理、配不上的 Unknown、覆盖和审计成本均保留。 |
| 稀疏检索语料定制词表 | [Ch76 索引重新验收](../../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)，接同词表的 SVDR 倒排复用，下一段继续多语词法视图。[v1 Tables 1、3](https://arxiv.org/html/2401.06703v1#S4.T3) 的固定 40 扩词比较与同 300K 放开上限反转分开，实际段落确实要求共同绑定词表、编码、扩词与索引。 | 无固定 vocab 推荐、逐请求 guarantee 或整体 RAG 提速；计重编码重建，质量或预算不合时保原配套索引/较紧扩词。 |

实际修订仅在上述既有章节，不新增知识节点。五篇来源落到四处，是有意的；每处保原路径的适用情形，再写新增分支与限制。
