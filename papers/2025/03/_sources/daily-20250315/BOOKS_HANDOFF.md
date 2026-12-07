# 03-15 Books 交接

[独立证据与窄 PRE](INDEPENDENT.md#三处狭窄-books-pre)已落。Ch36/56 [两处实际 POST 均通过](INDEPENDENT.md#ch36-与-ch56-实际写后复核)，均已整合并释放。04-04 Slow-Fast 已释放后，主协调明授 03-15 只写 #587 EPOC 原拟单段；已写入 Ch23，[独立实际 POST 通过](INDEPENDENT.md#ch23-epoc-实际写后复核)，已整合并释放本日 Ch23 窄写权。Gumiho 仍只报告、不写 Books。三处实际 POST 不代整日复核。

## Ch56：离线按模块设批量

- Owner：`INFER-SCHEDULING`。[实际段 §Expert 就绪](../../../../../books/part-05-inference-system/56-inference-scheduling.md#expert就绪状态可以驱动层内请求调度) 当前第 1196 行，标记 `SF-2025-ARXIV-2503-09716`。在 Bevy 标记后、标题「Ready Set 可以跨层，也可以下沉到 Device」前。左侧是小并发下先推进 ready request 暴露真实缺失，再为后继取权重；右侧是跨层交错 ready work。实际 POST 通过，写权释放；下引保留原 PRE 拟文，实盘按 PRE 补明 CPU 完整关键路径。

> 若目标是离线清空一批请求，而 attention 的 KV 与中间态使整模型 batch 放不大，可先用较小 attention 微批产生路由后的状态，再把多个微批的同层 expert 工作汇合，顺序执行专家并为下一份权重预留搬运窗口。[受限单 GPU 对照](https://arxiv.org/html/2503.09716v1#S4)改变的是积累和搬运粒度，不改专家路由。把 KV 留在 host 能换来更大的积累空间，却增加主存驻留、双向链路和等待；让 CPU 计算一部分 attention 仅在避免的 KV 搬运值回计算代价时有利，所测 DeepSeek-V2 路径就未启用它。分别验 attention 和 expert 的实际批宽、峰值驻留、加载与整批清空时间；低负载、显存足够或面向流式延迟时，仍保原请求批处理、常驻 KV 或按就绪取权重。离线吞吐不代线上排队和尾部验收。

## Ch36：把外层优化和跨副本通信分账

- Owner：`TRAIN-DISTRIBUTED-TRAINING`。[实际段 §局部更新](../../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) 当前第 1957 行，标记 `SF-2025-ARXIV-2503-09799`。在 `SF-2025-ARXIV-2509-10439` 后、SparseLoCo 锚前。左侧已覆盖联合调参；右侧拥有外动量及有损同步。实际 POST 通过，写权释放；下引保留原 PRE 拟文，实盘已将 M=1 收为无跨副本通信时的两层更新，不作单因素归因。

> 低频同步方案的收益应先拆开：保留局部步数和内外两层优化，只用一个副本检查外层更新本身，再增加副本看通信和局部轨迹带来的变化。即使训练 token 总数相同，更大全局 batch 也意味着更少串行更新，原先选出的内外超参或适用的副本数不能直接迁移。[受限 DiLoCo 对照](https://arxiv.org/html/2503.09799v1#S4)中，一些较大模型可在同 token 下容忍更大 batch，但四副本仍可能比原 DP 的验证损失高；跨站墙钟是模型，不是实测。把质量、训练 token、设备数、调参和真实同步全费放在同一对照中，失配时保原 DP、较少副本或缩短同步间隔，不把少同步轮数直接换成同质量净加速。

## Ch23：整图分区与区域内容分责

- Owner：`MULTIMODAL-REPRESENTATION`。[Ch23 实际第 916 行](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)在 T-REN（`SF-2026-ARXIV-2604-18573`）之后、「高维视觉 teacher 能读出语义」之前。独立 POST 实读确认整句、标点与链接按原 PRE，未改两侧或 Slow-Fast；只比较理解端全图分区，不归 Ch24 生成提交。实际整合通过，写权已释放。
- 整章 SHA-256：写前 `f0ed2994a26fed6612927e77563ca3f945fb1578f030f642245f2d1e72021588`；写后 `89b3896659a858a4579e905e13d44ed91b19ff6e87f0595139fa4367c4f3f2f9`。两肩 SHA-256（各含行末换行）写前写后一致：T-REN `ed40fcf53a2524697eedcfca7efb4aab8fa948294ad1c1a04745abcbc6d6eb77`；codec `c9cf5600761409d2ea409d188ecc51ad85c028d1925c21c6f1775d0f8838d98a`。新增段 `6ca4784f6a0ce9c6f1657b6d9f0edc370c47d0248b2aca7e081f2ba5c30fc4ba` 与下引正文一致（含段末换行、去引用标记）；移除该段及一个空行后整章与写前逐字节一致。

> 区域 token 也可以先决定整张图怎样分区，而不是让多个查询各自挑读区域。用一次边界预测得到概率面，再用阈值种子和分水岭把像素分给互不重叠的区域；对同一个区域分别汇聚内容特征，以及编码其框和框内形状。[受限修订 v3](https://arxiv.org/html/2402.14327v3#S3)的全覆盖只保证像素有归属，不保证细线、小字或区域内部结构仍可读。应分别验分割边界、同预算下的下游任务与 CPU 分区、特征处理及回读全费；阈值不合或任务依赖细节时仍保固定 patch、较细区域或原图，不从轻量边界网络或更短序列推出端到端加速。
