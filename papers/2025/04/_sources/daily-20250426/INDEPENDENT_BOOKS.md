# 2025-04-26 两处 Books 独立 PRE

复核者：Feynman，非本日作者，也未写这两个拟段。仅就 [BOOKS_PRE.md](BOOKS_PRE.md) 的两段、唯一 owner、实际插位、上下肩和相关精确 v1 作写前复核。沿用本日 04-25 北京窗口已确认的题目归属，不重跑日报、其余候选或其它日期。不授共享写权，不签实际写入、POST 或日级。

## Sailor，Ch36：原拟文逐字 PRE 通过

**通过范围**：[BOOKS_PRE.md 第 9 行](BOOKS_PRE.md#L9) 原样一段（包括唯一拟新增的 `SF-2025-ARXIV-2504-17096` inline marker），去掉 blockquote 前缀和末尾换行的本段 SHA-256 为 `6769585b395bd1a2dd4ef99e963efa16646afaf1c18ddd968185817ddc67383c`。拟写在 [Ch36 `TRAIN-DISTRIBUTED-TRAINING` L2454](../../../../../books/part-04-training-system/36-distributed-training.md#L2454) 与 [L2456](../../../../../books/part-04-training-system/36-distributed-training.md#L2456) 之间，不改该小节已有段、marker 或后续标题。当前整章 SHA-256 为 `d8bc0a86ca1bc0426fa46f4d1a87084103054cc36e64e293146bd3637f94be2b`，与拟稿一致。

- **逐句证据**：[v1 §4.2.1](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS1) 的 H1/H5 是节点内 TP、同一 stage 的 DP 不跨地域、PP 可以跨地域；跨区 stage 边上传的是前向激活和反向激活梯度，不是跨站局部权重 delta。H6 折并区内可用区仅为搜索启发式，不证明区内链路等速。固定的是用户给定的 global batch 和同步更新合同，不从分配变化证明 bitwise 相同、数据顺序自动保真或收敛轮数恒定。
- **代价与反侧**：[v1 §§4.2.3、4.3](https://arxiv.org/html/2504.17096v1#S4.SS2.SSS3) 支持按 GPU 检峰值并按实际瓶颈复算候选预算，区分同步、更新、通信与慢流水；不是全局最优或实测跨区提速。§5.1/Fig. 6 的 4.5% 只是一套异构实机上的 OPT-350M 平均估时误差，§5.2 的更多／更便宜卡不是吞吐承诺。[§4.4](https://arxiv.org/html/2504.17096v1#S4.SS4) 确实会销毁组、重分片、建新组并从最近可用 checkpoint 恢复；不退出进程不等零停顿或零回滚。拟文保同区同步退路，不重复 Ch35 的恢复事务或 Ch37 的 TP 算子证明。
- **上下肩与比差**：L2452–2454 说明如何调整 local work、压缩与聚合，确实改变更新含义；原段补的是保持该含义、只换同步并行布置的替代分支，不复制 [L1740 通用规划器](../../../../../books/part-04-training-system/36-distributed-training.md#L1740)。L2456–2460 已切到 rollout/training 的有语义换角色，新段不把角色换位写成 Sailor 机制。两肩按行拼接、无末尾 LF 的 SHA-256 分别为 `938a68dab4886c380dd02d84a46604dcd6980321ccda4af11f43d4ff69bda4de`、`10dc2adde8dd88e52d5eebb6a09fc2be7ae2ced7c34e887e0fa4dc41fe1ef156`。

## Sparse Frontier，Ch22：插位通过，原拟文逐字 PRE 未通过

**须收窄原稿第 15 行，不改插位。** [Ch22 `MODEL-LONG-CONTEXT` L276–277](../../../../../books/part-02-model/22-long-context.md#L276) 的正文与 `SF-2026-ARXIV-2609-29245` 独立尾标之后、[L279](../../../../../books/part-02-model/22-long-context.md#L279)「若确实选择块内独立、查询再作全局读取」之前，适合补同阶段算量下的规模／留边选择；保两边正文和现有 marker。当前整章 SHA-256 为 `7694419cc5be01c832b49f78f21916094f8f287c36d82454d48987234fb4e38d`，与拟稿一致。左肩 L274–277 是不同关系任务对访问图的反侧，右肩 L279 才转向已选择块独立之后的切块和蒸馏；无需把阶段选型挪进训练 recipe。两肩按行拼接、无末尾 LF 的 SHA-256 为 `9786bdb64b196ea0485aaa42a33cf17eac58258e840856ca85c886fe2b6581a4`、`296488adf3d19f6f73e6177a0701f93791e38077f7261be0a8599a97404fabd6`。

- **为何不原样通过**：[v1 §4.1/Fig. 2](https://arxiv.org/html/2504.17768v1#S4.SS1) 是 BF16 Qwen2.5、batch 1 的九任务平均，Vertical-Slash prefill 与 Quest decode 分开；32K 的 7B/14B 等算量不相交，128K 观察到较大稀疏与较小稠密的交叉，但没有逐任务实测各自交点。[§4.3 的分任务对照](https://arxiv.org/html/2504.17768v1#S4.SS3)支持另验关系任务及质量退化，不能用均值交叉批准删边。直接判据是省掉的注意力计算能否抵消大模型多出的计算和选边开销，不是注意力必须占总计算多数。[Appendix D](https://arxiv.org/html/2504.17768v1#A4)分别计非随密度下降的项、注意力与选索引 FLOPs，decode 是**单个新 token**；把本段的“读取”改为“注意力计算”，避免把 KV 访存本身计成算术 FLOPs。§2.4 的 Quest 仍保存完整 KV，等 FLOPs 仍不等真实时延或费用。
- **建议逐字替换整段**（保原 marker、同一插位；待作者确认拟稿实际版本后再复核，不预签）：

> 验证访问图后，模型规模和可保留的注意力边也不是两个独立旋钮。在同一推理阶段比较总 FLOPs，要计入不随留边比例下降的投影、MLP 等计算，也要计入选边和实际注意力计算。较大模型即使能用更少的边达到任务质量门槛，也可能因这笔计算底价超出紧预算；如果省下的注意力计算足以抵消较大模型新增的计算与选边开销，较大模型配更稀访问图才可能在同算量下胜过较小的稠密模型。[有限等算量对照](https://arxiv.org/html/2504.17768v1#S4.SS1)中，输入长度和推理阶段会改变这两种选择的可比范围；[不同任务的反侧](https://arxiv.org/html/2504.17768v1#S4.SS3.SSS2)仍要另验，不能用平均分的交叉批准删掉跨文档关系边。少读不等于少驻留，等 FLOPs 不等于等时延或费用；实际选型还要对齐阶段、批形状、真实负载和任务质量门槛，失配时保留较密读取或原模型。<!-- source-family:SF-2025-ARXIV-2504-17768 -->

本次读取时两个拟新增 source-family marker 在 Books 均无现有实例；两处是书稿快照上的 PRE 结论，不替代落盘后对全文、两肩、唯一 marker 和限定 diff 的验证。

## Sailor，Ch36：实际 POST 通过

非写者 Feynman 本轮实际顺读 [新增 L2456](../../../../../books/part-04-training-system/36-distributed-training.md#L2456)、[左肩 L2452](../../../../../books/part-04-training-system/36-distributed-training.md#L2452) 与[右肩 L2458](../../../../../books/part-04-training-system/36-distributed-training.md#L2458)（L2458–2462）。新增与批准的 [BOOKS_PRE.md L9](BOOKS_PRE.md#L9) 去掉引用前缀后逐字一致，单段 SHA-256 `6769585b395bd1a2dd4ef99e963efa16646afaf1c18ddd968185817ddc67383c`。左／右肩分别仍为 `938a68dab4886c380dd02d84a46604dcd6980321ccda4af11f43d4ff69bda4de`、`10dc2adde8dd88e52d5eebb6a09fc2be7ae2ced7c34e887e0fa4dc41fe1ef156`。全 Books 只在 L2456 有一处 `SF-2025-ARXIV-2504-17096`。

写后整章 SHA-256 `81f0ee2957ed77e93065c88ee07dcfaf70a95d42d3a27ef1a08b53090bf8cc97`。在内存中仅移除 L2456 及紧跟的空行 L2457，精确恢复 PRE 整章 `d8bc0a86ca1bc0426fa46f4d1a87084103054cc36e64e293146bd3637f94be2b`，证明对该快照之外的原有内容无改动；未在磁盘移除任何内容。该章 `git diff HEAD --check` 无输出，返回 0。实稿保固定同步语义、同阶段区内 DP／节点内 TP、跨区 PP 的窄对照；[v1 §4.4](https://arxiv.org/html/2504.17096v1#S4.SS4) 再核确认重分片、重建组、从 checkpoint 恢复，不把进程留存当零停顿。可同步此项已整合，不代日级。

## Sparse Frontier，Ch22：修订稿逐字 PRE 通过

作者已同步的 [BOOKS_PRE.md L15](BOOKS_PRE.md#L15) 与上轮完整替代文本逐字节相同（含两个原件链接与 inline marker），去引用前缀和末尾 LF 的拟段 SHA-256 `5c4c27e7ad56e5988ecab645a57e90e93e5798d0ddc392c878345743211b13c2`。逐句回读通过：同一阶段分别计底价、索引与实际注意力计算，不以注意力占多数作为必要条件；[Fig. 2](https://arxiv.org/html/2504.17768v1#S4.SS1) 的跨阶段／长度可比范围与[分任务反侧](https://arxiv.org/html/2504.17768v1#S4.SS3.SSS2)分开，[Appendix D](https://arxiv.org/html/2504.17768v1#A4) 的算术分母不等 KV 访存、驻留或实际费用。修订消除了原稿两个外推点，未引入新主张。

重读 [Ch22 左肩 L274–277](../../../../../books/part-02-model/22-long-context.md#L274) 与[右肩 L279](../../../../../books/part-02-model/22-long-context.md#L279)，两处 SHA-256 仍为 `9786bdb64b196ea0485aaa42a33cf17eac58258e840856ca85c886fe2b6581a4`、`296488adf3d19f6f73e6177a0701f93791e38077f7261be0a8599a97404fabd6`；整章仍是 `7694419cc5be01c832b49f78f21916094f8f287c36d82454d48987234fb4e38d`，Books 内没有新 marker。**可以由协调作者只把审过的 L15 原样写入这一个位置**：保留旧独立尾标后、右肩「若确实选择块内独立」之前的两个分段边界，不改两肩或其它内容。此为 PRE，尚未落盘，不签 POST。

## Sparse Frontier，Ch22：实际 POST 通过

非写者 Feynman 实际顺读 [Ch22 新增 L279](../../../../../books/part-02-model/22-long-context.md#L279)、[左肩 L274–277](../../../../../books/part-02-model/22-long-context.md#L274) 与[右肩 L281](../../../../../books/part-02-model/22-long-context.md#L281)。实稿与批准的 [BOOKS_PRE.md L15](BOOKS_PRE.md#L15) 去引用前缀后逐字节一致（含两处原件链接和 inline marker），单段无末尾 LF 的 SHA-256 为 `5c4c27e7ad56e5988ecab645a57e90e93e5798d0ddc392c878345743211b13c2`。全 Books 只有该段一处 `SF-2025-ARXIV-2504-17768`。左、右两肩 SHA-256 仍为 `9786bdb64b196ea0485aaa42a33cf17eac58258e840856ca85c886fe2b6581a4`、`296488adf3d19f6f73e6177a0701f93791e38077f7261be0a8599a97404fabd6`。

整章写后 SHA-256 为 `b80dfc75f6619331f2448c9ea747eddb637e71d3ab5265fa6536768313e06836`。在内存中只移除新增 L279 与紧跟的空行 L280，整章精确恢复批准前的 `7694419cc5be01c832b49f78f21916094f8f287c36d82454d48987234fb4e38d`；没有在磁盘改章。限定 Ch22 的 `git diff HEAD --check` 通过。实稿保同阶段算量、选边开销、逐任务质量和驻留／时延分别验收；上文访问图的关系任务反侧与下文已选分块后的适配仍自然交接。可同步本项实际整合，不代日级。

## UCCL，Ch36：原拟稿逐字 PRE 通过

非写者 Feynman 独立核准 [BOOKS_PRE.md L21](BOOKS_PRE.md#L21) 原样一段（含 inline marker）。去引用前缀及末尾 LF 的段落 SHA-256 为 `0625dbc2b9e36e81e2764a17dcd0455871da53a64ddb22b02a61a017fdccf82e`。唯一 owner `TRAIN-DISTRIBUTED-TRAINING`；协调者持有该窄写位。只可插入 [Ch36 L435](../../../../../books/part-04-training-system/36-distributed-training.md#L435) 交换机反馈段之后、[L437](../../../../../books/part-04-training-system/36-distributed-training.md#L437) MPI/NCCL/UCX/UCC/NIXL 标题之前。当前 Ch36 SHA-256 `81f0ee2957ed77e93065c88ee07dcfaf70a95d42d3a27ef1a08b53090bf8cc97`（含 Sailor 已签段），与提案吻合；全 Books 尚无 `SF-2025-ARXIV-2504-17307`，限定 Ch36 的 `git diff HEAD --check` 通过。

- **逐字边界**：[v1 §3.1 / Table 1](https://arxiv.org/html/2504.17307v1#S3.SS1) 对适用 RNIC 分离 CPU 控制与 GPU payload DMA。CPU 做拥塞控制与选路，UC/UD 由软件承担传输可靠性，论文的 RC 分支关闭硬件拥塞控制但可靠性仍由 NIC 负责；“不绕经主存”只指该 RDMA payload 路径，不排除 UD 的 GPU 重组，也不涵盖非 RDMA。按[§3.3](https://arxiv.org/html/2504.17307v1#S3.SS3)，UC/RC 同路径多包的分段与重组由 NIC 卸载，主机按块降低决策频次，牺牲部分控制粒度；UD 批量 posting 不等取得该 NIC 分段能力。两者都不改上层 collective 应满足的完成合同，且不把 transport ACK/CQE 当作 GPU 已可读或 collective 已完成。
- **实验限定**：[v1 §6.1 Fig. 6](https://arxiv.org/html/2504.17307v1#S6.SS1) 同一 EFA / NCCL-tests / NVLink+SHM 关闭对 SRD，大消息 All-to-All 有收益而 ≥256 MB AllReduce 不同向；配置、算子与消息段的限定不能省。§6.2 有另做的有限 ResNet 训练与 trace 仿真，不能从 collective 微基准直接推完整训练倍率。拟文保 CPU、队列、反馈延迟与完成时间的成本轴，也保硬件传输路径作为回退。
- **实际两肩**：L429–435 从 NIC 卸载讲到 switch feedback，新增段补不能改 switch／缺可编程 NIC 时的 host 稳态控制，接入 L437 的抽象层说明；不重复 [L592–594](../../../../../books/part-04-training-system/36-distributed-training.md#L592) 的 CPU proxy 推进、完成可见性和故障重连。直接肩 L435、L437 无末尾 LF 的 SHA-256 分别为 `edfbf4e648d4a001c533b3b9d68857664cd464e6ea42895cd47f4dc610fc74f3`、`cba92d998c8e955e6696228bb48d442b429c28ee080a8f0740b712c15bb764b5`；扩展两肩 L429–435、L437–447 分别为 `3b45513c359a09473a58e2cebf25ad4686aefc970fd5d968a0313837c088292f`、`c7c2b62d66729c9f5f29aef5e09f837a59badb038a404ac93e5ac3ce540a0438`，L592–594 另为 `86282a5658e883322b96e6765aca1e10d45270d17f4911730ddd0f930a3f12f3`。只准此段，不改肩、不动其他位置。尚未落盘，不签 POST 或日级。

## UCCL，Ch36：实际 POST 通过

非写者 Feynman 实际顺读 [Ch36 新增 L437](../../../../../books/part-04-training-system/36-distributed-training.md#L437)、[左肩 L435](../../../../../books/part-04-training-system/36-distributed-training.md#L435) 与[右肩 L439](../../../../../books/part-04-training-system/36-distributed-training.md#L439)。新增与批准的 [BOOKS_PRE.md L21](BOOKS_PRE.md#L21) 去引用前缀后逐字节一致，段落 SHA-256 仍为 `0625dbc2b9e36e81e2764a17dcd0455871da53a64ddb22b02a61a017fdccf82e`；全 Books 的 `SF-2025-ARXIV-2504-17307` 只在此段出现一次。直接肩 L435、L439、扩展两肩 L429–435、L439–449 及 CPU proxy 段 L594–596 的哈希均与 PRE 原值一致。实稿保主机控制／NIC payload、UC/UD 与 RC 可靠性分责、EFA 算子反侧和硬件退路，不挪动 collective 完成边界。

当前整章 SHA-256 `c95deed7c1ffc4614a12a882550ef241f9fea928d9a37161c9648e42da0e2c10`。在内存只移除新增段 L437 与尾空行 L438，精确恢复 UCCL 写前整章 `81f0ee2957ed77e93065c88ee07dcfaf70a95d42d3a27ef1a08b53090bf8cc97`；未在磁盘改章。限定 Ch36 的 `git diff HEAD --check` 通过。

**Sailor 保全**：[原已签段现为 L2458](../../../../../books/part-04-training-system/36-distributed-training.md#L2458)，原 L2456 只顺延两行。Sailor 段哈希仍为 `6769585b395bd1a2dd4ef99e963efa16646afaf1c18ddd968185817ddc67383c`，两肩现 L2454–2456、L2460–2464 的哈希仍等于其实际 POST 原值，专属 marker 仍只在该段一处。可同步 UCCL 已实际整合，不代日级。
