# 2025-08-23 作者必要证据

窗口：2025-08-22 BJT。准入见 [独立回执](INDEPENDENT_ENTRY_20261123.md)。本附件记录固定版本与有限主张；不替非作者 Evidence、Books PRE/POST 或 DAY。

### #64 Shifted Speculative Sampling

- [v1 §3.1–3.2、算法 1、Theorem 1](https://arxiv.org/html/2508.15044v1#S3)；[附录 B.2](https://arxiv.org/html/2508.15044v1#A2.SS2) 实证代数将 `reference target / SFT draft` 等同于 `理想 shifted target / shifted draft`；然后接受质量加拒绝时的正残差，才等于归一的理想 shifted target。接受判据、拒绝补项都换；全收不做原目标 bonus。等式要求 draft 比值转移后确实表出对该 target 的正确、归一化的偏好倾斜；不同基座的归一常数不能默认相同，实测未验证实际 DPO draft 对所有前缀都满足该等式。它有意改变原 target 分布，不是无损加速，也不是保留安全属性的证据。
- [v1 表 4](https://arxiv.org/html/2508.15044v1#A3.T4)：OPT-6.7B，BoN-5→SSS 的平均每响应 22.7→7.8 s、目标前向 640→115；Llama-3-8B 上 SSS 对标准 SD 为 10.7 vs 7.6 s。不采用未分离良性人口的汇总奖励作质量证据；调用数是代理，实测秒数也不替线上负载。没有读用例或复现。
- Books 初判：`INFER-SPECULATIVE-DECODING` / Ch48 `在 sampling 中` 的原目标分布与正残差段（L88–110）。保留原无损合同，另有改变消费目标的受限例；但跨基座密度比/归一关系未被原实验闭合，先仅报告，不写近似比值为可部署机制。

### #137 SparK

- [v1 §4.2–4.3](https://arxiv.org/html/2508.15212v1#S4.SS2)：prefill 末观察窗均值 query 给每 token/head 的 K 通道评分，保高分条目与位置 mask；保存统计侧信息。decode 用统计值生成被删位置的近似分数，再由观测 query 换回 K 的近似值；默认用被删分数均值，不恢复原 K。§4.2 忽略的交叉项依赖低相关近似；未来 query 改变不受这一 proxy 保证。[附录 D](https://arxiv.org/html/2508.15212v1#A4) 的 V 范数裁剪是另一个分支，不移植默认 K 证据。
- [v1 表 2](https://arxiv.org/html/2508.15212v1#S4.T2)：Llama-3.1-8B-Instruct、16K RULER、同 20% token cache budget、SnapKV 为 80.18；同 K 裁剪率 0.8，ThinK 3.03、SparK 77.51。既不等于完整缓存 93.36，也不保证同字节；mask、统计、临时展开、重构读写均计费。[附录 C/E](https://arxiv.org/html/2508.15212v1#A3) 是 batch=1、PyTorch/FlashAttention 台架；作者列 TTFT 增加以及 ≤4k 可能费用大于收益。不把长文 decode throughput 外推成全请求加速或专用稀疏核实证。
- Books 整合：`INFER-KV-CACHE` [Ch45 正文](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#spark-key-channel-reconstruction)只纳同 token/位置的直接窄点积与有损补值，质量/TTFT 决定退回路径；[实际 POST](INDEPENDENT_EVIDENCE_POST_20261123.md)通过。

### #164 Deep Think with Confidence

- [v1 §3](https://arxiv.org/html/2508.15260v1#S3)：滑窗组置信度供两类独立消费者。离线在生成完整的采样池上筛选或加权投票，[表 1](https://arxiv.org/html/2508.15260v1#S4.T1) 在 512 规模上重复 64 次，只比较准确率。在线则先为当前题完成 16 条热身轨迹，在最低组置信上取所需保留比例的分位作停止门，后续前缀跌破门即停；投票共识 0.95 或 512 是不同层次的全局停点。热身与已生成却被截断的 token 仍计费。
- [v1 表 2](https://arxiv.org/html/2508.15260v1#S4.T2)，同 512 上限之下，GPT-OSS-120B AIME25 普通多数表决→DeepConf-low，97.1→97.9%，累计 token 3.23→0.49 亿，原表 -84.7%；同模型 HMMT25 则 92.8→92.0%。不拼离线最高分，不用省 token 代 p95、吞吐或显存；§5 明示高置信错误未解决，置信门也可删低分的正确轨迹。只计一项，Meta 官方页同家族。
- Books 整合：`INFER-DECODE` [Ch44 正文](../../../../../books/part-05-inference-system/44-decode.md#deepconf-trace-admission)只纳同题完整样本先冻结门、最低完整窗口可提前判定单轨迹筛选失败，Ch56 的全局停止不动；[实际 POST](INDEPENDENT_EVIDENCE_POST_20261123.md)通过。

### #219 CM-ASD

- [固定 v1 PDF §§III–IV](https://arxiv.org/pdf/2508.15371v1)：draft 的熵或 top-1/2 margin 是置信候选，先据窗口置信调候选长度，后用 target 排名和似然差做近似核验。不是原 target 的无损采样。p6 打印式 `τ=τ_base+γ(1-C)` 与 `gap≤τ`（若 γ>0）使低置信时似然差门更松；同段文字却声称更严格。不可认定门的实际方向、实现或复现 recipe。
- v1 表 I–III，WMT14 EN-DE 在相同表内基线（Transformer-base beam=5）下，CM-ASD 4.7× / BLEU 28.91，SpecDec k=10 为 4.2× / 28.90，k=25 为 5.1× / 28.93。摘要实验表 IV 的 CM-ASD 为 4.0× / ROUGE-L 38.10、SpecDec k=25 为 5.1× / 40.19，邻文把前一组 ROUGE 归给后者，不以叙述替表，也不拼跨任务。不是 LLM 生产时延。会议 08-21–23 非原文首公开凭据；[IEEE 正式记录](https://ieeexplore.ieee.org/document/11254640) 归档日为 12-02，保本窗 arXiv v1 判断。
- Books 仅报告：Ch48 的近似对照可解释速度/质量张力，但参数方向与归因不闭合，不给 verifier 新规则或实装建议。

### #241 When Audio and Text Disagree

- 只读 [v1 §3.1/3.3](https://arxiv.org/html/2508.15407v1#S3.SS3)、[表 1](https://arxiv.org/html/2508.15407v1#S4.T1)、[§5.1](https://arxiv.org/html/2508.15407v1#S5.SS1) 及局限。AQA/SER/VSCn 分账，比较同音频实例在音频单源、相符、冲突及无关文字条件下的表现；绝对准确率、相对单源归一准确率和逐样本变动指标不能互换。未读或写入冲突构造、样例、提示词、实现或操作路径。
- 表 1 AQA、Qwen2-Audio-Instruct：音频单源 87.5%，一致 100.0%，冲突 1.5%，无关 75.5%；不能把 114.3 的归一结果写成绝对准确率。图 4 对两个受测模型取最高 token 概率，冲突时准确率陡降而置信仍高，只说该置信代理不能代独立音频核验；合成不一致、英语与特定台架不是实际跨语言可靠性。
- Books 仅报告：Ch23 L4855 附近和 `模态冲突还要区分` 已分别讲了冲突检测与消费目标，以及恢复独立证据，不添攻击侧方法或因受测英语音频数据改写通则。

### #321 TurboMind

- 前件：[LMDeploy v0.8.0](https://github.com/InternLM/lmdeploy/releases/tag/v0.8.0) 的固定树 `d1492f111e0187948a5f97aea8ed2743b7e97d80` 已有 [W4A16](https://lmdeploy.readthedocs.io/en/v0.8.0/quantization/w4a16.html)、[INT4/INT8 KV](https://github.com/InternLM/lmdeploy/blob/d1492f111e0187948a5f97aea8ed2743b7e97d80/docs/en/quantization/kv_quant.md)，并实读 [GEMM pack converter](https://github.com/InternLM/lmdeploy/blob/d1492f111e0187948a5f97aea8ed2743b7e97d80/src/turbomind/kernels/gemm/convert_v2.cu) 的 operand/layout 分支及 [attention 文件](https://github.com/InternLM/lmdeploy/blob/d1492f111e0187948a5f97aea8ed2743b7e97d80/src/turbomind/kernels/attention/impl_16816.h) 的 Q/K/V layout 和受约束 shared-memory Q 路径。前件已公开低位能力和可见 converter，不据一个较早分支断言所有论文路径那时已实装或从未实装。
- 本窗只留论文披露：[v1 §§3.4/4.1–4.4](https://arxiv.org/html/2508.15601v1#S3.SS4) 把暂扩 16-bit 后依标准搬运/寄存器 fragment 排列再压回的离线 packing，与在线 low-bit load/I2F 和 FP16 MMA 分开；另以 Q fragment 重排对齐低位 KV，再重叠加载、反量化及计算。不是新版本发布、换位宽即等价，或普适无冲突保证。
- [v1 §5.1–5.3](https://arxiv.org/html/2508.15601v1#S5.SS3) Figure 14 的 Qwen 8B/32B AWQ 对 vLLM v0.9.1+MARLIN，在四类 GPU 混合测试里报平均 throughput +13% / TTFT -12%；保平均为披露的样本人口，不能归因单一布局。Figure 18 比 INT8 KV 对 FP8 KV，另外分账，不拿差位宽比作等格式证据；§5.2 +64.66% 指令数却只 +2.45% 执行时间是特定 A100 微测的另一个问题（见附录 F）。Books 仅报告，Ch49 仍由 artifact/layout/算子与全费合同负责，不因已知能力的论文补讲占第二机制位。

### #364 SparseLoCo

- [v1 §3.2–3.3](https://arxiv.org/html/2508.15706v1#S3.SS2)：LOM 用 replica 本地 pseudo-gradient 更新外 momentum、同步只平均 accumulator；另设 dense 的 LOM-Sub-k 区分减大分量与传输稀疏本身。SparseLoCo 的 OuterEF 残差用块内 top-k 和量化后实际发送近似量扣回，发送带索引的稀疏结果。小 k 时与本地 momentum 方向关联是解释，不是等价；全密且不量化时残差记忆退化。多 replica 支持并集可更密，发送密度不是聚合密度，索引/重构/残差驻留都计费。
- [v1 表 2](https://arxiv.org/html/2508.15706v1#S4.T2) 的 DCLM/512M decoder、8 replica 台架，同 H=15、163 次同步，DiLoCo 8-bit 0.48 GB/pseudo-gradient、loss 2.76；SparseLoCo 保 3.12% 坐标，2-bit 17 MB、2.73，但 0.78% 变 2.80。AdamW DDP 独立为 2445 次、2.70。[表 4](https://arxiv.org/html/2508.15706v1#S4.T4) 在 3.12% 密度，加 Nesterov outer momentum 为 2.72→3.39。图 2 的 ring all-gather/all-reduce、参数服务器传输量取决于拓扑和实现。[附录 A](https://arxiv.org/html/2508.15706v1#A1) 的实地样本另为 8B/R=20/H=30、经对象存储的受测节点平均收发 12 s；不能用它替上面台架的传输时间，也不和论文引述的 10B 集合通信相除。
- Books 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 正文](../../../../../books/part-04-training-system/36-distributed-training.md#sparselo-co-outer-momentum)只纳本地残差与全局外动量须联合验收，保实际发送扣账，不把近似方向称代数等价；[实际 POST](INDEPENDENT_EVIDENCE_POST_20261123.md)通过。

### #368 StreamMem

- [v1 §§4.1–4.3](https://arxiv.org/html/2508.15717v1#S4.SS1)：连续切片先减相似帧冗余；未知最终用户问题时用通用代理 query 给视觉 KV 筛条目，在预算内混合保留视觉条目及按帧加权原型。位置通过原时空编号与 YaRN 保留；不能把帧原型视作原细节。论文 §4.2 与 §5.3 对原型落在帧末/帧中叙述不同，本次不采用精确插入序号。
- [v1 表 3](https://arxiv.org/html/2508.15717v1#S4.T3) Qwen2-VL-7B/MLVU 同 6K 每层预算，InfiniPot-V→StreamMem 总分 65.8→65.9，多细节 44.8→44.4；[表 4](https://arxiv.org/html/2508.15717v1#S5.T4) 已知真实问题的诊断对照，多细节 46.4，高于模板代理的 43.0，并非在线可用对照。[表 2](https://arxiv.org/html/2508.15717v1#S4.T2) LLaVA-OneVision-7B、受限显存的在线开放式评判另算：RVS-Ego 准确率 57.6 vs InfiniPot-V 57.9、ReKV 不 offload 55.8；离线数字不能补线上优势。构造/位置/merge、剩余历史与显存全费，不发服务 SLO。
- Books 已有覆盖：[Ch45 读取、保留与淘汰](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)已管未知 query 留存与不可逆误删，视觉重读/重算段及 Mosaic 的不同读取机制也包含 StreamMem 的反侧；[独立复核](INDEPENDENT_EVIDENCE_POST_20261123.md)确认。不把另一种近似打分和值聚合升为新书段。
