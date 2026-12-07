# Daily Research — 2025-12-24

**规范：** V3
**窗口：** 2025-12-23T09:00:00+08:00 ～ 2025-12-24T09:00:00+08:00
**窗口说明：** 用户 2026-11-21 授权对既有日报只补遗漏；保留原小时窗、既有候选日期/评分/URL与有效证据，不重排原档。
**补充窗口：** 2025-12-23 ～ 2025-12-23
**冻结候选日期：** [原报告](../_sources/daily-20251224/baseline-before-supplement-20251224.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:14:36+08:00

## 1. 结论

补查纠正了两个会漏项的口径：arXiv 旧提交缓冲遗漏了排入周一美东公告的周五和周六交稿；原小时窗不能代替前一完整北京时间自然日。旧候选表为空，不能由旧完成状态推断零事件。原 §4 按历史范围保留，不再作为当日当前候选的处置。

本次 85 个候选家族记录（含两条只收重要修订差额、不重复评分的记录）：63 项标准完成，19 项深入完成，2 项关闭，1 项印式争议隔离。Books 实写 7 处、4 项已有覆盖、73 项仅报告、1 项暂缓。未把原始位置、题摘、公开日组合或读完正文当作性能/安全已证。

- 推理服务的共同变化是把“局部能算”与“跨消费者可以使用”分开：L4 长度域跨实例 handoff、TraCT 共池 READY、MoA 连续稳定 token 槽位与最后的 Decode 准入分别落在调度/PD owner；BLS 的跨批滞后只用于独立 batch，不容陈旧训练状态。
- 精度和融合的新增设计各有不同边界：MixKVQ 在写入前为 Key 组选档，CASA 让视觉和一段局部文本共享归一分母；Twill 的联合搜索保固定循环、外层 II 与后端溢出反侧，不把规划最优当真实时延。
- MiniMax M2.1 的 12-23 初发把跨步约束合取与运行验证区分，原模型卡的比较协议不能和外部榜分混用；无新训练方法、通用安全结论或 VIBE 当日完整制品的证明。理论争议、早稿和原始目录限制见 §5。

## 2. 来源覆盖

实际请求、页段、分页停止和筛选依据见[官方检查记录](../_sources/daily-20251224/OFFICIAL_SCREEN.md)。未扫描每周来源；HF 固定卡、具体 day-0 支持及会议/出版原件只随具名事件触发。部分目录只能恢复可见邻接，不等于全部研究渠道的完整历史。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)当前2026；另实际取得[官方RSS](https://openai.com/news/rss.xml)，解析1243项中的Dec22～24字段，该段只有Dec22 Atlas hardening及客户故事 | 受阻 | RSS本窗未见事件不证明全部Research为零；历史Research日切片不可恢复 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当前十项2026；[Alignment](https://alignment.anthropic.com/)December六项至November，Dec19→16→12→8邻接 | 受阻 | Alignment切片已读；主Research历史分页仍缺，不能互相替代 |
| SRC-GOOGLE-AI | [DeepMind page4](https://deepmind.google/blog/page/4/)24项至November；[Research blog2025](https://research.google/blog/2025/)第一页12项至Nov12、1/9页；[publications](https://research.google/pubs/)2025计数676，仅年排序 | 受阻 | Blog已到本窗邻接，年度回顾核心已关闭；publications日级历史公开字段不可恢复，不全扫676项补造日期 |
| SRC-META-AI | [publications page3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)Feb2026→Jan2→Dec26→18→16，并含旧置顶；page4更早段仅复用同身份原始范围 | 已检查 | 达到本窗邻接，不声称全局严格排序或全站零事件 |
| SRC-QWEN | [官方 Qwen-Image 发布记录](https://github.com/QwenLM/Qwen-Image#news) 12-23 的2511和三项 day-0 支持；复用原卡，定点核 [LightX2V 初版固定卡](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning/blob/c3ccecf22477adece6b30d16fced075d6f1b6bef/README.md) | 受阻 | 具体支持为制品/兼容工程，未给可比新机制证据；目录历史切片仍缺，不扩周源 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates/)2026-04-24→2025-12-01→Sep29可见邻接 | 已检查 | 只证明可见更新目录已查，不保证全部研究渠道 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)已有26条至2024；定点核 [CLI 0.67 制品](https://pypi.org/pypi/kimi-cli/0.67/json) BJT 12-22、0.68 旧核 BJT 12-24 | 已检查 | 限所查目录；GitHub release API 限流不绕行，0.67 日期由持包原件解决 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)动态空；公开只读publicList返回英文9/9项，最早2026-Feb3，page1/size1000/renderType0 | 受阻 | 2025历史目录仍缺；本次英文9项不混同其他语言响应，也不证明2025无事件 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)HTML历史邻接Jan13→Dec10 TTS→Dec9 ASR；[release](https://docs.z.ai/release-notes/new-released)Jan14→Dec22 GLM4.7→Dec11 | 已检查 | 两目录分别核查；没有本窗重要新修订依据，不将较早发布冒称此前已审 |
| SRC-BYTEDANCE-SEED | 官方 API 2025 type1/type2 的有界实际位置复用原档。定点核 [Prover1.5 Blog](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)显示12-24、独立 arXiv 2512.17260 联合界 BJT12-22 | 已检查 | 两事件均不是补窗新公开；置顶与后改页面限制仍留，不认日编码为实际秒或全目录完备 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)第一页Jan8→Dec23→Dec9→Nov21、下一页2/2；另实际读[百度排名新闻](https://cloud.baidu.com/news/news_f571211f-6b51-4cbc-b5ca-57cce8f66337) | 已检查 | 已到低于窗口邻接；排名宣传贡献前关闭，未采用无时区字段证明落窗 |
| SRC-XIAOMI-MIMO | [首页](https://mimo.xiaomi.com/)Paper8项，Jan8 V2Flash→Oct21 router；Blog15项无日期且有More | 受阻 | Paper邻接已查；Blog历史日期仍缺，不将当前列表数量当作历史完整性 |
| SRC-MINIMAX | 中文/英文当期公告与当日初版标识及固定模型卡 Benchmarks/Notes；保留原中英文目录邻接 | 已检查 | 只确认发布事实与评价协议；Agent Tech Blog 的历史切片及 VIBE 完整当日制品未认证，不外推为全源无遗漏 |
| SRC-ARXIV | [旧查 §2/§9](../_sources/daily-20251224/ARXIV_SCREEN.md)：四主题+相关标题查漏，114个精确身份，47个公告限定本日。另 [本轮 §1–5](../_sources/daily-20251224/REPAIR_20261121.md)补交稿早段四组从 start=0 读完59/13/25/25个原始位置；51个精确 DOI（47限定本日，4跨），40项展开记录及另3个相邻日具名漏项；11项余量按日期和排除分别处置，精确 v1、早稿和当期规则按身份核验 | 受阻 | 122是跨组位置、不作正文队列；具名跨日/早公开缺口见§5。不将 Submitted、created、月列表或假日规则作实际个体公告 |
| SRC-OPENREVIEW | 只核具名同稿与历史公开范围，复用独核的 NeurIPS 早稿正证；SPatch、GenEnv 等具名页面核验停止点见过程档 | 受阻 | 需要日级公开字段而受浏览校验的候选隔离，不换入口绕过；不扫参会库存 |
| SRC-USENIX | [OSDI'26 Twill 原件](https://www.usenix.org/conference/osdi26/presentation/soi)仅按具名后版线索对照；不动 12-23 精确 arXiv v1 | 已检查 | 闭当前身份与后会议窗口；不拿后版补原实验 |
| 表外：[Kyutai](https://kyutai.org/blog/) | 具名 CASA 12-23 正式博客链接到作者项目页，合并 arXiv 19535v1 | 已检查 | 同家族不重复计，不扩扫 |
| 表外：[ACM MAIoT](https://middleware-conf.github.io/2025/program/full-program/) | 18725 具名报告与出版方 DOI 在线日 12-17，对照 arXiv 内容限原局部 | 已检查 | 更早公开证据独立于 arXiv 公告日 |


公开接口只用于读取，没有运行模型、部署服务或完成性能测试。列表数量表示实际读取范围，不表示当天新论文数。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax M2.1：大幅提升多语言编程，为真实世界复杂任务而生](https://www.minimax.cn/news/minimax-m21) | 2025-12-23 | 跨步约束合取与实运行验收分开；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · Agent 评估的 Runtime Coverage](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage) |
| [L4: Low-Latency and Load-Balanced LLM Serving via Length-Aware Scheduling](https://arxiv.org/html/2512.19179v1) | 2025-12-23 | 长度域专门化与状态的跨实例迁移；2+3+2=7 | 深入完成 | 整合：INFER-SCHEDULING [Ch56 · Decode Batch 的 Critical Path](../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length) |
| [MixKVQ: Query-Aware Mixed-Precision KV Cache Quantization for Long-Context Reasoning](https://arxiv.org/html/2512.19206v1) | 2025-12-23 | 已观察 Query 与量化尺度共同决定写入精度；2+2+2=6 | 深入完成 | 整合：INFER-KV-CACHE [Ch45 · Anchor 与 Residual](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#anchor-与-residual-形成另一条全历史精度分层路径) |
| [Remoe: Towards Efficient and Low-Cost MoE Inference in Serverless Computing](https://arxiv.org/html/2512.18674v1) | 2025-12-23 | 激活预测与最坏远端负载预算改变专家放置；2+2+2=6 | 标准完成 | 仅报告 |
| [Faster Distributed Inference-Only Recommender Systems via Bounded Lag Synchronous Collectives](https://arxiv.org/pdf/2512.19342v1) | 2025-12-23 | 允许独立批次跨迭代的有界 all-to-allv；2+2+2=6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36 · Straggler 与同步放大](../../../../books/part-04-training-system/36-distributed-training.md#straggler-与同步放大) |
| [ChronoDreamer: Action-Conditioned World Model as an Online Simulator for Robotic Planning](https://arxiv.org/html/2512.18619v1) | 2025-12-23 | §3–5 让接触随图像空间变成预测状态，有别于只拟合 RGB；2+1+1=4 | 已关闭 | 仅报告 |
| [AsyncDiff: Asynchronous Timestep Conditioning for Enhanced Text-to-Image Diffusion Inference](https://arxiv.org/html/2512.18675v1) | 2025-12-23 | §3.2、§4–5 把 velocity 查询时钟与积分时钟解耦；2+2+2=6 | 标准完成 | 仅报告 |
| [A Theoretical Lens for RL-Tuned Language Models via Energy-Based Models](https://arxiv.org/html/2512.18730v1) | 2025-12-23 | KL-RL 势函数推导及方向的反证；2+2+2=6 | 争议 | 暂缓：证明印式与 KL 方向 |
| [Memorize-and-Generate: Towards Long-Term Consistency in Real-Time Video Generation](https://arxiv.org/html/2512.18741v1) | 2025-12-23 | 记忆 writer 压历史块成末帧 KV，生成器另训消费；2+2+2=6 | 标准完成 | 仅报告 |
| [MemEvolve: Meta-Evolution of Agent Memory Systems](https://arxiv.org/html/2512.18746v1) | 2025-12-23 | 外圈改变 encode/store/retrieve/manage，内圈向固定候选写经验；2+2+2=6 | 标准完成 | 仅报告 |
| [From Word to World : Can Large Language Models be Implicit Text-based World Models?](https://arxiv.org/html/2512.18832v1) | 2025-12-23 | 分别量拟合、rollout 迁移与真实任务 utility，有真实/合成同量成功轨迹 SFT；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25 · Evaluation](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#evaluation从画面质量到干预结果) |
| [AraMix: Recycling, Refiltering, and Deduplicating to Deliver the Largest Arabic Pretraining Corpus](https://arxiv.org/html/2512.18834v1) | 2025-12-23 | 七个已知阿语集合分阶段去重和来源归因；2+1+2=5 | 标准完成 | 仅报告 |
| [InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement](https://arxiv.org/html/2512.18850v1) | 2025-12-23 | latent ensemble disagreement 驱动探索，CARLA Town01 约50万步后冻结零样本，另10K任务步适配；2+1+2=5 | 标准完成 | 仅报告 |
| [Learning Hierarchical Procedural Memory for LLM Agents through Bayesian Selection and Contrastive Refinement](https://arxiv.org/html/2512.18950v1) | 2025-12-23 | 冻结 LM，episode/程序/组合分层，以后验和 utility 选，成功/失败更新；2+1+2=5 | 标准完成 | 仅报告 |
| [Affordance RAG: Hierarchical Multimodal Retrieval with Affordance-Aware Embodied Memory for Mobile Manipulation](https://arxiv.org/html/2512.18987v1) | 2025-12-23 | 语义取回后按可抓放性重排；2+2+2=6 | 标准完成 | 仅报告 |
| [Context-Aware Initialization for Reducing Generative Path Length in Diffusion Language Models](https://arxiv.org/html/2512.19004v1) | 2025-12-23 | AR 先验 token/embedding 注入与 remask；2+2+2=6 | 标准完成 | 仅报告 |
| [PEAK: A Performance Engineering AI-Assistant for GPU Kernels Powered by Natural Language Transformations](https://arxiv.org/html/2512.19018v1) | 2025-12-23 | 自然语言变换与编译、参考验证、性能分责，三后端/16变换矩阵乘；2+1+2=5 | 标准完成 | 仅报告 |
| [The Erasure Illusion: Stress-Testing the Generalization of LLM Forgetting Evaluation](https://arxiv.org/html/2512.19025v1) | 2025-12-23 | 原遗忘样文字与语义邻近但不重合样本分账；2+2+2=6 | 标准完成 | 仅报告 |
| [Population-Evolve: a Parallel Sampling and Evolutionary Method for LLM Math Reasoning](https://arxiv.org/html/2512.19081v1) | 2025-12-23 | 候选跨轮共享再多数决，不是独立 BoN；2+1+2=5 | 标准完成 | 仅报告 |
| [AWPO: Enhancing Tool-Use of Large Language Models through Explicit Integration of Reasoning Rewards](https://arxiv.org/html/2512.19126v1) | 2025-12-23 | 工具结果和 reasoning judge 分优势，依方差/难度调制再裁剪；2+2+2=6 | 标准完成 | 仅报告 |
| [QuCo-RAG: Quantifying Uncertainty from the Pre-training Corpus for Dynamic Retrieval-Augmented Generation](https://arxiv.org/html/2512.19134v1) | 2025-12-23 | 输入实体低频与生成实体共现互作检索触发，非事实权威；2+2+2=6 | 标准完成 | 仅报告 |
| [Beyond Sliding Windows: Learning to Manage Memory in Non-Markovian Environments](https://arxiv.org/html/2512.19154v1) | 2025-12-23 | 固定栈内保留/移除作为动作，比较不足窗与 oracle 窗；2+1+2=5 | 标准完成 | 仅报告 |
| [Volley Revolver: A Novel Matrix-Encoding Method for Privacy-Preserving Deep Learning (Inference++)](https://arxiv.org/html/2512.18646v1) | 2025-12-23 | 重要修订：同一单通道跨密文列布局；不重复评分 | 深入完成 | 仅报告 |
| [Explainable and Fine-Grained Safeguarding of LLM Multi-Agent Systems via Bi-Level Graph Anomaly Detection](https://arxiv.org/html/2512.18733v1) | 2025-12-23 | 句和 token 的分层异常信号、主题辅助，对照发现直接均匀合成或不融合并非等效；2+1+2=5 | 深入完成 | 仅报告 |
| [Efficient Jailbreak Mitigation Using Semantic Linear Classification in a Multi-Staged Pipeline](https://arxiv.org/html/2512.19011v1) | 2025-12-23 | §5.3–6 有限测试的低成本前筛与后续分层、误报和总耗时，线性单组件和整个筛选流水分账；2+1+2=5 | 深入完成 | 仅报告 |
| [JEPA-Reasoner: Decoupling Latent Reasoning from Token Generation](https://arxiv.org/html/2512.19171v1) | 2025-12-23 | 在 latent space 推进 reasoner、以另训 talker 读出文字；2+2+2=6 | 标准完成 | 仅报告 |
| [Semantically-Equivalent Transformations-Based Backdoor Attacks against Neural Code Models: Characterization and Mitigation](https://arxiv.org/abs/2512.19215v1) | 2025-12-23 | 语法与常规语义门禁通过不能代供应链审计；2+2+2=6 | 深入完成 | 仅报告 |
| [Towards Minimal Fine-Tuning of VLMs](https://arxiv.org/html/2512.19219v1) | 2025-12-23 | 仅视觉 span/value 路径和选出头加适配；2+2+2=6 | 标准完成 | 仅报告 |
| [Identifying Features Associated with Bias Against 93 Stigmatized Groups in Language Models and Guardrail Model Safety Mitigation](https://arxiv.org/html/2512.19238v1) | 2025-12-23 | 美国视角 SocialStigmaQA 的93身份及三组 guard/model，平均残留与结构性相关不能合并；2+2+2=6 | 深入完成 | 仅报告 |
| [Small Language Models as Compiler Experts: Auto-Parallelization for Heterogeneous Systems](https://arxiv.org/html/2512.19250v1) | 2025-12-23 | 小模型提出依赖解释/候选并由验证器筛，11 kernels/376 tests；2+1+2=5 | 标准完成 | 仅报告 |
| [Causal-Guided Detoxify Backdoor Attack of Open-Weight LoRA Models（仅防御性证据）](https://arxiv.org/abs/2512.19297v1) | 2025-12-23 | 适配器来源、任务表现和误触需要分开验证；2+2+2=6 | 深入完成 | 仅报告 |
| [Alternative positional encoding functions for neural transformers](https://arxiv.org/html/2512.19323v1) | 2025-12-23 | 三角/方波/锯齿是不同周期/斜率与离散化选项；2+1+2=5 | 标准完成 | 仅报告 |
| [PENDULUM: A Benchmark for Assessing Sycophancy in Multimodal Large Language Models](https://arxiv.org/html/2512.19350v1) | 2025-12-23 | 中立/被影响情形分开，同图片同题检查改变方向，不拿总 VQA 准确率代事实稳定性；2+1+2=5 | 标准完成 | 仅报告 |
| [EchoTrail-GUI: Building Actionable Memory for GUI Agents via Critic-Guided Self-Exploration](https://arxiv.org/html/2512.19396v1) | 2025-12-23 | critique 筛探索轨迹、检索相似 UI 状态再注入；2+2+2=6 | 标准完成 | 仅报告 |
| [Attention Is Not What You Need: Grassmann Flows as an Attention-Free Alternative for Sequence Modeling](https://arxiv.org/html/2512.19428v1) | 2025-12-23 | 固定维度/窗口下混合形式随 L 线性；2+1+2=5 | 标准完成 | 仅报告 |
| [dMLLM-TTS: Self-Verified and Efficient Test-Time Scaling for Diffusion Multi-Modal Large Language Models](https://arxiv.org/html/2512.19433v1) | 2025-12-23 | 候选轨迹按早期反馈扩剪，另对优先轨迹做细化，使用同一模型的理解 head；2+2+2=6 | 标准完成 | 仅报告 |
| [D²Pruner: Debiased Importance and Structural Diversity for MLLM Token Pruning](https://arxiv.org/html/2512.19443v1) | 2025-12-23 | 位置偏差后再以空间/语义图挑结构多样保留项；2+2+2=6 | 标准完成 | 仅报告 |
| [CASA: Cross-Attention via Self-Attention for Efficient Vision-Language Fusion](https://arxiv.org/html/2512.19535v1) | 2025-12-23 | 注入层让视觉与局部文字 key 共享分母；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23 · Cross-attention fusion](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion) |
| [Increasing the Thinking Budget is Not All You Need](https://arxiv.org/html/2512.19585v1) | 2025-12-23 | Qwen3两规模/DeepSeek蒸馏模型、单 AIME24，选较长单路径不必比多样采样或一次反思划算，第二次反思与更多平行轨迹也有反退；2+1+2=5 | 标准完成 | 仅报告 |
| [KerJEPA: Kernel Discrepancies for Euclidean Self-Supervised Learning](https://arxiv.org/html/2512.19605v1) | 2025-12-23 | Gaussian LeJEPA 是核/先验特例，sliced MMD/KSD 的分析与无采样 score 先验有不同成本；2+2+2=6 | 标准完成 | 仅报告 |
| [RAPID-LLM: Resilience-Aware Performance analysis of Infrastructure for Distributed LLM Training and Inference](https://arxiv.org/html/2512.19606v1) | 2025-12-23 | trace/内存可行性过滤再做网络/软链路模型，故障压力可让最优配置改变；2+2+2=6 | 标准完成 | 仅报告 |
| [Bottom-up Policy Optimization: Your Language Model Policy Secretly Contains Internal Policies](https://arxiv.org/html/2512.19673v1) | 2025-12-23 | 残差分量经共享 unembedding 得层/模块代理 policy，早训下层后回真实输出；2+2+2=6 | 标准完成 | 仅报告 |
| [Robotic VLA Benefits from Joint Learning with Motion Image Diffusion](https://arxiv.org/html/2512.18007v1) | 2025-12-23 | 额外光流未来图分支只训共享 VLM，部署仍用 action head；2+2+2=6 | 标准完成 | 仅报告 |
| [Specification and Detection of LLM Code Smells](https://arxiv.org/html/2512.18020v1) | 2025-12-23 | 把未固定模型身份、schema/资源计账等变成实际静态可查 predicate；2+1+2=5 | 标准完成 | 仅报告 |
| [CoPE: A Small Language Model for Steerable and Scalable Content Labeling](https://arxiv.org/html/2512.18027v1) | 2025-12-23 | §4–6/§8，训练共享样本在矛盾政策下读标签，区别固定 harm 类别，双视角生成边界样本；2+2+2=6 | 标准完成 | 仅报告 |
| [Embodied4C: Measuring What Matters for Embodied Vision-Language Navigation](https://arxiv.org/html/2512.18028v1) | 2025-12-23 | §3.4/§4/§7，约1100一问一答及58闭环任务，三种具身场景/改变传感配置，共同判空间与时间不只测语义；2+2+2=6 | 标准完成 | 仅报告 |
| [From Prompt to Product: A Human-Centered Benchmark of Agentic App Generation Systems](https://arxiv.org/html/2512.18080v1) | 2025-12-23 | §3.1/3.3、§4.3–§5.2，96提示、摘要三平台/288产物与205人/1071筛后比较，局限段另称四平台，与主结果口径不合，不外推；2+1+2=5 | 标准完成 | 仅报告 |
| [Rethinking Multi-Agent Intelligence Through the Lens of Small-World Networks](https://arxiv.org/html/2512.18094v1) | 2025-12-23 | §2–3 的可控 debate 将连通拓扑与一致轨迹分开，局部结果是共识过程较稳定而非准确率/成本都赢；2+1+2=5 | 标准完成 | 仅报告 |
| [Efficient Mixture-of-Agents Serving via Tree-Structured Routing, Adaptive Pruning, and Dependency-Aware Prefill-Decode Overlap](https://arxiv.org/html/2512.18126v1) | 2025-12-23 | 活动前驱 Decode 流送后继按槽预填；2+2+2=6 | 深入完成 | 整合：INFER-SCHEDULING [Ch56 · Workflow Critical Path](../../../../books/part-05-inference-system/56-inference-scheduling.md#workflow-critical-path-与-prefix-residency-必须联合决策) |
| [PermuteV: A Performant Side-channel-Resistant RISC-V Core Securing Edge AI Inference](https://arxiv.org/abs/2512.18132v1) | 2025-12-23 | §IV–V 防御净效力，硬件隐藏时间结构在 FPGA 有面积/运行开销测量，小环效力弱、内存 locality 有代价；2+1+2=5 | 深入完成 | 仅报告 |
| [Optimal Software Pipelining and Warp Specialization for Tensor Core GPUs](https://arxiv.org/html/2512.18134v1) | 2025-12-23 | 固定启动间隔下共同选流水与 warp 分工；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49 · 执行计划搜索](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先证明候选等价再选择执行方式) |
| [Making Strong Error-Correcting Codes Work Effectively for HBM in AI Inference](https://arxiv.org/html/2512.18152v1) | 2025-12-23 | 内码和外擦除路径保持 HBM 固定事务；2+2+2=6 | 标准完成 | 已有覆盖：INFER-GPU-MEMORY [Ch54 · HBM 可靠性](../../../../books/part-05-inference-system/54-gpu-memory.md#hbm-可靠性把长跨度纠错移出常见路径) |
| [Propose, Solve, Verify: Self-Play Through Formal Verification](https://arxiv.org/html/2512.18160v1) | 2025-12-23 | §3–§6.3 正式验证任务与解的自生成、求解率牵制样本难度、expert iteration；2+2+2=6 | 标准完成 | 仅报告 |
| [NL2CA: Auto-formalizing Cognitive Decision-Making from Natural Language Using an Unsupervised CriticNL2LTL Framework](https://arxiv.org/html/2512.18189v1) | 2025-12-23 | 核心 Critic Tree 排查 NL→LTL 再交符号规则的轨迹/核评段，专家和规模化 LTL 对照另于约70 trials 人类访谈模拟；2+1+2=5 | 标准完成 | 仅报告 |
| [External Hippocampus: Topological Cognitive Maps for Guiding Large Language Model Reasoning](https://arxiv.org/html/2512.18190v1) | 2025-12-23 | 投影轨迹提出停滞代理，利用不同生成设置干预而不改权重；2+1+1=4 | 已关闭 | 仅报告 |
| [TraCT: Disaggregated LLM Serving with CXL Shared Memory KV Cache at Rack-Scale](https://arxiv.org/html/2512.18194v1) | 2025-12-23 | CXL 交接及可复用前缀共池、按 READY 发布；2+3+2=7 | 深入完成 | 整合：INFER-PD-DISAGGREGATION [Ch55 · Demand-corrected Selective Transfer](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-full-transfer-到-demand-corrected-selective-transfer) |
| [Stable and Efficient Single-Rollout RL for Multimodal Reasoning](https://arxiv.org/html/2512.18215v1) | 2025-12-23 | §4/§5.1–5.4，原 multimodal 单样本 rollout 失稳，按 entropy 重调 advantage；2+2+2=6 | 标准完成 | 仅报告 |
| [Investigating Spatial Attention Bias in Vision-Language Models](https://arxiv.org/html/2512.18231v1) | 2025-12-23 | §3/§4/§7，对图像左右排序和自然图/密UI分切片，在所测两模型中，阿语模型反侧不支持仅凭阅读方向解释，不能由未找到标注规则授结构性因果；2+1+2=5 | 标准完成 | 仅报告 |
| [SG-RIFE: Semantic-Guided Real-Time Intermediate Flow Estimation with Diffusion-Competitive Perceptual Quality](https://arxiv.org/html/2512.18241v1) | 2025-12-23 | §3、§4.1–4.3，冻结 coarse flow，另从 DINOv3 注入语义残差信号，比较流插帧与扩散的感知/费；2+1+2=5 | 标准完成 | 仅报告 |
| [Loom: Diffusion-Transformer for Interleaved Generation](https://arxiv.org/html/2512.18254v1) | 2025-12-23 | §3.1–3.4/§4.1–4.4，Bagel 全量适配、文本先计划、历史帧以有限采样与局部实体条件约束；2+2+2=6 | 标准完成 | 仅报告 |
| [MSC-180: A Benchmark for Automated Formal Theorem Proving from Mathematical Subject Classification](https://arxiv.org/html/2512.18256v1) | 2025-12-23 | §3/§4，180个 Lean4 题按60支类/难度分，pass@32 另报覆盖及变异；2+1+2=5 | 标准完成 | 仅报告 |
| [VPI-COCO](https://arxiv.org/abs/2512.18264v1) | 2025-12-23 | 522图同分隐私与非隐私问答、画质另报，三模型同目标条件有收益但模型间迁移弱；2+2+2=6 | 深入完成 | 仅报告 |
| [LiR 3 AG : A Lightweight Rerank Reasoning Strategy Framework for Retrieval-Augmented Generation](https://arxiv.org/html/2512.18329v1) | 2025-12-23 | §4、§5.2–5.4，轻量 rerank 后按支持证据做局部结构化构造，不只是提出 reranker 参数；2+1+2=5 | 标准完成 | 仅报告 |
| [Towards Efficient Agents: A Co-Design of Inference Architecture and System](https://arxiv.org/html/2512.18337v1) | 2025-12-23 | §5/§6.1/6.4/6.6，调度在交互多轮按压力调短请求与前缀复用，和压缩、投机、大小模型协作分评；2+2+2=6 | 标准完成 | 已有覆盖：INFER-SCHEDULING [Ch56 · 容量与前缀代价](../../../../books/part-05-inference-system/56-inference-scheduling.md#从队列启发式到时间耦合的资源影子价格) |
| [Theodosian: A Deep Dive into Memory-Hierarchy-Centric FHE Acceleration](https://arxiv.org/html/2512.18345v1) | 2025-12-23 | §III–IV/§V-A/C.2，CKKS 原 pipeline 的 memory wall、低利用率与适配 L2 的 batching；2+2+2=6 | 标准完成 | 仅报告 |
| [LLM Agents Implement an NLG System from Scratch: Building Interpretable Rule-Based RDF-to-Text Generators](https://arxiv.org/html/2512.18360v1) | 2025-12-23 | agent 输出可编辑规则程序而非每次直接生成，单元测试参与综合，WebNLG/OpenDialKG呈幻觉与流畅性折衷；2+1+2=5 | 标准完成 | 仅报告 |
| [Efficient Zero-Shot Inpainting with Decoupled Diffusion Guidance](https://arxiv.org/html/2512.18365v1) | 2025-12-23 | §3–4.2/T6，零样本图像补全的概率近似不通过 denoiser 反传，开销移到额外前向；2+2+2=6 | 标准完成 | 仅报告 |
| [Towards Guided Descent: Optimization Algorithms for Training Neural Networks At Scale](https://arxiv.org/html/2512.18373v1) | 2025-12-23 | 不是给已有优化器排历史名词，具体反侧是等局部任务下的 Shampoo 小样本噪声/初值不稳、静态几何无法解释 EMA；2+1+2=5 | 标准完成 | 仅报告 |
| [AraToken: Optimizing Arabic Tokenization with Normalization Pipeline and Language Extension for Qwen3](https://arxiv.org/html/2512.18399v1) | 2025-12-23 | §3–5，以阿语正字归一改变 BPE/Unigram fertility，并有词表扩展+子词初始化、选层解冻，Qwen3-0.6B/100K/800步验证损失是局部适配；2+1+2=5 | 标准完成 | 仅报告 |
| [AmPLe: Supporting Vision-Language Models via Adaptive-Debiased Ensemble Multi-Prompt Learning](https://arxiv.org/html/2512.18411v1) | 2025-12-23 | §4/§6.1–6.3，区分 model–prompt 与 sample–prompt 失配，以样本提取条件动态加权多模型；2+1+2=5 | 标准完成 | 仅报告 |
| [MoE Pathfinder: Trajectory-driven Expert Pruning](https://arxiv.org/html/2512.18425v1) | 2025-12-23 | §2.1–2.3、§3.2/§4.1–4.4，按跨层活跃专家路径与重构权组合全局保留，非层均匀；2+2+2=6 | 标准完成 | 仅报告 |
| [VeruSAGE: A Study of Agent-Based Verification for Rust Systems](https://arxiv.org/html/2512.18436v1) | 2025-12-23 | v1 Abstract/§3–5，849题来自8 Verus Rust系统，scaffold/工具与基模能力分账，复测有部分偶然恢复，归纳不变量等仍困难；2+2+2=6 | 标准完成 | 仅报告 |
| [Secret mixtures of experts inside your LLM](https://arxiv.org/html/2512.18452v1) | 2025-12-23 | §3/§4/App.A，比较字典稀疏分布与 Gaussian 反例，说明 dense MLP 的条件可蒸馏性；2+2+2=6 | 标准完成 | 仅报告 |
| [Weight Transformations in Bit-Sliced Crossbar Arrays for Fault Tolerant Computing-in-Memory: Design Techniques and Evaluation Framework](https://arxiv.org/html/2512.18459v1) | 2025-12-23 | §III–V，依据 stuck-at 状态做位切片权重映射，替代直接近似查表，8b ResNet/ViT、CIFAR和ImageNet、已知注入0–5%故障；2+1+2=5 | 标准完成 | 仅报告 |
| [SWE-EVO : Benchmarking Coding Agents in Long-Horizon Software Evolution Scenarios](https://arxiv.org/html/2512.18470v1) | 2025-12-23 | §3–5，7成熟Python仓、48由 release notes 构造的多文件演变，支持部分测试通过与完整要求分账；2+2+2=6 | 标准完成 | 仅报告 |
| [STORM: Search-Guided Generative World Models for Robotic Manipulation](https://arxiv.org/html/2512.18477v1) | 2025-12-23 | §III–IV 模型提出动作、生成可视 rollout 再 MCTS 并重规划；2+2+2=6 | 标准完成 | 仅报告 |
| [Large Language Models as Discounted Bayesian Filters](https://arxiv.org/html/2512.18489v1) | 2025-12-23 | §3–4，参数切换的离散/连续探针和模拟 Agent 将先验失校准与指数折扣误差分开；2+1+2=5 | 标准完成 | 仅报告 |
| [Adaptive-VoCo: Complexity-Aware Visual Token Compression for Vision-Language Models](https://arxiv.org/html/2512.18496v1) | 2025-12-23 | §3/§4.1–4.3，按视觉token统计/attention方差估复杂度，在共享 encoder/base 下预测压缩率并训 rate loss；2+1+2=5 | 标准完成 | 仅报告 |
| [GTMA: Dynamic Representation Optimization for OOD VLMs](https://arxiv.org/html/2512.18504v1) | 2025-12-23 | §3.2/§4.1–4.4，线上优化连续伪词而非认固定词表失配，OpenCLIP ViT-B/16/十优化步及1–16shot；2+1+2=5 | 标准完成 | 仅报告 |
| [Neologism Learning as a Parameter-Efficient Alternative to Fine-Tuning for Model Steering](https://arxiv.org/html/2512.18551v1) | 2025-12-23 | §3.1/§4.1–4.5，训练一个 token 向量、以显式 token 作为作用域条件，和 LoRA/直接提示分开；2+1+2=5 | 标准完成 | 仅报告 |
| [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/html/2512.18552v1) | 2025-12-23 | 沙箱缺陷修复的 proposer/solver 以可执行测试建学习人口，CWM-sft 32B、SWE-Bench Verified/Pro、同角色子集对照；2+2+2=6 | 标准完成 | 仅报告 |
| [VizDefender: Unmasking Visualization Tampering through Proactive Localization and Intent Inference](https://arxiv.org/html/2512.18853v1) | 2025-12-23 | 图像变化定位与意图归责是两种不同证据；2+1+2=5 | 深入完成 | 仅报告 |
| [Generation of Programmatic Rules for Document Forgery Detection Using Large Language Models](https://arxiv.org/html/2512.19228v1) | 2025-12-23 | 同模型不同语料的可执行性反退，代码专长不保证适配文档属性检查；2+1+2=5 | 深入完成 | 仅报告 |
| [SafeMed-R1: Adversarial Reinforcement Learning for Generalizable and Robust Medical Reasoning in Vision-Language Models](https://arxiv.org/abs/2512.19317v1) | 2025-12-23 | 测 OmniMedVQA 八成像类、Qwen3-VL-4B，干净分与受干预分分报，显式推理型和普通指令型不等同对照；2+2+2=6 | 深入完成 | 仅报告 |
| [Recontextualization Mitigates Specification Gaming without Modifying the Specification](https://arxiv.org/html/2512.19027v1) | 2025-12-23 | 重要修订：独立语料正则的有限指令遵从对照；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### 原报告证据（旧小时窗，原文保留）

以下原块保持原字节；旧“本次不采用／日期未授”指当时小时窗与未恢复层，不能覆盖下方新增自然日判断。

官方负侧的具体贡献理由见[官方检查记录](../_sources/daily-20251224/OFFICIAL_SCREEN.md#官方核心的准入判断)，独立原文核验见[非作者复核](../_sources/daily-20251224/INDEPENDENT_REVIEW.md)。MiniMax Blog短思考/跨框架主张缺新训练机制或可比消融，但其家族评价协议不能一并关闭；Qwen内置selected LoRAs未披露选择/合入/冲突控制；ERNIE排名无新增评价合同；Google回顾无新证据。关闭限各自实际披露范围，不是认定产品无价值，也不声称全部附件或图片已审。

MiniMax [初始官方卡](https://huggingface.co/MiniMaxAI/MiniMax-M2.1/raw/1aeff0e74785fbc01aa9b0e2e1ca03d40c1be9f2/README.md)由Feynman实际取得、读取Benchmarks及Evaluation Methodology Notes。OctoCoding跨SP/User/Memory/Tool/文件的约束与single-violation-failure判分、VIBE的requirement/container/runtime interaction验证，改变单次结果验收的对象；Terminal-bench移除timeout、系统提示覆盖及运行次数限制了榜分可比性。仅保这项评价potential，不授新训练算法、受控收益或安全保证；固定commit绑定内容，不认证first-public，本次不采用为Books正证。

Seed Prover 1.5核心§1～3已实际读取。原来逐步搜索或整段生成容易遭遇证明长度和一次失败成本；已验证lemma存储复用、sketch分解和递归并行使重用单元与验证责任成为可能的新取舍。其奖励包含Lean检查结构、Natural Language Prover检查逐lemma和Long-CoT rubric检查对齐/粒度：三种信号的权限不同，结构可编译不等于全部lemma已证明，自然语言评分也不认证题意与形式命题等价。本次只保留这个待核验命题，不采用榜分、曲线或算力倍率，不把调用Lean本身算贡献。

不因潜在主题可映射Planning、Workflow或Evaluation就给Books“已有覆盖”；只有确认本窗事件、读足必要证据并对照实际正文后，才能作长期知识处置。当前没有已确认的书稿增量，也没有实际Books写入待验收。

论文侧的潜在命题及具体关闭理由见[完整题摘筛选](../_sources/daily-20251224/ARXIV_SCREEN.md#3-独立-potential-判断)。安全与设计反证已补影响判断的必要局部：LoRA权重毒化的访问前提、代码语义等价trigger、跨模态隐藏载体、监测指标与实际行为的不同，以及短指标/单场景无法证明普遍正确性的边界。没有以“用了成熟组件”“实验小”或特定领域一概排除；也没有把摘要中的大倍率、无限内存或安全保证照录为事实。涉及撤回/修订的版本分别核对，v2撤回不自动撤销未撤回v1，2026修订不冒充本窗事件。摘要读取与这些必要局部不等于108项完整证据审阅。

非作者在同一系统查询的歧义标题中补出KerJEPA（核/先验正则）、Population-Evolve（跨轮候选种群）、SHIRO（稀疏/层级通信）和Volley Revolver（跨密文布局），已补回[具名记录](../_sources/daily-20251224/ARXIV_SCREEN.md#8-非作者发现的局部漏项已补回root2126)，不因标题没有LLM或不是GPU kernel排除；传统open-loop Dec-POMDP具体关闭。四项缺first-public，不成为本窗候选。

20662不是counterfactual/attack数据构造研究。非作者实际v1 PDF显示：A同时改变系统提示与温度；B比较不同提示下、未统一长度的整段log概率，不能证明同条件解码最优；C有逐轮摘要/重述，200轮是上限而GPT-4o实际142轮。保留评价混杂与简单检索反侧，不授受控因果或部署鲁棒性。Moxin [22208v1](https://arxiv.org/html/2512.22208v1#S4)必要§4/6.2显示，同骨干直接适配与机器人预训练的局部结果不支持先重预训练必更好，延长训练/单臂FiLM未必获益，故恢复potential；Table2/脚注的OpenVLA-OFT身份矛盾及统计/训练控制限制保留，不采通用优越性。日期仍未授，两处仅修正准入边界，不进入Books。

### 本轮增量

具体来源的事件和版本分开解释：arXiv 上下界只限定公告，早期同稿与后续版本分开；MiniMax 固定卡是当次事件评价证据，卡和发布合并。可复核查询、深审和正反日期见[本日记录](../_sources/daily-20251224/REPAIR_20261121.md)。

### [MiniMax M2.1：大幅提升多语言编程，为真实世界复杂任务而生](https://www.minimax.cn/news/minimax-m21)

[英文当期公告](https://www.minimax.io/news/minimax-m21)同标 12-23 且直接发布本模型 API 和权重并联到 HF。中文核心披露 VIBE 评测运行交互，并说明数据集 GitHub 稍后开放。复用并按独核确认的[固定初版卡](https://huggingface.co/MiniMaxAI/MiniMax-M2.1/raw/1aeff0e74785fbc01aa9b0e2e1ca03d40c1be9f2/README.md) Benchmarks/Notes：OctoCoding 将跨提示、记忆、工具与文件的约束合取，任一违反则整题失败（四次）；VIBE 的受测 Claude Code scaffold、容器和实运行交互（三次）不是静态结果核读。Terminal-bench 去除 timeout、部分 SWE-bench 覆写 system prompt（各四次），不可并入不同合同排行榜；不认证企业内测首发、独立效能、未披露训练方法或数据集当天制品。初版提交记录只绑定同日内容，不由 repo 创建或 commit 单独推首公开。

已有覆盖。现有正文已分运行验证、过程义务、末态、环境覆盖，固定模型卡的合取和容器规则只补当期例证。

### [L4: Low-Latency and Load-Balanced LLM Serving via Length-Aware Scheduling](https://arxiv.org/html/2512.19179v1)

§3–5：按增长的 KV 长度建多实例 stages，慢时标调边界，快时标按 token 负载迁移，目标无空闲槽或传输限额用尽时留源继续。§6.1/6.5/§8：vLLM 0.9.1、两套各 16 卡 H20 NVLink / L40 PCIe、FP16、ShareGPT＋Poisson；SGLang baseline backend 不同，以同栈单组/过长链与 range-refinement 反侧解释机制。较窄显存、均匀长度或过密迁移削弱优势；迁移额外 NIC、驻留及拓扑成本不能从 kernel 提速推出。默认 SLO 按轻载 TTFT/TPOT 倍数，不是企业固定 SLO；无跨硬件保证。后来 CascadeInfer 标题不改 v1 对象。

整合。已有批内 regrouping；新增跨实例长度域的 handoff 与容量反压。

### [MixKVQ: Query-Aware Mixed-Precision KV Cache Quantization for Long-Context Reasoning](https://arxiv.org/html/2512.19206v1)

§4.1–4.2/Fig.4：用已观测 Query 通道幅值乘 Key 组量化尺度决定 BF16/4b/2b 档，满 R 才对该组编码，V 独立 per-token 2b；不等于按未来单 query 重编码历史。§5.1–4/App.E T5–7：单 A800 80GB，推理质量对照用共同 G=32/R=128/温度0.6/top-p0.95；局部 AIME error-only 消融支持 Query 特征，仍有比 BF16 更低质量的点。Llama2-13B-chat 的 ShareGPT 派生吞吐是在各自容量饱和的不同 batch，相同峰值占用不等同等并发延迟；转换/索引及 Prefill 压缩计费，MLA 未测，vLLM 集成是未来工作。

整合。已有读出误差补偿；新增已观测 Query 影响封组写入的精度决策。主文 window 与 App.D.2 running accumulator 的统计口径不硬定短窗。

### [Remoe: Towards Efficient and Low-Cost MoE Inference in Serverless Computing](https://arxiv.org/html/2512.18674v1)

§IV-A/C/D、V-A/C–E：GPU 共享主干、异构本地热点专家及函数化远端冷专家；用 prompt 历史估计专家利用率，按最坏远端负载预算 TTFT/TPOT/内存后选择远端集合及副本，非用预测替 router 的真实选择。双 A100 80GB/双插槽 CPU Kubernetes 原型、gRPC、GPT2 改 MoE 与 DeepSeek-V2-Lite，选 50 请求/500 字符输入/200 输出 token；小模型个别 Fetch 假设对照更便宜，后者已假设专家就绪无预测或装载成本。收益取决于价表、远端通信与冷热 ratio；尾延迟、冷热漂移、故障与网络抖动不是现网已验。

仅报告。单机 serverless 的价格、冷启动和远端假设留作选择点，不推广成跨部署的专家放置规则。

### [Faster Distributed Inference-Only Recommender Systems via Bounded Lag Synchronous Collectives](https://arxiv.org/pdf/2512.19342v1)

v1 HTML 到 §III 截断，改读同版本 PDF §IV–VI、T1 与 Listing 2。独立 batch/固定推理查表可按编号保结果，在 FIFO 中允许 rank 跨数个 iteration，不让不同 batch 读取旧结果；最老未完成请求超过界限时阻塞并在结束时 drain。八 ARM 节点、单 rank/节点、EDR 100Gb/s、PyTorch 2.5.1、五复跑/点；均衡对照通信占测量很小，无显著普惠收益，稳定慢 rank 仍主导，增加缓冲、线程争抢及配对责任。不能搬到依赖前一 token 或更新状态的 compute graph。

整合。新增独立推理批次的 FIFO lag 与缓冲边界，不替训练同步。

### [ChronoDreamer: Action-Conditioned World Model as an Online Simulator for Robotic Planning](https://arxiv.org/html/2512.18619v1)

§3–5 让接触随图像空间变成预测状态，有别于只拟合 RGB；Chrono 刚体/摩擦数据上的量化 ablation 尚未运行，只有定性和拟议滚动筛选。关闭正面采用，不授策略收益或实机安全。

仅报告。没有量化对照，接触编码不是已验的规划或安全机制。

### [AsyncDiff: Asynchronous Timestep Conditioning for Enhanced Text-to-Image Diffusion Inference](https://arxiv.org/html/2512.18675v1)

§3.2、§4–5 把 velocity 查询时钟与积分时钟解耦；以 GRPO 训额外时间头，有回同步时钟的旋钮。固定 FP16 512×512、SD3.5-Medium 15步/Flux.1-dev 10步、COCO/CompBench；收益限评分器组合，不是独立画质或更少 NFE，训练、时间头与调参付费。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [A Theoretical Lens for RL-Tuned Language Models via Energy-Based Models](https://arxiv.org/html/2512.18730v1)

§4 Eq.4/Assump.4.1 的正反奖励差须有两倍系数。实际用两态等权参考、h=(0,1)、β=1 复算 log 比=1，印刷势差=0，恢复系数才为1。不否定细致平衡存在式本身，但不能采用原印刷稳态或质量保证。§5 Eq.14 为 current||target，Thm.5.1 为 target||current；仅同一参考与二值 tilt 分区条件分布相等才独立降为 Bernoulli KL，不签实际训练或普遍熵结论。

暂缓。保留反例，等待可独立复算的勘误原件。

### [Memorize-and-Generate: Towards Long-Term Consistency in Real-Time Video Generation](https://arxiv.org/html/2512.18741v1)

§3.3–3.6、§4.3/4.4、§5：记忆 writer 压历史块成末帧 KV，生成器另训消费；Wan2.1-T2V-1.3B/自回归蒸馏对照，MAG-Bench 回到原场景测历史，增压缩会损重建。付记忆训练与更新费；像素重建不保长期一致或物理模拟。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [MemEvolve: Meta-Evolution of Agent Memory Systems](https://arxiv.org/html/2512.18746v1)

§3.2、§4.2、§5.1/5.3/5.4：外圈改变 encode/store/retrieve/manage，内圈向固定候选写经验。GAIA 等四组显示条件迁移，外圈三轮、top-1 每次三个派生，既存方法不一致；搜索、轨迹与成本不以最终在线每题代全账，不授自演化写权限。

仅报告。保留候选体系演化受每轮预算与评测池支配的结果，不改线上记忆架构发布或写入权限。

### [From Word to World : Can Large Language Models be Implicit Text-based World Models?](https://arxiv.org/html/2512.18832v1)

§5、§6.5、§7.1–7.3：分别量拟合、rollout 迁移与真实任务 utility，有真实/合成同量成功轨迹 SFT；2K混合不是等预算。文本环境、策略覆盖、复杂度是边界；预测不替环境事实或执行授权。

已有覆盖。现有同论文段区分真实直接成功、预测环境成功与真实回放，保留 WebShop 混合真实观测反侧。

### [AraMix: Recycling, Refiltering, and Deduplicating to Deliver the Largest Arabic Pretraining Corpus](https://arxiv.org/html/2512.18834v1)

§3–5/T5：七个已知阿语集合分阶段去重和来源归因；§5.1 标记152.9M/227M pairs 与 §5.2 的47.9M分析子集/54.1B之间关系未闭，均不可作全流程剔除量或与摘要约60%同分母。没有等预算新 crawl 或模型预训对照；归一与重复定义影响长尾去留。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement](https://arxiv.org/html/2512.18850v1)

§III-B/D、§IV-F/G、§V-A/B：latent ensemble disagreement 驱动探索，CARLA Town01 约50万步后冻结零样本，另10K任务步适配；RND/ICM、从零训练和换城是不同对照。多种子仍是仿真；分歧非实车风险真值。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Learning Hierarchical Procedural Memory for LLM Agents through Bayesian Selection and Contrastive Refinement](https://arxiv.org/html/2512.18950v1)

§4.1–3、§5.1/5.2、App.C.7/D：冻结 LM，episode/程序/组合分层，以后验和 utility 选，成功/失败更新。阈值经验化，C.7 有共现误作前提；56秒不计采集，四环境总分不代同预算替代。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Affordance RAG: Hierarchical Multimodal Retrieval with Affordance-Aware Embodied Memory for Mobile Manipulation](https://arxiv.org/html/2512.18987v1)

§IV-B、§V-B/D、§VI-A/B：语义取回后按可抓放性重排；40次 Stretch 2 局部试验中完整流程与仅移除第3步 Affordance Score Reranking (ASR) 的同路消融 R@5 同为94、成功率70→85，BEiT-3是另一组79/45，人还须从top5选择。预探索及语言/执行链另计，不授动态环境或安全。

仅报告。保留人工 top5 协议下的抓放重排证据，不改独立执行 gate。

### [Context-Aware Initialization for Reducing Generative Path Length in Diffusion Language Models](https://arxiv.org/html/2512.19004v1)

§4.2–4.4、§5/T1：AR 先验 token/embedding 注入与 remask；LLaDA-8B/Fast-dLLM、7/8B 辅助、GSM8K 128例。硬注入 NFE 79.12→51.70，strict 0.3594→0.2266，宽抽取更退；要计辅生成和重修，不授保质 E2E 加速。

仅报告。少步伴质量退步，不作为默认初始化建议。

### [PEAK: A Performance Engineering AI-Assistant for GPU Kernels Powered by Natural Language Transformations](https://arxiv.org/html/2512.19018v1)

§3.2–3.4、§4、§5.1/5.3：自然语言变换与编译、参考验证、性能分责，三后端/16变换矩阵乘。某工作流性能搜索占九成，编过不等数值或速度过；参数采样不证明所有 shape、全部数值或净费用。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [The Erasure Illusion: Stress-Testing the Generalization of LLM Forgetting Evaluation](https://arxiv.org/html/2512.19025v1)

旧局部及 §4.2–4.3、§5、§6.1/§7 非操作性评价：原遗忘样文字与语义邻近但不重合样本分账；三模型/三类数据/七指标，具体读小说局部；旁路标签与筛选偏差不授真实知识删除量、合规或风险认证。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Population-Evolve: a Parallel Sampling and Evolutionary Method for LLM Math Reasoning](https://arxiv.org/html/2512.19081v1)

§3、§4.1/4.3–4.5：候选跨轮共享再多数决，不是独立 BoN；HMMT60／AIME与BRUMO各30，多开源模型和DSER多跑。群内关联与同错仍在；各群 token、调用和墙钟都算，不能定通用预算。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [AWPO: Enhancing Tool-Use of Large Language Models through Explicit Integration of Reasoning Rewards](https://arxiv.org/html/2512.19126v1)

§3.1/3.2、§4.1–4.3：工具结果和 reasoning judge 分优势，依方差/难度调制再裁剪。Qwen3 1.7B/4B/8B、BFCL/APIBank/MMLU-Pro，去难度权重降幅异；额外判题与校准计费，不授过程 faithful 或未知工具泛化。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [QuCo-RAG: Quantifying Uncertainty from the Pre-training Corpus for Dynamic Retrieval-Augmented Generation](https://arxiv.org/html/2512.19134v1)

§3.2–3.4、§5.1–3、§6.1/Limitations：输入实体低频与生成实体共现互作检索触发，非事实权威。Hotpot/2Wiki各1000、OLMo真语料与他模型 proxy 分开；0.5B triplet 模型、索引与请求成本，别名零共现误触。

仅报告。同一协议下的触发对照不赋零共现以事实/幻觉裁决权限。

### [Beyond Sliding Windows: Learning to Manage Memory in Non-Markovian Environments](https://arxiv.org/html/2512.19154v1)

§4.1–4.3、§5、App.D.1：固定栈内保留/移除作为动作，比较不足窗与 oracle 窗；稀疏必要历史能省，但不可观测 reward machine 破坏值一致性。额外记忆决策与不可逆遗忘不消失。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Volley Revolver: A Novel Matrix-Encoding Method for Privacy-Preserving Deep Learning (Inference++)](https://arxiv.org/html/2512.18646v1)

同作者[2201.12577v1](https://arxiv.org/abs/2201.12577v1)与[11月 v8](https://arxiv.org/html/2201.12577v8)的块矩阵乘、彩色通道跨密文已存在。本次 §I-C/§IV 只新增同一灰度图/单通道按列跨密文。每列槽位、归并和更多密文费用仍在。§V MNIST 的 28×28、32张/密文、40vCPU/287秒等与旧值吻合，不是高分辨率或本次跨列路径的独立实验。

仅报告。新容量方案尚缺独立测量；不把旧实验作书稿正证。

### [Explainable and Fine-Grained Safeguarding of LLM Multi-Agent Systems via Bi-Level Graph Anomaly Detection](https://arxiv.org/html/2512.18733v1)

只采防御性证据，§4.2/T2/Limit：句和 token 的分层异常信号、主题辅助，对照发现直接均匀合成或不融合并非等效；仿真拓扑/模型漂移、有误报和额外计算，不授所有多 Agent 系统安全。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Efficient Jailbreak Mitigation Using Semantic Linear Classification in a Multi-Staged Pipeline](https://arxiv.org/html/2512.19011v1)

§5.3–6 有限测试的低成本前筛与后续分层、误报和总耗时，线性单组件和整个筛选流水分账。低开销是受测选择点，零观察拒绝失败并非普遍安全；不展开对抗输入、实验步骤或复现。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [JEPA-Reasoner: Decoupling Latent Reasoning from Token Generation](https://arxiv.org/html/2512.19171v1)

§3–4、§5.2、§6.2/T6：在 latent space 推进 reasoner、以另训 talker 读出文字。694M+198M、CFG/8-shot GSM8K，若干比较模型训练不同、缺同协议 COCONUT；第二模型、训练/解码频率均付费，多线程尚非实证。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Semantically-Equivalent Transformations-Based Backdoor Attacks against Neural Code Models: Characterization and Mitigation](https://arxiv.org/abs/2512.19215v1)

实际安全反证仅局部深入。复用旧 §5 及独核非操作性结果：语法与语义常规门禁通过不能当供应链可信，归一化仅部分缓解且受所测语料和检测器限制。只保防御审计与信号权限，不读/转述绕过或复现。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Towards Minimal Fine-Tuning of VLMs](https://arxiv.org/html/2512.19219v1)

§3.2–3.3、§4/T1、§5：仅视觉 span/value 路径和选出头加适配；Qwen2.5-VL 7B/72B、LLaVA 及 grounding 与纯文本条件；报告的 FLOPs 是 adapter-only，需在线识别 span 且不能像普通 LoRA 一样折权重。质量随图文比例、头选择和 workload；不把少训练参数签净速。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Identifying Features Associated with Bias Against 93 Stigmatized Groups in Language Models and Guardrail Model Safety Mitigation](https://arxiv.org/html/2512.19238v1)

安全反侧加深 §7.3/8：美国视角 SocialStigmaQA 的93身份及三组 guard/model，平均残留与结构性相关不能合并；分类器信号不是意图识别或偏见已移除，跨文化和组合仍待验，不采用更强结论。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Small Language Models as Compiler Experts: Auto-Parallelization for Heterogeneous Systems](https://arxiv.org/html/2512.19250v1)

§2–4、Limit：小模型提出依赖解释/候选并由验证器筛，11 kernels/376 tests；和 CPU LLVM/GCC 的平均、不同目标 GPU 上限及局部 Triton 对照不等同域。测试和 sanitizer 发现部分错误，不证语义全域，搜索与验证编译约几十秒不是 JIT 预算。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Causal-Guided Detoxify Backdoor Attack of Open-Weight LoRA Models（仅防御性证据）](https://arxiv.org/abs/2512.19297v1)

实际安全反证仅局部深入。复用旧 §5 的权重可得且原训练数据不可得条件与独核的六 adapter 边界：已发布适配器应独立验来源、基模及任务表现和误触，不以常规功能通过自证安全。这里只保防御结论，未读/转述攻击步骤或检测绕过。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Alternative positional encoding functions for neural transformers](https://arxiv.org/html/2512.19323v1)

§2–4：三角/方波/锯齿是不同周期/斜率与离散化选项；单 RTX6000 Ada/固定 Transformer 小规模翻译；有限验证不授延长上下文、任意维度更稳或理论最优。只报告可试参数分支。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [PENDULUM: A Benchmark for Assessing Sycophancy in Multimodal Large Language Models](https://arxiv.org/html/2512.19350v1)

§III、§IV-A/B、§V-C/D、§VI：中立/被影响情形分开，同图片同题检查改变方向，不拿总 VQA 准确率代事实稳定性。约750图/五模型、judge 与人工标注相关评定；语言措辞、图像难度、模型系列共变不授单尺度安全或模型规模因果。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [EchoTrail-GUI: Building Actionable Memory for GUI Agents via Critic-Guided Self-Exploration](https://arxiv.org/html/2512.19396v1)

§3.2–3.4、§4.1–3/T3：critique 筛探索轨迹、检索相似 UI 状态再注入；AndroidWorld/AndroidLab、Qwen2.5-VL-72B 与 GPT-4o，去 critic 低于无记忆对照。采集/评判/检索另费，UI 版本漂移与错误检索未消，不授执行资格。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Attention Is Not What You Need: Grassmann Flows as an Attention-Free Alternative for Sequence Modeling](https://arxiv.org/html/2512.19428v1)

§3.2、§5–6：固定维度/窗口下混合形式随 L 线性；WikiText2 PPL较差且 L≤256 现实现每步更慢，SNLI 共同 DistilBERT 骨干并非端到端无 Attention。保局部几何 mixer 设计，不授替代 Attention 的长程证据或实测收益。

仅报告。局部形式复杂度与实测反退并存，不替换长程注意力。

### [dMLLM-TTS: Self-Verified and Efficient Test-Time Scaling for Diffusion Multi-Modal Large Language Models](https://arxiv.org/html/2512.19433v1)

§3.3–3.4、§4.1–4.3：候选轨迹按早期反馈扩剪，另对优先轨迹做细化，使用同一模型的理解 head。三 dMLLM/GenEval，对照线性搜索；N+T是作者搜索策略的主成本近似，不含全部 verifier/candidate 操作，共享模型偏差和早剪错失另计。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [D²Pruner: Debiased Importance and Structural Diversity for MLLM Token Pruning](https://arxiv.org/html/2512.19443v1)

v1 Methodology与Experiments/T4：位置偏差后再以空间/语义图挑结构多样保留项；四视觉语言模型、理解与定位分开，所测 LLaVA-NeXT-7B 中 5.09× prefill 仅对应进取保留率且总时延比更低、POPE F1有退。图构造/细项漏检不能省略，不授普遍无损。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [CASA: Cross-Attention via Self-Attention for Efficient Vision-Language Fusion](https://arxiv.org/html/2512.19535v1)

真实 owner 差额加深；§3.2/3.3、§4.2–5：当图视觉与随后局部文本在注入层共享分母，主干仍只更新文本；图的 FFN 更新可提高局部细节但有成本。九图文任务、另用 Live-WhisperX-526K 的2fps字幕，不能由它证明旧图可无损回溯、任意视频时钟或线上 SLO。

整合。既有固定视觉 KV 独立分母之外，多了视觉与短局部文本共分母、主干文本跨图的分工。

### [Increasing the Thinking Budget is Not All You Need](https://arxiv.org/html/2512.19585v1)

§3–5、Limit：Qwen3两规模/DeepSeek蒸馏模型、单 AIME24，选较长单路径不必比多样采样或一次反思划算，第二次反思与更多平行轨迹也有反退。模型的隐藏 token/明文预算/API 次数不等价，不授「更多思考无用」。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [KerJEPA: Kernel Discrepancies for Euclidean Self-Supervised Learning](https://arxiv.org/html/2512.19605v1)

§3.4–3.6、§4.1–4.2、§5–7：Gaussian LeJEPA 是核/先验特例，sliced MMD/KSD 的分析与无采样 score 先验有不同成本。A100 BF16、ViT-s/8、ImageNette/800 epochs 等条件，核/带宽切换及复杂先验计算仍需扩规模验证。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [RAPID-LLM: Resilience-Aware Performance analysis of Infrastructure for Distributed LLM Training and Inference](https://arxiv.org/html/2512.19606v1)

§4.1–4.3、§5.2–5.5、§6.1：trace/内存可行性过滤再做网络/软链路模型，故障压力可让最优配置改变。公开 Llama/GPT reference 和小 DDP/模拟器校准；64卡软降级是仿真，图注 SXM与正文PCIe 叙述不齐，不报严格硬件倍率或实际容灾。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Bottom-up Policy Optimization: Your Language Model Policy Secretly Contains Internal Policies](https://arxiv.org/html/2512.19673v1)

§3.1、§4、§5.1/5.3：残差分量经共享 unembedding 得层/模块代理 policy，早训下层后回真实输出；Qwen 等数学实验按原 RL 对照，过久对底层优化会崩，不把内部读出当可独立行动或保证因果分解。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Robotic VLA Benefits from Joint Learning with Motion Image Diffusion](https://arxiv.org/html/2512.18007v1)

§3/§4.4–4.5/§5：额外光流未来图分支只训共享 VLM，部署仍用 action head；LIBERO/RoboTwin 与 Dobot Nova 5 实机分开，motion 编码有消融而第三人称遮挡仍限；多视角采集和训练不是免费，未签实机稳态 delay 或安全。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Specification and Detection of LLM Code Smells](https://arxiv.org/html/2512.18020v1)

§3/§4–5：把未固定模型身份、schema/资源计账等变成实际静态可查 predicate；200个开源项目，有人工精确率抽核；moving alias 重复放大告警，未验证后果因果或通用完整性，静态通过不授生产安全。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [CoPE: A Small Language Model for Steerable and Scalable Content Labeling](https://arxiv.org/html/2512.18027v1)

§4–6/§8，训练共享样本在矛盾政策下读标签，区别固定 harm 类别，双视角生成边界样本；Gemma2-9B LoRA、英语、七测量区，策略歧义、制备/推理费、版本与对照受限，不授任意政策和安全放行。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Embodied4C: Measuring What Matters for Embodied Vision-Language Navigation](https://arxiv.org/html/2512.18028v1)

§3.4/§4/§7，约1100一问一答及58闭环任务，三种具身场景/改变传感配置，共同判空间与时间不只测语义。通用与专用模型接口不完全等价，领域和有限场景控制不了模型规模归因，不授实机迁移。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [From Prompt to Product: A Human-Centered Benchmark of Agentic App Generation Systems](https://arxiv.org/html/2512.18080v1)

§3.1/3.3、§4.3–§5.2，96提示、摘要三平台/288产物与205人/1071筛后比较，局限段另称四平台，与主结果口径不合，不外推。单次生成、交互可用性/好看/信任分账，不把人工受欢迎代完整可用或质量排名。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Rethinking Multi-Agent Intelligence Through the Lens of Small-World Networks](https://arxiv.org/html/2512.18094v1)

§2–3 的可控 debate 将连通拓扑与一致轨迹分开，局部结果是共识过程较稳定而非准确率/成本都赢；按语义不确定度重连主要是扩展设计，不授动态条件下已测或收敛必正确。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Efficient Mixture-of-Agents Serving via Tree-Structured Routing, Adaptive Pruning, and Dependency-Aware Prefill-Decode Overlap](https://arxiv.org/html/2512.18126v1)

§4.1–4.3/§5.1–3，层级稀疏、置信早停、依赖允许的增量 prefill 三处新增切分。单并发 SGLang 改造读 latency，大批 vLLM 适配测质量，不合并口径；共识同错、重复合并和调度开销仍在。

整合。仅补跨 Agent 的真实 Decode 前缀按槽预填、后继生成待所有槽结束，不重复拓扑。

### [PermuteV: A Performant Side-channel-Resistant RISC-V Core Securing Edge AI Inference](https://arxiv.org/abs/2512.18132v1)

§IV–V 防御净效力，硬件隐藏时间结构在 FPGA 有面积/运行开销测量，小环效力弱、内存 locality 有代价。仅受测边缘推理/物理观测模型，不公开操作性测试或攻击，不授全部泄露通道或生产硬件。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Optimal Software Pipelining and Warp Specialization for Tensor Core GPUs](https://arxiv.org/html/2512.18134v1)

实际差额深入 §4、§5.1–5.4、§6.1/6.3。外层由小到大检查 II，定 II 联立时刻与 warp；H100/B200/CUDA13.0前反向 attention 实测是手工 lower，Blackwell 候选满足模型仍被 ptxas 溢出，压预算重求反侧。tile、动态等待、真实 layout 延迟和求解全费另计。

整合。接 Prism 的结构/映射分工，新增固定循环 II 检查与联立 warp 分工。

### [Making Strong Error-Correcting Codes Work Effectively for HBM in AI Inference](https://arxiv.org/html/2512.18152v1)

§3.1–3.3/§5.1–5.6，控制器短内码→长外擦除与差分 parity，标准32B事务；独立随机 BER/三个8K模型，SCALE-Sim+DRAMSim3的模拟、ASAP7综合非实硅，干净BER也有吞吐税，重要位选择损质量。Ch54 实承长码异常路径，已有覆盖；不混 2026 后续实现口径。

已有覆盖。已有短内码、长外擦除、差分 parity 与异常缓冲。章节中不同实验口径不回填 v1。

### [Propose, Solve, Verify: Self-Play Through Formal Verification](https://arxiv.org/html/2512.18160v1)

§3–§6.3 正式验证任务与解的自生成、求解率牵制样本难度、expert iteration；Verus 三组，Dafny2Verus 和 MBPP/HumanEval Verified，正式证明限给出的规格，不能补题意/规格完整。多轮模型/检查调用须计，不套倍率到一般软件工程。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [NL2CA: Auto-formalizing Cognitive Decision-Making from Natural Language Using an Unsupervised CriticNL2LTL Framework](https://arxiv.org/html/2512.18189v1)

核心 Critic Tree 排查 NL→LTL 再交符号规则的轨迹/核评段，专家和规模化 LTL 对照另于约70 trials 人类访谈模拟；执行的 LTL 不证原叙述意图一一对应，critic+符号工具、数据和工序额外付费。不推通用自主或真实驾驶。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [External Hippocampus: Topological Cognitive Maps for Guiding Large Language Model Reasoning](https://arxiv.org/html/2512.18190v1)

§2–3：投影轨迹提出停滞代理，利用不同生成设置干预而不改权重；两小模型 FP16、关闭 cache、500题等配置，时延不等生产基线，“能量/旋涡”是拟合解释，不是物理或因果机制。关闭推广，保可检诊断。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [TraCT: Disaggregated LLM Serving with CXL Shared Memory KV Cache at Rack-Scale](https://arxiv.org/html/2512.18194v1)

§3.3–3.5/§4.2/§5.1–5.4，非一致 CXL 与 prefill→decode 的交接同 rack prefix cache，共享地址不是发布；两台 A6000，Dynamo 0.5.0/vLLM 0.10.1.1，DeepSeek-R1-Distill-Llama-8B，同48GB LMCache、无缓存 NIXL，禁 GPU prefix。固定输出3 token 与合成分评；元数据同步、CXL 带宽及恢复未由吞吐签完。

整合。PD 交接与前缀复用共池，通用物理一致性仍由 Ch54 拥有。

### [Stable and Efficient Single-Rollout RL for Multimodal Reasoning](https://arxiv.org/html/2512.18215v1)

§4/§5.1–5.4，原 multimodal 单样本 rollout 失稳，按 entropy 重调 advantage；Qwen2.5-VL-3B/7B、vanilla/group baseline，对 entropy loss/KL 等有消融。步数、tokens及总 compute 不同；停止 collapse 不等目标归因或任意设置同质。

仅报告。保留视觉单 rollout 的稳定性条件，对照未分离全部训练费或目标影响，不变更当前基线选择。

### [Investigating Spatial Attention Bias in Vision-Language Models](https://arxiv.org/html/2512.18231v1)

§3/§4/§7，对图像左右排序和自然图/密UI分切片，阿语模型反侧否定简单阅读方向解释，不能由未找到标注规则授结构性因果。生成长度、模型族与样本偏见仍影响，“先描述”不是内部 attention 充分证据。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [SG-RIFE: Semantic-Guided Real-Time Intermediate Flow Estimation with Diffusion-Competitive Perceptual Quality](https://arxiv.org/html/2512.18241v1)

§3、§4.1–4.3，冻结 coarse flow，另从 DINOv3 注入语义残差信号，比较流插帧与扩散的感知/费。Vimeo90K→SNU-FILM，受 coarse flow 和运动外推限制，不能从局部感知/速度签真实 motion 或所有扩散优势。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Loom: Diffusion-Transformer for Interleaved Generation](https://arxiv.org/html/2512.18254v1)

§3.1–3.4/§4.1–4.4，Bagel 全量适配、文本先计划、历史帧以有限采样与局部实体条件约束；50K 交错教程数据与图像序列评价，主要模块 ablation 在图到交错绘画局部。GPT-4o及有限人工不是状态一致证明，训练/历史回取和错帧必须计费。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [MSC-180: A Benchmark for Automated Formal Theorem Proving from Mathematical Subject Classification](https://arxiv.org/html/2512.18256v1)

§3/§4，180个 Lean4 题按60支类/难度分，pass@32 另报覆盖及变异。每类三题小分母，专家筛不校准所有难度，领域变异不能单因证明记忆或泛化机制；可用于发现总分遮蔽，非知识清单。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [VPI-COCO](https://arxiv.org/abs/2512.18264v1)

具体隐私边界深化 §4/§5/T2/§7：522图同分隐私与非隐私问答、画质另报，三模型同目标条件有收益但模型间迁移弱。视觉相似、特定问题和不泄露隐私三者不等同；只采防御性衡量，不转述配置或遮蔽方法。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [LiR 3 AG : A Lightweight Rerank Reasoning Strategy Framework for Retrieval-Augmented Generation](https://arxiv.org/html/2512.18329v1)

§4、§5.2–5.4，轻量 rerank 后按支持证据做局部结构化构造，不只是提出 reranker 参数；单组移除退化只限受测多跳 QA，消融与预算非完全等，额外检索/重排/构造不可漏，不授支持必真。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Towards Efficient Agents: A Co-Design of Inference Architecture and System](https://arxiv.org/html/2512.18337v1)

§5/§6.1/6.4/6.6，调度在交互多轮按压力调短请求与前缀复用，和压缩、投机、大小模型协作分评。7B TP2/128K/4 sessions/10–30轮与38B+7B全栈不同，SJF/FCFS的单配置不授任意到达或质量等价。

已有覆盖。要采用的 shadow price、短作业/前缀局部性和独立容量门已在正文，四件套和未闭的控制实现不改变该论点。

### [Theodosian: A Deep Dive into Memory-Hierarchy-Centric FHE Acceleration](https://arxiv.org/html/2512.18345v1)

§III–IV/§V-A/C.2，CKKS 原 pipeline 的 memory wall、低利用率与适配 L2 的 batching；RTX5090和加密 ResNet20/HELR对照区分 bootstrap 与全管线，limb/带宽与图捕获付费，未测 LLM、密码学安全或大规模租户。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [LLM Agents Implement an NLG System from Scratch: Building Interpretable Rule-Based RDF-to-Text Generators](https://arxiv.org/html/2512.18360v1)

§2–3.4/§3.6：agent 输出可编辑规则程序而非每次直接生成，单元测试参与综合，WebNLG/OpenDialKG呈幻觉与流畅性折衷。生成测试/人设设计混杂，合成测试不代真实正确性，不授端到端新域。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Efficient Zero-Shot Inpainting with Decoupled Diffusion Guidance](https://arxiv.org/html/2512.18365v1)

§3–4.2/T6，零样本图像补全的概率近似不通过 denoiser 反传，开销移到额外前向；FFHQ/DIV2K不同掩膜，复用前一步减少计算但部分质量反退。不同观测模型、NFE和内存贸易不签普遍 image editing 或同质量净加速。

仅报告。无反传与额外前向的有限取舍不更改通用采样器默认。

### [Towards Guided Descent: Optimization Algorithms for Training Neural Networks At Scale](https://arxiv.org/html/2512.18373v1)

完整论文抽象、§4.8/§6：不是给已有优化器排历史名词，具体反侧是等局部任务下的 Shampoo 小样本噪声/初值不稳、静态几何无法解释 EMA；Rosenbrock 和随机投影 CIFAR-10 不授现代大模型优化器定理或训练收益。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [AraToken: Optimizing Arabic Tokenization with Normalization Pipeline and Language Extension for Qwen3](https://arxiv.org/html/2512.18399v1)

§3–5，以阿语正字归一改变 BPE/Unigram fertility，并有词表扩展+子词初始化、选层解冻，Qwen3-0.6B/100K/800步验证损失是局部适配。语义、变体、对其他语言的兼容须再验；不是更小任意上下文代价。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [AmPLe: Supporting Vision-Language Models via Adaptive-Debiased Ensemble Multi-Prompt Learning](https://arxiv.org/html/2512.18411v1)

§4/§6.1–6.3，区分 model–prompt 与 sample–prompt 失配，以样本提取条件动态加权多模型；15分类数据 base/novel/OOD，增益与多个 encoder 的推理/适配费相伴，模型规模/权重共变，不授因果或端到端无损。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [MoE Pathfinder: Trajectory-driven Expert Pruning](https://arxiv.org/html/2512.18425v1)

§2.1–2.3、§3.2/§4.1–4.4，按跨层活跃专家路径与重构权组合全局保留，非层均匀。Mixtral-8x7B/base+instruct及局部任务，强裁剪质量会退，profile/全图费用另计；不证明全架构最优或真实净速。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [VeruSAGE: A Study of Agent-Based Verification for Rust Systems](https://arxiv.org/html/2512.18436v1)

v1 Abstract/§3–5，849题来自8 Verus Rust系统，scaffold/工具与基模能力分账，复测有部分偶然恢复，归纳不变量等仍困难。验证通过只对固定规格，时间/API 人力和参考可达性不能省，也不等原系统安全。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Secret mixtures of experts inside your LLM](https://arxiv.org/html/2512.18452v1)

§3/§4/App.A，比较字典稀疏分布与 Gaussian 反例，说明 dense MLP 的条件可蒸馏性；Pythia70/410M和Gemma270M中间一层、WikiText103激活，局部拟合/共享专家/低秩 router 不能证明全模型原本执行 MoE 或真实推理加速。

仅报告。单层拟合不能作为全模型隐式执行机制或服务部署依据。

### [Weight Transformations in Bit-Sliced Crossbar Arrays for Fault Tolerant Computing-in-Memory: Design Techniques and Evaluation Framework](https://arxiv.org/html/2512.18459v1)

§III–V，依据 stuck-at 状态做位切片权重映射，替代直接近似查表，8b ResNet/ViT、CIFAR和ImageNet、已知注入0–5%故障。mapping/LUT测试和变换逻辑付费，硬件分析非实片，不能迁移任意故障分布或 LLC/HBM。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [SWE-EVO : Benchmarking Coding Agents in Long-Horizon Software Evolution Scenarios](https://arxiv.org/html/2512.18470v1)

§3–5，7成熟Python仓、48由 release notes 构造的多文件演变，支持部分测试通过与完整要求分账；和 SWE-Bench Verified 不是同任务/风险人口，已有表示任务构造和测试覆盖局限，不授因果长程量尺。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [STORM: Search-Guided Generative World Models for Robotic Manipulation](https://arxiv.org/html/2512.18477v1)

§III–IV 模型提出动作、生成可视 rollout 再 MCTS 并重规划；Bridge→WidowX/SimplerEnv，reward预测 ablation 不是剥离全部子模块，FVD 与动作可行性独立，模型误差随深度/出界积累，仿真不授实机安全。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Large Language Models as Discounted Bayesian Filters](https://arxiv.org/html/2512.18489v1)

§3–4，参数切换的离散/连续探针和模拟 Agent 将先验失校准与指数折扣误差分开；Llama/Mistral/Gemma的 base/instruct 共比，拟合折扣不是内部实现，提示重校和窗口费仍在，控制实验不代业务信念真值。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Adaptive-VoCo: Complexity-Aware Visual Token Compression for Vision-Language Models](https://arxiv.org/html/2512.18496v1)

§3/§4.1–4.3，按视觉token统计/attention方差估复杂度，在共享 encoder/base 下预测压缩率并训 rate loss。七常规图文集，外聚合工具不能当严格同信息对照；额外率头及图像运动/细节漏失，指标不授实际 serving 预算。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [GTMA: Dynamic Representation Optimization for OOD VLMs](https://arxiv.org/html/2512.18504v1)

§3.2/§4.1–4.4，线上优化连续伪词而非认固定词表失配，OpenCLIP ViT-B/16/十优化步及1–16shot；自建 VISTA-Beyond 和 ImageNet-R，不从同任务提升推 modal asymmetry 唯一原因；增加推理时梯度/语义 regularization 和已知类回归。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Neologism Learning as a Parameter-Efficient Alternative to Fine-Tuning for Model Steering](https://arxiv.org/html/2512.18551v1)

§3.1/§4.1–4.5，训练一个 token 向量、以显式 token 作为作用域条件，和 LoRA/直接提示分开；LIMA 合成偏好、长短等属性，LoRA 有重复输出反侧。少参数不能代模型协议与净延迟；模型会自己编造新词解释。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/html/2512.18552v1)

只采训练及防御性评价 §2.1/§3.1–3.3/§5.2：沙箱缺陷修复的 proposer/solver 以可执行测试建学习人口，CWM-sft 32B、SWE-Bench Verified/Pro、同角色子集对照；给 oracle 会奖励测试适配，未证部署安全或任意生产仓泛化。不记录缺陷注入操作、代码或执行细节。

仅报告。保数据生产与测试验收的条件反侧，不改生产安全或训练权限。

### [VizDefender: Unmasking Visualization Tampering through Proactive Localization and Intent Inference](https://arxiv.org/html/2512.18853v1)

安全反侧仅影响域；§6、复用原作者与相邻日独核的§4/附录：图被改的位置是证据，意图是需额外上下文的推断，不能互代。有限可视化及人工编辑实验，不授图无标记安全或意图归责。

仅报告。保可观测定位与意图推断的边界，不赋模型或图像标识真实归责权。

### [Generation of Programmatic Rules for Document Forgery Detection Using Large Language Models](https://arxiv.org/html/2512.19228v1)

§VI与相邻日已核的 IV-B4/TII、V-B3/TVI 局部：同模型不同语料的可执行性反退，代码专长不保证适配文档属性检查；Llama3.1/OpenCoder 8B、德国文档上下文/分阶段优化，未配齐计算与语料，不授通用因果或真伪认证。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [SafeMed-R1: Adversarial Reinforcement Learning for Generalizable and Robust Medical Reasoning in Vision-Language Models](https://arxiv.org/abs/2512.19317v1)

只采防御效力 §5/§6：测 OmniMedVQA 八成像类、Qwen3-VL-4B，干净分与受干预分分报，显式推理型和普通指令型不等同对照；认证只覆盖模型化扰动条件，并非临床、诊断或任意输入安全。未采操作性测试/训练细节。

仅报告；采用限于上述具体问题、对照和费用边界，不据此改变长期基线。

### [Recontextualization Mitigates Specification Gaming without Modifying the Specification](https://arxiv.org/html/2512.19027v1)

[10-14 作者公开原帖](https://www.alignmentforum.org/posts/whkMnqFWKsBm7Gyd7/recontextualization-mitigates-specification-gaming-without)已有机制、off-policy 和指令遵从反侧。正式 v1 E.2/E.3 局部说明正则非只靠 prompt 语义，单环境探索不当新算法。此次仅收 E.6：独立语料正则在受测 IFEval 工作点缓解约 2/3 原遵从损失，高权重损训练收益。无通用修复或安全保证，不传播复现。

仅报告。只给指令遵从代价和有限缓解作证，不升级策略或安全机制。

## 5. 缺口与下一步

本窗普通可执行待办：0。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。缺口不计为零命中或 Coverage/Evidence 通过。

- **版本公开权限。** [SPatch](https://arxiv.org/html/2512.18060v1)、[LogicReward](https://arxiv.org/html/2512.18196v1)、[持续学习量化](https://arxiv.org/html/2512.18934v1)、[GenEnv](https://arxiv.org/html/2512.19682v1) 的具体机制并非关闭；精确 v1 公告和早稿可否公开必须分开。具名候选涉及作者目录只显示月份/无日期或 OpenReview 校验，后会议 PDF 的内容/标签不证早稿当日。接受可独立取得的带日期公开记录、历史正文或本日重要增量，见[过程 §3/§5](../_sources/daily-20251224/REPAIR_20261121.md#5-排除跨日和官方触发收束)定点重开；不绕过平台限制。
- **旧跨日及新四身份。** 已能排出本自然日之后的不截断；剩余跨日以本日档具名身份和上下界为准，包括 22208 Moxin、20662 实验配置，以及补查 20674、22195、22199、22200。不以组合区间含有 12-23 就授该日。接受关联精确 v1 的当期 new 公告、同一内容的有日期公开正文或可验证更紧上下界，只重开相应身份。
- **18730 中心印式争议。** §4 所列反例与 §5 KL 方向不能只靠原论断消失。接受作者校正的同版本勘误或独立可复算证明与原假设-结论闭环；只重开该推导及采用命题。
- **历史官方目录与受限材料。** OpenAI/Anthropic 主 Research、Google publications、Qwen/Hunyuan/MiMo 等真实日级切片与 MiniMax 具体公开制品仍有限；现有可读原件不替缺层。接受各源历史分页、官方日级 feed、可证确切的档案原件或必要公开制品；只重开具名渠道和事件。操作性攻击、漏洞利用/复现、绕过或双用途细节不作恢复目标。

窗外或同家族旧线索：Seed Prover 1.5 技术报告在 BJT 12-22 的 arXiv 包络、官博明标 12-24，不混记。Kimi 0.67/0.68 分属 BJT 12-22/12-24；SAM Audio 厂商 12-16、18725 会议 online 12-17、18634 和 18736 NeurIPS 早稿不由 arXiv 索引重新首发；19027 只计正式补充证据。已有证明晚于本日的记录以及 v2/v3 线索不会扩大本轮。

## 6. 复核

复核者：01a1fdad-47e9-79a3-8565-0a89375954ea
结论：通过

同一独核者检查了旧十四源复用边界、早段四组主题的实际末页和精确身份、旧 47 个当日包络与新增具名漏项、全部拟收的准入和必要证据。安全与设计反侧、明确早稿和当前标记定点复核；以范围外 DDR5、代码排行榜、综述、单浏览器先导以及 2511 制品等分层抽核未入选项，不把宽列表、未取附件或未公开内容说成已验。七处书稿均由作者现场保存并自读，由同一独核者从磁盘复核实际段落及两侧。

[本轮独立复核记录](../_sources/daily-20251224/REPAIR_REVIEW_20261121.md)的 R17 记录实际进行中稿六部分通过，以及 85 条候选、原 §4、限定差异与引用的检查；最终磁盘核验保存在同一独核记录。机器检查只校验格式与可判定的一致性，不代替语义、性能或安全复核。
