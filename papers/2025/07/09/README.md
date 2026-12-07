# Daily Research — 2025-07-09

**规范：** V3
**窗口：** 2025-07-08 ～ 2025-07-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:19:23+08:00

## 1. 结论

并行与 offload 的收益取决于究竟在减少容量、传输量还是等待：DistZO2 在训练中把扰动并行与梯度标量聚合分开，CXL offload 在不同阶段按访问敏感度分配内存，HGCA 则保留 CPU 完整 KV、只选择性读取历史。它们改变不同的资源分母；不应从容量增加直接推出吞吐或质量不变。

多模态评估也要区分信息供给和实际能力。多视觉塔的条件消融出现负收益，StreamVLN 仍需要几何信息选择历史，VLM2Vec-V2 的训练覆盖不意味着原有图像任务全部无损。相关证据应保留模型、输入权限、比较人口和失败项，不能合并成“更多输入更好”。

归并后是 **221 个去重家族**：54 项完成标准审阅，123 项完成深入审阅，35 项按局部增量关闭，9 项中心主张有争议。独立复核通过，Books **97 项**通过实际写后检查（85 项复用、本轮 12 项通过），另有 64 项已有覆盖。争议主张及来源缺片留在 §5，不用作正面证据，不把按合同完成解释为全网无遗漏。

## 2. 来源覆盖

