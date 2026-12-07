# Daily Research — 2025-02-12

**规范：** V3
**窗口：** 2025-02-11 ～ 2025-02-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:57:45+08:00

## 1. 结论

当窗 61 个去重材料家族（59 个首次可确认的正文事件及 2 个重要修订），标准审阅 55、深入审阅 6；已核两处 Books 实际改动，其余 5 项明确比对为已有覆盖，剩余留报告或外部保留。历史站仍有恢复限制，§5 的外部保留不支持正面结论。未复现实验、运行 artifact 或签发生产性能。

- **投机草稿、KV 候选和 expert 预取都只提出候选，但验收权限不同。** 重分词的一步拒绝采样要用真实 proposal 质量；词表交集要先归一；专家预取则只改变权重到达的时机，不能替 router 决定算哪一支。现已在 Ch48 补上精确首 token 路径合并与块级边界。
- **训练越多不自动意味着保留更多能力。** 固定 replay 比例仍可能反复消耗极小旧池；现已在 Ch28 记录旧样本池、比例和复用需要分开绑定，并以原域/目标域验证。数学推理的重复采样同样不能用最终答案自动判分代替过程有效性。
- **看见一个数提高，先检查分母和机制。** XPUTimer 的部署覆盖、开销实测与根因确认是三类证据；PRM 测验和零样本负结果只支持所披露人群，视频蒸馏基线步数的修订更不是新的性能实测。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[相邻 02-14 归档](https://web.archive.org/web/20250214164852id_/https://openai.com/research/) 的 OpenAI 模型/研究条目；[Deep Research](https://openai.com/index/introducing-deep-research/) 与 [GPT‑4.5](https://openai.com/index/introducing-gpt-4-5/) 定点读首发/更新 | 受阻 | 档案为专题卡而非逐日索引；限日 `site:openai.com` 与具名原件未查得本窗新机制，尚缺覆盖 02-11 的历史索引。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与[窗内归档 02-11T00:24Z](https://web.archive.org/web/20250211002424id_/https://www.anthropic.com/research)，定点核 [Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index) 与 [Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet) 的当时主题范围 | 受阻 | 窗内归档时段未覆盖整日，当前目录不回放日期；02-10 Economic Index 是用途统计，02-24 命中窗外，缺覆盖窗尾的历史目录。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 与 [Google Research Publications](https://research.google/pubs/)；[DeepMind 02-09 归档](https://web.archive.org/web/20250209190308id_/https://deepmind.google/research/) 与 [Google 02-06 归档](https://web.archive.org/web/20250206221838id_/https://research.google/pubs/)；同窗 DCA 去重，定点核 [100B VLM 目录](https://deepmind.google/research/publications/132991/) | 受阻 | 两个复原页均在窗前；100B VLM 02-11 只有目录摘要且同一正文归下一公告。未补齐两个研究目录的窗口日期层；依用户跳过单一指定家族。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[02-10 归档](https://web.archive.org/web/20250210135835id_/https://ai.meta.com/research/) 与 `site:ai.meta.com/research/publications/`、`site:ai.meta.com/blog` 模型/系统近窗检索 | 受阻 | 归档是窗前专题，没取得 02-11 可判日期覆盖；限窗检索未得已证新增，后续同主题内容不借作当窗。 |
| SRC-QWEN | [Qwen Blog 2025 年相邻页 3](https://qwenlm.github.io/blog/page/3/)（排到 03-24）至[页 4](https://qwenlm.github.io/blog/page/4/)（从 01-28 往前），关注模型、训练、多模态与推理技术 | 已检查 | 相邻时间边界夹住本窗，无同源技术发文；不计其它团队同名 Qwen 实验。 |
| SRC-DEEPSEEK | [官方新闻](https://deepseek.com/en/news/)、[模型档案](https://deepseek.com/en/transparency/) 与 [API 更新](https://api-docs.deepseek.com/updates/)；具名 R1 与本窗相邻的模型/推理变更检索 | 已检查 | 在所查相关模型/系统公告切片没有已证本窗重要事件；不声明旧 API 全量完整。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI) 与定点 [K1.5](https://github.com/MoonshotAI/Kimi-k1.5)/[MoBA](https://github.com/MoonshotAI/MoBA) 日期线索 | 已检查 | 约定主题切片无本窗发布；K1.5 与 MoBA 分居窗前后。 |
| SRC-TENCENT-HUNYUAN | 用户排除整源及关联材料；不访问、搜索、镜像 | 受阻 | 用户范围排除；不声称来源不存在或零命中，不自行恢复。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)、[GitHub](https://github.com/zai-org)、[发布说明](https://docs.z.ai/release-notes/new-released) 及历史 THUDM 只核 GLM 相关机制 | 受阻 | 近窗归档请求返回 2026-06-28；当前目录与限日检索未恢复 02-11 历史层，未证本窗事件。 |
| SRC-BYTEDANCE-SEED | [Seed 研究/博客](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 与 [GitHub](https://github.com/ByteDance-Seed)；只核基础/多模态模型、训练和 Infra | 受阻 | 近窗归档出来的是 2025-08-17 列表，未完整恢复 02-11 历史目录；原榜与限日检索未据此另增公司 release。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 与 [官方仓库](https://github.com/PaddlePaddle/ERNIE) 的 4.5／X1 版本线索；文心模型/训练近窗限日检索 | 受阻 | 实时入口到产品页，所请求历史入口返回 06-30 的 4.5 开源页，不能补足 02-11 覆盖。 |
| SRC-XIAOMI-MIMO | [小米 MiMo](https://mimo.xiaomi.com/) 及 [早期 7B 仓库](https://github.com/XiaomiMiMo/MiMo)；[仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 创建于 04-26 UTC，模型技术报告 2025-05 | 不适用 | 目标窗尚无该来源；不泛排小米其它团队。 |
| SRC-MINIMAX | [国际博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)（当前跳转 minimax.cn）、[GitHub](https://github.com/MiniMax-AI)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)（当前跳转 code.minimax.io）；确认 [MiniMax‑01](https://www.minimax.io/news/minimax-01-series-2) 为 01-15 | 受阻 | 近窗中文入口归档跳到 2026-06-03；其它当前列表未恢复 02-11 日期层，限日检索无可证新增。 |
| SRC-ARXIV | [02-11 官方 cs/new 历史榜](https://web.archive.org/web/20250211194652id_/https://arxiv.org/list/cs/new) 的 New/Cross/Replacement，以 12 分类和主题组合筛选，参见[原始入口、身份与停止线](../_sources/daily-20250212/DISCOVERY.md) | 已检查 | 归属不清的 Social Deduction 已单独隔离；仅声明已处理主题切片，未尝试全学科召回。 |
| SRC-OPENREVIEW | `SeCom`、`DeGF`、`Systematic Outliers`、`ProverQA`、`Dynamic Loss-Based Sample Reweighting` 的 ICLR 2025 同核具名条目；不扫会场或用户排除家族 | 受阻 | 精确论坛/两种 notes API 有 challenge；官方会期/公开规则及同核正式稿足以说明不把 arXiv 重刊当首发，但未还原精确 OpenReview 公开字段，见 §5。 |
| 表外：[IBM Research](https://research.ibm.com/blog/it-agent-benchmark) | ITBench 同名事件反查；只读作者早期正文 | 已检查 | 02-07 已公开同核心场景和测量，不作当窗首发。 |
| 补检：[站点限日检索](https://www.google.com/) | 分别限定 §2 的官网域与目标/邻日，以 model、release、training、inference、multi-modal、Agent 主题核原件；只作入口发现 | 检索受限 | 索引、日期过滤和分页不保证召回，不作不存在性证明；采用事实归各原始发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Accelerating LLM Inference with Lossless Speculative Decoding Algorithms for Heterogeneous Vocabularies](https://arxiv.org/html/2502.05202v1) | 2025-02-11 | 异词表的草稿无法直接沿用同 ID 的验收；原文给出对重分词首 token 汇总实际 proposal，以及交集重归一两种精确分支；2+2+3=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`；[Ch48 的 lossless 分布契约](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-要区分分布有限精度轨迹与任务结果) |
| [Robotouille: An Asynchronous Planning Benchmark for LLM Agents](https://arxiv.org/html/2502.05227v1) | 2025-02-11 | 只测逐步即时动作容易忽略待完成操作；引入计时器和可重叠子任务，重新评估闭环 Agent 的长程失败；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Optimizing Temperature for Language Models with Multi-Sample Inference](https://arxiv.org/html/2502.05234v1) | 2025-02-11 | 固定温度混淆候选多样性与崩坏；从无标签 entropy 转折估计多样采样温度，再按聚合器偏移；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [GSM-Infinite: How Do Your LLMs Behave over Infinitely Increasing Context Length and Reasoning Complexity?](https://arxiv.org/html/2502.05252v1) | 2025-02-11 | 长上下文总分不能区分噪声与计算负载；用可控计算图独立拨动操作数、干扰类型与长度；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Oracular Programming: A Modular Foundation for Building LLM-Enabled Software](https://arxiv.org/html/2502.05310v1) | 2025-02-11 | 把提示、导航与任务策略锁在同一流程不利于替换；用可重放选择点、独立搜索 policy 与示例分别表达；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [fMoE: Fine-Grained Expert Offloading for Large Mixture-of-Experts Serving](https://arxiv.org/html/2502.05370v1) | 2025-02-11 | 常驻专家太占显存，粗粒度卸载太慢；以逐层 expert map、早层 prompt 相似度与后续 gate 轨迹共同指导缓存/预取；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY`；[Ch54 专家暂存与跨层相关性](../../../../books/part-05-inference-system/54-gpu-memory.md#moe-expert-staging-可以消费时序与跨层激活相关性) |
| [BCQ: Block Clustered Quantization for 4-bit (W4A4) LLM Inference](https://arxiv.org/html/2502.05376v1) | 2025-02-11 | 一张低比特码本无法覆盖各块值形状；W4A4 PTQ 聚类 block 并为每类学习重构码本；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [XPUTimer: Anomaly Diagnostics for Divergent LLM Training in GPU Clusters of Thousand-Plus Scale](https://arxiv.org/html/2502.05413v1) | 2025-02-11 | 单层 profiler 容易把最后等慢 rank 的 collective 当根因；选择性插桩、后台事件和跨栈/局部诊断分离；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-TRACE`；[Ch69 从请求阶段走到 GPU 执行证据](../../../../books/part-06-ai-infrastructure/69-trace.md#从请求阶段走到-gpu-执行证据) |
| [Show-o Turbo: Towards Accelerated Unified Multimodal Understanding and Generation](https://arxiv.org/html/2502.05415v1) | 2025-02-11 | 统一多模态模型中图像掩码迭代和文本串行相互制约；用 Jacobi 文本轨迹和掩码图像轨迹做分段一致性蒸馏；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Sample-Efficient Reinforcement Learning from Human Feedback via Information-Directed Sampling](https://arxiv.org/html/2502.05434v1) | 2025-02-11 | 只看奖励会浪费偏好询问；在 Bayesian RLHF 中把偏好反馈对代理环境的信息增益计入探索；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Iterative Deepening Sampling for Large Language Models](https://arxiv.org/html/2502.05449v1) | 2025-02-11 | 独立重复采样不使用当前失败路径；迭代加深把续写和重试分配给尚未解决的轨迹；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy](https://arxiv.org/html/2502.05450v1) | 2025-02-11 | 监督动作示范有限且质量不齐；用同一 consistency policy 接续离线行为克隆/Q 学习和人工干预在线更新；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [LLM-Powered Decentralized Generative Agents with Adaptive Hierarchical Knowledge Graph for Cooperative Planning](https://arxiv.org/html/2502.05453v1) | 2025-02-11 | 全量共享 Agent 历史会淹没有效状态；将本地长期图和结构化简要通信分别消费；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [A Physical Coherence Benchmark for Evaluating Video Generation Models via Optical Flow-guided Frame Prediction](https://arxiv.org/html/2502.05503v1) | 2025-02-11 | 图像美感/文图契合不足以评价视频动力过程；用相同事件的可见条件与光流预测比对物理一致性；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Graph-Based Vector Search: An Experimental Evaluation of the State-of-the-Art](https://arxiv.org/html/2502.05575v1) | 2025-02-11 | 向量索引小样本胜出不能决定十亿规模；将初始化、图邻居多样化、内存/构建和定 recall 查询拆开比较；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [UbiMoE: A Ubiquitous Mixture-of-Experts Vision Transformer Accelerator With Hybrid Computation Pattern on FPGA](https://arxiv.org/html/2502.05602v1) | 2025-02-11 | 同一个 FPGA 计算块难兼顾注意力流式和专家权重复用；拆成 streaming attention 与共享线性引擎、独立缓冲和布局搜索；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [ARIES: Stimulating Self-Refinement of Large Language Models by Iterative Preference Optimization](https://arxiv.org/html/2502.05605v1) | 2025-02-11 | 迭代 DPO 可能只学独立好答案；把修订目标与受条件的旧答案绑定，串联生成偏好对；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Lossless Acceleration of Large Language Models with Hierarchical Drafting based on Temporal Locality in Speculative Decoding](https://arxiv.org/html/2502.05609v1) | 2025-02-11 | 单一查询数据库的命中率随负载变化；把 prompt/本次/跨请求 token 源按时间局部性分层，先查最邻近；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Towards Sustainable NLP: Insights from Benchmarking Inference Energy in Large Language Models](https://arxiv.org/html/2502.05610v1) | 2025-02-11 | 平均功耗无法反映每请求代价；按输出长和实际 batch 拆出量化对能耗的间接影响；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Understanding Representation Dynamics of Diffusion Models via Low-Dimensional Modeling](https://arxiv.org/html/2502.05743v1) | 2025-02-11 | 生成末段的细节丰富不等判别易读；低维混合结构中分析噪声层级与类可分性，再验证多尺度特征集成；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [The Curse of Depth in Large Language Models](https://arxiv.org/html/2502.05795v1) | 2025-02-11 | Pre-LN 避免浅层梯度不稳却可能使深层接近恒等；深度相关的 norm 缩放改变 residual 分支相对大小；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [StreamDCIM: A Tile-based Streaming Digital CIM Accelerator with Mixed-stationary Cross-forwarding Dataflow for Multimodal Transformer](https://arxiv.org/html/2502.05798v1) | 2025-02-11 | tile 之间等待权重复写会吃掉 CIM 的矩阵并行；按局部驻留与跨核转发拆流水，并让写入与计算重叠；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Delta - Contrastive Decoding Mitigates Text Hallucinations in Large Language Models](https://arxiv.org/html/2502.05825v1) | 2025-02-11 | 上下文问答中语言先验可压过证据；把同模型掩码/未掩码两路 logits 对比以调节采样；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [DexVLA: Vision-Language Model with Plug-In Diffusion Expert for General Robot Control](https://arxiv.org/html/2502.05855v1) | 2025-02-11 | VLM 参数变大不解除动作表示瓶颈；可分离的 diffusion 动作专家先跨 embodiment 学，再与目标控制对齐；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Self-Training Large Language Models for Tool-Use Without Demonstrations](https://arxiv.org/html/2502.05867v1) | 2025-02-11 | 人工 tool 轨迹难取；以已有 QA 的终答筛选自生成工具轨迹，比较 SFT 和偏好微调后的跨任务得失；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [EvoAgent: Agent Autonomous Evolution with Continual World Model for Long-Horizon Tasks](https://arxiv.org/html/2502.05907v1) | 2025-02-11 | 长程动作对旧技能和新经验都有要求；闭环用可更新 world model 配合稀有任务经验课程，区别于静态 planner；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Preventing Rogue Agents Improves Multi-Agent Collaboration](https://arxiv.org/html/2502.05986v1) | 2025-02-11 | 多 Agent 中提前终止能使其余同伴失去纠错机会；在动作提交前识别该失败模式并有限干预；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking](https://arxiv.org/html/2502.06006v1) | 2025-02-11 | 事实核查检索只优化语义相似可能忽略会反驳的证据；在真实查询抽样后比较稀疏与稠密召回；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Noise is an Efficient Learner for Zero-Shot Vision-Language Models](https://arxiv.org/html/2502.06019v1) | 2025-02-11 | 只调文本 prompt 不能直接响应视觉分布偏移；冻结 encoder、在当前图像的多视图上优化共享像素残差；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Temporal Working Memory: Query-Guided Segment Refinement for Enhanced Multimodal Understanding](https://arxiv.org/html/2502.06020v1) | 2025-02-11 | 均匀截帧可能丢任务相关中段；按查询交替检索/更新有限视觉和音频缓冲，再交给原模型；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Dual Caption Preference Optimization for Diffusion Models](https://arxiv.org/html/2502.06023v1) | 2025-02-11 | 共用 prompt 可能给负例图像错误语义；把优/劣图像分别配合相符说明，重新构造扩散偏好条件；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Scaling Laws for Forgetting during Finetuning with Pretraining Data Injection](https://arxiv.org/html/2502.06042v1) | 2025-02-11 | 窄域继续预训的目标过拟合与原域遗忘是两个量；固定混入比例下，原域 token 池大小仍独立决定保持程度；2+2+2=6 | 深入完成 | 整合：`TRAIN-PRETRAINING`；[Ch28 Continual Pretraining 与 Replay](../../../../books/part-04-training-system/28-pretraining.md#continual-pretraining-可以减少-replay但不能宣称消除遗忘) |
| [LM2: Large Memory Models](https://arxiv.org/html/2502.06049v1) | 2025-02-11 | 纯 decoder 历史读取不区分长期状态；在原 token 流之外增加随片段更新的门控 memory 与 cross-attention；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Benchmarking Prompt Sensitivity in Large Language Models](https://arxiv.org/html/2502.06065v1) | 2025-02-11 | 同信息需求的改写可能导致不同答题结果；将‘这一条变体能否被现有模型答对’变成可预测的验收对象；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Optimizing Knowledge Integration in Retrieval-Augmented Generation with Self-Selection](https://arxiv.org/html/2502.06148v1) | 2025-02-11 | 默认拼接检索内容无法决定什么时候相信外证；将闭卷/检索两答案放进一个选择接口，再用 preference pairs 训练；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Discourse-Driven Evaluation: Unveiling Factual Inconsistency in Long Document Summarization](https://arxiv.org/html/2502.06185v1) | 2025-02-11 | 摘要事实分简单取最小值/平均值会把结构差异漏掉；按 discourse 单元切源文并重权局部一致性；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [C-3PO: Compact Plug-and-Play Proxy Optimization to Achieve Human-like Retrieval-Augmented Generation](https://arxiv.org/html/2502.06205v1) | 2025-02-11 | 冻结 retriever/generator 时单模块改动无法分配全链归因；让 router、查询和选择在小分叉上共享实际答案反馈；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [LessLeak-Bench: A First Investigation of Data Leakage in LLMs Across 83 Software Engineering Benchmarks](https://arxiv.org/html/2502.06215v1) | 2025-02-11 | 平均泄漏比例会掩盖局部评测污染；同源查重、人工确认和去重后的评估需要分开报告；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Examining False Positives under Inference Scaling for Mathematical Reasoning](https://arxiv.org/html/2502.06217v1) | 2025-02-11 | 评分只核终答时更多采样会扩大‘碰巧对’；把候选存在、选中答案和人工验证过程分开量；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`；[Ch66 Coverage 与 Selection](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#增加采样可以提高-coverage却不保证-selection-改善) |
| [Jakiro: Boosting Speculative Decoding with Decoupled Multi-Head via MoE](https://arxiv.org/html/2502.06282v1) | 2025-02-11 | 并行草稿头共用表示会相关；在 EAGLE 式 drafter 中引入不同 expert head 并混合串/并行草稿；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Fine-tuning Multimodal Transformers on Edge: A Parallel Split Learning Approach](https://arxiv.org/html/2502.06355v1) | 2025-02-11 | 全量联邦微调让端侧代价随 encoder 增；把模态 tokenizer、中心 encoder、标签/梯度回路切开；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [AppVLM: A Lightweight Vision Language Model for Online App Control](https://arxiv.org/html/2502.06395v1) | 2025-02-11 | 静态 UI 下一动作不代表完整闭环；用模拟器真实回执选轨迹再 SFT，结果与离线指标分开；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [MATH-Perturb: Benchmarking LLMs' Math Reasoning Abilities against Hard Perturbations](https://arxiv.org/html/2502.06453v1) | 2025-02-11 | 等解法的换数题不能查盲套解法；成对改题时让必要解法改变，再与原题 ICL 比；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [UniMoD: Efficient Unified Multimodal Transformers with Mixture-of-Depths](https://arxiv.org/html/2502.06474v1) | 2025-02-11 | 理解与生成 token 冗余不同；在共享多模态层用任务条件的 MoD 路由和被选层；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Hephaestus: Improving Fundamental Agent Capabilities of Large Language Models through Continual Pre-Training](https://arxiv.org/html/2502.06589v1) | 2025-02-11 | 只靠提示和少量 tool SFT 难引入新 affordance；将 API 说明与调用轨迹纳入分阶段 CPT，并按混合比做受控试验；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Do we really have to filter out random noise in pre-training data for language models?](https://arxiv.org/html/2502.06604v1) | 2025-02-11 | 训练损失对随机 gibberish 的变化不足以说明下游；用分别控制噪声与干净数据评估两个量；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [MoETuner: Optimized Mixture of Expert Serving with Balanced Expert Placement and Token Routing](https://arxiv.org/html/2502.06643v1) | 2025-02-11 | 均摊专家数不能免 interconnect 斜载；分两次 ILP 把路由流向、GPU 工作和链路放置合并做；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Unbiased Evaluation of Large Language Models from a Causal Perspective](https://arxiv.org/html/2502.06655v1) | 2025-02-11 | 生成式评测需要区分记忆包装和新的解题能力；设计原题/近义/干预条件比较生成数据与评估 bias；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Who Taught You That? Tracing Teachers in Model Distillation](https://arxiv.org/html/2502.06659v1) | 2025-02-11 | 任务输出相似不能可靠归因蒸馏老师；用相同任务的 POS 模板对有限候选老师作受限区别；2+1+2=5 | 标准完成 | 仅报告：见 §4 |
| [Can 1B LLM Surpass 405B LLM? Rethinking Compute-Optimal Test-Time Scaling](https://arxiv.org/html/2502.06703v1) | 2025-02-11 | 同一算力配出同一搜索方案会忽略题难与 verifier；按 policy×PRM×难度比较搜索、投票和 rollout 预算；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [VersaPRM: Multi-Domain Process Reward Model via Synthetic Reasoning Data](https://arxiv.org/html/2502.06737v1) | 2025-02-11 | 数学 PRM 在非数学域失配；用多域合成步骤及评分对照同候选的投票和重排；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Exploiting Sparsity for Long Context Inference: Million Token Contexts on Commodity GPUs](https://arxiv.org/html/2502.06766v1) | 2025-02-11 | 稀疏 attention 仅看候选比例会漏算 KV 供给；在 host 留完整索引、decode 按 query 选择候选再计算；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [ReasonFlux: Hierarchical LLM Reasoning via Scaling Thought Templates](https://arxiv.org/html/2502.06772v1) | 2025-02-11 | 逐 token 搜索会反复决定高阶解题方向；以显式模板轨迹单独搜索，再由底层模型实例化；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Exploring the Limit of Outcome Reward for Learning Mathematical Reasoning](https://arxiv.org/html/2502.06781v1) | 2025-02-11 | 只学终局成功轨迹的支持与带有限 KL 的策略不同；区分正轨迹克隆、负样本重权及 token 级信号；3+2+2=7 | 深入完成 | 仅报告：见 §4 |
| [Lumina-Video: Efficient and Flexible Video Generation with Multi-scale Next-DiT](https://arxiv.org/html/2502.06782v1) | 2025-02-11 | DiT 全程细 patch 要付不必要 tokens；按去噪过程切换共同训练的多尺度 patchify 路径；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [DeepCrossAttention: Supercharging Transformer Residual Connections](https://arxiv.org/html/2502.06785v1) | 2025-02-11 | 简单层间残差加和不区分来源；让 Q/K/V 读各自的深度历史混合；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER`；[Ch17 层间历史读取与深度路由](../../../../books/part-02-model/17-transformer-layer.md#residual-stream-从单一累加状态走向-depth-wise-routing) |
| [Matryoshka Quantization](https://arxiv.org/html/2502.06786v1) | 2025-02-11 | 每个低位宽分别训练/维护会复制产物；从共享整数 anchor 切 MSB，联合监督多个目标位宽；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`；[Ch49 单 Anchor 的多格式验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#一个-anchor-artifact-支撑多格式不等于一次验收覆盖所有格式) |
| [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/html/2502.06787v1) | 2025-02-11 | 单用途视觉工具难复用，新查询常要重造程序；先生成可复用空间操作接口，再生成问题程序并分开核感知误差；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [EVEv2: Improved Baselines for Encoder-Free Vision-Language Models](https://arxiv.org/html/2502.06788v1) | 2025-02-11 | 去掉外部 vision encoder 可能使原文本能力被视觉适配干扰；以浅 patch 层、独立模态路由和后续混合组织基座；2+2+2=6 | 标准完成 | 仅报告：见 §4 |
| [Topic-Based Watermarks for Large Language Models](https://arxiv.org/html/2404.02138v4) | 2025-02-11 | 重要修订；不重复评分。由旧主题水印说明改为显式词表划分/检出匹配以及新的多基线评估 | 深入完成 | 仅报告：限定此版本差额 |
| [Guided Score identity Distillation for Data-Free One-Step Text-to-Image Generation](https://arxiv.org/html/2406.01561v4) | 2025-02-11 | 重要修订；不重复评分。校正 one-step 蒸馏的 SD1.5 比较行采样步预算及 CFG 标签 | 深入完成 | 仅报告：限定此版本差额 |

## 4. 证据与知识整合

原始公告与精确版本均见材料链接及 [原始发现记录](../_sources/daily-20250212/DISCOVERY.md)；作者的局部实验是论文报告值，不是我们自己的运行证据。未披露的生产并发、SLO、输入输出分布与完整精度配置均按 Not Disclosed 处理；方法/评测论文不适用的量不补造。

### [Accelerating LLM Inference with Lossless Speculative Decoding Algorithms for Heterogeneous Vocabularies](https://arxiv.org/html/2502.05202v1)

Alg.2 是较早 UAG 家族的双向重分词精确匹配，重分词还涉及非可逆 tokenizer、上下文、KV 对齐；不算本窗新机制。新证据 §3.3–3.4、Thm.3.2、附录 E：在给定前缀、可重分词词表和停止规则下，把映到同一首个 target token 的所有 draft 路径条件概率相加；按 `min(1,p/ψ)` 接受，失败用归一化 `(p−ψ)₊`，证明仅单步目标边际。切过一个草稿 token 时余串不是依新前缀正确抽出的候选；枚举在完整词表模型会指数增长。§4 Alg.4/Thm.4.1 则限有正 draft 质量的共同 token 后重归一，不改变 target；相对未投影的交集接受概率有条件不低，不能和字串分支混为一份证明。§5 Table 1 只测 Alg.2（零温）或 Alg.4（非零温）的给定模型配对、CNN/DailyMail/代码等负载，每组 30 prompt；不是 Alg.3 净加速、普遍速度或固定精度轨迹。 定点对照[作者 2024-10-29 UAG](https://huggingface.co/blog/universal_assisted_generation) 与[后发 TLI 公开说明](https://huggingface.co/blog/jmamou/uag-tli)；不把旧分支作为新核心。

### [Robotouille: An Asynchronous Planning Benchmark for LLM Agents](https://arxiv.org/html/2502.05227v1)

§2 把会延后改变谓词的 timer 放进状态，区分动作发出、活动重叠、效果发生；§3–4/Table 2–3 把同步/异步场景分开，对照 I/O、CoT 与闭环 ReAct。GPT‑4o ReAct 在作者的同步/异步集合为 47%/11%，存在规则违反、目标误读和反馈失败；两个集合并非只操纵一个变量，不能把全部差值归因于异步，也不是对真实工具执行可靠性的估计。报告留这组受控场景，未据此引入新 scheduler/action contract。

### [Optimizing Temperature for Language Models with Multi-Sample Inference](https://arxiv.org/html/2502.05234v1)

§4.2/Alg.1 对多温度样本的 token entropy 取 log 并找曲率变号，majority voting 与理想 Best-of-N 不用同一补偿。§5.4 表 1–3 在 13 个模型、MATH/MBPP 上，命中各自格点最优区间 12/13、11/13；相对最好固定温度平均增益很小（0.5、0.4 个百分点，作者口径）。估计本身仍需跑多个温度与样本，最佳温度及 oracle Best-of-N 不是服务预算下的通用选择。留作校准例，不写默认温度。

### [GSM-Infinite: How Do Your LLMs Behave over Infinitely Increasing Context Length and Reasoning Complexity?](https://arxiv.org/html/2502.05252v1)

§3–4 用计算图生成问题与干扰，§5.3–5.5/Fig.9 在明显不同的算术路径、0–32K 长度和 best-of-N 下，操作数、倒推和同类假线索分别改变成绩；AUC 随重复次数对数近线性是两组有限配置的拟合，不是所有长序列/推理任务的 scaling law，也没有真实在线 verifier 开销。仅保留这组可控诊断协议。

### [Oracular Programming: A Modular Foundation for Building LLM-Enabled Software](https://arxiv.org/html/2502.05310v1)

§3.1–3.3 把策略展开成可被不同算法解释的搜索树，示例沿具体路径描述正负选择而非同 search policy 绑定；§4 展示 Delphyne 原型与轨迹工具，无相同成本下的大规模对照。能重放路径不等实际 LLM determinism 或操作正确；仅保接口设计和实证未闭边界。

### [fMoE: Fine-Grained Expert Offloading for Large Mixture-of-Experts Serving](https://arxiv.org/html/2502.05370v1)

§4.1–4.5/Fig.6–8 保存逐层 gate 分布、用 prompt 语义处理冷的前几层，后续用已观测轨迹搜索；预测只移动权重，不替 router 选专家。§6.1–6.6/Fig.9–13 使用六张 RTX 3090 24 GB、PCIe 4、Mixtral/Qwen/Phi、LMSYS/ShareGPT 与 MoE-Infinity 等实现对照；在线 CDF 使用 64 条 Azure trace 约束输入输出长度，离线满存的平均 TTFT/TPOT 数据不能当线上 P95。缓存小、距离不合和搜索不够快都暴露按需加载；既有 Ch54 讨论原 router、专家驻留预算、选择与时机及失败回退。

### [BCQ: Block Clustered Quantization for 4-bit (W4A4) LLM Inference](https://arxiv.org/html/2502.05376v1)

§2–3 离线交替做块分配和码本拟合，激活用校准样本建码本而运行时按实际块选码。§4.1–4.3/Table 1–2 在 GPT3/Llama2/Nemotron4 的给定任务上报告量化质量，部分基线 perplexity 分属 Wikitext-103 与 WikiText-2，不能当同集排序；主 4.5-bit 设置已含索引/scale。并未验证实际执行器时延或硬件净收益，不对 Ch49 加通用低比特路线。

### [XPUTimer: Anomaly Diagnostics for Divergent LLM Training in GPU Clusters of Thousand-Plus Scale](https://arxiv.org/html/2502.05413v1)

§4–5/Fig.5,8 用 API/关键 kernel 的异步事件并结合汇总 issue-latency/未覆盖区间，深入观察只供定位，不把空白认成实际 idle。§6.1/Fig.9 的开销实验是一组最多 1,024 H800/RoCE、Megatron/FSDP/DeepSpeed/TorchRec 等设置；§6.2–6.3 的点定位是另一组有限验证，§7.1 才是 6,000 GPU/8 月巡检部署，三者分母不同。未证明生产误报率、根因因果或自动修复；不复述故障构造。Ch69 已区分 rank 级摘要、局部原事件与跨层时序对照。

### [Show-o Turbo: Towards Accelerated Unified Multimodal Understanding and Generation](https://arxiv.org/html/2502.05415v1)

§4.1–4.2 把定点式文本更新及图像掩码填充组织为教师轨迹，再学从分段中间点走向同一终点；不等于任意 AR token 分布保持。§5.2/Table 1–3 在 512×512 T2I 比较 4 步无 CFG 与原 Show-o 8 步含 CFG，NoCaps 在单 RTX 4090 的文本生成更快但部分描述分下降，生产并发、SLO 和精度 Not Disclosed；配置不同，不能单归 CD，不是混合服务 SLO。保留这组蒸馏工作点。

### [Sample-Efficient Reinforcement Learning from Human Feedback via Information-Directed Sampling](https://arxiv.org/html/2502.05434v1)

§III–V 的有限时域 MDP、成对轨迹反馈和已知先验构成证明前提；以 `ℓ_g` 的覆盖集合压缩学习目标，给 Bayesian regret 界，近似版另设计算/近似条件。没有将后验、代理环境或 covering number 实证扩到在线 LLM 对齐，也不意味着少问真人就更准确。报告作为理论适用界。

### [Iterative Deepening Sampling for Large Language Models](https://arxiv.org/html/2502.05449v1)

§4 的迭代加深由当前答复触发后续反思式采样，§5/MATH500、AIME 对照 Best-of-N/majority vote 和消融；收益随难度、模型与预算变化，额外停止/反思 token 必须和并行样本一起付费；没有比较真实外部 verifier 或证明自评纠错率。仅留有限搜索策略对照。

### [ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy](https://arxiv.org/html/2502.05450v1)

§IV–VI 离线放入示范动作与价值估计，再在闭环用有限人工干预收集反馈。八项受控操纵的结果将示范、奖励塑形、干预和在线信息共同计入；作者承认 reward engineering 敏感且 encoder/backbone 固定，不能以少量在线分钟证明相同总数据预算、跨机器人迁移或物理安全。留实验边界。

### [LLM-Powered Decentralized Generative Agents with Adaptive Hierarchical Knowledge Graph for Cooperative Planning](https://arxiv.org/html/2502.05453v1)

§3.2–3.4/Fig.3 将预/后动作信息写到有层级的 memory，再发任务相关消息；§6/Table 1/Fig.5–6 的 Multi-Agent Crafter 对照仅五环境、十次运行，参与者数/通信与负载不同，平均步数不等总计算和网络成本。仅作 game workload 下的组合证据，不授跨环境自组织或通信正确。

### [A Physical Coherence Benchmark for Evaluating Video Generation Models via Optical Flow-guided Frame Prediction](https://arxiv.org/html/2502.05503v1)

§3 人工看 120 个 prompt/7 类、四个 T2V 模型；§4/Fig.4 及相关性对照用光流后预测帧并以重构偏差排序，对本组人工排序更一致。它是从视频一致性构造的代理，不能证明模型具有 action-conditioned dynamics、遵守物理规律或可安全模拟；不改变 Ch25 的世界状态定义。

### [Graph-Based Vector Search: An Experimental Evaluation of the State-of-the-Art](https://arxiv.org/html/2502.05575v1)

§4.1–4.5/Fig.9–16 在四插槽 Xeon/1.5TB RAM、七个数据集（有十亿向量集）比较十余实现及扩展受限原因；增量插入和邻域多样化通常有利，图构造、入口和数据几何改变排序，无法构建的实现并非报告负无穷吞吐。限在所测硬件/数据、in-memory ANN、查全率条件；不写 RAG 质量或普遍索引选型。 [ACM DOI 登记](https://api.crossref.org/works/10.1145/3709693) 的纸刊期标 02-10、在线 02-11；不据纸刊期标把同核全文倒移，和本窗 arXiv 合并一项。

### [UbiMoE: A Ubiquitous Mixture-of-Experts Vision Transformer Accelerator With Hybrid Computation Pattern on FPGA](https://arxiv.org/html/2502.05602v1)

§III–V/Fig.2–3/Table I–III 让 MSA/MoE 在双缓冲和约束资源下重叠、用可复用线性 kernel 供应专家；Vitis HLS/Vivado 在 ZCU102 与 U280、M³ViT、batch=1 的对照，跨硬件精度、DSP 和内存资源不同。仅保这对受限实现，不外推 GPU 端 LLM、全精度或部署能耗。

### [ARIES: Stimulating Self-Refinement of Large Language Models by Iterative Preference Optimization](https://arxiv.org/html/2502.05605v1)

§4.1–4.3 以旧回复加修订模板作为第二条条件路径，并用生成/筛选所得 pairs 迭代训练；§5.2 的去 DPO 和并行采样替代对照能看到训练/收集两侧信号，AlpacaEval 2、Arena-Hard 的 judge 与多次修订的额外预算不能和直答等价，亦不授多次一定改善。仅留训练数据分布的局部验证。

### [Lossless Acceleration of Large Language Models with Hierarchical Drafting based on Temporal Locality in Speculative Decoding](https://arxiv.org/html/2502.05609v1)

§3.2/Fig.2–3 用任务内、历史与长期来源逐层检索候选，仍由 target 验收；§4–5/Table 2–3 在 Spec-Bench 7B/13B、温度 0/1 比多种 database drafting，并区分检索延迟和接受长度。更远数据库有持久化、构建成本，跨请求还需 tenant 隔离/来源治理（系统推断）；固定 benchmark 的平均倍率不是混流或尾延迟。

### [Towards Sustainable NLP: Insights from Benchmarking Inference Energy in Large Language Models](https://arxiv.org/html/2502.05610v1)

§2.3、§3.2/3.5 使用单 A6000 48 GB、CodeCarbon/CarbonTracker 约 10s 采样、每套 1024 样本及包含 tokenization 的测量；bitsandbytes 低位权重让 batch 变大但算术仍 16 位，增加 batch 后样本均摊下降且受 OOM 限制。这里不随数量折算生产碳排，不将改变输出长度/质量、A5000 的单次对照和更低有效位宽写成普适节能。

### [Understanding Representation Dynamics of Diffusion Models via Low-Dimensional Modeling](https://arxiv.org/html/2502.05743v1)

§3.1–3.3 的低秩高斯混合与理想 denoiser 给非单调表征量尺，§4/Table 1–2 在 ImageNet 预训练 EDM/DiT、MiniImageNet 标签噪声及迁移上以多 timestep probe 对照单步与 MAE。集成有多次 encoder/probe 成本、并非同尺寸决策器，不把该模型下的解释推广到所有扩散数据、采样或分类。

### [The Curse of Depth in Large Language Models](https://arxiv.org/html/2502.05795v1)

§2 的层剪除显示实体家族的一些后层可删，§3–4 依独立零均值正态、尺度等假设分析增量，`√层级` 缩放的是 norm 输出，不是任意深度都有指数方差的定理。§5/Table 1–3 用统一的 130M–1B LLaMA 风格小模型、同训练条件和不同归一化对照，有较低 PPL 与下游收益；剪除探针不能直接证明深层不学习，保留具体尺度和实验分界，不改写通用 Pre-Norm 优点。

### [StreamDCIM: A Tile-based Streaming Digital CIM Accelerator with Mixed-stationary Cross-forwarding Dataflow for Multimodal Transformer](https://arxiv.org/html/2502.05798v1)

§II–III/Fig.3–6 给可重构 macro、mixed-stationary tile 通路和 ping-pong 改写，收益须同时支付 buffer、cross-forwarding、动态矩阵与控制重写。证据为 28nm、200 MHz 综合/功耗估计，ViLBERT base/large、INT16 attention、VQA v2、相同设计不同流水；未造芯/部署，不授通用 GPU 或真实能效。

### [Delta - Contrastive Decoding Mitigates Text Hallucinations in Large Language Models](https://arxiv.org/html/2502.05825v1)

§3.2–3.6/Eq.3–4 同时改变 logits 并套 plausibility mask，不是 target 分布保持，也没有给输出可追溯的真实证据。§4–6/Table 1–2 Llama 3.1 8B 4-bit、SQuAD/TriviaQA/NQ，采样结果有提升，也有任务/非采样设置不一；对照需支付额外前向，未给通用事实率或端到端成本。

### [DexVLA: Vision-Language Model with Plug-In Diffusion Expert for General Robot Control](https://arxiv.org/html/2502.05855v1)

§III/Fig.2、§IV/Appendix C 把动作分支与上层 VLM 分开，设置跨 embodiment 专家预训、对齐与目标适配；协议分别测试无任务特化、新 embodiment 及局部长链。部分比较的数据、预训/训练预算与控制栈不同；‘无任务特化’不是没有 embodiment 对齐，也不是现实部署安全。只保不同评测条件下动作接线与课程，不写性能通则。

### [Self-Training Large Language Models for Tool-Use Without Demonstrations](https://arxiv.org/html/2502.05867v1)

§3–5/Table 2–3、7–8：Llama‑3‑8B‑Instruct 调用计算、搜索或翻译，已有 TriviaQA/GSM8K 答案用于合成轨迹筛选，再对照不使用工具和只 prompt 的路径；这不是无任务标签。PopQA 独立测试有局部改善但 SFT 例外，TriviaQA/GSM8K/NQ 与工具启用并不稳定同向；终答对不授参数、证据或动作正确。未将 QA 生成数据写成通用可执行性或权限保证。 同题 [NAACL 出版版本](https://aclanthology.org/2025.findings-naacl.69/) 是后续事件，未发现具体早稿。

### [EvoAgent: Agent Autonomous Evolution with Continual World Model for Long-Horizon Tasks](https://arxiv.org/html/2502.05907v1)

§4.2–4.4 让 controller 用预测状态提案、交互再回填多模态经验，reflector 筛经验更新 world model；§5/Table 1–2 的 Minecraft 资源任务依次加 planner/controller/reflector/model，进阶任务稀疏成功率并未饱和。组件叠加与随机环境变化非共同单因果；不把 world model 自评当真实状态、所有环境无遗忘或自动控制安全。

### [Preventing Rogue Agents Improves Multi-Agent Collaboration](https://arxiv.org/html/2502.05986v1)

§2–4 区分监测判定与运行时干预，不授权监测器执行任意动作；§5–6/Table 1–2/Fig.4–5 用 WhoDunitEnv 对称/非对称版本及 GovSim 对照错误传播，重置/干预额度、分类器能力和场景信息都影响收益。只保保护性 commit gate 的局部证据，不推断现实多 Agent 对抗可控或错误率为零。

### [FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking](https://arxiv.org/html/2502.06006v1)

§3–5/Table 3 的日志由专业核查者标注、以上游搜索候选为池，比较 BM25/SPLADE 与若干零样本 dense 模型的 nDCG。部分 dense 在该池弱于 BM25，不能据此淘汰 tuned dense 或把可见候选当开放网页真值；仅留检索与判定分开的对照。

### [Noise is an Efficient Learner for Zero-Shot Vision-Language Models](https://arxiv.org/html/2502.06019v1)

§3.2 与 §4/Table 1–3 用每测试样本的多增广及熵/视图距离学习输入残差，再比较固定 CLIP、prompt tuning 及 OOD 分类；强版本还用已训练 CoOp prompt，不能把全部收益归给噪声。多次前向/优化、显存和时延额外计入，不推广为所有 VLM 或安全过滤。

### [Temporal Working Memory: Query-Guided Segment Refinement for Enhanced Multimodal Understanding](https://arxiv.org/html/2502.06020v1)

§3/Fig.2、Alg.1 的 buffer 保存候选，按任务相关性选片段，§4/Table 1–3 在音视频 QA、caption 与检索等不同设置对照，选择后分数与个案保留的时序较好。需要在选中前先处理候选片段，查询变化需重新关注，难判定被丢信息的重要性；不是无限抽帧保证或环境持久记忆。

### [Dual Caption Preference Optimization for Diffusion Models](https://arxiv.org/html/2502.06023v1)

§2.2 与 §3/Table 1–3、Fig.5 用 caption/扰动/混合为 Pick-a-Pic 配对增加不同条件，SD 2.1 对照 SFT/Diffusion-DPO/MaPO，增益随扰动强度、caption-image 相关性和指标变化。输入条件已变化，不能把提升解释为原同 prompt 的偏好目标不变或人类偏好已经建立。

### [Scaling Laws for Forgetting during Finetuning with Pretraining Data Injection](https://arxiv.org/html/2502.06042v1)

§3.1 用 GPT‑2 风格模型、RedPajamaV2 原域、The Pile 多目标域、BF16（norm/softmax FP32）、1,024 上下文；§4.1–4.5/Fig.1/3/4/6 分别量目标验证 U 曲线、原域验证和拟合误差，预训尺度只取 `D=100N`。1% 是作者有限工作点，不是处方。Fig.6 在 Tiny、arXiv 目标域、固定 `p=1%` 比较约 32K–3.2M 原域 pool，反复使用小池本身也可能过拟合。现有 Ch28 已有 replay 及分别验 acquisition/retention；实际写入区分比例、独立数据覆盖和复用。

### [LM2: Large Memory Models](https://arxiv.org/html/2502.06049v1)

§2–3 保存副路 memory，以 cross-attention 消费 token、以输入/遗忘门决定更新，原 token 主路仍在；§4/Table 1–2/Fig.5 对 BABILong/MMLU、Llama‑3.2 及 RMT、不同插入层数。只在首层放一块几乎不改善且收敛变慢，不能把更多 memory 层的局部收益当参数/compute 匹配或替代 KV。

### [Benchmarking Prompt Sensitivity in Large Language Models](https://arxiv.org/html/2502.06065v1)

§2–3/Table 2 用 TriviaQA/HotpotQA 派生近义变体，估计在 LLaMA/Mistral 下具体措辞的 answerability；通用 query performance prediction、自评与分类的结果不能稳定还原受测敏感性。生成/筛选变体并不是已验证语义等价的全部用户请求，保留分模板回归的有限证据。

### [Optimizing Knowledge Integration in Retrieval-Augmented Generation with Self-Selection](https://arxiv.org/html/2502.06148v1)

§2.2–2.3 与 §3.2–3.6/Table 2–3 比较自然问题和 TriviaQA 上 Mistral‑7B/Llama2‑13B 的直接 RAG、自选择和 DPO；去数据增强/去对齐下降，100 个 TriviaQA 错例中缺证据占 51%，选择不能补出两边都没有的事实。增加两路生成与 judge/选择费，不推广为正确选择或可信引用。

### [Discourse-Driven Evaluation: Unveiling Factual Inconsistency in Long Document Summarization](https://arxiv.org/html/2502.06185v1)

§4–7/Fig.1/Table 4 比较 NLI score 聚合、话语关系加权和长源切片，11 个集合含长文与短文，有局部胜出和例外。解析器/长度/类型会改变有效标签，修正的是特定 scorer 不是逐句事实证明；不把句子结构相关性解释为因果。

### [C-3PO: Compact Plug-and-Play Proxy Optimization to Achieve Human-like Retrieval-Augmented Generation](https://arxiv.org/html/2502.06205v1)

§4–5 明确三代理与可控枚举 ‘无需检索/简单/计划’ 决策树，为各节点分配相对终局奖励；§6/Table 1–3 包括换数据、retriever 和后端的对照。训练时多次叶子 rollouts 额外付费，树枚举只在固定动作空间，不等任意 RAG 即插即用；仅保适配中间层的局部机制和评估。

### [LessLeak-Bench: A First Investigation of Data Leakage in LLMs Across 83 Software Engineering Benchmarks](https://arxiv.org/html/2502.06215v1)

§3–5/Table 2–4 筛 83 套软件工程基准，先 MinHash/LSH 提名再人工判 clone，附已去掉所见交集的派生集；APPS 的 eval 比较把检出与成绩差异联系起来。只有能获得的训练语料与所定义 clone 覆盖，未检出不等无泄漏，不能鉴定闭源模型训练历史或推出因果强度；不复述任何攻击材料。

### [Examining False Positives under Inference Scaling for Mathematical Reasoning](https://arxiv.org/html/2502.06217v1)

§3.1–3.2、§5.1–5.3/Fig.2–7 对 MATH100、Omni-MATH100 和 90 道 AIME、多个 Llama/Qwen 策略及 ORM/PRM，比规则终答与逐步人工判读；假阳性率分母是自动判正确项，人工 accuracy 分母才是全部项。可重复采样/树搜索不能消除间隙，pass@N 对假阳性尤其敏感；困难与模型影响不同，不能从作者有限人审估计所有数学任务/部署误差。Ch66 已分开采样覆盖、selector 及过程/终点确认，报告留这个定量反证。

### [Jakiro: Boosting Speculative Decoding with Decoupled Multi-Head via MoE](https://arxiv.org/html/2502.06282v1)

§3.1–3.3/Fig.3–4 用轻量不同专家产生分支并结合对比特征，§4/Table 1–2 比 MI250 上 Vicuna/Llama 等模型、贪心和采样，部分响应的接受长度略降但速度上升；并行头改变 proposal，保持何种 target 验收要单独核，不以平均倍率签并发/尾延迟。


### [Fine-tuning Multimodal Transformers on Edge: A Parallel Split Learning Approach](https://arxiv.org/html/2502.06355v1)

§3–4/Table 1–2 用本地轻量 tokenizer 与中心统一 encoder，客户端不直接发标签，通信改由 smashed activations 而非同步整块参数。七类数据上客户端 GFLOPs 降低；小 ViT 的 FedAvg 通信可更省，中心计算、回传与通信都要算。不把不传明文标签写成隐私保证，不把客户端倍率当总训练效率。

### [AppVLM: A Lightweight Vision Language Model for Online App Control](https://arxiv.org/html/2502.06395v1)

§3.3–3.4 是 on-policy 数据回流后的过滤式 SFT，不是 REINFORCE；§4.5–4.7/Table 1–3 中 AndroidWorld 成功可改善，静态 AndroidControl 动作匹配反降，等待动作等标签口径也是混杂。仅留两种测量不能互代的证据，不外推生产设备速度、安全或权限。

### [MATH-Perturb: Benchmarking LLMs' Math Reasoning Abilities against Hard Perturbations](https://arxiv.org/html/2502.06453v1)

§2–3 用 279 个原 MATH level-5 题匹配简单/困难变体，并由 Table 1/Fig.7 比零样本与用原题举例。hard 成绩下降和 ICL 误导不能单归训练集记忆，改题天然会改变难度；v2 后来声明只修 Fig.1，本窗不引该图作为证明，留 §2 与实验表。

### [UniMoD: Efficient Unified Multimodal Transformers with Mixture-of-Depths](https://arxiv.org/html/2502.06474v1)

§3–5/Fig.4/Table 3–4 对 Show-o/Emu3 以任务激活与层选择决定哪些 token 过本层，比较 full/early exit/LayerSkip。估算训练 FLOPs 由 forward×batch×3，也给实际配置下速度，不授通用墙钟和 token 剪枝无损；不同任务的维持/提升均属局部 benchmark。

### [Hephaestus: Improving Fundamental Agent Capabilities of Large Language Models through Continual Pre-Training](https://arxiv.org/html/2502.06589v1)

§4–7 的数据先验、文档与执行轨迹并不共享相同监督；§5 在固定总数据拟合三类比例，§7.4–7.6 区分去 stage、语料质量与跨任务保留。观察模型型号、基准覆盖和训练步骤都有限；宣传量不是已执行 trace 数，不提供攻防、真实工具权限或可普遍套用混合比。

### [Do we really have to filter out random noise in pre-training data for language models?](https://arxiv.org/html/2502.06604v1)

§3.1–3.4/Fig.2/Table 1–2 比受控随机噪声、干净语料与小模型，独立/可分布支持等理论条件只覆盖这类噪声；观测为 loss 变化远小于混入比例但下游分类可退，不能外推重复垃圾、领域冲突或有组织数据污染。§4 的梯度匹配是下游训练修正，不是无需过滤的结论。

### [MoETuner: Optimized Mixture of Expert Serving with Balanced Expert Placement and Token Routing](https://arxiv.org/html/2502.06643v1)

§3–4 用跨层 token 路由联合统计，先平衡组再降低跨 GPU/跨节点流量，不修改实际 router；§5/Table 1–2/Fig.9–10 同样 Mixtral 与 Megatron 基线的 H100 单节点/多节点示例，不给跨 trace 漂移下的通用加速与 P95；需保原 topology/traffic 并重做 profile。

### [Unbiased Evaluation of Large Language Models from a Causal Perspective](https://arxiv.org/html/2502.06655v1)

§3–5/Table 1/Fig.2 对 MMLU 领域的模型估计做受控 probing，显式区分题目生成 bias 与 evaluator/model bias。改写有效性及 ground truth 需另验，非显著相关不是零 bias 或污染鉴定；‘unbiased’是协议名称，不是无条件的统计保证。

### [Who Taught You That? Tracing Teachers in Model Distillation](https://arxiv.org/html/2502.06659v1)

§3/Table 1–2 比 n-gram/BERTScore/POS 特征，有限候选集合的句法分类高于随机但远非可靠鉴定；学生、任务、采样写法均可改变 signature，混合 teacher 和未知 teacher 不在结论内。只作可检测性研究，不写来源认定或条款执行。

### [Can 1B LLM Surpass 405B LLM? Rethinking Compute-Optimal Test-Time Scaling](https://arxiv.org/html/2502.06703v1)

§3–5/Table 2–5 固定 MATH‑500/AIME24 后比较难度定义、reward aggregation 与预算；小模型超过大模型只发生于选定评估及多样本策略对单答基线，模型参数比不等成本比。计上 PRM 和全部生成、重试、额外搜索，保这组条件曲线而非服务选择。

### [VersaPRM: Multi-Domain Process Reward Model via Synthetic Reasoning Data](https://arxiv.org/html/2502.06737v1)

§4–6/Table 1/Fig.3 给同组 Llama‑3.1‑8B 候选（典型每题 16 条），比较数学 PRM 与 VersaPRM 的域分组、min aggregation 及多样本成本；合成过程标签和最终 MCQ 正确性不认证内部逻辑、法学可靠性或跨域通用质量。只保任务—评分器匹配边界。

### [Exploiting Sparsity for Long Context Inference: Million Token Contexts on Commodity GPUs](https://arxiv.org/html/2502.06766v1)

§3.2–3.3/Alg.1 用 CPU 上的 KV/Faiss 支持 query-dependent top‑k，需支付检索、搬运和 Prefill。§4/Table 1–2 的 RULER/任务 k 随层和题类不同；约一百万 token 是训练支持长上下文的 Llama‑3‑8B 及特定 Needle 实验，不是所有任务满 1M 上同质量/低时延。

### [ReasonFlux: Hierarchical LLM Reasoning via Scaling Thought Templates](https://arxiv.org/html/2502.06772v1)

§3.1–3.3 的约 500 模板、层级 RL 与运行期检索绑定；§4/Table 1–2 和 Fig.7/讨论以有限数学题及与 BoN/MCTS 的交互次数比较。模板制备、检索、底层多次生成与并行费用未统一，不能把‘探索步少’等同 FLOPs、时延或泛化。

### [Exploring the Limit of Outcome Reward for Learning Mathematical Reasoning](https://arxiv.org/html/2502.06781v1)

§2.1–2.4 的有成功样本、iid、均匀选正设置得到条件正轨迹 law；不是一般有限 KL 最优。反核 Eq.2：在单步、参考给正负两类皆正质量且温度有限时，指数倾斜后负类质量仍大于零；纯条件正样本 law 则为零，不能把连续无并列 BoN 的 KL 公式挪到二值均匀选正。§4/Table 1–2 的 OREAL 组件叠加与不同初始策略支持局部数学任务；含 reward shaping 和 token 重权，不把提升归给该未闭等价。Ch31 已分开过滤目标、有限估计与原策略更新；不采用该理论桥。

### [Lumina-Video: Efficient and Flexible Video Generation with Multi-scale Next-DiT](https://arxiv.org/html/2502.06782v1)

§3–5/Fig.3/5/Table 2–3 比多尺度切换和全程粗/细，同样 base 下最细尺度全程质量最高但更贵，时序切换位于折中。显式运动条件也受 CFG 负支路影响，不是独立控制因子；VBench 图像/视频代理不证明可执行动力学或服务 SLO。

### [DeepCrossAttention: Supercharging Transformer Residual Connections](https://arxiv.org/html/2502.06785v1)

§3.2/Fig.1 的三套 GRN 读同一历史堆栈但输出不同 Q/K/V，§4 的秩论证在可控线性模型，§5/Table 1–2 为 LM1B/C4、序长 128、64 TPU、给定模型宽度；保存/读回全部 depth 也有成本。Ch17 的 depth history 机制已区分 Q/K/V 角色、activation 管理与 checkpoint 身份，不以局部同 PPL 时间证明 LLM serving/free state。

### [Matryoshka Quantization](https://arxiv.org/html/2502.06786v1)

§3.2 用共训与蒸馏使整数高位截取有自己的质量目标，§4/Table 1–2 在 Gemma2/Mistral 和 OmniQuant/QAT 的给定权重设置，改善低位但切出的每一规格仍需核；§5.4 是部署候选，不是混合位宽在线 SLO 实测。Ch49 已真覆盖单 anchor、确定派生、逐格式校准与 kernel/质量验收。

### [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/html/2502.06787v1)

§3–4/Table 1–4 对 CLEVR/Omni3D-Bench 以感知/程序分立结构，比 monolithic VLM、无 API 及 oracle perception；oracle 只用于定位误差上限，不是可部署工具。限空间关系的可信局部接口，程序执行与原始视觉事实仍要独立验收，不释放运行权限。

### [EVEv2: Improved Baselines for Encoder-Free Vision-Language Models](https://arxiv.org/html/2502.06788v1)

§3–4/Fig.3/5–6 以独立视觉/文本子路径与阶段训练比较 ReP、MoE 及固定 patch encoder，训练数据重新 caption 与架构均有变化。局部速度/质量受视觉样本制备与 caption 模型、后端配置共同影响，不证明 encoder-free 是通用最优或无文本退化。

### [Topic-Based Watermarks for Large Language Models](https://arxiv.org/html/2404.02138v4)

同一主题水印家族，[v3 §3–4](https://arxiv.org/html/2404.02138v3#S3) 已写主题条件 green list，概念不是新首发。v4 §4.1–4.3 具体化了主题划分和生成/检测的对齐责任，§5.1–5.3/Fig.1–2 用 C4、OPT‑6.7B/Gemma‑7B、V100、200-token 生成和独立 PPL oracle 比较新基线，计时仅 OPT 10 样本/长度。§6 的单主题 40 例不代表多主题一致；更长、域偏/主题失配时不可依赖它作唯一来源/授权证明。不转述规避设计和实验步骤；这次只留受限检测边界。

### [Guided Score identity Distillation for Data-Free One-Step Text-to-Image Generation](https://arxiv.org/html/2406.01561v4)

[v3 Table 1](https://arxiv.org/html/2406.01561v3#S3.T1) 与 v4 §3/Table 1 逐行对照：两个 SD1.5 参照均由 250 标成 50 步；较大 CFG 标签 7.5→8；所列时延与相应 FID/CLIP 值未改。GLIDE 步数和 LDM 标签亦有纠正。支持纠正对照身份和预算，不代表重测性能、提升质量或新蒸馏机制；表内作者估计 A100 时间、不同基线及训练预算不签同质服务加速。

## 5. 缺口与下一步

以下外部缺口是**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言：

- **历史目录。** OpenAI/Anthropic 与 Google/DeepMind/Meta 的相邻归档不能覆盖 02-11 全窗；Z.ai、Seed、ERNIE、MiniMax 最近可得归档为较晚页面（各原入口和返回时间见发现记录）。需要含本窗主题及公开日期的官方旧目录、相应官方 RSS 或原日期可证的发布正文；只在该来源日切片定点重开，无需重跑 arXiv。
- **[Social Deduction](https://arxiv.org/abs/2502.06060v1) 早稿日期。** 本窗 arXiv 公告已证，但 [作者仓库](https://github.com/SocialDeductionLLM/SocialDeductionLLM.github.io/commit/377a7109bcd4506467290f1164e1d63f246e218c) 在北京 02-10 已加同名 PDF 和入口，GitHub Pages 也有更早部署记录。状态只保留 inactive，任务历史 404，无法据此证实精确公开时点，不列本窗候选。定点重开需要窗前成功发布的 Pages 回执/当日存档（固定首稿已核同题、作者、听/说两核心），或能排除早稿实际公开/证明 v1 有独立实质新增的原始证据；按验证结论归真实日期。
- **OpenReview 具名 ICLR 2025。** 同核心接受稿及 [官方日期/公开规则](https://iclr.cc/Conferences/2025/CallForPapers) 已核，不给 arXiv 再公告首发资格，具体见发现记录。论坛/API 的 challenge 仍妨碍恢复公开字段；如恢复可读的精确论坛/初版和公开字段，只重开有实质新变化线索的对应家族。
- **用户范围。** 腾讯混元整源与关联材料、指定 Google/OpenReview 家族均不访问或纳入。仅用户重新授权后才可重开；不与档案失败混为同一种原因。

窗外归属，不阻塞本窗：[DeepMind 100B VLM 目录](https://deepmind.google/research/publications/132991/) 标 02-11，但只给摘要，两个原文按钮均指向 02-12 arXiv 公告的 [2502.07617](https://arxiv.org/abs/2502.07617v1)，已交 02-13 Daily 作者按真实公告窗口独立判断。DNPO 的撤回是已具名的状态证据，见发现记录；本窗不评分，不将后续版本并入此次。

## 6. 复核

复核者：主会话（非本报告作者）；`feb12_author` 为 Ch48、Ch28 的非写入复核者

结论：通过

核对每日来源 14 行、具名触发及缺档恢复边界；61 个明确候选与北京时间 02-11 的 New/Cross/Replacement 原榜对应。逐项核对机制、评价分母、边界与 Books 处置，复查两条实质修订、撤回、早稿及有限安全信号；对范围外、系统邻接但贡献不足和同核心再发表按层抽检。通用模拟器件一项退出候选，保留具体原因；Social Deduction 早部署证据不证明当时已公开，仍隔离。Ch48 实际落地单步 proposal 合并与块级边界，Ch28 实际落地旧样本池与注入比例的区别；非写入者逐段核对两处和邻接。机器校验通过仅证明结构一致；未宣称实现复现或全学科召回。
