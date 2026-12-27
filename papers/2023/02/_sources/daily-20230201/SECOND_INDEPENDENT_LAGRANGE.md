# 2023-02-01：首稿四篇证据独立复核

复核者：Lagrange（本日非作者）。仅查 [实际首稿](../../01/README.md#4-证据与知识整合) 中 #31/#32/#33/#37，不重做准入，不授日级通过，不写 Books。

## 窗口和版本

独立从 [01-31 官方榜回放](https://web.archive.org/web/20230131025739id_/https://arxiv.org/list/cs/new) 缓存 `/tmp/asd-febmar23/0131-first.html` 定位 New #31/32/33/37 分别为 `2301.12003/12004/12005/12017`。页头 `announced Tue, 31 Jan 23`，日报应归北京 01-31；没有以回放或提交时刻定日。读取四份 `/tmp/asd-febmar23/<ID>v1.raw` 的定点原始方法、表格和相关反侧，不混后版。

## 逐篇意见

1. **#31 [Minimizing Trajectory Curvature v1](https://arxiv.org/html/2301.12003v1#S3)**：核心证据通过。§3.1 的量是沿轨迹的速度与端点位移之差的平方积分，不是微分几何曲率；§3.3 在训练期学条件高斯配对，约束聚合噪声边缘接近部署先验，不是严格满足先验或改求解器。§5.2/Figs. 5–8 的 `beta=1` 几乎直却因边缘失配损采样质量，建议用这个具名反例。§5.3/Table 1 教师 NFE 20→10、FID 3.60→3.52；各 1 NFE 学生的 FID 6.25→4.41、MSE .0208→.0157。App. C 同 500K 教师配对但配对求值和教师训练都不等费，曲率估计另外用 10,000 条轨迹和每条 128 步 Euler；未核墙钟、实机或其他负载。Ch24 [Flow Matching](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向) 已有独立配对、条件平均与 solver 分离，配对段已有 OT/持久 permutation/重权后两侧边缘风险。仍缺「把配对作为可学训练变量，直接以 prior mismatch 与直度双验收」的有限实证，建议由 Ch24 owner 以一段并入配对论证，不改写 Ch23，不推广通用一步。
2. **#32 [Dialog Evaluation v1](https://arxiv.org/html/2301.12004v1#S4.SS1.SSS1)**：Tables 1–2 的 530B FED 总体数值均正确。建议显式写 Spearman 对平均人评；随机 3 次，轮级 `.380 ± .01`、会话级 `.570 ± .02` 是报告均值与标准差。手选按评价维度覆盖三个不同评分例；两表检索键不同，正反方向只是两个同人评协议的实证切片，不是单一选例超参的跨粒度因果效应。轮级可理解性与总体不是同一结论。Ch66 [相关性代理](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) 已按参照、候选、人口限制代理，保留仅报告合适。
3. **#33 [EmbedDistill v1](https://arxiv.org/html/2301.12005v1#S4)**：Table 4 的 11.3M MS MARCO 检索分数和 Table 6 的重排分数正确，不混同两协议。首稿「交叉编码教师需要双池化」应改：「该 CE 的联合 CLS 向量直接做 joint matching 反退；作者另训双池化、加 token 重建辅助的 CE 以产出分别可对齐的成对代理」。双池化代理仍依赖整对 `(q,d)` 的交互，不能当作可独立预编码的两个教师向量；Table 6 也不是只切换 pooling 的单因素因果。Ch76 [现有正文](../../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) 的 859 行附近已覆盖 DE 非对称查询与固定教师文档索引，864 行附近覆盖分数之外的向量监督；**但没有覆盖 CE 联合 CLS 的反例和双池化仍为成对代理的权限差别**。建议不重复 DE 路线；在 Ch76 现有教师监督邻接加一小段 CE→DE 的限制与回退（原 score KD 或验证过的成对代理），走 owner 授权、写前与实际写后复核。此项不是 Ch23 表示泛谈，也没有依据据此重编码全库。
4. **#37 [INT4 Transformer v1](https://arxiv.org/html/2301.12017v1#S2)**：Table 1 数字正确，注明 linear 的模型分别搜参、QAT+KD 后的 best validation，MNLI accuracy 与 WikiText-2 PPL 不跨任务比较效应大小。§4 有从头训练的 GPT2 pre/post-LN 变体并各自做 QAT+KD，对各自 FP32 基线的 PPL gap；GPT2-medium 为 `0.78/0.84`、base 为 `1.70/2.27`，并非「没有做对照」，只不能认定 LN 是唯一/主要原因。§3.2–3.3 是 BERT 的执行对照：在 `(batch, seq)=(1,32)/(1,128)/(8,32)` 最好只量化 MLP intermediate GEMM，较大形状四段全量化才好；作者 FP16 FlashAttention 与 FT-i8 含量化 attention 是不同 pipeline，不能把速度差全归 INT4，也不能为 GPT2 配对速度。建议保留这个有力反侧以完成深入证据；Ch49 [量化与执行](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) 和[质量验收](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) 已有质量与实际 kernel/负载独立验收，报告保留历史反例即可，不另写同义原则。

结论：四篇的报告证据有条件通过，按上述文字收窄可采用。Ch24 与 Ch76 各有一个窄写前提案，未授权、未写后复核；Ch23 不在本次四篇范围，不作写回判断。未检查剩余候选、全日来源、实现或复现。
