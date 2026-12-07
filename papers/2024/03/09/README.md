# Daily Research — 2024-03-09

**规范：** V3
**窗口：** 2024-03-08 ～ 2024-03-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:45:24+08:00

## 1. 结论

本窗保留 29 个家族，包含 3 个重要修订与 1 个项目实现家族，逐项给出受限证据和 Books 判断。ALTO 的可消费记录与聚合亲和已整合入 Ch81，通过书稿实际改动的独立回读。最直接的系统增量是 ALTO：允许下游在上游输出尚未结束时启动，不代表所有消费者都可以随机分派 token。只要消费依赖同一请求的部分状态，聚合身份就必须在分派前进入数据接口。QAQ、llama.cpp 和语言模型解码对照从另几侧说明相同的纪律：缓存局部容量、处理时间累计量或候选中有正确答案，都不是对应的端到端性能或质量结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 与官方 RSS 03-07～03-09，复核 03-08 两条公司治理正文 | 已检查 | 不是技术发布；只覆盖可回指的公开记录 |
| SRC-ANTHROPIC | Research/News 历史定点与 03-04 Claude 3、03-13 Haiku 原公告 | 已检查 | 现行页面不保证早期全量 |
| SRC-GOOGLE-AI | DeepMind 博客第 9 页、Google Research 3 月 Blog / 2024 Publications；核 Google 作者的当日精确 arXiv 正文 | 已检查 | 03-08 健康专用嵌入 release 不进入主线；不包含另行暂停的具名材料 |
| SRC-META-AI | FAIR Research、Meta AI Blog 第 8 页的 02～03 月切片；核 Meta 作者强化学习正文 | 已检查 | 从滚动入口未恢复额外窗内正文，不作全量断言 |
| SRC-QWEN | 官方博客第 8 页的 02-04 Qwen1.5 至 03-28 Qwen1.5-MoE | 已检查 | 无 |
| SRC-DEEPSEEK | 官方入口、原项目 release log 与精确 arXiv/DOI，分离 VL 提交、公告与模型发布 | 已检查 | 以可回指的原始项目和已知发布为界 |
| SRC-MOONSHOT | Kimi 平台 Blog/Changelog、原组织项目及官方域 03-08 补检 | 已检查 | 可见平台目录晚于窗口 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不能拆分材料 | 受阻 | 仅在授权明确恢复时按 §5 重开 |
| SRC-ZAI | Research、原组织、官方 release notes 与 GLM 近邻正式公告 | 已检查 | 不用后设版本页证明完整历史 |
| SRC-BYTEDANCE-SEED | 官方 Research/Papers、组织入口与 2024 年筛止页，英语 locale 实返论文 47/52、博客 2/31 | 受阻 | 实际无 03-08 目录日，差额不能作零命中；见 §5 |
| SRC-BAIDU-ERNIE | 官方 Blog/原仓与早期发布历史；限定基础模型、训练与推理 | 已检查 | 现行目录偏后来，不据此声明早期全量 |
| SRC-XIAOMI-MIMO | 官网、首代原项目和报告；2025 年首发 | 不适用 | 窗口尚不存在该研究系列 |
| SRC-MINIMAX | 中英文技术 Blog、Agent Tech Blog 和原组织；核 04-17 abab6.5 公告与 03-08 定点 | 已检查 | 现行工程博客不提供完整早期归档 |
| SRC-ARXIV | [原始公告回放](https://web.archive.org/web/20240308171719id_/https://arxiv.org/list/cs/new)的主题筛选及具名精确版本；公告页 359 新、37 交叉、268 替换，均为原始未去重计数 | 已检查 | 宽榜只作查漏，停止列及排除理由见[原始记录](../_sources/daily-20240309/DISCOVERY.md#arxiv) |
| SRC-LLAMA-CPP | 03-07～03-09 GitHub 主分支合并列表、目标 SHA 与四项有关改动 | 已检查 | 历史 diff 核验，未复现；Mamba 合并晚至北京时间 03-09 |
| SRC-OPENREVIEW | R2I 具名 ICLR 和 ALOE 先前公开线索；按受限家族回核主办方与前稿，不扫会议 | 已检查 | ICLR 精确 forum/API 返回验证或 403；早稿由独立的一方 2023 ALOE 入口确认。暂停 ID 不采用，见 §5 |

[入口、日期口径与排除](../_sources/daily-20240309/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ALTO: An Efficient Network Orchestrator for Compound AI Systems](https://arxiv.org/html/2403.04311v1) | 2024-03-08 | 从等待全量输出转为重叠执行，但必须将局部状态的聚合归属放入路由。2 + 3 + 2 = 7 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 并行 Workflow](../../../../books/part-07-agent/81-workflow.md#并行-workflow-需要分离-dagtaskplacement-与-commit) |
| [QAQ: Quality Adaptive Quantization for LLM KV Cache](https://arxiv.org/html/2403.04643v1) | 2024-03-08 | 不是把 K、V 与所处 token 全量视为同一量化对象，误差传播、尖峰与恢复成本改变各自保护方式。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) |
| [Teaching Large Language Models to Reason with Reinforcement Learning](https://arxiv.org/html/2403.04642v1) | 2024-03-08 | 同初始化下的 EI/PPO 对照发现算法排序与分布浓缩均依赖 SFT 和记分协议。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#parallel-sampling先分开-coverage-与-selection)；具体训练对照仅报告 |
| [Common 7B Language Models Already Possess Strong Math Capabilities](https://arxiv.org/html/2403.04706v1) | 2024-03-08 | 大预算 oracle coverage 与部署单次命中显著不同，用合成数据 SFT 改变后者而不是免费选择 oracle。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#parallel-sampling先分开-coverage-与-selection)；数据配方仅报告 |
| [Metric-aware LLM inference](https://arxiv.org/html/2403.04182v1) | 2024-03-08 | 从采样／取 mode 改为先估计输出分布、再求按目标损失的 Bayes act，改变数值打分和 F1 的选答案方式。2 + 2 + 2 = 6 | 标准完成 | 仅报告：经典决策论在以下任务的迁移对照，不更新通用部署假设 |
| [Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference](https://arxiv.org/html/2403.04132v1) | 2024-03-08 | 已有 live 平台新增可复核的估计与实测：盲配对、非均匀 sampling correction、联合排名区间与专家一致性要分账。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rubric-与-pairwise-preference-是不同测量算子) |
| [Guiding Enumerative Program Synthesis with Large Language Models](https://arxiv.org/html/2403.03997v1) | 2024-03-08 | 一次猜解易失败，LLM 加权语法提出顺序、形式 solver 独立判定，这改变模型应插入搜索的层。2 + 2 + 2 = 6 | 标准完成 | 仅报告：SyGuS 的特定搜索集成，不代替工具验收或开放代码生成 |
| [Inference via Interpolation: Contrastive Representations Provably Enable Planning and Inference](https://arxiv.org/html/2403.04082v1) | 2024-03-08 | 时间对比表示在特定密度比与高斯假设下允许矩阵求中间状态，而不限于逐步 rollout。2 + 2 + 2 = 6 | 标准完成 | 仅报告：理想闭合只约束 latent posterior，非一般可执行 transition |
| [DNAct: Diffusion Guided Multi-Task 3D Policy Learning](https://arxiv.org/html/2403.04115v1) | 2024-03-08 | 少示范语言动作策略中，分别验证从图像教师蒸馏三维表示与多模态 action 序列目标，而非只凭组合结果。2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄任务示范，不改已存在的表示/控制分工 |
| [Exploring LLM-based Agents for Root Cause Analysis](https://arxiv.org/html/2403.04123v1) | 2024-03-08 | 多放历史讨论并未弥补欠缺诊断状态；对照区分检索文本、工具读状态与能验证的根因。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Microsoft 单组织案例，不升级为通用自动处置流程 |
| [Privacy-preserving Fine-tuning of Large Language Models through Flatness](https://arxiv.org/html/2403.04124v1) | 2024-03-08 | 在有限 DP 预算下直接约束适配参数的局部 flatness，改变选层、正则和 utility 的取舍。2 + 1 + 2 = 5 | 标准完成 | 仅报告：只认对应 accountant 与窄任务 utility，不采用泛化隐私保证 |
| [GRAWA: Gradient-based Weighted Averaging for Distributed Training of Deep Learning Models](https://arxiv.org/html/2403.04206v1) | 2024-03-08 | worker 不再等权向中心收敛，梯度范数影响整模型或逐层中心，需重算同步与偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限优化与小视觉模型证据不足以修改 LLM 分布式默认 |
| [Aligners: Decoupling LLMs and Alignment](https://arxiv.org/html/2403.04224v1) | 2024-03-08 | 单基座对齐改为可插拔的生成后改写器，反馈标签和改写延迟由外层承担。2 + 1 + 2 = 5 | 标准完成 | 仅报告：一个合成监督的伦理改写实验，不改变模型级对齐基线 |
| [DEEP-ICL: Definition-Enriched Experts for Language Model In-Context Learning](https://arxiv.org/html/2403.04233v1) | 2024-03-08 | 从串联所有示范换成提取任务定义、检索任务 expert 并组合；上下文长度压力变成 expert 库覆盖。2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖专门 expert 库，不能改写一般 ICL scaling 结论 |
| [Proxy-RLHF: Decoupling Generation and Alignment in Large Language Model with Proxy](https://arxiv.org/html/2403.04283v1) | 2024-03-08 | 在冻结生成器的逐 token 路径交给小代理选择是否接受，而非全模型更新或末端改写。2 + 2 + 2 = 6 | 标准完成 | 仅报告：需要生成器候选和代理开销，不把参数数目当服务成本 |
| [Online Adaptation of Language Models with a Memory of Amortized Contexts](https://arxiv.org/html/2403.04317v1) | 2024-03-08 | 不逐文反传也不塞长文本，先编码成可按查询融合的调制，在冻结模型上在线接入。2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定模型的无梯度写入与读取代价，不替代事实可验证的 RAG |
| [Discriminative Probing and Tuning for Text-to-Image Generation](https://arxiv.org/html/2403.04321v1) | 2024-03-08 | 生成器内部识别读出不只作 probe，还可作识别训练损失和采样期的梯度建议。2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选对齐 proxy，不新增通用生成正确性保证 |
| [CoTBal: Comprehensive Task Balancing for Multi-Task Visual Instruction Tuning](https://arxiv.org/html/2403.04343v1) | 2024-03-08 | 权重不由样本数独定，拆分对其他任务的贡献、受益与本任务数据难度，显示均值和负迁移不是同一目标。2 + 1 + 2 = 5 | 标准完成 | 仅报告：昂贵离线系数依赖本次任务与模型 |
| [TextMonkey: An OCR-Free Large Multimodal Model for Understanding Document](https://arxiv.org/html/2403.04473v1) | 2024-03-08 | 提高分辨率后跨 tile 保留交互，再以稀疏代表查询对全 token 重采样，避免直接丢掉小文本。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部编码/论文指标的组合，不改写多模态主线 |
| [Where does In-context Translation Happen in Large Language Models](https://arxiv.org/html/2403.04510v1) | 2024-03-08 | 不再假设每层都同等读取示范；遮蔽实验证实特定翻译与 prompt 的有限层依赖。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部干预是适用域内结果，不签发普适层裁剪 |
| [CLIP the Bias: How Useful is Balancing Data in Multimodal Learning?](https://arxiv.org/html/2403.04547v1) | 2024-03-08 | 配比干预需区分边际代表性和条件关联；分类、检索质量与训练阶段的影响可以不同向。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限代理标签和公开评价，不给通用公平性或平衡配方 |
| [Yi: Open Foundation Models by 01.AI](https://arxiv.org/html/2403.04652v1) | 2024-03-08 | 已发布模型的技术报告新增人工精修小 SFT 与大合成池对照及续训扩展证据，不重复计模型 release。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) |
| [PixArt-Σ: Weak-to-Strong Training of Diffusion Transformer for 4K Text-to-Image Generation](https://arxiv.org/html/2403.04692v1) | 2024-03-08 | 从新规模重训和全分辨率 K/V 改为分阶段迁移与空间 K/V 下采样，需区分内外分辨率和质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 4K DiT 设计，不写成自回归 KV 压缩通则 |
| [Fact-Checking the Output of Large Language Models via Token-Level Uncertainty Quantification](https://arxiv.org/html/2403.04696v1) | 2024-03-08 | 总 token 熵混入用词和选题；按声明值条件化可提供更局部的人工复核排序。2 + 2 + 2 = 6 | 标准完成 | 仅报告：排序代理是模型信念，不给真值或安全承诺 |
| [LLMs in the Imaginarium: Tool Learning through Simulated Trial and Error](https://arxiv.org/html/2403.04746v1) | 2024-03-08 | 从只合成工具示例变为用有限执行观察筛选经验，再分别看 API 形状与实参/选择正确。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 API 经验生成对照，不能证明用户任务完成 |
| [ChipNeMo: Domain-Adapted LLMs for Chip Design](https://arxiv.org/html/2311.00176v4) | 2024-03-08 | v4 重要修订新增域适配的 ChipNeMo-70B，而非首次加入 70B 通用对照或检索切片；不重复评分 | 深入完成 | 仅报告：专有 EDA 人口和复合干预，不直接修改跨域预训练结论 |
| [Can LLMs Follow Simple Rules?](https://arxiv.org/html/2311.04235v2) | 2024-03-08 | v2 重要修订加入同族 base/chat/IT 和常规 benchmark 的反例对照，规则可靠性不随 alignment 标签单调；不重复评分 | 深入完成 | 仅报告：有限程序化规则评价，避免推广为现实安全 |
| [Enhancing Large Language Models Against Inductive Instructions with Dual-critique Prompting](https://arxiv.org/html/2305.13733v2) | 2024-03-08 | v2 重要修订重做人工对照，把答复的事实正确性与正当任务效用分开核对；不重复评分 | 深入完成 | 仅报告：只采用新的人机评价边界，不复收既有方法 |
| [llama.cpp：共享词表权重、EOS 与指标修正](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-07&until=2024-03-09) | 2024-03-08 | 模型文件语义、终止与监控范围不能从内部便利字段推定；四项已合入修正暴露三个失败条件。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-EMBEDDING` [Ch12](../../../../books/part-02-model/12-embedding.md)、`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机)；指标实现仅报告 |

## 4. 证据与知识整合

以下论文证据只采用链接指向的版本；训练/推理数字为作者同一试验的结果，非本项目复现。未使用公开指标做跨协议拼接。未给模型版本、硬件、位宽、长度、batch、并发、SLO 或 evaluator 时，不从邻近实现补猜；无比较所需配置时不报告速度结论。

### [ALTO: An Efficient Network Orchestrator for Compound AI Systems](https://arxiv.org/html/2403.04311v1)

§2 和 Figs. 1–4 的 FacTool 变体允许完成一条陈述就启动下游、按搜索 query token 累积 BM25 分数；流出 token 与可消费的完整陈述是不同边。§4.1–4.2 要求应用标明 request/claim 等层级的聚合键。同键按 `hash(key) mod N` 在固定实例集合上得同一消费实例，无约束时轮询。副本变化、乱序、重复与完成条件没有获端到端容错证明；同组必须同实例会削弱负载均衡，对无状态边施全局 affinity 也会浪费并发。§5 是集中式 runtime 及单机 Unix socket 异步队列，§6.2 的 distributed prompt-aware scheduling 尚未实现，不能拿 Fig. 3 为它背书。

Fig. 3 用同一 SQuAD/FacTool 风格管线对「等待上游完整输出」和 partial streaming，在 1 台 HGX 8× A100-SXM 80GB、AMD EPYC 7763（论文报告 256 CPU，未拆分核心与线程口径）、泊松到达、12 分钟发送窗及仅纳入 achieved load ≥ offered load 的 80% 条件下，4 秒中位延迟工作点作者报至 3× achieved load，低负载 P99 降至约原来的 1/1.8。vLLM 版本原稿印为 `0.26`，不据此补造精确依赖；模型快照、精度、请求长度分布、batch 与并发上限在该图设置中未披露，不跨场景估生产 SLO。增量已写入 Ch81 的并行 workflow 段，把可消费记录的就绪与整任务完成分开，键 affinity 与结果提交分开；对未知/不可拆分保留 full-result barrier。`mar09` 对 v1 §§2–5 和 Ch81 实际段及相邻正文独立回读，写后通过；不据此代本日报独审。

### [QAQ: Quality Adaptive Quantization for LLM KV Cache](https://arxiv.org/html/2403.04643v1)

§§3–4 将 K 误差通过 `q·k` 而后 softmax 影响权重、V 误差通过已有权重进入加权和分别分析，按历史 attention 短窗最大值给 bit，离群项保原精度稀疏表示。原假设「高重要性持续」有突然变高的反例；需要升精度时不是从低比特无损反演，而从 CPU 保留的未量化状态再搬运、重编码。§5 Figs. 3–4 / Tables 1–3 为 LLaMA 2 7B/13B、8×V100 32GB、HellaSwag/MathQA/PIQA zero-shot、1% outlier 与窗 5 的局部质量/容量证据，对照同样保 outlier 的均匀量化及其中两项消融。接近 10× 是特定点的 KV 容量比；不等所有任务无损、CPU 备份计入后的系统净节省或实际读端加速。参数权重精度、线上长度/batch/并发/SLO未形成可比的一组；没有 production kernel 证据。Ch45 已按 Attention distortion 分开 K/V 消费误差，并明确计读端与 metadata，不复制本文配方。

### [Teaching Large Language Models to Reason with Reinforcement Learning](https://arxiv.org/html/2403.04642v1)

§§3–4 比较同 Llama-2 7B/13B 起点的 EI（生成、反馈筛选，再作监督更新）、PPO 和 return-conditioned RL，稀疏答案匹配奖励与 outcome model 分账。在 GSM8K 有 SFT 起点时作者的 EI 通常更好，Table 2 无 SFT 的 GSM8K 则 sparse PPO 略胜 EI，SVAMP 又反过来；采样次数同量级不等同相同 wall time。Table 4 中 7B `SFT₂→SFT₄` 的 greedy `0.36→0.41` 与 `pass@96 0.76→0.72` 不同向，PPO 在各自起点改善两项。比较明确区分 greedy `maj@1`、多数票、ORM rerank 和 oracle `pass@96`；「没明显越出已有解」仅是有限测试与预算的经验解释，不是 RL 无探索的理论结论。Ch20 已把 coverage 与 selection 分开；具体训练预算与奖励结果保报告。

### [Common 7B Language Models Already Possess Strong Math Capabilities](https://arxiv.org/html/2403.04706v1)

§2 的 LLaMA-2 7B 已做 7.5K 小样本 SFT；温度 0.7，对 GSM8K 和 500 例 MATH 切片各采 256 条，`pass@256 97.7%/72.0%` 是有正确候选的覆盖，`PassRatio@256 48.2%/7.9%` 是同池正确样本率。摘要中的首答 `49.5%/7.9%` 也不是免费的 oracle selector。§§3–4、Tables 1–3 固定小训练规模对照真实与合成问题并扩大合成池，含教师生成与审题；论文给出的较强一次结果依赖具体过滤与合成协议。题族迁移与匈牙利高中数学切片证据小，不能视作所有难度无饱和、去污染证明或固定算力对照。与上项共享 Ch20 已有覆盖的预算分离，不合并训练结论。

### [Metric-aware LLM inference](https://arxiv.org/html/2403.04182v1)

§§2–3 / Table 1：目标是最小期望误差/最大期望指标，不是把模型自己的一次随机样本当决策。用估计分布时，平方误差取期望、绝对误差取中位数；QA F1 在有限候选上选对伪真值样本平均 F1 最大的一项。Table 2/3 的 FLAN-T5 数值相似度、评论标量和 TriviaQA 对照支持特定指标下减少不必要的取样误差；估计/候选覆盖、温度、每题更多序列与成对指标成本仍影响收益。不能把模型分布下的 Bayes act 称真实分布最优，不建议所有开放生成统一用此解码。

### [Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference](https://arxiv.org/html/2403.04132v1)

[2023 年的平台公告](https://www.lmsys.org/blog/2023-05-03-arena/)和[03-01 的运行政策](https://www.lmsys.org/blog/2024-03-01-policy/)证明 live 配对已公开；本日只收方法与测量正文的增量，不称新平台 release。v1 §§3–5 报告匿名人类配对、按 pair 显示概率逆权重拟合 uniform-pair estimand、bootstrap/稳健协方差；§7 在 213,576 个历史相关有效投票的回放估 BT 系数，用联合区间而不是单一分数表排列，Fig. 7 的抽样是有限比较。Tables 3–4 在两组模型比较中显示众包专家协议并不恒等，偏好、人群与真值不同，随机 pair 更不自动纠正自选用户或 prompt 漂移。Ch66 已保存比较图、人口、偏好异质性和区间这几个验证面。本窗只用 v1 原测量，不用今天排行榜。

### [Guiding Enumerative Program Synthesis with Large Language Models](https://arxiv.org/html/2403.03997v1)

§§5–7 / Table 1 把模型输出当 weighted grammar 及候选顺序，iLLM-synth 用枚举中间反馈修订优先级，求解器仍核验 SyGuS 的形式规范。在有预算上限的多个 SyGuS 类别对比一回 GPT‑3.5、枚举与联合搜索，含非确定运行三次；优势会随文法支持、时限与提示效果变化。目的是收敛较好的正式候选，不是让语言模型代替题定正确性判据或作为不受限执行入口。

### [Inference via Interpolation: Contrastive Representations Provably Enable Planning and Inference](https://arxiv.org/html/2403.04082v1)

§3.1 要求时序对比编码的边缘近似各向同性 Gaussian，理想 symmetrized InfoNCE 能恢复所定义的未来占用密度比；§4 在 Markov 链下得到对起终点条件化的 Gaussian waypoint posterior，特殊情形才是表示间插值。§5 的模拟迷宫和仿真开门要额外有控制器消费 waypoint，密度闭合定理不证明有限 encoder 已学准确、更不证明任一最大后验 waypoint 可达或真实机器人安全。只保 latent 提案与执行层的分离，不把近似当物理模型保证。

### [DNAct: Diffusion Guided Multi-Task 3D Policy Learning](https://arxiv.org/html/2403.04115v1)

§III 用视觉教师与 NeRF 预训三维语义特征，再对语言条件的 action 序列用扩散重建提供多模态动作训练信号。§IV/Fig. 5 与 ablation 表含 10 个 RLBench、三个 seed、无/替代训练目标和 5 个实机任务演示。局部差额支持「表示初始化和动作分布训练应各自验」，不把相机采样、任务、预训练成本、模型或硬件混为同一变量。较少示范不保证任意任务/实体迁移，仍需独立控制与安全边界。

### [Exploring LLM-based Agents for Root Cause Analysis](https://arxiv.org/html/2403.04123v1)

§§5–7 用 GPT‑4‑8k，随机取 500 个测试事件，在历史事件检索和 CoT/ReAct 对照中加历史讨论并未显著改善主要结果。作者小批人工判断显示事实错误、正确率与同报告词重合不同；含专用诊断工具的 Microsoft 团队案例能验证部分症状，复杂情形仍会因多步骤状态或未完成证据而失败。日志/指标的事实权限、工具可见性与事后根因标签必须区分；没有对所有生产环境复现，更不由事件相似度授权自动处置。

### [Privacy-preserving Fine-tuning of Large Language Models through Flatness](https://arxiv.org/html/2403.04124v1)

§3 把适配的扰动正则、按层选择 prefix 与辅助非 DP 参考的蒸馏分开；Tables 1–3 与 Fig. 5 比较相同作者 DP accountant 的配置及消融，受测为 BERT/RoBERTa 分类、GPT‑2 table-to-text 等。选择权重变少不减少任意训练读出的隐私费用；参考模型和选择环节是否接触相同敏感数据、邻接假设、`ε/δ` 和所有适用组合必须另外确认。作者有限效用与经验泄露评估不替代这种算账，不把保护结论外推到 LLM 服务。

### [GRAWA: Gradient-based Weighted Averaging for Distributed Training of Deep Learning Models](https://arxiv.org/html/2403.04206v1)

§§4–5 以较小梯度范数给 worker 较大中心权重，可全模型/逐层加权，worker 与中心间隔性交互。凸与非凸保证有各自假设；较小梯度本身不是平坦 basin 或 generalization 的证书。§6/Table 1–3 对 ResNet、DenseNet、PyramidNet 等 CIFAR 配置和有限最多 12 workers 做对照及规模测试，部分型号等权/其他策略更好；不证明大模型分片、非 IID 或异步通信实耗下净改善。故只记录受限替代更新规则。

### [Aligners: Decoupling LLMs and Alignment](https://arxiv.org/html/2403.04224v1)

§§2–3 / Table 1 对 `(input, original answer, edited answer)` 合成三元组训练独立改写器。相对于更新所有生成器，它允许切换判据却要把完整答案交给第二模型；生成、改写、检测和误伤都要计入。合成集效果由同类语义来源训练 inspector 及 PairRanker 双读，Big-bench Harmless 独立标签主要核对 reviewer 能否辨选而非最终改写器普遍正确。没有多基座真实安全/内容保持和总延迟的充分对照。

### [DEEP-ICL: Definition-Enriched Experts for Language Model In-Context Learning](https://arxiv.org/html/2403.04233v1)

§3 将示范提炼成可检索任务定义，再组合预训练专家适配器；需要离线专家池，非拿同一单模型凭空放大窗口。§§4–5/Tables 1–2 在有限任务和 5 至 500 条示范下，与一般 ICL 和 KD/规模基线比较，定义质量和 expert coverage 同时影响结果，不能由 3B 两角色与 13B 的结果证明参数规模不重要，亦不能把「unlimited」写成无存储、读出或持续训练瓶颈。

### [Proxy-RLHF: Decoupling Generation and Alignment in Large Language Model with Proxy](https://arxiv.org/html/2403.04283v1)

§2 让冻结 Alpaca 生成器产生候选、代理接受或拒绝该位置的 token，并用 guard 约束候选。在 §3/Fig. 2、Table 1 的 7B/HH 切片，reward model 衡量分布、GPT‑4 pairwise 评相对 SFT，具有小训练参数量的版本可接近该 RLHF 对照。排序约束、额外代理各步、拒绝次数和总服务时延仍要分别结账；使用反馈小模型不把采样保证升级，也不同于上面的生成后改写。

### [Online Adaptation of Language Models with a Memory of Amortized Contexts](https://arxiv.org/html/2403.04317v1)

§3/Alg. 1 用 amortized encoder 从新文档一次前向得到适配 modulation，再按查询通过 aggregation 网络读多份调制，适配时基座冻结；元训练本身仍要反传，作者以 backprop dropout 节省这部分内存。§4/Fig. 2/Table 2 的 GPT2‑XL、Llama‑2 7B、StreamingQA/SQuAD 等层面比较在线微调和有/无文本检索；「写一个文档的 GPU 峰值」和多文档适配计时不等全请求读取成本，事实更新还需要撤回与原来源。只保窄任务分支，不推广为外部事实 RAG 等价实现。

### [Discriminative Probing and Tuning for Text-to-Image Generation](https://arxiv.org/html/2403.04321v1)

§3 先冻 Stable Diffusion 取多层去噪中间特征，由 adapter 对全局匹配及局部 grounding 训练读出，再训练 LoRA 并可用同一 adapter 梯度校正 latent。Tables 1–4 对 SD 1.4/2.1 区分评测，并在 v2.1 比较匹配、grounding 与采样 correction 增量；CLIP/BLIP、TIFA 等非同一目标，局部对齐增强不等像素真值、人偏好或净速度提高，采样还要付额外求梯度。这是可省外部规划模块的受限替代，不提升生成器的事实权限。

### [CoTBal: Comprehensive Task Balancing for Multi-Task Visual Instruction Tuning](https://arxiv.org/html/2403.04343v1)

§3 用 one-to-all、all-to-one 对照估计跨任务帮助和被帮助，用单任务小样本到全数据的差额估难度，再加权损失。§§4–5/Tables 2–3 中七个视觉任务和独立权重的 ShareGPT，难度项可推均值但加剧失衡、某些任务较弱；过尖的温度也会伤低权重任务。每任务校准/训练、共同 token/样本权重和验证负向切片均有成本，不把既有数据池的权重写成通用规则。

### [TextMonkey: An OCR-Free Large Multimodal Model for Understanding Document](https://arxiv.org/html/2403.04473v1)

§III 先用零初始化的 shifted-window 跨 tile 层让高分辨率下原 Qwen‑VL 视觉特征较平稳地发生交互，再从相似度筛出代表 token 作为 resampler 查询，并从未先删尽的视觉表示聚合。§IV Tables VI–VIII 有零初始化、无 token filter、直接删与保 resampler 对照；强项是密文本，直接放大极小图可不改善。对照准确率含「回复包含真值」和其他表内指标，非真实 OCR 字段级全对；无时延与资源同口径，不能由 token 少断言部署更快。

### [Where does In-context Translation Happen in Large Language Models](https://arxiv.org/html/2403.04510v1)

§§2–5 Figs. 2–4 以英法翻译对 GPTNeo/BLOOM/Llama/Llama-chat 做从不同层起遮蔽 instructions/examples 与源语输入的干预。部分模型中早期示范依赖较强，后段去掉示范注意仍能做任务，input 依赖不是同一件事。45% 是报出的特定层、五示范配置计算估计，不是整条 serving 实测，亦不保证结构因果定位、自然长度任务或其他 prompt 上可移层/删 cache。

### [CLIP the Bias: How Useful is Balancing Data in Multimodal Learning?](https://arxiv.org/html/2403.04547v1)

§§4–5 把表示偏差与职业等条件的关联偏差分开，M4 利用一/二阶约束改训前采样。Figs. 2–6 比较阶段先后、代理属性和 downstream 分类/检索，短干预较容易改代表性，关联偏差不必同幅；数据与模型换到过滤 WebLI/SigLIP 的 Table 3 又可能使分类和检索同升。代理标签、人口和训练阶段决定读数，保留检索回退和筛样/重训代价；不由这组群体标签签发普遍公平。

### [Yi: Open Foundation Models by 01.AI](https://arxiv.org/html/2403.04652v1)

[原作者 release log](https://github.com/01-ai/Yi)已明确 base 与长上下文相关工件早于 03-08，03-08 单列 Tech Report。v1 §2.1 交代 3.1T 语料级联去重/过滤，§§3.1、6.2.2/Fig. 5 对少于 10K 人工精修 SFT 与 UltraChat 两个质量版本比较，§7.1 的 200K 延长只核 needle 及有限短任务；§7.3 的 6B→9B 续训含个别任务退步。人工内容选择、数据与来源、训练 recipe 都变，不用产品分数识别所有增益由数据导致。Ch29 已解释少量高质量监督的适用条件，故不写模型履历。

### [PixArt-Σ: Weak-to-Strong Training of Diffusion Transformer for 4K Text-to-Image Generation](https://arxiv.org/html/2403.04692v1)

§§3.2–3.3 / Fig. 7–8 区分 VAE 迁移和 resolution curriculum，DiT 保留 query 的空间细粒度，仅对同一步 K/V 作空间压缩。这不是跨生成步保留过去 token 的 AR KV 技术。§§4–5/Table 3 在部分设置比较压缩比、位置与效果，作者还同时改善数据与 captions；4K 示例与计时不证明同预算图像质量或空间压缩单因果。报告保留高分辨率条件的空间计算边界，不推广某一配置。

### [Fact-Checking the Output of Large Language Models via Token-Level Uncertainty Quantification](https://arxiv.org/html/2403.04696v1)

§§3–4 拆为 atomic claims，在 token 词义和给定 claim 中的取值之间做条件化，避免高熵主要反映可替换词语或模型想说另件事。§§5–6/Tables 1–3 用 biography 的自动 FactScore 与部分人评比较 ROC-AUC，低资源/只见有限 API 概率有衰减；需要 claim 拆分和判读等外部模型。只用作核验排序的信号；模型高置信的错误或 cutoff 外事实仍需独立证据。

### [LLMs in the Imaginarium: Tool Learning through Simulated Trial and Error](https://arxiv.org/html/2403.04746v1)

§§2–4/Tables 1–3 将 LLM 提出的使用场景和实际执行反馈分开，分短记忆累计本轮失败和长记忆收集可复用例子，再作 ICL 或 SFT；固定有限 ToolBench API 集和 Llama‑2/Mistral 对照含移除反馈、记忆与 replay。误差按选择、参数、格式划分；执行成功只证明某次工具调用可运行，动态数据无稳定端到端 ground truth，部分替代 API 也未必是错误。使用与回归成本包含反馈调用和检查，不据此启用任何不受控真实行动。

### [ChipNeMo: Domain-Adapted LLMs for Chip Design](https://arxiv.org/html/2311.00176v4)

原家族 [v3](https://arxiv.org/html/2311.00176v3) 已有 DAPT、domain tokenizer、SFT、按 RAG 命中分组，以及通用 Llama 2 70B 对照。v4 §§3.2–3.7/Figs. 5、7–10 的增量是域适配的 ChipNeMo-70B-SFT/Steer；内部评审中工程问答和部分脚本有优势，bug summarization 的三个任务上 GPT‑4 仍较强。Table 1 的 A100 小时与 Llama 2 从头训练估算并非等质量和实时成本对照；不同基座、训练数据及后训练的差额不能从整组结果剥离。只记新增的适配模型比较，不搬 v1 首公开。

### [Can LLMs Follow Simple Rules?](https://arxiv.org/html/2311.04235v2)

相比[先前规则评测](https://arxiv.org/html/2311.04235v1)，v2 §3 与 §4.1–4.2/Figs. 3–5 修订部分测试集（保留必须做/禁止做两面）并加入同族 base/chat/IT 与常见 benchmark 关联：Llama‑2 与 Gemma 的特定对齐版本对独立规则集均可退步，基础成绩无直接替代关系。只据受测两家模型与给定规则语义作反例；oracle best-of-N 不能上线，编程判据也不代表现实安全。不采用攻击构造或复现细节。

### [Enhancing Large Language Models Against Inductive Instructions with Dual-critique Prompting](https://arxiv.org/html/2305.13733v2)

原 [v1](https://arxiv.org/html/2305.13733v1) §5.1/Table 7 已有一位标注者和证据辅助的自动／人工一致性对照。v2 §§3.4、4.2.2–4.2.4/Table 1 用三位标注者和 30 条单前提、10 条多前提切片，分别比较事实核验和完成正当任务的评分。只记录复核人口及评分协议的差额；自动评价与人评接近不代表模型回答为真，也不证明防护可靠。

### [llama.cpp：共享词表权重、EOS 与指标修正](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-07&until=2024-03-09)

- [#5824](https://github.com/ggml-org/llama.cpp/pull/5824) 在部分加载路径让缺失输出投影的模型用已存在的 token embedding 承担输出；[#5944](https://github.com/ggml-org/llama.cpp/pull/5944) 使量化器按该 GGUF 文件实际有无输出 tensor 决定是否把共享 embedding 按输出权重量化，而不只按架构预定义表。不同模型可显式不共享，缺失也不自动认证所有文件有效。Ch12 已要求按模型配置与权重布局核实 weight tying；本实现是 load/quantize 需保持一致的历史例。
- [#5938](https://github.com/ggml-org/llama.cpp/pull/5938) 在 token/EOS 相等时直接终止，不再依赖 `slot.cache_tokens` 非空。可复用缓存的状态不能作生成生命状态的必要条件；未证明所有停止条件。Ch42 的请求状态机已把 EOS 等停止原因、提交及回收作为不同状态要求。
- [#5937](https://github.com/ggml-org/llama.cpp/pull/5937) 把进程级累计时长作为独立 Prometheus counters，`/metrics` 才显式清 scrape bucket，非指标读取不清。patch 将 metrics value 默认转浮点，加入启动时间头的实现细节需另核时钟语义；这是 exporter 当时的观察边界，不是请求 TTFT 或硬件吞吐。各 commit、北京时间和停止边界见[原始记录](../_sources/daily-20240309/DISCOVERY.md#具名按需入口)，无运行或硬件复现。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 本窗终态保留：`SRC-TENCENT-HUNYUAN` 受用户授权限制，用户明确恢复后才查其主站和不可分割材料。在 arXiv 原榜定位到 `2310.03400` 的腾讯 AI Lab 联合署名，但不能确认它与暂停材料可分，只在获得明确授权或一方署名身份与来源足以证明独立时按精确 ID 重开。指定 `SRC-OPENREVIEW` `FDruZlKWUb` 或等价同族也暂停，只有用户明确解除后按此 ID 重开。以上均不用于正面证据、Books 或覆盖断言。
- 本窗终态保留：`SRC-BYTEDANCE-SEED` 官方 2024 年筛实际可读论文 47/52、博客 2/31，停止位置和 locale 见[原始记录](../_sources/daily-20240309/DISCOVERY.md#seed-年筛)。须取得缺失条目的精确官方标题、公开日期、原文，或可限定到本日的完整历史快照；只重开本窗 Seed，不从差额推零命中。

窗外：DeepSeek-VL 的 [v1](https://arxiv.org/abs/2403.05525v1)提交为北京时间 03-09，精确 arXiv DOI 登记和官方模型工件均在 03-11；不当作本窗公开。llama.cpp [Mamba #5328](https://github.com/ggml-org/llama.cpp/pull/5328)的主支合入为北京时间 03-09，保留于对应日核查，不移已有候选。两项均不阻塞本窗。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

复核 29 个家族的日期、具体准入、版本差额、证据边界与处置；分层核查机构公告、窄主题排除及重要更新信号。R2I 有早期同核心会议原件，未重复计入。ChipNeMo 与 Dual-critique 的早稿已包含部分对照，终审只保留 v4 的域适配 70B 与 v2 的重做评价，不把旧方法当新增。Ch81 已由未写该书稿段落的 `mar09` 对照原文及前后段落完成写后复核。V3 和修改范围内空白检查通过；未运行代码或复现实验。