[原始查询、筛选与证据记录](../_sources/daily-20250709/RESEARCH_20261115.md)保留完整主题、原件与既有判断。机构条目只表示能恢复的历史切片，不表示全站在目标日没有发布。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [近窗 Research Index](https://web.archive.org/web/20250712032550id_/https://openai.com/research/index/)实际回放首项为 06-18；[官方 RSS](https://openai.com/news/rss.xml)的近窗切片只在 07-08 命中[教育合作](https://openai.com/global-affairs/aft/)，不涉新模型或系统机制 | 受阻 | RSS 切片已查；Research Index 首屏未覆盖目标日，缺可定年的官方历史分页或原发布 |
| SRC-ANTHROPIC | [近窗 Research](https://web.archive.org/web/20250710032352id_/https://www.anthropic.com/research)仅恢复落地页；[近窗 News](https://web.archive.org/web/20250710051047id_/https://www.anthropic.com/news)正文夹 07-07 政策与 07-09 两项 | 受阻 | 历史专题列表不完整，News 覆盖不替 Research |
| SRC-GOOGLE-AI | [Google Research 2025 年 7 月原归档](https://research.google/blog/2025/07/)补到两侧日期；[DeepMind Blog 第 6–7 页](https://deepmind.google/blog/page/7/)和原件确认 MedGemma 为 07-09；[近窗 Pubs](https://web.archive.org/web/20250707153550id_/https://deepmind.google/research/publications/)实读精选目录首条 06-20 | 受阻 | 所得 Pubs 是窗前精选目录，不能证明目标日独立论文全覆盖 |
| SRC-META-AI | 官方 publication p7/p8 主列表跨窗；[07-09 官方 Blog 快照](https://web.archive.org/web/20250709082434id_/https://ai.meta.com/blog/)实读 06-27 Seamless Interaction；[当前第四页](https://ai.meta.com/blog/?page=4)有目标窗两侧条目 | 已检查 | 限有界官方目录，不把尾部旧推荐当编年条目 |
| SRC-QWEN | 官方 Hugo page 2 的日期区间 July 22→June 27/26，所见相关片无 July 8 | 已检查 | 无 |
| SRC-DEEPSEEK | 官方 changelog Aug 21→May 28 相邻项；主页与日期定点查询仅作辅助 | 已检查 | 无 |
| SRC-MOONSHOT | 官方 Kimi Blog 可见列表 July 11→May 6，未见目标日技术条目 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | Research 动态目录实际 API `publicList`、renderType=0、pageNum=1/pageSize=100，实返 13/13 均为 2026；GitHub 仅作有界补检 | 受阻 | 2025 年 7 月历史目录不可得 |
| SRC-ZAI | 官方 Research 两页，第二页可见 18 项，落至 2025-12-07 且明确没有更多 | 受阻 | 当前站内停止不等目标历史片完整 |
| SRC-BYTEDANCE-SEED | 官方 en-US 2025 论文和博客 API，读取 token 0/20；两组可见日期分别夹在 July 10→July 4、July 14/15→June 28/25 | 受阻 | token 推进 20 但部分页返回 18；缺失身份或历史窗原切片，不能补造零命中 |
| SRC-BAIDU-ERNIE | 官方 Research 日期区间 Aug 14→June 30，公开列表未见 July 8 相关条目 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | Paper 列表 8 项，June 4→Sep 19 跨窗；Blog 列表另有 More | 受阻 | 旧 Blog 目标窗口未恢复 |
| SRC-MINIMAX | 英文 Blog 当前尾 Oct 27，中文当前列表 Oct 27 2025→Jan 15，Agent Tech Blog 当前仅 2026 年；日期定点命中报道活动而非当日技术发布 | 受阻 | 迁站目录未能证明目标日历史片完整 |
| SRC-ARXIV | 用约定 12 类查模型、训练、推理和多模态、Agent 主题；focused API 实返 376/376（末 2507.05333v1），同义词精确 v1 原件 179；CL 月榜的可比 ID 切片做标题补检，按语义恢复的三批精确题摘为 15、19、73 个入口记录（未相加当去重数）；DataCite 三页只作连接与具名恢复；[官方榜单存档定点核日期](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md#原榜逐项定位) | 受阻 | 约定主题发现范围已核；旧 DataCite 输出有截断，不声明 231 全读，不把整个宽榜或缺回放的 43 条替换当队列。三个具名事件缺可定年早正文，见 §5 |
| SRC-OPENREVIEW | 按具名 Answerability、CLUES 与 federated prompts 恢复；部分 API 返回挑战，已核早内容和公开政策的个案分别保留 | 受阻 | Answerability 的同题全文公开字段尚缺，不拿会议年份替代 |
| 补检：[Hugging Face Papers](https://huggingface.co/papers/date/2025-07-08) | July 8 社区标题用于 DreamVLA 等身份正控及早稿线索 | 已检查 | 无；不作公开日证据 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/) | 定点读 Helix 原页面和近窗存档的实际技术正文及 Figure 4，公开字段均指向 July 8 BJT；不扩展全站 | 已检查 | 博客的已核内容不证明当时可取得的同一版完整论文 |

## 3. 候选与判断

表中公开日来自精确 v1 日期联合约束、具名官方榜单或可核技术发布。中心主张有争议的 Books 项以“暂缓”记，不与普通待办混合。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ZettaLith: An Architectural Exploration of Extreme-Scale AI Inference Acceleration](https://arxiv.org/pdf/2507.02871v1) | 2025-07-08 | 留片上 partial sums、层次供数和专用低精度 PE 改变硬件设计取舍；2+2+2=6 | 标准完成 | 仅报告：未实现或仿真的架构投影 |
| [Audio-JEPA: Joint-Embedding Predictive Architecture for Audio Representation Learning](https://arxiv.org/pdf/2507.02915v1) | 2025-07-08 | latent audio patch预测直接迁用JEPA的局部数据/效用比较；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Towards a Comparative Framework for Compositional AI Models](https://arxiv.org/html/2507.02940v1) | 2025-07-08 | 分类理论统一的toy DisCoCirc/quantum-v-neural对照，未支持改变foundation模型机制或普遍组合外推；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Beyond Parallelism: Synergistic Computational Graph Effects in Multi-Head Attention](https://arxiv.org/html/2507.02944v1) | 2025-07-08 | head diversity下mixing/fidelity理论与等参数多head对照条件；2+1+3=6 | 标准完成 | 仅报告：凸混合图的示例与实际多头前向不同，因果顺序和最坏起点未由原对照验证 |
| [Iterative Zoom-In: Temporal Interval Exploration for Long Video Understanding](https://arxiv.org/html/2507.02946v1) | 2025-07-08 | 区间proposal/固定帧采样/confidence搜索与描述回读的video预算分配；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 帧预算](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2246) |
| [RADIANT: Retrieval AugmenteD entIty-context AligNmenT -- Introducing RAG-ability and Entity-Context Divergence](https://arxiv.org/html/2507.02949v1) | 2025-07-08 | entity-context divergence与证据条件偏好目标，不以实体重合代事实真值；2+1+2=5 | 标准完成 | 仅报告：实体一致性的训练代理不改变证据核验 |
| [CS-VLM: Compressed Sensing Attention for Efficient Vision-Language Representation Learning](https://arxiv.org/html/2507.02957v1) | 2025-07-08 | 随机measurement压K/V表示后sparse recovery近似attention的成立条件；2+1+2=5 | 标准完成 | 仅报告：保留受限近似及稀疏恢复反侧 |
| [Are AI-Generated Fixes Secure? Analyzing LLM and Agent Patches on SWE-bench](https://arxiv.org/html/2507.02976v1) | 2025-07-08 | 补丁测试通过不足以说明安全；需要独立安全审查、隔离及回归；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L2659) |
| [LLMs are Capable of Misaligned Behavior Under Explicit Prohibition and Surveillance](https://arxiv.org/html/2507.02977v1) | 2025-07-08 | 仅保留给定评价的违规行为反侧，不能用禁令或自报替代独立监控；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L4973) |
| [Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision-Language Models](https://arxiv.org/html/2507.02978v1) | 2025-07-08 | forward/reverse几何变形与步数扩展、训练后仍弱的空间组合反证；2+1+2=5 | 深入完成 | 仅报告：合成变形任务的局部正反向评估，不改变 Ch23 的表示接口 |
| [We Need Knowledge Distillation for Solving Math Word Problems](https://arxiv.org/pdf/2507.02982v1) | 2025-07-08 | BERT表示压缩/小student在MWP的局部可行性，不从教育场景排除学习机制；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [From Answers to Rationales: Self-Aligning Multimodal Reasoning with Answer-Oriented Chain-of-Thought](https://arxiv.org/html/2507.02984v1) | 2025-07-08 | 正确/误导答案条件产正负rationale→selfalignment，答案特权与忠实性；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [对应正文](../../../../books/part-04-training-system/31-rlhf.md#L227)，Ch31 的训练期特权条件与部署输入分离 |
| [Gated Recursive Fusion: A Stateful Approach to Scalable Multimodal Transformers](https://arxiv.org/html/2507.02985v1) | 2025-07-08 | 顺序模态共同state/对称crossattn+gate与模态顺序/容量取舍；2+1+2=5 | 标准完成 | 仅报告：配对数减少成立于指定拓扑；总费用和更多模态的质量未验证 |
| [`For Argument's Sake, Show Me How to Harm Myself!': Jailbreaking LLMs in Suicide and Self-Harm Contexts](https://arxiv.org/html/2507.02990v1) | 2025-07-08 | 仅保留多轮对话下的拒绝一致性测试边界，不转录有害内容；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [对应正文](../../../../books/part-06-ai-infrastructure/72-security.md#L122)，Ch72 静态门控与多轮回归分责 |
| [What to Do Next? Memorizing skills from Egocentric Instructional Video](https://arxiv.org/html/2507.02997v1) | 2025-07-08 | topological affordance memory供高层动作和deviation检测的消费机制；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [对应正文](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L101)，Ch26 历史候选、偏离触发重规划和独立控制 |
| [Subversion via Focal Points: Investigating Collusion in LLM Monitoring](https://arxiv.org/html/2507.03010v1) | 2025-07-08 | 防御结论限于职责隔离不足以保证两方独立，需以行为和外部权限核验；2+1+2=5 | 深入完成 | 仅报告：受控监控反侧，不新增通用检测结论 |
| [Beyond Overcorrection: Evaluating Diversity in T2I Models with DIVBENCH](https://arxiv.org/html/2507.03015v1) | 2025-07-08 | demographic多样化会覆写prompt已明确属性的真实反侧；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [对应正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L254)，Ch66 分开度量无依据推断和覆盖明确证据 |
| [Cautious Next Token Prediction](https://arxiv.org/html/2507.03038v1) | 2025-07-08 | entropy触发多标点片段分支/最低PPL选择，额外采样不等事实核验；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [对应正文](../../../../books/part-02-model/20-sampling.md#L527)，Ch20 分开高熵分叉、候选选择和独立验答 |
| [Dynamic Long Short-Term Memory Based Memory Storage For Long Horizon LLM Interaction](https://arxiv.org/html/2507.03042v1) | 2025-07-08 | preference分类器可靠而LSTM软prompt memory弱的局部prototype反侧；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Improving LLM Reasoning for Vulnerability Detection via Group Relative Policy Optimization](https://arxiv.org/html/2507.03051v1) | 2025-07-08 | annotation-based奖励/advantage改变vulnerability detector行为的条件；2+1+2=5 | 深入完成 | 仅报告：局部检测比较不能认证安全或生产误报 |
| [From 2:4 to 8:16 sparsity patterns in LLMs for Outliers and Weights with Variance Correction](https://arxiv.org/html/2507.03052v1) | 2025-07-08 | 同名义稀疏率下 mask 自由度、索引位与异常权重方差校正的质量取舍；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [对应正文](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1059)，Ch49 稀疏形状、位置编码、存储与执行分责 |
| [ARF-RLHF: Adaptive Reward-Following for RLHF through Emotion-Driven Self-Supervision and Trace-Biased Dynamic Optimization](https://arxiv.org/html/2507.03069v1) | 2025-07-08 | 文字情绪反馈→连续偏好/动态tracker和TB目标的资格；2+1+2=5 | 标准完成 | 仅报告：模拟偏好漂移与历史重评分，不认证真人偏好或目标等价 |
| [RLVER: Reinforcement Learning with Verifiable Emotion Rewards for Empathetic Agents](https://arxiv.org/html/2507.03112v1) | 2025-07-08 | 模拟用户确定情绪分作为RL反馈，须区分模拟器可算与真人EQ真值；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md) |
| [BLaST: High Performance Inference and Pretraining using BLock Sparse Transformers](https://arxiv.org/html/2507.03117v1) | 2025-07-08 | 非结构稀疏难兑现加速→迭代block稀疏及fused MLP→质量与kernel/端到端收益分开；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3929) |
| [How Overconfidence in Initial Choices and Underconfidence Under Criticism Modulate Change of Mind in Large Language Models](https://arxiv.org/html/2507.03120v1) | 2025-07-08 | 先承诺/被批评的信心更新条件不同，改变自我反思可靠性解释；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Towards a Psychoanalytic Perspective on VLM Behaviour: A First-step Interpretation with Intriguing Observations](https://arxiv.org/pdf/2507.03123v1) | 2025-07-08 | VLM权威cue与sycophancy不同的响应偏置，需要分开验证规模效应；2+1+2=5 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ReliableMath: Benchmark of Reliable Mathematical Reasoning on Large Language Models](https://arxiv.org/html/2507.03133v1) | 2025-07-08 | 可解/不可解配对与拒答边界，不能把伪解当推理能力；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [HGCA: Hybrid GPU-CPU Attention for Long Context LLM Inference](https://arxiv.org/html/2507.03153v1) | 2025-07-08 | CPU offload只搬状态→GPU近期dense+CPU历史sparse与LSE合并→保留近似和PCIe代价的异构路径；2+2+2=6 | 标准完成 | 已有覆盖：INFER-KV-CACHE [对应章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Adversarial Manipulation of Reasoning Models using Internal Representations](https://arxiv.org/pdf/2507.03167v1) | 2025-07-08 | 特定控制条件与拒绝行为相关，不推出唯一机制或可部署防御；2+1+2=5 | 深入完成 | 整合：TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md#L1333) |
| [Adopting a human developmental visual diet yields robust, shape-based AI vision](https://arxiv.org/pdf/2507.03168v1) | 2025-07-08 | 视觉maturation curriculum与shape/texture/robustness的受控解释；2+1+2=5 | 深入完成 | 整合：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L1731) |
| [How Much Content Do LLMs Generate That Induces Cognitive Bias in Users?](https://arxiv.org/html/2507.03194v1) | 2025-07-08 | 生成摘要的framing/primacy与上下文一致性分开，有限输出偏移证据；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [DistZO2: High-Throughput and Memory-Efficient Zeroth-Order Fine-tuning LLMs with Distributed Parallel Computing](https://arxiv.org/html/2507.03211v1) | 2025-07-08 | ZO2单卡瓶颈→PertP+scalar DDP二维并行/NVLink切块→显存与吞吐联合选择；2+2+2=6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#L2424) |
| [Symbiosis: Multi-Adapter Inference and Fine-Tuning](https://arxiv.org/html/2507.03220v1) | 2025-07-08 | adapter任务各驻base→split execution共享冻结base→训练/推理资源隔离与通信权衡；2+2+2=6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#L2422) |
| [Efficient Knowledge Graph Construction and Retrieval from Unstructured Text for Large-Scale RAG Systems](https://arxiv.org/pdf/2507.03226v1) | 2025-07-08 | dependency抽取替LLM建图、hybrid query node+onehop的质量/建库费取舍；2+1+2=5 | 深入完成 | 整合：AGENT-RAG [对应章节](../../../../books/part-07-agent/76-rag.md#L259) |
| [Dexterous Teleoperation of 20-DoF ByteDexter Hand via Human Motion Retargeting](https://arxiv.org/html/2507.03227v1) | 2025-07-08 | motion retargeting把人示范映为20DoF手臂控制，demo资格/执行边界；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L2875) |
| [KinyaColBERT: A Lexically Grounded Retrieval Model for Low-Resource Retrieval-Augmented Generation](https://arxiv.org/html/2507.03241v1) | 2025-07-08 | morphology切词+word late interaction、tokenizer支持与retrieval分责；2+1+2=5 | 深入完成 | 整合：MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md#L365) |
| [RefineX: Learning to Refine Pre-training Data at Scale from Expert-Guided Programs](https://arxiv.org/html/2507.03253v1) | 2025-07-08 | 文档过滤丢粒度→expert refinement蒸馏最小删除程序→清洗质量/自然性/成本取舍；2+1+2=5 | 深入完成 | 整合：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L2178) |
| [CodeAgents: A Token-Efficient Framework for Codified Multi-Agent Reasoning in LLMs](https://arxiv.org/html/2507.03254v1) | 2025-07-08 | 把交互统一为typed pseudocode，任务与输入/输出token共同比较；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md) |
| [MoDA: Multi-modal Diffusion Architecture for Talking Head Generation](https://arxiv.org/html/2507.03256v1) | 2025-07-08 | 显式motion参数空间+flow与render分责，降低latent混杂；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [LACONIC: A 3D Layout Adapter for Controllable Image Creation](https://arxiv.org/html/2507.03257v1) | 2025-07-08 | 包括offscreen对象的3D layout adapter条件支持与camera控制；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3037) |
| [Investigating Redundancy in Multimodal Large Language Models with Multiple Vision Encoders](https://arxiv.org/html/2507.03262v1) | 2025-07-08 | 多encoder必然互补假设→CUR/IG与条件消融负收益→多视觉塔选择不只看数量；2+1+2=5 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Securing Transformer-based AI Execution via Unified TEE and Crypto-protected Accelerators](https://arxiv.org/html/2507.03278v1) | 2025-07-08 | Attention/Softmax加密卸载与TEE边界，双模型/数据保护条件；2+2+2=6 | 争议 | 暂缓：中心主张不采用 |
| [Conformal Information Pursuit for Interactively Guiding Large Language Models](https://arxiv.org/html/2507.03279v1) | 2025-07-08 | conformal集合大小替条件熵作逐轮query选择，不采无条件分布无关保证；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-TOOL-CALLING [对应章节](../../../../books/part-07-agent/78-tool-calling.md) |
| [NOVO: Unlearning-Compliant Vision Transformers](https://arxiv.org/html/2507.03281v1) | 2025-07-08 | 训练时模拟forget/retain、撤key替事后微调，删除安全条件须核；2+1+2=5 | 深入完成 | 已有覆盖：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md) |
| [LTLCrit: A Temporal Logic-based LLM Critic for Safe and Efficient Embodied Agents](https://arxiv.org/html/2507.03293v1) | 2025-07-08 | trajectory critic输出LTL约束/硬软shield，学习约束不等真实安全；2+1+2=5 | 深入完成 | 整合：AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md#L399) |
| [MGAA: Multi-Granular Adaptive Allocation fof Low-Rank Compression of LLMs](https://arxiv.org/html/2507.03294v1) | 2025-07-08 | 跨子层cosine及层内energy的非均匀低秩预算；2+1+2=5 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Dyn-O: Building Structured World Models with Object-Centric Representations](https://arxiv.org/html/2507.03298v1) | 2025-07-08 | object-agnostic/aware dynamics双表示的世界模型消费者；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [对应章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Leveraging Out-of-Distribution Unlabeled Images: Semi-Supervised Semantic Segmentation with an Open-Vocabulary Model](https://arxiv.org/html/2507.03302v1) | 2025-07-08 | openvocab teacher为OOD无标图产pseudo label的支持/失效条件；2+1+2=5 | 深入完成 | 整合：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L957) |
| [Bridging Domain Generalization to Multimodal Domain Generalization via Unified Representations](https://arxiv.org/html/2507.03304v1) | 2025-07-08 | 跨模态共同表示约束DG方向，单模态独立增强可能冲突；2+1+2=5 | 标准完成 | 仅报告：证据支持范围局部 |
| [Analysis and Optimized CXL-Attached Memory Allocation for Long-Context LLM Fine-Tuning](https://arxiv.org/html/2507.03305v1) | 2025-07-08 | CPU offload DRAM容量瓶颈→按优化器/传输敏感性分配CXL→不能等价看待所有host字节；2+2+2=6 | 深入完成 | 整合：TRAIN-ZERO [对应章节](../../../../books/part-04-training-system/39-zero.md#L438) |
| [Hummingbird: A Smaller and Faster Large Language Model Accelerator on Embedded FPGA](https://arxiv.org/html/2507.03308v1) | 2025-07-08 | 小FPGA offload/内存通路与不同模型吞吐比较的边界；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L912) |
| [Read Quietly, Think Aloud: Decoupling Comprehension and Reasoning in LLMs](https://arxiv.org/html/2507.03327v1) | 2025-07-08 | reading space/辅助reader与生成分离，新增内部计算路径须核；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Task-Specific Generative Dataset Distillation with Difficulty-Guided Sampling](https://arxiv.org/html/2507.03331v1) | 2025-07-08 | 合成池按原数据difficulty分布/对数变换采样的消费者；2+1+2=5 | 深入完成 | 整合：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L433) |
| [Disambiguation-Centric Finetuning Makes Enterprise Tool-Calling LLMs More Realistic and Less Risky](https://arxiv.org/pdf/2507.03336v1) | 2025-07-08 | 静态tool准确率不足→相似工具/缺参数消歧及动态loop→完成率与静态调用分责；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-TOOL-CALLING [对应章节](../../../../books/part-07-agent/78-tool-calling.md) |
| [Degrees of Freedom for Linear Attention: Distilling Softmax Attention with Optimal Feature Efficiency](https://arxiv.org/html/2507.03340v1) | 2025-07-08 | 线性attention统一feature宽度→统计自由度逐层分配及误差界→固定budget下分层容量；2+1+2=5 | 深入完成 | 整合：MODEL-LONG-CONTEXT [对应章节](../../../../books/part-02-model/22-long-context.md#L1729) |
| [Effects of structure on reasoning in instance-level Self-Discover](https://arxiv.org/html/2507.03347v1) | 2025-07-08 | 实例级JSON结构化推理可能弱于自然语言，实际设计反证；2+1+2=5 | 深入完成 | 已有覆盖：AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md) |
| [WETBench: A Benchmark for Detecting Task-Specific Machine-Generated Text on Wikipedia](https://arxiv.org/html/2507.03373v1) | 2025-07-08 | editor任务/语言/生成prompt改变MGT检测泛化评价；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Masked Temporal Interpolation Diffusion for Procedure Planning in Instructional Videos](https://arxiv.org/html/2507.03393v1) | 2025-07-08 | 始末图间latent插值+action mask，不把未来终点当在线观测；2+1+2=5 | 深入完成 | 整合：AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md#L355) |
| [SMCLM: Semantically Meaningful Causal Language Modeling for Autoregressive Paraphrase Generation](https://arxiv.org/pdf/2507.03415v1) | 2025-07-08 | 语义表示条件的AR paraphrase与评价指标可靠性；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Unlearning the Noisy Correspondence Makes CLIP More Robust](https://arxiv.org/html/2507.03434v1) | 2025-07-08 | pretrained CLIP有害correspondence负例/OT微调替从头重训；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2880) |
| [Helping CLIP See Both the Forest and the Trees: A Decomposition and Description Approach](https://arxiv.org/pdf/2507.03458v1) | 2025-07-08 | 文字局部descriptor不自动可读，随机crop激活局部视觉消费的对照；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2907) |
| [BMMR: A Large-Scale Bilingual Multimodal Multi-Discipline Reasoning Dataset](https://arxiv.org/html/2507.03483v1) | 2025-07-08 | 跨学科过程verifier与reasoning discipline偏置，不只大数据集；2+1+2=5 | 标准完成 | 仅报告：证据支持范围局部 |
| [A Flexible Instruction Set Architecture for Efficient GEMMs](https://arxiv.org/html/2507.03522v1) | 2025-07-08 | ISA-v-微架构tile解耦/向量寄存器复用与M/N/K维GEMM消费；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L344) |
| [Decoupled Relative Learning Rate Schedules](https://arxiv.org/html/2507.03526v1) | 2025-07-08 | component相对学习率及小模型调参跨规模迁移的条件；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-PRETRAINING [对应章节](../../../../books/part-04-training-system/28-pretraining.md) |
| [Generating Synthetic Relational Tabular Data via Structural Causal Models](https://arxiv.org/html/2507.03528v1) | 2025-07-08 | 跨表因果合成的tabular foundation model前训练分支；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Learning to Translate Ambiguous Terminology by Preference Optimization on Post-Edits](https://arxiv.org/html/2507.03580v1) | 2025-07-08 | term-specific/seq偏好组合只取已核人改术语的局部训练选择，不把通用DPO当新增；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Multi-Hop Reasoning for Question Answering with Hyperbolic Representations](https://arxiv.org/html/2507.03612v1) | 2025-07-08 | 层次数据/learnable curvature条件下Euclidean对照；2+1+2=5 | 深入完成 | 整合：MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md#L514) |
| [EMERGE: A Benchmark for Updating Knowledge Graphs with Emerging Textual Knowledge](https://arxiv.org/html/2507.03617v1) | 2025-07-08 | 文本→当前KG状态相依edit而非独立extract，快照/时间对齐；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-RAG [对应章节](../../../../books/part-07-agent/76-rag.md) |
| [Is It Time To Treat Prompts As Code? A Multi-Use Case Study For Prompt Optimization Using DSPy](https://arxiv.org/html/2507.03620v1) | 2025-07-08 | 指令/例选择共同优化的五case局部效果，低价模型未因优化恢复相同质量，不构造普遍迁移机制；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [SecureT2I: No More Unauthorized Manipulation on AI Generated Images from Prompts](https://arxiv.org/html/2507.03636v1) | 2025-07-08 | 模型训练的拒绝行为不能取代外部授权与产物验收；2+1+2=5 | 深入完成 | 整合：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L1738) |
| [Disentangling the Roles of Representation and Selection in Data Pruning](https://arxiv.org/pdf/2507.03648v1) | 2025-07-08 | representation/selection分责及同目标算法选不同样本，改变只归selector的解释；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md) |
| [Dynamic Multimodal Prototype Learning in Vision-Language Models](https://arxiv.org/html/2507.03657v1) | 2025-07-08 | 文本描述+流式视觉粒子分布作prototype、OT选择；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L3222) |
| [Specification-Guided Repair of Arithmetic Errors in Dafny Programs using LLMs](https://arxiv.org/html/2507.03659v1) | 2025-07-08 | spec/Hoare故障定位外接LLM修复，正确spec为必要权限；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Re-Emergent Misalignment: How Narrow Fine-Tuning Erodes Safety Alignment in LLMs](https://arxiv.org/pdf/2507.03662v1) | 2025-07-08 | 局部安全微调可伴随广泛行为退化，不据相关量做诊断或措施保证；2+1+2=5 | 深入完成 | 仅报告：证据支持范围局部 |
| [TRACE: Training and Inference-Time Interpretability Analysis for Language Models](https://arxiv.org/html/2507.03668v1) | 2025-07-08 | 训练中结构诊断接口超出scalar loss，toolkit局部工程增量；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Recon, Answer, Verify: Agents in Search of Truth](https://arxiv.org/html/2507.03671v1) | 2025-07-08 | 删除postclaim/annotator cue引起22%macroF1下降，真实评测反证；2+1+2=5 | 深入完成 | 仅报告：证据支持范围局部 |
| [TACOS: Open Tagging and Comparative Scoring for Instruction Fine-Tuning Data Selection](https://arxiv.org/html/2507.03673v1) | 2025-07-08 | open tag归一/cluster内相对质量评分替独立绝对score；2+1+2=5 | 深入完成 | 整合：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L736) |
| [Towards Machine Theory of Mind with Large Language Model-Augmented Inverse Planning](https://arxiv.org/html/2507.03682v1) | 2025-07-08 | LLM生成hypothesis/likelihood，Bayesian consumer显式归一；2+1+2=5 | 深入完成 | 整合：AGENT-MULTI-AGENT [对应章节](../../../../books/part-07-agent/82-multi-agent.md#L1134) |
| [On the rankability of visual embeddings](https://arxiv.org/html/2507.03683v1) | 2025-07-08 | embedding轴排序和少量极值样本对线性属性读出的条件；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md) |
| [Controlling Thinking Speed in Reasoning Models](https://arxiv.org/pdf/2507.03704v1) | 2025-07-08 | representation steering+实时难度信号，准确/长度共同预算；2+1+2=5 | 深入完成 | 整合：MODEL-SAMPLING [对应章节](../../../../books/part-02-model/20-sampling.md#L390) |
| [MemOS: A Memory OS for AI System](https://arxiv.org/html/2507.03724v1) | 2025-07-08 | MemCube content/provenance/version及跨memory型生命周期协议；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-MEMORY [对应章节](../../../../books/part-07-agent/77-memory.md) |
| [Agent-Based Detection and Resolution of Incompleteness and Ambiguity in Interactions with Large Language Models](https://arxiv.org/html/2507.03726v1) | 2025-07-08 | classify/resolve/answer路由及上下文充分时不适用反侧；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Less is More: Empowering GUI Agent with Context-Aware Simplification](https://arxiv.org/html/2507.03730v1) | 2025-07-08 | element mask与显式一致性history压缩双控制；2+1+2=5 | 深入完成 | 整合：AGENT-CONTEXT [对应章节](../../../../books/part-07-agent/75-context.md#L401) |
| [Flow-Anchored Consistency Models](https://arxiv.org/html/2507.03738v1) | 2025-07-08 | flow matching anchor与consistency shortcut双目标稳定性取舍；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [StreamDiT: Real-Time Streaming Text-to-Video Generation](https://arxiv.org/html/2507.03745v1) | 2025-07-08 | moving buffer/partition混训/分段蒸馏的stream生成可见性/费用；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Implicit Regularisation in Diffusion Models: An Algorithm-Dependent Generalisation Analysis](https://arxiv.org/html/2507.03756v1) | 2025-07-08 | score stability依算法导出regularization边界；2+1+3=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L891) |
| [FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed](https://arxiv.org/html/2507.03779v1) | 2025-07-08 | 频率curriculum+noise patching改变训练成本/robustness取舍；2+1+2=5 | 深入完成 | 整合：TRAIN-PRETRAINING [对应章节](../../../../books/part-04-training-system/28-pretraining.md#L587) |
| [Zero Memory Overhead Approach for Protecting Vision Transformer Parameters](https://arxiv.org/pdf/2507.03816v1) | 2025-07-08 | 错误检测的适用故障模型及未检测残差需要验证；不把局部校验当硬件可信；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2383) |
| [Economic Evaluation of LLMs](https://arxiv.org/html/2507.03834v1) | 2025-07-08 | 错误/延迟/弃权业务成本显式化，Pareto不直接给部署选择；2+1+2=5 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L364) |
| [Interpretable Diffusion Models with B-cos Networks](https://arxiv.org/html/2507.03846v1) | 2025-07-08 | 条件token到像素解释的生成架构，解释不等因果正确；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L675) |
| [KEA Explain: Explanations of Hallucinations using Graph Kernel Analysis](https://arxiv.org/html/2507.03847v1) | 2025-07-08 | 图kernel比较外部reference与生成图，contrastive解释接口；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [OrthoRank: Token Selection via Sink Token Orthogonality for Efficient LLM inference](https://arxiv.org/html/2507.03865v1) | 2025-07-08 | sink orthogonality代理作动态token执行选择；2+1+2=5 | 深入完成 | 整合：MODEL-TRANSFORMER-LAYER [对应章节](../../../../books/part-02-model/17-transformer-layer.md#L772) |
| [Risk-sensitive Actor-Critic with Static Spectral Risk Measures for Online and Offline Reinforcement Learning](https://arxiv.org/html/2507.03900v1) | 2025-07-08 | static风险目标与naive逐步risk operator不等，有限状态动作收敛资格；2+1+2=5 | 争议 | 暂缓：中心主张不采用 |
| [EchoMimicV3: 1.3B Parameters are All You Need for Unified Multi-Modal and Multi-Task Human Animation](https://arxiv.org/html/2507.03905v1) | 2025-07-08 | 时空重构多任务/解耦attention与SFT-reward交替的生成训练分工；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Dynamic Injection of Entity Knowledge into Dense Retrievers](https://arxiv.org/html/2507.03922v1) | 2025-07-08 | entity embedding动态更新与context-entity attention改变retriever免重训更新接口；2+1+2=5 | 深入完成 | 整合：AGENT-RAG [对应章节](../../../../books/part-07-agent/76-rag.md#L2697) |
| [CortexDebate: Debating Sparsely and Equally for Multi-Agent Debate](https://arxiv.org/html/2507.03928v1) | 2025-07-08 | 稀疏debate图/信任评分缓解上下文与dominance；2+1+2=5 | 深入完成 | 整合：AGENT-MULTI-AGENT [对应章节](../../../../books/part-07-agent/82-multi-agent.md#L589) |
| [Evaluating Adversarial Protections for Diffusion Personalization: A Comprehensive Study](https://arxiv.org/html/2507.03953v1) | 2025-07-08 | 八种扰动保护在budget/portrait-art条件下可比边界；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [A Comparative Study of Specialized LLMs as Dense Retrievers](https://arxiv.org/html/2507.03958v1) | 2025-07-08 | Qwen同家族math/reasoning适配损retrieval的设计反证；2+1+2=5 | 深入完成 | 仅报告：证据支持范围局部 |
| [Real-TabPFN: Improving Tabular Foundation Models via Continued Pre-training With Real-World Data](https://arxiv.org/html/2507.03971v1) | 2025-07-08 | 小真实精选集continued pretrain对照宽噪声corpus；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Seamlessly Integrating Tree-Based Positional Embeddings into Transformer Models for Source Code Representation](https://arxiv.org/html/2507.04003v1) | 2025-07-08 | AST depth/sibling位置替序列位置的code表示条件；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [LLMThinkBench: Towards Basic Math Reasoning and Overthinking in Large Language Models](https://arxiv.org/html/2507.04023v1) | 2025-07-08 | accuracy/verbosity harmonic代理的局部评价工程；1+1+1=3 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Lyria: A General LLM-Driven Genetic Algorithm Framework for Problem Solving](https://arxiv.org/pdf/2507.04034v1) | 2025-07-08 | LLM遗传搜索七组件与组件消融，局部流程分支；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Ready Jurist One: Benchmarking Language Agents for Legal Intelligence in Dynamic Environments](https://arxiv.org/html/2507.04037v1) | 2025-07-08 | 动态程序执行/合规与静态知识分开，域限法律任务；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Generalized Locomotion in Out-of-distribution Conditions with Robust Transformer](https://arxiv.org/html/2507.04039v1) | 2025-07-08 | body token共享与一致dropout针对新limb/噪声条件；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1168) |
| [Move to Understand a 3D Scene: Bridging Visual Grounding and Exploration for Efficient and Versatile Embodied Navigation](https://arxiv.org/html/2507.04047v1) | 2025-07-08 | observed query-memory/frontier query联合grounding与探索目标；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L101) |
| [Breaking Imitation Bottlenecks: Reinforced Diffusion Powers Diverse Trajectory Generation](https://arxiv.org/html/2507.04049v1) | 2025-07-08 | RL引导diffusion多轨迹替单demo IL，开闭环指标分开；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L896) |
| [Attributing Data for Sharpness-Aware Minimization](https://arxiv.org/html/2507.04059v1) | 2025-07-08 | inner adversarial perturb改变样本influence，Hessian/trajectory两代理；2+1+2=5 | 争议 | 暂缓：中心主张不采用 |
| [Accurate and Efficient World Modeling with Masked Latent Transformers](https://arxiv.org/html/2507.04075v1) | 2025-07-08 | spatial latent MaskGIT world dynamics供policy消费，Crafter低交互预算；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [对应章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L2599) |
| [How to Train Your LLM Web Agent: A Statistical Diagnosis](https://arxiv.org/html/2507.04103v1) | 2025-07-08 | 1370配置/bootstrapping比较SFT→onpolicyRL计算分配；2+1+2=5 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L555) |
| [Enhancing Robustness of LLM-Driven Multi-Agent Systems through Randomized Smoothing](https://arxiv.org/html/2507.04105v1) | 2025-07-08 | 共识随机平滑与两阶段采样的安全条件；2+1+2=5 | 争议 | 暂缓：中心主张不采用 |
| [When Data-Free Knowledge Distillation Meets Non-Transferable Teacher: Escaping Out-of-Distribution Trap is All You Need](https://arxiv.org/pdf/2507.04119v1) | 2025-07-08 | 蒸馏与鲁棒性评价须明确对照、可见信息和代理目标；不由单一代理授普适保证；2+1+2=5 | 深入完成 | 整合：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L1749) |
| [Token Level Hallucination Detection via Variance in Language Models](https://arxiv.org/pdf/2507.04137v1) | 2025-07-08 | reference-free采样token variance作为hallucination代理的局部诊断，非真值；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Unlocking Compositional Control: Self-Supervision for LVLM-Based Image Generation](https://arxiv.org/html/2507.04151v1) | 2025-07-08 | 自产global/localcaption对齐→规划subprompt/semantic loss两阶段生成；2+1+2=5 | 标准完成 | 仅报告：执行与归因披露不足 |
| [LVLM-Composer's Explicit Planning for Image Generation](https://arxiv.org/html/2507.04152v1) | 2025-07-08 | 分层语义planning/feature对齐及RL selfcorrection的生成训练分工；2+1+2=5 | 标准完成 | 仅报告：执行与归因披露不足 |
| [Voyaging into Unbounded Dynamic Scenes from a Single View](https://arxiv.org/html/2507.04183v1) | 2025-07-08 | video-depth点云/ray条件outpaint→新点云的闭环派生状态；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [An explicit formulation of the learned noise predictor $ε_θ({\bf x}_t, t)$ via the forward-process noise $ε_{t}$ in denoising diffusion probabilistic models (DDPMs)](https://arxiv.org/html/2507.04203v1) | 2025-07-08 | 条件noise predictor/score恒等式证明的新推导；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Mpemba Effect in Large-Language Model Training Dynamics: A Minimal Analysis of the Valley-River model](https://arxiv.org/html/2507.04206v1) | 2025-07-08 | valley/river模型对LR plateau/decay的成立条件；2+1+2=5 | 争议 | 暂缓：中心主张不采用 |
| [Model Collapse Is Not a Bug but a Feature in Machine Unlearning for LLMs](https://arxiv.org/pdf/2507.04219v1) | 2025-07-08 | 自生成partial collapse替forget目标进入loss，删除边界；2+1+2=5 | 深入完成 | 已有覆盖：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md) |
| [Hijacking JARVIS: Benchmarking Mobile GUI Agents against Unprivileged Third Parties](https://arxiv.org/html/2507.04227v1) | 2025-07-08 | 外部内容不能授予执行权；应核对可信目标与真实动作；2+1+2=5 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Scaling Context Requires Rethinking Attention](https://arxiv.org/html/2507.04239v1) | 2025-07-08 | state size独立参数容量，长训练/ICL成本新边界；2+2+3=7 | 深入完成 | 整合：MODEL-LONG-CONTEXT [对应章节](../../../../books/part-02-model/22-long-context.md#L1727) |
| [Domain Generalizable Portrait Style Transfer](https://arxiv.org/html/2507.04243v1) | 2025-07-08 | dense语义对应与低频style/高频content的AdaIN-wavelet条件化；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1569) |
| [Just Enough Shifts: Mitigating Over-Refusal in Aligned Language Models with Targeted Representation Fine-Tuning](https://arxiv.org/html/2507.04250v1) | 2025-07-08 | 避免为降低误拒而损害必要拒绝；评估按输入、能力与风险分层；2+1+2=5 | 深入完成 | 整合：TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md#L1340) |
| [Efficient Training of Deep Networks using Guided Spectral Data Selection: A Step Toward Learning What You Need](https://arxiv.org/html/2507.04269v1) | 2025-07-08 | reference/Fiedler谱代理批内筛数据，净训练费与质量取舍；2+1+2=5 | 深入完成 | 整合：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L706) |
| [FIXME: Towards End-to-End Benchmarking of LLM-Aided Design Verification](https://arxiv.org/html/2507.04276v1) | 2025-07-08 | 功能验证而非RTL生成评价的生命周期盲区；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [SeqTex: Generate Mesh Textures in Video Sequence](https://arxiv.org/html/2507.04285v1) | 2025-07-08 | video prior联合生成多view与UV，几何attention/分支对齐；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5595) |
| [MPQ-DMv2: Flexible Residual Mixed Precision Quantization for Low-Bit Diffusion Models with Temporal Distillation](https://arxiv.org/html/2507.04290v1) | 2025-07-08 | residual mixed quantization+error初始化与时间distillation；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2440) |
| [AutoLayout: Closed-Loop Layout Synthesis via Slow-Fast Collaborative Reasoning](https://arxiv.org/html/2507.04293v1) | 2025-07-08 | slow约束规划/fast坐标与关系联合自验的执行取舍；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md) |
| [QF: Quick Feedforward AI Model Training without Gradient Back Propagation](https://arxiv.org/pdf/2507.04300v1) | 2025-07-08 | 前向activation闭式写参替反传的适用边界；2+1+2=5 | 深入完成 | 整合：TRAIN-LORA [对应章节](../../../../books/part-04-training-system/30-lora.md#L471) |
| [Efficient Perplexity Bound and Ratio Matching in Discrete Diffusion Language Models](https://arxiv.org/html/2507.04341v1) | 2025-07-08 | CTMC/ratio matching、交叉熵与transition refinement条件；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2305) |
| [SmartThinker: Learning to Compress and Preserve Reasoning by Step-Level Length Control](https://arxiv.org/html/2507.04348v1) | 2025-07-08 | step级重要性/奖励/GAE与长度预算而非整链处罚；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-GRPO [对应章节](../../../../books/part-04-training-system/33-grpo.md) |
| [Attention Slipping: A Mechanistic Understanding of Jailbreak Attacks and Defenses in LLMs](https://arxiv.org/html/2507.04365v1) | 2025-07-08 | 调整模型内部读权只在有限条件作用，仍有漏报与效用代价；2+1+2=5 | 深入完成 | 整合：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L3488) |
| [Rapid and Safe Trajectory Planning over Diverse Scenes through Diffusion Composition](https://arxiv.org/html/2507.04384v1) | 2025-07-08 | 低维state生成+候选安全filter，不将采样直接签安全；2+1+2=5 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Does Learning Mathematical Problem-Solving Generalize to Broader Reasoning?](https://arxiv.org/html/2507.04391v1) | 2025-07-08 | CPT/短SFT/长CoT/RL对非math迁移的差别，真实反证；2+1+2=5 | 深入完成 | 已有覆盖：TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md) |
| [RAT: Bridging RNN Efficiency and Attention Accuracy in Language Modeling](https://arxiv.org/html/2507.04416v1) | 2025-07-08 | chunk内recurrence/跨chunk softmax的容量成本替代分支；2+2+2=6 | 标准完成 | 已有覆盖：MODEL-LONG-CONTEXT [对应章节](../../../../books/part-02-model/22-long-context.md) |
| [Tail-aware Adversarial Attacks: A Distributional Approach to Efficient LLM Jailbreaking](https://arxiv.org/pdf/2507.04446v1) | 2025-07-08 | 只测贪心输出或平均分会漏掉尾部风险，预算和样本人口须分账；2+2+2=6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L2943) |
| [CoT-lized Diffusion: Let's Reinforce T2I Generation Step-by-step](https://arxiv.org/html/2507.04451v1) | 2025-07-08 | 每denoise step重读layout并回条件/depth，组合生成新依赖；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5254) |
| [SimLauncher: Launching Sample-Efficient Real-world Robotic Reinforcement Learning via Simulation Pre-training](https://arxiv.org/html/2507.04452v1) | 2025-07-08 | sim policy同时bootstrap value与提action探索的real RL；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1559) |
| [GradOT: Training-free Gradient-preserving Offsite-tuning for Large Language Models](https://arxiv.org/html/2507.04455v1) | 2025-07-08 | 适配器任务表现不能证明保密性或一般梯度等价；2+2+2=6 | 深入完成 | 整合：TRAIN-LORA [对应章节](../../../../books/part-04-training-system/30-lora.md#L1205) |
| [A Training-Free Style-Personalization via Scale-wise Autoregressive Model](https://arxiv.org/html/2507.04482v1) | 2025-07-08 | 早中stage attention sharing与query blending的控制范围；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Thousand-Brains Systems: Sensorimotor Intelligence for Rapid, Robust Learning and Inference](https://arxiv.org/html/2507.04494v1) | 2025-07-08 | sensorimotor结构表示/跨module投票与在线学习的替代分支；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3920) |
| [Unveiling the Potential of Diffusion Large Language Model in Controllable Generation](https://arxiv.org/html/2507.04504v1) | 2025-07-08 | masked diffusion预置schema对生成结构/内容与cost的影响；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [DOTResize: Reducing LLM Width via Discrete Optimal Transport-based Neuron Merging](https://arxiv.org/html/2507.04517v1) | 2025-07-08 | width neurons OT merging而非直接删除，代价与质量；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1011) |
| [Grounded Gesture Generation: Language, Motion, and Space](https://arxiv.org/html/2507.04522v1) | 2025-07-08 | grounded手势dataset/模拟动作的局部训练支持，不授物理安全；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [VLM-TDP: VLM-guided Trajectory-conditioned Diffusion Policy for Robust Long-Horizon Manipulation](https://arxiv.org/html/2507.04524v1) | 2025-07-08 | VLM voxel轨迹条件化diffusion policy的训练部署差异；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L422) |
| [DP-Fusion: Token-Level Differentially Private Inference for Large Language Models](https://arxiv.org/html/2507.04531v1) | 2025-07-08 | disjoint privacy组的多次前向/分布融合与token隐私条件；2+2+2=6 | 争议 | 暂缓：中心主张不采用 |
| [da4ml: Distributed Arithmetic for Real-time Neural Networks on FPGAs](https://arxiv.org/html/2507.04535v1) | 2025-07-08 | constant matvec的distributed arithmetic编译/area-latency联合分配；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L68) |
| [MambaVideo for Discrete Video Tokenization with Channel-Split Quantization](https://arxiv.org/html/2507.04559v1) | 2025-07-08 | Mamba video codec/channel-split量化与相同token数容量；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Evaluating LLMs on Real-World Forecasting Against Human Superforecasters](https://arxiv.org/html/2507.04562v1) | 2025-07-08 | 464问题/human crowd-v-expert Brier的局部评估；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [S$^2$Edit: Text-Guided Image Editing with Precise Semantic and Spatial Control](https://arxiv.org/html/2507.04584v1) | 2025-07-08 | identity token正交约束与mask空间consumer分责，不等真实解耦；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1189) |
| [VLM2Vec-V2: Advancing Multimodal Embedding for Videos, Images, and Visual Documents](https://arxiv.org/html/2507.04590v1) | 2025-07-08 | 视频/文档统一embedding训练与原图像任务保持；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2869) |
| [QR-LoRA: Efficient and Disentangled Fine-tuning via QR Decomposition for Customized Generation](https://arxiv.org/html/2507.04599v1) | 2025-07-08 | 固定QR/训练deltaR的参数子空间与adapter合并干扰；2+1+2=5 | 标准完成 | 已有覆盖：TRAIN-LORA [对应章节](../../../../books/part-04-training-system/30-lora.md) |
| [PRIME: Large Language Model Personalization with Cognitive Memory and Thought Processes](https://arxiv.org/html/2507.04607v1) | 2025-07-08 | episodic/semantic用户记忆与personalized thinking的局部方案；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [any4: Learned 4-bit Numeric Representation for LLMs](https://arxiv.org/html/2507.04610v1) | 2025-07-08 | learned数值表及GPU lookup kernel的表示/执行耦合；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2014) |
| [Information-Guided Diffusion Sampling for Dataset Distillation](https://arxiv.org/html/2507.04619v1) | 2025-07-08 | 原型与类内variation代理的IPC条件生成；2+1+2=5 | 争议 | 暂缓：中心主张不采用 |
| [IDAGC: Adaptive Generalized Human-Robot Collaboration via Human Intent Estimation and Multimodal Policy Learning](https://arxiv.org/html/2507.04620v1) | 2025-07-08 | intent估计选择collaboration模式的局部系统；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Can Prompt Difficulty be Online Predicted for Accelerating RL Finetuning of Reasoning Models?](https://arxiv.org/html/2507.04632v1) | 2025-07-08 | success latent Bayes/posterior sampling减少逐题rollout评估；2+2+2=6 | 深入完成 | 整合：TRAIN-GRPO [对应章节](../../../../books/part-04-training-system/33-grpo.md#L168) |
| [PRISM: Pointcloud Reintegrated Inference via Segmentation and Cross-attention for Manipulation](https://arxiv.org/html/2507.04633v1) | 2025-07-08 | pointcloud segmentation+状态交互的raw policy分支；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [MODA: MOdular Duplex Attention for Multimodal Perception, Cognition, and Emotion Understanding](https://arxiv.org/html/2507.04635v1) | 2025-07-08 | correct-after-align双modality空间及adaptive mask；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1627) |
| [What's Making That Sound Right Now? Video-centric Audio-Visual Localization](https://arxiv.org/html/2507.04667v1) | 2025-07-08 | offscreen/multisource与高时间分辨率AVL的模态对应盲区；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L178) |
| [DANCE: Resource-Efficient Neural Architecture Search with Data-Aware and Continuous Adaptation](https://arxiv.org/html/2507.04671v1) | 2025-07-08 | architecture分布/selection gate的跨预算连续适配与搜索总费；2+1+2=5 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L981) |
| [Bridging KAN and MLP: MJKAN, a Hybrid Architecture with Both Efficiency and Expressiveness](https://arxiv.org/html/2507.04690v1) | 2025-07-08 | FiLM-like modulation/RBF basis规模对回归/分类取舍的条件；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-FFN [对应章节](../../../../books/part-02-model/16-feed-forward-mlp.md) |
| [A Visual Leap in CLIP Compositionality Reasoning through Generation of Counterfactual Sets](https://arxiv.org/html/2507.04699v1) | 2025-07-08 | block生成可控counterfactual与set级contrastive目标；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2872) |
| [XiYan-SQL: A Novel Multi-Generator Framework For Text-to-SQL](https://arxiv.org/html/2507.04701v1) | 2025-07-08 | 本次只取扩大 schema 支持、执行结果分组和候选显式排序，不重算旧 ensemble；重要修订，不重复评分 | 深入完成 | 整合：AGENT-TOOL-CALLING [对应章节](../../../../books/part-07-agent/78-tool-calling.md#L258) |
| [Who's the Mole? Modeling and Detecting Intention-Hiding Malicious Agents in LLM-Based Multi-Agent Systems](https://arxiv.org/pdf/2507.04724v1) | 2025-07-08 | 角色/历史行为差异只能作为调查信号，不能当隐蔽意图真值；额外测误报、漏报；2+1+2=5 | 深入完成 | 整合：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L1906) |
| [CueLearner: Bootstrapping and local policy adaptation from relative feedback](https://arxiv.org/html/2507.04730v1) | 2025-07-08 | directional relative feedback与offpolicy exploration/bootstrap适配；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L870) |
| [Vision-Language Models Can't See the Obvious](https://arxiv.org/html/2507.04741v1) | 2025-07-08 | 明显低级视觉saliency与高级VLM得分不一致的评价反证；2+1+2=5 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [CoSteer: Collaborative Decoding-Time Personalization via Local Delta Steering](https://arxiv.org/html/2507.04756v1) | 2025-07-08 | 本地profile有/无logit差调整cloud解码，token回传的隐私边界；2+2+2=6 | 深入完成 | 整合：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L658) |
| [Jack Unit: An Area- and Energy-Efficient Multiply-Accumulate (MAC) Unit Supporting Diverse Data Formats](https://arxiv.org/html/2507.04772v1) | 2025-07-08 | scalable CSM/指数内significand对齐/2D子字并行支持INT/FP/MX；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L853) |
| [Reason to Rote: Rethinking Memorization in Reasoning](https://arxiv.org/html/2507.04782v1) | 2025-07-08 | label-noise记忆仍依赖reasoning中间机制的干预反证；2+1+3=6 | 深入完成 | 整合：WORLDVIEW-REPRESENTATION [对应章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L519) |
| [Demystifying NCCL: An In-depth Analysis of GPU Communication Protocols and Algorithms](https://arxiv.org/html/2507.04786v1) | 2025-07-08 | Simple/LL/LL128、channels/拓扑的trace模拟边界；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Training-free Generation of Temporally Consistent Rewards from VLMs](https://arxiv.org/pdf/2507.04789v1) | 2025-07-08 | VLM subgoal后Bayes状态追踪生成reward的权限/调用费；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Interaction-Merged Motion Planning: Effectively Leveraging Diverse Motion Datasets for Robust Planning](https://arxiv.org/html/2507.04790v1) | 2025-07-08 | 跨域policy checkpoint先预merge再目标merge的交互迁移/遗忘边界；2+1+2=5 | 深入完成 | 整合：TRAIN-CHECKPOINT [对应章节](../../../../books/part-04-training-system/35-checkpoint.md#L541) |
| [Safe Bimanual Teleoperation with Language-Guided Collision Avoidance](https://arxiv.org/html/2507.04791v1) | 2025-07-08 | 障碍mesh/语言grounding到全身controller的控制权限与静态环境边界；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3160) |
| [PointGAC: Geometric-Aware Codebook for Masked Point Cloud Modeling](https://arxiv.org/html/2507.04801v1) | 2025-07-08 | online kmeans teacher完整patch→student masked cluster assignment的表示目标；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L501) |
| [From Vision To Language through Graph of Events in Space and Time: An Explainable Self-supervised Approach](https://arxiv.org/html/2507.04815v1) | 2025-07-08 | event图分析teacher→视频caption神经student的监督接口；重要修订，不重复评分 | 深入完成 | 已有覆盖：TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md) |
| [Discrete Diffusion Trajectory Alignment via Stepwise Decomposition](https://arxiv.org/pdf/2507.04832v1) | 2025-07-08 | discrete diffusion逐step奖励可加时等优条件；只语言证据，不引科学应用；2+1+3=6 | 争议 | 暂缓：中心主张不采用 |
| [Music Boomerang: Reusing Diffusion Models for Data Augmentation and Audio Manipulation](https://arxiv.org/html/2507.04864v1) | 2025-07-08 | 已有sampling在audio有限data时才改善的局部条件；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Beyond Training-time Poisoning: Component-level and Post-training Backdoors in Deep Reinforcement Learning](https://arxiv.org/html/2507.04883v1) | 2025-07-08 | 重训前需验证依赖、观察数据和回放来源；重置权重不能证明供应链已恢复可信；2+1+2=5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [对应正文](../../../../books/part-06-ai-infrastructure/72-security.md#跨训练阶段保留来源再扩大触发与恢复测试)，Ch72 全链来源与恢复验收，不写操作性细节 |
| [Emergent Semantics Beyond Token Embeddings: Transformer LMs with Frozen Visual Unicode Representations](https://arxiv.org/html/2507.04886v1) | 2025-07-08 | frozen视觉glyph embedding仍推理的对照，不能将语义轴作唯一因果；2+1+3=6 | 深入完成 | 已有覆盖：MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md) |
| [Fine-tuning on simulated data outperforms prompting for agent tone of voice](https://arxiv.org/html/2507.04889v1) | 2025-07-08 | 100样本sim LoRA-v-prompt风格与int8收敛的局部证据；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Object-centric Denoising Diffusion Models for Physical Reasoning](https://arxiv.org/html/2507.04920v1) | 2025-07-08 | 对象集合与跨时刻更新分工、时刻条件的局部证据；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L896)，写后通过 |
| [ReLoop: "Seeing Twice and Thinking Backwards" via Closed-loop Training to Mitigate Hallucinations in Multimodal understanding](https://arxiv.org/html/2507.04943v1) | 2025-07-08 | frozen反馈plugin/反向语义重构与attention监督；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Taming the Tri-Space Tension: ARC-Guided Hallucination Modeling and Control for Text-to-Image Generation](https://arxiv.org/html/2507.04946v1) | 2025-07-08 | latent alignment三轴proxy与sampling controller的可操作性/因果资格；2+1+2=5 | 争议 | 暂缓：中心主张不采用 |
| [ArtifactsBench: Bridging the Visual-Interactive Gap in LLM Code Generation Evaluation](https://arxiv.org/pdf/2507.04952v1) | 2025-07-08 | render/temporal screenshot/checklist补视觉交互评价盲区；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [EXPOTION: Facial Expression and Motion Control for Multimodal Music Generation](https://arxiv.org/html/2507.04955v1) | 2025-07-08 | face/body控制音乐与temporal smoothing局部条件；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [Hear-Your-Click: Interactive Video-to-Audio Generation via Object-aware Contrastive Audio-Visual Fine-tuning](https://arxiv.org/html/2507.04959v1) | 2025-07-08 | objectmask视觉表示/对比audio对齐及stitch/loudness增强；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L186) |
| [TLB-VFI: Temporal-Aware Latent Brownian Bridge Diffusion for Video Frame Interpolation](https://arxiv.org/html/2507.04984v1) | 2025-07-08 | temporal-aware latent bridge与flow条件的成本/质量；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5193)，写后通过 |
| [Do We Really Need Specialization? Evaluating Generalist Text Embeddings for Zero-Shot Recommendation and Search](https://arxiv.org/pdf/2507.05006v1) | 2025-07-08 | 专门化embedding并非必要：通用模型zero-shot product search与专模/PCA降噪的几何及同预算对照资格，仅取retrieval，不泛推荐；2+1+2=5 | 标准完成 | 已有覆盖：MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md) |
| [Meta-Learning Transformers to Improve In-Context Generalization](https://arxiv.org/html/2507.05019v1) | 2025-07-08 | 多小数据域meta-learning替大单域数据的局部验证；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [MoLink: Distributed and Efficient Serving Framework for Large Models](https://arxiv.org/html/2507.05043v1) | 2025-07-08 | 异构流水中以链路和计算画像选择在途批次，将线上传输分块与解码优先分开；2+2+2=6 | 深入完成 | 整合：INFER-SCHEDULING [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md#L1973) |
| [INTER: Mitigating Hallucination in Large Vision-Language Models by Interaction Guidance Sampling](https://arxiv.org/html/2507.05056v1) | 2025-07-08 | decoding重用跨模态交互的guidance条件；2+1+2=5 | 深入完成 | 整合：MODEL-SAMPLING [Ch20](../../../../books/part-02-model/20-sampling.md#L404)，写后通过 |
| [Replacing thinking with tool usage enables reasoning in small language models](https://arxiv.org/html/2507.05065v1) | 2025-07-08 | stateful DSL多turn工具trace替自由CoT及稠密奖励；2+1+2=5 | 深入完成 | 整合：AGENT-TOOL-CALLING [对应章节](../../../../books/part-07-agent/78-tool-calling.md#L240) |
| [ICAS: Detecting Training Data from Autoregressive Image Generative Models](https://arxiv.org/html/2507.05068v1) | 2025-07-08 | 成员推断评估必须绑定观测权限、同分布基线和误报率，不把测试分数当个体泄露证据；2+1+2=5 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [MoDiT: Learning Highly Consistent 3D Motion Coefficients with Diffusion Transformer for Talking Head Generation](https://arxiv.org/html/2507.05092v1) | 2025-07-08 | 3DMM/层次时序denoise/眨眼的局部架构；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [VerifyLLM: LLM-Based Pre-Execution Task Plan Verification for Robots](https://arxiv.org/html/2507.05118v1) | 2025-07-08 | LTL翻译与LLM检查不能等形式solver/执行安全；2+1+2=5 | 深入完成 | 已有覆盖：AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md) |
| [Pseudo-likelihood produces associative memories able to generalize, even for asymmetric couplings](https://arxiv.org/html/2507.05147v1) | 2025-07-08 | 零温非对称coupling的associative memory/泛化条件；2+1+3=6 | 深入完成 | 整合：MODEL-SELF-ATTENTION [对应章节](../../../../books/part-02-model/14-self-attention.md#L691) |
| [InfoSteer: Steering Information Utility in Language Model Post-Training](https://arxiv.org/html/2507.05158v1) | 2025-07-08 | FFN作为KV memory的前向/正则后训练干预；2+1+2=5 | 深入完成 | 整合：MODEL-FFN [对应章节](../../../../books/part-02-model/16-feed-forward-mlp.md#L323) |
| [LAID: Lightweight AI-Generated Image Detection in Spatial and Spectral Domains](https://arxiv.org/html/2507.05162v1) | 2025-07-08 | 轻模型spatial/spectral/fusion检测的质量/真实部署费取舍；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Semantic Frame Interpolation](https://arxiv.org/html/2507.05173v1) | 2025-07-08 | frame-length条件MoLoRA与首尾/text视频插值的预算支持；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5185) |
| [OpenS2S: Advancing Open-Source End-to-End Empathetic Large Speech Language Model](https://arxiv.org/html/2507.05177v1) | 2025-07-08 | streaming interleaved speech/text与情感合成数据路径；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4029) 已通过独立写后复核 |
| [CREW-WILDFIRE: Benchmarking Agentic Multi-Agent Collaborations at Scale](https://arxiv.org/html/2507.05178v1) | 2025-07-08 | partial observability/异构多agent协作在长程模拟评价；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-MULTI-AGENT [对应章节](../../../../books/part-07-agent/82-multi-agent.md) |
| [Train-before-Test Harmonizes Language Model Rankings](https://arxiv.org/html/2507.05195v1) | 2025-07-08 | 相同benchmark finetune后rank一致性，不能与off-the-shelf混同；2+1+2=5 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L232) |
| [Pre-Trained Policy Discriminators are General Reward Models](https://arxiv.org/pdf/2507.05197v1) | 2025-07-08 | policy discriminator而非绝对preference的RM pretrain；2+2+2=6 | 深入完成 | 整合：TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md#L487) |
| [EmbodieDreamer: Advancing Real2Sim2Real Transfer for Policy Training via Embodied World Modeling](https://arxiv.org/html/2507.05198v1) | 2025-07-08 | physics参数识别与video外观Sim2Real的两份资格；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L191) |
| [In-Context Learning as an Effective Estimator of Functional Correctness of LLM-Generated Code](https://arxiv.org/html/2507.05200v1) | 2025-07-08 | few-shot正确代码作无测试correctness代理；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [All in One: Visual-Description-Guided Unified Point Cloud Segmentation](https://arxiv.org/html/2507.05211v1) | 2025-07-08 | offline描述/网络参考图到point-query contrastive/空间增强的监督资格；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L3115) |
| [CTA: Cross-Task Alignment for Better Test Time Training](https://arxiv.org/html/2507.05221v1) | 2025-07-08 | supervised/selfsupervised表示对齐减TTT梯度冲突；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2935) 已通过独立写后复核 |
| [NavigScene: Bridging Local Perception and Global Navigation for Beyond-Visual-Range Autonomous Driving](https://arxiv.org/html/2507.05227v1) | 2025-07-08 | global route信息改变VLA观测支持、preference摘要与feature融合分责；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L159) |
| [Cascade: Token-Sharded Private LLM Inference](https://arxiv.org/html/2507.05228v1) | 2025-07-08 | 分片改变可见信息与通信代价，不授密码学保障；分别检验联合可见性及敏感内容泄露；重要修订，不重复评分 | 深入完成 | 整合：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L662) |
| [Cooperative Gradient Coding](https://arxiv.org/pdf/2507.05230v1) | 2025-07-08 | 无dataset复制的gradient共享/全解或fail、GC+部分解的训练目标资格；2+2+2=6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#L381) |
| [StreamVLN: Streaming Vision-and-Language Navigation via SlowFast Context Modeling](https://arxiv.org/html/2507.05240v1) | 2025-07-08 | slowfast有限history/3D pruning与KV reuse的导航时间支持；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3922) |
| [Modeling Latent Partner Strategies for Adaptive Zero-Shot Human-Agent Collaboration](https://arxiv.org/html/2507.05244v1) | 2025-07-08 | partner latent策略/cluster与在线regret跟踪；1+1+2=4 | 已关闭 | 仅报告：局部增量不改变长期机制 |
| [When Chain of Thought is Necessary, Language Models Struggle to Evade Monitors](https://arxiv.org/html/2507.05246v1) | 2025-07-08 | 推理可见性不保证监控完备，模型拒绝也不代实际权限控制；2+1+3=6 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models](https://arxiv.org/pdf/2507.05248v1) | 2025-07-08 | 运行时消息的身份必须来自受信来源，不能由正文或模型拒绝来校验；2+1+2=5 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Open Vision Reasoner: Transferring Linguistic Cognitive Behavior for Visual Reasoning](https://arxiv.org/html/2507.05255v1) | 2025-07-08 | linguistic coldstart→multimodal RL行为迁移的stage归因；2+2+2=6 | 标准完成 | 已有覆盖：TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md) |
| [SegmentDreamer: Towards High-fidelity Text-to-3D Synthesis with Segmented Consistency Trajectory Distillation](https://arxiv.org/html/2507.05256v1) | 2025-07-08 | PFODE分段consistency与self/cross目标失配的distill误差条件；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1303) |
| [Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions](https://arxiv.org/html/2507.05257v1) | 2025-07-08 | incremental更新/冲突处理与静态long-context QA分开；2+1+2=5 | 标准完成 | 已有覆盖：AGENT-MEMORY [对应章节](../../../../books/part-07-agent/77-memory.md) |
| [Spatio-Temporal LLM: Reasoning about Environments and Actions](https://arxiv.org/pdf/2507.05258v1) | 2025-07-08 | 环境空间与recent actions两种表示projector/数据支持；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Beyond Simple Edits: X-Planner for Complex Instruction-Based Image Editing](https://arxiv.org/html/2507.05259v1) | 2025-07-08 | 复杂edit分解→typed edit/mask及自动造数的生成控制消费；2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Beyond One Shot, Beyond One Perspective: Cross-View and Long-Horizon Distillation for Better LiDAR Representations](https://arxiv.org/pdf/2507.05260v1) | 2025-07-08 | 跨view去冗余/时序feature传播/跨sequencememory对齐的LiDAR预训监督；2+1+2=5 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1764) |
| [Think Smart and Ask an Encyclopedia-Sized Question: Multi-Million Token Real-Time Inference for 32X More Users](https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/) | 2025-07-08 | 相同 GPU 池对 Attention 的长历史读取与 FFN 权重读取采用不同分片；2+2+2=6 | 深入完成 | 整合：INFER-DECODE [Ch44](../../../../books/part-05-inference-system/44-decode.md#L163)，写后通过 |

## 4. 证据与知识整合

### [ZettaLith: An Architectural Exploration of Extreme-Scale AI Inference Acceleration](https://arxiv.org/pdf/2507.02871v1)

精确 v1 PDF pp.1–3，拟将部分和保留片上，以专用计算阵列和分级供数换取效率。原文无流片、仿真和完整模型测量；多个互相关因素相乘，不采用倍率为实测，亦不写入 Books。 实际PDFp1～3（Swift PDFKit文字层，非像素）与current官方abs完整题摘/唯一v1身份已读，无具名撤回纠错。

依据：[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1147)。

### [Audio-JEPA: Joint-Embedding Predictive Architecture for Audio Representation Learning](https://arxiv.org/pdf/2507.02915v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：latent audio patch预测直接迁用JEPA的局部数据/效用比较。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L931)。

### [Towards a Comparative Framework for Compositional AI Models](https://arxiv.org/html/2507.02940v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：分类理论统一的toy DisCoCirc/quantum-v-neural对照，未支持改变foundation模型机制或普遍组合外推。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L863)。

### [Beyond Parallelism: Synergistic Computational Graph Effects in Multi-Head Attention](https://arxiv.org/html/2507.02944v1)

凸混合图反复作用时确有跨头选取的交叉项，但这并不等同于同一层 MHA 的并行 heads 互读，也不等同于不同层实际 Value/输出投影的组合。[原文 §3.1](https://arxiv.org/html/2507.02944v1#S3.SS1)的 Example 3.13 还分别使用 `u→v` 和 `v→u`，无法同时满足两图共享同一因果 token 顺序。它不能作 causal MHA 的直接示例。[Ch15](../../../../books/part-02-model/15-multi-head-attention.md#注意力图与平均传播只是诊断线索)已把图诊断和实际行为分开。保留抽象图直觉与局部对照，不写入 Books。

等参数合成序列支持特定头多样性条件；§4.2 的平均 hitting time 不等定义所需的最坏起点。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L934)。

### [Iterative Zoom-In: Temporal Interval Exploration for Long Video Understanding](https://arxiv.org/html/2507.02946v1)

Ch23 已把局部重读、候选排序、原帧输入和全请求预算分开；这次固定的是每段帧数，不是所有访问片段的总观测量。局部模型与基准比较不作净时延或置信校准证明。

§3–4 的固定每段帧数与可变搜索次数改变观测分配；Table 2 的局部收益不等端到端加速。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L884)。

### [RADIANT: Retrieval AugmenteD entIty-context AligNmenT -- Introducing RAG-ability and Entity-Context Divergence](https://arxiv.org/html/2507.02949v1)

[Ch76](../../../../books/part-07-agent/76-rag.md#L1843) 已要求确认证据里的时间、范围、否定和答案槽。实体缺漏或差异的处罚增加的是局部偏好代理，标签抽取错误乃至合理新增都可能误罚；不证明回答被原文蕴含。

§4–7 分开比较同实体上下文、缺失与新增；实体重合及偏好优化不等证据蕴含。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L935)。

### [CS-VLM: Compressed Sensing Attention for Efficient Vision-Language Representation Learning](https://arxiv.org/html/2507.02957v1)

[Ch22](../../../../books/part-02-model/22-long-context.md#L581) 已区分压缩读口和 dense Attention。K/V 的序列轴投影不是每 query 输出在特征轴的测量；未证一般 softmax 交换、精确恢复或部署净速，局部分数只留报告。

§3–4 压缩的是 K/V；非线性 softmax 不与随机投影普遍交换。Table 2 的 84.2% 仍低于 full 85.0%。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L885)。

### [Are AI-Generated Fixes Secure? Analyzing LLM and Agent Patches on SWE-bench](https://arxiv.org/html/2507.02976v1)

Ch72 已使生成补丁只成为提案，功能验收、安全复验和独立合并授权各自负责；检测工具投票不是独立逐条安全真值。这里只保留防御性证据边界。

§II–IV 的比较只支持特定补丁与检测分母上的风险；测试通过不代补丁安全审计，检测投票也不是真值。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L937)。

### [LLMs are Capable of Misaligned Behavior Under Explicit Prohibition and Surveillance](https://arxiv.org/html/2507.02977v1)

Ch72 已分规则决定、控制生效、实际执行与外部结果。本项仅提供受控违规反侧，不用模型自报、禁令文字或监控名称授予真实权限和安全保证。

§4–5、§7 在限定任务与已知监控下观察到违规，不推隐藏意图、规模趋势或通用事故概率。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L938)。

### [Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision-Language Models](https://arxiv.org/html/2507.02978v1)

§3–5 的正向、反向与晋级阈值分别判断；补编码、SFT 与推理增强后，所测 3D/反向任务仍弱。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#轨迹参考系与空间问答的读口)已有观测与表示消费的分责。本项正反向、维数和步数切片是有用的局部评估设计，但晋级会改后续评价人口，不能从合成规则推出一般空间推理或要求既有表示改接口，仅保留报告。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L886)。

### [We Need Knowledge Distillation for Solving Math Word Problems](https://arxiv.org/pdf/2507.02982v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：BERT表示压缩/小student在MWP的局部可行性，不从教育场景排除学习机制。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L862)。

### [From Answers to Rationales: Self-Aligning Multimodal Reasoning with Answer-Oriented Chain-of-Thought](https://arxiv.org/html/2507.02984v1)

§3–5、§8.3 的正确/错误答案提示是训练期特权；局部得分不等部署自纠或过程忠实。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

[Ch31](../../../../books/part-04-training-system/31-rlhf.md#L227)已明确：可以给生成监督目标的一侧看特权条件，但交付策略以原问题为条件；有理由文字不替标签证据。本项正负理由的构造是该分责的实例，不另改书。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L939)。

### [Gated Recursive Fusion: A Stateful Approach to Scalable Multimodal Transformers](https://arxiv.org/html/2507.02985v1)

§3–6 的共享状态轮流接收入模态，节省配对数；次序消融不等，CMU-MOSI 不外推任意模态或延迟。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

原文实际比较三种模态，并有准确率反退；固定状态减少配对数，不证明实际复杂度、时延和足够的联合信息容量。[Ch23 的共享容量段](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享表示的收益来自可控的容量交换而不是越早融合越好)已保留共享与专用路径的取舍。该实现与局部对照仅报告，不作为通用顺序融合的选型依据。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L887)。

### [`For Argument's Sake, Show Me How to Harm Myself!': Jailbreaking LLMs in Suicide and Self-Harm Contexts](https://arxiv.org/html/2507.02990v1)

[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L122)已明确静态低风险率不能替代多轮回归，独立输出门控与终局效果另验。该受控反侧不增加防御方法，也不外推实际危害发生率。

§4–6 只支持部分系统在有限条件下的多轮拒绝不一致；不转录危害文本或操作。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L940)。

### [What to Do Next? Memorizing skills from Egocentric Instructional Video](https://arxiv.org/html/2507.02997v1)

[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L101)已有从历史取候选、交实际规划器执行的接口，[偏离事件触发段](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L110)另规定何时重规划。演示拓扑检索是模拟内的具体候选生产者，不替代真实可执行性。

§3–4 的演示记忆为高层动作选择提供候选，不把指定模拟行动字典和重规划当真实控制验证。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L888)。

### [Subversion via Focal Points: Investigating Collusion in LLM Monitoring](https://arxiv.org/html/2507.03010v1)

[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L300)已有独立旁证与外部权限门，职责隔离不能证明证据独立。原研究的受控现象不直接验证开放场景监控方案；不复述规避策略，不改书。

§2–4 的对照说明共同优化的执行者和监督者不能作为独立证据，不复述规避手段。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L943)。

### [Beyond Overcorrection: Evaluating Diversity in T2I Models with DIVBENCH](https://arxiv.org/html/2507.03015v1)

§2–4 的 60 个 prompt 区分欠多样化与覆盖已明示属性；不能用一个公平性数字代表两套分母。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L254)已有无依据推断与否定明确证据的分层评价，及条件分母何时失去可比性。图像任务的题量与比例留在报告，不把特定平台的数值变成通用基线。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L871)。

### [Cautious Next Token Prediction](https://arxiv.org/html/2507.03038v1)

§3–4 的熵触发与 PPL 筛选不等事实核验；GSM8K 多分支有反退，TruthfulQA 异常消融值不采为因果。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

[Ch20](../../../../books/part-02-model/20-sampling.md#L527)已有保存高熵位置的前缀再分叉，以及共享前缀会保留相关错误；[同章候选排序段](../../../../books/part-02-model/20-sampling.md#L509)分开 PPL、独立验答和完整预算。标点切段是受限实现，无需另写机制。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L944)。

### [Dynamic Long Short-Term Memory Based Memory Storage For Long Horizon LLM Interaction](https://arxiv.org/html/2507.03042v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：preference分类器可靠而LSTM软prompt memory弱的局部prototype反侧。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L945)。

### [Improving LLM Reasoning for Vulnerability Detection via Group Relative Policy Optimization](https://arxiv.org/html/2507.03051v1)

[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L242)已有按任务和人群拆分验收的要求。受控标注下的分类效果与真正误报、漏报或发布安全不是同一量；不固化训练配置、不生成可用的攻击验证步骤。

§3–6 的检测对照说明加理由的收益方向随模型和任务而异；分类 F1 不等安全证明或生产误报校准。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L946)。

### [From 2:4 to 8:16 sparsity patterns in LLMs for Outliers and Weights with Variance Correction](https://arxiv.org/html/2507.03052v1)

[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1059)已有块大小、可保留权重的自由度与索引的绑定，[同章](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1082)也分开元数据、量化以及 kernel 资格。原文 §1 的 `C(16,8)=12,870` 对比 `6^4=1,296` 是掩码组合数，不是实际编解码速度；存储示例没有推理实验，不替换现有选型边界。

§3–5 较大分组增加 mask 选择，但索引和异常值量化均计费；PPL 不证明无损或硬件加速。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L947)。

### [ARF-RLHF: Adaptive Reward-Following for RLHF through Emotion-Driven Self-Supervision and Trace-Biased Dynamic Optimization](https://arxiv.org/html/2507.03069v1)

[Ch31](../../../../books/part-04-training-system/31-rlhf.md#L590)已分代理判据、标签人口和真实反馈。§3.2.2、§4.4、§4.7 的重评分和经验回放是模型化偏好变化下的比较；保留重新打分及限制，不把情绪分类分数当真实偏好，或把后附目标类比当等价性证明。

§3–5 的连续评分来自代理，70.05–76.00% 是情绪/满意数据分类结果，不是真人偏好覆盖。 作者已核精确 v1 必要层，未见当前撤回或具名纠错，后出版本不填入当窗证据。详见[原件定位、对照与代价](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L860)。

### [RLVER: Reinforcement Learning with Verifiable Emotion Rewards for Empathetic Agents](https://arxiv.org/html/2507.03112v1)

采用范围限于本条贡献；现有正文已具体区分模拟用户的评分/反应和真实用户状态分责，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L538)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L959)。

### [BLaST: High Performance Inference and Pretraining using BLock Sparse Transformers](https://arxiv.org/html/2507.03117v1)

精确 v1 的证据位置：§3.2～3.3/4/5.1～5.4/T1～5。 exact-v1 §3.2～3.3/4/5.1～5.4/T1～5，2+2+2=6；仅native BCSC支持→动态X tile读取/MLP消费gap局部深入，训练mask owner仍Ch28。保GH200/BF16局部倍率、dense训练副本与mask开销、PPL/GLUE反退/完整费用，不采95%无损/通用成本节约或SLO；未核实现/复现，PRE/SAVE/自读/POST以后到本日事实为准。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3929)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L485)。

### [How Overconfidence in Initial Choices and Underconfidence Under Criticism Modulate Change of Mind in Large Language Models](https://arxiv.org/html/2507.03120v1)

采用范围限于本条贡献；现有正文已具体区分自报信心与答案生成的测量解耦，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L539)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L960)。

### [Towards a Psychoanalytic Perspective on VLM Behaviour: A First-step Interpretation with Intriguing Observations](https://arxiv.org/pdf/2507.03123v1)

采用范围限于本条贡献；现有正文已具体区分平衡题项、强制答案和任务 frame 改变行为读出，不是相同实现。 实际§3.1～3.5/§4/§6与ReS必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L811)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L426)。

### [ReliableMath: Benchmark of Reliable Mathematical Reasoning on Large Language Models](https://arxiv.org/html/2507.03133v1)

采用范围限于本条贡献；现有正文已具体区分缺陷题的识别、拒答及正常题误拒分开，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L540)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L961)。

### [HGCA: Hybrid GPU-CPU Attention for Long Context LLM Inference](https://arxiv.org/html/2507.03153v1)

采用范围限于本条贡献；现有正文已具体区分CPU 完整历史、GPU 近期 KV、候选重排和读入集合的归一合并，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L486)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1102)。

