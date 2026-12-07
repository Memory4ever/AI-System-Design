# 2025-03-22 Daily：Books 交接

## VidKV

状态：[独立 PRE](INDEPENDENT.md#首批正式证据和-ch45-写前复核)与[独立实际 POST](INDEPENDENT.md#vidkv-实际-books-写后复核)均已通过，整合生效，Ch45 的本项窄写权限已释放。唯一 owner `INFER-KV-CACHE`：[Ch45 / Inner-dimension Grouping](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)。未写 `MODEL-KV-CACHE`。下保留原 PRE 和真实写后交接，不作日级签收。

拟仅插一段。左肩是当前「这条路线交换的是带宽、scale metadata 与误差分布，不是免费的 bit reduction」段（含结尾「evaluation 必须同时绑定最终质量、effective bits、page/layout、硬件与完整 attention latency」）及紧跟的 `SF-2026-ARXIV-2602-23200` 标记；右肩是「量化误差即使在 key 上近似零均值，也不保证经过 softmax 后没有方向性偏移」段。保存时若原来两肩有并行变更，先核冲突，不扩大范围。

完整候选段：

> 同一名义位宽也不固定 Value 应按哪个轴分组。按 token 分组可以稳住单行的动态范围，但视觉 token 沿时间和空间堆叠后，某些模型的 Value 沿同一通道反而更平稳。[VidKV 的有限对照](https://arxiv.org/html/2503.16257v1#S5.T3)在两个 7B 视频模型中均固定 Key 侧按通道 2-bit，把 Value 从按 token 改成按通道 2-bit，VATEX CIDEr 上升；并非每项都超过 FP16，进一步压到名义 K1.5/V1.58 时两模型 CIDEr 都退，保护部分视觉 token 只追回一部分。应按模型、输入模态和任务，在同名义位宽与同实际字节两种口径下验候选轴，另验真实消费内核。FFT/逆变换、尺度、选择索引、打包和高精度残余都计费；名义位宽和质量表不能签发峰值显存或端到端收益。代价或任务质量不合时，保已验的 per-token、较高位宽或原 KV。<!-- source-family:SF-2025-ARXIV-2503-16257 -->

## 实际写后交接

- 唯一新增段在 [Ch45 量化分组锚点](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)下，从「同一名义位宽也不固定 Value 应按哪个轴分组」开始，以 `SF-2025-ARXIV-2503-16257` 收束。保 [Table 3](https://arxiv.org/html/2503.16257v1#S5.T3) 的双模型 2-bit 轴反例和低位宽 CIDEr 退步；实加 [Table 1](https://arxiv.org/html/2503.16257v1#S3.T1) 的 LLaVA-OV-7B group-32 模拟同 K1.5/V1.58、换 V 轴 MovieChat 47.08→13.76，明确联合检验轴与位宽，不证明显存、内核或端到端收益。
- 写前 Ch45 全文件 SHA-256 `ee67b286b5106c128947b17c42b0f510a7073c0f11af6a41a92f2ecf88ef7311`；写后 `132e7b32b9e43b6c1ae893964b8069c2d491b70cd6579fefb6230ce4b8eb7545`。与写前快照的整文件 diff 只有一段及分隔空行。左肩「这条路线交换的是带宽、scale metadata 与误差分布」整段及 `SF-2026-ARXIV-2602-23200` 标记、右肩「量化误差即使在 key 上近似零均值」整段及其标记均逐字未变。非作者实际回读两肩、唯一段并独立复算双 hash，已 POST 通过；本日该处不再写。
- 上节为已关闭的 VidKV，不重核。以下是另一家族的独立写前请求，不承接 Ch45 权限。

## ATTENTION2D

状态：已整合。经[独立 PRE](INDEPENDENT.md#attention2d-正式证据与-ch36-写前核准)和唯一章位授权实写一段；[独立实际 POST](INDEPENDENT.md#attention2d-实际-books-写后复核)已通过，本次窄位写权已释放。唯一 owner `TRAIN-DISTRIBUTED-TRAINING` [Ch36 序列切分](../../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)。

授权仅插一段，左肩为「当一个环不足以利用可用通信通路时，还可以保留局部Query……」整段及 `SF-2025-ARXIV-2509-26541` 标记；右肩为「分块归并还需要一份数值与写入合同……」整段（`SF-2026-MAGIATTENTION-117-118`）。原 PRE 全段如下，与实写逐字相同：

> 多条环仍可保住本地 Query；当 Q 和 K/V 都长时，还可以把同一 attention head 的两条 token 轴同时分片，让一个设备只算 `(Q片, KV片)` 的交点。[ATTENTION2D 的有限分支](https://arxiv.org/html/2503.15758v1#S3)在行内聚 Q、列内聚 K/V，按原因果范围计算局部块，再把每个 query 的最大值、归一分母和加权值分子统一尺度后合并，并行归约回原 query 分片；反向重算依然按行归并 `dQ`、按列归并 `dK/dV`，不能把前向输出分片直接当梯度归属。方形网格与等宽口径下，每 rank 的单样本、单层、单头交换主项随 `NH/√P` 增长（`N` 为序列长度、`H` 为头维、`P` 为参与设备数）；它不等整个网络字节或完整训练步时长。换布局、临时缓冲、归约与反向重算仍付费。有限集群里，流水方案因阶梯 mask 需多次调用并缺少拓扑感知优化，未总胜非流水；单流水级的优势也不代全模型。应逐布局验因果位置、全局归一、空块、输出与梯度以及整步费用；拓扑、内存或净收益不合时，保留成熟的一维环或已验 collective。<!-- source-family:SF-2025-ARXIV-2503-15758 -->

### ATTENTION2D 实际写后交接

- [实际新增段](../../../../../books/part-04-training-system/36-distributed-training.md#L844)与已准 PRE 全文逐字一致；`SF-2025-ARXIV-2503-15758` 唯一。增量为一段及分隔空行（两行新增、零删除），位于多环标记后、MagiAttention 段前；两肩和其余全文字节未变，index 未动。
- Ch36 写前 SHA-256 `636b8438b9131d89b942dc9c6f6ccb590e33f3fc7b2673b32eaa65c1f84b2bd7`；本次单段保存后即刻 `0e93428749ef6304abbce3399de2d910d57ca223d4aed730fc33ae14cad06e18`；新增段含末尾 LF `6c9f8ebe2b376fd8f792976f6aa826abc91781869ec2b6a6cc0b0b7cdcb30052`。用写前快照按授权区间重建当时写后全文，逐字比对通过。
- 交接时另见远处 EDiT 并行增量，未改动或回退；当时工作树 SHA-256 `0e4bfc5a48c6a279c76a72aa2879f311c5e4a716accadaadad385abec1015bd0`，只从内存中的当时文本去掉本项段及空行得到 `6a908435d9db1d966e7aae739002631170fad60db113ca9ab728fcdecac1dfc7`。不同作者已回读实际段和两肩并确认该投影，未将 EDiT 计入本项；记录的哈希是交接快照，不要求章全文保持不变。此回执不签整日。
