# 08-15 Daily：首批标准证据与 Books 初判

仅 2025-08-14 BJT。按 [Mencius 独立准入](INDEPENDENT_ENTRY.md)进入七个 arXiv 与三个官方事件。实际读各精确原件的必要段和原表、回看相应 Books 小节；作者标准审阅不代独立证据回执或 DAY。统一不宣称代码、权重或实验已复现。Books 写前提议不等已写入或已验收。

## #61 Expert Placement

[2508.09229 v1 §§3.3–4.3、§5、Table 3 和 Limitations](https://arxiv.org/html/2508.09229v1#S3.SS3)。固定 router，优化按 token 激活统计加权的点到点 hops，逻辑 dispatch/collect 按拓扑路径展开，同服务器假设零 hops；约束包括专家唯一放置、每机总容量和该层容量。DeepSeek-R1 每层 256 个 routed experts、每 token 选 8，OASST1 留出激活用于评估；256 GPU 的四种拓扑是模型化配置。Table 3(a) FatTree 严格层容量时，RR 5003.98、Greedy 4755.52、ILP 4952.75、ILPLoad 4391.73 平均 hops；裸 ILP 不如 Greedy，不能把 gain 归为单有 ILP。无独立实集群，未证明实际 bytes、拥塞、TPOT 或故障走向。

Books 已有覆盖：[Ch56 请求与专家放置](../../../../../books/part-05-inference-system/56-inference-scheduling.md#请求-locality-与-expert-placement-是两道决策)区分固定放置与在线路由，另把 [hops、bytes、steps](../../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)分账；这组模拟验证限于现有概念的实例。

## #87 ParallelSearch

[2508.09303 v1 §§3.2–3.3、4.1、4.3–4.4、附录 A.2/A.4](https://arxiv.org/html/2508.09303v1#S3.SS2)。用比较类与 bridge 等题型区分可分/有依赖问题；答案 EM、拆分、搜索轮数与格式是四个奖励分量。允许同一搜索行动并发子问，依赖 query 仍须等待前项。Table 3 的 2.34 对 3.36 是可并行切片下同一 Agent 与 LLM 交互的轮数，不是底层检索次数；提示单加并行可促拆分，却没有稳定减少轮数。Table 4 中在拆分权重相同时去轮数项，HotpotQA-par 轮数 2.08→2.67，EM .656→.610。Qwen2.5-7B/E5、每次检索 3 passage，MultihopRAG 用自身语料、不与 Wikipedia 混写；训练和服务成本未等同，不推并发端到端时延或吞吐。

Books 已有覆盖：[Ch79 依赖与关键路径](../../../../../books/part-07-agent/79-planning.md#依赖并行与-critical-path)已要求区分独立子问与必须等前证的分支、给 ready nodes 分配工具预算，并计合并及资源竞争。特定题型标签与奖励消融保留为报告对照，不新增一套规划机制。

## #187 GraphGuard

[2508.09505 v1 §§3.2–3.3、4.1–4.3、6.1–6.3](https://arxiv.org/html/2508.09505v1#S3.SS2)。给定顺序规格与分布式图的输入关系，只许重排/拼接及归约等限定操作重构规格输出。逐算子推断关系并以重写规则简化，成功给出重构关系；同图优化、可对应算子顺序及只靠已建模关系是条件，搜索未证不能当实际错例。作者回查六个真实正确性问题，只有一个由该工具新发现；计时多为单层、各并行轴 size=2，内部模型以外只核前向，所报不到两分钟不覆盖完整训练。算子规则不是浮点逐位或运行正确性证明。

Books 已有覆盖：[Ch36 先检查计划等价，再验证运行结果](../../../../../books/part-04-training-system/36-distributed-training.md#先检查计划等价再验证运行结果)已有逻辑图重构、符号检查与运行边界；GraphGuard 的 witness/不完备及局部计时作为报告中具体证据。

## #307 GFPO

[2508.09726 v1 §§3–6、Tables 1–2、Figs. 3–6](https://arxiv.org/html/2508.09726v1#S3)。从当前 policy 先采 `G` 条完整响应，再按最短或 reward/token 选 `k`；用入选响应的筛前响应级奖励重算组均值与标准差，未选 advantage 为零。原配方已含长度因素和重复惩罚，筛选不直接替换奖励。Phi-4-reasoning、同 6.4k 数学题和 100 步，baseline `G=8`，GFPO 测 `G=8/16/24` 且 `k≤8`；相同更新数不是同采样成本，未得到等生成预算下的大组无筛独立对照。相同 `G=8` 保留最短 6 条时 AIME25 超额长度只少 1.8%，Omni-MATH 反增 5.5%；AIME25 的 GRPO 准确率仍最高，配对检验未见显著下降不等效用等效。节省百分数以 GRPO 相对 SFT 的额外长度作分母；难度分配是另一个实验，不拼成同一等费方案。

Books 整合：[Ch33 候选支持变化](../../../../../books/part-04-training-system/33-grpo.md#候选支持变化后不能沿用原采样解释)。因完整采样后重选更新人口的具名缺口局部深入，区别整题筛选、途中淘汰与连续候选。独立必要域、PRE 与实际 POST 均通过，见[回执](INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)。

## #321 MoE μP

[2508.09752 v1 §§3.2–3.4、4.1–4.3、Figs. 1–2](https://arxiv.org/html/2508.09752v1#S3.SS3)。在随 width 扩大而保持 router 输出维数/专家数和 top-k 固定的设定，非 MoE 层依已有 TP5、使用其梯度尺度假设；专家两矩阵按 hidden weights，router 按 output weights 的角色参数化。Figure 1 里的 simpleP（只把专家当 FFN 重参数化）也出现跨 width 学习率迁移；最佳率略漂，μP-MoE 的 width 128 有两次训练发散。Figure 2 单在该训练台架改变专家数时最佳率稳定，改变粒度时不保；两组都越过理论的固定 router 输出维数，不能由宽度推一般专家扩容/SLO。

Books 整合：[Ch21 架构身份](../../../../../books/part-02-model/21-moe.md#expert-数量改变后超参数也需要架构身份)。因尺度角色的具名缺口局部深入，只补固定 router 输出与 top-k 时的宽度规则，保留改粒度的反侧及 μP MoE 自身发散，不复写通用重调原则。独立必要域、PRE 与实际 POST 均通过，见[回执](INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)。

## #376 PRELUDE

[2508.09848 v1 §§1、3.3、5.1–5.3、Tables 3–5 和 Limitations](https://arxiv.org/html/2508.09848v1#S3.SS3)。四名标注员处理自己熟悉的 13 本书、40 人物，Table 3 共 795 条（434 一致、361 矛盾）；88% 非局部证据是作者的注释分析，不用表内标签另算同一比例。独立人类对照是熟悉原著的三位未参与初标人员、100 个例子，F1 81.7／准确率 82。Table 5 选每组强模型的输出做人核理由，不是全测试集；例如 Gemini-2.5-Pro 不给上下文的平均答对 68.7%，所选最高答对 run 的理由 43%，两统计口径不直接相减。RAG 使有些模型更易误拒，Gemini-2.5-Pro 的两类 F1 均退；不把熟悉原著或生成数据来源影响等同消除污染。

Books 已有覆盖：[Ch66 从答案评分到可执行证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据)已有结果与可支持过程分账；本研究补受限长文测例，不能证明内部实际推理或通用 RAG 失效。

## #439 LLMC+

[2508.09981 v1 §§3.4、4–5、Tables 6–10](https://arxiv.org/html/2508.09981v1#S4)，按[精确 PDF](https://arxiv.org/pdf/2508.09981v1)复核两种载体。LLaVA-NeXT-7B Table 8 中约 160 token，VisionZip 的 DocVQA/OCR 为 28.8/29.5，Vanilla 68.5/52.1；不可用一般 VQA 相对比例换算这里的绝对分。Table 9 用同图两个不同语义问题并交换顺序，测同题首轮答对情况下改作第二轮还答对的条件比例，VisionZip .938、SparseVLM .882；既不是一般多轮正确率，也没有隔离同量底层检索/缓存的所有变量。Table 10 的 LLaVA-1.5 模型对照中，7B GPTQ 单用相对均值 99.5、FastV 93.4、组合 92.5；模型权重、视觉 token 与 KV 是不同费用。§5 的 RTX 4090 倍率在 v1 HTML 和 PDF 均把视觉 INT8 kernel 引为 `q8 team 2026`，和 2025 公告冲突；未定位可定日且实现身份一致的原证前隔离倍率与硬件归因，不否定分项表所见现象。

Books 仅报告：[Ch43 视觉裁剪与 Grounding](../../../../../books/part-05-inference-system/43-prefill.md#视觉裁剪之后为什么还要检查-grounding)已有三段成本与证据保留；双问换序的后轮条件反侧保报告，不把课题扩成多轮持久缓存机制或使用未过日期关的数值。

## Meta DINOv3

[本窗官方发布](https://ai.meta.com/research/publications/dinov3/)为归属依据；[同核心报告 v1 §§4.1–4.3、6.1–6.2、Figs. 5、8、9](https://arxiv.org/html/2508.10104v1#S4)是技术佐证，不替其 arXiv 公告日期。ViT-g/7B 长训练的 CLS ImageNet probe 仍进步，而 VOC patch mIoU 约 200k 后退。后期对全局 crop 约束归一 patch 特征的两两内积矩阵，初始锚用早期 dense 属性较好的 teacher，而非逐特征匹配或固定当前 EMA；之后按间隔更新，另测高分辨率 teacher 输出下采样。Figure 9(b) 7B 基线 IN1k/ADE 88.2/50.3，200k 锚同分辨率 88.0/53.6，高分辨率 88.0/55.7，1M 高分辨率锚仅 54.9 ADE。全局不必升，两倍输入分辨率也有额外训练开销。冻结线性/局部探测不证明任意下游、生产表现或可下载权重。

Books 整合：[Ch23 全局读出与局部消费者](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配)。因锚点阶段选择的具名缺口局部深入，保留已有 Gram 原则，具体分开早锚、阶段刷新、分辨率和两侧探测的独立对照。独立必要域、PRE 与实际 POST 均通过，见[回执](INDEPENDENT_BOOKS_PRE_20261123.md#实际三处-books-post通过)。

## Google Gemma 3 270M

[08-14 原公告的核心规格](https://developers.googleblog.com/en/introducing-gemma-3-270m/)与[作者 `it` 模型卡的训练/评价](https://huggingface.co/google/gemma-3-270m-it)。发布保留 256K 词表，作者分账约 170M embedding、100M blocks，分别披露 PT、IT 和 INT4 QAT 相关制品；不由该分账推共享存储/实际显存。公开卡中 270M IT 零样本 IFEval 51.2、1B IT 80.2，不把两模型的全部差别归词表。Pixel 9 Pro 的 25 段对话与 INT4 电量 0.75% 是单一厂商工作点，温度/后台/请求长度/完整时延未齐。`it` 元数据角色见[来源](SOURCES.md#机构具名事件与跨窗边界)，固定 config 普通访问 401 后不绕，不声称核权重共享、量化制品具体 tensor 或首时。

Books 已有覆盖：[Ch11 Vocabulary 与序列长度](../../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡)已有 `V × d_model`、输出轴和生命周期费用。典型配置不新增词表通则或设备结论。

## Baidu FastDeploy 2.0

[08-14 官方发布的调度小节](https://ernie.baidu.com/research/posts/fastdeploy2.0/#real-time-load-aware-and-distributed-load-balancing-scheduling)实际描述共享 cache server 上的分模式派发：混合部署由空闲实例拉取共享队列的待办；PD 分离由实例周期报告，按输入 token 数选低负载集合并在集合内随机派发，旨在避免同一周期的多个调度器全选一个节点。这是厂商表述，不签队列一致性、调度重试或此前未发布。复用 [Mencius 对旧报告 §6.3 的定点](INDEPENDENT_ENTRY.md#三项机构提议)：EP/PD、RDMA KV 与 CQE/PCIe、按命中及 token 的负载感知均有前证；同日可采的是两种模式的明确派发内容。H800/2K 输入、400 输出、50ms TPOT 的作者工作点同时变 W4A8、KV 量化、通信/传输、MTP，17% 输出 TPS 差不能归给调度。精确 release 429 停止，只认当前可读公告，不核运行或产物历史。

Books 仅报告：[Ch56 调度状态](../../../../../books/part-05-inference-system/56-inference-scheduling.md#requestengine-与-expert-决策需要共享一份调度状态)已有按负载、状态新鲜度和回退的约束。两种模式作为厂商发布事实，不据公告新增确证的实现合同。