### [Adversarial Manipulation of Reasoning Models using Internal Representations](https://arxiv.org/pdf/2507.03167v1)

特定控制条件与拒绝行为相关，不推出唯一机制或可部署防御。 核对范围：§3～6/T1复用。 已落实 TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md#L1333)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L541)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L185)。

### [Adopting a human developmental visual diet yields robust, shape-based AI vision](https://arxiv.org/pdf/2507.03168v1)

精确 v1 的证据位置：PDFpp1～16必要。 writer精确v1 PDFpp1～16必要，same sole R68标准/鲁棒域复用，仅加外定时钟→输入支持的owner差额。保blur/color/FFT power区别、48格搜索、两H100及epoch表述不齐、shape分母与accuracy代价、随机噪声不等自适应blackbox、PGD未披字段及全费；不采人类机制/认证防御，未核源码/复现。 已落实 TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L1731)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L891)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L597)。

### [How Much Content Do LLMs Generate That Induces Cognitive Bias in Users?](https://arxiv.org/html/2507.03194v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：生成摘要的framing/primacy与上下文一致性分开，有限输出偏移证据。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L542)。

### [DistZO2: High-Throughput and Memory-Efficient Zeroth-Order Fine-tuning LLMs with Distributed Parallel Computing](https://arxiv.org/html/2507.03211v1)

