# Daily Research — 2024-01-27

**规范：** V3
**窗口：** 2024-01-26 ～ 2024-01-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:19:56+08:00

## 1. 结论

已恢复 01-26 北京时间来源窗的官方 arXiv 三段公告；555 是宽榜位置而非候选数。按范围、贡献和家族归并，23 项候选（17 项 New、1 项 Cross、5 项重要修订）均已审阅及独立复核。漏审的 #489 已补审并按评价边界采用：静态修补信号不能替代功能回归，mock 单测也不能签真实系统正确性，现有 Ch66 已覆盖。RaLMSpec 与 ServerlessLLM 的两处书稿写入分别落实了检索提议的验证责任和冷启动放置的接单时间，均已独立核对。机构缺档与原文未解冲突仅按 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)解析 1,441 个 item 并按北京时间复算，01-25～27 仅一项 01-25 | 已检查 | 限此 RSS；社区不是原始发布 |
| SRC-ANTHROPIC | [同期 Research 回放](https://web.archive.org/web/20240128223818/https://www.anthropic.com/research)可读可见目录，最近条目标 01-14；当窗官方域主题补检无直接原件 | 已检查 | 限所见 Research 目录，不作全站 News 覆盖 |
| SRC-GOOGLE-AI | [Google Research 1 月档](https://research.google/blog/2024/01/)混合输入 GEMM 是既有机制的算子复述；[DeepMind 目录](https://deepmind.google/research/publications/42394/)的 Learning Universal Predictors 仍有首公开正文日期疑义 | 受阻 | 当窗 DeepMind 正文载体或可限日的旧档缺失，不能以目录日期代正文 |
| SRC-META-AI | 当窗官方域补检、[同期 Research](https://web.archive.org/web/20240129125156/https://ai.meta.com/research/)提供主题与 curated 精选，并非日级目录 | 受阻 | 缺同主题、按日期可核的历史切片 |
| SRC-QWEN | [01-30 Blog 回放](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)解压复读，最近的 2024-01 日期为 01-25、01-23 | 已检查 | 限该官方 Blog 索引 |
| SRC-DEEPSEEK | [DeepSeek-Coder v1](https://arxiv.org/abs/2401.14196v1) 在本日 arXiv New #215；固定 README 和项目页提交历史已分开算法披露与论文证据 | 受阻 | §4 已审论文增量，机构日级目录不由这一篇推知，见 §5 |
| SRC-MOONSHOT | [同期 Kimi 回放](https://web.archive.org/web/20240129143743/https://kimi.moonshot.cn/)为前端壳，官方域补检没有 01-26 原始技术稿 | 受阻 | 缺同期开发者公告或作者纪要 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查询 | 不适用 | 授权排除，不是零发布 |
| SRC-ZAI | [官方纪要](https://www.zhipuai.cn/zh/news/8)正文确认 GLM-4 技术开放日为 01-16；不能用迁移后的 04-21 页面时间代发布 | 受阻 | 无按日可复查的同期 Research/GLM 目录；01-16 不是本窗 |
| SRC-BYTEDANCE-SEED | [官方 2024 论文/技术博客分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)到 `has_more=false`，所返实体日期无 01-26 | 受阻 | US 论文回 47 / 声明 52，CN 论文无实体，博客同有声明与返回差额；需同期目录或技术原件 |
| SRC-BAIDU-ERNIE | 核对[千帆 Python SDK 0.2.9](https://pypi.org/project/qianfan/0.2.9/)上传时刻与预发行标签差额；新增主要是客户端数据算子、存储适配与接口修正 | 受阻 | SDK 差分不等于 ERNIE 研究目录；未恢复同期技术列表 |
| SRC-XIAOMI-MIMO | [公司公开历史 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)为 2025-04 MiMo 首发 | 不适用 | 仅 MiMo，不泛化到小米所有研究 |
| SRC-MINIMAX | [发行人公司大事记 p.2](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)只证 abab6 在 2024-01；主题补检找到 01-16 转载线索，未取得当日目录原件 | 受阻 | 只在有同期定日技术稿/官方目录时重开，不把月级记录归 01-26 |
| SRC-ARXIV | [01-26 公告原件](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new)；三段至 #555，相关主题与版本差分见[作者收束](../_sources/daily-20240127/DISCOVERY.md#作者收束) | 已检查 | 非逐篇全文；具名保留见 §5 |
| SRC-OPENREVIEW | 定点核 DSnoT 的 [ICLR 同稿身份](https://proceedings.iclr.cc/paper_files/paper/2024/hash/0147d967a5db3b8dde08d2a327b24568-Abstract-Conference.html)与 [2023-10 作者稿](https://arxiv.org/abs/2310.08915v1)，同期出版社日期线索不证明首发 | 已检查 | 限此触发的论文，不对全会刊作覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LocMoE](https://arxiv.org/html/2401.13920v1) | 2024-01-26 | 联合专家偏置、容量和分组通信改变跨节点路由成本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#改写通信图需要显式模型身份) |
| [Accelerating Retrieval-Augmented Language Model Serving with Speculation](https://arxiv.org/html/2401.14021v1) | 2024-01-26 | 用每请求候选缓存及批量验证压缩迭代检索等待；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)，写后已复核 |
| [FP6-LLM](https://arxiv.org/html/2401.14112v1) | 2024-01-26 | 预打包与片上升精度把六位存储映射到 FP16 执行；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [ServerlessLLM](https://arxiv.org/html/2401.14351v1) | 2024-01-26 | 冷启动调度消费 checkpoint 位置、排队和可重算前缀的迁移代价；2 + 3 + 3 = 8 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag)，写后已复核 |
| [An Adaptive Placement and Parallelism Framework for Accelerating RLHF Training v2](https://arxiv.org/html/2312.11819v2) | 2024-01-26 | 重要修订：删去自动 Planner，保留可指定的布局与执行引擎；不重复评分 | 深入完成 | 仅报告：撤销自动选参归因，不是部署原语新增 |
| [BiTA v2](https://arxiv.org/html/2401.12522v2) | 2024-01-26 | 重要修订：补齐两类任务上的同模型树形对照，观察到宽树继续扩张反而变慢；不重复评分 | 深入完成 | 仅报告：扩大原有实验边界，不把既有方法算新机制 |
| [Diffusion Language Models Generation Can Be Halted Early v3](https://arxiv.org/html/2305.10818v3) | 2024-01-26 | 重要修订：熵阈值退出条件取反，KL 伪码与正文仍冲突；不重复评分 | 深入完成 | 仅报告：更正复现条件，不采尚未确认的算法实现 |
| [Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs v2](https://arxiv.org/html/2312.05934v2) | 2024-01-26 | 重要修订：新增史前史切片和时事题的可推断性警示，部分原行变化；不重复评分 | 深入完成 | 仅报告：限定已有评测结论，不推成 RAG 或微调的通用排序 |
| [Can LLMs Patch Security Issues? v2](https://arxiv.org/html/2312.00024v2) | 2024-01-26 | 重要修订：新增原不安全代码切片的功能单测结果与 mock 局限；§4 补母事件审阅，本窗不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#规格演化要求同时保护存量行为和新义务)，不改 Books |
| [DeepSeek-Coder v1](https://arxiv.org/html/2401.14196v1) | 2024-01-26 | 新增同检索条件的仓库级与文件级训练取样对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能归因到依赖排序、FIM 或去重中的任一单项 |
| [The Calibration Gap v1](https://arxiv.org/html/2401.13835v1) | 2024-01-26 | 分报内部概率与读者读完解释后的置信度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定选择题和人群的测量边界 |
| [WebVoyager v1](https://arxiv.org/html/2401.13919v1) | 2024-01-26 | 在授权环境分别验在线任务终态与自动判断的替代误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage) |
| [Towards Uncertainty-Aware Language Agent v1](https://arxiv.org/html/2401.14016v1) | 2024-01-26 | 以已校准代理量选择是否查询，分报准确率与查询数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：测试集统计及 gold oracle 不代表在线可用 |
| [CompactifAI v1](https://arxiv.org/html/2401.14109v1) | 2024-01-26 | 用张量化局部低秩与再训练交换权重容量和执行开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小范围摘要重训，不据其批准推理容量 |
| [RomanSetu v1](https://arxiv.org/html/2401.14280v1) | 2024-01-26 | 对照改输入文字与改词表之间不同的 token 利用方式；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡) |
| [Deconstructing Denoising Diffusion Models v1](https://arxiv.org/html/2401.14404v1) | 2024-01-26 | 用累计消融证明表示目标和生成目标可方向相反；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ImageNet 线性 probe，不当生成质量保证 |
| [Multimodal Pathway v1](https://arxiv.org/html/2401.14405v1) | 2024-01-26 | 将非配对源模态的权重作为训练时输入，验层对应关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 ViT-B 路径与下游任务 |
| [Is Temperature Sample Efficient v1](https://arxiv.org/html/2401.13875v1) | 2024-01-26 | 区分 Gaussian MoE 的密度估计与门控参数辨识；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不等于神经网络 Top-k 路由收敛 |
| [TPD v1](https://arxiv.org/html/2401.13849v1) | 2024-01-26 | 教师把学生错题归纳为部署前提示约束而非在线裁判；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线准备成本与任务内复用范围不明 |
| [StyleInject v1](https://arxiv.org/html/2401.13942v1) | 2024-01-26 | 在残差微调之外验输入依赖的风格方差调节；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同原模型体系、有限评价，不推广到 LLM adapter |
| [BootPIG v1](https://arxiv.org/html/2401.13974v1) | 2024-01-26 | 用参考图分支换掉每个新个体的在线微调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：身份、提示关系和离线再训练预算不可合并 |
| [ICE v1](https://arxiv.org/html/2401.13996v1) | 2024-01-26 | 可修订的流程参考与可直接执行的工具流水线分别复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同分布测试及其成本口径 |
| [Unitxt v1](https://arxiv.org/html/2401.14019v1) | 2024-01-26 | 用显式接口把任务数据、模型格式和分数分解再组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：接口复用不担保指标跨设置可比 |

## 4. 证据与知识整合

本节是作者证据审阅与章节比较，不是独立校准或 PRE。

未找到有效旧审阅的四个母事件首次在此判断、各计一次：APP v1（在 RLHF 子阶段间选择交织或拆分，不能把设备策略和自动求解器混为一体）、BiTA v1（同一模型提出并验可裁剪的候选树，受验证开销约束）、DLM 停步家族（连续扩散的采样工作量/文本质量权衡，v2 将固定预算扩到自适应停止）、FT/RAG v1（在同模型上把参数注入与查询时上下文分开比较，不能当等预算结论），各为设计 2、触达 2、持久 2，共 6 分；证据及限制见各项。不改母事件日期，也不为当窗修订另计分。

### [LocMoE](https://arxiv.org/html/2401.13920v1)

v1 §3.2 同时改变 gate/locality loss、专家容量设定和 group-wise All-to-All overlap，不能把整个 epoch 收益归给 locality 一项。§4、Appendix C/D/E 是 MindSpore 2.0.0、PanGu-Sigma、64/128/256 Ascend 910A；Fig. 10 在 64/128 配置支持联合路径，但 256 配置仍未超过 HashMoE；16 experts、每 epoch 8 steps，不能作为规模外推。质量有领域人工评分，App E 每任务筛 30–80 项，不能以作者“无精度退化”替代广域质量或 held-out 路由稳定性。Appendix A.1 将 dot-product 排名换成 cosine 排名时须控制 gating 权重范数；正交本身不推出等范数，不直接推广容量结论。[MODEL-MOE「改写通信图需要显式模型身份」](../../../../books/part-02-model/21-moe.md#改写通信图需要显式模型身份)已写明限制局部通信会改变可用专家容量、造成碎片、需要重验 checkpoint 和质量，且原全局路由仍可更优；该节另一个分支的组间 reduction 不是 LocMoE 实现。本文的特定设备反侧保留在日报，不新增容量公式。

### [Accelerating Retrieval-Augmented Language Model Serving with Speculation](https://arxiv.org/html/2401.14021v1)

v1 §3 用请求级局部缓存提出检索候选，真实索引批量核验，中途首处不符时回滚候选生成，不能把近似索引结果当成精确 corpus ground truth，也不能从文档一致直接推出任意随机解码逐 bit 一致。§5.1–5.2，Table 1：Oracle 单 A10/15 CPU、GPT2-medium/OPT-1.3B/LLaMA-2-7B、四个 open-domain QA 数据集各 100 题、最大 prompt/output 512/128 tokens、检索 chunk 上限 256、基线每 4 个 token 查一次。LLaMA-2 的 ADR 下朴素固定步长为 0.58x，组合为 1.04x；有异步验证的结果含理想时延估计，非全程 wall-clock。App A.1–4 说明批查询延迟曲线及首错位置共同决定摊销，Table 2 中 ADR/LLaMA-2 将预取从 20 加至 256 由 0.58x 退至 0.34x。App A.3 叙述对 EDR 组合次序与 Table 4 的具体数值不一致，不采用排名叙述。生产并发、精度、SLO：Not Disclosed；吞吐不可由延迟倍率推出。

按[独立写前复核](../_sources/daily-20240127/INDEPENDENT_BOOKS_PRE.md)，已在 [Ch76 多跳检索停止条件](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)的 binder 后补一段：请求内缓存只提议，原检索器批核后只提交一致的依赖前缀，首错丢弃受影响后缀并按原结果恢复。执行一致不授 grounding 或充分性；批核/重算均计费，保留原串行路径。实际段落已通过[独立写后复核](../_sources/daily-20240127/INDEPENDENT_BOOKS_POST.md)，仅覆盖此处书稿写入。

### [FP6-LLM](https://arxiv.org/html/2401.14112v1)

v1 §§4–6 表明它以预重排/位打包规整显存读取，由 SIMT 在寄存器解包升为 FP16，再交原生 Tensor Core；不是原生 FP6 乘法。§7 Fig. 12 的 LLaMA-70B 对照是 DeepSpeed 中 W6A16 的单张 A100 80GB 对 FP16 的两张 A100 80GB，0.5K prompt/1.5K 输出、忽略 EOS，离线固定 batch 至 32。作者报 1.69–2.65x 是 tokens/GPU-second，包含卡数、TP、NCCL 与 MHA 的变化，不是同配置加速。Fig. 13 OPT-30B 同 GPU、同 batch 1/2/4 是 1.91/1.84/1.72x；4.05x 使用不同最大 batch（16 vs 4），不并账。Fig. 14 的 LLaMA-13B 线性层 2.11x 而总体平均仅 1.23x，非 kernel 成本仍在。§3 Tables 1–2 借用其他研究的 PPL/JavaScript pass@1 对照，并非同批性能实验对量化后 70B 的直接同质量验收；线上到达率、SLO：Not Disclosed。[INFER-TENSORRT-LLM「从表示压缩到可执行路径」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已有驻留大小、显存中间流量、转换热路径和非量化算子的完整分账；此处的 6 位拆包及 1 GPU/2 GPU 量级只作历史受限实例，不作为新一般机制或部署配置。

### [ServerlessLLM](https://arxiv.org/html/2401.14351v1)

v1 §§4–6 把可并行读取 checkpoint 的实际位置与 I/O 队列输入调度；迁移先加载目的实例，再用已生成 token 重算 KV，并补齐源端余量，而非直接搬 KV。§5.3 的故障段两段都写 src failure，不替作者补故障语义，也不承诺零停顿或随机生成等价。§7.1、Fig. 10：集群为 4 台各 4 A40、10GbE，按 Azure trace 建模并混合采样 GSM8K/ShareGPT，输入上限 1024 tokens；OPT-6.7B/GSM8K 的平均模型启动 0.8s，对 Ray Serve 12.1s、缓存变体 8.2s，均不是端到端请求 p95。§7.3 Fig. 8 在 ShareGPT 高压点所有比较调度器均超时，Fig. 9 有随机可用优先优于 locality 的实例，DRAM 容量和等待可能反转选择。A5000/FP16/NVMe 的冷读微基准不与集群结果合并。

按[独立写前复核](../_sources/daily-20240127/INDEPENDENT_BOOKS_PRE.md)，已在 [Ch56 完整副本弹性](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag)原完整副本论证与临时流水之间补一段：对照本地排队和远端加载的接单时间，计入 checkpoint 层级、I/O 排队与加载、目标就绪以及可重算前缀的交接代价。它不是临时层流水或直接搬 KV；无法可靠重建时保留原路径或暖副本。实际段落已通过[独立写后复核](../_sources/daily-20240127/INDEPENDENT_BOOKS_POST.md)，仅覆盖此处书稿写入。

### [An Adaptive Placement and Parallelism Framework for Accelerating RLHF Training v2](https://arxiv.org/html/2312.11819v2)

当窗 Replacement #500，[v1 §V-C/Fig. 6](https://arxiv.org/html/2312.11819v1#S5.SS3)曾把自动资源搜索列为第三组件；v2 §IV 的框架只剩布局策略与执行引擎，保留 Interleaving/Separation 及其成本约束，不能再用论文作为具备自动性能搜索的原始证据。此为正文修订，不假定仓库实现曾有或已删除 Planner。v2 §V-B Table II 的 33B、4×8 同构配置 0.93→4.76 samples/s，只比较指定布局与 DeepSpeed-Chat 平铺路径；表值比约 5.12，正文写约 4 倍，不据此提供稳定倍率。Table III 增加 8 张 V100，不是等卡预算。额外 shadow 副本限制小集群，数据传输、生成阶段 TP 与 placement 同时变化，训练收敛不能由速度表推断；这里只保留缩小后的可用证据范围，未改 Books。

### [BiTA v2](https://arxiv.org/html/2401.12522v2)

01-26 Replacement #533；[v1 §3.2 与 Table 4](https://arxiv.org/html/2401.12522v1#S4.SS3.SSS4)已有只延伸首选分支的树和 XSum/MT-Bench 树形对照。v2 App. B 的前两轮示意与伪码把既有机制写实，不是新路径；App. C Table 9 的新增量是相同对照移至对话 CIP 与代码 HumanEval-X。LLaMA-2-7B、单 A800 80GB、batch=1、greedy、生成 tokens/s 对 Hugging Face Transformers AR 基线；精度及长度上限未披露。CIP 中全树 k=2 为 2.14×、k=4 降到 1.50×、精简树为 2.29×；HumanEval-X 对应 2.58×、1.79×、2.73×。这支持树宽增加可能被验证开销反转，而不是定位到单一 kernel，也不能证明随机采样保持分布、跨请求 batch 吞吐或通用加速。只记录新增控制和边界，不重记 v1 的设计。

### [Diffusion Language Models Generation Can Be Halted Early v3](https://arxiv.org/html/2305.10818v3)

01-26 Replacement #402。[v1 §3.3](https://arxiv.org/html/2305.10818v1) 的母事件先在 C4 验证集固定 50 步 Euler，比 32-token 前缀生成和多 seed 质量；prefix masking 可降 AR-NLL 但重复率升高、MAUVE 不必同向。[v2](https://arxiv.org/html/2305.10818v2) 才把固定采样预算扩到动态退出。对读 v2/v3 Algorithm 1 第 7 行：从熵达到/超过阈值即停改成熵不大于阈值即停，与 v3 §3.2 的低熵定义一致；Algorithm 3 两版仍是散度大于阈值才停（另有最小步数），但 v3 §3.2 说散度低于阈值。v3 §§4.1、4.3–4.4/Fig. 5 的 Prefix-32、1,000 步参照和 GPT-Neo-1.3B AR-NLL 对照已实质见于 v2：KL 对 DDLM 的步数差约 50，对 SSD 约 10，Plaid 未见自适应优于固定，不能把步数减少当端到端吞吐。Fig. 6 的 unique-token 比例不是跨 seed 的多样性结论。仅在有定版实现或作者说明时重开 KL 算法方向。

### [Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs v2](https://arxiv.org/html/2312.05934v2)

01-26 Replacement #493；[v1](https://arxiv.org/html/2312.05934v1#S5) 已有把无监督继续训练与检索上下文比较的主方法。v2 §§4–5/Table 1 加史前史切片，App. A/Table 3 给对应检索深度，且调整部分原 MMLU 行。以新增的 0-shot Mistral-7B 为例，base/RAG/FT/FT+RAG 为 0.713/0.750/0.719/0.731，RAG 的 0.750 恰是 k=1–5 中的峰值；同表原有天文的 v2 Llama2-7B（0-shot）单独 RAG 0.467、单独 FT 0.487，不能沿用正文的“始终更好”。RAG 用 bge-large-en/FAISS，按四选项 log-likelihood 判对，不是自由生成；FT 是 Wikipedia 文本继续训练（256-token chunk、4 A100、batch 64、最多 5 epochs），不是所有 SFT 方法或等成本比较。时事题与证据一对一，v2 App. C 的可猜例子只说明题目事件较新不等于答案不可由旧事实推出，没有污染消融。报告保留版本改动及反例，不用它替代新知识评测或部署选择。

### [Can LLMs Patch Security Issues? v2](https://arxiv.org/html/2312.00024v2)

01-26 Replacement #489。未找到母事件的有效审阅；后续 [2024-07-20 发现记录](../../07/_sources/daily-20240720/DISCOVERY.md)不是 v1 的证据判断。补审 [v1 PDF §§5–6/Table 1](https://arxiv.org/pdf/2312.00024v1)：作者用静态检查衡量补丁前后的安全信号，但其通过定义及样本不够证明功能仍保持或完整安全。母事件的评估设计、跨静态工具与代码产物的触达、可重复利用的验收界限各 2，共 6 分；不改变原归属。本文不纳样例、攻击细节或复现。

[v2 §5.4/Table 2、§7](https://arxiv.org/html/2312.00024v2#S5.SS4)新增的是以原不安全代码为人口的 mock 功能单测结果和其正确性限制，不是新静态规则。按 GPT-4、GPT-3.5、CodeLlama 三列，生成代码基线为 37.5% / 36.8% / 33.6%；Verbalization 行为 34.9% / 27.6% / 23.6%；FDSP 行为 34.9% / 27.6% / 24.6%。正文 37.7%→34.9% 与表的按模型列法不能合成 pooled 值；不据它推逐样本回归率、显著性或真实系统正确性。静态告警改善与功能通过是不同结果，mock 也只测替代依赖设定下的行为；真实依赖、状态和副作用须另验。

[Ch66「规格演化要求同时保护存量行为和新义务」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#规格演化要求同时保护存量行为和新义务)已规定功能回归、安全规则检查及失败分母分报，同章的测试层区分 mock 和真实集成；[Ch67「专用 Sensor」](../../../../books/part-06-ai-infrastructure/67-monitoring.md#专用-sensor先固定观察对象再解释分数)只赋予观察信号告警资格；[Ch78「编译器反馈可以前移，但仍是受限 Authority」](../../../../books/part-07-agent/78-tool-calling.md#编译器反馈可以前移但仍是受限-authority)也要求补丁的独立功能与安全验收。现文已覆盖可复用判断，具体对照留在日报，不提新段或 PRE。

### [DeepSeek-Coder v1](https://arxiv.org/html/2401.14196v1)

01-26 New #215。[2023-11 作者固定 README](https://github.com/deepseek-ai/DeepSeek-Coder/blob/b71adabb8cbeeded9aa77450bbedfc56e45087a6/README.md#data-creation)已有依赖排序、跨文件拼接、仓库级 MinHash、16K 和 FIM。v1 §§2.2–2.3 / §4.3 Table 7 的新证据是在同一 6.7B 档及 BM25 上下文约束（512 检索 tokens、2048 总长度、50 输出）下比较两种训练语料：Java exact match 17.72% vs 16.64%、C# 16.23% vs 14.48%，Python edit similarity 66.51% vs 66.65% 略退。控制的是检索评估设置，不是训练语料组成、依赖拼接、去重、训练预算及 FIM 的独立效应；不把作者评估推广到开源仓库外，也不代签数据无污染。部署并发与 SLO 非该表对象。

### [The Calibration Gap v1](https://arxiv.org/html/2401.13835v1)

New #59。§§3–4/Figs. 7–8 分算 GPT-3.5、PaLM2 模型置信度和人阅读模型解释后的自评；默认解释下模型区分正确与错误的 AUC 分别 .751、.746。按模型置信度修改解释后，使用者置信校准差距缩小，并未验证实际使用者纠错或协作任务成功。读者看到的是解释与选项，不是后台 logprob；ECE 看刻度、AUC 看排序，不可合并。本文的提示改变解释信息，不等将可信度算法换进服务。

### [WebVoyager v1](https://arxiv.org/html/2401.13919v1)

New #91。v1 §§3–5/Tables 1–2：用屏幕和相应文本观察的在线系统，对照 text-only 可访问树与 GPT-4 All Tools；每站 20 题，15 站。作者人评二值终态为 55.7%，自动评为 58.3%，85.3% 是两套标签一致、Cohen κ 为 .70，不等动作正确率。人评可看完整轨迹且需人审仲裁，证据可见性不是控制住的单因素。网页会变、部分基线输入不同，不能外推普遍 Agent 可靠性、真实站点操作权限或安全性。Ch66 已将运行环境覆盖、成功口径与替代指标分开；不改章。

### [Towards Uncertainty-Aware Language Agent v1](https://arxiv.org/html/2401.14016v1)

New #140。§3 用生成分布的代理量选择是否调用查询工具；单次阈值从训练子集的答对样本取分位，多次估计用整个测试集平均值，后者不是逐请求在线可用阈值。§5 Table 2 ChatGPT 第一切片 UALA-S+Backoff 的 exact match/工具数 39.2/403，对 ReAct+Backoff 35.4/2114，评的是同一问答测试集，不是等计算也非置信校准保证。Oracle = 直接给 gold 答案，不是实测升级真人效果；工具数不代替总时延与人工预算。

### [CompactifAI v1](https://arxiv.org/html/2401.14109v1)

New #180。v1 Fig. 1 先 reshape 权重再以 SVD 截断内部 bond，保留矩阵层的张量因子；LLaMA-2 7B 的 SA/MLP 使用约 100 的 bond、float16，作者压到约 2B 参数。Figs. 2–3 在同一台 8×A100 上对照摘要再训练的时间及 Gigaword/XSum ROUGE，训练前向和反向分别计工；有限任务恢复不能独立推出聊天质量、同端到端延迟或吞吐。与 float32 源的体积差还混精度，后版混合 INT4 对照不回填；公开的专利公布日晚于本窗，2023 优先权不等公开正文。

### [RomanSetu v1](https://arxiv.org/html/2401.14280v1)

New #246。§§2–4/Table 2 固定 LLaMA-2 词表，FLORES-200 上罗马化 Hindi 序列明显短于原文字；换的是输入字符表示，不是 output head，也不是自动完成语言适配。Tables 1、3 同时变继续训练语料文字、SFT 语言和提示 shots，BLEU 或情感准确率不能归因于 token 缩短。固定可逆 ITRANS 和按常用写法映射的工具也不是相同压缩语义；部署转写、恢复和输入噪声需另验。Ch11 已解释相同可预测内容下词表与序列预算不可互代。

### [Deconstructing Denoising Diffusion Models v1](https://arxiv.org/html/2401.14404v1)

New #296。§3 Table 1 从 DiT-L 的类条件 57.5% linear probe / 11.6 FID 开始，拿掉类条件为 62.1% / 34.2，两个评价目标反向。后续去掉带监督感知损失使 probe 从 62.5% 降至 58.4%，同时才排除了一个标签通道。每行是相对上一行累计改动，Table 3 的整体比较不拆出独立因果；不把用过标签的灰色行归入纯自监督，也不把一个固定 encoder 的线性可分性当作更优生成。

### [Multimodal Pathway v1](https://arxiv.org/html/2401.14405v1)

New #297。§§3–4 从独立模态预训练的 ViT-B 提取可对应的层作为辅助权重，训练时学习相应层的组合，目标部署再合并。Table 1 分开微调或冻结 Transformer 中线性层；同序/反序的消融中反序较弱，说明源权重所承载的处理层级值得验，不证明多模态对齐或 LLM 泛化。Table 3 AudioSet-2K 上作者报相对提升约 0.8%，不是百分点；不并账各任务的 top-1/mIoU/AP。部署执行价取决于是否真的能合并，而不是辅助预训练免费。

### [Is Temperature Sample Efficient v1](https://arxiv.org/html/2401.13875v1)

Cross #309。v1 §§2–3/Thms. 1–3/Table 1：i.i.d. 样本、Gaussian 专家和参数规范化等假设下，条件密度的总变差可接近参数速率，但原 gate 的温度与专家参数相互作用，不能据密度速率推参数辨识；具备论文定义的激活性质时，准确指定模型参数的收敛可以改善。是对具体估计器和参数空间的结论，不证明改变 Transformer Top-k 路由的负载平衡或吞吐，不由温度直接推出系统成本。

### [TPD v1](https://arxiv.org/html/2401.13849v1)

New #66。§§3–4/Tables 1–2 用 GPT-4 从 GPT-3.5 的验证错题提炼符号/算术原则，由学生在测试期读入；从出题端固定教师减少在线调用，却没有消除离线教师或提示 token 费。Table 1 不同任务的 CoT 与 PoT 基线分开，Table 2 比原则的注入方案，不证明同成本优于监督训练或可迁移到开放域；GSM8K、SVAMP 原则缺乏任务无关验证。

### [StyleInject v1](https://arxiv.org/html/2401.13942v1)

New #107。§3 用输入相关的低秩组合改内容响应，再由轻量网络调特征方差；§4 同 SD1.5 的数据微调以相同 LoRA 学习率比较，但与全 UNet 调参的学习率不同。Table 1 的三项作者指标比 LoRA 同向，不给输入自适应和增量参数量各自的完整因果控制。蒸馏/个体任务另有训练材料，不把共同分数合成统一收益或部署时延保证。

### [BootPIG v1](https://arxiv.org/html/2401.13974v1)

New #121。§§3–4 的 Reference U-Net 和目标生成器共享注意力信息，训练后给新主体无需专属微调；参考编码的在线代价仍在。DreamBooth 集的 Table 1 分报 CLIP-I/DINO 的主体相似和 CLIP-T 的提示相似，Table 2 则分开固定或训练不同分支；对照的在线是否调权不同，不是同总预算。§5/App. G 提示改外观会出现细节或提示遵循失败，不予身份保真保证。

### [ICE v1](https://arxiv.org/html/2401.13996v1)

New #130。§§3–4 将可检索的计划当作上下文提示，与执行端直接调取的子目标流水线分开。Tables 1–3 用 20 训练任务和另 20 个相似分布测试任务，分别比较 planning/execution 与混合，在该评估中作者数出费用端的模型调用下降；没有计入稳定收集、维护和权限状态变化的全成本。抓到可复用经验不代表直接执行满足新任务当前 preconditions；不外推跨域或自治安全。

### [Unitxt v1](https://arxiv.org/html/2401.14019v1)

New #141。§§3–4.4/Fig. 1 从 task interface 先标准化输入，再分开 template、模型格式、输出的反格式化与 metric；STS-B 样例展示可替换步骤及重用，接口同名仍不能把未对齐的 postprocessor、样本或指标结果并账。公开 recipe 支持这种组合，用法和组合规模不是受控性能收益。仅报告当时的可组合评价实现，不更新 Books。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- [DeepSeek-Coder](https://arxiv.org/abs/2401.14196v1)：§4 仅采用 v1 §4.3 Table 7 的受限证据。固定早期 README 与项目页无该表，无法证实更早同口径实验；项目历史也不代机构日级目录。定点重开：取得同控制的可定版早稿则只重核增量归属，取得 01-26 官方发布切片则只重开对应 §2 来源。
- [Learning Universal Predictors](https://arxiv.org/abs/2401.14953v1)：机构目录标 01-26，arXiv New #235 是 01-29；目录链接和早期代码工件均不证实 01-26 已公开正文。定点重开：取得同期带正文的项目页、原作者发布或其可复查快照，再重核本项和对应来源；目前不入本窗候选、不写 Books。
- Meta、Moonshot、智谱、ERNIE、Seed 和 MiniMax 的 §2 机构限制不能由当前精选、页面壳、不完整分页或月级记录关闭覆盖。定点重开：新获同期 Research/开发者目录或可归窗的技术原件时重开对应行；Seed 可另补未返回实体。具体入口与停止点见[发现记录](../_sources/daily-20240127/DISCOVERY.md#机构定点补核)。混元仍按用户要求暂停，仅在恢复授权后重开。
- 扩散文本早停论文中 KL 阈值的不一致不作方法或性能依据；[#489 的 Table 2](#can-llms-patch-security-issues-v2)不把文字汇总当确证。定点重开：取得前者的同版实现/作者澄清，或后者可从同一分母重算的定版记录时，仅重核受影响命题。

## 6. 复核

复核者：主协调者（非报告作者）

结论：通过

独立 [A 批](../_sources/daily-20240127/INDEPENDENT_EVIDENCE_A.md)、[B 批](../_sources/daily-20240127/INDEPENDENT_EVIDENCE_B.md)、[C 批](../_sources/daily-20240127/INDEPENDENT_EVIDENCE_C.md)覆盖全部 23 项候选、14 个每日来源和一项具名触发，复核版本/安全信号并按源与主题分层抽查其余排除，未逐项复查全部宽榜。漏掉的 #489 已按重要修订补入，原日期及三模型分母不变，现有 Ch66 验收规则覆盖；实际 [Books 写后](../_sources/daily-20240127/INDEPENDENT_BOOKS_POST.md)确认 Ch56、Ch76 正文位置及限制。§5 的外部限制不计正面证据。V3 机械校验通过，只证明格式及可判定一致性。
