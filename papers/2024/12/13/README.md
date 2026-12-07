# Daily Research — 2024-12-13

**规范：** V3
**窗口：** 2024-12-12 ～ 2024-12-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:06:21+08:00

## 1. 结论

- **生产流量的聚合观察可以查未知主题，不能代替逐事件监控。** Clio 用受控语义聚类找固定 taxonomy 没有定义的用途；账户/会话阈值和隐私审核限制可见面，也会挡掉稀有行为。已在 Ch67 补入这一分支，且明确它不是正式差分隐私、在线告警真值或处置权限。
- **变长负载与低比特执行都需要区分瓶颈和完整成本。** Hydraulis 在受测训练条件下区分等 token 与等工作量，TurboAttention 把低比特执行与 KV 存储一起设计。两者都需要按各自 workload、数值代价和关键路径验收。
- **事件分开记。** arXiv 综合 CS 原始公告是 413 条 New、53 条 Cross、279 条 Replacement，均为全类条目，不是本日报候选。§3/§4 逐项审阅 42 个材料家族（26 标准、16 深入，其中 13 项重要修订）；不把已有公开产物和本次披露的新增证据计成两家。本次 Books 整合 1 项、已有覆盖 1 项，其余仅报告。未恢复的日期和机构档不进入正面证据。未复现实验、运行作者代码或验证生产部署。

## 2. 来源覆盖

