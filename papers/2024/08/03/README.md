# Daily Research — 2024-08-03

**规范：** V3
**窗口：** 2024-08-02 ～ 2024-08-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:48:40+08:00

## 1. 结论

本窗最有用的对照是**已有状态能否直接复用**与**为了省资源主动改变可读历史**。DeepSeek 的硬盘缓存上线给出了跨请求精确前缀命中的服务边界；Finch、QUITO 则按问题舍弃部分历史，必须重新验证质量。ISM 在模型里定义了第三种边界：允许一轮内的完整问题双向读取，但不让未来轮次改写旧轮 KV。这个提交条件已写入 Ch45，并完成实际书稿写后复核。另一个可复用的实验原则是把端到端慢路径拆开：ScaleLLM 将网关与 engine 分开测量；MoE-Infinity 修订将 GPU 等待与专家搬运量分别计账。

20 个当窗候选家族均已完成证据审阅，其中 16 项标准、4 项深入（包括 2 个重要修订）；1 处 Books 整合。相邻首发不重计，未恢复的历史档案和未闭合的首公开日期不支持入选或覆盖声明。未运行代码、复现实验或把厂商示例外推为生产 SLO。

## 2. 来源覆盖

查询、停止位置、代表性排除和版本差见[发现记录](../_sources/daily-20240803/DISCOVERY.md)。只查每日及实际触发的按需来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [原 RSS](https://openai.com/news/rss.xml)按 `item/pubDate` 转北京时间，07-25 SearchGPT 与 08-06 Structured Outputs 之间。 | 已检查 | 所查发布段无 08-02 主线条目。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)定位模型、解释性、可靠性及 Agent；核 [Circuits July](https://www.anthropic.com/research/circuits-updates-july-2024) 标 07-31。 | 受阻 | 未恢复目标日完整研究切片。 |
| SRC-GOOGLE-AI | [DeepMind 第 9 页](https://deepmind.google/blog/page/9/)、[Research 08 月 Blog](https://research.google/blog/2024/08/)、[Publications](https://research.google/pubs/)的主线主题查漏，Gemma 2 对照 06-27 原技术稿及 07-31 2B 发布。 | 已检查 | 仅覆盖所查目录和具名材料；不把 arXiv 重发作为当天首发。 |
| SRC-META-AI | [FAIR 第 13 页 2024 段](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)至 08-08、[第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)首 07-29，另核 [SAM 2 原发布和首版论文入口](https://ai.meta.com/blog/segment-anything-2/)及对应 arXiv v1。 | 已检查 | SAM 2 论文与数据引擎在首发已披露；后发 arXiv 不重记。 |
| SRC-QWEN | [原 RSS](https://qwenlm.github.io/blog/index.xml) 06-07 Qwen2 至 08-08 Qwen2-Math、08-09 Qwen2-Audio。 | 已检查 | 已查 Feed 无当窗发布。 |
| SRC-DEEPSEEK | [08-02 原更新条](https://api-docs.deepseek.com/updates/#date-2024-08-02)、[发布正文](https://api-docs.deepseek.com/news/news0802/)和[中版原公告](https://api-docs.deepseek.com/zh-cn/news/news0802/)。 | 已检查 | 有独立 API 事件；不采用当前价格或反推内部实现。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 07-31～08-28 的相邻条，补 [MoonshotAI](https://github.com/MoonshotAI) 的模型、长上下文与 Agent 具名项目。 | 已检查 | 所查窗口无同日技术事件；不是完整研究档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停该入口及不可分割材料。 | 受阻 | 未访问，不找替代路径。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)首查后，补 [GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo](https://github.com/zai-org/CogVideo)版本和[发布目录](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 现目录未恢复目标日研究分页。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)、[研究博客](https://seed.bytedance.com/en/research)过滤 2024，英文和中文接口按各自游标停止，限模型与系统。 | 受阻 | 英文论文可读 47/52，中文正文切片无返回，博客不足以恢复当日。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者仓](https://github.com/PaddlePaddle/ERNIE)、[千帆更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)核至 2024 年 8 月。 | 受阻 | 原始日级技术资料缺失；服务日志不替代研究目录。 |
| SRC-XIAOMI-MIMO | [首代 MiMo](https://github.com/XiaomiMiMo/MiMo)项目始于 2025 年。 | 不适用 | 当窗尚无该研究来源。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI)按日期和模型/系统具名检查。 | 受阻 | 没有恢复本窗历史技术目录。 |
| SRC-ARXIV | [08-02 CS 原回放](https://web.archive.org/web/20240802014549id_/https://arxiv.org/list/cs/new)三段到末，按 12 个约定分类的主线题域检索、题名查漏并对相同 ID 去重。 | 已检查 | 311 New / 42 Cross / 224 Replacement 是宽榜条数，不是候选或逐篇审阅计数。 |
| 表外：[ICML 2024](https://icml.cc/Conferences/2024/CallForPapers) | 只查 Board-game SAE 具名的较早 workshop 线索及 07-21～27 会议时间。 | 受阻 | 早稿确切公开日期及本窗增量未闭合；未扫描会议全集或访问暂停 OpenReview 条目。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek — Context Caching is Available](https://api-docs.deepseek.com/news/news0802/) | 2024-08-02 | 把精确前缀复用接到磁盘层与可观测的命中计量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-KV-CACHE`，[Ch45 Prefix reuse](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse)；厂商合同留作历史事实 |
| [ScaleLLM v1](https://arxiv.org/html/2408.00008v1) | 2024-08-02 | 提供网关开销在更快 engine 与高并发下反成为瓶颈的端到端分解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合变更不提供独立协议或语言优劣判据 |
| [SolverLearner v1](https://arxiv.org/html/2408.00114v1) | 2024-08-02 | 把从例子产出规则与在新输入上执行规则分开评分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭规则与解释器任务，不能替通用推理判据 |
| [Finch v1](https://arxiv.org/html/2408.00167v1) | 2024-08-02 | 以当前问题分块筛完历史 KV 并跨块续留，不要求改主干训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：近似保留取舍，不新增可保证的选择规则 |
| [OmniParser v1](https://arxiv.org/html/2408.00203v1) | 2024-08-02 | 在截图与推理模型之间增加可交互区域和功能语义两种状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视觉 grounding 对照不审批执行能力 |
| [Clover-2 v1](https://arxiv.org/html/2408.00264v1) | 2024-08-02 | 在低成本循环 draft 上用表征改造和蒸馏交换命中率与 draft 开销；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 的 draft × verification 分账 |
| [QUITO v1](https://arxiv.org/html/2408.00274v1) | 2024-08-02 | 用问题定向的触发 token 注意力分配进入下游模型的文本预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两种开放域 QA 中的选择器，不等于因果重要性 |
| [SECDA-LLM v1](https://arxiv.org/html/2408.00462v1) | 2024-08-02 | 将 block-quantized matmul 的 FPGA 加速链挂进 llama.cpp 执行路径并实机对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限原型不能推出通用端侧吞吐或能效 |
| [ISM v1](https://arxiv.org/pdf/2408.00539v1) | 2024-08-02 | 在轮内保留双向用户问题、轮间保持因果提交，避免跨轮旧 KV 无效；2 + 2 + 2 = 6 | 深入完成 | 整合 `INFER-KV-CACHE`，[Ch45 双向依赖与失效](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#双向更新会撤销共享-prefix-永远不可变的前提) |
| [Active Retrieval Augmentation v1](https://arxiv.org/html/2408.00555v1) | 2024-08-02 | 以不确定性启用并对图像层级证据重排，检验直接加检索反可能伤害判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阈值、索引与解码组合尚不能独立泛化 |
| [Are Bigger Encoders Always Better in Vision Large Models? v1](https://arxiv.org/html/2408.00620v1) | 2024-08-02 | 冻结塔的 LLaVA 对照反证视觉塔参数越多就必然改进；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训练校验 loss 不替下游理解或端到端规模律 |
| [SentenceVAE v1](https://arxiv.org/html/2408.00655v1) | 2024-08-02 | 把主干 autoregressive 单元改成句子 latent，换来主干步数和 codec 费用的交换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同序列单位和解码目标不足以支撑普遍质量/效率排序 |
| [Disentangling Dense Embeddings with Sparse Autoencoders v1](https://arxiv.org/html/2408.00657v1) | 2024-08-02 | 在检索 embedding 上干预可命名的 SAE 坐标，比较查询保真与方向控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本自动裁判不替真实相关性或跨域验证 |
| [Compute-Optimal Inference v1](https://arxiv.org/html/2408.00724v1) | 2024-08-02 | 改以同推理 FLOPs 比较模型尺度、搜索与候选选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学任务奖励模型的 Pareto 不推出通用部署边界 |
| [DynamoLLM v1](https://arxiv.org/html/2408.00741v1) | 2024-08-02 | 按输入/输出画像在满足 TTFT/TBT 的条件下联合选择实例、TP 和频率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#thermal-schedule-要同时控制-coolingfrequency-与-microbatch) 紧邻前段的时间尺度、负载画像和切换费 |
| [Coarse Correspondence v1](https://arxiv.org/html/2408.00754v1) | 2024-08-02 | 用跟踪得到的临时 ID 显式跨帧对齐，保留视角偏差的反例；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) 的时间与对象来源约束 |
| [AgentGen v1](https://arxiv.org/html/2408.00764v1) | 2024-08-02 | 先固定可执行的环境，再生成任务和轨迹，检验合成监督能否迁移到未见规划任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能从混合训练结果单独验收难度演化或开放工具可靠性 |
| [MM-Vet v2 首稿](https://arxiv.org/html/2408.00765v1) | 2024-08-02 | 把交错图文纳入能力和组合能力分层，暴露单图测不到的缺口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小题集/自动裁判，不将榜单分差当显著收益 |
| [MoE-Infinity v2](https://arxiv.org/html/2401.14361v2) | 2024-08-02 | 重要修订：扩到 Arctic，并将等待、带宽、cache 与 prefetch 收益分开测；不重复评分 | 深入完成 | 仅报告：新证据收紧既有预取选择与回退边界，不再写一份 MoE 缓存机制 |
| [JumpReLU SAE v3](https://arxiv.org/html/2407.14435v3#A10) | 2024-08-02 | 重要修订（纠错）：修复反向伪代码对上游梯度的处理，既有阈值方法不变；不重复评分 | 深入完成 | 已有覆盖 `WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) 的逐特征阈值与 STE 论点不受影响 |

## 4. 证据与知识整合

除 DeepSeek 日期化原发布外，以下研究使用当窗精确版本，不用后来正式版替换。没有复现。下文仅在对应人口、负载和配置可约束时使用性能判断；未给出的精度、流量形态、尾分位、置信区间等均为 `Not Disclosed`，不补造指标。

### [DeepSeek — Context Caching is Available](https://api-docs.deepseek.com/news/news0802/)

官方[原变更日志](https://api-docs.deepseek.com/updates/#date-2024-08-02)与[中文正文](https://api-docs.deepseek.com/zh-cn/news/news0802/)共同给出发布日期。原发布说自动启用、按实际命中计量：只从第 0 个 token 开始匹配，中间重复不是命中；以 64 token 为存储单位，不保证命中，闲置后会清理；usage 把 `prompt_cache_hit_tokens` 与 `prompt_cache_miss_tokens` 分开。磁盘阵列是厂商披露，MLA 减少需保存的状态是其解释，不据此推断数据布局、预取、租户隔离实现或物理读取路径。原 128K 示例缺硬件、并发、精度、请求分布与统计协议，不采用为 SLA 或独立性能证据；价格示例也已明确被后续调整。Ch45 现有的同前缀、位置和状态兼容约束及 [Ch54 冷档层级](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级)已有内容涵盖这条设计边界；API 字段不是新机制。

### [ScaleLLM v1](https://arxiv.org/html/2408.00008v1)

§3–5 / Fig. 2、6 / Table 1 分解 FastAPI gateway 和生成 engine；Mistral 8×7B / H100 / OpenOrca + 预定义系统提示、最大生成 512 token，分配置评估串流及非串流。非串流对照中换过 engine 后原 gateway 仍可在高并发成为瓶颈；改用 Axum/Tokio、连接复用及 gRPC 同时改变多个 host 开销，engine 自身也变更批处理及并行，不能单归某框架、协议或核。外部 API 比较无同硬件/精度/服务配置合同；TTFT/TBT 与不同请求并发的 E2E 分开看。书稿不写厂商或框架排名。

### [SolverLearner v1](https://arxiv.org/html/2408.00114v1)

§2–5 / Fig. 3–5 / App. A.5 在同类算术、空间和合成规则任务上，把从少量示例找映射与在留出输入应用映射拆开；解释器执行模型提议的函数，省掉模型作为执行者的误差。相同提议交 Python 与 LLM 执行的反差支持这一拆分，而非证明模型内部形成等价程序。GPT-3.5/4 具体快照与补测 Claude 仅为所测任务、示例数和执行器对照；不给开放域举一反三或任意代码可靠性结论。

### [Finch v1](https://arxiv.org/html/2408.00167v1)

§5–7 / Fig. 2、5 / Tables 3–6 把前块保留集、新块与问题一同进入下一次选择，只传递 top K/V 到下一块。Llama 2 7B-chat、Mistral 7B-Instruct-v0.2 为 NF4 + double quant，SQuADv2 和 LongBench 用完整、同预算截断及 LongLLMLingua 等对照。少保留状态与少全请求时延不是同件事：当前问题需要反复参与，选错的历史不会恢复，长短与任务间结果不一致；不采用摘要的最大压缩倍数作无损保证。

### [OmniParser v1](https://arxiv.org/html/2408.00203v1)

§3–5 用检测模型定位截图上的候选可交互区域，再用局部 caption 解释图标功能（与 OCR 文本分配互补）。SeeAssign/ScreenSpot 衡量的是元素分配或 grounding；Mind2Web/AITW 是特定界面任务，比较模型获得的 DOM 等额外信息并不完全一致。只取区域身份和语义 grounding 有价值且概率化，检测错、重复 UI 和状态变化仍须重新观察；不取自动执行步骤或真实环境授权推断。

### [Clover-2 v1](https://arxiv.org/html/2408.00264v1)

§3–4 / Fig. 4 与 Tables 1–2 将抽取顺序、投影、augmenting block、蒸馏分开，保留轻量 recurrent draft，由 target 执行树验证。Vicuna 7B v1.5 / Llama3-Instruct 8B、六项任务、温度 0 与 1 的 accepted progress 与 tokens/s 比较不互相代换；不同工作负载优势不同，不能由训练命中推服务吞吐。Ch48 已将 draft proposal 成本、target 复核及实际推进分开，本日不重复写机制。

### [QUITO v1](https://arxiv.org/html/2408.00274v1)

§3–4 从包含问题在内的 selector 输入读取 trigger-token 的注意分布，聚合后按短语、句子或动态句子预算留下**文本**，再给下游生成模型。NaturalQuestions/ASQA 的比较包括不同生成器、原证据位置和过滤方案；控制 token 预算并不控制选择器耗时、候选文档构成或检索先验。位置和生成器变化会改变结果；与 Finch 的状态层筛 KV 不同。只留特定 RAG 负载的筛选代价作对照。

### [SECDA-LLM v1](https://arxiv.org/html/2408.00462v1)

§III–IV 用 llama.cpp driver 将量化块 matmul 交给 FPGA，SystemC 用于设计迭代，PYNQ-Z1 原型才是实机证据。TinyLlama 与双核 ARM NEON 软件基线的比较保留现场配置；低带宽、kernel 调用、CPU 侧控制及非 matmul 的剩余工作不会被消除。所测原型绝对延迟仍约秒级/token；不用局部倍率给 GPU、其它量化格式或电池设备背书。

### [ISM v1](https://arxiv.org/pdf/2408.00539v1)

§3.1 Fig. 1 与 §3.4（PDF pp. 3–4、6–7）给出 mask 与缓存的直接联系：问题内部的依赖可双向，但一个问题不能看到未来轮次；旧历史计算出的 `Ch` 已固定，只需计算完整 `Qn` 的 `Cq` 再拼接、因果生成 `An`。整段历史双向的 prefix LM 则可能把新问题读回旧位置。§4 的 Qwen1.5-7B、ChatGLM-6B、Llama2-7B、私有 AntGLM 10B 对照属于微调情境；GPT-4 交换顺序的成对判断和小规模人工一致性不等偏好真值，Fig. 4 是特定模拟多轮 TTFT，不认完整 tail-SLO；系统负载/精度未完整披露。Ch45 的新增段落在既有失效与 refresh-frontier 之后解释如何**提前阻止**跨轮失效；轮内未完成或被修改仍须重算，普通 causal 的流式输入与整段重算分支保留。

### [Active Retrieval Augmentation v1](https://arxiv.org/html/2408.00555v1)

§3–5 对低确定性位置触发，分别找全图与局部层级证据，对结果重排后联合解码；检索不总能给到视觉证据，加辅助资料本身不等减幻觉。LLaVA-1.5、Qwen-VL、mPLUG-Owl2 的多基准和阶段消融限定在原索引、阈值与评估，结果未证明跨域阈值可直接移用，也不是视觉事实或安全验证器。保留查询、重排和解码费用，纯视觉基线仍有必要。

### [Are Bigger Encoders Always Better in Vision Large Models? v1](https://arxiv.org/html/2408.00620v1)

§3–6 / Tables 2–4 组合冻结的 LAION CLIP ViT 和 Vicuna-7B/13B，训练 LLaVA 风格 connector，扫 CC12M/LAION-400M 的样本规模。验证 caption loss 对视觉塔参数并非总单调；不同图文分布、backbone、connector 和联合训练可改变这个结论。这里只反证「扩大任意视觉塔就够」，不是通用任务效果，也不拿拟合模式作端到端 scaling law。

### [SentenceVAE v1](https://arxiv.org/html/2408.00655v1)

Method（Fig. 1–2）与 Experiment（Tables 1–2）把词序列变成可重建的句子 latent，主干预测下一个 latent，再由句解码器重建 token。作者比较 OPT-125M/350M/1.3B，在 Wanjuan 英文、有限句/段截断的样本上训练及验证（两类 GPU 配置在文中分开）。主干步数减少不覆盖分句、编解码和训练；压缩后重建目标与原逐 token 自回归不同。所报 PPL 与速度不作为等目标、等预算或开放对话能力的排序。

### [Disentangling Dense Embeddings with Sparse Autoencoders v1](https://arxiv.org/html/2408.00657v1)

§3–6 / Fig. 6 在 `text-embedding-3-small` 的论文摘要向量上分别拟合 TopK SAE，改 query 向量的特征方向，对比文本改写；检索每个语料各 50 个问题、top-10 cosine，LLM 从五个候选方向辨别操作。向量相似度与自动识别这些编辑不是开放域 relevance、因果语义或真实用户调优保证。astro-ph 只是作者的第二个检索语料，本报告只采用通用表示/检索接口问题，不引入科学应用证据。

### [Compute-Optimal Inference v1](https://arxiv.org/html/2408.00724v1)

§3–5 / Figs. 4–6 / Tables 1–2 在 MATH500、GSM8K 的可判定任务里比较模型规模、独立采样、投票、MCTS 和按步骤奖励分配扩展预算的 REBASE。共享 Llemma-34B 奖励器及策略/训练条件，结论是特定 FLOP 预算存在小模型加更合适搜索的 Pareto，不是更长输出必然更准、不论预算都小胜大。奖励器成本、并行树节点、显存和墙钟时延需另记，FLOP 比不作部署成本比；未复现。

### [DynamoLLM v1](https://arxiv.org/html/2408.00741v1)

§III–V / Tables II、IV–VI 把短长输入/输出分组，按画像查出满足 TTFT/TBT 的低费配置，再按实例、分片、GPU 频率以不同控制周期修改。Llama2-70B / DGX H100 的 1h、24h trace 回放与长规模模拟、碳/成本估计分开，比较固定 TP8 SinglePool、MultiPool 及单因素变体。突发/错分仍可能违约，迁移权重及 KV 状态和空闲备份均非免费；既有 Ch56 对不同周期和切换成本已有承载。本稿不是同名 NVIDIA Dynamo 部署证据。

### [Coarse Correspondence v1](https://arxiv.org/html/2408.00754v1)

§3–6 的输入把追踪出的实例相关性用有限 ID 标到抽样帧，不是让 VLM 凭单帧自建真实 3D 坐标。GPT-4V/4o 在 ScanQA、OpenEQA 子集、EgoSchema 的输入帧数/题集受限；§4.4 的诊断即便修正左右运镜偏差，换视角子集仍可能低于随机，且长视频会丢 track。Ch23 已把跨帧对象标识和观测来源纳入状态，并拒绝把标签当真实身份；无需增加第二套归属。

### [AgentGen v1](https://arxiv.org/html/2408.00764v1)

§2–4 / Tables 1–3 先得到带状态/转移的可执行规则环境，再生成可由 solver 检验的任务与轨迹，尝试向难易两端扩展；只纳入封闭、非攻击性规划训练结论。AgentBoard 的 PDDL 同域与其它模拟器结果分开，多个小模型训练前后与 GPT 系列不共享训练数据或预算；混合增广没有把难度演化从数据量和环境多样性完全分离。成功率及进度不能作为真实工具权限或自主任务可靠性证明。

### [MM-Vet v2 首稿](https://arxiv.org/html/2408.00765v1)

§2–3 / Tables 1–3 让题目携带多处 `<image>` 的位置与相应文本，额外标注 sequence understanding 并报告能力组合，而不是把多张独立图像拼成一个总分。[作者发布](https://github.com/yuweihao/MM-Vet/releases/tag/v2)的原 `datetime` 为 `2024-08-01T19:09:17Z`，转北京时间 08-02，与原榜同日。`gpt-4-0613` 用答案参照自动评分，温度 0 仍重复五次；裁判采样方差不代表题目抽样误差，Claude 3.5 Sonnet 与 GPT-4o 的细小总分差不支持统计胜负。

### [MoE-Infinity v2](https://arxiv.org/html/2401.14361v2)

[v1](https://arxiv.org/html/2401.14361v1) 已有按序列收集激活、预取和专家缓存，不能把这些记成 v2 首创。v2 §3–7 的新增观察、Arctic 超出显存案例和 Tables 2–5 区分「专家到得及时」与「多搬了多少」：先对所有策略关缓存测等待和带宽，再开集成缓存分解 hit；依赖全预取在等待上甚至可差于按需。8×RTX A5000、1 TB host、PCIe 4.0 和 Switch/NLLB/Mixtral/Arctic 是评价边界；不同专家槽数和复用分布不能用单一命中指标作全局排序。只取等待/多搬/缓存治理的实验差额，不采所有设备、模型或 p99 的外推。[Ch54 的专家预取边界](../../../../books/part-05-inference-system/54-gpu-memory.md)已区分 router 作决定与合格提前量，本日不写第二套策略。

### [JumpReLU SAE v3](https://arxiv.org/html/2407.14435v3#A10)

原家族见[07-21 Daily](../../07/21/README.md)；本窗 [v2→v3](https://arxiv.org/html/2407.14435v2#A10) 定点差见 Appendix J。`jumprelu_bwd` 对输入的梯度必须把通过阈值的 gate 乘上游 cotangent，v2 漏乘；计数 `step` 对输入维持零，阈值的核估计式未变。正文公式和重构实验证据并未改为新的命题；不重计原分数，也不暗示厂商生产训练代码有同样 bug 或纠正后重做了实验。Ch5 原段只解释阈值、STE 和重构/语义边界，不依赖被纠正的代码，不需改书。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言，也不支持性能或安全保证。

- Anthropic、Z.ai、Seed、ERNIE、MiniMax：缺 §2 所述具日期原档或有效分页。现行目录及相邻服务日志不能判定当日技术发布；恢复足以定位 2024-08-02 的官方快照、可验证游标或带日期的作者原件时，仅按来源与材料家族重开。
- [Board-game SAE 2408.00113](https://arxiv.org/abs/2408.00113v1)：本日 arXiv 公告确认，但存在 07-21～27 ICML Workshop 较早稿线索。缺能证明较早正文公开的授权原始日期，或证明本窗增加何种证据的可比版本。除非取得允许访问且明确具日期的作者源及对应变更，仅保留家族线索，不把本日 arXiv 当首次公开；不走暂停的指定 OpenReview 条目及替代路径。
- [Tamper-Resistant Safeguards 2408.00761](https://arxiv.org/abs/2408.00761v1)：当日原榜和署 08-01 的项目索引不能唯一确定先公开的北京时间日。只有取得具时区且有正文对应的第一方发布才重开日期；不恢复或重述可操作的安全削弱流程。
- 混元及不可分割材料、指定 OpenReview 条目及替代路线按用户要求暂停，未访问。仅在授权变化后定点重开。AI for Science 按阶段边界不纳入，不转挂其他章节。

## 6. 复核

复核者：本次历史任务的主代理（独立于 aug03 作者）。
结论：通过

核对当窗 20 个家族的证据与 Books 处置（17 个 arXiv New、2 个 Replacement、DeepSeek 原变更）；使用原榜、精确版本与同家族发布，不以提交/目录时间签发首发。分批独立校准题摘，抽检综述、领域应用、无对照的结构建议、早稿与撤稿边界，定点核 JumpReLU 梯度纠错与 MoE-Infinity 多搬运/阻塞的新增对照。落盘前移除一项官方撤回材料，未在正文保留其分数、结论或书稿链路。Ch45 的 ISM 实际改后另核首版 §3.4、轮次提交及相邻段，DeepSeek 的 API 状态和已有机制明确区分。仅在已恢复的来源范围验收；未对范围外条目、后续版本或全部附件复读。V3、相对引用与空白检查通过，不替代语义复核。
