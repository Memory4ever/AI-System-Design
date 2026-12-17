# 2023-11-08｜S-LoRA 与 LSS 独立 Books 写前复核

复核者：本对话，非 11-08 报告作者。只核 [§4 两项](../../08/README.md#4-证据与知识整合) 的确版、首公开归属和 current Books，不验收整日、不授权书稿修改。来源窗为北京时间 2023-11-07，UTC `[11-06T16:00Z, 11-07T16:00Z)`。按 [ROADMAP](../../../../../ROADMAP.md) 确认 owner；不改变候选日期。

## 日期与版本

- 重读 [发现记录](DISCOVERY.md) 和[固定原榜](https://web.archive.org/web/20231107152953id_/https://arxiv.org/list/cs/new)，解包 SHA-256 与作者记录的 `0814872320ccff1f38ff819a9c066d5d763f2e3abc688fe6e5a666632e0c0553` 一致。两 ID 在原件各出现一次且在 New：#527 S-LoRA、#139 LSS；榜头与同期 EST 时钟共同支持北京时间 11-07 的 arXiv 初稿。对应 DataCite `arxiv.content/findable` 登记旁证为 [S-LoRA](https://api.datacite.org/dois/10.48550/arxiv.2311.03285) 03:31:58Z、[LSS](https://api.datacite.org/dois/10.48550/arxiv.2311.02382) 03:09:34Z，不把登记或提交当实播时刻。
- [S-LoRA 版本史](https://arxiv.org/abs/2311.03285v1) 的 v1 是 11-06 17:26:17Z 提交，v2 虽在 11-07 06:59:33Z 提交，不能作为原榜第二项或用其改写 v1。固定 [LMSYS 作者页](https://www.lmsys.org/blog/2023-11-15-slora/) 标 11-15，是后续说明；[原文所链作者仓](https://github.com/S-LoRA/S-LoRA) 的当前 README 不给首次公开时钟；窗前默认分支请求 API 403、提交页 429，不记作无提交。v1 §8 指出 Punica 前作已做 base/adapter 分解，decode kernel 有在先来源，不据此否定或认定相同 Unified Paging。就固定来源未见更早同核心公开正文；不签全球首发、制品首发或现代库兼容。
- [LSS 版本史](https://arxiv.org/abs/2311.02382v1) 的 v1 是 11-04 11:38:53Z 提交，但原榜证初次 arXiv 公告在本窗；v2 提交于 11-08 17:04:27Z，未消费。已固定发现中的 2021 Transformer-LS 是另一研究，不是本稿早版；固定材料未给出另一可定时的同稿早公开原件。不为排除假想发布渠道扩搜。

## #527 S-LoRA：已有覆盖，不新增书段

- **确版命题。** [v1 §§3–5，图 2–3](https://arxiv.org/html/2311.03285v1#S5.SS1) 排除基座和瞬时 activation 后，给动态 adapter 与请求 KV 一个分配池；以 H 元素为页，相关 KV 的 S 行、LoRA 权重的 R 行分别消耗 S、R 页，可交错而不要求连续。请求 KV 沿序列增长并随请求回收；host 保留 adapter，GPU 副本由当前/后续批的使用与预取驱动。共池只改变容量分配，不代表两种状态共享内容、缓存键或回收时机；不为 v1 补未披露的完整引用/驱逐协议。分散页仍需专用 gather kernel，预取支付 H2D、驻留和失预测成本。
- **既有覆盖及唯一 owner。** [Ch54「多类 Cache 共享 HBM 时，Allocator 与 Router 必须共用一个 Contract」](../../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract) 已用 embedding/KV 论述静态比例与需求漂移；Rimuru 段已写不同类型共享池但有各自 page table、消费完成与回收门，MIRAGE 段已区分 host 权威的只读权重副本与活 KV（是否有等价副本、能否重算与剩余预算）。组合起来实质覆盖「同池容量、分开身份和生命周期」，而不是因为章节提到 adapter 就判重。唯一 owner 为 `INFER-GPU-MEMORY`。Ch47 [Prefix Sharing 与 CoW](../../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write) 处理含模型/adapter 身份与隔离的 **KV 内容**共享资格，不接多对象总池；共池不松动其复用条件，也不双写。
- **反侧与处置。** [v1 §§7.1–7.2、表 3/图 5、§7.5 图 9](https://arxiv.org/html/2311.03285v1#S7) 的 `no-unify-mem` 对照才直接指向池策略，`bmm` 同时取消共池和定制 kernel；S1/A100 80 GB、5 adapters 的 8.05 vs 2.04 req/s 对的是多进程、预合并的旧 vLLM-packed，2000 adapters 的 OOM 没有倍数分母，不是孤立共池或 Punica 对照。另一 S2/A10G 24 GB 的图 9 单 adapter 下预合并更快，是整条 adapter 执行路径的反例，不是反证两类型不能共池。保留这份历史实现与数值在报告，不借有限结果代写通用分配机制、无碎片、免费加载或生产尾延迟；无正文 diff 建议。

## #139 LSS：建议在 Ch37 加最小反例，不重写组拓扑

- **确版对象。** [v1 §3 Principles 2–4、图 2](https://arxiv.org/pdf/2311.02382v1#page=6) 的融合路径是先 all-gather **attention 输入片段**，再投影得到收齐的 K/V；Q、输出和 token loss 留在本地，输入 gather 的伴随是 backward reduce-scatter。并不是分别 all-gather 两份已投影的 K/V，也不因为输出不回拼就免参数同步。[§4 图 3](https://arxiv.org/pdf/2311.02382v1#page=7) 中同一序列的两个 rank 各存可学习绝对位置表的不同全局行：复制的普通权重在序列组归并该序列的不同 token 贡献，位置行不参加这项复制梯度归约；不同数据样本但持有同一位置行的 ranks 还要在其数据组归并。不是位置梯度完全不通信，不按本地行下标/shape 判断同一参数，也不推广到复制的位置表或无这张可学习表的 RoPE。
- **等效覆盖判断。** `TRAIN-TENSOR-PARALLEL` [Ch37「Sequence Parallel 与 Context Parallel 的边界」](../../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 已写序列块及 KV/上下文通信，另有 Striped Attention 的位置 ID/目标对齐与负载反例；这些都未讲「位置 ID 对齐」与「位置参数行同一复制身份」是两件事。[Ch40 的 rank grid 与归约域](../../../../../books/part-04-training-system/40-megatron.md#一个-64-gpu-rank-grid-小例子) 已给通用复制域判据及现代 Megatron **CP 不切权重**的 DP×CP 正例，[Ch39 的复制域](../../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner) 讲 optimizer/专家状态。这些全都保留；一般规则可推出 LSS 结果，但 Ch37 仍缺同一注意力层中有的参数跨序列组复制、有的位置行却分片的最小对照，不能以「已有 CP」判等效覆盖。
- **压力反侧。** [v1 §5、图 4 与表 3–5](https://arxiv.org/pdf/2311.02382v1#page=9) 的 enwik8/Summit V100 小模型，表 4 随 24→3456 GPU 将序列 348→50,112，161% 是作者弱扩展口径；图 4(a) 的 864 GPU、50,112 token 为 151%（两项均启用）/147%（只保 gradient averaging）/118%（两项都去掉），**没有**只开融合的第四格，不能隔离位置行这个例外的收益。图 4(c) 已报告 36→864 GPU 时通信份额 27%→40%；表 5 的亚线性长度设置下 864 GPU 的表格效率 72%、正文写 94%，保留冲突、不采用该点。装得下、数据等价、浮点逐位等价与通用加速均不是本段可承诺的事。
- **PRE 最小范围。** 建议仅在 Ch37 上述小节「ownership、collective 和适用 operator 不同」之后、现有因果负载例之前，加 2–3 句（不新设节）：给同序列两 rank 持不同位置行、另一数据副本复制相同行的例子，明确普通复制权重与位置行使用不同的归约集合；再说明本地 token-loss 的有效 token 分母与归约 sum/mean 必须一致（工程验收条件，非声称 v1 已验证变长/掩码）。引用 §4 图 3，必要时只链接 Ch40 的组定义；不改现代 CP、ring KV、optimizer 或 Striped 段，不纳容量与吞吐倍率。没有不同位置行的参数布局时仍按现有复制权重规则。由主对话决定并协调写入后才可另做独立 POST。

**交接。** S-LoRA 已有覆盖；LSS 只提上述位置行归约反例，同时将 v1 精确的 all-gather 对象反馈给报告作者。本轮只写此回执，不改报告、Books、索引、Learning State 或候选日期，不签 §6。

## #139 LSS｜独立 POST 通过

复核者：本对话，非 Ch37 新段写入者、非 11-08 报告作者。实读 [Ch37 当前小节](../../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 的 `SF-2023-ARXIV-2311-02382`（复核时第 282 行）、其直接上下段及 [11-08 §4 的 LSS 更正](../../08/README.md#lss-transformer-v1)。范围仅此书段和对应更正，不代整日验收。

- **书稿与覆盖。** 新段确在「ownership、collective 和适用 operator 不同」后、原 8-token 因果负载对照前。实际 diff 与早先尚未入索引的邻段一起显示；在内存中仅去除带该标记的一个自然段与随后的空行，重算出的 Git blob 为 PRE 时实测的 `4f8901d5a0795eb9eb74fdeb6062af6665694777`。因此既有 TP/SP/CP 定义、等分 query 的 10/26 对 16/20、Striped 的原位置 ID/mask 与精度边界、后续 LongVILA 均未被覆盖或删改。新增讲参数坐标，原对照仍讲计算负载，未改 Ch40 的组拓扑。
- **归约域。** [v1 §4/图 3](https://arxiv.org/pdf/2311.02382v1#page=7) 确区分同一序列的普通复制权重与按全局行分片的可学习绝对位置表。前者合并不同 token 片的贡献；不同全局位置的行不能按相同的本地行号做副本归约，跨数据副本的同一全局行仍要归并。书段保留复制的表按复制参数处理、没有该表的 RoPE 不套用；有效 token 分母与 sum/mean 对齐是采用条件，不冒称论文已验证 ragged/masked batch。没有把位置行例外写成普通参数或现代 CP 不用同步。
- **日报更正。** [v1 §3/图 2](https://arxiv.org/pdf/2311.02382v1#page=6) 对应实际 §4：融合路径先 all-gather attention 输入片段，再投影 K/V；Q、输出、token loss 留本地，输入 gather 的反向是 reduce-scatter。报告不再把融合路径说成直接收集已投影的 K/V；同序列不同位置行与跨数据同位置的边界也已明确。Fig. 4(a) 三个消融点仍未被写成完整四格，161% 仍限弱扩展；书段不采倍率，不由局部输出免回拼推出免梯度同步。

只通过此次 Ch37 实际整合及上述两处报告纠偏。S-LoRA 的「已有覆盖」不变；本轮未改书稿、报告、索引或 Learning State，不签 §6。