详细入口、三节停止点、版本对比与排除依据见[逐源记录](../_sources/daily-20241213/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research/RSS 的 12-13 至 12-09 段；官方活动 Day 5/6 原视频 | 已检查 | Day 5 是产品接入；Day 6 的官方视频在下一北京日，无本窗新机制 |
| SRC-ANTHROPIC | Research 与 Clio 原公告存档、原 PDF；分离选举声明与较晚 arXiv v1 | 已检查 | Clio 的原始流量、内部评价未复现 |
| SRC-GOOGLE-AI | Research 2024-12 档、DeepMind Publications 第 3 页 12-23→12-10、Blog 第 8 页；针对新发布补检 | 已检查 | 可核的 Gemini 2.0 公告在前一北京日；现行目录不是完整历史发布清单 |
| SRC-META-AI | FAIR 2024-12 目录第 11 页、12-12 发布综述的相关段及七个仓库的 public firehose 事件 | 受阻 | 总稿及链接正文的历史发布日期不能以当地显示日期或仓库公开日补足；见 §5 |
| SRC-QWEN | 官方 feed：11-28 QwQ 至 12-25 QVQ | 已检查 | 无该 feed 的窗内记录 |
| SRC-DEEPSEEK | API 日志 12-26 V3 至 12-10 V2.5，核对应权重页 | 已检查 | 只断言可查入口，不替代独立技术发布史 |
| SRC-MOONSHOT | 平台日志 2025-01-13 至 2024-12-02、组织与定点域检索 | 受阻 | 未恢复可界定当日的其它历史研究目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料；未查询 | 受阻 | 授权排除，不作零命中或覆盖证明 |
| SRC-ZAI | 首查 Research；技术公告、组织与发布日志补检 | 受阻 | 未恢复目标日技术论文列表 |
| SRC-BYTEDANCE-SEED | 官方 2024 年英文论文首屏至 10-03；博客 0/20 页至 `has_more=false` | 已检查 | 12-12 联合实验室公告未披露新技术机制；不代表其它 locale 的目录齐全 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客、仓库与千帆时序日志 12-13 至 12-10 | 受阻 | 恢复闲时调度的服务约束；未恢复同期独立技术博客全档 |
| SRC-XIAOMI-MIMO | MiMo 入口及小米官方中期报告 | 不适用 | 该注册 MiMo 研究源在本历史窗口尚不存在 |
| SRC-MINIMAX | 中英博客、官方组织、Agent Tech Blog 与窄域检索 | 受阻 | 未恢复能界定目标自然日的技术索引 |
| SRC-ARXIV | [当日官方综合 CS 回放](https://web.archive.org/web/20241212024706id_/https://arxiv.org/list/cs/new)，三节一页，按 12 个注册分类与主线主题去重、核版本 | 已检查 | 恢复的是约定主题切片，不声称 CS 全学科或全球首发无遗漏 |
| SRC-OPENREVIEW | NeurIPS 当周实际触发，定点核三条同名同作者公开记录及正式稿，不扫全会 | 已检查 | SRDS、Score-Optimal Schedules、Wasserstein 蒸馏均证实早于本窗；底层版本下载限制不影响此去重，用户暂停记录未访问 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Clio: Privacy-Preserving Insights into Real-World AI Use](https://www.anthropic.com/research/clio) | 2024-12-12 | 未知主题难以预先设指标；样本级模型处理与低频抑制产生有限的聚合观察；2 + 2 + 2 = 6 | 深入完成 | 整合 `PLATFORM-MONITORING` [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md#隐私约束会改变可观测性的数据平面) |
| [百度千帆：RLHF 训练闲时调度](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 2024-12-12 | 专用资源以外新增可抢占的作业选择，改变交付约束；2 + 2 + 1 = 5 | 深入完成 | 仅报告：厂商服务约束，不是抢占或恢复实现 |
| [MAGE: A Multi-Agent Engine for Automated RTL Code Generation](https://arxiv.org/html/2412.07822v1) | 2024-12-12 | 作者技术稿新增同生成器的阶段分工对照，区分工作流与基础模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Verilog benchmark 局部通过率，不是一般代码正确性 |
| [3DSRBench: A Comprehensive 3D Spatial Reasoning Benchmark](https://arxiv.org/html/2412.07825v1) | 2024-12-12 | 技术稿新增混合视觉编码器/connector 证据，整体与高度问题的排序不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定视觉题与条件下的混合，不改通用模型选择 |
| [Hydraulis: Demystifying Workload Imbalances in Large Transformer Model Training over Variable-length Sequences](https://arxiv.org/html/2412.07894v1) | 2024-12-12 | 容量与算量分别约束跨副本派发和副本内装包；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool) |
| [Low-Rank Correction for Quantized LLMs](https://arxiv.org/html/2412.07902v1) | 2024-12-12 | 全精度低秩路径读取未量化激活，弥补纯权重残差不覆盖的误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限校准结果，未给低秩支路端到端执行证据 |
| [Explaining and Mitigating the Modality Gap in Contrastive Multimodal Learning](https://arxiv.org/html/2412.07909v1) | 2024-12-12 | 分离可学习温度与不匹配对的动力学作用，缩小 gap 与均匀性不能互相代替；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型假设和检索/分类数据绑定，不作为普遍训练要求 |
| [PAFFA: Premeditated Actions For Fast Agents](https://arxiv.org/html/2412.07958v1) | 2024-12-12 | 将重复网页理解变成可复用的已准备动作接口，暴露构建和维护开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定站点、有限任务及不同模型基线，不证明一般运行契约 |
| [HalluCana: Fixing LLM Hallucination with A Canary Lookahead](https://arxiv.org/html/2412.07965v1) | 2024-12-12 | 生成前与生成中触发判断不同，拒答、事实产出与采样成本需并报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参数化模型、贪心和传记事实评价条件 |
| [Scalable, Validated Code Translation of Entire Projects using Large Language Models](https://arxiv.org/html/2412.08035v1) | 2024-12-12 | 在生成后分别设函数类型和样本 I/O 两道验证，限制重试范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体语言对和测试轨迹不足以给完整等价保证 |
| [Seeing Syntax: Uncovering Syntactic Learning Limitations in Vision-Language Models](https://arxiv.org/html/2412.08111v1) | 2024-12-12 | 文本编码器句法可探测性与目标、模型和数据规模不作同一轴；2 + 1 + 2 = 5 | 标准完成 | 仅报告：跨模型比较、依存代理及语言域受限 |
| [LCFO: Long Context and Long Form Output Dataset and Benchmarking](https://arxiv.org/html/2412.08268v1) | 2024-12-12 | 把输入压缩与输出扩写拆开，自动分数不能替代内容质量标注；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指标关系限抽样域和该标注协议 |
| [Collaborative Inference for Large Models with Task Offloading and Early Exiting](https://arxiv.org/html/2412.08284v1) | 2024-12-12 | 早退阈值改变跨节点工作量，负载和质量预算不宜独立选；2 + 2 + 1 = 5 | 标准完成 | 仅报告：分类模型模拟，不能迁移为自回归线上规则 |
| [Template Matters: Understanding the Role of Instruction Templates in Multimodal Language Model Evaluation and Training](https://arxiv.org/html/2412.08307v1) | 2024-12-12 | 固定任务换模板可改评价结论，隔离表述差异与训练样本规模；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语法模板家族和选择题限定，不能规定一般最优配比 |
| [Large Language Models Still Face Challenges in Multi-Hop Reasoning with External Knowledge](https://arxiv.org/html/2412.08317v1) | 2024-12-12 | 通过控制外部事实供给与无关干扰，区分可获得知识与多跳组合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：旧单模型小样本，不重估现代 RAG 上限 |
| [SmolTulu: Higher Learning Rate to Batch Size Ratios Can Lead to Better Reasoning in SLMs](https://arxiv.org/html/2412.08347v1) | 2024-12-12 | 小模型 SFT 的 LR/BS 选择在推理任务与指令/模式匹配上出现不同区域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型家族和有限格点，不改一般优化定律 |
| [Learning to Reason via Self-Iterative Process Feedback for Small Language Models](https://arxiv.org/html/2412.08393v1) | 2024-12-12 | 过程监督与目标函数/迭代选择交互，不能把多轮自训练收益归于反馈一项；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型、数理与代码样本及局部负结果 |
| [From Multimodal LLMs to Generalist Embodied Agents: Methods and Lessons](https://arxiv.org/html/2412.08442v1) | 2024-12-12 | 公用动作 token 接口与在线反馈改变通用策略迁移和失败恢复的权衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：披露的在线环境与离线机器人数据不认证部署 |
| [TapeAgents: a Holistic Framework for Agent Development and Optimization](https://arxiv.org/html/2412.08445v1) | 2024-12-12 | 新论文给出的表单案例隔离蒸馏后结构性回归；早期设计不重计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成场景且节点、模型、提示同时变动 |
| [Bridging Relevance and Reasoning: Rationale Distillation in Retrieval-Augmented Generation](https://arxiv.org/html/2412.08519v1) | 2024-12-12 | reranker 用回答所需证据生成偏好标签，区分主题相关和可支持答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：教师标签和特定任务评估绑定 |
| [Continual Learning for Encoder-only Language Models via a Discrete Key-Value Bottleneck](https://arxiv.org/html/2412.08528v1) | 2024-12-12 | 更新局限到离散瓶颈激活的值，冻结主编码器也不能消除无任务 ID 时的遗忘；2 + 1 + 2 = 5 | 标准完成 | 仅报告：encoder 分类对照，不是自回归模型长期记忆 |
| [Underestimated Privacy Risks for Minority Populations in Large Language Model Unlearning](https://arxiv.org/html/2412.08559v1#S6) | 2024-12-12 | 只均匀抽删除集会遮蔽某些语料子分布的残存风险；3 + 2 + 2 = 7 | 深入完成 | 仅报告：仅采用防御性分层验收，不采用探测方法或认证强保证 |
| [TURBOATTENTION: Efficient Attention Approximation For High Throughputs LLMs](https://arxiv.org/html/2412.08585v1) | 2024-12-12 | KV 低比特不等 attention 低比特；数值支路与缓存布局一起改；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低位近似精度和 kernel 收益是实测配置专属 |
| [Empirical Measurements of AI Training Power Demand on a GPU-Accelerated Node](https://arxiv.org/html/2412.08602v1) | 2024-12-12 | 设备利用率、铭牌功率和整机电量不可等同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单节点、指定冷却和任务，不改容量承诺 |
| [Benchmarking Large Vision-Language Models via Directed Scene Graph for Comprehensive Image Captioning](https://arxiv.org/html/2412.08614v1) | 2024-12-12 | 技术稿增有人对照的对象/属性/关系分责，验证为何整体字幕打分会掩盖失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同标注与 judge 协议下的局部一致性 |
| [FlowEdit: Inversion-Free Text-Based Editing Using Pre-Trained Flow Models](https://arxiv.org/html/2412.08629v1) | 2024-12-12 | 可更换源→目标耦合轨迹，不只改进反演近似；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两模型编辑对照和局部结构保持，不证明一般传输最优 |
| [Multimodal Latent Language Modeling with Next-Token Diffusion](https://arxiv.org/html/2412.08635v1) | 2024-12-12 | 把序列 AR 与单个连续 latent 内去噪分层，重建能力不代替可生成的潜空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一套预训练与编解码条件，不由局部吞吐替换其它生成范式 |
| [DMin: Scalable Training Data Influence Estimation for Diffusion Models](https://arxiv.org/html/2412.08637v1) | 2024-12-12 | 将全量重复梯度计算变为有离线成本的近似索引，以代理命中衡量归因；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据子集回收与训练因果不是同一主张 |
| [GPD-1: Generative Pre-training for Driving](https://arxiv.org/html/2412.08643v1) | 2024-12-12 | 自车、邻车及地图 token 的生成条件可拆分，并在开/闭环分开评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅所测道路仿真与规划，不提供实际驾驶安全证据 |
| [Dynamic Demonstrations Controller for In-Context Learning — v2](https://arxiv.org/html/2310.00385v2) | 2024-12-12 | 重要修订：新增验证数据来源、跨规模和前置评估成本；不重复评分 | 深入完成 | 仅报告：局部分类及预算，不改 ICL 通用规则 |
| [Merino: Entropy-driven Design for Generative Language Models on IoT Devices — v2](https://arxiv.org/html/2403.07921v2) | 2024-12-12 | 重要修订：增搜索开销和低精度对照；不重复评分 | 深入完成 | 仅报告：不以跨设备搜索比较给通用交易结论 |
| [Language Ranker: A Metric for Quantifying LLM Performance Across High and Low-Resource Languages — v3](https://arxiv.org/html/2404.11553v3) | 2024-12-12 | 重要修订：增跨层 13B 与 ARC 诊断，扩大表示代理的受测条件；不重复评分 | 深入完成 | 仅报告：有限语种及测试，不能用表示代替任务评价 |
| [How secure is AI-generated Code: A Large-Scale Comparison of Large Language Models — v2](https://arxiv.org/html/2404.18353v2#S6) | 2024-12-12 | 重要修订：扩大生成 C 的防御性验证人口，改变去重与验证分母；不重复评分 | 深入完成 | 仅报告：局部 verifier 证据非认证；不采用问题样例、复现或攻击 |
| [Diffusion Model Patching via Mixture-of-Prompts — v3](https://arxiv.org/html/2405.17825v3) | 2024-12-12 | 重要修订：新增早期训练、LoRA 组合、DiT-XL 与门控输入对照；不重复评分 | 深入完成 | 仅报告：对照绑定生成任务与训练安排 |
| [HonestLLM: Toward an Honest and Helpful Large Language Model — v3](https://arxiv.org/html/2406.00380v3) | 2024-12-12 | 重要修订：新增外部效用与 token 评估，区分改善诚实代理与能力损失；不重复评分 | 深入完成 | 仅报告：有限口径，不将拒答量化成安全或通用诚实性 |
| [Rethinking Score Distillation as a Bridge Between Image Distributions — v2](https://arxiv.org/html/2406.09417v2) | 2024-12-12 | 重要修订：新 full-path 对照分离源分布近似和单步桥近似；不重复评分 | 深入完成 | 仅报告：画质与算量反侧限于比较设置 |
| [Fundamental Limits of Prompt Compression: A Rate-Distortion Framework for Black-Box Language Models — v2](https://arxiv.org/html/2407.15504v2) | 2024-12-12 | 重要修订：增加自然语料与近似可达参考曲线，给压缩取舍新的证据边界；不重复评分 | 深入完成 | 仅报告：有限语言任务不提供压缩通用最优性 |
| [SpecRover: Code Intent Extraction via LLMs — v4](https://arxiv.org/html/2408.02232v4#S5) | 2024-12-12 | 重要修订：增加通过测试的补丁的人工语义反核；不重复评分 | 深入完成 | 仅报告：只采用验收盲区，不采用安全缺陷案例或复现 |
| [VoiceBench: Benchmarking LLM-Based Voice Assistants — v3](https://arxiv.org/html/2410.17196v3) | 2024-12-12 | 重要修订：加入只支持语音输入的参评项，新增跨路线而非配对输入对照；不重复评分 | 深入完成 | 仅报告：评价内容不等端到端音频交付 |
| [MicroScopiQ: Accelerating Foundational Models through Outlier-Aware Microscaling Quantization — v3](https://arxiv.org/html/2411.05282v3) | 2024-12-12 | 重要修订：新增低位异常值处理的面积/计算密度对照；不重复评分 | 深入完成 | 仅报告：综合与模拟，不作实芯片或运行库结论 |
| [LinVT: Empower Your Image-level Large Language Model to Understand Videos — v2](https://arxiv.org/html/2412.05185v2) | 2024-12-12 | 重要修订：明示权重生成和原值线性聚合分层，限定 TTA 压缩语义；不重复评分 | 深入完成 | 仅报告：机制披露更明确，不算一次新增泛化评估 |
| [Open-Source Acceleration of Stable-Diffusion.cpp — v2](https://arxiv.org/html/2412.05781v2) | 2024-12-12 | 重要修订：M2 Max 增量对照验证收益对模型、精度和尺寸有依赖；不重复评分 | 深入完成 | 仅报告：特定端侧实验路径，不作所有 Metal/CPU 部署推荐 |

## 4. 证据与知识整合

### [Clio: Privacy-Preserving Insights into Real-World AI Use](https://www.anthropic.com/research/clio)

按[原公告回放](https://web.archive.org/web/20241213053120id_/https://www.anthropic.com/research/clio)的 `publishedOn` 及其当时链接的[作者 PDF](https://assets.anthropic.com/m/7e1ab885d1b24176/original/Clio-Privacy-Preserving-Insights-into-Real-World-AI-Use.pdf)。§2.2–2.3/Fig. 2、5：样本抽属性、嵌入/聚类、模型描述与分层，结合不同账户/会话最低计数、去细节提示和隐私审核；默认普通分析者不读逐条原始会话，不等原始会话不进入处理域，权限化回读例外见 App. F。19,476 条合成对话的已知 taxonomy 评价（App. C.2）能检验被测类别重构，不等无监督对新主题的完整召回；无监督轮次有拆/并簇，App. D 的隐私评价是抽样、模型介导的验证。§§4.3、5 的误漏报与低频不可见要求保留独立政策、告警与受控日志；不声称匿名、DP 或不可能漏报。已独立核验 [Ch67 实际写入](../../../../books/part-06-ai-infrastructure/67-monitoring.md#隐私约束会改变可观测性的数据平面)：在 secure aggregation 和正式 DP 之间增加独立的语义观察分支；写后复核通过。

### [百度千帆：RLHF 训练闲时调度](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)

2024 年 12 月 12 日「模型训练」列明确资源并非独占，训练可能被抢占，适合时效性不敏感的任务。相邻的配额/API/SDK 行不是此发布；新选项不等新的 RLHF 优化器、容错协议或支持任意阶段恢复。恢复粒度、状态完整性、价格差和重启开销均未披露；只采用运行期边界，不向 Books 写入具体实现。

### [MAGE: A Multi-Agent Engine for Automated RTL Code Generation](https://arxiv.org/html/2412.07822v1)

11 月创建与 12-06 public push 只用来确定[当时已公开的实现与入口](https://github.com/stable-lab/MAGE/tree/8a18ef66be219b2ce20292207d3c81bb1dccad5c)，不重计仓库首发。技术稿 §IV-C/Table III 固定 Claude 3.5 Sonnet 2024-10-22 和低温、VerilogEval-V2，分列单次生成、单 Agent 和多阶段分工配置（Pass@1 72.4%、83.9%、93.6%）；论文 Table II 的最高分跨温度，不能换算成这组消融。分工引入额外推理、仿真和人为 benchmark 条件，不能把分数归于任一角色或保证真实 RTL 等价。

### [3DSRBench: A Comprehensive 3D Spatial Reasoning Benchmark](https://arxiv.org/html/2412.07825v1)

[11 月公开项目页](https://github.com/3dsrbench/3dsrbench.github.io/blob/572007b8c05cfe15fb8aa4167d9e6c10c2b040f3/index.html)已有 FlipEval、真实与普通/非普通视角分组及其总体比较；本窗仅采用技术稿 §4.3、Table 3、App. A 的新混合编码器对照：在 LLaVA-v1.5-7B 参照架构下，CLIP 旁接 DINOv2、MAE 或 SAM，按 Overall、Height 等分项比较，连接器也另变。单类别变好不等整体空间理解更强；混合需额外编码、训练和对齐，实验不验证深度真值或一般视角不变性。

### [Hydraulis: Demystifying Workload Imbalances in Large Transformer Model Training over Variable-length Sequences](https://arxiv.org/html/2412.07894v1)

§3 区分 batch 中最长样本跨步波动与同 token 数下 packed attention 工作量差；§§5–6 用不同 TP/PP 组合服务各 pipeline、保持优化状态布局稳定，在 pipeline 间派发、pipeline 内装包。§8.1–8.4/Fig. 10–13 的 64 张 A800、论文口径 LLaMA2 系 7B/13B/32B 配置、CommonCrawl/GitHub 变长、默认约 100K tokens/step，与 Megatron-LM、DeepSpeed、HotSPa 对照支持指定工作负载的吞吐差额；通信、切换及求解随拓扑、长度分布变化，没有等质收敛或 bitwise 证明。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool)已分开 token/activation 容量、attention work 和有界跨副本放置，保留现章的具体控制路径，不把本文方法与后续 CP pool 当同实现。

### [Low-Rank Correction for Quantized LLMs](https://arxiv.org/html/2412.07902v1)

§3/Fig. 1 的估计使用激活统计，使全精度低秩项作用在量化前的激活上；不同于对 weight residual 单独做 SVD。§4/Tables 1–3 将 QuaRot 的 W4A4 有无 128 grouping、weight-only 分列；无 grouping 的 Phi-3 六任务平均从 64.8% 到 69.7%，仍低于 FP16 的 72.0%，grouped 改善不能作同口径比较。校准多轮、未压缩激活、额外矩阵与并行路径都要计费；四 A100 的 Mixtral 记录是量化校准时间，不是 serving 计时。该对照能改变校准误差建模选择，不能批准通用净加速。

### [Explaining and Mitigating the Modality Gap in Contrastive Multimodal Learning](https://arxiv.org/html/2412.07909v1)

§§2–3 梯度流以归一化和 parallel-embedding 等设定分解早期错配与温度更新对间隙的作用；它不是任意数据/优化器下的单因果。§4/Figs. 6–7 比较温度控制和 modality swapping 产生的检索、零样本与 linear-probe；检索与较小 gap 同向，而 uniformity 恶化仍损分类，Table 1 的组合视觉样本也无强普遍相关。决定是并行测对齐、内部均匀性及下游身份，不用单一 gap 给跨模态模型排序。

### [PAFFA: Premeditated Actions For Fast Agents](https://arxiv.org/html/2412.07958v1)

§§3.1、3.4 先整理可复用且可检查的动作接口；复用命中时只做任务与接口的匹配，接口覆盖和视图变更仍要另行检测，不给改权限的执行权。§4/Tables 1–3 的 Mind2Web 系对照不是同模型：汇总切片的 exact step 为 0.34/0.32，低于 T5-XL 的 0.500，作者较宽口径的 0.57 不可与该 exact 数字相比。约 30 个已准备动作的示例中，87% 减少的是表中按字符/4 估算的提示 tokens，不能写成所有任务实测调用或时延。离线创建、验证、变更导致的重测和回退未摊平；按架构取舍保留，不采用一般准确率或鲁棒性胜出。

### [HalluCana: Fixing LLM Hallucination with A Canary Lookahead](https://arxiv.org/html/2412.07965v1)

§3.1 的生成前判分决定是否回答，生成中才对关键续写评估并调整；两个门改变的分别是 coverage 与候选事实。§5.2 Tables 2–3 的 Falcon-7B-Instruct/FActScore 传记，用 dev 阈值、greedy、beam 与 SelfCk 比较；compute 是作者定义的局部计算代理，事实分数、原子事实数和回答率须一起读，采纳部分会降低回答率。没有恶意提示、广域任务或端到端 GPU 时延证据，不把 hidden-state 代理当真实性或生产放行。

### [Scalable, Validated Code Translation of Entire Projects using Large Language Models](https://arxiv.org/html/2412.08035v1)

§§4–6 在模块切分后把类型/调用接口约束和基于原测试执行快照的 I/O 检验分开，定位局部返工；§7.1–7.2/Table 2 对 Claude 3 Sonnet 的现实 Go→Rust 项目，比较去类型检查、去 feature mapping；平均约 73% 函数通过样本 I/O 对照，不表示全输入等价、外部效果、共享状态或内存安全自动被证明。测试轨迹缺失和重复模型请求是实际成本。

### [Seeing Syntax: Uncovering Syntactic Learning Limitations in Vision-Language Models](https://arxiv.org/html/2412.08111v1)

§3 以依存结构 probe 和 attachment 指标测文本 encoder，§4/Tables 1–2 把 CLIP 变体扩大、CLIP 与兼有 MLM 的 FLAVA、RoBERTa/MiniLM 及层深分别比较；受测 CLIP 的规模/数据变化不稳定改善句法可读性，FLAVA 更接近单模态对照。目标与数据、架构未作完整同架构因果消融，probe 也不测图文输出的真实句法能力；因此只要求在训练目标改变时增加句法及组合性的独立评价，不声称 ITC 不能学习任何句法。

### [LCFO: Long Context and Long Form Output Dataset and Benchmarking](https://arxiv.org/html/2412.08268v1)

§2 的原文、按 5/10/20% 目标长度的摘要与 QA 对齐用来分开缩写和扩写；平均约 5k 词是原文规模，不是模型统一输入 token budget。§3/Tables 3–5 把模型比较与人工评分分开，自动指标与人工的 Spearman 相关普遍有限，个别维度/协议较好，不等在长文本普遍无效或 GPT-4o-mini 客观优于人类。原标注、长度比、给定的摘要和引用源可得性都要记录。

### [Collaborative Inference for Large Models with Task Offloading and Early Exiting](https://arxiv.org/html/2412.08284v1)

§§II-D、III-D 同时优化卸载和 early-exit 置信阈值，在有目标准确性约束的分时隙模型中，早退既改变预计剩余算量也改变接收端负载。§IV/Figs. 3–8 所谓“大模型”评价是 ResNet101/ImageNet、BERT/Tnews 的仿真，工作站是 8×RTX 3090，不等八个真实异构站点或 decoder-only 生成。只支持将派发和退出阈值联合测算的选择，不采用摘要数字作并发/SLO保证。

### [Template Matters: Understanding the Role of Instruction Templates in Multimodal Language Model Evaluation and Training](https://arxiv.org/html/2412.08307v1)

§3/Table 1 在八个多模态模型和五个选择题数据集上，固定样本问法，只改指令模板，分列 3 个常用和 100 个合成模板的均值、Max–Min；例如 InternVL-Chat-1.5-24B 在所测 MMBench 复杂模板的准确率跨度约 29 个百分点。§4.3/Fig. 4 固定约 665K 样本、更换模板数和模型规模，in/out-of-domain 都测；最佳规模是条件性的，不能只报最高模板分数，也不能解释为越来越多模板必胜。模板生成器本身引入人工边界和额外评价成本。

### [Large Language Models Still Face Challenges in Multi-Hop Reasoning with External Knowledge](https://arxiv.org/html/2412.08317v1)

§§3–6/Tables 2–6 用 HotpotQA、EntailmentBank、QASC、bAbI15，分别比较有无事实、给正确或反事实、加干扰与更长跳数。提供可用证据与按证据推理不是一件事；文中多个设置按 EM 或 Accuracy 报告，不能加总。Limitations 明确实际用的是 `text-davinci-002` 和每实验约 100 条，摘要的模型称谓不应替代实测 ID。这里的 oracle/context 对照不是生产检索器或现代模型的失败率。

### [SmolTulu: Higher Learning Rate to Batch Size Ratios Can Lead to Better Reasoning in SLMs](https://arxiv.org/html/2412.08347v1)

§3.2–3.3/Fig. 1 的 controlled grid 是 SmolLM2-135M 的 SFT，ARC/GSM8K 与 HellaSwag/IFEval 的较好区域不同；不能把四个指标合成同一最优比例。§4.3/Table 6 的 1.7B DPO 是不同 SFT 起点与配置的案例，不能把其 IFEval/GSM8K 数字归因于单独 LR/BS；§7 要求跨起点和多阶段预算再验。源模型数据污染也不能以 benchmark 分数排除。

### [Learning to Reason via Self-Iterative Process Feedback for Small Language Models](https://arxiv.org/html/2412.08393v1)

§2 由过程评分与采样筛选得到偏好样本再迭代，使用 ORPO 式目标；§4/Tables 1–3 在 Gemma-2B、Phi-1.5、TinyLlama 等 QLoRA 模型用 GSM8K/MBPP 与域外样本观察，某些 DPO 式 self-refine 反退、不是过程反馈必胜。§5/Table 4 的迭代、process feedback 和相对比率项消融只在指定 GSM8K 两模型，正负样本质量和迭代成本仍要计入；不外推到更大模型或任意验证器。

### [From Multimodal LLMs to Generalist Embodied Agents: Methods and Lessons](https://arxiv.org/html/2412.08442v1)

§§3–5 用共同的连续动作 RVQ 表示连接多种执行域，离散动作另走相应 token 表，先示范 SFT 再在支持的环境加入在线 RL；不是复刻同一个物理控制空间。§6.1 Table 2 的操作、导航、游戏及 UI 是不同人口；§6.2/Table 4 的小模型、32% 数据、约 40k 步分析与完整 7B 评价分开。Table 3 的未参与 RL 任务仍有持续 SFT，不能把所有变化归 RL、实机泛化或安全。

### [TapeAgents: a Holistic Framework for Agent Development and Optimization](https://arxiv.org/html/2412.08445v1)

[11-18 作者机构稿](https://www.servicenow.com/workflow/ai/tapeagents-framework-agentic-workflows.html)已披露 Tape 为结构化运行状态和复用入口；本次采用的是 §5.2–5.4/Tables 4–5 新的教师→学生评价，不重计核心框架首发。六个合成公司的表单和用户代理将训练/测试域分开；多节点教师与单节点 8B 学生比较内容和对话条目并按 token 价格估费用，单项质量不必同向。§2.4.1 的测试使用记录的 observation/LLM 输出，仅支持检查重放 tape，不证明真实工具重复执行安全、状态恢复或一般人类用户生产收益。

### [Bridging Relevance and Reasoning: Rationale Distillation in Retrieval-Augmented Generation](https://arxiv.org/html/2412.08519v1)

§§2.3–2.5 抽取题目所需的证据陈述后生成重排偏好、再训练 reranker；它改变排序监督，不把生成器 rationale 当可验证事实。§3/Tables 1–4 在 NQ/TriviaQA 和 MMLU、既有候选与多个 generator 做 EM/F1、跨模型和消融；较小、较弱生成器的改善较大是受测结果。离线教师和蒸馏费用、原 retrieval recall 和不同域中抽错 rationale 的风险仍在，不能从下游 EM 代证发现新证据。

### [Continual Learning for Encoder-only Language Models via a Discrete Key-Value Bottleneck](https://arxiv.org/html/2412.08528v1)

§3 通过离散 key 路由只更新选中值、复用冻结的 encoder；维度、pooling 和解码改变可承载的分类信息。§§4–6/Tables 2–3 与 App. 单头对照分开 task/domain/class incremental 模式；五个随机顺序与仅一训练运行的 epoch timing 不能视为同一类重复统计。没有保留任务 ID 的设置更难，且不验证训练模型原知识无遗忘、token 级生成或 Agent 外部记忆。

### [Underestimated Privacy Risks for Minority Populations in Large Language Model Unlearning](https://arxiv.org/html/2412.08559v1#S6)

只采用防御性结果：§§5.1、6.1–6.2/Fig. 4/Tables 2–5 在限定训练预算和 GPT-2、Llama-2 7B、作者定义的 Enron 语料子集比较；随机删样本、受控稀有分布和非随机低频子集得出的残存风险并不相同。模型可用性（perplexity）与模拟审计风险同时报告，某方法在一个语料分组表现较好不授所有分组隐私保证。从评估设计角度，删除验收应报告有依据的分层覆盖及不确定性，不使用个体数据内容、可执行探测方法或外推人群隐私。

### [TURBOATTENTION: Efficient Attention Approximation For High Throughputs LLMs](https://arxiv.org/html/2412.08585v1)

§§3–4/Fig. 2 区分压缩缓存、量化输入参与乘法及 softmax 近似；分块、head-wise 精度和阶段不同，不能把最高压缩率写成全程 INT2。§5.1/5.4 的 LLaMA3-8B、Phi3-mini、Qwen2.5-7B 数理任务最多生成 256 tokens，质量口径与 §5.5 单 A100-80GB 的 attention-only 延迟不混用。后者按 1k/不同 batch 或 4k–32k、batch 4 测；prefill/decode 峰值不是模型端到端并发，FP16 OOM 是该配置上限，低精度、软最大值误差和布局切换仍需验。没有生产 SLO 证据。

### [Empirical Measurements of AI Training Power Demand on a GPU-Accelerated Node](https://arxiv.org/html/2412.08602v1)

§§IV–VI 区分 rack PDU 的节点供电读数、GPU telemetry 和铭牌，8×H100 HGX 的 8.4 kW 峰值来自 GPU/CPU burn 对照，不是 Llama2 训练最大值；LLaVA/Llama2-13B 的训练平均 GPU 利用率约 93%、所报节点功率中位约 7.9 kW。ResNet batch 512→4096 的全程电量降低不能外推为 LLM batch 因果。冷却/外围组件、采样间隔、训练配置和完工条件限制规划价值，不能据此削弱容量或安全余量。

### [Benchmarking Large Vision-Language Models via Directed Scene Graph for Comprehensive Image Captioning](https://arxiv.org/html/2412.08614v1)

[原先公开的作者仓库](https://github.com/LuFan31/CompreCap/tree/d6906cef0f6a852f07ca475d263a0ce68f600067)已经描述数据/评价链；本窗只收技术稿 §§3–4、Figs. 5–6/App. A.2 的新证据：在 MSCOCO 派生的 560 图像和 10 种图文模型的限定人口，将标注对象、属性、关系分项，再和不提供标注的 Llama3 整体评分、人评对照。图级属性和关系不是完全独立分母，图谱遗漏与 judge 可复现性仍需额外查。对于所测的详尽图像描述，单一文本相似度或无对照 LLM 打分的排序不能代替分项人为验证。

### [FlowEdit: Inversion-Free Text-Based Editing Using Pre-Trained Flow Models](https://arxiv.org/html/2412.08629v1)

§§4–5 区分将 inversion 写成直接路径与真正重新选择源→目标耦合；算法以共享噪声下条件速度差演进编辑 latent，并非无求值、确定性或任意模型无损。§5.2 的 1,000 张 SD3 猫→狗合成样本有生成初始噪声，可与 exact inversion 对照，MSE/LPIPS 的降低只证明此类传输代理。§6/App. B 的 SD3 medium、FLUX.1-dev 在所选编辑设置下保结构与文本适配，后者可能反向，不能把近似 VAE、双条件求值与多个采样步骤从成本剔除。

### [Multimodal Latent Language Modeling with Next-Token Diffusion](https://arxiv.org/html/2412.08635v1)

§§2.1–2.3 用 causal backbone 顺序预测，文本仍是离散头，每个连续 latent 经小 diffusion head 采样后回写序列；σ-VAE 用固定尺度避免学得方差坍塌，随机扰动鲁棒性不等消除 exposure bias。§3 的 ImageNet、理解/生成联合与零样本 TTS 分开；Table 3 比 Transfusion、VQ 路径，不等一份数据兼容所有模态。Fig. 7 的单 H100、20 diffusion steps，3.8B/batch 128 的吞吐收益不代表交互时延，AR 步、codec、不同 tokenizer 和批量仍付费。只支持这一分解的实测比较。

### [DMin: Scalable Training Data Influence Estimation for Diffusion Models](https://arxiv.org/html/2412.08637v1)

§3 离线记录随机投影后的样本梯度，查询样本使用相同表示，再以近邻返回高影响候选；近似结果不是重训反事实。§4.1/Tables 2–4 的 9,288 条子集检测率是相关训练子集回收。SD3 Medium full 的离线梯度计算与缓存十分昂贵，查询近邻的比较不包含这笔成本；§7 披露多个 CPU/GPU 环境，不能把不同口径合成通用耗时。索引参数/维度、训练版本和 timesteps 改变可比性；不用于内容来源确证。

### [GPD-1: Generative Pre-training for Driving](https://arxiv.org/html/2412.08643v1)

§3 分别量化矢量地图与运动状态，再由自回归 scene 模型按所给条件生成自车/其它 agent/地图；不用每项任务都重新训练一套生成器。§4/Tables 1–4 以 nuPlan 划分、固定 2 秒上下文，将非交互闭环与由背景交通规则参与的 reactive 口径分离，后者不是公开道路实测；位置/航向 quantization 的误差也影响轨迹和指标。离线合理、不碰撞的局部回报不能保证其它驾驶域的因果预测或安全。

### [Dynamic Demonstrations Controller for In-Context Learning — v2](https://arxiv.org/html/2310.00385v2)

相对 [v1](https://arxiv.org/html/2310.00385v1)，本次 §3/Figs. 2–4 和 App. E/F/Tables 6、11、13 新增多模型规模、分类模板、验证集从训练集抽样、以及选择样本与按准确率评价各自的时间。动态选择 demonstration 数不是每条请求凭空少付 token，也不等 oracle；计时覆盖作者单独定义的两个前置阶段，模型前向批量与服务硬件条件不全，不能和线上推理延迟混用。只采用最佳 shot 数要随任务/模型/验证成本再验。

### [Merino: Entropy-driven Design for Generative Language Models on IoT Devices — v2](https://arxiv.org/html/2403.07921v2)

对比 [v1](https://arxiv.org/html/2403.07921v1)：本次 Experiments 加搜索成本 Table 4、参数共享消融及低精度 Fig. 6。原方法的 Jetson Nano CPU 搜索与 TE-NAS GTX 1080 Ti GPU 搜索并非同硬件同流程，参数、FLOPs 和准确率也不是互相替代。只能说明作者给出的两个流程各自实际受计条件与小模型 FP16/INT8/INT4 变化，不支持熵代理可替换任意终端上的真实 latency/质量评测。

### [Language Ranker: A Metric for Quantifying LLM Performance Across High and Low-Resource Languages — v3](https://arxiv.org/html/2404.11553v3)

对比 [v2](https://arxiv.org/html/2404.11553v2)，Experiments/Fig. 3 新增 LLaMA2、Qwen 13B 同十语言的逐层相似度，App. A/Figs. 7–8 增 Gemma、Mistral 7B 的 ARC 诊断；不是用模型大小直接因果解释语言差距。embedding 相似度与正确率各按模型、层、语言和任务报告，不能拿该代理替代真实多语言验收，也不认证语言资源分类是模型误差唯一成因。

### [How secure is AI-generated Code: A Large-Scale Comparison of Large Language Models — v2](https://arxiv.org/html/2404.18353v2#S6)

相对 [v1 版本记录](https://arxiv.org/abs/2404.18353v1)，v2 §§5–7/Tables 6、8 扩模型人口，并把 C 样本克隆去除、各模型有效样本和形式检查结果分开。仅采用防御性验收：有界检查器返回失败、通过或其余状态的分母必须与 C 人口、去重、预算绑定，不能从无告警推断其它输入、代码或生产无漏洞。未研读/提供问题复现、具体样例和攻击路径。

### [Diffusion Model Patching via Mixture-of-Prompts — v3](https://arxiv.org/html/2405.17825v3)

相对 [v2](https://arxiv.org/html/2405.17825v2)，App. H/Tables 6–9 新增不同开始阶段的 DMP、DiT-B/2 FFHQ 上 LoRA 与组合、ImageNet DiT-XL/2 与 gate 输入消融。早期可用不抹去既有模型上插入小 patch 的原条件，也不能把额外训练、附加参数或 FID 混成免费质量。不同实验的模型、分辨率、数据和训练长度不能合并比较；只采用已有模型的有限路线选择。

### [HonestLLM: Toward an Honest and Helpful Large Language Model — v3](https://arxiv.org/html/2406.00380v3)

对比 [v2](https://arxiv.org/html/2406.00380v2)，v3 Table 4 新增微调前后 MMLU 与 MTBench：表值 51.4→51.8 与 7.7→7.3 分别是一项上升、一项下降，单位不是同一分数；Table 6 分开多种生成协议下的 token 用量。不能把诚实/有用代理和 benchmark 分数的局部取舍当成用户真实性、抗滥用或线上安全；不采用攻击设置。

### [Rethinking Score Distillation as a Bridge Between Image Distributions — v2](https://arxiv.org/html/2406.09417v2)

相对 [v1](https://arxiv.org/html/2406.09417v1)，新增 §5/Table 3 对同样的 source 估计选择分别给 single-step 与 full PF-ODE 的 zero-shot COCO FID；替换单步的各受测行改善，但付更多网络评估。App. B.1 新增 MVDream/SDXL 条件，仅用于质性扩展；分离桥求解和源分布近似不等所有图像/3D 配置保证更优，不把定性图当普适量化胜出。

### [Fundamental Limits of Prompt Compression: A Rate-Distortion Framework for Black-Box Language Models — v2](https://arxiv.org/html/2407.15504v2)

对比 [v1](https://arxiv.org/html/2407.15504v1)，LLMLingua-2 Dynamic 和 Adaptive QuerySelect 的改名不另计；§4.2.2–4.2.3、Fig. 7、App. D 增短自然文本和 NarrativeQA 上的经验 rate–distortion 区分。长 prompt 对比的是 beam search 可得参考点，不是求出理论最优曲线；ROUGE-L/BERTScore 及黑盒行为目标是不同 distortion。压缩器时间、查询可用性和预算波动都要计，理论界不代实际系统收益。

### [SpecRover: Code Intent Extraction via LLMs — v4](https://arxiv.org/html/2408.02232v4#S5)

对比 [v3](https://arxiv.org/html/2408.02232v3#S5)，v4 §IV–V 加两位作者独立比对与第三人协商的人工检查，单列 SWE-bench 测试通过、语义等价性与过拟合。作者内部比较开发者 patch 不是证明全部输入等价，也不能把通过片段视为权威；这一版新增的是核验层而非 agent 新执行机制。仅用一般维护任务的防御性评价，不处理漏洞案例及其复现。

### [VoiceBench: Benchmarking LLM-Based Voice Assistants — v3](https://arxiv.org/html/2410.17196v3)

比 [v2](https://arxiv.org/html/2410.17196v2) 的 text/speech 基线，§3.2/Table 3 在 v3 新增 GPT-4o-Audio 和模型各自的输入可用性，后者与 Moshi 只有 S 项，不能补出模型内 T→S 落差；管线与原生输入的模型和解码路径亦不同。短指令的 open/reference/multiple-choice 等按各基准评分，所列 SD-QA 是美国口音；聚焦输出内容而非音色、流式时延或任意口音生产保证。

### [MicroScopiQ: Accelerating Foundational Models through Outlier-Aware Microscaling Quantization — v3](https://arxiv.org/html/2411.05282v3)

对比 [v2](https://arxiv.org/html/2411.05282v2)，v3 §6/Table 5 新增 GOBO、OliVe、MicroScopiQ 的 compute area/overhead/density 比较。仅对应 7 nm 库的设计综合/布线、指定架构组件，存储以 CACTI、端到端以 cycle simulator 估算；要把异常值的同步缓冲、交换结构和多精度 PE 的实际规模计入，不能从某一行 TOPS/mm² 直接推整芯片面积、实机时延或模型精度。

### [LinVT: Empower Your Image-level Large Language Model to Understand Videos — v2](https://arxiv.org/html/2412.05185v2)

沿用 [v1](https://arxiv.org/html/2412.05185v1) 的 TTA 家族，这次 §3.3 明确同尺度 self-attention、与文本/视觉交互的查询得到权重，再对输入视觉值线性汇聚；该聚合级没有标准 cross-attention 的残差或 value 变换。不把中间权重提取和输出变换混成一种注意力，也不从线性组合推出视频时序无损。§4 和 App. 的既有视频证据限定压缩率、模型与任务，本次只收实现披露差额。

### [Open-Source Acceleration of Stable-Diffusion.cpp — v2](https://arxiv.org/html/2412.05781v2)

对比 [v1](https://arxiv.org/html/2412.05781v1)，§3.2 追加 32GB M2 Max 与作者 Sdcpp 基线，M1 Pro 对照仍单列。M2 Max 20 步的 SDXL 1024² F32/F16 与 SDv2 768²、SDv1.5 512² 分别比较，改变精度和分辨率时不把强弱排序全归硬件；还要核模型加载、数值与 quality。§3.3 的 SDXL-Turbo 5 步图示不是定量画质证明。保留可移植性和复跑硬件的限界。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- FAIR 总稿和 [LCM 研究卡](https://ai.meta.com/research/publications/large-concept-models-language-modeling-in-a-sentence-representation-space/)、[Video Seal 研究卡](https://ai.meta.com/research/publications/video-seal-open-and-efficient-video-watermarking/)等链接正文：当地页面日期不是北京时间首公开。只有带时区且能绑定精确正文的官方发布时间或足够限定整个公开区间的同期快照，才重开对应家族。本窗不采用已确认在次日的仓库事件来证明正文。
- [Mogo](https://arxiv.org/html/2412.07797v1) 是当日 arXiv 记录，但[作者仓库 README](https://github.com/MiRECoFu/Mogo)另称 2024-08 已发布架构，现行 README 只有日期级事件表且混入后续作者/版本；尚无归属适宜的早期精确产物来分离新机制和首次实质评价。只在能绑定历史版本的 public artifact/原始说明到达时重开。
- 目标日历史发布索引未恢复：Moonshot、智谱、MiniMax 和 ERNIE 的未覆盖部分。需要同期官方索引、可界定窗口的官方 API 页，或带足够日期证据的具体原件；按 §2 和逐源记录定点恢复。用户暂停的腾讯混元整源和单条 OpenReview 不做恢复，不据此推导零项。

窗外线索：OpenAI Day 6 官方视频的开播是 `2024-12-12T17:50:21Z`（北京时间 12-13）；Anthropic 的选举声明 `2024-12-12T20:06:00Z` 和 Meta 公开的具名仓库也仅转下一日报核相应事件，不把 arXiv 后挂 PDF 或会议日程补作本窗候选。

## 6. 复核

复核者：主协调（非本日报作者）；`day20241213` 独立复核 Ch67 的实际写入、原稿与相邻论证。

结论：通过

核 42 个家族的时间、证据段与处置；其中 40 个与当窗 New/Cross/Replacement 原始位置相配，两条机构原件单独核日期。Clio 保留内部受控处理、可见信息与权限分责而不承诺 DP，千帆只采用新服务准入条件。精确版本抽看早稿证据、新人群及真实工作点，旧仓库公开与 MAGE、3DSRBench、CompreCap 本次稿新增的受限对照分开。抽核量子/医学/传统规划、已有方案在单域适配、具名正式稿日期及修订排除；SRDS 归回 11-07，仅新增证据在原窗独立复核。未重读其它宽榜条目，没有把历史目录不足、暂停材料或不确定首公开视为无遗漏。V3、相对引用与空白检查通过。