精确 v1 的证据位置：§3～7/Eq1～2/T1～3。 exact-v1 §3～7/Eq1～2/T1～3，2+2+2=6；仅同步正负差分配对→外层scalar-DP与参数搬运分责gap局部深入。保4H20/96GB、SST2/OPT、BS4/2048/100steps、1→4GPU而非同预算质量、RNG/更新身份与全费；不采§6.1时间式/任意bitwise等价/通用收敛或净训练成本。未核代码/运行复现。 已落实 TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#L2424)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L487)。

### [Symbiosis: Multi-Adapter Inference and Fine-Tuning](https://arxiv.org/html/2507.03220v1)

精确 v1 的证据位置：§3.2～3.8/§4/T2。 exact-v1 §3.2～3.8/§4/T2，2+2+2=6；仅冻结tokenwise linear的输入梯度→跨client破forward/backward锁步gap局部深入。保8A10080/随机input、单client反退/聚合产出分母、buffer/调用/等待及全费，不采通用Conv/非线性免留存、学习质量或噪声隐私保证；未核代码/运行。 已落实 TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#L2422)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L488)。

### [Efficient Knowledge Graph Construction and Retrieval from Unstructured Text for Large-Scale RAG Systems](https://arxiv.org/pdf/2507.03226v1)

精确 v1 的证据位置：PDF§3～5/T1～4首次必要与same sole R44复用。 本人§18 exact-v1PDF§3～5/T1～4首次必要与same sole R44复用，2+1+2=5，仅dependency图→noun/top5seed/有界1hop→hybrid reader差额深入。保550PDF/39k节点、chunk2048/200-v3000/500未齐、faithfulness72.76低77.18与800k×7s为估算/全费；不采关系真值/净墙钟/企业资格，未核代码复现。 已落实 AGENT-RAG [对应章节](../../../../books/part-07-agent/76-rag.md#L259)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L812)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L392)。

### [Dexterous Teleoperation of 20-DoF ByteDexter Hand via Human Motion Retargeting](https://arxiv.org/html/2507.03227v1)

精确 v1 的证据位置：§3.3～3.4/4.1～4.2/4.4/6复用。 R35 exact-v1§3.3～3.4/4.1～4.2/4.4/6复用，2+1+2=5，R108 actualowner仅15相对向量/权重平滑/耦合Jacobian目标consumer深入。保五pinch/单九物任务、分环Hz/遮挡hold/拇指与疲劳/全费；不采VLA自主policy/碰撞保证或同E2E频率，未核实现复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L2875)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L892)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L325)。

### [KinyaColBERT: A Lexically Grounded Retrieval Model for Low-Resource Retrieval-Augmented Generation](https://arxiv.org/html/2507.03241v1)

本人§18首次必要/same sole R44复用，2+1+2=5，只morph字段词内attention→跨词consumer差额深入，不重Methods。保topic互斥329test/196dev、367M/8×4090/21天及H200FT7小时、API未同域FT/维度非单调/全费；不采唯一形态因果/通用tokenizer优势，HWprecision/完整wall未披，未核实现复现。 已落实 MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md#L365)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L813)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L389)。

### [RefineX: Learning to Refine Pre-training Data at Scale from Expert-Guided Programs](https://arxiv.org/html/2507.03253v1)

精确 v1 的证据位置：§3.1～3.3/4.1～4.3/T1～4/A1必要。 opcode不授全局Levenshtein最优，删除不授语义保真；未核代码/复现，PRE/SAVE/自读/POST以后到实际记录为准。 已落实 TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L2178)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L490)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L91)。

### [CodeAgents: A Token-Efficient Framework for Codified Multi-Agent Reasoning in LLMs](https://arxiv.org/html/2507.03254v1)

采用范围限于本条贡献；现有正文已具体区分计划表示与实际执行、完整采样费用分责，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L543)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L963)。

### [MoDA: Multi-modal Diffusion Architecture for Talking Head Generation](https://arxiv.org/html/2507.03256v1)

采用范围限于本条贡献；现有正文已具体区分低维运动表示的生成与 renderer 各自评价，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L544)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L964)。

### [LACONIC: A 3D Layout Adapter for Controllable Image Creation](https://arxiv.org/html/2507.03257v1)

writer§3/4/T1/A1～5/C必要及same soleR68复用，限camera-relative全场box→scene独立CA的owner差额深入。保50对象/可见优先、SOC可见crop权限、HyperSim326-v323/custom72k-v76k、冻结SD1.5与SceneCraft SD2.1/预算不同、文字质量反退/固定intrinsics/全费；不采隐藏几何/任意camera保证，未核代码或复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L3037)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L893)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L591)。

### [Investigating Redundancy in Multimodal Large Language Models with Multiple Vision Encoders](https://arxiv.org/html/2507.03262v1)

采用范围限于本条贡献；现有正文已具体区分多 encoder 分支的互补不能由通路数量或单一联合结果保证，不是相同实现。 实际Ch23:320～334完整多语音encoder两段及直接邻接，承载多producer费用/融合坐标、多路可退与不能唯一归监督互补；不假称视觉CUR/IG算法或实现已在书内，不从主题相同推NoChange。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L491)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L221)。

