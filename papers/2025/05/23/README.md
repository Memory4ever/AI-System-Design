# Daily Research — 2025-05-23

**规范：** V3
**窗口：** 2025-05-22 ～ 2025-05-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T13:30:00+08:00

## 1. 结论

本日的三个关键区分：受限 Attention 的渐近复杂度不直接产生 GPU 加速；SSM 树验证必须维护祖先路径各自的递归语义；双向扩散模型中已经填好的 token 也不自动拥有可精确复用的 KV。另一组证据限定了规模迁移、缓存压缩和平台功能发布的适用边界。以下仅采用原作者理论、实验证据或公开接口，不认领独立复现、未披露模型机制或生产 SLO。

§3 保留 41 个唯一家族；原有作者审阅经独立复核后，定点补入四条在旧排除理由中漏看的设计差额，并已独立读回。181/50/18 是三组重叠检索提示，不是当日贡献数。五项已有 Books 覆盖，无需改书。不确定日期和必要原件在 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research、Responses API 具名公告及社区首帖、SDK 1.79–1.81 界；[原字段](../_sources/daily-20250523/SOURCES.md#机构和显式触发原件) | 已检查 | 只确认公开公告/客户端事件；首次部署时间不明 |
| SRC-ANTHROPIC | Research、Claude 4 主站/同族部署防护/官方 X 与云平台日期 | 受阻 | 原页面历史实际公开日未闭合；后窗帖不替代主站 |
| SRC-GOOGLE-AI | DeepMind Research、Google Publications 5 月 21–23 定点，核 I/O 原始发布及 Claude 4 伙伴披露 | 已检查 | 历史索引有界；指定原件不查 |
| SRC-META-AI | Meta Research / FAIR 5 月 21–23 模型机制及源站题名检索 | 受阻 | 索引并非历史日公告 |
| SRC-QWEN | Qwen 博客第 2–3 页，Qwen3 与具名 05-22 版本串、Model Studio 发布序列 | 已检查 | 版本字符串不等于公开日 |
| SRC-DEEPSEEK | 主页 Research 与 API News，03-25 到 05-28 相关切片 | 已检查 | 未见窗内机制披露 |
| SRC-MOONSHOT | Kimi Platform Blog 与官方 GitHub，05-21～23 研究项目切片 | 受阻 | 可恢复目录无当月条目；历史索引不全 |
| SRC-TENCENT-HUNYUAN | 按用户明确要求不访问、不查询或找替代 | 受阻 | 用户范围限制，不是零命中 |
| SRC-ZAI | 官网 Research「全部」、时间排序与发布说明，补机构库日期查询 | 受阻 | 早期论文日期归档不可据当前目录完整还原 |
| SRC-BYTEDANCE-SEED | Research/论文目录、模型组合及 Seed-Coder 作者页；MMaDA 同家族作者材料 | 已检查 | MMaDA 制品不单计；不扫暂缓领域 |
| SRC-BAIDU-ERNIE | ERNIE 中文博客与 PaddlePaddle/ERNIE 05-21～23 模型/权重/技术报告切片 | 受阻 | 不完整历史目录 |
| SRC-XIAOMI-MIMO | MiMo 官网与作者库，05-12 与 05-30 具名条目分界 | 已检查 | 未见窗内新机制 |
| SRC-MINIMAX | 国际、中文、Agent Tech Blog 与机构库日期定点 | 受阻 | 现有入口不足以证明五月完整历史 |
| SRC-ARXIV | CL/LG/AI、CV/RO、DC/AR/PL/OS/PF/IR/MA 三组主题，DataCite 定限及官方列表查漏；[查询与停点](../_sources/daily-20250523/SOURCES.md#arxiv-发现范围和停止位置) | 受阻 | Export API rate limit，组合日期可解决多数拟入选；具体跨日项见 §5 |
| SRC-OPENREVIEW | 不查指定 Google 原件，不由本窗临时扩展会议范围 | 未触发 | 用户停止项不作替代检索 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Out-of-Distribution Generalization of In-Context Learning](https://arxiv.org/pdf/2505.14808v1) | 2025-05-22 | 用任务协方差子空间角度、覆盖张成空间与 prompt 长度拆出 ICL 泛化反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：线性回归条件不应外推为通用模型充分条件 |
| [Subquadratic Algorithms and Hardness for Attention with Any Temperature](https://arxiv.org/html/2505.14840v1) | 2025-05-22 | 将常数维/秩的任意温度近似与维数增长后的条件下界区分；2 + 2 + 3 = 7 | 深入完成 | 仅报告：低维理论与现有 GPU 分块、稀疏或 IO 复杂度结论独立 |
| [STree: Speculative Tree Decoding for Hybrid State-Space Models](https://arxiv.org/html/2505.14969v1) | 2025-05-22 | 以祖先依赖上的组合递归处理 packed tree，而非复制整棵树的每条链；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#hybrid-recurrent-state-不能只移动-kv-pointer-回滚) |
| [Short-Range Dependency Effects on Transformer Instability and a Decomposed Attention Solution](https://arxiv.org/html/2505.15548v1) | 2025-05-22 | 把密集局部依赖造成的 logit 增长从整体训练不稳定中拆出来；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者受限机制假说与对照，不替通用训练稳定性诊断 |
| [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/html/2505.15659v1) | 2025-05-22 | 把动作监督和未来 latent 对齐拆开，使无动作标签视频参与后者；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#future-to-action-通路要验证因果使用而非只看联合生成) |
| [dKV-Cache: The Cache for Diffusion Language Models](https://arxiv.org/html/2505.15781v1) | 2025-05-22 | 基于填充状态与延后一轮的 cache admission，量化不同刷新制度的质量和费用；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#双向生成中的-cache-是可变状态不是只读前缀) |
| [MMaDA: Multimodal Large Diffusion Language Models](https://arxiv.org/pdf/2505.15809v1) | 2025-05-22 | 统一离散 mask 目标后，用可评价的 masked likelihood 近似衔接跨模态 RL；2 + 2 + 3 = 7 | 深入完成 | 仅报告：任务、调度和 tokenizer 并未消失，不能采用更强的目标等价 |
| [Balanced and Elastic End-to-end Training of Dynamic LLMs](https://arxiv.org/html/2505.14864v1) | 2025-05-22 | 把动态稀疏的理论省工转为 PP 可执行重划分或释放 worker 的判据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同稀疏策略有不同适配增益 |
| [Polar Sparsity: High Throughput Batched LLM Inferencing with Scalable Contextual Sparsity](https://arxiv.org/html/2505.14884v1) | 2025-05-22 | large batch 时从请求间 MLP 激活并集转向稳定的 KV head/group 选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限制在已测密度、模型和生成负载 |
| [Scaling Diffusion Transformers Efficiently via μP](https://arxiv.org/pdf/2505.15270v1) | 2025-05-22 | 按 DiT 条件融合/调制算子检查 maximal-update 参数化并实测代理到目标规模迁移；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#architecture-变化后maximal-update-scaling-也必须重推) |
| [SpanTrain](https://arxiv.org/html/2505.15536v1) | 2025-05-22 | 跨域 PP 结合异构分组与 stage 内动态拆/聚 micro-batch；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨地域链路的特定分组和变化条件 |
| [Efficient and Direct Duplex Modeling for Speech-to-Speech Language Model](https://arxiv.org/html/2505.15670v1) | 2025-05-22 | 将连续听取的 streaming encoder 与 codec 生成通道拆开学习，再融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成对话对照，非实时服务安全或可用性证明 |
| [Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space](https://arxiv.org/html/2505.15778v1) | 2025-05-22 | 把分布加权的词表向量作为推理步输入，而非每步离散采一个 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型内连续插值不是独立搜索多条分支 |
| [BanditSpec: Adaptive Speculative Decoding via Bandit Algorithms](https://arxiv.org/html/2505.15141v1) | 2025-05-22 | 以每轮接受 token 为在线反馈选 draft model/长度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论调用次数、实测吞吐和真实流量调度分开 |
| [GUI-G1: Understanding R1-Zero-Like Training for Visual Grounding in GUI Agents](https://arxiv.org/html/2505.15810v1) | 2025-05-22 | 识别较长推理与按命中奖励可使 localization 变差，分模板、奖励和梯度权重验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态定位分数与执行权限、真实 UI 任务分开 |
| [Responses API：开发者社区功能公告](https://community.openai.com/t/1266973.json) | 2025-05-22 | 公开把远端工具、跨轮不透明推理项、后台执行和可见摘要拆作不同接口义务；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#可展示的历史与不可重建的续做状态) |
| [Scaling Reasoning, Losing Control](https://arxiv.org/html/2505.14810v1) | 2025-05-22 | 同数学任务把可核约束的合规率与正确率同时测量，暴露单优化 reasoning 的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合规约束及选题分布与实际执行 policy 不同 |
| [Tracing Multilingual Factual Knowledge Acquisition in Pretraining](https://arxiv.org/html/2505.14824v1) | 2025-05-22 | 分解知识累积中的语料频次与早期跨语迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型的语料与 checkpoint 对照 |
| [FisherSFT: Data-Efficient Supervised Fine-Tuning of Language Models Using Information Gain](https://arxiv.org/html/2505.14826v1) | 2025-05-22 | 用冻结表示下词元级信息量选择互补 SFT 样本，而非只挑单例困难度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 Fisher 代理，不能替代留出质量 |
| [Too Long, Didn’t Model](https://arxiv.org/html/2505.14925v1) | 2025-05-22 | 长文理解分解为叙事状态、摘要与时间，反驳大可接受窗口即完整跟踪；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小说样本及模型评估范围限定 |
| [Pass@K Policy Optimization: Solving Harder Reinforcement Learning Problems](https://arxiv.org/html/2505.15201v1) | 2025-05-22 | 从 k 个候选至少一次成功反推组内目标，区分部署 k 和优化 k；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有可信二值验证和固定预算才有可比语义 |
| [Generalised Probabilistic Modelling and Improved Uncertainty Estimation in Comparative LLM-as-a-judge](https://arxiv.org/html/2505.15240v1) | 2025-05-22 | 区分排名不确定与下一比较的增量价值，用后验重排风险节省评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Laplace 校准、判断者偏差和实际比较预算分别验证 |
| [FlowKV: Enhancing Multi-Turn Conversational Coherence in LLMs via Isolated Key-Value Cache Management](https://arxiv.org/html/2505.15347v1) | 2025-05-22 | 将新 turn 的压缩与已压缩历史重读拆分，减小反复淘汰；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分段保留需要说明历史总容量与质量反侧 |
| [Accelerating Autoregressive Speech Synthesis Inference With Speech Speculative Decoding](https://arxiv.org/html/2505.15380v1) | 2025-05-22 | 在 speech token 上把同 target 验证路径与声音质量评价接起来；2 + 2 + 2 = 6 | 标准完成 | 仅报告：WER/听感与时延都须核，不从 LLM 转用同评价合同 |
| [How Should We Enhance the Safety of Large Reasoning Models: An Empirical Study](https://arxiv.org/html/2505.15404v1) | 2025-05-22 | 对齐数据须分别验防护输出和过拒绝，长安全解释未必必要；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测防护与效用证据，不推真实部署安全 |
| [World Models as Reference Trajectories for Rapid Motor Adaptation](https://arxiv.org/html/2505.15589v1) | 2025-05-22 | 固定名义策略，以学得的参考未来轨迹为轻量反馈控制提供误差信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：连续控制仿真不代替真机安全验证 |
| [Exploring the Limits of Vision-Language-Action Manipulations in Cross-task Generalization](https://arxiv.org/html/2505.15660v1) | 2025-05-22 | 将 unseen 操作任务和已见任务的变化分开，比较按动力学选示范；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限动作分布迁移并非开放域泛化 |
| [VerifyBench: Benchmarking Reference-based Reward Systems for Large Language Models](https://arxiv.org/html/2505.15801v1) | 2025-05-22 | 用人工标签及歧义切片区分正确性校验与常见 preference 打分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：难切片有选择机制，不能当线上错误率 |
| [The Atlas of In-Context Learning](https://arxiv.org/html/2505.15807v1) | 2025-05-22 | 从 Attribution 到 head 干预区分临时检索与参数知识的使用路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定人口下的局部因果证据，不当溯源凭证 |
| [Meta-Design Matters: A Self-Design Multi-Agent System](https://arxiv.org/html/2505.14996v1) | 2025-05-22 | 由每问题推理时生成、审查和重选协作拓扑，替代固定团队或验证集拟合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设计者评分、总调用与真实验收分账 |
| [One-Layer Transformers are Provably Optimal for In-context Reasoning and Distributional Association Learning in Next-Token Prediction Tasks](https://arxiv.org/html/2505.15009v1) | 2025-05-22 | 在可控 trigger 生成分布里分离 ICL rule 与统计关联；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限参数化与数据生成假设 |
| [Lost in Benchmarks? Rethinking Large Language Model Benchmarking with Item Response Theory](https://arxiv.org/html/2505.15055v1) | 2025-05-22 | 按题目难度、辨别度估计能力并留出检查，而不只看全量平均；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标尺受模型人口和题库约束 |
| [An Empirical Study on Reinforcement Learning for Reasoning-Search Interleaved LLM Agents](https://arxiv.org/html/2505.15117v1) | 2025-05-22 | 分开实证训练检索质量与部署换检索器的迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定检索语料和代价条件 |
| [The Unreasonable Effectiveness of Entropy Minimization in LLM Reasoning](https://arxiv.org/html/2505.15134v1) | 2025-05-22 | 对照训练与解码的低熵代理，暴露对基础模型校准的依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：信心与真实性不可互换 |
| [LiveVLM: Efficient Online Video Understanding via Streaming-Oriented KV Cache and Retrieval](https://arxiv.org/html/2505.15269v1) | 2025-05-22 | 把视频到达时的片段写入压缩和问题到来时的读取选择分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：帧序列和问题分布限定 |
| [Learn to Reason Efficiently with Adaptive Length-based Reward Shaping](https://arxiv.org/html/2505.15612v1) | 2025-05-22 | 区分硬截断与难度自适应长度奖励，量化难题的不成比例代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练长度反馈不等任何请求的推理预算 |
| [VARD: Efficient and Dense Fine-Tuning for Diffusion Models with Value-based RL](https://arxiv.org/html/2505.15791v1) | 2025-05-22 | 用学习的中间去噪 value 代理稀疏末端奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理值与真实偏好必须分开验证 |
| [Understanding 6G through Language Models: A Case Study on LLM-aided Structured Entity Extraction in Telecom Domain](https://arxiv.org/html/2505.14906v1) | 2025-05-22 | 固定 schema 下复用编码和分阶段解码，可独立批处理属性槽；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定 schema 的可验证执行替代，不推广到开放结构 |
| [MonoSplat: Generalizable 3D Gaussian Splatting from Monocular Depth Foundation Models](https://arxiv.org/html/2505.15185v1) | 2025-05-22 | 固定单目先验与可学习的跨视角聚合分工，并实测其迁移边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 的局部表示证据，不是环境转移 |
| [Parameter-Efficient Fine-Tuning of Multispectral Foundation Models for Hyperspectral Image Classification](https://arxiv.org/html/2505.15334v1) | 2025-05-22 | 针对 Kronecker 两因子解耦学习率，最优比随结构和数据改变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch30 的局部调参反例，不迁移到 LLM 常数 |
| [PhysicsArena: The First Multimodal Physics Reasoning Benchmark Exploring Variable, Process, and Solution Dimensions](https://arxiv.org/html/2505.15472v1) | 2025-05-22 | 局部视觉 grounding、过程和终答的排名会分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单题域及同一 judge 的分诊，不引入 AI for Science |

## 4. 证据与知识整合

对性能数字仅采用正文所载的模型、workload 和配置；未披露字段为 Not Disclosed，未核实字段不作假定，纯理论硬件配置不适用。

### [Out-of-Distribution Generalization of In-Context Learning](https://arxiv.org/pdf/2505.14808v1)

精确 v1 PDF §§2–4、Prop. 1、Thm. 1–2、图 2–3。线性 regression 任务及单层 linear attention 下，旋转低秩任务协方差的主子空间会提高测试风险，不能只给更多同分布示例解决；Thm. 2 在多子空间训练时约束张成范围中的新任务，并依赖上下文长度。GPT-2 是受控合成数据的经验补证，图中的 prompt 长度收益不是常规 LLM 或任意 OOD 保证。报告保留“新组合”与“新方向”的差别，不把它移植成未经验证的 LoRA 适配承诺。

### [Subquadratic Algorithms and Hardness for Attention with Any Temperature](https://arxiv.org/html/2505.14840v1)

v1 Def. 1.1、Thm. 1.3–1.6、§3.2、Lemma 3.13 及表 1。逐行估计最高内积，在与最大项相关的区间近似指数，再用低维 range sum 算 softmax 的加权分子与分母：定维时含误差参数和幅度的 polylog，主体为 \(n^{2-1/d}\)；低秩条件另有 \(nd\) 成本。SETH 下增长到文中所述超常数维、允许 \(B=\mathrm{poly}(n)\) 的最坏案例仍近二次，并不反对在实际固定工作负载用近似核。Ch14 的分块/IO 优化不承诺消掉全 Attention 计算，此理论补的是不同问题的上/下界，不拿作新的 kernel、训练时长或质量预算。

### [STree: Speculative Tree Decoding for Hybrid State-Space Models](https://arxiv.org/html/2505.14969v1)

v1 §§3–5、表 1–2。按祖先依赖组合选择性转移，祖先不同就不能复用被覆盖的循环 state；用 packed tree 表达共前缀，回退通过 activation replay 随同一接受路径，而非切一个 attention KV pointer。单 RTX 3090 24GB；表 1 对比复制路径后运行 fused selective scan，宽 4/5、深 16 时后者 OOM，不能给出同资源速度倍率。表 2 的 Mamba2InLlama-8B 50% 混合结构与两层 draft，在 MT-Bench/HumanEval/GSM8K、生成 1024 token、温度 0/1 下，以静态树+MSS 对比单链，变化不只在 kernel。任务结果不认证一般抽样分布、任意 state algebra 或不同并发。Ch48 已写明 snapshot、因子式重构与 KV/recurrent/output 原子边界；不把不同代际 W–Y 路径说成同一实现。

### [Short-Range Dependency Effects on Transformer Instability and a Decomposed Attention Solution](https://arxiv.org/html/2505.15548v1)

v1 图 2–4 与 LS-attention 的训练/延迟实验。稠密局部依赖任务用全局权重拟合时，受限 logit 维数要同时分配局部的大注意力质量和压制大量远处项；窗口版仍会增大 logits，但在合成 Adam 100K 步、Q/K 维数 25、窗口 50 中增长更慢。6.5M 左右 GPT-2 型模型以 FlashAttention2 的 MHSA 和稳定化方案为对照，保持每 batch \(2^{19}\) tokens，减少 head 的配置提高 FFN 维保持参数量相近；没有同规模之外证据支持所有训练 loss spike，也不能以局部注意力替代跨远程依赖。

### [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/html/2505.15659v1)

v1 §§3–5、表 1–2、图 6/8；[作者说明](https://research.nvidia.com/labs/gear/flare/)交叉核对。机器人数据流保留 action flow-matching；无动作标签的第一视角人类演示只给未来观测 embedding 的 auxiliary loss。部署不运行未来观测 target encoder，不等于真实未来已可见，也未验证 policy 必然因果采用每个 future token。RoboCasa/GR-1 模仿实验、目标 encoder 消融及少量真机物品给出有限反事实，预训练、控制器、形态和样本不应混归辅助目标。Ch26 已将“把未来预测训练为信息”与“决策因果使用、真实闭环纠错及执行权限”分别验收；本项不作动作安全证明。

### [dKV-Cache: The Cache for Diffusion Language Models](https://arxiv.org/html/2505.15781v1)

v1 §§3–4、表 1、附录配置。解出的 token 刚从 mask 变实值，其旧 KV 不是这个新 token 的状态；推迟到重算后才放入可复用集合。即便 token identity 保持，双向表示仍会受别处去噪影响。Decode 重算 unresolved 和较近状态并周期刷新；Greedy 用受限更新集合加更频繁刷新降低复杂度，代价是质量/速度不是单调。表 1 LLaDA-8B-Instruct zero-shot，对照不同更新方式，Decode/Greedy 的刷新间隔为 8/2，不能把最长配置峰值归为同质量 AR 提速。Ch24 已明确“可变双向状态 ≠ 只追加精确前缀”，并写 cache timestep/mask/version 与 dense refresh 回退。

### [MMaDA: Multimodal Large Diffusion Language Models](https://arxiv.org/pdf/2505.15809v1)

精确 v1 PDF §§2.1–2.3、Alg. 1、§§3–4、表 1–4。[作者库](https://github.com/Gen-Verse/MMaDA)公告同家族。文字使用 LLaDA tokenizer、图像使用 Show-o/MAGVIT-v2 量化器（512²→1024 tokens）；统一的是 discrete mask predictor 和 masked CE，不是去掉所有 modality-specific codec。UniGRPO 对冻结的一组生成响应重新 mask，在 masked token 的 likelihood 近似上使用 group advantage、clipping、KL 及分任务奖励；不是 AR chain-rule likelihood，也不认证完整去噪采样轨迹的无偏目标。文本按块、图像采用单块 cosine 与 CFG，不能从同 backbone 推出同延迟。64×A100 80GB、global batch 1,280 的训练结果受教师数据和多阶段优化影响，表 4 MATH 36.0 高于 LLaDA 27.3，仍低于 Qwen2-7B 的 43.5；TruthfulQA 也低于 LLaDA。报告记录可行性，不能按不同 model/data/train budget 的对照把质量归到单项奖励或统一范式；历史源码与训练复现未核。

### [Balanced and Elastic End-to-end Training of Dynamic LLMs](https://arxiv.org/html/2505.14864v1)

v1 §§3–5、图 2。层冻结/稀疏后，节省 FLOPs 不足以保证 PP 速度，慢阶段仍决定流水。DynMo profile 层负载后重划流水 stage，必要时把工作装入更少卡释放资源；搬迁模型和训练状态仍需付费。Megatron-LM／DeepSpeed 的比较包含不同动态训练方式，MoE 与更强 workload 漂移时的收益不同，不当作异构集群或任意 pipeline 重分片上限。

### [Polar Sparsity: High Throughput Batched LLM Inferencing with Scalable Contextual Sparsity](https://arxiv.org/html/2505.14884v1)

v1 §§3–6、表 2、图 5–6。MLP 的活跃通道并集随 batch 接近 dense；受测 attention head/group 选择较稳定，故按层类型和形状切换 sparse kernel。在 DGX A100 80GB 的 batch sweep（最大到 512，实际受模型容量限制）中，OPT 长度 1920、LLaMA-2 3968、LLaMA-3 8192 分开量解码吞吐。图 5 按 50%/30% density，图 6 的 LLaMA-3.1-70B 固定 attention density 为 62.5%；小 batch 收益有限。该受测形状不等多租户尾延迟或任意输入可剔除 head。

### [Scaling Diffusion Transformers Efficiently via μP](https://arxiv.org/pdf/2505.15270v1)

v1 §§3–5、图 1/5、附录 E.4。DiT、U-ViT、PixArt-α 与 MMDiT 的条件模块在各自尺度条件下可复用基本 μP 形式；代理规模上选学习率等再验证目标曲线。18B 案例在内部 820M 图文、256²、AdamW、batch 4096/200K 步实验；0.18B 的 80 个候选和更长复核仍付成本。E.4 的 14.5% 是相对一轮 full pretraining，约 3% 是相对专家搜索总费，不互换。最优 proxy 大小未判定，宽度外的结构变化仍需重推。Ch28 已有结构变动、坐标检查和小规模 sweep 失配回退；不把此例泛化为所有 DiT 不用调参。

### [SpanTrain](https://arxiv.org/html/2505.15536v1)

精确 v1 标题为 SpanTrain，并非当前注册库题名 DeepCEE。v1 §§3–5、图 8–10：按 GPU 算力和链路分组，运行监视器切换前反向缓存的跨阶段聚合/重切。在 10 台 RTX 4090/3090/3080 主机、100 Mbps/1 Gbps 非对称或 500 Mbps 同速仿设中测试 GPT-2/BERT-small、输入 32×512，比较 DDP/FSDP、DeepSpeed、GPipe 等。乱序 F/B 改变新鲜权重与 step 对齐；图 10 用质量目标计时，BERT-small/GPT-2 以 BLEU 为终止条件。迭代吞吐提高却需要更多步达到目标质量，不能拿规划消泡或单步加速替代收敛及跨域总时间。

### [Efficient and Direct Duplex Modeling for Speech-to-Speech Language Model](https://arxiv.org/html/2505.15670v1)

v1 §§2–5、表 2–3。模型发声时，streaming speech encoder 仍持续接收用户帧，低码率 codec 与听取路径融合，不必等用户轮次结束。TinyLlama 驱动模型对比 Moshi 与金标转写级联；Impatient 合成切片专量用户打断助手，表 2 中的成功率/延迟不是 UltraChat 或总体指标。训练数据、模型、codec 均不同，非单组件等预算归因。未观测真实噪声/网络与设备的抢占尾延迟，不以此改变运行时 interrupt/commit 权责。

### [Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space](https://arxiv.org/html/2505.15778v1)

v1 §§3–4、表 1、附录 Limitations。用本步候选词分布加权 lookup 后的表示作为下一步输入；下游 MLP/attention 非线性使一次混合不等于多个分支分别展开再集成。数学/代码若按模型、推理模式和最大预算比较，作者报告局部 pass@1/长度改善；温度、停止策略和 soft embedding 的计算同时影响。非认知理论证明，不从短 token 序列推出固定吞吐、误差或任意模型无须校准。

### [BanditSpec: Adaptive Speculative Decoding via Bandit Algorithms](https://arxiv.org/html/2505.15141v1)

v1 §§3–6、算法 3：在线状态由本轮选择的 drafter/长度和实际接受并产出的 token 更新，不采集每轮秒数为反馈。理论停止时间是到 EOS 所需的 SpecDecSub 调用轮数，吞吐是表 1 的另一项实验度量。固定配置和配置池对照展示局部适应，不认证排队、并发或跨设备成本；选择执行配置也不让 drafter 获得验证权限。

### [GUI-G1: Understanding R1-Zero-Like Training for Visual Grounding in GUI Agents](https://arxiv.org/html/2505.15810v1)

v1 §§2–4、表 3–5 与 Limitations。按长度分组观察过长解释未改善同图 grounding，hit 奖励允许预测过大的 box，按困难度/长度校正的 RL 加上反侧 ablation。作者 Qwen2.5-VL-3B/17K 对照在 ScreenSpot 和 ScreenSpot-Pro 上有不同增益，不能把跨模型训练配比差都归单项 reward。静态 click target 预测不证明跨步骤 Agent 成功率，也不赋予执行或安全权限。

### [Responses API：开发者社区功能公告](https://community.openai.com/t/1266973.json)

仅按社区首帖的 05-21T16:29:40.916Z 归本窗，研究命题再由[官方产品博客](https://openai.com/index/new-tools-and-features-in-the-responses-api/)核对；不把其 May 21 日期级字段或 API 最早部署归到窗口。公开接口将远端 MCP 工具能力、o3/o4-mini 在工具回合间重用的 opaque reasoning items、可展示摘要，以及后台异步任务与轮询/恢复 stream 分开。ZDR 合格客户可带回 encrypted reasoning items；此条件不能自动扩给 background execution 或第三方服务，结构化摘要也不是可重建推理状态。SDK 发版不证明服务器部署。Ch84 已区分显示投影与有权限重用的 resume 状态，Ch83 也明确 MCP 连接不授工具执行权；不改书。

### [Scaling Reasoning, Losing Control](https://arxiv.org/html/2505.14810v1)

v1 §§3–4，表 3 与图 5–6。MathIF 在 GSM8K/MATH/AIME 等题上添加可检查约束，用硬/软遵从率及题目正确性同时衡量。增加约束后甚至 GSM8K 的正确性退幅可高过 AIME；生成长度分箱是条件关联，不等“更长 CoT 导致不听指令”。对长轨迹蒸馏、RL 和不同大小模型的对照不是唯一变量实验；保独立 instruction gate，不按正确率代理约束遵守。

### [Tracing Multilingual Factual Knowledge Acquisition in Pretraining](https://arxiv.org/html/2505.14824v1)

v1 §§3–6、图 5 及 §6 的跨语结果。沿 OLMo-7B 的 checkpoint 找各语言内事实覆现，并按英文/其他语种事实观察频度分组。频次高和正确提取相关，低频的跨语传播更多见于早期且有命名实体关系的约束；不同语言覆盖、模板和训练数据提及不是随机操纵，不能从共现直接推出因果迁移或模型未记得任一解释。

### [FisherSFT: Data-Efficient Supervised Fine-Tuning of Language Models Using Information Gain](https://arxiv.org/html/2505.14826v1)

v1 §§3–5、图 1–2、表 1。利用最后一层近似的多项 logistic/Fisher 衡量一组句子在 token 方向的统计信息，比较均匀、样本密度和句向量的同规模 subsampling。合成及 word2vec 的回归误差跨 20 runs，GPT-2 的 Shakespeare 生成另外由模型 judge 比较；两类实验既不是全参数 Hessian 的恢复，也不能消除选择费用、token 长度与 judge 偏差。

### [Too Long, Didn’t Model](https://arxiv.org/html/2505.14925v1)

v1 §§2–4、表 2。40 本小说按 Gemma 2 tokenizer 长度分四档，章级结果作为同模型参照，另有乱序和随机对照。超过 64K 附近后摘要、storyworld 比时间估计退得更明显；这个界依赖 token 度量、小说、归一化指标和模型，不是默认真实上下文硬上限。需要把“召回一针”与“汇聚一致世界状态”分开验。

### [Pass@K Policy Optimization: Solving Harder Reinforcement Learning Problems](https://arxiv.org/html/2505.15201v1)

v1 §§3–5、图 2–3/8。独立生成、有二值真值时 k 次至少一次成功依赖整组，把训练采样子集重组估计相应目标；单次对错回报不等高 k 的预算收益。MATH 训练选 k=1/4/8 对照，大 k 在合适评估预算更有利但估计方差随 k 向样本池 n 靠近而增大，真值 verifier 与在线选中仍要付费。Ch33 已把固定候选预算和部署选择单列；不把 oracle pass@k 当作用户拿到正确答案概率。

### [Generalised Probabilistic Modelling and Improved Uncertainty Estimation in Comparative LLM-as-a-judge](https://arxiv.org/html/2505.15240v1)

v1 §§3–6、§8、表 1–2。拟合 pairwise preference 并估计后验不确定度，选择更可能改变排名的待比较样本；用 SummEval 等上的 Spearman、比较达到全配对 90% 相关水平所需次数（表 2）、识别好排名 AUROC 分开验。Laplace 高斯近似不能覆盖多峰错位，少问若干有偏 judge 不产生独立正确性。

### [FlowKV: Enhancing Multi-Turn Conversational Coherence in LLMs via Isolated Key-Value Cache Management](https://arxiv.org/html/2505.15347v1)

v1 §§2–4、表 1、图 4。在新轮把此前压缩的轮次片段保留，仅压本轮片段，避免全历史受重复选择造成的静默磨损。Multi-IF/PrefEval 各自评估多轮遵从和偏好，表 1 固定 0.5 压缩比，对照 SnapKV、StreamingLLM 等；无历史的第一轮不触发隔离，压得更重整体表现下滑。保留片段总驻留、系统 prompt 的单独压缩和最大会话长度都应计费，不视为无损或有界长记忆。

### [Accelerating Autoregressive Speech Synthesis Inference With Speech Speculative Decoding](https://arxiv.org/html/2505.15380v1)

v1 §§2–4、表 1。CosyVoice 2 的 24 层 0.5B target 配 8 层 draft，在 A100-SXM4-40GB 上测 LibriTTS test-clean 的 500 条 utterance，参考语音约 3 秒；草稿长 3、容差 0.4，LM 阶段 RTF 从 0.504 到 0.360，经 Whisper-large V3 计的 WER 却从 3.67% 升至 5.70%。这是语言模型阶段而非端到端合成；精度、并发、批量、生成长度分布和 SLO 未用于该表的归因。加容差会改生成分布，不是标准文本 speculative decoding 的 exact 保证。

### [How Should We Enhance the Safety of Large Reasoning Models: An Empirical Study](https://arxiv.org/html/2505.15404v1)

v1 §§3–5 的防护汇总与表 1。过滤无伤害样本不确保对齐理由与最终输出一致，短安全理由可接近长处理的防护评分，但一般推理与 over-refusal 仍需并排。DeepSeek-R1-Distill-Qwen-7B 的短分支对普通推理平均分有反退；更紧拒答也增加正常请求被拒风险。只记录防护评价边界，不转述攻击、数据样本或可复制方法，不作安全部署认证。

### [World Models as Reference Trajectories for Rapid Motor Adaptation](https://arxiv.org/html/2505.15589v1)

v1 §§3–5、表 1、图 1–2。让 base RL policy 的预测轨迹担当名义 reference；低开销在线 controller 用实际与预测差修正，不立即重训 policy。点质量和 Walker2D 的受控动力学扰动说明更快恢复可能性，撤去扰动会发生短时反向过补偿。模拟与时序归一化结果不是实机安全闭环，不能拿模型预测代替测量。

### [Exploring the Limits of Vision-Language-Action Manipulations in Cross-task Generalization](https://arxiv.org/html/2505.15660v1)

v1 §§3–5、表 2。AGNOSTOS 23 个 unseen task 按与训练任务的区别分层，在 seen demonstrations 里按动力学相近性检索作为 in-context 提示。单任务重叠的基线明确标不适用，对比结果并非所有策略都用相同训练数据与动作接口。选择、仿真动力学和控制成功率都要独立核，不能以场景视觉相似代理可迁移的控制策略。

### [VerifyBench: Benchmarking Reference-based Reward Systems for Large Language Models](https://arxiv.org/html/2505.15801v1)

v1 §§2–4。对同题提供正/错 completion 及参考答案，比较 rule-based math-verify 和 LLM correctness verifier。Hard 子集以模型间不一致取样后人工标记，更难是选择后的条件，最高 72.4% 不等模型线上错误率。验证参考不完整时可能错拒正确等价答案；不能拿相对 preference 或单一 parser 通过替代 correctness evidence。

### [The Atlas of In-Context Learning](https://arxiv.org/html/2505.15807v1)

v1 §§3–5、表 1 与 Limitations。用 attribution 找可能的头，再以 function-vector 插入或改变读上下文的 attention weights，区分任务指令、检索和参数内关系知识对回答的作用；biography/needle 条件和零样本 recall 支持局部诊断，不证明所有模型共享固定标号功能头、忽略 MLP 后仍可完整归因，或被选证据本身真实。

### [Meta-Design Matters: A Self-Design Multi-Agent System](https://arxiv.org/html/2505.14996v1)

v1 §§3–4、表 1。Self-MAS 在单问题上提出、评价并修订 Agent 组织，让模型的低层回答和高层配置选择分别耗费推理。对 CoT 及自动设计基线的各任务比较说明有可用场景，未证明 meta-evaluator 有外部事实真值，也不说明未用验证集便没有搜索成本、可迁移到任意工具、有权限执行外部副作用。

### [One-Layer Transformers are Provably Optimal for In-context Reasoning and Distributional Association Learning in Next-Token Prediction Tasks](https://arxiv.org/html/2505.15009v1)

v1 §§2–5、Thm. 3.2/3.3 与 §5.2。无噪条件下触发词之后的位置给本例答案，归一化的梯度更新在指定重参数化内有总体风险收敛结论；有噪分支另外要拟合统计关联。冻结所设 embedding、线性或 ReLU 注意力、合成生成律和 novel output tokens 论域均有限，不等于通常单层网络可替代深层模型。

### [Lost in Benchmarks? Rethinking Large Language Model Benchmarking with Item Response Theory](https://arxiv.org/html/2505.15055v1)

v1 表 1 的 benchmark 人口与表 2 的结果。以模型×题目的成败矩阵拟合 IRT，以 ACC/F1/AUC 和 Kendall 排序分别测例题预测与总体排名。4PL 等替代模型、MLE/MCMC/VI 的结果不完全一致；型号选择与题库结构决定能力标尺，没有对未来任意模型或能力维度的可识别保证。

### [An Empirical Study on Reinforcement Learning for Reasoning-Search Interleaved LLM Agents](https://arxiv.org/html/2505.15117v1)

v1 §§4–6、图 3、表 4–5。Qwen2.5-7B-Base/PPO 分别使用 exact E5、近邻索引 E5、BM25 与随机返回训练；弱检索使调用的学习方向不同，随机返回使调用快速减少，BM25 可能增加改写尝试。部署换更强检索器可提高受测问答，与固定训练/推理检索及网络成本不同。检索质量、反馈奖励和实际端到端调用都需要独立评价。

### [The Unreasonable Effectiveness of Entropy Minimization in LLM Reasoning](https://arxiv.org/html/2505.15134v1)

v1 §§3–5、表 4。按词元负熵直接微调、把负熵给 RL、推理解码 logit 优化是三种不同干预；测试低熵能否将预算集中于已具备能力的任务。Llama-3.1-8B 的数学对照中有些设置退步，Qwen2.5 上的推理变化不能移植到偏好任务。无标注不等无代价，更不能以熵下降认证正确或对齐。

### [LiveVLM: Efficient Online Video Understanding via Streaming-Oriented KV Cache and Retrieval](https://arxiv.org/html/2505.15269v1)

v1 §§3–4，表 1、图 3。流式先建 clip 的视觉 K/V，丢弃与合并可分别控制；收到 query 依据相关性读取短/长期片段，而非先保留所有帧后才编码。LLaVA-Video-7B-Qwen2 在 MSVD/TGIF 的表 1 说明合并在所测压缩率的质量反侧，另一组长帧计时不能由该表证明。预处理、缓存写入、检索和错过关键帧的回退都付费。

### [Learn to Reason Efficiently with Adaptive Length-based Reward Shaping](https://arxiv.org/html/2505.15612v1)

v1 §§3–5、表 1–2。DeepSeek-R1-Distill-Qwen-1.5B 在强化学习中采用 8192 上限的对照将均分降幅与 AIME 更大退步分开；LASER 把长度当分段奖励，LASER-D 再按训练时行为和难度调整，保留 correctness 判断。受测模型、数学验证和训练 token 上限不证明请求级 cutoff 或整体延迟。

### [VARD: Efficient and Dense Fine-Tuning for Diffusion Models with Value-based RL](https://arxiv.org/html/2505.15791v1)

v1 方法及 §4、表 1。训练 value 预测中间样本的预期末端评分，再以可微 value 和 KL 约束更新 denoiser；真实末端 reward 不要求逐中间步可微，但价值模型另付估计和分布漂移成本。SD1.4 动画/概念图/绘画/照片上的 cross-prompt 比较显示所测收益，不证明任意 reward、人类评价与代理函数一致或取消完整生成验证。

### [Understanding 6G through Language Models: A Case Study on LLM-aided Structured Entity Extraction in Telecom Domain](https://arxiv.org/html/2505.14906v1)

v1 §§III-A–C、IV 和图 4。输入一次编码，复用同 decoder，先抽实体，再按实体预测 schema 类型与属性键，最后可独立批处理各实体–键的文本值。在同 T5-Base 背骨上对照整段 JSON 与其他生成抽取器，三种匹配口径及样本处理速度各有结果。固定训练 schema、槽位之间的独立假设和逐级误差传播是边界；不是开放 schema 或线上 LLM 服务吞吐。

### [MonoSplat: Generalizable 3D Gaussian Splatting from Monocular Depth Foundation Models](https://arxiv.org/html/2505.15185v1)

v1 §§3–4、表 3。冻结深度基础模型，把逐视角先验送到跨视角注意力、成本体与细化路径，不在一个场景重新优化整份 backbone。Re10K 训练时，不冻结对同域部分指标影响小，对 DTU zero-shot 明显回退；去掉跨视角聚合同样使 DTU 恶化。只证这套 3D 表示与跨域重建对照，不推出新的动态 World Model、通用视觉适配或真实机器人效果。

### [Parameter-Efficient Fine-Tuning of Multispectral Foundation Models for Hyperspectral Image Classification](https://arxiv.org/html/2505.15334v1)

v1 §§3.2.4、5.6.3、表 14。在 SpectralGPT 的 Kronecker adapter 上对两组因子采用不同学习率，对照等率与 LoRA+。五组高光谱资料的最优乘数并不一致，Pavia 的 KronA+ 对照与其余组的近等率结果不同。仅支持分解形式、任务与学习率分组需要重配，不能据此取某个常数给语言模型或认证低资源部署。

### [PhysicsArena: The First Multimodal Physics Reasoning Benchmark Exploring Variable, Process, and Solution Dimensions](https://arxiv.org/html/2505.15472v1)

v1 §§3–4/图 4、表 3。用图文输入分别评变量识别、过程建模和终答，在同一评价协议下 GPT-4o 的过程分项较强却未在终答超过 Claude 3.5 Sonnet。GPT-4o 同时被选作自动 judge，题库限所收的物理题型；分解能定位评分差异，不证明哪个模型实际的因果计算路径，也不是科学发现进展。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得对应原件后才定点重开。

- **本窗日期保留：** [DraftAttention v1](https://arxiv.org/abs/2505.14708v1) 与 [ParaStep v1](https://arxiv.org/abs/2505.14741v1) 的可证区间分别跨 05-20～22、05-21～22，[已核原件](../_sources/daily-20250523/SOURCES.md#日期原字段)。需要对应日公告或带可判时区的同核心作者发布，不能用注册日直接採入本窗。所涉动态块稀疏和跨去噪步重用不作为本窗结论或 Books 依据。
- **同类日期保留：** [FastCar v1](https://arxiv.org/abs/2505.14709v1)（AR 视频相邻帧的 MLP 复用）、[MORALISE v1](https://arxiv.org/abs/2505.14728v1)（视觉/文本来源的对齐判断）、[The Energy Cost of Reasoning v1](https://arxiv.org/abs/2505.14733v1)（准确率–能耗的受测分界）、[TIIPS v1](https://arxiv.org/abs/2505.14744v1)（例子预测为程序归纳提供约束）。具体区间、题名版本和查过的恢复途径见[后批日期原字段](../_sources/daily-20250523/SOURCES.md#日期原字段)。定点等待同一版官方公告／可定日作者材料；二手索引的 May 22 不足以关闭问题。
- **本窗日期保留：** [Claude 4 主站公告](https://www.anthropic.com/news/claude-4) 及[防护公告](https://www.anthropic.com/news/activating-asl3-protections) 的 date-only 字段不足以锁定页面首次上架。[官方直播](https://www.youtube.com/watch?v=EvtPBaaykdo) 05-22T16:04:16Z 起，与后窗 X/AWS/Vertex 是各自可证的发布事件，均不回填网页历史。恢复条件仅为能判定该主站正文实际公开日的原件；不查攻防机制或样本。
- **覆盖限制：** §2 所列机构早期档案已在项目的官方目录、具名历史 release/技术报告及定限站内入口复查；后续只在取得对应机构当年的有日期来源清单、必要制品或日级原始公告后重开相应行。用户明确停止项不请求替代。未用受限入口、未确认正文、工具公告或论文形式化结果支持“无遗漏”、已运行或安全保证。
## 6. 复核

复核者：`audit_20250523`（原冻结稿及差额回读）
结论：通过

独立复核覆盖 41 个候选、46 个 DOI 原件、5 个 Books 对照、6 项 arXiv 日期保留和 Claude 官方发布事件；普通排除抽查 9/10 份及 6 条安全信号题名/元字段，未把抽样当全面覆盖。已确认 BanditSpec、Speech SSD、SpanTrain 等指标口径及四个原误排家族的日期、证据与处置；OpenAI 只按社区公告归窗，未冒称服务首发。原有 Books 内容未动。

作者冻结前已逐段回读；V3、候选/证据/日期对应、本地引用与定点 whitespace 检查通过。机器结果不等于准入和证据的独立验收。
