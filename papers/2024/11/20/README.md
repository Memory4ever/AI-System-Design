# Daily Research — 2024-11-20

**规范：** V3
**窗口：** 2024-11-19 ～ 2024-11-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:35:43+08:00

## 1. 结论

当天有八个新正文家族和一个重要修订进入证据审阅，作者已完成九项。最有长期价值的反例是：加深同一初检器的候选池，能扩大可选证据，却可能让固定输出配额下的重排召回下降。该判断已写入 Ch76，并复查实际落位。其余材料给出扩散特征近似缓存、草稿索引、视觉 token 跨阶段裁剪、低比特 attention 与权重表示、受限显存下的 MoE 批处理和拓扑感知抢占的具体边界，不把局部实验当成硬件、质量或服务保证。固定源的缺口与独立复核分开记录。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 11/15–11/20 邻接记录；窗内 Rox 为客户应用，不是研究机制公开。 | 已检查 | 无 |
| SRC-ANTHROPIC | [原 Research 11/18](https://web.archive.org/web/20241118071816id_/https://www.anthropic.com/research) 至 [11/20 UTC](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research)；唯一相邻索引变化的原 `publishedOn` 是 11/19 16:11 UTC（北京 11/20）。[历史 News](https://web.archive.org/web/20241122192428id_/https://www.anthropic.com/news) 11/14–22 无窗内发布；Alignment 的 Rapid Response 属 11/13。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 跨 11/22 至 10/17；[Google Research 月目录](https://research.google/blog/2024/11/) 11/19 两条，SpeakFaster 是旧核心的传播，交通预测不属当前主线。 | 已检查 | 无；用户指定的 Google/OpenReview 单项暂停，不查标题、原件或镜像。 |
| SRC-META-AI | [官方检索第 11 页](https://ai.meta.com/global_search/?page=11) 至[第 12 页](https://ai.meta.com/global_search/?page=12) 跨 11/20、11/19、11/14；窗内 Adaptive Decoding 为既有同核预印本的目录收录。 | 已检查 | 无 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 11/15 与 11/28 邻接记录包夹目标日；无窗内相关发布。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方动态](https://www.deepseek.com/) 及[预览版中英文原件](https://deepseek.com/news/r1-lite-preview/)；R1-Lite-Preview 官网页标北京时间口径的 11/20，非当日。 | 已检查 | 无 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 和[历史更新](https://platform.moonshot.cn/docs/changelog) 11 月切片，[作者组织](https://github.com/MoonshotAI) 查历史仓库、目录及定点发布；无窗内主线发布信号。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户暂停来源整体及不可分项；未向其入口发起发现或恢复。 | 受阻 | 等用户明确解除暂停。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 当前官方目录、[GLM-4 Releases](https://github.com/THUDM/GLM-4/releases)、[官方发布记录](https://docs.z.ai/release-notes/new-released)、同日 arXiv 主题切片；现存入口未见当天相关技术公开。 | 已检查 | 无；仅指现有切片，不推断早期目录实际上无任何条目。 |
| SRC-BYTEDANCE-SEED | [官方研究与论文](https://seed.bytedance.com/en/public_papers) 2024 英文论文第 0/20 段及研究博客相邻日期；DSTC 原字段 11/19 16:00 UTC 为北京时间 11/20，arXiv 首公告另属 11/22。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[千帆官方 2024-11 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 11/14 与 11/20 包夹目标日，并以[项目仓库](https://github.com/PaddlePaddle/ERNIE)补身份；无窗内技术发布。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [小米官方沿革](https://www.mi.com/global/about/)与[2025 Q1 材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 品牌首个开源推理模型于 2025 年 4 月推出。 | 不适用 | 无 |
| SRC-MINIMAX | [官网](https://www.minimax.io/blog)、[中文技术博客](https://www.minimax.cn/blog)、[官方项目](https://github.com/MiniMax-AI)与 [Agent Tech Blog](https://code.minimax.io/docs/techblog)；现有系列的早端为 2025 年 1 月 MiniMax-01，2024-11-19 官方主题定点补检无具名技术材料。 | 已检查 | 无 |
| SRC-ARXIV | [官方日榜存档](https://web.archive.org/web/20241119035023id_/https://arxiv.org/list/cs/new)，单页三段按 CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 的主线主题发现，并对相关标题、替换和论文明细作有界补检；[实际查询、停止点与筛选](../_sources/daily-20241120/SOURCES.md)。 | 已检查 | 无 |
| SRC-OPENREVIEW | 按需核明确早稿线索，限本文候选与近门槛命中精确同题；[各早公开根记录](../_sources/daily-20241120/SOURCES.md#早稿与重复事件)。 | 已检查 | 无；不扫描会议投稿目录。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SmoothCache](https://arxiv.org/html/2411.10510v1) | 2024-11-19 | 从固定跳步/重训选择转向按采样配置离线估计残差子模块输出的可复用跨度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 缓存合同](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness) |
| [SAM Decoding](https://arxiv.org/html/2411.10666v1) | 2024-11-19 | 把定长匹配替换成可推进的静态和请求级最长后缀状态，并按命中长度分流草稿；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48 检索式 proposal 边界](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) |
| [MustDrop](https://arxiv.org/html/2411.10803v1) | 2024-11-19 | 将视觉合并、语言条件下筛选、解码时视觉 KV 保留集合分开选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 信息责任、选择与读取寿命](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token) |
| [SageAttention2 Technical Report](https://arxiv.org/html/2411.10958v1) | 2024-11-19 | 分别控制 QK 与 PV 的格式、量化粒度、数值修正与高精度回退；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49 数值执行计划](../../../../books/part-05-inference-system/49-tensorrt-llm.md#attention-的缩放须与归一状态共同编排) |
| [MoE-Lightning](https://arxiv.org/html/2411.11217v1) | 2024-11-19 | 按 CPU/显卡/链路各自上限联合放置 KV、专家权重和算子，改变离线吞吐工作点；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-GPU-MEMORY [Ch54 容量与逐层搬运预算](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) |
| [Topology-aware Preemptive Scheduling](https://arxiv.org/html/2411.11560v1) | 2024-11-19 | 抢占的可行性由牺牲集合释放后的设备拓扑决定，并区分硬和软亲和；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-GPU-SCHEDULER [Ch63 合法放置与重排](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从合法放置到预测与重排) |
| [BitMoD](https://arxiv.org/html/2411.11745v1) | 2024-11-19 | 权重组既有独立 scale 又能选码本，专用消费单元须按组解码与还原部分和；2 + 2 + 2 = 6 | 标准完成 | 仅报告：芯片执行的实证是综合加模拟，不改写 Ch49 现有低比特执行边界。 |
| [Drowning in Documents](https://arxiv.org/html/2411.11767v1) | 2024-11-19 | 固定输出深度时，点式重排质量不随同一首阶段候选深度单调上升；3 + 2 + 2 = 7 | 深入完成 | 整合：AGENT-RAG [Ch76 Reranking 与 Context Packing](../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) |
| [PipeInfer v2](https://arxiv.org/html/2407.11798v2) | 2024-11-19 | 重要修订：旧 CPU 实验之外加入 GPU/CPU 配对实验，出现目标与草稿组合反例；不重复评分 | 深入完成 | 仅报告：补 GPU 移植证据，不改 Ch48 既有异步 proposal/verify 生命周期。 |

## 4. 证据与知识整合

### [SmoothCache](https://arxiv.org/html/2411.10510v1)

v1 §2.2 / 式 4 把缓存对象定为残差连接前的模块输出；小校准集计算历史步输出与当前全算输出的相对 L1 偏差，对同类型模块层聚合，按一个门槛决定最近重算锚点何时可沿用。采样时表不随实时样本调整：免重训不是免校准，同类型一起刷新也不证明误差不跨层累积。§3 Tables 1–3 与 §4 比较 DiT-XL、OpenSora v1.2、Stable Audio Open，各自绑定原 solver / 步数；单 H100 80GB 的速度测量取 50 次均值，图/视频/音频指标不可合并。图像高阈值有可见失真，OpenSora 的较高 MAC 降幅没有等比例兑现为时延。Ch24 已区分 exact condition KV 与依配置识别的近似轨迹缓存，包含 staleness、刷新锚点和质量预算；本篇补模块级实例，不增独立原则。

### [SAM Decoding](https://arxiv.org/html/2411.10666v1)

v1 §3.1–3.4 / App. A 将语料建静态 SAM，请求 prompt 和已确认 token 建动态 SAM；匹配状态随已确认前缀推进，沿 suffix link 退回，最长后缀的后继只作草稿；匹配不足时交给辅助 drafter。摊销常数是状态推进，不包括静态构建、内存、取后继、host 调度或目标验证。§4 Tables 1–3 为 Vicuna-7B-v1.3、FP16、greedy、batch 1、RTX A6000 48GB；Spec-Bench 组合的收益集中在多轮、摘要、RAG 等重复度高的子任务，不能把与 AR 的组合倍率全归自动机。未验证生产并发、随机采样或跨请求状态隔离。Ch48 已把历史子串/n-gram 数据结构、状态维护与 target 的 verify/commit 权限分开；此实现保留在日报作对照。

### [MustDrop](https://arxiv.org/html/2411.10803v1)

v1 §3.3–3.5 在视觉编码端合并高相似邻近 token 并以 CLS 读数保护一组锚点；prefill 同看整体文本相关性和最相关单词，避免平均分抹掉局部细节；decode 用最末层仍保留的视觉集合约束较浅层的视觉 KV，而不是每输出一步重读原图、重新找全局 top-k。§4 Tables 1–6 的 LLaVA-1.5/Next-7B 和 Video-LLaVA 对照、TextVQA 阶段消融与效率表支持三阶段作用不等价；压缩比例、FLOPs、KV bytes、任务质量和墙钟分别看，留存启发式不认证细字、位置或长答案不丢。Ch23 当前已分别拥有局部合并、语言相关性与 prefill/后续读取寿命权衡，不从单组模型的浅层 KV 策略推出通用放行。

### [SageAttention2 Technical Report](https://arxiv.org/html/2411.10958v1)

只用 v1 §3–4。QK 用 warp 粒度 INT4，先做 Q/K 平滑，Q 去均值后补回对应分量；softmax 后的未归一 `P̃` 与 V 走 FP8，V 平滑针对作者在 Ada 上观测到的有限累加精度，敏感层/去噪步回到 INT8+FP8 路径。端到端任务表与 RTX 4090/L20 的 kernel 曲线分列；后者改变 head dim、长度和 causal mask，局部 OPS 不能换算为 serving 延迟。单 per-tensor INT4 的视频模糊与 MMLU 反例说明“4-bit”本身不赋予数值资格。旧 [SageAttention](https://arxiv.org/abs/2410.02367) 已有 8-bit 方法；v1 不借后来 per-thread 版本或 11/21 代码发布。Ch49 已解释 QK/PV 各自缩放轴、softmax 归一及高精度路径要一起验，不把此份 warp 配方写成通用默认。

### [MoE-Lightning](https://arxiv.org/html/2411.11217v1)

v1 §3.2–3.3、§4.1–4.2 与 §6.2：保留逐层装载及原 router，prefill GPU 计算后可把 KV 放 CPU；decode 的典型工作点让 CPU 做 attention，GPU 消费 paged 专家权重做 FFN，搭配 I/O 与 microbatch。HRM 用 CPU/GPU 计算屋顶、两端内存和链路屋顶筛策略，不等实测内核总延迟。§5 Figures 7–8/Tables 2–4 使用 T4 16GB、L4 24GB 和多 T4，Mixtral/DBRX、MT-Bench/HELM，MT-Bench 输出 32–256 token；保同 padding 比较与 variable-length 路径分列，不从更大的 headline 比值分离整个 pipeline 的单因果。长 prompt CPU attention 亦可变瓶颈；§6.3 变更硬件规格后的策略比较含模型分析，不能当相关高速系统的实测。Ch54 已要求按权重、KV、设备带宽、执行位置和真实 workload 结算 offload，故不把作者选择固化为生产通用 policy。

### [Topology-aware Preemptive Scheduling](https://arxiv.org/html/2411.11560v1)

v1 §2.2–3.4 / Fig. 3 / Algorithm 1 的例子是：两个候选节点释放相同总资源，却只有一个释放集符合高优任务的 NUMA 要求。FlexTopo 图把 socket、NUMA、CPU core group 与 GPU 的拓扑和当前占有对应；Guaranteed Filtering 剔除拓扑不合法放置，Best-effort Sorting 比较仍可运行方案的亲和质量。增量 victim 组合搜索缓解枚举，不证明最坏复杂度改变；控制面拓扑更新与牺牲恢复仍计代价。§5 区分模拟（主要性能证据）和近生产部署后的分配分布，作者的“scheduled performance”不可替作 TTFT/p99/SLO。Ch63 已保 Filter/Score、局部性与复原连续拓扑处置，并明确抢占不是回收任意整数张卡；该 CRD 与启发式留于日报。

### [BitMoD](https://arxiv.org/html/2411.11745v1)

v1 §III–IV / Algo. 1 / Table IV：把低比特浮点的冗余负零码留给四个可选额外数值之一，逐权重组按误差选择，以 2-bit 标记加 8-bit 组 scale；因此不能只保一个每通道 scale 或把组的整数部分和相加后统一反量化。专用 PE 先按组 metadata 把 FP3/FP4 译成共用 bit-serial 项，消费 FP16 activation，并在累加组贡献前还原该组，不能把这个路径直接交给常规 INT GEMM。§V 的六模型 Wikitext-2/C4 perplexity 和零样本分类隔离量化质量，3-bit 仍有退化；与 ANT/OliVe/FP16 的芯片吞吐和能耗不是产品实测，而是 RTL 校验和 TSMC 28nm 综合参数驱动的 cycle-level 模拟，在同 compute area、相同激活/权重缓冲规模下比较。只保留该 co-design 实例，不移植格式或倍率到通用 GPU，不把作者近似无损配置写成数学无损。

### [Drowning in Documents](https://arxiv.org/html/2411.11767v1)

v1 §3、§4.1–4.3（Figures 3–7）、§5、Limitations。对每个 query 固定同一首阶段排序，扩它的 top-`K` 供 reranker 重排，输出仍以 Recall@10 评估；pool oracle 与真实重排分别画线。池内真相关项可不减少，而新纳入的高分误判可以把已有正例挤出前 10。另做全库精确打分对照，是不同实验，不与 top-`K` 同义。五个公开学术切片与三个 enterprise 集，query/doc 截 512 tokens、负例最多 10,000；部分企业 BM25 切片随深度反而改善，不能一律设 100 或宣称所有重排器失败。滑窗 listwise 是有限对照且有额外调用/失败回退，闭源模型训练数据不透明，研究不证明最终 reader 答案、通用生产收益或质量回归根因。

实际写入 [Ch76 Reranking 与 Context Packing](../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) 前部，标记 `SF-2024-ARXIV-2411-11767`。保固定出库预算、同序初检候选深度扫描、pool oracle 与实际 rerank 分责，并把 reader/代价验收留在真实链路。书稿与原文交叉复看不提供通用 `K`。

### [PipeInfer v2](https://arxiv.org/html/2407.11798v2)

旧 [v1](https://arxiv.org/html/2407.11798v1) 的验证权、并发 speculative verification 和 early cancellation 不是本日新增。11/19 替换公告的 v2 §VI/Table III–IV/Figs. 9–10 新增异构 GPU/CPU 配置和多组 target/drafter 比较，四 GPU 实验多数组合的生成速率改善，唯一不占优的 Dolphin 2.9 70B/8B 反例不应抹去，也不归成为整个 Llama 3 家族定律。GPU 实现依赖重构后的 llama.cpp，不能把新 GPU 与旧 CPU 对照合并归因。只采实现可移植性与配对失败的有限证据，无线上并发、SLO 或跨后端优势结论；Ch48 的既有 staleness/cancellation 与目标验证边界不改。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在授权条件实际变化时定点重开。

外部终态保留项：用户暂停的 Hunyuan 整源与指定 Google/OpenReview 项只在用户明确解除后定点重开；没有搜索标题或镜像。这些保留项不用于正面证据、不进入 Books，不支撑无遗漏断言。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch76 的实际写后回读由独立于书稿写入者的作者完成。

结论：通过

核对原公告页的日期/分段、九个保留家族的贡献和证据界限、机构源截止和代表性排除。抽查当前榜与历史公开同核稿，MetaLA、Re-examining ICL 等不重计；Anthropic 夹点按实际 UTC 字段换日。SageAttention2 区分新 QK/PV 格式和旧 SageAttention，BitMoD 只采用按组码本和专用消费路径，PipeInfer 区分 v2 同 GPU 加入的反例与旧 CPU 结果。Ch76 非写入者核对同候选池深度与固定输出预算、实际操作点及前后论证。V3、日期和空白检查不代替语义验收。