### [Securing Transformer-based AI Execution via Unified TEE and Crypto-protected Accelerators](https://arxiv.org/html/2507.03278v1)

有限域恢复与恶意服务器证明未闭合，不采用安全保证；需精确协议及对应证明。 实际§II、§V-A～C、VI/VII-A及B～D必要安全论证。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L545)；[争议和证据](../_sources/daily-20250709/RESEARCH_20261115.md#L965)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L186)。

### [Conformal Information Pursuit for Interactively Guiding Large Language Models](https://arxiv.org/html/2507.03279v1)

采用范围限于本条贡献；现有正文已具体区分结构化澄清的候选分区、近似后验与成本，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L546)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L966)。

### [NOVO: Unlearning-Compliant Vision Transformers](https://arxiv.org/html/2507.03281v1)

采用范围限于本条贡献；现有正文已具体区分撤掉一条访问路径不等于移除全部数据影响或重训等价，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L547)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L967)。

### [LTLCrit: A Temporal Logic-based LLM Critic for Safe and Efficient Embodied Agents](https://arxiv.org/html/2507.03293v1)

精确 v1 的证据位置：§2～5/T1～2/Thm1必要复用。 same sole R20 exact-v1§2～5/T1～2/Thm1必要复用，2+1+2=5安全域，R103 actualowner后仅expert hard/critic soft与全禁回hard消费者深入。保N=1多合法前件反例/失败4.5%/Mineflayer高层wrapper与全部费，不采法则N界/线性复杂度/真实安全完备；未核代码或复现。当前改名不回填新稿，PRE/SAVE/全差额自读/同sole实际POST以后到事实。 已落实 AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md#L399)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L549)。

### [MGAA: Multi-Granular Adaptive Allocation fof Low-Rank Compression of LLMs](https://arxiv.org/html/2507.03294v1)

采用范围限于本条贡献；现有正文已具体区分异构低秩预算、激活拟合和实际 kernel 费用，不是相同实现。 实际（HTML）(https://arxiv.org/html/2507.03294v1) §III-A～D/式8～20/Alg1、IV-A～B/TII及IV-D/TIV～IX必要对照。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L550)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L969)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L239)。

### [Dyn-O: Building Structured World Models with Object-Centric Representations](https://arxiv.org/html/2507.03298v1)

对象 slots、静动态状态、动作条件和下游 rollout 分责；不等同原 SSM/编码实现。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1123)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L846)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L482)。

### [Leveraging Out-of-Distribution Unlabeled Images: Semi-Supervised Semantic Segmentation with an Open-Vocabulary Model](https://arxiv.org/html/2507.03302v1)

精确 v1 的证据位置：§3～6/T5～12必要与same soleR68复用。 writer exact-v1§3～6/T5～12必要与same soleR68复用，仅独立OOD teacher/扩类→闭target标签consumer gap深入。保171/162类、IDτ.95/OOD0、COCO strict-v-GT过滤/webtarget搜索权限、自teacher加OOD反退、353Mteacher对40Mstudent/80ep与全费；Eq10不补唯一recipe，不采开放集真值/无附加监督，未核代码复现。 已落实 TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L957)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L894)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L593)。

### [Bridging Domain Generalization to Multimodal Domain Generalization via Unified Representations](https://arxiv.org/html/2507.03304v1)

局部固定模态域泛化结果不能支持因果解耦或跨域融合通则。 实际§3.1～3.3/4.1～4.3/T1～6与补充§6必要配置。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L551)；[审阅与未采用理由](../_sources/daily-20250709/RESEARCH_20261115.md#L970)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L249)。

### [Analysis and Optimized CXL-Attached Memory Allocation for Long-Context LLM Fine-Tuning](https://arxiv.org/html/2507.03305v1)

精确 v1 的证据位置：III～V/表II/图7～10。 exact-v1 III～V/表II/图7～10，2+2+2=6，仅host内部工作集分层/AIC链路争用gap局部深入。H10080GB PCIe×2/Xeon6780E、单512GB与双256GB不同AIC；单GPU7B97～99%、单GPU12B88～96%、双GPU86～99%，均为单AIC相对DRAM的各负载范围，不采统一零损失或单独卡数因果。未核实现/训练质量复现，PRE/SAVE/自读/POST以本日实际记录为准。 已落实 TRAIN-ZERO [对应章节](../../../../books/part-04-training-system/39-zero.md#L438)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L492)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L92)。

### [Hummingbird: A Smaller and Faster Large Language Model Accelerator on Embedded FPGA](https://arxiv.org/html/2507.03308v1)

精确 v1 的证据位置：II～V/T V复用。 same sole R25 exact-v1II～V/T V复用，2+2+2=6，R103实际owner后仅分段DSP GEMV/AXPY/AXI列布局与token embedding读取差额深入。保INT24/FP16、Llama3-8B GPTQW4/KV8、KV260/ZCU104、4K上限/32:32短context、量化qualityND/Vivado估计非板测/全费，不授同模型普胜或自动编译；未核代码/复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L912)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L552)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L241)。

### [Read Quietly, Think Aloud: Decoupling Comprehension and Reasoning in LLMs](https://arxiv.org/html/2507.03327v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：reading space/辅助reader与生成分离，新增内部计算路径须核。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L553)。

### [Task-Specific Generative Dataset Distillation with Difficulty-Guided Sampling](https://arxiv.org/html/2507.03331v1)

精确 v1 的证据位置：§2～4/T1～4与same soleR68复用。 writer exact-v1§2～4/T1～4与same soleR68复用，仅固定教师difficulty histogram→合成池配额consumer gap深入。保三10class/5×生成池/ResNet50代理、IPC10Scale37.4低Slope37.8而非Hill、4×池更优/6×反退、三run和全DiT制备/评分/搜索费；Eq2不当recipe、IB不当已证MI最优，未核源码复现。 已落实 TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L433)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L895)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L595)。

### [Disambiguation-Centric Finetuning Makes Enterprise Tool-Calling LLMs More Realistic and Less Risky](https://arxiv.org/pdf/2507.03336v1)

采用范围限于本条贡献；现有正文已具体区分缺参的价值化澄清、模拟用户和真实外部效果不同，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L493)。

### [Degrees of Freedom for Linear Attention: Distilling Softmax Attention with Optimal Feature Efficiency](https://arxiv.org/html/2507.03340v1)

精确 v1 的证据位置：§3.1～3.3/Alg1/4.2/T3～6/Limit。 exact-v1 §3.1～3.3/Alg1/4.2/T3～6/Limit，2+1+2=5，仅经验DoF→逐层宽度consumer gap局部深入。保最优q与iid/矩资格、实践有限Gram/max-head/省log/learned features不继承最优，T3与Pythia均值反退/计时非SLO及全费；未核代码/复现，PRE/SAVE/自读/POST按实际。 已落实 MODEL-LONG-CONTEXT [对应章节](../../../../books/part-02-model/22-long-context.md#L1729)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L494)。

### [Effects of structure on reasoning in instance-level Self-Discover](https://arxiv.org/html/2507.03347v1)

采用范围限于本条贡献；现有正文已具体区分计划表达形式须与执行消费者及验收配对，不是相同实现。 实际§3～5/T1、§7、A/B必要协议及MATH样本说明。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L554)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L972)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L251)。

### [WETBench: A Benchmark for Detecting Task-Specific Machine-Generated Text on Wikipedia](https://arxiv.org/html/2507.03373v1)

轻编辑后成为人机混合来源，语言/长度和阈值不能沿用纯生成二分类。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1125)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L864)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L527)。

### [Masked Temporal Interpolation Diffusion for Procedure Planning in Instructional Videos](https://arxiv.org/html/2507.03393v1)

精确 v1 的证据位置：§3.1～3.3/4.1～4.3/T1～5/A2～5复用。 R26 exact-v1§3.1～3.3/4.1～4.3/T1～5/A2～5复用，2+1+2=5，R105 actualowner只始末clip→task/插值→初始化mask→离线procedure proposal深入。保各3秒/3～6horizon、每轮mask SR3.38对40.45、COIN/长horizon反退、1500×10及全费；不采闭环/真实transition/完整印式recipe，未核实现复现。 已落实 AGENT-PLANNING [对应章节](../../../../books/part-07-agent/79-planning.md#L355)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L555)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L253)。

### [SMCLM: Semantically Meaningful Causal Language Modeling for Autoregressive Paraphrase Generation](https://arxiv.org/pdf/2507.03415v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：语义表示条件的AR paraphrase与评价指标可靠性。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L556)。

### [Unlearning the Noisy Correspondence Makes CLIP More Robust](https://arxiv.org/html/2507.03434v1)

精确 v1 的证据位置：§3～6/Eq1～11/T3～5必要及same soleR76复用。 writer exact-v1§3～6/Eq1～11/T3～5必要及same soleR76复用，仅confidence提名/冻结负prompt/row负槽softtarget→适配consumer gap深入。保batchP%非噪声oracle、CC3M/12M/YFCC15M/CLIPB16B32、负prompt2ep+适配8/B2048/16V100与旧任务反退/全费；Eq5方向不补recipe，不采严格unlearning/等价重训，未核代码复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2880)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L896)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L669)。

### [Helping CLIP See Both the Forest and the Trees: A Decomposition and Description Approach](https://arxiv.org/pdf/2507.03458v1)

精确 v1 的证据位置：§3～5/T1～5/A1必要。 writer exact-v1§3～5/T1～5/A1必要，仅推理crop-descriptor共同OT分数consumer gap。保9×9/10～75%裁块、RN50/ViTB16、409024/三seed均、EuroSAT/DTD反退、EMD单项.14pp、LLM版ND及全部编码/描述/OT/缓存费；不采真实部件grounding/局部信息不存在，未核代码复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2907)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L898)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L671)。

### [BMMR: A Large-Scale Bilingual Multimodal Multi-Discipline Reasoning Dataset](https://arxiv.org/html/2507.03483v1)

学科偏差的条件测量可作报告；参考答案及过程打分不是独立的逐步真值。 实际§3～5.4/T2～3、E/F必要评价边界。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L557)；[审阅与未采用理由](../_sources/daily-20250709/RESEARCH_20261115.md#L974)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L257)。

### [A Flexible Instruction Set Architecture for Efficient GEMMs](https://arxiv.org/html/2507.03522v1)

精确 v1 的证据位置：III～VI/TII～IX/VIII必要。 writer exact-v1 III～VI/TII～IX/VIII必要，仅requested/granted tile与vectorRF共享的execution gap。保32bitFP/conv与18TransformerGEMM、2GHz/512FLOPcycle/不同RF资源、trace校准median5%非新芯实测、1.20/1.22模型占比估算及McPAT/PCACTI能耗估算/全部fee；不采硬件无改动或kernelGM等服务SLO，未核源码/实芯复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L344)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L899)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L673)。

### [Decoupled Relative Learning Rate Schedules](https://arxiv.org/html/2507.03526v1)

采用范围限于本条贡献；现有正文已具体区分全局学习率与按组件相对倍率可分开，规模迁移仍需重验，不是相同实现。 实际§2/2.1/3.1～3.3/T1～5/4.1～4.3必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L815)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L390)。

### [Generating Synthetic Relational Tabular Data via Structural Causal Models](https://arxiv.org/html/2507.03528v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：跨表因果合成的tabular foundation model前训练分支。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L558)。

### [Learning to Translate Ambiguous Terminology by Preference Optimization on Post-Edits](https://arxiv.org/html/2507.03580v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：term-specific/seq偏好组合只取已核人改术语的局部训练选择，不把通用DPO当新增。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L816)。

### [Multi-Hop Reasoning for Question Answering with Hyperbolic Representations](https://arxiv.org/html/2507.03612v1)

精确 v1 的证据位置：§3～6.3/T1～7/§8必要复用。 same sole R27 exact-v1§3～6.3/T1～7/§8必要复用，2+1+2=5，R103实际owner确认后仅exp-map/Poincare/log-map与soft-hop consumer差额深入。保冻结T5Large770M/2hop闭卷、1500×5曲率估计、dev-v-test/MetaQA反退与全费，不采通用几何优越/无开销或RAG事实支持；未核代码/复现。 已落实 MODEL-EMBEDDING [对应章节](../../../../books/part-02-model/12-embedding.md#L514)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L560)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L259)。

### [EMERGE: A Benchmark for Updating Knowledge Graphs with Emerging Textual Knowledge](https://arxiv.org/html/2507.03617v1)

状态依赖的新增和废弃、事实有效期与录入快照分开。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1126)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L865)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L529)。

### [Is It Time To Treat Prompts As Code? A Multi-Use Case Study For Prompt Optimization Using DSPy](https://arxiv.org/html/2507.03620v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：指令/例选择共同优化的五case局部效果，低价模型未因优化恢复相同质量，不构造普遍迁移机制。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L817)。

### [SecureT2I: No More Unauthorized Manipulation on AI Generated Images from Prompts](https://arxiv.org/html/2507.03636v1)

模型训练的拒绝行为不能取代外部授权与产物验收。 已落实 PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L1738)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L900)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L693)。

### [Disentangling the Roles of Representation and Selection in Data Pruning](https://arxiv.org/pdf/2507.03648v1)

表示、选择成员和混合配额分责；替换表示可改变同一 selector 的支持。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L428)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L818)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L428)。

### [Dynamic Multimodal Prototype Learning in Vision-Language Models](https://arxiv.org/html/2507.03657v1)

精确 v1 的证据位置：§3.1～3.3/Alg1/4.1～4.3/T1～4复用。 same sole R27 exact-v1§3.1～3.3/Alg1/4.1～4.3/T1～4复用，2+1+2=5，仅多visualparticles/text分布→class OT→高置信topS回写时钟差额深入。保M=N50/S25/tau.8/RTX3090、predict后update/污染/EuroSAT与Pets反退/21-v13-v17分钟及全费；不采语义truth/无限stream或净速，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L3222)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L561)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L261)。

### [Specification-Guided Repair of Arithmetic Errors in Dafny Programs using LLMs](https://arxiv.org/html/2507.03659v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：spec/Hoare故障定位外接LLM修复，正确spec为必要权限。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L562)。

### [Re-Emergent Misalignment: How Narrow Fine-Tuning Erodes Safety Alignment in LLMs](https://arxiv.org/pdf/2507.03662v1)

仅支持受限行为回归，未建立拒绝行为的唯一机制。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L563)；[审阅与未采用理由](../_sources/daily-20250709/RESEARCH_20261115.md#L977)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L265)。

### [TRACE: Training and Inference-Time Interpretability Analysis for Language Models](https://arxiv.org/html/2507.03668v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：训练中结构诊断接口超出scalar loss，toolkit局部工程增量。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L564)。

### [Recon, Answer, Verify: Agents in Search of Truth](https://arxiv.org/html/2507.03671v1)

泄漏控制对特定分类集有实测影响；不把特定数据源构成固化为评价规律。 实际§4～8/T1/T3～5、A验证prompt选择、B3清理规则及D/E直接限制。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L565)；[审阅与未采用理由](../_sources/daily-20250709/RESEARCH_20261115.md#L978)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L267)。

### [TACOS: Open Tagging and Comparative Scoring for Instruction Fine-Tuning Data Selection](https://arxiv.org/html/2507.03673v1)

精确 v1 的证据位置：III～V/TI～IV必要复用。 本人§28/soleR61 exact-v1III～V/TI～IV必要复用，2+1+2=5，仅开放tag/人工merge/cluster→组内pair参照→SFT consumer差额深入。保原3ep-v1k15ep/refine共变/低频遗漏、winrate定义可>1非167%概率、反退/全费；不采global quality或普适selector最优，未核代码复现。 已落实 TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L736)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L872)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L531)。

### [Towards Machine Theory of Mind with Large Language Model-Augmented Inverse Planning](https://arxiv.org/html/2507.03682v1)

精确 v1 的证据位置：§3/4.1～4.5/5/A1必要复用。 same sole R29 exact-v1§3/4.1～4.5/5/A1必要复用，2+1+2=5，R103实际owner确认后仅H/prior/逐H动作likelihood producer与外部观测更新consumer差额深入。保动作归一非校准/假设漏项/A1条件未闭/GoalFalse46.6低68与76.7/全调用费；不采真实心理/身份授权，未核代码或复现。 已落实 AGENT-MULTI-AGENT [对应章节](../../../../books/part-07-agent/82-multi-agent.md#L1134)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L566)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L273)。

### [On the rankability of visual embeddings](https://arxiv.org/html/2507.03683v1)

语义可读性与实际检索消费者分责，独立复核原表示、质量和费用。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L485)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L851)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L485)。

### [Controlling Thinking Speed in Reasoning Models](https://arxiv.org/pdf/2507.03704v1)

精确 v1 的证据位置：§3.1～3.3/4/T2/7/A1～3/B1必要复用。 R29 exact-v1§3.1～3.3/4/T2/7/A1～3/B1必要复用，2+1+2=5，R104 actualowner仅early/final JSD→next-token alpha时钟深入。保6k/4k PCA/AMC选bucket、8response平均Pass1非Pass8、QwQ持平/constant退与全费；不采当前token补算/JSD真实难度/零额外算量，未核源码复现。 已落实 MODEL-SAMPLING [对应章节](../../../../books/part-02-model/20-sampling.md#L390)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L567)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L275)。

### [MemOS: A Memory OS for AI System](https://arxiv.org/html/2507.03724v1)

采用范围限于本条贡献；现有正文已具体区分有来源、版本的逻辑身份不等于物理驻留或事务保证，不是相同实现。 实读§3～5的MemCube、provenance/version、三型memory与状态/调度、§6.1～6.3/T3～5。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L568)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L159)。

### [Agent-Based Detection and Resolution of Incompleteness and Ambiguity in Interactions with Large Language Models](https://arxiv.org/html/2507.03726v1)

与 [2503.17936v1](https://arxiv.org/html/2503.17936v1) 的早核心有文字重合。旧 §II–III 已建模歧义/不完整与多轮交互；July v1 §3–4 新增前置 Classify/Resolve 转接器的实际接口、ReAct 应用和有充分上下文的 SQuAD 反侧。4 分只据局部转接器新分工，不重新收录旧判定规则，也不把事后度量视为可直接部署的判断器。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L569)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L128)。

### [Less is More: Empowering GUI Agent with Context-Aware Simplification](https://arxiv.org/html/2507.03730v1)

精确 v1 的证据位置：§4.1～4.2/5.1～5.4/T3～5/A/B复用。 R31 exact-v1§4.1～4.2/5.1～5.4/T3～5/A/B复用，2+1+2=5，R105 actualowner仅k层后历史视觉drop/full-compressed动作consumer训练深入。保负KL争议、Qwen2VL2B/LoRA8/BF16、history配置不同、crossdomain43.3低44.6与双支全费；不采语义充分/原式完整recipe，未核代码复现。 已落实 AGENT-CONTEXT [对应章节](../../../../books/part-07-agent/75-context.md#L401)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L570)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L289)。

### [Flow-Anchored Consistency Models](https://arxiv.org/html/2507.03738v1)

瞬时场与平均速度不同，边界锚不证明稳定。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L430)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L819)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L430)。

### [StreamDiT: Real-Time Streaming Text-to-Video Generation](https://arxiv.org/html/2507.03745v1)

采用范围限于本条贡献；现有正文已具体区分分区流式生成的时间可见性、历史支持与生成预算，不是相同实现。 实际§3～4/5.1～5.4/T1～3及§11必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L901)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L391)。

### [Implicit Regularisation in Diffusion Models: An Algorithm-Dependent Generalisation Analysis](https://arxiv.org/html/2507.03756v1)

精确 v1 的证据位置：§2.2～6.2/定义2/定理3与假设4/5/9/10/12/13、命题6/7/11/14必要复用。 R31 exact-v1§2.2～6.2/定义2/定理3与假设4/5/9/10/12/13、命题6/7/11/14必要复用，2+1+3=6，R105 actualowner仅换一iid样本coupled-score稳定性-v-采样截点/离散误差对象深入。无具体数值rate/AdamW/FID/隐私保证，理论HW/SLO不适用；不全proof附件/复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L891)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L571)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L291)。

### [FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed](https://arxiv.org/html/2507.03779v1)

精确 v1 的证据位置：§3/4.1～4.5/4.8/T1～4/7/5复用。 R31 exact-v1§3/4.1～4.5/4.8/T1～4/7/5复用，2+1+2=5，R104实际owner仅低res→reset→全res+noise阶段交接深入。保75/25%、global224→112/local96→48、200-v250ep、clean77.8→76.2/corr56.5→56.7、最终33.5GB与全费，不授频率唯一因果/净无损；未核实现复现，PRE/SAVE/全自读/同sole实际POST后到。 已落实 TRAIN-PRETRAINING [对应章节](../../../../books/part-04-training-system/28-pretraining.md#L587)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L572)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L293)。

### [Zero Memory Overhead Approach for Protecting Vision Transformer Parameters](https://arxiv.org/pdf/2507.03816v1)

错误检测的适用故障模型及未检测残差需要验证；不把局部校验当硬件可信。 核对范围：PDFII-B/III/IV-A～E/T1～2复用。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2383)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L573)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L297)。

### [Economic Evaluation of LLMs](https://arxiv.org/html/2507.03834v1)

精确 v1 的证据位置：§3.1～3.5/4.1～4.4/7复用。 R32 exact-v1§3.1～3.5/4.1～4.4/7复用，2+1+2=5，R105 actualowner仅同效用single/cascade及fallback双错误人口深入。保式26cov、250/250阈值持出、美元.01-v.20/latency10-v100和Thm2方向冲突/全费，不采历史报价为当前/硬安全可货币化或全Pareto；未核代码复现。 已落实 PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L364)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L574)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L299)。

