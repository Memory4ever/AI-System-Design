# Daily Research — 2025-02-18

**规范：** V3
**窗口：** 2025-02-17 ～ 2025-02-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:35:31+08:00

## 1. 结论

减少推理成本不只有「少算一轮」和「更快搬数据」两条路。INF² 让针对冷 KV 的计算留在存储设备内，把尾写回延迟到批次边界；λScale 在权重分发尚未结束时先拼成可执行的跨节点流水，切回本地时则要为在途请求重算 KV；RAS 在同一去噪步内只重算部分位置，仍用旧预测推进其他位置。这三种机制分别改变数据跨界、权重就绪和生成状态的执行方式，已整合至对应 Books。都需要把被移走的等待与新增的重算、缓存或链路占用分别计价，不能直接外推端到端加速。

LLaDA 说明规模化语言训练不必以逐 token 自回归为唯一分解；它没有证明 masked diffusion 在相同质量与部署预算下替代 AR。LaRA 和 MIR-Bench 则给长上下文加了两项区分：可读容量不等于找到充分证据，增加有效例子也不等于模型能够持续整合它们。

按约定主题筛选原始来源，不把 arXiv 的 710 条公告记录当作同日新论文或审阅队列。17 个候选家族完成所需证据审阅，其中 1 项为重要修订；3 项进入 Books，其余分别保留既有覆盖或仅作报告证据。本窗外部保留项与暂停范围见 §5。

## 2. 来源覆盖

