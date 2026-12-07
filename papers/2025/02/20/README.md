# Daily Research — 2025-02-20

**规范：** V3
**窗口：** 2025-02-19 ～ 2025-02-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:49:14+08:00

## 1. 结论

本窗有两个直接进入 Books 的证据增量。DeepSeek-V3 v2 区分了 Hopper 特定 FP8 路径的局部有效累加精度和 CUDA Core 外层 FP32 累加；后者能缓和误差，不会找回已截断的位。真实静默硬件错误的配对研究表明，看起来正常的训练 loss 不能代替对算子、更新和完整训练轨迹的分层检查。

长上下文候选也暴露了三个不同的约束：Tactic 调当次读取预算，A²ATS 改检索目标和 CPU/GPU 分工，HeadInfer 则压 GPU 工作集而不删全量 KV。不能把少读、少驻留和更低服务延迟视作一件事。MoBA 中文公告在窗内，但原技术报告与代码此前已公开，不重计；未将它当作本日报 Books 产出。

已初筛的是 [发现记录](../_sources/daily-20250220/DISCOVERY.md) 中按主题送审的题摘和具名事件，不是官方宽页的 546 New、48 Cross、395 Replacement。入选 35 个唯一家族（34 个首次公告、1 个重要修订）；证据审阅 35/35（32 标准、3 深入），本日实际整合 2 项、已有覆盖 1 项、仅报告 32 项。第 5 节单列不参与上述采用的外部保留项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 定点模型、训练、Agent 评估；[SWE-Lancer](https://openai.com/index/swe-lancer/) 官网 02-18，精确 v1 的 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2502.12115) 亦在北京时间 02-18，后补数据为 07 月。 | 已检查 | 无窗内新机制命中；非全站历史保证 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) / News 限窗，定点相邻 [公开 Economic Index](https://www.anthropic.com/news/the-anthropic-economic-index) 与 [Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet)；不是用户会话采样日起算。 | 已检查 | 未见窗内新事件 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 以 02-12/02-20 邻项夹窗、DeepMind Blog 与 Google Research 限窗；[AI co-scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) 以科学发现为目标，按 ROADMAP 暂缓。 | 已检查 | 无；不继续读科学应用正文与实验 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 限窗并以 [02-07 research artifacts](https://ai.meta.com/blog/machine-intelligence-research-new-models) 作邻点；本窗由 arXiv 抓到的 Meta `2502.13124` 合并为同一家族。 | 已检查 | 无 |
| SRC-QWEN | [Blog/Publication](https://qwenlm.github.io/publication/) 及发布定点；[Qwen2.5-VL 官网旧发布](https://qwenlm.github.io/blog/qwen2.5-vl/)、[技术报告](https://arxiv.org/abs/2502.13923) 的本次近窗公告分开，不拿 02-19 UTC 提交代替北京公开日。 | 已检查 | 无窗内新事件命中 |
| SRC-DEEPSEEK | 厂商/代码与 arXiv 定点对照：[Native Sparse Attention](https://arxiv.org/abs/2502.11089) 不重新计旧首发；本批 Replacement 的 [DeepSeek-V3 v2](https://arxiv.org/html/2412.19437v2#S3.SS5.SSS2.Px1) 有实质累加精度改写。 | 已检查 | 无；未因普通仓库修补触发发布深扫 |
| SRC-MOONSHOT | [官网 Blog](https://platform.kimi.com/blog) 02-19 [MoBA 中文文章](https://platform.kimi.com/blog/posts/moba)，与作者早期 Git PDF/代码和后续 arXiv 归并；只审文章是否改变原判断。 | 已检查 | 原报告更早公开，博客无新的机制或独立对照 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及关联或不可隔离材料；未访问官方、检索或镜像。 | 受阻 | 用户暂停；不记零，见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 全部初载到 2025-12-09，源码所示 `?page=` 参数 `2–6` 最早只到 2025-12-07；另用 [作者 GLM-4 仓库](https://github.com/zai-org/GLM-4)、英文 Research、CDX 与限窗查找。 | 受阻 | 未恢复到 02-19 的官方研究目录历史页，不能由辅助命中归零，见 §5 |
| SRC-BYTEDANCE-SEED | 官方论文 API `1:60→80` 夹窗的北京时间为 02-25→02-17，技术博客 `2:20` 为 02-25→02-12；限定模型、训练、多模态、推理与 Agent，另通过精确组织名定点。 | 已检查 | 官方目录分页夹窗无本日行；并非同时期全部研究名单 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) + [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 限窗，首批旗舰多模态及推理模型 [官方季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results) 定位 03 月，不把发布预告当技术报告。 | 已检查 | 未见同窗技术正文 |
| SRC-XIAOMI-MIMO | [作者 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo) 公开记录指向 2025-04 以后。 | 不适用 | 当窗尚无该研究发布入口 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog) / 模型仓库按模型、长上下文、多模态、训练和系统限窗；[MiniMax-01 官方开源](https://www.minimax.io/news/minimax-01-series-2) 01-15。 | 已检查 | 未找到 02-19 同窗技术事件 |
| SRC-ARXIV | [本窗官方批次存档](https://web.archive.org/web/20250220000657id_/https://arxiv.org/list/cs/new)，New、Cross、Replacement 的限定主题切片＋题摘回扫；按精确版本、日期、家族归并，记录查询式和停止点。 | 已检查 | 暂停来源、单项隔离和科学应用不参与覆盖断言 |
| SRC-OPENREVIEW | 当日候选证据可从原作者 v1/正式来源核完；无本窗相关会议发布批次触发。特定用户暂停条目未访问或搜索。 | 未触发 | 暂停条目及关联或不可隔离材料不参与零命中，见 §5 |
| 表外：[Microsoft Research / Magma](https://github.com/microsoft/Magma) | 作者仓库明确区分 02-19 报告与后续代码、模型和演示；与 `2502.13130` 合并。 | 已检查 | 不将后续 artifact 当作 v1 当日可用 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MUDDFormer: Breaking Residual Bottlenecks in Transformers via Multiway Dynamic Dense Connections](https://arxiv.org/html/2502.12170v1) | 2025-02-19 | 固定 residual → 逐位置、分流动态跨层混合，2 + 1 + 2 = 5 | 标准完成 | 仅报告：代价和质量证据限受测架构 |
| [Tactic: Adaptive Sparse Attention with Clustering and Distribution Fitting for Long-Context LLMs](https://arxiv.org/html/2502.12216v1) | 2025-02-19 | 固定 token 数 → 目标累计 attention mass 的近似自适应预算，2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测阈值/聚类方案，不作普适保真门槛 |
| [Accurate Expert Predictions in MoE Inference via Cross-Layer Gate](https://arxiv.org/html/2502.12224v1) | 2025-02-19 | 用相邻层 gate 输入预取专家，保留真实路由与缺失补载，2 + 2 + 2 = 6 | 标准完成 | 仅报告：资源受限端侧配置 |
| [InfoQuest: Evaluating Multi-Turn Dialogue Agents for Open-Ended Conversations with Hidden Context](https://arxiv.org/html/2502.12257v1) | 2025-02-19 | 单轮答对不测缺失信息获取；逐轮 hidden checklist 提供过程评价，2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟用户和 judge 协议实例 |
| [Independence Tests for Language Models](https://arxiv.org/pdf/2502.12292v1) | 2025-02-19 | 由输出相似升级到受限同架构随机初始化假设检验，2 + 2 + 2 = 6 | 标准完成 | 仅报告：不作权属或闭源血缘证明 |
| [From Dense to Dynamic: Token-Difficulty Driven MoEfication of Pre-Trained LLMs](https://arxiv.org/html/2502.12325v1) | 2025-02-19 | 在共享嵌套 FFN 宽度间按 token 难度做动态选择，2 + 2 + 2 = 6 | 标准完成 | 仅报告：后训练、权重和运行分布限定 |
| [Understanding Silent Data Corruption in LLM Training](https://arxiv.org/html/2502.12340v1) | 2025-02-19 | 正常 loss 不排除状态偏移；真实节点受控对照给出算子、更新与轨迹分层证据，3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-MONITORING` [Ch67 真实 Fault Model](../../../../books/part-06-ai-infrastructure/67-monitoring.md#silent-data-corruption-需要真实-fault-model) |
| [REAL-MM-RAG: A Real-World Multi-Modal Retrieval Benchmark](https://arxiv.org/html/2502.12342v1) | 2025-02-19 | 以同意图改写与密集表格近邻检验跨模态找证据，2 + 1 + 2 = 5 | 标准完成 | 仅报告：检索切片而非完整 RAG 评价 |
| [Hardware-Software Co-Design for Accelerating Transformer Inference Leveraging Compute-in-Memory](https://arxiv.org/html/2502.12344v1) | 2025-02-19 | SRAM 内共同承担查表和 MAC，按 tile 联合安排 nonlinearity 与矩阵计算，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限芯片设计及 BERT-INT8 模拟 |
| [QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models](https://arxiv.org/html/2502.12346v1) | 2025-02-19 | 从低比特反向改为舍入扰动后的低比特两次前向，2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测微调任务的资源/质量折中 |
| [IMLE Policy: Fast and Sample Efficient Visuomotor Policy Learning via Implicit Maximum Likelihood Estimation](https://arxiv.org/html/2502.12371v1) | 2025-02-19 | 多步生成动作 → 条件隐式单步生成，训练时支付候选匹配，2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限示教/控制任务，不泛化闭环保证 |
| [Lost in Transcription, Found in Distribution Shift: Demystifying Hallucination in Speech Foundation Models](https://arxiv.org/html/2502.12414v1) | 2025-02-19 | WER/CER 遮蔽整段虚构，分列 HER 与失配压力，2 + 2 + 2 = 6 | 标准完成 | 仅报告：评分器和语料切片限定 |
| [SparAMX: Accelerating Compressed LLMs Token Generation on AMX-powered CPUs](https://arxiv.org/html/2502.12444v1) | 2025-02-19 | 用稀疏存储/载入与 AMX tile 配合，明确 CPU decode 的稀疏收益条件，2 + 2 + 2 = 6 | 标准完成 | 仅报告：CPU ISA/稀疏率特定实现 |
| [DSMoE: Matrix-Partitioned Experts with Dynamic Routing for Computation-Efficient Dense LLMs](https://arxiv.org/html/2502.12455v1) | 2025-02-19 | 以独立块开启数替换永久裁块/固定 top-k，2 + 2 + 2 = 6 | 标准完成 | 仅报告：稀疏粒度和实际执行资格需另验 |
| [SafeRoute: Adaptive Model Selection for Efficient and Accurate Safety Guardrails in Large Language Models](https://arxiv.org/html/2502.12464v1) | 2025-02-19 | 固定大 safety model → 难例路由，分账分类代价、漏放、过拒，2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御分类器受试分布，不批准默认省检 |
| [EquiBench: Benchmarking Code Reasoning Capabilities of Large Language Models via Equivalence Checking](https://arxiv.org/html/2502.12466v1) | 2025-02-19 | 用非平凡程序变换拆开样例通过和语义等价能力，2 + 1 + 2 = 5 | 标准完成 | 仅报告：明确等价语义的评估切片 |
| [Understanding Generalization in Transformers: Error Bounds and Training Dynamics Under Benign and Harmful Overfitting](https://arxiv.org/html/2502.12508v1) | 2025-02-19 | 在特定标签翻转与 SNR 模型下分开分析训练阶段和泛化边界，2 + 1 + 2 = 5 | 标准完成 | 仅报告：理论假设不等于真实 LLM 收敛证据 |
| [Inference-Time Computations for LLM Reasoning and Planning: A Benchmark and Insights](https://arxiv.org/html/2502.12521v1) | 2025-02-19 | 同任务比较搜索、生成及计划可行性，揭示测试时预算的任务依赖，2 + 1 + 2 = 5 | 标准完成 | 仅报告：不普推 token 越多越好 |
| [HeadInfer: Memory-Efficient LLM Inference by Head-wise Offloading](https://arxiv.org/html/2502.12574v1) | 2025-02-19 | layer offload → head 工作集与异步搬运，约束显存而非遗忘历史，2 + 2 + 2 = 6 | 标准完成 | 仅报告：单机构件对照，不当生产 SLO 建议 |
| [MALT Diffusion: Memory-Augmented Latent Transformers for Any-Length Video Generation](https://arxiv.org/html/2502.12632v1) | 2025-02-19 | 以跨片段递归摘要取代只看最近帧，片段内扩散仍可并行处理，2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成状态不是可控世界状态 |
| [Corrupted but Not Broken: Rethinking the Impact of Corrupted Data in Visual Instruction Tuning](https://arxiv.org/html/2502.12635v1) | 2025-02-19 | 合成视觉监督污染的退步可经少量清洁数据或局部干预部分恢复，2 + 2 + 2 = 6 | 标准完成 | 仅报告：不证明真实污染或恶意数据可逆 |
| [A²ATS: Retrieval-Based KV Cache Reduction via Windowed Rotary Position Embedding and Query-Aware Vector Quantization](https://arxiv.org/html/2502.12665v1) | 2025-02-19 | KV 检索改用位置范围限制与 attention-score 导向的码本，2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型、检索预算及 CPU/GPU 边界限定 |
| [Responsive Noise-Relaying Diffusion Policy: Responsive and Efficient Visuomotor Control](https://arxiv.org/html/2502.12724v1) | 2025-02-19 | 长动作承诺 → 复用未执行动作的噪声状态、每步重新读观察，2 + 2 + 2 = 6 | 标准完成 | 仅报告：一般受控操作的有限实证，不赋执行权限 |
| [None of the Others: a General Technique to Distinguish Reasoning from Memorization in Multiple-Choice LLM Evaluation Benchmarks](https://arxiv.org/html/2502.12896v1) | 2025-02-19 | 同题改选项、保持主问题检查脆弱性，2 + 1 + 2 = 5 | 标准完成 | 仅报告：改写敏感不等同训练污染 |
| [Every Expert Matters: Towards Effective Knowledge Distillation for Mixture-of-Experts Language Models](https://arxiv.org/html/2502.12947v1) | 2025-02-19 | 不把默认 top-k 当唯一可蒸馏教师，验证未路由专家的增量，2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练预算和师生搭配受限 |
| [Adaptive Tool Use in Large Language Models with Meta-Cognition Trigger](https://arxiv.org/html/2502.12961v1) | 2025-02-19 | 用激活探针判该不该调用工具，而不是每题固定调用，2 + 2 + 2 = 6 | 标准完成 | 仅报告：触发不是能力、权限或校准证书 |
| [Reasoning-to-Defend: Safety-Aware Reasoning Can Defend Large Language Models from Jailbreaking](https://arxiv.org/html/2502.12970v1) | 2025-02-19 | 生成过程中加入防御监督，与有害应答/良性过拒分别对照，2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界防御，不替外部策略执行 |
| [Interactive Agents to Overcome Ambiguity in Software Engineering](https://arxiv.org/html/2502.13069v1) | 2025-02-19 | 把能用补充信息、认出该问、问得有效拆开验，2 + 2 + 2 = 6 | 标准完成 | 仅报告：基于重写工单与模拟用户，非生产效果承诺 |
| [Text2World: Benchmarking Large Language Models for Symbolic World Model Generation](https://arxiv.org/html/2502.13092v1) | 2025-02-19 | 符号计划域由直接执行验收，分开语法、结构和实际计划行为，2 + 1 + 2 = 5 | 标准完成 | 仅报告：AGENT-PLANNING 的符号接口，不替世界动力学 |
| [NaturalReasoning: Reasoning in the Wild with 2.8M Challenging Questions](https://arxiv.org/html/2502.13124v1) | 2025-02-19 | 从含论证的语料反建问题/参考答，验证非形式问题的蒸馏与自训练，2 + 2 + 2 = 6 | 标准完成 | 仅报告：答案来源、教师和去重边界不能移除 |
| [Is Noise Conditioning Necessary for Denoising Generative Models?](https://arxiv.org/html/2502.13129v1) | 2025-02-19 | 反驳显式时间输入普遍必要，给出噪声级后验集中时的条件解释，3 + 1 + 2 = 6（设计反证） | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 blind denoiser 与 schedule](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [Magma: A Foundation Model for Multimodal AI Agents](https://arxiv.org/html/2502.13130v1) | 2025-02-19 | 以空间目标和运动迹线对齐异构视觉行动数据，2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练标记不等于部署执行权 |
| [UniGuardian: A Unified Defense for Detecting Prompt Injection, Backdoor Attacks and Adversarial Attacks in Large Language Models](https://arxiv.org/html/2502.13141v1) | 2025-02-19 | 用模型内部行为变化作为防御告警候选，独立检查误告警/计算成本，2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限访问与威胁人口，不作系统安全保证 |
| [Multimodal Mamba: Decoder-only Multimodal State Space Model via Quadratic to Linear Distillation](https://arxiv.org/html/2502.13145v1) | 2025-02-19 | 在教师的 decoder-only 多模态接口内渐进移植 recurrent state，2 + 2 + 2 = 6 | 标准完成 | 仅报告：教师、蒸馏与 hybrid 比例受限 |
| [DeepSeek-V3 Technical Report v2](https://arxiv.org/html/2412.19437v2#S3.SS5.SSS2.Px1) | 2025-02-19 | 重要修订：内层尾数与外层 FP32 的实际数值路径精化；旧家族不重复评分 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Mixed Precision](../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype) |

## 4. 证据与知识整合

### [MUDDFormer: Breaking Residual Bottlenecks in Transformers via Multiway Dynamic Dense Connections](https://arxiv.org/html/2502.12170v1)

v1 §2.1–2.5、§3.1–3.5：标准 residual 训练稳定且只依赖紧邻层；MUDD 从当前位置的 hidden state 为 Q、K、V、residual 分别生成跨层混合权重，训练以等价原 Transformer 的残差权重起步。300B Pile token 对照中，匹配架构/配方的 MUDDPythia 与 Pythia 在验证 perplexity、若干下游任务比较，消融分开静态/动态及分流；结果不能归因给推理时仅多读层。层历史保存、聚合与生成时调度实收成本；效率试验用了另外的未训练 Transformer++ 规格，不能把它和已训质量表接成一条生产收益。仅报告。

### [Tactic: Adaptive Sparse Attention with Clustering and Distribution Fitting for Long-Context LLMs](https://arxiv.org/html/2502.12216v1)

v1 §3.3–3.7、§4.2–4.6、§5：不是从固定 top-k 换成已知精确概率，而是预先组织 keys、在查询时用簇信息和分布拟合估出累计 attention mass 达标所需的 token；GQA 用 query heads 所选集合的并集摊销 K/V 加载，并非最小集合。Llama-3.1-8B-Instruct 与扩窗 Mistral，PG19/六项 LongBench 和 RULER 对 Quest/PyramidKV/Ada-SnapKV；固定方法按对应 Tactic 平均 token 数比较，而非每步一样。聚类、拟合、gather 和 GQA 并集扩大均占预算；近似阈值不保证关键证据，也不削减全历史必须可寻址的要求。仅报告。

### [Accurate Expert Predictions in MoE Inference via Cross-Layer Gate](https://arxiv.org/html/2502.12224v1)

v1 §4.2–4.5、§5：提前把当前层 gate 的输入送给 CPU 上的后续层 gate，利用 GPU 尚在计算的空隙预取；真实 GPU 路由不被预测结果替代，缺失专家需同步补载。以浅层不同命中率决定专家缓存优先级，另按数据/传输布局量化；因此不能把 Load on Demand/EAP 对照的全部变化归给预测器。实验覆盖近设备的 MoE、有限显存，显存预算与逐层缓存消融分开，命中率并非端到端收益证明；误预取、I/O 干扰、CPU gate 与量化回归均计费。仅报告。

### [InfoQuest: Evaluating Multi-Turn Dialogue Agents for Open-Ended Conversations with Hidden Context](https://arxiv.org/html/2502.12257v1)

v1 §3–4、Fig.2/5：500 个种子请求各有两种隐藏用户设定，模拟器逐轮且一次最多释放一项关键信息，judge 依据五项清单逐轮检查，最多十轮；因此测到信息获取轨迹和谈话轮数，而不只看答案好坏。优势受制于同一 Gemini 模拟用户、Selene judge、生成清单及受测开放/闭源模型；人工用户不必遵循此释放规则。与后面的代码 Agent 实验互补，不当作实人转化或自动执行结果。仅报告。

### [Independence Tests for Language Models](https://arxiv.org/pdf/2502.12292v1)

v1 PDF §2–3、Theorems 1–3、Table 2：在训练及初始化对固定隐藏单元置换分别满足等变和不变等条件时，用可交换副本得到独立随机初始化原假设下的检验；主试验为共享 Llama-2 架构的 21 个开权重模型配对，输出预测相似度不能可靠独立分类。放宽架构与训练条件后，匹配内部激活只保留经验局部诊断，不继承精确 p-value；需权重和受控输入，不认证法律来源、模型许可证或未拒绝即独立。仅报告。

### [From Dense to Dynamic: Token-Difficulty Driven MoEfication of Pre-Trained LLMs](https://arxiv.org/html/2502.12325v1)

v1 §2–4 和 Limitations：把预训练 MLP 做可复用权重的嵌套宽度；根据较窄子网在上下文中能否作出足够好的预测构造 token 难度标签，训练 router，再在推理调选择的敏感度。Flextron 已有嵌套结构，本篇差额是 router 难度监督和可调策略；用同一基模型/PT 后训练评估不同激活量与综合任务质量。运行中的选择也依赖从预训练层划出来的容量，后训练 token 成本与 token 路由/真实 kernel 分别计；不等于任意 token 的真难度、总驻留下降或多请求净提速。仅报告。

### [Understanding Silent Data Corruption in LLM Training](https://arxiv.org/html/2502.12340v1)

v1 §3.1/3.2、§4–7、§9：15 个健康节点和 15 个因真实 SDC 被生产管理下线的节点；在同一确定性 XLA 设置中，固定输入和对照路径，分开检查子模块、单步梯度/更新、一段训练及下游行为。许多局部扰动相对正常尺度不大，但不同节点并不独立同分布；实验可出现不同权重、个别 loss 尖峰或微调预测分歧。选择性下架样本不估 fleet 故障率，不证明一般非确定性训练可逐位比对、模型行为相同或恢复已合格。原 Ch67 正文已有真实 fault model 与注入外推边界；新增 [现场三层对照和检查责任](../../../../books/part-06-ai-infrastructure/67-monitoring.md#silent-data-corruption-需要真实-fault-model)，回读核对了原段与实际增量。

### [REAL-MM-RAG: A Real-World Multi-Modal Retrieval Benchmark](https://arxiv.org/html/2502.12342v1)

v1 §3–5、§7：文档页从同域近邻中检索，合成 query 按词面重合程度分层改写并复核相关标注；在长文档的财报表格和技术资料上分别比较文本/多模态检索，进一步用改写和表格定向数据训练并观察切片变化。证据是页级找证据的不足，不测后续生成是否引用正确或解释正确；改写合成器、标注模型和技术/财报人口决定外推。仅报告。

### [Hardware-Software Co-Design for Accelerating Transformer Inference Leveraging Compute-in-Memory](https://arxiv.org/html/2502.12344v1)

v1 §III–VI：计算存储共设计在 SRAM 里兼做查表与 MAC，softmax 分块并通过跨核归约最大值及指数和，再让 tile 级 attention / FFN pipeline 减少必须同时存下的中间量。以定制 compiler、cycle-level CIM 仿真、TSMC 65nm 设计、INT8 BERT 对选定 CIM 基线与 A40 做比较；仿真对比不证明芯片实测、GPU 公平算力或 LLM decode 端到端。线性的是论述里的中间存储随长度扩张，不是 dense attention 算术忽然从平方变线性；查表精度、tile 通信和流水资源仍计。仅报告。

### [QuZO: Quantized Zeroth-Order Fine-Tuning for Large Language Models](https://arxiv.org/html/2502.12346v1)

v1 §3.1–3.4、§4、Appendix B：用随机扰动的两次低位前向差分估更新方向，放弃反向和 straight-through estimator；对扰动做随机舍入以缓解量化偏置，估计仍受舍入、clipping 及方差约束。作者对 GLUE、多选、生成等任务比较 MeZO/量化一阶与全参数/LoRA，并报告 LLaMA2-7B 显存对照；两次前向、调参、不同算子 dtype 和收敛/步数会改总成本。不是原生低位端到端训练或任意硬件/模型加速保证。仅报告。

### [IMLE Policy: Fast and Sample Efficient Visuomotor Policy Learning via Implicit Maximum Likelihood Estimation](https://arxiv.org/html/2502.12371v1)

v1 §III–V：条件生成器在训练时对给定示教从候选中选择更接近的动作序列，并以拒绝采样变体处理模态覆盖；运行中单次生成。比较 Diffusion Policy 与单步 Flow Matching，在仿真和受控实物任务中以不同示教量和任务成功衡量；较少示教时差异更明显，多数据处优势会缩小。训练候选搜索不免费，重规划的相邻动作一致性、任务变化和低层控制仍独立。仅报告。

### [Lost in Transcription, Found in Distribution Shift: Demystifying Hallucination in Speech Foundation Models](https://arxiv.org/html/2502.12414v1)

v1 §3.1–3.4、§4.4、§5、§7：把未经输入支撑的虚构和普通编辑错误分开，按上下文由模型评分并做人工核对；20 个 ASR 模型、不同架构/大小和加入扰动的语音切片中，WER 与 hallucination error rate 并不等价，后者与衡量的分布变化相关。人工只是对评测切片的校对，相关性不是因果；不延伸为任意语种、真实高风险流式转录、同分布阈值或自动准入保证。仅报告。

### [SparAMX: Accelerating Compressed LLMs Token Generation on AMX-powered CPUs](https://arxiv.org/html/2502.12444v1)

v1 §4–6、§8：将非零值与稀疏位置分开，组织到实际 AMX/AVX 能消费的 tile，INT8 路径还需匹配硬件打包和局部重构。在 Sapphire Rapids 类 CPU 和固定剪枝/模型下以 stock PyTorch/支持的稀疏基线对 decode 与单核做比较；KV attention 的局部稀疏试验与权重路径分账。稀疏不足、载入布局差、解包/重建或预填充负载变化都可改变收益，非结构剪枝也须独立验质量。仅报告。

### [DSMoE: Matrix-Partitioned Experts with Dynamic Routing for Computation-Efficient Dense LLMs](https://arxiv.org/html/2502.12455v1)

v1 §4–6、§8：按计算维把预训练 FFN 分割为独立原矩阵块，不是 DynaMoE 的嵌套宽度；通过 sigmoid 门和 straight-through proxy 学习硬开启，稀疏损失塑造实际平均开启数而非固定每 token top-k。LLaMA 1B/7B 与 pruning 和 MoE 对照、移除 STE/分段函数与按层激活消融证明受试准确性—激活约束不同；保全部权重仍需驻留，动态形状需要合适的 gather/GEMM 才会得到速度，不以参数存在认证可无损取回所有能力。仅报告。

### [SafeRoute: Adaptive Model Selection for Efficient and Accurate Safety Guardrails in Large Language Models](https://arxiv.org/html/2502.12464v1)

v1 §3–4 和 Limitations：由小安全分类器出基本判断，训练路由器识别大分类器能纠正的小模型难例，再有条件分流。在 Llama Guard 的 1B/8B、WildGuardMix 与其他测集上按路由成本与分类质量比较，不认为任一分类器正确是同一个金标来源；二者同时错与域外漏放仍可能。部署需独立留档漏放/过拒、负载与阈值变化，不能拿总体 F1 或平均调用费用授权自动跳过高风险校验。仅报告防御信号。

### [EquiBench: Benchmarking Code Reasoning Capabilities of Large Language Models via Equivalence Checking](https://arxiv.org/html/2502.12466v1)

v1 §3–5 与 Limitations：用四种语言、六类等价语义的 2,400 对程序，分别以死代码、编译调度、superoptimization 等方式构造正反对照；不同类的等价定义显式提供给模型。作者测 17 个模型，整体较强者在个别类别亦接近随机基线；提示和标签偏好是独立混杂。评估不是一般等价判定器；编译器、执行语义和反例构成仍限制样本。仅报告。

### [Understanding Generalization in Transformers: Error Bounds and Training Dynamics Under Benign and Harmful Overfitting](https://arxiv.org/html/2502.12508v1)

v1 §3–6：两 token 的信号/噪声输入、可翻转训练标签和两层 attention/线性分类器，在指定初始化、样本规模、优化步长及 SNR 条件下，区分 early dynamics、学习和已拟合后的测试误差，给出 benign/harmful 过拟合的不同区域。合成实验改 SNR、初始化、学习率核对趋势。结论是该分布下拟合训练误差不辨测试区域，不是任意语言模型的相变阈值，也不据此给真实标签噪声下的训练处方。仅报告。

### [Inference-Time Computations for LLM Reasoning and Planning: A Benchmark and Insights](https://arxiv.org/html/2502.12521v1)

v1 §3–5，Table 2/3 与 Fig.2：以 11 个数据集区分答案、逻辑轨迹和计划有效性，对同一任务比较 CoT、采样一致性、树搜索和不同基础模型。树扩展在一些小模型任务有效，而在较强模型的复杂规划或更大深度可退化；表 3 将成本/生成 token 与质量并列，未强制所有搜索用等量 token。计划状态、分支有效性、外部 verifier 和重复采样费用不能由成功率掩盖，也不构成开放环境保证。仅报告。

### [HeadInfer: Memory-Efficient LLM Inference by Head-wise Offloading](https://arxiv.org/html/2502.12574v1)

v1 §3–7、Appendix A/C：基于 chunked prefill，把 layer 全部 heads 的一次驻留缩小到更细的可搬运 head 工作集合，按前后顺序预取/写回 CPU；attention 仍消费原有 K/V，无损 offload 路径与另有量化的 KIVI 对照分开。单 RTX 4090 与大量主机 DDR5、PCIe 4.0、BF16 weights/activations，实验比较当机可运行的上下文与吞吐。较长 prefill 能遮一部分搬运而 decode 主要受 PCIe；容量上限不是可用模型窗口、相同质量、多并发 SLO 或全部模型同样受益。仅报告。

### [MALT Diffusion: Memory-Augmented Latent Transformers for Any-Length Video Generation](https://arxiv.org/html/2502.12632v1)

v1 §2.2–2.3、§4.1–4.5、Appendix H：视频分片段、片段内 denoise，反复把生成出的上下文压到可携带的 recurrent memory，再 AR 进入下一片段；与只保留短近邻的 rollout 分开对照。UCF-101 评 128 帧生成，Kinetics-600 用 20 帧预测 80 帧（FVD 的视频还包含条件帧），另有混合语料的长视频演示；质量、长周期一致性和记忆相关消融并非一个指标。递归摘要会丢细节，片段边界和自回归误差会传播；“any length” 是可继续调用，不是无长度退化或动作可控世界模型。仅报告。

### [Corrupted but Not Broken: Rethinking the Impact of Corrupted Data in Visual Instruction Tuning](https://arxiv.org/html/2502.12635v1)

v1 §3–6 与 Limitations：在视觉指令微调中显式设定多个污染类型、比例和受试模型，观察去掉有限参数路径或以小清洁集二次训练的恢复；再基于同一模型的验证困惑度筛选，独立比较有/无这一数据筛选的后训练。实验证明部分受控损伤可恢复，不证明底层知识不受损或可逆。过滤阈值、参考数据和再训练会占预算，实际污染非同分布，不能据此跳过来源和数据审计。仅报告。

### [A²ATS: Retrieval-Based KV Cache Reduction via Windowed Rotary Position Embedding and Query-Aware Vector Quantization](https://arxiv.org/html/2502.12665v1)

v1 §3、§4.1–4.3、§5.1–5.4、§8：远处 RoPE 的位置依赖妨碍跨输入共享码本，作者用窗口内精确位置、远处有界相对位置的改写，再以 query 投影到评分误差的目标训练 VQ 码本。GPU 持码本做近似评分和 Top-K；CPU 存完整 KV，接收索引/query 后算选中 attention，只把结果送回 GPU。Llama-3.1-8B-Instruct/MegaBeam-Mistral-7B RULER 对照和 RoPE/VQ 消融显示接近但不等价 dense。离线码本、索引、CPU 并行核与往返链路都要算，服务吞吐未外推。仅报告。

### [Responsive Noise-Relaying Diffusion Policy: Responsive and Efficient Visuomotor Control](https://arxiv.org/html/2502.12724v1)

v1 §4–6、§7：一次提交多步动作可保持同一行为模态，但观测改变后只能等 chunk 结束；此方法把尚未执行动作保留为不同噪声等级的同一缓冲，每次新观测下继续去噪，只提交队首的当前动作，并补入新尾项。作者有需较快响应和常规操作的仿真/受控评测，加消融比较噪声策略；原文保留未验证的行为多样性限制。噪声是采样状态，不是梯度，不重写已执行动作或给模型低层执行权限。仅报告。

### [None of the Others: a General Technique to Distinguish Reasoning from Memorization in Multiple-Choice LLM Evaluation Benchmarks](https://arxiv.org/html/2502.12896v1)

v1 §3–5：以原正确选项与干扰项构造对照，把原正确文字改为表示其余项皆不适用的选项，从而要求模型评估缺省答案；英语/西语 MMLU 和私有 UNED-Access 2024 保留了显著落差。选项难度、语言与题项构念一起变，落差只是对这种干预的敏感性，也可由排除法/偏置解释；私有集与翻译不能单独识别训练污染或纯推理能力。仅报告。

### [Every Expert Matters: Towards Effective Knowledge Distillation for Mixture-of-Experts Language Models](https://arxiv.org/html/2502.12947v1)

v1 §4、§5、Limitations：用替代的老师专家组合生成蒸馏目标，比较重复抽样专家和训练面向 student 的全专家路由，并对默认稀疏路由蒸馏和任务质量进行对照；证据表明评估时一个 token 未激活的专家仍能贡献老师目标，不能从这点推“所有专家都必须在 serving 激活”。多次教师前向或全专家教师、路由训练与学生适配增加费用，仅支撑论文搭配与下游任务。仅报告。

### [Adaptive Tool Use in Large Language Models with Meta-Cognition Trigger](https://arxiv.org/html/2502.12961v1)

v1 §3–6、§8：不微调 backbone，但以对照样本拟合 representation probe，按分数判是否需要外部信息，MeCa 和 adaptive RAG 对照分别检查工具必要性与检索收益。原文明确未覆盖参数填充和完整工具执行链路；探针对未测工具/分布可能失准，开权重的内部状态访问、拟合和阈值维护是额外约束。分数不授工具调用权限和可用性，仍需独立政策与异常回退。仅报告。

### [Reasoning-to-Defend: Safety-Aware Reasoning Can Defend Large Language Models from Jailbreaking](https://arxiv.org/html/2502.12970v1)

v1 §3–4 与 Limitations，只审防御：让模型生成时具备显式安全判断信号，以蒸馏和对比训练监督；作者报告 JailbreakBench/HarmBench 与良性过拒对照，据此能分开两类错，而非把拒答率当安全。监督/评价依赖作者所选模型、judge 与评测分布，增加训练与生成费用，不保证对新输入稳健，不能去掉外部权限隔离和独立防御。未采用攻击文本、步骤或复现。仅报告。

### [Interactive Agents to Overcome Ambiguity in Software Engineering](https://arxiv.org/html/2502.13069v1)

v1 §2–6：将 SWE-bench Verified 工单与有意省略信息的成对版本交互比较，模拟用户可读完整工单，将「认出歧义」「提出有信息增量的问题」「用补充信息改进执行」拆开；模型能用补充信息，不代表能可靠区分什么时候该问，过问也是成本。粒度、人类用户行为、纯软件任务和用户模型的文本可见性限制外推；不从代码成功率批准无监督执行。仅报告。

### [Text2World: Benchmarking Large Language Models for Symbolic World Model Generation](https://arxiv.org/html/2502.13092v1)

v1 §2.2–3.6、§4–5：自然语言译为 PDDL 的 action/precondition/effect 结构，允许分别检查 validator 可解析、与参考结构相似及求解实例时的行为；有结构相似仍可因关键效果缺失而无法得到有效计划。基准经 PDDL validator、去重、实际大小限制和标注筛选，多类模型仍有分歧；有限实例不验证所有初态和动作，符号规划域也不等观察条件的物理世界模型。本窗只采用一般无害规划的接口/评价观点。仅报告。

### [NaturalReasoning: Reasoning in the Wild with 2.8M Challenging Questions](https://arxiv.org/html/2502.13124v1)

v1 §2–3、§4–7：先筛含多步论证的预训练文本，将读到的论证转成自包含问题和有来源时的短参考答案，再去重/去污染；不是只增加已有数学题样本。比较不同蒸馏数据、可获参考答案/无参考答案和 Llama3.1-8B-Instruct 上的搜索采样、自评分与外奖励；受测混合问题显示可蒸馏，并不证明任意非形式、任意老师或开放答案都有稳定监督。保留 reference 来源、筛选开销和采样预算，不将单个基准变动归为纯问法。仅报告通用训练证据，不推进 AI for Science 应用。

### [Is Noise Conditioning Necessary for Denoising Generative Models?](https://arxiv.org/html/2502.13129v1)

v1 §3–6、Appendix A/C：不把 noise level 交给去噪网络时，population 回归目标是按 noisy observation 下的尺度后验，把各个条件目标混合；在受控高维/后验较集中的例子中，两类回归目标可能接近。但不同参数化将误差以不同系数带入有限步采样，同一模型族在不同数据、高低分辨率或路径上并非一致。CIFAR-10 的构造与 v1 图像对照反驳“网络输入必须带 t”的绝对说法，不能跨越 posterior 支持、真实数据分布和 sampler 仍用的 schedule；不引用 11 月 v2 的新增 ImageNet/CFG。现有 Ch24 已明确有界 support 和尺度 posterior、显式 t 与数值时间网格分离、误差增益和 fallback；这个反例不增加新的决策条件，因此已有覆盖。

### [Magma: A Foundation Model for Multimodal AI Agents](https://arxiv.org/html/2502.13130v1)

v1 §3–5、Appendix A/B：SoM 把局部可操作对象转成可引用空间标记，ToM 用视频中的运动 traces 给方向/后续行动监督，混合图像、视频和机器人训练；下游 GUI 元素定位与实体操作分别评估，标记与数据 ablation 支持作者统一训练实例，不等模型学得可执行通用环境规则。不同相机坐标、执行器、权限、检验与出错回退仍要外置；报告当日不据后来仓库能力称已复现。仅报告。

### [UniGuardian: A Unified Defense for Detecting Prompt Injection, Backdoor Attacks and Adversarial Attacks in Large Language Models](https://arxiv.org/html/2502.13141v1)

v1 §4 的防御模型、§5 的结果与 Limitations：利用模型内部行为的异常变化作疑似输入信号，在匹配测试里与防御基线比检测效果并用单次前向近似降低额外成本。样本域、基座权重访问、正常输入误报与阈值漂移影响能否部署；单次前向不表明增加成本为零，检测不能授权调用或证明入侵不会发生。只审防御评估、成本和失败边界，不采用攻击/触发机制或样例。仅报告。

### [Multimodal Mamba: Decoder-only Multimodal State Space Model via Quadratic to Linear Distillation](https://arxiv.org/html/2502.13145v1)

v1 §4–5：从 decoder-only HoVLE 的权重初始化 Mamba-2，再分别蒸馏新增 SSM 参数、整组参数和端到端模型；全 recurrent 与保留部分 attention 的 hybrid 对照区分固定状态和质量。作者用图文/视频基准及长序列 profiling；为原接口移植并非不用实际训练数据或可保持每种模态的精确历史访问。混合比例、蒸馏教师、状态局限和运行 setup 绑定，并不从长度/显存试验批准任意 GPU 服务改造。仅报告。

### [DeepSeek-V3 Technical Report v2](https://arxiv.org/html/2412.19437v2#S3.SS5.SSS2.Px1)

以本窗 Replacement 的 exact v2 §3.3.2、§3.5.2 确认。与 v1 的局部文字对照：不再用“至少 34 位”的举例作为工程结论，而把作者 Hopper 路径限定为按最大指数对齐的 32 个尾数乘积，高 14 位参与加法、累加寄存器的有效精度仍有限；实际每 128 个 FP8×FP8 乘积形成一份部分和，外层转 CUDA FP32 累加并结合分块尺度。缓和后续舍入，不恢复已丢位；软硬件搬运、窄累加粒度和目标质量必须验证，不可外推整套 Hopper 指令/推理 kernel。原书稿区分了 dtype 和混合精度状态，现增补 [Ch28 的 GEMM 内、外层累加差额](../../../../books/part-04-training-system/28-pretraining.md#mixed-precision-为什么不是简单改-dtype)，已回读核对实际正文。旧家族不重计首发或分数。

## 5. 缺口与下一步

以下目录缺失或暂停范围是本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅在相应材料或授权变化后定点重开。
- `SRC-ZAI` 本窗官方目录保留：现行 Research 初始页只到 2025-12，作者仓库和定点查找不足以补齐 02-19 日期级列表。保留为必要目录缺口；可用当日官方归档、带日期分页响应或同日官方发布记录，在 [发现记录的 Z.ai 行](../_sources/daily-20250220/DISCOVERY.md#每日来源边界) 定点重开，不当作无命中。
- 用户暂停 `SRC-TENCENT-HUNYUAN` 整源与关联/不可隔离材料、OpenReview 的 `FDruZlKWUb` 及关联/不可隔离材料：只在用户解除或提供可隔离授权后重开对应切片；未浏览、检索或使用这些材料，也不以覆盖结论代替。
- 跨窗处理：MoBA 的 [初始作者报告](https://github.com/MoonshotAI/MoBA/blob/28458cc7909e1f15f4a66e7112b9123a63002e7d/MoBA_Tech_Report.pdf) 与 [当时实际用例](https://github.com/MoonshotAI/MoBA/issues/1) 将正文公开界定到北京时间 02-18；arXiv v1 另核为 02-20。已把精准依据交给前一日报，中文 02-19 Blog 无独立技术增量。本项不阻塞本窗、不迁移该家族到本日。

## 6. 复核

复核者：主会话（非本日报作者）；Ch28、Ch67 由日报作者（非书稿写入者）独立读回。

结论：通过

四批复核覆盖 35 个入选家族，对照原始公告、关键证据和 Books 处置；抽查额外主题关联、窗口外或同核心材料、安全与重要修订的排除，不把整批公告当全量审阅。核对 Seed 目录北京时间、MoBA 首公开与中文解读分开、数值修订的内外层差异，以及 A²ATS 的 CPU/GPU 分工。确认两处书稿实际写入只采用版本和实验能支持的边界；其余不制造缺口。V3 校验通过。§5 中目录和授权保留不支撑正面证据或来源无遗漏。