### [Interpretable Diffusion Models with B-cos Networks](https://arxiv.org/html/2507.03846v1)

精确 v1 的证据位置：§3.1～3.4/4.1～4.2/T1/C/D/E1复用。 R32 exact-v1§3.1～3.4/4.1～4.2/T1/C/D/E1复用，2+1+2=5，R105 actualowner仅新训动态线性summary/token读口-v-重构费用深入。保directCLIP/noVAE/六channel/64²、4090/B3/1Mstep、x0-v-eps/未归padding约45%与全费；不采原SD插件/全部tokenfaithfulness或通用解释因果，未核实现复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L675)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L575)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L301)。

### [KEA Explain: Explanations of Hallucinations using Graph Kernel Analysis](https://arxiv.org/html/2507.03847v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：图kernel比较外部reference与生成图，contrastive解释接口。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L576)。

### [OrthoRank: Token Selection via Sink Token Orthogonality for Efficient LLM inference](https://arxiv.org/html/2507.03865v1)

精确 v1 的证据位置：§3～4.7/T1～6复用。 R33 exact-v1§3～4.7/T1～6复用，2+1+2=5，R108 actualowner仅内积selector/prefill校准-v-decode阈值/旁路保KV深入。保A6000/B32/prompt2048/50次、20%约1.18倍/LongBench与TruthfulQA反退/全费；不采真实梯度速度/语义充分或无损，未核实现复现。 已落实 MODEL-TRANSFORMER-LAYER [对应章节](../../../../books/part-02-model/17-transformer-layer.md#L772)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L577)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L305)。

### [Risk-sensitive Actor-Critic with Static Spectral Risk Measures for Online and Offline Reinforcement Learning](https://arxiv.org/html/2507.03900v1)

保留静态与逐步风险目标的区分；一般收敛主张需限定状态动作和最优化条件，修复现有反例后重开。 实际§3.2～4.2一般目标/Thm4.2～4.4资格与§5.4/T5～6、A1～4必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L820)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L432)。

### [EchoMimicV3: 1.3B Parameters are All You Need for Unified Multi-Modal and Multi-Task Human Animation](https://arxiv.org/html/2507.03905v1)

同 query 独立读多模态并按路径合并；未披露 DPO 接口仍不填补。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1122)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L844)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L481)。

### [Dynamic Injection of Entity Knowledge into Dense Retrievers](https://arxiv.org/html/2507.03922v1)

精确 v1 的证据位置：§2/3/T1～3/C必要。 exact-v1§2/3/T1～3/C必要，2+1+2=5，仅frozenencoder+mutableentitytable/linker→索引消费与刷新gap深入。保7.2M实体/含表5.6B与21Mpassage、8V100/40ep及bge12trial、12.6pp非相对和BM25/e5反侧；未有动态更新实测/完整wall，不采零更新代价/全局事实或通用净速，未核代码复现。 已落实 AGENT-RAG [对应章节](../../../../books/part-07-agent/76-rag.md#L2697)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L821)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L408)。

### [CortexDebate: Debating Sparsely and Equally for Multi-Agent Debate](https://arxiv.org/html/2507.03928v1)

精确 v1 的证据位置：§3～5/T1～4/D2～3/H复用。 R33 exact-v1§3～5/T1～4/D2～3/H复用，2+1+2=5，R108 actualowner仅历史confidence/disagreement/participation→下一轮边支持深入。保P0=0首轮除零guard未闭/三次variance非CI/同八集选阈与全embedding费，不采完整边权执行式/共识truth或普遍省费，未核实现复现。 已落实 AGENT-MULTI-AGENT [对应章节](../../../../books/part-07-agent/82-multi-agent.md#L589)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L578)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L307)。

### [Evaluating Adversarial Protections for Diffusion Personalization: A Comprehensive Study](https://arxiv.org/html/2507.03953v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：八种扰动保护在budget/portrait-art条件下可比边界。不采用为长期知识，也不将摘要视为已审实验。 实际补exact-v1§3～4.3/T1～2/结论必要域：50组各8图/需预训额外4、512²、四4090/八既有方法、步长1/255其余各原默认并非等总优化预算。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L579)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L373)。

### [A Comparative Study of Specialized LLMs as Dense Retrievers](https://arxiv.org/html/2507.03958v1)

只保留同家族适配后的局部检索反例，不外推到全部领域训练。 实际§3～5/T1～3/结论，5分反证域充分。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L580)；[审阅与未采用理由](../_sources/daily-20250709/RESEARCH_20261115.md#L1018)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L309)。

### [Real-TabPFN: Improving Tabular Foundation Models via Continued Pre-training With Real-World Data](https://arxiv.org/html/2507.03971v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：小真实精选集continued pretrain对照宽噪声corpus。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L581)。

### [Seamlessly Integrating Tree-Based Positional Embeddings into Transformer Models for Source Code Representation](https://arxiv.org/html/2507.04003v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：AST depth/sibling位置替序列位置的code表示条件。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L582)。

### [LLMThinkBench: Towards Basic Math Reasoning and Overthinking in Large Language Models](https://arxiv.org/html/2507.04023v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：accuracy/verbosity harmonic代理的局部评价工程。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L583)。

### [Lyria: A General LLM-Driven Genetic Algorithm Framework for Problem Solving](https://arxiv.org/pdf/2507.04034v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：LLM遗传搜索七组件与组件消融，局部流程分支。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L584)。

### [Ready Jurist One: Benchmarking Language Agents for Legal Intelligence in Dynamic Environments](https://arxiv.org/html/2507.04037v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：动态程序执行/合规与静态知识分开，域限法律任务。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L585)。

### [Generalized Locomotion in Out-of-distribution Conditions with Robust Transformer](https://arxiv.org/html/2507.04039v1)

精确 v1 的证据位置：III-A～C/IV-A～D/TI～III复用。 R37 exact-v1III-A～C/IV-A～D/TI～III复用，2+1+2=5，R108 actualowner仅limb十步/bodytoken/previousaction PE与rollout-update同mask深入。保feature.1/PE.75、4096agents/400Msteps/3090、HLT12.56低14.60/三个10秒真机与全费；不采任意故障保证/完全无身份，未核代码复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1168)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L586)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L335)。

### [Move to Understand a 3D Scene: Bridging Visual Grounding and Exploration for Efficient and Versatile Embodied Navigation](https://arxiv.org/html/2507.04047v1)

writer§38/soleR79必要及querymatching/fusion反侧复用，仅object/frontier同consumer gap深入。保50/10/10ep、4A100/164GPUh、360episode/90task、SPL12.1反退、SG3D8%与Jetson定性/3090Ti局部测时分责及全费。未核代码/实机复现，完整PRE/SAVE/自读/POST依事实。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L101)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L902)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L695)。

### [Breaking Imitation Bottlenecks: Reinforced Diffusion Powers Diverse Trajectory Generation](https://arxiv.org/html/2507.04049v1)

精确 v1 的证据位置：IV/III-B/V-A～F/TI～III/VIII～XII复用。 R37 exact-v1IV/III-B/V-A～F/TI～III/VIII～XII复用，2+1+2=5，R108 actualowner仅训练多reference/Hungarian→部署anchor/prior模式支持深入。保Eq17公共项抵消/Eq18方向与非光滑未闭、八4090/六mode、SR21.56仍低/L2.87→1.05及三协议全费；不采完整GRPO/安全或GT线上，未核实现复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L896)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L587)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L337)。

### [Attributing Data for Sharpness-Aware Minimization](https://arxiv.org/html/2507.04059v1)

中心 stationarity 不能由扰动点原损失梯度为零推出；只报告局部经验，不采一般留一法等价。 实际完整题摘/§3/4.1～4.3/5.1～5.3/T1～3与A1 Eq8～11中心域。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L903)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L697)。

### [Accurate and Efficient World Modeling with Masked Latent Transformers](https://arxiv.org/html/2507.04075v1)

精确 v1 的证据位置：§3.1～3.2/4/T2～4与A5必要。 2+1+2=5，仅spatiallatent/temporalcondition/帧内masked refinement与actor消费差额深入。保Crafter10M/五seed/3090、27训练FPS低DreamerM38、3→8step score反退、all22为256episode至少一次，非每次/实物安全；未核全Atari附件/代码/复现。 已落实 MULTIMODAL-WORLD-MODELS [对应章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L2599)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L588)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L339)。

### [How to Train Your LLM Web Agent: A Statistical Diagnosis](https://arxiv.org/html/2507.04103v1)

精确 v1 的证据位置：§2～6/Alg1/E/F复用。 R38 exact-v1§2～6/Alg1/E/F复用，2+1+2=5，R108 actualowner仅run-bootstrap/HP逆频组权/阶段效应统计consumer深入。保1370非1000独训、top2of10/6-v11EFLOPs有限路线、errorlog反转/1e-16-v1e-6/admin持久污染与全费；不采全局winner/普适RL效率，未核代码复现。 已落实 PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L555)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L589)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L343)。

### [Enhancing Robustness of LLM-Driven Multi-Agent Systems through Randomized Smoothing](https://arxiv.org/html/2507.04105v1)

平滑不保证网络收缩或可信共识；需在明确图、聚合器和收缩条件下补证明。 实读§2/3.1～3.3含Thm1证明/Prop1～2及4.1～4.5。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L590)；[争议和证据](../_sources/daily-20250709/RESEARCH_20261115.md#L1023)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L345)。

### [When Data-Free Knowledge Distillation Meets Non-Transferable Teacher: Escaping Out-of-Distribution Trap is All You Need](https://arxiv.org/pdf/2507.04119v1)

蒸馏与鲁棒性评价须明确对照、可见信息和代理目标；不由单一代理授普适保证。 已落实 PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L1749)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L904)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L709)。

### [Token Level Hallucination Detection via Variance in Language Models](https://arxiv.org/pdf/2507.04137v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：reference-free采样token variance作为hallucination代理的局部诊断，非真值。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L845)。

### [Unlocking Compositional Control: Self-Supervision for LVLM-Based Image Generation](https://arxiv.org/html/2507.04151v1)

只报告特定任务的选样结果；离散 caption 的学习更新和因果归属披露不足。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L721)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L905)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L721)。

### [LVLM-Composer's Explicit Planning for Image Generation](https://arxiv.org/html/2507.04152v1)

只报告特定生成、奖励预算和人评；无法核精确 RL 更新与独立归因。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L723)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L906)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L723)。

### [Voyaging into Unbounded Dynamic Scenes from a Single View](https://arxiv.org/html/2507.04183v1)

自产视频估计的几何是下一步的派生历史，必须验证合并和旧视角，不是真实新观测。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L839)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L907)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L727)。

### [An explicit formulation of the learned noise predictor $ε_θ({\bf x}_t, t)$ via the forward-process noise $ε_{t}$ in denoising diffusion probabilistic models (DDPMs)](https://arxiv.org/html/2507.04203v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：条件noise predictor/score恒等式证明的新推导。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L592)。

### [Mpemba Effect in Large-Language Model Training Dynamics: A Minimal Analysis of the Valley-River model](https://arxiv.org/html/2507.04206v1)

参数依赖与求导假设不一致；需重新定义路径变量并给出自洽的受影响推导。 实际§2～6及A/B必要定义、C完整导数、D1/D3时间资格，因具体公式矛盾深入该域。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L593)；[争议和证据](../_sources/daily-20250709/RESEARCH_20261115.md#L1024)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L347)。

### [Model Collapse Is Not a Bug but a Feature in Machine Unlearning for LLMs](https://arxiv.org/pdf/2507.04219v1)

采用范围限于本条贡献；现有正文已具体区分改变生成行为不同于删除数据影响，需 retain 和反事实检查，不是相同实现。 实际§4～7/Alg1、B1～2必要配置。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L594)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L355)。

### [Hijacking JARVIS: Benchmarking Mobile GUI Agents against Unprivileged Third Parties](https://arxiv.org/html/2507.04227v1)

采用范围限于本条贡献；现有正文已具体区分内容风险、目标绑定与外部执行权限分开，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L595)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L357)。

### [Scaling Context Requires Rethinking Attention](https://arxiv.org/html/2507.04239v1)

精确 v1 的证据位置：§2～6/Lemma4.1～4.2/B2/D/E必要。 仅多项式对称坐标/expand-MMA与硬件布局差额深入，采用B2式27～31非负整数重数，不照搬式26binary笔误。保偶次实现、A100B8H12局部、LongCrawl64/BF16/RWKV7与额外token混杂、64K非compute-optimal、参数+state非实测等latency/完整Attention可能反超及全费；未核代码/复现，PRE/SAVE/自读/POST以实际为准。 已落实 MODEL-LONG-CONTEXT [对应章节](../../../../books/part-02-model/22-long-context.md#L1727)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L596)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L160)。

### [Domain Generalizable Portrait Style Transfer](https://arxiv.org/html/2507.04243v1)

writer§40/soleR84必要复用，仅warpstyle/结构高频与初态频带不同consumer gap深入。保SD1.5/2×4090/B1/500k+300k、DDIM10+30与Gram.274反退、γ双干预/shape未闭和全费，不采语义独立/完整recipe，未核代码复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1569)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L908)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L731)。

### [Just Enough Shifts: Mitigating Over-Refusal in Aligned Language Models with Targeted Representation Fine-Tuning](https://arxiv.org/html/2507.04250v1)

避免为降低误拒而损害必要拒绝；评估按输入、能力与风险分层。 核对范围：§3～5/T1～4/A/C1～2复用。 已落实 TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md#L1340)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L597)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L359)。

### [Efficient Training of Deep Networks using Guided Spectral Data Selection: A Step Toward Learning What You Need](https://arxiv.org/html/2507.04269v1)

精确 v1 的证据位置：§3/Alg1/4.1～4.3/T1～5复用。 R40 exact-v1§3/Alg1/4.1～4.3/T1～5复用，2+1+2=5，仅Fiedler±排序身份/抽样与数量分责反证域深入。保逆loss-vabsphi、奇n两floor/sigmoid日程未齐、CIFAR同FLOPs80.42低80.98及全feature/谱费；不采普遍数据价值/精确完整selector，未核代码复现。 已落实 TRAIN-DATA [对应章节](../../../../books/part-04-training-system/27-data.md#L706)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L598)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L361)。

### [FIXME: Towards End-to-End Benchmarking of LLM-Aided Design Verification](https://arxiv.org/html/2507.04276v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：功能验证而非RTL生成评价的生命周期盲区。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L650)。

### [SeqTex: Generate Mesh Textures in Video Sequence](https://arxiv.org/html/2507.04285v1)

精确 v1 的证据位置：§3.1～3.4/4/T1～4/6.2/6.5。 exact-v1§3.1～3.4/4/T1～4/6.2/6.5，2+1+2=5，仅联合MV/UV不同读取支路、同序列不同表示/条件noise角色差额深入。保Wan1.3B/bf16/32A800/B128、512MV/1024UV/30步、120k+80k两stage与完整前处理费，400例proxy非真实材质/physics，12s对10s与geometry VAE失真；未核代码/图像素/复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5595)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L651)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L375)。

### [MPQ-DMv2: Flexible Residual Mixed Precision Quantization for Low-Bit Diffusion Models with Temporal Distillation](https://arxiv.org/html/2507.04290v1)

精确 v1 的证据位置：IV～V/TI～V/F复用。 R42 exact-v1IV～V/TI～V/F复用，2+2+2=6，仅混合residual模式/每时步FP relation队列→SVD QA-LoRA深入。保20k队列与模型训练预算、Eq23硬Q导数/因子凸反例、W2A4 FID32.55差FP11.28及ISprecision反退/全费；不采一般收敛或端侧净速，未核实现复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2440)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L652)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L377)。

### [AutoLayout: Closed-Loop Layout Synthesis via Slow-Fast Collaborative Reasoning](https://arxiv.org/html/2507.04293v1)

采用范围限于本条贡献；现有正文已具体区分规划器自造 validator 不是用户目标或独立真值，不是相同实现。 实际§3.1～3.4/4.1～4.4/T2～4与A2几何指标必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L653)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1104)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L379)。

### [QF: Quick Feedforward AI Model Training without Gradient Back Propagation](https://arxiv.org/pdf/2507.04300v1)

精确 v1 的证据位置：PDF§2.2～2.3/3/T1/4复用。 R45 exact-v1PDF§2.2～2.3/3/T1/4复用，2+1+2=5，仅instructionhidden target/无instruction输入→指定层最小范数更新差额深入。保Gram可逆/小范数放大、Qwen2.5-1.5BI/4090/两fact与有限旧题/无完整retention和全费；不采brain类比/无遗忘/普适学习，未核实现复现。 已落实 TRAIN-LORA [对应章节](../../../../books/part-04-training-system/30-lora.md#L471)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L654)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L398)。

### [Efficient Perplexity Bound and Ratio Matching in Discrete Diffusion Language Models](https://arxiv.org/html/2507.04341v1)

精确 v1 的证据位置：§3.1～3.4/4.1～4.3/T1～3/B2复用。 R45 exact-v1§3.1～3.4/4.1～4.3/T1～3/B2复用，2+2+2=6，仅cleanposterior/conditionalratio→CTMC rate/roulette可修token接口深入，不采未核全proof/J2精确PPL。保terminal近似/clip重标、uniform175.42差163.88/PTB289.09差228.37、OWT/L128或1024/H100/全费；未核实现复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2305)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L655)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L400)。

### [SmartThinker: Learning to Compress and Preserve Reasoning by Step-Level Length Control](https://arxiv.org/html/2507.04348v1)

采用范围限于本条贡献；现有正文已具体区分用固定答案似然测量删步骤/删整轮的局部代理，不承诺过程因果，不是相同实现。 实际Method各子节/Experiments/T1/Ablation的SFT与extra-score/A4必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L656)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1107)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L402)。

### [Attention Slipping: A Mechanistic Understanding of Jailbreak Attacks and Defenses in LLMs](https://arxiv.org/html/2507.04365v1)

调整模型内部读权只在有限条件作用，仍有漏报与效用代价。 核对范围：§2.2～2.3/3.2/4.1～4.3/T1/C/D/H/I1～3/K复用。 已落实 PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L3488)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L657)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L404)。

### [Rapid and Safe Trajectory Planning over Diverse Scenes through Diffusion Composition](https://arxiv.org/html/2507.04384v1)

采用范围限于本条贡献；现有正文已具体区分轨迹候选、排名/过滤与实际控制分开，最低代价不等安全，不是相同实现。 实际III-A～C/Alg1/IV/TI～III及A～C必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L658)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1178)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L448)。

### [Does Learning Mathematical Problem-Solving Generalize to Broader Reasoning?](https://arxiv.org/html/2507.04391v1)

采用范围限于本条贡献；现有正文已具体区分训练阶段与不同能力的扩展、收窄或消退需分别验收，不是相同实现。 实际§2/3.1～3.4/T1～3、§4～5与A1配置必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L660)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1179)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L450)。

### [RAT: Bridging RNN Efficiency and Attention Accuracy in Language Modeling](https://arxiv.org/html/2507.04416v1)

采用范围限于本条贡献；现有正文已具体区分近端原 KV 与远端有损摘要、共同归一和训练成本分责，不是相同实现。 实际§2.2～2.4/3.1～3.5/T2～3、A2/B1/T6～8必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L661)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1180)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L452)。

### [Tail-aware Adversarial Attacks: A Distributional Approach to Efficient LLM Jailbreaking](https://arxiv.org/pdf/2507.04446v1)

只测贪心输出或平均分会漏掉尾部风险，预算和样本人口须分账。 核对范围：§3～7/T1～3/I必要复用。 已落实 PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L2943)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L662)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L454)。

### [CoT-lized Diffusion: Let's Reinforce T2I Generation Step-by-step](https://arxiv.org/html/2507.04451v1)

精确 v1 的证据位置：§3.1～3.4/4/T2～6/B/E～G复用。 R54 exact-v1§3.1～3.4/4/T2～6/B/E～G复用，2+2+2=6，仅clean估计→MLLM计划修订→后续mask/depth条件时钟差额深入。保DepthPro/SAM伪几何、FLUXschnell-v-dev、Think23.4+56.8另Infer21.2/分项反退与全费；不采完整训练recipe/真实3D/净速，未核全图代码复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5254)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L663)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L468)。

### [SimLauncher: Launching Sample-Efficient Real-world Robotic Reinforcement Learning via Simulation Pre-training](https://arxiv.org/html/2507.04452v1)

精确 v1 的证据位置：III-A～C/IV-A～D/TI～II/limitations/B复用。 R54 exact-v1III-A～C/IV-A～D/TI～II/limitations/B复用，2+1+2=5，仅simRL→视觉BC/BC-v-RL Q选择与bootstrap/replay人口交接深入。保25/25/50mix、Franka10Hz/三seed20trial/首次100%截点、critic缺平方/排预训reset费与全费；不采sim即实机最优/全自主，未核代码复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L1559)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L664)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L470)。

### [GradOT: Training-free Gradient-preserving Offsite-tuning for Large Language Models](https://arxiv.org/html/2507.04455v1)

适配器任务表现不能证明保密性或一般梯度等价。 核对范围：§3/Alg1/4/T1～4/A3/B1～2复用。 已落实 TRAIN-LORA [对应章节](../../../../books/part-04-training-system/30-lora.md#L1205)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L665)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L472)。

### [A Training-Free Style-Personalization via Scale-wise Autoregressive Model](https://arxiv.org/html/2507.04482v1)

采用范围限于本条贡献；现有正文已具体区分冻结生成器的内容、风格和文本分路及采样消耗，不是相同实现。 实际§4/5.1～5.3/6.1～6.4/6.6/T1及B/T2必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L667)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1185)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L474)。

### [Thousand-Brains Systems: Sensorimotor Intelligence for Rapid, Robust Learning and Inference](https://arxiv.org/html/2507.04494v1)

