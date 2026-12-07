# 2025-03-11 Daily：作者证据

只核本窗精确公开原件，未运行或复现实现。独立签收范围以 [INDEPENDENT](./INDEPENDENT.md) 为准；本页记录作者证据和据复核修正后的口径。

## Beyond RAG · 2503.04973v1

- [§4.2、§5.1](https://arxiv.org/html/2503.04973v1#S4.SS2)：固定语料、任务描述已知而实际 query 未知时，ZS 或 FS 用任务描述或少量任务例子，逐块把既有压缩 KV 和新块一起读再选状态。FS+Q 看到了实际请求，不能混作可离线摊销方案。对照用 Llama-3.1-8B-Instruct、BGE-large-en-v1.5、256-token chunks、固定 Top-k；不代表迭代式或多跳检索的能力。
- [§5 Table 1、§6 Figs. 6–11](https://arxiv.org/html/2503.04973v1#S5)：受控 32K token 语料按连接度 1–8 分层，每层 25 个直接查找和 25 个 join。作者在 join、噪声与证据分散的切片诊断预选证据缺失；不把任务构造当真实语料分布。FS 的合成 few-shot 例子从测试集合抽出后不计分，不能视为外部独立校准。512-token LCC 的 ZS 16.62 低于 RAG 19.36；全上下文可能裁掉中段输入，不是无条件上界。
- [§8 Fig. 12](https://arxiv.org/html/2503.04973v1#S8)是 16–128K token 语料、8K token 检索上下文、512-token prompt 下的实验 TTFT；预建 FS KV 的在线计时不含离线构建，不等于生产 SLO。固定语料、任务与兼容压缩配置才可能摊销；重建费、KV 驻留、更新和低使用次数需独立计量。任务不稳定、单点证据或必须引用原文时保留检索或可负担的原文复查。

## Capacity-Aware Inference · 2503.05066v1

- [§4 Alg. 1](https://arxiv.org/html/2503.05066v1#S4)：溢出时删除 token 的一个 expert assignment，不表示从输入序列删 token；可按 router score 保留更强分配，或屏蔽过载 expert 后迭代候补。后一条改变 expert 函数而不是复制同一 expert。阈值、打分代理、批内竞争和 expert→rank 放置需分别绑定；单专家负载不等 rank 总量，也不据此假定输出不变。
- [§5.1 Fig. 4、§5.2 Table 2](https://arxiv.org/html/2503.05066v1#S5)：8 张 A30 的 Megatron-LM、DP8/EP8，对 Mixtral 容量 1.5 的 drop，单 MoE 模块 1.94×，完整模型 1.37×；不把局部或完整模型基准当含排队的请求 SLO。表内 OLMoE 平均 63.5→62.3（drop）→63.2（reroute）；候补部分恢复，但不保证每个任务或加速同源。每 rank 多 expert 时，降低最大 expert 负载的收益也会减弱。
- 适用判断：需要原 top-k 函数或负载不歪斜时保 dropless；接受质量风险才把有损分配当不同模式，配同请求质量、rank 尾时延、负荷与通信账本。未核生产框架或请求隔离。

## SpecServe · 2503.05096v1

- [§4–§5、Algs. 1–2](https://arxiv.org/html/2503.05096v1#S5)：按模型对/硬件离线拟合不同 batch、context 的 forward time，并用 draft 信心近似各位置前缀存活。批级共同的「是否再生成一步」与请求级「将多少候选送验」不是同一个控制量；§5.3 以估算步级 TPOT 约束评分，未承诺排队、TTFT、尾部或硬性满足。
- §5.2 的伪码删最低得分 token，未把任意删除后的因果位置、连续可验前缀、实际 proposal law 与拒绝校正全部写清。只认其控制思路；不批准任意中间空洞或任意随机采样 lossless。需要原 target law 时，这些条件归原 verifier，不能由信心替代；失配时保固定短窗/target-only。
- [§7.1–7.3 Table 2](https://arxiv.org/html/2503.05096v1#S7)：三个模型对、五种 GPU 配置；10 分钟到达切片两份 Azure、一份缩至三分之一流量的 Mooncake，请求内容另由 SpecBench 480 项混合，不是生产请求实测。Fig. 9 相对 AR 的观察 1.1–1.8×；Table 2 Trace 2 的阈值法 1.51× 高于完整 SpecServe 1.38×。同一表里增 verifier 筛选使 Trace 2 的平均接受量 1.18→1.16，不是所有指标同时最优。

## Every FLOP Counts / LING · 2503.05139v1

- [§2.2–2.3](https://arxiv.org/html/2503.05139v1#S2)：设备 A–E 匿名，峰值/时价比较不等相同训练质量的总成本。跨集群 EDiT 的按时间同步会让快节点先做更多本地更新；其伪梯度筛选、加权、裁剪改变更新合同，不等把同一同步优化器放到不同 GPU。案例不证明任意跨设备互换、相同数值或任意故障无损续跑。
- §2.3.1 Table 2：128/512 accelerator 两个不同并行设置，PCache 写 checkpoint 分别 70/90s，GPFS 160/240s；表中没有 5000 accelerator 行，与正文 5000 的 50%/60% 不拼。§2.3.2 的 Babel 并行列 1.9 亿 OSS 对象，从超过 6 小时到约 10 分钟；只量启动的元数据阶段。100GB 约 3 秒的 CRC 是内容抽样，不能签精确全量校验、持久 commit 或加载并续跑。
- 跨集群采用的验收应分别测 storage I/O、完整的模型/优化器/数据进度等恢复、相同训练目标的收敛墙钟。这里只报告 v1 分阶段披露，无相同目标和完整费用的通用采用结论。

## Multi-Sample Speculative Decoding · 2503.05330v1

- [§3 Draft acceptance](https://arxiv.org/html/2503.05330v1#S3)：同请求并行轨迹过去生成的片段经模糊后缀匹配，按含频次和原位置概率的加权 DAG 提议草稿；不能把其他历史下的概率当当前前缀的条件分布。原件写从当前条件 target 分布自采，匹配即接收，首个不匹配就丢掉余下草稿；沿已接受前缀按同一采样政策续跑是正确性前提，不是让 DAG 代替 target。未核独立 RNG 流、并行实现或多样性保持。
- [§4.1–4.3、Table 1、Fig. 1](https://arxiv.org/html/2503.05330v1#S4)：Qwen2.5-7B-Instruct 与 Llama3-8B-Instruct，GSM8K/MATH，REST、EAGLE-2。表的变量是草稿长度 `L`。Llama3-8B-Instruct/GSM8K 的平均接受长度：`L=1` 0.66 对 0.70，`L=2` 同为 1.12，`L=3/4/6` 分别为 1.53/1.79/2.17 对 EAGLE-2 的 1.32/1.41/1.71。Fig. 1 只比较 Qwen2.5-7B-Instruct/GSM8K 的草稿构造；原文未比较整体性能，基线路径偏 batch=1，温度与样本数切片也不是等预算联合生成。
- 只有本来就要取多条轨迹且候选构建、匹配、显存、验证、拒绝与完整生成都合算时才值得比较；单轨或样本重复度不足时保独立生成、已验小草稿或 target-only。证据只支持候选构造和对应接受长度。

## OpenAI CoT monitoring · 官方正文

- [官方标 03-10 的研究文](https://openai.com/index/chain-of-thought-monitoring/)两组受限对照详见 [日报 §4](../../11/README.md#monitoring-reasoning-models-for-misbehavior)；[日期及家族校准](./DISCOVERY.md#具名去重触发与下一批)区分监测器输入、人工环境修复和直接以 CoT 告警施加训练压力。只以本窗正文作证，不用 [后出 arXiv v1](https://arxiv.org/abs/2503.11926v1)把训练细节补回当日。

## Dilu · 2503.05130v1

- [§3.2–3.5、§4](https://arxiv.org/html/2503.05130v1#S3)：profile 先取得模型的资源可行计划，按互补性共置；本机通过观测和控制 kernel-block 发放快速调份额，较慢的全局扩缩容改副本数（§4 的 scaler 例为一秒取样）。两层在不同时间处理突发，不把粗放多副本当局部份额，不从配额推出 HBM/错误隔离或正在运行 kernel 可抢占。
- [§5.1–5.5/Fig. 7、Table 3](https://arxiv.org/html/2503.05130v1#S5)：Kubernetes 五个 worker、各四张 A100 40GB PCIe，混合训练和多类推理，Poisson/Gamma 或 Azure Function 到达轨迹。Fig. 7 共置相较独占平均 p95 为 1.28×，用更少 GPU 但不等延迟复现；Table 3 平均 SLO violation 4.7%，非硬保证。1000 节点/3200 实例的规模节省是模拟，不能与实机相拼。需联合验收共置双方 SLO/JCT、复制启动、故障和完整资源占时。

## HoH · 2503.04800v1

- [§3–4](https://arxiv.org/html/2503.04800v1#S3)：按 Wikipedia 相邻修订找事实变化并维护以前问题的有效证据、同事实已过时证据和干扰项；自动 QA/匹配和参考答案不是现实全体事实变化真值。§4 每个十簇抽一千题，混合检索实验与指定组成的 reader 干预分开；默认展示当前日期和文章最后修订日期。Judge 的 perfect/missing/harmful 为 +1/0/−1，score 不是准确率，harmful 是此协议的错答。
- [§5、Tables 2–6/Fig. 4](https://arxiv.org/html/2503.04800v1#S5)：时序搜索的旧文 top-5 仍近 50%，有效文 top-5 也损失；当给 reader 各一条当前和过时证据、不加干扰时，Table 5 Qwen2.5-7B 由相似度降序 score 33.93 换成日期降序 7.76，Llama3.1-70B 是 72.95→83.88。此为配对受限诊断，不能跨模型直接规定“最新排最前”，也不证明具体 metadata 就是真实生效时间。

## Proximity · 2503.05530v1

- [§3–4/Fig. 3](https://arxiv.org/html/2503.05530v1#S3)：在近邻 query 距离门内返回旧 query 已查得的一组文档；向量距离决定省去全库查询，不证明本题证据仍足够。答复仍由 reader 新生成。入缓存语料、encoder、索引、检索参数与权限发生变化时的复核/失效是采用条件，本文实验不是动态更新验证。
- MMLU 取 econometrics 的 131 问、PubMedQA 取 200 代表；给每问做四条短前缀变体再打乱，不是真实生产重用率。两条原型 FAISS-HNSW 与 FAISS-Flat、主存索引、12 核 Xeon Gold 6240/300GB RAM、五种子。Fig. 3 的 latency 是缓存查找和必要的全库搜索，不含生成；命中率不等 recall 或 correctness。MedRAG tolerance 5→10 约 88%→37% 的最终 QA accuracy，明确反对一味放松门。只在兼容索引、近重复与可回源的场景对照完整费用。

## Ext2Gen · 2503.04789v1

- [§3.1–3.3](https://arxiv.org/html/2503.04789v1#S3)：生成前输出支持句，候选偏好对先看答案包含指标、在 R2 等 inclusion 时再用相似度构造对。不是独立 extractor 拥有提交权。五类训练来源约 20K，GPT-4o 造一部分题、Llama3.3-70B 检查标签后约 18K，把相关块与最多 25 个近邻干扰块乱序。标签代理不等证据真值，训练和测试的量尺相关不等独立终验。
- [§4.1 Tables 2–4、§4.2 Fig. 3](https://arxiv.org/html/2503.04789v1#S4)：Llama3.1-8B 上 R1 的抽句 precision/recall 是 0.46/0.91，R2 为 0.62/0.81；不能称两者同时提高或抽句保证忠实。H100/batch 1 的生成时延随输出长度改变，R2 的短输出不是等输出长度纯算法节省。在线向量召回另测 NQ、MS-MARCO、HotpotQA 共 600 条，不推生产流量。保独立原文支持核验，造题、过滤、训练及生成均计费。

## RAG Spurious Features · 2503.05587v1

- [§2.3、§3.1–3.6](https://arxiv.org/html/2503.05587v1#S3)：SURE 对原文本与控制内容后改写的文本配对；按模型已知/未知 query 及 gold/noise 分层，再报告 correctness unchanged、wrong→right、right→wrong。形式不变不等事实没动；打标签和扰动保义均需额外核验。在 Eq. 5 的 RR 里，持续答错也计入稳定，平均准确率相近还可掩盖反向翻转。
- [§4.1–4.3 Tables 2/6、Figs. 4–5](https://arxiv.org/html/2503.05587v1#S4)：主条件为 Contriever-msmarco 加合成 QA，Mistral-7B-Instruct-v0.3 及 Llama3.1-8B-Instruct；Mistral simple style 的 Unknown-Golden RR 为 82.95%，Unknown-Noise 为 98.76%，不能得出噪声更可靠。来源类一部分切片改善，Qwen scale 的 32B→72B 并非各组单调。只采测试分账，不写任何攻击方法、不认真实来源证明或普适因果。

## Sentence-level Reward Model · 2503.04793v1

- [§3.1–3.2](https://arxiv.org/html/2503.04793v1#S3)：句边界的相邻 value 差作句分，整段读出的 attention 权重将其合成回答分，以整答 chosen/rejected 训练 Bradley–Terry；训练标签不含逐句正确性。RL 路径只在映射后的句边界 token 发出非零句级信号；句子不是推理步骤、不取得独立 truth。
- [§5.1–5.6/Figs. 2–6/Table 1](https://arxiv.org/html/2503.04793v1#S5)：UltraFeedback 的二选一训练 Llama3.1-8B RM；HH-Golden 上 SFT 后的 Llama3.2-3B 做 RL，AlpacaEval 805 prompts 由 DeepSeek-V3 判，BoN 另用 Llama3.1-8B-Instruct。直接压整答模型形成 Res2Sent 退步；同模型聚成整答的 Sent2Res 低于句边界出信号。无差分、无加权的消融 40.10% 低于整答 44.0% 是论文相关比较，不说明从句边界即可获益；sat-9l 对 sat-3l 只报 0.06% 对齐差、训练时间增 19.7%。分词器、偏好构成和 judge 变化要重验；训练中复用同 RM 的曲线不是独立样本效率或净墙钟。

## Lightweight Diffusion Decoders · 2503.04871v1

- [§3.3、§4.2–4.4/Tables 1–3](https://arxiv.org/html/2503.04871v1#S4)：沿原 Stable Diffusion 编码器 latent 重训 RGB decoder，不替换去噪器。COCO2017 1024² 的 SDXL VAE 对 TAE-192，表列 9.40→4.63ms、FID 1.1004→2.4810；256² 的 FID 退幅更大。UCF-101 约 40 类的 framewise 版本比 temporal 版本更快，但 video FID 76.84，temporal 19.22，原 SVD VAE 8.26。
- Table 3 时间表头是 sec/8 frames，紧邻文字作 sec/frame，并把最快表行的 not temporal 写成 temporal。保留明确三行的 quality 对照及表内相对趋势，不报该时间单位或 20×；§4.4 双 mask 明说未实现。视频重建与端到端生成、codec 时间与整管线应单独计费，仅支持兼容 latent 的速度/质量受限取舍。

## Rewarding Curse · 2503.05188v1

- [精确 v1 PDF 首屏](https://arxiv.org/pdf/2503.05188v1)与[同版 HTML 首屏和 §3–6](https://arxiv.org/html/2503.05188v1)对齐为 RM 用在 BoN/MCTS；[abs 元数据](https://arxiv.org/abs/2503.05188v1)与 03-10 榜的摘要栏却写 CoT 信息增益，均保留冲突。按相同 ID、版本、题名、作者及两份正文而非摘要栏审结果；不互借两套实验。
- §3/Figs. 2–3：题难按同 policy 10 份输出的实测正确率分层，简单题 SC 有利、困难题 RM 可取；这是依赖答案的诊断分层，不是线上可直接知道的难度。§4/Figs. 4–6：在固定 RM、不同候选数的数学负载里，oracle 覆盖继续上升而提交准确率更早平台，并有原答对转答错的个案；不能把候选扩大和 selector 变强当同件事，也不等每次增加预算都使表现下跌。
- §6/Table 1：受测 Qwen2.5-3B/Llama3.1-8B、Skywork ORM/PRM，OCTS 把答案簇频率与 reward 联合用于后续扩树。MATH 的 PRM 列 75.6 优于 MCTS 70.6，但 GSM8K 的 ORM 90.8 低于 MCTS 91.8；不是无条件替代多数投票或等完整搜索费用。保留简单题路径、独立可执行 verifier 与真实 token/评分预算；不借它讨论规避监测。

## UnifiedReward · 2503.05236v1

- [§3.2–3.4](https://arxiv.org/html/2503.05236v1#S3)：用混合图像/视频理解与生成训练一个 LLaVA-OneVision-7B scorer；pairwise 判优与 pointwise 筛分共同构造离线 DPO 数据。统一的是 scorer 和数据接口，下游生成与理解的 DPO 实现各自不同，不是同一标尺或同一优化器。
- [§4.1–4.3、Tables 3–4、限制](https://arxiv.org/html/2503.05236v1#S4)：各输入 N=10 候选，视频生成约 10K 偏好对，其他各任务约 14K，3 epochs。VLRewardBench 总正确率 Img.Und-only 47.4、全量 66.1，但全量的 reasoning 60.5 低于 GPT-4o 70.5；任务混合的标签数量与分布不平衡，不能把所有差额归于共享本身。生成侧外部指标含 PickScore/ImageReward/VBench，代理并非独立通用偏好；完整候选生成/筛选/DPO 成本未由评分上升抵扣。
