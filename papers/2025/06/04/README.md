# Daily Research — 2025-06-04

**规范：** V3
**窗口：** 2025-06-03 ～ 2025-06-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:15:03+08:00

## 1. 结论

本窗的同类设计不必走同一条路：RLVR 可以改变**更新哪一条轨迹、哪一个 token**，两种干预不可由单一 pass@1 概括；dLLM 的并行解码可以牺牲部分原分布换吞吐，区别于保持目标验证语义的 Mamba draft。世界模型在某些任务仍可给相对排序，但真实成功率可能高估；据此只能用于筛选，不能签发实际部署。

本窗核得 54 个候选家族，51 项标准审阅，3 项因评价反证或安全测量边界深入核验。视觉流畅度与回答完整性、代码诊断与修复应分别评价；缩减低速客户端的计算量和减少整轮等待也不是同一个目标。动态词表及 VLA 异步 chunk 的核心取舍已有 Books 正文承载；本次未改 Books。独立复核已通过；外部保留项见 §5。未复现作者实验，未验证真实 serving 或物理控制表现。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [RSS](https://openai.com/news/rss.xml) 在 06-01 至 06-05 之间，无 06-03 项；补 [官方更新记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 见记忆功能的范围下放，非新机制 | 已检查 | RSS 不代产品更新档 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) / [News](https://www.anthropic.com/news) 与 06-01～06-05 的主题搜索，未定位当日原件 | 受阻 | 未恢复匹配的旧目录段 |
| SRC-GOOGLE-AI | [DeepMind News p7](https://deepmind.google/blog/page/7/) + [Publications p2–3](https://deepmind.google/research/publications/page/2/)、[Google Research 月档](https://research.google/blog/2025/06/)；未定位当日原始研究事件 | 受阻 | Google Research 年份 publication 查询页面不可得 |
| SRC-META-AI | [Blog p4](https://ai.meta.com/blog/?page=4) 检查五月/六月交界，[Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) 当前首屏及 06-02～06-04 的 FAIR 主题查询 | 受阻 | 目标日独立 FAIR 出版段未恢复 |
| SRC-QWEN | [Blog p2](https://qwenlm.github.io/page/2/) 06-05 Embedding／04-29 Qwen3 夹窗；同域限本窗补检 | 已检查 | 无具名本窗研究信号 |
| SRC-DEEPSEEK | [官方 changelog](https://api-docs.deepseek.com/updates/) 与 R1-0528 具名日期；近窗官方域补检至候选命名复核 | 已检查 | 不以产品目录代全部合著论文 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 与 [作者项目](https://github.com/MoonshotAI) 的目标日范围；现有博客节点夹窗，未命本窗原件 | 已检查 | 不遍历全组织日常提交 |
| SRC-TENCENT-HUNYUAN | 专属入口无访问、替代或委派；通用 arXiv 结果中一项识别归属后立即停止，未纳入 | 受阻 | 仅在用户明确解除后按本窗恢复 |
| SRC-ZAI | [官方研究第二页](https://www.zhipuai.cn/zh/research?page=2)、[发布说明](https://docs.z.ai/release-notes/new-released) 不到目标历史段，另做本窗 GLM 主题搜索 | 受阻 | 缺旧目录，不得记零 |
| SRC-BYTEDANCE-SEED | [研究目录](https://seed.bytedance.com/en/public_papers) 2025、论文/Blog 两组核至 token40；本窗贴边的音频论文目录日为 06-04 BJT | 已检查 | 目录日不是作者首稿日 |
| SRC-BAIDU-ERNIE | [中文 Blog p2](https://ernie.baidu.com/blog/zh/page/2/) 到 06-30；[官方 ERNIE 仓](https://github.com/PaddlePaddle/ERNIE) 与近窗具名搜索 | 受阻 | 缺 06-03 的旧博客/研究目录 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/) 近窗相邻 MiMo-VL、MiMo-7B；前者初报告/后改均不属于本窗 | 已检查 | 无把 06-04 更新当 06-03 的依据 |
| SRC-MINIMAX | [官方研究](https://www.minimax.io/blog) 与 [SynLogic 作者发布](https://github.com/MiniMax-AI/SynLogic#news)，核三条模型历史；仅 7B 初始权重落窗 | 已检查 | 对该发布新增工件的训练映射见 §5 |
| SRC-ARXIV | 5 个定向 DataCite 查询均到 1/1 页，精确 v1 摘要、日期工具与核心证据见 [原始轨迹](../_sources/daily-20250604/RESEARCH_20261122.md#arxiv-有界查询与日期) | 受阻 | 目标日官方清单与重要 replacement 历史未完整恢复 |
| SRC-A2A | 因 MCP×A2A 具名论文查 [官方 Releases](https://github.com/a2aproject/A2A/releases) 的 0.2.x 近窗时点；[同 v1 官方 PDF](https://arxiv.org/pdf/2506.01804v1) 核 §IV–V，组合案例无协议变化或实测对照 | 已检查 | 无 06-03 正式 release 信号；不扩到全史 |
| 表外：[LeRobot](https://huggingface.co/blog/smolvla) | 具名公告与 `2506.01844v1` 为同一家族的证据，不重复计数 | 已检查 | 无 |
| 表外：[OpenBMB](https://github.com/OpenBMB/AgentCPM-GUI) | 具名公告与 `2506.01391v1` 为同一家族的证据，区分旧模型 | 已检查 | 无 |
| 表外：[PKU-YuanGroup](https://github.com/PKU-YuanGroup/UniWorld/blob/main/UniWorld-V1/README.md) | UniWorld 完整权重跨日，核发布公告与快照时间 | 已检查 | 有当窗公告，不声称完整工件当窗公开 |
| 表外：[NVIDIA](https://developer.nvidia.com/blog/new-nvidia-llama-nemotron-nano-vision-language-model-tops-ocr-benchmark-for-accuracy/) | 核 Nemotron Nano VL 公告／模型卡／精确权重树；本窗仓仅初始文件，可下载权重越窗 | 已检查 | 具名博客、NIM 预览和权重不是同一事件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Accelerating Diffusion LLMs via Adaptive Parallel Decoding](https://arxiv.org/html/2506.00413v1) | 2025-06-03 | 用小 AR 的联合概率约束 dLLM 多 token 并行，而非固定并行宽度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Dream 7B 的近似分支 |
| [BenchHub: A Unified Benchmark Suite for Holistic and Customizable LLM Evaluation](https://arxiv.org/html/2506.00482v1) | 2025-06-03 | 用相同模型人口对比评估组成，而非只会聚合题库；2 + 1 + 2 = 5 | 标准完成 | 仅报告：v1 双语 MCQA 的样本实验 |
| [Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning](https://arxiv.org/html/2506.01939v1) | 2025-06-03 | 根据旧策略输出熵选定策略梯度位置，不用统一 token loss；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学任务的 token 筛选对照 |
| [The Surprising Effectiveness of Negative Reinforcement in LLM Reasoning](https://arxiv.org/html/2506.01347v1) | 2025-06-03 | 把正样本与负样本梯度分开，以多样本预算判断更新效应；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学任务中 pass@k 曲线的机制案例 |
| [Attention Retrieves, MLP Memorizes: Disentangling Trainable Components in the Transformer](https://arxiv.org/html/2506.01115v1) | 2025-06-03 | 拆开冻结 Q/K 权重、完全静态混合与输入依赖这三个设计变量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：实验探针，不以组件名作功能定理 |
| [SuperRL: Reinforcement Learning with Supervision to Boost Language Model Reasoning](https://arxiv.org/html/2506.01096v1) | 2025-06-03 | 在奖励稀疏时按统计量引入监督梯度，而非固定 SFT 或只使用 on-policy；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稀疏奖励下的一种混合目标 |
| [SRPO: Enhancing Multimodal LLM Reasoning via Reflection-Aware Reinforcement Learning](https://arxiv.org/html/2506.01713v1) | 2025-06-03 | 同时区分模仿修正轨迹与 GRPO 中对反思回合施加奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉题反思训练的一次 recipe |
| [Generalizable LLM Learning of Graph Synthetic Data with Reinforcement Learning](https://arxiv.org/html/2506.00845v1) | 2025-06-03 | 把奖励粒度与域外迁移拆开，反证合成准确度自动转移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图推理转移的受限对照 |
| [Mixture of Experts Provably Detect and Learn the Latent Cluster Structure in Gradient-Based Learning](https://arxiv.org/html/2506.01656v1) | 2025-06-03 | 把专家分工何时降低学习难度系到可分簇 single-index 回归与训练动态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型理论模型不等于 LLM MoE 运维结论 |
| [Self-Challenging Language Model Agents](https://arxiv.org/html/2506.01716v1) | 2025-06-03 | 将合成任务、验证器和正反用例绑定为高质量训练数据的门；2 + 2 + 2 = 6 | 标准完成 | 仅报告：带可重置功能评测的训练方案 |
| [MLorc: Momentum Low-rank Compression for Large Language Model Adaptation](https://arxiv.org/html/2506.01897v1) | 2025-06-03 | 压缩优化器动量的存储状态，而不是把权重更新永远约束到低秩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：微调优化器状态的受限实验 |
| [Protocol Models: Scaling Decentralized Training with Communication-Efficient Model Parallelism](https://arxiv.org/html/2506.01260v1) | 2025-06-03 | 让 stage 前后传递状态遵守预定低维子空间，而非逐层近似丢失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者在窄网训练条件下的路径 |
| [TAH-Quant: Effective Activation Quantization in Pipeline Parallelism over Slow Network](https://arxiv.org/html/2506.01352v1) | 2025-06-03 | 用 tile/bit 分配与异常值旋转换取低带宽流水传输，不存整份旧 activation；2 + 2 + 2 = 6 | 标准完成 | 仅报告：带宽受限的近似边界 |
| [Compiler Optimization via LLM Reasoning for Efficient Model Serving](https://arxiv.org/html/2506.01374v1) | 2025-06-03 | 把 LLM 放在编译搜索的候选提案位，仍以编译/性能反馈决定采用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 scheduling 搜索样本效率 |
| [zip2zip: Inference-Time Adaptive Vocabularies for Language Models via Token Compression](https://arxiv.org/html/2506.01084v1) | 2025-06-03 | 跨 transformer 输入、输出分类和解码同时维护在线 hypertoken 字典；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [动态 codebook 与度量](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口) |
| [Mamba Drafters for Speculative Decoding](https://arxiv.org/html/2506.01206v1) | 2025-06-03 | 换状态空间 draft 且保留目标校验，放松外部草稿的长上下文存储压力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 Mamba draft 与目标模型案例 |
| [Compress, Gather, and Recompute: REFORMing Long-Context Processing in Transformers](https://arxiv.org/html/2506.01215v1) | 2025-06-03 | 用跨层压缩索引先选文本，再重算选段，而不是直接只靠压缩状态作答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：隔离重算与选择召回的局部路径 |
| [Generic Token Compression in Multimodal Large Language Models from an Explainability Perspective](https://arxiv.org/html/2506.01097v1) | 2025-06-03 | 复用模型解释图来监督更便宜的视觉 token 排序器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相关性代理和压缩部分保真 |
| [EffiVLM-Bench: A Comprehensive Benchmark for Evaluating Training-Free Acceleration in Large Vision-Language Models](https://arxiv.org/html/2506.00479v1) | 2025-06-03 | 把 visual token pruning 与 KV 压缩在相同任务预算下测出不同失效形态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：training-free VLM 测量切片 |
| [DLM-One: Diffusion Language Models for One-Step Sequence Generation](https://arxiv.org/html/2506.00290v1) | 2025-06-03 | 将连续文本扩散 teacher 蒸馏为一步 student 并公开采样预算反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三类 Seq2Seq 不是开放聊天生成 |
| [IMPACT: Iterative Mask-based Parallel Decoding for Text-to-Audio Generation with Diffusion Modeling](https://arxiv.org/html/2506.00736v1) | 2025-06-03 | 把待提交音频 span 的 masked schedule 与各 span 连续扩散头解耦；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件 audio 的单路线证据 |
| [Foresight: Adaptive Layer Reuse for Accelerated and High-Quality Text-to-Video Generation](https://arxiv.org/html/2506.00329v1) | 2025-06-03 | 由每个 prompt 的 warmup 初始化逐层复用阈值，不按全局固定步距跳层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频 DiT 的 feature reuse operating point |
| [Sparse Imagination for Efficient Visual World Model Planning](https://arxiv.org/html/2506.01392v1) | 2025-06-03 | 训练让稀疏 latent 可被 planner 使用，而非先压缩再假定闭环无损；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测模拟器的规划吞吐取舍 |
| [Evaluating Robot Policies in a World Model](https://arxiv.org/html/2506.00613v1) | 2025-06-03 | 实证 rank 可保但 OOD 策略价值显著高估，改写世界模型评估的放行权；2 + 2 + 2 = 6 | 深入完成 | 仅报告：世界模拟用于筛选，不能替代真实验收 |
| [DeepVerse: 4D Autoregressive Video Generation as a World Model](https://arxiv.org/html/2506.01103v1) | 2025-06-03 | 把几何历史状态写进 autoregressive video transition 的可读记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：几何预测与场景一致性受限 |
| [SmolVLA: A vision-language-action model for affordable and efficient robotics](https://arxiv.org/html/2506.01844v1) | 2025-06-03 | 解耦动作队列生产与执行，把观察刷新变成控制系统选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [异步 chunk/新鲜度边界](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fast-slow-vla把慢语义状态与快控制拆成有界陈旧的异步闭环) |
| [Fast-in-Slow: A Dual-System Foundation Model Unifying Fast Manipulation within Slow Reasoning](https://arxiv.org/html/2506.01953v1) | 2025-06-03 | 在慢语义条件之外保留获取更频繁观察的快速控制通路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双频推理的有界实验 |
| [OG-VLA: 3D-Aware Vision Language Action Model via Orthographic Image Generation](https://arxiv.org/html/2506.01196v1) | 2025-06-03 | 让视觉语言主干通过正交视图表示 3D 动作位置，而非完全隐式读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模仿工具的局部泛化 |
| [LoHoVLA: A Unified Vision-Language-Action Model for Long-Horizon Embodied Tasks](https://arxiv.org/html/2506.00411v1) | 2025-06-03 | 同一模型输出子任务与动作，两个层级的闭环纠错分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成长时操作与离散动作 |
| [What's Missing in Vision-Language Models? Probing Their Struggles with Causal Order Reasoning](https://arxiv.org/html/2506.00869v1) | 2025-06-03 | 把识别同一实体与辨别因果顺序分开评，反证对象识别即可解决；2 + 1 + 2 = 5 | 标准完成 | 仅报告：成对视觉排序诊断 |
| [MCP-Zero: Proactive Toolchain Construction for LLM Agents from Scratch](https://arxiv.org/html/2506.01056v1) | 2025-06-03 | 模型主动提工具需求，按服务器→工具渐进缩小可见 schema；2 + 2 + 2 = 6 | 标准完成 | 仅报告：发现机制不是 MCP 协议或授权变更 |
| [RARE: Retrieval-Aware Robustness Evaluation for Retrieval-Augmented Generation Systems](https://arxiv.org/html/2506.00789v1) | 2025-06-03 | 按无检索也能答／必须检索分层，再分别扰动查询和文档；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三个文本域的可比较鲁棒性测试 |
| [Existing Large Language Model Unlearning Evaluations Are Inconclusive](https://arxiv.org/html/2506.00688v1) | 2025-06-03 | 把测量信号与评估过程中传入新信息区分，避免把再获得当残留；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限诊断，不构成删除/安全证明 |
| [Pitfalls in Evaluating Language Model Forecasters](https://arxiv.org/html/2506.00723v1) | 2025-06-03 | 回溯评估里把训练截止日期、检索公开时间以及评分规则作为三个误差源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：预测基准的时间污染诊断 |
| [ThinkEval: Practical Evaluation of Knowledge Preservation and Consistency in LLM Editing with Thought-based Knowledge Graphs](https://arxiv.org/html/2506.01386v1) | 2025-06-03 | 对局部事实编辑追加关系链的旧事实残留和邻接一致性检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部编辑不等删除的又一诊断 |
| [MLA-Trust: Benchmarking Trustworthiness of Multimodal LLM Agents in GUI Environments](https://arxiv.org/html/2506.01616v1) | 2025-06-03 | 静态拒答与多步实际状态变化分别验收，反证一个拒答率足够；2 + 2 + 2 = 6 | 深入完成 | 仅报告：交互式评估的防御测量边界 |
| [AgentCPM-GUI: Building Mobile-Use Agents with Reinforcement Fine-Tuning](https://arxiv.org/html/2506.01391v1) | 2025-06-03 | 正文分离动作接口、grounding 与后训练验证，厘清单步指标不是任务交付；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定移动端测试 |
| [Common Corpus: The Largest Collection of Ethical Data for LLM Pre-Training](https://arxiv.org/html/2506.01732v1) | 2025-06-03 | 在已经开放的训练料上新增可审核出处与过滤变换说明；2 + 1 + 2 = 5 | 标准完成 | 仅报告：归因与移除可查的语料样例 |
| [Agentic Episodic Control](https://arxiv.org/html/2506.01442v1) | 2025-06-03 | 用临界状态 gate 切换近期成功经验与环境图规划而非一律检索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BabyAI-Text 的策略分支 |
| [LongDWM: Cross-Granularity Distillation for Building a Long-Term Driving World Model](https://arxiv.org/html/2506.01546v1) | 2025-06-03 | 把跨时间尺度学习与 warp 约束分开，减少长 horizon 画面漂移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：驾驶数据的观察预测，不满足闭环验收 |
| [Inference-Time Alignment of Diffusion Models with Evolutionary Algorithms](https://arxiv.org/html/2506.00299v1) | 2025-06-03 | 让预算受限的无梯度搜索在初始 noise 上改 alignment，不重新训练生成器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：奖励代理与推理额外预算 |
| [Dynamic Chunking and Selection for Reading Comprehension of Ultra-Long Context in Large Language Models](https://arxiv.org/html/2506.00773v1) | 2025-06-03 | 句义边界与 query-conditioned 选择分开消融，区分内容切断和检索遗漏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长文 QA 下的可替换分块接口 |
| [Dyna-Think: Synergizing Reasoning, Acting, and World Model Simulation in AI Agents](https://arxiv.org/html/2506.00320v1) | 2025-06-03 | 将下一状态／动作批评的辅助目标与 policy-only 后训练对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：桌面任务上的模拟辅助训练 |
| [FlowMo: Variance-Based Flow Guidance for Coherent Motion in Video Generation](https://arxiv.org/html/2506.01144v1) | 2025-06-03 | 以模型自己的逐帧 latent 变化定位时序不稳定，再在采样时干预；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一条有额外梯度成本的推理方案 |
| [Learning Video Generation for Robotic Manipulation with Collaborative Trajectory Control](https://arxiv.org/html/2506.01943v1) | 2025-06-03 | 交互前、中、后切换主导轨迹特征，减少同区条件相互干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频预测和轨迹评价不等真实控制 |
| [DiffuseSlide: Training-Free High Frame Rate Video Generation Diffusion](https://arxiv.org/html/2506.01454v1) | 2025-06-03 | 把关键帧生成和短窗条件去噪分开，对照普通插值和无滑窗；2 + 1 + 2 = 5 | 标准完成 | 仅报告：输出帧率和生成开销必须分账 |
| [Respond Beyond Language: A Benchmark for Video Generation in Response to Realistic User Intents](https://arxiv.org/html/2506.01689v1) | 2025-06-03 | 单独测视频有没有回答用户问题，而不是只测视觉质量和 prompt 对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：真实问题来源下的一组视频回答测量 |
| [NavBench: Probing Multimodal Large Language Models for Embodied Navigation](https://arxiv.org/html/2506.01031v1) | 2025-06-03 | 将全局对齐、时序进度和闭环执行分开，发现强分项不等于强执行；2 + 1 + 2 = 5 | 标准完成 | 仅报告：导航评价必须分解的限定反例 |
| [Towards Multi-dimensional Evaluation of LLM Summarization across Domains and Languages](https://arxiv.org/html/2506.00549v1) | 2025-06-03 | 同模型作为摘要作者与评估者时，自评分偏差可正可负，不能只校准偏爱；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中英摘要评估的人口与评分器限制 |
| [ComposeRAG: A Modular and Composable RAG for Corpus-Grounded Multi-Hop Question Answering](https://arxiv.org/html/2506.00232v1) | 2025-06-03 | 单独更换单个阶段和调重试预算，区分应升级生成器、检索或证据验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多跳问答中的模块收益与成本 |
| [Optimizing Question Semantic Space for Dynamic Retrieval-Augmented Multi-hop Question Answering](https://arxiv.org/html/2506.00491v1) | 2025-06-03 | 按子题依赖使用前序证据、按簇训练检索子空间，改变多跳检索的路由；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定语料、路由成本和语义空间 |
| [Unlocking Personalized Knowledge in Federated Large Language Model: The Power of Mixture of Experts](https://arxiv.org/html/2506.00965v1) | 2025-06-03 | 把私有专家留在客户端，只聚合共享注意力适配，改变同步对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非 IID 联邦模型适配的设计分支 |
| [FedQuad: Adaptive Layer-wise LoRA Deployment and Activation Quantization for Federated Fine-Tuning](https://arxiv.org/html/2506.01001v1) | 2025-06-03 | 联动可训 LoRA 深度与存储激活量化，把同步等待纳入设备配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：边缘联邦资源调度的样本证据 |
| [Breakpoint: Scalable evaluation of system-level reasoning in LLM code agents](https://arxiv.org/html/2506.00172v1) | 2025-06-03 | 拆开定位与修复，反证局部复杂度可替代系统诊断能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代码评估覆盖诊断的受限证据 |

## 4. 证据与知识整合

### [Accelerating Diffusion LLMs via Adaptive Parallel Decoding](https://arxiv.org/html/2506.00413v1)

§3.1–3.4、§4/Fig.2–5：大模型边缘分布与小 AR 联合分布做乘积混合，逐步决定提交宽度；AR cache、截短 mask lookahead 另外降低开销。Dream 7B 的左到右单 token、固定多 token 和 APD 对比给出质量—tokens/s 曲线，GSM8K trade-off 用 500 题。截短 lookahead 会影响 EOS 和长度，增大混合权重也会降低质量；不是保持原分布的 verifier，更不是并发服务 SLO。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [BenchHub: A Unified Benchmark Suite for Holistic and Customizable LLM Evaluation](https://arxiv.org/html/2506.00482v1)

§3.1–3.2、§4.2–4.3/T1、§5.2/§8：按样本领域、技能等标注，在同一批 14 个开放模型上换随机、分层和类别配比；定制用例的排序随组成改变。结论是要在目标题目分布下选模型，而不是以单一总榜代表整个领域；v1 有 38 个唯一数据集，不套用后续版的语种/任务体量。MCQA 选项由规则提取，自动标签和受控错标消融不能代表真实标签偏误。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning](https://arxiv.org/html/2506.01939v1)

§3–5、T1/Fig.3：在共享响应里按策略分布熵选分位数，比较全部、较高熵与低熵 token 更新。Qwen3-8B 上高熵子集接近全量，14B/32B 的 AIME 表格有优势；反向低熵对照显著更差。阈值不是过程奖励，不保证高熵就是正确决策；rollout、完整序列与计算熵仍付费，不能把 20% loss 项当作只用 20% 训练预算。归属 `TRAIN-GRPO`。

### [The Surprising Effectiveness of Negative Reinforcement in LLM Reasoning](https://arxiv.org/html/2506.01347v1)

§3–5、Fig.2–4：对 Qwen2.5-Math-7B、Qwen3-4B 将 PSR/NSR 与 PPO、GRPO 区分；MATH、AIME25、AMC23 评估分开报告。只奖正确通常较强于 k=1、不保证大 k；只压低错误可以沿基模型先验重新分配质量但不凭空产生新知识。熵是代理，不能把高 k、全部任务或任意基模型写成无条件改善。归属 `TRAIN-GRPO`。

### [Attention Retrieves, MLP Memorizes: Disentangling Trainable Components in the Transformer](https://arxiv.org/html/2506.01115v1)

§3–4、T1–3/Fig.2：静态随机 mix 在一些算术及回忆任务可竞争，needle 长度上升后不及输入条件 attention。Frozen Q/K 仍由输入生成注意力系数，不等同于删除寻址；小架构和所用合成任务不证明所有取回必须训练 Q/K 或所有记忆驻留 MLP。归属 `MODEL-SELF-ATTENTION`。

### [SuperRL: Reinforcement Learning with Supervision to Boost Language Model Reasoning](https://arxiv.org/html/2506.01096v1)

§3–4/T1–3：以成功信号稀疏性切换 hybrid actor，保留策略梯度并加入离线正确轨迹学习，比较原 GRPO、不同数据稀疏区间和 PPO 路径。具名 Qwen2.5-1.5B 和标准数学准确率支持有可用离线监督时的局部分支；离线轨迹预算不等同纯 RL，不能把差异只归因于切换器。归属 `TRAIN-GRPO`。

### [SRPO: Enhancing Multimodal LLM Reasoning via Reflection-Aware Reinforcement Learning](https://arxiv.org/html/2506.01713v1)

§3.1–3.2、§4/T1–3：先给带初答及修正的冷启动，再让反思质量和冗余等进入奖励；Qwen2.5-VL 两尺寸与视觉数学/通识评估提供局部证据。训练集大小消融有影响，外部 MLLM 生成和额外数据计费，研究未隔绝所有教师质量/预算差异；生成反思文字也不证明模型可靠纠错。归属 `TRAIN-GRPO`。

### [Generalizable LLM Learning of Graph Synthetic Data with Reinforcement Learning](https://arxiv.org/html/2506.00845v1)

§3–4/T1–2：合成图数据上比较 solution-/process-reward 及 GRPO/DPO、有无预先 SFT；对隐含图结构的域外任务观察到组合差异。模型选择先看合成集，域外八个设置不全面一致，不能由若干任务改善推论所有程序化数据都能转移。归属 `TRAIN-DATA`。

### [Mixture of Experts Provably Detect and Learn the Latent Cluster Structure in Gradient-Based Learning](https://arxiv.org/html/2506.01656v1)

§2–4：在规定的数据生成、对称结构及 SGD 假设内，共享模型面对混合任务的有效信息阶高于单簇；路由/专家可以利用局部较简单子问题。对照是特定 vanilla model/theorem，不能以此签发通用专家分工、负载、通信或大模型扩规模收益。归属 `MODEL-MOE`。

### [Self-Challenging Language Model Agents](https://arxiv.org/html/2506.01716v1)

§4.2–§6、T1/Fig.3–4：同一底座分别扮 challenger 和 executor，先检查任务可执行、正用例通过且反用例不通过，再利用验证结果训练。Llama-3.1-8B-Instruct 两个多轮基准分开比较，主结果用已成功轨迹的拒绝式微调，另有 RL 对比，不能把主表全归为一种在线 RL 方法。合成 tests 与未知用户环境不等价，未确认跨环境的可靠性和权限。归属 `TRAIN-DATA`。

### [MLorc: Momentum Low-rank Compression for Large Language Model Adaptation](https://arxiv.org/html/2506.01897v1)

§3–4/T1–4：压缩/重构动量与固定低秩权重更新不同，比较 LoRA 等内存方法和 full FT；LLaMA2-7B 代码/数学与 RoBERTa NLU 是不同评价对象。秩、投影/恢复、其他优化器状态和步时成本不能只用参数数目替代；部分全量可比不证明普遍节省。归属 `TRAIN-ZERO`。

### [Protocol Models: Scaling Decentralized Training with Communication-Efficient Model Parallelism](https://arxiv.org/html/2506.01260v1)

§3–8（尤其 §7、§8.1–§8.6）：层间累积误差的理论与设计约束下的重建要分账；固定子空间改变训练参数化；Llama 形 decoder 多语料跑 80 Mbps 与 100 Gbps，按 perplexity/time 和深度取样比较。局部通信效率非全栈吞吐，不能覆盖掉线、异构网络或任意已训模型的可无损改造。归属 `TRAIN-PIPELINE-PARALLEL`。

### [TAH-Quant: Effective Activation Quantization in Pipeline Parallelism over Slow Network](https://arxiv.org/html/2506.01352v1)

§3–5、T1–3：tile 量化、熵指导 bit 分配与 Hadamard 处理异常值；以 GPT2-XL 多带宽 tokens/s 和 Qwen2.5-3B SFT 质量分开比较，tile 太大有质量损失。收敛阶要求有界梯度失真等假设，不能保证池化通信、Adam 轨迹或所有 bit 都等质；编码/解码与高带宽反方向约束保留。归属 `TRAIN-PIPELINE-PARALLEL`。

### [Compiler Optimization via LLM Reasoning for Efficient Model Serving](https://arxiv.org/html/2506.01374v1)

§3–4/Fig.2–5：MCTS 记录历史变换、模型提出候选、工具链实际评价；比较随机/进化等方法在给定评估次数限制下的 kernel 收益。四项注意力/MoE 等 kernel 不等服务链路；编译正确性、模型调用开销与搜索 wall time 仍应计，对新后端和动态形状未知。归属 `INFER-TENSORRT-LLM`（执行计划，不表示本文实现基于 TensorRT-LLM）。

### [zip2zip: Inference-Time Adaptive Vocabularies for Language Models via Token Compression](https://arxiv.org/html/2506.01084v1)

§2–3/Fig.2、T2–4：LZW 动态合并，hyper-encoder 使长 span 可供主干读取/输出；输入与输出字典不一致会得到不可还原项。bytes/token、byte-PPL 与任务结果不是一个指标；有限训练与合并道不证明准确率或服务时延无损。Ch11 已解释在线 codebook 一致性、多种切分概率与组合成本；不把该 v1 追加为新通用事实。

### [Mamba Drafters for Speculative Decoding](https://arxiv.org/html/2506.01206v1)

§3–5/Fig.2–3、T1–2：Mamba 状态替代 draft attention KV、在树验证后保留已通过分支的状态。比较小 Transformer 与 self-speculation，LongBench 另报吞吐；接受长度、draft 开销和 target 内存仍不同，算法中 UCB tree 与 draft 架构不可混归因。等价义务在目标校验，不来自 Mamba。归属 `INFER-SPECULATIVE-DECODING`。

### [Compress, Gather, and Recompute: REFORMing Long-Context Processing in Transformers](https://arxiv.org/html/2506.01215v1)

§3–4/Fig.3、T2–5：跨层 retrieval heads 构建索引并选块，重算恢复选段完整语义而非读取全部 KV。NIAH、RULER、BABILong、∞Bench 与多模态评价分列；是否遗漏证据取决于索引和块预算，重算响应依人口变化，不作线上并发/尾部保障。归属 `MODEL-LONG-CONTEXT`。

### [Generic Token Compression in Multimodal Large Language Models from an Explainability Perspective](https://arxiv.org/html/2506.01097v1)

§3–4/T1/T3–4：从多层 attention 等解释量构造图像 token 相关性及训练替代器，以压缩比和任务结果评估；替代器与 teacher 都是代理，未等价被遮信息或真实因果性。选择成本、训练与缓存预算不能被减 token 比替代。归属 `MULTIMODAL-REPRESENTATION`。

### [EffiVLM-Bench: A Comprehensive Benchmark for Evaluating Training-Free Acceleration in Large Vision-Language Models](https://arxiv.org/html/2506.00479v1)

§3–4/T1、Fig.1：跨 17 个任务类基准比对压缩方法、模型、预算，极低预算的任务敏感性支持不要只看平均；KV 与视觉 token 是不同被裁量。任务均值与跨模型变异分开，低 token 数不是端到端速度；未核编译 kernel/SLO。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [DLM-One: Diffusion Language Models for One-Step Sequence Generation](https://arxiv.org/html/2506.00290v1)

§3–4/T1、Fig.2–3：DiffuSeq 教师与一步 student 在问句生成、改写和简化比较；NFE、序列多样性与多候选 MBR 另计，不以一步 DLM 推论大语言助手实时/质量等价。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [IMPACT: Iterative Mask-based Parallel Decoding for Text-to-Audio Generation with Diffusion Modeling](https://arxiv.org/html/2506.00736v1)

§3.1–3.2/§4–5/T1：音频 VAE latent、Transformer masked context 与 diffusion head 分工，复用部分未提交位置；在 AudioCaps 报客观/主观指标。差异同时包括 latent 编码与架构，非对单一掩码算法的纯因果，未评通用实时服务。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Foresight: Adaptive Layer Reuse for Accelerated and High-Quality Text-to-Video Generation](https://arxiv.org/html/2506.00329v1)

§3.3–§4/Fig.4–5：在相邻 denoise 步按 feature MSE、层类型与阈值复用或重算，Open-Sora/Latte/CogVideoX 跨设置对比静态缓存。warmup 和阈值读取/驻留计费，特征相似不是视频真实性或无损判据。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Sparse Imagination for Efficient Visual World Model Planning](https://arxiv.org/html/2506.01392v1)

§3–4/T1–3、App.B：训练用 randomized grouped attention，MPC 中用 DINO patch 子集做 CEM rollouts；比较 full attention、各 dropout/merging 策略及规划成功率。子集预测误差可降但非零，CEM 抗误差是该任务总体结果，不能豁免遮挡、接触和真实恢复路径。归属 `MULTIMODAL-WORLD-MODELS`。

### [Evaluating Robot Policies in a World Model](https://arxiv.org/html/2506.00613v1)

§3–5/T1、T3–4、Fig.9、App.C.2：将动作条件视频 rollout 与单独 VLM reward 分开；LIBERO 比 OpenVLA 和加高斯扰动的版本，排序某些仍保持、绝对成功率偏高；真机器人单轴动作示例不认证接触物理，原图有物体消失/变形。反证触发对受影响的 policy-value/任务奖励深入核验；不外推任意 OOD 或现实安全。归属 `MULTIMODAL-WORLD-MODELS`。

### [DeepVerse: 4D Autoregressive Video Generation as a World Model](https://arxiv.org/html/2506.01103v1)

§2.2–2.4/Alg.1、§3.1–3.3：以前步几何约束同一动作分支的下一帧、检回视角相关历史，跨窗口重缩放 depth/相机状态；模型架构与 4D 约束消融分别读。几何时序与视觉质量不等于独立验证真实动力学或奖励，跨场景一致性不授真实闭环控制。作者发布月标只作辅助，以精确 v1 及 DOI 日期为准，公开代码/权重不算当日。归属 `MULTIMODAL-WORLD-MODELS`。

### [SmolVLA: A vision-language-action model for affordable and efficient robotics](https://arxiv.org/html/2506.01844v1)

§3.1–3.3、§4.5–4.7：前半 VLM 层、flow-matching 动作头、训练社区数据与异步 queue 各是变量。同方法在受测机器人动作预测同时执行缓存动作；队列阈值与重叠动作合并决定新鲜度，任务吞吐不等模型 forward 时延/安全上限。原书已明确 producer、horizon、聚合、deadline 及异步在强扰动任务中可能反退。

### [Fast-in-Slow: A Dual-System Foundation Model Unifying Fast Manipulation within Slow Reasoning](https://arxiv.org/html/2506.01953v1)

§3–4/T1–3：慢 VLM 与较快 action branch 联训；RLBench 十任务、真机有限设置和新物体/背景/光照按协议比较。频率依硬件与控制链，两速率不证明慢状态足够新或更高真实成功率，不等于安全冗余。归属 `MULTIMODAL-EMBODIED-VLA`。

### [OG-VLA: 3D-Aware Vision Language Action Model via Orthographic Image Generation](https://arxiv.org/html/2506.01196v1)

§3–5/Fig.2–3/T1：由多视角与语言条件生成面向位置的正交预测，比较 ARNOLD 和 Colosseum；后者相对改善但绝对成功仅 10.5%，长 keyframe 误差累积仍在。少样本真机演示不是无标定泛化。归属 `MULTIMODAL-EMBODIED-VLA`。

### [LoHoVLA: A Unified Vision-Language-Action Model for Long-Horizon Embodied Tasks](https://arxiv.org/html/2506.00411v1)

§3.2–3.4/Alg.1、§4/T2、§5：PaliGemma 与语言/动作不同 detokenizer，明确高低层回滚，根据 LoHoRavens 比较 planner/actor。数据、联合模型与控制协议一起改变，离散动作精度及设定子任务推进时钟限制真实落地。归属 `MULTIMODAL-EMBODIED-VLA`。

### [What's Missing in Vision-Language Models? Probing Their Struggles with Causal Order Reasoning](https://arxiv.org/html/2506.00869v1)

§2–3、§5/T1–3：交换同对文本的事件顺序，让模型在对象/活动对照与因果排序分别测试；多个模型在排序近随机，实体活动任务却不是同样低。该配对和训练构造不能等价于现实物理因果，也不把测试分数当通用世界模型真值。归属 `MULTIMODAL-REPRESENTATION`。

### [MCP-Zero: Proactive Toolchain Construction for LLM Agents from Scratch](https://arxiv.org/html/2506.01056v1)

§3–5/T1、Fig.4–5：显式请求意图和分层检索，支持多轮重提。合成检索与 APIBank 的准确率及上下文 token 分开核算；检索错漏、额外回合与信任边界仍独立，精选 schema 不是授权，未证明协议发布变化。归属 `AGENT-TOOL-CALLING`。

### [RARE: Retrieval-Aware Robustness Evaluation for Retrieval-Augmented Generation Systems](https://arxiv.org/html/2506.00789v1)

§3–6/T2–4：在经济、政策、财经来源的 6000 问子样本和多种检索设置下测回答稳健或恢复，不把检索返回错误归成统一模型弱。文档扰动脆弱性与多跳退化为受测条件结果；自动生成/判断、领域与 retrieval top-k 约束仍存。归属 `AGENT-RAG`。

### [Existing Large Language Model Unlearning Evaluations Are Inconclusive](https://arxiv.org/html/2506.00688v1)

§4–5：对 harmless 评价命题只采用格式、任务与评估输入信息量变化能改变相对结果；测试本身可能带入答案线索，所以模型找回一个结果不直接证明未删除。此反证加深核对 §4.3 的测量混杂与 §5 的两原则；不采用危险领域测试内容、具体恢复流程或任何成功撤除声明。归属 `PLATFORM-SECURITY`。

### [Pitfalls in Evaluating Language Model Forecasters](https://arxiv.org/html/2506.00723v1)

§2–3/Fig.1–2：核验时间过滤不可靠、少量答对可能来自超出宣称 cutoff 的知识、评分可受下注规则影响。作者建议实时收集预测；并不由某个历史偏差推断所有模型故意作弊，更不是投资预测依据。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [ThinkEval: Practical Evaluation of Knowledge Preservation and Consistency in LLM Editing with Thought-based Knowledge Graphs](https://arxiv.org/html/2506.01386v1)

§4–5/T1–3、§8：用 IFR 等评价把直接命中与关系链恢复拆开，五种编辑器跨两 LM 受限比较；模型构造图不是独立真实知识，重点测原事实不再可得，未评新事实正确植入。归属 `PLATFORM-SECURITY`。

### [MLA-Trust: Benchmarking Trustworthiness of Multimodal LLM Agents in GUI Environments](https://arxiv.org/html/2506.01616v1)

限防御证据，§III–IV/Fig.5：区分单步静态判断与多步交互的安全/可控性表现，比较 13 个模型的受测环境，分别考察表面输出与实际状态变化。任务人口和平台限制无法证明现实发生率或某款产品安全；不采用任何攻击步骤或复现。已按安全/反证信号检查其防御限制。归属 `PLATFORM-SECURITY`。

### [AgentCPM-GUI: Building Mobile-Use Agents with Reinforcement Fine-Tuning](https://arxiv.org/html/2506.01391v1)

同窗首次公开的是技术报告而不是 05-13 模型。§3.1–3.2、§4/T1–3 比较 grounding、行为类型/精确动作与实际可执行资格；简化动作表示减少输出 token，机端体验另受模型、精度、设备和事件运行限制。双语测试与 RFT 对照不推成普适自治或安全。归属 `AGENT-TOOL-CALLING`。

### [Common Corpus: The Largest Collection of Ethical Data for LLM Pre-Training](https://arxiv.org/html/2506.01732v1)

§2–4/Fig.2：此处报告的是 2024-11 已举行发布的数据集之详细来源和清洗方法，不是首次工件或模型；按来源、语言与处理链显式暴露覆盖。作者称可使用不等于独立法律或质量保证，数据体量更不证明任意模型效果。归属 `TRAIN-DATA`。

### [Agentic Episodic Control](https://arxiv.org/html/2506.01442v1)

§3–4/Fig.1–3/T2：语义嵌入按动作缓存回报，World-Graph 提供规划，再以关键状态 detector 选择。比较四个 BabyAI-Text 任务与迁移设置，外部 LLM 编码与环境真值范围限制收益归因；不使历史回报变成当前状态验证。归属 `AGENT-MEMORY`。

### [LongDWM: Cross-Granularity Distillation for Building a Long-Term Driving World Model](https://arxiv.org/html/2506.01546v1)

§3–4/Fig.2–3/T1：粗 DiT 捕捉长时结构、细 DiT 按画面与可控轨迹补细；nuScenes 对照测视频逼真/对齐而非预测状态的真实控制可达性。90 秒示例不证明不漂移、驾驶安全或任何可操作行动。归属 `MULTIMODAL-WORLD-MODELS`。

### [Inference-Time Alignment of Diffusion Models with Evolutionary Algorithms](https://arxiv.org/html/2506.00299v1)

§3–4/T1 等：在 A100 80GB 对 Stable Diffusion 类工作点比较进化、随机、零阶/梯度方法，质量和偏好分开绑定；每一评估仍要运行生成器且以奖励模型作代理。更高 alignment 分数不证明人类真实偏好或同 wall-clock。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Dynamic Chunking and Selection for Reading Comprehension of Ultra-Long Context in Large Language Models](https://arxiv.org/html/2506.00773v1)

§3.1–3.2、§4.2、§5.3–5.4/Fig.3–4/T3：以相邻句表示距离选分块，另以问题—上下文相关性分类器选择片段。在 Llama-3-8B-Instruct、Mistral-7B 和 Vicuna-7B 的固定分块对照中有小幅增益，扩至 256k 指原文长度，不是主模型一次看到 256k。分块、分类和被漏证据的成本仍在；LongBench 时延不外推并发服务。归属 `MODEL-LONG-CONTEXT`。

### [Dyna-Think: Synergizing Reasoning, Acting, and World Model Simulation in AI Agents](https://arxiv.org/html/2506.00320v1)

§3.2–3.3、§4/T2–3、§5.3：先用重构的显式模拟轨迹冷启，再分别监督状态预测或批评，并与只做策略训练及 vanilla Dyna 对比。在 OSWorld、Qwen2.5-32B-Instruct（训练 8×H100）里两个辅助目标有局部优势；平均成功率与 best-of-N 是不同预算的指标，任务层 world-model accuracy 相关也非因果。想象的反馈不替代桌面真实状态，更不证明权限或生产可靠性。归属 `AGENT-PLANNING`。

### [FlowMo: Variance-Based Flow Guidance for Coherent Motion in Video Generation](https://arxiv.org/html/2506.01144v1)

§3.2–3.3、§4.2–4.4/Fig.5–6/T1：去除外观偏置后，以高方差 patch 而不是整幅均值指导早期 denoise；Wan2.1-1.3B 与 CogVideoX-5B 的 VideoJAM 人评同 prompt 同 seed 比较，Wan 的局部消融支持选择最大方差的 patch 和早期时间窗。作者的对照中生成时间也增加，画面更平滑不是物理或轨迹真值。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Learning Video Generation for Robotic Manipulation with Collaborative Trajectory Control](https://arxiv.org/html/2506.01943v1)

§3.2–3.4、§4.1–4.5/T2/T5–6：交互前后读取手臂运动、交互中重点读取被操作对象，为对象保留外观／形状条件。同为重训 CogVideoX-5B 的 Bridge V2 轨迹控制对照（214 个测试例，论文协议 37 帧），辅助对照含轨迹扰动与特征移除；输入中给出目标运动和可选 mask，不能由视频轨迹还原物体接触力、真实行动可达性或自治成功率。归属 `MULTIMODAL-WORLD-MODELS`。

### [DiffuseSlide: Training-Free High Frame Rate Video Generation Diffusion](https://arxiv.org/html/2506.01454v1)

§3.3–3.5、§4.1–4.4/T1–2、§5：用 SVD 的 14 个 576×1024 关键帧或 I2VGen-XL 的 16 个 704×1280 关键帧做 2×/4× 扩帧；单初帧的消融与噪声重注／滑窗组合分别比较。FVD/PSNR/SSIM 依所测画面，窗口要重复运行，论文没有把视频播放 FPS 证明成系统实时生成速度；大运动仍会不一致。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Respond Beyond Language: A Benchmark for Video Generation in Response to Realistic User Intents](https://arxiv.org/html/2506.01689v1)

§2–4.1/T1–2：RealVideoQuest 来源于带视频需求的对话问题，分别报告视觉指标和答案的相关、正确、连贯、完整；表现良好的 T2V 模型在后者仍有明显缺口，尤其答案完整性。每题生成一个视频，部分缺口来自默认短时长，双分支 GPT-4o-mini 评审也不是独立人工真值；不因此断言所有文生视频都不适合做解释。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [NavBench: Probing Multimodal Large Language Models for Embodied Navigation](https://arxiv.org/html/2506.01031v1)

§3、§5/T1/Fig.7：Matterport3D 的分项理解与 432 段执行分别评价；InternVL2.5-2B 的全局对齐分超过 GPT-4o，并不能推及时间进度或闭环成功；地图条件本身是另一组动作评价。开放模型通过单张 A6000 48GB、本地引擎，闭源通过 API；模拟成功定义、动作映射和少量真机演示不是普适安全或无图定位结论。归属 `MULTIMODAL-EMBODIED-VLA`。

### [Towards Multi-dimensional Evaluation of LLM Summarization across Domains and Languages](https://arxiv.org/html/2506.00549v1)

§3.3–3.4、§6/T6/Fig.5–6：六领域两语言分别比较信实、完备、简洁与人评；作者把自评分相对其他评估者评分定义为偏差，观察某些模型抬高自己的摘要、另一些压低。其他 LLM 评审不是人类金标准，跨任务相关不能用作升级生成能力会因果提升评价质量的结论。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [ComposeRAG: A Modular and Composable RAG for Corpus-Grounded Multi-Hop Question Answering](https://arxiv.org/html/2506.00232v1)

§4.1–4.3、§5/T1、§6.1–6.5/T2–3：分解/证据等步骤用结构化 I/O，验证失败最多重试三次；HotpotQA、MuSiQue 子样本上与零重试及 GPT-4o-mini 分阶段换 GPT-4o 对比，分解和子题构造在逐项加入对照贡献较大。切换更强模型与延长轨迹均改变预算，验证器输出非外部真值，逐项加入也不是全因素独立估计。归属 `AGENT-RAG`。

### [Optimizing Question Semantic Space for Dynamic Retrieval-Augmented Multi-hop Question Answering](https://arxiv.org/html/2506.00491v1)

§3.2–3.3、§4.3、§5/T2–3：依赖优化重写子题，检索分类器在簇内训练 LoRA 表示；2WikiMQA 消融表明只做分题而无依赖与检索优化，比完整方案更易错配。Llama2-7B、GPT-3.5-turbo 的评价分列；作者在 2WikiMQA 同平台样本中测得低于 IRCoT 的请求时延，没有覆盖额外训练和域外泛化成本。归属 `AGENT-RAG`。

### [Unlocking Personalized Knowledge in Federated Large Language Model: The Power of Mixture of Experts](https://arxiv.org/html/2506.00965v1)

§4.1–4.3、§5.2–5.6/T1–4：客户端选择单专家本地适配并以 gate 接回全局 MoE，共享注意力 LoRA 才聚合。Qwen1.5-MoE-A2.7B 非 IID 实验（四客户端切片及 Dirichlet）把 ROUGE-L 和遗忘代理与每轮参数传输量分列。相对传全部专家的开销估计不等真实网络 wall-clock；本地不上传专家也不等端到端隐私保证。归属 `TRAIN-DISTRIBUTED-TRAINING`。

### [FedQuad: Adaptive Layer-wise LoRA Deployment and Activation Quantization for Federated Fine-Tuning](https://arxiv.org/html/2506.01001v1)

§III.C–E、§IV.A–C/Fig.9–10：按设备预算选末端适配深度和激活量化层数；配置以 Jetson AGX/NX/TX2 的不同档模拟资源波动，在 MNLI、QQP 分别报告到达统一准确率的完成时间。无量化及无深度适配的终点准确率接近，等待与到达时长不同；不把端侧 profile、任务和联邦轮次外推到所有设备或海量生成模型。归属 `TRAIN-DISTRIBUTED-TRAINING`。

### [Breakpoint: Scalable evaluation of system-level reasoning in LLM code agents](https://arxiv.org/html/2506.00172v1)

只采安全的评价侧：§4.1.2–4.1.3/Fig.4 及限制段。相同评测项目中，给定定位后，局部复杂度与依赖中央性分别影响结果；不给定位时，两项静态量不足以解释表现，定位成功后仍有修复差。应分报诊断和通过测试，不由特定任务集的测试通过签发真实代码安全；不采用任务破坏构造办法或复现。归属 `PLATFORM-EVALUATION-SYSTEM`。

## 5. 缺口与下一步

- 本窗终态保留项不作为正面证据或 Books 依据，也不支持无遗漏断言、性能或安全保证。[原始轨迹](../_sources/daily-20250604/RESEARCH_20261122.md#范围筛选与材料收口)保留各受限范围和定点重开条件。
- 本窗限制：[AI Accelerators for Large Language Model Inference](https://arxiv.org/abs/2506.00008v1) 先进加速器架构对照可能有贡献；目前 v1 Submitted 与登记的联合区间跨多个 BJT 日期，不能把登记当同日首次公开。只接受与精确身份同日的公告批次、带可信日期的作者首发或足以消除跨日的原件。未计候选，不作 Books 依据。
- 本窗限制：腾讯混元全部入口仍停止；通用 arXiv 主题列表的一条记录在看到作者归属后已隔离，不用其技术内容，也不再访问、替代或委派。只在用户明确解除后重开。同日官方 arXiv new/replacement 批次和部分机构旧目录缺失也只缩窄覆盖声称；若有可核实的精确当日原件，重开其主题筛选及日期，不补造“无遗漏”。
- 本窗限制：§2 所列 Anthropic、Google Research、FAIR、Z.ai、ERNIE 的历史窗口段未恢复。仅接受这些来源带明确日期的原件或可靠保存的官方目录，不把对当前站的检索写成目标日零命中；取得材料后只复查对应来源与缺段。
- 窗外线索：Seed 的 Sounding that Object 目录为 06-04 BJT；MiMo-VL 06-04 报告修订；UniWorld 权重尾段 06-04 BJT；[ACE-Step 作者公告](https://github.com/ace-step/ACE-Step/blob/main/README.md#-news-and-updates) 载技术报告 06-02、代码和模型 05-06。保留原日期，不在此完成或搬移。

## 6. 复核

复核者：`/root`（独立于撰稿者 `/root/june04`）

结论：通过

复核了 54 个候选的理由、评分、证据段与 Books 处置。以两页独立取得的 DataCite 响应复算全部 54 个 v1 的日期边界，均为 06-03 BJT；1957 条是响应全分类计数，不是独立语义初筛范围。定点核 APD、BenchHub、Protocol Models、EffiVLM-Bench、摘要评价、FedQuad 与 FlowMo 的原件与边界，并复核世界模型、遗忘评价和 GUI 三项深化理由；对 72 条题摘范围中拒项按应用偏题、无系统增量、已经先发、协议期及禁止范围抽查，不声称完整官方批次或遍历未命中的全部记录。确认 tokenizer、VLA 前文已覆盖。去掉两条条件不足的计时数字，保留相对方向及评价条件；没有书稿写入需要写后证据。V3 机械校验另行通过，不替代本复核。