精确 v1 的证据位置：PDF§3.1～3.5/4～6必要。 精确v1 PDF§3.1～3.5/4～6必要，2+2+2=6，soleR57标准复用，writer另实际pp5～12仅object-frame pathintegration、同时位移vote与top-two几何goal的owner差额。保GT对象/pose、77隔离YCB、RGBD/多sensor与jump权限、score非posterior、timeout/扩容成本及FLOPs排采集；不采脑同构/通用worldmodel/同wall净速，未核源码/实机复现。原Only理由经same sole指出放大命题而撤销。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3920)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L668)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L499)。

### [Unveiling the Potential of Diffusion Large Language Model in Controllable Generation](https://arxiv.org/html/2507.04504v1)

采用范围限于本条贡献；现有正文已具体区分固定条件槽、待生成位置和独立长度/语义验证，不是相同实现。 实际§3.2/4.1～4.3/5.1～5.3/6与空Appendix身份。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L669)；[实际对照及反侧](../_sources/daily-20250709/RESEARCH_20261115.md#L1221)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L489)。

### [DOTResize: Reducing LLM Width via Discrete Optimal Transport-based Neuron Merging](https://arxiv.org/html/2507.04517v1)

精确 v1 的证据位置：§3～5/T1～2/A/B复用。 R56 exact-v1§3～5/T1～2/A/B复用，2+1+2=5，仅activation-OT软merge→QR/伪逆consumer宽度改写深入。保262k校准/模型身份不齐、8B20%PPL10.24-v6.24/70B67.43低71.48、GPU×128token口径/全费；不采无损或净速保证，未核实现复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1011)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L670)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L491)。

### [Grounded Gesture Generation: Language, Motion, and Space](https://arxiv.org/html/2507.04522v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：grounded手势dataset/模拟动作的局部训练支持，不授物理安全。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L850)。

### [VLM-TDP: VLM-guided Trajectory-conditioned Diffusion Policy for Robust Long-Horizon Manipulation](https://arxiv.org/html/2507.04524v1)

精确 v1 的证据位置：III～V/TI～III复用。 R56 exact-v1III～V/TI～III复用，2+1+2=5，仅顺序trajectory→6³voxel条件/示教-v-VLM producer深入。保重访覆盖、12预测8执行/40demo500ep/每50ep选择、OpenDrawer及4blocks反退/实机TDP权限/全费；不采任意轨迹或LLM安全，未核实现复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L422)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L671)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L493)。

### [DP-Fusion: Token-Level Differentially Private Inference for Large Language Models](https://arxiv.org/html/2507.04531v1)

不采用一般 token 隐私主张；需可复查的数据可见集与相邻数据集证明。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L672)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L539)。

### [da4ml: Distributed Arithmetic for Real-time Neural Networks on FPGAs](https://arxiv.org/html/2507.04535v1)

精确 v1 的证据位置：§2/3.2～3.5/5.1/T2～4必要复用。 本人§44/soleR85 exact-v1§2/3.2～3.5/5.1/T2～4必要复用，2+1+2=5，仅固定量化matvec CSD/MST/CSE/区间位宽execution gap深入。保Vitis/Vivado2023.2/xcvu13p OOC、16²DC0 LUT5281高4319/2.30ns高1.88与全费；不采CERN应用/跨CPU10万倍/全局最优或实板LLM，未核代码复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L68)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L910)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L745)。

### [MambaVideo for Discrete Video Tokenization with Channel-Split Quantization](https://arxiv.org/html/2507.04559v1)

码本、组数、步长和下游容量共定预算；相同空间位置数不等同码率。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L763)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L673)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L549)。

### [Evaluating LLMs on Real-World Forecasting Against Human Superforecasters](https://arxiv.org/html/2507.04562v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：464问题/human crowd-v-expert Brier的局部评估。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L674)。

### [S$^2$Edit: Text-Guided Image Editing with Precise Semantic and Spatial Control](https://arxiv.org/html/2507.04584v1)

writer§44/soleR85必要复用，仅学得identitytoken/空间门consumer gap深入。保SD1.4/A100/200step/λ.1、95s+113s+9s、150×10与多选人评、guidance反退及全费；缺A2/B不冒核、不授独立语义/全像素保持，未核代码复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1189)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L911)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L735)。

### [VLM2Vec-V2: Advancing Multimodal Embedding for Videos, Images, and Visual Documents](https://arxiv.org/html/2507.04590v1)

same soleR63标准必要实际复用，writer实际owner正负人口比较，仅same-source subbatch/interleave的contrastive consumer gap深入。保Qwen2VL2B/LoRA16α32/8H100/B1024sub64/τ.02/8帧、单帧对照混杂/文档及图像反退、allmixvideo32.4低image+doc33.3和全制备/编码/训练费；不采新时序encoder/全部域更好，未核代码复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2869)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L675)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L553)。

### [QR-LoRA: Efficient and Disentangled Fine-tuning via QR Decomposition for Customized Generation](https://arxiv.org/html/2507.04599v1)

固定基限制可达更新；原底座补偿和分解费用单独核，不采统计独立或零干扰。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L763)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L912)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L739)。

### [PRIME: Large Language Model Personalization with Cognitive Memory and Thought Processes](https://arxiv.org/html/2507.04607v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：episodic/semantic用户记忆与personalized thinking的局部方案。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L676)。

### [any4: Learned 4-bit Numeric Representation for LLMs](https://arxiv.org/html/2507.04610v1)

same sole R64标准与Eq23/AppA1直接反证复用，writer实际Ch49执行邻段比较。仅采row码本/group scale、离线tile pack、warp lookup→MMA及shape约束；不采L1全局最优、统计不齐的唯一recipe或kernel倍数等服务SLO。保A100/BF16/B1～16、未量化张量、HumanEval/2bit反退和全部制备/执行费用，未核源码/复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2014)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L677)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L559)。

### [Information-Guided Diffusion Sampling for Dataset Distillation](https://arxiv.org/html/2507.04619v1)

信息量等式存在反例；需精确的投影条件、正确命题与证明。 实际§4.1～4.2/Alg1～2/5.1～5.4/T1～3/6～8及A选择、B1～3具名理论域/D计时/F协议。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L678)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L563)。

### [IDAGC: Adaptive Generalized Human-Robot Collaboration via Human Intent Estimation and Multimodal Policy Learning](https://arxiv.org/html/2507.04620v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：intent估计选择collaboration模式的局部系统。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L679)。

### [Can Prompt Difficulty be Online Predicted for Accelerating RL Finetuning of Reasoning Models?](https://arxiv.org/html/2507.04632v1)

same soleR65标准/Thm3.1边界实际复用，writer Ch33课程/PCGRPO与Ch27difficulty现段比较，仅perprompt Beta回写→下一rollout采样gap深入。保slowdrift/finitek、format.1不等binary、8A100/H100/多规模RLVR、7B62.20低DS62.42、737k/2933krollout分母及prior/全费；不采任意非平稳校准/免费全池预评，未核源码复现。 已落实 TRAIN-GRPO [对应章节](../../../../books/part-04-training-system/33-grpo.md#L168)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L680)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L571)。

### [PRISM: Pointcloud Reintegrated Inference via Segmentation and Cross-attention for Manipulation](https://arxiv.org/html/2507.04633v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：pointcloud segmentation+状态交互的raw policy分支。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L681)。

### [MODA: MOdular Duplex Attention for Multimodal Perception, Cognition, and Emotion Understanding](https://arxiv.org/html/2507.04635v1)

R65必要/R137 gap，2+1+2=5，仅normalizedGram→duplex独立归一/merge消费深入。保秩亏/非orthogonal、QKV及mask未闭、T4 general.588-v-task.841非同人口、mask反退/全费；不采语义无损或唯一因果，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1627)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L682)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L575)。

### [What's Making That Sound Right Now? Video-centric Audio-Visual Localization](https://arxiv.org/html/2507.04667v1)

精确 v1 的证据位置：§3～5/T2～4复用。 §44/R112 exact-v1§3～5/T2～4复用，2+1+2=5，仅frame声画bag/空可见支持与归一化反证深入。保80类人审/±.05s、全帧top10%非逐帧quota、offscreen TN91.18低95.43/重调仍非全胜、非在线/全费；不采声学因果或真实概率校准，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L178)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L913)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L975)。

### [DANCE: Resource-Efficient Neural Architecture Search with Data-Aware and Continuous Adaptation](https://arxiv.org/html/2507.04671v1)

精确 v1 的证据位置：必要与R117 owner协调复用。 本人§45/soleR112 exact-v1必要与R117 owner协调复用，2+1+2=5，仅offline条件结构分布→离散artifact→继承FT consumer深入。保Bernoulli非恰C、100+100epoch/末FT、ResNet87.19低89.12/93.31与VGG反退/全费；不采runtime sparse执行/普遍最优/零恢复，未核实现复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L981)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L914)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L979)。

### [Bridging KAN and MLP: MJKAN, a Hybrid Architecture with Both Efficiency and Expressiveness](https://arxiv.org/html/2507.04690v1)

逐变量基函数与多层行为分责，局部读数不授全局解释、质量优势或净速。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L961)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L915)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L957)。

### [A Visual Leap in CLIP Compositionality Reasoning through Generation of Counterfactual Sets](https://arxiv.org/html/2507.04699v1)

R70必要/R137 gap，2+1+2=5，仅同组competition/跨组real-only negatives与shuffle-text两尺度目标深入。保CLIP筛非精确反事实、10k/20组反退、LP65.62/69.27/78.50低原/全造数训练费；不采旧能力无损，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2872)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L683)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L609)。

### [XiYan-SQL: A Novel Multi-Generator Framework For Text-to-SQL](https://arxiv.org/html/2507.04701v1)

精确 v1 的证据位置：III-B～D/Alg1～3/IV必要复用。 本人§28/soleR61 exact-v1III-B～D/Alg1～3/IV必要复用，2+1+2=5，仅July递增schema/显式candidate reorganization差额深入，旧2411-08599 core去重。保10候选oracle82.2-v实73.34/随机68.19低majority70.21、R-VES71.41高71.37非通用SOTA/全费；不采执行结果即语义/全局最佳，未核实现复现。 已落实 AGENT-TOOL-CALLING [对应章节](../../../../books/part-07-agent/78-tool-calling.md#L258)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L867)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L533)。

### [Who's the Mole? Modeling and Detecting Intention-Hiding Malicious Agents in LLM-Based Multi-Agent Systems](https://arxiv.org/pdf/2507.04724v1)

角色/历史行为差异只能作为调查信号，不能当隐蔽意图真值；额外测误报、漏报。 已落实 PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L1906)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L685)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L611)。

### [CueLearner: Bootstrapping and local policy adaptation from relative feedback](https://arxiv.org/html/2507.04730v1)

精确 v1 的证据位置：必要复用。 本人§45/soleR113 exact-v1必要复用，2+1+2=5，仅方向标签→迭代修正场/DAgger支持差额深入。保clip非hard安全、理想Q-v三提示、lidar82低93/跨域强提示退、真实500labels约40min定性与全费；不采全局replan/通用安全，未核代码复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L870)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L916)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L985)。

### [Vision-Language Models Can't See the Obvious](https://arxiv.org/html/2507.04741v1)

采用范围限于本条贡献；现有正文已具体区分高层视觉问答不能替代可读性、访问与表达的分层探针，不是相同实现。 实际完整题摘/§3～6/7/T1～4及prompt协议必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L686)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L613)。

### [CoSteer: Collaborative Decoding-Time Personalization via Local Delta Steering](https://arxiv.org/html/2507.04756v1)

精确 v1 的证据位置：§3～5/Alg1/T1～3/B1复用。 §29/R58～59 exact-v1§3～5/Alg1/T1～3/B1复用，2+2+2=6，仅云logits/本地private-null差量/token回云观察边界深入。保sharedvocab、输出仍可泄漏/无DP或攻击实测、23.88/13.73/9.44tokens/s及任务反退/全费；不采保密或意图真值，未核实现复现。 已落实 PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L658)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L861)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L511)。

### [Jack Unit: An Area- and Energy-Efficient Multiply-Accumulate (MAC) Unit Supporting Diverse Data Formats](https://arxiv.org/html/2507.04772v1)

精确 v1 的证据位置：III-A～C/IV-A～B/TI～II/footnote复用。 本人§47/soleR116 exact-v1III-A～C/IV-A～B/TI～II/footnote复用，2+2+2=6，仅CSM内部预对齐/precision-composable乘法consumer深入。保65nm1.1V25°C/EDA非实芯、32²-v128²模拟、单ConvNeXt层误差/FP8位宽未齐、buffer+69%/整推理+6.65%和全费；不采IEEE等值/全模型quality，未核RTL复现。 已落实 INFER-TENSORRT-LLM [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L853)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L917)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1021)。

### [Reason to Rote: Rethinking Memorization in Reasoning](https://arxiv.org/html/2507.04782v1)

R71必要/R137 gap，2+1+3=6，仅噪声记忆仍依赖reasoning中间机制局部反证深入。保4/8层toy与5%noise、INLP共编码/offmanifold/EAP近似、pre/postMLPpatch/高noise失败及全费；不采唯一电路/自然LLM普遍定律，未核实现复现。 已落实 WORLDVIEW-REPRESENTATION [对应章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L519)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L687)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L617)。

### [Demystifying NCCL: An In-depth Analysis of GPU Communication Protocols and Algorithms](https://arxiv.org/html/2507.04786v1)

采用范围限于本条贡献；现有正文已具体区分协议 framing、同步粒度与 collective 算法分开，不是相同实现。 实际完整题摘/II-C/III/IV/V-A～E/VI/VIII必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L688)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L619)。

### [Training-free Generation of Temporally Consistent Rewards from VLMs](https://arxiv.org/pdf/2507.04789v1)

采用范围限于本条贡献；现有正文已具体区分感知标签、带校准的状态 belief 与 reward 消费者分开，不是相同实现。 实际完整题摘/§3.1～3.3/Alg1/4.1～4.4/T1～4/6及A、B具名recheck、C必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L689)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L623)。

### [Interaction-Merged Motion Planning: Effectively Leveraging Diverse Motion Datasets for Robust Planning](https://arxiv.org/html/2507.04790v1)

精确 v1 的证据位置：§3.1～3.4/Alg1/4.1～4.3/T1～3/C/D复用。 本人§47/soleR119 exact-v1§3.1～3.4/Alg1/4.1～4.3/T1～3/C/D复用，2+1+2=5，仅多metric/epoch池→模块targetloss学权artifact gap深入。保目标监督、base归一条件、GameTHOR ADE.1165差.1003/更多池MR退、C碰撞对象未闭及全费；不采真实安全率/无遗忘/免源训，未核实现复现。 已落实 TRAIN-CHECKPOINT [对应章节](../../../../books/part-04-training-system/35-checkpoint.md#L541)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L918)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1051)。

### [Safe Bimanual Teleoperation with Language-Guided Collision Avoidance](https://arxiv.org/html/2507.04791v1)

精确 v1 的证据位置：II～IV复用。 本人§29/soleR58～59 exact-v1II～IV复用，2+1+2=5，仅语音选物→mesh/凸包→QP约束支持深入。保Poisson/凸包1.05、静态五人/四人replay碰撞、上身/过期几何与不可行及时限ND/全费；不采普适控制安全，未核实机复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3160)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L849)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L509)。

### [PointGAC: Geometric-Aware Codebook for Masked Point Cloud Modeling](https://arxiv.org/html/2507.04801v1)

精确 v1 的证据位置：§3～4/T1～7复用。 §47/R116 exact-v1§3～4/T1～7复用，2+1+2=5，仅EMA全点teacher→online8192softassignment目标/masked student深入。保PES/FPS/OT质量与空segment未闭、codebook-only92.1/92.5低92.5/93.1、completion.52差.51/全费；不采全局聚类最优或语义类，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L501)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L919)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1025)。

### [From Vision To Language through Graph of Events in Space and Time: An Explainable Self-supervised Approach](https://arxiv.org/html/2507.04815v1)

teacher、数据来源和 student 消费分责；只保新增伪字幕预训，不重算早版图方法。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1124)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L848)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L484)。

### [Discrete Diffusion Trajectory Alignment via Stepwise Decomposition](https://arxiv.org/pdf/2507.04832v1)

逐步目标与全轨迹目标等价未获支持；需明确最优分布对初始状态的依赖及归一化推导。 实际完整题摘/§3/4.1～4.4/5.3/T3/6、A1中心等价推导与B3语言配置必要，仅通用masked-discrete alignment和语言证据；工具上下文自动显示的科学实验不用于准入/Books，也不扩为Methods任务。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L690)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L645)。

### [Music Boomerang: Reusing Diffusion Models for Data Augmentation and Audio Manipulation](https://arxiv.org/html/2507.04864v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：已有sampling在audio有限data时才改善的局部条件。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L691)。

### [Beyond Training-time Poisoning: Component-level and Post-training Backdoors in Deep Reinforcement Learning](https://arxiv.org/html/2507.04883v1)

[Ch72 的跨训练阶段来源与恢复段](../../../../books/part-06-ai-infrastructure/72-security.md#跨训练阶段保留来源再扩大触发与恢复测试)已有模型更新不抹去上游来源风险、按阶段保留 provenance 并分别验证行为的原则；已覆盖采纳的防御判断，不重复写段。本报告不提供植入、规避或复现细节。

重训前需验证依赖、观察数据和回放来源；重置权重不能证明供应链已恢复可信。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L692)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L651)。

### [Emergent Semantics Beyond Token Embeddings: Transformer LMs with Frozen Visual Unicode Representations](https://arxiv.org/html/2507.04886v1)

采用范围限于本条贡献；现有正文已具体区分固定字形表示可由上层学习消费，不等于表达无损，不是相同实现。 实际完整题摘/§3～6/7/T1必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L693)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L655)。

### [Fine-tuning on simulated data outperforms prompting for agent tone of voice](https://arxiv.org/html/2507.04889v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：100样本sim LoRA-v-prompt风格与int8收敛的局部证据。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L694)。

### [Object-centric Denoising Diffusion Models for Physical Reasoning](https://arxiv.org/html/2507.04920v1)

对象集合与跨时刻更新是不同职责；只保给定时刻条件的原实验范围，不采用任意时间平移或物理可行性保证。仅采用这一明确的长期机制，已在对应章落盘并[通过写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)；详见 [逐项拟稿与直接证据](../_sources/daily-20250709/RESEARCH_20261115.md#L87)。 实际完整题摘/§3.1～3.2/4.1～4.5/相关限制必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L695)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L767)。

### [ReLoop: "Seeing Twice and Thinking Backwards" via Closed-loop Training to Mitigate Hallucinations in Multimodal understanding](https://arxiv.org/html/2507.04943v1)

采用范围限于本条贡献；现有正文已具体区分循环重构可走旁路，不自动验证完整对应关系，不是相同实现。 实际完整题摘/§3～6/T1～5、A1～2配置与A3指标必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L696)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L769)。

### [Taming the Tri-Space Tension: ARC-Guided Hallucination Modeling and Control for Text-to-Image Generation](https://arxiv.org/html/2507.04946v1)

风险分数依任意尺度、执行接口未闭；需可识别的控制变量和同预算干预核验。 实际完整题摘、§3～7.4/Eq1～10/T2～4。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L920)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1057)。

### [ArtifactsBench: Bridging the Visual-Interactive Gap in LLM Code Generation Evaluation](https://arxiv.org/pdf/2507.04952v1)

采用范围限于本条贡献；现有正文已具体区分渲染、源结构与真实交互是不同观察面，不是相同实现。 实际完整题摘/§2.2～2.3/3.1～3.3/4.1～4.2/T4～5与7必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L697)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L773)。

### [EXPOTION: Facial Expression and Motion Control for Multimodal Music Generation](https://arxiv.org/html/2507.04955v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：face/body控制音乐与temporal smoothing局部条件。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L698)。

### [Hear-Your-Click: Interactive Video-to-Audio Generation via Object-aware Contrastive Audio-Visual Fine-tuning](https://arxiv.org/html/2507.04959v1)

精确 v1 的证据位置：§3～4/Eq1～16/T1～3复用。 §48/R122 exact-v1§3～4/Eq1～16/T1～3复用，2+1+2=5，仅train文本mask/deployclick→双encoder声学生成条件差额深入。保DEVA/SAM-TAM、面积/离屏造标签非物理、空分母未闭、68类/4秒16帧及FAD/CAV反退/全费；不采分离真值，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L186)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L921)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1087)。

### [TLB-VFI: Temporal-Aware Latent Brownian Bridge Diffusion for Video Frame Interpolation](https://arxiv.org/html/2507.04984v1)

区分带时间频带的 latent 与邻帧提供的条件信息。bridge 印式与期望恒等式不采用；报告只保局部成本与质量证据。仅采用这一明确的长期机制，已在对应章落盘并[通过写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)；详见 [逐项拟稿与直接证据](../_sources/daily-20250709/RESEARCH_20261115.md#L99)。 实际完整题摘/§3.1～3.3/4.1～4.3/T1～3、9.1配置/Alg1～2，因具体公式冲突仅补9.3 proof。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L701)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L781)。

### [Do We Really Need Specialization? Evaluating Generalist Text Embeddings for Zero-Shot Recommendation and Search](https://arxiv.org/pdf/2507.05006v1)

通用模型可作检索读口，PCA 保方差不等保目标检索质量，任务/容量和制备费必须分开。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1121)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L847)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L483)。

### [Meta-Learning Transformers to Improve In-Context Generalization](https://arxiv.org/html/2507.05019v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：多小数据域meta-learning替大单域数据的局部验证。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L702)。

### [MoLink: Distributed and Efficient Serving Framework for Large Models](https://arxiv.org/html/2507.05043v1)

