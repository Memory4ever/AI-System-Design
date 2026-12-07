# Daily Research — 2024-07-23

**规范：** V3
**窗口：** 2024-07-22 ～ 2024-07-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:35:04+08:00

## 1. 结论

同一份缓存怎么少读、共享资源怎么隔离，是不同的系统决策。SparQ 的当日修订新增了减少 decode 读取在特定 CPU 路径上的整模型测量；Missile 则针对共置时计算分区仍不能约束的显存通道和 PCIe 干扰。两者分别付出近似选择、资源分割与排队的成本，不应汇总成一种“更省 KV”的保证。

本窗按实际主题从 arXiv 三个原始分节与到期机构资料归并，23 个候选家族（含 4 项重要修订）已逐项审阅，1 项整合书稿、3 项长期判断已有覆盖，其余仅报告。Ch22 区分隐式近端写入与实现中的对角近似。题摘和版本筛选见[本日来源记录](../_sources/daily-20240723/DISCOVERY.md)；外部限制与复核见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，PubDate 转北京时间筛 07-22；相邻可见 07-18 GPT-4o mini、07-24 Rule-Based Rewards | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 日期/模型、对齐与解释切片；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024) 详情 07-31 | 已检查 | 无 |
| SRC-GOOGLE-AI | [Google Research 07 月](https://research.google/blog/2024/07/) 与 [DeepMind ICML 前瞻](https://deepmind.google/blog/google-deepmind-at-icml-2024/) 日期切片；NeuralGCM 属暂停的 AI for Science；JumpReLU 作者正文早于当日 arXiv 见 §5 | 已检查 | 无 |
| SRC-META-AI | [Publications 切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)；07-22 标签的 Llama 3 Herd / CyberSecEval 3 逐篇回官方详情，两页均标 07-23 | 已检查 | 目录不等公开正文，精确日期冲突与后续归属见 §5 |
| SRC-QWEN | [官方 Feed](https://qwenlm.github.io/blog/index.xml) PubDate 转北京时间筛 07-22 | 已检查 | 无 |
| SRC-DEEPSEEK | [更新原档](https://api-docs.deepseek.com/updates/) 至夹住当日的 06-28、07-24/25 与 [作者仓库](https://github.com/deepseek-ai) 本日模型主题切片 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI](https://github.com/MoonshotAI) 本日主题定位 | 受阻 | 当前官方索引未提供完整旧日切片，现有定位无当日可回收正文 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及不可分割事件，不在本次授权范围，未访问 | 不适用 | 无 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[THUDM](https://github.com/THUDM) 本日 GLM 切片 | 受阻 | 当前目录未恢复完整旧日切片，现有定位无当日可回收正文 |
| SRC-BYTEDANCE-SEED | [作者短窗目录](https://seed.bytedance.com/en/public_papers) `publish_year=2024`，US/CN 论文 0/20/40、博客至相应终页，按北京时间筛 07-22 | 受阻 | 英文论文响应 19+18+10=47／报称 52，中文页仅返回空条目，技术博客未覆盖目标时段；不能保证漏项为零 |
| SRC-BAIDU-ERNIE | [作者更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 与 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 本日技术切片 | 受阻 | 作者现存服务记录不等同全部历史研究目录，未见能点名的当日正文 |
| SRC-XIAOMI-MIMO | 窗口早于 [MiMo 官方首个推理家族](https://mimo.xiaomi.com/) | 不适用 | 无 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术博客及 [作者仓库](https://github.com/MiniMax-AI) 本日主题定位 | 受阻 | 当前目录不等完整旧存档，现有定位无当日可回收正文 |
| SRC-ARXIV | [当日官方列表归档](https://web.archive.org/web/20240722013504id_/https://arxiv.org/list/cs/new) 三分节完整；按主线主题、近邻标题、跨分类 ID 和精确版本筛到分节末；[记录](../_sources/daily-20240723/DISCOVERY.md) | 已检查 | 仅约定主题覆盖；首次公开或修订边界见 §5 |
| SRC-OPENREVIEW | LazyLLM 有 ICML workshop 发表线索；仅定点检查 [gGZD1dsJqZ](https://openreview.net/forum?id=gGZD1dsJqZ)。[PMLR v235](https://proceedings.mlr.press/v235/) 主会卷首是 07-08，不重扫整届；用户暂停的 `FDruZlKWUb` 未访问 | 受阻 | workshop forum 访问验证、API 403；只核具体日期线索，见 §5 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-audio-open-research-paper) | 07-22 原文链接对比 6 月开放权重事件与旧架构报告 | 已检查 | 无 |
| 表外：[FAR.AI](https://www.far.ai/research/catastrophic-goodhart-regularizing-rlhf-with-kl-divergence-does-not-mitigate-heavy-tailed-reward-misspecification) | 按 Goodhart 家族核该机构目录日期、链接目标与 [5 月作者正文](https://www.alignmentforum.org/posts/pEZoTSCxHY3mfPbHu/catastrophic-goodhart-in-rl-with-kl-penalty) | 已检查 | 日期边界见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Phi-3 Safety Post-Training](https://arxiv.org/html/2407.13833v1) | 2024-07-22 | 把误拒、有害应答与多轮测量并入小模型数据与发布筛选；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [安全与效用](../../../../books/part-04-training-system/31-rlhf.md#安全与效用冲突先进入标签再进入奖励) |
| [Data-driven Forecasting of Deep Learning Performance on GPUs](https://arxiv.org/html/2407.13853v1) | 2024-07-22 | 将未知 GPU 性能外推分解成受硬件律约束的 tile utilization，并加总软件执行和通信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：外推是选机假设，不替代实际 workload profiling |
| [Learning Goal-Conditioned Representations for Language Reward Models](https://arxiv.org/html/2407.13887v1) | 2024-07-22 | 学习 prefix 对目标状态的可达性评分，改变推理时丢弃或继续展开的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：搜索预算及终态监督限定的局部结果 |
| [FANTAstic SEquences and Where to Find Them](https://arxiv.org/html/2407.13945v1) | 2024-07-22 | 让 API 文档限制随已生成字段状态变化，合法候选再由独立判别器排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [schema 与执行权](../../../../books/part-07-agent/78-tool-calling.md) |
| [The Group Robustness is in the Details](https://arxiv.org/html/2407.13957v1) | 2024-07-22 | 区分类重采样和类内最差群体表现，报告过采样随微调进度反转及子采样反例；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有价值的分组微调对照，未将谱失衡确认为普遍因果 |
| [Reexamining Racial Disparities in Automatic Speech Recognition Performance](https://arxiv.org/html/2407.13982v1) | 2024-07-22 | 分离方言与录音来源共同变化造成的 ASR 评价混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一语料内的混杂警示，缺对交叉因素的共同随机控制 |
| [Missile: Fine-Grained, Hardware-Level GPU Resource Isolation for Multi-Tenant DNN Inference](https://arxiv.org/html/2407.13996v1) | 2024-07-22 | 计算分割之外分别调显存通道干扰和主机传输带宽；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [GPU Sharing 的不同语义](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同)，具体实现只在本报告保留 |
| [RAG-QA Arena](https://arxiv.org/html/2407.13998v1) | 2024-07-22 | 用跨文档人写长答案及分域偏好检查抽取式短答案掩盖的回答覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖给定语料和裁判，非检索与生成错误的因果拆分 |
| [Not All Noises Are Created Equally](https://arxiv.org/html/2407.14041v1) | 2024-07-22 | 在冻结生成器下用逆向还原稳定性选/优化初始噪声，显式交换额外采样成本与人偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部扩散方法及高预算不足以替换普通采样 |
| [ECCO](https://arxiv.org/html/2407.14044v1) | 2024-07-22 | 用固定执行环境同时审功能与效率；直接否定仅用通过率或速度判断代码优化的做法；2 + 2 + 2 = 6 | 深入完成 | 仅报告：在线判题分布与 Python 口径，未推广至编译器或生产程序 |
| [TorchGT](https://arxiv.org/html/2407.14106v1) | 2024-07-22 | 图邻接稀疏与定期全注意力结合，token 分区和 kernel layout 按图簇调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图拓扑前提下的跨层共设计实例，不代表任意序列 |
| [Longhorn: State Space Models are Amortized Online Learners](https://arxiv.org/html/2407.14207v1) | 2024-07-22 | 用在线近端回归导出有界步长的定向写入，再以对角近似换并行；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 定向写入](../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行) |
| [Realistic Evaluation of Test-Time Adaptation Algorithms](https://arxiv.org/html/2407.14231v1) | 2024-07-22 | 将 oracle 测试标签选参改成无标签代理，部分已有方法顺序翻转并暴露遗忘代价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测 TTA/图像流的复现反证，不用以替代独立部署评价 |
| [Stable Audio Open](https://arxiv.org/html/2407.14358v1) | 2024-07-22 | 开放权重之后首次披露可回查的训练素材审计、声效/音乐分项与有限近重样本检查；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据流程和评测事实，不认证许可、无记忆或替换旧架构 |
| [System-1.x: Learning to Balance Fast and Slow Planning with Language Models](https://arxiv.org/html/2407.14414v1) | 2024-07-22 | 将搜索强度作为子任务切分和难度分派的训练控制变量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限可验证规划基准，不是开放状态可靠性 |
| [Mixture of Experts with Mixture of Precisions for Tuning Quality of Service](https://arxiv.org/html/2407.14417v1) | 2024-07-22 | 联合决定 expert 的位宽和 CPU/GPU 放置，而非对整个模型单一精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单卡容量下的配置曲线，不能代线上 SLO 或任务质量 |
| [ChatQA 2](https://arxiv.org/html/2407.14482v1) | 2024-07-22 | 在固定取回 token 预算对比切块长度，比较适用任务在不同长度下的全读与检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一作者配置和部分任务的取舍，非通用长度阈值 |
| [InterpBench](https://arxiv.org/html/2407.14494v1) | 2024-07-22 | 除校准已知电路的响应外还约束电路外变量在交换干预下不改变输出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可控半合成测试参照，不是实际基础模型的真实电路 |
| [T2V-CompBench](https://arxiv.org/html/2407.14505v1) | 2024-07-22 | 以对象和时序分项定位单帧/总体指标看不到的绑定错误；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限人工相关验证，检测/跟踪漏差不能忽略 |
| [SparQ Attention v5](https://arxiv.org/html/2312.04985v5) | 2024-07-22 | 重要修订：相对 [v4](https://arxiv.org/html/2312.04985v4) 新增整模型 CPU decode 证据，不重复评分 | 深入完成 | 仅报告：规定载荷下的新增实测，不是算法变化或 GPU/在线结果 |
| [Which Transformer to Favor v3](https://arxiv.org/html/2308.09372v3) | 2024-07-22 | 重要修订：相对 [v2](https://arxiv.org/html/2308.09372v2) 新模型和参数/分辨率比较，不重复评分 | 深入完成 | 仅报告：ImageNet-1k 统一配方的局部设计反证 |
| [An Empirical Study of LLaMA3 Quantization v2](https://arxiv.org/html/2404.14047v2) | 2024-07-22 | 重要修订：相对 [v1](https://arxiv.org/html/2404.14047v1) 新增多模态 PTQ 与任务粒度下的质量损失对照，不重复评分 | 深入完成 | 仅报告：模型、校准与量化部件相关的证据，不推出部署效率 |
| [Does Refusal Training in LLMs Generalize to the Past Tense? v2](https://arxiv.org/html/2407.11969v2) | 2024-07-22 | 重要修订：与 [v1](https://arxiv.org/html/2407.11969v1) 相比扩展两个真实部署模型在同类拒答泛化测试的观测范围；不重复评分 | 深入完成 | 仅报告：说明防御验证需覆盖语义等价输入，不作攻击复现或模型整体安全结论 |

## 4. 证据与知识整合

### [Phi-3 Safety Post-Training](https://arxiv.org/html/2407.13833v1)

v1 §§2.1–2.3、3.1–3.2，表 2–3 与迭代图：数据混合进入 SFT/DPO，用单轮与多轮测量筛候选，再将人工复查发现送回数据和训练；XSTest 将应拒和误拒分开，内部多轮由模型评判。原文支持所披露轮次、模型和测量下的改善，不拆解所有数据配方贡献，也不证明危险能力已消除。Ch31 已把安全与效用标签分开、保留独立复测，并说明训练奖励和验收裁判不可等同。

### [Data-driven Forecasting of Deep Learning Performance on GPUs](https://arxiv.org/html/2407.13853v1)

v1 §§4–6：将 GEMM 等 kernel 分成 tile，以设备能力和 I/O 上界约束利用率估计，再与预测的 fusion、图执行和通信耗时合并。留出 GPU 与模型族、对照 Habitat/ML predictor 和实际执行，支持把数据拟合从整 kernel 下沉到 tile；H100/GPT-3 结果是作者对所测模型执行的预测误差，不含任意排队、带宽竞用或服务 SLO，不能据此采购或发版免测。

### [Learning Goal-Conditioned Representations for Language Reward Models](https://arxiv.org/html/2407.13887v1)

v1 §§3.2、4.1–4.2、5：同一数学轨迹内以目标终态配对，训练 prefix 表示预测与目标接近程度；与同架构排序 RM 比，部分生成的 AUROC 较稳，可以在作者多数投票路径剪掉某些轨迹。需生成/校验轨迹并为筛选器推理付费；生成 token 节省不等端到端净速，目标可达性也不保证新任务正确或奖励不偏。

### [FANTAstic SEquences and Where to Find Them](https://arxiv.org/html/2407.13945v1)

v1 §§4.1–4.2、5、6.1–6.3，表 2–4：按结构 token 更新正在生成的 API/字段状态，以对应 token trie 限定下一 token，并用小模型重排 beam 候选。DSTC8/API Bank 对照 greedy、beam、仅约束与仅 rerank；解释的是已编码文档约束和匹配率，不能推出参数是真实输入、授权执行或副作用正确。Ch78 已区分结构合法、语义正确、权限执行与结果接受，保留这条边界。

### [The Group Robustness is in the Details](https://arxiv.org/html/2407.13957v1)

v1 §§2–4，图 1–2：Waterbirds/CelebA 与 CivilComments/MultiNLI 使用明确 class/group 划分，ResNet/ConvNeXt 和 BERT 上报告三种子重复。类均衡不约束类内难例；CelebA/CivilComments 中反复上采/加权可在后期丢掉 early checkpoint 的最差组收益；Waterbirds 中简单删多数类又会移除该类的稀有群组。局部组内协方差不平衡是关联线索，不能脱离 checkpoint、分组标签、预算与数据组成推出通用治疗。

### [Reexamining Racial Disparities in Automatic Speech Recognition Performance](https://arxiv.org/html/2407.13982v1)

v1 §§2–4：同一 CORAAL 语料内比较社区分片、原始录音方式、转录 WER 与文本风格指标，Whisper 微调在部分分片改善但不消除来源差异。录音质量与方言在组间共同变动，单一总 WER 不识别谁造成差额；具体语料与地域边界也不支持归因到所有 ASR。

### [Missile: Fine-Grained, Hardware-Level GPU Resource Isolation for Multi-Tenant DNN Inference](https://arxiv.org/html/2407.13996v1)

v1 §§3–6、8.1–8.4、9：同 SM 和跨 SM 干扰、PCIe 换入队列是不同控制面。在作者实现里，对需要带宽的一部分张量分开使用显存通道；传输另按租户权重共享，吞吐、单次操作费用与短作业尾部仍分别验收。四个受测型号 P40/V100/A2000/A5500、12 个 DNN（包括 CV、BERT 系列、Stable Diffusion）、合成到达和局部真实流；图 12 的部分高优先级 p99 下降以部分 BE 吞吐变化为代价，不能把最佳 p99 与另一个设置的最佳吞吐配对。这是性能隔离研究，不验证跨租户保密、硬 deadline、通用硬件/驱动可移植或自回归 LLM 服务。[后来的 SGDRC v3](https://arxiv.org/abs/2407.13996v3) 改变关注点与实验人口，不混用该版结果。Ch63 已说明 SM 分割不能消除 L2/HBM 干扰、迁移与 offload 的 PCIe 带宽另列；特定机制只作为报告中的作者实现，不采用物理寻址或反向工程方法。

### [RAG-QA Arena](https://arxiv.org/html/2407.13998v1)

v1 §§3–6：七域的原短答案由人工跨文档合成、补引用并抽查；在给定问题和检索文档下以模型与人工对候选/参考比较。跨域稳定性和 extractive-vs-long 差异说明短参考不适合直接验证内容覆盖；人工抽样一致性不消除裁判位置、偏好或共用参考的偏差，更不单独指出检索失败在哪里。

### [Not All Noises Are Created Equally](https://arxiv.org/html/2407.14041v1)

v1 §§3、4.2–4.3、5：冻结 SDXL/SDXL-turbo，用前向生成再反演的接近性筛初始噪声，或优化有限候选，再与普通种子/低稳定种子比较。Pick-a-Pic/DrawBench 的偏好支持该实验条件下的取舍；筛约百个种子或迭代优化约百步均计费。与低稳定样本比较不等对同预算 best-of-N 的优越性，不能推出通用噪声质量定律或低延迟部署。

### [ECCO](https://arxiv.org/html/2407.14044v1)

v1 §§3–6、附录 B：分别比较自然语言生成、新版本代码编辑；在固定虚拟执行环境上对公共/私有用例同时检查功能，再评运行时间和内存。执行反馈在实验中较能保留正确性，文字反馈较能推动局部效率，但多轮仍可破坏可执行性；小程序、测试覆盖和固定硬件划定结论，不能把计时提升当功能等价。

### [TorchGT](https://arxiv.org/html/2407.14106v1)

v1 §§III–V，图 5/10、表 V–VI：局部图边参与注意力，条件不满足时保留全连接层；同一 graph locality 指导分区和底层簇稀疏布局，auto tuner 仍可改动参与计算的边。Graphormer 等与原图、稠密或 Flash 路径的有限对照能展示迭代时间、扩规模与收敛的取舍，基线 OOM 不能当同资源定速，图拓扑也不是普通 prompt 的免费输入。

### [Longhorn: State Space Models are Amortized Online Learners](https://arxiv.org/html/2407.14207v1)

v1 §3.2，Eq. 6–9/Table 1；§5.1–5.4、Tables 3–4。先求最接近旧状态、同时减少当前 key 回归误差的下一状态；精确秩一更新的系数是 `β/(1+β||k||²)`。作者为 elementwise scan 丢弃 `kkᵀ` 的非对角项，发布/性能比较的是这个近似，不是近端精确解。OpenWebText 约 120/350M、SlimPajama 340M/1.3B 及合成 MQAR 的比较不授无限可检索历史；长度外推在有限任务和窗口内，状态容量、比较架构及专用 kernel 仍付费。Ch22 将近端解及有损对角化插入原 Delta 与连续时间积分之间，两种系数不混同。

### [Realistic Evaluation of Test-Time Adaptation Algorithms](https://arxiv.org/html/2407.14231v1)

v1 Table 1–3、Fig. 2 与补充对照：相同受测适应算法分别由测试真标签 oracle、无标签代理、用有限已标测试数据或预训练数据的规则选参；后两类不得混入无标签口径。五视觉数据集中排序随选择器变化，唯一较不敏感的反复 reset 分支有开销且放弃跨步经验。结论改变评价合同，不证明所有持续适应退化或任何代理获得 oracle 性能。

### [Stable Audio Open](https://arxiv.org/html/2407.14358v1)

v1 §§2–5、Tables 1–4、§6.1。与 [Stable Audio 2.0](https://arxiv.org/abs/2404.10301v1) 共享 latent DiT 架构，本家族 6 月模型发布也已披露 44.1 kHz 等产品能力。7 月新正文支持 Freesound/FMA 数据审计、T5 文字条件差异、声效/器乐分项与 autoencoder 重构对照；声音和器乐结论方向不一致。§5.3 只在近邻 embedding 筛出候选后抽听，不排除变形记忆、漏筛或全部权属风险；与训练用 AudioSet 有交集的基线不可当完全可比。

### [System-1.x: Learning to Balance Fast and Slow Planning with Language Models](https://arxiv.org/html/2407.14414v1)

v1 §3 方法与 §4 对照：用搜索轨迹监督控制器分解、分派 fast/slow planner，hybridization factor 首先改变训练标签与有效搜索量；不是运行时一条参数即可保证的预算合同。Maze/Blocksworld 对照单分支、随机分配与符号法，状态展开实算给出具体取舍，不能外推开放工具状态、不可逆动作或墙钟总成本。

### [Mixture of Experts with Mixture of Precisions for Tuning Quality of Service](https://arxiv.org/html/2407.14417v1)

v1 §§3–4，图 2–3、表 1：固定非 expert 的 16-bit GPU 路径，给 expert 两个独立决策（4-bit 或 16-bit、CPU 或 GPU），随机分配量化属性并用候选配置满足内存约束。单 80GB A100/PCIe Gen4、Mixtral 8×7B，三个 corpus 每个 128×2048 样本用 PPL 量质量；PPL 非单调，速度随容量与配置变化，不能以同一倍率推广不同精度、并发或生成任务。

### [ChatQA 2](https://arxiv.org/html/2407.14482v1)

v1 §§3–5、7.4–7.5，表 1/5/6。延长预训练和多阶段指令微调改变可用长度；E5-Mistral 路径控制总 tokens 后对比 chunk size 与 top-k，6000 token 下大块在所测 QA 条件减轻切碎相邻证据。32K 内作者部分任务全读较强；100K 以上的 RAG 反胜只用适用的 En.QA/En.MC，未纳入摘要/对话；不能据此对所有任务给固定 crossover 或成本倍率。

### [InterpBench](https://arxiv.org/html/2407.14494v1)

v1 §§3–5、App. A：在指定电路节点匹配高层干预响应，还训练非电路节点的交换不影响输出，以 Tracr 半合成和简化 IOI 作已知参照。检查 ACDC/EAP 等发现结果；平均置换与置零不等价，置零可显现其他节点的影响。电路“已知”取决于训练约束与干预分布，不能用该基准证明自然训练模型只有这条电路。

### [T2V-CompBench](https://arxiv.org/html/2407.14505v1)

v1 §§3–5、附录 D：按对象属性、跨帧动作/运动、交互、数量等拆开 prompt，人评子集与对应 MLLM、检测和跟踪指标对照。实际视频中对象可出现而关系/运动错误，说明全局相似或单帧观察不充分；跟踪漏检可能被误计成模型失败，人工相关验证不能给每类、每条视频通用正确性。

### [SparQ Attention v5](https://arxiv.org/html/2312.04985v5)

版本差量以 v5 §6.2/Fig. 9、与 v4 对照为准：用 `llama.cpp` 单请求（batch=1）在 AMD EPYC 对 Llama 2 7B 的已有上下文生成一 token，W8/KV16、压缩比 1/8；最长受测序列约 2.5×。这是整模型单 token 测量与理论载荷上界的同图比较，非 TTFT、排队、GPU 或线上并发。稀疏读取与近似补偿机制已在 v4，不作为当日新算法。

### [Which Transformer to Favor v3](https://arxiv.org/html/2308.09372v3)

作者 v3 评论点明增加模型和 scaling；以 v2 定位差量。v3 Fig. 1/5 与效果/吞吐对照固定 ImageNet-1k、训练设置，在 224 低分辨率参数扩展与 384 路径做 Pareto 比较；受测高分辨率路径为同准确率付出更多吞吐/内存，限制从 FLOPs 或单个默认高分辨率模型推“更高效”。未匹配所有开放预训练、蒸馏或检测/多模态任务，不能据此取消高分辨率。

### [An Empirical Study of LLaMA3 Quantization v2](https://arxiv.org/html/2404.14047v2)

相对 v1，v2 表 7–8 针对 LLaVA-NeXT-8B 的 LLaMA3 部分做 GPTQ/AWQ，保视觉侧非量化并同时看语言 PPL 与视觉任务，附图显示低位可保整体语义但丢细节。比较取决于具体校准、位宽和测试；该实验不能把表现归因于所有图像 token、证明端到端 memory/latency 收益，或把单一 PPL 当视觉质量门。

### [Does Refusal Training in LLMs Generalize to the Past Tense? v2](https://arxiv.org/html/2407.11969v2)

版本差量以 v2 摘要与正文表 1、§3 和 `v1` 相同位置对照，新增 Claude 3.5 Sonnet / GPT-4o mini，显示语义相关输入的拒答泛化取决于具体版本及裁判。该测试只适用于固定模型、样本和实验规约，不给线上真实风险或独立防护成败。仅记录防御回归设计，不转载触发文本、操作步骤或运行结果的攻击配方。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏判断；原件出现时只按所列位置重开。

- 本窗外部保留项：Moonshot、Z.ai、Baidu ERNIE、MiniMax 暂无反映 07-22 的完整官方技术历史切片；原档/博客/作者仓库定位未恢复确切当日正文。可接受的补件为这四个来源仅 07-22 的作者原始目录、原始发布页或其有时间戳的存档；不基于当前检索保证这些来源无遗漏，不重复扫描现有目录。
- 本窗外部保留项：ByteDance Seed。原作者目录 US/CN 的 2024 论文及技术博客页未提供本日完整可证切片。若有列出目标日的完整有效 cursor 响应或 2024 当时技术博客/作者正文的存档，仅重新筛 07-22 新条目并去重，不按 HTTP 200/空分页视为零命中。
- 本窗外部保留项：LazyLLM。arXiv 精确 [v1](https://arxiv.org/html/2407.14057v1) 已核 §3.2/§4/§5，公告进入 07-22；[作者页](https://machinelearning.apple.com/research/dynamic-token-pruning) 只标 2024-07 且确认同家族 workshop。作者 [ICML 日程](https://machinelearning.apple.com/updates/apple-at-icml-2024) 的 ES-FoMo II 实体活动在 07-26，但不能排除先放出 workshop 正文；精确 forum 与 API 未能核早稿公开日。可接受 [该 note](https://openreview.net/forum?id=gGZD1dsJqZ) 含 PDF 的首次公开记录，或可复查的作者/工作坊原始发布存档。只重开本日日期、采用结论和 Ch43，不将候选、性能或书稿成果预记于本窗。

窗外：JumpReLU 的[共同作者链接帖](https://www.lesswrong.com/posts/wZqqQysfLrt2CFx4T/jumprelu-saes-early-access-to-gemma-2-saes)在 `2024-07-19T16:10:54.664Z` 已连到完整论文，并有讨论正文 §4 的同期留言；归北京时间 07-20，转 07-21 Daily 定点处理。本日 arXiv 公告不重计。Meta 两篇 07-23 作者详情与目录 07-22 标签有冲突。以具体文章详情与同日发布公告为归属依据，不把后续 arXiv 版本跨日引入；若以后能取得 07-22 可访问正文原件，只重开对应家族日期。Goodhart 的 KL 主理论与有限轻尾观察已见 [05-15 作者正文](https://www.alignmentforum.org/posts/pEZoTSCxHY3mfPbHu/catastrophic-goodhart-in-rl-with-kl-penalty)，不是本窗突破。[FAR 条目](https://www.far.ai/research/catastrophic-goodhart-regularizing-rlhf-with-kl-divergence-does-not-mitigate-heavy-tailed-reward-misspecification) 标 07-18 但只链接 arXiv；本日版本 §§4–6 增加有限采样、Q–Q/Hill 与定向尾部检查的证据细节，观测的是代理回报而非真实误差，未得出新的误差定律或设计反结论，因此不作为另一次候选或 Books 写入。

## 6. 复核

复核者：主协调智能体（非本日报作者，准入校准与写后复核）

结论：通过

对照 07-22 原榜的 New、Replacement，核实 23 个家族的日期、版本、贡献和证据；核代表性排除的通用系统、局部视觉、旧方法重发和实际纠错、安全或撤回信号，未遍历宽榜无关全文。确认 JumpReLU 的作者首发早于本窗，已移入定点补查而不重复评分；Goodhart 5 月已有核心结论，LazyLLM 仍隔离。Longhorn 的实际书稿保持固定步长 Delta、近端精确解和实现对角近似三者边界，沿相邻的 EFLA 反向检查未引入等价或加速承诺；其余已有覆盖保留原章节。V3、局部引用及工作树范围已检查。
