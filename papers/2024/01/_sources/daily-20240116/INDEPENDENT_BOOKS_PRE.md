# 2024-01-16 Daily：Books 写前决定

复核者：本对话主协调者，非原日报作者。按 ROADMAP、写作指南及具体 owner 和前后段核对，从 [1–9](INDEPENDENT_FIRST.md)、[10–19](INDEPENDENT_BATCH_10_19.md)、[20–31](INDEPENDENT_BATCH_20_31.md)、[32–44](INDEPENDENT_BATCH_32_44.md)复用独立证据。四处通过写前，实际发生的每处改动另需独立写后。

## 确有长期差额

- **APAR → `INFER-SCHEDULING` / [Ch56 Iteration Scheduling](../../../../../books/part-05-inference-system/56-inference-scheduling.md#iteration-scheduling)。** 在现有 ready work、每轮更新进度解释之后、跨轮进度前：当前书稿大多是多请求或单请求的 phase/chunk；应补“模型已经明确了同一请求的独立段时，段成为可并行的 ready work 与 KV 生命周期单位”。[首版 §§2.2–2.4、3.4–3.5](https://arxiv.org/html/2401.06761v1#S2)只在层次化训练/控制 token 约定和祖先可见性内成立。不是草稿验证，不使一般 decoder 按文字标题随意并行。祖先 KV 共享、末尾独占 KV 完成后回收、最后恢复线性输出；出现共享依赖、分支不平衡、流式交付仍有顺序或输出质量变化，就保串行/依赖齐备后生成。本稿 Table 1 的摊平对照排除了 Coding/Extraction/Math 三类，质量反退与状态计数用不同口径，不收入历史倍率。
- **Minuet + DCNv4 → `INFER-GPU-MEMORY` / [Ch54 带宽和流量](../../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)。** 在预取局部性之后、总结三类缓解之前，用一段说明即使程序需要相同的一组输入，“组织索引访问顺序”与“重映每线程工作和访存指令”是独立动作。[Minuet §5.1、§6.4](https://arxiv.org/html/2401.06145v1#S5.SS1)前者缩热查找窗口但需建表/排序；[DCNv4 Table 10](https://arxiv.org/html/2401.06197v1#S4)同 FP32 workload 中，减少重复读取后单核反从 1.45 到 1.53 ms，连续通道的向量化读写再是另一轴，不把这两个论文说成直接谱系。只允许必要的局部事实，留 layout、dtype、线程并行度、密度和全链费用，保直接查表和原线程映射。不得把修改 softmax 的模块比较混入局部 kernel。
- **AboutMe → `TRAIN-DATA` / [Ch27 Quality filtering](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)。** 当前已有保留率和源分布；新增只在原“删除前后各语言、领域、长度和来源”附近融合，先固定预筛池，分开被筛文档与分组来源单位，再按同题材交叉比较过滤前后保留率，区分构成变化与同主题内部差异。[v1 §2.1、§§3–4](https://arxiv.org/html/2401.06408v1#S3)比较的是同站配对的网页内容，不以归类为真实身份、不推出训练后的公平或阈值。计来源映射、覆盖不足和 independent 抽核；无法分群的留 Unknown。不要复制个人信息提取或范围外操作。
- **稀疏检索的语料定制词表 → `AGENT-RAG` / [Ch76 索引需重新验收](../../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)。** 接同词表二元倒排复用的 SVDR 段：词表改变可缩某些 posting 的访问，而文档扩词增加索引项，二者联合可反转延迟收益。[v1 Tables 1、3](https://arxiv.org/html/2401.06703v1#S4)固定扩词上限时 30K→300K 局部更快，但固定 300K 放开扩词可更慢。只提正交检验与索引版本（文档扩词、词表、checkpoint、倒排），计重编码重建、相关性和在线尾延迟；不套 CPU 点值、固定词表大小或全 RAG 的净收益。失配保旧索引或固定扩词约束。

## 不改书

- **MMVP：已有覆盖。** [Ch23 区分视觉写入与语言读取](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取)已把 encoder 可见、主干能读出和生成是否使用分离，要求匹配干预测量和原能力回归。CLIP 与 DINOv2 构造的对照是有限采样与融合反例，不证明唯一内部机制或等资源，留报告，不重复。
- **翻译评审：已有覆盖。** [Ch66 Reference 来源与支持](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-的来源与支持关系必须先被审查)已在“检查参考辅助时”分可见、显式比较、呈现位置，紧接着用固定原始输入和独立标签做辅助来源开关；它不把见到了证据当真的用过。WMT22 源文/参考交叉和分段/系统级反向只留报告，不改回归默认或删源。
- **#42 AffordanceLLM、#44 SCARIF：分别已有覆盖**，保 [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的预测热区到可执行状态、[Ch70](../../../../../books/part-06-ai-infrastructure/70-cost.md#unit-economics-与总需求反弹)的制造/运营同服务单位；两组历史数据不入书。MCSD 已由 Ch48 承接。**DFU** 暂不具备当窗归属结论，不授权 Books，也不将其泛泛并入生成章。