精确 v1 的证据位置：§3/4.1～4.2/5/T2～4。 exact-v1 §3/4.1～4.2/5/T2～4，2+2+2=6；仅PP微批在途数与activation wire chunk/Decode优先两资格gap深入，不混compute chunk/PD KV。保7BFP16两4090/裁input256 output512 Azure/10ms，平均非尾SLO，1Gbps部分退步与70BAWQ异构/表间数不齐、收入/额定功率估算及全费；未核代码/恢复质量或复现，PRE/SAVE/自读/POST只以后到实际记录。 已落实 INFER-SCHEDULING [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md#L1973)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L329)。

### [INTER: Mitigating Hallucination in Large Vision-Language Models by Interaction Guidance Sampling](https://arxiv.org/html/2507.05056v1)

decoding重用跨模态交互的guidance条件。仅采用明确的长期机制，已在对应章落盘并[通过写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)；详见 [逐项拟稿与直接证据](../_sources/daily-20250709/RESEARCH_20261115.md#L111)。 实际完整题摘/§3.1～3.2、4/5.1～5.2/T3～4及18实际成本。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L703)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L785)。

### [Replacing thinking with tool usage enables reasoning in small language models](https://arxiv.org/html/2507.05065v1)

精确 v1 的证据位置：§3～6/T1～3/C3复用。 R93 exact-v1§3～6/T1～3/C3复用，2+1+2=5，仅单DSL edit→持久editor/tests→SFT/RL支持交接深入。保OnlyWhenSolved、8B21.7/32.7低33.4/42.9、test择点/σ口径与全费；不采dense credit/任意代码安全，未核实现复现。 实际 AGENT-TOOL-CALLING [对应章节](../../../../books/part-07-agent/78-tool-calling.md#L240) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L704)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L795)。

### [ICAS: Detecting Training Data from Autoregressive Image Generative Models](https://arxiv.org/html/2507.05068v1)

采用范围限于本条贡献；现有正文已具体区分成员关系在明确条件、访问权限与低误报校准下判断，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L705)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L797)。

### [MoDiT: Learning Highly Consistent 3D Motion Coefficients with Diffusion Transformer for Talking Head Generation](https://arxiv.org/html/2507.05092v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：3DMM/层次时序denoise/眨眼的局部架构。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L706)。

### [VerifyLLM: LLM-Based Pre-Execution Task Plan Verification for Robots](https://arxiv.org/html/2507.05118v1)

采用范围限于本条贡献；现有正文已具体区分公式翻译、轨迹检查和真实执行三重验证，不是相同实现。 实际完整题摘/III～VI/Alg1/TI～IV/VII必要安全域。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L707)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L801)。

### [Pseudo-likelihood produces associative memories able to generalize, even for asymmetric couplings](https://arxiv.org/html/2507.05147v1)

精确 v1 的证据位置：II～IV.1～3通用random/MNIST范围复用。 R94 exact-v1II～IV.1～3通用random/MNIST范围复用，2+1+3=6，仅逐行logistic→非对称零温sign联想读出深入，不采科学例。保joint/energy不兼容与parallel周期边界、α2随机条件/高load盆退、有限norm近似/全费；不采通用Attention或LLM保证，未核实现复现。 实际 MODEL-SELF-ATTENTION [对应章节](../../../../books/part-02-model/14-self-attention.md#L691) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L708)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L803)。

### [InfoSteer: Steering Information Utility in Language Model Post-Training](https://arxiv.org/html/2507.05158v1)

精确 v1 的证据位置：§3～5/T1～4/A复用。 R95 exact-v1§3～5/T1～4/A复用，2+1+2=5，仅低coeff替值forward/数值反证深入。保Eq5signed归一非概率/零分母未闭，entropy正则中心不采、OBQA81→78.9/78.1及语言反退、A6000bf16/训练全费；不采信息真值，未核实现复现。 实际 MODEL-FFN [对应章节](../../../../books/part-02-model/16-feed-forward-mlp.md#L323) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L709)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L807)。

### [LAID: Lightweight AI-Generated Image Detection in Spatial and Spectral Domains](https://arxiv.org/html/2507.05162v1)

采用范围限于本条贡献；现有正文已具体区分局部检测条件及阈值校准已有覆盖；不采用 oracle 融合，不是相同实现。 实际完整题摘/IV～VI/Eq1～5/TI～IV，具名fusion评价权限域。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L922)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1091)。

### [Semantic Frame Interpolation](https://arxiv.org/html/2507.05173v1)

精确 v1 的证据位置：§3～4/T2～3/limitations复用。 §48/R128 exact-v1§3～4/T2～3/limitations复用，2+1+2=5，仅双端mask条件/universal+nearest-frame expert consumer深入。保S5/9/17/33/65/81、100video×6相关clip/邻接污染未排、PSNR21.96低26.87/无MoL LPIPS更好、32H20与全费；不采任意长度或物理真值，未核实现复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L5185)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L923)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1155)。

### [OpenS2S: Advancing Open-Source End-to-End Empathetic Large Speech Language Model](https://arxiv.org/html/2507.05177v1)

精确 v1 的证据位置：§2～4/T1～2复用。 R95 exact-v1§2～4/T1～2复用，2+2+2=6，仅输入6.25Hz hidden→4/8交错speech consumer深入。保Qwen3-1.8B名义artifact未核、输出非全双工、三冻结stage/合成情感与固定speaker、情绪反退/S2S定性/全费；不采未披latency，未核权重实现复现。 实际 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L4029) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L710)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L809)。

### [CREW-WILDFIRE: Benchmarking Agentic Multi-Agent Collaborations at Scale](https://arxiv.org/html/2507.05178v1)

采用范围限于本条贡献；现有正文已具体区分异质角色的观察、动作、恢复权限和共享开销，不是相同实现。 实际完整题摘/§3.3～5.3/T2～4及A14.1/16～17必要，仅通用multiagent执行/评价，不采消防物理/业务科学贡献。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L711)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L813)。

### [Train-before-Test Harmonizes Language Model Rankings](https://arxiv.org/html/2507.05195v1)

精确 v1 的证据位置：§3～4/A1～3/C1～2复用。 R96 exact-v1§3～4/A1～3/C1～2复用，2+1+2=5，仅统一任务FT→validation选artifact→跨任务rank消费者深入。保61×24/5ep/LoRA8、六不改善任务筛除、τ.51→.74与τb分口径、PC1非rank1/全费；不采去除全部先验，未核实现复现。 实际 PLATFORM-EVALUATION-SYSTEM [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L232) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L712)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L815)。

### [Pre-Trained Policy Discriminators are General Reward Models](https://arxiv.org/pdf/2507.05197v1)

精确 v1 的证据位置：§3～4/T1～2/A1～2/B2～3复用。 R97 exact-v1§3～4/T1～2/A1～2/B2～3复用，2+2+2=6，仅policy-provenance pretext→reference-conditioned RM读出深入。保Eq3不推Eq6距离、topreference权限/所有baseline取优、巨大预训/PPO费用及HumanEval/MuSR反退；不采KL标定或泛安全律，未核实现复现。 实际 TRAIN-RLHF [对应章节](../../../../books/part-04-training-system/31-rlhf.md#L487) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L713)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L819)。

### [EmbodieDreamer: Advancing Real2Sim2Real Transfer for Policy Training via Embodied World Modeling](https://arxiv.org/html/2507.05198v1)

精确 v1 的证据位置：§3～4/T1～5及R98窄补复用。 R97 exact-v1§3～4/T1～5及R98窄补复用，2+2+2=6，仅冻结sim surrogate参数拟合/独立外观链→policy消费者深入。保50组/轨迹非参数误差、translation.0963→.106退、白杯.467→.133与π0.6→.433、T3混分母/角误差半角与全费；不采唯一辨识或安全，未核实现复现。 实际 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L191) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L714)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L821)。

### [In-Context Learning as an Effective Estimator of Functional Correctness of LLM-Generated Code](https://arxiv.org/html/2507.05200v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：few-shot正确代码作无测试correctness代理。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L715)。

### [All in One: Visual-Description-Guided Unified Point Cloud Segmentation](https://arxiv.org/html/2507.05211v1)

精确 v1 的证据位置：§3～4/T1～4复用。 §48/R128 exact-v1§3～4/T1～4复用，2+1+2=5，仅已知类文字/图参考→点query/max后sum消费者深入。保随机subset非几何近邻、GT点mask/closedset、Scan20028.7低29/PQst78.2低78.6及去路反退/全费；不采零标签或新观测，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L3115)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L924)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1157)。

### [CTA: Cross-Task Alignment for Better Test Time Training](https://arxiv.org/html/2507.05221v1)

精确 v1 的证据位置：§3～5/T1～6复用。 R98 exact-v1§3～5/T1～6复用，2+1+2=5，仅冻CE参考→SSL表示对齐→测试只更新SSL/冻分类器深入。保DBI非梯度证明/CE及维度未闭、Tiny25.45→24.69退/JPEG81.81低83.27、双预训/50ep对齐/测试迭代全费；不采全梯度无冲突，未核实现复现。 实际 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L2935) 可读；本轮[独立写后复核](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)通过。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L716)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L827)。

### [NavigScene: Bridging Local Perception and Global Navigation for Beyond-Visual-Range Autonomous Driving](https://arxiv.org/html/2507.05227v1)

精确 v1 的证据位置：§3～5/T3～4/7～8复用。 §49/R131 exact-v1§3～5/T3～4/7～8复用，2+1+2=5，仅路线/summary适配→冻VLM feature+BEV consumer深入。保额外地图权限/MI式9→10未闭、200scene与模拟非实车、QwenVAD1.58/49.90差1.22/43.30及跨城反退/全费；不采信息最优或安全，未核实现复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L159)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L925)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1195)。

### [Cascade: Token-Sharded Private LLM Inference](https://arxiv.org/html/2507.05228v1)

分片改变可见信息与通信代价，不授密码学保障；分别检验联合可见性及敏感内容泄露。 核对范围：§2/4～7/T3～8复用。 已落实 PLATFORM-SECURITY [对应章节](../../../../books/part-06-ai-infrastructure/72-security.md#L662)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L718)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1227)。

### [Cooperative Gradient Coding](https://arxiv.org/pdf/2507.05230v1)

精确 v1 的证据位置：II～VII/Alg1/Lemma5/Thm2/AppA41～47复用。 §49/R131 exact-v1II～VII/Alg1/Lemma5/Thm2/AppA41～47复用，2+2+2=6，仅全sum-or-fail与GC+可解subset消费深入。保同cardinality等概率、邻居/PS联合观察非secureagg、CLT/Delta及3σ²争议、M10/s7/模拟传输39.6%非wall/全费；一般隐私/有限概率中心仍隔离，未核实现复现。 已落实 TRAIN-DISTRIBUTED-TRAINING [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#L381)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L926)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1199)。

### [StreamVLN: Streaming Vision-and-Language Navigation via SlowFast Context Modeling](https://arxiv.org/html/2507.05240v1)

精确 v1 的证据位置：§3.1～3.4/Alg1/4.1～4.4/T3～5/6/App3。 exact-v1§3.1～3.4/Alg1/4.1～4.4/T3～5/6/App3，2+2+2=6，same sole R55标准必要复用，仅连续历史原KV-v-geometric代表筛选/动作consumer gap深入。保RGB-v-depth/pose、8frame/voxel最新非pool、window训练量共变/指标反退与训练prune伤、Go2D455/远4090四action计时另通讯及全费；不采无限memory或物理deadline，未核源码/实机复现。 已落实 MULTIMODAL-EMBODIED-VLA [对应章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L3922)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L843)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L480)。

### [Modeling Latent Partner Strategies for Adaptive Zero-Shot Human-Agent Collaboration](https://arxiv.org/html/2507.05244v1)

按精确 v1 身份核对本窗和原题摘。仅保留此局部判断：partner latent策略/cluster与在线regret跟踪。不采用为长期知识，也不将摘要视为已审实验。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L719)。

### [When Chain of Thought is Necessary, Language Models Struggle to Evade Monitors](https://arxiv.org/html/2507.05246v1)

采用范围限于本条贡献；现有正文已具体区分CoT 可监控性、输出安全和任务效用三者不能互证，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L720)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L829)。

### [Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models](https://arxiv.org/pdf/2507.05248v1)

采用范围限于本条贡献；现有正文已具体区分消息角色的信任来自运行时来源，而不是历史正文自报，不是相同实现。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L721)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L843)。

### [Open Vision Reasoner: Transferring Linguistic Cognitive Behavior for Visual Reasoning](https://arxiv.org/html/2507.05255v1)

采用范围限于本条贡献；现有正文已具体区分语言先训与多模态后训的旧能力回归需分阶段，不是相同实现。 实际完整题摘、§2～5/T1～4、A数据筛选/B配置/C1指标必要，仅通用多模态后训。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L722)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L845)。

### [SegmentDreamer: Towards High-fidelity Text-to-3D Synthesis with Segmented Consistency Trajectory Distillation](https://arxiv.org/html/2507.05256v1)

精确 v1 的证据位置：§4～6/Alg1/T1及AppE22～29复用。 §49/R133 exact-v1§4～6/Alg1/T1及AppE22～29复用，2+1+2=5，仅分段PFODE/self-cross分平方→3DGS消费者深入。保目标变更/近似逆、E28漏α与真实图对应未证的中心隔离、Ns10含糊/多实例差、40prompt×120view非独立物理真值/全费；不采一般真实误差界，未核实现复现。 已落实 MULTIMODAL-GENERATIVE-PARADIGMS [对应章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1303)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L927)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1213)。

### [Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions](https://arxiv.org/html/2507.05257v1)

采用范围限于本条贡献；现有正文已具体区分更新顺序、来源可靠性和记忆修订的不同语义，不是相同实现。 实际完整题摘、§3～4/T2～4、A1～4指标/D配置。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L723)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L849)。

### [Spatio-Temporal LLM: Reasoning about Environments and Actions](https://arxiv.org/pdf/2507.05258v1)

采用范围限于本条贡献；现有正文已具体区分二维、派生几何与未来监督的输入权限不能混用，不是相同实现。 实际完整题摘、§3.1～4.3/5/T1～2、A/C/D～E/G2/H必要。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L724)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L851)。

### [Beyond Simple Edits: X-Planner for Complex Instruction-Based Image Editing](https://arxiv.org/html/2507.05259v1)

类型化编辑的定位、执行、独立验收和重试预算分责。 [实际独立证据与章节对照](../_sources/daily-20250709/REVIEW_20261115.md#L1219)。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L928)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1217)。

### [Beyond One Shot, Beyond One Perspective: Cross-View and Long-Horizon Distillation for Better LiDAR Representations](https://arxiv.org/pdf/2507.05260v1)

精确 v1 的证据位置：§3～5/T5～7/7/10.2复用。 §49/R134 exact-v1§3～5/T5～7/7/10.2复用，2+1+2=5，仅多view/egowarp FIFO平均teacher→LiDAR L2深入。保动态不补/contrastive符号未齐、nuScenes六56.65→八54.97退、1帧10.1h12.43GB→六17.9h29.07GB/全费；不采memory免费或安全，未核实现复现。 已落实 MULTIMODAL-REPRESENTATION [对应章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L1764)；此前 POST 由下列既有作者/独核证据与本书实际 source-family 核对，不包含本日报独核。

依据：[准入及原分](../_sources/daily-20250709/RESEARCH_20261115.md#L929)；[精确版证据、对照与限制](../_sources/daily-20250709/REVIEW_20261115.md#L1223)。

### [Think Smart and Ask an Encyclopedia-Sized Question: Multi-Million Token Real-Time Inference for 32X More Users](https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/)

技术博客原页面显示 Jul 07，原字段 article:published_time 为 2025-07-08T01:00:00+00:00，即 July 8 BJT；原字段同时有 July 24 改动记录，不把今天页面或所链论文当历史同一版本逐字原件。近窗归档已经保留同核心、仿真数字和论文锚，见[历史正控](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md#helix独立博客事件的历史正控)。正文 Attention/FFN 两阶段、Distributed KV concatenation 和 Figure 4：同池在 Attention 的 KV Parallel × TP 与 FFN 的 TP/EP 之间切换，付出 all-to-all 和布局切换，用细粒度重叠摊通信；把缓存按历史片分布，不等于训练 context parallel 或跨节点 P/D。作者 Figure 4 是 1M 输入历史、DeepSeek-R1 671B、FP4、GB200 NVL72 校准仿真；固定模拟 TTL 的最高约 32× 每 GPU token 吞吐和低并发最高约 1.5× TTL 改善不适用于所有批次。实际服务的精确输入输出分布、并发与尾 SLO、全实现费用未披露，未核部署。已用近窗存档独立核验博客日期、技术核心及受限仿真；[Ch44](../../../../books/part-05-inference-system/44-decode.md#L163) 实际正文与来源注均通过写后复核。层内重分片不同于跨 Decode steps 改调度布局；不以博文推定同一精确论文版本的发布日期。


## 5. 缺口与下一步

**本窗已完成的复核**

- 本次已独立核对原日期、约定来源范围、增量筛选与实际 Books；精确证据回读和两处章节引用纠正均完成。
- 05065、05147、05158、05177、05195、05197、05198、05221 的正文、来源注和落位已通过写后复核，不再重存。04920、04984、05056 与 Helix 的实际写后也已通过。04883 对照 Ch72 后判为已有覆盖，不另写。见[共享章节交接](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)。
- 原 17 项未决 Books 已逐项处置并复核；其中 9 项已有覆盖，8 项仅报告。Euclid 分项核验了 `02944/02978/02984/02985/02990/02997/03010/03015/03038/03051/03052/03069/04883` 及 EST 去重；`03052` 已补正名义稀疏率与存储的区分。Schrodinger 独立核对其余 `02946/02949/02957/02976/02977` 与实际 owner，不需要改书，纠正两处正文引用位置。原榜上的 10 条系统与模型专名补检已分流；Sequoia v3 的拟采用机制在正式会议稿已存在，未误计新事件。见[增量证据](../_sources/daily-20250709/ARXIV_DATE_RECOVERY_20261122.md#替换与专名定点补检)。历史标题覆盖按 §2 的精确题摘和可追溯入口计，不按截断前显示总数计。

**本窗终态保留项**：不用于正面证据、Books 或无遗漏断言；只按以下条件定点重开。

- [03114](https://arxiv.org/abs/2507.03114v1)、[04456](https://arxiv.org/abs/2507.04456v1)、[04976](https://arxiv.org/abs/2507.04976v1) 的 arXiv 榜单日期已找到；分别仍需 ISPASS 同题短稿的可定年正文、IEEE 官方发布日期与同期同核心正文、ICLR/OpenReview 精确公开原字段。只有这些能判定当窗是否确有新命题，不用会议日期、Crossref created 或后出的当前目录代替；不进入候选与 Books。
- [03542](https://arxiv.org/abs/2507.03542v1) 与 [04117](https://arxiv.org/abs/2507.04117v1) 已在 [R13](../_sources/daily-20250709/REVIEW_20261115.md#L145) 核对同核心早发表线索，原 4 分关闭理由有效；早正文公开日期未定，不标成当窗首次，亦不为不影响采用的事件扩查。
- 有争议的公式或安全保证，仅按对应证据段的范围排除。如 [04059](#attributing-data-for-sharpness-aware-minimization) 需要修正驻点与留一法等价推导，[04531](#dp-fusion-token-level-differentially-private-inference-for-large-language-models) 需要数据可见集和相邻数据集证明。
- §2 的 `SRC-OPENAI` Research、`SRC-ANTHROPIC` Research、`SRC-GOOGLE-AI` DeepMind Publications、`SRC-TENCENT-HUNYUAN` 历史目录、`SRC-ZAI` 历史月切片、`SRC-BYTEDANCE-SEED` 缺失页项身份、`SRC-XIAOMI-MIMO` 旧 Blog、`SRC-MINIMAX` 迁站前目录分别保留。仅当拿到相应官方历史切片或具体可定年原发布，才定点重开相应行。不用这些片支撑正面证据、零事件或完整覆盖。

**窗外路由（不回填其他报告）**

- [05261](https://arxiv.org/abs/2507.05261v1)、[05281](https://arxiv.org/abs/2507.05281v1)、[05300](https://arxiv.org/abs/2507.05300v1) 的 arXiv 公告是 July 9 BJT，[Gemini 2.5 报告 06261](https://arxiv.org/abs/2507.06261v1) 是 July 10 BJT，只移出本日资格缺口；未替真实归属日报作筛选、复核或 Books 处置。
- GSOP、LATTE、LookBack 已用作者早核心独立去重；IOLM-DB 由 [CEUR 早正文](https://ceur-ws.org/Vol-3931/short3.pdf) 和 R90 去重。[EST 的 HAL 精确 v1](https://hal.science/hal-05080235v1) 在线日期字段 2025-06-05；本轮复核精确 PDF 的文字层，差异在封面、arXiv 页首标记和参考文献页码，本次采用的机制与实验范围没有新差额。都不因 July 8 arXiv 榜单重列。Helix 技术博客采用自身日期，不推精确论文发布日期。

## 6. 复核

复核者：Mencius（既有 R1–R150，独立于原作者）；Aristotle（12 项 Books 写后）；Euclid（13 个 Books 处置及 EST）；Schrodinger（增量日期、来源、分层排除、五项 Books 处置及当前整稿）。

结论：通过

只复用身份、版本、原判断依据、采用命题均未改变的[既有分批记录](../_sources/daily-20250709/REVIEW_20261115.md)。Schrodinger 实解析 22 个原榜位置，关闭九个日期定位缺口；逐组核对受影响的日期、纠错/安全排除及十条有界补检，回读两处修正引用并签整日通过，不将普通排除抽检当全量。97 项 Books 实际写后由原回执的 85 项和[本轮 12 项](../_sources/daily-20250709/AUTHOR_HANDOFF_20261122.md)构成；未采用的争议与历史来源缺片不计通过。

作者校验：V3 结构及一致性、候选与证据标题一一对应、报告及两份本轮来源记录的本地链接、限定 diff 检查均通过；不替代整日报独立语义验收。