实际入口、日期回溯停止点、首发组合约束与分层筛选见[当日来源记录](../_sources/daily-20250218/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及官方原文；按模型/推理/评价定点回溯 2 月中旬，[SWE-Lancer](https://openai.com/index/swe-lancer/) 标为 02-18 | 已检查 | 无当窗贡献命中；SWE-Lancer 不移窗 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与官方模型/系统检索；停在 [02-24 Claude 3.7/Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) 外侧 | 已检查 | 回溯限公开可检索的模型、Agent 与系统原文 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 与 [Google Research publications](https://research.google/pubs/) 的模型、系统及多模态主题；按窗口补查官方原文，[Gemini 2.0 02-05 更新](https://deepmind.google/blog/gemini-2-0-is-now-available-to-everyone/) 窗外 | 受阻 | 可读目录未恢复当日主题切片；不与具名暂停对象混同，见 §5 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 与 [02-07 FAIR 发布](https://ai.meta.com/blog/machine-intelligence-research-new-models) 回溯；对 arXiv Meta 署名长上下文 paper 去重 | 受阻 | QAdA 按 arXiv v1 记一次；当前研究索引未提供可证 02-17 的历史切片，见 §5 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/) 下钻 Qwen2.5-VL/Max 与 QwQ；题材限定预训练、推理及多模态 | 已检查 | 相邻技术公告窗外；LaRA 使用 Qwen 不等 Qwen 发布 |
| SRC-DEEPSEEK | [Transparency Center](https://www.deepseek.com/en/transparency/) 和 [Research & News](https://www.deepseek.com/en/news/) 的 V3/R1 与推理机制日期；按已见技术名称补检 | 已检查 | R1 01-20，未得窗内重要更新；不扫描所有代码提交 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 的 02-17 帖与一手 [changelog](https://platform.kimi.com/blog/posts/changelog)；GitHub 仅对版本触发定点查 | 已检查 | 入选 `kimi-latest`；MoBA 作者原件首见 02-18、博文 02-19，均不纳入本窗 |
| SRC-TENCENT-HUNYUAN | 整源及相关不可隔离项按用户指令不访问或补查 | 受阻 | 用户暂停，见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，再看 [release notes](https://docs.z.ai/release-notes/new-released) 和 [GLM-4](https://github.com/zai-org/GLM-4) 的历史模型，限定语言/视觉/推理/Agent | 受阻 | 未恢复 02-17 历史 Research/兼容性发布切片；见 §5 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers) 官方 US 回溯 p60 末 02-25 至 p80 首 ID202 02-17，US/CN 技术博客公告夹在 02-12 与 02-25 | 已检查 | ID202 为 3D 资产骨架/蒙皮；目录日期不是论文公开时间；AI for Science 未扫描 |
| SRC-BAIDU-ERNIE | [中文官方入口](https://ernie.baidu.com/blog/zh/)、[研究目录](https://ernie.baidu.com/zh/research/) 与 [ERNIE 代码/报告入口](https://github.com/PaddlePaddle/ERNIE)；限定模型机制与工程 | 受阻 | 已核可读相邻模型原文，官方旧版研究/技术博客 02-17 切片未恢复，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 入口](https://mimo.xiaomi.com/) 与 [项目首发](https://github.com/XiaomiMiMo/MiMo) 核历史存在性；4 月才公开首个 MiMo 模型 | 不适用 | 无 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog) 与官方 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)、[Image-01](https://www.minimax.io/news/image-01) 的模型首发时间 | 受阻 | 对应原文窗外，未恢复完整覆盖 02-17 的技术公告切片，见 §5 |
| SRC-ARXIV | [官方 cs/new 历史公告](https://web.archive.org/web/20250218004725id_/https://arxiv.org/list/cs/new) 分新列、cross-list、replacement；主线分类的题名查漏、相关项读摘要，再定点核 v1 或实质修订 | 已检查 | 部分独立首发依据及暂停项见 §5；不声明无遗漏 |
| SRC-OPENREVIEW | 仅因 [Model Folding](https://iclr.cc/virtual/2025/poster/29387) 具名触发；核 [W2Wkp9MQsF](https://openreview.net/forum?id=W2Wkp9MQsF) 与官方会议信息 | 受阻 | 当前论坛校验、公共 API 不可读；原始公开根稿日期待证。未核用户暂停条目 |
| 表外：[StepFun](https://github.com/stepfun-ai/Step-Audio) | 只核语音发布和 [官方模型技术说明](https://github.com/stepfun-ai/Step-Audio/blob/main/README.md)，对照 arXiv 后一日公布；视频线索发现不可隔离关联时停止 | 已检查 | 不以代码仓创建日代替公开日；视频项暂停见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [INF²: High-Throughput Generative Inference of Large Language Models using Near-Storage Processing](https://arxiv.org/html/2502.09921v1) | 2025-02-17 | HBM 放不下长历史时，把冷 KV 的消费端移到存储内，并把新增 KV 改为批写；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Eviction 与 Offload](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) |
| [λScale: Enabling Fast Scaling for Serverless Large Language Model Inference](https://arxiv.org/html/2502.09922v1) | 2025-02-17 | 整副本冷启等复制结束，改成互补层块到齐即临时执行；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 弹性粒度](../../../../books/part-05-inference-system/56-inference-scheduling.md#弹性粒度从-model-replica-下沉到-operator-dag) |
| [Region-Adaptive Sampling for Diffusion Transformers](https://arxiv.org/html/2502.10389v1) | 2025-02-17 | 同轮空间区域分配不同重算预算，可保全尺寸 latent 与跨区读取；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Diffusion 与 Flow Matching](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) |
| [Large Language Diffusion Models](https://arxiv.org/html/2502.09992v1) | 2025-02-17 | 从零训练 8B 的 masked LM，反驳「必须用 AR 训练才能得到所测语言能力」；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Masked generation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置) |
| [NestQuant: Nested Lattice Quantization for Matrix Products and LLMs](https://arxiv.org/html/2502.09720v1) | 2025-02-17 | 在规则整数网格之外定义 8 维嵌套 codebook 与分组尺度，检验 W/A/KV 联合率失真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：精度与带宽的候选实现，无等质量实测 kernel/服务可用性结论 |
| [Unveiling Simplicities of Attention: Adaptive Long-Context Head Identification](https://arxiv.org/html/2502.09647v1) | 2025-02-17 | 将全局/局部 head 从静态标签改成当前 query 的判断，远端分值只作统计估计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：head 门控质量已观察，真实 KV 占用、门控费用与跨步读取未成服务对照 |
| [LaRA: Benchmarking Retrieval-Augmented Generation and Long-Context LLMs - No Silver Bullet for LC or RAG Routing](https://arxiv.org/html/2502.09977v1) | 2025-02-17 | 对照固定检索和全文读取，表明比较问题找齐证据与可承载长度是不同因素；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Relevance 不等于 Sufficient Context](../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context) |
| [Organize the Web: Constructing Domains Enhances Pre-Training Data Curation](https://arxiv.org/html/2502.10341v1) | 2025-02-17 | topic/format 混配与质量过滤联合及分开对照，揭示过滤隐含改变数据分布；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 数据分布就是优化权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [Efficient Evaluation of Multi-Task Robot Policies With Active Experiment Selection](https://arxiv.org/html/2502.09829v1) | 2025-02-17 | 测试选择显式分开执行一次与换任务的成本，用结果更新跨任务性能估计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证以记录回放为主，不能代真实机器人验收及置信校准 |
| [Process Reward Models for LLM Agents: Practical Framework and Directions](https://arxiv.org/html/2502.10325v1) | 2025-02-17 | 以交互状态和动作的条件续跑估算进展，比较 outcome 标签及 demonstration 监督；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 Process Reward 必须携带有限证据强度](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) |
| [为什么要推出 Kimi Latest 模型？](https://platform.kimi.com/blog/posts/kimi-latest) | 2025-02-17 | 让同名 API alias 跟随消费端模型而非冻结产物，分离开放平台稳定路径；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 Registry 的逻辑模型](../../../../books/part-06-ai-infrastructure/59-model-registry.md#registry-的逻辑模型) |
| [Solvable Dynamics of Self-Supervised Word Embeddings and the Emergence of Analogical Reasoning](https://arxiv.org/html/2502.09863v1) | 2025-02-17 | 可解的二次 surrogate 将共现统计、增秩次序和局部类比表现连在同一链上；2 + 1 + 3 = 6 | 标准完成 | 仅报告：证明依赖二次目标、初始化和权重结构，不能替代深层模型表征论证 |
| [MIR-Bench: Benchmarking LLM's Long-Context Intelligence via Many-Shot In-Context Inductive Reasoning](https://arxiv.org/html/2502.09933v1) | 2025-02-17 | 用重复与独立 shots 区分信息量与长度，对强制 CoT 和错误例子的作用给出反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工函数任务的对照，不是通用 CoT 或真实长文本退化证明 |
| [Bidirectional Diffusion Bridge Models](https://arxiv.org/html/2502.09655v1) | 2025-02-17 | 用端点 mask 与共同噪声参数化让同一网络承担两个条件传输方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：paired I2I 的共享成本/误差边界，不宣称可逆或普遍适用 |
| [Enhancing Multilingual LLM Pretraining with Model-Based Data Selection](https://arxiv.org/html/2502.10361v1) | 2025-02-17 | 在几个语言切片对照代理质量筛选的收益、阈值与剩余 token，拒绝推定英文阈值可迁移；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 Filter Threshold](../../../../books/part-04-training-system/27-data.md#filter-threshold-必须绑定-compute-to-unique-data-regime) |
| [Step-Audio 开源发布](https://github.com/stepfun-ai/Step-Audio/blob/main/README.md) | 2025-02-17 | 并行提取语义与声学表示，再按稳定的两种 token 时钟交错供同一生成器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所核为公开接口与模型卡层面的表示设计，不采用无同条件的时延或质量宣传 |
| [Universal Sharpness Dynamics in Neural Network Training: Fixed Point Analysis, Edge of Stability, and Route to Chaos](https://arxiv.org/html/2311.02076v2) | 2025-02-17 | 重要修订：补 WikiText-2 小型 Transformer 的 loss/曲率对照；[原 v1](https://arxiv.org/abs/2311.02076v1)，不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4 Edge of Stability](../../../../books/part-01-worldview/04-why-models-learn.md#edge-of-stability-不是越过阈值仍然安全) |

## 4. 证据与知识整合

### [INF²: High-Throughput Generative Inference of Large Language Models using Near-Storage Processing](https://arxiv.org/html/2502.09921v1)

v1 §3 Fig. 3、§4 Fig. 4–6 和 §7.1、§7.4–7.6：权重、GPU 计算照常另有路径；长 KV 从 SSD 经共享 PCIe 回 GPU 是作者模型中的瓶颈。SSD 与 FPGA 数据不经主机链路取整份历史，主机新 KV 由缓冲直接提供给同设备计算，批次满再持久化。访存路径及写可见性是增量，X-cache 是另一选项，不能把只算受控子路径等同于完整精度或吞吐。证据限 OPT/Llama-2 FP16 长前缀带 CSD 的批量实验（默认 batch 32、续 64）和 A100/H100 对照；不具备通用线上并发或 SLO 保证。Ch45 在原 disk fetch 与 CPU 聚合之后接上这一可替代路径，写后按原文和前后论证独立顺读。

### [λScale: Enabling Fast Scaling for Serverless Large Language Model Inference](https://arxiv.org/html/2502.09922v1)

v1 §4.2–4.4、§7.1、§7.3–7.6：先按块多播并行传送，只要互补层覆盖整份模型就提交跨接收节点的 execution pipeline。切回每节点的完整本地副本时，原设计均分在途请求、用已有 token 前缀重算 KV；与等旧流水排空或搬运旧 KV 不同。受测为 Llama-2 7B/13B/70B、H800、多种节点/本地缓存配置及 BurstGPT 回放；部分基线为作者适配实现，GPU time 只是成本代理，不是账单或生产 SLO。加载与执行重叠不消除源带宽、activation、bubble 与重算；单个多 GPU 节点不能放完整模型的部署不在原切换支持内。Ch56 已整合并写后复核。

### [Region-Adaptive Sampling for Diffusion Transformers](https://arxiv.org/html/2502.10389v1)

v1 §3.1–3.3、§4、Fig. 4 与 Table 3：以前步噪声预测的通道统计选快区，重算当前快区噪声和部分 K/V；慢区沿用缓存噪声，活跃 query 仍能读取未更新的旧 K/V。全部 latent 推进而不是慢区冻结。跨步相关性早期较弱，密集阶段、周期 refresh 和预算配置连着画质；存储与 scatter 也有开销。SD3、Lumina-Next、COCO 切片和有限同 seed 人评仅支持这份质量—时延取舍。Ch24 补的是同一空间步的计算布局，与邻段变换整步 patch 粒度不同。

### [Large Language Diffusion Models](https://arxiv.org/html/2502.09992v1)

v1 §2 Fig. 2、§3 Fig. 3/Tables 1–2、§5 与 B.2–B.6：预训练在整段随机遮蔽，SFT 固定 prompt、只破坏 response，生成反复预测被遮位置并按候选策略 remask。1B 控制架构与数据，较大同数据基线未能一并扩大到同规模；与外部 Llama 比较又不是匹配训练 token、后训练或解码协议。低置信 remask 在 Base 和 Instruct 不表现为同一增益，局部指令/ICL 结果不授相同工作量下的普遍性能。Ch24 已分开训练 mask 分布、条件可见性与内部/外部提交，亦区分从零训练和 AR 初始化，保留现有论证。

### [NestQuant: Nested Lattice Quantization for Matrix Products and LLMs](https://arxiv.org/html/2502.09720v1)

v1 §3–5、Tables 1–3 和 Appendix C：先旋转去集中，再用 Gosset 格中的向量码表示一组数，多个尺度处理 overload 与细粒度误差的取舍；缓存的 scale/code 元数据要算实际平均 bits，不是名义 4 bit。Llama-3-8B 和 3.2-1B 的 W+KV+A 对照支持码率—困惑度选择，且部分基线条件并不等同实际端到端执行。Appendix C 只估编解码运算和潜在内存收益；不能以 PPL 推 kernel、TTFT 或高并发。Ch49 的低比特格式与消费者分开验，日报保留这一局部设计点。

### [Unveiling Simplicities of Attention: Adaptive Long-Context Head Identification](https://arxiv.org/html/2502.09647v1)

v1 §3–4 Figs. 4–5：局部得分是可读的，远端 partition mass 用 key 二阶统计推算，而非在线读取所有远端 key 才决定是否局部化；与静态/使用未来实测分数的 oracle 分开比较。RULER、LongBench、长输入推理中部分切片改善，但统计 prompt 长度与分布会影响效果；query-adaptive 允许本次不读，不等于远端 KV 可永久回收。[Ch45 Head-aware Cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任)讨论的是离线分头保留，在线门控不是同一执行合同。没有支撑新缓存驻留方案的成本证据，此处仅记录替代读路径。

### [LaRA: Benchmarking Retrieval-Augmented Generation and Long-Context LLMs - No Silver Bullet for LC or RAG Routing](https://arxiv.org/html/2502.09977v1)

v1 §3–4 Table 2 与 chunk 对照：定位、推理、比较和无证据判定分账，按原文的固定 hybrid retrieval 与长读比较。比较题常只提到一端，造成相关 chunk 命中却缺另一边；更多 chunk 对较小模型不必单调改善。长文部分以实体替换减轻记忆嫌疑，不能证明全数据无污染；具体上下文长度、检索器、模型与评判规则固定，不能推出统一的 RAG/LC 路由器。Ch76 现有 sufficiency 路径覆盖这一判断。

### [Organize the Web: Constructing Domains Enhances Pre-Training Data Curation](https://arxiv.org/html/2502.10341v1)

v1 §2–5：用同一批网页分别标主题与写作形式，teacher 标注蒸馏到小分类器后再做广域分桶和配比搜索。RegMix 对 MMLU 与 HellaSwag 给出的偏好并不相同，联合 topic × format 在受测预算可补质量过滤；把 FineWeb-Edu/DCLM 的隐式分布重采样不能还原其所有质量效应。自动标注、配比搜索、全量复训与离线目标费用都要计算，不能取某个配比为普适先验。Ch27 现有论点是选择改变梯度分布，质量过滤与混配要分开验。

### [Efficient Evaluation of Multi-Task Robot Policies With Active Experiment Selection](https://arxiv.org/html/2502.09829v1)

v1 §III–VII：代理由 task/policy 表征和已观测结果预测任务性能分布，按估计信息增益与切换/执行代价挑下个试验；不是只找一个赢得最高的 policy，也不是每个未测组合已得到真值。离线重放使用真实与模拟数据、不同连续及离散标签；换任务成本的假设、重置和可见 population 要重新计量。独立真实 rollout、估计校准和环境安全验收不可由节省试验的曲线替代。

### [Process Reward Models for LLM Agents: Practical Framework and Directions](https://arxiv.org/html/2502.10325v1)

v1 §2.1–2.3、§3.1–3.3：在可复跑 ALFWorld 状态用 Monte Carlo 后续轨迹估进展，以 outcome 训练用于策略更新的软目标；InversePRM 改用专家示范和行为对比。SFT、无专家轨迹的 AgentPRM 与用专家轨迹的 InversePRM 的监督及 rollout 预算不同；Best-of-N 也不同于单次策略执行。Ch31 现已说明续跑成功率依赖续跑策略、环境及标签，不能当中间步骤必然正确。此处不展开可滥用案例，也不推真实工具操作的正确性或安全。

### [为什么要推出 Kimi Latest 模型？](https://platform.kimi.com/blog/posts/kimi-latest)

02-17 官宣「特点」「适用场景」及同日 changelog 明示：`kimi-latest` 名称不变、承接消费端模型快速更新，`moonshot-v1` 系列继续稳定使用路径。作为兼容性变化深入核读官方说明；支持 ToolCalls/JSON Mode 不保证旧 prompt 的行为不变。可据此要求滚动 alias 的行为回归、对外服务保受控版本；但不猜模型路由、缓存实现或未披露的 rollout 策略。Ch59 已明确 alias 可移动、真实 artifact/digest 与运行兼容性分开记录，日报保留实例。

### [Solvable Dynamics of Self-Supervised Word Embeddings and the Emergence of Analogical Reasoning](https://arxiv.org/html/2502.09863v1)

v1 §4 Proposition 1/Theorem 1 与 §5 Fig. 3：二次对比目标写成以语料共现为目标的加权矩阵因子化，在对称与小初始化等设定可分析按子空间先后进入；WikiText 与 analogy family 的条件对照给出了部分临界维度和出现先后。对照的是简化的静态词嵌入和特定类比，并非对任意非凸最优、深层 Transformer 或涌现跃迁的证明。

### [MIR-Bench: Benchmarking LLM's Long-Context Intelligence via Many-Shot In-Context Inductive Reasoning](https://arxiv.org/html/2502.09933v1)

v1 §3、§4.2–4.5：MIR-Core 的附加样本是更多函数约束，重复例子主要加长度；两个轴可比而不等价。显式提示强制 CoT 即使控制了多数模型自己挑难题时才展开的因素，仍可能差于直接回答；错误 examples 与告知比例的对照也不是通用抗噪证明。只采用作者函数分布、提示与解析口径内的反例。

### [Bidirectional Diffusion Bridge Models](https://arxiv.org/html/2502.09655v1)

v1 §3.1–3.3、§4.2.2 与 §4.3：条件高斯时两方向转移核可由桥的联合结构求出；训练时按方向遮住未知端点，共享预测噪声或端点和的网络，不能从这一条件推一般时间反演。Edges↔Shoes/Handbags 与 latent Day→Night 对照使用配对翻译，后者只验单方向同设定；反向重建未必唯一，训练和每次采样仍有成本。不当作无配对域迁移或任意扩散桥的统一结论。

### [Enhancing Multilingual LLM Pretraining with Model-Based Data Selection](https://arxiv.org/html/2502.10361v1)

v1 §3、§4.1–4.2.7：以代表性结构化、知识丰富文本训练 FastText/XLM-R 代理，对 FineWeb-2 在中文、德文、法文、阿拉伯文和丹麦文分别跑阈值及 replay 对照。1B 模型的固定任务分数不代表任意语言风格、训练算力或有更多唯一文档时的优势；代表性种子含外部基准，须看 §4.2.6 的污染检查且不能宣称零污染。应用到 20 种语言不表示 20 种都被等量验证；Ch27 已说明筛选阈值需与唯一数据体量和训练预算共同校准。

### [Step-Audio 开源发布](https://github.com/stepfun-ai/Step-Audio/blob/main/README.md)

以作者 Release Log（02-17）和 README §2.1 的发布接口为证。语义、声学两路的时间率不同，固定对应的 token 比例再交错形成同一序列，模型续训和解码分别消费；更密的声学信息要纳入上下文槽与计算预算，不等同时钟和延迟自然对齐。不把 02-18 北京时间 arXiv 论文技术结论移动到 02-17，也未复现模型、验生产可用性或采用宣称的比例/端到端性能。

### [Universal Sharpness Dynamics in Neural Network Training: Fixed Point Analysis, Edge of Stability, and Route to Chaos](https://arxiv.org/html/2311.02076v2)

v2 的 02-17 replacement 新增 Appendix D.3/Fig. 14。核心 §3–5 的四种训练区域和稳定性分析以简化 UV 系统为对象；补充对照在 WikiText-2 交叉熵设置比较小型 Pre-LN Transformer 的训练损失、sharpness 和测试损失轨迹。它把有限现象延伸到语言训练样例；是否进入 EoS 仍取决于尺度和参数化/初始化，不能把简化模型相变边界改写成现代 LLM/Adam 的学习率规律。Ch4 已把固定二次近似、非平稳曲率与局部振荡分开，要求联合监测而不由 sharpness 签发稳定性，因此此轮保留已有覆盖。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；按各自条件定点重开。
- **来源保留（非零命中）：** [Google](https://research.google/pubs/)、[Meta](https://ai.meta.com/research/)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog) 的现行目录和具名正文已查看，仍缺限定到 02-17 的旧版主题目录、论文/发行批次或能够覆盖边界的官方日志。现有相邻条目只能排除自身，不能证明这些入口当窗齐全。可接受原域历史快照、官方分页/版本历史原件或具名作者原文恢复同一窗口和主题；各自只重开 §2 对应行，不扫全站、不补用户暂停对象。
- **日期保留：** [Model Folding](https://arxiv.org/abs/2502.10216v1) 官方 cs/new 确认 arXiv 事件，但已标 ICLR 2025，可能同核心文本更早公开。[会议信息](https://iclr.cc/virtual/2025/poster/29387)与[作者项目页](https://wangdongdong.wang/publication/modelfolding/)均不能替代 [OpenReview 根稿](https://openreview.net/forum?id=W2Wkp9MQsF) 的可证公开日。论坛挑战及 Notes API 不通。只有公开根稿/编辑记录、当时官方回执或同核心带日作者发布能补齐；先复核日期是否早于 02-17，后只重开该家族。不算本窗候选或已排重。
- **用户暂停：** 不扫腾讯混元整源、具名关联及其无法切开的联合证据；Step-Video-T2V（`2502.10248`）的联合文本条件包含该暂停来源，停止采用，不继续取其原件或镜像。`2502.09650` 的腾讯归属信号不以只读一部分的方式消解。Google/OpenReview `FDruZlKWUb` 同样不访问、不补查、不替代证明。只在用户恢复相应范围时重开点名身份，不把暂停算无命中。
- 窗外：OpenAI SWE-Lancer 官方 02-18；MoBA 作者原报告 02-18，官方博文 02-19，归入[下一份日报](../19/README.md#3-候选与判断)的同一家族；Step-Audio arXiv v1 与 02-17 开源事件分开，论文在北京时间 02-18。它们均不作为本窗新增论文计数。

## 6. 复核

复核者：主会话（非本日报作者）；三处 Books 由日报作者（非写入者）实际写后对读。

结论：通过

按目标自然日复核 14 个到期源、实际触发和 17 家族，抽查领域外、单一应用主张和非实质修订等排除，不把整个历史宽榜称为逐篇审阅。独立核对 LLaDA 作者报告早稿/公开证据、Model Folding 待证发版、EoS 精确 v2 的语言模型追加对照；确认 QAdA 静态容量配置不能替代在线 gate，处置为仅报告。核实三处书稿实际写入分别保留冷 KV 批写与网络成本、区域重算与完整 latent/装配 KV，以及临时流水切回重算的边界。V3 校验通过；§5 的隔离项不构成覆盖或正面证据。
